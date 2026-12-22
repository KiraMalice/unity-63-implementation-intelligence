# STORAGE ARCHITECTURE

## Logical layout

    Notion — project-level human knowledge and narrative documentation
      |
    GitHub (private) — LLM navigation, retrieval utilities, release records,
      and the v1.1.0 reading mirror under 01_R2_PUBLIC/
      |
    Cloudflare R2 — immutable public object distribution and upstream
      SHA-256 verification source
      |
    Receiving LLM or local coding agent — route, retrieve, inspect, cite

## Current release

- Version: 1.1.0
- Target Unity Editor: 6000.3.28f1
- Evidence objects: 1,065
- Package catalogues: 92
- Upstream manifest evidence bytes: 55,157,642
- Public R2 endpoint: https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev

## Roles

- GitHub is the LLM-oriented navigation surface and checked-in reading mirror. The repository is private; connected agents need permission.
- Cloudflare R2 holds the immutable public object release and is the source for SHA-256-verified downloads.
- Notion remains the project-level human knowledge/documentation workspace.
- A local clone provides offline access to the GitHub mirror and local search helper.

## Versioning

- Never overwrite a published releases/<version>/ directory.
- Create a new version directory and regenerate manifests, catalogues, checksums, and entry point for future releases.
- Keep manifest/latest.json and 01_R2_PUBLIC/channels/stable.json synchronized.
- Never run destructive mirror or purge commands against either bucket.

## Integrity caveat

The GitHub mirror is convenient for reading but not proven byte-identical to every R2 object. Manifest paths for names containing # may require source_path fallback; file-size differences were also found. Use the manifest-driven downloader and verifier when exact byte integrity matters.

## Credentials

The public R2 endpoint needs no Cloudflare credentials for reads. Never commit tokens or private storage credentials. Do not make the private R2 bucket public as a shortcut.