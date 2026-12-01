# Source updates: access failure and recovery

Historical diagnosis from earlier on 29 November 2026. **Superseded by the tested browser-backed connector:** [current implementation and verification](NPCI_BROWSER_MONITOR.md). The HTTP403 observations below remain valid for the old HTTP client, but no longer describe the latest browser scan. No GitHub push was made.

## What failed

All twelve product connectors receive HTTP 403 Access Denied before any listing can be parsed. A fresh check through the restarted application reproduced this on all twelve products. This is not an embedding, model, or document-index failure. The app's seven page routes and statistics endpoint returned HTTP 200.

The official UPI page and its JSON endpoint loaded through the available browser session. The app's HTTP client, ordinary browser-like request headers, Windows curl and PowerShell requests received 403 during diagnosis. This establishes an access-path difference, not the exact blocking rule. It does not prove that launching a browser on every colleague's computer will solve unattended monitoring. No CAPTCHA, certificate checks or access controls were bypassed.

The first API page contained older circulars, but the saved complete UPI listing includes FY26-27 and OC242. The connector already follows pagination. No year-filter defect was established, and no speculative endpoint changes were retained.

## Changes retained

- Source updates identifies automated-access denial and explicitly says that freshness is unverified.
- Each cached circular shows when it was last observed in a successful listing check. Each product shows its last attempt and last success.
- Official page links and **Add documents** provide a manual recovery route: obtain an official PDF, supply its source URL, preview extraction, then use the existing reviewed indexing/activation process.
- Check now is disabled while a run is starting or running. The backend claims the durable run lease before returning HTTP 202, so a duplicate request cannot falsely report a new run.
- Worker-start failures release the lease. Unexpectedly interrupted runs cannot be labelled completed.
- HTTP 403, rate limiting, connectivity failures and response-validation failures remain distinguishable. A later successful check clears the error without resetting the baseline or creating duplicate discovery events.

No dependencies, source text, models, embeddings, retrieval logic or database schema were changed. Existing listings and the saved schedule are preserved. The manual fallback does not mark an automated check successful.

## Verification

- 34 Python tests in `tests/test_submission_threads_monitor.py` passed, including blocked/recovered checks, retained timestamps/events, run ownership, worker-start failure, interruption, pagination, intake scope and conversations.
- All six JavaScript test files passed. Monitor checks include blocked/recovered states, duplicate clicks, app API outage, manual-intake visibility, escaping, filtering and unsaved schedule settings.
- Browser verification: source status and timestamps render; Add documents opens the intake form; Saved work loads; no browser console errors observed in this check.
- Live result: **12/12 connectors denied access; 2,344 cached listings retained**. These are historical listing records, not new publications or proof of current freshness.
- [Saved live check](../evaluation/source_monitor_20261129/live_check.json) and [test outputs](../evaluation/source_monitor_20261129/) retain the actual results. These checks do not establish answer-quality acceptance or a clean installation.

## Remaining release dependency

Do not present scheduled discovery as reliable until a permitted, reproducible access path succeeds from the application. The next integration decision is to establish approved automated access (or a publisher-provided feed), or evaluate a normal browser-backed connector as a separately tested component if supported by the site's access conditions. Browser availability alone is insufficient justification for another dependency.

For the current demonstration, show the honest blocked state and use manual official-document intake. The previous successful scans remain historical evidence; they do not override the current failure. GitHub publication remains a separate step.
