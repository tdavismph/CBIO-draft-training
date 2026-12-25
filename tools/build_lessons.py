#!/usr/bin/env python3
"""Compile lesson source files (content-src/) into the English language files the player reads (docs/content/en/).

The site needs no build step: the JSON written here is committed. Run after editing a source file:
    python3 tools/build_lessons.py            # everything
    python3 tools/build_lessons.py m01-l1     # one lesson, plus the course file

Source format: see content-src/TEMPLATE.txt and STYLE.md.
"""
import json, os, re, sys, hashlib, html
sys.path.insert(0, os.path.dirname(__file__))
from course_def import MODULES, LESSONS, LEVELS, UNIT_TESTS, EXTRAS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "content-src")
OUT = os.path.join(ROOT, "docs", "content", "en")
SECTIONS = ["intro", "try", "teach", "practice", "whatif", "check", "jobaid", "faith"]
ACT = re.compile(r"^(MCQ|ORDER|MATCH|SORT|CALC|SCEN|ASSIGN|FLIP|POLL|BLANK|BUDGET)(?:\[([^\]]*)\])?:\s*(.*)$")


# budget slider exercises: the inputs a learner may move, and the figures a quality limit may test (see docs/budget.js)
BUDGET_KEYS = {"pop", "years", "hhPerCHV", "commPerCoord", "womenPerCGV", "cgvPerGroup", "groupsPerProm", "careGroups", "kpc", "vitalEvents", "ba", "vhc"}
BUDGET_FIGURES = {"pop", "years", "hhPerCHV", "commPerCoord", "womenPerCGV", "cgvPerGroup", "groupsPerProm", "visits", "chwPerSup", "careGroupsOn", "kpc", "vitalEvents", "ba", "vhc"}
# kinds that the learner marks for herself, or that have more than one right answer: not used in knowledge checks or tests
NOT_IN_CHECK = {"flip", "poll", "budget"}
# How a project keeps its records. The learner chooses on the start screen (the Register unless she says otherwise).
# A slide or an exercise marked "only: register" or "only: paper" is shown to learners of that kind only.
MODES = ("register", "paper")


try:
    SCENE_TEXT = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "content-src/scenes.json"), encoding="utf8"))["scenes"]
except (OSError, ValueError):
    SCENE_TEXT = {}


class SrcError(Exception):
    pass


