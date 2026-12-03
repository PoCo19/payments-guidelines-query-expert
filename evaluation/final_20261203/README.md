# Final development evaluation, 3 December 2026

AI-assisted development evaluation, not independent acceptance.

The source release includes OC242. Models remain Qwen3.5 9B and Qwen3 embedding 0.6B. No runtime prompt, ranking or model was changed during these runs. The earlier printed-reference lookup fix was already active. All unsuccessful outcomes remain in the capture files.

## Retrieval baseline

Same frozen 50 questions, 44 positive and 6 negative. The positives contain 55 question-to-source anchors. Each arm uses the same corpus, budgets and route selection. Four retrieval variants rotate order after warm-up. Summary/comparison routes bypass reranking; per-route records are in retrieval.json.

| Method | Anchors found | Negative questions with no evidence | Median retrieval ms | Errors |
|---|---:|---:|---:|---:|
| bm25 | 55/55 | 6/6 | 15.0 | 0 |
| vector | 55/55 | 5/6 | 63.0 | 0 |
| hybrid | 55/55 | 5/6 | 78.0 | 0 |
| hybrid_reranked | 55/55 | 5/6 | 156.0 | 0 |

All four methods tie on expected-anchor coverage. Hybrid reranking adds latency on this set. Many questions name circulars, so this does not establish the best method for broad topic questions. A retrieval miss and a generated wrong answer are different outcomes.

## Graph on/off comparison

AI-assisted development set; graph and expected anchors co-designed. Not held-out, not independent correctness evaluation.

| Arm | Anchors found | Routing/filter controls | Errors |
|---|---:|---:|---:|
| baseline | 63/78 | 12/12 | 0 |
| graph | 73/78 | 12/12 | 0 |

This is the original 40-case maintained-graph development set rerun on current code, not a new held-out dataset or proof of answer improvement across the corpus. Full responses and each expected anchor are retained in graph/capture.json.

## Generated answers and local RAGAS

Captured 12 actual answers. Negative abstentions: 2/2. Retained substantive claims: 25; invalid citation IDs: 0; uncited claims: 0.

| Metric | Mean | Scored cases | Errors | Skipped cases |
|---|---:|---:|---:|---:|
| faithfulness | 0.950 | 10 | 0 | 2 |
| citation_support | 0.974 | 10 | 0 | 2 |
| factual_correctness | 0.521 | 8 | 0 | 4 |
| context_recall | 1.000 | 8 | 0 | 4 |
| context_precision | 0.853 | 8 | 0 | 4 |

The generator and judge are the same local model. Metric denominators differ: negatives use abstention checks, and the summary/comparison lack complete reference answers for reference-based scoring. Factual correctness compares against provisional short draft references and is not an accuracy percentage. High faithfulness does not establish completeness, correct applicability or usefulness. RAGAS is offline and does not run on every user question.

The ten substantive requests had a median of 8.93 seconds and nearest-rank p95 of 27.25 seconds. This small mixed sample includes eight focused questions, one summary and one comparison. It is not a capacity benchmark, a sustained warm p95 or a demonstrated latency improvement over the midterm. Cold-start cost was not separately measured. Model calls were local: paid inference API charges were zero; hardware and electricity were not measured.

### Retained findings

- RAG-030 returned a partial answer and flagged scope/qualification concerns. The full answer and evidence remain available.
- RAG-039 returned a comparison, but its completeness review was unavailable. A completed answer is not a successful completeness check.
- Reference answers remain AI-assisted. No expert correctness/completeness score or user time-saving claim is made.

## New workflow and challenge checks

Ten frozen development scenarios, including an additional isolated-thread request, produced 0 execution errors. Explicit negative/ambiguity controls: 4/5. Read workflows/capture.json for the actual responses, control definitions and remaining partial answers. Source and semantic correctness still require review.

See [retained findings](FINDINGS.md), [static dashboard](dashboard.html), and [the all-turn citation audit](workflow-citation-audit.json). The first graph run is retained in `graph-first-run/`; the sequential repeat in `graph/` is the primary result. Graph-on coverage was 73/78 in both; baseline coverage was 64/78 then 63/78.

## Reproduce and inspect

Use the final source package and matching model digests. Keep the source/graph configuration fixed, pause monitoring during measurement and run model workloads sequentially. Case files and SHA-256 fingerprints are preserved. The raw captures include the configuration, models, source identifiers and timings. Do not overwrite a previous run.

```powershell
.\.venv\Scripts\python.exe evaluation\midsem_check.py --base http://127.0.0.1:8765
.\.venv\Scripts\python.exe evaluation\ragas_runner.py capture --base http://127.0.0.1:8765 --config config.npci.json --out evaluation/my-run
.\.venv-eval\Scripts\python.exe evaluation\ragas_runner.py score evaluation/my-run/capture.json --metrics faithfulness,citation_support,factual_correctness,context_recall,context_precision
.\.venv\Scripts\python.exe evaluation\graph_pilot_eval.py --config config.npci.json --graph data/releases/npci-final-20261203/evidence_graph.json --dataset evaluation/graph_pilot_cases_v2.json --mode evidence
.\.venv\Scripts\python.exe evaluation\final_workflow_check.py --config config.npci.json --out evaluation/my-workflow-run
```

The legacy retrieval runner writes a new timestamped folder under output/midsem/evidence; its folder name does not make a new run historical. This release copies the complete fresh record here. Install the optional evaluation environment using setup-eval.cmd. The main application does not depend on RAGAS.

## Acceptance remains open

The separate 50-case human acceptance candidate is unreviewed and must be reconciled to the current NPCI-only scope before scoring. Automated results cannot close that gate. Reviewer validation, observed user tasks and task-time measurements remain pending. Guardrails and their limits are documented in ../../docs/FINAL_GUARDRAILS.md.
