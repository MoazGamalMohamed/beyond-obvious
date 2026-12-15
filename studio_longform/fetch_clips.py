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
Mirror: every clip that was fetched and normalised once is kept on the public GitHub release "lf-clips" as
<spec hash>.mp4 + <spec hash>.json (its attribution), so later runs download it from GitHub and never touch
Wikimedia again (Commons throttles busy runners: a throttled fetch used to leave blank shots). New clips are
written to assets/clips/_mirror/ and the workflow uploads them.
LF_STRICT=1 (render mode): exit with an error if any clip is missing, so a film is never rendered with gaps.
Politeness: a throttled (429) download waits and is tried at most 3 times; after LF_MAX_THROTTLED throttled clips
(default 2) the run stops asking Wikimedia altogether. LF_POLITE=<s> waits before every Commons download
(lf_prefetch.yml fetches all topics one clip at a time this way, so renders find their clips on the mirror).
Run:  LF_TOPIC=<topic> python fetch_clips.py
"""
import os, re, sys, json, time, hashlib, shutil, subprocess, urllib.parse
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
    if r.status_code == 429:
        raise Throttled("Commons API throttled: " + fname)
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


class Throttled(RuntimeError):
    pass


POLITE = float(os.environ.get("LF_POLITE", "0") or 0)          # seconds to wait before each Commons download
MAX_THROTTLED = int(os.environ.get("LF_MAX_THROTTLED", "2") or 2)  # stop asking Commons after this many throttled clips


def download(url, raw):
    """One file from Wikimedia. On 429, wait (Retry-After when given, capped) and try at most 3 times:
    the throttle is per host, so hammering other transcodes or retrying longer only makes it worse."""
    if POLITE:
        time.sleep(POLITE)
    for i in range(3):
        with requests.get(url, headers=UA, stream=True, timeout=180) as r:
            if r.status_code == 429:
                try:
                    wait = min(120, max(20, int(r.headers.get("Retry-After", "0"))))
                except ValueError:
                    wait = 30
                time.sleep(wait * (i + 1)); continue
            r.raise_for_status()
            with open(raw, "wb") as f:
                for ch in r.iter_content(1 << 20):
                    f.write(ch)
            time.sleep(2); return
    raise Throttled("still throttled: " + url)


REPO = os.environ.get("GITHUB_REPOSITORY", "")
MIRROR = ("https://github.com/%s/releases/download/lf-clips/" % REPO) if REPO else ""
NEWDIR = os.path.join(OUT, "_mirror")


def mirror_get(h, dst):
    """Fetch a normalised clip (+ attribution) from the lf-clips release. Returns the attribution or None."""
    if not MIRROR:
        return None
    try:
        r = requests.get(MIRROR + h + ".json", headers=UA, timeout=60)
        if r.status_code != 200:
            return None
        attr = r.json()["attr"]
        with requests.get(MIRROR + h + ".mp4", headers=UA, stream=True, timeout=300) as v:
            if v.status_code != 200:
                return None
            with open(dst + ".part", "wb") as f:
                for ch in v.iter_content(1 << 20):
                    f.write(ch)
        os.replace(dst + ".part", dst)
        return attr
    except Exception as e:
        print("  mirror miss", h, e)
        return None


def mirror_put(h, dst, attr):
    os.makedirs(NEWDIR, exist_ok=True)
    shutil.copyfile(dst, os.path.join(NEWDIR, h + ".mp4"))
    json.dump({"attr": attr}, open(os.path.join(NEWDIR, h + ".json"), "w"), ensure_ascii=False)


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
    bad = throttled = 0
    for key, c in clips.items():
        dst = os.path.join(OUT, key + ".mp4")
        try:
            spec = json.dumps({k: c.get(k) for k in ("file", "url", "ss", "t", "crop")}, sort_keys=True)
            h = hashlib.sha1(spec.encode()).hexdigest()[:16]
            sfile = dst[:-4] + ".spec"
            if os.path.exists(dst) and (not os.path.exists(sfile) or open(sfile).read() != spec):
                if os.path.exists(sfile) or c.get("crop") or c.get("ss") or c.get("t"):
                    os.remove(dst)                       # trim / crop changed since the cached copy: rebuild it
            if os.path.exists(dst) and key in credits:  # cached with its credit: no network at all
                open(sfile, "w").write(spec)
                mk = dst[:-4] + ".mirrored"
                if not os.path.exists(mk) or open(mk).read() != h:
                    mirror_put(h, dst, credits[key]); open(mk, "w").write(h)
                print("cached", key)
                if os.environ.get("LF_CLIP_SHEETS"): sheet(key)
                continue
            if os.environ.get("LF_PREFETCH") and MIRROR and not os.path.exists(dst):
                if requests.get(MIRROR + h + ".json", headers=UA, timeout=60).status_code == 200:
                    print("on mirror", key); continue      # prefetch only fills the mirror
            attr = mirror_get(h, dst) if not os.path.exists(dst) else None
            if attr:
                credits[key] = attr; open(sfile, "w").write(spec); open(dst[:-4] + ".mirrored", "w").write(h)
                print("mirror", key)
                if os.environ.get("LF_CLIP_SHEETS"): sheet(key)
                continue
            if c.get("file"):
                if throttled >= MAX_THROTTLED:
                    raise Throttled("skipped: Wikimedia is throttling this runner, fetch it later (lf_prefetch.yml)")
                urls, attr = commons(c["file"])
            else:
                urls, attr = [c["url"]], c.get("credit", "Public domain")
            credits[key] = attr
            if os.path.exists(dst):
                open(sfile, "w").write(spec)
                print("cached", key)
                mirror_put(h, dst, attr); open(dst[:-4] + ".mirrored", "w").write(h)
                if os.environ.get("LF_CLIP_SHEETS"): sheet(key)
                continue
            raw = os.path.join(OUT, key + ".src")
            if c.get("file") and throttled >= MAX_THROTTLED:
                raise Throttled("skipped: Wikimedia is throttling this runner, fetch it later (lf_prefetch.yml)")
            urls = urls[:2] if c.get("file") else urls   # best transcode, then one smaller one
            for n_, url in enumerate(urls):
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
            mirror_put(h, dst, attr); open(dst[:-4] + ".mirrored", "w").write(h)
            if os.environ.get("LF_CLIP_SHEETS"): sheet(key)
            print("ok", key, "<-", url[:100])
        except Exception as e:
            bad += 1; print("MISS", key, e)
            if isinstance(e, Throttled):
                throttled += 1
            stale = os.path.join(OUT, key + "_sheet.png")
            if os.path.exists(stale):
                os.remove(stale)                     # never QA an old sheet of a clip that is not there
    json.dump(credits, open(cfile, "w"), indent=1, ensure_ascii=False)
    print("clips: %d ok, %d missing" % (len(clips) - bad, bad))
    if bad and os.environ.get("LF_STRICT"):
        raise SystemExit("STRICT: %d clip(s) missing - not rendering a film with blank shots" % bad)
    # a beat that names a clip key the topic never defines also renders blank (bo_lightning, Dec 15)
    src = open(T.__file__, encoding="utf-8").read()
    undefined = sorted(set(re.findall(r"clip:([A-Za-z0-9_]+)", src)) - set(clips) - {"key"})
    if undefined:
        print("UNDEFINED clip keys:", ", ".join(undefined))
        if os.environ.get("LF_STRICT"):
            raise SystemExit("STRICT: beats use undefined clip keys " + ", ".join(undefined))


if __name__ == "__main__":
    main()
