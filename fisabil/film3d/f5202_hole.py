"""FILM 52, scene 2: the biggest stove in the world.

Lines: 0 B what is this? did a sun fall down here? | 1 Z this is a burning hole... about seventy metres wide! | 2 B as long as six buses! and how deep? | 3 Z about thirty metres... like a house of ten floors! | 4 B and why do you shout? my ear! | 5 Z it sounds like the engine of a jet! | 6 B I count the flames: one... two... three... | 7 Z don't! there are thousands! | 8 B chief... we need a second bucket!"""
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
    return [dict(t0=0, f=live(s_peek)), dict(t0=w(1) - .3, f=live(s_wide)), dict(t0=w(2) - .3, f=live(s_buses)), dict(t0=w(3) - .3, f=live(s_floors)),
            dict(t0=w(4) - .3, f=live(s_ear)), dict(t0=w(5) - .3, f=live(s_jet)), dict(t0=w(6) - .3, f=live(s_count)), dict(t0=w(7) - .3, f=live(s_thousand)),
            dict(t0=w(8) - .3, f=live(s_wakes))]


def s_peek(S, T):
    """From the bottom of the hole: fire in front of us, a wall of glowing rock; high above, on the rim, two red helmets come up, one after the other, small as beetles."""
    P.air("pit52", 1.7)
    stars(120, 22, (24, 44))
    n, m = 110, 40
    X, V_ = np.meshgrid(np.linspace(-9, 9, n), np.linspace(0, 1, m))
    top = 3.0 + .16 * np.sin(1.3 * X) + .08 * np.sin(3.1 * X)
    Y = np.where(V_ < .8, 11.5 + .9 * (V_ / .8) + .22 * np.sin(2.1 * X + 5 * V_) + .10 * np.sin(6 * X - 9 * V_) - .06 * X ** 2 * .6, 12.4 - .06 * X ** 2 * .6 + (V_ - .8) * 22)
    Z_ = np.where(V_ < .8, -.4 + (top + .4) * V_ / .8, top + .05 * np.sin(4 * X))
    K.mesh("wal", np.stack([X, Y, Z_], -1).reshape(-1, 3), OK.grid(n, m), SCORCH(), None)
    dunes(-.35, 23, (.8, 12), (-10, 10), .05, SCORCH())
    r = random.Random(5)
    PL_ = [(r.uniform(-6, 6), 3.6 + 7 * r.random() ** .8, -.38, r.uniform(.5, 1.25)) for _ in range(90)]
    PL_ = [p for p in PL_ if abs(p[0]) > .10 * p[1] or p[1] > 8]
    FL = Flames(PL_ + [(x, 11.2 - .036 * x * x, r.uniform(-.2, 1.9), r.uniform(.25, .6)) for x in np.linspace(-6, 6, 46)], 5)
    LS = [K.light("POINT", (x, 9.0, .8), 420, (1, .46, .12), .7) for x in (-4, 0, 4)]
    z, b = B0.ziad(), burghi()
    SP = Sparks(60, ((-5, 5), (5, 11)), (-.3, 4.5), 6)
    keylight(.6, (0, 1.6, 2.4))
    K.light("SPOT", (0, 8.0, 1.2), 800, (1, .62, .26), .4, (0, 12.4, 3.9), None, 60, .8)

    def anim(t, lt, u):
        FL.put(t, 1, .05 * math.sin(2 * t))
        SP.put(t)
        for i, l in enumerate(LS):
            l.data.energy = 420 * (1 + .15 * math.sin(11 * t + 2 * i))
        a, c = ease(seg(u, .10, .22)), ease(seg(u, .34, .46))
        bu(T, t, lt, b, -.75, 12.75, .1, z=lerp(1.4, 2.95, a), look=(.1, -.6), wide=1.55, brow=1.2, tilt=.06 * math.sin(4 * t), arms=(2.2, 2.0), blink=lt - 3.0)
        z.location = (.55, 12.75, lerp(1.0, 2.75, c))
        zi(T, t, z, (.34, -.40, 1.10, 0, .4), (-.34, -.40, 1.10, 0, .4), 1, yaw=-.1, pitch=-.28, lean=.10, brows=1.2, blink=lt - 2.4)
        dolly(ease(u), (.75, 1.2, .55), (-.15, 5.6, 1.15), (.25, 10, 1.75), (-.08, 12, 2.85), lerp(20, 27, u), (.07, -.05))
        return {}
    return anim


