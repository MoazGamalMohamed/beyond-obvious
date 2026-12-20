"""Finish 3D frames: sky, see-through water, ink lines, bubbles, graphics, word captions -> video.

  python post.py EP_MODULE TIMELINE.json FRAMES_DIR OUT.mp4 [--audio MIX.wav] [--jobs 4] [--frames A:B] [--still F OUT.png]

The water is computed from the depth pass: every pixel's ray is traced through the episode's water box
(minus dry cut-outs such as a cofferdam), so the sea is see-through, deeper water is bluer and the surface
shows from above or below. Ink lines come from jumps in depth and colour, like a hand-inked cartoon.
"""
import importlib.util, json, math, os, subprocess, sys
from multiprocessing import Pool

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "fonts", "Lalezar-Regular.ttf")
FONT2 = os.path.join(HERE, "..", "assets", "fonts", "Tajawal-Black.ttf")
EMOJI = os.path.join(HERE, "..", "assets", "emoji")
NEAR, FAR = 0.0, 400.0
INK = np.array([0.07, 0.06, 0.10], np.float32)


def load_ep(path):
    sys.path.insert(0, os.path.dirname(os.path.abspath(path)))
    spec = importlib.util.spec_from_file_location("ep", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


class TL:
    def __init__(self, path, tail=0.6):
        self.d = json.load(open(path, encoding="utf-8"))
        self.dur = self.d["dur"] + tail
        self.lines = self.d["lines"]
        self.words = [dict(w, line=l["i"], k=k) for l in self.lines for k, w in enumerate(l["words"])]

    def w(self, line, k=0):
        return self.lines[line]["words"][k]["t0"]

    def we(self, line, k=-1):
        return self.lines[line]["words"][k]["t1"]

    def l0(self, line):
        return self.lines[line]["t0"]

    def l1(self, line):
        return self.lines[line]["t1"]


# ---------------- colour helpers ----------------
def hexc(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)], np.float32)


def lerp(a, b, u):
    return a + (b - a) * u


_GRID = {}


def cam_dirs(W, H, f_px, sy=0.0):
    key = (W, H, round(f_px, 3), sy)
    if key not in _GRID:
        xs = (np.arange(W, dtype=np.float32) + 0.5 - W / 2) / f_px
        ys = -(np.arange(H, dtype=np.float32) + 0.5 - H / 2 - sy * H) / f_px
        X, Y = np.meshgrid(xs, ys)
        _GRID.clear()
        _GRID[key] = np.stack([X, Y, -np.ones_like(X)], -1)
    return _GRID[key]


# ---------------- backgrounds ----------------
SKIES = {
    "sky": (hexc("2f8fe8"), hexc("8fd3ff"), hexc("d9f2ff")),          # zenith, mid, horizon
    "sunset": (hexc("3b4fb0"), hexc("ff9a5c"), hexc("ffd38a")),
    "desert": (hexc("3a8de0"), hexc("8cc9f5"), hexc("ffe3b0")),
    "dusk": (hexc("1d2b6b"), hexc("7d5bb5"), hexc("ff9e7a")),
    "night": (hexc("070b24"), hexc("16214f"), hexc("2c3a73")),
}


def sky(dirs_w, kind, sun=None):
    z = dirs_w[..., 2] / np.linalg.norm(dirs_w, axis=-1)
    zen, mid, hor = SKIES.get(kind, SKIES["sky"])
    u = np.clip(z, -0.2, 1.0)[..., None]
    a = np.clip(u / 0.25, 0, 1)
    b = np.clip((u - 0.25) / 0.6, 0, 1)
    col = lerp(lerp(hor, mid, a), zen, b)
    if sun is not None:
        s = np.array(sun, np.float32)
        s /= np.linalg.norm(s)
        dn = dirs_w / np.linalg.norm(dirs_w, axis=-1, keepdims=True)
        c = np.clip((dn @ s), 0, 1)[..., None]
        col = col + (np.array([1.0, 0.95, 0.75]) - col) * (c ** 60) + 0.18 * (c ** 6)
        col = np.where(c > 0.9993, np.array([1.0, 0.98, 0.85], np.float32), col)
    return col


def flat_bg(H, W, top, bottom):
    t = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    return np.broadcast_to(lerp(hexc(top), hexc(bottom), t), (H, W, 3)).copy()


def clouds(dirs_w, t, seed=3):
    """soft cartoon clouds pinned to world directions (they slide as the camera turns)."""
    dn = dirs_w / np.linalg.norm(dirs_w, axis=-1, keepdims=True)
    az = np.arctan2(dn[..., 1], dn[..., 0])
    el = dn[..., 2]
    rnd = np.random.RandomState(seed)
    m = np.zeros(dn.shape[:2], np.float32)
    for _ in range(9):
        a0 = rnd.uniform(-math.pi, math.pi) + 0.01 * t
        e0 = rnd.uniform(0.08, 0.35)
        sa, se = rnd.uniform(0.10, 0.22), rnd.uniform(0.03, 0.05)
        da = np.angle(np.exp(1j * (az - a0)))
        for k in range(3):
            m = np.maximum(m, np.clip(1.4 - ((da - (k - 1) * sa * 0.6) / sa) ** 2 - ((el - e0 - 0.012 * (k == 1)) / se) ** 2, 0, 1))
    return np.clip(m * 1.6, 0, 1)[..., None]


