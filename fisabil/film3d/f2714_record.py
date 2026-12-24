"""FILM 27, scene 14: the record. A counter stops; a crab band; the longest flight ever tracked; maybe by mistake; and a stomach that comes home."""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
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
PI = math.pi
SOURCES = [(0, 0, "USGS"), (1, 1, "USGS"), (3, 3, "CBC"), (5, 5, "CBC"), (7, 7, "USGS")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_count)), dict(t0=w(0) - .3, f=live(s_band)), dict(t0=g(0, .52), f=live(s_line)), dict(t0=w(1) - .3, f=live(s_all)), dict(t0=w(2) - .3, f=live(s_child)), dict(t0=w(3) - .3, f=live(s_lostway)),
            dict(t0=w(4) - .3, f=live(s_smash)), dict(t0=w(5) - .3, f=live(s_know)), dict(t0=g(5, .50), f=live(s_road)), dict(t0=w(6) - .3, f=live(s_market)), dict(t0=g(6, .58), f=live(s_prize)), dict(t0=w(7) - .3, f=live(s_eats)),
            dict(t0=g(7, .40), f=live(s_grows)), dict(t0=w(8) - .3, f=live(s_bag))]


def band(n=5, y=1.6, z=0., s=1.):
    """A brass band of crabs. f(t)."""
    import aqua as AQ
    L_ = []
    for i in range(n):
        c, mv = AQ.crab(None, ((.62, .20, .05), (.70, .32, .06), (.46, .12, .03))[i % 3], s)
        x = (i - (n - 1) / 2) * .46 * s
        c.location = (x, y + .10 * abs(i - (n - 1) / 2), z)
        k = i % 3
        if k == 0:
            H = K.empty("tru", (0, -.13, .115), c)
            H.rotation_euler.x = 1.25
            V.lathe("tr", [(.008, 0), (.010, .10), (.016, .17), (.034, .22), (.062, .25), (.058, .25), (.03, .21), (.010, .15)], O.GOLD(), H, n=40)
            K.tube("tr", [(0, .0, .03), (0, .045, .05), (0, .045, .12), (0, .0, .14)], .007, O.GOLD(), H)
        elif k == 1:
            H = K.empty("dru", (0, -.20, .085), c)
            K.prim("cylinder", "tr", mat("g_gre2", (.022, .165, .105), .35, coat=.8), H, rot=(PI / 2, 0, 0), radius=.115, depth=.09, vertices=50)
            K.prim("cylinder", "tr", O.IVOR(), H, rot=(PI / 2, 0, 0), radius=.108, depth=.096, vertices=50)
            for q in (-1, 1):
                K.prim("torus", "tr", O.GOLD(), H, loc=(0, q * .045, 0), rot=(PI / 2, 0, 0), major_radius=.113, minor_radius=.008, major_segments=50)
        else:
            H = K.empty("tub", (.03, -.06, .20), c)
            K.tube("tr", [(0, -.05, -.02), (.06, -.02, -.04), (.11, 0, .04), (.09, .02, .13), (.02, .02, .16)], .017, O.GOLD(), H, [.5, .8, 1, 1.2, 1.5])
            e = K.empty("tbb", (.02, .02, .15), H)
            e.rotation_euler = (.5, -.3, 0)
            V.lathe("tr", [(.018, 0), (.030, .04), (.060, .08), (.115, .11), (.110, .112), (.05, .08), (.015, .04)], O.GOLD(), e, n=40)
        K.prim("cylinder", "cap", mat("g_gre2", (.022, .165, .105), .35, coat=.8), c, loc=(0, .01, .185), radius=.055, depth=.05, vertices=30)
        K.prim("cylinder", "cap", O.GOLD(), c, loc=(0, .01, .165), radius=.060, depth=.012, vertices=30)
        L_.append((c, mv, x, i))

    def f(t):
        for c, mv, x, i in L_:
            mv(t, .5 + .5 * math.sin(9 * t + i), 1.2)
            c.location.x = x + .07 * math.sin(3 * t)
            c.location.z = z + .045 * abs(math.sin(6 * t + .4 * i))
    return f


