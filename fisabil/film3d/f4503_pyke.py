"""FILM 45, scene 3: the man whose ideas never end.

Lines: 0 Z that is what they said about Pyke! a man whose ideas never end! | 1 B and what did he send in this fat envelope? | 2 Z a secret letter from New York... with one idea in it! | 3 B let me read... a ship... of ice?! | 4 Z yes! the northern sea is full of it... and for free! | 5 B and iron needs furnaces! | 6 Z but ice... needs one out of a hundred of that energy! | 7 B and in summer?! the ship will become juice! | 8 Z that is the question, agent zero!"""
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
SOURCES = [(0, 0, "Wikipedia"), (2, 2, "Wikipedia"), (6, 6, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_ideas)), dict(t0=w(1) - .3, f=live(s_fat)), dict(t0=w(2) - .3, f=live(s_bag)), dict(t0=w(3) - .3, f=live(s_read)),
            dict(t0=w(4) - .3, f=live(s_free)), dict(t0=w(5) - .3, f=live(s_furnace)), dict(t0=w(6) - .3, f=live(s_scale)), dict(t0=w(7) - .3, f=live(s_juice)),
            dict(t0=w(8) - .3, f=live(s_question))]


class Pyke:
    """The man with the ideas: long narrow face, goatee, round glasses, hair like a storm, hat too small. About 1.55 high. put(t, loc, yaw, look, wide, brow, a, b, talk, tilt, blink)"""

    def __init__(self, s=1.):
        self.f = f = Z.folk("curator", (0, 0, 0), 0, s)
        m = K.pbr("i_pkh", (.10, .065, .035), .95, bump=1.6, bscale=30)
        r = random.Random(3)
        for i in range(16):
            a = -PI * .1 + i * PI * 1.2 / 15
            ball(m, f.H, (.24 * math.cos(a), .06, .16 + .20 * math.sin(a)), (r.uniform(.05, .09), .10, r.uniform(.05, .09)))
        K.prim("cone", "pkg", m, f.H, loc=(0, -.185, -.205), rot=(PI - .25, 0, 0), radius1=.075, radius2=.008, depth=.20, vertices=20)
        for q in (-1, 1):
            ring(O.BRASS(), f.H, (q * .085, -.262, .055), .080, .009, (PI / 2, 0, 0))
        hat(f.H, (.03, .03, .36), .50, LEATHER())

    def put(self, t, loc=(0, 3, 0), yaw=0., look=(0, 0), wide=1.1, brow=.5, a=(.34, -.3, 1.), b=(-.34, -.3, 1.), talk=.4, tilt=0., blink=9., bob=.01, turn=0.):
        self.f.R.location, self.f.R.rotation_euler = loc, (0, 0, yaw)
        self.f.pose(t, look=look, wide=wide, brow=brow, yaw=turn, nod=0, tilt=tilt, lean=0, talk=talk * abs(math.sin(8 * t)), blink=blink, a=a, b=b, bob=bob)


def _env(s=1.):
    """A fat envelope with a seal. Returns its empty; .36 wide."""
    E = K.empty("env", (0, 0, 0))
    E.scale = (s,) * 3
    hb(K.pbr("i_ppr", (.42, .26, .11), .85, bump=.6, bscale=18), E, (0, 0, 0), (.36, .09, .25), bevel=.05)
    K.tube("env", [(-.35, -.093, .22), (0, -.115, -.02), (.35, -.093, .22)], .008, LEATHER(), E)
    ball(S0.TOM(), E, (0, -.112, -.03), (.055, .018, .055))
    hb(CREAM(), E, (.25, -.095, .16), (.055, .004, .055), bevel=.002)
    return E


