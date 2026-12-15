# -*- coding: utf-8 -*-
"""Shared SCENE LIBRARY for the daily true-story shorts.

Register the environments that recur across the Dec→Mar slate (desert, snow, sea/raft, jungle, cave,
rubble, crowd, interior, flood, ship, space, lightning, hospital, plain walk/stand) once, so most
episodes are a pure SPEC — beats + captions + a scene name + params — with little or no custom drawing.
Each scene reads an optional `actor` dict from its beat params to place the lit silhouette figure, so the
same environment serves many stories just by moving the character and swapping the sky.

    import story_engine as E
    import story_scenes            # registers the library into E.SCENES
"""
import math
import numpy as np
import skia
import story_engine as E
from story_engine import S, W, H, CX, CY, col, seg, smooth, eout, ein, lerp, GOLD, AMBER, PAPER, CYANW, INK, INK2

RIMS = {"AMBER": AMBER, "GOLD": GOLD, "CYANW": CYANW, "RED": (235, 120, 90), "COLD": (150, 200, 235), "PAPER": PAPER}


def _actor(c, t, u, a):
    """Place the figure described by a beat's `actor` dict (x is a fraction of W, or absolute if >2)."""
    if not a:
        return
    rim = a.get("rim", AMBER); rim = RIMS.get(rim, rim) if isinstance(rim, str) else rim
    if "walk_in" in a:
        x = lerp(a["walk_in"][0] * W, a["walk_in"][1] * W, eout(seg(u, 0, a.get("span", 4.0))))
    else:
        x = a.get("x", 0.5); x = x * W if x <= 2 else x
    kw = {k: a[k] for k in ("cadence", "arms_up", "fear", "reach", "head", "rot") if k in a}
    E.actor(c, a.get("pose", "stand"), (x, a.get("y", 1340)), a.get("s", 0.6), t,
            facing=a.get("facing", 1), rim=rim, rim_a=a.get("rim_a", 0.5), **kw)


# ============================================================ land / weather
@E.scene("desert")
def desert(c, t, u, p):
    E.stage(c, p.get("sky", "DUSK"), t=t)
    sun = p.get("sun", (W * 0.7, 420))
    S.glow(c, sun[0], sun[1], 360, (255, 190, 120), 0.5); S.glow(c, sun[0], sun[1], 150, (255, 230, 180), 0.8)
    ridges = [(1180, (54, 40, 54), 0.0036, 70), (1320, (30, 22, 34), 0.0026, 58), (1500, (14, 10, 18), 0.0019, 48)]
    for base, clr, freq, amp in ridges:                                 # smooth rolling dunes (two sines)
        path = skia.Path(); path.moveTo(-40, H)
        for x in range(-40, W + 60, 24):
            path.lineTo(x, base + amp * math.sin(x * freq + base) + amp * 0.4 * math.sin(x * freq * 2.3 + base))
        path.lineTo(W + 40, H); path.close()
        c.drawPath(path, skia.Paint(AntiAlias=True, Color=col(clr, 0.98)))
    S.soft_rect(c, 0, 1120, W, 1240, (120, 90, 70), 0.12, blur=60)       # heat haze
    _actor(c, t, u, p.get("actor"))


@E.scene("sandstorm")
def sandstorm(c, t, u, p):
    E.stage(c, "STORM", t=t)
    S.soft_rect(c, 0, 0, W, H, (120, 92, 64), 0.5)                       # ochre veil
    S.glow(c, W * 0.5, 520, 300, (210, 170, 120), 0.3)
    r = np.random.RandomState(4)
    for i in range(80):                                                 # driving sand streaks
        y = (r.uniform(0, H) + t * 900) % H
        x = (r.uniform(0, W) + t * 1300) % (W + 400) - 200
        S.blob(c, x, y, 70, 3, (200, 170, 130), 0.25, blur=4, add=True)
    _actor(c, t, u, p.get("actor"))


@E.scene("snow")
def snow(c, t, u, p):
    E.stage(c, p.get("sky", "STORM"), t=t)
    S.glow(c, W * 0.5, 300, 420, (150, 180, 220), 0.18)
    peaks = [(980, (60, 72, 104), 320), (1180, (34, 44, 70), 220), (1420, (16, 22, 40), 150)]
    for base, clr, amp in peaks:                                        # jagged snow ridges
        path = skia.Path(); path.moveTo(-40, H); x = -40
        r = np.random.RandomState(int(base))
        while x < W + 60:
            path.lineTo(x, base - amp * abs(math.sin(x * 0.004 + base)) * r.uniform(0.6, 1.0)); x += 120
        path.lineTo(W + 40, H); path.close()
        c.drawPath(path, skia.Paint(AntiAlias=True, Color=col(clr, 0.98)))
        S.soft_rect(c, 0, base - 10, W, base + 6, (200, 220, 245), 0.18, blur=10)   # snow rim
    r = np.random.RandomState(9)                                        # falling snow
    for i in range(70):
        x = (r.uniform(0, W) + 30 * math.sin(t + i)) % W; y = (r.uniform(0, H) + t * 140 * r.uniform(0.5, 1.4)) % H
        S.blob(c, x, y, r.uniform(2, 4), r.uniform(2, 4), (235, 242, 255), 0.6, add=True)
    _actor(c, t, u, p.get("actor"))


