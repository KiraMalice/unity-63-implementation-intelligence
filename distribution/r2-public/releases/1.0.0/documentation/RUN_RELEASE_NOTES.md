# Release Notes — Unity 6.3 Final Implementation Intelligence

Run: `final-impl-intel-20261222-034528` · Release date: 2026-12-22 · Classification: LOCAL / CONTROLLED

## What this release is

The finished implementation-intelligence system for the accepted Unity 6.3 corpus: 93 package IDs across
138 scope records, analysed from source and binaries, verified live on Editor 6000.3.28f1 (rev 8f082d2fe476)
with Unity CLI 1.3.0 + Pipeline 1.2.0, packaged for human reading and coding-agent retrieval.

## Exact output contents

Everything lives in `Unity_6_3_Final_Implementation_Intelligence\`:

- `FINAL_MASTER_REFERENCE.md` — canonical entry point, task-to-document router, acceptance-gate status.
- `RELEASE_NOTES.md` — this file. `MAINTENANCE_GUIDE.md` — how to update for a new Editor/package version.
- `OUTPUTS\` — all machine-readable deliverables: applicability CSVs, implementation index, 138 dossiers,
  evidence ledger (828 rows), workflow catalogue (828 rows), extension-point catalogue (828 rows),
  lifecycle/ownership map, architecture graphs, assembly/type map, 4 sequence diagrams, 10 construction
  recipes, reference-implementation fixtures, samples/tests deep review, live experiment records (EXP-01..04),
  5 cross-package workflow guides, gaps register (209 rows), retrieval system (entry point, 237-doc index,
  32-question validation), agent benchmark (12 tasks), decompilation gate records, licensing/provenance
  (138-row revalidation, 18-item legal queue, publication boundaries), validation report/results.
- `INTEGRITY\SHA256_MANIFEST.csv` — hash of every file in the run tree.
- `INPUTS_AND_HASHES.csv` — hash lock on every baseline input; re-verified unchanged at release (QA-16).
- `CHECKPOINTS\` — resumable phase checkpoints (phase 0 through phase 13).
- `LOGS\` — phase run logs.
- Phase scripts `phase*.py` / `phase0_preflight.ps1` — reproducible generation code.

## Target compatibility

- Produced and verified against: Unity Editor 6000.3.28f1 (rev 8f082d2fe476), Unity CLI 1.3.0,
  com.unity.pipeline 1.2.0, com.unity.test-framework 1.6.0, Windows.
- Corpus versions are exact matches from the accepted baseline (PackageCache + built-in packages of the
  Universal 3D project). Version strings in every index row are the verified ones; live experiments list the
  versions actually exercised in `EXPERIMENT_RECORDS.json`.
- The knowledge system is version-scoped: do not apply its API claims to other Unity versions without
  re-running the maintenance procedure in `MAINTENANCE_GUIDE.md`.

## Validation status at release

- QA-01..QA-17: all PASSED (coverage, dossiers, evidence labels, parse checks, graph reconciliation,
  recipe/test status truthfulness, experiment version recording, benchmark artifacts, retrieval
  reconciliation, baseline immutability, output hashing). Details: `OUTPUTS\VALIDATION_REPORT.md`.
- Retrieval: 32-question validation set, recall@5 = 0.9688 (target 0.85 met; one recorded miss, Q27).
- Benchmark: 12/12 tasks passed on the final fixture iteration; baseline comparison not run (recorded constraint).
- Live tests: 4 experiment records, all VERIFIED_BY_TEST; 2 documented blockers (ai.assistant services,
  collab Plastic SCM server).
- Baseline immutability: original archive and accepted baseline outputs unchanged (re-hashed at release).

## Limitations

See `FINAL_MASTER_REFERENCE.md` section 8. Headlines: no decompilation performed (0 of 90 assemblies eligible at the
Phase 2B permission gate — reported, not worked around); engine-backed dossiers are boundary dossiers, not
recovered engine source (UnityCsReference reference-only constraint honoured); 125 scopes are at
`pending_manual` deepening status with contract-level dossiers; benchmark baseline arm not run.

## Legal publication boundaries

**This release is complete as a local, controlled knowledge system. Public redistribution remains gated.**

- 43 scope records Restricted (metadata-and-link-only publication permitted), 93 Unclear (hold for anything
  beyond metadata), 2 Attribution required (include-with-notices after human confirmation).
- 18 human-owned legal review items OPEN (LRQ-001..LRQ-018), owned by human legal. They do not block
  technical use; they block publication of affected materials.
- Publishable anywhere: original explanations, safe metadata, permitted links, non-infringing summaries.
  Everything else is HOLD_FOR_HUMAN_REVIEW.
- Full policy: `OUTPUTS\LICENSING_AND_PROVENANCE\PUBLICATION_BOUNDARIES.md`.

## Known defects and honest gaps

- Q27 retrieval miss (compile-define diagnosis query) — recorded in `RETRIEVAL_VALIDATION.json`.
- One observed editor-internal fault: ArgumentOutOfRangeException in UnityEditor.Search indexation at
  startup on 6000.3.28f1 (EXP-02); unrelated to corpus packages, recorded as an editor observation.
- Mermaid diagrams: basic syntax verified, rendering not verified.
- Full defect disposition: `OUTPUTS\UNKNOWN_AND_GAPS_REGISTER.csv`.
