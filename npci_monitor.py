"""NPCI section-aware monitoring with bounded optional document analysis."""
import argparse
import contextlib
import datetime as dt
import hashlib
import json
from pathlib import Path
import sqlite3
import threading
import time
import uuid
import urllib.error
import urllib.parse
import urllib.request
from npci_scope import official_url

ROOT=Path(__file__).resolve().parent
PRODUCTS={'upi':'UPI','rupay':'RuPay','aeps':'AePS','bhim-aadhaar':'BHIM Aadhaar','cts':'CTS',
    'e-kyc-setu-system':'e-KYC Setu','e-rupi':'e-RUPI','imps':'IMPS','nach':'NACH','netc':'NETC','nfs':'NFS','others':'Others'}


def stamp():return dt.datetime.now(dt.timezone.utc).isoformat()
def digest(value):return hashlib.sha256(json.dumps(value,sort_keys=True,ensure_ascii=False).encode()).hexdigest()


def failure_message(exc):
    if isinstance(exc, urllib.error.HTTPError):
        if exc.code == 403:
            return 'NPCI denied automated access (HTTP 403); no new-publication conclusion can be drawn. Open the official listing to check manually.'
        if exc.code == 429:
            return 'NPCI limited requests (HTTP 429). Wait until the next scheduled check; freshness is unverified.'
        return f'NPCI returned HTTP {exc.code}; the listing could not be verified.'
    if isinstance(exc, (TimeoutError, urllib.error.URLError)):
        return 'Connection to NPCI failed or timed out; the listing could not be verified. Check the network and try later.'
    return type(exc).__name__+': '+str(exc)[:350]


class SafeRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        if not official_url(newurl):raise ValueError('Redirect outside approved NPCI hosts was blocked')
        return super().redirect_request(req,fp,code,msg,headers,newurl)


def fetch(url,limit=5*1024*1024):
    if not official_url(url):raise ValueError('Only approved official NPCI HTTPS URLs are allowed')
    request=urllib.request.Request(url,headers={'Accept':'application/json, application/pdf;q=0.9','User-Agent':'NPCI-Circular-Research-Monitor/1.0'})
    with urllib.request.build_opener(SafeRedirect()).open(request,timeout=20) as response:
        raw=response.read(limit+1)
        if len(raw)>limit:raise ValueError('Source exceeds the download size limit')
        return raw


def parse_listing(raw,product):
    """Known JSON rows and Strapi-style attributes; reject unknown/partial schema.

    Public inventory snapshots support deterministic offline connector replay.
    They are never treated as evidence of a successful live website check.
    """
    data=json.loads(raw)
    if not isinstance(data,(list,dict)):raise ValueError('Unrecognised listing response')
    if isinstance(data,dict):
        pagination=data.get('meta',{}).get('pagination',{})
        if pagination.get('pageCount',1)>1:raise ValueError('Paginated response: connector needs pagination verification; no complete check recorded')
    candidates=[]
    def walk(value):
        if isinstance(value,list):
            for child in value:walk(child)
        elif isinstance(value,dict):
            row=dict(value)
            if isinstance(row.get('attributes'),dict):row.update(row.pop('attributes'))
            title=row.get('title') or row.get('Title') or row.get('fileName')
            if isinstance(title,str) and title.strip():candidates.append(row)
            else:
                for k in ('data','items','circulars','results','files'):
                    if k in row:walk(row[k])
    walk(data)
    if not candidates:raise ValueError('No recognised circular rows; empty or changed website is not a successful check')
    rows=[]
    def file_url(value):
        if isinstance(value,str):
            url=urllib.parse.urljoin('https://www.npci.org.in',value)
            if urllib.parse.urlsplit(url).path.lower().endswith(('.pdf','.zip')):
                if not official_url(url):raise ValueError('Document link outside approved NPCI hosts')
                return url
        if isinstance(value,dict):
            for k in ('url','data','attributes'):
                found=file_url(value.get(k))
                if found:return found
        return ''
    for row in candidates:
        title=(row.get('title') or row.get('Title') or row['fileName']).strip()
        if len(title)>2000:raise ValueError('Invalid circular title')
        url=''
        for k in ('file_url','pdf_url','file','pdf','document','attachment','media','url'):
            url=file_url(row.get(k))
            if url:break
        if row.get('isDownloadable') is False and row.get('isViewable') is False:url=''
        identity=str(row.get('id') or row.get('documentId') or digest([title,row.get('year')]))
        sections=row.get('sections',[])
        if not isinstance(sections,list) or any(s not in ('circulars','consolidated','cancelled') for s in sections):raise ValueError('Unknown circular section')
        section='cancelled' if 'cancelled' in sections else 'consolidated' if 'consolidated' in sections else 'circulars' if sections else 'unclassified'
        rows.append(dict(key=product+':'+identity,title=title,product=product,file_url=url,sections=sections,section=section,
            listing_url='https://www.npci.org.in/circulars/'+product,year=row.get('year') or row.get('yearLabel'),
            listed_update=row.get('updatedAt') or row.get('updated_on'),availability='public_pdf' if url.lower().split('?')[0].endswith('.pdf') else 'attachment' if url else 'unavailable'))
    unique={r['key']:r for r in rows}
    if len(unique)!=len(rows):raise ValueError('Duplicate listing identifiers; inspect connector response')
    if isinstance(data,dict) and data.get('item_count') is not None and data['item_count']!=len(rows):raise ValueError('Listing count mismatch; possible incomplete response')
    return rows


