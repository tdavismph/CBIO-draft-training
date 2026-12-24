#!/usr/bin/env python3
"""Narration helper (Step 7a).

  python3 tools/narration.py todo <lesson> [--json]   print the text to narrate for each slide that has no audio file yet
  python3 tools/narration.py fetch <lesson> <status.json> [...]
                                                      read saved ElevenLabs run-status results, match each finished take to its
                                                      slide by its text, download it, re-encode it (mono, 24 kHz, 32 kbps MP3)
                                                      to docs/audio/en/<lesson>/<slide>.mp3 and record it in the manifest
  python3 tools/narration.py report                   list lessons with and without audio

One audio file per slide. One take per slide. The manifest (docs/audio/en/manifest.json) holds the script text and date for each file.
The text sent to the voice is the slide's narration with a few spellings changed so that names are read correctly (see say()).
"""
import json, os, re, subprocess, sys, datetime, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LES = os.path.join(ROOT, "docs/content/en/lessons")
AUD = os.path.join(ROOT, "docs/audio/en")
MAN = os.path.join(AUD, "manifest.json")
VOICE = {"voice_id": "dInDfi2rwzYkrgMV18kn", "voice_name": "Richard - Calm Ghanaian Professional", "model_id": "eleven_multilingual_v2"}


def say(t):
    """Narration text as sent to the voice."""
    t = t.replace("CBIO+", "C-B-I-O plus").replace("CBIO", "C-B-I-O")
    t = t.replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')
    t = re.sub(r"\s*\n\s*", "\n", t.strip())
    return t


def norm(t):
    return re.sub(r"[^a-z0-9]+", "", t.lower())


def slides(lid):
    L = json.load(open(os.path.join(LES, lid + ".json"), encoding="utf8"))
    return [(s["id"], say(s["nar"])) for s in L["slides"] if s.get("nar")]


def manifest():
    try:
        return json.load(open(MAN, encoding="utf8"))
    except Exception:
        return {"voice": VOICE, "note": "One file per slide, one take per slide. 'text' is the script sent to the voice.", "files": {}}


def todo(lid, as_json=False):
    if as_json:  # the list of scripts, ready to pass to the speech flow
        items = [{"text": t} for sid, t in slides(lid) if not os.path.exists(os.path.join(AUD, lid, sid + ".mp3"))]
        print("%s: %d slides, %d characters" % (lid, len(items), sum(len(i["text"]) for i in items)))
        print(json.dumps(items, ensure_ascii=False))
        return
    n = 0
    for sid, t in slides(lid):
        if os.path.exists(os.path.join(AUD, lid, sid + ".mp3")):
            continue
        n += len(t)
        print("### %s %s (%d characters)\n%s\n" % (lid, sid, len(t), t))
    print("TOTAL %d characters to narrate in %s" % (n, lid))


def takes(data, found):
    """Collect (text, url, generation id) for each finished take in a run-status result."""
    links = {x.get("generation_id"): x.get("download_url") for x in data.get("generation_links", [])}
    for g in data.get("generations", []):
        if g.get("status") == "completed" and g.get("modality") == "audio" and g.get("prompt"):
            url = links.get(g["id"]) or g.get("content_url")
            if url:
                found.append((g["prompt"], url, g["id"]))


def fetch(lid, files):
    want = {norm(t): (sid, t) for sid, t in slides(lid)}
    found = []
    for f in files:
        raw = open(f, encoding="utf8").read()
        try:
            data = json.loads(raw)
        except Exception:
            data = json.loads(raw[raw.index("{"):])
        takes(data, found)
    man = manifest()
    os.makedirs(os.path.join(AUD, lid), exist_ok=True)
    done = 0
    for txt, url, sess in found:
        key = norm(txt)
        hit = want.get(key)
        if not hit and len(txt) >= 190:  # the status result cuts long prompts at 200 characters
            cands = [v for k, v in want.items() if k.startswith(key[:-3])]
            hit = cands[0] if len(cands) == 1 else None
        if not hit:
            continue
        sid, t = hit
        out = os.path.join(AUD, lid, sid + ".mp3")
        if os.path.exists(out):
            continue
        tmp = "/tmp/nar_%s_%s.src" % (lid, sid)
        r = subprocess.run(["curl", "-sS", "-L", "--fail", "-o", tmp, url])
        if r.returncode != 0 or os.path.getsize(tmp) < 2000:
            print("DOWNLOAD FAILED", lid, sid)
            continue
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-ac", "1", "-ar", "24000", "-b:a", "32k", out], check=True)
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out], capture_output=True, text=True).stdout.strip() or 0)
        man["files"]["%s/%s.mp3" % (lid, sid)] = {"text": t, "characters": len(t), "seconds": round(dur, 1), "date": datetime.date.today().isoformat(), "take": 1}
        done += 1
        print("saved %s/%s.mp3  %.0f s  %d KB" % (lid, sid, dur, os.path.getsize(out) // 1024))
    json.dump(man, open(MAN, "w", encoding="utf8"), ensure_ascii=False, indent=1)
    missing = [sid for sid, _ in slides(lid) if not os.path.exists(os.path.join(AUD, lid, sid + ".mp3"))]
    print("%d saved; %d takes found in the status files; slides still without audio: %s" % (done, len(found), ", ".join(missing) or "none"))


def report():
    tot = 0
    for f in sorted(glob.glob(os.path.join(LES, "*.json"))):
        lid = os.path.basename(f)[:-5]
        ss = slides(lid)
        have = [sid for sid, _ in ss if os.path.exists(os.path.join(AUD, lid, sid + ".mp3"))]
        left = sum(len(t) for sid, t in ss if sid not in have)
        tot += left
        print("%-8s %2d of %2d slides narrated; %6d characters left" % (lid, len(have), len(ss), left))
    print("characters left in built lessons: %d" % tot)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "todo":
        todo(a[1], "--json" in a)
    elif a and a[0] == "fetch":
        fetch(a[1], a[2:])
    elif a and a[0] == "report":
        report()
    else:
        print(__doc__)
