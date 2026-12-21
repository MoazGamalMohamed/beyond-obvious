# -*- coding: utf-8 -*-
"""Physics of Danger daily short J115: breathing helium to change your voice. Helium is lighter than air and sound
travels in it about three times faster, which shifts the resonances of the vocal tract up (the squeaky voice). But
a lungful of helium displaces oxygen: the brain can lose consciousness within seconds, and a fall follows.
Breathing straight from a pressurised cylinder can tear lung tissue and push gas into the blood (gas embolism).
Never inhale from a cylinder, better not at all; if someone is dizzy, sit them down in fresh air (America's Poison
Centers; US FDA / CDC warnings on inhalants).
    python fisabil/cine/shorts/s115_helium.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403

SCRIPT = os.path.join(HERE, "films", "shorts", "S115_helium.md")
PRE = "FS-P115"; SECTION = {3, 6, 10}
MX = 420
HE = (255, 120, 200)                                       # helium colour
O2 = CYAN


def balloon(c, x, y, t, a=1.0, r=110, color=HE, tail=None):
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x - r, y - r * 1.2, x + r, y + r * 1.2)); fill(c, p, color, 0.35 * a); stroke(c, p, color, 6, a, glow=0.8)
    stroke(c, circle(x - r * 0.4, y - r * 0.5, r * 0.18), WHITE, 4, 0.6 * a)
    k = skia.Path(); k.moveTo(x - 14, y + r * 1.2 + 16); k.lineTo(x, y + r * 1.2); k.lineTo(x + 14, y + r * 1.2 + 16); k.close(); fill(c, k, color, a)
    if tail:
        s_ = skia.Path(); s_.moveTo(x, y + r * 1.2 + 16); s_.quadTo(x + 30 * math.sin(t * 2), (y + tail[1]) / 2 + 60, tail[0], tail[1]); stroke(c, s_, WHITE, 3, 0.8 * a)


def lungs(c, cx, cy, s, t, he=0.0, sore=0.0, a=1.0):
    """Lungs with gas dots: he = fraction of dots that are helium (pushing oxygen out)."""
    for sg in (-1, 1):
        p = skia.Path(); x0 = cx + sg * 40 * s
        p.moveTo(x0, cy - 200 * s); p.cubicTo(x0 + sg * 200 * s, cy - 220 * s, x0 + sg * 240 * s, cy + 160 * s, x0 + sg * 160 * s, cy + 240 * s)
        p.cubicTo(x0 + sg * 60 * s, cy + 260 * s, x0, cy + 140 * s, x0, cy - 200 * s); p.close()
        fill(c, p, (240, 160, 180), 0.18 * a); stroke(c, p, RED if sore > 0.5 else (255, 190, 205), 7, a, glow=0.6 + sore)
    stroke(c, line((cx, cy - 380 * s), (cx, cy - 160 * s)), WHITE, 12 * s, a, glow=0.3)
    for sg in (-1, 1): stroke(c, line((cx, cy - 160 * s), (cx + sg * 90 * s, cy - 80 * s)), WHITE, 10 * s, a, glow=0.3)
    n = 24
    for j in range(n):
        q = RND[j]; sg = -1 if j % 2 else 1
        x = cx + sg * (90 + 90 * q[0]) * s + 8 * math.sin(t * 2 + j); y = cy + (-100 + 300 * q[1]) * s + 8 * math.cos(t * 2 + j)
        c.drawCircle(x, y, 13 * s, skia.Paint(AntiAlias=True, Color=col(HE if j < he * n else O2, a)))
    if sore > 0: glow_blob(c, cx, cy + 40 * s, 300 * s, RED, 0.35 * sore * a)


def brain(c, x, y, s, lit=1.0, a=1.0):
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x - 200 * s, y - 140 * s, x + 200 * s, y + 140 * s))
    colr = tuple(int(lerp(v, w, lit)) for v, w in zip((70, 70, 80), (255, 170, 190)))
    fill(c, p, colr, 0.25 * a); stroke(c, p, colr, 7, a, glow=0.3 + 0.8 * lit)
    for j in range(4):
        q = skia.Path(); q.moveTo(x - 160 * s + 80 * s * j, y - 100 * s); q.quadTo(x - 120 * s + 80 * s * j, y, x - 160 * s + 80 * s * j, y + 100 * s)
        stroke(c, q, colr, 5, a, glow=0.4 * lit)


def cylinder(c, x, y, a=1.0, color=WHITE):
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x - 70, y - 420, x + 70, y), 50, 50); fill(c, b, (60, 50, 70), a); stroke(c, b, HE, 6, a, glow=0.6)
    stroke(c, line((x, y - 420), (x, y - 470)), color, 16, a); stroke(c, line((x - 40, y - 470), (x + 40, y - 470)), color, 12, a)


def waves(c, x, y, t, k, color, a=1.0, n=4, fast=1.0):
    for j in range(n):
        q = (t * 0.8 * fast + j / n) % 1.0
        p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - 60 - 200 * q, y - 60 - 200 * q, x + 60 + 200 * q, y + 60 + 200 * q), -35, 70)
        stroke(c, p, color, 6, a * k * (1 - q), glow=0.8)


def dizzy(c, hc, t, a=1.0):
    for j in range(4):
        an = t * 4 + j * math.pi / 2
        x, y = hc[0] + 130 * math.cos(an), hc[1] - 120 + 40 * math.sin(an)
        plus_signs(c, [(x, y)], a, YEL, 18)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # you took a breath from a helium balloon so your voice gets thin
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        k = seg(u, 0.1 * d, 0.5 * d)
        hc = head_c(hip(MX), PS, 1)
        bx, by = lerp(hc[0] + 300, hc[0] + 150, k), hc[1] + 20
        man(c, MX, t, facing=1, hands=((bx - 60, by + 150), None))
        balloon(c, bx, by, t, r=lerp(110, 80, k), tail=(bx - 40, by + 300))
        for j in range(4):
            q = (t * 1.5 + j / 4) % 1.0
            fill(c, circle(lerp(bx - 80, hc[0] + 50, q), lerp(by, hc[1] + 20, q), 10), HE, 0.9 * k * (1 - q))
        waves(c, hc[0] + 70, hc[1] + 30, t, seg(u, 0.6 * d, 0.8 * d), HE, n=5, fast=2.5)
    elif i == 1:                                 # and the world spun around you... and you fell
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        k = smooth(seg(u, 0.3 * d, 0.8 * d))
        sw = 8 * math.sin(t * 5) * (1 - k)
        hp = hip(MX); hp = (hp[0] + 200 * k, lerp(hp[1], FL - 40, k))
        figure(c, hp, PS, t, 1.0, facing=1, lean=lerp(sw, 85, k), eyes=1 - k, red=0.2)
        if k < 0.9: dizzy(c, head_c(hip(MX), PS, 1, sw), t, 1 - k)
        balloon(c, 820, lerp(1000, 820, k), t, r=80, tail=(800, lerp(1360, 1180, k)))
    elif i == 2:                                 # helium is lighter than air, and changes your voice: sound runs faster in it
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        balloon(c, 300, lerp(1150, 950, smooth(seg(u, 0.0, d))), t, r=110, tail=(300, 1450))
        label(c, "الهيليوم", 300, 1560, 62, HE, 1.0)
        waves(c, 760, 900, t, 1.0, WHITE, n=3, fast=1.0); label(c, "الهوا", 760, 1100, 56, WHITE, seg(u, 0.3 * d, 0.5 * d))
        waves(c, 760, 1350, t, seg(u, 0.3 * d, 0.5 * d), HE, n=6, fast=3.0); label(c, "أسرع", 760, 1550, 64, HE, seg(u, 0.4 * d, 0.6 * d))
    elif i == 3:                                 # but in your lungs it pushes the oxygen out
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        lungs(c, CX, 1200, 1.3, t, he=k)
        fill(c, circle(220, 1700, 16), O2, 1.0); label(c, "الأكسجين", 380, 1700, 54, O2, 1.0)
        fill(c, circle(660, 1700, 16), HE, 1.0); label(c, "الهيليوم", 800, 1700, 54, HE, 1.0)
        for j in range(3):
            q = (t * 1.2 + j / 3) % 1.0
            fill(c, circle(CX + 12 * math.sin(j), lerp(980, 700, q), 13), O2, k * (1 - q))
    elif i == 4:                                 # and the brain without oxygen shuts down in seconds
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        brain(c, CX, 1050, 1.5, lit=1 - k)
        vbar(c, CX, 1650, 140, 320, 1 - k, O2, 1.0, None)
        label(c, "الأكسجين", CX, 1720, 56, O2, 1.0)
    elif i == 5:                                 # and straight from the cylinder, the pressure can hurt the lung itself
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        cylinder(c, 220, 1700)
        k = seg(u, 0.1 * d, 0.5 * d)
        for j in range(4):
            q = (t * 2 + j / 4) % 1.0
            arrow(c, 300 + 200 * q, 1230 - 40 * q, 380 + 200 * q, 1220 - 40 * q, HE, 10, k * (1 - q), head=26)
        lungs(c, 720, 1180, 1.0, t, he=1.0, sore=seg(u, 0.4 * d, 0.7 * d))
    elif i == 6:                                 # one: never breathe from the cylinder
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        cylinder(c, 760, FL)
        man(c, MX, t, facing=1, hands=((700, FL - 480), None))
        xmark(c, CX, 1680, 90, seg(u, 0.3 * d, 0.5 * d), 1.0, w=16)
    elif i == 7:                                 # two: better still, don't breathe it at all
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        hc = head_c(hip(MX), PS, 1)
        man(c, MX, t, facing=1, hands=((MX + 220, FL - 360), None))
        balloon(c, MX + 330, hc[1] - 160, t, r=100, tail=(MX + 220, FL - 360))
        check(c, CX, 1680, 60, seg(u, 0.5 * d, 0.7 * d))
    elif i == 8:                                 # three: if someone is dizzy, sit them in fresh air
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        wn = skia.Path(); wn.addRect(skia.Rect.MakeLTRB(640, 760, 980, 1100)); fill(c, wn, (20, 40, 60), 1.0); stroke(c, wn, CYAN, 6, 1.0, glow=0.6)
        stroke(c, line((810, 760), (810, 1100)), CYAN, 5, 1.0)
        for j in range(4):
            q = (t * 1.0 + j / 4) % 1.0
            arrow(c, 640 - 220 * q, 820 + 70 * j, 560 - 220 * q, 820 + 70 * j, CYAN, 6, 0.8 * math.sin(math.pi * q), head=18)
        ch = 330
        stroke(c, line((ch - 90, FL - 220), (ch + 90, FL - 220)), ORANGE, 12, 1.0, glow=0.3)
        stroke(c, line((ch - 90, FL - 220), (ch - 100, FL - 560)), ORANGE, 12, 1.0, glow=0.3)
        for x in (ch - 80, ch + 80): stroke(c, line((x, FL - 220), (x, FL)), ORANGE, 8, 1.0)
        figure(c, (ch, FL - 240), PS, t, 1.0, facing=1, feet=((ch + 150, FL), (ch + 170, FL)), knee=(-1, -1), eyes=lerp(0.4, 1.0, seg(u, 0.3 * d, 0.8 * d)))
        check(c, 860, 1650, 55, seg(u, 0.6 * d, 0.8 * d))
    elif i == 9:                                 # a little laugh... isn't worth it
        z = lerp(1.0, 1.3, smooth(seg(u, 0.0, d)))
        cam(c, z, CX, 1150, t=t); dark(c)
        balloon(c, CX, 1100, t, r=180, color=RED, tail=(CX, 1600))
        glow_blob(c, CX, 1100, 360, RED, 0.2 + 0.1 * math.sin(t * 4))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("نفس من بالونة هيليوم… عشان صوتك", -1.0, px=80)
    elif i == 1: C("الدنيا لفت بيك… ووقعت", 0.0, color=RED, px=96)
    elif i == 2: C("أخف من الهوا، والصوت بيمشي فيه أسرع", 0.0, color=YEL, px=76)
    elif i == 3: C("في رئتك، بيطرد الأكسجين", 0.0, color=RED, px=92)
    elif i == 4: C("المخ من غير أكسجين بيقفل في ثواني", 0.0, color=RED, px=78)
    elif i == 5: C("من الأنبوبة، الضغط ممكن يأذي الرئة", 0.0, color=RED, px=78)
    elif i == 6: step(c, u, 1); C("عمرك ما تشم من الأنبوبة", 0.3, color=GREEN, px=90)
    elif i == 7: step(c, u, 2); C("والأحسن، ما تشمش خالص", 0.3, color=GREEN, px=92)
    elif i == 8: step(c, u, 3); C("خليه يقعد في هوا نضيف", 0.3, color=GREEN, px=92)
    elif i == 9: C("ضحكة صغيرة… مش تستاهل", 0.0, color=RED, px=94)


def cfg():
    return cfg_default("tense", sfx=[(when(1, 0.75), "drop", 0.10)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s115", cfg=cfg)
