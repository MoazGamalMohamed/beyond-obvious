# -*- coding: utf-8 -*-
"""April 2027 set pieces for the «حصل فعلاً» line (FS-T108 .. FS-T137).

Each story gets at least one NEW scene that acts out its key moment, parameterised so one set piece can
carry several beats (the pattern of st_t107's `mountain_carve`). Same look as the rest of the line:
atmospheric sky, lit silhouettes (S.silo), god-rays, haze, no on-screen words except the captions.
Import after story_scenes so the library scenes are registered too."""
import math

import numpy as np
import skia

import story_engine as E
import story_scenes  # noqa: F401  (library scenes)
from story_engine import S, W, H, CX, CY, GOLD, AMBER, PAPER, INK, CYANW, col, seg, eout, smooth, lerp, lerp3, clamp
from story_scenes import _actor, RIMS

WHITE = (255, 255, 255)
RED = (235, 90, 70)
COLD = (150, 200, 235)


# ---------------------------------------------------------------- small drawing helpers
def _fill(c, pts, color, a=1.0, blur=0, add=False):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    p.close()
    pt = skia.Paint(AntiAlias=True, Color=col(color, a))
    if blur:
        pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if add:
        pt.setBlendMode(skia.BlendMode.kPlus)
    c.drawPath(p, pt)


def _ln(c, x0, y0, x1, y1, color, w, a=1.0, blur=0, add=False, cap=True):
    pt = skia.Paint(AntiAlias=True, Color=col(color, a), Style=skia.Paint.kStroke_Style, StrokeWidth=w)
    if cap:
        pt.setStrokeCap(skia.Paint.kRound_Cap)
    if blur:
        pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if add:
        pt.setBlendMode(skia.BlendMode.kPlus)
    c.drawLine(x0, y0, x1, y1, pt)


def _wpaint(a=1.0):
    return skia.Paint(AntiAlias=True, Color=col(WHITE, a))


def _rim(name, default=AMBER):
    return RIMS.get(name, name) if isinstance(name, str) else (name or default)


def _hills(c, base, amp, freq, color, a=1.0, seed=0.0):
    p = skia.Path(); p.moveTo(-40, H)
    for x in range(-40, W + 60, 24):
        p.lineTo(x, base + amp * math.sin(x * freq + seed) + amp * 0.35 * math.sin(x * freq * 2.7 + seed * 2))
    p.lineTo(W + 40, H); p.close()
    c.drawPath(p, skia.Paint(AntiAlias=True, Color=col(color, a)))


def _streaks(c, t, n, color, a, x0=0, x1=W, y0=0, y1=H, dx=-1.0, dy=0.15, ln=140, speed=1800, w=3, seed=3):
    """Fast motion streaks (wind / rain / speed)."""
    r = np.random.RandomState(seed)
    for i in range(n):
        x = x0 + (r.uniform(0, 1) * (x1 - x0) + dx * speed * t) % (x1 - x0)
        y = y0 + (r.uniform(0, 1) * (y1 - y0) + dy * speed * t) % (y1 - y0)
        _ln(c, x, y, x - dx * ln, y - dy * ln, color, w, a * r.uniform(0.4, 1.0), add=True)


def _dog(cc, x, y, s, sit=1.0, head=0.0):
    """Akita-like dog, drawn WHITE (for silo). (x, y) = paws on the ground, facing right. sit 1 = sitting."""
    bp = _wpaint()
    if sit > 0.5:
        cc.drawOval(skia.Rect.MakeLTRB(x - 60 * s, y - 150 * s, x + 40 * s, y - 10 * s), bp)        # haunch + chest
        cc.drawOval(skia.Rect.MakeLTRB(x - 10 * s, y - 210 * s, x + 60 * s, y - 120 * s), bp)       # chest up
        for fx in (22, 44):
            cc.drawRect(skia.Rect.MakeLTRB(x + fx * s, y - 120 * s, x + (fx + 14) * s, y), bp)       # front legs
        hx, hy = x + 50 * s, y - 230 * s - 6 * s * head
    else:
        cc.drawOval(skia.Rect.MakeLTRB(x - 110 * s, y - 130 * s, x + 70 * s, y - 50 * s), bp)
        for fx in (-90, -60, 30, 54):
            cc.drawRect(skia.Rect.MakeLTRB(x + fx * s, y - 70 * s, x + (fx + 14) * s, y), bp)
        hx, hy = x + 82 * s, y - 150 * s
    cc.drawOval(skia.Rect.MakeLTRB(hx - 36 * s, hy - 32 * s, hx + 36 * s, hy + 30 * s), bp)          # head
    snout = skia.Path(); snout.moveTo(hx + 20 * s, hy - 8 * s); snout.lineTo(hx + 70 * s, hy + 6 * s)
    snout.lineTo(hx + 20 * s, hy + 24 * s); snout.close(); cc.drawPath(snout, bp)
    for ex in (-22, 8):                                                                                # pointed ears
        ear = skia.Path(); ear.moveTo(hx + ex * s, hy - 20 * s); ear.lineTo(hx + (ex + 8) * s, hy - 62 * s)
        ear.lineTo(hx + (ex + 24) * s, hy - 22 * s); ear.close(); cc.drawPath(ear, bp)
    tail = skia.Path(); tx, ty = (x - 60 * s, y - 120 * s) if sit > 0.5 else (x - 110 * s, y - 120 * s)
    tail.addCircle(tx, ty, 26 * s); cc.drawPath(tail, bp)                                              # curled tail


def _seated(cc, x, y, s, lean=0.0, arm=(None, None)):
    """Head-and-shoulders of a seated person seen from behind (WHITE)."""
    bp = _wpaint()
    cc.save(); cc.translate(x, y); cc.rotate(lean)
    cc.drawOval(skia.Rect.MakeLTRB(-48 * s, -150 * s, 48 * s, -54 * s), bp)
    body = skia.Path(); body.moveTo(-96 * s, 80 * s); body.quadTo(-100 * s, -50 * s, 0, -54 * s)
    body.quadTo(100 * s, -50 * s, 96 * s, 80 * s); body.close(); cc.drawPath(body, bp)
    cc.restore()
    pt = skia.Paint(AntiAlias=True, Color=col(WHITE), Style=skia.Paint.kStroke_Style, StrokeWidth=30 * s,
                    StrokeCap=skia.Paint.kRound_Cap)
    for i, h in enumerate(arm):
        if h:
            sx = x + (-80 if i == 0 else 80) * s
            cc.drawLine(sx, y - 20 * s, h[0], h[1], pt)


# ================================================================ T108 British Airways 5390
def _sky_fast(c, t, sky="DUSK", speed=520, ccol=(190, 186, 200), a=0.5):
    E.stage(c, sky, t=t)
    S.clouds_layer(c, t * speed / 60.0, 0, ccol, a * 0.6, [(1200, 1.2, 60, 5, 2), (1500, 1.6, 90, 4, 5), (1750, 2.0, 130, 4, 9)])


@E.scene("cockpit")
def cockpit(c, t, u, p):
    """Inside the cockpit, looking forward through two windscreen panes at the sky rushing past.
    `blown` in [0,1] tears the LEFT pane out (flash, shards, wind streaks); `out` in [0,1] pulls the captain
    from the left seat up and out through the hole (his legs stay inside); `hold` draws the steward gripping
    the legs; `copilot` draws the first officer flying on the right; `alarm` pulses red warning light."""
    blown = p.get("blown", 0.0); out = p.get("out", 0.0); hold = p.get("hold", 0.0)
    _sky_fast(c, t, p.get("sky", "DUSK"))
    L = [(150, 520), (520, 470), (520, 900), (190, 960)]                 # left pane (captain side)
    R = [(560, 470), (930, 520), (890, 960), (560, 900)]
    if out > 0.01:                                                       # captain going up and out of the left pane
        ey = lerp(1120, 900, smooth(out))
        def capo(cc):
            S.rig.figure(cc, (335, ey), s=1.5, t=u * 3, facing=1, lean=-14, glow=False, head_tilt=-35,
                         hands=((190, 520 - 40 * math.sin(u * 11)), (500, 500 + 40 * math.sin(u * 9))),
                         feet=((300, ey + 230), (370, ey + 235)), fear=0.8)
        S.silo(c, capo, tint=(10, 10, 14), rim=COLD, rim_a=0.55)
    # cockpit body: everything except the panes
    def body(cc):
        pth = skia.Path(); pth.setFillType(skia.PathFillType.kEvenOdd)
        pth.addRect(skia.Rect.MakeLTRB(-50, -50, W + 50, H + 50))
        for pane in (L, R):
            pth.moveTo(*pane[0])
            for q in pane[1:]:
                pth.lineTo(*q)
            pth.close()
        cc.drawPath(pth, _wpaint())
    S.silo(c, body, tint=(14, 15, 22), rim=COLD, rim_a=0.25)
    for pane, gone in ((L, blown), (R, 0.0)):                            # glass sheen
        if gone < 0.5:
            _fill(c, pane, (170, 200, 230), 0.10)
            _ln(c, pane[0][0] + 40, pane[0][1] + 60, pane[0][0] + 140, pane[0][1] + 260, WHITE, 6, 0.12)
    # instrument panel glow
    for i in range(10):
        gx = 170 + i * 80; gy = 1110 + 20 * (i % 2)
        S.glow(c, gx, gy, 22, (120, 220, 170) if i % 3 else GOLD, 0.6)
    if p.get("alarm"):
        pulse = 0.5 + 0.5 * math.sin(u * 9)
        S.glow(c, CX, 1060, 160, RED, 0.55 * pulse); S.soft_rect(c, 0, 0, W, H, RED, 0.06 * pulse)
    if blown > 0.01:                                                     # wind ripping out of the hole
        _streaks(c, u, 26, (220, 230, 240), 0.5 * blown, 120, 900, 520, 1300, dx=-0.6, dy=-0.9, ln=170, speed=1400, w=4)
        r = np.random.RandomState(4)
        for i in range(14):                                              # shards + papers flying out
            k = clamp(u * 1.2 - i * 0.05)
            if 0 < k < 1:
                x = lerp(340, 340 + r.uniform(-260, 260), k); y = lerp(800, 360 + r.uniform(-200, 100), k)
                S.blob(c, x, y, 14, 9, PAPER if i % 2 else (200, 220, 240), 0.8 * (1 - k))
        S.flash(c, clamp(1 - u / 0.3) * p.get("flash_a", 0.0))
    if out > 0.01:                                                       # his legs, still inside, from the sill down
        k = smooth(out); sill = lerp(1200, 930, k)
        _ln(c, 300, sill, 290, 1190, (8, 8, 12), 50); _ln(c, 365, sill, 380, 1200, (8, 8, 12), 50)
    else:
        S.silo(c, lambda cc: _seated(cc, 340, 1180, 1.0), tint=(10, 10, 14), rim=AMBER, rim_a=0.4)
    if p.get("copilot", True):
        S.silo(c, lambda cc: _seated(cc, 740, 1180, 1.0, arm=((700, 1150), (780, 1140))), tint=(10, 10, 14),
               rim=_rim(p.get("co_rim", "AMBER")), rim_a=0.45)
    if hold > 0.01:                                                      # steward lunging in, gripping the legs
        def stw(cc):
            S.rig.figure(cc, (560, 1260), s=1.25, t=u, facing=-1, lean=30, glow=False,
                         hands=((330, 1040 + 10 * math.sin(u * 5)), (380, 1110)), feet=((620, 1600), (720, 1590)), fear=0.5)
        S.silo(c, stw, a=hold, tint=(12, 12, 16), rim=AMBER, rim_a=0.6)


@E.scene("nose_out")
def nose_out(c, t, u, p):
    """Outside the airliner at altitude: the nose fills the frame, the cockpit window is a black hole and the
    captain lies back over the top of the fuselage, clothes and arms whipping in the wind, clouds tearing past
    below. `grip` shows hands holding him from inside; `frost` cools the light (the 20 minutes)."""
    frost = p.get("frost", 0.0)
    _sky_fast(c, t, p.get("sky", "DUSK"), speed=900, ccol=lerp3((200, 190, 200), (170, 200, 230), frost))
    _streaks(c, u, 40, (230, 236, 246), 0.35, dx=-1.0, dy=0.05, ln=220, speed=2400, w=3)
    def nose(cc):
        pth = skia.Path(); pth.moveTo(W + 60, 1060); pth.lineTo(520, 1080)
        pth.cubicTo(170, 1100, 20, 1230, 30, 1330); pth.cubicTo(60, 1450, 280, 1520, 620, 1530)
        pth.lineTo(W + 60, 1540); pth.close(); cc.drawPath(pth, _wpaint())
    S.silo(c, nose, tint=(30, 34, 46), rim=lerp3(AMBER, COLD, frost), rim_a=0.5)
    _fill(c, [(250, 1130), (420, 1092), (440, 1190), (270, 1220)], (4, 4, 8), 0.95)          # the empty window frame
    fl = math.sin(u * 13); fl2 = math.sin(u * 9 + 1)
    def cap(cc):                                                         # bent back over the roof, legs into the hole
        S.rig.figure(cc, (370, 1070), s=1.15, t=u * 3, facing=1, lean=58, glow=False, head_tilt=-30,
                     hands=((560 + 40 * fl, 700 - 60 * fl2), (720 - 30 * fl2, 760 + 40 * fl)),
                     feet=((330, 1200), (370, 1215)), fear=0.8)
    S.silo(c, cap, tint=(10, 10, 14), rim=lerp3(AMBER, COLD, frost), rim_a=0.65)
    if frost > 0.01:
        S.motes(c, u, 30, (230, 240, 255), 0.5 * frost, speed=-260)


# ================================================================ T109 Lake Nyos
@E.scene("lake_valley")
def lake_valley(c, t, u, p):
    """A crater lake high in a valley above sleeping villages (warm windows). `gas` in [0,1] rolls a pale,
    ground-hugging cloud out of the lake and down the slope, swallowing the houses (their lights die as it
    passes); `burst` throws a column of spray off the lake; `dawn` brings grey morning light; `cows` scatters
    cattle on the slope (they lie down when the gas reaches them)."""
    gas = p.get("gas", 0.0); dawn = p.get("dawn", 0.0)
    E.stage(c, "DAWN" if dawn > 0.5 else "STORM", t=t)
    S.glow(c, W * 0.76, 330, 60, (240, 240, 230), 0.6 * (1 - dawn))                         # moon
    _hills(c, 760, 70, 0.004, (26, 28, 42), seed=1.0)
    lake = skia.Rect.MakeLTRB(160, 820, 920, 940)
    c.drawOval(lake, skia.Paint(AntiAlias=True, Color=col((60, 80, 110) if dawn < 0.5 else (120, 130, 140), 0.95)))
    S.glow(c, 600, 860, 120, (180, 200, 230), 0.15)
    _hills(c, 1000, 40, 0.006, (16, 18, 28), seed=2.4)
    if p.get("burst", 0.0) > 0.01:
        b = p["burst"]; k = smooth(seg(u, 0.2, 1.6))
        for i in range(14):
            S.blob(c, 540 + (i - 7) * 18, 880 - 380 * k * b * (0.6 + 0.4 * math.sin(i)), 50, 80, (210, 220, 230), 0.35 * b * (1 - 0.3 * k), blur=20)
    houses = [(180, 1260), (360, 1330), (560, 1280), (760, 1350), (930, 1300), (270, 1480), (640, 1500), (880, 1520)]
    front = lerp(780, 1760, smooth(gas))                                 # leading edge of the gas cloud (y)
    for i, (hx, hy) in enumerate(houses):
        s = 0.36 + 0.06 * (hy > 1400)
        def draw(cc, hx=hx, hy=hy, s=s):
            cc.drawRect(skia.Rect.MakeLTRB(hx - 90 * s, hy - 100 * s, hx + 90 * s, hy), _wpaint())
            roof = skia.Path(); roof.moveTo(hx - 120 * s, hy - 100 * s); roof.lineTo(hx, hy - 190 * s)
            roof.lineTo(hx + 120 * s, hy - 100 * s); roof.close(); cc.drawPath(roof, _wpaint())
        S.silo(c, draw, tint=(12, 12, 18), rim=AMBER, rim_a=0.3 * (1 - dawn))
        lit = 0.0 if hy < front - 40 else 1.0
        if dawn < 0.5:
            S.soft_rect(c, hx - 22 * s, hy - 70 * s, hx + 22 * s, hy - 30 * s, GOLD, 0.9 * lit)
            S.glow(c, hx, hy - 50 * s, 40, GOLD, 0.5 * lit)
    if p.get("cows"):
        for i, (cx_, cy_) in enumerate([(300, 1640), (470, 1690), (720, 1660), (820, 1700)]):
            down = 1.0 if cy_ < front else 0.0
            def cow(cc, cx_=cx_, cy_=cy_, down=down):
                if down:
                    cc.drawOval(skia.Rect.MakeLTRB(cx_ - 70, cy_ - 34, cx_ + 70, cy_), _wpaint())
                else:
                    cc.drawOval(skia.Rect.MakeLTRB(cx_ - 70, cy_ - 80, cx_ + 60, cy_ - 30), _wpaint())
                    cc.drawOval(skia.Rect.MakeLTRB(cx_ + 40, cy_ - 96, cx_ + 90, cy_ - 60), _wpaint())
                    for lx in (-54, -30, 24, 44):
                        cc.drawRect(skia.Rect.MakeLTRB(cx_ + lx, cy_ - 40, cx_ + lx + 10, cy_), _wpaint())
            S.silo(c, cow, tint=(10, 10, 14), rim=AMBER, rim_a=0.25)
    if gas > 0.01:                                                       # the heavy pale cloud pouring downhill
        r = np.random.RandomState(7)
        for i in range(60):
            gy = lerp(860, front, r.uniform(0, 1)); gx = r.uniform(-80, W + 80) + 40 * math.sin(u * 0.6 + i)
            S.blob(c, gx, gy, r.uniform(120, 260), r.uniform(40, 90), (196, 210, 196), 0.10 * clamp(gas * 3), blur=36)
        S.soft_rect(c, 0, front - 60, W, front + 40, (200, 214, 200), 0.12 * clamp(gas * 3), blur=30)
    if p.get("actor"):
        _actor(c, t, u, p["actor"])
    if dawn > 0.5:
        S.motes(c, t, 20, (220, 220, 210), 0.2)


@E.scene("lake_xsec")
def lake_xsec(c, t, u, p):
    """Cut-away of the lake: calm surface on top, a dark heavy layer resting on the bottom fed by bubbles from
    the old volcano below. `rise` in [0,1] lifts the layer and boils it out of the surface."""
    rise = p.get("rise", 0.0)
    E.stage(c, "STORM", t=t)
    _fill(c, [(0, 760), (W, 760), (W, H), (0, H)], (30, 24, 28))                                   # rock
    bowl = skia.Path(); bowl.moveTo(80, 800); bowl.cubicTo(140, 1550, 940, 1550, 1000, 800); bowl.close()
    c.drawPath(bowl, skia.Paint(AntiAlias=True, Color=col((40, 66, 96), 0.95)))
    c.save(); c.clipPath(bowl, doAntiAlias=True)
    top = lerp(1260, 700, smooth(rise))
    _fill(c, [(0, top), (W, top + 30 * math.sin(u)), (W, H), (0, H)], (18, 20, 30), 0.9)          # the heavy dense layer
    r = np.random.RandomState(3)
    for i in range(40):
        bx = r.uniform(200, 880); by = 1480 - ((u * 120 * (1 + 3 * rise) + r.uniform(0, 700)) % 700)
        c.drawCircle(bx, by, r.uniform(3, 8), skia.Paint(AntiAlias=True, Color=col((200, 220, 240), 0.5)))
    c.restore()
    S.glow(c, 540, 1560, 140, (255, 120, 60), 0.6)                                                  # the old volcano below
    _ln(c, 540, 1560, 540, 1440, (255, 140, 70), 14, 0.6, blur=6, add=True)
    if rise > 0.3:
        for i in range(10):
            S.blob(c, 300 + i * 50, 760 - 200 * smooth(seg(u, 0.3, 2.0)) * rise, 60, 90, (190, 205, 195), 0.25 * rise, blur=28)


