#!/usr/bin/env python3
"""Full remote verification for a versioned individual-file R2 release.

For every object listed in the local manifest: unauthenticated HEAD (status,
Content-Type, Content-Length) then GET (streamed SHA-256), with exponential
backoff retries on HTTP 429/5xx and temporary connection failures.

Also verifies the release metadata objects (manifest, catalogues, checksums,
entry point) and re-checks that the previous release objects are intact.

Writes a JSON report and exits 0 only when every check passes.
Usage: python verify_remote.py --manifest <local manifest.json> --out <report.json>
      [--metadata-dir <release dir>] [--previous-manifest <v1.0.0 manifest.json>]
      [--workers 6]
"""
import argparse
import concurrent.futures
import datetime
import hashlib
import json
import os
import random
import sys
import time
import urllib.error
import urllib.request

CHUNK = 1024 * 256
UA = "u63-ii-verify/1.1"
ATTEMPTS = 5


def retry_call(method, url, timeout=90):
    """Return (resp_or_None, exc_or_None). Retries 429/5xx/network errors."""
    last_exc = None
    for i in range(ATTEMPTS):
        try:
            req = urllib.request.Request(url, method=method, headers={"User-Agent": UA})
            return urllib.request.urlopen(req, timeout=timeout), None
        except urllib.error.HTTPError as e:
            if e.code == 429 or 500 <= e.code < 600:
                last_exc = e
                time.sleep(min(8.0, float(2 ** i)) + random.random())
                continue
            return None, e
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as e:
            last_exc = e
            time.sleep(min(8.0, float(2 ** i)) + random.random())
    return None, last_exc


def verify_object(url, exp_size, exp_sha, exp_ct):
    res = {"url": url, "head_status": None, "content_type_ok": None,
           "content_length_ok": None, "get_status": None, "sha256_ok": None,
           "bytes": 0, "error": None}
    resp, exc = retry_call("HEAD", url)
    if resp is not None:
        resp.close()
        res["head_status"] = resp.status
        got_ct = (resp.headers.get("Content-Type") or "").strip()
        res["content_type_ok"] = (got_ct.lower() == (exp_ct or "").lower())
        cl = resp.headers.get("Content-Length")
        if cl is not None:
            res["content_length_ok"] = int(cl) == exp_size
    else:
        res["error"] = "HEAD " + (str(getattr(exc, "code", "")) or str(exc))
        return res
    resp, exc = retry_call("GET", url)
    if resp is None:
        code = getattr(exc, "code", None)
        res["get_status"] = code
        res["error"] = (res["error"] or "") + " | GET " + (str(code) if code else str(exc))
        return res
    res["get_status"] = resp.status
    h = hashlib.sha256()
    n = 0
    try:
        while True:
            b = resp.read(CHUNK)
            if not b:
                break
            h.update(b)
            n += len(b)
    finally:
        resp.close()
    res["bytes"] = n
    res["sha256_ok"] = (h.hexdigest() == exp_sha)
    if exp_size is not None and n != exp_size:
        res["error"] = (res["error"] or "") + " | size " + str(n) + " != " + str(exp_size)
    return res


def run_batch(tasks, workers):
    out = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(verify_object, t["url"], t["size"], t["sha"], t["ct"]): t for t in tasks}
        done = 0
        for fut in concurrent.futures.as_completed(futs):
            t = futs[fut]
            r = fut.result()
            r["path"] = t["path"]
            out.append(r)
            done += 1
            if done % 100 == 0:
                print("  verified " + str(done) + "/" + str(len(tasks)), flush=True)
    return out


