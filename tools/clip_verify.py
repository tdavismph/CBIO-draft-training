#!/usr/bin/env python3
"""python3 tools/clip_verify.py <clip> <saved list-node result>   Confirm that the texts sent for a clip (narration or still prompts) match the clip's script exactly."""
import json, sys, os, glob, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
clip, f = sys.argv[1], sys.argv[2]
raw = open(f, encoding="utf8").read(); d = json.loads(raw[raw.index("{"):])
sent = [x["inline_text"] for x in d["created_nodes"][0]["asset"]["inline_array"]]
nar = json.loads(subprocess.run([sys.executable, os.path.join(ROOT, "tools/build_clips.py"), "narration", clip], capture_output=True, text=True).stdout.strip().splitlines()[-1])
nar = [x["text"] for x in nar]
pr = [open(p, encoding="utf8").read() for p in sorted(glob.glob(os.path.join(ROOT, ".clips", clip, "p*.txt")))]
want = nar if sent and sent[0] in nar or len(sent[0]) < 1500 else pr
bad = sum(1 for a, b in zip(sent, want) if a != b) + abs(len(sent) - len(want))
print("%s flow %s list node %s: %d sent, %d expected, %d differ (%s)" % (clip, d["flow_id"], d["node_ids"][0], len(sent), len(want), bad, "narration" if want is nar else "still prompts"))
sys.exit(1 if bad else 0)
