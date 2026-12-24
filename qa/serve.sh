#!/bin/bash
# Serve docs/ on port 8765 while a command runs: qa/serve.sh node qa/run_lessons.mjs --all
cd "$(dirname "$0")/.." && python3 -m http.server 8765 --directory docs >/dev/null 2>&1 &
SP=$!; sleep 0.8; "$@"; RC=$?; kill $SP; exit $RC
