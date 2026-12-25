#!/usr/bin/env python3
"""Checks on quiz items, exercises and unit tests.

- every item has a keyed answer and a competency identifier that exists in the framework
- every competency in the framework has at least one item (reported for built modules, and overall)
Writes qa/item-check.md. Exit code 1 if an item fails; missing coverage for unbuilt modules is reported, not failed.
"""
import json, os, re, sys, glob, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
fw = open(os.path.join(ROOT, "framework/competency-framework.md"), encoding="utf8").read()
COMPS = {"%s.%s" % (m, n): t for m, n, t in re.findall(r"^\| (\d+)\.(\d+) \| .*? \| ([KDAS]) \|", fw, re.M)}


def keyed(a):
    t = a["type"]
    if t == "mcq":
        return sum(1 for o in a["opts"] if o["ok"]) == 1 and bool(a.get("why"))
    if t == "order":
        return len(a["steps"]) >= 3
    if t == "match":
        return len(a["pairs"]) >= 2
    if t == "sort":
        return len(a["items"]) >= 2
    if t == "calc":
        return all("ans" in f for f in a["fields"]) and bool(a.get("why"))
    if t == "scen":
        return any(n.get("end") == "good" for n in a["nodes"].values())
    if t == "assign":
        return bool(a["model"]) and bool(a["rubric"])
    if t == "flip":
        return all(c[1] for c in a["cards"])
    if t == "blank":
        return all(f["ans"] and f["ans"][0] for f in a["fields"]) and (bool(a.get("why")) or all(f.get("why") for f in a["fields"]))
    if t == "budget":
        return bool(a.get("model")) and "target" in a and bool(a.get("controls")) and bool(a.get("why"))
    return t == "poll"


def main():
    probs, cover, n = [], collections.Counter(), 0
    built_mods = set()
    for f in sorted(glob.glob(os.path.join(ROOT, "docs/content/en/lessons/*.json"))):
        L = json.load(open(f, encoding="utf8"))
        built_mods.add(L["module"])
        for s in L["slides"]:
            for a in s.get("acts", []):
                n += 1
                where = "%s %s" % (L["id"], s["id"])
                if a["type"] != "poll":
                    if not a["comp"]:
                        probs.append(where + ": no competency identifier: " + a["q"][:50])
                    for c in a["comp"]:
                        if c not in COMPS:
                            probs.append(where + ": unknown competency " + c)
                        cover[c] += 1
                if not keyed(a):
                    probs.append(where + ": no keyed answer or explanation: " + a["q"][:50])
            # CHW lessons: where the voice reads the answers ("The first answer is: ..."), it must read the words on the screen
            if L.get("kind") == "chw" and s.get("sec") != "check":
                flat = lambda x: re.sub(r"[^a-z0-9]+", " ", x.lower()).strip()
                first = True
                for a in s.get("acts", []):
                    if a["type"] != "mcq":
                        continue
                    nar = flat(a.get("nar") or (s.get("nar", "") if first else ""))
                    if "answer is" in nar:
                        for o in a["opts"]:
                            if flat(o["t"]) not in nar:
                                probs.append(where + ": the narration reads the answers, but not this answer as the screen shows it: " + o["t"][:60])
                    elif not first:
                        probs.append(where + ": a question after the first on this slide has no narration of its own (N: inside the exercise): " + a["q"][:50])
                    first = False
    for f in sorted(glob.glob(os.path.join(ROOT, "docs/content/en/tests/*.json"))):
        Tt = json.load(open(f, encoding="utf8"))
        for a in Tt["items"]:
            n += 1
            where = Tt["id"]
            if not a["comp"]:
                probs.append(where + ": no competency identifier: " + a["q"][:50])
            for c in a["comp"]:
                if c not in COMPS:
                    probs.append(where + ": unknown competency " + c)
                cover[c] += 1
            if not keyed(a):
                probs.append(where + ": no keyed answer or explanation: " + a["q"][:50])
    missing = [c for c in COMPS if not cover[c]]
    key = lambda c: tuple(int(x) for x in c.split("."))
    miss_built = sorted([c for c in missing if int(c.split(".")[0]) in built_mods], key=key)
    out = ["# Item checks", "", "Run by `qa/check_items.py`.", "", "- Items checked: %d" % n, "- Competencies in the framework: %d" % len(COMPS),
           "- Competencies with at least one item: %d" % (len(COMPS) - len(missing)), "- Items with a problem: %d" % len(probs), ""]
    if probs:
        out += ["## Problems", ""] + ["- " + p for p in probs] + [""]
    out += ["## Competencies with no item yet", "", "In modules that have at least one built lesson: " + (", ".join(miss_built) or "none"), "",
            "In modules not yet built: " + (", ".join(sorted([c for c in missing if c not in miss_built], key=key)) or "none"), "",
            "## Items per competency", "", "| Competency | Type | Items |", "|---|---|---|"]
    out += ["| %s | %s | %d |" % (c, COMPS[c], cover[c]) for c in sorted(COMPS, key=key)]
    open(os.path.join(ROOT, "qa/item-check.md"), "w").write("\n".join(out) + "\n")
    for p in probs:
        print("PROBLEM", p)
    print("%d items; %d problems; %d of %d competencies covered; uncovered in built modules: %s" % (n, len(probs), len(COMPS) - len(missing), len(COMPS), ", ".join(miss_built) or "none"))
    return 1 if probs else 0


if __name__ == "__main__":
    sys.exit(main())