@E.scene("lightning_storm")
def lightning_storm(c, t, u, p):
    E.stage(c, "STORM", ground_y=p.get("ground", 1420), ground_col=INK, t=t)
    S.clouds_layer(c, t, 0, (16, 18, 30), 0.95, [(420, 2.4, 8, 5, 31), (760, 3.0, 12, 5, 41)])
    if (u * 2) % p.get("period", 2.6) < 0.12:
        S.flash(c, 0.3, CYANW)
        S.lightning(c, W * p.get("bx", 0.3), 60, W * p.get("bx", 0.3) + 90, p.get("ground", 1420) - 120,
                    1.0, seed=int(u * 5) + 1)
    _actor(c, t, u, p.get("actor"))


# ============================================================ water
@E.scene("sea_raft")
def sea_raft(c, t, u, p):
    E.stage(c, p.get("sky", "STORM"), t=t)
    S.glow(c, W * 0.5, 480, 260, p.get("glow", (120, 130, 170)), 0.22)
    for k, (yb, clr, amp, sp) in enumerate([(1180, (18, 34, 44), 26, 0.5), (1360, (10, 22, 30), 40, 0.8),
                                            (1560, (5, 12, 18), 60, 1.1)]):   # ocean swells
        path = skia.Path(); path.moveTo(-40, H)
        for x in range(-40, W + 60, 36):
            path.lineTo(x, yb + amp * math.sin(x * 0.006 + t * sp + k))
        path.lineTo(W + 40, H); path.close()
        c.drawPath(path, skia.Paint(AntiAlias=True, Color=col(clr, 0.97)))
    rx = p.get("raft_x", 0.5) * W; ry = 1340 + 24 * math.sin(t * 0.8)
    def draw(cc):                                                       # small raft
        cc.drawPath(skia.Path().addRoundRect(skia.Rect.MakeLTRB(rx - 140, ry, rx + 140, ry + 34), 16, 16) or skia.Path(),
                    skia.Paint(AntiAlias=True, Color=col(S.N.WHITE)))
    S.silo(c, draw, rim=AMBER, rim_a=0.4, tint=INK2)
    for fin in p.get("fins", []):                                      # optional shark fins (dorsal + wake)
        fx = ((fin + t * 0.04) % 1.0) * W; fy = 1452 + 10 * math.sin(t * 1.3 + fin * 9)
        S.soft_rect(c, fx - 60, fy + 18, fx + 60, fy + 40, (120, 150, 175), 0.22, blur=14)   # pale wake
        tri = skia.Path(); tri.moveTo(fx, fy - 56); tri.quadTo(fx + 30, fy - 20, fx + 44, fy)
        tri.lineTo(fx - 18, fy); tri.close()
        c.drawPath(tri, skia.Paint(AntiAlias=True, Color=col((4, 9, 14), 0.98)))
        c.drawPath(tri, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=4,   # wet edge
                   Color=col((150, 195, 225), 0.5), ImageFilter=skia.ImageFilters.Blur(3, 3)))
    acts = p.get("actors") or ([p["actor"]] if p.get("actor") else [])
    for a in acts:
        a = dict(a); a.setdefault("y", ry - 6); a.setdefault("x", p.get("raft_x", 0.5))
        _actor(c, t, u, a)


@E.scene("water_plane")
def water_plane(c, t, u, p):
    """An airliner floating on water (ditching), optional figures standing out on the wing."""
    E.stage(c, p.get("sky", "DUSK"), t=t)
    S.glow(c, W * 0.5, 460, 300, p.get("glow", (150, 170, 210)), 0.22)
    for k, (yb, clr, amp, sp) in enumerate([(1300, (16, 30, 42), 20, 0.5), (1480, (8, 18, 28), 34, 0.8)]):
        path = skia.Path(); path.moveTo(-40, H)
        for x in range(-40, W + 60, 36): path.lineTo(x, yb + amp * math.sin(x * 0.006 + t * sp + k))
        path.lineTo(W + 40, H); path.close()
        c.drawPath(path, skia.Paint(AntiAlias=True, Color=col(clr, 0.97)))
    px = p.get("plane_x", 0.5) * W; py = 1300 + 10 * math.sin(t * 0.6)
    def jet(cc):                                                       # fuselage + swept wing + tail
        cc.drawOval(skia.Rect.MakeLTRB(px - 420, py - 56, px + 300, py + 30), skia.Paint(AntiAlias=True, Color=col(S.N.WHITE)))
        cc.drawRect(skia.Rect.MakeLTRB(px - 470, py - 18, px - 400, py + 14), skia.Paint(Color=col(S.N.WHITE)))  # nose
        wing = skia.Path(); wing.moveTo(px - 60, py - 30); wing.lineTo(px + 230, py - 70)                        # swept wing
        wing.lineTo(px + 250, py - 50); wing.lineTo(px - 40, py + 6); wing.close()
        cc.drawPath(wing, skia.Paint(AntiAlias=True, Color=col(S.N.WHITE)))
        tail = skia.Path(); tail.moveTo(px + 240, py - 20); tail.lineTo(px + 300, py - 150); tail.lineTo(px + 340, py - 150)
        tail.lineTo(px + 320, py - 10); tail.close()
        cc.drawPath(tail, skia.Paint(AntiAlias=True, Color=col(S.N.WHITE)))
    S.silo(c, jet, rim=AMBER, rim_a=0.4, tint=INK2)
    for wx in p.get("on_wing", []):                                   # evacuees standing on the wing
        S._mini(c, px + wx * 260, py - 70, 0.52, color=(40, 44, 60), rim=(120, 150, 200))
    _actor(c, t, u, p.get("actor"))


