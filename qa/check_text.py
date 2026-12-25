#!/usr/bin/env python3
"""Text checks on every built lesson, test and printable page.

- reading level (Flesch-Kincaid grade) of the narration, against the target for the lesson type
- no costs in money, no em dash, no mention of the Home Visit Register
- every lesson has source notes
Writes qa/text-check.md. Exit code 1 if any check fails.
Targets: manager and nurse lessons at or below grade 9.0 (written for about grade 8);
CHW lessons at or below grade 5.5 (written for grade 4 to 5).
"""
import json, os, re, sys, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TARGET = {"std": 9.0, "data": 9.0, "chw": 5.5}
MONEY = re.compile(r"[$€£]|\bUSD\b|\bdollars?\b|\bshillings?\b|\bcedis?\b|\bKES\b|\bGHS\b", re.I)
ALLOW_MONEY = set()  # no lesson may state amounts of money, Module 5 included. The one exception is a budget slider exercise (see below)


def syllables(w):
    w = re.sub(r"[^a-z]", "", w.lower())
    if not w:
        return 0
    if len(w) <= 3:
        return 1
    w2 = re.sub(r"(?:[^laeiouy]es|ed|[^laeiouy]e)$", "", w)
    w2 = re.sub(r"^y", "", w2)
    n = len(re.findall(r"[aeiouy]{1,2}", w2))
    return max(n, 1)


def fk(text):
    text = re.sub(r"\b(Dr|Mr|Mrs|Ms)\.", r"\1", text)
    text = re.sub(r"(\d)[.,](\d)", r"\1\2", text)
    sents = [s for s in re.split(r"[.!?]+[\s\"')]*|\n+", text) if re.search(r"[A-Za-z]", s)]
    words = re.findall(r"[A-Za-z][A-Za-z'-]*", text)
    if not sents or not words:
        return 0.0, 0, 0
    syl = sum(syllables(w) for w in words)
    return 0.39 * len(words) / len(sents) + 11.8 * syl / len(words) - 15.59, len(words), len(sents)


def all_strings(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, list):
        for x in o:
            yield from all_strings(x)
    elif isinstance(o, dict):
        for k, v in o.items():
            if k not in ("sources", "unverified", "id", "type", "icon"):
                yield from all_strings(v)


def main():
    rows, bad = [], 0
    files = sorted(glob.glob(os.path.join(ROOT, "docs/content/en/lessons/*.json")))
    for f in files:
        L = json.load(open(f, encoding="utf8"))
        lid = L["id"]
        nar = "\n".join(s.get("nar", "") for s in L["slides"] if s["sec"] != "faith")
        g, w, s = fk(nar)
        tgt = TARGET.get(L.get("kind", "std"), 9.0)
        txt = "\n".join(all_strings(L))
        probs = []
        if g > tgt:
            probs.append("reading level %.1f above target %.1f" % (g, tgt))
        if "\u2014" in txt or "\u2013" in txt:
            probs.append("em dash or en dash")
        if re.search(r"home visit register", txt, re.I):
            probs.append("mentions the Home Visit Register")
        # budget slider exercises show dollar amounts (decision 52). Everything else in a lesson may not.
        L2 = dict(L, slides=[dict(sl, acts=[x for x in (sl.get("acts") or []) if x.get("type") != "budget"]) for sl in L["slides"]], unverified=[u for u in (L.get("unverified") or []) if "budget slider" not in str(u)])
        txt2 = "\n".join(all_strings(L2))
        if lid not in ALLOW_MONEY and MONEY.search(txt2):
            probs.append("mentions money: " + MONEY.search(txt2).group(0))
        if not L.get("sources"):
            probs.append("no source notes")
        bad += bool(probs)
        rows.append((lid, L.get("kind", ""), w, "%.1f" % g, "%.1f" % tgt, "; ".join(probs) or "ok"))
    other = sorted(glob.glob(os.path.join(ROOT, "docs/content/en/tests/*.json")) + glob.glob(os.path.join(ROOT, "docs/print/*.html")) + [os.path.join(ROOT, "docs/content/en/course.json"), os.path.join(ROOT, "docs/content/en/glossary.json")])
    orow = []
    for f in other:
        if not os.path.exists(f):
            continue
        txt = open(f, encoding="utf8").read()
        if f.endswith("course.json"):
            # the note under a budget slider exercise says that its amounts are in US dollars (decision 52)
            cj = json.loads(txt)
            cj.get("ui", {}).pop("budNoteMoney", None)
            txt = json.dumps(cj, ensure_ascii=False)
        txt = re.sub(r"<style.*?</style>|<[^>]+>", " ", txt, flags=re.S)
        probs = []
        if "\u2014" in txt or "\u2013" in txt:
            probs.append("em dash or en dash")
        if re.search(r"home visit register", txt, re.I):
            probs.append("mentions the Home Visit Register")
        if MONEY.search(txt):
            probs.append("mentions money: " + MONEY.search(txt).group(0))
        bad += bool(probs)
        orow.append((os.path.relpath(f, ROOT), "; ".join(probs) or "ok"))
    out = ["# Text checks", "", "Run by `qa/check_text.py`. Reading level is the Flesch-Kincaid grade of the narration script.", "",
           "| Lesson | Type | Narration words | Grade | Target (at or below) | Result |", "|---|---|---|---|---|---|"]
    out += ["| %s | %s | %d | %s | %s | %s |" % r for r in rows]
    out += ["", "## Tests, printable pages and interface text", "", "| File | Result |", "|---|---|"] + ["| %s | %s |" % r for r in orow]
    out += ["", "%d lessons checked; %d files with a problem." % (len(rows), bad)]
    open(os.path.join(ROOT, "qa/text-check.md"), "w").write("\n".join(out) + "\n")
    for r in rows:
        if r[5] != "ok" or "-v" in sys.argv:
            print(*r)
    for r in orow:
        if r[1] != "ok":
            print(*r)
    print("%d lessons checked; %d files with a problem" % (len(rows), bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
