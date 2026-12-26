# CBIO+ draft training

A complete first draft of the CBIO+ asynchronous online course, built from the outline of 28 November 2026 and the handover note of 22 December 2026. Everything here is a draft for review. It is not for distribution.

## Test link

**https://tdavismph.github.io/CBIO-draft-training/docs/**

GitHub Pages is on for this repository and publishes the whole repository, so the course, which is in the `/docs` folder, opens at the address above. The shorter address https://tdavismph.github.io/CBIO-draft-training/ forwards to it. There is no build step. (Checked on 25 December 2026: the course page loads at the `/docs/` address.)

To test: choose a role on the first screen (manager, nurse or supervisor, or CHW), tick any optional modules, and open a lesson. Progress and scores are kept in the browser only. "Change role" in the top bar lets you see another path. To start again from nothing, clear the site's data in the browser.

## What was built

| Piece | Count | Where |
|---|---|---|
| Modules | 21 (0 to 20) | Module 0 is the start screen, where the learner chooses a role and optional modules. Level 1: Modules 1 to 4. Level 2: 5 to 10, 13, 14, 17 to 20. Level 3 (optional): 11, 12, 15, 16 |
| Lessons for managers, nurses and supervisors | 61 | `content-src/lessons/` (source), `docs/content/en/lessons/` (built) |
| Lessons for CHWs (listen and tap, no typing) | 17 | the same folders, names with `-c` |
| Optional lesson on the values behind CBIO+ | 1 | `values`, with a faith section behind a button |
| Unit tests | 7 | `content-src/tests/` |
| Final assessment and DRAFT certificates (PDF made in the browser) | 1 | Module 20 |
| Quiz, exercise and test items, each with a keyed answer and a competency | 1,355 | question banks in `docs/content/en/bank/`. Manager and nurse lessons: 669 multiple choice, 117 fill in the blank, 44 sets of matching pairs, 76 calculations, 35 branching scenarios, 32 sorting, 13 ordering, 19 sets of flip cards, 19 self-check polls, 7 assignments, 3 budget slider exercises. CHW lessons: 179 multiple choice with pictures |
| Competency framework | 142 competencies in three levels | `framework/` |
| One-page lesson plans | 20 (Modules 1 to 20) | `plans/` |
| Two-page job aids and team study guides | 20 of each | Materials page, `docs/print/` |
| Role-play kits | 6 | Materials page |
| Supervised practice checklists | 7 (A to G) | Materials page |
| Glossary | 1 | Glossary page |
| Site-visit clips: drawn stills with slow camera movement, narration, subtitles and question stops | 8, each 2 to 3 minutes | "Site visits" page, `docs/clips/` |

Every lesson has source notes on its last slide ("Sources"), with the statements that could not be confirmed.

**Checks run (Step 8).** Every lesson was completed from start to finish in headless Chrome, in each role path that includes it. Every unit test and the final assessment were taken with right answers and with wrong answers. Text checks cover reading level, money, dashes, the old register's name and source notes. Item checks confirm a keyed answer and a competency on every item, and at least one item for every competency. Results are in `qa/whole-course-check.md`. A separate reviewing agent then took five lessons drawn at random and compared them with their sources. Its report and what was changed are in `qa/independent-review.md`.

## Narration

Voice: ElevenLabs `eleven_multilingual_v2`, "Richard - Calm Ghanaian Professional". One file for each slide, one take for each slide. The script and date of every file are in `docs/audio/en/manifest.json`. The procedure is in `tools/NARRATION.md`.

<!-- narration:start -->
Recorded narration: **80 of 80 lessons** (m15-c4, "Preparing new volunteers: Lessons A and B", was added on 26 December 2026; `DECISIONS.md`, entry 60).

