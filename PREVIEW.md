# Final release note — 3 December 2026

This design is the version prepared for publication to GitHub main. The original local folder and runtime data remain a backup; the current preview still runs on 8766. Fresh clones use 8765 and the final NPCI package. The notes below describe the earlier isolation and verification process.

# Research Desk UI preview

This is the isolated Payments Research Desk preview, created on 1–2 December 2026. It uses the Research Desk direction with editorial typography for saved change summaries.

## Open or restart

1. Open Ollama from the Windows Start menu. Alternatively run `ollama serve` in a terminal if the service is not running.
2. Double-click `run-preview.cmd` in this folder. Keep its terminal open.
3. Open **http://127.0.0.1:8766/**. If this address already works, another preview process is running and no restart is needed.

The launcher uses this worktree's `.venv` if present, otherwise the existing original project's `.venv`. It does not reinstall packages or rebuild embeddings. It explicitly loads the preview `config.json`. Do not use `run.cmd launch` for this copy: the general launcher is not the isolated-preview launcher.

## Original and preview

| | Original | Preview |
|---|---|---|
| Folder | Project root | Project root / `tmp/research-desk` |
| Git branch | `main` | `codex/research-desk-ui` |
| Port | 8765 | 8766 |
| Code baseline | `6d9b8aad499954fdd85a96d541ce7af30a4f9f54` | Same baseline plus UI changes |
| Data | Original records | Independent snapshot copies |

The main working tree remains unchanged. To use the original, start its `run.cmd` from the original folder and open http://127.0.0.1:8765/. Stop the preview with Ctrl+C in its terminal if desired. No data rollback is required to return to the original interface.

The preview is a separate Git worktree, not a container. Its corpus, Chroma store, metadata, source originals, embedding cache, conversations, saved work and monitor database are copies. SQLite databases were copied using online backups. There are no data symlinks or shared writable database files. The installed Python environment and Ollama service/models are shared, so simultaneous AI requests can compete for GPU time.

Scheduled monitoring starts paused in the preview and automatic monitor analysis is disabled. Manual checks remain available. Existing copied intake history retains its original configuration ownership: the intake service refuses activation/rollback of that original history from this preview. New intake work belongs to the preview. Do not manually rewrite old release paths to bypass this protection.

## What changed

- Shared masthead, consistent navigation, spacing and typography across research and saved work.
- Conversation list in the sidebar and the follow-up composer after answers.
- Citation-driven evidence panel, with citation IDs resolved within their owning conversation turn.
- Document preview with original-source, summary and comparison actions.
- Source-update category tabs; schedule and audit details remain available.
- Editorial headings for change summaries; optional human sign-off remains separate from AI checks.
- Responsive navigation, visible focus styles, skip link, and locally hosted fonts/icons.

The redesign preserves model, graph, generation and approval rules. The final browser check also exposed a narrow lookup defect: intake labels such as "OC 242" were not matching the bare reference "242". Whole-reference normalization now handles those labels while preserving suffixes and existing scope controls; no embeddings were rebuilt. The 3 December follow-up adds explicit monitoring-to-library status and a reviewed OC242 source release. Existing warnings, source qualifications and exports are retained. All menus remain accessible; this is a working frontend against the existing backend, not a mock screen.

## Verification and limits

The latest full **562-test Python suite** and all **seven JavaScript suites** passed. Browser checks covered wide desktop and phone navigation, source inspection, conversation citations, monitoring filters and saved-work screens. Earlier redesign checks also covered summaries, comparison setup and exports. See `design-qa.md` for the dated evidence and limitations.

The latest saved monitor run completed on 3 December 2026 at 13:06 IST: all 12 products succeeded, with 2,344 listings and no product-page errors. An earlier check that day failed to parse eight product responses; both runs are preserved. Access is intermittent. Scheduled checks remain paused in this isolated copy. Listing discovery does not mean a document has been indexed: Source updates now distinguishes **In library**, **Not yet in library** and **Extraction review needed**. The indexed badge describes the saved snapshot, not a fresh byte comparison against the website.

OC242 has been added through the existing versioned intake pipeline. Its scanned PDF required OCR and comparison against all 22 original pages; independent review remains pending. The release `npci-oc242-20261202` is active in the preview, with 107 newly computed embeddings and 14,060 reused cached embeddings. A live purpose question completed in 20.8 seconds with citations to OC242. Its advisory incompleteness status remains visible. These are integration checks, not independent answer-quality acceptance.

To undo only this source activation, stop the preview, run `..\..\.venv\Scripts\python.exe tools\document_pipeline.py rollback --release npci-oc242-20261202` from this folder, then restart `run-preview.cmd`. Both releases remain on disk. The rollback command checks configuration ownership and fingerprints before changing anything.

## Keep the version you prefer later

Preview edits and conversations do **not** synchronise into the original. The preview contains QA-created records. Do not replace the original `data` folder with the preview wholesale.

After review, promote the UI code through a reviewed Git merge while retaining the original runtime data and configuration, and rerun browser smoke checks against the intended deployment. The header subtitle and preview label were removed for presentation; port 8766 and this folder still identify the isolated copy. Keep the original commit available for code rollback. No GitHub publication or replacement of the main version was performed for this redesign.

The 3 December presentation cleanup puts diagnostics under one **Answer details** disclosure, removes routine support-check banners, and groups per-page extraction provenance under **Source details**. Incomplete answers and operational failures retain concise status messages. See [the evaluation and guardrails assessment](docs/EVALUATION_AND_GUARDRAILS_20261203.md) for current controls, actual experiment results and remaining limitations.

This local worktree depends on its parent repository metadata. Do not move or delete `tmp/research-desk` manually or clean the parent `tmp` folder while this preview is needed. Use Git worktree management when retiring it. The copied runtime data is ignored by Git and must be separately packaged if a colleague needs the same local snapshot.
