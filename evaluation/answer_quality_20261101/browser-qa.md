# Browser verification — 1 November 2026

Used an isolated localhost server on port 8771 and `tmp/answer-quality-browser.sqlite3`. Real local model generation was used. The user's ordinary saved-work database was not altered. No frontend code changed in this increment.

## Understand a change

- Empty Continue displayed the actionable requirement to select the changed document and at least one comparison source.
- Searched 169A, selected it as changed source, added OC169 from the related-document suggestions, and confirmed the baseline explicitly.
- Entered the frozen change question and generated through the browser.
- Saved record: `34f5fa7bc756481ea0b74e9d707d9d59`, Draft, version 2, response `incomplete`.
- The displayed limit comparison cited S5 and S2. The unsupported new-top-up assertion was absent. Four other draft claims remained withheld.
- Opened citation S5 and the full source reader. Issue date, page text, extraction status and original-source links were visible. No external original was downloaded or newly verified in this increment.
- Exported Markdown through the UI and read the downloaded file. The export retains Draft status, source evidence, advisory findings and withheld-claim diagnostics. Copy: `browser-change-export.md`.

## Ask a question and save

- Asked “What limit did UPI OC169 introduce?” through the normal unfiltered interface.
- The generated answer retained the historical 500 provision. The broader context also caused a misleading advisory warning about the later amendment. This is a preserved quality finding, not a passed completeness check.
- Save answer opened saved work without regenerating. Record: `7fc3f974d09e4ff684097bf62bf8cda2`, Draft, version 1, response `incomplete`.
- The three displayed claims and citation links were preserved. Opened S1's source excerpt.
- Clicked Export with evidence and verified the returned export independently through the existing local API. Its text contains Draft status, citations and evidence diagnostics. The query download's browser-to-filesystem completion was not independently confirmed; `browser-query-export-verified.md` is the verified API response.
- No browser console error entries were observed on this tab.

The browser request intentionally differs from the frozen strict-document historical test: it has no document selection and retrieves related evidence. Do not substitute one result for the other.

Screenshots: `browser-saved-answer.png` and `browser-source-reader.png`. Actual saved records are in `browser-query.json` and `browser-change.json`; both verified API exports are preserved. Human sign-off was not recorded or inferred.
