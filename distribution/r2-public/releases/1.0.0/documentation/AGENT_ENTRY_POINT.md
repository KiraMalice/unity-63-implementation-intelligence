# Retrieval System — Agent Entry Point and Usage Guide

Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:58:27Z

## What this is

A deterministic lexical retrieval layer over the Unity 6.3 implementation-intelligence corpus. No external services,
no vector database: stable document IDs, TF-IDF token matching, version-scoped to Unity 6000.3.28f1 outputs.

## How to use it (for a coding agent)

1. Route the task with the task-to-document router in FINAL_MASTER_REFERENCE.md.
2. Retrieve with the search function documented in RETRIEVAL_VALIDATION.json (method: TF-IDF over
   doc_tokens). Query with the developer's words plus one category synonym if results are thin.
3. Prefer the smallest evidence set: dossier ANALYSIS.md for package behavior, DEEPENING.md for traced workflows,
   CONSTRUCTION_RECIPES for build steps, LIVE_EDITOR_EXPERIMENTS for verified behavior,
   OUTPUTS/ASSEMBLY_AND_TYPE_MAP + baseline API_INDEX for exact signatures.
4. Every claim you surface keeps its evidence label (DIRECTLY_OBSERVED / VERIFIED_BY_TEST / OFFICIALLY_DOCUMENTED /
   STRONGLY_INFERRED / HYPOTHESIS / UNKNOWN / NOT_APPLICABLE) and its file:line pointer.
5. Version rule: answer for Unity 6000.3.28f1 only; do not mix in other-version documentation.

## Document inventory

- OUTPUTS/DOSSIERS/<scope>/ANALYSIS.md + SOURCE_SCAN_EVIDENCE.jsonl + DEEPENING.md (12 deepened)
- OUTPUTS/PACKAGE_IMPLEMENTATION_INDEX.csv, PACKAGE_ANALYSIS_APPLICABILITY.csv (138 scopes / 93 IDs)
- OUTPUTS/WORKFLOW_CATALOGUE.csv, EXTENSION_POINT_CATALOGUE.csv, LIFECYCLE_AND_OWNERSHIP_MAP.jsonl
- OUTPUTS/BEHAVIOUR_EVIDENCE_INDEX.jsonl (claim-to-evidence ledger)
- OUTPUTS/CONSTRUCTION_RECIPES/CR-01..CR-10, CROSS_PACKAGE_WORKFLOWS/01..05
- OUTPUTS/LIVE_EDITOR_EXPERIMENTS/, SAMPLES_AND_TESTS_DEEP_REVIEW/
- OUTPUTS/ASSEMBLY_AND_TYPE_MAP/NAMESPACE_MAP.csv; baseline API_INDEX (lossless, per-assembly partitions)
- OUTPUTS/UNKNOWN_AND_GAPS_REGISTER.csv

## Validation result

- 32-question validation set: relevant evidence in top-5 for 31 questions
  (recall@5 = 0.9688). Target 0.85 met: yes.
- Correction cycle applied: not needed.

## Known limitations

- Lexical matching misses paraphrase-only queries; the router table compensates for the common cases.
- The API type lookup index is included capped (head); exact-signature lookups should go to the baseline
  per-assembly partitions.
- Restricted materials are referenced by metadata/links only, never copied into this index.
