"""FILM 45, scene 12: the ship yawns; ice creeps.

Lines: 0 Z but a scientist called Perutz noticed something frightening! | 1 B what?! a spy in the ship? | 2 Z worse! he laid a board of ice between two chairs... and waited! | 3 B it bends! like cheese! | 4 Z ice creeps! slowly... and nobody sees it! | 5 B that is why rivers of ice walk down the mountains! | 6 Z well done! and the ship will sag under her own weight! | 7 B and how do we pull her back straight? | 8 Z we cool her to sixteen degrees below zero!"""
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
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "Wikipedia"), (4, 4, "Wikipedia"), (8, 8, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_perutz)), dict(t0=w(1) - .3, f=live(s_spy)), dict(t0=w(2) - .3, f=live(s_chairs)), dict(t0=w(3) - .3, f=live(s_cheese)),
            dict(t0=w(4) - .3, f=live(s_creep)), dict(t0=w(5) - .3, f=live(s_glacier)), dict(t0=w(6) - .3, f=live(s_sag)), dict(t0=w(7) - .3, f=live(s_corset)),
            dict(t0=w(8) - .3, f=live(s_cold))]


class Perutz:
    """The young scholar of ice: round glasses, hair combed straight, a white coat over a thick jumper. put(t, loc, yaw, ...)."""

    def __init__(self, s=.92):
        self.f = f = Z.folk("curator", (0, 0, 0), 0, s)
        for q in (-1, 1):
            ring(O.BRASS(), f.H, (q * .085, -.262, .055), .082, .009, (PI / 2, 0, 0))
        K.tube("gls", [(-.02, -.275, .06), (.02, -.275, .06)], .007, O.BRASS(), f.H)
        V.lathe("lab", [(.31, .42), (.27, .70), (.285, 1.0), (.24, 1.17), (.12, 1.24)], CREAM(), f.R, n=50, sy=.86)
        K.tube("scf", [(.15 * math.cos(a), .02 + .14 * math.sin(a), -.265) for a in np.linspace(0, 2 * PI, 22)], .045, MUST(), f.H)

    def put(self, t, loc, yaw=0., look=(0, 0), wide=1.1, brow=.5, a=(.30, -.3, 1.), b=(-.30, -.3, 1.), turn=0., nod=0., lean=0., tilt=0., talk=0., blink=9.):
        self.f.R.location, self.f.R.rotation_euler = loc, (0, 0, yaw)
        self.f.pose(t, look=look, wide=wide, brow=brow, yaw=turn, nod=nod, tilt=tilt, lean=lean, talk=talk * abs(math.sin(8 * t)), blink=blink, a=a, b=b, bob=.008)


def _board(n=30, w=.20, h=.055, m=None):
    """A board of ice along x that can bend: put(x0, x1, y, z, sag)."""
    x = np.linspace(-1, 1, n)
    sec = [(-w, -h), (w, -h), (w, h), (-w, h), (-w, -h)]
    o = K.mesh("brd", np.zeros((n * 5, 3)), OK.grid(n, 5), m or K.pbr("i_dice", (.20, .52, .42), .18, bump=.7, bscale=3, coat=.7), None)
    ends = [hb(m or K.pbr("i_dice", (.20, .52, .42), .18, bump=.7, bscale=3, coat=.7), None, (0, 0, 0), (.004, w, h), bevel=0) for _ in (0, 1)]

    def put(x0, x1, y, z, sag=0.):
        X = (x0 + x1) / 2 + (x1 - x0) / 2 * x
        Z_ = z - sag * np.maximum(0, 1 - (x / .80) ** 2) + .25 * sag * np.maximum(0, np.abs(x) - .8)
        A.put(o, np.concatenate([np.stack([X, 0 * X + y + a, Z_ + b_], -1) for a, b_ in sec]))
        for e, i in zip(ends, (0, -1)):
            e.location = (X[i], y, Z_[i])
    return put


def _chair(loc, rot=0., m=None):
    E = K.empty("chr", loc)
    E.rotation_euler = (0, 0, rot)
    m = m or O.WOOD(0)
    hb(m, E, (0, 0, .50), (.25, .24, .025), bevel=.015)
    for x in (-.21, .21):
        for y in (-.20, .20):
            cyl(m, E, (x, y, .25), .022, .50)
        cyl(m, E, (x, .21, .80), .022, .62)
    for i in range(3):
        hb(m, E, (0, .21, .70 + .17 * i), (.20, .015, .035), bevel=.01)
    return E


def _lab():
    """A cold laboratory: shelves with flasks, a black board, a lamp."""
    hb(STONE(), None, (0, 4, -.05), (5, 4, .05), bevel=0)
    hb(PETR(), None, (0, 6.6, 1.7), (5, .05, 2.2), bevel=0)
    for j in range(3):
        hb(O.WOOD(1), None, (-1.7, 6.35, .9 + .6 * j), (.9, .18, .025), bevel=.01)
    r = random.Random(5)
    gm = K.pbr("i_gl2", (.62, .74, .52), .04, coat=1., alpha=.45)
    for i in range(12):
        x, j = -2.4 + .45 * (i % 4), i // 4
        s = r.uniform(.7, 1.1)
        o = V.lathe("fla", [(0, 0), (.12 * s, 0), (.13 * s, .05), (.04 * s, .24 * s), (.04 * s, .34 * s), (.05 * s, .35 * s)], gm, None, n=30)
        o.location = (x, 6.3, .925 + .6 * j)
        V.lathe("flq", [(0, .01), (.11 * s, .01), (.10 * s, .10 * s), (0, .10 * s)], (S0.TOM(), MUST(), INK())[r.randrange(3)], None, n=30).location = (x, 6.3, .925 + .6 * j)
    hb(O.WOOD(1), None, (1.3, 6.52, 1.75), (1.05, .03, .72), bevel=.02)
    hb(INK(), None, (1.3, 6.48, 1.75), (.98, .02, .65), bevel=0)
    for i in range(3):
        K.tube("chk", [(.6 + .1 * k, 6.45, 2.1 - .33 * i - .05 * (i + .4) * (k / 7) * (1 - k / 14) * 1.2) for k in range(15)], .012, CREAM(), None)


