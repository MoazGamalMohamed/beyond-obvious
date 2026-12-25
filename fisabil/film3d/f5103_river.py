"""FILM 51, scene 3: how he was lost the first time.

Lines: 0 Z he was lost for the first time 95 million years ago! | 1 B that was before the office opened! | 2 Z there were great rivers in the desert! | 3 B rivers in the desert?! and who swam in them? | 4 Z fish with a saw... longer than seven metres! | 5 B and he fished here? does he have a licence? | 6 Z then he died... mud and sand covered him! | 7 B and he slept alone all this time? | 8 Z until a man came with a small hammer!"""
import math
import random

try:
    import aqua as AQ
    import bpy
    import bronze as Z
    import cola as CO
    import frost
    import godwit as P
    import grove as GR
    import kit as K
    import lost as O
    import marac as L
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import plug as Q
    import punch as R
    import taiga as A
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import cam, live
    from lake import rowboat
    from milpa import glow
    from post import CREAM, INK, LEATHER
    import strata as S0
    import taxi as T0
    import iceship as D0
    import circus as C0
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    import atlas as M0
    import lostprop as L0
    import milky as Y0
    import roost as N0
    from atlas import Chart, Crab, Sea, coast, palm, swell, town
    from lostprop import BELL, BONE, DUNE, PAPR, PURP, SAIL, SKIN, Bones, Report, Sawfish, Spino, carton, clerk, counter, dbell, crate, dunes, guide, hammer, nizar, person, purple, rain, shelves, slab, spine, stamp, straw, stromer, table, tashman, ziad
    from milky import room, BRAS, IVOR, OLIV, STEEL
    from roost import COPP, BARK, STONE9
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi


def hnd(q, a, y=-.16):
    """Where a person's hand is when the arm is lifted by a (0 hangs down, PI / 2 straight out, PI up); q = +1 screen right, -1 left."""
    return (q * (.26 + .32 * math.sin(a)), y, .80 - .38 * math.cos(a))
SOURCES = [(0, 0, "University of Chicago"), (2, 2, "National Geographic"), (4, 4, "National Geographic")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_calendar)), dict(t0=w(1) - .3, f=live(s_closed)), dict(t0=w(2) - .3, f=live(s_rivers)), dict(t0=w(3) - .3, f=live(s_swim)),
            dict(t0=w(4) - .3, f=live(s_sawfish)), dict(t0=w(5) - .3, f=live(s_licence)), dict(t0=w(6) - .3, f=live(s_buried)), dict(t0=w(7) - .3, f=live(s_alone)),
            dict(t0=w(8) - .3, f=live(s_hammer))]


def s_calendar(S, T):
    """A wall calendar as big as a house in the dunes; its leaves tear off, thousands, a storm of paper; behind the last one the hot sand is suddenly green; Ziad holds on to the frame."""
    P.air("sand51", 1.35)
    dunes(0, 2)
    hb(O.WOOD(1), None, (.55, 7.0, 1.70), (1.52, .06, 1.62), bevel=.02)
    hb(IVOR(), None, (.55, 6.93, 1.62), (1.38, .01, 1.42), bevel=0)
    hb(S0.TOM(), None, (.55, 6.90, 2.96), (1.40, .03, .24), bevel=.01)
    for i in range(7):
        ring(BRAS(), None, (.55 - 1.2 + .4 * i, 6.90, 3.24), .075, .014, (0, PI / 2, 0))
    r = random.Random(3)
    PG = []
    for i in range(44):
        E = K.empty("pgs", (0, 0, 0))
        n, k = 12, 3
        X, Z_ = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, -1, k))
        o = K.mesh("pgs", np.zeros((n * k, 3)), OK.grid(n, k), IVOR(), E)
        for a in range(3):
            hb(INK(), E, (0, -.03, -.35 - .25 * a), (.30, .002, .025), bevel=0)
        PG.append((E, o, i / 44, r.uniform(-1, 1), r.uniform(.6, 1.4), X, Z_))
    z = ziad((0, 0, 0))
    GR = [palm(None, (x, y, .05), s, .16, i) for i, (x, y, s) in enumerate(((-3.4, 8.8, 1.5), (3.6, 9.6, 1.8), (-5.2, 11., 1.7)))]
    keylight(1.35, (0, 2.2, 1.8))

    def anim(t, lt, u):
        for i, o in enumerate(GR):
            q = ease(seg(u, .60 + .06 * i, .78 + .06 * i))
            o.scale = (max(.001, q) * (1.5, 1.8, 1.7)[i],) * 3
        for E, o, p, q, v, X, Z_ in PG:
            e = seg(u, .02 + .74 * p, .24 + .74 * p)
            if e <= 0 or e >= 1:
                E.location = (0, 0, -30)
                continue
            f = e * e
            E.location = (.55 - 6.5 * f + .4 * q * math.sin(6 * e), 6.86 - 4.2 * f * abs(q), 2.70 + 1.1 * f * (1 + q) + .2 * math.sin(9 * e))
            E.rotation_euler = (-1.4 * min(1, 4 * e) - 2 * e * v, 2.5 * f * q, 3 * f * q)
            b_ = .28 * math.sin(PI * min(1, 3 * e)) + .10 * math.sin(14 * t + 5 * q)
            sz = lerp(1.30, .55, ease(min(1, 2.5 * e)))
            A.put(o, np.stack([sz * X, b_ * sz * np.sin(2.6 * Z_ + 3 * t), sz * 1.9 * Z_ * .7], -1).reshape(-1, 3))
        z.location = (-1.55, 5.7, .03)
        w = math.sin(9 * t) * .02
        zi(T, t, z, (.44, -.02, 1.36 + w, .1, .2), (-.52, -.34, 1.12 + .10 * math.sin(3 * t), -.1, .3), 1, yaw=.30, pitch=-.08, lean=.06, tilt=.05 * math.sin(4 * t), brows=1.0, blink=lt - 1.5)
        dolly(ease(u), (-.9, .2, 1.25), (.6, -.65, 1.95), (-.2, 6.5, 1.52), (.05, 6.5, 1.60), lerp(25, 23, u), (.05, -.05))
        return {}
    return anim