def s_ideas(S, T):
    """A study full to the ceiling with paper: out of Pyke's hat pops one idea after the other as a small toy on a spring: a pedal sledge, an umbrella with a motor, a bridge of bread; he catches them, throws them over his shoulder; Ziad ducks."""
    P.air("warm45", 1.1)
    hb(O.WOOD(1), None, (0, 3.6, -.05), (4, 2.6, .05), bevel=0)
    hb(TOBA(), None, (0, 5.6, 1.7), (4, .05, 1.9), bevel=0)
    r = random.Random(6)
    for i in range(12):
        x, y = r.choice((-1, 1)) * r.uniform(1.2, 2.7), r.uniform(4.2, 5.3)
        for j in range(r.randrange(8, 20)):
            hb((CREAM(), O.WOOD(2), LEATHER(), PETR())[r.randrange(4)], None, (x + r.uniform(-.03, .03), y, .05 + .085 * j), (.22, .16, .038), (0, 0, r.uniform(-.3, .3)), .008)
    p = Pyke(1.)
    ID = []
    for i in range(6):
        E = K.empty("ide", (0, 0, -9))
        k = i % 3
        if k == 0:
            for q in (-1, 1):
                K.tube("ide", [(-.20, q * .07, 0), (.14, q * .07, 0), (.20, q * .07, .06)], .012, O.WOOD(1), E)
            hb(MUST(), E, (-.02, 0, .06), (.13, .08, .015), bevel=.005)
            ring(O.BRASS(), E, (.10, -.02, .13), .05, .008, (PI / 2, 0, 0))
        elif k == 1:
            V.lathe("ide", [(.20, 0), (.17, .07), (.09, .12), (0, .135)], S0.TOM(), E, n=16)
            cyl(O.WOOD(0), E, (0, 0, -.06), .010, .26)
            cyl(INK(), E, (0, 0, -.20), .035, .06)
        else:
            K.tube("ide", [(.22 * math.cos(a), 0, .14 * math.sin(a)) for a in np.linspace(0, PI, 12)], .045, K.pbr("i_brd2", (.52, .27, .080), .8, bump=1., bscale=9, col2=(.68, .43, .16), cscale=2), E)
        ID.append((E, i / 6, r.uniform(-1, 1)))
    z = D0.ziad()
    keylight(1.2, (0, 2.9, 1.4))

    def anim(t, lt, u):
        w = math.sin(7 * t)
        p.put(t, (.45, 3.4, .0), -.10, look=(.6 * w, .5), wide=1.25, brow=.9, a=(.40, -.25, 1.25 + .20 * w), b=(-.40, -.25, 1.25 - .20 * w), tilt=.06 * w, talk=.6, blink=lt - 1.)
        for E, f0, v in ID:
            f = (.42 * lt + f0) % 1
            E.location = (.45 + .75 * v * f * 2, 3.38 - .35 * f, 1.72 + 1.9 * f - 2.3 * f * f)
            q = min(1, 6 * f) * min(1, 8 * (1 - f))
            E.scale = (q + .001,) * 3
            E.rotation_euler = (2 * f * v, 5 * f * v, 6 * f)
        d = .16 * max(0, math.sin(5.2 * t))
        z.location = (-.95, 2.95, -d)
        zi(T, t, z, (.30, -.22, 1.36 + .1 * d, .1, .6), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45, pitch=-.05 + .5 * d, brows=.9, blink=lt - .8)
        dolly(u, (-.35, -1.05, 1.35), (.25, -.75, 1.45), (-.10, 3.4, 1.18), (-.05, 3.4, 1.22), 27, (-.05, .05))
        return {}
    return anim


def s_fat(S, T):
    """The envelope arrives alone: it squeezes itself through a letter slit, thick as a pillow, plop! the postal scale under it flips over; Burghi lifts it with both claws, holds it to a lamp, to his ear, smells at it."""
    P.air("warm45", 1.1)
    hb(TOBA(), None, (0, 4.6, 1.7), (4, .05, 1.9), bevel=0)
    hb(O.WOOD(1), None, (0, 3.2, -.05), (4, 2., .05), bevel=0)
    hb(O.WOOD(0), None, (-.95, 4.52, 1.05), (.62, .04, 1.05), bevel=.02)
    hb(O.BRASS(), None, (-.95, 4.46, 1.20), (.36, .02, .10), bevel=.01)
    hb(INK(), None, (-.95, 4.44, 1.20), (.29, .02, .045), bevel=0)
    E = _env(.92)
    cyl(O.BRASS(), None, (-.95, 3.95, .30), .20, .55, n=40)
    PN = cyl(O.BRASS(), None, (-.95, 3.95, .62), .30, .03, n=50)
    ring(O.BRASS(), None, (-.95, 3.74, .34), .12, .015, (PI / 2, 0, 0))
    ND = hb(S0.TOM(), None, (-.95, 3.73, .34), (.006, .004, .09), bevel=0)
    b, ts = agent()
    keylight(1.2, (0, 2.8, 1.4))

    def anim(t, lt, u):
        k, f = ease(seg(u, .02, .26)), seg(u, .26, .33)
        g = ease(seg(u, .42, .56))
        a = Vector((-.95, lerp(4.75, 3.98, k), lerp(1.20, .86, f * f)))
        w = math.sin(9 * t)
        c = Vector((-.02, 2.42, 1.10 + .03 * w))
        E.location = a.lerp(c, g) + Vector((0, 0, .25 * math.sin(PI * g)))
        sq = 1 - .75 * (1 - k)
        E.scale = (.92 * (.8 + .2 * k), .92, .92 * max(.2, sq) * (1 - .25 * math.sin(PI * seg(u, .33, .42))))
        E.rotation_euler = (0, .25 * w * g * (u > .6), 0)
        d = seg(u, .33, .36)
        PN.location.z = .62 - .10 * d * (1 - g)
        ND.rotation_euler = (0, 7 * d * (1 - g), 0)
        s = seg(u, .74, .82)
        bu(T, t, lt, b, .08, 2.95, lerp(-.75, -.05, g), look=(lerp(-.7, 0, g), lerp(-.1, -.3, g)), wide=1.2, brow=.8, tilt=lerp(.06 * math.sin(2 * t), .26, s), nod=.10 * g, arms=(lerp(1.2, 1.75, g), lerp(1.2, 1.75, g)), blink=lt - 1.2)
        ts.put(t, 0)
        dolly(u, (.45, -.95, 1.45), (.05, -.65, 1.45), (-.40, 3.4, 1.08), (-.05, 3.2, 1.12), 27, (.05, -.05))
        return {}
    return anim


