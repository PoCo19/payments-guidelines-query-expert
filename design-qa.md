# Research Desk redesign QA

Date: 2 December 2026. Scope: isolated UI redesign, not a new answer-quality evaluation.

**final result: passed**

No unresolved P0/P1/P2 issues were found in the tested UI states. This is a working adaptation of Idea 1 with Idea 3 editorial headings, not a pixel-identical reproduction of illustrative mock answers.

## Visual targets and evidence

Reference directory: `C:/Users/Admin/.codex/generated_images/01a0cd7a-cbe4-7c82-9c29-18293507d78b/`.

| Target | Source image | Rendered implementation |
|---|---|---|
| Idea 1 research | `exec-0c9eb8ed-0aff-46a9-b7c4-7cd082f48e23.png` | `tmp/design-qa/ask-desktop-final.png` |
| Idea 1 library | `exec-33007b85-dbff-4a9e-8cc3-c7b79fa399c0.png` | `tmp/design-qa/library-desktop.png` |
| Idea 3 editorial typography | `exec-30e9f04c-3d67-45f5-afb2-19cfc536ead9.png` | `tmp/design-qa/change-final.png` |

Implementation URL: http://127.0.0.1:8766/. Screenshots are browser-rendered evidence from this preview. Paths in this report are relative to this worktree unless stated otherwise. Screenshots and runtime evidence are local ignored QA artifacts, not part of a published repository package.

References are 1487×1058 pixels. Desktop viewport requested: 1440×1000 CSS pixels. Browser captures were 1425×990 or 1440×1000 depending on the capture surface. Phone viewport requested: 390×844; captured content: 375×812. These are not double-density captures. No resampling was used; comparisons assess layout and hierarchy, not per-pixel distances. Exact dimensions are saved in `tmp/design-qa/image-dimensions.json`. The screenshot API returned JPEG-encoded bytes under the chosen `.png` filenames; image viewers identify them by content.

Reference and implementation pairs were opened together in the same comparison input. The research comparison uses a real OC186A answer and selected source. The library comparison uses the same OC186A document with its full actual title. The change-summary reference is illustrative OC186/186A content; the implementation shows the existing OC226/226A saved brief, so its text, warnings and length intentionally differ. The reference's forced example table was not substituted for actual generated content.

Full-view comparisons were supplemented by browser inspection of citation ownership, preview actions, focus outlines, evidence text and comparison controls. Separate image crops were unnecessary because those controls and text were legible in the captures. Mobile states have no supplied visual reference; they were assessed for usability and overflow.

## Findings and iteration history

| Severity | Finding | Fix and post-fix evidence |
|---|---|---|
| P1, resolved | Legacy mobile CSS hid navigation labels and put the sidebar in normal document flow. | Restored visible labels and a fixed drawer. `mobile-menu-final.png`; navigation to Library closes the drawer and updates its expanded state. |
| P1, resolved | A selected source from an older turn could affect lookup for the newest answer's same citation ID. | Current-result citations explicitly use `lastResult.sources`; saved-turn citations use their owning turn. New regression suite checks identical S1 IDs across different sources. Browser check opened OC186A from turn 1 and OC186 from turn 2. |
| P2, resolved | Preview could remain below 50 library rows on small screens. | Preview appears before the list and scrolls into view. `mobile-preview-final.png`; panel top observed at 105.5px, no horizontal overflow. |
| P2, resolved | Shared text-input styling enlarged checkboxes; legacy form rule separated comparison checkbox and label. | Checkbox dimensions restored to 17px; comparison label explicitly uses flex. `comparison-setup-final.png`; computed label display flex, 23px tall. |
| P2, resolved | Repeated source cards displaced the follow-up composer after generated answers. | Added a collapsed “All source excerpts” disclosure for answers with claims. Evidence-only and model-outage results remain expanded. Verified on the live follow-up and in regression tests. |
| P2, resolved | An older asynchronous document request could overwrite a newer preview or reopen one after reset. | Request token guards discard stale responses. Regression checks cover out-of-order completion and clearing a pending preview. |
| P2, resolved | Source-update section filters were duplicated; manual-check links were too far below the failure notice. | Tabs replace the visible duplicate select; original select remains wired internally. Monitored-page disclosure sits above the discoveries. `monitor-final.png`. |
| P2, resolved | Change detail repeated the workspace hero above its own title. | Hide the workspace heading while reading a work item. `change-final.png`. |

Later visual checks confirmed the fixes. The final library, research and change screenshots were compared with their references again. Browser console error logs were empty on the tested research and saved-work pages. Locator mistakes made during automated inspection were corrected; they were not application errors.

## Required fidelity surfaces