def attach_library_status(listings, library_docs, indexed_ids, withdrawn_ids=()):
    """Match exact source URLs and products, never circular-number families.

    A listing check proves discovery, not ingestion or byte-level freshness.
    Indexed status refers to the saved snapshot with searchable passages.
    """
    by_url={}
    for doc in library_docs:
        if doc.get('source_pdf'):
            by_url.setdefault(doc['source_pdf'],[]).append(doc)
    for item in listings:
        product=PRODUCTS.get(item['product'],item['product'])
        matches=[d for d in by_url.get(item.get('file_url'),[])
                 if product in (d.get('product_memberships') or [d.get('series')])]
        active=[d for d in matches if d['id'] in indexed_ids and d['id'] not in withdrawn_ids
                and d.get('availability')=='converted']
        if item.get('section')=='cancelled': status='withdrawn'
        elif item.get('section') not in ('circulars','consolidated'): status='section_unverified'
        elif active: status='indexed'
        elif matches: status='needs_review'
        elif item.get('availability')!='public_pdf': status='unavailable'
        else: status='not_indexed'
        item.update(library_status=status,library_document_ids=[d['id'] for d in active])


class Monitor:
    def __init__(self,root=None,products=None,fetcher=fetch,config=None):
        self.root=Path(root or ROOT/'data/monitor');self.root.mkdir(parents=True,exist_ok=True)
        self.path=self.root/'monitor.sqlite3';self.products=products or list(PRODUCTS);self.fetcher=fetcher
        self.config=config or {};self.analysis_dispatch=None
        if any(p not in PRODUCTS for p in self.products):raise ValueError('Unknown product connector')
        with self.db() as db:
            db.executescript('''
            CREATE TABLE IF NOT EXISTS monitor_settings(id INTEGER PRIMARY KEY,enabled INTEGER,interval_hours INTEGER);
            INSERT OR IGNORE INTO monitor_settings VALUES(1,1,12);
            CREATE TABLE IF NOT EXISTS monitor_sources(product TEXT PRIMARY KEY,last_attempt TEXT,last_success TEXT,error TEXT);
            CREATE TABLE IF NOT EXISTS monitor_runs(id TEXT PRIMARY KEY,started REAL,status TEXT,finished TEXT);
            CREATE TABLE IF NOT EXISTS monitor_documents(key TEXT PRIMARY KEY,body TEXT,fingerprint TEXT,first_seen TEXT,last_seen TEXT,event TEXT);
            CREATE TABLE IF NOT EXISTS monitor_events(id INTEGER PRIMARY KEY,key TEXT,event TEXT,at TEXT,body TEXT);
            CREATE TABLE IF NOT EXISTS monitor_sections(product TEXT PRIMARY KEY,body TEXT);
            CREATE TABLE IF NOT EXISTS monitor_analysis(key TEXT PRIMARY KEY,body TEXT);
            ''')

    @contextlib.contextmanager
    def db(self):
        db=sqlite3.connect(self.path,timeout=15);db.row_factory=sqlite3.Row
        try:
            with db:yield db
        finally:db.close()

    def settings(self,payload):
        if type(payload.get('enabled')) is not bool or type(payload.get('interval_hours')) is not int or not 1<=payload['interval_hours']<=168:
            raise ValueError('Choose enabled/paused and a check interval of 1–168 hours')
        with self.db() as db:db.execute('UPDATE monitor_settings SET enabled=?,interval_hours=? WHERE id=1',(int(payload['enabled']),payload['interval_hours']))
        return self.status()

    def status(self, library_docs=None, indexed_ids=None, withdrawn_ids=()):
        with self.db() as db:
            settings=dict(db.execute('SELECT * FROM monitor_settings').fetchone())
            sources={r['product']:dict(r) for r in db.execute('SELECT * FROM monitor_sources')}
            run=db.execute('SELECT * FROM monitor_runs ORDER BY started DESC,rowid DESC LIMIT 1').fetchone()
            documents=[dict(json.loads(r['body']),event=r['event'],first_seen=r['first_seen'],last_seen=r['last_seen']) for r in db.execute('SELECT * FROM monitor_documents ORDER BY last_seen DESC,key LIMIT 3000')]
            section_states={r['product']:json.loads(r['body']) for r in db.execute('SELECT * FROM monitor_sections')}
            analyses={r['key']:json.loads(r['body']) for r in db.execute('SELECT * FROM monitor_analysis')}
        for document in documents:
            document['analysis']=analyses.get(document['key'])
            if document['analysis'] and document['analysis'].get('listing_fingerprint') and document['analysis']['listing_fingerprint']!=digest({k:v for k,v in document.items() if k not in ('event','first_seen','last_seen','analysis')}):
                document['analysis']=dict(document['analysis'],status='stale')
        if library_docs is not None:
            attach_library_status(documents, library_docs, indexed_ids or set(), withdrawn_ids)
        last=dict(run) if run else None
        return dict(settings=settings,last_run=last,next_check_epoch=(last['started']+settings['interval_hours']*3600 if last else time.time()) if settings['enabled'] else None,
            sources=[dict(product=p,label=PRODUCTS[p],url='https://www.npci.org.in/circulars/'+p,section_coverage=section_states.get(p),**{k:v for k,v in sources.get(p,{}).items() if k!='product'}) for p in self.products],documents=documents,
            schedule_note='Scheduled while this app is running. Missed checks run after restart. Checks monitor listing metadata, not silent edits to PDF bytes at unchanged URLs.')

    def record(self,product,raw):
        rows=parse_listing(raw,product);now=stamp()
        envelope=json.loads(raw)
        archive=self.root/'snapshots';archive.mkdir(exist_ok=True)
        (archive/(hashlib.sha256(raw).hexdigest()+'.json')).write_bytes(raw)
        with self.db() as db:
            baseline=db.execute('SELECT last_success FROM monitor_sources WHERE product=?',(product,)).fetchone()
            initial=not baseline or not baseline['last_success']
            discovered=[]
            for row in rows:
                old=db.execute('SELECT fingerprint,body FROM monitor_documents WHERE key=?',(row['key'],)).fetchone()
                if old and json.loads(old['body']).get('section')=='cancelled' and row['section']!='cancelled':
                    row.update(section='cancelled',reinstatement_review_required=True)
                fingerprint=digest(row)
                if old and old['fingerprint']==fingerprint:
                    db.execute('UPDATE monitor_documents SET last_seen=? WHERE key=?',(now,row['key']))
                    continue
                event='changed_listing' if old else 'baseline' if initial else 'new_listing'
                # Adding section metadata to the old connector's baseline is not
                # a newly published circular and must not enqueue thousands of AI calls.
                if old:
                    previous=json.loads(old['body'])
                    fields=('title','file_url','year','listed_update','availability')
                    if all(previous.get(k)==row.get(k) for k in fields) and not previous.get('sections'):
                        event='section_classified'
                if event in ('new_listing','changed_listing') and row['section'] not in ('cancelled','unclassified'):
                    discovered.append(row['key'])
                db.execute('INSERT INTO monitor_documents VALUES(?,?,?,?,?,?) ON CONFLICT(key) DO UPDATE SET body=excluded.body,fingerprint=excluded.fingerprint,last_seen=excluded.last_seen,event=excluded.event',
                    (row['key'],json.dumps(row),fingerprint,now,now,event))
                db.execute('INSERT INTO monitor_events(key,event,at,body) VALUES(?,?,?,?)',(row['key'],event,now,json.dumps(row)))
                if row['key'] in discovered and row['availability']=='public_pdf':
                    db.execute('INSERT OR REPLACE INTO monitor_analysis VALUES(?,?)',(row['key'],json.dumps(dict(status='pending',listing_fingerprint=fingerprint))))
            db.execute('INSERT INTO monitor_sources VALUES(?,?,?,?) ON CONFLICT(product) DO UPDATE SET last_attempt=excluded.last_attempt,last_success=excluded.last_success,error=NULL',(product,now,now,None))
            if isinstance(envelope,dict) and envelope.get('connector')=='playwright-sections-v1':
                coverage=dict(checked_at=now,sections=envelope['sections'],ignored_sections=envelope.get('ignored_sections',[]))
                db.execute('INSERT OR REPLACE INTO monitor_sections VALUES(?,?)',(product,json.dumps(coverage)))
        return len(rows)

    def _claim_check(self):
        key=uuid.uuid4().hex
        with self.db() as db:
            db.execute('BEGIN IMMEDIATE')
            if db.execute("SELECT 1 FROM monitor_runs WHERE status='running' AND started>?",(time.time()-1800,)).fetchone():raise ValueError('A source check is already running')
            db.execute("UPDATE monitor_runs SET status='interrupted' WHERE status='running'")
            db.execute('INSERT INTO monitor_runs VALUES(?,?,?,NULL)',(key,time.time(),'running'))
        return key

    def check(self):
        return self._run_check(self._claim_check())

    def _run_check(self,key):
        failures=0
        completed=False
        resources=contextlib.ExitStack();browser=None
        try:
            for product in self.products:
                try:
                    if self.fetcher is fetch:
                        if browser is None:
                            from npci_browser import BrowserCollector
                            browser=resources.enter_context(BrowserCollector(self.config.get('monitor_browser_channel','chrome')))
                        raw=json.dumps(browser.collect(product),ensure_ascii=False).encode()
                    else:raw=self.acquire(product)
                    self.record(product,raw)
                except Exception as exc:
                    failures+=1
                    message=failure_message(exc)
                    with self.db() as db:db.execute('INSERT INTO monitor_sources VALUES(?,?,NULL,?) ON CONFLICT(product) DO UPDATE SET last_attempt=excluded.last_attempt,error=excluded.error',(product,stamp(),message))
            completed=True
        finally:
            status='interrupted' if not completed else 'failed' if failures==len(self.products) else 'partial' if failures else 'completed'
            try:resources.close()
            finally:
                with self.db() as db:db.execute('UPDATE monitor_runs SET status=?,finished=? WHERE id=?',(status,stamp(),key))
        if self.analysis_dispatch:
            with self.db() as db:
                pending=[r['key'] for r in db.execute('SELECT key,body FROM monitor_analysis') if json.loads(r['body']).get('status')=='pending'][:3]
            if pending:
                try:self.analysis_dispatch(pending)
                except Exception:
                    import logging;logging.exception('Document analysis deferred; listing check results are preserved')
        return self.status()

    def acquire(self,product):
        if self.fetcher is fetch:
            from npci_browser import BrowserCollector
            with BrowserCollector(self.config.get('monitor_browser_channel','chrome')) as browser:
                return json.dumps(browser.collect(product),ensure_ascii=False).encode()
        url='https://www.npci.org.in/api/circulars/'+product
        raw=self.fetcher(url+'?pageNum=1&size=100')
        value=json.loads(raw);data=value.get('data') if isinstance(value,dict) else None
        if not isinstance(data,dict) or 'files' not in data:return raw
        total=data.get('totalCount');size=data.get('size')
        if type(total) is not int or not 1<=total<=10000 or type(size) is not int or not 1<=size<=100 or data.get('pageNum')!=1:
            raise ValueError('Invalid NPCI pagination metadata')
        files=list(data['files'])
        if len(files)!=min(size,total):raise ValueError('Incomplete first page')
        for page in range(2,(total+size-1)//size+1):
            reply=json.loads(self.fetcher(url+'?'+urllib.parse.urlencode(dict(pageNum=page,size=size))))
            part=reply.get('data',{})
            if part.get('totalCount')!=total or part.get('pageNum')!=page or part.get('size')!=size or len(part.get('files',[]))!=min(size,total-(page-1)*size):
                raise ValueError('Listing changed during pagination or page incomplete; retry later')
            files.extend(part['files'])
        return json.dumps(dict(items=files,item_count=total),ensure_ascii=False).encode()

    def start_check(self):
        # Claim before returning 202 so duplicate clicks/processes cannot report
        # that a second check started when the worker actually rejected it.
        key=self._claim_check()
        try:threading.Thread(target=self._run_check,args=(key,),daemon=True).start()
        except Exception:
            with self.db() as db:db.execute('UPDATE monitor_runs SET status=?,finished=? WHERE id=?',('interrupted',stamp(),key))
            raise
        return dict(started=True)

    def _safe_check(self):
        try:self.check()
        except ValueError:pass # Another process owns the durable check lease.

    def serve(self):
        def loop():
            while True:
                try:
                    state=self.status();run=state['last_run']
                    if self.due(state):self._safe_check()
                except Exception:
                    import logging;logging.exception('Source monitor scheduler failed')
                time.sleep(30)
        threading.Thread(target=loop,daemon=True).start()

    @staticmethod
    def due(state):
        if not state['settings']['enabled']:return False
        run=state['last_run']
        if not run:return True
        # A process that died mid-check must not postpone recovery for a full
        # interval. The durable lease still prevents overlapping active scans.
        if run['status']=='running':return time.time()>=run['started']+1800
        return time.time()>=state['next_check_epoch']

    def download(self,key):
        with self.db() as db:
            row=db.execute('SELECT body FROM monitor_documents WHERE key=?',(key,)).fetchone()
        if not row:raise ValueError('Update not found')
        item=json.loads(row['body'])
        if item.get('section') in ('cancelled','unclassified') or not item.get('section'):
            raise ValueError('This listing is withdrawn or its section is unverified. Run a successful section-aware check before intake.')
        if item['availability']!='public_pdf':raise ValueError('Public PDF unavailable. Obtain the official source separately; no content has been inferred.')
        if self.fetcher is fetch:
            from npci_browser import BrowserCollector
            with BrowserCollector(self.config.get('monitor_browser_channel','chrome')) as browser:raw=browser.download(item['file_url'],product=item['product'])
        else:raw=self.fetcher(item['file_url'],10*1024*1024)
        if not raw.startswith(b'%PDF-'):raise ValueError('The source did not return a PDF')
        archive=self.root/'downloads';archive.mkdir(exist_ok=True)
        (archive/(hashlib.sha256(raw).hexdigest()+'.pdf')).write_bytes(raw)
        return item,raw

    def analyse(self,key):
        from monitor_analysis import analyse_document
        with self.db() as db:
            row=db.execute('SELECT body FROM monitor_documents WHERE key=?',(key,)).fetchone()
        if not row:raise ValueError('Listing not found')
        original=json.loads(row['body']);fingerprint=digest(original)
        try:
            item,raw=self.download(key)
            result=analyse_document(item,raw,self.config)
            result.update(listing_fingerprint=digest(item),analysed_at=stamp())
        except Exception as exc:result=dict(status='unavailable',error=failure_message(exc),analysed_at=stamp(),listing_fingerprint=fingerprint)
        with self.db() as db:db.execute('INSERT OR REPLACE INTO monitor_analysis VALUES(?,?)',(key,json.dumps(result)))
        return result


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--once',action='store_true');parser.add_argument('--root');args=parser.parse_args()
    monitor=Monitor(args.root)
    if args.once: print(json.dumps(monitor.check(),ensure_ascii=False,indent=2))
    else:
        monitor.serve()
        while True:time.sleep(30)
