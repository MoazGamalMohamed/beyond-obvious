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
import math, os, subprocess, sys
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
SKY_JUNG  = [(0.0, (42, 90, 62)), (0.44, (26, 64, 46)),  (0.8, (14, 34, 27)),    (1.0, (8, 18, 15))]
SKY_RIVER = [(0.0, (46, 96, 98)), (0.5, (30, 66, 70)),   (0.82, (18, 40, 44)),   (1.0, (10, 24, 26))]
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


def creek(c, t):
    """A creek winding up to a vanishing point by the tree line, she on the NEAR (right) bank.
    Water fills the left/foreground as a receding ribbon; the right side is solid dark land with a bright
    wet shoreline — so the character clearly walks ALONG the water on land, never on top of it."""
    vpx, vpy = W * 0.585, 1120                              # vanishing point near the trees
    def wig(y, amp=11): return amp * math.sin(y * 0.01 + t * 0.5)
    # right (near) bank edge = the shoreline, top (far) -> bottom (near)
    right = [(vpx + 10, vpy), (W * 0.50, 1205), (W * 0.45, 1320), (W * 0.42, 1470), (W * 0.40, H + 20)]
    # water polygon: down the far-left edge, across the bottom, up the shoreline
    path = skia.Path(); path.moveTo(vpx - 12, vpy)
    for x, y in [(W * 0.40, 1205), (W * 0.20, 1330), (-60, 1500), (-60, H + 20)]:
        path.lineTo(x + wig(y), y)
    for x, y in reversed(right): path.lineTo(x + wig(y), y)
    path.close()
    sh = skia.GradientShader.MakeLinear([(0, vpy - 20), (0, H)],
            [col((150, 206, 196), 0.95), col((40, 86, 88), 0.96), col((12, 28, 30), 0.98)], [0.0, 0.52, 1.0])
    c.drawPath(path, skia.Paint(AntiAlias=True, Shader=sh))
    c.save(); c.clipPath(path, doAntiAlias=True)            # shimmer + a dusk glint, only on the water
    for i in range(16):
        x = (i * 71 + 15) % W; yy = 1150 + (i * 57 % 780)
        a = 0.12 + 0.10 * (0.5 + 0.5 * math.sin(x * 0.02 + t * 1.3))
        blob(c, x, yy, 24, 90, (214, 240, 232), a, blur=11, add=True)
    for k in range(11):
        yy = vpy + k * 78
        blob(c, lerp(vpx - 20, W * 0.10, k / 10) + wig(yy, 18), yy, 26 + k * 5, 9, (236, 248, 236), 0.38, blur=6, add=True)
    c.restore()
    land = skia.Path(); land.moveTo(vpx + 10, vpy)          # the right bank = solid dark land she walks on
    for x, y in right[1:]: land.lineTo(x + wig(y), y)
    land.lineTo(W + 60, H + 20); land.lineTo(W + 60, vpy); land.close()
    c.drawPath(land, skia.Paint(AntiAlias=True, Color=col((9, 20, 16), 0.99)))
    edge = skia.Path(); edge.moveTo(vpx + 10, vpy)          # bright wet shoreline where land meets water
    for x, y in right[1:]: edge.lineTo(x + wig(y), y)
    c.drawPath(edge, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=5,
               StrokeCap=skia.Paint.kRound_Cap, Color=col((206, 234, 216), 0.5),
               ImageFilter=skia.ImageFilters.Blur(5, 5)))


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


def forest_trees(c, t, pan, rows):
    """Layered tree trunks with atmospheric perspective (far=thin/hazy, near=thick/dark) — a real forest.
    rows: list of (n, ytop, ybot, wmax, color, speed, seed)."""
    for (n, ytop, ybot, wmax, color, spd, seed) in rows:
        rr = np.random.RandomState(seed); xs = rr.uniform(-120, W + 120, n); ws = rr.uniform(wmax * 0.5, wmax, n)
        for i in range(n):
            x = (xs[i] - pan * spd) % (W + 240) - 120; w = ws[i]
            soft_rect(c, x - w / 2, ytop, x + w / 2, ybot, color, 0.95)
            soft_rect(c, x - w / 2, ytop, x - w / 2 + w * 0.26, ybot, lerp3(color, (210, 235, 190), 0.22), 0.5)   # rim light
            for ky in range(int(ytop) + 80, int(ybot), 220):                                                      # branches
                c.drawLine(x, ky, x + (18 + w) * (1 if i % 2 else -1), ky - 90,
                           skia.Paint(AntiAlias=True, StrokeWidth=max(3, w * 0.3), Color=col(color, 0.9), StrokeCap=skia.Paint.kRound_Cap))


