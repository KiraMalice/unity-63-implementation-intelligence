# RELEASE_NOTES"éÝyø§yÔ v1.0.0 (2026-12-22)

First distribution release of the Unity 6.3 Implementation Intelligence evidence bundle.

## Contents

- 36 files, ~2 MiB, all hashed with SHA-256 in manifest/bundle-manifest.json and SHA256SUMS
- documentation/: FINAL_MASTER_REFERENCE, publication boundaries, validation report,
  agent entry point, maintenance guide, decompilation limitations
- datasets/: rights matrices and revalidation records (138 scope records), legal review queue
  (18 open items), applicability/implementation indexes, workflow + extension-point catalogues,
  behavioural evidence ledger, lifecycle map, namespace map, dependency graph, sequence diagrams
- retrieval/: search_evidence.py, DOCUMENT_INDEX.csv, RETRIEVAL_VALIDATION.json

## Download and verify

    python tools/download_bundle.py --manifest <manifest-url> --dest evidence
    python tools/verify_bundle.py --manifest <manifest-url> --dest evidence

## Known limitations

- Package source is NOT included (rights-gated; human legal review open).
- API signature partitions are NOT in the public bundle (private-bucket candidates).
- Retrieval is lexical; paraphrase-only queries can miss (router table compensates).
- Dossiers and recipes remain on the originating machine / private bucket.

Target Unity version: 6000.3.28f1. Answer for this version only.
