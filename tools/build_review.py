#!/usr/bin/env python3
"""Builds REVIEW-NEEDED.md from the 'unverified:' lines of every lesson and unit test, the default decisions in DECISIONS.md,
and the lists of cross-cutting points and source gaps kept in this file. Run: python3 tools/build_review.py"""
import os, re, glob, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from course_def import LESSONS, MODULES, UNIT_TESTS
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FIVE = [
 "**Clinical content.** Danger-sign lists, fast-breathing cut-offs and the reasoning for referral (Modules 13, 14 and 16) come from the CBIO-MCH-Register's source code and from the Guatemala training manual. A clinician should check them against each country's Ministry of Health guidelines before any learner relies on them.",
 "**Accuracy of the lessons that no second reader has checked.** A separate reviewing agent checked five lessons drawn at random against their sources and found errors in every one: a figure misread, a remark attributed to a person who said something narrower, an instruction that did not match the tool (`qa/independent-review.md`). Those five were corrected. The other 74 lessons have had no such check, and the same kinds of error are likely in them.",
 "**Figures that differ between sources.** Eleven scheduled CHW visits in the course against ten in the Register's Kenya settings; the window for a maternal death (42 days in Module 16, other windows elsewhere); the recall period of the retrospective mortality study (12 months in the course, 5 years in the Register); Guatemala maternal mortality figures that differ between Lectures 12 and 15; who conducts a verbal autopsy; supervisor ratios (4 to 6 in the Care Groups manual, 8 to 10 in the 2005 manual).",
 "**Lessons that rest on thin sources or on this draft's own reading.** Module 19 (handover, data protection, final evaluation), the phasing lesson in Module 3, the community plan in m09-l3, and the lists marked \"written for this lesson\" throughout. Modules 11, 12 and 15 rest on published guides read through a reading tool in paraphrase (Kittle 2017; CORE Group 2003; Care Groups manual 2014). The division of work between the CHW's eleven scheduled visits and the volunteer's monthly visits (m15-l5), a CHW leading no more than about two Care Groups, and the two birthing center models (m16-l4) are this draft's reading. Tom Davis should review Module 11, and Ira Stollak and the Kenya and Guatemala teams Modules 15 and 16.",
 "**Sound, pictures and quiz answers that no person has checked.** No one has listened to the 15.7 hours of narration or watched the eight clips, because the build environment cannot play them: pronunciation of names and of \"C-B-I-O plus\", the cuts between slides from Module 5 on, and the fit of each drawing to its narration all need a check. About 1,900 wrong quiz answers were rewritten after the independent review and have not been read by a second person. The essay behind the values lesson quotes Isaiah 65:20 as the King James Version, but the wording is that of a modern translation; the lesson paraphrases the verse, and a reviewer should choose the translation.",
]

