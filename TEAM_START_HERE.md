# Teammate guide

Payments Guidelines Query Expert is our capstone project. The application, Payments Research Desk, helps users research NPCI circulars through cited answers and document comparisons.

## Where to start

| Your task | Start here |
|---|---|
| Understand the product | [Product guide](docs/PRODUCT_DOCUMENT.md) |
| Learn the technical concepts | [RAG, embeddings, reranking and graph links](docs/team/CONCEPTS.md) |
| Understand the implementation | [System flow](docs/team/PROJECT_FLOW.md) |
| Run the application | [Windows setup](HOW_TO_RUN.md) |
| Try the user workflows | [Application walkthrough](docs/team/USING_THE_APP.md) |
| Work on the presentation or report | [Final submission package](output/final/START_HERE.md) |
| Make a code change | [Code map and collaboration guide](docs/team/WORKING_TOGETHER.md) |

The presentation and report can be edited without installing models. To run the application, follow the setup guide and build the vector index on your computer.

## The two workflows

**Ask a question** provides a cited answer and supports follow-ups in the same conversation. Each turn retrieves fresh passages from the library. You can open a citation to inspect its source.

**Understand a change** compares selected documents and produces a cited summary of changes, conditions and unresolved questions.

Both workflows can save results to **Saved work** for editing, export and optional reviewer sign-off. Conversations keep the sequence of questions and answers; Saved work keeps an individual research result.

## Keeping the library current

**Source updates** checks official NPCI product listings on a schedule while the server runs. New documents pass through download, extraction review, indexing and activation before they can support answers. The monitor also distinguishes consolidated and withdrawn circulars.

## Preparing the demonstration

Use the [demo sequence](docs/team/DEMONSTRATION.md) and [speaker notes](output/final/SPEAKER_NOTES.md). The [evaluation report](evaluation/final_20261203/README.md) explains the measured results and open findings; the [submission checklist](output/final/SUBMISSION_CHECKLIST.md) tracks remaining team tasks.

The current setup uses `config.npci.json` and the 3 December NPCI source package. Record `git rev-parse HEAD` with any new evaluation run so the results can be traced to the code used.