def parse_activity(kind, comp, head, lines, where):
    cpart, _, ppart = (comp or "").partition("|")
    a = {"type": kind.lower(), "comp": [c.strip() for c in cpart.split(",") if c.strip()], "q": head.strip()}
    if ppart.strip():
        a["paths"] = list(ppart.strip().replace(" ", ""))
    body = [l.rstrip() for l in lines if l.strip()]
    expl = [l[1:].strip() for l in body if l.startswith("!")]
    a["why"] = " ".join(expl)
    body = [l for l in body if not l.startswith("!")]
    # N: lines inside an exercise are the narration that introduces that exercise. It is recorded as its own file
    # (<slide>-q<number of the exercise>.mp3) and played when the learner reaches the exercise.
    # "only: register" or "only: paper" inside an exercise: it is shown only to learners whose project records that way
    for l in [l for l in body if l.startswith("only:")]:
        v = l.split(":", 1)[1].strip()
        if v not in MODES:
            raise SrcError("%s: 'only:' must be one of %s: %s" % (where, ", ".join(MODES), head))
        a["only"] = v
    body = [l for l in body if not l.startswith("only:")]
    qnar = [l[2:].strip() for l in body if l.startswith("N:")]
    if qnar:
        if kind != "MCQ":
            raise SrcError("%s: narration inside an exercise (N:) is only for MCQ: %s" % (where, head))
        a["nar"] = "\n".join(qnar)
        body = [l for l in body if not l.startswith("N:")]
    if kind == "MCQ":
        a["opts"] = []
        for l in body:
            if l[0] in "+-":
                t = l[1:].strip()
                ic = re.match(r"\{(\w+)\}\s*(.*)", t)
                o = {"t": ic.group(2) if ic else t, "ok": l[0] == "+"}
                if ic:
                    o["icon"] = ic.group(1)
                a["opts"].append(o)
            else:
                raise SrcError("%s: MCQ line not understood: %s" % (where, l))
        if sum(o["ok"] for o in a["opts"]) != 1 or len(a["opts"]) < 2:
            raise SrcError("%s: MCQ needs exactly one + option and at least one - option: %s" % (where, head))
    elif kind == "ORDER":
        a["steps"] = [re.sub(r"^\d+[.)]\s*", "", l) for l in body]
        if len(a["steps"]) < 3:
            raise SrcError("%s: ORDER needs 3 or more steps" % where)
    elif kind == "MATCH":
        a["pairs"] = []
        for l in body:
            if "=>" not in l:
                raise SrcError("%s: MATCH line needs '=>': %s" % (where, l))
            x, y = l.split("=>", 1)
            a["pairs"].append([x.strip(), y.strip()])
    elif kind == "SORT":
        cats = [l for l in body if l.startswith("@")]
        if len(cats) != 1:
            raise SrcError("%s: SORT needs one @ line of categories" % where)
        a["cats"] = [c.strip() for c in cats[0][1:].split("|")]
        a["items"] = []
        for l in body:
            if l.startswith("@"):
                continue
            m = re.match(r"^([A-Z]):\s*(.*)$", l)
            if not m:
                raise SrcError("%s: SORT item needs 'A: text': %s" % (where, l))
            idx = ord(m.group(1)) - 65
            if idx >= len(a["cats"]):
                raise SrcError("%s: SORT item category out of range: %s" % (where, l))
            a["items"].append([m.group(2).strip(), idx])
    elif kind == "CALC":
        a["fields"] = []
        for l in body:
            m = re.match(r"^\?\s*(.*?)\s*=\s*(-?[\d.,]+)\s*(?:~\s*([\d.]+))?\s*(?:\|\s*(.*))?$", l)
            if not m:
                raise SrcError("%s: CALC field needs '? label = number ~ tolerance | unit': %s" % (where, l))
            a["fields"].append({"label": m.group(1), "ans": float(m.group(2).replace(",", "")), "tol": float(m.group(3) or 0), "unit": (m.group(4) or "").strip()})
        if not a["fields"]:
            raise SrcError("%s: CALC needs at least one field" % where)
    elif kind == "SCEN":
        nodes, cur = {}, None
        for l in body:
            m = re.match(r"^#\s*(\w+)\s*(?:\((good|bad)\))?\s*:\s*(.*)$", l)
            if m:
                parts = [p.strip() for p in m.group(3).split("::")]
                cur = {"id": m.group(1)}
                if m.group(2):
                    cur["end"] = m.group(2)
                    cur["title"] = parts[0]
                    cur["text"] = parts[1] if len(parts) > 1 else ""
                else:
                    cur["ctx"] = parts[0]
                    cur["who"] = parts[1] if len(parts) > 1 else ""
                    cur["say"] = parts[2] if len(parts) > 2 else ""
                    cur["ch"] = []
                nodes[cur["id"]] = cur
            elif l.startswith(">") and cur is not None and "ch" in cur:
                m2 = re.match(r"^>\s*(.*?)\s*->\s*(\w+)\s*$", l)
                if not m2:
                    raise SrcError("%s: SCEN choice needs '> text -> node': %s" % (where, l))
                cur["ch"].append([m2.group(1), m2.group(2)])
            else:
                raise SrcError("%s: SCEN line not understood: %s" % (where, l))
        if "start" not in nodes:
            raise SrcError("%s: SCEN needs a node called start" % where)
        for n in nodes.values():
            for c in n.get("ch", []):
                if c[1] not in nodes:
                    raise SrcError("%s: SCEN choice points to missing node %s" % (where, c[1]))
        if not any(n.get("end") == "good" for n in nodes.values()):
            raise SrcError("%s: SCEN needs a (good) ending" % where)
        a["nodes"] = nodes
    elif kind == "ASSIGN":
        a["model"] = " ".join(l[1:].strip() for l in body if l.startswith("="))
        a["rubric"] = [l[1:].strip() for l in body if l.startswith("-")]
        mm = [l for l in body if l.startswith("min:")]
        a["min"] = int(mm[0].split(":")[1]) if mm else 25
        if not a["model"] or not a["rubric"]:
            raise SrcError("%s: ASSIGN needs a model answer (=) and rubric lines (-)" % where)
    elif kind == "FLIP":
        a["cards"] = []
        for l in body:
            p = [x.strip() for x in l.split("=>")]
            if len(p) < 2:
                raise SrcError("%s: FLIP line needs 'question => answer => note': %s" % (where, l))
            a["cards"].append(p + [""] * (3 - len(p)))
    elif kind == "POLL":
        a["levels"] = [l[1:].strip().split("=>")[0].strip() for l in body if l.startswith("-")]
        a["tips"] = [(l.split("=>", 1)[1].strip() if "=>" in l else "") for l in body if l.startswith("-")]
        if len(a["levels"]) < 3:
            raise SrcError("%s: POLL needs 3 or more levels" % where)
    elif kind == "BLANK":
        # ? A sentence with ___ where the learner types. = answer / another accepted answer :: why
        a["fields"] = []
        for l in body:
            m = re.match(r"^\?\s*(.*?)_{3,}(.*?)\s*=\s*(.*?)(?:\s*::\s*(.*))?$", l)
            if not m:
                raise SrcError("%s: BLANK line needs '? text ___ text = answer / other answer :: why': %s" % (where, l))
            ans = [x.strip() for x in m.group(3).split(" / ") if x.strip()]
            if not ans:
                raise SrcError("%s: BLANK line has no answer: %s" % (where, l))
            a["fields"].append({"pre": m.group(1).rstrip() , "post": m.group(2).strip(), "ans": ans, "why": (m.group(4) or "").strip()})
        if not a["fields"]:
            raise SrcError("%s: BLANK needs at least one sentence" % where)
    elif kind == "BUDGET":
        # target: 80 ~ 3 | unit: year or total (cost shown in dollars; without it, as a number where the example project is 100) | start: pop=36000 | slider: key min max step | toggle: key | limit: key <= 15 :: text | model: key=value ...
        kv = lambda t: {x.split("=")[0]: float(x.split("=")[1]) for x in t.split()}
        a.update({"start": {}, "controls": [], "limits": [], "model": {}})
        for l in body:
            k, _, v = l.partition(":")
            k, v = k.strip(), v.strip()
            try:
                if k == "target":
                    t, _, tol = v.partition("~")
                    a["target"], a["tol"] = float(t), float(tol or 3)
                elif k == "unit":
                    if v not in ("year", "total"):
                        raise ValueError
                    a["unit"] = v
                elif k == "start":
                    a["start"] = kv(v)
                elif k == "model":
                    a["model"] = kv(v)
                elif k == "slider":
                    key, lo, hi, st = v.split()
                    a["controls"].append({"k": key, "min": float(lo), "max": float(hi), "step": float(st)})
                elif k == "toggle":
                    a["controls"].append({"k": v, "toggle": True})
                elif k == "limit":
                    m = re.match(r"^(\w+)\s*(<=|>=|=)\s*([\d.]+)\s*::\s*(.+)$", v)
                    a["limits"].append({"k": m.group(1), "op": m.group(2), "v": float(m.group(3)), "t": m.group(4).strip()})
                else:
                    raise ValueError
            except (ValueError, AttributeError, IndexError):
                raise SrcError("%s: BUDGET line not understood: %s" % (where, l))
        for c in a["controls"]:
            if c["k"] not in BUDGET_KEYS:
                raise SrcError("%s: BUDGET control %s is not known" % (where, c["k"]))
        for lm in a["limits"]:
            if lm["k"] not in BUDGET_FIGURES:
                raise SrcError("%s: BUDGET limit on %s is not known" % (where, lm["k"]))
        if "target" not in a or not a["controls"] or not a["model"] or not a["why"]:
            raise SrcError("%s: BUDGET needs target, at least one slider or toggle, a model plan and an explanation" % where)
    return a


