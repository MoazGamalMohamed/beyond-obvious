# -*- coding: utf-8 -*-
"""Physics of Danger daily short J43: shisha in a closed room. Burning charcoal gives off carbon monoxide, which has
no colour or smell and holds on to the blood far harder than oxygen does.
    python fisabil/cine/shorts/s43_shisha.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s23_heater import room, mol, CEIL, WIN
from s36_garage import cell
from s29_heatstroke import brain
from s40_cramps import sitter

SCRIPT = os.path.join(HERE, "films", "shorts", "S43_shisha.md")
PRE = "FS-P043"; SECTION = {3, 7, 10}
SH = (560, FL)                                              # shisha base
WIN2 = (760, 1000, 780, 1060)                               # second window (right wall)
DOOR = (820, 1020)                                          # door x range on the right
_R = np.random.default_rng(43).random((80, 4))


def shisha(c, t, a=1.0, x=SH[0], y=SH[1], s=1.0, glow_=1.0):
    v = skia.Path(); v.moveTo(x - 70 * s, y); v.quadTo(x - 110 * s, y - 120 * s, x - 20 * s, y - 170 * s)
    v.lineTo(x + 20 * s, y - 170 * s); v.quadTo(x + 110 * s, y - 120 * s, x + 70 * s, y); v.close()
    fill(c, v, (20, 40, 50), a); stroke(c, v, CYAN, 6, a, glow=0.6)
    stroke(c, line((x, y - 170 * s), (x, y - 420 * s)), WHITE, 8, a)
    tray = skia.Path(); tray.addOval(skia.Rect.MakeLTRB(x - 70 * s, y - 330 * s, x + 70 * s, y - 300 * s)); stroke(c, tray, WHITE, 5, a)
    bw = skia.Path(); bw.moveTo(x - 40 * s, y - 460 * s); bw.lineTo(x + 40 * s, y - 460 * s); bw.lineTo(x + 20 * s, y - 420 * s); bw.lineTo(x - 20 * s, y - 420 * s); bw.close()
    stroke(c, bw, WHITE, 5, a)
    for j in range(3):                                      # glowing coals on the bowl
        cx_ = x - 26 * s + 26 * s * j; cy_ = y - 476 * s
        c.drawRoundRect(skia.Rect.MakeLTRB(cx_ - 12 * s, cy_ - 10 * s, cx_ + 12 * s, cy_ + 10 * s), 4, 4,
                        skia.Paint(AntiAlias=True, Color=col(ORANGE, a * (0.7 + 0.3 * math.sin(t * 3 + j)))))
    glow_blob(c, x, y - 476 * s, 90 * s, ORANGE, 0.5 * a * glow_)
    return (x, y - 490 * s)

def hose(c, frm, to, a=1.0):
    p = skia.Path(); p.moveTo(*frm); p.cubicTo(frm[0] - 60, frm[1] + 200, to[0] + 80, to[1] + 220, *to); stroke(c, p, CYAN, 6, a, glow=0.5)

def co_cloud(c, t, k, a=1.0, x0=0, x1=W, y0=CEIL + 40, y1=FL - 40, visible=0.5):
    """CO filling the room: grey molecules drifting, k 0..1 = how full; visible = how much we show of the invisible gas."""
    n = int(40 * k)
    for j in range(n):
        q = _R[j]
        x = lerp(x0, x1, (q[0] + 0.03 * math.sin(t * 0.5 + j)) % 1.0); y = lerp(y0, y1, (q[1] + 0.02 * math.cos(t * 0.6 + j)) % 1.0)
        mol(c, x, y, "CO", 0.8, visible * a)

def friends(c, t, a=1.0, head=0.0, nod=0.0, hose_=True):
    """Two friends on the floor either side of the shisha. head = first one's headache, nod = second one's drowsiness."""
    p1 = sitter(c, 250, t, a, red=0.3 * head, head_tilt=-8 * head,
                hands=(point((250, FL - 30), PS, 1, 0, 52, -196) if head > 0.3 else None, None))
    if head > 0: glow_blob(c, *point(p1, PS, 1, 0, 10, -200), 80, RED, 0.45 * head * (0.6 + 0.4 * math.sin(t * 5)))
    hp2 = (870, FL - 30)
    figure(c, hp2, PS, t, a, facing=-1, feet=((775, FL), (755, FL)), knee=(-1, -1), eyes=lerp(1, 0.25, nod),
           head_tilt=lerp(0, 22, nod) * (0.6 + 0.4 * math.sin(t * 1.2)), gaze=-0.4)
    return p1, hp2


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # sitting with a shisha, windows shut against the cold
        k = smooth(seg(u, 0.0, d))
        cam(c, lerp(1.0, 1.12, k), CX, 1090, t=t); room(c, t, bed=False)
        top = shisha(c, t); p1, p2 = friends(c, t)
        hose(c, (SH[0] - 40, SH[1] - 250), point(p1, PS, 1, 0, 40, -180))
        for j in range(3):
            ph = (u * 0.4 + j / 3) % 1.0
            c.drawCircle(top[0] + 20 * math.sin(t + j), top[1] - 260 * ph, 30 + 50 * ph,
                         skia.Paint(AntiAlias=True, Color=col(WHITE, 0.10 * math.sin(ph * math.pi)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 20)))
        stroke(c, line((WIN[0] + 140, WIN[2] + 10), (WIN[0] + 140, WIN[3] - 10)), CYAN, 8, seg(u, 0.4 * d, 0.6 * d), glow=0.8)
    elif i == 1:                                 # one gets a headache, the other gets sleepy
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.25, CX, 1235, t=t); room(c, t, bed=False)
        shisha(c, t); friends(c, t, head=k, nod=k)
    elif i == 2:                                 # and nobody suspects a thing
        k = smooth(seg(u, 0.0, d))
        cam(c, lerp(1.25, 1.0, k), CX, 1090, t=t); room(c, t, bed=False)
        co_cloud(c, t, 0.3 + 0.5 * k, visible=0.12)
        shisha(c, t); friends(c, t, head=0.6, nod=0.7)
    elif i == 3:                                 # burning charcoal gives off carbon monoxide
        cam(c, 2.2, SH[0], SH[1] - 420, t=t); dark(c); floor(c, FL)      # close-up: no window behind the caption
        top = shisha(c, t)
        for j in range(8):
            q = _R[j + 40]; ph = (u * 0.35 + q[0]) % 1.0
            mol(c, top[0] + (q[1] - 0.5) * 160 + 20 * math.sin(t + j), top[1] - 20 - 150 * ph, "CO", 0.8, seg(u, 0.1 * d, 0.3 * d) * math.sin(ph * math.pi))
    elif i == 4:                                 # it has no colour and no smell
        k = smooth(seg(u, 0.2 * d, 0.8 * d))
        cam(c, 1.0, CX, 1090, t=t); room(c, t, bed=False)
        co_cloud(c, t, 0.9, visible=lerp(0.9, 0.0, k))
        shisha(c, t); friends(c, t, head=0.4, nod=0.4)
    elif i == 5:                                 # it holds on to your blood far harder than oxygen
        cam(c, 1.0, CX, 1060, t=t); dark(c)
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cell(c, CX, 1100, 230, t, k)
        for j in range(2):
            ph = (u * 0.8 + j / 2) % 1.0
            mol(c, CX - 360 + 60 * ph, 760 + 90 * j, "O2", 1.8, 0.8 * (1 - k))
    elif i == 6:                                 # so the brain gets no oxygen... while you sit there
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, 1.0, CX, 1060, t=t); dark(c)
        brain(c, CX, 1000, 1.4, heat=0.0, a=lerp(1.0, 0.25, k), t=t)
        for j in range(6):
            ph = (u * 0.6 + j / 6) % 1.0
            mol(c, CX - 400 + 800 * (j / 5), 1450 - 260 * ph, "O2", 1.6, (1 - k) * math.sin(ph * math.pi))
    elif i == 7:                                 # one: never light charcoal in a closed room
        cam(c, 1.0, CX, 1090, t=t); room(c, t, bed=False)
        top = shisha(c, t)
        xmark(c, top[0], top[1] - 160, 80, seg(u, 0.2 * d, 0.45 * d), 1.0, w=14)
    elif i == 8:                                 # two: open two windows so the air passes through
        k = smooth(seg(u, 0.1 * d, 0.45 * d))
        cam(c, 1.0, CX, 1030, t=t); room(c, t, bed=False, win=k)
        w2 = skia.Path(); w2.addRect(skia.Rect.MakeLTRB(WIN2[0], WIN2[2], WIN2[1], WIN2[3])); fill(c, w2, (14, 20, 34)); stroke(c, w2, CYAN, 6, 1.0, glow=0.6)
        hw = (WIN2[1] - WIN2[0]) / 2 * (1 - 0.35 * k)
        for sg, xx in ((1, WIN2[0]), (-1, WIN2[1])):
            p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(min(xx, xx + sg * hw), WIN2[2], max(xx, xx + sg * hw), WIN2[3])); stroke(c, p, CYAN, 4, 0.8, glow=0.6)
        shisha(c, t)
        for j in range(4):                        # the air crossing the room from one window to the other
            ph = (u * 0.7 + j / 4) % 1.0; y = 860 + 50 * j
            arrow(c, 300 + 400 * ph, y, 420 + 400 * ph, y, CYAN, 6, k * math.sin(ph * math.pi), head=18)
        co_cloud(c, t, 0.6 * (1 - seg(u, 0.4 * d, d)), visible=0.5, x0=400, x1=1000)
        check(c, 540, 700, 45, seg(u, 0.75 * d, 0.92 * d))
    elif i == 9:                                 # three: headache and dizziness together? out, now
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, 1.0, CX, 1030, t=t); room(c, t, bed=False)
        dr = skia.Path(); dr.addRect(skia.Rect.MakeLTRB(DOOR[0], FL - 620, DOOR[1], FL)); fill(c, dr, (40, 60, 40)); stroke(c, dr, GREEN, 7, 1.0, glow=0.8)
        glow_blob(c, (DOOR[0] + DOOR[1]) / 2, FL - 300, 260, GREEN, 0.3)
        shisha(c, t, a=0.5, glow_=0.3)
        man(c, lerp(300, 880, k), t, walk=1.2, gaze=0.5, red=0.2, a=1 - seg(k, 0.85, 1.0))
        man(c, lerp(60, 700, k), t + 0.3, walk=1.2, gaze=0.5, a=1 - seg(k, 0.95, 1.0))
    else:
        outro(c, u, d, i, t)
    c.restore()

    if i == 0: C("شيشة… والشبابيك مقفولة", -1.0, px=96)
    elif i == 1: C("واحد صدع… والتاني نعسان", 0.0, color=RED, px=92)
    elif i == 2: C("ومحدش شاكك في حاجة", 0.0, color=RED, px=100)
    elif i == 3: C("الفحم بيطلع أول أكسيد الكربون", 0.0, color=YEL, px=78)
    elif i == 4: C("ما لوش لون ولا ريحة", 0.0, color=RED, px=104)
    elif i == 5: C("بيمسك في دمك أقوى من الأكسجين", 0.0, color=YEL, px=78)
    elif i == 6: C("المخ ما ياخدش أكسجين", 0.0, color=RED, px=100)
    elif i == 7: step(c, u, 1); C("ما تولعش فحم في أوضة مقفولة", 0.3, color=GREEN, px=80)
    elif i == 8: step(c, u, 2); C("افتح شباكين… الهوا يعدي", 0.3, color=GREEN, px=90)
    elif i == 9: step(c, u, 3); C("صداع ودوخة؟ اطلعوا بره", 0.3, color=YEL, px=92)


def cfg():
    return cfg_default("dark", sfx=[(when(7, 0.3), "click", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s43", cfg=cfg)
