# -*- coding: utf-8 -*-
"""«حصل فعلاً» — FS true-story shorts engine (line 4).

A DISTINCT cinematic look from the neon «فيزياء الخطر» line: full-colour atmospheric skies, layered depth,
god-rays and drifting haze, and DRAMATICALLY-LIT SILHOUETTE characters that really move (reusing the proven
two-bone-IK `rig.figure`, rendered off-screen then recoloured into a dark silhouette with a warm rim light).
Everything is drawn frame by frame with Skia — no stock footage, no AI stills, no image licences to track.

Free stack only: skia-python, Pillow(raqm), numpy, ffmpeg. Renders locally, no GPU.

    python story.py frame  T OUT.png     # one frame at T seconds  (use constantly while animating)
    python story.py sheet  OUT.png [a b] # 12-frame contact sheet (optional first/last second)
    python story.py render OUT.mp4       # full short + cinematic score

Narration is added LATER by the voice thread (same as the neon line): the picture-and-music version carries the
story in on-screen Arabic captions; when the voice package arrives, beats retime to the word times.

Pilot episode: Juliane Koepcke / LANSA 508 (24 Dec 1971) — verified true (92 aboard, 91 died, sole survivor;
fell ~3 km strapped to her seat after the plane broke up; 11 days alone in the Amazon, found by loggers).
"""
import math, os, subprocess, sys, wave
import numpy as np
import skia
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
CINE = os.path.join(os.path.dirname(HERE), "cine")
sys.path.insert(0, CINE)
import neon as N                     # noqa: E402  (reused helpers + font path)
import rig                           # noqa: E402  (posable IK figure)
from neon import clamp, seg, smooth, eout, ein, back, lerp, col, ar_num   # noqa: E402

W, H, FPS = 1080, 1920, 30
CX, CY = W / 2, H / 2

# ------------------------------------------------------------------ palette (the look lives here; easy to retune)
INK    = (10, 11, 16)            # deepest shadow / silhouette body
INK2   = (16, 18, 26)
PAPER  = (244, 240, 232)         # caption text
AMBER  = (255, 186, 96)          # warm rim / key light
GOLD   = (255, 214, 140)
CYANW  = (190, 232, 255)         # lightning / cold light
LEAF   = (150, 206, 120)         # forest light

# vertical sky gradients per mood: list of (position 0..1, (r,g,b))
SKY_DUSK  = [(0.0, (30, 36, 70)), (0.42, (78, 72, 108)), (0.72, (214, 120, 74)), (1.0, (250, 188, 120))]
SKY_STORM = [(0.0, (8, 10, 20)),  (0.5, (24, 26, 42)),   (0.82, (46, 40, 58)),   (1.0, (62, 50, 66))]
SKY_FALL  = [(0.0, (60, 66, 96)), (0.5, (120, 120, 140)),(0.8, (176, 150, 150)), (1.0, (210, 180, 160))]
SKY_JUNG  = [(0.0, (30, 60, 48)), (0.46, (22, 48, 38)),  (0.8, (12, 28, 24)),    (1.0, (7, 16, 14))]
SKY_RIVER = [(0.0, (36, 66, 72)), (0.5, (26, 52, 56)),   (0.82, (16, 34, 38)),   (1.0, (10, 22, 24))]
SKY_DAWN  = [(0.0, (42, 46, 82)), (0.5, (150, 110, 120)),(0.8, (236, 150, 96)),  (1.0, (255, 200, 128))]
SKY_VOID  = [(0.0, (12, 14, 22)), (0.6, (9, 10, 16)),    (1.0, (5, 6, 10))]

RND = np.random.RandomState(508)


# ================================================================== low-level paint helpers
def sky(c, stops, t=0.0, drift=0.0):
    sh = skia.GradientShader.MakeLinear([(0, 0), (0, H)], [col(s[1]) for s in stops], [s[0] for s in stops])
    c.drawPaint(skia.Paint(Shader=sh))


def soft_rect(c, x0, y0, x1, y1, color, a, blur=0):
    p = skia.Paint(AntiAlias=True, Color=col(color, a))
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), p)


def blob(c, x, y, rx, ry, color, a, blur=0, add=False):
    p = skia.Paint(AntiAlias=True, Color=col(color, a))
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if add: p.setBlendMode(skia.BlendMode.kPlus)
    c.drawOval(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), p)


def glow(c, x, y, r, color, a):
    if a <= 0.003: return
    sh = skia.GradientShader.MakeRadial((x, y), r, [col(color, a), col(color, 0)])
    pt = skia.Paint(AntiAlias=True, Shader=sh); pt.setBlendMode(skia.BlendMode.kPlus)
    c.drawCircle(x, y, r, pt)


def rays(c, ox, oy, color, a, t, n=8, length=1700, half=0.55, add=True):
    """Volumetric light shafts from (ox,oy)."""
    pt = skia.Paint(AntiAlias=True)
    if add: pt.setBlendMode(skia.BlendMode.kPlus)
    pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 26))
    for i in range(n):
        f = i / (n - 1) - 0.5
        ang = math.pi / 2 + f * half + 0.05 * math.sin(t * 0.4 + i)
        w = (40 + 36 * math.sin(t * 0.7 + i * 1.7)) * (1 - 0.3 * abs(f))
        dx, dy = math.cos(ang), math.sin(ang)
        nx, ny = -dy, dx
        path = skia.Path()
        path.moveTo(ox - nx * 10, oy - ny * 10)
        path.lineTo(ox + dx * length - nx * w, oy + dy * length - ny * w)
        path.lineTo(ox + dx * length + nx * w, oy + dy * length + ny * w)
        path.close()
        aa = a * (0.5 + 0.5 * math.sin(t * 0.9 + i)) * (1 - 0.4 * abs(f))
        pt.setColor(col(color, max(0.0, aa)))
        c.drawPath(path, pt)