def summarize(name, results):
    head_ok = sum(1 for r in results if r["head_status"] == 200)
    get_ok = sum(1 for r in results if r["get_status"] == 200)
    sha_ok = sum(1 for r in results if r["sha256_ok"] is True)
    sha_bad = sum(1 for r in results if r["sha256_ok"] is False)
    ct_bad = sum(1 for r in results if r["content_type_ok"] is False)
    len_bad = sum(1 for r in results if r["content_length_ok"] is False)
    missing = sum(1 for r in results if (r["head_status"] == 404 or r["get_status"] == 404))
    failed_req = sum(1 for r in results if r["get_status"] != 200)
    bytes_v = sum(r["bytes"] for r in results)
    failures = [{"path": r["path"], "error": r["error"], "head": r["head_status"],
                 "get": r["get_status"], "sha_ok": r["sha256_ok"]}
                for r in results if not (r["head_status"] == 200 and r["get_status"] == 200
                                          and r["sha256_ok"] is True
                                          and r["content_type_ok"] is not False
                                          and r["content_length_ok"] is not False)]
    return {"expected": len(results), "head_ok": head_ok, "get_ok": get_ok,
            "sha256_ok": sha_ok, "sha256_mismatch": sha_bad, "content_type_mismatch": ct_bad,
            "content_length_mismatch": len_bad, "missing_objects": missing,
            "failed_requests": failed_req, "bytes_verified": bytes_v, "failures": failures}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--metadata-dir", default=None)
    ap.add_argument("--previous-manifest", default=None)
    ap.add_argument("--workers", type=int, default=6)
    args = ap.parse_args()

    with open(args.manifest, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    tasks = [{"path": r["path"], "url": r["url"], "size": r["size_bytes"],
              "sha": r["sha256"], "ct": r["content_type"]}
             for r in manifest["files"]]
    print("evidence objects: " + str(len(tasks)), flush=True)
    ev_results = run_batch(tasks, args.workers)
    ev = summarize("evidence", ev_results)

    meta_results = []
    if args.metadata_dir and os.path.isdir(args.metadata_dir):
        root = os.path.abspath(args.metadata_dir)
        mtasks = []
        for dirpath, _dirnames, filenames in os.walk(root):
            for fn in filenames:
                if fn.endswith(".b64"):
                    continue
                fp = os.path.join(dirpath, fn)
                rel = os.path.relpath(fp, root).replace(os.sep, "/")
                h = hashlib.sha256()
                with open(fp, "rb") as f:
                    for b in iter(lambda: f.read(CHUNK), b""):
                        h.update(b)
                ext = os.path.splitext(fn)[1].lower()
                ct = "application/json" if ext == ".json" else ("text/markdown; charset=utf-8" if ext == ".md" else "text/plain; charset=utf-8")
                url = manifest["public_endpoint"].rstrip("/") + "/releases/" + manifest["version"] + "/" + rel
                mtasks.append({"path": "releases/" + manifest["version"] + "/" + rel, "url": url,
                               "size": os.path.getsize(fp), "sha": h.hexdigest(), "ct": ct})
        print("metadata objects: " + str(len(mtasks)), flush=True)
        meta_results = run_batch(mtasks, args.workers)
    meta = summarize("metadata", meta_results)

    prev = None
    if args.previous_manifest and os.path.isfile(args.previous_manifest):
        with open(args.previous_manifest, "r", encoding="utf-8") as f:
            pm = json.load(f)
        base = pm.get("base_url", "")
        ptasks = []
        for r in pm["files"]:
            url = r.get("url") or (base.rstrip("/") + "/" + r["path"])
            ptasks.append({"path": r["path"], "url": url, "size": r["size"],
                           "sha": r["sha256"], "ct": ""})
        print("previous-release objects: " + str(len(ptasks)), flush=True)
        prev_results = run_batch(ptasks, args.workers)
        for r in prev_results:
            if r["content_type_ok"] is False and r["head_status"] == 200 and r["sha256_ok"] is True:
                r["content_type_ok"] = None
        prev = summarize("previous", prev_results)

    report = {
        "verified_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "endpoint": manifest.get("public_endpoint"),
        "release": manifest.get("version"),
        "evidence": ev,
        "metadata": meta,
        "previous_release": prev,
    }
    total_ok = ev["get_ok"] + meta["get_ok"] + (prev["get_ok"] if prev else 0)
    total_expected = ev["expected"] + meta["expected"] + (prev["expected"] if prev else 0)
    report["summary"] = {
        "total_expected": total_expected,
        "total_retrieved": total_ok,
        "total_sha256_ok": ev["sha256_ok"] + meta["sha256_ok"] + (prev["sha256_ok"] if prev else 0),
        "total_bytes_verified": ev["bytes_verified"] + meta["bytes_verified"] + (prev["bytes_verified"] if prev else 0),
        "all_pass": (ev["get_ok"] == ev["expected"] and ev["sha256_ok"] == ev["expected"]
                     and ev["sha256_mismatch"] == 0 and ev["content_type_mismatch"] == 0
                     and ev["content_length_mismatch"] == 0
                     and (not meta["expected"] or (meta["get_ok"] == meta["expected"] and meta["sha256_ok"] == meta["expected"] and meta["sha256_mismatch"] == 0))
                     and (prev is None or (prev["get_ok"] == prev["expected"] and prev["sha256_ok"] == prev["expected"]))),
    }
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=1)
    print(json.dumps(report["summary"], indent=1))
    print("report: " + args.out)
    return 0 if report["summary"]["all_pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
