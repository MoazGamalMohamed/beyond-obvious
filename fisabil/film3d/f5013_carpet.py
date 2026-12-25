"""FILM 50, scene 13: the biggest carpet in the world.

Lines: 0 Z in the same year... a carpet appeared, four hundred and eighty kilometres long! | 1 B this is not a carpet! this is a country! | 2 Z and from afar... it looks like an island of sand! | 3 B and the waves break on its edge! | 4 Z and a carpet like it passed close to the very place of your island! | 5 B we caught it! it is the one that fooled them! | 6 Z perhaps! for nobody knows what the sailors saw that day! | 7 B but it is the best idea we have? | 8 Z yes... it is the best idea so far!"""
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
    from atlas import CHRT, PAP, PUM, SND, WAT, Chair, Chart, Crab, Hull, Land, Raft, Sea, Whale, deed, isle, mapsky, owner, palm, pum, rose, seller, swell, town, ziad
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
SOURCES = [(0, 0, "Wikipedia"), (4, 4, "Wikipedia"), (6, 6, "Eos"), (8, 8, "Eos")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_long)), dict(t0=w(1) - .3, f=live(s_state)), dict(t0=w(2) - .3, f=live(s_sand)), dict(t0=w(3) - .3, f=live(s_waves)),
            dict(t0=w(4) - .3, f=live(s_road)), dict(t0=w(5) - .3, f=live(s_caught)), dict(t0=w(6) - .3, f=live(s_sailors)), dict(t0=w(7) - .3, f=live(s_prize)),
            dict(t0=w(8) - .3, f=live(s_piece))]


def flat(S, x0, x1, y0, y1, seed=1, m=None, top=.10, n=130, k=26):
    """The closed carpet: one long pebbly skin on Sea S between x0..x1, y0..y1 with a ragged edge. put(t, x1) unrolls it."""
    r = np.random.default_rng(seed)
    U_, V_ = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, k))
    ph = r.uniform(0, 6, 6)
    w = 1 + .16 * np.sin(17 * U_ + ph[0]) + .09 * np.sin(41 * U_ + ph[1])
    nz = r.random(U_.shape)
    o = K.mesh("rft", np.zeros((n * k, 3)), OK.grid(n, k), m or K.pbr("a_rft", (.72, .56, .29), .95, bump=2.6, bscale=16, col2=(.42, .31, .15), cscale=9), None)

    def put(t, a=x0, b=x1, dy=0.):
        X = a + (b - a) * U_ + .10 * np.sin(23 * V_ + ph[2])
        yc, h = (y0 + y1) / 2 + dy + .35 * np.sin(2.4 * U_ + ph[3]), (y1 - y0) / 2
        Y = yc + h * w * (2 * V_ - 1)
        e = np.clip(np.minimum(np.minimum(V_, 1 - V_) * 9, np.minimum(U_, 1 - U_) * 30), 0, 1)
        A.put(o, np.stack([X, Y, S.h(X, Y, t) + e * (top + .06 * nz) - .08 * (1 - e)], -1).reshape(-1, 3))
    return put


