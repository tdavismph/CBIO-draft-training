#!/usr/bin/env python3
"""Loudness of the recorded narration.

  python3 tools/narr_loudness.py --check            measure every recording; list those that are silent, that fall silent
                                                    before their end, or that are more than 1 LU from the course loudness.
                                                    Exit code 1 if any is listed. Changes nothing.
  python3 tools/narr_loudness.py [--single-takes]   bring every recording that is off the course loudness to it (the file
                                                    is decoded, levelled with a peak limiter and saved again in the same
                                                    format), then write each file's loudness in the manifest ("lufs").
                                                    --single-takes leaves files cut from a passage alone.

The course loudness is narration.TARGET_LUFS (-18 LUFS, mono). New recordings are levelled when they are fetched
(tools/narration.py and tools/narr_passage.py), so this tool is needed only for files made before 25 December 2026 and as a check.
A silent file cannot be repaired here: the slide must be cut again from its take (narr_passage.py index, fetch) or recorded again.
"""
import json, os, subprocess, sys, re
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
    return key, N.loudness(p), tail_level(p)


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
    silent = [k for k, lu, tl in got if lu is None]
    cutoff = [k for k, lu, tl in got if lu is not None and tl < -60]
    off = [(k, lu) for k, lu, tl in got if lu is not None and abs(lu - N.TARGET_LUFS) > N.TOLERANCE]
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
        lus = [lu for _, lu, _ in got if lu is not None]
        print("%d recordings measured; %d silent; %d fall silent before the end; %d more than %g LU from %g LUFS; loudest %.1f, quietest %.1f LUFS"
              % (len(got), len(silent), len(cutoff), len(off), N.TOLERANCE, N.TARGET_LUFS, max(lus) if lus else 0, min(lus) if lus else 0))
        return 1 if silent or cutoff or off or missing else 0
    with ThreadPoolExecutor(2) as ex:
        done = dict(ex.map(level, [k for k, _ in off]))
    after = dict((k, lu) for k, lu, _ in got)
    for k in done:
        after[k] = N.loudness(os.path.join(N.AUD, k))
    man = N.manifest()  # read again: another tool may have written it meanwhile
    for k, lu in after.items():
        if k in man["files"] and lu is not None:
            man["files"][k]["lufs"] = round(lu, 1)
            if k in done:
                man["files"][k]["levelled"] = "2026-12-25" if "levelled" not in man["files"][k] else man["files"][k]["levelled"]
    man["loudness"] = "Every file is brought to about %g LUFS (mono speech) with a peak limiter before it is saved. 'lufs' is the measured loudness of the saved file." % N.TARGET_LUFS
    json.dump(man, open(N.MAN, "w", encoding="utf8"), ensure_ascii=False, indent=1)
    print("%d recordings measured; %d levelled; %d silent; %d fall silent before the end" % (len(got), len(done), len(silent), len(cutoff)))
    return 1 if silent or cutoff else 0


if __name__ == "__main__":
    sys.exit(main())
