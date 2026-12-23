# -*- coding: utf-8 -*-
"""Physics of Danger, January film 2: "the wave pulled you out to sea" (the rip current). 16:9, neon faceless style.

Same engine as film 1 (neon_j01.py): one shot per narration line, cuts on word times. Until the voice package
(FS-F9003_*.wav + json) exists the timing is estimated from the script, so the film is complete without the voice:

    python fisabil/cine/neon_j02.py sheet  -      OUT.png [first last]     # '-' = script timing (no voice yet)
    python fisabil/cine/neon_j02.py render -      OUT.mp4                  # pictures + captions + music
    python fisabil/cine/neon_j02.py render VO_DIR OUT.mp4                  # final: with the voice, retimed by itself
"""
import math, os, sys
import numpy as np
import skia

import neon as N
import neon_film as F
import neon_j01 as K
from neon import (stroke, fill, circle, line, glow_blob, text, character, clamp, seg, smooth, eout, ein, back, lerp,
                  col, ar_num, xmark, check, WHITE, YEL, CYAN, RED, GREEN, ORANGE, DIM)
from neon_film import W, H, G, CX, cam, cap, big, sky, SAND
from neon_j01 import water, bubbles, splash, arrow, ring, tx, wt, carat
from rig import figure, point, LEG

HERE = os.path.dirname(os.path.abspath(__file__))
PRE = "FS-F9003"; SCRIPT = os.path.join(HERE, "films", "J02_rip_current.md")
SECTION = {4, 8, 16, 21, 24, 29, 33, 37, 39, 41}
SEA = 640          # water line in the side views
RW = 130           # half-width of the rip channel in the top view
SHORE = 900        # shoreline (y) in the top view


# ------------------------------------------------------------------ set pieces
def beach_side(c, t, shore=420.0, a=1.0, tower=True, umb=True):
    """Side view: sand rising to the left of x=shore, sea to the right."""
    p = skia.Path(); p.moveTo(shore - 2400, SEA - 130); p.lineTo(shore - 260, SEA - 60); p.quadTo(shore, SEA - 10, shore + 520, SEA + 260)
    p.lineTo(shore + 520, H + 600); p.lineTo(shore - 2400, H + 600); p.close()
    fill(c, p, (44, 37, 26), a)
    stroke(c, line((shore - 2400, SEA - 130), (shore - 260, SEA - 60), (shore + 40, SEA + 2)), SAND, 6, 0.9 * a, glow=0.7)
    if umb:
        ux = shore - 330
        stroke(c, line((ux, SEA - 76), (ux, SEA - 270)), WHITE, 5, a, glow=0.4)
        u = skia.Path(); u.addArc(skia.Rect.MakeLTRB(ux - 110, SEA - 350, ux + 110, SEA - 190), 180, 180); u.close()
        stroke(c, u, ORANGE, 6, a)
    if tower:
        x = shore - 640
        for dx in (-50, 50): stroke(c, line((x + dx, SEA - 100), (x + dx * 0.6, SEA - 290)), WHITE, 5, a, glow=0.4)
        b = skia.Path(); b.addRect(skia.Rect.MakeLTRB(x - 60, SEA - 380, x + 60, SEA - 290)); stroke(c, b, WHITE, 6, a)
        stroke(c, line((x, SEA - 380), (x, SEA - 470)), WHITE, 4, a, glow=0.3)
        fl = skia.Path(); fl.moveTo(x, SEA - 470); fl.lineTo(x + 70, SEA - 450 + 6 * math.sin(t * 6)); fl.lineTo(x, SEA - 430); fl.close()
        fill(c, fl, RED, 0.8 * a); stroke(c, fl, RED, 4, a)

def swimmer_side(c, x, t, a=1.0, look=-0.9, fear=0.0, stroke_=0.0, arm_up=False, s=0.95, rise=70, arm_out=34, arm_hi=118):
    """Upright in the water (posable rig); the head centre sits `rise` (x scale) above the surface.
    stroke_ > 0 = arms windmilling towards where he looks; arm_up = waving for help."""
    f = -1 if look < 0 else 1
    hip = (x, SEA - rise * s + 193 * s + 6 * math.sin(t * 2.6))
    sh = point(hip, s, f, 0, 6, -92); hands = (None, None)
    if arm_up: hands = (None, (sh[0] + (arm_out + 18 * math.sin(t * 9)) * s * f, sh[1] - arm_hi * s))
    elif stroke_ > 0:
        ph = t * 9 * stroke_; R_ = 84 * s
        hands = tuple((sh[0] + f * R_ * math.cos(ph + k * math.pi), sh[1] - R_ * math.sin(ph + k * math.pi)) for k in (1, 0))
    figure(c, hip, s, t, a, facing=f, gaze=look, fear=fear, hands=hands, arm_len=62 if arm_up else 48, feet=(None, None) if rise > 150 else ((x - 10 * s, hip[1] + 56 * s), (x + 14 * s, hip[1] + 50 * s)))

def floater(c, x, t, a=1.0, s=0.9):
    """Lying on the back on the surface, arms and legs spread, face to the sky."""
    y = SEA + 10 + 5 * math.sin(t * 2.2)
    figure(c, (x + 40 * s, y), s, t, a, facing=1, lean=-90, gaze=0.0, arm_len=50, leg_len=36,
           feet=((x + 150 * s, y + 10 * s), (x + 146 * s, y + 2 * s)), hands=((x - 70 * s, y + 26 * s), (x - 40 * s, y + 34 * s)))

def walker(c, x, y, t, s=1.0, a=1.0, walk=0.0, **kw):
    kw.setdefault("arm_len", 52)
    feet = kw.pop("feet", (None, None))
    if walk > 0:
        ph = t * 7.0
        feet = ((x + 22 * s * math.sin(ph) * walk, y - 10 * s * max(0, math.cos(ph)) * walk),
                (x - 22 * s * math.sin(ph) * walk, y - 10 * s * max(0, -math.cos(ph)) * walk))
    figure(c, (x, y - LEG * s), s, t, a, feet=feet, **kw)