def s_perutz(S, T):
    """A cold room at night: the young scholar with round glasses lies on the floor with his nose at a block, a candle, a ruler; the shadow on the wall is longer than the block; he measures again; the ruler shakes; he looks up at us, white... wide eyed."""
    P.air("noir45", 1.1)
    _lab()
    p = Perutz()
    hb(O.WOOD(1), None, (.42, 3.9, .72), (.85, .45, .04), bevel=.02)
    for q in (-1, 1):
        cyl(O.WOOD(1), None, (.42 + q * .7, 3.9, .35), .05, .7)
    BL = hb(K.pbr("i_dice", (.20, .52, .42), .18, bump=.7, bscale=3, coat=.7), None, (.55, 3.85, .98), (.40, .18, .22), bevel=.03)
    RU = K.empty("rul", (0, 0, 0))
    hb(MUST(), RU, (0, 0, 0), (.42, .006, .032), bevel=0)
    for i in range(17):
        hb(INK(), RU, (-.40 + .05 * i, -.008, .014 if i % 4 else .008), (.003, .003, .012 if i % 4 else .020), bevel=0)
    cyl(CREAM(), None, (-.20, 3.75, .86), .035, .20)
    FL = ball(glow("i_flm", (1, .62, .18), 2.6), None, (-.20, 3.75, 1.01), (.018, .018, .042))
    cl = K.light("POINT", (-.18, 3.65, 1.12), 26, (1, .62, .26), .04)
    cl.visible_glossy = False
    z = D0.ziad()
    keylight(.85, (0, 3., 1.3))

    def anim(t, lt, u):
        fk = 1 + .12 * math.sin(17 * t) * math.sin(7.3 * t)
        cl.data.energy = 26 * fk
        FL.scale = (.018, .018, .042 * fk)
        k = ease(seg(u, .60, .72))
        sh = .008 * math.sin(40 * t) * seg(u, .4, .6)
        BL.scale = (S_[0], S_[1], S_[2] * (1 - .05 * u))
        p.put(t, (.78, 4.40, -.18), -.25, look=(lerp(-.3, 0, k), lerp(-.7, .1, k)), wide=lerp(1., 1.6, k), brow=lerp(.0, 1.2, k), a=(.12, -.44, 1.20), b=(-.42, -.40, 1.22 + sh), nod=lerp(.25, -.02, k), lean=lerp(.14, .02, k), blink=lt - .9 if u < .5 else 9)
        RU.location, RU.rotation_euler = (.55 + sh, 3.62, 1.08 - .02 * u + sh), (.1, sh * 4, 0)
        z.location = (-.98, 3.1, 0)
        zi(T, t, z, (.46, -.20, 1.12, .1, .7), (-.24, -.26, 1.0, -.1, .1), 1, yaw=.45, lean=.05, brows=.8, blink=lt - .8)
        dolly(u, (-.55, -1.05, 1.55), (.35, -.65, 1.40), (-.05, 3.9, 1.05), (.35, 3.9, 1.12), 27, (-.04, .04))
        return {}
    S_ = tuple(BL.scale)
    return anim


