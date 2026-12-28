# -*- coding: utf-8 -*-
"""Physics of Danger, January film 1: "your car fell into the water" (16:9, neon faceless style).

Pictures + score only. The narration comes from the sound thread's package (one wav per line, word times, final
text) and is never changed here. Every shot is keyed to the start of its line (and to word times inside a line),
so a re-voiced package moves the pictures by itself.

    python fisabil/cine/neon_j01.py render VO_DIR OUT.mp4     # VO_DIR = .../voice_J01_gate (FS-F9002_*.wav + json)
    python fisabil/cine/neon_j01.py sheet  VO_DIR OUT.png [first_line last_line]
    python fisabil/cine/neon_j01.py frame  VO_DIR T OUT.png
"""
import json, math, os, subprocess, sys, wave
import numpy as np
import skia
from PIL import Image

import neon as N
import neon_film as F
from neon import (stroke, fill, circle, line, glow_blob, text, character, clamp, seg, smooth, eout, ein, back, lerp,
                  col, ar_num, xmark, check, WHITE, YEL, CYAN, RED, GREEN, ORANGE, DIM)
from neon_film import W, H, FPS, G, CX, cam, cap, big, sky
import rig

CS = N.CS
PRE = "FS-F9002"
CUT = 0.15                                  # a shot starts this long before its line
SECTION = {3, 7, 12, 17, 20, 25, 30, 33, 36}
LINES, WORDS, T, END = [], [], [], 0.0
HAVE_VO = False


def _script_lines(path):
    import re
    out = []
    for ln in open(path, encoding="utf-8"):
        m = re.match(r"^(\d+)\. (.+)$", ln.strip())
        if m: out.append(m.group(2))
    return out

def load(vo, pre=None, script=None, section=None):
    """Timing from the voice package when it exists; otherwise estimated from the script alone (same shots, same
    captions), so the pictures are finished before the voice arrives and only move when it does."""
    global LINES, WORDS, T, END, PRE, SECTION, HAVE_VO
    if pre: PRE = pre
    if section is not None: SECTION = set(section)
    lj = os.path.join(vo, PRE + "_lines.json") if vo else ""
    HAVE_VO = bool(vo) and os.path.exists(lj)
    if HAVE_VO:
        LINES = json.load(open(lj, encoding="utf-8"))
        WORDS = json.load(open(os.path.join(vo, PRE + "_words.json"), encoding="utf-8"))
    else:
        LINES, WORDS = [], []
        for i, tx_ in enumerate(_script_lines(script)):
            ws = tx_.split(); d = 0.31 * len(ws) + 0.22 * sum(tx_.count(ch) for ch in "…،.:؟") + 0.3
            LINES.append({"i": i, "text": tx_, "dur": round(d, 2)})
            tot = sum(len(w) + 2 for w in ws); acc = 0.0; row = []
            for w in ws:
                dd = (d - 0.2) * (len(w) + 2) / tot; row.append([w, round(acc, 3), round(acc + dd, 3)]); acc += dd
            WORDS.append(row)
    T = []; t = 0.25
    for i, l in enumerate(LINES):
        if i in SECTION: t += 0.27
        T.append(t); t += float(l["dur"]) + 0.28
    END = t + 1.6


def _bare(x): return "".join(ch for ch in x if not ("\u064b" <= ch <= "\u0652"))

def wt(i, key, default):
    """Time (seconds into shot i) at which the word containing `key` starts."""
    try:
        for w in WORDS[i]:
            if key in _bare(w[0]): return float(w[1]) + CUT
    except Exception: pass
    return default


# ------------------------------------------------------------------ set pieces
def carat(c, x, y, t, rot=0.0, s=1.0, inner=0.0, **kw):
    """The neon car with its wheels resting at (x, y), rotated/scaled. inner 0..1 = water inside the cabin."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.translate(0, -G)
    N.car(c, 0, t, **kw)
    if inner > 0:
        c.save(); c.translate(0, G); c.scale(CS, CS); c.clipPath(N.CAR, True)
        yy = lerp(-58, -305, inner) + 3 * math.sin(t * 5)
        c.drawRect(skia.Rect.MakeLTRB(-340, yy, 340, 20), skia.Paint(Color=col(CYAN, 0.30)))
        stroke(c, line((-340, yy), (340, yy)), CYAN, 4, 1.0, glow=1.0)
        c.restore()
    c.restore()


def wave_y(x, y, t, amp): return y + amp * math.sin(x * 0.011 + t * 2.1) + amp * 0.5 * math.sin(x * 0.023 - t * 3.0)

def water(c, y, t, a=1.0, amp=9.0, x0=-700, x1=W + 700, fa=0.22, bottom=H + 900):
    p = skia.Path(); p.moveTo(x0, bottom); s = skia.Path()
    for k, xx in enumerate(range(int(x0), int(x1) + 30, 30)):
        yy = wave_y(xx, y, t, amp); p.lineTo(xx, yy)
        if k == 0: s.moveTo(xx, yy)
        else: s.lineTo(xx, yy)
    p.lineTo(x1, bottom); p.close()
    c.drawPath(p, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(
        [(0, y), (0, y + 800)], [col(CYAN, fa * a), col((8, 36, 84), 0.62 * a)])))
    stroke(c, s, CYAN, 5, a, glow=1.1)

_BR = np.random.default_rng(3).random((40, 4))
def bubbles(c, x, y, t, n=9, rise=260, spread=46, a=1.0, sp=0.8):
    for k in range(n):
        q = _BR[k]; ph = (t * sp * (0.6 + 0.8 * q[0]) + q[1]) % 1.0
        bx = x + (q[2] - 0.5) * 2 * spread + 12 * math.sin(t * 4 + k); by = y - rise * ph
        stroke(c, circle(bx, by, 5 + 10 * q[3]), CYAN, 3, a * (1 - ph) * 0.9, glow=0.6, core=False)

def splash(c, x, y, k, a=1.0):
    if k <= 0 or k >= 1: return
    for j in range(16):
        ang = math.radians(200 + j * 9.4); v = 520 + 260 * _BR[j][0]
        px = x + math.cos(ang) * v * k; py = y + math.sin(ang) * v * k + 900 * k * k
        c.drawCircle(px, py, 9 * (1 - k) + 2, skia.Paint(AntiAlias=True, Color=col(CYAN, a * (1 - k))))

def arrow(c, x0, y0, x1, y1, color, w=7, a=1.0, head=20):
    if a <= 0.003: return
    ang = math.atan2(y1 - y0, x1 - x0)
    stroke(c, line((x0, y0), (x1, y1)), color, w, a, glow=0.9)
    stroke(c, line((x1 - head * math.cos(ang - 0.55), y1 - head * math.sin(ang - 0.55)), (x1, y1),
                   (x1 - head * math.cos(ang + 0.55), y1 - head * math.sin(ang + 0.55))), color, w, a, glow=0.9)

def ring(c, x, y, r, frac, label, color=YEL, a=1.0, px=None):
    stroke(c, circle(x, y, r), DIM, 6, 0.4 * a, glow=0.2, core=False)
    arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), -90, 359.9 * clamp(frac))
    stroke(c, arc, color, 11, a, glow=1.2)
    for k in range(12):
        an = k * math.pi / 6
        stroke(c, line((x + (r - 22) * math.cos(an), y + (r - 22) * math.sin(an)),
                       (x + (r - 10) * math.cos(an), y + (r - 10) * math.sin(an))), DIM, 3, 0.6 * a, glow=0, core=False)
    if label: text(c, label, x, y + 6, px or r * 0.8, color, a, maxw=r * 1.5)

def tx(c, s, x, y, px, color=WHITE, a=1.0, k=1.0, maxw=W * 0.8):
    text(c, s, x, y, px, color, a, 0.75 + 0.25 * back(k), maxw=maxw)

# --- cross-section of the car seen from the front: the view that shows the water pushing on the doors
def xwall(y): return 270 if y > G - 250 else 270 - (G - 250 - y) * 70 / 170.0

def xsec_path(cx):
    p = skia.Path(); p.moveTo(cx - 270, G - 70); p.lineTo(cx - 270, G - 250); p.lineTo(cx - 204, G - 410)
    p.quadTo(cx - 198, G - 424, cx - 180, G - 424); p.lineTo(cx + 180, G - 424); p.quadTo(cx + 198, G - 424, cx + 204, G - 410)
    p.lineTo(cx + 270, G - 250); p.lineTo(cx + 270, G - 70); p.close(); return p

def xsec(c, cx, t, out_y, in_y=None, a=1.0, fear=0.0, arrows=0.0, inner=0.0, push=None, wall=WHITE, look=-0.6,
         door_out=0.0, man=True):
    water(c, out_y, t, a)
    body = xsec_path(cx)
    for sg in (-1, 1):
        ty = skia.Path(); ty.addRoundRect(skia.Rect.MakeLTRB(cx + sg * 222 - 34, G - 100, cx + sg * 222 + 34, G), 16, 16)
        fill(c, ty, (14, 15, 20), a); stroke(c, ty, WHITE, 5, 0.8 * a)
    fill(c, body, (13, 14, 19), a)
    c.save(); c.clipPath(body, True)
    stroke(c, line((cx - 150, G - 76), (cx - 150, G - 300)), DIM, 10, 0.5 * a, glow=0.2, core=False)   # seat back
    if man:
        character(c, cx - 70, G - 20, 0.86, t, a, look=look, fear=fear, legs=False, blink_seed=0.4, arm=push)
    if in_y is not None: water(c, in_y, t, a, amp=4, x0=cx - 320, x1=cx + 320, fa=0.30)
    c.restore()
    stroke(c, body, WHITE, 7, a)
    for sg in (-1, 1):                                                   # the doors (below the belt line)
        dx = sg * (270 + 46 * door_out)
        stroke(c, line((cx + dx, G - 250), (cx + dx, G - 70)), wall, 11, a, glow=1.2)
        stroke(c, line((cx + sg * 270, G - 250), (cx + sg * 250, G - 250)), WHITE, 4, 0.7 * a, glow=0.3)
    if arrows > 0:
        for j in range(7):
            y = G - 86 - j * 50; dep = y - out_y
            if dep < 12: continue
            L = min(300, dep * 0.85) * arrows; pu = 9 * math.sin(t * 7 - j * 0.8)
            for sg in (-1, 1):
                wx = cx + sg * xwall(y)
                arrow(c, wx + sg * (L + 30 + pu), y, wx + sg * (16 + pu * 0.4), y, CYAN, 7, a * arrows)
    if inner > 0 and in_y is not None:
        for j in range(7):
            y = G - 86 - j * 50; dep = y - in_y
            if dep < 12: continue
            L = min(190, dep * 0.6) * inner; pu = 7 * math.sin(t * 7 - j * 0.8)
            for sg in (-1, 1):
                wx = cx + sg * xwall(y)
                arrow(c, wx - sg * (L + 26 + pu), y, wx - sg * (16 + pu * 0.4), y, ORANGE, 6, a * inner, head=16)

def cube(c, x, y, s, t, a=1.0):
    ox, oy = 0.42 * s, -0.28 * s
    f = skia.Path(); f.addRect(skia.Rect.MakeLTRB(x - s / 2, y - s, x + s / 2, y))
    top = skia.Path(); top.moveTo(x - s / 2, y - s); top.lineTo(x - s / 2 + ox, y - s + oy); top.lineTo(x + s / 2 + ox, y - s + oy)
    top.lineTo(x + s / 2, y - s); top.close()
    side = skia.Path(); side.moveTo(x + s / 2, y - s); side.lineTo(x + s / 2 + ox, y - s + oy); side.lineTo(x + s / 2 + ox, y + oy)
    side.lineTo(x + s / 2, y); side.close()
    for p, al in ((f, 0.26), (top, 0.16), (side, 0.34)): fill(c, p, CYAN, al * a)
    c.save(); c.clipPath(f, True)
    for k in range(3):
        yy = y - s * (0.25 + 0.25 * k) + 5 * math.sin(t * 3 + k)
        stroke(c, line((x - s / 2, yy), (x - s / 6, yy + 8 * math.sin(t * 4 + k)), (x + s / 6, yy - 8 * math.sin(t * 4 + k)),
                       (x + s / 2, yy)), CYAN, 3, 0.5 * a, glow=0.4, core=False)
    c.restore()
    for p in (f, top, side): stroke(c, p, CYAN, 6, a)

def buckle(c, cx, cy, k, t, a=1.0, s=1.0):
    """Seat-belt buckle close-up. k 0 = latched, 1 = released (tongue flies out)."""
    c.save(); c.translate(cx, cy); c.scale(s, s)
    off = 300 * eout(k)
    stroke(c, line((-150 - off, -38), (-900, -300)), YEL, 9, a, glow=0.6); stroke(c, line((-150 - off, 38), (-900, -200)), YEL, 9, a, glow=0.6)
    tg = skia.Path(); tg.addRoundRect(skia.Rect.MakeLTRB(-160 - off, -56, 70 - off, 56), 14, 14)
    fill(c, tg, (22, 24, 30), a); stroke(c, tg, CYAN, 7, a)
    hole = skia.Path(); hole.addRoundRect(skia.Rect.MakeLTRB(-10 - off, -24, 44 - off, 24), 8, 8); stroke(c, hole, CYAN, 5, a, glow=0.5)
    bx = skia.Path(); bx.addRoundRect(skia.Rect.MakeLTRB(40, -100, 330, 100), 26, 26)
    fill(c, bx, (16, 17, 22), a); stroke(c, bx, WHITE, 8, a)
    bt = skia.Path(); bt.addRoundRect(skia.Rect.MakeLTRB(150, -52 + 10 * (k > 0), 290, 52 + 10 * (k > 0)), 16, 16)
    fill(c, bt, RED, (0.55 + 0.45 * (k > 0)) * a); stroke(c, bt, RED, 6, a, glow=1.0 + (k > 0))
    stroke(c, line((330, 0), (900, 260)), WHITE, 9, 0.7 * a, glow=0.4)
    c.restore()

def bigwin(c, cx, cy, s, fn, a=1.0, color=WHITE, glass=0.12):
    """The side window drawn large. fn(c) draws in the window's own coordinates (clipped to the glass)."""
    c.save(); c.translate(cx, cy); c.scale(s, s); c.translate(22, 239)
    c.save(); c.clipPath(N.WIN, True)
    c.drawPaint(skia.Paint(Color=col(CYAN, glass * a)))
    if fn: fn(c)
    c.restore()
    stroke(c, N.WIN, color, 7 / s * 1.6, a)
    c.restore()

