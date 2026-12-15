# -*- coding: utf-8 -*-
"""Physics of Danger daily short J53: an extension cord run under a rug. Current heats a cord a little (Joule heating,
P = I^2 R); under the rug that heat has nowhere to go, and being walked on every day breaks the insulation inside, so it
arcs and the rug catches fire. Rules: no cords under rugs or sofas, don't load many appliances on one strip, a hot cord
or a melted plug = unplug and replace, extension cords are for temporary use only.
    python fisabil/cine/shorts/s53_cordrug.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
from s32_wires import socket, strip, cable, lerp_c, room
from s47_sleeve import fire
from s48_microwave import wisp
from s14_jumpstart import spark

SCRIPT = os.path.join(HERE, "films", "shorts", "S53_cord_rug.md")
PRE = "FS-P053"; SECTION = {3, 6, 10}
RUG = (260, 840)                                            # rug span on the floor (side view)
RUGC = (120, 60, 70)
SX, SY = 980, FL - 90                                       # wall socket


def lamp(c, x, a=1.0, on=1.0):
    stroke(c, line((x, FL), (x, FL - 520)), WHITE, 8, a, glow=0.3)
    sh = skia.Path(); sh.moveTo(x - 90, FL - 470); sh.lineTo(x - 50, FL - 600); sh.lineTo(x + 50, FL - 600); sh.lineTo(x + 90, FL - 470); sh.close()
    fill(c, sh, YEL, 0.25 * on * a); stroke(c, sh, WHITE, 6, a, glow=0.4)
    glow_blob(c, x, FL - 520, 220, YEL, 0.3 * on * a)
    stroke(c, line((x - 60, FL), (x + 60, FL)), WHITE, 8, a, glow=0.3)


def scene(c, t, cover=1.0, scorch=0.0, hot=0.0, a=1.0):
    """Room side view: the cord runs from the wall socket along the floor to a lamp; the rug lies over it."""
    room(c, t, a)
    stroke(c, line((W - 40, 720), (W - 40, FL)), DIM, 6, a, glow=0.2)
    socket(c, SX, SY, 0.7, a, hot=0.5 * hot)
    p = skia.Path(); p.moveTo(SX, SY + 30); p.quadTo(SX - 20, FL - 8, SX - 80, FL - 8); p.lineTo(180, FL - 8)
    stroke(c, p, lerp_c(WHITE, RED, hot), 7, a, glow=0.3 + hot)
    lamp(c, 160, a)
    x1 = lerp(RUG[0], RUG[1], cover)
    if cover > 0.01:
        rg = skia.Path(); rg.addRoundRect(skia.Rect.MakeLTRB(RUG[0], FL - 26, x1, FL), 8, 8)
        fill(c, rg, lerp_c(RUGC, (30, 20, 20), scorch), a); stroke(c, rg, lerp_c((220, 120, 140), (90, 60, 50), scorch), 5, a, glow=0.5)
        for xx in range(int(RUG[0]) + 20, int(x1) - 10, 40): stroke(c, line((xx, FL - 20), (xx + 14, FL - 6)), (220, 140, 160), 3, 0.5 * a * (1 - scorch), glow=0, core=False)
        if scorch > 0:
            glow_blob(c, 560, FL - 20, 140 * scorch, (60, 30, 20), 0.8 * a)


def xsec(c, cx, cy, t, hot=0.0, cur=1.0, crack=0.0, arc=0.0, rug=0.0, a=1.0):
    """Close-up cross-section of the twin cord: two copper cores in insulation; dots = current; heat = red glow."""
    for sg in (-1, 1):
        ins = skia.Path(); ins.addCircle(cx + sg * 130, cy, 110); fill(c, ins, (40, 40, 48), a)
        stroke(c, ins, lerp_c(WHITE, (140, 100, 60), crack), 8, a, glow=0.3)
        core = skia.Path(); core.addCircle(cx + sg * 130, cy, 56); fill(c, core, lerp_c((230, 150, 90), RED, hot), a)
        stroke(c, core, lerp_c((230, 150, 90), RED, hot), 4, a, glow=0.6 + hot)
        if hot > 0: glow_blob(c, cx + sg * 130, cy, 200, RED, 0.35 * hot * a)
        for j in range(6):
            an = t * 3 * sg + j * math.pi / 3
            c.drawCircle(cx + sg * 130 + 30 * math.cos(an), cy + 30 * math.sin(an), 8, skia.Paint(AntiAlias=True, Color=col(YEL, cur * a)))
    if crack > 0:
        for sg in (-1, 1):
            p = skia.Path(); p.moveTo(cx + sg * 30, cy - 60); p.lineTo(cx + sg * 50, cy - 10); p.lineTo(cx + sg * 25, cy + 30); p.lineTo(cx + sg * 45, cy + 80)
            stroke(c, p, (20, 20, 24), 10, crack * a, glow=0, core=False); stroke(c, p, ORANGE, 3, crack * a, glow=0.6)
    if arc > 0: spark(c, cx, cy, t, arc, a=a, r=90)
    if rug > 0:
        rg = skia.Path(); rg.addRect(skia.Rect.MakeLTRB(cx - 460, cy - 260, cx + 460, cy - 150)); fill(c, rg, RUGC, rug * a); stroke(c, rg, (220, 120, 140), 6, rug * a, glow=0.5)
        fl = skia.Path(); fl.addRect(skia.Rect.MakeLTRB(cx - 460, cy + 112, cx + 460, cy + 150)); fill(c, fl, (40, 40, 48), rug * a); stroke(c, fl, DIM, 5, rug * a, glow=0.2)


def heat_arrows(c, cx, cy, t, k, trapped=0.0, a=1.0):
    for j in range(8):
        an = -math.pi / 2 + (j - 3.5) * 0.32; ph = (t * 0.9 + j / 8) % 1.0
        r0 = 200; r1 = r0 + (220 if trapped < 0.5 else 70) * ph
        x0, y0 = cx + r0 * math.cos(an), cy + r0 * math.sin(an) * 0.7
        x1, y1 = cx + r1 * math.cos(an), cy + r1 * math.sin(an) * 0.7
        arrow(c, x0, y0, x1, y1, RED, 6, k * a * math.sin(ph * math.pi), head=16)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # the extension cord under the rug, so nobody trips
        k = smooth(seg(u, 0.1 * d, 0.75 * d))
        cam(c, 1.0, 600, 1150, t=t); scene(c, t, cover=k)
        x = lerp(RUG[0] + 80, RUG[1] + 60, k); hp = hip(x)
        man(c, x, t, facing=-1, lean=35, walk=0.6, hands=((x - 70, FL - 30), (x - 60, FL - 24)))
    elif i == 1:                                 # months later the rug has gone dark and it smells of burning
        k = smooth(seg(u, 0.05 * d, 0.8 * d))
        cam(c, 1.6, 560, 1300, t=t); scene(c, t, scorch=k, hot=0.6 * k)
        wisp(c, 560, FL - 30, t, a=k, h=300, n=4)
    elif i == 2:                                 # and the fire starts under your feet
        k = seg(u, 0.1 * d, 0.6 * d)
        cam(c, 1.2, 560, 1180, t=t, shake=0.5 * k); scene(c, t, scorch=1.0, hot=1.0)
        man(c, 560, t, facing=1, fear=1.0, lean=-8, hands=(point(hip(560), PS, 1, -8, -40, -240), point(hip(560), PS, 1, -8, 70, -230)))
        fire(c, 560, FL - 20, 300, 240 * k, t)
    elif i == 3:                                 # every time current flows through the cord, it warms up a little
        k = seg(u, 0.1 * d, 0.9 * d)
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        xsec(c, CX, 1200, t, hot=0.35 * k)
        heat_arrows(c, CX, 1200, t, seg(u, 0.3 * d, 0.5 * d))
    elif i == 4:                                 # under the rug the heat has nowhere to go
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        xsec(c, CX, 1200, t, hot=0.35 + 0.65 * k, rug=1.0)
        heat_arrows(c, CX, 1200, t, 1.0, trapped=1.0)
    elif i == 5:                                 # stepping on it every day breaks the insulation inside, and it sparks
        k = seg(u, 0.05 * d, 0.6 * d); fs = 0.5 + 0.5 * math.cos(t * 5)
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        xsec(c, CX, 1300, t, hot=0.6, rug=1.0, crack=k, arc=seg(u, 0.6 * d, 0.7 * d) * (1.0 if (u % 0.4) < 0.25 else 0.4))
        sh = skia.Path(); y0 = 1300 - 270 - 60 * fs
        sh.moveTo(380, y0); sh.lineTo(380, y0 - 300); sh.lineTo(520, y0 - 300); sh.lineTo(520, y0 - 120); sh.lineTo(760, y0 - 60); sh.quadTo(790, y0 - 30, 770, y0); sh.close()
        fill(c, sh, (240, 236, 228)); stroke(c, sh, WHITE, 6, 1.0, glow=0.3)
        arrow(c, 600, y0 - 340, 600, y0 - 220, RED, 10, 1.0 - fs, head=26)
    elif i == 6:                                 # one: never run a cord under a rug or a sofa
        k = smooth(seg(u, 0.3 * d, 0.8 * d))
        cam(c, 1.0, CX, 1060, t=t); dark(c)
        rg = skia.Path(); rg.addRoundRect(skia.Rect.MakeLTRB(240, 900, 840, 1500), 20, 20); fill(c, rg, RUGC, 0.6); stroke(c, rg, (220, 120, 140), 6, 1.0, glow=0.5)
        stroke(c, line((W - 80, 700), (W - 80, 1700)), WHITE, 10, 1.0, glow=0.3)
        socket(c, W - 80, 1600, 0.6)
        bad = skia.Path(); bad.moveTo(W - 80, 1600); bad.lineTo(140, 1200)
        stroke(c, bad, RED, 7, 1.0 - k, glow=1.0, dash=(22, 14)); xmark(c, 540, 1200, 50, seg(u, 0.05 * d, 0.25 * d) * (1 - k))
        good = skia.Path(); good.moveTo(W - 80, 1600); good.lineTo(W - 80, 1640); good.lineTo(140, 1640); good.lineTo(140, 1200)
        stroke(c, good, GREEN, 7, 1.0, glow=1.0, trim=(0, k))
        c.drawCircle(140, 1200, 30, skia.Paint(AntiAlias=True, Color=col(YEL, 0.8)))
        check(c, 540, 1760, 45, seg(u, 0.8 * d, 0.95 * d))
    elif i == 7:                                 # two: don't plug many appliances into one strip
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        strip(c, CX, 1300, w=560, hot=k, n=4)
        for j in range(4):
            x = CX - 210 + 140 * j; a_ = seg(u, (0.05 + 0.12 * j) * d, (0.12 + 0.12 * j) * d)
            stroke(c, line((x, 1270), (x + (j - 1.5) * 60, 900)), lerp_c(WHITE, RED, k), 6, a_, glow=0.3 + k)
            b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x + (j - 1.5) * 60 - 50, 780, x + (j - 1.5) * 60 + 50, 900), 14, 14); stroke(c, b, WHITE, 5, a_)
        xmark(c, CX, 1520, 55, seg(u, 0.75 * d, 0.92 * d))
    elif i == 8:                                 # three: if the cord is hot or the plug has melted, unplug it and replace it
        k = smooth(seg(u, 0.35 * d, 0.6 * d))
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        socket(c, 820, 1100, 1.4, hot=0.8 * (1 - k))
        px = lerp(760, 440, k)
        pl = skia.Path(); pl.addRoundRect(skia.Rect.MakeLTRB(px - 120, 1040, px, 1160), 20, 20)
        fill(c, pl, lerp_c((40, 40, 48), (90, 40, 30), 1 - k)); stroke(c, pl, lerp_c(WHITE, RED, 1 - 0.5 * k), 7, 1.0, glow=1.0)
        for j in range(3): c.drawCircle(px - 90 + 30 * j, 1170 + 30 * j * (1 - k), 10, skia.Paint(AntiAlias=True, Color=col(ORANGE, 0.9 * (1 - k))))
        cb = skia.Path(); cb.moveTo(px - 120, 1100); cb.quadTo(px - 300, 1120, px - 380, 1400); stroke(c, cb, lerp_c(WHITE, RED, 1 - k), 9, 1.0, glow=0.6)
        forearm(c, (px - 360, 1000), (px - 140, 1050), 1.0)
        check(c, 540, 1560, 50, seg(u, 0.75 * d, 0.92 * d))
    elif i == 9:                                 # and an extension cord is for temporary use, not permanent
        k = seg(u, 0.05 * d, 0.9 * d)
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        strip(c, 400, 1300, w=380, n=3)
        ring(c, 780, 1060, 140, k, "مؤقت", CYAN, px=64)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("السلك تحت السجادة… محدش يتكعبل", -1.0, px=80)
    elif i == 1: C("بعد شهور… السجادة سودت", 0.0, px=92)
    elif i == 2: C("والنار ولعت تحت رجليك", 0.0, color=RED, px=96)
    elif i == 3: C("التيار في السلك بيسخنه", 0.0, color=YEL, px=96)
    elif i == 4: C("تحت السجادة… الحرارة محبوسة", 0.0, color=RED, px=86)
    elif i == 5: C("الدوس بيكسر العازل… فيعمل شرار", 0.0, color=RED, px=80)
    elif i == 6: step(c, u, 1); C("ما تحطش سلك تحت سجادة", 0.3, color=GREEN, px=92)
    elif i == 7: step(c, u, 2); C("ما تشبكش أجهزة كتير", 0.3, color=GREEN, px=96)
    elif i == 8: step(c, u, 3); C("سخن أو ساح؟ افصله وغيّره", 0.3, color=GREEN, px=90)
    elif i == 9: C("المشترك للمؤقت بس", 0.0, color=CYAN, px=100)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.1), "crackle", 0.08), (when(5, 0.6), "crackle", 0.06)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s53", cfg=cfg)
