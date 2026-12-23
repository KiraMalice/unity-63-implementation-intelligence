# LLM Usage Guide

## Canonical access

The GitHub repository is the canonical machine-readable knowledge base. Current release: **1.1.0**, Unity Editor **6000.3.28f1**. The repository is private, so the connected GitHub identity must have read permission. A local clone contains the knowledge base; no separate storage download is required.

## Retrieval through GitHub

1. Read `AGENTS.md`, `llms.txt`, and `knowledgebase/releases/1.1.0/LLM_ENTRY_POINT.md`.
2. Open `knowledgebase/releases/1.1.0/catalog/packages/index.json`.
3. Identify the relevant package ID or IDs.
4. Open only the package catalogue under `knowledgebase/releases/1.1.0/catalog/packages/<package-id>.json`.
5. Retrieve the smallest relevant dossier, API partition, recipe, workflow, experiment, validation, or rights record.
6. Read the evidence file itself. Retain version, path, evidence label, provenance, and rights metadata.

Do not assume repository code search covers every file. Use exact paths from a catalogue or the GitHub-native manifest. Fetch large JSONL/API partitions selectively; do not insert the complete manifest or type index into context unless required.

## GitHub-native manifest

The current manifest is `knowledgebase/releases/1.1.0/manifest.json`. Each file entry records:
- `path`: exact repository path.
- `git_blob_sha1`: Git blob object ID for the file content.
- `size_bytes`: byte size recorded in the repository tree.
- `category`, `package_id`, `package_version`.
- `provenance`, `rights_classification`, and `rights_note`.
- `source_path`: original relative path where a legacy filename was normalized.

The Git object ID is not a SHA-256 checksum. The verifier recomputes the Git blob object ID from the exact file bytes and checks size.

## Local clone, search, and verification

```bash
git clone https://github.com/KiraMalice/unity-63-implementation-intelligence.git
cd unity-63-implementation-intelligence
python tools/search_knowledgebase.py --query "input system rebinding"
python tools/search_knowledgebase.py --query "InputAction ReadValue" --include-api
python tools/verify_knowledgebase.py
```

Use `--package com.unity.inputsystem` to narrow a search to a package and `--root <path>` to search a different local release tree. API partitions are excluded by default because some are large; pass `--include-api` for exact signatures and members.

## Evidence selection

| Question | Start with | Inspect next |
|---|---|---|
| Package behaviour | Package catalogue | `DOSSIERS/<scope>/ANALYSIS.md`; `DEEPENING.md` if present |
| Exact API | Package catalogue | `baseline/API_INDEX/PACKAGE_PARTITIONS/` or `ASSEMBLY_PARTITIONS/` |
| Editor feature construction | Construction recipes | Related dossier and API records |
| Multi-package design | Cross-package workflows | Package dossiers and behaviour ledger |
| Lifecycle/runtime behaviour | Live editor experiments | Lifecycle map and test evidence |
| Evidence traceability | Behaviour evidence index | Dossier source-scan record and cited section |
| Unknowns | Unknowns and gaps register | Retrieval validation and dossier |
| Publication rights | Rights records | Publication boundaries and per-record metadata |

## Evidence and citation discipline

- Preserve `DIRECTLY_OBSERVED`, `VERIFIED_BY_TEST`, `OFFICIALLY_DOCUMENTED`, `STRONGLY_INFERRED`, `HYPOTHESIS`, `UNKNOWN`, and `NOT_APPLICABLE` labels.
- API metadata establishes recorded signatures, not the full implementation.
- Source-scan records describe collection and traceability; they are not original Unity package source.
- Samples and test fixtures do not prove production usage or successful test execution.
- Experiments apply only to their recorded environment and result.
- Cite exact repository paths and useful headings, line numbers, or record IDs.
- Preserve `rights_classification` and `rights_note`.

## Limitations

The verbatim Unity package-source archive (~3.95 GiB), Unity working projects, source-discovery working tree, and Assembly Intelligence binaries are not included in this release. Do not infer their contents from indexes or analysis notes. The 92 package catalogues are a published subset of the wider 93-package / 138-scope analysis inventory.

## Evidence-first implementation standards

Use [API_EVIDENCE_CARD_STANDARD.md](API_EVIDENCE_CARD_STANDARD.md) to record exact API claims, their version and source locator, evidence level, limitations and rights. Use [IMPLEMENTATION_EVIDENCE_VERIFICATION_PROTOCOL.md](IMPLEMENTATION_EVIDENCE_VERIFICATION_PROTOCOL.md) to map requirements to evidence, qualify executable fixtures, choose verification profiles and retain standardized run artifacts.

The protocol distinguishes EditMode, PlayMode, manual Editor interaction, clean consumer install, Player build, migration, performance and cross-package integration. A successful compile or build is not proof of all requirements. Performance claims require an untouched baseline and at least three comparable runs; otherwise report NOT ESTABLISHED.
