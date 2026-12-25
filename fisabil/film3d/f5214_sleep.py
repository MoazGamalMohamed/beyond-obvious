"""FILM 52, scene 14: the fire goes to sleep.

Lines: 0 Z and this is what they are doing now... wells pull the gas away from it! | 1 B and the fire? | 2 Z it has shrunk... almost three times! | 3 B poor thing! it used to light the whole desert! | 4 Z once it was seen from far away... and now you have to come close! | 5 B is it ill? | 6 Z no... tired, after fifty years without sleep! | 7 B then I will sing to it: sleep, o fire! | 8 Z lower your voice... you will wake the neighbours!"""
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
    from firehole import Blaze, Camel, Engine, Flames, Gas, Germ, Micro, Mountain, Pit, Sparks, Splash, bucket, burghi, phone, rig, station, suit, well, yurt, FM, RED, SANDN, SCORCH, SILV, TILE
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
SOURCES = [(0, 0, "RFE/RL"), (2, 2, "Popular Science"), (4, 4, "Popular Science")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_wells)), dict(t0=w(1) - .3, f=live(s_slippers)), dict(t0=w(2) - .3, f=live(s_chart)), dict(t0=w(3) - .3, f=live(s_beacon)),
            dict(t0=w(4) - .3, f=live(s_near)), dict(t0=w(5) - .3, f=live(s_doctor)), dict(t0=w(6) - .3, f=live(s_sheep)), dict(t0=w(7) - .3, f=live(s_song)),
            dict(t0=w(8) - .3, f=live(s_hush))]


def s_wells(S, T):
    """The desert cut like a cake: below lies the green lake of gas; three wells drink from it with long straws, their wheels turn; the last bubbles on the way to the hole turn round and go to the wells; the lake sinks; Ziad turns a wheel."""
    P.air("nite52", 1.8)
    stars(150, 161, (24, 44))
    er = K.pbr("f_erd", (.21, .125, .055), .95, bump=1., bscale=5, col2=(.13, .075, .035), cscale=1.2)
    hb(er, None, (0, 8.0, 1.02), (9, 1.4, .22), bevel=.02)
    hb(er, None, (0, 8.6, -.4), (9, .8, 1.5), bevel=0)
    dunes(1.24, 162, (7.0, 30), (-18, 18), .05, SCORCH())
    ga = K.pbr("f_gas", (.24, .40, .070), .5, sss=.4, coat=.4, emit=(.30, .5, .06), es=.10)
    n = 80
    XL = np.linspace(-6, 6, n)
    LK = K.mesh("lak", np.zeros((n * 2, 3)), OK.grid(n, 2), ga, None)
    WL, ST = [], []
    for i, x in enumerate((-2.55, -.95, .60)):
        E, W_, N_ = well((x, 7.3, 1.26), .85)
        WL.append((W_, N_))
        ST.append(K.tube("stw", [(x + .39, 7.05, 1.4), (x + .39, 6.95, .9), (x + .39 - .02, 6.95, -.5), (x + .39, 6.95, -1.0)], .07, (S0.TOM(), IVOR(), S0.TOM())[i], None))
    BU = []
    for i in range(18):
        E = K.empty("gbu", (0, 0, 0))
        ball(ga, E, (0, 0, 0), .075)
        BU.append((E, i % 3, (i * .618) % 1))
    ovi = K.pbr("f_ovi", (.16, .070, .025), .8, bump=.4, bscale=12)
    ball(ovi, None, (2.85, 6.75, 1.25), (.95, .18, .85))
    BZ = Blaze(.80, bags=True)
    LI = K.light("POINT", (2.8, 5.9, 1.2), 60, (1, .5, .15), .3)
    z = B0.ziad()
    z.scale = (.72,) * 3
    keylight(1.45, (0, 1.9, 2.4))

    def anim(t, lt, u):
        lv = lerp(-.02, -.42, ease(u))
        top = lv + .03 * np.sin(3 * XL + 2.2 * t) + .02 * np.sin(7 * XL - 3 * t)
        A.put(LK, np.concatenate([np.stack([XL, 0 * XL + 7.02, 0 * XL - 1.8], -1), np.stack([XL, 0 * XL + 7.02, top], -1)]))
        for i, (W_, N_) in enumerate(WL):
            W_.rotation_euler = (0, 2.4 * t + i, 0)
            N_.rotation_euler = (0, .9 + .25 * math.sin(8 * t + 2 * i), 0)
        for E, k, p in BU:
            e = (.55 * t + p) % 1
            x = (-2.55, -.95, .60)[k] + .85 * .46
            E.location = (x + .02 * math.sin(9 * e), 6.86, lerp(-.75, 1.15, e))
            s = .7 + .4 * math.sin(5 * t + 9 * p)
            E.scale = (s, s, s * 1.25)
        sh = ease(seg(u, .1, .95))
        LI.data.energy = 60 * (1 - .5 * sh) * (1 + .12 * math.sin(12 * t))
        BZ.put((2.85, 6.55, .62), t, 1 - .30 * sh, (-.8, .3), 1.0, lt - 1.8, .6, .1, .30 + .15 * sh, 0, ((.42, -.3, .45), (-.42, -.3, .45)), 1 - .10 * sh, 0, mood=-.1)
        z.location = (-1.75, 6.95, 1.27)
        c, s_ = math.cos(3.2 * t), math.sin(3.2 * t)
        zi(T, t, z, (.80 + .10 * c, -.30, 1.02 + .12 * s_, -.2, .1), (.42, -.40, .98 - .10 * s_, -.2, .1), 1, yaw=.35 + .05 * s_, pitch=.10, lean=.05 + .03 * s_, brows=1.0, blink=lt - 2.3)
        dolly(ease(u), (.65, .55, 1.65), (-.25, .85, 1.35), (.05, 6, 1.32), (.35, 6, 1.08), lerp(23, 22, u), (.05, -.05))
        return {}
    return anim


