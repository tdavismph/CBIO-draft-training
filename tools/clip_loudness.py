#!/usr/bin/env python3
"""Brings the narration of the site-visit clips to the course loudness (narration.TARGET_LUFS), shot by shot.

  python3 tools/clip_loudness.py            level docs/clips/clip*.mp4 (the picture is copied as it is; only the sound is saved again)
  python3 tools/clip_loudness.py --check    measure each shot of each clip and change nothing

Each shot of a clip was a separate take, and the takes came back at different levels (from -22 to -36 dB within one clip).
The shots are found from the subtitles: a new shot starts after each pause of 0.7 seconds that tools/build_clips.py put
between shots. The level changes in that pause.
"""
import json, os, re, subprocess, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import narration as N
CL = os.path.join(N.ROOT, "docs", "clips")


def lufs(path, t0, t1):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vn", "-af", "atrim=start=%.3f:end=%.3f,ebur128" % (t0, t1), "-f", "null", "-"], capture_output=True, text=True)
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    return float(m[-1]) if m and float(m[-1]) > -69 else None


def shots(meta):
    """Start and end time of each shot, from the subtitles."""
    subs, cuts = meta["subs"], [0.0]
    for a, b in zip(subs, subs[1:]):
        if b[0] - a[1] > 0.5:
            cuts.append(round((a[1] + b[0]) / 2, 3))
    return list(zip(cuts, cuts[1:] + [meta["seconds"] + 5]))


def main():
    check = "--check" in sys.argv
    for mp4 in sorted(glob.glob(os.path.join(CL, "clip*.mp4"))):
        meta = json.load(open(mp4[:-4] + ".json", encoding="utf8"))
        sh = shots(meta)
        before = [lufs(mp4, a, b) for a, b in sh]
        name = os.path.basename(mp4)
        vals = [x for x in before if x is not None]
        if check or all(abs(x - N.TARGET_LUFS) <= 1.5 for x in vals):
            print("%s: %d shots, from %.1f to %.1f LUFS%s" % (name, len(sh), min(vals), max(vals), "" if check else " (left as it is)"))
            continue
        fl = ["volume=enable='between(t,%.3f,%.3f)':volume=%.2fdB" % (a, b, max(-12, min(26, N.TARGET_LUFS - lu))) for (a, b), lu in zip(sh, before) if lu is not None]
        tmp = mp4[:-4] + ".lvl.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp4, "-c:v", "copy", "-af", ",".join(fl) + ",alimiter=limit=%.3f:attack=5:release=50:level=false" % N.PEAK_LIMIT,
                        "-c:a", "aac", "-b:a", "64k", "-ac", "1", "-movflags", "+faststart", tmp], check=True)
        after = [x for x in (lufs(tmp, a, b) for a, b in sh) if x is not None]
        os.replace(tmp, mp4)
        print("%s: %d shots, from %.1f to %.1f LUFS before; from %.1f to %.1f LUFS now" % (name, len(sh), min(vals), max(vals), min(after), max(after)))


if __name__ == "__main__":
    main()
