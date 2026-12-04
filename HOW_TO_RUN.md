# Run on Windows

These steps set up Payments Research Desk with the 3 December 2026 NPCI source package. Run the commands in **PowerShell**, from the project folder unless stated otherwise.

## 1. Prerequisites

Install Git, Python **3.12, 64-bit**, Ollama, and Google Chrome (used by source monitoring). Open Ollama before installing or using the models. Check that these commands work in a newly opened PowerShell window:

```powershell
git --version
python --version
ollama --version
```

Model downloads and the first index build take time. Response speed depends on available memory, the GPU and other running applications.

Node.js is only needed to run the JavaScript developer tests, not to serve the application. There is no separate frontend build or paid API key required for normal local use. First-time dependency/model downloads require internet access; opening external original-document links also requires it.

## 2. Get the files

Choose a short path, such as `C:\work\payments`. Long paths can make some source filenames inaccessible on Windows. Use another short writable folder if necessary and adjust the later `cd` commands.

```powershell
git clone https://github.com/PoCo19/payments-guidelines-query-expert.git C:\work\payments
cd C:\work\payments
git rev-parse HEAD
```

Keep the commit identifier with any test results. `main` can change; a commit identifies the exact code you used.

## 3. Install the runtime

```powershell
.\setup.cmd
```

This creates a project-specific Python environment in `.venv`, installs pinned dependencies and downloads the hash-checked CPU reranker. A successful run ends with `Setup complete`. It does not install the main language model or the embedding model.

We use `.cmd` launchers and the environment's Python executable directly. You do not need to activate a virtual environment or change PowerShell's script execution policy.

## 4. Restore the source library

```powershell
.\.venv\Scripts\python.exe tools\handoff.py restore --npci
```

This checks the source archive, restores the corrected library and verifies the matching maintained graph. Expect JSON containing `"status": "passed"`. The package reconstructs 1,922 inventory records, 4,848 page records and 14,167 chunks. Vector indexing follows in step 6.

Restoration preserves personal configuration and checks for changes to previously restored source files. Resolve any reported mismatch before continuing.

## 5. Install and verify the two Ollama models

With Ollama running:

```powershell
ollama pull qwen3.5:9b
ollama pull qwen3-embedding:0.6b
.\.venv\Scripts\python.exe tools\handoff.py models --npci
```

The first model writes answers; the second creates vectors for semantic search. The verification command compares model digests with the packaged versions. Expect `models_match` and `reranker_matches` to be true.

## 6. Build the vector index once

```powershell
.\.venv\Scripts\python.exe app.py embed --config config.npci.json
.\.venv\Scripts\python.exe tools\handoff.py verify --npci
```

The first command creates embeddings and the local Chroma index. Wait for it to finish. Later builds can reuse cached vectors for unchanged text.

The second command verifies the restored source package and runtime fingerprints. Confirm that embedding generation completed and the application reports vectors available.

## 7. Start the application

```powershell
.\.venv\Scripts\python.exe app.py serve --config config.npci.json
```

Keep this terminal open. Visit:

- `http://127.0.0.1:8765/` — Ask a question.
- `http://127.0.0.1:8765/work` — Saved work.
- `http://127.0.0.1:8765/work?kind=impact` — Understand a change.

**Answer style → Automatic** selects prose, lists or tables to suit the question. Try a question and open a citation using the [application walkthrough](docs/team/USING_THE_APP.md). Press **Ctrl+C** in the server terminal to stop the app.

## Inspect the change-brief workflow

Open **Understand a change**, select the proposed change and earlier circulars,
and generate. LangGraph runs the comparison and routes the result to an
analyst draft or an evidence hold. On a hold, inspect the excerpts, save
reviewer questions, and revise or start a better-scoped comparison before
regenerating.

Open **Technical diagnostics** on the saved brief for the outcome, node
timings, missing document IDs when available, and model-call timings.
See [workflow scope and evaluation](docs/LANGGRAPH_CAPSTONE_SCOPE.md).
On an installation prepared before this change, rerun setup.cmd before
restarting to install the pinned LangGraph dependencies.

## Optional OpenAI API model

Create a local file named .env in the project root with these two entries.
Replace the placeholder privately and choose a Chat Completions model that
supports JSON mode in your API project.

```dotenv
OPENAI_API_KEY=your_api_key_here
OPENAI_CHAT_MODEL=gpt-5.4-mini
```

