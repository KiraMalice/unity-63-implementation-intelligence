#!/usr/bin/env python3
"""Five independent retrieval sessions against the public v1.1.0 release.

Simulates five independent clients (separate threads, separate HTTP openers,
separate user agents) requesting a representative set of files: the LLM entry
point, manifest, master catalogue, package index, a package catalogue, a
Markdown dossier, a JSONL evidence file, and CSV records. Retries HTTP
429/5xx and temporary connection failures with exponential backoff; verifies
downloaded bytes by SHA-256 to catch incomplete downloads.

Usage: python five_clients.py --manifest <local manifest.json> --out <report.json>
"""
import argparse
import concurrent.futures
import datetime
import hashlib
import json
import random
import statistics
import sys
import time
import urllib.error
import urllib.request

CHUNK = 1024 * 256
ATTEMPTS = 4


def pick(rep, manifest):
    """Select one representative record per requested kind from the real manifest."""
    by = {}
    for r in manifest["files"]:
        by.setdefault(r["category"], []).append(r)
    chosen = []
    def add(rec, why):
        if rec:
            chosen.append((rec, why))
    dossiers = by.get("package-dossier", [])
    ins = [r for r in dossiers if "inputsystem" in r["path"] and r["filename"] == "ANALYSIS.md"]
    add(ins[0] if ins else (dossiers[0] if dossiers else None), "input-system dossier" if ins else "first dossier")
    api = sorted(by.get("api-metadata", []), key=lambda r: r["size_bytes"])
    add(api[0] if api else None, "smallest API metadata JSONL")
    arch = [r for r in by.get("architecture-map", []) if r["filename"] == "NAMESPACE_MAP.csv"]
    add(arch[0] if arch else (by.get("architecture-map", [None])[0]), "namespace map")
    lic = [r for r in by.get("licensing", []) if r["filename"] == "LEGAL_REVIEW_QUEUE.csv"]
    add(lic[0] if lic else (by.get("licensing", [None])[0]), "legal review queue")
    rights = [r for r in by.get("licensing", []) if r["filename"] == "COMPONENT_RIGHTS_MATRIX.csv"]
    add(rights[0] if rights else None, "component rights matrix")
    docs = [r for r in by.get("run-documentation", []) if r["filename"] == "RELEASE_NOTES.md"]
    add(docs[0] if docs else (by.get("run-documentation", [None])[0]), "release notes")
    exp = by.get("experimental-evidence", [])
    add(exp[0] if exp else None, "experimental evidence")
    return chosen


def fetch(url, ua):
    """One GET with retry/backoff. Returns (status, bytes, sha, ms, retries, error)."""
    retries = 0
    last = None
    for i in range(ATTEMPTS):
        t0 = time.monotonic()
        try:
            req = urllib.request.Request(url, headers={"User-Agent": ua})
            with urllib.request.urlopen(req, timeout=60) as resp:
                h = hashlib.sha256()
                n = 0
                while True:
                    b = resp.read(CHUNK)
                    if not b:
                        break
                    h.update(b)
                    n += len(b)
                ms = (time.monotonic() - t0) * 1000.0
                return resp.status, n, h.hexdigest(), ms, retries, None
        except urllib.error.HTTPError as e:
            last = "HTTP " + str(e.code)
            if e.code == 429 or 500 <= e.code < 600:
                retries += 1
                time.sleep(min(8.0, float(2 ** i)) + random.random())
                continue
            return e.code, 0, None, (time.monotonic() - t0) * 1000.0, retries, last
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as e:
            last = str(e)
            retries += 1
            time.sleep(min(8.0, float(2 ** i)) + random.random())
    return None, 0, None, 0.0, retries, "exhausted: " + str(last)


def session(client_id, manifest, extras, chosen):
    ua = "u63-ii-class-client/" + str(client_id)
    results = []
    targets = [(e["url"], e["sha"], "metadata:" + e["path"].rsplit("/", 1)[-1]) for e in extras]
    targets += [(r["url"], r["sha256"], "evidence:" + why) for r, why in chosen]
    for url, sha, why in targets:
        status, n, got_sha, ms, retries, err = fetch(url, ua)
        results.append({"why": why, "url": url, "status": status, "bytes": n,
                        "ms": round(ms, 1), "retries": retries,
                        "sha_ok": (got_sha == sha) if (got_sha and sha) else None,
                        "error": err})
    fail = sum(1 for r in results if r["status"] != 200 or r["sha_ok"] is False)
    verified = sum(1 for r in results if r["sha_ok"] is True)
    return {"client": client_id, "requests": len(results), "ok": len(results) - fail,
            "hash_verified": verified, "failed": fail, "results": results}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--clients", type=int, default=5)
    args = ap.parse_args()

    with open(args.manifest, "r", encoding="utf-8") as f:
        manifest = json.load(f)
    endpoint = manifest["public_endpoint"].rstrip("/")
    rel = "releases/" + manifest["version"]
    extras = [
        {"url": endpoint + "/" + rel + "/LLM_ENTRY_POINT.md", "sha": None, "path": "LLM_ENTRY_POINT.md"},
        {"url": endpoint + "/" + rel + "/manifest.json", "sha": None, "path": "manifest.json"},
        {"url": endpoint + "/" + rel + "/catalog/master-index.json", "sha": None, "path": "master-index.json"},
        {"url": endpoint + "/" + rel + "/catalog/packages/index.json", "sha": None, "path": "packages-index.json"},
        {"url": endpoint + "/" + rel + "/catalog/packages/com.unity.inputsystem.json", "sha": None, "path": "inputsystem-catalogue.json"},
    ]
    chosen = pick(None, manifest)
    print("representative evidence per client: " + str(len(chosen)) + " (+ " + str(len(extras)) + " metadata files)")

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.clients) as ex:
        futs = [ex.submit(session, i + 1, manifest, extras, chosen) for i in range(args.clients)]
        sessions = [f.result() for f in futs]

    all_req = [r for s in sessions for r in s["results"]]
    fail = sum(1 for r in all_req if r["status"] != 200 or r["sha_ok"] is False)
    verified = sum(1 for r in all_req if r["sha_ok"] is True)
    statuses = {}
    for r in all_req:
        statuses[str(r["status"])] = statuses.get(str(r["status"]), 0) + 1
    lats = [r["ms"] for r in all_req if r["ms"] > 0]
    throttled = sum(r["retries"] for r in all_req)
    incomplete = sum(1 for r in all_req if r["status"] == 200 and r["sha_ok"] is False)
    report = {
        "run_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "clients": args.clients,
        "sessions": sessions,
        "summary": {
            "total_requests": len(all_req),
            "successful": len(all_req) - fail,
            "hash_verified": verified,
            "failed": len(all_req) - ok,
            "status_codes": statuses,
            "avg_response_ms": round(statistics.mean(lats), 1) if lats else None,
            "p95_response_ms": round(sorted(lats)[int(0.95 * (len(lats) - 1))], 1) if lats else None,
            "retry_events_429_5xx_network": throttled,
            "incomplete_or_corrupt_downloads": incomplete,
        },
    }
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=1)
    print(json.dumps(report["summary"], indent=1))
    print("report: " + args.out)
    return 0 if report["summary"]["failed"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
