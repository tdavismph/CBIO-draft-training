#!/usr/bin/env python3
"""Lists recorded slides whose narration text has changed since recording. With --delete, removes those files and their
manifest entries so that the slides can be narrated again. Usage: python3 tools/narr_stale.py [--delete]"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import narration as n
man = n.manifest()
stale = []
for key, e in sorted(man["files"].items()):
    lid, f = key.split("/")
    sid = f[:-4]
    try:
        cur = dict(n.slides(lid)).get(sid)
    except Exception:
        cur = None
    if cur is None or cur.strip() != e["text"].strip():
        stale.append(key)
for k in stale:
    print("stale:", k)
    if "--delete" in sys.argv:
        p = os.path.join(n.AUD, k)
        if os.path.exists(p):
            os.remove(p)
        del man["files"][k]
if "--delete" in sys.argv:
    json.dump(man, open(n.MAN, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("%d stale of %d recorded slides" % (len(stale), len(man["files"]) + (len(stale) if "--delete" in sys.argv else 0)))
