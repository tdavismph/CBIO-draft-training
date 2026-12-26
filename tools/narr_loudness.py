#!/usr/bin/env python3
"""Loudness of the recorded narration.

  python3 tools/narr_loudness.py --check            measure every recording; list those that are silent, that fall silent
                                                    before their end, that are more than 1 LU from the course loudness, or
                                                    in which the voice's level moves by more than 6 dB (a voice that fades).
                                                    Exit code 1 if any is listed. Changes nothing.
  python3 tools/narr_loudness.py [--single-takes]   bring every recording that is off the course loudness to it, and even out
                                                    every recording in which the voice fades (the file is decoded, evened,
                                                    levelled with a peak limiter and saved again in the same format), then
                                                    write each file's loudness in the manifest ("lufs").
                                                    --single-takes leaves files cut from a passage alone.

The course loudness is narration.TARGET_LUFS (-18 LUFS, mono). New recordings are levelled when they are fetched
(tools/narration.py and tools/narr_passage.py), so this tool is needed only for files made before 25 December 2026 and as a check.
A silent file cannot be repaired here: the slide must be cut again from its take (narr_passage.py index, fetch) or recorded again.
"""
import json, os, subprocess, sys, re, datetime
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import narration as N


def tail_level(path, secs=4):
    """Mean level of the last seconds of a file in dB, to find a recording that falls silent before its end."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-sseof", "-%d" % secs, "-i", path, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True)
    m = re.search(r"mean_volume:\s+(-?[\d.]+|-inf) dB", r.stderr)
    return -99.0 if not m or m.group(1) == "-inf" else float(m.group(1))


def measure(key):
    p = os.path.join(N.AUD, key)
    return key, N.loudness(p), tail_level(p), N.level_spread(p)


def level(key):
    p = os.path.join(N.AUD, key)
    tmp = p[:-4] + ".lvl.mp3"
    lu = N.encode(p, tmp)
    if lu is None:
        return key, None
    os.replace(tmp, p)
    return key, lu


def main():
    check, single = "--check" in sys.argv, "--single-takes" in sys.argv
    man = N.manifest()
    keys = sorted(k for k, e in man["files"].items() if os.path.exists(os.path.join(N.AUD, k)) and not (single and e.get("passage")))
    with ThreadPoolExecutor(2) as ex:
        got = list(ex.map(measure, keys))
    silent = [k for k, lu, tl, sp in got if lu is None]
    cutoff = [k for k, lu, tl, sp in got if lu is not None and tl < -60]
    off = [(k, lu) for k, lu, tl, sp in got if lu is not None and abs(lu - N.TARGET_LUFS) > N.TOLERANCE]
    fades = [(k, sp) for k, lu, tl, sp in got if lu is not None and sp is not None and sp > N.RIDE_OVER and k not in cutoff]
    if any(sp is None for _, lu, _, sp in got if lu is not None):
        print("numpy is missing: the check for a voice that fades was not made")
    missing = [k for k in man["files"] if not os.path.exists(os.path.join(N.AUD, k))]
    for k in silent:
        print("SILENT:", k)
    for k in cutoff:
        print("FALLS SILENT BEFORE ITS END:", k)
    for k in missing:
        print("IN THE MANIFEST BUT NOT ON DISK:", k)
    if check:
        for k, lu in off:
            print("OFF LEVEL: %s %.1f LUFS" % (k, lu))
        for k, sp in fades:
            print("VOICE FADES: %s level moves by %.1f dB within the file" % (k, sp))
        lus = [lu for _, lu, _, _ in got if lu is not None]
        sps = [sp for _, lu, _, sp in got if lu is not None and sp is not None]
        print("%d recordings measured; %d silent; %d fall silent before the end; %d more than %g LU from %g LUFS; loudest %.1f, quietest %.1f LUFS; in %d the voice's level moves by more than %g dB (largest %.1f dB)"
              % (len(got), len(silent), len(cutoff), len(off), N.TOLERANCE, N.TARGET_LUFS, max(lus) if lus else 0, min(lus) if lus else 0, len(fades), N.RIDE_OVER, max(sps) if sps else 0))
        return 1 if silent or cutoff or off or missing or fades else 0
    with ThreadPoolExecutor(2) as ex:
        done = dict(ex.map(level, sorted({k for k, _ in off} | {k for k, _ in fades})))
    faded = dict(fades)
    after = dict((k, lu) for k, lu, _, _ in got)
    for k in done:
        after[k] = N.loudness(os.path.join(N.AUD, k))
    man = N.manifest()  # read again: another tool may have written it meanwhile
    for k, lu in after.items():
        if k in man["files"] and lu is not None:
            man["files"][k]["lufs"] = round(lu, 1)
            if k in done:
                man["files"][k]["levelled"] = "2026-12-25" if "levelled" not in man["files"][k] else man["files"][k]["levelled"]
            if k in done and k in faded:
                man["files"][k]["evened"] = datetime.date.today().isoformat()
                man["files"][k]["level_moved_db"] = round(faded[k], 1)
    man["loudness"] = "Every file is brought to about %g LUFS (mono speech) with a peak limiter before it is saved. 'lufs' is the measured loudness of the saved file. Where the voice's level moved by more than %g dB within a file, the quiet stretches were turned up: 'evened' is the date and 'level_moved_db' is how far the level moved before." % (N.TARGET_LUFS, N.RIDE_OVER)
    json.dump(man, open(N.MAN, "w", encoding="utf8"), ensure_ascii=False, indent=1)
    print("%d recordings measured; %d levelled or evened (%d for a voice that fades); %d silent; %d fall silent before the end" % (len(got), len(done), len(faded), len(silent), len(cutoff)))
    return 1 if silent or cutoff else 0


if __name__ == "__main__":
    sys.exit(main())
