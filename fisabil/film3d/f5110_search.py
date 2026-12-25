"""FILM 51, scene 10: the search for a moustache.

Lines: 0 B I shall write an advertisement: a moustache is lost... and under it a man! | 1 Z Nizar came back with two friends... and they searched for days! | 2 B is this his moustache? no! and this? no! and this is a broom! | 3 Z then they sat in a cafe... and hope was lost! | 4 B hope is lost? I shall file a report for hope too! | 5 Z and in that moment... a man passed in front of the table! | 6 B do not tell me... he has a moustache?! | 7 Z he has a moustache! it is he! | 8 B come on, Nizar! do not let him get away!"""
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
SOURCES = [(1, 1, "National Geographic"), (3, 3, "National Geographic"), (5, 5, "National Geographic")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_advert)), dict(t0=w(1) - .3, f=live(s_track)), dict(t0=w(2) - .3, f=live(s_parade)), dict(t0=w(3) - .3, f=live(s_cafe)),
            dict(t0=w(4) - .3, f=live(s_hope)), dict(t0=w(5) - .3, f=live(s_passes)), dict(t0=w(6) - .3, f=live(s_glass)), dict(t0=w(7) - .3, f=live(s_he)),
            dict(t0=w(8) - .3, f=live(s_chase))]


def lane(seed=1, y=9., dim=1.):
    """A small desert town: walls of clay, blue-green doors, small steps along the roofs."""
    r = random.Random(seed)
    ms = [K.pbr("b_cl9%d%d" % (i, int(10 * dim)), tuple(dim * q for q in c), .95, bump=.6, bscale=7) for i, c in enumerate(((.60, .33, .135), (.52, .25, .090), (.66, .42, .19)))]
    x = -8.5
    while x < 8.5:
        w, h = r.uniform(.8, 1.3), r.uniform(1.4, 2.4)
        yy = y + r.uniform(0, 1.2)
        hb(ms[r.randrange(3)], None, (x + w, yy, h), (w, .6, h), bevel=.03)
        for i in range(int(2 * w / .34)):
            hb(ms[2], None, (x + .17 + .34 * i, yy - .1, 2 * h + .07), (.09, .12, .08), bevel=.01)
        hb(PETR(), None, (x + w * r.uniform(.6, 1.4), yy - .61, .62), (.26, .02, .62), bevel=.01)
        for q in (.55, 1.45):
            hb(INK(), None, (x + w * q, yy - .61, 1.45 * h), (.11, .015, .17), bevel=0)
        x += 2 * w + .05


def tasm():
    return K.pbr("b_tas", (.040, .025, .014), .7, bump=1., bscale=40)


def tash(par=None, s=1., kind=0, m=None):
    """One of the moustaches of the country: 0 grand, 1 brush, 2 walrus, 3 pencil, 4 spirals."""
    E = K.empty("tsm", (0, 0, 0), par)
    E.scale = (s,) * 3
    m = m or tasm()
    if kind == 1:
        ball(m, E, (0, 0, 0), (.11, .04, .055))
        return E
    P_, w, r = (([(0, 0, .010), (.10, -.030, .020), (.22, -.010, -.020), (.33, .020, .010), (.36, .025, .075), (.31, .015, .10)], [1., 1.2, 1.05, .7, .45, .2], .046), None,
                ([(0, 0, .02), (.09, -.02, .0), (.17, -.01, -.08), (.20, .0, -.17)], [1.1, 1.4, 1.2, .3], .055),
                ([(0, 0, .0), (.10, -.01, .01), (.22, .01, -.01)], [.8, 1, .3], .017),
                ([(0, 0, .0), (.12, -.02, .0), (.24, 0, .0), (.31, .01, .07), (.27, .01, .14), (.20, .01, .10), (.24, .01, .06)], [1, 1.2, .9, .7, .6, .5, .3], .036))[kind] if kind != 1 else (None, None, None)
    for q in (-1, 1):
        K.tube("tsm", [(q * a, b_, c) for a, b_, c in P_], r, m, E, w)
    return E


def friend(k=0, s=1.):
    """The two friends: one with a sun hat, one with a cap; both with rucksacks."""
    f = folk(("curator", "sailor")[k], (0, 0, 0), 0, s)
    ball((S0.TOM(), PETR())[k], f.B, (0, .30, .74), (.22, .15, .26))
    if k == 0:
        V.lathe("hat", [(.40, .0), (.41, .015), (.25, .03), (.235, .15), (.15, .21), (0, .22)], IVOR(), f.H, n=50).location = (0, .03, .34)
        V.lathe("hat", [(.254, .035), (.245, .085)], S0.TOM(), f.H, n=50).location = (0, .03, .34)
    return f


