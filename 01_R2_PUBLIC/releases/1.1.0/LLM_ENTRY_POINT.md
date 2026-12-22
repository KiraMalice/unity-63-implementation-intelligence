# LLM Entry Point — Unity 6.3 Implementation Intelligence Evidence (v1.1.0)

Target: Unity Editor 6000.3.28f1 · Published 2026-12-22: 1,065 evidence files, 92 package catalogues · Corpus rights matrix: 93 packages / 138 scope records

Every file below is an ordinary public HTTPS object in the Cloudflare R2 bucket
unity-63-ii-public. No Cloudflare account, API token, or custom tooling is needed:
a plain HTTP GET is enough.

## Operating protocol for a receiving LLM

1. Retrieve the master catalogue: https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.1.0/catalog/master-index.json
2. Identify the package or subsystem relevant to the question.
3. Retrieve the package index: https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.1.0/catalog/packages/index.json
   or one package catalogue directly: https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.1.0/catalog/packages/<package-id>.json
   (for example https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.1.0/catalog/packages/com.unity.inputsystem.json)
4. Follow the individual file URLs from the catalogue.
5. Inspect the actual contents of each file you cite.
6. Preserve provenance and version information in anything you produce.
7. Distinguish source code from metadata and documentation: API records describe
   signatures; dossiers are analysis; a provenance reference to a source file is
   NOT the source file itself.
8. State explicitly when requested evidence is unavailable here (see Known omissions).

## Key resources

- Release manifest (every published object, with SHA-256): https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.1.0/manifest.json
- Master catalogue: https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.1.0/catalog/master-index.json
- Package index: https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.1.0/catalog/packages/index.json
- Evidence-type index: https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.1.0/catalog/evidence-types.json
- Checksums: https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.1.0/SHA256SUMS
- Previous release (v1.0.0 bundle manifest): https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.0.0/manifest.json

## Representative evidence files (tested 2026-12-22)

- Input System dossier: https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.1.0/evidence/final_run/OUTPUTS/DOSSIERS/com.unity.inputsystem@1.20.1_cache/ANALYSIS.md
- Rights summary (all packages): https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.1.0/evidence/baseline/LICENSING_AND_PUBLICATION/COMPONENT_RIGHTS_MATRIX.csv
- Namespace map: https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.1.0/evidence/final_run/OUTPUTS/ASSEMBLY_AND_TYPE_MAP/NAMESPACE_MAP.csv
- Legal review queue: https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.1.0/evidence/final_run/OUTPUTS/LICENSING_AND_PROVENANCE/LEGAL_REVIEW_QUEUE.csv

Large files: the type lookup index (final_run/OUTPUTS .../TYPE_LOOKUP_INDEX or
baseline/API_INDEX/TYPE_LOOKUP_INDEX.jsonl, ~6.6 MiB) and per-package API partitions
(up to ~5 MiB) are complete but large for a single LLM context; fetch them selectively.

## Local bulk download (optional)

Coding agents that prefer a local copy can download the whole collection with the
repository tools (GitHub: KiraMalice/unity-63-implementation-intelligence):

    python tools/download_bundle.py --manifest https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.1.0/manifest.json --dest evidence
    python tools/verify_bundle.py --manifest evidence/manifest.json --dest evidence
    python tools/search_evidence.py --root evidence --query "<terms>"

## Known omissions (not published here)

- Verbatim Unity package sources (~3.95 GiB archive) — local-only.
- Unity working projects and the source-discovery tree — local-only.
- Assembly Intelligence binaries — local-only.
- Rights classifications and the 18-item legal review queue (LRQ-001..018) are
  retained as metadata on every relevant record. This public-read distribution is an
  operator decision for education; it does not reclassify or clear restricted material.

Access note: 193 object keys containing # were published with # replaced by _ for URL safety (see the manifest key_normalization field); every published URL in these catalogues is already in its final working form.

Access note: this endpoint is the rate-limited r2.dev development endpoint. For small
class usage (up to ~5 concurrent readers) it is adequate; clients should retry HTTP
429/5xx with exponential backoff.
