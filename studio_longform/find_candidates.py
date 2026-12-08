# -*- coding: utf-8 -*-
"""Find licence-clean replacement images for long-form beats (runs on the GitHub runner).

Reads qa/candidates_in.json = {"queries": {"<beat query>": ["search 1", "search 2", ...], ...}}
A search may start with "nasa:" (NASA images only), "video:" (moving footage: Commons video + NASA video)
or "nasavid:" (NASA video only).
For every search it collects candidates from
  * Wikimedia Commons (bitmap files, landscape, >= 1600 px wide, licence PD / CC0 / CC BY only,
    never ShareAlike, never rawpixel), and
  * the NASA Image Library (public domain),
then writes build/cands/<NN>_<slug>.png contact sheets (numbered thumbnails + file + licence) and
build/cands/candidates.json so a human can pick and pin the exact file in fetch_media.PINNED.
"""
import io, json, os, re, sys, time
import requests
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "build", "cands")
UA = {"User-Agent": "WhatIfLabEduBot/1.0 (educational documentary; image licence check)"}
S = requests.Session(); S.headers.update(UA)
API = "https://commons.wikimedia.org/w/api.php"
OK_LIC = re.compile(r"^(public domain|pd\b|pd-|cc0|cc by \d|cc-by-\d|cc by$)", re.I)

def strip(h): return re.sub(r"<[^>]+>", "", h or "").strip()

def get(url, **kw):
    for i in range(6):
        try:
            r = S.get(url, timeout=40, **kw)
        except Exception:
            time.sleep(4 * (i + 1)); continue
        if r.status_code == 429:
            time.sleep(10 * (i + 1)); continue
        return r
    return None

def commons(q, n=10):
    p = {"action": "query", "format": "json", "generator": "search", "gsrsearch": q + " filetype:bitmap",
         "gsrnamespace": 6, "gsrlimit": 40, "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiurlwidth": 480}
    r = get(API, params=p)
    if r is None or not r.ok: return []
    pages = sorted((r.json().get("query") or {}).get("pages", {}).values(), key=lambda x: x.get("index", 99))
    out = []
    for pg in pages:
        ii = (pg.get("imageinfo") or [{}])[0]; md = ii.get("extmetadata", {})
        lic = strip(md.get("LicenseShortName", {}).get("value"))
        art = strip(md.get("Artist", {}).get("value")); cred = strip(md.get("Credit", {}).get("value"))
        w, h = ii.get("width", 0), ii.get("height", 0)
        if not OK_LIC.match(lic) or "sa" in lic.lower().split() or "-sa" in lic.lower() or " sa " in lic.lower():
            continue
        if "rawpixel" in (art + cred).lower() or w < 1600 or h < 800 or not (1.15 <= w / max(h, 1) <= 2.6):
            continue
        out.append({"src": "commons", "file": pg["title"][5:], "license": lic, "creator": art[:80] or cred[:80],
                    "license_url": strip(md.get("LicenseUrl", {}).get("value")), "thumb": ii.get("thumburl"),
                    "size": f"{w}x{h}"})
        if len(out) >= n: break
    return out

def nasa(q, n=6):
    r = get("https://images-api.nasa.gov/search", params={"q": q, "media_type": "image"})
    if r is None or not r.ok: return []
    out = []
    for it in r.json().get("collection", {}).get("items", [])[:n * 2]:
        d = (it.get("data") or [{}])[0]; lk = (it.get("links") or [{}])[0].get("href")
        if not lk: continue
        out.append({"src": "nasa", "nasa_id": d.get("nasa_id"), "file": d.get("title", "")[:70], "license": "Public domain (NASA)",
                    "creator": d.get("center") or "NASA", "thumb": lk, "size": "?"})
        if len(out) >= n: break
    return out

