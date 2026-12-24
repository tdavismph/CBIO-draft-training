#!/usr/bin/env python3
"""python3 qa/keys_show.py <source file>   Print, with line numbers, the options of every multiple-choice item whose correct answer is the longest option."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_keys as K
lines = open(sys.argv[1], encoding="utf8").read().split("\n")
for i in K.items(sys.argv[1]):
    if not K.longest(i, 1.25): continue
    n = i["line"]
    print("Q%d %s" % (n, lines[n - 1] if len(sys.argv) > 2 else lines[n - 1][:70]))
    k = n
    while k < len(lines) and (lines[k].startswith("+ ") or lines[k].startswith("- ")):
        print("%d|%s" % (k + 1, lines[k])); k += 1
