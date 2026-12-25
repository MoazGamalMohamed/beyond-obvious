"""FILM 51, scene 11: a hole in the hill.

Lines: 0 Z at first... the man refused to show them the way! | 1 B give him sweets with grapes! | 2 Z Nizar told him why they were searching... and he said: I shall show you! | 3 B and they climbed the hill? and found what? | 4 Z a hole with a purple wall... and on it yellow lines! | 5 B like the stones in the box! we have found the house! | 6 Z and they dug there... and new bones came out! | 7 B sir! your legs have arrived! why are they short?! | 8 Z these are really his legs! he will not jump like the kangaroo after today!"""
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
SOURCES = [(0, 0, "National Geographic"), (2, 2, "National Geographic"), (4, 4, "National Geographic"), (6, 6, "National Geographic"), (8, 8, "National Geographic")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_no)), dict(t0=w(1) - .3, f=live(s_bribe)), dict(t0=w(2) - .3, f=live(s_story)), dict(t0=w(3) - .3, f=live(s_climb)),
            dict(t0=w(4) - .3, f=live(s_hole)), dict(t0=w(5) - .3, f=live(s_home)), dict(t0=w(6) - .3, f=live(s_dig)), dict(t0=w(7) - .3, f=live(s_legs)),
            dict(t0=w(8) - .3, f=live(s_short))]


def PLUM():
    """The stone of the hill: plum with a breath of rust."""
    return K.pbr("b_plm", (.125, .036, .052), .92, bump=1.1, bscale=7, col2=(.20, .070, .048), cscale=2.2)


def jeep(par=None, m=None):
    """An old field car, nose to +x, 2.2 long; returns (E, wheels)."""
    E = K.empty("jep", (0, 0, 0), par)
    m = m or MUST()
    hb(m, E, (0, 0, .62), (1.05, .46, .20), bevel=.05)
    hb(m, E, (.72, 0, .86), (.34, .42, .08), bevel=.04)
    hb(m, E, (-.35, 0, 1.52), (.70, .46, .03), bevel=.02)
    for x in (-1.02, .33):
        for q in (-1, 1):
            K.tube("jep", [(x, q * .43, .80), (x - (.10 if x > 0 else 0), q * .43, 1.50)], .022, INK(), E)
    hb(K.pbr("b_gls", (.60, .74, .56), .05, alpha=.10, coat=1.), E, (.30, 0, 1.16), (.015, .40, .30), (0, -.14, 0), bevel=0)
    ball(OLIV(), E, (-.6, 0, 1.68), (.32, .30, .15))
    hb(LEATHER(), E, (.0, .05, 1.64), (.22, .28, .09), bevel=.03)
    for q in (-1, 1):
        ball(glow("b_hlt", (1, .80, .44), 1.6), E, (1.05, q * .30, .68), (.03, .08, .08))
    W = []
    for x in (-.66, .68):
        for q in (-1, 1):
            w = cyl(INK(), E, (x, q * .44, .30), .30, .18, (PI / 2, 0, 0), n=40)
            hb(BRAS(), w, (0, 0, .10 if q < 0 else -.10), (.15, .03, .006), bevel=0)
            hb(BRAS(), w, (0, 0, .10 if q < 0 else -.10), (.03, .15, .006), bevel=0)
            W.append(w)
    return E, W


def hill(seed=1, y=9.5, k=1., x0=0.):
    """The plum-coloured hill with yellow bands and a flat dark top."""
    n, m = 70, 30
    X, V_ = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, m))
    pr = 3.4 * k * np.clip(1.25 - np.abs(X) ** 2.2 * 1.25, 0, 1)
    zz = np.minimum(V_ * 3.4 * k, pr) + .05 * np.sin(9 * X + seed) * V_
    yy = y - 1.6 * (1 - V_) ** 1.3 + .10 * np.sin(11 * X + 3 * V_ + seed)
    K.mesh("hil", np.stack([x0 + 6.4 * X, yy, zz], -1).reshape(-1, 3), OK.grid(n, m), PLUM(), None)
    for i in range(5):
        v = .16 + .17 * i
        pts = []
        for x in np.linspace(-.98, .98, 40):
            top = 3.4 * k * max(0, min(1, 1.25 - abs(x) ** 2.2 * 1.25))
            z_ = v * 3.4 * k + .06 * math.sin(7 * x + i)
            if z_ < top - .05:
                pts.append((x0 + 6.4 * x, y - 1.6 * (1 - z_ / (3.4 * k)) ** 1.3 - .06 + .10 * math.sin(11 * x + 3 * z_ / (3.4 * k) + seed), z_))
        if len(pts) > 3:
            K.tube("bnd", pts, .055, MUST(), None, [.4, 1, .7, 1.2, .8, 1, .5])


