> Final update, 3 December 2026: OC242 is now in the versioned source package. The page distinguishes discovered listings from indexed library documents using exact URL/product matches. The saved scan completed 12/12 products; an earlier same-day scan completed only 4/12. See [final evidence](../evaluation/final_20261203/README.md) and [setup](../HOW_TO_RUN.md). The dated verification below remains historical.

# NPCI source updates: browser collection and local AI

Verified on 29 November 2026. This increment adds section-aware discovery, an advisory document briefing, and withdrawal exclusions. It does not automatically approve or index downloaded documents.

Final verification on **30 November** passed 555 Python tests and all six JavaScript suites. The scheduled restart scan again completed all 12 products. The actual UI analysis, source exclusion and extraction-preview journey passed, including recovery after starting a stopped Ollama service. No documents were activated during that UI check.

## How it works

1. The app scheduler runs a check every 12 hours by default, while the server is running. The interval can be changed to 1–168 hours. A durable lease prevents overlapping checks; an interrupted run can recover after its 30-minute lease expires.
2. Playwright launches an isolated, headless Chrome session. It reads NPCI's public page metadata to discover the section labels and keys, then follows every listing page. It uses no personal browser profile, stealth configuration, CAPTCHA solver or external proxy.
3. Each product is recorded only after all its supported sections and pages validate. A failed check retains the previous successful snapshot and displays the failure. Requests are spaced at least one second apart; transient 502/503/504 responses get one retry. Each product has a 90-second collection budget.
4. SQLite retains the listing baseline, discovery events, section coverage and last-success times. The first scan is a baseline, not a collection of newly published documents. Identical later scans do not create duplicate events.
5. New or changed public PDFs are queued for a short briefing using the existing **Qwen 3.5 9B** model in Ollama. At most three queued documents are dispatched after a scan, through the shared worker. If it is busy, they remain queued for a later scan; **Analyse document** also allows a manual attempt. Merely adding section labels to the old baseline does not queue thousands of AI calls.
6. **Download and preview** opens the existing intake process. Review extraction, build the candidate and activate it explicitly. Only then can new chunks enter the searchable index. Unchanged eligible chunks can reuse their embedding cache.

The browser collects facts about published listings; AI explains extractable document content. AI does not select URLs, decide which documents are cancelled, change schedules, or approve corpus updates.

## Exact pages and section coverage

| Product | Official page | Consolidated / withdrawn sections observed |
|---|---|---|
| UPI | https://www.npci.org.in/circulars/upi | Both |
| RuPay | https://www.npci.org.in/circulars/rupay | Both |
| AePS | https://www.npci.org.in/circulars/aeps | Both |
| BHIM Aadhaar | https://www.npci.org.in/circulars/bhim-aadhaar | Neither |
| CTS | https://www.npci.org.in/circulars/cts | Neither |
| e-KYC Setu | https://www.npci.org.in/circulars/e-kyc-setu-system | Neither |
| e-RUPI | https://www.npci.org.in/circulars/e-rupi | Neither |
| IMPS | https://www.npci.org.in/circulars/imps | Both |
| NACH | https://www.npci.org.in/circulars/nach | Neither |
| NETC | https://www.npci.org.in/circulars/netc | Both |
| NFS | https://www.npci.org.in/circulars/nfs | Both |
| Others | https://www.npci.org.in/circulars/others | Neither |

Metadata route: `/api/circulars-and-notifications-page/{product}?locale=en`. Listing route: `/api/circulars/{product}?pageNum=1&size=100&sort=desc&locale=en`; subsequent pages and additional tab keys come from returned metadata. No annual filter is applied. Optional tabs are not guessed. An unknown circular section causes an explicit failure instead of being silently ignored. Notifications, brochures and vendor lists are explicitly outside this increment's coverage.

## What the three sections mean in the app

- **Circulars:** regular listings eligible for reviewed intake. Listing presence alone is not a legal validity or applicability decision.
- **Consolidated:** dated compilations, eligible for reviewed intake. Do not assume they include later amendments or automatically supersede every older source. The briefing may quote explicit withdrawal text but does not convert it into inferred graph relationships.
- **Cancelled / withdrawn:** visible for provenance, with download/intake and AI-analysis actions disabled. A document appearing in multiple sections is classified as withdrawn first, then consolidated, then regular; counts across sections must not be added as unique documents.

