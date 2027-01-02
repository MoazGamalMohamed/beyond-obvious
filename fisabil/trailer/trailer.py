"""trailer.py CLOCK.json SOUND.wav OUT.mp4 [--at t1,t2 : stills only] [--part A:B : silent frames A to B-1]
The trailer of the channel: one deep voice over real moments of our own courses, films and shorts.
CLOCK.json comes from clock.py: {"dur", "lines": {id: {"s", "e", "w": [[start, end] of every word], "show": [words on the screen]}}}.
The picture is wide (1920 x 872) with a bar above and a taller bar below, where the captions stand, so that nothing covers the picture.
The courses come from courses.json: a new course is one more entry there and one more spoken name in script.txt."""
import json
import math
import os
import re
import subprocess
import sys

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FPS, W, H = 30, 1920, 1080
TOP, PH = 60, 872                                         # the picture stands between y = 60 and y = 932
STUDIO, SAMPLES, CUT = os.environ.get("STUDIO", "/mnt/project-files/studio"), os.environ.get("SAMPLES", "/mnt/project-files/samples"), os.environ.get("CUT", "/tmp/cut")
WORK = os.environ.get("WORK", "/tmp/v5")
RUQ, ALX, ALM = (os.path.join(HERE, p) for p in ("fonts/ArefRuqaa-Bold.ttf", "../assets/fonts/Tajawal-ExtraBold.ttf", "../assets/fonts/Tajawal-Bold.ttf"))
GOLD, CREAM, CYAN, DARK = (255, 205, 104), (250, 240, 218), (120, 220, 232), (5, 11, 15)
FR, EX, PA, DE, FI = SAMPLES + "/fs_frontier/%s_full.mp4", STUDIO + "/fisabil_experiments/%s/%s_video.mp4", STUDIO + "/fisabil_papers/%s/%s_video.mp4", SAMPLES + "/fs_detective/%s_full_film.mp4", SAMPLES + "/fs_films_msa/%s.mp4"
ex, pa = lambda n: EX % (n, n), lambda n: PA % (n, n)
COURSES = json.load(open(os.path.join(HERE, "courses.json"), encoding="utf-8"))["courses"]
MEMO, FONT = {}, {}


def memo(k, f):
    if k not in MEMO:
        if len(MEMO) > 260:
            MEMO.clear()
        MEMO[k] = f()
    return MEMO[k]


def font(p, s):
    return FONT.setdefault((p, s), ImageFont.truetype(p, s, layout_engine=ImageFont.Layout.RAQM))


seg = lambda x, a, b: max(0., min(1., (x - a) / (b - a)))
ease = lambda x: x * x * (3 - 2 * x)
out3 = lambda x: 1 - (1 - x) ** 3
rtl = lambda s: {"direction": "rtl", "language": "ar"} if re.search("[\u0600-\u06ff]", s) else {"direction": "ltr"}


# ---------- pictures from our own films ----------
class Clip:
    """a piece of a film: crop = (x, y, width) as shares of its picture; the height follows from the shape of the wide picture"""
    OW, OH = 2112, 960

    def __init__(s, path, t0, crop=(0, .1, 1), speed=1., zoom=(1., 1.05), at=(.5, .5), full=False, tone=1.):
        s.path = path if path.startswith("/") else (WORK + "/" + path if path.startswith("calc/") else STUDIO + "/" + path)
        s.t0, s.crop, s.speed, s.zoom, s.at, s.full, s.tone, s.p, s.i, s.last = t0, crop, speed, zoom, at, full, tone, None, -1, None
        if full:
            s.OW, s.OH = 2112, 1188

    def size(s):
        k = "size" + s.path
        if k not in MEMO:
            MEMO[k] = tuple(int(v) for v in subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", s.path], capture_output=True, text=True, check=True).stdout.strip().split(",")[:2])
        return MEMO[k]

    def open(s, i):
        w, h = s.size()
        cw = s.crop[2] * w
        ch = cw * s.OH / s.OW
        x, y = s.crop[0] * w, s.crop[1] * h
        assert x + cw <= w + 1 and y + ch <= h + 1, (s.path, s.crop, (y + ch) / h)
        f = f"setpts=PTS/{s.speed},fps={FPS},crop={cw:.0f}:{ch:.0f}:{x:.0f}:{y:.0f},scale={s.OW}:{s.OH}:flags=lanczos"
        s.close()
        s.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{s.t0 + i * s.speed / FPS:.4f}", "-i", s.path, "-an", "-vf", f, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        s.i = i - 1

    def close(s):
        if s.p:
            s.p.stdout.close()
            s.p.kill()
            s.p.wait()
            s.p = None

    def raw(s, i):
        if i == s.i and s.last is not None:
            return s.last
        if s.p is None or i < s.i or i > s.i + 40:
            s.open(i)
        n = s.OW * s.OH * 3
        while s.i < i:
            b = s.p.stdout.read(n)
            if len(b) < n:
                assert s.last is not None, ("no picture", s.path, s.t0, i)
                break                                     # the film ends: its last picture stays
            s.last = Image.frombytes("RGB", (s.OW, s.OH), b)
            s.i += 1
        s.i = i
        return s.last

    def frame(s, lt, dur):
        im = s.raw(int(round(lt * FPS)))
        h = H if s.full else PH
        z = s.zoom[0] + (s.zoom[1] - s.zoom[0]) * seg(lt, 0, dur)
        w1 = s.OW / 1.1 * 1.1 / z
        h1 = w1 * h / W
        x0, y0 = (s.OW - w1) * s.at[0], (s.OH - h1) * s.at[1]
        im = im.transform((W, h), Image.AFFINE, (w1 / W, 0, x0, 0, h1 / h, y0), Image.BICUBIC)
        return grade(im, s.tone)


def grade(im, tone=1.):
    """one look for everything: a little contrast, a little less colour, darker corners"""
    from PIL import ImageEnhance
    im = ImageEnhance.Color(im).enhance(.93)
    lut = memo(("lut", tone), lambda: [int(255 * min(1, max(0, tone * ((v / 255) + .055 * math.sin(2 * math.pi * (v / 255 - .5)) * 1.)))) for v in range(256)] * 3)
    return ImageChops.multiply(im.point(lut), memo(("vig", im.size), lambda: vignette(im.size)))


def vignette(sz):
    w, h = sz
    yy, xx = np.mgrid[0:h, 0:w]
    r = np.hypot((xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2))
    v = 1 - .42 * np.clip((r - .62) / .75, 0, 1) ** 1.6
    return Image.fromarray((v * 255).astype(np.uint8)).convert("RGB")


# ---------- letters ----------
def golden(s, size, path=RUQ, c=((255, 238, 192), (226, 160, 66)), glow=1., pad=90):
    """letters in gold: bright above, deeper below, with a soft light behind them"""
    f = font(path, size)
    b = f.getbbox(s, **rtl(s))
    w, h = b[2] - b[0] + 2 * pad, b[3] - b[1] + 2 * pad
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).text((pad - b[0], pad - b[1]), s, font=f, fill=255, **rtl(s))
    y = np.clip((np.arange(h) - pad) / max(1, h - 2 * pad), 0, 1)[:, None, None]
    col = (np.array(c[0]) * (1 - y) + np.array(c[1]) * y) * np.ones((1, w, 1))
    im = Image.fromarray(col.astype(np.uint8)).convert("RGBA")
    im.putalpha(m)
    base = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    sh = m.filter(ImageFilter.GaussianBlur(size * .07)).point(lambda v: int(min(255, v * 1.5) * .85))
    base.paste((3, 6, 9, 255), (0, 0), sh)
    if glow:
        g = m.filter(ImageFilter.GaussianBlur(size * .16)).point(lambda v: int(v * .42 * glow))
        o = Image.new("RGBA", (w, h), (*c[1], 0))
        o.putalpha(g)
        base.alpha_composite(o)
    base.alpha_composite(im)
    return base


def put(im, o, cx, cy, k=1., al=1., anchor="m"):
    """o on im: centred on cx (or its right edge there, anchor "r"), scaled by k"""
    if al <= 0 or k <= .01:
        return
    if abs(k - 1) > .0015:
        o = o.resize((max(1, round(o.width * k)), max(1, round(o.height * k))), Image.BICUBIC)
    if al < 1:
        o = o.copy()
        o.putalpha(o.getchannel("A").point(lambda v: int(v * al)))
    x, y = int(round(cx - (o.width / 2 if anchor == "m" else o.width))), int(round(cy - o.height / 2))
    im.alpha_composite(o, (max(0, x), max(0, y)), (max(0, -x), max(0, -y)))


def shade(h, k=.72, a=.42):
    """the lower part of the picture gets darker under a name"""
    y = np.clip((np.arange(h) / h - a) / (1 - a), 0, 1)[:, None] ** 1.4 * np.ones((1, W))
    o = Image.new("RGBA", (W, h), (*DARK, 0))
    o.putalpha(Image.fromarray((y * 255 * k).astype(np.uint8)))
    return o


def nameplate(im, s, lt, dur, size=132):
    """the name of a show or of a course: below on the right, drawn from right to left, beside a golden line"""
    a = ease(seg(lt, .05, .35))
    o = memo(("shade", im.height), lambda: shade(im.height))
    if a < 1:
        o = Image.blend(Image.new("RGBA", o.size, (*DARK, 0)), o, a)
    im.alpha_composite(o)
    t = memo(("name", s, size), lambda: golden(s, size, pad=60))
    q = out3(seg(lt, .12, .62))
    y = im.height - 140
    if q > 0:
        w = int(t.width * q)
        c = t.crop((t.width - w, 0, t.width, t.height))
        if q < 1:                                         # a soft edge while it is drawn
            e = np.clip(np.arange(w) / 120, 0, 1)[None, :] * np.ones((t.height, 1))
            c.putalpha(ImageChops.multiply(c.getchannel("A"), Image.fromarray((e * 255).astype(np.uint8))))
        put(im, c, W - 118 + 60 - 8 * seg(lt, 0, dur), y, 1, 1, "r")
    d = ImageDraw.Draw(im)
    g = out3(seg(lt, .0, .4)) * 62
    d.rectangle((W - 100, y - g + 6, W - 93, y + g + 6), fill=(*GOLD, 255))


