# STORAGE ARCHITECTURE

## Canonical layout

```text
GitHub: KiraMalice/unity-63-implementation-intelligence (private)
  |
  +-- knowledgebase/
  |     +-- channels/stable.json
  |     +-- releases/1.1.0/
  |           +-- manifest.json
  |           +-- catalog/
  |           +-- evidence/
  |
  +-- AGENTS.md, llms.txt, README.md
  +-- docs/, tools/, scripts/
  |
Receiving LLM or local coding agent
  -> package index
  -> package catalogue
  -> targeted evidence file
  -> provenance/rights check
  -> answer
```

## Current release

- Release: 1.1.0
- Target Unity Editor: 6000.3.28f1
- Evidence files: 1,065
- Package catalogues: 92
- File bytes in GitHub tree: 55,085,547
- Canonical repository: `KiraMalice/unity-63-implementation-intelligence`

## Component roles

- **GitHub** is the canonical machine-readable knowledge base and source of truth for repository paths, file contents, and Git object IDs.
- **Notion** may continue to host human-facing project notes and documentation, but it is no longer required to retrieve the versioned evidence corpus.
- **Local clone** provides an offline copy of the same versioned knowledge base and local retrieval tools.

No Cloudflare R2 bucket, endpoint, token, or object downloader is required for normal knowledge-base use.

## Versioning rules

- Never overwrite a published release directory under `knowledgebase/releases/<version>/`.
- Add a new release directory and regenerate its manifest, package catalogues, master index, and entry point.
- Update `knowledgebase/channels/stable.json` and `manifest/latest.json` only after release validation.
- Preserve old releases for reproducibility.
- Use normal Git commits; do not add Git LFS for the current corpus.

## Integrity

The manifest records Git blob object IDs and byte sizes. `tools/verify_knowledgebase.py` checks local files against those records. A Git blob SHA-1 is not a SHA-256 checksum; label it correctly.

## Access

The repository is private. Grant read access to any connected LLM identity or local machine that needs the corpus. Never put credentials in the repository. Rights classifications remain attached to evidence regardless of repository visibility.