def s_count(S, T):
    """A brass counter on the beach: its number wheels run: ten thousand, twelve thousand, thirteen thousand... click: 13 560 km. (The published figure of the flight.)"""
    P.mudflat("sout27", 1.05, seed=51, snow=False)
    P.sun((-10, 150, 20), 8.)
    E = K.empty("cnt", (0, 1.7, .72))
    K.prim("cube", "ct", O.BRASS(), E, scale=(1.08, .26, .42), size=2, bevel=.09)
    K.prim("cube", "ct", mat("g_gre2", (.022, .165, .105), .35, coat=.8), E, loc=(0, -.245, 0), scale=(.98, .04, .33), size=2, bevel=.03)
    for x in (-.7, .7):
        K.prim("cylinder", "ct", O.WOOD(1), E, loc=(x, 0, -.58), radius=.06, depth=.36, vertices=30)
    m = O.INK() if hasattr(O, "INK") else G.INK()
    WH = []
    for i in range(5):
        x = -.72 + .36 * i
        c = K.empty("whl", (x, -.03, 0), E)
        K.prim("cylinder", "ct", O.IVOR(), c, rot=(0, PI / 2, 0), radius=.275, depth=.29, vertices=80)
        for d in range(10):
            e = K.empty("dg", (0, 0, 0), c)
            e.rotation_euler.x = 2 * PI * d / 10
            V.digits(str(d), m, .21, .004, 0., e, (0, -.279, 0))
        WH.append(c)
        K.prim("cube", "ct", O.BRASS(), E, loc=(x + .18, -.286, 0), scale=(.022, .03, .33), size=2, bevel=.006)
    K.prim("cube", "ct", O.BRASS(), E, loc=(-.90, -.286, 0), scale=(.022, .03, .33), size=2, bevel=.006)
    for z in (-1, 1):
        K.prim("cube", "ct", O.BRASS(), E, loc=(0, -.29, z * .235), scale=(.93, .03, .085), size=2, bevel=.01)
    HD = K.empty("crk", (1.12, 0, 0), E)
    K.tube("ct", [(0, 0, 0), (.12, 0, 0), (.12, 0, .22), (.24, 0, .22)], .022, O.BRASS(), HD)
    K.prim("uv_sphere", "ct", P.RUST(), HD, loc=(.27, 0, .22), radius=.05, segments=30, ring_count=20)

    def anim(t, lt, u):
        k = ease(seg(u, .02, .74))
        v = 13560 * k
        ov = .06 * math.exp(-16 * max(0, u - .74)) * math.sin(70 * max(0, u - .74))
        for i, c in enumerate(WH):
            p = 10 ** (4 - i)
            q = v / p
            fr = q % 1 if i == 4 else max(0, ((v % p) / p - .9) * 10)
            d = int(q) % 10 + (fr if u < .74 else 0)
            c.rotation_euler.x = -2 * PI * d / 10 + ov
        HD.rotation_euler.x = 60 * k
        E.rotation_euler = (0, .015 * math.sin(40 * t) * (u < .74), .10 * math.sin(1.3 * lt))
        cam((lerp(1.5, -.25, u), lerp(-.6, -.35, u), lerp(.55, 1.0, u)), (0, 1.6, lerp(.70, .74, u)), 22, roll=lerp(-.09, .04, u))
        return {}
    return anim


