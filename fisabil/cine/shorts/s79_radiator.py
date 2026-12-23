# -*- coding: utf-8 -*-
"""Physics of Danger daily short J79: opening a hot radiator cap. The cooling system runs under pressure, which lifts the
boiling point, so the coolant is hotter than 100 degrees without boiling. Open the cap and the pressure falls at once:
the liquid flashes to steam and sprays out (flash boiling).
Rules: pull over, switch off, wait at least half an hour; never open it hot; when cool open slowly with a cloth, face
away; top up only when the engine is cold.
    python fisabil/cine/shorts/s79_radiator.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s14_jumpstart import car_side
from s48_microwave import wisp
from s10_pressure import gauge
from s13_cleaners import held_bottle, pour

SCRIPT = os.path.join(HERE, "films", "shorts", "S79_radiator.md")
PRE = "FS-P079"; SECTION = {3, 6, 10}
HOT = (255, 120, 60)
CAP = (690, 1130)                                           # radiator cap (top of the filler neck)
RAD = (260, 1180, 760, 1470)                                # radiator core box
MX = 860                                                    # the driver beside the engine bay
_R = np.random.default_rng(79).random((80, 4))


def road(c, t, a=1.0):
    dark(c); floor(c)
    for j in range(6):
        x = ((j * 260 - t * 0) % 1560) - 240
        stroke(c, line((x, FL + 120), (x + 140, FL + 120)), DIM, 8, 0.6 * a, glow=0)


def tgauge(c, x, y, r, k, a=1.0):
    """Engine temperature dial: needle from C (left) to H (right, red zone)."""
    stroke(c, circle(x, y, r), WHITE, 7, a)
    arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(x - r + 18, y - r + 18, x + r - 18, y + r - 18), -50, 35)
    stroke(c, arc, RED, 12, a, glow=0.8)
    arc2 = skia.Path(); arc2.addArc(skia.Rect.MakeLTRB(x - r + 18, y - r + 18, x + r - 18, y + r - 18), -165, 110)
    stroke(c, arc2, CYAN, 8, a, glow=0.4)
    an = math.radians(lerp(-160, -25, k))
    stroke(c, line((x, y), (x + 0.8 * r * math.cos(an), y + 0.8 * r * math.sin(an))), YEL, 8, a, glow=1.0)
    c.drawCircle(x, y, 12, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))
    # little thermometer icon under the dial
    tb = skia.Path(); tb.addRoundRect(skia.Rect.MakeLTRB(x - 8, y + 26, x + 8, y + 70), 8, 8); stroke(c, tb, WHITE, 4, a, glow=0)
    c.drawCircle(x, y + 76, 12, skia.Paint(AntiAlias=True, Color=col(RED if k > 0.7 else CYAN, a)))


def bay(c, t, hot=1.0, cap_off=0.0, a=1.0):
    """Close engine bay: radiator core, top tank, filler neck with the cap; hot = orange glow of the coolant."""
    x0, y0, x1, y1 = RAD
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x0 - 80, y0 - 160, x1 + 140, FL), 24, 24); fill(c, b, (18, 20, 26), a); stroke(c, b, DIM, 4, a, glow=0)
    core = skia.Path(); core.addRoundRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), 12, 12); fill(c, core, (26, 28, 36), a); stroke(c, core, WHITE, 6, a)
    for j in range(1, 14): stroke(c, line((x0 + j * (x1 - x0) / 14, y0 + 8), (x0 + j * (x1 - x0) / 14, y1 - 8)), DIM, 3, a, glow=0)
    tank = skia.Path(); tank.addRoundRect(skia.Rect.MakeLTRB(x0 - 10, y0 - 70, x1 + 10, y0), 16, 16); fill(c, tank, (30, 32, 42), a); stroke(c, tank, WHITE, 6, a)
    neck = skia.Path(); neck.addRect(skia.Rect.MakeLTRB(CAP[0] - 30, CAP[1] + 10, CAP[0] + 30, y0 - 70)); fill(c, neck, (30, 32, 42), a); stroke(c, neck, WHITE, 5, a)
    if hot > 0.01: glow_blob(c, (x0 + x1) / 2, (y0 + y1) / 2, 300, HOT, 0.25 * hot * a)
    cy = CAP[1] - 60 * smooth(cap_off); cx = CAP[0] + 40 * smooth(cap_off)
    cp = skia.Path(); cp.addRoundRect(skia.Rect.MakeLTRB(cx - 52, cy - 10, cx + 52, cy + 22), 10, 10); fill(c, cp, (40, 42, 54), a); stroke(c, cp, YEL, 6, a, glow=0.5)
    stroke(c, line((cx - 20, cy - 10), (cx - 20, cy - 26)), YEL, 6, a); stroke(c, line((cx + 20, cy - 10), (cx + 20, cy - 26)), YEL, 6, a)


def geyser(c, t, k, a=1.0, h=700, lean=0.25):
    """Boiling coolant and steam blasting out of the open neck: drops on ballistic paths + a steam column."""
    if k <= 0.01: return
    x0, y0 = CAP[0], CAP[1] + 10
    for j in range(40):
        q = _R[j]; ph = (t * (1.2 + q[0]) + q[1]) % 1.0
        vx = (q[2] - 0.5 + lean) * 900; vy = -(0.6 + 0.4 * q[3]) * h * 2.4
        tt = ph * 0.9
        x = x0 + vx * tt; y = y0 + vy * tt + 0.5 * 2600 * tt * tt
        if y > y0 + 40: continue
        glow_blob(c, x, y, 10 + 8 * q[0], HOT if j % 3 else WHITE, 0.9 * k * a * (1 - ph * 0.6))
    for j in range(5):
        wisp(c, x0 - 60 + 30 * j, y0 - 40, t * 2.5 + j, a=k * a, h=h * 0.8, n=3, sp=2.0)
    glow_blob(c, x0, y0 - h * 0.4, 260, WHITE, 0.22 * k * a)


def section(c, t, press=1.0, boil=0.0, a=1.0):
    """Cut-away of the sealed radiator tank: coolant, pressure arrows on the walls, thermometer above the boiling mark."""
    x0, y0, x1, y1 = 200, 1060, 760, 1460
    tk = skia.Path(); tk.addRoundRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), 30, 30); fill(c, tk, (22, 24, 32), a); stroke(c, tk, WHITE, 7, a)
    lq = skia.Path(); lq.addRoundRect(skia.Rect.MakeLTRB(x0 + 10, y0 + 90, x1 - 10, y1 - 10), 24, 24); fill(c, lq, HOT, 0.35 * a); stroke(c, lq, HOT, 4, a, glow=0.4)
    for j in range(5):                                       # pressure pushing on the walls
        pa = press * a
        yy = y0 + 90 + 60 * j
        arrow(c, x0 + 110, yy, x0 + 30, yy, YEL, 5, pa, head=14); arrow(c, x1 - 110, yy, x1 - 30, yy, YEL, 5, pa, head=14)
    for j in range(4): arrow(c, x0 + 160 + 100 * j, y0 + 150, x0 + 160 + 100 * j, y0 + 30, YEL, 5, press * a, head=14)
    if boil > 0.01:                                          # flash boiling: bubbles everywhere at once
        for j in range(60):
            q = _R[j % 80]; ph = (t * (0.8 + q[0]) + q[1]) % 1.0
            bx = lerp(x0 + 40, x1 - 40, q[2]); by = lerp(y1 - 30, y0 + 100, ph)
            stroke(c, circle(bx, by, 6 + 10 * q[3]), WHITE, 3, boil * a * (1 - ph * 0.5), glow=0.4)


def thermo(c, x, y, k, mark, a=1.0, h=420):
    """Thermometer with the normal boiling mark; the liquid stands above it."""
    tube = skia.Path(); tube.addRoundRect(skia.Rect.MakeLTRB(x - 22, y - h, x + 22, y), 22, 22); stroke(c, tube, WHITE, 6, a)
    fl = skia.Path(); fl.addRoundRect(skia.Rect.MakeLTRB(x - 10, lerp(y - 40, y - h + 20, k), x + 10, y), 10, 10); fill(c, fl, RED, a)
    c.drawCircle(x, y + 24, 36, skia.Paint(AntiAlias=True, Color=col(RED, a))); stroke(c, circle(x, y + 24, 36), WHITE, 6, a)
    my = lerp(y - 40, y - h + 20, 0.62)
    stroke(c, line((x - 50, my), (x + 50, my)), CYAN, 5, mark * a, glow=0.6)
    text(c, "الغليان", x - 120, my + 12, 40, CYAN, mark * a)


def cloth(c, x, y, a=1.0):
    p = skia.Path(); p.moveTo(x - 80, y - 20); p.quadTo(x, y - 60, x + 80, y - 20); p.lineTo(x + 70, y + 40); p.quadTo(x, y + 10, x - 70, y + 40); p.close()
    fill(c, p, (60, 120, 200), 0.6 * a); stroke(c, p, CYAN, 5, a, glow=0.4)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # the car overheated on the road, the gauge went up
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.0, CX, 1200, t=t); road(c, t)
        car_side(c, 460, FL, 0.62, t, 1, lights=1.0)
        wisp(c, 700, FL - 220, t, a=k, h=300, n=4)
        tgauge(c, 790, 860, 120, k)
    elif i == 1:                                 # you got out and opened the radiator cap straight away
        k = smooth(seg(u, 0.3 * d, 0.85 * d))
        cam(c, 1.0, 560, 1180, t=t)
        dark(c); bay(c, t, cap_off=k * 0.15)
        wisp(c, CAP[0], CAP[1] - 20, t, a=0.5, h=200)
        man(c, MX, t, facing=-1, lean=14, gaze=0.7, hands=((CAP[0] + 40 + 10 * math.sin(t * 8) * k, CAP[1] - 10), None))   # far hand: the arm passes behind the head
    elif i == 2:                                 # and the boiling water shot out at your face
        k = smooth(seg(u, 0.0, 0.25 * d))
        cam(c, 1.0, 560, 1180, t=t, shake=0.8 * k)
        dark(c); bay(c, t, cap_off=1.0)
        geyser(c, t, k, lean=0.35)
        rec = smooth(seg(u, 0.1 * d, 0.5 * d))
        mx = MX - 70 + 30 * rec                         # recoils, but stays whole inside the frame
        man(c, mx, t, facing=-1, lean=lerp(14, -18, rec), gaze=0.7, fear=1.0, red=k,
            hands=(point(hip(mx), PS, -1, lerp(14, -18, rec), 40, -170), point(hip(mx), PS, -1, lerp(14, -18, rec), 46, -160)))
        glow_blob(c, 540, 960, 900, RED, 0.12 * k)
    elif i == 3:                                 # under pressure the water gets hotter than normal boiling, and doesn't boil
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.15, 590, 1200, t=t); dark(c)
        section(c, t, press=k)
        thermo(c, 980, 1440, lerp(0.4, 0.85, k), mark=1.0)
    elif i == 4:                                 # open the cap and the pressure falls all at once
        k = smooth(seg(u, 0.2 * d, 0.45 * d))
        cam(c, 1.15, 590, 1200, t=t); dark(c)
        section(c, t, press=1 - k)
        cp = skia.Path(); cp.addRoundRect(skia.Rect.MakeLTRB(470, 1020 - 200 * k, 570, 1050 - 200 * k), 10, 10); stroke(c, cp, YEL, 6, 1.0, glow=0.5)
        gauge(c, 920, 820, 110, 1 - k)
    elif i == 5:                                 # so the water boils in an instant and blasts out as steam and boiling water
        k = smooth(seg(u, 0.05 * d, 0.3 * d))
        cam(c, 1.15, 560, 1180, t=t, shake=0.6 * k); dark(c)
        section(c, t, press=0.0, boil=k)
        for j in range(30):
            q = _R[j]; ph = (t * (1.2 + q[0]) + q[1]) % 1.0; tt = ph * 0.8
            x = 520 + (q[2] - 0.5) * 700 * tt; y = 1050 - (1300 + 500 * q[3]) * tt + 1300 * tt * tt
            if y < 1050: glow_blob(c, x, y, 12, HOT if j % 3 else WHITE, 0.9 * k * (1 - 0.6 * ph))
        for j in range(4): wisp(c, 460 + 40 * j, 1010, t * 2 + j, a=k, h=500, n=3, sp=2.0)
    elif i == 6:                                 # one: pull over, switch off, let it cool half an hour at least
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, 1.0, CX, 1200, t=t); road(c, t)
        car_side(c, 460, FL, 0.62, t, 1, lights=0.0)
        wisp(c, 700, FL - 220, t, a=1 - k, h=300, n=4)
        man(c, 930, t, facing=-1, gaze=0.2)
        ring(c, 700, 900, 110, k, "نص ساعة", YEL, px=44)
        tgauge(c, 300, 880, 90, lerp(0.95, 0.4, k))
    elif i == 7:                                 # two: never open the radiator cap while it's hot
        k = smooth(seg(u, 0.05 * d, 0.5 * d))
        cam(c, 1.2, 600, 1160, t=t); dark(c); bay(c, t)
        wisp(c, CAP[0], CAP[1] - 20, t, a=0.7, h=220)
        man(c, MX, t, facing=-1, lean=14 * k, gaze=0.7, hands=(mix((MX - 60, FL - 250), (CAP[0] + 60, CAP[1] - 30), k), None))
        xmark(c, CAP[0] - 140, CAP[1] - 160, 50, seg(u, 0.5 * d, 0.7 * d))
    elif i == 8:                                 # three: when it's cool, open slowly with a cloth, face turned away
        k = smooth(seg(u, 0.2 * d, 0.8 * d))
        cam(c, 1.1, 600, 1160, t=t); dark(c); bay(c, t, hot=0.0, cap_off=0.1 * k)
        cloth(c, CAP[0], CAP[1] - 2)
        hp = hip(MX + 40)
        man(c, MX + 40, t, facing=-1, lean=-6, gaze=-0.8, head_tilt=-14, hands=(None, (CAP[0] + 50, CAP[1] - 20)))
        ring(c, CAP[0], CAP[1], 90, k, "", GREEN, px=30)
        check(c, CAP[0] - 170, CAP[1] - 170, 40, seg(u, 0.75 * d, 0.92 * d))
    elif i == 9:                                 # and the water, add it with the engine cold, not hot
        k = smooth(seg(u, 0.15 * d, 0.45 * d))
        cam(c, 1.1, 600, 1150, t=t); dark(c); bay(c, t, hot=0.0, cap_off=1.0)
        tilt = -55 * k
        hand = (CAP[0] + 120, CAP[1] - 140)
        sp, md, lo = held_bottle(c, hand[0], hand[1], 0.8, CYAN, "", tilt=tilt)       # bottle first: it sits behind his head
        man(c, MX + 90, t, facing=-1, lean=8, gaze=0.7, hands=(hand, None))          # far hand: arm behind the head
        pour(c, sp[0], sp[1], CAP[1] + 10, t, CYAN, smooth(seg(u, 0.4 * d, 0.6 * d)) * (k > 0.95))
        check(c, CAP[0] - 200, CAP[1] - 200, 40, seg(u, 0.7 * d, 0.9 * d))
    else:
        outro(c, u, d, i, t)
    c.restore()

    if i == 0: C("العربية سخنت… والمؤشر طلع لفوق", -1.0, color=RED, px=80)
    elif i == 1: C("فتحت غطا الرادياتير على طول", 0.0, px=84)
    elif i == 2: C("والمية المغلية طلعت على وشك", 0.0, color=RED, px=80)
    elif i == 3: C("تحت ضغط… أسخن من الغليان ومش بتغلي", 0.0, color=YEL, px=68)
    elif i == 4: C("تفتح الغطا… الضغط يقع مرة واحدة", 0.0, color=CYAN, px=74)
    elif i == 5: C("بتغلي في لحظة… وتطلع بخار بقوة", 0.0, color=RED, px=76)
    elif i == 6: step(c, u, 1); C("اطفي العربية… وسيبها تبرد نص ساعة", 0.3, color=GREEN, px=70)
    elif i == 7: step(c, u, 2); C("عمرك ما تفتحه وهو سخن", 0.3, color=GREEN, px=86)
    elif i == 8: step(c, u, 3); C("افتحه بالراحة بقماشة… ووشك بعيد", 0.3, color=GREEN, px=72)
    elif i == 9: C("المية… والموتور بارد", 0.0, color=CYAN, px=94)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.02), "boom", 0.08), (when(4, 0.25), "drop", 0.06), (when(5, 0.05), "crackle", 0.06),
                                     (when(6, 0.3), "click", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s79", cfg=cfg)