# ---------------- water ----------------
def water_len(o, v, dmax, box, holes):
    """length of each ray segment [0, dmax] inside the water box minus dry cylinders. v: (H,W,3) world dirs
    (planar-depth scaled, hit = o + d*v)."""
    x0, x1, y0, y1, zb, zs = box
    with np.errstate(divide="ignore", invalid="ignore"):
        lo = np.array([x0, y0, zb], np.float32)
        hi = np.array([x1, y1, zs], np.float32)
        ta = (lo - o) / v
        tb = (hi - o) / v
        tmin = np.nanmax(np.minimum(ta, tb), axis=-1)
        tmax = np.nanmin(np.maximum(ta, tb), axis=-1)
    tmin = np.maximum(tmin, 0)
    tmax = np.minimum(tmax, dmax)
    seglen = np.clip(tmax - tmin, 0, None)
    for hole in holes:
        hole = tuple(hole)
        if hole[0] == "b":
            _, hx0, hx1, hy0, hy1, zin = hole[:6]
            ztop = hole[6] if len(hole) > 6 else 1e4
            with np.errstate(divide="ignore", invalid="ignore"):
                lo2 = np.array([hx0, hy0, zin], np.float32)
                hi2 = np.array([hx1, hy1, ztop], np.float32)
                ta2 = (lo2 - o) / v
                tb2 = (hi2 - o) / v
                c0 = np.nanmax(np.minimum(ta2, tb2), axis=-1)
                c1 = np.nanmin(np.maximum(ta2, tb2), axis=-1)
            dry = np.clip(np.minimum(c1, tmax) - np.maximum(c0, tmin), 0, None)
            seglen = seglen - dry
            continue
        if hole[0] == "c":
            hole = hole[1:]
        cx, cy, r, zin = hole[:4]
        ztop = hole[4] if len(hole) > 4 else 1e4
        ox, oy = o[0] - cx, o[1] - cy
        vx, vy, vz = v[..., 0], v[..., 1], v[..., 2]
        A = vx * vx + vy * vy + 1e-12
        B = 2 * (ox * vx + oy * vy)
        C = ox * ox + oy * oy - r * r
        disc = B * B - 4 * A * C
        ok = disc > 0
        sq = np.sqrt(np.where(ok, disc, 0))
        c0 = (-B - sq) / (2 * A)
        c1 = (-B + sq) / (2 * A)
        with np.errstate(divide="ignore", invalid="ignore"):
            tz = (zin - o[2]) / vz
        up = vz > 0
        # dry = inside cylinder AND above zin
        z_lo = np.where(up, tz, -1e9)
        z_hi = np.where(up, 1e9, tz)
        above_now = o[2] > zin
        z_lo = np.where(~up & above_now, -1e9, z_lo)
        z_hi = np.where(~up & ~above_now, -1e9, z_hi)
        with np.errstate(divide="ignore", invalid="ignore"):
            tt = (ztop - o[2]) / vz
        # and below ztop
        z_lo = np.where(up, z_lo, np.maximum(z_lo, np.where(o[2] > ztop, tt, -1e9)))
        z_hi = np.where(up, np.minimum(z_hi, tt), z_hi)
        lo_ = np.maximum(np.maximum(c0, z_lo), tmin)
        hi_ = np.minimum(np.minimum(c1, z_hi), tmax)
        dry = np.where(ok, np.clip(hi_ - lo_, 0, None), 0)
        seglen = seglen - dry
    return np.clip(seglen, 0, None) * np.linalg.norm(v, axis=-1), tmin, tmax


def surface_hit(o, v, dmax, box, holes):
    x0, x1, y0, y1, zb, zs = box
    with np.errstate(divide="ignore", invalid="ignore"):
        ts = (zs - o[2]) / v[..., 2]
    px = o[0] + ts * v[..., 0]
    py = o[1] + ts * v[..., 1]
    m = (ts > 0) & (ts < dmax) & (px > x0) & (px < x1) & (py > y0) & (py < y1)
    for hole in holes:
        hole = tuple(hole)
        if hole[0] == "b":
            _, hx0, hx1, hy0, hy1, zin = hole[:6]
            if zin < zs - 1e-3 and (len(hole) < 7 or hole[6] >= zs):
                m &= ~((px > hx0) & (px < hx1) & (py > hy0) & (py < hy1))
            continue
        if hole[0] == "c":
            hole = hole[1:]
        cx, cy, r, zin = hole[:4]
        if zin < zs - 1e-3 and (len(hole) < 5 or hole[4] >= zs):
            m &= (px - cx) ** 2 + (py - cy) ** 2 > r * r
    return m, px, py