_CR = np.random.default_rng(21).random((24, 8))
def cracks(c, ox, oy, k, R, n=13, w=2.0, a=1.0, a0=0.0, a1=360.0, web=True, color=WHITE):
    if k <= 0: return
    pts = []
    for j in range(n):
        ang = math.radians(a0 + (a1 - a0) * (j + 0.5 * _CR[j][0]) / n); p = skia.Path(); p.moveTo(ox, oy); row = [(ox, oy)]
        for m in range(1, 6):
            r = R * m / 5 * (0.75 + 0.5 * _CR[j][m]); aa = ang + (_CR[j][m + 1] - 0.5) * 0.35
            row.append((ox + r * math.cos(aa), oy + r * math.sin(aa))); p.lineTo(*row[-1])
        stroke(c, p, color, w, a, glow=0.8, trim=(0, k)); pts.append(row)
    if web:
        for m in (1, 2, 3):
            if k < m / 4: break
            p = skia.Path()
            for j, row in enumerate(pts):
                if j == 0: p.moveTo(*row[m])
                else: p.lineTo(*row[m])
            stroke(c, p, color, w * 0.7, 0.7 * a, glow=0.4, core=False)

def phone(c, x, y, s, t, a=1.0, ringing=0.0):
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x - 95 * s, y - 180 * s, x + 95 * s, y + 180 * s), 26 * s, 26 * s)
    fill(c, b, (16, 17, 22), a); glow_blob(c, x, y, 260 * s, CYAN, 0.25 * a); stroke(c, b, WHITE, 7, a)
    sc = skia.Path(); sc.addRoundRect(skia.Rect.MakeLTRB(x - 78 * s, y - 150 * s, x + 78 * s, y + 130 * s), 10 * s, 10 * s)
    fill(c, sc, CYAN, 0.16 * a); stroke(c, sc, CYAN, 3, 0.7 * a, glow=0.5)
    stroke(c, circle(x, y + 70 * s, 30 * s), GREEN, 6, a, glow=1.0)
    for k in range(3): c.drawCircle(x + (k - 1) * 34 * s, y - 60 * s, 8 * s, skia.Paint(AntiAlias=True, Color=col(WHITE, a * (0.35 + 0.65 * ((int(t * 5) % 3) == k)))))
    if ringing > 0:
        for sg in (-1, 1):
            for k in range(3):
                ph = (t * 1.6 + k / 3) % 1.0; r = (130 + 150 * ph) * s
                arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), -40 if sg > 0 else 140, 80)
                stroke(c, arc, CYAN, 6, ringing * (1 - ph) * a, glow=1.0)

def hammer(c, x, y, k, a=1.0, ang=-40):
    """A small glass hammer whose tip lands on (x, y); k = swing (0 back, 1 on the glass)."""
    c.save(); c.translate(x, y); c.rotate(ang - 50 * (1 - k))
    stroke(c, line((0, -6), (0, -40)), ORANGE, 12, a, glow=1.0)
    stroke(c, line((-34, -40), (34, -40)), ORANGE, 14, a, glow=1.0)
    stroke(c, line((34, -40), (210, -40)), WHITE, 9, a, glow=0.5)
    c.restore()

def icon_out(c, x, y, s, t, a=1.0):
    wn = skia.Path(); wn.addRoundRect(skia.Rect.MakeLTRB(x - 90 * s, y - 40 * s, x + 90 * s, y + 80 * s), 14 * s, 14 * s)
    stroke(c, wn, WHITE, 6, a)
    character(c, x, y + 96 * s - 26 * s * (0.5 + 0.5 * math.sin(t * 5)), 0.5 * s, t, a, legs=False)
    arrow(c, x + 130 * s, y + 60 * s, x + 130 * s, y - 70 * s, GREEN, 8, a)


# ------------------------------------------------------------------ the shots, one per narration line
WL = 700          # water line of the floating car (side views)
def side(c, t, x=CX, y=820, rot=5.0, wl=WL, amp=9.0, stars=1.0, **kw):
    sky(c, t, stars); carat(c, x, y + 10 * math.sin(t * 2.2), t, rot + 1.5 * math.sin(t * 1.6), **kw); water(c, wl, t, amp=amp)

def HEAD(x, y): return (x + 56, y - 274)