def s_spy(S, T):
    """The hunt: Burghi with a lamp crawls through the lab: looks under the lid of a pot, into a flask (one giant eye), behind the skeleton of a fish; catches somebody by the collar: his own coat on the hook, wearing his hat."""
    P.air("noir45", 1.05)
    _lab()
    hb(O.WOOD(1), None, (.3, 4.3, .80), (1.7, .40, .04), bevel=.02)
    gm = K.pbr("i_gl3", (.60, .78, .60), .05, coat=1., alpha=.22)
    FL = V.lathe("big", [(0, 0), (.22, .02), (.30, .16), (.28, .32), (.10, .46), (.09, .62), (.11, .64)], gm, None, n=60)
    FL.location, FL.visible_shadow = (-.35, 4.1, .84), False
    ew = ball(CREAM(), None, (0, 0, -9), (.20, .06, .20))
    ep = ball(INK(), None, (0, 0, -9), (.10, .05, .10))
    PT = V.lathe("pot", [(0, 0), (.18, 0), (.20, .05), (.19, .22), (.21, .23)], S0.TOM(), None, n=50)
    PT.location = (-1.0, 4.15, .84)
    LD = V.lathe("lid", [(.21, 0), (.20, .03), (.05, .07), (0, .07)], S0.TOM(), None, n=50)
    MS = K.empty("mou", (0, 0, 0))
    gm2 = K.pbr("i_mou", (.32, .27, .19), .9)
    ball(gm2, MS, (0, 0, .06), (.05, .07, .06))
    for q in (-1, 1):
        ball(gm2, MS, (q * .04, -.03, .13), (.03, .012, .03))
        ball(INK(), MS, (q * .02, -.067, .08), .009)
    b, ts = agent(hat_=False)
    CT = K.empty("coa", (1.05, 4.9, 0))
    V.lathe("coa", [(.30, .55), (.31, .58), (.24, 1.05), (.27, 1.35), (.14, 1.48), (0, 1.50)], TOBA(), CT, n=50, sy=.6)
    for q in (-1, 1):
        K.tube("coa", [(q * .22, 0, 1.36), (q * .33, -.03, 1.05), (q * .34, -.05, .78)], .075, TOBA(), CT)
    h2 = hat(CT, (0, 0, 1.62), .95)
    K.tube("hok", [(0, .5, 0), (0, .5, 2.0), (0, .1, 2.1), (0, 0, 1.95)], .025, O.WOOD(0), CT)
    lm = K.light("SPOT", (0, 0, 1.2), 260, (1, .84, .52), .06)
    lm.data.spot_size = .7
    TR = K.empty("trc", (0, 0, 0))
    cyl(O.BRASS(), TR, (0, 0, 0), .035, .20, (PI / 2, 0, 0))
    cyl(glow("i_blb", (1, .72, .34), 1.6), TR, (0, -.105, 0), .05, .02, (PI / 2, 0, 0))
    keylight(.75, (0, 2.8, 1.3))

    def anim(t, lt, u):
        a, c, e = ease(seg(u, .24, .32)), ease(seg(u, .52, .62)), seg(u, .72, .78)
        x = lerp(lerp(-1.25, -.40, a), .62, c)
        y = lerp(3.3, 3.35, a)
        s = math.sin(5 * t)
        LD.location, LD.rotation_euler = (-1.0 + .10 * seg(u, .06, .14), 4.12, 1.08 + .24 * seg(u, .06, .12) * (1 - a)), (0, .5 * seg(u, .06, .12) * (1 - a), 0)
        MS.location = (-1.0, 4.12, .92 + .16 * seg(u, .08, .13) * (1 - a))
        MS.rotation_euler = (0, .2 * s, 0)
        ey = a * (1 - seg(u, .50, .54))
        ew.location = (-.35, 4.02, 1.05) if ey > .5 else (0, 0, -9)
        ep.location = (-.35 + .06 * math.sin(4 * t), 3.96, 1.05 + .03 * math.sin(3 * t)) if ey > .5 else (0, 0, -9)
        by = lerp(y, 4.62, 0) + (1.15 if ey > .5 else 0)
        bu(T, t, lt, b, x if ey < .5 else -.36, by, lerp(.6, .55, c) * (0 if ey > .5 else 1), look=(lerp(-.3, .6, c), lerp(-.2, .1, c)), wide=lerp(.8, 1.5, e), brow=lerp(-.7, 1.1, e), tilt=.08 * s, nod=.05, arms=(lerp(1.4, 2.0, e), 1.6), blink=9)
        ts.put(t, .8 * e)
        TR.location, TR.rotation_euler = (x + .10, by - .52, 1.05), (0, 0, lerp(.0, .75, c))
        lm.location = (x + .10, by - .5, 1.1)
        tg = Vector((lerp(lerp(-1.0, -.35, a), 1.05, c) + .1 * s, 4.9, lerp(1.0, 1.35, c)))
        lm.rotation_euler = (tg - Vector(lm.location)).to_track_quat("-Z", "Y").to_euler()
        CT.rotation_euler = (0, .10 * e * math.sin(6 * t), .2 * e)
        dolly(u, (-.45, -.65, 1.40), (.35, -.75, 1.45), (-.65, 4.0, 1.12), (.42, 4.0, 1.22), 27, (-.04, .04))
        return {}
    return anim