def s_wide(S, T):
    """From above: the hole like an eye in the desert; a yellow tape runs over the gap from the tiny engine to Burghi on the other side; the tape begins to smoke in the middle."""
    P.air("nite52", 1.9)
    PT = Pit((0, 9.5), 3.4, 1.7, None, 26, lit=650)
    FL = Flames(PT.spots(330, 8, .4, (.34, .85)), 8)
    EN = Engine(.42)
    z, b = B0.ziad(), burghi()
    TP = K.mesh("tap", np.zeros((80, 3)), OK.grid(40, 2), K.pbr("f_tap", (.75, .46, .03), .6, emit=(.8, .45, .03), es=.25), None)
    TK = [hb(INK(), None, (0, 0, -9), (.006, .045, .004), bevel=0) for _ in range(34)]
    SM = Puffs(10, (.40, .32, .20), .5)
    yurt((-5.6, 14.0, .0), .55, 0)
    yurt((-6.6, 13.0, .0), .50, 1)
    keylight(.8, (0, 2.0, 5.0))

    def anim(t, lt, u):
        FL.put(t)
        PT.light(t)
        EN.put((-4.35, 8.3, .0), -.5, t, 0, 0, (.2, 0), 1, 0)
        q = ease(seg(u, .10, .62))
        x = np.linspace(-3.62, lerp(-3.55, 3.62, q), 40)
        s_ = (x + 3.62) / 7.24
        zt = .55 - .16 * np.sin(PI * s_) + .015 * np.sin(6 * t + 5 * s_)
        A.put(TP, np.concatenate([np.stack([x, 0 * x + 8.95, zt], -1), np.stack([x, 0 * x + 9.07, zt], -1)]))
        for i, o in enumerate(TK):
            xx = -3.5 + 7.0 * (i + .5) / 34
            ss = (xx + 3.62) / 7.24
            o.location = (xx, 9.01, .55 - .16 * math.sin(PI * ss) + .015 * math.sin(6 * t + 5 * ss) + .006) if xx < x[-1] else (0, 0, -9)
        SM.put(t, (.1, 9.0, .5), (.1, 0, .9), .10 if u > .66 else 0)
        z.location, z.scale = (-3.75, 8.95, .02), (.42,) * 3
        zi(T, t, z, (.42, -.34, 1.25, -.4, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.6, brows=1.0, blink=lt - 2.0)
        run = q < 1
        a = lerp(PI, 2 * PI, q)
        bx, by = (3.95 * math.cos(a), 9.5 + 3.75 * math.sin(a) * .95)
        if not run:
            bx, by = 3.85, 9.1
        b.scale = (.42,) * 3
        bu(T, t, lt, b, bx, by, lerp(.9, -.7, q), z=.02 + .10 * abs(math.sin(16 * t)) * run, look=(-.4 if not run else .5, 0), wide=1.4, brow=1.1, tilt=.12 * math.sin(16 * t) * run, arms=(2.4, 2.4), blink=lt - 1.6)
        dolly(ease(u), (-1.4, 1.2, 6.2), (.55, .9, 5.0), (-.25, 9.2, -.2), (.0, 9.3, -.05), lerp(25, 26, u), (.10, -.06))
        return {}
    return anim


def _bus(c=0, s=1.):
    """A round old bus with sleepy lamps, 1.9 long, nose to +x."""
    E = K.empty("bus", (0, 0, 0))
    E.scale = (s,) * 3
    m = (MUST(), S0.TOM(), OLIV(), PETR(), K.pbr("f_bs4", (.52, .24, .05), .5, coat=.5), IVOR())[c % 6]
    hb(m, E, (0, 0, .50), (.95, .30, .32), bevel=.12)
    hb(CREAM(), E, (0, 0, .46), (.955, .306, .030), bevel=.01)
    gl = K.pbr("f_gls", (.42, .52, .34), .08, coat=1.)
    for i in range(5):
        hb(gl, E, (-.70 + .33 * i, -.298, .64), (.125, .010, .085), bevel=.03)
    hb(gl, E, (.945, 0, .62), (.010, .22, .10), bevel=.03)
    for q in (-1, 1):
        ball(glow("f_hla", (1, .80, .44), 1.7), E, (.955, q * .20, .36), (.02, .05, .05))
    W_ = []
    for x in (-.58, .58):
        w = K.empty("bwh", (x, -.27, .16), E)
        cyl(K.pbr("f_blk", (.030, .028, .020), .6), w, (0, 0, 0), .16, .09, (PI / 2, 0, 0), n=50, bevel=.02)
        cyl(BRAS(), w, (0, -.03, 0), .07, .06, (PI / 2, 0, 0), n=30)
        for a in range(3):
            ball(m, w, (.045 * math.cos(2.1 * a), -.065, .045 * math.sin(2.1 * a)), .012)
        W_.append(w)
    return E, W_


def s_buses(S, T):
    """Six old buses roll nose to tail over two steel cables above the fire; the cable hangs lower and lower; the passengers' hats; Burghi stands with a flag and waves them on; the last one hoots."""
    P.air("nite52", 1.8)
    stars(200, 24, (24, 44))
    PT = Pit((0, 10.5), 5.4, 2.4, None, 24, lit=520)
    FL = Flames(PT.spots(230, 9, .4, (.4, .95)), 9)
    BS = [_bus(i, .86) for i in range(6)]
    CB = [K.tube("cab", [(0, 0, 0)] * 15, .022, STEEL(), None) for _ in range(2)]
    for x in (-5.35, 5.35):
        for y in (9.2, 9.75):
            cyl(LEATHER(), None, (x, y, .45), .08, 1.0, n=30)
    b = burghi()
    FG = K.empty("flg", (0, 0, 0))
    cyl(O.WOOD(2), FG, (0, 0, .25), .016, .8, n=14)
    X, Y = np.meshgrid(np.linspace(0, .42, 14), np.linspace(0, .28, 6))
    FM_ = K.mesh("flg", np.zeros((84, 3)), OK.grid(14, 6), MUST(), FG)
    SP = Sparks(50, ((-4, 4), (8, 13)), (-1.5, 5), 7)
    keylight(.9, (0, 1.9, 2.4))

    def anim(t, lt, u):
        FL.put(t)
        PT.light(t)
        SP.put(t)
        hd = lerp(-4.0, 5.15, ease(seg(u, .0, .92)))

        def zc(x):
            return .62 - .42 * math.exp(-(x / 3.4) ** 2) * ease(seg(u, .15, .75)) + .02 * math.sin(5 * t + x)
        for j, o in enumerate(CB):
            A.pts(o, [(-5.35 + 10.7 * i / 14, 9.2 + .55 * j, zc(-5.35 + 10.7 * i / 14) if 0 < i < 14 else .82) for i in range(15)])
        for i, (E, W_) in enumerate(BS):
            x = hd - 1.72 * i
            sl = (zc(x + .3) - zc(x - .3)) / .6 if abs(x) < 4.9 else 0
            E.location = (x, 9.48, (zc(x) if abs(x) < 5.1 else .62) + .02 + .02 * math.sin(11 * t + 2 * i))
            E.rotation_euler = (.03 * math.sin(6 * t + i), -math.atan(sl), 0)
            for w in W_:
                w.rotation_euler.y = x / .14
        f = math.sin(7 * t)
        bu(T, t, lt, b, 1.55, 5.0, -.35, z=.02 + .05 * abs(f), look=(-.6, .1), wide=1.4, brow=1.1, tilt=.08 * f, arms=(2.55 + .35 * f, 1.65), blink=lt - 1.8)
        FG.location, FG.rotation_euler = (2.02 + .04 * f, 4.86, 1.35), (0, .35 + .5 * f, 0)
        A.put(FM_, np.stack([X, .05 * np.sin(12 * X - 9 * t) * X / .42, .36 + Y], -1).reshape(-1, 3))
        dolly(ease(u), (-.75, .35, 1.75), (.65, .25, 1.60), (-.15, 9, .75), (.25, 9, .80), lerp(21, 22, u), (-.05, .05))
        return {}
    return anim


def s_floors(S, T):
    """The hole cut open like a cake: a crane lets a house of ten floors down on a hook; its lit windows go under the rim, floor by floor; it fits to the last tile; on the roof a man waters his flower."""
    P.air("nite52", 1.8)
    stars(200, 25, (24, 44))
    sc = SCORCH()
    for x, w in ((-5.6, 3.6), (5.6, 3.6)):
        hb(sc, None, (x, 8.6, -.45), (w, 1.2, 1.95), bevel=.10)
    hb(sc, None, (0, 8.6, -2.35), (2.4, 1.2, .35), bevel=.06)
    hb(K.pbr("f_bkw", (.12, .055, .020), .95, bump=1.2, bscale=4), None, (0, 10.0, -.45), (2.4, .12, 1.95), bevel=0)
    for i in range(7):                                             # layers in the cut
        for x in (-5.6, 5.6):
            hb(K.pbr("f_ly%d" % (i % 3), ((.24, .13, .050), (.17, .080, .030), (.29, .175, .062))[i % 3], .95, bump=.8, bscale=9), None, (x, 7.39, 1.2 - .50 * i), (3.55, .02, .10 + .04 * (i % 2)), bevel=.02)
    r = random.Random(9)
    FL = Flames([(q * r.uniform(1.0, 1.95), 8.0 + r.random(), -2.0 + (2.8 * r.random() ** 2), r.uniform(.25, .6)) for q in (-1, 1) for _ in range(26)] + [(x, 7.6, -2.0, r.uniform(.3, .6)) for x in np.linspace(-1.9, 1.9, 12)], 4)
    LS = [K.light("POINT", (x, 7.6, -1.2), 160, (1, .46, .12), .5) for x in (-1.6, 1.6)]
    H = K.empty("hou", (0, 0, 0))
    wl = K.pbr("f_hw", (.50, .37, .17), .9, bump=.4, bscale=18)
    hb(wl, H, (0, 0, 1.65), (.80, .55, 1.65), bevel=.02)
    wn = [glow("f_w%d" % i, c, 1.3) for i, c in enumerate(((1, .66, .24), (1, .55, .14)))]
    dk = K.pbr("f_wd", (.05, .07, .045), .15, coat=1.)
    for i in range(10):
        hb(LEATHER(), H, (0, -.555, .33 * i + .015), (.82, .012, .014), bevel=0)
        for j in range(5):
            hb((wn[(i + j) % 2], wn[0], dk)[(3 * i + 5 * j) % 3], H, (-.60 + .30 * j, -.556, .33 * i + .18), (.085, .010, .085), bevel=.004)
    hb(S0.TOM(), H, (0, 0, 3.33), (.86, .60, .04), bevel=.02)
    K.tube("hok", [(-.6, 0, 3.36), (0, 0, 3.95), (.6, 0, 3.36)], .022, LEATHER(), H)
    CB = cyl(STEEL(), H, (0, 0, 7.0), .020, 6.1, n=12)
    del CB
    man = person("mason", True, False, .34)
    man.R.parent = H
    man.R.location = (-.42, -.2, 3.37)
    FP = K.empty("flp", (.30, -.25, 3.37), H)
    V.lathe("flp", [(.05, 0), (.075, .11), (.065, .11), (0, .10)], S0.TOM(), FP, n=30)
    K.tube("flp", [(0, 0, .10), (.01, 0, .20), (0, 0, .28)], .009, OLIV(), FP)
    for i in range(7):
        ball(MUST(), FP, (.045 * math.cos(.9 * i), -.01, .30 + .045 * math.sin(.9 * i)), .024)
    ball(LEATHER(), FP, (0, -.03, .30), .026)
    z = B0.ziad()
    keylight(.95, (0, 1.9, 2.4))

    def anim(t, lt, u):
        FL.put(t)
        for i, l in enumerate(LS):
            l.data.energy = 160 * (1 + .15 * math.sin(11 * t + 2 * i))
        q = ease(seg(u, .02, .80))
        bn = .05 * math.exp(-9 * max(0, u - .80) * 3) * math.sin(40 * max(0, u - .80)) * (u > .8)
        H.location = (.10 * math.sin(1.7 * t) * (1 - q), 8.0, lerp(1.15, -1.99, q) + bn)
        H.rotation_euler = (0, .03 * math.sin(1.7 * t) * (1 - q), 0)
        man.pose(t, look=(.4, -.3), wide=.6, yaw=.4, blink=lt - 2, a=(.44, -.22, .84 + .03 * math.sin(5 * t)), b=None)
        z.location = (-2.75, 6.6, 1.52)
        z.scale = (.80,) * 3
        zi(T, t, z, (.46, -.36, lerp(1.45, 1.05, q) + .02 * math.sin(4 * t), -.2, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.55, pitch=.12 - .30 * q, lean=.03, brows=1.0, blink=lt - 2.2)
        dolly(ease(u), (.65, -1.6, 2.1), (-.35, -1.0, .75), (-.25, 8, 1.35), (-.10, 8, .25), lerp(24, 24, u), (.05, -.05))
        return {}
    return anim


def s_ear(S, T):
    """The roar as wind: Burghi holds a brass horn to his ear, big as a tuba; it swallows his helmet and hoots; the camel beside him wears two cushions over its ears and chews on."""
    P.air("nite52", 1.8)
    stars(160, 26, (24, 44))
    dunes(0, 27, (1.2, 30), (-16, 16), .12, SANDN())
    C1 = Camel()
    CU = [ball(S0.TOM(), C1.H, (-.09, q * .13, .10), (.085, .045, .085)) for q in (-1, 1)]
    K.tube("emf", [(-.09, -.13, .12), (-.09, -.10, .23), (-.09, 0, .27), (-.09, .10, .23), (-.09, .13, .12)], .016, BRAS(), C1.H)
    del CU
    b = burghi()
    HR = K.empty("hrn", (0, 0, 0))
    V.lathe("hrn", [(.045, 0), (.055, .25), (.10, .50), (.21, .72), (.42, .86), (.43, .865), (.40, .85), (.19, .70), (.08, .48)], BRAS(), HR, n=70)
    r = random.Random(4)
    WN = [(K.tube("wnd", [(0, 0, 0)] * 5, .012, K.pbr("f_wnd", (.62, .44, .20), .9, alpha=.40), None), r.random(), r.uniform(.4, 2.5), r.uniform(4.6, 7), r.uniform(.7, 1.3)) for _ in range(22)]
    LI = K.light("POINT", (5.5, 7, 1.5), 700, (1, .46, .12), 1.)
    keylight(1.1, (0, 1.9, 1.8))

    def anim(t, lt, u):
        LI.data.energy = 700 * (1 + .2 * math.sin(13 * t))
        for o, p, z_, y, v in WN:
            e = (v * .9 * t + p) % 1
            x = lerp(5.0, -5.5, e)
            A.pts(o, [(x + .28 * i, y, z_ + .06 * math.sin(3 * (x + .28 * i) + 8 * t)) for i in range(5)])
        C1.put(t, (1.95, 6.6, .02), PI, 1.15, None, .2, (.2, -.1), lt - 2.0, 1., .55, -.2)
        k = ease(seg(u, .10, .24))
        sh = .02 * math.sin(43 * t) * (u > .25)
        lnb = .22 * ease(seg(u, .25, .40)) + .03 * math.sin(9 * t)
        bx = -.75 - .25 * seg(u, .3, .9)
        bu(T, t, lt, b, bx, 5.2, .25, z=.02, look=(.7, .3), wide=1.55, brow=1.3, tilt=-lnb + sh, arms=(2.35, 2.5), blink=9 if u < .3 else .05 if (2 * t) % 1 < .3 else 9)
        HR.location = (bx + lerp(.8, .36, k) - .25 * lnb, 5.12, lerp(.6, 1.22, k) + sh)
        HR.rotation_euler = (0, lerp(.3, 1.10, k) + sh * 2, 0)
        g = 1 + .10 * math.sin(31 * t) * (u > .25)
        HR.scale = (g, g, 1)
        dolly(ease(u), (.35, .85, 1.35), (-.25, 1.35, 1.45), (.25, 6, 1.25), (.05, 6, 1.32), lerp(24, 27, u), (.06, -.06))
        return {}
    return anim


def s_jet(S, T):
    """A silver jet engine on a wooden stand sings its loudest beside the hole, proud, cheeks blown up; the hole roars back: it goes quiet, looks down, covers itself with a cloth; Ziad flies like a flag at a rope."""
    P.air("nite52", 1.8)
    stars(200, 28, (24, 44))
    PT = Pit((4.2, 10.8), 3.2, 1.8, None, 26, lit=750)
    FL = Flames(PT.spots(150, 11, .4, (.6, 1.4)), 10)
    J = K.empty("jet", (0, 0, 0))
    cyl(SILV(), J, (0, .75, 0), .80, 1.5, (PI / 2, 0, 0), n=90, bevel=.10)
    ring(BRAS(), J, (0, -.02, 0), .78, .075, (PI / 2, 0, 0))
    cyl(INK(), J, (0, -.02, 0), .70, .04, (PI / 2, 0, 0), n=80)
    RO = K.empty("rot", (0, -.06, 0), J)
    for i in range(16):
        a = 2 * PI * i / 16
        hb(STEEL(), RO, (.42 * math.cos(a), 0, .42 * math.sin(a)), (.26, .010, .050), (.5, -a, 0), bevel=.004)
    ball(MUST(), J, (0, -.10, 0), (.20, .14, .20))
    je = Eyes(J, (0, -.30, .60), 1.5, .13, lid=SILV())
    ST = K.empty("sta", (0, 0, 0))
    for x in (-.6, .6):
        hb(O.WOOD(1), ST, (x, .5, .35), (.07, .5, .35), bevel=.01)
    hb(O.WOOD(1), ST, (0, .5, .10), (.75, .10, .05), bevel=.01)
    X, V_ = np.meshgrid(np.linspace(-1, 1, 30), np.linspace(0, 1, 16))
    CL = K.mesh("clt", np.zeros((480, 3)), OK.grid(30, 16), K.pbr("f_clt", (.40, .29, .11), .95, bump=.8, bscale=30), None)
    PO = cyl(LEATHER(), None, (.95, 6.0, 1.2), .05, 2.4, n=30)
    del PO
    RP_ = K.tube("rop", [(0, 0, 0)] * 6, .018, MUST(), None)
    z = B0.ziad()
    r = random.Random(4)
    WN = [(K.tube("wnd", [(0, 0, 0)] * 5, .012, K.pbr("f_wnd", (.62, .44, .20), .9, alpha=.40), None), r.random(), r.uniform(.4, 3.2), r.uniform(5, 7), r.uniform(.7, 1.3)) for _ in range(20)]
    keylight(1.1, (0, 1.9, 2.0))

    def anim(t, lt, u):
        gs = ease(seg(u, .36, .46))
        FL.put(t, 1 + .75 * gs + .1 * math.sin(20 * t) * gs, -.25 * gs)
        PT.light(t, 1 + .6 * gs)
        sp = 14 * t if u < .42 else 14 * 0 + 1.5 * t
        RO.rotation_euler = (0, sp, 0)
        qu = ease(seg(u, .44, .58))
        sh = .015 * math.sin(47 * t) * (1 - qu)
        J.location = (-2.75 + sh, 6.9, 1.42 + sh - .10 * qu)
        J.rotation_euler = (.10 * qu, 0, .35 - .15 * qu)
        J.scale = (1 + .04 * (1 - qu) * math.sin(9 * t),) * 3
        je.put((.6, -.1) if u < .5 else (.7, -.8), 1.4 - .6 * qu, 9, .8 - 1.8 * qu)
        ST.location, ST.rotation_euler = (-2.75, 6.9, 0), (0, 0, .35)
        q = ease(seg(u, .72, .90))
        A.put(CL, np.stack([-2.75 + 1.0 * X, 6.62 - .02 * np.cos(9 * X) - .12 * (1 - X * X), lerp(3.6, 2.36, q) - (.15 + 1.55 * V_) * (.4 + .6 * q) - .20 * X * X * V_], -1).reshape(-1, 3) if q > 0 else np.zeros((480, 3)) + np.array([0, 0, -9]))
        for o, p, z_, y, v in WN:
            e = (v * (.4 + 1.2 * gs) * t + p) % 1
            x = lerp(5.0, -5.5, e)
            A.pts(o, [(x + .28 * i, y, z_ + .05 * math.sin(3 * (x + .28 * i) + 8 * t)) for i in range(5)] if gs > .1 else [(0, 0, -9 - i) for i in range(5)])
        f = ease(seg(u, .36, .48))
        wv = math.sin(7 * t)
        z.location = (lerp(1.45, 1.20, f), 6.0 - .1, lerp(.02, 1.18, f) + .06 * wv * f)
        z.rotation_euler = (0, lerp(0, -1.25, f) + .10 * wv * f, 0)
        zi(T, t, z, (.16, -.24, 1.70, -1.2, .2), (-.12, -.24, 1.62, -1.2, .2) if f > .5 else (-.30, -.19, .98, 1.05, .35), 1, brows=1.2, blink=lt - 3.4)
        hx = Vector(z.location) + Matrix.Rotation(z.rotation_euler.y, 3, "Y") @ Vector((.0, -.24, 1.68))
        A.pts(RP_, [Vector((.95, 5.96, 2.2)).lerp(hx, i / 5) + Vector((0, 0, -.12 * math.sin(PI * i / 5))) for i in range(6)])
        dolly(ease(u), (-.75, .15, 1.55), (.25, .0, 1.70), (-.55, 6, 1.40), (-.10, 6, 1.45), lerp(23, 22, u), (-.05, .06))
        return {}
    return anim


def s_count(S, T):
    """Burghi at the rim with an abacus as tall as he is; he points at a flame: it bows; at the next: it changes places with its neighbour; the third splits in two; the beads fly off the wire."""
    P.air("nite52", 1.8)
    stars(160, 29, (24, 44))
    dunes(-.04, 30, (1.2, 7.4), (-14, 14), .03, SCORCH())
    dunes(-.5, 31, (13, 34), (-18, 18), .30, SANDN())
    FA = [Blaze(.62, bags=False) for _ in range(4)]
    r = random.Random(11)
    FL = Flames([(r.uniform(-7, 7), r.uniform(8.8, 12), -.35, r.uniform(.6, 1.3)) for _ in range(70)], 12)
    LS = [K.light("POINT", (x, 7.4, .9), 170, (1, .48, .14), .6) for x in (-1, 2, 4)]
    AB = K.empty("aba", (0, 0, 0))
    for x in (-.42, .42):
        hb(O.WOOD(2), AB, (x, 0, .65), (.03, .04, .62), bevel=.01)
    for z_ in (.05, 1.25):
        hb(O.WOOD(2), AB, (0, 0, z_), (.45, .04, .03), bevel=.01)
    BD = []
    for j in range(5):
        cyl(STEEL(), AB, (0, 0, .25 + .20 * j), .008, .84, (0, PI / 2, 0), n=10)
        for i in range(6):
            BD.append((ball((S0.TOM(), MUST(), OLIV())[j % 3], AB, (0, 0, 0), (.040, .055, .070)), i, j, r.random(), r.uniform(-1, 1)))
    b = burghi()
    keylight(1.15, (0, 1.9, 1.8))

    def anim(t, lt, u):
        FL.put(t)
        for i, l in enumerate(LS):
            l.data.energy = 170 * (1 + .15 * math.sin(11 * t + 2 * i))
        X_ = [.35, 1.45, 2.55]
        sw = ease(seg(u, .42, .52))
        sp = ease(seg(u, .70, .78))
        bow = math.sin(PI * seg(u, .20, .34))
        FA[0].put((lerp(X_[0], X_[1], sw), 7.6 - .5 * math.sin(PI * sw), .22 + .3 * math.sin(PI * sw)), t, 1 - .15 * bow, (-.6, 0), 1.2, lt - 2.0, .1, .1, .05, 0, None, 1., .6 * bow, mood=.7)
        FA[1].put((lerp(X_[1], X_[0], sw), 7.6 + .5 * math.sin(PI * sw), .22 + .3 * math.sin(PI * sw)), t + 3, 1, (-.6, 0), 1.2, lt - 2.9, .2, .1, .05, 0, mood=.7)
        FA[2].put((lerp(X_[2], X_[2] - .42, sp), 7.6, .22), t + 5, 1 - .30 * sp + .3 * math.sin(PI * sp), (-.6, 0), 1.3, lt - 1.2, .0, .1, .0, 0, None, 1 + .6 * math.sin(PI * min(1, sp * 1.0)) * (sp < .5), mood=.8)
        FA[3].put((X_[2] + .42, 7.6, .22) if sp > .5 else (0, 0, -30), t + 7, .70, (-.6, 0), 1.3, lt - 2.2, .0, .1, .0, 0, mood=.8)
        AB.location, AB.rotation_euler = (-2.62, 5.75, .0), (0, .03 * math.sin(9 * t), .25)
        n = [1, 1, 3, 5, 6][min(4, int(5 * seg(u, .15, .85)))]
        for o, i, j, p, a in BD:
            on = (4 - j) * 6 + i < 6 * n * .8
            e = seg(u, .80 + .10 * p, 1.02 + .1 * p)
            x = (-.36 + .085 * i) if on else (.36 - .085 * (5 - i))
            o.location = (x + 1.4 * a * e, -.8 * e, .25 + .20 * j + 1.7 * e - 2.4 * e * e)
        k = (.20 < u < .34, .42 < u < .56, .68 < u < .82)
        pt = 1.95 + .16 * max(math.sin(PI * seg(u, a, a + .14)) for a in (.20, .42, .68))
        bu(T, t, lt, b, -.95, 5.2, .55, z=.02 + .05 * abs(math.sin(8 * t)), look=(.7 if any(k) else .4, .05), wide=1.3 + .5 * seg(u, .72, .8), brow=1.0, tilt=.05 * math.sin(6 * t), arms=(pt, 2.1), blink=lt - 2.6)
        dolly(ease(u), (-.55, .45, 1.45), (.45, .65, 1.45), (-.25, 6, 1.15), (.20, 6, 1.12), lerp(23, 25, u), (.05, -.05))
        return {}
    return anim


def s_thousand(S, T):
    """A flight low over the floor of the hole: tongue behind tongue to the far wall, waves run through them like through a field of corn; sparks; Ziad on the ladder of the engine hangs over it with a lamp and gives up."""
    P.air("pit52", 1.7)
    stars(120, 31, (30, 44))
    n, m = 90, 60
    X, Y = np.meshgrid(np.linspace(-13, 13, n), np.linspace(-1, 27, m))
    w = np.clip((np.abs(X) - 7.5) / 3, 0, 1) + np.clip((Y - 20) / 5, 0, 1)
    K.mesh("flo", np.stack([X, Y, 4.4 * np.clip(w, 0, 1) ** 1.3 + .10 * np.sin(1.7 * X + Y)], -1).reshape(-1, 3), OK.grid(n, m), SCORCH(), None)
    r = random.Random(12)
    L_ = []
    while len(L_) < 1150:
        x, y = r.uniform(-9.5, 9.5), 2.5 + 21 * r.random() ** .8
        w_ = min(1, max(0, (abs(x) - 7.5) / 3) + max(0, (y - 20) / 5))
        L_.append((x, y, 4.4 * w_ ** 1.3 - .05, r.uniform(.35, .95)))
    FL = Flames(L_, 13)
    PH = np.array(L_)
    LS = [K.light("POINT", (x, y, 1.3), 330, (1, .46, .12), 1.) for x, y in ((-4, 8), (4, 9), (0, 15), (-3, 20), (4, 20))]
    SP = Sparks(80, ((-6, 6), (5, 18)), (0, 6), 8)
    LD = K.empty("lad", (0, 0, 0))
    for q in (-1, 1):
        hb(O.WOOD(2), LD, (2.0, q * .22, 0), (2.2, .025, .035), bevel=.008)
    for i in range(12):
        cyl(BRAS(), LD, (.05 + .34 * i, 0, 0), .018, .44, (PI / 2, 0, 0), n=16)
    z = B0.ziad()
    LN = ball(glow("f_blb", (1, .78, .42), 1.8), None, (0, 0, 0), .07)
    keylight(.75, (0, 1.6, 2.4))

    def anim(t, lt, u):
        wv = 1 + .35 * np.sin(.55 * PH[:, 1] + .35 * PH[:, 0] - 4.2 * t)
        FL.put(t, wv, .06 * math.sin(1.4 * t))
        SP.put(t)
        for i, l in enumerate(LS):
            l.data.energy = 330 * (1 + .15 * math.sin(11 * t + 2 * i))
        LD.location, LD.rotation_euler = (1.0, 7.0, 2.05 + .05 * math.sin(2 * t)), (0, -.38, 0)
        z.location = (1.55, 6.75, 1.95 + .05 * math.sin(2 * t))
        z.scale = (.85,) * 3
        z.rotation_euler = (0, 0, -.35)
        g = ease(seg(u, .52, .66))
        zi(T, t, z, (lerp(.30, .46, g), -.34, lerp(1.0, 1.35, g), -.8 * g, .3), (lerp(-.50, -.46, g), lerp(-.38, -.34, g), lerp(1.10, 1.35, g), -.6, .3), 1, yaw=-.30 + .30 * g, pitch=-.20 * (1 - g), tilt=.04 * math.sin(3 * t), brows=1.2, blink=lt - 2.0)
        LN.location = (1.0, 6.35, 2.88) if g < .5 else (.0, -5, -9)
        q = ease(u)
        cam((lerp(-1.6, -.10, q), lerp(-.6, 2.3, q), lerp(1.05, 2.35, q)), (lerp(.6, .45, q), lerp(9, 11, q), lerp(1.7, 1.6, q)), lerp(19, 22, q), roll=lerp(.09, -.05, q))
        return {}
    return anim


def s_wakes(S, T):
    """Burghi on the rim with his one bucket, his back to the hole; behind him, slowly, two brows as wide as a house come up, tired eyes with bags; a hand of fire taps his helmet; he turns, looks at the bucket, looks at the fire."""
    P.air("nite52", 1.8)
    stars(200, 32, (24, 44))
    PT = Pit((0, 11.5), 5.2, 2.6, None, 24, lit=420)
    FL = Flames([p for p in PT.spots(230, 14, .45, (.35, .9)) if abs(p[0]) > 2.1 or p[1] > 13.5], 14)
    BZ = Blaze(4.4)
    LI = K.light("POINT", (0, 7.4, 2.4), 0, (1, .50, .14), .6)
    b = burghi()
    BK, _ = bucket(None, .72)
    z = B0.ziad()
    keylight(1.15, (0, 1.9, 1.8))

    def anim(t, lt, u):
        FL.put(t)
        PT.light(t)
        q = ease(seg(u, .06, .46))
        LI.data.energy = 330 * q * (1 + .12 * math.sin(12 * t))
        tp = seg(u, .50, .62)
        hd = lerp(0, 1, ease(seg(u, .44, .52))) * (1 - ease(seg(u, .66, .76)))
        tap = .05 * abs(math.sin(2 * PI * tp * 2))
        BZ.put((.25, 11.2, lerp(-6.2, -1.95, q)), t, 1, (-.15, -.75), 1.05, lt - 2.4, .7, 0, .38 + .1 * math.sin(1.5 * t), 0, ((.50, -.16, .22), (lerp(-.55, -.445, hd), lerp(-.18, -1.21, hd), lerp(.22, .790, hd) + tap)), 1., .02 * math.sin(2 * t), mood=-.5)
        tr = ease(seg(u, .58, .68))
        bk = ease(seg(u, .74, .80))
        bu(T, t, lt, b, -1.70, 5.9, lerp(.05, 2.5, tr) if bk == 0 else lerp(2.5, .15, bk), z=.02 + .03 * abs(math.sin(9 * t)) * (tr > 0), look=(.1, -.3 if bk > .5 else .5 * tr), wide=1.3 + .4 * tr, brow=1.1, tilt=.04 * math.sin(4 * t), arms=(1.9, 1.9), blink=lt - 1.8)
        BK.location = (-1.70, 5.42, .62 + .02 * math.sin(30 * t) * (tr > .5))
        BK.rotation_euler = (0, .06 * math.sin(5 * t), 0)
        z.location = (1.75, 6.1, .02)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (lerp(-.30, -.52, q), lerp(-.19, -.10, q), lerp(.98, 1.42, q), lerp(1.05, -.6, q), .3), 1, yaw=lerp(-.35, -.75, q), pitch=.25 * q, lean=.05 * q, brows=1.3, blink=lt - 3.0)
        dolly(ease(u), (.25, .75, 1.35), (-.10, .25, 1.45), (.10, 6, 1.35), (.05, 6, 1.75), lerp(25, 21, u), (-.04, .05))
        return {}
    return anim