def s_bag(S, T):
    """The way of the letter: a leather bag with a chain, hopping over the ocean on its own short legs, from a paper Manhattan over the wave crests to a paper London; gulls salute; Ziad's hand opens the clasp: light comes out."""
    P.air("sea45", 1.15)
    sea = Sea()
    r = random.Random(4)
    for i in range(13):
        h = r.uniform(.7, 2.1)
        x = 1.55 + .20 * i * .62
        hb(CREAM(), None, (x, 5.6 + .3 * (i % 2), h / 2 - .1), (.10, .10, h / 2), bevel=.004)
        for j in range(int(h / .16)):
            hb(LEATHER(), None, (x, 5.495 + .3 * (i % 2), .05 + .15 * j), (.065, .004, .02), bevel=0)
    for i in range(8):
        x = -1.6 - .26 * i
        h = r.uniform(.4, .8)
        hb(CREAM(), None, (x, 5.5, h / 2 - .1), (.12, .10, h / 2), bevel=.004)
        K.prim("cone", "rof", S0.TOM(), None, loc=(x, 5.5, h + .02), radius1=.17, radius2=.01, depth=.22, vertices=4, rot=(0, 0, PI / 4))
    hb(CREAM(), None, (-2.05, 5.9, .75), (.13, .13, .90), bevel=.004)
    K.prim("cone", "rof", PETR(), None, loc=(-2.05, 5.9, 1.86), radius1=.18, radius2=.01, depth=.42, vertices=4, rot=(0, 0, PI / 4))
    ring(INK(), None, (-2.05, 5.76, 1.38), .09, .010, (PI / 2, 0, 0))
    BG = K.empty("bag", (0, 0, 0))
    hb(LEATHER(), BG, (0, 0, .30), (.38, .15, .25), bevel=.08)
    hb(O.BRASS(), BG, (0, -.155, .44), (.06, .015, .045), bevel=.01)
    K.tube("bag", [(-.14, 0, .54), (-.10, 0, .66), (.10, 0, .66), (.14, 0, .54)], .024, INK(), BG)
    ey = Eyes(BG, (0, -.17, .33), 1.05)
    LG = [K.tube("bgl", [(0, 0, 0)] * 3, .030, INK(), BG) for _ in range(2)]
    FT = [ball(O.BRASS(), BG, (0, 0, 0), (.05, .085, .035)) for _ in range(2)]
    CN = [ring(O.BRASS(), None, (0, 0, -9), .035, .010) for _ in range(12)]
    z = D0.ziad()
    keylight(1.2, (0, 3., 1.3))

    def anim(t, lt, u):
        sea.put(t)
        k = seg(u, .0, .78)
        h = 6 * k
        x = lerp(2.1, -.55, k)
        hp = abs(math.sin(PI * h)) if k < 1 else 0
        zz = sea.at(x, 3.6) + .08 + .42 * hp
        BG.location, BG.rotation_euler = (x, 3.6, zz), (0, .16 * math.sin(2 * PI * h) * (k < 1), -.55 * (k < 1))
        ey.put(look=(-.6 * (k < 1), -.1), wide=1.05, blink=lt - 1., brow=.6)
        for q, o, f in zip((-1, 1), LG, FT):
            s = .10 * math.sin(2 * PI * h + (q > 0) * PI) * (k < 1)
            A.pts(o, [(q * .14, 0, .10), (q * .15, s * .6, .0), (q * .15, s, -.06 - .06 * hp)])
            f.location = (q * .15, s - .03, -.09 - .06 * hp)
        for i, o in enumerate(CN):
            o.location = (x + .35 + .075 * i, 3.6, max(sea.at(x + .4 + .075 * i, 3.6) + .02, zz + .45 - .09 * i))
            o.rotation_euler = (PI / 2 * (i % 2), 0, .3)
        z.location = (-1.32, 3.3, -.38)
        g = ease(seg(u, .72, .86))
        zi(T, t, z, (lerp(.34, .58, g), lerp(-.28, -.12, g), lerp(1.15, 1.02, g), .2, .4), (-.24, -.26, 1.0, -.1, .1), 1, yaw=.55, pitch=.04, brows=.8, blink=lt - .8)
        dolly(u, (.55, -1.35, 1.25), (-.45, -.75, 1.20), (.40, 4.0, .72), (-.55, 3.8, .72), 26, (.05, -.05))
        return {}
    return anim