def read_order(nar, opts):
    """The order in which a narration reads the answers ("The first answer is: ... The second answer is: ..."), as a list
    of option numbers, or None when the narration does not read every answer once. An answer whose words differ a
    little from the narration is still matched to the passage closest to it."""
    import difflib
    t = re.sub(r"[^a-z0-9]+", " ", nar.lower()).strip()
    segs = [s.strip() for s in re.split(r"\bthe (?:first|second|third|fourth|fifth) answer is\b", t)[1:]]
    if len(segs) != len(opts):
        return None
    texts = [re.sub(r"[^a-z0-9]+", " ", o["t"].lower()).strip() for o in opts]
    order = []
    for sg in segs:
        best = sorted(((difflib.SequenceMatcher(None, sg, x, autojunk=False).ratio(), i) for i, x in enumerate(texts) if i not in order), reverse=True)
        if not best or best[0][0] < 0.5 or (len(best) > 1 and best[0][0] - best[1][0] < 0.1):
            return None
        order.append(best[0][1])
    return order


def parse_lesson(path):
    lid = os.path.basename(path)[:-4]
    raw = open(path, encoding="utf8").read().split("\n")
    L = {"id": lid, "comps": [], "sources": [], "unverified": [], "slides": []}
    i = 0
    while i < len(raw) and not raw[i].startswith("=="):
        l = raw[i].strip()
        i += 1
        if not l or l.startswith("//"):
            continue
        m = re.match(r"^(\w+):\s*(.*)$", l)
        if not m:
            raise SrcError("%s: header line not understood: %s" % (lid, l))
        k, v = m.group(1), m.group(2)
        if k == "comps":
            L["comps"] = [c.strip() for c in v.split(",") if c.strip()]
        elif k == "source":
            L["sources"].append(v)
        elif k == "unverified":
            L["unverified"].append(v)
        elif k in ("title", "draw", "minutes"):
            L[k] = v
        elif k == "id":
            if v != lid:
                raise SrcError("%s: id in file is %s" % (lid, v))
        else:
            raise SrcError("%s: unknown header key %s" % (lid, k))
    slide, mode, buf, act = None, None, [], None
    n = 0

    def flush():
        nonlocal mode, buf, act
        if slide is None:
            return
        if mode == "N":
            slide["nar"] = (slide.get("nar", "") + "\n" + "\n".join(buf)).strip()
        elif mode == "C":
            slide["cap"] = " ".join(b.strip() for b in buf).strip()
        elif mode == "act":
            slide["acts"].append(parse_activity(act[0], act[1], act[2], buf, "%s %s" % (lid, slide["id"])))
        mode, buf, act = None, [], None

    while i < len(raw):
        l = raw[i]
        i += 1
        if l.startswith("=="):
            flush()
            m = re.match(r"^==\s*(\w+)\s*\|\s*(.*)$", l)
            if not m or m.group(1) not in SECTIONS:
                raise SrcError("%s: slide header not understood: %s" % (lid, l))
            n += 1
            slide = {"id": "s%02d" % n, "sec": m.group(1), "title": m.group(2).strip(), "points": [], "acts": [], "whatif": []}
            L["slides"].append(slide)
            continue
        if slide is None:
            continue
        s = l.strip()
        if s.startswith("//"):
            continue
        am = ACT.match(s)
        if am:
            flush()
            mode, act, buf = "act", (am.group(1), am.group(2) or "", am.group(3)), []
            continue
        if mode == "act":
            if s == "":
                flush()
            else:
                buf.append(s)
            continue
        if s.startswith("N:"):
            flush()
            mode, buf = "N", [s[2:].strip()]
        elif s.startswith("C:"):
            flush()
            mode, buf = "C", [s[2:].strip()]
        elif s.startswith("* "):
            flush()
            slide["points"].append(s[2:].strip())
        elif s.startswith("V:"):
            flush()
            p = [x.strip() for x in s[2:].split("|")]
            slide["visual"] = {"type": p[0], "args": p[1:]}
        elif s.startswith("W:"):
            flush()
            p = s[2:].split("||")
            if len(p) != 2:
                raise SrcError("%s %s: W: needs 'question || answer'" % (lid, slide["id"]))
            slide["whatif"].append({"q": p[0].strip(), "a": p[1].strip()})
        elif s.startswith("|"):
            flush()
            slide.setdefault("table", []).append([c.strip() for c in s.strip("|").split("|")])
        elif s.startswith("LINK:"):
            flush()
            lab, url = [x.strip() for x in s[5:].split("|", 1)]
            slide.setdefault("links", []).append({"t": lab, "u": url})
        elif s.startswith("draw:"):
            flush()
            slide["draw"] = int(s.split(":")[1])
        elif s.startswith("only:"):
            flush()
            v = s.split(":", 1)[1].strip()
            if v not in MODES:
                raise SrcError("%s %s: 'only:' must be one of %s" % (lid, slide["id"], ", ".join(MODES)))
            slide["only"] = v
        elif s.startswith("id:"):
            # A slide written as the other version of the slide before it takes that slide's number and a letter (s04r, s04p).
            # It does not use up a number, so the slides after it, and their recordings, keep theirs.
            flush()
            v = s.split(":", 1)[1].strip()
            if not re.match(r"^s\d\d[a-z]$", v) or slide["points"] or slide["acts"] or "nar" in slide:
                raise SrcError("%s: 'id:' must come straight after the slide header and look like s04r: %s" % (lid, v))
            slide["id"] = v
            n -= 1
        elif mode in ("N", "C"):
            buf.append(s)
        elif s:
            raise SrcError("%s %s: line not understood: %s" % (lid, slide["id"], s[:80]))
    flush()
    for sl in L["slides"]:
        if "nar" not in sl and sl["sec"] not in ("jobaid",):
            raise SrcError("%s %s: slide has no narration (N:)" % (lid, sl["id"]))
        sl["nar"] = re.sub(r"\n{2,}", "\n\n", sl.get("nar", "")).strip()
        for a_ in sl["acts"]:
            if a_["type"] in NOT_IN_CHECK and (sl["sec"] == "check" or lid.startswith("ut")):
                raise SrcError("%s %s: %s is not allowed in a knowledge check or a test" % (lid, sl["id"], a_["type"].upper()))
        for k in ("points", "acts", "whatif"):
            if not sl[k]:
                del sl[k]
    # Where the narration reads the answers aloud in a set order ("The first answer is: ..."), show them in that order.
    def _n(t):
        return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()
    for sl in L["slides"]:
        nar = _n(sl.get("nar", ""))
        first = True
        for a_ in sl.get("acts", []):
            if a_.get("type") != "mcq":
                continue
            if a_.get("nar"):  # the exercise has its own narration: the order is the order in which that narration reads the answers
                order = read_order(a_["nar"], a_["opts"])
                if order:
                    a_["fixed"] = order
                continue
            if "answer is" not in nar:
                continue
            pos = [nar.find(_n(o_["t"])) for o_ in a_["opts"]]
            if all(p_ >= 0 for p_ in pos) and len(set(pos)) == len(pos):
                a_["fixed"] = sorted(range(len(pos)), key=lambda k: pos[k])
            elif first:  # an answer was reworded after the narration was written: keep the order the voice reads (qa/check_items.py reports it)
                order = read_order(sl.get("nar", ""), a_["opts"])
                if order:
                    a_["fixed"] = order
            first = False
    ids_ = [sl["id"] for sl in L["slides"]]
    if len(set(ids_)) != len(ids_):
        raise SrcError("%s: two slides have the same identifier" % lid)
    for sl in L["slides"]:
        if sl["sec"] == "check" and sl.get("acts"):
            for md in MODES:
                have = sum(1 for a_ in sl["acts"] if a_.get("only") in (None, md))
                if have < sl.get("draw", 4):
                    raise SrcError("%s %s: only %d questions for learners who use %s, and the check draws %d" % (lid, sl["id"], have, md, sl.get("draw", 4)))
    seen = set()
    for sl in L["slides"]:
        for a_ in sl.get("acts", []):
            if a_["q"] in seen:
                raise SrcError("%s %s: two exercises in this lesson have the same heading: %s" % (lid, sl["id"], a_["q"]))
            seen.add(a_["q"])
    # the opening scene of the lesson, when its picture has been made (tools/build_scenes.py)
    if L["slides"] and os.path.exists(os.path.join(ROOT, "docs/img/scenes", lid + ".jpg")):
        L["slides"][0]["visual"] = {"type": "pic", "args": ["img/scenes/%s.jpg" % lid, SCENE_TEXT.get(lid, "")]}
    for sl in L["slides"]:
        v = sl.get("visual")
        if v and v["type"] == "pic" and not os.path.exists(os.path.join(ROOT, "docs", v["args"][0])):
            raise SrcError("%s %s: picture not found: %s" % (lid, sl["id"], v["args"][0]))
    return L


