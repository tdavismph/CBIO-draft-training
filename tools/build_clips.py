#!/usr/bin/env python3
"""Site-visit clips (Step 7b).

  python3 tools/build_clips.py storyboards            write a printable storyboard for each clip and content-src/clips.json
  python3 tools/build_clips.py prompts <clip>         write one prompt file for each still (.clips/<clip>/pNN.txt) and print the list to send
  python3 tools/build_clips.py narration <clip>       print the narration scripts of the clip, one for each shot
  python3 tools/build_clips.py fetch <clip> <status.json> [...]
                                                      download finished stills and narration takes from saved run-status results
  python3 tools/build_clips.py assemble <clip>        build docs/clips/<clip>.mp4 from the stills and the narration, with slow camera movement

Source: content-src/clips-src.json. Stills are drawings made with an image model and are labelled "Illustration" by the player.
No video is generated. Working files are kept in .clips/ (not committed); stills used in a built clip are copied to docs/clips/stills/.
"""
import json, os, re, sys, subprocess, hashlib, datetime, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = json.load(open(os.path.join(ROOT, "content-src/clips-src.json"), encoding="utf8"))
WORK = os.path.join(ROOT, ".clips")
OUT = os.path.join(ROOT, "docs/clips")
GAP = 0.7   # seconds of quiet after each shot's narration
W, H, FPS = 1280, 720, 25


def clip(cid):
    return next(c for c in SRC["clips"] if c["id"] == cid)


def say(t):
    return t.replace("CBIO+", "C-B-I-O plus").replace("CBIO", "C-B-I-O")


def norm(t):
    return re.sub(r"[^a-z0-9]+", "", t.lower())


def prompt_for(c, i):
    s = c["shots"][i]
    cast = [d for name, d in SRC["cast"].items() if re.search(r"\b%s\b" % name, s["img"])]
    p = "Scene: " + s["img"] + "\n\n"
    if cast:
        p += "The people named in the scene, who must look the same in every picture of this series: " + "; ".join(cast) + ". Other people are villagers in everyday clothes.\n\n"
    p += "Style: " + SRC["style"] + "\n\n"
    p += ("More on the style, so that every picture in the series matches. Use a limited palette: warm red-brown earth, soft greens, sky blue, cream, with small accents of yellow, orange and deep blue in the clothes. "
          "Shapes are simple, with clean outlines and flat areas of color, and very light shading. Faces are simple: two dots for eyes, a small line for the mouth, no detailed features, so that no real person could be recognized. "
          "Skin tones are warm brown. Adults are drawn with calm, kind expressions and respectful posture. Clothing is modest and typical of a rural African community: wraps, dresses, headscarves, shirts and trousers. "
          "Children, where they appear, are fully clothed and shown with a caring adult. The setting is always the same village: round and square houses with thatched or tin roofs, walls the color of earth, red paths, "
          "banana plants, a large shade tree, low green hills in the distance, a clear sky. Indoor scenes show a simple clean room with a mat on the floor and a small window. "
          "The picture must be gentle and dignified. Nothing frightening, no injury, no medical procedure, no blood, no weapons. No brand names, no flags, no religious symbols. "
          "Do not include any writing: no captions, no labels, no signs, no letters and no numbers anywhere, including on paper, boards, walls, clothing or screens; show paper and screens as blank or with simple marks only. "
          "Do not make it look like a photograph or a realistic painting. It is an illustration for a training course for community health workers. Fill the whole frame, landscape format, 16 by 9, with the main action in the middle third so that the picture can be slowly zoomed or panned.")
    return p


