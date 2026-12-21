# -*- coding: utf-8 -*-
"""Physics of Danger daily short J98: the tumble dryer at night. Lint collected in the filter is a mass of fine
fibres full of air, so it ignites easily and burns fast; it gathers next to the dryer's heater; failure to clean is
the leading cause of dryer fires. Clean the filter after every load, clean the vent hose every few months, don't run
it while asleep or out (US Fire Administration / NFPA dryer-fire data).
    python fisabil/cine/shorts/s98_dryer_lint.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403

SCRIPT = os.path.join(HERE, "films", "shorts", "S98_dryer_lint.md")
PRE = "FS-P098"; SECTION = {3, 6, 10}
DXc, DW, DH = 330, 380, 480                                # dryer centre x, size (on the floor FL)


def dryer(c, t, x=DXc, a=1.0, on=True, cut=0.0, lint=0.0, hot=0.0):
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x - DW / 2, FL - DH, x + DW / 2, FL), 18, 18)
    fill(c, b, (36, 40, 52), a); stroke(c, b, WHITE, 6, a, glow=0.4)
    stroke(c, line((x - DW / 2, FL - DH + 80), (x + DW / 2, FL - DH + 80)), WHITE, 4, a, glow=0)
    fill(c, circle(x + 120, FL - DH + 40, 16), GREEN if on else DIM, a)
    cy = FL - DH / 2 + 20
    stroke(c, circle(x, cy, 130), WHITE, 7, a, glow=0.5); fill(c, circle(x, cy, 118), (20, 24, 34), a)
    if on:
        for j in range(5):
            an = t * 4 + j * 1.3
            fill(c, circle(x + 70 * math.cos(an), cy + 70 * math.sin(an), 26), (60 + 30 * j, 90, 140), a)
    if cut > 0:                                             # back of the machine opened: heater and lint
        hx0, hy = x - 120, FL - 70
        for j in range(9):
            stroke(c, line((hx0 + 28 * j, hy), (hx0 + 28 * j + 14, hy - 30)), RED, 6, cut * a, glow=0.6 + 0.8 * hot)
        glow_blob(c, x, hy - 10, 160, RED, 0.35 * cut * (0.5 + 0.5 * hot))
        if lint > 0: lint_tufts(c, x - 150, hy - 70, x + 150, hy - 20, int(4 + 22 * lint), t, cut * a)


def room(c, t):
    dark(c); floor(c, FL)
    w = skia.Path(); w.addRoundRect(skia.Rect.MakeLTRB(560, 760, 760, 960), 10, 10); fill(c, w, (14, 18, 34), 1.0); stroke(c, w, DIM, 5, 1.0, glow=0)
    fill(c, circle(680, 830, 36), (230, 230, 200), 0.9); fill(c, circle(698, 820, 32), (14, 18, 34), 1.0)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # the dryer is running at night, and the whole house is asleep
        cam(c, 1.0, CX, 1180, t=t); room(c, t); dryer(c, t)
        bed_sleeper(c, 820, FL, t, s=0.9)
    elif i == 1:                                 # and a burning smell comes from behind the dryer
        k = seg(u, 0.1 * d, d)
        cam(c, lerp(1.0, 1.2, smooth(k)), DXc + 60, 1300, t=t); room(c, t); dryer(c, t)
        smoke(c, DXc + DW / 2 + 10, FL - 200, t, min(1.0, 1.6 * k), n=12, rise=700, sz=1.3)
        glow_blob(c, DXc + DW / 2 + 20, FL - 60, 140, ORANGE, 0.5 * k * (0.7 + 0.3 * math.sin(t * 9)))
        bed_sleeper(c, 860, FL, t, s=0.9)
    elif i == 2:                                 # the lint that collects in the filter: very fine threads
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        f = skia.Path(); f.addRoundRect(skia.Rect.MakeLTRB(240, 700, 840, 1600), 30, 30); fill(c, f, (30, 34, 44), 1.0); stroke(c, f, WHITE, 7, 1.0, glow=0.4)
        for j in range(1, 18): stroke(c, line((260, 700 + 50 * j), (820, 700 + 50 * j)), DIM, 2, 0.6, glow=0)
        lint_tufts(c, 290, 760, 790, 1540, int(20 + 60 * seg(u, 0.0, 0.6 * d)), t, 1.0)
        label(c, "الفلتر", CX, 1700, 72, WHITE, seg(u, 0.1 * d, 0.3 * d))
    elif i == 3:                                 # fine threads full of air, they catch fire very fast
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        for j in range(18):
            q = RND[j]; y = 900 + 600 * q[0]
            p = skia.Path(); p.moveTo(160, y)
            for k in range(8): p.quadTo(160 + 100 * k + 50, y + 40 * math.sin(k + j), 160 + 100 * (k + 1), y + 20 * math.sin(k * 2 + j))
            stroke(c, p, (200, 196, 210), 3, 1.0, glow=0.3)
        for j in range(30):
            q = RND[30 + j % 50]; fill(c, circle(160 + 760 * q[0], 900 + 600 * q[1], 6), CYAN, 0.5)
        k = seg(u, 0.4 * d, 0.95 * d)
        if k > 0:
            for j in range(7):
                x = 160 + 760 * k - 120 * j
                if 160 < x < 940: flame(c, x, 1500 - 60 * (j % 3), 220 - 18 * j, t + j, 0.9)
    elif i == 4:                                 # inside the dryer it is hot all the time, and lint gathers next to it
        cam(c, 1.5, CX, FL - 120, t=t); dark(c); floor(c, FL)
        dryer(c, t, x=CX, cut=1.0, lint=seg(u, 0.2 * d, 0.9 * d), hot=0.6 + 0.4 * math.sin(t * 3))
        label(c, "سخونية", CX, FL + 70, 48, RED, seg(u, 0.1 * d, 0.3 * d))
    elif i == 5:                                 # the most common cause of dryer fires: a filter that wasn't cleaned
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        f = skia.Path(); f.addRoundRect(skia.Rect.MakeLTRB(290, 800, 790, 1550), 30, 30); fill(c, f, (30, 34, 44), 1.0); stroke(c, f, RED, 7, 1.0, glow=0.8)
        lint_tufts(c, 330, 840, 750, 1510, 80, t, 1.0)
        glow_blob(c, CX, 1170, 320, RED, 0.2 + 0.08 * math.sin(t * 4))
        flame(c, CX, 1350, 240 * seg(u, 0.5 * d, 0.8 * d), t, 0.9)
    elif i == 6:                                 # one: clean the filter after every load
        k = smooth(seg(u, 0.15 * d, 0.75 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        f = skia.Path(); f.addRoundRect(skia.Rect.MakeLTRB(290, 800, 790, 1550), 30, 30); fill(c, f, (30, 34, 44), 1.0); stroke(c, f, GREEN if k > 0.95 else WHITE, 7, 1.0, glow=0.6)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(290, lerp(800, 1550, k), 790, 1550)); lint_tufts(c, 330, 840, 750, 1510, 60, t, 1.0); c.restore()
        hy = lerp(800, 1550, k)
        stroke(c, line((260, hy), (820, hy)), WHITE, 22, 1.0, glow=0.3)
        lint_tufts(c, 300, hy - 60, 780, hy - 10, int(20 * k) + 1, t, 0.8)
        check(c, 860, 900, 45, seg(u, 0.75 * d, 0.92 * d))
    elif i == 7:                                 # two: clean the hose at the back every few months
        k = smooth(seg(u, 0.2 * d, 0.8 * d))
        cam(c, 1.0, CX, 1180, t=t); room(c, t); dryer(c, t, on=False)
        hs = skia.Path(); hs.moveTo(DXc + DW / 2, FL - 300); hs.cubicTo(DXc + 360, FL - 300, 760, FL - 300, 860, 1080)
        stroke(c, hs, (160, 160, 175), 40, 1.0, glow=0); stroke(c, hs, WHITE, 4, 1.0, glow=0.3, dash=(10, 16))
        for j in range(int(10 * k)):
            q = RND[j]; ph = (t * 0.8 + q[0]) % 1.0
            lint_tufts(c, 860 + 60 * ph, 1100 + 300 * ph, 880 + 60 * ph, 1110 + 300 * ph, 1, t, 1 - ph)
        label(c, "الخرطوم", 860, 1000, 66, WHITE, seg(u, 0.05 * d, 0.25 * d))
        check(c, 860, 900, 45, seg(u, 0.8 * d, 0.95 * d))
    elif i == 8:                                 # three: don't run it while you sleep or go out
        k = seg(u, 0.2 * d, 0.4 * d)
        cam(c, 1.0, CX, 1180, t=t); room(c, t); dryer(c, t, on=k < 0.5)
        bed_sleeper(c, 820, FL, t, s=0.9)
        check(c, 860, 900, 45, seg(u, 0.6 * d, 0.8 * d))
    elif i == 9:                                 # a little lint... can burn down a house
        cam(c, 1.0, CX, 1150, t=t); dark(c); sky(c, t, 0.6); floor(c, FL)
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        glow_blob(c, 260, FL - 40, 120, WHITE, 0.2); lint_tufts(c, 170, FL - 70, 350, FL - 15, 16, t, 1.0, color=WHITE)
        house(c, 700, FL, 460, 360)
        if k > 0:
            for x in (560, 700, 840): flame(c, x, FL - 120, 360 * k, t + x, 0.9)
            glow_blob(c, 700, FL - 300, 450, ORANGE, 0.3 * k)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("النشافة شغالة… والبيت كله نايم", -1.0, px=80)
    elif i == 1: C("ريحة حريق ورا النشافة", 0.0, color=RED, px=92)
    elif i == 2: C("الوبر… خيوط رفيعة أوي", 0.0, color=YEL, px=92)
    elif i == 3: C("مليانة هوا… وبتولع بسرعة", 0.0, color=ORANGE, px=86)
    elif i == 4: C("والوبر بيتجمع جنبها", 0.0, color=RED, px=96)
    elif i == 5: C("فلتر ما اتنضفش", 0.0, color=RED, px=104)
    elif i == 6: step(c, u, 1); C("نضف الفلتر بعد كل غسلة", 0.3, color=GREEN, px=88)
    elif i == 7: step(c, u, 2); C("نضف الخرطوم اللي ورا", 0.3, color=GREEN, px=90)
    elif i == 8: step(c, u, 3); C("ما تشغلهاش وانت نايم", 0.3, color=GREEN, px=92)
    elif i == 9: C("شوية وبر… ممكن يولعوا بيت", 0.0, color=RED, px=88)


def cfg():
    return cfg_default("dark", sfx=[(when(1, 0.3), "whoosh", 0.06), (when(8, 0.3), "click", 0.10)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s98", cfg=cfg)
