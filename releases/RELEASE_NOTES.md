# RELEASE NOTES — Unity 6.3 Implementation Intelligence

## v1.1.0 — 2026-12-22 (current)

Expanded the initial bundle into an individually addressable evidence release.

- 1,065 evidence objects across 16 categories.
- 92 package catalogues, a package index, and a master evidence catalogue.
- Package dossiers, per-package and per-assembly API metadata, provenance, implementation references, construction recipes, cross-package workflows, experiments, sample/test evidence, validation, rights, and retrieval records.
- Per-file upstream size and SHA-256 metadata in the release manifest.
- LLM entry point with retrieval sequence, evidence distinctions, known omissions, and access guidance.

Primary entry point: 01_R2_PUBLIC/releases/1.1.0/LLM_ENTRY_POINT.md.

## v1.0.0 — 2026-12-22 (historical)

Initial 36-file bundle (~2.1 MiB) containing original documentation, rights and applicability datasets, workflow and extension-point catalogues, evidence ledgers, architecture maps, sequence diagrams, and a lexical retrieval index.

## Target and limitations

Target Unity Editor: 6000.3.28f1. The verbatim Unity package-source archive, working Unity projects, source-discovery tree, and Assembly Intelligence binaries are not included. API metadata is not complete implementation source. Preserve per-file rights and provenance metadata.