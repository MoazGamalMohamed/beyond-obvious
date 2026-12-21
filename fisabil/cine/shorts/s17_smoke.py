# -*- coding: utf-8 -*-
"""Physics of Danger daily short J17: smoke rises and fills a room from the ceiling down; the clean air is low. Crawl.
    python fisabil/cine/shorts/s17_smoke.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from neon_j04 import fire

SCRIPT = os.path.join(HERE, "films", "shorts", "S17_crawl_smoke.md")
PRE = "FS-P017"; SECTION = {3, 6, 10}
SMK = (150, 150, 160); CEIL = 620
DOOR = (800, 990)
_R = np.random.default_rng(17).random((80, 4))


def smoke(c, t, low, a=1.0, top=CEIL):
    """Smoke layer from the ceiling down to y = low (lumpy lower edge)."""
    if low <= top: return
    c.drawRect(skia.Rect.MakeLTRB(-300, top - 400, W + 300, low - 40), skia.Paint(Color=col((70, 70, 78), 0.75 * a)))
    for j in range(26):
        q = _R[j]; x = (q[0] * (W + 400) - 200 + t * 30 * (q[1] - 0.5) * 3) % (W + 400) - 200
        y = lerp(top, low - 40, q[2]); r = 90 + 90 * q[3]
        c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(SMK, 0.20 * a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 40)))
    p = skia.Path(); p.moveTo(-300, low)
    for k in range(0, 15): p.lineTo(-300 + k * 120, low + 18 * math.sin(k * 1.3 + t * 1.5))
    stroke(c, p, SMK, 5, 0.7 * a, glow=0.6, core=False)

def room(c, t, a=1.0, door=0.0, under_glow=1.0, bed=True):
    dark(c); floor(c, FL, a)
    stroke(c, line((-300, CEIL), (W + 300, CEIL)), WHITE, 6, a, glow=0.3)
    x0, x1 = DOOR
    d = skia.Path(); d.addRect(skia.Rect.MakeLTRB(x0, FL - 560, x1, FL)); stroke(c, d, WHITE, 6, a)
    c.drawCircle(x0 + 30, FL - 280, 10, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))
    if under_glow > 0:
        c.drawRect(skia.Rect.MakeLTRB(x0, FL - 10, x1, FL), skia.Paint(Color=col(ORANGE, a * under_glow)))
        glow_blob(c, (x0 + x1) / 2, FL - 10, 140, ORANGE, 0.5 * under_glow * a * (0.8 + 0.2 * math.sin(t * 7)))
    if bed:
        b = skia.Path(); b.addRect(skia.Rect.MakeLTRB(60, FL - 170, 560, FL - 80)); fill(c, b, (24, 26, 34), a); stroke(c, b, WHITE, 6, a)
        stroke(c, line((60, FL - 80), (60, FL)), WHITE, 6, a); stroke(c, line((560, FL - 80), (560, FL)), WHITE, 6, a)
        stroke(c, line((60, FL - 170), (60, FL - 330)), WHITE, 6, a)
        pl = skia.Path(); pl.addRoundRect(skia.Rect.MakeLTRB(80, FL - 215, 210, FL - 170), 20, 20); stroke(c, pl, DIM, 5, a)

def crawl(c, x, t, s=1.6, a=1.0, move=1.0, **kw):
    """On hands and knees, facing +x."""
    ph = t * 5 * move
    hip = (x, FL - 62 * s)
    figure(c, hip, s, t, a, facing=1, lean=72, gaze=0.8, arm_len=56, leg_len=34, knee=(1, 1),
           hands=((x + 118 * s + 14 * s * math.sin(ph), FL), (x + 128 * s - 14 * s * math.sin(ph), FL)),
           feet=((x - 70 * s - 10 * s * math.sin(ph), FL), (x - 64 * s + 10 * s * math.sin(ph), FL)), **kw)
    return hip

def breath(c, x, y, t, color, a=1.0, inward=True):
    for j in range(6):
        ph = (t * 1.2 + j / 6) % 1.0
        xx = lerp(x + 140, x, ph) if inward else lerp(x, x + 140, ph)
        c.drawCircle(xx, y + 20 * math.sin(j + t * 3), 9, skia.Paint(AntiAlias=True, Color=col(color, a * math.sin(ph * math.pi))))

def mol(c, x, y, label, color, s=1.0, a=1.0):
    p = skia.Path(); p.addCircle(x, y, 46 * s); fill(c, p, color, 0.25 * a); stroke(c, p, color, 5, a, glow=1.0)
    text(c, label, x, y + 2, 40 * s, color, a, maxw=86 * s)

def building(c, t, a=1.0):
    b = skia.Path(); b.addRect(skia.Rect.MakeLTRB(80, 560, 620, FL)); fill(c, b, (18, 19, 26), a); stroke(c, b, WHITE, 6, a)
    for r in range(4):
        for k in range(3):
            w = skia.Path(); x0 = 130 + k * 170; y0 = 620 + r * 210; w.addRect(skia.Rect.MakeLTRB(x0, y0, x0 + 100, y0 + 130))
            hot = (r == 1 and k == 1)
            fill(c, w, ORANGE if hot else (30, 40, 60), (0.5 if hot else 0.4) * a); stroke(c, w, ORANGE if hot else DIM, 4, a, glow=0.8 if hot else 0)
    for j in range(10):
        ph = (t * 0.3 + j / 10) % 1.0
        c.drawCircle(390 + 40 * math.sin(j) + 120 * ph, 790 - 600 * ph, 50 + 90 * ph, skia.Paint(AntiAlias=True, Color=col(SMK, 0.25 * (1 - ph) * a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 30)))
    fire(c, 410, 830, 70, 90, t, 0.8 * a)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # wakes up: the room is full of smoke
        k = smooth(seg(u, 0.15 * d, 0.6 * d))
        cam(c, lerp(1.2, 1.3, seg(u, 0, d)), CX, 1110, t=t)
        room(c, t)
        hp = (300, FL - 190)
        figure(c, hp, 1.4, t, 1.0, facing=1, lean=lerp(-88, -8, k), gaze=lerp(0, 0.6, k), fear=0.8 * k, arm_len=52,
               feet=((540, FL - 186), (530, FL - 180)), hands=((hp[0] - 40, FL - 176), None), knee=(1, 1), leg_len=40)
        smoke(c, t, lerp(900, 1000, k))
    elif i == 1:                                 # stands up and runs for the door, head right in the smoke
        k = smooth(seg(u, 0.05 * d, 0.9 * d))
        cam(c, 1.2, CX, 1110, t=t); room(c, t)
        x = lerp(420, 700, k)
        man(c, x, t, s=1.7, facing=1, walk=1.0, fear=1.0, red=0.4, hands=(None, at(x, 1, 40, -156, s=1.7)))
        smoke(c, t, 1080)
    elif i == 2:                                 # the most dangerous air in the room: at head height
        cam(c, 2.2, 640, 1020, t=t); room(c, t)
        x = 640; hp = hip(x, s=1.7)
        man(c, x, t, s=1.7, facing=1, fear=1.0, red=0.6, eyes=0.4, hands=(None, at(x, 1, 40, -156, s=1.7)))
        smoke(c, t, 1100)
        mo = point(hp, 1.7, 1, 0, *MOUTH); breath(c, mo[0], mo[1], t, (90, 90, 100))
        xmark(c, 820, 1000, 70, seg(u, 0.3 * d, 0.5 * d), 1.0, w=12)
    elif i == 3:                                 # hot smoke rises and fills the room from the ceiling down
        k = smooth(seg(u, 0.0, d))
        cam(c, 1.0, CX, 1040, t=t); room(c, t, bed=False, under_glow=0.0)
        fire(c, 300, FL, 160, 220, t)
        for j in range(4):
            ph = (t * 0.8 + j / 4) % 1.0; arrow(c, 300 + 40 * math.sin(j), FL - 260 - 500 * ph, 300 + 40 * math.sin(j), FL - 340 - 500 * ph, SMK, 7, math.sin(ph * math.pi), head=22)
        smoke(c, t, lerp(CEIL + 120, 1150, k))
        stroke(c, line((W - 120, CEIL + 10), (W - 120, lerp(CEIL + 120, 1150, k) - 30)), ORANGE, 8, 1.0, glow=1.0)
        arrow(c, W - 120, lerp(CEIL + 120, 1150, k) - 120, W - 120, lerp(CEIL + 120, 1150, k), ORANGE, 8, 1.0, head=26)
    elif i == 4:                                 # toxic gases: a few breaths and he goes down
        k = smooth(seg(u, 0.45 * d, 0.85 * d))
        cam(c, 1.2, CX, 1110, t=t); room(c, t)
        smoke(c, t, 1100)
        x = 520
        figure(c, (x, lerp(FL - LEG * 1.7, FL - 40, k)), 1.7, t, 1.0, facing=1, lean=lerp(0, -80, k), fear=1 - k, eyes=1 - k, red=0.5,
               arm_len=52, feet=((x - 20, FL), (x + 20, FL)) if k < 0.5 else ((x + 160, FL - 10), (x + 170, FL - 4)))
        for j, (lab, colr) in enumerate((("CO", RED), ("HCN", ORANGE), ("CO", RED))):
            mol(c, 220 + 300 * j + 20 * math.sin(t + j), 820 + 60 * (j % 2), lab, colr, 1.2, seg(u, 0.05 * d + 0.15 * j, 0.25 * d + 0.15 * j))
    elif i == 5:                                 # most fire deaths are from the smoke, not the flames
        cam(c, 1.0, CX, 960, t=t); dark(c)
        k = smooth(seg(u, 0.15 * d, 0.7 * d))
        for j in range(14):
            q = _R[j + 30]; c.drawCircle(330 + 160 * (q[0] - 0.5), 1050 + 160 * (q[1] - 0.5), 70 + 50 * q[2], skia.Paint(AntiAlias=True, Color=col(SMK, 0.35), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 20)))
        fire(c, 760, 1150, 120, 180, t)
        hb = lerp(0, 520, k); hs = lerp(0, 140, k)
        for x, h, colr in ((330, hb, RED), (760, hs, ORANGE)):
            c.drawRect(skia.Rect.MakeLTRB(x - 80, 1750 - h, x + 80, 1750), skia.Paint(Color=col(colr, 0.55)))
            stroke(c, line((x - 80, 1750 - h), (x + 80, 1750 - h)), colr, 6, 1.0, glow=1.0)
        stroke(c, line((160, 1750), (920, 1750)), WHITE, 5, 1.0)
        text(c, "دخان", 330, 1820, 60, RED, 1.0, maxw=300); text(c, "نار", 760, 1820, 60, ORANGE, 1.0, maxw=300)
    elif i == 6:                                 # one: get down and crawl, the clean air is low
        k = smooth(seg(u, 0.1 * d, 0.95 * d))
        cam(c, 1.2, CX, 1110, t=t); room(c, t)
        smoke(c, t, 1150)
        c.drawRect(skia.Rect.MakeLTRB(-200, 1180, W + 200, FL), skia.Paint(Color=col(GREEN, 0.07)))
        stroke(c, line((-200, 1180), (W + 200, 1180)), GREEN, 4, 0.8, glow=0.8, dash=(20, 14))
        crawl(c, lerp(280, 620, k), t)
        text(c, "الهوا النضيف", 270, 1240, 50, GREEN, 1.0, maxw=300)
    elif i == 7:                                 # two: back of the hand on the door; hot: don't open it
        cam(c, 1.0, CX, 960, t=t); dark(c)
        k = smooth(seg(u, 0.1 * d, 0.45 * d)); hot = smooth(seg(u, 0.45 * d, 0.7 * d))
        d_ = skia.Path(); d_.addRect(skia.Rect.MakeLTRB(560, 560, 1100, 1800)); fill(c, d_, (40, 20, 14) if hot else (24, 24, 30), 0.3 + 0.5 * hot); stroke(c, d_, ORANGE if hot > 0.5 else WHITE, 8, 1.0, glow=hot)
        glow_blob(c, 830, 1180, 500, ORANGE, 0.35 * hot)
        c.drawCircle(620, 1180, 18, skia.Paint(AntiAlias=True, Color=col(WHITE)))
        hx = lerp(200, 540, k)
        forearm(c, (hx - 520, 1500), (hx, 1150), 1.5)
        palm(c, hx + 10, 1150, 1.5, ang=-90)
        for j in range(3):
            ph = (t * 1.5 + j / 3) % 1.0; p = skia.Path(); p.moveTo(700 + 120 * j, 1000 - 200 * ph)
            p.cubicTo(720 + 120 * j, 960 - 200 * ph, 680 + 120 * j, 930 - 200 * ph, 700 + 120 * j, 890 - 200 * ph)
            stroke(c, p, ORANGE, 5, hot * math.sin(ph * math.pi), glow=1.0)
        xmark(c, 830, 1500, 110, seg(u, 0.72 * d, 0.85 * d), 1.0, w=16)
    elif i == 8:                                 # three: close doors behind you; the stairs, never the lift
        w = 0.45 * d; k = smooth(seg(u, 0.05 * d, w))
        cam(c, 1.0, CX, 960, t=t); dark(c)
        if u < w:
            floor(c, FL); smoke(c, t, 900 + 200 * k, top=400)
            x0, x1 = 300, 520
            fr = skia.Path(); fr.addRect(skia.Rect.MakeLTRB(x0, FL - 600, x1, FL)); stroke(c, fr, WHITE, 6, 1.0)
            dw = (x1 - x0) * lerp(0.15, 1.0, k)
            dp = skia.Path(); dp.addRect(skia.Rect.MakeLTRB(x0, FL - 600, x0 + dw, FL)); fill(c, dp, (30, 30, 38)); stroke(c, dp, GREEN, 6, 1.0, glow=k)
            man(c, 700, t, s=1.7, facing=-1, hands=(None, (x0 + dw + 10, FL - 300)), lean=8)
        else:
            v = smooth(seg(u, w, w + 0.6))
            st = skia.Path(); st.moveTo(140, 1600)
            for j in range(6): st.lineTo(140 + 60 * j, 1600 - 70 * j); st.lineTo(200 + 60 * j, 1600 - 70 * j)
            stroke(c, st, GREEN, 8, v, glow=1.0); check(c, 330, 1700, 70, seg(u, w + 0.3, w + 0.7))
            el = skia.Path(); el.addRect(skia.Rect.MakeLTRB(640, 1100, 920, 1600)); stroke(c, el, WHITE, 7, v)
            stroke(c, line((780, 1100), (780, 1600)), WHITE, 5, v)
            for sg in (-1, 1):
                tr = skia.Path(); tr.moveTo(780 + sg * 0, 1040 - sg * 30); tr.lineTo(760, 1040 + sg * 0); tr.lineTo(800, 1040); tr.close()
            text(c, "أسانسير", 780, 1680, 48, WHITE, v, maxw=300)
            xmark(c, 780, 1350, 140, seg(u, w + 0.4, w + 0.8), 1.0, w=16)
    elif i == 9:                                 # once out, don't go back in
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, 1000, t=t); dark(c); sky(c, t, 0.5); floor(c, FL)
        building(c, t)
        x = lerp(700, 860, k)
        man(c, x, t, s=1.5, facing=-1, gaze=-0.6, walk=1.0 * (k < 1), fear=0.3)
        arrow(c, 830, 1050, 660, 1050, RED, 9, seg(u, 0.6 * d, 0.7 * d), head=28)
        xmark(c, 745, 1050, 80, seg(u, 0.7 * d, 0.85 * d), 1.0, w=12)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("الأوضة مليانة دخان", -1.0, px=100)
    elif i == 1: C("تجري ناحية الباب؟", 0.0, color=YEL, px=100)
    elif i == 2: C("أخطر مكان تتنفس فيه", 0.0, color=RED, px=100)
    elif i == 3: C("الدخان بيملا من السقف", 0.0, color=ORANGE, px=96)
    elif i == 4: C("كام نفس… ويوقعوك", 0.0, color=RED, px=100)
    elif i == 5: C("بيموتوا من الدخان… مش من النار", 0.0, color=RED, px=84)
    elif i == 6: step(c, u, 1); C("امشي على إيديك ورجليك", 0.3, color=GREEN, px=92)
    elif i == 7: step(c, u, 2); C("الباب سخن؟ ما تفتحوش", 0.3, color=ORANGE, px=92)
    elif i == 8: step(c, u, 3); C("اقفل الأبواب… والسلم", 0.3, color=GREEN, px=92)
    elif i == 9: C("ما ترجعش تاني", 0.3, color=RED, px=110)


def cfg():
    return cfg_default("tense", sfx=[(when(0, 0.15), "alarm", 0.08), (when(0, 0.6), "alarm", 0.06), (when(2, 0.3), "boom", 0.08),
                                      (when(4, 0.8), "boom", 0.14), (when(7, 0.45), "rise", 0.10), (when(8, 0.4), "click", 0.12),
                                      (when(9, 0.65), "whoosh", 0.10)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s17", cfg=cfg)
