# CBIO+ course: competency framework, Levels 1 to 3

Draft of 24 December 2026, written during the unattended build. It starts from the Level 1 draft of 22 December (28 competencies), which is kept with its numbering, and from Ira Stollak's comments on the outline (20 November) and his feedback note. The Level 1 draft had no comment threads when it was read, so no comments on the draft itself are reflected here.

## How the framework works

A competency is something a learner must know or be able to do at the end of a module. Every quiz item, exercise and unit test item in the course cites the identifier of the competency it tests.

| Type | Meaning | How the learner shows it |
|---|---|---|
| Knowledge (K) | Knows and can explain a fact, term or principle | Quiz items in the lesson's knowledge check. Pass mark 80% (proposed; IGHA to confirm). |
| Decision (D) | Can apply knowledge to a situation and choose well | Scenario questions online, in the lesson and in the unit test |
| Applied task (A) | Produces a piece of work for their own project | A completed task, self-checked against a model answer and a list of what a good answer contains |
| Field skill (S) | Can do a task correctly in the field | A supervisor's checklist, entered for the level-two certificate. The course gives a short online item on the steps of each field skill so that the knowledge behind it is also tested. |

Identifiers have the form `module.number`, for example `7.4`. Paths: M = manager, N = nurse or supervisor, C = CHW. CHW competencies are worded for an audio-first lesson and are shown through spoken questions answered by tapping.

Sources are given by short title and section. Full titles are in `sources/library-index.md`. "Manual 2005" is Shanklin and Sillan, *The Census-Based, Impact-Oriented Methodology: A Resource Guide*, Curamericas and CORE Group, 2005. "Sillan 2004" is *The CBIO Methodology: A Trainer's Guide*. "Lecture NN" is the playlist number in *CBIO Lecture Transcripts*. "Register manual" is the *CBIO-MCH-Register User Manual*, build 0.57. "TOPS 2014" is *Care Groups: A Training Manual for Program Design and Implementation*. "Handover" is the handover note updated 22 December 2026.

## Where the Alliance's fidelity criteria will go

The Alliance's fidelity criteria have not arrived. When they do:

1. Each criterion is matched to the competency that covers it, and the criterion's code is added in a new column, "Fidelity criterion".
2. A criterion with no matching competency becomes a new competency in the module where the practice is taught, with at least one quiz or scenario item.
3. Criteria that describe field practice (for example, every household visited, every death reviewed) are added to the supervisor checklists in `framework/assessment-plan.md`.
4. Module 3 (readiness) and Module 17 (quality assurance) each gain one lesson screen that lists the criteria.

Until then, the Care Group criteria of TOPS 2014 (Lesson 3) are the only formal fidelity criteria used, in Module 15.

## Level 1: Introduction to CBIO+

### Module 1: What CBIO+ is and how it differs

| # | By the end of the module, the learner can | Type | Paths | How shown | Source |
|---|---|---|---|---|---|
| 1.1 | Explain "census-based" (every household takes part) and "impact-oriented" (health is measured in a defined population) | K | M N | Quiz | Lecture 01, 00:04 and 02:28; Manual 2005, ch. 1 |
| 1.2 | Put the steps of the CBIO cycle in order, from building trust to repeating the community diagnosis | K | M N | Ordering | Lecture 01, 15:30; Manual 2005, ch. 2 and 3 |
| 1.3 | Tell community priorities from epidemiological priorities (the most frequent, serious, readily preventable or treatable conditions) | K | M N | Quiz | Lecture 01, 12:47; Manual 2005, ch. 6 |
| 1.4 | Name the three parts of CBIO+ (the CBIO foundation, Care Groups, community birthing centers) and what each adds | K | M N C | Matching | Lecture 10, 00:03; Lecture 01, 23:42 and 28:56 |
| 1.5 | Explain why routine visits to every home matter for trust, services and counting births and deaths | K | M N C | Quiz | Lecture 01, 19:47 and 22:09; Manual 2005, ch. 7 |
| 1.6 | Explain how CBIO+ works with health facilities rather than replacing them | K | M N | Quiz | Lecture 15, 09:19 |
| 1.7 | Sort the features of a program into "CBIO+" or "typical CHW program" | D | M N | Sorting activity | Lectures 01, 03, 08, 15 (feature list written for the course; see REVIEW-NEEDED) |
| 1.8 | Give one example of CBIO+ principles applied outside maternal and child health | K | M N | Quiz | Lecture 01, 34:20; Lecture 16, 07:27; Ghana CMD project (material not supplied) |

Manager and nurse paths: 1.1 to 1.8. CHW path: 1.4 and 1.5.

**For a CMD project:** the principles are the same. The examples change: the epidemiological priority might be high blood pressure rather than child deaths. Competency 1.8 uses the Ghana CMD project.

