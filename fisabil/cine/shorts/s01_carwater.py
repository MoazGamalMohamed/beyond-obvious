# -*- coding: utf-8 -*-
"""Physics of Danger daily short J01 (9:16 short of film J01): your car fell into the water.
Water outside presses on the door (about 180 kg-force with water at half the door, over half a tonne at the window
line), so the door will not open; the car floats roughly 30 s to 2 min. Seatbelt, window (not the door), out, children
first; if the window will not go down, break the side window at its corner (Giesbrecht, Univ. of Manitoba).
    python fisabil/cine/shorts/s01_carwater.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import neon as N
from neon_j01 import water, bubbles, splash, buckle, bigwin, cracks, hammer
from s39_balcony import kid, KS

SCRIPT = os.path.join(HERE, "films", "shorts", "S01_car_in_water.md")
PRE = "FS-P001"; SECTION = {3, 6, 10}


def vcar(c, x, y, s, t, rot=0.0, **kw):
    """Film car with wheels on (x, y), scaled s, rotated rot degrees (nose = +x)."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.translate(0, -N.G)
    N.car(c, 0, t, **kw); c.restore()


def night(c):
    dark(c)
    for j in range(40):
        q = math.sin(j * 12.9898) * 43758.5453 % 1.0; r = math.sin(j * 78.233) * 12345.678 % 1.0
        c.drawCircle(1080 * q, 560 + 500 * r, 2.2, skia.Paint(AntiAlias=True, Color=col(WHITE, 0.35)))


