# -*- coding: utf-8 -*-
"""Fetch free, commercially-usable still images for each beat of the episode.

Sources (all free, modification + commercial use allowed -> safe for monetised YouTube):
  - NASA image library (images-api.nasa.gov) .......... public domain
  - Openverse (api.openverse.org) ..................... filtered to cc0 / pdm / by
  - Wikimedia Commons (fallback) ...................... filtered to PD / CC0 / CC BY

Each beat in lf_script.py may carry:  img="search query", src="nasa"|"stock"|"auto"
We download the best match, center-crop to 1920x1080, and save to assets/media/<slug>.jpg.
Attribution for every image used is written to assets/media/credits.json + CREDITS.txt.

Run (needs network): python fetch_media.py
Idempotent: skips images already cached.
"""
import os, sys, json, time, hashlib, io
import requests
from PIL import Image
from lf_script import SCRIPT

HERE = os.path.dirname(os.path.abspath(__file__))
MEDIA = os.path.join(HERE, "assets", "media")
os.makedirs(MEDIA, exist_ok=True)
W, H = 1920, 1080
UA = {"User-Agent": "WhatIfLabEduBot/1.0 (educational documentary; non-commercial research use)"}
SESS = requests.Session(); SESS.headers.update(UA)

def slug(q):
    return hashlib.sha1(q.encode()).hexdigest()[:14]

def _ok_image(b):
    try:
        im = Image.open(io.BytesIO(b)); im.verify(); return True
    except Exception:
        return False

def _save_cover(b, path):
    im = Image.open(io.BytesIO(b)).convert("RGB")
    iw, ih = im.size
    if min(iw, ih) < 400:                     # too small to look good at 1080p
        return False
    scale = max(W / iw, H / ih)
    nw, nh = int(iw * scale + 0.5), int(ih * scale + 0.5)
    im = im.resize((nw, nh), Image.LANCZOS)
    left, top = (nw - W) // 2, (nh - H) // 2
    im = im.crop((left, top, left + W, top + H))
    im.save(path, "JPEG", quality=88)
    return True

def _get(url, timeout=25):
    r = SESS.get(url, timeout=timeout)
    r.raise_for_status()
    return r

# ----------------------------------------------------------------- sources
def nasa(query):
    r = SESS.get("https://images-api.nasa.gov/search",
                 params={"q": query, "media_type": "image"}, timeout=25)
    items = r.json().get("collection", {}).get("items", [])
    for it in items[:6]:
        try:
            nid = it["data"][0]["nasa_id"]
            a = SESS.get(f"https://images-api.nasa.gov/asset/{nid}", timeout=25).json()
            hrefs = [x["href"] for x in a["collection"]["items"]]
            pick = None
            for suf in ("~large.jpg", "~orig.jpg", "~medium.jpg"):
                for h in hrefs:
                    if h.lower().endswith(suf): pick = h; break
                if pick: break
            if not pick:
                pick = next((h for h in hrefs if h.lower().endswith((".jpg", ".jpeg"))), None)
            if not pick: continue
            b = _get(pick.replace("http://", "https://")).content
            if _ok_image(b):
                title = it["data"][0].get("title", query)
                return b, {"source": "NASA", "title": title, "license": "Public Domain",
                           "url": pick, "attribution": f"{title} — courtesy NASA (public domain)"}
        except Exception:
            continue
    return None

def openverse(query):
    try:
        r = SESS.get("https://api.openverse.org/v1/images/",
                     params={"q": query, "license": "cc0,pdm,by",
                             "license_type": "commercial,modification",
                             "size": "large", "page_size": 20}, timeout=25)
        res = r.json().get("results", [])
    except Exception:
        return None
    # prefer public-domain (cc0/pdm), then widest, landscape-ish
    def rank(x):
        lic = (x.get("license") or "").lower()
        pd = 0 if lic in ("cc0", "pdm") else 1
        w = x.get("width") or 0; h = x.get("height") or 1
        land = 0 if w >= h else 1
        return (pd, land, -w)
    for x in sorted(res, key=rank):
        url = x.get("url")
        if not url: continue
        try:
            b = _get(url).content
            if _ok_image(b):
                att = x.get("attribution") or f'{x.get("title","image")} ({x.get("license","")})'
                return b, {"source": x.get("source", "Openverse"), "title": x.get("title", query),
                           "license": f'CC {x.get("license","").upper()} {x.get("license_version","")}'.strip(),
                           "url": x.get("foreign_landing_url") or url,
                           "creator": x.get("creator"), "attribution": att}
        except Exception:
            continue
    return None