def s_slippers(S, T):
    """Burghi looks for it with a lantern in the empty hole: behind a stone, under his own helmet; he finds a pair of big felt slippers, warm, smoking a little; a trail of small foot prints that glow leads to a matchbox bed with two eyes in the blanket."""
    P.air("pit52", 1.35)
    dunes(-.02, 163, (1.2, 24), (-14, 14), .05, SCORCH())
    X, V_ = np.meshgrid(np.linspace(-11, 11, 90), np.linspace(0, 1, 24))
    K.mesh("wal", np.stack([X, 12.0 + .3 * np.sin(1.7 * X + 4 * V_), -.2 + 6 * V_], -1).reshape(-1, 3), OK.grid(90, 24), SCORCH(), None)
    r = random.Random(5)
    FL = Flames([(r.uniform(-7, 7), r.uniform(9, 11.6), -.03, r.uniform(.16, .34)) for _ in range(34)], 91)
    for i in range(7):
        ball(K.pbr("f_rck", (.20, .105, .045), .95, bump=1.2, bscale=5), None, (r.uniform(-4, 4), r.uniform(7.4, 9.5), .10), (r.uniform(.2, .5), .3, r.uniform(.15, .4)))
    b = burghi()
    LA = K.empty("lan", (0, 0, 0))
    cyl(BRAS(), LA, (0, 0, -.30), .11, .05, n=40, bevel=.01)
    cyl(glow("f_yw", (1, .62, .20), 1.4), LA, (0, 0, -.17), .055, .15, n=30)
    cyl(GLASS(), LA, (0, 0, -.18), .095, .22, n=40)
    cyl(BRAS(), LA, (0, 0, -.05), .10, .04, n=40, bevel=.01)
    K.tube("lan", [(-.09, 0, -.05), (0, 0, .06), (.09, 0, -.05)], .010, BRAS(), LA)
    LI = K.light("POINT", (0, 0, 0), 60, (1, .66, .28), .1)
    fe = K.pbr("f_flt3", (.42, .20, .055), 1., bump=1.3, bscale=30)
    SL = []
    for i in range(2):
        E = K.empty("slp", (.32 + .34 * i, 5.55 - .10 * i, .02))
        E.rotation_euler = (0, 0, .25 - .3 * i)
        ball(fe, E, (0, 0, .055), (.13, .24, .055))
        ball(fe, E, (0, -.11, .105), (.128, .14, .085))
        ball(S0.TOM(), E, (0, -.17, .20), .045)
        SL.append(E)
    sm = K.pbr("f_stm", (.62, .54, .38), 1., bump=.5, bscale=3, sss=.2)
    SM = [(ball(sm, None, (0, 0, -30), .1), i / 10, (i * .618) % 1) for i in range(10)]
    ft = K.pbr("f_emb2", (.30, .06, .01), 1., emit=(1, .30, .03), es=.8)
    FT = [ball(ft, None, (0, 0, -30), .1) for _ in range(9)]
    MB = K.empty("mbx", (2.45, 6.3, .02))
    hb(K.pbr("f_mbx", (.44, .27, .09), .9), MB, (0, 0, .10), (.52, .34, .10), bevel=.01)
    hb(PETR(), MB, (0, -.345, .10), (.50, .006, .06), bevel=0)
    hb(IVOR(), MB, (0, .02, .22), (.44, .28, .06), bevel=.05)
    BK = ball(S0.TOM(), MB, (0, -.02, .30), (.42, .28, .16))
    BZ = Blaze(.46, cap=True)
    keylight(1.0, (0, 1.9, 1.8))

    def anim(t, lt, u):
        FL.put(t)
        w1 = ease(seg(u, .02, .26))
        w2 = ease(seg(u, .56, .74))
        x = lerp(-2.4, -.62, w1) + .95 * w2
        lo = ease(seg(u, .30, .38)) * (1 - ease(seg(u, .52, .58)))
        bu(T, t, lt, b, x, 5.75, .45, z=.02 + .03 * abs(math.sin(9 * t)) * (0 < w1 < 1 or 0 < w2 < 1), look=(.6, -.5 * (w1 >= 1)) if u > .14 else (-.7, 0), wide=1.35 + .3 * lo, brow=1.0, tilt=.10 * lo + .03 * math.sin(3 * t), nod=.12 * lo, arms=(2.15 - .15 * lo, 1.7 + .6 * lo), blink=lt - 2.6)
        hd = Vector((x + .53, 5.38, 1.20 - .12 * lo))
        LA.location, LA.rotation_euler = hd, (0, .18 * math.sin(3.4 * t), 0)
        LI.location = hd + Vector((0, -.25, -.15))
        LI.data.energy = 60 * (1 + .05 * math.sin(13 * t))
        for o, p, c in SM:
            e = (.5 * t + p) % 1
            o.location = (.34 + .32 * (c > .5) + .05 * math.sin(6 * e), 5.45, .22 + .7 * e)
            o.scale = (.015 + .05 * math.sin(PI * e),) * 3
        for i, o in enumerate(FT):
            e = seg(u, .46 + .025 * i, .49 + .025 * i)
            o.location = (.85 + .155 * i, 5.55 + .085 * i + .06 * (i % 2), .035)
            o.scale = (.055 * e + .0005, .035 * e + .0005, .010)
        pk = ease(seg(u, .72, .82))
        BZ.put((2.45, 6.28, .20), t, .35 + .65 * pk, (-.8, -.1), 1.1 * pk + .1, lt - 6.0, .6, 0, .45, 0, None, 1, 0, mood=.2)
        BK.scale = (.44, .30, .16 + .02 * math.sin(2 * t))
        dolly(ease(u), (-.75, .45, 1.15), (.65, .85, 1.25), (-.55, 6, .95), (.75, 6, .72), lerp(24, 25, u), (-.05, .05))
        return {}
    return anim


