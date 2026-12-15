# -*- coding: utf-8 -*-
"""Physics of Danger daily short J48: an egg in its shell in the microwave. The microwaves heat the water inside, it turns
to steam behind a sealed shell, the pressure climbs, and the shell bursts when it is moved or pierced.
Rules: open or vent anything sealed, no metal inside, if it sparks or burns switch off and keep the door shut, let hot
food stand a minute.
    python fisabil/cine/shorts/s48_microwave.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s47_sleeve import fire

SCRIPT = os.path.join(HERE, "films", "shorts", "S48_microwave.md")
PRE = "FS-P048"; SECTION = {3, 6, 10}
TOPY = 1180                                                 # worktop
MX0, MX1, MY0 = 520, 960, TOPY - 330                        # microwave box
DX1 = 840                                                   # door / control-panel split
EGG = (250, 245, 235)
_R = np.random.default_rng(48).random((80, 4))


def counter(c, a=1.0):
    dark(c); floor(c, FL, a)
    for k in range(9): stroke(c, line((-200, 560 + k * 70), (W + 200, 560 + k * 70)), DIM, 2, 0.10 * a, glow=0, core=False)
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(380, TOPY, W + 100, FL)); fill(c, p, (20, 21, 28), a); stroke(c, p, WHITE, 6, a)
    stroke(c, line((380, TOPY + 40), (W + 100, TOPY + 40)), DIM, 3, a, glow=0)


def microwave(c, t, inside=None, open_=0.0, on=0.0, a=1.0, press=0.0):
    """Microwave on the worktop. inside(c) draws what sits in the cavity; open_ swings the door out to the left;
    on = cavity lit (running); press = finger light on the stop button."""
    body = skia.Path(); body.addRoundRect(skia.Rect.MakeLTRB(MX0, MY0, MX1, TOPY), 18, 18); fill(c, body, (18, 19, 26), a)
    cav = skia.Rect.MakeLTRB(MX0 + 30, MY0 + 40, DX1 - 30, TOPY - 40)
    cp = skia.Path(); cp.addRect(cav)
    if on > 0.01: fill(c, cp, YEL, 0.10 * on * a)
    c.save(); c.clipRect(cav)
    if inside: inside(c)
    c.restore()
    stroke(c, body, WHITE, 7, a)
    stroke(c, line((DX1, MY0 + 10), (DX1, TOPY - 10)), WHITE, 5, a)
    for j in range(3): stroke(c, circle(900, MY0 + 80 + 60 * j, 18), DIM, 4, a, glow=0)
    btn = circle(900, TOPY - 70, 24); fill(c, btn, RED, (0.25 + 0.6 * press) * a); stroke(c, btn, RED, 5, a, glow=1.0)
    if open_ < 0.02:                                         # closed door: frame + glass
        g = skia.Path(); g.addRect(cav); stroke(c, g, DIM, 5, a, glow=0)
        fill(c, g, (120, 140, 170), 0.06 * a)
    else:                                                    # door swung out toward the camera, hinged on the left
        w = (DX1 - MX0) * math.cos(open_ * math.pi / 2) ; d = 120 * math.sin(open_ * math.pi / 2)
        p = skia.Path(); p.moveTo(MX0, MY0); p.lineTo(MX0 - d, MY0 - 20 * open_); p.lineTo(MX0 - d, TOPY + 20 * open_); p.lineTo(MX0, TOPY); p.close()
        fill(c, p, (26, 27, 36), a); stroke(c, p, WHITE, 5, a)


def egg(c, x, y, s=1.0, a=1.0, ang=0.0, color=EGG):
    c.save(); c.translate(x, y); c.rotate(ang)
    p = skia.Path(); p.moveTo(0, -44 * s); p.cubicTo(30 * s, -44 * s, 36 * s, 10 * s, 34 * s, 16 * s)
    p.cubicTo(30 * s, 40 * s, -30 * s, 40 * s, -34 * s, 16 * s); p.cubicTo(-36 * s, 10 * s, -30 * s, -44 * s, 0, -44 * s); p.close()
    fill(c, p, color, a); stroke(c, p, WHITE, 4, a, glow=0.6)
    c.restore()


def plate(c, x, y, a=1.0):
    stroke(c, line((x - 80, y), (x + 80, y)), WHITE, 8, a); stroke(c, line((x - 60, y + 10), (x + 60, y + 10)), DIM, 4, a, glow=0)


def fork(c, tip, ang, s=1.0, a=1.0):
    """A fork whose tines point along ang (degrees) with the tip at `tip`."""
    c.save(); c.translate(*tip); c.rotate(ang)
    stroke(c, line((-200 * s, 0), (-50 * s, 0)), WHITE, 9 * s, a)
    for j in (-1, 0, 1): stroke(c, line((-50 * s, j * 9 * s), (0, j * 9 * s)), WHITE, 4 * s, a)
    c.restore()


def burst(c, x, y, k, a=1.0, n=18, r=420):
    """The shell lets go: shell pieces and steam thrown out from (x, y); k = 0..1 progress."""
    if k <= 0.001: return
    glow_blob(c, x, y, 120 + 300 * k, WHITE, 0.45 * (1 - k) * a)
    for j in range(n):
        q = _R[j]; an = 2 * math.pi * q[0]; rr = r * eout(k) * (0.4 + 0.6 * q[1])
        px, py = x + rr * math.cos(an), y + rr * math.sin(an) + 200 * k * k
        sh = skia.Path(); sh.moveTo(px, py); sh.lineTo(px + 22 * math.cos(an + 1), py + 22 * math.sin(an + 1)); sh.lineTo(px + 16 * math.cos(an - 1.3), py + 16 * math.sin(an - 1.3)); sh.close()
        fill(c, sh, EGG, a * (1 - 0.6 * k)); stroke(c, sh, WHITE, 3, a * (1 - k), glow=0.4)
    for j in range(8):
        q = _R[40 + j]; an = 2 * math.pi * q[0]; rr = 0.6 * r * eout(k) * (0.5 + 0.5 * q[1])
        glow_blob(c, x + rr * math.cos(an), y + rr * math.sin(an), 60 + 40 * q[2], WHITE, 0.35 * (1 - k) * a)


def wisp(c, x, y, t, a=1.0, h=220, n=3, sp=1.0):
    """Rising steam wisps from (x, y)."""
    for j in range(n):
        ph = (t * 0.5 * sp + j / n) % 1.0; yy = y - h * ph
        p = skia.Path(); p.moveTo(x + (j - 1) * 26, y)
        for m in range(1, 9):
            f = m / 8; p.lineTo(x + (j - 1) * 26 + 16 * math.sin(t * 3 + j * 2 + f * 6), lerp(y, yy - 40, f))
        stroke(c, p, WHITE, 5, a * math.sin(ph * math.pi) * 0.8, glow=0.8)


def sparks(c, x, y, t, a=1.0, n=6):
    for j in range(n):
        q = _R[60 + j]; on = (math.sin(t * (23 + 7 * q[0]) + j * 3) > 0.2)
        if not on: continue
        an = 2 * math.pi * (q[1] + 0.1 * math.sin(t * 9 + j)); L = 50 + 60 * q[2]
        p = skia.Path(); p.moveTo(x, y)
        for m in range(1, 4):
            f = m / 3; jit = (12 if m < 3 else 0) * (1 if m % 2 else -1)
            p.lineTo(x + L * f * math.cos(an) - jit * math.sin(an), y + L * f * math.sin(an) + jit * math.cos(an))
        stroke(c, p, YEL, 5, a, glow=1.3)
    glow_blob(c, x, y, 70, YEL, 0.5 * a)


def big_egg(c, cx, cy, t, heat=0.0, steam=0.0, press=0.0, a=1.0, shake=0.0):
    """Close-up cross-section of the egg: shell, white, yolk and the water inside (dots). heat speeds the water up;
    steam turns it into fast white puffs; press glows the shell red and pushes arrows out on it."""
    sx = math.sin(t * 55) * shake * 6
    c.save(); c.translate(cx + sx, cy)
    sc = 1.0 + 0.03 * press * (0.5 + 0.5 * math.sin(t * 14))
    c.scale(sc, sc)
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(-250, -330, 250, 300))
    fill(c, p, (34, 34, 40), a); stroke(c, p, lerp_col(WHITE, RED, press), 10, a, glow=0.8 + press)
    c.drawCircle(0, 40, 110, skia.Paint(AntiAlias=True, Color=col(YEL, 0.22 * a))); stroke(c, circle(0, 40, 110), YEL, 4, 0.6 * a, glow=0.4)
    for j in range(34):
        q = _R[j]; r0 = 200 * math.sqrt(q[0]); an = 2 * math.pi * q[1]
        bx, by = r0 * math.cos(an), -20 + 260 * math.sin(an) * math.sqrt(q[0])
        amp = 3 + 22 * heat + 60 * steam
        x = bx + amp * math.sin(t * (12 + 8 * q[2]) + j); y = by + amp * math.cos(t * (11 + 9 * q[3]) + 2 * j)
        if steam > 0.02: glow_blob(c, x, y, 22 + 18 * steam, WHITE, 0.5 * steam * a)
        c.drawCircle(x, y, 9 + 4 * steam, skia.Paint(AntiAlias=True, Color=col(lerp_col(CYAN, WHITE, steam), 0.9 * a)))
    if press > 0.02:
        for j in range(10):
            an = j * 2 * math.pi / 10; ph = (t * 1.2 + j * 0.1) % 1.0
            r1 = 0.72 + 0.12 * ph
            arrow(c, 250 * r1 * math.cos(an) * 0.85, 315 * r1 * math.sin(an) * 0.85, 250 * (r1 + 0.16) * math.cos(an) * 0.85,
                  315 * (r1 + 0.16) * math.sin(an) * 0.85, RED, 6, press, head=16)
    c.restore()


def lerp_col(p, q, k): return tuple(int(lerp(p[j], q[j], clamp(k))) for j in range(3))


def waves(c, x0, x1, y, t, a=1.0):
    """Microwaves coming in from the left: travelling sine lines."""
    for j in range(3):
        p = skia.Path(); yy = y + (j - 1) * 120
        for m in range(41):
            f = m / 40; xx = lerp(x0, x1, f); p.lineTo(xx, yy + 26 * math.sin(f * 18 - t * 10 + j)) if m else p.moveTo(xx, yy)
        stroke(c, p, YEL, 5, a * 0.8, glow=1.0)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # you put an egg in the microwave, in its shell
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, lerp(1.15, 1.35, k), 600, 1080, t=t); counter(c)
        hand = (lerp(470, 680, k), lerp(TOPY - 160, TOPY - 90, k))
        def ins(cc):
            if k >= 0.98: egg(cc, 680, TOPY - 85, 1.0)
        microwave(c, t, inside=ins, open_=1.0 - smooth(seg(u, 0.75 * d, 0.95 * d)), on=seg(u, 0.9 * d, d))
        man(c, 300, t, facing=1, lean=8, gaze=0.3, hands=(None, hand if k < 0.98 else None))
        if k < 0.98: egg(c, hand[0] + 10, hand[1] - 30, 1.0)
    elif i == 1:                                 # took it out... and opened it
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.5, 380, 1060, t=t); counter(c); microwave(c, t)
        ex, ey = 480, TOPY - 40
        plate(c, ex, TOPY - 8); egg(c, ex, ey, 0.9)
        tip = (lerp(ex - 90, ex - 34, k), ey - 10)
        hand = (tip[0] - 0.7 * 150 * math.cos(math.radians(10)), tip[1] - 0.7 * 150 * math.sin(math.radians(10)))
        man(c, 190, t, facing=1, lean=10 * k, gaze=0.9, bend=(1, -1), hands=(None, hand))
        fork(c, tip, 10, s=0.7)
    elif i == 2:                                 # it burst in your face
        k = seg(u, 0.05 * d, 0.6 * d)
        cam(c, 1.6, 400, 1040, t=t, shake=1.0 - k); counter(c); microwave(c, t)
        ex, ey = 480, TOPY - 40
        plate(c, ex, TOPY - 8)
        hp = hip(250); fl = lerp(14, -16, smooth(seg(u, 0.05 * d, 0.3 * d)))
        man(c, 250, t, facing=1, lean=fl, fear=1.0, red=0.5 * k, eyes=0.0, hands=(point(hp, PS, 1, fl, 50, -230), point(hp, PS, 1, fl, 60, -210)))
        burst(c, ex, ey, k)
        glow_blob(c, *point(hp, PS, 1, fl, 10, -210), 140, RED, 0.35 * seg(u, 0.1 * d, 0.3 * d))
    elif i == 3:                                 # the microwave heats the water inside the egg
        k = seg(u, 0.0, 0.8 * d)
        cam(c, 1.0, CX, 1120, t=t); dark(c)
        waves(c, -40, 300, 1150, t, a=seg(u, 0.0, 0.2 * d))
        big_egg(c, 600, 1150, t, heat=k)
    elif i == 4:                                 # it turns to steam, the shell holds it in, the pressure rises
        k = smooth(seg(u, 0.0, 0.8 * d))
        cam(c, 1.0, CX, 1120, t=t); dark(c)
        waves(c, -40, 300, 1150, t, a=0.6)
        big_egg(c, 600, 1150, t, heat=1.0, steam=k, press=seg(u, 0.35 * d, 0.9 * d), shake=0.3 * k)
    elif i == 5:                                 # the moment you knock or prick it, the pressure lets go all at once
        k = seg(u, 0.3 * d, 0.75 * d)
        cam(c, 1.0, CX, 1120, t=t, shake=k * (1 - k) * 2); dark(c)
        tip = (lerp(980, 790, smooth(seg(u, 0.0, 0.3 * d))), lerp(760, 900, smooth(seg(u, 0.0, 0.3 * d))))
        if k < 0.05: big_egg(c, 600, 1150, t, heat=1.0, steam=1.0, press=1.0, shake=0.5)
        burst(c, 600, 1150, k, n=30, r=700)
        fork(c, tip, 140, s=1.6, a=1.0 - seg(u, 0.4 * d, 0.6 * d))
    elif i == 6:                                 # one: anything sealed, open it or pierce it first
        k = smooth(seg(u, 0.1 * d, 0.55 * d))
        cam(c, 1.0, CX, 1120, t=t); dark(c)
        box = skia.Path(); box.addRoundRect(skia.Rect.MakeLTRB(330, 1120, 750, 1380), 24, 24); fill(c, box, (26, 27, 36)); stroke(c, box, WHITE, 7)
        c.save(); c.translate(330, 1110); c.rotate(-14 * k)
        lid = skia.Path(); lid.addRoundRect(skia.Rect.MakeLTRB(-10, -30, 430, 10), 14, 14); fill(c, lid, (40, 42, 54)); stroke(c, lid, CYAN, 7, 1.0, glow=1.0)
        c.restore()
        wisp(c, 690, 1080, t, a=k, h=300)
        check(c, 540, 1560, 50, seg(u, 0.65 * d, 0.85 * d))
    elif i == 7:                                 # two: no metal, like a spoon or foil
        k = seg(u, 0.05 * d, 0.3 * d)
        cam(c, 1.5, 690, 1010, t=t); counter(c)
        def ins(cc):
            bw = skia.Path(); bw.moveTo(600, TOPY - 140); bw.quadTo(680, TOPY - 40, 760, TOPY - 140); bw.close()
            fill(cc, bw, (40, 42, 54)); stroke(cc, bw, WHITE, 5)
            stroke(cc, line((700, TOPY - 120), (760, TOPY - 230)), DIM, 10, 1.0, glow=0.3)
            cc.drawCircle(762, TOPY - 236, 14, skia.Paint(AntiAlias=True, Color=col(DIM)))
            sparks(cc, 765, TOPY - 240, t, a=k)
        microwave(c, t, inside=ins, on=1.0)
        xmark(c, 690, 700, 50, seg(u, 0.6 * d, 0.8 * d))
    elif i == 8:                                 # three: sparks or fire, switch the microwave off and keep the door shut
        k = smooth(seg(u, 0.2 * d, 0.45 * d)); dim = smooth(seg(u, 0.45 * d, d))
        cam(c, 1.35, 780, 1050, t=t); counter(c)
        def ins(cc): fire(cc, 680, TOPY - 45, 160, 210 * (1 - 0.8 * dim), t, a=1.0 - 0.6 * dim)
        microwave(c, t, inside=ins, on=1.0 - k, press=k)
        man(c, 1050, t, facing=-1, lean=8, gaze=0.5, bend=(-1, -1), hands=(None, (lerp(1000, 912, k), lerp(TOPY - 30, TOPY - 66, k))))
        check(c, 700, 790, 45, seg(u, 0.75 * d, 0.92 * d))
    elif i == 9:                                 # and hot food, leave it a minute before you open it
        k = seg(u, 0.1 * d, 0.95 * d)
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        bw = skia.Path(); bw.moveTo(240, 1200); bw.quadTo(420, 1480, 600, 1200); bw.close()
        fill(c, bw, (34, 35, 44)); stroke(c, bw, WHITE, 8)
        lid = skia.Path(); lid.addRoundRect(skia.Rect.MakeLTRB(230, 1170, 610, 1200), 12, 12); stroke(c, lid, CYAN, 6)
        wisp(c, 420, 1150, t, a=1.0 - 0.7 * k, h=240)
        ring(c, 800, 1260, 130, k, "دقيقة", CYAN, px=60)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("بيضة بقشرها في الميكروويف", -1.0, px=88)
    elif i == 1: C("وطلعتها… وفتحتها", 0.0, px=104)
    elif i == 2: C("فرقعت في وشك", 0.0, color=RED, px=110)
    elif i == 3: C("الميكروويف بيسخن المية اللي جوه", 0.0, color=YEL, px=78)
    elif i == 4: C("بخار… والقشرة قافلة… الضغط يعلى", 0.0, color=RED, px=78)
    elif i == 5: C("الضغط يطلع مرة واحدة", 0.0, color=RED, px=96)
    elif i == 6: step(c, u, 1); C("أي حاجة مقفولة، افتحها الأول", 0.3, color=GREEN, px=82)
    elif i == 7: step(c, u, 2); C("ما تحطش معدن", 0.3, color=GREEN, px=104)
    elif i == 8: step(c, u, 3); C("اقفله… وما تفتحش الباب", 0.3, color=GREEN, px=92)
    elif i == 9: C("سيبه دقيقة قبل ما تفتحه", 0.0, color=CYAN, px=92)


def cfg():
    return cfg_default("urgent", sfx=[(when(2, 0.08), "boom", 0.10), (when(5, 0.32), "boom", 0.10), (when(7, 0.08), "crackle", 0.05)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s48", cfg=cfg)
