# Style sheet for the CBIO+ course

These rules apply to every lesson, quiz item, job aid and printable page. `qa/check_text.py` checks the ones a program can check.

## Readers

- Learners are project managers, community health nurses and CHWs. Many do not speak English as a first language.
- Manager and nurse lessons are written at about US grade 8. CHW lessons are written at US grade 4 to 5 and can be completed by listening and tapping, with no typing.

## Sentences and words

- Use plain, short sentences. One idea in a sentence.
- Define every term on its first use in a lesson, in a short clause. Add the term to `content-src/glossary.txt`.
- Write directly. No rhetorical framing ("the key point is", "here is the important thing", "it is not X, it is Y").
- No em dashes. Use a full stop, a comma or brackets.
- Do not use metaphor to carry an explanation. An illustration may follow a literal explanation.
- Use "program" (US spelling) throughout, as the CBIO manuals do.
- Numbers: write the unit every time ("60 per 1,000 live births"). Show every step of a calculation.

## Content rules

- Every technical statement comes from a project document, the CBIO Library or a cited published source. Each lesson file lists its sources in `source:` lines.
- A statement that could not be confirmed is still written, is listed in the lesson's `unverified:` lines, and is copied into `REVIEW-NEEDED.md`.
- Use maternal and child health (MCH) examples and the CBIO-MCH-Register throughout. Where the content allows, word the text so that it applies to either an MCH or a cardiometabolic disease (CMD) project.
- State once (lesson m01-l3) that CBIO+ can be applied to other areas such as CMD, with an example from the Ghana CMD project. On first mention write "CHWs (called Leader Neighbor Trainers in the Ghana CMD project)" and "Care Group Volunteers (CGVs, called Leader Neighbours in the Ghana CMD project)".
- Never refer to the Home Visit Register. The register taught is the CBIO-MCH-Register.
- Do not mention costs in money in lesson text. Module 5 exercises use amounts only as example entries inside the Budget Calculator. Effort is stated in days. The one exception is a budget slider exercise, which shows dollar amounts at the calculator's example prices (decision 52).
- Faith content appears only at the end of some lessons, in a `== faith` section, behind a "See Faith content" button. It is never scored.
- No photographs of people. Use diagrams and drawings. Generated images are labelled "Illustration".
- The positive deviance, Barrier Analysis, Care Group and birthing center modules are optional. A core lesson may mention them in one sentence with a link, and must make sense without them.

## Fixed content decisions

- 11 scheduled CHW home visits of 60 minutes each.
- About 8 to 15 households per Care Group Volunteer, with 15 as the ceiling.
- Census scope is a project choice: every household member, or only pregnant women and children under 24 months. Teach both.
- The retrospective mortality study (Module 8) uses the FHI Retrospective Mortality Study Form with neutral wording and an optional closing prayer line. It is filled in during the census only when a household reports the death of a child under the set age.
- Verbal autopsy (Module 13) is a separate tool used during the project. Teach the child form and the Curamericas maternal form.
- No baseline maternal mortality ratio from the census.
- Module 3 sets out three sequences (CBIO foundation first, Care Groups first, or all together) with trade-offs, without prescribing one.

## Lesson order (fixed)

1. `intro`: the guide's introduction and a recap of the last lesson.
2. `try`: a "try it first" problem, before any teaching.
3. `teach`: the teaching, in slides of about 150 to 250 words of narration each.
4. `practice`: one or more practice activities.
5. `whatif`: "what if" boxes on field problems.
6. `check`: the knowledge check, drawn from the lesson's bank of items.
7. `jobaid`: a link to the module's job aid.
8. `faith` (optional): faith content behind a button.

## Narration

- One audio file per slide, named `docs/audio/en/<lesson id>/<slide id>.mp3`. A lesson is never narrated as one file.
- One take per slide. A lesson is narrated only after it is marked checked.
- Manager and nurse lessons: the subtitle is the narration script. CHW lessons: each slide also has a short caption (`C:`).
- The voice reads about 110 words a minute. A manager lesson has about 2,600 words of script (about 25 minutes). A CHW lesson has 1,100 to 1,500 words (10 to 15 minutes).
- Write numbers and abbreviations so that they are read correctly: "under-five mortality rate" on first use, then "U5MR" only on screen.

## Quiz items

- Every item has one keyed answer, an explanation, and a competency identifier in square brackets, for example `MCQ[7.4]:`.
- Wrong options are plausible mistakes a learner could make. No "all of the above".
- Keep options about the same length.

### Kinds of exercise

The lesson files are plain text. `tools/build_lessons.py` reads these kinds. Each begins with its name and a competency in square brackets.

| Kind | Lines that follow | Where it may be used |
|---|---|---|
| `MCQ` | `+ correct option`, `- wrong option`, `! explanation` | anywhere |
| `BLANK` | `? A sentence with ___ where the learner types. = answer / other accepted answer :: why` (one or more) | anywhere |
| `MATCH` | `left => right` (two or more pairs; no two right-hand sides the same) | anywhere |
| `ORDER` | the steps, in the right order | anywhere |
| `SORT` | `@ Group A | Group B`, then `A: item`, `B: item` | anywhere |
| `CALC` | `? label = number ~ tolerance | unit` | anywhere |
| `SCEN` | `# node: context :: who :: "words"`, `> choice -> node`, `# node (good): title :: text` | lessons |
| `ASSIGN` | `min: words`, `= model answer`, `- rubric line` | lessons |
| `FLIP` | `question => answer => note` (the learner marks herself) | practice slides only |
| `POLL` | `- level => next step` (no competency; three or more levels) | practice slides only |
| `BUDGET` | `target: 80 ~ 3`, `start: pop=36000`, `slider: key min max step`, `toggle: key`, `limit: key <= 15 :: text`, `model: key=value`, `! explanation` | practice slides only |

- Fill in the blank: the heading is the question. Write the sentence so that one word or number completes it, and put units after the blank. The learner's answer is accepted in capitals or small letters, as a number or a number word, and with one wrong letter in a word of five letters or more. List other acceptable words after ` / `. Do not let the answer appear in the heading or the sentence. `qa/check_blanks.mjs` tests every blank.
- Matching pairs: keep each side short, and make every right-hand side different.
- Flip cards, self-check polls and budget sliders are not allowed in knowledge checks or tests, because a learner marks the first two herself and a budget exercise has more than one right answer.
- Budget sliders show cost in US dollars at the Budget Calculator's example prices, rounded to the nearest hundred. A `unit:` line sets whether the target is for one year (`year`) or for the whole project (`total`); use `total` when the number of years can change. Without a `unit:` line, cost is a number where the example project is 100. The keys a slider may use are listed in `tools/build_lessons.py` (`BUDGET_KEYS`), and the model is `docs/budget.js`. `qa/check_budget.mjs` tests every exercise.
- Each module ends with one set of flip cards ("Recall Module N") and one self-check poll, on a practice slide of its last manager lesson.
- `qa/conv_list.py` lists a lesson's check items and tables. `tools/convert_items.py` turns listed multiple-choice items into blanks or matching pairs from a short specification. The specifications used on 25 December 2026 are kept in `qa/conversions/`.
