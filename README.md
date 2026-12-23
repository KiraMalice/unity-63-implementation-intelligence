# Unity 6.3 Implementation Intelligence

The **GitHub repository is now the canonical machine-readable knowledge base** for Unity Editor **6000.3.28f1**. The corpus is checked in under `knowledgebase/`; no external object-storage endpoint is needed to read it.

**Release 1.1.0 is current: 1,065 evidence files · 92 package catalogues · 55,085,547 bytes.**

## Start here

LLM agents should read these in order:

1. [AGENTS.md](AGENTS.md) — operating instructions and evidence rules.
2. [llms.txt](llms.txt) — compact navigation.
3. [LLM entry point](knowledgebase/releases/1.1.0/LLM_ENTRY_POINT.md) — current release retrieval protocol.
4. [LLM usage guide](docs/LLM_USAGE.md) — exact routing and retrieval workflow.
5. [Retrieval system guide](knowledgebase/releases/1.1.0/evidence/final_run/OUTPUTS/RETRIEVAL_SYSTEM/AGENT_ENTRY_POINT.md) — evidence preferences and limitations.

Humans can start at [docs/START_HERE.md](docs/START_HERE.md).

## Direct knowledge-base access

| Resource | Purpose |
|---|---|
| [Package index](knowledgebase/releases/1.1.0/catalog/packages/index.json) | Route a package ID to its dedicated catalogue |
| [Master index](knowledgebase/releases/1.1.0/catalog/master-index.json) | Browse the full evidence inventory by category |
| [Evidence-type index](knowledgebase/releases/1.1.0/catalog/evidence-types.json) | Understand the evidence categories |
| [GitHub-native manifest](knowledgebase/releases/1.1.0/manifest.json) | Exact GitHub paths, Git blob IDs, sizes, provenance, and rights |
| [Package dossiers](knowledgebase/releases/1.1.0/evidence/final_run/OUTPUTS/DOSSIERS/) | Package-level analysis |
| [API partitions](knowledgebase/releases/1.1.0/evidence/baseline/API_INDEX/) | Exact API records by package and assembly |
| [Construction recipes](knowledgebase/releases/1.1.0/evidence/final_run/OUTPUTS/CONSTRUCTION_RECIPES/) | Implementation procedures |
| [Cross-package workflows](knowledgebase/releases/1.1.0/evidence/final_run/OUTPUTS/CROSS_PACKAGE_WORKFLOWS/) | Multi-package workflows |
| [Unknowns and gaps](knowledgebase/releases/1.1.0/evidence/final_run/OUTPUTS/UNKNOWN_AND_GAPS_REGISTER.csv) | Explicit evidence gaps |

## LLM retrieval pattern

Do not load the whole corpus into context. Use:

**Package index → one package catalogue → targeted evidence files → provenance/rights check → answer.**

Read the underlying evidence rather than relying on an index row. Keep Unity version, evidence labels, provenance, rights metadata, and repository paths attached to claims.

## Access and local use

The repository is private. A connected GitHub LLM identity must have repository access. Local coding agents can clone the repository:

```bash
git clone https://github.com/KiraMalice/unity-63-implementation-intelligence.git
cd unity-63-implementation-intelligence
python tools/search_knowledgebase.py --query "input system rebinding"
python tools/search_knowledgebase.py --query "InputAction ReadValue" --include-api
python tools/verify_knowledgebase.py
```

There is no separate bundle download or storage credential step. The repository clone is the knowledge base.

## Scope and limitations

- Target Unity Editor: **6000.3.28f1**. Do not silently mix evidence from other versions.
- API metadata is not a substitute for complete package or engine source.
- The approximately 3.95 GiB verbatim Unity package-source archive, working projects, source-discovery working tree, and Assembly Intelligence binaries are not included in this release.
- The wider 93-package / 138-scope analysis inventory is not identical to the 92 published package catalogues.
- Preserve per-record `rights_classification` and `rights_note`. Read [docs/RIGHTS_AND_PROVENANCE.md](docs/RIGHTS_AND_PROVENANCE.md); repository access does not grant permission to redistribute restricted material.

## Repository map

| Path | Contents |
|---|---|
| `knowledgebase/` | Canonical versioned knowledge base, catalogs, evidence, and release pointers |
| `AGENTS.md`, `llms.txt` | Agent instructions and compact navigation |
| `docs/` | Onboarding, retrieval, architecture, inventory, rights, release process |
| `manifest/` | Root-level current release pointer and compatibility pointer |
| `tools/` | Local retrieval and integrity verification |
| `scripts/` | Local setup and validation |

Future releases are immutable. Publish a new `knowledgebase/releases/<version>/` directory and update the stable pointers only after validation.

## Implementation evidence standards

- [API Evidence Card Standard](docs/API_EVIDENCE_CARD_STANDARD.md) — exact symbols, version, source locator, evidence level, negative scope and rights.
- [Implementation Evidence & Verification Protocol](docs/IMPLEMENTATION_EVIDENCE_VERIFICATION_PROTOCOL.md) — requirement traceability, executable fixtures, verification profiles VP-01–VP-08 and standardized run records.

These standards complement the v1.1.0 evidence corpus. Do not treat an index or metadata-only dossier as proof of an exact signature or behavior.