def s_advert(S, T):
    """Burghi on a ladder pastes a poster as big as a gate on a wall: at the top a mighty moustache, under it an outline of a man, small, dotted; the glue drips; the brush paints his own face; goats eat the lower corner."""
    P.air("sand51", 1.45)
    lane(11, 7.6)
    hb(DUNE(), None, (0, 7, -.05), (14, 9, .05), bevel=0)
    PO = K.empty("pos", (.75, 6.78, 1.62))
    n, k = 16, 24
    X, Z_ = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, k))
    SH = K.mesh("pos", np.zeros((n * k, 3)), OK.grid(n, k), IVOR(), PO)
    D_ = K.empty("dra", (0, -.05, 0), PO)
    tash(D_, 2.5, 0).location = (0, 0, .62)
    hb(S0.TOM(), D_, (0, 0, 1.18), (.80, .003, .06), bevel=0)
    for i in range(26):                                              # the dotted man
        a = 2 * PI * i / 26
        ball(INK(), D_, (.17 * math.cos(a), 0, .02 + .20 * math.sin(a)), (.020, .004, .020))
    for i in range(22):
        a = PI * i / 21
        ball(INK(), D_, (.42 * math.cos(a), 0, -.98 + .70 * math.sin(a) ** .6), (.020, .004, .020))
    LD = K.empty("lad", (-.75, 0, 0))
    for q in (-1, 1):
        K.tube("lad", [(q * .24, 5.9, .02), (q * .22, 6.65, 2.7)], .032, O.WOOD(2), LD)
    for i in range(7):
        cyl(O.WOOD(1), LD, (0, 5.98 + .10 * i, .30 + .35 * i), .020, .46, (0, PI / 2, 0))
    b = clerk()
    BR = K.empty("brs", (0, 0, 0))
    K.tube("brs", [(0, 0, -.30), (0, 0, .12)], .022, O.WOOD(2), BR)
    hb(MUST(), BR, (0, 0, .22), (.13, .035, .08), bevel=.01)
    GT = K.empty("goa", (2.55, 5.9, 0))                              # a goat
    gm = K.pbr("b_goa", (.70, .55, .32), .9, bump=1., bscale=30)
    ball(gm, GT, (.25, 0, .52), (.36, .17, .22))
    GH = K.empty("goh", (-.12, 0, .74), GT)
    ball(gm, GH, (-.06, 0, 0), (.16, .10, .12))
    ball(gm, GH, (-.19, 0, -.04), (.08, .07, .065))
    for q in (-1, 1):
        K.tube("goh", [(.0, q * .05, .09), (.07, q * .07, .22), (.17, q * .08, .24)], .022, LEATHER(), GH, [1.2, .9, .2])
        ball(gm, GH, (.04, q * .13, .03), (.03, .08, .025), (.4 * q, 0, 0))
    K.tube("goh", [(-.17, 0, -.09), (-.19, 0, -.22)], .025, LEATHER(), GH, [1.2, .2])
    ge = Eyes(GH, (-.08, -.085, .05), .45, .06, lid=gm)
    for x in (.02, .12, .40, .50):
        cyl(LEATHER(), GT, (x, -.08 if x in (.02, .40) else .08, .18), .030, .36, n=12)
    DR = [(ball(IVOR(), None, (0, 0, -9), .02), i / 6) for i in range(6)]
    keylight(1.45, (0, 1.8, 2.0))

    def anim(t, lt, u):
        q = ease(seg(u, .08, .56))
        c = np.clip((1 - Z_) / 2 / max(.001, q), 0, 1)
        cu = np.clip(((1 - Z_) / 2 - q) / .2, 0, 1)
        # it is rolled down; the rest of the roll lies in front
        z_ = np.where((1 - Z_) / 2 <= q, 1.30 * Z_, 1.30 * (1 - 2 * q) + .10 * np.sin(18 * cu))
        y_ = np.where((1 - Z_) / 2 <= q, .01 * np.sin(5 * X + 9 * Z_) + 0 * c, -.10 + .10 * np.cos(18 * cu) - .03)
        ea = np.clip((u - .62) / .3, 0, 1)
        x_ = 1.02 * X - np.clip(.55 * ea * np.clip(-Z_ - .55, 0, 1) * 2.2 * np.clip(X, 0, 1), 0, .7) * (1 + .15 * np.sin(20 * Z_))
        A.put(SH, np.stack([x_, y_, z_], -1).reshape(-1, 3))
        D_.location = (0, -.05, 0) if q > .97 else (0, .20, 0)
        s = math.sin(7 * t)
        bu(T, t, lt, b, -.75, 5.75, lerp(.55, .1, seg(u, .66, .76)), z=.75 + .10 * abs(math.sin(3 * t)) * (u < .6), look=(lerp(.7, 0, seg(u, .66, .76)), .3), wide=1.1, brow=.9, tilt=.05 * s, arms=(1.5, 2.1 + .35 * s), blink=lt - 1.6)
        BR.location, BR.rotation_euler = (-.12, 5.50, 1.85 + .32 * s), (0, .5 + .3 * s, 0)
        for o, p in DR:
            e = (.8 * t + p) % 1
            o.location = (-.02 + .05 * math.sin(9 * p), 5.5, 1.9 - 1.9 * e * e)
            o.scale = (.018, .018, .035)
        GT.location = (lerp(5.2, 1.95, ease(seg(u, .30, .60))), 6.2, .02 * abs(math.sin(12 * t)) * (u < .6))
        GH.rotation_euler = (0, .12 * math.sin(11 * t) * (u > .6), 0)
        ge.put((-.6, .2), .9, lt - 2.2, .2)
        dolly(ease(u), (-.7, -.2, 1.25), (.55, .15, 1.65), (.10, 6.5, 1.60), (.45, 6.5, 1.50), lerp(22, 23, u), (.05, -.05))
        return {}
    return anim


