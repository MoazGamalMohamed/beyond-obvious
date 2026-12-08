# -*- coding: utf-8 -*-
"""Fetch the real moving footage a long-form topic uses and normalise it.

A topic module may define CLIPS = {key: {...}} with either
    url="https://..."          (NASA SVS / NASA Image Library: public domain)
    file="File:Name.webm"      (Wikimedia Commons: license checked here)
plus optional ss= (start s), t= (length s), crop="w:h:x:y" (applied before scaling; for Commons files write it in iw/ih fractions, e.g. "iw*0.5:ih*0.5:0:0", because Commons may serve a smaller transcode than the original,
used to drop burned-in logos / letterbox bars), credit= (for public-domain sources).

Each clip becomes assets/clips/<key>.mp4 = 1920x1080, 30 fps, H.264, no audio.
Commons files are only accepted under public domain, CC0 or CC BY (no ShareAlike,
NonCommercial or NoDerivatives), and their attribution goes to assets/clips/credits.json.
Run:  LF_TOPIC=<topic> python fetch_clips.py
"""
import os, re, sys, json, time, subprocess, urllib.parse
import requests

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lf_topic import T  # noqa: E402

OUT = os.path.join(HERE, "assets", "clips")
UA = {"User-Agent": "studio-longform/1.0 (educational documentary; free-license media only)"}
OK = re.compile(r"^(public domain|pd|cc0|cc by( \d\.\d)?)$|^cc by \d\.\d( [a-z]{2,3})?$", re.I)


def commons(fname):
    p = {"action": "query", "titles": fname, "prop": "videoinfo|imageinfo", "format": "json",
         "viprop": "url|derivatives|extmetadata|size", "iiprop": "extmetadata"}
    for i in range(5):
        r = requests.get("https://commons.wikimedia.org/w/api.php", params=p, headers=UA, timeout=60)
        if r.status_code == 200:
            break
        time.sleep(5 * (i + 1))
    pg = next(iter(r.json()["query"]["pages"].values()))
    vi = (pg.get("videoinfo") or [{}])[0]
    em = vi.get("extmetadata") or (pg.get("imageinfo") or [{}])[0].get("extmetadata", {})
    lic = re.sub(r"<[^>]+>", "", em.get("LicenseShortName", {}).get("value", "")).strip()
    art = re.sub(r"<[^>]+>", "", em.get("Artist", {}).get("value", "")).strip()
    if not OK.match(lic):
        raise SystemExit("REFUSED %s: license %r is not PD / CC0 / CC BY" % (fname, lic))
    ders = sorted([d for d in vi.get("derivatives", []) if d.get("height", 0) <= 1080 and d.get("type", "").startswith("video/")],
                  key=lambda d: d.get("height", 0), reverse=True)
    srcs = [d["src"] for d in ders] + [vi["url"]]      # best transcode first; smaller ones / the original if throttled
    name = fname[5:].rsplit(".", 1)[0]
    if lic.lower().startswith("cc by"):
        attr = '"%s" by %s, %s, via Wikimedia Commons' % (name, art or "unknown", lic)
    else:
        attr = '"%s" (%s), via Wikimedia Commons' % (name, lic)
    return srcs, attr


def download(url, raw):
    for i in range(6):                               # Wikimedia's media servers throttle bursts
        with requests.get(url, headers=UA, stream=True, timeout=180) as r:
            if r.status_code == 429:
                time.sleep(15 * (i + 1)); continue
            r.raise_for_status()
            with open(raw, "wb") as f:
                for ch in r.iter_content(1 << 20):
                    f.write(ch)
            time.sleep(2); return
    raise RuntimeError("still throttled: " + url)


def sheet(key):
    """Contact sheet of a normalised clip (8 frames, timecodes) for visual QA."""
    from PIL import Image, ImageDraw
    src = os.path.join(OUT, key + ".mp4")
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                         "-of", "csv=p=0", src]).decode().strip() or 0)
    tiles = []
    for i in range(8):
        t = dur * (i + 0.5) / 8
        tmp = os.path.join(OUT, "_f.png")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "%.2f" % t, "-i", src, "-frames:v", "1",
                        "-vf", "scale=384:216", tmp], check=True)
        im = Image.open(tmp).convert("RGB"); ImageDraw.Draw(im).text((6, 4), "%s %.1fs" % (key, t), fill=(255, 255, 0))
        tiles.append(im)
    out = Image.new("RGB", (4 * 388, 2 * 220), "white")
    for i, im in enumerate(tiles):
        out.paste(im, ((i % 4) * 388, (i // 4) * 220))
    out.save(os.path.join(OUT, key + "_sheet.png"))


def main():
    clips = getattr(T, "CLIPS", {})
    if not clips:
        print("topic has no CLIPS"); return
    os.makedirs(OUT, exist_ok=True)
    cfile = os.path.join(OUT, "credits.json")
    credits = json.load(open(cfile)) if os.path.exists(cfile) else {}
    bad = 0
    for key, c in clips.items():
        dst = os.path.join(OUT, key + ".mp4")
        try:
            if c.get("file"):
                urls, attr = commons(c["file"])
            else:
                urls, attr = [c["url"]], c.get("credit", "Public domain")
            credits[key] = attr
            spec = json.dumps({k: c.get(k) for k in ("file", "url", "ss", "t", "crop")}, sort_keys=True)
            sfile = dst[:-4] + ".spec"
            if os.path.exists(dst) and (not os.path.exists(sfile) or open(sfile).read() != spec):
                if os.path.exists(sfile) or c.get("crop") or c.get("ss") or c.get("t"):
                    os.remove(dst)                       # trim / crop changed since the cached copy: rebuild it
            if os.path.exists(dst):
                open(sfile, "w").write(spec)
                print("cached", key)
                if os.environ.get("LF_CLIP_SHEETS"): sheet(key)
                continue
            raw = os.path.join(OUT, key + ".src")
            for n_, url in enumerate(urls):              # a throttled transcode falls through to the next one
                try:
                    download(url, raw); break
                except Exception as e:
                    if n_ == len(urls) - 1:
                        raise
                    print("  retry %s with another transcode (%s)" % (key, e))
            vf = ((("crop=" + c["crop"] + ",") if c.get("crop") else "")
                  + "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30,format=yuv420p")
            cmd = ["ffmpeg", "-v", "error", "-y"]
            if c.get("ss"):
                cmd += ["-ss", str(c["ss"])]
            cmd += ["-i", raw]
            if c.get("t"):
                cmd += ["-t", str(c["t"])]
            cmd += ["-vf", vf, "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", dst]
            subprocess.run(cmd, check=True)
            os.remove(raw); open(sfile, "w").write(spec)
            if os.environ.get("LF_CLIP_SHEETS"): sheet(key)
            print("ok", key, "<-", url[:100])
        except Exception as e:                       # a missing clip falls back to photos/vector
            bad += 1; print("MISS", key, e)
            stale = os.path.join(OUT, key + "_sheet.png")
            if os.path.exists(stale):
                os.remove(stale)                     # never QA an old sheet of a clip that is not there
    json.dump(credits, open(cfile, "w"), indent=1, ensure_ascii=False)
    print("clips: %d ok, %d missing" % (len(clips) - bad, bad))


if __name__ == "__main__":
    main()
