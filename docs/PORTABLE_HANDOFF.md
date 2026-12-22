# PORTABLE HANDOFF — LLM onboarding

You are a coding or research agent receiving the Unity 6.3 Implementation Intelligence knowledge base. Current release: **1.1.0**, scoped to Unity Editor **6000.3.28f1**.

## 1. Establish access

This GitHub repository is private. Confirm that your connected GitHub identity can read it. If access is denied, report the permission issue rather than assuming files are absent.

## 2. Read operating instructions

Read `AGENTS.md`, `llms.txt`, `docs/LLM_USAGE.md`, and `knowledgebase/releases/1.1.0/LLM_ENTRY_POINT.md`. For retrieval semantics, read `knowledgebase/releases/1.1.0/evidence/final_run/OUTPUTS/RETRIEVAL_SYSTEM/AGENT_ENTRY_POINT.md`.

## 3. Retrieve relevant evidence

1. Open `knowledgebase/releases/1.1.0/catalog/packages/index.json`.
2. Identify relevant package IDs.
3. Open the corresponding catalogue under `catalog/packages/`.
4. Retrieve the smallest relevant dossier, API partition, recipe, workflow, experiment, test, or rights record.
5. Read the evidence file itself. Do not answer from filenames or catalogue summaries alone.

Do not dump the full manifest, master index, or large API/type-index JSONL files into context.

## 4. Local clone and search

```bash
git clone https://github.com/KiraMalice/unity-63-implementation-intelligence.git
cd unity-63-implementation-intelligence
python tools/search_knowledgebase.py --query "<package or concept>"
python tools/verify_knowledgebase.py
```

Use `--include-api` for exact API lookup and `--package <package-id>` to filter. The checked-in repository is the data source; there is no secondary bundle to download.

## 5. Integrity verification

The release manifest records each GitHub path, byte size, and Git blob object ID. Run `tools/verify_knowledgebase.py` to check all indexed files against the local clone. It verifies Git blob object IDs, not SHA-256 checksums.

## 6. Evidence discipline

- Answer for Unity 6000.3.28f1 unless asked to compare versions.
- Preserve evidence labels: `DIRECTLY_OBSERVED`, `VERIFIED_BY_TEST`, `OFFICIALLY_DOCUMENTED`, `STRONGLY_INFERRED`, `HYPOTHESIS`, `UNKNOWN`, `NOT_APPLICABLE`.
- API records describe signatures and metadata; they are not complete source implementations.
- Samples, fixtures, and experiments must be described within their recorded context.
- Keep repository paths and useful line/record pointers with claims.
- Preserve `rights_classification` and `rights_note`. Repository visibility does not override them.