def s_track(S, T):
    """The sun runs over the sky like a ball, up and down, up and down: day, night, day; below the three friends walk with a sketch of a moustache, over dunes, past camels; shoes wear out; one carries the other; their shadows turn like clock hands."""
    P.air("dusk51", 1.5)
    h = dunes(0, 71, (1.5, 26), (-14, 14), .20)
    SU = ball(glow("b_sun", (1, .52, .16), 1.4), None, (0, 24, 4), 1.0)
    MO = ball(glow("b_mo5", (1, .80, .44), 1.2), None, (0, 24, 4), .7)
    LI = K.light("POINT", (0, 6, 6), 400, (1, .80, .48), .5)
    fs = [nizar(1.), friend(0, .98), friend(1, 1.02)]
    SK_ = K.empty("skt", (0, 0, 0))
    hb(IVOR(), SK_, (0, 0, 0), (.30, .008, .20), bevel=.004)
    tash(SK_, .62, 0).location = (0, -.03, 0)
    CM = []
    for i in range(2):                                               # camels, chewing
        E = K.empty("cml", (0, 0, 0))
        m = K.pbr("b_cml", (.52, .29, .105), .9, bump=.8, bscale=26)
        K.tube("cml", [(-.62, 0, .98), (-.25, 0, 1.10), (.05, 0, 1.42), (.32, 0, 1.12), (.62, 0, 1.0)], .24, m, E, [.8, 1.15, .75, 1.15, .8])
        K.tube("cml", [(.60, 0, 1.0), (.98, 0, .98), (1.10, 0, 1.45), (1.22, 0, 1.66)], .11, m, E, [1.4, 1, .85, .8])
        hd = K.empty("cmh", (1.30, 0, 1.70), E)
        ball(m, hd, (.06, 0, 0), (.20, .11, .11))
        ball(m, hd, (.22, 0, -.04), (.10, .085, .075))
        ey = Eyes(hd, (.06, -.09, .07), .52, .07, lid=m)
        for x, y in ((-.52, -.12), (-.44, .12), (.46, -.12), (.54, .12)):
            K.tube("cml", [(x, y, .95), (x + .03, y, .5), (x, y, .03)], .062, m, E, [1.4, .85, .9])
        hb(S0.TOM(), E, (.05, 0, 1.36), (.26, .27, .05), bevel=.03)
        CM.append((E, hd, ey))
    keylight(1.2, (0, 1.6, 2.2))

    def anim(t, lt, u):
        ph = 3 * PI * u + .25
        s1, s2 = math.sin(ph), -math.sin(ph)
        SU.location = (8.0 * math.cos(ph) * -1, 24, 1.0 + 6.6 * s1)
        MO.location = (8.0 * math.cos(ph + PI) * -1, 24, 1.0 + 6.2 * s2)
        d = max(0, s1)
        LI.location = (-6 * math.cos(ph), 4.5, 2 + 4 * abs(s1))
        LI.data.energy = 120 + 700 * d
        LI.data.color = (1, .80, .48) if s1 > 0 else (.62, .80, .56)
        for i, f in enumerate(fs):
            x = lerp(-3.7, 1.7, u) + (1.15 - .95 * i)
            tir = .22 * u
            st = 8 * t + 2 * i
            f.R.location, f.R.rotation_euler.z = (x, 5.6 + .35 * i, h(x, 5.6 + .35 * i) + .05 * abs(math.sin(st))), .85
            f.pose(t, (.5, -.2 * u), .4 - .3 * u, .5 - .9 * u, .3 * math.sin(1.4 * t + i), tir * .8, .05 * math.sin(st), tir, 0, lt - 1.2 - .3 * i, a=(.36, -.28 - .10 * math.sin(st), .58) if i else (.30, -.44, .86), b=(-.36, -.28 + .10 * math.sin(st), .58))
        bpy.context.view_layer.update()
        SK_.matrix_world = fs[0].B.matrix_world @ Matrix.Translation((.30, -.50, 1.02)) @ Matrix.Rotation(.2, 4, "Y")
        for i, (E, hd, ey) in enumerate(CM):
            x = 3.6 - 9 * u * .55 + 2.8 * i
            E.location, E.scale, E.rotation_euler = (x, 9.2 + .8 * i, h(x, 9.2 + .8 * i) - .03), (-1.05, 1.05, 1.05), (0, 0, 0)
            hd.rotation_euler = (0, .06 * math.sin(6 * t + i), .25 * math.sin(t + i))
            ey.put((-.5, -.2), .7, lt - 1.7 - .5 * i, .1)
        dolly(ease(u), (-1.2, -.3, 1.25), (.95, -.5, 1.85), (-1.1, 6.5, 1.45), (.75, 6.5, 1.55), lerp(22, 22, u), (.05, -.05))
        return {}
    return anim


def s_parade(S, T):
    """A row of windows and doors opens like an advent of moustaches: walrus, brush, pencil, spirals; Burghi compares each with the drawing and puts a stamp; the last door: a broom with a hat; it falls into his arms."""
    P.air("sand51", 1.45)
    w0, w1 = K.pbr("b_cl90", (.60, .33, .135), .95, bump=.6, bscale=7), K.pbr("b_cl91", (.52, .25, .090), .95, bump=.6, bscale=7)
    hb(DUNE(), None, (0, 5, -.05), (14, 6, .05), bevel=0)
    DO, HD = [], []
    r = random.Random(4)
    sk = (K.pbr("b_sk2", (.42, .22, .10), .6), K.pbr("b_sk3", (.20, .10, .050), .6), K.pbr("b_sk4", (.54, .32, .18), .6))
    for i in range(5):
        x = -3.7 + 1.85 * i
        hb((w0, w1)[i % 2], None, (x, 8.0, 2.1), (.92, .5, 2.1), bevel=.02)
        for q in range(5):
            hb(w0, None, (x - .74 + .37 * q, 7.9, 4.27), (.10, .14, .09), bevel=.01)
        hb(INK(), None, (x, 7.48, .98), (.46, .02, .98), bevel=0)
        hb((S0.TOM(), MUST())[i % 2], None, (x, 7.44, 2.04), (.58, .06, .06), bevel=.01)
        E = K.empty("dor", (x - .46, 7.44, 0))
        hb(PETR(), E, (.46, 0, .97), (.45, .025, .96), bevel=.008)
        for a in range(3):
            hb(BRAS(), E, (.46, -.03, .35 + .6 * a), (.40, .006, .02), bevel=0)
        DO.append((E, i))
        if i < 4:
            H_ = K.empty("hed", (x, 7.1, 0))
            V.lathe("hed", [(.30, 0), (.28, .6), (.20, 1.05), (.10, 1.18), (0, 1.2)], K.pbr("b_rb%d" % i, ((.44, .28, .085), (.050, .16, .125), (.50, .15, .045), (.62, .50, .28))[i], .9), H_, n=40)
            ball(sk[i % 3], H_, (0, 0, 1.40), (.22, .20, .235))
            ball(sk[i % 3], H_, (0, -.21, 1.39), (.045, .05, .045))
            ey = Eyes(H_, (0, -.17, 1.50), .72, .085)
            V.lathe("kap", [(.215, 1.52), (.212, 1.60), (.17, 1.66), (0, 1.67)], (S0.TOM(), MUST(), OLIV(), LEATHER())[i], H_, n=40)
            ts = tash(H_, .80, (2, 1, 3, 4)[i])
            ts.location = (0, -.235, 1.315)
            HD.append((H_, ey, ts, i))
    BM = K.empty("brm", (3.7, 7.1, 0))
    K.tube("brm", [(0, 0, .55), (0, 0, 1.75)], .022, O.WOOD(2), BM)
    K.prim("cone", "brm", MUST(), BM, loc=(0, 0, .32), radius1=.20, radius2=.05, depth=.56, vertices=24)
    BI = K.empty("bri", (0, 0, 1.40), BM)
    V.lathe("hat", [(.27, .0), (.28, .015), (.17, .03), (.16, .15), (0, .17)], S0.TOM(), BI, n=40).location = (0, 0, .36)
    b = clerk()
    ST = stamp(None, .9)
    SK_ = K.empty("skt", (0, 0, 0))
    hb(IVOR(), SK_, (0, 0, 0), (.30, .008, .20), bevel=.004)
    tash(SK_, .62, 0).location = (0, -.03, 0)
    keylight(1.45, (0, 1.6, 1.9))
    del r

    def anim(t, lt, u):
        for E, i in DO:
            a = .04 + .17 * i
            E.rotation_euler = (0, 0, -1.9 * ease(seg(u, a, a + .05)))
        for H_, ey, ts, i in HD:
            a = .04 + .17 * i
            k = ease(seg(u, a + .02, a + .08))
            H_.location = (-3.7 + 1.85 * i, lerp(7.75, 7.05, k), .05 * math.sin(PI * k))
            ey.put((.0, -.1), 1.0, lt - .9 - .4 * i, .7)
            ts.rotation_euler = (0, .16 * math.sin(9 * t + i) * k, 0)
        x = -3.9
        for i in range(5):
            a = .04 + .17 * i
            x = lerp(x, (-3.0, -1.15, .70, 2.55, 2.75)[i], ease(seg(u, a - .03, a + .05)))
        f = ease(seg(u, .80, .90))
        BM.location, BM.rotation_euler = (lerp(3.7, 3.35, f), lerp(7.1, 5.9, f), .05 * f), (0, -.62 * f + .05 * math.sin(9 * t) * (f >= 1), 0)
        s = math.sin(12 * t)
        bu(T, t, lt, b, x, 5.55, .62, z=0, look=(.3, .3), wide=1.2 + .3 * f, brow=.8 + .5 * f, tilt=.05 * s, arms=(1.9, 1.7 + .5 * f + .3 * max(0, s)), blink=lt - 2.0)
        SK_.location, SK_.rotation_euler = (x - .62, 5.35, 1.30), (0, .1 * s, 0)
        ST.location = (x + .62, 5.30, .95 + .16 * max(0, s)) if f < .5 else (x + .7, 5.2, .02)
        cx = lerp(-1.9, 1.7, ease(seg(u, .04, .86)))
        cam((cx * .92, lerp(.6, .3, u), lerp(1.25, 1.55, u)), (cx, 7, 1.35), lerp(24, 23, u), roll=lerp(.05, -.05, u))
        return {}
    return anim