def motes(c, t, n, color, a, y0=0, y1=H, speed=22, seed=1, rx=3):
    r = np.random.RandomState(seed)
    xs = r.uniform(0, W, n); ys = r.uniform(y0, y1, n); ph = r.uniform(0, 7, n); sp = r.uniform(0.5, 1.5, n)
    for i in range(n):
        y = (ys[i] - t * speed * sp[i]) % (y1 - y0) + y0
        x = xs[i] + 26 * math.sin(t * 0.5 + ph[i])
        aa = a * (0.4 + 0.6 * (0.5 + 0.5 * math.sin(t * 1.3 + ph[i])))
        blob(c, x, y, rx, rx, color, aa, blur=2, add=True)


def grade(c, t, fade_in=0.0, fade_out=0.0, vig=160, bars=70):
    """Film finish applied in screen space: lens vignette, soft letterbox, gentle fades."""
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial(
        (CX, CY), 1180, [col((0, 0, 0), 0.0), col((0, 0, 0), 0.0), col((0, 0, 0), vig / 255)], [0.0, 0.62, 1.0])))
    # thin cinematic bars (gradient, not hard) top and bottom
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, bars), skia.Paint(Shader=skia.GradientShader.MakeLinear(
        [(0, 0), (0, bars)], [col((0, 0, 0), 0.9), col((0, 0, 0), 0.0)])))
    c.drawRect(skia.Rect.MakeLTRB(0, H - bars, W, H), skia.Paint(Shader=skia.GradientShader.MakeLinear(
        [(0, H - bars), (0, H)], [col((0, 0, 0), 0.0), col((0, 0, 0), 0.9)])))
    if fade_in > 0:  c.drawPaint(skia.Paint(Color=col((0, 0, 0), fade_in)))
    if fade_out > 0: c.drawPaint(skia.Paint(Color=col((0, 0, 0), fade_out)))


def flash(c, a, color=(255, 255, 255)):
    if a > 0.003:
        p = skia.Paint(Color=col(color, clamp(a))); p.setBlendMode(skia.BlendMode.kPlus)
        c.drawPaint(p)


# ================================================================== camera
def cam(c, z=1.0, cx=CX, cy=CY, shake=0.0, t=0.0):
    sx = shake * math.sin(t * 57.0); sy = shake * math.cos(t * 49.0)
    c.translate(CX + sx, CY + sy); c.scale(z, z); c.translate(-cx, -cy)


# ================================================================== captions (cinematic, with a readability band)
def _band(c, y, a, hh=165):
    c.drawRect(skia.Rect.MakeLTRB(0, y - hh, W, y + hh), skia.Paint(Shader=skia.GradientShader.MakeLinear(
        [(0, y - hh), (0, y + hh)], [col((0, 0, 0), 0), col((0, 0, 0), 0.62 * a), col((0, 0, 0), 0)], [0, 0.5, 1])))


def caption(c, s, t, t0, t1, y=1500, px=72, color=PAPER, sub=None):
    if t < t0 or t > t1 + 0.45: return
    a = seg(t, t0, t0 + 0.42) * (1 - seg(t, t1, t1 + 0.38))
    if a <= 0.003: return
    rise = (1 - eout(seg(t, t0, t0 + 0.55))) * 24
    _band(c, y, a, 150 if not sub else 210)
    N.text(c, s, CX, y + rise, px, color, a, wt="Black", maxw=W * 0.86)
    if sub:
        N.text(c, sub, CX, y + 96 + rise * 0.5, 44, GOLD, a * seg(t, t0 + 0.2, t0 + 0.6), wt="Bold", maxw=W * 0.8)


def bigcap(c, s, t, t0, t1, sub=None, y=CY - 40):
    if t < t0 or t > t1 + 0.5: return
    a = seg(t, t0, t0 + 0.5) * (1 - seg(t, t1, t1 + 0.4))
    if a <= 0.003: return
    k = back(seg(t, t0, t0 + 0.6))
    N.text(c, s, CX, y, 94, PAPER, a, 0.8 + 0.2 * k, wt="Black", maxw=W * 0.86)
    if sub:
        N.text(c, sub, CX, y + 120, 48, GOLD, a * seg(t, t0 + 0.25, t0 + 0.7), wt="Bold", maxw=W * 0.8)


def tag(c, s, t, t0, color=GOLD, y=150, px=50):
    a = seg(t, t0, t0 + 0.4)
    if a <= 0.003: return
    N.text(c, s, CX, y, px, color, a, wt="ExtraBold", maxw=W * 0.8)


