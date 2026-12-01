# Teammate release — 1 December 2026

This release includes NPCI-only source restoration, bounded conversation follow-ups, source monitoring through isolated Playwright Chrome, local Qwen document briefings, withdrawal exclusions and presentation copy cleanup. It also includes the earlier unpublished answer-quality changes and their successful and unsuccessful development results.

## Updating an existing clone

Preserve local work with a commit or stash before updating. Stop the app, then run:

```powershell
git pull --ff-only
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt
.\.venv\Scripts\python.exe tools\handoff.py restore --npci
.\.venv\Scripts\python.exe tools\handoff.py verify --npci
```

Google Chrome is required for the default source-monitor browser. Ollama supplies the existing Qwen models. The alternate Chromium setup and monitoring limits are in [monitor documentation](NPCI_BROWSER_MONITOR.md).

If this is the first time using the NPCI-only package, build its index once:

```powershell
.\.venv\Scripts\python.exe app.py embed --config config.npci.json
```

If you already built this exact NPCI source release, the presentation and monitor changes do not require rebuilding embeddings. Start the matching version explicitly:

```powershell
.\.venv\Scripts\python.exe app.py serve --config config.npci.json
```

Refresh the browser. `run.cmd` prefers a personal `config.json` when present; that file may still point to an older mixed-source release. Do not overwrite it blindly. Use the explicit command above or follow [HOW_TO_RUN](../HOW_TO_RUN.md) to create a personal NPCI configuration for document intake.

## Package and verification

- Full Python suite: 555 tests passed before publication; all six frontend JavaScript suites passed.
- An isolated export of the staged build also restored the source package and passed 555 Python tests and all six frontend suites. It reused installed dependencies and verified local reranker assets; see [publication verification](../evaluation/release_20261201/README.md).
- Source-package verification reconstructs 1,921 inventory records, 4,826 pages and 14,060 chunks with matching corpus, registry and maintained-graph fingerprints. This check makes no model calls.
- The source ZIP is unchanged. Its runtime manifest was updated for the monitor configuration, Playwright/greenlet dependency pins and portable withdrawal audit files. These changes correct the colleague installation and checksum checks; they do not alter source text or model weights.
- The pinned environment passed `pip check`. Candidate credential-pattern scanning found no matching private keys or common API tokens; this is not an exhaustive security review.
- Local configuration, model weights, generated vectors, databases, private conversation/workflow records, uploaded documents and temporary files are excluded. Public source snapshots, test records and presentation screenshots are included.
- Older dated source handoffs and evaluations are historical; use their matching historical commit when reproducing their pinned environments.

## Known limitations carried into this release

All 95 excluded inventory records were reconfirmed against NPCI's withdrawn sections. Of these, 87 had indexed text and eight were inventory-only. The preliminary legacy matching audit contains 119 candidate pairs across 112 distinct records; some are unrelated reused numbers. It is not a list of 119 confirmed withdrawals. Full reconciliation remains unfinished, and newly discovered consolidated PDFs need reviewed intake before becoming searchable.

Source checks run only while the app runs. Listing failures, incomplete extraction and unavailable models remain visible. Independent answer evaluation and operational acceptance remain pending. This release is a reproducible development handoff, not a claim of complete regulatory coverage.
