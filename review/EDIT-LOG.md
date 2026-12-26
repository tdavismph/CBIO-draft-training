# Edits to the shared review document

Written by the daily check described in `review/SYNC.md`. Newest check first.

## Where editing stands

- Last check: 26 December 2026, 16:40 UTC (17:40 at UTC+1). It was the second check of the day and was started by hand. It read all 24 tabs from their stored revisions.
- After the check, at about 16:55 UTC, Claude made nine changes in the Module 1 tab that Tom Davis asked for in the same session (revisions 1139 to 1148), and the same changes in the course. They are listed below under "26 December 2026, changes Tom Davis asked for after the second check". These are not an editor's place in the text.
- Tab changed by a person since the first check: Module 1 only. All the changes are in the manager lesson "What CBIO is" [m01-l1], from Slide 3 to the knowledge check on Slide 14.
- Most recent change by a person (revision 1138): Slide 7, "The CBIO cycle" [m01-l1 s07], in the narration, which begins "The work of a CBIO program follows a cycle." The last word typed there is "Identify", in "Four. Identify the resources available." Link: https://claude.ai/artifact/Lw5ZXF6uN9PiEoQDXU8uNy#7ac4da50-44d1
- Furthest point reached in this round of editing: the knowledge check of the same lesson [m01-l1 s14]. Exercise 8 was changed (revisions 1126 and 1129) and the question of Exercise 9 was touched and left with the same words (revision 1119). After that the editor went back to Slide 7. The next lesson, "What CBIO+ adds: Care Groups and community birthing centers" [m01-l2], holds no edit yet.
- Point furthest along in the course edited so far: [m01-c1 s10], near the end of Module 1, edited before the first check. No tab after Module 1 holds an edit by a person.
- The tools give no name for the person who made a change, no time of day, and no order between tabs. The ids of the typed text show that one editing session made all the changes read in the second check.
- Changes applied to the course in the second check: 22 changed passages (34 changes of wording), all in m01-l1. Changes made afterwards at Tom Davis's request: 9 passages (10 changes of wording). Waiting for a decision: 0. Open suggestions: 0. New comments: 0.
- Slides recorded again on 26 December: 2 at the first check, 7 at the second (m01-l1 s03, s04, s05, s07, s09, s10 and s12), and 2 after the corrections (m01-c1 s10, and m01-l1 s05 for the second time). Slides waiting to be recorded again: 0. ElevenLabs credits that remain: 187,939 of 610,000.

- Later on 26 December, at about 22:05 UTC, Claude changed one more passage in the Module 1 tab at Tom Davis's request, and the course with it: [m01-l3 s03], the diagram line and the narration on the disease-oriented kind of public health work (document revisions 2602 and 2603; decision 67). The recording of that slide was removed and the slide is on `review/rerecord-list.md`. The stored revision of the Module 1 tab was left at 1148, because the tab also holds changes by a person that no check has read yet (revisions 1149 to 2601, in m01-l2 and the start of m01-l3). The next check will read those, and will find that the course already has the words of [m01-l3 s03].

## Waiting for a decision

None. The point from the first check is closed: on 26 December Tom Davis asked Claude to change the narration of [m01-c1 s10], and it now reads the first answer as the screen shows it, "she promotes healthy behaviors with the families near her home". `qa/check_items.py` reports 0 problems.

Two lines elsewhere in Module 1 still use wording that the edits to m01-l1 replaced. They are in lessons that no editor has reached yet and were left as they are:

- [m01-l2 s01], narration (the recap of the first lesson): "Census-based means every household takes part." A change here needs a new recording of that slide.
- [m01-l3 s10], Exercise 2, flip card: "Every household in the program area is listed and takes part".

## Comments to read

None.

## Changes applied, by check

### 26 December 2026, about 22:05 UTC: one change Tom Davis asked for in another session

| Slide | Kind of line | Was | Now |
|---|---|---|---|
| [m01-l3 s03] | Diagram (compare), first column | One disease or condition, Planned from the top, Example: an immunization campaign | One purpose: a chosen disease, condition or service; Planned from the top; Examples: a tuberculosis program, a vaccination campaign |
| [m01-l3 s03] | Narration | It aims to control one disease or condition. Immunization campaigns and programs against tuberculosis or HIV are examples. | It has one purpose: to control a chosen disease or condition, or to deliver one chosen service. Programs against tuberculosis or HIV are examples. So are vaccination campaigns and family planning programs. A vaccination campaign may protect against several diseases, but it is still one service, with its targets set from the top. |

