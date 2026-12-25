"""FILM 52, scene 9: a stadium of fire.

Lines: 0 Z he went down on the rope... and saw a stadium of fire! | 1 B and who was playing? | 2 Z thousands of flames, dancing round him! | 3 B and the smoke? how did he see? | 4 Z there is no smoke... this gas burns clean! | 5 B and his friends up there? | 6 Z small, like ants! | 7 B and what did he feel? | 8 Z as if he walked on another planet!"""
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
    import firehole as B0
    from firehole import Blaze, Camel, Engine, Flames, Germ, Micro, Mountain, Pit, Sparks, Splash, bucket, burghi, phone, rig, station, suit, well, yurt, FM, RED, SANDN, SCORCH, SILV, TILE
    import milky as Y0
    import roost as N0
    from atlas import Chart, Crab, Sea, coast, palm, swell, town
    from lostprop import BELL, BONE, DUNE, PAPR, PURP, SAIL, SKIN, Bones, Report, Sawfish, Spino, carton, counter, dbell, crate, dunes, guide, hammer, nizar, person, purple, rain, shelves, slab, spine, stamp, straw, stromer, table, tashman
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
SOURCES = [(0, 0, "National Geographic"), (2, 2, "National Geographic"), (4, 4, "National Geographic"), (6, 6, "National Geographic"), (8, 8, "National Geographic")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_down)), dict(t0=w(1) - .3, f=live(s_match)), dict(t0=w(2) - .3, f=live(s_dance)), dict(t0=w(3) - .3, f=live(s_fog)),
            dict(t0=w(4) - .3, f=live(s_clean)), dict(t0=w(5) - .3, f=live(s_spyg)), dict(t0=w(6) - .3, f=live(s_ants)), dict(t0=w(7) - .3, f=live(s_mic)),
            dict(t0=w(8) - .3, f=live(s_planet))]


def s_down(S, T):
    """He hangs on the rope over an arena: tiers of rock like seats, on every seat a flame, and a wave runs through the ranks as he turns slowly down."""
    P.air("pit52", 1.8)
    sc = SCORCH()
    n, k = 120, 41
    A2, Q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, k))

    def tier(q):
        st = np.clip((q - .30) / .70, 0, 1) * 7
        i = np.floor(st)
        f = np.clip((st - i - .55) / .35, 0, 1)
        return 2.2 * np.minimum(q / .30, 1) + (np.clip((q - .30) / .70, 0, 1)) * 6.6, .52 * (i + f)
    R_, H_ = tier(Q)
    ed = 1 + .02 * np.sin(7 * A2)
    K.mesh("arn", np.stack([1.15 * R_ * ed * np.cos(A2), 11 + R_ * ed * np.sin(A2), H_ - .9], -1).reshape(-1, 3), OK.grid(n, k), sc, None)
    r = random.Random(4)
    L_ = []
    for i in range(7):
        rr, hh = (float(v) for v in tier(np.float64(.30 + .70 * (i + .28) / 7)))
        c = 22 + 7 * i
        for j in range(c):
            a = 2 * PI * (j + .5 * (i % 2)) / c + r.uniform(-.04, .04)
            x, y = 1.15 * rr * math.cos(a), 11 + rr * math.sin(a)
            if y > 6.2:
                L_.append((x, y, hh - .92, r.uniform(.42, .60), a))
    FL = Flames([p[:4] for p in L_], 41)
    LS = [K.light("POINT", (x, y, 1.2), 330, (1, .48, .14), .8) for x, y in ((-4, 11), (4, 11), (0, 15), (0, 8.5))]
    f = suit(.80)
    RP_ = K.tube("rop", [(0, 0, 0)] * 2, .030, MUST(), None)
    SP = Sparks(60, ((-4, 4), (7, 14)), (-.5, 5), 13)
    K.light("SPOT", (1.2, 4.6, 4.2), 620, (1, .80, .50), .4, (.25, 8.6, 1.6), None, 34, .6)
    keylight(.9, (0, 1.6, 2.6))

    def anim(t, lt, u):
        FL.put(t, [.75 + .75 * max(0, math.sin(p[4] - 3.4 * t)) ** 3 for p in L_])
        SP.put(t)
        for i, l in enumerate(LS):
            l.data.energy = 330 * (1 + .15 * math.sin(11 * t + 2 * i))
        zz = lerp(3.1, .35, ease(u))
        sw = .05 * math.sin(1.6 * t)
        f.R.location = (.25 + 1.6 * sw, 8.6, zz)
        f.R.rotation_euler = (0, sw, 1.1 * math.sin(.75 * t) - .2)
        f.pose(t, look=(.4 * math.sin(1.3 * t), -.3), wide=1.1, brow=.8, yaw=.4 * math.sin(1.1 * t), nod=.10, blink=lt - 1.9, a=(.10, -.22, 1.42), b=(-.50 - .05 * math.sin(3 * t), -.12, .95 + .06 * math.sin(3 * t)))
        A.pts(RP_, [(.25, 8.6, 9.5), (.25 + 1.6 * sw + .06, 8.45, zz + .72)])
        dolly(ease(u), (1.0, 2.6, 4.3), (-.7, 3.9, 2.2), (.25, 10, 1.75), (.1, 10, .95), lerp(24, 26, u), (.07, -.05))
        return {}
    return anim


