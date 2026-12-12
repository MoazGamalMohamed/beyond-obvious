# -*- coding: utf-8 -*-
"""Physics of Danger, film 11: "someone is choking in front of you". 16:9, neon faceless style.
Engine as film 1 (neon_j01.py); script timing until FS-F9012_*.wav + json exist.
    python fisabil/cine/neon_j11.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
Physics/first aid (Red Cross / AHA, adult): if they can cough, let them cough. If they cannot breathe, speak or cough:
call 123, 5 back blows between the shoulder blades, then 5 abdominal thrusts (fist above the navel, below the ribs,
inward and upward), repeat. The lungs never empty; a thrust drives the diaphragm up and squeezes that residual air,
a burst that pushes the food out like a cork. Alone: thrust against the back of a chair. Under one year: no
abdominal thrusts, face-down on the forearm and gentle back blows.
"""
import math, os, sys
import skia

import neon as N
import neon_j01 as K
from neon import (stroke, fill, circle, line, glow_blob, text, character, clamp, seg, smooth, eout, ein, back, lerp,
                  col, ar_num, xmark, check, WHITE, YEL, CYAN, RED, GREEN, ORANGE, DIM)
from neon_film import W, H, G, CX, cam, cap, big, sky
from neon_j01 import arrow, ring, tx, wt, phone
import rig as R
from rig import figure, point, THROAT, MOUTH, BELLY, UPPER_BACK, CHEST, EAR, LEG

HERE = os.path.dirname(os.path.abspath(__file__))
PRE = "FS-F9012"; SCRIPT = os.path.join(HERE, "films", "J11_choking.md")
SECTION = {4, 10, 17, 24, 26, 29}
BG = skia.Color(10, 10, 14)
FLR = 960
SEAT = FLR - 78          # chair seat height
SA = 1.45                # adult scale in wide shots
FOOD = ORANGE



# ------------------------------------------------------------------ the room
def floor(c, a=1.0):
    c.drawPaint(skia.Paint(Color=BG))
    glow_blob(c, CX, FLR - 300, 900, (40, 44, 60), 0.5 * a)
    stroke(c, line((-200, FLR), (W + 200, FLR)), DIM, 6, a, glow=0.2)


def chair(c, x, f, a=1.0, back=True):
    """Side-view chair; f = the way the sitter faces (the back post is behind them)."""
    stroke(c, line((x - f * 62, SEAT + 4), (x + f * 52, SEAT + 4)), DIM, 9, a, glow=0.2)
    for lx in (x - f * 56, x + f * 46): stroke(c, line((lx, SEAT + 4), (lx, FLR)), DIM, 7, a, glow=0.1)
    if back: stroke(c, line((x - f * 60, SEAT + 4), (x - f * 66, SEAT - 170)), DIM, 9, a, glow=0.2)


TOP = 800
def table(c, t, a=1.0, food=True):
    stroke(c, line((620, TOP), (1300, TOP)), WHITE, 9, a, glow=0.3)
    for lx in (660, 1260): stroke(c, line((lx, TOP), (lx, FLR)), WHITE, 7, a)
    for px in (700, 1220):
        pl = skia.Path(); pl.addOval(skia.Rect.MakeLTRB(px - 62, TOP - 16, px + 62, TOP + 4)); stroke(c, pl, DIM, 5, a, glow=0.2)
        if food: c.drawCircle(px, TOP - 18, 12, skia.Paint(AntiAlias=True, Color=col(FOOD, 0.8 * a)))


def seated(c, x, f, t, s=SA, **kw):
    hip = (x, SEAT - 4); feet = ((x + f * 44 * s / SA, FLR), (x + f * 30 * s / SA, FLR))
    figure(c, hip, s, t, facing=f, feet=feet, knee=(1, 1), **kw); return hip


def stand_hip(x, s=SA): return (x, FLR - LEG * s)


def walk_feet(x, s, t, k):
    """Feet targets for a walk cycle of strength k at hip x."""
    if k <= 0: return (None, None)
    ph = t * 7.0
    return ((x + 22 * s * math.sin(ph) * k, FLR - 10 * s * max(0, math.cos(ph)) * k),
            (x - 22 * s * math.sin(ph) * k, FLR - 10 * s * max(0, -math.cos(ph)) * k))


def eating(hip, s, f, lean, t, phase=0.0, plate=None):
    """Near hand travelling plate -> mouth -> plate."""
    k = 0.5 - 0.5 * math.cos(t * 2.2 + phase)
    m = point(hip, s, f, lean, *MOUTH)
    return (lerp(plate[0], m[0] + f * 6, k), lerp(plate[1] - 20, m[1] + 6, k))


def throat_hands(hip, s, f, lean):
    th = point(hip, s, f, lean, *THROAT)
    return ((th[0] - f * 4, th[1] + 4), (th[0] + f * 8, th[1] + 10))


def puffs(c, p, f, t, k, color=CYAN):
    """Cough puffs leaving the mouth at p toward f."""
    if k <= 0: return
    for j in range(3):
        ph = (t * 2.2 + j / 3) % 1.0; r = 20 + 70 * ph
        arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(p[0] + f * 20 - r, p[1] - r, p[0] + f * 20 + r, p[1] + r), -50 if f > 0 else 130, 100)
        stroke(c, arc, color, 5, k * (1 - ph), glow=0.8)


def flying_food(c, p, f, k, a=1.0):
    """The bite shooting out of the mouth at p (k 0..1)."""
    if k <= 0 or k >= 1: return
    x = p[0] + f * 420 * k; y = p[1] - 200 * math.sin(math.pi * k * 0.8) + 260 * k * k
    c.drawCircle(x, y, 16, skia.Paint(AntiAlias=True, Color=col(FOOD, a))); glow_blob(c, x, y, 40, FOOD, 0.5 * a)


def impact(c, p, k, color=YEL, s=1.0):
    if k <= 0.02: return
    for j in range(2): stroke(c, circle(p[0], p[1], (16 + 46 * (1 - k) + 22 * j) * s), color, 5, k, glow=0.9)
    for j in range(6):
        an = j * math.pi / 3 + 0.3
        stroke(c, line((p[0] + 34 * s * math.cos(an), p[1] + 34 * s * math.sin(an)), (p[0] + (54 + 30 * (1 - k)) * s * math.cos(an), p[1] + (54 + 30 * (1 - k)) * s * math.sin(an))), color, 4, k, glow=0.8)


