#!/usr/bin/env python3
"""Build the v1.1.0 release metadata: manifest, catalogues, LLM entry point, SHA256SUMS.

Inputs are the real extraction inventory and the real upload log - nothing invented.
Outputs go under --release-dir (to be uploaded to releases/1.1.0/).
"""
import argparse
import collections
import csv
import datetime
import hashlib
import json
import os
import sys
from urllib.parse import quote

ENDPOINT_DEFAULT = "https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev"
UNITY_VERSION = "6000.3.28f1"

CATEGORY_DESCRIPTIONS = {
    "api-metadata": "Machine-readable API records partitioned by package and assembly (signatures, members, types).",
    "type-index": "Cross-package type lookup index (large single JSONL file).",
    "package-dossier": "Per-package implementation dossiers (analysis of contracts, metadata and source scans).",
    "analysis-ledger": "Workflow catalogues, extension-point catalogues, behavioural evidence ledgers, lifecycle maps.",
    "construction-recipe": "Status-labelled construction recipes CR-01..CR-10.",
    "cross-package-reference": "Cross-package subsystem workflow guides.",
    "experimental-evidence": "Live Editor experiment records and agent benchmark results.",
    "retrieval-index": "Retrieval system document index and validation records.",
    "licensing": "Rights matrices, revalidation records and legal review queue.",
    "provenance": "Upstream source reconciliation and provenance records.",
    "samples-tests": "Sample and test catalogues and contract maps.",
    "implementation-reference": "Implementation reference records and fixtures.",
    "architecture-map": "Dependency graphs, asmdef reference edges, namespace maps, sequence diagrams.",
    "validation": "Validation report and results.",
    "run-documentation": "Release notes, master reference, maintenance guide, environment records.",
    "baseline-documentation": "Baseline index and evidence index documents.",
}


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1024 * 256), b""):
            h.update(b)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--inventory", required=True)
    ap.add_argument("--upload-log", required=True)
    ap.add_argument("--release-dir", required=True)
    ap.add_argument("--endpoint", default=ENDPOINT_DEFAULT)
    ap.add_argument("--version", default="1.1.0")
    ap.add_argument("--prefix", default="releases/" + "1.1.0" + "/evidence")
    ap.add_argument("--source-archive-name", default="controlled-datasets-1.0.0.zip")
    ap.add_argument("--source-archive-sha256", default="1a5b52eeff2984ae33587c6b1d74329e89cfa8b2d2fb4f40685dadc5fd5a12af")
    args = ap.parse_args()

    failed = set()
    if os.path.isfile(args.upload_log):
        with open(args.upload_log, "r", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                if row.get("exit") == "FAILED":
                    failed.add(row["path"])

    inv = []
    with open(args.inventory, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                inv.append(json.loads(line))

    kept = [rec for rec in inv if rec["path"] not in failed]
    sha_counts = collections.Counter(rec["sha256"] for rec in kept)
    records = []
    for rec in kept:
        ev_id = "u63-" + args.version + "-" + rec["sha256"][:12]
        if sha_counts[rec["sha256"]] > 1:
            ev_id += "-" + hashlib.sha256(rec["path"].encode("utf-8")).hexdigest()[:8]
        key_rel = rec.get("key_path") or rec["path"]
        url = args.endpoint.rstrip("/") + "/" + quote(args.prefix + "/" + key_rel, safe="/@-_.~")
        record = {
            "id": ev_id,
            "path": args.prefix + "/" + key_rel,
            "url": url,
            "filename": rec["name"],
            "content_type": rec["content_type"],
            "size_bytes": rec["size"],
            "size": rec["size"],
            "sha256": rec["sha256"],
            "category": rec["category"],
            "package_id": rec["package_id"] or None,
            "package_version": rec["package_version"] or None,
            "unity_version": UNITY_VERSION,
            "provenance": rec["provenance"],
            "rights_classification": rec["rights_classification"],
            "rights_note": rec.get("rights_note", ""),
        }
        if key_rel != rec["path"]:
            record["source_path"] = rec["path"]
        records.append(record)

    cat_counts = {}
    for r in records:
        c = cat_counts.setdefault(r["category"], {"count": 0, "bytes": 0})
        c["count"] += 1
        c["bytes"] += r["size_bytes"]

    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    manifest = {
        "project": "Unity 6.3 Implementation Intelligence - individual public evidence distribution",
        "version": args.version,
        "created_at": now,
        "public_endpoint": args.endpoint,
        "bucket": "unity-63-ii-public",
        "release_prefix": args.prefix + "/",
        "target_unity_version": UNITY_VERSION,
        "total_objects": len(records),
        "total_bytes": sum(r["size_bytes"] for r in records),
        "package_count": len({r["package_id"] for r in records if r["package_id"]}),
        "bundle": "unity-63-implementation-intelligence-evidence",
        "source_archive": {
            "name": args.source_archive_name,
            "sha256": args.source_archive_sha256,
            "staged_files": len(inv),
        },
        "category_counts": cat_counts,
        "key_normalization": ("Published with URL-safe keys: object keys containing the # character were re-keyed with # replaced by _ (for example pkg@ver#cache -> pkg@ver_cache) because the r2.dev endpoint does not percent-decode # in object paths. The original archive-relative path of each affected file is preserved in its source_path field."),
        "previous_release": {
            "version": "1.0.0",
            "manifest_url": args.endpoint + "/releases/1.0.0/manifest.json",
        },
        "verification": {
            "instructions": "Every record carries size_bytes and sha256. Download with any HTTP client or: python tools/download_bundle.py --manifest <this manifest url> --dest <dir> ; then python tools/verify_bundle.py --manifest <local manifest> --dest <dir>.",
            "checksums_url": args.endpoint + "/releases/" + args.version + "/SHA256SUMS",
        },
        "rights_and_publication": "Operator-approved public-read educational distribution (2026-12-22). Existing rights classifications and legal review queue (LRQ-001..018, all OPEN) are retained per-file as metadata; nothing here reclassifies or clears restricted material. Classifications are workflow controls, not legal opinions.",
        "known_omissions": [
            "Unity source archive (~3.95 GiB verbatim package sources) - remains local-only",
            "Unity working projects (Universal 3D extraction project, validation project) - local-only",
            "UNITY_SOURCE_DISCOVERY_WORKING tree - local-only",
            "Assembly Intelligence binaries (~140 MiB) - local-only",
            "Files not present in the controlled-datasets 1.0.0 archive are not published",
        ],
        "files": records,
    }

    os.makedirs(os.path.join(args.release_dir, "catalog", "packages"), exist_ok=True)

    with open(os.path.join(args.release_dir, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=1)

    # master index
    master = {
        "version": args.version,
        "generated_at": now,
        "endpoint": args.endpoint,
        "total_objects": len(records),
        "categories": {},
        "packages": sorted({r["package_id"] for r in records if r["package_id"]}),
    }
    for r in records:
        c = master["categories"].setdefault(r["category"], {"description": CATEGORY_DESCRIPTIONS.get(r["category"], ""), "count": 0, "bytes": 0, "files": []})
        c["count"] += 1
        c["bytes"] += r["size_bytes"]
        c["files"].append({"path": r["path"], "url": r["url"], "size": r["size_bytes"], "sha256": r["sha256"], "package_id": r["package_id"]})
    with open(os.path.join(args.release_dir, "catalog", "master-index.json"), "w", encoding="utf-8") as f:
        json.dump(master, f, indent=1)

    # package index + per-package catalogues
    pkgs = {}
    for r in records:
        pid = r["package_id"]
        if not pid:
            continue
        p = pkgs.setdefault(pid, {"package_id": pid, "versions": set(), "files": [], "categories": {}})
        if r["package_version"]:
            p["versions"].add(r["package_version"])
        p["files"].append({"path": r["path"], "url": r["url"], "category": r["category"], "size": r["size_bytes"], "sha256": r["sha256"]})
        cc = p["categories"].setdefault(r["category"], 0)
        p["categories"][r["category"]] = cc + 1
    pkg_index = {"version": args.version, "generated_at": now, "packages": {}}
    for pid in sorted(pkgs):
        p = pkgs[pid]
        entry = {
            "versions": sorted(p["versions"]),
            "file_count": len(p["files"]),
            "total_bytes": sum(f["size"] for f in p["files"]),
            "categories": p["categories"],
            "catalogue_url": args.endpoint + "/releases/" + args.version + "/catalog/packages/" + pid + ".json",
            "dossier_urls": [f["url"] for f in p["files"] if f["category"] == "package-dossier"],
        }
        pkg_index["packages"][pid] = entry
        with open(os.path.join(args.release_dir, "catalog", "packages", pid + ".json"), "w", encoding="utf-8") as f:
            json.dump({"package_id": pid, "unity_version": UNITY_VERSION, "versions": entry["versions"],
                       "file_count": entry["file_count"], "categories": entry["categories"], "files": p["files"]}, f, indent=1)
    with open(os.path.join(args.release_dir, "catalog", "packages", "index.json"), "w", encoding="utf-8") as f:
        json.dump(pkg_index, f, indent=1)

    # evidence types index
    ev = {"version": args.version, "generated_at": now, "types": {}}
    for cat in sorted(cat_counts):
        files = [{"path": r["path"], "url": r["url"], "size": r["size_bytes"], "package_id": r["package_id"]}
                 for r in records if r["category"] == cat]
        ev["types"][cat] = {"description": CATEGORY_DESCRIPTIONS.get(cat, ""), "count": cat_counts[cat]["count"],
                            "bytes": cat_counts[cat]["bytes"], "files": files}
    with open(os.path.join(args.release_dir, "catalog", "evidence-types.json"), "w", encoding="utf-8") as f:
        json.dump(ev, f, indent=1)

    # SHA256SUMS covers every published object under releases/<version>/ except itself.
    sums_path = os.path.join(args.release_dir, "SHA256SUMS")
    meta_names = ["manifest.json", "catalog/master-index.json", "catalog/packages/index.json",
                  "catalog/evidence-types.json", "LLM_ENTRY_POINT.md"]
    pkg_dir = os.path.join(args.release_dir, "catalog", "packages")
    if os.path.isdir(pkg_dir):
        for name in sorted(os.listdir(pkg_dir)):
            if name.endswith(".json"):
                meta_names.append("catalog/packages/" + name)
    seen = set()
    with open(sums_path, "w", encoding="utf-8") as f:
        for r in records:
            f.write(r["sha256"] + "  " + r["path"] + "\n")
        for name in meta_names:
            if name in seen:
                continue
            seen.add(name)
            fp = os.path.join(args.release_dir, name)
            if os.path.isfile(fp):
                f.write(sha256_file(fp) + "  releases/" + args.version + "/" + name + "\n")

    print("built release metadata: " + str(len(records)) + " evidence records, " + str(len(pkgs)) + " package catalogues, " + str(len(cat_counts)) + " categories")
    if failed:
        print("WARNING: " + str(len(failed)) + " upload failures excluded from manifest", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
