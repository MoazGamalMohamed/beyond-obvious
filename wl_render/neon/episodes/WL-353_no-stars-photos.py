# -*- coding: utf-8 -*-
"""WL-353 "Why Are There No Stars in Moon Landing Photos?" -- Apr 4 2027, A slot. Neon kit episode.

Spine: hook (no stars, because each shot lasted ~1/250 s) -> astronauts stood in full sunlight -> fast shutter to keep
bright ground and white suits from blowing out -> stars need whole seconds -> try it with a phone over a lit street ->
missing stars = correct exposure, not fakery (no mocking of anyone).
Slate said "a billion times brighter": DROPPED. The exposure gap is what matters and is checkable: daylight 1/250 s at
f/8-f/11 vs several seconds at a wide aperture for stars, a factor of ~10^4-10^5, not 10^9.
"""
SPEC = {
    "id": "WL-353", "slug": "no-stars-photos",
    "title": "Why Are There No Stars in Moon Landing Photos? 📷",
    "lines": ["Not one star shows up in the Moon landing photos, because each shot lasted about one two-hundred-fiftieth of a second.",
              "The astronauts were standing on ground lit by full, harsh sunlight.",
              "To keep that bright ground and those white suits from turning into glare, the shutter snapped shut fast.",
              "Stars are far fainter. A camera needs whole seconds of light to catch them.",
              "Try it tonight. Photograph a lit street with your phone, and the stars vanish too.",
              "Missing stars aren't a sign of a fake. They're a sign of a correct exposure.",
              "Follow for a new what if, every day."],
    "gaps": [0.32, 0.30, 0.32, 0.32, 0.32, 0.32],
    "speed": 1.04,
    "say": {0: "Not one star shows up in the Moon landing photos, because each shot lasted about one, two hundred fiftieth of a second."},
    "sources": ['Apollo surface photography: Hasselblad 70 mm cameras, daylight exposures typically 1/250 s at f/5.6-f/11 (NASA Apollo Lunar Surface Journal, photo index notes)',
                'Lunar day: surface in full unfiltered sunlight during every Apollo EVA',
                'Stars need exposures of seconds at wide apertures; with exposure set for sunlit ground and suits they are far below the film threshold (exposure ratio ~1e4-1e5)',
                'Same effect on Earth: any exposure set for lit foreground (streetlights) loses the stars'],
    "next_tease": "WHAT IF A ROGUE PLANET VISITED US?",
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


T_STAR = CW("star", 0.0, 0.7)
T_250 = CW("-250", S[0], S[0] + 5.5) if any(w[0].startswith("-250") for w in WORDS) else CW("two", S[0], S[0] + 5.6)
T_SUN = CW("sunlight", S[1], S[1] + 3.0)
T_HARSH = CW("harsh", S[1], S[1] + 2.8)
T_SUITS = CW("suits", S[2], S[2] + 2.0)
T_GLARE = CW("glare", S[2], S[2] + 3.1)
T_SNAP = CW("snapped", S[2], S[2] + 4.4)
T_FAINT = CW("fainter", S[3], S[3] + 0.8)
T_SECS = CW("seconds", S[3], S[3] + 2.9)
T_STREET = CW("street", S[4], S[4] + 2.1)
T_VANISH = CW("vanish", S[4], S[4] + 3.7)
T_FAKE = CW("fake", S[5], S[5] + 1.6)
T_CORRECT = CW("correct", S[5], S[5] + 3.4)

GROUND = (200, 200, 205)
VISOR = (255, 190, 80)
HUD = (120, 255, 160)


def astronaut(c, x, y, s, t, a=1.0):
    """spacesuit, 3/4 front, boots at (x, y): helmet + gold visor, backpack, chest pack, bulky limbs"""
    c.save(); c.translate(x, y); c.scale(s, s)
    sw = math.sin(t * 2) * 3
    bp = skia.Path(); bp.addRoundRect(skia.Rect.MakeLTRB(-95, -330, 70, -150), 18, 18)
    fill(c, bp, (150, 150, 160), a); stroke(c, bp, WHITE, 4, a, 0.4)
    torso = skia.Path(); torso.addRoundRect(skia.Rect.MakeLTRB(-75, -320, 75, -140), 40, 40)
    fill(c, torso, (235, 235, 240), a); stroke(c, torso, WHITE, 4, a, 0.6)
    for sx in (-1, 1):
        arm = line((sx * 70, -300), (sx * 110, -230 + sw * sx), (sx * 100, -160))
        stroke(c, arm, (235, 235, 240), 40, a, 0.3)
        fill(c, circle(sx * 100, -150, 22), (200, 200, 210), a)
        leg = line((sx * 35, -150), (sx * 45, -70), (sx * 42, -24))
        stroke(c, leg, (235, 235, 240), 48, a, 0.3)
        boot = skia.Path(); boot.addRoundRect(skia.Rect.MakeLTRB(sx * 42 - 34, -30, sx * 42 + 34, 0), 10, 10)
        fill(c, boot, (170, 170, 180), a)
    cp = skia.Path(); cp.addRoundRect(skia.Rect.MakeLTRB(-50, -270, 50, -210), 8, 8); fill(c, cp, (170, 170, 185), a)
    for i in range(3): fill(c, circle(-28 + i * 28, -240, 7), (255, 120, 90) if i == 0 else CYAN, a)
    fill(c, circle(0, -380, 70), (235, 235, 240), a); stroke(c, circle(0, -380, 70), WHITE, 4, a, 0.6)
    vis = skia.Path(); vis.addOval(skia.Rect.MakeLTRB(-52, -425, 52, -345))
    sh = skia.GradientShader.MakeLinear([(-52, -425), (52, -345)], [col(VISOR, a), col((150, 90, 30), a)])
    c.drawPath(vis, skia.Paint(AntiAlias=True, Shader=sh))
    fill(c, circle(-20, -400, 12), WHITE, 0.6 * a)
    c.restore()


def photo_frame(c, x0, y0, x1, y1, t, a=1.0, hud=True, speed="1/250 s"):
    """the photo: a black sky with NO stars over bright ground, viewfinder corners + exposure readout"""
    r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
    c.drawRect(r, skia.Paint(Color=col((0, 0, 0), a)))
    if hud:
        L_ = 60
        for (cx, cy, dx, dy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
            stroke(c, line((cx + dx * L_, cy), (cx, cy), (cx, cy + dy * L_)), HUD, 6, a, 0.6)
        text(c, speed, x0 + 140, y1 + 52, 44, HUD, a, wt_="ExtraBold")
        text(c, "f/8", x1 - 90, y1 + 52, 44, HUD, a, wt_="ExtraBold")
        fill(c, circle(x0 + 40, y0 + 40, 10), RED, a * (0.5 + 0.5 * (math.sin(t * 6) > 0)))


def moonscape(c, x0, x1, gy, yb, a=1.0, bright=1.0):
    p = skia.Path(); p.moveTo(x0, gy)
    for i in range(1, 21):
        x = x0 + (x1 - x0) * i / 20
        p.lineTo(x, gy + 14 * math.sin(i * 1.3) + 8 * math.cos(i * 2.9))
    p.lineTo(x1, yb); p.lineTo(x0, yb); p.close()
    fill(c, p, tuple(int(v * bright) for v in GROUND), a)
    for x, dy, r in ((x0 + 120, 90, 40), (x0 + 400, 160, 60), (x1 - 160, 110, 34)):
        o = skia.Path(); o.addOval(skia.Rect.MakeLTRB(x - r, gy + dy - r * 0.3, x + r, gy + dy + r * 0.3))
        fill(c, o, (150, 150, 158), a)


def hookcap(c, t, l1, l2, t1, c2=HUD, px=84):
    a = 1 - seg(t, t1, t1 + 0.16)
    text(c, l1, W / 2, 300, px, WHITE, a)
    text(c, l2, W / 2, 404, px, c2, a)


def sc_hook(c, t):
    stage(c, t, ground=False)
    x0, y0, x1, y1 = 90, 520, 990, 1520
    photo_frame(c, x0, y0, x1, y1, t, 1.0, hud=t >= T_250 - 0.3)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, y0, x1, y1))
    moonscape(c, x0, x1, 1220, y1)
    astronaut(c, 560, 1330, 1.1, t)
    c.restore()
    if t >= T_STAR:                                         # search marks over the empty sky
        k = seg(t, T_STAR, T_STAR + 0.4)
        for (sx, sy) in ((250, 650), (820, 700), (480, 600)):
            stroke(c, circle(sx, sy, 34), RED, 4, k * (1 - seg(t, T_250 - 0.5, T_250)), 0.6, dash=[10, 8])
    if t >= T_250 - 0.2:
        b = seg(t, T_250 - 0.2, T_250 + 0.2)
        text(c, "1/250 OF A SECOND", W / 2, 1680, 66, HUD, b, 0.8 + 0.2 * back(b))
    hookcap(c, t, "NO STARS IN", "MOON LANDING PHOTOS?", S[1] - 0.1, HUD, 80)


