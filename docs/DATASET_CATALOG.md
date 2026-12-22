# DATASET CATALOG

Inventory snapshot: **2026-12-22**, GitHub release **1.1.0**.

## Corpus identity

- Target Editor: Unity 6000.3.28f1.
- Wider analysis inventory: 93 package IDs / 138 scope records.
- Published package catalogues: 92.
- Published evidence files: 1,065.
- Total bytes represented by the current GitHub evidence tree: 55,085,547.
- Evidence categories: 16.

The 93-package / 138-scope analysis inventory and the 92 published package catalogues are different counts. Not every wider analysis scope necessarily has a published package catalogue.

## v1.1.0 evidence categories

The authoritative counts and file paths are in `knowledgebase/releases/1.1.0/catalog/master-index.json`. Category inventory:

| Category | Files | Bytes |
|---|---:|---:|
| API metadata | 773 | 43,714,145 |
| Type index | 1 | 6,918,502 |
| Baseline documentation | 2 | 62,874 |
| Implementation reference | 22 | 74,817 |
| Licensing | 7 | 146,855 |
| Provenance | 6 | 376,028 |
| Samples and tests | 8 | 797,890 |
| Run documentation | 7 | 32,839 |
| Experimental evidence | 4 | 29,011 |
| Architecture map | 7 | 280,678 |
| Analysis ledger | 14 | 1,608,993 |
| Construction recipe | 10 | 12,303 |
| Cross-package reference | 5 | 9,618 |
| Package dossier | 194 | 1,026,956 |
| Retrieval index | 3 | 59,544 |
| Validation | 2 | 6,589 |

The numbers above retain the original release category accounting. The GitHub-native manifest records exact checked-in byte sizes per file; use that manifest for file-by-file size verification.

## Main paths below `knowledgebase/releases/1.1.0/`

| Path | Content |
|---|---|
| `catalog/packages/index.json` | Maps package IDs to package catalogues |
| `catalog/packages/<package-id>.json` | File list, versions, categories, Git blob IDs, rights, provenance |
| `catalog/master-index.json` | Full evidence inventory grouped by category |
| `catalog/evidence-types.json` | Evidence-type descriptions and mapped repository paths |
| `evidence/final_run/OUTPUTS/DOSSIERS/` | Package analysis, deepening notes, source-scan evidence |
| `evidence/baseline/API_INDEX/PACKAGE_PARTITIONS/` | API records by package |
| `evidence/baseline/API_INDEX/ASSEMBLY_PARTITIONS/` | API records by assembly |
| `evidence/final_run/OUTPUTS/CONSTRUCTION_RECIPES/` | Implementation procedures |
| `evidence/final_run/OUTPUTS/CROSS_PACKAGE_WORKFLOWS/` | Cross-package workflows |
| `evidence/final_run/OUTPUTS/LIVE_EDITOR_EXPERIMENTS/` | Recorded editor experiments |
| `evidence/final_run/OUTPUTS/BEHAVIOUR_EVIDENCE_INDEX.jsonl` | Claim-to-evidence ledger |
| `evidence/final_run/OUTPUTS/UNKNOWN_AND_GAPS_REGISTER.csv` | Explicit evidence gaps |
| `evidence/baseline/LICENSING_AND_PUBLICATION/` | Rights and publication records |
| `manifest.json` | GitHub-native release manifest with Git object IDs |

## Not included

The originating environment also contains a verbatim Unity package-source archive (~3.95 GiB), working Unity projects, a source-discovery working tree, upstream reconciliation records, and Assembly Intelligence binaries (~140 MiB). These are not included in the current GitHub knowledge base. Their absence here does not imply the corresponding source does not exist.

## Historical release

v1.0.0 is retained for historical context. Use v1.1.0 for current retrieval.