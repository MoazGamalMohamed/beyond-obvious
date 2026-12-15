# -*- coding: utf-8 -*-
"""Physics of Danger daily short J06 (9:16 short of film J06): the elevator is falling with you.
Jumping at the last moment does not help: a car falling 10 floors hits at ~25 m/s, the best jump gives 2-3 m/s up.
A lift hangs on several steel ropes, each able to hold the whole car, and an overspeed governor trips safety brakes
that grip the guide rails (Otis, 1853). If stuck: stay calm (the car is not airtight), press the alarm, call someone
and say which floor, don't force the doors or climb out of the roof hatch; wait for the technician, who cuts the power
first.
    python fisabil/cine/shorts/s06_elevator.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import neon_j06 as J
from neon_j06 import shaft, lift
from neon_j01 import phone
from rig import figure

SCRIPT = os.path.join(HERE, "films", "shorts", "S06_elevator.md")
PRE = "FS-P006"; SECTION = {3, 6, 10}
SX, CW, CH = J.SX, J.CW, J.CH
CY = 1450                                                  # bottom of the car in most shots


def view(c, z, cy, t, shake=0.0):
    cam(c, z, SX, cy, t=t, shake=shake); VIEW[:] = [z, cy]


VIEW = []
def veil(c):
    """Fade the shaft out above the art so ropes and walls never run under the caption."""
    if not VIEW: return
    z, cy = VIEW; y1 = cy + (600 - 960) / z; y0 = cy + (430 - 960) / z
    p = skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, y0), (0, y1)], [skia.Color(*BG, 255), skia.Color(*BG, 0)]))
    c.drawRect(skia.Rect.MakeLTRB(-3000, -4000, 5000, y1), p); VIEW.clear()


def stand_in(hip_dy=0.0, fear=0.0, hands=(None, None), t=0.0, facing=1, lean=0.0):
    def act(cc, L, R, T_, B):
        figure(cc, (SX - 40, B - 6 - LEG * J.PS - hip_dy), J.PS, t, 1.0, facing=facing, fear=fear, arm_len=50, hands=hands, lean=lean,
               feet=((SX - 50, B - 6 - hip_dy), (SX - 26, B - 6 - hip_dy)) if hip_dy > 0 else (None, None))
    return act


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # the elevator shook... and the light went off
        k = seg(u, 0.4 * d, 0.5 * d)
        view(c, 1.5, CY - 260, t, shake=1.0 * seg(u, 0.1 * d, 0.3 * d) * (1 - seg(u, 0.6 * d, d)))
        shaft(c, t)
        flick = 1.0 if u < 0.3 * d else (0.0 if (t * 9) % 1 < 0.5 else 1.0) * (1 - k)
        lift(c, CY, t, fear=seg(u, 0.2 * d, 0.5 * d), lamp=flick)
        if k > 0: c.drawPaint(skia.Paint(Color=skia.Color(0, 0, 0, int(110 * k))))
    elif i == 1:                                 # and you felt you were falling
        k = seg(u, 0.0, d)
        view(c, 1.4, CY - 260, t, shake=0.5)
        shaft(c, t, off=-2400 * k * k)
        lift(c, CY, t, fear=1.0, lamp=0.3)
        for j in range(6):
            x = SX - 300 + 120 * j
            stroke(c, line((x, CY - 700 + 140 * j % 300), (x, CY - 500 + 140 * j % 300)), WHITE, 3, 0.5 * k, glow=0.6)
    elif i == 2:                                 # one idea in your head: jump at the last moment
        ph = seg(u, 0.35 * d, 0.85 * d); jump = math.sin(math.pi * ph) * 110
        view(c, 1.6, CY - 230, t)
        shaft(c, t, off=-900 * u)
        lift(c, CY, t, lamp=0.4, act=stand_in(jump, fear=0.6, t=t, hands=((SX - 60, CY - 380 - jump), (SX - 10, CY - 380 - jump))))
        arrow(c, SX + 260, CY - 120, SX + 260, CY - 320, GREEN, 7, seg(u, 0.35 * d, 0.5 * d) * (1 - seg(u, 0.8 * d, d)), head=18)
    elif i == 3:                                 # 10 floors: 25 m/s; the best jump gives only 2 or 3
        k = smooth(seg(u, 0.1 * d, 0.6 * d)); k2 = smooth(seg(u, 0.5 * d, 0.8 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        x0, x1 = 120, 960
        for j, (v, lab, cc, kk) in enumerate(((25, "الأسانسير", RED, k), (2.5, "النطة", GREEN, k2))):
            y = 900 + 400 * j; L = (x1 - x0) * v / 25 * kk
            stroke(c, line((x0, y), (x0 + max(L, 2), y)), cc, 40, max(kk, 0.01), glow=1.0, core=False)
            text(c, lab, 540, y - 110, 64, cc, kk)
        text(c, "٢٥ متر في الثانية", 540, 1060, 56, WHITE, seg(u, 0.4 * d, 0.55 * d))
        text(c, "٢ أو ٣", 300, 1450, 60, WHITE, seg(u, 0.75 * d, 0.9 * d))
    elif i == 4:                                 # it hangs on several steel ropes, each one can hold the whole car
        cut = int(clamp(seg(u, 0.35 * d, 0.85 * d)) * 3.99)
        view(c, 1.3, CY - 300, t)
        shaft(c, t)
        lift(c, CY, t, ropes=4, cut=cut)
        if cut >= 3: check(c, SX + 290, CY - 600, 40, seg(u, 0.85 * d, 0.97 * d))
    elif i == 5:                                 # if the speed goes up, brakes grip the rails and the car stops
        k = seg(u, 0.0, 0.5 * d); b = seg(u, 0.45 * d, 0.55 * d)
        view(c, 1.3, CY - 300, t, shake=0.6 * b * (1 - seg(u, 0.6 * d, 0.8 * d)))
        off = -1500 * k * k if b < 1 else -1500
        shaft(c, t, off=off)
        lift(c, CY, t, brake=b, fear=0.6 * (1 - b), ropes=4, cut=4)
        if b >= 1: check(c, SX + 300, CY - 520, 40, seg(u, 0.75 * d, 0.9 * d))
    elif i == 6:                                 # one: calm down, the air inside won't run out
        view(c, 1.6, CY - 230, t)
        shaft(c, t)
        lift(c, CY, t, pose="sit", lamp=0.6)
        for j in range(4):
            ph = (t * 0.7 + j / 4) % 1.0; x = SX - 120 + 80 * j
            arrow(c, x, CY - CH - 40 - 60 * (1 - ph), x, CY - CH + 60 - 60 * (1 - ph), CYAN, 4, math.sin(ph * math.pi), head=12)
    elif i == 7:                                 # two: press the alarm, call someone outside, say which floor
        k = smooth(seg(u, 0.4 * d, 0.7 * d))
        view(c, 1.6, CY - 230, t)
        shaft(c, t)
        R = SX + CW / 2
        lift(c, CY, t, alarm=seg(u, 0.1 * d, 0.3 * d), act=stand_in(0, t=t, hands=((R - 42, CY - CH + 240), (SX - 10, CY - 300))))
        phone(c, SX - 120, CY - 420, 0.32 * k + 0.01, t, ringing=k)
    elif i == 8:                                 # three: don't force the door open, don't climb out of the roof hatch
        view(c, 1.6, CY - 230, t)
        shaft(c, t)
        if u < 0.5 * d:
            lift(c, CY, t, door=1.0, act=stand_in(0, t=t, lean=10, hands=((SX - 6, CY - 230), (SX + 8, CY - 240))))
            xmark(c, SX + 40, CY - 90, 44, seg(u, 0.2 * d, 0.35 * d))
        else:
            lift(c, CY, t, act=stand_in(30, t=t, hands=((SX - 60, CY - CH + 10), (SX - 20, CY - CH + 10))))
            hp = skia.Path(); hp.addRect(skia.Rect.MakeLTRB(SX - 90, CY - CH - 10, SX + 10, CY - CH + 10)); stroke(c, hp, WHITE, 5)
            xmark(c, SX + 100, CY - CH + 80, 44, seg(u, 0.65 * d, 0.8 * d))
    elif i == 9:                                 # wait for the technician; he cuts the power first
        k = smooth(seg(u, 0.3 * d, 0.55 * d))
        view(c, 1.0, 1150, t)
        shaft(c, t, floors=False)
        LX = SX + J.SW / 2
        stroke(c, line((LX, 1500), (1300, 1500)), DIM, 8, 0.7)
        lift(c, 1250, t, pose="sit", lamp=0.6)
        pb = skia.Path(); pb.addRoundRect(skia.Rect.MakeLTRB(960, 1120, 1040, 1260), 8, 8); stroke(c, pb, WHITE, 5)
        c.save(); c.translate(1000, 1190); c.rotate(lerp(-35, 35, k)); stroke(c, line((0, 0), (0, -50)), RED if k < 0.5 else GREEN, 9, 1.0, glow=1.0); c.restore()
        man(c, 900, t, y=1500, s=1.3, facing=1, hands=((990, 1170), (995, 1160)))
        check(c, 1000, 1060, 34, seg(u, 0.6 * d, 0.75 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    veil(c)
    c.restore()

    if i == 0: C("الأسانسير اتهز… والنور طفى", 0.0, px=90)
    elif i == 1: C("وحسيت إنك بتقع", 0.0, color=RED, px=104)
    elif i == 2: C("أنط في آخر لحظة؟", 0.0, color=YEL, px=104)
    elif i == 3: C("الوقعة ٢٥… والنطة ٢ أو ٣ بس", 0.0, color=RED, px=84)
    elif i == 4: C("كل حبل لوحده يشيل الأسانسير كله", 0.0, color=WHITE, px=74)
    elif i == 5: C("فرامل بتمسك في القضبان", 0.0, color=GREEN, px=92)
    elif i == 6: step(c, u, 1); C("اهدا… الهوا مش هيخلص", 0.3, color=GREEN, px=92)
    elif i == 7: step(c, u, 2); C("دوس الإنذار… واتصل", 0.3, color=GREEN, px=96)
    elif i == 8: step(c, u, 3); C("ما تفتحش الباب… ولا فتحة السقف", 0.3, color=GREEN, px=76)
    elif i == 9: C("استنى الفني", 0.0, color=CYAN, px=110)


def cfg():
    return cfg_default("tense", sfx=[(when(0, 0.1), "drop", 0.07), (when(5, 0.45), "crackle", 0.06)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s06", cfg=cfg)