# ================================================================ T110 Forssmann
@E.scene("catheter")
def catheter(c, t, u, p):
    """mode 'arm': a forearm under a hard lamp, a thin rubber tube sliding into the vein at the elbow (`ins` in
    [0,1] = how far it has gone). mode 'xray': a fluoroscope image of the chest — ribs, the heart's shadow and
    the bright line of the tube climbing the arm into the heart (`ins`). mode 'stairs': a man climbing a dark
    stairway, the tube taped to his arm (the beat `actor` walks; stairs drawn here)."""
    mode = p.get("mode", "arm"); ins = p.get("ins", 0.0)
    if mode == "xray":
        S.sky(c, [(0.0, (6, 12, 18)), (1.0, (10, 20, 30))])
        S.glow(c, CX, 1000, 520, (60, 120, 150), 0.35)
        for i in range(8):                                               # ribs
            y = 760 + i * 70
            for sgn in (-1, 1):
                pth = skia.Path(); pth.moveTo(CX, y); pth.quadTo(CX + sgn * 300, y - 40, CX + sgn * 340, y + 70)
                c.drawPath(pth, skia.Paint(AntiAlias=True, Color=col((190, 220, 230), 0.4), Style=skia.Paint.kStroke_Style, StrokeWidth=16))
        _ln(c, CX, 700, CX, 1420, (200, 225, 235), 30, 0.45)                                           # spine
        S.blob(c, CX + 70, 1100, 170, 140, (150, 190, 200), 0.32, blur=24)                             # heart shadow
        pth = skia.Path(); pts = [(W + 20, 1240), (900, 1000), (720, 840), (CX + 120, 860), (CX + 70, 1060)]
        pth.moveTo(*pts[0]); pth.cubicTo(*pts[1], *pts[2], *pts[3]); pth.quadTo(CX + 90, 960, *pts[4])
        meas = skia.PathMeasure(pth, False); L = meas.getLength(); seg_ = skia.Path()
        meas.getSegment(0, L * clamp(ins), seg_, True)
        for w_, a_ in ((24, 0.25), (7, 1.0)):
            c.drawPath(seg_, skia.Paint(AntiAlias=True, Color=col((240, 255, 255), a_), Style=skia.Paint.kStroke_Style,
                                        StrokeWidth=w_, StrokeCap=skia.Paint.kRound_Cap,
                                        MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6) if w_ > 10 else None))
        if ins > 0.95:
            pos = meas.getPosTan(L)[0]
            S.glow(c, pos.x(), pos.y(), 70 + 20 * math.sin(u * 6), (240, 255, 255), 0.6)
        S.motes(c, t, 60, (200, 230, 240), 0.08, rx=2)                                                 # film grain
        return
    if mode == "stairs":
        S.sky(c, [(0.0, (30, 26, 30)), (1.0, (12, 12, 16))])
        S.glow(c, 860, 360, 240, (240, 220, 170), 0.5)                                                 # lit door at the top
        for i in range(12):
            x0 = 80 + i * 70; y0 = 1560 - i * 80
            _fill(c, [(x0, y0), (x0 + 70, y0), (x0 + 70, H), (x0, H)], (18 + i, 16 + i, 20 + i))
        _actor(c, t, u, p.get("actor"))
        return
    S.sky(c, [(0.0, (34, 34, 40)), (1.0, (14, 14, 18))])                                               # 'arm'
    S.glow(c, CX, 520, 520, (255, 236, 200), 0.45); S.rays(c, CX, 120, (255, 236, 200), 0.10, t, n=6)
    _fill(c, [(0, 1180), (W, 1120), (W, 1500), (0, 1560)], (200, 204, 210), 0.12)                    # sheet on the table
    def arm(cc):
        pth = skia.Path(); pth.moveTo(-40, 1080); pth.cubicTo(300, 1020, 600, 1060, 860, 1110)
        pth.cubicTo(980, 1130, 1010, 1210, 940, 1240); pth.cubicTo(700, 1240, 300, 1260, -40, 1300); pth.close()
        cc.drawPath(pth, _wpaint())
    S.silo(c, arm, tint=(150, 112, 92), rim=(255, 230, 200), rim_a=0.5)
    _ln(c, 80, 1160, 760, 1150, (90, 90, 140), 5, 0.4)                                                  # the vein
    S.glow(c, 520, 1150, 26, RED, 0.5)                                                                  # the cut
    k = clamp(ins)                                                                                      # tube: coil on the table feeding in
    tube = skia.Path(); tube.moveTo(760, 1460); tube.cubicTo(700, 1380, 560, 1300, 520, 1155)
    tube.lineTo(lerp(520, 140, k), 1158)
    c.drawPath(tube, skia.Paint(AntiAlias=True, Color=col((210, 150, 110), 0.95), Style=skia.Paint.kStroke_Style, StrokeWidth=8,
                                StrokeCap=skia.Paint.kRound_Cap))
    for i in range(3):
        c.drawCircle(820, 1470, 40 + i * 14, skia.Paint(AntiAlias=True, Color=col((210, 150, 110), 0.8), Style=skia.Paint.kStroke_Style, StrokeWidth=8))
    def hand(cc):                                                        # his other hand feeding the tube
        cc.drawOval(skia.Rect.MakeLTRB(560 + 30 * math.sin(u * 2), 1220, 700 + 30 * math.sin(u * 2), 1330), _wpaint())
        cc.drawRect(skia.Rect.MakeLTRB(640, 1300, 1100, 1420), _wpaint())
    S.silo(c, hand, tint=(140, 104, 86), rim=(255, 230, 200), rim_a=0.4)


# ================================================================ T111 Hachiko
@E.scene("station")
def station(c, t, u, p):
    """A 1920s suburban station: platform edge, a wooden station house with warm windows, lamp posts. The dog
    (`dog` = 'sit' | 'walk' | None) waits at the platform edge; `train` in [0,1] slides a train through;
    `man` draws the professor (the beat `actor`); `snow` / `rain` weather; `seasons` cross-fades a falling-leaf
    -> snow cycle (time passing); `statue` turns the dog into a bronze statue on a plinth in the night city."""
    sky = p.get("sky", "DUSK")
    E.stage(c, sky, t=t)
    S.glow(c, 840, 640, 300, (255, 200, 140), 0.25)
    def house(cc):
        cc.drawRect(skia.Rect.MakeLTRB(560, 900, 1060, 1240), _wpaint())
        roof = skia.Path(); roof.moveTo(520, 900); roof.lineTo(810, 760); roof.lineTo(1100, 900); roof.close(); cc.drawPath(roof, _wpaint())
        for lx in (120, 400):
            cc.drawRect(skia.Rect.MakeLTRB(lx, 820, lx + 12, 1260), _wpaint()); cc.drawOval(skia.Rect.MakeLTRB(lx - 20, 790, lx + 32, 840), _wpaint())
    S.silo(c, house, tint=(16, 14, 20), rim=AMBER, rim_a=0.35)
    for wx in (620, 760, 900):
        S.soft_rect(c, wx, 990, wx + 90, 1080, GOLD, 0.85); S.glow(c, wx + 45, 1035, 70, GOLD, 0.35)
    for lx in (126, 406):
        S.glow(c, lx, 815, 60, GOLD, 0.6)
    S.soft_rect(c, 0, 1240, W, H, (22, 20, 26), 1.0)                                                    # platform
    S.soft_rect(c, 0, 1236, W, 1250, (120, 110, 100), 0.6)
    tr = p.get("train")
    if p.get("train_in"):                                                # a train pulling in during the beat
        tr = lerp(0.0, 0.3, eout(seg(u, 0, 4.0)))
    if tr is not None:
        x = lerp(W + 100, -1500, tr)
        def train(cc):
            for k in range(3):
                cc.drawRoundRect(skia.Rect.MakeLTRB(x + k * 520, 940, x + k * 520 + 500, 1200), 30, 30, _wpaint())
        S.silo(c, train, tint=(26, 24, 30), rim=AMBER, rim_a=0.3)
        for k in range(3):
            for wi in range(5):
                S.soft_rect(c, x + k * 520 + 40 + wi * 90, 990, x + k * 520 + 100 + wi * 90, 1060, GOLD, 0.7)
    if p.get("statue"):
        S.soft_rect(c, 300, 1290, 780, 1560, (70, 64, 60), 0.95)
        S.silo(c, lambda cc: _dog(cc, 500, 1290, 1.25, 1.0), tint=(60, 50, 40), rim=GOLD, rim_a=0.8)
        S.glow(c, 540, 1100, 320, GOLD, 0.18)
    dg = p.get("dog")
    if dg:
        dx = p.get("dog_x", 0.6) * W
        if dg == "walk":
            dx = lerp(-100, dx, eout(seg(u, 0, 2.5)))
        S.silo(c, lambda cc: _dog(cc, dx, 1420, p.get("dog_s", 0.9), 1.0 if dg == "sit" else 0.0,
                                  head=0.5 + 0.5 * math.sin(u * 1.3)), tint=(18, 14, 12), rim=_rim(p.get("dog_rim", "AMBER")), rim_a=0.7)
    _actor(c, t, u, p.get("actor"))
    if p.get("snow"):
        S.motes(c, t, 120, (240, 244, 250), 0.6, speed=-80, rx=4)
    if p.get("leaves"):
        S.motes(c, t, 40, (220, 120, 60), 0.6, speed=-60, rx=6)
    if p.get("rain"):
        _streaks(c, u, 60, (180, 200, 220), 0.25, dx=-0.1, dy=1.0, ln=60, speed=1600, w=2)


# ================================================================ T112 Rankin
@E.scene("storm_inside")
def storm_inside(c, t, u, p):
    """mode 'eject': a fighter silhouette above towering storm tops, the pilot shooting clear on his seat.
    mode 'inside': inside the thundercloud — churning dark masses, hail streaks, lightning bursts every `period`
    seconds, a parachute with the pilot hanging, tossed UP and down by the updraft (`toss` amplitude)."""
    mode = p.get("mode", "inside")
    if mode == "eject":
        E.stage(c, "DUSK", t=t)
        for i, (x, y, s) in enumerate([(200, 1500, 2.6), (700, 1450, 3.0), (450, 1650, 3.4), (950, 1600, 2.6)]):
            S.cloud(c, x, y - 40 * math.sin(t * 0.3 + i), s, (60, 56, 70), 0.9, blur=40)
        k = smooth(seg(u, 0.4, 1.4))
        jx = lerp(1000, 300, u / 4.0)
        S.airplane(c, jx, 620, 0.55, -0.08, u)
        S.glow(c, jx + 120, 640, 120 * (1 - k), (255, 180, 90), 0.6 * (1 - k) * (u > 0.4))
        if u > 0.4:
            px = jx + 60 + 40 * k; py = 600 - 260 * k + 300 * smooth(seg(u, 1.4, 4.0))
            S.silo(c, lambda cc: S.pose_seat(cc, (px, py), 0.45, u, rot=-20 + 140 * k), tint=(10, 10, 14), rim=AMBER, rim_a=0.6)
        return
    S.sky(c, [(0.0, (16, 18, 26)), (1.0, (30, 30, 42))])
    per = p.get("period", 1.6); ph = (u % per) / per
    fl = clamp(1 - ph / 0.12) if ph < 0.12 else 0.0
    S.soft_rect(c, 0, 0, W, H, (200, 210, 255), 0.35 * fl)
    r = np.random.RandomState(11)
    for i in range(26):                                                  # churning cloud masses
        x = r.uniform(-100, W + 100) + 60 * math.sin(t * 0.4 + i); y = r.uniform(0, H) + 80 * math.cos(t * 0.3 + i * 1.3)
        S.blob(c, x, y, r.uniform(160, 320), r.uniform(120, 240), lerp3((36, 36, 50), (150, 150, 180), fl), 0.55, blur=50)
    if fl > 0.05:
        S.lightning(c, r.uniform(100, 400), 0, r.uniform(500, 900), 1300, fl, seed=int(u / per))
    _streaks(c, u, 70, (200, 210, 230), 0.35, dx=-0.15, dy=p.get("hail_dy", 1.0), ln=60, speed=1500, w=3)
    toss = p.get("toss", 1.0)
    py = 980 - 300 * toss * math.sin(u * 1.3) - p.get("lift", 0.0) * 300
    px = CX + 80 * math.sin(u * 0.9)
    def chute(cc):
        k_ = p.get("chute_s", 1.0)
        cc.translate(px, py); cc.scale(k_, k_); cc.translate(-px, -py)
        dome = skia.Path(); dome.addArc(skia.Rect.MakeLTRB(px - 230, py - 560, px + 230, py - 260), 180, 180); dome.close()
        cc.drawPath(dome, _wpaint())
        for dxx in (-220, -110, 0, 110, 220):
            cc.drawLine(px + dxx, py - 410, px, py - 120, skia.Paint(AntiAlias=True, Color=col(WHITE), StrokeWidth=3, Style=skia.Paint.kStroke_Style))
        S.rig.figure(cc, (px, py), s=0.55, t=u * 2, facing=0, glow=False, hands=((px - 40, py - 160), (px + 40, py - 160)),
                     feet=((px - 30, py + 90 + 20 * math.sin(u * 5)), (px + 30, py + 90)), fear=0.6)
    S.silo(c, chute, tint=(12, 12, 18), rim=lerp3(COLD, (230, 236, 255), fl), rim_a=0.5 + 0.4 * fl)


# ================================================================ T113 Lascaux
PAINT = [(150, 70, 36), (40, 26, 20), (180, 110, 50), (120, 50, 30)]


def _beast(c, x, y, s, kind, color, a):
    """A cave-painting animal (horse / bull / deer): ochre wash body with a charcoal outline, tapered legs."""
    if a <= 0.01:
        return
    big = kind == "bull"
    body = skia.Path()
    body.moveTo(x - 130 * s, y - 10 * s)
    body.cubicTo(x - 120 * s, y - (70 if big else 55) * s, x + 40 * s, y - (80 if big else 50) * s, x + 95 * s, y - 40 * s)   # back
    hx, hy = (x + 175 * s, y - 15 * s) if big else (x + 165 * s, y - 95 * s)
    body.cubicTo(x + 120 * s, y - 60 * s, hx - 20 * s, hy - 25 * s, hx, hy)                                           # neck to muzzle
    body.cubicTo(hx + 10 * s, hy + 25 * s, x + 120 * s, y + 10 * s, x + 90 * s, y + 35 * s)                           # jaw, chest
    body.cubicTo(x + 20 * s, y + 55 * s, x - 90 * s, y + 50 * s, x - 130 * s, y - 10 * s); body.close()
    wash = skia.Paint(AntiAlias=True, Color=col(color, 0.75 * a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 4))
    c.drawPath(body, wash)
    ink = skia.Paint(AntiAlias=True, Color=col((22, 14, 10), 0.85 * a), Style=skia.Paint.kStroke_Style, StrokeWidth=5 * s,
                     StrokeCap=skia.Paint.kRound_Cap)
    c.drawPath(body, ink)
    for lx, sw in ((-95, -0.25), (-70, 0.15), (60, -0.15), (85, 0.25)):                                              # tapered legs
        leg = skia.Path(); leg.moveTo(x + (lx - 9) * s, y + 30 * s); leg.lineTo(x + (lx + 9) * s, y + 30 * s)
        leg.lineTo(x + (lx + 40 * sw + 3) * s, y + 130 * s); leg.lineTo(x + (lx + 40 * sw - 3) * s, y + 130 * s); leg.close()
        c.drawPath(leg, skia.Paint(AntiAlias=True, Color=col((30, 18, 12), 0.8 * a)))
    if big:
        for d in (-1, 1):
            h = skia.Path(); h.moveTo(hx - 30 * s, hy - 20 * s); h.quadTo(hx - 10 * s + d * 30 * s, hy - 110 * s, hx + d * 60 * s, hy - 95 * s)
            c.drawPath(h, ink)
    else:
        m = skia.Path(); m.moveTo(x + 70 * s, y - 50 * s); m.quadTo(x + 120 * s, y - 120 * s, hx - 10 * s, hy - 25 * s)   # mane
        c.drawPath(m, skia.Paint(AntiAlias=True, Color=col((22, 14, 10), 0.85 * a), Style=skia.Paint.kStroke_Style, StrokeWidth=12 * s))
    t_ = skia.Path(); t_.moveTo(x - 128 * s, y - 15 * s); t_.quadTo(x - 170 * s, y + 10 * s, x - 160 * s, y + 70 * s)    # tail
    c.drawPath(t_, ink)


@E.scene("cave_art")
def cave_art(c, t, u, p):
    """mode 'hole': a dark opening among tree roots on a forest floor at dusk, a boy peering in.
    mode 'crawl': a tight rock tunnel, figures crawling toward a far glow, a lamp swinging.
    mode 'gallery': the great hall — painted horses and bulls on the curved walls revealed by the lamp
    (`reveal` in [0,1] grows the lit radius); the beat `actor` holds the light up."""
    mode = p.get("mode", "gallery")
    if mode == "hole":
        S.sky(c, S.SKY_JUNG); S.forest_trees(c, t, 0, [(10, 0, 1380, 40, (24, 36, 30), 0, 3), (7, 0, 1400, 80, (10, 16, 12), 0, 8)])
        S.soft_rect(c, 0, 1360, W, H, (14, 18, 12), 1.0)
        S.blob(c, CX, 1450, 220, 90, (2, 2, 4), 1.0)                                                    # the hole
        for i in range(6):
            _ln(c, CX - 260 + i * 100, 1360, CX - 200 + i * 80, 1470 + 20 * (i % 2), (30, 24, 18), 14)
        S.rays(c, W * 0.8, 0, (255, 220, 170), 0.12, t, n=5)
        _actor(c, t, u, p.get("actor"))
        return
    S.sky(c, [(0.0, (8, 6, 6)), (1.0, (4, 3, 3))])
    lx, ly = p.get("lamp", (CX + 60, 900))
    lx += 20 * math.sin(u * 1.4); rad = lerp(220, 980, smooth(p.get("reveal", 0.3)))
    S.glow(c, lx, ly, rad, (255, 170, 90), 0.42)
    if mode == "crawl":
        S.blob(c, CX, 1000, 700, 360, (30, 22, 18), 0.95, blur=60)
        S.blob(c, CX, 1000, 520, 220, (6, 5, 5), 1.0, blur=40)
        S.glow(c, CX, 960, 80, (255, 190, 110), 0.5)
        for i, (fx, s) in enumerate([(0.32, 0.5), (0.58, 0.42)]):
            E.actor(c, "kneel", (fx * W, 1180 - i * 40), s, t + i, facing=1, rim=AMBER, rim_a=0.6)
        return
    r = np.random.RandomState(5)
    beasts = [(240, 640, 1.0, "horse"), (620, 560, 1.3, "bull"), (900, 760, 0.9, "horse"), (380, 920, 1.2, "bull"),
              (780, 1020, 1.0, "deer"), (180, 1120, 0.8, "horse"), (560, 1240, 1.1, "bull")]
    for i, (bx, by, s, kind) in enumerate(beasts):
        d = math.hypot(bx - lx, by - ly)
        a = clamp(1.2 - d / rad) * 0.9
        _beast(c, bx, by, s, kind, PAINT[i % len(PAINT)], a)
    for i in range(40):                                                  # rock texture in the light
        x, y = r.uniform(0, W), r.uniform(300, 1500)
        S.blob(c, x, y, r.uniform(20, 60), r.uniform(10, 30), (70, 50, 36), 0.18 * clamp(1.2 - math.hypot(x - lx, y - ly) / rad))
    _actor(c, t, u, p.get("actor"))
    S.motes(c, t, 30, (255, 200, 140), 0.25)


# ================================================================ T114 John Paul Stapp
@E.scene("rocket_sled")
def rocket_sled(c, t, u, p):
    """A desert test track at dawn: twin rails converging to the horizon, a rocket sled with a man strapped in
    an open seat. `fire` in [0,1] lights the rocket nozzles (flame + smoke trail), `speed` in [0,1] smears the
    ground into speed lines, `brake` in [0,1] throws up a wall of spray at the water brake and slams the camera.
    mode 'face': close-up of the rider's head pressed back, eyes going red with `red`."""
    mode = p.get("mode", "track")
    if mode == "face":
        S.sky(c, [(0.0, (60, 40, 36)), (1.0, (20, 14, 14))])
        k = p.get("press", 0.0)
        def head(cc):
            cc.save(); cc.translate(CX, 980); cc.scale(1.0 + 0.12 * k, 1.0 - 0.1 * k)
            cc.drawOval(skia.Rect.MakeLTRB(-230, -280, 230, 260), _wpaint()); cc.restore()
            cc.drawRect(skia.Rect.MakeLTRB(CX - 330, 1200, CX + 330, 1700), _wpaint())
            cc.drawRoundRect(skia.Rect.MakeLTRB(CX - 300, 640, CX + 300, 720), 30, 30, _wpaint())        # helmet strap
        S.silo(c, head, tint=(22, 16, 16), rim=GOLD, rim_a=0.6)
        rd = p.get("red", 0.0)
        for ex in (-90, 90):
            S.glow(c, CX + ex, 950, 60, RED, 0.45 * rd)
            S.blob(c, CX + ex, 950, 16, 16, lerp3(PAPER, (230, 120, 110), rd), 0.95)
        _streaks(c, u, 50, (255, 220, 190), 0.3 * k, dx=-1.0, dy=0.0, ln=300, speed=3000, w=4)
        return
    E.stage(c, "DAWN", t=t)
    S.glow(c, CX, 860, 420, (255, 200, 140), 0.35)
    _fill(c, [(0, 880), (W, 880), (W, H), (0, H)], (70, 52, 44))
    for i in range(14):
        y = 900 + i * i * 6
        S.soft_rect(c, 0, y, W, y + 3 + i, (90, 68, 56), 0.4)
    for sx in (-1, 1):                                                   # rails to the vanishing point
        _ln(c, CX + sx * 30, 880, CX + sx * 330, H, (190, 180, 170), 8, 0.85)
    spd = p.get("speed", 0.0)
    if spd > 0.01:
        _streaks(c, u, 70, (230, 200, 170), 0.5 * spd, 0, W, 900, H, dx=0.0, dy=1.0, ln=260 * spd, speed=3800 * spd, w=5)
    fire = p.get("fire", 0.0); br = p.get("brake", 0.0)
    sy = 1360; sx_ = CX
    def sled(cc):
        cc.drawRoundRect(skia.Rect.MakeLTRB(sx_ - 260, sy - 40, sx_ + 260, sy + 90), 24, 24, _wpaint())   # chassis
        cc.drawRect(skia.Rect.MakeLTRB(sx_ - 120, sy - 300, sx_ + 120, sy - 30), _wpaint())               # seat back
        for k_ in range(3):                                                                                 # rocket tubes
            cc.drawCircle(sx_ - 160 + k_ * 160, sy + 130, 52, _wpaint())
    S.silo(c, sled, tint=(30, 30, 36), rim=GOLD, rim_a=0.5)
    def rider(cc):
        S.rig.figure(cc, (sx_, sy - 70), s=0.85, t=u, facing=0, glow=False, lean=0,
                     hands=((sx_ - 90, sy - 40), (sx_ + 90, sy - 40)), feet=((sx_ - 70, sy + 60), (sx_ + 70, sy + 60)), fear=0.2 + 0.5 * br)
    S.silo(c, rider, tint=(12, 12, 16), rim=GOLD, rim_a=0.6)
    for k_ in range(3):                                                  # strap bands
        S.soft_rect(c, sx_ - 100, sy - 240 + k_ * 70, sx_ + 100, sy - 226 + k_ * 70, (200, 190, 170), 0.5)
    if fire > 0.01:
        for k_ in range(3):
            fx = sx_ - 160 + k_ * 160; fy = sy + 130
            S.glow(c, fx, fy, 110 * fire, (255, 160, 70), 0.9 * fire); S.glow(c, fx, fy, 45 * fire, (255, 250, 220), fire)
        r = np.random.RandomState(2)
        for i in range(24):                                              # smoke trail into the distance
            k_ = ((u * 0.8 + i / 24.0) % 1.0)
            S.blob(c, sx_ + r.uniform(-140, 140) * (1 - k_), lerp(sy + 200, 900, k_), lerp(120, 30, k_), lerp(80, 20, k_), (210, 200, 196), 0.35 * fire * (1 - k_), blur=20)
    if br > 0.01:
        k = smooth(seg(u, 0.0, 0.6))
        for i in range(30):
            S.blob(c, sx_ + (i - 15) * 34, sy - 50 - 420 * k * abs(math.sin(i * 1.7)), 60, 120, (220, 236, 245), 0.4 * br * (1 - 0.4 * k), blur=18)
        S.flash(c, clamp(1 - u / 0.25) * 0.6 * br)


# ================================================================ T115 Lake Peigneur
@E.scene("whirlpool")
def whirlpool(c, t, u, p):
    """A wide lake seen from a low angle at dusk with a drilling rig on it. `drain` in [0,1] opens a giant
    spiral whirlpool at the rig (the lake level drops, barges spin and sink into it); `xsec` shows the salt
    mine galleries under the lake bed with the drill bit piercing the roof and water pouring in; `empty` shows
    the dry bowl with a waterfall from the canal refilling it."""
    if p.get("xsec"):
        E.stage(c, "DUSK", t=t)
        _fill(c, [(0, 700), (W, 700), (W, H), (0, H)], (200, 196, 188))                                   # salt dome
        _fill(c, [(0, 640), (W, 640), (W, 760), (0, 760)], (60, 80, 96))                                  # lake
        for gy in (1000, 1300, 1600):                                                                     # mine galleries
            for gx in range(80, W, 240):
                S.soft_rect(c, gx, gy, gx + 160, gy + 120, (40, 36, 34), 0.95)
        _ln(c, CX, 520, CX, 700 + 300 * clamp(p.get("bit", 1.0)), (40, 40, 44), 14)
        fl = p.get("pour", 0.0)
        if fl > 0.01:
            for i in range(20):
                yy = 760 + ((u * 600 + i * 50) % 900) * fl
                S.blob(c, CX + 30 * math.sin(i + u * 3), yy, 30, 50, (80, 130, 170), 0.7 * fl)
            S.soft_rect(c, 0, H - 420 * fl * smooth(seg(u, 0, 4)), W, H, (60, 100, 140), 0.6 * fl)
        rig_x = CX
        S.silo(c, lambda cc: (cc.drawRect(skia.Rect.MakeLTRB(rig_x - 60, 420, rig_x + 60, 640), _wpaint()),
                              cc.drawRect(skia.Rect.MakeLTRB(rig_x - 10, 260, rig_x + 10, 430), _wpaint())), tint=(20, 20, 26), rim=AMBER, rim_a=0.4)
        _actor(c, t, u, p.get("actor"))
        return
    E.stage(c, "DUSK", t=t)
    S.glow(c, W * 0.2, 640, 200, (255, 190, 120), 0.5)
    S.forest_trees(c, t, 0, [(14, 640, 860, 30, (20, 26, 24), 0, 4)])
    drain = p.get("drain", 0.0); empty = p.get("empty", 0.0)
    lvl = 860 + 200 * empty
    _fill(c, [(0, lvl), (W, lvl), (W, H), (0, H)], (40, 62, 80) if empty < 0.5 else (60, 50, 44))
    cx_, cy_ = CX, 1250
    if drain > 0.01 and empty < 0.5:
        for k in range(18):                                              # spiral arms
            pth = skia.Path(); ph0 = k * math.tau / 18 + u * 1.8
            for j in range(40):
                r_ = 520 * drain * (1 - j / 40.0); a_ = ph0 + j * 0.16
                x = cx_ + r_ * math.cos(a_); y = cy_ + r_ * 0.32 * math.sin(a_)
                (pth.moveTo if j == 0 else pth.lineTo)(x, y)
            c.drawPath(pth, skia.Paint(AntiAlias=True, Color=col((150, 190, 210), 0.35), Style=skia.Paint.kStroke_Style, StrokeWidth=6))
        c.drawOval(skia.Rect.MakeLTRB(cx_ - 120 * drain, cy_ - 40 * drain, cx_ + 120 * drain, cy_ + 40 * drain), skia.Paint(AntiAlias=True, Color=col((4, 6, 10), 0.95)))
        for i in range(int(p.get("barges", 0))):                         # barges circling in
            a_ = u * 1.2 + i * math.tau / max(1, p.get("barges", 1)); r_ = 420 * drain * (1 - 0.15 * ((u * 0.3 + i * 0.1) % 1))
            bx = cx_ + r_ * math.cos(a_); by = cy_ + r_ * 0.32 * math.sin(a_)
            S.silo(c, lambda cc, bx=bx, by=by, a_=a_: (cc.save(), cc.translate(bx, by), cc.rotate(math.degrees(a_) + 90),
                                                         cc.drawRect(skia.Rect.MakeLTRB(-70, -18, 70, 18), _wpaint()), cc.restore()),
                   tint=(20, 20, 26), rim=AMBER, rim_a=0.4)
    if empty > 0.5:
        _fill(c, [(W, 880), (W - 60, 880), (W - 90, 1100), (W, 1100)], (150, 190, 210), 0.8)            # canal pouring back in
        S.blob(c, W - 80, 1100, 140, 40, (230, 240, 245), 0.6, blur=20)
    rig = p.get("rig", True)
    if rig and drain < 0.6:
        sink = 300 * smooth(drain)
        S.silo(c, lambda cc: (cc.drawRect(skia.Rect.MakeLTRB(cx_ - 90, 1100 + sink, cx_ + 90, 1210 + sink), _wpaint()),
                              cc.drawRect(skia.Rect.MakeLTRB(cx_ - 12, 760 + sink, cx_ + 12, 1110 + sink), _wpaint()),
                              cc.drawLine(cx_ - 80, 1110 + sink, cx_, 760 + sink, skia.Paint(Color=col(WHITE), StrokeWidth=8)),
                              cc.drawLine(cx_ + 80, 1110 + sink, cx_, 760 + sink, skia.Paint(Color=col(WHITE), StrokeWidth=8))),
               tint=(20, 20, 26), rim=AMBER, rim_a=0.5)
    _actor(c, t, u, p.get("actor"))


# ================================================================ T116 Ben Underwood
@E.scene("echo")
def echo(c, t, u, p):
    """A quiet street at night seen 'in sound': the boy clicks and white rings spread from his mouth; wherever a
    ring touches a wall, car, tree or ball, that object lights up for a moment as a pale outline (how he
    'sees'). `period` = seconds between clicks; `ride` puts him on a bicycle moving across; `ball` adds a
    rolling football."""
    S.sky(c, [(0.0, (6, 8, 14)), (1.0, (10, 12, 20))])
    bx = p.get("bx", 0.32) * W; by = p.get("by", 1360)
    if p.get("ride"):
        bx = lerp(0.15 * W, 0.7 * W, seg(u, 0, 4.2))
    per = p.get("period", 1.1); ph = (u % per) / per
    objs = [("wall", 820, 900, 1000, 1400), ("car", 600, 1260, 920, 1420), ("tree", 160, 700, 300, 1420),
            ("tree", 940, 760, 1060, 1420)]
    r_ring = ph * 1100
    for kind, x0, y0, x1, y1 in objs:                                    # objects light up when the ring passes
        d = math.hypot((x0 + x1) / 2 - bx, (y0 + y1) / 2 - (by - 200))
        lit = clamp(1 - abs(r_ring - d) / 200) * 0.9 + 0.08
        pt = skia.Paint(AntiAlias=True, Color=col((200, 230, 255), lit), Style=skia.Paint.kStroke_Style, StrokeWidth=5,
                        MaskFilter=skia.MaskFilter.MakeBlur(skia.kSolid_BlurStyle, 4))
        if kind == "car":
            pth = skia.Path(); pth.moveTo(x0, y1 - 40); pth.lineTo(x0 + 30, y0 + 60); pth.lineTo(x0 + 100, y0)
            pth.lineTo(x1 - 100, y0); pth.lineTo(x1 - 20, y0 + 60); pth.lineTo(x1, y1 - 40); pth.close(); c.drawPath(pth, pt)
            for wx in (x0 + 70, x1 - 70):
                c.drawCircle(wx, y1 - 30, 40, pt)
        elif kind == "tree":
            c.drawLine((x0 + x1) / 2, y1, (x0 + x1) / 2, y0 + 200, pt); c.drawCircle((x0 + x1) / 2, y0 + 140, (x1 - x0) * 0.9, pt)
        else:
            c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), pt)
            for k in range(4):
                c.drawLine(x0, y0 + k * 120, x1, y0 + k * 120, pt)
    _ln(c, 0, 1440, W, 1440, (200, 230, 255), 4, 0.25)
    if p.get("ball"):
        bx2 = lerp(W * 0.9, W * 0.45, seg(u, 0, 3.5)); 
        d = math.hypot(bx2 - bx, 1400 - by + 200)
        c.drawCircle(bx2, 1400, 36, skia.Paint(AntiAlias=True, Color=col((230, 240, 255), 0.3 + 0.6 * clamp(1 - abs(r_ring - d) / 200)),
                                              Style=skia.Paint.kStroke_Style, StrokeWidth=5))
    for k in range(3):                                                   # the click rings
        rk = ((u - k * 0.18) % per) / per * 1100
        if rk > 0:
            c.drawCircle(bx + 20, by - 290, rk, skia.Paint(AntiAlias=True, Color=col((220, 240, 255), 0.45 * (1 - rk / 1100)),
                                                            Style=skia.Paint.kStroke_Style, StrokeWidth=4))
    if p.get("ride"):
        def bike(cc):
            for wx in (bx - 110, bx + 110):
                cc.drawCircle(wx, by + 90, 70, skia.Paint(AntiAlias=True, Color=col(WHITE), Style=skia.Paint.kStroke_Style, StrokeWidth=10))
            cc.drawLine(bx - 110, by + 90, bx, by - 10, skia.Paint(Color=col(WHITE), StrokeWidth=10))
            cc.drawLine(bx, by - 10, bx + 110, by + 90, skia.Paint(Color=col(WHITE), StrokeWidth=10))
            S.rig.figure(cc, (bx - 10, by - 40), s=0.6, t=u, facing=1, glow=False, lean=20,
                         hands=((bx + 80, by - 90), (bx + 90, by - 80)), feet=((bx - 20 + 30 * math.cos(u * 6), by + 80), (bx + 20, by + 70)))
        S.silo(c, bike, tint=(14, 16, 24), rim=GOLD, rim_a=0.6)
    else:
        a = dict(p.get("actor") or {"pose": "stand", "s": 0.7, "rim": "GOLD"}); a.setdefault("x", bx / W); a.setdefault("y", by)
        _actor(c, t, u, a)


# ================================================================ T117 serum run
@E.scene("dogsled")
def dogsled(c, t, u, p):
    """A dog-sled team racing across white tundra / sea ice in a blizzard: a lead dog and pairs behind, the
    musher on the runners, a parcel lashed to the sled. `blizzard` in [0,1] thickens the snow; `ice` cracks the
    ground into floes; `relay` shows a second team waiting with a lantern (the hand-over); `town` puts the
    lights of Nome on the horizon."""
    bl = p.get("blizzard", 0.5)
    S.sky(c, [(0.0, (60, 70, 90)), (1.0, (120, 130, 150))] if not p.get("night") else [(0.0, (12, 16, 28)), (1.0, (40, 46, 64))])
    _fill(c, [(0, 1080), (W, 1060), (W, H), (0, H)], (210, 220, 232) if not p.get("night") else (110, 120, 140))
    if p.get("ice"):
        r = np.random.RandomState(9)
        for i in range(16):
            x = r.uniform(0, W); y = r.uniform(1100, H)
            _ln(c, x, y, x + r.uniform(-200, 200), y + r.uniform(30, 120), (60, 80, 110), 4, 0.6)
    if p.get("town"):
        for i in range(9):
            S.glow(c, 300 + i * 60, 1050, 18, GOLD, 0.8)
    if p.get("relay"):
        S.glow(c, 860, 1240, 90, GOLD, 0.7)
        E.actor(c, "stand", (860, 1260), 0.5, t, facing=-1, rim=GOLD, rim_a=0.6)
    span = p.get("run", 1.0)
    x0 = lerp(-200, p.get("sx", 0.55) * W, eout(seg(u, 0, 2.0))) if p.get("enter") else p.get("sx", 0.55) * W
    sc = p.get("scale", 1.0)
    def team(cc):
        y = 1440
        cc.save(); cc.translate(x0, y); cc.scale(sc, sc); cc.translate(-x0, -y)
        for k in range(4):                                               # dogs in pairs ahead of the sled
            for side in (1, 0):
                dx = x0 + 150 + k * 140 + side * 40; dy = y - side * 46
                bob = 8 * math.sin(u * 12 + k * 1.3 + side)
                _dog(cc, dx, dy + bob, 0.42, 0.0)
        cc.drawLine(x0 + 40, y - 50, x0 + 150 + 3 * 140, y - 60, skia.Paint(Color=col(WHITE), StrokeWidth=4))
        cc.drawRect(skia.Rect.MakeLTRB(x0 - 150, y - 90, x0 + 50, y - 30), _wpaint())                   # sled + parcel
        cc.drawLine(x0 - 170, y - 8, x0 + 80, y - 8, skia.Paint(Color=col(WHITE), StrokeWidth=7))
        S.rig.figure(cc, (x0 - 165, y - 110), s=0.6, t=u, facing=1, glow=False, lean=20,
                     hands=((x0 - 100, y - 170), (x0 - 90, y - 160)), feet=((x0 - 180, y - 18), (x0 - 145, y - 18)))
        cc.restore()
    S.silo(c, team, tint=(16, 16, 22), rim=COLD if bl > 0.4 else GOLD, rim_a=0.5)
    if p.get("lead"):
        S.glow(c, x0 + (150 + 3 * 140 + 60) * sc, 1440 - 80 * sc, 70 * sc, GOLD, 0.5)
    S.motes(c, t, int(80 + 200 * bl), (240, 246, 255), 0.7, speed=-120, rx=4)
    _streaks(c, u, int(40 * bl), (240, 246, 255), 0.35 * bl, dx=-1.0, dy=0.3, ln=120, speed=1600, w=3)
    S.soft_rect(c, 0, 0, W, H, (230, 236, 245), 0.18 * bl)