def s_chart(S, T):
    """A door frame with pencil marks: three marks in fifty years; the flame stands straight as a soldier against it in a towel; Ziad lays a book on its head: the mark is far below the last one; and it shrinks a little further while he looks away."""
    P.air("film52", 1.55)
    hb(K.pbr("f_pl2", (.13, .27, .19), .9, bump=.4, bscale=20), None, (0, 8.0, 2.4), (9, .08, 2.8), bevel=0)
    hb(O.WOOD(0), None, (0, 7.90, .15), (9, .04, .17), bevel=.01)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 3.6, .05), bevel=0)
    hb(IVOR(), None, (.62, 7.86, 1.75), (.40, .05, 1.76), bevel=.02)
    for i in range(33):
        z_ = .10 + .10 * i
        L_ = .20 if i % 5 == 0 else .11
        hb(INK(), None, (1.0 - L_, 7.80, z_), (L_, .004, .006 if i % 5 else .010), bevel=0)
    MK = []
    for z_, c in ((3.05, S0.TOM()), (2.10, MUST()), (1.28, OLIV())):
        E = K.empty("mrk", (0, 0, 0))
        hb(c, E, (.40, 7.78, z_), (.46, .012, .020), bevel=.004)
        K.mesh("arw", [(-.02, 7.77, z_), (-.20, 7.77, z_ + .09), (-.20, 7.77, z_ - .09)], [(0, 1, 2)], c, E, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .02
        MK.append(E)
    BZ = Blaze(1.0)
    BKs = K.empty("bok", (0, 0, 0))
    hb(S0.TOM(), BKs, (0, 0, 0), (.42, .26, .045), bevel=.012)
    hb(IVOR(), BKs, (0, -.02, 0), (.40, .255, .034), bevel=0)
    z = B0.ziad()
    LI = K.light("POINT", (.6, 6.0, 1.0), 60, (1, .5, .15), .3)
    TW = K.tube("twl", [(-.34, 0, 0), (-.25, -.24, -.02), (0, -.36, -.03), (.25, -.24, -.02), (.34, 0, 0)], .12, IVOR(), None)
    keylight(1.45, (0, 1.9, 1.8))

    def anim(t, lt, u):
        LI.data.energy = 60 * (1 + .12 * math.sin(12 * t))
        k = lerp(lerp(2.55, 1.75, ease(seg(u, .06, .20))), 1.05, ease(seg(u, .34, .50)))
        k *= 1 - .10 * ease(seg(u, .84, .94))
        up = 1 + .02 * math.sin(6 * t)
        BZ.put((.62, 7.15, .02), t, k * up, (-.4, .5) if u < .82 else (0, -.1), 1.1, lt - 2.0, .5, .1, .28, 0, ((.36, -.16, .22), (-.36, -.16, .22)), .92, 0, mood=.1 if u < .82 else .7)
        for i, E in enumerate(MK):
            e = seg(u, (.02, .22, .62)[i], (.05, .25, .65)[i])
            E.location = (0, 0, 0) if e > 0 else (0, 0, -30)
            E.scale = (max(.001, e), 1, 1)
        h = .02 + 1.17 * k * up
        dn = ease(seg(u, .50, .60))
        BKs.location = (.42, 7.05, h + .05 + .9 * (1 - dn)) if u > .44 else (.42, 7.05, 4.6)
        BKs.rotation_euler = (0, .04 * math.sin(4 * t), 0)
        z.location = (-.62, 6.15, .02)
        rc = ease(seg(u, .44, .54)) * (1 - ease(seg(u, .72, .82)))
        bk = Vector(BKs.location) - Vector(z.location) + Vector((-.40, -.18, -.02))
        h1 = Vector((.30, -.19, .98)).lerp(Vector((bk.x, min(.55, bk.y), min(1.95, bk.z))), rc)
        zi(T, t, z, (h1.x, h1.y, h1.z, .3, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.5 * (u < .78) - .3 * (u >= .80), pitch=-.12 * (1 - dn), brows=1.0 + .2 * dn, blink=lt - 2.4)
        TW.location = (.62, 7.10, .02 + .17 * k)
        TW.scale = (k * .92, k * .92, k * .8)
        dolly(ease(u), (-.75, .35, 1.55), (.35, .95, 1.25), (.10, 6.4, 1.65), (.25, 6.6, 1.10), lerp(23, 26, u), (-.05, .05))
        return {}
    return anim


def s_beacon(S, T):
    """Years ago: the flame stands over the hole as high as a tower, head up, a crown of light; dozing camels wear sun glasses at midnight; people read newspapers in front of their yurts, a cock on a roof does not know what time it is."""
    P.air("nite52", 2.0)
    stars(120, 164, (24, 44))
    PT = Pit((.35, 11.5), 2.6, 1.4, None, 26, lit=900, seed=5)
    FL = Flames(PT.spots(120, 12, .4, (.9, 2.0)), 92)
    BZ = Blaze(4.3, bags=False)
    K.light("POINT", (.35, 8.4, 3.2), 1500, (1, .60, .24), 1.2)
    yurt((-3.6, 8.3, .0), .95, 0)
    yurt((3.95, 8.6, .0), .95, 1)
    CM = [Camel() for _ in range(2)]
    SG = []
    for i in range(2):
        E = K.empty("sgl", (0, 0, 0))
        for q in (-1, 1):
            ball(K.pbr("f_sgl", (.035, .030, .015), .06, coat=1.), E, (q * .095, 0, 0), (.085, .022, .070))
        K.tube("sgl", [(-.19, .02, .02), (0, -.012, .03), (.19, .02, .02)], .012, BRAS(), E)
        SG.append(E)
    f = folk("clerk2", (-2.15, 6.3, .02), 0, .86)
    hb(O.WOOD(1), None, (-2.15, 6.42, .16), (.28, .22, .16), bevel=.03)
    NP = K.mesh("nws", np.zeros((60, 3)), OK.grid(10, 6), K.pbr("f_nws", (.66, .60, .44), .9), None)
    X1, V1 = np.meshgrid(np.linspace(-1, 1, 10), np.linspace(-1, 1, 6))
    CK = K.empty("cok", (-3.55, 8.2, 1.42))
    ball(IVOR(), CK, (0, 0, .16), (.20, .13, .15))
    ball(IVOR(), CK, (.14, 0, .34), (.09, .085, .12))
    K.prim("cone", "cok", MUST(), CK, loc=(.25, 0, .36), rot=(0, PI / 2, 0), radius1=.035, radius2=.002, depth=.10, vertices=20)
    for i in range(3):
        ball(S0.TOM(), CK, (.08 + .06 * i, 0, .47 - .01 * i), (.04, .025, .05))
        K.tube("cok", [(-.14, 0, .18), (-.28, .02 * i, .34 - .06 * i), (-.38, .03 * i, .24 - .08 * i)], .030, (OLIV(), PETR(), S0.TOM())[i], CK)
    ce = Eyes(CK, (.17, -.075, .37), .32, .06)
    keylight(1.0, (0, 1.9, 1.8))

    def anim(t, lt, u):
        PT.light(t)
        FL.put(t)
        th = math.sin(2.2 * t)
        BZ.put((.35, 11.2, -.9), t, 1 + .05 * u, (.4 * math.sin(.9 * t), -.2), 1.0, lt - 2.2, .4, .15 + .25 * max(0, math.sin(5 * t)) * (u > .4), 0, 0, ((.62, -.2, .85 + .05 * th), (-.62, -.2, .85 - .05 * th)), 1.05, .02 * th, mood=1.)
        for i, (C1, E) in enumerate(zip(CM, SG)):
            x, y, ro, s = ((1.35, 5.5, PI, 1.0), (2.75, 6.8, PI, 1.0))[i]
            C1.put(t + 2 * i, (x, y, .02), ro, s, None, .05 * math.sin(1.4 * t + i), (0, 0), 9, .4, .6, 0)
            h = C1.E.matrix_basis @ (Vector(C1.H.location) + Vector((.14, 0, .10)))
            E.location = (h.x, h.y - .16, h.z)
            E.rotation_euler = (0, .04 * math.sin(2 * t + i), .25)
        f.R.location, f.R.rotation_euler = (-2.15, 6.15, .16), (0, 0, .15)
        f.pose(t, look=(.2 * math.sin(3 * t), -.5), wide=.9, brow=.4, nod=.10, blink=lt - 1.7, a=(.34, -.42, .76), b=(-.34, -.42, .76))
        A.put(NP, np.stack([-2.10 + .36 * X1, 5.68 + .06 * np.abs(X1), .82 + .20 * V1 + .01 * np.sin(6 * t + 3 * X1)], -1).reshape(-1, 3))
        cr = seg(u, .55, .75)
        CK.rotation_euler = (0, -.45 * math.sin(PI * cr), .3)
        ce.put((.8 * math.sin(3 * t), 0), 1.3, lt - 1.2, .3)
        dolly(ease(u), (-.95, .55, 1.05), (.55, -.45, 1.45), (-.35, 6, 1.65), (.05, 6, 1.95), lerp(25, 21, u), (-.06, .06))
        return {}
    return anim


def s_near(S, T):
    """Burghi on a dune far off looks through binoculars: a spark; he comes closer, closer: his face fills the picture from the side; between his two claws stands a flame as small as a chick; it says good evening with its cap; Ziad kneels behind with a magnifier."""
    P.air("nite52", 1.75)
    stars(170, 165, (24, 44))
    dunes(-.02, 166, (1.0, 14.5), (-14, 14), .05, SCORCH())
    dunes(-.4, 167, (13, 32), (-18, 18), .30, SANDN())
    r = random.Random(9)
    for i in range(24):
        a = 2 * PI * i / 24
        ball(STONE9(), None, (.35 + .52 * math.cos(a), 5.3 + .36 * math.sin(a), .03), (.085, .07, .055 + .02 * r.random()), (0, 0, a))
    ball(SCORCH(), None, (.35, 5.3, -.02), (.48, .33, .05))
    BZ = Blaze(.40, cap=True)
    LI = K.light("POINT", (.35, 5.0, .55), 13, (1, .5, .15), .1)
    b, z = burghi(), B0.ziad()
    BN = K.empty("bin", (0, 0, 0))
    for q in (-1, 1):
        cyl(INK(), BN, (q * .10, 0, 0), .085, .26, (PI / 2, 0, 0), n=40, bevel=.012)
        cyl(K.pbr("f_len", (.10, .30, .24), .05, coat=1.), BN, (q * .10, -.135, 0), .070, .01, (PI / 2, 0, 0), n=40)
    hb(INK(), BN, (0, 0, .02), (.05, .06, .03), bevel=.01)
    LN = K.empty("mag", (0, 0, 0))
    ring(BRAS(), LN, (0, 0, .26), .17, .020, (PI / 2, 0, 0))
    cyl(GLASS(), LN, (0, 0, .26), .16, .012, (PI / 2, 0, 0), n=50)
    cyl(O.WOOD(0), LN, (0, 0, -.02), .024, .22, n=20)
    keylight(1.2, (0, 1.9, 1.7))

    def anim(t, lt, u):
        LI.data.energy = 13 * (1 + .15 * math.sin(10 * t))
        w = ease(seg(u, .20, .56))
        bx, by = lerp(-5.2, -.92, w), lerp(17.5, 5.55, w)
        bz = lerp(1.05, .02, seg(w, 0, .6)) + .06 * abs(math.sin(12 * lt)) * (0 < w < 1)
        cl = ease(seg(u, .60, .72))
        bu(T, t, lt, b, bx, by, lerp(.25, .75, w), z=bz, look=(.5, -.2) if w < 1 else (.7, -.8), wide=1.3 + .5 * cl, brow=1.0, tilt=.18 * cl, nod=.16 * cl, arms=(2.35 if w < .15 else 2.0, 2.35 if w < .15 else 1.8), blink=lt - 4.2)
        BN.location = b.matrix_basis @ Vector((0, -.46, 1.12)) if w < .15 else (0, 0, -30)
        BN.rotation_euler = (0, 0, .25)
        gr = ease(seg(u, .76, .84))
        BZ.put((.35, 5.30, .02), t, 1, (-.6 if u < .84 else .5, .5), 1.0, lt - 2.6, .5, .15 * (u > .8), .32, 0, ((.40, -.3, .5), (-.40, -.3, .5 + .35 * gr + .08 * gr * math.sin(9 * t))), 1, .10 * gr, mood=.7)
        k = ease(seg(u, .40, .60))
        z.location = (lerp(3.4, 1.42, k), 6.0, .02 - .32 * ease(seg(u, .56, .68)))
        h2 = Vector((-.50, -.40, .84))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (h2.x, h2.y, h2.z, -.4, .15), 1, yaw=-.5, pitch=.28, lean=.16 * k, brows=1.0, blink=lt - 3.3)
        LN.location, LN.rotation_euler = Vector(z.location) + h2 + Vector((-.02, -.05, .0)), (-.2, -.75, 0)
        dolly(ease(u), (-.55, .75, .85), (.35, 2.15, .95), (-.65, 8, 1.05), (.12, 5.5, .62), lerp(24, 26, u), (-.05, .05))
        return {}
    return anim


def s_doctor(S, T):
    """The flame lies on a sofa; Burghi in a doctor's coat pocket and mirror on the forehead holds the thermometer under its arm: the red line climbs, climbs, the glass bends, bang: confetti of glass drops; he writes something down and gives it a lump of coal on a spoon: say ah."""
    P.air("film52", 1.55)
    hb(TILE(), None, (0, 8.4, 1.0), (9, .08, 1.02), bevel=0)
    hb(K.pbr("f_pla", (.46, .33, .145), .9, bump=.4, bscale=20), None, (0, 8.4, 3.6), (9, .08, 1.6), bevel=0)
    hb(MUST(), None, (0, 8.32, 2.04), (9, .03, .035), bevel=.01)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 4, .05), bevel=0)
    SO = K.empty("sof", (.95, 6.4, 0))
    so = K.pbr("f_arm", (.050, .24, .17), .8, bump=.5, bscale=30)
    hb(so, SO, (0, 0, .30), (1.25, .50, .16), bevel=.08)
    hb(so, SO, (0, .46, .75), (1.25, .13, .45), bevel=.09)
    for q in (-1, 1):
        hb(so, SO, (q * 1.28, 0, .50), (.14, .52, .32), bevel=.10)
        for w in (-1, 1):
            cyl(O.WOOD(0), SO, (q * 1.1, w * .36, .07), .04, .14, n=14)
    ball(MUST(), SO, (.85, .10, .62), (.30, .16, .24))
    BZ = Blaze(.92)
    b = burghi()
    MR = K.empty("mir", (0, 0, 0))
    cyl(STEEL(), MR, (0, 0, 0), .12, .02, (PI / 2, 0, 0), n=50, bevel=.005)
    TH = K.empty("thm", (0, 0, 0))
    GT = K.tube("thm", [(0, 0, .05 * i) for i in range(12)], .045, GLASS(.30), TH)
    RT = K.tube("thm", [(0, 0, .05 * i) for i in range(12)], .020, S0.TOM(), TH)
    BU_ = ball(S0.TOM(), TH, (0, 0, -.02), .062)
    SH = [(ball(GLASS(.45), None, (0, 0, -30), .03), i * 2.4, (i * .618) % 1) for i in range(26)]
    SPN = K.empty("spn", (0, 0, 0))
    cyl(STEEL(), SPN, (-.17, 0, 0), .016, .34, (0, PI / 2, 0), n=12)
    ball(STEEL(), SPN, (.05, 0, 0), (.085, .06, .022))
    CL = ball(K.pbr("f_col", (.020, .017, .013), .35, bump=1.4, bscale=9, coat=.5), SPN, (.05, 0, .05), (.07, .06, .055))
    LI = K.light("POINT", (.9, 5.4, 1.2), 60, (1, .5, .15), .3)
    ST = K.tube("sth", [(0, 0, 0)] * 7, .018, INK(), None)
    ball_ = cyl(STEEL(), None, (0, 0, 0), .06, .02, (PI / 2, 0, 0), n=40)
    keylight(1.45, (0, 1.9, 1.8))

    def anim(t, lt, u):
        LI.data.energy = 60 * (1 + .12 * math.sin(10 * t))
        hot = seg(u, .12, .46)
        bang = seg(u, .47, .74)
        eat = ease(seg(u, .72, .84))
        BZ.put((.80, 6.0, .42), t, 1, (-.6, .1), 1 + .5 * (0 < bang < .5), lt - 1.4, .7 - .3 * eat, .75 * eat * (1 - seg(u, .90, .94)), .42 - .3 * (0 < bang < .5), 0, ((.48, -.22, .38), (-.40, -.24, .30 + .04 * math.sin(2 * t))), 1.05, .10, mood=-.3 + 1.0 * seg(u, .92, .96))
        bu(T, t, lt, b, -1.02 + .12 * eat, 5.55, .65, z=.02, look=(.6, -.3) if u < .8 else (.6, 0), wide=1.3 + .4 * (0 < bang < .6), brow=1.0, tilt=.05 * math.sin(2.6 * t) - .12 * (0 < bang < .4), arms=(2.05, 1.7), blink=lt - 2.7)
        M_ = b.matrix_basis
        MR.location, MR.rotation_euler = M_ @ Vector((0, -.38, 1.44)), (.2, 0, .65)
        th = Vector((.36, 5.42, .74))
        TH.location = th if u < .47 else (0, 0, -30)
        TH.rotation_euler = (0, -.45, 0)
        bd = .22 * hot ** 2
        P0 = [(bd * (.05 * i / .55) ** 2 * math.sin(14 * t) * 1.2, 0, .05 * i * (1 + .25 * hot)) for i in range(12)]
        A.pts(GT, P0)
        fi = .15 + .95 * hot
        A.pts(RT, [tuple(Vector(P0[0]).lerp(Vector(P0[-1]), i / 11 * min(1, fi))) for i in range(12)])
        BU_.scale = (.062 + .035 * hot,) * 3
        for o, a, p in SH:
            e = bang
            o.location = (.18 + (.25 + 1.1 * p) * math.cos(a) * e, 5.35 - .4 * e * p, max(.03, 1.05 + 1.5 * (.4 + p) * e - 3.0 * e * e)) if 0 < e < 1 else (0, 0, -30)
            o.scale = (.03, .012, .02)
            o.rotation_euler = (9 * e, 7 * e, a)
        mt = Vector((.72, 5.45, .66))
        s0 = M_ @ Vector((.55, -.30, .75))
        SPN.location = s0.lerp(mt, eat) if u > .62 else (0, 0, -30)
        CL.scale = (.07, .06, .055) if u < .88 else (.001,) * 3
        ear, ch = M_ @ Vector((.10, -.34, .98)), Vector((.78, 5.54, .52))
        use = 1 - ease(seg(u, .60, .68))
        en = (M_ @ Vector((.12, -.42, .60))).lerp(ch, use)
        A.pts(ST, [ear.lerp(en, i / 6) + Vector((0, -.06 * math.sin(PI * i / 6), -.28 * math.sin(PI * i / 6))) for i in range(7)])
        ball_.location = en
        dolly(ease(u), (.65, .55, 1.35), (-.35, 1.05, 1.25), (.05, 6, 1.02), (.10, 6, .98), lerp(24, 26, u), (.05, -.05))
        return {}
    return anim


