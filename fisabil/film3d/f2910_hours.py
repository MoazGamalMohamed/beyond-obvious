"""FILM 29, scene 10: a restaurant with opening hours: open for half an hour, closed for two and a half.

Lines: 0 Z then the rock cools, the water comes back, and it lights up again! | 1 B a restaurant that opens and closes by itself! | 2 Z open half an hour; closed two hours and a half | 3 B these are the hours of my dreams! | 4 Z we know it from a gas that stayed locked in a piece the size of a lentil | 5 B a lentil that keeps appointments... and I forget my own birthday! | 6 Z and how many years did this restaurant stay open? | 7 B a year? ten years? | 8 Z hundreds of thousands of years! | 9 B and without one day off!"""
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
import f2907_gather as E9
import f2908_recipe as E8
import f2909_spark as EB
SOURCES = [(0, 0, "Scientific American"), (2, 2, "Scientific American"), (4, 4, "Scientific American"), (8, 8, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_geyser)), dict(t0=w(0) - .3, f=live(s_again)), dict(t0=w(1) - .3, f=live(s_itself)), dict(t0=w(2) - .3, f=live(s_hours)), dict(t0=w(3) - .3, f=live(s_dream)), dict(t0=w(4) - .3, f=live(s_lentil)),
            dict(t0=w(5) - .3, f=live(s_birthday)), dict(t0=w(6) - .3, f=live(s_howmany)), dict(t0=w(7) - .3, f=live(s_ten)), dict(t0=w(8) - .3, f=live(s_hundreds)), dict(t0=w(9) - .3, f=live(s_noday))]


