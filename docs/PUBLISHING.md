# Publishing a future release (without modifying previous releases)

Every release lives under its own immutable prefix `releases/<version>/` in the
public bucket `unity-63-ii-public`. Publishing a new version never touches older
prefixes.

## Pipeline (the one used for v1.1.0)

1. Stage the evidence. Extract or collect the files under a staging directory,
   preserving relative paths. Record an inventory (path, size, SHA-256, category,
   package, provenance, rights). `scripts/build_release_manifest.py` consumes the
   inventory plus the upload log and generates `manifest.json`,
   `catalog/master-index.json`, `catalog/packages/index.json`,
   `catalog/evidence-types.json`, per-package catalogues, `LLM_ENTRY_POINT.md`
   and `SHA256SUMS`.
2. Upload every evidence file individually:
   `scripts/publish_individual_files.ps1 -EvidenceDir <dir> -Prefix releases/<version>/evidence`
   (one R2 object per file; Content-Type per extension; immutable cache headers)
3. Upload the generated metadata objects (manifest, catalogues, entry point,
   SHA256SUMS) under `releases/<version>/`.
4. Verify remotely (mandatory):
   `python scripts/verify_remote_objects.py --manifest <local manifest.json> --out report.json --metadata-dir <release dir> --previous-manifest <previous manifest URL>`
   Unauthenticated HEAD+GET for every object, streamed SHA-256, retries on
   429/5xx. Exit code 0 only when everything passes.
5. Small-class validation:
   `python scripts/five_clients_test.py --manifest <manifest.json> --out five_clients_report.json`
   `python scripts/discovery_test.py --manifest <manifest.json>`
6. Only after full verification, repoint the mutable channel pointer:
   `wrangler r2 object put unity-63-ii-public/channels/stable.json --remote --file <new stable.json> --content-type application/json --cache-control no-cache`
7. Update `docs/RELEASE_HISTORY.md` and the Notion Final Release page.

## Rules

- Never overwrite or delete objects under an older `releases/<version>/` prefix.
- Never run destructive mirroring (rclone sync/purge) against these buckets.
- Keep the private bucket non-public; publish copies only.
- URL-unsafe characters in keys (notably `#`) must be normalized before upload
  and the original path preserved in the manifest `source_path` field.
- Every URL written into Notion or documentation must be tested before publication.