### Module 2: The evidence for CBIO+

| # | By the end of the module, the learner can | Type | Paths | How shown | Source |
|---|---|---|---|---|---|
| 2.1 | Match named projects to their measured results (for example Bolivia, Guatemala, Liberia, Mozambique) | K | M N | Matching activity | Perry et al. 1998 (Bolivia); Perry et al. 2023, Guatemala supplement, papers 5 and 10; Davis et al. 2013 (Sofala); Liberia evaluation 2013 |
| 2.2 | State the usual size of the effect: programs reaching every household cut under-five deaths by about a third to a half | K | M N | Quiz | Lecture 04, 03:14 |
| 2.3 | Explain the three levels of monitoring (services counted, coverage, mortality) and why CBIO+ measures deaths | K | M N | Quiz | Sillan 2004, Module 1, Session B; Lecture 15, 07:14 |
| 2.4 | Explain how Matlab, BRAC and Ethiopia's health extension program apply the same principles at national scale | K | M | Quiz | Lecture 06; Lecture 16 |
| 2.5 | Judge whether a fall in deaths can reasonably be credited to a program (national trend, comparison area, coverage data) | D | M N | Scenario | Lecture 09; Manual 2005, ch. 8, "Attributing mortality impact" |
| 2.6 | Argue for or against measuring mortality in a given project, using the evidence | D | M | Scenario (debate) | Lecture 08; Lecture 09 |

Manager path: 2.1 to 2.6. Nurse path: 2.1, 2.2, 2.3, 2.5. CHW path: none (no CHW lesson in this module).

**For a CMD project:** almost all of this evidence comes from maternal and child health. A CMD version would say so and add what evidence exists for home-based hypertension and diabetes care.

### Module 3: Deciding whether CBIO+ fits, what you need, and how to phase it

| # | By the end of the module, the learner can | Type | Paths | How shown | Source |
|---|---|---|---|---|---|
| 3.1 | List the conditions CBIO+ needs: a clearly defined and fairly stable population, a commitment of at least five years, secure funding, and government involvement | K | M | Quiz | Sillan 2004, Module 1, Session C |
| 3.2 | Judge whether CBIO+ suits a described setting | D | M | Case scenarios | Sillan 2004, Module 1, Session C (case studies) |
| 3.3 | Answer common objections (too costly, too hard to scale, home visits too intrusive, too complex) | D | M | Devil's advocate scenario | Lecture 04, 19:01; Lecture 05, 10:36; Expert Panel Report 1994 |
| 3.4 | List the resources needed to start: staff, training, supervision, management, materials, and about a year to set up | K | M | Quiz | Sillan 2004, Module 1, Session D; Manual 2005, ch. 9 |
| 3.5 | Recognize early warning signs that a project is going wrong (for example, too much data collected and too little used) | D | M | Scenario | Sillan 2004, Module 5, Session C |
| 3.6 | Explain why the Ministry of Health should be involved from the start | K | M | Quiz | Manual 2005, ch. 4; Lecture 05 |
| 3.7 | Choose a phasing sequence for a case (CBIO foundation first, Care Groups first, or all together) and give its trade-offs | D | M | Scenario | Handover (new lesson); Ira's comments 38, 39 and 41 on the outline; no published source |
| 3.8 | Complete a readiness self-screen for their own organization, including funding capacity | A | M | Self-screen checked against criteria | Sillan 2004, Module 1, Sessions C and D |

Manager path only.

**For a CMD project:** the conditions and resources are the same. Impact would be measured with CMD outcomes (for example, the share of adults with high blood pressure who have it under control) rather than child deaths. This is a proposal for review, not yet a course decision.

### Module 4: Staffing configurations

| # | By the end of the module, the learner can | Type | Paths | How shown | Source |
|---|---|---|---|---|---|
| 4.1 | Describe the role of each level: manager, nurse supervisor, CHW, Care Group promoter, Care Group Volunteer, birthing-center staff, community leaders and health committees | K | M N | Matching | Manual 2005, ch. 9; TOPS 2014, Lesson 6; "Community Birthing Center: definition and description" |
| 4.2 | Explain which roles are paid and which are voluntary, and why Care Group Volunteers are not paid (their work is limited to a few hours a week) | K | M N | Quiz | Lecture 04, 21:23; TOPS 2014, Lesson 7 |
| 4.3 | Calculate the staff needed for a population of 30,000, using the course's standard ratios | D | M N | Calculation exercise, checked against a model answer | Budget Calculator (MCH defaults); Handover (8 to 15 households per volunteer) |
| 4.4 | Adjust staffing for distance, terrain and housing density | D | M N | Scenario | Ira's comment 2 on the outline; Manual 2005, ch. 9, "Estimate human resource needs" |
| 4.5 | Choose between paid workers and volunteers for a described setting | D | M | Scenario | Lectures 04 and 06 |
| 4.6 | Say who supports the CHW, whom the CHW supports, and how messages and reports move between them | K | C | Spoken questions with tap answers | Lecture 01, 23:42; TOPS 2014, Lesson 6 |