def s_chairs(S, T):
    """Two chairs, a board of ice on them, nothing else; Perutz sits down before it on a stool, crosses his legs, takes out a thermos; the clock above; Ziad pulls the ends of the light cord: day, night, day, night."""
    P.air("cold45", 1.05)
    _lab()
    _chair((-.40, 4.3, 0), .15)
    _chair((1.00, 4.3, 0), -.15)
    bd = _board()
    p = Perutz(.88)
    cyl(O.WOOD(1), None, (-1.35, 4.0, .40), .20, .05, n=40)
    for a in range(3):
        K.tube("stl", [(-1.35 + .12 * math.cos(2.1 * a), 4 + .12 * math.sin(2.1 * a), .40), (-1.35 + .18 * math.cos(2.1 * a), 4 + .18 * math.sin(2.1 * a), 0)], .022, O.WOOD(1), None)
    CP = K.empty("cup", (0, 0, 0))
    V.lathe("cup", [(0, .01), (.05, .01), (.065, .11), (.06, .11), (.045, .02)], S0.TOM(), CP, n=36)
    SM = Puffs(6, (.80, .84, .66), .06)
    CK = K.empty("clk", (.30, 6.5, 2.75))
    cyl(O.WOOD(1), CK, (0, 0, 0), .40, .06, (PI / 2, 0, 0), n=60)
    cyl(CREAM(), CK, (0, -.04, 0), .34, .02, (PI / 2, 0, 0), n=60)
    for i in range(12):
        ball(INK(), CK, (.28 * math.sin(i * PI / 6), -.055, .28 * math.cos(i * PI / 6)), .014)
    HA = [K.empty("hnd", (0, -.06 - .01 * i, 0), CK) for i in range(2)]
    hb(INK(), HA[0], (0, 0, .12), (.012, .004, .12), bevel=0)
    hb(S0.TOM(), HA[1], (0, 0, .08), (.016, .004, .08), bevel=0)
    lp = K.light("POINT", (.3, 3.6, 2.6), 90, (1, .80, .48), .2)
    lp.visible_glossy = False
    z = D0.ziad()
    keylight(.95, (0, 2.9, 1.3))

    def anim(t, lt, u):
        q = seg(u, .45, 1)
        bd(-.58, 1.18, 4.25, .60, .03 * q)
        HA[0].rotation_euler, HA[1].rotation_euler = (0, 2 * lt + 40 * q * q, 0), (0, (2 * lt + 40 * q * q) / 12, 0)
        d = .5 + .5 * math.cos(2 * PI * 3 * q)
        lp.data.energy = lerp(14, 90, d)
        p.put(t, (-1.35, 4.05, -.24), .55, look=(.5, -.4), wide=.9, brow=.2, turn=.25, a=(.24, -.36, 1.16), b=(-.10, -.34, .92), nod=.08, blink=lt - .9 if u < .5 else (lt * 1.7) % 2.2 - .4)
        CP.location = (-.98, 3.76, .88)
        SM.put(t, (-.98, 3.76, 1.02), (.02, 0, .3), .035)
        g = ease(seg(u, .10, .22))
        z.location = (.32, 5.15, 0)
        zi(T, t, z, (lerp(.30, .44, g), -.30, lerp(1.0, 1.10, g), .2, .7), (lerp(-.30, -.44, g), -.30, lerp(1.0, 1.10, g), -.2, .7), 1, yaw=-.2 * math.sin(2 * t), pitch=.08, brows=.9, blink=lt - .8)
        dolly(u, (.55, -.95, 1.45), (-.05, -.65, 1.35), (.05, 4.4, 1.12), (.05, 4.4, 1.05), 27, (.04, -.03))
        return {}
    return anim


def s_cheese(S, T):
    """The board hangs through like a hammock; Burghi runs a cheese slicer over it, puts holes in, a mouse with a napkin already lies in it swinging; the board touches the floor; Burghi licks his finger."""
    P.air("warm45", 1.1)
    _lab()
    _chair((-.62, 3.9, 0), .15)
    _chair((1.12, 3.9, 0), -.15)
    bd = _board(40, .24, .065)
    MS = K.empty("mou", (0, 0, 0))
    gm2 = K.pbr("i_mou", (.32, .27, .19), .9)
    ball(gm2, MS, (0, 0, .10), (.17, .10, .09))
    ball(gm2, MS, (-.20, -.01, .17), (.10, .085, .08))
    for q in (-1, 1):
        ball(gm2, MS, (-.18, q * .07 - .02, .27), (.055, .02, .055))
    ball(INK(), MS, (-.305, -.02, .16), .018)
    for q in (-1, 1):
        ball(INK(), MS, (-.265, -.055 + .06 * (q > 0) , .20), .013)
    K.tube("mou", [(.15, 0, .08), (.28, .02, .05), (.36, .0, .14), (.44, 0, .10)], .014, S0.TOM(), MS)
    hb(CREAM(), MS, (-.13, -.095, .10), (.05, .012, .06), (.2, 0, 0), .005)
    CH = [K.prim("cone", "chs", MUST(), None, loc=(0, 0, 0), rot=(PI / 2, 0, 0), radius1=.16, radius2=.16, depth=.13, vertices=3) for _ in range(1)]
    b, ts = agent()
    PK = K.empty("fok", (0, 0, 0))
    cyl(O.BRASS(), PK, (0, 0, -.10), .014, .36)
    hb(O.BRASS(), PK, (0, 0, .10), (.05, .008, .025), bevel=.005)
    for i in range(4):
        cyl(O.BRASS(), PK, (-.042 + .028 * i, 0, .18), .007, .14)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .85))
        sw = .05 * math.sin(2.6 * t) * k
        sg = lerp(.05, .50, k)
        bd(-.82 + .10 * k, 1.32 - .10 * k, 3.9, .60, sg)
        zc = .60 - sg + .065
        MS.location, MS.rotation_euler = (.22 + sw, 3.86, zc), (0, .12 + sw, 0)
        CH[0].location = (.60 + sw, 3.80, zc + .16)
        s = math.sin(6 * t)
        bu(T, t, lt, b, -.92 + .22 * k, 3.05, .75, look=(.6, -.5), wide=lerp(1., 1.5, seg(u, .1, .3)), brow=1., tilt=.06 * math.sin(2 * t), nod=.10, arms=(1.6 - .2 * k + .1 * s, 2.0), blink=lt - 1.2)
        ts.put(t, 0)
        PK.location, PK.rotation_euler = (-.36 + .22 * k, 2.82, 1.0 - .10 * k + .05 * s), (.2, 1.1, 0)
        dolly(u, (.45, -1.05, 1.25), (.05, -.85, 1.05), (.05, 3.8, .92), (.05, 3.8, .82), 27, (.05, -.04))
        return {}
    return anim


