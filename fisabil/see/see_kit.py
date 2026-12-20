# -*- coding: utf-8 -*-
"""FS line 7 «شوف بعينك» (codes FS-V###): SILENT visual line. One unbelievable number -> one picture.

Look: real-light 3D objects on a deep night backdrop, glass water, big clean Arabic captions (Alexandria).
No characters, no emoji, no narration: music + SFX + on-screen text only.

Kit parts: text images (Pillow/raqm), globe renderer (numpy + cv2.remap over an equirect map), skia overlay
drawn straight onto the frame, easing, synth SFX, multi-process frame pipe to ffmpeg.
"""
import os, sys, math, subprocess
import numpy as np
import cv2
import skia
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import fs_rules

W, H, FPS = 1080, 1920, 60
A = os.path.join(HERE, "assets")
FONTS = {
    "x": os.path.join(A, "Alexandria-ExtraBold.ttf"),
    "m": os.path.join(A, "Alexandria-Medium.ttf"),
    "t": os.path.join(os.path.dirname(HERE), "assets", "fonts", "Tajawal-Bold.ttf"),
    "tk": os.path.join(os.path.dirname(HERE), "assets", "fonts", "Tajawal-Black.ttf"),
}
FALLBACK = {"x": "tk", "m": "t"}          # Alexandria (Arabic subset) has no Latin punctuation: those runs use Tajawal
MAXW = 1000
WHITE, GOLD, ICE = (255, 255, 255), (255, 200, 61), (150, 225, 255)


# ---------------- easing ----------------
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def ease_out(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ease_io(x):
    x = clamp(x)
    return 4 * x * x * x if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def back(x, s=1.9):
    x = clamp(x)
    return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2


def seg(t, a, b):
    return clamp((t - a) / (b - a)) if b > a else float(t >= b)


def lerp(a, b, k):
    return a + (b - a) * k


# ---------------- text ----------------
_fcache, _tcache = {}, {}


def _font(key, size):
    k = (key, size)
    if k not in _fcache:
        _fcache[k] = ImageFont.truetype(FONTS[key], size, layout_engine=ImageFont.Layout.RAQM)
    return _fcache[k]


_cmaps = {}


def _cmap(key):
    if key not in _cmaps:
        from fontTools.ttLib import TTFont
        _cmaps[key] = TTFont(FONTS[key]).getBestCmap()
    return _cmaps[key]


def missing_glyphs(text, key):
    """Characters of `text` that neither the font nor its fallback can draw (would show as boxes)."""
    fb = FALLBACK.get(key)
    return sorted({c for c in text if not c.isspace() and ord(c) not in _cmap(key)
                   and not (fb and ord(c) in _cmap(fb))})


def _runs(text, key):
    """Split into (font_key, run) in logical order; spaces stay with the current run."""
    fb, runs = FALLBACK.get(key), []
    for ch in text:
        k = key if (ch.isspace() or ord(ch) in _cmap(key) or not fb) else fb
        if ch.isspace() and runs:
            k = runs[-1][0]
        if runs and runs[-1][0] == k:
            runs[-1][1] += ch
        else:
            runs.append([k, ch])
    return runs


def text_img(text, size, color=WHITE, font="x", shadow=True):
    """RGBA uint8 (premultiplied) image of one RTL line, tightly cropped, with a soft dark shadow."""
    k = (text, size, color, font, shadow)
    if k in _tcache:
        return _tcache[k]
    bad = missing_glyphs(text, font)
    if bad:
        raise SystemExit(f"box glyph risk: font {font} lacks {bad!r} in {text!r}")
    runs = [(_font(fk, size), r) for fk, r in _runs(text, font)]
    ws = [f.getlength(r, direction="rtl", language="ar") for f, r in runs]
    pad = size
    w = int(sum(ws)) + 2 * pad
    h = int(size * 2.4) + 2 * pad
    lay = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(lay)
    x = w - pad
    for (f, r), rw in zip(runs, ws):                      # logical order laid out right to left
        x -= rw
        d.text((x, pad + size), r, font=f, fill=255, direction="rtl", language="ar", anchor="ls")
    box = lay.getbbox()
    m = int(size * 0.35) if shadow else 2
    box = (max(0, box[0] - m), max(0, box[1] - m), min(w, box[2] + m), min(h, box[3] + m))
    lay = lay.crop(box)
    a = np.asarray(lay, np.float32) / 255
    out = np.zeros(a.shape + (4,), np.float32)
    if shadow:
        sh = np.asarray(lay.filter(ImageFilter.GaussianBlur(size * 0.11)), np.float32) / 255
        sh = np.clip(sh * 1.5, 0, 1) * 0.8
        out[..., 3] = sh
    for i in range(3):
        out[..., i] = out[..., i] * (1 - a) + color[i] / 255 * a
    out[..., 3] = out[..., 3] * (1 - a) + a
    arr = (np.clip(out, 0, 1) * 255).astype(np.uint8)
    img = skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.kRGBA_8888_ColorType,
                               alphaType=skia.kPremul_AlphaType)
    _tcache[k] = img
    return img


