#!/usr/bin/env python3
"""Verify the checked-in Unity 6.3 knowledge base against its Git blob manifest.

No network, Cloudflare, storage credentials, or third-party packages are used.
The manifest records Git blob object IDs and byte sizes.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MANIFEST = REPO_ROOT / "knowledgebase" / "releases" / "1.1.0" / "manifest.json"


def git_blob_id(data: bytes) -> str:
    header = b"blob " + str(len(data)).encode("ascii") + b"\0"
    return hashlib.sha1(header + data).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--root", type=Path, default=REPO_ROOT,
                        help="Repository root against which manifest paths are resolved")
    parser.add_argument("--limit", type=int, default=0,
                        help="Verify only the first N entries (diagnostic use)")
    args = parser.parse_args()

    manifest_path = args.manifest.expanduser().resolve()
    root = args.root.expanduser().resolve()
    if not manifest_path.is_file():
        print("Manifest not found: " + str(manifest_path), file=sys.stderr)
        return 2

    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print("Could not read manifest: " + str(exc), file=sys.stderr)
        return 2

    entries = manifest.get("files")
    if not isinstance(entries, list):
        print("Manifest has no files array.", file=sys.stderr)
        return 2
    if args.limit > 0:
        entries = entries[:args.limit]

    valid = missing = size_bad = object_bad = unreadable = 0
    failures = []
    for record in entries:
        rel = record.get("path")
        expected_size = record.get("size_bytes")
        expected_blob = record.get("git_blob_sha1")
        if not rel or expected_size is None or not expected_blob:
            unreadable += 1
            failures.append((str(rel), "manifest record missing path, size_bytes, or git_blob_sha1"))
            continue

        path = (root / rel).resolve()
        try:
            path.relative_to(root)
        except ValueError:
            unreadable += 1
            failures.append((rel, "path escapes repository root"))
            continue

        if not path.is_file():
            missing += 1
            failures.append((rel, "missing"))
            continue
        try:
            data = path.read_bytes()
        except OSError as exc:
            unreadable += 1
            failures.append((rel, "read error: " + str(exc)))
            continue

        if len(data) != int(expected_size):
            size_bad += 1
            failures.append((rel, "size mismatch: actual " + str(len(data)) +
                             ", expected " + str(expected_size)))
            continue

        actual_blob = git_blob_id(data)
        if actual_blob != expected_blob:
            object_bad += 1
            failures.append((rel, "Git blob mismatch: actual " + actual_blob +
                             ", expected " + str(expected_blob)))
            continue
        valid += 1

    print("Knowledge base: " + str(manifest.get("project", "Unity 6.3 Implementation Intelligence")))
    print("Release: " + str(manifest.get("version", "unknown")))
    print("Unity: " + str(manifest.get("target_unity_version", "unknown")))
    print("Checked: " + str(len(entries)))
    print("Valid: " + str(valid) + " | Missing: " + str(missing) +
          " | Size mismatch: " + str(size_bad) +
          " | Git object mismatch: " + str(object_bad) +
          " | Unreadable/invalid records: " + str(unreadable))

    for rel, error in failures[:50]:
        print("FAIL " + rel + " — " + error)
    if len(failures) > 50:
        print("... " + str(len(failures) - 50) + " additional failures not displayed")

    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
