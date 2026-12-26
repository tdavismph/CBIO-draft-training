#!/usr/bin/env python3
"""Narration in passages (used for Level 2 and Level 3 manager lessons; see DECISIONS.md, entry 37).

The speech service is sent a passage of two to five slides. The service's transcription step then returns the start and end time
of every word, and the passage is cut in the pause between slides. The course still has one audio file per slide, named by lesson
and slide. For a recording the service made itself, that step returns the script word for word, so it gives timings only. It is
not a check that the voice read what was written.

  python3 tools/narr_passage.py prep <lesson> [...]     write the passages of each lesson's un-narrated slides to .narr/passages/
                                                         and print the list to send (each item is a reference to a passage file)
  python3 tools/narr_passage.py fetch <status.json> [...]  given the saved status of the speech run and of the transcription run:
                                                         match each take to its passage, align the transcript with the script,
                                                         cut at the slide boundaries, save docs/audio/en/<lesson>/<slide>.mp3,
                                                         and record each file in the manifest
  python3 tools/narr_passage.py index                    rebuild the list of passages from the manifest, to cut takes again:
                                                         delete the slide files of those passages, then run fetch with the
                                                         saved status of the old speech and transcription runs (no credits)
"""
import json, os, re, sys, hashlib, subprocess, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import narration as N

PDIR = os.path.join(N.ROOT, ".narr", "passages")
IDX = os.path.join(PDIR, "index.json")
MIN, SEP = 2300, "\n\n"


def load_idx():
    try:
        return json.load(open(IDX, encoding="utf8"))
    except Exception:
        return {}


