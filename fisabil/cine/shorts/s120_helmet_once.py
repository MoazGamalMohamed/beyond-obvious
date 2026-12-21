# -*- coding: utf-8 -*-
"""Physics of Danger daily short J120: a helmet protects you once. Under the hard shell, bicycle and motorcycle
helmets have a liner of expanded polystyrene (EPS) foam that absorbs the impact by crushing: it spreads the
stopping over a longer distance and time so less force reaches the head. The crushed foam does not spring back,
so a helmet that looks fine after a crash may have little protection left. Replace it after any crash, fasten the
strap (about two fingers under the chin), and wear one that fits your head and suits what you ride (WHO helmet
manual; US CPSC).
    python fisabil/cine/shorts/s120_helmet_once.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403
from s116_front_brake import rig_bike, hill, gy, flyer, GA, R as WR

SCRIPT = os.path.join(HERE, "films", "shorts", "S120_helmet_once.md")
PRE = "FS-P120"; SECTION = {3, 6, 10}
HC = (540, 1260)                                           # cross-section centre
R1, R2 = 380, 290                                          # shell and foam inner radius
FOAM = (230, 230, 240)


def section(c, t, crush=0.0, hollow=0.0, head=True, a=1.0, xray=1.0, dent=0.0):
    """Helmet cut in half. crush: foam squashed at the top (0..1). hollow: crushed cells shown as empty."""
    x, y = HC
    sh = skia.Path(); sh.addArc(skia.Rect.MakeLTRB(x - R1, y - R1, x + R1, y + R1), 180, 180)
    stroke(c, sh, CYAN, 16, a, glow=0.8)
    if xray > 0:
        for j in range(60):
            q = RND[j % 80]
            an = math.pi + math.pi * (j + 0.5) / 60
            rr = lerp(R2 + 18, R1 - 18, q[0])
            top = max(0.0, -math.sin(an))                  # 1 at the crown
            sq = 1 - 0.7 * crush * top ** 6
            px, py = x + rr * math.cos(an), y + rr * math.sin(an) * (1 if top < 0.5 else 1)
            r_ = 22 * (sq if top > 0.5 else 1)
            if crush > 0 and top ** 6 > 0.3:
                c.save(); c.translate(px, py); c.scale(1.0, sq)
                if hollow > 0: stroke(c, circle(0, 0, 22), RED, 3, a * xray)
                else: fill(c, circle(0, 0, 22), FOAM, 0.85 * a * xray)
                c.restore()
            else:
                fill(c, circle(px, py, r_), FOAM, 0.85 * a * xray)
    inner = skia.Path(); inner.addArc(skia.Rect.MakeLTRB(x - R2, y - R2, x + R2, y + R2), 180, 180); stroke(c, inner, WHITE, 4, 0.6 * a)
    stroke(c, line((x - R1, y), (x - R2, y)), CYAN, 10, a); stroke(c, line((x + R2, y), (x + R1, y)), CYAN, 10, a)
    if head:
        fill(c, circle(x, y + 30, R2 - 20), WHITE, a)
        for off in (-60, 60): fill(c, circle(x + off, y + 60, 14), (24, 26, 32), a)


def helmet_on(c, hc, s, ang=0.0, a=1.0, color=CYAN):
    c.save(); c.translate(*hc); c.rotate(ang)
    r = 50 * s
    p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(-r, -r - 6 * s, r, r - 6 * s), 180, 180); p.close()
    fill(c, p, (30, 70, 100), a); stroke(c, p, color, 6, a, glow=0.7)
    stroke(c, line((-r * 0.9, -4 * s), (r * 1.05, -4 * s)), color, 6, a)
    c.restore()


def ground_helmet(c, x, y, a=1.0, color=CYAN, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang)
    p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(-110, -110, 110, 110), 180, 180); p.close()
    fill(c, p, (30, 70, 100), a); stroke(c, p, color, 7, a, glow=0.7)
    c.restore()


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # you fell off the bike, the helmet hit the ground... and it looks fine
        cam(c, 1.3, 760, 1300, t=t, shake=8 * seg(u, 0.3 * d, 0.4 * d)); hill(c, t)
        k = smooth(seg(u, 0.0, 0.35 * d))
        rig_bike(c, t, 560, pitch=55 - 45 * k, spin=0, front=RED, rider=False, a=0.7)
        hx = 640
        p = (lerp(560, hx, k), lerp(gy(560) - 420, gy(hx + 257) - 235, k))
        flyer(c, t, p, lerp(60, 110, k))
        an = math.radians(lerp(60, 110, k)); lh = point((0, 0), 1.6, 1, 30, 0, -171)
        hcx = p[0] + lh[0] * math.cos(an) - lh[1] * math.sin(an); hcy = p[1] + lh[0] * math.sin(an) + lh[1] * math.cos(an)
        helmet_on(c, (hcx, hcy), 1.6, lerp(60, 110, k) + 30)
        if k >= 1: glow_blob(c, hcx + 40, hcy + 20, 120, YEL, 0.6 * (1 - seg(u, 0.5 * d, 0.8 * d)))
    elif i == 1:                                 # so you said fine, and put it on again
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        hc = head_c(hip(420), PS, 1)
        hp_ = (lerp(hc[0] + 160, hc[0], k), lerp(hc[1] + 220, hc[1], k))
        man(c, 420, t, facing=1, hands=((hp_[0] - 50, hp_[1] + 40), (hp_[0] + 50, hp_[1] + 40)))
        helmet_on(c, hp_, PS)
    elif i == 2:                                 # inside the helmet there's special foam
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        section(c, t, xray=seg(u, 0.1 * d, 0.5 * d))
        label(c, "فوم", HC[0], HC[1] - R1 - 80, 70, FOAM, seg(u, 0.4 * d, 0.6 * d))
    elif i == 3:                                 # that foam breaks and squashes to take the hit instead of your head
        cam(c, 1.0, CX, 1150, t=t, shake=6 * seg(u, 0.3 * d, 0.4 * d)); dark(c)
        k = smooth(seg(u, 0.25 * d, 0.5 * d))
        gl = HC[1] - R1 - lerp(260, 10, smooth(seg(u, 0.0, 0.3 * d)))
        stroke(c, line((80, gl), (1000, gl)), WHITE, 10, 1.0, glow=0.4)
        g = skia.Path(); g.addRect(skia.Rect.MakeLTRB(80, gl - 200, 1000, gl)); fill(c, g, (50, 50, 56), 1.0)
        section(c, t, crush=k)
        glow_blob(c, HC[0], HC[1] - R1 + 40, 150, ORANGE, 0.6 * k * (1 - seg(u, 0.6 * d, d)))
    elif i == 4:                                 # and after the hit, it doesn't go back to how it was
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        section(c, t, crush=1.0, hollow=seg(u, 0.3 * d, 0.5 * d))
        glow_blob(c, HC[0], HC[1] - R1 + 50, 120, RED, 0.4)
    elif i == 5:                                 # so a helmet that looks fine may be empty inside
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        k = smooth(seg(u, 0.3 * d, 0.6 * d))
        section(c, t, crush=1.0, hollow=1.0, xray=k, head=False)
        if k < 1:
            p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(HC[0] - R1, HC[1] - R1, HC[0] + R1, HC[1] + R1), 180, 180); p.close()
            fill(c, p, (30, 70, 100), 1 - k)
        label(c, "شكلها سليم", HC[0], HC[1] + 140, 66, CYAN, 1 - k)
        label(c, "فاضية من جوه", HC[0], HC[1] + 140, 66, RED, k)
    elif i == 6:                                 # one: after any fall, change the helmet
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        ground_helmet(c, 300, FL, color=RED, a=0.6)
        xmark(c, 300, FL - 220, 70, seg(u, 0.2 * d, 0.4 * d), 1.0, w=14)
        k = seg(u, 0.35 * d, 0.6 * d)
        ground_helmet(c, 780, FL, color=GREEN, a=k)
        check(c, 780, FL - 220, 60, seg(u, 0.6 * d, 0.8 * d))
    elif i == 7:                                 # two: fasten the strap, with only two fingers under your chin
        cam(c, 1.7, 520, 1000, t=t); dark(c); floor(c, FL)
        hc = head_c(hip(420), PS, 1)
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        man(c, 420, t, facing=1, hands=((hc[0] + 40, hc[1] + 110), None))
        helmet_on(c, hc, PS)
        st = skia.Path(); st.moveTo(hc[0] - 70, hc[1] - 10); st.quadTo(hc[0] - 10, hc[1] + lerp(160, 112, k), hc[0] + 80, hc[1] - 10)
        stroke(c, st, GREEN if k > 0.9 else WHITE, 6, 1.0, glow=0.6)
        for j in range(2): fill(c, circle(hc[0] + 26 + 22 * j, hc[1] + 100, 13), WHITE, 1.0); stroke(c, circle(hc[0] + 26 + 22 * j, hc[1] + 100, 13), DIM, 3, 1.0)
        check(c, 720, 1050, 40, seg(u, 0.6 * d, 0.8 * d))
    elif i == 8:                                 # three: a helmet your head size, made for what you ride
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        hc = head_c(hip(540), PS, 1)
        man(c, 540, t, facing=1)
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        helmet_on(c, (hc[0], hc[1] - lerp(60, 0, k)), PS * lerp(1.35, 1.0, k), color=GREEN if k > 0.9 else CYAN)
        check(c, 820, 900, 55, seg(u, 0.6 * d, 0.8 * d))
    elif i == 9:                                 # the helmet sacrifices itself once... for your head
        z = lerp(1.0, 1.3, smooth(seg(u, 0.0, d)))
        cam(c, z, CX, 1150, t=t); dark(c)
        section(c, t, crush=1.0, hollow=1.0)
        glow_blob(c, HC[0], HC[1], 300, YEL, 0.15 + 0.08 * math.sin(t * 4))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("الخوذة خبطت في الأرض… وشكلها سليم", -1.0, px=78)
    elif i == 1: C("فقلت تمام، ولبستها تاني", 0.0, color=YEL, px=94)
    elif i == 2: C("جوه الخوذة فوم مخصوص", 0.0, color=CYAN, px=94)
    elif i == 3: C("بيتضغط عشان ياخد الخبطة بدل راسك", 0.0, color=ORANGE, px=78)
    elif i == 4: C("ما بيرجعش زي ما كان", 0.0, color=RED, px=98)
    elif i == 5: C("شكلها سليم… وفاضية من جوه", 0.0, color=RED, px=90)
    elif i == 6: step(c, u, 1); C("بعد أي وقعة، غير الخوذة", 0.3, color=GREEN, px=92)
    elif i == 7: step(c, u, 2); C("صباعين تحت دقنك بس", 0.3, color=GREEN, px=96)
    elif i == 8: step(c, u, 3); C("خوذة على مقاس راسك", 0.3, color=GREEN, px=96)
    elif i == 9: C("الخوذة بتضحي مرة… عشان راسك", 0.0, color=YEL, px=86)


def cfg():
    return cfg_default("tense", sfx=[(when(0, 0.33), "drop", 0.10), (when(3, 0.35), "drop", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s120", cfg=cfg)