def pulses(u, t0, t1, n):
    """n evenly spaced beats inside [t0, t1]: returns (count so far, phase 0..1 inside the current beat)."""
    if u < t0: return 0, 0.0
    p = clamp((u - t0) / max(1e-3, t1 - t0)) * n
    return min(n, int(p) + 1), p - int(p) if p < n else 1.0


def blow_hand(rest, tgt, ph):
    """A palm that winds up and strikes: 0..0.55 wind up, 0.55..0.7 strike, then rests on the target."""
    if ph < 0.55: k = smooth(ph / 0.55); return (lerp(tgt[0], rest[0], k), lerp(tgt[1], rest[1], k))
    k = seg(ph, 0.55, 0.68); return (lerp(rest[0], tgt[0], ein(k)), lerp(rest[1], tgt[1], ein(k)))


def thrust_k(ph):
    """0 -> 1 -> 0: a quick in-and-up pull inside one beat."""
    return math.sin(math.pi * seg(ph, 0.1, 0.55)) ** 2


# ------------------------------------------------------------------ choking + rescue poses
def back_blows(c, vx, t, n_ph=(0, 0.0), s=SA, red=0.8, a=1.0):
    """Side view: victim at vx facing right, bent forward; helper behind him, one hand across his chest,
    the other striking between his shoulder blades."""
    n, ph = n_ph
    jolt = 4 * math.exp(-12 * max(0, ph - 0.68)) if (n > 0 and ph > 0.68) else 0.0
    vl = 36 + jolt; vh = stand_hip(vx, s); hh = (vx - 118 * s / SA, vh[1])
    ch = point(vh, s, 1, vl, 40, -76); ub = point(vh, s, 1, vl, *UPPER_BACK)
    rest = (ub[0] - 70 * s / SA, ub[1] - 150 * s / SA)
    hand = blow_hand(rest, (ub[0] - 6, ub[1] - 4), ph) if n > 0 else rest
    kw = dict(facing=1, lean=6, hands=(ch, hand), bend=(1, -1))
    figure(c, hh, s * 1.04, t, a, parts="back", **kw)
    figure(c, vh, s, t, a, facing=1, lean=vl, fear=0.8, red=red, hands=throat_hands(vh, s, 1, vl) if red > 0.3 else (None, None))
    figure(c, hh, s * 1.04, t, a, parts="front", **kw)
    if n > 0 and ph > 0.62: impact(c, ub, 1 - seg(ph, 0.62, 1.0), YEL, s / SA)
    return ub, point(vh, s, 1, vl, *MOUTH)


def thrusts(c, vx, t, n_ph=(0, 0.0), s=SA, red=0.8, a=1.0, fist_k=1.0):
    """Side view: helper behind, arms round the victim, fist above the navel; quick pulls in and up."""
    n, ph = n_ph
    p = thrust_k(ph) if n > 0 else 0.0
    vl = 14 + 10 * p; vh = stand_hip(vx, s); vh = (vh[0], vh[1] - 6 * p * s)
    hh = (vx - 104 * s / SA, stand_hip(vx, s)[1])
    b = point(vh, s, 1, vl, 30, -60)
    fist = (b[0] - 22 * p * s, b[1] - 18 * p * s)
    hands = (fist, (fist[0] - 4, fist[1] + 6)) if fist_k > 0 else (None, None)
    kw = dict(facing=1, lean=10 + 6 * p, hands=hands, fist=(True, True), bend=(-1, -1))
    figure(c, hh, s * 1.1, t, a, parts="back", arm_len=60, **kw)
    figure(c, vh, s, t, a, facing=1, lean=vl, fear=0.8, red=red, hands=throat_hands(vh, s, 1, vl) if red > 0.3 else (None, None))
    figure(c, hh, s * 1.1, t, a, parts="front", arm_len=60, **kw)
    if p > 0.2:
        arrow(c, fist[0] + 60, fist[1] + 70, fist[0] + 16, fist[1] + 10, YEL, 7, p, head=18)
    return point(vh, s, 1, vl, *MOUTH)