def cafe(dim=1.):
    """The cafe at the corner: an awning, a wall of blue-green tiles, a brass counter."""
    lane(17, 10.2, dim)
    hb(K.pbr("b_cf0", (.46, .30, .135), .8, bump=.4, bscale=9), None, (0, 7, -.05), (14, 8, .05), bevel=0)
    for i in range(18):
        for j in range(5):
            hb((PETR(), OLIV(), IVOR())[(i * 2 + j * 3) % 5 % 3], None, (-3.9 + .36 * i, 9.38, .20 + .36 * j), (.17, .03, .17), bevel=.01)
    hb(K.pbr("b_cl92", (.66, .42, .19), .95, bump=.6, bscale=7), None, (-.85, 9.6, 1.9), (3.35, .16, 1.9), bevel=.02)
    for i in range(16):
        a, b_ = -4.3 + .43 * i, -4.3 + .43 * (i + 1)
        K.mesh("awn", np.array([(a, 9.3, 3.15), (b_, 9.3, 3.15), (b_, 7.9, 2.65), (a, 7.9, 2.65), (b_, 7.9, 2.45), (a, 7.9, 2.45)]), [(0, 1, 2, 3), (3, 2, 4, 5)], (S0.TOM(), IVOR())[i % 2], None, smooth=False)


def ctable(x, y, s=1.):
    """A round cafe table with a pot and three glasses of tea."""
    E = K.empty("ctb", (x, y, 0))
    E.scale = (s,) * 3
    V.lathe("ctb", [(0, 0), (.26, 0), (.24, .04), (.05, .08), (.04, .60), (.42, .62), (.44, .65), (0, .65)], BRAS(), E, n=50)
    for a in (.3, 2.4, 4.6):
        V.lathe("tgl", [(0, .655), (.045, .655), (.055, .78), (.050, .78)], K.pbr("b_tea", (.42, .20, .030), .08, coat=1., alpha=.8), E, n=24).location = (.24 * math.cos(a), .24 * math.sin(a), 0)
    return E


def potty(par=None):
    """A brass teapot with a long beak; root at its handle."""
    E = K.empty("tpt", (0, 0, 0), par)
    V.lathe("tpt", [(0, -.10), (.12, -.10), (.16, .0), (.12, .11), (.06, .15), (.02, .22), (0, .23)], BRAS(), E, n=40)
    K.tube("tpt", [(.13, 0, -.04), (.25, 0, .02), (.30, 0, .13), (.37, 0, .17)], .024, BRAS(), E, [1.4, 1, .8, .7])
    K.tube("tpt", [(-.13, 0, .06), (-.25, 0, .06), (-.24, 0, -.05), (-.14, 0, -.06)], .018, LEATHER(), E)
    return E


