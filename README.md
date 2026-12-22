# Unity 6.3 Implementation Intelligence — Distribution Infrastructure

Versioned, remotely accessible distribution infrastructure for the Unity 6.3
Implementation Intelligence corpus (Unity Editor 6000.3.28f1, 138 package scope
records / 93 package IDs).

- Canonical knowledgebase: Notion (this repository does not replace it).
- Canonical local tree: the source project on the originating machine.
- This repository: manifests, retrieval tools, bundle scripts, release records,
  and onboarding for a receiving computer.
- Cloudflare R2: large technical datasets in versioned release paths.
  - unity-63-ii-private — controlled material (private by default)
  - unity-63-ii-public — material explicitly cleared for unrestricted distribution

## v1.1.0 - individual public evidence access (2026-12-22)

Every evidence file of the controlled-datasets archive is published as an
individually accessible, unauthenticated HTTPS object in the public R2 bucket
unity-63-ii-public (1,065 evidence files, 92 package catalogues):

- LLM entry point: https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.1.0/LLM_ENTRY_POINT.md
- Master catalogue: https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.1.0/catalog/master-index.json
- Release manifest (all objects + SHA-256): https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.1.0/manifest.json
- Bulk download: python tools/download_bundle.py --manifest <manifest URL> --dest evidence

Individual files need no credentials - a plain HTTP GET retrieves any object.

## Start here

1. Read docs/START_HERE.md (human) or docs/PORTABLE_HANDOFF.md (LLM agent).
2. Run scripts/setup.ps1 (Windows) or scripts/setup.sh (macOS/Linux) to fetch
   and verify the evidence bundle.
3. Search evidence with: python tools/search_evidence.py --root <evidence-dir> --query "..."

## Rights

Most corpus material is derived from Unity package sources under restrictive
licences and remains gated by an open human legal review. Only metadata,
original explanations, permitted links and non-infringing summaries are
distribution-cleared. See docs/RIGHTS_AND_PROVENANCE.md before publishing or
redistributing anything.

## Repository layout

    docs/       onboarding, architecture, catalog, rights, release history
    manifest/   bundle-manifest.json, latest.json, SHA256SUMS
    tools/      download_bundle.py, verify_bundle.py, search_evidence.py
    scripts/    setup, publish, remote verification, manifest generation
    config/     storage.example.json (no secrets)
    releases/   release notes