- **Typography:** locally hosted Inter for UI and reading; Source Serif 4 for change-summary titles and section headings. Actual long titles wrap without truncation. UI text is deliberately denser than the illustrative reference to retain real controls and full metadata.
- **Spacing/layout:** consistent masthead and sidebar; reading area with a source panel; library preview; compact forms and disclosures. Evidence stacks on narrower viewports. No observed horizontal page overflow at the phone breakpoint.
- **Colors:** white reading surface, pale gray navigation, restrained forest-green actions, amber limitations and red failures. Warnings remain visible and distinct from success.
- **Assets:** official vendored Feather icons, local licensed fonts, existing text brand retained. No generated decorative imagery or fake source content. Licenses are recorded in `docs/UI_ASSET_LICENSES.md`.
- **Copy/content:** existing requirements, source caveats, optional sign-off, lifecycle warnings and exports remain intact. Actual answer formatting is preserved; the UI does not rewrite model output to match the mock. The preview label identifies the separate data copy.

Intentional deviations: original tool menus and safety controls remain available; the composer stays in document flow rather than covering long answers; full evidence warnings are retained rather than compressed into the mock's single sentence. Product shortcut badges and synthetic mock dates were not added. These choices preserve working functionality and actual evidence.

## Functional checks

- Full Python regression suite: **555 tests passed**, 21.519 seconds. Log: `tmp/ui-python-tests.txt`.
- Six existing JavaScript suites plus the new `test_desk_view.js`: **all seven passed** after the final changes. Log: `tmp/design-qa/javascript-tests.txt`.
- `git diff --check` passed; new CSS, scripts and WOFF2 assets returned HTTP 200 with appropriate content types.
- Browser journeys: conversation open/reset; earlier-turn citation; generated-answer citation; library preview and original/extracted source reader; summary selection; comparison selection/confirmation/cancel; saved-answer import; saved change-summary inspection and export; monitoring categories; intake, source review, retrieval checks and About navigation.
- Live initial question: “What does UPI OC 169 say about the transaction limit?” produced a cited answer in **25.3 seconds**. Saved answer ID: `d7889ca1161448e6a477f6e2eda5064b`.
- Live follow-up: “What about the maximum balance mentioned in that circular?” resolved to OC169 in the same conversation and completed in **13.5 seconds**. Evidence disclosure remained collapsed and the follow-up composer remained available. Record: `tmp/design-qa/live-conversation.json`.
- Both live answers retained their existing completeness warnings. This verifies UI integration, not independent correctness or universally improved response quality.
- With Ollama initially stopped, the app explicitly displayed model unavailability and keyword excerpts instead of claiming a generated answer. Starting the existing Ollama service restored generation.
- Answer and change exports include citations and review/evidence state. Saved evidence: `answer-export.md` (24,271 bytes) and `change-export.md` (20,143 bytes) under `tmp/design-qa/`.

## Isolation and remaining limitations

Original main remained at `6d9b8aa`, with no tracked changes. Original configuration, index, source pages and graph hashes match the pre-redesign fingerprints. Preview databases are distinct files, with no data symlinks. The preview monitor remains paused (`enabled=0`). Evidence: `tmp/design-qa/isolation-check.json`.

No new live NPCI monitoring run, full ingestion rebuild or activation/rollback was performed for this UI increment. Those unchanged paths remain covered by existing tests. Five copied monitoring pages have unverified freshness; their warning remains visible. Historical saved briefs may require revalidation, and the UI does not erase that status. Original intake history cannot be activated from the preview because its configuration ownership differs.

This is not an exhaustive accessibility audit or independent answer-quality acceptance. No public deployment or GitHub push occurred. Preview promotion and any runtime-data migration remain separate decisions.

## Handoff checklist

- [x] Separate branch, source files and writable runtime data.
- [x] Working localhost preview and dedicated restart launcher.
- [x] Desktop/mobile browser verification and targeted UI regressions.
- [x] Source identity, warnings and exports preserved.
- [x] Original code/data fingerprint check.
- [x] Run and rollback instructions in `PREVIEW.md`.

P3 follow-up: user review of preferred reading density and sidebar width during a real presentation. Adjusting those visual tokens does not require changing retrieval or generation.

## 3 December 2026 follow-up: alignment, naming, notices and OC242

This section supersedes the initial report's branding, full-size warning presentation and no-intake statements above; those sections remain a record of the initial redesign.

- Renamed the preview **Payments Research Desk**; removed the capstone footer and generic pre-answer reminder. Kept the small preview label because this is still an isolated copy.
- Put heading, conversation toolbar and question composer in the same reading column. At the 1720px desktop viewport the heading and composer both began at x=551 and were 850px wide. Disabled deletion is hidden for an empty conversation. Mobile navigation was exercised at 390px with no horizontal page overflow.
- Replaced repeated amber answer warnings with compact, collapsed evidence details. Incomplete answers retain a concise visible status. Check failures, source qualifications, citation links and export warnings remain inspectable; no backend quality check was disabled.
- Added exact-URL/product library matching to Source updates. A listing can be discovered without searchable passages. Indexed badges describe the saved snapshot and do not claim remote content freshness. Cancelled entries remain excluded; no circular-family withdrawal matching was introduced.
- The saved 2 December monitor run completed successfully. OC242 was already discovered, but its image-only PDF had not been ingested. It is now available as a 22-page source release with the original PDF and AI-reviewed transcription. Details: `source_repairs/oc242-intake-20261202/README.md`.

