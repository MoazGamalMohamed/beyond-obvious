# -*- coding: utf-8 -*-
"""Physics of Danger daily short J22: a leaning ladder pushes out at its foot; too flat and it slides. The 1-in-4 rule.
    python fisabil/cine/shorts/s22_ladder.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np

SCRIPT = os.path.join(HERE, "films", "shorts", "S22_ladder.md")
PRE = "FS-P022"; SECTION = {3, 6, 10}
WALLX = 980; L = 880; CEIL = 540
LS = 1.5                                                   # person on the ladder
_R = np.random.default_rng(22).random((60, 4))


def ends(ang, slide=0.0):
    """Foot and top of the ladder for angle ang (degrees from the floor); slide moves the foot out along the floor."""
    a = math.radians(ang)
    fx = WALLX - L * math.cos(a) - slide
    top_y = FL - math.sqrt(max(0.0, L * L - (WALLX - fx) ** 2))
    return (fx, FL), (WALLX, top_y)

def ladder(c, foot, top, a=1.0, color=WHITE, n=10):
    dx, dy = top[0] - foot[0], top[1] - foot[1]; ln = math.hypot(dx, dy); nx, ny = -dy / ln * 26, dx / ln * 26
    for s in (-1, 1): stroke(c, line((foot[0] + s * nx, foot[1] + s * ny), (top[0] + s * nx, top[1] + s * ny)), color, 7, a, glow=0.5)
    for k in range(1, n):
        p = (foot[0] + dx * k / n, foot[1] + dy * k / n); stroke(c, line((p[0] - nx, p[1] - ny), (p[0] + nx, p[1] + ny)), color, 5, a, glow=0.3)

def along(foot, top, f): return (lerp(foot[0], top[0], f), lerp(foot[1], top[1], f))

def room(c, t, a=1.0, bulb=1.0):
    dark(c); floor(c, FL, a)
    stroke(c, line((WALLX, CEIL), (WALLX, FL)), WHITE, 8, a, glow=0.3)
    c.drawRect(skia.Rect.MakeLTRB(WALLX, CEIL - 300, W + 400, FL), skia.Paint(Color=col((20, 21, 28), a)))
    stroke(c, line((-300, CEIL), (WALLX, CEIL)), WHITE, 6, a, glow=0.3)
    bx = WALLX - 150
    stroke(c, line((bx, CEIL), (bx, CEIL + 60)), WHITE, 4, a)
    c.drawCircle(bx, CEIL + 90, 30, skia.Paint(AntiAlias=True, Color=col(YEL, 0.3 * bulb * a)))
    stroke(c, circle(bx, CEIL + 90, 30), YEL, 5, a, glow=bulb)
    if bulb > 0: glow_blob(c, bx, CEIL + 90, 160, YEL, 0.25 * bulb * a)

def climber(c, foot, top, f, t, a=1.0, fear=0.0, reach=None, lean=0.0):
    """On the ladder at fraction f (feet), facing the wall."""
    ang = math.atan2(foot[1] - top[1], top[0] - foot[0])
    ft = along(foot, top, f)
    hip = (ft[0] - 10 + 30, ft[1] - LEG * LS * 0.95)
    hr = along(foot, top, min(1.0, f + 0.36))
    figure(c, hip, LS, t, a, facing=1, lean=lean + (90 - math.degrees(ang)) * 0.35, fear=fear, arm_len=56, gaze=0.6 if reach else 0.3,
           feet=(ft, along(foot, top, f + 0.1)), hands=(hr, reach or along(foot, top, min(1.0, f + 0.42))), knee=(1, 1))
    return hip

def angle_arc(c, foot, ang, a=1.0, color=YEL):
    r = 150; p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(foot[0] - r, foot[1] - r, foot[0] + r, foot[1] + r), -ang, ang); stroke(c, p, color, 5, a, glow=0.8)
    tx(c, "°" + ar_num(round(ang)), foot[0] + r + 90, foot[1] - 60, 60, color, a, 1, maxw=200)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # climbing up to change a bulb (on a ladder set too flat)
        k = smooth(seg(u, 0.0, 0.8 * d))
        cam(c, 1.0, CX, 960, t=t); room(c, t, bulb=0.0)
        foot, top = ends(58)
        ladder(c, foot, top)
        climber(c, foot, top, lerp(0.1, 0.45, k), t, reach=(WALLX - 150, CEIL + 110) if k > 0.95 else None)
    elif i == 1:                                 # the foot of the ladder slides back
        k = ein(seg(u, 0.15 * d, 0.85 * d))
        cam(c, 1.0, CX, 960, t=t, shake=4 * k); room(c, t, bulb=0.0)
        foot, top = ends(58, slide=260 * k)
        ladder(c, foot, top)
        climber(c, foot, top, 0.45, t, fear=k)
        arrow(c, foot[0] + 20, FL + 70, foot[0] - 200, FL + 70, RED, 10, seg(k, 0.05, 0.2), head=30)
        for j in range(4): stroke(c, line((foot[0] + 40 + 30 * j, FL + 20), (foot[0] + 70 + 30 * j, FL + 20)), WHITE, 4, k * 0.6, glow=0.4)
    elif i == 2:                                 # he falls from three metres
        k = ein(seg(u, 0.0, 0.55 * d))
        cam(c, 1.0, CX, 960, t=t, shake=8 * seg(u, 0.5 * d, 0.6 * d) * (1 - seg(u, 0.6 * d, d))); room(c, t, bulb=0.0)
        foot, top = ends(lerp(46, 6, k), slide=0)
        ladder(c, foot, top)
        hy = lerp(FL - 600, FL - 70, k); hx = lerp(560, 430, k)
        figure(c, (hx, hy), LS, t, 1.0, facing=1, lean=lerp(-20, -95, k), fear=1.0, red=0.3 * k, arm_len=56,
               hands=((hx - 60, hy - 330 + 260 * k), (hx + 80, hy - 320 + 250 * k)), feet=((hx + 120, hy + 40), (hx + 150, hy + 10)))
        stroke(c, line((150, FL - 800), (150, FL)), YEL, 5, 1 - k * 0.3, glow=0.8, dash=(18, 12))
        for yy in (FL - 800, FL): stroke(c, line((120, yy), (180, yy)), YEL, 5, 1.0)
        tx(c, "٣ م", 150, FL - 400, 70, YEL, 1.0, 1, maxw=200)
    elif i in (3, 4, 5):                         # the push at the foot; flatter = bigger; past friction it slides
        cam(c, 1.0, CX, 1000, t=t); room(c, t, bulb=0.0)
        if i == 3: ang = 62; k = seg(u, 0.1 * d, 0.5 * d)
        elif i == 4: ang = lerp(76, 45, smooth(seg(u, 0.1 * d, 0.9 * d))); k = 1.0
        else: ang = 45; k = 1.0
        sl = 200 * ein(seg(u, 0.55 * d, 0.95 * d)) if i == 5 else 0.0
        foot, top = ends(ang, slide=sl)
        ladder(c, foot, top)
        push = 60 + 220 / math.tan(math.radians(ang))
        arrow(c, foot[0], FL - 30, foot[0] - push * k, FL - 30, RED, 12, k, head=34)
        angle_arc(c, foot, ang, 0.9)
        if i == 5:
            arrow(c, foot[0] - 120, FL + 70, foot[0] + 40, FL + 70, GREEN, 10, 1.0, head=30)
            text(c, "الأرض", foot[0] + 20, FL + 150, 46, GREEN, 1.0, maxw=360)
        text(c, "زقة", foot[0] - push * k / 2, FL - 100, 52, RED, k, maxw=200)
    elif i == 6:                                 # one: the 1-in-4 rule
        k = smooth(seg(u, 0.1 * d, 0.6 * d)); m = smooth(seg(u, 0.5 * d, 0.9 * d))
        cam(c, 0.86, 700, 1010, t=t); room(c, t)
        foot, top = ends(75.5)
        ladder(c, foot, top)
        stroke(c, line((WALLX + 40, top[1]), (WALLX + 40, top[1] + (FL - top[1]) * k)), YEL, 6, 1.0, glow=1.0, dash=(18, 12))
        for q in range(1, 5):
            yy = FL - (FL - top[1]) * q / 4
            if q / 4 <= k + 0.01: stroke(c, line((WALLX + 20, yy), (WALLX + 60, yy)), YEL, 5, 1.0)
        tx(c, "٤", WALLX + 100, (FL + top[1]) / 2, 90, YEL, k, 1, maxw=120)
        stroke(c, line((foot[0], FL + 60), (lerp(foot[0], WALLX, m), FL + 60)), GREEN, 7, 1.0, glow=1.0)
        tx(c, "١", (foot[0] + WALLX) / 2, FL + 150, 90, GREEN, m, 1, maxw=120)
        angle_arc(c, foot, 75, seg(u, 0.85 * d, d), GREEN)
    elif i == 7:                                 # two: someone holds the foot, on dry level ground
        cam(c, 1.0, CX, 1000, t=t); room(c, t)
        foot, top = ends(75.5)
        ladder(c, foot, top)
        climber(c, foot, top, 0.35, t)
        hx = foot[0] - 150
        man(c, hx, t, s=1.5, facing=1, lean=10, hands=(along(foot, top, 0.12), along(foot, top, 0.18)))
        check(c, 220, 1150, 60, seg(u, 0.6 * d, 0.85 * d))
        stroke(c, line((foot[0] - 300, FL + 10), (foot[0] + 150, FL + 10)), GREEN, 6, 0.8, glow=1.0)
    elif i == 8:                                 # three: don't lean out; belly between the rails
        cam(c, 1.0, CX, 960, t=t); dark(c); floor(c, FL)
        w = 0.5 * d; out = u < w
        x0, x1 = CX - 150, CX + 150
        for x in (x0, x1): stroke(c, line((x, 500), (x, FL)), WHITE, 9, 1.0, glow=0.4)
        for k in range(1, 9): stroke(c, line((x0, FL - 130 * k), (x1, FL - 130 * k)), WHITE, 6, 1.0, glow=0.3)
        hx = CX + (260 if out else 0)
        figure(c, (hx, 1080), 1.7, t, 1.0, facing=0, lean=-14 if out else 0, fear=0.6 if out else 0.0, arm_len=56,
               hands=((x0, 760), (x1 + (160 if out else 0), 720 if out else 760)), feet=((x0 + 40, FL - 260), (x1 - 40, FL - 260)))
        stroke(c, line((x0, 1060), (x1, 1060)), GREEN if not out else RED, 5, 0.8, glow=1.0, dash=(18, 12))
        if out: xmark(c, 900, 760, 70, seg(u, 0.15 * d, 0.3 * d), 1.0, w=12)
        else: check(c, 900, 760, 70, seg(u, w + 0.2, w + 0.5))
    elif i == 9:                                 # three points of contact, always
        cam(c, 1.0, 660, 960, t=t); room(c, t)
        foot, top = ends(75.5)
        ladder(c, foot, top)
        climber(c, foot, top, 0.35, t, reach=along(foot, top, 0.86))
        ft = along(foot, top, 0.35); ft2 = along(foot, top, 0.45); h1 = along(foot, top, 0.71); h2 = along(foot, top, 0.86)
        for j, p in enumerate((h1, h2, ft)):
            g = seg(u, 0.15 * d + 0.2 * j, 0.35 * d + 0.2 * j)
            stroke(c, circle(p[0], p[1], 34), GREEN, 6, g, glow=1.2)
            tx(c, ar_num(j + 1), p[0] + (110 if j < 2 else -110), p[1], 60, GREEN, g, 1, maxw=100)
    else:
        outro(c, u, d, i, t)
    c.restore()

    if i == 0: C("طالع تغير لمبة", -1.0, px=104)
    elif i == 1: C("رجل السلم زحفت", 0.0, color=RED, px=104)
    elif i == 2: C("وقعت من ٣ متر", 0.0, color=RED, px=104)
    elif i == 3: C("السلم بيزق رجله لبره", 0.0, color=YEL, px=96)
    elif i == 4: C("نايم أكتر = زقة أكبر", 0.0, color=RED, px=96)
    elif i == 5: C("الأرض ما تقدرش تمسكه", 0.0, color=RED, px=94)
    elif i == 6: step(c, u, 1); C("واحد لأربعة", 0.3, color=GREEN, px=110)
    elif i == 7: step(c, u, 2); C("حد يمسك رجل السلم", 0.3, color=GREEN, px=96)
    elif i == 8: step(c, u, 3); C("وسطك بين الجنبين", 0.3, color=GREEN, px=100)
    elif i == 9: C("إيدين ورجل… دايما على السلم", 0.3, color=GREEN, px=96)


def cfg():
    return cfg_default("drive", sfx=[(when(1, 0.2), "whoosh", 0.12), (when(2, 0.55), "boom", 0.18), (when(5, 0.6), "whoosh", 0.10),
                                      (when(6, 0.85), "click", 0.1), (when(9, 0.2), "tick", 0.1), (when(9, 0.4), "tick", 0.1), (when(9, 0.6), "tick", 0.1)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s22", cfg=cfg)