def s_match(S, T):
    """Burghi has a whistle and a card: flames with headbands in green and mustard kick a ball of embers; the goalkeeper, a big lazy flame, lets it through his own belly; Burghi throws his whistle away with both arms up: goal."""
    P.air("pit52", 1.85)
    dunes(-.02, 95, (1.2, 24), (-14, 14), .04, SCORCH())
    lm = K.pbr("f_lin", (.60, .47, .26), .95)
    hb(lm, None, (.4, 7.9, .012), (3.4, .035, .004), bevel=0)
    ring(lm, None, (-.6, 6.3, .014), .85, .025).scale.z = .15
    GO = [cyl(IVOR(), None, (x, 8.1, .85), .05, 1.7, n=20) for x in (.9, 3.5)] + [cyl(IVOR(), None, (2.2, 8.1, 1.70), .05, 2.7, (0, PI / 2, 0), n=20)]
    for i in range(12):
        x = .9 + 2.6 * i / 11
        K.tube("net", [(x, 8.1, 1.68), (x, 8.7, 1.1), (x, 8.8, .02)], .008, IVOR(), None)
    for i in range(6):
        K.tube("net", [(.9, 8.1 + .12 * i, 1.68 - .11 * i), (3.5, 8.1 + .12 * i, 1.68 - .11 * i)], .008, IVOR(), None)
    r = random.Random(3)
    PB = [(-6 + .62 * j + .31 * (i % 2), 10.2 + .8 * i, .15 + .45 * i, r.uniform(.4, .6)) for i in range(4) for j in range(20)]
    for i in range(4):
        hb(SCORCH(), None, (0, 10.3 + .8 * i, -.1 + .45 * i - .2), (8, .42, .42), bevel=.03)
    FL = Flames(PB, 42)
    KP = Blaze(1.0)
    PL_ = [Blaze(.62, bags=False) for _ in range(3)]
    HB = [K.tube("bnd", [(0, 0, 0)] * 13, .030, (OLIV(), MUST(), OLIV())[i], None) for i in range(3)]
    BA = ball(K.pbr("f_ebl", (.26, .055, .010), .9, emit=(1, .26, .02), es=.55, bump=1.6, bscale=9), None, (0, 0, 0), .15)
    BF = Flames([(0, 0, 0, .34), (.08, 0, 0, .26), (-.08, 0, 0, .26)], 5)
    b = burghi()
    WH = K.empty("whi", (0, 0, 0))
    ball(STEEL(), WH, (0, 0, 0), (.055, .035, .055))
    hb(STEEL(), WH, (-.07, 0, .03), (.05, .025, .02), bevel=.006)
    K.light("POINT", (1, 6.5, 1.6), 150, (1, .5, .15), .5)
    keylight(1.2, (0, 1.9, 1.8))

    def anim(t, lt, u):
        g = seg(u, .74, .80)
        FL.put(t, [1 + .7 * g * abs(math.sin(8 * t + i)) for i in range(len(PB))])
        s1, s2, s3 = seg(u, .05, .30), seg(u, .30, .52), seg(u, .56, .72)
        P0, P1, P2, P3 = Vector((-1.3, 6.4, .16)), Vector((.4, 7.0, .16)), Vector((.75, 6.2, .16)), Vector((2.2, 8.4, .75))
        p = P0.lerp(P1, s1) if s2 <= 0 else P1.lerp(P2, s2) if s3 <= 0 else P2.lerp(P3, s3)
        p = p + Vector((0, 0, .45 * math.sin(PI * (s1 if s2 <= 0 else s2)) if s3 <= 0 else .35 * math.sin(PI * s3)))
        if g > 0:
            p = Vector((2.2, 8.45, lerp(.75, .16, g)))
        BA.location, BA.rotation_euler = p, (8 * t, 5 * t, 0)
        BF.put(t, 1 if g < 1 else .7, 0, tuple(p + Vector((0, .02, -.05))))
        X_ = [(lerp(-1.65, -.4, s1), 6.5), (lerp(1.3, .75, s1), lerp(7.6, 7.05, s1)), (lerp(1.9, .95, s2) - .25 * seg(u, .5, .56), 6.05)]
        for i, B in enumerate(PL_):
            h_ = .10 * abs(math.sin(8 * t + 2 * i))
            B.put((X_[i][0], X_[i][1], h_), t + i, 1, ((p.x - X_[i][0]) * .5, 0), 1.2, lt - 1.2 - .4 * i, .3, .15, 0, 0, ((.45, -.2, .6 + .3 * g), (-.45, -.2, .6 + .3 * g)), 1, .14 * math.sin(8 * t + 2 * i), mood=.8)
            A.pts(HB[i], [(X_[i][0] + .255 * math.cos(a), X_[i][1] - .02 + .255 * math.sin(a), h_ + .52 + .01 * math.sin(3 * a)) for a in np.linspace(0, 2 * PI, 13)])
        KP.put((2.25, 7.75, 0), t, 1, ((p.x - 2.2) * .3, -.4 if s3 > .3 else 0), 1 + .4 * s3, lt - 2.1, .2 + .6 * s3, .3 * s3, .35 * (1 - s3), 0, ((.55, -.2, .55 + .5 * s3), (-.55, -.2, .55 + .5 * s3)))
        up = ease(seg(u, .76, .84))
        bu(T, t, lt, b, -2.15, 5.6, .55, z=.02 + .12 * abs(math.sin(8 * t)) * up, look=(.7, 0), wide=1.35 + .3 * up, brow=1.0, tilt=.06 * math.sin(3 * t), arms=(1.9 + .9 * up, lerp(2.5, 2.8, up)), blink=lt - 2.4)
        q = seg(u, .76, .95)
        WH.location = (-1.86, 5.24, 1.13) if q <= 0 else (-1.86 + .6 * q, 5.24, 1.13 + 2.2 * q - 3.4 * q * q)
        WH.rotation_euler = (0, 12 * q, 0)
        dolly(ease(u), (-1.0, .25, 1.15), (.55, .45, 1.55), (-.30, 6, 1.05), (.35, 6.5, 1.08), lerp(22, 23, u), (-.05, .05))
        return {}
    return anim