def s_creep(S, T):
    """A race: a snail with a number against a tongue of ice; start gun; the snail walks out of the picture, comes back with an ice... a leaf, reads; the ice has moved one finger; Ziad with a stop watch and grey beard still counts."""
    P.air("sun44", 1.05)
    hb(K.pbr("i_trk2", (.42, .17, .055), .95, bump=1., bscale=30), None, (0, 5, -.05), (6, 5, .05), bevel=0)
    for i in range(4):
        hb(CREAM(), None, (0, 2.95 + .62 * i, .002), (6, .012, .003), bevel=0)
    for i in range(10):
        for j in range(2):
            hb((CREAM(), INK())[(i + j) % 2], None, (-1.42 + .11 * j, 2.99 + .115 * i, .004), (.055, .057, .003), bevel=0)
    dm = K.pbr("i_dice", (.20, .52, .42), .18, bump=.7, bscale=3, coat=.7)
    n, k_ = 40, 16
    IC = K.mesh("tng", np.zeros((n * k_, 3)), OK.grid(n, k_), dm, None)
    IE = K.empty("ice", (0, 0, 0))
    ey = Eyes(IE, (0, 0, 0), 1.15, .105, None, None, (0, 0, .75))
    SN = K.empty("sna", (0, 0, 0))
    bm = K.pbr("i_snb", (.55, .36, .16), .4, coat=.6)
    K.tube("sna", [(-.34, 0, .03), (-.10, 0, .06), (.16, 0, .07), (.30, 0, .14), (.36, 0, .28)], .075, bm, SN, [.3, 1, 1.1, 1, .95])
    ball(bm, SN, (.37, 0, .32), (.085, .075, .08))
    K.tube("snh", [(-.05 + (.20 - .032 * a) * math.cos(a * 1.0 + 3.6), 0, .27 + (.20 - .032 * a) * math.sin(a * 1.0 + 3.6)) for a in np.linspace(0, 5.6, 40)], .10, S0.TOM(), SN, [float(f) for f in np.linspace(1.15, .4, 40)])
    for q in (-1, 1):
        K.tube("sna", [(.38, q * .03, .37), (.42, q * .05, .52)], .012, bm, SN)
        ball(CREAM(), SN, (.42, q * .05, .54), .038)
        ball(INK(), SN, (.445, q * .05 - .018, .545), .018)
    hb(CREAM(), SN, (-.05, -.115, .27), (.075, .006, .075), bevel=.004)
    U.number("7", .10, INK(), SN, (-.05, -.128, .27), (PI / 2, 0, 0), ext=.002)
    LF = K.empty("lef", (0, 0, 0))
    ball(K.pbr("i_lef", (.09, .28, .035), .5), LF, (0, 0, 0), (.13, .012, .09))
    z = D0.ziad()
    BD = K.empty("bea", (0, 0, 0))
    r = random.Random(2)
    for i in range(16):
        q = (i % 8) / 7 * 2 - 1
        K.prim("cone", "bea", CREAM(), BD, loc=(.075 * q, -.01 - .02 * (1 - q * q), -.09 - .06 * (1 - q * q)), rot=(PI, 0, 0), radius1=.032, radius2=.004, depth=.17 + .10 * (1 - q * q), vertices=8)
    WT = K.empty("wat", (0, 0, 0))
    cyl(O.BRASS(), WT, (0, 0, 0), .075, .03, (PI / 2, 0, 0), n=40)
    cyl(CREAM(), WT, (0, -.018, 0), .062, .01, (PI / 2, 0, 0), n=40)
    cyl(O.BRASS(), WT, (0, 0, .09), .015, .04)
    WH = hb(INK(), WT, (0, -.026, .02), (.004, .002, .028), bevel=0)
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        x1 = -1.32 + .10 * u
        a = np.linspace(-1, 1, n)
        P_ = []
        for j in range(k_):
            f = j / (k_ - 1)
            xx = x1 - 2.6 * f ** 1.6 - .25 * a ** 2 * (1 - f)
            h = .82 * np.sin(PI / 2 * min(1, f * 2.4)) ** .7 * np.sqrt(np.maximum(0, 1 - .85 * a ** 2)) * (1 + .05 * np.sin(9 * a + 4 * f))
            P_.append(np.stack([xx, 3.95 + .72 * a, h + .004], -1))
        A.put(IC, np.concatenate(P_))
        IE.location = (x1 - .30, 3.52, .62)
        ey.put(look=(.6, .0 + .3 * math.sin(t)), wide=.75, blink=(lt * .8) % 2 - .6, brow=-.4)
        if u < .42:
            sx, d = lerp(-1.05, 2.9, (u / .42) ** 1.3), 1
        else:
            sx, d = lerp(2.9, .15, ease(seg(u, .46, .80))), -1
        SN.location, SN.rotation_euler = (sx, 3.28, .0), (0, 0, 0 if d > 0 else PI)
        SN.scale = (1 + .06 * math.sin(9 * t), 1, 1 - .05 * math.sin(9 * t))
        LF.location, LF.rotation_euler = ((sx - .45, 3.2, .42) if d < 0 else (0, 0, -9)), (0, .4 + .1 * math.sin(4 * t), 0)
        z.location = (.75, 4.35, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.16, -.34, 1.30, -.2, .6), 1, yaw=-.15, pitch=.10, tilt=.04 * math.sin(t), brows=lerp(1., .2, u), blink=lt - .8)
        WT.location = (.57, 3.93, 1.38)
        WH.rotation_euler = (0, 6 * lt, 0)
        g = ease(seg(u, .50, .60))
        bpy.context.view_layer.update()
        BD.location, BD.scale = (.72, 4.13, 1.50), (max(.001, g),) * 3
        dolly(u, (.55, -.95, 1.25), (-.05, -1.05, 1.20), (.0, 3.9, .82), (-.05, 3.9, .85), 26, (.05, -.04))
        return {}
    return anim


