#!/usr/bin/env bash
# Setup for a receiving computer (macOS/Linux).
set -euo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEST="${1:-$REPO/evidence}"
MANIFEST="${2:-$REPO/manifest/bundle-manifest.json}"

PY="$(command -v python3 || command -v python || true)"
if [ -z "$PY" ]; then echo "Python 3 not found. Install Python 3.8+ and retry." >&2; exit 1; fi

"$PY" "$REPO/tools/download_bundle.py" --manifest "$MANIFEST" --dest "$DEST"
"$PY" "$REPO/tools/verify_bundle.py" --manifest "$MANIFEST" --dest "$DEST"

echo "Bundle ready at $DEST"
echo "Search it with: $PY $REPO/tools/search_evidence.py --root $DEST --query <terms>"
