"""FILM 50, scene 2: deep water.

Lines: 0 Z this happened to a ship of scientists in 2012! | 1 B and they were looking for my island? | 2 Z no, they studied the sea floor... then noticed something strange! | 3 B let me guess... they found a chair like this? | 4 Z one map says: here an island! another says: here deep water! | 5 B and which one lies? | 6 Z they went to see with their own eyes... and found only water! | 7 B maybe it has sunk a little! I will touch it with my wheel! | 8 Z a little?! under you are more than 1300 metres!"""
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
    import milky as Y0
    import roost as N0
    from atlas import CHRT, PAP, PUM, SND, WAT, Chair, Chart, Crab, Hull, Land, Raft, Sea, Whale, deed, isle, mapsky, owner, palm, pum, rose, seller, swell, ziad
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
SOURCES = [(0, 0, "CSIRO"), (2, 2, "CSIRO"), (4, 4, "CSIRO"), (6, 6, "CSIRO"), (8, 8, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_ping)), dict(t0=w(1) - .3, f=live(s_rail)), dict(t0=w(2) - .3, f=live(s_mapping)), dict(t0=w(3) - .3, f=live(s_guess)),
            dict(t0=w(4) - .3, f=live(s_two)), dict(t0=w(5) - .3, f=live(s_liar)), dict(t0=w(6) - .3, f=live(s_go)), dict(t0=w(7) - .3, f=live(s_dip)),
            dict(t0=w(8) - .3, f=live(s_abyss))]


def face(C, s=1.35, z=-.02):
    """Eyes on a chart."""
    return Eyes(C.B, (0, -.05, z), s, .16)


def s_ping(S, T):
    """A cut through the sea: above, the tomato research ship steams across; from its keel golden rings of sound run down into a dark valley and wake the mountains there one after another; fish step aside."""
    P.air("deep50", 1.35)
    Se = Sea(.35, (3.4, 14), (-9, 9), (90, 40))
    hb(glow("a_sky", (.82, .74, .42), .75), None, (0, 15, 7.6), (16, .1, 4.9), bevel=0)
    SH = Hull("res")
    r = random.Random(7)
    MT = []
    for i in range(15):
        x = -5.4 + .78 * i
        h = 1.5 * abs(math.sin(.9 * i + .5)) ** 1.5 + .25 + .4 * r.random()
        m = K.pbr("a_mt%d" % i, (.16, .20, .085), .9, bump=1., bscale=6, emit=(.95, .62, .16), es=.0)
        o = K.prim("cone", "mtn", m, None, loc=(x, 6.2 + r.uniform(-.5, .5), -1.0 + h / 2), radius1=.95, radius2=.10, depth=h, vertices=9, rot=(0, 0, r.uniform(0, 3)))
        MT.append((m, x, h))
        assert o
    RI = [ring(glow("a_png", (1, .74, .26), 1.3), None, (0, 0, -9), 1., .012, (0, 0, 0)) for _ in range(6)]
    FI = [(Y0.Fish((S0.TOM(), MUST(), OLIV())[i % 3], IVOR(), False), i) for i in range(6)]
    keylight(1.1, (0, 2.6, 2.4))

    def anim(t, lt, u):
        Se.put(t)
        Se.o.location = (0, 0, 2.7)
        x = lerp(-1.9, 1.6, u)
        SH.put((x, 5.0, 2.62 + .03 * math.sin(1.6 * t)), 0, .95, (.03 * math.sin(1.3 * t), .02 * math.sin(1.7 * t)), t)
        for i, o in enumerate(RI):
            e = (.55 * t + i / 6) % 1
            o.location = (x, 5.0, 2.35 - 3.0 * e)
            o.scale = (.12 + 1.05 * e,) * 2 + (1,)
        for m, mx, h in MT:
            d = abs(mx - x)
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .55 * max(0, 1 - d / 1.3) * (.6 + .4 * math.sin(7 * t))
        for f, i in FI:
            fx = -3.4 + 1.35 * i
            d = max(0, 1 - abs(fx - x) / 1.1)
            f.put(t + i, (fx + .5 * d * (1 if fx > x else -1), 4.4 + .2 * (i % 2), .9 + .32 * (i % 3) + .1 * math.sin(t + i)), (0, 0, 0 if i % 2 else PI), .36, .6 * d, (0, .5))
        dolly(u, (-.9, -.9, 2.95), (.9, -.7, 1.55), (-.4, 5.2, 1.95), (.5, 5.2, 1.25), lerp(24, 22, u), (.04, -.04))
        return {}
    return anim


