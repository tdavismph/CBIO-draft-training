#!/usr/bin/env python3
"""Checks that every lesson file parses, that every file the course refers to exists, and that internal links in docs/ resolve.
Writes qa/link-check.md. Exit code 1 on any missing file."""
import json, os, re, sys, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "docs")
probs, n = [], 0
C = json.load(open(os.path.join(D, "content/en/course.json"), encoding="utf8"))
for m in C["modules"]:
    for l in m["lessons"]:
        if l["built"]:
            p = os.path.join(D, "content/en/lessons", l["id"] + ".json"); n += 1
            try:
                L = json.load(open(p, encoding="utf8"))
                ids = [s["id"] for s in L["slides"]]
                # a question with its own narration has its own file: <slide>-q<number of the exercise>
                ids += ["%s-q%d" % (s["id"], k) for s in L["slides"] for k, a_ in enumerate(s.get("acts", []), 1) if a_.get("nar")]
                for a in l.get("audio", []):
                    n += 1
                    if a not in ids:
                        probs.append("audio file for a slide that no longer exists: %s/%s.mp3" % (l["id"], a))
            except Exception as e:
                probs.append("lesson file missing or broken: " + l["id"])
    if m["n"] > 0 and any(l["built"] for l in m["lessons"]):
        for kind in ("jobaid", "study"):
            n += 1
            if not os.path.exists(os.path.join(D, "print", "%s-m%02d.html" % (kind, m["n"]))):
                probs.append("missing printable page: print/%s-m%02d.html" % (kind, m["n"]))
for t, v in C["tests"].items():
    if v["built"]:
        n += 1
        if not os.path.exists(os.path.join(D, "content/en/tests", t + ".json")):
            probs.append("missing test file " + t)
for f in glob.glob(os.path.join(D, "**/*.html"), recursive=True):
    s = open(f, encoding="utf8").read()
    for href in re.findall(r'(?:href|src)="([^"#:]+)"', s):
        n += 1
        if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(f), href))):
            probs.append("%s links to missing %s" % (os.path.relpath(f, D), href))
js = open(os.path.join(D, "app.js"), encoding="utf8").read()
for c in C.get("clips", []):
    if c.get("built"):
        n += 1
        if not os.path.exists(os.path.join(D, "clips", c["id"] + ".mp4")):
            probs.append("missing clip file clips/%s.mp4" % c["id"])
out = ["# Link and file checks", "", "Run by `qa/check_links.py`. %d references checked, %d missing." % (n, len(probs)), ""] + ["- " + p for p in probs]
open(os.path.join(ROOT, "qa/link-check.md"), "w").write("\n".join(out) + "\n")
for p in probs:
    print("MISSING", p)
print("%d references checked; %d missing" % (n, len(probs)))
sys.exit(1 if probs else 0)