def s_no(S, T):
    """The man with the moustache has sat down on a stone, arms folded, face away; the moustache points down on both sides; Nizar kneels, friends hold up the sketch, a flower, a hen: he turns to the other side; the sun waits."""
    P.air("dusk51", 1.6)
    h = dunes(0, 81, (1.5, 26), (-14, 14), .18)
    ball(glow("b_sun", (1, .52, .16), 1.4), None, (3.4, 24, 3.0), 1.3)
    for x in (-4.6, 4.9):
        palm(None, (x, 10, h(x, 10) - .05), 2.3, .14, int(x * 3))
    ST = K.prim("uv_sphere", "stn", K.pbr("b_st1", (.40, .24, .11), .95, bump=1.1, bscale=6), None, loc=(.35, 6.0, .18), scale=(.52, .42, .34), segments=28, ring_count=16)
    del ST
    f = tashman(1.18)
    n_ = nizar(1.)
    a_ = friend(1.0)
    HN = K.empty("hen", (0, 0, 0))
    ball(IVOR(), HN, (0, 0, .20), (.18, .12, .14))
    ball(IVOR(), HN, (-.15, 0, .36), (.075, .07, .085))
    K.prim("cone", "hen", S0.TOM(), HN, loc=(-.25, 0, .35), rot=(0, -PI / 2, 0), radius1=.022, radius2=.003, depth=.07, vertices=10)
    ball(S0.TOM(), HN, (-.15, 0, .45), (.045, .015, .035))
    he = Eyes(HN, (-.17, -.06, .39), .30, .04)
    FW = K.empty("flw", (0, 0, 0))
    for i in range(7):
        a = i * 2 * PI / 7
        ball(MUST(), FW, (.07 * math.cos(a), 0, .07 * math.sin(a)), (.045, .012, .045))
    ball(LEATHER(), FW, (0, -.01, 0), (.04, .02, .04))
    K.tube("flw", [(0, .01, -.03), (.02, .01, -.20), (0, .01, -.34)], .009, OLIV(), FW)
    keylight(1.35, (0, 1.6, 1.8))

    def anim(t, lt, u):
        k = ease(seg(u, .34, .44)) - ease(seg(u, .66, .76))
        f.R.location = (.35, 6.0, .20)
        f.R.rotation_euler.z = lerp(.85, -.85, k)
        f.pose(t, (lerp(.6, -.6, k), .5), .0, -.5, lerp(.25, -.25, k), -.10, 0, -.04, 0, lt - 1.4, a=(.06, -.38, .66), b=(-.06, -.40, .60))
        f.mst.scale = (1, 1, 1)
        for i, o in enumerate(f.mst.children):
            o.rotation_euler = (0, (.42 + .04 * math.sin(3 * t)) * (-1) ** (i + 1) * -1, 0)
        n_.R.location, n_.R.rotation_euler.z = (-1.35, 5.5, -.12), .85
        n_.pose(t, (.6, .4), .9, 1.0, 0, -.05, .06 * math.sin(3 * t), .10, 0, lt - 1.8, a=(.30, -.46, .86 + .05 * math.sin(5 * t)), b=(-.02, -.48, .86 + .05 * math.sin(5 * t)))
        a_.R.location, a_.R.rotation_euler.z = (2.05, 5.6, .02), -.80
        up = ease(seg(u, .40, .50))
        a_.pose(t, (-.5, .1), .7, .9, 0, 0, 0, .06, 0, lt - 2.2, a=(.30, -.40, lerp(.62, 1.05, up)), b=(-.34, -.42, lerp(.62, 1.05, up)))
        bpy.context.view_layer.update()
        HN.location = a_.B.matrix_world @ Vector((-.02, -.48, lerp(.52, .95, up)))
        HN.rotation_euler = (0, .10 * math.sin(6 * t), 0)
        he.put((-.4, .1), .9, lt - 1.6, .3)
        FW.location = n_.B.matrix_world @ Vector((.14, -.52, 1.16 + .05 * math.sin(5 * t)))
        FW.rotation_euler = (0, .2 * math.sin(3 * t), 0)
        dolly(ease(u), (-.65, .35, 1.35), (.65, .65, 1.45), (.10, 6, 1.10), (.35, 6, 1.10), lerp(23, 25, u), (.04, -.04))
        return {}

    return anim


def friend(s=1.):
    """The friend with the cap."""
    f = folk("sailor", (0, 0, 0), 0, s)
    ball(PETR(), f.B, (0, .30, .74), (.22, .15, .26))
    return f


def s_bribe(S, T):
    """Burghi comes with a tray like a waiter: under a silver dome lies one bunch of grapes made of sweets; lifts it: light, angels' fanfare of steam; one of them is stone, he bites it himself in politeness; crack."""
    P.air("dusk51", 1.6)
    h = dunes(0, 83, (1.5, 26), (-14, 14), .18)
    for x in (-4.0, 3.4, 5.6):
        palm(None, (x, 10.5, h(x, 10.5) - .05), 2.3, .14, int(x * 3))
    f = tashman(1.2)
    b = clerk()
    TR = K.empty("try", (0, 0, 0))
    cyl(STEEL(), TR, (0, 0, 0), .52, .03, n=60)
    ring(BRAS(), TR, (0, 0, .015), .52, .018)
    GP = K.empty("gra", (0, 0, .06), TR)
    r = random.Random(4)
    gm = K.pbr("b_grp", (.10, .018, .040), .22, coat=1.)
    for j in range(5):
        for i in range(6 - j):
            a = 2 * PI * i / max(1, 6 - j) + .4 * j
            q = .030 * (6 - j) * (1 if j < 5 else 0)
            ball(gm, GP, (q * math.cos(a), q * math.sin(a), .06 + .085 * j), .062 + .006 * r.random())
    K.tube("gra", [(0, 0, .46), (.02, 0, .56), (.09, 0, .60)], .016, LEATHER(), GP)
    ball(OLIV(), GP, (.10, 0, .52), (.10, .02, .06), (0, .5, 0))
    DM = K.empty("dom", (0, 0, 0))
    V.lathe("dom", [(.48, 0), (.47, .18), (.36, .42), (.15, .55), (0, .57)], STEEL(), DM, n=60)
    ball(BRAS(), DM, (0, 0, .61), .05)
    RY = [K.tube("ray", [(0, 0, 0), (0, 0, 1)], .012, glow("b_ray", (1, .76, .32), 1.6), None, [1, .2]) for _ in range(11)]
    LI = K.light("POINT", (0, 0, 0), 10, (1, .74, .36), .1)
    keylight(1.35, (0, 1.8, 1.7))

    def anim(t, lt, u):
        x = lerp(-4.2, -1.05, ease(seg(u, .0, .26)))
        w = .03 * math.sin(9 * t)
        bu(T, t, lt, b, x - .55, 5.35, .42, z=.05, look=(.7, .2), wide=1.1, brow=.8, tilt=.06 * math.sin(3 * t), arms=(1.6 + .8 * ease(seg(u, .28, .38)), 1.75), blink=lt - 1.9)
        TR.location, TR.rotation_euler = (x + .30, 5.0, 1.02 + w), (.10, .03 * math.sin(7 * t), 0)
        op = ease(seg(u, .30, .42))
        DM.location = Vector(TR.location) + Vector((-.75 * op, .10 * op, .03 + .85 * op))
        DM.rotation_euler = (.10, -.6 * op, 0)
        GP.rotation_euler = (0, 0, .8 * t)
        GP.scale = (1 + .06 * math.sin(6 * t) * op,) * 3
        LI.location, LI.data.energy = (x + .30, 4.7, 1.7), 60 * op
        for i, o in enumerate(RY):
            a = PI * i / 10
            c = Vector((x + .30, 5.25, 1.26))
            d = Vector((math.cos(a), 0, math.sin(a)))
            q = ease(seg(u, .36, .46))
            A.pts(o, [c + d * .44, c + d * (.44 + .32 * q * (1 + .25 * math.sin(6 * t + i)))] if q > 0 else [(0, 0, -9), (0, 0, -9.1)])
        k = ease(seg(u, .52, .66))
        f.R.location, f.R.rotation_euler.z = (1.45, 6.0, .02), lerp(1.2, -.65, k)
        f.pose(t, (lerp(.4, -.6, k), lerp(.3, -.3, k)), .5 * k, lerp(-.5, .8, k), 0, .06 * k, 0, .10 * k, 0, lt - 1.4, a=(.06 + .3 * k, -.38, .66), b=(-.06 - .32 * k, -.40, .62 + .28 * k))
        for i, o in enumerate(f.mst.children):
            o.rotation_euler = (0, lerp(.42, -.18 + .10 * math.sin(9 * t), k) * (-1) ** i, 0)
        dolly(ease(u), (.45, .55, 1.35), (-.15, 1.05, 1.55), (-.05, 5.8, 1.20), (.05, 5.8, 1.25), lerp(23, 25, u), (-.05, .05))
        return {}
    return anim


