#!/usr/bin/env python3
"""Generate the bundle manifest and SHA256SUMS from an actual staged directory.

Never invents counts: every record comes from a real file on disk.
Writes:
  <out>/bundle-manifest.json  - machine-readable manifest
  <out>/SHA256SUMS            - "<sha256>  <relative/path>" per file
  <out>/latest.json           - version pointer for channels/stable

Usage:
  python generate_manifest.py --staging <dir> --out <dir> --version 1.0.0 --base-url <r2-prefix> [--bundle NAME]
"""
import argparse
import datetime
import hashlib
import json
import os
import sys

CHUNK = 1024 * 256
CATEGORY_BY_DIR = {
    "core": "core",
    "datasets": "datasets",
    "retrieval": "retrieval",
    "documentation": "documentation",
}


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            b = f.read(CHUNK)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--staging", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--version", required=True)
    ap.add_argument("--base-url", required=True)
    ap.add_argument("--bundle", default="unity-63-ii-evidence-bundle")
    ap.add_argument("--unity-version", default="6000.3.28f1")
    args = ap.parse_args()

    records = []
    for root, dirs, names in os.walk(args.staging):
        dirs.sort()
        for name in sorted(names):
            if name in ("SHA256SUMS", "bundle-manifest.json", "latest.json"):
                continue
            full = os.path.join(root, name)
            rel = os.path.relpath(full, args.staging).replace(os.sep, "/")
            top = rel.split("/", 1)[0]
            records.append({
                "path": rel,
                "name": name,
                "size": os.path.getsize(full),
                "sha256": sha256_of(full),
                "format": os.path.splitext(name)[1].lstrip(".").lower(),
                "category": CATEGORY_BY_DIR.get(top, "core"),
                "rights_classification": "public-cleared (metadata/original content only)",
            })

    records.sort(key=lambda r: r["path"])
    manifest = {
        "bundle": args.bundle,
        "version": args.version,
        "created_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "target_unity_version": args.unity_version,
        "base_url": args.base_url,
        "file_count": len(records),
        "total_size_bytes": sum(r["size"] for r in records),
        "files": records,
        "verification": "python tools/verify_bundle.py --manifest manifest/bundle-manifest.json --dest <dir>",
    }

    os.makedirs(args.out, exist_ok=True)
    with open(os.path.join(args.out, "bundle-manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    with open(os.path.join(args.out, "SHA256SUMS"), "w", encoding="utf-8") as f:
        for r in records:
            f.write(r["sha256"] + "  " + r["path"] + "\n")
    with open(os.path.join(args.out, "latest.json"), "w", encoding="utf-8") as f:
        json.dump({"version": args.version, "manifest": args.base_url + "/" + args.version + "/manifest.json",
                   "released_at": manifest["created_at"]}, f, indent=2)
    print("Wrote manifest for " + str(len(records)) + " files, " + format(manifest["total_size_bytes"]/1048576, ".2f") + " MiB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