def s_read(S, T):
    """The letter unfolds like an accordion and keeps unfolding, page after page over Burghi's head, to the ceiling; he reads with a finger... claw, line by line; at the last word everything on his face stops; the hat hops up; one page falls off, on it a boat like a snow flake."""
    P.air("warm45", 1.15)
    hb(TOBA(), None, (0, 5.0, 1.7), (4, .05, 2.2), bevel=0)
    hb(O.WOOD(1), None, (0, 3.4, -.05), (4, 2., .05), bevel=0)
    n = 90
    PP = K.mesh("ltr", np.zeros((n * 2, 3)), OK.grid(n, 2), CREAM(), None)
    PP.modifiers.new("s", "SOLIDIFY").thickness = .006
    LN = [hb(INK(), None, (0, 0, -9), (.13 if i % 3 else .09, .002, .005), bevel=0) for i in range(26)]
    PG = K.empty("pag", (0, 0, -9))
    hb(CREAM(), PG, (0, 0, 0), (.24, .004, .30), bevel=.002)
    ic = WICE()
    hb(ic, PG, (0, -.012, -.05), (.17, .01, .05), bevel=.01)
    K.prim("cone", "pgi", ic, PG, loc=(.0, -.012, .06), radius1=.05, radius2=.004, depth=.14, vertices=6)
    K.tube("pgi", [(-.19, -.012, -.12), (-.1, -.012, -.10), (0, -.012, -.12), (.1, -.012, -.10), (.19, -.012, -.12)], .007, PETR(), PG)
    b, ts = agent(hat_=False)
    h = hat(None, (0, 0, 0))
    keylight(1.2, (0, 2.8, 1.5))

    def anim(t, lt, u):
        k = ease(seg(u, .02, .46))
        L = .4 + 3.6 * k
        d = np.linspace(0, 1, n) * L
        zz = .95 + d * .62
        yy = 2.42 + .10 * np.abs(((d / .26) % 2) - 1) + .55 * np.clip((d - .7) / 2, 0, 1)
        zz = np.minimum(zz, 3.4)
        P_ = np.concatenate([np.stack([0 * d - .22 + .3 * np.sin(.8 * d + t) * (d / 4) + .28, yy, zz], -1), np.stack([0 * d + .22 + .3 * np.sin(.8 * d + t) * (d / 4) + .28, yy, zz], -1)])
        A.put(PP, P_)
        for i, o in enumerate(LN):
            q = .10 + .14 * i
            if q > L - .05:
                o.location = (0, 0, -9)
                continue
            j = min(n - 1, int(q / L * (n - 1)))
            o.location = (.5 * (P_[j][0] + P_[j + n][0]), yy[j] - .008, zz[j])
        s = seg(u, .62, .66)
        w = math.sin(5 * t)
        bu(T, t, lt, b, -.42, 2.80, .35, look=(lerp(.5 + .3 * w, .0, s), lerp(.1, .0, s)), wide=lerp(.75, 1.55, s), brow=lerp(.1, 1.2, s), tilt=lerp(.05 * w, 0, s), arms=(1.3, lerp(1.9 + .12 * w, 1.5, s)), blink=lt - 1.1 if s < 1 else 9)
        ts.put(t, .9 * s)
        e = max(0, u - .64) * lt / max(u, 1e-6)
        hp = max(0, 1.9 * e - 4.9 * e * e)
        h.location, h.rotation_euler = (-.44, 2.86, 1.50 + hp), (-.16, .08 + .5 * hp, 0)
        PG.location = (.70 + .12 * math.sin(3 * e), 2.35, 2.2 - .62 * e) if e > 0 else (0, 0, -9)
        PG.rotation_euler = (.1, .25 * math.sin(3 * e), .15)
        dolly(u, (.25, -1.05, 1.45), (-.05, -.65, 1.45), (.05, 3.0, 1.35), (.08, 2.8, 1.28), 27, (.05, -.04))
        return {}
    return anim


