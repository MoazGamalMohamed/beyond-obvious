# -*- coding: utf-8 -*-
"""«فيزياء الخطر» — NEON faceless-character engine (v5).

Real frame-by-frame vector animation (Skia), not moving stills: a white faceless character, neon line art that
draws/flows/glows, kinetic Arabic captions, a camera that never sits still. Free stack only (skia-python, Pillow,
numpy, ffmpeg). Everything on screen is drawn by this file, so there are no image licences to track.

    python fisabil/cine/neon.py render OUT.mp4        # full film + score
    python fisabil/cine/neon.py frame  T OUT.png      # one frame at T seconds
    python fisabil/cine/neon.py sheet  OUT.png        # contact sheet

Episode 1: lightning hits your car — what is the right thing to do? (Faraday cage; NWS lightning-safety guidance.)
"""
import math, os, subprocess, sys, wave
import numpy as np
import skia
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(os.path.dirname(HERE), "assets", "fonts")
W, H, FPS = 1080, 1920, 30
G = 1300                      # ground line (y)
CX = W / 2

WHITE = (245, 245, 240); YEL = (255, 200, 60); CYAN = (90, 215, 255); RED = (255, 70, 70)
GREEN = (90, 230, 140); ORANGE = (255, 150, 40); DIM = (150, 156, 170)


# ------------------------------------------------------------------ maths
def clamp(x, a=0.0, b=1.0): return a if x < a else b if x > b else x
def seg(t, a, b): return clamp((t - a) / (b - a)) if b > a else float(t >= b)
def smooth(x): x = clamp(x); return x * x * (3 - 2 * x)
def eout(x): x = clamp(x); return 1 - (1 - x) ** 3
def ein(x): x = clamp(x); return x ** 3
def back(x, s=1.7): x = clamp(x) - 1; return 1 + x * x * ((s + 1) * x + s)
def lerp(a, b, k): return a + (b - a) * k
def col(c, a=1.0): return skia.Color(int(c[0]), int(c[1]), int(c[2]), int(255 * clamp(a)))


# ------------------------------------------------------------------ neon primitives
def stroke(c, path, color, w=7, a=1.0, glow=1.0, dash=None, phase=0.0, trim=None, core=True):
    """A neon tube: wide soft halo + tight halo + crisp line + hot white core."""
    if a <= 0.003: return
    pe = None
    if dash: pe = skia.DashPathEffect.Make(list(dash), phase)
    if trim is not None:
        tp = skia.TrimPathEffect.Make(clamp(trim[0]), clamp(trim[1]))
        if tp is not None: pe = tp if pe is None else skia.PathEffect.MakeCompose(pe, tp)   # (0,1) trim = no effect

    def P(width, alpha, blur):
        p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=width, Color=col(color, alpha),
                       StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
        if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
        if pe is not None: p.setPathEffect(pe)
        return p
    if glow > 0:
        c.drawPath(path, P(w * 3.2, 0.30 * a * glow, w * 2.6))
        c.drawPath(path, P(w * 1.7, 0.55 * a * glow, w * 0.9))
    c.drawPath(path, P(w, a, 0))
    if core:
        c.drawPath(path, _core(path, w, a, pe))


def _core(path, w, a, pe):
    p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=max(1.5, w * 0.34),
                   Color=skia.Color(255, 255, 255, int(200 * clamp(a))),
                   StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
    if pe is not None: p.setPathEffect(pe)
    return p


def fill(c, path, color, a=1.0, blur=0):
    if a <= 0.003: return
    p = skia.Paint(AntiAlias=True, Color=col(color, a))
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    c.drawPath(path, p)


def circle(x, y, r):
    p = skia.Path(); p.addCircle(x, y, r); return p


def line(*pts):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    return p


def glow_blob(c, x, y, r, color, a):
    if a <= 0.003: return
    sh = skia.GradientShader.MakeRadial((x, y), r, [col(color, a), col(color, 0)])
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Shader=sh))


# ------------------------------------------------------------------ text (shaped by Pillow/raqm, drawn by Skia)
_TC = {}
def _font(px, wt): return ImageFont.truetype(os.path.join(FONTS, "Tajawal-%s.ttf" % wt), int(px))

def text_img(s, px, color, wt="Black"):
    k = (s, int(px), color, wt)
    if k in _TC: return _TC[k]
    f = _font(px, wt); kw = dict(direction="rtl", language="ar")
    tmp = ImageDraw.Draw(Image.new("L", (8, 8)))
    l, t, r, b = tmp.textbbox((0, 0), s, font=f, **kw)
    pad = int(px * 0.6); w, h = r - l + 2 * pad, b - t + 2 * pad
    base = Image.new("L", (w, h), 0)
    ImageDraw.Draw(base).text((pad - l, pad - t), s, font=f, fill=255, **kw)
    glow = base.filter(ImageFilter.GaussianBlur(px * 0.16))
    out = np.zeros((h, w, 4), np.float32)
    ga = np.asarray(glow, np.float32) / 255 * 0.55; ta = np.asarray(base, np.float32) / 255
    for i in range(3):
        out[..., i] = color[i] * ga * (1 - ta) + (color[i] * 0.35 + 255 * 0.65 if color == WHITE else color[i]) * ta
    out[..., 3] = (ga * (1 - ta) + ta) * 255
    out[..., :3] = np.clip(out[..., :3], 0, 255)
    arr = np.ascontiguousarray(out.astype(np.uint8))
    img = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    _TC[k] = (img, w, h); return _TC[k]


def text(c, s, x, y, px, color=WHITE, a=1.0, scale=1.0, wt="Black", maxw=W * 0.88):
    if a <= 0.003: return
    img, w, h = text_img(s, px, color, wt)
    sc = scale * min(1.0, maxw / max(1, w - px * 1.2))
    c.save(); c.translate(x, y); c.scale(sc, sc)
    c.drawImage(img, -w / 2, -h / 2, skia.SamplingOptions(skia.FilterMode.kLinear),
                skia.Paint(Color=skia.Color(255, 255, 255, int(255 * clamp(a)))))
    c.restore()


def caption(c, s, t, t0, t1, y=345, px=104, color=WHITE, wt="Black"):
    """Kinetic caption: pops in with overshoot, holds, drops out fast."""
    if t < t0 or t > t1 + 0.25: return
    k = back(seg(t, t0, t0 + 0.28)); a = seg(t, t0, t0 + 0.12) * (1 - seg(t, t1, t1 + 0.2))
    text(c, s, CX, y + (1 - eout(seg(t, t0, t0 + 0.3))) * 26, px, color, a, 0.72 + 0.28 * k, wt)


AR_DIG = "٠١٢٣٤٥٦٧٨٩"
def ar_num(n): return "".join(AR_DIG[int(ch)] for ch in str(int(n)))