def strip_text(t):
    return re.sub(r"\s+", " ", t).strip()


def md_to_html(md):
    """Small markdown subset: #, ##, ###, lists, tables, paragraphs, **bold**, checkboxes."""
    out, i, lines = [], 0, md.split("\n")

    def inl(t):
        t = html.escape(t, quote=False)
        t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
        t = t.replace("[ ]", '<span class="box"></span>')
        return t
    while i < len(lines):
        l = lines[i]
        if not l.strip():
            i += 1
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", l)
        if m:
            out.append("<h%d>%s</h%d>" % (len(m.group(1)), inl(m.group(2)), len(m.group(1))))
            i += 1
        elif l.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                if not re.match(r"^\|[\s:|-]+\|$", lines[i]):
                    rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            h = "<table><thead><tr>" + "".join("<th>%s</th>" % inl(c) for c in rows[0]) + "</tr></thead><tbody>"
            for r in rows[1:]:
                h += "<tr>" + "".join("<td>%s</td>" % inl(c) for c in r) + "</tr>"
            out.append(h + "</tbody></table>")
        elif re.match(r"^(\d+\.|-)\s+", l):
            tag = "ol" if re.match(r"^\d+\.", l) else "ul"
            items = []
            while i < len(lines) and re.match(r"^(\d+\.|-)\s+", lines[i]):
                items.append("<li>%s</li>" % inl(re.sub(r"^(\d+\.|-)\s+", "", lines[i])))
                i += 1
            out.append("<%s>%s</%s>" % (tag, "".join(items), tag))
        elif l.strip() == "---":
            out.append('<div class="pagebreak"></div>')
            i += 1
        else:
            p = []
            while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||\d+\.\s|-\s|---$)", lines[i]):
                p.append(lines[i].strip())
                i += 1
            out.append("<p>%s</p>" % inl(" ".join(p)))
    return "\n".join(out)