def s_closed(S, T):
    """In the middle of a prehistoric marsh of ferns: the door of the office, only the door, with a sign that it is shut; Burghi hangs the sign up on it; a big foot walks by behind and the bell on the door rings."""
    P.air("rive51", 1.35)
    ground = K.pbr("b_mar", (.050, .095, .038), .9, bump=.8, bscale=8)
    dunes(0, 5, m=ground, amp=.10)
    hb(O.WOOD(1), None, (.2, 6.0, 1.3), (.70, .05, 1.28), bevel=.02)
    for q in (-1, 1):
        hb(O.WOOD(0), None, (.2 + .80 * q, 6.0, 1.35), (.10, .10, 1.38), bevel=.02)
    hb(O.WOOD(0), None, (.2, 6.0, 2.76), (.98, .12, .10), bevel=.02)
    hb(PETR(), None, (.2, 5.94, 2.10), (.48, .012, .36), bevel=.01)
    hb(PETR(), None, (.2, 5.94, .62), (.48, .012, .36), bevel=.01)
    ball(BRAS(), None, (.72, 5.86, 1.22), (.07, .07, .07))
    BL = K.empty("dbl", (.2, 5.80, 2.62))
    V.lathe("dbl", [(.12, -.20), (.10, -.12), (.07, -.02), (0, .02)], BRAS(), BL, n=40)
    ball(BRAS(), BL, (0, 0, -.21), .030)
    SG = K.empty("sig", (0, 0, 0))
    hb(S0.TOM(), SG, (0, 0, -.26), (.34, .02, .15), bevel=.01)
    ring(IVOR(), SG, (0, -.024, -.26), .085, .014, (PI / 2, 0, 0))
    hb(IVOR(), SG, (0, -.026, -.26), (.10, .004, .018), bevel=0)
    K.tube("sig", [(-.24, 0, -.12), (0, 0, .02), (.24, 0, -.12)], .008, LEATHER(), SG)
    r = random.Random(12)
    FR = []
    for i in range(26):
        x, y = r.uniform(-5.5, 5.5), r.choice((r.uniform(3.6, 4.6), r.uniform(7.2, 12)))
        if abs(x) < 1.7 and y < 5:
            x += 2.6 if x > 0 else -2.6
        E = K.empty("frn", (x, y, 0))
        for j in range(7):
            a = j * 2 * PI / 7 + r.random()
            L_ = r.uniform(.5, .9)
            K.tube("frn", [(0, 0, 0), (.45 * L_ * math.cos(a), .45 * L_ * math.sin(a), .75 * L_), (L_ * math.cos(a), L_ * math.sin(a), .55 * L_)], .045, (OLIV(), SKIN())[j % 2], E, [.5, 1.3, .1]).scale.z = 1
        FR.append((E, i))
    FT = K.empty("fot", (0, 0, 0))
    K.tube("fot", [(0, 0, .15), (.05, 0, 1.6), (-.35, 0, 3.4), (.1, 0, 5.2)], .55, SKIN(), FT, [.75, .72, 1.0, 1.35])
    for i in range(3):
        K.tube("fot", [(0, 0, .22), (.45, (i - 1) * .38, .18), (.85, (i - 1) * .60, .05)], .24, SKIN(), FT, [1.1, .95, .5])
        K.prim("cone", "fot", INK(), FT, loc=(.95, (i - 1) * .66, .07), rot=(0, PI / 2, 0), radius1=.10, radius2=.01, depth=.26, vertices=20)
    b = clerk()
    keylight(1.35, (0, 2.2, 1.7))

    def anim(t, lt, u):
        st = seg(u, .40, .60)
        FT.location = (lerp(-4.2, 2.35, ease(st)), 9.0, 1.9 * math.sin(PI * ease(st)))
        FT.rotation_euler = (0, .30 * math.cos(PI * st) * (0 < st < 1), 0)
        sh = math.exp(-7 * max(0, u - .60)) * (u > .60)
        BL.rotation_euler = (0, .6 * math.sin(26 * t) * sh, 0)
        hk = ease(seg(u, .10, .30))
        SG.location = (lerp(-.42, .2, hk), lerp(5.1, 5.86, hk), lerp(1.45, 1.86, hk) + .02 * math.sin(30 * t) * sh)
        SG.rotation_euler = (0, .12 * math.sin(5 * t) * (1 - .7 * hk) + .3 * math.sin(20 * t) * sh, 0)
        for E, i in FR:
            E.rotation_euler = (.04 * math.sin(1.5 * t + i) + .10 * math.sin(20 * t) * sh, .05 * math.sin(1.2 * t + 2 * i), 0)
        j = ease(seg(u, .60, .66))
        bu(T, t, lt, b, -1.05, 5.0, lerp(.35, -.25, j), z=.02 + .28 * math.sin(PI * seg(u, .60, .72)), look=(lerp(.5, .5, j), lerp(.4, 1., j)), wide=1.1 + .4 * j, brow=.7 + .6 * j, tilt=.05 * math.sin(3 * t), arms=(1.6, lerp(2.3, 1.6, hk)), blink=lt - 1.9)
        dolly(ease(u), (.75, .7, 1.35), (-.55, -.4, 1.75), (-.15, 6, 1.35), (.10, 6, 1.72), lerp(25, 22, u), (-.05, .05))
        return {}
    return anim