def sc_sun(c, t):
    stage(c, t, ground=False)
    c.drawRect(skia.Rect.MakeLTRB(0, 480, W, H), skia.Paint(Color=col((0, 0, 0), 1.0)))
    moonscape(c, -20, W + 20, 1300, H + 20, 1.0, 1.0)
    k = seg(t, S[1], T_SUN + 0.3)
    sx, sy = 120, 620
    glow_blob(c, sx, sy, 420, (255, 250, 220), 0.6 * (0.4 + 0.6 * k)); fill(c, circle(sx, sy, 70), WHITE, 1.0)
    for i in range(7):
        ang = math.radians(10 + i * 9)
        stroke(c, line((sx, sy), (sx + math.cos(ang) * 1300, sy + math.sin(ang) * 1300)), (255, 250, 220), 4, 0.35 * k, 0.6)
    astronaut(c, 700, 1420, 1.0, t)
    if t >= T_HARSH - 0.2:
        text(c, "FULL, HARSH SUNLIGHT", 620, 600, 56, GOLD, seg(t, T_HARSH - 0.2, T_HARSH + 0.1))
    cap(c, "BLINDING DAYLIGHT", t, S[1], S[2] - 0.08, 320, 86, WHITE)


def iris(c, x, y, r, open_, a=1.0):
    """camera aperture: 8 blades; open_ 0 = shut, 1 = open"""
    fill(c, circle(x, y, r + 30), (30, 34, 44), a); stroke(c, circle(x, y, r + 30), WHITE, 5, a, 0.4)
    c.save(); c.clipPath(circle(x, y, r), skia.ClipOp.kIntersect, True)
    fill(c, circle(x, y, r), (240, 240, 250), a * 0.9)
    ro = r * open_
    for i in range(8):
        ang = 2 * math.pi * i / 8
        p = skia.Path()
        cx_, cy_ = x + math.cos(ang) * ro, y + math.sin(ang) * ro
        nx, ny = math.cos(ang + math.pi / 2), math.sin(ang + math.pi / 2)
        p.moveTo(cx_ + nx * r * 1.4, cy_ + ny * r * 1.4); p.lineTo(cx_ - nx * r * 0.2, cy_ - ny * r * 0.2)
        p.lineTo(cx_ + math.cos(ang) * r * 2 - nx * r * 0.2, cy_ + math.sin(ang) * r * 2 - ny * r * 0.2)
        p.lineTo(cx_ + math.cos(ang) * r * 2 + nx * r * 1.4, cy_ + math.sin(ang) * r * 2 + ny * r * 1.4); p.close()
        fill(c, p, (50, 56, 72), a); stroke(c, p, DIM, 3, a, 0.0, core=False)
    c.restore()