def draw_text(c, text, x, y, size, color=WHITE, font="x", alpha=1.0, scale=1.0, shadow=True):
    """Draw centred at (x, y)."""
    if alpha <= 0.004:
        return
    img = text_img(text, size, color, font, shadow)
    if img.width() * scale > MAXW:                       # never run off the safe width
        scale = MAXW / img.width()
    p = skia.Paint(AntiAlias=True, Alphaf=clamp(alpha))
    c.save()
    c.translate(x, y)
    c.scale(scale, scale)
    c.drawImage(img, -img.width() / 2, -img.height() / 2,
                skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), p)
    c.restore()


INK = (12, 10, 24)


def boxed(c, text, x, y, size, alpha=1.0, scale=1.0, fill=GOLD, ink=INK, tilt=-2.5, wipe=1.0):
    """Trend caption: dark text on a slanted colour block that wipes in from the right (RTL)."""
    if alpha <= 0.01:
        return
    size = int(round(size))
    img = text_img(text, size, ink, "x", shadow=False)
    s = min(scale, MAXW / (img.width() + size * 0.9))
    w, h = (img.width() + size * 0.9) * s, (img.height() + size * 0.42) * s
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    sh = skia.Paint(AntiAlias=True, Color=skia.Color(0, 0, 0, int(150 * alpha)))
    sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14))
    c.drawRect(skia.Rect.MakeXYWH(-w / 2 + 10, -h / 2 + 14, w, h), sh)
    ww = w * ease_out(wipe)
    c.drawRect(skia.Rect.MakeXYWH(w / 2 - ww, -h / 2, ww, h),
               skia.Paint(AntiAlias=True, Color=skia.Color(*fill, int(255 * alpha))))
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(w / 2 - ww, -h / 2, ww, h))
    c.scale(s, s)
    p = skia.Paint(AntiAlias=True, Alphaf=clamp(alpha))
    c.drawImage(img, -img.width() / 2, -img.height() / 2,
                skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), p)
    c.restore()
    c.restore()


def caption(c, t, t0, t1, text, y, size, color=WHITE, font="x", pop=0.28, out=0.22):
    """Kinetic caption. Gold lines become highlighter blocks that wipe in; white lines slam in from big."""
    if t < t0 or t > t1 + out:
        return
    k = seg(t, t0, t0 + pop)
    a = clamp(k * 2.2) * (1 - seg(t, t1, t1 + out))
    if color == GOLD:
        boxed(c, text, W / 2, y, size * 0.86, a, 0.9 + 0.1 * back(k), wipe=seg(t, t0, t0 + 0.2))
    else:
        img = text_img(text, size, color, font, True)
        sc = min(1.0, MAXW / img.width())
        wv = img.width() * sc
        wk = ease_out(seg(t, t0, t0 + 0.45))
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(W / 2 + wv / 2 - wv * wk - 8, 0, W, H))
        draw_text(c, text, W / 2, y + (1 - ease_out(k)) * 18, size, color, font, a)
        c.restore()


