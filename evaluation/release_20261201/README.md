# Publication verification — 1 December 2026

The complete staged build was exported with `git checkout-index` into an isolated temporary directory before publication.

| Check | Observed result |
|---|---|
| Working-copy Python regression suite | 555 tests passed |
| Isolated staged-export Python regression suite | 555 tests passed in 17.322 seconds |
| Frontend JavaScript suites | All six passed: answer formatting, conversations, intake, monitoring, research and work items |
| NPCI source restoration and verification in staged export | Passed; 1,921 inventory records, 4,826 pages and 14,060 chunks |
| Dependency consistency | `pip check` passed |
| Candidate credential-pattern scan | No matching private keys or common API tokens found |
| Publication paths | No personal configuration, local databases, model weights, uploaded documents or temporary files staged |
| Staged whitespace check | Passed |

Source ZIP SHA-256: `ab4cf2ca21fd3a71d4e1615a5317683ce99d4a8646d764803bca03d0e2e3c998`.

Corpus fingerprint: `52c2486192075b9af67384f2e31982f00606af225bdecd1af006162fbdb1e96b`.

Registry fingerprint: `35d93649e11117af0aa1ced8019d6ebb3a3fe8571f44d92f25ae97e6e0776034`.

The isolated run reused the installed Python environment and hash-verified local reranker assets. It was not a fresh dependency download, full production embedding rebuild or independent answer evaluation. No new model-generated answers were assessed in this publication check. Browser presentation evidence is retained in [the presentation audit](../presentation_copy_20261130/README.md).

The preparation corrected missing Playwright/greenlet lockfile pins and refreshed the unpublished NPCI handoff manifest for the current portable configuration and withdrawal status files. Source ZIP content remained unchanged. Setup and remaining source-review limitations are in [the release guide](../../docs/GITHUB_UPDATE_20261201.md).