def s_free(S, T):
    """The northern sea as a supermarket: ice of every size drifts by on the swell, with price tags: zero; Ziad pushes a trolley over the floes, lays a small berg in it; behind the till a walrus with a cap stamps: free."""
    P.air("lake45", .95)
    sea = Sea()
    r = random.Random(9)
    IB = []
    for i in range(13):
        E = K.empty("brg", (0, 0, 0))
        s = r.uniform(.35, .85)
        K.prim("ico_sphere", "brg", WICE(), E, loc=(0, 0, .10 * s), radius=1, subdivisions=2, scale=(s * .75, s * .6, s * .62), rot=(r.random(), r.random(), r.random()))
        K.prim("ico_sphere", "brg", WICE(), E, loc=(.3 * s, .1, .30 * s), radius=1, subdivisions=1, scale=(s * .32, s * .3, s * .55), rot=(r.random(), r.random(), 0))
        if i % 3 == 0:
            hb(CREAM(), E, (-.1, -.68 * s, .30 * s), (.11, .006, .07), (.1, 0, 0), .003)
            U.number("0", .11, S0.TOM(), E, (-.1, -.68 * s - .012, .30 * s), (PI / 2 + .1, 0, 0), ext=.002)
        IB.append((E, r.uniform(-4.2, 4.2), r.uniform(4.6, 9), r.uniform(0, 6)))
    FL = K.prim("cylinder", "flo", WICE(), None, loc=(0, 3.2, -.02), radius=1.9, depth=.16, vertices=11, bevel=.03)
    FL.scale = (1.25, .55, 1)
    TR = K.empty("trl", (0, 0, 0))
    br = O.BRASS()
    for zz, s in ((.38, .8), (.52, .9), (.66, 1.)):
        K.tube("trl", [(-.34 * s, -.22, zz), (.34 * s, -.22, zz), (.34 * s, .22, zz), (-.34 * s, .22, zz), (-.34 * s, -.22, zz)], .010, br, TR)
    for i in range(7):
        for y in (-.22, .22):
            K.tube("trl", [(-.27 + .09 * i, y, .38), (-.34 + .113 * i, y, .66)], .007, br, TR)
    for x in (-.24, .24):
        for y in (-.18, .18):
            K.tube("trl", [(x, y, .38), (x, y, .12)], .010, br, TR)
            ring(INK(), TR, (x, y, .06), .045, .016, (PI / 2, 0, 0))
    K.tube("trl", [(-.34, -.22, .66), (-.50, -.22, .78), (-.50, .22, .78), (-.34, .22, .66)], .014, S0.TOM(), TR)
    SB = K.empty("sbg", (0, 0, .62), TR)
    K.prim("ico_sphere", "brg", WICE(), SB, loc=(0, 0, 0), radius=1, subdivisions=2, scale=(.27, .19, .24))
    hb(O.WOOD(1), None, (1.45, 3.25, .36), (.36, .26, .32), bevel=.03)
    WL = K.empty("wal", (1.50, 3.75, 0))
    wm = K.pbr("i_wal", (.24, .13, .065), .6, bump=.8, bscale=8, coat=.3)
    ball(wm, WL, (0, 0, .48), (.44, .36, .52))
    ball(wm, WL, (0, -.08, 1.05), (.27, .24, .24))
    WH = Eyes(WL, (0, -.29, 1.13), .8)
    for q in (-1, 1):
        ball(K.pbr("i_wl2", (.40, .25, .13), .7), WL, (q * .09, -.29, .98), (.12, .09, .085))
        K.prim("cone", "wal", CREAM(), WL, loc=(q * .08, -.33, .84), rot=(PI, 0, 0), radius1=.028, radius2=.006, depth=.22, vertices=16)
    V.lathe("wcp", [(.20, 0), (.21, .06), (.15, .12), (0, .13)], PETR(), WL, n=40).location = (0, -.04, 1.24)
    ball(INK(), WL, (0, -.38, 1.03), (.04, .03, .028))
    ST = K.empty("stp", (0, 0, 0))
    hb(O.WOOD(2), ST, (0, 0, .03), (.09, .06, .03), bevel=.01)
    ball(O.WOOD(1), ST, (0, 0, .13), .045)
    z = D0.ziad()
    keylight(1.15, (0, 3., 1.3))

    def anim(t, lt, u):
        sea.put(t)
        for E, x, y, w in IB:
            x_ = (x + .12 * t + 4.6) % 9.2 - 4.6
            E.location, E.rotation_euler = (x_, y, sea.at(x_, y) + .02), (.05 * math.sin(1.1 * t + w), .05 * math.sin(1.3 * t + w), w)
        k = ease(seg(u, .05, .62))
        x = lerp(-1.15, .25, k)
        TR.location = (x + .55, 3.05, .06)
        SB.rotation_euler = (.1, .1 * math.sin(6 * t), .4)
        SB.location = (0, 0, lerp(1.5, .62, ease(seg(u, .0, .14))))
        z.location = (x - .26, 3.05, .06 + .02 * abs(math.sin(8 * t)) * (0 < k < 1))
        zi(T, t, z, (.24, -.24, .88, .1, .1), (.20, .16, .88, .1, .1), 1, yaw=.55, lean=.10, brows=.9, blink=lt - .8)
        st = max(0, math.sin(5 * t)) ** 3 * (u > .55)
        ST.location = (1.28, 3.12, .70 + .24 * (1 - st))
        WL.rotation_euler = (.05 * st, .04 * math.sin(2 * t), -.25)
        WH.put(look=(-.6, -.3), wide=.85, blink=lt - 1.7, brow=.4)
        dolly(u, (-.45, -1.25, 1.35), (.35, -1.15, 1.35), (-.05, 3.4, .78), (.25, 3.4, .78), 26, (-.05, .05))
        return {}
    return anim