def s_cafe(S, T):
    """Evening at the cafe: the three sit with their heads on the table, hats over faces; tea is poured from high, high above, a golden thread longer than a man; Ziad is the waiter and pours without looking; a fly walks over the sketch."""
    P.air("dusk51", 1.45)
    cafe(.9)
    ctable(.25, 5.7, 1.1)
    fs = [nizar(1.), friend(0, .98), friend(1, 1.02)]
    for x, y in ((-.85, 6.1), (.30, 6.75), (1.35, 6.0)):
        V.lathe("stl", [(0, 0), (.20, 0), (.18, .42), (.22, .46), (0, .47)], O.WOOD(1), None, n=30).location = (x, y, 0)
    TP = potty()
    ST = K.tube("tea", [(0, 0, .1 * i) for i in range(12)], .013, K.pbr("b_te2", (.80, .42, .070), .08, coat=1.), None)
    SK_ = K.empty("skt", (.55, 5.25, .725))
    SK_.rotation_euler = (-PI / 2 + .05, 0, .3)
    hb(IVOR(), SK_, (0, 0, 0), (.20, .004, .13), bevel=0)
    tash(SK_, .40, 0).location = (0, -.015, 0)
    for x in (-3, -1.5, 0, 1.5):
        ball(glow("b_lpc", (1, .72, .34), 1.6), None, (x, 7.95, 2.30), (.08, .08, .10))
    K.light("POINT", (.2, 5.4, 2.7), 190, (1, .74, .40), .3)
    z = ziad((0, 0, 0))
    keylight(1.1, (0, 1.8, 1.7))

    def anim(t, lt, u):
        dn = ease(seg(u, .20, .55))
        for i, (f, (x, y), rz) in enumerate(zip(fs, ((-.85, 6.1), (.30, 6.75), (1.35, 6.0)), (.75, 0., -.75))):
            f.R.location, f.R.rotation_euler.z = (x, y, .06), rz
            d = ease(seg(u, .10 + .14 * i, .30 + .14 * i))
            br = .015 * math.sin(1.6 * t + i)
            f.pose(t, (0, -.6), .1 - .2 * d, -.6, .2 * d * (-1) ** i, .35 * d + br, .25 * d * (-1) ** i, .40 * d + br, 0, lt - 1.1 if d < .8 else .05, a=(.28, -.44, .66), b=(-.28, -.44, .66))
        up = ease(seg(u, .10, .60))
        z.location = (-2.05, 5.2, 0)
        P1 = (.60, -.10, lerp(1.10, 1.70, up))
        zi(T, t, z, P1 + (.1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.4, -.45, up), pitch=-.05, lean=.02, brows=.4, blink=lt - 1.8)
        p = Vector(z.location) + Vector(P1)
        TP.location, TP.rotation_euler = p + Vector((.20, 0, .02)), (0, .62, 0)
        a = p + Vector((.60, 0, -.05))
        gl = Vector((.25 + 1.1 * .24 * math.cos(2.4), 5.7 + 1.1 * .24 * math.sin(2.4), .80))
        A.pts(ST, [(lerp(a.x, gl.x, (i / 11) ** .55), lerp(a.y, gl.y, i / 11), lerp(a.z, gl.z, (i / 11) ** 1.25)) for i in range(12)] if .08 < u < .92 else [(0, 0, -9 - .1 * i) for i in range(12)])
        dolly(ease(u), (-.75, .55, 1.15), (.45, .15, 1.75), (-.35, 5.9, 1.30), (-.15, 6, 1.25), lerp(25, 22, u), (.04, -.04))
        del dn
        return {}
    return anim


def s_hope(S, T):
    """On the cafe table a small shining bird, hope, puts on a hat, takes a suitcase and leaves; Burghi files the report: name: hope, height: small; he runs after it with a butterfly net; it hides under a glass."""
    P.air("dusk51", 1.5)
    cafe(.9)
    hb(BRAS(), None, (0, 5.6, .58), (2.5, .62, .03), bevel=.02)
    for q in (-1, 1):
        cyl(BRAS(), None, (q * 2.1, 5.6, .28), .05, .56, n=24)
    HB = K.empty("hop", (0, 0, 0))
    gl = glow("b_hop", (1, .70, .22), 1.5)
    ball(gl, HB, (0, 0, .18), (.17, .13, .15))
    HH = K.empty("hoh", (-.12, 0, .34), HB)
    ball(gl, HH, (0, 0, 0), (.105, .10, .10))
    K.prim("cone", "hop", S0.TOM(), HH, loc=(-.13, 0, -.01), rot=(0, -PI / 2, 0), radius1=.030, radius2=.004, depth=.09, vertices=14)
    he = Eyes(HH, (-.03, -.09, .03), .42, .07)
    V.lathe("hat", [(.13, .0), (.135, .01), (.075, .02), (.07, .10), (0, .11)], INK(), HH, n=30).location = (.02, 0, .08)
    WG = [K.mesh("hop", np.array([(.02, q * .12, .22), (.20, q * .16, .26), (.17, q * .18, .12), (.02, q * .13, .12)]), [(0, 1, 2, 3)], MUST(), HB, smooth=False) for q in (-1, 1)]
    del WG
    LG = [cyl(S0.TOM(), HB, (q * .04, 0, .03), .010, .08, n=8) for q in (-1, 1)]
    SC = K.empty("sui", (0, 0, 0))
    hb(LEATHER(), SC, (0, 0, -.09), (.09, .035, .065), bevel=.012)
    K.tube("sui", [(-.03, 0, -.03), (0, 0, .0), (.03, 0, -.03)], .008, BRAS(), SC)
    LI = K.light("POINT", (0, 0, 0), 30, (1, .74, .32), .1)
    GLS = K.empty("tgl", (0, 0, 0))
    V.lathe("tgl", [(.17, 0), (.20, .50), (.12, .56), (0, .57)], K.pbr("b_gls", (.60, .74, .56), .05, alpha=.10, coat=1.), GLS, n=40)
    b = clerk()
    NT = K.empty("net", (0, 0, 0))
    K.tube("net", [(0, 0, -.5), (0, 0, .35)], .018, O.WOOD(2), NT)
    ring(BRAS(), NT, (0, 0, .58), .23, .014, (PI / 2, 0, 0))
    n, k = 24, 7
    a, v = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, k))
    K.mesh("net", np.stack([.23 * (1 - v ** 2) * np.cos(a), .34 * v, .58 + .23 * (1 - v ** 2) * np.sin(a)], -1).reshape(-1, 3), OK.grid(n, k), IVOR(), NT).modifiers.new("w", "WIREFRAME").thickness = .008
    keylight(1.25, (0, 2.0, 1.7))

    def anim(t, lt, u):
        g = ease(seg(u, .14, .62))
        hop = abs(math.sin(9 * t)) * (0 < g < 1)
        x = lerp(1.75, -1.55, g)
        HB.location, HB.scale = (x, 5.45, .61 + .10 * hop), (1.35,) * 3
        HH.rotation_euler = (0, .10 * math.sin(6 * t), 0)
        he.put((-.3 + .9 * (u > .7) * math.sin(5 * t), 0), 1.0, lt - 1.4, .9)
        for i, o in enumerate(LG):
            o.rotation_euler = (0, .6 * math.sin(9 * t + PI * i) * (0 < g < 1), 0)
        SC.location = (x - .30, 5.28, .88 + .10 * hop)
        LI.location = (x, 5.0, 1.15)
        c = ease(seg(u, .64, .74))
        GLS.location = (-1.60, 5.45, lerp(4.0, .61, c))
        GLS.scale = (1.5,) * 3
        j = ease(seg(u, .10, .24))
        bx = lerp(2.9, lerp(2.35, -.35, ease(seg(u, .30, .72))), j)
        sw = math.sin(6 * t)
        bu(T, t, lt, b, bx, 6.75, -.45, z=.22 + .10 * abs(sw), look=(-.7, -.2), wide=1.25, brow=1.0, tilt=-.08 * sw, arms=(1.6, 2.2 + .3 * sw), blink=lt - 1.9)
        NT.location, NT.rotation_euler = (bx - .55, 6.35, 1.45 + .15 * sw), (0, -.75 - .35 * sw, 0)
        dolly(ease(u), (.75, 1.05, 1.35), (-.65, .85, 1.45), (.55, 5.8, 1.15), (-.45, 5.8, 1.15), lerp(24, 24, u), (.05, -.06))
        return {}
    return anim