def s_story(S, T):
    """Night, a fire of thorn wood; Nizar tells with both hands; the smoke draws the story over the flames: the animal with the sail, the burning house, the photograph, the boy; the moustache rises slowly at both ends; the man gets up and points with his stick."""
    P.air("nite51", 1.6)
    h = dunes(0, 85, (1.5, 26), (-14, 14), .14, K.pbr("b_dnn", (.16, .095, .040), .95, bump=.8, bscale=12))
    stars(220, 5, (22, 38))
    for i in range(6):
        a = i * PI / 3
        cyl(O.WOOD(0), None, (.05 + .26 * math.cos(a), 5.6 + .22 * math.sin(a), .10), .045, .62, (1.25, 0, a + PI / 2), n=14)
    FL = [K.mesh("fla", np.zeros((3, 3)), [(0, 1, 2)], glow("b_fl%d" % (i % 3), ((1, .30, .040), (1, .55, .10), (.92, .18, .030))[i % 3], 1.2), None, smooth=False) for i in range(9)]
    LI = K.light("POINT", (.05, 5.2, .75), 180, (1, .55, .20), .12)
    sm = K.pbr("b_smk", (.62, .44, .22), .95, emit=(.62, .40, .16), es=.35)
    SP_ = Spino("croc", "short", "thin", sail=sm, m=sm)
    HS = K.empty("phs", (0, 0, 0))
    hb(sm, HS, (0, 0, .28), (.42, .012, .28), bevel=0)
    K.mesh("phs", np.array([(-.52, 0, .56), (.52, 0, .56), (0, 0, .90)]), [(0, 1, 2)], sm, HS, smooth=False)
    BY = K.empty("boy", (0, 0, 0))
    ball(sm, BY, (0, 0, .62), (.17, .02, .17))
    hb(sm, BY, (0, 0, .28), (.13, .012, .20), bevel=.05)
    hb(sm, BY, (.22, 0, .34), (.17, .012, .13), (0, -.3, 0), bevel=0)
    PF = [(ball(sm, None, (0, 0, -9), .1), i / 24) for i in range(24)]
    f, n_ = tashman(1.12), nizar(1.0)
    K.tube("stk", [(0, 0, 0), (0, 0, .1)], .01, O.WOOD(2), None).location = (0, 0, -9)
    SK_ = K.tube("stk", [(0, 0, 0), (0, 0, 1.0), (.03, 0, 1.5)], .024, O.WOOD(2), None, [.8, 1, 1.2])
    ss = random.Random(3)
    SPK = [(ball(glow("b_spk", (1, .58, .16), 2.4), None, (0, 0, -9), .012), ss.uniform(-1, 1), ss.random()) for _ in range(30)]
    keylight(.9, (0, 1.6, 1.7))

    def anim(t, lt, u):
        for i, o in enumerate(FL):
            hh = .42 + .20 * math.sin(9 * t + 2 * i) + .12 * math.sin(17 * t + i)
            x = .05 - .24 + .06 * i
            A.put(o, np.array([(x - .09, 5.55 - .012 * i, .08), (x + .09, 5.55 - .012 * i, .08), (x + .05 * math.sin(11 * t + i), 5.55 - .012 * i, .08 + hh * (1 - .10 * abs(i - 4)))]))
        LI.data.energy = 180 * (1 + .18 * math.sin(13 * t) + .1 * math.sin(23 * t))
        for o, p in PF:
            e = (.32 * t + p) % 1
            o.location = (.05 + .22 * math.sin(7 * e + 2 * t) * e, 5.9, .7 + 1.3 * e)
            o.scale = (.04 + .08 * e, .03, .05 + .07 * e)
        for o, x, p in SPK:
            e = (.6 * t + p) % 1
            o.location = (.05 + .5 * x * e, 5.5, .4 + 2.4 * e)
        A_ = lambda a, c: ease(seg(u, a, a + .06)) * (1 - ease(seg(u, c - .05, c)))        # noqa: E731
        k1, k2, k3 = A_(.06, .28), A_(.27, .46), A_(.45, .68)
        wv = .05 * math.sin(2 * t)
        SP_.put(t, (-.55, 6.6, 1.95 + wv) if k1 > .01 else (0, 0, -30), 0, .74 * max(.01, k1), .05, (.5, .42, .05), .3, (0, 0), 1, 9, 0, .12)
        SP_.ey.E.scale = (.001,) * 3
        HS.location, HS.scale = (.05, 6.6, 1.95 + wv) if k2 > .01 else (0, 0, -30), (1.35 * max(.01, k2),) * 3
        BY.location, BY.scale = (.05, 6.6, 1.95 + wv) if k3 > .01 else (0, 0, -30), (1.35 * max(.01, k3),) * 3
        g = math.sin(4 * t)
        n_.R.location, n_.R.rotation_euler.z = (-1.45, 5.9, h(-1.45, 5.9) - .10), .80
        n_.pose(t, (.5, .2), .8, .8, 0, 0, .05 * g, .06, .5 * abs(math.sin(8 * t)), lt - 1.6, a=(.40, -.36, .86 + .16 * g), b=(-.34, -.42, .86 - .16 * g))
        s = ease(seg(u, .72, .84))
        f.R.location, f.R.rotation_euler.z = (1.65, 5.9, h(1.65, 5.9) - .30 + .30 * s), lerp(-.75, -.30, s)
        f.pose(t, (lerp(-.6, .5, s), .2), .5 + .4 * s, .4 + .4 * s, 0, 0, 0, .04, 0, lt - 2.1, a=(lerp(.32, .56, s), lerp(-.38, -.24, s), lerp(.62, 1.02, s)), b=(-.34, -.36, .62))
        up = ease(seg(u, .30, .72))
        for i, o in enumerate(f.mst.children):
            o.rotation_euler = (0, lerp(.42, -.22, up) * (-1) ** i, 0)
        bpy.context.view_layer.update()
        p = f.B.matrix_world @ Vector((lerp(.32, .56, s), lerp(-.42, -.28, s), lerp(.62, 1.02, s)))
        SK_.location = p + Vector((0, 0, -.65 * (1 - s)))
        SK_.rotation_euler = (0, lerp(.05, 1.05, s), 0)
        dolly(ease(u), (-.6, .25, 1.35), (.55, .35, 1.55), (-.05, 6, 1.45), (.15, 6, 1.40), lerp(23, 24, u), (.04, -.04))
        return {}
    return anim


