# Answer-quality development evidence — 1 November 2026

Read [the implementation decision and limitations](../../docs/ANSWER_QUALITY_20261101.md) first. This pack is AI-assisted development evidence, not independent acceptance or a held-out benchmark.

## Pack and runs

`cases.json` was frozen before runtime edits. SHA-256:

`3a5379f230efed7af77f156ead610c23db8188a301cf4bbc8410429552052948`

| Record | Meaning |
|---|---|
| `before/` | 30-case current-code baseline before changes |
| `before-repeat/` | Six affected baseline cases repeated |
| `after/` | First 30-case candidate, including the subsequently reverted generation-prompt changes |
| `first-candidate.patch` | Exact Git diff of that first runtime candidate |
| `final-candidate.patch` | Retained runtime diff against base commit `4c98a1b` |
| `final/` | 30-case reduced candidate with the introduction-reference guard |
| `final-repeat/` | Six affected final cases repeated |
| `comparison-first/`, `comparison-final/` | Paired answer text, warnings, withheld claims, timing and citation-resolution measurements |
| `support-probe/` | Thirteen support checks; rejected evidence-first/reason-schema experiment |
| `coverage-probe/` | Existing ten labelled coverage cases and nine new checker controls; rejected shorter review prompt |
| `python-tests-final.txt` | 485 passing Python tests |
| `javascript-tests.txt` | Four passing JavaScript suites |
| `browser-change-export.md` | Real browser-generated change brief; incomplete draft with supporting evidence |
| `browser-source-reader.png` | Source-reader inspection from the real change workflow |
| `browser-qa.md` | Exact browser journey coverage and limitations |
| `developer-review.csv` | Separate qualitative support, completeness, attribution, advisory, citation and timing assessments for all 30 cases |
| `closeout.json` | Runtime-match check, test counts and the explicitly unmet answer-quality acceptance gate |

Each complete run saves code/configuration/model/corpus/graph/dataset fingerprints and checks that root runtime code and configuration stayed unchanged during the run. Runtime fingerprints do not constitute an independent source review. Local model service restarts and cache state differ across sessions; do not combine timings into a release-performance claim.

There are **21 real requests and nine direct checker controls**, not 30 independently scored generated answers. The seven existing scenarios already include gibberish and an invented reference. Additional negative cases are separate; no denominator is silently changed to count only successful answers.

## Interpretation

- The final comparison no longer presents the unsupported new-top-up assertion. It still retains only one of the five original change-brief claims; completeness is not solved.
- The unfamiliar-source fixtures test source independence. Their numbers, publisher names and rules are invented test data and must never enter the payment corpus.
- The literal introduction guard uses no NPCI/RBI/product/amount list. It does not establish legal origin or precedence and can miss paraphrases.
- Nine of nine provisional checker-support labels matched in both baseline and final runs. Three real captured false acceptances were still accepted by both arms of the separate 13-case support probe. The synthetic result therefore cannot be reported as real-world accuracy.
- Fewer warnings are not automatically better. In the final run, four real requests had unavailable advisory checks, versus two in baseline. The true-conflict fixture remained flagged; the complete-table fixture still produced a false warning.
- `RAG-039` asks about an ambiguous circular reference and received clarification in both arms. Do not score its lack of a generated comparison as an invented answer or quietly supply a document selection after freezing.
- `G-DD-05` and `G-LIMIT-02` have reference passages but no authored reference answer in their parent dataset. Review them descriptively, without an overall correctness percentage.

## Reproduce

Use the existing installation and local models. Fresh result directories are required; earlier results are never overwritten.

```powershell
.\.venv\Scripts\python.exe -X utf8 evaluation/answer_quality_run.py --config config.workbench.json --output evaluation/my-answer-quality-run
.\.venv\Scripts\python.exe -X utf8 evaluation/answer_quality_run.py --config config.workbench.json --output evaluation/my-answer-quality-repeat --ids lite_paraphrase ipo_control change_revised synthetic_date synthetic_table_valid synthetic_conflict
.\.venv\Scripts\python.exe -X utf8 -m unittest discover -s tests
node tests/test_answer_format.js
node tests/test_research_view.js
node tests/test_intake_view.js
node tests/test_work_view.js
```

The runner defaults to local `config.json`; the example explicitly selects a restored teammate workbench. Cross-machine comparisons must account for configuration fingerprint differences. Work records are isolated under ignored `tmp/answer-quality-<run-name>.sqlite3`, not the user's work database.

Use `answer_quality_compare.py BEFORE AFTER --output NEW_DIRECTORY` only for runs with matching case/configuration/corpus/graph/model fingerprints. It reports measurements, not automatic correctness scores. `build_answer_quality_pack.py` documents construction and refuses to overwrite the frozen pack.

For baseline reproduction in a separate checkout, start from commit `4c98a1b`, copy the evaluation runner and frozen pack there, restore the same source handoff and use the same model versions/settings. Apply `final-candidate.patch` in that checkout for the retained runtime candidate. Run both arms under the same configuration; do not compare an absolute-path local configuration hash directly with a different teammate configuration. First-candidate and probe results are historical experiments, not the active implementation.

No source markdown, original PDF, embeddings or graph manifests were changed. No GitHub push or release certification is included in this increment.