Manager path: 4.1 to 4.5. Nurse path: 4.1 to 4.4. CHW path: 4.6.

**For a CMD project:** some roles change, for example adding blood pressure screening to the CHW's tasks, and ratios may differ. The Ghana CMD project's structure would supply the example.

**Level 1 unit test (ut1)** draws on the ten decision competencies: 1.7, 2.5, 2.6, 3.2, 3.3, 3.5, 3.7, 4.3, 4.4, 4.5. CHWs take a short spoken check on 1.4, 1.5 and 4.6 instead.

## Level 2: Implementing CBIO+

### Module 5: Budgeting with the CBIO+ Budget Calculator

| # | By the end of the module, the learner can | Type | Paths | How shown | Source |
|---|---|---|---|---|---|
| 5.1 | Name the inputs that drive the cost of a CBIO+ project: households, households per Care Group Volunteer, volunteers per CHW, CHWs per supervisor, pay, visits and their length, travel, and formative research | K | M | Quiz | Budget Calculator (MCH side), input panels |
| 5.2 | Work out by hand, from a population and ratios, the number of households, volunteers, CHWs and supervisors | D | M | Calculation exercise | Budget Calculator; Module 4 ratios |
| 5.3 | Enter a scenario in the calculator and read the result: total, share by category, and staff numbers | D | M | Calculator exercise with three scenarios | Budget Calculator; sample budgets (1,200 and 2,400 households) |
| 5.4 | Fit a program to a fixed amount of funding without breaking a quality limit (no more than 15 households per volunteer) | D | M | Calculator scenario | Budget Calculator; TOPS 2014, Lesson 3 |
| 5.5 | Say which costs a first budget often leaves out: baseline and repeat surveys, Barrier Analysis, supervision travel, training, and currency exchange losses | K | M | Quiz | Ira's comments 6 and 13 on the outline; Tom's meeting notes of 20 November |
| 5.6 | Download the line-item budget and adapt it to their own accounts, adding and removing lines | A | M | Self-checked assignment with a model answer | Budget Calculator (Excel download); Ira's feedback note |

Manager path only. The course states effort and amounts only inside the calculator exercises, which use the calculator's own example figures.

**For a CMD project:** the calculator has a separate CMD side, which this course does not teach.

### Module 6: Community entry