CROSS = [
 "Added on 25 December 2026, none of it seen by a reviewer: 117 fill-in-the-blank items and 30 new sets of matching pairs (each restates a fact already in its lesson; the lists are in `qa/conversions/`, and the accepted spellings of each blank need a reader's eye); three budget slider exercises (the limit of 20 scheduled visits a month for a part-time CHW is a condition of the exercise, not a standard); the map from 37 course lessons to lessons of the Register training, made from titles only (`content-src/register.json`); the 79 drawn opening scenes, looked at only as small copies; five counselling pictures from the Register in two CHW lessons, which show people in more detail than the course's own drawings and include a sign of bleeding, with the credit line of the flip charts they come from; dark colours, looked at on five kinds of page only; and the timing of the build-up of diagrams, which is worked out from the words of the narration and was not watched with sound.",
 "The Register training has two lessons numbered 2.6e (\"Where you are when you save a visit\" and \"A phone number, and agreeing to messages\"). Its record of finished lessons is kept by number, so the course shows one tick for both. This is in the Register training's own repository and was not changed.",
 "The eight site-visit clips use about 80 drawings made by an image generator. The drawings were looked at only as small contact sheets. A person should watch each clip and check that every drawing fits its narration, that the characters stay the same, and that nothing in the verbal autopsy clip (clip 6) could distress a family. Storyboards with the full script are on the Materials page.",
 "From Module 5 on, narration was recorded in passages and cut into slide files at the pauses. Listen to the first and last second of a sample of slides for a clipped word. No recording has been checked against its script, by ear or by an independent transcript.",
 "An independent review of five lessons drawn at random found errors in each (see `qa/independent-review.md`). They were corrected in those five. The same kinds of error are likely in the other lessons: a figure misread from a source, a remark attributed to a person who said something narrower, and an instruction that does not match the tool.",
 "The independent review found that the correct answer was usually much the longest option. About 1,900 wrong answers were then rewritten, in the seven unit tests and in every manager and nurse lesson, to be about as long and as specific as the correct one (DECISIONS.md, entries 39 and 40). Two things remain. First, the rewritten wrong answers were written quickly and have not been read by a second person: a reviewer should check that each is clearly wrong by what the lesson teaches, and plausible. Second, the correct answer is still the longest option, often by a few characters, in about three quarters of items, and in CHW lessons it is still much the longest in about half, because those answers are part of the recorded narration. `python3 qa/check_keys.py` gives the counts, and `python3 qa/keys_show.py <lesson source>` lists the items.",
 "Lessons are shorter than STYLE.md asks: about 1,400 to 1,900 words of narration for manager lessons and about 850 to 950 for CHW lessons. With exercises, a manager lesson probably takes 15 to 25 minutes. Time on task should be measured with testers.",
 "Pictures on answer options in CHW lessons were made neutral after the review. They need a designer's eye, and a test with learners who do not read.",
 "The pass standard of 80 percent, the two-level certificate and the supervised practice checklists are defaults awaiting IGHA's agreement.",
 "Every case, family, village, district and table of figures in exercises and unit tests is invented, unless a lesson says otherwise.",
 "No Ghana CMD material was supplied. The course states once that CBIO+ applies to other areas and gives the Ghana role names; nothing else about the Ghana project is taught.",
 "Lecture 02 (Module 1, Lecture 2) is missing from the transcripts.",
 "The CBIO-MCH-Register manual read was version 0.57 (16 December 2026). Button and page names may change. The manual itself says the Register is for test data only until hosting, data protection requirements and a security review are settled.",
 "The Budget Calculator copy in the course is the version of 14 December 2026. Answers in m05-l2 depend on it.",
 "Lessons state no amounts of money. Budget exercises use quantities and percentages.",
 "CHW knowledge-check questions and \"what if\" answers are read by the device's own voice, not the recorded voice.",
 "The six role-play kits and the supervised practice checklists have not been tried with learners.",
 "Reading level is measured by formula (Flesch-Kincaid) on the narration. It does not replace testing with learners whose first language is not English.",
 "Mario Valdez has not reviewed Module 6 (community entry).",
 "The site-visit clips use generated drawings. No photograph of a person appears anywhere in the course.",
]

GAPS = {
 1: "Lecture 02 missing. Perry and Davis 2015 and the working paper (Paper 6) read in part.",
 2: "Mortality results are as reported in lectures and reports; most were not checked against the published papers. FOCAS Haiti evaluation not read in full.",
 3: "No source for the phasing lesson (m03-l1): the three sequences and their trade-offs were written for the course.",
 4: "Planning ratios are derived from several sources that do not fully agree.",
 5: "Budget Calculator read from its repository; the CMD side is not taught.",
 6: "Sources are the 2005 manual (ch. 4), the 2004 guide and lectures. The cost-sharing tests were written for the course.",
 7: "House-number marking, the sweep interval and the comparison of census scopes rest partly on rules written for the course.",
 8: "FHI retrospective mortality form read; the recall period, the denominator for the 1 to 4 year rate and the approximation for expected deaths need a demographer's check.",
 9: "No English source describes a community-level plan. The Spanish \"Documento popular\" (MBCOI) in the project shows a community action plan and should be used to revise m09-l3.",
 10: "KPC2000+ Field Guide not read in full. KIKOP 2018 KPC report figures were extracted by a reading tool. Sample size of 96 for sub-groups and the rule about overlapping ranges need a statistician's check.",
 11: "No Barrier Analysis source in the project or library. Kittle 2017 read online in paraphrase. The online course on activities and messages mentioned by Tom Davis was not read.",
 12: "No Positive Deviance source in the project or library. CORE Group 2003 read online to about page 130.",
 13: "Project copies of the child verbal autopsy form (2003) and the maternal form were not re-read against the library copies. Library registry forms not read.",
 14: "Danger-sign lists and Due list colours come from the Register's source code. The 2005 manual's cut-offs differ.",
 15: "Care Groups manual (2014) read online in paraphrase. Not read: the 2016 reference guide; Perry and others 2015; Cornish and others 2019; the Guatemala manual of Care Group lessons.",
 16: "Assessment tool (RCBCA) and CBC Training Manual read in part. Not read: Lievense 2024; Olivas 2023; Tucker 2013; the criteria matrices; the Casa Materna manuals in Spanish; Kenya project documents.",
 17: "Care Groups manual, Lessons 11 to 13, read in paraphrase. Library QIVC checklists not read.",
 18: "FOCAS Haiti evaluation not read. Every table of deaths and coverage is invented.",
 19: "Marked thin in the source mapping. No source sets out a handover step by step or data protection rules beyond the Register's functions.",
 20: "No sources needed. Rests on the assessment plan.",
}


