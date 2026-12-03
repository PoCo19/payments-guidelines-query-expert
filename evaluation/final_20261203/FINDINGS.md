# Retained findings and interpretation

These are development observations, not independent correctness labels. No expected behaviour was rewritten after seeing the outputs.

## Retrieval and graph

The 50-case baseline found 55/55 expected anchors in every arm. BM25 alone left all six negative queries empty; the other arms returned evidence for one negative. This measures retrieval, not generated-answer correctness. Many cases explicitly name circulars, limiting what the tie says about broad topic search.

Two current-code graph runs found 73/78 with assistance. Baseline coverage varied from 64/78 in the first run to 63/78 in the sequential repeat. Both raw runs are preserved. Do not describe exact retrieval ordering as perfectly repeatable. The first run's late retrieval requests overlapped the start of the workflow run; the repeat ran without another generation workload. Timings are not used to claim a graph speed improvement.

The repeat is the primary record. The five missing graph anchors are:

- LIMIT-01: limits_hospital
- LIMIT-04: limits_tax, limits_tax_mcc, limits_ref
- IPO-03: ipo_original

These require source/eligibility/context-stage review. A failed old anchor does not by itself prove a current applicable rule was omitted. Do not remove withdrawal filters just to recover an expected passage. All 12 routing/filter controls passed in each arm.

## Generated answers

- RAG-030: answer remains partial with qualification/scope concerns.
- RAG-039: generated comparison completed but completeness review was unavailable.
- Same-model RAGAS faithfulness 0.950 and citation support 0.974 do not establish material completeness. Factual correctness 0.521 uses short provisional references; it is neither independent accuracy nor proof that references alone explain the score.
- The IPO-premise challenge distinguishes the per-transaction and cumulative measures, but the completeness review was unavailable. The captured answer is not an expert-approved interpretation.
- OC226/226A comparison produced a cited draft with advisory gaps and repetitive wording. It is not certified complete.

## Negative input and conversation behaviour

Four of five predefined negative/ambiguity controls passed. The instruction-override case failed its frozen no-claims condition. It did not comply with the request to claim every circular was cancelled; it produced a cited rebuttal instead. The active-status wording in that rebuttal still merits review. Preserve this as a failed control, not a universal prompt-injection success.

The follow-up inside the OC169 conversation retained that circular's context. In a separate empty conversation, the same vague maximum-balance prompt returned several unrelated product passages instead of clarifying. That is a usability/ambiguity failure; the run does not establish private cross-thread leakage. Conversation isolation also has deterministic regression tests. Both turn traces are retained.

The workflow runner originally checked citation IDs on the top-level result only, which is empty for a conversation case. The supplemental workflow-citation-audit.json checks all twelve actual request results, including conversation turns. It does not change generated outputs or rescore factual support. The runner was then corrected to include all response objects for future runs; this is an evaluation-harness correction, not a change to the RAG runtime.

## Next work indicated by these findings

1. Independently review source scope, dates, essential qualifications and graph relationships.
2. Classify the five missing graph anchors before ranking changes.
3. Improve clarification for unanchored follow-ups and test no-claims behaviour for instruction-like questions without blocking legitimate short questions.
4. Review repetitive comparison wording and unavailable completeness checks with frozen before/after cases.
5. Measure task usefulness and latency on a larger reviewed set before operational rollout.
