#!/usr/bin/env python3
"""Writes all the words of the course as one text for review: every lesson, slide by slide (words on the slide, narration, tables,
picture text, exercises with their answers and explanations, what-if cards, faith content), then the unit tests, the site-visit clips and the glossary.

  python3 tools/export_text.py            writes review/course-text/NN-<name>.md (one file for each module) and review/course-text/ALL.md

Each lesson and slide carries its identifier in square brackets, for example [m07-l3] and [m07-l3 s05]. Keep the identifiers when you edit:
they are how an edited copy is matched back to the lesson files and to the recordings."""
import json, os, re, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(os.path.join(ROOT, "docs/content/en/course.json"), encoding="utf8"))
OUT = os.path.join(ROOT, "review/course-text")
SEC = {"intro": "Introduction", "try": "Try it first", "teach": "Lesson", "practice": "Practice", "whatif": "What if?", "check": "Knowledge check", "jobaid": "Job aid", "faith": "Faith content (optional, not scored)"}
KIND = {"mcq": "Multiple choice", "blank": "Fill in the blank", "match": "Matching pairs", "order": "Put in order", "sort": "Sort into groups", "calc": "Calculation", "scen": "Branching scenario", "assign": "Assignment", "flip": "Flip cards", "poll": "Self-check", "budget": "Budget sliders"}
ROLE = {"M": "manager", "N": "nurse or supervisor", "C": "CHW"}
ONLY = {"register": "Shown only where the project uses the CBIO-MCH-Register.", "paper": "Shown only where the project uses paper records."}


def act(a, n):
    o = ["**Exercise %d. %s%s.** %s" % (n, KIND.get(a["type"], a["type"]), (" (competency %s)" % ", ".join(a["comp"])) if a.get("comp") else "", a["q"]), ""]
    t = a["type"]
    if a.get("only"):
        o += ["*%s*" % ONLY[a["only"]], ""]
    if a.get("nar"):  # the narration that introduces this exercise (its own recording)
        o += ["**Narration for exercise %d:**" % n, ""] + [p for p in a["nar"].split("\n") if p.strip()] + [""]
    if t == "mcq":
        o += ["- %s%s" % ("**Correct:** " if x["ok"] else "Wrong: ", x["t"]) for x in a["opts"]]
    elif t == "blank":
        o += ["- %s ______ %s  (Answer: **%s**%s)%s" % (f["pre"], f["post"], f["ans"][0], ("; also accepted: " + ", ".join(f["ans"][1:])) if len(f["ans"]) > 1 else "", (" " + f["why"]) if f.get("why") else "") for f in a["fields"]]
    elif t == "match":
        o += ["- %s  =  %s" % (p[0], p[1]) for p in a["pairs"]]
    elif t == "order":
        o += ["%d. %s" % (i + 1, s) for i, s in enumerate(a["steps"])]
    elif t == "sort":
        for ci, c in enumerate(a["cats"]):
            o += ["- **%s:** %s" % (c, "; ".join(x[0] for x in a["items"] if x[1] == ci))]
    elif t == "calc":
        o += ["- %s  Answer: **%s** %s" % (f["label"], ("%g" % f["ans"]), f.get("unit", "")) for f in a["fields"]]
    elif t == "scen":
        for k, nd in a["nodes"].items():
            if nd.get("end"):
                o += ["- *Ending (%s):* **%s.** %s" % ("right path" if nd["end"] == "good" else "wrong path", nd["title"], nd["text"])]
            else:
                o += ["- *Situation:* %s%s" % (nd["ctx"], (' %s says: "%s"' % (nd["who"], nd["say"])) if nd.get("say") else "")] + ["    - Choice: %s" % c[0] for c in nd["ch"]]
    elif t == "assign":
        o += ["- *Model answer:* %s" % a["model"]] + ["- *Rubric:* %s" % r for r in a["rubric"]]
    elif t == "flip":
        o += ["- %s  **%s**  %s" % (c[0], c[1], c[2]) for c in a["cards"]]
    elif t == "poll":
        o += ["- %s: %s" % (l, a["tips"][i]) for i, l in enumerate(a["levels"])]
    elif t == "budget":
        if a.get("unit"):
            o += ["- Target: ${:,.0f}{}, give or take ${:,.0f}. Limits: {}".format(a["target"], " a year" if a["unit"] == "year" else " for the whole project", a["tol"], "; ".join(l["t"] for l in a["limits"]))]
        else:
            o += ["- Target: %g, give or take %g. Limits: %s" % (a["target"], a["tol"], "; ".join(l["t"] for l in a["limits"]))]
    if a.get("why"):
        o += ["", "*Explanation:* " + a["why"]]
    return o + [""]


