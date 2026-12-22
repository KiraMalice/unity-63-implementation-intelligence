# PORTABLE HANDOFF — LLM onboarding

You are a coding or research agent receiving the Unity 6.3 Implementation Intelligence corpus. Current release: **1.1.0**, scoped to Unity Editor **6000.3.28f1**.

## 1. Establish access

This GitHub repository is private. Confirm that your connected GitHub identity can read it. A 404 may be an authorization issue, not proof of absence. Otherwise use the public R2 URLs in the release entry point.

## 2. Read the operating instructions

Read AGENTS.md, llms.txt, docs/LLM_USAGE.md, and 01_R2_PUBLIC/releases/1.1.0/LLM_ENTRY_POINT.md. For retrieval semantics, read 01_R2_PUBLIC/releases/1.1.0/evidence/final_run/OUTPUTS/RETRIEVAL_SYSTEM/AGENT_ENTRY_POINT.md.

## 3. Retrieve relevant evidence

1. Open 01_R2_PUBLIC/releases/1.1.0/catalog/packages/index.json.
2. Identify the relevant package ID or IDs.
3. Open only the corresponding catalogue under catalog/packages/.
4. Retrieve the smallest relevant dossier, API partition, recipe, workflow, experiment, test, or rights record.
5. Read the evidence file itself; do not answer from filenames or catalogue summaries alone.

Do not dump the full manifest, master index, or large API/type-index JSONL files into context. Use them as routing data and narrow retrieval.

## 4. Local clone and search

    git clone https://github.com/KiraMalice/unity-63-implementation-intelligence.git
    cd unity-63-implementation-intelligence
    python tools/search_knowledgebase.py --query "<package or concept>"

Use --include-api for exact API lookup and --package <package-id> to filter. The 1.1.0 corpus is already in 01_R2_PUBLIC; a separate download is unnecessary for reading.

## 5. Exact download and integrity

The GitHub mirror is not a proven byte-for-byte replica of R2. Some paths require source_path fallback and some file sizes differ. For exact integrity, download and verify the R2 release:

    python tools/download_bundle.py --manifest https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.1.0/manifest.json --dest evidence
    python tools/verify_bundle.py --manifest https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.1.0/manifest.json --dest evidence

## 6. Evidence discipline

Answer for Unity 6000.3.28f1. Preserve DIRECTLY_OBSERVED / VERIFIED_BY_TEST / OFFICIALLY_DOCUMENTED / STRONGLY_INFERRED / HYPOTHESIS / UNKNOWN / NOT_APPLICABLE labels. API metadata is not implementation source. Test fixtures are not proof of execution. Experiments apply only to recorded setups. Cite repository paths and record/line pointers. Preserve rights_classification and rights_note; public access is not a licence grant.