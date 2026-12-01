"""Identical frozen development probes for before/after runs; no automated correctness claim."""
import argparse
import hashlib
import json
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from app import Engine,read_json
from claim_check import check_claims
from research import check_answer_coverage
from request_runtime import CURRENT,Run
from work_items import WorkStore


def save(path,data):
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--cases',type=Path,default=ROOT/'evaluation/answer_quality_20261101/cases.json')
    p.add_argument('--config',type=Path,default=ROOT/'config.json')
    p.add_argument('--ids',nargs='*')
    a=p.parse_args()
    sha=lambda path:hashlib.sha256(path.read_bytes()).hexdigest()
    expected=a.cases.with_suffix('.sha256').read_text().strip()
    if sha(a.cases)!=expected:raise ValueError('Frozen dataset fingerprint mismatch')
    a.output.mkdir(parents=True,exist_ok=False)
    config=read_json(a.config);engine=Engine(config=config)
    with urlopen(config['ollama_url']+'/api/tags',timeout=10) as r:models=json.load(r)
    paths=list(ROOT.glob('*.py'))
    meta=dict(started=datetime.now(timezone.utc).isoformat(),dataset_sha256=expected,config_sha256=sha(a.config),corpus=engine.fingerprint,graph=engine.evidence_graph.fingerprint,models=models,code_hashes={s.name:sha(s) for s in paths},runner_sha256=sha(Path(__file__)),label='Development evidence only; AI-assisted expectations; independent review pending')
    try:meta['gpu']=subprocess.check_output(['nvidia-smi','--query-gpu=name,memory.used,utilization.gpu','--format=csv'],text=True).strip()
    except Exception as exc:meta['gpu_error']=type(exc).__name__
    save(a.output/'metadata.json',meta)
    # Isolate generated work items from the user's saved work.
    store=WorkStore(ROOT/'tmp'/('answer-quality-'+a.output.name+'.sqlite3'))
    rows=[]
    for case in read_json(a.cases)['cases']:
        if a.ids and case['id'] not in a.ids:continue
        start=time.monotonic();row=dict(id=case['id'],kind=case['kind'],group=case['group'])
        try:
            if case['kind']=='checker':
                token=CURRENT.set(Run(engine.config))
                try:
                    kept,flagged,checks=check_claims(engine,[case['claim']],case['sources'])
                    coverage=check_answer_coverage(engine,[case['claim']],case['sources'],dict(query=case['question'],entity='',requested_aspects=['rule','qualification']))
                    row.update(kept=kept,flagged=flagged,checks=checks,coverage=coverage,timing=CURRENT.get().report(),expected_supported=case['expected_supported'],expected_findings=case['expected_findings'])
                finally:CURRENT.reset(token)
            elif case['kind']=='impact':
                item=store.create(dict(kind='impact',**case['request']),engine)
                item=store.generate(item['id'],item['revision'],engine)
                row.update(item=item,result=item['draft']['result'])
            else:
                request=dict(mode='generate',method='hybrid',rerank=True,answer_style='auto',**case['request'])
                row.update(request=request,result=engine.answer(request))
        except Exception as exc:row.update(error=type(exc).__name__+': '+str(exc))
        row['seconds']=round(time.monotonic()-start,3)
        result=row.get('result',{})
        ids={s['citation'] for s in result.get('sources',[])}
        row['citation_ids_resolve']=all(s in ids for c in result.get('claims',[]) for s in c.get('sources',[])) if result else None
        row['answer_characters']=sum(len(c['text']) for c in result.get('claims',[])) if result else None
        save(a.output/(case['id']+'.json'),row)
        rows.append({k:row[k] for k in ('id','kind','group','seconds','citation_ids_resolve','answer_characters')})
        print(case['id'],result.get('response_status', 'accepted='+str(bool(row.get('kept'))) if case['kind']=='checker' else row.get('error')),row['seconds'],flush=True)
    meta.update(finished=datetime.now(timezone.utc).isoformat(),snapshot_unchanged=all(sha(ROOT/name)==value for name,value in meta['code_hashes'].items()),configuration_unchanged=sha(a.config)==meta['config_sha256'])
    save(a.output/'metadata.json',meta);save(a.output/'summary.json',rows)


if __name__=='__main__':main()