def shot(c, i, u, d, t):
    nxt = t - u + d
    def C(s, t0=0.0, t1=None, color=WHITE, px=92, y=112): cap(c, s, u, t0, (d - 0.22) if t1 is None else t1, color, px, y)
    c.save()
    # ---------------- 0 cold open
    if i == 0:
        k = seg(u, 0, 0.62); im = seg(u, 0.62, 1.0)
        cam(c, lerp(1.16, 1.0, eout(seg(u, 0, 0.9))), CX + 40, lerp(330, 560, eout(seg(u, 0, 0.9))), shake=18 * (u > 0.6) * max(0, 1 - (u - 0.62) / 0.5), t=t)
        sky(c, t)
        q = skia.Path(); q.moveTo(-300, 400); q.lineTo(470, 400); q.lineTo(470, H + 300); q.lineTo(-300, H + 300); q.close()
        fill(c, q, (17, 18, 24)); stroke(c, line((-300, 400), (470, 400), (470, H + 300)), DIM, 6, 0.9, glow=0.5)
        for xx in range(40, 470, 140): stroke(c, line((xx, 400), (xx, 330), (xx + 140, 330)), DIM, 5, 0.8, glow=0.3)   # broken rail
        stroke(c, line((470, 330), (540, 300)), RED, 6, 0.9, glow=1.0)
        if k < 1: carat(c, lerp(640, 1060, k), lerp(430, 860, k * k), t, rot=lerp(14, 40, k), fear=1.0, spin=t * 9)
        else: carat(c, 1060, 860 + 12 * math.sin(t * 2.4) - 40 * eout(im), t, rot=lerp(40, 10, eout(seg(u, 0.62, 1.5))) + 2 * math.sin(t * 1.7), fear=1.0)
        water(c, WL, t, amp=9 + 26 * (u > 0.6) * max(0, 1 - (u - 0.62) / 0.9))
        splash(c, 1100, WL, seg(u, 0.62, 1.35))
    # ---------------- 1 one minute
    elif i == 1:
        x, y = CX - 240, 830; hx, hy = HEAD(x, y)
        cam(c, lerp(1.75, 1.95, seg(u, 0, d)), hx + 190, hy + 10, t=t)
        side(c, t, x, y, 4, fear=0.7, look=math.sin(t * 5))
    # ---------------- 2 the first thing your brain says... kills you
    elif i == 2:
        wa = wt(2, "هي", 2.0)
        if u < wa:
            x, y = CX, 830; hx, hy = HEAD(x, y)
            cam(c, lerp(2.7, 3.3, seg(u, 0, wa)), hx - 6, hy + 4, t=t)
            side(c, t, x, y, 3, fear=0.4 + 0.6 * seg(u, 0, wa), look=0.8 * math.sin(t * 3))
        else:
            v = u - wa
            cam(c, lerp(1.25, 1.1, eout(seg(v, 0, 0.5))), CX, 600, shake=12 * max(0, 1 - v / 0.4), t=t)
            sky(c, t, 0.3); carat(c, CX, 930 + 60 * v, t, rot=9, fear=1.0, color=RED); water(c, 640, t)
    # ---------------- 3 he shoves the door   4 it will not open
    elif i in (3, 4):
        sh = abs(math.sin(u * math.pi * 1.9)) if i == 3 else abs(math.sin(u * math.pi * 3.2))
        z = lerp(1.55, 1.7, seg(u, 0, d)) if i == 3 else 2.05
        cam(c, z, CX - 170, G - 240, shake=(5 * sh if i == 3 else 9), t=t)
        sky(c, t, 0.4)
        xsec(c, CX, t, G - 330, fear=0.5 + 0.5 * (i == 4), push=(CX - 262 + 12 * (1 - sh), G - 190),
             wall=RED if i == 4 else WHITE)
        if sh > 0.8:
            for r in (26, 50): stroke(c, circle(CX - 272, G - 190, r * sh), WHITE, 4, 0.7 * (sh - 0.8) * 5, glow=0.8)
        if i == 4: xmark(c, CX - 330, G - 170, 60, seg(u, 0.05, 0.35), 1.0, w=14)
    # ---------------- 5 not because it is broken
    elif i == 5:
        cam(c, lerp(1.25, 1.38, seg(u, 0, d)), CX + 60, 640, t=t)
        side(c, t, CX, 830, 4, fear=0.6)
        c.save(); c.translate(CX, 830 + 10 * math.sin(t * 2.2)); c.rotate(4 + 1.5 * math.sin(t * 1.6)); c.scale(CS, CS)
        dr = skia.Path(); dr.addRoundRect(skia.Rect.MakeLTRB(-24, -198, 154, -70), 10, 10)
        stroke(c, dr, GREEN, 6, 0.6 + 0.4 * math.sin(t * 9), glow=1.3); c.restore()
        check(c, CX + 80, 520, 44, seg(u, 0.35, 0.7))
    # ---------------- 6 the water outside pushes on it
    elif i == 6:
        cam(c, lerp(1.18, 1.28, seg(u, 0, d)), CX, G - 250, t=t)
        sky(c, t, 0.4); xsec(c, CX, t, G - 330, fear=0.6, arrows=eout(seg(u, 0.15, 0.8)))
    # ---------------- 7 water is heavy: one cubic metre = one ton
    elif i == 7:
        wb = wt(7, "طن", 2.3); la = seg(u, 0.0, 0.42)
        cam(c, lerp(1.35, 1.5, seg(u, 0, d)), CX, G - 190, shake=14 * (u > 0.42) * max(0, 1 - (u - 0.42) / 0.35), t=t)
        sky(c, t, 0.5); stroke(c, line((-200, G), (W + 200, G)), DIM, 4, 0.7, glow=0.3, core=False)
        character(c, CX - 300, G, 1.0, t, look=0.8, fear=0.3 * (u > 0.42))
        cube(c, CX + 90, lerp(G - 900, G, ein(la)), 150, t)
        stroke(c, line((CX + 10, G + 40), (CX + 170, G + 40)), WHITE, 3, 0.8, glow=0.3)
        for xx in (CX + 10, CX + 170): stroke(c, line((xx, G + 28), (xx, G + 52)), WHITE, 3, 0.8, glow=0.3)
        if u > wb:
            for sg in (-1, 1): stroke(c, line((CX + 90 + sg * 80, G + 4), (CX + 90 + sg * (150 + 90 * seg(u, wb, wb + 0.3)), G + 14)), YEL, 5, 1 - seg(u, wb + 0.2, wb + 0.7), glow=1.0)
    # ---------------- 8 the higher the water, the bigger the pressure
    elif i == 8:
        lv = lerp(G - 110, G - 330, smooth(seg(u, 0.1, d - 0.4)))
        cam(c, lerp(1.1, 1.22, seg(u, 0, d)), CX, G - 250, t=t)
        sky(c, t, 0.4); xsec(c, CX, t, lv, fear=0.5, arrows=1.0)
    # ---------------- 9 half the door: 180 kg   10 at the window: over half a ton
    elif i in (9, 10):
        lv = lerp(G - 100, G - 160, smooth(seg(u, 0.1, 1.2))) if i == 9 else lerp(G - 160, G - 258, smooth(seg(u, 0.0, 1.1)))
        wa9 = wt(9, "بقوة", 3.0)
        if i == 9 and u < wa9: cam(c, lerp(1.12, 1.24, seg(u, 0, wa9)), CX, G - 250, t=t)
        else:
            z = lerp(1.7, 1.85, seg(u, wa9, d)) if i == 9 else lerp(1.5, 1.62, seg(u, 0, d))
            cam(c, z, CX - 400, G - 215, shake=8 * (i == 10) * seg(u, 1.1, 1.5), t=t)
        sky(c, t, 0.4)
        xsec(c, CX, t, lv, fear=0.6 + 0.4 * (i == 10), arrows=1.0, wall=RED if (i == 10 and u > 1.1) else WHITE,
             push=(CX - 262, G - 190))
        stroke(c, line((CX - 640, lv), (CX - 300, lv)), YEL, 4, 0.9, glow=0.8, dash=(18, 14), phase=-t * 40)
    # ---------------- 11 nobody can push half a ton by hand
    elif i == 11:
        cam(c, lerp(1.2, 1.32, seg(u, 0, d)), CX + 40, G - 220, t=t)
        sky(c, t, 0.5); stroke(c, line((-200, G), (W + 200, G)), DIM, 4, 0.7, glow=0.3, core=False)
        bl = skia.Path(); bl.addRoundRect(skia.Rect.MakeLTRB(CX + 20, G - 400, CX + 470, G), 14, 14)
        fill(c, bl, (20, 21, 27)); stroke(c, bl, CYAN, 8)
        character(c, CX - 120 + 6 * math.sin(t * 9), G, 1.05, t, look=0.9, fear=0.6, walk=t * 11, arm=(CX + 14, G - 200))
        for k in range(3):
            ph = (t * 1.5 + k / 3) % 1.0
            c.drawCircle(CX - 150 - 40 * ph, G - 300 + 90 * ph, 6 * (1 - ph) + 2, skia.Paint(AntiAlias=True, Color=col(CYAN, 1 - ph)))
    # ---------------- 12 "wait until the car fills up and the door will open"
    elif i == 12:
        wa = wt(12, "استنى", 1.6)
        if u < wa:
            cam(c, lerp(1.7, 1.85, seg(u, 0, wa)), CX - 40, G - 200, t=t)
            sky(c, t, 0.5); stroke(c, line((-200, G), (W + 200, G)), DIM, 4, 0.7, glow=0.3, core=False)
            character(c, CX - 190, G, 1.0, t, look=0.9, arm=(CX - 110, G - 250 - 14 * math.sin(t * 8)))
            character(c, CX + 110, G, 1.0, t, look=-0.9, blink_seed=1.2); character(c, CX + 290, G, 0.94, t, look=-0.9, blink_seed=2.0)
        else:
            v = u - wa; dd = d - wa
            cam(c, lerp(1.12, 1.25, seg(v, 0, dd)), CX, G - 250, t=t)
            sky(c, t, 0.3); xsec(c, CX, t, G - 470, lerp(G - 90, G - 400, smooth(seg(v, 0.1, dd - 0.5))), fear=0.6, arrows=0.6, look=0.0)
    # ---------------- 13 true in physics   14 inside = outside, pressure equalises
    elif i in (13, 14):
        cam(c, lerp(1.22, 1.3, seg(u, 0, d)) if i == 13 else lerp(1.3, 1.45, seg(u, 0, d)), CX, G - 250, t=t)
        sky(c, t, 0.3)
        op = smooth(seg(u, 1.5, 2.2)) if i == 14 else 0.0
        xsec(c, CX, t, G - 470, G - 418, fear=0.5, arrows=1.0, inner=1.0 if i == 14 else eout(seg(u, 0.2, 0.9)), look=0.0,
             wall=GREEN if (i == 14 and u > 1.4) else WHITE, door_out=op)
        bubbles(c, CX - 70, G - 240, t, n=5, rise=150, spread=20)
    # ---------------- 15 but you must hold your breath under water
    elif i == 15:
        wa = wt(15, "لازم", 1.4)
        if u < wa:
            cam(c, lerp(1.0, 1.1, seg(u, 0, wa)), CX, 560, t=t)
            sky(c, t, 0.0); water(c, -260, t)
            carat(c, CX, lerp(560, 700, seg(u, 0, wa)), t, rot=12, fear=0.8, inner=1.0, color=DIM)
            bubbles(c, CX - 60, 430, t, n=14, rise=520, spread=260)
        else:
            x, y = CX, 760; hx, hy = HEAD(x, y)
            cam(c, lerp(2.3, 2.7, seg(u, wa, d)), hx, hy - 50, t=t)
            sky(c, t, 0.0); water(c, -260, t); carat(c, x, y, t, rot=0, fear=0.8, inner=1.0)
            bubbles(c, hx + 10, hy - 50, t, n=7, rise=170, spread=26, sp=1.2)
    # ---------------- 16 in the dark, in fear, most people do not make it
    elif i == 16:
        x, y = CX, 760; hx, hy = HEAD(x, y)
        cam(c, lerp(2.7, 2.1, smooth(seg(u, 0, d))), hx, hy - 50, t=t)
        sky(c, t, 0.0); water(c, -260, t); carat(c, x, y, t, rot=0, fear=1.0, inner=1.0, color=DIM)
        bubbles(c, hx + 10, hy - 50, t, n=4, rise=170, spread=26, sp=0.7, a=1 - seg(u, 1.0, 2.4))
        c.drawPaint(skia.Paint(Color=skia.Color(2, 3, 8, int(232 * smooth(seg(u, 0.15, 1.3))))))
        tr = 2.2 * math.sin(t * 57)
        for off in (-11, 11):
            c.drawCircle(hx + off + tr, hy + 2, 4.6, skia.Paint(AntiAlias=True, Color=col(WHITE, 0.9 * (1 - seg(u, d - 0.9, d - 0.3)))))
    # ---------------- 17 the car does not sink at once   18 it floats 30 s to 2 min
    elif i in (17, 18):
        sk = 0.0 if i == 17 else smooth(seg(u, 0.2, d))
        cam(c, lerp(1.3, 1.12, eout(seg(u, 0, 1.0))) if i == 17 else lerp(1.12, 1.0, seg(u, 0, d)), CX - 80 + 230 * (i == 18), 600, t=t)
        side(c, t, CX - 260, 820 + 150 * sk, 6 + 16 * sk, fear=0.6, look=math.sin(t * 4), hazard=1.0, inner=0.25 * sk)
    # ---------------- 19 this is your time
    elif i == 19:
        x, y = CX + 240, 830; hx, hy = HEAD(x, y)
        cam(c, lerp(2.0, 2.3, seg(u, 0, d)), hx - 230, hy - 40, t=t)
        side(c, t, x, y, 4, fear=0.3, look=-0.6)
    # ---------------- 20 one: unbuckle
    elif i == 20:
        wa = wt(20, "فك", 0.6)
        cam(c, lerp(1.0, 1.12, seg(u, 0, d)), CX, 600, shake=8 * (u > wa) * max(0, 1 - (u - wa) / 0.25), t=t)
        sky(c, t, 0.0); buckle(c, CX + 120, 620, seg(u, wa, wa + 0.35), t)
        pr = eout(seg(u, 0.1, wa)) * (1 - seg(u, wa + 0.2, wa + 0.6))      # a thumb presses the red button, then lets go
        wr = (CX + 395 + 70 * (1 - pr), 680 + 70 * (1 - pr))
        rig.forearm(c, (wr[0] + 300, wr[1] + 300), wr, 1.5, cup=0.3)
    # ---------------- 21 two: open the window, not the door
    elif i == 21:
        wa = wt(21, "افتح", 0.6); wb = wt(21, "مش", 1.6); x, y = CX, 840
        cam(c, lerp(1.55, 1.7, seg(u, 0, d)), x - 10, y - 250, t=t)
        sky(c, t, 0.6); carat(c, x, y, t, rot=0, fear=0.3, glass=1 - smooth(seg(u, wa, wa + 0.9))); water(c, WL - 40, t)
        check(c, x - 200, y - 430, 40, seg(u, wa + 0.5, wa + 0.8))
        xmark(c, x + 76, y - 150, 54, seg(u, wb, wb + 0.3), 1.0, w=13)
    # ---------------- 22 the electrics keep working for a while
    elif i == 22:
        wa = wt(22, "فالشباك", 1.7)
        cam(c, lerp(1.0, 1.1, seg(u, 0, d)), CX, 580, t=t)
        sky(c, t, 0.0)
        bt = skia.Path(); bt.addRoundRect(skia.Rect.MakeLTRB(250, 470, 500, 640), 16, 16); stroke(c, bt, WHITE, 7)
        stroke(c, line((500, 520), (524, 520), (524, 590), (500, 590)), WHITE, 7)
        for k in range(3): fill(c, skia.Path().addRect(skia.Rect.MakeLTRB(274 + k * 72, 494, 332 + k * 72, 616)), GREEN, 0.75 if k < 2 else 0.25 + 0.3 * math.sin(t * 8))
        wire = line((524, 555), (760, 555), (760, 700), (980, 700))
        stroke(c, wire, DIM, 5, 0.7, glow=0.2, core=False); stroke(c, wire, CYAN, 7, 1.0, glow=1.3, dash=(30, 60), phase=-t * 300)
        pn = skia.Path(); pn.addRoundRect(skia.Rect.MakeLTRB(980, 600, 1300, 800), 22, 22); fill(c, pn, (16, 17, 22)); stroke(c, pn, WHITE, 7)
        pr = u > wa
        rk = skia.Path(); rk.addRoundRect(skia.Rect.MakeLTRB(1060, 650 + 8 * pr, 1220, 750 + 8 * pr), 14, 14)
        fill(c, rk, GREEN if pr else DIM, 0.35); stroke(c, rk, GREEN if pr else WHITE, 6, 1.0, glow=1.4 if pr else 0.6)
        stroke(c, line((1105, 688 + 8 * pr), (1140, 716 + 8 * pr), (1175, 688 + 8 * pr)), WHITE, 6)
        fy = lerp(520, 672, eout(seg(u, wa - 0.35, wa)))
        stroke(c, line((1140, fy), (1300, fy - 240)), WHITE, 30, 1.0, glow=0.2, core=False)
        gk = smooth(seg(u, wa, wa + 0.9))
        def g(cc):
            yy = lerp(-284, -196, gk)
            cc.drawRect(skia.Rect.MakeLTRB(-220, yy, 180, -190), skia.Paint(Color=col(CYAN, 0.30)))
            stroke(cc, line((-215, yy), (175, yy)), CYAN, 2.5, 1.0, glow=1.2)
        bigwin(c, 1560, 380, 1.55, g, glass=0.0)
        if pr: arrow(c, 1560, 330, 1560, 420, GREEN, 7, 1 - seg(u, wa + 0.9, wa + 1.1))
    # ---------------- 23 three: out through the window, now
    elif i == 23:
        x, y = CX + 60, 860; k = smooth(seg(u, 0.25, 1.5))
        cam(c, lerp(1.45, 1.2, k), x - 60 - 150 * k, y - 250, t=t)
        sky(c, t, 0.8); carat(c, x, y, t, rot=0, occupant=False, inner=0.3)
        px = lerp(x + 30, x - 520, k); py = lerp(y - 130, WL + 150, k) - 120 * math.sin(k * math.pi)
        character(c, px, py, 0.84, t, look=-0.8, legs=k < 0.75, walk=t * 9 * (0.1 < k < 0.75), arm=(px - 80, py - 240 + 20 * math.sin(t * 9)))
        water(c, WL - 20, t)
        splash(c, px + 40, WL - 20, seg(k, 0.72, 1.0), 0.8)
    # ---------------- 24 children first, the oldest first
    elif i == 24:
        x, y = CX + 120, 860
        cam(c, lerp(1.4, 1.28, seg(u, 0, d)), x - 200, y - 260, t=t)
        sky(c, t, 0.8); carat(c, x, y, t, rot=0, look=-0.8, inner=0.35)
        for j, (s0, t0) in enumerate(((0.66, 0.25), (0.5, 1.45))):
            k = smooth(seg(u, t0, t0 + 1.1))
            if k <= 0: continue
            px = lerp(x - 40, x - 400 - 170 * (1 - j), k); py = lerp(y - 215, WL + 150 * s0, k) - 110 * math.sin(k * math.pi)
            character(c, px, py, s0, t, look=-0.7, legs=k < 0.8, walk=t * 10, blink_seed=j * 1.3, arm=(px - 60 * s0, py - 330 * s0 + 8 * math.sin(t * 9 + j)))
            text(c, ar_num(j + 1), px + 70 * s0, py - 250 * s0 - 70, 80, YEL, seg(k, 0.2, 0.5), maxw=200)
        water(c, WL - 20, t)
    # ---------------- 25 what if the window will not go down?
    elif i == 25:
        x, y = CX, 840
        cam(c, lerp(1.75, 1.9, seg(u, 0, d)), x - 10, y - 270, shake=3, t=t)
        sky(c, t, 0.6); carat(c, x, y, t, rot=0, fear=0.8, look=-0.5, glass=0.96 + 0.04 * math.sin(t * 40), hands=0.0, inner=0.2)
        water(c, WL - 60, t)
        c.save(); c.translate(x, y); c.scale(CS, CS); stroke(c, N.WIN, RED, 6, 0.5 + 0.5 * math.sin(t * 12), glow=1.4); c.restore()
    # ---------------- 26 break the side window, not the windscreen
    elif i == 26:
        wb = wt(26, "مش", 1.9)
        sky(c, t, 0.4)
        if u < wb:
            cam(c, lerp(1.6, 1.75, seg(u, 0, wb)), CX, 840 - 270, t=t)
            carat(c, CX, 840, t, rot=0, fear=0.5, look=-0.6, glass=1.0, inner=0.2); water(c, WL - 60, t)
            c.save(); c.translate(CX, 840); c.scale(CS, CS); stroke(c, N.WIN, GREEN, 7, 0.7 + 0.3 * math.sin(t * 10), glow=1.5); c.restore()
        else:
            v = u - wb
            cam(c, lerp(1.5, 1.62, seg(v, 0, d - wb)), CX, G - 250, shake=8 * max(0, 1 - v / 0.3), t=t)
            N.front_car(c, CX, t, fear=0.5); water(c, G - 200, t)
            ws = skia.Path(); ws.moveTo(CX - 196, G - 236); ws.lineTo(CX - 156, G - 366); ws.lineTo(CX + 156, G - 366); ws.lineTo(CX + 196, G - 236); ws.close()
            stroke(c, ws, RED, 7, 0.7 + 0.3 * math.sin(t * 10), glow=1.5)
            xmark(c, CX, G - 300, 70, seg(v, 0.1, 0.4), 1.0, w=15)
    # ---------------- 27 the windscreen is made not to break
    elif i == 27:
        hits = [0.5, 1.2, 1.9]; n = sum(u > h for h in hits); last = max([h for h in hits if u > h] or [-9])
        cam(c, lerp(1.9, 2.1, seg(u, 0, d)), CX - 20, G - 300, shake=10 * max(0, 1 - (u - last) / 0.2), t=t)
        sky(c, t, 0.3); N.front_car(c, CX, t, fear=0.8)
        ws = skia.Path(); ws.moveTo(CX - 196, G - 236); ws.lineTo(CX - 156, G - 366); ws.lineTo(CX + 156, G - 366); ws.lineTo(CX + 196, G - 236); ws.close()
        c.save(); c.clipPath(ws, True)
        for j, h in enumerate(hits):
            if u > h: cracks(c, CX - 60 + j * 14, G - 300 + j * 6, seg(u, h, h + 0.15), 46 + 22 * j, n=11, w=1.6)
        c.restore()
        nh = min(hits, key=lambda h: abs(u - h + 0.1))
        hammer(c, CX - 60, G - 300, eout(seg(u, nh - 0.22, nh)) * (1 - seg(u, nh + 0.05, nh + 0.3)), ang=20)
    # ---------------- 28 hit the corner, not the middle   29 the corner is the weakest spot
    elif i in (28, 29):
        wb = wt(28, "مش", 1.3); corner = (-178, -208); mid = (-22, -236)
        hit = 0.45 if i == 29 else 99
        cam(c, lerp(1.0, 1.08, seg(u, 0, d)), CX, 560, shake=16 * (i == 29) * max(0, 1 - abs(u - hit) / 0.3) * (u > hit), t=t)
        sky(c, t, 0.0)
        S = 3.6; ck = seg(u, hit, hit + 0.4) if i == 29 else 0.0; fall = seg(u, hit + 0.4, d + 0.7) if i == 29 else 0.0
        def g(cc):
            if ck > 0 and fall < 0.02: cracks(cc, corner[0], corner[1], ck, 420, n=12, w=1.0, a0=-75, a1=10, web=True)
        bigwin(c, CX, 560, S, g, a=1.0, glass=0.14 * (1 - seg(fall, 0, 0.1)), color=GREEN if fall > 0.05 else WHITE)
        to = lambda p: (CX + (p[0] + 22) * S, 560 + (p[1] + 239) * S)
        if fall > 0:
            for j in range(22):
                q = _CR[j]; sx = CX + (q[0] - 0.5) * 1250; sy = 560 + (q[1] - 0.5) * 230 + 900 * fall * fall * (0.5 + q[2])
                p = skia.Path(); p.moveTo(sx, sy); p.lineTo(sx + 110 * q[3], sy + 70 * q[4]); p.lineTo(sx - 70 * q[5], sy + 90 * q[6]); p.close()
                fill(c, p, CYAN, 0.2 * (1 - fall)); stroke(c, p, CYAN, 4, 1 - fall, glow=0.9)
        cx_, cy_ = to(corner); mx, my = to(mid)
        if i == 28:
            stroke(c, circle(mx, my, 54), RED, 6, (1 - seg(u, wb + 0.5, wb + 0.8)) * seg(u, wb - 0.1, wb), glow=1.0)
            xmark(c, mx, my, 40, seg(u, wb, wb + 0.3), 1 - seg(u, wb + 0.5, wb + 0.8), w=12)
            pk = seg(u, 0.25, 0.55)
            stroke(c, circle(cx_, cy_, 60 + 10 * math.sin(t * 9)), GREEN, 7, pk, glow=1.4)
            stroke(c, line((cx_ - 90, cy_), (cx_ + 90, cy_)), GREEN, 4, pk); stroke(c, line((cx_, cy_ - 90), (cx_, cy_ + 90)), GREEN, 4, pk)
            hammer(c, cx_, cy_, 0.25 * eout(seg(u, 0.6, 1.0)), ang=25)
        else:
            hammer(c, cx_, cy_, lerp(0.25, 1.0, ein(seg(u, 0.2, hit))), a=1 - seg(u, hit + 0.3, hit + 0.6), ang=25)
            if hit < u < hit + 0.12: c.drawPaint(skia.Paint(Color=skia.Color(255, 255, 255, 120)))
    # ---------------- 30 do not hold the phone   31 do not call anyone
    elif i in (30, 31):
        cam(c, lerp(1.0, 1.1, seg(u, 0, d)) if i == 30 else lerp(1.35, 1.5, seg(u, 0, d)), CX, 600, t=t)
        sky(c, t, 0.0)
        stroke(c, line((CX + 60, 760), (CX + 300, 1200)), WHITE, 46, 1.0, glow=0.15, core=False)
        phone(c, CX, 590, 1.0, t, ringing=float(i == 31))
        xmark(c, CX, 590, 150, seg(u, 0.35, 0.7), 1.0, w=22)
    # ---------------- 32 every moment the water rises
    elif i == 32:
        x, y = CX - 200, 850; lv = smooth(seg(u, 0, d))
        cam(c, lerp(1.45, 1.6, seg(u, 0, d)), x + 150, y - 260, t=t)
        sky(c, t, 0.5); carat(c, x, y + 60 * lv, t, rot=4 + 5 * lv, fear=1.0, look=math.sin(t * 6), inner=lerp(0.2, 0.8, lv))
        water(c, WL - 40 - 60 * lv, t)
    # ---------------- 33 belt, window, out   34 all in under a minute
    elif i in (33, 34):
        ws_ = [wt(33, "الحزام", 0.2), wt(33, "الشباك", 0.9), wt(33, "اطلع", 1.6)] if i == 33 else [-9, -9, -9]
        cam(c, lerp(1.0, 1.06, seg(u, 0, d)), CX, 540, t=t)
        sky(c, t, 0.3)
        xs = (1480, 960, 440)
        for j in range(3):
            k = back(seg(u, ws_[j], ws_[j] + 0.3))
            if k <= 0: continue
            c.save(); c.translate(xs[j], 520); c.scale(k, k); c.translate(-xs[j], -520)
            stroke(c, circle(xs[j], 520, 200), (GREEN if i == 34 else WHITE), 6, 0.8, glow=0.8)
            if j == 0:
                c.save(); c.clipPath(circle(xs[j], 520, 196), True)
                buckle(c, xs[j] - 20 + 60 * (i == 34 or u > ws_[j] + 0.5), 520, seg(u, ws_[j] + 0.4, ws_[j] + 0.7) if i == 33 else 1.0, t, s=0.42); c.restore()
            elif j == 1:
                gk = smooth(seg(u, ws_[j] + 0.3, ws_[j] + 0.9))
                def g(cc, gk=gk):
                    yy = lerp(-284, -196, gk); cc.drawRect(skia.Rect.MakeLTRB(-220, yy, 180, -190), skia.Paint(Color=col(CYAN, 0.30)))
                bigwin(c, xs[j], 500, 0.84, g, glass=0.0); arrow(c, xs[j], 560, xs[j], 640, CYAN, 7)
            else: icon_out(c, xs[j] - 30, 510, 1.0, t)
            c.restore()
            text(c, ar_num(j + 1), xs[j] + 170, 330, 96, YEL, clamp(k), maxw=200)
            if i == 34: check(c, xs[j], 760, 34, seg(u, 0.15 + 0.2 * j, 0.4 + 0.2 * j))
    # ---------------- 35 the one who knows gets out; the one who pushes the door stays inside
    elif i == 35:
        wb = wt(35, "واللي", 1.6)
        if u < wb:
            cam(c, lerp(1.5, 1.35, eout(seg(u, 0, wb))), CX, 520, t=t)
            sky(c, t); glow_blob(c, CX, 560, 420, GREEN, 0.14)
            hip = (CX, 600 + 120 + 10 * math.sin(t * 2.4)); sh = rig.point(hip, 1.15, 1, 0, 6, -92)   # out of the car: head up, breathing, waving
            rig.figure(c, hip, 1.15, t, 1.0, facing=1, gaze=0.2, arm_len=60, feet=((CX - 14, hip[1] + 62), (CX + 16, hip[1] + 56)),
                       hands=((sh[0] - 70, sh[1] + 40 + 10 * math.sin(t * 4)), (sh[0] + 60 + 16 * math.sin(t * 8), sh[1] - 105)))
            water(c, 600, t, amp=12)
        else:
            v = u - wb; dd = d - wb
            cam(c, lerp(1.25, 1.0, seg(v, 0, dd)), CX, 560, t=t)
            sky(c, t, 0.0); water(c, -300, t)
            carat(c, CX, 600 + 190 * seg(v, 0, dd), t, rot=14 + 8 * seg(v, 0, dd), occupant=False, inner=1.0, color=DIM, a=1 - 0.75 * seg(v, 0.3, dd))
            bubbles(c, CX, 420 + 190 * seg(v, 0, dd), t, n=6, rise=420, spread=160, a=1 - seg(v, 0.5, dd))
            c.drawPaint(skia.Paint(Color=skia.Color(2, 3, 8, int(170 * smooth(seg(v, 0.4, dd))))))
    # ---------------- 36 brand + open loop (next: the rip current)
    else:
        wa = wt(36, "المرة", 1.5)
        if u < wa:
            cam(c, lerp(1.1, 1.0, eout(seg(u, 0, 0.8))), CX, 540, t=t); sky(c, t)
            N.bolt(c, CX + 840, 180, CX + 800, 840, eout(seg(u, 0.05, 0.3)), 1.0, seed=5)
        else:
            v = u - wa
            cam(c, lerp(1.2, 1.05, eout(seg(v, 0, 1.2))), CX, 600, t=t); sky(c, t)
            bch = skia.Path(); bch.moveTo(-300, 640); bch.quadTo(200, 650, 520, 760); bch.lineTo(520, H + 300); bch.lineTo(-300, H + 300); bch.close()
            fill(c, bch, (40, 34, 24)); stroke(c, line((-300, 640), (200, 650), (520, 760)), F.SAND, 6, 0.9, glow=0.7)
            sx = lerp(900, 1380, smooth(seg(v, 0.3, d - wa)))
            hip = (sx, 690 + 120 + 8 * math.sin(t * 3)); sh = rig.point(hip, 0.9, -1, 0, 6, -92); ph = t * 9
            rig.figure(c, hip, 0.9, t, 1.0, facing=-1, gaze=-1, fear=0.7, arm_len=48, feet=((sx - 10, hip[1] + 50), (sx + 12, hip[1] + 46)),
                       hands=tuple((sh[0] - 76 * math.cos(ph + k * math.pi), sh[1] - 76 * math.sin(ph + k * math.pi)) for k in (1, 0)))
            water(c, 690, t, amp=14)
            for k in range(4):
                ph = (t * 0.9 + k / 4) % 1.0
                arrow(c, 640 + 500 * ph, 800 + k * 44, 760 + 500 * ph, 800 + k * 44, CYAN, 7, math.sin(ph * math.pi))
            arrow(c, sx - 150, 560, sx - 330, 560, RED, 8, seg(v, 1.2, 1.5))
            xmark(c, sx - 240, 560, 44, seg(v, 1.6, 1.9), 1.0, w=12)
    c.restore()

    # ================= words on screen (screen space) =================
    A = lambda n: ar_num(n)
    if i == 0: C("عربيتك وقعت جوه المية", -1.0, px=104)
    elif i == 1:
        C("قدامك دقيقة واحدة بس", 0.0, color=YEL, px=100)
        ring(c, 1560, 600, 170, 1 - u / 60.0, A(60 - int(u * 1.0)), YEL, seg(u, 0, 0.2))
    elif i == 2:
        wa = wt(2, "هي", 2.0)
        C("أول حاجة مخك هيقولك تعملها…", 0.0, wa - 0.15)
        if u >= wa: k = seg(u, wa, wa + 0.25); big(c, "هي اللي هتموتك", 330, 170, RED, k * (1 - seg(u, d - 0.25, d - 0.05)), k)
    elif i == 3: C("هتزق الباب", 0.5, px=104)
    elif i == 4: C("والباب مش هيفتح", 0.0, color=RED, px=104)
    elif i == 5: C("الباب مش بايظ", 0.0)
    elif i == 6: C("المية اللي بره بتزق عليه", 0.0, color=CYAN)
    elif i == 7:
        wb = wt(7, "طن", 2.3); wm = wt(7, "متر", 1.1)
        C("المية تقيلة", 0.0, wm - 0.1)
        tx(c, "١ متر مكعب", 1520, 300, 96, CYAN, seg(u, wm, wm + 0.15) * (1 - seg(u, d - 0.25, d - 0.05)), seg(u, wm, wm + 0.3), maxw=700)
        tx(c, "= ١ طن", 1520, 440, 150, YEL, seg(u, wb, wb + 0.12) * (1 - seg(u, d - 0.25, d - 0.05)), seg(u, wb, wb + 0.3), maxw=700)
    elif i == 8:
        C("المية تعلى… الضغط يزيد", 0.0, color=CYAN)
    elif i == 9:
        wa = wt(9, "بقوة", 3.0)
        C("المية عند نص الباب", 0.2, wa - 0.1)
        if u >= wa:
            n = int(round(180 * eout(seg(u, wa, wa + 0.9)) / 5) * 5); k = seg(u, wa, wa + 0.25)
            tx(c, A(n) + " كيلو", 470, 320, 190, YEL, clamp(k) * (1 - seg(u, d - 0.25, d - 0.05)), k, maxw=700)
            tx(c, "على الباب", 470, 470, 80, WHITE, seg(u, wa + 0.5, wa + 0.7) * (1 - seg(u, d - 0.25, d - 0.05)), 1, maxw=700)
    elif i == 10:
        wa = wt(10, "القوة", 1.2)
        C("المية عند الشباك", 0.0, wa - 0.1)
        n = int(round(lerp(180, 500, eout(seg(u, wa, wa + 0.8))) / 10) * 10); done = u > wa + 0.8
        tx(c, ("+" if done else "") + A(n) + " كيلو", 470, 250, 180, RED if done else YEL, 1 - seg(u, d - 0.25, d - 0.05), 1, maxw=700)
        if done: tx(c, "أكتر من نص طن", 470, 375, 80, RED, seg(u, wa + 0.8, wa + 1.0) * (1 - seg(u, d - 0.25, d - 0.05)), seg(u, wa + 0.8, wa + 1.1), maxw=800)
    elif i == 11:
        C("مفيش إنسان يقدر يزق نص طن", 0.0)
        tx(c, "نص طن", 1245, 640, 110, CYAN, 1 - seg(u, d - 0.25, d - 0.05), 1, maxw=400)
    elif i == 12:
        wa = wt(12, "استنى", 1.6)
        C("ناس كتير بتقول…", 0.0, wa - 0.15)
        C("«استنى لما العربية تتملي»", wa, color=YEL)
    elif i == 13:
        C("صح… في الفيزياء", 0.0, color=GREEN, px=104); check(c, 1560, 480, 90, seg(u, 0.2, 0.55), w=18)
    elif i == 14:
        C("الضغط بيتساوى", 0.6, color=GREEN, px=104)
    elif i == 15:
        wa = wt(15, "لازم", 1.4)
        C("بس عشان ده يحصل…", 0.0, wa - 0.15)
        C("من غير نفس… تحت المية", wa, color=CYAN)
        if u >= wa: ring(c, 1600, 600, 130, 1 - seg(u, wa, d + 2.5), "نفس", RED, seg(u, wa, wa + 0.2), px=70)
    elif i == 16:
        wa = wt(16, "أغلب", 1.7)
        C("في الضلمة… ومع الخوف", 0.0, wa - 0.15, color=DIM)
        if u >= wa: k = seg(u, wa, wa + 0.25); big(c, "أغلب الناس مش بتلحق", 560, 130, RED, k * (1 - seg(u, d - 0.25, d - 0.05)), k)
    elif i == 17: C("العربية مش بتغرق على طول", 0.0)
    elif i == 18:
        wb = wt(18, "لدقيقتين", 1.6)
        C("بتفضل عايمة", 0.0, color=YEL)
        fr = lerp(0.25, 1.0, smooth(seg(u, wb - 0.3, wb + 0.5)))
        ring(c, 1500, 540, 190, fr, "دقيقتين" if u > wb else "٣٠ ثانية", YEL, seg(u, 0.1, 0.3), px=92)
    elif i == 19:
        k = seg(u, 0.1, 0.35); tx(c, "ده وقتك", 520, 430, 210, YEL, k * (1 - seg(u, d - 0.25, d - 0.05)), k, maxw=780)
        w2 = wt(19, "ومفيش", 1.0); tx(c, "ومفيش غيره", 520, 620, 96, WHITE, seg(u, w2, w2 + 0.15) * (1 - seg(u, d - 0.25, d - 0.05)), seg(u, w2, w2 + 0.3), maxw=780)
    elif i == 20:
        tx(c, "١", 1700, 250, 260, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("فك الحزام", 0.3, px=110)
    elif i == 21:
        wb = wt(21, "مش", 1.6)
        tx(c, "٢", 1700, 250, 260, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300)
        C("افتح الشباك", 0.3, wb - 0.1, color=GREEN, px=110); C("مش الباب", wb, color=RED, px=110)
    elif i == 22: C("الكهربا بتفضل شغالة شوية", 0.0, color=CYAN)
    elif i == 23:
        tx(c, "٣", 1700, 250, 260, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("اطلع من الشباك على طول", 0.3, color=GREEN, px=100)
    elif i == 24:
        wb = wt(24, "الكبير", 2.2)
        C("الأطفال قبلك", 0.3, wb - 0.1, px=104); C("الكبير الأول", wb, color=YEL, px=104)
    elif i == 25:
        C("طب لو الشباك مش بينزل؟", 0.0, color=RED)
        k = seg(u, 0.4, 0.7); tx(c, "؟", 1560, 520, 330, RED, clamp(k) * (1 - seg(u, d - 0.25, d - 0.05)), k, maxw=400)
    elif i == 26:
        wb = wt(26, "مش", 1.9)
        C("اكسر الشباك اللي جنبك", 0.0, wb - 0.1, color=GREEN); C("مش الإزاز اللي قدامك", wb, color=RED)
    elif i == 27: C("معمول عشان ما يتكسرش", 0.0)
    elif i == 28:
        wb = wt(28, "مش", 1.3)
        C("اضرب في ركن الشباك", 0.0, wb - 0.1, color=GREEN, px=104); C("مش في النص", wb, color=RED, px=104)
    elif i == 29: C("الركن أضعف حتة فيه", 0.0, color=YEL, px=104)
    elif i == 30: C("ما تمسكش التليفون", 0.0, color=RED, px=104)
    elif i == 31: C("ما تتصلش بحد", 0.0, color=RED, px=104)
    elif i == 32:
        C("كل لحظة… المية بتعلى", 0.0, color=CYAN)
        ring(c, 1600, 600, 140, 0.45 - 0.2 * seg(u, 0, d), "", RED, 1.0)
    elif i == 33:
        ws_ = [wt(33, "الحزام", 0.2), wt(33, "الشباك", 0.9), wt(33, "اطلع", 1.6)]
        for j, s in enumerate(("الحزام", "الشباك", "اطلع")):
            tx(c, s, (1480, 960, 440)[j], 840, 100, WHITE, seg(u, ws_[j], ws_[j] + 0.12), seg(u, ws_[j], ws_[j] + 0.3), maxw=440)
    elif i == 34:
        for j, s in enumerate(("الحزام", "الشباك", "اطلع")): tx(c, s, (1480, 960, 440)[j], 880, 84, WHITE, 1.0, 1, maxw=440)
        C("كل ده في أقل من دقيقة", 0.0, color=YEL, px=104)
    elif i == 35:
        wb = wt(35, "واللي", 1.6)
        C("اللي عارفهم بيطلع", 0.0, wb - 0.15, color=GREEN, px=104)
        if u >= wb: k = seg(u, wb + 0.2, wb + 0.5); big(c, "واللي بيزق الباب… بيفضل جوه", 520, 110, RED, k * (1 - seg(u, d - 0.3, d - 0.05)), k)
    else:
        wa = wt(36, "المرة", 1.5)
        if u < wa:
            k = seg(u, 0.05, 0.35); endcard(c, u, len(T) - 1, 470, 1 - seg(u, wa - 0.2, wa - 0.02))
        else:
            C("المرة الجاية: لو الموجة سحبتك جوه البحر", wa, d - 0.2, color=WHITE, px=80)
            wq = wt(36, "ليه", 3.5)
            C("ليه العوم ناحية الشط غلط؟", wq, d + 9, color=YEL, px=96, y=250)
            tx(c, "فيلم جديد كل أسبوع", CX, 990, 56, DIM, seg(u, wq + 0.6, wq + 0.9), 1)



def endcard(c, u, i, y=470, a=1.0):
    """Closing invitation (replaces the old title card): a red subscribe button that gets pressed, a ringing bell,
    and the reason under it, timed to the words of line i."""
    if a <= 0.003: return
    k = seg(u, 0.05, 0.35); sc = 0.8 + 0.2 * back(k)
    press = math.exp(-((u - 0.9) / 0.09) ** 2)                      # the tap
    sc *= 1 - 0.07 * press
    bw, bh = 300 * sc, 76 * sc
    # dark band behind the card so the next-film art under it never fights the text
    y0, y1 = y - 170, y + 240
    al = int(235 * a * k)
    sh = skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)],
                                         [skia.Color(10, 10, 14, 0), skia.Color(10, 10, 14, al), skia.Color(10, 10, 14, al), skia.Color(10, 10, 14, 0)],
                                         [0.0, 0.18, 0.82, 1.0])
    c.drawRect(skia.Rect.MakeLTRB(-W, y0, 2 * W, y1), skia.Paint(Shader=sh))
    pill = skia.Path(); pill.addRoundRect(skia.Rect.MakeLTRB(CX - bw, y - bh, CX + bw, y + bh), bh, bh)
    glow_blob(c, CX, y, 420 * sc, RED, 0.35 * a * k); fill(c, pill, RED, a * k)
    text(c, "اشترك", CX + 30 * sc, y + 4, 104 * sc, WHITE, a * k, maxw=420)
    bx, by = CX - bw + 92 * sc, y - 4                                 # bell, swinging after the tap
    c.save(); c.translate(bx, by - 30 * sc); c.rotate(22 * math.sin(u * 14) * math.exp(-1.5 * max(0, u - 0.9)) * (u > 0.9))
    bl = skia.Path(); bl.moveTo(-30 * sc, 40 * sc); bl.quadTo(-26 * sc, -24 * sc, 0, -26 * sc); bl.quadTo(26 * sc, -24 * sc, 30 * sc, 40 * sc); bl.close()
    fill(c, bl, WHITE, a * k); c.drawCircle(0, 50 * sc, 9 * sc, skia.Paint(AntiAlias=True, Color=col(WHITE, a * k)))
    c.restore()
    w = wt(i, "المعلومة", 0.6); k2 = seg(u, w, w + 0.3)
    tx(c, "المعلومة الجاية ممكن تنقذ بيها حد بتحبه", CX, y + 150, 66, WHITE, a * k2, k2, maxw=W * 0.8)

