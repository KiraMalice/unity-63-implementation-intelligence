#!/usr/bin/env bash
# Setup for a receiving computer (macOS/Linux).
# Downloads and verifies the current evidence bundle using Python standard-library tools.
set -euo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEST="${1:-$REPO/evidence}"
MANIFEST="${2:-https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.1.0/manifest.json}"

PY="$(command -v python3 || command -v python || true)"
if [ -z "$PY" ]; then echo "Python 3 not found. Install Python 3.8+ and retry." >&2; exit 1; fi

"$PY" "$REPO/tools/download_bundle.py" --manifest "$MANIFEST" --dest "$DEST"
"$PY" "$REPO/tools/verify_bundle.py" --manifest "$MANIFEST" --dest "$DEST"

echo "Bundle ready at $DEST"
echo "Search it with: $PY $REPO/tools/search_knowledgebase.py --root $DEST/releases/1.1.0 --query <terms>"