# ================================================================== SILHOUETTE compositor (reuses rig.figure)
def silo(c, drawfn, a=1.0, tint=INK, rim=AMBER, rim_a=0.5, rim_blur=9, rim_off=(-7, -6)):
    """Render whatever `drawfn(cc)` draws in WHITE to an off-screen surface, then composite it onto `c`
    as a dark silhouette (tint) with a soft warm rim light (rim). This gives the cinematic lit-shadow look."""
    surf = skia.Surface(W, H); cc = surf.getCanvas(); cc.clear(skia.Color(0, 0, 0, 0))
    drawfn(cc)
    img = surf.makeImageSnapshot()
    samp = skia.SamplingOptions(skia.FilterMode.kLinear)
    pr = skia.Paint(AntiAlias=True)
    pr.setColorFilter(skia.ColorFilters.Blend(col(rim, 1.0), skia.BlendMode.kSrcIn))
    pr.setImageFilter(skia.ImageFilters.Blur(rim_blur, rim_blur))
    pr.setAlphaf(rim_a * a); pr.setBlendMode(skia.BlendMode.kPlus)
    c.drawImage(img, rim_off[0], rim_off[1], samp, pr)
    pb = skia.Paint(AntiAlias=True)
    pb.setColorFilter(skia.ColorFilters.Blend(col(tint, 1.0), skia.BlendMode.kSrcIn))
    pb.setAlphaf(a)
    c.drawImage(img, 0, 0, samp, pb)


# -------- figure poses (draw rig.figure in WHITE inside a silo() callback) --------
def pose_fall(cc, hip, s, t, rot):
    cc.save(); cc.translate(*hip); cc.rotate(rot); cc.translate(-hip[0], -hip[1])
    hx, hy = hip
    fl = 20 * math.sin(t * 6)
    rig.figure(cc, hip, s=s, t=t, facing=0, glow=False,
               hands=((hx - 150 * s, hy - 170 * s - fl), (hx + 150 * s, hy - 150 * s + fl)),
               feet=((hx - 90 * s, hy + 150 * s + fl), (hx + 95 * s, hy + 140 * s - fl)),
               eyes=1.0, fear=0.5)
    cc.restore()


def pose_seat(cc, hip, s, t, rot):
    """A girl strapped to a row of plane seats, tumbling together."""
    cc.save(); cc.translate(*hip); cc.rotate(rot); cc.translate(-hip[0], -hip[1])
    hx, hy = hip
    # seat: back + base (white -> becomes silhouette with the figure)
    seat = skia.Path()
    seat.addRoundRect(skia.Rect.MakeLTRB(hx - 70 * s, hy - 150 * s, hx + 70 * s, hy + 30 * s), 16 * s, 16 * s)   # backrest
    seat.addRoundRect(skia.Rect.MakeLTRB(hx - 78 * s, hy + 18 * s, hx + 90 * s, hy + 62 * s), 14 * s, 14 * s)    # seat pan
    cc.drawPath(seat, skia.Paint(AntiAlias=True, Color=col(N.WHITE, 1.0)))
    fl = 10 * math.sin(t * 5)
    rig.figure(cc, (hx, hy + 18 * s), s=s * 0.92, t=t, facing=0, glow=False, lean=0,
               hands=((hx - 120 * s, hy - 70 * s - fl), (hx + 120 * s, hy - 60 * s + fl)),
               feet=((hx - 44 * s, hy + 150 * s), (hx + 50 * s, hy + 150 * s)), fear=0.6)
    cc.restore()


def pose_curl(cc, hip, s, t):
    """Lying/curled on the ground, barely moving (breathing)."""
    hx, hy = hip
    br = 4 * math.sin(t * 1.6)
    rig.figure(cc, (hx, hy), s=s, t=t, facing=-1, glow=False, lean=58, head_tilt=20,
               hands=((hx - 40 * s, hy - 10 * s), (hx - 20 * s, hy + br)),
               feet=((hx + 70 * s, hy + 18 * s), (hx + 92 * s, hy + 20 * s)), fear=0.2)


def pose_walk(cc, hip, s, t, facing=1, cadence=4.4, reach=0.0):
    hx, hy = hip
    ph = t * cadence
    stepx = 44 * s; lift = 26 * s
    f0 = (hx + facing * stepx * math.cos(ph),            hy + 150 * s - max(0, lift * math.sin(ph)))
    f1 = (hx + facing * stepx * math.cos(ph + math.pi),  hy + 150 * s - max(0, lift * math.sin(ph + math.pi)))
    sw = 30 * s
    hands = ((hx - facing * sw * math.cos(ph), hy - 60 * s), (hx + facing * sw * math.cos(ph), hy - 60 * s))
    rig.figure(cc, hip, s=s, t=t, facing=facing, glow=False, lean=10 + reach * 10,
               hands=hands, feet=(f0, f1))


# ================================================================== scene elements
def cloud(c, x, y, s, color, a, blur=30):
    for dx, dy, r in ((-150, 10, 120), (-40, -30, 150), (90, -10, 135), (190, 20, 110), (20, 36, 160)):
        blob(c, x + dx * s, y + dy * s, r * s, r * 0.62 * s, color, a, blur=blur)


def clouds_layer(c, t, pan, color, a, rows):
    for (y, sc, sp, n, seed) in rows:
        r = np.random.RandomState(seed); xs = r.uniform(-200, W + 200, n)
        for i in range(n):
            x = (xs[i] + t * sp - pan * sp * 0.02) % (W + 500) - 250
            cloud(c, x, y + 20 * math.sin(t * 0.2 + i), sc, color, a)


