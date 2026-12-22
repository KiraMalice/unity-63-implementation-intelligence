# RELEASE NOTES — Unity 6.3 Implementation Intelligence

## v1.1.0 — 2026-12-22 (current GitHub knowledge-base release)

The evidence corpus is now directly stored and indexed in the GitHub repository as the canonical machine-readable knowledge base.

- 1,065 evidence files across 16 categories.
- 92 package catalogues with exact GitHub repository paths.
- Package dossiers, per-package and per-assembly API metadata, provenance, implementation references, construction recipes, cross-package workflows, experiments, sample/test evidence, validation, rights, and retrieval records.
- GitHub-native manifest records every file's path, byte size, and Git blob object ID.
- Root agent instructions, `llms.txt`, LLM entry point, local search, and integrity verification are included.
- No external object-storage endpoint or credential is required to retrieve the checked-in corpus.

## v1.0.0 — 2026-12-22 (historical)

Initial 36-file evidence bundle (~2.1 MiB) containing original documentation, rights and applicability datasets, workflow and extension-point catalogues, evidence ledgers, architecture maps, sequence diagrams, and a lexical retrieval index.

## Target and limitations

Target Unity Editor: 6000.3.28f1. The verbatim Unity package-source archive, working Unity projects, source-discovery tree, and Assembly Intelligence binaries are not included. API metadata is not complete implementation source. Preserve per-file rights and provenance metadata.