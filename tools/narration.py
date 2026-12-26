#!/usr/bin/env python3
"""Narration helper (Step 7a).

  python3 tools/narration.py todo <lesson> [--json]   print the text to narrate for each slide that has no audio file yet
  python3 tools/narration.py fetch <lesson> <status.json> [...]
                                                      read saved ElevenLabs run-status results, match each finished take to its
                                                      slide by its text, download it, bring it to the course loudness, re-encode it
                                                      (mono, 24 kHz, 32 kbps MP3) to docs/audio/en/<lesson>/<slide>.mp3 and record it in the manifest
  python3 tools/narration.py report                   list lessons with and without audio

One audio file per slide. One take per slide. The manifest (docs/audio/en/manifest.json) holds the script text and date for each file.
The text sent to the voice is the slide's narration with a few spellings changed so that names are read correctly (see say()).
"""
import json, os, re, subprocess, sys, datetime, glob

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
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


# Every recording is brought to one loudness before it is saved, because the voice service returns takes at very
# different levels (measured on 25 December 2026: from -42 to -20 LUFS). -18 LUFS is a common level for mono speech.
TARGET_LUFS, PEAK_LIMIT, TOLERANCE = -18.0, 0.84, 1.0   # the limit is about -1.5 dB below full scale


def loudness(path):
    """Integrated loudness of an audio file in LUFS (EBU R 128), or None if it is silent or too short to measure."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True)
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    v = float(m[-1]) if m else None
    return None if v is None or v <= -69 else v


# One gain for a whole file does not mend a voice that fades. Measured on 26 December 2026, after every file had been
# brought to the course loudness: in 305 of 1,084 files the voice's level moved by more than 6 dB within the file, and in
# 56 by more than 15 dB (a long take starts loud and is far quieter by its end). even() follows the level of the speech
# over about six seconds at a time and turns the quiet stretches up. A change of less than RIDE_FREE dB is left alone, so
# the stress on single words and sentences stays as the voice gave it. encode() uses it on any sound whose level moves by
# more than RIDE_OVER dB. It needs numpy; without numpy the sound is saved unevened and narr_loudness.py --check lists it.
RIDE_OVER, RIDE_FREE, RIDE_SR = 6.0, 2.0, 24000


def _samples(path, sr=RIDE_SR):
    import numpy as np
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(b, dtype=np.float32).copy()


def _speech_level(x, sr, hop=0.05, win=3.0):
    """Level of the speech in dB at each hop, taken over `win` seconds either side and counting only the moments when
    the voice is sounding (so that pauses do not pull the level down). Returns (level, sounding) or (None, None)."""
    import numpy as np
    n = int(hop * sr); k = len(x) // n
    if k < 4:
        return None, None
    p = (x[:k * n].reshape(k, n).astype(np.float64) ** 2).mean(1) + 1e-12
    db = 10 * np.log10(p)
    w = int(2.0 / hop)
    pad = np.pad(db, w, mode="edge")
    lmax = np.array([pad[i:i + 2 * w + 1].max() for i in range(k)])
    act = (db > lmax - 25) & (db > -75)          # sounding: within 25 dB of the loudest moment two seconds either side
    if act.sum() < 4:
        return None, None
    W = int(win / hop)
    c1 = np.concatenate([[0], np.cumsum(np.where(act, p, 0.0))]); c2 = np.concatenate([[0], np.cumsum(act.astype(float))])
    lo = np.clip(np.arange(k) - W, 0, k); hi = np.clip(np.arange(k) + W + 1, 0, k)
    cnt = c2[hi] - c2[lo]
    L = np.where(cnt >= 6, 10 * np.log10(np.maximum(c1[hi] - c1[lo], 1e-12) / np.maximum(cnt, 1)), np.nan)
    ok = ~np.isnan(L)
    if ok.sum() < 2:
        return None, None
    return np.interp(np.arange(k), np.arange(k)[ok], L[ok]), act


def level_spread(path):
    """By how many dB the level of the speech moves within a file (between its quietest and loudest six seconds).
    None if numpy is missing."""
    try:
        import numpy as np
    except ImportError:
        return None
    L, act = _speech_level(_samples(path, 16000), 16000)
    if L is None:
        return 0.0
    v = L[act]
    return float(np.percentile(v, 98) - np.percentile(v, 2))


def even(wav):
    """Even out the level of the speech in a sound file (rewritten in place as 32-bit float WAV at RIDE_SR). Returns
    the range of gain applied in dB, or 0 if the sound was left alone."""
    try:
        import numpy as np
    except ImportError:
        print("numpy is missing: %s saved without evening out its level" % wav)
        return 0.0
    x = _samples(wav); sr = RIDE_SR; hop = 0.05
    moved = 0.0
    for _ in range(3):   # a second or third pass mends what the slow-moving gain left where the level fell quickly
        L, act = _speech_level(x, sr, hop)
        if L is None:
            break
        v = L[act]
        if np.percentile(v, 98) - np.percentile(v, 2) <= (RIDE_OVER - 0.5 if not moved else RIDE_OVER - 1.0):   # a margin under the limit that --check uses
            break
        g = np.percentile(v, 70) - L                                   # bring every stretch toward the level of the louder part
        g = np.sign(g) * np.maximum(0.0, np.abs(g) - RIDE_FREE)        # leave small changes alone
        g = np.clip(g, -6.0, 24.0)
        s = int(1.0 / hop); ker = np.exp(-0.5 * (np.arange(-3 * s, 3 * s + 1) / s) ** 2); ker /= ker.sum()
        g = np.convolve(np.pad(g, 3 * s, mode="edge"), ker, mode="valid")   # the gain moves slowly: about one second
        gs = np.interp(np.arange(len(x)), (np.arange(len(g)) + 0.5) * int(hop * sr), g)
        x = (x * 10 ** (gs / 20)).astype(np.float32)
        moved += float(g.max() - g.min())
    if not moved:
        return 0.0
    y = x
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", "-c:a", "pcm_f32le", wav], input=y.tobytes(), check=True)
    return moved


LAST = {}   # what the last encode() did besides levelling: {"name": [(seconds before, seconds after), ...] or None, "evened": dB}


def encode(src, out, t0=None, t1=None, text=None):
    """Save src (or the part of it from t0 to t1 seconds) as the course's audio format: mono, 24 kHz, 32 kbps MP3, at
    TARGET_LUFS, with the level of the speech evened out where it moves by more than RIDE_OVER dB (see even()). Where
    `text` (the script) holds the name C-B-I-O, the name is shortened first (tools/narr_name.py); LAST says what was done. Returns the loudness of the saved sound, or None if the sound is silent (nothing is saved then)."""
    tmp1, tmp2 = out + ".a.wav", out + ".b.wav"
    try:
        pre = []
        if t0 is not None:
            d = t1 - t0
            # atrim and asetpts first, so that the fades count time from the start of the cut and not from the start of the take
            pre = ["atrim=start=%.3f:end=%.3f" % (t0, t1), "asetpts=PTS-STARTPTS", "afade=t=in:d=0.03", "afade=t=out:st=%.3f:d=0.05" % max(0, d - 0.05)]
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src] + (["-af", ",".join(pre)] if pre else []) + ["-ac", "1", "-ar", "24000", "-c:a", "pcm_f32le", tmp1], check=True)
        lu = loudness(tmp1)
        if lu is None:
            return None
        LAST.clear()
        if text and "C-B-I-O" in text:
            import narr_name
            LAST["name"] = narr_name.shorten(tmp1, text)
        LAST["evened"] = even(tmp1)
        if LAST["evened"] or LAST.get("name"):
            lu = loudness(tmp1)
        gain, got = TARGET_LUFS - lu, None
        for _ in range(3):  # the limiter takes a little loudness away where it acts, so measure and correct
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp1, "-af", "volume=%.2fdB,alimiter=limit=%.3f:attack=5:release=50:level=false" % (gain, PEAK_LIMIT), "-c:a", "pcm_f32le", tmp2], check=True)
            got = loudness(tmp2)
            if got is None or abs(got - TARGET_LUFS) <= 0.3:
                break
            gain += TARGET_LUFS - got
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp2, "-ac", "1", "-ar", "24000", "-c:a", "libmp3lame", "-b:a", "32k", out], check=True)
        return got
    finally:
        for f in (tmp1, tmp2):
            if os.path.exists(f):
                os.remove(f)


def slides(lid):
    """Every script of a lesson with the name of its file: the narration of each slide (s05), and the narration that
    introduces an exercise where the exercise has its own (s10-q2 is the second exercise on slide 10)."""
    L = json.load(open(os.path.join(LES, lid + ".json"), encoding="utf8"))
    out = []
    for s in L["slides"]:
        if s.get("nar"):
            out.append((s["id"], say(s["nar"])))
        for k, a in enumerate(s.get("acts", []), 1):
            if a.get("nar"):
                out.append(("%s-q%d" % (s["id"], k), say(a["nar"])))
    return out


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
    # "media" gives the whole script of a take; "generations" cuts it at 200 characters, which cannot tell apart two
    # slides that differ only near the end (the two versions of a slide, for the Register and for paper)
    whole = {m.get("generation_id"): m.get("prompt") for m in data.get("media", []) if m.get("prompt")}
    for g in data.get("generations", []):
        if g.get("status") == "completed" and g.get("modality") == "audio" and g.get("prompt"):
            url = links.get(g["id"]) or g.get("content_url")
            if url:
                found.append((whole.get(g["id"]) or g["prompt"], url, g["id"]))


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
        lu = encode(tmp, out, text=t)
        if lu is None:
            print("SILENT TAKE, not saved", lid, sid)
            continue
        extra = {"name_secs": LAST["name"]} if LAST.get("name") else {}
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out], capture_output=True, text=True).stdout.strip() or 0)
        man["files"]["%s/%s.mp3" % (lid, sid)] = {"text": t, "characters": len(t), "seconds": round(dur, 1), "date": datetime.date.today().isoformat(), "take": 1, "lufs": round(lu, 1), **extra}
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