def airplane(c, x, y, s, bank, u, broken=0.0):
    """Side-3/4 airliner silhouette (white -> silhouette). broken 0..1 tears the right wing + fire."""
    def draw(cc):
        cc.save(); cc.translate(x, y); cc.rotate(bank); cc.scale(s, s)
        fus = skia.Path(); fus.addRoundRect(skia.Rect.MakeLTRB(-320, -34, 340, 40), 34, 34)
        nose = skia.Path(); nose.moveTo(340, -30); nose.quadTo(420, 0, 340, 40); nose.close()
        tail = skia.Path(); tail.moveTo(-320, -20); tail.lineTo(-400, -120); tail.lineTo(-360, -120)
        tail.lineTo(-300, -20); tail.close()
        wingL = skia.Path(); wingL.moveTo(-40, 20); wingL.lineTo(-150, 150); wingL.lineTo(-70, 150); wingL.lineTo(30, 26); wingL.close()
        cc.drawPath(fus, skia.Paint(AntiAlias=True, Color=col(N.WHITE))); cc.drawPath(nose, skia.Paint(AntiAlias=True, Color=col(N.WHITE)))
        cc.drawPath(tail, skia.Paint(AntiAlias=True, Color=col(N.WHITE))); cc.drawPath(wingL, skia.Paint(AntiAlias=True, Color=col(N.WHITE)))
        # right wing (tears away when broken)
        cc.save(); cc.translate(60 * broken, 40 * broken); cc.rotate(26 * broken)
        wingR = skia.Path(); wingR.moveTo(0, -10); wingR.lineTo(120, 120); wingR.lineTo(50, 120); wingR.lineTo(-40, 0); wingR.close()
        cc.drawPath(wingR, skia.Paint(AntiAlias=True, Color=col(N.WHITE))); cc.restore()
        cc.restore()
    silo(c, draw, rim=AMBER, rim_a=0.42, tint=INK2)
    # cabin window lights
    for i in range(7):
        glow(c, x - 220 * s + i * 56 * s, y - 2 * s, 10 * s, GOLD, 0.5 * (1 - broken))
    if broken > 0.05:   # fire + embers at the torn wing root
        fx, fy = x + 70 * s, y + 30 * s
        glow(c, fx, fy, 150 * s * broken, (255, 120, 40), 0.7 * broken)
        glow(c, fx, fy, 70 * s * broken, GOLD, 0.8 * broken)
        for i in range(10):
            glow(c, fx + RND.uniform(-90, 90) * s, fy - (u * 240 + i * 40) % 400 * s, 5 * s, (255, 150, 60), 0.6 * broken)


def lightning(c, x0, y0, x1, y1, a, seed=3):
    if a <= 0.01: return
    r = np.random.RandomState(seed); pts = [(x0, y0)]
    n = 7
    for i in range(1, n):
        k = i / n; jg = 90 * (1 - k)
        pts.append((lerp(x0, x1, k) + r.uniform(-jg, jg), lerp(y0, y1, k)))
    pts.append((x1, y1))
    path = skia.Path(); path.moveTo(*pts[0])
    for p in pts[1:]: path.lineTo(*p)
    for w, al, bl in ((30, 0.35, 24), (14, 0.6, 8), (5, a, 0)):
        pt = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, Color=col(CYANW, al * a),
                        StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
        if bl: pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, bl))
        pt.setBlendMode(skia.BlendMode.kPlus); c.drawPath(path, pt)


def canopy(c, t, pan):
    # far canopy haze
    soft_rect(c, 0, 0, W, 520, (40, 76, 56), 0.5, blur=60)
    rows = [(150, 1.7, 0.03, 7, 11, (18, 44, 34)), (330, 2.3, 0.06, 6, 22, (12, 32, 26))]
    for (y, sc, spd, n, seed, cl) in rows:
        r = np.random.RandomState(seed); xs = r.uniform(-200, W + 200, n)
        for i in range(n):
            x = (xs[i] - pan * spd * 60) % (W + 400) - 200
            for dx, dy, rr in ((-120, 0, 150), (0, -40, 180), (120, 0, 150)):
                blob(c, x + dx * sc * 0.5, y + dy, rr * sc, rr * 0.7 * sc, cl, 0.95, blur=14)
    # trunks (foreground, fast parallax)
    r = np.random.RandomState(99)
    for i in range(5):
        x = (r.uniform(0, W) - pan * 0.5) % (W + 400) - 200
        soft_rect(c, x - 26, 380, x + 26, H, (8, 18, 15), 0.96)
        soft_rect(c, x - 30, 380, x - 20, H, (18, 38, 28), 0.5)


def water_ribbon(c, t, y, color=(120, 160, 160)):
    path = skia.Path(); path.moveTo(-50, y + 120)
    for i in range(0, W + 150, 60):
        path.lineTo(i, y + 40 * math.sin(i * 0.006 + t * 0.4))
    path.lineTo(W + 50, y + 120); path.lineTo(W + 50, H); path.lineTo(-50, H); path.close()
    sh = skia.GradientShader.MakeLinear([(0, y - 40), (0, H)], [col(color, 0.8), col((18, 34, 36), 0.9)])
    c.drawPath(path, skia.Paint(AntiAlias=True, Shader=sh))
    for i in range(14):   # shimmer
        x = (i * 90 + t * 30) % W
        blob(c, x, y + 30 + 30 * math.sin(x * 0.006 + t * 0.4), 40, 3, (210, 235, 235), 0.5, blur=4, add=True)