# ------------------------------------------------------------------ the character (faceless: head, two dots, bell body)
def character(c, x, y, s=1.0, t=0.0, a=1.0, walk=0.0, look=0.0, fear=0.0, arm=None, ghost=False, legs=True,
              squash=0.0, blink_seed=0.0):
    """Feet at (x, y). walk = cycle phase speed (0 = standing). look in [-1,1]. fear in [0,1] trembles + widens eyes.
    arm = (hx, hy) hand target in screen coords (draws one reaching arm)."""
    if a <= 0.003: return
    tr = fear * 3.2 * s
    x += math.sin(t * 61) * tr; y += math.cos(t * 53) * tr * 0.6
    bob = abs(math.sin(walk)) * 9 * s if walk else math.sin(t * 2.2) * 2.5 * s
    hr = 46 * s; legh = 52 * s; bodh = 118 * s * (1 - 0.12 * squash)
    by = y - legh - bob                     # hem
    ty = by - bodh                          # shoulders
    hy = ty - hr * 0.72                     # head centre
    c.save()
    if ghost:
        c.saveLayerAlpha(None, int(255 * a))
    # legs
    if legs:
        sw = math.sin(walk) * 20 * s if walk else 0
        for i, off in enumerate((-13 * s, 13 * s)):
            d = sw if i == 0 else -sw
            lp = line((x + off, by - 4), (x + off + d, y - (6 * s if (walk and d * (1 if i else -1) > 8 * s) else 0)))
            c.drawPath(lp, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=11 * s,
                                      StrokeCap=skia.Paint.kRound_Cap, Color=col(WHITE, a if not ghost else 1)))
    # body (bell)
    b = skia.Path()
    b.moveTo(x - 26 * s, ty + 8 * s)
    b.cubicTo(x - 30 * s, ty - 16 * s, x + 30 * s, ty - 16 * s, x + 26 * s, ty + 8 * s)
    b.cubicTo(x + 34 * s, ty + bodh * 0.5, x + 50 * s, by - 16 * s, x + 46 * s, by - 6 * s)
    b.quadTo(x, by + 12 * s, x - 46 * s, by - 6 * s)
    b.cubicTo(x - 50 * s, by - 16 * s, x - 34 * s, ty + bodh * 0.5, x - 26 * s, ty + 8 * s)
    b.close()
    aa = a if not ghost else 1
    if not ghost:
        glow_blob(c, x, (hy + by) / 2, 190 * s, WHITE, 0.16 * a)
    fill(c, b, WHITE, aa)
    if arm is not None:
        sx, sy = x + (22 * s if arm[0] > x else -22 * s), ty + 26 * s
        mx, my = (sx + arm[0]) / 2 + 0, (sy + arm[1]) / 2 + 22 * s
        ap = skia.Path(); ap.moveTo(sx, sy); ap.quadTo(mx, my, arm[0], arm[1])
        c.drawPath(ap, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=12 * s,
                                  StrokeCap=skia.Paint.kRound_Cap, Color=col(WHITE, aa)))
        c.drawCircle(arm[0], arm[1], 8.5 * s, skia.Paint(AntiAlias=True, Color=col(WHITE, aa)))
    # head
    hx = x + look * 5 * s
    c.drawCircle(hx, hy, hr, skia.Paint(AntiAlias=True, Color=col(WHITE, aa)))
    # eyes: two dots — the only "face"
    bl = 1.0 if ((t * 0.9 + blink_seed) % 3.4) > 0.11 else 0.12
    er = (5.6 + 2.4 * fear) * s
    for off in (-15 * s, 15 * s):
        ex = hx + off + look * 11 * s; ey = hy + 3 * s
        o = skia.Rect.MakeLTRB(ex - er, ey - er * bl, ex + er, ey + er * bl)
        c.drawOval(o, skia.Paint(AntiAlias=True, Color=skia.Color(24, 26, 32, int(255 * aa))))
    if ghost:
        c.restore()
    c.restore()


# ------------------------------------------------------------------ the car (neon side view, faces right)
CS = 1.16
def car_path():
    p = skia.Path()
    p.moveTo(-330, -58); p.lineTo(-330, -150); p.quadTo(-330, -188, -290, -192); p.lineTo(-238, -197)
    p.cubicTo(-200, -262, -165, -300, -118, -300); p.lineTo(66, -300)
    p.cubicTo(120, -300, 168, -222, 204, -197); p.lineTo(296, -182); p.quadTo(335, -176, 335, -140)
    p.lineTo(335, -58); p.lineTo(275, -58)
    p.arcTo(skia.Rect.MakeLTRB(135, -128, 275, 12), 0, -180, False)
    p.lineTo(-135, -58)
    p.arcTo(skia.Rect.MakeLTRB(-275, -128, -135, 12), 0, -180, False)
    p.close(); return p

def window_path(top=-278.0):
    p = skia.Path()
    p.moveTo(-205, -200); p.cubicTo(-182, -248, -152, -275, -115, -278); p.lineTo(60, -278)
    p.cubicTo(100, -278, 136, -230, 160, -200); p.close(); return p

CAR = car_path(); WIN = window_path()

def car(c, x, t, spin=0.0, a=1.0, color=WHITE, charge=0.0, hazard=0.0, glass=0.0, safe=0.0,
        occupant=True, fear=0.0, look=0.0, duck=0.0, door=0.0, hands=0.0, bounce=0.0, tire_hl=0.0):
    """Car with wheels on the ground line at (x, G). charge 0..1 = cyan current racing over the shell."""
    c.save(); c.translate(x, G - bounce); c.scale(CS, CS)
    # soft light pool under the car
    c.save(); c.scale(1, 0.16); glow_blob(c, 0, 0, 520, color, 0.20 * a); c.restore()
    # cabin tint (safe zone)
    if safe > 0:
        c.save(); c.clipPath(CAR, True)
        glow_blob(c, -10, -210, 330, GREEN, 0.34 * safe * a); c.restore()
    # occupant, seen through the glass
    if occupant:
        c.save(); c.clipPath(WIN, True)
        # steering wheel
        sw = circle(118, -196, 30)
        stroke(c, sw, RED if hands > 0 else DIM, 5, (0.55 + 0.45 * hands) * a, glow=0.4 + hands)
        character(c, 48, -90 + duck * 30, 0.72, t, a, look=look, fear=fear, legs=False, blink_seed=1.3,
                  arm=(lerp(104, 62, smooth(hands)), lerp(-206, -168, smooth(hands))))
        c.restore()
    # window glass rising (closing)
    if glass > 0:
        c.save(); c.clipPath(WIN, True)
        yy = lerp(-196, -282, smooth(glass))
        c.drawRect(skia.Rect.MakeLTRB(-220, yy, 180, -190), skia.Paint(Color=col(CYAN, 0.16 * a)))
        stroke(c, line((-215, yy), (175, yy)), CYAN, 4, a, glow=1.2)
        c.restore()
    # body + glass outlines
    stroke(c, CAR, color, 7, a)
    stroke(c, WIN, color, 4.5, a * 0.9, glow=0.6)
    stroke(c, line((-22, -278), (-22, -200)), color, 4, a * 0.8, glow=0.4)
    stroke(c, line((-22, -196), (-26, -72)), color, 3, a * 0.45, glow=0.2)
    stroke(c, line((150, -192), (158, -72)), color, 3, a * 0.45, glow=0.2)
    stroke(c, line((20, -170), (58, -170)), color, 5, a * 0.8, glow=0.4)            # door handle
    # headlight beam cutting through the rain
    bm = skia.Path(); bm.moveTo(332, -162); bm.lineTo(900, -300); bm.lineTo(900, -20); bm.lineTo(332, -138); bm.close()
    c.drawPath(bm, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(
        [(332, 0), (900, 0)], [col(YEL, 0.26 * a), col(YEL, 0.0)]),
        MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14)))
    # lights
    glow_blob(c, 332, -150, 90, YEL, 0.55 * a); c.drawCircle(326, -150, 9, skia.Paint(AntiAlias=True, Color=col(YEL, a)))
    glow_blob(c, -328, -160, 60, RED, 0.45 * a); c.drawCircle(-324, -160, 7, skia.Paint(AntiAlias=True, Color=col(RED, a)))
    if hazard > 0:
        hz = (math.sin(t * 2 * math.pi * 1.6) > 0) * hazard
        for hx, hy in ((318, -120), (-322, -128)):
            glow_blob(c, hx, hy, 130, ORANGE, 0.85 * hz * a)
            c.drawCircle(hx, hy, 12, skia.Paint(AntiAlias=True, Color=col(ORANGE, hz * a)))
    # wheels
    for wx in (-205, 205):
        hl = tire_hl
        stroke(c, circle(wx, -58, 56), RED if hl > 0.5 else color, 7 + 3 * hl, a)
        stroke(c, circle(wx, -58, 22), color, 4, a * 0.8, glow=0.4)
        for k in range(5):
            ang = spin + k * 2 * math.pi / 5
            stroke(c, line((wx + 22 * math.cos(ang), -58 + 22 * math.sin(ang)),
                           (wx + 50 * math.cos(ang), -58 + 50 * math.sin(ang))), color, 3.5, a * 0.7, glow=0.3)
    # current racing over the metal shell
    if charge > 0:
        stroke(c, CAR, CYAN, 11, charge * a, glow=1.5, dash=(46, 62), phase=-t * 620)
        stroke(c, CAR, CYAN, 6, 0.55 * charge * a, glow=1.0, dash=(14, 150), phase=t * 380)
    c.restore()
    if charge > 0:                              # ...and bleeding into the ground under the wheels
        for wx in (-205 * CS, 205 * CS):
            for k in range(3):
                ph = (t * 1.6 + k / 3) % 1.0
                d = 30 + 250 * ph
                for sgn in (-1, 1):
                    stroke(c, line((x + wx + sgn * d, G + 6), (x + wx + sgn * (d + 46), G + 6)), CYAN, 5,
                           charge * (1 - ph) * a, glow=1.2)


