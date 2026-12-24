# Independent review of five lessons (24 Dec 2026)

Method: each lesson read in full from `content-src/lessons/<id>.txt`, keys cross-checked in the built JSON, statements traced to the cited sources. All CALC items and worked examples were recomputed; all are arithmetically correct. No em or en dashes, no "Home Visit Register", no money amounts, no photographs and no faith sections in any of the five.

## m05-l3 (adapting the downloaded budget)

1. **D, medium** (lines 90, 127, 143, 198). Step two says to set a line's "number of units" to zero. In the workbook that cell is usually a black formula (sample workbook D38 `=$B$17`; export code `l.qf`). Typing zero there destroys a formula, which lines 57, 93 and 160 warn against. The blue input on a line is the unit cost, and the CBIOtools README speaks of setting unit costs to zero. Teach "set the unit cost to zero".
2. **C, medium** (125-132). ORDER item: steps 2, 3 and 4 (remove, add, account codes) have no necessary order. The explanation justifies only steps 1, 5 and 6, and the lesson's own `unverified:` line says the sequence was invented. A learner who puts "add" before "remove" is marked wrong.
3. **D, low** (63, 70, 171). The lesson says "the Alliance" without defining it here; the sheet's column reads "Cost to IGHA". Other sheet labels also differ from the lesson's words ("Paid/stipended CHWs/CHVs", "Contingency / FOREX reserve", "# units").
4. **B, low** (118). Quarterly comparison of spending and "underspending is a warning sign" are not in manual chapter 9 (`cbio-manual-2005-full.txt` line 4871 says only to review financial reports against goals) and are not in the `unverified:` lines.
5. **C, low**. Keyed option is by far the longest at 28, 180, 192, 198, 222.
6. **E, low** (115, 118). "A budget is not finished... It is a plan" and "a warning sign, not a saving" use the "not X, it is Y" pattern. Script is 1,870 words against the STYLE target of about 2,600.

Verified correct: two sheets, blue inputs, drivers, line formula, field kits = CHWs + promoters, subtotal `SUM` range behavior, Settings as fixed copies, buttons.

## m10-l3 (planning the KPC by hand)

1. **A, medium** (116, 206-211). "Ira Stollak names transport as a line that teams forget." In the Zoom record (`zoom-condensed.txt`, 17:20:09) he says only to factor in the means of transport and fuel. Nothing about forgetting. The MCQ at 206 is keyed on this, and its own explanation does not support the stem.
2. **B, medium** (122). "Published guidance and Ira agree... KPC surveys are costly." Ira's comment 6 says so. The cited SPRING summary (fetched today) says only that cost varies by survey and lists kinds of expense.
3. **C, medium** (129-133). Third field "Days in the field, rounded up = 5", tolerance 0. Line 68 teaches adding a spare day (five become six) and the explanation ends "Add one spare day". A learner answering 6 is marked wrong. Add "before spare days", as line 176 does.
4. **D, low** (59, 65-66). The formula divides by "number of interviewers". With pairs it must be the number of teams (the Kenya comparison at 56 uses teams). Not stated.
5. **B, low** (41, 81, 83). "A pair is safer and makes fewer errors", "office staff, students, or staff from a neighboring project", and health officials' "trust in the results" were not found (searched "pair", "student", "neighbo", "trust" in the Register manual, work plan, Zoom and notes).
6. **B, low** (164). The what-if lets CHWs interview in other areas. Register manual line 939 says KPC interviews are recorded by census pairs only, never CHWs or volunteers. Not flagged.
7. **C, low**. 135: the key contains its own calculation. 218-223: explanation does not explain the key. Longest keys at 180, 192, 198, 219.
8. **D, low**. "The manual's warning" (54) names no manual and none is cited; "field test" and "tabulate" undefined; "has a price" (39) is a money metaphor.

## m14-c2 (CHW: danger signs)

