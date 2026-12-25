"""FILM 51, scene 2: the report form.

Lines: 0 B what is your name, sir? and your address? | 1 Z this is Spinosaurus! a lizard with thorns on its back! | 2 B a lizard?! it fills the whole office! | 3 Z about 14 metres long... longer than a bus! | 4 B and a sail on the back! is he a ship? | 5 Z thorns... each one taller than me! | 6 B and does he have a special mark? | 7 Z yes! a long nose like the crocodile's! | 8 B a nose... and a sail... and sadness! the report is complete!"""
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
SOURCES = [(1, 1, "Scientific American"), (3, 3, "Wikipedia"), (5, 5, "Scientific American"), (7, 7, "National Geographic")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_name)), dict(t0=w(1) - .3, f=live(s_thorn)), dict(t0=w(2) - .3, f=live(s_fill)), dict(t0=w(3) - .3, f=live(s_bus)),
            dict(t0=w(4) - .3, f=live(s_ship)), dict(t0=w(5) - .3, f=live(s_tall)), dict(t0=w(6) - .3, f=live(s_mark)), dict(t0=w(7) - .3, f=live(s_nose)),
            dict(t0=w(8) - .3, f=live(s_done))]


def s_name(S, T):
    """Burghi types on a brass typewriter as big as a piano; the paper roll shoots up behind it, higher and higher; the customer bends down and answers with ink bubbles."""
    P.air("offi51", 1.25)
    shelves(8.4, -6.4, 6.4, seed=41)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    TW = K.empty("typ", (0, 0, 0))
    hb(PETR(), TW, (-.2, 5.35, .55), (1.05, .52, .36), bevel=.12)
    hb(INK(), TW, (-.2, 5.0, .16), (1.12, .72, .14), bevel=.05)
    KY = []
    for j in range(3):
        for i in range(11):
            E = K.empty("key", (-1.02 + .165 * i + .04 * j, 4.78 - .15 * j, .42 - .085 * j), TW)
            cyl(BRAS(), E, (0, 0, -.05), .012, .12, n=12)
            cyl(IVOR() if (i + j) % 5 else S0.TOM(), E, (0, 0, .015), .062, .028, n=30)
            KY.append((E, .42 - .085 * j, i * 3 + j))
    cyl(INK(), TW, (-.2, 5.52, .98), .12, 2.0, (0, PI / 2, 0), n=40)
    for q in (-1, 1):
        cyl(BRAS(), TW, (-.2 + q * 1.06, 5.52, .98), .16, .07, (0, PI / 2, 0), n=40)
    TW.location.x = -.75
    PP = K.mesh("ppr", np.zeros((2 * 30, 3)), OK.grid(2, 30), IVOR(), None)
    LN = [hb(INK(), None, (0, 0, -9), (.22 + .05 * ((3 * i) % 5), .003, .014), bevel=0) for i in range(9)]
    Sp = Spino("croc", "short", "thin")
    BB = [(ball(INK(), None, (0, 0, -9), .05), i / 4) for i in range(4)]
    b = clerk()
    keylight(1.3, (0, 2.4, 1.7))

    def anim(t, lt, u):
        h = .3 + 2.1 * ease(u)
        q = np.linspace(0, 1, 30)
        yy, zz = 5.60 + .30 * np.sin(1.2 * q * h) * 0 + .10 * q + .05 * np.sin(5 * q * h + 2 * t) * q, 1.0 + h * q
        A.put(PP, np.concatenate([np.stack([np.full(30, x), yy, zz], -1)[:, None] for x in (-1.55, -.35)], 1).reshape(-1, 3))
        for i, o in enumerate(LN):
            z = 1.0 + h - .16 - .24 * i
            o.location = (-1.05 + .07 * ((3 * i) % 5) - .05, 5.60 + .10 * (z - 1) / h - .06, z) if z > 1.12 else (0, 0, -9)
        for E, z, i in KY:
            E.location.z = z - .045 * (math.sin(23 * t + 2.3 * i) > .86)
        n = 1 if int(6 * t) % 2 else -1
        bu(T, t, lt, b, -.95, 3.98, .05, z=.0, look=(.7, .5), wide=1.1, brow=.8, tilt=.05 * n, arms=(1.35 + .25 * math.sin(19 * t), 1.35 - .25 * math.sin(19 * t)), blink=lt - 1.7)
        Sp.put(t, (3.45, 6.0, 0), PI, 1.50, .06, (.62, .52, -.16), .22 * abs(math.sin(5 * t)) * (u > .45), (.4, -.4), 1.1, lt - 1.2, 1.2, .1)
        for o, p in BB:
            e = (.7 * t + p) % 1
            o.location = (.95 - .25 * e + .1 * math.sin(7 * e), 5.7, 2.35 + .9 * e) if u > .45 else (0, 0, -9)
            o.scale = (.05 + .07 * e, .02, .05 + .07 * e)
        dolly(u, (.95, .35, 1.95), (.25, -.15, 1.75), (.05, 5.4, 1.25), (.30, 5.5, 1.50), lerp(24, 24, u), (-.05, .05))
        return {}
    return anim