# ---------------- ink ----------------
def ink_mask(rgb, alpha, depth):
    lum = rgb @ np.array([0.30, 0.55, 0.15], np.float32)
    e = np.zeros(lum.shape, np.float32)
    ld = np.log(np.maximum(depth, 0.05))
    for ax in (0, 1):
        dl = np.abs(np.diff(lum, axis=ax))
        dc = np.abs(np.diff(rgb, axis=ax)).sum(-1)
        dd = np.abs(np.diff(ld, axis=ax))
        da = np.abs(np.diff(alpha, axis=ax))
        ed = np.clip((dd - 0.035) * 25, 0, 1) * (np.minimum(alpha[:-1] if ax == 0 else alpha[:, :-1],
                                                             alpha[1:] if ax == 0 else alpha[:, 1:]) > 0.5)
        ec = np.clip((np.maximum(dl * 1.6, dc * 0.75) - 0.14) * 9, 0, 1)   # only real colour boundaries, no texture specks
        ea = np.clip((da - 0.3) * 3, 0, 1)
        m = np.maximum(np.maximum(ed, ec), ea)
        if ax == 0:
            e[:-1] = np.maximum(e[:-1], m)
            e[1:] = np.maximum(e[1:], m)
        else:
            e[:, :-1] = np.maximum(e[:, :-1], m)
            e[:, 1:] = np.maximum(e[:, 1:], m)
    return e


def soften(m):
    p = np.pad(m, 1, mode="edge")
    return (p[:-2, 1:-1] + p[2:, 1:-1] + p[1:-1, :-2] + p[1:-1, 2:] + 2 * m) / 6


# ---------------- text ----------------
_FONTS = {}


def font(size, path=FONT):
    k = (path, size)
    if k not in _FONTS:
        _FONTS[k] = ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)
    return _FONTS[k]


def draw_text(img, xy, text, size, fill=(255, 255, 255), stroke=(15, 12, 20), sw=None, anchor="mm", scale=1.0,
              rot=0.0, path=FONT, shadow=True, alpha=1.0):
    """Arabic-aware outlined text with a drop shadow; scale/rot animate around the anchor. Sizes are for 1080 wide."""
    k = img.width / 1080.0
    size = max(8, int(size * scale * k))
    sw = None if sw is None else max(0, int(sw * k))
    f = font(size, path)
    sw = int(size * 0.11) if sw is None else sw
    pad = sw * 3 + 20
    bb = f.getbbox(text, direction="rtl" if _is_ar(text) else None, stroke_width=sw)
    w, h = bb[2] - bb[0] + 2 * pad, bb[3] - bb[1] + 2 * pad
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    kw = {"direction": "rtl"} if _is_ar(text) else {}
    org = (pad - bb[0], pad - bb[1])
    if shadow:
        sh = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((org[0] + sw * 0.6, org[1] + sw * 0.9), text, font=f, fill=(0, 0, 0, 150),
                                stroke_width=sw, stroke_fill=(0, 0, 0, 150), **kw)
        layer = Image.alpha_composite(layer, sh.filter(ImageFilter.GaussianBlur(sw * 0.5)))
        d = ImageDraw.Draw(layer)
    d.text(org, text, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke, **kw)
    if rot:
        layer = layer.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < 1:
        a = layer.getchannel("A").point(lambda p: int(p * alpha))
        layer.putalpha(a)
    cx, cy = xy
    ox = {"m": layer.width / 2, "l": pad, "r": layer.width - pad}[anchor[0]]
    oy = {"m": layer.height / 2, "t": pad, "b": layer.height - pad}[anchor[1]]
    img.alpha_composite(layer, (int(cx - ox), int(cy - oy)))


def _is_ar(s):
    return any("\u0600" <= ch <= "\u06ff" for ch in s)


_EMO = {}


def emoji(code, size):
    k = (code, size)
    if k not in _EMO:
        p = [os.path.join(EMOJI, code + e) for e in (".webp", ".png") if os.path.exists(os.path.join(EMOJI, code + e))]
        if not p:
            raise FileNotFoundError("emoji %s missing in %s" % (code, EMOJI))
        im = Image.open(p[0]).convert("RGBA")
        _EMO[k] = im.resize((size, size), Image.LANCZOS)
    return _EMO[k]


MARKS = {"274c": "no", "2705": "yes", "23f8": "pause", "2753": "ask"}