def small(im, s, x, y, size=30, a=1., col=CREAM, anchor="rm", path=ALM):
    o = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(o).text((x, y), s, font=font(path, size), fill=(*col, int(255 * a)), anchor=anchor, stroke_width=3, stroke_fill=(*DARK, int(170 * a)), **rtl(s))
    im.alpha_composite(o)


# ---------- scenes drawn here ----------
def dust(t, h=PH, n=150, seed=3, clear=()):
    """dark room, a little warm light, slow grains of dust; none in the boxes `clear`, where letters stand (a grain beside an Arabic letter looks like one of its dots)"""
    r = memo(("dust", seed), lambda: np.random.default_rng(seed).random((n, 5)))
    im = memo(("room", h), lambda: room(h)).copy()
    d = ImageDraw.Draw(im, "RGBA")
    for a, b, c, e, f in r:
        x, y = (a * W + 40 * t * (.3 + c) * (1 if e > .5 else -1)) % W, (b * h - 16 * t * (.3 + c)) % h
        if any(x0 < x < x1 and y0 < y < y1 for x0, y0, x1, y1 in clear):
            continue
        q = 1 + 2.2 * c * c
        d.ellipse((x - q, y - q, x + q, y + q), fill=(255, 214, 150, int(30 + 90 * f * (.6 + .4 * math.sin(2 * t + 9 * f)))))
    return im


def room(h):
    yy, xx = np.mgrid[0:h, 0:W]
    r = np.hypot((xx - W / 2) / (W * .46), (yy - h / 2) / (h * .55))
    g = np.exp(-r ** 2 * 1.3)[..., None]
    a = np.array(DARK) + g * np.array((30, 26, 20))
    a += np.random.default_rng(1).uniform(-.6, .6, a.shape)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")


def title(t, lt, dur, s="كيف عرفنا؟", size=300):
    """the question of the channel"""
    im = dust(t, clear=[(330, 170, W - 330, PH - 150)])
    o = memo(("title", s), lambda: golden(s, size, glow=1.5, pad=150))
    q = seg(lt, 0, .28)
    k = 1.16 - .16 * out3(q) + .035 * seg(lt, .28, dur + .6)
    if q < 1:
        b = memo(("tb", int(q * 7)), lambda: o.filter(ImageFilter.GaussianBlur(18 * (1 - int(q * 7) / 7))))
        put(im, b, W / 2, PH / 2 - 6, k, .25 + .75 * q)
    else:
        put(im, o, W / 2, PH / 2 - 6, k)
    return im


