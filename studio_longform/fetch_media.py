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
import os, sys, json, time, hashlib, io, re, html
import requests
from PIL import Image
from lf_topic import queries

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
    left, top = (nw - W) // 2, ((nh - H) // 4 if ih > iw else (nh - H) // 2)   # portraits: keep the face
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
        # Skip rawpixel-hosted results: their free downloads can carry a faint
        # diagonal "rawpixel" watermark (not monetisation-clean).
        blob = " ".join(str(x.get(k, "")) for k in
                        ("source", "provider", "creator", "url", "foreign_landing_url")).lower()
        if "rawpixel" in blob:
            continue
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
        # PD / CC0 / CC BY only: ShareAlike, NoDerivs and NonCommercial are refused (monetisation-safe)
        if not any(k in lic for k in ("cc0", "public domain", "cc by")) or re.search(r"(^|[\s-])(sa|nd|nc)([\s-]|$)", lic):
            continue
        url = ii.get("thumburl") or ii.get("url")
        if not url: continue
        try:
            b = _get(url).content
            if _ok_image(b):
                artist = re.sub(r"<[^>]+>", "", html.unescape(meta.get("Artist", {}).get("value", "") or "")).strip()[:80]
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

# ----------------------------------------------------------------- pinned
# A few beats need an exact, hand-verified image so they are always clear and
# on-topic (free-text search can mis-rank). Each entry pins a specific
# Wikimedia Commons file (all PD / CC-BY, no ShareAlike -> monetisation-safe),
# downloaded from the stable Special:FilePath CDN path.
BY = {"2.0": "https://creativecommons.org/licenses/by/2.0/",
      "2.5": "https://creativecommons.org/licenses/by/2.5/",
      "3.0": "https://creativecommons.org/licenses/by/3.0/",
      "4.0": "https://creativecommons.org/licenses/by/4.0/"}
PINNED = {
    # ---- ShareAlike swaps (Dec 7): these 5 beats had resolved to CC BY-SA files through the old licence filter ----
    "nuclear cooling tower steam": {                       # humans
        "file": "Watts Bar Nuclear Plant Cooling Towers (2) - Rhea County, Tennessee - March 15, 2015.jpg",
        "creator": "David Ratledge", "license": "CC BY 4.0", "license_url": BY["4.0"]},
    "rock strata layers geology": {                        # humans
        "file": "Sedimentary Rock Layers Zabriskie Point Death Valley USA.jpg",
        "creator": "Brigitte Werner", "license": "CC0", "license_url": ""},
    "rusted abandoned car wreck": {                        # humans
        "file": "23-16-052-car.jpg",
        "creator": "Dsdugan", "license": "CC0", "license_url": ""},
    "clouds from above airplane window": {                 # oceans
        "file": "Aerial photograph of clouds (from airplane) 1.jpg",
        "creator": "Pöllö", "license": "CC BY 3.0", "license_url": BY["3.0"]},
    "dry riverbed drought": {                              # oceans
        "file": "Dry creek bed, Quivira Refuge (8426146245).jpg",
        "creator": "U.S. Fish and Wildlife Service (Rachel Laubhan/USFWS)", "license": "Public Domain", "license_url": ""},
    # ---- the "week" chapter (farms / pets / city reclaimed) ----
    "empty city street no people deserted": {
        "file": "Powell Street near turntable, San Francisco, California, May 19, 2020.jpg",
        "creator": "Sharon Hahn Darlin", "license": "CC BY 2.0", "license_url": BY["2.0"]},
    "empty refrigerator open": {
        "file": "Food Safety - Cut Waste in Refrigerators (20200608-FSIS-LSC-0133).jpg",
        "creator": "USDA", "license": "Public Domain", "license_url": ""},
    "stray dog city street": {
        "file": "Stray dog (6238879635).jpg",
        "creator": "Francisco Anzola", "license": "CC BY 2.0", "license_url": BY["2.0"]},
    "dairy cows barn": {
        "file": "Cows grazing near Jakovica 01.jpg",
        "creator": "Ajznponar", "license": "CC0", "license_url": ""},
    "lion zoo enclosure": {
        "file": "Male African Lion (4229657813).jpg",
        "creator": "Rennett Stowe", "license": "CC BY 2.0", "license_url": BY["2.0"]},
    "empty barn farm interior": {
        "file": "Cheadle barn.jpg",
        "creator": "Gentry George, U.S. Fish and Wildlife Service", "license": "Public Domain", "license_url": ""},
    "oil refinery fire flames night": {
        "file": "Anacortes Refinery 31911.JPG",
        "creator": "Walter Siegmund", "license": "CC BY 2.5", "license_url": BY["2.5"]},
    "cat on city street alley": {
        "file": "Nieuwe jonkerstraat ampterdam outdoors cat.jpg",
        "creator": "SpanishSnake", "license": "CC0", "license_url": ""},
    # ---- century / millennium (collapse, meltdown, ruins) ----
    "large concrete dam water reservoir": {
        "file": "Hoover Dam Ohio.JPG",
        "creator": "Analogue Kid", "license": "CC BY 2.5", "license_url": BY["2.5"]},
    "abandoned mine tunnel underground": {
        "file": "Abandoned Sunro Mine Tunnels - panoramio.jpg",
        "creator": "Kiwibirdman", "license": "CC BY 3.0", "license_url": BY["3.0"]},
    "great pyramid of giza egypt": {
        "file": "Great Pyramid (Pyramid of Cheops Khufu), Giza, GG, EGY (40936203693).jpg",
        "creator": "Warren LeMay", "license": "CC0", "license_url": ""},
    "ancient stone ruins pillars": {
        "file": "Circular stone enclosure with T-shaped pillars under a roof, Göbekli Tepe, Şanlıurfa Province, Turkey, 2024.jpg",
        "creator": "Middle East Minorities", "license": "CC BY 4.0", "license_url": BY["4.0"]},
    "mount rushmore monument": {
        "file": "Mount Rushmore (52518385834).jpg",
        "creator": "Bernard Spragg. NZ", "license": "Public Domain", "license_url": ""},
    # ---- million years (Anthropocene / warning / wilderness) ----
    "steel barrels industrial": {
        "file": "WendlandAntiNuclearProtest7.jpg",
        "creator": "Christian Fischer", "license": "Public Domain", "license_url": ""},
    "mountain wilderness landscape": {
        "file": "Greetings from the sun. - Flickr - simon berger.jpg",
        "creator": "Simon Berger", "license": "CC0", "license_url": ""},
    "fossil bone embedded in rock": {
        "file": "Fried chicken bones.jpg",
        "creator": "Shane Adams", "license": "CC BY 2.0", "license_url": BY["2.0"]},
    "old glass bottle antique": {
        "file": "Little Box Filled With Vintage Glass Medicine Bottles (27732574189).jpg",
        "creator": "Cindy Shebley", "license": "CC BY 2.0", "license_url": BY["2.0"]},
    # ---- payoff (what outlasts us) ----
    "whole earth from space": {
        "file": "NASA-Apollo8-Dec24-Earthrise.jpg",
        "creator": "NASA / Apollo 8", "license": "Public Domain", "license_url": ""},
    "pioneer plaque spacecraft": {
        "file": "Pioneer plaque.svg",
        "creator": "NASA (design C. Sagan & F. Drake, art L. S. Sagan)", "license": "Public Domain", "license_url": ""},
    # ---- watermark-free replacements (free-stock originals carried faint
    #      watermarks; these pin clean PD / CC0 / CC-BY Commons files) ----
    "empty city street at night": {                       # EVERYONE. GONE.
        "file": "Deserted road Padua (Unsplash).jpg",
        "creator": "Riccardo Pallaoro", "license": "CC0", "license_url": ""},
    "industrial robot arm factory": {                     # GHOST FACTORIES
        "file": "Factory Automation Robotics Palettizing Bread.jpg",
        "creator": "KUKA Roboter GmbH / Bachmann", "license": "Public Domain", "license_url": ""},
    "electrical power substation transmission lines": {   # THE GRID NEEDS US
        "file": "Switchyard Etzenricht2.JPG",
        "creator": "Zonk43", "license": "Public Domain", "license_url": ""},
    "industrial diesel generator": {                      # RUNNING ON FUMES
        "file": "Westinghouse DC generator (1907) driven by Ruston Proctor engine, Museum of Science & Industry, Birmingham 21.1.1995 Scans124 (11634042363).jpg",
        "creator": "Gillett's Crossing, Bristol, UK", "license": "CC BY 2.0", "license_url": BY["2.0"]},
    "wildfire flames forest night": {                     # NOTHING STOPS IT
        "file": "High Intensity Fire from the KNP Complex.jpg (704a5870-6772-4288-82f1-f39628facab4).jpg",
        "creator": "U.S. National Park Service", "license": "Public Domain", "license_url": ""},
    "abandoned building overgrown with plants": {         # GREEN WINS
        "file": "Abandoned complex Lessay 05.jpg",
        "creator": "Caramelia14", "license": "CC0", "license_url": ""},
    "abandoned building broken windows": {                # THE GIANTS LEAN
        "file": "Chernobyl nuclear disaster aftermath abandoned town of Pripyat 01.jpg",
        "creator": "Hnapel", "license": "CC0", "license_url": ""},
    # ---- week 2, "If the Oceans Vanished Tonight" (picked from find_candidates contact sheets, Dec 7) ----
    "la paz bolivia city high altitude mountains": {"file": "La Paz a Illimani - panoramio.jpg", "creator": "Pavel Špindler", "license": "CC BY 3.0", "license_url": "https://creativecommons.org/licenses/by/3.0"},
    "titanic wreck bow": {"file": "Detached rusticles hires.jpg", "creator": "Lori Johnston, RMS Titanic Expedition 2003, NOAA-OE", "license": "Public domain", "license_url": ""},
    "ship stranded in desert sand": {"file": "Moynaq, Aral Sea (6226807306).jpg", "creator": "Arian Zwegers", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0"},
    "mid atlantic ridge bathymetry": {"file": "Atlantic bathymetry (cropped - South).jpg", "creator": "NOAA", "license": "Public domain", "license_url": ""},
    "dramatic storm clouds sky": {"file": "Supercell-thunderstorm-in-Kansas.jpg", "creator": "NOAA National Severe Storms Laboratory", "license": "Public domain", "license_url": ""},
    "new york city skyline aerial": {"file": "Manhattan Island aerial photo Don Ramey Logan.jpg", "creator": "Don Ramey Logan", "license": "CC BY 4.0", "license_url": "https://creativecommons.org/licenses/by/4.0"},
    "mountain climber high altitude": {"file": "Pitztaler K2.JPG", "creator": "svickova", "license": "Public domain", "license_url": ""},
    "container ship at sea aerial": {"file": "Container ship in Koper 2013.jpg", "creator": "Martin Dörsch", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "submarine surfaced navy": {"file": "The attack submarine USS New Mexico (SSN 779) surfaces at Ice Camp Nautilus in the Arctic Ocean during Ice Exercise (ICEX) 2014 March 22, 2014 140322-N-RB579-390.jpg", "creator": "MC2 Joshua Davies", "license": "Public domain", "license_url": ""},
    "rain storm clouds over land": {"file": "Rain (50615695686).jpg", "creator": "SaguaroNPS", "license": "Public domain", "license_url": ""},
    "desert heat haze sand dunes": {"file": "Mesquite Flat Sand Dunes - California1.jpg", "creator": "daveynin", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0"},
    "death valley badwater basin": {"file": "Badwater Basin from Dante's View Overlook.JPG", "creator": "HappyJake", "license": "CC BY 3.0", "license_url": "https://creativecommons.org/licenses/by/3.0"},
    "aral sea ship graveyard moynaq": {"file": "Aral Sea.jpg", "creator": "Ecpirolli", "license": "CC BY 4.0", "license_url": "https://creativecommons.org/licenses/by/4.0"},
    "abandoned ship rusting in desert": {"file": "Moynaq, Aral Sea (6226842732).jpg", "creator": "Arian Zwegers", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0"},
    "container port cranes ships": {"file": "Container crane @ Container terminal @ Harbour Tour @ Spido @ Rotterdam (30478861881).jpg", "creator": "Guilhem Vellut from Annecy, France", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0"},
    "drought dry farmland crops": {"file": "Corn shows the effect of drought.jpg", "creator": "USDA photo by Bob Nichols", "license": "Public domain", "license_url": ""},
    "blue sky clouds": {"file": "Cumulus Humilis Clouds - Tennessee, USA - July 7, 2014.jpg", "creator": "Lee Ann Ratledge", "license": "CC BY 4.0", "license_url": "https://creativecommons.org/licenses/by/4.0"},
    "desert road winding": {"file": "Utah - North America - San Rafael Swell - Desert (4892191245).jpg", "creator": "CGP Grey", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0"},
    "salt flat aerial view": {"file": "Bonneville Salt Flats aerial photo Don Ramey Logan.jpg", "creator": "Don Ramey Logan", "license": "CC BY 4.0", "license_url": "https://creativecommons.org/licenses/by/4.0"},
    "norway fjord coast aerial": {"file": "Geiranger Mountains.jpg", "creator": "Jonas Tisell", "license": "CC BY 4.0", "license_url": "https://creativecommons.org/licenses/by/4.0"},
    "mauna kea volcano": {"file": "Mauna Kea and Mauna Loa from Air.jpg", "creator": "Mds08011", "license": "CC BY 4.0", "license_url": "https://creativecommons.org/licenses/by/4.0"},
    "mediterranean sea from space": {"file": "Mediterranean Sea 16.61811E 38.99124N.jpg", "creator": "NASA (Terra MODIS)", "license": "Public domain", "license_url": ""},
    "strait of gibraltar from space": {"nasa": "PIA03397", "title": "Strait of Gibraltar, Perspective with Landsat Image Overlay", "creator": "NASA"},
    "rock salt mine layers": {"file": "Tunnel @ Khewra Salt Mine (15481468781).jpg", "creator": "Guilhem Vellut from Annecy, France", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0"},
    "moonrise over mountains": {"file": "Moonrise over the Mountains (29798645481).jpg", "creator": "GlacierNPS", "license": "Public domain", "license_url": ""},
    "venus planet": {"file": "Size comparison true color Earth and Venus.jpg", "creator": "CactiStaccingCrane", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "jezero crater delta perseverance rover": {"file": "260184-JezeroCrater-Delta-Full.jpg", "creator": "NASA/JPL/JHU-APL/MSSS/Brown University", "license": "Public domain", "license_url": ""},
    "antarctica ice sheet": {"nasa": "GSFC_20171208_Archive_e000911", "title": "Mountain Peaks", "creator": "NASA"},
    "olivine crystals mantle mineral": {"nasa": "PIA16218", "title": "Olivine on Earth", "creator": "NASA"},
    "mantle model cutaway globe": {"file": "Mantle model at American Museum of Natural History.jpg", "creator": "Vicpeters", "license": "CC BY 4.0", "license_url": "https://creativecommons.org/licenses/by/4.0"},
    # ---- Beyond Obvious, "Einstein Is in Your Pocket" (picked from find_candidates contact sheets, Dec 7) ----
    "gps satellite in orbit": {"file": "Navstar-2F.jpg", "creator": "USAF", "license": "Public domain", "license_url": ""},
    "fiber optic light abstract": {"file": "Fiber Optical Cable.jpg", "creator": "Bquast", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "hands held apart measuring gesture": {"file": "Ruler - Wooden; Why no \"Inches\" label? (2606645766).jpg", "creator": "Biking Nikon Maui", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0"},
    "albert einstein blackboard": {"file": "Einstein Blackboard Exploitable template.jpg", "creator": "Associated Press", "license": "Public domain", "license_url": ""},
    "person standing up from chair": {"file": "Kondiaronk Belvedere, Montreal city, Canada.jpg", "creator": "Wilfredo Rodríguez (Wilfredor)", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "feet standing on floor shoes": {"file": "White sneakers on asphalt (Unsplash).jpg", "creator": "Nadine Shaabana", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "gps satellite launch rocket": {"file": "GPS III SV 2 Launch (190822-F-ZZ999-101).jpg", "creator": "Jeff Spotts, U.S. Air Force", "license": "Public domain", "license_url": ""},
    "rocket launch night": {"file": "GENERAL VIEW OF ATLAS E-F LAUNCHER AT SLC-3W FROM ITS SOUTHWEST CORNER. SOUTH FACE OF ERECT UMBILICAL MAST IN BACKGROUND. - Vandenberg Air Force Base, Space Launch Complex 3, HAER CAL,42-LOMP,1C-59.tif", "creator": "Sgt. Louis Briscese (HAER)", "license": "Public domain", "license_url": ""},
    "smartphone map navigation in hand": {"file": "Olkhon Island, GPS navigation, Smartphone, Lake Baikal, Russia.jpg", "creator": "Vyacheslav Argenberg", "license": "CC BY 4.0", "license_url": "https://creativecommons.org/licenses/by/4.0"},
    "smartphone gps location screen": {"file": "Smartphone mounted on car dashboard during a drive in a modern vehicle with a focus on navigation use.jpg", "creator": "Shixart1985", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0"},
    "gold ring jewelry closeup": {"file": "Antique Gold Lapis Lazuli Ring.jpg", "creator": "DSF Antique Jewelry", "license": "CC BY 4.0", "license_url": "https://creativecommons.org/licenses/by/4.0"},
    "gold bars": {"file": "Gold bullion bars.jpg", "creator": "Stevebidmead", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "gold nugget": {"file": "Gold nugget (Australia) 4 (16848647509).jpg", "creator": "James St. John", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0"},
    "liquid mercury metal droplets": {"file": "Mercury escaped.jpg", "creator": "Tavo Romann", "license": "CC BY 4.0", "license_url": "https://creativecommons.org/licenses/by/4.0"},
    "car battery engine bay": {"file": "Auto mechanic checking old car battery voltage.jpg", "creator": "Shixart1985", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0"},
    "power grid transmission lines sunset": {"file": "Transmission Lines at Sunset.jpg", "creator": "Kkiefuik", "license": "CC BY 4.0", "license_url": "https://creativecommons.org/licenses/by/4.0"},
    "city street aerial view traffic": {"file": "Skyscrapers and traffic in city (Unsplash).jpg", "creator": "Alexander Pidgeon", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    # BO Dec 18 'Never Touched Anything' / BO Dec 25 'Time Speeds Up' / WL Dec 27 'Rings': hand-picked from the lf-candidates contact sheets
    "finger touching smartphone screen": {"file": "Smartphone-mobile-hand-technology-internet-finger.jpg", "creator": "Unknown authorUnknown author", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "person sitting on chair": {"file": "Man sitting in metal chair (5831086634).jpg", "creator": "Timothy Krause", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0"},
    "salt grains macro": {"file": "Salt Crystals1.jpg", "creator": "Donald Olszewski", "license": "CC BY 4.0", "license_url": "https://creativecommons.org/licenses/by/4.0"},
    "green peas closeup": {"file": "Pisum sativum seedling (8755683513).jpg", "creator": "Jun Seita from Palo Alto, CA, U.S.", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0"},
    "sugar cube": {"file": "Sugarcubes.jpg", "creator": "Pallbo", "license": "Public domain", "license_url": ""},
    "gold leaf foil sheet": {"file": "Gold Leaf Close Up.jpg", "creator": "Tim Denholm", "license": "CC BY 4.0", "license_url": "https://creativecommons.org/licenses/by/4.0"},
    "fingertip touching surface macro": {"file": "Fingertips macro.jpg", "creator": "https://farm5.staticflickr.com/4154/5047251743_dfbcd90916_o_d.jpg", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0"},
    "hand touching paper": {"file": "Man writing on paper (Unsplash).jpg", "creator": "Olu Eletu flenjoore", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "polished metal blocks": {"file": "GageBlocks 005.jpg", "creator": "National Institute of Standards and Technology", "license": "Public domain", "license_url": ""},
    "neutron star": {"nasa": "GSFC_20171208_Archive_e001098", "title": "Neutron Stars Rip Each Other Apart to Form Black Hole", "creator": "GSFC"},
    "hands almost touching": {"file": "Michelangelo - Creation of Adam (cropped).jpg", "creator": "Michelangelo", "license": "Public domain", "license_url": "",
                              "box": [0.20, 0.23, 0.56, 0.67]},       # just the two hands
    "billiard balls": {"file": "Break! (15955696631).jpg", "creator": "cogdogblog", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0"},
    "empty wooden chair": {"file": "Table and chairs in Cologne (Unsplash).jpg", "creator": "Daniel von Appen daniel_von_appen", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "gecko on glass": {"file": "Madagascan Day Gecko (9369358744).jpg", "creator": "Bernard Spragg. NZ from Christchurch, New Zealand", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "child on swing summer": {"file": "Sisters playing on a swing.jpg", "creator": "Linda Bartlett", "license": "Public domain", "license_url": ""},
    "kids running in grass": {"file": "NT-Annual Easter Egg Hunt (5669938478).jpg", "creator": "Virginia State Parks staff", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0"},
    "old clock face closeup": {"file": "Antique clock face (38629353140).jpg", "creator": "Thomas Quine", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0"},
    "birthday cake candles": {"file": "Birthday cake with seven candles.jpg", "creator": "Jeevan Singla", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "hourglass sand": {"file": "Hourglass 1.jpg", "creator": "Suohros", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "mountain summit observatory": {"file": "Mauna Kea Summit (503893) (21743654782).jpg", "creator": "Robert Linsdell from St. Andrews, Canada", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0"},
    "human brain model": {"file": "Brain model 12.jpg", "creator": "John Campbell", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0"},
    "person looking out window rain": {"file": "Woman looking out window (Unsplash).jpg", "creator": "Andrew Neel andrewtneel", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "pot of boiling water on stove": {"file": "A Watched Pot Certainly Boils (44099640352).jpg", "creator": "Alan Levine from Mortlach, Canada", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "old family photo album": {"file": "Photo album, Photos, Rostov-on-Don, Russia.jpg", "creator": "Vyacheslav Argenberg", "license": "CC BY 4.0", "license_url": "https://creativecommons.org/licenses/by/4.0"},
    "crowd of people of different ages": {"file": "People are standing and walking in front of the old lane Nieuwebrugsteeg in Amsterdam old city; free street photo by Fons Heijnsbroek, 23 April 2022.tif", "creator": "Fons Heijnsbroek", "license": "CC BY 4.0", "license_url": "https://creativecommons.org/licenses/by/4.0"},
    "teenagers laughing together": {"file": "Two friends relax in a wooden cabin, laughing and sharing stories.jpg", "creator": "Shixart1985", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0"},
    "calendar pages": {"file": "WallCalendar.jpg", "creator": "Claudio Elias", "license": "Public domain", "license_url": ""},
    "school classroom desks": {"file": "Summer empty classroom, potted flowers on tables, 2023.jpg", "creator": "AKA MBG", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "backpackers hiking mountain trail": {"file": "Backpackers in Goat Rocks Wilderness 01.jpg", "creator": "Mattsjc", "license": "CC BY 4.0", "license_url": "https://creativecommons.org/licenses/by/4.0"},
    "empty waiting room chairs": {"file": "JR East Ugo-Honjō Station Waiting Room.jpg", "creator": "須田拓樹", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "amusement park drop tower ride": {"file": "Big Ben Drop Tower - panoramio.jpg", "creator": "Corey Coyle", "license": "CC BY 3.0", "license_url": "https://creativecommons.org/licenses/by/3.0"},
    "amusement park free fall ride": {"file": "PCW Drop Tower 2005.jpg", "creator": "GTD Aquitaine", "license": "Public domain", "license_url": ""},
    "digital stopwatch display": {"file": "US Navy 030506-N-5862D-128 An instructor in the Freedom Hall athletic complex uses a stopwatch while recruits run a 1.5-mile track during a Physical Fitness Test (PFT).jpg", "creator": "U.S. Navy photo by Chief Photographer's Mate Chris Desmond.", "license": "Public domain", "license_url": ""},
    "roller coaster riders screaming": {"file": "Riders dropping on the first hill, Woody Woodpecker's Nuthouse Coaster, June 2006 - ThrillZing.jpg", "creator": "ThrillZing", "license": "CC BY 4.0", "license_url": "https://creativecommons.org/licenses/by/4.0"},
    "medical thermometer fever": {"file": "赤バック 体温計 (6048895685).jpg", "creator": "Karl-Ludwig Poggemann from Salzbergen, Germany", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0"},
    "blank notebook pages": {"file": "New text notebook (Unsplash).jpg", "creator": "Dana Marin amsterdamian", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "sunrise over hills": {"file": "Sunrise over the hills, Quebec City.jpg", "creator": "Wilfredo Rodríguez (Wilfredor)", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "walking in a new city street": {"file": "Amsterdam, free download photo; people are walking over the sidewalk of the Prins Hendrikkakde, in front of the old city tower Schreierstoren. Fons Heijnsbroek, street photography of The Netherlands in high.tif", "creator": "Fons Heijnsbroek", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "learning to play guitar": {"file": "Playing a chord on a guitar.jpg", "creator": "Ivan Radic", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0"},
    "friends talking at a cafe": {"file": "Women talking in Espresso House in Frölunda Torg.jpg", "creator": "W.carter", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "fork in the road": {"file": "Fork in the road.jpg", "creator": "Wikideas1", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "trilobite fossil": {"file": "Trilobite Fossil.jpg", "creator": "Anonymsiy", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "observatory dome night sky stars": {"file": "The Milky Way above the ESO 3 6-metre telescope (santerne-3 6-milkyway).tiff", "creator": "ESO", "license": "CC BY 4.0", "license_url": "https://creativecommons.org/licenses/by/4.0"},
    "sextant navigation at sea": {"file": "Sextant navigation -- 120415-G-GV559-064 Juniper Underway.jpg", "creator": "Rob Simpson", "license": "Public domain", "license_url": ""},
    "city skyline winter haze sun": {"file": "Philadelphia - Flickr - Justin Wolfe.jpg", "creator": "Justin Wolfe from Philadelphia, United States", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0"},
    "ancient stone monument sunset": {"file": "Stonehenge - 4005429651.jpg", "creator": "Andy Powell", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0"},
    "meteor shower night sky": {"file": "Meteor showers, First Place (ann21047j).jpg", "creator": "Dai Jianfeng/IAU OAE", "license": "CC BY 4.0", "license_url": "https://creativecommons.org/licenses/by/4.0"},
    "meteor crater arizona aerial": {"file": "Meteor Crater - Arizona.jpg", "creator": "National Map Seamless Server", "license": "Public domain", "license_url": ""},
    "impact crater aerial view": {"file": "Pingualuit aerial 2007 (cropped).jpg", "creator": "NASA. Courtesy of Denis Sarrazin.", "license": "Public domain", "license_url": ""},
    "glacier ice sheet aerial": {"file": "A view of Antarctica’s ice sheet and mountains.jpeg", "creator": "NASA/Christy Hansen", "license": "Public domain", "license_url": ""},
    "saturn cassini rings": {"nasa": "PIA06193", "title": "The Greatest Saturn Portrait ...Yet", "creator": "JPL"},
    "comet neowise tail": {"nasa": "NHQ202007180001", "title": "Comet NEOWISE and ISS", "creator": "NASA/Bill Ingalls",
                           "box": [0.28, 0.42, 0.80, 0.94]},          # the comet and its tail, close up
    "saturn rings edge on": {"file": "Quadruple Saturn Moon Transit Snapped By Hubble (27950259851).jpg",
                             "creator": "NASA Hubble Space Telescope", "license": "Public domain", "license_url": ""},
    "full moon": {"nasa": "GSFC_20171208_Archive_e001861", "title": "Full Moon", "creator": "GSFC"},
    "saturn equinox cassini": {"nasa": "PIA00335", "title": "Full-disk Color Image of Crescent Saturn with Rings and Ring Shadows", "creator": "JPL"},
    "space shuttle window impact damage": {"nasa": "sts070-309-026", "title": "Documentation of debris impact damage to flight deck window", "creator": "JSC"},
    "planetary collision artist concept": {"nasa": "PIA13347", "title": "Before the Smashup Artist Concept", "creator": "JPL"},
    "phobos mars moon": {"nasa": "PIA10369", "title": "Phobos from 5,800 Kilometers Color", "creator": "JPL"},
    "asteroid bennu osiris-rex": {"nasa": "GSFC_20171208_Archive_e000893", "title": "BENNU’S JOURNEY", "creator": "GSFC"},
    "flat desert horizon at dusk": {"file": "Dusk over the sand and scattered shrubs, Mesquite Flat Sand Dunes, Death Valley National Park.jpg", "creator": "Z3lvs", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "calm sea horizon at twilight": {"file": "Sunset sky water.jpg", "creator": "Unknown authorUnknown author", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "ernest rutherford portrait": {"file": "Ernest Rutherford 1908.jpg", "creator": "Unknown photographer (1908)", "license": "Public domain", "license_url": ""},
    "william james psychologist portrait": {"file": "William James b1842c.jpg", "creator": "Unknown photographer", "license": "Public domain", "license_url": ""},
    "hands rubbing together": {"file": "Washing hands (cropped).jpg", "creator": "Unknown", "license": "Public domain", "license_url": ""},
    "wall clock second hand": {"file": "Antique clock face (38629353140).jpg", "creator": "Thomas Quine", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0"},
    "clock face closeup": {"file": "Antique clock face (38629353140).jpg", "creator": "Thomas Quine", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0"},
    # ---- January 2027 long-form: BO 'Atomic Time Stamp' + WL 'Yellowstone' (hand-picked from lf-candidates sheets) ----
    "small intestine villi microscope": {"file": "Cross-section histology of small intestinal villi of the terminal ileum.jpg", "creator": "Mikael Häggström", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "skin cells microscope": {"file": "Hand skin closeup.jpg", "creator": "Clump", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "karolinska institute stockholm": {"file": "Karolinska Institutet, infart från Solnavägen 20060723.jpg", "creator": "Oscar Franzén", "license": "Public domain", "license_url": ""},
    "accelerator mass spectrometer laboratory": {"file": "Later stage of the CLARA Accelerator, Daresbury Laboratory.jpg", "creator": "Mystery Ray", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "teeth dental x-ray": {"file": "Panoramicxray.JPG", "creator": "DRosenbach", "license": "Public domain", "license_url": ""},
    "human eye lens anatomy": {"file": "Human eye iris 3.jpg", "creator": "Kamil Saitov", "license": "CC BY 4.0", "license_url": "https://creativecommons.org/licenses/by/4.0/"},
    "bo eye iris macro": {"file": "Iris Macro, Eye close-up (11622304153).jpg", "creator": "Matt Ming from Beijing, China", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0/"},
    "human skeleton x-ray": {"file": "Human Skeleton HNM 2.jpg", "creator": "Ceoil", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "bo memory baby crawl": {"file": "My 9 month baby son - Flickr - Kristoffer Trolle.jpg", "creator": "Kristoffer Trolle", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0/"},
    "bo memory pram": {"file": "Vintage baby stroller (33110853082).jpg", "creator": "Tobias Begemann", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0/"},
    "bo memory goat cart": {"file": "Baby on a goat cart, ca. 1916 (497556195).jpg", "creator": "freeparking", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0/"},
    "bo newborn baby asleep": {"file": "Newborn baby sleeps in a basket.jpg", "creator": "Elizabeth", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    # BO Jan 8 "blind for an hour" (picked from lf-candidates contact sheets)
    "bo radio bananas": {"file": "Bunch of bananas on sale.jpg", "creator": "Wilfredo Rodr\u00edguez (Wilfredor)", "license": "CC0",
                         "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en",
                         "box": [0.0, 0.10, 0.86, 0.86]},                 # keeps a printed mark on the box out
    "bo radio basement": {"file": "74 Hano basement (4399350254).jpg", "creator": "Massachusetts Dept. of Environmental Protection",
                          "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0/",
                          "box": [0.0, 0.14, 0.72, 0.52]},                # stone walls, the window, the floor; no clutter
    "bo radio test kit": {"file": "Radon test kit.jpg", "creator": "Unknown author", "license": "Public domain",
                          "box": [0.0, 0.15, 0.46, 0.73]},                # the detector only, not the branded can
    "bo vision spices market": {"file": "Do I look colorful ? (Unsplash).jpg", "creator": "Akhil Chandran", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "bo vision veggie market": {"file": "P\u00edsac Per\u00fa veggie market (Unsplash).jpg", "creator": "Andrw (Unsplash)", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "bo vision eye closeup": {"file": "Close up eye (Unsplash).jpg", "creator": "Liam Welch", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "bo vision fundus": {"file": "Fundus photograph of normal left eye.jpg", "creator": "Mikael H\u00e4ggstr\u00f6m", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "bo vision mirror": {"file": "Mother and child look toward a woman in a mirror during a morning routine.jpg", "creator": "Shixart1985", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0/"},
    "yellowstone mount st helens 1980 plume": {"file": "MSH80 eruption mount st helens plume 05-18-80.jpg", "creator": "USGS", "license": "Public domain", "license_url": ""},
    "yellowstone mount st helens before 1980": {"file": "St Helens before 1980 eruption horizon fixed.jpg", "creator": "USGS", "license": "Public domain", "license_url": ""},
    "yellowstone pinatubo 1991 eruption column": {"file": "Pinatubo 1991-06-12 (USGS).jpg", "creator": "USGS", "license": "Public domain", "license_url": ""},
    "yellowstone pinatubo pyroclastic flow deposits": {"file": "Pinatubo 1991-06-29 Pyroclastic flow deposits of Marella River Valley.jpg", "creator": "USGS", "license": "Public domain", "license_url": ""},
    "yellowstone volcanic ash layer hands": {"file": "Mt st helens ash in Columbia Basin after 1980 eruption.jpg", "creator": "USGS", "license": "Public domain", "license_url": ""},
    "yellowstone grounded planes parked": {"file": "Parked planes at Southern California Logistics Airport.jpg", "creator": "Doc Searls", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0/"},
    "yellowstone empty supermarket shelves": {"file": "Empty bread shelves (49665889091).jpg", "creator": "Dan Keck from Ohio", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "yellowstone etna plume from space": {"file": "Etna eruption seen from the International Space Station.jpg", "creator": "NASA", "license": "Public domain", "license_url": ""},
    "yellowstone tambora caldera from space": {"file": "Mount Tambora Volcano, Sumbawa Island, Indonesia.jpg", "creator": "NASA", "license": "Public domain", "license_url": ""},
    "yellowstone ulfsparre 1816": {"file": "Ulfsparre - Skanens Kronan 1816.jpg", "creator": "Gustaf Ulfsparre (1816)", "license": "Public domain", "license_url": ""},
    "yellowstone drought corn": {"file": "Corn shows the effect of drought.jpg", "creator": "USDA", "license": "Public domain", "license_url": ""},
    "yellowstone teleoceras rhino life": {"file": "Teleoceras proterum alive.png", "creator": "Fahad2705", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "yellowstone ashfall teleoceras adult": {"file": "Ashfall Fossil Beds - Teleoceras adult male.jpg", "creator": "Ammodramus", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "yellowstone ashfall teleoceras calf": {"file": "Ashfall Fossil Beds - Teleoceras female and calf.jpg", "creator": "Ammodramus", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en"},
    "yellowstone biscuit basin boardwalk damage": {"file": "Biscuit Basin Hydrothermal Explosion- post explosion (53879136930).jpg", "creator": "Yellowstone National Park (NPS)", "license": "Public domain", "license_url": ""},
    "yellowstone biscuit basin after explosion": {"file": "Biscuit Basin Hydrothermal Explosion- post explosion (53877823532).jpg", "creator": "Yellowstone National Park (NPS)", "license": "Public domain", "license_url": ""},
    "yellowstone old faithful sunset": {"file": "Sunset eruption of Old Faithful (33756993516).jpg", "creator": "Yellowstone National Park (NPS)", "license": "Public domain", "license_url": ""},
    "yellowstone lake geneva storm": {"file": "François Diday, Orage sur le Léman, 1839.tif", "creator": "François Diday (1839)", "license": "Public domain", "license_url": ""},
    # BO Feb 26 sleep paralysis
    "sleep fuseli nightmare": {"file": "John Henry Fuseli - The Nightmare.JPG", "creator": "Henry Fuseli (1781), Detroit Institute of Arts", "license": "Public domain", "license_url": "",
                               "box": [0.0, 0.0, 1.0, 0.75]},          # keeps the incubus and the horse in frame
    "sleep iss crew quarters": {"nasa": "iss054e022260", "title": "View inside the crew quarters (ISS Expedition 54)", "creator": "NASA"},
    "stars crab nebula": {"nasa": "PIA03606", "title": "The Crab Nebula, remnant of the supernova of 1054 (Hubble)", "creator": "NASA, ESA, J. Hester and A. Loll (Arizona State University)"},
    "stars cassiopeia a": {"nasa": "GSFC_20171208_Archive_e002183", "title": "Cassiopeia A supernova remnant (Chandra, Hubble, Spitzer)", "creator": "NASA/CXC/SAO, NASA/STScI, NASA/JPL-Caltech"},
    "stars sn 1987a": {"nasa": "stsci-h-p1708c-m-2000x2000", "title": "Supernova 1987A (Hubble)", "creator": "NASA, ESA, R. Kirshner and M. Mutchler (STScI)"},
    "stars helix nebula": {"nasa": "PIA18164", "title": "The Helix Nebula, a dying Sun-like star (Hubble)", "creator": "NASA, ESA, STScI"},
    "stars pillars of creation": {"nasa": "GSFC_20171208_Archive_e000842", "title": "The Pillars of Creation in infrared (Hubble)", "creator": "NASA, ESA, Hubble Heritage Team (STScI/AURA)"},
    "asteroid dart didymos": {"nasa": "PIA25329", "title": "Illustration of DART approaching the Didymos system", "creator": "NASA/Johns Hopkins APL/Steve Gribben"},
    # WL Jan 17 Antarctica (picked from lf-candidates contact sheets, Dec 8)
    "antarctica icebridge aircraft over ice": {"nasa": "GSFC_20171208_Archive_e001869", "title": "Amundsen Sea (Operation IceBridge)", "creator": "NASA"},
    "antarctica ellsworth range aerial": {"nasa": "GSFC_20171208_Archive_e001603", "title": "Ellsworth Range (Operation IceBridge)", "creator": "NASA"},
    "antarctica vostok station": {"file": "Russian station Vostok.jpg", "creator": "NSF/Josh Landis", "license": "Public domain", "license_url": ""},
    "antarctica microbes microscope": {"file": "EscherichiaColi NIAID.jpg", "creator": "Rocky Mountain Laboratories, NIAID, NIH", "license": "Public domain", "license_url": "",
                                       "box": [0.0, 0.0, 1.0, 0.78]},          # keeps the microscope data bar out
    "antarctica europa ice moon": {"nasa": "PIA19048", "title": "Europa's Stunning Surface", "creator": "NASA/JPL-Caltech/SETI Institute"},
    "antarctica blood falls": {"file": "Blood Falls by Peter Rejcek.jpg", "creator": "National Science Foundation/Peter Rejcek", "license": "Public domain", "license_url": ""},
    "antarctica blood falls close": {"file": "Blood Falls aerial view 2014-11-21 04.jpg", "creator": "Peter Rejcek, NSF", "license": "Public domain", "license_url": ""},
    "antarctica taylor valley": {"file": "Taylor Valley 2015 01.jpg", "creator": "Jayne Belnap (USGS)", "license": "Public domain", "license_url": ""},
    "antarctica temperate rainforest": {"file": "Oparara Basin Native forest 3.JPG", "creator": "Borvan53", "license": "Public domain", "license_url": ""},
    "antarctica dry valleys": {"file": "Taylor Valley 2008 01.jpg", "creator": "David Haney, NSF", "license": "Public domain", "license_url": ""},
    "antarctica ice core": {"file": "CSIRO ScienceImage 521 Bubbles in Ice.jpg", "creator": "Atmospheric Research, CSIRO", "license": "CC BY 3.0", "license_url": "https://creativecommons.org/licenses/by/3.0"},
    "antarctica ice core drilling": {"file": "Ice Core Vitals (5433412179).jpg", "creator": "NASA ICE", "license": "Public domain", "license_url": ""},
    "antarctica blue ice meteorite": {"file": "Miller Range, Antarctica - Meteorite (2).jpg", "creator": "NASA, image credit: Nina Lanza", "license": "Public domain", "license_url": ""},
    "antarctica meteorite search": {"file": "Miller Range, Antarctica - Searching for meteorites (3).jpg", "creator": "NASA/Cindy Evans", "license": "Public domain", "license_url": ""},
    "antarctica alh84001": {"file": "ALH84001.jpg", "creator": "NASA", "license": "Public domain", "license_url": "", "box": [0.0, 0.22, 0.80, 0.92]},   # without the printed label and scale cube
    "antarctica thwaites glacier": {"file": "Thwaites Glacier.jpg", "creator": "NASA", "license": "Public domain", "license_url": ""},
    "antarctica mars surface": {"nasa": "PIA24937", "title": "A Picture Postcard From Curiosity's Navcams", "creator": "NASA/JPL-Caltech"},
    # BO Jan 22 "kitchen sponge" (picked from contact sheets: PD / CC0 / CC BY only)
    # WL Jan 24 undersea cables: Robert Charles Dudley's lithographs of the 1858-1866 Atlantic cable (Met Museum, CC0)
    "wl cables lost 1865": {"file": "In the Bows of the Great Eastern- The Cable Broken and Lost, Preparing to Grapple, August 2nd, 1865 MET DP801245.jpg",
                            "creator": "Robert Charles Dudley", "license": "CC0", "license_url": ""},
    "wl cables grapple deck": {"file": "Forward Deck of the Great Eastern Cleared for the First Attempt to Grapple for the Lost Cable, August 11th, 1865 MET DP801257.jpg",
                               "creator": "Robert Charles Dudley", "license": "CC0", "license_url": ""},
    "wl cables agamemnon 1858": {"file": "H.M.S. Agamemnon Laying the Atlantic Telegraph Cable in 1858- a Whale Crosses the Line MET DP801262.jpg",
                                 "creator": "Robert Charles Dudley", "license": "CC0", "license_url": ""},
    "bo sponge kitchen sponge": {"file": "Cleaning sponge.jpg", "creator": "Jiafei Slay Queen", "license": "CC0", "license_url": ""},
    "wl moon reflector cubes": {"file": "Laser Ranging Retro-Reflector, Apollo (NASM2020-00369).jpg",
                                "creator": "Smithsonian National Air and Space Museum", "license": "CC0", "license_url": ""},
    "wl moon apollo11 aldrin": {"file": "AS11-40-5949 (21660108915) (cropped).jpg",
                                "creator": "NASA / Project Apollo Archive", "license": "Public domain", "license_url": ""},
    "bo sponge pores": {"file": "Sponge-for-washing-1212612.jpg", "creator": "Robert Fotograf", "license": "CC0", "license_url": ""},
    "bo sponge colourful": {"file": "Plain blue and pink polyurethane kitchen sponges (4273918578).jpg", "creator": "Old Photo Profile",
                            "license": "CC BY 2.0", "license_url": BY["2.0"]},
    "bo sponge sink dishes": {"file": "Kitchen Sink and Dishes (55614883210).jpg", "creator": "Joshua Tree National Park (NPS)",
                              "license": "Public domain", "license_url": ""},
    "bo sponge washing apples": {"file": "Washing apples with water in a sink (15042552883).jpg", "creator": "Personal Creations",
                                 "license": "CC BY 2.0", "license_url": BY["2.0"]},
    "bo sponge washing dishes": {"file": "Woman washing dishes in kitchen.jpg", "creator": "Shixart1985", "license": "CC BY 2.0",
                                 "license_url": BY["2.0"]},
    "bo sponge microwave": {"file": "Kitchen renovation project cabinets finished microwave installed new floor painted walls and ceiling.JPG",
                            "creator": "Tomwsulcer", "license": "CC0", "license_url": "", "box": [0.0, 0.0, 0.62, 0.70]},
    "bo sponge washing machine": {"file": "Washing Machine Details - Flickr - dejankrsmanovic.jpg", "creator": "Dejan Krsmanovic",
                                  "license": "CC BY 2.0", "license_url": BY["2.0"]},
    "bo sponge acinetobacter": {"file": "Acinetobacter baumannii.JPG", "creator": "CDC / Janice Carr", "license": "Public domain",
                                "license_url": "", "box": [0.0, 0.17, 1.0, 1.0]},          # without the microscope data bar
    "bo sponge pseudomonas": {"file": "Pseudomonas.jpg", "creator": "CDC / Janice Haney Carr", "license": "Public domain", "license_url": ""},
    "bo sponge biofilm": {"file": "Mixed-culture biofilm.jpg", "creator": "Krzysztof A. Zacharski", "license": "CC BY 4.0",
                          "license_url": BY["4.0"], "box": [0.0, 0.0, 1.0, 0.89]},          # without the data bar
}

def _box(b, box):
    """Crop a pinned picture to the fractional box (x0, y0, x1, y1) before the 16:9 cover crop, e.g. to frame
    one detail of a large painting."""
    im = Image.open(io.BytesIO(b)).convert("RGB"); w, h = im.size
    x0, y0, x1, y1 = box
    out = io.BytesIO(); im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h))).save(out, "JPEG", quality=94)
    return out.getvalue()

def pinned(query):
    p = PINNED.get(query)
    if not p:
        return None
    if p.get("nasa"):                                  # NASA Image Library item (public domain)
        try:
            items = _get("https://images-api.nasa.gov/asset/" + p["nasa"]).json()["collection"]["items"]
            hrefs = [i["href"] for i in items if i["href"].lower().endswith((".jpg", ".jpeg", ".png"))]
            pick = next((h for h in hrefs if "~large" in h), None) or next((h for h in hrefs if "~orig" in h), hrefs[0])
            if p.get("box"):                               # a detail crop wants the full-size original
                pick = next((h for h in hrefs if "~orig" in h), pick)
            b = _get(pick.replace("http://", "https://"), timeout=60).content
            if _ok_image(b):
                if p.get("box"):
                    b = _box(b, p["box"])
                return b, {"source": "NASA", "title": p.get("title", p["nasa"]), "license": "Public domain",
                           "url": pick, "creator": p.get("creator", "NASA"), "box": p.get("box"),
                           "attribution": f'{p.get("title", p["nasa"])} ({p.get("creator", "NASA")}, public domain).'}
        except Exception as e:
            print("  pinned NASA failed", p["nasa"], e)
        return None
    base = "https://commons.wikimedia.org/wiki/Special:FilePath/" + requests.utils.quote(p["file"])
    # standard thumbnail widths are usually already cached at the CDN; rotate through them when rate-limited
    widths = ("3840", "2560", "2048", "1920") if p.get("box") else ("1920", "2560", "1600", "2048")
    for k in range(8):
        url = base + "?width=" + widths[k % 4]
        try:
            r = SESS.get(url, timeout=40)
        except Exception:
            time.sleep(6); continue
        if r.status_code == 429:
            time.sleep(10 + 5 * k); continue
        if r.ok and _ok_image(r.content):
            content = _box(r.content, p["box"]) if p.get("box") else r.content
            title = "File:" + p["file"]
            lic = p["license"]
            if p.get("license_url"):
                att = f'"{title}" by {p["creator"]} is licensed under {lic} ({p["license_url"]}).'
            else:
                att = f'"{title}" by {p["creator"]} ({lic}).'
            return content, {"source": "Wikimedia Commons", "title": title,
                             "license": lic, "url": url, "box": p.get("box"),
                             "creator": p["creator"], "attribution": att}
        break
    return None

def _clean(h):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]*>?", "", html.unescape(h or ""))).strip()

def repair_attribution(entry):
    """Older Wikimedia entries kept raw HTML (and were cut mid-tag) in the creator / attribution.
    Re-read the file's metadata and rebuild a clean credit line. Returns True if the entry was fixed."""
    title = entry.get("title", "")
    if not title.startswith("File:"):
        return False
    for k in range(4):
        try:
            r = SESS.get("https://commons.wikimedia.org/w/api.php", timeout=25, params={
                "action": "query", "format": "json", "titles": title, "prop": "imageinfo", "iiprop": "extmetadata"})
            if r.status_code == 429:
                time.sleep(8 + 6 * k); continue
            pg = next(iter(r.json()["query"]["pages"].values()))
            md = (pg.get("imageinfo") or [{}])[0].get("extmetadata", {})
            artist = _clean(md.get("Artist", {}).get("value")) or _clean(md.get("Credit", {}).get("value"))
            lic = _clean(md.get("LicenseShortName", {}).get("value")) or entry.get("license", "")
            url = _clean(md.get("LicenseUrl", {}).get("value"))
            if not artist:
                return False
            artist = artist[:120]
            entry["creator"], entry["license"] = artist, lic
            entry["attribution"] = (f'"{title}" by {artist} is licensed under {lic} ({url}).' if url
                                    else f'"{title}" by {artist} ({lic}).')
            return True
        except Exception:
            time.sleep(5)
    return False

def fetch_one(query, src):
    got = pinned(query)
    if got:
        return got
    if query in PINNED:          # never fall back to an unvetted search for a hand-picked beat
        print("  pinned file unavailable right now:", query, flush=True)
        return None
    for fn in ORDER.get(src, ORDER["auto"]):
        try:
            got = fn(query)
        except Exception:
            got = None
        if got:
            return got
        time.sleep(0.4)
    return None

_BAD_LIC = re.compile(r"(by-sa|by-nc|by-nd|sharealike|share-alike|noncommercial|noderiv|cc[\s-]?by[\s-](sa|nc|nd)\b|(^|[\s(-])(sa|nc|nd)[\s)\d.-])")

def lic_ok(meta):
    """PD / CC0 / CC BY only. ShareAlike, NonCommercial and NoDerivs are refused wherever an image came from
    (Openverse's commercial+modification filter lets BY-SA through), so nothing SA can reach a film."""
    txt = " ".join(str((meta or {}).get(k, "")) for k in ("license", "attribution")).lower()
    return not _BAD_LIC.search(txt)

def main():
    want = {}
    for q, src in queries():
        if q.startswith("clip:"):
            continue                       # moving footage is fetched by fetch_clips.py
        want[(q, src)] = slug(q)
    print(f"{len(want)} unique images to ensure", flush=True)
    credits = {}
    cfile = os.path.join(MEDIA, "credits.json")
    if os.path.exists(cfile):
        credits = json.load(open(cfile))
    ok = miss = 0
    for (q, src), sl in want.items():
        path = os.path.join(MEDIA, sl + ".jpg")
        pin = PINNED.get(q)
        if pin and os.path.exists(path):              # a pinned file replaces whatever an older search cached
            want_title = pin.get("title", pin["nasa"]) if pin.get("nasa") else "File:" + pin["file"]
            if (credits.get(sl) or {}).get("title") != want_title or (credits.get(sl) or {}).get("box") != pin.get("box"):
                os.remove(path)
        if os.path.exists(path) and sl in credits and not lic_ok(credits[sl]):
            print("  LICENCE REFUSED, re-fetching:", q, "|", credits[sl].get("license"), flush=True)
            os.remove(path); credits.pop(sl, None)
        if os.path.exists(path):
            ok += 1; continue
        got = fetch_one(q, src)
        if got and not lic_ok(got[1]):
            print("  LICENCE REFUSED:", q, "|", got[1].get("license"), flush=True); got = None
        if got and _save_cover(got[0], path):
            credits[sl] = {"query": q, **got[1]}
            ok += 1
            print(f"  OK  [{got[1]['source']:16s}] {q}", flush=True)
        else:
            miss += 1
            print(f"  MISS {q}  (will fall back to vector scene)", flush=True)
        time.sleep(0.3)
    for sl_, c in credits.items():                  # clean up credit lines that still carry raw HTML
        if "<" in (c.get("attribution") or "") or "<" in (c.get("creator") or ""):
            print("  credit fixed" if repair_attribution(c) else "  credit NOT fixed", c.get("title", sl_)[:70], flush=True)
            time.sleep(0.5)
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