def s_climb(S, T):
    """A car between stones, up, up, wheels in the air; the plum-coloured hill in stripes stands over them like a cake; on foot, on a rope: the man first, robe in the wind, then Nizar, the friend, Ziad, and at the end Burghi, hanging like a flag."""
    P.air("sand51", 1.55)
    hill(3, 9.8, 1.25, .6)
    h = dunes(0, 87, (1.5, 9.4), (-14, 14), .08)
    J_, W = jeep()
    f, n_, c_ = tashman(.78), nizar(.72), friend(.72)
    z = ziad((0, 0, 0))
    b = clerk()
    RP = K.tube("rpe", [(0, 0, .1 * i) for i in range(13)], .018, MUST(), None)
    r = random.Random(6)
    ST = [(purple(None, (0, 0, -9), r.uniform(.05, .13), i), r.uniform(-1, 1), r.random()) for i in range(14)]
    keylight(1.45, (0, 1.4, 2.0))

    def path(q):
        """The way up over the front of the hill."""
        q = max(0., q)
        return Vector((-3.9 + 5.2 * q, 7.35 + 1.25 * q, .10 + 2.95 * q ** 1.1))

    def anim(t, lt, u):
        jx = lerp(-6.5, -4.35, ease(seg(u, 0, .22)))
        J_.location = (jx, 6.1, h(jx, 6.1) + .12 * abs(math.sin(9 * t)) * (u < .22))
        J_.rotation_euler = (0, -.10 * math.sin(9 * t) * (u < .22), 0)
        for w in W:
            w.rotation_euler = (PI / 2, 0, 0)
            w.rotation_euler.rotate_axis("Z", -3.3 * jx)
        q0 = lerp(.12, .92, ease(seg(u, .06, 1.02)))
        st = 6 * t
        P_ = []
        for i, g in enumerate((f, n_, c_)):
            p = path(max(0, q0 - .17 * i))
            g.R.location, g.R.rotation_euler.z = p + Vector((0, -.10, .04 * abs(math.sin(st + i)))), .95
            g.pose(t, (.4, .5), .5, .5, 0, -.08, .05 * math.sin(st + i), .16, 0, lt - 1.2 - .3 * i, a=(.42, -.30, .84 + .10 * math.sin(st + i)), b=(-.34, -.34, .74))
            P_.append(p + Vector((0, -.34, .62)))
        p = path(max(-.1, q0 - .52))
        z.scale = (.78,) * 3
        z.location = p + Vector((0, -.10, .03 * abs(math.sin(st))))
        zi(T, t, z, (.40, -.30, 1.10 + .06 * math.sin(st), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.55, pitch=-.12, lean=.12, brows=.9, blink=lt - 1.9)
        P_.append(p + Vector((0, -.34, .80)))
        w = math.sin(3.4 * t)
        e = path(max(-.15, q0 - .72)) + Vector((-.25, -.65, .25 + .10 * w))
        bu(T, t, lt, b, e.x, e.y, .4, z=e.z, look=(.6, .6), wide=1.4, brow=1.2, tilt=.45 + .14 * w, arms=(2.2, 2.5), blink=lt - 1.5)
        P_.append(e + Vector((.40, -.10, 1.10)))
        pts = []
        for a, c in zip(P_, P_[1:]):
            pts += [a.lerp(c, j / 3) - Vector((0, 0, .10 * math.sin(PI * j / 3))) for j in range(3)]
        A.pts(RP, pts + [P_[-1]])
        for o, x, p_ in ST:
            k = (.5 * t + p_) % 1
            q = path(max(0, .9 - 1.0 * k))
            o.location = q + Vector((.5 * x, -.30, .10 + .25 * abs(math.sin(9 * k))))
            o.rotation_euler = (0, -9 * k, 0)
        dolly(ease(u), (-1.8, .4, 1.15), (.35, -.35, 2.05), (-2.2, 8, 1.35), (.10, 8, 2.25), lerp(23, 23, u), (-.05, .05))
        return {}
    return anim


def wall(y=7.6, seed=3, W_=6.5, H_=5.0):
    """The wall of the hole: plum stone in blocks, thick yellow veins, a pit before it."""
    n, m = 90, 40
    X, Z_ = np.meshgrid(np.linspace(-W_, W_, n), np.linspace(-.3, H_, m))
    Y = y + .16 * np.sin(1.7 * X + seed) * np.cos(1.3 * Z_) + .10 * np.sin(4.1 * X + 2.2 * Z_) + .07 * np.sin(9 * Z_ + X)
    K.mesh("wll", np.stack([X, Y, Z_], -1).reshape(-1, 3), OK.grid(n, m), PLUM(), None)

    def f(x, z_):
        return y + .16 * math.sin(1.7 * x + seed) * math.cos(1.3 * z_) + .10 * math.sin(4.1 * x + 2.2 * z_) + .07 * math.sin(9 * z_ + x)
    r = random.Random(seed)
    VN = []
    for i in range(int(H_ * 1.8)):
        z0, a = .35 + .50 * i, r.uniform(-.20, .20)
        pts = []
        for x in np.linspace(-W_, W_, 40):
            z_ = z0 + a * x * .5 + .11 * math.sin(1.3 * x + i) + .05 * math.sin(4 * x + 2 * i)
            pts.append((x, f(x, z_) - .015, z_))
        VN.append(K.tube("vei", pts, .042 + .020 * (i % 3), K.pbr("b_vei", (.78, .50, .085), .6, coat=.3, emit=(.8, .45, .06), es=.12), None, [.3, 1, .5, 1.2, .7, 1, .4]))
    return f, VN


def s_hole(S, T):
    """The man draws away a mat of palm leaves like a curtain: behind it the wall glows in the slanting light, plum with golden veins; everybody's faces turn gold; Ziad lays a hand on a vein and follows it along."""
    P.air("dusk51", 1.6)
    wall()
    dunes(0, 91, (1.2, 7.6), (-7, 7), .04, PLUM())
    n, k = 40, 20
    X, Z_ = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, k))
    MT = K.mesh("mat", np.zeros((n * k, 3)), OK.grid(n, k), K.pbr("b_mtt", (.44, .33, .12), .95, bump=1.4, bscale=34, col2=(.30, .22, .075), cscale=5), None)
    cyl(O.WOOD(1), None, (0, 6.65, 3.02), .035, 9.4, (0, PI / 2, 0), n=16)
    f, n_ = tashman(1.1), nizar(1.05)
    z = ziad((0, 0, 0))
    SPT = K.light("SPOT", (-5.0, 2.4, 5.2), 100, (1, .78, .42), .2, (.6, 7.6, 1.4), angle=52)
    r = random.Random(4)
    DU = [(ball(glow("b_gdu", (1, .72, .28), 1.8), None, (0, 0, -9), .010), r.uniform(-3.5, 3.5), r.random(), r.uniform(4.8, 7)) for _ in range(60)]
    keylight(1.25, (0, 1.8, 1.7))

    def anim(t, lt, u):
        op = ease(seg(u, .10, .40))
        w = lerp(8.6, 1.1, op)
        fo = lerp(.03, .16, op)
        A.put(MT, np.stack([4.3 - w * (1 - X), 6.62 + fo * np.sin(26 * X + 2 * t * (op < 1) * op) - .15 * np.sin(PI * op) * (1 - X), 3.0 - 2.95 * Z_], -1).reshape(-1, 3))
        SPT.data.energy = 200 + 2600 * op
        x = 4.3 - w
        f.R.location, f.R.rotation_euler.z = (max(-3.6, x) + .15, 6.05, .04 * abs(math.sin(7 * t)) * (0 < op < 1)), lerp(.9, -.35, seg(u, .40, .50))
        f.pose(t, (-.4, .1), .4, .6, 0, 0, 0, .05, 0, lt - 1.7, a=(.36, lerp(-.10, -.26, op), 1.02) if op < 1 else (.36, -.26, .62), b=(-.36, -.30, .70) if op < 1 else (-.56, -.26, 1.00))
        f.mst.rotation_euler = (0, .06 * math.sin(5 * t), 0)
        ga = ease(seg(u, .34, .50))
        n_.R.location, n_.R.rotation_euler.z = (-2.55, 5.5, .02), 2.2 - .5 * ga
        n_.pose(t, (.2, .4), 1. * ga, .9 * ga, 0, -.10 * ga, 0, 0, .6 * ga, lt - 9, a=(.40, -.30, lerp(.62, 1.1, ga)), b=(-.40, -.30, lerp(.62, 1.1, ga)))
        zx = lerp(-1.35, .55, ease(seg(u, .46, .95)))
        z.location = (zx, 6.55, .02)
        zi(T, t, z, (.56, -.02, 1.30 + .11 * math.sin(1.3 * zx), .1, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=.50, pitch=-.04, lean=.02, brows=1.0, blink=lt - 2.2)
        for o, dx, p, y in DU:
            e = (.12 * t + p) % 1
            o.location = (dx + .3 * math.sin(5 * e), y, .2 + 2.8 * e) if op > .5 else (0, 0, -9)
        dolly(ease(u), (.6, .1, 1.55), (-.35, .85, 1.55), (.20, 6.8, 1.50), (-.10, 6.8, 1.42), lerp(23, 25, u), (-.04, .04))
        return {}
    return anim


def s_home(S, T):
    """Burghi holds the stone from the box against the wall: it fits into a gap, click; he hangs up a door plate, puts down a mat, a flower pot; rings; the customer behind him cries with joy into a handkerchief as big as a sheet."""
    P.air("dusk51", 1.6)
    wall(7.4, 5)
    dunes(0, 93, (1.2, 7.4), (-7, 7), .04, PLUM())
    PT = purple(None, (0, 0, 0), .30, 21)
    ball(INK(), None, (-1.0, 7.20, 1.42), (.33, .05, .25))
    PL = K.empty("plt", (0, 0, 0))
    hb(BRAS(), PL, (0, 0, 0), (.42, .02, .17), bevel=.02)
    o = K.tube("plt", [(-.26, -.03, -.05), (-.10, -.03, .0), (.06, -.03, .09), (.16, -.03, .02), (.26, -.03, -.05)], .014, INK(), PL)
    del o
    MT = hb(S0.TOM(), None, (0, 0, -9), (.62, .34, .015), bevel=.004)
    PO = K.empty("pot", (0, 0, 0))
    V.lathe("pot", [(0, 0), (.15, 0), (.20, .26), (.23, .27), (.23, .32), (0, .32)], K.pbr("b_trc", (.52, .20, .070), .8), PO, n=30)
    for i in range(5):
        a = i * 1.25
        K.tube("pot", [(0, 0, .3), (.10 * math.cos(a), .10 * math.sin(a), .52), (.18 * math.cos(a), .18 * math.sin(a), .62 + .05 * (i % 2))], .012, OLIV(), PO)
        ball(MUST(), PO, (.18 * math.cos(a), .18 * math.sin(a), .66 + .05 * (i % 2)), (.06, .06, .05))
    b = clerk()
    Sp = Spino("croc", "long", "thin")
    n, k = 16, 12
    X, Z_ = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, k))
    HK = K.mesh("hnk", np.zeros((n * k, 3)), OK.grid(n, k), IVOR(), None)
    K.light("SPOT", (-4.0, 2.4, 5.0), 1500, (1, .78, .42), .2, (-.4, 7.4, 1.2), angle=52)
    keylight(1.3, (0, 1.8, 1.7))

    def anim(t, lt, u):
        q = ease(seg(u, .06, .24))
        hd = Vector((-1.42, 5.4, 1.10))
        PT.location = hd.lerp(Vector((-1.0, 7.10, 1.42)), q) + Vector((0, 0, .2 * math.sin(PI * q)))
        PT.rotation_euler = (0, 2 * (1 - q), 1.5 * (1 - q))
        p = ease(seg(u, .34, .46))
        PL.location, PL.rotation_euler = Vector((-1.0, 5.2, 1.0)).lerp(Vector((.05, 7.08, 1.78)), p) if u > .30 else (0, 0, -9), (0, 1.2 * (1 - p) + .15 * math.sin(20 * t) * math.exp(-10 * max(0, u - .46)) * (p >= 1), 0)
        m = ease(seg(u, .52, .60))
        MT.location = (.05, 6.35, lerp(1.4, .05, m)) if u > .5 else (0, 0, -9)
        o_ = ease(seg(u, .64, .72))
        PO.location = (.95, 6.55, lerp(1.6, .03, o_)) if u > .62 else (0, 0, -9)
        s = max(math.sin(PI * seg(u, a, a + .14)) for a in (.06, .32, .50, .62, .80))
        bu(T, t, lt, b, lerp(-1.95, -.95, ease(seg(u, .26, .36))), 5.5, .55, z=.05 + .08 * abs(math.sin(8 * t)) * (u > .8), look=(.6, .3), wide=1.25, brow=1.1, tilt=.07 * math.sin(4 * t), arms=(1.6, 1.75 + .6 * s), blink=lt - 1.7)
        so = .05 * math.sin(11 * t)
        H_ = Sp.put(t, (4.1, 6.2, .02), PI, 1.15, .22, (.46, .34 + so, -.45), 0, (0, -.6), .5, .05 if .4 < (.7 * t) % 1 else 9, 1.4, .10, 0, None, ((.38, .10), (.44, .12)))
        w = Sp.E.matrix_basis @ (H_ + Vector((.42, -.16, -.10)))
        A.put(HK, np.stack([w.x + .42 * X, w.y + .04 * np.sin(5 * X + 3 * Z_ + 6 * t), w.z + .12 - .85 * Z_ + .05 * np.sin(4 * X)], -1).reshape(-1, 3))
        dolly(ease(u), (-.75, .45, 1.45), (.45, .65, 1.55), (-.25, 6.4, 1.35), (.35, 6.4, 1.35), lerp(24, 24, u), (.05, -.05))
        return {}
    return anim