def s_rail(S, T):
    """On deck, among brass winches and a crane: Burghi runs along the rail with his chair to the scientist, holds the deed under their nose; the scientist shakes a head and goes on listening to a hydrophone."""
    P.air("sea50", 1.2)
    Se = Sea(1., (5.6, 22), (-14, 14))
    hb(O.WOOD(0), None, (0, 4.2, -.06), (7, 2.3, .05), bevel=0)
    for i in range(12):
        hb(INK(), None, (0, 2.1 + .37 * i, -.008), (7, .006, .002), bevel=0)
    for z_ in (.45, .85):
        K.tube("rl", [(-6, 6.3, z_), (6, 6.3, z_)], .028, IVOR(), None)
    for i in range(9):
        cyl(IVOR(), None, (-5.2 + 1.3 * i, 6.3, .43), .026, .86)
    ring(S0.TOM(), None, (-1.9, 6.22, .55), .28, .07, (PI / 2, 0, 0))
    WN = K.empty("wnc", (1.75, 5.8, .50))
    cyl(BRAS(), WN, (0, 0, 0), .30, .62, (0, PI / 2, 0))
    for q in (-1, 1):
        cyl(PETR(), WN, (q * .36, 0, 0), .42, .06, (0, PI / 2, 0))
    for k in range(8):
        ring(INK(), WN, (-.26 + .075 * k, 0, 0), .305, .022, (0, PI / 2, 0))
    f = folk("lady", (-.75, 5.0, 0), .3, 1.)
    K.tube("hed", [(-.30, 0, .12), (-.24, 0, .33), (0, 0, .42), (.24, 0, .33), (.30, 0, .12)], .022, BRAS(), f.H)
    for q in (-1, 1):
        ball(S0.TOM(), f.H, (q * .30, 0, .10), (.05, .09, .09))
    b = owner()
    CH = Chair()
    D = deed(None, (0, 0, 0), .8)
    SK = mapsky(23., 30)
    keylight(1.2, (0, 2.6, 1.6))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        Se.o.location = (0, 0, -.7)
        WN.rotation_euler = (-1.6 * t, 0, 0)
        x = lerp(3.0, .55, ease(seg(u, 0, .30)))
        mv = 1 - seg(u, .26, .32)
        bu(T, t, lt, b, x, 4.7, -.45, z=.07 * abs(math.sin(9 * t)) * mv, look=(-.8, .5), wide=1.2, brow=1.0, tilt=-.14 * mv, arms=(1.5, lerp(1.2, 2.2, seg(u, .3, .4))), blink=lt - 1.5)
        CH.put((x + .42, 4.95, .74 + .07 * abs(math.sin(9 * t)) * mv), PI / 2, .95, .85, (0, -PI / 2 + .2))
        D.location = (x - .50, 4.42, .98 + .05 * math.sin(6 * t))
        D.rotation_euler = (0, .1 * math.sin(5 * t), -.4)
        no = seg(u, .5, .6) * math.sin(9 * t)
        f.pose(t, (.6, -.2), .9, .5, .3 + .35 * no, .05, .08, blink=lt - 1.1, a=(.36, -.20, 1.12), b=(-.34, -.16, 1.18))
        dolly(u, (.85, .55, 1.05), (-.35, .75, 1.35), (.35, 5.0, .95), (-.05, 5.0, .98), lerp(24, 27, u), (-.04, .04))
        return {}
    return anim


