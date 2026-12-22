#!/usr/bin/env python3
"""Lexical evidence search over a local Unity 6.3 evidence bundle.

Standard library only. Searches CSV/JSONL/MD/TXT files under the evidence root
for all query tokens (case-insensitive) and prints matching lines with file,
line number and the record's own context columns.

Usage:
  python search_evidence.py --root <evidence-dir> --query "input system rebind" [--max 20] [--ext csv jsonl md]

Results are informational: they point at records, their provenance columns and
their rights classification. They do not replace reading the referenced files.
"""
import argparse
import os
import re
import sys

DEFAULT_EXTS = ("csv", "jsonl", "md", "txt", "json")


def tokenize(q):
    return [t for t in re.split(r"[^A-Za-z0-9_.]+", q.lower()) if t]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", required=True)
    ap.add_argument("--query", required=True)
    ap.add_argument("--max", type=int, default=20)
    ap.add_argument("--ext", action="append", default=None)
    args = ap.parse_args()

    exts = tuple("." + e.lstrip(".").lower() for e in (args.ext or DEFAULT_EXTS))
    tokens = tokenize(args.query)
    if not tokens:
        print("Empty query.", file=sys.stderr)
        return 2

    hits = []
    scanned = 0
    for root, dirs, names in os.walk(args.root):
        dirs[:] = [d for d in dirs if d not in (".git", "__pycache__")]
        for name in names:
            if not name.lower().endswith(exts):
                continue
            full = os.path.join(root, name)
            scanned += 1
            try:
                with open(full, "r", encoding="utf-8", errors="replace") as f:
                    for lineno, line in enumerate(f, 1):
                        low = line.lower()
                        if all(t in low for t in tokens):
                            rel = os.path.relpath(full, args.root).replace(os.sep, "/")
                            hits.append((rel, lineno, line.rstrip()[:400]))
                            if len(hits) >= args.max:
                                print_results(hits, scanned)
                                return 0
            except OSError:
                continue

    print_results(hits, scanned)
    return 0 if hits else 1


def print_results(hits, scanned):
    print("Scanned " + str(scanned) + " files; " + str(len(hits)) + " matching lines shown.")
    for rel, lineno, line in hits:
        print("")
        print(rel + ":" + str(lineno))
        print("  " + line)
    if not hits:
        print("No matches. Try fewer or different tokens; remember lexical search misses paraphrases.")


if __name__ == "__main__":
    sys.exit(main())