def frame(t, shotfn=None):
    surf = skia.Surface(W, H); c = surf.getCanvas(); N.CLOUD_A[0] = 1.0
    i = 0
    for k in range(len(T)):
        if t >= T[k] - CUT: i = k
    nx = (T[i + 1] - CUT) if i + 1 < len(T) else END
    u = max(0.0, t - (T[i] - CUT)); d = nx - (T[i] - CUT)
    (shotfn or shot)(c, i, u, d, t)
    fl = max((0.0,) + tuple(1 - abs(t - (x - CUT)) / 0.07 for x in T[1:]))      # a 2-frame light cut between shots
    if fl > 0: c.drawPaint(skia.Paint(Color=skia.Color(255, 250, 235, int(55 * fl))))
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial(
        (CX, H / 2), 1300, [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 150)])))
    fade = seg(t, END - 0.6, END)
    if fade > 0: c.drawPaint(skia.Paint(Color=skia.Color(0, 0, 0, int(255 * fade))))
    return surf.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]


# ------------------------------------------------------------------ sound: voice + score
SR = 44100
A1, C2, D2, E2, F1, G1 = 55.0, 65.41, 73.42, 82.41, 43.65, 49.0

def j01_cfg():
    return dict(roots=[A1, A1, F1, D2 / 2, A1, C2, D2 / 2, E2 / 2, F1, A1], clock=(0, 4, 7, 8), quiet=(T[15], T[17]),
                bright=[(T[20], T[25]), (T[33], END)], open_hit=T[0] - CUT + 0.62,
                hits=(T[4], T[10] + 1.2, T[16] + 1.7, T[29] + 0.3, T[35] + 1.6), chimes=(T[20], T[21], T[23]),
                risers=((T[2], T[2] + 2.0), (T[9] + 2.2, T[10] + 1.2), (T[28], T[29] + 0.3)))

