# Browser monitor verification — 29 November 2026

Development evidence, not an assurance of future website availability or factual-answer acceptance.

Final verification on **30 November 2026**: **555 Python tests passed; all six JavaScript suites passed**. The app's scheduled restart check again completed all 12 products. The live UI journey passed with no page errors: section filtering, disabled withdrawn actions, local-Qwen briefing, partial-source warning, extracted-PDF preview, seven page routes, exclusion of all 95 matched records from the library, and retained withdrawn-source inspection. The preview was not indexed or activated.

| Record | What it establishes |
|---|---|
| `all-products-check.json` | Earlier browser HTTP503 failures; retained rather than discarded |
| `paced-browser-check.json` | One isolated Chrome session, paced requests: all 12 products succeeded |
| Product JSON files | Public metadata, section memberships, pagination responses and captured rows |
| `active-monitor-check.json` | Current monitor implementation against the live site: 12/12 completed, 2,344 records, 56.95 seconds |
| `scheduled-repeat-20261130.json` | Actual scheduler recovery on restart; all 12 products completed again |
| `model-outage-20261130.json` | Stopped Ollama caused an unavailable analysis, not a successful briefing |
| `ui-smoke.json` and `ui-*.png` | Successful UI recovery after Ollama was started; open briefings survive refresh and intake opens at its preview |
| `python-regression.txt`, `javascript-regression.txt` | Final software suite results |
| `live-ai-briefing.json` | Scanned UPI OC242 correctly required source review |
| `live-ai-consolidated.json` | Qwen3.5:9b returned five page-quoted findings; 14.67 seconds; only part of the PDF examined |
| `withdrawal-matches.json` | 95 confidently matched inventory records, 87 converted; actual match method and public source evidence |
| `withdrawal-identity-review.json` | Initial 154 potential additional legacy identities; these are candidates, not established matches |
| `remaining-identity-review.json` | 119 preliminary candidate pairs across 112 distinct converted records; includes unrelated reused numbers, not 119 established conflicts or withdrawals |

The 452 withdrawn records and six consolidated records are contained within the 2,344 unique records. Published default-section counts overlap with additional sections. Do not add those section counts or call all baseline records newly published documents.

Verification commands, from the project root:

```powershell
.\.venv\Scripts\python.exe -B -X utf8 -m unittest discover -s tests -q
Get-ChildItem tests/test_*view.js | ForEach-Object { node $_.FullName }
```

The Python suite includes pagination, incomplete/failed checks, optional sections, exact reference/suffix/year matching, withdrawal intake guards, source fingerprint invalidation, stale briefings and quote/page validation. JavaScript tests cover disabled withdrawn actions, consolidated notices, escaping, unresolved identity notices, filtering and scheduling controls. See the saved regression log and UI smoke record for the final run.

No original circular content was edited; no embeddings were rebuilt. AI interpretation is advisory even when a quote resolves. Full legacy withdrawal reconciliation, reviewed extraction/indexing of newly found consolidated PDFs, and independent answer evaluation remain separate work.

Count clarification on 30 November: `withdrawal-count-confirmation-20261130.json` records a fresh live check confirming all 95 excluded local records correspond to 95 entries in official withdrawn sections. Of those, 87 had indexed text and eight were inventory-only. The 119-pair audit has only 112 distinct local records; its broad reference-number comparison also includes unrelated circulars. Earlier UI screenshots preserve the original, imprecise label.