def s_geyser(S, T):
    """The young land of the old world: three basins in a row spout warm water one after the other, high, like clockwork; Burghi flies on the third."""
    P.air("dusk27", 1., (0, 3, 1.3))
    q = random.Random(2)
    n = 120
    a, b_ = np.meshgrid(np.linspace(-14, 14, n), np.linspace(-4, 26, n))
    z = .10 * CO.noise(a, b_, 3) + .8 * np.clip((b_ - 9) / 9, 0, 1) * (1 + CO.noise(.4 * a, .4 * b_, 5))
    K.mesh("gnd", np.stack([a, b_, z - .06], -1).reshape(-1, 3), U.grid(n, n), K.pbr("o_gnd", (.42, .20, .075), .9, bump=.9, bscale=5, col2=(.52, .33, .13), cscale=.8), None)
    F_ = []
    for i, (x, y) in enumerate(((-1.45, 3.1), (.10, 3.6), (1.45, 2.7))):
        for j, (c, r) in enumerate((((.62, .34, .08), .64), ((.50, .42, .14), .52), ((.05, .36, .27), .40))):
            K.prim("cylinder", "bsn", K.pbr("o_bs%d" % j, c, .25, coat=.8, bump=.4, bscale=9), None, loc=(x, y, .03 + .012 * j), radius=r, depth=.05, vertices=80, bevel=.02)
        F_.append((W.Dots(520, (.62, .95, .80), .35, "gys%d" % i), x, y, np.random.default_rng(i).random((520, 4))))
    b = U.burghi("chef")

    def anim(t, lt, u):
        hh = []
        for i, (d, x, y, Q_) in enumerate(F_):
            k = math.sin(PI * seg(u, .04 + .24 * i, .52 + .24 * i)) ** .5 if 0 < seg(u, .04 + .24 * i, .52 + .24 * i) < 1 else 0.
            hh.append(k)
            c = (Q_[:, 0] + 1.1 * t) % 1
            r = (.05 + .34 * c * c) * Q_[:, 1]
            d.set(np.column_stack([x + r * np.cos(6.28 * Q_[:, 2]), y + r * np.sin(6.28 * Q_[:, 2]), .06 + 2.3 * k * (1 - (1.25 * c - .85) ** 2 / .7225) * (.7 + .3 * Q_[:, 3])]), .036 * k * (.4 + Q_[:, 3]))
        k = hh[2]
        bu(T, t, lt, b, 1.45, 2.55, .4, z=1.35 * k, look=(-.3, -.5 * k), wide=.4 + .6 * k, brow=.5, tilt=.16 * math.sin(7 * lt) * k, arms=(1.5 + 1.1 * k, 1.5 + 1.1 * k), blink=lt - .7)
        cam((lerp(-1.4, .55, ease(u)), lerp(-1.5, -1.0, u), lerp(.55, 1.05, u)), (lerp(-.5, .55, ease(u)), 3.0, lerp(1.05, 1.25, u)), 18, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_again(S, T):
    """Then the rock cools, the water comes back, and it lights up again! In the cut rock: black; blue drops trickle into the lens; it glows up, gold; and Ziad warms his hands on it."""
    E4.cutrock(.85)
    o = U.Ore((.45, 2.85, 1.30), 1.35, .50, 4, 110)
    z = P.ziad((-.95, 1.95, 0), -.70)

    def anim(t, lt, u):
        p = ease(seg(u, .60, .85))
        o.set(t, p, seg(u, .08, .30) * (1 - .8 * p), .8 * p)
        zi(T, t, z, (.26, -.44, lerp(.98, 1.18, p), -.3, .8), (-.10, -.46, lerp(.96, 1.16, p), -.3, .8), 1, yaw=lerp(.2, .35, p), pitch=.05, brows=lerp(.1, .9, p), blink=lt - 1.4)
        cam((lerp(.90, .10, ease(u)), lerp(-1.0, -.60, u), lerp(1.70, 1.25, u)), (lerp(.35, -.05, u), 2.4, 1.25), 20, roll=lerp(.05, -.05, u))
        return {}
    return anim


def door(par=None, loc=(0, 0, 0), s=1.):
    """The restaurant door of stone and green wood with a small window, a bell and a two-sided sign. Returns (leaf, bell, sign holder)."""
    E = K.empty("rdr", loc, par)
    E.scale = (s,) * 3
    st = [K.pbr("o_st%d" % i, c, .92, bump=1., bscale=9) for i, c in enumerate(((.33, .22, .11), (.22, .20, .12), (.40, .29, .15), (.17, .16, .10)))]
    for q in (-1, 1):
        for j in range(8):
            K.prim("cube", "rdf", st[(j + (q > 0)) % 4], E, loc=(q * .60, 0, .115 + .23 * j), rot=(0, 0, .03 * (-1) ** j), scale=(.13, .16, .108), size=2, bevel=.03)
    for i in range(9):
        a = PI * (i + .5) / 9
        K.prim("cube", "rdf", st[i % 4], E, loc=(.60 * math.cos(a), 0, 1.84 + .42 * math.sin(a)), rot=(0, PI / 2 - a, 0), scale=(.105, .16, .13), size=2, bevel=.03)
    H = K.empty("rdh", (-.46, 0, 0), E)
    gw = mat("o_gw", (.045, .24, .15), .35, coat=.6)
    n = 40
    x = np.linspace(-.46, .46, n)
    top = 1.84 + .29 * np.sqrt(np.clip(1 - (x / .47) ** 2, 0, 1))
    o = K.mesh("rdl", np.concatenate([np.column_stack([x + .46, 0 * x, 0 * x]), np.column_stack([x + .46, 0 * x, top])]), U.grid(n, 2), gw, H)
    o.modifiers.new("t", "SOLIDIFY").thickness = .06
    for i in range(1, 6):
        K.prim("cube", "rdl", O.WOOD(1), H, loc=(.153 * i, -.035, .92), scale=(.004, .006, .86), size=2)
    for zz in (.35, 1.55):
        K.prim("cube", "rdl", O.BRASS(), H, loc=(.30, -.045, zz), scale=(.30, .010, .022), size=2, bevel=.006)
    K.prim("uv_sphere", "rdl", O.BRASS(), H, loc=(.84, -.075, .95), radius=.035, segments=30, ring_count=20)
    G_ = K.empty("rsg", (.46, -.12, 1.42), H)
    K.tube("rsg", [(-.17, 0, -.11), (0, 0, .02), (.17, 0, -.11)], .006, O.BRASS(), G_)
    F = K.empty("rsf", (0, 0, -.22), G_)
    U.sign("s29_open.png", .46, .20, F, (0, -.016, 0))
    U.sign("s29_shut.png", .46, .20, F, (0, .016, 0), rot=(0, 0, PI))
    B = K.empty("rbl", (.30, -.16, 1.98), E)
    V.lathe("rbl", [(.085, -.11), (.075, -.08), (.05, 0), (.02, .03), (0, .035)], O.GOLD(), B, n=40)
    K.prim("uv_sphere", "rbl", O.BRASS(), B, loc=(0, 0, -.12), radius=.022)
    return H, B, F


def s_itself(S, T):
    """A restaurant that opens and closes by itself! The door in the rock swings open, light and steam, the sign turns; shuts; opens; Burghi runs after it with his tray, always too late."""
    E7.rock(2.7, .9, (0, 2.4, 1.1))
    H, B, F = door(None, (.35, 2.35, 0), 1.0)
    l = K.light("AREA", (.35, 2.62, 1.0), 0, (1, .60, .18), .9, (.2, 0, .9))
    U.lamplight(.7, (0, 1.8, 1.2))
    b = U.burghi("chef")
    bk = K.prim("cube", "blk", K.pbr("o_gin", (.12, .05, .01), .9, emit=(1, .42, .06), es=.5), None, loc=(.35, 2.72, .95), scale=(.47, .02, .95), size=2)

    def anim(t, lt, u):
        o = max(math.sin(PI * seg(u, .10, .42)), math.sin(PI * seg(u, .58, 1.12)))
        o = min(1, 1.6 * o)
        H.rotation_euler.z = -1.75 * o
        F.rotation_euler.z = PI * (1 - ease(o))
        l.data.energy = 60 * o
        B.rotation_euler.y = .55 * math.sin(22 * t) * (0 < o < 1)
        k = seg(u, .12, .42) - seg(u, .44, .55) * .5 + .4 * seg(u, .62, .95)
        bu(T, t, lt, b, lerp(-1.05, -.25, k), 1.60, lerp(-.8, .3, u), look=(.8, .1), brow=lerp(.6, -.5, seg(u, .4, .5) * (1 - seg(u, .6, .7))), wide=.5, tilt=.10 * math.sin(9 * lt), arms=(1.3, 1.9), blink=lt - .4)
        cam((lerp(-.75, .30, ease(u)), lerp(-1.15, -.85, u), lerp(1.0, 1.30, u)), (lerp(.0, .10, u), 2.0, 1.12), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_hours(S, T):
    """Open half an hour; closed two hours and a half. A clock as big as a millstone lies upright in the rock: a gold slice of half an hour, the rest dark; the hand sweeps; the ore behind it glows only in the slice. Ziad hangs from the hand."""
    E4.cutrock(.75)
    C_ = K.empty("clk", (.28, 2.35, 1.30))
    K.prim("cylinder", "clk", mat("o_cf", (.045, .20, .13), .35, coat=.6), C_, rot=(PI / 2, 0, 0), radius=.88, depth=.08, vertices=120, bevel=.02)
    K.prim("torus", "clk", O.BRASS(), C_, loc=(0, -.03, 0), rot=(PI / 2, 0, 0), major_radius=.88, minor_radius=.035, major_segments=120)
    gm = K.pbr("o_gsl", (.75, .40, .06), .35, coat=.6, emit=(1, .45, .05), es=.3)
    n = 40                                     # three hours round: half an hour = one sixth
    a = np.linspace(0, PI / 3, n)
    pts = np.concatenate([[[0, 0, 0]], np.column_stack([.80 * np.sin(a), 0 * a, .80 * np.cos(a)])])
    o = K.mesh("slc", pts, [(0, i, i + 1) for i in range(1, n)], gm, C_)
    o.location = (0, -.052, 0)
    for i in range(6):
        t_ = PI / 3 * i
        K.prim("cube", "clk", O.IVOR(), C_, loc=(.76 * math.sin(t_), -.052, .76 * math.cos(t_)), rot=(0, t_, 0), scale=(.016, .010, .07), size=2, bevel=.004)
    H = K.empty("clh", (0, -.09, 0), C_)
    K.prim("cube", "clh", O.GOLD(), H, loc=(0, 0, .33), scale=(.024, .012, .40), size=2, bevel=.008)
    V.lathe("clh", [(0, .10), (.055, 0), (0, 0)], O.GOLD(), H, n=30).location = (0, 0, .72)
    K.prim("cylinder", "clh", O.BRASS(), H, rot=(PI / 2, 0, 0), radius=.06, depth=.06, vertices=40, bevel=.01)
    R_ = U.Ore((.28, 2.95, 2.45), 1.2, .28, 6, 60, 3.6)
    z = P.ziad((-1.02, 1.85, 0), .40)

    def anim(t, lt, u):
        h = 2 * PI * (ease(seg(u, .06, .34)) / 6 + 5 / 6 * ease(seg(u, .46, .97)))
        H.rotation_euler.y = h
        on = .0 < h < PI / 3 + .02 or h > 2 * PI - .02
        k = seg(u, .06, .12) * (1 - seg(u, .44, .50))
        U.ES(gm, .25 + 1.6 * k)
        R_.set(t, k, 0, k)
        zi(T, t, z, (lerp(.42, .55, k), -.38, lerp(1.10, 1.35, k), -.8, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.40, brows=.5, blink=lt - 1.1)
        cam((lerp(-.80, .20, ease(u)), lerp(-1.15, -.80, u), lerp(1.15, 1.40, u)), (lerp(-.25, -.05, u), 2.0, 1.32), 20, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_dream(S, T):
    """These are the hours of my dreams! He lies in a hammock between two stalactites with the sign "closed" on his belly, sun glasses; swings."""
    E7.rock(2.9, .8, (0, 2.4, 1.1))
    U.lamplight(.9, (0, 1.7, 1.1))
    HM = K.empty("hmk", (0, 1.75, 2.35))
    n, m = 60, 20
    a, c = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, m))
    o = K.mesh("hmk", np.stack([1.15 * a, .34 * c * (1 - .72 * a ** 4), -1.62 + .62 * a * a + .14 * c * c], -1).reshape(-1, 3), U.grid(n, m), K.pbr("o_hmk", (.62, .33, .07), .85, bump=.8, bscale=40, col2=(.05, .26, .17), cscale=1.4), HM)
    o.modifiers.new("t", "SOLIDIFY").thickness = .015
    for s in (-1, 1):
        for q in (-.25, 0, .25):
            K.tube("hmk", [(s * 1.14, q * .35, -1.0), (s * 1.6, 0, -.1)], .009, O.WOOD(1), HM)
    b = U.burghi("chef")
    b.parent = HM
    for s in (-1, 1):
        K.prim("uv_sphere", "sgl", G.INK(), b, loc=(s * .115, -.29, 1.40), scale=(.115, .05, .095), segments=40, ring_count=24)
    K.tube("sgl", [(-.03, -.32, 1.42), (.03, -.32, 1.42)], .012, O.GOLD(), b)
    U.sign("s29_shut.png", .34, .15, HM, (-.10, -.44, -1.13), rot=(-.35, 0, 0))

    def anim(t, lt, u):
        s = .16 * math.sin(2.1 * lt + .5)
        HM.rotation_euler = (.6 * s, 0, 0)
        bu(T, t, lt, b, .0, 0, 0, z=-1.72, look=(0, 0), brow=.5, wide=0, tilt=0, arms=(.5, 2.2), blink=9)
        b.rotation_euler = (-.5, .0, 0)
        cam((lerp(.75, -.30, ease(u)), lerp(-1.25, -.85, u), lerp(.95, 1.35, u)), (.0, 1.7, lerp(1.10, 1.16, u)), 19, roll=.5 * s + lerp(.05, -.05, u))
        return {}
    return anim


def s_lentil(S, T):
    """We know it from a gas that stayed locked in a piece the size of a lentil. On Ziad's flat palm: a small mineral grain; we dive to it; it opens like a glass room and round gold bubbles sit inside behind bars, all with a tiny clock look."""
    P.air("nite27", .55, (0, 2, 1.2))
    U.lamplight(.7, (0, 1.5, 1.2))
    G_ = K.empty("ltl", (.10, 1.35, 1.22))
    gl = K.pbr("o_ltl", (.55, .75, .32), .06, coat=1., alpha=.30)
    K.prim("ico_sphere", "ltl", gl, G_, scale=(.62, .40, .44), subdivisions=2)
    for f in G_.children[0].data.polygons:
        f.use_smooth = False
    q = random.Random(4)
    P_ = []
    for i in range(26):
        p = Vector((q.uniform(-.44, .44), q.uniform(-.20, .20), q.uniform(-.28, .28)))
        if (p.x / .5) ** 2 + (p.y / .28) ** 2 + (p.z / .34) ** 2 > 1:
            continue
        b_ = K.prim("uv_sphere", "gsb", K.pbr("o_gsb", (.95, .55, .10), .15, coat=1., emit=(1, .45, .06), es=.9), G_, loc=p, radius=q.uniform(.035, .065), segments=30, ring_count=20)
        P_.append((b_, p, q.uniform(0, 6)))
    z = P.ziad((-.55, 2.55, 0), .15)
    l = K.light("POINT", (.1, .75, 1.6), 9, (1, .8, .5), .2)

    def anim(t, lt, u):
        k = ease(seg(u, .10, .45))
        s = lerp(.10, 1., k)
        G_.scale = (s,) * 3
        G_.rotation_euler = (.12 * math.sin(.9 * t), .10 * math.sin(1.1 * t), lerp(-1.2, .3, u))
        G_.location = (lerp(-.17, .28, k), lerp(2.09, 1.35, k), lerp(1.32, 1.24, k))
        for b_, p, f in P_:
            b_.location = p + Vector((.02 * math.sin(3 * t + f), .02 * math.cos(2.6 * t + f), .02 * math.sin(2.2 * t + 2 * f)))
        zi(T, t, z, (.38, -.46, 1.22, -.1, 1.4), (-.30, -.19, .98, 1.05, .35), 1, yaw=.25, pitch=.10, brows=.6, blink=lt - 1.2)
        cam((lerp(.45, -.15, ease(u)), lerp(.40, -.55, ease(seg(u, .0, .45))), lerp(1.50, 1.30, u)), (lerp(-.25, .02, k), 2.0, 1.28), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_birthday(S, T):
    """A lentil that keeps appointments... and I forget my own birthday! A cake with one candle that has burnt down to nothing, party hat over the chef's hat, cobwebs; he blows: too late."""
    P.kitchen(.75, win=None)
    P.table(.1, .95, .63)
    c = U.Cake(.30, .14, 30, (.42, .95, .665))
    cd = K.prim("cylinder", "cnd", O.IVOR(), None, loc=(.42, .95, .83), radius=.018, depth=.10, vertices=30)
    fl = K.prim("ico_sphere", "cnf", K.pbr("o_fz", (1, .6, .1), .4, emit=(1, .52, .08), es=6), None, loc=(.42, .95, .92), scale=(.018, .018, .038), subdivisions=3)
    b = U.burghi("chef")
    pc = V.lathe("pcn", [(0, .30), (.115, .0), (.108, .0), (0, .28)], O.GOLD(), b, n=40)
    pc.location = (.16, -.02, 1.86)
    pc.rotation_euler.y = .35
    for i in range(9):
        a0 = .7 * i
        K.tube("cbw", [(.42 + .30 * math.cos(a0), .95 + .30 * math.sin(a0), .67), (.42 + .14 * math.cos(a0 + .3), .95 + .14 * math.sin(a0 + .3), .80), (.42, .95, .87)], .0016, O.IVOR(), None)

    def anim(t, lt, u):
        k = seg(u, .0, .55)
        cd.scale.z, cd.location.z = lerp(1, .1, k), lerp(.83, .785, k)
        fl.location.z = lerp(.915, .81, k)
        fl.scale = (.018, .018, .034 + .008 * math.sin(23 * t)) if u < .58 else (.0001,) * 3
        c.E.rotation_euler.z = .3 * t
        n = math.sin(PI * seg(u, .58, .78))
        bu(T, t, lt, b, -.25, 1.55, .35, look=(.8, -.5 + .7 * seg(u, .8, .95)), brow=lerp(.2, -1, u), wide=.4, tilt=.10 * n - .08 * seg(u, .8, 1), arms=(1.0, 1.3 - .5 * seg(u, .7, .95)), blink=lt - .8)
        cam((lerp(.55, -.20, u), lerp(-.95, -.65, u), lerp(1.05, 1.32, u)), (.05, 1.4, 1.18), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_howmany(S, T):
    """And how many years did this restaurant stay open? Ziad on the door step, a huge book of guests on his arm; its pages blow away one by one past us."""
    E7.rock(2.7, .9, (0, 2.4, 1.1))
    H, B, F = door(None, (.55, 2.35, 0), 1.0)
    H.rotation_euler.z = -.0
    U.lamplight(.95, (0, 1.8, 1.2))
    z = P.ziad((-.35, 1.65, 0), .15)
    E, L_ = U.book((0, 0, 0), .42, ())
    pp = mat("o_pp", (.72, .62, .40), .8)
    n = 8
    a, c = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n))
    PG = []
    for i in range(16):
        o = K.mesh("pgs", np.stack([.13 * a, .02 * np.sin(2.5 * a + c), .17 * c], -1).reshape(-1, 3), U.grid(n, n), pp, None)
        o.modifiers.new("t", "SOLIDIFY").thickness = .002
        PG.append(o)

    def anim(t, lt, u):
        E.location, E.rotation_euler = (.02, 1.20, 1.10 + .01 * math.sin(3 * t)), (-.55, 0, .12)
        L_.rotation_euler.z = -PI * ((1.8 * lt) % 1)
        for i, o in enumerate(PG):
            k = (.55 * lt - i / 16) % 1
            o.location = (.1 + 2.2 * k + .15 * math.sin(7 * k + i), 1.25 - 1.5 * k, 1.25 + .7 * k + .2 * math.sin(6 * k + 2 * i))
            o.rotation_euler = (4 * k + i, 5 * k, 3 * k + 2 * i)
            o.scale = (min(1, 8 * k),) * 3
        zi(T, t, z, (.24, -.40, 1.02, -.1, 1.2), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.3, .0, seg(u, .35, .55)), pitch=lerp(.18, .0, seg(u, .35, .55)), brows=.7, blink=lt - .8)
        cam((lerp(-.55, .15, u), lerp(-.85, -.60, u), 1.42), (.0, 1.7, 1.26), 21, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_ten(S, T):
    """A year? Ten years? The chef counts on an abacus of raisins: slides one; then ten; looks up at a shadow growing: the frame of the abacus goes on up without an end."""
    P.kitchen(.7, win=None)
    b = U.burghi("chef")
    A_ = K.empty("abc", (.42, 1.15, .62))
    for x in (-.36, .36):
        K.prim("cube", "abc", O.WOOD(0), A_, loc=(x, 0, 2.2), scale=(.025, .03, 2.2), size=2, bevel=.008)
    R_ = []
    for j in range(24):
        K.tube("abc", [(-.36, 0, .10 + .18 * j), (.36, 0, .10 + .18 * j)], .007, O.BRASS(), A_)
        for i in range(7):
            e_, m = U.raisin(A_, .46, (0, 0, .10 + .18 * j), i + j)
            R_.append((e_, i, j))

    def anim(t, lt, u):
        for e_, i, j in R_:
            k = seg(u, .10, .18) if (j == 1 and i == 0) else seg(u, .38 + .012 * (i + 7 * j), .44 + .012 * (i + 7 * j)) if j > 1 else 0
            e_.location.x = -.30 + .065 * i + .19 * ease(k)
            e_.rotation_euler.y = 3 * k
        h = ease(seg(u, .60, .95))
        bu(T, t, lt, b, -.42, 1.45, .45, look=(.8, lerp(-.3, .9, h)), brow=lerp(.3, -.8, h), wide=.3 + .7 * h, tilt=-.10 * h, arms=(1.0, 1.5 + .25 * math.sin(9 * lt) * (u < .6)), blink=lt - .9)
        cam((lerp(-.55, .15, u), lerp(-.80, -1.10, u), lerp(1.10, .80, u)), (.0, 1.4, lerp(1.12, 1.42, h)), 20, roll=lerp(-.04, .06, u))
        return {}
    return anim


def s_hundreds(S, T):
    """Hundreds of thousands of years! Seen from high above: day and night race over the old land, the lens under the ground blinks and blinks like a heart; hills wear down, the river moves, the restaurant blinks on."""
    P.air("dusk27", .8, (0, 3, 1.2))
    n, h = 130, 60
    a, b_ = np.meshgrid(np.linspace(-7, 7, n), np.linspace(2.6, 12, h))
    N1, N2 = CO.noise(.55 * a, .55 * b_, 2), CO.noise(.55 * a + 7, .55 * b_, 9)
    top = K.mesh("lnd", np.zeros((n * h, 3)), U.grid(n, h), K.pbr("o_gnd", (.42, .20, .075), .9, bump=.9, bscale=5, col2=(.52, .33, .13), cscale=.8), None)
    fr = [K.mesh("frt", np.zeros((n * 2, 3)), U.grid(n, 2), K.pbr("o_ly%d" % j, c, .9, bump=.8, bscale=7), None) for j, c in enumerate(((.42, .20, .075), (.25, .21, .12), (.36, .17, .06), (.14, .17, .12), (.30, .22, .11)))]
    o = U.Ore((0, 2.55, .35), 1.15, .30, 8, 60, 1.2)
    sn = K.light("SUN", (0, 0, 9), 3, (1, .80, .52), .05, (0, 1, 0))
    x = a[0]

    def anim(t, lt, u):
        f = ease(u)
        hh = lerp(1.0, .45, f) * (N1 * (1 - f) + N2 * f) * np.clip((b_ - 2.4) / 3, .12, 1)
        A.put(top, np.stack([a, b_, 1.15 + .75 * hh], -1).reshape(-1, 3))
        z0 = 1.15 + .75 * hh[0]
        for j, m in enumerate(fr):
            hi = z0 if j == 0 else 1.0 - .45 * (j - 1) + .10 * np.sin(.9 * x + j)
            lo = 1.0 - .45 * j + .10 * np.sin(.9 * x + j + 1) if j < 4 else 0 * x - 1.6
            A.put(m, np.concatenate([np.column_stack([x, 0 * x + 2.6, lo]), np.column_stack([x, 0 * x + 2.6, hi])]))
        p = U.cycle(lt, .5, .42)
        o.set(t, p, 1 - p, p)
        d = 2 * PI * 2.2 * lt / 1.4
        sn.data.energy = 3.2 * max(.04, math.sin(d) * .5 + .5)
        sn.rotation_euler = (.75, lerp(-1.0, 1.0, (d / (2 * PI)) % 1), 0)
        cam((lerp(-1.3, .8, ease(u)), lerp(-2.2, -1.1, u), lerp(2.6, 1.55, u)), (lerp(-.2, .0, u), 3.0, lerp(.75, .72, u)), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_noday(S, T):
    """And without one day off! The chef with a grey-white beard to the floor and cobwebs, at the stone oven, still stirring; pats the oven: a hero."""
    E8.cavekitchen(.95, False)
    ov = U.Oven((.62, 2.0, 0), 1.35, -.35, 5, 26)
    b = U.burghi("chef")
    m = K.pbr("o_brd", (.70, .66, .54), .85, bump=1.4, bscale=26, sss=.3)
    bd = K.empty("brd", (0, 0, 0))
    q = random.Random(2)
    for i in range(17):
        a = -1 + 2 * i / 16
        L_ = 1.05 * (1 - .45 * abs(a) ** 1.6)
        K.tube("brd", [(.17 * a, -.02 * (1 - a * a), 0), (.20 * a, -.10 - .03 * (i % 2), -.35 * L_), (.16 * a + .02 * math.sin(3 * i), -.07, -.75 * L_), (.10 * a + .03 * math.sin(5 * i), -.10, -1.0 * L_)], .030, m, bd, [1, 1.2, .9, .3])

    def anim(t, lt, u):
        ov.heat(.45 + .55 * U.cycle(lt + .3, .5, 1.1))
        s = .02 * math.sin(3 * lt)
        x = -.42
        bu(T, t, lt, b, x, 1.55, .25, look=(.8, -.1), brow=-.3 + .8 * seg(u, .5, .7), wide=.15, tilt=.05 + s, arms=(1.1, 1.65 + .16 * math.sin(10 * lt) * (u > .45)), blink=lt - .8)
        bd.location, bd.rotation_euler = (x + .02, 1.27, 1.21), (.06 * math.sin(2.1 * lt), s, .25)
        cam((lerp(.55, -.15, ease(u)), lerp(-1.05, -.70, u), lerp(.95, 1.25, u)), (.05, 1.6, lerp(1.0, 1.08, u)), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim
