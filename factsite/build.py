#!/usr/bin/env python3
"""Free fact site on GitHub Pages: one page per public YouTube video, one section per brand.

The three sections never link to each other, so each brand stays on its own:
  docs/facts/   Beyond Obvious
  docs/whatif/  What If Lab
  docs/idioms/  Idiom Zoo

Each page carries the video's question as its title, the description as text, the
embedded video and VideoObject data, so Google can list it for that question.

Data: factsite/data/<brand>.json, a list of {id, title, description, published, short, slug}.
  python factsite/build.py          # rebuild the HTML from the data files
  python factsite/build.py --rss    # first add new videos from each channel's public RSS feed
The RSS step only adds a video that already has views and is not an upcoming Premiere,
so a scheduled film waits for a later run. It needs no keys.
"""
import datetime, html, json, os, re, sys, unicodedata, urllib.request
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DOCS = os.path.join(ROOT, "docs")
SITE = "https://moazgamalmohamed.github.io/beyond-obvious"

BRANDS = {
    "bo": dict(name="Beyond Obvious", dir="facts", channel="UCH8LNz5nVRSBvqgOFMT87EQ",
               heading="Science questions, answered",
               tagline="Everyday science, explained by Noodle and Pip. A new answer every day.",
               ink="#1B1F3B", bg="#FFF4E0", accent="#2EC4B6", accent2="#FFB627"),
    "wl": dict(name="What If Lab", dir="whatif", channel="UCMoavKdJxD1HZeFCSUFUuSw",
               heading="Wild what-ifs, answered with real science",
               tagline="What would really happen? Real physics, real numbers, new questions every day.",
               ink="#14123A", bg="#F3F1FF", accent="#6C4DFF", accent2="#FF4F9A"),
    "iz": dict(name="Idiom Zoo", dir="idioms", channel="UClPXTol8Qt0YEQzUdbVnhsQ",
               heading="English idioms, explained in song",
               tagline="Kiki and Bruno sing one English idiom at a time: what it means and how to use it.",
               ink="#1F3A2B", bg="#F4FBEF", accent="#2E9E5B", accent2="#FFC93C"),
}

NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015",
      "m": "http://search.yahoo.com/mrss/"}
UA = {"User-Agent": "Mozilla/5.0 (factsite builder)", "Accept-Language": "en-US,en;q=0.8"}


# ---------- text helpers ----------
def clean_title(t):
    t = re.sub(r"\s*#\w+", "", t)
    return re.sub(r"\s{2,}", " ", t).strip()


def plain_title(t):
    """Title without emoji, for <title>, slugs and data fields."""
    t = "".join(ch for ch in clean_title(t) if unicodedata.category(ch) not in ("So", "Sk", "Cs"))
    return re.sub(r"\s{2,}", " ", t).replace("‍", "").replace("️", "").strip()


def clean_description(d):
    """Paragraphs of the description: hashtag-only lines and channel boilerplate dropped."""
    keep = []
    for line in d.replace("\r", "").split("\n"):
        s = line.strip()
        if s and all(w.startswith("#") for w in s.split()):
            continue
        if re.search(r"subscribe to|new episodes every day|new one every day", s, re.I):
            continue
        keep.append(re.sub(r"(\s#\w+)+\s*$", "", line.rstrip()))
    text = re.sub(r"\n{3,}", "\n\n", "\n".join(keep)).strip()
    return [p.strip() for p in text.split("\n\n") if p.strip()]


def slugify(title):
    s = unicodedata.normalize("NFKD", plain_title(title)).encode("ascii", "ignore").decode()
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    if len(s) > 70:
        s = s[:70].rsplit("-", 1)[0]
    return s or "video"


def esc(s):
    return html.escape(s, quote=True)


# ---------- data ----------
def data_path(b):
    return os.path.join(HERE, "data", b + ".json")


