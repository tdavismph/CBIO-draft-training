# Decisions taken during the unattended build

Each entry: date, decision, reason. Tom asked that decisions be taken on the most reasonable reading of the project documents and recorded here.

| # | Date | Decision | Reason |
|---|------|----------|--------|
| 1 | 2026-12-24 | The brief's task file is kept at `sources/task-brief.md`. | So that each resumed turn can re-read the instructions. |
| 2 | 2026-12-24 | Lesson split per module follows the outline of 28 Nov for counts and the lecture mapping doc for the names of Module 1 to 4 lessons. Lesson titles for Modules 5 to 20 were written from the outline's module titles and notes. The full list is in `PROGRESS.md`. | The outline gives counts but not lesson names. |
| 3 | 2026-12-24 | Seven unit tests are placed after Module 4 (Level 1), Module 7, Module 10, Module 14 and Module 19 (Level 2), and after Module 15 and Module 16 (Level 3). Barrier Analysis and Positive Deviance Inquiry have question banks and lesson checks but no unit test. | The outline says seven tests, five in the core and two in the add-ons, without placing them. Care Groups and birthing centers are the two largest add-ons. |
| 4 | 2026-12-24 | Lessons are authored as plain-text source files in `content-src/` and compiled by `tools/build_lessons.py` into JSON language files in `docs/content/en/`. The site itself needs no build step: the JSON files are committed. | Hand-written JSON is error-prone. The JSON in `docs/content/en/` is the English language file a French version would replace. |
| 5 | 2026-12-24 | One JSON file per lesson holds both structure and English text. A French version copies each file to `docs/content/fr/` and translates the strings; audio goes to `docs/audio/fr/`. | Simplest arrangement that keeps the player free of text. |
| 6 | 2026-12-24 | Subtitles for manager and nurse lessons are the narration script itself. CHW slides have a separate short caption as well as the script. | The outline says subtitles are "shown as text from the same script"; audio-first CHW screens need only a few words. |
| 7 | 2026-12-24 | Narration length is set from the measured pace of the chosen voice, about 110 words a minute. A 25-minute manager lesson is about 2,600 words of script; a CHW lesson is about 1,200 to 1,400 words. | The Step 0 test slide ran 39 words in 21 seconds. |
| 8 | 2026-12-24 | Narration files are re-encoded to mono MP3 at 32 kbps, 24 kHz, before commit. | ElevenLabs returns 128 kbps files; a full course at that rate would be over 1 GB, above what a GitHub Pages site can hold. |
| 9 | 2026-12-24 | The CBIO Library is read through the Google Drive connector and web fetch, one document at a time. Video and audio items are indexed but marked not read. | The workspace cannot download from Google Drive directly, and has no tool that transcribes those items within this run. |
| 10 | 2026-12-24 | Ira's comments: the Level 1 competency framework doc has no comment threads, so the framework starts from the draft's 28 competencies and from Ira's comments on the outline (20 Nov) and his feedback note. | No comments were found on the doc. |
| 11 | 2026-12-24 | Both logos are drawn as labelled placeholder boxes, although logo files exist in `tdavismph/CBIOtools`. | The brief asks for labelled placeholders. |
| 12 | 2026-12-24 | The CBIO-MCH-Register's Kenya configuration schedules ten CHW visits. The course teaches eleven scheduled visits of 60 minutes, and lessons that use the register say that its Kenya configuration differs. | Content decision in the brief; the outline says to note the difference. |
