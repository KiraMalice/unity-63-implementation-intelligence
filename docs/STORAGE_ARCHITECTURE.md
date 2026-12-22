# STORAGE_ARCHITECTURE

    Notion (canonical documentation, navigation, procedures)
      |
    GitHub: KiraMalice/unity-63-implementation-intelligence (private)
      versioned infrastructure: docs, manifests, tools, scripts, release records
      |
    Cloudflare R2
      |-- unity-63-ii-private  controlled datasets (private bucket, authenticated)
      |-- unity-63-ii-public   cleared material only (see RIGHTS_AND_PROVENANCE.md)
      |
    Receiving computer
      bundle bootstrapper -> integrity verification -> local retrieval -> LLM

## Versioning rules

- Immutable release paths: releases/<version>/manifest.json,
  releases/<version>/SHA256SUMS, and category subdirectories.
- A published version is never overwritten; new content gets a new version.
- channels/stable.json points at the latest stable release only.

## Location and access

- Bucket placement: Automatic Routing (Cloudflare's recommended default; the
  apac location hint is available if data-locality constraints ever require it).
- Public access: the public bucket stays private-by-default. Enabling any public
  endpoint (r2.dev or a custom domain) requires explicit operator approval and a
  reviewed public-object inventory.
- Private access: R2 API tokens with per-bucket object permissions, configured
  in rclone on each machine that needs them.