@E.scene("underwater")
def underwater(c, t, u, p):
    S.sky(c, [(0.0, (10, 40, 56)), (0.5, (6, 26, 40)), (1.0, (2, 10, 18))])
    for tx, ta in p.get("torches", [(0.5, 0.5)]):                      # cold light cones from above
        S.glow(c, tx * W, 120, 420, (150, 210, 235), 0.2 * ta)
    r = np.random.RandomState(3)                                       # rising bubbles
    for i in range(26):
        x = (r.uniform(0, W) + 20 * math.sin(t + i)) % W; y = (H - (t * 90 * r.uniform(0.5, 1.5) + i * 70) % H)
        S.blob(c, x, y, r.uniform(3, 8), r.uniform(3, 8), (180, 220, 240), 0.3, add=True)
    _actor(c, t, u, p.get("actor"))


@E.scene("flood")
def flood(c, t, u, p):
    E.stage(c, p.get("sky", "DUSK"), ground_y=1480, ground_col=(16, 14, 12), t=t)
    for x in (W * 0.16, W * 0.84):                                     # street buildings
        S.soft_rect(c, x - 120, 1480 - 520, x + 120, 1480, (10, 11, 17), 0.96)
    wx = lerp(-300, W * 0.62, eout(seg(u, 0.3, p.get("hit", 2.8))))     # a wall of fluid sweeps in from the left
    fluid = p.get("fluid", (60, 36, 16)); crest = 760
    wave = skia.Path(); wave.moveTo(-60, H); wave.lineTo(-60, 820)
    xs = list(range(-60, int(wx), 30))
    for x in xs:                                                         # receding body behind the front
        wave.lineTo(x, 820 - 60 * math.sin(x * 0.01 + t * 2))
    wave.lineTo(wx, crest)                                               # the leading crest
    wave.quadTo(wx + 120, crest + 40, wx + 60, 1040)                     # curling lip plunging to the street
    wave.lineTo(wx + 30, H); wave.close()
    c.drawPath(wave, skia.Paint(AntiAlias=True, Color=col(fluid, 0.97)))
    c.drawPath(wave, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=7,   # sticky crest rim
               Color=col(E.lerp3(fluid, (200, 150, 90), 0.6), 0.55), ImageFilter=skia.ImageFilters.Blur(5, 5)))
    for i in range(5):                                                  # tumbling debris on the front
        dy = crest + 60 + (i * 70 + t * 160) % 320
        S.blob(c, wx - 20 + 26 * math.sin(t * 2 + i), dy, 16, 11, E.lerp3(fluid, (0, 0, 0), 0.3), 0.9)
    _actor(c, t, u, p.get("actor"))


# ============================================================ places
@E.scene("jungle")
def jungle(c, t, u, p):
    E.stage(c, "JUNG", t=t)
    S.mist(c, t, 720, (56, 108, 78), 0.2)
    S.rays(c, W * 0.6, -120, (195, 238, 150), 0.18, t)
    S.forest_trees(c, t, pan=p.get("pan", 0.0) * t,
                   rows=[(10, 110, 1250, 26, (18, 46, 36), 0.4 if p.get("pan") else 0.0, 31),
                         (5, 170, 1280, 58, (9, 24, 20), 0.85 if p.get("pan") else 0.0, 32)])
    S.soft_rect(c, 0, 1300, W, H, (6, 14, 11), 0.97)
    S.ferns(c, t, 1372, n=6, color=(5, 15, 11), seed=3)
    S.fireflies(c, t, 14, (255, 212, 120), 680, 1250, seed=4)
    _actor(c, t, u, p.get("actor"))


@E.scene("cave")
def cave(c, t, u, p):
    S.sky(c, [(0.0, (8, 10, 16)), (1.0, (3, 4, 8))])
    rock = skia.Path(); rock.moveTo(0, 0); rock.lineTo(W, 0)           # jagged ceiling
    r = np.random.RandomState(6); x = W
    while x > 0:
        rock.lineTo(x, r.uniform(140, 360)); x -= 120
    rock.lineTo(0, 0); rock.close()
    c.drawPath(rock, skia.Paint(AntiAlias=True, Color=col((5, 6, 10))))
    S.soft_rect(c, 0, 1360, W, H, (4, 5, 9), 0.98)                     # cave floor / water
    S.glow(c, p.get("lamp", 0.5) * W, 1200, 260, (255, 220, 150), 0.4)  # head-lamp pool
    _actor(c, t, u, p.get("actor"))


@E.scene("rubble")
def rubble(c, t, u, p):
    E.stage(c, "STORM", t=t)
    S.soft_rect(c, 0, 0, W, H, (40, 34, 30), 0.35)                     # dust
    r = np.random.RandomState(7)
    for i in range(10):                                               # tilted slabs
        x = r.uniform(0, W); y = r.uniform(700, 1500); w = r.uniform(180, 420); h = r.uniform(40, 120)
        c.save(); c.translate(x, y); c.rotate(r.uniform(-25, 25))
        c.drawRect(skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2), skia.Paint(AntiAlias=True, Color=col((9, 10, 14), 0.97)))
        c.restore()
    S.glow(c, p.get("beam", 0.5) * W, 480, 300, (200, 220, 255), 0.22 * seg(u, 1.5, 3.0))  # rescue light from above
    S.motes(c, t, 40, (150, 140, 130), 0.3, speed=18, seed=9)
    _actor(c, t, u, p.get("actor"))