def sc_shutter(c, t):
    stage(c, t, ground=False)
    # NEW: the shutter itself: blades snap open and shut on "snapped"
    k = seg(t, T_SNAP, T_SNAP + 0.25)
    op = 0.0 if t < T_SNAP else math.sin(math.pi * k)
    iris(c, W / 2, 960, 300, max(0.0, op), 1.0)
    if t >= T_SUITS - 0.2:
        b = seg(t, T_SUITS - 0.2, T_SUITS + 0.2)
        text(c, "BRIGHT GROUND", 300, 1440, 44, GROUND, b, wt_="ExtraBold")
        text(c, "WHITE SUITS", 780, 1440, 44, GROUND, b, wt_="ExtraBold")
    if t >= T_GLARE - 0.2:
        text(c, "= TOO MUCH LIGHT", W / 2, 1530, 52, GOLD, seg(t, T_GLARE - 0.2, T_GLARE + 0.1))
    if t >= T_SNAP:
        b = seg(t, T_SNAP, T_SNAP + 0.2)
        text(c, "SNAP! 1/250 s", W / 2, 1660, 84, HUD, b, 0.8 + 0.2 * back(b))
    cap(c, "SHORT EXPOSURE", t, S[2], S[3] - 0.08, 320, 92, WHITE)


