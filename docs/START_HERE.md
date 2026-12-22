# START_HERE

This repository bootstraps a receiving computer for the Unity 6.3 Implementation
Intelligence evidence system. The knowledgebase itself lives in Notion; this
repository and the Cloudflare R2 buckets carry the versioned, verifiable data.

## What you get

| Component | Where | Notes |
|---|---|---|
| Evidence bundle (metadata + original docs) | R2 public bucket, versioned paths | download via tools/download_bundle.py |
| Controlled datasets (analysis, dossiers, API index) | R2 private bucket | requires authenticated retrieval |
| Retrieval tools | tools/ in this repo | Python 3.8+, standard library only |
| Canonical documentation | Notion | linked from docs/PORTABLE_HANDOFF.md |

## Receiving workflow

1. Clone this repository.
2. Read docs/PORTABLE_HANDOFF.md.
3. Run scripts/setup.ps1 or scripts/setup.sh.
4. Verify: python tools/verify_bundle.py --manifest manifest/bundle-manifest.json --dest <dir>
5. Search: python tools/search_evidence.py --root <dir> --query "<terms>"

## Honest limits

- Public bundle contains metadata and original summaries only. Package source
  is not redistributable while the legal review queue is open.
- API metadata is not implementation source. Dossiers describe boundaries for
  engine-backed packages; none claims recovered engine source.
- See docs/RIGHTS_AND_PROVENANCE.md and the release notes for current status.