# ---------------- backdrop ----------------
def backdrop(seed=7):
    """Deep night gradient + soft nebula + stars. uint8 RGB."""
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = yy / H
    top, bot = np.array([4, 8, 26], np.float32), np.array([22, 9, 52], np.float32)
    img = top + (bot - top) * v[..., None] ** 1.3
    for (cx, cy, r, col, k) in [(180, 420, 620, (10, 70, 110), 0.55), (930, 1560, 700, (90, 20, 110), 0.5),
                                (540, 1040, 760, (20, 60, 140), 0.45)]:
        d = np.exp(-(((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * (r * 0.5) ** 2)))
        img += d[..., None] * np.array(col, np.float32) * k
    n = 520
    sx, sy = rng.integers(2, W - 2, n), rng.integers(2, H - 2, n)
    sb = rng.random(n) ** 3 * 200 + 30
    star = np.zeros((H, W), np.float32)
    star[sy, sx] = sb
    big = rng.random(n) > 0.86
    star2 = np.zeros((H, W), np.float32)
    star2[sy[big], sx[big]] = sb[big] * 2.2
    star = star + cv2.GaussianBlur(star2, (0, 0), 1.6) * 2.6
    tint = np.stack([star * 0.92, star * 0.96, star], -1)
    img = img + tint + rng.random((H, W, 1), dtype=np.float32) * 1.6
    return np.clip(img, 0, 255).astype(np.uint8)


# ---------------- globe ----------------
class Globe:
    """Orthographic lit globe from an equirectangular map, with a wet->dry blend driven by a drain-order map."""

    def __init__(self, path, tw=4096, water=True):
        im = Image.open(path).convert("RGB").resize((tw, tw // 2), Image.LANCZOS)
        wet = np.asarray(im, np.float32)
        if not water:                                     # plain body (the Moon): no drain
            self.wet = self.dry = wet.astype(np.uint8)
            self.order = np.zeros(wet.shape[:2], np.float32)
            self.tw, self.th = tw, tw // 2
            self._p, self._tex = None, None
            return
        r, g, b = wet[..., 0], wet[..., 1], wet[..., 2]
        lum = (0.3 * r + 0.59 * g + 0.11 * b)
        ice = (np.minimum(np.minimum(r, g), b) > 165)
        ocean = (b > r * 1.15) & (b > g * 0.9) & ~ice
        ocean = cv2.morphologyEx(ocean.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0
        rng = np.random.default_rng(3)
        hh, ww = lum.shape

        def noise(sc, amp):
            n = rng.random((hh // sc + 2, ww // sc + 2), dtype=np.float32)
            return (cv2.resize(n, (ww, hh), interpolation=cv2.INTER_CUBIC) - 0.5) * amp

        ol = lum[ocean]
        lo, hi = np.percentile(ol, 2), np.percentile(ol, 98)
        depth = cv2.GaussianBlur(np.clip((lum - lo) / (hi - lo), 0, 1), (0, 0), 3.0)                    # 0 deep .. 1 shallow
        relief = np.clip(depth ** 0.7 + noise(48, 0.08) + noise(12, 0.07) + noise(3, 0.06), 0, 1)
        deep, shal = np.array([62, 46, 36], np.float32), np.array([196, 160, 118], np.float32)
        seabed = deep + (shal - deep) * relief[..., None]
        rock = np.array([150, 132, 114], np.float32) * (0.72 + 0.4 * (lum[..., None] / 255)) \
            * (1 + noise(6, 0.25))[..., None]
        dry = wet.copy()
        dry[ocean] = seabed[ocean]
        dry[ice] = rock[ice]
        soft = cv2.GaussianBlur((ocean | ice).astype(np.float32), (0, 0), 2.0)[..., None]
        dry = wet * (1 - soft) + dry * soft
        order = np.where(ocean, 1 - depth, 0.35) + noise(64, 0.25)        # shallow water leaves first
        order = np.clip(order, 0, 1) * 0.9
        self.wet, self.dry = wet.astype(np.uint8), np.clip(dry, 0, 255).astype(np.uint8)
        self.order = order.astype(np.float32)
        self.water = (ocean | ice)
        self.tw, self.th = ww, hh
        self._p, self._tex = None, None

    def tex(self, p):
        """Map with drain progress p (0 wet .. 1 dry)."""
        p = round(float(p), 3)
        if p != self._p:
            if p <= 0:
                self._tex = self.wet
            elif p >= 1:
                self._tex = self.dry
            else:
                m = np.clip((p * 1.12 - self.order) / 0.07, 0, 1)
                m = (m * m * (3 - 2 * m) * 255).astype(np.uint16)[..., None]
                self._tex = ((self.wet.astype(np.uint16) * (255 - m) + self.dry.astype(np.uint16) * m) // 255
                             ).astype(np.uint8)
            self._p = p
        return self._tex

    def draw(self, frame, cx, cy, R, lon0, lat0, p=0.0, light=(-0.5, 0.52, 0.69), air=1.0, alpha=1.0, gain=1.0):
        """Draw onto frame (H,W,4 uint8). lon0/lat0 = degrees at the disc centre."""
        Rg = R * 1.13
        x0, x1 = max(0, int(cx - Rg)), min(W, int(cx + Rg) + 1)
        y0, y1 = max(0, int(cy - Rg)), min(H, int(cy + Rg) + 1)
        if x1 <= x0 or y1 <= y0:
            return
        X = ((np.arange(x0, x1, dtype=np.float32) + 0.5 - cx) / R)[None, :]
        Y = (-(np.arange(y0, y1, dtype=np.float32) + 0.5 - cy) / R)[:, None]
        r2 = X * X + Y * Y
        inside = r2 < 1
        Z = np.sqrt(np.clip(1 - r2, 0, 1))
        la = math.radians(lat0)
        yp = Y * math.cos(la) + Z * math.sin(la)
        zp = -Y * math.sin(la) + Z * math.cos(la)
        lat = np.arcsin(np.clip(yp, -1, 1))
        lon = math.radians(lon0) + np.arctan2(np.broadcast_to(X, zp.shape), zp)
        u = ((lon / (2 * math.pi) + 0.5) % 1.0) * self.tw - 0.5
        v = (0.5 - lat / math.pi) * self.th - 0.5
        col = cv2.remap(self.tex(p), u.astype(np.float32), v.astype(np.float32), cv2.INTER_LINEAR,
                        borderMode=cv2.BORDER_WRAP).astype(np.float32)
        L = np.array(light, np.float32)
        L /= np.linalg.norm(L)
        nl = X * L[0] + Y * L[1] + Z * L[2]
        shade = 0.10 + 1.02 * np.clip(nl, 0, 1) ** 0.85
        col *= shade[..., None]
        lit = np.clip(nl * 1.6 + 0.35, 0, 1)
        fres = (1 - Z) ** 2.6 * lit * air
        col += fres[..., None] * np.array([70, 150, 255], np.float32) * 1.15
        rr = np.sqrt(r2)
        edge = np.clip((1 - rr) * R, 0, 1)                                 # AA at the limb
        halo = np.exp(-np.clip(rr - 1, 0, None) / 0.035) * (rr >= 1) * np.clip(
            (X * L[0] + Y * L[1]) / np.maximum(rr, 1e-6) * 0.9 + 0.55, 0.12, 1) * 0.62 * air
        dst = frame[y0:y1, x0:x1, :3].astype(np.float32)
        col *= gain
        halo *= alpha
        a = (edge * inside * alpha)[..., None]
        dst = dst * (1 - a) + np.clip(col, 0, 255) * a
        dst += halo[..., None] * np.array([80, 160, 255], np.float32)
        frame[y0:y1, x0:x1, :3] = np.clip(dst, 0, 255).astype(np.uint8)


# ---------------- skia helpers ----------------
def canvas_on(frame):
    surf = skia.Surface(frame)
    return surf, surf.getCanvas()


def glow(c, x, y, r, color, alpha=0.5, blur=None):
    p = skia.Paint(AntiAlias=True, Color=skia.Color(*color, int(255 * clamp(alpha))))
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur or r * 0.5))
    c.drawCircle(x, y, r, p)


def water_ball(c, x, y, r, alpha=1.0, shadow=1.0, light=(-0.5, -0.52)):
    """Glass water sphere lit from the upper left, with contact shadow, caustic, rim and highlight."""
    if r < 0.3 or alpha <= 0.01:
        return
    A8 = lambda v: int(255 * clamp(v * alpha))
    if shadow > 0:
        p = skia.Paint(AntiAlias=True, Color=skia.Color(0, 0, 0, A8(0.55 * shadow)))
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, max(0.6, r * 0.16)))
        c.drawOval(skia.Rect.MakeXYWH(x - r * 0.72, y + r * 0.42, r * 2.25, r * 1.15), p)
    glow(c, x, y, r * 1.18, (60, 170, 255), 0.42 * alpha, max(0.8, r * 0.3))
    fx, fy = x + light[0] * r * 0.62, y + light[1] * r * 0.62
    sh = skia.GradientShader.MakeTwoPointConical(
        skia.Point(fx, fy), r * 0.03, skia.Point(x, y), r,
        [skia.Color(214, 248, 255, A8(1)), skia.Color(84, 196, 255, A8(1)), skia.Color(16, 110, 226, A8(1)),
         skia.Color(6, 44, 138, A8(1))], [0.0, 0.3, 0.72, 1.0])
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Shader=sh))
    # caustic: light gathered on the far side
    cx2, cy2 = x - light[0] * r * 0.5, y - light[1] * r * 0.5
    sh2 = skia.GradientShader.MakeRadial(skia.Point(cx2, cy2), r * 0.62,
                                         [skia.Color(150, 240, 255, A8(0.6)), skia.Color(150, 240, 255, 0)])
    c.save()
    path = skia.Path()
    path.addCircle(x, y, r)
    c.clipPath(path, doAntiAlias=True)
    c.drawCircle(cx2, cy2, r * 0.62, skia.Paint(AntiAlias=True, Shader=sh2))
    p = skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255, A8(0.92)))
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, max(0.4, r * 0.07)))
    c.save()
    c.translate(x + light[0] * r * 0.8, y + light[1] * r * 0.8)
    c.rotate(-44)
    c.drawOval(skia.Rect.MakeXYWH(-r * 0.3, -r * 0.13, r * 0.6, r * 0.26), p)
    c.restore()
    c.restore()
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style,
                                     StrokeWidth=max(0.5, r * 0.022), Color=skia.Color(205, 244, 255, A8(0.6))))