def mark(kind, size, lt):
    """hand-built signs (drawn at 3x, then reduced): a red cross, a green tick, a pause badge, a question mark.
    Strokes draw themselves in over 0.3 s."""
    S = 3 * size
    pad = S // 8
    im = Image.new("RGBA", (S + 2 * pad, S + 2 * pad), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = (S / 2 + pad, S / 2 + pad)
    r = S * 0.46
    grow = min(1.0, lt / 0.3)
    ink = (15, 12, 20, 255)
    if kind in ("no", "yes"):
        body = (235, 64, 58, 255) if kind == "no" else (52, 190, 92, 255)
        lite = (255, 140, 120, 255) if kind == "no" else (140, 235, 150, 255)
        d.ellipse((c[0] - r + S * 0.03, c[1] - r + S * 0.06, c[0] + r + S * 0.03, c[1] + r + S * 0.06), fill=(0, 0, 0, 90))
        d.ellipse((c[0] - r, c[1] - r, c[0] + r, c[1] + r), fill=body, outline=ink, width=int(S * 0.05))
        d.chord((c[0] - r * 0.78, c[1] - r * 0.86, c[0] + r * 0.78, c[1] + r * 0.2), 200, 340, fill=lite)
        wdt = int(S * 0.13)
        if kind == "no":
            q = r * 0.48
            for (x0, y0, x1, y1), g in (((-q, -q, q, q), min(1, 2 * grow)), ((q, -q, -q, q), max(0, 2 * grow - 1))):
                if g > 0:
                    p0 = (c[0] + x0, c[1] + y0)
                    p1 = (c[0] + x0 + (x1 - x0) * g, c[1] + y0 + (y1 - y0) * g)
                    d.line((p0, p1), fill=(255, 255, 255, 255), width=wdt)
                    for p in (p0, p1):
                        d.ellipse((p[0] - wdt / 2, p[1] - wdt / 2, p[0] + wdt / 2, p[1] + wdt / 2), fill=(255, 255, 255, 255))
        else:
            pts = [(c[0] - r * 0.48, c[1] + r * 0.02), (c[0] - r * 0.12, c[1] + r * 0.38), (c[0] + r * 0.52, c[1] - r * 0.34)]
            L1 = math.dist(pts[0], pts[1]); L2 = math.dist(pts[1], pts[2]); u = grow * (L1 + L2)
            path = [pts[0]]
            if u <= L1:
                path.append((pts[0][0] + (pts[1][0] - pts[0][0]) * u / L1, pts[0][1] + (pts[1][1] - pts[0][1]) * u / L1))
            else:
                v = (u - L1) / L2
                path += [pts[1], (pts[1][0] + (pts[2][0] - pts[1][0]) * v, pts[1][1] + (pts[2][1] - pts[1][1]) * v)]
            d.line(path, fill=(255, 255, 255, 255), width=wdt, joint="curve")
            for p in (path[0], path[-1]):
                d.ellipse((p[0] - wdt / 2, p[1] - wdt / 2, p[0] + wdt / 2, p[1] + wdt / 2), fill=(255, 255, 255, 255))
    elif kind == "pause":
        ring = r * (1.0 + 0.10 * (0.5 + 0.5 * math.sin(lt * 5)))
        d.ellipse((c[0] - ring, c[1] - ring, c[0] + ring, c[1] + ring), outline=(255, 221, 51, 200), width=int(S * 0.035))
        q = r * 0.82
        d.rounded_rectangle((c[0] - q + S * 0.03, c[1] - q + S * 0.06, c[0] + q + S * 0.03, c[1] + q + S * 0.06),
                            radius=int(q * 0.35), fill=(0, 0, 0, 90))
        d.rounded_rectangle((c[0] - q, c[1] - q, c[0] + q, c[1] + q), radius=int(q * 0.35), fill=(40, 120, 230, 255),
                            outline=ink, width=int(S * 0.05))
        bw, bh = q * 0.24, q * 0.56
        for sx in (-1, 1):
            x = c[0] + sx * q * 0.30
            d.rounded_rectangle((x - bw, c[1] - bh, x + bw, c[1] + bh), radius=int(bw * 0.5), fill=(255, 255, 255, 255))
    elif kind == "ask":
        f = font(int(S * 1.45))
        wob = 6 * math.sin(lt * 4)
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(lay)
        dl.text((c[0] + S * 0.04, c[1] + S * 0.07), "؟", font=f, fill=(0, 0, 0, 110), anchor="mm")
        dl.text(c, "؟", font=f, fill=(255, 221, 51, 255), anchor="mm", stroke_width=int(S * 0.045), stroke_fill=ink)
        im = lay.rotate(wob, resample=Image.BICUBIC)
    return im.resize((im.width // 3, im.height // 3), Image.LANCZOS)


def project(pt, M, f_px, W, H, shift_y=0.0):
    M = np.array(M, np.float32)
    R, o = M[:3, :3], M[:3, 3]
    pc = R.T @ (np.array(pt, np.float32) - o)
    if pc[2] >= -1e-3:
        return None
    return (W / 2 + f_px * pc[0] / -pc[2], H / 2 - f_px * pc[1] / -pc[2] + shift_y * H)


# ---------------- overlays (episode graphics) ----------------
def draw_overlays(img, ovs, t, cam, W, H, f_px):
    for ov in ovs:
        t0, t1 = ov["t0"], ov["t1"]
        if not (t0 <= t < t1):
            continue
        lt, du = t - t0, t1 - t0
        pin = 1.0 if t0 <= 0 else min(1.0, lt / 0.18)
        pop = 1 + 0.35 * (1 - pin) ** 2 if ov.get("pop", True) else 1.0
        out = min(1.0, (t1 - t) / 0.12)
        alpha = min(pin * 1.5, 1.0) * out
        kind = ov["type"]
        if "anchor" in ov:
            a = cam.get("anchors", {}).get(ov["anchor"])
            if a is None:
                continue
            p = project(a, cam["m"], f_px, W, H, cam.get("shift_y", 0.0))
            if p is None:
                continue
            xy = (p[0] + ov.get("dx", 0) * W / 1080, p[1] + ov.get("dy", 0) * W / 1080)
            if 0.60 * H < xy[1] < 0.80 * H:          # never sit on the word captions
                xy = (xy[0], 0.60 * H)
        else:
            xy = (ov.get("x", 0.5) * W, ov.get("y", 0.5) * H)
        if kind == "text":
            ft = font(int(ov.get("size", 110) * W / 1080))
            bb = ft.getbbox(ov["text"], direction="rtl" if _is_ar(ov["text"]) else None)
            hw = (bb[2] - bb[0]) / 2 + 30
            xy = (min(max(xy[0], hw), W - hw), xy[1])
            draw_text(img, xy, ov["text"], ov.get("size", 110), fill=tuple(ov.get("fill", (255, 255, 255))),
                      stroke=tuple(ov.get("stroke", (15, 12, 20))), scale=pop * ov.get("scale", 1.0),
                      rot=ov.get("rot", 0) * (1 - 0.3 * (1 - pin)), alpha=alpha, path=ov.get("font", FONT))
        elif kind == "card":   # rounded pill with text
            if ov.get("text") == "تابعنا" and "anchor" not in ov:
                xy = (0.5 * W, xy[1])
            f = font(int(ov.get("size", 90) * W / 1080))
            txt = ov["text"]
            bb = f.getbbox(txt, direction="rtl" if _is_ar(txt) else None)
            w, h = bb[2] - bb[0] + 80, bb[3] - bb[1] + 56
            w, h = int(w * pop), int(h * pop)
            xy = (min(max(xy[0], w / 2 + 24), W - w / 2 - 24), xy[1])   # keep the whole pill on screen
            layer = Image.new("RGBA", (w + 16, h + 16), (0, 0, 0, 0))
            d = ImageDraw.Draw(layer)
            d.rounded_rectangle((8, 12, w + 8, h + 12), radius=h // 2, fill=(0, 0, 0, 110))
            d.rounded_rectangle((4, 4, w + 4, h + 4), radius=h // 2, fill=tuple(ov.get("bg", (255, 214, 40))),
                                outline=(15, 12, 20), width=7)
            if ov.get("rot"):
                layer = layer.rotate(ov["rot"], resample=Image.BICUBIC, expand=True)
            if alpha < 1:
                layer.putalpha(layer.getchannel("A").point(lambda q: int(q * alpha)))
            img.alpha_composite(layer, (int(xy[0] - layer.width / 2), int(xy[1] - layer.height / 2)))
            draw_text(img, xy, txt, ov.get("size", 90), fill=tuple(ov.get("fill", (25, 20, 30))), stroke=(255, 255, 255),
                      sw=0, scale=pop, rot=ov.get("rot", 0), shadow=False, alpha=alpha)
        elif kind == "emoji":    # no emoji art on screen (moaz Dec 20): a few signs become drawn marks, the rest are dropped
            m = MARKS.get(ov["code"])
            if m is None:
                continue
            s = int(ov.get("size", 160) * pop * W / 1080 * 1.05)
            e = mark(m, max(16, s), lt)
            if alpha < 1:
                e = e.copy()
                e.putalpha(e.getchannel("A").point(lambda q: int(q * alpha)))
            img.alpha_composite(e, (int(xy[0] - e.width / 2), int(xy[1] - e.height / 2)))
        elif kind == "ruler":   # vertical depth ruler between two 3D anchors
            a = project(cam["anchors"][ov["top"]], cam["m"], f_px, W, H, cam.get("shift_y", 0.0))
            b = project(cam["anchors"][ov["bot"]], cam["m"], f_px, W, H, cam.get("shift_y", 0.0))
            if a and b:
                d = ImageDraw.Draw(img)
                grow = min(1.0, lt / 0.6)
                yb = a[1] + (b[1] - a[1]) * grow
                x = a[0] + ov.get("dx", 0)
                d.line((x, a[1], x, yb), fill=(255, 255, 255, int(255 * alpha)), width=10)
                d.line((x, a[1], x, yb), fill=(255, 214, 40, int(255 * alpha)), width=5)
                for k in range(int(ov.get("ticks", 4)) + 1):
                    y = a[1] + (b[1] - a[1]) * k / ov.get("ticks", 4)
                    if y <= yb:
                        d.line((x - 22, y, x + 22, y), fill=(255, 214, 40, int(255 * alpha)), width=6)
                if grow > 0.5:
                    draw_text(img, (x + ov.get("tdx", -120), (a[1] + yb) / 2), ov["text"], ov.get("size", 100),
                              fill=(255, 214, 40), alpha=alpha, scale=pop)
        elif kind == "scope":   # telescope circle
            r = ov.get("r", 0.42) * W
            m = Image.new("L", (W, H), 255)
            ImageDraw.Draw(m).ellipse((W / 2 - r, H * ov.get("y", 0.45) - r, W / 2 + r, H * ov.get("y", 0.45) + r), fill=0)
            m = m.filter(ImageFilter.GaussianBlur(6))
            black = Image.new("RGBA", (W, H), (10, 10, 14, 255))
            black.putalpha(m)
            img.alpha_composite(black)
            ImageDraw.Draw(img).ellipse((W / 2 - r, H * ov.get("y", 0.45) - r, W / 2 + r, H * ov.get("y", 0.45) + r),
                                        outline=(60, 60, 70, 255), width=14)
        elif kind == "pie":   # fraction pie: parts [(frac, rgb)], fills one by one
            cx, cy = xy
            r = ov.get("r", 260)
            d = ImageDraw.Draw(img)
            d.ellipse((cx - r - 10, cy - r - 10 + 14, cx + r + 10, cy + r + 10 + 14), fill=(0, 0, 0, 90))
            d.ellipse((cx - r - 8, cy - r - 8, cx + r + 8, cy + r + 8), fill=(255, 255, 255, 255), outline=(15, 12, 20), width=8)
            a0 = -90.0
            for k, (fr, col, tk) in enumerate(ov["parts"]):
                g = min(1.0, max(0.0, (t - tk) / 0.35))
                if g <= 0:
                    a0 += 360 * fr
                    continue
                d.pieslice((cx - r, cy - r, cx + r, cy + r), a0, a0 + 360 * fr * g, fill=tuple(col) + (255,),
                           outline=(15, 12, 20), width=6)
                a0 += 360 * fr
            if ov.get("gap_glow") and t >= ov["gap_glow"]:
                gg = 0.5 + 0.5 * math.sin((t - ov["gap_glow"]) * 9)
                gc = tuple(ov.get("gap_col", (255, 60, 60)))
                d.pieslice((cx - r, cy - r, cx + r, cy + r), a0, 270, fill=gc + (int(120 + 120 * gg),),
                           outline=(15, 12, 20), width=6)
        elif kind == "frac":   # stacked fraction on a round badge: num over den
            sz = ov.get("size", 120) * pop
            sc = W / 1080
            r = int(sz * 0.95 * sc)
            cx, cy = xy
            d = ImageDraw.Draw(img)
            if ov.get("bg"):
                d.ellipse((cx - r, cy - r + 10 * sc, cx + r, cy + r + 10 * sc), fill=(0, 0, 0, int(90 * alpha)))
                d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=tuple(ov["bg"]) + (int(255 * alpha),),
                          outline=(15, 12, 20, int(255 * alpha)), width=max(2, int(7 * sc)))
            fill = tuple(ov.get("fill", (255, 255, 255)))
            draw_text(img, (cx, cy - 0.42 * sz * sc), str(ov["num"]), sz * 0.62, fill=fill, alpha=alpha)
            bw, bh = 0.55 * sz * sc, max(3, 0.07 * sz * sc)
            d.rounded_rectangle((cx - bw / 2 - 3, cy - bh / 2 - 3, cx + bw / 2 + 3, cy + bh / 2 + 3), radius=int(bh),
                                fill=(15, 12, 20, int(255 * alpha)))
            d.rounded_rectangle((cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2), radius=int(bh / 2),
                                fill=fill + (int(255 * alpha),))
            draw_text(img, (cx, cy + 0.42 * sz * sc), str(ov["den"]), sz * 0.62, fill=fill, alpha=alpha)
        elif kind == "flash":
            g = max(0.0, 1 - lt / max(0.01, du))
            img.alpha_composite(Image.new("RGBA", (W, H), tuple(ov.get("col", (255, 255, 255))) + (int(200 * g),)))
        elif kind == "fn":
            ov["fn"](img, t, lt, du, cam, W, H, f_px)


# ---------------- captions ----------------
def caption(img, words, t, W, H, hl):
    cur = None
    for i, w in enumerate(words):
        nxt = words[i + 1]["t0"] if i + 1 < len(words) and words[i + 1]["line"] == w["line"] else w["t1"] + 0.12
        if w["t0"] - 0.02 <= t < nxt:
            cur = w
            break
    if cur is None:
        return
    lt = t - cur["t0"]
    s = 1 + 0.22 * max(0.0, 1 - lt / 0.10) ** 2
    word = cur["show"].strip("،,.:؟?!…")
    key = word in hl or any(ch.isdigit() for ch in word)
    draw_text(img, (W / 2, H * 0.70), word, 150, fill=(255, 221, 51) if key else (255, 255, 255),
              stroke=(12, 10, 16), sw=16, scale=s)


# ---------------- particles ----------------
def bubbles(img, t, n, seed, W, H, area=(0, 0, 1, 1), rise=260, big=1.0):
    d = ImageDraw.Draw(img)
    rnd = np.random.RandomState(seed)
    x0, y0, x1, y1 = area
    for i in range(n):
        x = (x0 + (x1 - x0) * rnd.rand()) * W
        sp = rise * (0.6 + 0.8 * rnd.rand())
        y = (y1 * H) - ((rnd.rand() * H + sp * t) % ((y1 - y0) * H + 80))
        x += 14 * math.sin(t * 3 + i)
        r = (6 + 18 * rnd.rand() ** 2) * big
        d.ellipse((x - r, y - r, x + r, y + r), fill=(220, 245, 255, 90), outline=(255, 255, 255, 230), width=3)
        d.ellipse((x - r * 0.45, y - r * 0.55, x - r * 0.1, y - r * 0.2), fill=(255, 255, 255, 220))


def rays(H, W, t, strength=0.12):
    x = np.linspace(0, 1, W, dtype=np.float32)
    s = np.zeros(W, np.float32)
    for k, (f, p) in enumerate(((7.0, 0.3), (13.0, 1.1), (3.0, 2.0), (21.0, 0.7))):
        s += np.clip(np.sin(x * f * math.pi + p + 0.25 * t * (1 + k * 0.3)), 0, 1) ** 6
    y = np.linspace(1, 0, H, dtype=np.float32)[:, None]
    return (s[None, :] * y ** 1.5 * strength)[..., None]


# ---------------- frame ----------------
class Ctx:
    pass


def render_frame(f, C):
    cam = json.load(open(os.path.join(C.frames, "k_%05d.json" % f)))
    rgba = np.asarray(Image.open(os.path.join(C.frames, "c_%05d.png" % f)), np.float32) / 255.0
    dep = np.asarray(Image.open(os.path.join(C.frames, "d_%05d.png" % f)), np.float32) / 65535.0 * (FAR - NEAR) + NEAR
    H, W = rgba.shape[:2]
    t = cam["t"]
    shot = C.shots[cam["shot"]]
    look = dict(shot.get("look", {}))
    look.update(cam.get("dyn") or {})
    M = np.array(cam["m"], np.float32)
    R, o = M[:3, :3], M[:3, 3]
    f_px = cam["lens"] / cam["sh"] * H
    dc = cam_dirs(W, H, f_px, -cam.get("shift_y", 0.0))
    v = dc @ R.T
    rgb, a = rgba[..., :3], rgba[..., 3]
    bgdep = dep > FAR * 0.995
    dep = np.where(bgdep, 1e5, dep)
    # background
    bg = look.get("bg", "sky")
    if bg in SKIES:
        back = sky(v, bg, look.get("sun"))
        if look.get("clouds", bg in ("sky", "desert", "sunset")):
            cm = clouds(v, t)
            back = back + (np.array([1, 1, 1], np.float32) - back) * cm * 0.9
    elif bg.startswith("grad:"):
        _, top, bot = bg.split(":")
        back = flat_bg(H, W, top, bot)
    else:
        back = flat_bg(H, W, "1b6fd0", "0b3a80")
    ink = ink_mask(rgb, a, dep) if look.get("ink", True) else None
    col = rgb * a[..., None] + back * (1 - a[..., None])
    if ink is not None:
        e = soften(np.clip(ink * 1.3, 0, 1)) * look.get("ink_k", 0.9)
        col = col * (1 - e[..., None]) + INK * e[..., None]
    # water
    wt = look.get("water")
    if wt:
        box = wt["box"]
        holes = [tuple(h) for h in wt.get("holes", [])]
        L, tmin, tmax = water_len(o, v, dep, box, holes)
        k = wt.get("k", 22.0)
        amt = 1 - np.exp(-L / k)
        if wt.get("amin"):     # small tanks: any water reads as water, even a thin slice
            amt = np.where(L > 0.02, np.maximum(amt, wt["amin"]), amt)
        deep = hexc(wt.get("deep", "0a4fa8"))
        shallow = hexc(wt.get("shallow", "37b6f0"))
        wc = lerp(shallow, deep, np.clip(L / wt.get("kd", 60.0), 0, 1)[..., None])
        a2 = np.clip(amt * wt.get("dens", 1.0), 0, 0.97)[..., None]
        col = col * (1 - a2) + wc * a2
        # waterline / box edges (ink)
        Lm = np.clip(L / 3.0, 0, 1)
        we = np.zeros_like(Lm)
        we[:-1] = np.maximum(we[:-1], np.abs(np.diff(Lm, axis=0)))
        we[:, :-1] = np.maximum(we[:, :-1], np.abs(np.diff(Lm, axis=1)))
        we = soften(np.clip((we - 0.25) * 3, 0, 1))[..., None] * 0.55
        col = col * (1 - we) + hexc("0b2a5c") * we
        sm, px, py = surface_hit(o, v, dep, box, holes)
        if sm.any():
            rip = 0.5 + 0.5 * np.sin(0.35 * px + 0.6 * np.sin(0.21 * py + t) + 1.1 * t) * np.cos(0.27 * py - 0.8 * t)
            above = o[2] > box[5]
            sk = (0.26 if above else 0.35) + 0.05 * rip
            scol = hexc("bfeeff") if above else hexc("9fe3ff")
            col = np.where(sm[..., None], col * (1 - sk[..., None]) + scol * sk[..., None], col)
        if o[2] < box[5] and box[0] < o[0] < box[1] and box[2] < o[1] < box[3]:
            col = col + rays(H, W, t, look.get("rays", 0.16)) * np.array([0.8, 0.95, 1.0], np.float32)
    # vivid grade (moaz Dec 19: "more energy and vividness"): saturation up + a gentle S-curve for punch
    g = col.mean(-1, keepdims=True)
    col = np.clip(g + (col - g) * look.get("sat", 1.28), 0, 1)
    col = col + look.get("punch_curve", 0.18) * (col - 0.5) * (1 - np.abs(2 * col - 1))
    if look.get("tint"):
        tc = hexc(look["tint"][0])
        col = col * (1 - look["tint"][1]) + tc * look["tint"][1]
    if look.get("vignette", 0.22):
        yy, xx = np.ogrid[:H, :W]
        r2 = ((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2
        col = col * (1 - look.get("vignette", 0.22) * np.clip(r2 - 0.35, 0, 1)[..., None])
    img = Image.fromarray((np.clip(col, 0, 1) * 255 + 0.5).astype(np.uint8)).convert("RGBA")
    if look.get("bubbles"):
        b = look["bubbles"]
        bubbles(img, t, b.get("n", 26), b.get("seed", 7), W, H, tuple(b.get("area", (0, 0, 1, 1))), b.get("rise", 260),
                b.get("big", 1.0))
    # sub-cuts inside a long shot: a jump punch-in every SUBCUT seconds plus a slow push, so the picture never rests
    sc = look.get("subcut", 1.3)
    if sc:
        seg, st = int(cam["lt"] // sc), cam["lt"] % sc
        z = (1.0, 1.10, 1.04, 1.13)[seg % 4] + 0.025 * st / sc
        if seg and st < 0.16:
            z += 0.05 * (1 - st / 0.16) ** 2
        w2, h2 = int(W / z), int(H / z)
        x0, y0 = (W - w2) // 2, int((H - h2) * 0.42)
        img = img.crop((x0, y0, x0 + w2, y0 + h2)).resize((W, H), Image.BILINEAR)
    draw_overlays(img, C.ovs, t, cam, W, H, f_px)
    if C.caps:
        caption(img, C.words, t, W, H, C.hl)
    # zoom punch at each cut
    lt = cam["lt"]
    if lt < 0.22 and cam["shot"] > 0 and look.get("punch", True):
        z = 1 + 0.07 * (1 - lt / 0.22) ** 2
        w2, h2 = int(W / z), int(H / z)
        img = img.crop(((W - w2) // 2, (H - h2) // 2, (W - w2) // 2 + w2, (H - h2) // 2 + h2)).resize((W, H), Image.BILINEAR)
    return np.asarray(img.convert("RGB"))


_C = None


def _init(args):
    global _C
    ep_path, tl_path, frames, caps = args
    _C = make_ctx(ep_path, tl_path, frames, caps)


def _work(f):
    return f, render_frame(f, _C).tobytes()


def make_ctx(ep_path, tl_path, frames, caps=True):
    C = Ctx()
    C.frames = frames
    C.T = TL(tl_path)
    ep = load_ep(ep_path)
    sj = json.load(open(os.path.join(frames, "shots.json")))
    C.shots = sj["shots"]
    C.fps = sj["fps"]
    C.n = sj["n"]
    C.ovs = ep.overlays(C.T) if hasattr(ep, "overlays") else []
    _cp = set(int(x) for x in open(os.path.join(HERE, "fonts", "Lalezar.codepoints")).read().split())
    for ov in C.ovs:
        miss = [ch for ch in str(ov.get("text", "")) if not ch.isspace() and ord(ch) not in _cp]
        if miss and ov.get("font", FONT) == FONT:
            raise SystemExit("GLYPH MISSING in font (would draw a box): %r in %r" % ("".join(miss), ov.get("text")))
    C.words = C.T.words
    C.hl = set(getattr(ep, "HIGHLIGHT", []))
    C.caps = caps
    return C


def main():
    argv = sys.argv[1:]
    ep_path, tl_path, frames, out = argv[:4]
    opt = {argv[i]: argv[i + 1] for i in range(4, len(argv) - 1) if argv[i].startswith("--")}
    C = make_ctx(ep_path, tl_path, frames)
    if "--still" in opt:
        f = int(opt["--still"])
        Image.fromarray(render_frame(f, C)).save(out)
        return
    a, b = (int(x) for x in opt.get("--frames", f"0:{C.n}").split(":"))
    b = min(b, C.n)
    have = sorted(int(x[2:7]) for x in os.listdir(frames) if x.startswith("k_"))
    fl = [f for f in have if a <= f < b]
    W, H = Image.open(os.path.join(frames, "c_%05d.png" % fl[0])).size
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(C.fps), "-i", "-"]
    if "--audio" in opt:
        cmd += ["-i", opt["--audio"], "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "192k", "-shortest"]
    cmd += ["-c:v", "libx264", "-preset", opt.get("--preset", "medium"), "-crf", opt.get("--crf", "18"),
            "-pix_fmt", "yuv420p", "-movflags", "+faststart", out]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    jobs = int(opt.get("--jobs", 4))
    with Pool(jobs, initializer=_init, initargs=((ep_path, tl_path, frames, True),)) as pool:
        for i, (f, buf) in enumerate(pool.imap(_work, fl, chunksize=2)):
            ff.stdin.write(buf)
            if i % 60 == 0:
                print(f"[post] {i}/{len(fl)}", flush=True)
    ff.stdin.close()
    ff.wait()
    print("[post] wrote", out)


if __name__ == "__main__":
    main()