def s_dig(S, T):
    """The pit works like an orchestra: picks, brushes, buckets go from hand to hand in time; earth flies in arcs; out of the ground comes a claw, a toe, a hip bone, each rises into the light and bows; Ziad conducts with a brush."""
    P.air("sand51", 1.6)
    wall(9.2, 7, 10, 7.5)
    h = dunes(.0, 95, (1.2, 9.2), (-11, 11), .04, PLUM())
    ps = [nizar(.95, bag=False), friend(.95), tashman(.98)]
    PK, SH = K.empty("pck", (0, 0, 0)), K.empty("shv", (0, 0, 0))
    K.tube("pck", [(0, 0, -.40), (0, 0, .36)], .024, O.WOOD(2), PK)
    K.tube("pck", [(-.36, 0, .30), (0, 0, .40), (.36, 0, .30)], .032, STEEL(), PK, [.2, 1.2, .2])
    K.tube("shv", [(0, 0, -.45), (0, 0, .40)], .022, O.WOOD(2), SH)
    ball(STEEL(), SH, (0, 0, -.62), (.14, .025, .20))
    BC = []
    for i in range(3):
        E = K.empty("bkt", (0, 0, 0))
        V.lathe("bkt", [(0, 0), (.13, 0), (.18, .28), (.17, .28), (.13, .20), (0, .20)], (S0.TOM(), MUST(), PETR())[i], E, n=30)
        K.tube("bkt", [(-.17, 0, .27), (0, 0, .46), (.17, 0, .27)], .010, STEEL(), E)
        BC.append((E, i / 3))
    r = random.Random(4)
    SO = [(purple(None, (0, 0, -9), r.uniform(.03, .08), i), r.uniform(-1, 1), r.random(), r.uniform(.6, 1.3)) for i in range(26)]
    # a claw, a shin, a hip bone
    B1 = K.empty("bo1", (0, 0, 0))
    K.tube("bo1", [(0, 0, 0), (.10, 0, .26), (.02, 0, .50), (-.16, 0, .62)], .085, BONE(), B1, [1.2, 1.1, .75, .1])
    B2 = K.empty("bo2", (0, 0, 0))
    K.tube("bo2", [(0, 0, 0), (.02, 0, .30), (-.01, 0, .75), (0, 0, 1.0)], .085, BONE(), B2, [1.6, .8, .75, 1.5])
    B3 = K.empty("bo3", (0, 0, 0))
    ring(BONE(), B3, (0, 0, .35), .16, .07, (PI / 2, 0, 0))
    ball(BONE(), B3, (0, .02, .66), (.42, .06, .20))
    K.tube("bo3", [(-.10, 0, .25), (-.30, 0, .0), (-.36, 0, -.2)], .06, BONE(), B3, [1.2, .9, .5])
    z = ziad((0, 0, 0))
    BT = K.tube("btn", [(0, 0, 0), (0, 0, .3)], .012, O.WOOD(2), None)
    keylight(1.45, (0, 1.6, 2.0))

    def anim(t, lt, u):
        k = 5.2 * t
        X = (-1.35, .55, 2.35)
        for i, g in enumerate(ps):
            s = math.sin(k + 2.1 * i)
            g.R.location, g.R.rotation_euler.z = (X[i], 6.7, h(X[i], 6.7) - .22), (.55, -.10, -.65)[i]
            A1 = (.26, -.42, .72 + .34 * max(0, s)) if i == 0 else ((.28, -.44, .62 + .12 * s) if i == 1 else (.44, -.32, .74 + .16 * s))
            B_ = (-.06, -.46, .86 + .34 * max(0, s)) if i == 0 else ((-.04, -.42, .82 + .10 * s) if i == 1 else (-.44, -.32, .74 - .16 * s))
            g.pose(t, (0, -.3), .4, .5, 0, .10 * s, 0, .12 + .10 * s, 0, lt - 1.1 - .4 * i, a=A1, b=B_)
        bpy.context.view_layer.update()
        s0 = max(0, math.sin(k))
        PK.location = ps[0].B.matrix_world @ Vector((.12, -.48, .90 + .34 * s0))
        PK.rotation_euler = (.9 - 1.1 * s0, 0, .55)
        SH.location = ps[1].B.matrix_world @ Vector((.12, -.46, .74))
        SH.rotation_euler = (-.5 + .3 * math.sin(k + 2.1), .3 * math.sin(k + 2.1), 0)
        for E, p in BC:
            e = (.30 * t + p) % 1
            E.location = (lerp(3.9, -4.4, e), 5.9 - .2 * math.sin(PI * e), .75 + .30 * abs(math.sin(3 * PI * e)))
            E.rotation_euler = (0, .25 * math.sin(6 * PI * e), 0)
        for o, x, p, v in SO:
            e = (.8 * t + p) % 1
            o.location = (.7 + (-2.8 if x < 0 else 2.2) * e, 6.2 + .3 * x, .35 + 2.6 * v * e - 3.0 * v * e * e)
            o.rotation_euler = (5 * e, 7 * e, 0)
        for E, x, y, a, s in ((B1, -.40, 5.6, .20, 1.15), (B2, 1.45, 5.5, .42, 1.0), (B3, .50, 5.3, .64, 1.1)):
            q = ease(seg(u, a, a + .12))
            E.location = (x, y, lerp(-1.3, .30, q) + .08 * math.sin(2 * t + x) * q)
            E.rotation_euler = (.35 * math.sin(PI * seg(u, a + .12, a + .22)), 0, 6.283 * q)
            E.scale = (s,) * 3
        z.location = (-2.95, 5.0, .02)
        c = math.sin(k)
        P1 = (.46 + .10 * math.cos(k / 2), -.34, 1.30 + .18 * c)
        zi(T, t, z, P1 + (.1, .1), (-.50, -.30, 1.26 - .16 * c, -.1, .1), 1, yaw=.55, pitch=.0, tilt=.05 * c, lean=.03, brows=1.0, blink=lt - 1.8)
        p = Vector(z.location) + Vector(P1)
        A.pts(BT, [p, p + Vector((.20, -.06, .20 + .08 * c))])
        dolly(ease(u), (-.95, .1, 1.35), (.65, -.1, 1.95), (-.45, 6.8, 1.25), (.25, 6.8, 1.15), lerp(23, 22, u), (.05, -.05))
        return {}
    return anim


