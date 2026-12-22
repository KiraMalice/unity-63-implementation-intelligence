# Unity 6.3 Implementation Intelligence

LLM-oriented evidence corpus for **Unity Editor 6000.3.28f1**.

**Current release: 1.1.0 · 2026-12-22 · 1,065 evidence files · 92 package catalogues · 55,157,642 upstream bytes.**

## Start here

LLM agents: read [AGENTS.md](AGENTS.md), [llms.txt](llms.txt), the [v1.1.0 entry point](01_R2_PUBLIC/releases/1.1.0/LLM_ENTRY_POINT.md), the [LLM usage guide](docs/LLM_USAGE.md), and the [retrieval system guide](01_R2_PUBLIC/releases/1.1.0/evidence/final_run/OUTPUTS/RETRIEVAL_SYSTEM/AGENT_ENTRY_POINT.md).

Humans: start with [docs/START_HERE.md](docs/START_HERE.md).

## Direct knowledge-base access

| Resource | Purpose |
|---|---|
| [Package index](01_R2_PUBLIC/releases/1.1.0/catalog/packages/index.json) | Route a package ID to its catalogue |
| [Master index](01_R2_PUBLIC/releases/1.1.0/catalog/master-index.json) | Full evidence inventory |
| [Evidence types](01_R2_PUBLIC/releases/1.1.0/catalog/evidence-types.json) | Interpret evidence categories |
| [Release manifest](01_R2_PUBLIC/releases/1.1.0/manifest.json) | File URLs, hashes, provenance, and rights metadata |
| [Package dossiers](01_R2_PUBLIC/releases/1.1.0/evidence/final_run/OUTPUTS/DOSSIERS/) | Package-level analysis |
| [API partitions](01_R2_PUBLIC/releases/1.1.0/evidence/baseline/API_INDEX/) | Exact API records by package and assembly |
| [Construction recipes](01_R2_PUBLIC/releases/1.1.0/evidence/final_run/OUTPUTS/CONSTRUCTION_RECIPES/) | Implementation procedures |
| [Cross-package workflows](01_R2_PUBLIC/releases/1.1.0/evidence/final_run/OUTPUTS/CROSS_PACKAGE_WORKFLOWS/) | Multi-package workflows |
| [Unknowns and gaps](01_R2_PUBLIC/releases/1.1.0/evidence/final_run/OUTPUTS/UNKNOWN_AND_GAPS_REGISTER.csv) | Known evidence gaps |

## LLM retrieval pattern

Do not load the whole corpus into context. Use: **package index → one package catalogue → targeted evidence files → provenance/rights check → answer**. Read the underlying evidence, not just an index row. Keep Unity version, evidence labels, rights metadata, and file paths attached to claims.

## Access

- The GitHub repository is **private**. A connected LLM identity must have repository access. A URL alone does not grant access.
- The checked-in evidence mirror is already under 01_R2_PUBLIC/releases/1.1.0/; local agents do not need a separate bulk download to read it.
- The public Cloudflare R2 endpoint remains an alternative for unauthenticated HTTP reads. It is rate-limited; see the release entry point.

## Local commands

    python tools/search_knowledgebase.py --query "input system rebinding"
    python tools/search_knowledgebase.py --query "InputAction ReadValue" --include-api

For an exact SHA-256-verified download from R2:

    python tools/download_bundle.py --manifest https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.1.0/manifest.json --dest evidence
    python tools/verify_bundle.py --manifest https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.1.0/manifest.json --dest evidence

The checked-in GitHub mirror has path aliases and byte-size differences from the R2 manifest. It is a reading mirror, not a verified byte-identical archival copy. See [docs/LLM_USAGE.md](docs/LLM_USAGE.md).

## Scope and limits

- Target: **Unity 6000.3.28f1**. Do not silently mix evidence from other versions.
- API metadata is not complete package or engine source.
- The verbatim Unity package-source archive (~3.95 GiB), working projects, source-discovery working tree, and Assembly Intelligence binaries are not included.
- Public availability is not a licence grant. Preserve per-record rights labels; read [docs/RIGHTS_AND_PROVENANCE.md](docs/RIGHTS_AND_PROVENANCE.md).

## Repository map

| Path | Contents |
|---|---|
| AGENTS.md, llms.txt | Agent instructions and compact navigation |
| 01_R2_PUBLIC/ | Versioned GitHub mirror of R2 releases and evidence |
| docs/ | Onboarding, retrieval, architecture, inventory, rights |
| manifest/ | Legacy v1.0 metadata and current release pointer |
| tools/ | Local search, download, verification |
| scripts/ | Setup, publishing, remote verification |

Release directories are immutable. The current pointer is [manifest/latest.json](manifest/latest.json).