def s_dance(S, T):
    """He stands in the middle; seven rings of flames turn round him, one this way, one that way, like dancers at a feast; the camera sinks from high to his knees."""
    P.air("pit52", 1.8)
    n, k = 100, 30
    A2, Q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, k))
    R_ = 15 * Q
    K.mesh("bwl", np.stack([R_ * np.cos(A2), 9 + R_ * np.sin(A2), .0 + 3.6 * np.clip((Q - .52) / .30, 0, 1) ** .8 * (1 + .05 * np.sin(6 * A2)) + .03 * np.sin(5 * A2 + 20 * Q)], -1).reshape(-1, 3), OK.grid(n, k), SCORCH(), None)
    f = suit(.95)
    L_ = [(i, j, 9 + 5 * i) for i in range(7) for j in range(9 + 5 * i)]
    FL = Flames([(0, 0, 0, .50 + .10 * ((i * 7 + j * 3) % 5) / 4) for i, j, c in L_], 43)
    LS = [K.light("POINT", (3.2 * math.cos(a), 9 + 3.2 * math.sin(a), 1.0), 260, (1, .48, .14), .7) for a in (0.4, 2.2, 3.9, 5.4)]
    SP = Sparks(60, ((-4, 4), (6, 12)), (0, 5), 15)
    keylight(.8, (0, 1.6, 2.6))

    def anim(t, lt, u):
        kk = []
        for q, (i, j, c) in enumerate(L_):
            a = 2 * PI * j / c + (.42 if i % 2 else -.42) * t * (1.6 - .12 * i)
            r = 1.25 + .72 * i + .10 * math.sin(3 * t + i)
            y = 9 + r * math.sin(a)
            FL.P[q, 0], FL.P[q, 1], FL.P[q, 2] = r * math.cos(a), y, .03 + .16 * abs(math.sin(4 * t + i + PI * (j % 2)))
            kk.append(1 if y > 4.4 else .0)
        FL.put(t, kk)
        SP.put(t)
        for i, l in enumerate(LS):
            l.data.energy = 260 * (1 + .15 * math.sin(11 * t + 2 * i))
        f.R.location, f.R.rotation_euler = (0, 9, .02), (0, 0, .7 * math.sin(.9 * t))
        d = .10 * math.sin(4 * t)
        f.pose(t, look=(.5 * math.sin(t), 0), wide=1.15, brow=.8, yaw=.3 * math.sin(1.2 * t), tilt=.05 * math.sin(4 * t), blink=lt - 1.7, a=(.55, -.14, 1.0 + d), b=(-.55, -.14, 1.0 - d))
        dolly(ease(u), (-1.3, 2.6, 4.6), (.7, 4.9, 1.35), (0, 9, .5), (.0, 9, .95), lerp(21, 23, u), (.08, -.05))
        return {}
    return anim


def s_fog(S, T):
    """What Burghi expects: a cloud thick as porridge; only his eyes and a stick; two small wipers run over the eyes; he walks into a cooking pot that hangs there, dong; the cloud holds his hat."""
    P.air("film52", 1.3)
    dunes(0, 96, (1.2, 30), (-14, 14), .05, SCORCH())
    sm = K.pbr("f_smo", (.26, .205, .125), 1., bump=.7, bscale=3, sss=.15)
    r = random.Random(9)
    CL = [(ball(sm, None, (0, 0, 0), .1), r.uniform(-4.4, 4.4), r.uniform(6.5, 8.6), r.uniform(.0, 3.6), r.uniform(.45, .95), r.uniform(0, 6)) for _ in range(120)]
    CF = [(ball(sm, None, (0, 0, 0), .1), x, 4.9 + .25 * math.sin(3 * i), .10 + .10 * math.sin(2 * i), .30 + .08 * math.sin(5 * i), i) for i, x in enumerate(np.linspace(-3.2, 3.2, 15))]
    b = burghi()
    WP = []
    for q in (-1, 1):
        E = K.empty("wip", (0, 0, 0))
        cyl(INK(), E, (0, 0, .10), .011, .20, n=10)
        hb(INK(), E, (0, 0, .13), (.013, .012, .10), bevel=.004)
        WP.append((q, E))
    POT = K.empty("pot", (1.35, 5.25, 2.7))
    V.lathe("pot", [(0, -1.75), (.20, -1.74), (.34, -1.62), (.39, -1.40), (.35, -1.22), (.37, -1.19), (.33, -1.20), (.35, -1.40), (.30, -1.60), (0, -1.70)], COPP(), POT, n=70)
    K.tube("pth", [(-.36, 0, -1.2), (0, 0, -.85), (.36, 0, -1.2)], .016, IRON(), POT)
    cyl(IRON(), POT, (0, 0, .1), .014, 1.9, n=10)
    ST = K.tube("stk", [(0, 0, 0)] * 2, .022, O.WOOD(2), None)
    DG = [ring(K.pbr("f_ech", (.72, .55, .20), .6, emit=(1, .7, .25), es=.35, alpha=.65), None, (0, 0, -30), .1, .010, (PI / 2, 0, 0)) for _ in range(3)]
    keylight(1.45, (0, 1.9, 1.8))

    def anim(t, lt, u):
        for o, x, y, z_, s, f in CL:
            o.location = (x + .18 * math.sin(.8 * t + f), y, z_ + .14 * math.sin(1.1 * t + 2 * f))
            o.scale = (s * (1.15 + .05 * math.sin(t + f)), s * .8, s)
        for o, x, y, z_, s, f in CF:
            o.location = (x + .15 * math.sin(.9 * t + f), y, z_ + .06 * math.sin(1.3 * t + f))
            o.scale = (1.4 * s, s * .7, s)
        w = seg(u, .0, .56)
        hit = seg(u, .56, .60)
        rk = math.exp(-3.5 * max(0, u - .57) * 3) * (u > .57)
        x = lerp(-1.6, .72, w) - .12 * hit
        bu(T, t, lt, b, x, 5.4, .45 - .25 * hit, z=.02 + .04 * abs(math.sin(5 * t)) * (w < 1), look=(.2, 0) if u < .6 else (.6, .4), wide=1.5, brow=1.1, tilt=.05 * math.sin(4 * t) - .22 * rk, arms=(1.75, 2.1 + .1 * math.sin(4 * t)), blink=9)
        POT.rotation_euler = (0, -.22 * rk * math.cos(9 * (t - .57)), 0)
        H = b.matrix_basis
        for q, E in WP:
            E.location = H @ Vector((q * .13, -.42, 1.13))
            E.rotation_euler = (0, .85 * math.sin(6.5 * t), 0)
        hx = x + .50
        A.pts(ST, [(hx, 5.0, 1.15), (hx + .30 + .25 * math.sin(4 * t), 4.75, .06)])
        for i, o in enumerate(DG):
            e = seg(u, .57 + .05 * i, .68 + .05 * i)
            o.location = (1.05, 5.0, 1.32) if 0 < e < 1 else (0, 0, -30)
            o.scale = (1 + 5 * e, 1 + 5 * e, 1)
        dolly(ease(u), (.65, 1.05, 1.25), (-.35, .75, 1.40), (-.55, 6, 1.05), (.45, 6, 1.12), lerp(27, 26, u), (.05, -.05))
        return {}
    return anim


def s_clean(S, T):
    """Two pans over two fires: over the wood the pan turns black as shoe polish and a grumpy little cloud sits on it; over the ring of gas it stays bright: Ziad sees his own face in it and mends his helmet."""
    P.air("film52", 1.55)
    hb(K.pbr("f_pla", (.46, .33, .145), .9, bump=.4, bscale=20), None, (0, 8.6, 2.4), (9, .08, 2.8), bevel=0)
    hb(TILE(), None, (0, 5, -.06), (9, 4, .05), bevel=0)
    hb(O.WOOD(1), None, (.2, 6.1, .62), (2.6, .62, .06), bevel=.03)
    for x in (-2.2, 2.6):
        hb(O.WOOD(1), None, (x, 6.1, .30), (.10, .45, .30), bevel=.03)
    for i in range(6):
        a = PI * i / 6
        K.tube("log", [(-1.25 + .36 * math.cos(a), 6.0 + .30 * math.sin(a), .74), (-1.25 - .36 * math.cos(a), 6.0 - .30 * math.sin(a), .82)], .055, BARK(), None)
    ring(STONE9(), None, (-1.25, 6.0, .71), .47, .07)
    FW = Flames([(-1.25 + .16 * math.cos(a), 6.0 + .14 * math.sin(a), .80, .52) for a in np.linspace(0, 5.3, 7)], 44)
    hb(IRON(), None, (1.35, 6.0, .74), (.48, .42, .06), bevel=.03)
    ring(BRAS(), None, (1.35, 6.0, .84), .25, .035)
    FG = Flames([(1.35 + .25 * math.cos(a), 6.0 + .22 * math.sin(a), .86, .22) for a in np.linspace(0, 2 * PI, 22, endpoint=False)], 45)
    PN = []
    for x in (-1.25, 1.35):
        E = K.empty("pan", (x, 6.0, 1.40))
        V.lathe("pan", [(0, 0), (.38, .005), (.46, .10), (.445, .10), (.37, .025), (0, .02)], STEEL(), E, n=80)
        K.tube("phn", [(.44, 0, .07), (.72, 0, .10), (1.02, 0, .12)] if x < 0 else [(-.44, 0, .07), (-.72, 0, .10), (-1.02, 0, .12)], .035, O.WOOD(0), E)
        PN.append(E)
    SO = V.lathe("sot", [(0, -.006), (.386, -.002), (.468, .10)], K.pbr("f_sot", (.012, .009, .006), 1.), PN[0], n=80)
    sm = K.pbr("f_smd", (.20, .155, .095), 1., bump=.6, bscale=3, sss=.1)
    CE_ = K.empty("grc", (-1.25, 6.0, 2.35))
    for i, (x, z_, s) in enumerate(((0, 0, .30), (-.28, -.04, .22), (.28, -.05, .23), (-.12, .17, .21), (.15, .15, .20))):
        ball(sm, CE_, (x, .04 * i, z_), (s * 1.1, s * .8, s))
    ce = Eyes(CE_, (0, -.23, .02), .85, .085)
    PF = [(ball(sm, None, (0, 0, -30), .1), i / 12) for i in range(12)]
    SH = [hb(glow("f_shi", (1, .85, .5), 1.4), None, (0, 0, -30), (.12, .004, .012), bevel=0), hb(glow("f_shi", (1, .85, .5), 1.4), None, (0, 0, -30), (.012, .004, .12), bevel=0)]
    z = B0.ziad()
    keylight(1.45, (0, 1.9, 1.8))

    def anim(t, lt, u):
        FW.put(t, 1, .1 * math.sin(3 * t))
        FG.put(t, 1 + .05 * math.sin(20 * t))
        so = ease(seg(u, .05, .45))
        SO.scale = (max(.02, so), max(.02, so), 1) if so < 1 else (1, 1, 1)
        for o, p in PF:
            e = (.55 * t + p) % 1
            o.location = (-1.25 + .30 * math.sin(6 * p + 3 * e), 5.9, 1.55 + .75 * e)
            o.scale = (.04 + .12 * math.sin(PI * min(1, e * 1.1)),) * 3
        CE_.location.z = 2.42 + .04 * math.sin(2 * t)
        CE_.scale = (.6 + .45 * so,) * 3
        ce.put((.8 * (u > .5), -.1), .8, lt - 2.0, -.6)
        PN[1].location.z = 1.40 + .02 * math.sin(3 * t)
        PN[1].rotation_euler = (.95 * ease(seg(u, .55, .66)), 0, 0)
        PN[1].location.y = 6.0 - .12 * ease(seg(u, .55, .66))
        e = seg(u, .66, .84)
        for o in SH:
            o.location = (1.52, 5.45, 1.62) if 0 < e < 1 else (0, 0, -30)
            q = max(.01, math.sin(PI * e))
            o.scale = (o.scale.x, o.scale.y, o.scale.z)
            o.rotation_euler = (0, 1.5 * e, 0)
            o.location.y = 5.45 if q > .1 else 40
        z.location = (.12, 7.1, .02)
        hm = ease(seg(u, .70, .80))
        zi(T, t, z, (lerp(.42, .22, hm), lerp(-.60, -.30, hm), lerp(1.38, 2.02, hm), .2 - .5 * hm, .2), (-.30, -.30, 1.12, 0, .35), 1, yaw=-.45 * seg(u, .1, .2) * (1 - seg(u, .42, .52)) + .5 * seg(u, .46, .56), pitch=.14, lean=.05, brows=1.0, blink=lt - 2.3)
        dolly(ease(u), (-.85, .45, 1.55), (.65, .75, 1.65), (-.55, 6, 1.42), (.45, 6, 1.42), lerp(24, 25, u), (-.05, .05))
        return {}
    return anim


