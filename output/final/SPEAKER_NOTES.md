# Speaker notes and rehearsal plan

Target: approximately 8 minutes plus a separately agreed live-demo slot. Five suggested speaker groups: slides 1-2, 3-4, 5-7, 8-10, 11-12. These assignments do not imply actual contributions.

## Slide 1: Payments Guidelines Query Expert

Our project addresses a payments research task. A question can depend on an introductory circular, a later amendment and a condition elsewhere. We built a local assistant that retrieves those sources and explains them with citations. The application is called Payments Research Desk. This presentation describes what works today, what the current evaluations establish and the limitations that still require independent review.

## Slide 2: The problem is interpreting scattered requirements

The user needs more than a matching sentence. They need the conditions that restrict a requirement and the source that introduced or amended it. A plausible answer with an incorrect date or scope can be misleading. We keep the implemented corpus NPCI-only so that the team can demonstrate a manageable end-to-end product. Reduced research effort is our intended benefit. We have not yet measured time saved against a manual task baseline.

## Slide 3: Two workflows share the same evidence engine

Ask a question is the everyday research flow. A conversation keeps the user’s follow-ups together. Understand a change starts with selected documents and provides a comparison. Saving and optional human sign-off concern an individual work item. They are separate from the benchmark used to evaluate the product. Neither approving an answer nor editing saved work retrains the model. The older cross-functional orchestration experiment is outside this submission.

## Slide 4: Fresh evidence enters every generated answer

The upper path prepares the library. The lower path runs for each answer. BM25 handles exact terminology, embeddings handle semantic similarity and the local reranker orders eligible candidates on applicable routes. Summary and comparison routes prioritize document coverage. The model proposes cited statements, then the support path validates them and may attempt bounded repair. We use pretrained models because the knowledge changes and must retain attribution; fine-tuning is not required to update documents.

## Slide 5: Chunks retain circular and page ownership

The register contains records even when text is unavailable. Converted does not mean every document is currently eligible: verified withdrawals are excluded during retrieval. Chunks never mix different circulars or pages. Markdown can still contain OCR errors, so source corrections require checking the original and rebuilding affected chunks. OC242 is a 22-page scanned source added through the versioned intake pipeline. Its transcription has an AI visual-review trail; independent source review remains pending.

## Slide 6: Graph assistance recovers selected related evidence

Graph assistance is part of the supported retrieval flow, with defined coverage. It uses source anchors rather than asking a model to invent unrestricted relationships. We retained it because selected development comparisons recovered missing evidence. We did not activate automatic whole-corpus expansion because a larger experiment showed no net retrieval gain. The relationships remain AI-assisted proposals awaiting independent review. This is a measured engineering choice, not a claim that graph retrieval universally improves every answer.

## Slide 7: Source monitoring feeds a controlled intake process

Playwright reads the public product pages and their published sections, including pagination. The monitor tracks new and changed listing metadata. Qwen can provide an advisory briefing, but it does not approve a withdrawal or activate a new source. Withdrawals use exact identity checks and do not remove a whole amendment family. Access is intermittent, as the two preserved runs show. The current monitor cannot detect a PDF silently replaced behind an unchanged URL and listing metadata.

## Slide 8: A question leads to an inspectable source

This is a genuine browser result, not a mocked answer. The user can read the response, click a citation and inspect the passage beside it. The final UI keeps detailed diagnostics collapsed while retaining actual incomplete or unavailable states. During verification this question exposed a reference-label mismatch between OC 242 and 242. We fixed whole-reference normalization and added tests for suffix identity, ambiguity and filters. No source text or embeddings changed for that lookup fix. This one example is not an accuracy result.

## Slide 9: Retrieval coverage ties on the original 50 questions

The four retrieval methods use identical questions and the same corpus. All find the expected passages on this relatively explicit-reference-heavy set. Reranking increases retrieval time without improving measured anchor coverage here. Summary and comparison routes bypass it, so this table is not a pure ranking test for every case. The graph comparison uses a separate development set with graph on and off. Both evaluations measure passage recovery, not whether the final answer is correct or complete.

## Slide 10: Answer evaluation shows support and remaining gaps

These are provisional metric means, not an overall accuracy percentage. Ten cases have substantive answers. Eight have suitable draft references; summary, comparison and negatives explain different denominators. The same Qwen model generates and judges, which can share mistakes. RAG-030 remained incomplete and the RAG-039 completeness review was unavailable. Additional workflow checks passed four of five predefined negative controls. The instruction override was rejected, but a cited rebuttal violated the expected no-claims response. An isolated vague follow-up also answered too broadly. These are retained limitations, not acceptance passes. Independent source and answer review is still required.

## Slide 11: Guardrails preserve scope and source attribution

We distinguish deterministic controls from model judgments. Scope filters and citation-ID resolution are software checks. Claim support and advisory completeness also use the local language model and can be wrong. The system can withhold unsupported statements and attempt bounded repairs, but it cannot guarantee correctness. Saved-work versions retain provenance and invalidate approval when relevant sources change. Local reviewer names provide attribution only. Public multi-user deployment would need a separate authentication and operational-hardening effort.

## Slide 12: The final build supports a reproducible demonstration

The engineering foundation is suitable for a supervised capstone demonstration. It does not justify unattended compliance decisions. The next priorities are evidence review and practical task evaluation, not automatically larger models or more agents. We preserved historical experiments and failed outcomes so the results can be audited. The repository includes setup instructions and a source archive; colleagues rebuild vectors locally. The team still needs to supply actual individual contributions, complete an outside-user trial, record a backup demo and rehearse within the allotted time.

## Demo sequence

1. Open Ask a question and select UPI. Ask the OC242 purpose question.
2. Click a citation and open its source page. Explain the difference between discovery and indexing.
3. Ask a follow-up in the same thread. Open a different conversation to show separation.
4. Open a saved change summary and inspect source attribution. Explain optional human sign-off.
5. Show Source updates using the saved status, including the last-check date. Do not promise a live website check will always succeed.

Prepare a backup screen recording and keep the actual answer states intact. Complete a timed rehearsal; do not claim that this script has already been rehearsed.
