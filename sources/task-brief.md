Task
Build a complete first draft of the CBIO+ asynchronous online course and push it to the GitHub repository tdavismph/CBIO-draft-training. Work through every step below to the end without waiting for me. I will open the course in two days to test it. I will look in from time to time only to restart you after a usage limit.
The course is finished for this run when:
1.  All 21 modules of the outline of 28 November are built: 61 manager and nurse lessons and 17 separate CHW lessons.
2.  Every lesson opens and runs in a browser from the repository’s /docs folder with no build step.
3.  The competency framework covers all three levels, and every quiz item, exercise and unit test cites the competency it tests.
4.  README.md gives the test link, what was built, and what was not.
5.  REVIEW-NEEDED.md lists every unverified statement, every default decision and every gap in the sources.
Rules for working unattended
• Do not stop to ask me questions. Where a decision is needed, take the most reasonable reading of the project documents, record it in DECISIONS.md with the date and your reason, and continue.
• Do not guess technical content. Every technical statement must come from a project document, the CBIO Library or a cited published source. Where you cannot confirm something, write the lesson anyway, mark the statement [UNVERIFIED] in the lesson’s source notes, and add it to REVIEW-NEEDED.md.
• Keep PROGRESS.md in the repository root. It lists every step and every lesson with a status of not started, drafted, built or checked. Update it and push after each lesson.
• Commit and push after every lesson and every step, with a message that names the lesson or step.
• At the start of every turn, including after an interruption or the word “continue”, read PROGRESS.md and DECISIONS.md and resume from the first unfinished item. Do not redo finished work.
• If you have a tool that sends a message to this chat at a later time, use it before ending any turn with work remaining, so that the work resumes without me.
• If limits make the whole course impossible, finish in this order: Level 1 (modules 0 to 4), then Level 2 (modules 5 to 10, 13, 14, 17 to 20), then Level 3 (modules 11, 12, 15, 16). Finish each module fully, including its CHW lessons and unit test, before starting the next.
Step 0. Check everything you will need (do this first, within the first half hour)
Test each item below. Then send me one message listing what works and what is blocked, and continue without waiting for an answer.
1.  Attach the repository with push access, clone it, and push a small test commit. Record what the repository already contains and do not delete existing files.
2.  Read these project documents in full: “CBIO-IGH Handover - CBIO Plus Online Course.md”, “CBIO+ Online Course Outline and Day Estimate (28 Nov 2026).docx”, “TOM’s OUTLINE FOR ASYCHRONOUS CBIO^M Course- Ira comments 11.20.26.docx”, “Feedback-takeaways for asynchronous training.docx”, “Ira Stollak’s Zoom Meeting Transcript (25 Nov 2026).txt”, “The Values Behind CBIO+.md” and “CBIO+ Learning Activities.html”.
3.  Read the two working documents: the lecture transcript mapping (Claude Doc e37b55bb-19c4-4c3c-8aa3-11e9d38d3b7c) and the Level 1 competency framework draft (Claude Doc 6c30e98d-f318-4599-a44a-cdc75ed4b30d), including Ira’s comments.
4.  Open each of the seven category pages of the CBIO Library at cbioinitiativesforglobalhealth.org/library.html, and open one document from each. Record which document types you can read and which you cannot.
5.  Check that you can read the CBIO-MCH-Register repository and the CBIO+ Budget Calculator in tdavismph/CBIOtools, since lessons refer to both.
6.  Narration test: generate the audio for one slide with ElevenLabs (model eleven_multilingual_v2, voice “Richard - Calm Ghanaian Professional”, voice ID dInDfi2rwzYkrgMV18kn, one take), download the file from the link ElevenLabs returns, and commit it to the repository. Then read the account’s remaining credits. If the download is refused, tell me which site was blocked, build the course with subtitles and narration scripts only, and repeat this test once at the start of each later turn in case I have allowed the site.
7.  Confirm that a page in /docs loads in a headless browser (a browser run by a program, with no window) in your workspace, so that you can test lessons yourself.
Step 1. Source index
List every item in the CBIO Library in sources/library-index.md: title, category, URL, type, whether you read it, and the modules it supports. Read in this order: CBIO+ (41), Training Materials (70), Foundational Documents (21), then CBIO Evaluations (29) for module 2. Read items from Research and Related Programs and Related Literature only where a module needs them. Add the project documents to the same index.
Step 2. Competency framework
Write framework/competency-framework.md for all three levels, starting from the Level 1 draft of 28 competencies and Ira’s comments on it.
• For each module, list what a learner must know and must be able to do, separately for the manager, nurse or supervisor, and CHW paths.
• Tag each competency as knowledge, decision or applied task, and state how it is shown: knowledge by quiz items, decisions by scenario tests online, field skills by a supervisor’s checklist.
• Give each competency an identifier and the source it rests on, with the document title and page or section.
• Base the framework on the project documents and the library, with most weight on the library’s CBIO+, Training Materials and Foundational Documents sections.
• Add a short note on which competencies would differ in a cardiometabolic disease (CMD) project.
• The Alliance’s fidelity criteria have not arrived. Note in the framework where they would be added.
Then write framework/assessment-plan.md: the 80% pass standard on knowledge checks, seven unit tests built on decision scenarios, a question bank so that a retry draws different items, and the supervisor checklist for the level-two certificate.
Step 3. Transcript and activity mapping
Extend the existing mapping from modules 1 to 4 to all modules, in framework/source-mapping.md. For each lesson, list the lecture passages, the sections of Sillan’s 2004 trainer’s guide, existing training activities and library documents it will draw on. Module 1, Lecture 2 is missing. Mark lessons with thin sources.
Step 4. Glossary, lesson template and style sheet
• content/glossary.json: every term used in the course, with a plain definition.
• A lesson template in the fixed order: the guide’s introduction and a recap of the last lesson, a “try it first” problem, the teaching, practice, “what if” boxes on field problems, a knowledge check, and a link to the job aid.
• STYLE.md with the writing rules listed below.
Step 5. Lesson player and course shell
Build a static site in /docs that runs on GitHub Pages with no server.
• First screen: the learner picks a role (manager, nurse or supervisor, CHW) and managers and nurses tick the optional modules their project uses. The course then shows only those lessons.
• Lesson content is kept in data files separate from the player, with all text in an English language file, so that a French version later replaces text and audio only.
• Each slide has its own subtitle text and its own narration script. The player plays one audio file per slide if the file exists and shows subtitles either way. Never combine a lesson’s narration into one file.
• Activity types, reusing the code in “CBIO+ Learning Activities.html”: quiz, branching scenario, practice dataset, calculator exercise, drag and drop with a tap-to-select alternative, and self-checked assignment with a model answer.
• Scoring: retries allowed with fewer points on later tries, and the answer shown in red after the limit.
• Progress and scores are saved in the learner’s browser only. Send no learner data anywhere. A certificate is produced in the browser as a PDF, marked DRAFT.
• The CHW path is audio-first, works on a phone, and works offline after one download.
• Both logos appear as labelled placeholders.
Step 6. Three pilot lessons
Build one standard lesson, one data lesson and one CHW lesson. Test each in the headless browser from start to finish. Correct the template and player from what you find, and record the changes in DECISIONS.md. Only then start step 7.
Step 7. All modules
For each module, in the order given under “Rules for working unattended”:
1.  Write a one-page lesson plan in plans/, listing each lesson’s competencies, sources and activities.
2.  Write and build each manager and nurse lesson: about 25 minutes of narration script plus exercises, at about US grade 8 reading level.
3.  Write and build each CHW lesson as a separate short version: 10 to 15 minutes, US grade 4 to 5, completed by listening and tapping, with no typing.
4.  Write the module’s question bank and, where the outline places one, its unit test.
5.  Write the two-page job aid and the two-page team study guide.
6.  Load every lesson in the headless browser, complete it, and mark it checked in PROGRESS.md.
Also build the optional “CBIO values” lesson from the essay, and the six role-play kits (first community meeting, census interview, home visit, verbal autopsy, leading a Care Group lesson, supervision feedback) as printable pages.
Step 7a. Narration
I approve narration for this run, on these conditions.
• One audio file per slide, named by lesson and slide number. Never narrate a whole lesson as one file.
• Generate one take per slide. Do not generate a second take unless the first is unusable.
• Narrate a lesson only after it is marked checked, so that script corrections do not waste credits.
• Order: Level 1, then every CHW lesson, then Level 2 in module order, then Level 3.
• Read the remaining credits before each module. Stop narrating when 50,000 credits remain, and list the lessons without audio in README.md.
• Record each file’s script text and date in a narration manifest, so that a changed slide can be found and generated again later.
Step 7b. Eight virtual site visit clips
Build eight clips of two to three minutes each, on activities a learner can observe. Unless the project documents name the eight, use: the first community meeting, mapping and household numbering, a census interview, a routine home visit, a Care Group meeting, a verbal autopsy interview, a supervision visit, and a data review meeting. Record the choice in DECISIONS.md.
• Each clip is a sequence of about ten drawn stills with slow camera movement, narration in the course voice, subtitles, and two or three stops where the learner answers a question before continuing.
• Generate the stills with ElevenLabs image generation and assemble each clip with ffmpeg (a free program for building video files). Do not use video generation: one short shot is estimated at about 14,000 credits.
• Use drawings only, with no photographs and no realistic images of people. Label every clip “Illustration”. Show the verbal autopsy interview with particular restraint.
• Keep the characters and setting consistent within a clip, and keep the setting consistent with an MCH project in rural Africa.
• Build the clips after Level 1 is finished and narrated, and place each one in the lesson it supports.
• If the stills cannot be downloaded, write the storyboard and narration script for each clip and list the clips as not built.
Step 8. Checks on the whole course
Write scripts for these checks, run them, fix what they find, and save the results in qa/.
• Every lesson and every internal link loads.
• Every quiz item has a keyed answer and a competency identifier, and every competency has at least one item.
• Every lesson’s reading level is within its target.
• No text mentions costs in money, uses an em dash, or refers to the Home Visit Register.
• Every lesson has source notes.
• Then have a separate agent that has not seen the drafting take five lessons chosen at random as a learner, compare each against its sources, and report errors. Fix them and record the result.
Step 9. Hand over
• README.md: the test link, how to start, what each role path contains, and what is missing.
• REVIEW-NEEDED.md: grouped by module for Ira, with every [UNVERIFIED] statement, every thin source and every default decision.
• A final message to me with the test link and the five things most in need of review.
Writing rules
• Learners are project managers, community health nurses and CHWs. Many do not speak English as a first language. Use plain, short sentences and define every term on first use.
• Write directly. No rhetorical framing and no em dashes.
• Use maternal and child health (MCH) examples and the CBIO-MCH-Register throughout. Where the content allows, word the text so that it applies to either an MCH or a CMD project.
• State once that CBIO+ can be applied to other areas such as CMD, with an example from the Ghana CMD project. On first mention write “CHWs (called Leader Neighbor Trainers in the Ghana CMD project)” and “Care Group Volunteers (CGVs, called Leader Neighbours in the Ghana CMD project)”. Material from the Ghana project has not been supplied, so use only what the sources state and mark the example for review.
• Faith content appears only at the end of some lessons, behind a “See Faith content” button, and is never scored.
• Use no photographs of people. Use diagrams and drawings, and label generated images as illustrations.
Content decisions already made
• 11 scheduled CHW home visits of 60 minutes each.
• About 8 to 15 households per Care Group Volunteer, with 15 as the ceiling.
• Census scope is a project choice: every household, or only pregnant women and children under 24 months. Teach both.
• The retrospective mortality study (module 8) uses the FHI Retrospective Mortality Study Form with neutral wording and an optional closing prayer line. It is filled in during the census only when a household reports the death of a child under the set age.
• Verbal autopsy (module 13) is a separate tool used during the project. Teach the child form and the Curamericas maternal form.
• No baseline maternal mortality ratio from the census.
• The Sofala (Mozambique) mortality trend and the FOCAS Haiti figures may be used as teaching cases.
• Module 3 sets out three sequences (CBIO foundation first, Care Groups first, or all together) with trade-offs, without prescribing one.
• Module 5 teaches the MCH side of the CBIO+ Budget Calculator.
• Care Groups: 8 lessons condensing the 2014 TOPS manual. Birthing centers: 5 lessons following Ira’s outline, with no clinical delivery skills.
• Positive Deviance Inquiry, Barrier Analysis, Care Groups and birthing centers are optional modules. No core lesson may depend on them.
• Where the outline of 28 November conflicts with the handover note of 22 December, follow the handover note.
Not in this run
The French version, generated video, the dashboard and organization report, sending completion records to any service, and changes to any other repository.