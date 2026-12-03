# Guardrails in the final release

These are implemented controls, not a correctness guarantee. The UI puts detailed diagnostics behind Answer details and Source details; presentation cleanup did not disable the checks.

| Stage | Implemented control | Remaining limitation |
|---|---|---|
| Intake | NPCI provenance checks, source ownership, quality flags, separate candidate build, validation and rollback | OCR and metadata can still be wrong or incomplete |
| Lifecycle | Exact URL or verified complete product/reference/year/subject identity for withdrawn circulars | Older unresolved identities require reconciliation; absence from a listing is not proof of withdrawal |
| Question routing | Product/date/document filters, exact-reference matching, clarification for ambiguous references, no-evidence responses | It cannot resolve every ambiguous or misspelled question correctly |
| Conversations | Current-thread-only bounded history for intent resolution, fresh retrieval for facts | Old answers can still influence interpretation; distant turns may fall outside the context budget |
| Graph | Anchored quotes, source fingerprints, bounded traversal and eligible-document filters | Six topic groups only; proposed relationships are not independent authority |
| Generation | Source-only instructions and untrusted-input treatment, citation schema checks, scope/numeric/attribution checks | Prompt instructions and heuristics are imperfect defences |
| Claim repair | At most two existing repair attempts, retrieved eligible evidence only, support recheck | Repairs can fail; withheld or partial answers remain possible |
| Completeness | Advisory same-model review, with excerpt identities and distinct unavailable/invalid/no-issue states | The model can miss an omission or report a false conflict |
| Output | Escaped text, allowlisted answer blocks and cited table cells | A valid citation identifier establishes resolution, not semantic support |
| Saved work | Versioned answers, source/model/graph snapshots, editing resets approval and relevant changes require revalidation | Local names are not enterprise authentication |
| Operations | Localhost boundaries, request budgets, explicit model failures, isolated work records and staged source activation | No public multi-user hardening or unattended-business certification |

## What is evaluated

Software tests cover filters, citation handling, negative controls, intake, lifecycle and workflow state transitions. Fresh retrieval runs and captured real answers are retained in [the final evaluation](../evaluation/final_20261203/README.md). RAGAS uses the local Qwen judge and is an offline diagnostic. It does not certify the runtime or independently establish answer correctness.

## The next validation step

Have payments reviewers check source originals, expected answers, qualifications and graph relationships. Score a frozen unseen set and retain disagreements. Observe research tasks to measure corrections and time saved. These are real dependencies, not completed milestones. Further model or architecture changes should follow evidence from those checks.
