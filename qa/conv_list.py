#!/usr/bin/env python3
"""Lists what a lesson offers for conversion to other exercise kinds: its knowledge-check multiple-choice items (question || correct answer),
its practice slides, and its tables. Usage: python3 qa/conv_list.py m04-l1 [m04-l2 ...]   (add --why to print the explanations too)"""
import json, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
why = "--why" in sys.argv
for lid in [a for a in sys.argv[1:] if not a.startswith("--")]:
    L = json.load(open(os.path.join(ROOT, "docs/content/en/lessons/%s.json" % lid), encoding="utf8"))
    print("### %s  %s" % (lid, L.get("title", "")))
    n = 0
    for s in L["slides"]:
        acts = s.get("acts", [])
        if s["sec"] in ("practice", "try") and acts:
            print("  %s %s '%s': %s" % (s["id"], s["sec"], s["title"][:50], ", ".join("%s[%s]" % (a["type"], ",".join(a["comp"])) for a in acts)))
        if s.get("table"):
            t = s["table"]
            rows = t if isinstance(t, list) else t.get("rows", [])
            print("  T %s '%s': %s" % (s["id"], s["title"][:40], " ;; ".join(" | ".join(str(c) for c in r[:3]) for r in rows[:9])))
        v = s.get("visual") or {}
        if v.get("type") in ("steps", "compare", "cascade", "cycle", "pyramid", "ladder", "timeline") and s["sec"] == "teach":
            print("  V %s '%s' %s: %s" % (s["id"], s["title"][:40], v["type"], " || ".join(str(x) for x in v.get("args", []))[:330]))
        if s["sec"] == "check":
            for a in acts:
                if a["type"] != "mcq":
                    print("  -- %s[%s] %s" % (a["type"], ",".join(a["comp"]), a["q"][:70]))
                    continue
                n += 1
                key = [o["t"] for o in a["opts"] if o["ok"]][0]
                print("  %d [%s] %s || %s%s" % (n, ",".join(a["comp"]), a["q"], key, ("  !! " + a.get("why", "")) if why else ""))
