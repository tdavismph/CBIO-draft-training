#!/usr/bin/env python3
"""Write sources/library-index.md from sources/library.json and sources/read-status.json."""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(ROOT, "sources/library.json")))
RS = json.load(open(os.path.join(ROOT, "sources/read-status.json")))
RULES = [  # (regex on title+section, modules)
    (r"casa|comadrona|birthing|matern", "16"),
    (r"care.?group|CG |tubaramure|mother-to-mother|nurturing", "15"),
    (r"care.?group.*(manual|guide|difference|reference|policy)|TOPS", "15, 4"),
    (r"verbal autopsy|muerte|death regist|DeathRegister|MAP|mortality assess", "13, 18"),
    (r"census|censo|mapping|población", "7"),
    (r"birth regist|BirthRegister|pregnan|embarazad|vital", "13"),
    (r"quality|QUAL|QUA~|checklist|supervis", "17"),
    (r"report|monthly|annual", "18"),
    (r"CBIO Manual|People's Manual|Part[1-6]-28 Aug|trainer", "1, 3, 6, 7, 9, 13, 14, 17, 18"),
    (r"evaluation|effectiveness|mortality impact|montero|lives saved|KIKOP|mortality trends|supplement|guatemala.*2023|-2023|Liberia|Haiti|Bolivia", "2"),
    (r"expert ?panel|1993|1999|SS&M|description|chapter|working paper|CBPHC|primary health care|history", "1, 2, 3"),
    (r"contact form|behavio|case management|malnutrition|immuniz|micronutr|morbid|health education", "14"),
    (r"acuerdo|actores|planificaci", "6, 9"),
    (r"barrier|determinant", "11"),
    (r"positive devian|hearth", "12"),
    (r"KPC|rapid catch|LQAS", "10"),
]
def mods(o):
    t = o["title"] + " " + o["section"]
    s = set()
    for rx, m in RULES:
        if re.search(rx, t, re.I):
            s.update(x.strip() for x in m.split(","))
    if not s:
        s = {"2"} if o["category"] in ("CBIO Evaluations", "Research & Related Programs") else set()
    return ", ".join(sorted(s, key=int)) or "none assigned"
def status(o):
    if o["type"] in ("MP4", "MP3", "YOUTUBE"):
        return "cannot read (video or audio)"
    k = o.get("gid") or o["url"]
    return RS.get(k, "not read")
out = ["# Source index", "",
       "Every item in the CBIO Library (cbioinitiativesforglobalhealth.org/library.html), followed by the project documents.",
       "", "How to read the Read column:", "",
       "- **read in full**: the whole text was read while drafting.",
       "- **saved; read in part**: the full text was saved in the build workspace and the passages a lesson needed were read. Other passages were not read.",
       "- **opened**: opened once to test access.",
       "- **not read**: not opened in this run.",
       "- **cannot read**: video or audio, which this run had no way to transcribe.",
       "", "The Modules column is assigned by keyword from the title and section and has not been checked item by item.", ""]
order = ["CBIO+", "Training Materials", "Foundational Documents", "CBIO Evaluations", "Research & Related Programs", "Related Literature", "CBIO and PHC Training Videos"]
for c in order:
    xs = [o for o in L if o["category"] == c]
    out += ["## %s (%d items)" % (c, len(xs)), "", "| Title | Section | Type | Read | Modules | URL |", "|---|---|---|---|---|---|"]
    for o in xs:
        out.append("| %s | %s | %s | %s | %s | %s |" % (o["title"].replace("|", "/"), o["section"].replace("|", "/"), o["type"], status(o), mods(o), o["url"]))
    out.append("")
out += open(os.path.join(ROOT, "sources/project-documents.md")).read().split("\n")
open(os.path.join(ROOT, "sources/library-index.md"), "w").write("\n".join(out) + "\n")
print("items", len(L))
