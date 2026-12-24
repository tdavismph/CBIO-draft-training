#!/usr/bin/env python3
"""Turns multiple-choice items of a lesson's knowledge check into other kinds of exercise, and adds exercises to practice slides.

Usage: python3 tools/convert_items.py spec.txt [--dry]
The numbers are those printed by qa/conv_list.py (the multiple-choice items of the knowledge check, in order, before any change).

Spec lines:
  @ m04-l2                                  the lesson that the next lines change
  B 3: No more than ___ households. = 15    item 3 becomes fill in the blank. The question stays as the heading; the explanation is kept.
  B 3: New heading? || It is ___. = word    the same, with a new heading in place of the question
  ? A second sentence with ___ . = answer   (optional) more blanks in the same item
  M 2,5: Match each role to its work.       item 2 becomes matching pairs with this heading; item 5 is removed (its fact is in the pairs)
  left => right                             the pairs (two or more)
  ! Explanation shown when all are matched  (optional)
  + s12 FLIP[4.1]: Heading                  adds an exercise, written in the lesson language, to the end of slide s12
  question => answer => note                its lines, as in STYLE.md
  X 4                                       removes item 4
"""
import re, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ACT = re.compile(r"^(MCQ|ORDER|MATCH|SORT|CALC|SCEN|ASSIGN|FLIP|POLL|BLANK|BUDGET)(?:\[([^\]]*)\])?:\s*(.*)$")


def blocks(lines):
    """Slides as (start, end) line ranges, and activity blocks as dicts."""
    slides, acts, cur = [], [], None
    n = 0
    for i, l in enumerate(lines):
        if l.startswith("=="):
            n += 1
            if slides:
                slides[-1]["end"] = i
            m = re.match(r"^==\s*(\w+)", l)
            slides.append({"id": "s%02d" % n, "sec": m.group(1), "start": i, "end": len(lines)})
            cur = None
            continue
        if not slides:
            continue
        m = ACT.match(l.strip())
        if m:
            cur = {"kind": m.group(1), "tag": m.group(2) or "", "q": m.group(3), "start": i, "end": i + 1, "slide": slides[-1]}
            acts.append(cur)
        elif cur is not None:
            if l.strip() == "" or re.match(r"^(N|V|C|W):|^\* |^\|", l):
                cur = None
            else:
                cur["end"] = i + 1
    return slides, acts


def apply(lid, ops, dry):
    path = os.path.join(ROOT, "content-src/lessons/%s.txt" % lid)
    lines = open(path, encoding="utf8").read().split("\n")
    slides, acts = blocks(lines)
    mcq = [a for a in acts if a["slide"]["sec"] == "check" and a["kind"] == "MCQ"]
    edits = []  # (start, end, new lines)
    used = set()

    def item(n):
        if n < 1 or n > len(mcq):
            sys.exit("%s: there is no check item %d (the lesson has %d)" % (lid, n, len(mcq)))
        if n in used:
            sys.exit("%s: check item %d is changed twice" % (lid, n))
        used.add(n)
        return mcq[n - 1]

    for op in ops:
        k = op["k"]
        if k == "B":
            a = item(op["n"])
            why = [l for l in lines[a["start"]:a["end"]] if l.startswith("!")]
            head = a["q"]
            if " || " in op["fields"][0]:
                head, op["fields"][0] = [x.strip() for x in op["fields"][0].split(" || ", 1)]
            new = ["BLANK[%s]: %s" % (a["tag"], head)] + ["? " + f for f in op["fields"]] + why
            edits.append((a["start"], a["end"], new))
        elif k == "M":
            a = item(op["n"][0])
            if len(op["body"]) < 2:
                sys.exit("%s: a match needs two or more pairs: %s" % (lid, op["head"]))
            edits.append((a["start"], a["end"], ["MATCH[%s]: %s" % (a["tag"], op["head"])] + op["body"]))
            for n in op["n"][1:]:
                b = item(n)
                end = b["end"] + (1 if b["end"] < len(lines) and lines[b["end"]].strip() == "" else 0)
                edits.append((b["start"], end, []))
        elif k == "X":
            b = item(op["n"])
            end = b["end"] + (1 if b["end"] < len(lines) and lines[b["end"]].strip() == "" else 0)
            edits.append((b["start"], end, []))
        elif k == "+":
            s = [x for x in slides if x["id"] == op["slide"]]
            if not s:
                sys.exit("%s: no slide %s" % (lid, op["slide"]))
            end = s[0]["end"]
            while end > s[0]["start"] + 1 and lines[end - 1].strip() == "":
                end -= 1
            edits.append((end, end, [op["head"]] + op["body"]))
    # from the end of the file backwards; two additions at the same place keep the order of the spec
    for st, en, new in [e for _, e in sorted(enumerate(edits), key=lambda x: (x[1][0], x[1][1], x[0]), reverse=True)]:
        lines[st:en] = new
    if not dry:
        open(path, "w", encoding="utf8").write("\n".join(lines))
    return len(ops)


def main():
    spec = [a for a in sys.argv[1:] if not a.startswith("--")][0]
    dry = "--dry" in sys.argv
    lessons, cur, op = {}, None, None
    for raw in open(spec, encoding="utf8").read().split("\n"):
        l = raw.rstrip()
        if not l.strip() or l.startswith("//"):
            op = None if not l.strip() else op
            continue
        if l.startswith("@"):
            cur = l[1:].strip()
            lessons[cur] = []
            op = None
            continue
        m = re.match(r"^B (\d+):\s*(.*)$", l)
        if m:
            op = {"k": "B", "n": int(m.group(1)), "fields": [m.group(2)]}
            lessons[cur].append(op)
            continue
        m = re.match(r"^M ([\d,]+):\s*(.*)$", l)
        if m:
            op = {"k": "M", "n": [int(x) for x in m.group(1).split(",")], "head": m.group(2), "body": []}
            lessons[cur].append(op)
            continue
        m = re.match(r"^X (\d+)\s*$", l)
        if m:
            lessons[cur].append({"k": "X", "n": int(m.group(1))})
            op = None
            continue
        m = re.match(r"^\+ (s\d+) (.*)$", l)
        if m:
            if not ACT.match(m.group(2)):
                sys.exit("%s: not an exercise heading: %s" % (cur, l))
            op = {"k": "+", "slide": m.group(1), "head": m.group(2), "body": []}
            lessons[cur].append(op)
            continue
        if op is None:
            sys.exit("%s: line not understood: %s" % (cur, l))
        if op["k"] == "B":
            if not l.startswith("?"):
                sys.exit("%s: line not understood: %s" % (cur, l))
            op["fields"].append(l[1:].strip())
        else:
            op["body"].append(l)
    tot = 0
    for lid, ops in lessons.items():
        tot += apply(lid, ops, dry)
    print("%d changes in %d lessons%s" % (tot, len(lessons), " (dry run)" if dry else ""))


if __name__ == "__main__":
    main()