def s_rivers(S, T):
    """Out of the dry dunes: a crack, a glitter, then a whole river winds towards us between the copper dunes, palms and reeds shoot up at its sides; Ziad pours it out of a small watering can."""
    P.air("sand51", 1.4)
    h = dunes(-.03, 4, (2.2, 24), (-12, 12), .10)
    n, k = 70, 12
    q = np.linspace(0, 1, n)
    cx = 1.15 * np.sin(6.5 * q + .3) * (.4 + 1.8 * q) + .1
    yy = 3.2 + 19 * q ** 1.25
    ww = .42 + 2.0 * q
    wm = K.pbr("b_riv", (.020, .15, .115), .08, coat=1., bump=.35, bscale=9)
    RV = K.mesh("riv", np.zeros((n * k, 3)), OK.grid(k, n), wm, None)
    v = np.linspace(-1, 1, k)
    BK = [K.tube("rbk", [(cx[i] + s * ww[i], yy[i], .02) for i in range(0, n, 3)], .10, K.pbr("b_grs", (.085, .17, .050), .9, bump=1., bscale=14), None) for s in (-1, 1)]
    r = random.Random(4)
    PL = []
    for i in range(16):
        j = 8 + 3 * i
        s = 1 if i % 2 else -1
        x, y = cx[j] + s * (ww[j] + .4 + r.random()), yy[j]
        PL.append((palm(None, (x, y, h(x, y) - .02), 1., .16 * s, i), .9 + .8 * r.random(), q[j]))
    CN = K.empty("can", (0, 0, 0))
    V.lathe("can", [(0, -.14), (.15, -.14), (.13, .12), (.10, .13)], S0.TOM(), CN, n=40)
    K.tube("can", [(.10, 0, -.08), (.28, 0, .02), (.38, 0, .16)], .026, S0.TOM(), CN, [1.3, 1, .9])
    K.prim("cone", "can", BRAS(), CN, loc=(.40, 0, .19), rot=(0, .6 + PI, 0), radius1=.075, radius2=.02, depth=.07, vertices=30)
    K.tube("can", [(-.12, 0, .10), (-.27, 0, .06), (-.24, 0, -.08), (-.14, 0, -.10)], .018, BRAS(), CN)
    DR = [(ball(wm, None, (0, 0, -9), (.018, .018, .035)), i / 14, r.uniform(-1, 1)) for i in range(14)]
    z = ziad((0, 0, 0))
    keylight(1.4, (0, 1.8, 1.8))

    def anim(t, lt, u):
        g = ease(seg(u, .12, .72))
        f = np.clip((g * 1.15 - q) / .12, 0, 1)
        X = cx[None] + v[:, None] * (ww * f)[None]
        Z_ = .055 * f[None] - .02 + .008 * np.sin(9 * yy[None] - 5 * t + 3 * v[:, None])
        A.put(RV, np.stack([X, np.broadcast_to(yy, X.shape), Z_], -1).transpose(1, 0, 2).reshape(-1, 3))
        for i, o in enumerate(BK):
            o.location.z = lerp(-.4, 0, seg(u, .3, .6))
        for o, s, p in PL:
            e = seg(g * 1.1, p, p + .16)
            o.scale = (max(.001, s * (ease(e) + .18 * math.sin(PI * e))),) * 3
            o.rotation_euler = (0, .04 * math.sin(1.4 * t + 9 * p), 0)
        z.location = (-1.25, 4.1, .02)
        P0 = Vector((-.62, 3.86, 1.34))
        CN.location, CN.rotation_euler = P0, (0, .75 + .06 * math.sin(3 * t), 0)
        for o, p, w in DR:
            e = (1.5 * t + p) % 1
            o.location = (P0.x + .42 + .10 * e + .05 * w, P0.y + .03 * w, P0.z - .10 - 1.2 * e * e) if u > .04 else (0, 0, -9)
        zi(T, t, z, (.40, -.24, 1.36, .1, .1), (-.42, -.28, 1.12 + .10 * math.sin(2.4 * t), -.1, .3), 1, yaw=.28, pitch=.10, lean=.05, brows=1., blink=lt - 1.4)
        dolly(ease(u), (.5, .1, 1.45), (-.25, -.7, 2.75), (-.25, 5.4, 1.05), (.15, 7.0, .85), lerp(26, 22, u), (-.05, .04))
        return {}
    return anim