def s_thorn(S, T):
    """A tiny green lizard stands on the counter under a magnifying glass, one thorn after another pops out of its back; Ziad sets it on his palm; in the lens it looks enormous."""
    P.air("offi51", 1.25)
    shelves(8.0, -6, 6, seed=43)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    counter(5.0, 2.4, .72, 0, bell=False)
    LZ = K.empty("liz", (0, 0, 0))
    sk = SKIN()
    bd = K.tube("liz", [(0, 0, .1 * i) for i in range(12)], .085, sk, LZ, [.8, 1.05, .8, 1, 1.2, 1.2, 1.05, .8, .55, .35, .2, .06])
    ey = Eyes(LZ, (.62, -.10, .28), .55, .10, lid=sk)
    LG = [(K.tube("lig", [(0, 0, 0), (0, 0, .1), (0, 0, .2)], .024, sk, LZ, [1.2, .8, .9]), x, d) for x in (.36, -.08) for d in (-1, 1)]
    TN = [K.prim("cone", "tho", SAIL(), LZ, radius1=.032, radius2=.003, depth=1., vertices=16) for _ in range(9)]
    LN = K.empty("len", (0, 0, 0))
    ring(BRAS(), LN, (0, 0, 0), .46, .035, (PI / 2, 0, 0))
    cyl(K.pbr("b_gls", (.60, .74, .56), .05, alpha=.10, coat=1.), LN, (0, 0, 0), .45, .010, (PI / 2, 0, 0), n=60)
    K.tube("len", [(.33, 0, -.33), (.62, 0, -.62)], .040, O.WOOD(2), LN)
    z = ziad((0, 0, 0))
    keylight(1.35, (0, 2.2, 1.5))

    def anim(t, lt, u):
        s = lerp(1.0, 1.25, ease(seg(u, .3, .6)))
        LZ.location, LZ.scale = (.15, 4.85, .80), (1.3 * s,) * 3
        p = [(.72 - .13 * i, .05 * math.sin(3 * t - .8 * i) * (i > 6) * 1.6, .20 + .06 * math.sin(PI * min(1, i / 6)) + (.05 if i < 2 else 0) - .02 * max(0, i - 6)) for i in range(12)]
        A.pts(bd, p)
        for o, x, d in LG:
            A.pts(o, [(x, d * .05, .20), (x + .07, d * .17, .16), (x + .05, d * .18, .01)])
        ey.put((-.1 + .3 * math.sin(2 * t), .3), 1.3, lt - 1.6, 1.0)
        for i, o in enumerate(TN):
            q = seg(u, .30 + .045 * i, .36 + .045 * i)
            h = (.34 * math.sin(PI * (i + 1) / 10) + .05) * (q + .35 * math.sin(PI * q))
            x = .46 - .085 * i
            o.location = (x, 0, .30 + .04 * math.sin(PI * (i + 1) / 10) + h / 2 - .02) if q > 0 else (0, 0, -9)
            o.scale = (1, 1, max(.01, h))
        LN.location = (lerp(1.7, .35, ease(seg(u, .05, .35))) + .05 * math.sin(1.5 * t), 4.30, 1.42)
        z.location = (-1.35, 5.75, 0)
        g = seg(u, .28, .36)
        zi(T, t, z, (.40 + .16 * g, -.42, 1.12 + .16 * g, .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.35, pitch=.12, lean=.04, brows=.9, blink=lt - 2.1)
        dolly(ease(u), (.75, 1.35, 1.45), (-.05, 1.95, 1.35), (-.15, 5, 1.20), (.02, 5, 1.20), lerp(24, 27, u), (.05, -.04))
        return {}
    return anim


def s_fill(S, T):
    """The camera pulls back and back: his neck goes round one shelf, his body bends through three aisles, the tail ends in the clocks' corner with a hat on its tip; Burghi rides along the floor with a tape."""
    P.air("offi51", 1.25)
    for y, sd in ((5.2, 45), (7.4, 46), (9.8, 47)):
        shelves(y, -4.6, 4.6, seed=sd, rows=(.45, 1.05), back=False)
    hb(K.pbr("b_wal", (.13, .080, .032), .85, bump=.3, bscale=6), None, (0, 13, 2.6), (12, .05, 4), bevel=0)
    hb(O.WOOD(0), None, (0, 6, -.06), (12, 9, .05), bevel=0)
    Sp = Spino("croc", "short", "thin")
    HA = K.empty("hat", (0, 0, 0))
    V.lathe("hat", [(.24, .0), (.24, .014), (.14, .02), (.13, .17), (0, .18)], S0.TOM(), HA, n=36)
    tp = K.tube("tap", [(0, 0, .1 * i) for i in range(20)], .018, MUST(), None)
    b = clerk()
    keylight(1.2, (0, 1.5, 3.4))

    def anim(t, lt, u):
        Sp.put(t, (.2, 6.35, .02), PI + .02, 2.05, .05, (.72, .40, -.10 + .05 * math.sin(2 * t)), .0, (.3, -.3), 1.1, lt - 1.2, 1.3, .06)
        p = Sp.E.matrix_basis @ Sp.T[0].data.splines[0].bezier_points[-1].co
        HA.location, HA.rotation_euler = (p[0] - .02, p[1] - .02, p[2] + .01), (.1, .5 + .2 * math.sin(4 * t), 0)
        x = lerp(-3.0, 2.8, ease(seg(u, .05, .92)))
        bu(T, t, lt, b, x, 3.95, .5 if u < .92 else 0, z=0, look=(.6, .6), wide=1.4, brow=1.2, tilt=-.10, arms=(1.4 + .2 * math.sin(12 * t), 1.8), blink=lt - 1.4)
        A.pts(tp, [(lerp(-3.4, x - .30, i / 19), 3.95 + .02 * math.sin(i), .05 + .50 * (i / 19) ** 6) for i in range(20)])
        dolly(ease(u), (-1.6, .9, 1.75), (.35, -2.6, 3.5), (-1.3, 6, 1.55), (.1, 6.4, .95), lerp(26, 25, u), (.04, -.05))
        return {}
    return anim


def s_bus(S, T):
    """A street in the rain; a tomato-coloured bus stops beside the customer; he is longer: bus, nose, tail; passengers press their noses to the glass; a brass ruler unrolls over both and rings at fourteen."""
    P.air("rain51", 1.3)
    hb(K.pbr("b_str", (.075, .070, .050), .25, coat=.8, bump=.3, bscale=9), None, (0, 8, -.05), (16, 9, .05), bevel=0)
    r = random.Random(4)
    for i in range(12):
        w, h = r.uniform(.7, 1.05), r.uniform(1.8, 3.4)
        x = -9.5 + 1.75 * i
        hb((OLIV(), PETR(), K.pbr("b_hc", (.34, .155, .060), .9), LEATHER())[i % 4], None, (x, 13, h), (w, .5, h), bevel=.02)
        for a in range(3):
            for c in range(int(h * 1.7)):
                hb(glow("b_win", (1, .66, .26), 1.0) if r.random() < .5 else INK(), None, (x + (a - 1) * .55 * w, 12.48, .5 + 1.05 * c), (.13, .01, .24), bevel=0)
    BU = K.empty("bus", (0, 0, 0))
    hb(S0.TOM(), BU, (0, 0, 1.12), (2.30, .52, .78), bevel=.14)
    hb(IVOR(), BU, (0, -.01, .78), (2.32, .53, .05), bevel=.01)
    hb(INK(), BU, (0, 0, .40), (2.2, .46, .10), bevel=.02)
    wm = glow("b_bwi", (1, .72, .34), .9)
    HD = []
    for i in range(6):
        hb(wm, BU, (-1.85 + .68 * i, -.525, 1.36), (.28, .006, .27), bevel=0)
        hd = ball((LEATHER(), K.pbr("b_sk2", (.42, .22, .10), .6), K.pbr("b_sk3", (.20, .10, .050), .6))[i % 3], BU, (-1.85 + .68 * i, -.545, 1.27), (.13, .03, .16))
        e = Eyes(BU, (-1.85 + .68 * i, -.60, 1.33), .42, .085)
        HD.append((hd, e, i))
    for x in (-1.45, 1.35):
        cyl(INK(), BU, (x, -.42, .34), .34, .20, (PI / 2, 0, 0), n=50)
        cyl(BRAS(), BU, (x, -.53, .34), .15, .02, (PI / 2, 0, 0), n=40)
    Sp = Spino("croc", "short", "thin")
    RU = K.empty("rul", (0, 4.6, 0))
    rb = hb(BRAS(), RU, (0, 0, 0), (1, .012, .07), bevel=0)
    TK = [hb(INK(), RU, (0, -.016, 0), (.010, .003, .055 if i % 7 == 0 else .030), bevel=0) for i in range(15)]
    BL = K.empty("bll", (0, 0, 0))
    V.lathe("bll", [(.15, 0), (.13, .05), (.09, .16), (0, .20)], BRAS(), BL, n=40)
    z = ziad((0, 0, 0))
    RN = rain(80, 9, ((-7, 7), (4.5, 11), (0, 5)))
    keylight(1.4, (0, 1.5, 3.2))

    def anim(t, lt, u):
        RN(t)
        a = ease(seg(u, 0, .30))
        BU.location = (lerp(-9, .35, a), 6.6, .02 * math.sin(16 * t))
        for hd, e, i in HD:
            e.put((.1, -.5), 1.3 + .1 * math.sin(3 * t + i), lt - 1.2 - .2 * i, 1.2)
        # 14 m: from the nose to the tip of the tail, a little more than the bus
        Sp.put(t, (.45, 8.4, 0), PI, 2.35, .04, (.62, .30, -.04), 0, (.3, .2), 1.1, lt - 2., 1.2, .04)
        k = ease(seg(u, .38, .74))
        x0, x1 = -4.9, lerp(-4.88, 3.45, k)
        rb.scale.x = max(.001, (x1 - x0) / 2) if k > 0 else .001
        rb.location.x = (x0 + x1) / 2
        RU.location.z = 3.35 if k > 0 else -9
        for i, o in enumerate(TK):
            x = -4.9 + 8.35 * i / 14
            o.location.x = x if x <= x1 else 99
        BL.location = (3.75, 4.6, 3.30 + (.10 * abs(math.sin(16 * t)) * math.exp(-4 * max(0, u - .74)) if u > .74 else 0)) if k > 0 else (0, 0, -9)
        z.location = (2.7, 3.7, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.56, -.24, 1.30 + .12 * math.sin(2 * t), -.1, .3), 1, yaw=-.35, pitch=-.05, lean=.03, brows=1., blink=lt - 1.4)
        dolly(u, (-1.1, -2.2, 1.5), (.7, -2.5, 2.1), (-.7, 7, 1.7), (-.55, 7, 1.7), lerp(25, 24, u), (-.05, .04))
        return {}
    return anim


