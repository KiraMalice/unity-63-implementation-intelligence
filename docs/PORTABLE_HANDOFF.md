# PORTABLE_HANDOFF — receiving-LLM onboarding

You are a capable coding agent onboarding onto the Unity 6.3 Implementation
Intelligence corpus on a new machine. Follow these steps in order.

## 1. Obtain the repository

    git clone https://github.com/KiraMalice/unity-63-implementation-intelligence

If the repository is private, ask the human operator for access.

## 2. Identify the required bundle version

Read manifest/latest.json (local copy) or channels/stable.json in the public R2
bucket once published. The current release is recorded in
releases/RELEASE_NOTES.md.

## 3. Download and verify the bundle

    python tools/download_bundle.py --manifest manifest/bundle-manifest.json --dest evidence
    python tools/verify_bundle.py --manifest manifest/bundle-manifest.json --dest evidence

The downloader resumes partial files, skips already-valid files, and verifies
every file by size and SHA-256. Never proceed with failed verifications.

## 4. Private datasets (if you have credentials)

Controlled material lives in the R2 private bucket. Retrieval requires an R2
API token configured in rclone by the operator (config/storage.example.json
documents the expected shape). Do not request broader access than needed and
never store credentials inside this repository.

## 5. Initialise retrieval

    python tools/search_evidence.py --root evidence --query "<package or concept>"

Retrieval is lexical matching over the document index
(retrieval/DOCUMENT_INDEX.csv in the bundle). Route with the task-to-document
table in the bundle's AGENT_ENTRY_POINT.md.

## 6. Evidence discipline

- Keep every claim's evidence label (DIRECTLY_OBSERVED / VERIFIED_BY_TEST /
  OFFICIALLY_DOCUMENTED / STRONGLY_INFERRED / HYPOTHESIS / UNKNOWN).
- Answer for Unity 6000.3.28f1 only.
- Distinguish API metadata from implementation source; samples from production;
  tests from test execution; experiment reports from general claims.
- Treat restricted material as metadata-and-link-only.