def s_long(S, T):
    """The carpet unrolls over the whole sea, from edge to edge of the picture; a paper aeroplane with Burghi and Ziad races along it with a measuring tape behind; the carpet does not end: the tape runs out."""
    P.air("map50", 1.25)
    SK = mapsky(26., 257)
    Se = Sea(.6, (.8, 25), (-15, 15), (150, 90))
    FL = flat(Se, -14, 14, 7.0, 10.0, 3, top=.16)
    RA = Raft(Se, 150, ((-8, 8), (6.0, 7.2)), 5, (.05, .13))
    PL = K.empty("pla", (0, 0, 0))
    for q in (-1, 1):
        K.mesh("pla", np.array([(1.5, 0, .02), (-1.2, q * 1.15, .16), (-1.2, q * .10, .02)]), [(0, 1, 2)], IVOR(), PL, smooth=False)
        K.mesh("pla", np.array([(1.5, 0, .02), (-1.2, q * .10, .02), (-1.2, 0, -.42)]), [(0, 1, 2)], PAP(), PL, smooth=False)
    b = owner()
    b.scale = (.62,) * 3
    z = ziad((0, 0, 0))
    z.scale = (.62,) * 3
    TP = K.mesh("tap", np.zeros((160, 3)), OK.grid(80, 2), MUST(), None)
    TK = [hb(INK(), None, (0, 0, -9), (.008, .004, .05), bevel=0) for _ in range(26)]
    NB = U.number("480", .95, S0.TOM(), None, (0, 0, -9), ext=.05)
    keylight(1.2, (0, 2.8, 1.8))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        k = ease(seg(u, .0, .75))
        FL(t, -14, lerp(-7, 15, k))
        RA.put(t, .3 + .7 * k)
        x = lerp(-2.6, 1.5, ease(u))
        h = 2.0 + .12 * math.sin(2 * t)
        PL.location, PL.rotation_euler = (x, 5.2, h), (.10 * math.sin(1.7 * t), -.05, .05)
        bu(T, t, lt, b, x - .55, 5.12, -.2, z=h + .16, look=(.2, -.7), wide=1.35, brow=1.1, tilt=.08 * math.sin(3 * t), arms=(2.4, 2.4), blink=lt - 2.)
        z.location = (x + .22, 5.25, h + .02)
        zi(T, t, z, (.55, -.26, 1.15 + .04 * math.sin(4 * t), .1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.15, pitch=.05, lean=.06, brows=1.0, blink=lt - 1.4)
        s = np.linspace(0, 1, 80)
        L_ = 1.2 + 6 * k
        X = x - 1.2 - L_ * s
        Z_ = h + .05 - .75 * np.sin(PI / 2 * s) + .10 * np.sin(6 * s - 6 * t) * s
        A.put(TP, np.concatenate([np.stack([X, 0 * s + 5.2, Z_ - .06], -1), np.stack([X, 0 * s + 5.2, Z_ + .06], -1)]))
        for i, o in enumerate(TK):
            e = (i + .5) / 26
            j = int(e * 79)
            o.location = (float(X[j]), 5.185, float(Z_[j]) + .01)
        q = seg(u, .55, .68)
        NB.location = (.35, 9.5, lerp(-.8, 1.05, ease(q)) + .05 * math.sin(2 * t)) if q > 0 else (0, 0, -9)
        dolly(u, (-1.4, .05, 1.35), (.65, -.15, 2.35), (-.7, 6.5, 1.35), (.35, 6.8, 1.35), lerp(23, 20, u), (.06, -.05))
        return {}
    return anim


def s_state(S, T):
    """On the carpet stands at once a border: a striped barrier, a booth with a stamp, a flag with his own portrait; Burghi with an officer's cap over the straw hat opens and shuts the barrier for a single crab, that salutes."""
    P.air("sea50", 1.25)
    SK = mapsky(24., 263)
    Se = Sea(.35, (.9, 23), (-13, 13), (130, 80))
    FL = flat(Se, -14, 14, 3.4, 13.0, 8, top=.14, k=60)
    RA = Raft(Se, 130, ((-4.5, 4.5), (2.9, 7.0)), 9, (.05, .14))
    BO = K.empty("bth", (1.75, 5.9, .10))
    hb(S0.TOM(), BO, (0, 0, .75), (.42, .38, .75), bevel=.03)
    hb(IVOR(), BO, (0, -.385, 1.02), (.30, .012, .26), bevel=.01)
    hb(INK(), BO, (0, -.40, 1.02), (.26, .010, .22), bevel=.01)
    hb(MUST(), BO, (0, -.05, 1.56), (.52, .50, .05), bevel=.02)
    hb(O.WOOD(0), BO, (0, -.50, .74), (.36, .12, .025), bevel=.01)
    cyl(BRAS(), BO, (.12, -.50, .84), .05, .14)
    PV = K.empty("bar", (1.05, 5.35, .78))
    for i in range(9):
        cyl((S0.TOM(), IVOR())[i % 2], PV, (-.12 - .25 * i, 0, 0), .045, .25, (0, PI / 2, 0))
    cyl(O.WOOD(1), None, (1.05, 5.40, .40), .06, .82)
    hb(BRAS(), PV, (.20, 0, 0), (.14, .08, .10), bevel=.02)
    cyl(O.WOOD(1), None, (-2.45, 6.4, 1.2), .03, 2.5)
    a, w = np.meshgrid(np.linspace(0, 1, 20), np.linspace(-1, 1, 5))
    FG = K.mesh("flg", np.zeros((100, 3)), OK.grid(20, 5), PETR(), None)
    FC = K.empty("flc", (0, 0, 0))
    cyl(MUST(), FC, (0, 0, 0), .19, .012, (PI / 2, 0, 0), n=60)
    for q in (-1, 1):
        cyl(IVOR(), FC, (q * .07, -.012, .03), .055, .012, (PI / 2, 0, 0), n=30)
        cyl(INK(), FC, (q * .06, -.022, .03), .024, .012, (PI / 2, 0, 0), n=20)
    b = owner()
    CB = Crab()
    keylight(1.2, (0, 2.6, 1.6))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        FL(t)
        RA.put(t)
        op = ease(seg(u, .34, .48)) * (1 - ease(seg(u, .78, .90)))
        PV.rotation_euler = (0, 1.25 * op, 0)
        A.put(FG, np.stack([-2.45 + .95 * a, 6.4 + .07 * np.sin(6 * a - 5 * t) * a, 2.12 + .04 * a * np.sin(7 * a - 6 * t) + .30 * w], -1).reshape(-1, 3))
        FC.location = (-1.98, 6.33 + .07 * math.sin(3 - 5 * t) * .5, 2.12 + .02 * math.sin(3.5 - 6 * t))
        h = float(Se.h(.35, 6.0, t)) + .18
        sa = seg(u, .06, .14) * (1 - seg(u, .30, .36))
        bu(T, t, lt, b, .45, 6.1, -.05, z=h, look=(lerp(0, -.4, op), lerp(.1, -.6, op)), wide=1.05 + .2 * op, brow=lerp(-.3, .9, op), tilt=.05 * math.sin(3 * t), nod=.12 * op, arms=(1.5 + .2 * math.sin(4 * t), lerp(1.4, 2.7, sa) + .8 * op), blink=lt - 1.3)
        cx = lerp(-1.7, -.05, seg(u, .10, .34)) if u < .5 else lerp(-.05, 1.3, seg(u, .5, .82))
        CB.put(t, (cx, 4.95, float(Se.h(cx, 4.95, t)) + .20), 0, 1.7, .6 + 1.3 * (.34 < u < .5), (.6, .6), 1 if u < .34 or u > .5 else 0)
        dolly(u, (-.75, .75, 1.55), (.65, 1.0, 1.25), (-.05, 6.0, 1.12), (.10, 6.0, 1.08), lerp(23, 26, u), (-.05, .05))
        return {}
    return anim


def s_sand(S, T):
    """From afar: a sandy island with dunes and a palm in the evening light. The camera comes closer, a gull lands on the dune and sinks to the belly; the palm turns out to be a broom that Ziad holds up from behind; the sand is nothing but stones."""
    P.air("eve50", 1.4)
    SK = mapsky(25., 269, warm=True)
    Se = Sea(.5, (.6, 25), (-14, 14), (140, 90))
    FL = flat(Se, -3.6, 3.4, 6.9, 10.6, 13, top=.34, n=90, k=44)
    RA = Raft(Se, 300, ((-3.9, 3.7), (5.7, 7.7)), 14, (.05, .15), edge=lambda x, y: y > 6.1 + .05 * x * x)
    z = ziad((0, 0, 0))
    BR = K.empty("brm", (0, 0, 0))
    cyl(O.WOOD(1), BR, (0, 0, .55), .028, 1.5)
    for i in range(16):
        w = 2 * PI * i / 16
        K.tube("brm", [(0, 0, 1.28), (.16 * math.cos(w), .16 * math.sin(w), 1.50), (.42 * math.cos(w), .42 * math.sin(w), 1.42 - .08 * (i % 2))], .030, OLIV(), BR, [1, 1, .4])
    GU = K.empty("gul", (0, 0, 0))
    ball(IVOR(), GU, (0, 0, .14), (.22, .12, .11))
    ball(IVOR(), GU, (.19, 0, .28), (.085, .08, .08))
    ball(INK(), GU, (.225, -.066, .30), .014)
    K.prim("cone", "gul", MUST(), GU, loc=(.31, 0, .27), rot=(0, PI / 2, 0), radius1=.028, radius2=.003, depth=.11, vertices=16)
    WN = []
    for q in (-1, 1):
        W_ = K.empty("wng", (0, q * .08, .19), GU)
        ball(K.pbr("a_gwn", (.36, .37, .30), .7), W_, (-.05, q * .20, 0), (.12, .24, .025))
        WN.append((W_, q))
    b = owner()
    B_ = Y0.Boat(False, False)
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        FL(t)
        RA.put(t)
        rv = ease(seg(u, .60, .74))
        h = float(Se.h(.9, 8.2, t)) + .30
        z.location = (.95, 8.1, h - 1.75 * (1 - rv))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.42, -.28, 1.30, .1, .1), 1, yaw=-.1, pitch=.0, lean=.0, tilt=.06 * math.sin(2 * t), brows=1.0, blink=lt - 2.)
        BR.location, BR.rotation_euler = (.55, 7.85, h - 1.75 * (1 - rv) + .85), (0, .10 * math.sin(1.4 * t) - .08, .3 * t * rv)
        if rv < .02:
            BR.location = (.55, 7.85, h - .45)
        g = seg(u, .20, .42)
        si = .09 * ease(seg(u, .44, .56))
        x, zz = lerp(-3.8, -1.0, g), lerp(2.7, float(Se.h(-1, 7.2, t)) + .40 - si, ease(g))
        GU.location, GU.scale = (x, 7.1, zz), (1.25,) * 3
        for W_, q in WN:
            W_.rotation_euler = (q * (.75 * math.sin(13 * t) if g < 1 else -1.2), 0, 0)
        h2 = float(Se.h(-1.25, 4.6, t))
        B_.put(t, (-1.55, 4.75, h2 + .02), .06, 1, 0, .05)
        bu(T, t, lt, b, -1.45, 4.65, .5, z=h2 + .15, look=(.7, .2), wide=1.1 + .3 * rv, brow=.8 + .4 * rv, tilt=.05 * math.sin(2 * t), arms=(1.5, 1.7 + .7 * rv), blink=lt - 1.2)
        dolly(ease(u), (-.95, -2.6, 1.5), (.35, 1.1, 1.75), (-.10, 7.5, 1.05), (.10, 7.6, 1.15), 24, (.04, -.04))
        return {}
    return anim