def s_spyg(S, T):
    """Burghi lies on his back at the bottom and looks up through a spyglass much longer than he is; the camera looks him in the end: an eye as big as a plate; a small flame looks in from the other side."""
    P.air("pit52", 1.9)
    dunes(-.02, 97, (1.2, 24), (-14, 14), .05, SCORCH())
    X, V_ = np.meshgrid(np.linspace(-10, 10, 90), np.linspace(0, 1, 24))
    K.mesh("wal", np.stack([X, 12.5 + .3 * np.sin(1.7 * X + 4 * V_), -.2 + 5 * V_], -1).reshape(-1, 3), OK.grid(90, 24), SCORCH(), None)
    r = random.Random(6)
    FL = Flames([(r.uniform(-7, 7), r.uniform(8, 12), -.03, r.uniform(.5, 1.1)) for _ in range(70)], 46)
    K.light("POINT", (1, 8, 1.2), 320, (1, .48, .14), .7)
    b = burghi()
    TU = K.empty("spy", (0, 0, 0))
    for i, (r0, z0) in enumerate(((.10, 0), (.14, .42), (.185, .84), (.235, 1.26))):
        cyl((BRAS(), O.WOOD(0), BRAS(), O.WOOD(0))[i], TU, (0, 0, z0 + .21), r0, .44, n=60)
        ring(BRAS(), TU, (0, 0, z0 + .43), r0 + .010, .020)
    cyl(INK(), TU, (0, 0, 1.70), .215, .01, n=60)
    EY = K.empty("eye", (0, 0, 1.70), TU)
    ball(IVOR(), EY, (0, 0, .0), (.205, .205, .05))
    IR = ball(PETR(), EY, (0, 0, .045), (.105, .105, .014))
    PU_ = ball(INK(), EY, (0, 0, .056), (.055, .055, .010))
    GL = ball(glow("f_gls", (1, .92, .75), 1.2), EY, (.04, .05, .066), (.018, .018, .005))
    LD = hb(K.pbr("f_teal", (.030, .27, .235), .35, coat=.6), EY, (0, .22, .07), (.23, .21, .012), bevel=.004)
    BZ = Blaze(.40, bags=False)
    keylight(1.2, (0, 1.9, 1.9))

    def anim(t, lt, u):
        FL.put(t)
        sw = ease(seg(u, .0, .5))
        d = Vector((lerp(.75, .12, sw), lerp(-.25, -.72, sw), .66)).normalized()
        q = d.to_track_quat("Z", "Y")
        bu(T, t, lt, b, -.75, 5.9, .25, z=.02, look=(.4, .5), wide=1.4, brow=1.0, tilt=.12, nod=-.10, arms=(2.35 + .04 * math.sin(3 * t), 2.35), blink=9)
        TU.rotation_mode = "QUATERNION"
        TU.rotation_quaternion = q
        TU.location = b.matrix_basis @ Vector((.13, -.40, 1.18))
        lk = (.05 * math.sin(2.3 * t), .04 * math.sin(3.1 * t))
        for o, h in ((IR, .045), (PU_, .056)):
            o.location = (lk[0], lk[1], h)
        GL.location = (lk[0] + .03, lk[1] + .035, .066)
        bl = math.sin(PI * seg(u, .52, .58)) + math.sin(PI * seg(u, .80, .86))
        LD.scale = (.20, max(.002, .20 * bl), .012)
        LD.location = (0, .20 - .20 * bl, .075 if bl > .02 else -.2)
        k = ease(seg(u, .60, .72))
        BZ.put((lerp(2.2, .95, k), 5.0, .75 + .05 * math.sin(4 * t)), t, 1, (-.8, .2), 1.4, lt - 3.2, .7, .1, 0, 0, None, 1, -.15 * k, mood=.7)
        dolly(ease(u), (.75, .55, 1.0), (-.25, 1.15, 1.75), (-.2, 6, 1.35), (-.05, 5, 1.62), lerp(24, 27, u), (.05, -.05))
        return {}
    return anim


