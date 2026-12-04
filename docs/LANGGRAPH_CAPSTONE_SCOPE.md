# LangGraph scope for the final capstone

Local update based on Query Expert revision d891887. The published
3 December development evaluation remains the baseline for this update.

## Scope and impact

The workflow helps a payments analyst decide whether a proposed change
between selected NPCI circulars has enough cited evidence to prepare a
brief for review. The analyst checks affected participants, quantities,
dates and exceptions against the originals before recording sign-off.
Broader time savings and effectiveness await outside-team observation.

## Intelligence and engineering

In **Understand a change**, the analyst selects the proposed change and
one or more baseline documents. The graph calls the existing comparison
engine once. Query Expert still owns retrieval, citation assembly,
generation and claim/support checks. LangGraph handles the conditional
disposition of that result.

| Result of the evidence check | Workflow outcome | Analyst action |
|---|---|---|
| Draft with valid citations covering every selected document | Ready for human review | Read the originals, check scope and qualifications, and decide whether to submit for sign-off |
| One or more selected documents lack a cited claim | Missing comparison evidence | Inspect the available excerpts and narrow the request or choose a better baseline |
| Engine reports incomplete coverage or no supported draft | Evidence hold | Inspect the evidence, record reviewer questions and regenerate after addressing the gap |
| Engine requests clarification or the model is unavailable | Clarification or model hold | Clarify the request or restore the model, then regenerate |

A hold saves the available source excerpts and reason. It prevents editing
the withheld brief into an apparent answer or submitting it for sign-off.
Analysts can still save reviewer notes. WorkStore persists versions and
review decisions in SQLite. Each regeneration starts a new graph run and
rechecks the evidence. LangGraph checkpointing is outside this scope.
The maintained circular relationship graph still supports evidence
selection. Source monitoring remains in **Source updates** and document
activation follows the existing reviewed intake workflow.

## Evaluation and deployment evidence

| Check | Result | Interpretation |
|---|---|---|
| Same captured comparison response before and after routing | The frozen OC-226/226A workflow capture had six retained claims, an incomplete response and a flagged coverage check. Replaying the same response through LangGraph held all six claims, with outcome incomplete_comparison. | Demonstrates the intended change in disposition on a previously captured live response. It does not measure an improvement in answer quality. |
| Controlled missing-evidence and recovery regression | A one-sided comparison was held. Sign-off was blocked and excerpts remained visible. After adding a cited baseline, regeneration allowed submission for human review and preserved the analyst note. | Demonstrates the hold, recover and review paths without model calls. |
| Regression and package checks | 46 focused Python tests and seven JavaScript suites passed. The active NPCI package restored in isolation and matched its fingerprints, with 1,922 inventory records, 4,848 pages and 14,167 chunks. | The application remains a local prototype. Live Ollama reruns and independent review are pending. |

The existing [development evaluation](../evaluation/final_20261203/README.md)
compares retrieval baselines and graph-assisted retrieval. Its RAGAS judge
uses the generator model. The next quality check is an independently reviewed
set of circular pairs with both acceptable and correctly held comparisons.
Replay identical evidence through both policies, then rerun the full app
against a fixed source snapshot. Measure material completeness, supported
claims, false holds, missed holds, latency and model usage. Calibrate any
separate-model judge against the reviewer judgments.

**Monitoring.** Open **Technical diagnostics** on the saved brief for
the workflow outcome, missing document IDs when available, node durations,
and the underlying answer pipeline's timings and available token counts.
The workflow trace is also exported with the brief. The saved evaluation
dashboard retains historical metrics. The **Runtime monitoring** workspace page polls every three seconds while visible.
It counts starts, active runs, ready drafts, evidence holds and failures
from this release onward. It displays p50/p95 of up to 100 timed finished
runs and links to the latest 20. Recorded model attempts and completed
calls use the engine telemetry returned at completion. A run interrupted
by a server restart is marked failed without a latency sample. Continuous
alerting and hardware cost measurement are outside this increment.

## Demo and viva

Use one sourced comparison that can be submitted and one held comparison.
Show the excerpt, the disposition, the reason code and the reviewer action.
For the held case, show what the analyst can change before regenerating.
Use the captured OC-226/226A comparison as a replay illustration with
its development provenance visible. Record a new live backup only after
verifying both paths against the configured laptop service.

For the viva, explain why all selected sources need cited coverage,
where this rule can cause a false hold, and why the review stays a separate
human decision. Record individual contributions in the submission
checklist using actual implementation, review or evaluation evidence.