def bucket(c, x, y, w, h, lvl, colr, a=1.0):
    p = poly((x - w / 2, y - h), (x - w / 2 * 0.8, y), (x + w / 2 * 0.8, y), (x + w / 2, y - h))
    if lvl > 0:
        yy = y - h * clamp(lvl)
        ww = lerp(w / 2 * 0.8, w / 2, clamp(lvl))
        fill(c, poly((x - w / 2 * 0.8, y), (x + w / 2 * 0.8, y), (x + ww, yy), (x - ww, yy)), colr, 0.7 * a)
    stroke(c, poly((x - w / 2, y - h), (x - w / 2 * 0.8, y), (x + w / 2 * 0.8, y), (x + w / 2, y - h), close=False), WHITE, 6, a, 0.6)
    stroke(c, line((x - w / 2 - 10, y - h * 0.8), (x + w / 2 + 10, y - h * 0.8)), HUD, 3, a, 0.3, dash=[10, 8])


def sc_faint(c, t):
    stage(c, t, ground=False)
    a = seg(t, S[3], S[3] + 0.25)
    bucket(c, 300, 1300, 300, 420, 0.95, GROUND, a)
    text(c, "SUNLIT GROUND", 300, 1380, 42, GROUND, a, wt_="ExtraBold")
    text(c, "FULL IN 1/250 s", 300, 830, 42, HUD, a, wt_="ExtraBold")
    sl = 0.03 if t < T_SECS else lerp(0.03, 0.85, eout(seg(t, T_SECS, S[4] - 0.2)))
    bucket(c, 780, 1300, 300, 420, sl, (180, 200, 255), a)
    text(c, "STARLIGHT", 780, 1380, 42, (180, 200, 255), a, wt_="ExtraBold")
    for i in range(6):
        k = ((t * 0.6 + i / 6) % 1.0)
        fill(c, circle(780 + math.sin(i * 5) * 60, lerp(560, 1240, k), 5), (220, 230, 255), 0.8 * a)
    if t >= T_FAINT:
        text(c, "A FEW DROPS", 780, 830, 42, (180, 200, 255), seg(t, T_FAINT, T_FAINT + 0.3), wt_="ExtraBold")
    if t >= T_SECS - 0.2:
        b = seg(t, T_SECS - 0.2, T_SECS + 0.1)
        text(c, "NEEDS SECONDS", W / 2, 1560, 84, (180, 200, 255), b, 0.8 + 0.2 * back(b))
    cap(c, "STARS ARE FAINT", t, S[3], S[4] - 0.08, 320, 92, WHITE)


def phone(c, x, y, w, h, t, a=1.0):
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - w / 2, y - h / 2, x + w / 2, y + h / 2), 50, 50)
    fill(c, p, (12, 14, 20), a); stroke(c, p, WHITE, 7, a, 0.6)
    scr = skia.Rect.MakeLTRB(x - w / 2 + 26, y - h / 2 + 60, x + w / 2 - 26, y + h / 2 - 60)
    c.save(); c.clipRect(scr)
    c.drawRect(scr, skia.Paint(Color=col((0, 0, 0), a)))
    gy = y + h * 0.18
    fill(c, poly((scr.left(), gy), (scr.right(), gy), (scr.right(), scr.bottom()), (scr.left(), scr.bottom())), (50, 50, 60), a)
    for i, lx in enumerate((x - w * 0.3, x + w * 0.05, x + w * 0.32)):           # street lamps
        stroke(c, line((lx, gy), (lx, gy - 170)), (140, 140, 150), 6, a, 0.2)
        glow_blob(c, lx, gy - 170, 110, (255, 200, 120), 0.7 * a); fill(c, circle(lx, gy - 170, 14), WHITE, a)
        glow_blob(c, lx, gy + 40, 140, (255, 200, 120), 0.25 * a)
    c.restore()
    fill(c, circle(x, y - h / 2 + 32, 8), (60, 60, 70), a)