def ferns(c, t, basey, n=6, color=(5, 14, 10), seed=9):
    """Foreground undergrowth fans (dark silhouettes) for depth."""
    rr = np.random.RandomState(seed)
    for i in range(n):
        x = rr.uniform(-40, W + 40); s = rr.uniform(0.85, 1.6); sway = 9 * math.sin(t * 0.9 + i)
        for ang in range(-62, 63, 18):
            a = math.radians(ang) + sway * 0.004; L = rr.uniform(130, 240) * s
            p = skia.Path(); p.moveTo(x, basey)
            p.quadTo(x + math.sin(a) * L * 0.5, basey - math.cos(a) * L * 0.62, x + math.sin(a) * L, basey - math.cos(a) * L)
            c.drawPath(p, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=7 * s, StrokeCap=skia.Paint.kRound_Cap, Color=col(color)))


def reeds(c, t, basey, n=12, color=(5, 12, 10), seed=5):
    rr = np.random.RandomState(seed)
    for i in range(n):
        x = rr.uniform(-20, W + 20); h = rr.uniform(130, 330); sway = 18 * math.sin(t * 1.1 + x * 0.012 + i)
        p = skia.Path(); p.moveTo(x, basey); p.quadTo(x + sway * 0.5, basey - h * 0.6, x + sway, basey - h)
        c.drawPath(p, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=rr.uniform(5, 11),
                                 StrokeCap=skia.Paint.kRound_Cap, Color=col(color)))


def mist(c, t, y, color, a, h=120):
    for i in range(3):
        yy = y + i * 46 + 22 * math.sin(t * 0.3 + i)
        soft_rect(c, 0, yy - h, W, yy + h, color, a * (0.5 + 0.3 * math.sin(t * 0.4 + i)), blur=42)


def fireflies(c, t, n, color, y0, y1, seed=1):
    rr = np.random.RandomState(seed); xs = rr.uniform(0, W, n); ys = rr.uniform(y0, y1, n); ph = rr.uniform(0, 7, n)
    for i in range(n):
        x = (xs[i] + 44 * math.sin(t * 0.6 + ph[i])) % W; y = ys[i] + 30 * math.cos(t * 0.5 + ph[i] * 1.7)
        a = 0.25 + 0.75 * (0.5 + 0.5 * math.sin(t * 2.3 + ph[i] * 3))
        glow(c, x, y, 13, color, 0.5 * a); blob(c, x, y, 2.6, 2.6, (255, 255, 230), 0.85 * a, add=True)


# colorful light-leak transition at every scene boundary
BOUNDS = None   # set after the timeline constants below
LEAK = [(255, 210, 150), (150, 212, 255), (255, 180, 120), (180, 232, 200),
        (255, 222, 160), (140, 220, 235), (255, 200, 150), (205, 185, 255)]


def transition(c, t):
    for bi, b in enumerate(BOUNDS):
        d = abs(t - b)
        if d < 0.22:
            k = 1 - d / 0.22; color = LEAK[bi % len(LEAK)]
            cx = lerp(-260, W + 260, (t - (b - 0.22)) / 0.44)
            pt = skia.Paint(AntiAlias=True); pt.setBlendMode(skia.BlendMode.kPlus)
            pt.setShader(skia.GradientShader.MakeLinear([(cx - 340, 0), (cx + 340, 0)],
                         [col(color, 0), col(color, 0.6 * k), col(color, 0)], [0, 0.5, 1]))
            c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), pt)
            c.drawPaint(skia.Paint(Color=col(color, 0.1 * k)))


