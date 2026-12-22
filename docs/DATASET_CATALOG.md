# DATASET CATALOG

Inventory snapshot: **2026-12-22**.

## Corpus identity

- Target Editor: Unity 6000.3.28f1.
- Wider analysis scope: 93 package IDs / 138 scope records.
- Published v1.1.0 package catalogues: 92.
- Published v1.1.0 evidence files: 1,065.
- Upstream evidence bytes: 55,157,642.

The 93-package/138-scope inventory and 92 published catalogues are different counts; not every scope record necessarily has a v1.1.0 catalogue.

## v1.1.0 evidence categories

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
| **Total** | **1,065** | **55,157,642** |

## Main paths below 01_R2_PUBLIC/releases/1.1.0/

| Path | Content |
|---|---|
| catalog/packages/index.json | Maps package IDs to per-package catalogues |
| catalog/packages/<package-id>.json | File list, versions, categories, checksums for a package |
| catalog/master-index.json | Master evidence inventory |
| evidence/final_run/OUTPUTS/DOSSIERS/ | Package analysis, deepening notes, source-scan evidence |
| evidence/baseline/API_INDEX/PACKAGE_PARTITIONS/ | API records by package |
| evidence/baseline/API_INDEX/ASSEMBLY_PARTITIONS/ | API records by assembly |
| evidence/final_run/OUTPUTS/CONSTRUCTION_RECIPES/ | Implementation procedures |
| evidence/final_run/OUTPUTS/CROSS_PACKAGE_WORKFLOWS/ | Cross-package workflows |
| evidence/final_run/OUTPUTS/LIVE_EDITOR_EXPERIMENTS/ | Recorded editor experiments |
| evidence/final_run/OUTPUTS/BEHAVIOUR_EVIDENCE_INDEX.jsonl | Claim-to-evidence ledger |
| evidence/final_run/OUTPUTS/UNKNOWN_AND_GAPS_REGISTER.csv | Explicit evidence gaps |
| evidence/baseline/LICENSING_AND_PUBLICATION/ | Baseline rights and publication records |
| manifest.json | Upstream release inventory and SHA-256 metadata |

## Not distributed here

The originating environment also contains a verbatim Unity package-source archive (~3.95 GiB), working Unity projects, a source-discovery working tree, upstream reconciliation records, and Assembly Intelligence binaries (~140 MiB). These are not part of the v1.1.0 GitHub/R2 evidence release. Their absence here does not imply that the corresponding source does not exist.

## Historical v1.0.0

v1.0.0 is retained as the earlier 36-file evidence bundle (~2.1 MiB). Use v1.1.0 for current retrieval.