def s_waves(S, T):
    """At the edge of the carpet: a breaker runs up, foam jumps in a white-gold fan, stones clap; Burghi in his chair with a cup counts the seconds: the wave empties itself over him; the hat floats off, a crab wears it."""
    P.air("sea50", 1.25)
    SK = mapsky(24., 271)
    Se = Sea(.7, (.9, 23), (-13, 13), (130, 90))
    FL = flat(Se, .1, 14, 3.6, 12.0, 17, top=.16, n=90, k=60)
    RA = Raft(Se, 200, ((-.7, 3.4), (3.3, 8.0)), 18, (.05, .16), edge=lambda x, y: x > -.4 + .3 * math.sin(2 * y))
    b = owner()
    HD = bpy.data.objects["b_head"]
    HT = next(o for o in HD.children if o.name.startswith("sth"))
    HT.parent = None
    CH = Chair()
    CB = Crab()
    n, k = 70, 16
    U_, V_ = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, k))
    WV = K.mesh("brk", np.zeros((n * k, 3)), OK.grid(n, k), K.pbr("a_brk", (.055, .26, .20), .12, coat=1.), None)
    LP = K.tube("lip", [(0, 0, .1 * i) for i in range(n)], .07, K.pbr("a_fom", (.92, .84, .60), .7), None, [.5 + .5 * abs(math.sin(2.7 * i)) for i in range(n)])
    FO = [(ball(K.pbr("a_fom", (.92, .84, .60), .7), None, (0, 0, -9), .05), random.Random(i), i) for i in range(130)]
    FO = [(o, r.random(), r.uniform(-1, 1), r.random()) for o, r, i in FO]
    CP = K.empty("cup", (0, 0, 0))
    V.lathe("cup", [(0, 0), (.055, 0), (.07, .11), (.062, .11), (.05, .015), (0, .012)], S0.TOM(), CP, n=30)
    keylight(1.2, (0, 2.6, 1.6))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        FL(t)
        RA.put(t)
        v = seg(u, .08, .50)
        x = lerp(-5.2, .10, v)
        H_ = 1.55 * math.sin(PI * min(.5, .62 * v + .05)) * (1 - ease(seg(u, .50, .60)))
        cu = seg(u, .30, .52)
        Y = 3.6 + 6.0 * U_
        a = PI * V_ * (1 + .35 * cu)
        X = x - .95 * np.cos(a) + cu * .55 * np.sin(a) + .16 * np.sin(5 * U_ + t)
        tp = np.clip(4.5 * U_, 0, 1) ** .6 * np.clip(6 * (1 - U_), 0, 1)
        Z_ = H_ * tp * np.sin(np.minimum(a, PI)) * (.75 + .25 * np.sin(4 * U_ + 1)) - .15 - .12 * (1 - tp)
        A.put(WV, np.stack([X, Y, Z_], -1).reshape(-1, 3))
        j = 9
        A.pts(LP, [(float(X[j, i]), float(Y[j, i]), float(Z_[j, i]) + .03) for i in range(n)] if H_ > .1 else [(0, 0, -9 - .01 * i) for i in range(n)])
        for o, p, q, r in FO:
            e = seg(u, .44 + .05 * p, .72 + .08 * p)
            o.location = (.1 + 1.8 * e * (.3 + p), 4.4 + 3.2 * r - .9 * e, .2 + 3.1 * e * (.4 + .6 * abs(q)) - 3.0 * e * e) if 0 < e < 1 else (0, 0, -9)
            o.scale = (.025 + .055 * r,) * 3
        wet = seg(u, .54, .60)
        h = float(Se.h(1.05, 5.4, t)) + .20
        CH.put((1.05, 5.55, h - .05), .30, 1.25, 0)
        bu(T, t, lt, b, 1.02, 5.28, lerp(-.45, .0, wet), z=h + .16, look=(lerp(-.7, 0, wet), lerp(.1, .5, wet)), wide=lerp(1.0, .75, wet) + .4 * (.44 < u < .54), brow=lerp(.4, -.3, wet), tilt=.05 * math.sin(3 * t) - .10 * wet, arms=(1.5, 1.8), blink=lt - 1. if not .53 < u < .60 else .05)
        CP.location = (1.52, 5.05, h + .88)
        bpy.context.view_layer.update()
        hm = HD.matrix_world
        fy = seg(u, .54, .82)
        p0, p1 = hm @ Vector((.02, .02, .42)), Vector((1.98, 4.72, h + .42))
        HT.location = p0.lerp(p1, ease(fy)) + Vector((0, 0, .75 * math.sin(PI * fy)))
        HT.rotation_euler = hm.to_euler() if fy <= 0 else (0, 6 * PI * ease(fy) + .05 * math.sin(6 * t), 0)
        HT.scale = (lerp(1, .8, fy),) * 3
        CB.put(t, (lerp(2.6, 1.95, seg(u, .62, .8)), 4.7, float(Se.h(2.2, 4.7, t)) + .22), 0, 1.6, .5 + .7 * wet, (-.6, .5), 1 if .62 < u < .8 else .1)
        dolly(u, (.35, .55, .95), (-.45, .85, 1.35), (.25, 5.6, .98), (.45, 5.5, 1.02), lerp(22, 26, u), (.06, -.05))
        return {}
    return anim