# ------------------------------------------------------------------ sky
def cloud_path(x, y, s=1.0):
    p = skia.Path()
    for dx, dy, r in ((-150, 18, 62), (-78, -30, 84), (16, -52, 98), (112, -22, 80), (176, 22, 58)):
        q = skia.Path(); q.addCircle(x + dx * s, y + dy * s, r * s); p = skia.Op(p, q, skia.kUnion_PathOp)
    q = skia.Path(); q.addRoundRect(skia.Rect.MakeLTRB(x - 205 * s, y + 10 * s, x + 228 * s, y + 80 * s), 36 * s, 36 * s)
    return skia.Op(p, q, skia.kUnion_PathOp)

CLOUD_A = [1.0]
def cloud(c, x, y, t, a=1.0, s=1.0, flick=0.0):
    a *= CLOUD_A[0]
    p = cloud_path(x, y + math.sin(t * 0.9) * 6, s)
    fill(c, p, (34, 37, 46), a)
    if flick > 0: fill(c, p, YEL, 0.35 * flick * a, blur=30)
    stroke(c, p, WHITE if flick < 0.5 else YEL, 6, a, glow=0.8 + flick)

_RS = np.random.default_rng(7).random((150, 3))
def rain(c, t, a=1.0, x0=40, x1=W - 40, top=700):
    if a <= 0.003: return
    p = skia.Path()
    for rx, ry, rv in _RS:
        yy = top + ((ry + t * (0.9 + 0.5 * rv)) % 1.0) * (G - top)
        xx = x0 + rx * (x1 - x0) - (yy - top) * 0.16
        p.moveTo(xx, yy); p.lineTo(xx - 6, yy + 34)
    c.drawPath(p, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3,
                             StrokeCap=skia.Paint.kRound_Cap, Color=col((190, 205, 230), 0.42 * a)))

def bolt_path(x0, y0, x1, y1, seed=3, jag=70, n=7):
    r = np.random.default_rng(seed); p = skia.Path(); p.moveTo(x0, y0)
    for i in range(1, n):
        k = i / n
        p.lineTo(lerp(x0, x1, k) + (r.random() - 0.5) * 2 * jag * (1 - abs(k - 0.5)), lerp(y0, y1, k))
    p.lineTo(x1, y1); return p

def bolt(c, x0, y0, x1, y1, grow, a, seed=3, color=YEL, w=11):
    if a <= 0.003: return
    p = bolt_path(x0, y0, x1, y1, seed)
    stroke(c, p, color, w, a, glow=1.6, trim=(0, grow))
    b2 = bolt_path(lerp(x0, x1, .42), lerp(y0, y1, .42), x1 + 170, lerp(y0, y1, .78), seed + 5, 30, 5)
    stroke(c, b2, color, w * 0.5, a * 0.8 * seg(grow, 0.5, 1), glow=1.2, trim=(0, seg(grow, 0.45, 1)))

def ground(c, t, speed=0.0, a=1.0):
    ho = t * speed * 0.10                           # far hills: slowest layer
    hp = skia.Path(); hp.moveTo(-80, G + 4)
    for xx in range(-80, W + 121, 40):
        hp.lineTo(xx, G - 150 - 70 * math.sin((xx + ho) * 0.006) - 40 * math.sin((xx + ho) * 0.017 + 1.3))
    hp.lineTo(W + 120, G + 4); hp.close()
    fill(c, hp, (27, 29, 37), a)
    off = (t * speed * 0.32) % 560                  # far telephone poles: slow parallax layer behind the car
    for i in range(-1, 4):
        xx = W + 300 - (i * 560 + off + (0 if speed else 180))
        stroke(c, line((xx, G + 4), (xx, G - 430)), DIM, 4, 0.22 * a, glow=0.15, core=False)
        stroke(c, line((xx - 46, G - 392), (xx + 46, G - 392)), DIM, 4, 0.22 * a, glow=0.15, core=False)
    wr = skia.Path(); wr.moveTo(-60, G - 380)
    for i in range(-1, 4):
        xx = W + 300 - (i * 560 + off + (0 if speed else 180))
        wr.moveTo(xx, G - 392); wr.quadTo(xx - 280, G - 330, xx - 560, G - 392)
    stroke(c, wr, DIM, 2, 0.16 * a, glow=0, core=False)
    stroke(c, line((-40, G + 6), (W + 40, G + 6)), DIM, 3, 0.55 * a, glow=0.3, core=False)
    if speed:                                   # road dashes sliding under the car
        off = (t * speed) % 240
        for i in range(-1, 7):
            xx = W + 100 - (i * 240 + off)
            stroke(c, line((xx, G + 70), (xx - 110, G + 70)), DIM, 5, 0.5 * a, glow=0.2, core=False)

def xmark(c, x, y, r, k, a=1.0, w=16):
    if k <= 0: return
    stroke(c, line((x - r, y - r), (x + r, y + r)), RED, w, a, glow=1.4, trim=(0, seg(k, 0, .5)))
    stroke(c, line((x + r, y - r), (x - r, y + r)), RED, w, a, glow=1.4, trim=(0, seg(k, .5, 1)))

def check(c, x, y, r, k, a=1.0, w=12):
    if k <= 0: return
    stroke(c, line((x - r, y), (x - r * 0.25, y + r * 0.7), (x + r, y - r * 0.7)), GREEN, w, a, glow=1.3, trim=(0, k))


