#!/usr/bin/env python3
"""python3 qa/check_keys.py [--list <file>]   How often is the correct answer the longest option? Reads the lesson, bank and test sources in content-src/.
A learner who always picks the longest option should not do much better than chance (about one in three or four)."""
import glob, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def items(path):
    out, cur = [], None
    for n, line in enumerate(open(path, encoding="utf8"), 1):
        s = line.rstrip("\n")
        if re.match(r"^(MCQ|SCEN|ORDER|MATCH|SORT|CALC|ASSIGN)\b", s) or s.startswith("=="):
            if cur and cur["opts"]: out.append(cur)
            cur = {"line": n, "q": s, "opts": []} if s.startswith("MCQ") else None
        elif cur is not None and re.match(r"^[+-] ", s):
            t = re.sub(r"^\{[a-z]+\}\s*", "", s[2:].strip())
            cur["opts"].append((s[0] == "+", t))
    if cur and cur["opts"]: out.append(cur)
    return [i for i in out if len(i["opts"]) >= 3 and sum(1 for ok, _ in i["opts"] if ok) == 1]
def longest(i, margin=1.0):
    """True when the correct option is longer than every other option (by the given factor)."""
    L = [len(t) for _, t in i["opts"]]; k = [ok for ok, _ in i["opts"]].index(True)
    return all(L[k] > margin * x for j, x in enumerate(L) if j != k)
if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--list":
        for i in items(sys.argv[2]):
            if longest(i): print("%d: %s" % (i["line"], i["q"][:90]))
        sys.exit()
    rows = []
    for kind, pat in (("unit tests and final cases", "content-src/tests/*.txt"), ("question banks", "content-src/bank/*.txt"), ("CHW lessons", "content-src/lessons/*-c*.txt"), ("manager and nurse lessons", "content-src/lessons/*-l*.txt")):
        n = m = w = 0
        for f in sorted(glob.glob(os.path.join(ROOT, pat))):
            its = items(f); n += len(its); m += sum(1 for i in its if longest(i)); w += sum(1 for i in its if longest(i, 1.25))
        if n: rows.append((kind, n, m, w))
    print("| Where | Multiple-choice items | Correct answer is the longest option | Longest by a quarter or more |\n|---|---|---|---|")
    for kind, n, m, w in rows: print("| %s | %d | %d (%d%%) | %d (%d%%) |" % (kind, n, m, round(100 * m / n), w, round(100 * w / n)))
    N = sum(r[1] for r in rows); M = sum(r[2] for r in rows); W = sum(r[3] for r in rows)
    print("| All | %d | %d (%d%%) | %d (%d%%) |" % (N, M, round(100 * M / N), W, round(100 * W / N)))