def s_swim(S, T):
    """Half over, half under the water of the old river: above, Burghi with a rubber ring asks; below, one eye after another opens in the petrol dark, small, large, larger."""
    P.air("rive51", 1.3)
    W = M0.Sea(.35, (8.9, 30.), (-12, 12), m=K.pbr("b_wsf", (.020, .15, .115), .08, coat=1., bump=.3, bscale=9))
    hb(glow("b_dp5", (.012, .085, .066), .8), None, (0, 8.95, -4.0), (16, .05, 4.0), bevel=0)
    r = random.Random(17)
    EY = []
    for i in range(11):
        E = Eyes(None, (r.uniform(-3.4, 3.4), r.uniform(6.2, 8.6), r.uniform(-2.1, -.45)), (.7, .9, 1.3, 1.0, 1.9)[i % 5], .10)
        EY.append((E, .10 + .062 * i, i))
    RG = K.empty("rng", (0, 0, 0))
    ring(S0.TOM(), RG, (0, 0, 0), .36, .095)
    for i in range(4):
        a = i * PI / 2 + .4
        ring(IVOR(), RG, (.36 * math.cos(a), .36 * math.sin(a), 0), .085, .025, (PI / 2, 0, a))
    b = clerk()
    BB = [(ball(K.pbr("b_bub", (.55, .70, .50), .05, alpha=.35, coat=1.), None, (0, 0, -9), .04), r.random(), r.uniform(-2.5, 2.5)) for _ in range(26)]
    WE = [K.tube("wee", [(x, 7.5, -3.0), (x + .1, 7.5, -1.9), (x - .1, 7.5, -.9)], .06, OLIV(), None, [1, .8, .1]) for x in (-3.4, -2.6, 2.5, 3.2, 3.6)]
    keylight(1.2, (0, 2.0, 2.2))

    def anim(t, lt, u):
        W.put(t)
        for E, a, i in EY:
            k = ease(seg(u, a, a + .05))
            E.put((math.sin(.8 * t + i) * .4 - .2, .5), .5 + .6 * k, (lt - 2.2 - .25 * i) if k > 0 else 0, .2)
            E.E.scale = (max(.001, k) * (.7, .9, 1.3, 1.0, 1.9)[i % 5],) * 3
        bu(T, t, lt, b, .1, 5.2, .0, z=-.42 + .04 * math.sin(2 * t), look=(.4 * math.sin(2 * t), -.6), wide=1.3, brow=1.1, tilt=.10 * math.sin(1.7 * t), arms=(1.7 + .2 * math.sin(6 * t), 1.7 - .2 * math.sin(6 * t)), blink=lt - 1.3)
        RG.location, RG.rotation_euler = (.1, 5.2, .10 + .04 * math.sin(2 * t)), (.05 * math.sin(2 * t), .10 * math.sin(1.7 * t), 0)
        for o, p, x in BB:
            e = (.35 * t + p) % 1
            o.location = (x + .08 * math.sin(9 * e + 5 * p), 6.0, -2.4 + 2.3 * e)
            o.scale = (.02 + .035 * e,) * 3
        for i, o in enumerate(WE):
            o.rotation_euler = (0, .03 * math.sin(1.3 * t + i), 0)
        dolly(ease(u), (-.5, -.6, .75), (.4, -1.1, .15), (-.1, 6, .25), (.05, 6, -.38), lerp(25, 23, u), (.05, -.05))
        return {}
    return anim