def s_passes(S, T):
    """Close at the table: tea glasses in front, Nizar's sleeping head; behind them, in the golden light of the lane, a robe goes by, slowly, from right to left; first only a shadow over the table, then the edge of a cap; the glasses ring softly."""
    P.air("dusk51", 1.6)
    lane(17, 10.2, .9)
    hb(K.pbr("b_cf0", (.46, .30, .135), .8, bump=.4, bscale=9), None, (0, 7, -.05), (14, 8, .05), bevel=0)
    hb(BRAS(), None, (0, 4.6, .60), (2.6, .60, .03), bevel=.02)
    GL = []
    for i, x in enumerate((-1.55, -.95, 1.45)):
        E = K.empty("tgl", (x, 4.45 + .15 * (i % 2), .635))
        V.lathe("tgl", [(0, .0), (.085, .0), (.105, .24), (.098, .24)], K.pbr("b_gls", (.60, .74, .56), .05, alpha=.10, coat=1.), E, n=30)
        cyl(K.pbr("b_te2", (.80, .42, .070), .08, coat=1.), E, (0, 0, .09), .088, .15, n=30)
        GL.append((E, i))
    TP = potty()
    TP.location, TP.scale = (2.05, 4.75, .76), (1.25,) * 3
    f = nizar(1.05)
    g_ = tashman(1.15)
    for x in (-4.5, -2.2, 2.6, 4.9):
        palm(None, (x, 9.4, 0), 2.2, .14, int(x * 3))
    K.light("SPOT", (4.5, 6.8, 3.2), 1300, (1, .66, .28), .3, (0, 8, 1.0), angle=70)
    keylight(1.05, (0, 1.6, 1.7))

    def anim(t, lt, u):
        x = lerp(4.6, -2.6, seg(u, .06, 1.0))
        st = 6.2 * t
        g_.R.location, g_.R.rotation_euler.z = (x, 7.6, .04 * abs(math.sin(st))), -1.15
        g_.pose(t, (-.2, 0), .3, .5, 0, 0, .04 * math.sin(st), .04, 0, lt - 1.8, a=(.36, -.18 - .10 * math.sin(st), .60), b=(-.36, -.18 + .10 * math.sin(st), .60))
        g_.mst.rotation_euler = (0, .10 * math.sin(2 * st), 0)
        wk = ease(seg(u, .60, .70))
        f.R.location, f.R.rotation_euler.z = (.20, 5.25, .10), lerp(.2, -.5, seg(u, .7, .85))
        f.pose(t, (lerp(0, -.6, wk), lerp(-.8, .3, wk)), lerp(0, 1.4, wk), lerp(-.2, 1.1, wk), 0, lerp(.42, -.05, wk), lerp(.35, 0, wk), lerp(.42, .02, wk), .4 * wk, .05 if wk < .4 else lt - 9, a=(.32, -.46, .68), b=(-.32, -.46, .68))
        for E, i in GL:
            r_ = math.exp(-((x - E.location.x) / 1.6) ** 2)
            E.rotation_euler = (.03 * r_ * math.sin(40 * t + i), .03 * r_ * math.cos(37 * t + i), 0)
        dolly(ease(u), (.55, .75, 1.05), (-.25, .95, 1.25), (.45, 6, 1.05), (.05, 6, 1.18), lerp(25, 26, u), (-.04, .04))
        return {}
    return anim


def s_glass(S, T):
    """Through the tea glass: the whole world golden, bent, upside down; in it hangs a moustache, large and wavy; Burghi's eyes from both sides of the glass, huge; the glass is put down: it is real."""
    P.air("dusk51", 1.7)
    lane(17, 9.4, .9)
    hb(K.pbr("b_cf0", (.46, .30, .135), .8, bump=.4, bscale=9), None, (0, 7, -.05), (14, 8, .05), bevel=0)
    TE = K.empty("glb", (0, 0, 0))
    ball(glow("b_tgw", (.52, .24, .035), .7), TE, (0, .10, 0), (1.22, .02, 1.22))
    BI = K.empty("bia", (0, 0, 0), TE)
    ts = tash(BI, 2.4, 0)
    hb(K.pbr("b_rbg", (.60, .34, .10), .9), BI, (0, .07, -.85), (.52, .01, .30), bevel=.05)
    ball(K.pbr("b_sk2", (.42, .22, .10), .6), BI, (0, .06, .12), (.58, .02, .62))
    ball(K.pbr("b_sk2", (.42, .22, .10), .6), BI, (0, -.01, .17), (.11, .04, .11))
    te = Eyes(BI, (0, .0, .42), 1.7, .10)
    ring(BRAS(), TE, (0, 0, 0), 1.24, .055, (PI / 2, 0, 0))
    ball(K.pbr("b_gl2", (.95, .70, .30), .05, alpha=.06, coat=1.), TE, (0, -.25, 0), (1.22, .10, 1.22))
    HL = [K.tube("hig", [(1.0 * math.cos(a), -.34, 1.0 * math.sin(a)) for a in np.linspace(s0, s0 + .7, 7)], .030, glow("b_hig", (1, .86, .56), 1.0), TE, [.1, .8, 1, 1, 1, .8, .1]) for s0 in (1.9, 5.2)]
    del HL
    b = clerk()
    f = tashman(1.1)
    keylight(1.3, (0, 1.8, 1.7))

    def anim(t, lt, u):
        dn = ease(seg(u, .66, .80))
        TE.location = (.42, 5.1, lerp(1.62, -1.6, dn) + .03 * math.sin(2 * t))
        TE.rotation_euler = (0, .05 * math.sin(1.4 * t), 0)
        fl = ease(seg(u, .34, .46))
        w = .10 * math.sin(4 * t)
        BI.rotation_euler = (0, PI * (1 - fl), 0)
        BI.scale = (1 + w, 1, 1 - w)
        for i, o in enumerate(ts.children):
            o.rotation_euler = (0, (.14 * math.sin(5 * t)) * (-1) ** i, 0)
        te.put((-.3, 0), 1.0, lt - 2.2, .4)
        f.R.location, f.R.rotation_euler.z = (.55, 7.4, .02), -.2
        f.pose(t, (-.4, 0), .7, .8, 0, 0, .05 * math.sin(2 * t), 0, 0, lt - 3.6, a=(.38, -.20, .62), b=(-.38, -.20, .62))
        f.mst.rotation_euler = (0, .16 * math.sin(7 * t) * (u > .8), 0)
        k = ease(seg(u, .10, .24))
        bu(T, t, lt, b, lerp(-3.4, -1.55, k), 4.9, .45, z=.10, look=(.8, .15), wide=1.35 + .15 * dn, brow=1.2, tilt=.08 * math.sin(3 * t), arms=(1.6 + .6 * dn, 1.8 + .5 * dn), blink=lt - 1.5)
        dolly(ease(u), (.25, .55, 1.45), (-.15, .85, 1.55), (.05, 5.6, 1.45), (-.10, 5.8, 1.40), lerp(23, 25, u), (.05, -.05))
        return {}
    return anim


