#!/bin/bash
# tools/done.sh "<commit message>" id=status [id=status ...]   Build, update PROGRESS.md, commit and push.
cd "$(dirname "$0")/.." || exit 1
MSG="$1"; shift
python3 tools/build_lessons.py | tail -3
for kv in "$@"; do python3 tools/progress.py set "${kv%%=*}" "${kv#*=}" >/dev/null; done
python3 tools/progress.py render
git add -A && git commit -qm "$MSG" && git push -q 2>&1 | grep -v 'remote:' ; git log --oneline | head -1
