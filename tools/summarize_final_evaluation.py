"""Aggregate saved final results without converting missing checks into successes."""
import hashlib
import json
import math
import statistics
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'evaluation/final_20261203'
def read(path):return json.loads(Path(path).read_text(encoding='utf-8'))
def percentile(values,p):return sorted(values)[max(0,math.ceil(len(values)*p)-1)] if values else None


def main():
    retrieval=read(OUT/'retrieval.json')
    capture=read(OUT/'answer_capture/capture.json')
    score_path=next((OUT/'answer_capture').glob('scores-*/scores.json'))
    score=read(score_path)
    if any(v['pending'] for v in score['summary'].values()):raise ValueError('RAGAS scoring is unfinished')
    graph=read(OUT/'graph/capture.json')
    workflows=read(OUT/'workflows/capture.json')
    if graph['status']!='complete' or workflows['status']!='complete':raise ValueError('Evaluation is unfinished')
    positives=[r for r in capture['rows'] if r.get('sample') and not r['sample']['checks']['expected_abstention']]
    negatives=[r for r in capture['rows'] if r.get('sample',{}).get('checks',{}).get('expected_abstention')]
    timings=[r['wall_seconds'] for r in positives]
    claims=[c for r in positives for c in r['raw_response'].get('claims',[])]
    controls=[r for r in workflows['rows'] if 'control_pass' in r]
    result=dict(date='3 December 2026',label='AI-assisted development evaluation, not independent acceptance',
        retrieval={k:v['summary'] for k,v in retrieval['runs'].items()},
        retrieval_snapshot_unchanged=retrieval['snapshot_unchanged'],
        graph=graph['summary'],graph_valid=graph['benchmark_valid'],
        ragas=score['summary'],ragas_version=score['ragas_version'],same_model_judge=score['same_model_as_generator'],
        answers=dict(captured=len(capture['rows']),capture_errors=sum(r['status']!='ok' for r in capture['rows']),
            substantive=len(positives),negative_abstained=sum(r['sample']['abstained'] for r in negatives),negative_cases=len(negatives),
            claims=len(claims),invalid_citations=sum(len(r['sample']['checks']['invalid_citations']) for r in positives),
            uncited_claims=sum(r['sample']['checks']['uncited_claims'] for r in positives),
            median_positive_seconds=statistics.median(timings),p95_positive_seconds=percentile(timings,.95),
            status_counts={v:sum(r['raw_response'].get('response_status')==v for r in capture['rows']) for v in sorted({r['raw_response'].get('response_status','unknown') for r in capture['rows']})}),
        workflow=dict(cases=len(workflows['rows']),errors=sum(r['status']=='error' for r in workflows['rows']),
            controls_passed=sum(r['control_pass'] for r in controls),controls=len(controls)),
        corpus={k:capture['application_stats'][k] for k in ('documents','converted','pages','chunks','graph_assistance')})
    (OUT/'metrics.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    lines=['# Final development evaluation, 3 December 2026','',result['label']+'.','',
       'The source release includes OC242. Models remain Qwen3.5 9B and Qwen3 embedding 0.6B. No runtime prompt, ranking or model was changed during these runs. The earlier printed-reference lookup fix was already active. All unsuccessful outcomes remain in the capture files.','',
       '## Retrieval baseline','', 'Same frozen 50 questions, 44 positive and 6 negative. The positives contain 55 question-to-source anchors. Each arm uses the same corpus, budgets and route selection. Four retrieval variants rotate order after warm-up. Summary/comparison routes bypass reranking; per-route records are in retrieval.json.','',
       '| Method | Anchors found | Negative questions with no evidence | Median retrieval ms | Errors |','|---|---:|---:|---:|---:|']
    for name,r in result['retrieval'].items():lines.append(f"| {name} | {r['anchors_found']}/{r['anchors_expected']} | {r['negative_empty']}/{r['negative_cases']} | {r['median_ms']} | {r['failures']} |")
    lines+=['','All four methods tie on expected-anchor coverage. Hybrid reranking adds latency on this set. Many questions name circulars, so this does not establish the best method for broad topic questions. A retrieval miss and a generated wrong answer are different outcomes.','',
      '## Graph on/off comparison','',graph['caveat'],'','| Arm | Anchors found | Routing/filter controls | Errors |','|---|---:|---:|---:|']
    for name,r in result['graph'].items():lines.append(f"| {name} | {r['anchors_found']}/{r['anchors_expected']} | {r['control_passed']}/{r['control_cases']} | {r['errors']} |")
    lines+=['','This is the original 40-case maintained-graph development set rerun on current code, not a new held-out dataset or proof of answer improvement across the corpus. Full responses and each expected anchor are retained in graph/capture.json.','',
      '## Generated answers and local RAGAS','',f"Captured {len(capture['rows'])} actual answers. Negative abstentions: {result['answers']['negative_abstained']}/{len(negatives)}. Retained substantive claims: {len(claims)}; invalid citation IDs: {result['answers']['invalid_citations']}; uncited claims: {result['answers']['uncited_claims']}.",'',
      '| Metric | Mean | Scored cases | Errors | Skipped cases |','|---|---:|---:|---:|---:|']
    for name,r in result['ragas'].items():lines.append(f"| {name} | {r['mean']:.3f} | {r['scored']} | {r['errors']} | {r['skipped']} |")
    lines+=['','The generator and judge are the same local model. Metric denominators differ: negatives use abstention checks, and the summary/comparison lack complete reference answers for reference-based scoring. Factual correctness compares against provisional short draft references and is not an accuracy percentage. High faithfulness does not establish completeness, correct applicability or usefulness. RAGAS is offline and does not run on every user question.','',
      f"The ten substantive requests had a median of {result['answers']['median_positive_seconds']:.2f} seconds and nearest-rank p95 of {result['answers']['p95_positive_seconds']:.2f} seconds. This small mixed sample includes eight focused questions, one summary and one comparison. It is not a capacity benchmark, a sustained warm p95 or a demonstrated latency improvement over the midterm. Cold-start cost was not separately measured. Model calls were local: paid inference API charges were zero; hardware and electricity were not measured.",'',
      '### Retained findings','',
      '- RAG-030 returned a partial answer and flagged scope/qualification concerns. The full answer and evidence remain available.',
      '- RAG-039 returned a comparison, but its completeness review was unavailable. A completed answer is not a successful completeness check.',
      '- Reference answers remain AI-assisted. No expert correctness/completeness score or user time-saving claim is made.',
      '', '## New workflow and challenge checks','',
      f"Ten frozen development scenarios, including an additional isolated-thread request, produced {result['workflow']['errors']} execution errors. Explicit negative/ambiguity controls: {result['workflow']['controls_passed']}/{result['workflow']['controls']}. Read workflows/capture.json for the actual responses, control definitions and remaining partial answers. Source and semantic correctness still require review.",'',
      '## Reproduce and inspect','',
      'Use the final source package and matching model digests. Keep the source/graph configuration fixed, pause monitoring during measurement and run model workloads sequentially. Case files and SHA-256 fingerprints are preserved. The raw captures include the configuration, models, source identifiers and timings. Do not overwrite a previous run.', '',
      '```powershell',
      '.\\.venv\\Scripts\\python.exe evaluation\\midsem_check.py --base http://127.0.0.1:8765',
      '.\\.venv\\Scripts\\python.exe evaluation\\ragas_runner.py capture --base http://127.0.0.1:8765 --config config.npci.json --out evaluation/my-run',
      '.\\.venv-eval\\Scripts\\python.exe evaluation\\ragas_runner.py score evaluation/my-run/capture.json --metrics faithfulness,citation_support,factual_correctness,context_recall,context_precision',
      '.\\.venv\\Scripts\\python.exe evaluation\\graph_pilot_eval.py --config config.npci.json --graph data/releases/npci-final-20261203/evidence_graph.json --dataset evaluation/graph_pilot_cases_v2.json --mode evidence',
      '.\\.venv\\Scripts\\python.exe evaluation\\final_workflow_check.py --config config.npci.json --out evaluation/my-workflow-run',
      '```','',
      'The legacy retrieval runner writes a new timestamped folder under output/midsem/evidence; its folder name does not make a new run historical. This release copies the complete fresh record here. Install the optional evaluation environment using setup-eval.cmd. The main application does not depend on RAGAS.','',
      '## Acceptance remains open','',
      'The separate 50-case human acceptance candidate is unreviewed and must be reconciled to the current NPCI-only scope before scoring. Automated results cannot close that gate. Reviewer validation, observed user tasks and task-time measurements remain pending. Guardrails and their limits are documented in ../../docs/FINAL_GUARDRAILS.md.']
    (OUT/'README.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')


if __name__=='__main__':main()
