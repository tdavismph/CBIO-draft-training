# Rewrite of wrong answers so that length does not give the answer away

Method: `python3 qa/keys_show.py content-src/lessons/<lesson>.txt full` lists the items of a lesson whose correct answer is longer than every other option by a quarter or more. Each wrong answer is rewritten to be about as long and as specific as the correct one, and still clearly wrong by what the lesson teaches. `python3 qa/retext.py <source> < pairs` applies the changes. Then build, run the lessons changed, and commit by module. CHW lessons are not changed, because their answers are in the recorded narration.

| Part | State |
|---|---|
| Unit tests 1 to 7 | done |
| Modules 1 to 4 (Level 1) | done |
| Module 5 | done |
| Modules 6 to 10, 13, 14, 17, 18, 19 (all of Level 2) | done |
| Modules 11 and 12, and Module 15 lessons 1 to 5 | done |
| Module 15 lessons 6 to 8, Module 16 (rest of Level 3) | not started |