def airway(c, x, y, s, t, a=1.0, block=0.0, push=0.0, out=0.0, flow=0.0, cough=0.0, body=True, red=0.0):
    """X-ray of HIM: his head and torso outline with the mouth, windpipe, two lungs, the diaphragm under them and
    the bite in the windpipe. push 0..1 lifts the diaphragm; out 0..1 shoots the bite up and out of the mouth."""
    S = lambda px, py: (x + px * s, y + py * s)
    if body:
        bd = skia.Path(); bd.moveTo(*S(-46, -300)); bd.lineTo(*S(-50, -250)); bd.quadTo(*S(-300, -240), *S(-320, -150))
        bd.lineTo(*S(-300, 440)); bd.lineTo(*S(300, 440)); bd.lineTo(*S(320, -150)); bd.quadTo(*S(300, -240), *S(50, -250)); bd.lineTo(*S(46, -300))
        fill(c, bd, (18, 26, 40), 0.85 * a); stroke(c, bd, (120, 150, 190), 4, 0.8 * a, glow=0.4)
    hc = S(0, -420)
    if red > 0: glow_blob(c, hc[0], hc[1], 200 * s, RED, 0.5 * red * a)
    hd = skia.Path(); hd.addCircle(hc[0], hc[1], 120 * s)
    fill(c, hd, (18, 26, 40), 0.85 * a); stroke(c, hd, (120, 150, 190), 4, 0.8 * a, glow=0.4)
    for off in (-36, 36): c.drawCircle(*S(off, -440), 11 * s, skia.Paint(AntiAlias=True, Color=col((200, 215, 235), 0.8 * a)))
    mp = skia.Path(); mp.moveTo(*S(-30, -360)); mp.quadTo(*S(0, -345), *S(30, -360)); stroke(c, mp, (200, 215, 235), 4, 0.7 * a, glow=0)
    tr = line(S(-20, -350), S(-20, -60)); tr2 = line(S(20, -350), S(20, -60))
    stroke(c, tr, WHITE, 6, a, glow=0.4); stroke(c, tr2, WHITE, 6, a, glow=0.4)
    sq = 1 - 0.28 * push
    for sg in (-1, 1):
        lg = skia.Path(); cx_, cy_ = S(sg * 150, 90 - 40 * push)
        lg.addOval(skia.Rect.MakeLTRB(cx_ - 120 * s, cy_ - 170 * s * sq, cx_ + 120 * s, cy_ + 170 * s * sq))
        fill(c, lg, (30, 50, 70), 0.6 * a); stroke(c, lg, CYAN, 6, a, glow=0.7)
        stroke(c, line(S(0, -60), S(sg * 120, 20)), WHITE, 5, a, glow=0.3)
        for j in range(14):                                  # the air that always stays in the lungs
            hx_ = (math.sin(j * 12.9898 + sg * 3.1) * 43758.5453) % 1.0; hy_ = (math.sin(j * 78.233 + sg * 1.7) * 12543.17) % 1.0
            px = cx_ + (hx_ - 0.5) * 170 * s; py = cy_ + (hy_ - 0.5) * 230 * s * sq
            px += 4 * s * math.sin(t * 3 + j); py += 4 * s * math.cos(t * 2.6 + j)
            c.drawCircle(px, py, 7 * s, skia.Paint(AntiAlias=True, Color=col(CYAN, 0.7 * a)))
    dy = 290 - 120 * push
    p0 = S(-300, 300); p1 = S(0, dy - 60); p2 = S(300, 300); dp = skia.Path(); dp.moveTo(*p0); dp.quadTo(p1[0], p1[1], p2[0], p2[1])
    stroke(c, dp, ORANGE, 10, a, glow=0.9)
    if push > 0:
        for sg in (-1, 1): arrow(c, *S(sg * 180, 410), *S(sg * 180, 310 - 60 * push), YEL, 8, a * push, head=20)
    if flow > 0 or cough > 0 or out > 0:
        sp = 1.0 + 3 * max(cough, out)
        for j in range(6):
            ph = (t * sp + j / 6) % 1.0; yy = lerp(-60, -350, ph)
            c.drawCircle(*S(0, yy), 8 * s, skia.Paint(AntiAlias=True, Color=col(CYAN, a * max(flow, cough, out) * (1 - 0.6 * ph))))
    fy = lerp(-230, -620, eout(out)); fx = lerp(0, 200, eout(out))
    if block > 0 or out > 0:
        fp = S(fx, fy); c.drawCircle(fp[0], fp[1], 26 * s, skia.Paint(AntiAlias=True, Color=col(FOOD, a * (1 - seg(out, 0.85, 1.0)))))
        glow_blob(c, fp[0], fp[1], 50 * s, FOOD, 0.5 * a * (1 - seg(out, 0.85, 1.0)))


def bottle(c, x, y, s, t, k, a=1.0):
    """Bottle under pressure: the cork flies (k 0..1)."""
    b = skia.Path(); b.moveTo(x - 80 * s, y); b.lineTo(x - 80 * s, y - 260 * s); b.quadTo(x - 80 * s, y - 330 * s, x - 30 * s, y - 380 * s)
    b.lineTo(x - 30 * s, y - 470 * s); b.lineTo(x + 30 * s, y - 470 * s); b.lineTo(x + 30 * s, y - 380 * s)
    b.quadTo(x + 80 * s, y - 330 * s, x + 80 * s, y - 260 * s); b.lineTo(x + 80 * s, y); b.close()
    stroke(c, b, WHITE, 7, a)
    for j in range(8):
        px = x + (((j * 0.618) % 1.0) - 0.5) * 110 * s; py = y - (40 + ((j * 0.382) % 1.0) * 200) * s
        c.drawCircle(px + 3 * math.sin(t * 9 + j), py, 6 * s, skia.Paint(AntiAlias=True, Color=col(CYAN, 0.7 * a * (1 - k))))
    cy = y - 490 * s - 400 * eout(k) * s
    ck = skia.Path(); ck.addRoundRect(skia.Rect.MakeLTRB(x - 26 * s, cy - 40 * s, x + 26 * s, cy + 30 * s), 10 * s, 10 * s)
    fill(c, ck, FOOD, a); glow_blob(c, x, cy, 60 * s, FOOD, 0.4 * a)
    if k > 0:
        for j in range(6):
            an = math.radians(-90 + (j - 2.5) * 12); r = 60 + 300 * k
            stroke(c, line((x + 40 * math.cos(an) * s, y - 470 * s + 40 * math.sin(an) * s), (x + r * math.cos(an) * s, y - 470 * s + r * math.sin(an) * s)), CYAN, 5, a * (1 - k * 0.6), glow=0.8)


def torso(c, x, y, s, t, a=1.0):
    """Front close-up of his belly: neck, ribs, navel."""
    bd = skia.Path(); bd.moveTo(x - 70 * s, y - 470 * s); bd.lineTo(x - 70 * s, y - 420 * s); bd.quadTo(x - 300 * s, y - 410 * s, x - 300 * s, y - 300 * s)
    bd.quadTo(x - 320 * s, y, x - 260 * s, y + 420 * s); bd.lineTo(x + 260 * s, y + 420 * s); bd.quadTo(x + 320 * s, y, x + 300 * s, y - 300 * s)
    bd.quadTo(x + 300 * s, y - 410 * s, x + 70 * s, y - 420 * s); bd.lineTo(x + 70 * s, y - 470 * s)
    glow_blob(c, x, y, 500 * s, WHITE, 0.08 * a); fill(c, bd, (24, 25, 32), a); stroke(c, bd, WHITE, 6, a)
    for sg in (-1, 1):
        for j in range(4):
            rb = skia.Path(); rb.moveTo(x, y - 330 * s + j * 50 * s); rb.quadTo(x + sg * 150 * s, y - 300 * s + j * 50 * s, x + sg * 250 * s, y - 210 * s + j * 50 * s)
            stroke(c, rb, DIM, 5, a, glow=0.2)
    c.drawCircle(x, y + 110 * s, 12 * s, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))


def fist_front(c, x, y, s, a=1.0, color=WHITE):
    """A fist seen from the front, thumb side up (as placed on the belly)."""
    fs = skia.Path(); fs.addRoundRect(skia.Rect.MakeLTRB(x - 72 * s, y - 50 * s, x + 72 * s, y + 50 * s), 34 * s, 34 * s)
    c.drawPath(fs, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=8, Color=col(R.BGC, a))); fill(c, fs, color, a)
    for k in range(1, 4): stroke(c, line((x - 72 * s + 36 * k * s, y - 46 * s), (x - 72 * s + 36 * k * s, y - 10 * s)), R.BGC, 4, a, glow=0)