def s_ship(S, T):
    """The office floor has become a sea of blue-green blankets; Burghi stands on the customer's back like a captain, one hand on the sail, a paper hat on his head; a fan blows, all the papers fly."""
    P.air("offi51", 1.3)
    shelves(9.2, -6.6, 6.6, seed=49)
    SE = dunes(.10, 3, (2.2, 9.0), (-7, 7), .10, K.pbr("b_bla", (.020, .135, .115), .9, bump=.6, bscale=60))
    del SE
    Sp = Spino("croc", "short", "thin")
    b = clerk()
    HA = K.empty("pph", (0, 0, 0))
    K.mesh("pph", np.array([(-.42, 0, 0), (.42, 0, 0), (0, 0, .44), (-.42, .0, 0), (0, -.22, 0), (.42, 0, 0), (0, .22, 0)]), [(0, 4, 2), (4, 1, 2), (1, 6, 2), (6, 0, 2)], IVOR(), HA, smooth=False)
    FA = K.empty("fan", (4.1, 4.9, 1.1))
    FA.rotation_euler = (0, 0, -1.0)
    ring(BRAS(), FA, (0, 0, 0), .52, .03, (PI / 2, 0, 0))
    ring(BRAS(), FA, (0, 0, 0), .28, .012, (PI / 2, 0, 0))
    FB = K.empty("fab", (0, .05, 0), FA)
    for i in range(4):
        o = ball(PETR(), FB, (.24 * math.cos(i * PI / 2), 0, .24 * math.sin(i * PI / 2)), (.20, .012, .10))
        o.rotation_euler = (.0, -i * PI / 2, 0)
    K.tube("fan", [(4.1, 4.95, .58), (4.1, 4.95, .05)], .05, BRAS(), None)
    r = random.Random(8)
    PG = [(hb(IVOR(), None, (0, 0, -9), (.13, .003, .17), bevel=0), r.random(), r.uniform(.8, 3.0), r.uniform(4.2, 7.5), r.uniform(1, 4)) for _ in range(16)]
    keylight(1.35, (0, 2.0, 1.8))

    def anim(t, lt, u):
        ro = .05 * math.sin(1.7 * t)
        Sp.put(t, (.75, 5.8, .10 + .06 * math.sin(1.7 * t + 1)), PI, 1.85, .03 + ro, (.66, .40, -.12), 0, (.0, .6 * math.sin(2 * t)), 1.1, lt - 1.5, 1.2, .12, roll=0)
        m = Sp.E.matrix_basis
        s = m @ Vector((.86, -.02, .60 + .32))
        bu(T, t, lt, b, s.x - .22, s.y - .30, -.35, z=s.z + .02, look=(-.6, .2), wide=1.1, brow=.9, tilt=.08 * math.sin(1.7 * t), arms=(1.5, 2.25), blink=lt - 1.8)
        bpy.context.view_layer.update()
        HA.matrix_world = bpy.data.objects["b_head"].matrix_world @ Matrix.Translation((0, 0, .30))
        FB.rotation_euler = (0, 21 * t, 0)
        for o, p, z, y, v in PG:
            e = (.45 * t + p) % 1
            o.location = (3.9 - 8.6 * e, y, z + .4 * math.sin(6 * e + 9 * p))
            o.rotation_euler = (v * t, 1.5 * t + p, .7 * v * t)
        dolly(ease(u), (-.6, .3, 1.55), (.55, -.25, 1.85), (-.55, 6, 1.55), (.0, 6, 1.60), lerp(24, 22, u), (.07, -.07))
        return {}
    return anim