# ================================================================== the episode (timeline + captions)
# Captions carry NO harakat (voice package gets the diacritics later). ta-marbuta kept.
DUR = 47.0
A0, B0, C0, D0, E0, F0, G0, Hh, END0 = 0.0, 5.0, 9.6, 14.2, 19.2, 24.2, 30.2, 35.6, 41.2
BOUNDS = [B0, C0, D0, E0, F0, G0, Hh, END0]   # scene boundaries (for the transition light-leaks)

# On-screen captions, keyed to the voiced lines (FS-T001), NO harakat. Numbers kept as digits.
SUB_A  = "قصة حقيقية — حصلت فعلاً"
CAP_A  = "بنت عندها ١٧ سنة وقعت من طيارة من فوق السحاب... وعاشت"
CAP_B  = "ليلة الكريسماس ١٩٧١ — طيارة فيها ٩٢ راكب في عاصفة فوق الأمازون"
CAP_C  = "برق ضرب جناح الطيارة، والنار مسكت فيه — والطيارة اتفككت"
CAP_D  = "يوليانه، ١٧ سنة، متربطة في كرسيها — وقعت لتحت ٣ كيلومتر"
CAP_E  = "صحيت لوحدها في نص الغابة... كتفها مكسور"
CAP_E2 = "افتكرت كلام أبوها: امشي جنب المية، هتوصلك للناس"
CAP_F  = "مشيت جنب المية أيام — أكلها خلص وجروحها اتعفنت"
CAP_G  = "بعد ١١ يوم... لقت كوخ خشب، وأصحاب الكوخ انقذوها"
CAP_H  = "من ٩٢ راكب... عاشت واحدة بس... كانت هي"