def s_furnace(S, T):
    """The other way: a furnace as large as a church, mouth of fire, coal by the wagon load; Burghi shovels like mad, his hat smokes, and out of the far end comes, on a silver tray, one single nail."""
    P.air("warm45", .9)
    hb(STONE(), None, (0, 4., -.05), (5, 3., .05), bevel=0)
    hb(BRICK(), None, (-.3, 5.4, 1.7), (2.1, .8, 1.8), bevel=.05)
    K.tube("arc", [(-1.1 + .72 * math.cos(a), 4.56, .70 + .72 * math.sin(a)) for a in np.linspace(0, PI, 20)], .10, STONE(), None)
    cyl(glow("i_fire", (1, .30, .04), 1.7), None, (-1.1, 4.62, .72), .70, .10, (PI / 2, 0, 0), n=60)
    r = random.Random(3)
    FM = [(ball(glow("i_fl%d" % (i % 3), ((1, .34, .05), (1, .55, .12), (.9, .16, .02))[i % 3], 1.8), None, (0, 0, -9), 1), r.uniform(-.5, .5), r.random(), r.uniform(.10, .2)) for i in range(26)]
    FL = K.light("POINT", (-1.1, 3.9, .8), 90, (1, .45, .14), .4)
    FL.visible_glossy = False
    for x in (-.2, .55):
        cyl(BRICK(), None, (x, 5.4, 4.2), .30, 2., n=30)
    ck = K.pbr("i_coal", (.018, .017, .015), .35, coat=.5)
    for i in range(70):
        s = r.uniform(.05, .13)
        K.prim("ico_sphere", "col", ck, None, loc=(-2.1 + r.uniform(-.5, .5), 3.1 + r.uniform(-.4, .4), r.uniform(0, .30)), radius=s, subdivisions=1)
    SV = K.empty("shv", (0, 0, 0))
    cyl(O.WOOD(1), SV, (0, 0, .45), .02, .9)
    hb(INK(), SV, (0, 0, -.05), (.12, .02, .15), bevel=.02)
    CL = [K.prim("ico_sphere", "col", ck, None, loc=(0, 0, -9), radius=.06, subdivisions=1) for _ in range(5)]
    hb(BRICK(), None, (1.35, 4.9, .55), (.40, .5, .55), bevel=.03)
    hb(glow("i_fire", (1, .30, .04), 1.7), None, (1.35, 4.39, .70), (.20, .02, .12), bevel=0)
    TY = K.empty("try", (0, 0, 0))
    hb(K.pbr("i_slv", (.62, .60, .46), .18, metal=.9), TY, (0, 0, 0), (.30, .20, .014), bevel=.01)
    cyl(K.pbr("i_irn", (.24, .25, .20), .3, metal=.9), TY, (0, 0, .11), .013, .18)
    cyl(K.pbr("i_irn", (.24, .25, .20), .3, metal=.9), TY, (0, 0, .20), .038, .012)
    b, ts = agent()
    SM = Puffs(14, (.30, .24, .15), .4)
    keylight(.95, (0, 2.9, 1.3))

    def anim(t, lt, u):
        for o, x, p, s in FM:
            f = (1.3 * t + p) % 1
            o.location = (-1.1 + x * (1 - .5 * f), 4.50, .20 + .95 * f)
            q = s * (1 - f) + .001
            o.scale = (q, q * .5, 1.6 * q)
        FL.data.energy = 90 + 20 * math.sin(17 * t) * math.sin(7 * t)
        w = 5.5 * t
        s = math.sin(w)
        mad = 1 - ease(seg(u, .60, .70))
        bu(T, t, lt, b, lerp(-.35, .15, 1 - mad), 3.05, lerp(.6 + .55 * s, .55, 1 - mad), look=(lerp(0, .7, 1 - mad), -.1), wide=lerp(.9, 1.4, 1 - mad), brow=lerp(-.3, 1.1, 1 - mad), tilt=.12 * s * mad, arms=(1.45 + .4 * s * mad, 1.45 + .4 * s * mad), blink=lt - 1.)
        ts.put(t, 0)
        SV.location = (-.72 - .25 * s * mad, 2.95 + .25 * s, .55 + .15 * s) if mad > .3 else (-.95, 3.0, .10)
        SV.rotation_euler = (.5, -1.0 + .3 * s, 0) if mad > .3 else (PI / 2, .2, 0)
        for i, o in enumerate(CL):
            f = ((w / (2 * PI)) + .02 * i) % 1
            o.location = (lerp(-.95, -1.15, f), lerp(3.0, 4.5, f), .55 + 1.6 * f * (1 - f) + .05 * i) if mad > .3 else (0, 0, -9)
        SM.put(t, (-.3, 3.1, 1.62), (.05, 0, .5), .12 * mad + .001)
        k = ease(seg(u, .56, .82))
        TY.location = (1.35, lerp(4.5, 3.35, k), .72)
        dolly(u, (-.65, -1.35, 1.45), (.35, -1.05, 1.35), (-.45, 4.0, 1.0), (.25, 3.8, .95), 26, (-.05, .05))
        return {}
    return anim


