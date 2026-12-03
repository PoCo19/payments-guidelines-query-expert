> Updated evaluation is available in [the final run records](../evaluation/final_20261203/README.md). The assessment below preceded those new runs; historical numbers are retained as such.

# Evaluation and guardrails: current assessment

Checked on 3 December 2026 against the isolated Payments Research Desk preview, its configuration, runtime modules and saved experiment records. The active library is NPCI-only. Older experiments may include a broader corpus; their results must retain their original date and scope.

## What we can say

The project has a tested RAG application, reproducible development experiments, an exercised RAGAS evaluator and several runtime controls. It does **not** yet have independently established overall answer accuracy or an approved supervised-pilot score. Passing software tests, finding a passage, resolving a citation and giving a complete correct answer are four different outcomes.

### Evaluation inventory

| Evidence | What was actually measured | Finding and limitation |
|---|---|---|
| Original 50 questions, 3 October | BM25, vector, hybrid and hybrid + reranking, on the same frozen UPI-focused pack | 44 positive + 6 negative questions; 55 question-to-source anchors. All four methods found 55/55 anchors. BM25 returned no evidence for 6/6 negatives; the other variants did so for 5/6. This is retrieval evidence, not 100% answer accuracy. Several routes bypass reranking. |
| Maintained graph ablation, 24 October engineering record | Graph on/off across 144 development questions, 234 expected anchors | On: 223/234; off: 211/234 in this run; 12 gained, zero lost. Eleven misses remained. Earlier off runs found 212, so do not silently mix runs. References are AI-assisted, and answer correctness was not scored by this anchor test. |
| Later 144-case retrieval comparison, 27 October | Bounded amendment-context recovery; both arms already used the maintained graph | 223/234 in both arms, no lost anchors. This does not measure Graph RAG's contribution. |
| RAGAS 12-case pilot, 4 October | Real answers scored offline by local Qwen3.5 9B | Faithfulness 0.967 over 10 cases; citation support 0.924 over 10; reference-based correctness 0.375 over 8. These are metric means, not percentages of independently correct answers. The same model generated and judged, and references were incomplete. There were 44 successful applicable metric scores, not 44 questions. Two negatives abstained. |
| Frozen 30-case answer-quality pack, 1 November | Before/after/repeat generation and checker controls | 21 real requests + 9 direct checker controls. Fourteen real requests had answers in both arms; each arm retained 34 claims with zero unresolved citation IDs. Nine controls matched provisional support labels in both arms. Some attribution handling improved; material omissions and false-positive/failed advisory checks remained. |
| Conversation development pack, 28 November | Seven follow-up reference/routing cases, repeat and selected live answers | Follow-up resolution was exercised, including topic switches and a deliberately corrupted prior answer. This is not seven independently correct financial answers. Incomplete answers and imperfect acknowledgement of prior mistakes were retained. |
| Software and browser regression | Rendering, escaping, scope controls, intake, recovery, workflows, source access and exports | Current rerun: 562 Python tests (23.593 seconds) and seven JavaScript suites passed. These are engineering checks, not a model correctness score. |
| Separate 50-case workflow acceptance candidate | 20 questions, 10 change briefs, 20 negative/ambiguous/control cases | Prepared but **not independently reviewed or scored for acceptance**. Two challenge cases are legitimate short/misspelled queries, so not all 20 should abstain. Its source snapshot predates NPCI-only scope and must be reviewed/re-versioned for the intended release. |

The proposed zero-critical-error, 27/30 correct and materially complete answers, all 20 reviewed control behaviours, 95% claim support and warm p95 targets remain **targets**, not achievements. New sources such as OC242 have not been included in a new full answer-quality benchmark. No single defensible current-product accuracy percentage exists.

## Active runtime controls

| Stage | Control and purpose | Practical limit |
|---|---|---|
| Source intake | NPCI issuer/official URL scope; extraction checks; original/source identity; candidate build/validation before activation; versioned rollback | Does not establish perfect OCR, legal applicability or complete website coverage. Scanned PDFs need reviewed extraction. |
| Source lifecycle | Confirmed exact-identity withdrawals excluded from new retrieval and intake; suffixes do not withdraw an entire circular family | Legacy matching audit remains unresolved for some older records. URL listing status does not prove the contents are unchanged. |
| Question and retrieval scope | Product/date/document filters, reference ambiguity handling, strict-document routes and abstention when evidence is absent | Not a universal gibberish classifier. Some unrelated questions can retrieve payment passages before generation declines them. Broad unfiltered queries may include irrelevant candidates. |
| Conversation | Only the selected conversation supplies bounded recent questions and answer snapshots for reference resolution; generation uses freshly retrieved source evidence | Prior AI text is not documentary evidence. Reference rewriting can still lose nuance; older history may be trimmed. |
| Graph assistance | Maintained source-anchored links, bounded traversal and filters; source fingerprints; degraded/fallback behaviour if links are invalid | 55 anchors and 13 proposed relationships across six UPI topic groups, not whole-corpus coverage. Automatic corpus expansion remains disabled/not selected. |
| Generation | Evidence-only instructions; structured claims and allowed citation IDs; source text treated as untrusted data | Instructions do not eliminate hallucination or prompt injection. The model may omit or misinterpret qualifications. |
| Claim support | Citation resolution, numeric/source checks, scope and table/attribution heuristics, same-model assessment against exact evidence excerpts | A matching number alone does not prove a rule. Model judgements and heuristics have both false acceptances and false rejections. |
| Bounded repair | At most two repair attempts across withheld claims; only eligible retrieved evidence; repaired text checked again | Repairs can remain unresolved or consume time. They do not guarantee completeness. |
| Completeness advisory | One bounded same-model omission/conflict review, with excerpt identities; unavailable, invalid and no-issue outcomes distinct | Advisory only. Saved tests show false warnings, missed gaps and timeouts; it is not an independent verifier. |
| Rendering and operations | Escaped text and allowlisted answer structures; request budgets; explicit model-outage results; saved versions and source/config fingerprints | Local reviewer names are attribution, not enterprise authentication. This is not certified for unattended decisions or public multi-user operation. |

Current model configuration: Qwen3.5 9B generation, Qwen3 embedding 0.6B, Chroma, 16,384-token context and 3,072 maximum output tokens; 18,000-character evidence budget. Claim checks and reranking are enabled. Context-enriched BM25 and structured-evidence synthesis remain off by default; they are not new active protection layers.

The UI cleanup changes **presentation only**. A separate lookup defect found during the browser check was also fixed: whole printed references such as "OC 242" now match "242", while amendment suffixes, product/date filters and ambiguity controls remain distinct. Five new regression tests cover that handling; no source text or embeddings were changed. Normal answers retain citations and at most a concise incomplete-answer status. Detailed warnings, withheld claims, coverage and timings remain under Answer details, in saved results and in exports. Source provenance sits under Source details. No runtime check was switched off and no old failure record was rewritten.

## Source updates: what works now

The existing scheduler and isolated Playwright collector check 12 NPCI product pages. Supported circular, consolidated and cancelled sections are discovered from page metadata; all listing pages must validate before that product snapshot is accepted. AI briefing uses the existing local model on bounded extractable PDF text. AI does not decide withdrawals or approve indexing.

On 3 December, the first verification refreshed 4/12 products; eight responses failed JSON parsing. A focused UPI/RuPay probe then completed, followed by a full repeat with **12/12 successful products, 2,344 listings and zero page errors**, finished at **13:06 IST**. Both runs are preserved. This demonstrates recovery and intermittent access, not guaranteed future availability. The exact cause of the transient invalid responses is not established.

The preview's scheduler is **paused**, and automatic AI briefings are disabled in its configuration. Manual checks work. When enabled, scheduling runs only while the server is running; no operating-system background scheduler was installed.

Discovery and indexing remain separate: find listing → download/extract → inspect/correct → build candidate and embeddings → validate → activate. OC242 completed that intake path earlier in this preview. The final filtered-question check exposed a printed-reference lookup mismatch, now fixed with five regression cases. A fresh UPI-filtered OC242 purpose question then returned 18 excerpts and a cited answer in 38.1 seconds; this is an integration observation, not an accuracy score. Other discoveries are not automatically searchable. Monitoring does not currently detect a PDF changed in place when its URL and listing metadata stay identical. Removed listings are not automatically interpreted as withdrawals.

## Recommended presentation claims

Use: “An NPCI document research assistant with cited answers, follow-up conversations, document comparison and monitored source discovery. We evaluated retrieval and generated answers separately, retained failed cases and added runtime support controls.”

Avoid: “100% accurate,” “all NPCI documents are current,” “every claim is verified,” “Graph RAG covers every circular,” or “RAGAS independently certified the system.”

Before reporting a new answer-quality score: freeze the current NPCI release, update the acceptance candidate to its scope, have a payments reviewer validate expectations against originals, run it once under controlled load, and report completeness, citation support, refusals and latency separately. Human sign-off on an individual saved answer is a different workflow from this evaluation.

## Evidence and code pointers

- `evaluation/INITIAL_50_QUESTIONS.md`, `output/midsem/evidence/20261003T172349Z/retrieval.json`
- `evaluation/engineering_20261024/graph-comparison.json`, `docs/ENGINEERING_CLOSEOUT_20261024.md`
- `evaluation/product_maturity_20261027/README.md`
- `evaluation/ragas_runs/README.md`, `evaluation/RAGAS_EVALUATION.md`
- `evaluation/answer_quality_20261101/README.md`, `docs/ANSWER_QUALITY_20261101.md`
- `evaluation/answer_aware_threads_20261128/README.md`, `evaluation/pilot_acceptance_20261020/manifest.json`
- Runtime: `app.py`, `claim_check.py`, `claim_repair.py`, `scope_guard.py`, `research.py`, `conversation_context.py`, `graph_context.py`, `npci_scope.py`, `npci_browser.py`, `npci_monitor.py`, `source_lifecycle.py` and `work_items.py`.
- This audit's local evidence: `tmp/presentation-audit-20261203/` (both monitor runs, response probe, screenshots and test logs). Runtime and screenshot files are ignored by Git; they have not been published.