| # | By the end of the module, the learner can | Type | Paths | How shown | Source |
|---|---|---|---|---|---|
| 6.1 | Explain why trust comes before the census, and name actions that build or damage it | K | M N C | Quiz | Lecture 05; Lecture 08; Manual 2005, ch. 4 |
| 6.2 | List the key people and organizations to contact first, in a sensible order | K | M N | Ordering | Manual 2005, ch. 4, "Identify and make contact with key individuals and organizations" |
| 6.3 | Lead a first meeting with community leaders: explain the approach, listen, and answer common concerns honestly | D | M N | Branching scenario | Manual 2005, ch. 4; Lecture 05 |
| 6.4 | Describe what to agree with the Ministry of Health at the start, and what each side contributes | K | M N | Quiz | Manual 2005, ch. 4; Lecture 05 |
| 6.5 | Judge a proposed cost-sharing or partnership arrangement for fairness and for whether it can last | D | M | Scenario | Zoom transcript of 25 November (Mario's advice on cost-sharing); thin source |
| 6.6 | State what a written agreement between the program and a community should contain | K | M N | Quiz | Manual 2005, ch. 4, "Formalize responsibilities through written agreements" |
| 6.7 | Describe the role of a community health committee and how its members are chosen | K | M N | Quiz | Manual 2005, ch. 4; Lecture 08 |
| 6.8 | Introduce themselves and the program respectfully at a household or meeting, and ask permission | S | N C | Supervisor checklist; role play kit 1 | Lecture 05 (asking permission before each activity) |
| 6.9 | Draft the points of a five-minute presentation of CBIO+ to community leaders | A | M N | Self-checked assignment | Ira's feedback note (script for a village committee) |

Manager path: 6.1 to 6.7 and 6.9. Nurse path: 6.1 to 6.4, 6.6 to 6.9. CHW path: 6.1 and 6.8.

**For a CMD project:** the same steps apply. The health concern presented to leaders differs.

### Module 7: Mapping, household numbering and the census

| # | By the end of the module, the learner can | Type | Paths | How shown | Source |
|---|---|---|---|---|---|
| 7.1 | Explain what the map is for and what it must show | K | M N C | Quiz | Manual 2005, ch. 5, "Map the community"; Sillan 2004, Module 2, Session B |
| 7.2 | Apply a household numbering system and define "household" consistently | D | M N C | Sorting and numbering exercise | Manual 2005, ch. 5; BRAC Manoshi field guide 2014 |
| 7.3 | Compare the two census scopes (every household member, or only pregnant women and children under 24 months) and say what each allows a project to measure | D | M N | Scenario | Handover, content decisions |
| 7.4 | Name the information the census form collects | K | M N C | Quiz | Census Form (library); Manual 2005, ch. 5 |
| 7.5 | Carry out a census interview in the right order, with consent | S | N C | Supervisor checklist; role play kit 2 | Census Supervisory Checklist (library); Register manual |
| 7.6 | Solve common census problems: nobody home, refusal, several families in one building, absent residents | D | M N C | Matching and scenario | Learning Activities page, activity 3; Sillan 2004, Module 2, Session B |
| 7.7 | Register example households in the CBIO-MCH-Register and on paper | S | N C | Practice in the register's example mode; supervisor checklist | Register manual |
| 7.8 | Plan the census: teams, days, training and supervision checks | D | M | Calculation and planning exercise | Manual 2005, ch. 5, "Plan data gathering activities"; Census Supervisory Checklist |
| 7.9 | Explain how the census is kept up to date (new households, moves, births, deaths) and how often to sweep for missed households | K | M N | Quiz | Manual 2005, ch. 8; Tom's meeting notes (sweep frequency is undecided) |

Manager path: 7.1 to 7.4, 7.6, 7.8, 7.9. Nurse path: all. CHW path: 7.1, 7.2, 7.4, 7.5, 7.6, 7.7.

**For a CMD project:** the census lists adults at risk rather than pregnant women and young children. The steps are the same.

**Unit test ut2** (after Module 7) draws on 5.2, 5.3, 5.4, 6.3, 6.5, 7.2, 7.3, 7.6, 7.8.

### Module 8: The retrospective mortality study and baseline child mortality rates

| # | By the end of the module, the learner can | Type | Paths | How shown | Source |
|---|---|---|---|---|---|
| 8.1 | Explain why a program measures deaths at the start, and how the retrospective mortality study differs from a verbal autopsy | K | M | Quiz | Handover, content decisions; Outline of 28 November |
| 8.2 | State when the retrospective mortality form is filled in: during the census, only when a household reports the death of a child under the age the project has set | K | M | Quiz | Handover; FHI Retrospective Mortality Study Form |
| 8.3 | Calculate an under-five mortality rate by hand from deaths and live births | D | M | Calculation exercise | Manual 2005, ch. 8, "Measure mortality rates" |
| 8.4 | Calculate the deaths expected in a catchment area in one year from a rate and the expected births | D | M | Calculation exercise | Tom's meeting notes of 20 November; Manual 2005, ch. 8 |
| 8.5 | Explain why the census does not give a baseline maternal mortality ratio | K | M | Quiz | Handover, content decisions |
| 8.6 | Name the limits of a baseline from recalled deaths: small numbers, forgotten deaths, and wrong dates | K | M | Quiz | Manual 2005, ch. 8; MAP manual 2013 |
| 8.7 | Decide what a baseline rate does and does not justify saying to a community or a donor | D | M | Scenario | Lecture 09; Lecture 05 (Kenya baseline) |

Manager path only.

**For a CMD project:** a baseline of deaths is replaced by a baseline of the CMD outcome the project will track. The arithmetic of rates is the same.

### Module 9: Choosing the first interventions, setting indicators, and the implementation plan

| # | By the end of the module, the learner can | Type | Paths | How shown | Source |
|---|---|---|---|---|---|
| 9.1 | Combine the epidemiological priorities and the community's priorities into one list for a case | D | M N | Ranking exercise | Manual 2005, ch. 6 |
| 9.2 | Judge candidate interventions by how many deaths they could prevent, whether they are affordable, and whether the community wants them | D | M N | Ranking exercise | Manual 2005, ch. 6, "What interventions are needed and affordable?" |
| 9.3 | Describe how to give the baseline results back to communities and ask for their views | K | M N | Quiz | Manual 2005, ch. 6, "Provide baseline study feedback" |
| 9.4 | Write an indicator with a numerator, a denominator and a source of data | D | M N | Fix-the-indicator exercise | Manual 2005, ch. 8, "Create health indicators" |
| 9.5 | Tell an output from a coverage indicator and an impact indicator | K | M N | Sorting | Sillan 2004, Module 1, Session B (three tiers) |
| 9.6 | Name the parts of an implementation plan and of a community plan | K | M N | Quiz | Ira's comment 15 on the outline (community diagnosis); Manual 2005, ch. 9, "Schedule activities" |
| 9.7 | Draft two indicators and a one-page activity schedule for their own first intervention | A | M N | Self-checked assignment | Manual 2005, ch. 8 and 9 |

**For a CMD project:** the same method gives different priorities and indicators.

### Module 10: The KPC survey

| # | By the end of the module, the learner can | Type | Paths | How shown | Source |
|---|---|---|---|---|---|
| 10.1 | Say what a KPC (knowledge, practices and coverage) survey measures and how it differs from the census and the mortality study | K | M | Quiz | Manual 2005, ch. 5, "Establish a community KPC baseline" |
| 10.2 | Explain why doing the KPC after the census allows simple random sampling and a smaller sample | K | M | Quiz | Ira's comment 18 on the outline; published KPC guidance (to be cited in the lesson) |
| 10.3 | Choose who is interviewed for each indicator (for example, mothers of children 0 to 5 months for exclusive breastfeeding) | D | M | Matching | Manual 2005, ch. 8; KPC guidance |
| 10.4 | Plan a KPC by hand from interview time, travel time between households and interviews per day | D | M | Calculation exercise | Ira's feedback note |
| 10.5 | Build the KPC budget from its own variables, without a calculator tool | D | M | Calculation exercise | Ira's feedback note |
| 10.6 | Read a results table: percentage, numerator, denominator and confidence interval | D | M | Practice dataset | Manual 2005, ch. 6, "Presenting quantitative results" |
| 10.7 | Decide which results call for action and which behaviors to study further | D | M | Scenario | Ira's comment 26 on the outline |
| 10.8 | Build a short questionnaire from the indicators: standard questions, clear skips, translation checked by translating back, and a field test | K | M | Quiz | Manual 2005, ch. 5; KIKOP KPC survey report 2018; KPC2000 modules |

Manager path only. Thin source: the library holds no KPC manual. The lessons cite published KPC guidance and are marked for review.

**Unit test ut3** (after Module 10) draws on 8.3, 8.4, 8.7, 9.1, 9.2, 9.4, 10.3, 10.4, 10.6, 10.7.

### Module 13: The vital events registry and verbal autopsy

| # | By the end of the module, the learner can | Type | Paths | How shown | Source |
|---|---|---|---|---|---|
| 13.1 | Name the three registers (pregnancies, births, deaths) and what each records | K | M N C | Quiz | Birth, Death and Pregnancy Registry forms (library); Manual 2005, ch. 8 |
| 13.2 | Explain how events are found: at routine home visits, through Care Group Volunteers, and from community leaders and facilities | K | M N C | Quiz | Lecture 15, 07:14; MAP manual 2013 |
| 13.3 | Record a pregnancy, a birth and a death correctly from a short case | D | N C | Practice records | Register manual; registry forms |
| 13.4 | Check a month's registers for missing events, using the number of births and deaths expected | D | M N | Calculation and scenario | Module 8; MAP manual 2013 |
| 13.5 | Explain the purpose of a verbal autopsy, when it is done, and why deaths are not selected for it | K | M N | Quiz | Verbal Autopsy Forms (library); Outline of 28 November (source for module 13) |
| 13.6 | Classify the delays in a verbal autopsy case | D | M N | Case exercise | Verbal Autopsy Forms (library); Lecture 12 |
| 13.7 | Carry out a verbal autopsy interview with respect, using the child form or the Curamericas maternal form | S | N | Supervisor checklist; role play kit 4 | Child Verbal Autopsy Form; Curamericas Maternal Verbal Autopsy form |
| 13.8 | Report a pregnancy, birth or death promptly and visit a bereaved family with respect | S | C | Supervisor checklist; spoken questions | Verbal Autopsy Forms (opening words to the family) |

Manager path: 13.1, 13.2, 13.4, 13.5, 13.6. Nurse path: 13.1 to 13.7. CHW path: 13.1, 13.2, 13.3, 13.8.

**For a CMD project:** the registry would record the events that project tracks, such as strokes and deaths of adults. Verbal autopsy forms for adults are a different tool.

### Module 14: Routine home visitation and priority contact with high-risk households

| # | By the end of the module, the learner can | Type | Paths | How shown | Source |
|---|---|---|---|---|---|
| 14.1 | State the visit schedule the course teaches (11 scheduled CHW visits of 60 minutes) and what it covers from pregnancy to 24 months | K | M N C | Quiz | Handover; Budget Calculator; Behaviours by Visit (register) |
| 14.2 | Put the steps of a home visit in order | K | N C | Ordering | Learning Activities page, activity 4; Register manual |
| 14.3 | Say which households and people are high risk and why they are contacted first | K | M N C | Quiz | Manual 2005, ch. 8, "Contact with high risk groups"; Sillan 2004, Module 3, Session B |
| 14.4 | Order a due list: decide whom to visit first today | D | N C | Due list exercise | Register manual (Due list) |
| 14.5 | Recognize danger signs and refer at once | D | N C | Scenario; supervisor checklist | Register manual; Behaviours by Visit |
| 14.6 | Counsel by negotiating one small action with the family, including the people who influence the decision | D | N C | Branching scenario | Learning Activities page, activity 1; Manual 2005, ch. 7 |
| 14.7 | Carry out a full home visit to standard | S | C | Supervisor checklist; role play kit 3 | Register manual; QI checklists (library) |
| 14.8 | Set up the visit system: schedule, transport, guides, supplies, referral links and records | D | M N | Planning scenario | Ira's comment on item p of the outline; Manual 2005, ch. 7 |
| 14.9 | Use coverage of visits and of high-risk contacts to find who is being missed | D | M N | Data exercise | Manual 2005, ch. 8, "Estimate coverage" |

Manager path: 14.1, 14.3, 14.8, 14.9. Nurse path: all except 14.7. CHW path: 14.1 to 14.7.

**For a CMD project:** visits follow adults with high blood pressure or diabetes, with a different schedule and different danger signs.

**Unit test ut4** (after Module 14) draws on 13.4, 13.6, 14.4, 14.5, 14.6, 14.8, 14.9.

### Module 17: Supervision and quality assurance

| # | By the end of the module, the learner can | Type | Paths | How shown | Source |
|---|---|---|---|---|---|
| 17.1 | Describe supportive supervision and how it differs from inspection | K | M N | Quiz | Manual 2005, ch. 9, "Supervision"; TOPS 2014, Lesson 11 |
| 17.2 | Plan a supervisor's month: whom to observe, how often, and how to reach them | D | M N | Planning exercise | TOPS 2014, Lesson 11; Manual 2005, ch. 9 |
| 17.3 | Score a quality improvement and verification checklist (QIVC) by hand | D | M N | Calculation exercise | TOPS 2014, Lessons 12 and 13; QI checklists (library) |
| 17.4 | Give feedback after an observation: positives first, then the points to improve, then an agreed next step | D | N | Branching scenario; role play kit 6 | TOPS 2014, Lesson 12 |
| 17.5 | Use checklist scores across workers to decide where to put training and support | D | M N | Data exercise | TOPS 2014, Lesson 13 |
| 17.6 | Observe a worker with a checklist and give feedback to standard | S | N | Checklist completed by the manager | TOPS 2014, Lesson 12 |

**For a CMD project:** the method is the same; the checklists follow CMD tasks.

### Module 18: Reviewing vital events and coverage data and changing the approach

| # | By the end of the module, the learner can | Type | Paths | How shown | Source |
|---|---|---|---|---|---|
| 18.1 | Describe the mortality review meeting: who attends, how often, and what it produces | K | M N | Quiz | Outline of 28 November (source for module 18); Manual 2005, ch. 8, "Mortality assessment" |
| 18.2 | Read a table of deaths by cause and age and name the two most important findings | D | M N | Practice dataset | Manual 2005, ch. 8; Lecture 12 |
| 18.3 | Move from a finding to a change in the program, and say how the change will be checked | D | M N | Scenario | Lecture 12; FOCAS Haiti evaluation |
| 18.4 | Read a coverage dashboard and find the indicator and the area that need action | D | M N | Dashboard exercise | Register manual (Reports, Indicators) |
| 18.5 | Tell a real change from chance when numbers are small | D | M | Scenario | Lecture 09; Module 8 |
| 18.6 | Share results with the community and the Ministry of Health in plain terms | K | M N | Quiz | Manual 2005, ch. 8, "Share the information" |
| 18.7 | Look at their own numbers for the month and say one thing they will do differently | D | C | Spoken questions with tap answers | Register manual (My results) |

**For a CMD project:** the review looks at CMD outcomes and events.

### Module 19: Sustainability, handover, data protection and the final evaluation

| # | By the end of the module, the learner can | Type | Paths | How shown | Source |
|---|---|---|---|---|---|
| 19.1 | Say what should continue after the project and who will carry each part | K | M | Quiz | TOPS 2014, Lesson 16; Lecture 12 (Hôpital Albert Schweitzer) |
| 19.2 | Draft a handover plan to the Ministry of Health for a case | A | M | Self-checked assignment | Manual 2005, ch. 4; TOPS 2014, Lesson 16 |
| 19.3 | Judge which parts of a project a district health office can realistically take over | D | M | Scenario | Lecture 16; Sillan 2004, Module 5, Session A |
| 19.4 | State the rules for protecting household data: consent, who may see records, storage, and what is shared | K | M | Quiz | Register manual (consent; roles); thin source |
| 19.5 | Plan the final evaluation: repeat the KPC, compare mortality, and state the limits of the comparison | D | M | Scenario | Manual 2005, ch. 8, "Attributing mortality impact"; Lecture 09 |

Manager path only.

**Unit test ut5** (after Module 19) draws on 17.2, 17.3, 17.5, 18.2, 18.3, 18.4, 18.5, 19.3, 19.5.

### Module 20: Final assessment and certificate

No new competencies. The final assessment draws items from every core module the learner's path includes, and from the optional modules the learner ticked.

## Level 3: Add-on modules

### Module 11: Barrier Analysis

| # | By the end of the module, the learner can | Type | Paths | How shown | Source |
|---|---|---|---|---|---|
| 11.1 | Say what Barrier Analysis is for and when to use it | K | M N | Quiz | Kittle 2017, *A Practical Guide to Conducting a Barrier Analysis* (published; not in the library) |
| 11.2 | Write a behavior statement and define Doers and Non-doers for it | D | M N | Fix-the-statement exercise | Kittle 2017 |
| 11.3 | Name the determinants the questionnaire covers | K | M N | Matching | Kittle 2017 |
| 11.4 | Code open responses into categories | D | M N | Coding exercise with practice data | Kittle 2017 |
| 11.5 | Find the significant determinants in a results table | D | M N | Practice dataset | Kittle 2017 |
| 11.6 | Turn a significant determinant into a bridge to activities and an activity | D | M N | Scenario | Kittle 2017 |
| 11.7 | Choose which behaviors deserve a study, so that the team is not overloaded with research | D | M | Scenario | Ira's comment 26 on the outline |

Thin source: no Barrier Analysis manual is in the project or the library.

### Module 12: Positive Deviance Inquiry

| # | By the end of the module, the learner can | Type | Paths | How shown | Source |
|---|---|---|---|---|---|
| 12.1 | Explain positive deviance: some poor families have well-nourished children, and their practices can be learned | K | M | Quiz | CORE Group 2003, *Positive Deviance/Hearth: A Resource Guide* (published; not in the library) |
| 12.2 | Identify positive deviant households in a case | D | M | Case exercise | CORE Group 2003 |
| 12.3 | List the steps of an inquiry and what it produces | K | M | Ordering | CORE Group 2003 |
| 12.4 | Decide whether an inquiry is worth doing in a described setting | D | M | Scenario | CORE Group 2003 |

Thin source: as for Module 11.

### Module 15: Care Groups

| # | By the end of the module, the learner can | Type | Paths | How shown | Source |
|---|---|---|---|---|---|
| 15.1 | Define a Care Group and describe how one lesson reaches every household | K | M N C | Quiz | TOPS 2014, Lesson 2; Perry et al. 2015, Care Groups I |
| 15.2 | State the Care Group criteria, including no more than 15 households per volunteer and 6 to 16 volunteers per group | K | M N | Quiz | TOPS 2014, Lesson 3 |
| 15.3 | Judge whether a described program meets the criteria | D | M N | Scenario | TOPS 2014, Lesson 3 |
| 15.4 | Do the Care Group calculations: volunteers, groups, promoters and supervisors for a number of households | D | M N | Calculation exercise | TOPS 2014, Lesson 5 |
| 15.5 | Apply the numbering system to households, volunteers and groups | D | M N | Numbering exercise | TOPS 2014, Lesson 5 |
| 15.6 | Describe each role and what keeps volunteers motivated without pay | K | M N | Matching and quiz | TOPS 2014, Lessons 6 and 7 |
| 15.7 | Put the parts of a Care Group meeting in order and explain each | K | M N C | Ordering | TOPS 2014, Lesson 8 |
| 15.8 | Plan a volunteer's home visits: audience, timing and content | D | M N | Scenario | TOPS 2014, Lesson 9 |
| 15.9 | Score a Care Group quality checklist and plan the feedback | D | M N | Calculation exercise | TOPS 2014, Lessons 12 and 13 |
| 15.10 | Read a Care Group register and a promoter's report, and find attendance and coverage problems | D | M N | Practice dataset | TOPS 2014, Lessons 14 and 15 |
| 15.11 | Name the conditions that help Care Groups continue after a project | K | M N | Quiz | TOPS 2014, Lesson 16; Cornish et al. 2019 |
| 15.12 | Lead a Care Group lesson to standard | S | C | Supervisor checklist (QIVC); role play kit 5 | TOPS 2014, Lessons 8 and 12 |
| 15.13 | Support volunteers: follow up absences, visit with them, and collect their reports | D | C | Spoken scenario | TOPS 2014, Lessons 11 and 14 |
| 15.14 | Prepare new Care Group Volunteers with the two introductory lessons: Lesson A (her work) and Lesson B (how to teach a lesson and help a family change) | D | C | Spoken scenario | CBIO+ MCH Care Group Flipcharts (draft, December 2026), Lessons A and B |

Manager and nurse paths: 15.1 to 15.11. CHW path: 15.1, 15.7, 15.12, 15.13.

**For a CMD project:** Care Groups work the same way. On first mention the course says: CHWs (called Leader Neighbor Trainers in the Ghana CMD project) and Care Group Volunteers (CGVs, called Leader Neighbours in the Ghana CMD project).

**Unit test ut6** draws on 15.3, 15.4, 15.5, 15.8, 15.9, 15.10.

### Module 16: Community birthing centers

| # | By the end of the module, the learner can | Type | Paths | How shown | Source |
|---|---|---|---|---|---|
| 16.1 | Define maternal death and newborn death and name the main direct causes | K | M N | Quiz | CBC Training Manual; Stollak et al. 2016 |
| 16.2 | Analyze local causes of maternal deaths with the delays framework | D | M N | Case exercise | CBC Training Manual; Verbal Autopsy Forms |
| 16.3 | Name the components of respectful maternity care and explain how their absence keeps women away from facilities | K | M N | Quiz | Ira's feedback note; Stollak et al. 2016; Lievense et al. 2024 |
| 16.4 | Assess the local situation: where women give birth, why, distance, cost, and what the nearest facility offers | D | M N | Assessment exercise | RCBCA (rapid community birthing center assessment); MatrixCBC |
| 16.5 | Compare the Casa Materna model with upgrading a Ministry of Health clinic, and choose for a case | D | M N | Scenario | "Community Birthing Center: definition and description"; Stollak et al. 2016 |
| 16.6 | Explain the role of the traditional birth attendant in a community birthing center | K | M N C | Quiz | Lievense et al. 2024; Lecture 01, 28:56 |
| 16.7 | Draft a partnership plan: who is needed, what each gives, and the first three steps | A | M N | Self-checked assignment | Stollak et al. 2016; Ira's feedback note |
| 16.8 | Decide when to refer from a birthing center, in a described case, without clinical detail | D | N | Scenario | Olivas et al. 2023 (not yet read); CBC Training Manual |
| 16.9 | Help a pregnant woman and her family make a birth plan and reach a safe place to give birth | D | C | Spoken scenario | Register manual (birth plan); Behaviours by Visit |

Clinical delivery skills are outside the course.

**Unit test ut7** draws on 16.2, 16.4, 16.5, 16.8.

## Which competencies would differ in a cardiometabolic disease (CMD) project

This course uses maternal and child health examples. CBIO+ can be applied to other areas such as CMD. The Ghana CMD project is the example, and on first mention its roles are named in full: CHWs (called Leader Neighbor Trainers in the Ghana CMD project) and Care Group Volunteers (CGVs, called Leader Neighbours in the Ghana CMD project). Material from that project has not been supplied, so the notes below are proposals for review.

| Would stay the same | Would change in content | Would be replaced |
|---|---|---|
| 1.1 to 1.7, 3.1 to 3.8, 4.1, 4.2, 4.6, 5.1 to 5.6 (using the CMD side of the calculator), 6.1 to 6.9, 7.1, 7.2, 7.5, 7.6, 7.8, 9.1 to 9.7, 10.1 to 10.7, 11.1 to 11.7, 15.1 to 15.13, 17.1 to 17.6, 19.1 to 19.5 | 1.8, 2.1 to 2.6 (evidence), 4.3 to 4.5 (ratios and tasks), 7.3, 7.4, 7.7, 7.9 (who is listed), 13.1 to 13.4 (which events), 14.1 to 14.9 (schedule, danger signs, due list), 18.1 to 18.7 (which outcomes) | 8.1 to 8.7 (baseline of a CMD outcome in place of child deaths), 13.5 to 13.8 (adult verbal autopsy is a different tool), 12.1 to 12.4, 16.1 to 16.9 (not relevant to CMD) |

## Counts

| Level | Modules | Competencies | Knowledge | Decision | Applied task | Field skill |
|---|---|---|---|---|---|---|
| 1 | 1 to 4 | 28 | 17 | 10 | 1 | 0 |
| 2 | 5 to 10, 13, 14, 17 to 19 | 81 | 31 | 39 | 4 | 7 |
| 3 | 11, 12, 15, 16 | 33 | 12 | 19 | 1 | 1 |
| All | | 142 | 60 | 68 | 6 | 8 |

The counts are checked by `qa/check_items.py`, which also confirms that every competency has at least one item.

## Open questions for reviewers

- Ira: are these the right competencies for each level? What is missing, and what is not needed?
- Ira: the standard CBIO+ staffing ratios that 4.3 and 5.2 should use. The course uses the Budget Calculator's maternal and child health defaults.
- Ira and Tom: how often should a project sweep for households missed by the census (7.9)?
- Tom: confirm the placement of the seven unit tests (DECISIONS.md, entry 3).
- IGHA: agreement to the 80% pass standard and the two-level certificate.
- Barbara Muffoletto and Andrew Herrera: the Alliance's fidelity criteria.
