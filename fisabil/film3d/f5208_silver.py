"""FILM 52, scene 8: a man of silver.

Lines: 0 B somebody has to go down... and ask her! | 1 Z an adventurer named George went down... years ago! | 2 B down into the fire?! is he a potato? | 3 Z he wore a suit of silver... that throws the heat back! | 4 B and the rope? does it not melt? | 5 Z they made him a special belt... that does not melt! | 6 B and how did he train? | 7 Z an expert set his suit on fire several times... so that he would not be afraid! | 8 B do not copy him, friends! I have trained to run away!"""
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
SOURCES = [(1, 1, "National Geographic"), (3, 3, "National Geographic"), (5, 5, "National Geographic"), (7, 7, "National Geographic")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_straws)), dict(t0=w(1) - .3, f=live(s_enters)), dict(t0=w(2) - .3, f=live(s_potato)), dict(t0=w(3) - .3, f=live(s_shield)),
            dict(t0=w(4) - .3, f=live(s_noodle)), dict(t0=w(5) - .3, f=live(s_belt)), dict(t0=w(6) - .3, f=live(s_gym)), dict(t0=w(7) - .3, f=live(s_lit)),
            dict(t0=w(8) - .3, f=live(s_runs))]


def s_straws(S, T):
    """Who goes down? Three straws in Ziad's fist: the camel takes one with its lips: long; Ziad: long; Burghi draws his: as short as a tooth; he looks at it from all sides, then sticks it behind the ear of the camel."""
    P.air("nite52", 1.85)
    stars(160, 80, (24, 44))
    dunes(-.02, 81, (1.2, 8.0), (-14, 14), .05, SCORCH())
    dunes(-.4, 82, (13, 32), (-18, 18), .30, SANDN())
    r = random.Random(5)
    FL = Flames([(r.uniform(-7, 7), r.uniform(8.8, 11.5), -.35, r.uniform(.5, 1.1)) for _ in range(60)], 31)
    K.light("POINT", (.5, 7.9, 1.0), 300, (1, .48, .14), .7)
    z, b = B0.ziad(), burghi()
    C1 = Camel()
    sm = K.pbr("f_strw", (.74, .54, .16), .6, coat=.3)
    SW = [cyl(sm, None, (0, 0, 0), .014, l, n=12) for l in (.62, .62, .20)]
    keylight(1.25, (0, 1.9, 1.8))

    def anim(t, lt, u):
        FL.put(t)
        z.location = (.05, 5.6, .02)
        f = Vector((.12, 5.18, 1.22))
        zi(T, t, z, (.10, -.46, 1.16, -.2, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=-.35 * seg(u, .4, .5) + .45 * (1 - seg(u, .32, .42)), pitch=-.08, lean=.02, brows=1.1, blink=lt - 2.4)
        c = ease(seg(u, .08, .16))
        o = ease(seg(u, .22, .32))
        C1.put(t, (2.25 - .30 * c * (1 - .6 * o), 6.0, .02), PI, 1.15, None, -.42 * c * (1 - .5 * o), (.4, -.1), lt - 1.9, .5 * (1 - c) + 1. * (u > .5), .8, .1)
        tip = C1.E.matrix_basis @ (Vector(C1.H.location) + Vector((.33, -.02, -.06)))
        s0 = f + Vector((.05, 0, .33))
        SW[0].location = s0 if u < .19 else tip + Vector((0, -.02, .0)) if u > .22 else s0.lerp(tip, seg(u, .19, .22))
        SW[0].rotation_euler = (0, .10, 0) if u < .19 else (0, 1.2, 0)
        SW[1].location, SW[1].rotation_euler = f + Vector((0, 0, .33)), (0, -.02, 0)
        p = seg(u, .42, .50)
        look = seg(u, .50, .72)
        bx = lerp(-1.75, -1.05, ease(seg(u, .30, .42)))
        hnd_ = Vector((bx + .52, 5.02, 1.18 + .10 * math.sin(6 * t) * (0 < look < 1)))
        SW[2].location = f + Vector((-.05, 0, .12)) if u < .42 else (f + Vector((-.05, 0, .12))).lerp(hnd_ + Vector((0, 0, .10)), ease(p))
        SW[2].rotation_euler = (0, -.10 + 2.4 * look, 0)
        bu(T, t, lt, b, bx, 5.3, .55, z=.02 + .04 * abs(math.sin(7 * t)) * (u < .42), look=(.6, .2) if u < .5 else (.6 + .2 * math.sin(5 * t), -.1), wide=1.3 + .5 * seg(u, .52, .56), brow=1.1, tilt=.12 * math.sin(3 * t) * (u > .5), arms=(lerp(1.7, 2.02, seg(u, .30, .42)), 1.7), blink=lt - 3.1)
        dolly(ease(u), (.55, .85, 1.55), (-.35, 1.25, 1.50), (.25, 6, 1.25), (-.10, 6, 1.28), lerp(25, 28, u), (.05, -.05))
        return {}
    return anim


def s_enters(S, T):
    """The fire like the sun behind him: over the crest comes a shape of silver, step by step, sparks around the boots; he puts down a bag, pushes up the visor with one finger, winks; a small tumbleweed rolls by, burning a little."""
    P.air("nite52", 1.75)
    stars(160, 83, (24, 44))
    n, m = 140, 60
    X, Y = np.meshgrid(np.linspace(-14, 14, n), np.linspace(1.2, 30, m))

    def h(x, y):
        return .75 * np.exp(-((y - 9.0) / 2.0) ** 2) + .03 * np.sin(2.2 * x + y) + .006 * np.sin(9 * y + 2 * np.sin(1.3 * x))
    K.mesh("dun", np.stack([X, Y, h(X, Y)], -1).reshape(-1, 3), OK.grid(n, m), SCORCH(), None)
    gl = K.pbr("f_glw", (.10, .03, .0), 1, emit=(1, .36, .04), es=.55, alpha=.085)
    for i in range(9):
        ball(gl, None, (.2, 22 + .4 * i, .6), (9.5 - .95 * i, .3, 5.6 - .60 * i))
    r = random.Random(7)
    FL = Flames([(x, 12.5 + r.random(), -.1, r.uniform(1.2, 2.3)) for x in np.linspace(-9, 9, 40)], 32)
    K.light("SPOT", (0, 14, 4.2), 2600, (1, .55, .18), .6, (0, 6, .9), None, 60, .6)
    f = suit(.98)
    BG = K.empty("bag", (0, 0, 0))
    hb(LEATHER(), BG, (0, 0, .20), (.33, .15, .18), bevel=.06)
    K.tube("bag", [(-.14, 0, .37), (0, 0, .50), (.14, 0, .37)], .020, LEATHER(), BG)
    for q in (-1, 1):
        hb(BRAS(), BG, (q * .16, -.155, .24), (.03, .008, .04), bevel=.004)
    TW = K.empty("twd", (0, 0, 0))
    for i in range(16):
        ring(BARK(), TW, (0, 0, 0), .20 + .02 * math.sin(3 * i), .008, (r.uniform(0, 3), r.uniform(0, 3), 0))
    TF = Flames([(0, 0, 0, .34), (.10, 0, 0, .24), (-.10, 0, 0, .24)], 9)
    SP = Sparks(50, ((-3, 3), (6, 11)), (0, 4.5), 12)
    keylight(1.0, (0, 1.9, 1.5))

    def anim(t, lt, u):
        FL.put(t)
        SP.put(t)
        w = seg(u, .0, .56)
        y = lerp(9.6, 5.3, w)
        st = 7.5 * t * (w < 1)
        f.R.location = (.05 * math.sin(st / 2), y, float(h(0, y)) + .02 + .045 * abs(math.sin(st)))
        f.R.rotation_euler = (0, .045 * math.sin(st), 0)
        v = ease(seg(u, .72, .80))
        f.vis.rotation_euler = (-1.05 * v, 0, 0)
        f.vis.location = (0, .04 * v, .22 * v)
        bgd = seg(u, .56, .62)
        f.pose(t, look=(0, .0), wide=.8, brow=.5 + .5 * v, yaw=.10 * math.sin(1.2 * t), nod=-.05, blink=.05 if .84 < u < .90 else 9, a=(.40, -.12 + .10 * math.sin(st), .50) if u < .70 else (.24, -.44, 1.18 + .10 * v), b=(-.42, -.10, .50 - .10 * bgd))
        bz = float(h(0, y)) + lerp(.16 + .03 * abs(math.sin(st)), .0, bgd ** 2)
        BG.location = (-.62 + .05 * math.sin(st / 2), y - .10, bz)
        q = seg(u, .50, 1.0)
        x = lerp(3.8, -3.8, q)
        TW.location = (x, 4.6, .24 + .25 * abs(math.sin(9 * q)))
        TW.rotation_euler = (0, -14 * q, 0)
        TF.put(t, 1 if 0 < q < 1 else 0, .4, (x, 4.62, TW.location.z + .10))
        dolly(ease(u), (.55, .35, .55), (-.35, 1.35, .95), (.10, 7, 1.35), (.0, 6, 1.02), lerp(23, 28, u), (-.06, .05))
        return {}
    return anim


def s_potato(S, T):
    """The silver man on a plate of giant size; beside him a baked potato in the same silver paper, with eyes; they look at each other; Burghi with fork and a lump of butter knocks on the suit: ding; both shake their heads."""
    P.air("nite52", 1.95)
    stars(120, 84, (24, 44))
    dunes(-.02, 85, (1.2, 8.0), (-14, 14), .05, SCORCH())
    dunes(-.4, 86, (13, 32), (-18, 18), .30, SANDN())
    r = random.Random(6)
    FL = Flames([(r.uniform(-7, 7), r.uniform(8.8, 11.5), -.35, r.uniform(.5, 1.1)) for _ in range(60)], 33)
    K.light("POINT", (.5, 7.9, 1.0), 300, (1, .48, .14), .7)
    V.lathe("plt", [(0, .05), (1.25, .05), (1.75, .16), (1.78, .19), (1.72, .19), (1.22, .10), (0, .10)], IVOR(), None, n=100).location = (.55, 6.2, .02)
    f = suit(.86)
    PT = K.empty("pot", (0, 0, 0))
    ball(SILV(), PT, (0, 0, .42), (.42, .36, .46))
    ball(K.pbr("f_ptt", (.66, .47, .17), .8, bump=.5, bscale=20), PT, (.02, -.02, .66), (.33, .29, .28))
    for i in range(9):                                               # the paper is folded open round the top like leaves
        a = 2 * PI * i / 9
        c, s = math.cos(a), math.sin(a)
        K.mesh("foi", [(.33 * c - .12 * s, .29 * s + .12 * c, .62), (.33 * c + .12 * s, .29 * s - .12 * c, .62), (.52 * c, .46 * s, .84)], [(0, 1, 2)], SILV(), PT, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .01
    pe = Eyes(PT, (0, -.315, .74), .80, .090, lid=K.pbr("f_ptt", (.66, .47, .17), .8))
    BT = hb(K.pbr("f_btr", (.86, .62, .16), .35, coat=.5), PT, (0, 0, .97), (.10, .09, .055), bevel=.02)
    FK = K.empty("frk", (0, 0, 0))
    cyl(STEEL(), FK, (0, 0, .30), .024, 1.1, n=16)
    hb(STEEL(), FK, (0, 0, .85), (.115, .018, .03), bevel=.008)
    for i in range(4):
        cyl(STEEL(), FK, (-.095 + .063 * i, 0, 1.02), .014, .30, n=12)
    DG = [ring(K.pbr("f_ech", (.72, .55, .20), .6, emit=(1, .7, .25), es=.35, alpha=.65), None, (0, 0, -30), .1, .010, (PI / 2, 0, 0)) for _ in range(3)]
    b = burghi()
    keylight(1.3, (0, 1.9, 1.8))

    def anim(t, lt, u):
        FL.put(t)
        a = ease(seg(u, .22, .32))
        sh = .5 * math.sin(7 * t) * seg(u, .74, .80)
        f.R.location = (.10, 6.2, .13)
        f.R.rotation_euler = (0, 0, 0)
        f.pose(t, look=(.7 * a, 0), wide=.8, brow=.3, yaw=.50 * a * (u < .74) + sh, blink=lt - 1.6, a=(.36, -.20, .52), b=(-.36, -.20, .52))
        PT.location, PT.rotation_euler = (1.35, 6.05, .10), (0, .04 * math.sin(3 * t), -.35 * a * (u < .74) + sh)
        pe.put((-.7 * a * (u < .74), .1), 1.1, lt - 2.1, .5)
        BT.location.z = .97 - .03 * seg(u, 0, 1)
        BT.scale = (.10 + .05 * u, .09 + .04 * u, .055 - .02 * u)
        k = ease(seg(u, .36, .46))
        hit = abs(math.sin(2 * PI * seg(u, .48, .68) * 1.5)) * (.48 < u < .68)
        bx = lerp(-2.5, -1.15, k)
        bu(T, t, lt, b, bx, 5.6, .55, z=.02 + .05 * abs(math.sin(9 * t)) * (0 < k < 1), look=(.7, .1), wide=1.35, brow=1.0, tilt=.05 * math.sin(3 * t), arms=(2.0, 1.7), blink=lt - 2.8)
        FK.location, FK.rotation_euler = (bx + .50, 5.28, .72), (0, lerp(.15, .62, hit), 0)
        for i, o_ in enumerate(DG):
            e = seg(u, .515 + .055 * i, .60 + .055 * i)
            o_.location = (-.16, 5.75, 1.05) if 0 < e < 1 else (0, 0, -30)
            o_.scale = (1 + 4 * e, 1 + 4 * e, 1)
        dolly(ease(u), (.65, .75, 1.75), (-.25, 1.05, 1.45), (.35, 6, 1.05), (.20, 6, .98), lerp(24, 26, u), (.05, -.05))
        return {}
    return anim


def s_shield(S, T):
    """The great fire throws darts of heat with both hands: they fly at the silver man and spring off like peas from a pan; one goes through Burghi's helmet, one lights the camel's pipe of straw, one makes popcorn of a maize cob; the man yawns."""
    P.air("nite52", 1.9)
    stars(160, 87, (24, 44))
    dunes(0, 88, (1.2, 30), (-16, 16), .06, SCORCH())
    BZ = Blaze(1.8)
    f = suit(.96)
    LL = K.light("POINT", (2.0, 5.2, 1.0), 130, (1, .5, .15), .4)
    DT = []
    for i in range(14):
        E = K.empty("drt", (0, 0, 0))
        K.prim("cone", "drt", FM(2), E, loc=(.10, 0, 0), rot=(0, PI / 2, 0), radius1=.075, radius2=.003, depth=.24, vertices=20)
        K.tube("drt", [(0, 0, 0), (-.16, 0, .02), (-.30, 0, -.02), (-.44, 0, .02)], .030, FM(1), E, [1.2, 1, .7, .2])
        DT.append((E, i / 14, i))
    CO = K.empty("cob", (-2.05, 5.0, .02))
    V.lathe("cob", [(0, 0), (.085, .03), (.10, .22), (.07, .42), (0, .47)], K.pbr("f_cob", (.80, .55, .09), .45, bump=1.6, bscale=26, kind="voronoi"), CO, n=40)
    for q in (-1, 1):
        K.tube("cob", [(q * .05, 0, 0), (q * .14, 0, .12), (q * .20, 0, .28)], .030, OLIV(), CO, [1.2, 1, .2])
    PC = [(ball(IVOR(), None, (0, 0, -30), .05), (i * .618) % 1, i) for i in range(22)]
    b = burghi()
    keylight(1.2, (0, 1.9, 1.9))

    def anim(t, lt, u):
        LL.data.energy = 130 * (1 + .15 * math.sin(12 * t))
        th = math.sin(7 * t)
        BZ.put((2.25, 6.5, 0), t, 1 + .03 * th, (-.8, .1), 1.2, lt - 2.4, -.9, .2, .12, 0, ((.40 + .1 * th, -.44, .55 + .14 * th), (-.50 + .1 * th, -.44, .55 - .14 * th)), 1., .05 * th, mood=-.6)
        yw = seg(u, .62, .80)
        f.R.location = (-.35, 5.8, .02)
        f.R.rotation_euler = (0, 0, .25)
        f.pose(t, look=(.4, 0), wide=.5, brow=-.1, yaw=.25, tilt=.06 * math.sin(PI * yw), nod=-.12 * math.sin(PI * yw), talk=.9 * math.sin(PI * yw), blink=.05 if .15 < yw < .85 else lt - 1.7, a=(.32, -.20, .55), b=(-.10, -.38, .55 + .65 * math.sin(PI * yw)))
        for E, p, i in DT:
            e = (.95 * t + p) % 1
            s0 = Vector((1.45, 6.0, 1.0 + .25 * math.sin(5 * i)))
            hp = Vector((-.02, 5.55, .75 + .45 * ((i * .37) % 1)))
            if e < .45:
                q = e / .45
                pos, d = s0.lerp(hp, q), hp - s0
            else:
                q = (e - .45) / .55
                en = (Vector((-1.95, 5.0, .9)), Vector((1.2, 4.2, 3.4)), Vector((.6, 3.6, -.4)), Vector((-1.2, 5.0, 3.6)))[i % 4]
                pos, d = hp.lerp(en, q), en - hp
            E.location = pos
            E.rotation_euler = (0, -math.atan2(d.z, d.x), 0)
            E.scale = (1 - .3 * max(0, e - .7) / .3,) * 3
        for o, p, i in PC:
            e = seg(u, .22 + .65 * p, .38 + .65 * p)
            o.location = (-2.05 + 1.5 * (p - .5) * e * (1 + (i % 3)), 5.0 - .8 * e * ((i % 5) / 5), .35 + 2.3 * e - 2.7 * e * e) if 0 < e < 1 else (0, 0, -30)
            o.scale = (.06 + .012 * (i % 3),) * 3
        bu(T, t, lt, b, -3.05, 6.1, .6, z=.02, look=(.7, .1), wide=1.45, brow=1.1, tilt=.06 * math.sin(4 * t), arms=(2.2, 1.7), blink=lt - 1.9)
        dolly(ease(u), (-.65, .35, 1.35), (.35, .65, 1.45), (-.20, 6, 1.18), (.0, 6, 1.12), lerp(23, 25, u), (-.05, .05))
        return {}
    return anim


def s_noodle(S, T):
    """Burghi lets a rope down with a teddy bear on it; half way it gets soft, long, longer: like cheese on a pizza; the bear lands on his behind, softly, looks up; Burghi holds the last thread, twists it round a fork."""
    P.air("nite52", 1.9)
    stars(160, 89, (24, 44))
    sc = SCORCH()
    hb(sc, None, (-2.6, 6.8, 1.15), (1.6, 1.3, .55), bevel=.12)
    hb(sc, None, (-3.0, 7.0, .2), (1.4, 1.2, .9), bevel=.2)
    dunes(-.05, 90, (1.2, 20), (-14, 14), .05, sc)
    r = random.Random(8)
    FL = Flames([(r.uniform(-.6, 4.6), r.uniform(6.9, 9.6), -.05, r.uniform(.4, 1.05)) for _ in range(46)], 34)
    K.light("POINT", (1.6, 5.9, .7), 190, (1, .48, .14), .5)
    b = burghi()
    RP_ = K.tube("rop", [(0, 0, 0)] * 9, .038, MUST(), None, [1, 1, .9, .7, .5, .4, .5, .8, 1])
    BR = K.empty("ber", (0, 0, 0))
    bm = K.pbr("f_ber", (.36, .19, .070), .95, bump=1.2, bscale=60)
    ball(bm, BR, (0, 0, .20), (.18, .15, .20))
    ball(bm, BR, (0, -.01, .49), (.155, .14, .14))
    for q in (-1, 1):
        ball(bm, BR, (q * .115, 0, .60), (.055, .035, .055))
        ball(bm, BR, (q * .13, -.13, .06), (.07, .12, .065), (0, 0, q * .3))
        ball(bm, BR, (q * .20, -.04, .27), (.055, .06, .115), (0, q * .6, 0))
        ball(INK(), BR, (q * .055, -.135, .52), .017)
    ball(S0.TOM(), BR, (0, -.150, .47), (.025, .02, .018))
    ball(K.pbr("f_brs", (.62, .42, .18), .9), BR, (0, -.115, .445), (.065, .045, .05))
    keylight(1.25, (0, 1.9, 1.8))

    def anim(t, lt, u):
        FL.put(t)
        d = ease(seg(u, .06, .36))
        m = ease(seg(u, .36, .74))
        top = Vector((-1.02, 6.05, 2.42))
        bz = lerp(1.75, 1.15, d) - 1.13 * m
        x = -.45 + .75 * d + .05 * math.sin(3 * t) * (1 - m)
        BR.location = (x, 6.0, bz)
        BR.rotation_euler = (0, .10 * math.sin(3 * t) * (1 - m), 0)
        BR.scale = (1, 1, 1 - .10 * math.sin(PI * seg(u, .74, .80)))
        e = Vector((x, 6.0, bz + .60))
        cut = ease(seg(u, .80, .88))
        if cut < 1:
            P9 = [top.lerp(e, i / 8) + Vector((0, 0, -.34 * math.sin(PI * i / 8) * (.4 + .9 * m) + .04 * m * math.sin(9 * t + i))) for i in range(9)]
            P9 = [p.lerp(top + Vector((.05 * math.sin(i), 0, -.10 * i)), cut) for i, p in enumerate(P9)]
        else:
            P9 = [top + Vector((.06 * math.sin(1.4 * i + 6 * t), 0, -.10 * i)) for i in range(9)]
        A.pts(RP_, P9)
        bu(T, t, lt, b, -1.72, 6.25, .55, z=1.70, look=(.7, -.6), wide=1.3 + .4 * m, brow=1.1, tilt=.10 * m, arms=(2.05 + .15 * m, 2.0), blink=lt - 2.1)
        dolly(ease(u), (-.65, .55, 2.15), (.35, .75, 1.35), (-.75, 6, 1.75), (-.15, 6, 1.35), lerp(24, 25, u), (-.05, .05))
        return {}
    return anim


def s_belt(S, T):
    """A workshop at night: on the wall hangs the belt, mustard-coloured, on a brass hook; the whole fire engine hangs on it over a row of flames, with Burghi in the cab; Ziad pulls the rope with one finger: up, down, like a yo-yo; the belt sings, holds."""
    P.air("film52", 1.45)
    hb(K.pbr("f_pla", (.46, .33, .145), .9, bump=.4, bscale=20), None, (0, 8.2, 2.4), (9, .08, 2.8), bevel=0)
    hb(TILE(), None, (0, 5, -.06), (9, 4, .05), bevel=0)
    hb(O.WOOD(1), None, (.6, 6.6, 4.05), (3.4, .14, .14), bevel=.03)
    for x in (-2.5, 3.7):
        hb(O.WOOD(1), None, (x, 6.6, 2.0), (.13, .14, 2.05), bevel=.03)
    PU = K.empty("pul", (.75, 6.45, 3.78))
    cyl(BRAS(), PU, (0, 0, 0), .20, .10, (PI / 2, 0, 0), n=60, bevel=.02)
    for i in range(4):
        ball(INK(), PU, (.11 * math.cos(PI / 2 * i), -.055, .11 * math.sin(PI / 2 * i)), .025)
    EN = Engine(.90, bkt=False)
    b = burghi()
    BL = [ring(MUST(), None, (0, 0, 0), .62, .045, (0, PI / 2, 0)) for _ in range(2)]
    RO = [K.tube("rop", [(0, 0, 0)] * 2, .022, STEEL(), None) for _ in range(4)]
    HK = ring(BRAS(), None, (0, 0, 0), .09, .025, (PI / 2, 0, 0))
    FL = Flames([(x, 6.4 + .15 * math.sin(3 * x), .0, .62 + .15 * math.sin(5 * x)) for x in np.linspace(-.7, 2.2, 15)], 35)
    K.light("POINT", (.75, 5.7, .5), 150, (1, .48, .14), .4)
    z = B0.ziad()
    TG = K.empty("tag", (-1.55, 8.02, 2.35))
    K.tube("tag", [(-.55, 0, 0), (-.3, -.03, -.16), (0, -.04, -.20), (.3, -.03, -.16), (.55, 0, 0)], .050, MUST(), TG)
    hb(BRAS(), TG, (0, -.10, -.20), (.10, .02, .085), bevel=.015)
    keylight(1.35, (0, 2.0, 1.8))

    def anim(t, lt, u):
        FL.put(t)
        zz = 1.15 + .42 * math.sin(3.6 * t) * seg(u, .08, .2)
        sw = .06 * math.sin(1.9 * t)
        x0 = .75 + .25 * sw
        EN.put((x0, 6.45, zz), 0, t, 0, 0, (0, 0), 1, .3, .5)
        EN.E.rotation_euler = (0, sw, 0)
        for j, o in enumerate(BL):
            o.location, o.scale = (x0 + (-.62 if j == 0 else .52), 6.45, zz + .48), (1, 1, 1)
            o.rotation_euler = (0, PI / 2 + sw, 0)
        hk = Vector((x0, 6.45, zz + 1.72))
        HK.location = hk
        A.pts(RO[0], [hk + Vector((0, 0, .08)), Vector((.93, 6.45, 3.80))])
        for j in (0, 1):
            A.pts(RO[1 + j], [Vector((x0 + (-.62 if j == 0 else .52), 6.45, zz + 1.10)), hk])
        PU.rotation_euler = (0, 2.1 * math.sin(3.6 * t), 0)
        M_ = EN.E.matrix_basis
        b.scale = (.72,) * 3
        bu(T, t, lt, b, 0, 0, .3, look=(-.4, -.6), wide=1.6, brow=1.2, tilt=.08 * math.sin(3.6 * t), arms=(2.3, 2.3), blink=lt - 2.3)
        b.location = M_ @ Vector((-.55, -.05, .62))
        ph = -math.sin(3.6 * t) * seg(u, .08, .2)
        z.location = (-1.65, 5.4, .02)
        h1 = Vector((.42, -.10, 1.50 + .22 * ph))
        zi(T, t, z, (h1.x, h1.y, h1.z, -.8, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.42, pitch=.05 + .05 * ph, lean=-.03 * ph, brows=1.0, blink=lt - 2.6)
        A.pts(RO[3], [Vector((.57, 6.45, 3.80)), Vector(z.location) + h1])
        dolly(ease(u), (-.75, .25, 1.35), (.45, .15, 1.85), (-.15, 6, 1.85), (.15, 6, 1.90), lerp(22, 21, u), (.05, -.05))
        return {}
    return anim


def s_gym(S, T):
    """Morning gymnastics of a silver man: he skips with a rope of fire: once, twice, crosswise; behind him small flames do the same on their bellies; Burghi, a trainer with a towel, counts, and gets out of breath from counting."""
    P.air("dawn52", 1.75)
    dunes(0, 91, (1.2, 34), (-18, 18), .12)
    f = suit(.96)
    n = 40
    RP_ = K.tube("frp", [(0, 0, 0)] * 13, .030, FM(1), None)
    FA = Flames([(0, 0, 0, .26)] * n, 36)
    KD = [Blaze(.60, bags=False) for _ in range(4)]
    b = burghi()
    TW = K.mesh("twl", np.zeros((60, 3)), OK.grid(10, 6), IVOR(), None)
    TW.modifiers.new("s", "SOLIDIFY").thickness = .02
    X1, V1 = np.meshgrid(np.linspace(-1, 1, 10), np.linspace(-1, 1, 6))
    LI = K.light("POINT", (0, 5.0, 1.8), 60, (1, .55, .18), .3)
    keylight(1.35, (0, 1.9, 1.8))

    def anim(t, lt, u):
        w = 2 * PI * 1.35 * t
        hop = .22 * max(0, math.cos(w)) ** 1.0
        x0, y0 = .15, 5.8
        f.R.location, f.R.rotation_euler = (x0, y0, .02 + hop), (0, 0, 0)
        ax = .46 + .03 * math.sin(w)
        f.pose(t, look=(0, 0), wide=.8, brow=.6, tilt=.03 * math.sin(w / 2), blink=lt - 1.8, a=(ax, -.12 + .05 * math.cos(w), .62 + .05 * math.sin(w)), b=(-ax, -.12 + .05 * math.cos(w), .62 + .05 * math.sin(w)))
        Pp = []
        for i in range(13):
            s = -1 + 2 * i / 12
            R_ = 1.08 * math.sqrt(max(0, 1 - s * s * .96))
            Pp.append(Vector((x0 + .50 * s + .30 * s * (1 - s * s) * 1.6, y0 - .12 - R_ * math.sin(w) * .85, .66 + hop * .3 - R_ * math.cos(w) * (.62 if math.cos(w) > 0 else 1.22))))
        A.pts(RP_, Pp)
        off = []
        for i in range(n):
            q = 12 * (i + .5) / n
            j = int(q)
            off.append(Pp[j].lerp(Pp[j + 1], q - j))
        FA.P[:, :3] = np.array([tuple(p) for p in off])
        FA.put(t, 1)
        LI.data.energy = 60 * (1 + .2 * math.sin(12 * t))
        for i, B in enumerate(KD):
            a = w + .6 * i
            B.put(((-2.5, -1.55, 1.95, 2.85)[i], 7.4, .02 + .16 * max(0, math.cos(a))), t + i, 1, (.3 if i < 2 else -.3, 0), 1.1, lt - 1.4 - .5 * i, .1, .05, .05, 0, ((.52, -.2, .55 + .2 * math.sin(a)), (-.52, -.2, .55 + .2 * math.sin(a))), 1 + .06 * math.sin(a), mood=.8)
        bu(T, t, lt, b, -1.75, 5.3, .45, z=.02 + .05 * abs(math.sin(w / 2)), look=(.7, .1), wide=1.35 - .6 * seg(u, .7, .9), brow=1.0, tilt=.06 * math.sin(w / 2) + .15 * seg(u, .7, .9), arms=(1.9 + .30 * math.sin(w), 1.65), blink=lt - 2.5)
        A.put(TW, np.stack([-1.72 + .34 * X1, 5.05 + .10 * np.abs(X1), .92 - .34 * np.abs(X1) ** 1.5 + .06 * V1], -1).reshape(-1, 3))
        dolly(ease(u), (.65, .45, 1.15), (-.35, .65, 1.45), (.25, 6, 1.10), (-.10, 6, 1.12), lerp(24, 25, u), (.05, -.05))
        return {}
    return anim


def s_lit(S, T):
    """The silver man sits in a chair and reads the paper; an expert with a long match lights his shoulder: he burns, turns a page; the expert lays a wet blanket on him, takes it off, ticks a list; again; the third time the man himself holds out his arm without looking."""
    P.air("dawn52", 1.7)
    dunes(0, 92, (1.2, 34), (-18, 18), .12)
    f, e_ = suit(.92), person("expert1", False, False, .92)
    CH = K.empty("chr", (.55, 6.1, .02))
    hb(O.WOOD(1), CH, (0, .10, .22), (.38, .34, .03), bevel=.01)
    for q in (-1, 1):
        cyl(O.WOOD(1), CH, (q * .33, -.18, .11), .03, .22, n=14)
        cyl(O.WOOD(1), CH, (q * .33, .42, .55), .03, 1.1, n=14)
        hb(O.WOOD(1), CH, (q * .42, .10, .50), (.035, .30, .025), bevel=.008)
    hb(O.WOOD(1), CH, (0, .42, .92), (.34, .025, .14), bevel=.02)
    PP = K.mesh("ppr", np.zeros((14 * 6, 3)), OK.grid(14, 6), K.pbr("f_ppr", (.70, .62, .42), .9), None)
    X, V_ = np.meshgrid(np.linspace(-1, 1, 14), np.linspace(-1, 1, 6))
    LL = [hb(INK(), None, (0, 0, -30), (.10, .002, .006), bevel=0) for _ in range(12)]
    FA = Flames([(-.26, -.10, .92, .42), (-.33, -.05, .74, .34), (.24, -.10, .95, .40), (.32, -.06, .72, .32), (0, .05, 1.36, .46), (-.13, 0, 1.30, .36), (.13, 0, 1.30, .36), (-.30, -.10, .52, .30), (.30, -.10, .52, .30)], 37)
    LI = K.light("POINT", (.55, 5.3, 1.3), 0, (1, .55, .18), .3)
    MT = K.empty("mch", (0, 0, 0))
    cyl(O.WOOD(2), MT, (.30, 0, 0), .016, .75, (0, PI / 2, 0), n=12)
    ball(S0.TOM(), MT, (.70, 0, 0), (.045, .03, .03))
    MF = Flames([(0, 0, 0, .15)], 3)
    BK = K.mesh("blk", np.zeros((24 * 16, 3)), OK.grid(24, 16), K.pbr("f_bl", (.10, .27, .20), .95, bump=.8, bscale=30), None)
    BK.modifiers.new("s", "SOLIDIFY").thickness = .03
    A2, Q2 = np.meshgrid(np.linspace(0, 2 * PI, 24), np.linspace(0, 1, 16))
    sm = K.pbr("f_stm", (.62, .54, .38), 1., bump=.5, bscale=3, sss=.2)
    SM = [(ball(sm, None, (0, 0, -30), .1), i / 10, (i * .618) % 1) for i in range(10)]
    keylight(1.4, (0, 1.9, 1.7))
    CY = ((.04, .34), (.34, .62), (.62, 1.02))

    def anim(t, lt, u):
        k = next((i for i, (a, c) in enumerate(CY) if a <= u < c), 0)
        a, c = CY[k]
        w = seg(u, a, c)
        li = seg(w, .10, .22)                                       # the match comes
        fr = seg(w, .22, .34) * (1 - seg(w, .66, .72))
        bl = ease(seg(w, .60, .70)) * (1 - ease(seg(w, .86, .96)))
        if k == 2:
            fr, bl, li = seg(w, .30, .45), 0, seg(w, .12, .30)
        x0, y0 = .55, 6.0
        f.R.location, f.R.rotation_euler = (x0, y0, .10), (0, 0, 0)
        f.pose(t, look=(0, -.4), wide=.6, brow=.0, nod=.10, blink=lt - 1.6, a=(.34, -.40, .66), b=(-.34, -.40, .66) if k < 2 or w > .5 else (-.62, -.14, .92))
        tr = max(0, math.sin(PI * seg(w, .40, .52)))
        A.put(PP, np.stack([x0 + .30 * X * (1 - .25 * tr * (X > 0)), 5.52 + .10 * np.abs(X) - .16 * tr * (X > 0) * X, .70 + .19 * V_], -1).reshape(-1, 3))
        for i, o in enumerate(LL):
            q = -1 if i % 2 else 1
            o.location = (x0 + q * .15, 5.545, .60 + .038 * (i // 2)) if tr < .05 else (0, 0, -30)
            o.rotation_euler = (0, 0, q * .32)
        FA.put(t, ease(fr), 0, (x0, y0 - .25, .10))
        LI.data.energy = 130 * fr * (1 + .2 * math.sin(13 * t))
        ex = lerp(-1.25, -.72, ease(li) * (1 - .4 * seg(w, .3, .5)))
        e_.R.location, e_.R.rotation_euler = (ex, 5.75, .02 + .02 * abs(math.sin(8 * t)) * (0 < li < 1)), (0, 0, .35)
        m_on = w < .34
        e_.pose(t, look=(.6, 0), wide=.9, brow=.5, yaw=.25, blink=lt - 2.2, a=(.46, -.30, .95) if m_on else (.40, -.34, .92 + .02 * math.sin(20 * t)), b=(-.34, -.30, .84))
        hp = Vector((ex + .52, 5.42, .92))
        MT.location, MT.rotation_euler = (hp if m_on else (0, 0, -30)), (0, -.12, 0)
        MF.put(t, 1 if m_on else 0, 0, tuple(hp + Vector((.70, 0, .11))))
        R_ = .08 + .52 * Q2 + .05 * np.sin(7 * A2) * Q2
        top = lerp(2.9, 1.62, bl)
        A.put(BK, np.stack([x0 + R_ * np.cos(A2), y0 - .06 + .80 * R_ * np.sin(A2), top - 1.12 * Q2 ** 1.7 * (.35 + .65 * bl) + .02 * np.sin(6 * t + 5 * A2) * Q2], -1).reshape(-1, 3) if bl > 0 else np.zeros((384, 3)) + np.array([0, 0, -30]))
        for o, p, c_ in SM:
            q = seg(w, .68 + .12 * p, .92 + .12 * p) if k < 2 else 0
            o.location = (x0 + .6 * (c_ - .5), 5.7, 1.2 + 1.2 * q) if 0 < q < 1 else (0, 0, -30)
            o.scale = (.05 + .14 * math.sin(PI * q),) * 3
        dolly(ease(u), (-.55, .55, 1.45), (.45, .95, 1.40), (-.15, 6, 1.00), (.10, 6, .98), lerp(24, 27, u), (-.05, .05))
        return {}
    return anim


def s_runs(S, T):
    """Burghi raises a finger for the children; a tiny flame jumps on his helmet; he looks up; and he is gone: only dust and the finger's shadow; he goes through the wall of the station: a hole in the shape of Burghi, helmet and wheel; behind it he comes back once more and waves."""
    P.air("stat52", 1.45)
    TIL = K.pbr("f_tl2", (.040, .20, .155), .25, coat=.7, bump=.6, bscale=6)
    PLA = K.pbr("f_pla", (.46, .33, .145), .9, bump=.4, bscale=20)
    n, m = 150, 90
    X, Z_ = np.meshgrid(np.linspace(-6, 6, n), np.linspace(0, 5, m))
    hx = 1.35

    def inside(x, z_):
        x = x - hx
        return (x / .33) ** 2 + ((z_ - 1.22) / .30) ** 2 < 1 or (x / .46) ** 2 + ((z_ - 1.44) / .10) ** 2 < 1 or (x / .27) ** 2 + ((z_ - .60) / .27) ** 2 < 1 or (abs(x) < .07 and z_ < 1.0) or (abs(x) < .09 and z_ < .35) or (abs(x) < .62 and abs(z_ - .72 - .35 * max(0, abs(x) - .2)) < .06) or (abs(x) < .10 and 1.4 < z_ < 1.66)
    F = OK.grid(n, m)
    xc, zc = X.reshape(-1), Z_.reshape(-1)
    CE = [(f, np.mean(xc[list(f)]), np.mean(zc[list(f)])) for f in F]
    Y = 7.0 + 0 * X
    WL = []
    for lo, hi, mt in ((-1, 1.5, TIL), (1.5, 9, PLA)):
        a = [f for f, x, z_ in CE if lo <= z_ < hi and not inside(x, z_)]
        c = [f for f, x, z_ in CE if lo <= z_ < hi and inside(x, z_)]
        for q, fs in enumerate((a, c)):
            if fs:
                o = K.mesh("wal", np.stack([X, Y, Z_], -1).reshape(-1, 3), fs, mt, None, smooth=False)
                o.modifiers.new("s", "SOLIDIFY").thickness = -.10
                if q:
                    WL.append(o)
    hb(MUST(), None, (-2.4, 6.98, 1.52), (3.2, .03, .03), bevel=.01)
    hb(MUST(), None, (4.1, 6.98, 1.52), (2.2, .03, .03), bevel=.01)
    hb(O.WOOD(0), None, (0, 4.4, -.06), (9, 2.6, .05), bevel=0)
    hb(DUNE(), None, (0, 11, -.10), (12, 4.2, .05), bevel=0)
    K.light("AREA", (1.4, 10.5, 3.2), 420, (1, .80, .46), 3, (1.4, 7.5, .9))
    ball(glow("f_sun", (1, .64, .16), 1.5), None, (2.6, 24, 3.0), 1.5)
    b = burghi()
    BZ = Blaze(.30, bags=False)
    r = random.Random(4)
    DU = [(ball(K.pbr("f_dst", (.60, .46, .24), .95, alpha=.5), None, (0, 0, -30), .05), r.gauss(0, 1), r.gauss(0, 1), r.random()) for _ in range(40)]
    BR = [(hb((TILE(), K.pbr("f_pla", (.46, .33, .145), .9))[i % 2], None, (0, 0, -30), (.07, .03, .05), bevel=.006), r.gauss(0, 1), r.random(), r.uniform(0, 6)) for i in range(30)]
    keylight(1.35, (0, 2.0, 1.7))

    def anim(t, lt, u):
        j = seg(u, .36, .44)
        go = seg(u, .60, .68)
        bk = ease(seg(u, .84, .91))
        for o in WL:
            o.location.z = 0 if go < .75 else -30
        fg = ease(seg(u, .04, .12))
        if go < 1:
            p = (lerp(-.35, hx, go), lerp(4.9, 7.4, go ** 1.3), .02 + .04 * abs(math.sin(5 * t)))
            rt = .05 + .5 * (go > 0)
        else:
            p, rt = (hx + .15 * math.sin(3 * t) * bk, 8.4, lerp(-3, .02, 1 if bk > 0 else 0) + .0), -.1
        lk = (0, 0) if u < .46 else (0, 1.0)
        bu(T, t, lt, b, p[0], p[1], rt, z=p[2] if go < 1 or bk > 0 else -30, look=lk if go < 1 else (0, 0), wide=1.2 + .6 * (u > .48), brow=1.0, tilt=.04 * math.sin(3 * t), nod=.03, arms=(1.6 + 1.0 * fg if go < 1 else 2.6 + .3 * math.sin(11 * t), 1.65), blink=lt - 1.8 if u < .46 else 9)
        BZ.put((-.35 + 1.6 * (1 - j), 4.86, lerp(.6, 1.72, j) + .6 * math.sin(PI * j)) if 0 < j and go < .1 else (0, 0, -30), t, 1, (0, -.3), 1.2, 9, 0, 0, 0, 0, mood=.9)
        for o, a, c, q in DU:
            e = seg(u, .605 + .06 * q, .74 + .12 * q)
            s0 = Vector((-.35, 4.9, .3)).lerp(Vector((hx, 6.8, .7)), q)
            o.location = s0 + Vector((a * .35 * (.3 + e), -.3 * e, c * .22 * (.4 + e) + .3 * e)) if 0 < e < 1 else (0, 0, -30)
            o.scale = (.05 + .20 * math.sin(PI * e),) * 3
        for o, a, q, f in BR:
            e = seg(u, .665, .80 + .06 * q)
            o.location = (hx + .35 * a * (.4 + 1.6 * e), 6.8 - 1.4 * e * q, max(.05, .3 + 1.3 * q + .9 * e - 3.4 * e * e)) if e > 0 else (0, 0, -30)
            o.rotation_euler = (f + 6 * e, 5 * e, f)
        dolly(ease(u), (-.25, 1.25, 1.35), (.45, .75, 1.50), (-.25, 6, 1.12), (.55, 6, 1.18), lerp(28, 24, u), (-.04, .05))
        return {}
    return anim