def sfx(m, t, at, kind, amp=0.12):
    """Clean, tonal sound effects (no white noise: moaz hears hiss as noise).
    whoosh = falling sweep; rise = short rising sweep; drop = water plip; click = knob/switch; tick = clock;
    boom = low impact; heart = lub-dub heartbeat; crackle = sparse pitched pops for ~0.9 s (oil, sparks); alarm = two-tone pulse 1 s."""
    i = int(at * SR)
    if i < 0 or i >= len(m): return
    def sweep(f0, f1, dur, a, shape=1.0):
        k = np.arange(min(len(m) - i, int(dur * SR))) / SR; x = k / dur
        f = f0 * (f1 / f0) ** x; ph = 2 * np.pi * np.cumsum(f) / SR
        e = np.sin(np.pi * np.clip(x, 0, 1)) ** shape
        m[i:i + len(k)] += a * e * (np.sin(ph) + 0.3 * np.sin(2 * ph))
    if kind == "whoosh": sweep(1400, 160, 0.38, amp, 2.0); sweep(700, 90, 0.38, amp * 0.6, 2.0)
    elif kind == "rise": sweep(180, 1200, 0.5, amp, 1.5)
    elif kind == "drop": sweep(700, 1700, 0.07, amp, 1.0)
    elif kind == "click": N._pluck(m, at, 2400, amp, 0.012); N._pluck(m, at + 0.03, 1600, amp * 0.6, 0.012)
    elif kind == "tick": N._pluck(m, at, 2000, amp, 0.02)
    elif kind == "boom": N._hit(m, at, 36, amp * 4, 0.6, 70)
    elif kind == "crackle":
        r = np.random.default_rng(int(at * 1000))
        for x in np.sort(r.random(26)) * 0.9: N._pluck(m, at + x, 1800 + 2600 * r.random(), amp * (0.4 + 0.6 * r.random()), 0.008)
    elif kind == "alarm":
        for k in range(4): N._pluck(m, at + k * 0.25, 988 if k % 2 == 0 else 784, amp, 0.12)
    elif kind == "heart":                                  # lub-dub: a low double thump (tension under the hook)
        N._hit(m, at, 52, amp * 2.5, 0.10, 80); N._hit(m, at + 0.24, 47, amp * 1.6, 0.10, 70)