def wavy(x0, x1, y, t, amp=7, k=0.02, sp=3.0):
    p = skia.Path()
    for j, xx in enumerate(range(int(x0), int(x1) + 24, 24)):
        yy = y + amp * math.sin(xx * k + t * sp)
        if j == 0: p.moveTo(xx, yy)
        else: p.lineTo(xx, yy)
    return p

def top(c, t, rip=1.0, waves=1.0, feed=0.0, a=1.0, river=0.0, edge=0.0, head=1.0, pile=0.0, flow=1.0, cx=CX):
    """The beach from above: sand at the bottom, sea above, waves rolling in, the rip channel running out to sea."""
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, -400), (0, SHORE)], [skia.Color(6, 22, 52), skia.Color(14, 58, 92)])))
    sand = skia.Path(); sand.moveTo(-900, SHORE)
    for xx in range(-900, W + 930, 30): sand.lineTo(xx, SHORE + 10 * math.sin(xx * 0.012 + t * 1.3))
    sand.lineTo(W + 900, H + 500); sand.lineTo(-900, H + 500); sand.close(); fill(c, sand, (52, 44, 30), a)
    stroke(c, wavy(-900, W + 900, SHORE, t, 10, 0.012, 1.3), SAND, 6, 0.9 * a, glow=0.7)
    if pile > 0:                                                   # water piling up against the beach
        c.drawRect(skia.Rect.MakeLTRB(-900, SHORE - 90 * pile, W + 900, SHORE), skia.Paint(Color=col(CYAN, 0.26 * pile * a)))
    if rip > 0:
        if river > 0:
            c.drawRect(skia.Rect.MakeLTRB(cx - RW, -500, cx + RW, SHORE - 6), skia.Paint(
                Color=col(CYAN, 0.16 * river * rip * a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22)))
        else:
            c.drawRect(skia.Rect.MakeLTRB(cx - RW, -500, cx + RW, SHORE - 6), skia.Paint(
                Color=skia.Color(4, 14, 34, int(120 * rip * a)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 26)))
    if waves > 0:
        for k in range(5):
            yy = 180 + ((t * 70 + k * 150) % 750); al = waves * a * math.sin(clamp((yy - 180) / 750) * math.pi) ** 0.5
            for x0, x1 in (((-900, cx - RW - 30), (cx + RW + 30, W + 900)) if rip > 0.5 else ((-900, W + 900),)):
                stroke(c, wavy(x0, x1, yy, t + k, 9, 0.016, 2.0), WHITE, 6, 0.85 * al, glow=0.9)
    if rip > 0 and flow > 0:
        for dx in (-78, -26, 26, 78):
            stroke(c, line((cx + dx, SHORE - 30), (cx + dx, 150)), CYAN, 7, 0.9 * rip * flow * a, glow=1.2, dash=(44, 70), phase=t * 330 + dx)
        if head > 0:                                               # the current spreads out and dies past the breakers
            for k in range(7):
                an = math.radians(-160 + k * 23.3); ph = (t * 0.7 + k * 0.13) % 1.0
                x0, y0 = cx + 60 * math.cos(an), 150 + 40 * math.sin(an)
                stroke(c, line((x0 + 200 * ph * math.cos(an), y0 + 200 * ph * math.sin(an)),
                               (x0 + (200 * ph + 50) * math.cos(an), y0 + (200 * ph + 50) * math.sin(an))), CYAN, 6, 0.8 * rip * head * (1 - ph) * a, glow=1.0)
    if feed > 0:
        for sg in (-1, 1):
            for k in range(3):
                ph = (t * 0.8 + k / 3) % 1.0; xx = cx + sg * (760 - 560 * ph)
                arrow(c, xx, SHORE - 42, xx - sg * 90, SHORE - 42, CYAN, 7, feed * math.sin(ph * math.pi) * a)
    if edge > 0:
        for sg in (-1, 1): stroke(c, line((cx + sg * RW, SHORE - 20), (cx + sg * RW, 120)), YEL, 6, edge * a, glow=1.2, dash=(26, 18), phase=-t * 40)

