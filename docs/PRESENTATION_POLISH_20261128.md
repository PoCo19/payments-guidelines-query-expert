# Website presentation cleanup

Date: 28 November 2026

## Changes

- Shortened the question-page introduction, conversation guidance and empty state. Follow-ups explicitly use the current conversation only.
- Made menu names and headings consistent: Source review and Retrieval checks now match their navigation labels. The saved-work page uses NPCI branding.
- Clarified the distinction between saved conversations, saved responses, change summaries and optional human sign-off.
- Replaced developer-facing search labels with keyword, semantic and combined search. Clarified the issue-date filter and displayed answer time in seconds.
- Rewrote About this project around the actual purpose, workflows, indexing/retrieval flow and limitations. Removed stale midterm roadmap and benchmark-specific text from everyday screens.
- Simplified library, intake and monitoring instructions. Kept discovery distinct from ingestion and activation.
- Collapsed detailed advisory findings behind a visible Evidence limitations disclosure. Incomplete-answer notices, source warnings, check failures, quotations and citation controls remain available; findings are not removed.
- Improved conversation-control alignment and help-text readability.

No changes were made in this cleanup to retrieval, prompts, generation, source contents, embeddings, models, graph coverage, APIs or storage. Historical workflow applications remain separate. Prior uncommitted work was preserved. Nothing was published to GitHub.

## Verification

All five existing JavaScript suites passed: answer formatting, intake rendering, monitoring UI, research rendering and saved-work rendering. JavaScript syntax checks passed for the affected scripts; `git diff --check` passed. One existing copy assertion was updated to check the new wording separating human sign-off from project evaluation, retaining the no-notification/no-assignment assertion.

Browser checks covered the landing page, About, source updates, library search and source reader, change-summary setup/cancellation, saved-work overview, intake, source review and retrieval checks. No browser console errors were reported during the inspected flows.

This is presentation verification, not a new model-quality evaluation or full release test. No new answer-quality scores are claimed.

## Demo limitation observed

The monitor's latest stored scheduled run (28 November, 9:17 PM IST) failed with HTTP 403 responses from NPCI. Previous successful check times and 2,344 discovered listing records remain visible. This count is not a count of newly published or indexed documents. Website access needs checking before a live monitoring demonstration; the failed state has not been hidden or relabelled as success.

## Suggested demonstration order

1. Ask a question, follow up in the same conversation and inspect a citation.
2. Open the Document library and show a circular's source.
3. Show Understand a change and explain the selected comparison sources.
4. Open Saved work to explain editing, export and optional sign-off.
5. Show Source updates, distinguishing detected listings from reviewed imports.
6. Use About this project to explain the implementation and its limits.

Refresh the website to load the updated frontend. No index rebuild or backend restart is required for these presentation changes.