def mix(vo, out, cfg=None):
    """Score = one pedal note per chapter, eighth-note bass, a tick-tock clock, a returning motif, risers into the hits.
    cfg: roots (per chapter), clock (chapters where the clock is loud), quiet (a,b) = pulse drops to a heartbeat,
    bright [(a,b)] = motif answers a fifth higher, open_hit, hits, chimes, risers [(a,b)]."""
    cfg = cfg or j01_cfg()
    n = int((END + 0.2) * SR); t = np.arange(n) / SR; m = np.zeros(n)
    def env(a, b, r=0.6): return np.clip((t - a) / r, 0, 1) * np.clip((b - t) / r, 0, 1)
    sec = [T[0] - 0.25] + [T[k] for k in sorted(SECTION) if k < len(T)] + [END]; nch = len(sec) - 1
    roots = [cfg["roots"][k % len(cfg["roots"])] for k in range(nch)]
    qa, qb = cfg.get("quiet", (1e9, 1e9)); bright = cfg.get("bright", [])
    for k in range(nch):
        e = env(sec[k] - 0.3, sec[k + 1] + 0.3); r = roots[k]
        m += (N._tone(r, t) + 0.6 * N._tone(r * 2, t) + 0.35 * N._tone(r * 3, t)) * 0.30 * e
    tt = 0.0; k = 0
    while tt < END - 0.8:
        ch = max(j for j in range(nch) if tt >= sec[j] - 0.01) if tt >= sec[0] else 0
        r = roots[ch] * 2; quiet = qa < tt < qb
        if not quiet: N._pluck(m, tt, r * (1.5 if k % 8 == 6 else 1.0), 0.15 if k % 4 == 0 else 0.09, 0.16)
        if k % 2 == 0: N._pluck(m, tt, 1760 if k % 4 == 0 else 1320, 0.075 if ch in cfg.get("clock", ()) else 0.035, 0.035)
        if quiet and k % 4 in (0, 1): N._hit(m, tt, 46, 0.22, 0.16, 62)
        tt += 0.25; k += 1
    mot = cfg.get("motif", [659.26, 587.33, 523.25, 493.88, 440.0, 0, 493.88, 0])
    tt = sec[1] if nch > 1 else 2.0; k = 0
    while tt < END - 1.5:
        f = mot[k % len(mot)]; up = 1.5 if any(a <= tt < b for a, b in bright) else 1.0
        if f and not (qa < tt < qb): N._pluck(m, tt, f * up / 2, 0.07, 0.4); N._pluck(m, tt, f * up, 0.03, 0.3)
        tt += cfg.get("motif_step", 0.5); k += 1
    N._hit(m, 0.0, 55, 0.5, 0.35, 110)
    if cfg.get("open_hit") is not None: N._hit(m, cfg["open_hit"], 38, 0.95, 0.7, 73.4)
    for x in sec[1:-1]: N._hit(m, x - CUT, 42, 0.55, 0.5, 110)
    for x in cfg.get("hits", ()): N._hit(m, x, 40, 0.6, 0.5, 98)
    for x in cfg.get("chimes", ()): N._pluck(m, x, 880, 0.16, 0.5); N._pluck(m, x, 1318.5, 0.10, 0.5)
    for a, b in cfg.get("risers", ()):
        sel = (t >= a) & (t < b); x = (t[sel] - a) / (b - a)
        m[sel] += 0.16 * x ** 2 * np.sin(2 * np.pi * np.cumsum(110 * 2 ** (x * 1.6)) / SR)
    if cfg.get("music_fn"): m = cfg["music_fn"](t)           # a whole other score (neon_short.pulse_score)
    for x in (T[1:] if cfg.get("cut_whoosh", 0) > 0 else ()): sfx(m, t, x - CUT - 0.12, "whoosh", cfg["cut_whoosh"])
    for ev in cfg.get("sfx", ()): sfx(m, t, *ev)
    rev = np.zeros(n)
    for d_ms, g in ((41, .30), (67, .22), (97, .17), (149, .12), (211, .08)):
        dd = int(d_ms / 1000 * SR); rev[dd:] += g * m[:n - dd]
    m = (m + 0.4 * rev) * np.clip(t / 0.03, 0, 1) * np.clip((END + 0.1 - t) / 1.2, 0, 1)
    m = np.tanh(m * 1.1); m = m / np.abs(m).max() * 0.9
    v = np.zeros(n)
    if HAVE_VO:
        for i, at in enumerate(T):
            with wave.open(os.path.join(vo, "%s_%02d.wav" % (PRE, i))) as w:
                x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32768.0; sr = w.getframerate()
                if w.getnchannels() > 1: x = x.reshape(-1, w.getnchannels()).mean(1)
            x = np.interp(np.arange(int(len(x) * SR / sr)) * sr / SR, np.arange(len(x)), x)
            x = x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * 0.16
            j = int(at * SR); x = x[:max(0, n - j)]; v[j:j + len(x)] += x
    kk = int(0.18 * SR); e = np.clip(np.convolve(np.abs(v), np.ones(kk) / kk, "same") / 0.05, 0, 1)
    m = m * (0.60 - 0.42 * e) + np.clip(v, -0.98, 0.98); m = m / np.abs(m).max() * 0.92
    with wave.open(out, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m * 32767).astype(np.int16).tobytes())


