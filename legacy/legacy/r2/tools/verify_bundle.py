#!/usr/bin/env python3
"""Verify a local evidence bundle against a manifest (size + SHA-256).

Exit code 0 = all files valid, 1 = problems found. Never mutates files.
"""
import argparse
import hashlib
import json
import os
import sys
import urllib.request

CHUNK = 1024 * 256


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            b = f.read(CHUNK)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def load_manifest(m):
    if os.path.isfile(m):
        with open(m, "r", encoding="utf-8") as f:
            return json.load(f)
    with urllib.request.urlopen(m, timeout=60) as r:
        return json.load(r)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--dest", required=True)
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()

    manifest = load_manifest(args.manifest)
    ok = missing = bad = 0
    for rec in manifest.get("files", []):
        p = os.path.join(args.dest, rec["path"].replace("/", os.sep))
        if not os.path.isfile(p):
            missing += 1
            print("MISSING " + rec["path"])
            continue
        if os.path.getsize(p) != rec["size"]:
            bad += 1
            print("BAD-SIZE " + rec["path"] + ": " + str(os.path.getsize(p)) + " != " + str(rec["size"]))
            continue
        if sha256_of(p) != rec["sha256"]:
            bad += 1
            print("BAD-HASH " + rec["path"])
            continue
        ok += 1
        if args.verbose:
            print("OK " + rec["path"])

    print("")
    print("Verified: " + str(manifest.get("bundle")) + " v" + str(manifest.get("version")))
    print("  valid: " + str(ok) + "  missing: " + str(missing) + "  bad: " + str(bad))
    return 0 if (missing == 0 and bad == 0) else 1


if __name__ == "__main__":
    sys.exit(main())