def s_tall(S, T):
    """Ziad stands with his back against one single spine, taller than he is; a hand slides over his head to mark the height: it does not reach; he jumps, he puts a box under his feet, still not; behind him the row of spines like a fence."""
    P.air("inkp51", 1.35)
    hb(K.pbr("b_par", (.52, .37, .185), .95, bump=.25, bscale=24, col2=(.44, .30, .14), cscale=1.6), None, (0, 7, -.05), (12, 7, .05), bevel=0)
    m = PAPR()
    for i in range(11):
        h = 1.90 + 1.25 * math.sin(PI * (i + 1.4) / 12.5)
        x = -3.9 + .72 * i
        for y, mm, w in ((6.0, m, 1.), (6.03, INK(), 1.16)):
            o = K.tube("spi", [(x, y, -.05), (x + .02 * (i - 5), y, h * .45), (x + .05 * (i - 5), y, h)], .115 * w, mm, None, [1.25, .85, .62])
            o.scale.y = .10
            o.location.y = y * .90
    # the one he stands at
    RD = hb(BRAS(), None, (0, 5.15, -9), (.30, .10, .012), bevel=.004)
    BX = K.empty("box", (0, 0, 0))
    hb(LEATHER(), BX, (0, 0, .16), (.34, .26, .16), bevel=.015)
    hb(BRAS(), BX, (0, -.262, .16), (.05, .004, .04), bevel=0)
    z = ziad((0, 0, 0))
    WE = [hb(INK(), None, (-1.55, 5.38, .5 * i), (.10 if i % 2 == 0 else .05, .004, .010), bevel=0) for i in range(1, 7)]
    del WE
    keylight(1.3, (0, 2.4, 1.8))

    def anim(t, lt, u):
        bx = ease(seg(u, .56, .66))
        j = abs(math.sin(PI * seg(u, .26, .56) * 3)) * (.26 < u < .56)
        z.location = (-.32, 5.05, .24 * j + .32 * bx)
        BX.location = (lerp(-2.6, -.32, ease(seg(u, .44, .60))) if u > .44 else -9, 5.05, 0)
        up = ease(seg(u, .06, .20))
        zi(T, t, z, (lerp(.34, .26, up), -.10, lerp(1.0, 1.86, up) + .06 * j, .1, .1), (-.36, -.18, lerp(.95, 1.02 + .3 * j, up), -.1, .2), 1, yaw=.12, pitch=-.16 * up, lean=0, brows=.9, blink=lt - 1.1)
        RD.location = (-.12, 5.15, 1.98 + .24 * j + .32 * bx) if up > .8 else (0, 0, -9)
        dolly(ease(u), (.95, 1.25, .75), (-.55, .75, 1.10), (-.15, 5.4, 1.30), (-.15, 5.4, 1.62), lerp(24, 24, u), (-.05, .05))
        return {}
    return anim


