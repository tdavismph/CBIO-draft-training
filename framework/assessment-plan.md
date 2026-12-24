# CBIO+ course: assessment plan

Draft of 24 December 2026. It follows the outline of 28 November ("Assessment and certificates") and Ira Stollak's feedback note. The pass standard and the two-level certificate still need IGHA's agreement.

## Why the course assesses

Assessment has two purposes. The learner finds mistakes and learns from them while moving through the course. CBIO-IGH and IGHA can also stand behind the certificate. For this reason most assessment happens inside the lessons, with feedback after every answer, and only a small part is held back for unit tests.

## What is assessed, and how

| Competency type | Where it is assessed | How it is scored |
|---|---|---|
| Knowledge (K) | The knowledge check at the end of each lesson | Multiple choice, ordering, matching and sorting items, each tagged with a competency |
| Decision (D) | Scenario, calculation and data exercises in the lesson, and the unit tests | Scenario items with one best answer; calculations with a stated tolerance |
| Applied task (A) | A self-checked assignment in the lesson | The learner writes or builds the work, then compares it with a model answer and ticks a list of what a good answer contains. It is not marked by a person in this draft. |
| Field skill (S) | A supervisor's checklist, used on the job | The supervisor observes and scores the checklist. The score is entered in the course for the level-two certificate. |

## Scoring inside a lesson

- Each item allows retries with fewer points on later tries: 3 points on the first try, 2 on the second, 1 on the third. After the third wrong try the correct answer is shown in red and the item earns no points.
- Ordering exercises allow four passes, worth 4, 3, 2 and 1 points.
- Practice activities ("try it first", practice, "what if" boxes) give feedback and points but do not count toward the pass standard.
- Faith content is never scored.

## Pass standard

- **Knowledge checks: 80%.** A lesson is passed when the learner scores 80% or more of the points in its knowledge check. A knowledge check shows 5 items for a manager or nurse lesson and 3 or 4 for a CHW lesson.
- **Unit tests: a pass on every unit test in the learner's path.** A unit test is passed at 80% of its points. Each scenario in a unit test allows one try only.
- A learner who fails a knowledge check or a unit test may retry at once. The retry draws different items from the question bank where the bank holds enough items.

## Question bank

- Every lesson carries a bank of about 8 knowledge check items (5 or more for CHW lessons). The player draws the items for each attempt at random, making sure that each competency the lesson covers is represented, and avoids items shown in the last attempt.
- Every unit test has its own bank of decision scenarios, about one and a half times the number shown.
- Every item has a keyed answer, an explanation and a competency identifier. `qa/check_items.py` checks this and checks that every competency has at least one item.
- The module banks are written out to `docs/content/en/bank/` by the build script, so that a reviewer can read all items for a module in one place.

## The seven unit tests

Each is a set of judgment scenarios, such as ordering a due list or answering a community leader's objection.

| Test | Placed after | Covers modules | Decision competencies drawn on | Core or add-on |
|---|---|---|---|---|
| ut1 | Module 4 | 1 to 4 | 1.7, 2.5, 2.6, 3.2, 3.3, 3.5, 3.7, 4.3, 4.4, 4.5 | Core |
| ut2 | Module 7 | 5 to 7 | 5.2, 5.3, 5.4, 6.3, 6.5, 7.2, 7.3, 7.6, 7.8 | Core |
| ut3 | Module 10 | 8 to 10 | 8.3, 8.4, 8.7, 9.1, 9.2, 9.4, 10.3, 10.4, 10.6, 10.7 | Core |
| ut4 | Module 14 | 13 and 14 | 13.4, 13.6, 14.4, 14.5, 14.6, 14.8, 14.9 | Core |
| ut5 | Module 19 | 17 to 19 | 17.2, 17.3, 17.5, 18.2, 18.3, 18.4, 18.5, 19.3, 19.5 | Core |
| ut6 | Module 15 | 15 | 15.3, 15.4, 15.5, 15.8, 15.9, 15.10 | Add-on |
| ut7 | Module 16 | 16 | 16.2, 16.4, 16.5, 16.8 | Add-on |

