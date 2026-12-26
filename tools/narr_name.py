#!/usr/bin/env python3
"""The spoken name "C-B-I-O" in the narration.

The voice reads the name letter by letter, slowly: measured in Module 6, the name lasted 1.5 to 2.6 seconds, with pauses of
up to 0.4 seconds between the letters. The project lead listened to samples on 26 December 2026 and chose this treatment,
which makes no new speech and uses no credits:

  1. each pause between the letters is cut to about 0.035 seconds;
  2. the name is then played 35% faster, at the same pitch, but never so fast that it lasts less than one second
     (in some takes the voice already says the name quickly, and those are left almost or wholly as recorded);
  3. where the name would still last more than 1.3 seconds (the voice held each letter and let it trail off), the
     trailing end of each letter is shortened too, and the name is played as much faster as brings it to about
     1.15 seconds (at most 70% faster).

narration.encode() calls shorten() on every recording whose script holds the name, so new recordings get the same treatment.

  python3 tools/narr_name.py --check     list recordings whose script holds the name and that have not been treated
  python3 tools/narr_name.py             treat those recordings (each is decoded, treated, levelled and saved again)

The name is found by lining the recording up with its own script, offline (pocketsphinx; `pip install pocketsphinx`).
Tested on the nine times the name is spoken in Module 6, against the word timings of the voice service: all nine were
found, each within 0.11 seconds. Needs numpy. A recording in which the name is not found as many times as its script
holds it, or is found in a span too short to hold four letters, is left alone and listed.
"""
import json, os, re, subprocess, sys, tempfile, wave, datetime

SPEED, LONG_AFTER, FIT_TO, MAX_SPEED, PAUSE, FLOOR, SHORTEST = 1.35, 1.3, 1.15, 1.7, 0.035, 1.0, 0.7
NAME = "C-B-I-O"
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "twenty thirty forty fifty sixty seventy eighty ninety".split()


