#!/usr/bin/env python3
"""Compare the scripts held in a saved 'add list node' result with a lesson's slides. Usage: narr_verify.py <lesson> <result.json>"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import narration as n
lid, f = sys.argv[1], sys.argv[2]
d = json.load(open(f, encoding="utf8"))
got = [x["inline_text"] for node in d["created_nodes"] for x in node["asset"]["inline_array"]]
want = [t for sid, t in n.slides(lid) if not os.path.exists(os.path.join(n.AUD, lid, sid + ".mp3"))]
bad = [i for i, (a, b) in enumerate(zip(got, want)) if a.strip() != b.strip()]
print("%s flow %s list node %s: %d scripts sent, %d expected, %d differ%s" % (lid, d["flow_id"], d["node_ids"][0], len(got), len(want), len(bad), "" if not bad and len(got) == len(want) else "  <-- DO NOT RUN"))
for i in bad[:3]:
    a, b = got[i], want[i]
    k = next((j for j in range(min(len(a), len(b))) if a[j] != b[j]), min(len(a), len(b)))
    print("  item %d differs at character %d: sent %r, expected %r" % (i, k, a[k-20:k+30], b[k-20:k+30]))
