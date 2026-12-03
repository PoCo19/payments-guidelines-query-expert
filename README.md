# Payments Guidelines Query Expert

**Application: Payments Research Desk.** [Final slides, report and narration](output/final/START_HERE.md) · [Fresh evaluation](evaluation/final_20261203/README.md) · [Guardrails](docs/FINAL_GUARDRAILS.md)

A local, evidence-grounded research assistant for NPCI circulars. Ask questions, continue a saved conversation, inspect cited sources, and compare documents. The active submission covers **NPCI only**. It does not determine authoritative compliance or guarantee that every current rule has been collected.

Start with [the teammate guide](TEAM_START_HERE.md), [Windows setup](HOW_TO_RUN.md), and [the project flow](docs/team/PROJECT_FLOW.md).

## What users can do

- **Ask a question:** receive an answer grounded in the indexed circulars. Automatic formatting supports paragraphs, lists and tables.
- **Continue a conversation:** reopen earlier questions, ask grounded follow-ups, inspect each turn's sources, export or delete the thread. Every factual answer retrieves evidence again.
- **Understand a change:** choose a revised document and comparison sources to prepare a cited change summary.
- **Saved work:** retain an individual answer or brief for editing, export and optional human sign-off. This is separate from conversation history and evaluation.
- **Source updates:** check 12 official NPCI product listings on a configurable schedule, inspect new/changed listings, and download available PDFs into staged intake.

## Current implementation

The 3 December NPCI-only package includes OC242 and contains **1,922 inventory records, 1,563 converted documents before withdrawal exclusions, 4,848 page records and 14,167 chunks**. Inventory records without usable text are not silently treated as evidence. The eight RBI directions from the earlier expansion are excluded from this active release and its source package. Historical source releases and experiment records are preserved for rollback and reproducibility.

The existing RAG engine combines BM25, Qwen3 0.6B embeddings, Chroma, local reranking and bounded graph-assisted retrieval. Qwen 3.5 9B generates answers with citation/support checks and advisory completeness review. The maintained graph supports its curated coverage; automatic whole-corpus graph expansion remains excluded. No model change, new dependency or larger context budget is introduced here.

The monitor uses isolated Playwright Chrome collection and the existing local Qwen model for advisory briefings. It distinguishes regular, consolidated and withdrawn sections. Verified withdrawals are excluded from new retrieval; unresolved older identities are visible for review. See [exact pages, setup and limitations](docs/NPCI_BROWSER_MONITOR.md).

The monitor's first scan establishes a baseline. It checks listing metadata, not silent edits to PDF bytes behind unchanged URLs. Scheduling runs only while the app is running; failures and last-success times are visible. Downloads require extraction review, index build and explicit activation before they enter answer retrieval. Scanned/empty PDFs can be quarantined. No external messages or automatic business actions are sent.

Follow-ups use bounded recent questions and displayed answers to resolve context; earlier model answers are not factual evidence. See [answer-aware conversations and context limits](docs/ANSWER_AWARE_CONVERSATIONS.md). Ambiguous questions can require clarification. Saved turns retain the question, resolved query, source excerpts and corpus/model/graph identifiers. Editing or saving work does not make an answer correct.

## Run and reproduce

Follow [HOW_TO_RUN.md](HOW_TO_RUN.md). The current source package is `handoff/npci-20261203/` with `config.npci.json`:

```powershell
.\.venv\Scripts\python.exe tools\handoff.py restore --npci
.\.venv\Scripts\python.exe app.py embed --config config.npci.json
.\.venv\Scripts\python.exe tools\handoff.py verify --npci
.\.venv\Scripts\python.exe app.py serve --config config.npci.json
```

Open **http://127.0.0.1:8765/**. Existing local `config.json` takes precedence when using `run.cmd`; the fresh-checkout default also points to the NPCI package. The December release includes the NPCI-only source package, conversations, browser monitoring and presentation cleanup. Model weights, generated indexes, uploaded files, conversations and personal saved work stay out of Git.

## Verification and limits

The final run passed **562 Python tests and seven JavaScript suites**. All four retrieval variants recovered **55/55 expected anchors** on the original 50-case development set. The separate graph repeat recovered **73/78 with graph assistance versus 63/78 without**. Twelve real answers were captured and scored using local RAGAS. These are development diagnostics, not independent accuracy. Additional challenge checks passed four of five predefined controls; failures and missing anchors remain documented. See [records, definitions and limitations](evaluation/final_20261203/README.md).

[November implementation and evidence](docs/NPCI_SUBMISSION_20261128.md) records software checks, live conversation results, actual website checks and remaining limitations. Software regression success does not establish factual answer accuracy. Independent payments evaluation remains pending. Completeness warnings, unavailable checks and preserved generation failures must remain visible.

[1 November answer-quality work](docs/ANSWER_QUALITY_20261101.md) and the [October product-maturity results](docs/PRODUCT_MATURITY_20261028.md) remain relevant historical development evidence. Older RBI/mixed-source evaluations and mid-sem deliverables describe earlier scope; they are not current NPCI-only acceptance results.

## Project documentation

- [How it works](docs/team/PROJECT_FLOW.md) and [concepts in plain language](docs/team/CONCEPTS.md).
- [Using the application](docs/team/USING_THE_APP.md) and [contributing](CONTRIBUTING.md).
- [Current project status](PROJECT_STATUS.md).
- [Document intake mechanics and rollback](docs/DOCUMENT_INTAKE.md); historical RBI examples are outside the current source boundary.
- [Initial 50-question catalogue](evaluation/INITIAL_50_QUESTIONS.md) and [RAGAS evaluation](evaluation/RAGAS_EVALUATION.md).
- [Historical source repair and graph decision](docs/SOURCE_REPAIR_AND_GRAPH_DECISION_20261014.md).
- [Earlier mid-sem submission](output/midsem/START_HERE.md), retained as historical materials.

The separate UPI Feature Workspace implementation and data are retained, but it is outside the current submission. Independent human acceptance remains pending. See [release and teammate update notes](docs/GITHUB_UPDATE_20261201.md).