Made in the document and in the course together. The first column of the diagram now separates its three points with semicolons, because the first point holds a comma. The same change was made in the CMD course (tdavismph/CBIO-CMD-Draft-Training).

### 26 December 2026, changes Tom Davis asked for after the second check (about 16:55 UTC)

Tom Davis read the report of the second check and asked Claude, in the same session, to make these changes. Claude made each one in the Module 1 tab of the document (revisions 1139 to 1148) and in the course. Where new words were needed, they are Claude's, taken from the words the editor had used on the same slide or in the same lesson. The daily check itself still never edits a module tab.

| Lesson and slide | Kind of line | Was | Now | Why |
|---|---|---|---|---|
| m01-c1 s10 | Narration | "The first answer is: she teaches the families near her home." | "The first answer is: she promotes healthy behaviors with the families near her home." | The voice now reads the answer as the screen shows it. |
| m01-l1 s03 | Diagram (compare) | "The program checks if and how health is improving. In high-mortality areas it counts deaths or estimates ..." | "The program checks if and how health is improving, In high-mortality areas it counts deaths or estimates ..." | The full stop was a typing error. The right-hand column has three points again. |
| m01-l1 s05 | Narration | "another that he now thinks belong at the start: service coverage , especially" | "another that he now thinks belongs at the start: service coverage, especially" | Both were typing errors. |
| m01-l1 s07 | Diagram (cycle) | "Count the resources" | "Identify the resources" | To match the narration of s07 and the exercise on s11. |
| m01-l1 s09 | Words on the slide | "Finds every pregnancy, birth and death" | "Identifies and records every pregnancy, birth and death" | To match the narration of s09 ("identify and record vital events"). |
| m01-l1 s14 | Exercise 1 (fill in the blank) | "___ household in the program area is listed and takes part." | "___ household in the program area is listed and reached." | To match slide 3 ("is listed and reached"). |
| m01-l1 s14 | Exercise 2 (match), meaning of "Census-based" | "Every household in the program area is listed and takes part" | "Every household in the program area is listed and reached" | The same. |
| m01-l1 s14 | Exercise 9, wrong answer | "They find every pregnancy, birth and death" | "They identify and record every pregnancy, birth and death" | To match the narration of s09. |
| m01-l1 s14 | Exercise 9, explanation | "and find vital events." | "and identify and record vital events." | The same. |
| Module 1 job aid (`content-src/print/jobaid-m01.md`; not in the review document) | Three lines | "is listed and takes part", "Count the resources available", "Visits find every pregnancy, birth and death" | "is listed and reached", "Identify the resources available", "Visits identify and record every pregnancy, birth and death" | To match the lesson. |

Not changed: the second line on m01-l1 s03, "Impact-oriented: the program measures whether health improved". The narration of that slide still says the program "checks whether the health of those people has improved", so the two agree.

Checks after these changes: build passed (80 lessons). `qa/check_text.py`: 0 files with a problem (m01-l1 6.0 against 9.0, m01-c1 2.7 against 5.5). `qa/check_items.py`: 0 problems. `qa/check_links.py`: 0 missing of 1,430. Lessons m01-l1 and m01-c1 were run from start to finish in a browser and passed. Slides 3 and 7 of m01-l1 were looked at in a browser: the diagram on slide 3 shows three points on the right, and the cycle on slide 7 shows "Identify the resources". Every block of the tab that changed after revision 1138 was read back and has the same words as the course.

Recordings: m01-c1 s10 and m01-l1 s05 were recorded again (model `eleven_multilingual_v2`, voice `dInDfi2rwzYkrgMV18kn`, one take each, 708 credits; 188,647 credits before, 187,939 after). Slide m01-l1 s05 had been recorded at the second check 20 minutes earlier, so that take (564 credits) was replaced. `narr_stale.py` reports 0 stale. `narr_loudness.py --check` lists nothing (1,084 recordings). Nobody listened to these two recordings before they went into the course.

### 26 December 2026, second check (16:40 UTC)

All in lesson m01-l1, "What CBIO is". The narration of a slide counts as one passage, and each row below is one change of wording inside it.