# ================================================================ T118 Barry Marshall
@E.scene("bacteria")
def bacteria(c, t, u, p):
    """mode 'glass': a lab bench, a beaker of cloudy broth lifted and drunk (`drink` in [0,1] tips it and lowers
    the level). mode 'micro': a microscope disc full of spiral bacteria wriggling over the stomach lining
    (`inflame` in [0,1] reddens the lining). mode 'cure': the bacteria fade as capsules drift through."""
    mode = p.get("mode", "glass")
    if mode in ("micro", "cure"):
        S.sky(c, [(0.0, (4, 4, 8)), (1.0, (6, 6, 10))])
        inf = p.get("inflame", 0.0); cure = 1.0 if mode == "cure" else 0.0
        c.save(); clip = skia.Path(); clip.addCircle(CX, 960, 500); c.clipPath(clip, doAntiAlias=True)
        S.sky(c, [(0.0, lerp3((220, 170, 160), (230, 90, 80), inf)), (1.0, lerp3((180, 120, 120), (170, 40, 40), inf))])
        for i in range(12):
            S.blob(c, CX - 500 + i * 90, 1300 + 30 * math.sin(i), 70, 220, lerp3((240, 190, 180), (250, 120, 110), inf), 0.5)
        r = np.random.RandomState(4); kill = smooth(seg(u, 0.5, 3.5)) * cure
        for i in range(36):
            x = r.uniform(CX - 460, CX + 460) + 20 * math.sin(u * 2 + i); y = r.uniform(520, 1400) + 14 * math.cos(u * 3 + i)
            pth = skia.Path(); ang = r.uniform(0, math.pi)
            for j in range(12):
                k = j / 11.0
                px = x + math.cos(ang) * (k - 0.5) * 90 + math.sin(k * 12 + u * 8) * 10 * -math.sin(ang)
                py = y + math.sin(ang) * (k - 0.5) * 90 + math.sin(k * 12 + u * 8) * 10 * math.cos(ang)
                (pth.moveTo if j == 0 else pth.lineTo)(px, py)
            c.drawPath(pth, skia.Paint(AntiAlias=True, Color=col((40, 90, 60), 0.9 * (1 - kill * (i % 4 != 0 or kill > 0.9))),
                                       Style=skia.Paint.kStroke_Style, StrokeWidth=10, StrokeCap=skia.Paint.kRound_Cap))
        if cure:
            for i in range(5):
                y = lerp(300, 1600, ((u * 0.25 + i * 0.2) % 1))
                c.save(); c.translate(CX - 300 + i * 150, y); c.rotate(30)
                c.drawRoundRect(skia.Rect.MakeLTRB(-60, -24, 60, 24), 24, 24, skia.Paint(AntiAlias=True, Color=col((250, 250, 250), 0.9)))
                c.drawRoundRect(skia.Rect.MakeLTRB(0, -24, 60, 24), 24, 24, skia.Paint(AntiAlias=True, Color=col((90, 150, 230), 0.9)))
                c.restore()
        c.restore()
        c.drawCircle(CX, 960, 500, skia.Paint(AntiAlias=True, Color=col((30, 30, 36)), Style=skia.Paint.kStroke_Style, StrokeWidth=40))
        return
    S.sky(c, [(0.0, (30, 34, 40)), (1.0, (14, 16, 20))])
    S.glow(c, CX, 400, 500, (220, 236, 255), 0.35)
    for i in range(5):                                                   # shelf of bottles
        S.soft_rect(c, 120 + i * 180, 560, 200 + i * 180, 720, (90, 130, 140), 0.5)
    S.soft_rect(c, 0, 1380, W, H, (26, 28, 34), 1.0)
    dr = p.get("drink", 0.0)
    if p.get("actor"):
        _actor(c, t, u, p["actor"])
    gx, gy = lerp(640, 560, dr), lerp(1300, 1175, dr)
    c.save(); c.translate(gx, gy); c.rotate(-60 * dr); c.scale(0.55, 0.55)
    c.drawRect(skia.Rect.MakeLTRB(-60, -90, 60, 90), skia.Paint(AntiAlias=True, Color=col((200, 220, 230), 0.35)))
    lvl = lerp(-30, 60, dr)
    c.drawRect(skia.Rect.MakeLTRB(-56, lvl, 56, 86), skia.Paint(AntiAlias=True, Color=col((180, 170, 110), 0.85)))
    c.drawRect(skia.Rect.MakeLTRB(-60, -90, 60, 90), skia.Paint(AntiAlias=True, Color=col((230, 240, 250), 0.7), Style=skia.Paint.kStroke_Style, StrokeWidth=5))
    c.restore()


# ================================================================ T119 Antikythera
def _gear(c, x, y, r, teeth, ang, color, a, w=6):
    pth = skia.Path()
    for i in range(teeth * 2 + 1):
        k = i / (teeth * 2); rr = r + (10 if i % 2 else 0)
        aa = ang + k * math.tau
        (pth.moveTo if i == 0 else pth.lineTo)(x + rr * math.cos(aa), y + rr * math.sin(aa))
    st = skia.Paint(AntiAlias=True, Color=col(color, a), Style=skia.Paint.kStroke_Style, StrokeWidth=w)
    c.drawPath(pth, st)
    c.drawCircle(x, y, r * 0.25, st)
    for k in range(4):
        aa = ang + k * math.pi / 2
        c.drawLine(x + r * 0.25 * math.cos(aa), y + r * 0.25 * math.sin(aa), x + r * 0.85 * math.cos(aa), y + r * 0.85 * math.sin(aa), st)


@E.scene("antikythera")
def antikythera(c, t, u, p):
    """mode 'seabed': a diver in a brass helmet over an ancient wreck — amphorae, a toppled bronze statue, and a
    green corroded lump in the sand (glows when `find`). mode 'lump': close-up of the corroded fragment with
    gears showing through cracks (`xray` in [0,1] reveals the hidden gear train in cyan). mode 'model': the
    rebuilt mechanism — interlocking gears turning, a sun and moon pointer sweeping a dial, an eclipse."""
    mode = p.get("mode", "seabed")
    if mode == "seabed":
        S.sky(c, [(0.0, (30, 90, 110)), (0.6, (14, 46, 60)), (1.0, (6, 20, 28))])
        S.rays(c, CX, -100, (160, 230, 240), 0.12, t, n=7)
        _fill(c, [(0, 1380), (W, 1340), (W, H), (0, H)], (70, 70, 56))
        for i, (ax, ay, rot) in enumerate([(180, 1420, 20), (300, 1460, -70), (820, 1410, 60), (940, 1470, 10)]):
            c.save(); c.translate(ax, ay); c.rotate(rot)
            c.drawOval(skia.Rect.MakeLTRB(-40, -90, 40, 70), skia.Paint(AntiAlias=True, Color=col((120, 80, 56), 0.95)))
            c.drawRect(skia.Rect.MakeLTRB(-14, -130, 14, -80), skia.Paint(AntiAlias=True, Color=col((120, 80, 56), 0.95)))
            c.restore()
        S.silo(c, lambda cc: S.pose_curl(cc, (620, 1400), 0.8, 0), tint=(40, 60, 50), rim=(150, 220, 200), rim_a=0.4)   # toppled statue
        if p.get("find"):
            S.glow(c, 470, 1460, 80, (120, 255, 200), 0.6)
        S.blob(c, 470, 1460, 46, 30, (50, 110, 80), 0.95)
        if p.get("diver", True):
            dx = lerp(300, 520, seg(u, 0, 4)); dy = 980 + 20 * math.sin(u)
            def diver(cc):
                S.rig.figure(cc, (dx, dy), s=0.75, t=u, facing=1, lean=50, glow=False,
                             hands=((dx + 150, dy + 200), (dx + 120, dy + 160)), feet=((dx - 170, dy + 60), (dx - 150, dy + 20)))
                cc.drawCircle(dx + 60, dy - 130, 70, _wpaint())
            S.silo(c, diver, tint=(20, 30, 34), rim=(200, 170, 110), rim_a=0.6)
            S.glow(c, dx + 75, dy - 130, 30, (180, 230, 240), 0.5)
        S.motes(c, t, 50, (200, 240, 240), 0.3, speed=40)
        return
    if mode == "lump":
        S.sky(c, [(0.0, (14, 16, 20)), (1.0, (6, 6, 8))])
        S.glow(c, CX, 960, 520, (60, 90, 90), 0.4)
        lump = skia.Path(); lump.moveTo(260, 700); lump.cubicTo(500, 560, 840, 640, 860, 900); lump.cubicTo(900, 1200, 700, 1340, 420, 1300)
        lump.cubicTo(200, 1260, 160, 900, 260, 700); lump.close()
        c.drawPath(lump, skia.Paint(AntiAlias=True, Color=col((60, 100, 80), 1.0)))
        c.save(); c.clipPath(lump, doAntiAlias=True)
        xr = p.get("xray", 0.0)
        for i, (gx, gy, r) in enumerate([(450, 900, 160), (680, 1000, 110), (560, 1170, 80), (360, 1140, 60)]):
            _gear(c, gx, gy, r, 20 + i * 8, u * (0.2 if i % 2 else -0.2), (70, 130, 100), 0.6)
            if xr > 0.01:
                _gear(c, gx, gy, r, 20 + i * 8, u * (0.2 if i % 2 else -0.2), (150, 240, 255), xr, w=4)
        c.restore()
        if xr > 0.01:
            S.soft_rect(c, 0, 0, W, H, (40, 120, 160), 0.12 * xr)
        return
    S.sky(c, [(0.0, (20, 16, 12)), (1.0, (8, 6, 4))])                                                  # 'model'
    S.glow(c, CX, 900, 560, (255, 200, 120), 0.3)
    c.drawCircle(CX, 820, 330, skia.Paint(AntiAlias=True, Color=col((200, 150, 80), 0.9), Style=skia.Paint.kStroke_Style, StrokeWidth=12))
    for k in range(12):
        aa = k * math.tau / 12
        _ln(c, CX + 300 * math.cos(aa), 820 + 300 * math.sin(aa), CX + 330 * math.cos(aa), 820 + 330 * math.sin(aa), (200, 150, 80), 6)
    sa = u * 0.5; ma = u * 1.4
    _ln(c, CX, 820, CX + 260 * math.cos(sa), 820 + 260 * math.sin(sa), GOLD, 8)
    S.glow(c, CX + 260 * math.cos(sa), 820 + 260 * math.sin(sa), 40, GOLD, 0.9)
    _ln(c, CX, 820, CX + 200 * math.cos(ma), 820 + 200 * math.sin(ma), (220, 220, 240), 6)
    c.drawCircle(CX + 200 * math.cos(ma), 820 + 200 * math.sin(ma), 26, skia.Paint(AntiAlias=True, Color=col((230, 230, 245), 0.95)))
    ecl = p.get("eclipse", 0.0)
    if ecl > 0.01:                                                       # sun disc covered by the moon
        k = smooth(seg(u, 0.5, 3.0)) * ecl
        S.glow(c, CX, 820, 120, GOLD, 0.6); c.drawCircle(CX, 820, 60, skia.Paint(AntiAlias=True, Color=col(GOLD)))
        c.drawCircle(lerp(CX - 140, CX, k), 820, 60, skia.Paint(AntiAlias=True, Color=col((14, 10, 8))))
    for i, (gx, gy, r) in enumerate([(300, 1350, 150), (560, 1300, 110), (760, 1420, 140), (480, 1550, 80), (880, 1220, 70)]):
        _gear(c, gx, gy, r, 24 + i * 6, u * (0.6 if i % 2 else -0.6) * (150 / r), (210, 160, 90), 0.9)


# ================================================================ T120 Chernobyl volunteers
@E.scene("reactor")
def reactor(c, t, u, p):
    """mode 'outside': the wrecked reactor building at night, a glowing open core with a column of light and
    smoke. mode 'basement': a flooded concrete corridor under the reactor — knee-deep black water with
    reflections, pipes along the walls, a big valve wheel; three men wade in with torches (`n_men`), a torch
    flickers (`flicker`); `turn` in [0,1] spins the wheel and lowers the water (`drain`)."""
    mode = p.get("mode", "basement")
    if mode == "outside":
        S.sky(c, [(0.0, (8, 10, 18)), (1.0, (24, 22, 30))])
        S.glow(c, CX, 900, 500, (120, 200, 255), 0.25)
        _ln(c, CX, 940, CX, 0, (170, 220, 255), 120, 0.25, blur=60, add=True)                           # light column
        for i in range(10):
            S.blob(c, CX + 60 * math.sin(u * 0.5 + i), 900 - ((u * 60 + i * 90) % 900), 140, 80, (60, 60, 70), 0.4, blur=30)
        def bldg(cc):
            cc.drawRect(skia.Rect.MakeLTRB(120, 980, 960, 1500), _wpaint())
            pth = skia.Path(); pth.moveTo(380, 980); pth.lineTo(450, 880); pth.lineTo(520, 960); pth.lineTo(620, 860); pth.lineTo(700, 980); pth.close()
            cc.drawPath(pth, _wpaint())
            cc.drawRect(skia.Rect.MakeLTRB(760, 640, 820, 1000), _wpaint())                               # vent stack
        S.silo(c, bldg, tint=(18, 18, 24), rim=(150, 210, 255), rim_a=0.5)
        _fill(c, [(420, 980), (660, 980), (620, 1060), (460, 1060)], (200, 240, 255), 0.6, blur=10, add=True)   # the open core
        S.soft_rect(c, 0, 1500, W, H, (10, 10, 14), 1.0)
        S.motes(c, t, 40, (255, 170, 90), 0.4, speed=30)
        return
    S.sky(c, [(0.0, (14, 14, 16)), (1.0, (6, 6, 8))])
    _fill(c, [(0, 300), (W, 300), (CX + 150, 820), (CX - 150, 820)], (40, 40, 42))                       # ceiling in perspective
    _fill(c, [(0, 300), (CX - 150, 820), (CX - 150, 1200), (0, 1700)], (30, 30, 32))
    _fill(c, [(W, 300), (CX + 150, 820), (CX + 150, 1200), (W, 1700)], (34, 34, 36))
    for i in range(4):                                                   # pipes along the walls
        k = i / 4.0
        _ln(c, 0, 520 + i * 90, CX - 150, 860 + i * 40, (70, 64, 58), 18 - 3 * i, 0.9)
        _ln(c, W, 560 + i * 90, CX + 150, 870 + i * 40, (70, 64, 58), 18 - 3 * i, 0.9)
    vx, vy = CX + 250, 900
    turn = p.get("turn", 0.0)
    c.save(); c.translate(vx, vy); c.rotate(turn * 300)
    st = skia.Paint(AntiAlias=True, Color=col((150, 40, 30), 1.0), Style=skia.Paint.kStroke_Style, StrokeWidth=14)
    c.drawCircle(0, 0, 90, st)
    for k in range(3):
        c.rotate(60); c.drawLine(-90, 0, 90, 0, st)
    c.restore()
    wl = 1180 + 200 * smooth(p.get("drain", 0.0))                       # the water surface
    _fill(c, [(0, wl + 200), (CX - 150, wl), (CX + 150, wl), (W, wl + 200), (W, H), (0, H)], (8, 12, 16), 0.95)
    for i in range(10):
        _ln(c, 100 + i * 90, wl + 80 + 10 * math.sin(u * 2 + i), 160 + i * 90, wl + 80 + 10 * math.sin(u * 2 + i), (120, 150, 170), 3, 0.4)
    n = p.get("n_men", 3)
    fl = p.get("flicker", 0.0)
    for k in range(n):
        x = (0.32 + 0.18 * k) * W; y = wl + 140 - 30 * k; s = 0.75 - 0.12 * k
        on = 1.0 if (fl == 0 or k != 1 or math.sin(u * 23) > -0.3) else 0.1
        S.glow(c, x + 60 * s, y - 230 * s, 200 * s, (240, 230, 190), 0.35 * on)
        _fill(c, [(x + 60 * s, y - 230 * s), (vx - 120, vy - 150), (vx + 120, vy + 150)], (240, 230, 190), 0.06 * on, blur=20, add=True)
        def man(cc, x=x, y=y, s=s):
            S.rig.figure(cc, (x, y - 170 * s), s=s, t=u + k, facing=1, glow=False, lean=10,
                         hands=((x + 70 * s, y - 230 * s), (x + 40 * s, y - 120 * s)), feet=((x - 30 * s, y), (x + 30 * s, y)))
        S.silo(c, man, tint=(12, 12, 16), rim=(240, 230, 190), rim_a=0.5 * on + 0.1)
        S.soft_rect(c, x - 120 * s, y - 40 * s, x + 120 * s, y + 30, (8, 12, 16), 0.9)                 # legs under the water
    S.motes(c, t, 40, (200, 230, 255), 0.18, speed=10)


# ================================================================ T121 Tunguska
@E.scene("tunguska")
def tunguska(c, t, u, p):
    """Siberian taiga at morning. `ball` in [0,1] streaks a fireball across the sky; `blast` in [0,1] whites out
    the frame and knocks the forest flat radially from the blast point (trees rotate away); `aerial` shows the
    flattened forest from above as a butterfly of fallen trunks around a standing centre; `chair` puts a man
    on a porch being thrown from his chair by the shock (the beat `actor` is drawn tumbling)."""
    if p.get("aerial"):
        S.sky(c, [(0.0, (60, 70, 56)), (1.0, (46, 52, 40))])
        r = np.random.RandomState(1)
        cx_, cy_ = CX, 960
        for i in range(700):
            a_ = r.uniform(0, math.tau); d = r.uniform(60, 900)
            x = cx_ + d * math.cos(a_); y = cy_ + d * math.sin(a_) * 0.8
            L_ = 34
            _ln(c, x, y, x + L_ * math.cos(a_), y + L_ * math.sin(a_) * 0.8, (30, 26, 20), 4, 0.85)
        for i in range(30):                                              # the eerie standing 'telegraph pole' trees at centre
            c.drawCircle(cx_ + r.uniform(-60, 60), cy_ + r.uniform(-50, 50), 6, skia.Paint(AntiAlias=True, Color=col((20, 16, 12))))
        S.glow(c, cx_, cy_, 200, (255, 200, 140), 0.15)
        return
    E.stage(c, "DAWN", t=t)
    blast = p.get("blast", 0.0); ball = p.get("ball", 0.0)
    bx, by = W * 0.7, 900
    if ball > 0.01:
        k = smooth(seg(u, 0, 3.0)) * ball
        fx, fy = lerp(-100, bx, k), lerp(200, by, k)
        for j in range(12):
            S.glow(c, lerp(fx, -100, j / 12.0), lerp(fy, 200, j / 12.0), 80 - 5 * j, (255, 200, 140), 0.5 * (1 - j / 12.0))
        S.glow(c, fx, fy, 120, (255, 250, 220), 0.9)
    _hills(c, 1150, 30, 0.004, (30, 36, 34))
    r = np.random.RandomState(3)
    for i in range(46):                                                  # taiga trees
        x = r.uniform(-40, W + 40); base = r.uniform(1180, 1700); hgt = r.uniform(180, 380) * (base / 1500)
        d = (x - bx); ang = clamp(blast * 1.4 - abs(d) / 3000) * (80 if d > 0 else -80)
        c.save(); c.translate(x, base); c.rotate(ang)
        _fill(c, [(-hgt * 0.18, 0), (0, -hgt), (hgt * 0.18, 0)], (12, 18, 16), 1.0)
        c.restore()
    S.soft_rect(c, 0, 1700, W, H, (10, 14, 12), 1.0)
    if p.get("chair"):
        _actor(c, t, u, p.get("actor"))
    if blast > 0.01:
        k = smooth(seg(u, 0.0, 0.25)) * (1 - smooth(seg(u, 0.4, 2.0)))
        S.soft_rect(c, 0, 0, W, H, (255, 250, 230), 0.85 * k * blast)
        S.glow(c, bx, by, 600, (255, 220, 160), 0.6 * blast)
        _streaks(c, u, 40, (255, 230, 200), 0.4 * blast * (1 - smooth(seg(u, 0.5, 2.5))), dx=-1.0, dy=0.1, ln=200, speed=2200, w=4)


