# -*- coding: utf-8 -*-
"""Physics of Danger daily short J93: steam is worse than boiling water. Steam and boiling water are at the same
temperature, but steam turns back into water on the skin and gives up its latent heat of condensation (about
2260 kJ/kg) on top, so it delivers several times more heat: a deeper, faster burn. Open lids away from the face,
open microwave bags away from hands and face, cool a burn under cool running water for 20 minutes
(American Burn Association).
    python fisabil/cine/shorts/s93_steam_burn.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403

SCRIPT = os.path.join(HERE, "films", "shorts", "S93_steam_burn.md")
PRE = "FS-P093"; SECTION = {3, 6, 10}
CT = 1250; MX = 330; PX = 580                              # counter top, cook, pot
SKIN = (220, 150, 130); SKIN2 = (170, 90, 80); SKIN3 = (120, 60, 60)


def kitchen(c, t):
    dark(c); floor(c, FL); counter(c, CT)
    glow_blob(c, PX, CT + 10, 120, ORANGE, 0.4 + 0.1 * math.sin(t * 9))
    rim = pot(c, PX, CT, w=230, h=130)
    return rim


def skin_band(c, y, a=1.0, h=360):
    for k, (col_, hh) in enumerate(((SKIN, 0.25), (SKIN2, 0.4), (SKIN3, 0.35))):
        y0 = y + h * sum(q for _, q in ((SKIN, 0.25), (SKIN2, 0.4), (SKIN3, 0.35))[:k])
        p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(-300, y0, 1400, y0 + h * hh)); fill(c, p, col_, 0.85 * a)
    stroke(c, line((-300, y), (1400, y)), WHITE, 5, a, glow=0.4)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # you lifted the lid toward your face... the steam went into your eyes
        k = smooth(seg(u, 0.1 * d, 0.5 * d)); hit = seg(u, 0.45 * d, 0.7 * d)
        cam(c, 1.25, 470, 1150, t=t); rim = kitchen(c, t)
        lx, ly = lerp(PX, PX - 40, k), lerp(rim, rim - 150, k)
        puff(c, PX - 40, rim, t, 1.0, n=9, spread=120, rise=220 * (0.3 + k), dirx=-0.9 * k, sz=1.2)
        lid(c, lx, ly, lerp(0, 55, k))
        man(c, MX, t, facing=1, red=0.6 * hit, eyes=1 - 0.8 * hit, fear=hit, hands=(None, (lx - 125 * math.cos(math.radians(55 * k)), ly - 125 * math.sin(math.radians(55 * k)))), head_tilt=-10 * hit)
    elif i == 1:                                 # that burn is worse than having boiling water poured on you
        cam(c, 1.6, 420, 1050, t=t); rim = kitchen(c, t)
        puff(c, PX - 60, rim, t, 1.0, n=9, spread=120, rise=260, dirx=-0.8, sz=1.2)
        hc = head_c(hip(MX), PS, 1)
        man(c, MX, t, facing=1, red=0.9, eyes=0.1, fear=1.0, lean=-8, hands=((hc[0] + 40, hc[1] + 10), (hc[0] + 50, hc[1] - 10)))
    elif i == 2:                                 # steam and boiling water: both at the same degree
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL); counter(c, CT)
        for x, nm, st in ((300, "المية المغلية", False), (780, "البخار", True)):
            rim = pot(c, x, CT, w=250, h=150)
            if not st:
                water(c, rim + 30, t, 1.0, amp=4, x0=x - 120, x1=x + 120, fa=0.4, bottom=CT - 6)
                bubbles(c, x, CT - 20, t, n=7, rise=90, spread=90)
            else:
                puff(c, x, rim, t, 1.0, n=9, spread=140, rise=360, sz=1.3)
            label(c, nm, x, CT + 140, 64, CYAN if not st else WHITE)
            th = CT - 70
            stroke(c, line((x + 60, th), (x + 60, th - 300)), WHITE, 18, 1.0, glow=0.3)
            stroke(c, line((x + 60, th), (x + 60, th - 280 * smooth(seg(u, 0.1 * d, 0.5 * d)))), RED, 10, 1.0, glow=0.8)
            fill(c, circle(x + 60, th + 10, 24), RED, 1.0)
            label(c, "١٠٠ درجة", x + 60, th - 360, 62, RED, seg(u, 0.4 * d, 0.6 * d))
    elif i == 3:                                 # but when steam touches your skin it turns back into water
        cam(c, 1.0, CX, 1150, t=t); dark(c); skin_band(c, 1300)
        for j in range(14):
            q = RND[j]; ph = (t * 0.45 + q[0]) % 1.0
            x = 80 + 920 * q[1]; y = lerp(600, 1290, ph)
            if ph < 0.9: glow_blob(c, x, y, 46, WHITE, 0.35)
            else:
                fill(c, circle(x, 1290, 16), CYAN, 1.0); glow_blob(c, x, 1290, 40, CYAN, 0.4)
        label(c, "البخار", 900, 640, 64, WHITE, seg(u, 0.05 * d, 0.25 * d))
        label(c, "جلدك", 160, 1460, 70, WHITE, seg(u, 0.2 * d, 0.4 * d))
    elif i == 4:                                 # and as it turns back into water it dumps a big extra amount of heat
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        k = smooth(seg(u, 0.15 * d, 0.75 * d))
        vbar(c, 330, 1450, 200, 820, 0.11 * k, CYAN, 1.0, "المية المغلية", px=54)
        vbar(c, 750, 1450, 200, 820, 1.0 * k, RED, 1.0, "البخار", px=60)
        for j in range(4):
            q = (t * 1.2 + j / 4) % 1.0
            arrow(c, 750 + 60 * (j - 1.5), 1450 - 820 * k + 40, 750 + 60 * (j - 1.5), 1450 - 820 * k + 40 + 60 * q, ORANGE, 5, 0.6 * k * (1 - q), head=14)
    elif i == 5:                                 # so the burn is deeper, and faster
        cam(c, 1.0, CX, 1150, t=t); dark(c); skin_band(c, 900, h=700)
        stroke(c, line((CX, 880), (CX, 1620)), WHITE, 4, 0.5, glow=0)
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        for x, dep, colr in ((290, 0.25, ORANGE), (790, 0.8, RED)):
            p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x - 160, 900 - 60 * k * dep, x + 160, 900 + 700 * dep * k)); fill(c, p, colr, 0.5)
            stroke(c, p, colr, 5, 1.0, glow=0.8)
        label(c, "المية المغلية", 290, 820, 54, CYAN); label(c, "البخار", 790, 820, 60, WHITE)
    elif i == 6:                                 # one: open any lid away from your face, from the far side
        k = smooth(seg(u, 0.15 * d, 0.6 * d))
        cam(c, 1.25, 470, 1150, t=t); rim = kitchen(c, t)
        lx, ly = lerp(PX, PX - 30, k), lerp(rim, rim - 110, k)
        puff(c, PX + 60, rim, t, 1.0, n=9, spread=120, rise=260 * (0.3 + k), dirx=0.6 * k, sz=1.2)
        lid(c, lx, ly, lerp(0, -60, k))
        man(c, MX, t, facing=1, lean=-6 * k, hands=(None, (lx - 125 * math.cos(math.radians(60 * k)), ly + 125 * math.sin(math.radians(60 * k)))))
        check(c, 780, 860, 42, seg(u, 0.65 * d, 0.85 * d))
    elif i == 7:                                 # two: microwave popcorn bag and food, open it away from hands and face
        k = smooth(seg(u, 0.2 * d, 0.55 * d))
        cam(c, 1.2, 480, 1150, t=t); dark(c); floor(c, FL)
        hx = 590; hy = 1150
        man(c, MX, t, facing=1, lean=-8, hands=((hx - 30, hy + 10), (hx + 30, hy + 10)))
        bag = skia.Path(); bag.addRoundRect(skia.Rect.MakeLTRB(hx - 70, hy - 150, hx + 70, hy + 30), 12, 12)
        fill(c, bag, (200, 60, 50), 1.0); stroke(c, bag, WHITE, 5, 1.0, glow=0.4)
        stroke(c, line((hx - 70, hy - 150), (hx + 70, hy - 150)), YEL, 6, 1.0)
        if k > 0: puff(c, hx + 40, hy - 160, t, k, n=8, spread=60, rise=260, dirx=0.6, sz=1.1)
        check(c, 820, 840, 42, seg(u, 0.65 * d, 0.85 * d))
    elif i == 8:                                 # three: if burned, put it under running lukewarm water, 20 minutes
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        tx_, ty_ = 640, 900
        tp = skia.Path(); tp.moveTo(tx_ + 260, ty_ - 120); tp.lineTo(tx_, ty_ - 120); tp.lineTo(tx_, ty_ - 40)
        stroke(c, tp, WHITE, 22, 1.0, glow=0.3)
        for j in range(10):
            q = (t * 2.5 + j / 10) % 1.0
            stroke(c, line((tx_ - 6 + 3 * math.sin(j), ty_ - 40 + 280 * q), (tx_ - 6 + 3 * math.sin(j), ty_ - 10 + 280 * q)), CYAN, 6, 0.8, glow=0.8)
        stroke(c, line((tx_, ty_ - 40), (tx_, ty_ + 300)), CYAN, 14, 0.5, glow=1.0)
        man(c, 470, t, facing=1, hands=((tx_ - 10, ty_ + 210), (tx_ + 20, ty_ + 195)), lean=6)
        glow_blob(c, tx_, ty_ + 200, 70, ORANGE, 0.3 * (1 - seg(u, 0.2 * d, d)))
        ring(c, 860, 1330, 150, seg(u, 0.1 * d, 0.95 * d), "٢٠ دقيقة", GREEN, 1.0, px=62)
    elif i == 9:                                 # steam is not air... it is hidden fire
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL); counter(c, CT)
        rim = pot(c, CX, CT, w=260, h=150)
        puff(c, CX, rim, t, 1.0, n=10, spread=160, rise=520, sz=1.6)
        k = seg(u, 0.35 * d, 0.7 * d)
        flame(c, CX, rim - 60, 330 * k, t, 0.85 * k)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("شلت غطا الحلة ناحية وشك", -1.0, px=88)
    elif i == 1: C("أصعب من مية مغلية", 0.0, color=RED, px=100)
    elif i == 2: C("الاتنين في نفس الدرجة", 0.0, color=YEL, px=96)
    elif i == 3: C("لما يلمس جلدك بيرجع مية", 0.0, color=YEL, px=88)
    elif i == 4: C("حرارة كبيرة زيادة", 0.0, color=ORANGE, px=100)
    elif i == 5: C("الحرق بيبقى أعمق… وأسرع", 0.0, color=RED, px=88)
    elif i == 6: step(c, u, 1); C("افتح الغطا بعيد عن وشك", 0.3, color=GREEN, px=88)
    elif i == 7: step(c, u, 2); C("كيس الفشار… افتحه بعيد", 0.3, color=GREEN, px=88)
    elif i == 8: step(c, u, 3); C("تحت مية جارية فاترة", 0.3, color=GREEN, px=92)
    elif i == 9: C("البخار مش هوا… ده نار مستخبية", 0.0, color=ORANGE, px=78)


def cfg():
    return cfg_default("tense", sfx=[(when(0, 0.5), "whoosh", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s93", cfg=cfg)