# Line-driven timeline (used when a voice package is loaded): one caption + one beat per spoken line.
CAPS      = [CAP_A, CAP_B, CAP_C, CAP_D, CAP_E, CAP_E2, CAP_F, CAP_G, CAP_H, None]  # None=endcard draws itself
LINE_BEAT = ["A", "B", "C", "D", "E", "E", "F", "G", "H", "Z"]                      # Z = endcard
FLOOR     = {"A": 4.8, "B": 3.8, "C": 3.9, "D": 4.7, "E": 4.6, "F": 4.3, "G": 4.8, "H": 5.2, "Z": 5.6}
VO        = None            # set by load_vo(): {"path","lst","ldur","n"}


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

    # -------- E she wakes in a real forest, injured, alone
    elif t < F0:
        u = t - E0
        sky(c, SKY_JUNG)
        mist(c, t, 720, (56, 108, 78), 0.22)
        rays(c, W * 0.6, -120, (195, 238, 150), 0.2, t)
        forest_trees(c, t, pan=5 * math.sin(t * 0.1),
                     rows=[(9, 110, 1250, 26, (18, 46, 36), 0.0, 31), (5, 170, 1280, 58, (9, 24, 20), 0.0, 32)])
        glow(c, W * 0.6, 170, 340, (220, 246, 170), 0.32)
        soft_rect(c, 0, 1300, W, H, (6, 14, 11), 0.97)                 # forest floor
        soft_rect(c, 0, 1288, W, 1318, (20, 44, 32), 0.6, blur=10)
        ferns(c, t, 1372, n=6, color=(5, 15, 11), seed=3)
        fireflies(c, t, 16, (255, 212, 120), 680, 1250, seed=4)        # warm forest life + colour
        pose_curl_wrap(c, (CX - 20, 1298), 0.82, t, rise=smooth(seg(u, 2.2, 4.1)))
        ferns(c, t, 1476, n=4, color=(3, 10, 8), seed=7)               # nearest foreground

    # -------- F the long walk ALONG the creek — she follows a winding creek on the near (right) bank
    elif t < G0:
        u = t - F0
        sky(c, SKY_RIVER)
        mist(c, t, 820, (66, 120, 110), 0.18)
        forest_trees(c, t, pan=t * 60,                  # tree line slides by => she is walking
                     rows=[(11, 150, 1130, 24, (16, 44, 38), 0.4, 11), (6, 120, 1150, 44, (9, 24, 20), 0.85, 22)])
        rays(c, W * 0.5, -160, (150, 220, 170), 0.13, t)
        creek(c, t)                                                    # the winding creek + right-bank land + shoreline
        silo(c, lambda cc: pose_walk(cc, (W * 0.66, 1232), 0.62, t, facing=-1, cadence=4.2), rim=AMBER, rim_a=0.5)
        fireflies(c, t, 13, (255, 216, 130), 820, 1120, seed=17)
        reeds(c, t, 1500, n=10, color=(4, 12, 10), seed=23)           # foreground reeds at the near water's edge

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
    # beats of the spoken closing line «تابِعنا، كل يوم قصة حقيقية أغرب من الخيال. وبكرة...»:
    # the follow pill lands on «تابِعنا», the series line on «أغرب من الخيال», the loop on «وبكرة».
    af = smooth(seg(u, 0.2, 0.7))                          # follow nudge FIRST, tied to a reason (top)
    if af > 0.01:
        c.drawRoundRect(skia.Rect.MakeLTRB(CX - 330, 300, CX + 330, 414), 56, 56,
                        skia.Paint(AntiAlias=True, Color=col((214, 70, 64), 0.94 * af)))
        N.text(c, "تابِعنا — كل يوم حكاية جديدة", CX, 358, 46, PAPER, af, wt="ExtraBold", maxw=600)
    N.text(c, "حصل فعلاً", CX, 700, 150, PAPER, smooth(seg(u, 0.9, 1.5)), 0.84 + 0.16 * back(seg(u, 0.9, 1.6)), wt="Black")
    soft_rect(c, CX - 150, 790, CX + 150, 796, GOLD, smooth(seg(u, 1.2, 1.7)))
    N.text(c, "أغرب من الخيال", CX, 884, 74, GOLD, smooth(seg(u, 1.5, 2.1)), wt="ExtraBold")       # closing line (moaz)
    al = smooth(seg(u, 2.4, 2.9))                          # open loop -> tomorrow's story (Harrison Okene)
    if al > 0.01:
        glow(c, CX, 1300, 150, CYANW, 0.25 * al)
        blob(c, CX, 1300, 90, 90, (20, 40, 60), 0.9 * al)         # an air bubble underwater
        blob(c, CX - 18, 1278, 26, 26, CYANW, 0.5 * al, add=True)
        N.text(c, "بكرة: راجل فضل ٣ أيام عايش في مركب تحت البحر", CX, 1480, 46, GOLD, al, wt="Bold", maxw=W * 0.84)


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
    transition(c, t)                              # colorful light-leak at each scene change

    # captions (screen space) — line-driven and synced to the narration when a voice package is loaded
    if VO:
        cap_vo(c, t)
    elif t < B0:     bigcap(c, CAP_A, t, 0.6, B0 - 0.2, sub=SUB_A, y=1120)
    elif t < C0:     caption(c, CAP_B, t, B0 + 0.3, C0 - 0.2)
    elif t < D0:     (caption(c, CAP_C, t, C0 + 0.3, D0 - 0.2), tag(c, "٩٢ راكب وطاقم", t, C0 + 1.9))
    elif t < E0:     caption(c, CAP_D, t, D0 + 0.4, E0 - 0.2)
    elif t < F0:     caption(c, CAP_E, t, E0 + 0.5, F0 - 0.2)
    elif t < G0:     caption(c, CAP_F, t, F0 + 0.4, G0 - 0.2)
    elif t < Hh:     caption(c, CAP_G, t, G0 + 0.5, Hh - 0.2)
    elif t < END0:   caption(c, CAP_H, t, Hh + 2.9, END0 - 0.2, y=1520, px=78)

    return surf.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]


