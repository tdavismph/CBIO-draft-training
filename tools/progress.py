#!/usr/bin/env python3
"""Keep PROGRESS.md up to date.

Usage:
  python3 tools/progress.py set <id> <status> [note]   status: not started|drafted|built|checked|done|in progress
  python3 tools/progress.py render
Status is stored in tools/status.json; PROGRESS.md is generated from it.
"""
import json, os, sys, datetime
sys.path.insert(0, os.path.dirname(__file__))
from course_def import MODULES, LESSONS, STEPS, EXTRAS, UNIT_TESTS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SJ = os.path.join(ROOT, "tools", "status.json")


def load():
    if os.path.exists(SJ):
        return json.load(open(SJ))
    return {}


def render(st):
    out = ["# Progress", "",
           "Updated %s. Statuses: not started, drafted, built, checked. Narration is tracked in the last column." % datetime.date.today().isoformat(),
           "", "Resume rule: read this file and DECISIONS.md, then continue from the first item that is not checked or done.", "",
           "## Steps", "", "| Step | Status | Note |", "|---|---|---|"]
    for sid, title in STEPS:
        s = st.get(sid, {})
        out.append("| %s | %s | %s |" % (title, s.get("status", "not started"), s.get("note", "")))
    out += ["", "## Lessons", ""]
    order = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 13, 14, 17, 18, 19, 20, 11, 12, 15, 16]
    mods = {m[0]: m for m in MODULES}
    for n in order:
        m = mods[n]
        ms = st.get("mod%02d" % n, {})
        out += ["### Module %d: %s (Level %d%s)" % (n, m[2], m[3], ", optional" if m[4] else ""), "",
                "Plan: %s. Job aid: %s. Study guide: %s. Question bank: %s.%s" % (
                    ms.get("plan", "not started"), ms.get("jobaid", "not started"), ms.get("guide", "not started"), ms.get("bank", "not started"),
                    (" Unit test %s: %s." % (m[6], st.get(m[6], {}).get("status", "not started"))) if m[6] else ""), "",
                "| Lesson | Title | Paths | Status | Narration |", "|---|---|---|---|---|"]
        for lid, mod, title, paths, kind in LESSONS:
            if mod != n:
                continue
            s = st.get(lid, {})
            out.append("| %s | %s | %s | %s | %s |" % (lid, title, " ".join(paths), s.get("status", "not started"), s.get("narration", "none")))
        out.append("")
    out += ["## Other pieces", "", "| Piece | Status | Note |", "|---|---|---|"]
    for eid, title in EXTRAS:
        s = st.get(eid, {})
        out.append("| %s | %s | %s |" % (title, s.get("status", "not started"), s.get("note", "")))
    open(os.path.join(ROOT, "PROGRESS.md"), "w").write("\n".join(out) + "\n")


def main():
    st = load()
    a = sys.argv[1:]
    if a and a[0] == "set":
        key, status = a[1], a[2]
        e = st.setdefault(key, {})
        if key.startswith("mod") and ":" in status:
            k, v = status.split(":", 1)
            e[k] = v
        elif status.startswith("narration:"):
            e["narration"] = status.split(":", 1)[1]
        else:
            e["status"] = status
        if len(a) > 3:
            e["note"] = " ".join(a[3:])
        json.dump(st, open(SJ, "w"), indent=1)
    render(st)


if __name__ == "__main__":
    main()