def s_mapping(S, T):
    """The ship's map room: a brass table on which the valley grows out of the wood, line by line; three scientists lean over it; one of them freezes with the pencil in the air and turns slowly to the wall chart."""
    P.air("nite50", 1.7)
    room(3, 8.0, 5)
    cyl(BRAS(), None, (.1, 5.0, .62), 1.38, .07, n=90)
    cyl(O.WOOD(1), None, (.1, 5.0, .30), .5, .6)
    n = 46
    x, y = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n))
    rr = np.sqrt(x * x + y * y)
    x, y = x * np.maximum(np.abs(x), np.abs(y)) / np.maximum(rr, 1e-6), y * np.maximum(np.abs(x), np.abs(y)) / np.maximum(rr, 1e-6)
    H_ = .16 * np.sin(3 * x + 1) * np.cos(2.5 * y) + .13 * np.sin(6 * x + 2 * y) + .07 * np.cos(9 * y - 4 * x)
    H_ = (H_ - H_.min()) * (1 - np.sqrt(x * x + y * y) ** 6)
    M_ = K.mesh("vly", np.stack([x, y, H_], -1).reshape(-1, 3), OK.grid(n, n), K.pbr("a_vly", (.10, .24, .16), .7, col2=(.40, .32, .12), cscale=1.4, bump=.3, bscale=12), None)
    LI = [K.tube("vln", [(0, 0, k * .01) for k in range(n)], .008, glow("a_vgl", (1, .74, .26), 1.1), None) for _ in range(9)]
    C1 = Chart(2.2, 1.4, 0)
    for i, q in enumerate((-1.2, 1.4)):
        K.light("POINT", (q, 4.4, 2.8), 45, (1, .80, .46), .1)
    fs = [folk("lady", (-1.62, 5.6, 0), .6, 1.), folk("expert1", (.55, 6.45, 0), .05, 1.), folk("clerk2", (1.85, 5.35, 0), -.75, 1.)]
    PC = cyl(MUST(), None, (0, 0, 0), .018, .26)
    keylight(1.0, (0, 2.6, 2.))

    def anim(t, lt, u):
        g = seg(u, 0, .55)
        A.put(M_, np.stack([.1 + 1.28 * x, 5.0 + 1.28 * y, .67 + 1.25 * H_ * np.clip(3.2 * g - 1.1 * (x + 1), 0, 1)], -1).reshape(-1, 3))
        for j, o in enumerate(LI):
            i = 4 + 5 * j
            q = np.clip(3.2 * g - 1.1 * (x[i] + 1), 0, 1)
            A.pts(o, [(.1 + 1.28 * a_, 5.0 + 1.28 * b_, .68 + 1.25 * c_ * d_) for a_, b_, c_, d_ in zip(x[i], y[i], H_[i], q)])
        C1.put((-.55, 7.75, 2.15), (0, 0, 0), 1.1, 0)
        fr = ease(seg(u, .58, .70))
        for i, f in enumerate(fs):
            q = (1, .2, -1)[i]
            if i == 2:
                f.pose(t, (lerp(-.6, -.7, fr), lerp(-.6, .5, fr)), .8 + .7 * fr, .2 + fr, .35 * fr, .25 * (1 - fr), 0, .14 * (1 - fr), blink=lt - 2., a=(.30, -.34, .9), b=(-.36, -.42, lerp(1.0 + .06 * math.sin(6 * t), 1.36, fr)))
                PC.location = (1.85 - .52, 5.35 - .08, lerp(1.04 + .06 * math.sin(6 * t), 1.42, fr))
                PC.rotation_euler = (.5, .4, 0)
            else:
                f.pose(t, (q * .5, -.6), .8 + .3 * fr, .3, .06 * math.sin(2 * t + i), .22, 0, .12, blink=lt - 1.2 * i, a=(.30, -.36, .92 + .03 * math.sin(3 * t + i)), b=(-.30, -.36, .92))
        dolly(u, (-1.1, .8, 2.35), (.45, 1.35, 1.75), (.0, 5.2, .95), (.0, 6.1, 1.35), lerp(23, 25, u), (.04, -.04))
        return {}
    return anim