def swim_top(c, x, y, ang, t, a=1.0, s=1.0, stroke_=1.0, color=WHITE):
    """Swimmer from above; ang = heading in degrees (0 = up the screen = out to sea, 180 = toward the beach)."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    body = skia.Path(); body.addOval(skia.Rect.MakeLTRB(-20, 8, 20, 92)); fill(c, body, color, 0.9 * a)
    glow_blob(c, 0, 20, 120, color, 0.25 * a)
    ph = t * 8 * stroke_
    for sg in (-1, 1):
        r = 0.5 + 0.5 * math.sin(ph + (0 if sg > 0 else math.pi)) if stroke_ > 0 else 0.3
        stroke(c, line((sg * 16, 22), (sg * (40 + 16 * (1 - r)), 22 - 64 * r)), color, 11, a, glow=0.3, core=False)
        stroke(c, line((sg * 9, 88), (sg * 12, 120 + 8 * math.sin(ph * 2 + sg))), color, 9, a, glow=0.2, core=False)
    c.drawCircle(0, 0, 25, skia.Paint(AntiAlias=True, Color=col(color, a)))
    c.restore()

def battery(c, x, y, lv, a=1.0, w=260, h=110):
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x - w / 2, y - h / 2, x + w / 2, y + h / 2), 16, 16); stroke(c, b, WHITE, 7, a)
    stroke(c, line((x + w / 2 + 14, y - 22), (x + w / 2 + 14, y + 22)), WHITE, 10, a)
    cc = GREEN if lv > 0.5 else (YEL if lv > 0.25 else RED)
    if lv > 0.02:
        f = skia.Path(); f.addRoundRect(skia.Rect.MakeLTRB(x - w / 2 + 14, y - h / 2 + 14, x - w / 2 + 14 + (w - 28) * clamp(lv), y + h / 2 - 14), 8, 8)
        fill(c, f, cc, 0.75 * a); stroke(c, f, cc, 3, a, glow=1.0)

def buoy(c, x, y, r, t, a=1.0):
    stroke(c, circle(x, y, r), ORANGE, r * 0.42, a, glow=0.9)
    for k in range(4):
        an = t * 3 + k * math.pi / 2
        stroke(c, line((x + (r - r * 0.2) * math.cos(an), y + (r - r * 0.2) * math.sin(an)), (x + (r + r * 0.2) * math.cos(an), y + (r + r * 0.2) * math.sin(an))), WHITE, r * 0.2, a, glow=0)

def seaview(c, t, gap=1.0, red=0.0, a=1.0):
    """Standing on the beach looking out: rows of breaking waves, and one calm dark gap where nothing breaks."""
    sky(c, t, 0.8)
    hz = 400
    c.drawRect(skia.Rect.MakeLTRB(-400, hz, W + 400, 860), skia.Paint(Shader=skia.GradientShader.MakeLinear(
        [(0, hz), (0, 860)], [skia.Color(8, 30, 62), skia.Color(16, 62, 96)])))
    stroke(c, line((-400, hz), (W + 400, hz)), CYAN, 3, 0.6 * a, glow=0.6)
    g = skia.Path(); g.moveTo(CX - 60, hz); g.lineTo(CX + 60, hz); g.lineTo(CX + 210, 860); g.lineTo(CX - 210, 860); g.close()
    if gap > 0:
        c.drawPath(g, skia.Paint(AntiAlias=True, Color=skia.Color(3, 10, 28, int(165 * gap * a)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 12)))
    for k in range(5):
        ph = ((t * 0.16 + k / 5) % 1.0); yy = hz + 30 + 430 * ph ** 1.6; hw = 60 + 150 * (yy - hz) / 460
        al = a * math.sin(ph * math.pi) ** 0.6
        for x0, x1 in (((-400, CX - hw - 20), (CX + hw + 20, W + 400)) if gap > 0.5 else ((-400, W + 400),)):
            stroke(c, wavy(x0, x1, yy, t + k, 4 + 9 * ph, 0.02, 2.4), WHITE, 3 + 7 * ph, 0.9 * al, glow=1.0)
    if red > 0:
        stroke(c, g, RED, 6, red * a, glow=1.3)
        for k in range(3):
            ph = (t * 0.7 + k / 3) % 1.0
            arrow(c, CX, 820 - 330 * ph, CX, 760 - 330 * ph, RED, 7 - 3 * ph, red * math.sin(ph * math.pi) * a, head=18 - 8 * ph)
    sand = skia.Path(); sand.moveTo(-400, 860); sand.quadTo(CX, 835, W + 400, 860); sand.lineTo(W + 400, H + 300); sand.lineTo(-400, H + 300); sand.close()
    fill(c, sand, (52, 44, 30), a); stroke(c, line((-400, 860), (CX, 847), (W + 400, 860)), SAND, 6, 0.9 * a, glow=0.7)

def pole_scene(c, t, a=1.0):
    """Teaser for film 3: a fallen pole, its wire lying across the car."""
    stroke(c, line((-200, G), (W + 200, G)), DIM, 4, 0.7 * a, glow=0.3, core=False)
    carat(c, CX + 120, G, t, fear=0.8, look=-0.8, a=a)
    stroke(c, line((260, G), (520, G - 560)), WHITE, 12, a); stroke(c, line((440, G - 520), (600, G - 500)), WHITE, 8, a)
    w = skia.Path(); w.moveTo(590, G - 500); w.cubicTo(760, G - 300, 900, G - 400, CX + 60, G - 350); w.cubicTo(CX + 300, G - 330, CX + 520, G - 200, CX + 620, G - 6)
    stroke(c, w, RED, 6, a, glow=1.4); stroke(c, w, YEL, 5, 0.9 * a, glow=1.0, dash=(10, 120), phase=-t * 400)


# ------------------------------------------------------------------ the shots, one per narration line
def shot(c, i, u, d, t):
    T = K.T
    def C(s, t0=0.0, t1=None, color=WHITE, px=92, y=112): cap(c, s, u, t0, (d - 0.22) if t1 is None else t1, color, px, y)
    def out(a=1.0): return a * (1 - seg(u, d - 0.25, d - 0.05))
    def side(shore, wl_amp=9.0, stars=1.0, **kw): sky(c, t, stars); beach_side(c, t, shore, **kw)
    c.save()
    # ---------------- 0 calm sea, water to your waist   1 suddenly the shore is moving away
    if i in (0, 1):
        k = smooth(seg(u, 0.1, d)) if i == 1 else 0.0
        sx = lerp(900, 1180, k); shore = lerp(520, -900, ein(k) * 0.5 + 0.5 * k)
        cam(c, lerp(1.25, 1.12, seg(u, 0, d)) if i == 0 else lerp(1.5, 1.05, eout(k)), sx - 150 + 240 * (i == 0) * 0 , SEA - 110, t=t)
        side(shore)
        swimmer_side(c, sx, t, look=-0.9, fear=0.8 * k, rise=lerp(195, 70, k))
        water(c, SEA, t, amp=6 + 8 * k)
        if i == 1:
            for j in range(3):
                ph = (t * 1.1 + j / 3) % 1.0
                arrow(c, sx - 260 + 300 * ph, SEA + 120 + j * 46, sx - 150 + 300 * ph, SEA + 120 + j * 46, CYAN, 7, math.sin(ph * math.pi) * k)
    # ---------------- 2 you are not swimming out, the sea is pulling you
    elif i == 2:
        cam(c, lerp(1.25, 1.05, eout(seg(u, 0, 1.2))), CX, lerp(640, 520, seg(u, 0, d)), t=t)
        top(c, t); swim_top(c, CX + 10 * math.sin(t * 3), lerp(760, 380, smooth(seg(u, 0, d))), 180, t, stroke_=0.0)
    # ---------------- 3 the first thing you do... drowns you
    elif i == 3:
        wa = wt(3, "هي", 2.0)
        if u < wa:
            cam(c, lerp(2.2, 2.6, seg(u, 0, wa)), CX, SEA - 70, t=t)
            sky(c, t, 0.6); swimmer_side(c, CX, t, look=-0.6 + 0.5 * math.sin(t * 4), fear=0.5 + 0.5 * seg(u, 0, wa)); water(c, SEA, t, amp=12)
        else:
            v = u - wa
            cam(c, lerp(1.2, 1.05, eout(seg(v, 0, 0.5))), CX, 540, shake=12 * max(0, 1 - v / 0.4), t=t)
            top(c, t, a=0.8); swim_top(c, CX, 640, 180, t, stroke_=1.4, color=RED)
    # ---------------- 4 you swim for the shore with all you have
    elif i == 4:
        cam(c, lerp(1.35, 1.5, seg(u, 0, d)), CX - 60, SEA - 60, shake=3, t=t)
        side(-1500, tower=False, umb=False)
        swimmer_side(c, CX + 30 * math.sin(t * 2.2), t, look=-0.9, fear=0.6, stroke_=1.6); water(c, SEA, t, amp=13)
        for j in range(4):
            ph = (t * 1.3 + j / 4) % 1.0
            arrow(c, CX - 480 + 520 * ph, SEA + 110 + j * 44, CX - 360 + 520 * ph, SEA + 110 + j * 44, CYAN, 7, math.sin(ph * math.pi))
    # ---------------- 5 one minute, two, three
    elif i == 5:
        cam(c, lerp(1.5, 1.62, seg(u, 0, d)), CX - 330, 470, t=t)
        top(c, t); swim_top(c, CX, 470 + 14 * math.sin(t * 2.3), 180, t, stroke_=lerp(1.5, 0.9, seg(u, 0, d)))
    # ---------------- 6 and the shore is still far
    elif i == 6:
        cam(c, lerp(1.0, 1.08, seg(u, 0, d)), CX, SEA - 120, t=t)
        side(300)
        swimmer_side(c, 1500, t, look=-0.9, fear=0.8, stroke_=0.8, s=0.8); water(c, SEA, t, amp=11)
        stroke(c, line((120, SEA - 190), (1400, SEA - 190)), YEL, 4, 0.9, glow=0.8, dash=(22, 18), phase=-t * 40)
        for xx in (120, 1400): stroke(c, line((xx, SEA - 215), (xx, SEA - 165)), YEL, 4, 0.9)
    # ---------------- 7 you are not weak: you are swimming against a river
    elif i == 7:
        cam(c, lerp(1.1, 1.3, smooth(seg(u, 0, d))), CX, 500, t=t)
        top(c, t, river=smooth(seg(u, 0.3, 1.0))); swim_top(c, CX, 520 + 10 * math.sin(t * 2.3), 180, t, stroke_=1.2)
    # ---------------- 8 waves bring a lot of water in   9 it has to go back   10 easiest way, all at once
    elif i in (8, 9, 10):
        cam(c, lerp(1.0, 1.08, seg(u, 0, d)) if i != 10 else lerp(1.1, 1.3, smooth(seg(u, 0, d))), CX, 560 if i != 10 else 520, t=t)
        top(c, t, rip=0.0 if i < 10 else smooth(seg(u, 0.5, 1.2)), pile=eout(seg(u, 0, d)) if i == 8 else (1.0 if i == 9 else 1 - seg(u, 0.6, 1.6)),
            feed=0.0 if i == 8 else (smooth(seg(u, 0.2, 0.8)) if i == 9 else 1.0), head=0.0, flow=1.0)
        if i == 8:
            for j in range(6):
                ph = (t * 0.8 + j / 6) % 1.0; xx = 200 + j * 300
                arrow(c, xx, 330 + 380 * ph, xx, 420 + 380 * ph, WHITE, 7, math.sin(ph * math.pi) * 0.9)
    # ---------------- 11 its name: the rip current   12 a small river from the beach out to sea
    elif i in (11, 12):
        cam(c, lerp(1.3, 1.2, seg(u, 0, d)) if i == 11 else lerp(1.05, 0.92, smooth(seg(u, 0, d))), CX, 520 if i == 11 else 470, t=t)
        top(c, t, river=1.0, feed=0.6)
    # ---------------- 13 up to 2.5 m/s
    elif i == 13:
        cam(c, lerp(1.5, 1.7, seg(u, 0, d)), CX + 330, 520, t=t)
        top(c, t, river=1.0)
        for j in range(5):
            ph = (t * 1.5 + j / 5) % 1.0
            stroke(c, line((CX - 100 + j * 50, 860 - 700 * ph), (CX - 100 + j * 50, 800 - 700 * ph)), WHITE, 5, math.sin(ph * math.pi), glow=1.0)
    # ---------------- 14 faster than the world champion   15 nobody can beat it
    elif i in (14, 15):
        sky(c, t, 0.0)
        cam(c, lerp(1.0, 1.06, seg(u, 0, d)), CX, 540, t=t)
        k = seg(u, 0.2, d - 0.3) if i == 14 else 1.0
        for j, (yy, sp, cc) in enumerate(((540, 2.0, WHITE), (800, 2.5, CYAN))):
            stroke(c, line((180, yy + 70), (1320, yy + 70)), DIM, 4, 0.6, glow=0.2, core=False)
            L = 1000 * k * sp / 2.5
            stroke(c, line((200, yy), (200 + L, yy)), cc, 16, 1.0, glow=1.1)
            if j == 0: swim_top(c, 240 + L, yy, 90, t, stroke_=1.6)
            else: arrow(c, 200 + L - 30, yy, 200 + L + 40, yy, CYAN, 16, 1.0, head=34)
        if i == 15: xmark(c, 240 + 800, 540, 80, seg(u, 0.15, 0.45), 1.0, w=16)
    # ---------------- 16 many think it drags you under   17 wrong   18 it drags you away, not down
    elif i in (16, 17, 18):
        sx = CX - 200 + (220 * smooth(seg(u, 0.2, d)) if i == 18 else 0)
        cam(c, lerp(1.3, 1.42, seg(u, 0, d)), CX, SEA + 40, shake=10 * (i == 17) * max(0, 1 - u / 0.3), t=t)
        sky(c, t, 0.5); swimmer_side(c, sx, t, look=0.5, fear=0.6); water(c, SEA, t, amp=10)
        if i < 18:
            arrow(c, sx, SEA + 150, sx, SEA + 150 + 250 * eout(seg(u, 0.2, 0.7) if i == 16 else 1.0), RED, 12, 1.0, head=34)
            if i == 17: xmark(c, sx, SEA + 280, 110, seg(u, 0.05, 0.35), 1.0, w=20)
        else:
            wb = wt(18, "مش", 1.6)
            arrow(c, sx + 110, SEA + 70, sx + 110 + 420 * eout(seg(u, 0.1, 0.6)), SEA + 70, GREEN, 12, 1.0, head=34)
            if u > wb:
                arrow(c, sx, SEA + 150, sx, SEA + 330, RED, 9, 0.8, head=26); xmark(c, sx, SEA + 250, 70, seg(u, wb, wb + 0.3), 1.0, w=14)
    # ---------------- 19 what drowns people is tiredness   20 they swim against it until nothing is left
    elif i == 19:
        cam(c, lerp(1.9, 2.2, seg(u, 0, d)), CX - 230, SEA - 90, t=t)
        sky(c, t, 0.4); swimmer_side(c, CX - 400, t, look=0.4, fear=0.4, stroke_=0.5); water(c, SEA, t, amp=10)
    elif i == 20:
        k = seg(u, 0, d)
        cam(c, lerp(1.4, 1.2, k), CX - 200, 480, t=t)
        top(c, t, a=1 - 0.45 * k); swim_top(c, CX, 440 - 160 * k, 180, t, stroke_=lerp(1.4, 0.15, k), a=1 - 0.5 * k)
    # ---------------- 21 it has a weak point   22 it is narrow, under 25 m   23 the exit is on your right or left
    elif i in (21, 22, 23):
        cam(c, (lerp(1.2, 1.45, smooth(seg(u, 0, d))) if i == 21 else 1.45 + 0.05 * seg(u, 0, d)), CX, 500, t=t)
        top(c, t, river=0.7, edge=1.0 if i > 21 else smooth(seg(u, 0.3, 0.8)))
        swim_top(c, CX, 520 + 8 * math.sin(t * 2), 180 if i < 23 else 180, t, stroke_=0.3)
        if i == 22:
            k = eout(seg(u, 0.3, 0.8))
            arrow(c, CX, 330, CX - RW * k, 330, YEL, 7); arrow(c, CX, 330, CX + RW * k, 330, YEL, 7)
        if i == 23:
            k = eout(seg(u, 0.3, 0.8)); pu = 12 * math.sin(t * 7)
            for sg in (-1, 1): arrow(c, CX + sg * 50, 520, CX + sg * (50 + 300 * k + pu), 520, GREEN, 12, 1.0, head=32)
    # ---------------- 24 one: do not swim against it
    elif i == 24:
        cam(c, lerp(1.3, 1.4, seg(u, 0, d)), CX, 560, t=t)
        top(c, t, river=0.7); swim_top(c, CX, 470, 180, t, stroke_=0.3)
        arrow(c, CX, 600, CX, 800, RED, 12, 1.0, head=32); xmark(c, CX, 700, 90, seg(u, 0.4, 0.7), 1.0, w=18)
    # ---------------- 25 two: calm down and float
    elif i == 25:
        cam(c, lerp(1.6, 1.8, seg(u, 0, d)), CX - 40, SEA - 30, t=t)
        sky(c, t, 0.9); floater(c, CX, t); water(c, SEA, t, amp=6, fa=0.16)
    # ---------------- 26 three: swim sideways   27 a few metres and the pull stops   28 four: back to shore at an angle
    elif i in (26, 27, 28):
        k26 = smooth(seg(u, 0.3, d)) if i == 26 else 1.0
        k27 = smooth(seg(u, 0.0, d - 0.3)) if i == 27 else (1.0 if i == 28 else 0.0)
        k28 = smooth(seg(u, 0.2, d)) if i == 28 else 0.0
        x = CX + 105 * k26 + 215 * k27 + 150 * k28; y = 470 - 30 * k26 * (1 - k27) + 360 * k28
        cam(c, 1.4 if i < 28 else lerp(1.35, 1.15, k28), CX + 150 + 80 * k28, 500 + 90 * k28, t=t)
        top(c, t, river=0.7, edge=0.7)
        tr = skia.Path(); tr.moveTo(CX, 470); tr.lineTo(min(x, CX + 320), 470 if i < 28 else 470)
        if i == 28: tr.lineTo(x, y)
        stroke(c, tr, GREEN, 7, 0.9, glow=1.2, dash=(22, 16))
        swim_top(c, x, y, 90 if i < 28 else lerp(90, 160, seg(k28, 0, 0.25)), t, stroke_=1.2 if (i != 27 or k27 < 1) else 0.3)
        if i == 27: stroke(c, circle(x, y + 30, 90 + 10 * math.sin(t * 6)), GREEN, 6, seg(u, d - 1.2, d - 0.8), glow=1.3)
    # ---------------- 29 what if you cannot swim?
    elif i == 29:
        cam(c, lerp(2.0, 2.3, seg(u, 0, d)), CX + 160, SEA - 80, t=t)
        sky(c, t, 0.5); swimmer_side(c, CX, t, look=0.6 * math.sin(t * 5), fear=0.9); water(c, SEA, t, amp=12)
    # ---------------- 30 lie flat and float
    elif i == 30:
        cam(c, lerp(1.25, 1.4, seg(u, 0, d)), CX, SEA - 40, t=t)
        sky(c, t, 0.9); floater(c, CX + 60 * seg(u, 0, d), t); water(c, SEA, t, amp=7, fa=0.16)
    # ---------------- 31 the current dies by itself past the breakers
    elif i == 31:
        k = smooth(seg(u, 0, d))
        cam(c, lerp(1.25, 1.1, k), CX, lerp(420, 330, k), t=t)
        top(c, t, river=0.6, head=1.0, flow=1 - 0.3 * k)
        swim_top(c, CX + 30 * k, lerp(520, 130, k), 180, t, stroke_=0.0)
    # ---------------- 32 raise your hand and call
    elif i == 32:
        cam(c, lerp(1.3, 1.15, eout(seg(u, 0, d))), CX - 200, SEA - 130, t=t)
        side(-420, umb=False)
        swimmer_side(c, CX + 250, t, look=-0.9, fear=0.3, arm_up=True); water(c, SEA, t, amp=9)
        for j in range(3):
            ph = (t * 1.4 + j / 3) % 1.0; r = 120 + 240 * ph
            arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(CX + 250 - r, SEA - 250 - r, CX + 250 + r, SEA - 250 + r), 160, 50)
            stroke(c, arc, YEL, 6, 1 - ph, glow=1.0)
    # ---------------- 33 before you go in, watch the sea for a minute
    elif i == 33:
        cam(c, lerp(1.3, 1.45, seg(u, 0, d)), 560, SEA - 190, t=t)
        side(900, tower=False)
        hip = (440, SEA - 74 - LEG)
        walker(c, 440, SEA - 74, t, facing=1, gaze=1, hands=(None, point(hip, 1.0, 1, 0, 34, -196)))   # shading his eyes, watching the sea
        water(c, SEA, t, amp=8)
    # ---------------- 34 a patch where waves do not break is not a safe patch   35 it is the current   36 dark and calm, white around it
    elif i in (34, 35, 36):
        cam(c, lerp(1.0, 1.12, seg(u, 0, d)) if i == 34 else (lerp(1.25, 1.4, seg(u, 0, d)) if i == 35 else lerp(1.1, 1.0, seg(u, 0, d))), CX, 560 if i != 35 else 600, t=t)
        wb = wt(34, "مش", 2.6) if i == 34 else 0.0
        seaview(c, t, red=(seg(u, wb, wb + 0.3) if i == 34 else 1.0))
        if i == 34 and u < wb: stroke(c, circle(CX, 640, 150 + 8 * math.sin(t * 7)), YEL, 6, seg(u, 0.6, 0.9), glow=1.2, dash=(24, 16), phase=t * 50)
    # ---------------- 37 if you see someone caught, do not go in after them
    elif i == 37:
        cam(c, lerp(1.15, 1.25, seg(u, 0, d)), CX - 150, SEA - 130, t=t)
        side(700, tower=False)
        wk = smooth(seg(u, 0.1 * d, 0.5 * d)); px = 520 + 120 * wk
        walker(c, px, SEA - 50 - 10 * wk, t, facing=1, gaze=1, fear=0.6, walk=1.0 * (wk < 1), hands=(None, (px + 100, SEA - 210)))
        swimmer_side(c, 1500, t, look=-0.9, fear=0.9, arm_up=True, s=0.7); water(c, SEA, t, amp=10)
        xmark(c, px + 230, SEA - 120, 80, seg(u, 0.5 * d, 0.7 * d), 1.0, w=16)
    # ---------------- 38 throw anything that floats, call the lifeguard
    elif i == 38:
        k = seg(u, 0.3, 1.3)
        cam(c, lerp(1.2, 1.1, k), CX - 100, SEA - 150, t=t)
        side(700)
        bx = lerp(630, 1380, k); by = lerp(SEA - 290, SEA - 6, k) - 300 * math.sin(k * math.pi)
        wind = smooth(seg(u, 0.0, 0.3)) * (k <= 0)          # winds back, then throws
        hd = (lerp(630, 560, wind), lerp(SEA - 290, SEA - 260, wind)) if k <= 0 else (lerp(630, 700, seg(k, 0, 0.2)), lerp(SEA - 290, SEA - 230, seg(k, 0, 0.2)))
        if k <= 0: bx, by = hd
        walker(c, 560, SEA - 46, t, facing=1, gaze=1, arm_len=64, hands=((600, SEA - 190), hd))
        swimmer_side(c, 1470, t, look=-0.9, fear=0.5 * (1 - k), arm_up=k < 1, s=0.75)
        buoy(c, bx, by, 46, t); water(c, SEA, t, amp=9)
    # ---------------- 39 not against it: sideways   40 the sea is stronger, you are smarter
    elif i == 39:
        wb = wt(39, "عوم", 1.4)
        cam(c, lerp(1.3, 1.4, seg(u, 0, d)), CX + 60, 540, t=t)
        top(c, t, river=0.7, edge=0.6); swim_top(c, CX, 470, 180 if u < wb else 90, t, stroke_=0.4)
        arrow(c, CX, 600, CX, 790, RED, 12, 1 - seg(u, wb, wb + 0.2), head=32); xmark(c, CX, 690, 80, seg(u, 0.3, 0.6), 1 - seg(u, wb, wb + 0.2), w=18)
        if u >= wb: arrow(c, CX + 60, 500, CX + 60 + 330 * eout(seg(u, wb, wb + 0.5)), 500, GREEN, 13, 1.0, head=34)
    elif i == 40:
        k = smooth(seg(u, 0, d))
        cam(c, lerp(1.35, 1.2, k), 620, SEA - 170, t=t)
        side(900, tower=False); glow_blob(c, 600, SEA - 200, 420, GREEN, 0.12)
        px = lerp(980, 560, k); walker(c, px, lerp(SEA + 60, SEA - 62, seg(k, 0, 0.7)), t, facing=-1, gaze=-1, walk=1.0 * (k < 1)); water(c, SEA, t, amp=8)
    # ---------------- 41 brand + open loop (next: the fallen power line)
    else:
        wa = wt(41, "المرة", 1.5)
        if u < wa:
            cam(c, lerp(1.1, 1.0, eout(seg(u, 0, 0.8))), CX, 540, t=t); sky(c, t)
            N.bolt(c, CX + 840, 180, CX + 800, 840, eout(seg(u, 0.05, 0.3)), 1.0, seed=5)
        else:
            v = u - wa
            cam(c, lerp(1.25, 1.08, eout(seg(v, 0, 1.4))), CX, G - 260, shake=4 * (math.sin(t * 9) > 0.9), t=t); sky(c, t, 0.6); pole_scene(c, t)
    c.restore()

    # ================= words on screen =================
    A = ar_num
    if i == 0: C("البحر هادي… والمية لحد وسطك", -1.0)
    elif i == 1: C("وفجأة… الشط بيبعد عنك", 0.0, color=YEL, px=100)
    elif i == 2: C("البحر هو اللي بيسحبك", wt(2, "البحر", 1.3), color=CYAN, px=100); C("انت مش بتعوم لجوه", 0.0, wt(2, "البحر", 1.3) - 0.12)
    elif i == 3:
        wa = wt(3, "هي", 2.0)
        C("أول حاجة هتعملها…", 0.0, wa - 0.15)
        if u >= wa: k = seg(u, wa, wa + 0.25); big(c, "هي اللي هتغرقك", 250, 170, RED, out(k), k)
    elif i == 4: C("هتعوم ناحية الشط بكل قوتك", 0.0)
    elif i == 5:
        ws = [wt(5, "دقيقة", 0.1), wt(5, "اتنين", 0.9), wt(5, "تلاتة", 1.7)]; n = sum(u >= w for w in ws)
        if n:
            k = seg(u, ws[n - 1], ws[n - 1] + 0.22)
            tx(c, A(n), 520, 440, 380, YEL, out(), k, maxw=500); tx(c, "دقيقة" if n == 1 else "دقايق", 520, 690, 110, WHITE, out(), 1, maxw=500)
        ring(c, 520, 180, 70, (u / d), "", YEL, 1.0)
    elif i == 6:
        C("والشط لسه بعيد", 0.0, color=RED, px=104)
    elif i == 7:
        wb = wt(7, "بتعوم", 1.2)
        C("انت مش ضعيف", 0.0, wb - 0.12); C("انت بتعوم ضد نهر", wb, color=CYAN, px=104)
    elif i == 8: C("الموج بيجيب مية كتير على الشط", 0.0)
    elif i == 9: C("والمية دي لازم ترجع", 0.0, color=CYAN)
    elif i == 10: C("بتدور على أسهل طريق… وترجع مرة واحدة", 0.0, color=CYAN, px=84)
    elif i == 11:
        wa = wt(11, "التيار", 1.3)
        C("الطريق ده اسمه…", 0.0, wa - 0.12)
        if u >= wa: k = seg(u, wa, wa + 0.25); tx(c, "التيار الساحب", CX, 250, 210, YEL, out(k), k, maxw=1500)
    elif i == 12: C("نهر صغير… من الشط لجوه البحر", 0.0, color=CYAN)
    elif i == 13:
        wa = wt(13, "لمترين", 1.6)
        C("سرعته ممكن توصل…", 0.0, wa - 0.1)
        if u >= wa:
            k = seg(u, wa, wa + 0.25); v = lerp(0, 2.5, eout(seg(u, wa, wa + 0.7)))
            s_ = A(int(v)) + "." + A(int(round((v - int(v)) * 10)) % 10)
            tx(c, s_, 1330, 430, 330, YEL, out(k), k, maxw=700); tx(c, "متر في الثانية", 1330, 660, 100, WHITE, out(seg(u, wa + 0.4, wa + 0.6)), 1, maxw=700)
    elif i in (14, 15):
        tx(c, "بطل العالم في العوم", 1630, 515, 60, WHITE, out(), 1, maxw=520); tx(c, "٢ متر في الثانية", 1630, 590, 50, DIM, out(), 1, maxw=520)
        tx(c, "التيار الساحب", 1630, 775, 66, CYAN, out(), 1, maxw=520); tx(c, "٢.٥ متر في الثانية", 1630, 850, 50, CYAN, out(), 1, maxw=520)
        if i == 14: C("أسرع من بطل العالم", 0.0, color=YEL, px=100)
        else: C("مفيش إنسان يقدر يكسبه", 0.0, color=RED, px=100)
    elif i == 16: C("«التيار بيشدك لتحت»", 0.6, color=YEL)
    elif i == 17: C("ده غلط", 0.0, color=RED, px=130)
    elif i == 18:
        wb = wt(18, "مش", 1.6)
        C("بيشدك لبعيد", 0.0, wb - 0.1, color=GREEN, px=104); C("مش لتحت", wb, color=RED, px=104)
    elif i == 19:
        wa = wt(19, "التعب", 2.4)
        C("اللي بيغرق الناس حاجة تانية", 0.0, wa - 0.12)
        battery(c, 1420, 470, 1 - 0.85 * seg(u, 0.2, d), out())
        if u >= wa: k = seg(u, wa, wa + 0.25); tx(c, "التعب", 1420, 680, 200, RED, out(k), k, maxw=700)
    elif i == 20:
        C("بيعوموا ضده لحد ما قوتهم تخلص", 0.0)
        battery(c, 1500, 480, 0.22 * (1 - seg(u, 0, d - 0.4)), out())
    elif i == 21: C("التيار ده عنده نقطة ضعف", 0.0, color=YEL)
    elif i == 22:
        wa = wt(22, "أقل", 1.2)
        C("هو رفيع", 0.0, wa - 0.1)
        if u >= wa: k = seg(u, wa, wa + 0.25); tx(c, "أقل من ٢٥ متر", CX, 205, 130, YEL, out(k), k, maxw=1200)
    elif i == 23: C("باب الخروج… يمينك أو شمالك", 0.0, color=GREEN, px=96)
    elif i == 24: tx(c, "١", 1700, 250, 260, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("ما تعومش ضده", 0.3, color=RED, px=110)
    elif i == 25:
        tx(c, "٢", 1700, 250, 260, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300)
        wb = wt(25, "وخليك", 1.0); C("اهدا", 0.3, wb - 0.1, px=120); C("خليك عايم على وش المية", wb, color=CYAN, px=96)
    elif i == 26:
        tx(c, "٣", 1700, 250, 260, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300)
        wb = wt(26, "والشط", 1.4); C("عوم بالجنب", 0.3, wb - 0.1, color=GREEN, px=116); C("الشط جنبك… مش قدامك", wb, px=96)
    elif i == 27:
        C("كام متر بس… والشد يقف", 0.0, color=GREEN); check(c, 1560, 300, 70, seg(u, d - 1.0, d - 0.6), w=16)
    elif i == 28: tx(c, "٤", 1700, 250, 260, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("دلوقتي ارجع الشط… بالجنب شوية", 0.3, color=GREEN, px=90)
    elif i == 29:
        C("طب لو مش قادر تعوم؟", 0.0, color=RED); k = seg(u, 0.4, 0.7); tx(c, "؟", 1500, 520, 330, RED, out(k), k, maxw=400)
    elif i == 30: C("افرد جسمك… وسيبه يعوم", 0.0, color=CYAN, px=100)
    elif i == 31: C("التيار هيضعف لوحده بعد الموج", 0.0)
    elif i == 32: C("ارفع إيدك… ونادي", 0.0, color=YEL, px=104)
    elif i == 33:
        C("قبل ما تنزل… بص على البحر دقيقة", 0.0); ring(c, 1500, 560, 150, seg(u, 0, d), "دقيقة", YEL, out(), px=70)
    elif i == 34:
        wb = wt(34, "مش", 2.6)
        C("حتة الموج مش بيتكسر فيها؟", 0.0, wb - 0.12, color=YEL, px=88); C("دي مش حتة أمان", wb, color=RED, px=104)
    elif i == 35: k = seg(u, 0.15, 0.4); tx(c, "ده التيار نفسه", CX, 190, 150, RED, out(k), k, maxw=1400)
    elif i == 36:
        wb = wt(36, "وحواليها", 1.6)
        tx(c, "مية غامقة وهادية", CX, 250, 96, CYAN, out(seg(u, 0.1, 0.3)), seg(u, 0.1, 0.4), maxw=900)
        for xx in (330, 1590): tx(c, "موج أبيض", xx, 560, 76, WHITE, out(seg(u, wb, wb + 0.2)), seg(u, wb, wb + 0.3), maxw=500)
    elif i == 37: C("ما تنزلش وراه", wt(37, "ما", 1.8), color=RED, px=110); C("لو شفت حد التيار ساحبه…", 0.0, wt(37, "ما", 1.8) - 0.12)
    elif i == 38:
        wb = wt(38, "ونادي", 1.9); C("ارميله أي حاجة بتعوم", 0.0, wb - 0.1, color=GREEN); C("ونادي المنقذ", wb, color=YEL, px=104)
    elif i == 39:
        wb = wt(39, "عوم", 1.4); C("ما تعومش ضده", 0.0, wb - 0.1, color=RED, px=110); C("عوم بالجنب", wb, color=GREEN, px=120)
    elif i == 40:
        wb = wt(40, "بس", 1.3); C("البحر أقوى منك", 0.0, wb - 0.1); C("بس انت أذكى منه", wb, color=GREEN, px=110)
    else:
        wa = wt(41, "المرة", 1.5)
        if u < wa:
            k = seg(u, 0.05, 0.35); K.endcard(c, u, len(K.T) - 1, 470, 1 - seg(u, wa - 0.2, wa - 0.02))
        else:
            wq = wt(41, "ليه", 3.6)
            C("المرة الجاية: سلك كهربا وقع على عربيتك", wa, d - 0.2, px=80)
            C("ليه أول خطوة برّه ممكن تموتك؟", wq, d + 9, color=YEL, px=92, y=215)
            tx(c, "فيلم جديد كل أسبوع", CX, 1045, 52, DIM, seg(u, wq + 0.6, wq + 0.9), 1)


def cfg():
    T = K.T; E2, F1, A1, C2, D2 = K.E2, K.F1, K.A1, K.C2, K.D2
    return dict(roots=[A1, A1, F1, D2 / 2, E2 / 2, C2, D2 / 2, F1, E2 / 2, C2, A1], clock=(1, 3, 6), quiet=(T[19], T[21]),
                bright=[(T[24], T[29]), (T[39], K.END)], open_hit=T[1] - K.CUT,
                hits=(T[3] + wt(3, "هي", 2.0), T[6], T[15], T[17], T[35]), chimes=(T[24], T[25], T[26], T[28]),
                risers=((T[2], T[3] + wt(3, "هي", 2.0)), (T[10], T[11] + wt(11, "التيار", 1.3)), (T[34], T[35])))


if __name__ == "__main__":
    K.cli(sys.argv, shot, cfg, PRE, SCRIPT, SECTION, tag="j02")