class Ant:
    """An ant in a fire helmet: three balls, six legs, two feelers."""

    def __init__(self, s=1.):
        self.E = E = K.empty("ant", (0, 0, 0))
        E.scale = (s,) * 3
        m = K.pbr("f_ant", (.20, .070, .022), .25, coat=.8)
        ball(m, E, (.32, 0, .27), (.21, .15, .155))
        ball(m, E, (.02, 0, .25), (.13, .10, .10))
        self.H = H = K.empty("anh", (-.20, 0, .32), E)
        ball(m, H, (0, 0, 0), (.14, .13, .13))
        self.ey = Eyes(H, (-.015, -.115, .04), .60, .080)
        V.lathe("anh", [(.20, .075), (.19, .095), (.135, .10), (.125, .16), (.08, .205), (0, .215)], RED(), H, n=50)
        K.tube("anh", [(-.13, 0, .10), (-.08, 0, .20), (0, 0, .235), (.08, 0, .20), (.13, 0, .10)], .018, MUST(), H)
        self.f = [K.tube("anf", [(-.09, q * .05, .07), (-.20, q * .08, .16), (-.28, q * .10, .10)], .010, m, H) for q in (-1, 1)]
        self.l = [(i, q, K.tube("anl", [(0, 0, 0)] * 4, .015, m, E, [1.3, 1, .9, .6])) for i in range(3) for q in (-1, 1)]

    def put(self, t, loc, rot=0., ph=0., look=(0, 0), blink=9., pull=0., ga=1.):
        self.E.location, self.E.rotation_euler = loc, (0, .12 * pull, rot)
        self.H.rotation_euler = (0, -.15 * pull + .06 * math.sin(3 * t + ph), 0)
        self.ey.put(look, 1.1, blink, .4)
        for i, q, o in self.l:
            s = math.sin(9 * t + ph + PI * ((i + (q > 0)) % 2)) * ga
            x = -.08 + .10 * i
            if i == 0 and pull > 0:
                A.pts(o, [(x, q * .06, .25), (x - .14, q * .10, .30), (x - .30, q * .05, .22), (x - .40, q * .03, .245)])
            else:
                A.pts(o, [(x, q * .06, .25), (x + .10 * (i - 1), q * .20, .33), (x + .20 * (i - 1) + .04 * s, q * .30, .12 + .03 * max(0, s)), (x + .26 * (i - 1) + .07 * s, q * .34, .0 + .05 * max(0, s))])


