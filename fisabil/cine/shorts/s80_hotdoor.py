# -*- coding: utf-8 -*-
"""Physics of Danger daily short J80: opening a hot door in a house fire. Behind it is very hot smoke and a fire that is
short of oxygen; opening the door feeds it air, the fire can grow in a second (backdraft / flashover) and the hot smoke
rushes out at you.
Rules: feel the door and handle with the back of the hand first; if hot keep it shut and seal the gap with a wet cloth;
go to the window, call the fire brigade and signal; if cool, open slowly, low, ready to shut it.
    python fisabil/cine/shorts/s80_hotdoor.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s48_microwave import wisp
from neon_j01 import phone

SCRIPT = os.path.join(HERE, "films", "shorts", "S80_hot_door.md")
PRE = "FS-P080"; SECTION = {3, 6, 10}
FIRE = (255, 110, 40); SMOKE = (120, 120, 130)
DX0, DX1, DT = 600, 860, FL - 640                           # door (front view): left hinge, right edge, top
HANDLE = (DX1 - 40, FL - 320)
WX = 600                                                    # partition wall in the cut-away
_R = np.random.default_rng(80).random((120, 4))


def flames(c, x, y, w, h, t, a=1.0, n=7):
    """Flickering flame tongues on a base of width w at y."""
    if a <= 0.01: return
    for j in range(n):
        q = _R[j]; fx = x - w / 2 + w * (j + 0.5) / n
        hh = h * (0.6 + 0.4 * math.sin(t * (7 + 3 * q[0]) + j * 1.7)) * (0.7 + 0.3 * q[1])
        p = skia.Path(); p.moveTo(fx - w / n * 0.7, y)
        p.quadTo(fx - w / n * 0.5, y - hh * 0.6, fx + 10 * math.sin(t * 9 + j), y - hh)
        p.quadTo(fx + w / n * 0.5, y - hh * 0.6, fx + w / n * 0.7, y); p.close()
        fill(c, p, FIRE, 0.55 * a); stroke(c, p, YEL, 4, a, glow=0.8)
    glow_blob(c, x, y - h * 0.4, w * 0.8, FIRE, 0.35 * a)


def smoke(c, x0, x1, y0, y1, t, a=1.0, n=26, drift=0.0):
    """Thick hot smoke filling a box; drift moves it sideways (negative = toward the left room)."""
    for j in range(n):
        q = _R[j + 30]; ph = (t * 0.12 + q[0]) % 1.0
        x = lerp(x0, x1, q[1]) + drift * ph * 400; y = lerp(y0, y1, q[2])
        glow_blob(c, x, y, 70 + 60 * q[3], SMOKE, 0.30 * a)


def room(c, a=1.0, top=True):
    dark(c); floor(c)
    if top: stroke(c, line((60, FL - 800), (1020, FL - 800)), DIM, 3, 0.5 * a, glow=0)


def door(c, t, opn=0.0, hot=1.0, seal=0.0, a=1.0):
    """Door seen face-on, hinged at its left edge; opn swings it toward us and shows the burning room behind."""
    fr = skia.Path(); fr.addRect(skia.Rect.MakeLTRB(DX0 - 16, DT - 16, DX1 + 16, FL)); stroke(c, fr, WHITE, 6, a)
    if opn > 0.01:
        hole = skia.Path(); hole.addRect(skia.Rect.MakeLTRB(DX0, DT, DX1, FL)); fill(c, hole, (60, 20, 10), a)
        flames(c, (DX0 + DX1) / 2, FL, DX1 - DX0, 260 + 300 * opn, t, a=hot * a)
    w = (DX1 - DX0) * math.cos(math.radians(80 * smooth(opn)))
    sk = 50 * math.sin(math.radians(80 * smooth(opn)))
    p = skia.Path(); p.moveTo(DX0, DT); p.lineTo(DX0 + w, DT - sk); p.lineTo(DX0 + w, FL + sk * 0.3); p.lineTo(DX0, FL); p.close()
    fill(c, p, (34, 30, 30), a); stroke(c, p, WHITE, 6, a)
    if opn < 0.3:
        for j in range(2):
            r = skia.Path(); r.addRoundRect(skia.Rect.MakeLTRB(DX0 + 40, DT + 50 + 300 * j, DX1 - 40, DT + 260 + 300 * j), 8, 8); stroke(c, r, DIM, 3, a, glow=0)
        c.drawCircle(DX0 + w - 40, HANDLE[1], 14, skia.Paint(AntiAlias=True, Color=col(YEL, a)))
        if hot > 0.01 and seal < 0.99:                       # glow and smoke leaking under the door
            glow_blob(c, (DX0 + DX1) / 2, FL - 4, 160, FIRE, 0.45 * hot * (1 - seal) * a)
            for j in range(3): wisp(c, DX0 + 70 + 60 * j, FL - 10, t + j, a=hot * (1 - seal) * a, h=160, n=2)


def cut(c, t, opn=0.0, air=0.0, grow=0.0, rush=0.0, a=1.0):
    """Cut-away: our room on the left, burning room on the right, partition wall with the door at WX."""
    dark(c); floor(c)
    stroke(c, line((60, FL - 640), (1020, FL - 640)), WHITE, 5, a)
    stroke(c, line((WX, FL - 640), (WX, FL - 420 * smooth(opn) - 220 * (opn < 0.01) - (0 if opn > 0.01 else 0))), WHITE, 10, a)
    if opn < 0.01: stroke(c, line((WX, FL - 640), (WX, FL)), WHITE, 10, a)
    else:                                                    # door leaf swung into our room
        stroke(c, line((WX, FL - 420), (WX - 200 * smooth(opn), FL - 420 + 40 * smooth(opn))), YEL, 8, a)
    hot = skia.Path(); hot.addRect(skia.Rect.MakeLTRB(WX + 5, FL - 640, 1020, FL)); fill(c, hot, (50, 18, 10), a)
    smoke(c, WX + 40, 1000, FL - 620, FL - 380, t, a, drift=-rush)
    flames(c, 820, FL, 260, lerp(90, 460, grow), t, a=lerp(0.5, 1.0, grow) * a)
    for j in range(24):                                      # air (oxygen) dots on our side; with the door open they flow low into the fire
        q = _R[j + 70]; ph = (t * 0.35 + q[0]) % 1.0
        x = lerp(100, 560, q[1]); y = lerp(FL - 560, FL - 40, q[2])
        if air > 0.01 and q[2] > 0.45:
            x = lerp(x, lerp(WX - 40, 900, ph), air); y = lerp(y, lerp(FL - 120, FL - 60, q[3]), air)
        glow_blob(c, x, y, 10, CYAN, 0.8 * a)
    if rush > 0.01:                                          # hot smoke pouring out at the top of the opening
        for j in range(10):
            q = _R[j]; ph = (t * 0.8 + q[0]) % 1.0
            glow_blob(c, lerp(WX + 40, 160, ph), FL - 400 - 80 * q[1] - 60 * ph, 60 + 40 * ph, SMOKE, 0.45 * rush * a)
        arrow(c, WX + 40, FL - 480, 260, FL - 500, SMOKE, 8, rush * a, head=26)


def wet_cloth(c, k, a=1.0):
    if k <= 0.01: return
    w = (DX1 - DX0 + 60) * k
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(DX0 - 30, FL - 46, DX0 - 30 + w, FL), 18, 18)
    fill(c, p, (40, 90, 170), 0.8 * a); stroke(c, p, CYAN, 5, a, glow=0.5)
    for j in range(int(5 * k)): glow_blob(c, DX0 + 20 + 60 * j, FL + 8, 8, CYAN, 0.8 * a)


def window(c, x, y, a=1.0):
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(x - 170, y - 230, x + 170, y + 230)); fill(c, p, (16, 24, 44), a); stroke(c, p, WHITE, 7, a)
    stroke(c, line((x, y - 230), (x, y + 230)), WHITE, 5, a); stroke(c, line((x - 170, y), (x + 170, y)), WHITE, 5, a)
    for j in range(5): fill(c, circle(x - 140 + 70 * j, y - 200 + 37 * (j % 3), 3), WHITE, 0.6 * a)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # a fire in the flat, you're in a room with the door shut
        k = smooth(seg(u, 0.05 * d, 0.95 * d))
        cam(c, lerp(1.0, 1.15, k), 560, FL - 380, t=t); room(c); door(c, t)
        man(c, 300, t, facing=1, gaze=0.3, fear=0.4)
    elif i == 1:                                 # you grabbed the handle and opened the door to escape
        k = smooth(seg(u, 0.55 * d, 0.95 * d))
        cam(c, 1.1, 560, FL - 380, t=t); room(c); door(c, t, opn=0.35 * k)
        x = lerp(300, 520, smooth(seg(u, 0.0, 0.45 * d)))
        man(c, x, t, facing=1, gaze=0.3, walk=0.7 * (u < 0.45 * d),
            hands=(None, mix(point(hip(x), PS, 1, 0, 24, -10), (DX1 - 40 - 120 * k, HANDLE[1]), smooth(seg(u, 0.35 * d, 0.55 * d)))))
    elif i == 2:                                 # and the fire and smoke came in at you all at once
        k = smooth(seg(u, 0.0, 0.2 * d))
        cam(c, 1.1, 560, FL - 380, t=t, shake=k); room(c); door(c, t, opn=lerp(0.35, 1.0, k))
        for j in range(14):
            q = _R[j]; ph = (t * 0.9 + q[0]) % 1.0
            glow_blob(c, lerp(700, 120, ph), FL - 520 + 300 * q[1], 90 + 80 * ph, SMOKE, 0.4 * k)
        glow_blob(c, 700, FL - 300, 420, FIRE, 0.45 * k)
        rec = smooth(seg(u, 0.05 * d, 0.4 * d)); x = lerp(520, 300, rec)
        man(c, x, t, facing=1, lean=-14 * rec, fear=1.0, gaze=0.6,
            hands=(point(hip(x), PS, 1, -14 * rec, 50, -170), point(hip(x), PS, 1, -14 * rec, 56, -150)))
    elif i == 3:                                 # behind the hot door: very hot smoke, and a fire short of air
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, FL - 420, t=t); cut(c, t)
        text(c, "دخان سخن", 810, FL - 700, 46, SMOKE, k)
        text(c, "ناقصها هوا", 820, FL + 90, 46, FIRE, seg(u, 0.5 * d, 0.7 * d))
    elif i == 4:                                 # open it, and the air on your side goes in to it
        k = smooth(seg(u, 0.1 * d, 0.35 * d))
        cam(c, 1.0, CX, FL - 420, t=t); cut(c, t, opn=k, air=smooth(seg(u, 0.3 * d, 0.9 * d)), grow=0.2 * k)
        arrow(c, 380, FL - 80, 760, FL - 80, CYAN, 7, seg(u, 0.4 * d, 0.6 * d), head=22)
    elif i == 5:                                 # so the fire grows in a second and the hot smoke rushes at you
        k = smooth(seg(u, 0.05 * d, 0.3 * d))
        cam(c, 1.0, CX, FL - 420, t=t, shake=0.8 * k); cut(c, t, opn=1.0, air=1.0, grow=k, rush=k)
        man(c, 260, t, facing=1, lean=-10 * k, fear=k, gaze=0.5)
        ring(c, 820, FL - 820, 70, k, "ثانية", RED, px=40)
    elif i == 6:                                 # one: before you open, touch the door and handle with the back of your hand
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.35, 640, FL - 360, t=t); room(c, top=False); door(c, t, hot=0.6)
        x = 420
        hd = mix(point(hip(x), PS, 1, 0, 24, -10), (DX0 + 120, FL - 420), k) if u < 0.55 * d else \
            mix((DX0 + 120, FL - 420), (HANDLE[0] - 40, HANDLE[1]), smooth(seg(u, 0.55 * d, 0.75 * d)))
        man(c, x, t, facing=1, gaze=0.4, hands=(None, hd), fist=(False, True))
        glow_blob(c, hd[0], hd[1], 40, FIRE, 0.6 * k)
        check(c, DX0 + 120, FL - 700, 40, seg(u, 0.8 * d, 0.95 * d))
    elif i == 7:                                 # two: if it's hot keep it shut and block the gap under it with a wet cloth
        k = smooth(seg(u, 0.2 * d, 0.7 * d))
        cam(c, 1.15, 620, FL - 380, t=t); room(c); door(c, t, seal=k); wet_cloth(c, k)
        x = 420
        figure(c, (x, FL - 70), PS, t, facing=1, lean=40, knee=(-1, -1), leg_len=34,
               feet=((x - 20, FL), (x + 40, FL)), hands=((lerp(x + 80, DX0, k), FL - 30), (lerp(x + 100, DX0 + 120, k), FL - 30)))
        check(c, DX1 - 60, FL - 760, 40, seg(u, 0.75 * d, 0.92 * d))
    elif i == 8:                                 # three: go to the window, call the fire brigade, and wave to people
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.1, 520, FL - 400, t=t); room(c)
        window(c, 380, FL - 520)
        x = 680
        wave = (470 + 30 * math.sin(t * 9), FL - 500)
        man(c, x, t, facing=-1, gaze=0.5, hands=((x - 50, FL - 440), wave))
        phone(c, x - 50, FL - 470, 0.32 * k + 0.01, t, ringing=k)
    elif i == 9:                                 # if the door is cool, open it slowly, staying low, ready to shut it
        k = smooth(seg(u, 0.3 * d, 0.9 * d))
        cam(c, 1.1, 560, FL - 380, t=t); room(c); door(c, t, opn=0.3 * k, hot=0.0)
        x = 430
        figure(c, (x, FL - 80), PS, t, facing=1, lean=28, knee=(-1, -1), leg_len=34, gaze=0.6,
               feet=((x - 30, FL), (x + 40, FL)), hands=(None, (DX1 - 40 - 60 * k, HANDLE[1] + 40)))
        check(c, 240, FL - 720, 40, seg(u, 0.8 * d, 0.95 * d))
    else:
        outro(c, u, d, i, t)
    c.restore()

    if i == 0: C("حريق في الشقة… والباب مقفول", -1.0, color=RED, px=84)
    elif i == 1: C("مسكت الأكرة وفتحت عشان تهرب", 0.0, px=80)
    elif i == 2: C("النار والدخان دخلوا مرة واحدة", 0.0, color=RED, px=80)
    elif i == 3: C("ورا الباب السخن… نار ناقصها هوا", 0.0, color=YEL, px=74)
    elif i == 4: C("تفتح… والهوا بيدخل لها", 0.0, color=CYAN, px=90)
    elif i == 5: C("النار بتكبر في ثانية", 0.0, color=RED, px=94)
    elif i == 6: step(c, u, 1); C("المس الباب بضهر إيدك الأول", 0.3, color=GREEN, px=80)
    elif i == 7: step(c, u, 2); C("سخن؟ سيبه مقفول… وقماشة مبلولة تحته", 0.3, color=GREEN, px=66)
    elif i == 8: step(c, u, 3); C("روح للشباك… واطلب المطافي", 0.3, color=GREEN, px=80)
    elif i == 9: C("بارد؟ افتحه بالراحة وانت واطي", 0.0, color=CYAN, px=80)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.02), "boom", 0.09), (when(5, 0.05), "boom", 0.07), (when(6, 0.3), "click", 0.08),
                                     (when(8, 0.1), "alarm", 0.05)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s80", cfg=cfg)