def s_road(S, T):
    """The detective table: a sea of cloth; Ziad draws a line of real little stones by a string across the map: a small toy train of pumice, past volcano, past reefs, straight along the red cross where his island stood; Burghi bends down until his eyes touch the table."""
    P.air("room50", 1.3)
    room(3, 8.2, 277)
    hb(O.WOOD(1), None, (0, 5.4, .72), (2.15, .98, .05), bevel=.02)
    for q in (-1, 1):
        for w in (-1, 1):
            hb(O.WOOD(1), None, (q * 1.95, 5.4 + w * .8, .35), (.06, .06, .35), bevel=.01)
    n, k = 80, 40
    X, Y = np.meshgrid(np.linspace(-2.02, 2.02, n), np.linspace(4.52, 6.28, k))
    K.mesh("clo", np.stack([X, Y, .785 + .012 * np.sin(5 * X + 3 * Y) + .008 * np.sin(11 * X)], -1).reshape(-1, 3), OK.grid(n, k), CHRT(), None)
    for i in range(5):
        K.tube("mer", [(-1.6 + .8 * i, 4.54 + .058 * j, .812) for j in range(31)], .006, IVOR(), None)
    VO = K.empty("vol", (-1.65, 5.7, .79))
    K.prim("cone", "vol", K.pbr("a_vlc", (.13, .12, .075), .9, bump=1.2, bscale=14), VO, loc=(0, 0, .17), radius1=.27, radius2=.08, depth=.34, vertices=40)
    cyl(LV(), VO, (0, 0, .345), .072, .02)
    LN = Land(None, (1.75, 5.65, .80), .55, .9, 21, OLIV(), 2)
    LN.put(1.)
    IS = K.empty("isl", (.35, 5.35, .80))
    a, r = M0.coast(5)
    K.tube("iso", [(r[i % 48] * .9 * math.cos(a[i % 48]), r[i % 48] * .55 * math.sin(a[i % 48]), .02) for i in range(49)], .014, S0.TOM(), IS)
    palm(IS, (0, 0, .0), .24, .1, 2)
    ST = [pum(None, (0, 0, -9), .055 + .03 * ((i * 7) % 5) / 5, i + 2, 5) for i in range(22)]
    b = owner()
    z = ziad((-1.25, 6.75, .0))
    PF = [(ball(K.pbr("a_smk", (.60, .54, .36), .95), None, (0, 0, -9), .05), i / 9, i) for i in range(9)]
    keylight(1.25, (0, 2.8, 2.))

    def way(e):
        e = max(0, min(1, e))
        return Vector((lerp(-1.45, 1.55, e), 5.55 - .42 * math.sin(PI * e) + .10 * math.sin(9 * e), .84))

    def anim(t, lt, u):
        k = seg(u, .06, .88)
        for i, o in enumerate(ST):
            e = 1.15 * k - .022 * i
            p = way(e)
            o.location = p + Vector((0, .05 * math.sin(2.4 * i), .012 * abs(math.sin(8 * t + i)))) if e > 0 else (0, 0, -9)
        for o, p, i in PF:
            e = (.5 * t + p) % 1
            o.location = (-1.65 + .06 * math.sin(5 * e + i), 5.7, 1.16 + .45 * e)
            o.scale = (.03 + .07 * e * (1 - .6 * e),) * 3
        IS.rotation_euler = (0, 0, .04 * math.sin(14 * t) * (.38 < k < .62))
        hd = way(1.15 * k + .04)
        z.location = (lerp(-1.35, .75, k), 6.78, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (max(-.6, min(.4, hd.x - z.location.x)), -.62, 1.06, -.1, .2), 1, yaw=.12, pitch=.14, lean=.12, brows=.8, blink=lt - 1.6)
        dn = ease(seg(u, .30, .46))
        bu(T, t, lt, b, lerp(1.95, 1.55, dn), 4.25, .75, z=.10 - .10 * dn, look=(-.7, -.1 - .3 * dn), wide=1.1 + .35 * dn, brow=.9, tilt=.12 * dn, nod=.16 * dn, arms=(1.8, 1.4), blink=lt - 1.)
        dolly(u, (-1.0, 1.1, 2.15), (.25, 1.25, 1.65), (-.35, 5.4, .98), (.30, 5.4, .98), lerp(24, 26, u), (.05, -.05))
        return {}
    return anim


