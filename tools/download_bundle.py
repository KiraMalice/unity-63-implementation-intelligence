#!/usr/bin/env python3
"""Download a Unity 6.3 Implementation Intelligence evidence bundle from Cloudflare R2.

Standard library only. Verifies every file by size and SHA-256, skips files that
are already present and valid, resumes partial downloads, and never silently
accepts a corrupted file.

Usage:
  python download_bundle.py --manifest <url-or-path> --dest <dir> [options]
"""
import argparse
import hashlib
import json
import os
import sys
import urllib.request

CHUNK = 1024 * 256


def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "u63-ii-bundle/1.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp)


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            b = f.read(CHUNK)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def file_valid(path, size, digest):
    if not os.path.isfile(path):
        return False
    if os.path.getsize(path) != size:
        return False
    return sha256_of(path) == digest


def download(url, dest, expected_size):
    tmp = dest + ".part"
    start = os.path.getsize(tmp) if os.path.isfile(tmp) else 0
    headers = {"User-Agent": "u63-ii-bundle/1.0"}
    if start > 0:
        headers["Range"] = "bytes=" + str(start) + "-"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            mode = "ab" if (start > 0 and resp.status == 206) else "wb"
            with open(tmp, mode) as out:
                while True:
                    b = resp.read(CHUNK)
                    if not b:
                        break
                    out.write(b)
    except Exception:
        if start == 0 and os.path.isfile(tmp):
            os.remove(tmp)
        raise
    if expected_size and os.path.getsize(tmp) != expected_size:
        raise IOError("size mismatch after download: got " + str(os.path.getsize(tmp)) + ", expected " + str(expected_size))
    os.replace(tmp, dest)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--manifest", required=True, help="URL or local path to bundle manifest JSON")
    ap.add_argument("--dest", required=True, help="Local directory to populate")
    ap.add_argument("--include", action="append", default=None, help="category filter, repeatable")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--base-url", default=None)
    args = ap.parse_args()

    if os.path.isfile(args.manifest):
        with open(args.manifest, "r", encoding="utf-8") as f:
            manifest = json.load(f)
    else:
        manifest = fetch_json(args.manifest)

    base_url = args.base_url or manifest.get("base_url", "")
    files = manifest.get("files", [])
    includes = set(args.include) if args.include else None

    todo, skipped, failed = [], 0, []
    for rec in files:
        cat = rec.get("category", "core")
        if includes and cat not in includes:
            continue
        dest = os.path.join(args.dest, rec["path"].replace("/", os.sep))
        if not args.force and file_valid(dest, rec["size"], rec["sha256"]):
            skipped += 1
            continue
        todo.append((rec, dest))

    total_bytes = sum(r["size"] for r, _ in todo)
    print("Manifest: " + str(manifest.get("bundle")) + " v" + str(manifest.get("version")) + " (" + str(len(files)) + " files total)")
    print("To download: " + str(len(todo)) + " files (" + format(total_bytes/1048576, ".2f") + " MiB); already valid: " + str(skipped))
    if args.dry_run:
        for rec, dest in todo:
            print("  [dry-run] " + rec["path"] + " (" + str(rec["size"]) + " bytes)")
        return 0

    for i, (rec, dest) in enumerate(todo, 1):
        url = rec.get("url") or (base_url.rstrip("/") + "/" + rec["path"])
        print("[" + str(i) + "/" + str(len(todo)) + "] " + rec["path"], flush=True)
        try:
            os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
            download(url, dest, rec["size"])
            actual = sha256_of(dest)
            if actual != rec["sha256"]:
                os.remove(dest)
                failed.append((rec["path"], "sha256 mismatch: " + actual))
                print("    FAILED sha256 mismatch, file removed")
            else:
                print("    OK (" + str(rec["size"]) + " bytes)")
        except Exception as e:
            failed.append((rec["path"], str(e)))
            print("    FAILED: " + str(e))

    print("")
    print("Done. Downloaded: " + str(len(todo)-len(failed)) + "  Skipped(valid): " + str(skipped) + "  Failed: " + str(len(failed)))
    if failed:
        for p, err in failed:
            print("  FAILED " + p + ": " + err, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