def hut(c, x, y, s):
    def draw(cc):
        body = skia.Path(); body.addRect(skia.Rect.MakeLTRB(x - 120 * s, y - 120 * s, x + 120 * s, y + 20 * s))
        roof = skia.Path(); roof.moveTo(x - 150 * s, y - 120 * s); roof.lineTo(x, y - 230 * s); roof.lineTo(x + 150 * s, y - 120 * s); roof.close()
        for st in (roof, body): cc.drawPath(st, skia.Paint(AntiAlias=True, Color=col(N.WHITE)))
        for k in range(4):   # stilts
            cc.drawRect(skia.Rect.MakeLTRB(x - 100 * s + k * 66 * s, y + 20 * s, x - 90 * s + k * 66 * s, y + 120 * s), skia.Paint(Color=col(N.WHITE)))
    silo(c, draw, rim=AMBER, rim_a=0.5, tint=INK)
    glow(c, x, y - 60 * s, 70 * s, GOLD, 0.8)             # warm window
    soft_rect(c, x - 26 * s, y - 86 * s, x + 26 * s, y - 34 * s, GOLD, 0.9)


# ================================================================== the episode (timeline + captions)
# Captions carry NO harakat (voice package gets the diacritics later). ta-marbuta kept.
DUR = 47.0
A0, B0, C0, D0, E0, F0, G0, Hh, END0 = 0.0, 5.0, 9.6, 14.2, 19.2, 24.2, 30.2, 35.6, 41.2

CAP_A  = "سقطت من فوق السحاب... وعاشت"
SUB_A  = "قصة حقيقية — حصلت فعلاً"
CAP_B  = "ليلة الكريسماس ١٩٧١ — طيارة دخلت وسط عاصفة رعدية"
CAP_C  = "صاعقة ضربت الجناح، ولعت فيه نار... والطيارة اتفككت في الهوا"
CAP_D  = "يوليانه، ١٧ سنة، لسه مربوطة في كرسيها — وقعت ٣ كيلومتر"
CAP_E  = "صحيت جوه الأمازون... لوحدها، ومكسورة"
CAP_F  = "فاكرة إن المية بتوصّل للناس — مشيت ورا الغدير أيام"
CAP_G  = "بعد ١١ يوم... لقت كوخ صيادين، واتنقذت"
CAP_H  = "من ٩٢ شخص... نجا واحد بس"


def scene(c, t):
    """Draw the world (under camera) for time t."""
    # -------- A hook: a tiny figure in a seat falling through a vast dusk cloudscape
    if t < B0:
        u = t - A0
        sky(c, SKY_DUSK)
        clouds_layer(c, t, 0, (250, 196, 150), 0.9, [(1480, 2.2, 10, 5, 3), (1250, 1.6, 7, 5, 8)])
        clouds_layer(c, t, 0, (120, 110, 150), 0.6, [(640, 1.1, -6, 6, 15), (420, 0.8, -4, 6, 21)])
        glow(c, W * 0.7, 1360, 420, GOLD, 0.35)
        y = lerp(420, 1180, eout(seg(u, 0.2, 4.6)))
        silo(c, lambda cc: pose_seat(cc, (CX - 20, y), 0.72, t, rot=18 * math.sin(u * 1.1)), rim_a=0.42)
        motes(c, t, 40, (255, 220, 180), 0.5, speed=-60, seed=5)   # updraft specks sell the fall

    # -------- B setup: the airliner flying into a black storm
    elif t < C0:
        u = t - B0
        sky(c, SKY_STORM)
        clouds_layer(c, t, 0, (18, 20, 34), 0.95, [(520, 2.6, 8, 5, 31), (900, 3.2, 12, 5, 41)])
        if u > 1.6 and ((u * 2) % 3.1) < 0.12: flash(c, 0.25 * (1 - ((u * 2) % 3.1) / 0.12), CYANW)
        lightning(c, W * 0.2, 120, W * 0.32, 760, 0.5 * max(0, math.sin(u * 2.3)) if u > 1.6 else 0, seed=int(u * 3) + 1)
        airplane(c, lerp(W + 300, CX + 120, eout(seg(u, 0, 3.2))), 760 + 24 * math.sin(u), 0.62, bank=-8 + 4 * math.sin(u * 0.8), u=u)
        motes(c, t, 60, (120, 130, 150), 0.4, speed=90, seed=7)

    # -------- C strike + break-up
    elif t < D0:
        u = t - C0
        sky(c, SKY_STORM)
        clouds_layer(c, t, 0, (16, 18, 30), 0.95, [(520, 2.6, 8, 5, 31), (980, 3.4, 12, 5, 41)])
        strike = 1.0
        if u < 1.0:   # the bolt finds the wing
            lightning(c, W * 0.62, 60, CX + 150, 720, 1.0 if u < 0.5 else max(0, 1 - (u - 0.5) * 3), seed=4)
        airplane(c, CX + 60, 740 + 60 * ein(seg(u, 1.0, 3.2)), 0.66, bank=-6 - 30 * ein(seg(u, 1.0, 3.4)),
                 u=u, broken=smooth(seg(u, 0.9, 1.8)))
        if u > 1.0: motes(c, t, 30, (255, 150, 70), 0.6, speed=140, seed=9)   # debris

    # -------- D the fall: seat + girl spinning down ~3km, clouds rushing up
    elif t < E0:
        u = t - D0
        sky(c, SKY_FALL)
        # fast cloud rush (scaling + descending) sells the plunge
        for i in range(7):
            yy = (1600 - (t * 520 + i * 320) % 2200)
            sc = 0.6 + 1.6 * clamp((yy) / 1600)
            cloud(c, (i * 220 + 120) % W, yy, sc, (210, 200, 196), 0.5, blur=40)
        silo(c, lambda cc: pose_seat(cc, (CX + 30 * math.sin(u * 0.9), lerp(260, 1240, eout(seg(u, 0.1, 4.4)))), 0.72, t, rot=38 * math.sin(u * 1.5) + u * 40), rim_a=0.45)
        motes(c, t, 70, (235, 225, 215), 0.6, speed=-220, seed=11)

    # -------- E alone in the jungle, injured
    elif t < F0:
        u = t - E0
        sky(c, SKY_JUNG)
        rays(c, W * 0.66, -120, LEAF, 0.16, t)
        canopy(c, t, pan=0)
        glow(c, W * 0.66, 160, 300, (210, 240, 170), 0.3)
        soft_rect(c, 0, 1300, W, H, (6, 13, 11), 0.97)                 # forest floor
        soft_rect(c, 0, 1288, W, 1316, (16, 34, 26), 0.6, blur=10)
        pose_curl_wrap(c, (CX - 20, 1296), 0.78, t, rise=smooth(seg(u, 2.6, 4.2)))
        motes(c, t, 46, (200, 240, 170), 0.5, speed=10, seed=13)

    # -------- F the long walk along the creek
    elif t < G0:
        u = t - F0
        sky(c, SKY_RIVER)
        rays(c, W * 0.3, -160, LEAF, 0.12, t)
        canopy(c, t, pan=t * 2.2)                       # jungle slides by => she is moving
        water_ribbon(c, t, 1180)
        silo(c, lambda cc: pose_walk(cc, (CX - 40, 1150), 0.66, t, facing=1), rim=AMBER, rim_a=0.5)
        motes(c, t, 40, (210, 235, 210), 0.45, speed=8, seed=17)

    # -------- G rescue: she reaches the loggers' hut at dawn
    elif t < Hh:
        u = t - G0
        sky(c, SKY_DAWN)
        rays(c, W * 0.72, -120, GOLD, 0.16, t)
        water_ribbon(c, t, 1240, color=(150, 150, 170))
        hut(c, W * 0.66, 1120, 0.9)
        silo(c, lambda cc: pose_walk(cc, (lerp(W * 0.18, W * 0.44, eout(seg(u, 0.4, 4.4))), 1230), 0.6, t, facing=1, cadence=3.4), rim=GOLD, rim_a=0.55)
        motes(c, t, 34, (255, 220, 150), 0.5, speed=6, seed=19)

    # -------- H payoff: 92 figures, 91 fall dark, 1 stays lit
    elif t < END0:
        u = t - Hh
        sky(c, SKY_VOID)
        glow(c, CX, CY + 120, 520, (40, 46, 70), 0.5)
        grid_count(c, u)

    # -------- END card: series mark + follow nudge + open loop
    else:
        u = t - END0
        sky(c, SKY_VOID)
        glow(c, CX, CY, 560, (46, 40, 60), 0.5)
        endcard(c, u)


