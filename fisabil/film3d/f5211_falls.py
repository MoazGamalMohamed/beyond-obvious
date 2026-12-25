"""FILM 52, scene 11: a flame behind the waterfall.

Lines: 0 B second call: a fire inside a waterfall! | 1 Z we know it... it is in New York! | 2 B a fire behind the water, does it not drown? | 3 Z a small flame... and the waterfall is its curtain! | 4 B and who feeds it? | 5 Z gas that comes out of cracks in the rock! | 6 B and if I blow on it? | 7 Z it may go out... and then a new visitor lights it again! | 8 B what a spoilt fire!"""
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
SOURCES = [(1, 1, "ScienceDaily"), (3, 3, "ScienceDaily"), (5, 5, "ScienceDaily"), (7, 7, "Atlas Obscura")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_ring)), dict(t0=w(1) - .3, f=live(s_taxi)), dict(t0=w(2) - .3, f=live(s_dry)), dict(t0=w(3) - .3, f=live(s_stage)),
            dict(t0=w(4) - .3, f=live(s_waiter)), dict(t0=w(5) - .3, f=live(s_cracks)), dict(t0=w(6) - .3, f=live(s_blow)), dict(t0=w(7) - .3, f=live(s_queue)),
            dict(t0=w(8) - .3, f=live(s_spa))]


def _mos():
    return K.pbr("f_mos", (.085, .17, .040), .95, bump=1.4, bscale=22, col2=(.15, .22, .05), cscale=3.)


def _falls(w=3.2, y=8.6, h=4.2, x0=.3, cave=1.15, seed=1, par=None):
    """A cliff of thin shale layers with a hollow at its foot; returns f(t, open 0..1) that lets the water run down in front: open = the curtain is drawn aside."""
    rk = K.pbr("f_shl", (.17, .135, .070), .85, bump=1.1, bscale=7, col2=(.09, .085, .045), cscale=1.4)
    n, m = 150, 90
    X, Q = np.meshgrid(np.linspace(-9, 9, n), np.linspace(0, 1, m))
    Z_ = Q * (h + 1.5)
    lay = .09 * (np.floor(Z_ * 6 + .4 * np.sin(1.3 * X)) % 3) + .05 * np.sin(5 * X + 3 * np.floor(Z_ * 6))
    hol = 1.35 * np.clip(1.25 - ((X - x0) / cave) ** 2 - ((Z_ - .30) / 1.35) ** 2, 0, 1) ** .6
    Y = y + .55 * lay + .45 * Q + hol - .05 * (X - x0) ** 2 * .5
    K.mesh("shl", np.stack([X, Y, Z_ - .05], -1).reshape(-1, 3), OK.grid(n, m), rk, par)
    r = random.Random(seed)
    for i in range(20):
        x = r.uniform(-7, 7)
        s = r.uniform(.10, .34)
        ball(_mos() if i % 3 == 0 else STONE9(), par, (x, y - .9 - r.uniform(0, 1.2), .02), (s * 1.3, s, s * .7), (0, 0, i))
    for i in range(26):
        x = -8 + 16 * i / 25 + r.uniform(-.2, .2)
        ball(_mos(), par, (x, y + .85, h + 1.38 + .1 * r.random()), (.5, .4, .20 + .16 * r.random()))
    wa = K.pbr("f_wat", (.20, .40, .33), .10, coat=1., alpha=.40, emit=(.40, .62, .50), es=.10)
    n2, m2 = 70, 60
    U_, V2 = np.meshgrid(np.linspace(-1, 1, n2), np.linspace(0, 1, m2))
    CU = [K.mesh("wtr", np.zeros((n2 * m2, 3)), OK.grid(n2, m2), wa, par) for _ in range(2)]
    st = K.pbr("f_wst", (.62, .72, .60), .4, emit=(.6, .72, .60), es=.22)
    SR = [(K.tube("str", [(0, 0, 0)] * 6, .016, st, par, [.3, 1, 1.2, 1, .8, .2]), r.uniform(-.96, .96), r.random(), r.uniform(.8, 1.3), i % 2) for i in range(64)]
    fo = [(ball(st, par, (0, 0, -30), .1), r.uniform(-1, 1), r.random()) for _ in range(46)]
    PO_ = K.mesh("pol", np.zeros((60 * 14, 3)), OK.grid(60, 14), K.pbr("f_pol", (.040, .17, .125), .06, coat=1.), par)
    P2, P3 = np.meshgrid(np.linspace(-1, 1, 60), np.linspace(0, 1, 14))

    def f(t, op=0., k=1.):
        def xof(s, u_, v):
            c = w / 2
            sq = 1 - .72 * op
            mid = s * (.5 * c * sq + op * .62 * c)
            return x0 + mid + u_ * .5 * c * sq * (1 - .20 * op * np.sin(PI * np.clip(v, 0, 1)))
        for q, o in zip((-1, 1), CU):
            fold = (.05 + .09 * op) * np.sin(9 * U_ + 1.5 * q + 2.2 * t * (1 - op) - 7 * V2)
            A.put(o, np.stack([xof(q, U_, V2), y - .55 + fold - .25 * np.sin(PI * V2 * .5), h * (1 - V2) * 1.0], -1).reshape(-1, 3))
        for o, u_, p, s, j in SR:
            e = (.62 * s * t + p) % 1
            q = -1 if j else 1
            pts = []
            for i in range(6):
                v = min(1, max(0, e * 1.25 - .05 * i))
                pts.append((float(xof(q, u_, v)), y - .66 - .25 * math.sin(PI * v * .5), h * (1 - v)))
            A.pts(o, pts)
        for o, a, p in fo:
            e = (1.1 * t + p) % 1
            q = -1 if a < 0 else 1
            o.location = (float(xof(q, 2 * abs(a) - 1, 1.)), y - 1.0 - .35 * e, .04 + .34 * math.sin(PI * e))
            o.scale = (.03 + .07 * math.sin(PI * e),) * 3
        A.put(PO_, np.stack([x0 + (w * .75) * P2 * (1 - .25 * P3), y - .5 - 1.6 * P3, .03 + .015 * np.sin(9 * P2 + 6 * P3 - 5 * t)], -1).reshape(-1, 3))
    return f


