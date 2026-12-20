"""lab_kit.py - data-driven episodes for «طازة من المعمل» (FS-L, silent line).

Every episode is a SPEC dict (see lab_slate_*.py). Each spec line is
(caption, scene) where scene is built from the vocabulary below. The kit
turns the spec into an lab_engine.Episode, so the same render path,
captions, header and music mix serve the whole line.

Scene vocabulary
  cast(*items)                    free stage of emoji actors, labels, arrows
  proof(journal, year, flag, who) proof card + «بحث حقيقي» stamp
  big(num, unit, emoji, col)      one big number (counts up)
  bars(rows, unit)                bar race   rows = [(label, value, emoji, col)]
  grid(n, k, on, off)             n icons, k light up
  vs(le, ll, re, rl, win)         two sides, winner gets a crown tick
  catch(bubble, badge)            sceptic cat «الدكتورة شك» + evidence badge
  myth(emoji, claim, verdict)     claim card crossed out + red stamp
  end(tease_emoji, tease)         follow card + tomorrow's teaser
Actors:  A(emoji, x, y, size, motion, t0, **kw)
Labels:  L(text, x, y, size, col, t0, style)
Arrows:  R(x0, y0, x1, y1, t0, col)
Emoji art: Twemoji (CC BY 4.0), cached as SVG in fisabil/lab/emoji/.
"""
import functools, math, os, subprocess, json, re
import skia
from lab_engine import (W, H, HERE, rgb, paint, clamp, lin, ease, eout, back, lerp,
                        rrect, circle, poly, line, text, stamp, sticker, read_time, Episode,
                        _txt_img, PAPER, TOMATO, LEMON, MINT, GRAPE, INK, WHITE, GREY, OUT)
import lab_props as P
import lab_draw as D

RED = "#E63946"
EMOJI_DIR = os.path.join(HERE, "emoji")
TWEMOJI = "https://cdn.jsdelivr.net/gh/jdecked/twemoji@15.1.0/assets/svg/{}.svg"

# ---------------------------------------------------------------- emoji
def _cps(e):
    cps = [f"{ord(ch):x}" for ch in e]
    if "200d" not in cps:
        cps = [c for c in cps if c != "fe0f"]
    return "-".join(cps)

def emoji_svg(e):
    os.makedirs(EMOJI_DIR, exist_ok=True)
    name = _cps(e)
    path = os.path.join(EMOJI_DIR, name + ".svg")
    if not os.path.exists(path):
        subprocess.run(["curl", "-sfL", "-o", path, TWEMOJI.format(name)], check=True)
    return path

@functools.lru_cache(maxsize=256)
def emoji_img(e, px):
    dom = skia.SVGDOM.MakeFromStream(skia.Stream.MakeFromFile(emoji_svg(e)))
    pad = int(px * 0.08)
    surf = skia.Surface(px + 2 * pad, px + 2 * pad)
    c = surf.getCanvas()
    c.clear(skia.ColorTRANSPARENT)
    # soft ink drop shadow, then the art
    dom.setContainerSize(skia.Size(px, px))
    sh = skia.Paint(ImageFilter=skia.ImageFilters.DropShadowOnly(px * 0.025, px * 0.035, px * 0.012, px * 0.012,
                                                                  rgb(INK, 70)))
    c.saveLayer(None, sh); c.translate(pad, pad); dom.render(c); c.restore()
    c.save(); c.translate(pad, pad); dom.render(c); c.restore()
    return surf.makeImageSnapshot()

def emo(c, e, x, y, size, rot=0.0, a=255, sx=1.0, sy=1.0):
    """Draw one icon: a drawn prop (callable), a photo ("img:"/"cut:"), a drawn flag ("flag:jp"), or an emoji
    character/object. Face emoji and symbol tiles never render as emoji (moaz Dec 20: they look cheap);
    lab_draw replaces each with crafted art."""
    if callable(e):
        e(c, x, y, size * max(sx, sy), rot, a); return
    if isinstance(e, str) and e.startswith(("img:", "cut:")):
        photo_card(c, e, x, y, size * max(sx, sy), rot, a); return
    if isinstance(e, str) and e.startswith("flag:"):
        draw_flag(c, e[5:], x, y, size, rot, a); return
    rep = D.replacement(e)                                   # faces / symbol tiles -> drawn art
    if rep is not None:
        rep(c, x, y, size * max(sx, sy), rot, a); return
    return _emo_svg(c, e, x, y, size, rot, a, sx, sy)        # characters and objects keep their art

def _emo_svg(c, e, x, y, size, rot=0.0, a=255, sx=1.0, sy=1.0):
    px = 64 if size <= 64 else (160 if size <= 160 else (320 if size <= 320 else 640))
    img = emoji_img(e, px)
    k = size / px
    c.save(); c.translate(x, y)
    if rot: c.rotate(rot)
    c.scale(k * sx, k * sy)
    p = skia.Paint(AntiAlias=True); p.setAlphaf(a / 255.0)
    c.drawImage(img, -img.width() / 2, -img.height() / 2, skia.SamplingOptions(skia.FilterMode.kLinear), p)
    c.restore()

# ---------------------------------------------------------------- photos (real study figures, PD/CC images)
IMG_DIR = os.path.join(HERE, "img")

@functools.lru_cache(maxsize=96)
def load_img(spec):
    """spec = "img:L003/cow.jpg" or "img:L003/cow.jpg@x0,y0,x1,y1" (crop as fractions)."""
    body = spec.split(":", 1)[1]
    path, _, crop = body.partition("@")
    im = skia.Image.open(os.path.join(IMG_DIR, path))
    if crop:
        x0, y0, x1, y1 = [float(v) for v in crop.split(",")]
        w, h = im.width(), im.height()
        im = im.makeSubset(skia.IRect.MakeLTRB(int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))
        im = im.makeRasterImage()
    return im

def photo_card(c, spec, x, y, size, rot=0.0, a=255, frame=None, zoom=1.0, pan=(0.0, 0.0)):
    """A photo as a printed card (white border, ink outline, drop shadow) or a frameless cut-out.
    size = card width; height follows the image aspect. zoom/pan = Ken Burns inside the frame."""
    im = load_img(spec)
    cut = spec.startswith("cut:")
    frame = (not cut) if frame is None else frame
    w = size; h = size * im.height() / im.width()
    if h > size * 1.35: h = size * 1.35
    c.save(); c.translate(x, y)
    if rot: c.rotate(rot)
    if frame:
        b = max(10, size * 0.035)
        rrect(c, -w / 2 - b + 12, -h / 2 - b + 16, w + 2 * b, h + 2 * b, 18, INK, a * 0.85, outline=False)
        rrect(c, -w / 2 - b, -h / 2 - b, w + 2 * b, h + 2 * b, 18, WHITE, a, ow=7)
    c.save()
    if frame:
        c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 10, 10), doAntiAlias=True)
    # cover-fit, then zoom/pan
    sc = max(w / im.width(), h / im.height()) * zoom
    iw, ih = im.width() * sc, im.height() * sc
    dx = -iw / 2 + pan[0] * (iw - w) / 2
    dy = -ih / 2 + pan[1] * (ih - h) / 2
    p = skia.Paint(AntiAlias=True); p.setAlphaf(a / 255.0)
    c.drawImageRect(im, skia.Rect.MakeXYWH(dx, dy, iw, ih), skia.SamplingOptions(skia.FilterMode.kLinear), p)
    c.restore()
    c.restore()

# ---------------------------------------------------------------- drawn icons (replace emoji)
FLAGS = {  # stripes (h = horizontal, v = vertical) or special
    "jp": ("jp",), "us": ("us",), "gb": ("gb",), "au": ("au",),
    "eg": ("h", "#CE1126", "#FFFFFF", "#000000"), "de": ("h", "#000000", "#DD0000", "#FFCE00"),
    "nl": ("h", "#AE1C28", "#FFFFFF", "#21468B"), "fr": ("v", "#0055A4", "#FFFFFF", "#EF4135"),
    "it": ("v", "#009246", "#FFFFFF", "#CE2B37"), "ie": ("v", "#169B62", "#FFFFFF", "#FF883E"),
    "be": ("v", "#000000", "#FDDA24", "#EF3340"), "at": ("h", "#ED2939", "#FFFFFF", "#ED2939"),
    "es": ("h", "#AA151B", "#F1BF00", "#AA151B"), "ru": ("h", "#FFFFFF", "#0039A6", "#D52B1E"),
    "ch": ("ch",), "se": ("se",), "dk": ("dk",), "ca": ("ca",), "cn": ("cn",), "za": ("za",),
    "in": ("h", "#FF9933", "#FFFFFF", "#138808"), "hu": ("h", "#CE2939", "#FFFFFF", "#477050"),
    "pl": ("h", "#FFFFFF", "#DC143C"), "no": ("no",), "fi": ("fi",), "br": ("br",), "kr": ("kr",),
    "nz": ("au",), "sa": ("h", "#006C35", "#006C35"), "il": None,
}

def draw_flag(c, code, x, y, size, rot=0.0, a=255):
    w, h = size, size * 0.66
    c.save(); c.translate(x, y)
    if rot: c.rotate(rot)
    rrect(c, -w / 2 + 6, -h / 2 + 8, w, h, 10, INK, a * 0.6, outline=False)
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 10, 10), True)
    f = FLAGS.get(code) or ("h", "#DDDDDD")
    kind = f[0]
    R_ = lambda x0, y0, ww, hh, col: c.drawRect(skia.Rect.MakeXYWH(x0, y0, ww, hh), paint(col, a))
    if kind in ("h", "v"):
        cols = f[1:]; n = len(cols)
        for i, col in enumerate(cols):
            if kind == "h": R_(-w / 2, -h / 2 + i * h / n, w, h / n + 1, col)
            else: R_(-w / 2 + i * w / n, -h / 2, w / n + 1, h, col)
    elif kind == "jp":
        R_(-w / 2, -h / 2, w, h, "#FFFFFF"); c.drawCircle(0, 0, h * 0.3, paint("#BC002D", a))
    elif kind == "us":
        for i in range(13): R_(-w / 2, -h / 2 + i * h / 13, w, h / 13 + 1, "#B22234" if i % 2 == 0 else "#FFFFFF")
        R_(-w / 2, -h / 2, w * 0.42, h * 7 / 13, "#3C3B6E")
        for r in range(4):
            for q in range(5): c.drawCircle(-w / 2 + w * 0.05 + q * w * 0.08, -h / 2 + h * 0.07 + r * h * 0.12, w * 0.012, paint("#FFFFFF", a))
    elif kind in ("gb", "au"):
        bw = w if kind == "gb" else w * 0.5; bh = h if kind == "gb" else h * 0.5
        R_(-w / 2, -h / 2, w, h, "#012169")
        x0, y0 = -w / 2, -h / 2
        for (p0, p1) in (((x0, y0), (x0 + bw, y0 + bh)), ((x0 + bw, y0), (x0, y0 + bh))):
            line(c, *p0, *p1, "#FFFFFF", bh * 0.2, a); line(c, *p0, *p1, "#C8102E", bh * 0.07, a)
        R_(x0 + bw / 2 - bw * 0.1, y0, bw * 0.2, bh, "#FFFFFF"); R_(x0, y0 + bh / 2 - bh * 0.17, bw, bh * 0.34, "#FFFFFF")
        R_(x0 + bw / 2 - bw * 0.06, y0, bw * 0.12, bh, "#C8102E"); R_(x0, y0 + bh / 2 - bh * 0.1, bw, bh * 0.2, "#C8102E")
        if kind == "au":
            for (sx_, sy_) in ((0.75, 0.25), (0.62, 0.55), (0.88, 0.45), (0.75, 0.82), (0.25, 0.78)):
                c.drawCircle(-w / 2 + sx_ * w, -h / 2 + sy_ * h, h * 0.055, paint("#FFFFFF", a))
    elif kind == "ch":
        R_(-w / 2, -h / 2, w, h, "#DA291C"); R_(-h * 0.08, -h * 0.3, h * 0.16, h * 0.6, "#FFFFFF"); R_(-h * 0.3, -h * 0.08, h * 0.6, h * 0.16, "#FFFFFF")
    elif kind in ("se", "dk", "no", "fi"):
        bg, cr, cr2 = {"se": ("#006AA7", "#FECC00", None), "dk": ("#C8102E", "#FFFFFF", None),
                       "no": ("#BA0C2F", "#FFFFFF", "#00205B"), "fi": ("#FFFFFF", "#002F6C", None)}[kind]
        R_(-w / 2, -h / 2, w, h, bg); vx = -w / 2 + w * 0.36
        R_(vx - h * 0.1, -h / 2, h * 0.2, h, cr); R_(-w / 2, -h * 0.1, w, h * 0.2, cr)
        if cr2: R_(vx - h * 0.05, -h / 2, h * 0.1, h, cr2); R_(-w / 2, -h * 0.05, w, h * 0.1, cr2)
    elif kind == "ca":
        R_(-w / 2, -h / 2, w, h, "#FFFFFF"); R_(-w / 2, -h / 2, w * 0.25, h, "#D52B1E"); R_(w / 4, -h / 2, w * 0.25, h, "#D52B1E")
        c.drawCircle(0, 0, h * 0.2, paint("#D52B1E", a))
    elif kind == "cn":
        R_(-w / 2, -h / 2, w, h, "#EE1C25"); c.drawCircle(-w * 0.33, -h * 0.25, h * 0.12, paint("#FFFF00", a))
    elif kind == "za":
        R_(-w / 2, -h / 2, w, h / 2, "#E03C31"); R_(-w / 2, 0, w, h / 2, "#001489")
        poly(c, [(-w / 2, -h / 2), (0, 0), (-w / 2, h / 2)], "#007749", a, outline=False)
        R_(-w / 2, -h * 0.08, w, h * 0.16, "#007749")
    elif kind == "br":
        R_(-w / 2, -h / 2, w, h, "#009739"); poly(c, [(-w * 0.42, 0), (0, -h * 0.4), (w * 0.42, 0), (0, h * 0.4)], "#FEDD00", a, outline=False)
        c.drawCircle(0, 0, h * 0.2, paint("#012169", a))
    elif kind == "kr":
        R_(-w / 2, -h / 2, w, h, "#FFFFFF"); c.drawCircle(0, 0, h * 0.25, paint("#CD2E3A", a))
    c.restore()
    rrect(c, -w / 2, -h / 2, w, h, 10, WHITE, 0, ow=6)
    c.restore()

def crown(c, x, y, size, rot=0.0, a=255):
    s = size / 150
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    poly(c, [(-62, 40), (-70, -40), (-32, -5), (0, -55), (32, -5), (70, -40), (62, 40)], LEMON, a)
    for px in (-70, 0, 70): circle(c, px, -45 if px else -60, 11, TOMATO, a, ow=5)
    c.restore()

def flask(c, x, y, size, rot=0.0, a=255):
    s = size / 140
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    poly(c, [(-18, -60), (18, -60), (18, -15), (52, 55), (-52, 55), (-18, -15)], WHITE, a)
    poly(c, [(-30, 15), (30, 15), (46, 50), (-46, 50)], MINT, a, outline=False)
    for (bx, by, br) in ((-8, 30, 7), (12, 22, 5), (0, 5, 4)): circle(c, bx, by, br, WHITE, a, outline=False)
    rrect(c, -26, -70, 52, 16, 6, INK, a, outline=False)
    c.restore()

def page_icon(c, x, y, size, rot=0.0, a=255):
    s = size / 120
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    poly(c, [(-40, -52), (22, -52), (42, -32), (42, 52), (-40, 52)], WHITE, a, ow=6)
    for i in range(4): line(c, -24, -20 + i * 18, 26, -20 + i * 18, GREY, 7, a)
    c.restore()

# ---------------------------------------------------------------- actors
def A(e, x, y, size=260, motion="pop", t0=0.0, **kw):
    return dict(kind="emoji", e=e, x=x, y=y, size=size, motion=motion, t0=t0, **kw)

def L(s, x, y, size=64, col=INK, t0=0.0, style="pill", **kw):
    return dict(kind="label", s=s, x=x, y=y, size=size, col=col, t0=t0, style=style, **kw)

def R(x0, y0, x1, y1, t0=0.0, col=INK, **kw):
    return dict(kind="arrow", p=(x0, y0, x1, y1), t0=t0, col=col, **kw)

def motion(m, u, d, it):
    """-> dx, dy, scale, rot, sx, sy, alpha for local time u since t0."""
    k = back(lin(u, 0, 0.4))
    dx = dy = rot = 0.0
    sx = sy = 1.0
    a = 255
    if m == "still":
        k = 1.0
    elif m == "bounce":
        dy = -abs(math.sin(u * 5.5)) * it.get("amp", 60)
        sq = 1 + 0.08 * math.cos(u * 11)
        sx, sy = sq, 2 - sq
    elif m == "wobble":
        rot = math.sin(u * 6) * it.get("amp", 10)
    elif m == "shake":
        dx = math.sin(u * 47) * it.get("amp", 10) * (0.4 + 0.6 * abs(math.sin(u * 3)))
    elif m == "float":
        dy = math.sin(u * 2.4) * it.get("amp", 22)
        rot = math.sin(u * 1.7) * 4
    elif m == "spin":
        rot = u * it.get("speed", 140)
    elif m == "pulse":
        k *= 1 + 0.09 * max(0, math.sin(u * 7)) ** 3
    elif m == "grow":
        k = lerp(it.get("k0", 0.35), it.get("k1", 1.3), ease(lin(u, 0, it.get("dur", max(1.0, d - 0.5)))))
    elif m in ("slide_l", "slide_r"):
        s = -1 if m == "slide_l" else 1
        x = eout(lin(u, 0, 0.55))
        dx, k = s * (1 - x) * 900, 1.0
        rot = s * (1 - x) * 25
    elif m == "drop":
        x = lin(u, 0, 0.45)
        dy = -(1 - x * x) * 1300 if x < 1 else 0
        k = 1.0
        if 0.45 <= u < 0.75:
            sq = math.sin((u - 0.45) / 0.3 * math.pi) * 0.25
            sx, sy = 1 + sq, 1 - sq
    elif m in ("run", "run_hop"):
        x1, y1 = it.get("to", (it["x"], it["y"]))
        x = ease(lin(u, 0, it.get("dur", max(1.0, d - 0.6))))
        dx, dy, k = (x1 - it["x"]) * x, (y1 - it["y"]) * x, 1.0
        if m == "run_hop":
            dy -= abs(math.sin(u * 9)) * 26
        if it.get("face"): sx = -1.0 if (x1 < it["x"]) == (it.get("face") == "r") else 1.0
    elif m == "orbit":
        r = it.get("r", 220)
        ang = u * it.get("speed", 1.6) + it.get("phase", 0)
        dx, dy, k = math.cos(ang) * r, math.sin(ang) * r * it.get("flat", 0.45), 1.0
    elif m == "flip":
        sx = 1.0 if int(u / 0.7) % 2 == 0 else -1.0
    elif m == "jelly":
        sq = 1 + 0.1 * math.sin(u * 8)
        sx, sy = sq, 2 - sq
    elif m == "fade":
        k, a = 1.0, int(255 * clamp(u / 0.4))
    elif m == "zoom":
        k = lerp(3.0, 1.0, eout(lin(u, 0, 0.35)))
        a = int(255 * clamp(u / 0.15))
    elif m == "fall_off":
        x = lin(u, it.get("at", 1.2), it.get("at", 1.2) + 0.7)
        dy, rot = x * x * 1500, x * 80
    if "out" in it and u > it["out"]:
        k *= 1 - eout(lin(u, it["out"], it["out"] + 0.25))
    if it.get("flipx"): sx = -sx
    return dx, dy, k, rot, sx, sy, a

def draw_item(c, it, t, d):
    if callable(it) and not isinstance(it, dict):   # a nested Scene (e.g. grid inside cast)
        it(c, t, d); return
    u = t - it.get("t0", 0.0)
    if u < 0: return
    if it["kind"] == "emoji":
        dx, dy, k, rot, sx, sy, a = motion(it["motion"], u, d, it)
        if k <= 0.001: return
        emo(c, it["e"], it["x"] + dx, it["y"] + dy, it["size"] * k, rot + it.get("rot", 0), a, sx, sy)
    elif it["kind"] == "label":
        label(c, it, u)
    elif it["kind"] == "arrow":
        arrow(c, *it["p"], u, it["col"], it.get("w", 14))
    elif it["kind"] == "fn":
        it["fn"](c, u, d)

def label(c, it, u):
    k = back(lin(u, 0, 0.35))
    if "out" in it and u > it["out"]:
        k *= 1 - eout(lin(u, it["out"], it["out"] + 0.25))
    if k <= 0.001: return
    s, size, col, style = it["s"], it["size"], it["col"], it["style"]
    c.save(); c.translate(it["x"], it["y"]); c.rotate(it.get("rot", -2)); c.scale(k, k)
    if style == "pill":
        img = _txt_img(s, size, WHITE, "Black", 0, WHITE, it.get("maxw", 900))
        bw, bh = img.width() + 50, img.height() + 16
        rrect(c, -bw / 2 + 7, -bh / 2 + 9, bw, bh, bh / 2 if bh < 140 else 40, INK, outline=False)
        rrect(c, -bw / 2, -bh / 2, bw, bh, bh / 2 if bh < 140 else 40, col, ow=6)
        c.drawImage(img, -img.width() / 2, -img.height() / 2 + 4)
    elif style == "card":
        img = _txt_img(s, size, INK, "Black", 0, WHITE, it.get("maxw", 760))
        bw, bh = img.width() + 60, img.height() + 34
        rrect(c, -bw / 2 + 8, -bh / 2 + 10, bw, bh, 26, INK, outline=False)
        rrect(c, -bw / 2, -bh / 2, bw, bh, 26, WHITE, ow=6)
        c.drawRect(skia.Rect.MakeXYWH(-bw / 2 + 4, -bh / 2 + 4, 18, bh - 8), paint(col))
        c.drawImage(img, -img.width() / 2 + 8, -img.height() / 2 + 4)
    elif style == "big":
        text(c, s, 0, 0, size, col, "Black", stroke=max(6, size // 12), scol=INK)
    else:  # plain
        text(c, s, 0, 0, size, col, it.get("weight", "Black"), maxw=it.get("maxw", 0))
    c.restore()

def arrow(c, x0, y0, x1, y1, u, col=INK, w=14):
    x = eout(lin(u, 0, 0.4))
    if x <= 0: return
    xe, ye = lerp(x0, x1, x), lerp(y0, y1, x)
    line(c, x0, y0, xe, ye, INK, w + 10)
    line(c, x0, y0, xe, ye, col, w)
    ang = math.atan2(ye - y0, xe - x0)
    hl = 46
    pts = [(xe + math.cos(ang) * 10, ye + math.sin(ang) * 10),
           (xe - hl * math.cos(ang - 0.5), ye - hl * math.sin(ang - 0.5)),
           (xe - hl * math.cos(ang + 0.5), ye - hl * math.sin(ang + 0.5))]
    poly(c, pts, col, ow=6)

def FN(fn, t0=0.0):
    """Custom drawing hook: fn(c, u, d)."""
    return dict(kind="fn", fn=fn, t0=t0)

# ---------------------------------------------------------------- arabic digits
_AD = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")
_LD = str.maketrans("٠١٢٣٤٥٦٧٨٩٫", "0123456789.")
def ar(n): return str(n).translate(_AD)

# ---------------------------------------------------------------- scenes
class Scene:
    floor = 3.4
    def __init__(self, items=(), floor=None):
        self.items = list(items)
        if floor: self.floor = floor
    def __call__(self, c, t, d):
        self.draw(c, t, d)
        for it in self.items:
            draw_item(c, it, t, d)
    def draw(self, c, t, d): pass
    def plus(self, *items):
        self.items += items
        return self

def cast(*items, floor=None):
    return Scene(items, floor)

def stage_disc(c, x, y, r, col, a=255):
    circle(c, x, y, r, col, a, ow=8)

class proof(Scene):
    """Proof card: journal + year + flag + who, then the «بحث حقيقي» stamp."""
    floor = 4.2
    def __init__(self, journal, year, flag, who, items=(), stamp_txt="بحث حقيقي", note=None):
        super().__init__(items)
        self.j, self.y, self.f, self.who, self.st, self.note = journal, year, flag, who, stamp_txt, note
    def draw(self, c, t, d):
        k = back(lin(t, 0, 0.45))
        c.save(); c.translate(W / 2, 830); c.rotate(-3 + 3 * k); c.scale(k, k)
        rrect(c, -400 + 14, -430 + 18, 800, 860, 36, INK, outline=False)
        rrect(c, -400, -430, 800, 860, 36, WHITE, ow=9)
        # fake page lines
        for i in range(6):
            c.drawRoundRect(skia.Rect.MakeXYWH(-330, 215 + i * 34, 660 - (i % 3) * 120, 16), 8, 8, paint(GREY))
        emo(c, page_icon, -280, -330, 120)
        text(c, self.j, 40, -210, 58 if len(self.j) < 22 else 46, INK, "Black", maxw=640)
        if self.y:
            rrect(c, -150, -110, 300, 96, 48, LEMON, ow=6)
            text(c, ar(self.y), 0, -62, 64, INK, "Black")
        flags = self.f if isinstance(self.f, (list, tuple)) else [self.f]
        for i, f in enumerate(flags):
            emo(c, f, -270, 70 + i * 120 - (len(flags) - 1) * 60, 120)
        text(c, self.who, 60, 80, 48, INK, "ExtraBold", maxw=470)
        if self.note:
            text(c, self.note, 0, 360, 40, GRAPE, "Bold", maxw=700)
        c.restore()
        stamp(c, self.st, 760, 1250, t, 0.9, col=MINT, size=78, rot=-11)

class big(Scene):
    """One big number that counts up, with an emoji and a unit."""
    floor = 3.6
    def __init__(self, num, unit="", emoji=None, col=TOMATO, items=(), y=820, sub=None, count=True):
        super().__init__(items)
        self.num, self.unit, self.e, self.col, self.y, self.sub, self.count = num, unit, emoji, col, y, sub, count
    def draw(self, c, t, d):
        s = str(self.num)
        lat = s.translate(_LD)
        shown = s
        m = re.fullmatch(r"[\d.,]+", lat)
        if self.count and m and "," not in lat:
            v = float(lat)
            x = eout(lin(t, 0.1, 1.2))
            dec = len(lat.split(".")[1]) if "." in lat else 0
            shown = ar(f"{v * x:.{dec}f}")
        k = back(lin(t, 0, 0.4))
        c.save(); c.translate(W / 2, self.y); c.scale(k, k)
        circle(c, 0, 0, 330, self.col, ow=10)
        circle(c, 0, 0, 290, WHITE, 70, outline=False)
        text(c, shown, 0, -10, 230 if len(shown) <= 3 else (170 if len(shown) <= 5 else 120), WHITE, "Black",
             stroke=14, scol=INK)
        if self.unit:
            text(c, self.unit, 0, 190, 64, WHITE, "Black", stroke=8, scol=INK, maxw=520)
        c.restore()
        if self.e:
            sticker(c, t, 0.5, W / 2 + 300, self.y - 280, lambda cc: emo(cc, self.e, 0, 0, 220, rot=12))
        if self.sub:
            label(c, dict(s=self.sub, x=W / 2, y=self.y + 430, size=58, col=INK, style="card"), t - 1.0)

class bars(Scene):
    """Bar race: rows = [(label, value, emoji, col)], tallest = full height."""
    floor = 3.8
    def __init__(self, rows, unit="", items=(), top=380, bottom=1330, fmt=None):
        super().__init__(items)
        self.rows, self.unit, self.top, self.bottom, self.fmt = rows, unit, top, bottom, fmt
    def draw(self, c, t, d):
        n = len(self.rows)
        vmax = max(r[1] for r in self.rows)
        bw = min(260, 820 // n - 40)
        gap = (W - n * bw) / (n + 1)
        base = self.bottom
        line(c, 60, base, W - 60, base, INK, 10)
        for i, (lab, v, e, col) in enumerate(self.rows):
            x = W - (gap + i * (bw + gap)) - bw   # right-to-left order
            g = eout(lin(t, 0.2 + i * 0.35, 1.2 + i * 0.35))
            hgt = (base - self.top - 260) * (v / vmax) * g
            if hgt > 2:
                rrect(c, x, base - hgt, bw, hgt, 20, col, ow=8)
            val = v * g
            whole = all(float(r[1]).is_integer() for r in self.rows)
            vs = self.fmt(val) if self.fmt else ar(f"{val:.0f}" if (vmax >= 20 or whole) else f"{val:.1f}")
            text(c, vs + self.unit, x + bw / 2, base - hgt - 70, 72, INK, "Black", stroke=6, scol=WHITE)
            if e: emo(c, e, x + bw / 2, base - hgt - 175, 130)
            text(c, lab, x + bw / 2, base + 60, 48, INK, "ExtraBold", maxw=bw + 60)

class grid(Scene):
    """n icons in a grid; the first k light up one by one."""
    floor = 3.8
    def __init__(self, n, k, on, off=None, cols=10, items=(), top=360, size=None, fill_time=1.6):
        super().__init__(items)
        self.n, self.k, self.on, self.off, self.cols, self.top = n, k, on, off, cols, top
        self.size, self.ft = size, fill_time
    def draw(self, c, t, d):
        cols = self.cols
        rows = math.ceil(self.n / cols)
        cell = self.size or min(96, 940 // cols)
        x0 = (W - cols * cell) / 2 + cell / 2
        for i in range(self.n):
            r, q = divmod(i, cols)
            x, y = W - (x0 + q * cell), self.top + r * cell + cell / 2   # fill right-to-left
            appear = back(lin(t, i * 0.004, i * 0.004 + 0.25))
            lit = i < self.k and t > 0.4 + self.ft * (i / max(1, self.k))
            e = self.on if lit else (self.off or self.on)
            a = 255 if (lit or self.off) else 70
            kk = appear * (1.12 if lit and t < 0.4 + self.ft * (i / max(1, self.k)) + 0.15 else 1.0)
            if kk > 0.01:
                if callable(e): e(c, x, y, cell * 0.86 * kk, a)
                else: emo(c, e, x, y, cell * 0.86 * kk, a=a)

class vs(Scene):
    floor = 3.8
    def __init__(self, le, ll, re_, rl, win="r", items=(), y=820):
        super().__init__(items)
        self.le, self.ll, self.re, self.rl, self.win, self.y = le, ll, re_, rl, win, y
    def draw(self, c, t, d):
        y = self.y
        # right-to-left: the first item sits on the RIGHT ("l" = first item, kept for spec readability)
        for side, e, lab, x, t0 in (("l", self.le, self.ll, 790, 0.0), ("r", self.re, self.rl, 290, 0.35)):
            k = back(lin(t, t0, t0 + 0.4))
            if k <= 0: continue
            c.save(); c.translate(x, y); c.scale(k, k)
            col = MINT if self.win == side else (WHITE if self.win else LEMON)
            rrect(c, -220, -250, 440, 500, 40, col, ow=8)
            emo(c, e, 0, -60, 250)
            text(c, lab, 0, 160, 50, INK, "Black", maxw=400)
            c.restore()
        sticker(c, t, 0.7, W / 2, y, lambda cc: (circle(cc, 0, 0, 80, TOMATO, ow=8),
                                                   text(cc, "ضد", 0, 4, 60, WHITE, "Black")))
        if self.win:
            x = 790 if self.win == "l" else 290
            sticker(c, t, 1.5, x + 150, y - 260, lambda cc: crown(cc, 0, 0, 150, rot=18))

BADGE = {"متأكد": MINT, "بداية مبشرة": LEMON, "لسه بدري": GRAPE, "إشاعة": RED, "اتسحب": RED}
BADGE_TXT = {"متأكد": INK, "بداية مبشرة": INK, "لسه بدري": WHITE, "إشاعة": WHITE, "اتسحب": WHITE}

class catch(Scene):
    """The honest limit: sceptic cat asks, badge slams."""
    floor = 4.4
    def __init__(self, bubble="طب ده متأكد؟", badge="بداية مبشرة", items=(), ask_emoji="🧐"):
        super().__init__(items)
        self.b, self.badge = bubble, badge
    def draw(self, c, t, d):
        k = back(lin(t, 0, 0.4))
        tilt = math.sin(t * 2.2) * 4
        c.save(); c.translate(300, 1020); c.scale(k, k); c.translate(-300, -1020)
        P.cat(c, 300, 1020, 1.45, blink=(int(t * 10) % 31 == 0), tilt=tilt)
        c.restore()
        P.bubble(c, self.b, 650, 560, t, 0.4, w=max(420, 46 * len(self.b)))
        stamp(c, self.badge, 720, 1180, t, 1.3, col=BADGE[self.badge], size=82, rot=-8,
              tcol=BADGE_TXT[self.badge])

class myth(Scene):
    """Claim card -> big red cross -> verdict stamp."""
    floor = 4.0
    def __init__(self, emoji, claim, verdict="إشاعة", items=()):
        super().__init__(items)
        self.e, self.claim, self.v = emoji, claim, verdict
    def draw(self, c, t, d):
        k = back(lin(t, 0, 0.4))
        c.save(); c.translate(W / 2, 820); c.rotate(3); c.scale(k, k)
        rrect(c, -380 + 12, -380 + 16, 760, 760, 40, INK, outline=False)
        rrect(c, -380, -380, 760, 760, 40, WHITE, ow=9)
        emo(c, self.e, 0, -90, 330)
        text(c, self.claim, 0, 230, 60, INK, "Black", maxw=660)
        c.restore()
        x = eout(lin(t, 0.8, 1.2))
        if x > 0:
            for sgn in (1, -1):
                line(c, W / 2 - 330 * sgn, 820 - 330, lerp(W / 2 - 330 * sgn, W / 2 + 330 * sgn, x),
                     lerp(490, 1150, x), INK, 58)
                line(c, W / 2 - 330 * sgn, 820 - 330, lerp(W / 2 - 330 * sgn, W / 2 + 330 * sgn, x),
                     lerp(490, 1150, x), RED, 40)
        stamp(c, self.v, W / 2 + 60, 1260, t, 1.4, col=RED, size=110, rot=-12)

class end(Scene):
    """Follow nudge + tomorrow's open loop."""
    floor = 4.8
    def __init__(self, tease_emoji="🔬", tease="", lead=TOMATO, items=()):
        super().__init__(items)
        self.te, self.tease, self.lead = tease_emoji, tease, lead
    def draw(self, c, t, d):
        sticker(c, t, 0.0, W / 2, 470, lambda cc: (rrect(cc, -330, -95, 660, 190, 95, self.lead, ow=9),
                                                     text(cc, "تابعنا", 0, 6, 110, WHITE, "Black",
                                                          stroke=8, scol=INK)))
        sticker(c, t, 0.35, W / 2, 660, lambda cc: text(cc, "كل يوم بحث حقيقي طازة", 0, 0, 62, INK, "Black"))
        flask(c, 190, 470 - 30 * abs(math.sin(t * 3)), 140, rot=-14)
        if self.tease:
            def card(cc):
                rrect(cc, -440 + 12, -300 + 14, 880, 600, 40, INK, outline=False)
                rrect(cc, -440, -300, 880, 600, 40, WHITE, ow=9)
                rrect(cc, -170, -350, 340, 96, 48, LEMON, ow=7)
                text(cc, "بكرة", 0, -302, 58, INK, "Black")
                emo(cc, self.te, 0, -70, 260, rot=math.sin(t * 3) * 8)
                text(cc, self.tease, 0, 170, 60, INK, "Black", maxw=780)
            sticker(c, t, 0.9, W / 2, 1180, card)

# ---------------------------------------------------------------- spec -> Episode
THEMES = {
    "sat": ("مصر بالعلم", LEMON, "Sneaky_Snitch.mp3"),
    "sun": ("جسمك", TOMATO, "Life_of_Riley.mp3"),
    "mon": ("الحيوانات", MINT, "Monkeys_Spinning_Monkeys.mp3"),
    "tue": ("حياتك اليومية", TOMATO, "Fluffing_a_Duck.mp3"),
    "wed": ("الفضا والمستقبل", GRAPE, "Wallpaper.mp3"),
    "thu": ("إشاعة ولا حقيقة؟", RED, "Investigations.mp3"),
    "fri": ("أغرب بحث", GRAPE, "Quirky_Dog.mp3"),
}
MUSIC_DIR = os.path.join(os.path.dirname(HERE), "music")
MUSIC_LEN = {}

def music_len(path):
    if path not in MUSIC_LEN:
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                             capture_output=True, text=True).stdout.strip()
        MUSIC_LEN[path] = float(out or 120)
    return MUSIC_LEN[path]

def build(spec, tease=None):
    """spec: dict(code, date, day, lines=[(caption, scene)], ...). tease = (emoji, text) of tomorrow."""
    theme, lead, track = THEMES[spec["day"]]
    lines, scenes = [], []
    for i, (cap, sc) in enumerate(spec["lines"]):
        floor = getattr(sc, "floor", 3.4)
        d = max(floor, read_time(cap) if cap else 0)
        lines.append((cap, round(d, 2)))
        scenes.append(sc if i else (lambda s: (lambda c, t, d: s(c, t + 0.9, d)))(sc))
    te, tt = tease or ("🔬", "")
    lines.append((None, end.floor))
    scenes.append(end(te, tt, lead))
    music = os.path.join(MUSIC_DIR, spec.get("music", track))
    ep = Episode(lines, scenes, {"code": spec["code"], "theme": theme, "lead": lead, "music": music,
                                 "cap_y": {0: 400, **spec.get("cap_y", {})}})
    ln = music_len(music)
    ep.meta["music_start"] = spec.get("music_start", min(max(0.0, ln - ep.total - 2), (spec["n"] * 7.3) % 40))
    return ep

# ---------------------------------------------------------------- drawn props (FN helpers)
SAND, SAND2, NILE = "#F2C46D", "#D99A3E", "#3FA9F5"

def pyramid(x, y, s=1.0, t0=0.0, motion="pop"):
    def fn(c, u, d):
        k = 1.0 if motion == "still" else back(lin(u, 0, 0.4))
        c.save(); c.translate(x, y); c.scale(s * k, s * k)
        poly(c, [(-200, 0), (0, -220), (0, 0)], SAND, ow=8)
        poly(c, [(0, -220), (200, 0), (0, 0)], SAND2, ow=8)
        for i in range(1, 5):
            yy = -44 * i
            line(c, -200 + 40 * i, yy, 200 - 40 * i, yy, INK, 3, a=60)
        c.restore()
    return FN(fn, t0)

def river(y, t0=0.0, h=150, col=NILE, dry=None):
    """Wavy river band across the screen; dry=(t_start, t_end) fades it into sand."""
    def fn(c, u, d):
        x = eout(lin(u, 0, 0.7))
        a = 255
        if dry: a = int(255 * (1 - ease(lin(u, dry[0], dry[1]))))
        path = skia.Path()
        path.moveTo(-20, y)
        for xx in range(-20, int(W * x) + 40, 40):
            path.lineTo(xx, y + math.sin(xx / 90 + u * 2) * 18)
        for xx in range(int(W * x) + 40, -60, -40):
            path.lineTo(xx, y + h + math.sin(xx / 90 + u * 2 + 1) * 18)
        path.close()
        c.drawPath(path, paint(SAND, 255))
        c.drawPath(path, paint(col, a))
        c.drawPath(path, paint(INK, max(a, 90), stroke=7))
    return FN(fn, t0)

def ground(y, col=SAND, t0=0.0):
    def fn(c, u, d):
        rrect(c, -40, y, W + 80, H - y + 40, 0, col, ow=8)
    return FN(fn, t0)

def swatch(x, y, r, col, t0=0.0, glow=True):
    def fn(c, u, d):
        k = back(lin(u, 0, 0.4))
        if glow:
            for i in range(5, 0, -1):
                c.drawCircle(x, y, r * k * (1 + i * 0.12), paint(col, 30))
        circle(c, x, y, r * k, col, ow=9)
    return FN(fn, t0)

def meter(x, y, w, frac, col=TOMATO, t0=0.0, label_txt=None):
    def fn(c, u, d):
        g = eout(lin(u, 0, 1.0)) * frac
        rrect(c, x - w / 2, y - 40, w, 80, 40, WHITE, ow=7)
        if g > 0.02: rrect(c, x - w / 2, y - 40, w * g, 80, 40, col, ow=7)
        if label_txt: text(c, label_txt, x, y + 90, 54, INK, "Black")
    return FN(fn, t0)

def E(S, date, day, lines, title, pin, src, badge, tease, **kw):
    """Append one episode spec. lines = [(caption, scene)], src = (citation, url),
    tease = (emoji, short teaser shown on the PREVIOUS day's endcard)."""
    hook = kw.pop("hook", lines[0][0] if lines else "")
    S.append(dict(date=date, day=day, lines=lines, title=title, pin=pin, src=src, badge=badge,
                  tease=tease, hook=hook, **kw))

def pyr_icon(c, x, y, size, a=255):
    s = size / 440
    c.save(); c.translate(x, y + size * 0.25); c.scale(s, s)
    poly(c, [(-200, 0), (0, -220), (0, 0)], SAND, a, ow=14)
    poly(c, [(0, -220), (200, 0), (0, 0)], SAND2, a, ow=14)
    c.restore()

class photo(Scene):
    """Hero photo of the real study (Ken Burns), with optional Arabic annotations/arrows on top."""
    floor = 3.6
    def __init__(self, spec, credit="", items=(), y=880, w=900, z=(1.0, 1.12), pan=((0, 0), (0, 0)), rot=-2):
        super().__init__(items)
        self.spec, self.credit, self.y, self.w, self.z, self.pan, self.rot = spec, credit, y, w, z, pan, rot
    def draw(self, c, t, d):
        k = back(lin(t, 0, 0.45))
        u = ease(lin(t, 0, max(d, 0.1)))
        z = lerp(self.z[0], self.z[1], u)
        pn = (lerp(self.pan[0][0], self.pan[1][0], u), lerp(self.pan[0][1], self.pan[1][1], u))
        c.save(); c.translate(W / 2, self.y); c.scale(k, k)
        photo_card(c, self.spec, 0, 0, self.w, self.rot * (1 - 0.6 * u), zoom=z, pan=pn)
        c.restore()
        if self.credit and k > 0.9:
            im = load_img(self.spec); h = min(self.w * im.height() / im.width(), self.w * 1.35)
            text(c, self.credit, W / 2, self.y + h / 2 + 62, 30, INK, "Bold", maxw=900)