def pose_curl_wrap(c, hip, s, t, rise):
    """Lies curled, then slowly lifts her head (rise 0..1)."""
    def draw(cc):
        if rise < 0.5:
            pose_curl(cc, hip, s, t)
        else:
            k = (rise - 0.5) * 2
            rig.figure(cc, (hip[0], hip[1] - 20 * s), s=s, t=t, facing=-1, glow=False, lean=lerp(55, 20, k), head_tilt=lerp(24, 6, k),
                       hands=((hip[0] - 30 * s, hip[1] - 20 * s), (hip[0] + 10 * s, hip[1])),
                       feet=((hip[0] + 64 * s, hip[1] + 18 * s), (hip[0] + 86 * s, hip[1] + 20 * s)), fear=0.2)
    silo(c, draw, rim=AMBER, rim_a=0.5)


def grid_count(c, u):
    cols, rows = 12, 8        # 96 cells, use 92
    total = 92
    gw, gh = 760, 940; x0, y0 = CX - gw / 2, 560
    survivor = 54             # index of the lit one
    for i in range(total):
        cx = x0 + (i % cols) * (gw / (cols - 1))
        cy = y0 + (i // cols) * (gh / (rows - 1))
        appear = seg(u, 0.2 + (i % cols) * 0.02, 0.8 + (i % cols) * 0.02)
        if i == survivor:
            a = appear
            drop = 0; lit = smooth(seg(u, 2.4, 3.4))
            glow(c, cx, cy - 10, 60 + 20 * lit, GOLD, 0.5 * lit * a)
            _mini(c, cx, cy, a, color=lerp3(PAPER, GOLD, lit), rim=GOLD)
        else:
            fall = smooth(seg(u, 2.2 + (i * 0.004), 3.1 + (i * 0.004)))
            a = appear * (1 - 0.86 * fall)
            _mini(c, cx, cy + 24 * fall, a, color=(70, 74, 92), rim=(90, 96, 120))
    # count ticking up then collapsing to 1
    n = int(lerp(0, total, eout(seg(u, 0.2, 1.6)))) if u < 2.2 else 1
    N.text(c, ar_num(n), CX, 360, 150, GOLD if u > 2.4 else PAPER, seg(u, 0.1, 0.5), wt="Black")


def _mini(c, x, y, a, color, rim):
    """A tiny person icon (head + bell), drawn directly with a cheap additive rim (fast — no off-screen pass)."""
    if a <= 0.02: return
    pr = skia.Paint(AntiAlias=True, Color=col(rim, 0.5 * a)); pr.setBlendMode(skia.BlendMode.kPlus)
    pr.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 3))
    c.drawCircle(x - 3, y - 29, 15, pr)
    pb = skia.Paint(AntiAlias=True, Color=col(color, a))
    c.drawCircle(x, y - 26, 13, pb)
    b = skia.Path(); b.moveTo(x - 15, y + 24); b.quadTo(x, y - 14, x + 15, y + 24); b.close()
    c.drawPath(b, pb)