def s_legs(S, T):
    """The office: a parcel with two feet that look out arrives on a trolley; Burghi unscrews the long paper legs of the customer, screws in the new ones: click, click; he stands: his nose drops to the floor; he looks between his arms at them, amazed."""
    P.air("offi51", 1.45)
    shelves(8.4, -6, 6, seed=111)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    SL, SS = Spino("croc", "long", "thin"), Spino("croc", "short", "thin")
    b = clerk()
    SD = K.empty("scr", (0, 0, 0))
    K.tube("scr", [(0, 0, 0), (0, 0, .20)], .055, S0.TOM(), SD, [1, .9])
    cyl(STEEL(), SD, (0, 0, .36), .018, .34, n=12)
    PF = [ball(IVOR(), None, (0, 0, -9), .1) for _ in range(12)]
    OL = []
    for i in range(2):                                               # the old legs run away by themselves
        E = K.empty("old", (0, 0, 0))
        o = K.tube("old", [(0, 0, 1.15), (.22, 0, .62), (-.04, 0, .18), (.02, 0, .05)], .13, PAPR(), E, [1.2, .9, .6, .55])
        o.scale.y = .10
        o = K.tube("old", [(.02, 0, .05), (.14, 0, .03), (.26, 0, .02)], .045, PAPR(), E, [1.1, 1, .5])
        o.scale.y = .10
        OL.append((E, i))
    keylight(1.4, (0, 2.0, 1.6))

    def anim(t, lt, u):
        q = seg(u, .28, .36)
        a = u < .32
        SL.put(t, (.55, 6.0, 0) if a else (0, 0, -30), PI, 1.28, .45, (.46, .38, .0), .4 * (u > .2), (-.2, -.5), 1.3, lt - 1.2, 1.0, .08)
        k = seg(u, .32, .46)
        dr = .55 * (1 - ease(k)) + .06 * abs(math.sin(PI * 2 * k)) * (k < 1)
        lk = ease(seg(u, .52, .66))
        SS.put(t, (0, 0, -30) if a else (.75, 6.0, dr), PI, 1.42, .04, (lerp(.60, .30, lk), lerp(.44, -.10, lk), lerp(-.05, -1.25, lk)), .3 * (1 - lk), (lerp(-.2, .4, lk), lerp(-.3, .1, lk)), 1.45, lt - 3.9, 1.3, .12, 0, None, ((.30, -.10), (.36, -.06)), 0, 0, (.10 * math.sin(6 * t) * (u > .7), 0))
        for i, o in enumerate(PF):
            an = i * 2 * PI / 12
            e = seg(u, .29, .42)
            o.location = (.55 + 1.7 * e * math.cos(an), 5.3, .75 + .8 * e * math.sin(an)) if 0 < e < 1 else (0, 0, -9)
            o.scale = (.40 * (1 - e) + .01,) * 3
        for E, i in OL:
            e = seg(u, .34, .80)
            E.location = (.6 + 4.6 * e + .3 * i, 4.9 + .1 * i, .16 * abs(math.sin(16 * t + 1.5 * i))) if e > 0 and e < 1 else (0, 0, -9)
            E.rotation_euler = (0, .35 * math.sin(16 * t + PI * i), 0)
        s = math.sin(18 * t) * (u < .30)
        bu(T, t, lt, b, lerp(-1.65, -2.15, ease(seg(u, .3, .4))), 4.95, .5, z=0, look=(.7, -.3), wide=1.2 + .3 * (u > .4), brow=.8 + .5 * (u > .4), tilt=.07 * math.sin(3 * t), arms=(1.6 + .6 * seg(u, .4, .5), 1.9 + .15 * s), blink=lt - 2.3)
        SD.location, SD.rotation_euler = (lerp(-1.05, -1.52, ease(seg(u, .3, .4))), 4.78, 1.02), (0, 1.25, 0)
        del q
        dolly(ease(u), (.5, .55, 1.35), (-.35, .95, 1.35), (-.15, 5.8, 1.30), (-.05, 5.8, .98), lerp(23, 25, u), (-.05, .05))
        return {}
    return anim