# ------------------------------------------------------------------ SHOT: driver's point of view (the hook)
def pov(c, t):
    hit = t >= T_STRIKE
    sh = 24 * max(0.0, 1 - (t - T_STRIKE) / 0.4) if hit else 2.0 * abs(math.sin(t * 13))
    c.save(); c.translate(math.sin(t * 83) * sh, math.cos(t * 71) * sh)
    vx, vy, yb = 540, 940, 1480
    glow_blob(c, vx, vy, 760, (70, 84, 120), 0.40)
    stroke(c, line((-60, vy), (W + 60, vy)), DIM, 3, 0.45, glow=0.2, core=False)
    cone = skia.Path(); cone.moveTo(vx - 50, vy + 30); cone.lineTo(vx + 50, vy + 30); cone.lineTo(1010, yb); cone.lineTo(70, yb); cone.close()
    c.drawPath(cone, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(
        [(0, yb), (0, vy)], [col(YEL, 0.24), col(YEL, 0.0)]), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 26)))
    for sg in (-1, 1):
        stroke(c, line((vx + sg * 16, vy), (vx + sg * 820, yb)), DIM, 5, 0.75, glow=0.3, core=False)
        for k in range(4):                                  # poles rushing past
            p = ((k / 4 + t * 0.9) % 1.0); q = p ** 2.4
            x = vx + sg * (70 + 760 * q); by = vy + (yb - vy) * q * 0.8
            stroke(c, line((x, by), (x, by - 60 - 620 * q)), DIM, 2 + 7 * q, 0.6 * min(1, p * 4), glow=0.2, core=False)
    for k in range(6):                                      # centre dashes rushing at the viewer
        p = ((k / 6 + t * 1.8) % 1.0)
        y0 = vy + (yb - vy) * p ** 2.3; y1 = vy + (yb - vy) * min(1.0, p + 0.06) ** 2.3
        stroke(c, line((vx, y0), (vx, y1)), WHITE, 3 + 16 * p, 0.85 * min(1, p * 3), glow=0.4)
    CLOUD_A[0] = 1.0
    fl = max(0.0, 1 - abs(t - T_STRIKE) / 0.2)
    cloud(c, 540, 790, t, s=1.0, flick=max(fl, 0.7 * (math.sin(t * 11) > 0.9)))
    rain(c, t, 1.0, top=600)
    if T_STRIKE - 0.18 <= t:
        bolt(c, 530, 880, 545, 1380, eout(seg(t, T_STRIKE - 0.18, T_STRIKE)), 1 - seg(t, T_STRIKE + 0.2, T_STRIKE + 0.45),
             seed=int(t * 15) % 3 + 2, w=20)
    for px0 in (240, 660):                                  # wipers
        ang = math.radians(-18 - 72 * (0.5 + 0.5 * math.sin(t * 7.5)))
        stroke(c, line((px0, 1400), (px0 + 440 * math.cos(ang), 1400 + 440 * math.sin(ang))), WHITE, 7, 0.9, glow=0.4)
    # cabin: everything outside the windshield is dark
    win = skia.Path(); win.addRoundRect(skia.Rect.MakeLTRB(56, 452, 1024, 1404), 96, 96)
    mask = skia.Path(); mask.addRect(skia.Rect.MakeLTRB(-80, -80, W + 80, H + 80)); mask.addPath(win)
    mask.setFillType(skia.PathFillType.kEvenOdd)
    fill(c, mask, (11, 12, 16), 1.0)
    stroke(c, win, WHITE, 8, 1.0)
    if hit:
        stroke(c, win, CYAN, 13, 1 - seg(t, T_STRIKE + 0.1, POV_END + 0.3) * 0.3, glow=1.6, dash=(60, 80), phase=-t * 900)
    # rear-view mirror: the only face we ever see is two dots
    mr = skia.Path(); mr.addRoundRect(skia.Rect.MakeLTRB(392, 500, 688, 610), 30, 30)
    fill(c, mr, (22, 24, 31), 1.0)
    c.save(); c.clipPath(mr, True)
    jit = (math.sin(t * 61) * 5) if hit else 0
    c.drawCircle(540 + jit, 666, 110, skia.Paint(AntiAlias=True, Color=col(WHITE, 1)))
    er = 9 + (7 * eout(seg(t, T_STRIKE, T_STRIKE + 0.1)) if hit else 0)
    for ex in (-34, 34):
        c.drawCircle(540 + ex + jit, 582, er, skia.Paint(AntiAlias=True, Color=skia.Color(24, 26, 32)))
    c.restore()
    stroke(c, mr, WHITE, 5, 1.0, glow=0.7)
    stroke(c, line((540, 456), (540, 500)), WHITE, 5, 0.9, glow=0.4)
    # dashboard, wheel, hands
    db = skia.Path(); db.moveTo(-80, 1416); db.quadTo(540, 1330, W + 80, 1416); db.lineTo(W + 80, H + 80); db.lineTo(-80, H + 80); db.close()
    fill(c, db, (15, 16, 21), 1.0)
    dl = skia.Path(); dl.moveTo(-80, 1416); dl.quadTo(540, 1330, W + 80, 1416)
    stroke(c, dl, WHITE, 6, 0.9, glow=0.6)
    ga = skia.Path(); ga.addArc(skia.Rect.MakeLTRB(770, 1450, 950, 1630), 180, 180)
    stroke(c, ga, CYAN, 5, 0.8, glow=0.9)
    na = math.radians(200 + 60 * (1 - smooth(seg(t, T_STRIKE, POV_END))) + 8 * math.sin(t * 5))
    stroke(c, line((860, 1540), (860 + 70 * math.cos(na), 1540 + 70 * math.sin(na))), RED, 5, 0.9, glow=0.9)
    wc = (540, 1790)
    stroke(c, circle(wc[0], wc[1], 330), WHITE, 16, 1.0, glow=0.7)
    stroke(c, line((wc[0] - 320, wc[1] - 40), (wc[0] + 320, wc[1] - 40)), WHITE, 9, 0.5, glow=0.3)
    tr = 7 if hit else 0
    for deg in (-128, -52):
        hx = wc[0] + 330 * math.cos(math.radians(deg)) + math.sin(t * 57 + deg) * tr
        hy = wc[1] + 330 * math.sin(math.radians(deg)) + math.cos(t * 49 + deg) * tr
        ap = line((hx, hy), (hx + (-90 if deg < -90 else 90), hy + 420))
        c.drawPath(ap, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=78,
                                  StrokeCap=skia.Paint.kRound_Cap, Color=col(WHITE, 1)))
        c.drawCircle(hx, hy, 56, skia.Paint(AntiAlias=True, Color=col(WHITE, 1)))
    c.restore()


# ------------------------------------------------------------------ SHOT: the car head-on (the Faraday picture)
def front_outline(x):
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x - 268, G - 232, x + 268, G - 50), 44, 44)
    k = skia.Path(); k.moveTo(x - 226, G - 210); k.lineTo(x - 176, G - 372); k.quadTo(x - 168, G - 396, x - 140, G - 396)
    k.lineTo(x + 140, G - 396); k.quadTo(x + 168, G - 396, x + 176, G - 372); k.lineTo(x + 226, G - 210); k.close()
    return skia.Op(b, k, skia.kUnion_PathOp)