def phone_small(c, x, y, s, a=1.0):
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x - 14 * s, y - 28 * s, x + 14 * s, y + 28 * s), 6 * s, 6 * s)
    fill(c, b, (16, 17, 22), a); stroke(c, b, CYAN, 4, a, glow=0.8)


# ------------------------------------------------------------------ shots
AX, BX = 560, 1360                 # seats of A (the one who chokes, faces right) and B (faces left)


def dinner(c, t, ua, red, bx_look=0.0, b_lean=0.0, b_hands=None, cough=0.0):
    """Wide table shot. ua = 0 eating, 1 hands at the throat."""
    floor(c); chair(c, AX, 1); chair(c, BX, -1); table(c, t)
    hip = (AX, SEAT - 4); lean = 8 * ua
    eat = eating(hip, SA, 1, 0, t, 0.0, (700, TOP))
    th = throat_hands(hip, SA, 1, lean)
    hands = ((lerp(690, th[0][0], ua), lerp(TOP - 10, th[0][1], ua)), (lerp(eat[0], th[1][0], ua), lerp(eat[1], th[1][1], ua)))
    seated(c, AX, 1, t, lean=lean, head_tilt=-12 * ua, hands=hands, fear=ua, red=red)
    bh = b_hands or ((1230, TOP - 10), eating((BX, SEAT - 4), SA, -1, 0, t, 1.7, (1220, TOP)))
    seated(c, BX, -1, t, lean=b_lean, hands=bh, fear=bx_look * 0.4)
    return hip