1. **C, high** (125, 143, 152, 160; also 69, 120, 148). The green tick icon `{check}` appears only on wrong options, and the red cross `{cross}` is on the correct option at 160 but on wrong options elsewhere (`docs/app.js` lines 55-56). In a listen-and-tap lesson the pictures tell the learner the wrong thing.
2. **A, medium** (76-84, 98). "Here are the danger signs" for a new baby omits "Severe chest in-drawing" (Register `index.html` line 457 lists nine). Unlike the child slide, nothing says the register lists more. The mother-after-birth list omits two of six signs (line 456). The `unverified:` line covers the child list only.
3. **B, medium** (132). "Not sure: tell your supervisor now. If you cannot reach her, send the family." Not in the sources; the manual (line 547) says a volunteer "should not wait for the CHW". Safer order: send first, then tell.
4. **D, medium** (34, 59, 83, 96, 98). "Fits", "the cord", "pus", "her waters have broken", "discharge" and "rehydration drink" are unexplained for grade 4 to 5 second-language listeners. The Register says ORS.
5. **B, low** (110, 163-166). "Go back the same day or the next day" is a keyed item. Manual 4.5 gives no timing; m14-l2 lists it as unverified, this lesson does not.
6. **A, low** (2). Breath counting and "do not treat" are in manual section 4.9, not 4.10.
7. **C, low**. Six of eleven items have two options. The calendar icon stands for "one minute" (147).
8. **E, low**. 879 words against the 1,100 to 1,500 target.

Verified correct: breathing cut-offs, all eight pregnancy signs, dehydration signs, child signs named.

## m16-l1 (deaths, causes, four delays)

1. **B, medium** (56). "A woman can bleed to death in two hours." Not found (searched "two hours", "2 hours", "bleed" in the notes, the 2016 paper, lectures, Zoom).
2. **B, low** (103, 206-211). "Deaths in a facility point to the fourth delay." The definition notes say only to map where deaths occur, and that the complications register shows women arriving too late. Stated as a rule and keyed.
3. **A, low** (51, 57, 187). "Born too early or too small": the source names complications of prematurity only.
4. **B, low** (45, 48, 106). The stillbirth definition is in no cited source (Lecture transcript line 3310 adds six months of gestation). "Most deaths happen during birth or the hours and days after" (keyed at 188) and the near-miss advice were not found in cited sources.
5. **D, low** (101, 9, 100). "What the course decided in Module 8" is drafting language. The `unverified:` line says "three sources" where the lesson teaches five steps. "Systems analysis" undefined.
6. **C, low**. Longest key at 27, 122, 159, 195, 213. Distractors at 178-180 and 184-186 ("Old age", "Measles") are not plausible. Try-it key (27) merges delays 1 and 2 while the stem reads as a transport delay.

Scenario: the good path is the best choice by the lesson. 338, the WHO definition and "woman not the final decision maker" verified.

## m16-l4 (two models)

1. **A, medium** (107, 110, 225). "None of them died." The paper (`lib-casas-maternas-2016.txt` lines 885-887) reports no maternal deaths, but 3 stillbirths and 1 newborn death among the 19 referrals. Lesson 1 of this module counts both. Say so.
2. **C, medium** (166-237). Distractors are not plausible ("The view", "The color of the roof", "Move the villages", "Painting the walls", "It is a pharmacy") and the key is far the longest at 167, 179, 185, 191, 209, 215, 227.
3. **B, low** (113). "A senior nurse or doctor guiding them by telephone" was not found (searched "telephone", "phone", "guid"). I had only notes of the definition document, not its full text.
4. **A, low** (64, 140). "More than doubled" presents a one-year comparison of partner and non-partner communities (lines 59-61) as an effect. "Nearby" is not in the abstract.
5. **D, low**. "Stabilize" (36, 45) and "auxiliary nurses" (151) undefined.
6. **E, low**. 1,350 words against about 2,600 (m16-l1: 1,375; m10-l3: 1,554).

Scenario: the good path matches the lesson's table and what-if. Verified: 6 to 15 communities, 2,500 to 3,500 people, land and labor, committee tasks, 118 and 19 (16.1 percent), 70 and 30 percent, satellite telephone, 30 minutes.

## Most important fixes

1. m14-c2: remove tick and cross icons from answer options, or make them neutral.
2. m14-c2: add "severe chest in-drawing" to the newborn list, or say the register lists more.
3. m16-l4: correct "None of them died" (no mother died; 3 stillbirths, 1 newborn death).
4. m05-l3: change "set the number of units to zero" to "set the unit cost to zero".
5. m10-l3: remove or reword the "teams forget transport" attribution and its MCQ.
6. m10-l3: label the practice field "before spare days".
7. m14-c2: reverse the "not sure" advice (send first) and explain "fits", "cord", "waters", "discharge".
8. m05-l3: replace or loosen the ORDER item.
9. m16-l4 and m16-l1: rewrite implausible distractors and shorten keys.
10. m16-l1 and m10-l3: source or flag "two hours", "KPC surveys are costly" (published guidance), and the stillbirth definition.