def front_car(c, x, t, a=1.0, charge=0.0, safe=0.0, fear=0.0):
    c.save(); c.translate(x, G); c.scale(1, 0.16); glow_blob(c, 0, 0, 520, WHITE, 0.2 * a); c.restore()
    out = front_outline(x)
    for sg in (-1, 1):                                       # tyres
        ty = skia.Path(); ty.addRoundRect(skia.Rect.MakeLTRB(x + sg * 232 - 34, G - 92, x + sg * 232 + 34, G), 16, 16)
        fill(c, ty, (14, 15, 20), a); stroke(c, ty, WHITE, 6, a)
    fill(c, out, (13, 14, 19), a)
    if safe > 0:
        c.save(); c.clipPath(out, True); glow_blob(c, x, G - 250, 330, GREEN, 0.36 * safe * a); c.restore()
    ws = skia.Path(); ws.moveTo(x - 196, G - 236); ws.lineTo(x - 156, G - 366); ws.lineTo(x + 156, G - 366); ws.lineTo(x + 196, G - 236); ws.close()
    c.save(); c.clipPath(ws, True)
    stroke(c, circle(x + 84, G - 226, 46), DIM, 5, 0.6 * a, glow=0.3)
    character(c, x + 84, G - 126, 0.86, t, a, fear=fear, legs=False, blink_seed=0.4)
    c.restore()
    stroke(c, out, WHITE, 7, a); stroke(c, ws, WHITE, 4.5, 0.9 * a, glow=0.6)
    stroke(c, line((x - 120, G - 120), (x + 120, G - 120)), WHITE, 4, 0.6 * a, glow=0.3)
    stroke(c, line((x - 120, G - 98), (x + 120, G - 98)), WHITE, 4, 0.6 * a, glow=0.3)
    for sg in (-1, 1):
        glow_blob(c, x + sg * 200, G - 150, 150, YEL, 0.5 * a)
        stroke(c, circle(x + sg * 200, G - 150, 30), YEL, 6, a, glow=1.2)
        stroke(c, line((x + sg * 226, G - 250), (x + sg * 280, G - 262)), WHITE, 6, a, glow=0.5)   # mirrors
    if charge > 0:
        stroke(c, out, CYAN, 12, charge * a, glow=1.6, dash=(50, 64), phase=-t * 640)
        stroke(c, out, CYAN, 6, 0.6 * charge * a, glow=1.0, dash=(14, 140), phase=t * 400)
        for sg in (-1, 1):
            for k in range(3):
                ph = (t * 1.6 + k / 3) % 1.0; d = 40 + 240 * ph
                stroke(c, line((x + sg * (232 + d), G + 6), (x + sg * (232 + d + 46), G + 6)), CYAN, 5, charge * (1 - ph) * a, glow=1.2)


# ------------------------------------------------------------------ timeline
T_STRIKE = 0.8
POV_END = 1.2                 # the film opens on the driver's point of view; the bolt lands at T_STRIKE
A0, B0, C0, D0, E0, F0, END = 0.0, 5.95, 15.8, 22.5, 26.7, 34.65, 39.9
RED_T = B0 + 2.75             # the "fatal mistake" hit
# narration: one wav per line (voiced + verified by the Fi Sabil sound pipeline), placed on the timeline here
VO_DIR = os.environ.get("NEON_VO", os.path.join(HERE, "voice", "F9001"))
VO = [(0, 0.15), (1, 2.6), (2, B0 + 0.1), (3, B0 + 2.6), (4, B0 + 5.08), (5, C0 + 0.3), (6, C0 + 4.75),
      (7, D0 + 0.15), (8, E0 + 0.5), (9, E0 + 2.85), (10, E0 + 5.6), (11, F0 + 0.9)]
VO4T = B0 + 5.08
def _word_t(line, word, default):
    try:
        import json
        for w, a, b in json.load(open(os.path.join(VO_DIR, "FS-F9001_words.json"), encoding="utf-8"))[line]:
            if word in w: return a
    except Exception: pass
    return default
STEPS = [(E0 + 0.5, "اركن على جنب وشغّل الانتظار"), (E0 + 2.85, "اقفل الشباك"),
         (E0 + 2.85 + _word_t(9, "وابعد", 1.0), "ابعد إيدك عن أي معدن"), (E0 + 5.6, "استنى نص ساعة بعد آخر رعد")]