| Lesson and slide | Kind of line | Course had | Document has (applied) |
|---|---|---|---|
| m01-l1 s03 | Words on the slide | "Census-based: every household takes part" | "Census-based: every household is listed and reached" |
| m01-l1 s03 | Diagram (compare) | "Every household takes part" | "Every household is reached" |
| m01-l1 s03 | Diagram (compare) | "The program checks if and how health is improving, In high-mortality areas it counts deaths or estimates other impact like DALYs" | "The program checks if and how health is improving. In high-mortality areas it counts deaths or estimates other impact like disability-adjusted life years averted (called DALYs) which combine years of life lost due to premature death and years lived with disability." |
| m01-l1 s03 | Narration | "Measure whether health got better." | "Measure whether health is getting better." |
| m01-l1 s04 | Narration | "and each has a say. This is hard for programs paid for from outside" | "and each is taken into account in the program design. This is sometimes hard for programs paid for from outside" |
| m01-l1 s05 | Words on the slide | "Immunization and family planning" | "Service coverage, especially Immunization and family planning" |
| m01-l1 s05 | Narration | "He adds two more that he now thinks belong at the start: how many children are immunized" | "He adds another that he now thinks belong at the start: service coverage , especially how many children are immunized" |
| m01-l1 s05 | Narration | "A project on a different health problem" | "A project focused on a different health problem" |
| m01-l1 s05 | Narration | "how many adults have it under control." | "how many adults have it under control and the decrease in average systolic blood pressure, the top number." |
| m01-l1 s06 | Words on the slide | "Epidemiological priorities: frequent, serious, preventable or treatable" | "Epidemiological priorities: the most frequent, serious, preventable or treatable conditions" |
| m01-l1 s06 | Diagram (compare) | "Most frequent, Serious, Readily preventable or treatable, Found from local data" | "The most frequent, Serious, Readily preventable or treatable conditions, Found from local data" |
| m01-l1 s07 | Narration | "Four. Count the resources available." | "Four. Identify the resources available." |
| m01-l1 s07 | Narration | "because the community's health problems will have changed." | "because the community's health problems will have changed, and their priorities may have changed, as well." |
| m01-l1 s09 | Narration | "many people thought it was laughable" | "many people thought it was impractical" |
| m01-l1 s09 | Narration | "They build trust." "They carry services to the home." | "First, they build trust." "Second, they carry services to the home." |
| m01-l1 s09 | Narration | "visitors also immunize children, check their growth" | "visitors also immunize children in the home, check their growth" |
| m01-l1 s09 | Narration | "They find vital events." | "Third, they identify and record vital events." |
| m01-l1 s09 | Narration | "so that the program learns how each one ended." | "so that the program learns how each one ended, and can encourage pregnant women to seek antenatal care early on." |
| m01-l1 s10 | Words on the slide | "The method can take on new health problems" | "Over time,  new health problems can be taken on" |
| m01-l1 s10 | Narration | "Three are useful to remember." | "Three are the most useful to remember." |
| m01-l1 s10 | Narration | "how to spend their time." | "how to spend their time and resources." |
| m01-l1 s10 | Narration | "Third, the method can take on new problems." | "Third, new problems can be taken on over time." |
| m01-l1 s10 | Narration | "every household, measured results, local priorities and partnership." | "reach every household, measure results, address local priorities and ensure partnership." |
| m01-l1 s11 | Exercise 1 (put in order), step 4 | "Count the resources available" | "Identify the resources available" |
| m01-l1 s12 | Narration | "Here is a second practice." | "Here is a second practice exercise." |
| m01-l1 s12 | Exercise 1 (sort), epidemiological priority | "The death register shows that pneumonia caused the most child deaths last year." | "The vital events register shows that pneumonia caused the most child deaths last year." |
| m01-l1 s12 | Exercise 1 (sort), epidemiological priority | "Records show that many newborn deaths happen in the first week of life." | "Records show that many child deaths happen in the first week of life." |
| m01-l1 s13 | What if (national figures) | "What is true for the country may not be true for your area." | "What is true for the country as a whole may not be true for your area." |
| m01-l1 s13 | What if (too much work) | "Module 4 shows how volunteers share it." | "Module 4 shows how volunteers can help share the load." |
| m01-l1 s14 | Exercise 5, explanation | "What is true for a country may not be true" | "What is true for a country as a whole may not be true" |
| m01-l1 s14 | Exercise 7, wrong answer | "The census is thrown away and a survey replaces it" | "The census is no longer used and a survey replaces it" |
| m01-l1 s14 | Exercise 7, explanation | "so the diagnosis is repeated. Lecture 01 gives five to seven years." | "so the diagnosis is repeated, often every five to seven years." |
| m01-l1 s14 | Exercise 8, correct answer | "a very large sample to measure deaths" | "a very large sample to measure death rates" |
| m01-l1 s14 | Exercise 8, wrong answer | "Families refuse to answer" | "Families may refuse to answer" |