def cap_vo(c, t):
    """Draw each spoken line's caption over its own time window (so captions change with the voice).
    Line 0 is the big hook card; line 8 sits low under the 92->1 grid; line 9 is the endcard (skipped)."""
    lst = VO["lst"]; n = VO["n"]
    for i in range(n - 1):                         # 0..8 (line 9 = endcard, drawn by its scene)
        t0 = 0.0 if i == 0 else lst[i] - 0.1
        t1 = lst[i + 1] - 0.15
        if t < t0 - 0.05 or t > t1 + 0.5: continue
        if i == 0:
            bigcap(c, CAP_A, t, 0.0, t1, sub=SUB_A, y=1120)
        elif i == 8:
            caption(c, CAPS[i], t, t0, t1, y=1520, px=78)
        else:
            caption(c, CAPS[i], t, t0, t1)
            if i == 1: tag(c, "٩٢ راكب وطاقم", t, lst[1] + 0.9)


# ================================================================== score (real licensed cinematic track)
SR = 44100
# Music bed = a REAL, clean, royalty-free cinematic track (no synthesis). "Darkest Child" by Kevin MacLeod
# (incompetech.com), licensed CC BY 4.0 — the same build-and-brood cue viral true-story channels use.
# Swap BED (and BED_START) to re-theme a story. Attribution lives in fisabil/story/CREDITS.md.
BED = "../music/Darkest_Child.mp3"
BED_START = 0.0          # seconds into the track to start the DUR-long excerpt