Restart Query Expert. Choose **OpenAI API** in **Answer model** on
**Ask a question**, or before generating a brief in **Understand a change**.
Local Ollama remains the default. OpenAI receives the question and selected
evidence for generation and checks, plus relevant conversation context for
follow-up resolution. Those calls can incur API charges. Embeddings, ranking,
indexes and saved work remain local. Keep Ollama running for hybrid retrieval.

The server reads .env from the project root or uses the two process environment
variables. The browser receives only the availability flag and ordinary model
metadata. .env is Git-ignored and outside the web server's static-file allowlist.
Keep the key out of shared logs and use the local environment file for it.

## Everyday startup

After the first setup, start Ollama and run only:

```powershell
cd C:\work\payments
.\.venv\Scripts\python.exe app.py serve --config config.npci.json
```

Embeddings are reused between sessions. Restart the server and refresh the browser after updating the application.

## If you want to add documents

`config.npci.json` is the versioned source-handoff configuration. Keep it unchanged. Stop the server, and create a personal configuration only if one does not already exist:

```powershell
if (Test-Path config.json) { throw 'A personal config already exists. Preserve it and check with the team.' }
Copy-Item config.npci.json config.json
.\run.cmd
```

Now open **Source updates** to find official NPCI documents, or use **Add documents** for an NPCI source with an official URL. Review the extracted content, build and validate the candidate before activation. New or changed chunks need embeddings; unrelated unchanged chunks can reuse their cache. Adding a document does not automatically add reviewed links to the maintained graph. Personal configuration and uploads stay out of Git.

## Conversations and source updates

Use **New conversation** to start a separate thread. Follow-ups use recent exchanges from that thread and retrieve fresh source passages. Reopen, export or delete conversations from the question screen. **Saved work** keeps individual answers and comparisons for editing and export.

**Source updates** checks 12 NPCI product listings every 12 hours while the server runs. You can change the interval, pause monitoring or select **Check now**. The first scan establishes a baseline. Later changes appear as new or updated listings.

**Download and preview** opens staged intake; **Analyse document** prepares a local AI briefing. A document becomes searchable after extraction review, indexing and activation. See [source monitoring](docs/NPCI_BROWSER_MONITOR.md) for the official pages and collection details.

Monitoring uses Google Chrome and Playwright, installed with the project requirements. The monitor guide also covers the optional Chromium setup.

## Common problems

| Symptom | What to do |
|---|---|
| Python, Git or Ollama is not recognised | Install it, reopen PowerShell and repeat the version check. |
| `run.ps1` is blocked | Use the `.cmd` commands above; do not change system security policy. |
| Restore says the checkout path is too long | Use a shorter folder; the preflight check protects the files. |
| Model service unavailable | Open Ollama. `ollama list` should show both configured models. |
| Model digest mismatch | Record the mismatch and ask the team before treating results as reproducible. |
| Vectors unavailable or only keyword retrieval works | Check step 6 and confirm you used the same configuration for embedding and serving. |
| Port 8765 is already in use | Check whether your existing server is running. Stop it, or use `serve --config config.npci.json --port 8767` and open port 8767. |
| An answer is incomplete or a check is unavailable | Open Answer details and the cited sources; include the question and result when reporting the case. |
| Graph status is degraded | Verify the matching source and graph package. Ordinary retrieval remains available. |
| Output is slow | Close unnecessary GPU-heavy programs and retry one request. Include timing and hardware details when reporting it. |

Keep source files, saved work and error messages when asking for help. Do not share credentials or personal documents in a public issue.

## Source updates reports HTTP 403

An HTTP 403 means the website rejected the automated request. Check the last successful timestamp. You can open the official listing and use **Add documents** for a PDF obtained manually. The monitor retains its previous snapshot and retries on schedule; an embedding rebuild is unnecessary.

## Existing local installations

`run.cmd` keeps an existing personal `config.json`. Pulling Git alone does not replace an active source release. To try this final source snapshot explicitly, restore with `tools/handoff.py restore --npci`, build embeddings with `app.py embed --config config.npci.json`, then run `app.py serve --config config.npci.json --port 8765` using the environment Python shown above. Stop the old server first. Keep your old config and data for rollback.

The isolated development preview, if retained, uses port 8766 and `run-preview.cmd`. Colleagues cloning the final main branch should use the normal port-8765 instructions above.
