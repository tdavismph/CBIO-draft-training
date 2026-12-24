#!/usr/bin/env python3
"""python3 qa/retext.py <source file> < pairs   Replace answer options in a lesson or test source.
Each input line is: <old option text> ==> <new option text>. The old text must be the whole text of exactly one option line (after "+ " or "- ")."""
import sys
path = sys.argv[1]; L = open(path, encoding="utf8").read().split("\n"); n = bad = 0
for row in sys.stdin.read().split("\n"):
    if "==>" not in row: continue
    old, new = [x.strip() for x in row.split("==>", 1)]
    hits = [i for i, l in enumerate(L) if l[:2] in ("- ", "+ ") and l[2:].strip() == old]
    if len(hits) != 1:
        print("NOT REPLACED (%d matches): %s" % (len(hits), old[:70])); bad += 1; continue
    L[hits[0]] = L[hits[0]][:2] + new; n += 1
open(path, "w", encoding="utf8").write("\n".join(L))
print("%s: %d replaced, %d not" % (path, n, bad))
