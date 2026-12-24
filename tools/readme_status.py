#!/usr/bin/env python3
"""Updates the narration block in README.md and the narration column in PROGRESS.md from the audio files present.
Run: python3 tools/readme_status.py   (then tools/done.sh to render PROGRESS.md and commit)"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(os.path.join(ROOT, "docs/content/en/course.json"), encoding="utf8"))
SJ = os.path.join(ROOT, "tools/status.json")
st = json.load(open(SJ, encoding="utf8"))
full, part, none = [], [], []
lessons = [l for m in C["modules"] for l in m["lessons"] if l.get("built")]
if C.get("values"):
    lessons.append(C["values"])
for l in lessons:
    L = json.load(open(os.path.join(ROOT, "docs/content/en/lessons", l["id"] + ".json"), encoding="utf8"))
    want = [s["id"] for s in L["slides"] if s.get("nar")]
    have = [s for s in want if os.path.exists(os.path.join(ROOT, "docs/audio/en", l["id"], s + ".mp3"))]
    tag = "all %d slides" % len(want) if len(have) == len(want) else ("none" if not have else "%d of %d slides" % (len(have), len(want)))
    st.setdefault(l["id"], {})["narration"] = tag
    (full if len(have) == len(want) else part if have else none).append(l["id"])
json.dump(st, open(SJ, "w"), indent=1, ensure_ascii=False)
block = ["<!-- narration:start -->",
         "Recorded narration: **%d of %d lessons**." % (len(full), len(lessons)), "",
         "- With recorded audio: " + (", ".join(full) or "none") + ".",
         "- Partly recorded: " + (", ".join(part) or "none") + ".",
         "- Without recorded audio (the text is shown, and a button reads it with the device's own voice): " + (", ".join(none) or "none") + ".",
         "<!-- narration:end -->"]
p = os.path.join(ROOT, "README.md")
s = open(p, encoding="utf8").read()
s = re.sub(r"<!-- narration:start -->.*?<!-- narration:end -->", "\n".join(block), s, flags=re.S)
open(p, "w", encoding="utf8").write(s)
print("narrated %d, partly %d, none %d" % (len(full), len(part), len(none)))
