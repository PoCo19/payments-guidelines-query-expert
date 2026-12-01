# Follow-ups that understand previous answers

28 November 2026. Implemented locally; not yet published to GitHub.

## User experience

Start a conversation, ask a question, and continue in the same question box. Follow-ups can now refer to displayed answers: “Explain your second point”, “What did you mean by pricing?”, or “Put your answer in a table”. The thread is more than saved history: recent questions **and answers** are used to identify what the follow-up means.

The assistant resolves the reference into a question, retrieves evidence again, and uses the existing citation/support checks. Previous AI answers are context, not authoritative sources. A missing or ambiguous point should lead to clarification. Saved conversations, deletion, exports and optional Saved work retain their existing behavior.

## What changed

1. The resolver receives up to four recent exchanges from the current filter scope. Displayed statement order, bullet/step items and complete table rows are preserved. Raw source passages and withheld claims are not copied into this history payload.
2. Prior answers carry their status and whether their source snapshot differs from the current corpus. Source labels help identify references; they are not proof that an old claim was supported.
3. The model interprets the follow-up without answering it. New numeric references not present in the bounded context are rejected. A targeted guard also rejects moving an explicit monetary amount from another point into a uniquely identified numbered point. These are limited checks, not a proof that a rewrite is semantically correct.
4. The original follow-up is retained alongside the rewrite, so a disputed value or qualification is not lost. Any earlier-answer premise must be verified. The regular RAG engine then retrieves current eligible evidence and generates/checks the answer.
5. The conversation saves the resolved query and context diagnostics, including how much history was used and whether it was shortened. The interface shows a notice when history was shortened. Earlier turns remain saved even when they are outside the model's context.

The change is confined to conversation resolution and its interface/documentation. Models, source corpus, embeddings, graph and answer-generation checks are unchanged. There is no new dependency, agent, automatic summary, or background model call.

## Context and response time

The configured window remains **16,384 tokens**, and the answer-output budget remains **3,072 tokens**. Increasing either is unnecessary for this change.

The history goes into a separate, bounded follow-up-resolution request. That request reserves 320 output tokens and a framing allowance. Its serialized prompt has a conservative **12,000 UTF-8 byte cap**, reduced for smaller configured windows. This is a byte budget, not an exact token count. Each answer snapshot is bounded to 4,000 bytes and is shortened only between complete statements or table rows; older exchanges are removed first when the overall budget is exceeded. If the question cannot fit, the app asks for a shorter complete question rather than increasing the window silently.

In the seven-case probe, model-using resolver prompts were approximately **1,244–1,250 actual tokens** and took roughly **0.9–1.3 seconds** in the repeat run. These are small warm development observations, not p95 guarantees. The resolver has a 12-second deadline; cold starts, GPU load and longer histories can affect latency. The existing generation call gets the resolved question plus fresh source evidence, not the full history payload, so its evidence budget is preserved.

Long threads therefore do not grow the prompt without limit. The trade-off is bounded memory: if you refer to a much older point, name the document/topic or quote the point again. This is not unlimited recall of every saved message.

## Evidence and remaining limits

The full suite passed **528 Python tests and five JavaScript suites**. New tests cover bounded Unicode history, table-row ownership, displayed versus withheld statements, smaller context windows, changed sources, scope changes, invented references, moved values, model timeout and preservation of the user's original challenge.

Seven frozen development prompts were checked before and after. The final resolver checks handled the intended references, a topic switch and a nonexistent tenth point; a repeat retained those behaviors. Actual generation was also exercised for a point explanation and a table request. Citations resolved and the table request produced a table. Completeness warnings remained visible.

The browser test continued an existing thread through four saved turns, including a second-point request and another follow-up asking for a table. The latter was resolved correctly but rendered as a paragraph in that run after generation/checking. Formatting remains automatic with safe fallbacks; a requested table is not guaranteed on every generation. Reopening, citation resolution and Markdown export retained all four turns. The two browser resolver calls used 1,193 and 1,493 prompt tokens.

Failures were retained. The first answer-aware prompt still over-clarified; a later candidate changed a figure while rewriting a reference. A deliberately corrupted prior answer test retrieved the correct source figure rather than repeating the invented figure. Its answer still did not explicitly acknowledge the earlier error. An earlier version of that test also produced contradictory wording about whether the circular specified a limit. The original-question preservation and reference guards address demonstrated conversation defects; they do not certify the underlying generation/checking model.

See [saved inputs, outputs and checks](../evaluation/answer_aware_threads_20261128/README.md). This is development evidence, not independent answer acceptance. Ambiguous lists, omitted older context, source errors, imperfect rewrites and noisy completeness review remain possible. No general accuracy percentage is claimed.