def sc_phone(c, t):
    stage(c, t, ground=False)                       # the real sky (stars) behind the phone
    b = seg(t, S[4], S[4] + 0.3)
    c.save(); c.translate(0, 60 * (1 - eout(b)))
    phone(c, W / 2, 1100, 440, 820, t, b)
    c.restore()
    if t >= T_VANISH - 0.2:
        k = seg(t, T_VANISH - 0.2, T_VANISH + 0.2)
        text(c, "STARS ABOVE: YES", W / 2, 560, 48, (180, 200, 255), k, wt_="ExtraBold")
        text(c, "STARS IN THE PHOTO: NONE", W / 2, 1620, 52, HUD, k)
    cap(c, "TRY IT TONIGHT", t, S[4], S[5] - 0.08, 320, 96, WHITE)


def sc_correct(c, t):
    stage(c, t, ground=False)
    x0, y0, x1, y1 = 140, 560, 940, 1260
    photo_frame(c, x0, y0, x1, y1, t, 1.0, hud=True)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, y0, x1, y1))
    moonscape(c, x0, x1, 1030, y1)
    astronaut(c, 540, 1180, 0.85, t)
    c.restore()
    if t >= T_FAKE - 0.2:
        b = seg(t, T_FAKE - 0.2, T_FAKE + 0.1) * (1 - seg(t, T_CORRECT - 0.3, T_CORRECT))
        text(c, "FAKE?", W / 2, 1420, 90, RED, b)
    if t >= T_CORRECT - 0.2:
        k = seg(t, T_CORRECT - 0.2, T_CORRECT + 0.3)
        chk = line((420, 1430), (500, 1510), (660, 1340))
        stroke(c, chk, HUD, 16, 1.0, 1.0, trim=(0, max(0.004, eout(k))))
        text(c, "CORRECT EXPOSURE", W / 2, 1640, 76, HUD, seg(t, T_CORRECT, T_CORRECT + 0.3))
    cap(c, "NOT A FAKE", t, S[5], S[6] - 0.02, 320, 100, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_sun), (S[2] - 0.04, sc_shutter), (S[3] - 0.04, sc_faint), (S[4] - 0.04, sc_phone),
          (S[5] - 0.04, sc_correct)]


def cues():
    return sorted([(0.02, "open"), (T_250, "ding"), (S[1] - 0.04, "cut"), (T_HARSH, "pick"), (S[2] - 0.04, "cut"),
                   (T_SNAP, "drop"), (S[3] - 0.04, "cut"), (T_SECS, "ding"), (S[4] - 0.04, "cut"), (T_VANISH, "ding2"),
                   (S[5] - 0.04, "cut"), (T_CORRECT, "land"), (S[6], "follow")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "C"), (S[1], S[2], "G"), (S[2], S[3], "Am"), (S[3], S[4], "F"), (S[4], S[5], "C"), (S[5], END + 1, "G")],
    riser=(T_CORRECT - 0.8, T_CORRECT + 0.1), hush=(T_FAINT - 0.1, T_FAINT + 0.4),
    sheet=[0.0, T_STAR + 1.0, T_250 + 0.6, T_HARSH + 0.4, T_GLARE + 0.3, T_SNAP + 0.12, T_SNAP + 0.5, T_FAINT + 0.4, T_SECS + 0.9,
           T_STREET + 0.3, T_VANISH + 0.5, T_FAKE + 0.3, T_CORRECT + 0.6])
