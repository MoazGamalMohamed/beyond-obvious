# -*- coding: utf-8 -*-
"""Physics of Danger daily short J67: years of driving with the left arm by the side window. Sunlight has a ray that
burns the skin surface and a ray that goes deep into it. The laminated windscreen stops both; the tempered side window
lets much of the deep one through (Boxer Wachler, JAMA Ophthalmology 2016). It ages the skin and, over the years, adds
to skin-cancer risk.
Rules: sunscreen on arm and face before the trip, long sleeves on long trips, a legal clear UV film on the side window,
see a dermatologist for a mole that grows or changes colour.
    python fisabil/cine/shorts/s67_driveruv.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np

SCRIPT = os.path.join(HERE, "films", "shorts", "S67_driver_uv.md")
PRE = "FS-P067"; SECTION = {3, 6, 10}
VIO = (170, 110, 255)                                       # the deep ray
SKN = (226, 186, 150); TAN = (150, 100, 66)
CXC, CYC = 560, 1220                                        # car centre (top view)
CL, CR, CT, CB = CXC - 270, CXC + 270, CYC - 520, CYC + 520
_R = np.random.default_rng(67).random((80, 4))


def lc(p, q, k): return tuple(int(lerp(p[j], q[j], clamp(k))) for j in range(3))


def car_from_above(c, t, film=0.0, a=1.0, arm_tan=0.0, sleeve=0.0, cream=0.0):
    """Big top view, nose up. Driver on the left seat, left arm on the side-window sill. film tints the side window."""
    dark(c)
    rd = skia.Path(); rd.addRect(skia.Rect.MakeLTRB(-400, -400, 1500, 2400)); fill(c, rd, (30, 28, 28), a)
    for k in range(-2, 14): stroke(c, line((1000, k * 200 + (t * 500) % 200), (1000, k * 200 + 100 + (t * 500) % 200)), DIM, 8, 0.6 * a, glow=0)
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(CL, CT, CR, CB), 120, 120); fill(c, b, (22, 23, 30), a); stroke(c, b, WHITE, 9, a)
    ws = skia.Path(); ws.moveTo(CL + 40, CT + 300); ws.lineTo(CL + 80, CT + 170); ws.lineTo(CR - 80, CT + 170); ws.lineTo(CR - 40, CT + 300); ws.close()
    fill(c, ws, CYAN, 0.10 * a); stroke(c, ws, CYAN, 6, a, glow=0.5)
    for sx in (CL, CR):                                     # side windows
        sw = skia.Path(); sw.addRect(skia.Rect.MakeLTRB(sx - 10, CT + 320, sx + 10, CT + 760))
        fill(c, sw, CYAN if sx == CR else lc(CYAN, GREEN, film), (0.5 + 0.4 * (film if sx == CL else 0)) * a)
    hx, hy = CL + 150, CYC - 40                             # driver
    sh = skia.Path(); sh.addOval(skia.Rect.MakeLTRB(hx - 110, hy - 40, hx + 110, hy + 60)); fill(c, sh, (60, 60, 76), a); stroke(c, sh, WHITE, 5, a)
    arm = skia.Path(); arm.moveTo(hx - 90, hy + 10); arm.lineTo(CL + 26, hy + 60); arm.lineTo(CL + 26, hy - 120)
    stroke(c, arm, lc(SKN, TAN, arm_tan), 34, a, glow=0)
    if sleeve > 0.01:
        sl = skia.Path(); sl.moveTo(hx - 90, hy + 10); sl.lineTo(lerp(hx - 90, CL + 26, sleeve), lerp(hy + 10, hy + 60, sleeve))
        stroke(c, sl, (70, 90, 160), 44, a, glow=0)
    if cream > 0.01: stroke(c, arm, CYAN, 46, 0.25 * cream * a, glow=1.0, core=False)
    stroke(c, line((hx + 90, hy + 10), (hx + 40, hy - 150)), SKN, 30, a, glow=0)
    stroke(c, circle(hx, hy - 170, 80), WHITE, 9, a); stroke(c, line((hx - 70, hy - 170), (hx + 70, hy - 170)), WHITE, 9, a)   # wheel
    c.drawCircle(hx, hy, 62, skia.Paint(AntiAlias=True, Color=col((50, 40, 34), a))); stroke(c, circle(hx, hy, 62), WHITE, 5, a)
    return (CL + 26, hy - 30)


def rays(c, t, x0, y0, x1, y1, color, a=1.0, n=5, stop=None, sp=1.0, gap=60):
    """Parallel moving ray dashes from (x0, y0) toward (x1, y1); stop = fraction of the way where they end."""
    L = math.dist((x0, y0), (x1, y1)); ux, uy = (x1 - x0) / L, (y1 - y0) / L; nx, ny = -uy, ux
    end = L * (stop if stop is not None else 1.0)
    for j in range(n):
        ox, oy = x0 + nx * gap * (j - (n - 1) / 2), y0 + ny * gap * (j - (n - 1) / 2)
        for m in range(8):
            s = ((m / 8) + t * 0.6 * sp) % 1.0 * end
            s2 = min(end, s + 50)
            stroke(c, line((ox + ux * s, oy + uy * s), (ox + ux * s2, oy + uy * s2)), color, 7, a, glow=1.0)


def skin(c, x0, x1, y, t, deep=0.0, burn=0.0, age=0.0, a=1.0, mole=0.0):
    """Skin cross-section: thin top layer, thick deep layer with springy fibres (break with age)."""
    top = skia.Path(); top.addRect(skia.Rect.MakeLTRB(x0, y, x1, y + 90)); fill(c, top, lc(SKN, RED, 0.6 * burn), a)
    dp = skia.Path(); dp.addRect(skia.Rect.MakeLTRB(x0, y + 90, x1, y + 520)); fill(c, dp, (120, 70, 70), 0.5 * a)
    stroke(c, line((x0, y), (x1, y)), WHITE, 6, a, glow=0.3); stroke(c, line((x0, y + 90), (x1, y + 90)), DIM, 4, a, glow=0)
    for j in range(7):                                       # fibres
        yy = y + 150 + 50 * j; p = skia.Path(); p.moveTo(x0 + 20, yy)
        for m in range(1, 31):
            xx = lerp(x0 + 20, x1 - 20, m / 30)
            br = age > 0 and ((m + j * 3) % 7 == 0) and _R[j * 4 + m % 4][0] < age
            (p.moveTo if br else p.lineTo)(xx, yy + 14 * math.sin(m * 1.3 + j))
        stroke(c, p, lc((240, 200, 200), GREY, age), 4, a, glow=0)
    if burn > 0.01: glow_blob(c, (x0 + x1) / 2, y + 30, 300, RED, 0.35 * burn * a)
    if mole > 0.01:
        r = 22 + 30 * mole
        m = skia.Path(); m.addOval(skia.Rect.MakeLTRB((x0 + x1) / 2 - r * 1.2, y - 12, (x0 + x1) / 2 + r, y + 10 + 0.3 * r))
        fill(c, m, lc((90, 60, 40), (40, 20, 40), mole), a)


GREY = (120, 120, 130)


def arms(c, k, a=1.0):
    """Both forearms side by side (seen from above, left on the left): the left one tans and ages with k."""
    for (x, tan) in ((330, k), (750, 0.0)):
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - 110, 800, x + 110, 1700), 100, 100)
        fill(c, p, lc(SKN, TAN, tan), a); stroke(c, p, WHITE, 6, a, glow=0.3)
        for j in range(int(14 * tan)):
            q = _R[j]; c.drawCircle(x - 80 + 160 * q[0], 860 + 780 * q[1], 6 + 6 * q[2], skia.Paint(AntiAlias=True, Color=col((90, 55, 35), a)))
        for j in range(int(6 * tan)):
            q = _R[30 + j]; yy = 900 + 700 * q[0]
            stroke(c, line((x - 60, yy), (x + 40, yy + 10)), (110, 70, 50), 3, a, glow=0)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # years of driving, your left arm by the window
        k = seg(u, 0.0, d)
        cam(c, lerp(0.95, 1.15, smooth(k)), 520, 1200, t=t)
        arm = car_from_above(c, t, arm_tan=0.5 * k)
        rays(c, t, -200, arm[1] - 300, arm[0], arm[1], YEL, a=0.8, n=4, stop=0.97)
    elif i == 1:                                 # its skin got darker and older than the right one
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        arms(c, k)
        glow_blob(c, 330, 1250, 300, ORANGE, 0.15 * k)
    elif i == 2:                                 # and you think the glass protects you
        k = seg(u, 0.4 * d, 0.8 * d)
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        g = skia.Path(); g.addRoundRect(skia.Rect.MakeLTRB(500, 760, 580, 1600), 20, 20); fill(c, g, CYAN, 0.15); stroke(c, g, CYAN, 6, 1.0, glow=0.6)
        rays(c, t, 0, 1180, 540, 1180, YEL, n=5, stop=0.95, gap=90)
        rays(c, t, 0, 1180, 1080, 1180, VIO, a=k, n=3, stop=0.95, gap=150, sp=1.3)
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(820, 1080, 1000, 1280), 80, 80); fill(c, p, SKN); stroke(c, p, WHITE, 5)
    elif i == 3:                                 # sunlight has two kinds of rays: one burns, one goes deep
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        c.drawCircle(540, 640 + 0 * k, 90, skia.Paint(AntiAlias=True, Color=col(YEL))); glow_blob(c, 540, 640, 220, YEL, 0.5)
        skin(c, 80, 1000, 1060, t, burn=seg(u, 0.3 * d, 0.7 * d))
        rays(c, t, 360, 760, 360, 1060 + 30, YEL, n=3, stop=1.0, gap=60)
        rays(c, t, 720, 760, 720, 1060 + 420 * k, VIO, n=3, stop=1.0, gap=60, sp=1.3)
    elif i == 4:                                 # the windscreen stops both; the side window lets the deep one through
        k = smooth(seg(u, 0.35 * d, 0.6 * d))
        cam(c, 0.95, 520, 1180, t=t)
        arm = car_from_above(c, t, arm_tan=0.5)
        for (col_, dx) in ((YEL, -40), (VIO, 40)):
            rays(c, t, CXC + dx, CT - 120, CXC + dx, CT + 200, col_, n=2, gap=40, stop=1.0)
        xmark(c, CR + 110, CT + 100, 36, seg(u, 0.1 * d, 0.3 * d))
        rays(c, t, -260, arm[1] - 80, CL - 10, arm[1] - 80, YEL, a=k, n=2, gap=50, stop=1.0)
        rays(c, t, -260, arm[1] + 40, arm[0] + 20, arm[1] + 40, VIO, a=k, n=2, gap=50, stop=1.0, sp=1.3)
        glow_blob(c, arm[0], arm[1], 160, VIO, 0.4 * k)
    elif i == 5:                                 # those rays age the skin and, over the years, raise skin-cancer risk
        k = smooth(seg(u, 0.1 * d, 0.95 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        skin(c, 80, 1000, 1020, t, age=k, mole=seg(u, 0.5 * d, d))
        rays(c, t, 540, 700, 540, 1460, VIO, n=4, gap=120, stop=1.0, sp=1.3)
        ring(c, 860, 800, 100, k, "سنين", RED, px=48)
    elif i == 6:                                 # one: sunscreen on your arm and face before the trip
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(280, 900, 520, 1700), 110, 110); fill(c, p, SKN); stroke(c, p, WHITE, 6, 1.0, glow=0.3)
        stroke(c, p, CYAN, 26, 0.5 * k, glow=1.2, core=False)
        tb = skia.Path(); tb.addRoundRect(skia.Rect.MakeLTRB(620, lerp(900, 1180, k) - 160, 760, lerp(900, 1180, k) + 160), 30, 30)
        fill(c, tb, (40, 60, 80)); stroke(c, tb, CYAN, 6, 1.0, glow=0.6)
        rays(c, t, 1080, 1300, 560, 1300, VIO, n=3, gap=90, stop=1.0 - 0.0 * k, sp=1.3)
        check(c, 400, 790, 44, seg(u, 0.7 * d, 0.88 * d))
    elif i == 7:                                 # two: wear long sleeves on long trips
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 0.95, 520, 1180, t=t)
        arm = car_from_above(c, t, arm_tan=0.3, sleeve=k)
        rays(c, t, -260, arm[1] + 40, arm[0] - 20, arm[1] + 40, VIO, n=2, gap=50, stop=1.0, sp=1.3)
        check(c, CL - 120, CT + 120, 40, seg(u, 0.7 * d, 0.88 * d))
    elif i == 8:                                 # three: fit a clear film that blocks these rays, a permitted one
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 0.95, 520, 1180, t=t)
        arm = car_from_above(c, t, arm_tan=0.3, film=k)
        rays(c, t, -260, arm[1] + 40, lerp(arm[0] - 20, CL - 18, k), arm[1] + 40, VIO, n=2, gap=50, stop=1.0, sp=1.3)
        glow_blob(c, arm[0], arm[1], 160, VIO, 0.4 * (1 - k))
        check(c, CL - 120, CT + 120, 40, seg(u, 0.7 * d, 0.88 * d))
    elif i == 9:                                 # and a mole that grows or changes colour, see a skin doctor
        k = smooth(seg(u, 0.05 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(140, 820, 940, 1500), 60, 60); fill(c, p, SKN); stroke(c, p, WHITE, 6)
        r = 30 + 40 * k
        m = skia.Path(); m.addOval(skia.Rect.MakeLTRB(540 - r * 1.3, 1160 - r, 540 + r, 1160 + r * 0.9)); fill(c, m, lc((110, 70, 45), (40, 20, 50), k))
        stroke(c, circle(540, 1160, 170), WHITE, 10, 1.0, glow=0.6); stroke(c, line((660, 1280), (780, 1400)), WHITE, 18, 1.0, glow=0.4)
        cr = seg(u, 0.65 * d, 0.85 * d)
        for (dx, dy) in ((0, 0),):
            stroke(c, line((860, 1640), (860, 1800)), GREEN, 26, cr, glow=1.0); stroke(c, line((780, 1720), (940, 1720)), GREEN, 26, cr, glow=1.0)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("سنين بتسوق… ودراعك الشمال جنب الشباك", -1.0, px=74)
    elif i == 1: C("جلده بقى أغمق… وأكبر من اليمين", 0.0, px=80)
    elif i == 2: C("وانت فاكر إن الإزاز حاميك", 0.0, color=RED, px=88)
    elif i == 3: C("أشعة بتحرق… وأشعة بتدخل جوه", 0.0, color=YEL, px=82)
    elif i == 4: C("الشباك الجانبي بيعدّي اللي بتدخل جوه", 0.0, color=RED, px=72)
    elif i == 5: C("بتعجّز الجلد… وتزوّد خطر سرطان الجلد", 0.0, color=RED, px=72)
    elif i == 6: step(c, u, 1); C("واقي شمس على دراعك ووشك", 0.3, color=GREEN, px=86)
    elif i == 7: step(c, u, 2); C("البس كم طويل", 0.3, color=GREEN, px=104)
    elif i == 8: step(c, u, 3); C("فيلم شفاف بيمنع الأشعة… مسموح بيه", 0.3, color=GREEN, px=74)
    elif i == 9: C("حسنة بتكبر أو بتغير لونها؟ دكتور جلدية", 0.0, color=CYAN, px=70)


def cfg():
    return cfg_default("drive", sfx=[(when(4, 0.4), "click", 0.05)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s67", cfg=cfg)
