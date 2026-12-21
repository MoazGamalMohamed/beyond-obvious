# -*- coding: utf-8 -*-
"""Physics of Danger daily short J97: a power window closing on a child. Behind the switch is a motor and a gear
train that multiplies the small motor's force many times; many windows have no auto-reverse, so the glass keeps
pushing on a hand or a neck. Lock the rear windows from the driver's switch, look before raising glass, keep heads
and hands inside (NHTSA power-window safety; FMVSS 118).
    python fisabil/cine/shorts/s97_power_window.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403
from s39_balcony import kid

SCRIPT = os.path.join(HERE, "films", "shorts", "S97_power_window.md")
PRE = "FS-P097"; SECTION = {3, 6, 10}
DX0, DX1, TOP, SILL, DBOT = 120, 960, 760, 1180, 1650      # door panel, window top/sill
KX = 560; KS2 = 2.2                                         # child (big, close-up)
NECK_Y = 1080


def door_panel(c, t, glass=0.0, a=1.0, inside=None, sq=0.0):
    """Close-up of the rear door seen from outside. glass 0 = fully down, 1 = closed."""
    dark(c); sky(c, t, 0.5)
    win = skia.Path(); win.moveTo(DX0 + 80, SILL); win.lineTo(DX0 + 160, TOP); win.lineTo(DX1 - 40, TOP); win.lineTo(DX1 - 40, SILL); win.close()
    fill(c, win, (18, 22, 30), a)
    if inside: inside()
    gy_ = lerp(SILL, TOP, glass)
    if glass > 0:
        c.save(); c.clipPath(win, True)
        g = skia.Path(); g.addRect(skia.Rect.MakeLTRB(DX0, gy_, DX1, SILL)); fill(c, g, CYAN, 0.16 * a)
        stroke(c, line((DX0, gy_), (DX1, gy_)), CYAN, 6, a, glow=1.0)
        c.restore()
    body = skia.Path(); body.addRect(skia.Rect.MakeLTRB(-200, SILL, 1300, DBOT)); fill(c, body, (34, 38, 52), a)
    stroke(c, line((-200, SILL), (1300, SILL)), WHITE, 8, a, glow=0.5)
    stroke(c, win, WHITE, 7, a, glow=0.5)
    stroke(c, line((DX1 + 40, TOP - 40), (DX1 + 40, DBOT)), WHITE, 5, 0.6 * a, glow=0.2)
    stroke(c, line((700, SILL + 140), (800, SILL + 140)), WHITE, 9, a, glow=0.4)
    if sq > 0: glow_blob(c, KX + 20, gy_, 130, RED, 0.6 * sq)
    return gy_


def child(c, t, out=1.0, fear=0.0, chin=0.0):
    """The child leaning toward the window; out=1 puts the head through the opening."""
    hip_ = (KX - 160 * (1 - out), lerp(SILL + 200, SILL + 70, out))
    kid(c, hip_, KS2, t, lean=lerp(0, 28, out), fear=fear, gaze=0.4, tilt=-10 * chin)


def gears(c, x, y, r, n, ang, color, a=1.0):
    p = skia.Path()
    for j in range(n * 2):
        an = ang + j * math.pi / n
        rr = r if j % 2 == 0 else r * 0.82
        an2 = ang + (j + 1) * math.pi / n
        if j == 0: p.moveTo(x + rr * math.cos(an), y + rr * math.sin(an))
        else: p.lineTo(x + rr * math.cos(an), y + rr * math.sin(an))
        p.lineTo(x + rr * math.cos(an2), y + rr * math.sin(an2))
    p.close(); fill(c, p, (40, 44, 56), a); stroke(c, p, color, 5, a, glow=0.7)
    fill(c, circle(x, y, r * 0.2), color, a)


def switch(c, x, y, press=0.0, a=1.0, lock=0.0):
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - 200, y - 80, x + 200, y + 80), 24, 24); fill(c, p, (30, 32, 42), a); stroke(c, p, WHITE, 5, a, glow=0.3)
    for j, bx in enumerate((x - 120, x - 40, x + 40, x + 120)):
        on = press > 0 and j == 3
        q = skia.Path(); q.addRoundRect(skia.Rect.MakeLTRB(bx - 28, y - 46 + (10 * press if on else 0), bx + 28, y + 30), 8, 8)
        dim_ = lock > 0 and j >= 2
        fill(c, q, RED if on else ((60, 60, 70) if dim_ else (80, 84, 100)), a)
    if lock > 0:
        lx = x + 240; stroke(c, circle(lx, y - 30, 26), GREEN, 6, a * lock, glow=0.8)
        lk = skia.Path(); lk.addRoundRect(skia.Rect.MakeLTRB(lx - 34, y - 20, lx + 34, y + 40), 8, 8); fill(c, lk, GREEN, a * lock)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # your child put his head out of the window... and you pressed the switch
        cam(c, 1.0, CX, 1180, t=t)
        door_panel(c, t, 0.0, inside=lambda: child(c, t, 1.0))
        k = seg(u, 0.55 * d, 0.7 * d)
        switch(c, CX, 1800, press=k)
        fill(c, circle(CX + 120, 1730 + 30 * k, 26), WHITE, seg(u, 0.4 * d, 0.5 * d))
    elif i == 1:                                 # and the glass came up and caught him
        k = smooth(seg(u, 0.05 * d, 0.7 * d)); gl = min(k, 0.24)
        cam(c, lerp(1.0, 1.35, k), KX, 1100, t=t, shake=4 * seg(k, 0.95, 1.0))
        door_panel(c, t, gl, inside=lambda: child(c, t, 1.0, fear=seg(k, 0.6, 1.0)), sq=seg(k, 0.9, 1.0))
    elif i == 2:                                 # a power window has a motor and gears behind it
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(100, 650, 980, 1700), 30, 30); stroke(c, p, DIM, 5, 1.0, glow=0)
        g = skia.Path(); g.addRect(skia.Rect.MakeLTRB(220, 700, 860, 900)); fill(c, g, CYAN, 0.16); stroke(c, line((220, 700), (860, 700)), CYAN, 6, 1.0, glow=0.9)
        ang = t * 2.0
        stroke(c, line((540, 900), (380, 1300)), WHITE, 12, 1.0, glow=0.3); stroke(c, line((540, 900), (700, 1300)), WHITE, 12, 1.0, glow=0.3)
        gears(c, 640, 1390, 140, 18, -ang / 4, YEL)
        gears(c, 380, 1470, 50, 8, ang * 2.8 / 4 * 1.0, ORANGE)
        m = skia.Path(); m.addRoundRect(skia.Rect.MakeLTRB(200, 1420, 330, 1540), 16, 16); fill(c, m, (50, 60, 80), 1.0); stroke(c, m, ORANGE, 5, 1.0, glow=0.6)
        label(c, "موتور", 265, 1620, 60, ORANGE, seg(u, 0.1 * d, 0.3 * d))
        label(c, "تروس", 640, 1610, 64, YEL, seg(u, 0.35 * d, 0.55 * d))
    elif i == 3:                                 # the gears multiply the small motor's force many times
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        ang = t * 3.0
        gears(c, 320, 1250, 70, 8, ang, ORANGE); gears(c, 320 + 70 * 0.9 + 230 * 0.9, 1250, 230, 26, -ang * 8 / 26 + 0.12, YEL)
        k = smooth(seg(u, 0.2 * d, 0.7 * d))
        arrow(c, 320, 1100, 320, 1020, ORANGE, 8, 1.0, head=20)
        arrow(c, 700, 980, 700, 980 - 320 * k, RED, 18, 1.0, head=46)
        glow_blob(c, 700, 980 - 320 * k, 120, RED, 0.3 * k)
    elif i == 4:                                 # many windows don't go back down by themselves if they meet something
        k = smooth(seg(u, 0.05 * d, 0.8 * d))
        cam(c, 1.0, CX, 1150, t=t)
        gy_ = door_panel(c, t, lerp(0.0, 0.42, k))
        hit = gy_ < SILL - 230
        bx = 560; by = min(gy_, SILL - 230) if True else 0
        stk = skia.Path(); stk.addRoundRect(skia.Rect.MakeLTRB(bx - 30, by - 300, bx + 30, by + 6), 14, 14)
        fill(c, stk, ORANGE, 1.0)
        if gy_ < SILL - 225:
            glow_blob(c, bx, by, 110, RED, 0.6); arrow(c, bx + 120, by + 120, bx + 120, by - 20, RED, 10, 1.0, head=28)
        stroke(c, line((DX0 + 100, min(gy_, SILL - 230)), (DX1 - 60, min(gy_, SILL - 230))), CYAN, 7, 1.0, glow=1.0)
    elif i == 5:                                 # so the glass keeps pushing... on a hand or a neck
        k = smooth(seg(u, 0.05 * d, 0.6 * d))
        cam(c, 1.5, KX + 40, 1050, t=t)
        door_panel(c, t, min(0.24, k * 0.3), inside=lambda: child(c, t, 1.0, fear=1.0), sq=1.0 * seg(k, 0.7, 1.0))
        hy = SILL - 0.24 * (SILL - TOP)
        for j in range(3):
            q = (t * 2 + j / 3) % 1.0
            arrow(c, KX - 120 + 120 * j, hy + 80 + 40 * q, KX - 120 + 120 * j, hy + 20 + 40 * q, RED, 8, 0.8 * (1 - q), head=20)
    elif i == 6:                                 # one: lock the rear window switches from your seat
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        k = seg(u, 0.25 * d, 0.5 * d)
        switch(c, CX - 60, 1200, lock=k)
        fill(c, circle(CX + 180, 1150 + 20 * k, 30), WHITE, seg(u, 0.1 * d, 0.25 * d) * (1 - seg(u, 0.6 * d, 0.7 * d)))
        check(c, 860, 900, 45, seg(u, 0.6 * d, 0.8 * d))
    elif i == 7:                                 # two: before raising the glass, look first
        cam(c, 1.0, CX, 1180, t=t)
        door_panel(c, t, 0.0, inside=lambda: child(c, t, lerp(1.0, 0.0, smooth(seg(u, 0.4 * d, 0.7 * d)))))
        a_ = seg(u, 0.1 * d, 0.3 * d)
        ex, ey = 300, 600
        eye = skia.Path(); eye.moveTo(ex - 90, ey); eye.quadTo(ex, ey - 70, ex + 90, ey); eye.quadTo(ex, ey + 70, ex - 90, ey); eye.close()
        fill(c, eye, WHITE, a_); fill(c, circle(ex + 10, ey, 28), (24, 26, 32), a_)
        stroke(c, line((ex + 100, ey + 20), (KX, 960)), GREEN, 5, a_, glow=0.8, dash=(18, 12))
        check(c, 860, 600, 45, seg(u, 0.75 * d, 0.92 * d))
    elif i == 8:                                 # three: hands and head inside the car, always
        cam(c, 1.0, CX, 1180, t=t)
        door_panel(c, t, smooth(seg(u, 0.3 * d, 0.8 * d)), inside=lambda: child(c, t, 0.0))
        check(c, 860, 600, 45, seg(u, 0.8 * d, 0.95 * d))
    elif i == 9:                                 # a small switch... with a big force behind it
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        switch(c, 380, 1500, press=0.0)
        gears(c, 760, 1050, 200, 24, -t * 0.4, YEL, 0.9)
        k = smooth(seg(u, 0.3 * d, 0.8 * d))
        arrow(c, 760, 820, 760, 820 - 200 * k, RED, 20, k, head=50)
        glow_blob(c, 460, 1450, 60, RED, 0.6)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("طلع راسه من شباك العربية", -1.0, px=90)
    elif i == 1: C("والإزاز طلع ومسك فيه", 0.0, color=RED, px=96)
    elif i == 2: C("وراه موتور وتروس", 0.0, color=YEL, px=100)
    elif i == 3: C("التروس بتكبر قوة الموتور", 0.0, color=YEL, px=88)
    elif i == 4: C("ما بترجعش لوحدها", 0.0, color=RED, px=100)
    elif i == 5: C("بيكمل يزق… في إيد أو في رقبة", 0.0, color=RED, px=80)
    elif i == 6: step(c, u, 1); C("اقفل زرار الشبابيك اللي ورا", 0.3, color=GREEN, px=80)
    elif i == 7: step(c, u, 2); C("قبل ما تطلع الإزاز… بص", 0.3, color=GREEN, px=88)
    elif i == 8: step(c, u, 3); C("الإيد والراس جوه العربية", 0.3, color=GREEN, px=86)
    elif i == 9: C("زرار صغير… وراه قوة كبيرة", 0.0, color=RED, px=88)


def cfg():
    return cfg_default("tense", sfx=[(when(0, 0.6), "click", 0.10), (when(1, 0.7), "drop", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s97", cfg=cfg)