PRINT_TMPL = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title><link rel="stylesheet" href="print.css"></head><body><header class="ph"><img class="logo" src="../img/logo-cbioigh.png" alt="CBIO Initiatives for Global Health"><div class="pt">CBIO+ course, draft. %s</div><img class="logo" src="../img/logo-igha.png" alt="Impact Global Health Alliance"></header><main>%s</main><footer class="pf">Draft for review. Not for distribution. <a href="../index.html">Back to the course</a> <button onclick="window.print()">Print</button></footer></body></html>"""


def build_print():
    src = os.path.join(SRC, "print")
    out = os.path.join(ROOT, "docs", "print")
    os.makedirs(out, exist_ok=True)
    idx = []
    if not os.path.isdir(src):
        return idx
    for f in sorted(os.listdir(src)):
        if not f.endswith(".md"):
            continue
        md = open(os.path.join(src, f), encoding="utf8").read()
        title = re.search(r"^#\s+(.*)$", md, re.M).group(1)
        kind = f[:-3].split("-")[0]
        open(os.path.join(out, f[:-3] + ".html"), "w", encoding="utf8").write(PRINT_TMPL % (html.escape(title), html.escape(title), md_to_html(md)))
        idx.append({"file": f[:-3] + ".html", "title": title, "kind": kind})
    return idx


def main():
    only = sys.argv[1:]
    os.makedirs(os.path.join(OUT, "lessons"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "bank"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "tests"), exist_ok=True)
    meta = {l[0]: l for l in LESSONS}
    built, errors = {}, []
    ldir = os.path.join(SRC, "lessons")
    for f in sorted(os.listdir(ldir)) if os.path.isdir(ldir) else []:
        if not f.endswith(".txt"):
            continue
        lid = f[:-4]
        if lid not in meta and lid != "values":
            errors.append("unknown lesson file " + f)
            continue
        try:
            L = parse_lesson(os.path.join(ldir, f))
        except SrcError as e:
            errors.append(str(e))
            continue
        if lid in meta:
            _, mod, title, paths, kind = meta[lid]
        else:
            mod, title, paths, kind = 1, "Optional lesson: the values behind CBIO+", "MN", "std"
        L.update({"module": mod, "title": L.get("title", title), "paths": list(paths), "kind": kind})
        words = sum(len(strip_text(s.get("nar", "")).split()) for s in L["slides"] if s.get("only") != "paper")
        L["words"] = words
        built[lid] = L
        if not only or lid in only:
            json.dump(L, open(os.path.join(OUT, "lessons", lid + ".json"), "w", encoding="utf8"), ensure_ascii=False, indent=0)
    # unit tests
    tests = {}
    tdir = os.path.join(SRC, "tests")
    for f in sorted(os.listdir(tdir)) if os.path.isdir(tdir) else []:
        if not f.endswith(".txt"):
            continue
        try:
            T = parse_lesson(os.path.join(tdir, f))
        except SrcError as e:
            errors.append(str(e))
            continue
        tid = f[:-4]
        items = [a for s in T["slides"] for a in s.get("acts", [])]
        tests[tid] = {"id": tid, "title": UNIT_TESTS.get(tid, (T.get("title", tid),))[0], "draw": int(T.get("draw", 8)), "items": items, "intro": T["slides"][0].get("nar", "") if T["slides"] else ""}
        json.dump(tests[tid], open(os.path.join(OUT, "tests", tid + ".json"), "w", encoding="utf8"), ensure_ascii=False, indent=0)
    # module banks (for reviewers) and bank index for the final assessment
    bank = {}
    for lid, L in built.items():
        for s in L["slides"]:
            if s["sec"] == "check":
                for a in s.get("acts", []):
                    bank.setdefault(L["module"], []).append(dict(a, lesson=lid, paths=L["paths"]))
    for mod, items in bank.items():
        json.dump(items, open(os.path.join(OUT, "bank", "m%02d.json" % mod), "w", encoding="utf8"), ensure_ascii=False, indent=0)
    # glossary
    gpath = os.path.join(SRC, "glossary.txt")
    if os.path.exists(gpath):
        G = []
        for l in open(gpath, encoding="utf8"):
            if "::" in l and not l.startswith("//"):
                t, d = l.split("::", 1)
                G.append({"term": t.strip(), "def": d.strip()})
        G.sort(key=lambda g: g["term"].lower())
        json.dump(G, open(os.path.join(OUT, "glossary.json"), "w", encoding="utf8"), ensure_ascii=False, indent=0)
        os.makedirs(os.path.join(ROOT, "content"), exist_ok=True)
        json.dump(G, open(os.path.join(ROOT, "content", "glossary.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
    prints = build_print()
    # course file
    audio_dir = os.path.join(ROOT, "docs", "audio", "en")
    course = {"levels": LEVELS, "modules": [], "tests": {k: {"title": v[0], "modules": v[1], "built": k in tests} for k, v in UNIT_TESTS.items()}, "print": prints,
              "ui": json.load(open(os.path.join(SRC, "ui.json"), encoding="utf8")) if os.path.exists(os.path.join(SRC, "ui.json")) else {}}
    for num, title, short, level, opt, paths, ut in MODULES:
        m = {"n": num, "title": title, "short": short, "level": level, "opt": opt, "paths": list(paths), "test": ut, "lessons": []}
        for lid, mod, lt, lp, kind in LESSONS:
            if mod != num:
                continue
            b = built.get(lid)
            e = {"id": lid, "title": lt, "paths": list(lp), "kind": kind, "built": bool(b)}
            if b:
                e["slides"] = sum(1 for s_ in b["slides"] if s_.get("only") != "paper")
                e["words"] = b["words"]
                ad = os.path.join(audio_dir, lid)
                e["audio"] = sorted(x[:-4] for x in os.listdir(ad) if x.endswith(".mp3")) if os.path.isdir(ad) else []
                e["bankModule"] = mod
            m["lessons"].append(e)
        course["modules"].append(m)
    if "values" in built:
        ad = os.path.join(audio_dir, "values")
        course["values"] = {"id": "values", "title": built["values"]["title"], "built": True, "slides": len(built["values"]["slides"]),
                            "audio": sorted(x[:-4] for x in os.listdir(ad) if x.endswith(".mp3")) if os.path.isdir(ad) else [],
                            "pics": sorted({sl["visual"]["args"][0] for sl in built[lid]["slides"] if sl.get("visual", {}).get("type") == "pic"}) if lid in built else []}
    ck = os.path.join(SRC, "checklists.json")
    if os.path.exists(ck):
        course["checklists"] = json.load(open(ck, encoding="utf8"))
    clips = os.path.join(SRC, "clips.json")
    if os.path.exists(clips):
        course["clips"] = json.load(open(clips, encoding="utf8"))
    ver = hashlib.sha1(json.dumps(course, sort_keys=True).encode()).hexdigest()[:10]
    regp = os.path.join(SRC, "register.json")
    if os.path.exists(regp):
        course["register"] = json.load(open(regp, encoding="utf8"))
    course["version"] = ver
    json.dump(course, open(os.path.join(OUT, "course.json"), "w", encoding="utf8"), ensure_ascii=False, indent=0)
    # offline file list for the CHW path
    files = ["./", "index.html", "app.css", "app.js", "budget.js", "img/logo-cbioigh.png", "img/logo-igha.png", "img/logo-cbioigh.jpg", "img/logo-igha.jpg", "content/en/course.json", "content/en/glossary.json"]
    for lid, mod, lt, lp, kind in LESSONS:
        if kind == "chw" and lid in built:
            files.append("content/en/lessons/%s.json" % lid)
            files += sorted({sl["visual"]["args"][0] for sl in built[lid]["slides"] if sl.get("visual", {}).get("type") == "pic"})
            ad = os.path.join(audio_dir, lid)
            if os.path.isdir(ad):
                files += ["audio/en/%s/%s" % (lid, x) for x in sorted(os.listdir(ad)) if x.endswith(".mp3")]
    json.dump({"version": ver, "files": files}, open(os.path.join(ROOT, "docs", "offline-chw.json"), "w"), indent=0)
    print("built %d lessons, %d tests, %d print pages; course version %s" % (len(built), len(tests), len(prints), ver))
    for e in errors:
        print("ERROR:", e)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