def frame(t):
    surf = skia.Surface(W, H); c = surf.getCanvas()
    # background: charcoal with a soft centre, never pure black
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial(
        (CX, 1010), 1250, [skia.Color(40, 43, 52), skia.Color(17, 18, 23), skia.Color(8, 8, 11)])))

    flash = max(0.0, 1 - abs(t - T_STRIKE) / 0.11) + 0.5 * max(0.0, 1 - abs(t - T_STRIKE - 0.23) / 0.07)
    shake = 26 * max(0.0, 1 - (t - T_STRIKE) / 0.55) if t >= T_STRIKE else 0.0
    red_hit = RED_T
    shake += 14 * max(0.0, 1 - (t - red_hit) / 0.4) if t >= red_hit else 0.0

    # camera: slow breathing push + scene-specific framing, so the frame is never still
    zoom = 1.0 + 0.02 * math.sin(t * 0.5); px, py = CX, G - 200
    HEAD = (CX + 48 * CS, G - 236 * CS)            # the occupant's head on screen
    if t < B0:
        cu0, cu1 = 2.05, 3.76          # hard cut to his face right after the hit
        if t < cu0:   zoom *= lerp(0.88, 0.96, seg(t, POV_END, cu0)); py = G - 330
        elif t < cu1: zoom *= lerp(2.5, 2.9, seg(t, cu0, cu1)); px, py = HEAD[0] - 20, HEAD[1] - 20
        else:         zoom *= lerp(1.12, 1.0, eout(seg(t, cu1, cu1 + 0.5))) + 0.04 * seg(t, cu1, B0)
    elif t < C0:
        u = t - B0 + 0.6
        if 1.9 <= u < 3.35:                                   # close on the hand reaching for the metal
            zoom *= lerp(1.9, 2.3, seg(u, 1.9, 3.35)); px = CX - 150 * CS + 30; py = G - 240 * CS
        else: zoom *= (1.04 + 0.04 * seg(u, 0, 1.9)) if u < 1.9 else lerp(1.16, 1.06, eout(seg(u, 3.35, 3.8)))
        if t >= VO4T:                                         # push in on him while the path is explained
            k = smooth(seg(t, VO4T, VO4T + 0.9)); zoom *= lerp(1.0, 1.42, k) + 0.05 * seg(t, VO4T, C0)
            px = lerp(CX, CX - 150 * CS + 90, k); py = lerp(G - 200, G - 215, k)
    elif t < D0:
        u = t - C0
        if u < 1.7: zoom *= lerp(0.84, 0.90, seg(u, 0, 1.7)); py = G - 340   # wide for the second strike
        elif u < 4.9: zoom *= lerp(1.25, 1.42, seg(u, 1.7, 4.9)); py = G - 215     # head-on, slow push
        else:       zoom *= lerp(1.12, 1.22, eout(seg(u, 4.9, 5.6))) + 0.03 * seg(u, 5.6, D0 - C0)
    elif t < E0:
        k = smooth(seg(t, D0, D0 + 0.5)) * (1 - smooth(seg(t, E0 - 0.5, E0)))
        zoom *= lerp(1.2, 1.75, k); px = lerp(CX, CX + 205 * CS, k); py = lerp(G - 200, G - 90, k)
    elif t < F0:
        u = t - E0; s3 = STEPS[2][0] - E0; s2 = STEPS[1][0] - E0
        if s2 <= u < s2 + 2.2 or s3 <= u < s3 + 2.2:          # punch in on the cabin for windows + hands
            k = smooth(seg(u, s2, s2 + 0.35)) * (1 - smooth(seg(u, s3 + 1.85, s3 + 2.2)))
            zoom *= lerp(1.08, 1.45, k); px = lerp(CX, CX + 10, k); py = lerp(G - 200, G - 158, k)
        else: zoom *= 1.08 + 0.02 * seg(u, 0, 9)
    else:             zoom *= lerp(1.08, 0.98, smooth(seg(t, F0, F0 + 1.5)))
    CLOUD_A[0] = 1 - smooth(seg(zoom, 1.16, 1.36))
    if t < POV_END: shake = 0
    c.save()
    c.translate(CX + math.sin(t * 83) * shake, (G - 200) + math.cos(t * 71) * shake)
    c.scale(zoom, zoom); c.translate(-px, -py)

    storm = 1 - smooth(seg(t, F0 + 0.2, F0 + 1.8))
    carx = CX

    # ---------- A: HOOK — driver's point of view, then outside as the current wraps the car
    if t < POV_END:
        c.restore(); pov(c, t); c.save()
    elif t < B0:
        v = 1 - smooth(seg(t, T_STRIKE + 0.5, B0 - 0.6))               # brakes after the hit
        dist = t if t < T_STRIKE + 0.5 else (T_STRIKE + 0.5) + (t - T_STRIKE - 0.5) * (0.5 + 0.5 * v)
        ground(c, dist, 900)
        cloud(c, CX - 30, 690, t, flick=max(flash, 0.6 * (math.sin(t * 9) > 0.93)))
        rain(c, t)
        hit = t >= T_STRIKE
        ch = (1 - seg(t, B0 - 1.2, B0 - 0.4)) if hit else 0
        car(c, carx, t, spin=dist * 14, charge=ch, fear=1.0 * (1 - seg(t, T_STRIKE + 1.0, B0)) if hit else 0.0,
            duck=eout(seg(t, T_STRIKE, T_STRIKE + 0.12)) * (1 - smooth(seg(t, T_STRIKE + 0.3, T_STRIKE + 0.42))) if hit else 0,
            look=0.4, bounce=abs(math.sin(t * 13)) * 3 * v + (10 * max(0, 1 - (t - T_STRIKE) / 0.3) if hit else 0))
        if T_STRIKE - 0.16 <= t < T_STRIKE + 0.75:
            bolt(c, CX - 10, 772, carx - 30 * CS, G - 300 * CS, eout(seg(t, T_STRIKE - 0.16, T_STRIKE)),
                 1 - seg(t, T_STRIKE + 0.35, T_STRIKE + 0.75), seed=int(t * 15) % 3 + 2, w=13)
    # ---------- B: INSTINCT — "get out!" … the fatal mistake
    elif t < C0:
        u = t - B0 + 0.6
        ground(c, t); cloud(c, CX - 30, 690, t, flick=0.7 * (math.sin(t * 7) > 0.95)); rain(c, t)
        car(c, carx, t, fear=0.55, look=-0.7 * smooth(seg(u, 0.3, 1.0)), hazard=0)
        ga = smooth(seg(u, 1.0, 1.7)) * (1 - seg(t, C0 - 0.35, C0 - 0.05))
        gx = carx - 150 * CS; hand = (gx + 46, G - 296 * CS)
        if ga > 0:
            reach = smooth(seg(u, 1.9, 3.1))
            character(c, gx, G, 1.0, t, 0.85 * ga, ghost=True, fear=0.3, look=0.5,
                      arm=(lerp(gx + 30, hand[0], reach), lerp(G - 150, hand[1], reach)), walk=0)
            k = seg(u, 3.35, 3.75)
            if k > 0:                               # the path the current would take: metal → arm → body → ground
                rp = skia.Path(); rp.moveTo(hand[0] + 30, hand[1] - 6); rp.lineTo(*hand)
                rp.quadTo(gx + 40, G - 210, gx + 4, G - 150); rp.lineTo(gx, G - 20); rp.lineTo(gx, G + 6)
                pa = 1 - seg(t, C0 - 0.5, C0 - 0.1)
                stroke(c, rp, RED, 12, pa, glow=1.8, trim=(0, eout(k)))
                stroke(c, rp, RED, 8, pa * k, glow=1.0, dash=(22, 40), phase=-t * 500)
                for j in range(3):
                    ph = ((u - 3.6) * 1.3 + j / 3) % 1.0
                    if u > 3.6:
                        c.save(); c.translate(gx, G + 6); c.scale(1, 0.22)
                        stroke(c, circle(0, 0, 40 + 260 * ph), RED, 7, (1 - ph) * pa, glow=1.2); c.restore()
                xmark(c, gx, G - 150, 120, seg(u, 3.9, 4.3), pa * (1 - seg(t, VO4T - 0.1, VO4T + 0.3)), w=22)
                for (rx, ry), t0 in ((hand, VO4T + 0.5), ((gx, G + 4), VO4T + 1.5)):   # "touch the metal… foot on the ground"
                    if t >= t0:
                        for j in range(2):
                            ph = ((t - t0) * 1.4 + j / 2) % 1.0
                            stroke(c, circle(rx, ry, 26 + 70 * ph), YEL, 7, (1 - ph) * pa, glow=1.4)
    # ---------- C: WHY — the shell carries the current around you (Faraday cage)
    elif t < D0:
        u = t - C0
        ground(c, t); cloud(c, CX - 30, 690, t, flick=max(0.0, 1 - abs(u - 0.9) / 0.12)); rain(c, t, 0.8)
        if 0.72 <= u < 1.5:
            bolt(c, CX - 10, 772, carx - 30 * CS, G - 300 * CS, eout(seg(u, 0.72, 0.9)), 1 - seg(u, 1.1, 1.5), seed=4)
        ch = smooth(seg(u, 0.85, 1.2))
        if 1.7 <= u < 4.9: front_car(c, carx, t, charge=ch, safe=smooth(seg(u, 2.5, 3.4)), fear=0.25 * (1 - seg(u, 2.0, 3.5)))
        else: car(c, carx, t, charge=ch, safe=float(u > 4.9), fear=0.25 * (u < 1.7), look=0.2)
        k = smooth(seg(u, 5.3, 5.8))
        if k > 0:
            text(c, "أمان", carx + 52 * CS, G - 330 * CS - 78, 58, GREEN, k, 0.8 + 0.2 * back(k))
            stroke(c, line((carx + 52 * CS, G - 330 * CS - 44), (carx + 52 * CS, G - 292 * CS)), GREEN, 4, k, glow=1)
    # ---------- D: MYTH — it is not the rubber tyres
    elif t < E0:
        u = t - D0
        ground(c, t); cloud(c, CX - 30, 690, t, a=1 - smooth(seg(u, 0.1, 0.6)) + smooth(seg(t, E0 - 0.5, E0))); rain(c, t, 0.8)
        hl = smooth(seg(u, 0.5, 0.9))
        car(c, carx, t, tire_hl=hl * (1 - seg(u, 3.5, 4.0)), look=0.2)
        xmark(c, carx + 205 * CS, G - 58 * CS, 46, seg(u, 1.5, 1.9), 1 - seg(u, 3.5, 4.0), w=12)
    # ---------- E: THE RIGHT WAY — four moves
    elif t < F0:
        u = t - E0
        ground(c, t); cloud(c, CX - 30, 690, t, flick=0.6 * (math.sin(t * 5) > 0.97)); rain(c, t, 0.8)
        s2 = STEPS[1][0] - E0; s3 = STEPS[2][0] - E0; s4 = STEPS[3][0] - E0
        car(c, carx, t, hazard=smooth(seg(u, 0.9, 1.1)), glass=seg(u, s2 + 0.2, s2 + 1.3),
            hands=seg(u, s3 + 0.2, s3 + 1.0), safe=0.5 * smooth(seg(u, s3 + 1.0, s3 + 1.8)), look=0.2)
        if u > s4:                                   # 30-minute neon clock above the car
            k = seg(u, s4 + 0.1, s4 + 1.7); ca = smooth(seg(u, s4, s4 + 0.3)) * (1 - seg(t, F0 - 0.3, F0))
            ccx, ccy = carx + 340, 930
            stroke(c, circle(ccx, ccy, 74), DIM, 5, 0.6 * ca, glow=0.3)
            arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(ccx - 74, ccy - 74, ccx + 74, ccy + 74), -90, 180 * eout(k))
            stroke(c, arc, YEL, 9, ca, glow=1.4)
            ang = math.radians(-90 + 180 * eout(k))
            stroke(c, line((ccx, ccy), (ccx + 54 * math.cos(ang), ccy + 54 * math.sin(ang))), YEL, 6, ca, glow=1)
            stroke(c, line((ccx, ccy), (ccx, ccy - 34)), WHITE, 5, ca, glow=0.5)
    # ---------- F: OUT — the storm moves on, he steps out
    else:
        u = t - F0
        ground(c, t)
        sun = smooth(seg(u, 0.5, 2.2))
        sx, sy = CX + 250, lerp(1050, 850, sun)
        glow_blob(c, sx, sy, 420, YEL, 0.22 * sun)
        stroke(c, circle(sx, sy, 62), YEL, 8, sun, glow=1.5)
        for k in range(8):
            ang = k * math.pi / 4 + t * 0.5
            stroke(c, line((sx + 88 * math.cos(ang), sy + 88 * math.sin(ang)),
                           (sx + 122 * math.cos(ang), sy + 122 * math.sin(ang))), YEL, 7, sun, glow=1.2)
        cloud(c, CX - 30 - 900 * ein(seg(u, 0.2, 2.4)), 690, t, a=storm)
        rain(c, t, 0.8 * storm)
        out = smooth(seg(u, 1.6, 2.1))
        car(c, carx, t, occupant=out < 0.5, look=0.2)
        if out > 0:
            wx = lerp(carx - 40, carx - 400, smooth(seg(u, 1.9, 4.0)))
            wk = (u - 1.9) * 7.5 if 1.9 < u < 4.0 else 0
            character(c, wx, G, 1.0, t, out, walk=wk, look=lerp(-0.6, 0.6, smooth(seg(u, 3.9, 4.4))),
                      arm=(wx + 70, G - 265 - 14 * math.sin(t * 9)) if u > 4.1 else None)
    c.restore()

    # ---------- flashes (screen space)
    if flash > 0:
        c.drawPaint(skia.Paint(Color=skia.Color(255, 250, 225, int(165 * clamp(flash)))))
    if B0 <= t < C0:
        rf = max(0.0, 1 - abs(t - red_hit - 0.05) / 0.25)
        if rf > 0: c.drawPaint(skia.Paint(Color=skia.Color(255, 40, 40, int(70 * rf))))

    # ---------- captions (top) + data line (below the ground)
    Y2 = 1560
    if t < B0:
        cu1 = 3.76
        if t < POV_END: text(c, "البرق ضرب عربيتك", CX, 345, 104, WHITE, 1.0, 1.0 + 0.04 * back(seg(t, 0, 0.25)))
        caption(c, "وانت جوّاها", t, POV_END, cu1 - 0.05, color=YEL, px=124)
        caption(c, "تهرب ولا تفضل جوّاها؟", t, cu1, B0 - 0.15, px=100)
        k = seg(t, 2.6, 3.4)
        if k > 0:
            a = smooth(seg(t, 2.6, 2.8)) * (1 - seg(t, B0 - 0.3, B0 - 0.1))
            text(c, ar_num(round(300 * eout(k) / 10) * 10) + " مليون فولت", CX, Y2, 96, YEL, a, 0.9 + 0.1 * back(k))
            text(c, "أسخن من سطح الشمس ٥ مرات", CX, Y2 + 120, 50, WHITE, a * seg(t, 3.9, 4.2), wt="Bold")
    elif t < C0:
        caption(c, "مخك بيقولك: اطلع واجري", t, B0 + 0.15, RED_T - 0.1, px=92)
        caption(c, "دي الغلطة القاتلة", t, RED_T + 0.1, VO4T - 0.1, color=RED, px=112)
        caption(c, "الكهربا هتعدّي من جسمك", t, VO4T + 1.9, C0 - 0.15, color=RED, px=92)
        a = smooth(seg(t, VO4T + 0.2, VO4T + 0.5)) * (1 - seg(t, C0 - 0.35, C0 - 0.15))
        text(c, "لمست المعدن + رجلك على الأرض", CX, Y2 + 130, 56, YEL, a, wt="Bold")
    elif t < D0:
        caption(c, "خليك جوّاها", t, C0 + 0.3, C0 + 1.3, color=GREEN, px=120)
        caption(c, "الكهربا بتمشي على الحديد من برّا", t, C0 + 1.45, C0 + 4.6, px=84)
        caption(c, "قفص فاراداي", t, C0 + 4.95, D0 - 0.15, color=CYAN, px=132)
        a = smooth(seg(t, C0 + 5.2, C0 + 5.5)) * (1 - seg(t, D0 - 0.35, D0 - 0.15))
        text(c, "جوّه القفص الكهربا متوصلكش", CX, Y2, 58, WHITE, a, wt="Bold")
    elif t < E0:
        caption(c, "مش الكوتش اللي بيحميك", t, D0 + 0.15, D0 + 1.9, px=92)
        caption(c, "المعدن هو اللي بيحميك", t, D0 + 2.05, E0 - 0.15, color=CYAN, px=96)
        a = smooth(seg(t, D0 + 0.9, D0 + 1.2)) * (1 - seg(t, E0 - 0.35, E0 - 0.15))
        text(c, "البرق عدّى كيلومترات من الهوا", CX, Y2, 54, WHITE, a, wt="Bold")
        text(c, "شوية كوتش مش هيوقفوه", CX, Y2 + 96, 54, WHITE, a * seg(t, D0 + 1.6, D0 + 1.9), wt="Bold")
    elif t < F0:
        caption(c, "الصح تعمل إيه؟", t, E0 + 0.1, F0 - 0.2, color=YEL, px=112)
        for i, (ts, s) in enumerate(STEPS):
            k = seg(t, ts, ts + 0.3)
            if k <= 0: continue
            a = k * (1 - seg(t, F0 - 0.3, F0 - 0.1)); yy = 1455 + i * 104
            cur = 1.0 if (i == len(STEPS) - 1 or t < STEPS[i + 1][0]) else 0.55
            text(c, s, CX - 40 + (1 - eout(k)) * 60, yy, 56, WHITE, a * cur, wt="Bold", maxw=W * 0.74)
            check(c, W - 96, yy, 22, seg(t, ts + 0.15, ts + 0.5), a)
    else:
        caption(c, "فيزياء الخطر", t, F0 + 0.5, END, color=YEL, px=128, y=400)
        text(c, "تابعنا — خطر جديد كل أسبوع", CX, 530, 58, WHITE, smooth(seg(t, F0 + 0.9, F0 + 1.3)), wt="Bold")
        text(c, "المرة الجاية: ليه البرق بيختار أطول حاجة؟", CX, Y2, 50, CYAN,
             smooth(seg(t, F0 + 2.0, F0 + 2.4)), wt="Bold")

    # vignette + fade in/out
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial(
        (CX, H / 2), 1250, [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 150)])))
    fade = seg(t, END - 0.5, END)
    if fade > 0: c.drawPaint(skia.Paint(Color=skia.Color(0, 0, 0, int(255 * clamp(fade)))))
    return surf.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]


