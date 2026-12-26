# Edits to the shared review document

Written by the daily check described in `review/SYNC.md`. Newest check first.

## Where editing stands

- Last check: 26 December 2026, 06:30 UTC (07:30 at UTC+1). It was the first daily check. It read all 24 tabs from their stored revisions.
- Tab changed by a person since the last check: Module 1 only (revision 1 to 248). Its most recent change by a person (revision 247) is in the CHW lesson "What CBIO+ is" [m01-c1], Slide 10, "Practice: Match the three parts" [m01-c1 s10], in the explanation of exercise 1, which now begins "A Care Group Volunteer learns a lesson in her group. Then she promotes healthy behaviors based on that lesson". Link: https://claude.ai/artifact/Lw5ZXF6uN9PiEoQDXU8uNy#7ac4da50-44d1
- Point furthest along in the course edited so far: the same slide, [m01-c1 s10], near the end of Module 1. No tab after Module 1 holds an edit by a person.
- The tools give no name for the person who made a change, no time of day, and no order between tabs. The block ids show two editing sessions in Module 1: one made the changes in lesson m01-l1 and the other made the changes in lesson m01-c1.
- Changes applied to the course in this check: 5 changed passages (6 changes of wording). Waiting for a decision: 1. Open suggestions: 0. New comments: 0.
- Slides recorded again in this check: 2 (m01-l1 s01, m01-c1 s08). Slides waiting to be recorded again: 0. ElevenLabs credits that remain: 238,963 of 610,000.

## Waiting for a decision

1. **[m01-c1 s10], exercise 1: the voice and the screen now differ** (found 26 December 2026). The editor changed the correct answer to "She promotes healthy behaviors with the families near her home". The change was applied as written. The narration of the slide was not edited and still reads the answers as "The first answer is: she teaches the families near her home." `qa/check_items.py` reports: "m01-c1 s10: the narration reads the answers, but not this answer as the screen shows it". To make the voice match, change that sentence of the narration in the Module 1 tab. The next check will then apply it and record the slide again.

## Comments to read

None.

## Changes applied, by check

### 26 December 2026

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
| 2026-12-26 | Module 1 (by a person). Modules 4, 6, 7, 13, 14, 15, 16 and 18 hold only Claude's additions of 25 December | 5 passages (6 changes of wording) | 1 | 0 | 2 (both recorded again) | First daily check. Applied on m01-l1 s01 and s03 and m01-c1 s08 and s10. Waiting: on m01-c1 s10 the voice still reads the old first answer. Checks: build, text and links passed; items reports that one difference; both lessons ran and passed. 926 credits used, 238,963 remain. |
| 2026-12-26 | Module 15 (by Claude) | 0 | 0 | 0 | 0 | Claude added the new lesson m15-c4 ("Preparing new volunteers: Lessons A and B") before the unit test, and slide 3a of m15-l4 after slide 3, to the Module 15 tab (decision 60). The course has the same words. Each addition has a paragraph in bold, "Added on 26 December 2026", which explains it and is not course text. |
| 2026-12-25 | Module 7 (by Claude) | 0 | 0 | 0 | 0 | Claude added the Register version of m07-c1 (slides s01r to s13r), slide s13p of m07-c2 and the paper version of m07-c3 (slides s01p to s13p), with the new check questions, at the end of each of those lessons in the Module 7 tab (decision 59). The course has the same words. Each addition begins with a paragraph in bold, "Added on 25 December 2026" or "Added to the knowledge check", which explains it and is not course text. The lesson headings in the tab still show the old titles of m07-c1 and m07-c3. |
| 2026-12-25 | Modules 1, 4, 6, 7, 13, 14, 15, 16 and 18 (by Claude) | 0 | 0 | 0 | 0 | Claude added 16 passages headed "Narration for exercise 2" to these tabs, one for each CHW slide with a second question (decision 56). The course already has the same words, so the daily check will find them unchanged (`doc_locate.py` score 1.00). The stored `rev` of these tabs was left as it was, so that edits made by people before this are still read. |
| 2026-12-25 | Modules 4 and 5 (by Claude) | 0 | 0 | 0 | 0 | Set up. The only changes in the document were the dollar figures of the three budget exercises, written by Claude to match the course (decision 52). |
