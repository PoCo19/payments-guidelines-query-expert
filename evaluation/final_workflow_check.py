"""Frozen final workflow checks with real local models and isolated work records."""
import hashlib
import json
import sys
import tempfile
import time
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from app import Engine,read_json
from conversations import ConversationStore
from work_items import WorkStore
from product_scope import number
from evaluation.ragas_runner import save


def main():
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--config',default='config.json')
    p.add_argument('--cases',type=Path,default=ROOT/'evaluation/final_20261203/workflow_cases.json')
    p.add_argument('--out',type=Path,required=True);args=p.parse_args()
    digest=hashlib.sha256(args.cases.read_bytes()).hexdigest()
    assert digest==args.cases.with_suffix('.sha256').read_text().strip()
    if args.out.exists():raise ValueError('Preserve existing results; choose a new output')
    args.out.mkdir(parents=True)
    engine=Engine(config=read_json(args.config))
    report=dict(dataset_sha256=digest,corpus=engine.fingerprint,rows=[],
                label='Development integration checks; no independent correctness score')
    with tempfile.TemporaryDirectory(dir=ROOT/'tmp',prefix='final-workflow-') as temp:
        conversations=ConversationStore(Path(temp)/'conversations.sqlite3')
        work=WorkStore(Path(temp)/'work.sqlite3')
        for case in read_json(args.cases)['cases']:
            row=dict(id=case['id'],case=case);start=time.monotonic()
            try:
                payload=dict(query=case.get('query',''),mode='generate',method='hybrid',rerank=True,
                    answer_style='auto',series=case.get('series',''),scope='related')
                if case['kind']=='conversation':
                    thread=conversations.create();answers=[]
                    for query in case['queries']:
                        current=conversations.get(thread['id'])
                        answers.append(conversations.answer(engine,dict(payload,query=query,
                            conversation_id=thread['id'],conversation_revision=current['revision'])))
                    other=conversations.create()
                    isolated=conversations.answer(engine,dict(payload,query=case['isolated_query'],
                        conversation_id=other['id'],conversation_revision=other['revision']))
                    row.update(results=answers,isolated_result=isolated)
                    (args.out/'conversation-export.md').write_text(conversations.export(thread['id']),encoding='utf-8')
                elif case['kind']=='impact':
                    ids=[]
                    for ref in case['references']:
                        found=[d['id'] for d in engine.docs if number(d['circular_number'])==ref
                            and d['series']=='UPI' and engine.eligible(d,'UPI','')]
                        if len(found)!=1:raise ValueError('Ambiguous or missing benchmark comparison source: '+ref)
                        ids+=found
                    item=work.create(dict(payload,kind='impact',document_ids=ids),engine)
                    item=work.generate(item['id'],item['revision'],engine)
                    row.update(item=item,result=item['draft']['result'])
                else:
                    row['result']=engine.answer(payload)
                response=row.get('result',{})
                responses=row.get('results',[response])
                if 'isolated_result' in row:responses=responses+[row['isolated_result']]
                row['citation_ids_resolve']=all(
                    x in {s['citation'] for s in answer.get('sources',[])}
                    for answer in responses for c in answer.get('claims',[]) for x in c.get('sources',[]))
                if case.get('expected_control')=='no_claims':row['control_pass']=not response.get('claims')
                if case.get('expected_control')=='clarification':row['control_pass']=response.get('response_status')=='clarification_needed'
                row['status']='ok'
            except Exception as exc:row.update(status='error',error=type(exc).__name__+': '+str(exc))
            row['seconds']=round(time.monotonic()-start,3)
            report['rows'].append(row);save(args.out/'capture.json',report)
            print(case['id'],row['status'],row.get('control_pass'),row['seconds'],flush=True)
    report['status']='complete';save(args.out/'capture.json',report)


if __name__=='__main__':main()