def LV():
    return glow("a_lvv", (1, .22, .030), 1.2)


def s_caught(S, T):
    """Police photograph: the arrested stone against a height scale with a number plate and two brass cuffs; flash! left, flash! right; Burghi proudly beside it with one wheel on a sack, a crab as a policeman; the stone pulls a face at the third flash."""
    P.air("room50", 1.2)
    hb(K.pbr("a_mug", (.50, .42, .22), .85), None, (0, 7.0, 1.5), (4.5, .05, 1.8), bevel=0)
    for i in range(11):
        hb(INK(), None, (0, 6.94, .3 + .24 * i), (3.6, .006, .010 if i % 2 else .020), bevel=0)
    ground((.34, .20, .09), (.24, .13, .05), amp=.004, seed=61)
    hb(S0.TOM(), None, (-.45, 5.9, .24), (.52, .42, .24), bevel=.03)
    ST = pum(None, (0, 0, 0), .46, 11, 20)
    EY = Eyes(ST, (0, -.98, .16), 1.6, .19)
    for q in (-1, 1):
        ring(BRAS(), ST, (q * .34, -.98, -.42), .22, .045, (PI / 2, 0, 0))
    for k in range(5):
        ring(BRAS(), ST, (-.14 + .07 * k, -1.02, -.46 - .05 * math.sin(PI * k / 4)), .055, .014, (PI / 2 * (k % 2), 0, 0))
    PL_ = K.empty("plt", (0, 0, 0))
    hb(INK(), PL_, (0, 0, 0), (.33, .015, .13), bevel=.01)
    U.number("1876", .17, IVOR(), PL_, (0, -.02, 0), ext=.004)
    b = owner()
    CB = Crab()
    CM = K.empty("cam", (1.75, 4.1, 1.05))
    hb(INK(), CM, (0, 0, 0), (.20, .16, .14), bevel=.03)
    cyl(BRAS(), CM, (-.08, .20, 0), .09, .12, (PI / 2, 0, 0))
    ring(BRAS(), CM, (0, 0, .34), .15, .02, (PI / 2, 0, 0))
    ball(glow("a_fl0", (1, .86, .55), .8), CM, (0, .02, .34), .09)
    for q in range(3):
        w = 2 * PI * q / 3
        K.tube("cam", [(0, 0, -.12), (.34 * math.cos(w), .34 * math.sin(w), -1.05)], .02, O.WOOD(1), CM)
    LF = K.light("POINT", (1.5, 4.2, 1.45), 0, (1, .88, .62), .12)
    keylight(1.0, (0, 2.6, 1.7))

    def anim(t, lt, u):
        fl = 0
        n = 0
        for q in (.24, .48, .74):
            if u >= q:
                fl = math.exp(-26 * (u - q))
                n += 1
        LF.data.energy = 900 * fl
        ro = (0, .7, -.7, 0)[n] * (1 - fl * .0)
        ST.location = (-.45, 5.9, .92 + .03 * fl)
        ST.rotation_euler = (0, .22 * math.sin(9 * t) * (n == 3), lerp((0, .0, .7, -.7)[n], ro, ease(min(1, 6 * (u - (0, .24, .48, .74)[n])))))
        EY.put((-.5 * (n == 1) + .5 * (n == 2), .3 - .9 * (n == 0)), .8 + .7 * (n == 3), lt - 1.9 if fl < .5 else .05, 1.2 * (n < 3))
        PL_.location = (-.45, 5.36, .44)
        pr = seg(u, .02, .10)
        bu(T, t, lt, b, .72, 5.65, lerp(-.5, -.12, pr), z=.0 + .05 * abs(math.sin(5 * t)) * (u < .3), look=(lerp(-.6, .1, pr), .1), wide=1.05 + .25 * fl, brow=1.0, tilt=.10 * math.sin(3 * t), arms=(2.0, 1.3 + 1.1 * (n >= 1)), blink=lt - 1.4)
        CB.put(t, (-1.45, 5.3, .02), .2, 2.0, .5 + .9 * fl, (.7, .3), 0)
        dolly(u, (.55, 1.15, 1.35), (-.45, 1.65, 1.15), (.10, 5.9, .98), (.02, 5.9, .92), lerp(26, 31, u), (.05, -.05))
        return {}
    return anim