# ================================================================ T122 Christmas truce
@E.scene("trenches")
def trenches(c, t, u, p):
    """A frozen No Man's Land at night / dawn between two trench lines with sandbags and barbed wire. `candles`
    lines the far parapet with small lit trees; `sing` draws faint music motes rising from both lines; `meet`
    in [0,1] walks soldiers from both sides into the middle to shake hands; `ball` adds a kicked football;
    `dawn` warms the light."""
    dawn = p.get("dawn", 0.0)
    E.stage(c, "DAWN" if dawn > 0.5 else "STORM", t=t)
    if dawn < 0.5:
        S.motes(c, t, 60, (240, 244, 255), 0.6, y1=900, speed=0)
    _fill(c, [(0, 1000), (W, 980), (W, H), (0, H)], (190, 196, 208) if dawn > 0.5 else (90, 96, 112))      # frosted ground
    for y, sc in ((1010, 0.5), (1560, 1.0)):                             # far and near parapets
        for i in range(int(18 / sc)):
            S.blob(c, i * 70 * sc + 20, y + 10 * math.sin(i), 40 * sc, 22 * sc, (50, 46, 40), 0.95)
    for i in range(14):                                                  # barbed wire stakes
        x = 40 + i * 80; y = 1250 + 30 * math.sin(i * 1.3)
        _ln(c, x, y, x, y - 70, (30, 26, 24), 6)
        _ln(c, x, y - 50, x + 80, y - 40 + 10 * math.sin(i), (40, 36, 34), 2, 0.8)
    if p.get("candles"):
        for i in range(6):
            x = 140 + i * 160
            _fill(c, [(x - 22, 990), (x, 930), (x + 22, 990)], (20, 40, 30))
            S.glow(c, x, 950, 30, GOLD, 0.9); S.glow(c, x - 8, 975, 14, GOLD, 0.9)
    if p.get("sing"):
        S.motes(c, t, 30, GOLD, 0.5, y0=600, y1=1000, speed=40, rx=4)
    meet = p.get("meet", 0.0)
    if meet > 0.01:
        k = eout(seg(u, 0, 3.0)) * meet
        for side, xs in ((1, [0.08, 0.18]), (-1, [0.92, 0.82])):
            for j, x in enumerate(xs):
                xx = lerp(x, 0.5 - side * (0.07 + 0.07 * j), k)
                E.actor(c, "walk" if k < 0.95 else "stand", (xx * W, 1290 - 20 * j), 0.62, t + j, facing=side,
                        rim=GOLD if side > 0 else AMBER, rim_a=0.55)
        if k > 0.9:
            S.glow(c, CX, 1160, 60, GOLD, 0.6)
    if p.get("ball"):
        bx = CX + 260 * math.sin(u * 1.6); by = 1380 - abs(math.sin(u * 3.2)) * 200
        c.drawCircle(bx, by, 22, skia.Paint(AntiAlias=True, Color=col((200, 170, 120))))
        for j, x in enumerate([0.2, 0.4, 0.62, 0.8]):
            E.actor(c, "walk", (x * W + 40 * math.sin(u + j), 1390 + 20 * (j % 2)), 0.55, t * 1.4 + j, facing=1 if j % 2 else -1,
                    rim=GOLD, rim_a=0.5)
    _actor(c, t, u, p.get("actor"))


# ================================================================ T123 Clive Wearing
@E.scene("memory")
def memory(c, t, u, p):
    """A quiet room with a grand piano by a window. mode 'piano': the man plays (hands moving, gold notes rise).
    mode 'diary': an open notebook — lines appear one by one and get crossed out (`erase` loop of `period` s).
    mode 'hug': the wife enters through the door and he springs up to embrace her (`hug` in [0,1]).
    mode 'fade': his figure with memories as small lit frames that dissolve every few seconds."""
    mode = p.get("mode", "piano")
    S.sky(c, [(0.0, (40, 34, 40)), (1.0, (16, 14, 18))])
    if mode == "diary":
        S.glow(c, CX, 900, 600, (255, 230, 180), 0.25)
        c.save(); c.translate(CX, 1000); c.rotate(-4)
        c.drawRect(skia.Rect.MakeLTRB(-420, -480, 420, 480), skia.Paint(AntiAlias=True, Color=col((236, 228, 210))))
        _ln(c, 0, -480, 0, 480, (180, 170, 150), 4)
        per = p.get("period", 1.4); n = int(u / per) + 1
        for i in range(min(n, 12)):
            y = -400 + i * 70
            for side in (-1, 1):
                if side == 1 or i < n - 6:
                    pass
            w = 300 if i % 3 else 220
            _ln(c, 60, y, 60 + w, y, (40, 40, 60), 6, 0.9)
            _ln(c, -380, y, -380 + w, y, (40, 40, 60), 6, 0.9)
            if i < n - 1:                                                # crossed out
                _ln(c, 40, y - 10, 70 + w, y + 10, (170, 40, 40), 5, 0.9); _ln(c, -400, y - 10, -370 + w, y + 10, (170, 40, 40), 5, 0.9)
        c.restore()
        return
    S.soft_rect(c, 640, 300, 980, 900, (90, 110, 140), 0.55)                                                    # window
    S.rays(c, 810, 300, (220, 230, 255), 0.10, t, n=5)
    S.soft_rect(c, 0, 1400, W, H, (24, 20, 22), 1.0)
    def piano(cc):
        pth = skia.Path(); pth.moveTo(180, 1150); pth.lineTo(760, 1150); pth.cubicTo(900, 1150, 900, 1000, 760, 980)
        pth.lineTo(180, 1020); pth.close(); cc.drawPath(pth, _wpaint())
        cc.drawRect(skia.Rect.MakeLTRB(180, 1140, 760, 1200), _wpaint())
        for lx in (220, 700):
            cc.drawRect(skia.Rect.MakeLTRB(lx, 1190, lx + 24, 1400), _wpaint())
        cc.drawLine(300, 1020, 560, 820, skia.Paint(Color=col(WHITE), StrokeWidth=10))                        # lid prop
    if mode != "fade":
        S.silo(c, piano, tint=(10, 10, 12), rim=(220, 230, 255), rim_a=0.45)
    if mode == "piano":
        def player(cc):
            S.rig.figure(cc, (260, 1240), s=0.7, t=u, facing=1, glow=False, lean=12,
                         hands=((360 + 30 * math.sin(u * 7), 1160), (420 + 30 * math.sin(u * 6 + 1), 1165)),
                         feet=((300, 1400), (330, 1400)))
        S.silo(c, player, tint=(12, 12, 14), rim=GOLD, rim_a=0.6)
        r = np.random.RandomState(6)
        for i in range(14):
            k = (u * 0.35 + i / 14.0) % 1.0
            x = 400 + r.uniform(-80, 300) + 40 * math.sin(k * 6 + i); y = lerp(1120, 400, k)
            S.glow(c, x, y, 18, GOLD, 0.8 * (1 - k)); _ln(c, x + 8, y, x + 8, y - 40, GOLD, 3, 0.8 * (1 - k))
        return
    if mode == "hug":
        hg = p.get("hug", 0.0); k = eout(seg(u, 0.5, 2.5)) * hg
        S.soft_rect(c, 900, 700, 1040, 1400, (255, 220, 170), 0.45)                                           # open door
        E.actor(c, "walk" if k < 0.95 else "stand", (lerp(970, 640, k), 1250), 0.66, t, facing=-1, rim=GOLD, rim_a=0.6)
        E.actor(c, "stand", (lerp(300, 520, k), 1250), 0.72, t, facing=1, rim=GOLD, rim_a=0.6, arms_up=0.6 * k)
        if k > 0.9:
            S.glow(c, 580, 1050, 160, GOLD, 0.35)
        return
    E.actor(c, "stand", (CX, 1260), 0.8, t, facing=1, rim=COLD, rim_a=0.5)                                    # 'fade'
    for i in range(6):
        a_ = i * math.tau / 6 + u * 0.3; fx = CX + 330 * math.cos(a_); fy = 760 + 220 * math.sin(a_)
        life = (u * 0.5 + i / 6.0) % 1.0
        al = clamp(1 - abs(life - 0.4) / 0.4)
        S.soft_rect(c, fx - 70, fy - 50, fx + 70, fy + 50, (255, 220, 170), 0.5 * al)
        S.glow(c, fx, fy, 70, GOLD, 0.3 * al)


# ================================================================ T124 USS Indianapolis
@E.scene("ship_sink")
def ship_sink(c, t, u, p):
    """A heavy cruiser at night. `hit` in [0,1] flashes torpedo explosions at the bow; `sink` in [0,1] lists the
    ship and slides it under, bow first; `men` scatters heads and life-jackets on the water (`men` = count)
    with shark fins circling (`fins`); `sun` turns it into the burning day; `plane` adds a patrol plane overhead."""
    day = p.get("sun", 0.0)
    E.stage(c, "DUSK" if day > 0.5 else "STORM", t=t)
    if day > 0.5:
        S.glow(c, W * 0.7, 380, 220, (255, 240, 200), 0.8)
    hz = 980
    _fill(c, [(0, hz), (W, hz), (W, H), (0, H)], (20, 34, 48) if day < 0.5 else (40, 80, 100))
    for i in range(18):
        y = hz + 20 + i * i * 3
        _ln(c, 0, y + 6 * math.sin(u + i), W, y + 6 * math.sin(u * 1.2 + i), (120, 150, 170), 2, 0.15)
    sink = p.get("sink", -1.0)
    if sink >= 0:
        k = smooth(sink) if sink < 0.99 else 1.0
        sx, sy = CX, hz + 40 + 260 * k
        def ship(cc):
            cc.save(); cc.translate(sx, sy); cc.rotate(-14 * k)
            hull = skia.Path(); hull.moveTo(-540, -30); hull.lineTo(560, -60); hull.lineTo(600, -70)
            hull.lineTo(520, 40); hull.lineTo(-500, 40); hull.close()
            cc.drawPath(hull, _wpaint())
            wp = _wpaint()
            cc.drawRect(skia.Rect.MakeLTRB(-180, -110, 200, -40), wp)                                   # deckhouse
            br = skia.Path(); br.moveTo(80, -110); br.lineTo(200, -110); br.lineTo(180, -200); br.lineTo(100, -200); br.close(); cc.drawPath(br, wp)   # bridge
            for fx in (-110, -10):                                                                      # raked funnels
                f = skia.Path(); f.moveTo(fx, -110); f.lineTo(fx + 50, -110); f.lineTo(fx + 30, -230); f.lineTo(fx - 20, -230); f.close(); cc.drawPath(f, wp)
            ln = skia.Paint(AntiAlias=True, Color=col(WHITE), StrokeWidth=7, Style=skia.Paint.kStroke_Style)
            cc.drawLine(140, -200, 130, -330, ln); cc.drawLine(-250, -40, -260, -250, ln)                  # masts
            for gx, d in ((300, 1), (420, 1), (-330, -1)):                                               # turrets + guns
                cc.drawRoundRect(skia.Rect.MakeLTRB(gx - 45, -95 + (gx > 0) * -10, gx + 45, -40), 14, 14, wp)
                cc.drawLine(gx, -75, gx + d * 120, -95, ln)
            cc.restore()
        S.silo(c, ship, tint=(18, 20, 26), rim=AMBER, rim_a=0.4)
        _fill(c, [(0, hz + 40), (W, hz + 40), (W, H), (0, H)], (20, 34, 48), 0.55 * k)                 # water closing over
    hit = p.get("hit", 0.0)
    if hit > 0.01:
        for j, (hx, t0) in enumerate(((CX + 380, 0.3), (CX + 120, 1.0))):
            a_ = clamp(1 - abs(u - t0) / 0.6) * hit
            S.glow(c, hx, hz - 20, 260 * a_, (255, 160, 70), 0.9 * a_); S.glow(c, hx, hz - 20, 90 * a_, (255, 250, 220), a_)
            for i in range(10):
                S.blob(c, hx + (i - 5) * 30, hz - 40 - 300 * a_ * abs(math.sin(i)), 30, 60, (230, 240, 250), 0.5 * a_)
        S.flash(c, clamp(1 - abs(u - 0.3) / 0.15) * 0.5 * hit)
    nm = p.get("men", 0)
    r = np.random.RandomState(12)
    for i in range(nm):
        x = r.uniform(60, W - 60); y = r.uniform(hz + 60, H - 300); s = 0.5 + 0.5 * (y - hz) / (H - hz)
        bob = 6 * math.sin(u * 2 + i)
        c.drawCircle(x, y + bob, 18 * s, skia.Paint(AntiAlias=True, Color=col((14, 14, 18))))
        S.soft_rect(c, x - 26 * s, y + bob + 14 * s, x + 26 * s, y + bob + 30 * s, (190, 140, 60), 0.85)    # kapok life-jacket
    for j in range(p.get("fins", 0)):
        a_ = u * 0.8 + j * math.tau / max(1, p["fins"]); fx = CX + 380 * math.cos(a_); fy = 1400 + 160 * math.sin(a_)
        _fill(c, [(fx - 30, fy), (fx + 6, fy - 70), (fx + 30, fy)], (10, 12, 16))
        _ln(c, fx - 60, fy + 4, fx + 40, fy + 4, (180, 200, 220), 3, 0.5)
    if p.get("plane"):
        S.airplane(c, lerp(-100, W + 100, seg(u, 0, 4.5)), 380, 0.35, 0.0, u)
    _actor(c, t, u, p.get("actor"))


# ================================================================ T125 Radium Girls
@E.scene("radium")
def radium(c, t, u, p):
    """A 1920s dial-painting studio: long tables, rows of women bent over watch dials under the windows.
    mode 'room': the wide shot (`dark` in [0,1] turns the lights off and everything painted glows green).
    mode 'brush': extreme close-up — a fine brush, its tip shaped between the lips (`lip` in [0,1]), and a dial
    with glowing numerals. mode 'court': a courtroom with the women standing before the bench."""
    mode = p.get("mode", "room"); dark = p.get("dark", 0.0)
    GREEN = (150, 255, 160)
    if mode == "brush":
        S.sky(c, [(0.0, lerp3((60, 50, 40), (6, 8, 6), dark)), (1.0, lerp3((24, 20, 16), (2, 3, 2), dark))])
        c.save(); c.translate(CX, 1300)                                  # the dial
        c.drawCircle(0, 0, 300, skia.Paint(AntiAlias=True, Color=col(lerp3((230, 220, 200), (20, 24, 20), dark))))
        for k in range(12):
            a_ = k * math.tau / 12 - math.pi / 2
            S.glow(c, 240 * math.cos(a_), 240 * math.sin(a_), 30, GREEN, 0.3 + 0.6 * dark)
            c.drawCircle(240 * math.cos(a_), 240 * math.sin(a_), 12, skia.Paint(AntiAlias=True, Color=col(GREEN, 0.9)))
        c.restore()
        lip = p.get("lip", 0.0)
        def face(cc):                                                    # profile of lips at the top
            pth = skia.Path(); pth.moveTo(W + 40, 200); pth.lineTo(760, 240); pth.cubicTo(700, 300, 740, 360, 700, 420)
            pth.cubicTo(680, 450, 720, 480, 700, 520); pth.cubicTo(740, 600, 800, 640, W + 40, 700); pth.close(); cc.drawPath(pth, _wpaint())
        S.silo(c, face, tint=(30, 24, 22), rim=GREEN if dark > 0.5 else AMBER, rim_a=0.5)
        bx = lerp(560, 690, lip); by = lerp(1100, 480, lip)
        _ln(c, bx, by, bx - 300, by + 500, (120, 80, 50), 12)
        _ln(c, bx, by, bx + 20, by - 30, GREEN, 6, 1.0); S.glow(c, bx + 10, by - 15, 40, GREEN, 0.6)
        if lip > 0.5:
            S.glow(c, 705, 470, 60, GREEN, 0.4 * lip)
        return
    if mode == "court":
        S.sky(c, [(0.0, (46, 36, 30)), (1.0, (20, 16, 14))])
        S.soft_rect(c, 260, 520, 820, 900, (80, 56, 40), 0.9); S.glow(c, CX, 400, 300, (255, 220, 170), 0.3)
        E.actor(c, "stand", (CX, 860), 0.5, t, facing=1, rim=GOLD, rim_a=0.4)
        for j, x in enumerate([0.22, 0.38, 0.62, 0.78]):
            E.actor(c, "stand", (x * W, 1380), 0.66, t + j, facing=1, rim=GREEN, rim_a=0.55, fear=0.2)
            S.glow(c, x * W, 1140, 60, GREEN, 0.25)
        return
    S.sky(c, [(0.0, lerp3((70, 60, 50), (4, 6, 4), dark)), (1.0, lerp3((30, 26, 22), (2, 2, 2), dark))])
    for wx in (120, 420, 720):
        S.soft_rect(c, wx, 260, wx + 220, 700, lerp3((200, 200, 180), (10, 14, 18), dark), 0.6)
    for row, (y, s) in enumerate(((980, 0.55), (1300, 0.8))):
        S.soft_rect(c, 0, y + 40 * s, W, y + 70 * s, lerp3((80, 60, 40), (8, 10, 8), dark), 1.0)
        for j in range(4 if row else 5):
            x = (j + 0.5) / (4 if row else 5) * W
            def girl(cc, x=x, y=y, s=s):
                S.rig.figure(cc, (x, y - 20 * s), s=s, t=u + j, facing=1, lean=24, glow=False,
                             hands=((x + 70 * s, y + 30 * s), (x + 90 * s, y + 20 * s)), feet=((x - 20 * s, y + 140 * s), (x + 20 * s, y + 140 * s)))
            S.silo(c, girl, tint=(14, 14, 12), rim=GREEN if dark > 0.5 else AMBER, rim_a=0.5)
            S.glow(c, x + 90 * s, y + 30 * s, 24 * s + 20 * dark, GREEN, 0.5 + 0.4 * dark)
            if dark > 0.5:                                               # glowing lips, nails, teeth
                S.glow(c, x + 20 * s, y - 190 * s, 22, GREEN, 0.7)
    S.motes(c, t, 40, GREEN, 0.15 + 0.3 * dark)


