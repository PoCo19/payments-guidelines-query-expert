# Presentation copy audit — 30 November 2026

The requested line was removed, and repeated explanatory copy was reduced across the application. This was a content/presentation pass over the existing product, not a redesign or an answer-quality evaluation.

## Verification

- Captured and inspected fresh before/after screenshots in the in-app browser.
- Checked all nine main screens and an existing saved comparison.
- Checked opening the comparison wizard, cancelling the unsaved request and reopening saved work.
- All six existing JavaScript suites passed. Two wording assertions were updated to match the shorter copy while retaining the checked meaning.
- No application console errors were observed in the audited tab.
- Frontend files only: HTML and displayed JavaScript strings; model prompts, retrieval, storage and source eligibility were not changed.
- Current warnings, blocked states, source availability and withdrawal information were preserved.

## Findings and completed changes

The main controls and navigation were already clear. The repeated prose reduced space for those controls and made normal screens resemble implementation notes. The cleanup gives each screen one short purpose statement and moves supporting details to native expandable sections.

Labels and existing accessible control names are retained; native disclosures remain keyboard-operable. Muted small text and narrow-screen reflow were not comprehensively assessed. This is not a WCAG audit or certification. Fresh answer generation and document activation were not repeated for copy-only changes.

## 1. Ask a question — checked

Removed the requested conversation explanation, repeated introductory text and empty-state instructions. The composer and conversation controls are now prominent. A short source-check reminder remains.

Before: [Ask a question](./01-question-before.png)

![Ask a question after cleanup](./01-question-after.png)

## 2. Understand a change — checked

Shortened the purpose statement and source-selection instructions; retained the three-step flow and existing saved-item status.

Before: [Understand a change](./02-change-before.png)

![Understand a change after cleanup](./02-change-after.png)

## 3. Source updates — checked

Moved scheduling mechanics into How monitoring works; shortened the intro, withdrawal notice and repeated card labels. The schedule, last-success timestamps, withdrawal count and unresolved matching audit remain visible.

Before: [Source updates](./03-updates-before.png)

![Source updates after cleanup](./03-updates-after.png)

## 4. Document library — checked

Reduced the introduction to a single task-oriented sentence. Filters, availability labels and source links remain intact.

Before: [Document library](./04-library-before.png)

![Document library after cleanup](./04-library-after.png)

## 5. About this project — checked

Removed the repeated purpose paragraph. Kept the three capabilities visible and placed architecture, limitations and model details under disclosures. Renamed the stored-text count so it no longer implies every stored document is currently eligible for retrieval.

Before: [About this project](./05-about-before.png)

![About this project after cleanup](./05-about-after.png)

## 6. Saved work — checked

Shortened the introduction. Real stale-evidence / sign-off warnings remain visible.

Before: [Saved work](./06-saved-before.png)

![Saved work after cleanup](./06-saved-after.png)

## 7. Add documents — checked

Shortened the introduction and source-limitations placeholder. Kept upload requirements, extraction review and activation controls.

Before: [Add documents](./07-intake-before.png)

![Add documents after cleanup](./07-intake-after.png)

## 8. Source review — checked

Moved correction mechanics into Applying corrections and replaced underscores in reason/field labels with readable spaces. The source-review queue and original-PDF verification instruction remain available.

Before: [Source review](./08-review-before.png)

![Source review after cleanup](./08-review-after.png)

## 9. Retrieval checks — checked

Removed repeated evaluation explanations. Kept the explicit distinction between retrieval and answer accuracy, with evaluation status under a disclosure.

Before: [Retrieval checks](./09-retrieval-before.png)

![Retrieval checks after cleanup](./09-retrieval-after.png)

## 10. Saved comparison detail — checked

Opened an existing saved comparison after checking the new-comparison entry/cancel flow. The real stale-source and incomplete-answer warnings were retained. Optional human-review copy is shorter; existing records were not changed.

![Saved comparison detail after cleanup](./10-saved-detail-after.png)