def s_sailors(S, T):
    """The night of 1876: an old whaler glides through gold-green mist; on deck little men hold up lanterns; before them in the mist lies a long shape: a carpet? an island? the light touches it, it blurs, turns into a row of question marks of mist and is gone."""
    P.air("nite50", 1.5)
    stars(160, 283, y=(24, 27))
    ball(glow("a_mon", (.98, .82, .48), 1.1), None, (4.9, 23, 7.2), .85)
    Se = Sea(.8, (.8, 25), (-14, 14), (140, 90), K.pbr("a_wtn", (.025, .10, .080), .16, coat=1.))
    HU = Hull("old")
    MN = []
    for i in range(3):
        f = folk(("captain", "sailor", "sailor")[i], (-.7 + .62 * i, 0, 0), 0, .34)
        f.R.parent = HU.D
        L_ = K.empty("lan", (0, 0, 0))
        ball(glow("a_ln5", (1, .66, .22), 2.6), L_, (0, 0, 0), .055)
        ring(BRAS(), L_, (0, 0, .07), .045, .009, (PI / 2, 0, 0))
        cyl(BRAS(), L_, (0, 0, -.06), .05, .02)
        MN.append((f, L_, i))
    LG = K.light("POINT", (0, 0, 0), 60, (1, .70, .30), .1)
    mm = K.pbr("a_mst", (.40, .42, .24), 1., alpha=.10, emit=(.50, .42, .16), es=.10)
    MS = [(ball(mm, None, (0, 0, -9), (1, .2, .3)), random.Random(i)) for i in range(16)]
    MS = [(o, r.uniform(-7, 7), r.uniform(5.2, 13), r.uniform(.15, .7), r.uniform(.8, 1.9)) for o, r in MS]
    im = K.pbr("a_ish", (.48, .36, .15), .9, alpha=.9, emit=(.70, .42, .11), es=.18)
    n = 90
    ISL = K.mesh("ish", np.zeros((2 * n, 3)), OK.grid(n, 2), im, None, smooth=False)
    x = np.linspace(-1, 1, n)
    keylight(.65, (0, 2.8, 1.6))

    def anim(t, lt, u):
        Se.put(t)
        sx = lerp(-2.5, -1.0, u)
        h, rx, ry = swell(Se, t, sx, 6.3, .5)
        HU.put((sx, 6.3, h), -.05, 1.0, (rx, ry), t)
        up = ease(seg(u, .08, .24))
        for f, L_, i in MN:
            f.pose(t, (.7, .2), 1.3, 1., .5, 0, .05 * math.sin(2 * t + i), .04, blink=lt - 1 - .5 * i, a=(.36, -.34, lerp(.9, 1.55, up)), b=hnd(-1, .4 + .3 * math.sin(3 * t + i)))
        bpy.context.view_layer.update()
        for f, L_, i in MN:
            L_.location = f.R.matrix_world @ Vector((.38, -.42, lerp(.80, 1.44, up)))
        LG.location = Vector(MN[2][1].location) + Vector((.1, -.25, .1))
        va = ease(seg(u, .56, .90))
        w = .10 * np.sin(6 * x + 2 * t) + .06 * np.sin(13 * x - 3 * t)
        top = np.maximum(.02, (1 - x * x) ** .6 * (.42 + .14 * np.sin(5 * x + 1) * (1 + .6 * math.sin(1.3 * t)))) * (1 + .8 * va)
        X = 1.9 + 1.75 * x * (1 + .3 * va)
        A.put(ISL, np.concatenate([np.stack([X, 0 * x + 8.6, 0 * x + .02 + .9 * va + w * va], -1), np.stack([X + .2 * w, 0 * x + 8.6, .05 + top * (1 - .3 * va) + .9 * va + w * (.3 + va)], -1)]))
        B = im.node_tree.nodes["Principled BSDF"].inputs
        B["Alpha"].default_value = .90 * (1 - va)
        B["Emission Strength"].default_value = .18 * (1 - va)
        for o, a, y, z_, s in MS:
            o.location = ((a + .35 * t + 8) % 16 - 8, y, z_ + .08 * math.sin(t + a))
            o.scale = (1.5 * s, .25, .24 * s)
        dolly(u, (-.65, .35, 1.0), (.65, .55, 1.65), (-.25, 7, 1.12), (.25, 7, 1.12), lerp(22, 24, u), (-.05, .05))
        return {}
    return anim