# ================================================================ T126 Jean-Dominique Bauby
AR_LETTERS = "ا ب ت ث ج ح خ د ذ ر ز س ش ص ض ط ظ ع غ ف ق ك ل م ن ه و ي".split()


@E.scene("blink")
def blink(c, t, u, p):
    """mode 'eye': an extreme close-up of one eye — the lid closes in a slow blink every `period` s; around it,
    letters of the alphabet light up one by one as they are read aloud, and the one chosen at the blink turns
    gold and flies into a growing line of text (abstract gold strokes, not words). mode 'bed': a hospital room,
    the man in bed propped up, the helper beside him holding a letter board."""
    mode = p.get("mode", "eye")
    if mode == "bed":
        S.sky(c, [(0.0, (40, 46, 56)), (1.0, (16, 18, 24))])
        S.soft_rect(c, 640, 300, 960, 800, (180, 200, 220), 0.35); S.rays(c, 800, 300, (220, 230, 255), 0.1, t, n=5)
        def bed(cc):
            cc.drawRect(skia.Rect.MakeLTRB(120, 1180, 760, 1280), _wpaint()); cc.drawRect(skia.Rect.MakeLTRB(120, 980, 150, 1440), _wpaint())
            for lx in (140, 740):
                cc.drawRect(skia.Rect.MakeLTRB(lx, 1280, lx + 20, 1440), _wpaint())
            S.rig.figure(cc, (300, 1140), s=0.7, t=0, facing=1, lean=-25, glow=False, hands=((380, 1170), (420, 1175)),
                         feet=((600, 1180), (640, 1180)), eyes=0.6)
        S.silo(c, bed, tint=(14, 14, 18), rim=COLD, rim_a=0.5)
        E.actor(c, "stand", (880, 1300), 0.72, t, facing=-1, rim=GOLD, rim_a=0.55)
        S.soft_rect(c, 700, 1000, 820, 1140, (236, 228, 210), 0.9)                                     # letter board
        return
    S.sky(c, [(0.0, (30, 22, 22)), (1.0, (10, 8, 8))])
    ex, ey = CX, 760
    per = p.get("period", 2.0); ph = (u % per) / per
    lid = clamp(1 - abs(ph - 0.85) / 0.1)                                # 1 = closed
    S.blob(c, ex, ey, 380, 220, (170, 120, 100), 0.9, blur=30)                                         # skin
    c.save(); eye = skia.Path(); eye.moveTo(ex - 300, ey); eye.quadTo(ex, ey - 200 * (1 - lid) - 4, ex + 300, ey)
    eye.quadTo(ex, ey + 170 * (1 - lid) + 4, ex - 300, ey); c.clipPath(eye, doAntiAlias=True)
    c.drawPaint(skia.Paint(Color=col((236, 232, 226))))
    c.drawCircle(ex + 20 * math.sin(u * 0.7), ey, 110, skia.Paint(AntiAlias=True, Color=col((70, 100, 120))))
    c.drawCircle(ex + 20 * math.sin(u * 0.7), ey, 50, skia.Paint(AntiAlias=True, Color=col((8, 8, 10))))
    S.glow(c, ex - 30, ey - 40, 22, WHITE, 0.8)
    c.restore()
    _ln(c, ex - 300, ey, ex + 300, ey, (60, 40, 34), 6, 0.6 * lid)
    n = len(AR_LETTERS); cur = int(u * 3.2) % n
    row = AR_LETTERS[(cur // 10) * 10:(cur // 10) * 10 + 10]
    for i, ch in enumerate(row):                                         # the letters, read aloud one by one (right to left)
        lx = W - 130 - i * 92; ly = 1160 + 26 * math.sin(i * 0.6)
        on = (i == cur % 10)
        S.N.text(c, ch, lx, ly, 96 if on else 70, GOLD if on else PAPER, 1.0 if on else 0.35, wt="Bold")
    words = int(u / per)
    for k in range(min(words, 8)):                                       # the line of the book growing
        _ln(c, 860 - k * 90, 1560, 800 - k * 90, 1560, GOLD, 10, 0.8)


# ================================================================ T127 Halifax explosion
@E.scene("harbour")
def harbour(c, t, u, p):
    """A wartime harbour at morning: town on the hill, piers, two ships. `burn` in [0,1] sets the munitions ship
    smoking and burning; `crowd` lines the waterfront with onlookers; `boom` in [0,1] = the explosion (white-out,
    a mushroom of smoke, shock ring); mode 'office': a railway telegraph office — the operator at the key, a
    clock, the window showing the burning ship (`tap` pulses the key with sparks of morse)."""
    mode = p.get("mode", "harbour")
    if mode == "office":
        S.sky(c, [(0.0, (46, 36, 30)), (1.0, (20, 16, 14))])
        S.soft_rect(c, 560, 360, 1000, 820, (90, 110, 130), 0.6)
        S.glow(c, 800, 680, 120, (255, 140, 60), 0.6); S.blob(c, 800, 560, 90, 140, (60, 56, 60), 0.7, blur=20)  # burning ship seen through window
        c.drawCircle(240, 520, 90, skia.Paint(AntiAlias=True, Color=col((230, 220, 200))))                       # clock
        _ln(c, 240, 520, 240, 450, (20, 20, 20), 8); _ln(c, 240, 520, 290, 540, (20, 20, 20), 6)
        S.soft_rect(c, 0, 1180, W, 1260, (70, 50, 36), 1.0)                                                      # desk
        def op(cc):
            S.rig.figure(cc, (380, 1150), s=0.85, t=u, facing=1, lean=22, glow=False,
                         hands=((560, 1160 - 14 * abs(math.sin(u * 9))), (520, 1170)), feet=((360, 1450), (420, 1450)), fear=0.4)
        S.silo(c, op, tint=(14, 12, 12), rim=AMBER, rim_a=0.6)
        if p.get("tap"):
            on = math.sin(u * 9) > 0.2
            S.glow(c, 570, 1170, 40, GOLD, 0.8 if on else 0.1)
            r = np.random.RandomState(2)
            for i in range(12):
                k = (u * 0.6 + i / 12.0) % 1.0
                S.N.text(c, "·" if i % 3 else "—", lerp(600, 1100, k), 1120 - 60 * math.sin(i), 56, GOLD, 0.9 * (1 - k), wt="Bold")
        return
    E.stage(c, "DAWN", t=t)
    def town(cc):
        r = np.random.RandomState(4)
        for i in range(24):
            x = i * 48; h = r.uniform(60, 180)
            cc.drawRect(skia.Rect.MakeLTRB(x, 900 - h - (i % 5) * 10, x + 44, 960), _wpaint())
        cc.drawRect(skia.Rect.MakeLTRB(300, 700, 330, 900), _wpaint())                                          # church spire
        sp = skia.Path(); sp.moveTo(290, 700); sp.lineTo(315, 600); sp.lineTo(340, 700); sp.close(); cc.drawPath(sp, _wpaint())
    S.silo(c, town, tint=(36, 34, 40), rim=AMBER, rim_a=0.3)
    _fill(c, [(0, 960), (W, 960), (W, H), (0, H)], (40, 60, 74))
    boom = p.get("boom", 0.0); burn = p.get("burn", 0.0)
    for j, (sx, s) in enumerate(((330, 0.5), (720, 0.55))):
        if boom > 0.5 and j == 1:
            continue
        def ship(cc, sx=sx, s=s):
            hull = skia.Path(); hull.moveTo(sx - 300 * s, 980); hull.lineTo(sx + 300 * s, 980); hull.lineTo(sx + 250 * s, 1050); hull.lineTo(sx - 260 * s, 1050); hull.close()
            cc.drawPath(hull, _wpaint()); cc.drawRect(skia.Rect.MakeLTRB(sx - 40 * s, 880, sx + 40 * s, 985), _wpaint())
            cc.drawLine(sx - 160 * s, 985, sx - 160 * s, 820, skia.Paint(Color=col(WHITE), StrokeWidth=6)); cc.drawLine(sx + 160 * s, 985, sx + 160 * s, 830, skia.Paint(Color=col(WHITE), StrokeWidth=6))
        S.silo(c, ship, tint=(18, 18, 22), rim=AMBER, rim_a=0.4)
    if burn > 0.01 and boom < 0.5:
        S.glow(c, 740, 990, 140 * burn, (255, 140, 60), 0.8 * burn)
        for i in range(14):
            k = (u * 0.3 + i / 14.0) % 1.0
            S.blob(c, 740 + 60 * math.sin(i + u), lerp(960, 400, k), lerp(50, 160, k), lerp(40, 110, k), (50, 46, 50), 0.6 * burn * (1 - k), blur=20)
    if p.get("crowd"):
        for i in range(12):
            S._mini(c, 80 + i * 84, 1220 + 16 * (i % 2), 0.95, (20, 20, 24), AMBER)
    if boom > 0.01:
        k = smooth(seg(u, 0.0, 2.5))
        S.soft_rect(c, 0, 0, W, H, (255, 250, 236), 0.9 * clamp(1 - u / 0.6) * boom)
        for i in range(30):
            a_ = i * math.tau / 30
            S.blob(c, 740 + 360 * k * math.cos(a_) * 0.8, 700 - 420 * k + 260 * k * math.sin(a_) * 0.5, 150, 110, (90, 84, 86), 0.55 * boom, blur=30)
        S.blob(c, 740, 900 - 200 * k, 120, 300 * k + 40, (80, 76, 80), 0.6 * boom, blur=30)
        c.drawCircle(740, 990, 700 * k, skia.Paint(AntiAlias=True, Color=col((255, 240, 220), 0.4 * (1 - k)), Style=skia.Paint.kStroke_Style, StrokeWidth=12))
    _actor(c, t, u, p.get("actor"))


# ================================================================ T128 Terracotta Army
@E.scene("terracotta")
def terracotta(c, t, u, p):
    """mode 'well': dry farmland, two farmers digging a well; `strike` in [0,1] reveals a clay head in the
    spoil. mode 'pit': the great pit seen down its length — rows of life-size clay soldiers receding to the
    vanishing point, horses at the head (`reveal` in [0,1] uncovers rows from front to back)."""
    mode = p.get("mode", "pit")
    if mode == "mound":                                                  # the emperor's burial mound at dusk
        E.stage(c, "DUSK", t=t)
        S.glow(c, W * 0.3, 640, 240, (255, 190, 120), 0.5)
        _fill(c, [(60, 1200), (300, 760), (780, 760), (1020, 1200)], (40, 34, 30))
        S.forest_trees(c, t, 0, [(9, 700, 790, 18, (24, 30, 24), 0, 21)])
        _fill(c, [(0, 1180), (W, 1180), (W, H), (0, H)], (70, 54, 40))
        for row in range(3):
            for i in range(14):
                S._mini(c, 90 + i * 70, 1330 + row * 70, 0.9, (110, 80, 56), GOLD)
        S.motes(c, t, 30, (255, 210, 160), 0.25)
        return
    if mode == "well":
        E.stage(c, "DUSK", t=t)
        S.glow(c, W * 0.75, 600, 200, (255, 200, 140), 0.6)
        _fill(c, [(0, 1080), (W, 1060), (W, H), (0, H)], (120, 92, 64))
        S.blob(c, CX, 1420, 260, 90, (30, 22, 16), 1.0)                                                  # the well hole
        for k, (fx, fc) in enumerate(((CX - 240, -1), (CX + 220, 1))):
            hip = (fx, 1240)
            def dig(cc, fx=fx, fc=fc):
                sw = math.sin(u * 2.4 + k * 1.5)
                S.rig.figure(cc, (fx, 1240), s=0.8, t=u, facing=-fc, lean=30, glow=False,
                             hands=((fx - fc * 90, 1180 + 60 * sw), (fx - fc * 60, 1160 + 60 * sw)), feet=((fx - 30, 1390), (fx + 30, 1390)))
                cc.drawLine(fx - fc * 80, 1160 + 60 * sw, fx - fc * 160, 1380 + 40 * sw, skia.Paint(AntiAlias=True, Color=col(WHITE), StrokeWidth=10))
            S.silo(c, dig, tint=(26, 18, 14), rim=AMBER, rim_a=0.55)
        st = p.get("strike", 0.0)
        if st > 0.01:
            S.glow(c, CX + 40, 1390, 90, GOLD, 0.5 * st)
            c.drawOval(skia.Rect.MakeLTRB(CX + 5, 1340, CX + 85, 1440), skia.Paint(AntiAlias=True, Color=col((150, 110, 80))))
            _ln(c, CX + 25, 1380, CX + 40, 1380, (60, 40, 30), 4); _ln(c, CX + 52, 1380, CX + 67, 1380, (60, 40, 30), 4)
        return
    S.sky(c, [(0.0, (60, 50, 40)), (1.0, (100, 80, 60))])
    S.rays(c, CX, -200, (255, 220, 170), 0.12, t, n=6)
    vx, vy = CX, 620
    _fill(c, [(0, 700), (W, 700), (W, H), (0, H)], (110, 84, 60))
    for wall in (-1, 1):                                                 # earthen walls between the corridors
        for j in range(3):
            x0 = CX + wall * (120 + 260 * j)
            _fill(c, [(vx + (x0 - vx) * 0.05, vy + 20), (x0, H), (x0 + wall * 70, H), (vx + (x0 + wall * 70 - vx) * 0.05, vy + 20)], (90, 66, 46))
    rev = p.get("reveal", 1.0)
    for row in range(12, -1, -1):                                        # back rows first
        k = row / 12.0; y = lerp(1700, vy + 40, k ** 0.6); s = lerp(1.0, 0.08, k ** 0.6)
        vis = clamp((rev * 14 - row))
        if vis <= 0:
            continue
        body = (150, 112, 82)
        def row_(cc, y=y, s=s):
            for col_ in range(-3, 4):
                x = vx + col_ * 150 * s * 2.0
                cc.drawRoundRect(skia.Rect.MakeLTRB(x - 40 * s, y - 230 * s, x + 40 * s, y - 40 * s), 20 * s, 20 * s, _wpaint())
                cc.drawCircle(x, y - 270 * s, 32 * s, _wpaint())
                cc.drawRect(skia.Rect.MakeLTRB(x - 30 * s, y - 50 * s, x - 8 * s, y), _wpaint()); cc.drawRect(skia.Rect.MakeLTRB(x + 8 * s, y - 50 * s, x + 30 * s, y), _wpaint())
                cc.drawOval(skia.Rect.MakeLTRB(x - 14 * s, y - 320 * s, x + 14 * s, y - 286 * s), _wpaint())   # top-knot
        S.silo(c, row_, a=vis, tint=lerp3((96, 66, 44), (54, 40, 30), k), rim=GOLD, rim_a=0.45 * (1 - k))
    S.motes(c, t, 40, (255, 220, 170), 0.25)


# ================================================================ T129 Typhoid Mary
@E.scene("kitchen")
def kitchen(c, t, u, p):
    """A wealthy 1900s New York kitchen: range, copper pots, steam; the cook at the stove (beat `actor`).
    `sick` in [0,1] draws faint green contagion motes drifting from the food out through the door; mode
    'island': a small cottage alone on an island in the river with the city skyline across the water."""
    if p.get("mode") == "island":
        E.stage(c, p.get("sky", "DUSK"), t=t)
        def city(cc):
            r = np.random.RandomState(8)
            for i in range(30):
                x = i * 38; h = r.uniform(80, 300)
                cc.drawRect(skia.Rect.MakeLTRB(x, 900 - h, x + 34, 920), _wpaint())
        S.silo(c, city, tint=(40, 40, 52), rim=AMBER, rim_a=0.2)
        for i in range(30):
            S.glow(c, (i * 37) % W, 820 + (i * 53) % 80, 6, GOLD, 0.5)
        _fill(c, [(0, 920), (W, 920), (W, H), (0, H)], (36, 50, 64))
        S.blob(c, CX, 1350, 420, 110, (40, 50, 36), 1.0)
        S.hut(c, CX + 60, 1300, 0.55)
        S.forest_trees(c, t, 0, [(4, 1100, 1330, 30, (20, 30, 22), 0, 12)])
        _actor(c, t, u, p.get("actor"))
        return
    S.sky(c, [(0.0, (60, 46, 36)), (1.0, (26, 20, 16))])
    S.soft_rect(c, 820, 360, 1040, 1300, (255, 220, 170), 0.18)                                       # doorway
    for i in range(5):                                                   # copper pots on the wall
        c.drawCircle(160 + i * 130, 560, 46, skia.Paint(AntiAlias=True, Color=col((180, 100, 60), 0.85)))
        _ln(c, 160 + i * 130, 514, 160 + i * 130, 470, (60, 40, 30), 5)
    S.soft_rect(c, 140, 1000, 720, 1300, (30, 26, 24), 1.0)                                           # range
    S.glow(c, 430, 1000, 140, (255, 140, 60), 0.4)
    for i in range(6):
        k = (u * 0.3 + i / 6.0) % 1.0
        S.blob(c, 360 + 60 * math.sin(i + u), lerp(980, 600, k), 50 + 60 * k, 40 + 40 * k, (230, 230, 230), 0.25 * (1 - k), blur=20)
    _actor(c, t, u, p.get("actor"))
    sick = p.get("sick", 0.0)
    if sick > 0.01:
        r = np.random.RandomState(3)
        for i in range(40):
            k = (u * 0.15 + r.uniform(0, 1)) % 1.0
            x = lerp(460, 980, k) + 40 * math.sin(i + u); y = lerp(1000, 800, k) + r.uniform(-200, 200)
            S.glow(c, x, y, 14, (150, 220, 120), 0.6 * sick * math.sin(k * math.pi))


# ================================================================ T130 Hemingway
@E.scene("bush_crash")
def bush_crash(c, t, u, p):
    """East-African bush near a waterfall at dusk. `crash` in [0,1]: a small high-wing plane clips a wire and
    pancakes into the brush; `night` = camp in the dark with elephant silhouettes passing; `fire` in [0,1]
    engulfs a second plane on take-off while a man butts the jammed door open (`door`)."""
    night = p.get("night", 0.0)
    E.stage(c, "STORM" if night > 0.5 else "DUSK", t=t)
    S.glow(c, W * 0.8, 520, 200, (255, 190, 120), 0.4 * (1 - night))
    _fill(c, [(W - 260, 700), (W - 140, 700), (W - 100, 1200), (W - 300, 1200)], (210, 220, 230), 0.6)    # the falls
    S.blob(c, W - 200, 1200, 200, 60, (230, 236, 240), 0.5, blur=20)
    _hills(c, 1140, 30, 0.005, (34, 30, 24))
    for i in range(6):                                                   # acacias
        x = 80 + i * 190; y = 1180 + 10 * (i % 2)
        _ln(c, x, y, x, y - 140, (20, 16, 12), 10)
        S.blob(c, x, y - 150, 110, 26, (20, 16, 12), 1.0)
    if p.get("wire"):
        _ln(c, 0, 760, W, 820, (20, 16, 14), 3, 0.9)
    cr = p.get("crash", -1.0)
    if cr >= 0:
        k = smooth(seg(u, 0, 2.6)) * cr if cr < 1 else 1.0
        px, py = lerp(-100, 640, k), lerp(600, 1250, k ** 1.6)
        def plane(cc):
            cc.save(); cc.translate(px, py); cc.rotate(12 * k)
            cc.drawRoundRect(skia.Rect.MakeLTRB(-150, -30, 150, 30), 20, 20, _wpaint())
            cc.drawRect(skia.Rect.MakeLTRB(-220, -52, 200, -38), _wpaint())
            tl = skia.Path(); tl.moveTo(-150, -10); tl.lineTo(-210, -80); tl.lineTo(-180, -80); tl.lineTo(-120, -10); tl.close(); cc.drawPath(tl, _wpaint())
            cc.restore()
        S.silo(c, plane, tint=(20, 18, 16), rim=AMBER, rim_a=0.5)
        if k > 0.95:
            for i in range(8):
                S.blob(c, px + (i - 4) * 40, py - 20 - 40 * abs(math.sin(i)), 50, 30, (160, 140, 110), 0.4, blur=14)
    if night > 0.5:
        S.glow(c, 360, 1330, 80, (255, 160, 70), 0.7)                                                  # small fire
        for i in range(2):                                               # elephants passing
            ex = lerp(W + 200, -300, ((u * 0.08) + i * 0.45) % 1.0); ey = 1180
            def ele(cc, ex=ex, ey=ey):
                cc.drawOval(skia.Rect.MakeLTRB(ex - 150, ey - 230, ex + 120, ey - 60), _wpaint())
                cc.drawOval(skia.Rect.MakeLTRB(ex - 220, ey - 250, ex - 100, ey - 140), _wpaint())
                cc.drawLine(ex - 200, ey - 170, ex - 230, ey - 40, skia.Paint(AntiAlias=True, Color=col(WHITE), StrokeWidth=26, StrokeCap=skia.Paint.kRound_Cap))
                for lx in (-120, -70, 40, 90):
                    cc.drawRect(skia.Rect.MakeLTRB(ex + lx, ey - 100, ex + lx + 34, ey), _wpaint())
            S.silo(c, ele, tint=(14, 14, 18), rim=COLD, rim_a=0.3)
    fire = p.get("fire", 0.0)
    if fire > 0.01:
        def plane2(cc):
            cc.drawRoundRect(skia.Rect.MakeLTRB(260, 1150, 820, 1290), 40, 40, _wpaint())
            cc.drawRect(skia.Rect.MakeLTRB(120, 1120, 960, 1150), _wpaint())
        S.silo(c, plane2, tint=(22, 18, 16), rim=(255, 140, 60), rim_a=0.7)
        for i in range(16):
            k = (u * 0.7 + i / 16.0) % 1.0
            S.glow(c, 300 + (i * 97) % 520, lerp(1180, 860, k), 80 * (1 - k) * fire, (255, 140 + 80 * (i % 2), 60), 0.7 * fire)
        if p.get("door"):
            S.soft_rect(c, 640, 1170, 720, 1280, (255, 230, 160), 0.8 * clamp(u - 1.0))
            E.actor(c, "fall", (760, 1300), 0.6, t, rim=GOLD, rim_a=0.6, rot=-20)
    _actor(c, t, u, p.get("actor"))


# ================================================================ T131 Carrington Event
@E.scene("solar")
def solar(c, t, u, p):
    """mode 'sun': a projected image of the sun on a white card with sunspot groups, an astronomer's hand
    sketching; `flare` in [0,1] bursts two brilliant white kernels over the spots. mode 'aurora': a night town
    under a sky full of red and green curtains of light reaching low (`tropic` palms for 'near the equator').
    mode 'wires': telegraph poles and wires along a road at night throwing sparks; `paper` catches fire on a desk;
    `nobattery` shows the operator with the battery cables hanging loose while the key still clicks."""
    mode = p.get("mode", "sun")
    if mode == "sun":
        S.sky(c, [(0.0, (40, 34, 28)), (1.0, (16, 12, 10))])
        S.soft_rect(c, 140, 420, 940, 1380, (238, 232, 218), 0.95)
        c.drawCircle(CX, 880, 330, skia.Paint(AntiAlias=True, Color=col((250, 214, 120))))
        S.glow(c, CX, 880, 380, (255, 220, 140), 0.3)
        for (sx, sy, r_) in ((CX - 80, 820, 28), (CX - 40, 850, 18), (CX - 120, 860, 14), (CX + 120, 960, 16)):
            c.drawCircle(sx, sy, r_, skia.Paint(AntiAlias=True, Color=col((60, 40, 20))))
        fl = p.get("flare", 0.0)
        if fl > 0.01:
            a_ = clamp(1 - abs(u - 1.2) / 1.2) * fl
            for (fx, fy) in ((CX - 70, 800), (CX - 30, 880)):
                S.glow(c, fx, fy, 70 * a_, WHITE, a_); S.glow(c, fx, fy, 160 * a_, (255, 250, 230), 0.5 * a_)
        def hand(cc):
            hx = 760 + 30 * math.sin(u * 1.5)
            cc.drawOval(skia.Rect.MakeLTRB(hx - 40, 1300, hx + 80, 1380), _wpaint()); cc.drawRect(skia.Rect.MakeLTRB(hx + 40, 1330, W + 40, 1420), _wpaint())
            cc.drawLine(hx - 20, 1320, hx - 80, 1250, skia.Paint(AntiAlias=True, Color=col(WHITE), StrokeWidth=8))
        S.silo(c, hand, tint=(40, 30, 26), rim=AMBER, rim_a=0.5)
        return
    if mode == "aurora":
        S.sky(c, [(0.0, (4, 8, 18)), (1.0, (14, 16, 30))])
        S.motes(c, t, 80, (230, 236, 255), 0.6, y1=900, speed=0)
        for k_, colr in enumerate(((80, 255, 150), (255, 80, 110), (120, 255, 190))):
            pth = skia.Path(); base = 520 + k_ * 160
            pth.moveTo(-50, base)
            for x in range(-50, W + 80, 40):
                pth.lineTo(x, base + 80 * math.sin(x * 0.006 + u * 0.6 + k_))
            pth.lineTo(W + 50, base - 520); pth.lineTo(-50, base - 520); pth.close()
            c.drawPath(pth, skia.Paint(AntiAlias=True, Color=col(colr, 0.22), BlendMode=skia.BlendMode.kPlus,
                                       MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 40)))
        _hills(c, 1300, 20, 0.004, (8, 10, 14))
        if p.get("tropic"):
            for x in (180, 820):
                _ln(c, x, 1310, x + 30, 980, (8, 10, 14), 18)
                for a_ in range(6):
                    aa = a_ * math.pi / 5 + math.pi
                    _ln(c, x + 30, 980, x + 30 + 160 * math.cos(aa), 980 + 80 * math.sin(aa) + 60, (8, 10, 14), 10)
        for i in range(8):
            S.hut(c, 260 + i * 80 if not p.get("tropic") else 420 + i * 30, 1330, 0.25) if i < 3 else None
        _actor(c, t, u, p.get("actor"))
        return
    S.sky(c, [(0.0, (8, 10, 20)), (1.0, (20, 22, 34))])                                               # 'wires'
    if p.get("desk"):
        S.soft_rect(c, 0, 1180, W, 1260, (70, 50, 36), 1.0)
        E.actor(c, "stand", (380, 1180), 0.8, t, facing=1, rim=AMBER, rim_a=0.55, fear=0.5)
        S.soft_rect(c, 520, 1120, 640, 1180, (60, 60, 64), 1.0)                                       # the key
        if p.get("nobattery"):
            S.soft_rect(c, 760, 1180, 900, 1260, (40, 40, 44), 1.0)
            _ln(c, 780, 1180, 760, 1330, (180, 60, 40), 5); _ln(c, 880, 1180, 900, 1330, (40, 40, 160), 5)
        if p.get("paper"):
            S.soft_rect(c, 660, 1150, 820, 1180, (230, 220, 200), 1.0)
            S.glow(c, 740, 1130, 60 + 20 * math.sin(u * 10), (255, 150, 60), 0.8)
        for i in range(8):
            k = (u * 2 + i / 8.0) % 1.0
            S.glow(c, 580 + 80 * math.cos(i), 1110 - 60 * k, 10, (180, 220, 255), 0.9 * (1 - k))
        return
    _fill(c, [(0, 1400), (W, 1400), (W, H), (0, H)], (14, 14, 18))
    for i in range(4):
        x = 120 + i * 300; top = 700 + i * 40
        _ln(c, x, 1400, x, top, (30, 26, 24), 16)
        _ln(c, x - 80, top + 30, x + 80, top + 30, (30, 26, 24), 10)
    for w_ in range(3):
        pth = skia.Path(); pth.moveTo(-20, 740 + w_ * 20)
        for i in range(4):
            x = 120 + i * 300; pth.quadTo(x - 150, 790 + w_ * 20 + i * 40, x, 730 + w_ * 20 + i * 40)
        c.drawPath(pth, skia.Paint(AntiAlias=True, Color=col((60, 60, 70)), Style=skia.Paint.kStroke_Style, StrokeWidth=3))
    r = np.random.RandomState(int(u * 6))
    for i in range(4):
        x = 120 + i * 300; y = 730 + i * 40
        S.glow(c, x, y, 40 + r.uniform(0, 40), (180, 220, 255), 0.9)
        for j in range(6):
            _ln(c, x, y, x + r.uniform(-90, 90), y + r.uniform(-60, 100), (220, 240, 255), 3, 0.9, add=True)


# ================================================================ T132 Terry Fox
def _runner(cc, x, y, s, u, prosthetic=True):
    """A runner in stride (WHITE), right leg a straight prosthetic with the hop-step gait."""
    ph = u * 7.0
    f0 = (x + 70 * s * math.cos(ph), y + 150 * s - max(0, 30 * s * math.sin(ph)))
    f1 = (x - 40 * s, y + 150 * s) if prosthetic else (x + 70 * s * math.cos(ph + math.pi), y + 150 * s)
    S.rig.figure(cc, (x, y - 8 * s * abs(math.sin(ph))), s=s, t=u, facing=1, glow=False, lean=12,
                 hands=((x - 60 * s * math.cos(ph), y - 70 * s), (x + 60 * s * math.cos(ph), y - 70 * s)), feet=(f0, f1))


@E.scene("road_run")
def road_run(c, t, u, p):
    """A two-lane highway running to the horizon through Canadian countryside (`weather` 'rain'|'sun'|'snow'),
    the runner on the shoulder with his prosthetic leg, a van behind with hazard lights, people cheering
    (`cheer`). mode 'map': an abstract map of Canada (gold dotted line growing east->west to `prog` and
    stopping); mode 'crowd': a mass of runners in a city street (the annual run)."""
    mode = p.get("mode", "road")
    if mode == "map":
        S.sky(c, [(0.0, (14, 18, 28)), (1.0, (24, 30, 44))])
        pth = skia.Path(); pts = [(80, 980), (160, 820), (320, 760), (520, 720), (700, 700), (860, 760), (980, 860), (1000, 980),
                                  (900, 1080), (760, 1120), (560, 1110), (360, 1090), (180, 1060)]
        pth.moveTo(*pts[0])
        for q in pts[1:]:
            pth.lineTo(*q)
        pth.close()
        c.drawPath(pth, skia.Paint(AntiAlias=True, Color=col((50, 60, 80))))
        c.drawPath(pth, skia.Paint(AntiAlias=True, Color=col((120, 140, 170), 0.6), Style=skia.Paint.kStroke_Style, StrokeWidth=4))
        route = [(960, 1000), (860, 1060), (700, 1070), (560, 1050), (470, 1030), (360, 1020), (200, 1000), (120, 980)]
        prog = p.get("prog", 0.7) * smooth(seg(u, 0, 3.5))
        n = len(route) - 1; tot = prog * n
        for i in range(n):
            if tot <= i:
                break
            k = min(1.0, tot - i)
            x0, y0 = route[i]; x1, y1 = route[i + 1]
            for j in range(int(12 * k)):
                c.drawCircle(lerp(x0, x1, j / 12.0), lerp(y0, y1, j / 12.0), 7, skia.Paint(AntiAlias=True, Color=col(GOLD)))
        i = min(n - 1, int(tot)); k = tot - i
        ex, ey = lerp(route[i][0], route[i + 1][0], min(1, k)), lerp(route[i][1], route[i + 1][1], min(1, k))
        S.glow(c, ex, ey, 40 + 10 * math.sin(u * 4), RED if p.get("stop") else GOLD, 0.9)
        return
    if mode == "crowd":
        E.stage(c, "DAWN", t=t)
        S.soft_rect(c, 0, 1150, W, H, (40, 40, 46), 1.0)
        r = np.random.RandomState(3)
        for row in range(5):
            y = 1200 + row * 120; s = 0.3 + row * 0.08
            def rr(cc, y=y, s=s, row=row):
                for i in range(9 - row):
                    _runner(cc, (i + 0.5) / (9 - row) * W + 30 * math.sin(row), y, s, u + i * 0.7 + row, prosthetic=False)
            S.silo(c, rr, tint=(16, 16, 20), rim=GOLD, rim_a=0.5)
        S.rays(c, CX, 300, (255, 220, 170), 0.12, t, n=6)
        return
    wth = p.get("weather", "sun")
    E.stage(c, "STORM" if wth != "sun" else "DAWN", t=t)
    _hills(c, 900, 40, 0.003, (34, 44, 40))
    S.forest_trees(c, t, 0, [(16, 760, 920, 26, (20, 30, 26), 0, 7)])
    _fill(c, [(0, 920), (W, 920), (W, H), (0, H)], (40, 52, 40))
    _fill(c, [(CX - 30, 920), (CX + 30, 920), (W + 200, H), (-200, H)], (46, 46, 52))                  # the highway
    for i in range(8):
        k = ((u * 0.5 + i / 8.0) % 1.0) ** 2
        y = lerp(930, H, k); _ln(c, CX, y, CX, y + 40 * k + 4, (230, 210, 120), 4 + 10 * k)
    if p.get("van"):
        S.silo(c, lambda cc: cc.drawRoundRect(skia.Rect.MakeLTRB(560, 1060, 760, 1220), 20, 20, _wpaint()), tint=(30, 30, 36), rim=AMBER, rim_a=0.4)
        on = math.sin(u * 6) > 0
        for hx in (575, 745):
            S.glow(c, hx, 1180, 26, (255, 170, 60), 0.9 if on else 0.2)
    if p.get("cheer"):
        for i in range(8):
            S._mini(c, 40 + i * 60, 1120 + 10 * (i % 2), 0.95, (20, 20, 24), GOLD)
    S.silo(c, lambda cc: _runner(cc, 360, 1330, 0.95, u), tint=(14, 14, 18), rim=GOLD, rim_a=0.65)
    if wth == "rain":
        _streaks(c, u, 80, (180, 200, 220), 0.3, dx=-0.1, dy=1.0, ln=60, speed=1800, w=2)
    if wth == "snow":
        S.motes(c, t, 120, (240, 244, 250), 0.6, speed=-80, rx=4)


# ================================================================ T133 Ötzi
@E.scene("iceman")
def iceman(c, t, u, p):
    """mode 'glacier': a high Alpine pass in bright cold light, a hollow of melting ice with a brown head and
    shoulders emerging (`melt` in [0,1]); two hikers (the beat `actors`) look down. mode 'xray': a CT-style
    blue scan of the shoulder with the flint arrowhead glowing (`find` in [0,1]). mode 'tools': the copper axe,
    bow and quiver laid out on a dark cloth under a lamp."""
    mode = p.get("mode", "glacier")
    if mode == "xray":
        S.sky(c, [(0.0, (4, 10, 18)), (1.0, (8, 18, 30))])
        S.glow(c, CX, 900, 500, (60, 120, 160), 0.3)
        for i in range(7):
            y = 760 + i * 70
            pth = skia.Path(); pth.moveTo(CX - 40, y); pth.quadTo(CX - 330, y - 30, CX - 360, y + 80)
            c.drawPath(pth, skia.Paint(AntiAlias=True, Color=col((180, 220, 235), 0.4), Style=skia.Paint.kStroke_Style, StrokeWidth=16))
        S.blob(c, CX - 260, 700, 150, 70, (190, 225, 240), 0.45, blur=8)                               # shoulder blade
        _ln(c, CX - 20, 640, CX - 20, 1300, (190, 225, 240), 28, 0.4)
        f = p.get("find", 1.0) * smooth(seg(u, 0.5, 2.0))
        tip = [(CX - 250, 760), (CX - 215, 730), (CX - 205, 790)]
        _fill(c, tip, (255, 240, 200), f)
        S.glow(c, CX - 225, 760, 90 * f, (255, 200, 120), 0.7 * f)
        S.motes(c, t, 60, (200, 230, 240), 0.08, rx=2)
        return
    if mode == "tools":
        S.sky(c, [(0.0, (30, 24, 20)), (1.0, (12, 10, 8))])
        S.glow(c, CX, 900, 520, (255, 220, 170), 0.35)
        _ln(c, 220, 700, 860, 640, (120, 80, 50), 14)                                                  # bow
        _ln(c, 300, 1000, 520, 1300, (110, 74, 46), 18)                                                # axe haft
        _fill(c, [(500, 1270), (600, 1250), (620, 1330), (520, 1320)], (200, 120, 60))                  # copper blade
        S.glow(c, 560, 1290, 60, (255, 160, 80), 0.4)
        S.soft_rect(c, 660, 900, 760, 1350, (90, 60, 40), 0.95)                                        # quiver
        for i in range(4):
            _ln(c, 680 + i * 20, 900, 690 + i * 20, 820, (140, 110, 80), 6)
        return
    S.sky(c, [(0.0, (90, 140, 200)), (1.0, (190, 210, 230))])
    S.glow(c, W * 0.8, 300, 180, WHITE, 0.6)
    for (pk, ph_, colr) in ((200, 620, (150, 160, 180)), (620, 540, (170, 180, 200)), (980, 660, (140, 150, 170))):
        _fill(c, [(pk - 420, 1100), (pk, ph_), (pk + 420, 1100)], colr)
        _fill(c, [(pk - 90, ph_ + 90), (pk, ph_), (pk + 90, ph_ + 90)], (240, 244, 250))
    _fill(c, [(0, 1080), (W, 1060), (W, H), (0, H)], (226, 232, 240))
    S.blob(c, CX, 1420, 300, 90, (150, 170, 190), 0.9)                                                # melt hollow
    m = p.get("melt", 1.0)
    def body(cc):
        cc.drawCircle(CX - 70, 1395 - 40 * m, 52, _wpaint())                                       # head
        cc.drawOval(skia.Rect.MakeLTRB(CX - 160, 1400 - 30 * m, CX + 170, 1480), _wpaint())          # shoulders + back
        cc.drawLine(CX + 120, 1420, CX + 250, 1380 - 30 * m, skia.Paint(AntiAlias=True, Color=col(WHITE), StrokeWidth=40, StrokeCap=skia.Paint.kRound_Cap))  # arm
    S.silo(c, body, tint=(90, 60, 40), rim=(255, 230, 200), rim_a=0.4)
    S.blob(c, CX, 1470, 320, 40, (200, 214, 230), 0.8)
    if p.get("actors"):
        for a in p["actors"]:
            _actor(c, t, u, a)
    else:
        _actor(c, t, u, p.get("actor"))


# ================================================================ T134 Rogozov
@E.scene("polar_op")
def polar_op(c, t, u, p):
    """mode 'station': a small Antarctic base in a blizzard at night — huts half-buried, a lit window, radio
    mast; `ship` shows the supply ship sailing away across the ice. mode 'op': inside, under a bright lamp, the
    surgeon half-reclined on the table operating on himself, a mirror held above by a colleague (`help`),
    instruments on a tray; `pain` bends him forward (the attack); `done` relaxes him with a bandage."""
    mode = p.get("mode", "op")
    if mode == "station":
        S.sky(c, [(0.0, (10, 14, 26)), (1.0, (40, 48, 70))])
        _fill(c, [(0, 1180), (W, 1160), (W, H), (0, H)], (190, 200, 220))
        for hx in (300, 640):
            S.silo(c, lambda cc, hx=hx: cc.drawRoundRect(skia.Rect.MakeLTRB(hx - 160, 1060, hx + 160, 1200), 30, 30, _wpaint()), tint=(30, 34, 46), rim=COLD, rim_a=0.4)
            S.soft_rect(c, hx - 30, 1100, hx + 30, 1150, GOLD, 0.9); S.glow(c, hx, 1125, 70, GOLD, 0.45)
        _ln(c, 880, 1180, 880, 700, (30, 34, 46), 10); _ln(c, 880, 700, 760, 1180, (30, 34, 46), 3); _ln(c, 880, 700, 1000, 1180, (30, 34, 46), 3)
        if p.get("ship"):
            sx = lerp(700, 1200, seg(u, 0, 4.5))
            S.silo(c, lambda cc: (cc.drawRect(skia.Rect.MakeLTRB(sx - 120, 1120, sx + 120, 1160), _wpaint()), cc.drawRect(skia.Rect.MakeLTRB(sx - 30, 1060, sx + 20, 1120), _wpaint())), tint=(30, 34, 46), rim=COLD, rim_a=0.3)
        S.motes(c, t, 160, (240, 246, 255), 0.6, speed=-160, rx=4)
        _streaks(c, u, 60, (240, 246, 255), 0.3, dx=-1.0, dy=0.3, ln=120, speed=1600, w=3)
        _actor(c, t, u, p.get("actor"))
        return
    S.sky(c, [(0.0, (30, 34, 40)), (1.0, (12, 14, 16))])
    S.glow(c, CX, 420, 560, (255, 248, 230), 0.5); S.rays(c, CX, 300, (255, 248, 230), 0.12, t, n=5)
    c.drawOval(skia.Rect.MakeLTRB(CX - 120, 300, CX + 120, 380), skia.Paint(AntiAlias=True, Color=col((240, 240, 230))))   # lamp
    S.soft_rect(c, 120, 1250, 960, 1330, (210, 214, 220), 0.9)                                         # table
    pain = p.get("pain", 0.0); done = p.get("done", 0.0)
    def surgeon(cc):
        S.rig.figure(cc, (420, 1180), s=0.9, t=u, facing=1, lean=lerp(-30, 25, pain), glow=False, head_tilt=lerp(-20, 20, pain),
                     hands=((560 + 10 * math.sin(u * 3) * (1 - done), 1170), (590, 1180)) if not pain else ((520, 1190), (540, 1200)),
                     feet=((820, 1240), (860, 1240)), fear=0.5 * pain)
    S.silo(c, surgeon, tint=(30, 30, 34), rim=(255, 248, 230), rim_a=0.55)
    S.soft_rect(c, 520, 1160, 610, 1210, (255, 255, 250), 0.9 * done)
    if p.get("help"):
        E.actor(c, "stand", (800, 1100), 0.75, t, facing=-1, rim=COLD, rim_a=0.5)
        c.save(); c.translate(660, 900); c.rotate(-25)
        c.drawRect(skia.Rect.MakeLTRB(-70, -50, 70, 50), skia.Paint(AntiAlias=True, Color=col((180, 200, 220), 0.9)))
        c.drawRect(skia.Rect.MakeLTRB(-70, -50, 70, 50), skia.Paint(AntiAlias=True, Color=col((60, 60, 70)), Style=skia.Paint.kStroke_Style, StrokeWidth=6))
        c.restore()
        S.soft_rect(c, 160, 1200, 320, 1240, (190, 200, 210), 0.9)                                     # instrument tray
        for i in range(4):
            _ln(c, 175 + i * 36, 1205, 195 + i * 36, 1235, (240, 240, 250), 4)
    if pain > 0.5:
        S.glow(c, 520, 1190, 80, RED, 0.4 + 0.2 * math.sin(u * 4))


# ================================================================ T135 John Snow
@E.scene("cholera_map")
def cholera_map(c, t, u, p):
    """mode 'street': a gas-lit Victorian London street at night with a cast-iron water pump, people queueing
    with buckets; `handle_off` removes the pump handle; `miasma` drifts a sickly fog. mode 'map': a parchment
    street map; black death bars appear house by house (`dots` in [0,1]) clustering around the pump marker,
    which glows red when `reveal` is set; `sewer` shows a cut-away of the well beside a cesspit."""
    mode = p.get("mode", "street")
    if mode == "map":
        S.sky(c, [(0.0, (60, 50, 36)), (1.0, (30, 24, 18))])
        S.soft_rect(c, 90, 320, 990, 1500, (226, 212, 180), 0.95)
        for i in range(7):                                               # streets
            _ln(c, 90, 420 + i * 160, 990, 400 + i * 165, (160, 140, 110), 26, 0.8)
            _ln(c, 160 + i * 140, 320, 140 + i * 145, 1500, (160, 140, 110), 22, 0.8)
        px, py = 560, 900
        r = np.random.RandomState(5); dn = int(160 * clamp(p.get("dots", 1.0)) * (1.0 if p.get("full") else smooth(seg(u, 0.2, 3.0))))
        for i in range(dn):
            d = abs(r.normal(0, 140)) + 10; a_ = r.uniform(0, math.tau)
            x = px + d * math.cos(a_); y = py + d * math.sin(a_) * 1.1
            if 100 < x < 980 and 330 < y < 1490:
                S.soft_rect(c, x - 10, y - 3, x + 10, y + 3, (20, 14, 10), 0.9)
        rv = p.get("reveal", 0.0)
        c.drawCircle(px, py, 16, skia.Paint(AntiAlias=True, Color=col(RED if rv else (40, 60, 120))))
        if rv:
            c.drawCircle(px, py, 140 + 20 * math.sin(u * 3), skia.Paint(AntiAlias=True, Color=col(RED, 0.8), Style=skia.Paint.kStroke_Style, StrokeWidth=6))
        if p.get("sewer"):
            S.soft_rect(c, 0, 1100, W, H, (50, 40, 32), 0.95)
            S.soft_rect(c, 380, 1150, 460, H, (60, 90, 120), 0.9)                                      # the well shaft
            S.blob(c, 640, 1300, 120, 90, (80, 70, 40), 0.95)                                          # cesspit
            for i in range(10):
                k = (u * 0.4 + i / 10.0) % 1.0
                S.glow(c, lerp(600, 440, k), lerp(1320, 1400, k), 14, (150, 200, 90), 0.7)
        return
    S.sky(c, [(0.0, (12, 14, 20)), (1.0, (30, 30, 36))])
    def street(cc):
        for i, (x, h) in enumerate(((0, 700), (240, 640), (520, 720), (800, 660))):
            cc.drawRect(skia.Rect.MakeLTRB(x, h, x + 260, 1300), _wpaint())
            cc.drawRect(skia.Rect.MakeLTRB(x + 60, h - 60, x + 90, h), _wpaint())
    S.silo(c, street, tint=(20, 20, 26), rim=AMBER, rim_a=0.25)
    for i in range(12):
        S.soft_rect(c, 40 + (i % 4) * 260 + 60, 760 + (i // 4) * 160, 40 + (i % 4) * 260 + 120, 840 + (i // 4) * 160, GOLD, 0.6 if i % 3 else 0.1)
    S.soft_rect(c, 0, 1300, W, H, (26, 26, 30), 1.0)
    _ln(c, 150, 1300, 150, 900, (30, 30, 34), 10); S.glow(c, 150, 890, 70, GOLD, 0.7)                  # gas lamp
    def pump(cc):
        cc.drawRect(skia.Rect.MakeLTRB(CX - 40, 1000, CX + 40, 1310), _wpaint())
        cc.drawCircle(CX, 990, 46, _wpaint())
        cc.drawRect(skia.Rect.MakeLTRB(CX + 40, 1120, CX + 100, 1140), _wpaint())                      # spout
        if not p.get("handle_off"):
            cc.drawLine(CX - 40, 1060, CX - 190, 1000 + 30 * math.sin(u * 2), skia.Paint(AntiAlias=True, Color=col(WHITE), StrokeWidth=14, StrokeCap=skia.Paint.kRound_Cap))
    S.silo(c, pump, tint=(16, 18, 22), rim=GOLD, rim_a=0.6)
    if p.get("queue"):
        for j, x in enumerate((0.72, 0.84, 0.94)):
            E.actor(c, "stand", (x * W, 1330), 0.55, t + j, facing=-1, rim=AMBER, rim_a=0.45)
    if p.get("miasma"):
        for i in range(14):
            S.blob(c, (i * 120 + u * 30) % (W + 200) - 100, 1150 + 40 * math.sin(i + u), 200, 60, (150, 170, 120), 0.12, blur=30)
    _actor(c, t, u, p.get("actor"))


# ================================================================ T136 Dyatlov Pass
@E.scene("dyatlov")
def dyatlov(c, t, u, p):
    """A bare snow slope under a night sky in the northern Urals, the tent pitched in a cut in the snow. `cut`
    in [0,1] slits the tent from inside (knife glint, torn flap); `flee` in [0,1] sends nine figures down the
    slope toward the dark tree line; `slab` in [0,1] slides a small snow slab off the cut onto the tent (the
    2021 explanation); `search` shows the abandoned torn tent in grey daylight weeks later."""
    day = p.get("search", 0.0)
    S.sky(c, [(0.0, (6, 8, 16)), (1.0, (26, 30, 46))] if day < 0.5 else [(0.0, (120, 126, 136)), (1.0, (170, 176, 184))])
    if day < 0.5:
        S.motes(c, t, 70, (230, 236, 255), 0.6, y1=800, speed=0)
    _fill(c, [(0, 700), (W, 1300), (W, H), (0, H)], (180, 190, 210) if day < 0.5 else (226, 230, 236))   # the slope
    S.forest_trees(c, t, 0, [(12, 1500, 1720, 30, (12, 16, 16), 0, 9)])
    tx, ty = 360, 940
    _fill(c, [(tx - 260, ty - 120), (tx + 260, ty + 60), (tx + 260, ty + 110), (tx - 260, ty - 70)], (140, 150, 172), 0.9)  # snow cut
    sl = smooth(p.get("slab", 0.0))
    if sl > 0.01:
        _fill(c, [(tx - 240, ty - 160 + 90 * sl), (tx + 200, ty - 10 + 90 * sl), (tx + 220, ty + 30 + 90 * sl), (tx - 220, ty - 120 + 90 * sl)], (230, 236, 246), 0.95)
    def tent(cc):
        pth = skia.Path(); pth.moveTo(tx - 200, ty); pth.lineTo(tx - 160, ty - 110 + 60 * sl); pth.lineTo(tx + 180, ty - 20 + 60 * sl)
        pth.lineTo(tx + 200, ty + 80); pth.close(); cc.drawPath(pth, _wpaint())
    S.silo(c, tent, tint=(60, 56, 50) if day < 0.5 else (90, 86, 80), rim=COLD, rim_a=0.4)
    if day < 0.5 and not p.get("flee"):
        S.glow(c, tx, ty - 20, 100, GOLD, 0.35)
    cutk = p.get("cut", 0.0) * smooth(seg(u, 0.4, 1.6))
    if cutk > 0.01 or day > 0.5:
        k = 1.0 if day > 0.5 else cutk
        _ln(c, tx + 160, ty - 10, tx + 160 - 0 * k, ty + 60 * k, (8, 8, 10), 10)
        _ln(c, tx + 100, ty - 30, tx + 100, ty - 30 + 80 * k, (8, 8, 10), 10)
        if day < 0.5:
            S.glow(c, tx + 160, ty + 60 * k, 20, WHITE, 0.9 * (1 - k))
    fl = p.get("flee", 0.0)
    if fl > 0.01:
        k = smooth(seg(u, 0, 4.0)) * fl
        for i in range(9):
            x = lerp(tx + 220, 400 + i * 70, k); y = lerp(ty + 40, 1420 + (i % 3) * 30, k) + (i % 2) * 20
            E.actor(c, "walk", (x, y - 60), 0.3, t * 1.6 + i, facing=1 if i % 2 else -1, rim=COLD, rim_a=0.5, cadence=7)
    if p.get("fog"):
        S.mist(c, t, 1300, (200, 210, 230), 0.3)
    _actor(c, t, u, p.get("actor"))


# ================================================================ T137 Mary Celeste
@E.scene("ghost_ship")
def ghost_ship(c, t, u, p):
    """A two-masted brigantine drifting on a grey Atlantic, sails half-set and torn, no one at the wheel.
    `approach` brings a second ship's boat with boarders (beat `actor`); mode 'deck': on deck — empty wheel
    swinging, an open hatch, barrels of cargo, the davits where the lifeboat should be (empty ropes swinging);
    mode 'log': the open logbook on a table with the last line, a lamp, and the empty chair."""
    mode = p.get("mode", "sea")
    if mode == "log":
        S.sky(c, [(0.0, (40, 32, 24)), (1.0, (14, 10, 8))])
        S.glow(c, 760, 700, 300, (255, 200, 130), 0.4)
        S.soft_rect(c, 0, 1100, W, H, (60, 40, 26), 1.0)
        c.save(); c.translate(CX, 1250); c.rotate(-3)
        c.drawRect(skia.Rect.MakeLTRB(-380, -220, 380, 220), skia.Paint(AntiAlias=True, Color=col((228, 214, 180))))
        _ln(c, 0, -220, 0, 220, (170, 150, 110), 4)
        for i in range(8):
            _ln(c, -340, -170 + i * 44, -60, -170 + i * 44, (60, 50, 40), 5, 0.8)
            if i < 4:
                _ln(c, 40, -170 + i * 44, 330 - 60 * (i == 3), -170 + i * 44, (60, 50, 40), 5, 0.8)
        c.restore()
        S.silo(c, lambda cc: (cc.drawRect(skia.Rect.MakeLTRB(760, 640, 820, 1100), _wpaint()), cc.drawRect(skia.Rect.MakeLTRB(740, 900, 980, 940), _wpaint()),
                              cc.drawRect(skia.Rect.MakeLTRB(940, 900, 980, 1200), _wpaint())), tint=(24, 18, 14), rim=AMBER, rim_a=0.4)   # empty chair
        S.glow(c, 300, 820, 60 + 6 * math.sin(u * 5), GOLD, 0.8)                                          # lamp
        return
    S.sky(c, [(0.0, (80, 88, 100)), (1.0, (140, 146, 152))])
    S.mist(c, t, 900, (200, 206, 214), 0.35)
    hz = 1060
    _fill(c, [(0, hz), (W, hz), (W, H), (0, H)], (60, 72, 84))
    for i in range(16):
        y = hz + 20 + i * i * 3.4
        _ln(c, 0, y + 6 * math.sin(u + i), W, y + 6 * math.sin(u * 1.1 + i), (170, 180, 190), 2, 0.2)
    roll = 4 * math.sin(u * 0.8)
    if mode == "deck":
        c.save(); c.rotate(roll * 0.5)
        _fill(c, [(-100, 1250), (W + 100, 1200), (W + 100, H + 100), (-100, H + 100)], (70, 54, 40))
        for i in range(8):
            _ln(c, -100, 1300 + i * 80, W + 100, 1250 + i * 80, (50, 38, 28), 4)
        wa = 40 * math.sin(u * 0.9)                                      # the unattended wheel turning by itself
        c.save(); c.translate(760, 1100); c.rotate(wa)
        st = skia.Paint(AntiAlias=True, Color=col((90, 60, 36)), Style=skia.Paint.kStroke_Style, StrokeWidth=14)
        c.drawCircle(0, 0, 110, st)
        for k in range(8):
            c.rotate(22.5 * 2); c.drawLine(0, 0, 150, 0, st)
        c.restore()
        S.soft_rect(c, 200, 1300, 420, 1380, (10, 8, 6), 1.0)                                          # open hatch
        for bx in (120, 200):
            c.drawOval(skia.Rect.MakeLTRB(bx, 1150, bx + 80, 1260), skia.Paint(AntiAlias=True, Color=col((110, 80, 50))))
        for dx in (900, 1000):                                           # empty davits, ropes swinging
            _ln(c, dx, 1220, dx, 900, (40, 30, 24), 12); _ln(c, dx, 900, dx - 60, 900, (40, 30, 24), 10)
            _ln(c, dx - 60, 900, dx - 60 + 30 * math.sin(u * 1.4 + dx), 1080, (180, 160, 120), 3)
        c.restore()
        return
    sx = p.get("sx", 0.55) * W; sy = hz + 10
    def brig(cc):
        cc.save(); cc.translate(sx, sy); cc.rotate(roll)
        hull = skia.Path(); hull.moveTo(-300, -40); hull.lineTo(330, -60); hull.lineTo(270, 50); hull.lineTo(-260, 50); hull.close(); cc.drawPath(hull, _wpaint())
        for mx, mh in ((-110, 620), (120, 680)):
            cc.drawRect(skia.Rect.MakeLTRB(mx - 7, -40 - mh, mx + 7, -40), _wpaint())
        cc.drawLine(330, -60, 520, -260, skia.Paint(AntiAlias=True, Color=col(WHITE), StrokeWidth=8))          # bowsprit
        cc.restore()
    S.silo(c, brig, tint=(30, 30, 34), rim=(220, 226, 236), rim_a=0.3)
    c.save(); c.translate(sx, sy); c.rotate(roll)
    for (mx, y0, y1, w_) in ((-110, -560, -420, 150), (-110, -380, -230, 170), (120, -620, -470, 150), (120, -430, -280, 180)):
        pth = skia.Path(); pth.moveTo(mx - w_, y0); pth.lineTo(mx + w_, y0); pth.lineTo(mx + w_ * 0.9, y1); pth.lineTo(mx - w_ * 0.6, y1 - 20); pth.close()
        c.drawPath(pth, skia.Paint(AntiAlias=True, Color=col((200, 196, 186), 0.75)))
    tri = skia.Path(); tri.moveTo(140, -640); tri.lineTo(500, -250); tri.lineTo(150, -100); tri.close()
    c.drawPath(tri, skia.Paint(AntiAlias=True, Color=col((200, 196, 186), 0.55)))
    c.restore()
    if p.get("approach"):
        bx = lerp(-100, sx - 360, eout(seg(u, 0, 3.5)))
        S.silo(c, lambda cc: cc.drawRect(skia.Rect.MakeLTRB(bx - 90, hz + 120, bx + 90, hz + 160), _wpaint()), tint=(26, 26, 30), rim=AMBER, rim_a=0.4)
        for j in range(3):
            S._mini(c, bx - 50 + j * 50, hz + 100, 0.95, (20, 20, 24), AMBER)
    if p.get("ship2"):
        S.silo(c, lambda cc: (cc.drawRect(skia.Rect.MakeLTRB(60, hz - 20, 260, hz + 10), _wpaint()), cc.drawRect(skia.Rect.MakeLTRB(150, hz - 300, 158, hz - 20), _wpaint())), tint=(60, 64, 72), rim=AMBER, rim_a=0.2)
    _actor(c, t, u, p.get("actor"))
