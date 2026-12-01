# Answer-quality increment — 1 November 2026

This is a targeted development improvement, **not completion of answer-quality acceptance**. The observed change-brief error that called a referenced top-up provision newly introduced is no longer presented in the final run, its repeat or the browser check. The supported limit comparison remains. Other statements remain withheld and the brief is explicitly incomplete.

## What changed

| Area | Retained implementation | Boundary |
|---|---|---|
| Evidence context | Completeness checking uses the existing exact-text excerpt helper, with the same 2,400-character excerpt size as claim checking. Page and section metadata accompany excerpts; findings retain selected excerpt identifiers. | No text correction, new retrieval, larger model context or guarantee that every long table stays together. |
| Introduction versus reference | An existing support guard now flags an asserted introduction when a meaningful literal three-word phrase is attributed to another instruction in the cited text, without an explicit introduction statement supporting it. | A narrow uncertainty check, not an origin, amendment or supersession classifier. Paraphrases can escape it; genuine new implementations can require review. |
| Citation repair | The existing six-passage repair selection prioritises attached evidence, same-page companions, literal source labels and question/claim relevance. Relevant late passages can displace unrelated reference-list fragments. | Only already retrieved, eligible passages are considered. No source fetch, publisher priority or scope expansion. |
| Repair scope | Repair instructions restrict the correction to the faulty point and distinguish issue/reference/effective dates and referenced requirements. | Two repair attempts remain the maximum. Every repair is checked again; unsupported answers remain partial. |
| Advisory review | Intact evidence and explicit distinctions between dates, actions and table columns are supplied to the existing reviewer. | Same-model review remains noisy and can be unavailable. Findings are not independent verification. |

There are no hardcoded circular answers, product amounts or publisher precedence rules in these changes. Model configuration, corpus, embeddings, graph, retrieval, request budgets, UI, database formats and optional human sign-off are unchanged. The only response addition is retention of existing model-selected `evidence_ids` in advisory diagnostics; no endpoint or required client field changed.

## Changes tested and rejected

- The broader generation-prompt rewrite produced additional material without reliably resolving scope errors. It was reverted; the ordinary answer-generation prompt and automatic paragraphs/bullets/tables remain unchanged.
- An evidence-first checker response schema with reason labels did not reduce the three captured false acceptances in a 13-case probe. It was not installed.
- A shorter advisory-review prompt flagged four of five labelled real gaps, with one unavailable review, and still warned on all five labelled complete answers. It was not installed. The retained reviewer flagged all five gaps in that direct probe but also all five complete answers, so warning precision remains unresolved.
- The previously rejected second-pass reviewer remains disabled. No extra review model call was added.

## What was verified

The [frozen development pack and records](../evaluation/answer_quality_20261101/README.md) contain 30 cases: seven previous live scenarios, nine additional real-document questions, eight synthetic controls and six negative/ambiguous scenarios. Expectations are AI-assisted and not independently reviewed. Two added real-document cases originated as retrieval controls without authored reference answers; they are not counted as independently labelled answer-quality cases.

- Baseline, first candidate and final candidate: 30 cases each, with failures retained. Six affected cases were repeated on baseline and final code.
- Final software regression: **485 Python tests and all four JavaScript suites passed**.
- Fourteen real requests produced answers in both baseline and final runs. Each arm retained 34 claims, with **zero unresolved citation identifiers**. This is not a citation-support accuracy score. The other seven real requests abstained or asked for clarification.
- All nine checker controls (eight synthetic cases plus document instruction injection) matched their provisional support/rejection labels in baseline and final runs. This establishes no overall accuracy improvement because baseline already passed them.
- The synthetic issue-date/effective-date false advisory warning was absent in the final run and repeat. The genuine contradiction still produced a finding. A valid synthetic table answer still triggered a false warning.
- Both browser workflows were exercised in an isolated work database, including source inspection and evidence export. Existing user records were not used as test data.

The 30-case baseline took 331.438 seconds and the final run 295.719 seconds in aggregate. These mix generation, clarification and checker-only requests and include different cache/warm-up conditions; **they are not a throughput improvement claim or a controlled warm p95 measurement**. Answer-bearing requests ranged from 5.140–32.891 seconds in baseline and 4.719–30.391 seconds in the final run. Total retained answer text was 6,177 versus 6,103 characters; longer output was not used as a success criterion.

## Remaining limitations and decision

The broad UPI Lite explanation still overgeneralises offline operation and top-up authentication. The IPO response preserves the central distinction but still does not reliably retain its requested source history. The change brief still withholds four original draft statements. The payment-aggregator answer omits the ongoing net-worth maintenance qualification. These are preserved failures, not completed fixes.

Advisory reliability has **not** passed acceptance: among 21 real requests, the baseline had two unavailable checks and the final run had four. Timeouts and malformed conflict findings remain visible. One repeated broad explanation changed from `incomplete` to `draft` because the additional check was unavailable, not because the answer became correct. Neither state should be interpreted as approval.

**Decision:** retain the bounded development changes for their demonstrated source-handling and introduction-attribution benefit. Do not call the foundation perfected, claim a general answer-quality gain, or certify a release from these tests. Broad factual/completeness acceptance remains open. Independent review remains deferred as requested; GitHub publication has not been performed.

The next engineering priority is the remaining action-specific qualification leakage and recovery of supported history within existing budgets. Further checker experiments must be evaluated against both true gaps and complete answers before adoption. Do not add more prompt rules solely because a particular example fails.
