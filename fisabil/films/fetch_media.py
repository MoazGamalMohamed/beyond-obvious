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


# Jan 2 2027 (F04-F11 pictures looked at one by one): a centre crop cut heads off and showed mounts, frames and scan edges.
# title -> (left, top, right) of the part that is shown, in fractions of the source picture; the height follows from 16:9.
# ("whole", left, top, right, bottom) = one object or print on a plain ground: all of it stays visible and the ground is
# carried on to both sides. "MET:123#name" = a second crop of the same source under its own file.
CROPS = {
    "MET:557816": (0.238, 0.105, 0.929),          # shaduf in the garden of Ipuy, without the frame
    "MET:548575": (0.0197, 0.1425, 0.980),        # weavers of Khnumhotep, without the frame
    "MET:548574": (0.0236, 0.0374, 0.7295),       # harvest of Menna
    "MET:420448": (0.012, 0.024, 0.950),         # view on the Nile near Cairo, without the mount
    "MET:261806": (0.0189, 0.0836, 0.9817),       # Abu Simbel, three-quarter view: the face and the crown
    "MET:382200": (0.0255, 0.0974, 0.9753),       # the temple of Dendur
    "MET:12074": (0.0228, 0.1128, 0.9785),        # raising water from the Nile
    "MET:260971": (0.0231, 0.1862, 0.9777),       # banks of the Nile at Cairo
    "MET:545417": ("whole", 0, 0, 1, 1),          # heart amulet
    "MET:451400": (0.0208, 0.2103, 0.9491),       # preparing medicine from honey: the painting and its first line
    "MET:261838": (0.0186, 0.1178, 0.980),        # Mosque of al-Nasir Muhammad
    "MET:261884": (0.0291, 0.2766, 0.9714),       # the quarry at Aswan
    "MET:206892": (0.0, 0.18, 1.0),               # the microscope from the eyepiece down
    "MET:364745": (0.0422, 0.0778, 0.9551),       # the milkmaid, without the sheet's edges
    "MET:441358": (0.325, 0.1735, 0.925),         # the camel train on the dune
    "MET:335371": (0.0311, 0.0274, 0.9595),       # camels at rest
    "MET:338827": (0.0, 0.1505, 1.0),             # Leeuwenhoek
    "MET:572126": ("whole", 0, 0.29, 1, 0.79),    # water clock with a baboon
    "MET:572126#hole": (0.35, 0.47, 0.90),        # ... and the small hole the water leaves by
    "MET:451402": (0.0119, 0.5895, 0.9873),       # al-Jazari, the elephant clock: the elephant and its rider
    "MET:451302": (0.0537, 0.1391, 0.9527),       # al-Jazari, the peacocks
    "NASA:KSC-05pd2449": (0.0, 0.05, 1.0),        # the owl
    "LOC:2019637124": (0.0947, 0.3131, 0.5008),   # left half of the stereo view: the Nile flood and the pyramid
    "LOC:2019636491": (0.0979, 0.2292, 0.4944),   # left half: the Nilometer on Roda island
    "LOC:2002718731": ("whole", 0.1632, 0.1222, 0.8351, 0.8854),  # David Roberts, inside the Nilometer
    # al-Sufi, Book of the Images of the Fixed Stars (manuscripts of the 15th and 18th c.): the page that names the star
    "MET:446297#taurus": (0.03, 0.400, 0.93), "MET:446297#aquila": (0.03, 0.400, 0.95),
    "MET:446297#lyra": (0.14, 0.050, 0.92), "MET:446297#bears": (0.03, 0.115, 0.93),
    "MET:452744#andromeda": (0.30, 0.320, 0.95),
    "WELL:bp7jeu8a": (0.0, 0.11, 1.0),            # Louis Pasteur in his study (Dornac)
    "WELL:bp7jeu8a#close": (0.36, 0.285, 0.86),   # ... and closer
}
# one picture of a many-page object (the museum's file name); "sepia" = an old black-and-white scan toned like its colour pages
MET_PAGE = {"MET:446297#taurus": "DP232523.jpg", "MET:446297#aquila": "DP232508.jpg", "MET:446297#lyra": "80414.jpg",
            "MET:446297#bears": "DP232478.jpg", "MET:452744#andromeda": "DP155762.jpg"}
SEPIA = {"MET:446297#lyra"}
# LOC items: the full-size master file (the item page only offers 1024 px)
LOC_MASTER = {
    "2019637124": "stereo/1s20000/1s21000/1s21600/1s21664u.tif", "2019636491": "stereo/1s20000/1s21000/1s21100/1s21195u.tif",
    "2002718731": "cph/3g00000/3g04000/3g04000/3g04040u.tif",
}