def s_mark(S, T):
    """The counter again, from the side: Burghi holds up a card with drawings: a tie? glasses? a flower? He holds each to the customer's neck; the customer looks down at himself, helpless."""
    P.air("offi51", 1.25)
    shelves(8.2, -6, 6, seed=53)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    counter(5.7, 2.6, .70, -.9)
    Sp = Spino("croc", "short", "thin")
    b = clerk()
    # a tie, spectacles, a flower
    TI = K.empty("tie", (0, 0, 0))
    K.mesh("tie", np.array([(-.10, 0, 0), (.10, 0, 0), (.055, 0, -.14), (.17, 0, -.75), (0, 0, -.98), (-.17, 0, -.75), (-.055, 0, -.14)]), [tuple(range(7))], S0.TOM(), TI, smooth=False)
    for i in range(3):
        hb(MUST(), TI, (0, -.008, -.34 - .17 * i), (.11, .003, .018), (0, .35, 0), bevel=0)
    GL = K.empty("gla", (0, 0, 0))
    for q in (-1, 1):
        ring(BRAS(), GL, (q * .19, 0, 0), .16, .020, (PI / 2, 0, 0))
    K.tube("gla", [(-.05, 0, .03), (0, 0, .06), (.05, 0, .03)], .016, BRAS(), GL)
    FW = K.empty("flw", (0, 0, 0))
    for i in range(7):
        a = i * 2 * PI / 7
        ball(MUST(), FW, (.13 * math.cos(a), 0, .13 * math.sin(a)), (.085, .02, .085))
    ball(LEATHER(), FW, (0, -.02, 0), (.075, .03, .075))
    K.tube("flw", [(0, .01, -.05), (.05, .01, -.35), (0, .01, -.62)], .014, OLIV(), FW)
    keylight(1.3, (0, 2.4, 1.6))

    def anim(t, lt, u):
        H_ = Sp.put(t, (2.55, 6.2, 0), PI, 1.62, .08, (.52, .56, -.30 - .10 * math.sin(3 * t)), 0, (.2, -.7), 1.2, lt - 1.4, 1.4, .06)
        w = Sp.E.matrix_basis
        nk = w @ (H_ + Vector((-.14, -.2, -.42)))
        ey = w @ (H_ + Vector((.06, -.2, .15)))
        ha = Vector((-.55, 4.75, 1.55))
        for i, (E, at, tilt) in enumerate(((TI, nk + Vector((0, 0, .34)), 0), (GL, ey, 0), (FW, ey + Vector((.32, 0, .16)), -.5))):
            a = .06 + .28 * i
            q = ease(seg(u, a, a + .10))
            f = ease(seg(u, a + .26, a + .34)) if i < 2 else 0
            p = ha.lerp(at, q)
            E.location = p + Vector((1.2 * f, -.5 * f, .5 * f - 3.5 * f * f)) if u > a and f < 1 else (0, 0, -9)
            E.rotation_euler = (0, tilt + 4 * f + .5 * (1 - q), 0)
            E.scale = (lerp(.7, 1.05, q),) * 3
        s = max(math.sin(PI * seg(u, .06 + .28 * i, .22 + .28 * i)) for i in range(3))
        bu(T, t, lt, b, -.95, 4.95, -.45, z=0, look=(.75, .4), wide=1.1, brow=.9, tilt=.06 * math.sin(3 * t), arms=(1.4, 1.8 + .55 * s), blink=lt - 1.3)
        dolly(u, (-1.05, .85, 1.35), (.25, 1.15, 1.60), (.15, 6, 1.40), (.35, 6, 1.52), lerp(24, 26, u), (.05, -.05))
        return {}
    return anim