def door_cut(c, lvl, t, push=0.0, a=1.0, big=False):
    """Door seen side-on, water outside (right) up to fraction lvl of the door, pressure arrows growing with depth."""
    x0, x1, y0, y1 = 400, 740, 760, 1560                     # door panel
    wy = lerp(y1, y0 + 150, lvl)
    wp = skia.Path(); wp.addRect(skia.Rect.MakeLTRB(x1, wy, 1200, 1700)); fill(c, wp, (8, 36, 84), 0.75 * a)
    stroke(c, line((x1, wy), (1200, wy)), CYAN, 5, a, glow=1.0)
    d = skia.Path(); d.addRoundRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), 24, 24); fill(c, d, (20, 22, 28), a); stroke(c, d, WHITE, 7, a)
    win = skia.Path(); win.addRoundRect(skia.Rect.MakeLTRB(x0 + 40, y0 + 30, x1 - 40, y0 + 260), 18, 18); stroke(c, win, CYAN, 5, a, glow=0.6)
    stroke(c, line((x1 - 120, y0 + 330), (x1 - 50, y0 + 330)), WHITE, 7, a)
    n = 9
    for j in range(n):
        y = lerp(wy + 30, y1 - 20, j / (n - 1))
        if y >= y1: continue
        L = (y - wy) / (y1 - y0) * 270 + 20
        arrow(c, x1 + 30 + L, y, x1 + 30, y, CYAN, 6, a, head=18)
    if push > 0:
        man(c, x0 - 190, t, y=y1, facing=1, lean=12, hands=((x0 - 6, 1130), (x0 - 6, 1190)), fear=0.8)
        arrow(c, x0 - 90, 1060, x0 - 14, 1060, WHITE, 5, push * a, head=14)
    return wy


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # your car fell into the water
        k = smooth(seg(u, 0.0, 0.7 * d))
        cam(c, lerp(1.25, 1.0, k), 540, 1150, t=t, shake=0.6 * (1 - k)); night(c)
        vcar(c, 540, lerp(1150, 1360, k) + 8 * math.sin(t * 2), 0.95, t, rot=lerp(28, 10, k), fear=1.0, hands=1.0)
        water(c, 1200, t, amp=10)
        splash(c, 640, 1200, seg(u, 0.0, 0.5 * d))
        bubbles(c, 700, 1500, t, n=12, rise=300)
    elif i == 1:                                 # and the door won't open
        k = seg(u, 0.1 * d, 0.9 * d)
        cam(c, 1.35, 520, 1250, t=t, shake=0.25 * math.sin(t * 13) ** 2); night(c)
        vcar(c, 540, 1420 + 6 * math.sin(t * 2), 0.95, t, rot=6, fear=1.0, hands=0.0, duck=0.3 * abs(math.sin(t * 6)))
        water(c, 1250, t, amp=8)
        xmark(c, 583, 1233, 44, seg(u, 0.45 * d, 0.65 * d))
    elif i == 2:                                 # the first thing your mind tells you to do... will kill you
        k = smooth(seg(u, 0.0, 0.9 * d))
        cam(c, lerp(1.3, 1.6, k), 520, 1240, t=t, shake=0.4); night(c)
        vcar(c, 540, 1420, 0.95, t, rot=6, fear=1.0, duck=0.4 * abs(math.sin(t * 7)))
        water(c, lerp(1250, 1120, k), t, amp=8)
        glow_blob(c, 480, 1190, 240, RED, 0.35 + 0.25 * math.sin(t * 8))
    elif i == 3:                                 # water outside pushes on the door: at half the door, 180 kg
        k = smooth(seg(u, 0.05 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        door_cut(c, 0.5 * k, t)
        if k > 0.9: text(c, "١٨٠ كيلو", 900, 1680, 70, CYAN, seg(u, 0.6 * d, 0.75 * d))
    elif i == 4:                                 # at the window: more than half a tonne, no human can push it
        k = smooth(seg(u, 0.05 * d, 0.5 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        door_cut(c, lerp(0.5, 1.0, k), t, push=1.0, big=True)
        text(c, "نص طن", 900, 1680, 76, RED, seg(u, 0.4 * d, 0.55 * d))
        xmark(c, 210, 800, 46, seg(u, 0.65 * d, 0.8 * d))
    elif i == 5:                                 # but the car floats from half a minute to two minutes: that's your time
        k = seg(u, 0.0, d)
        cam(c, 1.05, 540, 1250, t=t); night(c)
        vcar(c, 540, lerp(1330, 1420, k) + 8 * math.sin(t * 2), 0.95, t, rot=lerp(8, 14, k), fear=0.6)
        water(c, 1200, t, amp=8)
        bubbles(c, 760, 1500, t, n=10)
        ring(c, 840, 960, 100, k, "دقيقتين", YEL, px=40)
    elif i == 6:                                 # one: unbuckle
        k = smooth(seg(u, 0.35 * d, 0.6 * d))
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        buckle(c, 400, 1050, k, t, s=1.5)
    elif i == 7:                                 # two: open the window, not the door
        k = smooth(seg(u, 0.15 * d, 0.7 * d))
        cam(c, 1.4, 520, 1240, t=t); night(c)
        vcar(c, 540, 1420, 0.95, t, rot=4, fear=0.4, glass=1.0 - k)
        water(c, 1260, t, amp=6)
        xmark(c, 583, 1233, 34, seg(u, 0.05 * d, 0.2 * d))
        check(c, 500, 1150, 40, seg(u, 0.7 * d, 0.85 * d))
    elif i == 8:                                 # three: get out of the window straight away, kids before you
        k = smooth(seg(u, 0.05 * d, 0.5 * d)); k2 = smooth(seg(u, 0.5 * d, 0.95 * d))
        cam(c, 1.2, 500, 1220, t=t); night(c)
        CY_ = 1480; wb = CY_ - 200 * N.CS * 0.95                 # window bottom
        vcar(c, 540, CY_, 0.95, t, rot=0, occupant=False, glass=0.0)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-2000, -2000, 4000, wb))
        kid(c, (lerp(500, 250, k), lerp(wb + 70, 1150, k)), KS * 1.1, t, f=-1, lean=-10,
            hands=((lerp(440, 170, k), lerp(wb - 60, 1080, k)), (lerp(460, 190, k), lerp(wb - 50, 1090, k))))
        man(c, 560, t, y=lerp(wb + 330, wb + 160, k2), facing=-1, s=1.25, lean=-10, gaze=0.4,
            hands=((470, wb - 75), (500, wb - 70)))
        c.restore()
        water(c, 1215, t, amp=7)
        arrow(c, 230, 1010, 90, 950, GREEN, 8, k, head=22)
    elif i == 9:                                 # if the window won't go down, break the side window at the corner, not the middle
        hit = 0.45 * d
        cam(c, 1.0, CX, 1050, t=t); dark(c)
        ck = seg(u, hit, hit + 0.25 * d)
        cx0, cy0 = -185, -205                       # window corner in window coords
        def g(cc):
            cc.drawPaint(skia.Paint(Color=col((8, 36, 84), 0.5)))
            if ck > 0: cracks(cc, cx0, cy0, ck, 420, n=12, w=1.0, a0=-75, a1=10, web=True)
        S = 2.8
        bigwin(c, 540, 1050, S, g, glass=0.14, color=GREEN if ck > 0.6 else WHITE)
        sx, sy = 540 + (cx0 + 22) * S, 1050 + (cy0 + 239) * S
        mx, my = 540 + (-20 + 22) * S, 1050 + (-240 + 239) * S
        xmark(c, mx, my, 40, seg(u, 0.05 * d, 0.2 * d) * (1 - seg(u, 0.3 * d, 0.4 * d)))
        c.save(); c.translate(sx, sy); c.scale(2.0, 2.0)
        hammer(c, 0, 0, lerp(0.25, 1.0, ein(seg(u, 0.15 * d, hit))), a=1 - seg(u, hit + 0.2 * d, hit + 0.4 * d), ang=25); c.restore()
        check(c, sx + 40, sy + 230, 40, seg(u, 0.75 * d, 0.9 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("عربيتك وقعت جوه المية", 0.0, px=96)
    elif i == 1: C("والباب مش راضي يتفتح", 0.0, color=RED, px=96)
    elif i == 2: C("أول حاجة مخك هيقولها… هتموتك", 0.0, color=RED, px=80)
    elif i == 3: C("المية بتزق الباب… ١٨٠ كيلو", 0.0, color=CYAN, px=84)
    elif i == 4: C("عند الشباك: أكتر من نص طن", 0.0, color=RED, px=84)
    elif i == 5: C("بتعوم من نص دقيقة لدقيقتين… ده وقتك", 0.0, color=YEL, px=68)
    elif i == 6: step(c, u, 1); C("فك الحزام", 0.3, color=GREEN, px=110)
    elif i == 7: step(c, u, 2); C("افتح الشباك… مش الباب", 0.3, color=GREEN, px=92)
    elif i == 8: step(c, u, 3); C("اطلع على طول… والعيال قبلك", 0.3, color=GREEN, px=82)
    elif i == 9: C("اكسر الشباك من الركن… مش من النص", 0.0, color=CYAN, px=74)


def cfg():
    return cfg_default("tense", sfx=[(when(0, 0.05), "drop", 0.08), (when(9, 0.45), "crackle", 0.06)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s01", cfg=cfg)
