"""FILM 51, scene 12: a tail like an oar.

Lines: 0 B he falls! he needs a tail! | 1 Z they went back to the hole... and found more than thirty bones of his tail! | 2 B a long tail... and flat! it is an oar! | 3 Z they made one like it of plastic... and moved it in the water! | 4 B and what happened? | 5 Z it pushed the water eight times stronger than the tail of an ordinary dinosaur! | 6 B sir! you do not jump... you swim! | 7 Z wait! not all scientists agree! | 8 B what?! will they take the tail from him?"""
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
    return [dict(t0=0, f=live(s_falls)), dict(t0=w(1) - .3, f=live(s_thirty)), dict(t0=w(2) - .3, f=live(s_oar)), dict(t0=w(3) - .3, f=live(s_flume)),
            dict(t0=w(4) - .3, f=live(s_glass)), dict(t0=w(5) - .3, f=live(s_eight)), dict(t0=w(6) - .3, f=live(s_swims)), dict(t0=w(7) - .3, f=live(s_tug)),
            dict(t0=w(8) - .3, f=live(s_mine))]


def glas():
    return K.pbr("b_gls", (.60, .74, .56), .05, alpha=.045, coat=.5)


def blade(par=None, m=None, s=1., L=1.7):
    """The oar tail as one plate that can be bent: returns put(loc, phase, swing) with the root at loc, the end to -x."""
    n = 22
    q = np.linspace(0, 1, n)
    hh = (.10 + .30 * np.sin(PI * np.minimum(1, q * 1.02)) ** .8) * (1 - .15 * q) * s
    F = K.mesh("bld", np.zeros((n * 3, 3)), OK.grid(n, 3), m or MUST(), par)
    RB = [K.tube("bld", [(0, 0, 0), (0, 0, .1)], .008 * s, INK(), par) for _ in range(9)]
    SPN = K.tube("bld", [(0, 0, .1 * i) for i in range(n // 2)], .035 * s, BONE(), par, [1.2 - .09 * i for i in range(n // 2)])

    def put(loc, ph, sw=.35, flat=0.):
        x = loc[0] - L * s * q
        d = sw * s * q ** 1.4 * np.sin(ph - 3.4 * q)
        y, z = loc[1] + d * (1 - flat), loc[2] + d * flat
        A.put(F, np.concatenate([np.stack([x, y, z + g * hh], -1) for g in (.92, 0, -.66)]))
        for j, o in enumerate(RB):
            i = 2 + 2 * j
            A.pts(o, [(x[i], y[i] - .012, z[i] + .92 * hh[i]), (x[i], y[i] - .012, z[i] - .66 * hh[i])])
        A.pts(SPN, [(x[2 * i], y[2 * i] - .010, z[2 * i]) for i in range(n // 2)])
    return put


def notail(Sp):
    for o in Sp.T:
        o.hide_render = True
    return Sp


def s_falls(S, T):
    """The customer without a tail: he stands, his nose pulls him down, boom, his behind goes up; Burghi puts books under his chin, a chair, runs behind and hangs on to his back like a weight; seesaw."""
    P.air("offi51", 1.45)
    shelves(8.6, -6, 6, seed=121)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    Sp = notail(Spino("croc", "short", "thin"))
    b = clerk()
    BK = [hb((S0.TOM(), MUST(), PETR(), OLIV(), LEATHER())[i % 5], None, (0, 0, -9), (.26 - .012 * i, .17, .035), (0, 0, .2 * math.sin(3 * i)), bevel=.01) for i in range(5)]
    DS = [ball(IVOR(), None, (0, 0, -9), .05) for _ in range(12)]
    keylight(1.4, (0, 2.0, 1.6))

    def anim(t, lt, u):
        def pitch(k):
            """0 level, 1 nose on the floor."""
            return k
        f1, r1 = seg(u, .10, .20), ease(seg(u, .34, .44))
        f2, r2 = seg(u, .56, .64), ease(seg(u, .74, .84))
        k = f1 ** 2 * (1 - r1) + f2 ** 2 * (1 - r2)
        k = pitch(k) + .05 * math.sin(30 * t) * math.exp(-9 * max(0, u - .20)) * (u > .20)
        piv = Vector((1.35, 6.0, 0))
        a = -.42 * k + .05 * math.sin(5 * t) * (u > .84)
        Sp.put(t, tuple(piv + Vector((0, 0, .03))), PI, 1.45, a, (.62, lerp(.44, .10, k), lerp(-.05, -.30, k)), .8 * (k > .4), (-.3, -.3 * k), 1.35, lt - 1.4, 1.2, .0, 0, None, ((.30 + .16 * k, -.38 + .2 * k), (.38 + .12 * k, -.32 + .2 * k)), .22 * k)
        for i, o in enumerate(BK):
            e = ease(seg(u, .24 + .02 * i, .32 + .02 * i))
            o.location = (-1.65, 5.95, lerp(3.2, .04 + .072 * i, e)) if e > 0 else (0, 0, -9)
        for i, o in enumerate(DS):
            e = max(seg(u, .20, .32) if u < .4 else 0, seg(u, .64, .76))
            an = i * PI / 11
            o.location = (-1.4 + .9 * e * math.cos(an), 5.6, .08 + .55 * e * math.sin(an)) if 0 < e < 1 else (0, 0, -9)
            o.scale = (.09 * (1 - e) + .01,) * 3
        up = seg(u, .66, .80)
        x = lerp(-2.3, 2.75, ease(up)) if u > .5 else -2.3
        hg = ease(seg(u, .80, .88))
        w = .05 * math.sin(5 * t) * (u > .84)
        bu(T, t, lt, b, lerp(x, 2.30, hg), 5.0, .4 if u < .66 else -.35, z=.62 * hg + w + .25 * abs(math.sin(14 * t)) * (0 < up < 1), look=(.6 if u < .66 else -.6, .1), wide=1.4, brow=1.2, tilt=.08 * math.sin(6 * t), arms=(lerp(1.7, 2.5, max(hg, seg(u, .22, .30) * (u < .5))), lerp(1.7, 2.4, hg)), blink=lt - 2.3)
        dolly(ease(u), (-.35, .35, 1.35), (.55, .45, 1.45), (-.05, 5.8, 1.10), (.35, 5.8, 1.15), lerp(23, 24, u), (.05, -.05))
        return {}
    return anim


def s_thirty(S, T):
    """Night camp in the hole: lamps on strings; the ground gives back tail bone after tail bone; they march over the cloth and lie down in a long row, each with its tall spines; Nizar runs along the row with chalk; the row does not end."""
    P.air("nite51", 1.6)
    stars(160, 5, (22, 38))
    dunes(0, 123, (1.0, 26), (-14, 14), .10, K.pbr("b_dnn", (.16, .095, .040), .95, bump=.8, bscale=12))
    hb(PETR(), None, (0, 5.7, .02), (4.4, .62, .012), bevel=.005)
    A.pts(K.tube("str", [(0, 0, .1 * i) for i in range(13)], .010, INK(), None), [(-4.8 + .8 * i, 7.1, 2.75 - .28 * math.sin(PI * ((.8 * i) % 2.4) / 2.4)) for i in range(13)])
    for i in range(12):
        x = -4.4 + .8 * i
        ball(glow("b_lmp", (1, .70, .30), 1.3), None, (x, 7.1, 2.60 - .24 * math.sin(PI * ((x + 4.8) % 2.4) / 2.4)), .075)
    K.light("AREA", (0, 5.2, 3.3), 240, (1, .74, .42), 4.0, (0, 5.7, 0))
    BS = []
    for i in range(34):
        q = i / 33
        E = K.empty("vrt", (0, 0, -9))
        s = 1.15 - .80 * q
        ball(BONE(), E, (0, 0, 0), (.055 * s + .012, .060 * s, .065 * s))
        h = .62 * math.sin(PI * min(1, .14 + .9 * q)) ** .8
        K.tube("vrt", [(0, 0, .02), (-.02, 0, .5 * h), (-.05, 0, h)], .017 * s + .004, BONE(), E, [1.3, 1, .7])
        K.tube("vrt", [(0, 0, -.02), (-.02, 0, -.12 * h), (-.03, 0, -.25 * h)], .013 * s + .004, BONE(), E, [1.3, 1, .7])
        BS.append(E)
    n_, z = nizar(1.05), ziad((0, 0, 0))
    CH = K.tube("chk", [(0, 0, 0), (0, 0, .12)], .018, IVOR(), None)
    TK = [K.tube("tck", [(0, 0, 0), (.03, 0, -.05), (.10, 0, .07)], .009, MUST(), None) for _ in range(34)]
    keylight(1.0, (0, 1.6, 1.8))

    def anim(t, lt, u):
        for i, E in enumerate(BS):
            q = ease(seg(u, .06 + .017 * i, .16 + .017 * i))
            x = 3.75 - .222 * i
            hop = abs(math.sin(3 * PI * q)) * (q < 1)
            p0 = Vector((5.4, 7.0, -.8))
            p = p0.lerp(Vector((x, 5.75, .26)), q)
            E.location = (p.x, p.y, max(p.z, .26 * q) + .45 * hop) if q > 0 else (0, 0, -9)
            E.rotation_euler = (0, .6 * math.sin(9 * q) * (q < 1) + .03 * math.sin(2 * t + i), 0)
            k = ease(seg(u, .20 + .017 * i, .24 + .017 * i))
            TK[i].location = (x - .05, 5.12, .12) if k > 0 else (0, 0, -9)
            TK[i].scale = (max(.01, 1.1 * k),) * 3
        nx = lerp(3.3, -2.95, seg(u, .22, .84))
        st = 9 * t
        go = u < .84
        n_.R.location, n_.R.rotation_euler.z = (nx, 4.75, .03 + .05 * abs(math.sin(st)) * go), 2.4 if go else 1.2
        n_.pose(t, (-.3, -.4 if go else .3), .7, .9, 0, .16 * go, .06 * math.sin(st) * go, .20 * go, 0, lt - 2.2, a=(.40, -.40, .64 if go else 1.05), b=(-.36, -.30, .70 if go else 1.05))
        bpy.context.view_layer.update()
        CH.location = n_.B.matrix_world @ Vector((.40, -.44, .60 if go else 1.05))
        z.location = (-3.2, 6.9, .02)
        zi(T, t, z, (.50, -.22, 1.16 + .05 * math.sin(2.4 * t), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.40, pitch=-.06, lean=.03, brows=1.0, blink=lt - 1.9)
        dolly(ease(u), (1.6, .25, 1.75), (-.85, .15, 1.45), (1.7, 5.9, .75), (-.55, 5.9, .80), lerp(23, 21, u), (-.05, .05))
        return {}
    return anim


def s_oar(S, T):
    """Burghi sits in a small boat and rows with the tail: left, right; the boat shoots off, turns in circles, ducks on the water jump aside; he salutes like an admiral."""
    P.air("rive51", 1.5)
    W_ = Sea(.55, (1.4, 20), (-12, 12), (120, 74))
    for i, x in enumerate((-6.2, -4.4, 4.2, 6.0)):
        palm(None, (x, 13.5, -.1), 2.4, .14, i)
    dunes(-.12, 31, (12.5, 26), (-14, 14), .35)
    BT = K.empty("bot", (0, 0, 0))
    n = 26
    xs = np.linspace(-1, 1, n)
    wd = .40 * (1 - np.abs(xs) ** 3) + .01
    sh = .30 + .16 * xs ** 4
    V_ = np.concatenate([np.stack([1.15 * xs, -wd, sh], -1), np.stack([1.0 * xs, -.55 * wd, 0 * xs - .02 + .10 * xs ** 4], -1), np.stack([1.0 * xs, .55 * wd, 0 * xs - .02 + .10 * xs ** 4], -1), np.stack([1.15 * xs, wd, sh], -1)])
    K.mesh("bot", V_, OK.grid(n, 4), S0.TOM(), BT)
    for d in (-1, 1):
        K.tube("bot", [(1.15 * x, d * w, z_) for x, w, z_ in zip(xs[::3], wd[::3], sh[::3])] + [(1.15, d * .01, .46)], .030, MUST(), BT)
    b = clerk()
    TL = blade(None, MUST(), .95)
    DK = []
    for i, x in enumerate((-2.9, 2.6, 3.3)):
        E = K.empty("duk", (0, 0, 0))
        m = (BRAS(), OLIV(), COPP())[i]
        ball(m, E, (0, 0, .09), (.20, .12, .11))
        ball(m, E, (-.17, 0, .25), .085)
        ball(S0.TOM(), E, (-.27, 0, .235), (.05, .035, .015))
        ey = Eyes(E, (-.20, -.055, .29), .34, .045)
        DK.append((E, ey, x, 4.6 + .7 * i))
    SPL = [(ball(ICE(), None, (0, 0, -9), .03), i / 22) for i in range(22)]
    keylight(1.45, (0, 1.5, 1.9))

    def anim(t, lt, u):
        W_.put(t)
        x = lerp(-2.6, .55, ease(seg(u, 0, .55))) + .25 * math.sin(3 * t)
        z_, rx, ry = swell(W_, t, x, 5.8, .8)
        st = 5.4 * t
        BT.location, BT.rotation_euler = (x, 5.8, z_ - .02), (rx, ry + .10 * math.sin(st), .25 * math.sin(1.4 * t))
        sl = ease(seg(u, .74, .84))
        bu(T, t, lt, b, x + .12, 5.72, .25, z=z_ + .10 + .04 * math.sin(st), look=(.3, .1), wide=1.2, brow=1.0 * sl + .3, tilt=.12 * math.sin(st) * (1 - sl), arms=(lerp(1.25 + .35 * math.sin(st), 1.3, sl), lerp(1.5 + .3 * math.sin(st), 2.75, sl)), blink=lt - 1.6)
        TL((x - .42, 5.25, z_ + .62 - .10 * math.sin(st)), 2 * st, .16, .4)
        for i, (o, p) in enumerate(SPL):
            e = (1.1 * t + p) % 1
            a = i * 2.4
            o.location = (x - 1.9 - .5 * e + .3 * math.cos(a), 5.2 + .2 * math.sin(a), z_ + .1 + 1.0 * e * (1 - e) * (1 + .6 * math.sin(a)))
            o.scale = (.045 * (1 - .6 * e),) * 3
        for i, (E, ey, dx, y) in enumerate(DK):
            q = seg(u, .24 + .1 * i, .42 + .1 * i)
            zz, r1, r2 = swell(W_, t, dx, y, 1.)
            E.location = (dx + (-.5 if i == 0 else .5) * ease(q), y, zz + .55 * math.sin(PI * q))
            E.rotation_euler = (r1, r2 + 1.0 * math.sin(PI * q), 0)
            ey.put((.4, 0), 1. + .5 * (0 < q < 1), lt - 1.5 - .4 * i, .4)
        dolly(ease(u), (.45, .25, .95), (-.35, .55, 1.65), (-.25, 6, .85), (.10, 6, .75), lerp(22, 24, u), (-.05, .05))
        return {}
    return anim


def s_flume(S, T):
    """A laboratory: a long glass channel full of green water; over it a motor with a wheel and a rod; under the rod the yellow plastic tail beats; threads in the water show the whirls; Ziad turns the handle; needles tremble."""
    P.air("offi51", 1.4)
    room(2, 9.0, 12)
    x0, x1, z0, z1, y0, y1 = -2.5, 2.7, .62, 1.72, 5.2, 6.2
    hb(STEEL(), None, (.1, 5.7, .56), (2.72, .58, .05), bevel=.01)
    for x in (-2.3, 2.5):
        for y in (5.3, 6.1):
            cyl(STEEL(), None, (x, y, .26), .045, .54, n=18)
    wt = K.pbr("b_wtk", (.12, .30, .13), .10, alpha=.22, coat=1.)
    hb(wt, None, ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + 1.55) / 2), ((x1 - x0) / 2 - .03, .46, (1.55 - z0) / 2), bevel=0)
    for y in (y0, y1):
        hb(glas(), None, ((x0 + x1) / 2, y, (z0 + z1) / 2), ((x1 - x0) / 2, .010, (z1 - z0) / 2), bevel=0)
    for x in (x0, x1):
        for y in (y0, y1):
            hb(STEEL(), None, (x, y, (z0 + z1) / 2), (.03, .03, (z1 - z0) / 2), bevel=.005)
        hb(STEEL(), None, (x, (y0 + y1) / 2, z1), (.03, .53, .03), bevel=.005)
    hb(STEEL(), None, ((x0 + x1) / 2, y0, z1), ((x1 - x0) / 2, .03, .03), bevel=.005)
    # the motor
    hb(S0.TOM(), None, (1.35, 5.75, 2.25), (.34, .26, .22), bevel=.04)
    hb(STEEL(), None, (1.35, 5.75, 1.90), (.60, .10, .05), bevel=.01)
    WH = cyl(BRAS(), None, (1.35, 5.45, 2.25), .26, .06, (PI / 2, 0, 0), n=50)
    for a in (0, PI / 2):
        hb(LEATHER(), WH, (0, 0, .035), (.20, .025, .01), (0, 0, a), bevel=0)
    RD = K.tube("rod", [(0, 0, 0), (0, 0, .1)], .022, STEEL(), None)
    AX = K.tube("rod", [(1.05, 5.70, 1.95), (1.05, 5.70, 1.15)], .030, STEEL(), None)
    del AX
    TL = blade(None, MUST(), .98)
    TH = [K.tube("thr", [(0, 0, .1 * i) for i in range(12)], .011, (IVOR(), GOLD())[j % 2], None, [.3, 1, 1, 1, 1, 1, 1, 1, 1, .8, .5, .2]) for j in range(6)]
    # the dial
    cyl(IVOR(), None, (2.35, 5.1, 2.35), .36, .05, (PI / 2, 0, 0), n=60)
    ring(BRAS(), None, (2.35, 5.07, 2.35), .36, .028, (PI / 2, 0, 0))
    for i in range(9):
        a = -.75 + 1.5 * i / 8
        hb(INK(), None, (2.35 + .28 * math.sin(a * 1.4), 5.065, 2.35 + .28 * math.cos(a * 1.4)), (.008, .003, .03), (0, a * 1.4, 0), bevel=0)
    ND = K.empty("ndl", (2.35, 5.055, 2.35))
    hb(S0.TOM(), ND, (0, 0, .11), (.012, .003, .14), bevel=0)
    hb(STEEL(), None, (2.35, 5.2, 1.85), (.025, .025, .16), bevel=0)
    z = ziad((0, 0, 0))
    keylight(1.4, (0, 1.8, 2.0))

    def anim(t, lt, u):
        on = ease(seg(u, .16, .30))
        ph = 7.0 * max(0, t - T.w(3) - .8) * 1.0
        WH.rotation_euler = (PI / 2, ph, 0)
        A.pts(RD, [(1.35 + .18 * math.cos(ph), 5.40, 2.25 - .18 * math.sin(ph)), (1.05, 5.50, 1.95)])
        TL((1.05, 5.70, 1.12), ph, .30 * on, 0)
        for j, o in enumerate(TH):
            zz = .78 + .13 * j
            A.pts(o, [(-.75 - .15 * i, 5.52 + .22 * on * math.sin(ph - 3.4 - .8 * i + .2 * j) * min(1, .4 + .1 * i), zz + .06 * on * math.cos(ph - .8 * i + j) - .02) for i in range(12)])
        ND.rotation_euler = (0, lerp(-1.05, .92, on) + .06 * math.sin(23 * t) * on, 0)
        z.location = (-3.35, 5.5, 0)
        c = 5 * t
        zi(T, t, z, (.54, -.26, 1.14 + .06 * math.sin(c), .1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45, pitch=.0, lean=.03, brows=.9, blink=lt - 1.9)
        dolly(ease(u), (-1.1, .05, 1.95), (.75, .55, 1.65), (-.35, 5.9, 1.45), (.15, 5.9, 1.45), lerp(23, 25, u), (.04, -.04))
        return {}
    return anim


def s_glass(S, T):
    """Seen through the channel: Burghi's face behind the water, huge and bent, both eyes at the wall; the tail beats past like a gate; a wave comes over the edge and lands on his head; a small fish sits on his cap."""
    P.air("offi51", 1.4)
    room(2, 9.0, 13)
    b = clerk()
    hb(glas(), None, (0, 5.0, 1.05), (4.0, .012, 1.05), bevel=0)
    hb(STEEL(), None, (0, 5.0, 2.12), (4.0, .05, .05), bevel=.01)
    hb(STEEL(), None, (0, 5.0, .02), (4.0, .10, .10), bevel=.01)
    n, m = 70, 10
    X, Y = np.meshgrid(np.linspace(-4, 4, n), np.linspace(4.0, 5.0, m))
    WT = K.mesh("srf", np.stack([X, Y, 0 * X + 1.75], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("b_wts", (.14, .36, .15), .06, alpha=.45, coat=1.), None)
    TL = blade(None, MUST(), .92)
    F_ = [Y0.Fish(m, .8) if False else None for m in ()]
    del F_
    FI = K.empty("fis", (0, 0, 0))
    ball(LAVA(), FI, (0, 0, 0), (.15, .06, .085))
    K.mesh("fis", np.array([(.12, 0, 0), (.25, 0, .09), (.25, 0, -.09)]), [(0, 1, 2)], LAVA(), FI, smooth=False)
    ey = Eyes(FI, (-.08, -.05, .04), .34, .05)
    BB = [(ball(K.pbr("b_bub", (.75, .85, .62), .05, alpha=.35, coat=1.), None, (0, 0, -9), .03), i / 26, (i * .618) % 1) for i in range(26)]
    DR = [ball(ICE(), None, (0, 0, -9), .04) for _ in range(18)]
    keylight(1.35, (0, 1.5, 1.7))

    def anim(t, lt, u):
        ph = 5.2 * t
        A.put(WT, np.stack([X, Y, 1.75 + .06 * np.sin(2.4 * X - ph) + .03 * np.sin(5 * X + 1.4 * ph)], -1).reshape(-1, 3))
        TL((lerp(3.6, 2.7, ease(u)), 4.75, 1.08), ph, .20, 0)
        k = ease(seg(u, .05, .30))
        wet = seg(u, .55, .66)
        bu(T, t, lt, b, lerp(-1.6, -.45, k) + .04 * math.sin(3 * t), 5.75, .10, z=.02, look=(.55 * math.sin(1.6 * t), -.05), wide=1.6 - .5 * (0 < wet < 1), brow=1.2, tilt=.09 * math.sin(2 * t), nod=.12, arms=(1.75, 1.8), blink=lt - 1.1)
        hp = Vector((-.45, 5.3, 2.05))
        q = seg(u, .52, .66)
        if q <= 0:
            FI.location, FI.rotation_euler = (-1.7 + 1.1 * math.sin(.9 * t), 4.6, .75 + .1 * math.sin(2 * t)), (0, 0, 0)
        elif q < 1:
            FI.location = Vector((-1.2, 4.6, 1.6)).lerp(hp, q) + Vector((0, 0, .75 * math.sin(PI * q)))
            FI.rotation_euler = (0, 6 * q, 0)
        else:
            FI.location, FI.rotation_euler = hp + Vector((0, 0, .02 * abs(math.sin(6 * t)))), (0, .10 * math.sin(9 * t), 0)
        ey.put((-.2, -.2), 1.1, lt - 1.9, .4)
        for o, p, r in BB:
            e = (.5 * t + p) % 1
            o.location = (-3.2 + 5.8 * r + .08 * math.sin(8 * e + 6 * r), 4.55 + .3 * p, .15 + 1.55 * e)
            o.scale = (.018 + .025 * r,) * 3
        for i, o in enumerate(DR):
            e = seg(u, .53, .70)
            a = i * 2.4
            o.location = (-.9 + .9 * e * math.cos(a), 5.05 + .1 * math.sin(a), 1.75 + 2.4 * e * (1 - e) * (1 + .5 * math.sin(3 * a))) if 0 < e < 1 else (0, 0, -9)
        dolly(ease(u), (.55, .75, 1.05), (-.35, 1.35, 1.35), (.05, 5.4, 1.10), (-.20, 5.4, 1.25), lerp(23, 25, u), (-.05, .05))
        return {}
    return anim


def s_eight(S, T):
    """A great brass balance on the bank of the river: in one pan the oar tail; on the other thin tails jump in, one after the other, up to eight; only then do the pans stand level; Ziad counts on his fingers."""
    P.air("rive51", 1.45)
    dunes(0, 127, (1.5, 26), (-14, 14), .10, K.pbr("b_it1", (.20, .26, .075), .95, bump=.8, bscale=9))
    for i, x in enumerate((-6, -4.6, 5.0, 6.4)):
        palm(None, (x, 12, 0), 2.6, .14, i + 5)
    V.lathe("bal", [(0, 0), (.62, 0), (.62, .08), (.30, .16), (.09, .30), (.06, 1.2), (.09, 1.25), (.05, 2.55), (0, 2.6)], BRAS(), None, n=50).location = (.35, 6.4, 0)
    ball(BRAS(), None, (.35, 6.4, 2.68), .10)
    BM = K.empty("bam", (.35, 6.35, 2.45))
    K.tube("bam", [(-1.75, 0, .0), (-.9, 0, .10), (0, 0, .04), (.9, 0, .10), (1.75, 0, 0)], .050, BRAS(), BM, [.7, 1, 1.4, 1, .7])
    PN = []
    for q in (-1, 1):
        E = K.empty("pan", (0, 0, 0))
        V.lathe("pan", [(0, 0), (.45, .02), (.68, .12), (.70, .13), (.70, .15), (.66, .14), (0, .035)], BRAS(), E, n=50)
        for a in (-.62, .62):
            K.tube("pan", [(a, 0, .14), (0, 0, 1.25)], .010, INK(), E)
        PN.append((E, q))
    TL = blade(None, MUST(), .72)
    TN = []
    r = random.Random(3)
    for i in range(8):
        E = K.empty("thn", (0, 0, 0))
        K.tube("thn", [(-.42, 0, 0), (-.10, 0, .05), (.22, 0, .02), (.50, 0, .10)], .060, K.pbr("b_th%d" % (i % 3), ((.24, .28, .080), (.42, .22, .070), (.10, .26, .19))[i % 3], .8, bump=.6, bscale=24), E, [1.3, 1, .6, .1])
        TN.append((E, r.uniform(-.12, .12), r.uniform(-.3, .3)))
    z = ziad((0, 0, 0))
    keylight(1.45, (0, 1.6, 2.0))

    def anim(t, lt, u):
        c = sum(ease(seg(u, .20 + .072 * i, .25 + .072 * i)) for i in range(8))
        a = .34 * (1 - c / 8) ** .8 + .02 * math.sin(4 * t)
        BM.rotation_euler = (0, -a, 0)
        L_ = []
        for E, q in PN:
            p = Vector((.35 + q * 1.75 * math.cos(a), 6.35, 2.45 + q * 1.75 * math.sin(a) - 1.25))
            E.location = p
            L_.append(p)
        TL(tuple(L_[0] + Vector((.58, -.10, .42))), 2 * t, .03, 1)
        for i, (E, dx, yw) in enumerate(TN):
            q = seg(u, .17 + .072 * i, .25 + .072 * i)
            g = L_[1] + Vector((dx, -.12 + .06 * (i % 3), .13 + .085 * i))
            st = Vector((4.6, 5.4, .3))
            E.location = st.lerp(g, q) + Vector((0, 0, 1.6 * math.sin(PI * q))) if q > 0 else (0, 0, -9)
            E.rotation_euler = (0, 6.283 * (1 - q), yw * q)
        z.location = (-2.95, 5.1, .02)
        n = int(c + .5)
        zi(T, t, z, (.44, -.30, 1.10 + .10 * abs(math.sin(PI * c)), .1, .3), (-.40, -.32, 1.22, -.1, .1), 1, yaw=.42, pitch=-.04, tilt=.03 * (n % 2), lean=.02, brows=1.0, blink=lt - 2.4)
        dolly(ease(u), (-.35, -.2, 1.25), (.35, .05, 1.75), (-.15, 6.2, 1.45), (.05, 6.2, 1.50), lerp(23, 23, u), (.05, -.05))
        return {}
    return anim


def s_swims(S, T):
    """Under water, green and golden: the customer glides over the plants, the tail beats, the sail glitters; big sawfish and little fish make way; Burghi rides behind on his back and holds on to the sail like a surfer."""
    P.air("wate51", 1.5)
    dunes(-.5, 129, (1.5, 26), (-14, 14), .20, K.pbr("b_rbd", (.24, .24, .085), .95, bump=.9, bscale=9))
    r = random.Random(8)
    WD = []
    for i in range(26):
        o = K.tube("wed", [(0, 0, .1 * j) for j in range(6)], .045, (OLIV(), SKIN(), PETR())[i % 3], None, [1, .9, .8, .6, .4, .1])
        WD.append((o, r.uniform(-6, 6), r.uniform(6.8, 11), r.uniform(.8, 2.0), r.uniform(0, 6)))
    for i in range(7):
        o = K.mesh("ray", np.array([(-4.8 + 1.5 * i, 11.5, 5), (-4.1 + 1.5 * i, 11.5, 5), (-5.0 + 1.5 * i, 11.5, -.4), (-6.4 + 1.5 * i, 11.5, -.4)]), [(0, 1, 2, 3)], K.pbr("b_shf", (.9, .8, .4), 1, emit=(1, .8, .36), es=.35, alpha=.045), None, smooth=False)
    Sp = Spino("croc", "short", "oar", real=True)
    SF = Sawfish()
    b = clerk()
    FS = []
    for i in range(12):
        E = K.empty("ltf", (0, 0, 0))
        m = (LAVA(), BRAS(), S0.TOM())[i % 3]
        ball(m, E, (0, 0, 0), (.13, .045, .07))
        K.mesh("ltf", np.array([(-.11, 0, 0), (-.23, 0, .07), (-.23, 0, -.07)]), [(0, 1, 2)], m, E, smooth=False)
        ball(IVOR(), E, (.07, -.035, .02), .022)
        ball(INK(), E, (.08, -.052, .02), .012)
        FS.append((E, r.uniform(-1, 1), r.uniform(.2, 2.6), r.uniform(5, 8), r.uniform(0, 6)))
    BB = [(ball(K.pbr("b_bub", (.75, .85, .62), .05, alpha=.35, coat=1.), None, (0, 0, -9), .03), r.random(), r.random()) for _ in range(30)]
    keylight(1.35, (0, 1.4, 1.8))

    def anim(t, lt, u):
        x = lerp(3.6, .55, ease(seg(u, -.05, .85)))
        zz = .95 + .16 * math.sin(1.8 * t)
        rl = .07 * math.sin(1.8 * t + 1)
        H_ = Sp.put(t, (x, 6.1, zz), PI, 1.42, .04, (.72, .24 + .04 * math.sin(1.8 * t), -.05), .35 + .1 * math.sin(3 * t), (-.4, .1), 1.2, lt - 2.0, .8, .22, 0, None, ((-.05, -.30), (.02, -.26)), .0, rl, (-.50, -.42))
        del H_
        p = Sp.B.matrix_world.translation if False else Vector((x - .15, 5.62, zz + 1.42 * .82))
        bu(T, t, lt, b, p.x + .05, p.y, -.35, z=p.z + .02 * math.sin(5 * t), look=(-.5, .1), wide=1.35, brow=1.2, tilt=-.10 + .10 * math.sin(1.8 * t), arms=(2.3 + .2 * math.sin(4 * t), 2.0), blink=lt - 1.5)
        SF.put(t, (lerp(-3.0, -4.6, ease(seg(u, .3, 1))), 8.0, lerp(.6, .1, ease(u))), (0, .1, 0), 1.2, (.3, .2), lt - 2.4)
        for o, wx, y, h, f in WD:
            A.pts(o, [(wx + .16 * j * math.sin(1.5 * t + f - .5 * j) * .7, y, -.5 + h * j / 5) for j in range(6)])
        for i, (E, dx, z_, y, f) in enumerate(FS):
            fx = ((dx * 5 - 1.2 * t * (1 + .3 * dx)) + 6) % 12 - 6
            aw = math.exp(-((fx - x + 1) / 1.5) ** 2) * (y < 7)
            E.location = (fx, y - .8 * aw, z_ + .08 * math.sin(3 * t + f) + .5 * aw)
            E.rotation_euler, E.scale = (0, 0, .25 * math.sin(11 * t + f)), (-1, 1, 1)
        for o, a, c in BB:
            e = (.35 * t + a) % 1
            o.location = (x - 1.9 + 3.5 * c + .1 * math.sin(9 * e), 5.6 + c, .3 + 3.0 * e)
            o.scale = (.016 + .03 * c,) * 3
        dolly(ease(u), (.85, .15, 1.05), (-.55, .10, 1.85), (.45, 6.4, 1.45), (-.05, 6.4, 1.50), lerp(22, 22, u), (.06, -.05))
        return {}
    return anim


def s_tug(S, T):
    """A tug of war over the plastic tail: three scientists on the left, three on the right, papers fly from pockets; the tail stretches in the middle; Ziad between them with raised hands, a whistle; a duck walks past under the rope."""
    P.air("sand51", 1.5)
    dunes(0, 131, (1.5, 26), (-14, 14), .08, K.pbr("b_par", (.52, .37, .185), .95, bump=.25, bscale=24, col2=(.44, .30, .14), cscale=1.6))
    for i, x in enumerate((-6, 5.6)):
        palm(None, (x, 12, 0), 2.6, .14, i + 8)
    kinds = ("expert1", "lady", "clerk1", "curator", "mason", "clerk2")
    ps = [person(k, False, False, 1.0) for k in kinds]
    TL = blade(None, MUST(), .86)
    R1 = K.tube("rop", [(0, 0, .1 * i) for i in range(5)], .030, STRW(), None)
    R2 = K.tube("rop", [(0, 0, .1 * i) for i in range(5)], .030, STRW(), None)
    z = ziad((0, 0, 0))
    PP = [(hb(IVOR(), None, (0, 0, -9), (.10, .002, .14), bevel=0), i / 14, (i * .618) % 1) for i in range(14)]
    DS = [ball(K.pbr("b_dst", (.60, .44, .24), .95), None, (0, 0, -9), .05) for _ in range(12)]
    keylight(1.45, (0, 1.5, 1.9))

    def anim(t, lt, u):
        pl = .30 * math.sin(2.6 * t) + .10 * math.sin(7 * t)
        xs = (-1.55, -2.45, -3.35, 1.55, 2.45, 3.35)
        for i, (f, x) in enumerate(zip(ps, xs)):
            d = -1 if x < 0 else 1
            f.R.location, f.R.rotation_euler.z = (x + pl + .05 * math.sin(9 * t + i), 6.0 + .10 * (i % 2), .03 * abs(math.sin(9 * t + i))), -d * 1.15
            f.pose(t, (-.6 * d, .0), .8, -.5 if (i + int(t)) % 2 else .8, 0, 0, .10 * d, -.24 - .05 * math.sin(6 * t + i), .5, lt - 1.2 - .3 * i, a=(.12, -.52, .74), b=(-.10, -.48, .70))
        TL((.62 + pl, 5.55, .92), 3 * t, .06, .5)
        A.pts(R1, [(-.72 - .75 * i + pl, 5.55 + .06 * i, .90 - .03 * math.sin(PI * i / 4) - .04 * i) for i in range(5)])
        A.pts(R2, [(.62 + .75 * i + pl, 5.55 + .06 * i, .92 - .03 * math.sin(PI * i / 4) - .04 * i) for i in range(5)])
        z.location = (-.05, 7.0, .02)
        w = math.sin(5 * t)
        zi(T, t, z, (.50, -.22, 1.42 + .06 * w, .1, .1), (-.50, -.22, 1.42 - .06 * w, -.1, .1), 1, yaw=.25 * math.sin(2 * t), pitch=.0, lean=.0, brows=1.0, blink=lt - 1.7)
        for o, p, r_ in PP:
            e = (.35 * t + p) % 1
            sd = -1 if r_ < .5 else 1
            o.location = (sd * (1.6 + 2.4 * r_ * e + 1.0 * e), 6.4 + r_, .7 + 2.4 * e - 1.2 * e * e)
            o.rotation_euler = (5 * e + 6 * r_, 3 * e, 7 * e * sd)
        for i, o in enumerate(DS):
            e = (1.3 * t + i / 12) % 1
            o.location = ((-1 if i % 2 else 1) * (1.4 + .3 * i * .6) + pl, 5.7, .04 + .20 * e)
            o.scale = (.03 + .08 * e * (1 - e) * 3,) * 3
        dolly(ease(u), (-.75, .05, 1.05), (.55, -.35, 1.75), (-.10, 6, 1.05), (.10, 6, 1.10), lerp(23, 21, u), (-.05, .05))
        return {}
    return anim


def STRW():
    return K.pbr("b_rpe", (.60, .42, .17), .9, bump=.8, bscale=60)


def s_mine(S, T):
    """The office at night: the customer hugs his own tail like a pillow, eyes wide; Burghi has wound three chains round it, a padlock as big as a plate, and sits before it with a pan on his head; a hand comes in through the window, he taps it with a spoon."""
    P.air("offi51", 1.35)
    room(1, 8.8, 14)
    Sp = Spino("croc", "short", "thin")
    TL = blade(None, K.pbr("b_psl", (.72, .56, .32), .88, bump=.35, bscale=26), 1.05)
    for o in Sp.T:
        o.hide_render = True
    RG = [ring(STEEL(), None, (0, 0, -9), .30, .030, (0, PI / 2, 0)) for _ in range(3)]
    LK = K.empty("lck", (0, 0, 0))
    hb(BRAS(), LK, (0, 0, 0), (.17, .06, .14), bevel=.03)
    K.tube("lck", [(-.10, 0, .12), (-.10, 0, .26), (0, 0, .33), (.10, 0, .26), (.10, 0, .12)], .026, STEEL(), LK)
    cyl(INK(), LK, (0, -.062, .02), .030, .012, (PI / 2, 0, 0), n=20)
    hb(INK(), LK, (0, -.064, -.04), (.011, .006, .045), bevel=0)
    b = clerk()
    SPO = K.empty("spo", (0, 0, 0))
    K.tube("spo", [(0, 0, 0), (0, 0, .42)], .018, STEEL(), SPO)
    ball(STEEL(), SPO, (0, 0, .50), (.075, .025, .10))
    # the arm that comes in from the side
    AM = K.empty("arm", (0, 0, 0))
    K.tube("arm", [(1.6, 0, .05), (.8, 0, .02), (.16, 0, 0)], .10, IVOR(), AM, [1.2, 1.1, .9])
    skn = K.pbr("b_hsk", (.46, .25, .13), .6)
    ball(skn, AM, (.02, 0, 0), (.12, .07, .10))
    for i in range(4):
        K.tube("arm", [(-.04, 0, .07 - .045 * i), (-.17, 0, .08 - .05 * i), (-.23, 0, .05 - .05 * i)], .024, skn, AM, [1, .9, .7])
    keylight(1.35, (0, 1.8, 1.7))

    def anim(t, lt, u):
        sq = .05 * math.sin(3 * t)
        Sp.put(t, (.95, 6.4, .02), PI, 1.42, .10, (.40, .52, -.35), .15, (-.4 + .8 * seg(u, .5, .56), .1), 1.5, lt - 1.3, 1.4, .0, 0, None, ((.50, -.10 + sq), (.62, -.04 - sq)), -.10, .02 * math.sin(17 * t))
        TL((.62, 5.75, 1.02 + sq), 2.2 * t, .05, 1)
        for i, o in enumerate(RG):
            q = ease(seg(u, .06 + .07 * i, .14 + .07 * i))
            o.location = (.22 - .42 * i, 5.75, lerp(3.4, 1.08 + sq, q)) if q > 0 else (0, 0, -9)
            o.rotation_euler = (0, PI / 2 + .2 * math.sin(3 * i), 0)
        q = ease(seg(u, .30, .38))
        LK.location = (-.20, 5.30, lerp(3.2, .74 + sq, q)) if q > 0 else (0, 0, -9)
        LK.rotation_euler = (0, .10 * math.sin(6 * t), 0)
        g = seg(u, .44, .58) * (1 - seg(u, .68, .72))
        hit = math.sin(PI * seg(u, .62, .70))
        AM.location = (lerp(5.4, 1.75, ease(g)), 5.05, 1.15 + .03 * math.sin(8 * t) - .1 * hit)
        AM.rotation_euler = (0, .12 * math.sin(9 * t) * (g >= 1), 0)
        bx = lerp(-2.0, .75, ease(seg(u, .50, .62)))
        bu(T, t, lt, b, bx, 4.75, .45, z=0, look=(.7, .1), wide=1.35, brow=-.5 if u > .5 else 1.1, tilt=.06 * math.sin(4 * t), arms=(1.6, lerp(2.7, 1.5, hit)), blink=lt - 1.9)
        SPO.location, SPO.rotation_euler = (bx + .56 + .06 * hit, 4.52, lerp(1.30, 1.02, hit)), (0, lerp(-.1, 1.3, hit), 0)
        dolly(ease(u), (-.65, .55, 1.35), (.45, .35, 1.45), (-.05, 6, 1.20), (.25, 6, 1.20), lerp(24, 23, u), (.05, -.05))
        return {}
    return anim