def ring(c, x, y, r, color=WHITE, alpha=1.0, width=4, dash=None, sweep=1.0):
    if alpha <= 0.01 or sweep <= 0:
        return
    p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=width,
                   Color=skia.Color(*color, int(255 * clamp(alpha))), StrokeCap=skia.Paint.kRound_Cap)
    if dash:
        p.setPathEffect(skia.DashPathEffect.Make(list(dash), 0))
    c.drawArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), -90, 360 * sweep, False, p)


def scrim(c, top=0.62, bottom=0.5):
    """Darken top and bottom bands so captions stay readable over the globe."""
    for (y0, y1, a0, a1) in [(0, 640, top, 0), (1380, H, 0, bottom)]:
        sh = skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)],
                                            [skia.Color(2, 4, 16, int(255 * a0)), skia.Color(2, 4, 16, int(255 * a1))])
        c.drawRect(skia.Rect.MakeLTRB(0, y0, W, y1), skia.Paint(Shader=sh))


def pill(c, text, x, y, size=34, alpha=1.0, color=WHITE, font="x"):
    img = text_img(text, size, color, font, shadow=False)
    w, h = img.width() + size * 1.5, size * 1.9
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), h / 2, h / 2)
    c.drawRRect(rr, skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255, int(34 * alpha))))
    c.drawRRect(rr, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2,
                               Color=skia.Color(255, 255, 255, int(120 * alpha))))
    draw_text(c, text, x, y, size, color, font, alpha, shadow=False)


