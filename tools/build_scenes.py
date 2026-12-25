#!/usr/bin/env python3
"""Opening scenes: one drawn picture for the first slide of each lesson.

  python3 tools/build_scenes.py prompts            write one prompt file for each scene (.scenes/<lesson>.txt) and print two lists to send
  python3 tools/build_scenes.py fetch <status file> [...]   download finished pictures from saved run-status results
  python3 tools/build_scenes.py place              resize the downloaded pictures into docs/img/scenes/<lesson>.jpg (960 pixels wide)

Source: content-src/scenes.json. The style and the people are those of the site-visit clips (content-src/clips-src.json),
so that the course has one set of drawings. Working files are kept in .scenes/ (not committed)."""
import json, os, re, sys, hashlib, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build_clips as BC
SC = json.load(open(os.path.join(ROOT, "content-src/scenes.json"), encoding="utf8"))
WORK = os.path.join(ROOT, ".scenes")
OUT = os.path.join(ROOT, "docs/img/scenes")
CAST = dict(BC.SRC["cast"], **SC["cast_extra"])


def prompt(lid):
    fake = {"shots": [{"img": SC["scenes"][lid]}]}
    p = BC.prompt_for(fake, 0)
    extra = [d for n, d in SC["cast_extra"].items() if re.search(r"\b%s\b" % n, SC["scenes"][lid])]
    if extra:
        p = p.replace("\n\nStyle: ", "\n\nAlso in the scene, and the same in every picture of this series: " + "; ".join(extra) + ".\n\nStyle: ", 1)
    return p


def norm(t):
    return re.sub(r"\s+", " ", t).strip()


def main():
    cmd = sys.argv[1]
    os.makedirs(WORK, exist_ok=True)
    if cmd == "prompts":
        items = []
        for lid in SC["scenes"]:
            if os.path.exists(os.path.join(OUT, lid + ".jpg")):
                continue
            p = prompt(lid)
            assert len(p) >= 2000, (lid, len(p))
            f = os.path.join(WORK, lid + ".txt")
            open(f, "w", encoding="utf8").write(p)
            items.append({"text": "sha256:%s:%s" % (hashlib.sha256(p.encode("utf8")).hexdigest(), f)})
        for k in range(0, len(items), 40):
            print(json.dumps(items[k:k + 40]))
        print("%d prompts" % len(items), file=sys.stderr)
    elif cmd == "fetch":
        want = {norm(prompt(l))[:170]: l for l in SC["scenes"]}
        got = 0
        for f in sys.argv[2:]:
            raw = open(f, encoding="utf8").read()
            data = json.loads(raw[raw.index("{"):])
            links = {x.get("generation_id"): x.get("download_url") for x in data.get("generation_links", [])}
            for g in data.get("generations", []):
                if g.get("status") != "completed" or not g.get("prompt"):
                    continue
                lid = want.get(norm(g["prompt"])[:170])
                url = links.get(g["id"]) or g.get("content_url")
                if not lid or not url:
                    continue
                out = os.path.join(WORK, lid + ".img")
                if os.path.exists(out):
                    continue
                r = subprocess.run(["curl", "-sS", "-L", "--fail", "-o", out, url])
                if r.returncode != 0 or os.path.getsize(out) < 2000:
                    print("DOWNLOAD FAILED", lid)
                    if os.path.exists(out):
                        os.remove(out)
                    continue
                got += 1
        have = sum(os.path.exists(os.path.join(WORK, l + ".img")) for l in SC["scenes"])
        print("%d downloaded now; %d of %d scenes in hand" % (got, have, len(SC["scenes"])))
    elif cmd == "place":
        os.makedirs(OUT, exist_ok=True)
        n = 0
        for lid in SC["scenes"]:
            src = os.path.join(WORK, lid + ".img")
            if os.path.exists(src):
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-vf", "scale=960:-2", "-q:v", "5", os.path.join(OUT, lid + ".jpg")], check=True)
                n += 1
        print("%d pictures placed in docs/img/scenes" % n)


if __name__ == "__main__":
    main()