Changed in the document and the same as the course, so nothing was done: the correct answer of Exercise 1 on m01-l1 s02, the correct answer of Exercise 3 on m01-l1 s14, and the question of Exercise 9 on m01-l1 s14.

Checks after these changes: build passed (80 lessons; the count includes lesson m15-c4, which another session added while this check ran). `qa/check_text.py`: 0 files with a problem (reading level of m01-l1 is 6.0 against a limit of 9.0; no em dash, no money amount). `qa/check_items.py`: 1 problem, the one from the first check that is listed under "Waiting for a decision" (m01-c1 s10). `qa/check_links.py`: 0 missing of 1,430. Lesson m01-l1 was run from start to finish in a browser, before the recording, after it, and once more on top of the other session's commit, and passed each time (15 slides, 12 activities). Slide 3 was looked at in a browser at desktop and phone width: the diagram shows whole, with the long point in the right-hand column. No budget exercise and no test changed, so `check_budget.mjs` and `run_tests.mjs` were not run.

Recordings: the recordings of m01-l1 s03, s04, s05, s07, s09, s10 and s12 were removed and all seven slides were recorded again in the same check (model `eleven_multilingual_v2`, voice `dInDfi2rwzYkrgMV18kn`, one take each, one run, 3,466 credits; 192,113 credits before, 188,647 after). `narr_stale.py` reports 0 stale. `narr_loudness.py --check` lists nothing (1,084 recordings, none silent, none off the course loudness). Nobody listened to these seven recordings before they went into the course.

Credits: the first check of the day left 238,963 credits. This check found 192,113 before it recorded anything, so 46,850 credits were used between the two checks by something other than the daily check. Of these, 2,930 are the recording of the new lesson m15-c4 and slide 3a of m15-l4, listed in `tools/narration-runs.md`. About 43,920 credits have no record in the repository.

Another session at work. While this check ran, another Claude session pushed a commit to `main` at 16:34 UTC: the new CHW lesson m15-c4, "Preparing new volunteers: Lessons A and B", and slide 3a of m15-l4. This check was rebuilt on top of that commit, and every check above was run again on the combined course. Two points follow from it:

- That session also added the new lesson and the new slide to the Module 15 tab of the document (now revision 3). This check had read the tab at revision 2, and the stored revision stays 2. The next check will read those additions and compare them with the course.
- `DECISIONS.md` now has two rows numbered 60: the first daily check, and the new lesson m15-c4. Both were left as they are, because other files refer to "decision 60" for the new lesson. The row for this check is 61.

Notes for the editors, as written at the second check. No check failed on these points, and nothing was changed because of them at the time. The notes on the diagram of s03, the narration of s05 and the lines "not edited" on s07, s14 and s09 were dealt with afterwards (see the section above). The other notes still stand.

- m01-l1 s03, diagram. The comma after "improving" became a full stop. Commas separate the points of a diagram, so the right-hand column now has two points where it had three, and the second point is 41 words long. It was applied as written. To keep three points, put the comma back.
- m01-l1 s05, narration. The text has a space before a comma ("service coverage , especially") and reads "He adds another that he now thinks belong at the start". Both were kept as typed. The space shows in the subtitle. On the same slide the words on the slide read "Service coverage, especially Immunization and family planning", with a capital I.
- m01-l1 s10, words on the slide. "Over time,  new health problems" has two spaces. A browser shows them as one.
- Lines that were not edited and now differ from the edited ones. They were left as they are:
  - m01-l1 s07: the cycle diagram still shows "Count the resources". The narration and the exercise on s11 now say "Identify". The printed job aid for Module 1 (`content-src/print/jobaid-m01.md`) also says "Count the resources available". The job aid is not in the review document.
  - m01-l1 s03: the second line on the slide still reads "Impact-oriented: the program measures whether health improved".
  - m01-l1 s14: Exercise 1 and Exercise 2 still say that every household "is listed and takes part". Slide 3 now says "is listed and reached".
  - m01-l1 s09: the words on the slide still read "Finds every pregnancy, birth and death". On s14, Exercise 9 still has the answer "They find every pregnancy, birth and death" and the explanation "find vital events". The narration of s09 now says "identify and record vital events".