def lerp3(a, b, k): return tuple(lerp(a[i], b[i], k) for i in range(3))


def endcard(c, u):
    N.text(c, "حصل فعلاً", CX, 560, 150, PAPER, smooth(seg(u, 0.2, 0.9)), 0.84 + 0.16 * back(seg(u, 0.2, 1.0)), wt="Black")
    soft_rect(c, CX - 150, 650, CX + 150, 656, GOLD, smooth(seg(u, 0.6, 1.1)))
    # follow nudge (after the payoff), tied to a reason
    af = smooth(seg(u, 1.3, 1.8))
    if af > 0.01:
        c.drawRoundRect(skia.RRect.MakeOval(skia.Rect.MakeLTRB(CX - 300, 900, CX + 300, 1010)) if False else skia.Rect.MakeLTRB(CX - 320, 900, CX + 320, 1012), 54, 54,
                        skia.Paint(AntiAlias=True, Color=col((214, 70, 64), 0.92 * af)))
        N.text(c, "تابِع — كل يوم قصة حقيقية متتصدّقش", CX, 956, 46, PAPER, af, wt="ExtraBold", maxw=560)
    # open loop -> tomorrow's story (Harrison Okene)
    al = smooth(seg(u, 2.3, 2.8))
    if al > 0.01:
        glow(c, CX, 1320, 150, CYANW, 0.25 * al)
        blob(c, CX, 1320, 90, 90, (20, 40, 60), 0.9 * al)         # an air bubble underwater
        blob(c, CX - 18, 1298, 26, 26, CYANW, 0.5 * al, add=True)
        N.text(c, "بكرة: راجل عاش ٣ أيام محبوس تحت المية", CX, 1500, 48, GOLD, al, wt="Bold", maxw=W * 0.82)


# ================================================================== frame
def frame(t):
    surf = skia.Surface(W, H); c = surf.getCanvas()
    c.clear(col(INK))
    # camera framing per scene (push-ins, cuts, shake) — keeps the frame alive, new view <=3 s
    c.save()
    if t < B0:            cam(c, 1.06 + 0.10 * eout(seg(t, 0.2, 4.6)), CX, 760, t=t)
    elif t < C0:          cam(c, 1.02 + 0.05 * math.sin((t - B0) * 0.6), CX + 40, 760, t=t)
    elif t < D0:
        u = t - C0
        sh = 26 * max(0, 1 - abs(u - 1.1) / 0.5)
        cam(c, 1.0 + 0.4 * ein(seg(u, 1.0, 3.2)), CX + 60, 760, shake=sh, t=t)
    elif t < E0:          cam(c, 1.14 - 0.1 * eout(seg(t - D0, 0, 4)), CX, 760, shake=6, t=t)
    elif t < F0:          cam(c, 1.2 - 0.14 * eout(seg(t - E0, 0, 4.6)), W * 0.55, 1120, t=t)
    elif t < G0:          cam(c, 1.05 + 0.03 * math.sin((t - F0) * 0.5), CX, 1120, t=t)
    elif t < Hh:          cam(c, 1.02 + 0.08 * eout(seg(t - G0, 0, 5)), W * 0.6, 1120, t=t)
    elif t < END0:        cam(c, 1.0 + 0.04 * math.sin((t - Hh) * 0.4), CX, CY, t=t)
    else:                 cam(c, 1.0 + 0.02 * (t - END0), CX, CY, t=t)
    scene(c, t)
    c.restore()

    # hard-cut light flashes
    if abs(t - (C0 + 0.1)) < 0.08: flash(c, 1 - abs(t - (C0 + 0.1)) / 0.08, CYANW)
    if abs(t - D0) < 0.07:         flash(c, 1 - abs(t - D0) / 0.07, (255, 255, 255))

    grade(c, t, fade_in=1 - seg(t, 0, 0.5), fade_out=seg(t, DUR - 0.6, DUR))

    # captions (screen space)
    if t < B0:       bigcap(c, CAP_A, t, 0.6, B0 - 0.2, sub=SUB_A, y=1120)
    elif t < C0:     caption(c, CAP_B, t, B0 + 0.3, C0 - 0.2)
    elif t < D0:     (caption(c, CAP_C, t, C0 + 0.3, D0 - 0.2), tag(c, "٩٢ راكب وطاقم", t, C0 + 1.9))
    elif t < E0:     caption(c, CAP_D, t, D0 + 0.4, E0 - 0.2)
    elif t < F0:     caption(c, CAP_E, t, E0 + 0.5, F0 - 0.2)
    elif t < G0:     caption(c, CAP_F, t, F0 + 0.4, G0 - 0.2)
    elif t < Hh:     caption(c, CAP_G, t, G0 + 0.5, Hh - 0.2)
    elif t < END0:   caption(c, CAP_H, t, Hh + 2.9, END0 - 0.2, y=1520, px=78)

    return surf.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]


