#!/usr/bin/env python3
"""BM25-style local search over the Unity 6.3 Implementation Intelligence release.

Uses only the Python standard library. Returns ranked paths and line snippets.
Large baseline/API_INDEX partitions are excluded unless --include-api is used.
"""
from __future__ import annotations

import argparse
import math
import re
from collections import Counter
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_ROOT = REPO_ROOT / "01_R2_PUBLIC" / "releases" / "1.1.0"
ALLOWED = {".md", ".csv", ".json", ".jsonl", ".txt"}
TOKEN_RE = re.compile(r"[a-z0-9_][a-z0-9_.@:+/#-]*", re.IGNORECASE)
STOPWORDS = {"the", "and", "for", "with", "from", "what", "where", "when", "how", "does", "have", "that", "this", "into", "are", "was", "were", "you", "your", "can", "not"}


def tokenize(value: str) -> list[str]:
    return [t.lower() for t in TOKEN_RE.findall(value) if len(t) > 1 and t.lower() not in STOPWORDS]


def iter_files(root: Path, include_api: bool):
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in ALLOWED:
            continue
        if path.name == "manifest.json" or path.name.endswith(".b64"):
            continue
        if "/api_index/" in path.as_posix().lower() and not include_api:
            continue
        if any(part in {".git", "__pycache__"} for part in path.parts):
            continue
        yield path


def read_document(path: Path):
    try:
        body = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None
    terms = Counter(tokenize(body))
    if not terms:
        return None
    return {"path": path, "body": body, "terms": terms, "length": sum(terms.values())}


def rank_bm25(query_terms, documents):
    if not documents:
        return []
    n_docs = len(documents)
    avg_len = sum(d["length"] for d in documents) / max(n_docs, 1)
    doc_freq = Counter()
    for doc in documents:
        doc_freq.update(doc["terms"].keys())
    ranked = []
    k1, b = 1.5, 0.75
    for doc in documents:
        score = 0.0
        matched = []
        for term in query_terms:
            freq = doc["terms"].get(term, 0)
            if not freq:
                continue
            matched.append(term)
            df = doc_freq[term]
            idf = math.log(1.0 + (n_docs - df + 0.5) / (df + 0.5))
            denom = freq + k1 * (1.0 - b + b * doc["length"] / max(avg_len, 1.0))
            score += idf * (freq * (k1 + 1.0)) / denom
        if score:
            ranked.append((score, matched, doc))
    return sorted(ranked, key=lambda item: item[0], reverse=True)


def line_snippets(body: str, query_terms, limit=3):
    ranked = []
    unique_terms = set(query_terms)
    for line_no, line in enumerate(body.splitlines(), 1):
        clean = line.strip()
        if not clean:
            continue
        low = clean.lower()
        matches = sum(1 for term in unique_terms if term in low)
        if matches:
            ranked.append((matches, line_no, clean[:420]))
    ranked.sort(key=lambda item: (item[0], -item[1]), reverse=True)
    return ranked[:limit]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--query", required=True, help="Words, type names, package IDs, or concepts")
    parser.add_argument("--root", type=Path, default=DEFAULT_ROOT, help="Release root; defaults to checked-in v1.1.0")
    parser.add_argument("--package", help="Only show files whose path contains this package ID")
    parser.add_argument("--top", type=int, default=10, help="Maximum ranked files to display")
    parser.add_argument("--include-api", action="store_true", help="Include large API_INDEX partitions")
    args = parser.parse_args()

    query_terms = list(dict.fromkeys(tokenize(args.query)))
    if not query_terms:
        parser.error("query contains no searchable terms")
    root = args.root.expanduser().resolve()
    if not root.is_dir():
        parser.error("search root does not exist: " + str(root))

    documents = []
    for path in iter_files(root, args.include_api):
        if args.package and args.package.lower() not in path.as_posix().lower():
            continue
        doc = read_document(path)
        if doc:
            documents.append(doc)

    results = rank_bm25(query_terms, documents)
    print("Root: " + str(root))
    print("Query terms: " + ", ".join(query_terms))
    print("Indexed files: " + str(len(documents)) + "; ranked matches: " + str(len(results)))
    if not results:
        print("No lexical matches. Try synonyms, a package ID, or --include-api for exact API lookup.")
        return 1

    for rank, (score, matched, doc) in enumerate(results[:max(args.top, 1)], 1):
        try:
            display_path = doc["path"].relative_to(REPO_ROOT).as_posix()
        except ValueError:
            display_path = doc["path"].as_posix()
        print()
        print(str(rank) + ". " + display_path + "  [score " + format(score, ".3f") + "]")
        print("   matched: " + ", ".join(matched))
        for _, line_no, snippet in line_snippets(doc["body"], query_terms):
            print("   L" + str(line_no) + ": " + snippet)

    print()
    print("Lexical ranking is only a locator. Open the returned files and retain provenance, version, rights, and evidence labels.")
    if not args.include_api:
        print("Large API_INDEX partitions were excluded. Add --include-api for exact signatures and members.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())