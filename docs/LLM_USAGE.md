# LLM Usage Guide

## Online retrieval through GitHub

1. Confirm the connected GitHub identity can read this private repository.
2. Read AGENTS.md, llms.txt, and 01_R2_PUBLIC/releases/1.1.0/LLM_ENTRY_POINT.md.
3. Open catalog/packages/index.json and identify relevant package IDs.
4. Open only the selected catalogue under catalog/packages/.
5. Retrieve the relevant dossier, API partition, recipe, workflow, experiment, validation, or rights record.
6. Read the evidence file itself. Retain its version, path, evidence label, provenance, and rights metadata.

Do not assume GitHub code search covers every file. Use exact paths from a catalogue, manifest, or repository tree. Fetch large JSONL/API files selectively; do not add the complete manifest or type index to context unless required.

## GitHub mirror paths and integrity

Manifest paths are relative to the R2 release root. Prefix normal paths with 01_R2_PUBLIC/ to open them in this repository.

Example:

    Manifest: releases/1.1.0/evidence/<relative-file>
    GitHub:   01_R2_PUBLIC/releases/1.1.0/evidence/<relative-file>

R2 keys containing # were normalized to _ in the manifest path. The original relative path remains in source_path. The audit found 193 records whose normalized path does not resolve directly in the GitHub tree. For those, use:

    01_R2_PUBLIC/releases/1.1.0/evidence/<source_path>

Use the literal # from source_path in the repository path.

The mirror contains all 1,065 evidence files, but it is not a proven byte-identical copy of the R2 objects. The audit found 260 file-size differences against the upstream manifest. Some may be due to line-ending normalization; the GitHub blobs have not all been independently SHA-256 checked. Do not claim the mirror passed upstream integrity verification.

For exact byte integrity, download and verify from the R2 manifest:

    python tools/download_bundle.py --manifest https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.1.0/manifest.json --dest evidence
    python tools/verify_bundle.py --manifest https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.1.0/manifest.json --dest evidence

## Evidence selection

| Question | Start with | Inspect next |
|---|---|---|
| Package behaviour | Package catalogue | DOSSIERS/<scope>/ANALYSIS.md; DEEPENING.md if present |
| Exact API | Package catalogue | baseline/API_INDEX/PACKAGE_PARTITIONS or ASSEMBLY_PARTITIONS |
| Editor feature construction | Construction recipes | Related dossier and API records |
| Multi-package design | CROSS_PACKAGE_WORKFLOWS | Package dossiers and behaviour ledger |
| Lifecycle/runtime behaviour | LIVE_EDITOR_EXPERIMENTS | Lifecycle map and test evidence |
| Evidence traceability | BEHAVIOUR_EVIDENCE_INDEX.jsonl | Dossier source-scan record and cited section |
| Unknowns | UNKNOWN_AND_GAPS_REGISTER.csv | Retrieval validation and dossier |
| Publication rights | Rights records | Publication boundaries and per-record metadata |

## Local search

After cloning the repository:

    python tools/search_knowledgebase.py --query "input system rebinding"
    python tools/search_knowledgebase.py --query "InputAction ReadValue" --include-api
    python tools/search_knowledgebase.py --query "binding overrides" --package com.unity.inputsystem

The helper is a lexical first-pass locator, not a semantic substitute for reading evidence.

## Evidence and citation discipline

- Preserve DIRECTLY_OBSERVED, VERIFIED_BY_TEST, OFFICIALLY_DOCUMENTED, STRONGLY_INFERRED, HYPOTHESIS, UNKNOWN, and NOT_APPLICABLE labels.
- API metadata proves recorded signatures, not the full implementation.
- Source-scan records describe collection and traceability; they are not original Unity package source.
- Samples and test fixtures do not prove production usage or successful test execution.
- Experiments apply only to their recorded environment and result.
- Cite exact paths and useful headings, line numbers, or record IDs.
- Preserve rights_classification and rights_note.

## Access limitations

This GitHub repository is private. A model without connected access cannot read files merely from the URL. Grant its GitHub identity access, use a local clone, or use the public R2 URLs in the release entry point.