def s_sheep(S, T):
    """The flame in bed at three in the morning with eyes like saucers, coffee cups to the ceiling; sheep of smoke jump over the bed end one after another; the fifth stops half way in the air, yawns, falls asleep on the flame's belly."""
    P.air("film52", 1.25)
    hb(K.pbr("f_pl4", (.040, .135, .115), .9, bump=.4, bscale=20), None, (0, 8.6, 2.4), (9, .08, 2.8), bevel=0)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 4.5, .05), bevel=0)
    hb(K.pbr("f_nwi", (.020, .055, .060), .3, emit=(.05, .12, .12), es=.6), None, (-2.0, 8.50, 2.55), (.62, .02, .72), bevel=0)
    ball(glow("f_mon", (1, .88, .58), 1.2), None, (-1.8, 8.47, 2.8), (.17, .01, .17))
    for q in (-1, 0, 1):
        hb(O.WOOD(1), None, (-2.0 + .64 * q, 8.46, 2.55), (.04, .04, .78), bevel=.01)
        hb(O.WOOD(1), None, (-2.0, 8.46, 2.55 + .74 * q), (.66, .04, .04), bevel=.01)
    BD = K.empty("bed", (.55, 6.5, 0))
    hb(O.WOOD(1), BD, (0, 0, .28), (1.55, .68, .12), bevel=.03)
    hb(O.WOOD(1), BD, (1.55, 0, .75), (.07, .72, .75), bevel=.05)
    hb(O.WOOD(1), BD, (-1.55, 0, .48), (.07, .72, .48), bevel=.05)
    hb(IVOR(), BD, (0, 0, .48), (1.46, .64, .12), bevel=.09)
    hb(IVOR(), BD, (1.12, 0, .80), (.22, .50, .30), bevel=.12)
    n, m = 40, 24
    X, V_ = np.meshgrid(np.linspace(-1.42, .72, n), np.linspace(-1, 1, m))
    BLK = K.mesh("blk", np.zeros((n * m, 3)), OK.grid(n, m), K.pbr("f_bk5", (.42, .10, .035), .95, bump=.9, bscale=30), None)
    BLK.modifiers.new("s", "SOLIDIFY").thickness = .03
    BZ = Blaze(1.12, cap=True)
    LI = K.light("POINT", (1.0, 5.4, 1.6), 50, (1, .5, .15), .3)
    r = random.Random(3)
    x0 = 3.0
    for i in range(16):
        E = K.empty("cup", (x0 + .05 * math.sin(2.3 * i), 6.4 + .03 * math.cos(3 * i), .02 + .155 * i))
        E.rotation_euler = (0, .05 * math.sin(1.7 * i), i)
        V.lathe("cup", [(0, 0), (.09, 0), (.12, .07), (.125, .16), (.115, .16), (.10, .07), (0, .03)], (IVOR(), MUST(), S0.TOM(), OLIV())[r.randrange(4)], E, n=36)
    hb(O.WOOD(1), None, (x0, 6.4, .0), (.3, .3, .02), bevel=.01)
    sm = K.pbr("f_shp", (.42, .345, .22), 1., bump=.9, bscale=8, sss=.2)
    dk = K.pbr("f_shd", (.10, .070, .040), .9)
    SP = []
    for i in range(5):
        E = K.empty("shp", (0, 0, 0))
        for j in range(9):
            a = 2 * PI * j / 8
            ball(sm, E, (.20 * math.cos(a) * (j < 8), .06 * math.sin(2 * a), .32 + .11 * math.sin(a) * (j < 8)), .145 if j < 8 else .20)
        H = K.empty("shh", (.30, -.02, .40), E)
        ball(dk, H, (.03, 0, 0), (.095, .085, .11))
        ball(sm, H, (0, 0, .10), .075)
        for q in (-1, 1):
            ball(dk, H, (-.02, q * .10, .03), (.03, .06, .025))
        ey = Eyes(H, (.05, -.075, .04), .42, .065)
        L4 = [cyl(dk, E, (x, y, .10), .026, .20, n=10) for x in (-.13, .13) for y in (-.07, .07)]
        SP.append((E, H, ey, L4))
    keylight(1.2, (0, 1.9, 1.8))

    def anim(t, lt, u):
        LI.data.energy = 50 * (1 + .12 * math.sin(10 * t))
        sl = ease(seg(u, .84, .94))
        br = .03 * math.sin(1.8 * t)
        nx = seg(u, .02, .70) * 4
        fx = lerp(-.9, .9, nx % 1)
        BZ.put((1.10, 6.45, .52), t, 1, (-.7 + .3 * fx, .3 + .3 * math.sin(PI * (nx % 1))), 1.5 - .6 * sl, 9, .6, .05, .05 + .9 * sl, 0, ((.40, -.40, .30), (-.44, -.42, .34 + .10 * abs(math.sin(PI * nx)) * (u < .7))), 1.08, .10, mood=-.4 + .8 * sl)
        A.put(BLK, np.stack([.55 + X, 6.5 + .72 * V_, .60 + (.22 + .05 * np.sin(3 * X) + br) * np.sqrt(np.clip(1 - V_ ** 2 * .9, 0, 1)) - .28 * np.clip(np.abs(V_) - .86, 0, 1) / .14], -1).reshape(-1, 3))
        for i, (E, H, ey, L4) in enumerate(SP):
            q = seg(u, -.06 + .17 * i, .24 + .17 * i)
            if i < 4:
                x = lerp(-4.2, 3.0, q)
                z_ = 1.75 * math.sin(PI * seg(q, .22, .72)) + .10 * abs(math.sin(24 * q))
                y = 5.6
                E.location = (x, y, .02 + z_) if 0 < q < 1 else (0, 0, -30)
                E.rotation_euler = (0, -.5 * math.cos(PI * seg(q, .22, .72)) * (.22 < q < .72), 0)
                ey.put((.4, 0), 1.0, 9, .2)
            else:
                q = seg(u, .60, .74)
                fa = ease(seg(u, .84, .92))
                a = Vector((-3.6, 5.8, .02)).lerp(Vector((-.05, 6.2, 1.75)), ease(q))
                E.location = a.lerp(Vector((-.05, 6.35, .74)), fa ** 1.5) + Vector((0, 0, .04 * math.sin(4 * t) * (q >= 1) * (1 - fa)))
                E.rotation_euler = (0, .15 * fa, 0)
                sl2 = ease(seg(u, .78, .84))
                H.rotation_euler = (0, .5 * sl2, 0)
                ey.put((0, 0), 1.0 - .7 * sl2, 9 if u < .80 else .05, .1)
            E.scale = (1.0, 1.0, 1.0)
            for j, o in enumerate(L4):
                o.rotation_euler = (0, .6 * math.sin(20 * u * 3 + j * 1.6), 0)
        dolly(ease(u), (-.75, .35, 1.45), (.45, .65, 1.55), (-.05, 6, 1.32), (.45, 6, 1.25), lerp(22, 23, u), (-.05, .05))
        return {}
    return anim