# ------------------------------------------------------------------ score (clean, harmonic, no noise)
SR = 44100
def _tone(f, t, nh=5, det=0.004):
    s = np.zeros_like(t)
    for v in (-det, 0, det):
        for h in range(1, nh + 1): s += np.sin(2 * np.pi * f * (1 + v) * h * t) / h
    return s / (3 * nh)

def _hit(mix, at, f=48, amp=0.6, dec=0.4, stab=110):
    i = int(at * SR)
    if i >= len(mix): return
    k = np.arange(len(mix) - i) / SR
    mix[i:] += amp * np.exp(-k / dec) * np.sin(2 * np.pi * f * k) + 0.45 * amp * np.exp(-k / 0.14) * (
        np.sin(2 * np.pi * stab * k) + 0.5 * np.sin(2 * np.pi * stab * 2 * k))

def _pluck(mix, at, f, amp=0.12, dec=0.35):
    i = int(at * SR)
    if i < 0 or i >= len(mix): return
    k = np.arange(min(len(mix) - i, int(1.6 * SR))) / SR
    mix[i:i + len(k)] += amp * np.exp(-k / dec) * (np.sin(2 * np.pi * f * k) + 0.35 * np.sin(4 * np.pi * f * k)
                                                 + 0.15 * np.sin(6 * np.pi * f * k))