### Verification

- **557 Python tests passed** in 16.696 seconds: `tmp/ui-polish-python-tests.txt`. A sandbox-only socket failure on the first run was resolved by rerunning with local networking permitted; it was not an application failure.
- **All seven JavaScript suites passed**: `tmp/ui-polish-javascript-tests.txt`.
- `git diff --check` passed. Original main stayed clean; original configuration, index, source pages and graph matched all four baseline hashes.
- Browser checks: desktop alignment, phone menu/navigation, OC242 indexed badge, library preview, 22-page source reader, original-PDF link, live question/citation, change-workspace and saved-work pages. No browser-console errors appeared on the tested pages.
- Live question: “What is the purpose of UPI OC 242?” completed in **20.8 seconds**, citing the correct OC242 opening page through S6. Existing advisory review flagged an incompleteness issue, which remained visible. The broad all-products retrieval also included unrelated candidates, including NACH circular 242; this run does not establish ideal retrieval precision or independently correct/comprehensive answers. Ranking and generation were not changed in this UI task.
- Screenshots: `tmp/polish-desktop.jpg`, `tmp/polish-oc242-monitor.jpg`, `tmp/polish-oc242-answer.jpg`. Saved DOM: `tmp/polish-oc242-answer.txt`; conversation export: `tmp/polish-oc242-thread.md`. These are local QA evidence, not published artifacts.

The preview source release passed structural and per-document retrieval validation. No fresh full-corpus model-quality evaluation or independent source review is claimed. Monitoring still requires a running application, and discovered documents still require extraction review, build and activation before search. The original project remains the backup; preview promotion and GitHub publication have not been performed.


## 3 December 2026 final presentation audit

This follow-up supersedes the earlier decision to retain a preview label. Scope: presentation copy, answer/source disclosures, fresh-answer verification, current source monitoring and the evaluation/guardrails explanation. The original main project remains the backup.

### Journey checks and health

1. **Ask a question / reopen a conversation — passed after a lookup repair.** Removed the header's NPCI library subtitle and preview label. Routine support-success text is gone. Diagnostics sit inside one collapsed Answer details disclosure; an actual incomplete result retains one concise line. Saved-answer citations and the source reader were exercised.
2. **Fresh filtered question — defect found and corrected.** Intake preserves printed references such as `OC 242`, while lookup previously only normalized bare numbers. Whole-reference normalization now matches those forms without merging amendment suffixes or dropping product/date/availability controls. Five regression cases cover equivalent labels, compound identifiers, suffixes, cross-product ambiguity and unavailable/filtered sources. No source text or embeddings were changed. A stale duplicate preview server was stopped; one updated process serves port 8766.
3. **Live model verification — passed as an integration check.** With product UPI selected, “What is the purpose of UPI OC 242?” now returned 18 excerpts and a cited answer in 38.1 seconds. Clicking S10 opened the matching OC242 source. The answer retained natural prose; Answer details remained closed. This is not independent answer-accuracy validation. The earlier no-evidence attempts remain saved as failure evidence.
4. **Source inspection / saved change brief — passed.** Repeated per-page extraction labels moved into Source details. Review diagnostics and comparison guidance are collapsed. Actual withdrawn, unavailable, incomplete and stale-source states remain visible when applicable; stale saved work still requires regeneration. No approval or support-check logic was disabled.
5. **Source updates — working, intermittently unavailable.** First fresh check: four of twelve products succeeded, eight JSON parsing failures. Focused UPI/RuPay probe succeeded; full repeat completed at 13:06 IST with all twelve products, 2,344 listings and no page errors. The UI shows OC242 as In library. Both runs remain recorded. The precise cause of transient invalid responses remains undetermined. Scheduling is paused in the isolated preview; discovery is not automatic ingestion.
6. **Regression and documentation — passed.** All 562 Python tests passed in 23.593 seconds, including the five new reference cases. All seven JavaScript suites passed. Console inspection found no errors on tested pages. The evaluation/guardrails document separates historical development scores, active controls and pending independent acceptance.

### Captured evidence

Local evidence directory: `tmp/presentation-audit-20261203/`.

- `01-answer-before.jpg`: original repeated disclosures/header copy.
- `02-answer-after.jpg`: saved-answer layout after cleanup.
- `03-source-after.jpg`: source reader with consolidated provenance.
- `04-change-after.jpg`: saved change brief with collapsed review details.
- `05-live-answer-after.jpg`: successful filtered OC242 answer and selected S10 source.
- `06-monitor-after.jpg`: latest completed monitor status and OC242 library result.
- `monitor-status.json`, `response-probe.json`, `monitor-repeat.json`: failed and successful monitoring evidence.
- `python-tests.txt`, `javascript-tests.txt`: final regression logs.

Screenshots were inspected at the browser's current desktop viewport. Earlier phone/wide-desktop checks remain historical evidence; this follow-up is not a new exhaustive responsive/accessibility audit. No new full-corpus model benchmark or independent human review was performed. No GitHub publication occurred.