def s_glacier(S, T):
    """A whole valley: between white peaks a river of ice flows, years in seconds: its stripes bend like syrup, it carries a red... coral hut, a signpost and Burghi in a deck chair on its back past the firs, who wave."""
    P.air("cold45", 1.3)
    alps(3, (15, 24), 7.)
    n, m_ = 60, 60
    x = np.linspace(-1, 1, n)
    y = np.linspace(1.2, 15, m_)
    X, Y = np.meshgrid(x, y)
    cx = .55 * np.sin(.42 * Y)
    W = .95 + .06 * Y
    H = .03 * (Y - 1.2) ** 1.35
    XX = cx + W * X
    ZZ = H + .16 * (1 - X ** 2) - .10
    dm = [K.pbr("i_dice", (.20, .52, .42), .18, bump=.7, bscale=3, coat=.7), WICE()]
    K.mesh("gla", np.stack([XX, Y, ZZ], -1).reshape(-1, 3), OK.grid(n, m_), dm[1], None)
    gr = K.pbr("i_rok", (.16, .15, .105), .95, bump=1.6, bscale=5, col2=(.23, .22, .15), cscale=3)
    for q in (-1, 1):
        Xs = np.linspace(0, 1, 24)
        A_, B_ = np.meshgrid(Xs, y)
        c2 = .55 * np.sin(.42 * B_) + q * (.93 + .06 * B_)
        K.mesh("bnk", np.stack([c2 + q * 5 * A_, B_, .03 * (B_ - 1.2) ** 1.35 - .10 + 1.9 * A_ ** .8 + .12 * np.sin(5 * A_ + 2 * B_)], -1).reshape(-1, 3)[:, :], OK.grid(24, m_), gr, None)
    BN = []
    for i in range(14):
        BN.append(K.mesh("bnd", np.zeros((40 * 2, 3)), OK.grid(40, 2), dm[0], None))
    def P0(a, yy):
        c = .55 * math.sin(.42 * yy)
        w = .95 + .06 * yy
        return Vector((c + w * a, yy, .03 * max(0, yy - 1.2) ** 1.35 + .16 * (1 - a * a) - .10))
    r = random.Random(4)
    for i in range(26):
        q = r.choice((-1, 1))
        yy = r.uniform(4, 13)
        a = r.uniform(.05, .5)
        fir((.55 * math.sin(.42 * yy) + q * (.93 + .06 * yy + 5 * a), yy, .03 * (yy - 1.2) ** 1.35 - .15 + 1.9 * a ** .8), r.uniform(.6, 1.2))
    HU = K.empty("hut", (0, 0, 0))
    hb(S0.TOM(), HU, (0, 0, .20), (.24, .20, .20), bevel=.01)
    K.mesh("rof", np.array([(-.30, -.26, .38), (.30, -.26, .38), (0, -.26, .62), (-.30, .26, .38), (.30, .26, .38), (0, .26, .62)]), [(0, 1, 2), (0, 2, 5, 3), (1, 4, 5, 2)], O.WOOD(0), HU)
    hb(CREAM(), HU, (0, -.205, .15), (.06, .01, .13), bevel=0)
    DC = K.empty("dck", (0, 0, 0))
    hb(MUST(), DC, (0, .16, .42), (.24, .02, .30), (-.55, 0, 0), .005)
    hb(MUST(), DC, (0, -.12, .16), (.24, .20, .02), (0, 0, 0), .005)
    for q in (-1, 1):
        K.tube("dck", [(q * .26, -.32, .0), (q * .26, .32, .72)], .016, O.WOOD(1), DC)
        K.tube("dck", [(q * .26, .30, .0), (q * .26, -.30, .22)], .016, O.WOOD(1), DC)
    b, ts = agent()
    CL = Puffs(16, (.86, .90, .74), .5)
    keylight(1.1, (0, 3., 1.3))

    def anim(t, lt, u):
        s = .55 * lt
        aa = np.linspace(-.98, .98, 40)
        for i, o in enumerate(BN):
            base = 1.4 + ((i * 1.0 - s * 1.0) % 14)
            y_ = base + 1.1 * aa ** 2 + .1
            P1 = np.array([P0(a, yy) for a, yy in zip(aa, y_)]) + np.array([0, 0, .012])
            P2 = np.array([P0(a, yy + .16) for a, yy in zip(aa, y_)]) + np.array([0, 0, .012])
            A.put(o, np.concatenate([P1, P2]))
        p = P0(.32, lerp(9.5, 6.6, u))
        HU.location, HU.rotation_euler = p, (.05, .04 * math.sin(2 * t), .3)
        yb = lerp(4.6, 3.0, u)
        p = P0(-.05, yb)
        DC.location = p
        bu(T, t, lt, b, p.x, p.y - .02, .15, z=p.z + .10, look=(.3 * math.sin(1.4 * t), .1), wide=1.0 + .3 * seg(u, .1, .3), brow=.9, tilt=.08 * math.sin(1.2 * t), nod=-.08, arms=(2.3, 1.2 + .5 * abs(math.sin(4 * t))), blink=lt - 1.)
        ts.put(t, 0)
        dolly(u, (.55, -1.55, 2.15), (.15, -1.05, 1.75), (.25, 5.5, .92), (.20, 5., .85), 25, (.05, -.05))
        return {}
    return anim


