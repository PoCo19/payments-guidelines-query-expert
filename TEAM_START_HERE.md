# Start here: Payments Guidelines Query Expert

This guide is for teammates joining the project for the first time. You do not need to understand the code before reading it.

We are building a local research assistant for people working with payment guidelines. It finds relevant document passages, uses a language model to explain them, and attaches citations so a person can check the evidence. The active library contains only NPCI circulars across its products. RBI directions are outside this submission.

**Current status: final capstone development release, 3 December 2026.** The application is Payments Research Desk, with an NPCI-only library, grounded follow-ups, change summaries and source monitoring. Use [the final package](output/final/START_HERE.md), [current evaluation](evaluation/final_20261203/README.md) and [guardrails](docs/FINAL_GUARDRAILS.md). Independent acceptance remains pending.

## Read in this order

| Guide | What you will learn | Approximate reading time |
|---|---|---|
| [Project flow](docs/team/PROJECT_FLOW.md) | What we built, how documents become answers, and why each module exists | 10 minutes |
| [Concepts in plain language](docs/team/CONCEPTS.md) | RAG, embeddings, Chroma, reranking, graph links, citations and evaluation | 8 minutes |
| [How to run](HOW_TO_RUN.md) | First-time Windows setup, everyday startup and troubleshooting | 10 minutes; downloads/indexing take additional time |
| [Using the application](docs/team/USING_THE_APP.md) | The two tasks, saved work and optional human sign-off | 8 minutes |
| [Working together](docs/team/WORKING_TOGETHER.md) | Where the code lives, how to make a change, and how to report a failure | 8 minutes |

You can read the guides and work on the presentation/report without installing models. Running the complete assistant requires the local runtime and model setup. Each teammate's computer must build its own vector index; the repository does not contain model weights or private saved work.

## Two tasks, one shared evidence engine

**Ask a question:** explain a requirement, summarise or compare documents, then inspect citations. Save a useful answer without generating it again.

**Understand a change:** choose the document to investigate, confirm earlier/comparison sources, and generate a cited summary of changes, conditions and unresolved points.

**Saved work** is where both results live. You can reopen, edit, export, archive or restore them. Human sign-off and History are optional supporting controls, not another AI task.

Use the [six-minute demonstration](docs/team/DEMONSTRATION.md) to explain the distinction to the group.

## Conversations and fresh sources

A conversation saves successive questions and their source-backed answers. It is distinct from **Saved work**, which keeps a selected answer or change brief for editing and optional sign-off. Each follow-up uses recent questions and displayed answers to identify its meaning, then is independently searched; the assistant does not treat its previous answer as evidence. Try “Explain your second point” within the same conversation. Long histories are bounded; see [the context guide](docs/ANSWER_AWARE_CONVERSATIONS.md).

**Source updates** monitors official NPCI product listings while the app runs. It finds candidate documents and can prepare a local AI briefing; reviewed extraction and explicit indexing/activation are still necessary before a new source can support answers. Regular, consolidated and withdrawn sections are distinguished; unresolved older withdrawal identities are visible. See [monitor setup and coverage](docs/NPCI_BROWSER_MONITOR.md).

## What to say when explaining the project

> We use pretrained local models to retrieve and explain payment guidelines with source attribution. Our current corpus covers NPCI circulars only. The system includes hybrid retrieval, bounded graph assistance, evidence checks and two tasks with optional saved work. Human review and independent evaluation remain necessary, especially for current limits, applicability and amendments.

Do not claim that the project knows every current rule, that Graph RAG covers every document relationship, or that passing software tests proves the answers are correct.

## Where to find the current version

The December release includes the November implementation and presentation cleanup. Record the matching commit with `git rev-parse HEAD`. Follow [HOW_TO_RUN.md](HOW_TO_RUN.md), which uses `config.npci.json` and the 3 December NPCI-only source package. Older dated guides and the mid-sem slides are retained as historical records; their counts, limitations and startup paths may describe earlier versions.

For exact evidence, see [current project status](PROJECT_STATUS.md), [the final submission package](output/final/START_HERE.md), and [current checks and known failures](evaluation/final_20261203/README.md).
