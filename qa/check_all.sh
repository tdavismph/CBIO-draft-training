#!/bin/bash
# Step 8: checks on the whole course. Run from the repository root: bash qa/check_all.sh
# Builds the course, completes every lesson, unit test and the final assessment in headless Chrome,
# and runs the text, item and link checks. Writes qa/whole-course-check.md.
cd "$(dirname "$0")/.." || exit 1
OUT=qa/whole-course-check.md
python3 tools/build_lessons.py > /tmp/build.txt 2>&1; B=$?
qa/serve.sh node qa/run_lessons.mjs --all 2>&1 | grep -E "^(PASS|FAIL)" > /tmp/lessons.txt
NIDS=$(python3 -c "import json;c=json.load(open('docs/content/en/course.json'));print(' '.join(l['id'] for m in c['modules'] for l in m['lessons'] if l['built'] and 'N' in l['paths']))")
ROLE=N qa/serve.sh node qa/run_lessons.mjs $NIDS 2>&1 | grep -E "^(PASS|FAIL)" > /tmp/lessons-n.txt
qa/serve.sh node qa/run_tests.mjs ut1 ut2 ut3 ut4 ut5 ut6 ut7 final 2>&1 | grep -E "^(PASS|FAIL)" > /tmp/tests.txt
qa/serve.sh node qa/run_tests.mjs --wrong ut1 ut2 ut3 ut4 ut5 ut6 ut7 final 2>&1 | grep -E "^(PASS|FAIL)" > /tmp/tests-wrong.txt
python3 qa/check_text.py > /tmp/text.txt 2>&1; T=$?
python3 qa/check_items.py > /tmp/items.txt 2>&1; I=$?
python3 qa/check_links.py > /tmp/links.txt 2>&1; L=$?
qa/serve.sh node qa/run_clips.mjs 2>&1 | grep -E "^(PASS|FAIL)" > /tmp/clips.txt
python3 tools/narration.py report | tail -1 > /tmp/audio.txt; python3 tools/narr_stale.py | tail -1 >> /tmp/audio.txt
python3 qa/check_keys.py > /tmp/keys.txt 2>&1
node qa/check_budget.mjs > /tmp/budget.txt 2>&1
qa/serve.sh node qa/check_blanks.mjs > /tmp/blanks.txt 2>&1
{
echo "# Whole-course checks (Step 8)"
echo
echo "Run on $(date -u +%F) at commit $(git rev-parse --short HEAD). Script: \`qa/check_all.sh\`."
echo
echo "| Check | Result |"
echo "|---|---|"
echo "| Build | $(tail -1 /tmp/build.txt) |"
echo "| Lessons completed start to finish in headless Chrome (each in its own role path) | $(grep -c '^PASS' /tmp/lessons.txt) pass, $(grep -c '^FAIL' /tmp/lessons.txt) fail |"
echo "| The same run with the nurse role where a lesson allows it | $(grep -c '^PASS' /tmp/lessons-n.txt) pass, $(grep -c '^FAIL' /tmp/lessons-n.txt) fail |"
echo "| Unit tests and final assessment, right answers | $(grep -c '^PASS' /tmp/tests.txt) pass, $(grep -c '^FAIL' /tmp/tests.txt) fail |"
echo "| Unit tests and final assessment, wrong answers (a fail must be recorded) | $(grep -c '^PASS' /tmp/tests-wrong.txt) pass, $(grep -c '^FAIL' /tmp/tests-wrong.txt) fail |"
echo "| Reading level, money, em dash, Home Visit Register, source notes (\`qa/text-check.md\`) | $(tail -1 /tmp/text.txt) |"
echo "| Keyed answer and competency on every item; every competency has an item (\`qa/item-check.md\`) | $(tail -1 /tmp/items.txt) |"
echo "| Files and internal links (\`qa/link-check.md\`) | $(tail -1 /tmp/links.txt) |"
echo "| Site-visit clips: video loads, subtitles present, every question stop appears | $(grep -c '^PASS' /tmp/clips.txt) pass, $(grep -c '^FAIL' /tmp/clips.txt) fail |"
echo "| Budget slider exercises: the course's budget model against the Budget Calculator, and each exercise (\`qa/budget-check.md\`) | $(grep 'calculator comparison' /tmp/budget.txt); $(tail -1 /tmp/budget.txt) |"
echo "| Fill-in-the-blank items: accepted answers, answers given away, answers accepted by mistake (\`qa/blank-check.md\`) | $(grep 'blanks;' /tmp/blanks.txt) |"
echo "| Recorded narration: slides still without audio; recordings whose slide text has changed since | $(head -1 /tmp/audio.txt); $(tail -1 /tmp/audio.txt) |"
echo
echo "## Length of the correct answer (\`qa/check_keys.py\`)"
echo
echo "A learner should not be able to find the correct answer by its length. This table is a measure, not a pass or fail."
echo
cat /tmp/keys.txt
echo
echo "## Failures"
echo
F=$(cat /tmp/lessons.txt /tmp/lessons-n.txt /tmp/tests.txt /tmp/tests-wrong.txt /tmp/clips.txt | grep '^FAIL')
if [ -z "$F" ]; then echo "None."; else echo '```'; echo "$F"; echo '```'; fi
echo
echo "## Lesson runs"
echo
echo '```'
cat /tmp/lessons.txt
echo '```'
echo
echo "## Test runs"
echo
echo '```'
cat /tmp/tests.txt /tmp/tests-wrong.txt
echo '```'
} > $OUT
tail -5 /tmp/text.txt; tail -2 /tmp/items.txt; tail -2 /tmp/links.txt
grep -c '^PASS' /tmp/lessons.txt /tmp/lessons-n.txt /tmp/tests.txt /tmp/tests-wrong.txt; grep -h '^FAIL' /tmp/lessons.txt /tmp/lessons-n.txt /tmp/tests.txt /tmp/tests-wrong.txt | head