Confirmed matches in the existing corpus are excluded from library selection and new retrieval, including graph-assisted paths. Original files and embeddings are preserved. Source inspection shows the withdrawal warning; relevant saved-work source fingerprints change so prior approval cannot silently be reused. A later listing reappearance does not automatically reactivate a withdrawn source.

Matching requires an exact source URL, a complete normalized title plus product, or the same product, full circular reference (including suffix), fiscal year and full subject after formatting-only normalization. Conflicting years and changed subjects are not reconstructed. Suffix families and shared topics never propagate withdrawal.

**Legacy reconciliation is incomplete.** The current scan identifies 452 withdrawn listing records. It confidently matches **95 existing inventory documents**, including **87 with indexed text**. A saved preliminary audit contains **119 candidate pairs across 112 distinct older converted documents**. It includes unrelated circulars that reuse a number in different years, as well as changed or truncated titles. They are not all genuine identity conflicts and are not asserted withdrawals. They remain searchable; the UI labels this a matching audit. Therefore do not claim that every withdrawn legacy source has already been excluded. Compare the original sources before resolving these identities. The public withdrawal snapshot travels with the code under `source_status/`; private runtime history remains in ignored `data/monitor/`.

## AI limits

The briefing examines at most the first eight extracted PDF pages / 10,000 characters, with up to 1,200 output tokens and a 120-second model timeout. It returns short statements with exact quotes and page numbers. Quotes must occur on their stated extracted page; this checks attribution, not the semantic correctness of every statement. Partial extraction is labelled. Scanned/thin documents request OCR/source review and produce no inferred content. Document text is treated as evidence, never as instructions.

A live UPI consolidated-document briefing returned five source-quoted findings in **14.67 seconds**, while explicitly marking partial coverage of the 54-page PDF. UPI OC242 was scanned/thin and correctly requested source review. These two observations are development checks, not accuracy or latency guarantees.

## Setup and operation

Install the current `requirements.txt` into the project virtual environment. It includes `playwright==1.65.2`. Google Chrome must be installed for the default `monitor_browser_channel: "chrome"`. The browser is invisible and isolated; your signed-in tabs are not used.

On a machine without Chrome, install Playwright Chromium using `python -m playwright install chromium` from that virtual environment, and set `"monitor_browser_channel": "chromium"` in the personal configuration. This alternate channel has not been live-tested here. Set `"monitor_auto_analysis": false` to disable automatic briefing dispatch while retaining manual analysis. No new model or embedding rebuild is required for this update.

Restart the server after installing dependencies and changing Python code. Open **Source updates**, inspect the last successful check and expand the product coverage. Use the Section filter for consolidated or withdrawn records. Click **Analyse document** for an advisory briefing, or **Download and preview** for reviewed intake. Automatic checks run only while the app is running; no Windows scheduled task was installed.

## Verification and remaining limits

- Current app-side scan: **12/12 products completed**, **2,344 unique listing records**, **452 withdrawn**, **6 consolidated**; 56.95 seconds for that run.
- Earlier HTTP403, browser HTTP503 and failed probes are retained alongside successful results. Browser access can still fail or change; failures never mean no new releases.
- The monitor observes listing metadata. It cannot detect PDF-byte edits at an unchanged URL with unchanged metadata, removals are not inferred as cancellations, and optional notification tabs are not monitored.
- Withdrawal reconciliation must be completed before claiming a fully current active library. The six newly discovered consolidated PDFs are not automatically in the RAG index.
- Tests and current UI evidence: [verification records](../evaluation/browser_monitor_20261129/README.md).
- No GitHub publication, independent answer acceptance or clean-machine certification is implied.

## Files and recovery

`npci_browser.py` collects sections; `npci_monitor.py` stores events and schedules; `monitor_analysis.py` produces the bounded briefing; `source_lifecycle.py` applies source exclusions. The UI lives in `web/monitor.js`. Models and existing corpus formats are unchanged; two monitor-only SQLite tables store section coverage and analysis.

The active monitor database was backed up to `tmp/monitor-before-browser.sqlite3` before verification. A failed scan needs no restore: the previous records remain. Preserve `source_status/npci_withdrawals.json` and monitor history when reverting browser collection code; reverting should not silently reactivate withdrawn documents. Pending identity decisions require source review, not a blanket removal of the exclusion snapshot.