def s_song(S, T):
    """Burghi on a dune with a small lute: he sings with the mouth as wide as a gate; notes like wet bread fall into the sand; the camel ties a knot in its ears with the lips; the engine puts bells on its lamps; the small flame pulls the cap over its face."""
    P.air("nite52", 1.9)
    stars(170, 168, (24, 44))
    dunes(-.02, 169, (1.0, 26), (-18, 18), .10, SCORCH())
    ball(glow("f_mon", (1, .88, .58), 1.2), None, (6.2, 26, 7.6), 1.05)
    b = burghi()
    LU = K.empty("lut", (0, 0, 0))
    ball(O.WOOD(2), LU, (0, .02, 0), (.24, .12, .20))
    cyl(O.WOOD(1), LU, (0, -.06, 0), .20, .03, (PI / 2, 0, 0), n=60, bevel=.008)
    cyl(INK(), LU, (.02, -.078, 0), .06, .01, (PI / 2, 0, 0), n=40)
    K.tube("lut", [(.18, -.04, 0), (.42, -.04, 0), (.66, -.04, 0)], .030, O.WOOD(0), LU)
    K.tube("lut", [(.64, -.04, 0), (.72, -.02, .05), (.74, .02, .14)], .028, O.WOOD(0), LU)
    for i in range(4):
        cyl(BRAS(), LU, (.24, -.090, -.018 + .012 * i), .0025, .84, (0, PI / 2, 0), n=6)
    NT = []
    for i in range(9):
        E = K.empty("not", (0, 0, 0))
        c = (MUST(), COPP(), OLIV())[i % 3]
        ball(c, E, (-.05, 0, 0), (.075, .035, .055), (0, -.3, 0))
        cyl(c, E, (.015, 0, .15), .014, .30, n=10)
        if i % 2:
            ball(c, E, (.16, 0, .02), (.075, .035, .055), (0, -.3, 0))
            cyl(c, E, (.225, 0, .17), .014, .30, n=10)
            hb(c, E, (.12, 0, .31), (.115, .012, .025), (0, -.09, 0), bevel=.004)
        else:
            K.tube("not", [(.015, 0, .30), (.08, 0, .24), (.10, 0, .16)], .016, c, E, [1.3, 1, .4])
        NT.append(E)
    C1 = Camel()
    EM = [ball(S0.TOM(), None, (0, 0, 0), (.10, .10, .11)) for _ in range(2)]
    EB = K.tube("ebd", [(0, 0, 0)] * 5, .018, IRON(), None)
    BZ = Blaze(.62, cap=True)
    LI = K.light("POINT", (.8, 5.2, .8), 26, (1, .5, .15), .2)
    keylight(1.3, (0, 1.9, 1.8))

    def anim(t, lt, u):
        LI.data.energy = 26 * (1 + .12 * math.sin(10 * t))
        sg = .5 + .5 * math.sin(3.4 * t)
        bu(T, t, lt, b, -1.15, 5.6, .15, z=.02 + .05 * sg, look=(0, .8), wide=.75, brow=1.3, tilt=.16 * math.sin(1.7 * t), nod=-.14 - .05 * sg, arms=(1.95 + .22 * math.sin(14 * t), 2.05), blink=9)
        LU.location = b.matrix_basis @ Vector((-.02, -.42, .62))
        LU.rotation_euler = (0, -.35 + .05 * math.sin(3.4 * t), .15)
        for i, E in enumerate(NT):
            e = (.42 * t + i / 9) % 1
            x = -.85 + 2.6 * e
            z_ = 1.35 + 2.2 * e - 3.6 * e * e
            E.location = (x, 5.0 - .3 * math.sin(3 * i), max(.10, z_))
            E.rotation_euler = (0, .5 * math.sin(4 * e + i) + (1.4 if z_ < .10 else 0), 0)
            s = (.5 + .8 * seg(e, 0, .2)) * (1 - seg(e, .92, 1))
            E.scale = (s, s, s * (1 - .6 * (z_ < .10)))
        k = ease(seg(u, .20, .36))
        C1.put(t, (3.05, 6.2, .02), PI, 1.1, None, .14 * math.sin(5 * t) * (1 - k) - .1, (-.2, -.2), .05 if u > .4 else 9, 0, 1.1, -.6)
        h = C1.E.matrix_basis @ (Vector(C1.H.location) + Vector((-.02, 0, .17)))
        for q, o in zip((-1, 1), EM):
            o.location = h + Vector((0, q * .15, .02 + 1.8 * (1 - k)))
        A.pts(EB, [h + Vector((0, .15 * math.cos(PI * i / 4), .08 + .16 * math.sin(PI * i / 4) + 1.8 * (1 - k))) for i in range(5)])
        cv = ease(seg(u, .50, .66))
        sh = .05 * math.sin(26 * t) * (.35 < u < .55)
        BZ.put((.85 + sh, 5.75, .02), t, 1, (-.5 * (1 - cv), .3), 1.1, 9, .9, 0, .25 + .7 * cv, 0, ((.36 - .06 * cv, -.30, .5 + .42 * cv), (-.36 + .06 * cv, -.30, .5 + .42 * cv)), 1, 0, mood=-.5)
        dolly(ease(u), (.75, .45, 1.15), (-.25, .85, 1.35), (.35, 6, 1.12), (.20, 6, 1.08), lerp(24, 24, u), (.05, -.05))
        return {}
    return anim