def s_nose(S, T):
    """Two noses meet in profile: from the left a real crocodile out of dark water, from the right the paper snout; they are the same; the crocodile takes its hat off politely; Ziad paddles between them in a tub and measures."""
    P.air("rive51", 1.35)
    W = M0.Sea(.55, (2.6, 26.), (-12, 12))
    r = random.Random(6)
    for i in range(34):
        x = r.uniform(-9, 9)
        y = r.uniform(12, 17)
        K.tube("ree", [(x, y, -.1), (x + .05, y, .9), (x + r.uniform(-.3, .3), y, r.uniform(1.4, 2.4))], .035, OLIV(), None, [1, .8, .2])
    CR = K.empty("cro", (0, 0, 0))
    cm = SKIN()
    K.tube("crc", [(-1.6, 0, -.10), (-.7, 0, .06), (-.10, 0, .16), (.25, 0, .13), (.7, 0, .06), (1.05, 0, .06), (1.18, 0, .02)], .24, cm, CR, [.8, 1.2, 1.05, .80, .50, .55, .30])
    JW = K.empty("crj", (-.1, 0, 0), CR)
    K.tube("crc", [(0, 0, -.05), (.4, 0, -.10), (.8, 0, -.06), (1.2, 0, -.05)], .15, BELL(), JW, [1.1, .85, .62, .45])
    th = K.pbr("b_tth", (.86, .74, .48), .3, coat=.6)
    for i in range(9):
        K.prim("cone", "tth", th, CR, loc=(.22 + .10 * i, -.10, -.03), rot=(PI, 0, 0), radius1=.022, radius2=.003, depth=.09, vertices=10)
    for i in range(6):
        ball(cm, CR, (-.35 - .22 * i, 0, .36 - .03 * i), (.06, .05, .06))
    ce = Eyes(CR, (.02, -.16, .40), .95, .12, lid=cm)
    HA = K.empty("bow", (0, 0, 0))
    V.lathe("bow", [(.24, .0), (.25, .02), (.15, .02), (.155, .12), (.10, .20), (0, .22)], INK(), HA, n=40)
    Sp = Spino("croc", "short", "thin")
    TB = K.empty("tub", (0, 0, 0))
    V.lathe("tub", [(.0, -.08), (.40, -.08), (.50, .26), (.52, .27), (.48, .27), (.40, -.02), (0, -.02)], S0.TOM(), TB, n=50)
    z = ziad((0, 0, 0))
    keylight(1.35, (0, 2.0, 1.8))

    def anim(t, lt, u):
        W.put(t)
        g = ease(seg(u, .0, .42))
        CR.location = (lerp(-4.6, -1.75, g), 6.3, .92 + .04 * math.sin(1.9 * t))
        CR.rotation_euler, CR.scale = (0, -.10 - .04 * math.sin(1.9 * t), 0), (1.35,) * 3
        JW.rotation_euler = (0, .12 + .10 * abs(math.sin(4 * t)) * (u > .5), 0)
        ce.put((.7, .1), 1.0, lt - 1.9, .4)
        q = ease(seg(u, .52, .62)) * (1 - ease(seg(u, .84, .94)))
        HA.location = CR.matrix_basis @ Vector((-.02, 0, .56)) + Vector((-.30 * q, -.1, .62 * q))
        HA.rotation_euler = (0, -.7 * q, 0)
        Sp.put(t, (lerp(5.4, 3.55, g), 6.5, -.42), PI, 1.75, .05, (.62, .50, -.12), .15 * (u > .5) * abs(math.sin(3 * t)), (.5, .0), 1.1, lt - 1.4, 1.0, .05)
        h = M0.swell(W, t, 0, 4.4) if False else .02 * math.sin(2 * t)
        TB.location, TB.rotation_euler = (1.55, 4.3, .12 + h), (.05 * math.sin(2 * t), .06 * math.cos(1.7 * t), 0)
        z.location = (1.55, 4.35, -.02 + h)
        s = math.sin(1.6 * t)
        zi(T, t, z, (.58, -.18, 1.34 + .06 * s, .1, .1), (-.58, -.18, 1.34 - .06 * s, -.1, .1), 1, yaw=-.45 + .15 * math.sin(1.1 * t), pitch=-.05, lean=0, brows=1., blink=lt - 1.7)
        dolly(u, (-.75, -.35, 1.35), (.45, .05, 1.55), (-.15, 6, 1.40), (.10, 6, 1.42), lerp(24, 26, u), (.05, -.05))
        return {}
    return anim