@E.scene("crowd")
def crowd(c, t, u, p):
    E.stage(c, p.get("sky", "DUSK"), ground_y=1440, ground_col=(12, 12, 18), t=t)
    for x in (W * 0.12, W * 0.3, W * 0.7, W * 0.88):                   # town-square facades
        hh = 360 + (hash(int(x)) % 180)
        S.soft_rect(c, x - 90, 1440 - hh, x + 90, 1440, (10, 11, 17), 0.96)
        S.soft_rect(c, x - 40, 1440 - hh + 60, x - 10, 1440 - hh + 110, GOLD, 0.3)   # lit window
    r = np.random.RandomState(p.get("seed", 2))                       # many small figures
    jig = p.get("jig", 0.0)
    for i in range(p.get("n", 18)):
        bx = 120 + (i % 9) * (W - 240) / 8; by = 1380 - (i // 9) * 70
        off = jig * 30 * math.sin(t * 6 + i)
        S._mini(c, bx + off, by + abs(off) * 0.4, 0.8, color=(60, 64, 82), rim=(84, 90, 112))
    _actor(c, t, u, p.get("actor"))


@E.scene("interior")
def interior(c, t, u, p):
    E.stage(c, "VOID", ground_y=p.get("floor", 1440), ground_col=INK2, t=t)
    wx = p.get("win", 0.76)
    S.soft_rect(c, wx * W - 180, 520, wx * W + 180, 1040, (40, 52, 80), 0.6)
    S.soft_rect(c, wx * W - 180, 520, wx * W + 180, 1040, (120, 150, 200), 0.22, blur=20)
    for g in p.get("glows", []):                                      # e.g. a monitor / lamp
        S.glow(c, g[0] * W, g[1], g[2], g[3] if len(g) > 3 else GOLD, 0.5)
    for a in p.get("actors", []):
        _actor(c, t, u, a)
    _actor(c, t, u, p.get("actor"))


@E.scene("hospital")
def hospital(c, t, u, p):
    E.stage(c, "VOID", ground_y=1480, ground_col=INK2, t=t)
    bx, by = CX, 1240
    def bed(cc):                                                      # a bed silhouette
        cc.drawRect(skia.Rect.MakeLTRB(bx - 260, by, bx + 260, by + 40), skia.Paint(Color=col(S.N.WHITE)))
        cc.drawRect(skia.Rect.MakeLTRB(bx - 260, by - 160, bx - 240, by + 120), skia.Paint(Color=col(S.N.WHITE)))
    S.silo(c, bed, rim=(150, 200, 235), rim_a=0.4, tint=INK2)
    S.rig.figure  # (figure lying is drawn by actor with pose 'curl' low on the bed)
    beep = 0.4 + 0.4 * (math.sin(t * 3) > 0.9)                        # monitor blip
    S.glow(c, bx + 300, 980, 70, (120, 240, 160), 0.4 * beep)
    a = p.get("actor") or {"pose": "curl", "x": 0.5, "y": by - 10, "s": 0.7, "rim": "COLD"}
    _actor(c, t, u, a)


@E.scene("ship_deck")
def ship_deck(c, t, u, p):
    E.stage(c, p.get("sky", "STORM"), t=t)
    for k, (yb, clr, amp, sp) in enumerate([(1360, (10, 22, 30), 40, 0.8), (1560, (5, 12, 18), 60, 1.1)]):
        path = skia.Path(); path.moveTo(-40, H)
        for x in range(-40, W + 60, 36): path.lineTo(x, yb + amp * math.sin(x * 0.006 + t * sp + k))
        path.lineTo(W + 40, H); path.close()
        c.drawPath(path, skia.Paint(AntiAlias=True, Color=col(clr, 0.97)))
    sx = p.get("ship_x", 0.5) * W; tilt = p.get("tilt", 8) * math.sin(t * 0.6)
    def hull(cc):
        cc.save(); cc.translate(sx, 1300); cc.rotate(tilt)
        hp = skia.Path(); hp.moveTo(-320, 0); hp.lineTo(320, 0); hp.lineTo(260, 90); hp.lineTo(-260, 90); hp.close()
        cc.drawPath(hp, skia.Paint(AntiAlias=True, Color=col(S.N.WHITE)))
        cc.drawRect(skia.Rect.MakeLTRB(-40, -260, 40, 0), skia.Paint(Color=col(S.N.WHITE)))   # mast
        cc.restore()
    S.silo(c, hull, rim=AMBER, rim_a=0.4, tint=INK2)
    _actor(c, t, u, p.get("actor"))


@E.scene("space")
def space(c, t, u, p):
    S.sky(c, [(0.0, (4, 5, 12)), (1.0, (1, 1, 4))])
    r = np.random.RandomState(1)
    for i in range(120):
        S.blob(c, r.uniform(0, W), r.uniform(0, H), r.uniform(1, 2.6), r.uniform(1, 2.6), (235, 240, 255), r.uniform(0.3, 0.9), add=True)
    if p.get("moon"):                                                  # pale cratered moon
        mx, my, mr = p["moon"]
        S.glow(c, mx * W, my * H, mr * W * 1.3, (200, 205, 220), 0.18)
        S.blob(c, mx * W, my * H, mr * W, mr * W, (176, 180, 196), 0.95)
        rr = np.random.RandomState(8)
        for i in range(7):
            cx = mx * W + rr.uniform(-mr * W * 0.7, mr * W * 0.7); cy = my * H + rr.uniform(-mr * W * 0.7, mr * W * 0.7)
            if (cx - mx * W) ** 2 + (cy - my * H) ** 2 < (mr * W * 0.82) ** 2:
                S.blob(c, cx, cy, rr.uniform(8, 22), rr.uniform(8, 22), (150, 154, 170), 0.5)
    ex, ey, er = p.get("earth", (0.5, 1.7, 0.9))                       # Earth limb
    S.glow(c, ex * W, ey * H, er * W, (60, 110, 180), 0.5)
    S.blob(c, ex * W, ey * H, er * W * 0.8, er * W * 0.8, (30, 70, 130), 0.9)
    S.soft_rect(c, 0, int(ey * H - er * W * 0.8) - 20, W, int(ey * H - er * W * 0.8) + 30, (150, 200, 255), 0.3, blur=30)
    cr = p.get("craft")                                               # command + service module
    if cr:
        cx, cy, cs = cr; cx *= W; cy *= H; brk = p.get("broken", 0.0)
        c.save(); c.translate(cx, cy); c.rotate(14 + 6 * math.sin(t * 0.5) + brk * 40 * math.sin(t * 9)); c.scale(cs, cs)
        def ship(cc):
            cone = skia.Path(); cone.moveTo(0, -120); cone.lineTo(70, 40); cone.lineTo(-70, 40); cone.close()  # capsule
            cc.drawPath(cone, skia.Paint(AntiAlias=True, Color=col(S.N.WHITE)))
            cc.drawRect(skia.Rect.MakeLTRB(-70, 40, 70, 320), skia.Paint(Color=col(S.N.WHITE)))               # service module
            cc.drawRect(skia.Rect.MakeLTRB(-150, 150, -70, 230), skia.Paint(Color=col(S.N.WHITE)))            # dish
        S.silo(c, ship, rim=AMBER, rim_a=0.5, tint=INK2)
        S.glow(c, 0, -40, 26, (255, 220, 160), 0.6)                   # cabin window
        if brk > 0.3:                                                  # venting debris on the explosion
            for i in range(9):
                a = i * 0.7 + t * 2; d = 60 + (t * 220 + i * 40) % 300
                S.blob(c, 60 + d * math.cos(a), 220 + d * math.sin(a), 7, 5, (230, 200, 150), 0.7 * brk, add=True)
        c.restore()
    _actor(c, t, u, p.get("actor"))


@E.scene("canyon")
def canyon(c, t, u, p):
    S.sky(c, [(0.0, (120, 110, 150)), (0.3, (70, 54, 74)), (1.0, (20, 14, 22))])   # bright sky sliver up top
    S.glow(c, CX, 120, 300, (255, 220, 170), 0.3)
    gap = p.get("gap", 0.22)
    lw = skia.Path(); lw.moveTo(0, 0); lw.lineTo(W * (0.5 - gap), 0)             # left canyon wall
    lw.lineTo(W * (0.5 - gap * 0.5), 560); lw.lineTo(W * (0.5 - gap * 0.9), 1100); lw.lineTo(W * 0.42, H); lw.lineTo(0, H); lw.close()
    rw = skia.Path(); rw.moveTo(W, 0); rw.lineTo(W * (0.5 + gap), 0)             # right canyon wall
    rw.lineTo(W * (0.5 + gap * 0.5), 560); rw.lineTo(W * (0.5 + gap * 0.9), 1100); rw.lineTo(W * 0.58, H); rw.lineTo(W, H); rw.close()
    for wall, rim_x in ((lw, 1), (rw, -1)):
        c.drawPath(wall, skia.Paint(AntiAlias=True, Color=col((12, 11, 16), 0.99)))
    S.soft_rect(c, W * (0.5 - gap), 0, W * (0.5 - gap) + 10, 1100, (150, 130, 120), 0.3, blur=8)
    if p.get("boulder"):
        bx, by = p.get("bpos", (0.42 * W, 1180))
        S.blob(c, bx, by, 150, 120, (8, 9, 13), 0.99); S.blob(c, bx - 40, by - 40, 60, 40, (40, 36, 42), 0.4, blur=14)
    _actor(c, t, u, p.get("actor"))


@E.scene("crevasse")
def crevasse(c, t, u, p):
    S.sky(c, [(0.0, (120, 150, 190)), (0.25, (50, 80, 120)), (1.0, (6, 14, 26))])
    S.glow(c, CX, 60, 320, (200, 225, 255), 0.3)                                # light from the surface opening
    for side in (-1, 1):                                                        # blue-ice walls
        w = skia.Path(); w.moveTo(CX + side * 120, 0)
        w.lineTo(CX + side * 360, 520); w.lineTo(CX + side * 300, 1200); w.lineTo(CX + side * 520, H)
        w.lineTo(CX + side * W, H); w.lineTo(CX + side * W, 0); w.close()
        c.drawPath(w, skia.Paint(AntiAlias=True, Color=col((14, 26, 44), 0.98)))
        S.soft_rect(c, CX + side * 118, 0, CX + side * 128, 1200, (150, 200, 240), 0.25, blur=10)
    S.motes(c, t, 26, (200, 225, 255), 0.3, speed=-40, seed=3)                  # drifting ice crystals
    a = p.get("actor") or {"pose": "curl", "x": 0.5, "y": 1360, "s": 0.6, "rim": "COLD"}
    _actor(c, t, u, a)


@E.scene("plane_air")
def plane_air(c, t, u, p):
    E.stage(c, p.get("sky", "STORM"), t=t)
    if p.get("clouds"):
        S.clouds_layer(c, t, 0, p.get("ccol", (18, 20, 34)), 0.9, [(520, 2.6, 8, 5, 31), (900, 3.2, 12, 5, 41)])
    px = p.get("px", 0.5); py = p.get("py", 760)
    S.airplane(c, px * W if px <= 2 else px, py, p.get("ps", 0.62), bank=p.get("bank", -8), u=u, broken=p.get("broken", 0.0))
    _actor(c, t, u, p.get("actor"))


# ============================================================ animals
@E.scene("beast")
def beast(c, t, u, p):
    """A dangerous animal menacing the lit human. kind 'bear' (bulky) or 'cat' (lean); rear in [0,1] rises on
    the hind legs; give `to` (and optional `from`) as W-fractions to charge toward the figure, else `bx`."""
    kind = p.get("kind", "bear")
    E.stage(c, p.get("sky", "JUNG" if kind == "cat" else "DUSK"), ground_y=p.get("ground", 1400),
            ground_col=p.get("gcol", INK), t=t)
    if p.get("rays"): S.rays(c, W * 0.6, -120, (180, 220, 150), 0.14, t)
    _actor(c, t, u, p.get("actor"))                                    # the human (drawn behind)
    gy = p.get("ground", 1400)
    bx = lerp(p.get("from", 1.05) * W, p["to"] * W, eout(seg(u, 0.2, p.get("span", 2.0)))) if "to" in p else p.get("bx", 0.68) * W
    s = p.get("bscale", 1.0); rear = p.get("rear", 0.0); face = p.get("bface", -1)
    gait = 10 * math.sin(t * 7) * (1 - rear)
    def body(cc):
        cc.save(); cc.translate(bx, gy - 20); cc.scale(s * face, s); cc.rotate(-26 * rear)
        bw, bh = (150, 92) if kind == "bear" else (150, 60)
        cc.drawOval(skia.Rect.MakeLTRB(-bw, -bh - 150, bw * 0.35, -150 + bh), skia.Paint(AntiAlias=True, Color=col(S.N.WHITE)))
        cc.drawOval(skia.Rect.MakeLTRB(-bw - 70, -150 - bh - 40, -bw + 40, -150 + 30),                  # shoulders / hump
                    skia.Paint(AntiAlias=True, Color=col(S.N.WHITE)))
        hx, hy = -bw - 40, -150 - (bh if kind == "bear" else bh + 10)                                   # head
        cc.drawOval(skia.Rect.MakeLTRB(hx - 70, hy - 54, hx + 30, hy + 46), skia.Paint(AntiAlias=True, Color=col(S.N.WHITE)))
        cc.drawRect(skia.Rect.MakeLTRB(hx - 96, hy - 14, hx - 56, hy + 30), skia.Paint(Color=col(S.N.WHITE)))  # snout
        for ex in ((hx - 50, -28), (hx - 14, -22)) if not kind == "bear" else ((hx - 44, -40), (hx - 8, -40)):  # ears
            cc.drawOval(skia.Rect.MakeLTRB(ex[0] - 18, hy + ex[1] - 18, ex[0] + 18, hy + ex[1] + 18), skia.Paint(Color=col(S.N.WHITE)))
        legw = 40 if kind == "bear" else 28                                                            # four bent legs
        lp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=legw,
                        StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join, Color=col(S.N.WHITE))
        for i, lx in enumerate((-bw - 10, -bw + 44, bw * 0.02, bw * 0.16)):
            top = -150 + bh - 24
            if rear and i < 2:                                                                          # raised forepaws
                lg = skia.Path(); lg.moveTo(lx, top); lg.lineTo(lx - 54, top - 70); cc.drawPath(lg, lp); continue
            drop = (150 if i % 2 else 172) + (gait if i % 2 else -gait); sw = 22 * (-1 if i % 2 else 1)
            lg = skia.Path(); lg.moveTo(lx, top); lg.lineTo(lx + sw, top + drop * 0.55)                 # upper
            lg.lineTo(lx + sw * 0.2, top + drop); cc.drawPath(lg, lp)                                   # lower + paw
        if kind == "cat":                                                                               # tail
            tp = skia.Path(); tp.moveTo(bw * 0.3, -150); tp.quadTo(bw * 0.9, -150 - 90 + 30 * math.sin(t * 4), bw * 1.1, -150 + 40)
            cc.drawPath(tp, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=26, StrokeCap=skia.Paint.kRound_Cap, Color=col(S.N.WHITE)))
        cc.restore()
    S.silo(c, body, rim=p.get("brim", (235, 120, 90)), rim_a=0.5, tint=(8, 7, 10))
    S.glow(c, bx - (bw := 150) * face - 20 * face, gy - 170 - (p.get("rear", 0) * 120), 20, (240, 90, 70), 0.5 + 0.3 * rear)  # eye-shine
    if p.get("fire"):                                                                                   # a campfire to scare it off
        fx, fy = p["fire"][0] * W, gy - 10
        S.glow(c, fx, fy - 40, 150 + 30 * math.sin(t * 9), (255, 160, 70), 0.6)
        for i in range(8):
            S.blob(c, fx + 20 * math.sin(t * 6 + i), fy - 30 - (i * 10 + t * 120) % 90, 10, 16, (255, 180, 90), 0.6, add=True)