def s_scale(S, T):
    """A pair of scales as tall as a gate: on the left a mountain of coal, a hundred sacks; on the right one small coal; the block of ice sits on its side, grins; Ziad lifts the little coal with two fingers."""
    P.air("cold45", 1.1)
    hb(STONE(), None, (0, 4., -.05), (5, 3., .05), bevel=0)
    ck = K.pbr("i_coal", (.035, .032, .026), .35, coat=.5)
    br = O.BRASS()
    r = random.Random(5)
    for sx, big in ((-1.15, 1), (1.25, 0)):
        cyl(O.WOOD(1), None, (sx, 4.1, .10), .72, .20, n=70)
    for i in range(10):
        for j in range(10 - i):
            for m_ in range(max(1, 4 - i // 2)):
                a = r.uniform(0, 2 * PI)
                q = .62 * (1 - i / 10) * math.sqrt(r.random())
                K.prim("ico_sphere", "col", ck, None, loc=(-1.15 + q * math.cos(a), 4.1 + q * math.sin(a), .26 + .125 * i), radius=r.uniform(.07, .11), subdivisions=1, rot=(a, a, 0))
    hb(K.pbr("i_irn", (.24, .25, .20), .3, metal=.9), None, (-1.15, 4.2, 1.74), (.26, .14, .14), bevel=.03)
    BL = block(None, (1.30, 4.25, .52), (.36, .26, .30))
    ey = Eyes(BL, (0, -.285, .07), 1.1)
    MO = K.tube("bmo", [(0, 0, 0)] * 7, .014, INK(), BL)
    ONE = K.prim("ico_sphere", "col", ck, None, loc=(0, 0, 0), radius=.085, subdivisions=1)
    z = D0.ziad()
    n1, n2 = U.number("100", .30, CREAM(), None, (-1.15, 3.36, .11), (PI / 2, 0, 0), ext=.004), U.number("1", .30, CREAM(), None, (1.25, 3.36, .11), (PI / 2, 0, 0), ext=.004)
    n1.scale = n2.scale = (.62, .62, 1)
    keylight(1.2, (0, 3., 1.3))

    def anim(t, lt, u):
        g = ease(seg(u, .30, .50))
        z.location = (.32, 3.35, 0)
        h = (lerp(.34, .36, g), lerp(-.28, -.34, g), lerp(1.0, 1.32, g))
        zi(T, t, z, (*h, .2, .6), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(-.45, .35, g), brows=.9, blink=lt - .8)
        ONE.location = z.location + Vector((h[0] + .02, h[1] - .08, h[2] + .08)) if g > .02 else (.95, 3.75, .28)
        ONE.rotation_euler = (t, .6 * t, 0)
        ey.put(look=(-.7, .1 + .3 * g), wide=.95, blink=lt - 1.4, brow=.6)
        A.pts(MO, [(.13 * q, -.275 - .0 * q, -.10 - .055 * (1 - q * q) * (.5 + .5 * g)) for q in np.linspace(-1, 1, 7)])
        BL.rotation_euler = (0, .05 * math.sin(5 * t) * g, -.1)
        dolly(u, (-.75, -1.05, 1.45), (.55, -.75, 1.35), (-.35, 3.9, .95), (.35, 3.9, .92), 26, (-.05, .05))
        return {}
    return anim


def s_juice(S, T):
    """Summer: the ship of ice in a tall glass with a straw and a paper umbrella; she sweats, gets shorter and shorter, her planes stand in juice; Burghi with a sun hat sucks at the straw: the ship sinks to a puddle, slurp."""
    P.air("sun44", 1.1)
    hb(O.WOOD(1), None, (0, 3.6, -.05), (4, 1.6, .05), bevel=.02)
    gm = K.pbr("i_gla", (.80, .84, .62), .03, coat=1., alpha=.13)
    GL = V.lathe("gls", [(.52, .0), (.56, .02), (.70, 1.45), (.67, 1.45), (.53, .06), (0, .06)], gm, None, n=80)
    GL.location, GL.visible_shadow = (.55, 3.45, 0), False
    jm = K.pbr("i_jui", (.92, .46, .06), .04, coat=1., alpha=.62)
    n = 60
    JU = V.lathe("jui", [(0, .065), (.53, .065), (.665, 1.0), (0, 1.0)], jm, None, n=n)
    JU.location = (.55, 3.45, 0)
    JU.visible_shadow = False
    SH = Ship(True, 3, True, "sh2")
    K.tube("strw", [(.95, 3.45, .10), (1.08, 3.35, 1.62), (.98, 3.2, 1.78), (.50, 2.72, 1.72), (.30, 2.62, 1.55)], .032, S0.TOM(), None)
    UB = K.empty("umb", (.25, 3.55, 1.75))
    V.lathe("umb", [(.34, 0), (.18, .10), (0, .16)], MUST(), UB, n=12)
    cyl(O.WOOD(2), UB, (0, 0, -.10), .010, .55)
    UB.rotation_euler = (0, -.45, 0)
    b, ts = agent(hat_=False)
    H_ = bpy.data.objects["b_head"]
    V.lathe("sht", [(.56, -.01), (.55, .0), (.30, .03), (.28, .16), (.20, .22), (0, .23)], CREAM(), H_, n=70).location = (0, .05, .28)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .10, .92))
        lv = lerp(1.0, .10, seg(u, .45, .98))
        JU.scale = (lerp(.82, 1, lv), lerp(.82, 1, lv), max(.05, lv))
        s = lerp(.155, .03, k)
        SH.put(t, (.55, 3.05, max(.10, .98 * lv - .02)), .55, s, look=(.2, .3), wide=lerp(.9, 1.3, k), blink=lt - 1.2, brow=.9, jaw=.4 * k, sag=1.1 * k)
        sl = math.sin(16 * t) * (u > .42)
        bu(T, t, lt, b, -.42, 2.72, .75, look=(.7, .1), wide=lerp(1.1, .7, seg(u, .42, .5)), brow=.5, tilt=.10 + .02 * sl, arms=(1.2, 1.5), blink=lt - 1.)
        ts.put(t, 0)
        dolly(u, (.05, -.75, 1.25), (.15, -.95, 1.35), (.22, 3.1, 1.02), (.18, 3.1, 1.05), 27, (.04, -.05))
        return {}
    return anim


