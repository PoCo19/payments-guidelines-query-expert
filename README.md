# Payments Guidelines Query Expert

**Payments Research Desk** helps payments teams research NPCI circulars, ask follow-up questions and compare changes across documents. Answers include citations that open the supporting source passages.

Built as an AI/ML capstone by **Team T27**, the application runs locally with Ollama. The current library covers NPCI products, including UPI and RuPay.

[Run the application](HOW_TO_RUN.md) · [Final presentation and report](output/final/START_HERE.md) · [Documentation](docs/INDEX.md)

## What you can do

| Workflow | Purpose |
|---|---|
| **Ask a question** | Research a topic, continue the conversation and inspect the sources behind each answer. |
| **Understand a change** | Compare selected circulars and review changes, conditions and unresolved questions. |

Supporting tools include a searchable document library, saved answers, exports and optional reviewer sign-off. Source monitoring checks 12 official NPCI product pages and identifies new documents for review and indexing.

![A question about UPI OC242 with its answer and source passage](output/final/assets/answer-and-source.jpg)

## How it works

Documents are divided into page- and clause-aware chunks that retain their circular identity. Keyword and vector search retrieve relevant passages; a local reranker and maintained graph links help select related evidence. The language model then writes a cited answer and checks its claims against those passages.

Follow-ups use context from the current conversation and retrieve fresh evidence. New documents enter the library through a versioned intake process. Monitoring runs while the server is active; indexing requires review and activation.

| Component | Technology |
|---|---|
| Application | Python, HTML, CSS and JavaScript |
| Language model | Qwen3.5 9B through Ollama |
| Retrieval | BM25, Qwen3 embedding 0.6B and Chroma |
| Candidate ranking | Local MiniLM cross-encoder |
| Metadata and relationships | SQLite and bounded graph-assisted retrieval |
| Evaluation | Retrieval comparisons, local RAGAS and regression tests |

## Run locally

Follow [HOW_TO_RUN.md](HOW_TO_RUN.md) to install dependencies and models, restore the source package and build the vector index. After setup:

```powershell
.\.venv\Scripts\python.exe app.py serve --config config.npci.json
```

Open **http://127.0.0.1:8765/**. The current source package is dated 3 December 2026 and includes UPI OC242.

## Evaluation

The [evaluation records](evaluation/final_20261203/README.md) cover retrieval baselines, graph assistance, generated answers, negative inputs and software tests. They include the test cases, configuration, results and remaining issues. These are development results; independent payments-domain review is pending.

The application supports research and source inspection. Its [guardrails and limitations](docs/FINAL_GUARDRAILS.md) describe the checks applied before an answer is displayed.

## Project documents

- [Product guide](docs/PRODUCT_DOCUMENT.md) — workflows and design choices.
- [System flow](docs/team/PROJECT_FLOW.md) — document preparation and answering.
- [Teammate guide](TEAM_START_HERE.md) — reading order and first steps.
- [Final submission](output/final/START_HERE.md) — slides, report and speaker notes.
- [Contributing](CONTRIBUTING.md) — development and document editing.