def s_he(S, T):
    """Ziad jumps onto the table, points with his whole arm; the lane freezes, doves in the air stop; a beam of evening sun falls on the moustache alone, it shines like a crown; the man turns round slowly; a leaf falls."""
    P.air("dusk51", 1.5)
    cafe(.8)
    ctable(-1.75, 5.5, 1.25)
    f = tashman(1.25)
    n_ = nizar(1.05)
    SPT = K.light("SPOT", (4.6, 4.2, 5.4), 10, (1, .74, .34), .05, (1.55, 6.3, 1.3), angle=12)
    BM_ = K.mesh("bem", np.array([(3.9, 6.35, 5.6), (4.7, 6.35, 5.3), (1.95, 6.35, 1.05), (1.15, 6.35, 1.75)]), [(0, 1, 2, 3)], K.pbr("b_bem", (1, .74, .34), .9, alpha=.10, emit=(1, .70, .30), es=.35), None, smooth=False)
    RY = [K.tube("ray", [(0, 0, 0), (0, 0, 1)], .012, glow("b_ray", (1, .76, .32), 1.6), None, [1, .2]) for _ in range(12)]
    r = random.Random(5)
    DV = []
    vb = np.array([(-.30, 0, .0), (.28, 0, .06), (0, 0, -.06), (-.02, -.26, .12), (-.02, .26, .12), (.12, 0, .0)])
    for i in range(7):
        o = K.mesh("dov", vb * .8, [(0, 2, 5), (5, 2, 1), (0, 3, 5), (0, 5, 4)], K.pbr("b_dov", (.62, .48, .28), .9), None, smooth=False)
        DV.append((o, r.uniform(-1, 1), r.uniform(0, 1), i))
    z = ziad((0, 0, 0))
    keylight(1.2, (0, 1.6, 1.8))

    def anim(t, lt, u):
        j = seg(u, .02, .14)
        z.location = (-1.75, lerp(4.9, 5.5, ease(j)), .82 * ease(j) + .35 * math.sin(PI * j))
        p = ease(seg(u, .12, .20))
        zi(T, t, z, (lerp(.34, .62, p), lerp(-.26, -.12, p), lerp(1.0, 1.30, p), .1, .1), (-.36, -.20, lerp(1.0, 1.10, p), -.1, .3), 1, yaw=.50, pitch=.04, lean=.05 * p, brows=1.2, blink=lt - 1.9)
        tn = ease(seg(u, .36, .66))
        f.R.location, f.R.rotation_euler.z = (1.55, 6.4, .02), lerp(PI + .4, -.15, tn)
        f.pose(t, (-.5, .1), .6 * tn, .7 * tn, 0, 0, 0, 0, 0, lt - 3.4, a=(.38, -.20, .62), b=(-.38, -.20, .62))
        tw = seg(u, .70, .78)
        f.mst.rotation_euler = (0, .22 * math.sin(4 * PI * tw), 0)
        l_ = ease(seg(u, .50, .66))
        SPT.data.energy = 2600 * l_
        BM_.location.z = 0 if l_ > .3 else -30
        for i, o in enumerate(RY):
            a = 2 * PI * i / 12 + .2 * t
            q = ease(seg(u, .66, .76))
            c = Vector((1.55, 5.7, 1.33))
            d = Vector((math.cos(a), 0, .72 * math.sin(a)))
            A.pts(o, [c + d * .62, c + d * (.62 + .40 * q * (1 + .2 * math.sin(6 * t + i)))] if q > 0 else [(0, 0, -9), (0, 0, -9.1)])
        for o, x, y, i in DV:
            k = min(1, u / .16)
            o.location = (-3.5 + 1.1 * i + 1.6 * k, 7.6 + y, 2.6 + .5 * x + .5 * k)
            v = vb * .8
            v = v.copy()
            v[3:5, 2] += .20 * math.sin(17 * t + i) * (k < 1)
            A.put(o, v)
        g = ease(seg(u, .12, .30))
        n_.R.location, n_.R.rotation_euler.z = (-.55, 6.7, .10 * g), .8
        n_.pose(t, (.5, .1), 1.3 * g, 1.1 * g, 0, 0, 0, .10 * g, .8 * g, lt - 2.6, a=(lerp(.36, .20, g), -.34, lerp(.6, 1.05, g)), b=(lerp(-.36, -.20, g), -.34, lerp(.6, 1.05, g)))
        dolly(ease(u), (-.75, .35, 1.25), (.65, .95, 1.45), (-.45, 6, 1.45), (.75, 6.2, 1.38), lerp(23, 27, ease(u)), (.05, -.05))
        return {}
    return anim


