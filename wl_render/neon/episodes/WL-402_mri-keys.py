# -*- coding: utf-8 -*-
"""WL-402 "What If You Walked Into an MRI Room With Your Keys?" -- Apr 28 2027, B slot (F). Neon kit episode.

Spine: hook (an MRI magnet is up to ~60,000x Earth's field and never switched off) -> walk in with keys: the pull
rises steeply as you get close -> near the bore keys can be torn from your hand and fly in -> real cases: oxygen
tanks and chairs pulled in -> why always on (superconducting; ramping down and up is slow and costly) -> calm payoff:
that's why you're screened; leave metal outside and an MRI is very safe.
"""
SPEC = {
    "id": "WL-402", "slug": "mri-keys",
    "title": "What If You Walked Into an MRI Room With Your Keys? 🧲",
    "lines": ["An MRI magnet can be 60,000 times stronger than Earth's magnetic field, and it's never switched off.",
              "Walk in with your keys, and the pull grows fast the closer you get.",
              "Near the scanner, keys can tear out of your hand and fly straight into it.",
              "Oxygen tanks and even chairs have been pulled in.",
              "It stays on because turning a superconducting magnet off and back on is slow and costly.",
              "That's why you're checked for metal first. Leave it outside, and an MRI is very safe.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.28, 0.30, 0.30, 0.30, 0.30],
    "speed": 1.0,
    "sources": ["Clinical MRI 1.5-3 T; Earth's field ~25-65 microtesla (~50 uT): 1.5 T ~30,000x, 3 T ~60,000x (NIBIB/NIH; FDA MRI safety) - checked Dec 21 2026",
                "Superconducting magnets stay at field permanently; ramping down/up is slow and uses liquid helium (FDA; ACR Manual on MR Safety)",
                "Projectile (missile-effect) incidents with oxygen cylinders, chairs, keys (FDA MAUDE reports; ACR Manual on MR Safety). Screening and Zone IV access control keep MRI very safe"],
    "next_tease": "WHY IS THERE A GIANT EYE IN THE SAHARA?",
}

import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/kit")
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *
import neon as N


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_60 = CW("60", S[0], S[0] + 1.7)
T_EARTH = CW("earth", S[0], S[0] + 3.8)
T_NEVER = CW("never", S[0], S[0] + 6.0)
T_KEYS = CW("keys", S[1], S[1] + 0.7)
T_PULL = CW("pull", S[1], S[1] + 1.8)
T_CLOSER = CW("closer", S[1], S[1] + 2.9)
T_TEAR = CW("tear", S[2], S[2] + 1.8)
T_FLY = CW("fly", S[2], S[2] + 2.9)
T_OXY = CW("oxygen", S[3], S[3] + 0.1)
T_CHAIR = CW("chairs", S[3], S[3] + 1.5)
T_SUPER = CW("superconducting", S[4], S[4] + 1.5)
T_SLOW = CW("slow", S[4], S[4] + 4.2)
T_CHECK = CW("checked", S[5], S[5] + 0.5)
T_LEAVE = CW("leave", S[5], S[5] + 2.2)
T_SAFE = CW("safe", S[5], S[5] + 4.8)

MAG = (255, 90, 200); STEEL = (200, 210, 230); KEYC = (255, 210, 90); TANK = (120, 230, 140)
MX, MY = 760, 1120


def room(c, t, a=1.0):
    stage(c, t, ground=True)
    for k in range(6):                                                  # floor tiles in perspective
        stroke(c, line((W / 2 + (k - 2.5) * 140, G), (W / 2 + (k - 2.5) * 420, H + 40)), DIM, 2, 0.35, 0.2)


def mri(c, x, y, s, t, a=1.0, field=1.0):
    """front view of the scanner: rounded housing, bore, patient table; the field pulses through it"""
    y = min(y, G - 297 * s)                                              # it stands on the floor
    if field > 0:
        for k in range(4):
            ph = ((t * 0.35 + k / 4) % 1.0)
            o = skia.Path(); r = (180 + 380 * ph) * s
            o.addOval(skia.Rect.MakeLTRB(x - r * 1.15, y - r * 0.8, x + r * 1.15, y + r * 0.8))
            stroke(c, o, MAG, 3, 0.35 * (1 - ph) * field * a, 0.6)
    hw, hh = 300 * s, 330 * s
    hs = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - hw, y - hh, x + hw, y + hh * 0.9), 90 * s, 90 * s)
    p = skia.Path(); p.addRRect(hs)
    fill(c, p, STEEL, 0.12 * a); stroke(c, p, STEEL, 5, a, 0.9)
    fill(c, circle(x, y - 20 * s, 150 * s), (8, 10, 24), a); stroke(c, circle(x, y - 20 * s, 150 * s), MAG, 6, a, 1.2)
    stroke(c, circle(x, y - 20 * s, 120 * s), MAG, 2, 0.4 * a, 0.4)
    tb = poly((x - 90 * s, y + 60 * s), (x + 90 * s, y + 60 * s), (x + 130 * s, y + 140 * s), (x - 130 * s, y + 140 * s))
    fill(c, tb, STEEL, 0.25 * a); stroke(c, tb, STEEL, 4, a, 0.6)
    stroke(c, line((x - 110 * s, y + 140 * s), (x - 110 * s, y + hh * 0.9)), STEEL, 4, a, 0.4)
    stroke(c, line((x + 110 * s, y + 140 * s), (x + 110 * s, y + hh * 0.9)), STEEL, 4, a, 0.4)


