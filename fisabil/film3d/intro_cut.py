"""python3 intro_cut.py TIMELINE.json FRAMES_DIR CLIPS_DIR SOUND.wav OUT.mp4 [--at t1,t2 (stills only)] [--part A:B (frames, silent)]
The finishing of the channel's introduction: two flat shots cut from our own films and shorts (comic panels, a wall of shorts), the captions, the name,
the subscribe button and the end card over the 3D frames of intro.py, then one encode."""
import json
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import finish as F  # noqa: E402
import intro as S  # noqa: E402
FPS, W, H = 24, 1920, 1080
YEL, CREAM, CYAN, NAVY = (255, 214, 40), (255, 240, 208), (120, 240, 232), (10, 22, 52)
NAME = ["في", "سبيل", "العلم"]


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
        put(im, tag, W - 300, 78, q * .86)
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
COL = [["shr", "she", "pen"], ["ring", "hou", "tom"], ["pen", "cat", "ring"], ["tom", "she", "shr"], ["hou", "ring", "pen"]]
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
    name = ["front", "ask", "hello", "through", "snap", "cases", "shorts", "doors", "slam", "seat", "who", "end"]
    st = {n: s["t0"] for n, s in zip(name, sh)}
    st["fin"] = T_.dur
    n = int(math.ceil(T_.dur * FPS))
    P = F.phrases([dict(x) for x in T_.lines])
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
        if st["cases"] <= t + 1e-6 < st["shorts"]:
            im = cases(T_, clips, t, st["cases"], st["shorts"])
        elif st["shorts"] <= t + 1e-6 < st["doors"]:
            im = wall(T_, clips, t, st["shorts"], st["doors"])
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
