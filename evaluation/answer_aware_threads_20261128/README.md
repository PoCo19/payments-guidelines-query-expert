# Answer-aware conversation checks

28 November 2026. Development evidence; not an independent benchmark.

`cases.json` freezes a real saved UPI OC169 answer and seven follow-ups before editing runtime code. The questions cover the second point, pricing, a table, distinction between balance/transaction measures, a NACH topic switch, nonexistent point ten, and the source for the second point.

| Record | Purpose / finding |
|---|---|
| `before.json` | Question-only resolver: unnecessary clarification and several answer references incorrectly treated as standalone questions |
| `after-initial.json` | Answer context alone still over-clarified |
| `after-refined.json` | Better references, but one rewrite substituted ₹200 for the second point's ₹2000 |
| `after-neutral.json` | Strict numeric handling rejected useful rewrites as well; retained as a failed candidate |
| `after-final.json`, `after-repeat.json` | Seven intended reference/routing behaviors observed; repeat used about 1,244–1,250 input tokens per model call |
| `release-resolver.json` | Same seven behaviors on the retained code, including preservation of the original follow-up |
| `live-answers.json` | Actual RAG generation for second-point explanation and table; citations resolve, incomplete flags remain |
| `corrupted-prior-answer.json` | Explicitly synthetic corruption of a prior AI answer to ₹99,999; original source excerpts are unchanged |
| `live-corrupted-answer.json` | Fresh source figure recovered, but rewrite lost the explicit challenge and output contained contradictory wording |
| `live-corrupted-answer-final.json` | Original challenge retained; source figure recovered; answer still does not explicitly acknowledge the prior error |
| `python-tests.txt`, `javascript-tests.txt` | Final regression logs |
| `browser-thread.json`, `browser-export.md` | Four-turn browser continuation, reopening and export; second-point request answered with citations, later table request understood but rendered as prose in this run |

The point-amount guard is a targeted check, not full semantic validation. Prompt instructions prefer neutral questions, but models may still copy prior values. The original follow-up and an explicit verification instruction therefore accompany answer-aware rewrites; only freshly retrieved passages support the generated answer.

The seven-case packs score reference resolution, not financial correctness. A rewritten question is not itself an answer. Live generated outputs retain all warnings and failures. No manual review, false premise or incomplete response is silently counted as independently correct.

Reproduce with Ollama and the active NPCI library ready:

```powershell
.\.venv\Scripts\python.exe -X utf8 -m evaluation.conversation_probe --cases evaluation/answer_aware_threads_20261128/cases.json --output tmp/new-resolver-run.json
.\.venv\Scripts\python.exe -X utf8 -m evaluation.conversation_probe --cases evaluation/answer_aware_threads_20261128/cases.json --output tmp/new-answer-run.json --case-ids 1 3 --generate
.\.venv\Scripts\python.exe -X utf8 -m unittest discover -s tests -v
```

The runner refuses to overwrite an existing result. It does not modify user conversations or source content. Source generation is nondeterministic; compare intended behavior, source support and preserved warnings rather than exact wording. Runtime hashes identify the code captured by each record; earlier prompt candidates have only the resolver-file hash, while later records also include the context-module hash. The separate final verification manifest identifies the retained files.