def s_band(S, T):
    """A small brass band of crabs marches in; in front Burghi conducts with a spoon... with a feather: this is the longest flight..."""
    P.mudflat("noon27", 1.05, seed=52, snow=False)
    P.sun((11, 150, 20), 8.)
    f = band(5, 1.35, 0, 1.25)
    b = P.burghi()
    F, _ = P.feather(.42, .04, "buff")

    def anim(t, lt, u):
        f(t)
        s = math.sin(9 * t)
        bu(T, t, lt, b, lerp(-.9, -.75, u), 2.25, .25, z=.02 + .05 * abs(s), look=(.3, -.1), wide=.8, brow=.8, tilt=.12 * s, arms=(2.3 + .35 * s, 2.3 - .35 * s), blink=lt - .9)
        bpy.context.view_layer.update()
        F.location, F.rotation_euler = O.claw(1) + Vector((0, -.03, .02)), (1.1 + .3 * s, 0, -.3)
        cam((lerp(1.7, -.4, u), lerp(-1.0, -.7, u), lerp(.32, .75, u)), (lerp(.2, -.1, u), 1.7, lerp(.55, .62, u)), 19, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_line(S, T):
    """...ever recorded without a stop: the whole globe, the gold line over it from the ice of Alaska to Tasmania, without a gap; a tiny crab band... the bird sits at its end."""
    P.air("nite27", 1.2, (0, 4, 1))
    st = O.stars(500, 141, big=1.2)
    E = G.earth((0, 4.6, 1.2), 2.05, air=None)
    f, at = P.way(E, w=.012)
    K.light("AREA", (-3.4, -1.0, 4.6), 420, (1, .84, .55), 2., (0, 4, 1)).visible_glossy = False
    K.light("AREA", (3.6, .8, 2.4), 150, (.55, 1, .75), 1.6, (0, 4, 1)).visible_glossy = False
    PN = []
    for k in (0., 1.):
        p = at(k)
        e = K.empty("pin", p, E)
        e.rotation_euler = p.to_track_quat("Z", "Y").to_euler()
        K.prim("cylinder", "pn", O.BRASS(), e, loc=(0, 0, .045), radius=.006, depth=.09, vertices=20)
        K.prim("uv_sphere", "pn", P.SAFF() if k else P.RUST(), e, loc=(0, 0, .10), radius=.030, segments=30, ring_count=20)

    def anim(t, lt, u):
        st(t)
        f(ease(seg(u, .0, .80)))
        G.aim(E, lerp(-172, -190, u), lerp(20, 0, u), (0, -1, .12), lerp(-.10, .10, u))
        cam((lerp(-1.2, .6, u), lerp(-1.4, -.9, u), lerp(2.3, 1.2, u)), (0, 4, lerp(1.35, 1.2, u)), 20, roll=lerp(.12, -.05, u))
        return {}
    return anim


def s_all(S, T):
    """Longer than the journey of any animal we know: a podium of drift wood: whale... turtle... below stand a frog, a hen and a toad: small animals look up to the top step, where the thin bird stands and does not understand."""
    P.mudflat("sout27", 1.05, seed=53, snow=False)
    P.sun((-9, 150, 22), 8.)
    P.key(.35, (0, 2, .9))
    import aqua as AQ
    for x, h, w_ in ((0, .62, .42), (-.86, .40, .42), (.86, .28, .42)):
        K.prim("cube", "pod", O.WOOD(1), None, loc=(x, 2.2, h / 2), scale=(w_, .40, h / 2), size=2, bevel=.025)
        K.prim("cube", "pod", P.SAFF(), None, loc=(x, 1.795, h * .55), scale=(w_ * .8, .006, .05), size=2)
    B = P.Bird(1.05, "stand", (0, 2.2, .62), .3)
    F, fm = AQ.fish(None, (.10, .42, .26), (.90, .50, .10), 2.0)
    BW = V.lathe("bwl", [(.02, .0), (.16, .0), (.27, .10), (.31, .26), (.26, .42), (.24, .43), (.25, .41), (.29, .26), (.25, .11), (0, .02)], K.pbr("g_gls", (.80, 1, .88), .02, coat=1., alpha=.16), None, n=60)
    BW.location = (-.86, 2.15, .40)
    K.prim("uv_sphere", "wat", K.pbr("g_wtr", (.10, .50, .36), .02, coat=1., alpha=.35), None, loc=(-.86, 2.15, .62), scale=(.28, .28, .20), segments=50, ring_count=30)
    d = O.duck(.95)
    d.location, d.rotation_euler = (.86, 2.15, .28), (0, 0, -1.9)
    c, mv = AQ.crab(None, (.62, .20, .05), .9)
    c.location = (1.55, 1.7, 0)

    def anim(t, lt, u):
        B.set(t, look=(.3 * math.sin(2 * lt), -.4), yaw=.4 * math.sin(1.4 * lt), brow=-.3, wide=.6, fat=.82, blink=lt - .8, wind=.3)
        F.location, F.rotation_euler = (-.86 + .05 * math.sin(2 * t), 2.12, .63), (0, 0, 0)
        fm(t)
        d.rotation_euler = (0, .06 * math.sin(4 * lt), -1.9 + .2 * math.sin(2 * lt))
        mv(t, 1., 1.3)
        cam((lerp(-1.7, .6, u), lerp(-.95, -.75, u), lerp(.42, 1.0, u)), (0, 2.1, lerp(.82, .80, u)), 20, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_child(S, T):
    """And a child did it! On his first journey! The bird close, with a huge medal of brass round the thin neck; it pulls his head down; plop; Burghi holds his neck up."""
    P.mudflat("dusk27", 1.05, seed=54, snow=False)
    P.sun((10, 150, 22), 8.)
    P.key(.4, (0, 1.6, .8))
    B = P.Bird(1.7, "stand", (.28, 1.6, 0), -.25)
    b = P.burghi()
    M_ = K.empty("mdl", (0, 0, 0))
    K.prim("cylinder", "md", O.GOLD(), M_, rot=(PI / 2, 0, 0), radius=.15, depth=.03, vertices=70, bevel=.008)
    K.prim("torus", "md", O.BRASS(), M_, rot=(PI / 2, 0, 0), major_radius=.135, minor_radius=.012, major_segments=60)
    V.digits("1", G.INK(), .17, .004, 0., M_, (0, -.018, 0))
    o, put = P.ribbon(24, .028, mat("g_gre2", (.022, .165, .105), .35, coat=.8))

    def anim(t, lt, u):
        k = ease(seg(u, .25, .5)) * (1 - .5 * seg(u, .7, .85))
        B.set(t, look=(-.3, -.6 * k), nod=.85 * k, yaw=.1, brow=-.2, wide=.7, fat=.82, blink=lt - 1., wind=.3, crouch=.25 * k)
        bu(T, t, lt, b, -.62, 1.35, .45, z=.02 + .06 * abs(math.sin(5 * lt)), look=(.7, .1), wide=1, brow=.8, tilt=.08 * math.sin(4 * lt), arms=(2.4, 1.9), blink=lt - .8)
        bpy.context.view_layer.update()
        hw = B.B.matrix_world @ Vector((0, float(B.cl[0][50]), float(B.cl[1][50])))
        c = hw + Vector((-.02, -.13, -.38 + .02 * math.sin(6 * lt)))
        M_.location, M_.rotation_euler = c, (0, .10 * math.sin(4 * lt), .1)
        q = np.linspace(-1, 1, 24)
        put(np.column_stack([c.x + .11 * q, c.y + .10 * np.abs(q), c.z + .14 + .24 * np.abs(q) ** 1.2]), (.2, 1, .2))
        cam((lerp(.95, -.35, u), lerp(-.65, -.45, u), lerp(.55, 1.0, u)), (-.10, 1.5, lerp(.90, .88, u)), 20, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_lostway(S, T):
    """And maybe... because he lost his way. Ziad kneels... stands with a map as big as a table cloth, upside down; turns it; turns it again; it folds over his head."""
    P.mudflat("sout27", 1.05, seed=55, snow=False)
    P.sun((-9, 150, 20), 8.)
    P.key(.6, (0, 1.6, 1.))
    z = P.ziad((0, 1.7, 0), 0)
    E = K.empty("map", (0, 0, 0))
    n, m = 60, 40
    X_, Y_ = np.meshgrid(np.linspace(-.46, .46, n), np.linspace(-.30, .30, m))
    o = K.mesh("mp", np.stack([X_, 0 * X_, Y_], -1).reshape(-1, 3), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], K.pbr("g_map", (.62, .48, .26), .8, bump=.3, bscale=20), E)
    q = np.random.default_rng(4)
    lands = [(q.uniform(-.36, .36), q.uniform(-.2, .2), q.uniform(.05, .12), i) for i in range(7)]
    for x, y, r, i in lands:
        a = np.linspace(0, 2 * PI, 40)
        rr = r * (1 + .25 * np.sin(3 * a + i) + .12 * np.sin(5 * a + 2 * i))
        K.mesh("mp", [(x, -.008, y)] + [(x + p * math.cos(b_), -.008, y + .8 * p * math.sin(b_)) for p, b_ in zip(rr, a)], [(0, k + 1, k + 2) for k in range(39)], (mat("g_gre2", (.022, .165, .105), .35, coat=.8), P.RUST())[i % 2], E)
    W.Dots(16, (1, .30, .01), .3, "mln", E).set(np.array([(-.34 + .045 * i, -.010, .16 * math.sin(.5 * i)) for i in range(16)]), .008)

    def anim(t, lt, u):
        r = PI * ease(seg(u, .20, .42)) + PI * ease(seg(u, .62, .84))
        zi(T, t, z, (.40, -.36, 1.16, -.3, .4), (-.40, -.36, 1.16, -.3, .4), 1, yaw=.12 * math.sin(3 * lt), brows=-.4, pitch=.22, lean=.05, tilt=.16 * math.sin(2 * lt), blink=lt - .8)
        E.location, E.rotation_euler = (0, 1.30, 1.14 + .015 * math.sin(3 * lt)), (-.25, r, 0)
        cam((lerp(-1.3, .45, u), lerp(-.75, -.45, u), lerp(1.65, 1.42, u)), (0, 1.6, 1.32), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_smash(S, T):
    """He broke the record of the world... by mistake?! On a plinth stands a big brass one... a glass 1 for the record; Burghi swings round to us and knocks it over with his elbow: crash."""
    P.mudflat("noon27", 1.05, seed=56, snow=False)
    P.sun((9, 150, 20), 8.)
    P.key(.6, (0, 1.6, .9))
    K.prim("cylinder", "pln", O.WOOD(1), None, loc=(.62, 1.6, .33), radius=.24, depth=.66, vertices=60, bevel=.02)
    CU = K.empty("tro", (.62, 1.6, .66))
    V.lathe("tp", [(0, 0), (.13, 0), (.13, .03), (.05, .06), (.035, .16), (.06, .20), (.15, .28), (.19, .42), (.20, .54), (.185, .54), (.17, .42), (.10, .28), (0, .25)], O.GOLD(), CU, n=70)
    for s in (-1, 1):
        K.tube("tp", [(s * .18, 0, .48), (s * .29, 0, .47), (s * .28, 0, .34), (s * .16, 0, .30)], .016, O.GOLD(), CU)
    b = P.burghi()
    q = np.random.default_rng(9).random((60, 4))
    D_ = W.Dots(60, (.80, .62, .30), .2, "snd")

    def anim(t, lt, u):
        h = .46
        k = seg(u, h, h + .20)
        r = lerp(-.9, .25, ease(seg(u, .25, h)))
        bu(T, t, lt, b, -.05, 1.45, r, z=.03, look=(lerp(.6, .0, seg(u, .6, .7)), .1), wide=1, brow=lerp(.5, -1, seg(u, h, h + .1)), tilt=.06 * math.sin(6 * lt), arms=(1.4, 2.2 - .6 * math.exp(-((u - h) / .06) ** 2)), blink=9 if u < .7 else lt - 3)
        CU.location = (lerp(.62, 1.05, k), 1.6 - .25 * k, .66 + .35 * k * (1 - k) - .62 * k ** 2)
        CU.rotation_euler = (.3 * k, lerp(0, 1.75, k) + .10 * math.sin(20 * u) * (k >= 1) * math.exp(-14 * max(0, u - h - .2)), 0)
        j = max(0, u - h - .19) * 3
        a = 2 * PI * q[:, 0]
        D_.set(np.column_stack([1.05 + .5 * j * np.cos(a) * q[:, 1], 1.35 + .5 * j * np.sin(a) * q[:, 1], .05 + 1.0 * j * q[:, 2] - 1.8 * j * j]), .012 * q[:, 3] * (0 < j < .6))
        cam((lerp(-1.0, .40, u), lerp(-.95, -.75, u), lerp(1.25, .95, u)), (.30, 1.5, lerp(.90, .78, u)), 20, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_know(S, T):
    """Maybe. Nobody knows whether it was a mistake: a brass coin... a scale with two pans hangs in the evening air: in one a crooked arrow, in the other a straight one; it swings, and swings, and does not decide."""
    P.mudflat("dusk27", 1.05, seed=57, snow=False)
    P.sun((-8, 150, 14), 8.)
    P.key(.5, (0, 1.6, 1.))
    K.prim("cylinder", "bl", O.WOOD(1), None, loc=(0, 1.7, .06), radius=.34, depth=.12, vertices=60, bevel=.02)
    K.tube("bl", [(0, 1.7, .1), (0, 1.7, 1.62)], .035, O.BRASS(), None, [1.4, .9])
    K.prim("uv_sphere", "bl", O.GOLD(), None, loc=(0, 1.7, 1.68), radius=.07, segments=30, ring_count=20)
    BM = K.empty("bem", (0, 1.7, 1.55))
    K.tube("bl", [(-.72, 0, 0), (-.4, 0, .06), (0, 0, .03), (.4, 0, .06), (.72, 0, 0)], .024, O.BRASS(), BM, [.7, 1, 1.3, 1, .7])
    PA = []
    for s in (-1, 1):
        e = K.empty("pan", (0, 0, 0))
        for i in range(3):
            a = 2.1 * i + .5
            K.tube("bl", [(0, 0, 0), (.24 * math.cos(a), .24 * math.sin(a), -.58)], .005, O.GOLD(), e)
        V.lathe("bl", [(0, -.65), (.15, -.63), (.25, -.58), (.26, -.575), (.24, -.60), (0, -.635)], O.BRASS(), e, n=60)
        m = P.RUST() if s < 0 else mat("g_gre2", (.022, .165, .105), .35, coat=.8)
        pts = [(-.02, 0, -.60), (-.02, 0, -.48), (.07, 0, -.42), (.07, 0, -.33), (-.03, 0, -.27), (-.03, 0, -.20)] if s < 0 else [(0, 0, -.60), (0, 0, -.40), (0, 0, -.20)]
        K.tube("bl", pts, .024, m, e)
        x = pts[-1][0]
        K.prim("cone", "bl", m, e, loc=(x, 0, -.13), radius1=.062, radius2=.001, depth=.13, vertices=30)
        PA.append((e, s))
    B = P.Bird(1.0, "stand", (.0, 2.9, 0), .2)

    def anim(t, lt, u):
        a = .24 * math.sin(2.1 * lt)
        BM.rotation_euler.y = a
        for e, s in PA:
            e.location = (s * .72 * math.cos(a), 1.7, 1.55 - s * .72 * math.sin(a))
            e.rotation_euler = (0, .10 * math.sin(2.1 * lt - 1), .4 * math.sin(.9 * lt))
        B.set(t, look=(0, .3), yaw=.5 * math.sin(2.1 * lt - .4), brow=-.2, wide=.4, fat=.82, wind=.3, blink=lt - 1.)
        cam((lerp(1.5, -.45, u), lerp(-.75, -.55, u), lerp(.65, 1.25, u)), (0, 1.8, lerp(1.0, .98, u)), 20, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_road(S, T):
    """...or a road that others know: from above: the foot prints of the bird on the wet sand; next to them other foot prints join, and more; they all run the same way, over the dune."""
    P.mudflat("dusk27", 1.05, seed=58, snow=False)
    P.sun((6, 150, 14), 9.)
    dk = mat("g_prt", (.045, .026, .014), .2, coat=.6)
    base = K.empty("ft0", (0, 0, -9))
    for a in (-.6, 0, .6):
        K.tube("ft", [(0, 0, 0), (.15 * math.sin(a), .15 * math.cos(a), 0)], .013, dk, base, [1.4, .8]).scale.z = .25
    FT = []
    for l in range(7):
        x0 = (l - 3) * .42
        for i in range(26):
            y = .3 + .26 * i + .1 * (l % 2)
            x = x0 * (1 - .10 * i * (.35 if l != 3 else .2)) + .06 * (1 if i % 2 else -1) + .10 * math.sin(.5 * i + l)
            FT.append((P.clone(base, (x, y, .004), .08 * math.sin(i)), l, i))
    B = P.Bird(1.2, "stand", (0, 4, 0), PI)

    def anim(t, lt, u):
        n = lerp(6, 27, u)
        for e, l, i in FT:
            on = i < n if l == 3 else i < (u - .15 - .06 * abs(l - 3)) * 46
            e.scale = (1 if on else .001,) * 3
        y = .3 + .26 * n
        B.set(t, walk=n / 1., nod=.1, fat=.82, wind=.4)
        B.E.location = (0, y, 0)
        cam((lerp(.9, -.3, u), lerp(-.9, .4, u), lerp(.85, 2.3, u)), (0, lerp(2.4, 4.2, u), lerp(.15, .0, u)), 19, roll=lerp(.12, -.04, u))
        return {}
    return anim


def s_market(S, T):
    """I too got lost yesterday in the market: a flash back: Burghi, tiny, between mountains of melons and lemons and sacks... turns and turns with an empty basket on his arm; everywhere only oranges."""
    P.air("sout27", .9, (0, 1.6, 1))
    K.prim("cube", "flr", O.WOOD(1), None, loc=(0, 3, -.05), scale=(6, 6, .05), size=2)
    q = random.Random(6)
    M_ = (mat("g_ora", (.80, .27, .015), .45, bump=.3, bscale=70, coat=.3), mat("g_lem", (.86, .60, .05), .4, bump=.2, bscale=60, coat=.4), K.pbr("g_mel", (.05, .22, .05), .35, col2=(.16, .36, .09), cscale=6, coat=.5))
    for s in range(9):
        a = lerp(-1.75, 1.75, s / 8)
        cx, cy = 2.05 * math.sin(a), 1.5 + 1.75 * math.cos(a)
        k = s % 3
        r = (.105, .080, .19)[k]
        E = K.empty("stl", (cx, cy, 0))
        E.rotation_euler.z = -a
        K.prim("cube", "st", O.WOOD(0), E, loc=(0, 0, .22), scale=(.42, .30, .22), size=2, bevel=.02)
        n = (5, 6, 3)[k]
        for h in range(n):
            for i in range(n - h):
                for j in range(max(1, (n - h) * 2 // 3)):
                    K.prim("uv_sphere", "fr", M_[k], E, loc=((i - (n - h - 1) / 2) * 2 * r * .97, (j - (max(1, (n - h) * 2 // 3) - 1) / 2) * 2 * r * .9, .44 + r + h * r * 1.65), rot=(q.uniform(0, 3), q.uniform(0, 3), 0), scale=(r, r, r * (1.0 if k != 1 else 1.18)), segments=28, ring_count=18)
        K.mesh("aw", [(-.55, .3, 1.95), (.55, .3, 1.95), (.55, -.45, 1.65), (-.55, -.45, 1.65)], [(0, 1, 2, 3)], (P.SAFF(), mat("g_gre2", (.022, .165, .105), .35, coat=.8), P.RUST())[(s + 1) % 3], E).modifiers.new("s", "SOLIDIFY").thickness = .02
    b = P.burghi()
    P.key(.8, (0, 1.6, .9))

    def anim(t, lt, u):
        bu(T, t, lt, b, .15 * math.sin(2 * lt), 1.45 + .1 * math.cos(2 * lt), .9 * math.sin(3.2 * lt), z=.02, look=(.8 * math.sin(5 * lt), .3), wide=1, brow=-.9, tilt=.08 * math.sin(4 * lt), arms=(1.6, 1.9), blink=lt - .7)
        a = lerp(-.75, .5, u)
        cam((2.3 * math.sin(a), 1.5 - 2.3 * math.cos(a), lerp(1.75, 1.1, u)), (0, 1.9, lerp(.85, .95, u)), 18, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_prize(S, T):
    """So where is my prize? Both claws held out to us, one eyebrow up, very close; a crab lays an old boot... a lemon in them."""
    P.mudflat("mud27", 1.05, seed=59, snow=False)
    P.sun((-8, 150, 20), 8.)
    P.key(.6, (0, 1.3, .9))
    b = P.burghi()
    lm = K.prim("uv_sphere", "lem", mat("g_lem", (.86, .60, .05), .4, bump=.2, bscale=60, coat=.4), None, radius=.075, segments=36, ring_count=24)
    lm.scale.x = 1.25

    def anim(t, lt, u):
        k = seg(u, .55, .72)
        bu(T, t, lt, b, .0, 1.35, .0, z=.02, look=(.1, lerp(.2, -.7, seg(u, .72, .78))), wide=.4, brow=lerp(.9, -.9, seg(u, .72, .80)), tilt=.14, arms=(1.75, 1.75), blink=lt - .9)
        bpy.context.view_layer.update()
        p = (O.claw(-1) + O.claw(1)) / 2 + Vector((-.22, -.03, .07))
        lm.location, lm.rotation_euler = (p.x, p.y, lerp(p.z + 1.5, p.z, k * k) + .10 * math.exp(-10 * max(0, u - .72)) * abs(math.sin(30 * max(0, u - .72)))), (0, 6 * k, .3)
        cam((lerp(.75, -.30, u), lerp(-.35, -.15, u), lerp(1.35, 1.12, u)), (.0, 1.3, .98), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_eats(S, T):
    """And now he eats. The bill goes into the wet sand up to the eyes, comes up with a long worm: slurp; again."""
    P.mudflat("dusk27", 1.05, seed=60, snow=False)
    P.sun((9, 150, 20), 8.)
    P.key(.5, (0, 1.2, .5))
    B = P.Bird(1.6, "stand", (.15, 1.6, 0), .45)
    W_ = P.Worm(.020, .42)

    def anim(t, lt, u):
        p = (1.5 * u) % 1
        d = ease(seg(p, .05, .30)) * (1 - ease(seg(p, .42, .60)))
        B.set(t, look=(0, -.3), nod=.25 + 1.0 * d - .35 * seg(p, .62, .8), crouch=.65 * d, jaw=.8 * (p > .4), fat=.88, brow=.3, wide=.4, wind=.3, blink=9)
        bpy.context.view_layer.update()
        tip = B.H.matrix_world @ Vector((0, -.36, -.005))
        k = seg(p, .62, .92)
        W_.set(t, tuple(tip), (0, .15, -1), (1, 0, 0), max(.001, (1 - k)) if p > .42 else .001)
        cam((lerp(-1.1, .55, u), lerp(-.55, -.35, u), lerp(.42, .72, u)), (.10, 1.2, lerp(.55, .62, u)), 18, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_grows(S, T):
    """...and his stomach, that had grown small, grows again: on the wooden counter: a tiny stomach the size of a nut with two eyes; a clam goes in: it swells; a worm: it swells; it looks down at itself, astonished."""
    P.hall(.85, seed=61)
    P.table(0, 1.4, .60, .8, cloth=False)
    G_ = P.Organ("stomach", (0, 1.35, .62), 1., 0)
    b0 = G_.E.scale.x if hasattr(G_, "E") else 1.
    CM = [P.clam(None, (0, 0, -5), .9, .3, .25) for _ in range(3)]
    P.key(.35, (0, 1.4, .9))
    H = (.18, .42, .66)

    def anim(t, lt, u):
        s = .62
        for q in H:
            k = max(0, u - q)
            s += .30 * (k > 0) * (1 - math.exp(-14 * k) * math.cos(38 * k))
        G_.set(t, look=(.2 * math.sin(3 * lt), lerp(.6, -.5, seg(u, .7, .8))), blink=lt - .6, wide=.8)
        G_.E.scale = (b0 * s,) * 3
        for i, (c, q) in enumerate(zip(CM, H)):
            k = seg(u, q - .13, q)
            c.location = (lerp(.9, .02, k) * (1 if i % 2 else -1), 1.30, .62 + lerp(.9, .42 * s, k) + .5 * k * (1 - k))
            c.scale = (.9 * (1 - .75 * seg(k, .7, 1)),) * 3
            c.rotation_euler = (3 * k, 0, 4 * k)
            for o in O.under(c):
                o.hide_render = not 0 < k < 1
        cam((lerp(.95, -.40, u), lerp(-.35, -.15, u), lerp(1.35, 1.10, u)), (0, 1.35, lerp(.88, .98, u)), 22, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_bag(S, T):
    """His suitcase has come back to him! The tide carries the small leather case with the four corners onto the beach, right before his feet; the lid springs open: two eyes look out, wet and happy; Burghi claps."""
    P.mudflat("noon27", 1.05, seed=62, snow=False)
    P.sun((-10, 150, 20), 8.)
    P.key(.6, (0, 1.6, .7))
    E, f = P.openbag(.85)
    G_ = P.Organ("stomach", (0, .02, .16), .62, 0, E)
    B = P.Bird(1.35, "stand", (.78, 1.75, 0), -.7)
    b = P.burghi()

    def anim(t, lt, u):
        k = ease(seg(u, .02, .40))
        E.location = (lerp(.3, -.02, k), lerp(4.2, 1.15, k), .02 + .03 * abs(math.sin(5 * lt)) * (1 - k))
        E.rotation_euler = (0, .06 * math.sin(4 * lt) * (1 - k), lerp(.9, .05, k))
        o = ease(seg(u, .44, .56))
        f(o)
        G_.set(t, look=(.5 * math.sin(3 * lt), .2), wide=1, hop=.05 * o * abs(math.sin(7 * lt)), blink=lt - 1.4)
        B.set(t, look=(-.3, -.6), nod=.35 * k, brow=.7, wide=.7, fat=.95, wind=.3, blink=lt - 1.)
        c = abs(math.sin(9 * lt)) * (u > .5)
        bu(T, t, lt, b, -.80, 1.65, .5, z=.02 + .08 * abs(math.sin(5 * lt)) * (u > .45), look=(.6, -.4), wide=1, brow=.8, tilt=.08 * math.sin(5 * lt), arms=(1.7 + .3 * c, 1.7 + .3 * c), blink=lt - .8)
        cam((lerp(1.3, -.25, u), lerp(-.95, -.65, u), lerp(1.25, .95, u)), (.0, 1.6, lerp(.55, .62, u)), 19, roll=lerp(.07, -.05, u))
        return {}
    return anim
