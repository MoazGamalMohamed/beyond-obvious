# -*- coding: utf-8 -*-
"""Real photos for the Fi Sabil films: Wikimedia Commons, Met Open Access (MET:<id>, CC0) and NASA (NASA:<id>, PD), licences that allow commercial use and changes
WITHOUT share-alike (public domain, CC0, CC BY). Monetised YouTube needs exactly that; watermarked or SA images are
never used.

  python films/fetch_media.py cand "Great Pyramid of Giza" OUT.png   # contact sheet of candidates (title, licence)
  python films/fetch_media.py get "File:Kheops-Pyramid.jpg"          # download one file into films/media/
  python films/fetch_media.py film F01                               # every photo the film's VIS list names

Each file is saved as films/media/<slug>.jpg (2112x1188, cover-cropped: 10 % room for the slow camera move) and
its credit (title, author, licence, page URL) goes to films/media/credits.json, which the film description uses.
"""
import hashlib, html, io, json, os, re, sys, importlib
import requests
from PIL import Image, ImageDraw, ImageFont
Image.MAX_IMAGE_PIXELS = 400_000_000          # NASA originals are big; the files are trusted (NASA / Met only)

HERE = os.path.dirname(os.path.abspath(__file__))
MEDIA = os.path.join(HERE, "media")
CREDITS = os.path.join(MEDIA, "credits.json")
API = "https://commons.wikimedia.org/w/api.php"
SESS = requests.Session()
SESS.headers.update({"User-Agent": "FiSabilFilmBot/1.0 (educational documentary; free-licence images only)"})
FW, FH = 2112, 1188
OK_LIC = re.compile(r"^(public domain|pd\b|pd-|cc0|cc[- ]by[- ]\d|cc[- ]by \d|attribution$)", re.I)


def _api(params, tries=4):
    import time
    for k in range(tries):
        r = SESS.get(API, params=params, timeout=30)
        try:
            return r.json()
        except ValueError:                       # throttled: Commons answers with an HTML page
            time.sleep(3 * (k + 1))
    raise SystemExit(f"Commons API did not answer ({r.status_code})")


def slug(title):
    return hashlib.sha1(title.encode("utf-8")).hexdigest()[:14]


def _meta(info):
    em = info.get("extmetadata", {})
    g = lambda k: html.unescape(re.sub(r"<[^>]+>", "", em.get(k, {}).get("value", ""))).strip()
    return dict(license=g("LicenseShortName"), author=g("Artist")[:120], credit=g("Credit")[:160],
                usage=g("UsageTerms"), restrictions=g("Restrictions"))


def licence_ok(m):
    lic = m["license"]
    if not lic or "sa" in lic.lower().replace("usage", "").split("-") or re.search(r"\bSA\b|share", lic, re.I):
        return False
    return bool(OK_LIC.search(lic)) and not m["restrictions"]


def search(q, n=12):
    r = _api(dict(action="query", format="json", generator="search", gsrsearch=q + " filetype:bitmap",
                  gsrnamespace=6, gsrlimit=n * 2, prop="imageinfo", iiprop="url|size|extmetadata", iiurlwidth=640))
    out = []
    for p in sorted(r.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0)):
        ii = (p.get("imageinfo") or [{}])[0]
        m = _meta(ii)
        if ii.get("width", 0) < 1400 or not licence_ok(m):
            continue
        out.append(dict(title=p["title"], thumb=ii.get("thumburl"), url=ii.get("url"), w=ii["width"], h=ii["height"],
                        page=ii.get("descriptionurl"), **m))
    return out[:n]


