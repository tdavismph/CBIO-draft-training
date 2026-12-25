#!/usr/bin/env python3
"""Finds where a passage from the shared review document sits in the course.

  python3 tools/doc_locate.py <module file or ALL> "<text of the changed block>" ["<more text>" ...]
  python3 tools/doc_locate.py 04-staffing "Your funds are $130,000 a year, which pays for ..."

For each text it prints the closest lines of review/course-text/<module file>.md (the text as the course has it now),
with the lesson and slide identifier above each, the kind of line (words on the slide, narration, exercise, answer,
explanation and so on), and the words that differ. A score of 1.00 means the course already has these exact words.
The lesson file to change is content-src/lessons/<lesson id>.txt (tests: content-src/tests/, glossary: content-src/glossary.txt,
clips: content-src/clips-src.json). The review text is written from the built lessons by tools/export_text.py."""
import sys, os, re, glob, difflib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, "review/course-text")


def clean(t):
    t = re.sub(r"[*_`]", "", t)
    t = re.sub(r"^\s*[-+]\s+", "", t)
    t = t.replace("\u201c", '"').replace("\u201d", '"').replace("\u2018", "'").replace("\u2019", "'")
    return re.sub(r"\s+", " ", t).strip()


def load(name):
    files = sorted(f for f in glob.glob(os.path.join(DIR, "*.md")) if os.path.basename(f) != "ALL.md") if name.upper() == "ALL" else [os.path.join(DIR, name if name.endswith(".md") else name + ".md")]
    rows = []
    for f in files:
        lesson = slide = part = ""
        for n, line in enumerate(open(f, encoding="utf8"), 1):
            raw = line.rstrip("\n")
            if not raw.strip():
                continue
            m = re.match(r"^(#+)\s+(.*)$", raw)
            if m:
                ident = re.search(r"\[([^\]]+)\]\s*$", raw)
                if len(m.group(1)) <= 2:
                    lesson, slide, part = (ident.group(1) if ident else m.group(2)), "", ""
                else:
                    slide, part = (ident.group(1) if ident else m.group(2)), ""
            lab = re.match(r"^\*\*([^*]+?)[:.]?\*\*", raw)
            if lab:
                part = lab.group(1)
            rows.append((os.path.basename(f), n, lesson, slide, part, clean(raw)))
    return rows


def words_diff(old, new):
    a, b = old.split(), new.split()
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op != "equal":
            out.append("    course has: [%s]   document has: [%s]" % (" ".join(a[i1:i2]), " ".join(b[j1:j2])))
    return out


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    rows = load(sys.argv[1])
    for text in sys.argv[2:]:
        t = clean(text)
        tw = set(t.lower().split())
        cand = []
        for r in rows:
            rw = set(r[5].lower().split())
            if not rw or len(tw & rw) < max(1, min(len(tw), len(rw)) // 3):
                continue
            cand.append((difflib.SequenceMatcher(None, r[5], t, autojunk=False).ratio(), r))
        cand.sort(key=lambda x: -x[0])
        print("TEXT: %s" % (t[:160] + ("..." if len(t) > 160 else "")))
        if not cand:
            print("  no line of the course text is close to this. It may be new text: read the blocks around it in the document.\n")
            continue
        for score, r in cand[:3]:
            print("  %.2f  %s line %d  [%s]  part: %s" % (score, r[0], r[1], r[3] or r[2], r[4] or "-"))
            print("        %s" % (r[5][:200] + ("..." if len(r[5]) > 200 else "")))
            if score < 1 and score == cand[0][0]:
                print("\n".join(words_diff(r[5], t)))
        print()


if __name__ == "__main__":
    main()