A unit test shows only the scenarios that belong to the learner's path. A nurse is not shown scenarios on competencies that are for managers only. CHWs do not take unit tests. They take a short spoken check at the end of each CHW lesson and the CHW final check in Module 20.

The placement of the tests is a default decision (DECISIONS.md, entry 3). Barrier Analysis and Positive Deviance Inquiry have lesson checks but no unit test.

## Final assessment (Module 20)

- Managers, nurses and supervisors: 20 items drawn from the banks of every module in the learner's path, half knowledge and half decision items, including the optional modules the learner ticked. Pass at 80%.
- CHWs: 10 spoken items drawn from the CHW lessons. Pass at 80%.

## Certificates

| Certificate | Requirement | How produced |
|---|---|---|
| Introduction to CBIO+ | All Level 1 lessons in the learner's path passed, and ut1 passed (CHWs: the two Level 1 CHW lessons) | PDF made in the browser |
| Practitioner, level one | All core lessons in the path passed, the unit tests in the path passed, and the final assessment passed | PDF made in the browser |
| Practitioner, level two | Level one, plus the supervisor checklists below at the stated score | PDF made in the browser after the supervisor's scores are entered |
| Add-on modules | Named on the certificate when their lessons, and their unit test where one exists, are passed | Listed on the same PDF |

In this draft every certificate is marked DRAFT, is produced in the learner's browser, and is not recorded anywhere else. No learner data leaves the device. The outline's plan to send completion records to a sheet owned by CBIO-IGH is not part of this run.

## Supervisor checklists for the level-two certificate

A supervisor observes the learner doing the task with a real or practice household or group, scores each line Yes or No, and enters the result on the course's "Supervised practice" screen. The pass score is 80% of lines marked Yes, with every line marked "must" marked Yes. The scoring method is the quality improvement and verification checklist (QIVC) method taught in Module 17.

| Checklist | Field skill | Who is observed | Lines (summary) |
|---|---|---|---|
| A. Introducing the program | 6.8 | Nurse, CHW | Greets and names self and organization; explains the purpose in plain words; asks permission (must); listens to a concern and answers honestly; promises nothing the program cannot give (must); thanks the family or group |
| B. Census interview | 7.5, 7.7 | Nurse, CHW | Confirms the household number on the map (must); explains the census and asks consent (must); asks every question as written; lists every member with age and sex; asks about pregnancies; asks about deaths of young children with care and opens the retrospective mortality form when one is reported; checks the form or the register entry before leaving; thanks the family |
| C. Routine home visit | 14.7, 14.5 | CHW | Greets and explains the purpose; reviews the action agreed last time; checks danger signs before teaching (must); refers at once when a sign is found (must); teaches the lesson for this visit with the picture page; asks what could make the practice hard; agrees one small action; records the visit; gives the date of the next visit |
| D. Reporting vital events | 13.8 | CHW | Reports each pregnancy, birth and death in the agreed time; records name, date and household number correctly (must); visits the bereaved family with respect; tells the supervisor of every death (must) |
| E. Verbal autopsy interview | 13.7 | Nurse | Waits the agreed time after the death; explains the purpose and asks consent (must); lets the family tell the story before asking questions; asks every section of the form; does not blame (must); thanks the family and says what will be done with the findings |
| F. Leading a Care Group lesson | 15.12 | CHW (add-on) | Takes attendance; collects reports of vital events; reviews the last lesson and the actions tried; presents the new lesson with the flipchart; leads an activity; discusses barriers; has volunteers practise in pairs (must); asks for a commitment; sets the next meeting |
| G. Supervision feedback | 17.6 | Nurse | Observes without interrupting; scores the checklist during the observation; begins feedback with what went well; discusses each line marked No (must); agrees a next step; shares the score |

The full printable checklists are in `docs/print/checklists.html`.

## What is not in this draft

- Marking of assignments by a person. All assignments are self-checked.
- A dashboard for organizations and any record of completions outside the learner's browser.
- Automatic repetition of a sub-lesson after a failed check. The learner is sent back to the lesson and retries with different items.