def shot(c, i, u, d, t):
    def C(s, t0=0.0, t1=None, color=WHITE, px=96, y=112): cap(c, s, u, t0, (d - 0.22) if t1 is None else t1, color, px, y)
    c.save()
    if i == 0:                                   # eating together, then he goes silent: hands at the throat
        wa = wt(0, "وفجأة", 0.8)
        cam(c, lerp(1.05, 1.3, seg(u, 0, d)), lerp(CX, 820, seg(u, wa, d)), 700, t=t)
        k = smooth(seg(u, wa, wa + 0.35))
        bk = seg(u, wa + 0.4, wa + 0.8)
        dinner(c, t, k, seg(u, wa, wa + 1.2), bx_look=bk, b_lean=-6 * bk,
               b_hands=None if bk == 0 else ((1230, TOP - 10), (lerp(1180, 1200, bk), lerp(TOP - 60, 720, bk))))
    elif i == 1:                                 # close on him: both hands at the throat, the face going red
        hip = (AX, SEAT - 4)
        cam(c, lerp(2.0, 2.15, seg(u, 0, d)), AX + 60, SEAT - 190, shake=2.5, t=t)
        floor(c); chair(c, AX, 1); table(c, t)
        lean = 8 + 3 * math.sin(t * 5)
        seated(c, AX, 1, t, lean=lean, head_tilt=-14, hands=throat_hands(hip, SA, 1, lean), fear=1.0, red=0.7 + 0.3 * seg(u, 0, d))
    elif i == 2:                                 # not a sound: the friend leans in
        cam(c, lerp(1.45, 1.55, seg(u, 0, d)), 960, 680, t=t)
        k = seg(u, 0.2, 1.0)
        hip = dinner(c, t, 1.0, 1.0, bx_look=1.0, b_lean=-22 * k,
                     b_hands=((1230, TOP - 10), (lerp(1220, 960, eout(k)), lerp(TOP - 30, 690, eout(k)))))
        m = point(hip, SA, 1, 8, *MOUTH)
        for j in range(3):
            stroke(c, circle(m[0] + 10, m[1], 40 + 40 * j), DIM, 3, 0.5, glow=0, dash=(10, 14), phase=t * 20)
        xmark(c, m[0] + 150, m[1] - 70, 40, seg(u, 0.4, 0.7), 1.0, w=8)
    elif i == 3:                                 # minutes: the clock runs on him
        hip = (AX, SEAT - 4)
        cam(c, 1.6, AX + 280, SEAT - 230, shake=1.5, t=t)
        floor(c); chair(c, AX, 1); table(c, t)
        lean = 10 + 3 * math.sin(t * 5)
        seated(c, AX, 1, t, lean=lean, head_tilt=-14, hands=throat_hands(hip, SA, 1, lean), fear=1.0, red=1.0)
        ring(c, AX + 480, SEAT - 250, 130, 1 - seg(u, 0.0, d + 3), "", RED, 1.0)
        tx(c, "دقايق", AX + 480, SEAT - 250, 56, RED, seg(u, 0.1, 0.4), 1, maxw=240)
    elif i in (4, 5, 6):                         # is he coughing? coughing = air still passes; let him cough
        cam(c, lerp(1.25, 1.32, seg(u, 0, d)), 900, 690, t=t)
        floor(c); chair(c, 640, 1)
        hip = (640, SEAT - 4)
        cg = 0.0 if i == 4 else 1.0
        beat = abs(math.sin(t * math.pi * 1.3)) ** 6 * cg
        out = seg(u, 0.55 * d, 0.55 * d + 0.8) if i == 6 else 0.0
        lean = 10 + 24 * beat * (1 - out)
        m = point(hip, SA, 1, lean, *MOUTH)
        red = 0.6 * (1 - out)
        if i == 4: hands = throat_hands(hip, SA, 1, lean)
        else: hands = ((m[0] - 20, m[1] + 60), (m[0] + 6, m[1] + 8))
        seated(c, 640, 1, t, lean=lean, head_tilt=-10, hands=hands, fear=0.6 * (1 - out), red=red, fist=(False, True))
        puffs(c, m, 1, t, beat * (1 - out) if i > 4 else 0.0)
        bx = 1180 if i < 6 else 1240
        bhip = stand_hip(bx); sh = point(hip, SA, 1, lean, 10, -100)
        if i == 4:
            figure(c, bhip, SA, t, facing=-1, lean=14, head_tilt=-12 + 6 * math.sin(t * 2), hands=((sh[0] + 10, sh[1]), None))
        elif i == 5:
            figure(c, bhip, SA, t, facing=-1, lean=4)
            # inset: inside his chest the air still moves
            c.restore(); c.save()
            ik_ = seg(u, 0.3, 0.6)
            fr = skia.Path(); fr.addRoundRect(skia.Rect.MakeLTRB(1420, 260, 1840, 860), 24, 24)
            fill(c, fr, (10, 12, 18), 0.94 * ik_); stroke(c, fr, CYAN, 4, 0.8 * ik_, glow=0.5)
            c.save(); c.clipPath(fr, doAntiAlias=True); airway(c, 1630, 600, 0.5, t, a=ik_, block=0.4, cough=0.4 + 0.6 * beat); c.restore()
        else:
            pk = seg(u, 0.2, 0.6)
            sp = point(bhip, SA, -1, 0, 40, -90)
            figure(c, bhip, SA, t, facing=-1, lean=-4, hands=((sp[0] + 50 * pk, sp[1] - 10), (sp[0] - 60 * pk, sp[1] + 10)))
            flying_food(c, m, 1, out)
            check(c, 900, 420, 50, seg(u, 0.55 * d + 0.6, 0.55 * d + 1.0))
    elif i == 7:                                 # don't strike his back while he coughs
        cam(c, lerp(1.3, 1.36, seg(u, 0, d)), 800, 690, t=t)
        floor(c); chair(c, 760, 1)
        hip = (760, SEAT - 4)
        beat = abs(math.sin(t * math.pi * 1.3)) ** 6
        lean = 10 + 22 * beat; m = point(hip, SA, 1, lean, *MOUTH)
        seated(c, 760, 1, t, lean=lean, head_tilt=-10, hands=((m[0] - 20, m[1] + 60), (m[0] + 6, m[1] + 8)), fist=(False, True), fear=0.5, red=0.5)
        puffs(c, m, 1, t, beat)
        bhip = stand_hip(470); ub = point(hip, SA, 1, lean, *UPPER_BACK)
        up = (ub[0] - 60, ub[1] - 180)
        k = seg(u, 0.1, 0.4); stop = seg(u, 0.45, 0.6); back_ = seg(u, 0.75, 1.1)
        hx = lerp(lerp(bhip[0] + 40, up[0], k), ub[0] - 70, 0.5 * stop * (1 - back_)); hy = lerp(lerp(bhip[1] - 60, up[1], k), up[1] + 40, stop * (1 - back_))
        hy = lerp(hy, bhip[1] - 40, back_)
        figure(c, bhip, SA, t, facing=1, lean=8, hands=(None, (hx, hy)), bend=(1, -1))
        xmark(c, lerp(up[0], ub[0], 0.5), lerp(up[1], ub[1], 0.5), 80, seg(u, 0.4, 0.6), 1.0, w=14)
    elif i == 8:                                 # no cough, no voice, no breath
        cam(c, lerp(1.2, 1.26, seg(u, 0, d)), 980, 640, t=t)
        floor(c)
        hip = stand_hip(720); lean = 6 + 3 * math.sin(t * 6)
        figure(c, hip, SA, t, facing=1, lean=lean, head_tilt=-16, hands=throat_hands(hip, SA, 1, lean), fear=1.0, red=1.0)
        for j, lab in enumerate(("كحة", "كلام", "نفس")):
            k = seg(u, 0.25 + 0.55 * j, 0.5 + 0.55 * j)
            tx(c, lab, 1250, 420 + 130 * j, 64, WHITE, k, 1, maxw=260); xmark(c, 1100, 420 + 130 * j, 34, seg(u, 0.4 + 0.55 * j, 0.6 + 0.55 * j), 1.0, w=9)
    elif i == 9:                                 # x-ray: the bite closes the whole way
        k = seg(u, 0, 0.6)
        cam(c, lerp(1.0, 1.06, seg(u, 0, d)), CX, 600, t=t); floor(c)
        airway(c, CX, 690, 0.9, t, block=1.0, red=1.0 - 0.3 * k)
        if u > 0.6: xmark(c, CX + 140, 690 - 0.9 * 200, 36, seg(u, 0.6, 0.9), 1.0, w=7)
    elif i in (10, 11, 12):                      # the lungs never empty: that air is the weapon
        cam(c, lerp(1.0, 1.05, seg(u, 0, d)), CX, 600, t=t); floor(c)
        breathe = 0.5 + 0.5 * math.sin(t * 2.4) if i == 11 else 0.0
        airway(c, CX, 690, 0.9, t, block=0.0 if i == 11 else 1.0, push=0.35 * breathe, flow=breathe if i == 11 else 0.0)
        if i == 10:
            for sg in (-1, 1): ring(c, CX + sg * 150 * 0.9, 690 + 90 * 0.9, 150, seg(u, 0.3, 1.2), "", CYAN, seg(u, 0.2, 0.4))
        if i == 12: glow_blob(c, CX, 770, 360, CYAN, 0.25 + 0.1 * math.sin(t * 4))
    elif i == 13:                                # the diaphragm
        cam(c, lerp(1.1, 1.18, seg(u, 0, d)), CX, 760, t=t); floor(c)
        airway(c, CX, 690, 0.9, t, block=1.0)
        w = wt(13, "الحجاب", 1.4); k = seg(u, w, w + 0.3)
        tx(c, "الحجاب الحاجز", CX, 1010, 60, ORANGE, k, k, maxw=600)
    elif i == 14:                                # push it up fast: the air is squeezed
        cam(c, 1.0, CX, 560, t=t); floor(c)
        p = smooth(seg(u, 0.4, 1.0))
        airway(c, CX, 690, 0.9, t, block=1.0, push=p)
        fist_front(c, CX, 690 + 0.9 * lerp(400, 330, p), 1.1)
    elif i == 15:                                # out in one go, like a cork
        cam(c, 1.0, CX, 560, t=t); floor(c)
        w = wt(15, "فلينة", 1.4)
        airway(c, CX + 260, 690, 0.85, t, block=1.0, push=1.0, out=seg(u, 0.2, 0.9))
        bottle(c, 520, 930, 0.85, t, seg(u, w, w + 0.6), a=seg(u, w - 0.4, w))
    elif i == 16:                                # and it shoves the bite out
        cam(c, 1.0, CX, 560, t=t); floor(c)
        airway(c, CX, 690, 0.9, t, push=1.0 - seg(u, 0.4, 1.0), out=1.0, flow=0.6)
        check(c, CX + 380, 300, 50, seg(u, 0.6, 1.0))
    elif i == 17:                                # 1: call the ambulance (123) or have someone call
        cam(c, lerp(1.3, 1.36, seg(u, 0, d)), 930, 720, t=t); floor(c)
        ah = stand_hip(470); lean = 8 + 3 * math.sin(t * 6)
        figure(c, ah, SA, t, facing=1, lean=lean, head_tilt=-16, hands=throat_hands(ah, SA, 1, lean), fear=1.0, red=1.0)
        bh = stand_hip(860); kp = seg(u, 0.25 * d, 0.25 * d + 0.4)
        figure(c, bh, SA, t, facing=1, lean=4, hands=(None, (lerp(bh[0] + 30, bh[0] + 160, kp), lerp(bh[1] - 40, bh[1] - 150, kp))))
        ch = stand_hip(1380); kc = seg(u, 0.35 * d, 0.35 * d + 0.5)
        ear = point(ch, SA, -1, 0, *EAR)
        hnd = (lerp(ch[0] - 30, ear[0] - 6, kc), lerp(ch[1] - 30, ear[1] + 18, kc))
        figure(c, ch, SA, t, facing=-1, hands=(None, hnd))
        phone_small(c, hnd[0], hnd[1] - 6, 1.6)
        if kc > 0.9:
            for j in range(2):
                ph = (t * 1.6 + j / 2) % 1.0; r = 40 + 70 * ph
                arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(hnd[0] - r, hnd[1] - r, hnd[0] + r, hnd[1] + r), 150, 70); stroke(c, arc, CYAN, 5, 1 - ph, glow=0.8)
        w = wt(17, "مية", 1.4); k = seg(u, w, w + 0.3)
        tx(c, ar_num(123), 1180, 450, 120, GREEN, k, k, maxw=500)
    elif i == 18:                                # 2: stand behind him, bend him forward
        cam(c, lerp(1.6, 1.68, seg(u, 0, d)), 900, 730, t=t); floor(c)
        vh = stand_hip(980); k = smooth(seg(u, 0.15 * d, 0.6 * d)); lean_k = smooth(seg(u, 0.55 * d, 0.9 * d))
        vl = 6 + 30 * lean_k
        hx = lerp(560, 980 - 118, k)
        hh = stand_hip(hx); ch = point(vh, SA, 1, vl, 40, -76)
        fh = (lerp(hx + 20, ch[0], lean_k * 0 + seg(u, 0.5 * d, 0.6 * d)), lerp(hh[1] - 30, ch[1], seg(u, 0.5 * d, 0.6 * d)))
        figure(c, hh, SA * 1.04, t, facing=1, lean=6, hands=(fh, None), feet=walk_feet(hx, SA, t, 1 - seg(u, 0.55 * d, 0.6 * d)) if k < 1 else (None, None), parts="back")
        figure(c, vh, SA, t, facing=1, lean=vl, fear=0.8, red=0.9, hands=throat_hands(vh, SA, 1, vl))
        figure(c, hh, SA * 1.04, t, facing=1, lean=6, hands=(fh, None), parts="front")
        if lean_k > 0.05:
            a0 = point(vh, SA, 1, 6, 0, -230); a1 = point(vh, SA, 1, vl, 0, -230)
            arc = skia.Path(); arc.moveTo(*a0); arc.quadTo(a1[0] - 10, a0[1], a1[0], a1[1]); stroke(c, arc, GREEN, 6, lean_k, glow=0.8)
    elif i == 19:                                # five back blows with the heel of the hand between the shoulder blades
        cam(c, lerp(1.6, 1.68, seg(u, 0, d)), 900, 730, t=t); floor(c)
        n_ph = pulses(u, 0.35, d - 0.2, 5)
        back_blows(c, 980, t, n_ph)
        if n_ph[0] > 0: tx(c, ar_num(n_ph[0]) + " / " + ar_num(5), 1180, 540, 56, YEL, 1.0, 1, maxw=400)
    elif i in (20, 21):                          # 3: fist above the navel, below the ribs; the other hand over it
        cam(c, 1.0, CX, 560, t=t); floor(c)
        x0, y0 = CX - 140, 700
        torso(c, x0, y0, 1.0, t)
        fy = y0 + 20
        if i == 20:
            k = seg(u, 0.25 * d, 0.6 * d)
            R.forearm(c, (x0 + 420, fy + 260), (lerp(x0 + 420, x0 + 60, eout(k)), lerp(fy + 200, fy + 10, eout(k))), 1.3, cup=1.0)
            tx(c, "السرة", x0 + 470, y0 + 110, 50, DIM, seg(u, 0.1, 0.4), 1, maxw=260)
            tx(c, "الضلوع", x0 + 470, y0 - 240, 50, DIM, seg(u, 0.1, 0.4), 1, maxw=260)
            stroke(c, line((x0 + 330, y0 - 240), (x0 + 220, y0 - 200)), DIM, 3, seg(u, 0.1, 0.4), glow=0)
            stroke(c, line((x0 + 410, y0 + 110), (x0 + 20, y0 + 110)), DIM, 3, seg(u, 0.1, 0.4), glow=0)
            if k >= 1: fist_front(c, x0, fy, 0.9, 1.0, YEL)
        else:
            k = seg(u, 0.2 * d, 0.6 * d)
            R.forearm(c, (x0 + 420, fy + 260), (x0 + 60, fy + 10), 1.3, cup=1.0)
            fist_front(c, x0, fy, 0.9, 1.0, YEL)
            R.forearm(c, (x0 - 420, fy + 260), (lerp(x0 - 420, x0 - 70, eout(k)), lerp(fy + 220, fy + 6, eout(k))), 1.3, cup=0.9)
    elif i in (22, 23):                          # pull in and up, fast, five times; then keep going 5 and 5
        cam(c, lerp(1.6, 1.68, seg(u, 0, d)), 900, 730, t=t); floor(c)
        if i == 22:
            n_ph = pulses(u, 0.3, d - 0.15, 5)
            thrusts(c, 940, t, n_ph)
            if n_ph[0] > 0: tx(c, ar_num(n_ph[0]) + " / " + ar_num(5), 1180, 540, 56, YEL, 1.0, 1, maxw=400)
        else:
            per = (d - 1.4) / 2.0
            done = seg(u, d - 1.3, d - 0.4)
            if u < per: m = back_blows(c, 980, t, pulses(u, 0.0, per, 5))[1]; lab = "ضهر"
            elif u < 2 * per: m = thrusts(c, 940, t, pulses(u, per, 2 * per, 5)); lab = "بطن"
            else: m = thrusts(c, 940, t, (0, 0.0), red=0.8 * (1 - done)); lab = ""
            if lab: tx(c, ar_num(5) + " " + lab, 1180, 540, 56, YEL, 1.0, 1, maxw=400)
            flying_food(c, m, 1, done)
            check(c, 1180, 540, 40, seg(u, d - 0.5, d - 0.2))
    elif i == 24:                                # alone: no one around
        cam(c, lerp(1.4, 1.48, seg(u, 0, d)), 980, 720, t=t); floor(c)
        chair(c, 1220, 1)
        f = 1 if (int(u / 0.7) % 2 == 0) else -1
        ah = stand_hip(820); lean = 6 + 3 * math.sin(t * 6)
        figure(c, ah, SA, t, facing=f, lean=lean, head_tilt=-14, hands=throat_hands(ah, SA, f, lean), fear=1.0, red=1.0)
    elif i == 25:                                # lean the belly on a chair back and thrust down hard
        cam(c, lerp(1.5, 1.56, seg(u, 0, d)), 1120, 740, t=t); floor(c)
        cxh = 1220
        n_ph = pulses(u, 0.4, d - 0.15, 4); p = thrust_k(n_ph[1]) if n_ph[0] > 0 else 0.0
        vl = lerp(10, 58, smooth(seg(u, 0.0, 0.4))) + 8 * p
        top_ = (cxh - 66, SEAT - 170)
        # place the hip so that the belly rests on the chair-back top
        b0 = point((0, 0), SA, 1, vl, 30, -60)
        hip = (top_[0] - b0[0], top_[1] - b0[1] + 10 + 14 * p)
        hip = (hip[0], min(hip[1], FLR - LEG * SA))
        seat_edge = (cxh + 10, SEAT - 4)
        figure(c, hip, SA, t, facing=1, lean=vl, head_tilt=10, hands=(seat_edge, (seat_edge[0] + 20, seat_edge[1])), fear=0.8, red=0.9,
               feet=((hip[0] - 40, FLR), (hip[0] - 20, FLR)))
        chair(c, cxh, 1)
        if p > 0.2: arrow(c, hip[0] - 40, top_[1] - 140, top_[0], top_[1] - 20, YEL, 8, p, head=22)
    elif i == 26:                                # a baby under one year
        cam(c, lerp(1.6, 1.7, seg(u, 0, d)), 940, 720, t=t); floor(c)
        ah = stand_hip(820)
        bx, by = 975, ah[1] - 95
        R.baby(c, bx, by, 1.5, t, 1.0, ang=70, face=-1, red=0.8, kick=1.0, side=True)
        under = R.baby_point(bx, by, 1.5, 70, 30, 10); bk = R.baby_point(bx, by, 1.5, 70, 0, 50)
        figure(c, ah, SA, t, facing=1, lean=8, hands=(under, bk), fear=0.6)
    elif i == 27:                                # don't press on his belly
        cam(c, 1.0, CX, 560, t=t); floor(c)
        R.infant_hold(c, 1040, 640, 1.2, t, red=0.7)
        k = seg(u, 0.1, 0.45); r_ = seg(u, 0.7, 1.1)
        fx = lerp(lerp(1300, 900, eout(k)), 1300, r_); fy = 400
        R.forearm(c, (fx + 520, fy - 140), (fx + 40, fy - 10), 1.0, cup=1.0)
        xmark(c, 920, 470, 90, seg(u, 0.4, 0.6), 1.0, w=14)
    elif i == 28:                                # face-down along your forearm, gentle blows on the back
        cam(c, 1.0, CX, 560, t=t); floor(c)
        top = seg(u, 0.0, 0.16 * d); turn = smooth(seg(u, 0.18 * d, 0.34 * d)); tilt = 16 * smooth(seg(u, 0.34 * d, 0.44 * d))
        under = 1 - seg(u, 0.4 * d, 0.5 * d)
        bp = R.infant_hold(c, 1040, 660, 1.25, t, turn=turn, top=top, tilt=tilt, under=under, red=0.6 * (1 - seg(u, 0.85 * d, d)))
        if u > 0.48 * d:
            n, ph = pulses(u, 0.5 * d, d - 0.25, 5)
            lift = 1 - math.sin(math.pi * seg(ph, 0.55, 0.95)) if n > 0 else 1.0
            lift = 1 - (1 - lift)
            hk = seg(u, 0.46 * d, 0.52 * d)
            hx, hy = bp[0] - 30, bp[1] - 40 - 150 * (1 - seg(ph, 0.5, 0.7) * (1 - seg(ph, 0.8, 1.0))) - 300 * (1 - hk)
            R.forearm(c, (hx - 520, hy - 260), (hx - 70, hy - 4), 1.25, hk, cup=0.0); R.palm(c, hx - 50, hy, 1.25, hk, ang=12)
            if n > 0 and 0.62 < ph < 0.95: impact(c, (bp[0], bp[1] - 10), 1 - seg(ph, 0.62, 0.95), CYAN, 0.8)
            if n > 0: tx(c, ar_num(n) + " / " + ar_num(5), 1560, 330, 70, CYAN, 1.0, 1, maxw=300)
    elif i in (29, 30):                          # the air in his chest saves him; push it the right way
        cam(c, lerp(1.0, 1.05, seg(u, 0, d)), CX, 600, t=t); floor(c)
        if i == 29:
            airway(c, CX, 690, 0.9, t, block=1.0, red=0.6)
            glow_blob(c, CX, 770, 360, CYAN, 0.22 + 0.1 * math.sin(t * 4))
        else:
            p = smooth(seg(u, 0.15, 0.7))
            airway(c, CX, 690, 0.9, t, push=p, out=seg(u, 0.45, 1.2), block=1.0, flow=0.5)
            fist_front(c, CX, 690 + 0.9 * lerp(400, 330, p), 1.1)
            arrow(c, CX + 380, 980, CX + 380, 520, GREEN, 12, seg(u, 0.2, 0.5), head=30)
    elif i == 31:                                # five on the back, five on the belly
        cam(c, 1.0, CX, 560, t=t); floor(c)
        wa, wb = wt(31, "خمسة", 0.1), wt(31, "البطن", 1.4)
        k1, k2 = seg(u, wa, wa + 0.3), seg(u, wb - 0.4, wb)
        stroke(c, line((CX, 300), (CX, 1000)), DIM, 3, 0.6, glow=0)
        back_blows(c, 1420, t, pulses((u - wa) % 2.0, 0.0, 1.9, 5) if k1 > 0 else (0, 0.0), a=k1 * 0.7 + 0.3)
        thrusts(c, 500, t, pulses((u - wb) % 2.0, 0.0, 1.9, 5) if k2 > 0 else (0, 0.0), a=k2 * 0.7 + 0.3)
        tx(c, ar_num(5) + " ضهر", 1400, 330, 80, YEL, k1, k1, maxw=400)
        tx(c, ar_num(5) + " بطن", 480, 330, 80, GREEN, k2, k2, maxw=400)
    else:                                        # brand + follow (last film of the run): both fine at the table
        cam(c, lerp(1.1, 1.0, eout(seg(u, 0, 0.8))), CX, 600, t=t)
        dinner(c, t, 0.0, 0.0)
    c.restore()

    # ================= words =================
    if i == 0: C("انتوا بتاكلوا… وفجأة سكت", -1.0, px=100)
    elif i == 1: C("إيده على رقبته… ووشه بيحمر", 0.0, color=RED, px=98)
    elif i == 2: C("ومش طالع منه ولا صوت", 0.0, color=RED, px=104)
    elif i == 3: C("قدامك دقايق قليلة", 0.0, color=RED, px=108)
    elif i == 4: C("أول سؤال: هو بيكح؟", 0.0, color=YEL, px=106)
    elif i == 5: C("لو بيكح أو بيتكلم… الهوا لسه بيعدي", 0.0, color=CYAN, px=90)
    elif i == 6: C("سيبه يكح… الكحة أقوى حاجة تطلع اللقمة", 0.0, color=GREEN, px=86)
    elif i == 7: C("ما تضربش على ضهره وهو بيكح", 0.0, color=RED, px=98)
    elif i == 8: C("بس لو مش بيكح ومش بيتكلم ومش بيتنفس", 0.0, color=RED, px=86)
    elif i == 9: C("يبقى اللقمة قافلة الطريق كله", 0.0, color=RED, px=98)
    elif i == 10: C("الرئة عمرها ما بتفضى خالص", 0.0, color=CYAN, px=100)
    elif i == 11: C("حتى بعد ما تطلع نفسك… فيها هوا كتير", 0.0, color=CYAN, px=90)
    elif i == 12: C("والهوا ده هو سلاحك", 0.0, color=YEL, px=108)
    elif i == 13: C("تحت الرئة عضلة كبيرة: الحجاب الحاجز", 0.0, color=ORANGE, px=90)
    elif i == 14: C("زقها لفوق بسرعة… الهوا يتضغط", 0.0, color=YEL, px=96)
    elif i == 15: C("ويطلع مرة واحدة… زي فلينة إزازة", 0.0, color=ORANGE, px=94)
    elif i == 16: C("وبيزق اللقمة برّه", 0.0, color=GREEN, px=108)
    elif i == 17: tx(c, "١", 1740, 300, 240, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("اطلب الإسعاف… أو خلي حد يطلبه", 0.3, color=YEL, px=94)
    elif i == 18: tx(c, "٢", 1740, 300, 240, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("اقف وراه… وميله لقدام", 0.3, color=GREEN, px=100)
    elif i == 19: C("خمس ضربات بكف إيدك بين لوحين كتفه", 0.0, color=YEL, px=90)
    elif i == 20: tx(c, "٣", 1740, 300, 240, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("قبضة إيدك فوق سرته… تحت ضلوعه", 0.3, color=GREEN, px=92)
    elif i == 21: C("وامسكها بإيدك التانية", 0.0, color=GREEN, px=104)
    elif i == 22: C("واسحب لجوه ولفوق بسرعة… خمس مرات", 0.0, color=YEL, px=90)
    elif i == 23: C("وكمل خمسة وخمسة لحد ما اللقمة تطلع", 0.0, color=GREEN, px=88)
    elif i == 24: C("ولو انت اللي اتشردقت ومفيش حد؟", 0.0, color=RED, px=94)
    elif i == 25: C("اسند بطنك على ضهر كرسي… وزق بقوة", 0.0, color=GREEN, px=90)
    elif i == 26: C("ولو طفل أقل من سنة؟", 0.0, color=CYAN, px=106)
    elif i == 27: C("ما تضغطش على بطنه", 0.0, color=RED, px=108)
    elif i == 28: C("على دراعك ووشه لتحت… وضربات خفيفة على ضهره", 0.0, color=GREEN, px=80)
    elif i == 29: C("الهوا اللي في صدره… هو اللي هينقذه", 0.0, color=CYAN, px=92)
    elif i == 30: C("انت بس محتاج تزقه في الاتجاه الصح", 0.0, color=GREEN, px=92)
    elif i == 31: C("خمسة على الضهر… خمسة على البطن", 0.0, color=YEL, px=96)
    else:
        k = seg(u, 0.05, 0.35); big(c, "فيزياء الخطر", 300, 240, YEL, k, k)
        wq = wt(32, "تابعنا", 1.2)
        tx(c, "تابعنا — فيلم جديد كل أسبوع", CX, 1010, 60, WHITE, seg(u, wq, wq + 0.3), 1)


def cfg():
    T = K.T; E2, F1, A1, C2, D2 = K.E2, K.F1, K.A1, K.C2, K.D2
    return dict(roots=[A1, F1, C2, E2 / 2, D2 / 2, F1, A1], clock=(0, 4), quiet=(T[10], T[13]),
                bright=[(T[16], T[24]), (T[29], K.END)], open_hit=T[0] - K.CUT + 0.55,
                hits=(T[1], T[3], T[9], T[15] + 0.8, T[27]), chimes=(T[17], T[18], T[20], T[31]),
                risers=((T[1], T[3]), (T[13], T[15] + 0.8), (T[23], T[24])))


if __name__ == "__main__":
    K.cli(sys.argv, shot, cfg, PRE, SCRIPT, SECTION, tag="j11")
