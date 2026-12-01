# NPCI-only submission: implementation and verification

Updated 28 November 2026. The requested three changes are implemented locally. GitHub publication and independent answer acceptance are not included in this completion.

## 1. NPCI-only library

The active release is `npci-submission-20261127`: **1,921 inventory records, 1,562 searchable documents, 4,826 page records and 14,060 chunks**. The eight RBI directions are excluded from its metadata, searchable text and vector index. Original NPCI circulars may themselves mention RBI; those passages are preserved exactly.

Source provenance determines eligibility, not the presence of “NPCI” in the title. Intake requires an NPCI issuer and official NPCI HTTPS source URL. The engine rejects a mixed-source release under the NPCI configuration. Activation and rollback cannot silently switch this app to a mixed-source configuration. Earlier releases and experiments remain historical records; routine rollback between NPCI releases remains supported.

The index was built and activated using the existing staged pipeline. All **14,060 vectors were reused from verified matching cache entries; zero new embeddings were computed**. Generation/embedding models, budgets and retrieval algorithms are unchanged. The maintained graph validates against the new release: 55 anchors, 13 relationships, with the existing AI-assisted review status. This does not expand graph coverage.

The portable package is [handoff/npci-20261127](../handoff/npci-20261127/manifest.json), paired with [config.npci.json](../config.npci.json). [HOW_TO_RUN.md](../HOW_TO_RUN.md) covers restoration, model checks, embedding build and startup. Fresh-checkout defaults now select NPCI; an existing personal `config.json` is preserved and must be checked when upgrading. The package contains source inputs and the matching graph, not model weights, user conversations or generated vector databases.

## 2. NPCI source-monitoring agent

**29 November update:** live requests now return HTTP 403 for all 12 connectors. The successful scans below are historical. See [current access diagnosis and recovery](SOURCE_MONITOR_ACCESS_20261129.md); unattended monitoring is not currently verified.

**Source updates** checks the public listings for UPI, RuPay, AePS, BHIM Aadhaar, CTS, e-KYC Setu, e-RUPI, IMPS, NACH, NETC, NFS and Others. It uses the official site's structured listing endpoint and follows validated pagination. This deterministic connector is more predictable for discovery than asking a language model to browse and guess what changed.

```mermaid
flowchart LR
  A[Scheduled or manual check] --> B[Fetch all listing pages]
  B --> C[Validate and save snapshot]
  C --> D[Baseline or new/changed listing]
  D --> E[Download public PDF and preview]
  E --> F[Review extraction and provenance]
  F --> G[Prepare, build and explicitly activate]
  G --> H[Searchable NPCI library]
```

- Default: **12 hours while the app is running**, configurable from 1–168 hours, with pause and Check now. No Windows Task Scheduler task was installed. Missed scheduled checks run after restart; an interrupted scan's lease expires after 30 minutes before recovery can retry it.
- The first successful scan establishes a baseline. Later new/changed listing metadata produces events; unchanged entries do not create duplicate events. Listing removal is not interpreted as withdrawal.
- Each product retains its last successful check and any later error. Empty, malformed or incomplete pagination responses are failures, not evidence that no circulars were published. Official-host checks also apply to redirects and downloaded PDFs.
- The completed live scan found **2,344 listing records across 12 connectors**. These include historical/unavailable records and cross-product listings; they are neither unique newly published circulars nor newly indexed documents. A second live scan also completed.
- Public PDFs enter the existing intake preview. They are not automatically activated. In the browser test, OC169A downloaded successfully but extracted as thin/scanned text and was flagged alongside a duplicate warning. This correctly prevented pretending that a download was a successful fresh ingestion.

The agent monitors **listing metadata**, not silent PDF-content changes at unchanged URLs, every page on the NPCI website, or restricted member-only publications. A website/API change can require a connector repair. OCR/source review remains necessary for scanned documents. No external notifications or account-manager matching are included.

State lives separately in `data/monitor/`: SQLite records plus hashed response snapshots. Run `python npci_monitor.py --once` for a manual command-line scan; serving the app starts its scheduler. Avoid running multiple application instances against the same personal data directory.

## 3. Grounded conversations

The question screen now supports **New conversation, saved conversation selection, reopen, delete and Export thread**. Each turn stores the original question, resolved question, filters, answer, source excerpts and corpus/model/graph identifiers in a separate local SQLite database. This is distinct from **Saved work**, which retains a selected answer or change brief for editing and optional sign-off.