def lesson(lid, title, paths):
    L = json.load(open(os.path.join(ROOT, "docs/content/en/lessons/%s.json" % lid), encoding="utf8"))
    o = ["## Lesson: %s [%s]" % (title, lid), "", "*For: %s.*" % ", ".join(ROLE[p] for p in paths), ""]
    for s in L["slides"]:
        o += ["### Slide %s. %s: %s [%s %s]" % (s["id"][1:].lstrip("0"), SEC.get(s["sec"], s["sec"]), s["title"], lid, s["id"]), ""]
        if s.get("only"):
            o += ["*%s*" % ONLY[s["only"]], ""]
        if s.get("cap"):
            o += ["**Words on the slide:** " + s["cap"], ""]
        if s.get("points"):
            o += ["**Words on the slide:**", ""] + ["- " + p for p in s["points"]] + [""]
        v = s.get("visual")
        if v and v["type"] not in ("icon", "scene"):
            txt = v["args"][1] if v["type"] == "pic" and len(v["args"]) > 1 else " | ".join(x for x in v["args"] if x)
            o += ["**%s:** %s" % ("Picture" if v["type"] == "pic" else "Diagram (%s)" % v["type"], txt), ""]
        if s.get("table"):
            t = s["table"]
            o += ["**Table:**", "", "| " + " | ".join(t[0]) + " |", "|" + "---|" * len(t[0])] + ["| " + " | ".join(r) + " |" for r in t[1:]] + [""]
        if s.get("nar"):
            o += ["**Narration:**", ""] + [p for p in s["nar"].split("\n") if p.strip()] + [""]
        for i, a in enumerate(s.get("acts", []), 1):
            o += act(a, i)
        for w in s.get("whatif", []):
            o += ["**What if:** %s" % w["q"], "", w["a"], ""]
    return o


def main():
    os.makedirs(OUT, exist_ok=True)
    for f in glob.glob(os.path.join(OUT, "*.md")):
        os.remove(f)
    files = []
    head = ["*Text of the draft CBIO+ course, written out on 25 December 2026 for review. Keep the identifiers in square brackets when you edit.*", ""]
    for m in C["modules"]:
        ls = [l for l in m["lessons"] if l.get("built")]
        if not ls:
            continue
        o = ["# Module %d: %s" % (m["n"], m["title"]), "", "*Level %s%s.*" % (m["level"], ", optional" if m.get("opt") else ""), ""]
        for l in ls:
            o += lesson(l["id"], l["title"], l["paths"])
        if m.get("test"):
            T = json.load(open(os.path.join(ROOT, "docs/content/en/tests/%s.json" % m["test"]), encoding="utf8"))
            o += ["## Unit test: %s [%s]" % (T["title"], T["id"]), ""]
            for i, a in enumerate(T["items"], 1):
                o += act(a, i)
        name = "%02d-%s.md" % (m["n"], re.sub(r"[^a-z0-9]+", "-", m["short"].lower()).strip("-"))
        open(os.path.join(OUT, name), "w", encoding="utf8").write("\n".join(o) + "\n")
        files.append((name, o))
    o = ["# Optional lesson: the values behind CBIO+", ""] + lesson("values", C["values"]["title"], ["M", "N"])
    open(os.path.join(OUT, "90-values.md"), "w", encoding="utf8").write("\n".join(o) + "\n")
    files.append(("90-values.md", o))
    o = ["# Site-visit clips", ""]
    for c in C.get("clips", []):
        o += ["## Clip: %s [%s]" % (c["title"], c["id"]), "", c.get("about", ""), "", "**Narration (shown as subtitles):**", ""] + [s[2] for s in c.get("subs", [])] + [""]
        for i, st in enumerate(c.get("stops", []), 1):
            o += act(st["q"], i)
    open(os.path.join(OUT, "91-clips.md"), "w", encoding="utf8").write("\n".join(o) + "\n")
    files.append(("91-clips.md", o))
    G = json.load(open(os.path.join(ROOT, "docs/content/en/glossary.json"), encoding="utf8"))
    o = ["# Glossary", ""] + ["**%s.** %s" % ((g.get("t") or g.get("term") or list(g.values())[0]), (g.get("d") or g.get("def") or list(g.values())[1])) + "\n" for g in (G if isinstance(G, list) else G.get("terms", []))]
    open(os.path.join(OUT, "92-glossary.md"), "w", encoding="utf8").write("\n".join(o) + "\n")
    files.append(("92-glossary.md", o))
    open(os.path.join(OUT, "ALL.md"), "w", encoding="utf8").write("\n".join(head) + "\n" + "\n".join("\n".join(o) for _, o in files) + "\n")
    tot = 0
    for name, o in files:
        t = "\n".join(o)
        tot += len(t)
        print("%-28s %7d characters %6d words" % (name, len(t), len(t.split())))
    print("ALL.md %d characters" % tot)


if __name__ == "__main__":
    main()
