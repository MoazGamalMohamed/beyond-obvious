"""python3 intro_cut.py TIMELINE.json FRAMES_DIR CLIPS_DIR SOUND.wav OUT.mp4 [--at t1,t2 (stills only)] [--part A:B (frames, silent)]
The finishing of the channel's introduction: the survey of the shows, cut from our own films and shorts, every show in its own look with its own name plate
(clips: CLIPS_DIR/<name>/%03d.jpg, 24 a second; pe is made by pair.py), the captions, the channel's name, the subscribe button and the end card over the 3D frames
of intro.py, then one encode."""
import json
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import finish as F  # noqa: E402
import intro as S  # noqa: E402
FPS, W, H = 24, 1920, 1080
YEL, CREAM, CYAN, NAVY = (255, 214, 40), (255, 240, 208), (120, 240, 232), (10, 22, 52)
NAME = ["في", "سبيل", "العلم"]
F.SPELL["فعلا"] = "فعلاً"                                  # as in the title of the show


class T:
    def __init__(s, p):
        d = json.load(open(p, encoding="utf-8"))
        s.lines, s.k, s.dur = d["lines"], d["knocks"], d["end"]

    def w(s, i, k=0):
        return s.lines[i]["words"][k]["t0"]

    def we(s, i, k=-1):
        return s.lines[i]["words"][k]["t1"]


def seg(x, a, b):
    return max(0., min(1., (x - a) / (b - a)))


def ease(x):
    return x * x * (3 - 2 * x)


def pop(x):
    """0 -> 1 with a small overshoot"""
    x = seg(x, 0, 1)
    return 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2 if x < 1 else 1.


MEMO = {}


def memo(k, f):
    if k not in MEMO:
        if len(MEMO) > 60:
            MEMO.clear()
        MEMO[k] = f()
    return MEMO[k]


def pic(clips, name, t):
    d = os.path.join(clips, name)
    n = memo(("n", name), lambda: len(os.listdir(d)))
    i = max(0, min(n - 1, int(t * FPS)))
    return memo((name, i), lambda: Image.open(os.path.join(d, "%03d.jpg" % i)).convert("RGB"))


def word(s, size, fill, stroke, shadow=0):
    """a word as its own picture"""
    f = F.font(size)
    w, h = int(f.getlength(s, direction="rtl")) + 2 * stroke + 60, int(size * 1.55) + 2 * stroke
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    if shadow:
        F.text(im, (w / 2 + shadow * .4, h / 2 + shadow), s, size, (4, 8, 18), stroke)
        im = im.filter(ImageFilter.GaussianBlur(shadow * .4))
    F.text(im, (w / 2, h / 2), s, size, fill, stroke)
    return im


def put(im, o, x, y, k=1., al=1.):
    """o centred on x, y, scaled by k"""
    if k <= .01 or al <= 0:
        return
    if abs(k - 1) > .002:
        o = o.resize((max(1, int(o.width * k)), max(1, int(o.height * k))), Image.LANCZOS)
    if al < 1:
        o = o.copy()
        o.putalpha(o.getchannel("A").point(lambda v: int(v * al)))
    im.alpha_composite(o, (max(0, int(x - o.width / 2)), max(0, int(y - o.height / 2))), (max(0, -int(x - o.width / 2)), max(0, -int(y - o.height / 2))))


# ---------- the comic panels: riddles of the scientists ----------
PAN = [("fea", 1290, 200), ("eye", 640, 250), ("sky", -10, 330)]        # right to left; x of the panel's left edge at the top, offset in the clip
SL, PH = 190, 868                                                        # slant of the borders, height of the panels


def cases(T_, clips, t, t0, t1):
    lt = t - t0
    bg = memo("bg", lambda: halftone())
    im = bg.copy()
    on = [.0, T_.w(9) + .10 - t0, T_.w(9, 1) + .17 - t0]
    right = [W + SL + 40, 1290, 640]
    left = [1290, 640, -SL]
    for i, (name, _, cx) in enumerate(PAN):
        k = seg(lt, on[i], on[i] + .22)
        if k <= 0:
            continue
        k = 1 - (1 - k) ** 3
        dy = int((1 - k) * (1100 if i % 2 else -1100))
        c = pic(clips, name, lt - on[i] + (.25 if name == "fea" else 0))
        z = 1.0 + .05 * seg(lt, on[i], on[i] + 2.4)
        w = right[i] - left[i] + SL
        c2 = c.resize((int(c.width * z), int(c.height * z)), Image.BICUBIC)
        mx = {"fea": .50, "eye": .47, "sky": .50}[name] * c2.width
        x0 = int(max(0, min(c2.width - w, mx - w / 2)))
        c2 = c2.crop((x0, int((c2.height - PH) * .3), x0 + w, int((c2.height - PH) * .3) + PH))
        m = memo(("m", i), lambda: slant(w, PH, i))
        lay = Image.new("RGB", (w, PH), (255, 255, 255))
        lay.paste(c2, (0, 0), m[1])
        im.paste(lay, (left[i] - SL if i < 2 else left[i], dy), m[0])
    # the series' name
    q = pop(seg(lt, .30, .62))
    if q > 0:
        tag = memo("tag", lambda: nametag("ملفات يقظان"))
        put(im, tag, W - 300, 96, q * .86)
    return im


