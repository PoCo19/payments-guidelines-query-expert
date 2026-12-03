# Contributing

Use the [teammate guide](TEAM_START_HERE.md) for an introduction and [HOW_TO_RUN.md](HOW_TO_RUN.md) for setup. The current source package is `handoff/npci-20261203/`, used with `config.npci.json`.

## Application changes

Create a branch, make a focused change and open a pull request. Describe the problem, the resulting behaviour and how you verified it. The [code map](docs/team/WORKING_TOGETHER.md) identifies the main modules.

After setup, run `run.cmd test` and the `tests/test*.js` scripts with Node. Acquisition tests also require `requirements-acquisition.txt`. For retrieval or generation changes, retain the questions, source/model versions, timings and actual outputs. The [evaluation guide](evaluation/final_20261203/README.md) provides the existing commands and datasets.

Source corrections should reference the original document and enter through versioned intake. Changed chunks receive new embeddings; unchanged chunks can reuse the cache.

## Submission documents

The [final package](output/final/START_HERE.md) contains the editable presentation, report source, PDFs and speaker notes. Coordinate one editor per PowerPoint file and keep the notes and PDFs in sync. Record actual contributions in the submission checklist.

The report is authored in Markdown and exported to PDF. Presentation authoring uses the Codex bundled Artifact Tool; report generation uses ReportLab. These tools are separate from application setup. The slide finalizer preserves existing exports, so move an earlier revision before rebuilding.

## Repository contents

Commit application code, documentation, reviewed public source packages and deliberate evaluation records. Keep credentials, personal configuration, databases, conversations, private uploads, model weights and temporary files local. The repository's ignore rules cover the standard local paths.