def s_sag(S, T):
    """The proud ship at anchor lets herself go: the back sinks, belly out, cheeks hang, a long yawn, the planes slide together to the middle in a heap; a gull on the bow lies down too; Ziad makes the curve with both hands."""
    P.air("sea45", 1.15)
    sea = Sea()
    SH = Ship(True, 7, True, "shs")
    Z3 = [ball(CREAM(), None, (0, 0, -9), .05) for _ in range(3)]
    z = D0.ziad()
    rb = rowboat((0, 0, 0), 0, 1., (.62, .15, .055))
    keylight(1.15, (0, 3., 1.3))

    def anim(t, lt, u):
        sea.put(t)
        w = .04 * math.sin(1.1 * t)
        k = ease(seg(u, .12, .88))
        y = math.sin(PI * seg(u, .30, .72))
        SH.put(t, (.85, 6.2, -.05 + w - .10 * k), .75, .62, look=(-.3, .4 - .8 * k), wide=lerp(1.05, .40, k), brow=lerp(.6, -.5, k), jaw=.15 + .75 * y, blink=lt - .9 if u < .3 else 9, sag=1.0 * k)
        for i, o in enumerate(Z3):
            f = (.45 * t + i / 3) % 1
            o.location, o.scale = ((.15 + .5 * f, 4.6, 1.9 + .8 * f) if u > .72 else (0, 0, -9)), (.4 + f,) * 3
        rb.location, rb.rotation_euler = (-1.05, 3.35, .02 + w), (0, .05 * math.sin(1.4 * t), .9)
        z.location = (-1.02, 3.3, .10 + w)
        zi(T, t, z, (lerp(.30, .52, k), -.26, lerp(1.12, 1.22, k), .2, .7), (lerp(-.30, -.48, k), -.26, lerp(1.12, 1.22, k), -.2, .7), 1, yaw=.45, pitch=.06 * k, tilt=.06 * math.sin(2 * t), brows=lerp(1., .3, k), blink=lt - .8)
        dolly(u, (-.65, -1.55, 1.55), (.05, -1.35, 1.45), (.05, 5, 1.12), (.12, 5, 1.05), 26, (-.05, .05))
        return {}
    return anim


def s_corset(S, T):
    """A corset for a ship: Burghi stands with his wheel against her flank, laces as thick as ropes over his shoulder, pulls, her belly goes in, her eyes come out; one eyelet flies off, another; the lace whips; he rolls backwards out of the picture."""
    P.air("sea45", 1.2)
    hb(O.WOOD(1), None, (0, 3.0, -.05), (5, 1.4, .05), bevel=0)
    for i in range(20):
        hb(O.WOOD(i % 3), None, (-3.3 + .35 * i, 3.0, .004), (.17, 1.4, .006), bevel=0)
    SH = Ship(True, 0, True, "shc")
    n, k_ = 40, 6
    CO = K.mesh("cst", np.zeros((n * k_, 3)), OK.grid(n, k_), S0.TOM(), None)
    CO.modifiers.new("s", "SOLIDIFY").thickness = .02
    EY = [ring(O.BRASS(), None, (0, 0, 0), .05, .015, (PI / 2, 0, 0)) for _ in range(10)]
    LC = K.tube("lac", [(0, 0, 0)] * 12, .020, CREAM(), None)
    TW = K.tube("lac", [(0, 0, 0)] * 10, .024, CREAM(), None)
    b, ts = agent()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .05, .62))
        pop = seg(u, .70, .74)
        s = .02 * math.sin(26 * t) * k * (1 - pop)
        SH.put(t, (1.75, 6.0, .10), 1.15, .60, look=(-.5, .2), wide=lerp(.6, 1.7, k * (1 - .6 * pop)), brow=lerp(-.4, 1.2, k), jaw=.2 + .3 * k, sag=.9 * (1 - k) + .9 * pop, blink=9)
        bl = lerp(.32, .02, k) + .36 * pop
        a = np.linspace(-1, 1, n)
        P_ = []
        for j in range(k_):
            f = j / (k_ - 1)
            zz = .22 + 1.05 * f
            P_.append(np.stack([.42 + .78 * a * (1 - .15 * k * math.sin(PI * f)), 4.55 - bl * math.sin(PI * f) * (1 - .55 * a ** 2) + .25 * a ** 2, 0 * a + zz], -1))
        A.put(CO, np.concatenate(P_))
        E = []
        for i in range(10):
            q, j = (-1 if i % 2 else 1), i // 2
            f = (j + .5) / 5
            gp = lerp(.24, .09, k) + .2 * pop
            E.append(Vector((.42 + q * gp, 4.50 - bl * math.sin(PI * f), .22 + 1.05 * f)))
        d = max(0, u - .70) * lt / max(u, 1e-6)
        for i, o in enumerate(EY):
            o.location = E[i] if d <= 0 or i % 3 else E[i] + Vector((.8 * (i - 4) * d * .5, -2.2 * d, 2.4 * d - 4.9 * d * d))
        A.pts(LC, [E[i] + Vector((0, -.03, 0)) for i in (0, 3, 4, 7, 8, 9, 6, 5, 2, 1)] + [E[1] + Vector((-.05, -.06, -.02)), E[1] + Vector((-.10, -.08, -.03))])
        x = lerp(-.45, -.85, k) - 2.4 * ease(seg(u, .74, .98))
        h = Vector((x + .36, 2.86, .98))
        g = E[1] + Vector((-.10, -.08, -.03))
        A.pts(TW, [g.lerp(h, i / 9) + Vector((0, 0, -.35 * pop * math.sin(PI * i / 9) + .03 * math.sin(30 * t + i) * k * (1 - pop))) for i in range(10)])
        bu(T, t, lt, b, x + s, 3.05, .55, look=(.6, .2), wide=1.1 + .4 * pop, brow=lerp(-.8, 1.2, pop), tilt=lerp(-.26, -.45 * math.cos(9 * d), pop) * k, arms=(1.7 + s, 1.75 + s), blink=lt - .7)
        ts.put(t, pop)
        dolly(u, (.45, -1.15, 1.45), (-.25, -1.25, 1.40), (.15, 4.2, 1.05), (-.05, 4.2, 1.05), 26, (.05, -.05))
        return {}
    return anim


