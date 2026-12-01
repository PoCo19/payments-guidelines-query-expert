"""Package only the active NPCI source release, never conversations or monitor data."""
import json
from pathlib import Path
import zipfile
from app import Engine
from graph_context import graph_status
from model_transport import local_json
from tools import document_pipeline as p
from tools.handoff import sha,verify_package


def main():
    config=p.read(p.ROOT/'config.json');source=p.resolve_data(config)
    if config.get('source_scope')!='npci':raise ValueError('Activate an NPCI-only release first')
    target=p.ROOT/'handoff/npci-20261127'
    if target.exists():raise ValueError('Archive exists; frozen archives are not overwritten')
    p.verify_sources(source);engine=Engine(config=dict(config,vector_backend='json'))
    graph=graph_status(engine)
    if graph['status']!='active':raise ValueError('Maintained graph is not valid')
    members={name:(source/name).read_bytes() for name in (*p.INPUTS,'corpus.json') if (source/name).is_file()}
    for name in p.read(source/'source_manifest.json')['hashes']:members['sources/'+name]=(source/'sources'/name).read_bytes()
    portable=dict(config,data_dir='data/releases/npci-submission-20261127',source_pack='data/source-originals',
        embedding_cache='data/embedding_cache.sqlite3',reranker_path='models/reranker',
        evidence_graph_path='data/releases/npci-submission-20261127/evidence_graph.json')
    p.write(p.ROOT/'config.npci.json',portable)
    installed=local_json(config['ollama_url']+'/api/tags',timeout=10)['models'];models={m['name']:m['digest'] for m in installed}
    target.mkdir(parents=True)
    with zipfile.ZipFile(target/'sources.zip','w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for name,raw in sorted(members.items()):
            info=zipfile.ZipInfo(name,(2026,11,27,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;z.writestr(info,raw)
    pinned=['config.npci.json','requirements-lock.txt','models/reranker/manifest.json','source_quality_flags.json','query_policies.json']
    manifest=dict(schema_version=1,release='npci-submission-20261127',source_scope='npci',
        review_status='NPCI-only development submission; independent answer acceptance pending.',
        corpus_fingerprint=engine.fingerprint,registry_fingerprint=engine.registry.fingerprint,graph_sha256=graph['fingerprint'],
        archive_sha256=sha((target/'sources.zip').read_bytes()),
        model_digests={config[k]:models[config[k]] for k in ('generation_model','embedding_model')},
        files={n:dict(sha256=sha(v),bytes=len(v)) for n,v in members.items()},
        reproducibility_files={n:sha((p.ROOT/n).read_bytes()) for n in pinned})
    p.write(target/'manifest.json',manifest);verify_package(target)
    print(json.dumps(dict(documents=len(engine.docs),pages=len(engine.pages),chunks=len(engine.parts),archive_bytes=(target/'sources.zip').stat().st_size)))

if __name__=='__main__':main()