def prep(lids):
    os.makedirs(PDIR, exist_ok=True)
    idx, items, tot = load_idx(), [], 0
    for lid in lids:
        todo = [(sid, t) for sid, t in N.slides(lid) if not os.path.exists(os.path.join(N.AUD, lid, sid + ".mp3"))]
        groups, cur = [], []
        for st in todo:
            cur.append(st)
            if sum(len(t) for _, t in cur) + len(SEP) * (len(cur) - 1) >= MIN:
                groups.append(cur); cur = []
        if cur:
            if groups: groups[-1] += cur
            else: groups.append(cur)
        for k, g in enumerate(groups, 1):
            text = SEP.join(t for _, t in g)
            if len(text) < 2050:
                print("TOO SHORT for a file reference: %s passage %d (%d characters); narrate these slides one by one" % (lid, k, len(text)))
                continue
            name = "%s-p%d" % (lid, k)
            path = os.path.join(PDIR, name + ".txt")
            open(path, "w", encoding="utf8", newline="").write(text)
            sha = hashlib.sha256(text.encode("utf8")).hexdigest()
            idx[name] = {"lesson": lid, "pieces": [{"slide": sid, "text": t, "words": len(t.split())} for sid, t in g], "sha256": sha, "characters": len(text)}
            items.append({"text": "sha256:%s:%s" % (sha, path)}); tot += len(text)
    json.dump(idx, open(IDX, "w", encoding="utf8"), ensure_ascii=False, indent=1)
    print("%d passages, %d characters (about %d credits)" % (len(items), tot, tot // 2))
    print(json.dumps(items))


def index_from_manifest():
    """Rebuild .narr/passages/index.json from the manifest, so that takes already paid for can be cut again (fetch)."""
    os.makedirs(PDIR, exist_ok=True)
    man, idx = N.manifest(), {}
    for key, e in sorted(man["files"].items()):
        if e.get("passage"):
            lid, f = key.split("/")
            idx.setdefault(e["passage"], {"lesson": lid, "pieces": []})["pieces"].append({"slide": f[:-4], "text": e["text"]})
    json.dump(idx, open(IDX, "w", encoding="utf8"), ensure_ascii=False, indent=1)
    print("%d passages, %d slides in the index" % (len(idx), sum(len(v["pieces"]) for v in idx.values())))


def sent(files):
    """Confirm that every text in a saved list-node result is identical to a passage file."""
    texts = {open(os.path.join(PDIR, f), encoding="utf8").read() for f in os.listdir(PDIR) if f.endswith(".txt")}
    for f in files:
        raw = open(f, encoding="utf8").read(); d = json.loads(raw[raw.index("{"):])
        got = [x["inline_text"] for x in d["created_nodes"][0]["asset"]["inline_array"]]
        print("flow %s list node %s: %d sent, %d differ from the passage files" % (d["flow_id"], d["node_ids"][0], len(got), sum(1 for g in got if g not in texts)))


def tok(t):
    return [w for w in (re.sub(r"[^a-z0-9]+", "", x.lower()) for x in t.split()) if w]


def genid(url):
    m = re.search(r"/([A-Za-z0-9]+)/content\.mp3", url or "")
    return m.group(1) if m else None


def fetch(files):
    """Needs, in the status files given: the speech run (audio and the passage text) and the transcription run (word timings)."""
    import difflib, urllib.request
    idx = load_idx()
    by = {N.norm(SEP.join(p["text"] for p in v["pieces"])): k for k, v in idx.items()}
    audio, trans, loose = {}, {}, []
    for f in files:
        raw = open(f, encoding="utf8").read()
        data = json.loads(raw[raw.index("{"):])
        for m in data.get("media", []):
            if m.get("kind") == "audio" and m.get("prompt") and by.get(N.norm(m["prompt"])):
                audio[m["generation_id"]] = (by[N.norm(m["prompt"])], m["url"])
        for t in data.get("transcripts", []):
            g = genid((t.get("source") or {}).get("url"))
            if g: trans[g] = t
            else: loose.append(t)
    for t in loose:  # a transcript that does not name its recording is matched by its opening words
        head = tok(t.get("text", ""))[:40]
        for g, (name, url) in audio.items():
            if g not in trans and tok(SEP.join(p["text"] for p in idx[name]["pieces"]))[:40] == head:
                trans[g] = t; break
    man = N.manifest()
    man["note"] = "One file per slide, one take per slide. 'text' is the script sent to the voice. A file with 'passage' was recorded as part of a passage of several slides and cut at the pause between slides. The word timings used for the cut come from the speech service, which returns the script itself with a time for each word; that is not an independent check of what the voice said."
    saved, gaps, notes = 0, [], []
    for g, (name, url) in sorted(audio.items(), key=lambda x: x[1][0]):
        P = idx[name]; lid = P["lesson"]
        if all(os.path.exists(os.path.join(N.AUD, lid, p["slide"] + ".mp3")) for p in P["pieces"]): continue
        t = trans.get(g)
        if not t:
            print("no transcript yet for %s" % name); continue
        W = t.get("words") or []
        if t.get("words_truncated") or len(W) < t.get("word_count", 0):
            W = json.loads(subprocess.run(["curl", "-sS", "-L", "--fail", t["words_download_url"]], capture_output=True, check=True).stdout.decode("utf8"))
            W = W.get("words", W) if isinstance(W, dict) else W
        W = [w for w in W if w.get("type", "word") == "word" and tok(w["text"])]
        heard = [tok(w["text"])[0] for w in W]
        exp, starts = [], []
        for p in P["pieces"]:
            starts.append(len(exp)); exp += tok(p["text"])
        sm = difflib.SequenceMatcher(None, exp, heard, autojunk=False)
        e2h = {}
        for blk in sm.get_matching_blocks():
            for k in range(blk.size): e2h[blk.a + k] = blk.b + k
        cuts, ok = [], True
        for a in starts[1:]:
            near = [k for k in range(a, min(a + 6, len(exp))) if k in e2h]
            back = [k for k in range(a - 1, max(a - 7, -1), -1) if k in e2h]
            if near: j = e2h[near[0]] - (near[0] - a)
            elif back: j = e2h[back[0]] + (a - back[0])
            else: ok = False; break
            j = max(1, min(len(W) - 1, j))
            # the pause between slides is the longest pause close to the matched word
            j = max(range(max(1, j - 1), min(len(W) - 1, j + 1) + 1), key=lambda k: W[k]["start"] - W[k - 1]["end"])
            cuts.append(j)
        if not ok or cuts != sorted(set(cuts)):
            print("COULD NOT ALIGN %s. Not cut." % name); continue
        src = "/tmp/narp_%s.src" % name
        r = subprocess.run(["curl", "-sS", "-L", "--fail", "-o", src, url])
        if r.returncode != 0 or os.path.getsize(src) < 2000:
            print("DOWNLOAD FAILED", name); continue
        total = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip())
        os.makedirs(os.path.join(N.AUD, lid), exist_ok=True)
        bounds = [0] + cuts + [len(W)]
        for i, p in enumerate(P["pieces"]):
            a, b = bounds[i], bounds[i + 1]
            gap = None
            if a == 0: t0 = 0.0
            else:
                gap = W[a]["start"] - W[a - 1]["end"]; gaps.append((round(gap, 2), lid, p["slide"]))
                t0 = max((W[a - 1]["end"] + W[a]["start"]) / 2, W[a]["start"] - 0.2)
            t1 = total if b == len(W) else min((W[b - 1]["end"] + W[b]["start"]) / 2, W[b - 1]["end"] + 0.5)
            out = os.path.join(N.AUD, lid, p["slide"] + ".mp3"); d = t1 - t0
            # Until 25 December 2026 this cut was made with "-ss" and "-to" after the input and a fade-out timed from the start
            # of the cut. ffmpeg timed that fade from the start of the whole take, so every slide after the first in a passage
            # was silent from the moment the take had run for as long as that slide lasts (528 of 668 files). N.encode cuts
            # first and fades after, and brings each slide to the course loudness.
            lu = N.encode(src, out, t0, t1, text=p["text"])
            name = N.LAST.get("name")
            if lu is None:
                print("SILENT after cutting, not saved: %s %s" % (lid, p["slide"])); continue
            dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out], capture_output=True, text=True).stdout.strip() or 0)
            prev = man["files"].get("%s/%s.mp3" % (lid, p["slide"]), {})
            man["files"]["%s/%s.mp3" % (lid, p["slide"])] = {"text": p["text"], "characters": len(p["text"]), "seconds": round(dur, 1), "date": prev.get("date") or datetime.date.today().isoformat(), "take": 1, "passage": name, "lufs": round(lu, 1)}
            if prev.get("date"): man["files"]["%s/%s.mp3" % (lid, p["slide"])]["cut_again"] = datetime.date.today().isoformat()
            if gap is not None: man["files"]["%s/%s.mp3" % (lid, p["slide"])]["pause_at_cut"] = round(gap, 2)
            if name: man["files"]["%s/%s.mp3" % (lid, p["slide"])]["name_secs"] = name
            saved += 1
    json.dump(man, open(N.MAN, "w", encoding="utf8"), ensure_ascii=False, indent=1)
    gaps.sort()
    print("%d takes matched; %d slide files saved; shortest pauses at a cut: %s" % (len(audio), saved, ", ".join("%s %s %.2fs" % (l, s, g) for g, l, s in gaps[:4]) or "none"))
    short = [x for x in gaps if x[0] < 0.3]
    if short: print("CHECK BY EAR (pause under 0.3 s): " + ", ".join("%s %s" % (l, s) for g, l, s in short))
    for lid in sorted({v["lesson"] for v in idx.values()}):
        ss = N.slides(lid); miss = [sid for sid, _ in ss if not os.path.exists(os.path.join(N.AUD, lid, sid + ".mp3"))]
        if miss and len(miss) < len(ss): print("still without audio in %s: %s" % (lid, ", ".join(miss)))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "prep": prep(a[1:])
    elif a and a[0] == "sent": sent(a[1:])
    elif a and a[0] == "fetch": fetch(a[1:])
    elif a and a[0] == "index": index_from_manifest()
    else: print(__doc__)