def s_prize(S, T):
    """A winners' stand of books: third place the pen nib, second place the whale, first place the stone: Burghi hangs a medal round it, the stone topples forward out of modesty; confetti of paper scraps; he claps himself."""
    P.air("room50", 1.3)
    room(0, 8.2, 293)
    for x, h, m in ((-1.05, .42, PETR()), (0, .78, S0.TOM()), (1.05, .24, MUST())):
        hb(m, None, (x, 6.0, h / 2), (.50, .42, h / 2), bevel=.03)
        hb(IVOR(), None, (x, 5.57, h - .05), (.46, .01, .02), bevel=0)
    U.number("1", .34, IVOR(), None, (0, 5.56, .38), ext=.012)
    U.number("2", .20, IVOR(), None, (-1.05, 5.56, .20), ext=.012)
    U.number("3", .13, INK(), None, (1.05, 5.56, .11), ext=.012)
    WH = Whale()
    NB = K.empty("nib", (1.05, 6.0, .26))
    K.mesh("nib", np.array([(0, 0, 0), (.13, 0, .30), (.08, 0, .58), (-.08, 0, .58), (-.13, 0, .30), (0, -.06, .32)]), [(0, 1, 5), (1, 2, 5), (2, 3, 5), (3, 4, 5), (4, 0, 5)], BRAS(), NB, smooth=False)
    cyl(O.WOOD(1), NB, (0, 0, .82), .075, .5)
    ST = pum(None, (0, 0, 0), .34, 11, 18)
    EY = Eyes(ST, (0, -.98, .16), 1.9, .20)
    MD = K.empty("mdl", (0, 0, 0))
    cyl(GOLD(), MD, (0, 0, 0), .10, .025, (PI / 2, 0, 0), n=50)
    ring(BRAS(), MD, (0, -.015, 0), .085, .010, (PI / 2, 0, 0))
    for q in (-1, 1):
        K.tube("mdr", [(q * .02, 0, .10), (q * .13, .0, .33), (q * .20, .10, .46)], .018, PETR(), MD)
    b = owner()
    z = ziad((-2.15, 5.6, 0))
    CF = [(hb((MUST(), IVOR(), S0.TOM(), PETR())[i % 4], None, (0, 0, -9), (.035, .003, .022), bevel=0), random.Random(i)) for i in range(70)]
    CF = [(o, r.uniform(-2.4, 2.4), r.uniform(4.6, 6.8), r.random()) for o, r in CF]
    keylight(1.3, (0, 2.6, 1.7))

    def anim(t, lt, u):
        g = ease(seg(u, .08, .30))
        fa = seg(u, .52, .66)
        WH.put(t, (-1.05, 6.0, .42 + .30), PI, .30, .5, lt - 1.4, (.6, .4), .7)
        NB.rotation_euler = (0, .10 * math.sin(3 * t), 0)
        ST.location = (0, lerp(6.0, 5.62, fa), lerp(1.08, 1.02, fa) + .04 * abs(math.sin(5 * t)) * (g >= 1) * (fa <= 0))
        ST.rotation_euler = (.85 * ease(fa) + .05 * math.sin(16 * t) * math.exp(-6 * max(0, u - .66)) * (fa >= 1), 0, .05 * math.sin(2 * t))
        EY.put((.3 * (1 - fa), .2 - .9 * fa), .9 + .3 * g, lt - 2. if fa < .3 else .05, 1.)
        s = Vector((1.20, 4.95, 1.05))
        e = ST.location + Vector((0, -.36, -.12))
        MD.location = s.lerp(e, g) + Vector((0, 0, .35 * math.sin(PI * g)))
        MD.rotation_euler = (.5 * ease(fa), .2 * math.sin(6 * t) * (1 - g), 0)
        cl = math.sin(16 * t) * (u > .36)
        bu(T, t, lt, b, 1.75, 5.05, .75 - .35 * g, z=0, look=(-.6, lerp(.2, .0, g)), wide=1.1, brow=1.0, tilt=.10 * math.sin(3 * t), arms=(2.1 - .5 * g + .25 * cl, 1.5 + .3 * g - .25 * cl), blink=lt - 1.1)
        zi(T, t, z, (.20 + .06 * cl, -.40, 1.14, .1, .3), (-.06 - .06 * cl, -.40, 1.10, -.1, .3), 1, yaw=.5, pitch=.02, lean=.03, brows=1.0, blink=lt - 1.7)
        for o, x, y, p in CF:
            e = ((.42 * t + p) % 1) if u > .30 else -1
            o.location = (x + .1 * math.sin(7 * e + 9 * p), y, 2.9 - 2.9 * e) if e >= 0 else (0, 0, -9)
            o.rotation_euler = (9 * e + p, 7 * e, 5 * p)
        dolly(u, (-.65, .95, 1.15), (.45, 1.15, 1.35), (-.20, 5.8, 1.0), (.0, 5.8, .98), lerp(24, 27, u), (-.05, .05))
        return {}
    return anim