# ============================================================ plain fallbacks
@E.scene("walk_land")
def walk_land(c, t, u, p):
    E.stage(c, p.get("sky", "DUSK"), ground_y=p.get("ground", 1380), ground_col=p.get("gcol", INK), t=t)
    if p.get("rays"): S.rays(c, W * 0.7, -120, GOLD, 0.14, t)
    a = p.get("actor") or {"pose": "walk", "walk_in": [0.25, 0.55], "y": p.get("ground", 1380) - 30, "s": 0.58}
    _actor(c, t, u, a)


@E.scene("stand_look")
def stand_look(c, t, u, p):
    E.stage(c, p.get("sky", "DUSK"), ground_y=p.get("ground", 1380), ground_col=p.get("gcol", INK), t=t)
    if p.get("rays"): S.rays(c, W * 0.68, -120, p.get("ray_c", GOLD), 0.14, t)
    gy = p.get("ground", 1380) - 30
    acts = p.get("actors") or [p.get("actor") or {"pose": "stand", "x": 0.5, "s": 0.6}]
    for a in acts:
        a = dict(a); a.setdefault("y", gy); a.setdefault("pose", "stand")
        _actor(c, t, u, a)


# ============================================================ added for Feb/Mar
@E.scene("crocodile")
def crocodile(c, t, u, p):
    """A swamp/river at dusk; a long crocodile silhouette with a ridged back and long snout. `roll` in [0,1]
    spins it (the death roll); `cx` river position; the victim is the beat `actor`."""
    E.stage(c, p.get("sky", "DUSK"), t=t)
    S.glow(c, W * 0.5, 480, 280, p.get("glow", (120, 130, 100)), 0.2)
    for k, (yb, clr, amp, sp) in enumerate([(1200, (18, 34, 30), 20, 0.5), (1380, (10, 24, 20), 34, 0.8),
                                            (1560, (5, 14, 11), 54, 1.1)]):   # river swells
        path = skia.Path(); path.moveTo(-40, H)
        for x in range(-40, W + 60, 36):
            path.lineTo(x, yb + amp * math.sin(x * 0.006 + t * sp + k))
        path.lineTo(W + 40, H); path.close()
        c.drawPath(path, skia.Paint(AntiAlias=True, Color=col(clr, 0.97)))
    _actor(c, t, u, p.get("actor"))
    cx = p.get("cx", 0.5) * W; cy = 1300 + 10 * math.sin(t * 0.7); roll = p.get("roll", 0.0)
    def croc(cc):
        cc.save(); cc.translate(cx, cy); cc.rotate(40 * roll * math.sin(t * 5))   # death-roll spin
        cc.drawOval(skia.Rect.MakeLTRB(-260, -36, 160, 48), skia.Paint(AntiAlias=True, Color=col(S.N.WHITE)))   # body
        cc.drawRect(skia.Rect.MakeLTRB(150, -26, 330, 10), skia.Paint(Color=col(S.N.WHITE)))                    # long snout
        cc.drawPath(skia.Path().addPoly([skia.Point(-260, -30), skia.Point(-420, -4), skia.Point(-260, 20)], True) or skia.Path(),
                    skia.Paint(AntiAlias=True, Color=col(S.N.WHITE)))                                            # tail
        rp = skia.Path(); rp.moveTo(-200, -36)                                                                  # ridged back
        for i in range(8): rp.lineTo(-200 + i * 44, -36 - (16 if i % 2 else 4))
        cc.drawPath(rp, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=10, Color=col(S.N.WHITE)))
        cc.restore()
    S.silo(c, croc, rim=p.get("brim", (235, 120, 90)), rim_a=0.5, tint=(9, 11, 8))
    S.glow(c, cx + 140, cy - 24, 14, (240, 90, 70), 0.6)                                                        # eye-shine
    for i in range(5):
        S.blob(c, cx - 40 + 50 * math.sin(t * 3 + i), cy + 60 + 16 * math.sin(t * 4 + i), 12, 8, (170, 180, 175), 0.3 * (roll + 0.3), add=True)