def load_vo(pkgdir, pre):
    """Load a voice package (per-line wavs FS-<pre>_NN.wav) and drive the WHOLE timeline from it:
    place every spoken line in its own beat window (honoring FLOOR minimums so the animations never
    rush), assemble a narration wav at those exact offsets, and set the module timeline globals. The
    scene, the captions and the music envelope all retime themselves to the narration automatically."""
    import wave
    global VO, DUR, A0, B0, C0, D0, E0, F0, G0, Hh, END0, BOUNDS
    HEAD, GAP, TAIL = 0.5, 0.30, 0.35
    segs = []; sr = SR
    for i in range(len(LINE_BEAT)):
        with wave.open(os.path.join(pkgdir, "%s_%02d.wav" % (pre, i))) as w:
            sr = w.getframerate(); nch = w.getnchannels()
            a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)
        segs.append(a.reshape(-1, 2).mean(axis=1) if nch == 2 else a)
    lst = [0.0] * len(segs); ldur = [len(a) / sr for a in segs]
    bstart = {}; cur = HEAD; bs = 0.0
    for b in ["A", "B", "C", "D", "E", "F", "G", "H", "Z"]:
        bstart[b] = bs; cur = max(cur, bs)
        for j, i in enumerate([k for k in range(len(LINE_BEAT)) if LINE_BEAT[k] == b]):
            if j: cur += GAP
            lst[i] = cur; cur += ldur[i]
        bs = max(cur + TAIL, bs + FLOOR[b]); cur = bs
    DUR = bs
    A0, B0, C0, D0 = bstart["A"], bstart["B"], bstart["C"], bstart["D"]
    E0, F0, G0, Hh, END0 = bstart["E"], bstart["F"], bstart["G"], bstart["H"], bstart["Z"]
    BOUNDS = [B0, C0, D0, E0, F0, G0, Hh, END0]
    buf = np.zeros(int(DUR * sr) + sr, dtype=np.float32)
    for i, a in enumerate(segs):
        s = int(lst[i] * sr); buf[s:s + len(a)] += a
    buf = np.clip(buf / (float(np.max(np.abs(buf))) or 1.0) * 0.97, -1, 1)
    narr = os.path.join(pkgdir, "_narration_built.wav")
    with wave.open(narr, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((buf * 32767).astype(np.int16).tobytes())
    VO = {"path": narr, "lst": lst, "ldur": ldur, "n": len(segs)}
    print("[story] voice loaded: %d lines, DUR=%.2fs" % (len(segs), DUR))
    return VO


def score(out):
    """Write the music bed: a DUR-long excerpt of the real licensed track BED, mono, shaped by a
    story-beat VOLUME ENVELOPE so the cue breathes with the film — present at the hook, pulls back for
    the setup, SWELLS at the strike and the fall, DROPS low and intimate for the lonely forest/creek,
    lifts for the rescue, PEAKS on the 92->1 reveal, then settles under the endcard. No synthesis (a
    mastered recording never reads as 'noise'); render() loudness-normalizes afterward and LRA=11 keeps
    the swells. When the voice package lands, sidechain-duck this under the narration too."""
    import wave
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), BED)
    tmp = out + ".raw.wav"
    fo = max(0.0, DUR - 2.7)                    # start the 2.7 s tail fade so it lands on the endcard
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-ss", "%.3f" % BED_START, "-t", "%.3f" % DUR, "-i", src,
         "-af", "afade=t=in:st=0:d=0.9,afade=t=out:st=%.2f:d=2.7" % fo,
         "-ar", str(SR), "-ac", "1", tmp], check=True)
    with wave.open(tmp) as w:
        sr = w.getframerate()
        data = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)
    tt = np.arange(len(data)) / sr
    # (time -> gain) breakpoints keyed to the scene boundaries; np.interp ramps smoothly between them
    xs = [0.0,  B0,   C0 - 0.6, C0,  D0,  D0 + 1.6, E0,   F0 + 2, G0 - 0.6, G0,   Hh,   Hh + 3, END0, DUR]
    ys = [0.82, 0.66, 0.80,     1.0, 1.0, 0.90,     0.44, 0.44,   0.60,     0.80, 0.95, 1.0,    0.70, 0.60]
    data = np.clip(data * np.interp(tt, xs, ys), -32768, 32767).astype(np.int16)
    with wave.open(out, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(data.tobytes())
    os.remove(tmp)


# ================================================================== render / CLI
VF = "noise=alls=4,eq=contrast=1.07:saturation=1.2,scale=out_color_matrix=bt709,format=yuv420p"


def render(out, pkgdir=None, pre=None):
    """Render the film. With a voice package (pkgdir, pre) the timeline retimes to the narration and the
    music is sidechain-ducked under the voice; without one it renders the silent picture-and-music cut."""
    if pkgdir: load_vo(pkgdir, pre)
    music = out + ".music.wav"; score(music)
    n = int(DUR * FPS)
    head = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
            "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-"]
    tail = ["-c:v", "libx264", "-preset", "medium", "-crf", "20",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out]
    if VO:   # video + music (ducked under the voice) + narration
        fc = ("[0:v]" + VF + "[v];"
              "[2:a]apad,atrim=0:%.3f,volume=1.1,asplit=2[vo1][vo2];" % DUR +
              "[1:a][vo1]sidechaincompress=threshold=0.05:ratio=6:attack=25:release=350[duck];"
              "[duck][vo2]amix=inputs=2:normalize=0:dropout_transition=0,"
              "loudnorm=I=-16:TP=-1.5:LRA=11[a]")
        cmd = head + ["-i", music, "-i", VO["path"], "-filter_complex", fc, "-map", "[v]", "-map", "[a]"] + tail
    else:    # video + music only
        cmd = head + ["-i", music, "-vf", VF, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                      "-map", "0:v", "-map", "1:a"] + tail
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(n):
        ff.stdin.write(np.ascontiguousarray(frame(i / FPS)).tobytes())
        if i % 120 == 0: print("[story] frame %d/%d" % (i, n), flush=True)
    ff.stdin.close(); ff.wait(); os.remove(music); print("[story] wrote", out)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "render":                       # render OUT [PKGDIR PRE]
        render(*sys.argv[2:5]) if len(sys.argv) > 4 else render(sys.argv[2])
    else:
        if len(sys.argv) > 4 and cmd in ("frame", "sheet") and os.path.isdir(sys.argv[-2]):
            load_vo(sys.argv[-2], sys.argv[-1]); del sys.argv[-2:]
        if cmd == "frame":
            Image.fromarray(frame(float(sys.argv[2]))).save(sys.argv[3])
        elif cmd == "sheet":
            a = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
            b = float(sys.argv[4]) if len(sys.argv) > 4 else DUR - 0.5
            ts = [lerp(a, b, i / 11) for i in range(12)]
            ims = [Image.fromarray(frame(x)).resize((360, 640)) for x in ts]
            sh = Image.new("RGB", (360 * 6, 640 * 2))
            for i, im in enumerate(ims): sh.paste(im, ((i % 6) * 360, (i // 6) * 640))
            sh.save(sys.argv[2]); print("sheet", [round(x, 1) for x in ts])