def s_piece(S, T):
    """The chart as a jigsaw as high as a house: the last hole has the shape of the island; Ziad on a ladder of books presses in a piece of pumice: it fits: nearly; through a thin gap warm light still falls on both their faces."""
    P.air("map50", 1.05)
    ground((.36, .27, .13), (.25, .18, .08), amp=.004, seed=67)
    hb(K.pbr("a_bck", (.20, .15, .07), .9), None, (0, 7.6, 1.6), (7, .05, 3), bevel=0)
    W_ = K.empty("jig", (.25, 6.6, 1.62))
    c = .52
    for i in range(7):
        for j in range(5):
            if (i, j) == (3, 2):
                continue
            m = (PAP(), CHRT(), K.pbr("a_jg3", (.16, .38, .30), .7, bump=.3, bscale=12))[(i * 2 + j * 3) % 3]
            hb(m, W_, ((i - 3) * c, 0, (j - 2) * c), (c / 2 - .008, .05, c / 2 - .008), bevel=.02)
            if (i + j) % 2 and not (abs(i - 3) + abs(j - 2) == 1):
                for q in (-1, 1):
                    if 0 <= i + q < 7:
                        cyl(m, W_, ((i - 3 + .54 * q) * c, -.004, (j - 2) * c), .085, .10, (PI / 2, 0, 0), n=30)
    K.tube("cst", [(-1.8 + .1 * k, -.062, .75 + .14 * math.sin(.9 * k) + .05 * math.sin(2.3 * k)) for k in range(37)], .012, INK(), W_)
    K.tube("cst", [(-1.8 + .1 * k, -.062, -.78 + .12 * math.sin(.7 * k + 1) + .05 * math.sin(2.1 * k)) for k in range(37)], .012, S0.TOM(), W_)
    GW = hb(glow("a_gap", (1, .68, .26), 1.3), W_, (0, .12, 0), (.27, .02, .27), bevel=0)
    PC = K.empty("pce", (0, 0, 0))
    a = np.linspace(0, 2 * PI, 48, endpoint=False)
    r = .225 * (1 + .06 * np.sin(3 * a) + .05 * np.sin(5 * a + 1))
    sq = np.minimum(1.25, 1 / np.maximum(np.abs(np.cos(a)), np.abs(np.sin(a))))
    pts = np.concatenate([np.stack([r * sq * np.cos(a), 0 * a - .06, r * sq * np.sin(a)], -1), np.stack([r * sq * np.cos(a), 0 * a + .05, r * sq * np.sin(a)], -1)])
    K.mesh("pce", pts, [tuple(range(48))] + [(i, (i + 1) % 48, 48 + (i + 1) % 48, 48 + i) for i in range(48)], PUM(1), PC, smooth=False)
    rr = random.Random(4)
    for i in range(10):
        ball(K.pbr("a_hol", (.20, .14, .06), .95), PC, (rr.uniform(-.16, .16), -.062, rr.uniform(-.16, .16)), (rr.uniform(.012, .03), .006, rr.uniform(.012, .03)))
    for k in range(4):
        hb((S0.TOM(), PETR(), MUST(), OLIV())[k], None, (.98 + .03 * (-1) ** k, 5.6, .06 + .12 * k), (.34, .26, .055), (0, 0, .1 * (-1) ** k), bevel=.015)
    LG = K.light("SPOT", (.25, 7.0, 1.62), 120, (1, .72, .34), .05)
    LG.rotation_euler = (-PI / 2, 0, 0)
    LG.data.spot_size = 1.7
    z = ziad((0, 0, 0))
    b = owner()
    keylight(.95, (0, 2.6, 1.7))
    assert GW

    def anim(t, lt, u):
        g = ease(seg(u, .10, .46))
        tr = seg(u, .50, .62) * (1 - seg(u, .74, .80))
        z.location = (1.0, 5.6, .47)
        e = Vector((.25 + .012, 6.56, 1.62 - .008))
        s = Vector((.62, 5.15, 1.45))
        PC.location = s.lerp(e, g)
        PC.rotation_euler = (0, lerp(.5, .05, g) + .05 * math.sin(20 * t) * tr, 0)
        q = PC.location - z.location
        rel = seg(u, .80, .90)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (lerp(max(-.72, q.x + .1), -.34, rel), lerp(min(-.06, max(-.50, q.y - .18)), -.26, rel), lerp(q.z - .06, 1.0, rel), .0, .2), 1, yaw=lerp(-.55, -.25, rel), pitch=.02, lean=.04, brows=.8, blink=lt - 1.5)
        LG.data.energy = 120 - 60 * g + 14 * math.sin(3 * t)
        bu(T, t, lt, b, -.85, 5.3, .35, z=0, look=(.6, .5), wide=1.15, brow=.8, tilt=.12 * math.sin(1.5 * t), arms=(1.5, 1.6 + .5 * g), blink=lt - 1.9)
        dolly(ease(u), (-.75, .75, 1.35), (.45, 1.75, 1.62), (.05, 6.2, 1.38), (.18, 6.4, 1.50), lerp(23, 27, u), (.05, -.03))
        return {}
    return anim