@E.scene("waterfall")
def waterfall(c, t, u, p):
    """A tall cascade plunging down the frame with mist below and dark cliffs at the sides. `fall` in [0,1] drops
    the actor over the lip (set the beat `actor` with pose 'fall')."""
    S.sky(c, [(0.0, (30, 40, 58)), (1.0, (12, 18, 30))])
    for x in (W * 0.1, W * 0.9):                                                                                # cliff walls
        S.soft_rect(c, x - 180, 0, x + 180, H, (8, 12, 18), 0.97)
    lip = p.get("lip", 420)
    S.soft_rect(c, W * 0.24, lip - 30, W * 0.76, lip, (20, 30, 44), 0.9)                                        # top ledge
    r = np.random.RandomState(7)
    for i in range(44):                                                                                        # falling water columns
        wx = W * 0.26 + (i / 44.0) * (W * 0.48) + 6 * math.sin(t * 2 + i)
        yy = (lip + (t * 900 + i * 90) % (H - lip))
        S.soft_rect(c, wx - 9, yy, wx + 9, yy + 150, (150, 185, 215), 0.22, blur=6)
    S.soft_rect(c, W * 0.24, lip, W * 0.76, H, (110, 150, 185), 0.14, blur=22)                                  # sheet haze
    for i in range(16):                                                                                        # mist at the base
        S.blob(c, W * 0.5 + r.uniform(-420, 420), H - 160 + 40 * math.sin(t * 1.5 + i), r.uniform(60, 120), r.uniform(30, 60),
               (200, 220, 240), 0.1, add=True)
    _actor(c, t, u, p.get("actor"))


