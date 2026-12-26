# How narration is produced (Step 7a)

Conditions set in the brief: ElevenLabs model `eleven_multilingual_v2`; voice "Richard - Calm Ghanaian Professional" (voice id `dInDfi2rwzYkrgMV18kn`); one audio file per slide; one take per slide; a lesson is narrated only after it is marked checked; order: Level 1, every CHW lesson, Level 2 in module order, Level 3; read the remaining credits before each module and stop when 50,000 remain.

Cost: about half a credit for each character. `python3 tools/narration.py report` lists the characters left in each built lesson.

## Steps for one lesson

1. `python3 tools/narration.py todo <lesson> --json` prints the scripts of the slides that have no audio yet, as a list.
2. Add a text list to a new flow with the ElevenLabs connector (`creative_add_flow_list_node`, modality `text`, the list from step 1, result saved to a file).
3. `python3 tools/narr_verify.py <lesson> <saved result>` confirms that every script sent matches the lesson. Do not run the flow if any differ.
4. Add a speech step fed by the list (`creative_add_flow_node`, node type `tts`, the model and voice above, `connect_from` the list node). The connector wires the list in "each" mode, so the step runs once for each slide.
5. Start it with one take (`creative_run_flow_nodes`, `generations_count: 1`). Note the flow id and session id.
6. After about two minutes, read the run status once (`creative_get_flow_run_status`, result saved to a file).
7. `python3 tools/narration.py fetch <lesson> <saved status file>` matches each take to its slide by its text, downloads it, re-encodes it to mono MP3 (32 kbps, 24 kHz), saves it as `docs/audio/en/<lesson>/<slide>.mp3` and records the script, length and date in `docs/audio/en/manifest.json`.
8. `python3 tools/build_lessons.py` lists the audio files in `course.json`, and the player then plays them.

## Loudness

Every recording is brought to one loudness (about -18 LUFS, mono) with a peak limiter when it is fetched (`narration.encode`).
The voice service returns takes at very different levels: before levelling, single takes ran from -42 to -20 LUFS.
`python3 tools/narr_loudness.py --check` measures every file and lists any that is silent, falls silent before its end, is
more than 1 LU off, or in which the voice fades. Run it after any recording and before a release. `python3 tools/narr_loudness.py`
levels files that are off and evens out files in which the voice fades.

One loudness for a whole file does not mend a voice that fades within it. In a long take the voice often starts loud and is
15 to 20 dB quieter by the end: after the levelling of 25 December, the level of the speech still moved by more than 6 dB
within 312 of 1,084 files. `narration.encode` now follows the level of the speech over about six seconds at a time and turns
the quiet stretches up (`narration.even`), wherever the level moves by more than 6 dB. Changes of less than 2 dB are left
alone, so the stress on words and sentences stays as the voice gave it. This step needs `numpy`.

## The spoken name

The voice reads "C-B-I-O" letter by letter and slowly: 0.75 to 3.5 seconds, 2.1 at the median. The project lead chose a
treatment by ear on 26 December 2026 (DECISIONS.md), and `tools/narr_name.py` applies it. It makes no new speech and uses
no credits: the pauses between the letters are cut, and the name is played faster at the same pitch, to a little over one
second. `narration.encode` does this for every recording whose script holds the name, when it is given the script
(`text=`), as `narration.py fetch` and `narr_passage.py fetch` give it. The manifest records the length of the name
before and after (`name_secs`).

The name is found by lining the recording up with its script, offline. This needs `pip install pocketsphinx` and `numpy`.
Without them the recording is saved as the voice gave it. After any recording run `python3 tools/narr_name.py --check`,
which lists recordings that hold the name and were not treated; `python3 tools/narr_name.py` treats them.

## Questions with their own recording (CHW lessons)

Where a CHW slide has more than one question, each question after the first has its own narration (`N:` lines inside the
exercise) and its own file, `<slide>-q<number>.mp3` (for example `s10-q2.mp3`). `narration.py todo`, `fetch`, `report`,
`narr_verify.py` and `narr_stale.py` treat it like a slide. The player plays it when the question before it is finished.

## Notes

- The text sent to the voice writes "CBIO" as "C-B-I-O" and "CBIO+" as "C-B-I-O plus" (DECISIONS.md, entry 20). The manifest holds the text as sent. The name is then shortened in the recording (see "The spoken name" above).
- A slide whose narration is changed after recording keeps its old audio until the file is deleted and the slide is narrated again. `tools/narration.py report` does not detect this. Compare the manifest text with the lesson before a release.
- Knowledge-check questions and "what if" answers are not part of the recorded narration. In CHW lessons the device voice reads them (DECISIONS.md, entry 22).
- A French version would use `docs/audio/fr/` with the same file names.

## Narration in passages (Module 5 onward)

Manager lessons from Module 5 on are recorded in passages of two to five slides and cut into one file per slide (DECISIONS.md, entry 37).

1. `python3 tools/narr_passage.py prep <lesson> [...]` writes the passages to `.narr/passages/` and prints the list to send. Each item is a reference to a passage file, so the text arrives exactly as written.
2. Add the list and a speech step as above, and run one take.
3. When the run has finished, save its status. Then transcribe the recordings (`creative_transcribe_audio`, `connect_from` the speech step) and save that status too.
4. `python3 tools/narr_passage.py fetch <speech status> <transcript status>` aligns each transcript with its script, cuts each passage in the pause between slides, levels each slide, saves `docs/audio/en/<lesson>/<slide>.mp3`, and records each file in the manifest. The transcription step returns the script itself with a time for each word. It gives timings only and is not a check of what the voice said.
5. The tool prints any cut where the pause is shorter than 0.3 seconds. Listen to those.
6. Run `python3 tools/narr_loudness.py --check`. Until 25 December 2026 the cut left every slide after the first in a passage silent, wholly or from part way (528 of 668 files), because a fade-out was timed from the start of the take. Those files were cut again from the same takes on that day (`narr_passage.py index`, then `fetch` with the saved status of the old runs; no credits).
