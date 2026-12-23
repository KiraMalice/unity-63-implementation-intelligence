# Agent Instructions — Unity 6.3 Implementation Intelligence

## Scope and canonical source

This repository is the canonical machine-readable knowledge base for **Unity Editor 6000.3.28f1**. The current release is **1.1.0**. The corpus lives under `knowledgebase/releases/1.1.0/`.

The repository is private. The connected GitHub identity must have permission to read it. An access-denied response is an authorization problem, not evidence that a file does not exist.

## Mandatory reading

1. This file.
2. `llms.txt`.
3. `knowledgebase/releases/1.1.0/LLM_ENTRY_POINT.md`.
4. `docs/LLM_USAGE.md`.
5. `knowledgebase/releases/1.1.0/evidence/final_run/OUTPUTS/RETRIEVAL_SYSTEM/AGENT_ENTRY_POINT.md`.

## Retrieval procedure

1. Classify the task: package behaviour, exact API, editor construction, cross-package workflow, runtime lifecycle, experiment/test, or rights/provenance.
2. Open `knowledgebase/releases/1.1.0/catalog/packages/index.json`.
3. Open only relevant package catalogues under `catalog/packages/<package-id>.json`.
4. Retrieve the smallest useful dossier, API partition, recipe, workflow, experiment, validation, or rights record.
5. Read the actual evidence file. An index row, file name, or provenance reference is a locator, not proof.
6. Check `OUTPUTS/UNKNOWN_AND_GAPS_REGISTER.csv` when evidence is incomplete.
7. Cite repository path and a useful heading, line, or record ID.

Do not load the entire manifest, master index, or large API JSONL partitions into context unless the task requires them.

## Evidence routing

| Task | Preferred evidence |
|---|---|
| Package behaviour | `evidence/final_run/OUTPUTS/DOSSIERS/<scope>/ANALYSIS.md`; `DEEPENING.md` when present |
| Exact API/signature | `evidence/baseline/API_INDEX/PACKAGE_PARTITIONS/` or `ASSEMBLY_PARTITIONS/` |
| Editor implementation | `evidence/final_run/OUTPUTS/CONSTRUCTION_RECIPES/` |
| Cross-package design | `evidence/final_run/OUTPUTS/CROSS_PACKAGE_WORKFLOWS/` |
| Observed runtime/editor behaviour | `evidence/final_run/OUTPUTS/LIVE_EDITOR_EXPERIMENTS/` and sample/test evidence |
| Claim traceability | `evidence/final_run/OUTPUTS/BEHAVIOUR_EVIDENCE_INDEX.jsonl` and dossier source-scan records |
| Known limitations | `evidence/final_run/OUTPUTS/UNKNOWN_AND_GAPS_REGISTER.csv` |
| Rights | `evidence/baseline/LICENSING_AND_PUBLICATION/` and `evidence/final_run/OUTPUTS/LICENSING_AND_PROVENANCE/` |

## Evidence labels

Preserve available labels exactly: `DIRECTLY_OBSERVED`, `VERIFIED_BY_TEST`, `OFFICIALLY_DOCUMENTED`, `STRONGLY_INFERRED`, `HYPOTHESIS`, `UNKNOWN`, and `NOT_APPLICABLE`.

Do not upgrade inference to observation. A test fixture is not proof that a test ran. An experiment applies only to its recorded setup. API metadata establishes recorded signatures, not the complete implementation.

## GitHub-native manifest and integrity

The canonical manifest is `knowledgebase/releases/1.1.0/manifest.json`. Each record contains the exact repository path, byte size, and Git blob object ID.

The field `git_blob_sha1` is a Git object ID, **not a SHA-256 digest of raw file bytes**. The verifier computes the canonical Git blob preimage (`blob <size>\0<content>`) and compares the resulting SHA-1 object ID and file size. Run `python tools/verify_knowledgebase.py` after cloning or updating.

Use manifest paths exactly. The catalogue already accounts for legacy filename normalization and maps each file to its actual GitHub path. Do not construct paths by replacing characters or by guessing aliases.

## Rights and publication

Preserve each record's `rights_classification` and `rights_note`. Repository visibility does not grant redistribution rights. The published knowledge base retains restrictive and unclear classifications and the open human legal review queue. Do not republish material beyond the recorded publication boundary.

## Response rules

- State Unity 6000.3.28f1 when presenting version-specific implementation guidance.
- Cite repository paths and useful line/record pointers.
- State when evidence is missing, ambiguous, truncated, or metadata-only.
- Do not invent implementation details from type names or signatures.
- Fetch the minimum evidence set needed for a reliable answer.

## Additional mandatory evidence contracts

For consequential or unfamiliar API claims, apply [docs/API_EVIDENCE_CARD_STANDARD.md](docs/API_EVIDENCE_CARD_STANDARD.md). Record exact Unity/package version, symbol, assembly, primary source, source locator, evidence level, scope, what the evidence does not prove, validation artifacts and rights.

For substantial implementation tasks, apply [docs/IMPLEMENTATION_EVIDENCE_VERIFICATION_PROTOCOL.md](docs/IMPLEMENTATION_EVIDENCE_VERIFICATION_PROTOCOL.md). Build a requirement-to-evidence matrix, select verification profiles VP-01–VP-08, retain native test/build artifacts and report NOT_RUN/BLOCKED gaps honestly. Do not claim a fixture is TESTED without an actual run record. Do not claim performance improvement without a paired pre-change baseline and repeated comparable runs.
