# Working together

Start with [TEAM_START_HERE.md](TEAM_START_HERE.md), [HOW_TO_RUN.md](HOW_TO_RUN.md) and [the code map](docs/team/WORKING_TOGETHER.md). Current scope is NPCI-only; use `config.npci.json` with the 3 December source package. Earlier mixed-source handoffs are historical.

## Submission editing

Open [the final package](output/final/START_HERE.md). No Ollama installation is needed to edit the presentation or report. Keep the PPTX, PDF, report text and speaker notes consistent. Coordinate one editor per binary file. Record actual contributions in the team checklist; narration roles are not contribution evidence.

The editable report is Markdown, with a four-page PDF. The slide deck is native editable PowerPoint with notes. Authoring scripts use the Codex bundled Artifact Tool and ReportLab; these are not application runtime dependencies. PDF slides are visual exports. The finalizer refuses to overwrite a final deck or receipt: preserve earlier revisions before rebuilding.

## Code changes

Work on a branch and open a pull request. Preserve local changes; do not force-push or reset shared work. Run `setup.cmd`, install `requirements-acquisition.txt` for acquisition tests, then `run.cmd test` and all `tests/test*.js` scripts with Node. Keep the source and model fingerprints with model-dependent experiments.

[The final evaluation](evaluation/final_20261203/README.md) includes actual model outputs, missing anchors, unavailable checks and failures. RAGAS is optional offline evaluation; use `setup-eval.cmd`. Do not present its same-model judge scores as independent answer accuracy.

Do not commit private configuration, credentials, databases, conversations, uploaded private files, model weights or temporary exports. Reviewed public source snapshots, deliberate evaluation records and final submission artifacts are versioned. Source corrections require original-document verification and versioned intake; rebuild only affected embeddings.