def s_guess(S, T):
    """What Burghi thinks: on a round brass sonar screen a sweep of light draws, dot by dot, a folding chair on the sea floor, with a fish sunbathing on it; he bows to it, proud."""
    P.air("nite50", 1.5)
    room(1, 7.6, 3)
    SC = K.empty("scr", (-.35, 6.3, 1.55))
    ring(BRAS(), SC, (0, 0, 0), 1.18, .10, (PI / 2, 0, 0))
    cyl(K.pbr("a_scr", (.010, .055, .038), .3, coat=.6), SC, (0, .03, 0), 1.16, .05, (PI / 2, 0, 0), n=80)
    for q in (.4, .78):
        ring(PETR(), SC, (0, -.01, 0), q, .006, (PI / 2, 0, 0))
    SW = K.empty("swp", (0, -.02, 0), SC)
    hb(glow("a_swp", (.55, 1, .42), 1.3), SW, (.56, 0, 0), (.56, .004, .010), bevel=0)
    pts = []
    for p, q, n in (((-.52, -.55), (.50, .30), 16), ((-.45, .28), (.45, -.55), 16), ((-.45, .28), (.50, .30), 0), ((-.60, -.62), (.66, -.62), 14)):
        pts += [(lerp(p[0], q[0], i / max(1, n - 1)), lerp(p[1], q[1], i / max(1, n - 1))) for i in range(n)]
    pts += [(-.45 + .95 * k / 11, .29 - .34 * math.sin(PI * k / 11)) for k in range(12)]
    pts += [(.02 + .22 * math.cos(2 * PI * k / 11), .20 + .10 * math.sin(2 * PI * k / 11)) for k in range(11)] + [(.32, .28), (.32, .13), (.28, .20)]
    DT = [(ball(glow("a_dot", (.62, 1, .46), 1.4), SC, (px, -.03, pz), .024), (math.atan2(pz, px) % (2 * PI)) / (2 * PI)) for px, pz in pts]
    b = owner()
    CH = Chair()
    z = ziad((-1.75, 5.2, 0))
    keylight(1.0, (0, 2.6, 1.6))

    def anim(t, lt, u):
        a = 2 * PI * seg(u, .04, .62) + (0 if u < .62 else 3 * (u - .62))
        SW.rotation_euler = (0, -a, 0)
        for o, p in DT:
            on = seg(u, .04, .62) > p
            q = .6 + .4 * math.sin(8 * t + 9 * p)
            o.scale = ((.020 + .010 * q) if on else .0001,) * 3
        bo = math.sin(PI * seg(u, .74, .95))
        bu(T, t, lt, b, 1.15, 4.8, .55 - 1.0 * seg(u, .4, .6), z=.05 * abs(math.sin(5 * t)), look=(-.6 + .6 * u, .5 - .5 * u), wide=1.2, brow=1., tilt=.08 * math.sin(3 * t), nod=.35 * bo, arms=(lerp(1.3, 2.4, seg(u, .3, .5)), 1.6 + .2 * math.sin(6 * t)), blink=lt - 1.8)
        CH.put((1.62, 5.1, .76), PI / 2, .95, .85, (0, -PI / 2 - .1))
        zi(T, t, z, (.30, -.30, 1.30, .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.55, pitch=.02, tilt=.12, lean=.03, brows=-.2 + .6 * u, blink=lt - 1.)
        dolly(u, (.75, .55, 1.15), (-.25, .85, 1.45), (-.05, 5.6, 1.30), (-.05, 5.6, 1.30), lerp(22, 25, u), (-.04, .03))
        return {}
    return anim


def s_two(S, T):
    """Two charts on a washing line over the deck, face to face: one, with the island as a red nose, shouts; the other, empty blue, shakes itself; the wind turns them back to back; Ziad stands between them and stops his ears."""
    P.air("map50", 1.2)
    Se = Sea(.9, (6.5, 22), (-14, 14))
    hb(O.WOOD(0), None, (0, 4.2, -.06), (7, 2.3, .05), bevel=0)
    for q in (-3.4, 3.4):
        cyl(BRAS(), None, (q, 5.9, 1.45), .05, 2.9)
    RP = K.tube("lin", [(-3.4 + .68 * k, 5.9, 2.8 - .10 * math.sin(PI * k / 10)) for k in range(11)], .018, LEATHER(), None)
    C1, C2 = Chart(1.75, 1.3, 0), Chart(1.75, 1.3, 1, 1)
    E1, E2 = face(C1, 1.2, .28), face(C2, 1.2, .28)
    MO = [ball(K.pbr("a_mou", (.16, .035, .018), .6), c.B, (0, -.03, -.28), .1) for c in (C1, C2)]
    z = ziad((0, 0, 0))
    SK = mapsky(23., 33)
    keylight(1.2, (0, 2.6, 1.6))
    assert RP

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        Se.o.location = (0, 0, -.6)
        a = seg(u, .04, .46)
        k1, k2 = math.sin(PI * a) ** .5 if 0 < a < 1 else 0, math.sin(PI * seg(u, .50, .95)) ** .5
        bk = ease(seg(u, .90, 1.))
        C1.put((-1.12 + .10 * k1, 5.75, 2.08), (.05 * math.sin(6 * t) * k1, .10 * k1 * math.sin(9 * t), .30 - .9 * bk), 1.)
        C2.put((1.12 - .10 * k2, 5.75, 2.08), (.05 * math.sin(6 * t) * k2, .10 * k2 * math.sin(9 * t), -.30 + .9 * bk), 1.)
        E1.put((.9, 0), .7 + .5 * k1, lt - 1., -.8 * k1)
        E2.put((-.9, 0), .7 + .5 * k2, lt - 1.8, -.8 * k2)
        for o, k, p in ((MO[0], k1, 0), (MO[1], k2, 2)):
            o.scale = (.16, .03, .015 + .10 * k * abs(math.sin(8 * t + p)))
        z.location = (0, 4.9, 0)
        ea = ease(seg(u, .45, .56))
        zi(T, t, z, (lerp(.55, .27, ea), lerp(-.30, -.14, ea), lerp(1.32, 1.56, ea) + .05 * math.sin(3 * t), .1, .3), (lerp(-.55, -.27, ea), lerp(-.30, -.14, ea), lerp(1.32, 1.56, ea) + .02 * math.sin(3 * t + 1), -.1, .3), 1, yaw=.55 * math.sin(PI * (u - .5)), pitch=.02, lean=.04, brows=.8, blink=lt - 1.6)
        dolly(u, (-.75, -.2, 1.0), (.65, .1, 1.35), (0, 5.6, 1.55), (0, 5.6, 1.52), lerp(22, 24, u), (.05, -.05))
        return {}
    return anim


def s_liar(S, T):
    """A night interrogation: both charts sit rolled on stools under one swinging lamp, eyes wide; Burghi in front with the lamp's chain in his hand looks from one to the other; both point at each other with their corners."""
    P.air("nite50", 1.35)
    room(4, 8.0, 5)
    LA = K.empty("lam", (0, 5.2, 3.9))
    cyl(INK(), LA, (0, 0, -.7), .010, 1.4)
    K.prim("cone", "lsh", S0.TOM(), LA, loc=(0, 0, -1.46), radius1=.34, radius2=.06, depth=.24, vertices=50)
    ball(glow("a_blb", (1, .82, .48), 3.), LA, (0, 0, -1.58), .09)
    L_ = K.light("SPOT", (0, 0, -1.55), 260, (1, .82, .50), .08)
    L_.parent = LA
    L_.data.spot_size, L_.data.spot_blend = 1.9, .5
    C1, C2 = Chart(1.15, 1.15, 0), Chart(1.15, 1.15, 1, 1)
    E1, E2 = face(C1, 1.15, .24), face(C2, 1.15, .24)
    for q in (-1, 1):
        cyl(O.WOOD(1), None, (q * 1.05, 5.6, .52), .30, .05)
        for k in range(3):
            K.tube("stl", [(q * 1.05 + .16 * math.cos(2.1 * k), 5.6 + .16 * math.sin(2.1 * k), .5), (q * 1.05 + .28 * math.cos(2.1 * k), 5.6 + .28 * math.sin(2.1 * k), 0)], .022, O.WOOD(1), None)
    AM = [K.tube("arm", [(0, 0, k * .1) for k in range(6)], .028, PAP(), None) for _ in range(2)]
    AH = [ball(PAP(), None, (0, 0, 0), (.055, .04, .055)) for _ in range(2)]
    b = owner()
    keylight(.55, (0, 2.6, 1.4))

    def anim(t, lt, u):
        LA.rotation_euler = (.05 * math.sin(1.4 * t), .20 * math.sin(1.9 * t), 0)
        po = ease(seg(u, .55, .68))
        for i, (c, e, q) in enumerate(((C1, E1, -1), (C2, E2, 1))):
            c.put((q * 1.05, 5.55, 1.15), (0, .05 * math.sin(11 * t + i) * (1 - po) + q * .1 * po, -q * .22), 1.)
            e.put((-q * .8 * po, .1 - .3 * (1 - po)), 1.2, lt - 1.3 * i, .8 - 1.4 * po)
            p0 = Vector((q * .52, 5.42, 1.15))
            p1 = Vector((lerp(q * .45, q * .12, po), 5.25, lerp(.85, 1.22 + .10 * (i - .5) * 2, po)))
            A.pts(AM[i], [tuple(p0.lerp(p1, k / 5) + Vector((0, 0, -.12 * math.sin(PI * k / 5) * (1 - .5 * po)))) for k in range(6)])
            AH[i].location = p1
        bu(T, t, lt, b, .0, 4.25, PI + .5 * math.sin(2.4 * t), z=0, look=(.6 * math.sin(2.4 * t), .3), wide=.9, brow=-.8, tilt=.1 * math.sin(2.4 * t), arms=(1.0, 1.2), blink=lt - 1.1)
        dolly(u, (-1.0, .9, 1.9), (.55, .55, 1.25), (0, 5.4, 1.15), (0, 5.4, 1.10), lerp(25, 22, u), (.06, -.04))
        return {}
    return anim


def s_go(S, T):
    """The sea is the printed chart: the ship sails at the drawn island; the crew at the bow duck; the red coast line opens like a curtain, the ship goes straight through the middle; behind it the ink closes and only waves are left."""
    P.air("map50", 1.2)
    Se = Sea(.6, (-1, 20), (-11, 11), (100, 80), K.pbr("a_wtc", (.045, .20, .165), .35, bump=.4, bscale=9, coat=.3))
    a, r = M0.coast(0, 100)
    LN = [K.tube("lin", [(0, 0, k * .01) for k in range(101)], (.055, .016)[j], (S0.TOM(), IVOR())[j], None) for j in range(2)]
    SH = Hull("res")
    CR = []
    for i in range(4):
        G_ = K.empty("crw", (.95 + .13 * (i % 2), -.18 + .12 * i, .02), SH.D)
        V.lathe("yb", [(0, 0), (.040, 0), (.055, .07), (.034, .14), (0, .15)], (MUST(), PETR(), OLIV(), INK())[i], G_, n=24)
        ball(K.pbr("w_sk%d" % i, ((.62, .34, .17), (.34, .17, .08), (.74, .44, .24), (.48, .25, .12))[i], .6), G_, (0, 0, .19), .050)
        ball((S0.TOM(), INK(), MUST(), PETR())[i], G_, (0, 0, .215), (.054, .054, .036))
        CR.append(G_)
    keylight(1.2, (0, 2.8, 3.))

    def anim(t, lt, u):
        Se.put(t)
        x0 = lerp(-4.4, 3.4, ease(u) * .5 + u * .5)
        for j, o in enumerate(LN):
            q = 1 + .20 * j
            x, y = 1.0 + q * 5.0 * r * np.cos(a), 6.6 + q * 3.6 * r * np.sin(a)
            d = np.exp(-((x - x0) / 1.0) ** 2)
            y = 6.6 + (y - 6.6) * (1 - .0 * d) + np.sign(y - 6.6) * .75 * d * np.exp(-np.abs(y - 6.6) / 1.0)
            fade = 1 - ease(seg(u, .72, .95))
            zq = Se.h(x, y, t) + .04 - .35 * (1 - fade)
            p = [tuple(v) for v in np.stack([x, y, zq], -1)]
            A.pts(o, p + [p[0]])
        h, rx, ry = swell(Se, t, x0, 6.6, .5)
        SH.put((x0, 6.6, h - .10), 0, 1.25, (rx, ry), t)
        dk = math.sin(PI * seg(u, .10, .42))
        for i, g in enumerate(CR):
            g.scale = (1, 1, 1 - .35 * dk)
            g.rotation_euler = (0, -.1 * dk, .8 * math.sin(2 * t + i) * seg(u, .5, .6))
        dolly(u, (-1.6, .6, 2.2), (1.7, .7, 3.3), (lerp(-2, 0, .3), 6.5, .5), (1.6, 6.5, .3), lerp(23, 25, u), (-.05, .06))
        return {}
    return anim


def s_dip(S, T):
    """On the ship's ladder: Burghi climbs down backwards, chair on his back, and stretches the wheel towards the water like someone who tries the bath; Ziad above holds him by a rope; a wave gives him the bath."""
    P.air("sea50", 1.2)
    Se = Sea(.7, (1.2, 14))
    hb(S0.TOM(), None, (0, 5.6, 1.6), (5, .10, 1.55), (.12, 0, 0), bevel=.02)
    hb(IVOR(), None, (0, 5.36, 2.62), (5, .05, .07), bevel=.01)
    for i in range(5):
        cyl(BRAS(), None, (-3.6 + 1.8 * i, 5.46, 1.9), .20, .05, (PI / 2 + .12, 0, 0))
        cyl(K.pbr("a_gls", (.09, .17, .13), .08, coat=1.), None, (-3.6 + 1.8 * i, 5.42, 1.9), .15, .05, (PI / 2 + .12, 0, 0))
    for q in (-.30, .30):
        K.tube("ldr", [(q, 5.15, 3.0), (q, 5.0, .2)], .028, LEATHER(), None)
    for k in range(8):
        cyl(O.WOOD(0), None, (0, 5.02 + .014 * k, .35 + .34 * k), .028, .62, (0, PI / 2, 0))
    b = owner()
    CH = Chair()
    z = ziad((0, 0, 0))
    hb(O.WOOD(0), None, (0, 6.5, 2.60), (5, 1.0, .03), bevel=0)
    RP = K.tube("rop", [(0, 0, k * .1) for k in range(10)], .022, MUST(), None)
    SP_ = [(ball(K.pbr("a_drp", (.50, .72, .56), .08, coat=1.), None, (0, 0, -9), .02), i) for i in range(40)]
    keylight(1.2, (0, 2.6, 1.6))

    def anim(t, lt, u):
        Se.put(t)
        zb = lerp(1.55, .42, ease(seg(u, .02, .55))) + .04 * math.sin(7 * t) * (u < .55)
        bu(T, t, lt, b, .02, 4.70, .35 * math.sin(1.5 * t), z=zb, look=(.1, -.9 + 1.4 * seg(u, .74, .8)), wide=1.0 + .5 * seg(u, .72, .8), brow=.5 + .8 * seg(u, .72, .8), tilt=.14 * math.sin(3 * t), nod=.15 * (u < .7), arms=(lerp(1.4, 2.6, seg(u, .72, .8)), lerp(1.4, 2.6, seg(u, .72, .8))), blink=lt - 1.9)
        CH.put((.05, 4.98, zb + .80), PI / 2, .9, .88, (0, -PI / 2 + .1))
        z.location = (-.95, 6.0, 2.63)
        zi(T, t, z, (.42, -.52, .82 + .03 * math.sin(5 * t), .1, .1), (.20, -.46, .96 + .03 * math.sin(5 * t), .1, .1), 1, yaw=.45, pitch=.42, lean=.24, brows=.9, blink=lt - 1.)
        A.pts(RP, [(lerp(-.55, .02, k / 9), lerp(5.45, 4.85, k / 9), lerp(3.45, zb + 1.18, k / 9) - .10 * math.sin(PI * k / 9)) for k in range(10)])
        e = seg(u, .70, .98)
        for o, i in SP_:
            r = random.Random(i)
            a, q = r.uniform(0, 2 * PI), r.uniform(.4, 1.)
            o.location = (.02 + 1.3 * q * e * math.cos(a), 4.5 + .6 * q * e * math.sin(a), .25 + 2.9 * q * e - 3.1 * e * e) if 0 < e < 1 else (0, 0, -9)
            o.scale = (.022 + .03 * r.random(),) * 3
        dolly(u, (1.25, .55, 2.35), (-.65, .35, 1.0), (-.25, 5.0, 2.0), (-.12, 5.0, 1.25), lerp(21, 23, u), (-.05, .05))
        return {}
    return anim


def s_abyss(S, T):
    """The camera falls: past the wheel in the water, past fish with lanterns, past a jelly bell, past a sleeping whale, down along a brass plumb line that never ends, into a valley where the plumb touches the bottom at last and a crab signs for it."""
    P.air("deep50", 1.1)
    r = random.Random(12)
    D_ = 15.
    hb(glow("a_srf", (.70, .84, .48), .8), None, (0, 9.5, 1.6), (12, .1, .9), bevel=0)
    KE = K.mesh("kel", np.stack([np.array([-3, 3, 3, -3]), np.array([5.2, 5.2, 7, 7]), np.array([.62, .62, .62, .62])], -1), [(0, 1, 2, 3)], O.WOOD(1), None)
    b = owner()
    LN = cyl(BRAS(), None, (.55, 5.0, .6 - D_ / 2), .014, D_)
    PB = V.lathe("plb", [(0, -.26), (.10, -.06), (.12, .06), (.05, .14), (0, .15)], BRAS(), None, n=40)
    FI = []
    for i in range(16):
        f = Y0.Fish((S0.TOM(), MUST(), OLIV(), PETR())[i % 4], IVOR(), False)
        l_ = ball(glow("a_lnt", (1, .80, .36), 2.2), f.E, (-.52, 0, .42), .05)
        K.tube("ant", [(-.10, 0, .28), (-.28, 0, .48), (-.50, 0, .44)], .012, INK(), f.E)
        FI.append((f, r.uniform(-2.3, 2.3), r.uniform(5.2, 7.2), -.8 - .78 * i, i))
        assert l_
    JE = [ball(K.pbr("a_jel", (.80, .56, .22), .3, alpha=.55, emit=(.9, .6, .2), es=.35), None, (0, 0, -9), .3) for _ in range(3)]
    JT = [[K.tube("jlt", [(0, 0, -k * .1) for k in range(8)], .012, MUST(), None) for _ in range(5)] for _ in range(3)]
    W_ = Whale()
    for i in range(18):
        x = -5 + .6 * i
        K.prim("cone", "flr", K.pbr("a_flr", (.085, .13, .070), .95, bump=1., bscale=6), None, loc=(x, 6.4 + r.uniform(-.4, 1.6), -D_ + .3), radius1=1.1, radius2=.1, depth=r.uniform(.7, 1.9), vertices=9, rot=(0, 0, r.random()))
    hb(K.pbr("a_flr", (.085, .13, .070), .95, bump=1., bscale=6), None, (0, 5.5, -D_ - .12), (8, 4, .1), bevel=0)
    cr = Crab()
    L1 = K.light("POINT", (0, 2.6, 0), 210, (1, .90, .60), .4)
    keylight(.7, (0, 2.6, 1.4))
    assert KE

    def anim(t, lt, u):
        e = ease(seg(u, .10, .84))
        zc = lerp(1.0, -D_ + .75, e)
        bu(T, t, lt, b, -.45, 5.0, .2 * math.sin(t), z=.30 + .03 * math.sin(2 * t), look=(.3, -.95), wide=1.4, brow=1.2, tilt=.08 * math.sin(3 * t), arms=(1.8, 1.8), blink=lt - 2.4)
        LN.location.z = .9 - D_ / 2
        PB.location = (.55, 5.0, lerp(-1.2, -D_ + .30, ease(seg(u, .05, .86))) + .0)
        for f, x, y, z_, i in FI:
            f.put(t + i, (x + .3 * math.sin(.6 * t + i), y, z_), (0, 0, 0 if i % 2 else PI), .42, .3 + .3 * math.sin(2 * t + i), (0, .3))
        for i, o in enumerate(JE):
            p = abs(math.sin(1.7 * t + i))
            c = ((-1.4, 1.5, -.9)[i], 5.6, (-3.4, -6.6, -10.4)[i] + .12 * math.sin(1.7 * t + i))
            o.location, o.scale = c, (.36 - .06 * p, .36 - .06 * p, .24 + .06 * p)
            for j, w in enumerate(JT[i]):
                A.pts(w, [(c[0] - .2 + .1 * j + .05 * math.sin(2 * t + j + k * .7), c[1], c[2] - .1 - .12 * k) for k in range(8)])
        W_.put(t, (1.9, 7.6, -8.3), .15, .95, .1, 1., (0, 0))
        cr.put(t, (.05, 4.75, -D_), .3, 1.5, .8 * seg(u, .82, .88), (.7, .6), 1 - seg(u, .84, .88))
        L1.location = (.6, 2.4, zc + .5)
        cam((lerp(.75, -.55, u), .75, zc + .15), (lerp(-.05, .25, u), 5.3, zc - lerp(.10, .12, e)), 23, roll=lerp(-.04, .05, u))
        return {}
    return anim
