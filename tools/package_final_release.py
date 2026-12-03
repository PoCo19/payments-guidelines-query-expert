"""Freeze the final NPCI source handoff without model weights or user records.

Run once from the release worktree with its reviewed config.json active.
The prior November archive remains unchanged.
"""
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from app import Engine
from graph_context import graph_status
from model_transport import local_json
from tools import document_pipeline as pipeline
from tools.handoff import sha, verify_package


def main():
    config = pipeline.read(ROOT/'config.json')
    source = pipeline.resolve_data(config)
    target = ROOT/'handoff/npci-20261203'
    if target.exists():
        raise ValueError('Frozen package already exists; never overwrite a published archive')
    if config.get('source_scope') != 'npci':
        raise ValueError('NPCI scope is required')
    pipeline.verify_sources(source)
    engine = Engine(config=dict(config, vector_backend='json'))
    graph = graph_status(engine)
    if graph['status'] != 'active':
        raise ValueError('Maintained graph is not valid')
    members = {n:(source/n).read_bytes() for n in (*pipeline.INPUTS, 'corpus.json') if (source/n).is_file()}
    for name in pipeline.read(source/'source_manifest.json')['hashes']:
        members['sources/'+name] = (source/'sources'/name).read_bytes()
    relative = 'data/releases/npci-final-20261203'
    portable = dict(config, data_dir=relative, source_pack='data/source-originals',
        embedding_cache='data/embedding_cache.sqlite3', reranker_path='models/reranker',
        evidence_graph_path=relative+'/evidence_graph.json', monitor_auto_analysis=True)
    portable.pop('reference_graph_path', None)
    for name in ('config.npci.json','config.example.json'):
        pipeline.write(ROOT/name, portable)
    installed = local_json(config['ollama_url']+'/api/tags', timeout=10)['models']
    digests = {m['name']:m['digest'] for m in installed}
    target.mkdir(parents=True)
    with zipfile.ZipFile(target/'sources.zip', 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for name, raw in sorted(members.items()):
            entry = zipfile.ZipInfo(name, (2026,12,3,0,0,0))
            entry.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(entry, raw)
    pinned = ['config.npci.json','requirements-lock.txt','requirements-acquisition.txt',
              'models/reranker/manifest.json','source_quality_flags.json','query_policies.json',
              'source_status/npci_withdrawals.json']
    manifest = dict(schema_version=1, release='npci-final-20261203', source_scope='npci',
        review_status='Final capstone development release; independent answer acceptance pending',
        corpus_fingerprint=engine.fingerprint, registry_fingerprint=engine.registry.fingerprint,
        graph_sha256=graph['fingerprint'], archive_sha256=sha((target/'sources.zip').read_bytes()),
        model_digests={config[k]:digests[config[k]] for k in ('generation_model','embedding_model')},
        files={n:dict(sha256=sha(raw),bytes=len(raw)) for n,raw in members.items()},
        reproducibility_files={n:sha((ROOT/n).read_bytes()) for n in pinned})
    pipeline.write(target/'manifest.json', manifest)
    verify_package(target)
    print(json.dumps(dict(documents=len(engine.docs),pages=len(engine.pages),chunks=len(engine.parts),
        archive_bytes=(target/'sources.zip').stat().st_size, fingerprint=engine.fingerprint),indent=2))


if __name__ == '__main__':
    main()