@E.scene("volcano")
def volcano(c, t, u, p):
    """A volcanic cone against an ash sky, glowing crater, falling embers. `erupt` in [0,1] throws a bright
    column + pyroclastic glow; the beat `actor` (a villager) can stand at the foot or be omitted."""
    S.sky(c, [(0.0, (40, 22, 20)), (0.55, (26, 16, 18)), (1.0, (10, 8, 10))])
    erupt = p.get("erupt", 0.0)
    cone = skia.Path(); cx = p.get("cx", 0.52) * W
    cone.moveTo(cx - 520, H); cone.lineTo(cx - 130, 560); cone.lineTo(cx + 110, 560); cone.lineTo(cx + 560, H); cone.close()
    c.drawPath(cone, skia.Paint(AntiAlias=True, Color=col((12, 9, 10), 0.98)))
    S.glow(c, cx - 10, 560, 150 + 60 * erupt + 20 * math.sin(t * 8), (255, 110, 50), 0.4 + 0.4 * erupt)         # crater glow
    if erupt > 0.05:
        S.soft_rect(c, cx - 70, 180, cx + 50, 580, (255, 140, 60), 0.3 * erupt, blur=30)                        # eruption column
        S.glow(c, cx, 420, 320 * erupt, (240, 90, 40), 0.35 * erupt)
        for i in range(int(26 * erupt)):                                                                        # embers
            ex = cx + (hash(i) % 700 - 350) * erupt; ey = 560 - (i * 20 + t * 240) % 520
            S.blob(c, ex, ey, 6, 9, (255, 170, 90), 0.7, add=True)
        pf = eout(seg(u, 0.2, 2.2))                                                                             # pyroclastic sweep down the slope
        S.soft_rect(c, cx - 520, lerp(560, H, pf) - 80, cx + 560, lerp(560, H, pf) + 80, (90, 40, 30), 0.5 * erupt, blur=24)
    _actor(c, t, u, p.get("actor"))