def frame(im, title, focus=None):
    """the 2112x1188 picture a film uses, cut as CROPS says (else a centre crop, or around focus)"""
    c = CROPS.get(title)
    if title in SEPIA:
        from PIL import ImageOps
        im = ImageOps.colorize(ImageOps.autocontrast(im.convert("L"), cutoff=1), (38, 26, 16), (228, 208, 168), mid=(150, 126, 92))
    if c and c[0] == "whole":
        import numpy as np
        w, h = im.size
        im = im.crop((int(c[1] * w), int(c[2] * h), int(c[3] * w), int(c[4] * h)))
        sc = FH / im.height; im = im.resize((int(im.width * sc + 0.5), FH), Image.LANCZOS)
        a = np.asarray(im).astype(float); W = a.shape[1]; k = np.ones(61) / 61
        soft = lambda e: np.stack([np.convolve(np.pad(e[:, i], 30, mode="edge"), k, "valid") for i in range(3)], 1)
        L, R = soft(a[:, :24].mean(1)), soft(a[:, -24:].mean(1))
        out = np.zeros((FH, FW, 3)); x0 = (FW - W) // 2
        out[:, :x0] = L[:, None]; out[:, x0 + W:] = R[:, None]; out[:, x0:x0 + W] = a
        n = max(60, int(W * 0.13))
        for i in range(n):                                           # no visible join between picture and ground
            t = i / n; out[:, x0 + i] = (1 - t) * L + t * a[:, i]; out[:, x0 + W - 1 - i] = (1 - t) * R + t * a[:, -1 - i]
        out += np.random.default_rng(1).normal(0, 1.2, out.shape)    # a little grain, else the ground shows steps
        return Image.fromarray(out.clip(0, 255).astype("uint8"))
    if c:
        x0, x1 = int(c[0] * im.width), int(c[2] * im.width); y0 = int(c[1] * im.height); h = round((x1 - x0) * FH / FW)
        y0 = max(0, min(y0, im.height - h))
        return im.crop((x0, y0, x1, y0 + h)).resize((FW, FH), Image.LANCZOS)
    fx, fy = focus or (0.5, 0.5)
    sc = max(FW / im.width, FH / im.height)
    im = im.resize((int(im.width * sc + 0.5), int(im.height * sc + 0.5)), Image.LANCZOS)
    left = int(min(max(fx * im.width - FW / 2, 0), im.width - FW)); top = int(min(max(fy * im.height - FH / 2, 0), im.height - FH))
    return im.crop((left, top, left + FW, top + FH))


def open_source(title):
    """MET:<objectID> (Met Museum Open Access, must be isPublicDomain = CC0) or NASA:<nasa_id> (NASA images, public
    domain) -> (image url, credit dict). Both APIs are open and unthrottled; licence re-checked here."""
    kind, oid = title.split("#")[0].split(":", 1)
    if kind == "LOC":                              # Library of Congress: only items with "No known restrictions"
        it = SESS.get(f"https://www.loc.gov/item/{oid}/", params={"fo": "json"}, timeout=40).json()["item"]
        if "no known restrictions" not in json.dumps([it.get("rights_advisory"), it.get("rights_information"), it.get("rights")]).lower():
            raise SystemExit(f"{title}: rights not clear")
        return "https://tile.loc.gov/storage-services/master/pnp/" + LOC_MASTER[oid], dict(
            author=f"Library of Congress, {it.get('title', '')[:80]}", license="No known copyright restrictions",
            page=f"https://www.loc.gov/item/{oid}/")
    if kind == "WELL":                             # Wellcome Collection: Public Domain Mark or CC0 only
        d = SESS.get(f"https://api.wellcomecollection.org/catalogue/v2/images/{oid}", timeout=40).json()
        loc = d["locations"][0]
        if loc["license"]["id"] not in ("pdm", "cc-0"):
            raise SystemExit(f"{title}: licence {loc['license']['id']}")
        return loc["url"].replace("/info.json", "/full/max/0/default.jpg"), dict(
            author=f"Wellcome Collection, {d['source'].get('title', '')[:80]}", license="Public domain",
            page=f"https://wellcomecollection.org/works/{d['source']['id']}")
    if kind == "MET":
        d = SESS.get(f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{oid}", timeout=30).json()
        if not d.get("isPublicDomain") or not d.get("primaryImage"):
            raise SystemExit(f"{title}: not Open Access (CC0) or no image")
        url = d["primaryImage"]
        if title in MET_PAGE:
            url = next(u for u in [url] + d["additionalImages"] if u.endswith("/" + MET_PAGE[title]))
        return url, dict(author=f"The Metropolitan Museum of Art, {d.get('title', '')[:80]}",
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
    if title.startswith(("MET:", "NASA:", "LOC:", "WELL:")):            # Met Open Access (CC0) / NASA (public domain), films F04+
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
    frame(im, title, focus).save(path, "JPEG", quality=90)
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
