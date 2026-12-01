# NPCI scope, monitor and conversation development evidence

Recorded 27–28 November 2026; not independent answer acceptance.

- `python-tests.txt`: final **515 passing tests**.
- `javascript-tests.txt`: **five passing suites**.
- `runtime-stats.json`, `index-validation.json`: active NPCI counts, vector readiness, cache reuse and bounded graph status.
- `isolated-restore.json`: a separate source restoration reproduced corpus/registry/graph fingerprints using the existing runtime environment.
- `monitor-initial-failure.json`: failed initial connector observations, retained rather than represented as no updates.
- `monitor-baseline.json`, `monitor-recheck.json`: actual completed official-site checks. The latter records 2,344 listing records; first discovery is a baseline, not 2,344 new circulars.
- `conversation-before.json`, `resolver-prompt-only-failure.json`: preserved unnecessary clarification failures.
- `conversation-after.json`: four real local-model turns after literal context resolution. Includes two incomplete flags, an unavailable completeness review, and the weather abstention. The OC169A answer has an incorrect expansion of AFA; do not treat the run as all-correct.
- `browser-conversation.json`, `conversation-export.md`: the earlier cold model/embedding failure plus a later successful browser follow-up, preserved with evidence and limitations.
- `verification-manifest.json`: hashes of runtime/configuration changes and captured evidence. Worktree changes are uncommitted; this is not a published Git release.

The browser reopened the saved conversation, resolved “that circular” to UPI OC169, rendered cited claims, opened the correct source reader, retained both turns and scoped historical citation clicks to their own source details. Source updates completed a new scan and filtered UPI/169 correctly. Final UI checks verified an empty search result and preservation of an unsaved interval during refresh. A public OC169A download reached intake with thin/scanned extraction and duplicate warnings; no new source was activated from this preview. No JavaScript console errors were observed.

The corpus package is [../../handoff/npci-20261127/manifest.json](../../handoff/npci-20261127/manifest.json). Models remain Qwen 3.5 9B and Qwen3 embedding 0.6B. See [the implementation note](../../docs/NPCI_SUBMISSION_20261128.md) for boundaries and current setup.

Reproduce software checks from the repository root:

```powershell
.\.venv\Scripts\python.exe -X utf8 -m unittest discover -s tests -v
node tests/test_answer_format.js
node tests/test_intake_view.js
node tests/test_monitor_view.js
node tests/test_research_view.js
node tests/test_work_view.js
.\.venv\Scripts\python.exe tools/handoff.py verify --npci
```

Model-generation outputs are nondeterministic development observations, not fixed expected text. Website snapshots and local browser records belong to their capture times. No retrieval gain or general accuracy percentage is claimed for this increment.