def commons_video(q, n=12):
    """Commons video files (webm/ogv), any aspect, >= 640 px high, same licence rule as images."""
    p = {"action": "query", "format": "json", "generator": "search", "gsrsearch": q + " filetype:video",
         "gsrnamespace": 6, "gsrlimit": 40, "prop": "videoinfo", "viprop": "url|size|extmetadata", "viurlwidth": 480}
    r = get(API, params=p)
    if r is None or not r.ok: return []
    pages = sorted((r.json().get("query") or {}).get("pages", {}).values(), key=lambda x: x.get("index", 99))
    out = []
    for pg in pages:
        vi = (pg.get("videoinfo") or [{}])[0]; md = vi.get("extmetadata", {})
        lic = strip(md.get("LicenseShortName", {}).get("value"))
        art = strip(md.get("Artist", {}).get("value")); cred = strip(md.get("Credit", {}).get("value"))
        w, h, dur = vi.get("width", 0), vi.get("height", 0), vi.get("duration", 0)
        if not OK_LIC.match(lic) or "sa" in lic.lower().replace("-", " ").split() or "rawpixel" in (art + cred).lower():
            continue
        if h < 640 or (dur and dur < 6):
            continue
        out.append({"src": "commons-video", "file": pg["title"][5:], "license": lic, "creator": art[:80] or cred[:80],
                    "thumb": vi.get("thumburl"), "size": f"{w}x{h} {dur:.0f}s" if dur else f"{w}x{h}"})
        if len(out) >= n: break
    return out

def nasa_video(q, n=12):
    r = get("https://images-api.nasa.gov/search", params={"q": q, "media_type": "video"})
    if r is None or not r.ok: return []
    out = []
    for it in r.json().get("collection", {}).get("items", [])[:n * 2]:
        d = (it.get("data") or [{}])[0]; lk = (it.get("links") or [{}])[0].get("href")
        if not lk: continue
        out.append({"src": "nasa-video", "nasa_id": d.get("nasa_id"), "file": d.get("title", "")[:70],
                    "license": "Public domain (NASA)", "creator": d.get("center") or "NASA", "thumb": lk, "size": "video"})
        if len(out) >= n: break
    return out

def font(sz):
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", os.path.join(HERE, "assets/fonts/Montserrat-Bold.ttf")):
        if os.path.exists(f): return ImageFont.truetype(f, sz)
    return ImageFont.load_default()

def sheet(idx, beat, cands):
    tw, th, cols = 480, 270, 4
    rows = max(1, (len(cands) + cols - 1) // cols)
    im = Image.new("RGB", (cols * tw, 40 + rows * (th + 46)), "white"); d = ImageDraw.Draw(im)
    d.text((8, 8), f"[{idx:02d}] {beat}", fill="black", font=font(22))
    for k, c in enumerate(cands):
        x, y = (k % cols) * tw, 40 + (k // cols) * (th + 46)
        r = get(c["thumb"]) if c.get("thumb") else None
        try:
            t = Image.open(io.BytesIO(r.content)).convert("RGB"); t.thumbnail((tw - 6, th)); im.paste(t, (x + 3, y))
        except Exception:
            d.rectangle((x + 3, y, x + tw - 3, y + th), fill=(200, 60, 60))
        d.rectangle((x + 3, y, x + 44, y + 30), fill="black"); d.text((x + 8, y + 4), str(k), fill="yellow", font=font(20))
        d.text((x + 4, y + th + 2), c["file"][:58], fill="black", font=font(13))
        d.text((x + 4, y + th + 20), f'{c["src"]} | {c["license"][:22]} | {c["size"]}', fill=(60, 60, 160), font=font(13))
        time.sleep(0.5)
    return im

def main():
    cfg = json.load(open(os.path.join(HERE, "qa", "candidates_in.json")))
    os.makedirs(OUT, exist_ok=True); allc = {}
    for i, (beat, searches) in enumerate(cfg["queries"].items()):
        cands, seen = [], set()
        for s in searches:
            if s.startswith("nasa:"):                     # "nasa:<terms>" searches only the NASA library
                found = nasa(s[5:].strip(), n=12)
            elif s.startswith("video:"):                  # "video:<terms>" = moving footage (Commons + NASA)
                found = commons_video(s[6:].strip()) + nasa_video(s[6:].strip(), n=6)
            elif s.startswith("nasavid:"):
                found = nasa_video(s[8:].strip())
            else:
                found = commons(s) + (nasa(s) if cfg.get("nasa", True) else [])
            for c in found:
                key = c.get("file") + str(c.get("nasa_id"))
                if key not in seen: seen.add(key); cands.append(c)
            time.sleep(1)
        cands = cands[:16]; allc[beat] = cands
        sheet(i, beat, cands).save(os.path.join(OUT, "%02d_%s.png" % (i, re.sub(r"[^a-z0-9]+", "_", beat.lower())[:40])))
        print(f"[{i:02d}] {beat}: {len(cands)} candidates", flush=True)
    json.dump(allc, open(os.path.join(OUT, "candidates.json"), "w"), indent=1)

if __name__ == "__main__":
    main()