def cand(q, out_png, n=8):
    import time
    res = search(q, n)
    json.dump([dict(q=q, **c) for c in res], open(out_png[:-4] + ".json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    try:
        font = ImageFont.truetype("DejaVuSans.ttf", 14)
    except Exception:
        font = ImageFont.load_default()
    tiles = []
    for i, c in enumerate(res):
        time.sleep(0.8)                                  # polite: one thumbnail at a time
        try:
            im = Image.open(io.BytesIO(SESS.get(c["thumb"], timeout=30).content)).convert("RGB")
        except Exception:
            continue
        im.thumbnail((400, 260))
        tile = Image.new("RGB", (400, 310), "white"); tile.paste(im, ((400 - im.width) // 2, 0))
        d = ImageDraw.Draw(tile)
        d.text((4, 264), f"{i}: {c['title'][5:58]}  [{q[:30]}]", fill="black", font=font)
        d.text((4, 284), f"{c['license']} {c['w']}x{c['h']}", fill="black", font=font)
        tiles.append(tile)
        print(i, c["title"], "|", c["license"], "|", c["author"][:60])
    if tiles:
        S = Image.new("RGB", (4 * 400, ((len(tiles) + 3) // 4) * 310), "white")
        for k, t in enumerate(tiles):
            S.paste(t, ((k % 4) * 400, (k // 4) * 310))
        S.save(out_png)


def open_source(title):
    """MET:<objectID> (Met Museum Open Access, must be isPublicDomain = CC0) or NASA:<nasa_id> (NASA images, public
    domain) -> (image url, credit dict). Both APIs are open and unthrottled; licence re-checked here."""
    kind, oid = title.split(":", 1)
    if kind == "MET":
        d = SESS.get(f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{oid}", timeout=30).json()
        if not d.get("isPublicDomain") or not d.get("primaryImage"):
            raise SystemExit(f"{title}: not Open Access (CC0) or no image")
        return d["primaryImage"], dict(author=f"The Metropolitan Museum of Art, {d.get('title', '')[:80]}",
                                       license="CC0", page=d.get("objectURL"))
    if kind == "NASA":
        items = SESS.get(f"https://images-api.nasa.gov/asset/{oid}", timeout=30).json()["collection"]["items"]
        hrefs = [i["href"] for i in items if i["href"].lower().endswith((".jpg", ".jpeg", ".png", ".tif"))]
        jpg = [h for h in hrefs if h.lower().endswith((".jpg", ".jpeg"))]
        pick = (next((h for h in jpg if "~orig" in h), None) or next((h for h in jpg if "~large" in h), None)
                or (jpg or hrefs)[0])
        return pick.replace("http://", "https://"), dict(author="NASA", license="Public domain",
                                                         page=f"https://images.nasa.gov/details/{oid}")
    raise SystemExit(f"{title}: unknown source")


def get(title, focus=None):
    """download one Commons file (licence re-checked), cover-crop to FWxFH; focus=(fx, fy) in 0..1 keeps that point."""
    os.makedirs(MEDIA, exist_ok=True)
    path = os.path.join(MEDIA, slug(title) + ".jpg")
    cr = json.load(open(CREDITS, encoding="utf-8")) if os.path.exists(CREDITS) else {}
    if os.path.exists(path) and title in cr:
        return path
    if title.startswith(("MET:", "NASA:")):            # Met Open Access (CC0) / NASA (public domain), films F04+
        url, m = open_source(title)
        ii = dict(url=url, descriptionurl=m["page"])
    else:
        r = _api(dict(action="query", format="json", titles=title, prop="imageinfo", iiprop="url|size|extmetadata",
                      iiurlwidth=3000))
        ii = next(iter(r["query"]["pages"].values()))["imageinfo"][0]
        m = _meta(ii)
        if not licence_ok(m):
            raise SystemExit(f"{title}: licence not usable ({m['license']})")
    im = None
    for k in range(4):                                   # polite retries: a throttled thumbnail comes back as HTML
        try:
            im = Image.open(io.BytesIO(SESS.get(ii.get("thumburl") or ii["url"], timeout=60).content)).convert("RGB")
            break
        except Exception:
            import time
            time.sleep(15 * (k + 1))
    if im is None:
        raise SystemExit(f"{title}: download kept failing (throttled?)")
    fx, fy = focus or (0.5, 0.5)
    sc = max(FW / im.width, FH / im.height)
    im = im.resize((int(im.width * sc + 0.5), int(im.height * sc + 0.5)), Image.LANCZOS)
    left = int(min(max(fx * im.width - FW / 2, 0), im.width - FW)); top = int(min(max(fy * im.height - FH / 2, 0), im.height - FH))
    im.crop((left, top, left + FW, top + FH)).save(path, "JPEG", quality=90)
    cr[title] = dict(file=os.path.basename(path), author=m["author"], license=m["license"], page=ii.get("descriptionurl"))
    json.dump(cr, open(CREDITS, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("saved", path, "|", m["license"], "|", m["author"][:60])
    return path


def film(fid):
    sys.path.insert(0, HERE)
    mod = importlib.import_module("FS_" + fid)
    want = list(getattr(mod, "PHOTO_POOL", [])) + [getattr(mod, "TITLE_PHOTO", None)]
    want += [v.get("photo") for v in getattr(mod, "VIS", {}).values()]
    import time
    for title in dict.fromkeys(w for w in want if w):
        try:
            get(title)
        except SystemExit as e:
            print("SKIPPED", title, e)
        time.sleep(4)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "cand":
        cand(sys.argv[2], sys.argv[3])
    elif cmd == "get":
        get(sys.argv[2])
    elif cmd == "film":
        film(sys.argv[2])
