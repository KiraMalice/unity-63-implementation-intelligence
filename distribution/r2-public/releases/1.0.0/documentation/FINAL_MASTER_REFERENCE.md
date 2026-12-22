# FINAL MASTER REFERENCE — Unity 6.3 Implementation Intelligence, Live Editor Verification & Agent Readiness

Run: `final-impl-intel-20261222-034528` · Released: 2026-12-22 · Status: COMPLETE (local, controlled)

This file is the canonical entry point for the whole deliverable. Everything below is stored under
`C:\Users\Jeanne\Documents\Unity Projects\Package Extraction Project\Unity_6_3_Final_Implementation_Intelligence\`
(referred to as RUN from here on). Notion is the human-readable front end; this tree is the canonical repository.

## 1. Project overview

A source-grounded, version-aware implementation-intelligence system for the accepted Unity 6.3 package corpus,
validated against the exact target Editor with live experiments, built for use by both humans and coding agents.
It answers: how each package is implemented, how its workflows behave at runtime and in the Editor, how to
construct against it, which APIs are correct for Unity 6.3, and what is known vs observed vs inferred vs unknown.

## 2. Target versions

| Component | Version | Note |
|---|---|---|
| Unity Editor | 6000.3.28f1 (rev 8f082d2fe476) | exact target; all live evidence produced on it |
| Unity CLI | 1.3.0 | 1.4.0 available; update deferred per preservation rule |
| com.unity.pipeline | 1.2.0 | drives experiments in the isolated validation project |
| com.unity.test-framework | 1.6.0 | test execution vehicle |
| Corpus | 93 package IDs / 138 scope records | 63 PackageCache + 75 BuiltInPackages |

Validation project: `Unity_6_3_Validation_Project` (isolated, created via `unity projects create`, 3D/URP template,
no cloud link). The primary project `Package Extraction Project (Universal 3D)` was not modified; the original
archive and accepted baseline outputs remain unchanged (re-hashed, QA-16).

## 3. Scope and coverage

- 138/138 scope records carry an evidence tier, priority, rights status, analysis status and rationale.
- Tiers: TIER_A 17 · TIER_B;TIER_E 13 · TIER_C 26 · TIER_D 76 · TIER_E 6.
- Analysis: 43 scopes deep-scanned (`deep_scan_complete`), 95 contract dossiers.
- All 12 initial implementation references deepened (13 scopes deepened 2026-12-22, including the
  com.unity.ext.nunit built-in mirror): ai.assistant, ai.inference, burst, collab-proxy, collections,
  dt.app-ui, ext.nunit (cache + builtin), ide.rider, mono-cecil, newtonsoft-json, pipeline, visualscripting.
- Engine-backed / internal / metadata-only / unknown packages have honest boundary dossiers (76 TIER_D rows
  are engine-backed contract dossiers; none claims recovered engine source).

## 4. Evidence model

Every behavioural claim in this deliverable carries a label in `OUTPUTS\BEHAVIOUR_EVIDENCE_INDEX.jsonl`
(828 rows): DIRECTLY_OBSERVED (source), VERIFIED_BY_TEST (live Editor/test), OFFICIALLY_DOCUMENTED,
STRONGLY_INFERRED, HYPOTHESIS, UNKNOWN, NOT_APPLICABLE. Live experiments EXP-01..EXP-04 and the benchmark
suite are VERIFIED_BY_TEST; everything else is labelled accordingly. No claim is presented as observed
when it is inferred, and no inferred claim is presented as verified.

## 5. Architecture of the deliverable (task-to-document router)

| If you need to… | Go to |
|---|---|
| How do I use API X? | `OUTPUTS\ASSEMBLY_AND_TYPE_MAP\NAMESPACE_MAP.csv`; then the package's dossier (`OUTPUTS\DOSSIERS\<scope_id>\ANALYSIS.md`) for implementation context; baseline type lookup at `..\Unity_6_3_Implementation_Intelligence\API_INDEX\TYPE_LOOKUP_INDEX.jsonl` |
| How is package X implemented? | `OUTPUTS\DOSSIERS\<scope_id>\ANALYSIS.md` (+ `DEEPENING.md` where present); supporting rows in `OUTPUTS\BEHAVIOUR_EVIDENCE_INDEX.jsonl` |
| How do I build feature Y? | `OUTPUTS\CONSTRUCTION_RECIPES\` (CR-01..CR-10, status-labelled); working fixtures in `OUTPUTS\REFERENCE_IMPLEMENTATIONS\validation_project_fixtures\` |
| How do I create an Editor extension? | CR-01 (window/menu), CR-05 (InitializeOnLoad), CR-09 (domain-reload-safe state), CR-10 (cross-package tool registration); `OUTPUTS\CROSS_PACKAGE_WORKFLOWS\01_editor_extension_tooling.md`; `OUTPUTS\EXTENSION_POINT_CATALOGUE.csv` |
| Why does this lifecycle/event/serialization workflow fail? | `OUTPUTS\LIFECYCLE_AND_OWNERSHIP_MAP.jsonl`; CR-03/CR-04/CR-05/CR-09; `OUTPUTS\LIVE_EDITOR_EXPERIMENTS\` (EXP-02 lifecycle, EXP-03 domain reload, EXP-04 contracts); `OUTPUTS\UNKNOWN_AND_GAPS_REGISTER.csv` |
| Which package or assembly owns this feature? | `OUTPUTS\PACKAGE_IMPLEMENTATION_INDEX.csv` (assemblies/workflows columns); `OUTPUTS\ARCHITECTURE_GRAPHS\ASMDEF_REFERENCE_EDGES.json`; `OUTPUTS\ASSEMBLY_AND_TYPE_MAP\NAMESPACE_MAP.csv` |
| How do these packages work together? | `OUTPUTS\CROSS_PACKAGE_WORKFLOWS\` (5 subsystem guides); `OUTPUTS\ARCHITECTURE_GRAPHS\PACKAGE_DEPENDENCY_GRAPH.json`; `OUTPUTS\WORKFLOW_CATALOGUE.csv` |
| Which API is correct for Unity 6.3? | `OUTPUTS\PACKAGE_IMPLEMENTATION_INDEX.csv` (versions); dossier version notes; `OUTPUTS\LIVE_EDITOR_EXPERIMENTS\EXPERIMENT_RECORDS.json` (versions actually exercised) |
| How do I test or reproduce this behaviour? | `OUTPUTS\SAMPLES_AND_TESTS_DEEP_REVIEW\TEST_CONTRACT_MAP.csv`; CR-06 (test fixtures); `Unity_6_3_Validation_Project\Assets\Experiments\` (live fixtures); `OUTPUTS\AGENT_BENCHMARK\BENCHMARK_REPORT.md` |
| What is documented, observed, inferred or still unknown? | `OUTPUTS\BEHAVIOUR_EVIDENCE_INDEX.jsonl` (label field); `OUTPUTS\UNKNOWN_AND_GAPS_REGISTER.csv` (209 rows); `OUTPUTS\DECOMPILATION_LIMITATIONS.md` |

## 6. Capability summary (what is actually in the tree)

| Area | Artifact | Scale |
|---|---|---|
| Applicability | `OUTPUTS\PACKAGE_ANALYSIS_APPLICABILITY.csv`, `PACKAGE_APPLICABILITY_SUMMARY.csv` | 138 scope rows / 93 IDs |
| Implementation index | `OUTPUTS\PACKAGE_IMPLEMENTATION_INDEX.csv` | 138 rows, tier+priority+rights+dossier |
| Dossiers | `OUTPUTS\DOSSIERS\<scope_id>\ANALYSIS.md` | 138 dossiers |
| Evidence ledger | `OUTPUTS\BEHAVIOUR_EVIDENCE_INDEX.jsonl` | 828 labelled rows |
| Workflows | `OUTPUTS\WORKFLOW_CATALOGUE.csv` | 828 rows (trigger→completion→cleanup) |
| Extension points | `OUTPUTS\EXTENSION_POINT_CATALOGUE.csv` | 828 rows |
| Lifecycle/ownership | `OUTPUTS\LIFECYCLE_AND_OWNERSHIP_MAP.jsonl` | construction→destruction edges |
| Architecture graphs | `OUTPUTS\ARCHITECTURE_GRAPHS\` | dependency graph + asmdef edges |
| Assembly/type map | `OUTPUTS\ASSEMBLY_AND_TYPE_MAP\NAMESPACE_MAP.csv` | namespace→package/assembly |
| Sequence diagrams | `OUTPUTS\SEQUENCE_DIAGRAMS\*.mmd` | 4 source-grounded Mermaid diagrams |
| Recipes | `OUTPUTS\CONSTRUCTION_RECIPES\CR-01..CR-10` | 10 status-labelled guides |
| Reference implementations | `OUTPUTS\REFERENCE_IMPLEMENTATIONS\validation_project_fixtures\` | compiling fixtures, executed |
| Samples/tests | `OUTPUTS\SAMPLES_AND_TESTS_DEEP_REVIEW\` | catalogue + contract map |
| Live experiments | `OUTPUTS\LIVE_EDITOR_EXPERIMENTS\` | EXP-01..04, all VERIFIED_BY_TEST, 2 documented blockers |
| Cross-package | `OUTPUTS\CROSS_PACKAGE_WORKFLOWS\01..05` | 5 subsystem guides |
| Gaps | `OUTPUTS\UNKNOWN_AND_GAPS_REGISTER.csv` | 209 rows with disposition |
| Retrieval | `OUTPUTS\RETRIEVAL_SYSTEM\` | entry point + 237-doc index + 32-question validation |
| Benchmark | `OUTPUTS\AGENT_BENCHMARK\` | 12 tasks, 12/12 passed final iteration |
| Decompilation gate | `OUTPUTS\DECOMPILATION_*.csv/json/md` | 90 rows decided, 0 eligible, 0 performed |
| Rights | `OUTPUTS\LICENSING_AND_PROVENANCE\` | 138-row revalidation + 18-item legal queue |
| Validation | `OUTPUTS\VALIDATION_REPORT.md`, `VALIDATION_RESULTS.json` | QA-01..QA-17 |
| Integrity | `INTEGRITY\SHA256_MANIFEST.csv` | whole tree hashed |

## 7. Entry points

- Human readers: this file, then `RELEASE_NOTES.md`, then `OUTPUTS\VALIDATION_REPORT.md`.
- Coding agents: `OUTPUTS\RETRIEVAL_SYSTEM\AGENT_ENTRY_POINT.md` → `DOCUMENT_INDEX.csv` → routed documents.
- Reproduction: `Unity_6_3_Validation_Project` + `MAINTENANCE_GUIDE.md`.
- Rights questions: `OUTPUTS\LICENSING_AND_PROVENANCE\PUBLICATION_BOUNDARIES.md` before publishing anything.

## 8. Limitations (honest register)

1. Baseline (non-knowledge-assisted) benchmark comparison was not run; the harness is delivered and the
   12/12 knowledge-assisted result is real. Recorded constraint, not a failure.
2. Retrieval recall@5 = 0.9688 (31/32); the one miss (Q27, compile-define diagnosis) is recorded.
   Target 0.85 met without a correction cycle.
3. Live experiments cover 4 workflows; com.unity.ai.assistant live registration and full collab VCS
   workflows are documented blockers (account/services and Plastic SCM server requirements).
4. Zero assemblies were decompiled: the Phase 2B gate found 0 eligible of 90 rows (64 prohibited/restricted,
   25 unresolved, 1 local-analysis-only). Reported, not worked around.
5. Mermaid diagrams verified for basic syntax only; rendering not verified.
6. 18 human-owned legal review items remain OPEN (LRQ-001..LRQ-018). Public redistribution stays gated.
7. Engine-backed dossiers describe boundaries from contracts/metadata; no engine implementation is claimed recovered.

## 9. Definition of done (acceptance gate status)

All acceptance-gate criteria are satisfied or explicitly classified. Full check-by-check evidence is in
`OUTPUTS\VALIDATION_REPORT.md` and `OUTPUTS\VALIDATION_RESULTS.json`. The 18 legal review items and the
documented experiment blockers are the only human-owned/external items; every technical criterion has
machine-verified evidence (hashes, parse checks, live test results, retrieval measurements).

## 10. Rights and publication

This deliverable is complete as a **local, controlled knowledge system**. Public redistribution of package
source-derived material remains gated by the open human legal review. See
`OUTPUTS\LICENSING_AND_PROVENANCE\PUBLICATION_BOUNDARIES.md`. Notion receives only permitted content
(original explanations, metadata, links, summaries).
