# -*- coding: utf-8 -*-
"""Physics of Danger daily short J81: standing on a chair with wheels. Castors are made to roll with almost no friction;
when your hand pushes on the shelf the shelf pushes you back just as hard (Newton's third law), and with nothing to hold
the chair it shoots out from under you.
Rules: never stand on a chair with wheels; use a small, steady step ladder with wide feet; keep your body centred and
don't reach far; bring heavy things down with someone.
    python fisabil/cine/shorts/s81_chair.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np

SCRIPT = os.path.join(HERE, "films", "shorts", "S81_rolling_chair.md")
PRE = "FS-P081"; SECTION = {3, 6, 10}
SEAT = FL - 300                                             # top of the chair seat
SHX = 900; SHY = FL - 860                                   # shelf front edge
CHX = 560
WOOD = (190, 130, 70)
_R = np.random.default_rng(81).random((40, 4))


def shelf(c, a=1.0, box=True):
    stroke(c, line((SHX, SHY), (1080, SHY)), WOOD, 12, a, glow=0.3)
    stroke(c, line((1060, FL - 1100), (1060, FL)), DIM, 6, a, glow=0)
    if box:
        b = skia.Path(); b.addRect(skia.Rect.MakeLTRB(SHX + 20, SHY - 120, SHX + 150, SHY - 6)); fill(c, b, WOOD, 0.4 * a); stroke(c, b, WOOD, 5, a, glow=0.3)


def chair(c, x, t, a=1.0, roll=0.0):
    """Office chair, side view: seat, back, gas column, star base, castors (roll = how far it has rolled, spins them)."""
    sp = skia.Path(); sp.addRoundRect(skia.Rect.MakeLTRB(x - 120, SEAT, x + 120, SEAT + 36), 14, 14); fill(c, sp, (30, 32, 42), a); stroke(c, sp, WHITE, 6, a)
    bk = skia.Path(); bk.addRoundRect(skia.Rect.MakeLTRB(x - 130, SEAT - 260, x - 100, SEAT + 10), 12, 12); stroke(c, bk, WHITE, 6, a)
    stroke(c, line((x, SEAT + 36), (x, FL - 70)), WHITE, 10, a)
    stroke(c, line((x - 150, FL - 50), (x + 150, FL - 50)), WHITE, 8, a)
    for wx in (x - 140, x + 140):
        stroke(c, circle(wx, FL - 22, 22), YEL, 6, a, glow=0.5)
        an = -roll / 22.0
        stroke(c, line((wx, FL - 22), (wx + 18 * math.cos(an), FL - 22 + 18 * math.sin(an))), YEL, 4, a, glow=0)


def ladder(c, x, a=1.0, top=FL - 380):
    """Small A-frame step ladder with wide feet and a top platform."""
    for sx in (-1, 1): stroke(c, line((x + sx * 70, top), (x + sx * 170, FL)), WHITE, 9, a)
    for j in range(1, 3):
        y = lerp(top, FL, j / 3); w = lerp(70, 170, j / 3)
        stroke(c, line((x - w, y), (x + w, y)), WHITE, 7, a)
    pf = skia.Path(); pf.addRoundRect(skia.Rect.MakeLTRB(x - 90, top - 16, x + 90, top + 10), 6, 6); fill(c, pf, (30, 32, 42), a); stroke(c, pf, GREEN, 6, a, glow=0.4)
    for sx in (-1, 1): stroke(c, line((x + sx * 150, FL), (x + sx * 200, FL)), GREEN, 10, a, glow=0.5)


def on_chair(c, t, x, lean=0.0, hand=None, **kw):
    man(c, x, t, y=SEAT, facing=1, lean=lean, gaze=0.6, hands=(None, hand), **kw)


def motion(c, x, y, k, a=1.0, n=4, dirn=-1):
    for j in range(n):
        stroke(c, line((x - dirn * 40, y - 40 + 30 * j), (x - dirn * (40 + 120 * k), y - 40 + 30 * j)), WHITE, 4, 0.6 * k * a, glow=0.3)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # you stood on the office chair to reach the shelf
        k = smooth(seg(u, 0.05 * d, 0.95 * d))
        cam(c, lerp(0.95, 1.05, k), 640, FL - 500, t=t); dark(c); floor(c); shelf(c)
        w = 4 * math.sin(t * 5)
        chair(c, CHX + w, t, roll=w); on_chair(c, t, CHX + w, lean=w * 0.6)
    elif i == 1:                                 # and stretched your hand toward the shelf
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.05, 660, FL - 520, t=t); dark(c); floor(c); shelf(c)
        chair(c, CHX, t); hp = hip(CHX, SEAT)
        on_chair(c, t, CHX, lean=18 * k, hand=mix(point(hp, PS, 1, 0, 30, -20), (SHX + 30, SHY - 60), k))
    elif i == 2:                                 # and the chair ran backwards... and you fell
        k = smooth(seg(u, 0.0, 0.35 * d)); f = smooth(seg(u, 0.2 * d, 0.6 * d))
        cam(c, 1.0, 600, FL - 480, t=t, shake=0.8 * seg(u, 0.5 * d, 0.65 * d)); dark(c); floor(c); shelf(c)
        cx = CHX - 460 * ein(seg(u, 0.0, 0.5 * d))
        chair(c, cx, t, roll=cx - CHX); motion(c, cx + 160, FL - 120, k * (1 - f * 0.6))
        hx = CHX + 60 * f; hy = lerp(SEAT - LEG * PS, FL - 70, ein(f))
        figure(c, (hx, hy), PS, t, facing=1, lean=lerp(18, 84, f), fear=1.0, leg_len=34, arm_len=52,
               feet=((hx - lerp(0, 220, f), lerp(SEAT, FL - 20, f)), (hx - lerp(-10, 230, f), lerp(SEAT, FL - 30, f))),
               hands=(point((hx, hy), PS, 1, lerp(18, 84, f), 60, -20), (lerp(SHX + 30, hx + 260, f), lerp(SHY - 60, FL - 20, f))))
        glow_blob(c, 540, 960, 900, RED, 0.12 * seg(u, 0.55 * d, 0.7 * d))
    elif i == 3:                                 # wheels are made to move with the least friction
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 2.0, 560, FL - 120, t=t); dark(c); floor(c)
        r = 90; wx = lerp(420, 700, k)
        stroke(c, circle(wx, FL - r, r), YEL, 10, 1.0, glow=0.6)
        an = -(wx - 420) / r
        for j in range(3):
            aa = an + j * 2.094
            stroke(c, line((wx, FL - r), (wx + r * 0.85 * math.cos(aa), FL - r + r * 0.85 * math.sin(aa))), YEL, 5, 1.0, glow=0)
        stroke(c, line((wx, FL - r), (wx, FL - 2 * r - 60)), WHITE, 12, 1.0)
        arrow(c, wx, FL + 30, wx - 40, FL + 30, RED, 5, seg(u, 0.4 * d, 0.6 * d), head=12)
        text(c, "احتكاك", wx - 20, FL + 90, 30, RED, seg(u, 0.4 * d, 0.6 * d))
        motion(c, wx - r, FL - r, k, n=3, dirn=1)
    elif i == 4:                                 # push the shelf with your hand and it pushes you back just as hard
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.4, 720, FL - 640, t=t); dark(c); floor(c)
        chair(c, CHX, t); hp = hip(CHX, SEAT)
        hand = point(hp, PS, 1, 22, 112, -150)
        on_chair(c, t, CHX, lean=22, hand=hand)
        bx = hand[0] - 30
        stroke(c, line((bx, SHY), (1060, SHY)), WOOD, 12, 1.0, glow=0.3)
        stroke(c, line((bx, SHY), (bx, FL - 300)), WOOD, 10, 1.0, glow=0.3)
        arrow(c, hand[0] - 180, hand[1] - 50, hand[0] - 40, hand[1] - 50, YEL, 8, k, head=24)
        arrow(c, hand[0] - 40, hand[1] + 50, hand[0] - 180, hand[1] + 50, RED, 8, seg(u, 0.4 * d, 0.7 * d), head=24)
        text(c, "نفس القوة", hand[0] - 60, hand[1] + 130, 40, WHITE, seg(u, 0.6 * d, 0.8 * d))
    elif i == 5:                                 # and no friction holds the chair, so it runs from under you
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.0, 600, FL - 480, t=t); dark(c); floor(c); shelf(c)
        cx = CHX - 380 * k
        chair(c, cx, t, roll=cx - CHX); motion(c, cx + 170, FL - 120, k)
        arrow(c, cx - 160, FL - 200, cx - 360, FL - 200, RED, 8, k, head=24)
        hx = CHX + 40 * k
        on_chair(c, t, hx, lean=22 + 20 * k, hand=(SHX + 30, SHY - 60), fear=k)
    elif i == 6:                                 # one: never stand on a chair with wheels
        k = smooth(seg(u, 0.05 * d, 0.5 * d))
        cam(c, 1.1, 600, FL - 420, t=t); dark(c); floor(c); shelf(c, box=False)
        chair(c, CHX, t)
        man(c, CHX - 280, t, facing=1, gaze=0.3)
        xmark(c, CHX, SEAT - 180, 60, seg(u, 0.3 * d, 0.55 * d))
    elif i == 7:                                 # two: use a small steady step ladder with wide feet
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, 640, FL - 500, t=t); dark(c); floor(c); shelf(c, box=False)
        ladder(c, 700, a=k)
        man(c, lerp(300, 700, smooth(seg(u, 0.5 * d, 0.9 * d))), t, y=lerp(FL, FL - 380, smooth(seg(u, 0.55 * d, 0.9 * d))),
            facing=1, gaze=0.5, walk=0.5 * (u < 0.55 * d))
        check(c, 440, FL - 860, 40, seg(u, 0.8 * d, 0.95 * d))
    elif i == 8:                                 # three: keep your body in the middle, and don't stretch your hand far
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.1, 720, FL - 520, t=t); dark(c); floor(c); shelf(c, box=False)
        ladder(c, 760)
        hp = hip(760, FL - 380)
        man(c, 760, t, y=FL - 380, facing=1, gaze=0.6, hands=(None, (SHX + 40, SHY - 60)))
        for j in range(12):
            y0 = lerp(hp[1] - 160, FL, j / 12); y1 = lerp(hp[1] - 160, FL, (j + 0.5) / 12)
            stroke(c, line((760, y0), (760, y1)), GREEN, 5, k, glow=0.5)
        check(c, 560, FL - 960, 40, seg(u, 0.7 * d, 0.9 * d))
    elif i == 9:                                 # and anything heavy on the shelf, bring it down with someone
        k = smooth(seg(u, 0.15 * d, 0.85 * d))
        cam(c, 1.0, 680, FL - 520, t=t); dark(c); floor(c); shelf(c, box=False)
        ladder(c, 760)
        bx = lerp(SHX + 85, 600, k); by = lerp(SHY - 63, FL - 520, k)
        b = skia.Path(); b.addRect(skia.Rect.MakeLTRB(bx - 65, by - 57, bx + 65, by + 57)); fill(c, b, WOOD, 0.4); stroke(c, b, WOOD, 5, 1.0, glow=0.3)
        man(c, 760, t, y=FL - 380, facing=1, gaze=0.4, hands=((bx + 60, by - 20), (bx + 60, by + 10)))
        man(c, 420, t, facing=1, gaze=0.7, hands=((bx - 60, by + 30), (bx - 60, by + 50)))
        check(c, 300, FL - 960, 40, seg(u, 0.8 * d, 0.95 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("طلعت على كرسي المكتب… عشان توصل للرف", -1.0, px=70)
    elif i == 1: C("ومدّيت إيدك ناحية الرف", 0.0, px=90)
    elif i == 2: C("والكرسي جري لورا… ووقعت", 0.0, color=RED, px=88)
    elif i == 3: C("العجل بيتحرك بأقل احتكاك", 0.0, color=YEL, px=86)
    elif i == 4: C("تزق الرف… يزقك لورا بنفس القوة", 0.0, color=CYAN, px=76)
    elif i == 5: C("مفيش احتكاك يمسك الكرسي", 0.0, color=RED, px=86)
    elif i == 6: step(c, u, 1); C("عمرك ما تقف على كرسي بعجل", 0.3, color=GREEN, px=80)
    elif i == 7: step(c, u, 2); C("سلم صغير ثابت… برجلين عريضين", 0.3, color=GREEN, px=76)
    elif i == 8: step(c, u, 3); C("جسمك في النص… وما تمدش إيدك بعيد", 0.3, color=GREEN, px=68)
    elif i == 9: C("الحاجة التقيلة… نزّلها مع حد", 0.0, color=CYAN, px=84)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.05), "whoosh", 0.07), (when(2, 0.55), "boom", 0.09), (when(6, 0.3), "click", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s81", cfg=cfg)
