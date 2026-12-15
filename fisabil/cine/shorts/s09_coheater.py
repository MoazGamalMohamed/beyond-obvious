# -*- coding: utf-8 -*-
"""Physics of Danger daily short J09 (9:16 short of film J09): the gas water heater in a closed bathroom.
A flame in a closed room runs short of oxygen, burns incompletely and makes carbon monoxide: no colour, no smell.
The blood's oxygen carrier grabs it about 200 times more strongly than oxygen, so the brain and heart starve; it makes
you sleepy, so you stay. Dizzy with the heater on: get out at once; open the windows, turn the heater off; anyone who
fainted: to fresh air and call the ambulance (123). The heater belongs outside the bathroom, with a flue to the
outside (WHO / CDC carbon-monoxide guidance).
    python fisabil/cine/shorts/s09_coheater.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import neon_j09 as J
from neon_j09 import bathroom, heater, co_dots, rbc, head_heart, person, seated_floor
from neon_j01 import phone

SCRIPT = os.path.join(HERE, "films", "shorts", "S09_gas_heater_co.md")
PRE = "FS-P009"; SECTION = {3, 6, 10}
BS, BX, BY = 0.72, 80 - 300 * 0.72, 950 - 300 * 0.72     # bathroom set -> 9:16 frame
L_, R_, TOP, FLB = J.L_, J.R_, J.TOP, J.FL
SHX = L_ + 270                                             # under the shower


def to_screen(x, y): return (BX + x * BS, BY + y * BS)


def B(c): c.save(); c.translate(BX, BY); c.scale(BS, BS)


def dots(c, t, k, **kw):
    """Carbon monoxide drifting in the room (no letters: only script words go on screen)."""
    co_dots(c, t, k, label=False, **kw)


def cell(c, x, y, t, co=False, a=1.0):
    rbc(c, x, y, 1.3, t, cargo=None, a=a)
    yy = y - 110
    if co:
        stroke(c, circle(x, yy, 70), DIM, 3, 0.7 * a, glow=0, dash=(10, 10), phase=t * 30, core=False)
        for dx, cc in ((-26, DIM), (26, CYAN)): stroke(c, circle(x + dx, yy, 24), cc, 6, a, glow=0.6)
    else:
        for dx in (-26, 26): stroke(c, circle(x + dx, yy, 24), CYAN, 6, a, glow=0.6)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # bathroom shut, heater on, hot water
        k = smooth(seg(u, 0.0, d))
        cam(c, lerp(1.45, 1.6, k), *to_screen(SHX + 200, FLB - 260), t=t); dark(c)
        B(c); bathroom(c, t, steam=0.7); person(c, SHX, t, facing=1, gaze=0.3); c.restore()
    elif i == 1:                                 # and suddenly... dizziness and a headache
        k = seg(u, 0.0, d)
        cam(c, 1.7, *to_screen(SHX + 120, FLB - 280), t=t, shake=0.3); dark(c)
        B(c); bathroom(c, t, steam=0.7, lack=0.6); dots(c, t, 0.5 + 0.4 * k)
        person(c, SHX, t, facing=1, lean=8 * math.sin(t * 2.5), fear=0.6, hands=((SHX - 30, FLB - 300), (SHX + 10, FLB - 305)))
        hx, hy = SHX + 10, FLB - 330
        for j in range(3):
            an = t * 3 + j * 2.1; stroke(c, circle(hx + 70 * math.cos(an), hy - 70 + 20 * math.sin(an), 10), YEL, 4, 0.8, glow=0.8)
        c.restore()
    elif i == 2:                                 # and you want to sleep: this isn't normal tiredness
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.7, *to_screen(L_ + 260, FLB - 230), t=t); dark(c)
        B(c); bathroom(c, t, steam=0.6, lack=0.8); dots(c, t, 0.9)
        seated_floor(c, L_ + 120, t, droop=k); c.restore()
        glow_blob(c, *to_screen(L_ + 140, FLB - 120), 260, RED, 0.25 + 0.15 * math.sin(t * 3))
    elif i == 3:                                 # a flame in a closed room lacks oxygen, burns short, makes carbon monoxide
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        hx, hy = to_screen((J.HX0 + J.HX1) / 2, (J.HY0 + J.HY1) / 2)
        cam(c, 2.2, hx, hy + 60, t=t); dark(c)
        B(c); bathroom(c, t, lack=k)
        dots(c, t, seg(u, 0.5 * d, d), x0=J.HX0 - 250, x1=J.HX1 + 60, y0=J.HY0 - 80, y1=J.HY1 + 60); c.restore()
    elif i == 4:                                 # it has no colour, no smell
        cam(c, 1.5, *to_screen(SHX + 230, FLB - 270), t=t); dark(c)
        B(c); bathroom(c, t, steam=0.4, lack=1.0); dots(c, t, 1.0)
        person(c, SHX, t, facing=1, gaze=0.3); c.restore()
        sx, sy = to_screen(SHX + 120, FLB - 520)
        p = skia.Path(); p.moveTo(sx, sy)
        for m in range(1, 7): p.lineTo(sx + m * 20, sy - 12 * math.sin(m * 1.8 + t * 3))
        stroke(c, p, DIM, 5, 0.9, glow=0.6)
        xmark(c, sx + 60, sy, 36, seg(u, 0.4 * d, 0.55 * d))
    elif i == 5:                                 # the blood grabs it 200 times more than oxygen; brain and heart starve
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        if u < 0.55 * d:
            k = seg(u, 0.05 * d, 0.5 * d)
            for sg in (-1, 1): stroke(c, line((-100, 1150 + sg * 300), (1200, 1150 + sg * 300)), J.BLOOD, 8, 1.0, glow=0.6)
            for j in range(5):
                x = (j * 300 + t * 120) % 1500 - 200
                cell(c, x, 1200 + 40 * math.sin(j * 2.1), t, co=(j * 0.37) % 1.0 < k)
            text(c, "٢٠٠×", 540, 1650, 90, RED, seg(u, 0.25 * d, 0.4 * d))
        else:
            head_heart(c, t, seg(u, 0.55 * d, d), x=540, y=1500, s=2.6)
    elif i == 6:                                 # one: dizzy with the heater on? get out of the bathroom at once
        k = smooth(seg(u, 0.15 * d, 0.9 * d))
        cam(c, 1.45, *to_screen(L_ + 60, FLB - 260), t=t); dark(c)
        B(c); bathroom(c, t, steam=0.4, lack=0.8, door=smooth(seg(u, 0.0, 0.25 * d))); dots(c, t, 0.7)
        xx = lerp(SHX, L_ - 250, k); person(c, xx, t, facing=-1, feet=feetw(xx, t, 0.8 * (k < 0.98), y=FLB, s=J.PS)); c.restore()
    elif i == 7:                                 # two: open the windows and turn the heater off
        k = smooth(seg(u, 0.1 * d, 0.45 * d)); k2 = smooth(seg(u, 0.5 * d, 0.8 * d))
        cam(c, 1.4, *to_screen(1090, FLB - 280), t=t); dark(c)
        B(c); bathroom(c, t, win=k, heat_on=1 - k2, lack=0.8); dots(c, t, 0.7 * (1 - 0.6 * k2))
        person(c, J.HX0 - 120, t, facing=1, hands=(None, (lerp(J.HX0 - 60, J.KNOB[0], k2), lerp(FLB - 300, J.KNOB[1], k2)))); c.restore()
        check(c, *to_screen((J.HX0 + J.HX1) / 2, J.HY0 - 80), 36, seg(u, 0.8 * d, 0.95 * d))
    elif i == 8:                                 # three: anyone who fainted, out to fresh air, call the ambulance, 123
        k = smooth(seg(u, 0.05 * d, 0.6 * d))
        cam(c, 1.5, *to_screen(L_ - 60, FLB - 260), t=t); dark(c)
        B(c); bathroom(c, t, door=1.0, win=1.0, heat_on=0.0); dots(c, t, 0.3)
        x = lerp(L_ + 120, L_ - 260, k)
        seated_floor(c, x, t, droop=1.0)
        person(c, x - 170, t, facing=1, lean=30, hands=((x - 40, FLB - 200), (x - 30, FLB - 190)))
        c.restore()
        phone(c, *to_screen(L_ - 170, FLB - 520), 0.35 * seg(u, 0.55 * d, 0.7 * d) + 0.01, t, ringing=seg(u, 0.6 * d, 0.8 * d))
        text(c, "١٢٣", to_screen(L_ - 20, 0)[0], to_screen(0, FLB - 560)[1], 60, YEL, seg(u, 0.65 * d, 0.8 * d))
    elif i == 9:                                 # the gas heater belongs outside the bathroom, with a flue to the outside
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.3, *to_screen(1450, FLB - 300), t=t); dark(c)
        B(c); bathroom(c, t, heat_on=0.0)
        hb = skia.Path(); hb.addRect(skia.Rect.MakeLTRB(J.HX0 - 10, J.HY0 - 10, J.HX1 + 10, FLB - 20)); fill(c, hb, (10, 10, 14))
        c.save(); c.translate(lerp(0, R_ + 60 - J.HX0, k), 0); heater(c, t, flue=k > 0.95); c.restore()
        c.restore()
        check(c, *to_screen(R_ + 260, J.HY0 - 120), 36, seg(u, 0.75 * d, 0.9 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("الحمام مقفول… والسخان شغال", 0.0, px=90)
    elif i == 1: C("وفجأة… دوخة وصداع", 0.0, color=RED, px=96)
    elif i == 2: C("ونفسك تنام… ده مش تعب عادي", 0.0, color=RED, px=84)
    elif i == 3: C("النار بتولع ناقصة… أول أكسيد الكربون", 0.0, color=ORANGE, px=70)
    elif i == 4: C("ملوش لون… ملوش ريحة", 0.0, color=WHITE, px=96)
    elif i == 5: C("الدم بيمسك فيه أكتر بميتين مرة", 0.0, color=RED, px=80)
    elif i == 6: step(c, u, 1); C("دوخت؟ اطلع من الحمام على طول", 0.3, color=GREEN, px=80)
    elif i == 7: step(c, u, 2); C("افتح الشبابيك… واقفل السخان", 0.3, color=GREEN, px=82)
    elif i == 8: step(c, u, 3); C("طلعه للهوا… واتصل بالإسعاف", 0.3, color=GREEN, px=82)
    elif i == 9: C("السخان مكانه برّه الحمام… وليه مدخنة", 0.0, color=CYAN, px=70)


def cfg():
    return cfg_default("tense", sfx=[(when(1, 0.1), "rise", 0.05), (when(7, 0.6), "click", 0.06)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s09", cfg=cfg)