- Terms. "DALYs" is now explained on m01-l1 s03. It has no glossary entry. "Service coverage" and "systolic blood pressure" (m01-l1 s05) have no glossary entry. "Antenatal care" (m01-l1 s09) has one. m01-l1 s12 now says "vital events register"; the glossary entry is "Vital events registry".
- Sources. Several edited sentences on s05, s07 and s09 stand in passages that the lesson attributes to Dr. Perry's Lecture 01 ("He adds another", "and their priorities may have changed", "encourage pregnant women to seek antenatal care early on"). They were not checked against the transcript. The explanation of Exercise 7 on s14 no longer names Lecture 01 for "five to seven years"; the lesson's `unverified:` line on that figure was left as it is.

### 26 December 2026, first check (06:30 UTC)

| Lesson and slide | Kind of line | Course had | Document has (applied) |
|---|---|---|---|
| m01-l1 s01 | Narration | "which you will meet in the next lesson" | "which you will learn about in the next lesson" |
| m01-l1 s01 | Narration | "The same ideas apply to other health problems, and we will say so when it matters." | "The same ideas apply to other health problems that can be addressed with CBIO+ like hypertension and diabetes, and we will say so when it matters." |
| m01-l1 s03 | Diagram (compare) | "The program checks whether health improved, In high-mortality areas it counts deaths" | "The program checks if and how health is improving, In high-mortality areas it counts deaths or estimates other impact like DALYs" |
| m01-c1 s08 | Narration | "She visits the homes near her. She has about 8 to 15 homes. She teaches each family the same lesson." | "She visits the homes near her and meets with the caregivers in those homes in a group meeting, the Neighbor Group meeting (also called a Neighbor Circle meeting in some projects). She has about 8 to 15 homes. She promotes healthy behaviors with each family following the same lesson that she was taught by the Care Group Promoter." |
| m01-c1 s10 | Exercise 1, correct answer | "She teaches the families near her home" | "She promotes healthy behaviors with the families near her home" |
| m01-c1 s10 | Exercise 1, explanation | "Then she teaches it to the families near her, about 8 to 15 homes." | "Then she promotes healthy behaviors based on that lesson to the families near her, about 8 to 15 homes." |

Checks after these changes: build passed (79 lessons). `qa/check_text.py`: 0 files with a problem (reading level of m01-c1 is 2.7 against a limit of 5.5, of m01-l1 5.8 against 9.0; no em dash, no money amount). `qa/check_items.py`: 1 problem, the one listed above under "Waiting for a decision". `qa/check_links.py`: 0 missing of 1,413. Both lessons were run from start to finish in a browser and passed (m01-l1: 15 slides, 12 activities; m01-c1: 13 slides, 10 activities). No budget exercise and no test changed, so `check_budget.mjs` and `run_tests.mjs` were not run.

Recordings: the recordings of m01-l1 s01 and m01-c1 s08 were removed and both slides were recorded again in the same check (model `eleven_multilingual_v2`, voice `dInDfi2rwzYkrgMV18kn`, one take each, 926 credits; 239,889 credits before, 238,963 after). `narr_stale.py` reports 0 stale. `narr_loudness.py --check` lists nothing (1,068 recordings, none silent, none off the course loudness). Nobody listened to these two recordings before they went into the course.

Notes for the editors. No check failed on these points, and nothing was changed because of them:

- Three terms now appear in the course only in the edited passages, with no definition and no glossary entry: "DALYs" (m01-l1 s03), "Care Group Promoter" (m01-c1 s08) and "Neighbor Circle" (m01-c1 s08). `STYLE.md` asks that each term be defined on first use and added to the glossary.
- The glossary defines "Neighbor Group" as "The households that one Care Group Volunteer visits." The new narration of m01-c1 s08 uses "Neighbor Group meeting" for a group meeting of caregivers.
- The words on slide m01-l1 s03 still read "Impact-oriented: the program measures whether health improved", and the words on slide m01-c1 s08 still read "Volunteers teach their neighbors." They were not edited, so they were left as they are.
- The other tabs whose revision moved hold only the passages that Claude added on 25 December (Modules 4, 6, 13, 14, 15, 16 and 18: "Narration for exercise 2"; Module 7: the same, and the Register and paper versions of m07-c1, m07-c2 and m07-c3). Every one of these passages was compared with the course and has the same words.
- In the guide tab the paragraph that explains the daily check moved from revision 6 to revision 17. Its words are the same as before.

## Checks

| Date | Tabs changed | Applied | Waiting | Suggestions open | Recordings removed | Notes |
|---|---|---|---|---|---|---|
| 2026-12-26 (after the second check, about 16:55 UTC) | Module 1 (by Claude, at Tom Davis's request, revision 1138 to 1148) | 9 passages (10 changes of wording), made in the document and the course together | 0 | 0 | 2 (both recorded again) | Not a check. The narration of m01-c1 s10 was brought into line with the screen; two typing errors on m01-l1 s03 and s05 were corrected; unedited lines on m01-l1 s07, s09 and s14 and in the Module 1 job aid were aligned with the edited ones. Checks: build, text, items (0 problems) and links passed; both lessons ran and passed. 708 credits used, 187,939 remain. |
| 2026-12-26 (second check, 16:40 UTC, started by hand) | Module 1 (by a person, revision 248 to 1138) | 22 passages (34 changes of wording) | 1 (from the first check) | 0 | 7 (all recorded again) | Applied on m01-l1 s03 to s14. Three changed blocks had the same words as the course. Checks: build, text and links passed; items reports only the difference on m01-c1 s10 from the first check; the lesson ran and passed. 3,466 credits used, 188,647 remain. 46,850 credits were used outside the daily check between the two checks of the day; 2,930 of them are the recording of m15-c4, and about 43,920 have no record in the repository. Rebuilt on top of the commit that added lesson m15-c4, which another session pushed while this check ran. |
| 2026-12-26 | Module 15 (by Claude) | 0 | 0 | 0 | 0 | Claude added the new lesson m15-c4 ("Preparing new volunteers: Lessons A and B") before the unit test, and slide 3a of m15-l4 after slide 3, to the Module 15 tab (decision 60). The course has the same words. Each addition has a paragraph in bold, "Added on 26 December 2026", which explains it and is not course text. |
| 2026-12-26 (first check, 06:30 UTC) | Module 1 (by a person). Modules 4, 6, 7, 13, 14, 15, 16 and 18 hold only Claude's additions of 25 December | 5 passages (6 changes of wording) | 1 | 0 | 2 (both recorded again) | First daily check. Applied on m01-l1 s01 and s03 and m01-c1 s08 and s10. Waiting: on m01-c1 s10 the voice still reads the old first answer. Checks: build, text and links passed; items reports that one difference; both lessons ran and passed. 926 credits used, 238,963 remain. |
| 2026-12-25 | Module 7 (by Claude) | 0 | 0 | 0 | 0 | Claude added the Register version of m07-c1 (slides s01r to s13r), slide s13p of m07-c2 and the paper version of m07-c3 (slides s01p to s13p), with the new check questions, at the end of each of those lessons in the Module 7 tab (decision 59). The course has the same words. Each addition begins with a paragraph in bold, "Added on 25 December 2026" or "Added to the knowledge check", which explains it and is not course text. The lesson headings in the tab still show the old titles of m07-c1 and m07-c3. |
| 2026-12-25 | Modules 1, 4, 6, 7, 13, 14, 15, 16 and 18 (by Claude) | 0 | 0 | 0 | 0 | Claude added 16 passages headed "Narration for exercise 2" to these tabs, one for each CHW slide with a second question (decision 56). The course already has the same words, so the daily check will find them unchanged (`doc_locate.py` score 1.00). The stored `rev` of these tabs was left as it was, so that edits made by people before this are still read. |
| 2026-12-25 | Modules 4 and 5 (by Claude) | 0 | 0 | 0 | 0 | Set up. The only changes in the document were the dollar figures of the three budget exercises, written by Claude to match the course (decision 52). |
