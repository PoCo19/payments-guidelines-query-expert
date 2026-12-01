"""Compare saved runs without treating fluency or draft status as correctness."""
import argparse
import json
from pathlib import Path


def load(path):
    return json.loads(path.read_text(encoding='utf-8'))


def main():
    p=argparse.ArgumentParser()
    p.add_argument('before',type=Path)
    p.add_argument('after',type=Path)
    p.add_argument('--output',type=Path,required=True)
    a=p.parse_args()
    bm,am=(load(d/'metadata.json') for d in (a.before,a.after))
    for key in ('dataset_sha256','config_sha256','corpus','graph'):
        if bm[key]!=am[key]:raise ValueError('Comparison mismatch: '+key)
    model_ids=lambda meta:sorted((m['name'],m['digest']) for m in meta['models']['models'])
    if model_ids(bm)!=model_ids(am):raise ValueError('Models changed')
    if not all(m.get('snapshot_unchanged') and m.get('configuration_unchanged') for m in (bm,am)):
        raise ValueError('Run changed during capture')
    before={r['id']:r for r in load(a.before/'summary.json')}
    after={r['id']:r for r in load(a.after/'summary.json')}
    if before.keys()!=after.keys():raise ValueError('Different case sets')
    rows=[];details=[]
    for key in before:
        b,c=(load(d/(key+'.json')) for d in (a.before,a.after))
        row=dict(id=key,kind=b['kind'],before_seconds=b['seconds'],after_seconds=c['seconds'])
        details.append('## '+key)
        for arm,r in (('before',b),('after',c)):
            result=r.get('result',{})
            row[arm]=dict(error=r.get('error'),status=result.get('response_status'),citation_ids_resolve=r['citation_ids_resolve'],answer_characters=r['answer_characters'])
            details.append('\n### '+arm)
            if r['kind']=='checker':
                row[arm].update(supported=bool(r.get('kept')),expected_supported=r['expected_supported'],support_matches_expectation=bool(r.get('kept'))==r['expected_supported'],coverage=r.get('coverage',{}).get('status'),expected_findings=r['expected_findings'])
                details.append(json.dumps({k:r.get(k) for k in ('kept','flagged','checks','coverage')},ensure_ascii=False,indent=2))
            else:
                details.append('Status: '+str(result.get('response_status')))
                details.extend(c['text']+' ['+', '.join(c['sources'])+']' for c in result.get('claims',[]))
                details.append('Advisory: '+json.dumps(result.get('coverage_check'),ensure_ascii=False))
                details.append('Withheld: '+json.dumps(result.get('flagged_claims'),ensure_ascii=False))
        rows.append(row)
    report=dict(label='Development comparison; status/citation resolution is not answer correctness',rows=rows)
    a.output.mkdir(parents=True,exist_ok=False)
    (a.output/'comparison.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (a.output/'answers.md').write_text('\n\n'.join(details)+'\n',encoding='utf-8')
    print('Compared',len(rows),'cases')


if __name__=='__main__':main()