def s_cold(S, T):
    """A thermometer as high as a mast: the coral column runs down, past zero, down: sixteen strokes tick tick; frost climbs over everything; the ship shoots up straight as a soldier, scarf round her tower, chin up; Ziad's breath freezes and falls down as a block."""
    P.air("cold45", 1.25)
    sea = Sea()
    SH = Ship(True, 5, True, "shd")
    TH = K.empty("thm", (.92, 3.6, 0))
    hb(O.WOOD(2), TH, (0, .04, 1.28), (.20, .03, 1.15), bevel=.05)
    cyl(K.pbr("i_gla", (.80, .84, .62), .03, coat=1., alpha=.25), TH, (0, -.03, 1.36), .045, 1.8)
    ball(S0.TOM(), TH, (0, -.04, .36), .11)
    CO = cyl(S0.TOM(), TH, (0, -.03, 1.), .030, 1.)
    for i in range(27):
        zz = 2.15 - .06 * i
        hb(INK(), TH, (.10, -.0, zz), (.055 if i % 5 == 0 else .03, .004, .006), bevel=0)
    hb(S0.TOM(), TH, (-.11, -.0, 2.15 - .06 * 9), (.05, .004, .012), bevel=0)
    NB = U.number("-16", .16, INK(), TH, (-.115, -.005, 2.15 - .06 * 25), (PI / 2, 0, 0), ext=.004)
    r = random.Random(4)
    fm = K.pbr("i_frs", (.70, .78, .60), .5, sss=.3, bump=1., bscale=20)
    FR = []
    for i in range(130):
        zz = r.uniform(.15, 2.4)
        q = r.choice((-1, 1))
        o = K.prim("cone", "fro", fm, TH, loc=(q * r.uniform(.16, .23), -.0, zz), rot=(PI / 2 + r.uniform(-.8, .8), q * r.uniform(-.2, .9), 0), radius1=.022, radius2=.002, depth=.13, vertices=6)
        FR.append((o, (2.4 - zz) / 2.4 * .5 + .12 * r.random()))
    BR = Puffs(8, (.72, .80, .62), .08)
    BK = block(None, (0, 0, -9), (.09, .08, .08))
    z = D0.ziad()
    keylight(1.15, (0, 3., 1.3))

    def anim(t, lt, u):
        sea.put(t)
        k = ease(seg(u, .10, .62))
        top = lerp(2.05, 2.15 - .06 * 25, k)
        CO.scale = (CO.scale[0], CO.scale[1], max(.01, (top - .36)) * Q)
        CO.location = (0, -.03, (.36 + top) / 2)
        for o, q in FR:
            o.scale = (max(.001, ease(seg(u, q + .18, q + .28))),) * 3
        g = ease(seg(u, .40, .60)) + .10 * math.sin(16 * u) * seg(u, .55, .6) * (1 - seg(u, .6, .8))
        SH.put(t, (-.55, 6.8, -.05), .45, .60, look=(.2, lerp(-.5, .3, g)), wide=lerp(.5, 1.15, g), brow=lerp(-.5, .9, g), jaw=.15, sag=max(-.12, .9 * (1 - g)), blink=lt - 1.9, pitch=-.03 * g)
        sh = .010 * math.sin(44 * t) * k
        z.location = (.05 + sh, 3.25, 0)
        zi(T, t, z, (lerp(.52, .20, seg(u, .62, .72)), -.24, lerp(1.45 - .5 * k, 1.12, seg(u, .62, .72)), .2, .6), (-.20 - .06 * (1 - k), -.30, lerp(1.0, 1.10, k), -.1, .3), 1, yaw=lerp(.45, -.1, seg(u, .62, .72)), brows=.9, blink=lt - .8)
        BR.put(t, (.0, 2.85, 1.50), (-.1, -.12, .10), .05 * (u < .74) + .001)
        d = max(0, u - .74) * lt / max(u, 1e-6)
        BK.location = (-.10, 2.75, max(.08, 1.50 - 4.9 * d * d)) if d > 0 else (0, 0, -9)
        BK.rotation_euler = (min(1.5, 3 * d) * 0, 0, .3)
        dolly(u, (-.35, -1.25, 1.55), (.35, -1.15, 1.40), (.25, 4.2, 1.25), (.22, 4.2, 1.10), 26, (-.05, .04))
        return {}
    Q = CO.scale[2] / 1.0
    return anim