def s_ants(S, T):
    """On the edge of the hole: six ants in red helmets pull the rope in step, one beats time with a match; a big boot of Ziad steps carefully between them; the rope goes over the edge into the glow."""
    P.air("nite52", 1.9)
    stars(140, 98, (24, 44))
    n, m = 120, 60
    X, Y = np.meshgrid(np.linspace(-9, 9, n), np.linspace(1.0, 26, m))
    Z_ = np.where(X > 1.9 + .2 * np.sin(1.4 * Y), -4., 0.) + .03 * np.sin(3 * X + 2 * Y) + .015 * np.sin(8 * X - 3 * Y)
    K.mesh("dun", np.stack([X, Y, Z_], -1).reshape(-1, 3), OK.grid(n, m), SCORCH(), None)
    r = random.Random(2)
    for i in range(40):
        ball(STONE9(), None, (r.uniform(-4.5, 1.7), r.uniform(4.2, 11), .02), (r.uniform(.04, .16), r.uniform(.04, .12), r.uniform(.03, .10)), (0, 0, i))
    FL = Flames([(r.uniform(2.6, 7), r.uniform(6.8, 12), -.9 + .3 * r.random(), r.uniform(.7, 1.3)) for _ in range(40)], 47)
    K.light("POINT", (2.8, 5.6, -.2), 260, (1, .48, .14), .5)
    AN = [Ant(1.12) for _ in range(5)]
    BO = Ant(1.3)
    MT = K.empty("mch", (0, 0, 0))
    cyl(O.WOOD(2), MT, (0, 0, .22), .016, .5, n=12)
    ball(S0.TOM(), MT, (0, 0, .49), (.035, .035, .05))
    RP_ = K.tube("rop", [(0, 0, 0)] * 12, .034, MUST(), None)
    z = B0.ziad()
    z.scale = (3.4,) * 3
    keylight(1.3, (0, 1.9, 1.6))

    def anim(t, lt, u):
        FL.put(t, 1, .06)
        st = 1.15 * lt
        ph = st % 1
        x0 = -.42 * (math.floor(st) + ease(min(1, ph / .55)))
        pl = math.sin(PI * min(1, ph / .55))
        for i, a_ in enumerate(AN):
            x = (1.25 - .80 * i) + (x0 + .42 * 0) * .45
            a_.put(t, (x, 5.45 + .0 * i, .03), 0, i, (-.3, .2), lt - 1.2 - .37 * i, .5 + .5 * pl, .6)
        A.pts(RP_, [(3.0, 5.45, -1.6), (2.2, 5.45, -.15)] + [(1.75 - .55 * i, 5.45, .30 + .012 * math.sin(3 * i + 9 * t) * pl) for i in range(9)] + [(-3.8, 5.45, .30)])
        BO.put(t, (-.35, 6.75, .22 + .06 * pl), .5, 2, (.3, -.4), lt - 2.2, 0, 0)
        ball_ = Vector((-.78, 6.42, .72))
        MT.location, MT.rotation_euler = ball_, (0, -.5 + .9 * pl, 0)
        s = ease(seg(u, .40, .62))
        z.location = (lerp(-4.9, -3.6, s), lerp(8.6, 7.6, s), .9 * math.sin(PI * s))
        zi(T, t, z, (.42, -.20, 1.05, 1.0, .4), (-.42, -.20, 1.05, 1.0, .4), 1, pitch=.5, brows=1.0, blink=9)
        dolly(ease(u), (.95, 1.3, .60), (-.55, .75, 1.05), (.35, 6, .55), (-.05, 6, .72), lerp(25, 24, u), (.06, -.05))
        return {}
    return anim


def s_mic(S, T):
    """Burghi the reporter holds up a microphone as big as an ice cream; the silver man lifts his visor and a small cloud of steam comes out, he opens his mouth, but the camel eats the foam of the microphone."""
    P.air("nite52", 1.95)
    stars(160, 99, (24, 44))
    dunes(-.02, 100, (1.2, 8.0), (-14, 14), .05, SCORCH())
    dunes(-.4, 101, (13, 32), (-18, 18), .30, SANDN())
    yurt((-3.9, 11.5, .0), .8, 0)
    r = random.Random(7)
    FL = Flames([(r.uniform(-7, 7), r.uniform(8.8, 11.0), -.35, r.uniform(.5, 1.1)) for _ in range(60)], 48)
    K.light("POINT", (.5, 7.9, 1.0), 300, (1, .48, .14), .7)
    f, b, C1 = suit(.95), burghi(), Camel()
    MI = K.empty("mic", (0, 0, 0))
    cyl(INK(), MI, (0, 0, -.18), .038, .36, n=30, bevel=.01)
    FO = ball(K.pbr("f_foa", (.60, .33, .040), 1., bump=1.4, bscale=30), MI, (0, 0, .09), (.125, .125, .135))
    ring(BRAS(), MI, (0, 0, -.01), .055, .014)
    sm = K.pbr("f_stm", (.62, .54, .38), 1., bump=.5, bscale=3, sss=.2)
    SM = [(ball(sm, None, (0, 0, -30), .1), i / 12, (i * .618) % 1) for i in range(12)]
    keylight(1.3, (0, 1.9, 1.8))

    def anim(t, lt, u):
        FL.put(t)
        v = ease(seg(u, .20, .32))
        f.R.location, f.R.rotation_euler = (.55, 5.9, .02), (0, 0, -.45)
        f.vis.rotation_euler, f.vis.location = (-1.05 * v, 0, 0), (0, .04 * v, .22 * v)
        ea = seg(u, .62, .70)
        f.pose(t, look=(-.6 + 1.2 * ea, 0), wide=.9 + .5 * ea, brow=.6, yaw=-.15 + .4 * ea, talk=.7 * abs(math.sin(9 * t)) * (.40 < u < .62), blink=lt - 2.2, a=(.36, -.16, .56), b=(lerp(-.40, -.20, v * (1 - seg(u, .34, .42))), -.34, lerp(.55, 1.22, v * (1 - seg(u, .34, .42)))))
        for o, p, c in SM:
            e = seg(u, .27 + .10 * p, .52 + .10 * p)
            o.location = (.40 + .5 * (c - .5), 5.45 - .2 * e, 1.30 + 1.0 * e) if 0 < e < 1 else (0, 0, -30)
            o.scale = (.04 + .13 * math.sin(PI * e),) * 3
        up = ease(seg(u, .02, .14))
        bu(T, t, lt, b, -.95, 5.5, .55, z=.02, look=(.7, .1), wide=1.3 + .4 * ea, brow=1.0 - .6 * ea, tilt=.05 * math.sin(3 * t), arms=(1.6 + .75 * up, 1.7), blink=lt - 2.9)
        MI.location = (-.40, 5.12, lerp(.85, 1.28, up))
        MI.rotation_euler = (0, .35, 0)
        k = ease(seg(u, .46, .62)) - .8 * ease(seg(u, .72, .86))
        C1.put(t, (lerp(3.6, 1.72, k), 5.05, .02), PI, 1.0, None, .10 - .05 * k, (.5, .1), lt - 3.1, .2 + .8 * (u > .68), 1.0, .3)
        FO.scale = (.125, .125, .135) if u < .665 else (.05, .05, .045)
        dolly(ease(u), (-.75, .65, 1.45), (.45, .85, 1.55), (-.15, 6, 1.18), (.35, 6, 1.22), lerp(24, 26, u), (-.05, .05))
        return {}
    return anim


