"""FILM 29, scene 14: the last kitchen: mined out, then flooded; one is left, twelve metres under the wheel; and a piece in a museum in Vienna.

Lines: 0 B I want to visit it! shall I reserve a table? | 1 Z we are late: the mine took most of them, then the water covered them | 2 B we ate the whole restaurant?! | 3 Z one is left; small, and far from the rest | 4 B and where is it now? | 5 Z under your wheel; only about twelve metres down! | 6 B I shall walk on the tips of my wheel... | 7 Z and there is a piece of Oklo in a museum in Vienna; you can see it! | 8 B and can I taste it? | 9 Z no Burghi! no!"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import cola as CO
    import oklo as U
    import f2807_album as E7
    import grove as GR
    import sea5 as Z5
    import lost as O
    import neigh as G
    import godwit as P
    import island as N
    import store as I
    import taiga as A
    import club as Q
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import radio as D
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Quaternion, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
    mat = R.mat
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
import f2904_mine as E4
import f2908_recipe as E8
SOURCES = [(1, 1, "Gauthier-Lafaye, 2002"), (3, 3, "Gauthier-Lafaye, 2002"), (5, 5, "Gauthier-Lafaye, 2002"), (7, 7, "IAEA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_drip)), dict(t0=w(0) - .3, f=live(s_reserve)), dict(t0=w(1) - .3, f=live(s_took)), dict(t0=w(1) + .55 * (e(1) - w(1)), f=live(s_flood)), dict(t0=w(2) - .3, f=live(s_ate)), dict(t0=w(3) - .3, f=live(s_one)),
            dict(t0=w(4) - .3, f=live(s_where)), dict(t0=w(5) - .3, f=live(s_twelve)), dict(t0=w(6) - .3, f=live(s_tips)), dict(t0=w(7) - .3, f=live(s_museum)), dict(t0=w(8) - .3, f=live(s_taste)), dict(t0=w(9) - .3, f=live(s_no))]


def tunnel(k=1., wet=True):
    """The old mine: a round gallery with timber frames, rails into the dark, black pools."""
    P.air("nite27", .35 * k, (0, 3, 1))
    n, h = 80, 120
    a, b_ = np.meshgrid(np.linspace(-.25, PI + .25, n), np.linspace(-3, 14, h))
    r = 1.85 + .16 * CO.noise(1.6 * a, 1.3 * b_, 6)
    gal = K.mesh("gal", np.stack([r * np.cos(a), b_, .35 + r * .98 * np.sin(a)], -1).reshape(-1, 3), U.grid(n, h), K.pbr("o_gal", (.34, .20, .09), .85, bump=1.2, bscale=6, col2=(.13, .16, .09), cscale=1.2), None)
    gal.visible_shadow = False
    K.prim("cube", "gfl", K.pbr("o_gfl", (.16, .12, .06), .55, coat=.4 * wet, bump=.8, bscale=5, col2=(.09, .09, .05), cscale=1.4), None, loc=(0, 5, -.05), scale=(3, 9, .05), size=2)
    for j in range(7):
        y = 2.9 + 1.6 * j
        for q in (-1, 1):
            K.tube("tmb", [(q * 1.42, y, 0), (q * 1.22, y, 1.92)], .085, O.WOOD(j % 2), None)
        K.tube("tmb", [(-1.45, y, 1.95), (1.45, y, 1.95)], .095, O.WOOD((j + 1) % 2), None)
    for q in (-.34, .34):
        K.prim("cube", "ral", P.RUST(), None, loc=(q, 5, .045), scale=(.022, 9, .03), size=2)
    for j in range(26):
        K.prim("cube", "ral", O.WOOD(0), None, loc=(0, -1 + .55 * j, .008), scale=(.52, .07, .018), size=2, bevel=.006)
    for j in range(3):
        x = (-1) ** j * .95
        K.tube("lnp", [(x, 2.9 + 1.6 * j, 1.86), (x, 2.9 + 1.6 * j, 1.66)], .008, G.INK(), None)
        K.prim("ico_sphere", "lnp", K.pbr("o_lnp", (1, .75, .35), .3, emit=(1, .60, .16), es=1.4), None, loc=(x, 2.9 + 1.6 * j, 1.58), scale=(.06, .06, .085), subdivisions=4)
        K.light("POINT", (x, 2.75 + 1.6 * j, 1.50), 26 * k, (1, .62, .22), .06)
    U.lamplight(.85 * k, (0, 1.8, 1.1))


def pool(y0, y1, z, x=1.9, n=60):
    """A dark sheet of water across the gallery. Returns set(t, z)."""
    m = K.pbr("o_plw", (.012, .13, .09), .04, coat=1.)
    a, b_ = np.meshgrid(np.linspace(-x, x, n), np.linspace(y0, y1, n * 2))
    o = K.mesh("pol", np.zeros((n * n * 2, 3)), U.grid(n, n * 2), m, None)

    def st(t, zz):
        A.put(o, np.stack([a, b_, zz + .010 * np.sin(6 * a + 3 * t) * np.sin(5 * b_ - 2.4 * t) + .006 * np.sin(13 * b_ + 5 * t)], -1).reshape(-1, 3))
    return st


def s_drip(S, T):
    """The old mine; a pick axe leans on the wall, a spider lives in the lamp; drop, drop; rings in a black pool; far off a small lamp comes nearer: ours."""
    tunnel()
    st = pool(.8, 2.6, .03, 1.3)
    K.tube("pck", [(1.05, 2.4, 0), (1.32, 2.6, .95)], .022, O.WOOD(1), None)
    K.tube("pck", [(1.02, 2.52, .84), (1.30, 2.58, .96), (1.56, 2.64, .82)], .026, P.RUST(), None, [.3, 1.3, .3])
    D_ = W.Dots(3, (.62, .95, .80), .4, "drp")
    RG = [K.prim("torus", "rng", K.pbr("o_rgw", (.35, .75, .58), .1, coat=1.), None, loc=(0, 0, .04), major_radius=1, minor_radius=.010, major_segments=100) for _ in range(3)]
    z, b = P.ziad((-.35, 7, 0), 0), U.burghi("plain")

    def anim(t, lt, u):
        st(t, .03)
        for i, (x, y) in enumerate(((-.35, 1.5), (.25, 1.9), (.0, 1.15))):
            p = (.9 * lt + .33 * i) % 1
            RG[i].location = (x, y, .042)
            s = .02 + .45 * max(0, p - .35)
            RG[i].scale = (s, s, 1)
            RG[i].hide_render = p < .35
        ps = [(.9 * lt + .33 * i) % 1 for i in range(3)]
        D_.set([(x, y, 2.1 - 2.07 * min(1, (p / .35)) ** 2) for (x, y), p in zip(((-.35, 1.5), (.25, 1.9), (.0, 1.15)), ps)], np.array([.018 * (p < .35) for p in ps]))
        y = lerp(8.5, 4.6, u)
        zi(T, t, z, (.36, -.32, 1.1, -.5, .4), (-.30, -.19, .98, 1.05, .35), 1, brows=.3, blink=lt - 1.0)
        z.location.y = y
        bu(T, t, lt, b, .38, y - .1, .0, wide=.6, brow=-.4, arms=(1.4, 1.6), blink=lt - .7)
        cam((lerp(-.45, .10, u), lerp(-.35, .15, u), lerp(.45, .80, u)), (.0, 3.5, lerp(.70, .92, u)), 20, roll=lerp(-.07, .04, u))
        return {}
    return anim


def s_reserve(S, T):
    """I want to visit it! Shall I reserve a table? Burghi with a miner's lamp on his chef's hat and an old wall telephone; the wire of the phone ends in nothing."""
    tunnel(1.1)
    b = U.burghi("chef")
    lp = K.prim("cylinder", "hlp", K.pbr("o_lnp", (1, .75, .35), .3, emit=(1, .60, .16), es=1.4), b, loc=(0, -.34, 1.74), rot=(PI / 2, 0, 0), radius=.05, depth=.05, vertices=40)
    K.prim("torus", "hlp", O.BRASS(), b, loc=(0, -.365, 1.74), rot=(PI / 2, 0, 0), major_radius=.056, minor_radius=.010, major_segments=50)
    K.prim("cube", "phn", O.WOOD(1), None, loc=(.92, 1.85, 1.30), scale=(.15, .08, .22), size=2, bevel=.02)
    for q in (-1, 1):
        K.prim("uv_sphere", "phn", O.GOLD(), None, loc=(.92 + q * .055, 1.76, 1.44), radius=.046, segments=30, ring_count=20)
    V.lathe("phn", [(.055, .10), (.02, .0), (0, 0)], G.INK(), None, n=40).location = (.92, 1.70, 1.24)
    K.tube("phn", [(.92, 1.9, 1.08), (.90, 1.9, .8), (1.0, 1.85, .55), (.94, 1.82, .42)], .008, G.INK(), None)
    H = K.empty("hst", (0, 0, 0))
    K.tube("hst", [(0, 0, -.10), (0, 0, .10)], .018, G.INK(), H)
    for q in (-1, 1):
        K.prim("cylinder", "hst", G.INK(), H, loc=(-.02, 0, q * .10), rot=(0, PI / 2, 0), radius=.045, depth=.05, vertices=40, bevel=.01)

    def anim(t, lt, u):
        H.location, H.rotation_euler = (.42, 1.28, 1.34), (.2, -.15, .3)
        bu(T, t, lt, b, .08, 1.60, .20, look=(.5, .1), brow=.8, wide=.4, tilt=.09, arms=(1.4 + .3 * math.sin(6 * lt), 2.2), blink=lt - .8)
        cam((lerp(-.65, .15, ease(u)), lerp(-.95, -.65, u), lerp(1.05, 1.32, u)), (.25, 1.6, 1.22), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_took(S, T):
    """We are late: the mine took most of them. Mine wagons run out of the gallery one after another, on each a kitchen: an oven with its glow going out; Ziad steps aside, waves after them."""
    tunnel(1.05)
    WG = []
    for i in range(3):
        E = K.empty("wgn", (0, 0, 0))
        K.prim("cube", "wgn", P.RUST(), E, loc=(0, 0, .30), scale=(.42, .46, .13), size=2, bevel=.03)
        for x in (-.34, .34):
            for y in (-.28, .28):
                K.prim("cylinder", "wgn", G.INK(), E, loc=(x, y, .13), rot=(0, PI / 2, 0), radius=.11, depth=.05, vertices=40, bevel=.01)
        o = U.Oven((0, 0, 0), .72, 0, i + 2, 12)
        o.E.parent, o.E.location = E, (0, 0, .42)
        WG.append((E, o))
    z = P.ziad((-1.02, 2.15, 0), .55)

    def anim(t, lt, u):
        for i, (E, o) in enumerate(WG):
            y = 3.2 + 2.3 * i - 3.1 * u * 1.35
            E.location = (.05, y, .012 * abs(math.sin(17 * lt + i)))
            E.rotation_euler.y = .02 * math.sin(13 * lt + i)
            o.heat(max(0, seg(y, 1.0, 5.0)) * (.8 + .2 * math.sin(9 * t + i)))
        zi(T, t, z, (.42, -.34, lerp(1.15, 1.45, seg(u, .3, .5)) + .06 * math.sin(9 * lt) * (u > .5), -.9, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.35, brows=-.2, blink=lt - 1.0)
        cam((lerp(.85, .35, u), lerp(-1.0, -1.25, u), lerp(1.35, 1.20, u)), (lerp(-.10, -.25, u), 2.6, .95), 19, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_flood(S, T):
    """Then the water covered them. The gallery fills: rails gone, lamps go under one by one and still glow green; Burghi's chef hat floats by with Sir Alga in it, rowing."""
    tunnel(.95)
    st = pool(-1.5, 14, .0, 2.1, 70)
    A_ = U.Alga(.75)
    H = K.empty("hat", (0, 0, 0))
    w_ = K.pbr("o_cht", (.66, .60, .46), .8, sss=.2)
    V.lathe("cht", [(0, 0), (.26, 0), (.30, .06), (.30, .26), (.285, .26), (.27, .08), (0, .07)], w_, H, n=70)
    sp = P.spoon((0, 0, 0))
    sp = sp[0] if isinstance(sp, tuple) else sp

    def anim(t, lt, u):
        zz = lerp(.02, .95, ease(u))
        st(t, zz)
        x, y = lerp(-.75, .35, u), lerp(2.6, 1.75, u)
        r = .10 * math.sin(3.4 * lt)
        H.location, H.rotation_euler = (x, y, zz - .06 + .02 * math.sin(4 * lt)), (.5 * r, r, .3)
        A_.set(t, x, y - .02, zz + .02 + .02 * math.sin(4 * lt), .1, bow=.2 * abs(math.sin(3.4 * lt)), blink=lt - .6, look=(.6, 0))
        sp.location, sp.rotation_euler, sp.scale = (x + .32, y - .16, zz + .14), (1.05 + .5 * math.sin(3.4 * lt), .3, .3), (2.2,) * 3
        cam((lerp(.55, -.15, ease(u)), lerp(-.85, -.65, u), lerp(1.15, 1.45, u)), (lerp(-.1, .10, u), 2.4, lerp(.75, 1.10, u)), 20, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_ate(S, T):
    """We ate the whole restaurant?! Burghi with a napkin, an empty plate as wide as he is, a crumb of stone on the lip; looks at his round belly; hides the fork."""
    tunnel(1.1)
    b = U.burghi("chef")
    p = U.plate(None, (0, 0, 0), 1.7)
    fk = K.empty("frk", (0, 0, 0))
    K.tube("frk", [(0, 0, -.16), (0, 0, .06)], .010, O.BRASS(), fk)
    for x in (-.025, 0, .025):
        K.tube("frk", [(x, 0, .06), (x, 0, .15)], .005, O.BRASS(), fk)
    K.tube("frk", [(-.028, 0, .06), (.028, 0, .06)], .008, O.BRASS(), fk)
    CR = [K.prim("ico_sphere", "crb", mat("o_crb", (.24, .16, .08), .9), p, loc=(.10 * math.cos(2 * i), .10 * math.sin(2 * i), .025), radius=.012 + .004 * (i % 3), subdivisions=2) for i in range(6)]

    def anim(t, lt, u):
        k = ease(seg(u, .55, .75))
        p.location, p.rotation_euler = (-.30, 1.02, .98), (.45, -.10, 0)
        fk.location, fk.rotation_euler = (lerp(.42, .55, k), lerp(1.08, 1.85, k), 1.20), (0, .15 - .6 * k, 0)
        bu(T, t, lt, b, .05, 1.52, .0, look=(lerp(-.4, .3, k), lerp(-.7, .1, k)), brow=lerp(-.2, -.9, u), wide=.8, tilt=.05 * math.sin(5 * lt), arms=(1.4, 1.9 - .7 * k), blink=lt - .7)
        cam((lerp(.40, -.20, u), lerp(-.85, -.60, u), lerp(1.35, 1.25, u)), (.0, 1.4, 1.15), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_one(S, T):
    """One is left; small, and far from the rest. Evening over the green land; from above: rows of round holes, and quite alone behind a hill one small warm light in the ground; Ziad and Burghi in a small balloon basket look down."""
    P.air("noon27", .85, (0, 3, .6))
    n = 170
    a, b_ = np.meshgrid(np.linspace(-9, 9, n), np.linspace(.8, 17, n))
    zz = .30 * CO.noise(.5 * a, .5 * b_, 4)
    HO = [(-2.6 + .62 * (i % 5), 4.2 + .66 * (i // 5)) for i in range(15)]
    for x, y in HO:
        d = np.hypot(a - x, b_ - y)
        zz = zz - .30 * np.exp(-(d / .19) ** 4)
    K.mesh("lnd", np.stack([a, b_, zz - .15], -1).reshape(-1, 3), U.grid(n, n), K.pbr("o_grn", (.10, .24, .06), .9, bump=.9, bscale=7, col2=(.36, .22, .07), cscale=.9), None)
    q = random.Random(4)
    for i in range(150):
        x, y = q.uniform(-7, 7), q.uniform(1.5, 14)
        if min(math.hypot(x - u_, y - v) for u_, v in HO + [(1.9, 5.2)]) < .5:
            continue
        s = q.uniform(.08, .20)
        K.prim("ico_sphere", "tre", mat("o_tr%d" % (i % 3), ((.05, .20, .06), (.10, .28, .05), (.04, .16, .08))[i % 3], .9), None, loc=(x, y, .10), scale=(s, s, s * 1.2), subdivisions=2)
    K.prim("uv_sphere", "wrm", K.pbr("o_wrm", (1, .5, .1), .4, emit=(1, .42, .05), es=1.1), None, loc=(1.9, 5.2, -.06), scale=(.20, .20, .07), segments=40, ring_count=20)
    l = K.light("POINT", (1.9, 5.1, .45), 14, U.AMB, .2)
    BS = K.empty("bsk", (0, 0, 0))
    K.prim("cube", "bsk", O.WOOD(1), BS, loc=(0, 0, .28), scale=(.42, .28, .30), size=2, bevel=.05)
    for i in range(5):
        K.prim("torus", "bsk", O.WOOD(0), BS, loc=(0, 0, .06 + .12 * i), scale=(1.03, .70, 1), major_radius=.43, minor_radius=.018, major_segments=60)
    BB = V.lathe("bln", [(.12, 0), (.45, .45), (.70, 1.0), (.66, 1.5), (.38, 1.85), (0, 1.95)], K.pbr("o_bln", (.62, .33, .07), .5, coat=.3, col2=(.05, .28, .18), cscale=.8), BS, n=80)
    BB.location = (0, 0, 1.75)
    for x in (-.36, .36):
        for y in (-.22, .22):
            K.tube("bsk", [(x, y, .55), (.3 * x, .3 * y, 1.78)], .008, O.WOOD(1), BS)
    z, b = P.ziad((-.20, 0, .0), 2.4), U.burghi("chef")
    z.parent = BS
    z.scale = tuple(.72 * s for s in z.scale)
    b.parent = BS

    def anim(t, lt, u):
        BS.location, BS.rotation_euler = (lerp(-.75, -.35, u), 1.9, .80 + .05 * math.sin(1.6 * lt)), (0, .05 * math.sin(1.3 * lt), 0)
        l.data.energy = 14 + 5 * math.sin(4 * t)
        zi(T, t, z, (.36, -.30, 1.2, -.7, .3), (-.30, -.34, 1.3, -1.0, .2), 1, brows=.6, blink=lt - 1.0)
        bu(T, t, lt, b, .20, -.02, .7, z=.10, look=(.8, -.6), wide=.6, brow=.4, arms=(1.3, 2.0), blink=lt - .8)
        b.scale = (.62,) * 3
        cam((lerp(-1.6, .2, ease(u)), lerp(-1.9, -1.2, u), lerp(2.2, 2.9, u)), (lerp(-.35, .55, ease(u)), 3.4, lerp(1.10, .55, u)), 19, roll=lerp(-.07, .05, u))
        return {}
    return anim


def grass(k=1.):
    """A quiet green place with small flowers under a big sky."""
    P.air("noon27", 1. * k, (0, 3, 1.))
    n = 90
    a, b_ = np.meshgrid(np.linspace(-9, 9, n), np.linspace(-2, 16, n))
    K.mesh("lnd", np.stack([a, b_, .06 * CO.noise(a, b_, 4) + .55 * np.clip((b_ - 6) / 8, 0, 1) - .06], -1).reshape(-1, 3), U.grid(n, n), K.pbr("o_grn", (.10, .24, .06), .9, bump=.9, bscale=7, col2=(.36, .22, .07), cscale=.9), None)
    q = random.Random(8)
    for i in range(260):
        x, y = q.uniform(-3.5, 3.5), q.uniform(.6, 7)
        h = q.uniform(.06, .16)
        K.tube("grs", [(x, y, 0), (x + q.uniform(-.03, .03), y, h * .6), (x + q.uniform(-.07, .07), y, h)], .008, mat("o_gs%d" % (i % 2), ((.09, .30, .05), (.20, .36, .06))[i % 2], .8), None, [1, .7, .1])
    for i in range(26):
        x, s = q.uniform(-7, 7), q.uniform(.5, 1.1)
        y = q.uniform(7, 12)
        K.tube("tru", [(x, y, 0), (x, y, 1.0 * s)], .07 * s, O.WOOD(0), None)
        K.prim("ico_sphere", "tre", mat("o_tr%d" % (i % 3), ((.05, .20, .06), (.10, .28, .05), (.04, .16, .08))[i % 3], .9), None, loc=(x, y, 1.45 * s), scale=(.62 * s, .62 * s, .55 * s), subdivisions=3)


def s_where(S, T):
    """And where is it now? Burghi rolls through the grass with a big folded map, turns it, turns himself; a small bird on the map."""
    grass()
    b = U.burghi("sleuth")
    n = 30
    a, c = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, 14))
    o = K.mesh("map", np.stack([.34 * a, .05 * np.abs(((a + 1) * 2) % 1 - .5) * 2, .22 * c], -1).reshape(-1, 3), U.grid(n, 14), K.pbr("o_map", (.70, .58, .34), .85, col2=(.22, .36, .16), cscale=2.4), None)
    o.modifiers.new("t", "SOLIDIFY").thickness = .004
    bd = K.empty("brd", (0, 0, 0))
    K.prim("ico_sphere", "brd", mat("o_brd2", (.62, .33, .07), .7), bd, scale=(.050, .038, .036), subdivisions=4)
    K.prim("ico_sphere", "brd", mat("o_brd2", (.62, .33, .07), .7), bd, loc=(-.040, 0, .036), radius=.027, subdivisions=4)
    V.lathe("brd", [(0, .028), (.009, 0), (0, 0)], G.INK(), bd, n=16).location = (-.064, 0, .036)
    K.last(bd).rotation_euler = (0, -PI / 2, 0)

    def anim(t, lt, u):
        r = PI * ease(seg(u, .35, .60))
        o.location, o.rotation_euler = (.0, .98, 1.02), (-.25, r, 0)
        bd.location, bd.rotation_euler = (.12, .96, 1.24 + .10 * abs(math.sin(PI * seg(u, .35, .60))) + .012 * abs(math.sin(9 * lt))), (0, 0, .4)
        bu(T, t, lt, b, .0, 1.52, .25 * math.sin(2.2 * lt), look=(.5 * math.sin(2.6 * lt), -.4), brow=-.3, wide=.4, tilt=.12 * math.sin(2.2 * lt), arms=(1.6, 1.6), blink=lt - .9)
        cam((lerp(-.60, .25, ease(u)), lerp(-1.0, -.70, u), lerp(.95, 1.35, u)), (.0, 1.5, 1.14), 21, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_twelve(S, T):
    """Under your wheel; only about twelve metres down! We dive: the grass with the two on top, cut open below; a gold tape falls through layer after layer to the small lens that glows."""
    P.air("noon27", .85, (0, 3, 0))
    y0 = 2.6
    x = np.linspace(-6, 6, 120)
    for j, c in enumerate(((.10, .22, .06), (.38, .19, .07), (.24, .21, .12), (.36, .17, .06), (.14, .18, .12), (.33, .24, .12), (.20, .15, .08), (.30, .18, .07))):
        hi = 0 * x if j == 0 else -.12 - .62 * (j - 1) + .10 * np.sin(1.1 * x + j)
        lo = -.12 - .62 * j + .10 * np.sin(1.1 * x + j + 1)
        K.mesh("cut", np.concatenate([np.column_stack([x, 0 * x + y0, lo]), np.column_stack([x, 0 * x + y0, hi])]), U.grid(120, 2), K.pbr("o_ct%d" % j, c, .9, bump=.9, bscale=6), None)
    K.prim("cube", "top", K.pbr("o_grn", (.10, .24, .06), .9, bump=.9, bscale=7, col2=(.36, .22, .07), cscale=.9), None, loc=(0, y0 + 5, -.02), scale=(6, 5, .02), size=2)
    o = U.Ore((.10, y0 - .02, -3.55), .85, .26, 5, 70, -2.9)
    tp = K.prim("cube", "tpe", O.GOLD(), None, scale=(.022, .006, .5), size=2)
    TK = [K.prim("cube", "tpe", G.INK(), None, loc=(.10, y0 - .068, -.27 * (i + 1)), scale=(.05 if i % 5 else .08, .003, .008), size=2) for i in range(12)]
    z, b = P.ziad((-.45, 2.95, 0), .15), U.burghi("chef")
    K.light("AREA", (-1.8, -.6, -1.0), 90, (1, .80, .48), 1., (0, 2.6, -2.0)).visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .22, .75))
        L_ = max(.01, 3.25 * k)
        tp.location, tp.scale.z = (.10, y0 - .06, -L_ / 2), L_ / 2
        for i, q in enumerate(TK):
            q.hide_render = .27 * (i + 1) > L_
        p = seg(u, .70, .85)
        o.set(t, p * (.8 + .2 * math.sin(6 * t)), 0, 0)
        zi(T, t, z, (.44, -.30, lerp(1.1, .85, seg(u, .05, .2)), .5, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.30, pitch=.15, brows=.7, blink=lt - .8)
        bu(T, t, lt, b, .30, 2.95, .0, look=(-.2, -.8), wide=.9, brow=-.6, arms=(1.6, 1.6), blink=lt - .5)
        c = ease(seg(u, .18, .80))
        cam((lerp(.55, -.20, u), lerp(-1.0, -1.5, c), lerp(1.25, -2.55, c)), (lerp(.0, .08, u), 2.6, lerp(.95, -2.85, c)), 20, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_tips(S, T):
    """I shall walk on the tips of my wheel... Burghi on tiptoe through the grass, arms spread like a ballet dancer, the wheel barely touches; a flower rings; he freezes."""
    grass(.95)
    b = U.burghi("chef")

    def anim(t, lt, u):
        k = lerp(-.85, .45, ease(u))
        h = .07 + .06 * abs(math.sin(4.2 * lt))
        fz = u > .74
        bu(T, t, lt if not fz else 0, b, k, 1.70, .55, z=h, look=(.2, -.8 if not fz else .1), brow=-.5, wide=.3 + .7 * fz, tilt=.12 * math.sin(4.2 * lt) * (not fz), arms=(2.0 + .2 * math.sin(4.2 * lt), 2.0 - .2 * math.sin(4.2 * lt)), blink=lt - .9)
        cam((lerp(-.80, .30, ease(u)), lerp(-1.25, -1.0, u), lerp(.35, .75, u)), (lerp(-.55, .25, ease(u)), 1.7, lerp(.80, .95, u)), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def museum(k=1.):
    """A museum hall: green walls, a round window high up, columns; a pillar with a glass bell and the black stone."""
    P.air("noon27", .55 * k, (0, 3, 1.3))
    K.prim("cube", "mfl", K.pbr("o_mfl", (.42, .34, .20), .15, coat=.9, col2=(.10, .20, .13), cscale=.8), None, loc=(0, 4, -.05), scale=(8, 7, .05), size=2)
    gw = mat("o_mwl", (.045, .20, .13), .7)
    K.prim("cube", "mwl", gw, None, loc=(0, 5.0, 2.2), scale=(8, .1, 2.4), size=2)
    iv = mat("o_mcl", (.62, .56, .40), .5, coat=.3)
    for i in range(6):
        x = -3.75 + 1.5 * i
        o = V.lathe("col", [(.24, 0), (.24, .10), (.17, .16), (.155, 2.7), (.22, 2.85), (.24, 3.1)], iv, None, n=50)
        o.location = (x, 4.6, 0)
    K.prim("cube", "cor", iv, None, loc=(0, 4.55, 3.2), scale=(8, .28, .16), size=2, bevel=.03)
    for i in range(3):
        x = -1.5 + 1.5 * i + .0
        K.prim("cube", "frm", O.GOLD(), None, loc=(x, 4.88, 1.55), scale=(.42, .03, .52), size=2, bevel=.02)
        K.prim("cube", "frm", mat("o_fp%d" % i, ((.36, .17, .06), (.62, .40, .10), (.10, .30, .24))[i], .7), None, loc=(x, 4.84, 1.55), scale=(.35, .02, .45), size=2)
    U.lamplight(1.1 * k, (0, 1.9, 1.2))


def showcase(x=.42, y=1.9):
    """The pillar, the bell, the stone."""
    V.lathe("plr", [(0, 0), (.27, 0), (.27, .07), (.20, .11), (.19, .82), (.25, .87), (.25, .93), (0, .93)], mat("o_mcl", (.62, .56, .40), .5, coat=.3), None, n=60).location = (x, y, 0)
    s = K.prim("ico_sphere", "stn", K.pbr("o_urk2", (.045, .036, .02), .35, coat=.7, bump=1.6, bscale=5, col2=(.42, .24, .03), cscale=5), None, loc=(x, y, 1.06), scale=(.16, .12, .12), subdivisions=5)
    g_ = V.lathe("bel", [(.235, 0), (.235, .26), (.19, .40), (.10, .47), (0, .485)], K.pbr("o_gls", (.75, .95, .82), .03, coat=1., alpha=.16), None, n=70)
    g_.location = (x, y, .935)
    kb = K.prim("uv_sphere", "bel", O.BRASS(), g_, loc=(0, 0, .505), radius=.025)
    K.light("POINT", (x - .1, y - .35, 1.75), 7, (1, .82, .5), .05)
    return s, g_


def s_museum(S, T):
    """And there is a piece of Oklo in a museum in Vienna; you can see it! Ziad beside the bell with the black stone, a warm lamp; people of clay and paper stroll behind."""
    museum()
    s, g_ = showcase()
    z = P.ziad((-.42, 2.0, 0), .35)
    F_ = [CO.folk(k, (x, 3.6, .02), 0, .95) for k, x in (("lady", -1.7), ("expert1", 1.6))]

    def anim(t, lt, u):
        s.rotation_euler.z = .4 * lt
        for i, f in enumerate(F_):
            f.R.location.x = (-1.9 + .9 * lt * .5) if i == 0 else (1.9 - .8 * lt * .5)
            f.pose(t, look=(.4 * (-1) ** i, 0), nod=.05 * math.sin(2 * lt), bob=.02)
        k = ease(seg(u, .10, .32))
        zi(T, t, z, (lerp(.38, .56, k), -.28, lerp(1.0, 1.20, k), -.4, .7), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.5, .1, seg(u, .4, .6)), pitch=.05, brows=.6, blink=lt - 1.2)
        cam((lerp(-.75, .30, ease(u)), lerp(-1.0, -.55, u), lerp(1.25, 1.35, u)), (lerp(-.08, .08, u), 2.0, 1.22), 21, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_taste(S, T):
    """And can I taste it? The other side of the bell: Burghi's face, big through the glass, napkin on, knife and fork up; mist of his breath."""
    museum(.95)
    s, g_ = showcase(.10, 1.25)
    b = U.burghi("chef")
    CT = []
    for q in (-1, 1):
        e_ = K.empty("ctl", (0, 0, 0))
        K.tube("ctl", [(0, 0, -.14), (0, 0, .05)], .010, O.BRASS(), e_)
        if q < 0:
            K.prim("cube", "ctl", O.BRASS(), e_, loc=(0, 0, .13), scale=(.018, .003, .09), size=2, bevel=.002)
        else:
            for x in (-.022, 0, .022):
                K.tube("ctl", [(x, 0, .05), (x, 0, .15)], .005, O.BRASS(), e_)
            K.tube("ctl", [(-.025, 0, .05), (.025, 0, .05)], .007, O.BRASS(), e_)
        CT.append(e_)

    def anim(t, lt, u):
        s.rotation_euler.z = .4 * lt
        k = ease(seg(u, .05, .35))
        for i, e_ in enumerate(CT):
            q = (-1, 1)[i]
            e_.location, e_.rotation_euler = (.02 + q * .50, 1.35, 1.18 + .04 * math.sin(7 * lt + i * PI)), (0, q * .15, 0)
        bu(T, t, lt, b, .02, lerp(2.2, 1.85, k), .0, look=(.1, -.5), brow=.8, wide=.7 * k, tilt=.07 * math.sin(3 * lt), arms=(1.9, 1.9), blink=lt - .9)
        cam((lerp(.45, -.12, ease(u)), lerp(-.55, -.25, u), lerp(1.15, 1.25, u)), (.03, 1.6, 1.22), 22, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_no(S, T):
    """No Burghi! No! Ziad pulls him away by the wheel... he holds on to the pillar and is as long as his spring; the bell wobbles; stands."""
    museum()
    s, g_ = showcase(.78, 1.95)
    b = U.burghi("chef")
    z = P.ziad((-.72, 1.95, 0), .75)

    def anim(t, lt, u):
        k = abs(math.sin(3.6 * lt))
        w_ = .06 * math.sin(16 * lt) * math.exp(-3 * max(0, u - .6)) * (u > .3)
        g_.rotation_euler = (0, w_, 0)
        x = lerp(.28, .02, ease(u)) + .06 * k
        zi(T, t, z, (.46, -.34 - .04 * k, 1.05, -.3, .6), (.20, -.46, 1.0, -.3, .6), 1, yaw=.5, brows=-.4, blink=lt - .8)
        bu(T, t, lt, b, x, 1.80, .5, z=.03 * k, look=(.8, -.1), brow=-.8, wide=.8, tilt=.30 * (1 - .4 * k), arms=(1.7, 1.9), blink=lt - .5)
        cam((lerp(-.45, .25, u), lerp(-1.1, -.90, u), lerp(1.05, 1.22, u)), (.02, 1.9, 1.05), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim
