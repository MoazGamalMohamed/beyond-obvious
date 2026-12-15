# -*- coding: utf-8 -*-
"""Physics of Danger daily short J04 (9:16 short of film J04): the oil caught fire in the pan.
Water is denser than oil, so it sinks to the bottom of the pan; the oil is hotter than 300 C, the water flashes to
steam and grows about 1,700 times in volume, and the steam bursts up carrying the burning oil (a fireball).
Turn off the heat; cover with a metal lid or a tray (no air, no fire); leave the lid until the pan cools and never
carry the pan; if it grows, get out and call the fire service, 180 (NFPA / US Fire Administration).
    python fisabil/cine/shorts/s04_grease.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import neon_j04 as J
from neon_j04 import pan, fire, glass, fireball, chef
from neon_j01 import phone

SCRIPT = os.path.join(HERE, "films", "shorts", "S04_grease_fire.md")
PRE = "FS-P004"; SECTION = {3, 6, 10}
PX, TOP, KY = J.PX, J.TOP, J.KNOBY


def kitchen(c, t, burner=1.0, who=None):
    """The film kitchen without the cooker hood (it would sit under the caption in 9:16)."""
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, -400), (0, 1600)], [skia.Color(20, 21, 28), skia.Color(10, 10, 14)])))
    for k in range(9): stroke(c, line((400 + k * 160, 120), (400 + k * 160, TOP - 40)), DIM, 2, 0.18, glow=0, core=False)
    for k in range(4): stroke(c, line((300, 120 + k * 140), (1900, 120 + k * 140)), DIM, 2, 0.18, glow=0, core=False)
    if who: who(c)
    top_ = skia.Path(); top_.addRect(skia.Rect.MakeLTRB(300, TOP, 1900, TOP + 40)); fill(c, top_, (30, 31, 40)); stroke(c, top_, WHITE, 5, 0.8, glow=0.5)
    cab = skia.Path(); cab.addRect(skia.Rect.MakeLTRB(300, TOP + 40, 1900, 2400)); fill(c, cab, (16, 17, 22))
    for xx in (PX - 380, PX + 380): stroke(c, line((xx, TOP + 60), (xx, 2000)), DIM, 3, 0.4, glow=0, core=False)
    for kx in (PX - 120, PX + 120): stroke(c, circle(kx, KY, 22), WHITE, 5, 0.8)
    if burner > 0:
        for k in range(9):
            fx = PX - 120 + k * 30
            p = skia.Path(); p.moveTo(fx - 9, TOP); p.quadTo(fx, TOP - 34 - 8 * math.sin(t * 20 + k), fx + 9, TOP); stroke(c, p, CYAN, 4, burner, glow=1.1, core=False)


def tap(c, x, run=0.0, t=0.0):
    stroke(c, line((x, TOP - 10), (x, TOP - 260), (x - 110, TOP - 260), (x - 110, TOP - 210)), WHITE, 12)
    if run > 0:
        for j in range(10):
            ph = (t * 2.2 + j / 10) % 1.0
            c.drawCircle(x - 110, TOP - 200 + 150 * ph, 6, skia.Paint(AntiAlias=True, Color=col(CYAN, run)))


def xpan(c, t, water=0.0, burst=0.0, a=1.0):
    """Big cut-away of the pan: oil layer, water drops sinking to the bottom, and flashing to steam."""
    x0, x1, yb = 160, 920, 1450
    b = skia.Path(); b.moveTo(x0 - 40, yb - 330); b.lineTo(x0, yb); b.lineTo(x1, yb); b.lineTo(x1 + 40, yb - 330)
    o = skia.Path(); o.moveTo(x0 - 28, yb - 230); o.lineTo(x0, yb); o.lineTo(x1, yb); o.lineTo(x1 + 28, yb - 230); o.close()
    fill(c, o, ORANGE, 0.32 * a); stroke(c, line((x0 - 28, yb - 230), (x1 + 28, yb - 230)), YEL, 5, a, glow=0.8)
    stroke(c, b, WHITE, 9, a)
    for j in range(7):
        q = math.sin(j * 7.3) * 0.5 + 0.5
        x = lerp(x0 + 80, x1 - 80, j / 6)
        y = lerp(yb - 600 - 90 * q, yb - 30, smooth(seg(water, 0.1 * q, 0.7 + 0.3 * q)))
        r = 18 * (1 - burst) + 4
        if burst < 0.99: c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(CYAN, a * (1 - burst))))
    return x0, x1, yb


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # the oil caught fire in the pan, the flames up to the ceiling
        k = eout(seg(u, 0.0, 0.7 * d))
        cam(c, lerp(1.35, 1.0, k), PX + 60, lerp(560, 380, k), t=t, shake=0.5 * seg(u, 0.1 * d, 0.3 * d) * (1 - seg(u, 0.3 * d, 0.6 * d)))
        kitchen(c, t); pan(c, t); fire(c, PX, TOP - 66, 360, lerp(80, 760, k), t)
    elif i == 1:                                 # you run to the tap and fill a glass of water
        k = smooth(seg(u, 0.2 * d, 0.9 * d))
        cam(c, 1.0, PX - 260, 420, t=t)
        kitchen(c, t, who=lambda cc: chef(cc, PX - 520, t, facing=-1, fear=0.8,
                                         hands=((PX - 700, TOP - 140), (PX - 680, TOP - 130))))
        pan(c, t); fire(c, PX, TOP - 66, 360, 600 + 30 * math.sin(t * 3), t)
        tap(c, PX - 560, run=1.0, t=t); glass(c, PX - 680, TOP - 20, 0.8, t, fill_=k)
    elif i == 2:                                 # and in a second... a ball of fire
        k = seg(u, 0.25 * d, 0.85 * d)
        cam(c, 1.0, PX - 60, 380, t=t, shake=1.0 * seg(u, 0.25 * d, 0.4 * d) * (1 - seg(u, 0.5 * d, 0.9 * d)))
        kitchen(c, t); pan(c, t); fire(c, PX, TOP - 66, 360, 600 * (1 - 0.5 * k), t)
        if u < 0.3 * d: glass(c, PX - 330, TOP - 300, 0.8, t, tilt=lerp(0, 110, seg(u, 0.0, 0.25 * d)))
        fireball(c, PX, TOP - 80, k, t)
        if 0.25 * d < u < 0.32 * d: c.drawPaint(skia.Paint(Color=skia.Color(255, 200, 120, 110)))
    elif i == 3:                                 # water is heavier than oil, it sinks under it to the bottom
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        xpan(c, t, water=seg(u, 0.05 * d, 0.85 * d))
        text(c, "زيت", 540, 1580, 60, ORANGE, seg(u, 0.0, 0.2 * d))
        arrow(c, 540, 860, 540, 1100, CYAN, 7, 1 - seg(u, 0.6 * d, 0.9 * d), head=20)
    elif i == 4:                                 # oil above 300 C: the water turns to steam, 1700 times its volume
        k = smooth(seg(u, 0.3 * d, 0.9 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        x0, x1, yb = xpan(c, t, water=1.0, burst=seg(u, 0.25 * d, 0.4 * d))
        text(c, "٣٠٠°", 540, 1580, 60, RED, seg(u, 0.0, 0.2 * d))
        s0 = 26; s1 = s0 * 1700 ** (1 / 3)
        sz = lerp(s0, s1, k)
        sq = skia.Path(); sq.addRect(skia.Rect.MakeLTRB(540 - sz / 2, yb - 40 - sz, 540 + sz / 2, yb - 40)); stroke(c, sq, WHITE, 5, seg(u, 0.25 * d, 0.35 * d), glow=0.8)
        fill(c, sq, WHITE, 0.08 * k)
        text(c, "١٧٠٠ مرة", 540, yb - 40 - sz - 50, 64, WHITE, seg(u, 0.7 * d, 0.85 * d))
    elif i == 5:                                 # the steam shoots up like an explosion and takes the burning oil with it
        k = seg(u, 0.05 * d, 0.95 * d)
        cam(c, 1.0, PX - 20, 380, t=t, shake=0.6 * (1 - k))
        kitchen(c, t); pan(c, t); fireball(c, PX, TOP - 80, 0.3 + 0.5 * k, t)
        for sg in (-1, 1): arrow(c, PX + sg * 260, TOP - 160, PX + sg * 420, TOP - 520, ORANGE, 7, 1 - seg(u, 0.7 * d, d), head=20)
    elif i == 6:                                 # one: turn off the stove
        k = smooth(seg(u, 0.2 * d, 0.55 * d))
        cam(c, 1.4, PX, TOP, t=t)
        kitchen(c, t, burner=1 - k)
        pan(c, t); fire(c, PX, TOP - 66, 360, 220, t)
        c.save(); c.translate(PX - 120, KY); c.rotate(-90 * k); stroke(c, line((0, 0), (0, -20)), YEL, 7, 1.0, glow=1.0); c.restore()
        check(c, PX - 120, KY + 100, 30, seg(u, 0.6 * d, 0.75 * d))
    elif i == 7:                                 # two: cover with a metal lid or a tray; no air, the fire dies
        k = seg(u, 0.1 * d, 0.45 * d); kf = smooth(seg(u, 0.4 * d, 0.85 * d))
        cam(c, 1.2, PX, 470, t=t)
        kitchen(c, t, burner=0.0)
        fire(c, PX, TOP - 66, 360, 520 * (1 - kf) * (1 - 0.6 * k), t)
        pan(c, t, lid=k)
        check(c, PX, TOP - 250, 40, seg(u, 0.85 * d, 0.97 * d))
    elif i == 8:                                 # three: leave the lid until the pan cools, and don't carry the pan
        k = seg(u, 0.0, 0.5 * d)
        cam(c, 1.1, PX, 470, t=t)
        kitchen(c, t, burner=0.0)
        glow_blob(c, PX, TOP - 60, 260, RED, 0.45 * (1 - k))
        if u < 0.5 * d:
            pan(c, t, lid=1.0)
            ring(c, PX + 330, TOP - 360, 70, k, "", YEL)
        else:
            k2 = smooth(seg(u, 0.5 * d, 0.75 * d))
            pan(c, t, lid=1.0, y=TOP - 20 - 220 * k2, tilt=-8 * k2, a=0.6)
            xmark(c, PX, TOP - 380, 50, seg(u, 0.65 * d, 0.8 * d))
    elif i == 9:                                 # if it grows, get out and call the fire service on 180
        k = smooth(seg(u, 0.05 * d, 0.6 * d))
        cam(c, 0.85, CX, 1150, t=t); dark(c); floor(c)
        dr = skia.Path(); dr.addRect(skia.Rect.MakeLTRB(760, 900, 1000, FL)); stroke(c, dr, WHITE, 7)
        fire(c, 260, FL, 300, 600, t)
        man(c, lerp(440, 880, k), t, facing=1, walk=0.8 * (k < 0.98), fear=0.5)
        phone(c, 640, 820, 0.5 * seg(u, 0.55 * d, 0.7 * d) + 0.01, t, ringing=seg(u, 0.6 * d, 0.8 * d))
        text(c, "١٨٠", 640, 640, 90, RED, seg(u, 0.65 * d, 0.8 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("الزيت ولع… والنار لحد السقف", 0.0, color=ORANGE, px=86)
    elif i == 1: C("هتجري على الحنفية… وتملا كوباية مية", 0.0, px=70)
    elif i == 2: C("وفي ثانية… كورة نار", 0.0, color=RED, px=96)
    elif i == 3: C("المية أتقل… بتنزل تحت الزيت", 0.0, color=CYAN, px=86)
    elif i == 4: C("بخار… ألف وسبعمية مرة حجمها", 0.0, color=WHITE, px=80)
    elif i == 5: C("البخار بيطير الزيت المولع", 0.0, color=ORANGE, px=88)
    elif i == 6: step(c, u, 1); C("اقفل البوتاجاز", 0.3, color=GREEN, px=104)
    elif i == 7: step(c, u, 2); C("غطيها بغطا حديد أو صينية", 0.3, color=GREEN, px=86)
    elif i == 8: step(c, u, 3); C("سيب الغطا… وما تشيلش الطاسة", 0.3, color=GREEN, px=80)
    elif i == 9: C("كبرت؟ اطلع برّه واتصل بالمطافي", 0.0, color=CYAN, px=78)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.25), "boom", 0.08), (when(7, 0.4), "click", 0.06)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s04", cfg=cfg)