def s_sawfish(S, T):
    """Deep in the river: a sawfish as long as the picture swims through from right to left, its saw cuts weeds and one plank of Burghi's raft above in two; small coloured fish make way; a tape of seven brass marks beside it."""
    P.air("wate51", 1.5)
    hb(K.pbr("b_dep", (.008, .055, .045), .9), None, (0, 14, 1), (18, .05, 8), bevel=0)
    dunes(-.1, 8, (2, 14), (-10, 10), .12, K.pbr("b_mud", (.16, .115, .045), .95, bump=.8, bscale=9))
    F = Sawfish()
    r = random.Random(5)
    FS = [(Y0.Fish(m, m2, napkin=False), r.uniform(0, 1), r.uniform(1.0, 3.2), r.uniform(6.8, 9), r.uniform(.22, .42)) for m, m2 in ((S0.TOM(), MUST()), (MUST(), LEATHER()), (OLIV(), MUST()), (S0.TOM(), IVOR()), (MUST(), S0.TOM()), (PETR(), MUST()))]
    WE = []
    for i in range(20):
        x = -5.2 + .55 * i + r.uniform(-.2, .2)
        E = K.empty("wee", (x, r.uniform(5.4, 7.6), -.1))
        L_ = r.uniform(1.2, 2.3)
        K.tube("wee", [(0, 0, 0), (.08, 0, .3 * L_), (-.08, 0, .7 * L_), (.04, 0, L_)], .055, (OLIV(), SKIN())[i % 2], E, [1, .9, .7, .1])
        WE.append((E, i))
    MK = [hb(BRAS(), None, (-3.2 + 1.05 * i, 5.3, .30), (.012, .02, .16 if i in (0, 7) else .10), bevel=0) for i in range(8)]
    hb(BRAS(), None, (.475, 5.3, .30), (3.68, .012, .012), bevel=0)
    del MK
    BB = [(ball(K.pbr("b_bub", (.55, .70, .50), .05, alpha=.35, coat=1.), None, (0, 0, -9), .04), r.random(), r.uniform(-3.5, 3.5)) for _ in range(30)]
    z = ziad((0, 0, 0))
    HL = K.empty("hlm", (0, 0, 0))
    ball(K.pbr("b_gls", (.60, .74, .56), .05, alpha=.07, coat=1.), HL, (0, 0, .03), .33)
    ring(BRAS(), HL, (0, 0, -.22), .25, .035)
    K.light("AREA", (0, 5, 6), 420, (.85, 1, .72), 4)
    keylight(1.2, (0, 1.6, 1.8))

    def anim(t, lt, u):
        x = lerp(6.8, -1.0, ease(seg(u, .0, .62))) - 1.0 * seg(u, .62, 1)
        F.put(t, (x + .1, 6.2, 1.65 + .10 * math.sin(1.3 * t)), (0, .03 * math.sin(1.3 * t), 0), 2.55, (-.3, .0), lt - 1.6, 1.0)
        for i, (f, p, zz, y, s) in enumerate(FS):
            e = (.13 * t + p) % 1
            sc = seg(u, .1 + .4 * p, .3 + .4 * p)
            f.put(t + i, (5.5 - 11 * e, y, zz + .8 * sc * (1 if i % 2 else -.4)), (0, .3 * sc * (1 if i % 2 else -1), 0), s, .3 + .3 * math.sin(5 * t + i), (0, 0))
        for E, i in WE:
            E.rotation_euler = (0, .10 * math.sin(1.2 * t + .7 * i) - .5 * math.exp(-((E.location.x - x + .5) / .9) ** 2), 0)
        for o, p, bx in BB:
            e = (.30 * t + p) % 1
            o.location = (bx + .08 * math.sin(9 * e), 5.2 + 2 * p, 4.2 * e)
            o.scale = (.02 + .035 * e,) * 3
        z.location = (2.55, 4.6, .75 + .06 * math.sin(1.5 * t))
        zi(T, t, z, (.55, -.22, 1.24 + .10 * math.sin(2 * t), .1, .3), (-.52, -.22, 1.20 - .10 * math.sin(2 * t), -.1, .3), 1, yaw=-.45, pitch=-.05, tilt=.05, lean=.10, brows=1.1, blink=lt - 1.2)
        bpy.context.view_layer.update()
        HL.location = K.head_world(z) if hasattr(K, "head_world") else (2.55, 4.6 - .06, z.location.z + 1.52)
        dolly(u, (-.3, -.5, 1.75), (.35, -1.2, 1.65), (-.35, 6, 1.55), (.0, 6, 1.60), lerp(24, 24, u), (-.05, .05))
        return {}
    return anim