# ---------------- audio ----------------
SR = 44100


def load_audio(path, start, dur):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{start}", "-t", f"{dur}", "-i", path, "-f", "f32le", "-ac", "2",
           "-ar", str(SR), "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()


def _env(n, a=0.01, r=0.3):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-np.maximum(0, t - a) / r)


def sfx_ding(f=880, dur=1.2, vol=0.25):
    n = int(dur * SR)
    t = np.arange(n) / SR
    y = sum(np.sin(2 * np.pi * f * k * t) * w for k, w in [(1, 1), (2.0, 0.35), (3.01, 0.15)])
    return (y * _env(n, 0.004, dur / 4) * vol).astype(np.float32)


def sfx_boom(dur=1.4, vol=0.6):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 46 + 70 * np.exp(-t * 9)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, 0.004, 0.38) * vol).astype(np.float32)


def sfx_whoosh(dur=1.0, vol=0.22, up=True, seed=1):
    n = int(dur * SR)
    x = np.random.default_rng(seed).standard_normal(n).astype(np.float32)
    k = np.linspace(0, 1, n)
    k = k if up else 1 - k
    y = np.zeros(n, np.float32)
    lp = 0.0
    al = 0.02 + 0.3 * k ** 2
    for i in range(n):                                   # one-pole sweep: soft, no hiss tail
        lp += al[i] * (x[i] - lp)
        y[i] = lp
    env = np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    return (y * env * vol * 2.2).astype(np.float32)


