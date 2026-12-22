# Validation Report — Unity 6.3 Final Implementation Intelligence

Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T05:46:30Z

## Summary

- PASSED: 18
- FAILED: 0
- SKIPPED: 0
- BLOCKED: 0
- NOT_APPLICABLE: 0

## Checks

| ID | Check | Status | Expected | Actual | Evidence |
|---|---|---|---|---|---|
| QA-01 | 93/93 package IDs represented | **PASSED** | 93 | 93 | PACKAGE_IMPLEMENTATION_INDEX.csv |
| QA-02 | 138/138 scope records, not collapsed | **PASSED** | 138 | 138 | PACKAGE_IMPLEMENTATION_INDEX.csv |
| QA-03 | every scope has tier+status | **PASSED** | 0 | 0 | index fields |
| QA-04 | dossier exists for every scope | **PASSED** | 0 | 0 | OUTPUTS/DOSSIERS |
| QA-05 | evidence rows carry valid labels | **PASSED** | all labeled | 828 rows | BEHAVIOUR_EVIDENCE_INDEX.jsonl |
| QA-06 | source pointers resolve (sample 40) | **PASSED** | 0 | 0 |  |
| QA-07 | index dossier paths resolve | **PASSED** | 0 | 0 | index.dossier column |
| QA-08 | all CSV/JSONL/JSON parse | **PASSED** | 0 | 0 |  |
| QA-09 | dependency graph reconciles | **PASSED** | 0 | 0 | PACKAGE_DEPENDENCY_GRAPH.json |
| QA-09b | asmdef edges reference known scopes | **PASSED** | 0 | 0 | ASMDEF_REFERENCE_EDGES.json |
| QA-10 | mermaid diagrams basic syntax | **PASSED** | 0 | 0 | SEQUENCE_DIAGRAMS (rendering not verified; basic syntax only) |
| QA-11 | recipe statuses valid+supported | **PASSED** | 0 | 0 |  |
| QA-12 | test statuses truthful labels | **PASSED** | 0 | 0 | TEST_CONTRACT_MAP.csv |
| QA-13 | experiments record Editor+Pipeline versions | **PASSED** | 6000.3.28f1 + pipeline 1.2.0 | recorded | EXPERIMENT_RECORDS.json |
| QA-14 | benchmark artifacts exist | **PASSED** | report+results+fixture | present | AGENT_BENCHMARK/ |
| QA-15 | retrieval results reconcile | **PASSED** | 32 questions, recall>=0.85 | 32 q, recall 0.9688 | RETRIEVAL_VALIDATION.json |
| QA-16 | baseline inputs unchanged (re-hash) | **PASSED** | 0 | 0 mismatches of 43 hashed |  |
| QA-17 | all new outputs hashed | **PASSED** | manifest covers run tree | 304 files | INTEGRITY/SHA256_MANIFEST.csv |

Skipped/blocked checks were never converted to passes. NOT_APPLICABLE items: none in this run; all checks executed.