def storyboards():
    pdir = os.path.join(ROOT, "content-src/print")
    out = []
    for n, c in enumerate(SRC["clips"], 1):
        built = os.path.exists(os.path.join(OUT, c["id"] + ".mp4"))
        slug = re.sub(r"[^a-z0-9]+", "-", c["title"].lower()).strip("-")
        words = sum(len(s["nar"].split()) for s in c["shots"])
        md = ["# Clip storyboard %d: %s" % (n, c["title"]), "",
              "%s About %d words of narration, roughly %.1f minutes. Status: %s." % (c["about"], words, words / 140.0 + len(c["shots"]) * GAP / 60, "built, on the Site visit clips page" if built else "not built; this storyboard and script stand in for it"),
              "", "Each still is a drawing, labelled \"Illustration\" in the player. No photographs and no realistic images of people are used. The people and the village are the same in all eight clips: " + "; ".join(SRC["cast"].values()) + ". Names, people and events are invented.", "",
              "| Shot | Picture | Narration |", "|---|---|---|"]
        for i, s in enumerate(c["shots"], 1):
            md.append("| %d | %s | %s |" % (i, s["img"], s["nar"]))
            for st in c["stops"]:
                if st["after"] == i:
                    md.append("| | **Question stop** | %s **Answer:** %s %s |" % (st["q"], st["opts"][0], st["why"]))
        md += ["", "Other answers offered at the question stops: " + " ".join("(%d) %s." % (k + 1, "; ".join(st["opts"][1:])) for k, st in enumerate(c["stops"])), "",
               "Source: the lessons of Module %d and the sources listed in them. Draft for review." % c["module"], ""]
        open(os.path.join(pdir, "storyboard-%d-%s.md" % (n, slug)), "w", encoding="utf8").write("\n".join(md))
        e = {"id": c["id"], "title": c["title"], "about": c["about"], "built": built}
        tj = os.path.join(OUT, c["id"] + ".json")
        if built and os.path.exists(tj):
            e.update(json.load(open(tj, encoding="utf8")))
        out.append(e)
    json.dump(out, open(os.path.join(ROOT, "content-src/clips.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
    print("%d storyboards written; %d clips built" % (len(out), sum(1 for e in out if e["built"])))


def prompts(cid):
    c = clip(cid)
    d = os.path.join(WORK, cid)
    os.makedirs(d, exist_ok=True)
    items = []
    for i in range(len(c["shots"])):
        p = prompt_for(c, i)
        assert len(p) >= 2000, len(p)
        f = os.path.join(d, "p%02d.txt" % (i + 1))
        open(f, "w", encoding="utf8").write(p)
        items.append({"text": "sha256:%s:%s" % (hashlib.sha256(p.encode("utf8")).hexdigest(), f)})
    print(json.dumps(items))


def narration(cid):
    print(json.dumps([{"text": say(s["nar"])} for s in clip(cid)["shots"]], ensure_ascii=False))


def fetch(cid, files):
    c = clip(cid)
    d = os.path.join(WORK, cid)
    os.makedirs(d, exist_ok=True)
    wp = {norm(prompt_for(c, i))[:150]: i for i in range(len(c["shots"]))}
    wn = {norm(say(s["nar"])): i for i, s in enumerate(c["shots"])}
    got = 0
    for f in files:
        raw = open(f, encoding="utf8").read()
        data = json.loads(raw[raw.index("{"):])
        links = {x.get("generation_id"): x.get("download_url") for x in data.get("generation_links", [])}
        for g in data.get("generations", []):
            if g.get("status") != "completed" or not g.get("prompt"):
                continue
            url = links.get(g["id"]) or g.get("content_url")
            key = norm(g["prompt"])
            if g.get("modality") == "audio":
                i = wn.get(key)
                if i is None and len(g["prompt"]) >= 190:
                    cand = [v for k, v in wn.items() if k.startswith(key[:-3])]
                    i = cand[0] if len(cand) == 1 else None
                ext = "mp3"
            else:
                i = wp.get(key[:150])
                ext = "img"
            if i is None or not url:
                continue
            out = os.path.join(d, "s%02d.%s" % (i + 1, ext))
            if os.path.exists(out):
                continue
            r = subprocess.run(["curl", "-sS", "-L", "--fail", "-o", out, url])
            if r.returncode != 0 or os.path.getsize(out) < 2000:
                print("DOWNLOAD FAILED shot", i + 1, ext)
                if os.path.exists(out):
                    os.remove(out)
                continue
            got += 1
    n = len(c["shots"])
    print("%d files saved. Stills: %d of %d. Narration: %d of %d." % (got, sum(os.path.exists(os.path.join(d, "s%02d.img" % (i + 1))) for i in range(n)), n, sum(os.path.exists(os.path.join(d, "s%02d.mp3" % (i + 1))) for i in range(n)), n))


def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip())


def assemble(cid):
    c = clip(cid)
    d = os.path.join(WORK, cid)
    n = len(c["shots"])
    for i in range(n):
        for ext in ("img", "mp3"):
            if not os.path.exists(os.path.join(d, "s%02d.%s" % (i + 1, ext))):
                sys.exit("missing %s for shot %d" % (ext, i + 1))
    os.makedirs(os.path.join(OUT, "stills", cid), exist_ok=True)
    segs, subs, t, ends, man = [], [], 0.0, [], {}
    for i, s in enumerate(c["shots"]):
        img, aud = os.path.join(d, "s%02d.img" % (i + 1)), os.path.join(d, "s%02d.mp3" % (i + 1))
        a = dur(aud)
        L = a + GAP
        frames = int(round(L * FPS))
        # slow camera movement: alternate zoom in, pan right, zoom out, pan left
        k = i % 4
        if k == 0:
            z, x, y = "1+0.10*on/%d" % frames, "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
        elif k == 1:
            z, x, y = "1.10", "(iw-iw/zoom)*on/%d" % frames, "ih/2-(ih/zoom/2)"
        elif k == 2:
            z, x, y = "1.10-0.10*on/%d" % frames, "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
        else:
            z, x, y = "1.10", "(iw-iw/zoom)*(1-on/%d)" % frames, "ih/2-(ih/zoom/2)"
        seg = os.path.join(d, "seg%02d.mp4" % (i + 1))
        vf = "scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,zoompan=z='%s':x='%s':y='%s':d=%d:s=%dx%d:fps=%d,format=yuv420p" % (W * 2, H * 2, W * 2, H * 2, z, x, y, frames, W, H, FPS)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", img, "-i", aud, "-filter_complex", "[0:v]%s[v];[1:a]apad=pad_dur=%.2f,aresample=44100[a]" % (vf, GAP),
                        "-map", "[v]", "-map", "[a]", "-frames:v", str(frames), "-t", "%.3f" % L, "-c:v", "libx264", "-preset", "medium", "-crf", "27", "-c:a", "aac", "-b:a", "64k", "-ac", "1", seg], check=True)
        segs.append(seg)
        # subtitles: sentences of the narration, timed in proportion to their length
        sents = [x.strip() for x in re.split(r"(?<=[.?!])\s+", s["nar"]) if x.strip()]
        tot = sum(len(x) for x in sents)
        tt = t
        for x in sents:
            dd = a * len(x) / tot
            subs.append([round(tt, 2), round(tt + dd, 2), x])
            tt += dd
        t += frames / FPS
        ends.append(t)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", img, "-vf", "scale=640:-2", "-q:v", "6", os.path.join(OUT, "stills", cid, "s%02d.jpg" % (i + 1))], check=True)
        man["s%02d" % (i + 1)] = {"text": say(s["nar"]), "seconds": round(a, 1), "picture": s["img"]}
    lst = os.path.join(d, "list.txt")
    open(lst, "w").write("".join("file '%s'\n" % s for s in segs))
    mp4 = os.path.join(OUT, cid + ".mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", mp4], check=True)
    stops = []
    for st in c["stops"]:
        opts = [{"t": o, "ok": k == 0} for k, o in enumerate(st["opts"])]
        stops.append({"t": round(ends[st["after"] - 1] - 0.15, 2), "q": {"type": "mcq", "comp": [], "q": st["q"], "why": st["why"], "opts": opts}})
    json.dump({"subs": subs, "stops": stops, "seconds": round(t, 1), "voice": "ElevenLabs eleven_multilingual_v2, Richard - Calm Ghanaian Professional", "date": datetime.date.today().isoformat(), "shots": man},
              open(os.path.join(OUT, cid + ".json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
    print("%s: %.0f seconds, %.1f MB, %d subtitle lines, %d question stops" % (mp4, t, os.path.getsize(mp4) / 1e6, len(subs), len(stops)))


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] == "storyboards":
        storyboards()
    elif a[0] == "prompts":
        prompts(a[1])
    elif a[0] == "narration":
        narration(a[1])
    elif a[0] == "fetch":
        fetch(a[1], a[2:])
    elif a[0] == "assemble":
        assemble(a[1])
        storyboards()