def s_ring(S, T):
    """At the station the telephone rings under a bucket of water: Burghi lifts it out: water runs from the ear piece, then steam; he shakes out a small fish, listens, and his eyes grow."""
    P.air("stat52", 1.5)
    hb(K.pbr("f_pla", (.46, .33, .145), .9, bump=.4, bscale=20), None, (0, 7.8, 2.4), (9, .08, 2.8), bevel=0)
    hb(TILE(), None, (0, 7.75, .5), (9, .06, 1.0), bevel=0)
    hb(MUST(), None, (0, 7.68, 1.52), (9, .03, .035), bevel=.01)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 4, .05), bevel=0)
    for i in range(4):
        x = (-3.1, -2.2, 2.5, 3.4)[i]
        cyl(BRAS(), None, (x, 7.62, 2.05), .03, .16, (PI / 2, 0, 0), n=16)
        V.lathe("hlm", [(.32, 0), (.30, .02), (.20, .03), (.19, .12), (.12, .19), (0, .21)], RED(), None, n=50).location = (x, 7.45, 1.90)
        hb((OLIV(), LEATHER())[i % 2], None, (x, 7.55, 1.42), (.22, .07, .40), bevel=.05)
    hb(O.WOOD(1), None, (.55, 5.8, .70), (.75, .50, .05), bevel=.03)
    for q in (-1, 1):
        hb(O.WOOD(1), None, (.55 + q * .6, 5.8, .33), (.06, .40, .33), bevel=.02)
    E, wa = bucket(None, 1.35)
    E.location = (.62, 5.75, .76)
    HS = K.empty("hse", (0, 0, 0))
    rd = RED()
    K.tube("hse", [(-.17, 0, 0), (-.10, 0, .05), (0, 0, .065), (.10, 0, .05), (.17, 0, 0)], .035, rd, HS)
    for q in (-1, 1):
        cyl(rd, HS, (q * .17, 0, -.03), .065, .06, n=40, bevel=.015)
    CD = K.tube("crd", [(0, 0, 0)] * 26, .010, rd, None)
    DP = [(ball(K.pbr("f_drp", (.20, .42, .35), .08, coat=1.), None, (0, 0, -30), .02), i / 22, (i * .618) % 1) for i in range(22)]
    sm = K.pbr("f_stm", (.62, .54, .38), 1., bump=.5, bscale=3, sss=.2)
    SM = [(ball(sm, None, (0, 0, -30), .1), i / 10, (i * .618) % 1) for i in range(10)]
    FI = K.empty("fis", (0, 0, 0))
    ball(MUST(), FI, (0, 0, 0), (.10, .04, .055))
    K.mesh("fis", [(.08, 0, 0), (.17, 0, .06), (.17, 0, -.06)], [(0, 1, 2)], MUST(), FI, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .012
    ball(INK(), FI, (-.06, -.036, .015), .010)
    b = burghi()
    keylight(1.45, (0, 1.9, 1.8))

    def anim(t, lt, u):
        rg = (u < .22) * math.sin(48 * lt) * (1 if (lt * 1.6) % 1 < .6 else 0)
        E.rotation_euler = (0, .05 * rg, 0)
        E.location.x = .62 + .012 * rg
        up = ease(seg(u, .22, .34))
        ear = ease(seg(u, .56, .66))
        bx = lerp(-1.2, -.42, ease(seg(u, .04, .20)))
        shk = math.sin(30 * lt) * (.40 < u < .54)
        bu(T, t, lt, b, bx, 5.5, .30 - .25 * ear, z=.02 + .04 * abs(math.sin(9 * t)) * (.04 < u < .20), look=(.7, -.2) if u < .56 else (.0, .2), wide=1.25 + .55 * seg(u, .72, .80), brow=1.0 + .3 * ear, tilt=.05 * math.sin(3 * t) + .12 * ear, arms=(lerp(1.7, 2.15, up) + .15 * shk, 1.7 + .5 * ear), blink=lt - 2.0)
        p0 = Vector((.62, 5.75, 1.02))
        p1 = Vector((.30, 5.15, 1.50))
        p2 = Vector((bx + .44, 5.15, 1.22))
        hp = p0.lerp(p1, up).lerp(p2, ear) + Vector((0, 0, .06 * shk))
        HS.location = hp
        HS.rotation_euler = (0, lerp(lerp(0, .9, up), 1.45, ear), 0)
        A.pts(CD, [Vector((.62, 5.75, .95)).lerp(hp, i / 25) + Vector((.028 * math.cos(2.6 * i), .028 * math.sin(2.6 * i), -.25 * math.sin(PI * i / 25) * up)) for i in range(26)])
        on = .28 < u < .58
        for o, p, c in DP:
            e = (1.7 * t + p) % 1
            o.location = hp + Vector((.12 * (c - .5) + .10, 0, -.10 - 1.0 * e * e)) if on else (0, 0, -30)
            o.scale = (.012 + .014 * c, .012 + .014 * c, .022 + .02 * c)
        fa = seg(u, .47, .60)
        FI.location = (lerp(.38, .95, fa), 5.3, 1.38 + 1.3 * fa * (1 - fa) * 1.6 - .52 * fa) if fa > 0 else (0, 0, -30)
        FI.rotation_euler = (0, 7 * fa if fa < 1 else 0, .3 * math.sin(20 * t))
        for o, p, c in SM:
            e = (.7 * t + p) % 1
            o.location = hp + Vector((-.05 + .2 * (c - .5), 0, .16 + .6 * e)) if u > .60 else (0, 0, -30)
            o.scale = (.03 + .08 * math.sin(PI * e),) * 3
        dolly(ease(u), (.75, .55, 1.35), (-.35, .95, 1.45), (.15, 6, 1.12), (-.05, 6, 1.18), lerp(24, 27, u), (.05, -.05))
        return {}
    return anim


def s_taxi(S, T):
    """The little fire engine rolls through a street of high paper houses; steam comes out of a manhole; Ziad leans from the window with a map; Burghi points up: the houses never end; a big apple rolls across the road and the engine lets it pass."""
    P.air("dawn52", 1.6)
    hb(K.pbr("f_asp", (.090, .070, .045), .8, bump=.6, bscale=40), None, (0, 9, -.08), (12, 8, .06), bevel=0)
    for i in range(12):
        hb(MUST(), None, (-6.6 + 1.2 * i, 6.35, -.015), (.32, .05, .008), bevel=0)
    hb(K.pbr("f_kbs", (.34, .27, .16), .9), None, (0, 9.4, .04), (12, 1.6, .10), bevel=.03)
    r = random.Random(8)
    x = -7.5
    i = 0
    while x < 8:
        w = r.uniform(.75, 1.15)
        h = r.uniform(3.8, 8.5)
        c = ((.42, .22, .08), (.10, .24, .17), (.52, .36, .14), (.24, .12, .055), (.40, .30, .16))[i % 5]
        m = K.pbr("f_twr%d" % (i % 5), c, .85, bump=.4, bscale=10)
        hb(m, None, (x + w, 11 + .6 * (i % 2), h / 2), (w, .7, h / 2), bevel=.03)
        hb(m, None, (x + w, 11 + .6 * (i % 2), h + .25), (w * .62, .5, .30), bevel=.03)
        if i % 3 == 0:
            cyl(m, None, (x + w, 11 + .6 * (i % 2), h + 1.1), .05, 1.4, n=12)
        gl = glow("f_yw", (1, .62, .20), 1.4)
        dk = K.pbr("f_wdk", (.045, .055, .035), .2, coat=.6)
        for a in range(3):
            for z_ in np.arange(.9, h - .3, .55):
                hb(gl if r.random() < .35 else dk, None, (x + w + (a - 1) * w * .58, 10.28 + .6 * (i % 2), float(z_)), (.13, .02, .17), bevel=0)
        x += 2 * w + .08
        i += 1
    cyl(IRON(), None, (2.35, 5.4, -.01), .26, .02, n=50)
    sm = K.pbr("f_stm", (.62, .54, .38), 1., bump=.5, bscale=3, sss=.2)
    SM = [(ball(sm, None, (0, 0, -30), .1), i / 14, (i * .618) % 1) for i in range(14)]
    EN = Engine(1.12)
    z, b = B0.ziad(), burghi()
    z.scale = b.scale = (.80,) * 3
    MP = K.mesh("map", np.zeros((60, 3)), OK.grid(10, 6), K.pbr("f_mpp", (.66, .55, .30), .9), None)
    X1, V1 = np.meshgrid(np.linspace(-1, 1, 10), np.linspace(-1, 1, 6))
    AP = K.empty("app", (0, 0, 0))
    V.lathe("app", [(0, .06), (.10, .0), (.34, .06), (.52, .36), (.50, .66), (.30, .86), (.10, .84), (0, .76)], S0.TOM(), AP, n=90)
    for o in AP.children:
        o.location.z = -.44
    K.tube("aps", [(0, 0, .32), (.03, 0, .48), (.09, 0, .60)], .030, BARK(), AP)
    hb(OLIV(), AP, (.20, 0, .55), (.13, .015, .06), (0, -.4, 0), bevel=.03)
    keylight(1.4, (0, 1.9, 1.8))

    def anim(t, lt, u):
        a = ease(seg(u, .0, .40))
        c = ease(seg(u, .80, 1.0))
        X0 = lerp(-4.6, -.95, a) + 1.4 * c
        EN.put((X0, 6.35, .02), 0, t, -X0 / .20, 0, (0, 0), 1, .4 if 0 < a < 1 else .15, 0)
        M_ = EN.E.matrix_basis
        z.location = M_ @ Vector((.42, .02, .56))
        zi(T, t, z, (.36, -.40, 1.20, 0, .3), (-.24, -.42, 1.16, 0, .3), 1, yaw=.25 * math.sin(1.1 * t), pitch=.12 - .3 * seg(u, .55, .65), brows=1.0, blink=lt - 2.3)
        mp = z.matrix_basis @ Vector((.06, -.46, 1.22))
        A.put(MP, np.stack([mp.x + .30 * X1, mp.y - .05 * np.abs(np.sin(4 * X1)), mp.z + .17 * V1 + .01 * np.sin(8 * t + 3 * X1)], -1).reshape(-1, 3))
        b.location = M_ @ Vector((-.72, 0, .72))
        bu(T, t, lt, b, b.location.x, b.location.y, .2, z=b.location.z, look=(.2, .9), wide=1.4, brow=1.1, tilt=-.08, nod=-.12, arms=(1.8, 2.75 + .08 * math.sin(7 * t)), blink=lt - 3.0)
        q = seg(u, .34, .86)
        ax = lerp(5.0, -5.6, q)
        AP.location = (ax, 4.72, .46 + .05 * abs(math.sin(8 * q)))
        AP.rotation_euler = (0, -11 * q, 0)
        for o, p, c_ in SM:
            e = (.45 * t + p) % 1
            o.location = (2.35 + .35 * (c_ - .5) * (1 + 2 * e), 5.4, .05 + 1.9 * e)
            o.scale = (.07 + .22 * math.sin(PI * e * .9),) * 3
        dolly(ease(u), (-.95, .10, .75), (.55, .25, 1.05), (-.55, 6.4, 1.25), (.10, 6.4, 1.55), lerp(24, 22, u), (-.06, .06))
        return {}
    return anim


def s_dry(S, T):
    """The waterfall between rocks: something orange blinks behind the water; Burghi puts his head through: the water runs over his helmet like over an umbrella; inside a small flame sits quite dry and drinks tea; both are startled."""
    P.air("wood52", 1.7)
    WF = _falls(2.7, 8.2, 4.0, .45, 1.1, 1)
    dunes(-.03, 121, (1.0, 8.4), (-10, 10), .05, _mos())
    BZ = Blaze(.62, bags=False)
    CP = K.empty("cup", (0, 0, 0))
    V.lathe("cup", [(0, 0), (.05, 0), (.075, .05), (.08, .11), (.07, .11), (.065, .05), (0, .02)], IVOR(), CP, n=40)
    K.tube("cup", [(.075, 0, .09), (.12, 0, .07), (.075, 0, .03)], .010, IVOR(), CP)
    LI = K.light("POINT", (.45, 8.0, .8), 40, (1, .5, .15), .3)
    b = burghi()
    UM = [K.tube("umb", [(0, 0, 0)] * 5, .022, K.pbr("f_wst", (.62, .72, .60), .4, emit=(.6, .72, .60), es=.22), None, [1.2, 1, .8, .6, .3]) for _ in range(12)]
    keylight(1.45, (0, 1.9, 1.9))

    def anim(t, lt, u):
        k = ease(seg(u, .20, .38))
        WF(t, .30 * k)
        LI.data.energy = 40 * (1 + .15 * math.sin(12 * t))
        st = seg(u, .50, .54)
        th = math.sin(8 * t)
        BZ.put((.62, 8.75, .12 + .16 * math.sin(PI * seg(u, .50, .58))), t, 1, (-.7 * st, .1), 1.0 + .7 * st, lt - 1.4 if st <= 0 else 9, .4 + .6 * st, .15 + .6 * st, .15 * (1 - st), 0, ((.42, -.32, .55), (-.40, -.24, .50 + .35 * st)), 1, .05 * th * st, mood=.4)
        CP.location = (.62 + .27, 8.75 - .24, .12 + .36 + .16 * math.sin(PI * seg(u, .50, .58)))
        CP.rotation_euler = (0, .5 * st * math.sin(26 * t) * (u < .66), 0)
        x, y = lerp(-1.75, -.50, k), lerp(5.6, 7.05, k)
        bu(T, t, lt, b, x, y, .55 + .25 * k, z=.05 + .04 * abs(math.sin(8 * t)) * (0 < k < 1), look=(.7, .0), wide=1.3 + .5 * st, brow=1.0 + .2 * st, tilt=.05 * math.sin(3 * t), nod=.10 * k, arms=(1.9 + .5 * st, 1.7 + .5 * st), blink=lt - 2.6)
        for i, o in enumerate(UM):
            a = 2 * PI * i / 12 + .1 * math.sin(3 * t)
            e = seg(k, .75, 1)
            hx, hy, hz = x + .06, y - .02, 1.62
            A.pts(o, [(hx + (.05 + .13 * j) * math.cos(a), hy + (.05 + .12 * j) * math.sin(a), hz + .06 - .075 * j * j * (1 + .10 * math.sin(14 * t + i))) for j in range(5)] if e > 0 else [(0, 0, -30 - .1 * j) for j in range(5)])
        dolly(ease(u), (-.85, .75, 1.35), (.35, 2.05, 1.35), (-.35, 7, 1.15), (.10, 8, 1.02), lerp(23, 25, u), (-.05, .05))
        return {}
    return anim


def s_stage(S, T):
    """Ziad pulls a cord: the waterfall opens like a theatre curtain; on the stone stage stands the small flame in a spotlight and bows; frogs on the moss clap; the curtain falls and washes the first row."""
    P.air("wood52", 1.6)
    WF = _falls(3.6, 8.4, 4.1, .35, 1.45, 2)
    dunes(-.03, 122, (1.0, 8.6), (-10, 10), .05, _mos())
    BZ = Blaze(.78, bags=False)
    hb(STONE9(), None, (.35, 8.6, .10), (1.25, .55, .12), bevel=.06)
    LI = K.light("SPOT", (.35, 5.6, 3.8), 900, (1, .78, .44), .15, (.35, 8.6, .7), None, 26, .4)
    z = B0.ziad()
    CR = K.tube("crd", [(0, 0, 0)] * 6, .018, MUST(), None)
    TS = ball(MUST(), None, (0, 0, 0), (.05, .05, .09))
    gm = K.pbr("f_frg2", (.15, .30, .055), .25, coat=.8, sss=.2)
    FG = []
    for i in range(5):
        E = K.empty("frg", (0, 0, 0))
        ball(gm, E, (0, 0, .13), (.17, .14, .13))
        ball(gm, E, (0, -.05, .24), (.13, .11, .08))
        ey = Eyes(E, (0, -.07, .31), .60, .080)
        for q in (-1, 1):
            ball(gm, E, (q * .15, .02, .05), (.06, .12, .05), (0, 0, q * .4))
        K.tube("frg", [(-.07, -.155, .225), (0, -.165, .205), (.07, -.155, .225)], .006, INK(), E)
        FG.append((E, ey, [K.tube("fra", [(0, 0, 0)] * 3, .024, gm, E, [1.1, 1, 1.4]) for _ in range(2)]))
    keylight(1.3, (0, 1.9, 1.9))

    def anim(t, lt, u):
        op = ease(seg(u, .10, .30)) * (1 - ease(seg(u, .86, .96)))
        WF(t, op)
        LI.data.energy = 900 * op
        bo = math.sin(PI * seg(u, .40, .60))
        BZ.put((.35, 8.45, .20 + .05 * abs(math.sin(6 * t)) * (bo <= 0)), t, 1 - .12 * bo, (.5 * math.sin(1.3 * t) * (bo <= 0), -.5 * bo), 1.15, lt - 3.2, .5, .1, .25 * bo, 0, ((.50 - .3 * bo, -.34, .55 - .15 * bo), (-.56 - .1 * bo, -.1 + .2 * bo, .60 + .3 * bo)), 1 + .12 * bo, .35 * bo, mood=.9)
        z.location = (-2.25, 6.2, .02)
        pl = ease(seg(u, .06, .22)) - ease(seg(u, .82, .92))
        h1 = Vector((.40, -.34, 1.62 - .42 * pl))
        zi(T, t, z, (h1.x, h1.y, h1.z, -.3, .4), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45, pitch=-.02, lean=.02, brows=1.0, blink=lt - 2.4)
        w = Vector(z.location) + h1
        A.pts(CR, [Vector((w.x + .1 * (1 - i / 5) ** 2, w.y + 1.6 * (1 - i / 5), lerp(4.4, w.z - .05, i / 5))) for i in range(6)])
        TS.location = w + Vector((0, 0, -.16))
        spl = seg(u, .92, 1.0)
        for i, (E, ey, AR) in enumerate(FG):
            x = -.95 + .62 * i
            E.location, E.scale = (x, 5.25 + .12 * (i % 2), .03 + .05 * abs(math.sin(9 * t + i)) * (.32 < u < .9)), (1.15,) * 3
            E.rotation_euler = (0, 0, .12 * (i - 2))
            ey.put((.0, .6 - .6 * spl), 1.1 + .4 * spl, lt - 1.3 - .5 * i, .3)
            c = .5 + .5 * math.sin(16 * t + 2 * i) if .32 < u < .9 else 1
            for q, o in zip((-1, 1), AR):
                A.pts(o, [(q * .13, -.10, .14), (q * .19, -.18, .20), (q * (.03 + .13 * c), -.25, .30)])
        dolly(ease(u), (.75, .45, 1.45), (-.25, .95, 1.35), (.05, 7, 1.35), (.10, 7.5, 1.15), lerp(23, 25, u), (.05, -.05))
        return {}
    return anim


def s_waiter(S, T):
    """The flame sits at a tiny table with a napkin round the neck and beats with the spoon: from a crack in the rock behind comes a hand of green gas with a silver tray; under the lid: more gas; the flame sucks it in like spaghetti and grows."""
    P.air("film52", 1.45)
    rk = K.pbr("f_shl", (.17, .135, .070), .85, bump=1.1, bscale=7, col2=(.09, .085, .045), cscale=1.4)
    n, m = 130, 70
    X, V_ = np.meshgrid(np.linspace(-8, 8, n), np.linspace(0, 1, m))
    Z0 = 5 * V_
    ck = np.exp(-((X - 1.35 - .12 * np.sin(5 * Z0)) / (.10 + .04 * np.sin(3 * Z0))) ** 2) * (Z0 < 2.6)
    K.mesh("shl", np.stack([X, 8.0 + .06 * (np.floor(Z0 * 6 + .4 * np.sin(1.3 * X)) % 3) + 1.2 * ck, Z0 - .05], -1).reshape(-1, 3), OK.grid(n, m), rk, None)
    dunes(-.03, 123, (1.0, 8.2), (-10, 10), .04, STONE9())
    BZ = Blaze(1.0, bags=False)
    cyl(O.WOOD(1), None, (-.15, 5.5, .50), .56, .05, n=70, bevel=.015)
    cyl(O.WOOD(1), None, (-.15, 5.5, .25), .06, .50, n=24)
    NP = K.mesh("nap", np.zeros((24, 3)), OK.grid(6, 4), IVOR(), None)
    NP.modifiers.new("s", "SOLIDIFY").thickness = .02
    X1, V1 = np.meshgrid(np.linspace(-1, 1, 6), np.linspace(0, 1, 4))
    SPN = K.empty("spn", (0, 0, 0))
    cyl(STEEL(), SPN, (0, 0, .0), .014, .28, n=12)
    ball(STEEL(), SPN, (0, 0, .18), (.05, .02, .065))
    ga = K.pbr("f_gas", (.24, .40, .070), .5, sss=.4, coat=.4, emit=(.30, .5, .06), es=.10)
    AR = K.tube("gar", [(0, 0, 0)] * 8, .10, ga, None, [1.3, 1.1, 1, .9, .85, .8, .9, 1])
    HD = [ball(ga, None, (0, 0, -30), .07) for _ in range(5)]
    TR_ = K.empty("tra", (0, 0, 0))
    V.lathe("tra", [(0, 0), (.36, 0), (.42, .03), (.41, .04), (.35, .015), (0, .015)], STEEL(), TR_, n=70)
    LD = K.empty("lid", (0, 0, 0))
    V.lathe("lid", [(.33, 0), (.32, .05), (.26, .20), (.14, .30), (0, .33)], STEEL(), LD, n=70)
    ball(BRAS(), LD, (0, 0, .36), .035)
    SG = [K.tube("spg", [(0, 0, 0)] * 9, .022, ga, None) for _ in range(7)]
    LI = K.light("POINT", (-1.2, 5.4, 1.2), 90, (1, .5, .15), .3)
    keylight(1.4, (0, 1.9, 1.8))

    def anim(t, lt, u):
        LI.data.energy = 90 * (1 + .15 * math.sin(12 * t))
        se = ease(seg(u, .14, .38))
        op = ease(seg(u, .42, .52))
        su = seg(u, .55, .84)
        gr = ease(seg(u, .60, .88))
        be = math.sin(11 * t) * (u < .40)
        k = 1 + .30 * gr
        bx, by = -1.25, 6.15
        BZ.put((bx, by, .02), t, k, (.8, -.1 - .2 * op), 1.1 + .4 * op, lt - 1.8, .5, (.15 + .5 * max(0, be)) if u < .40 else .75 * (0 < su < 1), .15 if u < .9 else .55, 0, ((.50, -.40, .62 + .10 * be), (-.50, -.30, .50 + .08 * be)), 1 + .10 * gr * math.sin(PI * su), 0, mood=.6)
        SPN.location, SPN.rotation_euler = (bx + .56 * k, by - .42 * k, (.68 + .10 * be) * k), (0, .5, 0)
        A.put(NP, np.stack([bx + .24 * X1 * (1 - .55 * V1) * k, by - .455 * k - .02 * np.sin(3 * X1), (.44 - .24 * V1) * k], -1).reshape(-1, 3))
        ho = Vector((1.35, 8.0, .95)).lerp(Vector((.42, 5.7, .92)), se) + Vector((0, 0, .03 * math.sin(4 * t)))
        s0 = Vector((1.38, 8.6, 1.0))
        A.pts(AR, [s0.lerp(ho, i / 7) + Vector((.12 * math.sin(.9 * i + 2 * t), 0, .22 * math.sin(PI * i / 7))) for i in range(8)])
        for i, o in enumerate(HD):
            o.location = ho + Vector((-.16 + .08 * i, -.06, .02 + .03 * math.sin(i)))
            o.scale = (.045, .06, .045)
        tr = ho + Vector((-.20, -.10, .075))
        TR_.location = tr
        LD.location = tr + Vector((.55 * op, 0, .03 + .75 * op))
        LD.rotation_euler = (0, .8 * op, 0)
        mth = Vector((bx + .02, by - .46 * k, .46 * k))
        for i, o in enumerate(SG):
            a = 2 * PI * i / 7
            if su <= 0:
                pts = [tr + Vector((.17 * math.cos(a + .75 * j), .11 * math.sin(a + .75 * j), .05 + .02 * j + .03 * math.sin(4 * t + i))) for j in range(9)]
            elif su < 1:
                q0 = ease(min(1, su * 2.2 - .1 * i))
                tl = tr.lerp(mth, seg(su, .45 + .05 * i, .75 + .035 * i))
                pts = [mth.lerp(tl, j / 8) + Vector((.03 * math.sin(2 * j + 12 * t + i), 0, .16 * math.sin(PI * j / 8) + .04 * math.cos(2 * j + 9 * t + i))) for j in range(9)]
                base = [tr + Vector((.17 * math.cos(a + .75 * j), .11 * math.sin(a + .75 * j), .05 + .02 * j)) for j in range(9)]
                pts = [b_.lerp(p_, min(1, max(0, q0))) for p_, b_ in zip(pts, base)]
            else:
                pts = [(0, 0, -30 - .01 * j) for j in range(9)]
            A.pts(o, pts)
        dolly(ease(u), (.55, .45, 1.25), (-.55, .75, 1.35), (.05, 6, .95), (-.45, 6, 1.0), lerp(25, 26, u), (.05, -.05))
        return {}
    return anim


def s_cracks(S, T):
    """The rock cut open: thin layers like a mille-feuille; from below bubbles with little hats climb through a labyrinth of cracks, one is stuck and pushed by the others; pop: at the top, behind the water, the flame eats them one by one."""
    P.air("film52", 1.2)
    r = random.Random(9)
    CO_ = ((.24, .17, .075), (.15, .12, .055), (.33, .22, .085), (.11, .095, .050))
    NL = 13
    for i in range(NL):
        z0 = -.10 + .27 * i
        X = np.linspace(-6.5, 6.5, 90)
        up = z0 + .27 + .05 * np.sin(1.1 * X + .5 * i) + .02 * np.sin(5 * X + i)
        dn = z0 + .05 * np.sin(1.1 * X + .5 * (i - 1)) + .02 * np.sin(5 * X + i - 1)
        yy = 7.0 + .05 * (i % 3)
        VV = [(x, yy, d) for x, d in zip(X, dn)] + [(x, yy, u_) for x, u_ in zip(X, up)] + [(x, yy + 1, u_) for x, u_ in zip(X, up)]
        K.mesh("lyr", VV, OK.grid(90, 3), K.pbr("f_ly%d" % (i % 4), CO_[i % 4], .9, bump=.8, bscale=12), None)
    WAY = [Vector(p) for p in ((-2.6, 0, -.2), (-2.3, 0, .35), (-1.3, 0, .45), (-1.05, 0, .95), (-1.75, 0, 1.25), (-1.45, 0, 1.70), (-.30, 0, 1.62), (.15, 0, 2.05), (-.10, 0, 2.45), (.65, 0, 2.62), (1.05, 0, 3.05))]
    dk = K.pbr("f_crk", (.030, .022, .010), 1.)
    K.tube("crk", [(p.x, 6.97, p.z) for p in WAY], .17, dk, None, [1, .9, 1, .8, 1, .9, 1, .62, .9, 1, 1.1]).scale = (1, 1, 1)
    for a, b_ in (((-1.05, .95), (-.2, .75)), ((-1.45, 1.70), (-2.4, 1.95)), ((.65, 2.62), (1.6, 2.35))):
        K.tube("crk", [(a[0], 6.97, a[1]), ((a[0] + b_[0]) / 2, 6.97, (a[1] + b_[1]) / 2 + .08), (b_[0], 6.97, b_[1])], .10, dk, None, [1, .7, .2])
    SEG = np.cumsum([0] + [(WAY[i + 1] - WAY[i]).length for i in range(len(WAY) - 1)])

    def at(d):
        d = min(max(0, d), float(SEG[-1]) - 1e-4)
        i = int(np.searchsorted(SEG, d, "right") - 1)
        return WAY[i].lerp(WAY[i + 1], (d - SEG[i]) / (SEG[i + 1] - SEG[i]))
    ga = K.pbr("f_gas", (.24, .40, .070), .5, sss=.4, coat=.4, emit=(.30, .5, .06), es=.10)
    BU = []
    for i in range(12):
        E = K.empty("gbu", (0, 0, 0))
        ball(ga, E, (0, 0, 0), .125)
        ey = Eyes(E, (0, -.11, .03), .50, .075)
        if i % 2 == 0:
            V.lathe("ght", [(.095, 0), (.09, .012), (.055, .014), (.052, .07), (0, .075)], (LEATHER(), S0.TOM(), PETR())[i // 2 % 3], E, n=30).location = (0, 0, .105)
        BU.append((E, ey))
    BZ = Blaze(.70, bags=False)
    hb(_mos(), None, (1.35, 7.2, 3.44), (1.0, .5, .05), bevel=.03)
    LI = K.light("POINT", (1.2, 6.2, 3.7), 50, (1, .5, .15), .3)
    keylight(1.7, (0, 1.9, 2.3))

    def anim(t, lt, u):
        LI.data.energy = 50 * (1 + .15 * math.sin(12 * t))
        D_ = lerp(2.2, 10.5, u)
        jam = float(SEG[7])                                      # the narrow place
        ch = 0
        for i, (E, ey) in enumerate(BU):
            d = D_ - .46 * i
            if i == 4:
                d = min(d, jam) if u < .60 else d
            elif i > 4 and u < .60:
                d = min(d, jam - .24 * (i - 4))
            p = at(d) if d > 0 else Vector((0, 0, -30))
            en = float(SEG[-1])
            if d >= en - .02:
                q = seg(d - en, 0, .45)
                p = WAY[-1].lerp(Vector((1.28, 0, 3.95)), q)
                if q >= 1:
                    p = Vector((0, 0, -30))
                else:
                    ch = max(ch, q)
            sq = 1 + .25 * math.sin(14 * t) * (i == 4 and .30 < u < .60)
            E.location = (p.x + .02 * math.sin(5 * t + i), 6.80, p.z)
            E.scale = (1 / sq, 1, sq)
            E.rotation_euler = (0, .15 * math.sin(3 * t + i), 0)
            ey.put((.5, .3), 1 + .5 * (i == 4 and .3 < u < .6), lt - .9 - .37 * i, .4)
        BZ.put((1.32, 7.0, 3.50), t, 1, (-.5, -.7), 1.2, lt - 1.6, .4, .1 + .8 * ch, .1, 0, ((.45, -.2, .6), (-.40, -.36, .45)), 1, 0, mood=.8)
        dolly(ease(u), (-1.35, 1.6, 1.0), (.55, 2.0, 2.75), (-1.15, 7, 1.0), (.35, 7, 2.85), lerp(26, 24, u), (-.06, .05))
        return {}
    return anim


def s_blow(S, T):
    """Burghi fills his cheeks, or the ball that is his head: bigger, bigger; the flame lays its hands on its ears; he blows: the flame lies flat like a flag in a storm, only a red dot on the wick is left; silence; the dot opens one eye."""
    P.air("wood52", 1.55)
    WF = _falls(2.6, 9.6, 4.6, .9, 1.2, 4)
    dunes(-.03, 124, (1.0, 9.8), (-10, 10), .05, _mos())
    hb(STONE9(), None, (.95, 6.0, .22), (.55, .42, .24), bevel=.10)
    BZ = Blaze(.92, bags=False)
    DO = K.empty("dot", (0, 0, 0))
    ball(FM(0), DO, (0, 0, .09), (.085, .08, .095))
    de = Eyes(DO, (0, -.08, .11), .40, .075)
    b = burghi()
    WD_ = [K.tube("wnd", [(0, 0, 0)] * 8, .012, K.pbr("f_wnd", (.70, .66, .48), .8, emit=(.7, .66, .5), es=.25, alpha=.75), None, [.2, .8, 1, 1, 1, 1, .8, .2]) for _ in range(9)]
    sm = K.pbr("f_stm", (.62, .54, .38), 1., bump=.5, bscale=3, sss=.2)
    SM = [(ball(sm, None, (0, 0, -30), .1), i / 8, (i * .618) % 1) for i in range(8)]
    LI = K.light("POINT", (.9, 5.4, 1.2), 90, (1, .5, .15), .3)
    keylight(1.45, (0, 1.9, 1.8))

    def anim(t, lt, u):
        WF(t, 0)
        inh = ease(seg(u, .06, .36))
        blw = seg(u, .40, .66)
        on = 0 < blw < 1
        pw = math.sin(PI * min(1, blw * 1.15)) if on else 0
        out = seg(u, .58, .64)
        LI.data.energy = 90 * (1 - out) * (1 + .15 * math.sin(12 * t)) + 4
        BZ.put((.95, 5.95, .44), t, max(.02, 1 - .97 * out), (-.8, 0), 1.2 + .4 * inh, 9, 1.0, .2, .1 + .25 * inh, 0, ((.36, -.30, .84 + .04 * math.sin(20 * t)), (-.36, -.30, .84 + .04 * math.sin(20 * t))), 1 - .25 * pw, .9 * pw, mood=-.8, gust=.9 * pw)
        DO.location = (.95, 5.95, .44) if out > .8 else (0, 0, -30)
        op = seg(u, .82, .86)
        de.put((-.6 * op, 0), 1.2 * op + .05, .05 if op <= 0 else 9, .2)
        g = 1 + .55 * inh * (1 - ease(blw))
        b.scale = (g, g, .5 + .5 * g)
        bu(T, t, lt, b, -.95 - .12 * inh + .15 * pw, 5.6, .75, z=.02, look=(.7, .1), wide=(1.2 - .7 * inh) if u < .66 else 1.3, brow=1.0 - .8 * inh * (u < .66), tilt=-.10 * inh + .22 * pw, arms=(1.7 + .3 * inh, 1.7 + .3 * inh), blink=9 if u < .7 else lt - 4.0)
        mo = Vector((-.42, 5.25, 1.16))
        for i, o in enumerate(WD_):
            e = (2.3 * t + i / 9) % 1
            a = 2 * PI * i / 9
            if on:
                A.pts(o, [mo + Vector((.25 + 2.2 * min(1, e + .045 * j), .03 * math.cos(a) * (1 + 6 * e), (.05 + .34 * e) * math.sin(a) - .25 * e + .03 * math.sin(9 * e + j))) for j in range(8)])
            else:
                A.pts(o, [(0, 0, -30 - .01 * j) for j in range(8)])
        for o, p, c in SM:
            e = seg(u, .64 + .10 * p, .80 + .14 * p)
            o.location = (.95 + .12 * math.sin(6 * e + 5 * c), 5.95, .62 + 1.2 * e) if 0 < e < 1 else (0, 0, -30)
            o.scale = (.03 + .09 * math.sin(PI * e),) * 3
        dolly(ease(u), (-.65, .55, 1.25), (.45, 1.25, 1.15), (-.10, 6, 1.0), (.30, 6, .86), lerp(24, 27, u), (-.05, .05))
        return {}
    return anim


def s_queue(S, T):
    """A path in the wood: a queue of hikers with rucksacks, each with a match as long as a walking stick; the first lights the flame: applause; it goes out; next please! Ziad with a ticket machine tears off numbers; the lit flame stretches like in the morning."""
    P.air("wood52", 1.8)
    WF = _falls(2.4, 9.8, 4.6, 1.75, 1.15, 5)
    dunes(-.03, 125, (1.0, 10), (-10, 10), .06, _mos())
    r = random.Random(12)
    for i in range(9):
        x, y = (-6.6 + 1.05 * i) if i < 6 else 4.4 + 1.1 * (i - 6), 9.0 + 1.2 * r.random()
        K.tube("trk", [(x, y, -.1), (x + .1, y, 2.4), (x, y, 5.4)], .20, BARK(), None, [1.4, 1, .8])
    hb(STONE9(), None, (1.75, 6.4, .20), (.55, .42, .22), bevel=.10)
    BZ = Blaze(.80, bags=False)
    LI = K.light("POINT", (1.7, 5.7, 1.0), 80, (1, .5, .15), .3)
    KD = ("lady", "expert1", "mason", "clerk2")
    FO = [folk(k_, (0, 0, 0), 0, .86) for k_ in KD]
    BP, MT, MF = [], [], []
    for i, f in enumerate(FO):
        E = K.empty("rsk", (0, .30, .62), f.B)
        c = (S0.TOM(), MUST(), PETR(), OLIV())[i]
        hb(c, E, (0, 0, 0), (.21, .13, .25), bevel=.08)
        cyl(CREAM(), E, (0, 0, .33), .08, .46, (0, PI / 2, 0), n=30, bevel=.03)
        for q in (-1, 1):
            K.tube("rst", [(q * .13, -.10, .18), (q * .15, -.36, .16), (q * .15, -.52, -.05), (q * .16, -.42, -.18)], .022, c, E)
        M1 = K.empty("mch", (0, 0, 0))
        cyl(O.WOOD(2), M1, (0, 0, .30), .018, .95, n=12)
        ball(S0.TOM(), M1, (0, 0, .80), (.042, .042, .06))
        MT.append(M1)
        MF.append(Flames([(0, 0, 0, .20)], 60 + i))
        BP.append(E)
    keylight(1.45, (0, 1.9, 1.8))

    def anim(t, lt, u):
        WF(t, 0)
        c1, c2 = seg(u, .20, .28), seg(u, .72, .80)
        off = seg(u, .44, .50)
        k = max(.0, ease(c1) * (1 - ease(off)) + ease(c2))
        st = math.sin(PI * seg(u, .28, .42)) + math.sin(PI * seg(u, .82, .98))
        BZ.put((1.75, 6.35, .40), t, max(.02, k), (-.7, 0), 1.1, .05 if 0 < st < .6 else 9, .6, .1, .25, .75 * st, ((.50, -.12, .62 + .40 * st), (-.50, -.12, .62 + .40 * st)), 1, .08 * math.sin(3 * t), mood=.7)
        LI.data.energy = 80 * k * (1 + .15 * math.sin(12 * t))
        mv = ease(seg(u, .50, .64))
        for i, f in enumerate(FO):
            x = .72 - 1.02 * i + 1.02 * mv
            y = 6.0
            if i == 0 and mv > 0:                                   # the first one goes, very proud
                x, y = lerp(.72, 3.9, mv), 6.0 - 1.0 * math.sin(PI * min(1, mv * 1.2))
            f.R.location, f.R.rotation_euler = (x, y, .02 + .05 * abs(math.sin(9 * t + i)) * (0 < mv < 1)), (0, 0, .45)
            act_ = (i == 0 and u < .44) or (i == 1 and u > .60)
            rch = (ease(seg(u, .06, .18)) * (1 - ease(seg(u, .30, .40)))) if i == 0 else (ease(seg(u, .64, .72)) * (1 - ease(seg(u, .82, .92))) if i == 1 else 0)
            clap = .06 * math.sin(20 * t + i) * (not act_) * ((.28 < u < .42) or u > .82)
            h = Vector((.38, -.30, .80 + .18 * rch + clap))
            f.pose(t, look=(.6, 0), wide=1.0, brow=.7, yaw=.10, blink=lt - 1.1 - .6 * i, talk=.6 * (.28 < u < .4) * abs(math.sin(8 * t + i)), a=tuple(h), b=(-.34, -.26, .66 + clap))
            M_ = Matrix.Translation(f.R.location) @ Matrix.Rotation(.45, 4, "Z") @ Matrix.Scale(.86, 4)
            MT[i].location = M_ @ h
            MT[i].rotation_euler = (0, 1.05 * rch, .0)
            tip = Vector(MT[i].location) + Vector((.86 * math.sin(1.05 * rch), 0, .86 * math.cos(1.05 * rch)))
            MF[i].put(t, 1 if (i == 0 and u < .40) or (i == 1 and .56 < u) else 0, 0, tuple(tip))
        dolly(ease(u), (-.95, .45, 1.55), (.65, .75, 1.35), (-.55, 6, 1.02), (.55, 6, 1.0), lerp(22, 25, u), (-.05, .06))
        return {}
    return anim


def s_spa(S, T):
    """The flame behind the water in a deck chair: cucumber on the eyes, a parasol of a leaf, a toe in the pool; two bubbles of gas fan it; it snaps its fingers; Burghi in a waiter's apron brings a cocktail, turns to us and rolls his eyes."""
    P.air("wood52", 1.65)
    WF = _falls(3.4, 9.0, 4.4, .55, 1.5, 6)
    dunes(-.03, 126, (1.0, 9.2), (-10, 10), .05, _mos())
    BZ = Blaze(.95, bags=False)
    CH = K.empty("dck", (.85, 6.3, .02))
    for q in (-1, 1):
        K.tube("dck", [(-.62, q * .26, .02), (.50, q * .26, .95)], .030, O.WOOD(2), CH)
        K.tube("dck", [(.62, q * .26, .02), (-.70, q * .26, .50)], .030, O.WOOD(2), CH)
    for i in range(5):
        V2 = -1 + .4 * i + .2 * (np.linspace(-1, 1, 3)[:, None] * np.ones((1, 20)))
        X2 = np.linspace(0, 1, 20)[None, :] * np.ones((3, 1))
        K.mesh("dcl", np.stack([-.68 + 1.18 * X2, .24 * V2, .50 + .45 * X2 - .26 * np.sin(PI * X2) ** .8], -1).reshape(-1, 3), OK.grid(20, 3), (MUST(), IVOR())[i % 2], CH)
    CU = [cyl(K.pbr("f_cuc", (.44, .56, .20), .4, coat=.5), None, (0, 0, 0), .115, .03, n=50, bevel=.008) for _ in range(2)]
    CR = [ring(OLIV(), None, (0, 0, 0), .115, .014) for _ in range(2)]
    PS = K.empty("prs", (1.85, 6.6, .02))
    cyl(BARK(), PS, (0, 0, 1.05), .030, 2.1, n=16)
    V.lathe("prs", [(1.0, 1.70), (.72, 1.94), (.36, 2.10), (0, 2.16)], OLIV(), PS, n=9)
    ga = K.pbr("f_gas", (.24, .40, .070), .5, sss=.4, coat=.4, emit=(.30, .5, .06), es=.10)
    GB = []
    for i in range(2):
        E = K.empty("gbu", (0, 0, 0))
        ball(ga, E, (0, 0, 0), .20)
        ey = Eyes(E, (0, -.18, .04), .70, .080)
        F_ = K.empty("fan", (0, 0, 0))
        K.mesh("fan", [(0, 0, 0)] + [(.13 * math.sin(a) * (1.6 if j % 2 else 1.8), 0, .20 + .30 * math.cos(a)) for j, a in enumerate(np.linspace(-1.5, 1.5, 14))], [(0, j, j + 1) for j in range(1, 14)], OLIV(), F_).modifiers.new("s", "SOLIDIFY").thickness = .015
        cyl(BARK(), F_, (0, 0, -.10), .015, .30, n=10)
        GB.append((E, ey, F_))
    b = burghi()
    AP = K.mesh("apr", np.zeros((80, 3)), OK.grid(10, 8), IVOR(), None)
    TR_ = K.empty("tra", (0, 0, 0))
    cyl(STEEL(), TR_, (0, 0, 0), .24, .02, n=60, bevel=.006)
    V.lathe("gls", [(0, .02), (.08, .02), (.015, .04), (.015, .16), (.10, .32), (.095, .32), (.0, .17)], GLASS(), TR_, n=50)
    V.lathe("cok", [(0, .175), (.085, .29), (0, .29)], ga, TR_, n=50)
    K.tube("stw", [(.02, 0, .2), (.07, 0, .42), (.13, 0, .46)], .008, S0.TOM(), TR_)
    ball(S0.TOM(), TR_, (-.09, -.01, .33), .035)
    LI = K.light("POINT", (.8, 5.5, 1.2), 80, (1, .5, .15), .3)
    X3, V3 = np.meshgrid(np.linspace(-1, 1, 10), np.linspace(0, 1, 8))
    keylight(1.45, (0, 1.9, 1.8))

    def anim(t, lt, u):
        WF(t, 0)
        LI.data.energy = 80 * (1 + .15 * math.sin(12 * t))
        sn = math.sin(PI * seg(u, .14, .20)) + math.sin(PI * seg(u, .22, .28))
        bl = .03 * math.sin(2 * t)
        BZ.put((.80, 6.2, .42 + bl), t, .92, (0, 0), 1, 9, .4, .15 + .3 * (u > .8), .2, 0, ((.52, -.20, .80 + .04 * math.sin(2 * t)), (-.60, -.26, .62 + .28 * sn)), 1, .30, mood=.9)
        M_ = BZ.E.matrix_basis
        for q, o, c in zip((-1, 1), CU, CR):
            p = Vector(BZ.F.location) + Vector((q * .165, -.20, .02))
            o.location = c.location = M_ @ p
            o.rotation_euler = c.rotation_euler = (PI / 2, .30, 0)
        for i, (E, ey, F_) in enumerate(GB):
            x = 1.62 + .62 * i
            E.location = (x, 5.95 - .3 * i, .92 + .05 * math.sin(3 * t + i))
            ey.put((-.7, 0), 1, lt - 1.5 - i, -.2)
            F_.location = (x - .26, 5.75 - .3 * i, 1.10)
            F_.rotation_euler = (0, -.55 + .45 * math.sin(5 * t + 1.2 * i), 0)
        k = ease(seg(u, .26, .52))
        lk = seg(u, .64, .70)
        x = lerp(-3.6, -1.05, k)
        ro = 2 * PI * seg(u, .72, .94)
        bu(T, t, lt, b, x, 5.6, .55 * (1 - lk) + .05, z=.02 + .03 * abs(math.sin(8 * t)) * (0 < k < 1), look=(.7, 0) if lk <= 0 else (.85 * math.sin(ro), .85 * math.cos(ro) if ro > 0 else 0), wide=1.25, brow=.9 - .9 * lk, tilt=.04 * math.sin(3 * t) - .06 * lk, arms=(2.25, 1.65), blink=lt - 2.2)
        w = Vector((x + .60, 5.28, 1.26))
        TR_.location, TR_.rotation_euler = w, (0, .04 * math.sin(4 * t), 0)
        A.put(AP, np.stack([x + .06 + .25 * X3 * (1 + .15 * V3), 5.215 + .10 * X3 ** 2 - .02 * V3, .86 - .52 * V3], -1).reshape(-1, 3))
        dolly(ease(u), (.75, .55, 1.35), (-.35, .85, 1.45), (.45, 6, 1.10), (-.05, 6, 1.12), lerp(24, 25, u), (.05, -.05))
        return {}
    return anim
