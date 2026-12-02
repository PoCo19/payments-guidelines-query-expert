# Research Desk UI preview

This is an isolated, working redesign of NPCI Circular Intelligence, created on 1–2 December 2026. It uses the Research Desk direction with editorial typography for saved change summaries.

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

No retrieval, model, graph, generation, approval or corpus rules were changed. Existing warnings, source qualifications and exports are retained. All menus remain accessible; this is a working frontend against the existing backend, not a mock screen.

## Verification and limits

The full 555-test Python suite passed. All six existing JavaScript suites and the new Research Desk suite passed. Browser checks covered desktop and phone layouts, source inspection, conversation citations, summary selection, comparison setup, saved work, exports and monitoring filters. See `design-qa.md` for evidence and limitations.

The copied monitor history includes five product pages with unverified freshness. The UI reports this honestly. This redesign does not claim to repair external-site availability or improve model answer quality. A live answer completed in 25.3 seconds after Ollama started; its existing completeness warning remained visible. A prior attempt with Ollama stopped correctly displayed source excerpts and an explicit model-unavailable warning.

## Keep the version you prefer later

Preview edits and conversations do **not** synchronise into the original. The preview contains QA-created records. Do not replace the original `data` folder with the preview wholesale.

After review, promote the UI code through a reviewed Git merge while retaining the original runtime data and configuration. Remove the preview label only at that point, and rerun the browser smoke checks against the intended deployment. Keep the original commit available for code rollback. No GitHub publication or replacement of the main version was performed for this redesign.

This local worktree depends on its parent repository metadata. Do not move or delete `tmp/research-desk` manually or clean the parent `tmp` folder while this preview is needed. Use Git worktree management when retiring it. The copied runtime data is ignored by Git and must be separately packaged if a colleague needs the same local snapshot.