def s_short(S, T):
    """A measuring wall of paper: the old picture, upright as a tower, is peeled off; beneath the new one: long, low, on four short pillars; the kangaroo from before comes hopping, looks, shakes the customer's hand and hops away alone; he waves after it."""
    P.air("sand51", 1.5)
    dunes(0, 13, (1.5, 26), (-14, 14), .10, K.pbr("b_par", (.52, .37, .185), .95, bump=.25, bscale=24, col2=(.44, .30, .14), cscale=1.6))
    Sp = Spino("croc", "short", "thin")
    KG = K.empty("kan", (0, 0, 0))
    m, m2 = K.pbr("b_kan", (.40, .19, .060), .8, bump=.7, bscale=34), K.pbr("b_ka2", (.66, .44, .19), .8, bump=.7, bscale=34)
    K.tube("kan", [(-.10, 0, .52), (.02, 0, .80), (.16, 0, 1.18), (.22, 0, 1.46), (.24, 0, 1.62)], .27, m, KG, [1.2, 1.25, .82, .55, .50])
    K.tube("kan", [(.06, 0, .60), (.17, 0, .85), (.27, 0, 1.15)], .20, m2, KG, [1.0, 1.05, .7])
    K.tube("kan", [(-.16, 0, .46), (-.55, 0, .20), (-1.0, 0, .08), (-1.5, 0, .06)], .15, m, KG, [1.25, .95, .7, .3])
    HK = K.empty("kah", (.26, 0, 1.74), KG)
    ball(m, HK, (.02, 0, .0), (.16, .125, .135))
    ball(m2, HK, (.17, 0, -.045), (.13, .085, .075))
    ball(INK(), HK, (.29, 0, -.02), (.035, .05, .032))
    for q in (-1, 1):
        ball(m, HK, (-.05, q * .08, .22), (.045, .035, .15), (q * -.2, -.15, 0))
        ball(m2, HK, (-.03, q * .08 - .03, .22), (.026, .012, .10), (q * -.2, -.15, 0))
        ball(m, KG, (.02, q * .20, .46), (.24, .12, .27), (0, .5, 0))
        K.tube("kan", [(.12, q * .22, .34), (-.06, q * .22, .12), (.02, q * .22, .05)], .065, m, KG)
        ball(m, KG, (.18, q * .22, .05), (.26, .07, .05))
    ke = Eyes(HK, (.07, -.115, .05), .52, .09, lid=m, rot=(0, 0, .3))
    AR = [K.tube("kaa", [(.24, q * .15, 1.26), (.36, q * .19, 1.05), (.50, q * .17, 1.12)], .048, m, KG, [1.2, .9, .8]) for q in (-1, 1)]
    z = ziad((0, 0, 0))
    HB = [hb(S0.TOM(), None, (x, 5.6, .004), (.05, .12, .003), bevel=0) for x in (-2.1, 2.9)]
    del HB
    keylight(1.45, (0, 1.6, 1.9))

    def anim(t, lt, u):
        g1, g2 = seg(u, .0, .26), seg(u, .62, 1.0)
        j = 3 * g1 if g2 <= 0 else 4 * g2
        mv = 0 < g1 < 1 or 0 < g2 < 1
        x = lerp(-6.2, -1.95, g1) - 4.6 * g2
        KG.location = (x, 6.2, .75 * abs(math.sin(PI * j)) * mv + .03)
        fl = -1 if g2 > 0 else 1
        KG.scale, KG.rotation_euler = (1.30 * fl, 1.30, 1.30), (0, .28 * math.cos(PI * j) * mv * fl, 0)
        ke.put((.5 * fl, .1), 1.0, lt - 2.1, .4)
        sh = seg(u, .34, .40) * (1 - seg(u, .54, .58))
        w = .10 * math.sin(16 * t)
        A.pts(AR[0], [(.24, -.15, 1.26), (lerp(.36, .48, sh), -.19, lerp(1.05, 1.02, sh)), (lerp(.50, .82, sh), -.17, lerp(1.12, .92, sh) + w * (sh >= 1))])
        by = seg(u, .66, .72)
        Sp.put(t, (2.35, 6.3, .02), PI, 1.40, .05 + .04 * by, (.56, .46, lerp(-.12, .02, by)), .2 * (u > .7), (-.6, .1), 1.1, lt - 1.5, .9, .10, 0, None, ((lerp(.30, .52, sh) + .1 * by, lerp(-.30, .02, max(sh, 0)) + w * 1.0 * (sh >= 1) / 1.4 + by * (.34 + 1.5 * w)), (.34, -.34)))
        z.location = (3.95, 4.9, .02)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.52, -.24, 1.22 + .05 * math.sin(2.2 * t), -.1, .3), 1, yaw=-.42, pitch=-.02, lean=.0, brows=.9, blink=lt - 1.9)
        dolly(ease(u), (.55, -.25, 1.15), (-.45, .15, 1.45), (.25, 6.4, 1.25), (.55, 6.4, 1.20), lerp(22, 22, u), (.05, -.05))
        return {}
    return anim