def sfx_rise(dur=4.0, f0=180, f1=720, vol=0.10):
    n = int(dur * SR)
    k = np.linspace(0, 1, n)
    f = f0 * (f1 / f0) ** k
    ph = 2 * np.pi * np.cumsum(f) / SR
    y = np.sin(ph) + 0.4 * np.sin(2 * ph)
    env = k ** 1.5 * (1 - seg_arr(k, 0.97, 1.0))
    return (y * env * vol).astype(np.float32)


def seg_arr(x, a, b):
    return np.clip((x - a) / (b - a), 0, 1)


def mix(music, events, dur, music_gain=0.5, fade_out=1.2):
    n = int(dur * SR)
    out = np.zeros((n, 2), np.float32)
    m = music[:n] * music_gain
    out[:len(m)] += m
    for t0, s in events:
        i = int(t0 * SR)
        s = s[:max(0, n - i)]
        out[i:i + len(s)] += s[:, None]
    k = np.arange(n) / SR
    out *= (np.clip(k / 0.03, 0, 1) * np.clip((dur - k) / fade_out, 0, 1))[:, None]
    return np.tanh(out * 1.1) / 1.1


def write_wav(path, x):
    import wave
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())


# ---------------- render ----------------
_FRAME_FN = None


def _work(i):
    return i, _FRAME_FN(i / FPS).tobytes()


def render(frame_fn, dur, out, wav=None, procs=4, crf=21):
    """frame_fn(t) -> (H,W,4) uint8 RGBA. Frames are computed in worker processes and piped to one ffmpeg."""
    global _FRAME_FN
    fs_rules.assert_binding()
    _FRAME_FN = frame_fn
    import multiprocessing as mp
    n = int(round(dur * FPS))
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-"]
    if wav:
        cmd += ["-i", wav, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-shortest"]
    cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", str(crf), "-pix_fmt", "yuv420p",
            "-movflags", "+faststart", out]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    with mp.get_context("fork").Pool(procs) as pool:
        for i, buf in pool.imap(_work, range(n), chunksize=4):
            ff.stdin.write(buf)
            if i % 300 == 0:
                print(f"frame {i}/{n}", flush=True)
    ff.stdin.close()
    if ff.wait():
        raise SystemExit("ffmpeg failed")


