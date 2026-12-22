# DATASET_CATALOG

Actual inventory of the Unity 6.3 Implementation Intelligence corpus as of 2026-12-22.
All counts below were re-inspected from the real directories, not copied from older reports.

## Corpus identity

- Target: Unity Editor 6000.3.28f1 (rev 8f082d2fe476)
- Scope: 93 package IDs / 138 scope records (63 PackageCache + 75 BuiltInPackages)
- Dossiers: 138 (43 deep scans, 95 contract-level)

## Local dataset directories (originating machine)

Root: C:\Users\Jeanne\Documents\Unity Projects\Package Extraction Project\

| Directory | Files | Size | What it is | Distribution |
|---|---|---|---|---|
| Unity_6_3_Final_Implementation_Intelligence | ~316 | small | canonical final deliverable: dossiers, ledgers, recipes, experiments, retrieval, licensing | private bucket / local |
| Unity_6_3_Implementation_Intelligence | ~864 | ~85 MiB | baseline: API_INDEX (774 files, 48 MiB), provenance, samples, triage | private bucket / local |
| Unity_6_3_Assembly_Intelligence | 164 | ~140 MiB | assembly inventories and analysis | local |
| Unity_6_3_Source_Archive | ~136k | ~3.95 GiB | byte-for-byte copies of in-scope package files + integrity manifests | LOCAL ONLY (restricted) |
| Unity_6_3_Upstream_Source_Reconciliation_v2 | ~3.4k | ~90 MiB | upstream reconciliation records | local |
| Unity_6_3_Validation_Project | ~44k | ~2 GiB | isolated Unity validation project | local |
| UNITY_SOURCE_DISCOVERY_WORKING | ~29k | ~2.4 GiB | source discovery working tree | local |
| Package Extraction Project (Universal 3D) | ~53k | ~2.8 GiB | the Unity project used for extraction | local |
| extraction-tools | 53 | ~70 MiB | deterministic extraction scripts | repo-eligible (scripts) |

## v1.0.0 public evidence bundle (staged, 36 files, ~2 MiB)

- documentation/: original explanations, master reference, publication boundaries, validation report
- datasets/: rights matrices, applicability and implementation indexes, workflow and extension-point
  catalogues, evidence ledgers, namespace map, architecture graphs, sequence diagrams, decompilation-gate records
- retrieval/: search tool, document index, retrieval validation record

Excluded from public distribution (rights-gated, local or private only):

- Unity_6_3_Source_Archive (verbatim package sources)+ßuÁ‚ùÁT Restricted/Unclear; human legal review open
- API_INDEX signature partitions ∫w^~)ﬁt contain derived API records; private-bucket candidates
- dossiers, deepening docs, construction recipes, reference implementations"È›y¯ßy‘ analysis of restricted material
- binary intelligence, decompiled output"È›y¯ßy‘ none exists (0 eligible), records stay local

The authoritative per-file rights state lives in RIGHTS_REVALIDATION_FINAL.csv and
RIGHTS_STATUS_SUMMARY.csv inside the bundle datasets/ folder.