def s_chase(S, T):
    """The hunt: chairs fall, tea flies in an arc; the man strides, long robe, calm; behind him Nizar, the friends, Burghi on his wheel with a tray, chickens, a goat with a piece of the poster in its mouth; all through one narrow lane."""
    P.air("dusk51", 1.6)
    r = random.Random(3)
    ms = [K.pbr("b_cl9%d" % i, c, .95, bump=.6, bscale=7) for i, c in enumerate(((.60, .33, .135), (.52, .25, .090), (.66, .42, .19)))]
    hb(K.pbr("b_cf0", (.46, .30, .135), .8, bump=.4, bscale=9), None, (0, 7, -.05), (16, 8, .05), bevel=0)
    BL = []
    for i in range(14):                                              # the lane goes past behind them
        E = K.empty("hus", (0, 8.6, 0))
        h = r.uniform(1.3, 2.3)
        hb(ms[i % 3], E, (0, 0, h), (1.0, .5, h), bevel=.03)
        hb(PETR(), E, (r.uniform(-.5, .5), -.52, .62), (.28, .02, .62), bevel=.01)
        for q in (-1, 1):
            hb(glow("b_win", (1, .66, .26), 1.0) if r.random() < .5 else INK(), E, (q * .5, -.52, 1.5 * h), (.12, .015, .18), bevel=0)
        BL.append((E, i))
    f, n_, a_, c_ = tashman(1.12), nizar(1.02), friend(0, .98), friend(1, 1.0)
    b = clerk()
    TR = K.empty("try", (0, 0, 0))
    cyl(BRAS(), TR, (0, 0, 0), .30, .02, n=50)
    GL = [V.lathe("tgl", [(0, .0), (.05, .0), (.06, .14), (.055, .14)], K.pbr("b_te2", (.80, .42, .070), .08, coat=1.), TR, n=24) for _ in range(3)]
    CH = []
    for i in range(3):                                               # hens
        E = K.empty("hen", (0, 0, 0))
        m = (IVOR(), LEATHER(), MUST())[i]
        ball(m, E, (0, 0, .20), (.18, .12, .14))
        ball(m, E, (-.15, 0, .36), (.075, .07, .085))
        K.prim("cone", "hen", S0.TOM(), E, loc=(-.25, 0, .35), rot=(0, -PI / 2, 0), radius1=.022, radius2=.003, depth=.07, vertices=10)
        ball(S0.TOM(), E, (-.15, 0, .45), (.045, .015, .035))
        K.mesh("hen", np.array([(.12, 0, .24), (.32, -.04, .40), (.34, .04, .28)]), [(0, 1, 2)], m, E, smooth=False)
        w = [K.mesh("hen", np.array([(-.05, q * .11, .22), (.12, q * .14, .22), (.05, q * .26, .30)]), [(0, 1, 2)], m, E, smooth=False) for q in (-1, 1)]
        CH.append((E, w, i))
    DS = [(ball(K.pbr("b_dus", (.62, .42, .20), .95), None, (0, 0, -9), .1), i / 22, r.uniform(-1, 1)) for i in range(22)]
    keylight(1.35, (0, 1.6, 1.9))

    def anim(t, lt, u):
        v = 2.6 * t
        for E, i in BL:
            E.location.x = ((2.06 * i + v) % 28.84) - 14.4
        st = 7 * t
        f.R.location, f.R.rotation_euler.z = (-2.75 + .25 * math.sin(1.1 * t), 5.9, .04 * abs(math.sin(.7 * st))), -1.1
        f.pose(t, (-.3, 0), .2, .4, 0, 0, .03 * math.sin(st), .05, 0, lt - 1.5, a=(.36, -.18 - .12 * math.sin(.7 * st), .62), b=(-.36, -.18 + .12 * math.sin(.7 * st), .62))
        f.mst.rotation_euler = (0, .14 * math.sin(st), 0)
        for i, (g, x, y) in enumerate(((n_, -.95, 5.7), (a_, .55, 6.4), (c_, 1.55, 5.9))):
            ph = 1.7 * st + 1.4 * i
            g.R.location, g.R.rotation_euler.z = (x + .2 * math.sin(1.7 * t + i), y, .16 * abs(math.sin(ph))), -1.0
            g.pose(t, (-.5, .1), 1., .9, 0, 0, .06 * math.sin(ph), .16, .5, lt - 1.1 - .3 * i, a=(.34, -.30 - .22 * math.sin(ph), .86), b=(-.40 - (.2 if i == 0 else 0), -.36 + .22 * math.sin(ph) * (i > 0), .86 + (.25 if i == 0 else 0)))
        bx = 2.75 + .15 * math.sin(2.3 * t)
        bu(T, t, lt, b, bx, 5.1, -.55, z=.08 * abs(math.sin(9 * t)), look=(-.7, .1), wide=1.35, brow=1.1, tilt=-.14 + .05 * math.sin(6 * t), arms=(1.8, 2.45), blink=lt - 1.9)
        TR.location, TR.rotation_euler = (bx - .66, 4.95, 1.62 + .03 * math.sin(9 * t)), (.06 * math.sin(7 * t), .10 * math.sin(6 * t), 0)
        for i, o in enumerate(GL):
            o.location = (.14 * math.cos(2.1 * i), .14 * math.sin(2.1 * i), .02 + .22 * max(0, math.sin(5 * t + 2 * i)))
            o.rotation_euler = (0, 1.2 * max(0, math.sin(5 * t + 2 * i)), 0)
        for E, w, i in CH:
            x = -1.9 + 1.7 * i + .4 * math.sin(2 * t + 2 * i)
            E.location, E.scale = (x, 4.75, .22 * abs(math.sin(8 * t + i))), (1.1,) * 3
            for j, o in enumerate(w):
                o.rotation_euler = (.6 * math.sin(26 * t + i) * (-1) ** j, 0, 0)
        for o, p, q in DS:
            e = (1.1 * t + p) % 1
            o.location = (-2.5 + 5.5 * ((p * 7) % 1) + 1.5 * e, 5.4 + .5 * q, .06 + .28 * e)
            o.scale = (.05 + .16 * e * (1 - e) * 4,) * 3
        dolly(u, (.55, -.5, 1.15), (-.45, -.35, 1.55), (.05, 6, 1.25), (.0, 6, 1.20), lerp(22, 22, u), (.05, -.06))
        return {}
    return anim
