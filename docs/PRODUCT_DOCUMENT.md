# Payments Guidelines Query Expert

## Product overview

**Application: Payments Research Desk. Scope: NPCI circulars. Updated 3 December 2026.**

Payments teams research requirements across introductory circulars, amendments and related guidance. A relevant sentence alone may omit a condition or attribute an earlier rule to the wrong document. The application helps product, operations and compliance colleagues find an answer, inspect its sources and retain their research.

The project uses pretrained local models with retrieval-augmented generation (RAG). It does not fine-tune a model on circulars. Documents remain in a separately versioned library so that evidence can be updated and attributed.

## Two user workflows

| Workflow | What the user does | Result |
|---|---|---|
| Ask a question | Ask a question, choose a product if needed, continue with follow-ups, open citations | A source-grounded answer in natural paragraphs, bullets or tables |
| Understand a change | Select a document and relevant earlier documents, then compare their requirements | A cited change summary with remaining questions and separately labelled proposed actions |

Saved work supports editing, export and optional human sign-off. Routine questions do not require approval. Conversation history preserves each turn and its sources. Human sign-off on one answer is separate from evaluating the product on a benchmark.

Supporting tools include the document library, source monitoring, staged intake and source review.

## Library and document preparation

The final package reconstructs **1,922 inventory records, 1,563 converted documents, 4,848 page records and 14,167 chunks**. These counts describe the packaged snapshot before withdrawal exclusions. The package includes OC242, its Markdown transcription and the source-review record.

Each chunk belongs to one document and one source page. The clause-aware chunker uses recognised headings and clauses. Long blocks use at most 220 words and 35-word overlap. Chunks retain the document ID, page, heading and neighbouring passage links. Circulars remain separate even when they concern the same feature.

Source inventory and SQLite preserve identity, metadata and relationships. BM25 indexes exact words. Qwen3 embedding 0.6B produces vectors for Chroma semantic search. Correcting source text requires original-document verification and a versioned intake build. Unchanged embeddings are reused, while changed chunks are embedded again.

## From a question to an answer

1. Resolve the question and selected scope. For follow-ups, use bounded recent turns from the current conversation only to interpret the request.
2. Retrieve fresh evidence using BM25, semantic search or their hybrid. A CPU MiniLM cross-encoder reranks applicable candidate lists. Summary and comparison routes prioritize selected-document coverage and bypass reranking.
3. Add eligible neighbouring and related evidence within the context budget. Maintained graph assistance adds source-anchored connections for six UPI topic groups.
4. Ask local Qwen3.5 9B to explain the evidence in the context of the question, with citations.
5. Validate citation identifiers and supported claims, apply bounded repair where possible, and run an advisory completeness check when applicable.
6. Display the answer with source links and an expandable view of the evidence checks.

Earlier AI answers help interpret phrases such as “that limit”; they do not become authoritative evidence. Conversation context is bounded to recent exchanges and a byte budget. Long threads can require the user to name an earlier document explicitly.

## Why the components exist

| Component | Reason | Trade-off |
|---|---|---|
| Page/clause-aware chunks | Focus retrieval while retaining ownership | Small passages can omit qualifications |
| BM25 and embeddings | Cover exact references and differently worded questions | Semantic neighbours can be irrelevant |
| Local reranker | Improve candidate ordering on applicable routes | Extra latency; gains depend on the question set |
| Bounded graph assistance | Recover selected related provisions | Curated coverage only; relationships await independent review |
| Local generation and checks | Readable answers with inspectable attribution | Same-model checking can share generation errors |
| Versioned intake and exports | Reproduce sources and retain research context | Source preparation and human decisions still require work |

The maintained graph contains 55 anchors and 13 relationships across six UPI topic groups. All other eligible documents remain searchable. Number families, explicit references, shared topics and amendments are distinct relationships. None automatically proves supersession. The [evaluation records](../evaluation/final_20261203/README.md) describe the measured contribution of graph assistance; earlier architecture experiments are listed in the [historical index](HISTORY.md).

## Source monitoring and intake

An isolated Playwright Chrome collector checks 12 official NPCI product pages. It distinguishes ordinary, consolidated and cancelled sections where published, validates pagination and retains the previous snapshot on failure. Qwen can prepare an advisory briefing from extractable PDF content. Withdrawal matching and source activation follow the intake controls.

Documents enter the library through discovery, download, extraction review, candidate build, validation and activation. Exact verified withdrawn documents are excluded from new retrieval without deleting original evidence. Withdrawal matching preserves the complete reference, including amendment suffixes. Unresolved legacy identities remain visible for reconciliation.

Scheduling requires a running server. The monitor records the last successful check and retains earlier snapshots when website access fails. Collection coverage and limitations are documented in the [monitor guide](NPCI_BROWSER_MONITOR.md).

## Runtime, evaluation and boundaries

The app uses Python with HTML/CSS/JavaScript, SQLite, Chroma, Ollama and a local ONNX reranker. Generation uses a 16,384-token context and up to 3,072 output tokens, with a separate 18,000-character evidence budget. Inference runs locally without a paid model API.

The [final evaluation](../evaluation/final_20261203/README.md) separates retrieval, generated-answer diagnostics, software regression and workflow checks. It records failures alongside successful results. Independent payments-domain review and user-task measurements remain pending. The [guardrail guide](FINAL_GUARDRAILS.md) describes the controls and their limits.

The product is designed for local research and source inspection, with business decisions remaining with the user. Shared deployment would require authentication, access control and operational monitoring.

## Documentation

- [Run the application](../HOW_TO_RUN.md)
- [Detailed flow](team/PROJECT_FLOW.md)
- [Concepts for teammates](team/CONCEPTS.md)
- [Final submission package](../output/final/START_HERE.md)