def halftone():
    im = Image.new("RGBA", (W, H), (245, 140, 24, 255))
    d = ImageDraw.Draw(im)
    for y in range(0, H + 30, 26):
        for x in range(0, W + 30, 26):
            r = 2 + 9 * max(0, (y - 500) / 580)
            o = 13 if (y // 26) % 2 else 0
            d.ellipse((x + o - r, y - r, x + o + r, y + r), fill=(222, 104, 10, 255))
    return im


def slant(w, h, i):
    """(outer, inner) masks of a slanted panel; the white border is what lies between them"""
    s = 3
    out = []
    for b in (0, 11):
        m = Image.new("L", (w * s // 2, h * s // 2), 0)
        d = ImageDraw.Draw(m)
        f = s / 2
        xl0, xl1 = (SL, 0)
        xr0, xr1 = (w, w - SL)
        d.polygon([(int((xl0 + b) * f), 0), (int((xr0 - b) * f), 0), (int((xr1 - b) * f), int((h - b) * f)), (int((xl1 + b) * f), int((h - b) * f))], fill=255)
        out.append(m.resize((w, h), Image.LANCZOS))
    return out


def nametag(s):
    f = F.font(92)
    w = int(f.getlength(s, direction="rtl")) + 110
    im = Image.new("RGBA", (w + 60, 190), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(48, 22), (w + 40, 8), (w + 20, 160), (28, 170)], fill=(12, 10, 26, 255), outline=(255, 255, 255, 255), width=5)
    F.text(im, (w / 2 + 34, 90), s, 92, YEL)
    return im.rotate(3, Image.BICUBIC)


# ---------- the wall of shorts: what if ----------
COL = [["w3", "w2", "w4"], ["w5", "w1", "w6"], ["w4", "cat", "w5"], ["w6", "w3", "w2"], ["w1", "w5", "w4"]]
CW, CHH, GAP = 400, 711, 46


def card(c):
    """rounded corners, a thin light edge"""
    c = c.convert("RGBA")
    m = memo(("cm", c.size), lambda: rmask(c.size))
    c.putalpha(m[0])
    c.alpha_composite(m[1])
    return c


def rmask(sz):
    w, h = sz
    r = int(w * .075)
    m = Image.new("L", (w * 2, h * 2), 0)
    ImageDraw.Draw(m).rounded_rectangle((4, 4, w * 2 - 5, h * 2 - 5), r * 2, fill=255)
    e = Image.new("RGBA", (w * 2, h * 2), (0, 0, 0, 0))
    ImageDraw.Draw(e).rounded_rectangle((4, 4, w * 2 - 5, h * 2 - 5), r * 2, outline=(255, 255, 255, 235), width=int(w * .018))
    return m.resize(sz, Image.LANCZOS), e.resize(sz, Image.LANCZOS)


def wall(T_, clips, t, t0, t1):
    lt = t - t0
    im = memo("wbg", lambda: navy()).copy()
    z0 = T_.w(10, 1) - .10 - t0                             # "what if": into the giant cat
    k = seg(lt, z0, z0 + .42)
    k = ease(k)
    zoom = (.86 + .05 * lt) * (1 - k) + (1.52 + .05 * max(0, lt - z0)) * k
    rot = math.radians(-9 * (1 - k) - 1.5 * k)
    ca, sa = math.cos(rot), math.sin(rot)
    drift = 150 * lt * (1 - .75 * k)
    todo = []
    for c, names in enumerate(COL):
        for r, name in enumerate(names):
            x = (2 - c) * (CW + GAP)                        # the first column is on the right
            s = 1 if c % 2 == 0 else -1
            y = (r - 1) * (CHH + GAP) + (0 if c == 2 else s * (drift - 190) + s * 60)
            todo.append((name, x, y, c == 2 and r == 1))
    for name, x, y, mid in sorted(todo, key=lambda q: q[3]):
        sx, sy = W / 2 + zoom * (x * ca - y * sa), H / 2 + 40 * k + zoom * (x * sa + y * ca)
        if not (-700 < sx < W + 700 and -900 < sy < H + 900):
            continue
        src = card(pic(clips, name, lt + .1))
        g = zoom * CW / src.width
        a, b = ca / g, sa / g
        cx, cy = src.width / 2, src.height / 2
        lay = src.transform((W, H), Image.AFFINE, (a, b, cx - a * sx - b * sy, -b, a, cy + b * sx - a * sy), Image.BICUBIC)
        if not mid and k > 0:
            dark = Image.new("RGBA", (W, H), (6, 14, 36, 255))
            dark.putalpha(lay.getchannel("A").point(lambda v: int(v * .62 * k)))
            im.alpha_composite(lay)
            im.alpha_composite(dark)
        else:
            if mid and k > 0:
                sh = lay.getchannel("A").resize((W // 8, H // 8)).filter(ImageFilter.GaussianBlur(5)).resize((W, H))
                g_ = Image.new("RGBA", (W, H), (0, 0, 0, 255))
                g_.putalpha(sh.point(lambda v: int(v * .7 * k)))
                im.alpha_composite(g_)
            im.alpha_composite(lay)
    im.alpha_composite(memo("low", low))
    put(im, memo("t_what", lambda: plate("شوف بعينك", (255, 200, 40), (16, 18, 30), None, 4)), W - 330, 120, pop(seg(lt, z0 + .22, z0 + .5)))
    return im


def low():
    """a soft dark foot: the cards have words of their own under our caption"""
    a = (np.clip((np.arange(H) - 770) / 190, 0, 1) ** 1.2 * 215)[:, None] * np.ones((1, W))
    return Image.merge("RGBA", [Image.new("L", (W, H), v) for v in (6, 14, 38)] + [Image.fromarray(a.astype(np.uint8))])


def navy():
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.clip(np.hypot((xx - W / 2) / W, (yy - H / 2) / H) * 1.5, 0, 1)[..., None]
    a = np.array([34, 78, 150]) * (1 - r) + np.array([8, 18, 46]) * r
    return Image.fromarray(a.astype(np.uint8)).convert("RGBA")


# ---------- the other shows of the survey ----------
def plate(s, bg, fg, edge=None, rot=0., size=104, r=.2, icon=None):
    """a show's name on its own plate"""
    f = F.font(size)
    tw = int(f.getlength(s, direction="rtl"))
    extra = int(size * 1.15) if icon else 0
    w, h = tw + extra + int(size * .95), int(size * 1.62)
    im = Image.new("RGBA", (w + 60, h + 60), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((34, 42, 34 + w, 42 + h), int(h * r), fill=(0, 0, 0, 150))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    ImageDraw.Draw(im).rounded_rectangle((28, 28, 28 + w, 28 + h), int(h * r), fill=(*bg, 255), outline=(*(edge or fg), 255), width=max(6, size // 15))
    F.text(im, (28 + (w - extra) / 2, 28 + h / 2 - size * .02), s, size, fg)
    if icon:
        o = icon(int(size * 1.05))
        im.alpha_composite(o, (int(28 + w - size * .42 - o.width), int(28 + h / 2 - o.height / 2)))
    return im.rotate(rot, Image.BICUBIC, expand=True) if rot else im


def cover(c, w, h, z=1., cx=.5, cy=.5):
    """the picture c fills w x h; z = extra zoom about (cx, cy)"""
    k = max(w / c.width, h / c.height) * z
    bw, bh = w / k, h / k
    x, y = (c.width - bw) * cx, (c.height - bh) * cy
    return c.resize((w, h), Image.BICUBIC, box=(x, y, x + bw, y + bh))


def smear(im, k):
    """a whip of the camera: k 0..1"""
    if k <= .02:
        return im
    n = max(1, int(150 * k))
    return im.resize((W // n, H), Image.BOX).resize((W, H), Image.BICUBIC)


def quick(clips, names, lt, dur, zoom=.07):
    """hard cuts, dur each; every picture starts with a short whip and keeps pushing in"""
    i = min(len(names) - 1, int(lt / dur))
    u = lt - i * dur
    return smear(cover(pic(clips, names[i], u + .04), W, H, 1.02 + zoom * u / dur), (1 - seg(u, 0, .11)) if i else 0)


FILMS, DANGER = ["z3", "z2", "z5", "z4", "z1"], ["k1", "k2", "k3", "k5"]


def films(T_, clips, t, t0, t1):
    """The films of Ziad and Burghi: five worlds in two seconds."""
    lt = t - t0
    im = quick(clips, FILMS, lt, (t1 - t0) / 5).convert("RGBA")
    put(im, memo("t_films", lambda: plate("أفلام زياد وبرغي", (12, 92, 104), (255, 226, 120), (232, 158, 52), 0, 104)), W - 470, 120, pop(seg(lt, .10, .38)))
    return im


def pair(T_, clips, t, t0, t1):
    return pic(clips, "pe", t - t0 + .001).convert("RGBA")


def warning(sz):
    s = 3
    im = Image.new("RGBA", (sz * s, sz * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    a = sz * s
    d.line([(a * .5, a * .12), (a * .92, a * .86), (a * .08, a * .86), (a * .5, a * .12), (a * .92, a * .86)], fill=(255, 208, 50, 255), width=int(a * .085), joint="curve")
    d.line([(a * .5, a * .38), (a * .5, a * .60)], fill=(255, 208, 50, 255), width=int(a * .10))
    d.ellipse((a * .44, a * .67, a * .56, a * .79), fill=(255, 208, 50, 255))
    return im.resize((sz, sz), Image.LANCZOS)


def neon():
    p = plate("فيزياء الخطر", (16, 14, 22), (255, 244, 238), (255, 62, 48), 0, 108, .22, warning)
    b = Image.new("RGBA", (p.width + 120, p.height + 120), (0, 0, 0, 0))
    g = Image.new("RGBA", b.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).rounded_rectangle((78, 78, b.width - 92, b.height - 92), 40, outline=(255, 50, 36, 255), width=26)
    b.alpha_composite(g.filter(ImageFilter.GaussianBlur(20)))
    b.alpha_composite(p, (60, 60))
    return b


def stripes():
    """hazard tape"""
    im = Image.new("RGBA", (W + 200, 40), (250, 196, 30, 255))
    d = ImageDraw.Draw(im)
    for x in range(-80, W + 240, 80):
        d.polygon([(x, 40), (x + 40, 40), (x + 80, 0), (x + 40, 0)], fill=(18, 16, 22, 255))
    return im


def danger(T_, clips, t, t0, t1):
    lt = t - t0
    im = quick(clips, DANGER, lt, (t1 - t0) / 4, .05).convert("RGBA")
    k = ease(seg(lt, 0, .22))
    tp = memo("tape", stripes)
    o = int(lt * 90) % 80
    im.alpha_composite(tp.crop((o, 0, o + W, 40)), (0, int(-40 + 40 * k)))
    im.alpha_composite(tp.crop((80 - o, 0, 80 - o + W, 40)), (0, int(H - 40 * k)))
    blink = 1. if not (.34 < lt < .38 or .44 < lt < .47) else .45
    put(im, memo("t_dang", neon), W - 440, 158, pop(seg(lt, .06, .32)), blink)
    return im


def true(T_, clips, t, t0, t1):
    """True stories: three tall silhouettes slide past each other, the show's title is hit on the word."""
    lt = t - t0
    im = Image.new("RGBA", (W, H), (4, 6, 10, 255))
    for i, (n, x, s) in enumerate((("m1", 1290, 1), ("m2", 645, -1), ("m3", 0, 1))):
        k = 1 - (1 - seg(lt, .07 * i, .07 * i + .34)) ** 3
        c = cover(pic(clips, n, lt + (.15, .75, .1)[i]), 630, H, 1.06 + .05 * lt, .5, (.92, .72, .80)[i])
        im.paste(c, (x, int(s * (1 - k) * H)))
    im.alpha_composite(memo("low", low))
    a = T_.w(17, 2) - .10 - t0
    q = seg(lt, a, a + .16)
    if q > 0:
        k = 1 + .9 * (1 - q) ** 2 + .02 * (lt - a)
        put(im, memo("t_true", titled), W / 2, 330, k, min(1, q * 1.6))
    return im


def titled():
    o = word("حصل فعلاً", 250, (255, 255, 255), 12, 16)
    ImageDraw.Draw(o).rounded_rectangle((o.width * .30, o.height - 76, o.width * .70, o.height - 65), 5, fill=(255, 206, 92, 255))
    return o


def paper():
    """the lab's squared paper"""
    im = Image.new("RGBA", (W + 64, H + 64), (255, 245, 228, 255))
    d = ImageDraw.Draw(im)
    for k in range(0, W + 65, 64):
        d.line((k, 0, k, H + 64), fill=(236, 226, 204, 255), width=2)
    for k in range(0, H + 65, 64):
        d.line((0, k, W + 64, k), fill=(236, 226, 204, 255), width=2)
    return im


def sprite(n, k):
    o = Image.open(os.path.join(HERE, "jobs", "INTRO", "lab", n + ".png"))
    return o.resize((int(o.width * k), int(o.height * k)), Image.LANCZOS)


def lab(T_, clips, t, t0, t1):
    """Fresh from the lab: Doctor Doubt (a cat) reads the newest paper."""
    lt = t - t0
    o = int(lt * 40) % 64
    im = memo("paper", paper).crop((o, o, o + W, o + H))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 16), fill=(255, 92, 66, 255))
    w = lambda i: T_.w(18, i) - t0
    k = pop(seg(lt, w(2) + .22, w(2) + .5))
    put(im, memo("eye", lambda: sprite("eye", .66).rotate(6, Image.BICUBIC, expand=True)), 300, 330 + 8 * math.sin(lt * 4), k)
    k = seg(lt, w(2) - .10, w(2) + .16)
    if k > 0:
        c = memo("pap", lambda: sprite("paper", .80).rotate(-5, Image.BICUBIC, expand=True))
        put(im, c, 850, 455, 1 + .55 * (1 - k) ** 2, min(1, k * 2))
    k = 1 - (1 - seg(lt, .04, .36)) ** 3
    c = memo("dcat", lambda: sprite("cat", 1.62)).rotate(3 * math.sin(lt * 5.2), Image.BICUBIC, expand=True)
    put(im, c, 1500, 726 + 900 * (1 - k) + 9 * math.sin(lt * 6.5), 1)
    put(im, memo("t_lab", lambda: plate("طازة من المعمل", (255, 92, 66), (255, 255, 255), (26, 22, 40), 0, 100, .5)), 1010 if 0 else W - 400, 116, pop(seg(lt, .06, .32)))
    return im


def riddle(T_, clips, t, t0, t1):
    """Riddles: the old man stares you down; then two guards, one of them a liar."""
    lt = t - t0
    ask = T_.w(19, 2) - .08 - t0
    if lt < ask:
        c = pic(clips, "q1", lt + .1).crop((0, 560, 1080, 1168))
        im = cover(c, W, H, 1.0 + .16 * ease(seg(lt, 0, ask)), .5, .42).convert("RGBA")
    else:
        u = lt - ask
        c = pic(clips, "q2", u + .15).crop((0, 492, 1080, 1100))
        im = smear(cover(c, W, H, 1.02 + .05 * u, .5, .3), 1 - seg(u, 0, .11)).convert("RGBA")
        k = pop(seg(u, .20, .46))
        put(im, memo("qm", lambda: word("؟", 1000, YEL, 24, 20)).rotate(7 * math.sin(u * 7), Image.BICUBIC), W / 2, 470, k)
    im.alpha_composite(memo("low", low))
    put(im, memo("t_rid", lambda: plate("ألغاز", (255, 206, 40), (22, 18, 30), None, 3, 124)), W - 260, 128, pop(seg(lt, .08, .34)))
    return im


def blueprint():
    im = Image.new("RGBA", (W, H + 80), (20, 74, 142, 255))
    d = ImageDraw.Draw(im)
    for k in range(0, W, 40):
        d.line((k, 0, k, H + 80), fill=(70, 124, 190, 255) if k % 200 == 0 else (36, 92, 162, 255), width=2)
    for k in range(0, H + 80, 40):
        d.line((0, k, W, k), fill=(70, 124, 190, 255) if k % 200 == 0 else (36, 92, 162, 255), width=2)
    return im


def build(T_, clips, t, t0, t1):
    """How to build: three towers of pictures shoot up from the drawing board, the tallest last."""
    lt = t - t0
    im = memo("blue", blueprint).crop((0, int(40 * lt) % 80, W, int(40 * lt) % 80 + H))
    w = lambda i: T_.w(20, i) - t0
    for n, x, top, a, cx in (("b3", 1540, 330, -.10, .5), ("b2", 380, 250, .12, .62), ("b1", 960, 40, w(1) - .06, .44)):
        k = pop(seg(lt, a, a + .38))
        if k <= 0:
            continue
        ww, hh = (560, H - top + 60) if n != "b1" else (600, H - top + 60)
        c = pic(clips, n, min(dict(b1=1.45, b2=1.5, b3=1.7)[n], .62 * max(0, lt - a) + .05)).crop((0, 334, 1080, 1290))
        c = cover(c, ww - 20, hh, 1.0 + .03 * lt, cx, .5)
        p = Image.new("RGBA", (ww, hh + 10), (255, 255, 255, 255))
        p.paste(c, (10, 10))
        im.alpha_composite(p, (int(x - ww / 2), max(0, int(H - (H - top) * k)))) if k <= 1 else im.alpha_composite(p, (int(x - ww / 2), max(0, int(top - (k - 1) * 200))))
    im.alpha_composite(memo("low", low))
    put(im, memo("t_bld", lambda: plate("كيف تبني؟", (255, 206, 40), (18, 22, 36), (255, 255, 255), 0, 112, .5)), W - 330, 128, pop(seg(lt, .10, .36)))
    return im


FRONTIER = "كان مستحيلًا"                                    # the weekly line's name is still a proposal: change it here (and in the description), nowhere else


def frontier(T_, clips, t, t0, t1):
    """The frontier of science: a camera robot chases the electron, then the wall "impossible" cracks on Burghi's word and he jumps through."""
    lt = t - t0
    b, hit = T_.w(22) - .16 - t0, T_.w(22, 1) - .02 - t0
    if lt < b:
        a = .58 * b
        im = cover(pic(clips, "f1", lt + .25), W, H, 1.02 + .05 * lt) if lt < a else smear(cover(pic(clips, "f2", lt - a), W, H, 1.02 + .06 * (lt - a)), 1 - seg(lt, a, a + .11))
    else:
        im = smear(cover(pic(clips, "f3", max(2, min(62, 19 + (lt - hit) * FPS)) / FPS + .001), W, H), 1 - seg(lt, b, b + .11))
    im = im.convert("RGBA")
    im.alpha_composite(memo("low", low))
    put(im, memo("t_fro", lambda: plate(FRONTIER, (30, 36, 40), (255, 200, 72), (222, 158, 44), 0, 112, .16)), W - 380, 118, pop(seg(lt, .10, .36)))
    return im


# ---------- the courses, on the blackboard of the class ----------
COURSES = [("atom", "ميكانيكا الكمّ", "37 درسًا", "متاح الآن", .5), ("cell", "الذكاء الاصطناعي", "28 محاضرة", "من يناير 2027", .5), ("ball", "المادة الطوبولوجية", "32 محاضرة", "من يناير 2027", .5),
           ("qubit", "الحوسبة الكمّيّة", "", "قيد الإعداد", .5)]         # right to left; clip, title, two facts, where to cut the clip
RUQ = os.path.join(HERE, "jobs", "INTRO", "ArefRuqaa-Bold.ttf")
CW, CH, CP = 540, 826, 590                                  # a card: width, height, height of its picture
SITE = "fisabilalilm.com"


def latin(size):
    return ImageFont.truetype("DejaVuSans-Bold.ttf", size)


def course_face(i):
    """the frame of card i with an empty window: brass edge, title in the hand of the lectures, two facts"""
    _, title, a, b, _ = COURSES[i]
    q = 2
    im = Image.new("RGBA", (CW * q, CH * q), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 4, CW * q - 5, CH * q - 5), 34 * q, fill=(9, 26, 34, 255), outline=(236, 176, 72, 255), width=7 * q)
    d.line([(20 * q, CP * q), ((CW - 20) * q, CP * q)], fill=(236, 176, 72, 255), width=4 * q)
    size = 90
    while ImageFont.truetype(RUQ, size * q).getlength(title, direction="rtl") > (CW - 56) * q:
        size -= 2
    y = CP + 66
    d.text((CW * q / 2, y * q), title, font=ImageFont.truetype(RUQ, size * q), fill=(255, 208, 96, 255), anchor="mm", direction="rtl", language="ar")
    if a:
        F.text(im, (CW * q * .755, (CP + 178) * q), a, 45 * q, CREAM)
        d.ellipse((CW * q * .545 - 5 * q, (CP + 181) * q, CW * q * .545 + 5 * q, (CP + 191) * q), fill=(236, 176, 72, 255))
    F.text(im, (CW * q * (.29 if a else .5), (CP + 178) * q), b, 45 * q, (132, 226, 214))
    return im.resize((CW, CH), Image.LANCZOS)


def course_card(clips, i, lt, k=1.):
    """card i at time lt, k = scale"""
    w, h = int(CW * k), int(CH * k)
    im = memo(("cface", i, w), lambda: course_face(i).resize((w, h), Image.LANCZOS)).copy()
    m = memo(("cwin", w), lambda: window(w, h, k))
    c = cover(pic(clips, COURSES[i][0], max(0, lt)), w, int(CP * k), 1.0 + .008 * max(0, lt), COURSES[i][4], .5)
    im.paste(c, (0, 0), m)
    return im


def window(w, h, k):
    m = Image.new("L", (w * 2, int(CP * k) * 2), 0)
    e = int(9 * k * 2)
    ImageDraw.Draw(m).rounded_rectangle((e, e, w * 2 - e, int(CP * k) * 2 + 80), int(28 * k * 2), fill=255)
    ImageDraw.Draw(m).rectangle((0, int((CP - 3) * k * 2), w * 2, h * 2), fill=0)
    return m.resize((w, int(CP * k)), Image.LANCZOS)


def card_shadow(k):
    w, h = int(CW * k), int(CH * k)
    im = Image.new("RGBA", (w + 120, h + 120), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((60, 74, 60 + w, 74 + h), int(34 * k), fill=(0, 0, 0, 170))
    return im.filter(ImageFilter.GaussianBlur(18))


def site_chip():
    f = latin(46)
    w = int(f.getlength(SITE)) + 90
    im = Image.new("RGBA", (w + 20, 110), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((8, 8, w + 11, 101), 46, fill=(9, 26, 34, 240), outline=(236, 176, 72, 255), width=5)
    d.text((w / 2 + 10, 55), SITE, font=f, fill=CREAM, anchor="mm")
    return im


def courses(T_, clips, t, t0, t1):
    """Behind the door: the blackboard comes near, three courses land on it on their names; on "and more to come" they make room for the next one."""
    lt = t - t0
    z = memo("cboard", lambda: Image.open(os.path.join(HERE, "img", "intro_board.png")).convert("RGB"))
    n = seg(lt, 0, .45)
    im = cover(z, W, H, 1.06 + .10 * ease(n) + .012 * lt)
    if n >= 1:                                            # the cards are sharp, the board behind them is not
        im = im.resize((W // 4, H // 4), Image.BILINEAR).filter(ImageFilter.GaussianBlur(1.6)).resize((W, H), Image.BICUBIC)
    elif n > 0:
        im = Image.blend(im, im.resize((W // 4, H // 4), Image.BILINEAR).filter(ImageFilter.GaussianBlur(1.6)).resize((W, H), Image.BICUBIC), ease(n))
    im = Image.blend(im, memo("cdark", lambda: Image.new("RGB", (W, H), (8, 24, 30))), .66 * ease(n)).convert("RGBA")
    im.alpha_composite(memo("low", low))
    more = T_.w(26) - .12 - t0
    g = ease(seg(lt, more, more + .38))
    k = 1 - .25 * g
    on = [T_.w(25) - .08 - t0, T_.w(25, 2) - .08 - t0, T_.w(25, 4) - .08 - t0, more + .16]
    for i in range(4):
        q = seg(lt, on[i], on[i] + .34)
        if q <= 0:
            continue
        q = 1 + 1.9 * (q - 1) ** 3 + .9 * (q - 1) ** 2 if q < 1 else 1.
        a, b = 1560 - 600 * i, 1636 - 450.7 * i
        x = a + (b - a) * g if i < 3 else b
        x = -CW * .7 + (x + CW * .7) * q
        y = (439 if i < 3 else 478) + (39 * g if i < 3 else 0) + 5 * math.sin(1.7 * lt + 1.3 * i)
        kk = round(k if i < 3 else .75, 3)
        if x + CW * kk / 2 < 2:                           # still wholly outside the picture
            continue
        put(im, memo(("csh", kk), lambda: card_shadow(kk)), x, y)
        put(im, course_card(clips, i, lt - on[i], kk), x, y)
    p = pop(seg(lt, more + .40, more + .66))
    if p > 0:
        put(im, memo("site", site_chip), W / 2, 96, p)
    return im


FLAT = dict(films=films, cases=cases, pair=pair, danger=danger, true=true, shorts=wall, lab=lab, riddle=riddle, build=build, frontier=frontier, courses=courses)


# ---------- the name, the button, the end card ----------
def pill(on):
    """the subscribe button: before and after the tap"""
    s = "تم الاشتراك" if on else "اشترك"
    f = F.font(84)
    tw = int(f.getlength(s, direction="rtl"))
    w, h = tw + 236, 150
    im = Image.new("RGBA", (w + 60, h + 70), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((30, 40, 30 + w, 40 + h), h // 2, fill=(0, 0, 0, 130))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((30, 28, 30 + w, 28 + h), h // 2, fill=(238, 240, 244, 255) if on else (226, 24, 28, 255), outline=(255, 255, 255, 255), width=6)
    c = (24, 28, 40) if on else (255, 255, 255)
    F.text(im, (30 + w - 66 - tw / 2, 28 + h / 2 - 3), s, 84, c)
    x, y = 30 + 98, 28 + h / 2 - 4                            # a bell
    b = Image.new("RGBA", (400, 400), (0, 0, 0, 0))
    q = ImageDraw.Draw(b)
    q.pieslice((90, 60, 310, 280), 180, 360, fill=(*c, 255))
    q.polygon([(90, 168), (310, 168), (322, 262), (352, 300), (48, 300), (78, 262)], fill=(*c, 255))
    q.ellipse((180, 30, 220, 80), fill=(*c, 255))
    q.pieslice((155, 285, 245, 365), 0, 180, fill=(*c, 255))
    b = b.resize((92, 92), Image.LANCZOS)
    im.alpha_composite(b, (int(x - 46), int(y - 46)))
    return im


def hand():
    """a white pointer"""
    im = Image.new("RGBA", (300, 340), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    p = [(60, 40), (60, 262), (116, 212), (152, 296), (196, 278), (160, 196), (236, 196)]
    d.polygon(p, fill=(255, 255, 255, 255))
    d.line(p + [p[0], p[1]], fill=(12, 16, 30, 255), width=16, joint="curve")
    return im.resize((120, 136), Image.LANCZOS)


def button(im, t, a, b, x, y, k0=1., tap=None):
    """pops in at a, is tapped at `tap`, leaves at b"""
    k = pop(seg(t, a, a + .32)) * (1 - ease(seg(t, b - .16, b)))
    if k <= 0:
        return
    on = tap is not None and t >= tap
    press = 1 - .10 * math.sin(math.pi * seg(t, tap - .07, tap + .14)) if tap is not None else 1.
    put(im, memo(("pill", on), lambda: pill(on)), x, y, k * k0 * press)
    if tap is not None and t < b - .16:
        g = ease(seg(t, tap - .55, tap - .08))
        away = ease(seg(t, tap + .35, tap + .7))
        put(im, memo("hand", hand), x + 90 + 420 * (1 - g) + 260 * away, y + 78 + 330 * (1 - g) + 330 * away, 1. - .08 * (press < .97), (g > 0) * (1. - away))


def name_big(im, t, T_, t_out):
    """the channel's name, one word at a time on the voice; the camera flies through it"""
    ws = memo("name", lambda: [word(s, 216, YEL, 13, 12) for s in NAME])
    gap = -10
    tot = sum(o.width for o in ws) + gap * 2
    x = W / 2 + tot / 2
    g = seg(t, t_out, t_out + .34)
    if g >= 1:
        return
    for i, o in enumerate(ws):
        a = T_.w(6, 2 + i) - .08
        k = pop(seg(t, a, a + .24))
        cx = x - o.width / 2
        x -= o.width + gap
        if t >= a:
            z = 1 + 1.6 * g * g
            put(im, o, W / 2 + (cx - W / 2) * z, 158 - 60 * g, k * z, 1 - g)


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


def endcard(im, t, t0):
    lt = t - t0
    sh = memo("esh", lambda: shade())
    g = ease(seg(lt, .05, .35))
    if g > 0:
        o = sh if g >= 1 else Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 0)), sh, g)
        im.alpha_composite(o)
    X = 590
    put(im, memo("mk", lambda: mark(250)), X, 218, pop(seg(lt, .20, .55)))
    ws = memo("endn", lambda: [word(s, 190, CREAM, 11, 10) for s in NAME])
    x = X + (sum(o.width for o in ws) - 40) / 2
    for i, o in enumerate(ws):
        put(im, o, x - o.width / 2, 470, pop(seg(lt, .40 + .13 * i, .72 + .13 * i)))
        x -= o.width - 20
    k = ease(seg(lt, .95, 1.25))
    put(im, memo("tagl", lambda: word("كل يوم باب جديد", 104, YEL, 8, 6)), X, 668 + 30 * (1 - k), 1, k)
    button(im, t, t0 + 1.45, t0 + 99, X, 868, 1.12)


def shade():
    a = np.clip((1250 - np.arange(W)) / 560, 0, 1)[None, :] * np.ones((H, 1)) * 205
    return Image.merge("RGBA", [Image.new("L", (W, H), v) for v in (8, 16, 40)] + [Image.fromarray(a.astype(np.uint8))])


# ---------- everything together ----------
def main():
    a = sys.argv[1:]
    T_ = T(a[0])
    fr, clips, snd, out = a[1:5]
    opt = {a[i]: a[i + 1] for i in range(5, len(a) - 1, 2)}
    sh = S.shots(T_)
    name = ["front", "ask", "hello", "through", "snap", *[q for q in FLAT if q != "courses"], "doors", "slam", "except", "courses", "class", "seat", "who", "end"]
    st = {n: s["t0"] for n, s in zip(name, sh)}
    st["fin"] = T_.dur
    n = int(math.ceil(T_.dur * FPS))
    P = F.phrases(sorted((dict(x) for x in T_.lines), key=lambda x: x["t0"]))
    P = [[w for w in ws if not (T_.w(6, 2) - .01 <= w["t0"] <= T_.w(6, 4) + .01)] for ws in P]      # the big name replaces its caption
    P = [ws for ws in P if ws]
    for ws in P:
        ws[-1].setdefault("end", ws[-1]["t1"] + .3)
        for c in st.values():                              # a caption leaves with its picture
            if ws[-1]["t1"] - .05 <= c < ws[-1]["end"]:
                ws[-1]["end"] = c
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.hypot((xx - W / 2) / W, (yy - H / 2) / H)
    v = (np.clip((r - .44) / .4, 0, 1) ** 1.5 * 62).astype(np.uint8)
    vig = Image.merge("RGBA", (Image.new("L", (W, H)),) * 3 + (Image.fromarray(v),))
    only = [int(float(x) * FPS) for x in opt["--at"].split(",")] if "--at" in opt else None
    x, y = (int(q) for q in opt.get("--part", f"0:{n}").split(":"))
    todo = only or range(x, min(y, n))
    enc = None
    if not only:
        au = [] if "--part" in opt else ["-i", snd, "-c:a", "aac", "-b:a", "256k", "-shortest"]
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *au, "-c:v", "libx264", "-crf", "16", "-preset", "medium",
                                "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    go = T_.we(6) + .10
    for f in todo:
        t = f / FPS
        now = max((n_ for n_ in st if n_ != "fin" and st[n_] <= t + 1e-6), key=lambda n_: st[n_])
        if now in FLAT:
            im = FLAT[now](T_, clips, t, st[now], min(v_ for v_ in st.values() if v_ > st[now]))
        else:
            im = Image.open(f"{fr}/c_{f:05d}.png").convert("RGBA")
            if im.size != (W, H):
                im = im.resize((W, H), Image.LANCZOS)
            if st["who"] <= t + 1e-6 < st["end"]:              # the knocks shake the camera past the cabin's floor: a little closer
                q = int(W / 1.045), int(H / 1.045)
                im = im.crop(((W - q[0]) // 2, 0, (W - q[0]) // 2 + q[0], q[1])).resize((W, H), Image.LANCZOS)
            im.alpha_composite(vig)
        if T_.w(6, 2) - .1 <= t < go + .4:
            name_big(im, t, T_, go)
        if st["seat"] <= t < st["who"]:
            button(im, t, T_.w(13, 2) - .04, st["who"] - .02, W * .585, 150, 1., T_.w(13, 3) + .30)
        if t >= st["end"]:
            endcard(im, t, st["end"])
        for ws in P:
            if ws[0]["t0"] - .04 <= t < min(ws[-1]["end"], st["end"]):
                k = max(i for i, w in enumerate(ws) if w["t0"] - .05 <= t)
                im.alpha_composite(memo(("cap", id(ws), k), lambda: F.caption(ws, k, CYAN if ws[0].get("who") == "B" else (255, 255, 255))), (0, H - 232))
        im = im.convert("RGB")
        if only:
            im.save(f"{os.path.splitext(out)[0]}_{f:05d}.jpg", quality=92)
        else:
            enc.stdin.write(im.tobytes())
    if enc:
        enc.stdin.close()
        sys.exit(enc.wait())


if __name__ == "__main__":
    main()
