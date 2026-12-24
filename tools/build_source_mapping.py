#!/usr/bin/env python3
"""Write framework/source-mapping.md.

For each lesson: the lecture passages (found by keyword search of the transcript
file, listed with lecture number, timestamp and opening words), the sections of
Sillan's 2004 trainer's guide, existing training activities, and library or
project documents. Needs the transcript text in the build workspace; if it is
absent the lecture columns are left as they were last generated (kept in
framework/lecture-passages.json).
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from course_def import LESSONS, MODULES
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TR = "/home/claude/src/lecture-transcripts.txt"
CACHE = os.path.join(ROOT, "framework/lecture-passages.json")

S = "Sillan 2004"
# lesson id: (lecture regex, lectures to search or None, Sillan sections, existing activities, library and project documents, thin-source note or "")
MAP = {
 "m01-l1": (r"census.based|impact.oriented|community priorit|epidemiolog|partnership of trust|community diagnosis", ["01"], S + ", Module 1, Session B (Putting CBIO in context)", "Learning Activities 6 (key terms, fill in the blank)", "Manual 2005, ch. 1 to 3; Perry et al. 1999 (Social Science & Medicine); Perry et al. CBIO paper (2025 working paper and draft of 27 Sept 2026)", ""),
 "m01-l2": (r"care group|casa|birthing cent|CBIO.?plus|CBIO.lite", ["01", "04", "10", "11"], "None (the guide predates CBIO+)", "Learning Activities 11 (picture video: how a Care Group reaches every household)", "Perry et al. 2015, Care Groups I; Stollak et al. 2016; Community Birthing Center: definition and description", ""),
 "m01-l3": (r"three (types|legs)|stool|passive|door|elite capture|everyone counts|complement|hypertension|blood pressure", ["01", "03", "08", "15", "16"], S + ", Module 5, Session B (Other approaches)", "Sorting activity written new (no existing activity)", "CBIO models by country (from Ira); Perry et al. CBIO paper", "No source lists the features of a typical CHW program side by side with CBIO+. Ghana CMD material not supplied."),
 "m01-c1": (r"every household|every home|home visit", ["01"], S + ", Module 1, Session B", "Learning Activities 11", "Manual 2005, ch. 1", ""),
 "m02-l1": (r"mortality (fell|declin|reduc|was)|per (1,?000|thousand)|percent reduction|reduction in", ["03", "04", "08", "12", "15"], S + ", Module 1, Session B, Tasks 1 and 6", "Matching activity written new", "Perry et al. 1998 (Health Policy and Planning); Perry et al. 2003 (JHPN, Bolivia mortality impact); Chavez et al. 2020 (Montero, two articles); Perry et al. 2023 (Guatemala supplement, papers 5 and 10); Davis et al. 2013 and Edward et al. 2007 (Sofala); Liberia evaluation and Lives Saved report 2013; KIKOP mortality trends assessment (Kenya, 2017 to 2024); FOCAS Haiti final evaluation", "Lecture figures are given from memory; each figure used is taken from the publication."),
 "m02-l2": (r"Matlab|BRAC|Ethiopia|health extension|attribut|comparison area|national (trend|level)", ["04", "06", "09", "12", "14", "16"], S + ", Module 5, Session C, Task 4", "Scenario written new", "Manual 2005, ch. 8 (Attributing mortality impact); Ricca et al. 2011; George et al. 2015 (Care Groups and LiST)", ""),
 "m03-l1": (r"expert (panel|review)|too (expensive|costly)|laughable|objection|scal(e|ing)|stable population", ["04", "05", "07", "16"], S + ", Introduction; Module 1, Session C (Is CBIO right for you?), with case studies", "Devil's advocate scenario written new", "Expert Panel Report 1994", ""),
 "m03-l2": (r"resource|funding|long.term|five years|staff|start small", ["04", "05", "07"], S + ", Module 1, Session D (Resources required); Module 5, Session C (Common pitfalls)", "Learning Activities 8 (self-assessment poll) and 9 (start-up journal)", "Manual 2005, ch. 9; Notes towards a lo-no cost light touch model for CBIO initiation (Ira Stollak)", ""),
 "m03-l3": (r"CBIO.lite|start(ed|ing)? with care groups|first (year|step)|phase", ["01", "05", "07", "10"], "None", "Phasing scenario written new", "Ira's comments 38, 39 and 41 on the outline; Handover note", "No source sets out the three sequences. The trade-offs are reasoned from Ira's comments and the lectures and need review."),
 "m04-l1": (r"promoter|supervisor|volunteer|nurse|health committee|comadrona|auxiliar", ["01", "04", "05", "06", "10"], S + ", Module 1, Session D", "Matching activity written new", "TOPS 2014, Lesson 6; Community Birthing Center: definition and description; CBIO models by country", ""),
 "m04-l2": (r"households (per|each)|ratio|three to four hours|10 (households|volunteers)", ["01", "04", "10"], S + ", Module 3, Session C (Management and supervision)", "Learning Activities 5 (budget sliders: staff numbers)", "Budget Calculator (MCH defaults); Manual 2005, ch. 9 (Estimate human resource needs)", "No source gives standard staffing ratios for a full CBIO+ project. The lesson uses the Budget Calculator's defaults."),
 "m04-c1": (r"volunteer|promoter|supervis", ["01", "10"], "None", "Learning Activities 11", "TOPS 2014, Lesson 6", ""),
 "m05-l1": (r"budget|cost", ["04", "10"], "None", "Learning Activities 5 (budget sliders)", "Budget Calculator; sample budgets (1,200 and 2,400 households); example work plans in the register repository", "The only source is the calculator itself."),
 "m05-l2": (r"budget|cost", ["10"], "None", "Learning Activities 5", "Budget Calculator; sample budgets", "As above."),
 "m05-l3": (r"budget|cost", ["10"], "None", "None", "Budget Calculator (Excel download); Ira's feedback note; Tom's notes of 20 November", "As above."),
 "m06-l1": (r"trust|promise|assume|humility|permission", ["05", "08"], S + ", Module 1, Session B", "Learning Activities 8 (self-assessment poll)", "Manual 2005, ch. 4", ""),
 "m06-l2": (r"leader|gatekeep|chief|elder|first meeting|assembly", ["05", "08"], "None located", "Role play kit 1 (new); branching scenario (new)", "Manual 2005, ch. 4 (Identify and make contact; Develop local community commitment); BRAC Manoshi field guide 2014", ""),
 "m06-l3": (r"ministry|MOH|government|referral system|ambulance|partner", ["05", "06", "08", "16"], "None located", "Scenario written new", "Manual 2005, ch. 4; Zoom transcript of 25 November (cost-sharing)", "Cost-sharing has no written source beyond the meeting transcript."),
 "m06-l4": (r"agreement|committee|accountab", ["05", "08"], "None located", "None", "Manual 2005, ch. 4 (Formalize responsibilities through written agreements; Develop a cadre of local health volunteers); Anexo 2, Modelo Estandar Acuerdo Trabajo Conjunto (Spanish, not read)", ""),
 "m06-c1": (r"trust|permission|respect", ["05", "08"], "None", "Role play kit 1", "Manual 2005, ch. 4 and ch. 7 (Communication do's and don'ts)", ""),
 "m07-l1": (r"map", ["01", "05", "08"], S + ", Module 2, Session B (Conducting a census)", "None", "Manual 2005, ch. 5 (Map the community); BRAC Manoshi field guide 2014; map-area-guide (register repository)", ""),
 "m07-l2": (r"number(ing|ed)? (the )?(house|household)|house number", ["01", "05", "08"], S + ", Module 2, Session B", "None", "Manual 2005, ch. 5; Census Form (library); BRAC Manoshi field guide 2014", ""),
 "m07-l3": (r"census", ["01", "05", "08"], S + ", Module 2, Session B", "Learning Activities 3 (census problems, matching); role play kit 2", "Census Form; Census Supervisory Checklist; Manual 2005, ch. 5; Handover (census scope)", ""),
 "m07-l4": (r"app|phone|tablet|register|update", ["05", "08"], S + ", Module 2, Session C (Maintaining registers)", "Practice in the register's example mode", "CBIO-MCH-Register User Manual 0.57; Census Supervisory Checklist", "Sweep frequency for missed households is undecided."),
 "m07-c1": (r"map|number", ["05"], S + ", Module 2, Session B", "None", "Manual 2005, ch. 5", ""),
 "m07-c2": (r"census", ["05"], S + ", Module 2, Session B", "Role play kit 2", "Census Form; Census Supervisory Checklist", ""),
 "m07-c3": (r"app|phone|tablet", ["05"], "None", "Practice in the register's example mode", "CBIO-MCH-Register User Manual 0.57", ""),
 "m08-l1": (r"baseline|retrospective|official|records showed", ["05", "08", "12"], S + ", Module 2, Session D (Vital events)", "Learning Activities 10 (knowledge check items)", "FHI Retrospective Mortality Study Form; Handover; MAP manual 2013", ""),
 "m08-l2": (r"mortality rate|per (1,?000|thousand) live births|live births", ["01", "08", "12"], S + ", Module 3, Session D (Data analysis)", "Calculation exercises written new", "Manual 2005, ch. 8 (Measure mortality rates); MAP manual 2013", ""),
 "m08-l3": (r"expected|how many deaths|small numbers|caution|attribut", ["08", "09", "12"], S + ", Module 3, Session D", "Calculation exercises written new", "Manual 2005, ch. 8; KIKOP mortality trends assessment; Sofala and FOCAS Haiti teaching cases", ""),
 "m09-l1": (r"priorit|most frequent|serious|preventable", ["01", "07", "08"], S + ", Module 1, Session B", "Learning Activities 7 (which tool answers the question)", "Manual 2005, ch. 6", "The outline notes that the 2005 manual covers this briefly and that a worked example from a real project is needed."),
 "m09-l2": (r"indicator|coverage", ["01", "08", "12"], S + ", Module 3, Session A (The coverage strategy)", "None", "Manual 2005, ch. 8 (Create health indicators)", ""),
 "m09-l3": (r"plan|annual|work ?plan", ["07", "08"], S + ", Module 3, Session C", "None", "Manual 2005, ch. 8 (Evaluate and plan annually), ch. 9 (Schedule activities); example work plans (register repository); Anexo 9 (Spanish, not read)", "No English source describes a community-level plan (Diagnostico Comunitario)."),
 "m10-l1": (r"KPC|knowledge, practice|household survey|survey", ["07", "08", "12"], "None located", "Learning Activities 10", "Manual 2005, ch. 5 (Establish a community KPC baseline)", "The library holds no KPC manual."),
 "m10-l2": (r"sampl|LQAS|cluster|random", ["08", "12"], "None located", "None", "Manual 2005, ch. 5; published KPC guidance (cited in the lesson)", "As above."),
 "m10-l3": (r"survey", ["08"], "None", "Planning and budget calculation written new", "Ira's feedback note (variables of a KPC budget)", "As above."),
 "m10-l4": (r"coverage|results", ["08", "12"], S + ", Module 3, Session D", "Practice dataset written new", "Manual 2005, ch. 6 (Presenting quantitative results); Guatemala supplement paper 3 (coverage)", "As above."),
 "m11-l1": (r"barrier|behavio(u)?r change", None, S + ", Module 4, Session B (Behavior change integration)", "Learning Activities 7", "Kittle 2017 (published; not in the library)", "No Barrier Analysis source in the project or the library."),
 "m11-l2": (r"barrier|determinant", None, "None", "None", "Kittle 2017", "As above."),
 "m11-l3": (r"barrier|doer", None, "None", "Coding exercise written new", "Kittle 2017", "As above."),
 "m11-l4": (r"barrier|significan", None, "None", "Practice dataset written new", "Kittle 2017", "As above."),
 "m12-l1": (r"positive devian|hearth|malnourish|undernutrition", None, "None", "Learning Activities 7", "CORE Group 2003, Positive Deviance/Hearth (published; not in the library)", "No Positive Deviance source in the project or the library."),
 "m13-l1": (r"vital event|regist(er|ry)|births and deaths", ["01", "08", "12", "13"], S + ", Module 2, Sessions C and D", "None", "Birth, Death and Pregnancy Registry forms; Manual 2005, ch. 8 (Registers; Vital events); MAP manual 2013", ""),
 "m13-l2": (r"report(ed|ing)? (of )?(births|deaths|vital)|detect|pregnan", ["01", "12", "13", "15"], S + ", Module 2, Session D (Vital events capturing and reporting)", "None", "MAP manual 2013; CBIO-MCH-Register User Manual", ""),
 "m13-l3": (r"verbal autops|delay|cause of death", ["12", "13", "15"], S + ", Module 2, Session D", "Role play kit 4", "Verbal Autopsy Forms (Child and Mother), library; Child Verbal Autopsy Form (2003) and Maternal Verbal Autopsy Form, project", "The 2007 FH/Mozambique training deck named in the outline as the source for the delays, timing and the sentinel Care Group method was not available in this run."),
 "m13-c1": (r"vital event|report", ["01", "13"], S + ", Module 2, Session D", "None", "CBIO-MCH-Register User Manual; registry forms", ""),
 "m13-c2": (r"verbal autops|family", ["12", "13"], "None", "Role play kit 4", "Verbal Autopsy Forms (opening words to the family)", ""),
 "m14-l1": (r"home visit|routine", ["01", "05", "06", "08"], S + ", Module 3, Session B (Prioritizing beneficiaries: home visiting)", "Learning Activities 4 (steps of a home visit)", "CBIO Behaviours by Visit (register repository); Manual 2005, ch. 7 (Home visitation); Family Contact Form", ""),
 "m14-l2": (r"high.risk|priorit|missed|highest risk", ["01", "08"], S + ", Module 3, Sessions A and B", "Due list exercise written new", "Manual 2005, ch. 8 (Contact with high risk groups; The seven sieves); CBIO-MCH-Register User Manual (Due list)", ""),
 "m14-c1": (r"home visit", ["01", "05"], S + ", Module 3, Session B", "Learning Activities 4; role play kit 3", "CBIO-MCH-Register User Manual; Manual 2005, ch. 7 (Helpful home visit tips)", ""),
 "m14-c2": (r"danger sign|refer", ["03", "08", "14"], "None", "Learning Activities 1 (branching scenario)", "CBIO-MCH-Register User Manual; CBIO Behaviours by Visit", ""),
 "m14-c3": (r"app|phone", ["05"], "None", "Practice in the register's example mode", "CBIO-MCH-Register User Manual (Due list)", ""),
 "m15-l1": (r"care group", ["01", "04", "10"], "None", "Learning Activities 11", "TOPS 2014, Lessons 2 and 3; Perry et al. 2015, Care Groups I and II; The Care Group Difference (World Relief)", ""),
 "m15-l2": (r"care group|household", ["10"], "None", "None", "TOPS 2014, Lesson 5", ""),
 "m15-l3": (r"volunteer|motivat|incentive|empower", ["10"], "None", "None", "TOPS 2014, Lessons 6 and 7; Guatemala supplement papers 7 and 8", ""),
 "m15-l4": (r"lesson|flipchart|meeting", ["10"], "None", "Role play kit 5", "TOPS 2014, Lessons 8 and 10", ""),
 "m15-l5": (r"home visit|neighbor", ["10"], "None", "None", "TOPS 2014, Lesson 9", ""),
 "m15-l6": (r"supervis|checklist|quality", ["10"], S + ", Module 4, Session A (Tools for quality improvements)", "None", "TOPS 2014, Lessons 11 to 13", ""),
 "m15-l7": (r"register|report|attendance", ["10"], "None", "None", "TOPS 2014, Lessons 14 and 15; MAP manual 2013", ""),
 "m15-l8": (r"sustain|continu|after the project", ["10"], "None", "None", "TOPS 2014, Lesson 16; Cornish et al. 2019 (not read)", ""),
 "m15-c1": (r"care group", ["10"], "None", "Learning Activities 11", "TOPS 2014, Lessons 2 and 6", ""),
 "m15-c2": (r"lesson|flipchart", ["10"], "None", "Role play kit 5", "TOPS 2014, Lesson 8", ""),
 "m15-c3": (r"volunteer|supervis", ["10"], "None", "None", "TOPS 2014, Lessons 11 and 14", ""),
 "m16-l1": (r"maternal (death|mortality)|neonatal|newborn", ["08", "11", "14", "15"], "None", "None", "CBC Training Manual; Stollak et al. 2016; Guatemala supplement paper 5", ""),
 "m16-l2": (r"respect|dignity|position|tradition|comadrona", ["01", "11"], "None", "None", "Ira's feedback note; Lievense et al. 2024; Stollak et al. 2016", ""),
 "m16-l3": (r"home (birth|deliver)|distance|facility deliver", ["08", "11"], "None", "None", "RCBCA (12.29.17); MatrixCBC (11.28.17)", ""),
 "m16-l4": (r"casa materna|birthing cent|clinic", ["01", "11"], "None", "None", "Community Birthing Center: definition and description; Stollak et al. 2016; Lievense et al. 2024", "The outline notes that the sources describe Guatemala well and that material from Kenya is needed."),
 "m16-l5": (r"partner|municipal|community (built|contribut)|ministry", ["11"], "None", "None", "Stollak et al. 2016; Ira's feedback note; Zoom transcript of 25 November", ""),
 "m16-c1": (r"casa|birth plan|deliver", ["01", "11"], "None", "None", "CBIO Behaviours by Visit; CBIO-MCH-Register User Manual (birth plan)", ""),
 "m17-l1": (r"supervis", ["06", "08", "10"], S + ", Module 3, Session C (Management and supervision)", "None", "Manual 2005, ch. 9 (Supervision); TOPS 2014, Lesson 11", ""),
 "m17-l2": (r"checklist|quality", ["08", "10"], S + ", Module 4, Session A (Tools for quality improvements)", "Role play kit 6", "TOPS 2014, Lessons 12 and 13; QI checklists for growth monitoring and for health volunteers (library); Manual 2005, ch. 9", ""),
 "m18-l1": (r"verbal autops|mortality review|cause", ["12", "13"], S + ", Module 3, Session D (Data analysis)", "None", "Manual 2005, ch. 8 (Mortality assessment); MAP manual 2013; FOCAS Haiti final evaluation", "The 2007 FH/Mozambique deck named in the outline (six-monthly review meeting, cause-by-age table, Haiti cases) was not available in this run."),
 "m18-l2": (r"coverage|data|decision", ["08", "12"], S + ", Module 3, Sessions A and D", "Dashboard exercise written new", "CBIO-MCH-Register User Manual (Reports, Indicators); Manual 2005, ch. 8", ""),
 "m18-c1": (r"data|results", ["05"], "None", "None", "CBIO-MCH-Register User Manual (My results)", ""),
 "m19-l1": (r"sustain|hand.?over|ministry|after", ["03", "06", "07", "10", "12", "16"], S + ", Module 5, Session A (Potential scale-up)", "None", "TOPS 2014, Lesson 16; Manual 2005, ch. 4", "No source describes a handover of a CBIO+ project to a Ministry of Health step by step."),
 "m19-l2": (r"evaluat|privacy|confidential|attribut", ["09", "12"], S + ", Module 3, Session D", "None", "Manual 2005, ch. 8 (Attributing mortality impact; Evaluate and plan annually); CBIO-MCH-Register User Manual (consent)", "Data protection has no source beyond the register's consent and role rules."),
 "m20-l1": (r"$^", None, "None", "Items drawn from all module banks", "Assessment plan", ""),
 "m20-c1": (r"$^", None, "None", "Items drawn from the CHW lesson banks", "Assessment plan", ""),
}


def passages():
    if not os.path.exists(TR):
        return json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    s = open(TR).read()
    parts = re.split(r"\n(?=\d\d · CBIO Module)", s)
    lec = {}
    for p in parts:
        m = re.match(r"(\d\d) · ", p)
        if m:
            lec[m.group(1)] = [x.replace("\n", " ") for x in re.split(r"\n(?=\[\d)", p)]
    out = {}
    for lid, (rx, only, *_r) in MAP.items():
        r = re.compile(rx, re.I)
        hits = []
        for n in sorted(lec):
            if only and n not in only:
                continue
            for para in lec[n]:
                t = re.match(r"\[([\d:]+)\]\s*(.*)", para)
                if t and r.search(para):
                    hits.append([n, t.group(1), len(r.findall(para)), t.group(2)[:70].strip()])
        hits.sort(key=lambda h: -h[2])
        hits = sorted(hits[:8], key=lambda h: (h[0], h[1]))
        out[lid] = hits
    json.dump(out, open(CACHE, "w"), indent=0)
    return out


def main():
    P = passages()
    mods = {m[0]: m for m in MODULES}
    o = ["# Source mapping, all modules", "",
         "For each lesson: lecture passages, sections of Donna Sillan's 2004 trainer's guide, existing training activities, and library or project documents it draws on.",
         "", "How this was made:", "",
         "- Modules 1 to 4 start from the working document *CBIO+ Course: Lecture Transcript Mapping*, whose passage lists were made by reading the lectures. That document remains the fuller reference for those modules.",
         "- For every lesson, the lecture passages below were located by keyword search of the transcript file, and the eight passages with the most matches are listed with lecture number (playlist number 01 to 16), start time and opening words. A listed passage is a place to look; it has not always been judged to be the best passage.",
         "- Lecture 02 (Module 1, Lecture 2) is missing. It was probably the keynote by Abhay and Rani Bang, which would bear on lessons m01-l3, m02-l1 and m02-l2.",
         "- Lessons with thin sources are marked **THIN**, with the reason.", ""]
    thin = []
    for lid, mod, title, paths, kind in LESSONS:
        if lid == "m01-l1" or LESSONS[[l[0] for l in LESSONS].index(lid) - 1][1] != mod:
            o += ["## Module %d: %s" % (mod, mods[mod][1]), ""]
        rx, only, sil, act, lib, th = MAP[lid]
        o += ["### %s %s (%s)" % (lid, title, " ".join(paths)), ""]
        if th:
            o += ["**THIN.** " + th, ""]
            thin.append((lid, title, th))
        o += ["- Sillan's guide: " + sil, "- Existing activities: " + act, "- Library and project documents: " + lib]
        hs = P.get(lid, [])
        if hs:
            o += ["- Lecture passages:", "", "| Lecture | Start | Opening words |", "|---|---|---|"]
            o += ["| %s | %s | %s |" % (h[0], h[1], h[3].replace("|", "/")) for h in hs]
        else:
            o += ["- Lecture passages: none found."]
        o.append("")
    o += ["## Lessons with thin sources", "", "| Lesson | Title | Why |", "|---|---|---|"]
    o += ["| %s | %s | %s |" % t for t in thin]
    open(os.path.join(ROOT, "framework/source-mapping.md"), "w").write("\n".join(o) + "\n")
    print(len(MAP), "lessons mapped;", len(thin), "thin")


if __name__ == "__main__":
    main()