def s_licence(S, T):
    """The customer, still of paper, sits at the river with a rod as long as a mast; Burghi in the reeds with a ticket block; the fishing line pulls; what comes out is a boot with a label of the office."""
    P.air("rive51", 1.4)
    W = M0.Sea(.4, (6.6, 26.), (-12, 12), m=K.pbr("b_wsf", (.020, .15, .115), .08, coat=1., bump=.3, bscale=9))
    dunes(.16, 6, (.8, 7.2), (-12, 12), .02, K.pbr("b_grs", (.085, .17, .050), .9, bump=1., bscale=14))
    for i, (x, y, s) in enumerate(((-4.4, 13.5, 1.9), (-2.4, 15, 1.6), (4.9, 14, 2.0), (2.6, 16, 1.6))):
        palm(None, (x, y, .02), s, .16, i)
        ball(DUNE(), None, (x, y, -.05), (1.6, 1.0, .22))
    r = random.Random(6)
    for i in range(26):
        x = r.choice((r.uniform(-5, -2.8), r.uniform(3.4, 5.4)))
        K.tube("ree", [(x, r.uniform(4.6, 6.4), .1), (x + .05, 5.6, .8), (x + r.uniform(-.2, .3), 5.6, r.uniform(1.2, 1.9))], .030, OLIV(), None, [1, .8, .2])
    Sp = Spino("croc", "short", "thin")
    RD = K.tube("rod", [(0, 0, .1 * i) for i in range(6)], .030, O.WOOD(2), None, [1.4, 1, .8, .6, .45, .3])
    LI = K.tube("lin", [(0, 0, .1 * i) for i in range(5)], .007, IVOR(), None)
    BO = K.empty("boo", (0, 0, 0))
    K.tube("boo", [(0, 0, .0), (0, 0, -.22), (.03, 0, -.28), (.17, 0, -.285)], .075, LEATHER(), BO, [1.1, .9, 1., .8])
    hb(IVOR(), BO, (.02, -.085, -.10), (.05, .004, .035), bevel=0)
    b = clerk()
    TK = K.empty("tik", (0, 0, 0))
    hb(S0.TOM(), TK, (0, .012, 0), (.15, .010, .20), bevel=.006)
    hb(IVOR(), TK, (0, 0, -.01), (.135, .004, .175), bevel=0)
    for i in range(4):
        hb(INK(), TK, (0, -.007, .10 - .06 * i), (.09, .001, .008), bevel=0)
    keylight(1.35, (0, 2.0, 1.7))

    def anim(t, lt, u):
        W.put(t)
        pu = ease(seg(u, .52, .66))
        jr = .05 * math.sin(17 * t) * (seg(u, .36, .40) - seg(u, .52, .56))
        Sp.put(t, (1.10, 5.9, .16), PI, 1.42, .30 + .10 * pu, (.44, .42, -.35 + .2 * pu), .12 * pu, (-.3 + .8 * (u > .72), -.3), 1.0 + .4 * pu, lt - 1.4, 1.0, .08, 0, None, ((.34, -.05 + .12 * pu), (.40, -.02 + .12 * pu)))
        h = Vector((-.75, 5.75, 1.05 + .10 * pu))
        tip = Vector((-2.95 + .5 * pu, 6.7, 2.35 + 1.1 * pu - 2 * abs(jr)))
        A.pts(RD, [h.lerp(tip, i / 5) + Vector((0, 0, .22 * math.sin(PI * i / 5) * (1 + jr * 6))) for i in range(6)])
        fl = Vector((-3.05 + .75 * pu, 6.9, lerp(.02, 1.75, pu)))
        A.pts(LI, [tip.lerp(fl, i / 4) + Vector((.05 * math.sin(6 * t + i) * (1 - pu), 0, 0)) for i in range(5)])
        BO.location, BO.rotation_euler = fl if u > .53 else (0, 0, -9), (0, .3 * math.sin(4 * t), 2 * math.sin(1.4 * t))
        bu(T, t, lt, b, 2.95, 4.35, .35, z=.16, look=(lerp(-.7, -.9, pu), .5), wide=1.1 + .3 * pu, brow=.6 + .6 * pu, tilt=.05 * math.sin(3 * t), arms=(1.95, 1.5), blink=lt - 1.8)
        TK.location, TK.rotation_euler = (2.38, 4.12, 1.20 + .01 * math.sin(9 * t)), (0, -.12, .1)
        dolly(u, (.65, -.1, 1.75), (-.35, -.35, 1.55), (-.25, 6, 1.45), (-.10, 6, 1.50), lerp(23, 23, u), (.05, -.04))
        return {}
    return anim


def s_buried(S, T):
    """Told calmly: he lies down at the bank as if to sleep; ink runs out of him, only the lines of the bones stay; layer over layer of mud and sand folds over him like blankets, plum, copper, mustard; the camera sinks with him."""
    P.air("dusk51", 1.25)
    BN = Bones(None, 1.0, K.pbr("b_bo2", (.86, .70, .42), .5, coat=.3, bump=.4, bscale=15))
    LY = []
    n, k = 70, 8
    mats = [K.pbr("b_l%d" % i, c, .95, bump=.8, bscale=8 + 2 * i) for i, c in enumerate(((.16, .075, .070), (.44, .20, .060), (.60, .36, .095), (.24, .13, .050), (.52, .26, .085), (.62, .33, .105)))]
    for i in range(6):
        LY.append(K.mesh("lay", np.zeros((n * k, 3)), OK.grid(n, k), mats[i], None))
    X, V_ = np.meshgrid(np.linspace(-7, 7, n), np.linspace(0, 1, k))
    hb(mats[0], None, (0, 7.2, -2.2), (9, .5, 2.2), bevel=0)
    MO = ball(glow("b_sun", (1, .52, .16), 1.4), None, (3.2, 24, 4.2), 1.1)
    r = random.Random(3)
    SD = [(ball(MUST(), None, (0, 0, -9), .014), r.uniform(-4.5, 4.5), r.random(), r.uniform(5.2, 6.4)) for _ in range(80)]
    BB = K.empty("bbb", (0, 0, 0))
    keylight(1.15, (0, 2.0, 2.2))
    del BB

    def anim(t, lt, u):
        MO.location.z = 4.6 - 2.6 * u
        BN.put(t, dict.fromkeys(BN.g, 1.), 0, (-.95, 6.45, -.03), 0, 1.42)
        BN.E.rotation_euler = (0, .02, 0)
        for i, o in enumerate(LY):
            g = ease(seg(u, .06 + .13 * i, .28 + .13 * i))
            top = .22 + .42 * i
            f = np.clip((g * 1.25 - (X + 7) / 14) / .25, 0, 1)
            bot = .22 + .42 * (i - 1) if i else -.4
            w = .05 * np.sin(1.1 * X + 2.1 * i) + .03 * np.sin(2.7 * X + i)
            w0 = (.05 * np.sin(1.1 * X + 2.1 * (i - 1)) + .03 * np.sin(2.7 * X + i - 1)) if i else 0 * X
            z0, z1 = bot + w0, bot + w0 + (top + w - bot - w0) * f
            # a glass-thin front: the layers are cut open, the bones lie before them
            A.put(o, np.stack([X, 6.75 + .02 * i + 2.5 * np.clip((V_ - .6) / .4, 0, 1), z0 + (z1 - z0) * np.clip(V_ / .6, 0, 1)], -1).reshape(-1, 3))
        for o, x, p, y in SD:
            e = (.35 * t + p) % 1
            o.location = (x - .6 * e, y, 3.6 - 3.6 * e)
        dolly(ease(u), (.45, -.15, 1.95), (-.25, .55, 1.15), (.25, 6.4, 1.45), (.10, 6.4, 1.05), lerp(23, 25, u), (.03, -.03))
        return {}
    return anim