def s_done(S, T):
    """From straight above: the finished report on the counter; Burghi draws the customer: a nose, a sail, a tear; the drawing blinks; the big paper head comes in from above and compares; a stamp as tall as a chair waits beside."""
    P.air("offi51", 1.3)
    hb(O.WOOD(1), None, (0, 5, -.05), (6, 5, .05), bevel=0)
    for i in range(9):
        hb(O.WOOD(0), None, (0, 1.2 + .95 * i, .0015), (6, .008, .002), bevel=0)
    PG = K.empty("pag", (0, 5.0, .02))
    hb(IVOR(), PG, (0, 0, 0), (1.50, 1.05, .006), bevel=0)
    hb(PETR(), PG, (0, .90, .010), (1.30, .07, .002), bevel=0)
    DR = K.empty("drw", (.62, -.12, .035), PG)
    DR.rotation_euler = (-PI / 2, 0, 0)
    MI = Spino("croc", "short", "thin", par=DR)
    LN = [(hb(INK(), PG, (0, 0, .010), (.05, .013, .002), bevel=0), .20 + .06 * ((5 * i) % 4), .62 - .19 * i, i) for i in range(7)]
    TR = ball(PETR(), PG, (0, 0, -9), .03)
    b = clerk()
    ST = stamp(None, 2.6)
    PN = K.empty("pen", (0, 0, 0))
    K.tube("pen", [(0, 0, 0), (.10, .10, .22), (.28, .28, .62)], .030, S0.TOM(), PN, [.2, 1, .9])
    K.light("AREA", (-2.5, 3.0, 5.5), 260, (1, .86, .60), 1.6)

    def anim(t, lt, u):
        for o, w, y, i in LN:
            q = seg(u, .02 + .05 * i, .08 + .05 * i)
            o.scale.x = max(.001, w * q)
            o.location = (-1.25 + w * q, y, .010)
        k = [ease(seg(u, .30 + .13 * j, .40 + .13 * j)) for j in range(3)]
        MI.put(t, (-.10, 0, 0), PI, .52 * max(.001, k[0]), .05, (.55, .42, -.10), 0, (.2, .2), 1.2, lt - 3.1, 1.3, .08)
        MI.B.scale = (max(.02, k[1]),) * 3
        e = (.8 * t) % 1
        TR.location = (-.02, -.10 - .45 * e, .06) if k[2] > .5 else (0, 0, -9)
        TR.scale = (.026, .036, .008)
        i = min(6, int(max(0, u - .02) / .05))
        PN.location = (LN[i][0].location.x + LN[i][0].scale.x, 5 + LN[i][2], .04) if u < .36 else (.60 + .5 * math.sin(9 * t), 4.95 + .35 * math.cos(7 * t), .04)
        bu(T, t, lt, b, -2.05, 5.6, .9, z=.02, look=(.4, -.5), wide=1.2, brow=.9, tilt=.05 * math.sin(4 * t), arms=(1.7, 1.9 + .1 * math.sin(20 * t)), blink=lt - 1.6)
        ST.location = (2.05, 5.7, lerp(.02, .30, ease(seg(u, .84, .95))))
        ST.rotation_euler = (0, .12 * math.sin(5 * t) * (u > .8), 0)
        dolly(ease(u), (.25, 2.75, 5.0), (-.15, 3.35, 4.3), (0, 5.05, 0), (.10, 5.10, 0), lerp(25, 26, u), (-.10, .07))
        return {}
    return anim