```mermaid
flowchart LR
  A[New question or follow-up] --> B[Resolve from recent user questions]
  B --> C{Clear scope?}
  C -->|No| D[Ask for clarification]
  C -->|Yes| E[Retrieve from current NPCI library]
  E --> F[Existing generation and evidence checks]
  F --> G[Save turn with its source snapshot]
```

The [answer-aware follow-up increment](ANSWER_AWARE_CONVERSATIONS.md) now uses up to four completed question-and-answer exchanges within a bounded prompt. Literal document references and corpus feature vocabulary handle simple references; a bounded local-model rewrite handles other contextual wording. **Previous assistant answers identify conversational references but are never supplied as factual source evidence.** Displayed statement/bullet/table-row structure is included, and the original follow-up is retained alongside the rewrite. A topic switch is searched independently; filter changes do not silently inherit old scope. The resolved query is visible. Every factual answer goes through the existing retrieval and checking path.

Verified example: after asking about UPI OC169, “What is the wallet balance limit in that circular?” became “What is the wallet balance limit in UPI OC169?” and retrieved supporting passages again. “What changed in OC169A?” retained UPI context without assuming a relationship from the suffix. An unrelated weather question produced no factual answer. Multiple possible circular references require clarification.

Citation identifiers are scoped to individual turns. Export includes answers, evidence and limitations. Saved excerpts remain historical snapshots; opening the source reader uses the current library. A corpus change warns on the next answer. Concurrent submissions use revision/running-turn guards; interrupted work is marked failed after restart while earlier turns remain. Deletion is permanent after confirmation. These records are local persistence, not enterprise authentication or shared multi-user chat.

This is bounded research conversation, not unrestricted conversational memory. Some follow-ups still require a complete question, especially references to unseen answer bullets, multiple documents, or unclear topic changes.

## 4. What was tested

| Check | Observed outcome |
|---|---|
| Full Python regression | **515 passed**; includes existing RAG/workflows plus scope, conversation, monitor, recovery and rollback cases |
| JavaScript checks | **Five suites passed**, including monitor escaping, unavailable downloads, filtering and unsaved schedule edits |
| Frozen source package | Archive/file hashes, corpus, registry and maintained graph verified |
| Isolated restore | Reconstructed matching sources and fingerprints in a separate folder, using the existing Python environment |
| Active vector index | Ready; 14,060 cache hits during build |
| Live website checks | All 12 connectors completed; baseline and repeat recorded |
| Local model conversation | Four turns saved, including an unrelated negative case; prior failures preserved |
| Browser | Reopen, follow-up, source reader, turn-specific citations, monitoring/filtering, download-to-intake handoff and final layout inspected; no JavaScript console errors observed |
| Export | HTTP Markdown export contained both browser-test turns, resolved question, cited claims and source excerpts |

Evidence and code fingerprints are saved in [evaluation/npci_submission_20261128](../evaluation/npci_submission_20261128/README.md). This was not a fresh operating-system install or independent answer-quality benchmark. A real newly published circular was not awaited; new/changed discovery events were exercised with deterministic replay fixtures. No synthetic fixture was activated into the real corpus.

## 5. Remaining limitations and next step

The first live resolver unnecessarily asked for clarification; prompt changes alone did not fix it. Literal reference resolution fixed the demonstrated follow-ups. The first cold browser request also hit an embedding timeout and showed keyword evidence fallback. Both failures are retained.

The underlying generation/checking limitations remain: two live answers carried potentially-incomplete warnings; another completeness review was unavailable. The OC169A output also expanded AFA incorrectly as “Authentication Factor Authentication”; its retrieved excerpt says “additional factor authentication”. Some advisory findings compared unrelated scope or treated a preserved source typo as a substantive conflict. These are recorded failures, not independently accepted answers. This increment does not certify current limits, effective dates or applicability.

For the submission, demonstrate **question → follow-up → citation**, followed by **source check → reviewed intake preview**. Explain why discovery, extraction review and activation are separate. Keep independent source/answer evaluation as a visible pending item. Prepare updated presentation materials from this current flow; older mid-sem decks still describe historical scope. Publish the verified code/package to GitHub only as a separately requested step.
