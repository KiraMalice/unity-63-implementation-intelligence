# Unity 6.3 Implementation Intelligence — GitHub Knowledge Base

Release **1.1.0** · Unity Editor **6000.3.28f1** · 1,065 evidence files · 92 package catalogues.

## Canonical location

This GitHub repository is the canonical machine-readable knowledge base. The release evidence, catalogues, and manifests are checked in under `knowledgebase/releases/1.1.0/`. **No R2 account, URL, token, downloader, or remote storage service is required to retrieve the knowledge base.** A GitHub-connected LLM must have access to this private repository; local coding agents can clone it.

## LLM retrieval protocol

1. Read the repository instructions: `AGENTS.md`, `llms.txt`, and `docs/LLM_USAGE.md`.
2. Open `knowledgebase/releases/1.1.0/catalog/packages/index.json` and identify the package ID or IDs relevant to the task.
3. Open only the required package catalogue at `knowledgebase/releases/1.1.0/catalog/packages/<package-id>.json`.
4. Retrieve the smallest relevant evidence files. Use the dossier for package behaviour, API partitions for exact signatures, construction recipes for implementation steps, cross-package workflows for integration, experiments/tests for recorded behaviour, and rights/provenance files for publication status.
5. Read the underlying evidence file before relying on it. An index row is a locator, not proof.
6. Preserve Unity version, evidence label, provenance, rights classification, and repository path in the answer.

## Navigation resources

- Package index: `knowledgebase/releases/1.1.0/catalog/packages/index.json`
- Master index: `knowledgebase/releases/1.1.0/catalog/master-index.json`
- Evidence-type index: `knowledgebase/releases/1.1.0/catalog/evidence-types.json`
- GitHub-native release manifest: `knowledgebase/releases/1.1.0/manifest.json`
- Retrieval system guide: `knowledgebase/releases/1.1.0/evidence/final_run/OUTPUTS/RETRIEVAL_SYSTEM/AGENT_ENTRY_POINT.md`
- Package dossiers: `knowledgebase/releases/1.1.0/evidence/final_run/OUTPUTS/DOSSIERS/`
- API indexes: `knowledgebase/releases/1.1.0/evidence/baseline/API_INDEX/`
- Construction recipes: `knowledgebase/releases/1.1.0/evidence/final_run/OUTPUTS/CONSTRUCTION_RECIPES/`
- Cross-package workflows: `knowledgebase/releases/1.1.0/evidence/final_run/OUTPUTS/CROSS_PACKAGE_WORKFLOWS/`
- Unknowns and gaps: `knowledgebase/releases/1.1.0/evidence/final_run/OUTPUTS/UNKNOWN_AND_GAPS_REGISTER.csv`

## Evidence routing

| Question | Preferred evidence |
|---|---|
| Package behaviour | `DOSSIERS/<scope>/ANALYSIS.md`; `DEEPENING.md` when present |
| Exact API and signatures | `baseline/API_INDEX/PACKAGE_PARTITIONS/` or `ASSEMBLY_PARTITIONS/` |
| Editor implementation | `OUTPUTS/CONSTRUCTION_RECIPES/` |
| Integration across packages | `OUTPUTS/CROSS_PACKAGE_WORKFLOWS/` |
| Observed editor/runtime behaviour | `OUTPUTS/LIVE_EDITOR_EXPERIMENTS/` and test evidence |
| Claim traceability | `OUTPUTS/BEHAVIOUR_EVIDENCE_INDEX.jsonl` and source-scan records |
| Known limitations | `OUTPUTS/UNKNOWN_AND_GAPS_REGISTER.csv` |
| Publication rights | `baseline/LICENSING_AND_PUBLICATION/` and `OUTPUTS/LICENSING_AND_PROVENANCE/` |

## Local use

Clone this repository, then search the checked-in corpus:

```bash
python tools/search_knowledgebase.py --query "input system rebinding"
python tools/search_knowledgebase.py --query "InputAction ReadValue" --include-api
python tools/verify_knowledgebase.py
```

The verifier checks every indexed file against its Git blob object ID and byte size. It does not use SHA-256 values from a previous storage provider.

## Scope and limitations

- Target Unity Editor: **6000.3.28f1**. Do not silently mix evidence from other versions.
- API metadata is not a substitute for complete package or engine source.
- The verbatim Unity package-source archive (~3.95 GiB), Unity working projects, source-discovery working tree, and Assembly Intelligence binaries are not part of this checked-in release.
- Every record's `rights_classification` and `rights_note` must be preserved. Public readability does not grant permission to redistribute restricted material.
- The original archive/source files are not silently reconstructed from indexes or dossiers; state clearly when a requested source artifact is absent.