def wave(t, lt, dur, t_hit):
    """the real signal of 14 September 2015 (LIGO Hanford, as published; gwosc.org), drawn while it sounds; t_hit = when the two holes meet"""
    g = memo("gw", lambda: json.load(open(os.path.join(HERE, "gw.json"))))
    im = dust(t, seed=5, clear=[(900, 20, W, 160)])
    h = memo("gwh", lambda: np.convolve(np.asarray(g["h"], float), np.hanning(21) / np.hanning(21).sum(), "same"))
    n = len(h)
    pk = int(np.argmax(np.abs(h)))
    u = seg(lt, 0, t_hit) * pk / n if lt < t_hit else min(1., pk / n + (lt - t_hit) * 1.1)
    m = max(2, int(u * n))
    s = 2
    o = Image.new("RGB", (W * s // 2, PH * s // 2), (0, 0, 0))
    x = 130 + (W - 260) * np.arange(m) / n
    y = PH / 2 - 20 - h[:m] / np.abs(h).max() * 255
    p = [(a * s / 2, b * s / 2) for a, b in zip(x, y)]
    d = ImageDraw.Draw(o)
    d.line(p, fill=(150, 232, 240), width=6, joint="curve")
    e = p[-1]
    glow = o.filter(ImageFilter.GaussianBlur(16))
    o = ImageChops.add(o, glow.point(lambda v: min(255, int(v * 2.0))))
    if u < 1:
        q = Image.new("RGB", o.size, (0, 0, 0))
        ImageDraw.Draw(q).ellipse((e[0] - 13, e[1] - 13, e[0] + 13, e[1] + 13), fill=(255, 246, 220))
        o = ImageChops.add(o, ImageChops.add(q, q.filter(ImageFilter.GaussianBlur(20)).point(lambda v: min(255, v * 3))))
    im = ImageChops.add(im.convert("RGB"), o.resize((W, PH), Image.BICUBIC) if o.size != (W, PH) else o).convert("RGBA")
    a = ease(seg(lt, .15, .5))
    small(im, "الإشارة الحقيقية كما سجلها مرصد ليغو، 14 سبتمبر 2015", W - 70, 62, 36, a, GOLD)
    small(im, "أبطأناها ورفعنا طبقتها كي تسمعها الأذن", W - 70, 116, 30, a * .9)
    return im


def formula(s, size, col):
    """a formula as its own transparent picture (mathtext, Computer Modern)"""
    import io
    import matplotlib
    matplotlib.use("Agg")
    from matplotlib import mathtext
    from matplotlib.font_manager import FontProperties
    matplotlib.rcParams["mathtext.fontset"] = "cm"
    b = io.BytesIO()
    mathtext.math_to_image(s, b, prop=FontProperties(size=size), dpi=100, format="png")
    a = 255 - np.asarray(Image.open(b).convert("L"), int)
    im = np.zeros(a.shape + (4,), np.uint8)
    im[..., :3], im[..., 3] = col, a
    return Image.fromarray(im)


def equation(t, lt, dur, cues, bg):
    """Schroedinger's equation, and what it says"""
    im = Image.blend(bg.frame(lt, dur), Image.new("RGB", (W, PH), DARK), .72).convert("RGBA")
    P = [(r"$i\hbar\,\frac{\partial\psi}{\partial t}$", CYAN, 560, 0), (r"$=$", CREAM, 905, 0), (r"$\hat{H}\,\psi$", GOLD, 1240, 0)]
    for i, (s, c, x, _) in enumerate(P):
        o = memo(("eq", i), lambda: formula(s, 150, c))
        q = ease(seg(lt, .0 + .10 * i, .35 + .10 * i))
        put(im, o, x, 330 + 14 * (1 - q), 1, q)
    for i, (x, w, c, s) in enumerate(((560, 420, CYAN, "كيف تتغير الحالة مع الزمن"), (1240, 330, GOLD, "طاقة النظام"))):
        q = out3(seg(lt, cues[i], cues[i] + .4))
        if q <= 0:
            continue
        d = ImageDraw.Draw(im)
        y = 490
        d.line([(x - w / 2 * q, y), (x + w / 2 * q, y)], fill=(*c, 255), width=5)
        d.line([(x, y), (x, y + 46 * q)], fill=(*c, 255), width=5)
        o = memo(("eqt", i), lambda: golden(s, 82, c=((255, 250, 235), c), glow=.6, pad=50))
        put(im, o, x, 606, 1, seg(lt, cues[i] + .1, cues[i] + .4))
    return im


# name, pieces: (folder of pictures, 24 a second; first picture; crop x, y, width, height as shares), colour of the paper behind a piece that is wider than the card
SHORTS = [("بروتون وإلكترون", [("pe", 50, (.055, .22, .27, .55)), ("pe", 50, (.675, .22, .27, .55))], None), ("فيزياء الخطر", [("k1", 0, (.285, .03, .50, .92))], (24, 24, 30)),
          ("شوف بعينك", [("w4", 4, (.10, .575, .85, .42))], None), ("ألغاز", [("q1", 8, (.30, .28, .38, .37))], None),
          ("طازة من المعمل", [("l2", 30, (.0, .13, 1., .62))], (252, 246, 232)), ("كيف تبني؟", [("b2", 6, (.16, .0, .68, .66))], None)]


def shorts(t, lt, dur, on):
    """six shows of Shorts, one card after another, from right to left"""
    im = dust(t, seed=8, clear=[(0, 100, W, 800)])
    n = len(SHORTS)
    cw, ch, gap = 286, 500, 24
    x0 = W / 2 + (n * cw + (n - 1) * gap) / 2 - cw / 2
    for i, (name, P, paper) in enumerate(SHORTS):
        q = out3(seg(lt, on[i], on[i] + .30))
        if q <= 0:
            continue
        k = int((lt - on[i]) * 24)
        p = memo(("sh", i, k), lambda: pieces(P, k, cw, ch, paper))
        o = memo(("shc", i, k), lambda: framed(p, name))
        put(im, o, x0 - i * (cw + gap), PH / 2 - 6 + 120 * (1 - q) * (1 if i % 2 else -1), 1, q)
    return im


def pieces(P, k, w, h, paper):
    """one picture of a card: its pieces one above the other"""
    o = Image.new("RGB", (w, h), paper or DARK)
    hh = h // len(P)
    for j, (d, f0, c) in enumerate(P):
        fs = memo(("dir", d), lambda: sorted(os.listdir(os.path.join(CUT, d))))
        im = Image.open(os.path.join(CUT, d, fs[min(len(fs) - 1, f0 + k)])).convert("RGB")
        im = im.crop((int(c[0] * im.width), int(c[1] * im.height), int((c[0] + c[2]) * im.width), int((c[1] + c[3]) * im.height)))
        z = w / im.width if paper else max(w / im.width, hh / im.height)
        im = im.resize((max(w, round(im.width * z)), max(1, round(im.height * z))), Image.LANCZOS)
        x, y = (im.width - w) // 2, (im.height - hh) // 2
        im = im.crop((x, y, x + w, y + hh)) if y >= 0 else im
        o.paste(im, (0, j * hh + max(0, -y)))
        if j:
            ImageDraw.Draw(o).rectangle((0, j * hh - 2, w, j * hh + 2), fill=DARK)
    return o


def framed(p, name, r=22):
    w, h = p.size
    size = 60
    while font(RUQ, size).getlength(name, **rtl(name)) > w + 14:
        size -= 1
    o = Image.new("RGBA", (w + 40, h + 150), (0, 0, 0, 0))
    s = Image.new("RGBA", o.size, (0, 0, 0, 0))
    ImageDraw.Draw(s).rounded_rectangle((20, 26, 20 + w, 26 + h), r, fill=(0, 0, 0, 190))
    o.alpha_composite(s.filter(ImageFilter.GaussianBlur(11)))
    m = Image.new("L", (w * 2, h * 2), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, 2 * w - 1, 2 * h - 1), 2 * r, fill=255)
    o.paste(p, (20, 20), m.resize((w, h), Image.LANCZOS))
    ImageDraw.Draw(o).rounded_rectangle((20, 20, 20 + w, 20 + h), r, outline=(*GOLD, 210), width=3)
    ImageDraw.Draw(o).text((20 + w / 2, h + 78), name, font=font(RUQ, size), fill=(*CREAM, 255), anchor="mm", **rtl(name))
    return o


def grid(t, lt, dur, t_open):
    """all the courses, and an open card for the next one; the arrangement follows from their number"""
    im = dust(t, seed=8, clear=[(150, 30, W - 150, PH - 30)])
    n = len(COURSES) + 1
    rows = 1 if n <= 3 else 2
    cols = math.ceil(n / rows)
    gx, gy = 34, 34
    cw = min(540, (W - 200 - gx * (cols - 1)) / cols)
    ch = min(352., (PH - 90 - gy * (rows - 1)) / rows, cw * .66)
    cw, ch = int(cw), int(ch)
    for i in range(n):
        r, c = divmod(i, cols)
        m = min(cols, n - r * cols)                       # cards in this row
        x = W / 2 + (m * cw + (m - 1) * gx) / 2 - cw / 2 - c * (cw + gx)
        y = PH / 2 + (r - (rows - 1) / 2) * (ch + gy)
        if i < n - 1:
            q = out3(seg(lt, .05 + .09 * i, .45 + .09 * i))
            o = memo(("card", i, cw, ch), lambda: card(i, cw, ch))
            put(im, o, x, y + 70 * (1 - q), .9 + .1 * q, q)
        else:
            q = out3(seg(lt, t_open, t_open + .45))
            o = memo(("open", cw, ch), lambda: opencard(cw, ch))
            put(im, o, x, y, .8 + .2 * q, q * (.86 + .14 * math.sin(5 * (lt - t_open))))
    return im


def card(i, w, h, r=20):
    c = COURSES[i]
    k = Clip(c["clip"], c["t0"], tuple(c["crop"]), tone=c.get("tone", 1.) * 1.1)
    p = k.frame(c.get("still", 1.9), 9)
    k.close()
    s = max(w / p.width, h / p.height)
    p = p.resize((int(p.width * s) + 1, int(p.height * s) + 1), Image.LANCZOS)
    x = int((p.width - w) * c.get("cx", .5))
    p = p.crop((x, (p.height - h) // 2, x + w, (p.height - h) // 2 + h)).convert("RGBA")
    y = np.clip((np.arange(h) / h - .35) / .65, 0, 1)[:, None] * np.ones((1, w)) * 225
    d = Image.new("RGBA", (w, h), (*DARK, 0))
    d.putalpha(Image.fromarray(y.astype(np.uint8)))
    p.alpha_composite(d)
    z = 66
    while font(RUQ, z).getlength(c["name"], **rtl(c["name"])) > w - 60:
        z -= 2
    t = golden(c["name"], z, glow=.5, pad=40)
    put(p, t, w / 2, h - 62)
    m = Image.new("L", (w * 2, h * 2), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, 2 * w - 1, 2 * h - 1), 2 * r, fill=255)
    o = Image.new("RGBA", (w + 60, h + 60), (0, 0, 0, 0))
    ImageDraw.Draw(o).rounded_rectangle((30, 38, 30 + w, 38 + h), r, fill=(0, 0, 0, 180))
    o = o.filter(ImageFilter.GaussianBlur(12))
    o.paste(p, (30, 30), m.resize((w, h), Image.LANCZOS))
    ImageDraw.Draw(o).rounded_rectangle((30, 30, 30 + w, 30 + h), r, outline=(*GOLD, 200), width=3)
    return o


def opencard(w, h, r=20):
    o = Image.new("RGBA", (w + 60, h + 60), (0, 0, 0, 0))
    d = ImageDraw.Draw(o)
    d.rounded_rectangle((30, 30, 30 + w, 30 + h), r, fill=(255, 205, 104, 20))
    per = []                                              # a dashed golden line round an empty card
    for a in range(0, 2000):
        u = a / 2000 * 2 * (w + h)
        per.append((30 + u, 30) if u < w else (30 + w, 30 + u - w) if u < w + h else (30 + 2 * w + h - u, 30 + h) if u < 2 * w + h else (30, 30 + 2 * (w + h) - u))
    st = 2000 * 30 / (2 * (w + h))
    for j in range(int(2000 / st)):
        if j % 2 == 0:
            d.line(per[int(j * st):int((j + 1) * st)], fill=(*GOLD, 255), width=5)
    cx, cy, L = 30 + w / 2, 30 + h / 2, 52
    g = Image.new("RGBA", o.size, (0, 0, 0, 0))
    q = ImageDraw.Draw(g)
    for b in ((cx - L, cy - 7, cx + L, cy + 7), (cx - 7, cy - L, cx + 7, cy + L)):
        q.rounded_rectangle(b, 7, fill=(*GOLD, 255))
    o.alpha_composite(g.filter(ImageFilter.GaussianBlur(16)))
    o.alpha_composite(g)
    return o


def mark(sz):
    """the channel's atom"""
    s = 3
    im = Image.new("RGBA", (sz * s, sz * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = sz * s / 2
    for a, col in ((100, (74, 220, 214)), (-14, (255, 196, 77)), (48, (255, 196, 77))):
        r = math.radians(a)
        p = [(c + sz * s * (.46 * math.cos(u) * math.cos(r) - .18 * math.sin(u) * math.sin(r)), c + sz * s * (.46 * math.cos(u) * math.sin(r) + .18 * math.sin(u) * math.cos(r))) for u in (i * math.pi / 90 for i in range(182))]
        d.line(p, fill=(*col, 255), width=int(sz * s * .032), joint="curve")
        e, q = p[0], sz * s * .042
        d.ellipse((e[0] - q, e[1] - q, e[0] + q, e[1] + q), fill=(*col, 255))
    q = sz * s * .085
    d.ellipse((c - q, c - q, c + q, c + q), fill=(255, 246, 222, 255))
    return im.resize((sz, sz), Image.LANCZOS)


def pill():
    s = "اشترك"
    f = font(ALX, 62)
    w, h = int(f.getlength(s, **rtl(s))) + 200, 128
    im = Image.new("RGBA", (w + 60, h + 70), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((30, 40, 30 + w, 40 + h), h // 2, fill=(0, 0, 0, 150))
    im = im.filter(ImageFilter.GaussianBlur(10))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((30, 28, 30 + w, 28 + h), h // 2, fill=(214, 34, 34, 255))
    d.text((30 + w - 62, 28 + h / 2 - 2), s, font=f, fill=(255, 255, 255, 255), anchor="rm", **rtl(s))
    b = Image.new("RGBA", (400, 400), (0, 0, 0, 0))       # a bell
    q = ImageDraw.Draw(b)
    q.pieslice((90, 60, 310, 280), 180, 360, fill=(255, 255, 255, 255))
    q.polygon([(90, 168), (310, 168), (322, 262), (352, 300), (48, 300), (78, 262)], fill=(255, 255, 255, 255))
    q.ellipse((180, 30, 220, 80), fill=(255, 255, 255, 255))
    q.pieslice((155, 285, 245, 365), 0, 180, fill=(255, 255, 255, 255))
    b = b.resize((70, 70), Image.LANCZOS)
    im.alpha_composite(b, (30 + 50, int(28 + h / 2 - 37)))
    return im


def endcard(t, lt, bg, on):
    """full picture: the ring of the black hole on the left (room for the next video), the name of the channel on the right. on = when each of the three words of the name is said"""
    im = bg.frame(lt, 9).convert("RGBA")
    im.alpha_composite(memo("esh", side))
    X = 1392
    q = out3(seg(lt, .0, .5))
    put(im, memo("mk", lambda: mark(190)), X, 208, .6 + .4 * q, q)
    ws = memo("nm", lambda: [golden(s, 218, glow=1.1, pad=70) for s in ("في", "سبيل", "العلم")])
    sp = -84
    x = X + (sum(o.width for o in ws) + 2 * sp) / 2
    for i, o in enumerate(ws):
        k = out3(seg(lt, on[i] - .06, on[i] + .30))
        put(im, o, x - o.width / 2, 455 + 26 * (1 - k), 1 + .10 * (1 - k), k)
        x -= o.width + sp
    a = on[2] + .75
    k = ease(seg(lt, a, a + .35))
    put(im, memo("tg", lambda: golden("كيف عرفنا؟", 92, c=((255, 255, 250), (236, 226, 204)), glow=.3, pad=40)), X, 660 + 20 * (1 - k), 1, k)
    k = out3(seg(lt, a + .35, a + .7))
    press = 1 - .05 * math.sin(math.pi * seg(lt, a + 1.3, a + 1.6))
    put(im, memo("pill", pill), X, 812, (.7 + .3 * k) * press, k)
    k = ease(seg(lt, a + .8, a + 1.1))
    if k > 0:
        small(im, "fisabilalilm.com", X, 940, 40, k, CREAM, "mm")
    return im


def side():
    a = np.clip((np.arange(W) - 700) / 460, 0, 1)[None, :] ** 1.1 * np.ones((H, 1)) * 232
    o = Image.new("RGBA", (W, H), (*DARK, 0))
    o.putalpha(Image.fromarray(a.astype(np.uint8)))
    return o


# ---------- captions ----------
KEY = {1: [6, 7], 2: [1], 3: [1], 4: [3], 6: [2, 6, 7], 7: [1, 2, 4], 8: [2, 4], 9: [3, 4], 10: [2, 3, 5, 6, 8, 9], 11: [2], 12: [3, 5, 7], 18: [2, 5], 19: [0], 20: [1]}      # words in gold
SILENT = {13, 14, 15, 16, 17, 21}                      # the picture itself shows these words


def phrases(C):
    out = []
    for i, l in C["lines"].items():
        i = int(i)
        if i in SILENT:
            continue
        cur = []
        for k, w in enumerate(l["show"]):
            cur.append((w, *l["w"][k], k in KEY.get(i, [])))
            if k == len(l["show"]) - 1 or w[-1] == ":" or (w[-1] in "،.؟" and len(cur) > 3):
                if [x[0] for x in cur] != ["كيف", "عرفنا؟"]:          # the title itself shows this question
                    out.append(cur)
                cur = []
    for a, b in zip(out, out[1:] + [None]):
        a.append(min(a[-1][2] + .55, b[0][1] - .15) if b else a[-1][2] + .55)
    return out


def caption(ws, t):
    """the whole phrase; a word is pale until it is said"""
    im = Image.new("RGBA", (W, H - TOP - PH), (0, 0, 0, 0))
    f, gap = font(ALM, 68), 20
    wd = [f.getlength(w[0], **rtl(w[0])) for w in ws]
    x = (W + sum(wd) + gap * (len(ws) - 1)) / 2
    d = ImageDraw.Draw(im)
    for w, z in zip(ws, wd):
        q = ease(seg(t, w[1] - .10, w[1] + .06))
        c = GOLD if w[3] else (255, 255, 255)
        d.text((x, im.height / 2 - 4), w[0], font=f, fill=tuple(int(118 + (v - 118) * q) if not w[3] else int(v * (.52 + .48 * q)) for v in c) + (255,), anchor="rm", **rtl(w[0]))
        x -= z + gap
    return im


# ---------- the order of everything ----------
def build(C):
    """[(from, to, picture(t, lt, dur)), ...]; names = [(from, to, text, size)]"""
    L = {int(k): v for k, v in C["lines"].items()}
    s, e, w = (lambda i: L[i]["s"]), (lambda i: L[i]["e"]), (lambda i, k: L[i]["w"][k][0])
    S, N = [], []

    def clip(a, b, *p, **k):
        c = Clip(*p, **k)
        S.append((a, b, lambda t, lt, d, c=c: c.frame(lt, d).convert("RGBA")))

    wh, hit = FR % "whisper", C["hit"]                    # hit = the moment of the collision in the sound
    # the two black holes, then their sound
    a0, a1 = 0., s(2) - .18
    clip(a0, a1, wh, 13.15 - (a1 - a0) * 1.12, (.085, .205, .83), speed=1.12, zoom=(1.0, 1.04))
    clip(a1, C["chirp"] - .10, wh, 13.55, (.085, .205, .83), speed=1.0, zoom=(1.04, 1.10))
    S.append((C["chirp"] - .10, hit + .62, lambda t, lt, d: wave(t, lt, d, hit - C["chirp"] + .10)))
    clip(hit + .62, s(4) - .12, wh, 146.1, (.115, .25, .77), zoom=(1.0, 1.07))
    clip(s(4) - .12, s(5) - .10, "quantum_course/L08/L08_video.mp4", 11.3, (.06, .065, .85), zoom=(1., 1.06))
    clip(s(5) - .10, w(5, 1) - .06, "quantum_course/L01/L01_video.mp4", 28.8, (.0, .0, .91), zoom=(1.02, 1.08))
    S.append((w(5, 1) - .06, s(6) - .14, lambda t, lt, d: title(t, lt, d)))
    # experiments
    b = w(6, 4) - .08
    clip(s(6) - .14, b, ex("X01"), 99.5, (.06, .15, .92), speed=1.0, zoom=(1.0, 1.06))
    clip(b, s(7) - .12, ex("X01"), 121.3, (.08, .115, .88), speed=1.25, zoom=(1.0, 1.05))
    N.append((b + .05, s(7) - .12, "ماذا قال الجهاز؟", 140))
    # papers
    b = w(7, 3) - .08
    clip(s(7) - .12, b, pa("E19"), 28.5, (.0, .05, 1.), zoom=(1.0, 1.10), at=(.15, .25))
    clip(b, s(8) - .12, pa("E19"), 112.7, (.02, .03, .96), speed=1.0, zoom=(1.0, 1.05))
    N.append((b + .05, s(8) - .12, "ورقة واحدة", 150))
    # cases
    b, c, d = w(8, 1) - .05, w(8, 3) - .05, w(8, 4) - .02
    clip(s(8) - .12, b, DE % "case25_carrington", 0., (.0, .0, 1.), zoom=(1.0, 1.05))
    clip(b, c, DE % "case14_snow", .1, (.0, .0, .95), zoom=(1.0, 1.05))
    clip(c, d, DE % "case21_albiruni", 52.2, (.0, .0, 1.), zoom=(1.0, 1.06))
    clip(d, s(9) - .12, DE % "case14_snow", 47.95, (.12, .01, .88), zoom=(1.0, 1.05))
    N.append((c, s(9) - .12, "ملفات يقظان", 150))
    # the impossible
    b, c = w(9, 1) - .04, w(9, 3) - .25
    clip(s(9) - .12, b, FR % "runaway_electron", 3.95, (.02, .135, .96), zoom=(1.0, 1.04))
    clip(b, c, FR % "touched_sun", 105., (.10, .215, .80), zoom=(1.0, 1.05))
    clip(c, s(10) - .12, wh, 171.0, (.07, .135, .88), speed=1.1, zoom=(1.0, 1.05))
    N.append((c + .1, s(10) - .12, "كان مستحيلًا", 150))
    # Ziad and Burghi
    b, c = w(10, 4) - .06, w(10, 7) - .10
    clip(s(10) - .12, b, FI % "film3_fullHD_v2", 572.25, (.05, .03, .90), zoom=(1.0, 1.05))
    clip(b, c, FI % "film1_fullHD_v2", 560.6, (.0, .175, .76), zoom=(1.0, 1.05))
    clip(c, s(11) - .12, FI % "film3_fullHD_v2", 205.3, (.0, .0, .965), zoom=(1.0, 1.06))
    N.append((b, s(11) - .12, "أفلام زياد وبرغي", 140))
    # every day
    d = s(12) - .16 - (s(11) - .12)
    on = [.02 + i * min(.30, (d - 1.5) / 6) for i in range(6)]
    S.append((s(11) - .12, s(12) - .16, lambda t, lt, dd: shorts(t, lt, dd, on)))
    # the courses
    b = w(12, 4) - .08
    clip(s(12) - .16, b, "quantum_course/L12/L12_video.mp4", 9.7, (.10, .03, .78), zoom=(1.0, 1.06))
    clip(b, s(COURSES[0]["line"]) - .12, "quantum_course/L08/L08_video.mp4", 40.9, (.03, .0, .94), zoom=(1.0, 1.05))
    for i, c in enumerate(COURSES):
        a = s(c["line"]) - .12
        b = s(COURSES[i + 1]["line"]) - .12 if i + 1 < len(COURSES) else s(18) - .14
        clip(a, b, c["clip"], c["t0"], tuple(c["crop"]), speed=c.get("speed", 1.), zoom=(1.0, 1.05), tone=c.get("tone", 1.))
        N.append((a, b, c["name"], 170))
    bg = Clip("calc/cloud.mp4", 3.0, (0, 0, 1))
    cues = [w(18, 3) - s(18) + .14, w(18, 4) - s(18) + .30]
    S.append((s(18) - .14, s(19) - .55, lambda t, lt, d: equation(t, lt, d, cues, bg)))
    S.append((s(19) - .55, s(20) - .14, lambda t, lt, d: grid(t, lt, d, w(19, 0) - s(19) + .55)))
    # come and ask
    a, b = s(20) - .14, w(20, 3) - .06
    F = [(ex("X02"), 1.0, (.07, .165, .72)), (FR % "whisper", 17.9, (.03, .135, .90)), (ex("X03"), 1.2, (.07, .135, .86)), (FR % "touched_sun", 132.75, (.06, .06, .88)), (FR % "touched_sun", 127.7, (.10, .165, .78))]
    for i, (p, t0, c) in enumerate(F):
        clip(a + (b - a) * i / len(F), a + (b - a) * (i + 1) / len(F), p, t0, c, zoom=(1.0, 1.04))
    S.append((b, s(21) - .30, lambda t, lt, d: title(t, lt, d)))
    eb = Clip("calc/ring.mp4", 0., (0, 0, 1), full=True, zoom=(1.0, 1.05))
    nm = [w(21, k) - s(21) + .30 for k in range(3)]
    S.append((s(21) - .30, C["dur"] + 1, lambda t, lt, d: endcard(t, lt, eb, nm)))
    return S, N


FLASH = []


def render(C, t, S, N, P):
    for a, b, f in S:
        if a <= t + 1e-6 < b:
            break
    p = f(t, t - a, b - a)
    for x, y, s, z in N:
        if x <= t < y:
            nameplate(p, s, t - x, y - x, z)
    if p.height == H:
        im = p.convert("RGB")
    else:
        im = Image.new("RGB", (W, H), (0, 0, 0))
        im.paste(p.convert("RGB"), (0, TOP))
        for ws in P:
            if ws[0][1] - .12 <= t < ws[-1]:
                o = caption(ws[:-1], t)
                im.paste(o, (0, TOP + PH), o)
    for x, d, k in C.get("flash", []):                    # a white flash on the hits
        if x <= t < x + d:
            im = Image.blend(im, Image.new("RGB", (W, H), (255, 246, 226)), k * (1 - (t - x) / d) ** 2)
    fade = seg(t, C["dur"] - .7, C["dur"] - .05)
    if fade > 0:
        im = Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), fade)
    return im


def main():
    a = sys.argv[1:]
    C = json.load(open(a[0], encoding="utf-8"))
    (S, N), P = build(C), phrases(C)
    for (x, y, _), (x2, *_r) in zip(S, S[1:]):
        assert abs(y - x2) < 1e-6 and y > x, ("gap", x, y, x2)
    n = int(C["dur"] * FPS)
    if "--list" in a:
        for i, (x, y, _) in enumerate(S):
            print(i, "%.2f %.2f  %.2f" % (x, y, y - x))
        return
    if "--at" in a:
        for t in a[a.index("--at") + 1].split(","):
            render(C, float(t), S, N, P).save("%s_%06.2f.jpg" % (os.path.splitext(a[2])[0], float(t)), quality=90)
        return
    i, j = (int(x) for x in a[a.index("--part") + 1].split(":")) if "--part" in a else (0, n)
    j = min(j, n)
    au = [] if "--part" in a else ["-i", a[1], "-c:a", "aac", "-b:a", "256k"]
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *au, "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-pix_fmt", "yuv420p", a[2]], stdin=subprocess.PIPE)
    for k in range(i, j):
        enc.stdin.write(render(C, k / FPS, S, N, P).tobytes())
    enc.stdin.close()
    sys.exit(enc.wait())


if __name__ == "__main__":
    main()