def keys(c, x, y, s, t, a=1.0, rot=0.0):
    """a ring with two keys"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    stroke(c, circle(0, 0, 18), KEYC, 4, a, 0.8)
    for ang, L_ in ((60, 70), (110, 56)):
        c.save(); c.rotate(ang)
        stroke(c, circle(30, 0, 12), KEYC, 4, a, 0.8)
        p = skia.Path(); p.moveTo(42, 0); p.lineTo(42 + L_, 0); p.lineTo(42 + L_, 8); p.lineTo(42 + L_ - 10, 8); p.lineTo(42 + L_ - 14, 4)
        stroke(c, p, KEYC, 4, a, 0.8)
        c.restore()
    c.restore()


def sc_hook(c, t):
    room(c, t)
    mri(c, W / 2, 1080, 1.0, t)
    glow_blob(c, W / 2, 1080, 600, MAG, 0.15 + 0.05 * math.sin(t * 3))
    text(c, "UP TO 60,000 × EARTH'S FIELD", W / 2, 560, 58, MAG, 1.0)
    on = 0.6 + 0.4 * math.sin(t * 4)
    fill(c, circle(W / 2 - 150, 1650, 16), (110, 255, 140), on)
    text(c, "ALWAYS ON", W / 2 + 40, 1650, 52, (110, 255, 140), 1.0)
    cap(c, "NEVER SWITCHED OFF", t, -1.0, S[1] - 0.06, 320, 92, WHITE)


def pull_graph(c, k, a=1.0):
    """pull vs distance: almost nothing far away, then a wall near the bore"""
    x0, x1, y0, y1 = 120, 960, 820, 520
    stroke(c, line((x0, y0), (x1, y0)), DIM, 3, a, 0.3); stroke(c, line((x0, y0), (x0, y1)), DIM, 3, a, 0.3)
    p = skia.Path(); n = 40
    for i in range(n + 1):
        u = i / n; yy = y0 - (y0 - y1) * (u ** 6)
        (p.moveTo if i == 0 else p.lineTo)(x0 + (x1 - x0) * u, yy)
    stroke(c, p, MAG, 6, a, 1.1, trim=(0, k))
    text(c, "PULL", x0 + 60, y1 - 10, 36, MAG, a, wt_="ExtraBold")
    text(c, "CLOSER →", x1 - 90, y0 + 40, 36, DIM, a, wt_="ExtraBold")


def sc_walk(c, t):
    room(c, t)
    mri(c, 900, 1290, 0.62, t)
    k = seg(t, S[1], S[2] - 0.1)
    wx = lerp(120, 520, k)
    tr = 6 * seg(t, T_CLOSER - 0.4, S[2])
    hand = (wx + 90, G - 230)
    watt(c, wx, G, 0.95, t, walk=t * 7, look=1.0, arm=hand)
    keys(c, hand[0] + 30 + math.sin(t * 50) * tr, hand[1] + 10, 0.8, t, 1.0, 20 + 15 * seg(t, T_CLOSER - 0.4, S[2]))
    pull_graph(c, seg(t, T_PULL - 0.2, T_CLOSER + 0.4), seg(t, T_PULL - 0.3, T_PULL))
    cap(c, "WALK IN WITH KEYS", t, S[1], S[2] - 0.06, 320, 92, KEYC)


def sc_fly(c, t):
    room(c, t)
    with cam(c, 1.0, W / 2, H / 2, punch(t, T_FLY + 0.35, 16), t):
        mri(c, 860, 1180, 0.85, t)
        hand = (440, G - 230)
        watt(c, 350, G, 0.95, t, look=1.0, arm=hand, fear=seg(t, T_TEAR, T_TEAR + 0.2))
        k = ein(seg(t, T_TEAR, T_FLY + 0.35))
        kx, ky = lerp(hand[0] + 30, 860, k), lerp(hand[1] + 10, 1031, k)
        if k > 0.02:
            stroke(c, line((lerp(hand[0] + 30, 860, max(0, k - 0.25)), lerp(hand[1] + 10, 1031, max(0, k - 0.25))), (kx, ky)), KEYC, 8, 0.6, 1.2)
        keys(c, kx, ky, 0.8, t, 1.0, 20 + 700 * k)
        sparks(c, 860, 1031, t, T_FLY + 0.35, 14, KEYC, 200, 3)
    text(c, "IT HITS LIKE A THROW", W / 2, 1640, 48, KEYC, seg(t, T_FLY + 0.4, T_FLY + 0.7)) if False else None
    cap(c, "RIPPED FROM YOUR HAND", t, S[2], S[3] - 0.06, 320, 84, WHITE)


def tank(c, x, y, s, a=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-34, -150, 34, 150), 34, 34); p = skia.Path(); p.addRRect(r)
    fill(c, p, TANK, 0.2 * a); stroke(c, p, TANK, 4 / s, a, 0.8)
    stroke(c, poly((-12, -150), (12, -150), (12, -180), (-12, -180)), STEEL, 4 / s, a, 0.6)
    stroke(c, line((12, -168), (32, -168)), STEEL, 4 / s, a, 0.6)
    c.restore()


def chair(c, x, y, s, a=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    seat = poly((-60, 0), (60, 0), (60, 18), (-60, 18)); back_ = poly((30, -140), (60, -140), (60, 0), (30, 0))
    for q in (seat, back_): fill(c, q, STEEL, 0.15 * a); stroke(c, q, STEEL, 4 / s, a, 0.7)
    stroke(c, line((0, 18), (0, 90)), STEEL, 5 / s, a, 0.6)
    for d in (-55, 0, 55):
        stroke(c, line((0, 90), (d, 120)), STEEL, 4 / s, a, 0.5); stroke(c, circle(d, 126, 8), STEEL, 3 / s, a, 0.4)
    c.restore()


def sc_objects(c, t):
    room(c, t)
    with cam(c, 1.0, W / 2, H / 2, punch(t, T_CHAIR + 0.9, 12), t):
        mri(c, 800, 1160, 0.8, t)
        k1 = ein(seg(t, T_OXY + 0.2, T_CHAIR + 0.2))
        tank(c, lerp(180, 760, k1), lerp(1380, 1046, k1), 0.9, 1.0, lerp(0, 75, k1))
        k2 = ein(seg(t, T_CHAIR, S[4] - 0.2))
        chair(c, lerp(200, 760, k2), lerp(1600, 1046, k2), 0.8, seg(t, T_CHAIR - 0.4, T_CHAIR - 0.1), lerp(0, -40, k2))
    text(c, "OXYGEN TANK", 260, 1700, 40, TANK, seg(t, T_OXY, T_OXY + 0.3) * (1 - seg(t, T_CHAIR, T_CHAIR + 0.3)), wt_="ExtraBold")
    text(c, "CHAIRS", 260, 1760, 40, STEEL, seg(t, T_CHAIR, T_CHAIR + 0.3), wt_="ExtraBold")
    text(c, "REAL HOSPITAL ACCIDENTS", W / 2, 560, 48, MAG, seg(t, S[3] + 0.2, S[3] + 0.5), wt_="ExtraBold")
    cap(c, "BIGGER THINGS TOO", t, S[3], S[4] - 0.06, 320, 92, WHITE)


def sc_super(c, t):
    stage(c, t, ground=False)
    cx, cy = W / 2, 1000
    for k in range(12):                                                   # coil windings (cutaway)
        o = skia.Path(); o.addOval(skia.Rect.MakeLTRB(cx - 330 + k * 4, cy - 330 + k * 4, cx + 330 - k * 4, cy + 330 - k * 4))
        stroke(c, o, (255, 150, 90), 3, 0.25 + 0.05 * k, 0.4)
    stroke(c, circle(cx, cy, 380), CYAN, 8, 1, 1.0)
    fill(c, circle(cx, cy, 200), (8, 10, 24), 1.0); stroke(c, circle(cx, cy, 200), MAG, 6, 1, 1.2)
    ph = (t * 0.6) % 1.0                                                  # current running round the loop forever
    for j in range(6):
        ang = (ph + j / 6) * 2 * math.pi
        fill(c, circle(cx + math.cos(ang) * 290, cy + math.sin(ang) * 290, 12), GOLD, 1.0)
    text(c, "LIQUID HELIUM, −269 °C", W / 2, 1480, 50, CYAN, seg(t, T_SUPER, T_SUPER + 0.3))
    text(c, "CURRENT FLOWS WITH NO RESISTANCE", W / 2, 1560, 40, GOLD, seg(t, T_SUPER + 0.3, T_SUPER + 0.6), wt_="ExtraBold")
    text(c, "OFF AND ON AGAIN: SLOW AND COSTLY", W / 2, 1660, 44, WHITE, seg(t, T_SLOW, T_SLOW + 0.3), wt_="ExtraBold")
    cap(c, "WHY IT STAYS ON", t, S[4], S[5] - 0.06, 320, 100, MAG)


def sc_safe(c, t):
    room(c, t)
    tray = poly((90, 1290), (390, 1290), (370, 1330), (110, 1330))
    stroke(c, line((240, 1330), (240, G)), STEEL, 4, 1, 0.4)
    fill(c, tray, STEEL, 0.2); stroke(c, tray, STEEL, 4, 1, 0.6)
    a = seg(t, T_LEAVE - 0.1, T_LEAVE + 0.3)
    keys(c, 170, 1270, 0.55, t, a, 10)
    ph = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(240, 1230, 280, 1288), 8, 8); pp = skia.Path(); pp.addRRect(ph)
    stroke(c, pp, CYAN, 3, a, 0.5)
    for i in range(3): stroke(c, circle(320 + i * 22, 1278, 9), GOLD, 3, a, 0.4)
    door = poly((470, G), (470, 860), (720, 860), (720, G))
    stroke(c, door, MAG, 6, 1, 1.0)
    text(c, "MAGNET ROOM", 595, 820, 36, MAG, 1.0, wt_="ExtraBold")
    k = seg(t, T_LEAVE + 0.2, T_SAFE)
    watt(c, lerp(380, 600, k), G, 0.95, t, walk=t * 6 if 0 < k < 1 else 0, look=1.0)
    if t >= T_CHECK:
        text(c, "METAL CHECK FIRST", W / 2, 560, 56, WHITE, seg(t, T_CHECK, T_CHECK + 0.3))
    if t >= T_SAFE - 0.1:
        N.check(c, 900, 1000, 90, seg(t, T_SAFE - 0.1, T_SAFE + 0.3), 1.0)
        text(c, "VERY SAFE", 900, 1160, 56, (110, 255, 140), seg(t, T_SAFE, T_SAFE + 0.3))
    cap(c, "METAL STAYS OUTSIDE", t, S[5], S[6] - 0.06, 320, 88, WHITE)


def sc_follow(c, t):
    room(c, t)
    mri(c, W / 2, 1080, 1.0, t)
    cap(c, "LEAVE THE KEYS OUTSIDE", t, S[6], END, 320, 80, KEYC)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_walk), (S[2] - 0.04, sc_fly), (S[3] - 0.04, sc_objects),
          (S[4] - 0.04, sc_super), (S[5] - 0.04, sc_safe), (S[6] - 0.04, sc_follow)]


def cues():
    return sorted([(0.02, "open"), (T_60, "ding"), (S[1] - 0.04, "cut"), (T_CLOSER, "ask"), (S[2] - 0.04, "cut"),
                   (T_FLY + 0.35, "drop"), (S[3] - 0.04, "cut"), (T_CHAIR + 0.9, "drop"), (S[4] - 0.04, "cut"),
                   (T_SUPER, "ding2"), (S[5] - 0.04, "cut"), (T_SAFE, "land"), (S[6] - 0.04, "follow")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Em"), (S[1], S[2], "Am"), (S[2], S[3], "Dm"), (S[3], S[4], "Em"), (S[4], S[5], "F"), (S[5], S[6], "C"), (S[6], END + 1, "G")],
    riser=(T_TEAR - 0.4, T_FLY + 0.35), hush=(T_FLY + 0.3, T_FLY + 0.9),
    sheet=[0.0, T_60 + 0.6, T_NEVER + 0.5, T_PULL + 0.5, T_CLOSER + 0.5, T_TEAR + 0.4, T_FLY + 0.5, T_OXY + 0.8, T_CHAIR + 1.0,
           T_SUPER + 0.6, T_SLOW + 0.5, T_CHECK + 0.4, T_SAFE + 0.4, S[6] + 0.8])