def sheet(frame_fn, times, out, cols=4, scale=0.33):
    ims = [Image.fromarray(frame_fn(t)[..., :3]).resize((int(W * scale), int(H * scale)), Image.LANCZOS) for t in times]
    rows = (len(ims) + cols - 1) // cols
    sh = Image.new("RGB", (cols * ims[0].width, rows * ims[0].height), (0, 0, 0))
    for i, im in enumerate(ims):
        sh.paste(im, ((i % cols) * im.width, (i // cols) * im.height))
    sh.save(out, quality=88)


def measure(c, x, y, r, label, alpha=1.0, grow=1.0, color=GOLD, size=46, above=True):
    """Diameter measuring line across a ball (end ticks), with its size written beside it."""
    if alpha <= 0.01 or grow <= 0:
        return
    col = skia.Color(*color, int(255 * clamp(alpha)))
    p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=4, Color=col,
                   StrokeCap=skia.Paint.kRound_Cap)
    yl = y - r - 26 if above else y + r + 26
    half = r * ease_out(grow)
    c.drawLine(x - half, yl, x + half, yl, p)
    tk = 14
    for xx in (x - half, x + half):
        c.drawLine(xx, yl - tk, xx, yl + tk, p)
    dp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2,
                    Color=skia.Color(*color, int(110 * clamp(alpha))))
    dp.setPathEffect(skia.DashPathEffect.Make([7, 7], 0))
    for xx in (x - half, x + half):
        c.drawLine(xx, yl, xx, y, dp)
    draw_text(c, label, x, yl - 40 if above else yl + 40, size, color, alpha=alpha * clamp(grow * 2 - 1))


# ---------------- trend finish: beat punches, hits (shake + RGB split + flash), grain, vignette ----------------
_post = {}


def _post_init():
    if not _post:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
        _post["vig"] = (np.clip(1 - 0.42 * np.clip(d - 0.55, 0, 1) ** 1.6, 0, 1) * 256).astype(np.uint16)[..., None]
        rng = np.random.default_rng(5)
        _post["grain"] = [rng.integers(-4, 5, (H // 2, W // 2, 1), dtype=np.int16) for _ in range(6)]


def finish(f, t, beat, hits, beat0=0.0, punch=False, glitch=False):
    """Edgy finish on a finished RGBA frame. hits = times of the big moments."""
    _post_init()
    img = f[..., :3]
    # zoom punch: small on every 2nd beat, big on hits, decaying fast
    nb = (t - beat0) / (2 * beat)
    z = 1 + 0.018 * math.exp(-(nb - math.floor(nb)) * 2 * beat * 9) if (t > beat0 and punch) else 1.0
    h_amt = 0.0
    for ht in hits:
        if 0 <= t - ht < 0.6:
            h_amt = max(h_amt, math.exp(-(t - ht) * 7))
    if not glitch:                      # calm mode (moaz Dec 20): no punches, shake, colour split or flashes
        h_amt = 0.0
    z += 0.075 * h_amt
    sx = sy = 0.0
    if h_amt > 0.02:
        sx, sy = 18 * h_amt * math.sin(t * 91), 14 * h_amt * math.cos(t * 77)
    if z > 1.0005 or h_amt > 0.02:
        M = np.float32([[z, 0, (1 - z) * W / 2 + sx], [0, z, (1 - z) * H / 2 + sy]])
        img = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if h_amt > 0.05:                                   # RGB split
        o = int(round(14 * h_amt))
        img = img.copy()
        img[:, o:, 0] = img[:, :-o, 0] if o else img[:, :, 0]
        img[:, :-o or None, 2] = img[:, o:, 2] if o else img[:, :, 2]
    img = (img.astype(np.uint16) * _post["vig"] >> 8)
    g = _post["grain"][int(t * 12) % 6]
    g = np.repeat(np.repeat(g, 2, 0), 2, 1)
    img = np.clip(img.astype(np.int16) + g, 0, 255).astype(np.uint8)
    # contrast curve (punchy blacks)
    img = _LUT[img]
    if h_amt > 0.5:
        fl = (h_amt - 0.5) * 2 * 0.55
        img = (img.astype(np.float32) * (1 - fl) + 255 * fl).astype(np.uint8)
    f[..., :3] = img
    return f


_x = np.arange(256, dtype=np.float32) / 255
_LUT = np.clip(255 * (_x + 0.16 * np.sin(2 * np.pi * (_x - 0.5)) * 0.5 * (1 - abs(2 * _x - 1)) * 2), 0, 255).astype(np.uint8)


def zoom_through(f, t, cuts, pre=0.14, post=0.2):
    """Viral-style zoom transition at each cut time: the outgoing shot rushes toward the camera with zoom blur,
    the incoming shot lands from slightly too close and settles. Hard cut in the middle."""
    z = 1.0
    for tc in cuts:
        if tc - pre <= t < tc:
            k = (t - (tc - pre)) / pre
            z = 1 + 0.9 * k * k
        elif tc <= t < tc + post:
            k = (t - tc) / post
            z = 1 + 0.35 * (1 - ease_out(k))
    if z <= 1.001:
        return f
    img = f[..., :3]
    acc = np.zeros(img.shape, np.uint16)
    n = 6
    for i in range(n):                                    # zoom blur = average of a few scales
        zi = 1 + (z - 1) * (0.55 + 0.45 * i / (n - 1))
        M = np.float32([[zi, 0, (1 - zi) * W / 2], [0, zi, (1 - zi) * H / 2]])
        acc += cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    f[..., :3] = (acc // n).astype(np.uint8)
    return f


AR_DIGITS = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")


def ar_num(n):
    return str(int(n)).translate(AR_DIGITS)