@E.scene("warroom")
def warroom(c, t, u, p):
    """A dark early-warning / command control room: a wide wall screen with a radar sweep, console desks, and (on
    alert) pulsing red warning strips. `alert` in [0,1] floods the room red; `blips` adds launch marks."""
    S.sky(c, [(0.0, (12, 14, 22)), (1.0, (4, 5, 10))])
    al = p.get("alert", 0.0); pulse = 0.5 + 0.5 * math.sin(t * 6)
    sx0, sx1, sy0, sy1 = W * 0.14, W * 0.86, 360, 820                  # wall screen
    S.soft_rect(c, sx0, sy0, sx1, sy1, (26, 40, 62), 0.9)
    S.soft_rect(c, sx0, sy0, sx1, sy1, (90, 130, 190), 0.16, blur=18)
    c.drawRect(skia.Rect.MakeLTRB(sx0, sy0, sx1, sy1), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style,
               StrokeWidth=4, Color=col((120, 160, 210), 0.5)))
    sweep = (u * 0.18) % 1.0                                           # radar sweep line
    c.drawLine(sx0 + sweep * (sx1 - sx0), sy0, sx0 + sweep * (sx1 - sx0), sy1,
               skia.Paint(AntiAlias=True, StrokeWidth=3, Color=col((140, 200, 160), 0.4)))
    for bx, by in p.get("blips", []):                                 # red launch marks
        S.glow(c, sx0 + bx * (sx1 - sx0), sy0 + by * (sy1 - sy0), 40, (240, 80, 70), 0.7 * (0.5 + 0.5 * pulse))
    for gx in (0.2, 0.5, 0.8) if al > 0.01 else []:                   # red alarm strips
        S.soft_rect(c, gx * W - 90, 880, gx * W + 90, 912, (230, 60, 56), (0.3 + 0.5 * pulse) * al, blur=10)
    S.soft_rect(c, 0, 0, W, H, (180, 30, 26), 0.12 * al * pulse)       # red room flood
    S.soft_rect(c, 0, 1200, W, 1320, (20, 26, 40), 0.95)              # console desk
    S.glow(c, CX, 1230, 120, (90, 150, 210), 0.3)                     # console light
    _actor(c, t, u, p.get("actor") or {"pose": "stand", "x": 0.5, "y": 1360, "s": 0.54, "rim": "COLD"})


@E.scene("tower")
def tower(c, t, u, p):
    """A dignified, non-graphic skyscraper-emergency backdrop for the 9/11 rescuer stories: two tall tower
    silhouettes at dusk with scattered warm windows and smoke drifting high up. It NEVER depicts an impact
    or a collapse in progress — only the standing towers, haze, and rising smoke. `smoke` in [0,1] sets how
    much smoke drifts from the upper floors; the beat `actor` (a small rescuer/evacuee) can stand at the foot."""
    S.sky(c, [(0.0, (48, 42, 54)), (0.5, (30, 28, 40)), (1.0, (13, 12, 18))])
    sm = p.get("smoke", 0.0)
    body = skia.Paint(AntiAlias=True, Color=col((10, 10, 15), 0.98))
    win = skia.Paint(AntiAlias=True, Color=col((214, 182, 120), 0.13))
    for bx, bw, top, sd in ((0.40, 148, 230, 11), (0.60, 148, 160, 23)):
        x = bx * W
        c.drawRect(skia.Rect.MakeLTRB(x - bw / 2, top, x + bw / 2, H), body)
        for i in range(26):                                                    # faint warm windows (deterministic)
            wy = top + 50 + (hash((sd, i)) % 100000) / 100000 * (H - 140 - top)
            wx = x - bw / 2 + 16 + (hash((sd, i, 9)) % 100000) / 100000 * (bw - 46)
            c.drawRect(skia.Rect.MakeLTRB(wx, wy, wx + 15, wy + 21), win)
    if sm > 0.02:                                                              # smoke drifting high up only
        for i in range(int(16 * sm)):
            sx = 0.5 * W + (hash(i * 7) % 240 - 120)
            sy = 250 - (i * 18 + t * 42) % 280
            S.blob(c, sx, sy, 58, 70, (62, 60, 68), 0.26 * sm)
        S.soft_rect(c, 0.34 * W, 150, 0.68 * W, 330, (52, 50, 58), 0.30 * sm, blur=40)
    _actor(c, t, u, p.get("actor"))