def score(out):
    N = int((END + 0.2) * SR); t = np.arange(N) / SR; m = np.zeros(N)
    env = lambda a, b, r=0.6: np.clip((t - a) / r, 0, 1) * np.clip((b - t) / r, 0, 1)
    A1, C2, E2, F1, G1 = 55.0, 65.41, 82.41, 43.65, 49.0
    # dark A-minor bed through the danger; lifts to F then C major for the answer; bright C at the end
    m += (_tone(A1, t) + .6 * _tone(E2, t) + .5 * _tone(C2, t)) * 0.34 * env(0, C0 + 0.4, 0.5)
    m += (_tone(F1, t) + .6 * _tone(C2, t) + .5 * _tone(87.31, t)) * 0.30 * env(C0, D0 + 0.3)
    m += (_tone(A1, t) + .6 * _tone(E2, t)) * 0.26 * env(D0, E0 + 0.3)
    m += (_tone(C2, t) + .6 * _tone(98.0, t) + .45 * _tone(130.81, t)) * 0.28 * env(E0, F0 + 0.3)
    m += (_tone(C2, t) + .6 * _tone(98.0, t) + .5 * _tone(164.81, t) + .3 * _tone(261.63, t, 3)) * 0.34 * env(F0, END + 1, 0.9)
    # tense minor-second strings while "instinct" plays out
    m += (_tone(220, t) + .7 * _tone(233.08, t)) * 0.11 * np.clip((t - B0) / (RED_T - B0), 0, 1) ** 2 * (t < RED_T)
    # heartbeat, speeding up into the fatal-mistake hit
    b = B0 + 0.3
    while b < RED_T:
        for d in (0, 0.16):
            i = int((b + d) * SR); k = np.arange(int(0.16 * SR)) / SR
            m[i:i + len(k)] += (0.26 if d == 0 else 0.17) * np.exp(-k / 0.05) * np.sin(2 * np.pi * 58 * k)
        b += lerp(0.78, 0.40, seg(b, B0, RED_T))
    # driving bass ostinato from the very first frame (eighth notes, 120 bpm): the hook has a pulse at once
    pat = [55.0, 55.0, 110.0, 55.0, 65.41, 55.0, 110.0, 82.41]; tt = 0.0; n = 0
    while tt < C0:
        _pluck(m, tt, pat[n % 8], 0.17 if n % 4 == 0 else 0.11, 0.16); tt += 0.25; n += 1
    # a cold, catchy four-note figure over the "instinct" beat, getting louder
    fig = [440.0, 523.25, 659.25, 622.25]; tt = B0 + 0.25; n = 0
    while tt < RED_T:
        _pluck(m, tt, fig[n % 4], 0.05 + 0.07 * seg(tt, B0, RED_T), 0.3); tt += 0.5; n += 1
    # tonal risers into the two big hits (a sine sweep, not noise)
    for at, ln in ((T_STRIKE, 0.8), (RED_T, 1.4)):
        i0 = int(max(0, at - ln) * SR); i1 = int(at * SR); k = np.arange(i1 - i0) / SR; r = k / max(1e-6, k[-1])
        ph = 2 * np.pi * np.cumsum(180 + 720 * r ** 2) / SR
        m[i0:i1] += 0.13 * r ** 2 * (np.sin(ph) + 0.5 * np.sin(2 * ph))
    _hit(m, T_STRIKE, 46, 0.9, 0.5, 110)
    _hit(m, RED_T, 41, 0.7, 0.45, 77.78)
    _hit(m, C0 + 0.9, 48, 0.45, 0.4, 130.81)
    # a steady musical pulse (eighth notes, 104 bpm) from the answer on — gives it drive
    beat = 60 / 104 / 2; seqC = [174.61, 261.63, 349.23, 261.63]; seqE = [130.81, 196.0, 261.63, 329.63]
    tt = C0 + 1.3; n = 0
    while tt < END - 1.2:
        sq = seqC if tt < D0 else ([110.0, 164.81, 220.0, 164.81] if tt < E0 else seqE)
        _pluck(m, tt, sq[n % 4], 0.085 if tt < F0 else 0.11, 0.22)
        tt += beat; n += 1
    for (ts, _), f in zip(STEPS, (523.25, 587.33, 659.25, 783.99)):
        _pluck(m, ts, f, 0.2, 0.5); _pluck(m, ts, f / 2, 0.12, 0.5)
    for i, f in enumerate((523.25, 659.25, 783.99, 1046.5)): _pluck(m, F0 + 0.5 + i * 0.14, f, 0.16, 0.7)
    rev = np.zeros(N)
    for d_ms, g in ((41, .30), (67, .22), (97, .17), (149, .12), (211, .08)):
        d = int(d_ms / 1000 * SR); rev[d:] += g * m[:N - d]
    m = (m + 0.4 * rev) * np.clip(t / 0.15, 0, 1) * np.clip((END + 0.1 - t) / 1.2, 0, 1)
    m = np.tanh(m * 1.15); m = m / np.abs(m).max() * 0.9
    # narration on top; the music ducks under every spoken line and comes back up in the gaps
    v = np.zeros(N)
    for i, at in VO:
        p = os.path.join(VO_DIR, "FS-F9001_%02d.wav" % i)
        if not os.path.exists(p): continue
        with wave.open(p) as w:
            x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32768.0
            if w.getnchannels() == 2: x = x.reshape(-1, 2).mean(1)
            sr = w.getframerate()
        x = np.interp(np.arange(int(len(x) * SR / sr)) * sr / SR, np.arange(len(x)), x)
        x = x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * 0.16
        j = int(at * SR); x = x[:max(0, N - j)]; v[j:j + len(x)] += x
    if np.abs(v).max() > 0:
        k = int(0.18 * SR); e = np.convolve(np.abs(v), np.ones(k) / k, "same"); e = np.clip(e / 0.05, 0, 1)
        m = m * (0.62 - 0.40 * e) + np.clip(v, -0.98, 0.98)
        m = m / np.abs(m).max() * 0.92
    with wave.open(out, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m * 32767).astype(np.int16).tobytes())


# ------------------------------------------------------------------ cli
def render(out):
    wav = out + ".wav"; score(wav)
    n = int(END * FPS)
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS),
         "-i", "-", "-i", wav, "-vf", "noise=alls=3:allf=t,scale=out_color_matrix=bt709,format=yuv420p",
         "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-colorspace", "bt709", "-color_primaries", "bt709",
         "-color_trc", "bt709", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k",
         "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for i in range(n):
        ff.stdin.write(np.ascontiguousarray(frame(i / FPS)).tobytes())
        if i % 150 == 0: print("[neon] frame %d/%d" % (i, n), flush=True)
    ff.stdin.close(); ff.wait(); os.remove(wav); print("[neon] wrote", out)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "render": render(sys.argv[2])
    elif cmd == "frame": Image.fromarray(frame(float(sys.argv[2]))).save(sys.argv[3])
    elif cmd == "sheet":
        ts = [0.0, 0.86, 1.6, 3.0, 4.6, 7.9, 9.2, 13.0, 18.6, 21.4, 31.5, 38.6]
        ims = [Image.fromarray(frame(x)).resize((360, 640)) for x in ts]
        sh = Image.new("RGB", (360 * 6, 640 * 2))
        for i, im in enumerate(ims): sh.paste(im, ((i % 6) * 360, (i // 6) * 640))
        sh.save(sys.argv[2])