- With recorded audio: m01-l1, m01-l2, m01-l3, m01-c1, m02-l1, m02-l2, m03-l1, m03-l2, m03-l3, m04-l1, m04-l2, m04-c1, m05-l1, m05-l2, m05-l3, m06-l1, m06-l2, m06-l3, m06-l4, m06-c1, m07-l1, m07-l2, m07-l3, m07-l4, m07-c1, m07-c2, m07-c3, m08-l1, m08-l2, m08-l3, m09-l1, m09-l2, m09-l3, m10-l1, m10-l2, m10-l3, m10-l4, m11-l1, m11-l2, m11-l3, m11-l4, m12-l1, m13-l1, m13-l2, m13-l3, m13-c1, m13-c2, m14-l1, m14-l2, m14-c1, m14-c2, m14-c3, m15-l1, m15-l2, m15-l3, m15-l4, m15-l5, m15-l6, m15-l7, m15-l8, m15-c1, m15-c2, m15-c3, m16-l1, m16-l2, m16-l3, m16-l4, m16-l5, m16-c1, m17-l1, m17-l2, m18-l1, m18-l2, m18-c1, m19-l1, m19-l2, m20-l1, m20-c1, values.
- Partly recorded: none.
- Without recorded audio (the text is shown, and a button reads it with the device's own voice): none.
<!-- narration:end -->

Narration followed the order in the brief: Level 1, every CHW lesson, Level 2 in module order, then Level 3. The recordings run to about 15.9 hours in 1,068 files. Of these, 26 were added on 25 December for the Register and paper versions of the CHW lessons of Module 7, and 18 are questions in CHW lessons that have their own recording. When narration and the clips were finished, 357,876 of the account's 610,000 ElevenLabs credits had been used and 252,124 remained, so the limit of 50,000 was not reached.

No person has listened to the recorded voice, since the build environment cannot play audio. From Module 5 on, manager lessons were recorded in passages of two to five slides and cut into one file per slide in the pause between slides (`DECISIONS.md`, entry 37). The cut points come from word timings supplied by the speech service. The length of the pause at each cut is recorded in the manifest (`pause_at_cut`), so the shortest can be listened to first. No recording has been checked against its script by ear or by an independent transcript.

## Added on 25 December 2026

Asked for by the project lead after the first draft was delivered. Each item has an entry in `DECISIONS.md` (41 to 49).

| Addition | Where | Checked how |
|---|---|---|
| CBIO-IGH and IGHA logos on every page, lesson bar, printed page and certificate | `docs/img/` | Viewed in headless Chrome |
| Settings: speed of the voice, whether the voice starts by itself, show the words, build up diagrams, light or dark, text size, language (English only) | "Settings" in the top bar; gear button in a lesson | Tested in headless Chrome. Dark colours have been looked at on five kinds of page only |
| The voice no longer starts by itself in manager and nurse lessons (it still does in CHW lessons). Both can be changed in Settings | player | Tested |
| Progress box at the top right of every page | player | Viewed in light and dark colours |
| Fill in the blank (117 items) and 30 more sets of matching pairs, replacing 166 multiple-choice items in the manager and nurse lessons; flip cards and a self-check at the end of Modules 1 to 19 | lesson files; lists in `qa/conversions/` | Every lesson rerun; `qa/check_blanks.mjs` |
| Budget slider exercises (three): reach a cost target, shown in US dollars at the Budget Calculator's example prices, by changing project structure and staff ratios, inside the quality limits | Module 4 lesson 2; Module 5 lessons 1 and 2; `docs/budget.js` | `qa/check_budget.mjs`: the model agrees with the Budget Calculator on 301 plans |
| Register practice: the CBIO+ MCH Register Training by role, a panel in 37 lessons, ticks for finished Register lessons, and the Register video | "Register practice" in the top bar; `content-src/register.json` | Page and panels tested. The map to Register lessons was made from their titles. The video plays from Google Drive and was not watched |
| Diagrams redesigned, and built up in time with the voice | player | `qa/check_buildup.mjs` (232 diagrams) |
| A drawn opening scene on the first slide of every lesson (79), and five counselling pictures from the Register in two CHW lessons | `docs/img/scenes/`, `docs/img/cp/`; `content-src/scenes.json` | Each picture looked at on a sheet of small copies, not at full size |
| All the words of the course written out for review, one file for each module | `review/course-text/` (made by `tools/export_text.py`) | Generated from the built lessons |

## Register or paper (first use: Module 7, CHW lessons), 25 December 2026

The learner says on the start screen how her project keeps its records: in the CBIO-MCH-Register (already chosen) or on paper. She can change it in Settings. A slide or a check question marked `only: register` or `only: paper` in a lesson file is shown to that kind of learner only (`DECISIONS.md`, entry 59; format in `content-src/TEMPLATE.txt`).

| Lesson | Register learner sees | Paper learner sees |
|---|---|---|
| m07-c1 The map and the houses | 11 new slides: the map made at each door on the phone, how a house is found again | The slides that were there: the drawn map and house numbers |
| m07-c2 The census interview | As before | As before, with a different last sentence |
| m07-c3 Recording the census | The slides that were there: the census in the Register | 12 new slides: the census on the paper form |

Each of the three checks has questions for both. Both kinds of learner were run through all three lessons in headless Chrome (`MODE=paper qa/serve.sh node qa/run_lessons.mjs m07-c1 m07-c2 m07-c3`). Not done: the manager lessons of Module 7, which describe both ways side by side, and every other module. The paper slides restate other lessons of this course; no paper form in use was supplied.

## Sound repaired on 25 December 2026

The project lead reported that the narrator skipped the second question on a slide and that the volume fell from slide to slide. Entries 56 to 58 of `DECISIONS.md` give the detail.

| Fault found | What was done | Checked how |
|---|---|---|
| In 16 CHW slides with two questions, the voice read only the first | Each second question has its own narration and recording (`<slide>-q2.mp3`), played when the first question is finished and by its Listen button | `qa/check_qnarr.mjs` in headless Chrome (16 of 16); `qa/check_items.py` now fails a CHW question with no narration |
| 528 of the 668 recordings cut from passages (manager lessons, Modules 5 to 20, and the values lesson) were silent, wholly or from part way | All 668 were cut again from the same takes with the cutting command corrected. No credits were used | Every file measured: none silent, none falls silent before its end; each new file has the length of the old one to within 0.03 seconds |
| Takes came back from the voice service at levels from -42 to -20 LUFS, and shots within a clip from -37 to -21 | Every recording, and each shot of the eight clips, was brought to about -18 LUFS with a peak limiter. New recordings are levelled when fetched | `python3 tools/narr_loudness.py --check`: every file between -18.7 and -18.2 LUFS (1,068 files after the Module 7 versions were added) |
| The voice faded within a recording: its level moved by more than 6 dB in 312 of 1,084 recordings, and by more than 15 dB in 55 | The quiet stretches were turned up with a slowly moving gain (`narration.even`); no recording now moves by more than 6 dB (DECISIONS.md, entry 64) |
| The name "C-B-I-O" was read slowly, letter by letter: 2.1 seconds at the median, up to 3.5 | The pauses between the letters were cut and the name is played faster at the same pitch, to between 0.9 and 1.3 seconds, in all 158 recordings that hold it (`tools/narr_name.py`; entry 65) |

Still true: no person has listened to the sound. These checks measure level and silence. They do not tell whether the voice read the right words or how it sounds.

## What was not built

- **A listening check of the narration and a viewing check of the clips.** The build environment cannot play sound or video.
- **A check of the pictures by a person.** The 79 opening scenes and the eight clips were drawn by an image model. Each was looked at only as a small copy during the build.
- **Fill in the blank and the other new kinds of exercise in the CHW lessons and the unit tests.** These still use multiple choice, calculation and sorting only.
- **Register lessons as a condition for a certificate.** The course shows which Register lessons are finished but does not require them.
- **A second reading of the quiz answers.** After the independent review, about 1,900 wrong answers in the unit tests and the manager lessons were rewritten so that the correct answer cannot be found by its length (`DECISIONS.md`, entries 39 and 40). They have not been read by a second person, and the CHW lessons were not changed, because their answers are in the recorded narration.
- **A check of every lesson against its sources by a second reader.** Five lessons drawn at random were checked, and each had errors, which were corrected.
- Left out of this run, as the brief directs: the French version, generated video, the dashboard and organization report, sending completion records to any service, and changes to any other repository.
- Marking of assignments by a person. Assignments are self-checked against a model answer.
- Adaptation for cardiometabolic disease projects. No Ghana material was supplied.

## For reviewers

- **`REVIEW-NEEDED.md`**: every unverified statement, default decision and source gap, grouped by module. Start with its first section, the five things most in need of review.
- **`DECISIONS.md`**: each decision taken without asking, with the date and reason.
- **`PROGRESS.md`**: the status of every lesson and step.
- **`STYLE.md`**: the writing rules used.
- **`sources/`**: the task brief, and what was read, read in part, or not read.

## How the course is put together

- Lessons are written as plain text in `content-src/lessons/` (format in `content-src/TEMPLATE.txt`) and compiled by `python3 tools/build_lessons.py` into JSON under `docs/content/en/`.
- The player is `docs/index.html`, `docs/app.js` and `docs/app.css`. It needs no server-side code and sends no learner data anywhere.
- `tools/done.sh "<message>" <id>=<status> ...` builds, updates `PROGRESS.md`, commits and pushes.
- `bash qa/check_all.sh` repeats the whole-course checks. It needs Node, Playwright and Chrome.
- `python3 tools/build_review.py` rebuilds `REVIEW-NEEDED.md`. `python3 tools/readme_status.py` updates the narration list above.