def s_question(S, T):
    """A question mark made of ice stands in the lane under the lamp, twice as high as Ziad, mirrored for Arabic eyes; it drips; Burghi walks round it with a magnifier; Ziad hides his parcel quickly behind his back; steam comes out of it."""
    P.air("noir45", 1.15)
    hb(K.pbr("i_wet", (.050, .045, .034), .12, bump=1.6, bscale=8, coat=1., kind="voronoi"), None, (0, 6, -.05), (5, 9, .05), bevel=0)
    for q in (-1, 1):
        for i in range(4):
            hb(BRICK(), None, (q * 2.9, 3.4 + 2.3 * i, 1.7), (.75, 1.13, 1.7 + .3 * (i % 2)), bevel=.02)
            hb(glow("i_wnd", (1, .60, .20), 1.1) if (i + q) % 3 else INK(), None, (q * 2.14, 3.4 + 2.3 * i, 1.4), (.02, .24, .30), bevel=0)
    im = ICE(.80)
    a = np.linspace(-.25 * PI, PI, 26)
    pts = [(-.42 * math.cos(q), 0, 1.72 + .42 * math.sin(q)) for q in a[::-1]]             # open to the right: an Arabic mark
    pts = [(-x, y, z) for x, y, z in pts] + [(-.18, 0, 1.24), (-.02, 0, 1.08), (.0, 0, .72)]
    E = K.empty("qst", (.18, 4.0, 0))
    K.tube("qst", pts, .125, im, E, [.8] + [1.] * (len(pts) - 2) + [.8])
    ball(im, E, (0, 0, .30), .17)
    LL = K.light("POINT", (.2, 4.7, 1.3), 60, (.80, 1, .70), .3)
    LL.visible_glossy = False
    DP = [(ball(im, None, (0, 0, -9), (.02, .02, .032)), i / 5, (-.3, .25, .05, -.1, .38)[i]) for i in range(5)]
    b, ts = agent()
    MG = K.empty("mag", (0, 0, 0))
    ring(O.BRASS(), MG, (0, 0, 0), .15, .018, (PI / 2, 0, 0))
    cyl(O.WOOD(1), MG, (0, 0, -.26), .018, .22)
    z = D0.ziad()
    pc = parcel(None, (0, 0, 0), .95)
    ST = Puffs(12, (.72, .78, .58), .25)
    keylight(1., (0, 3., 1.4))

    def anim(t, lt, u):
        E.rotation_euler = (0, .02 * math.sin(1.4 * t), .25 * math.sin(.6 * t))
        for o, p, x in DP:
            f = (.6 * t + p) % 1
            o.location = (.18 + x, 3.86, 1.30 * (1 - f * f))
        q = lerp(-2.4, -.9, u)
        bx, by = .18 + 1.05 * math.cos(q - .7), 4.0 + .95 * math.sin(q - .7)
        bu(T, t, lt, b, bx, by, .9 - .6 * u, look=(.6, .3), wide=1., brow=.4, tilt=.06 * math.sin(3 * t), arms=(1.2, 2.0), blink=lt - 1.)
        ts.put(t, 0)
        MG.location, MG.rotation_euler = (bx + .36, by - .42, 1.22), (0, .2, .3)
        g = ease(seg(u, .55, .68))
        z.location, z.rotation_euler = (1.42, 3.25, 0), (0, 0, 0)
        zi(T, t, z, (lerp(.26, .24, g), lerp(-.30, .16, g), lerp(1.0, .86, g), .1, .2), (lerp(-.24, -.36, g), -.28, lerp(.98, 1.24, g), -.1, .7 * g), 1, yaw=lerp(-.5, -.1, g), brows=.9, blink=lt - .8)
        pc.location = z.location + Vector((lerp(.02, .22, g), lerp(-.36, .22, g), lerp(1.02, .90, g)))
        ST.put(t, tuple(pc.location + Vector((0, 0, .2))), (.05, 0, .35), .10)
        dolly(u, (-.45, -1.05, 1.25), (.25, -1.15, 1.35), (.20, 3.8, 1.12), (.25, 3.8, 1.15), 26, (-.05, .05))
        return {}
    return anim