def render(vo, out, shotfn=None, cfg=None, tag="film"):
    wav = out + ".wav"; mix(vo, wav, cfg)
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS),
         "-i", "-", "-i", wav, "-vf", "noise=alls=3:allf=t,scale=out_color_matrix=bt709,format=yuv420p",
         "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-colorspace", "bt709", "-color_primaries", "bt709",
         "-color_trc", "bt709", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k",
         "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    n = int(END * FPS)
    for k in range(n):
        ff.stdin.write(np.ascontiguousarray(frame(k / FPS, shotfn)).tobytes())
        if k % 300 == 0: print("[%s] frame %d/%d" % (tag, k, n), flush=True)
    ff.stdin.close(); ff.wait(); os.remove(wav); print("[%s] wrote" % tag, out, "%.1fs" % END, "voice" if HAVE_VO else "NO VOICE (script timing)")


def sheet(out, a=0, b=None, shotfn=None, cols=4):
    b = len(T) - 1 if b is None else b; ts = []
    for i in range(a, b + 1):
        nx = T[i + 1] if i + 1 < len(T) else END - 0.8
        ts += [T[i] + 0.3 * (nx - T[i]), T[i] + 0.85 * (nx - T[i])]
    tw, th = W // 4, H // 4
    rows = (len(ts) + cols - 1) // cols; sh = Image.new("RGB", (tw * cols, th * rows))
    for k, x in enumerate(ts): sh.paste(Image.fromarray(frame(x, shotfn)).resize((tw, th)), ((k % cols) * tw, (k // cols) * th))
    sh.save(out)


def cli(argv, shotfn=None, cfgfn=None, pre=None, script=None, section=None, tag="film"):
    """render VO_DIR OUT.mp4 | sheet VO_DIR OUT.png [first last] | frame VO_DIR T OUT.png   (VO_DIR may be '-': script timing)"""
    load("" if argv[2] == "-" else argv[2], pre, script, section)
    if argv[1] == "render": render(argv[2], argv[3], shotfn, cfgfn() if cfgfn else None, tag)
    elif argv[1] == "frame": Image.fromarray(frame(float(argv[3]), shotfn)).save(argv[4])
    elif argv[1] == "sheet": sheet(argv[3], int(argv[4]) if len(argv) > 4 else 0, int(argv[5]) if len(argv) > 5 else None, shotfn)


if __name__ == "__main__":
    cli(sys.argv, tag="j01")