def unv(path):
    out = []
    for line in open(path, encoding="utf8"):
        if line.startswith("unverified:"):
            out.append(line[len("unverified:"):].strip())
        elif line.startswith("=="):
            break
    return out


def main():
    o = ["# Review needed", "",
         "For Ira Stollak and other reviewers. This file lists every statement the build could not confirm, every default decision, and every source gap. It is generated by `tools/build_review.py` from the `unverified:` lines in each lesson and unit test, from DECISIONS.md, and from lists kept in that script. Each lesson shows the same notes to a reviewer under \"Sources\" on its last slide.", "",
         "## The five things most in need of review", ""]
    o += ["%d. %s" % (i + 1, t) for i, t in enumerate(FIVE)]
    o += ["", "## Points that apply across the course", ""] + ["- " + c for c in CROSS]
    o += ["", "## Default decisions", "", "Taken without asking, as the brief directs, and recorded with reasons in DECISIONS.md.", "", "| No. | Decision |", "|---|---|"]
    for line in open(os.path.join(ROOT, "DECISIONS.md"), encoding="utf8"):
        m = re.match(r"\|\s*(\d+)\s*\|[^|]*\|(.*?)\|", line)
        if m:
            o.append("| %s | %s |" % (m.group(1), m.group(2).strip()))
    o += ["", "## By module", ""]
    order = [m for m in MODULES if m[0] > 0]
    total = 0
    for m in order:
        n, title = m[0], m[1]
        o += ["### Module %d: %s" % (n, title), ""]
        if n in GAPS:
            o += ["**Source gaps.** " + GAPS[n], ""]
        for lid, mod, lt, paths, kind in LESSONS:
            if mod != n:
                continue
            p = os.path.join(ROOT, "content-src/lessons", lid + ".txt")
            u = unv(p) if os.path.exists(p) else ["Lesson not built."]
            total += len(u)
            o += ["**%s %s**" % (lid, lt), ""] + (["- " + x for x in u] or ["- No unverified statements recorded."]) + [""]
        for tid, (tt, mods) in UNIT_TESTS.items():
            if mods and mods[-1] == n:
                p = os.path.join(ROOT, "content-src/tests", tid + ".txt")
                u = unv(p) if os.path.exists(p) else []
                total += len(u)
                o += ["**%s %s**" % (tid, tt), ""] + ["- " + x for x in u] + [""]
    p = os.path.join(ROOT, "content-src/lessons/values.txt")
    if os.path.exists(p):
        u = unv(p); total += len(u)
        o += ["### Optional lesson: the values behind CBIO+", ""] + ["- " + x for x in u] + [""]
    o += ["## Count", "", "%d unverified statements are listed above, from %d lessons and %d unit tests." % (total, len(LESSONS) + 1, len(UNIT_TESTS)), ""]
    open(os.path.join(ROOT, "REVIEW-NEEDED.md"), "w", encoding="utf8").write("\n".join(o))
    print("REVIEW-NEEDED.md written: %d unverified statements" % total)


main()
