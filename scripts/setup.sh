#!/usr/bin/env bash
# Validate the checked-in GitHub knowledge base. No external bundle download is needed.
set -euo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PY="$(command -v python3 || command -v python || true)"
if [ -z "$PY" ]; then echo "Python 3.8+ not found." >&2; exit 1; fi
"$PY" "$REPO/tools/verify_knowledgebase.py"
echo "Knowledge base ready at $REPO/knowledgebase"
echo "Search: $PY tools/search_knowledgebase.py --query <terms>"
