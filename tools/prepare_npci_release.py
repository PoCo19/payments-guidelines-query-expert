"""Create a reversible NPCI-only candidate using the existing build/activation gates."""
import argparse
import json
import shutil
from pathlib import Path
from tools import document_pipeline as p
from npci_scope import is_npci


def prepare(active_path, name):
    active_path = Path(active_path).resolve()
    config = p.read(active_path); base = p.resolve_data(config)
    target = p.release_path(name)
    if target.exists(): raise ValueError('Release already exists; use build/status to resume.')
    p.verify_sources(base)
    original = p.read(base/'index.json')
    docs = [d for d in original if is_npci(d)]
    ids = {d['id'] for d in docs}
    if not docs: raise ValueError('No verified NPCI source provenance found.')
    pages = [json.loads(x) for x in (base/'all_circular_pages.jsonl').read_text(encoding='utf-8-sig').split('\n') if x.strip()]
    pages = [x for x in pages if x['document_id'] in ids]
    target.mkdir(parents=True)
    # Imported NPCI inventories/Markdown are preserved. Intake files are retained
    # only when owned by a retained document; removed sources stay in baseline.
    allowed_intake = {str(d.get(k,'' )).removeprefix('sources/') for d in docs for k in ('source_file','local_pdf')}
    hashes = {}
    for relative, digest in p.read(base/'source_manifest.json')['hashes'].items():
        if relative.startswith('intake/') and relative not in allowed_intake: continue
        dest = target/'sources'/relative; dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(base/'sources'/relative,dest); hashes[relative]=digest
    p.write(target/'index.json',docs)
    (target/'all_circular_pages.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in pages),encoding='utf-8')
    for filename in ('feature_rules.json','review_annotations.json'):
        if (base/filename).exists(): shutil.copy2(base/filename,target/filename)
    if (base/'intake_quality.json').exists():
        quality=p.read(base/'intake_quality.json');quality['pages']=[x for x in quality.get('pages',[]) if x['document_id'] in ids]
        p.write(target/'intake_quality.json',quality)
    p.write(target/'source_manifest.json',dict(hashes=hashes,policy='NPCI-only source copies; previous release preserved.'))
    p.write(target/'corpus.json',dict(schema_version=1,release=name,documents=len(docs),pages=len(pages),
        status='candidate',source_scope='npci',snapshot='NPCI source snapshots; consult individual acquisition dates',
        excluded_documents=[d['id'] for d in original if d['id'] not in ids]))
    graph=Path(config.get('evidence_graph_path','pilot/upi_extended_graph_v3.json'))
    if not graph.is_absolute(): graph=p.ROOT/graph
    if graph.is_file():
        shutil.copy2(graph,target/'evidence_graph.json');config['evidence_graph_path']=str(target/'evidence_graph.json')
    config.update(source_scope='npci',data_dir=str(target),reference_graph_enabled=False)
    config.pop('reference_graph_path',None)
    p.write(target/'candidate_config.json',config);p.write(target/'previous_config.json',p.read(active_path))
    actions=[dict(id=d['id'],action='excluded_from_npci_release') for d in original if d['id'] not in ids]
    state=dict(status='prepared',created_at=p.stamp(),active_config=str(active_path),baseline=str(base),
        previous_config_sha256=p.sha(active_path.read_bytes()),baseline_inputs=p.input_hashes(base),
        candidate_inputs=p.input_hashes(target),candidate_config_sha256=p.sha((target/'candidate_config.json').read_bytes()),
        previous_config_copy_sha256=p.sha((target/'previous_config.json').read_bytes()),actions=actions)
    p.write(target/'intake_state.json',state)
    return dict(release=name,retained=len(docs),pages=len(pages),excluded=actions)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--config',default='config.json');parser.add_argument('--release',required=True)
    args=parser.parse_args();print(json.dumps(prepare(args.config,args.release),indent=2))
