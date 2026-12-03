Payments Guidelines Query Expert

Final capstone report - 3 December 2026

Team T27: Aryan Sinha, Umang Singh Chauhan, Varghese C, Preetha S Nair, Neha Pandey

## Problem, users and delivered scope

Payments professionals must interpret requirements spread across circulars, amendments and related guidance. Finding a relevant sentence can still leave a material qualification unanswered. Our local research assistant helps product, operations and compliance teams in banks and fintechs ask a question, read a cited explanation and inspect the supporting source. Reduced research effort is the intended benefit; user time savings have not yet been measured.

Payments Guidelines Query Expert is the capstone title. Payments Research Desk is the application. The final implemented corpus is NPCI-only. Earlier RBI experiments remain historical records, and the separate cross-functional orchestration experiment is outside this submission. The app does not establish legally effective rules, make compliance decisions or deploy business actions.

| Workflow | Implemented behaviour |
|---|---|
| Ask a question | Natural answers with citations, current-thread follow-ups, source inspection and export. |
| Understand a change | Compare selected documents, retain attribution and distinguish documented requirements from proposed actions. |
| Supporting tools | Saved work with optional human sign-off, document library, monitored source discovery and staged intake. |

## What changed since midterm

The final build adds bounded graph-assisted retrieval, grounded conversations, the change-summary workflow and browser-backed source monitoring. It also adds versioned intake, source repairs, retrieval/support regressions and a clearer interface. Human sign-off on one saved answer remains separate from benchmark evaluation. We retained failed experiments and excluded automatic whole-corpus graph expansion, contextual-retrieval changes and structured-evidence synthesis where benefit was not established.

## Data and chunking

The packaged release contains 1,922 inventory records, 1,563 converted documents, 4,848 page records and 14,167 chunks. Converted counts precede runtime withdrawal exclusions. Missing or unusable text remains an inventory gap, not invented evidence. OC242 is included as a 22-page scanned document with an AI visual-review trail; independent source review is pending.

Each chunk stays within one circular and one page. Recognised headings and clauses guide splitting. Long blocks use up to 220 words with 35-word overlap. Document IDs, headings and neighbour links retain ownership. Markdown can still contain OCR mistakes, so corrections require checking the original and rebuilding the affected embeddings.


<!-- page break -->

## System design and engineering choices

Preparation: source registration and extraction review, attributed chunks, keyword/vector indexes, metadata and graph validation, then explicit activation. Answering: question and scope, fresh retrieval, ranking and bounded evidence assembly, local generation, citation/support checks, and an inspectable answer.

| Module | Reason for inclusion | Trade-off |
|---|---|---|
| BM25 and Chroma embeddings | Find exact references and semantically related passages. | Semantic similarity can retrieve irrelevant neighbours. |
| SQLite metadata and links | Retain identity, filters, pages and relationships. | Metadata and dates may be incomplete. |
| Local MiniLM reranker | Order candidates for applicable question routes. | Adds computation; original 50-case coverage ties without it. |
| Maintained graph assistance | Recover selected related clauses and qualifications. | Bounded coverage and proposed links need review. |
| Qwen generation and checks | Explain evidence and reject some unsupported claims. | Same-model checks can share errors. |
| Versioned intake and saved work | Preserve source releases, edits, evidence and decisions. | Human review and operating context remain necessary. |

The graph contains 55 anchors and 13 relationships across six UPI topic groups. It respects scope filters and strict-document bypasses. Changed source anchors produce degraded status. Numbering families, explicit references and shared topics do not prove supersession. Documents without graph links remain searchable. The broader automatic graph experiment was not selected after a larger comparison showed no net anchor gain.

## Conversation and change-summary flows

Follow-ups use bounded recent exchanges from the current conversation to resolve intent. Earlier model answers are untrusted context, not source evidence. Every factual answer retrieves again. Change summaries start with selected sources and preserve each document’s attribution. Saved work keeps versioned drafts and fingerprints. Editing an approved answer or changing relevant source state requires revalidation before reuse.

## Models and deployment

The browser frontend uses HTML, CSS and JavaScript with a Python server. Ollama serves Qwen3.5 9B and Qwen3 embedding 0.6B. MiniLM reranking runs locally through ONNX. The context window is 16,384 tokens, output limit 3,072 tokens and evidence budget 18,000 characters. Models are pretrained without fine-tuning. Local serving avoids paid inference APIs; hardware and electricity costs remain. The tested laptop has an RTX 5070 Ti GPU with 12 GB VRAM. Public multi-user hosting is outside the verified deployment.


<!-- page break -->

## Fresh final-version evaluation

On 3 December 2026 we reran the frozen 50-question retrieval pack, captured twelve real generated answers for local RAGAS scoring, compared graph assistance on/off and exercised current workflow/challenge cases. These are AI-assisted development datasets with saved configuration/source fingerprints and failures. They are not independently reviewed or held-out acceptance results.

| Method | Evidence found | Empty negatives | Median ms |
|---|---|---|---|
| bm25 | 55/55 | 6/6 | 15.0 |
| vector | 55/55 | 5/6 | 63.0 |
| hybrid | 55/55 | 5/6 | 78.0 |
| hybrid + reranker | 55/55 | 5/6 | 156.0 |

The 50 questions contain 44 positives and six negatives. Some positives need more than one passage, giving 55 question-to-source anchors. All retrieval variants tie on this set. Reranking increases retrieval latency without improving this anchor measure. Many cases name circulars, and summary/comparison routes bypass reranking. This does not establish that BM25 is always best or that the final answers are correct.

Graph on: 73/78 anchors. Graph off: 63/78. This is a separate 40-case maintained-graph development comparison on current code. Both runs found 73/78 with graph assistance; the first baseline found 64/78 and the sequential repeat found 63/78. The set and graph were co-designed, so this is development evidence.

## Generated-answer diagnostics

| Metric | Mean | Scored cases |
|---|---|---|
| Faithfulness | 0.950 | 10 |
| Citation support | 0.974 | 10 |
| Factual correctness | 0.521 | 8 |
| Context recall | 1.000 | 8 |
| Context precision | 0.853 | 8 |

All twelve application responses were captured. Both negative questions abstained. The ten substantive answers retained 25 claims with 0 unresolved citation identifiers. RAGAS scored faithfulness and citation support on ten cases, and reference-based metrics on eight. Negative cases and incomplete summary/comparison reference answers explain the different denominators. All metric failures and skipped cases remain in the saved scoring records.

The same local Qwen model generated and judged. Draft reference answers are short and unreviewed, so factual correctness is a diagnostic mean, not a percentage of correct answers. RAG-030 remained incomplete; RAG-039 produced a comparison with an unavailable completeness review. High faithfulness alone does not establish material completeness or correct applicability.

Ten additional workflow scenarios had no execution errors, but only four of five predefined negative/ambiguity controls passed. An instruction override produced a cited rebuttal instead of the expected no-claims response. An isolated vague follow-up answered too broadly; the same-thread follow-up retained its circular context. These findings remain open.

The ten substantive requests had a median of 8.93 seconds and nearest-rank observed p95 of 27.25 seconds. This small mixed sample does not establish sustained warm performance or an improvement over the midterm. Cold-start cost and hardware energy cost were not measured.


<!-- page break -->

## Guardrails and operational behaviour

| Control | What it does and its limit |
|---|---|
| Source eligibility | NPCI provenance, extraction checks and exact-document withdrawal exclusion. Unresolved legacy matches remain visible. |
| Scope and history | Product/date/document filters, clarification and current-thread-only history. Ambiguity handling is imperfect. |
| Claims and citations | Citation-ID validation, numeric/scope/attribution checks, same-model support review and at most two bounded repair attempts. |
| Completeness advisory | Retains supporting excerpts and distinguishes unavailable, invalid and no-issue outcomes. It can miss gaps or raise false warnings. |
| User verification | Source reader, exports, saved versions and optional human sign-off. Local reviewer names are not enterprise authentication. |

Source updates checks twelve NPCI product pages, including consolidated and cancelled sections where published. A complete scan at 13:06 IST on 3 December recorded 2,344 listings with 12/12 products successful; an earlier run refreshed only 4/12. Failed checks retain prior snapshots. Scheduling requires a running server, and discovery does not automatically index a document. Silent PDF replacement behind unchanged listing metadata is not currently detected.

## Reproducibility and final handoff

GitHub contains the application, pinned runtime requirements, source archive, graph manifest, evaluation records and setup instructions. Teammates restore the source package and rebuild vectors locally. Model weights, databases, conversations, private configuration and temporary files remain outside Git. The final source-package restoration reconstructed matching corpus and graph fingerprints. Regression logs and a static evaluation dashboard accompany the release; the dashboard is a saved-run view, not continuous production monitoring.

## Limitations and next evidence

Independent review is still required for expected answers, material qualifications and graph relationships. The separate 50-case acceptance candidate remains unscored and needs reconciliation to the current NPCI-only scope. Prioritise source/date repairs and answer failures before changing models. Observe payments colleagues completing real research tasks to measure corrections and time saved. Wider deployment needs authentication, operational monitoring and failure recovery checks appropriate to that environment.

Before the final hand-in, the team must confirm actual individual contributions, complete outside-user validation, prepare a backup recording and rehearse. Speaker assignments are suggested for narration only and do not establish who implemented each component. The project supports a supervised capstone demonstration; unattended compliance decisions remain outside its validated use.

## Evidence references

Repository: github.com/PoCo19/payments-guidelines-query-expert. Current evidence: evaluation/final_20261203/README.md and its captures, metrics.json, regression logs and dashboard. Product reasoning: docs/PRODUCT_DOCUMENT.md and docs/team/PROJECT_FLOW.md. Controls: docs/FINAL_GUARDRAILS.md. Source package: handoff/npci-20261203/manifest.json. Submitted midterm files remain unchanged as historical records.
