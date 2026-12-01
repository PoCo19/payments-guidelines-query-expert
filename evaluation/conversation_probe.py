"""Repeat frozen follow-up resolution probes with the configured local model.

This records resolution, not factual answer accuracy. It does not modify user
conversations or activate documents. Run as python -m evaluation.conversation_probe.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time
from types import SimpleNamespace
from unittest.mock import patch
from model_transport import local_json
from conversations import resolve_question


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--cases',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--config',type=Path,default=Path('config.json'))
    parser.add_argument('--case-ids',type=int,nargs='+')
    parser.add_argument('--generate',action='store_true',help='Also retrieve and generate an answer; no user conversation is changed')
    args=parser.parse_args()
    if args.output.exists():raise ValueError('Keep prior results; choose a new output path')
    pack=json.loads(args.cases.read_text(encoding='utf-8'))
    config=json.loads(args.config.read_text(encoding='utf-8'))
    rules=json.loads((Path(config['data_dir'])/'feature_rules.json').read_text(encoding='utf-8'))
    engine=SimpleNamespace(config=config,registry=SimpleNamespace(rules=rules),fingerprint=pack['history'][-1]['corpus_fingerprint'])
    if args.generate:
        from app import Engine
        engine=Engine(config=config)
    report=dict(dataset_sha256=hashlib.sha256(args.cases.read_bytes()).hexdigest(),runtime_sha256=hashlib.sha256(Path('conversations.py').read_bytes()).hexdigest(),model=config['generation_model'],context_length=config['context_length'],rows=[])
    report['context_module_sha256']=hashlib.sha256(Path('conversation_context.py').read_bytes()).hexdigest()
    for case in pack['cases']:
        if args.case_ids and case['id'] not in args.case_ids:continue
        request=dict(pack['history'][-1]['request'],query=case['query'])
        started=time.monotonic()
        raw=[];context={}
        def capture(*a,**kw):
            reply=local_json(*a,**kw);raw.append(reply);return reply
        with patch('conversations.local_json',side_effect=capture):
            resolved,clarification,decision=resolve_question(engine,request,pack['history'],context)
        row=dict(case,resolved_query=resolved,clarification=clarification,decision=decision,seconds=round(time.monotonic()-started,3),context=context,resolver_output=raw)
        if args.generate and resolved:
            row['answer_result']=engine.answer(dict(request,query=resolved))
            row['total_seconds']=round(time.monotonic()-started,3)
        report['rows'].append(row)
        args.output.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
        print(json.dumps({k:v for k,v in row.items() if k not in ('answer_result','resolver_output')},ensure_ascii=False),flush=True)


if __name__=='__main__':main()