def s_planet(S, T):
    """The desert floor becomes a small round world: he strides over it in slow high steps, the fires are the grass, a big planet with one ring hangs behind, and a cooking spoon with a cloth is his flag."""
    P.air("nite52", 1.7)
    stars(420, 102, (24, 44))
    R_ = 5.2
    c = Vector((0, 9.5, -4.6))
    n, k = 140, 80
    A2, Q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(-PI / 2, PI / 2, k))

    def rr(a, q):
        return R_ * (1 + .010 * np.sin(6 * a) * np.cos(q) + .008 * np.sin(9 * q + 3 * a) * np.cos(q))
    G_ = K.empty("glb", c)
    r = rr(A2, Q)
    K.mesh("glb", np.stack([r * np.cos(Q) * np.cos(A2), r * np.sin(Q), r * np.cos(Q) * np.sin(A2)], -1).reshape(-1, 3), OK.grid(n, k), SCORCH(), G_)
    rn = random.Random(8)
    SPT = []
    while len(SPT) < 170:
        a, q = rn.uniform(0, 2 * PI), rn.uniform(-.75, .9)
        if abs(q + .10) > .10:
            SPT.append((a, q, rn.uniform(.35, .75)))
    FL = Flames([(0, 0, -30, s) for _, _, s in SPT], 49)
    PLN = K.empty("pln", (6.3, 26, 7.2))
    ball(K.pbr("f_pl", (.50, .27, .075), .8, bump=.3, bscale=2, col2=(.33, .20, .075), cscale=1.2), PLN, (0, 0, 0), 3.0)
    o = ring(K.pbr("f_rg", (.62, .46, .20), .8), PLN, (0, 0, 0), 4.6, .42)
    o.scale.z = .06
    PLN.rotation_euler = (.35, -.42, 0)
    ball(K.pbr("f_mn2", (.30, .33, .24), .9, bump=.8, bscale=5), None, (-7.4, 25, 6.4), .75)
    f = suit(.92)
    FG = K.empty("flg", (0, 0, 0))
    cyl(O.WOOD(1), FG, (0, 0, .15), .024, 1.5, n=14)
    ball(O.WOOD(1), FG, (0, 0, .98), (.085, .035, .12))
    X1, V1 = np.meshgrid(np.linspace(0, 1, 14), np.linspace(0, 1, 8))
    CL = K.mesh("clo", np.zeros((112, 3)), OK.grid(14, 8), MUST(), FG)
    CL.modifiers.new("s", "SOLIDIFY").thickness = .012
    LS = [K.light("POINT", (x, 7.4, 1.0), 170, (1, .48, .14), .6) for x in (-2.4, 2.4)]
    SP = Sparks(50, ((-5, 5), (6, 12)), (.2, 5), 16)
    keylight(1.15, (0, 1.9, 2.0))

    def anim(t, lt, u):
        w = .26 * t
        G_.rotation_euler = (0, w, 0)
        P_, kk = [], []
        for a, q, s in SPT:
            a2 = a - w
            v = Vector((math.cos(q) * math.cos(a2), math.sin(q), math.cos(q) * math.sin(a2)))
            P_.append(c + v * (R_ * .995))
            kk.append(ease(seg(v.z, .55, .80)))
        FL.P[:, :3] = np.array([tuple(p) for p in P_])
        FL.put(t, kk)
        SP.put(t)
        for i, l in enumerate(LS):
            l.data.energy = 170 * (1 + .15 * math.sin(11 * t + 2 * i))
        PLN.rotation_euler = (.35, -.42, .1 * t)
        st = PI * .55 * t
        hop = .62 * abs(math.sin(st)) ** 1.1
        y = 9.5 - R_ * math.sin(.10)
        f.R.location = (0, y, c.z + R_ * math.cos(.10) + .02 + hop)
        f.R.rotation_euler = (0, .10 * math.sin(st), .55)
        s_ = math.sin(st)
        f.pose(t, look=(.4, .2), wide=1.2, brow=.9, yaw=.2, blink=lt - 1.8, a=(.46, -.36, .95 + .10 * s_), b=(-.52, -.10, .85 + .25 * hop))
        M_ = Matrix.Translation(f.R.location) @ f.R.rotation_euler.to_matrix().to_4x4()
        FG.location = M_ @ Vector((.44, -.36, .90))
        FG.rotation_euler = (0, .14 + .05 * s_, 0)
        A.put(CL, np.stack([.03 + .62 * X1, .07 * np.sin(5 * X1 - 5 * t) * X1, .82 - .40 * V1 + .03 * np.sin(4 * X1 - 5 * t)], -1).reshape(-1, 3))
        dolly(ease(u), (-1.2, 1.6, 1.0), (.7, 1.1, 1.9), (.35, 9, 1.75), (.2, 9, 1.65), lerp(24, 22, u), (-.07, .06))
        return {}
    return anim