def load(b):
    try:
        with open(data_path(b), encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def save(b, items):
    items.sort(key=lambda v: v["published"], reverse=True)
    with open(data_path(b), "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=1)
        f.write("\n")


def assign_slugs(items):
    used = {v["slug"] for v in items if v.get("slug")}
    for v in sorted(items, key=lambda v: v["published"]):
        if v.get("slug"):
            continue
        s = slugify(v["title"])
        if s in used:
            s = "%s-%s" % (s, re.sub(r"[^a-z0-9]", "", v["id"].lower())[:5])
        v["slug"] = s
        used.add(s)


def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def is_upcoming(vid):
    """True when the watch page says the video has not aired yet (a scheduled Premiere)."""
    try:
        page = fetch("https://www.youtube.com/watch?v=" + vid)
    except Exception:
        return False  # page blocked or rate-limited: the views check already holds Premieres back
    return '"isUpcoming":true' in page or '"upcomingEventData"' in page


def add_from_rss(b):
    items = load(b)
    have = {v["id"] for v in items}
    feed = ET.fromstring(fetch("https://www.youtube.com/feeds/videos.xml?channel_id=" + BRANDS[b]["channel"]))
    added = 0
    for e in feed.findall("a:entry", NS):
        vid = e.findtext("yt:videoId", namespaces=NS)
        if not vid or vid in have:
            continue
        stats = e.find("m:group/m:community/m:statistics", NS)
        views = int(stats.get("views", "0")) if stats is not None else 0
        if views == 0 or is_upcoming(vid):
            continue
        link = e.find("a:link", NS)
        items.append({
            "id": vid,
            "title": e.findtext("a:title", "", NS),
            "description": e.findtext("m:group/m:description", "", NS),
            "published": e.findtext("a:published", "", NS).replace("+00:00", "Z"),
            "short": link is not None and "/shorts/" in link.get("href", ""),
        })
        added += 1
    assign_slugs(items)
    save(b, items)
    print("%s: +%d from RSS (%d total)" % (BRANDS[b]["name"], added, len(items)))


# ---------- HTML ----------
CSS = """:root{--ink:%(ink)s;--bg:%(bg)s;--accent:%(accent)s;--accent2:%(accent2)s}
*{box-sizing:border-box}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:var(--ink);background:var(--bg);line-height:1.6}
header{background:var(--ink);color:#fff;padding:28px 16px;text-align:center}
header a{color:#fff;text-decoration:none}
header .brand{font-weight:800;font-size:1.5rem;letter-spacing:.3px}
header p{margin:6px 0 0;opacity:.85}
main{max-width:780px;margin:0 auto;padding:28px 16px}
h1{font-size:1.8rem;line-height:1.25;margin:0 0 18px}
h2{font-size:1.2rem;margin:36px 0 12px;border-bottom:3px solid var(--accent);padding-bottom:4px}
a{color:var(--accent);font-weight:600}
.player{margin:0 auto 22px;border-radius:14px;overflow:hidden;background:#000;box-shadow:0 6px 24px rgba(0,0,0,.18)}
.player.short{max-width:340px;aspect-ratio:9/16}
.player.film{aspect-ratio:16/9}
.player iframe{width:100%%;height:100%%;border:0;display:block}
.btns{display:flex;flex-wrap:wrap;gap:10px;margin:18px 0}
.btn{display:inline-block;padding:9px 16px;border-radius:999px;text-decoration:none;font-weight:700}
.btn.primary{background:var(--accent);color:#fff}
.btn.secondary{background:var(--accent2);color:var(--ink)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:16px;padding:0;list-style:none}
.grid li{background:#fff;border-radius:12px;overflow:hidden;box-shadow:0 2px 10px rgba(0,0,0,.08)}
.grid a{display:block;color:var(--ink);text-decoration:none}
.grid img{width:100%%;aspect-ratio:16/9;object-fit:cover;display:block;background:#ddd}
.grid span{display:block;padding:10px 12px;font-weight:600;line-height:1.35}
.grid small{display:block;padding:0 12px 10px;color:#666;font-weight:400}
.crumb{font-size:.9rem;margin-bottom:10px}
footer{max-width:780px;margin:0 auto;padding:24px 16px 40px;color:#666;font-size:.9rem}
"""


def page(b, title, desc, canonical, body, extra_head=""):
    c = BRANDS[b]
    return """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<link rel="canonical" href="%s">
<link rel="stylesheet" href="%s">
%s</head>
<body>
<header><a class="brand" href="%s">%s</a><p>%s</p></header>
<main>
%s
</main>
<footer>&copy; %d %s. Original animated videos; narration and music are AI-assisted, as noted on each video.</footer>
</body>
</html>
""" % (esc(title), esc(desc), canonical, "style.css", extra_head, "./", esc(c["name"]), esc(c["tagline"]),
       body, datetime.date.today().year, esc(c["name"]))


def video_page(b, v, items):
    c = BRANDS[b]
    base = "%s/%s/" % (SITE, c["dir"])
    title = plain_title(v["title"])
    paras = clean_description(v["description"])
    meta_desc = (paras[0] if paras else title)[:155]
    watch = ("https://www.youtube.com/shorts/" if v["short"] else "https://www.youtube.com/watch?v=") + v["id"]
    thumb = "https://i.ytimg.com/vi/%s/hqdefault.jpg" % v["id"]
    ld = {"@context": "https://schema.org", "@type": "VideoObject", "name": title,
          "description": " ".join(paras)[:500] or title, "thumbnailUrl": [thumb],
          "uploadDate": v["published"], "embedUrl": "https://www.youtube.com/embed/" + v["id"], "url": watch,
          "publisher": {"@type": "Organization", "name": c["name"]}}
    head = ('<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n'
            '<meta property="og:image" content="%s">\n<meta property="og:type" content="video.other">\n'
            '<script type="application/ld+json">%s</script>\n') % (
        esc(title), esc(meta_desc), thumb, json.dumps(ld, ensure_ascii=False).replace("</", "<\\/"))
    text = "\n".join("<p>%s</p>" % esc(p).replace("\n", "<br>\n") for p in paras)
    i = items.index(v)
    near = [x for x in items[max(0, i - 3):i + 4] if x is not v][:6]
    more = "\n".join('<li><a href="%s.html"><img loading="lazy" src="https://i.ytimg.com/vi/%s/mqdefault.jpg" alt="">'
                     '<span>%s</span></a></li>' % (x["slug"], x["id"], esc(clean_title(x["title"]))) for x in near)
    body = """<div class="crumb"><a href="./">%s</a></div>
<h1>%s</h1>
<div class="player %s"><iframe src="https://www.youtube-nocookie.com/embed/%s" title="%s" loading="lazy" referrerpolicy="strict-origin-when-cross-origin"
 allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe></div>
%s
<div class="btns"><a class="btn primary" href="%s">Watch on YouTube</a>
<a class="btn secondary" href="https://www.youtube.com/channel/%s?sub_confirmation=1">Subscribe to %s</a></div>
<h2>More from %s</h2>
<ul class="grid">
%s
</ul>""" % (esc(c["name"]), esc(clean_title(v["title"])), "short" if v["short"] else "film", v["id"], esc(title),
            text, watch, c["channel"], esc(c["name"]), esc(c["name"]), more)
    return page(b, "%s | %s" % (title, c["name"]), meta_desc, base + v["slug"] + ".html", body, head)


def index_page(b, items):
    c = BRANDS[b]
    rows = "\n".join('<li><a href="%s.html"><img loading="lazy" src="https://i.ytimg.com/vi/%s/mqdefault.jpg" alt="">'
                     '<span>%s</span><small>%s</small></a></li>' % (
                         v["slug"], v["id"], esc(clean_title(v["title"])), v["published"][:10]) for v in items)
    body = """<h1>%s</h1>
<p>Pick a question below to watch the short answer and read the facts behind it.</p>
<div class="btns"><a class="btn primary" href="https://www.youtube.com/channel/%s?sub_confirmation=1">Subscribe on YouTube</a></div>
<ul class="grid">
%s
</ul>""" % (esc(c["heading"]), c["channel"], rows)
    return page(b, "%s: %s" % (c["name"], c["heading"]), c["tagline"], "%s/%s/" % (SITE, c["dir"]), body)


def sitemap(b, items):
    base = "%s/%s/" % (SITE, BRANDS[b]["dir"])
    urls = ["<url><loc>%s</loc></url>" % base] + [
        "<url><loc>%s%s.html</loc><lastmod>%s</lastmod></url>" % (base, v["slug"], v["published"][:10]) for v in items]
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "\n".join(urls) + "\n</urlset>\n")


def build(b):
    c = BRANDS[b]
    items = load(b)
    assign_slugs(items)
    save(b, items)
    out = os.path.join(DOCS, c["dir"])
    os.makedirs(out, exist_ok=True)
    want = {"index.html", "style.css", "sitemap.xml"} | {v["slug"] + ".html" for v in items}
    for f in os.listdir(out):  # drop pages whose video left the data file
        if f not in want:
            os.remove(os.path.join(out, f))
    files = {"style.css": CSS % c, "index.html": index_page(b, items), "sitemap.xml": sitemap(b, items)}
    for v in items:
        files[v["slug"] + ".html"] = video_page(b, v, items)
    for name, text in files.items():
        with open(os.path.join(out, name), "w", encoding="utf-8") as f:
            f.write(text)
    print("%s: %d pages in docs/%s/" % (c["name"], len(items), c["dir"]))


if __name__ == "__main__":
    for b in BRANDS:
        if "--rss" in sys.argv:
            try:
                add_from_rss(b)
            except Exception as e:  # one feed failing must not stop the others
                print("%s: RSS failed (%s)" % (BRANDS[b]["name"], e))
        build(b)