def wikimedia(query):
    try:
        s = SESS.get("https://commons.wikimedia.org/w/api.php",
                     params={"action": "query", "format": "json", "generator": "search",
                             "gsrsearch": f"{query} filetype:bitmap", "gsrnamespace": 6, "gsrlimit": 15,
                             "prop": "imageinfo", "iiprop": "url|extmetadata", "iiurlwidth": 1920},
                     timeout=25).json()
        pages = list(s.get("query", {}).get("pages", {}).values())
    except Exception:
        return None
    OK = ("cc0", "cc-by-4.0", "cc-by-3.0", "cc-by-2.0", "cc-by-sa" not in "x" and "cc-by",
          "public domain", "pd")
    for p in pages:
        ii = (p.get("imageinfo") or [{}])[0]
        meta = ii.get("extmetadata", {})
        lic = (meta.get("LicenseShortName", {}).get("value", "") or "").lower()
        if not any(k in lic for k in ("cc0", "public domain", "cc by")) or "nd" in lic or "nc" in lic:
            continue
        url = ii.get("thumburl") or ii.get("url")
        if not url: continue
        try:
            b = _get(url).content
            if _ok_image(b):
                artist = (meta.get("Artist", {}).get("value", "") or "")[:80]
                return b, {"source": "Wikimedia Commons", "title": p.get("title", query),
                           "license": meta.get("LicenseShortName", {}).get("value", lic),
                           "url": ii.get("descriptionurl") or url, "creator": artist,
                           "attribution": f'{p.get("title","")} — {artist} / {lic}'}
        except Exception:
            continue
    return None

ORDER = {"nasa": [nasa, openverse, wikimedia],
         "stock": [openverse, wikimedia, nasa],
         "auto": [openverse, nasa, wikimedia]}

def fetch_one(query, src):
    for fn in ORDER.get(src, ORDER["auto"]):
        try:
            got = fn(query)
        except Exception:
            got = None
        if got:
            return got
        time.sleep(0.4)
    return None

def main():
    want = {}
    for d in SCRIPT:
        q = d.get("img")
        if q: want[(q, d.get("src", "auto"))] = slug(q)
    print(f"{len(want)} unique images to ensure", flush=True)
    credits = {}
    cfile = os.path.join(MEDIA, "credits.json")
    if os.path.exists(cfile):
        credits = json.load(open(cfile))
    ok = miss = 0
    for (q, src), sl in want.items():
        path = os.path.join(MEDIA, sl + ".jpg")
        if os.path.exists(path):
            ok += 1; continue
        got = fetch_one(q, src)
        if got and _save_cover(got[0], path):
            credits[sl] = {"query": q, **got[1]}
            ok += 1
            print(f"  OK  [{got[1]['source']:16s}] {q}", flush=True)
        else:
            miss += 1
            print(f"  MISS {q}  (will fall back to vector scene)", flush=True)
        time.sleep(0.3)
    json.dump(credits, open(cfile, "w"), indent=1)
    # human-readable credits
    lines = ["Image credits — all free for commercial use + modification:\n"]
    seen = set()
    for c in credits.values():
        a = c.get("attribution", "")
        if a and a not in seen:
            seen.add(a); lines.append("• " + a)
    open(os.path.join(MEDIA, "CREDITS.txt"), "w").write("\n".join(lines))
    print(f"done: {ok} ready, {miss} missing", flush=True)
    return 0

if __name__ == "__main__":
    sys.exit(main())