def s_hush(S, T):
    """Ziad with a finger on the lips; at his feet between the stones small windows light up one after another: the sausages in night caps bang on pots; a tiny slipper flies and hits Burghi's helmet: ding; everybody whispers."""
    P.air("nite52", 1.7)
    stars(170, 170, (24, 44))
    dunes(-.02, 171, (1.0, 14.5), (-14, 14), .05, SCORCH())
    dunes(-.4, 172, (13, 32), (-18, 18), .30, SANDN())
    z, b = B0.ziad(), burghi()
    HM = []
    WI = []
    for i, (x, y, s) in enumerate(((-2.35, 5.0, .52), (-.90, 4.75, .46), (.45, 4.85, .50), (1.85, 4.8, .54), (2.9, 5.6, .48))):
        o = K.prim("ico_sphere", "rck", K.pbr("f_rck", (.20, .105, .045), .95, bump=1.2, bscale=5), None, loc=(x, y, .30 * s), scale=(s, s * .75, s * .85), subdivisions=5)
        HM.append((o, x, y, s))
        w = []
        for q in (-1, 1):
            w.append((hb(glow("f_yw", (1, .62, .20), 1.4), None, (x + q * .30 * s, y - .73 * s, .45 * s), (.075, .02, .075), (-.12, 0, q * .2), bevel=.012), hb(K.pbr("f_wdk", (.045, .055, .035), .2, coat=.6), None, (x + q * .30 * s, y - .725 * s, .45 * s), (.075, .02, .075), (-.12, 0, q * .2), bevel=.012)))
        WI.append(w)
    GE = [Germ(i, False) for i in range(3)]
    CP_ = []
    for i in range(3):
        o = K.tube("ncp", [(0, 0, 0)] * 5, .15, (S0.TOM(), MUST(), OLIV())[i], None, [1.05, .95, .65, .35, .12])
        CP_.append((o, ball(IVOR(), None, (0, 0, 0), .040)))
    PO_ = [(cyl(COPP(), None, (0, 0, 0), .10, .10, n=40, bevel=.01), cyl(O.WOOD(2), None, (0, 0, 0), .012, .26, n=10)) for _ in range(3)]
    SL = K.empty("slp", (0, 0, 0))
    fe = K.pbr("f_flt3", (.42, .20, .055), 1., bump=1.3, bscale=30)
    ball(fe, SL, (0, 0, 0), (.085, .16, .04))
    ball(fe, SL, (0, -.07, .035), (.083, .09, .055))
    DG = [ring(K.pbr("f_ech", (.72, .55, .20), .6, emit=(1, .7, .25), es=.35, alpha=.65), None, (0, 0, -30), .1, .010, (PI / 2, 0, 0)) for _ in range(3)]
    LS = [K.light("POINT", (x, y - .6, .35), 0, (1, .66, .28), .1) for _, x, y, _ in HM]
    keylight(1.15, (0, 1.9, 1.8))

    def anim(t, lt, u):
        for i, (w, l) in enumerate(zip(WI, LS)):
            on = u > (.30, .18, .24, .36, .42)[i]
            for a, c in w:
                a.location.z = .45 * HM[i][3] if on else -30
                c.location.z = -30 if on else .45 * HM[i][3]
            l.data.energy = 5 * on
        z.location = (.35, 6.0, .02)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.02, -.40, 1.46 + .008 * math.sin(3 * t), -.2, .1), 1, yaw=-.4 * (u < .4) + .1 * math.sin(2 * t) * (u >= .4), pitch=.06, tilt=0, lean=.03, brows=1.2, blink=lt - 2.0)
        thr = seg(u, .58, .70)
        hit = max(0, u - .70)
        rk = math.exp(-26 * hit) * (hit > 0)
        bu(T, t, lt, b, -1.35, 5.95, .35 - .3 * (hit > 0), z=.02, look=(.6, .2) if hit <= 0 else (.3, -.8), wide=1.2 + .5 * (hit > 0), brow=1.0, tilt=-.22 * rk * math.cos(50 * hit) + .02 * math.sin(3 * t), arms=(1.75, 1.75 + .4 * (hit > .06)), blink=lt - 3.0)
        for i, G_ in enumerate(GE):
            x, y = ((-1.65, 4.55), (-.20, 4.45), (1.15, 4.50))[i]
            e = ease(seg(u, .34 + .06 * i, .44 + .06 * i))
            bn = math.sin(15 * t + i) * (u < .86)
            sx = lerp(HM[(1, 1, 2)[i]][1], x, e)
            G_.put(t, (sx, y, .02), 0, .95 * e, (-.2, .6), lt - 1.1 - .4 * i, .04 * abs(bn), .6 + .2 * bn, .9, -.7)
            o, pm = CP_[i]
            top = Vector((sx, y, .02 + .95 * .47 + .04 * abs(bn)))
            if e > 0:
                P0 = [top + Vector((.10 * (j / 4) ** 2 * 2.0, 0, .085 * j - .09 * (j / 4) ** 3)) for j in range(5)]
                A.pts(o, P0)
                pm.location = P0[-1]
            else:
                A.pts(o, [(0, 0, -30 - .01 * j) for j in range(5)])
                pm.location = (0, 0, -30)
            p, s_ = PO_[i]
            p.location = (sx + .36, y - .14, .42) if e > .9 else (0, 0, -30)
            p.rotation_euler = (0, .3, 0)
            s_.location = (sx + .18, y - .20, .56 + .05 * bn) if e > .9 else (0, 0, -30)
            s_.rotation_euler = (0, .9 + .35 * bn, 0)
        a, c = Vector((-.20, 4.4, .55)), Vector((-1.12, 5.62, 1.42))
        if 0 < thr < 1:
            SL.location = a.lerp(c, thr) + Vector((0, 0, .55 * math.sin(PI * thr)))
        elif hit > 0:
            e = min(1, hit / .10)
            SL.location = c + Vector((.55 * e, -.5 * e, max(-1.36, .5 * e - 1.86 * e * e)))
        else:
            SL.location = (0, 0, -30)
        SL.rotation_euler = (12 * thr + 5 * min(.1, hit) * 10, 0, 6 * thr)
        for i, o in enumerate(DG):
            e = seg(hit, .012 * i, .012 * i + .07)
            o.location = (-1.10, 5.45, 1.46) if 0 < e < 1 else (0, 0, -30)
            o.scale = (1 + 4 * e, 1 + 4 * e, 1)
        dolly(ease(u), (.55, .35, 1.35), (-.35, .55, 1.15), (.10, 6, 1.28), (-.10, 6, .88), lerp(26, 25, u), (.05, -.05))
        return {}
    return anim