def _num(n):
    n = int(n)
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10 - 2] + ("" if n % 10 == 0 else " " + ONES[n % 10])
    if n < 1000: return ONES[n // 100] + " hundred" + ("" if n % 100 == 0 else " " + _num(n % 100))
    if n < 1000000: return _num(n // 1000) + " thousand" + ("" if n % 1000 == 0 else " " + _num(n % 1000))
    return ""


_known = None


def _words(text, model):
    """The script as the words the recogniser knows. Words missing from its dictionary are left out; it copes with the gaps."""
    global _known
    if _known is None:
        _known = {l.split()[0] for l in open(os.path.join(model, "en-us", "cmudict-en-us.dict"), encoding="utf8") if l.strip()}
    t = text.replace(NAME, " c b i o ")
    t = re.sub(r"(\d),(\d{3})", r"\1\2", t)
    t = re.sub(r"\d+", lambda m: " " + _num(m.group(0)) + " ", t)
    t = re.sub(r"[^a-zA-Z' ]+", " ", t).lower()
    return [w for w in (x.strip("'") for x in t.split()) if w in _known]


def find(path, text):
    """Where the name is spoken in a sound file: [(start, end)] in seconds, or None if it could not be found as many
    times as the script holds it (or pocketsphinx is missing)."""
    try:
        from pocketsphinx import Decoder, get_model_path
    except ImportError:
        return None
    model = get_model_path()
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    for beams in ({"beam": 1e-100, "wbeam": 1e-80, "pbeam": 1e-100}, {"beam": 1e-200, "wbeam": 1e-150, "pbeam": 1e-200}):
        # A wide search, and a wider one where that fails. The recogniser's usual, narrower search lost the thread in 6 of
        # 158 recordings and put the name in too short a span in others (26 December 2026).
        d = Decoder(hmm=os.path.join(model, "en-us", "en-us"), dict=os.path.join(model, "en-us", "cmudict-en-us.dict"), loglevel="FATAL", **beams)
        try:
            d.set_align_text(" ".join(_words(text, model))); d.start_utt(); d.process_raw(raw, full_utt=True); d.end_utt()
            segs = [(s.word.split("(")[0], s.start_frame / 100.0, (s.end_frame + 1) / 100.0) for s in d.seg() if s.word not in ("<sil>", "(NULL)")]
        except Exception:
            continue
        occ, i = [], 0
        while i < len(segs) - 3:
            if [x[0] for x in segs[i:i + 4]] == ["c", "b", "i", "o"]:
                occ.append((segs[i][1], segs[i + 3][2])); i += 4
            else:
                i += 1
        # four letters cannot be said in under 0.7 seconds: such a line-up has gone wrong, so try the wider search
        if len(occ) == text.count(NAME) and all(b - a >= SHORTEST for a, b in occ):
            return occ
    return None


def _env(x, sr, hop=0.005, win=0.010):
    import numpy as np
    n, w = int(hop * sr), int(win * sr); k = (len(x) - w) // n
    if k <= 0: return np.array([])
    idx = np.arange(k)[:, None] * n + np.arange(w)[None, :]
    return 20 * np.log10(np.sqrt((x[idx] ** 2).mean(1)) + 1e-9)


def _quiet(x, sr, a, b, drop, minlen, guard=0.0, hop=0.005):
    """Stretches inside a..b where the level is more than `drop` dB under the peak of the span for `minlen` seconds or
    longer. A stretch that touches either end of the span, or starts in its first `guard` seconds, is not counted."""
    e = _env(x[int(a * sr):int(b * sr)], sr, hop)
    if not len(e): return []
    low = e < e.max() - drop; out = []; i = 0
    while i < len(low):
        if low[i]:
            j = i
            while j < len(low) and low[j]: j += 1
            if (j - i) * hop >= minlen and i > 0 and j < len(low) and i * hop >= guard: out.append((a + i * hop, a + j * hop))
            i = j
        else:
            i += 1
    return out


def _join(a, b, n):
    """a then b, crossfaded over n samples at equal power."""
    import numpy as np
    n = min(n, len(a), len(b))
    if n <= 0: return np.concatenate([a, b])
    t = np.linspace(0, np.pi / 2, n, dtype=np.float32)
    return np.concatenate([a[:-n], a[-n:] * np.cos(t) + b[:n] * np.sin(t), b[n:]])


def _cut(x, sr, a, b, quiet, keep, fade):
    """The span a..b with each quiet stretch cut down to `keep` seconds."""
    out, pos, first = None, a, True
    for p, q in quiet:
        if q - p <= keep + 2 * fade: continue
        seg = x[int(pos * sr):int((p + keep / 2) * sr)]
        out = seg.copy() if first else _join(out, seg, int(fade * sr))
        first = False; pos = q - keep / 2 - fade
    seg = x[int(pos * sr):int(b * sr)]
    return seg.copy() if first else _join(out, seg, int(fade * sr))


def _faster(seg, sr, factor):
    import numpy as np
    if abs(factor - 1) < 1e-3: return seg
    r = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", "-af", "atempo=%.3f" % factor, "-f", "f32le", "-ar", str(sr), "-ac", "1", "-"],
                       input=seg.astype(np.float32).tobytes(), capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32).copy()


def treat(x, sr, occ):
    """The samples x with the name shortened at each (start, end) in occ. Returns (samples, [(length before, length after)])."""
    import numpy as np
    out, pos, rep, cf = np.zeros(0, dtype=np.float32), 0, [], int(0.010 * sr)
    for a, b in sorted(occ):
        e = _env(x[int(a * sr):int(b * sr)], sr)                      # draw the ends of the span in to where the voice sounds,
        if len(e):                                                     # so that the words either side are left as they are
            on = np.where(e > e.max() - 30)[0]
            a, b = a + max(0.0, on[0] * 0.005 - 0.02), a + min(b - a, on[-1] * 0.005 + 0.03)
        seg = _cut(x, sr, a, b, _quiet(x, sr, a, b, 24.0, 0.06), PAUSE, 0.008)
        speed = min(SPEED, max(1.0, len(seg) / sr / FLOOR))
        if len(seg) / sr / SPEED > LONG_AFTER:
            seg = _cut(x, sr, a, b, _quiet(x, sr, a, b, 15.0, 0.08, guard=0.2), 0.04, 0.012)   # the hiss that starts the C is in the guard
            speed = min(MAX_SPEED, max(SPEED, len(seg) / sr / FIT_TO))
        seg = _faster(seg, sr, speed)
        pre = x[pos:int(a * sr)]
        out = _join(out, pre, cf) if len(out) else pre.copy()
        out = _join(out, seg, cf) if len(out) else seg
        pos = int(b * sr); rep.append((round(b - a, 2), round(len(seg) / sr, 2)))
    return (_join(out, x[pos:], cf) if len(out) else x[pos:]), rep


def shorten(wav, text, sr=24000):
    """Shorten the name wherever it is spoken in a sound file (rewritten in place as 32-bit float WAV). Returns the list
    of (length before, length after) in seconds, [] if the script does not hold the name, or None if nothing could be done."""
    if NAME not in text: return []
    try:
        import numpy as np
    except ImportError:
        print("numpy is missing: the name was not shortened in %s" % wav); return None
    occ = find(wav, text)
    if occ is None:
        print("NAME NOT FOUND as often as the script holds it (or pocketsphinx is missing): %s left as recorded" % wav); return None
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout
    y, rep = treat(np.frombuffer(b, dtype=np.float32).copy(), sr, occ)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", "-c:a", "pcm_f32le", wav], input=y.astype(np.float32).tobytes(), check=True)
    return rep


def main():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import narration as N
    man = N.manifest()
    todo = sorted(k for k, e in man["files"].items() if NAME in e.get("text", "") and "name_secs" not in e and os.path.exists(os.path.join(N.AUD, k)))
    if "--check" in sys.argv:
        for k in todo: print("NAME NOT SHORTENED:", k)
        n = sum(1 for e in man["files"].values() if NAME in e.get("text", ""))
        print("%d recordings hold the name; %d not yet treated" % (n, len(todo)))
        return 1 if todo else 0
    done = 0
    for k in todo:
        p = os.path.join(N.AUD, k); tmp = p[:-4] + ".name.mp3"
        lu = N.encode(p, tmp, text=man["files"][k]["text"])
        if lu is None or N.LAST.get("name") is None:
            if os.path.exists(tmp): os.remove(tmp)
            continue
        os.replace(tmp, p)
        e = man["files"][k]; e["lufs"] = round(lu, 1); e["name_secs"] = N.LAST["name"]; e["name_shortened"] = datetime.date.today().isoformat()
        e["seconds"] = round(float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip() or 0), 1)
        done += 1
    cur = N.manifest()   # read again: another tool may have written it meanwhile
    for k in todo:
        if "name_secs" in man["files"][k] and k in cur["files"] and cur["files"][k].get("text") == man["files"][k]["text"]:
            cur["files"][k].update({f: man["files"][k][f] for f in ("lufs", "name_secs", "name_shortened", "seconds")})
    json.dump(cur, open(N.MAN, "w", encoding="utf8"), ensure_ascii=False, indent=1)
    print("%d recordings treated; %d left as recorded" % (done, len(todo) - done))
    return 0 if done == len(todo) else 1


if __name__ == "__main__":
    sys.exit(main())