# ================================================================== score (cinematic, clean, no noise)
SR = 44100
def _env(n, a, d, s, r, sus=0.8):
    e = np.ones(n) * sus; ai = int(a * SR); di = int(d * SR); ri = int(r * SR)
    if ai: e[:ai] = np.linspace(0, 1, ai)
    if di: e[ai:ai + di] = np.linspace(1, sus, di)
    if ri: e[-ri:] = np.linspace(sus, 0, ri)
    return e


def _chord(t, roots, amp=0.2, det=0.004):
    o = np.zeros_like(t)
    for f in roots:
        for h, ha in ((1, 1.0), (2, 0.4), (3, 0.18)):
            o += ha * np.sin(2 * np.pi * f * h * (1 + det * (h - 1)) * t)
    return o * amp / len(roots)


def score(out):
    n = int(DUR * SR); tt = np.arange(n) / SR; mix = np.zeros(n)
    A = 55.0; C = 65.41; E = 82.41; G = 98.0; F = 87.31; D = 73.42       # low notes (Hz)
    # section pads (A-minor tension -> C-major resolve)
    segs = [(A0, C0, [A, C, E], 0.16), (C0, D0, [A, C, E], 0.2), (D0, F0, [A, D, F], 0.18),
            (F0, G0, [A, C, E], 0.16), (G0, DUR, [C, E, G], 0.2)]
    for (s0, s1, roots, amp) in segs:
        i0, i1 = int(s0 * SR), int(s1 * SR)
        seg_t = tt[i0:i1]
        env = _env(len(seg_t), 0.6, 0.2, 0.9, 0.6)
        mix[i0:i1] += _chord(seg_t, roots, amp) * env
    # heartbeat from the storm, quickening into the fall
    def thump(at, f=52, amp=0.5, dec=0.22):
        i = int(at * SR); k = int(dec * SR); e = np.exp(-np.linspace(0, 6, k))
        mix[i:i + k] += amp * np.sin(2 * np.pi * f * np.arange(k) / SR) * e
    bt = B0; step = 0.9
    while bt < D0 + 2.5:
        thump(bt); step = max(0.42, step - 0.05); bt += step
    # riser + boom into the lightning strike
    ri0, ri1 = int((C0 - 0.8) * SR), int((C0 + 0.1) * SR)
    rt = np.arange(ri1 - ri0) / SR
    mix[ri0:ri1] += 0.25 * np.sin(2 * np.pi * (300 + 900 * (rt / max(rt[-1], 1e-3))) * rt) * np.linspace(0, 1, len(rt)) ** 2
    thump(C0 + 0.08, f=44, amp=0.9, dec=0.6)
    thump(D0, f=40, amp=0.8, dec=0.5)
    # gentle plucked arpeggio over the resolve (rescue + payoff)
    def pluck(at, f, amp=0.14, dec=0.5):
        i = int(at * SR); k = int(dec * SR)
        if i + k > n: k = n - i
        e = np.exp(-np.linspace(0, 5, k))
        mix[i:i + k] += amp * (np.sin(2 * np.pi * f * np.arange(k) / SR) + 0.3 * np.sin(4 * np.pi * f * np.arange(k) / SR)) * e
    arp = [C * 4, E * 4, G * 4, C * 8, G * 4, E * 4]
    at = G0
    for i in range(14):
        pluck(at, arp[i % len(arp)]); at += 0.42
    # soft resolve chime at the very end
    pluck(END0 + 0.2, C * 8, 0.18, 1.2); pluck(END0 + 0.2, E * 8, 0.12, 1.2); pluck(END0 + 0.2, G * 8, 0.1, 1.2)

    mix = np.tanh(mix * 1.1)
    mix = (mix / max(1e-3, np.max(np.abs(mix))) * 0.92 * 32767).astype(np.int16)
    with wave.open(out, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(mix.tobytes())


# ================================================================== render / CLI
def render(out):
    wav = out + ".wav"; score(wav)
    n = int(DUR * FPS)
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS),
         "-i", "-", "-i", wav,
         # light STATIC grain (no allf=t) keeps the film look but stays compressible (temporal grain bloats the file)
         "-vf", "noise=alls=4,eq=contrast=1.06:saturation=1.1,scale=out_color_matrix=bt709,format=yuv420p",
         "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-colorspace", "bt709", "-color_primaries", "bt709",
         "-color_trc", "bt709", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k",
         "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for i in range(n):
        ff.stdin.write(np.ascontiguousarray(frame(i / FPS)).tobytes())
        if i % 120 == 0: print("[story] frame %d/%d" % (i, n), flush=True)
    ff.stdin.close(); ff.wait(); os.remove(wav); print("[story] wrote", out)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "render":
        render(sys.argv[2])
    elif cmd == "frame":
        Image.fromarray(frame(float(sys.argv[2]))).save(sys.argv[3])
    elif cmd == "sheet":
        a = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
        b = float(sys.argv[4]) if len(sys.argv) > 4 else DUR - 0.5
        ts = [lerp(a, b, i / 11) for i in range(12)]
        ims = [Image.fromarray(frame(x)).resize((360, 640)) for x in ts]
        sh = Image.new("RGB", (360 * 6, 640 * 2))
        for i, im in enumerate(ims): sh.paste(im, ((i % 6) * 360, (i // 6) * 640))
        sh.save(sys.argv[2]); print("sheet", [round(x, 1) for x in ts])
