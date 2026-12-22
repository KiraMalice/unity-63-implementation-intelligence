# START HERE

This repository is the canonical machine-readable Unity 6.3 Implementation Intelligence knowledge base. Current release: **1.1.0**, scoped to Unity Editor **6000.3.28f1**.

## For an LLM

Read:
1. `AGENTS.md`
2. `llms.txt`
3. `knowledgebase/releases/1.1.0/LLM_ENTRY_POINT.md`
4. `docs/LLM_USAGE.md`
5. `knowledgebase/releases/1.1.0/evidence/final_run/OUTPUTS/RETRIEVAL_SYSTEM/AGENT_ENTRY_POINT.md`

Then route through `knowledgebase/releases/1.1.0/catalog/packages/index.json`, open a package catalogue, and retrieve only the relevant evidence files.

## For a local coding agent

```bash
git clone https://github.com/KiraMalice/unity-63-implementation-intelligence.git
cd unity-63-implementation-intelligence
python tools/search_knowledgebase.py --query "your Unity topic"
python tools/verify_knowledgebase.py
```

The repository clone is the knowledge base. There is no separate remote-bundle setup step.

## Included

- 1,065 evidence files across 16 categories.
- 92 package catalogues.
- Package dossiers, API metadata, provenance, implementation references, construction recipes, cross-package workflows, experiments, validation, and rights records.
- A GitHub-native manifest recording each file's exact path, Git blob ID, byte size, provenance, and rights status.

## Not included

The verbatim Unity package-source archive (~3.95 GiB), working Unity projects, source-discovery working tree, and Assembly Intelligence binaries are not part of this release. API metadata and analysis dossiers do not replace the missing original source.

## Important

The repository is private; connected LLMs need permission. Preserve record-level rights metadata. Repository access does not grant permission to redistribute restricted content.