"""Runtime withdrawal exclusions; original sources and vector files are preserved."""
import json
import re
import sqlite3
import unicodedata
from contextlib import closing
from pathlib import Path

DEFAULT_DB=Path(__file__).resolve().parent/'data/monitor/monitor.sqlite3'
DEFAULT_SEED=Path(__file__).resolve().parent/'source_status/npci_withdrawals.json'


def title_key(value):
    value=unicodedata.normalize('NFKC',str(value or '')).casefold()
    value=re.sub(r'\s*\((?:withdrawn|cancelled|canceled)\)\s*$', '',value)
    return ' '.join(re.findall(r'\w+',value))


def products(document):
    values=list(document.get('product_memberships') or document.get('products') or [])
    values += [document.get('series',''), document.get('product','')]
    for source in document.get('source_listings',[]):
        if isinstance(source,dict):values.append(source.get('inventory_product',''))
    return {re.sub(r'[^a-z0-9]','',str(v).lower()) for v in values if v}


def reference_identity(title, document):
    """Formatting-only identity: exact reference, fiscal year and whole subject.

    Never infer identity from a reference alone. Conflicting or missing years
    deliberately prevent this additional match, leaving original URL/title checks.
    """
    text=title_key(title)
    ref=re.search(r'\b(?:oc|circular)\s*(?:no\s*)?0*(\d+)([a-z]*)\b',text)
    if not ref:return None
    year=re.search(r'\bfy\s+(\d{2}|\d{4})\s+(\d{2}|\d{4})\b',text)
    years=[]
    def add_year(a,b):
        a=int(a);b=int(b);a=a+2000 if a<100 else a;b=b+2000 if b<100 else b
        if b!=a+1:return False
        years.append((a,b));return True
    if year and not add_year(*year.groups()):return None
    for field in ('fiscal_year','year'):
        value=document.get(field)
        if value:
            match=re.fullmatch(r'(?:FY\s*)?(\d{2}|\d{4})[- /](\d{2}|\d{4})',str(value),re.I)
            if not match or not add_year(*match.groups()):return None
    if not years or len(set(years))!=1:return None
    subject=text[ref.end():].strip()
    subject=re.sub(r'^fy\s+(?:\d{4}|\d{2})\s+(?:\d{4}|\d{2})\s*','',subject)
    if len(subject.split())<3:return None
    return str(int(ref[1]))+ref[2],years[0],subject


class SourceLifecycle:
    def __init__(self,path=DEFAULT_DB):
        self.path=Path(path).resolve();self.signature=None;self.urls={};self.titles={};self.identities={}
        self.seed=DEFAULT_SEED if self.path==DEFAULT_DB.resolve() else None
    def refresh(self):
        paths=[p for p in (self.path,self.seed) if p and p.exists()]
        if not paths:return
        signature=tuple((str(p),p.stat().st_mtime_ns,p.stat().st_size) for p in paths)
        if signature==self.signature:return
        rows=[]
        if self.seed and self.seed.exists():
            seed=json.loads(self.seed.read_text(encoding='utf-8'))
            if seed.get('schema_version')!=1:raise ValueError('Withdrawal snapshot schema changed; inspect source status')
            rows.extend(seed['withdrawn'])
        if self.path.exists():
            with closing(sqlite3.connect(self.path.as_uri()+'?mode=ro',uri=True,timeout=5)) as db:
                if db.execute("SELECT 1 FROM sqlite_master WHERE name='monitor_documents'").fetchone():
                    rows.extend(json.loads(r[0]) for r in db.execute('SELECT body FROM monitor_documents'))
        urls={};titles={};identities={}
        for row in rows:
            if row.get('section')!='cancelled':continue
            proof=dict(key=row['key'],title=row['title'],url=row['listing_url'],file_url=row.get('file_url',''))
            if row.get('file_url'):urls[row['file_url']]=proof
            key=title_key(row['title'])
            # Exact complete listing title plus product; never match a bare
            # circular number, number family, amount, or model-inferred topic.
            if len(key.split())>=5 and re.search(r'\d',key):
                for product in products(row):titles[(product,key)]=proof
            identity=reference_identity(row['title'],row)
            if identity:
                for product in products(row):identities[(product,identity)]=proof
        self.urls,self.titles,self.identities,self.signature=urls,titles,identities,signature
    def match(self,document):
        for field in ('source_pdf','source_url','file_url'):
            value=document.get(field)
            if value in self.urls:return dict(self.urls[value],match='exact_source_url')
        titles=[document.get(k) for k in ('listing_title','title','subject')]
        for source in document.get('source_listings',[]):
            if isinstance(source,dict):
                if source.get('pdf_url') in self.urls:return dict(self.urls[source['pdf_url']],match='exact_source_url')
                titles.append(source.get('title'))
        for product in products(document):
            for title in titles:
                proof=self.titles.get((product,title_key(title)))
                if proof:return dict(proof,match='exact_listing_title_and_product')
                identity=reference_identity(title,document)
                proof=self.identities.get((product,identity)) if identity else None
                if proof:return dict(proof,match='exact_product_reference_year_subject')
        return None


def reject_withdrawn(item,path=DEFAULT_DB):
    lifecycle=SourceLifecycle(Path(path).resolve());lifecycle.refresh()
    proof=lifecycle.match(item)
    if proof:raise ValueError('NPCI lists this document as withdrawn/cancelled; it cannot enter the active library. '+proof['url'])


def pending_identity_review(documents, matched):
    """Saved legacy audit candidates, not asserted withdrawal identities."""
    path=DEFAULT_SEED.with_name('identity_review.json')
    if not path.exists():return []
    docs={d['id']:d for d in documents}
    result=[]
    for row in json.loads(path.read_text(encoding='utf-8')):
        document=docs.get(row['document_id'])
        if document and row['document_id'] not in matched and document.get('listing_title')==row['old_title']:
            result.append(row)
    return result