def s_alone(S, T):
    """Deep under the ground, a warm hollow: the paper customer sleeps under a blanket of stone with a nightcap; above him the ages go by like a train: the tail of a mammoth, a caravan of camels, a small balloon; Burghi lays a hot-water bottle beside him."""
    P.air("nite51", 1.45)
    for i, c in enumerate(((.60, .34, .11), (.44, .20, .060), (.24, .13, .050), (.17, .080, .072))):
        hb(K.pbr("b_l%d" % (i + 7), c, .95, bump=.8, bscale=9), None, (0, 8.6 - .01 * i, 2.30 - .30 * i), (9, .3, .16), bevel=.02)
    hb(K.pbr("b_l9", (.13, .062, .056), .95, bump=.8, bscale=7), None, (0, 8.75, .6), (9, .3, 1.6), bevel=0)
    hb(K.pbr("b_l3", (.24, .13, .050), .95, bump=.8, bscale=9), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    hb(glow("b_sk2", (.24, .20, .085), .5), None, (0, 9.6, 4.0), (12, .05, 1.5), bevel=0)
    CV = K.empty("car", (0, 8.4, 2.46))
    for i in range(5):                                               # camels, cut out of ink
        E = K.empty("cam", (1.15 * i, 0, 0), CV)
        K.tube("cam", [(-.28, 0, .42), (-.05, 0, .50), (.05, 0, .62), (.15, 0, .50), (.30, 0, .42)], .085, INK(), E, [.7, 1, .9, 1, .8])
        K.tube("cam", [(.28, 0, .42), (.42, 0, .46), (.46, 0, .68), (.58, 0, .70)], .045, INK(), E, [1.2, 1, .8, .9])
        for x in (-.24, -.16, .20, .28):
            K.tube("cam", [(x, 0, .42), (x + .02, 0, .2), (x, 0, 0)], .022, INK(), E)
    BA = K.empty("bal", (0, 8.4, 3.6))
    ball(S0.TOM(), BA, (0, 0, .2), (.34, .10, .40))
    hb(LEATHER(), BA, (0, 0, -.42), (.09, .05, .07), bevel=.01)
    for q in (-1, 1):
        K.tube("bal", [(q * .2, 0, -.10), (q * .07, 0, -.36)], .006, INK(), BA)
    Sp = Spino("croc", "short", "thin")
    CP = K.empty("cap", (0, 0, 0))
    K.tube("cap", [(0, 0, 0), (-.03, 0, .18), (-.16, 0, .30), (-.32, 0, .22)], .16, PETR(), CP, [1.1, .85, .5, .15])
    ball(MUST(), CP, (-.34, 0, .19), .055)
    ring(MUST(), CP, (0, 0, 0), .165, .035)
    n, k = 40, 14
    BK = K.mesh("bla", np.zeros((n * k, 3)), OK.grid(n, k), K.pbr("b_bl2", (.42, .20, .050), .9, bump=.9, bscale=26), None)
    X, V_ = np.meshgrid(np.linspace(-1.05, 1.75, n), np.linspace(0, 1, k))
    b = clerk()
    BT = K.empty("bot", (0, 0, 0))
    ball(PETR(), BT, (0, 0, .16), (.17, .07, .20))
    cyl(PETR(), BT, (0, 0, .38), .045, .08, n=24)
    cyl(BRAS(), BT, (0, 0, .43), .055, .03, n=24)
    K.light("POINT", (-1.6, 4.6, 1.8), 120, (1, .72, .36), .2)
    keylight(.95, (0, 1.8, 1.6))

    def anim(t, lt, u):
        br = .03 * math.sin(1.7 * t)
        H_ = Sp.put(t, (2.05, 6.3, -.42), PI, 1.42, .0, (.66, .02, -.02 + .3 * br), 0, (0, -.6), .28, 0, .5, .03)
        w = Sp.E.matrix_basis @ (H_ + Vector((-.02, -.10, .24)))
        CP.location, CP.rotation_euler, CP.scale = w, (0, -.25, 0), (1.15,) * 3
        c = np.cos(PI * (V_ - .5))
        A.put(BK, np.stack([X + 1.60, 5.95 + .85 * V_, .02 + c ** .5 * (.62 + br + .55 * np.sin(PI * np.clip((X + 1.05) / 2.8, 0, 1)) ** .7) + .02 * np.sin(9 * X)], -1).reshape(-1, 3))
        CV.location.x = 5.5 - 9.5 * seg(u, 0, .7) - 1.2 * u
        for i, E in enumerate(CV.children):
            E.location.z = .03 * abs(math.sin(5 * t + i))
        BA.location = (6.5 - 9 * seg(u, .25, 1), 8.4, 3.55 + .08 * math.sin(2 * t))
        a = ease(seg(u, .25, .55))
        bu(T, t, lt, b, lerp(-2.5, -1.75, a), 5.0, .55, z=0, look=(.6, -.1), wide=.95, brow=.9, tilt=.10 * a, nod=.06 * a, arms=(1.5, 1.95 - .35 * a), blink=lt - 1.5)
        BT.location = Vector((lerp(-1.9, -.62, a), lerp(4.75, 5.35, a), lerp(.86, .02, ease(seg(u, .45, .65)))))
        BT.rotation_euler = (0, .1 * math.sin(4 * t) * (1 - a), 0)
        dolly(ease(u), (.45, .15, 1.95), (-.25, .75, 1.45), (.45, 6.4, 1.60), (.35, 6.4, 1.30), lerp(23, 24, u), (-.04, .04))
        return {}
    return anim


def s_hammer(S, T):
    """The dune from outside, evening; far away one man with a satchel and a small hammer walks over the crest, stops, bends down: tap; a crack of light runs through the whole ground down to the sleeper's eye, and it opens."""
    P.air("dusk51", 1.35)
    SE = dunes(1.55, 9, (6.2, 24), (-12, 12), .10)
    m0, m1 = K.pbr("b_l8", (.44, .20, .060), .95, bump=.8, bscale=9), K.pbr("b_l9", (.13, .062, .056), .95, bump=.8, bscale=7)
    hb(m0, None, (0, 6.55, 1.10), (9, .3, .52), bevel=0)
    hb(m1, None, (0, 6.60, .20), (9, .3, .95), bevel=0)
    f = person("mason", bag=True, cap=IVOR())
    HM = hammer(None, 1.25)
    CK = [K.tube("crk", [(0, 0, .1 * i) for i in range(9)], .020, glow("b_crk", (1, .74, .30), 2.2), None, [1, .9, .8, 1, .7, .8, .6, .5, .2]) for _ in range(2)]
    EY = Eyes(None, (1.15, 6.10, .42), 2.1, .11, lid=PAPR())
    SK = K.tube("snt", [(.80, 6.2, .30), (1.4, 6.2, .38), (2.1, 6.2, .22), (2.9, 6.2, .10), (3.3, 6.2, .02)], .34, PAPR(), None, [1.0, 1.1, .7, .5, .42])
    SK.scale.y, SK.location.y = .10, 6.2 * .90
    r = random.Random(5)
    CH = [(purple(None, (0, 0, -9), r.uniform(.03, .06), i), r.uniform(-1, 1), r.uniform(.6, 1.4)) for i in range(9)]
    keylight(1.3, (0, 1.6, 2.0))
    del SE

    def anim(t, lt, u):
        w = ease(seg(u, .0, .40))
        x = lerp(-3.9, -1.05, w)
        wk = u < .40
        bd = ease(seg(u, .40, .50))
        f.R.location = (x, 6.75, 1.62 + .03 * abs(math.sin(7 * t)) * wk)
        f.R.rotation_euler.z = lerp(1.0, .45, bd)
        k = seg(u, .50, .62)
        hit = math.sin(PI * min(1, 3 * (k % .34) / .34 / 1.02)) if 0 < k < 1 else 0
        hz = lerp(.55, .30 + .28 * hit, bd)
        f.pose(t, (.3, -.6 * bd), .9, .5, lerp(.2, .3, bd), .25 * bd, 0, .22 * bd + .05 * math.sin(7 * t) * wk, 0, lt - 1.2, a=(.36, -.34, hz), b=None)
        bpy.context.view_layer.update()
        p = f.B.matrix_world @ Vector((.36, -.40, hz))
        HM.location, HM.rotation_euler = p, (0, 1.2 - .9 * hit * bd, .3)
        g = ease(seg(u, .60, .78))
        e_ = Vector((1.15, 6.20, .62))
        a_ = Vector((-.55, 6.20, 1.60))
        for j, o in enumerate(CK):
            A.pts(o, [a_.lerp(e_, min(g, 1) * i / 8) + Vector((.10 * math.sin(2.3 * i + 2 * j), 0, .10 * math.cos(1.7 * i + j))) * math.sin(PI * i / 8) for i in range(9)] if g > 0 else [(0, 0, -9 - .1 * i) for i in range(9)])
        for o, q, v in CH:
            e = seg(u, .52, .70)
            o.location = (-.55 + .8 * q * e, 6.2 - .3 * e, 1.7 + 1.5 * v * e - 3.6 * e * e) if 0 < e < 1 else (0, 0, -9)
        op = ease(seg(u, .78, .88))
        EY.put((-.5 * op, .7 * op), .05 + 1.25 * op, 0 if op < .1 else lt - 5.2, 1.0 * op)
        dolly(ease(u), (-1.0, -.2, 2.25), (.35, .1, 1.45), (-1.35, 6.6, 1.95), (.10, 6.4, 1.35), lerp(26, 23, ease(u)), (.05, -.05))
        return {}
    return anim
