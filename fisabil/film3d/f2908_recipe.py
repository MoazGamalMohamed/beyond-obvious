"""FILM 29, scene 8: the recipe: thick, no poison, and last of all water.

Lines: 0 Z second rule: a thick layer; half a metre at least | 1 B why should it not be thin? | 2 Z because the sparks run away from it before they light anything | 3 B and what else? | 4 Z we put no poison in it that eats the sparks | 5 B no poison in my kitchen! except yesterday's soup | 6 Z and the last rule is the strangest: water! | 7 B water?! we light the fire... with water?! | 8 Z yes; the spark is very fast, and water slows it down | 9 B well well! pour the water!"""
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
SOURCES = [(0, 0, "George Cowan, 1976"), (2, 2, "George Cowan, 1976"), (4, 4, "Scientific American"), (6, 6, "Scientific American"), (8, 8, "George Cowan, 1976")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_book)), dict(t0=w(0) - .3, f=live(s_thick)), dict(t0=w(1) - .3, f=live(s_thin)), dict(t0=w(2) - .3, f=live(s_flee)), dict(t0=w(3) - .3, f=live(s_else)), dict(t0=w(4) - .3, f=live(s_poison)),
            dict(t0=w(5) - .3, f=live(s_soup)), dict(t0=w(6) - .3, f=live(s_water)), dict(t0=w(7) - .3, f=live(s_with)), dict(t0=w(8) - .3, f=live(s_slow)), dict(t0=w(9) - .3, f=live(s_pour))]


def cavekitchen(k=1., ovens=True):
    """The restaurant in the rock: layered walls, a long slab as a worktop, hanging copper pans, two stone ovens at rest."""
    E7.rock(3.2, .7 * k, (0, 2.6, 1.3))
    U.lamplight(.9 * k, (0, 1.7, 1.1))
    if ovens:
        for x, s in ((-2.0, 1), (2.15, 2)):
            U.Oven((x, 2.75, 0), 1.1, -.25 if x > 0 else .25, s).heat(.45 * k)
    K.tube("hng", [(-1.7, 2.75, 2.20), (1.7, 2.75, 2.20)], .018, O.BRASS(), None)
    for i in range(7):
        x, r = -1.5 + .5 * i, .11 + .03 * (i % 3)
        K.tube("hng", [(x, 2.75, 2.20), (x, 2.75, 2.02)], .010, O.BRASS(), None)
        K.prim("cylinder", "hng", U.COPPER(), None, loc=(x, 2.73, 2.02 - r), rot=(PI / 2, 0, 0), radius=r, depth=.07, vertices=60, bevel=.015)


def slab(y=1.45, w=1.15, z=.74):
    m = K.pbr("o_slb", (.30, .24, .13), .7, bump=.7, bscale=7, coat=.2, col2=(.20, .15, .08), cscale=3)
    K.prim("cube", "slb", m, None, loc=(0, y, z - .06), scale=(w, .42, .06), size=2, bevel=.03)
    for x in (-w + .22, w - .22):
        K.prim("cube", "slb", m, None, loc=(x, y, (z - .12) / 2), scale=(.14, .30, (z - .12) / 2), size=2, bevel=.03)


def s_book(S, T):
    """A recipe book falls open; three bells. A huge book drops on the stone slab, dust, pages turn by themselves, amber light comes out of the fold; Sir Alga is blown off and comes back with his hat."""
    cavekitchen()
    slab()
    E, L_ = U.book((0, 1.45, 1.10), .85, (("s29_recipe.png", .42, .16), ("s29_uran.png", .42, .12)))
    A_ = U.Alga(.85)
    l = K.light("POINT", (0, 1.05, 1.2), 0, U.AMB, .3)

    def anim(t, lt, u):
        k = seg(u, 0, .22)
        E.location.z = 1.10 + 1.7 * (1 - k * k) + .06 * math.exp(-9 * max(0, u - .22)) * abs(math.sin(40 * max(0, u - .22)))
        E.rotation_euler.x = -.22
        L_.rotation_euler.z = -PI * (lerp(0, 5, ease(seg(u, .28, .85))) % 1)
        l.data.energy = 14 * seg(u, .3, .6)
        j = seg(u, .22, .42)
        h = seg(u, .55, .80)
        A_.set(t, lerp(lerp(.72, 1.7, j), .95, h), 1.3, .74 + 1.0 * math.sin(PI * j) - (.74 * j if h == 0 else .74 * (1 - ease(h))) + .3 * math.sin(PI * h), -.4, wide=.8, hat=.4 * h * (1 - h) * 4, blink=lt - 1.5, look=(-.6, .3))
        cam((lerp(.9, -.15, ease(u)), lerp(-1.25, -.65, u), lerp(1.9, 1.35, u)), (lerp(.15, .05, u), 1.6, 1.10), 21, roll=lerp(.08, -.04, u))
        return {}
    return anim


def layercake(n=5):
    """A tall cake of ore made of layers which can be stacked. Returns the layers (Cake)."""
    m = K.pbr("o_urk", (.16, .12, .06), .8, bump=1.2, bscale=14, col2=(.30, .20, .07), cscale=6)
    return [U.Cake(.44 - .012 * i, .12, 30, (0, 0, 0), None, i, m=m) for i in range(n)]


def s_thick(S, T):
    """Second rule: a thick layer; half a metre at least. Layer falls on layer, a folding ruler of brass opens along the side; Ziad knocks on it: thick."""
    cavekitchen()
    slab(1.55)
    L_ = layercake()
    z = P.ziad((-.85, 1.75, 0), .55)
    ru = K.empty("rul", (.56, 1.22, .74))
    RU = []
    for i in range(4):
        e_ = K.empty("rl", (0, 0, 0), ru)
        K.prim("cube", "rul", O.BRASS(), e_, loc=(0, 0, .078), scale=(.020, .006, .078), size=2, bevel=.002)
        for j in range(5):
            K.prim("cube", "rul", G.INK(), e_, loc=(.008, -.007, .015 + .03 * j), scale=(.010, .001, .002), size=2)
        RU.append(e_)

    def anim(t, lt, u):
        for i, c in enumerate(L_):
            k = seg(u, .08 + .10 * i, .20 + .10 * i)
            c.E.location = (.08, 1.55, .74 + .118 * i + 1.9 * (1 - k * k))
            c.glow(1.0)
        for i, e_ in enumerate(RU):
            k = ease(seg(u, .10 + .12 * i, .24 + .12 * i))
            e_.location = (0, -.002 * i, .15 * i)
            e_.rotation_euler.y = 2.9 * (1 - k)
            e_.scale = (1 if k > 0 else .001,) * 3
        zi(T, t, z, (.34, -.38, 1.12 + .05 * (math.sin(14 * lt) > .3) * (u > .65), -.6, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.35, pitch=.08, brows=.5, blink=lt - 1.0)
        cam((lerp(-.75, .30, ease(u)), lerp(-1.0, -.65, u), lerp(1.05, 1.42, u)), (lerp(-.05, -.12, u), 1.7, 1.12), 20, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_thin(S, T):
    """Why should it not be thin? The chef has a wafer, thin as paper, looks at us through it; bites... it is gone."""
    cavekitchen()
    b = U.burghi("chef")
    w_ = K.empty("wfr", (0, 0, 0))
    K.prim("cylinder", "wfr", K.pbr("o_wfr", (.62, .38, .10), .7, bump=.8, bscale=30, sss=.4), w_, rot=(PI / 2, 0, 0), radius=.24, depth=.008, vertices=90)
    for i in range(-3, 4):
        r = math.sqrt(max(0, .235 ** 2 - (.065 * i) ** 2))
        K.tube("wfr", [(.065 * i, -.006, -r), (.065 * i, -.006, r)], .004, O.WOOD(1), w_)
        K.tube("wfr", [(-r, -.006, .065 * i), (r, -.006, .065 * i)], .004, O.WOOD(1), w_)

    def anim(t, lt, u):
        k = ease(seg(u, .35, .65))
        w_.location, w_.rotation_euler = (lerp(.16, .46, k), .98, lerp(1.42, 1.12, k)), (0, .1 * math.sin(3 * lt), lerp(.0, 1.35, k))
        bu(T, t, lt, b, .0, 1.50, .05, look=(lerp(.1, .7, k), lerp(.1, -.3, k)), brow=-.4, wide=.4, tilt=.07, arms=(1.0, lerp(2.0, 1.6, k)), blink=lt - 1.0)
        cam((lerp(-.35, .15, u), lerp(-.60, -.45, u), 1.26), (.05, 1.4, 1.20), 22, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_flee(S, T):
    """Because the sparks run away from it before they light anything. In the thin layer: jade sparks are born and shoot out above and below into the dark, all lost; in the thick one below they stay and hit raisins that flash."""
    P.air("nite27", .55, (0, 3, 1.3))
    m = K.pbr("o_urk", (.16, .12, .06), .8, bump=1.2, bscale=9, col2=(.30, .20, .07), cscale=4)
    K.prim("cube", "thn", m, None, loc=(0, 3.0, 2.12), scale=(4., .5, .045), size=2, bevel=.02)
    K.prim("cube", "thk", m, None, loc=(0, 3.35, .85), scale=(4., .4, .52), size=2, bevel=.03)
    q = random.Random(5)
    RR = []
    for i in range(18):
        p = (q.uniform(-1.65, 1.65), 2.88, q.uniform(.45, 1.25))
        r, rm = U.raisin(None, .42, p, i)
        U.ES(rm, .25)
        RR.append((r, rm, p, q.uniform(0, 1)))
    S1, S2 = U.Sparks(16, .026, seed=1), U.Sparks(16, .026, seed=2)
    Z1 = [(q.uniform(-1.5, 1.5), q.choice((-1, 1)), q.uniform(-.6, .6), q.random()) for _ in range(16)]
    Z2 = [(q.randrange(18), q.randrange(18), q.random()) for _ in range(16)]
    U.lamplight(.7, (0, 2.8, 1.3))

    def anim(t, lt, u):
        X_, D_, k_ = [], [], []
        for x, s, d, f in Z1:
            a = (.75 * lt + f) % 1
            X_.append((x + 1.1 * d * a, 2.50, 2.12 + s * (.05 + 1.5 * a)))
            D_.append((d, 0, s))
            k_.append(min(1, 8 * a) * (1 - a))
        S1.set(X_, D_, k_)
        X_, D_, k_ = [], [], []
        hit = [0.] * 18
        for a_, b_, f in Z2:
            a = (.9 * lt + f) % 1
            p0, p1 = Vector(RR[a_][2]), Vector(RR[b_][2])
            v = p1 - p0
            X_.append(p0 + v * a + Vector((0, -.14, 0)))
            D_.append(v.normalized() if v.length > .01 else Vector((1, 0, 0)))
            k_.append(min(1, 8 * a))
            hit[b_] = max(hit[b_], math.exp(-7 * a), math.exp(-12 * (1 - a)))
        S2.set(X_, D_, k_)
        for (r, rm, p, f), h in zip(RR, hit):
            U.ES(rm, .2 + 1.1 * h)
            r.rotation_euler.z = .3 * math.sin(2 * t + 6 * f)
        cam((lerp(-.9, .30, ease(u)), lerp(-1.1, -.75, u), lerp(2.2, 1.35, ease(u))), (lerp(-.1, .05, u), 2.8, lerp(1.95, 1.20, ease(seg(u, .3, .8)))), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_else(S, T):
    """And what else? The chef writes on his own belly dial... on the page, with a spoon in ink; Sir Alga holds the ink pot."""
    cavekitchen()
    slab(1.30, .95)
    b = U.burghi("chef")
    A_ = U.Alga(.75)
    E, L_ = U.book((.30, 1.18, .93), .42, (("s29_recipe.png", .42, .16),))
    E.rotation_euler.x = -.5
    sp = P.spoon((0, 0, 0))
    sp = sp[0] if isinstance(sp, tuple) else sp

    def anim(t, lt, u):
        A_.set(t, -.62, 1.15, .74, .35, wide=.2, blink=lt - .8, look=(.7, .4), talk=0)
        sp.location, sp.rotation_euler = (.36 + .05 * math.sin(11 * lt), .92, 1.02 + .02 * math.sin(17 * lt)), (.8, .2, .4)
        bu(T, t, lt, b, .0, 1.95, .05, look=(.3 * (u < .5), lerp(-.5, .1, seg(u, .4, .6))), brow=.7, wide=.3, tilt=.06, arms=(1.2, 1.7), blink=lt - .6)
        cam((lerp(.35, -.15, u), lerp(-.75, -.50, u), lerp(1.40, 1.30, u)), (.0, 1.6, 1.16), 21, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_poison(S, T):
    """We put no poison in it that eats the sparks. A small dark green eater with a big mouth sits in the mixing bowl; every spark that comes near: snap. Ziad lifts it out by the neck with two fingers and carries it away."""
    cavekitchen(.95)
    slab(1.45, 1.1)
    bw = V.lathe("bwl", [(0, 0), (.16, 0), (.34, .14), (.40, .28), (.385, .285), (.32, .15), (.15, .02), (0, .02)], mat("o_bw", (.62, .33, .07), .2, coat=1.), None, n=80)
    bw.location = (.30, 1.45, .74)
    E = K.empty("etr", (0, 0, 0))
    gm = K.pbr("o_etr", (.035, .11, .055), .35, coat=.7, bump=.6, bscale=12)
    K.prim("ico_sphere", "etr", gm, E, loc=(0, 0, .16), scale=(.18, .16, .17), subdivisions=5)
    UP = K.empty("etu", (0, .05, .20), E)
    K.prim("ico_sphere", "etr", gm, UP, loc=(0, -.05, .05), scale=(.185, .165, .10), subdivisions=5)
    for q in (-1, 1):
        K.prim("uv_sphere", "etr", O.IVOR(), UP, loc=(q * .07, -.14, .13), radius=.048, segments=30, ring_count=20)
        K.prim("uv_sphere", "etr", G.INK(), UP, loc=(q * .066, -.182, .13), radius=.020, segments=20, ring_count=14)
    for i in range(7):
        a = -PI / 2 + .24 * (i - 3)
        V.lathe("etr", [(0, -.045), (.018, 0), (0, .004)], O.IVOR(), UP, n=16).location = (.165 * math.cos(a), -.05 + .150 * math.sin(a), .0)
    Q = U.Sparks(6, .026, seed=4)
    z = P.ziad((-.50, 1.95, 0), .15)

    def anim(t, lt, u):
        k = ease(seg(u, .52, .66))
        c = ease(seg(u, .72, .95))
        E.location = (lerp(.30, .02, c) - .1 * c, lerp(1.42, 1.48, k), lerp(.80, 1.22, k))
        E.rotation_euler = (0, .25 * math.sin(11 * lt) * k, 0)
        X_, D_, K_ = [], [], []
        sn = 0
        for i in range(6):
            a = (.8 * lt + i / 6) % 1
            b_ = 2.4 * i
            r = 1.0 * (1 - a)
            X_.append((E.location.x + r * math.cos(b_), 1.22, E.location.z + .20 + .8 * r * abs(math.sin(b_)) + .1 * r))
            D_.append((-math.cos(b_), 0, -abs(math.sin(b_))))
            K_.append((a < .93) * (1 - k))
            sn = max(sn, math.exp(-((a - .90) / .06) ** 2))
        Q.set(X_, D_, K_)
        UP.rotation_euler.x = -.65 * (1 - sn) * (1 - k) - .1 * k
        zi(T, t, z, (lerp(.34, lerp(.62, .40, c), seg(u, .35, .52)), -.42, lerp(1.0, lerp(1.22, 1.45, k), seg(u, .35, .52)), -.7, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.30, pitch=.10, brows=lerp(.6, -.3, k), blink=lt - .9)
        cam((lerp(.75, -.05, ease(u)), lerp(-.75, -.45, u), lerp(1.45, 1.38, u)), (lerp(.15, .02, u), 1.7, 1.18), 22, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_soup(S, T):
    """No poison in my kitchen! Except yesterday's soup. He lifts a lid: green bubbles, a small hand of steam greets us; lid down, sits on it."""
    cavekitchen()
    b = U.burghi("chef")
    p = U.Pot((.55, 1.50, .55), 1.05, soup=(.10, .34, .04), seed=3)
    K.prim("cylinder", "stl", O.WOOD(1), None, loc=(.55, 1.50, .52), radius=.36, depth=.05, vertices=60, bevel=.012)
    K.tube("stl", [(.55, 1.5, 0), (.55, 1.5, .5)], .06, O.WOOD(0), None)
    l = K.light("POINT", (.55, 1.45, 1.2), 0, (.45, 1, .22), .15)

    def anim(t, lt, u):
        k = ease(seg(u, .38, .50)) * (1 - ease(seg(u, .78, .86)))
        p.set(t, .5 + .5 * k, 1.3 * k)
        p.L.location = (-.36 * k, 0, .335 + .30 * k)
        p.L.rotation_euler = (0, -.7 * k, 0)
        l.data.energy = 10 * k
        bu(T, t, lt, b, -.42, 1.55, .40, look=(.8, lerp(.1, -.3, k)), brow=lerp(.9, -.9, k), wide=.2 + .8 * k, tilt=lerp(.04, -.12, k), arms=(1.4 - .3 * k, 1.5 + .4 * k), blink=lt - .8)
        cam((lerp(-.45, .30, u), lerp(-.85, -.65, u), lerp(1.20, 1.35, u)), (.08, 1.5, 1.06), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_water(S, T):
    """And the last rule is the strangest: water! Ziad turns the last page: a jug painted on it runs over, and real water runs out of the book, over the slab, down to our feet."""
    cavekitchen(.9)
    slab(1.50, 1.1)
    E, L_ = U.book((.28, 1.45, 1.12), .85, (("s29_water.png", .40, .20),))
    E.rotation_euler.x = -.18
    z = P.ziad((-.72, 1.75, 0), .45)
    wt = K.pbr("o_wtr", (.02, .30, .19), .04, coat=1., alpha=.80)
    n, h = 26, 60
    a, b_ = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, h))
    o = K.mesh("wfl", np.zeros((n * h, 3)), U.grid(n, h), wt, None)
    o.modifiers.new("t", "SOLIDIFY").thickness = .012
    B_ = CO.Bub(40, .4, .014, .5, 6)

    def anim(t, lt, u):
        k = ease(seg(u, .55, .90))
        s = b_ * k
        w_ = .10 + .16 * s
        y = np.where(s < .35, 1.42 - .10 * s / .35, np.where(s < .5, 1.32 - .27 * (s - .35) / .15, 1.05))
        zz = np.where(s < .35, 1.28 - .52 * s / .35, np.where(s < .5, .755, .755 - .75 * (s - .5) / .5))
        A.put(o, np.stack([.03 + w_ * a + .015 * np.sin(20 * s - 9 * t), y - .012 * np.cos(3 * PI * a + 6 * t) * (1 - a * a), zz + .008 * np.sin(8 * a + 25 * s - 11 * t)], -1).reshape(-1, 3))
        o.hide_render = k <= .01
        L_.rotation_euler.z = -PI * ease(seg(u, .20, .48))
        B_.set(t, (.03, .98, .02), k > .9)
        zi(T, t, z, (lerp(.60, .34, seg(u, .4, .55)), -.40, lerp(1.24, 1.12, seg(u, .4, .55)), -.7, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.40, pitch=.03, brows=lerp(.3, 1, seg(u, .5, .65)), blink=lt - 1.0)
        cam((lerp(-.65, .20, ease(u)), lerp(-.70, -.85, u), lerp(1.45, 1.30, u)), (lerp(-.10, .0, u), 1.6, lerp(1.22, 1.08, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_with(S, T):
    """Water?! We light the fire... with water?! A match in one claw, a glass of water in the other; he looks at one, at the other; dips the match in: pssst; he turns the glass over his own head."""
    cavekitchen()
    b = U.burghi("chef")
    gl = K.empty("gls", (0, 0, 0))
    V.lathe("gls", [(0, 0), (.075, 0), (.095, .24), (.088, .24), (.070, .012), (0, .012)], K.pbr("o_gls", (.75, .95, .82), .03, coat=1., alpha=.22), gl, n=60)
    K.prim("cylinder", "gls", K.pbr("o_wtr", (.02, .30, .19), .04, coat=1., alpha=.80), gl, loc=(0, 0, .09), radius=.078, depth=.15, vertices=50)
    mt = K.empty("mtc", (0, 0, 0))
    K.tube("mtc", [(0, 0, -.26), (0, 0, 0)], .011, O.WOOD(1), mt)
    fl = K.prim("ico_sphere", "flm", K.pbr("o_fz", (1, .6, .1), .4, emit=(1, .52, .08), es=6), mt, loc=(0, 0, .05), scale=(.030, .030, .060), subdivisions=3)
    l = K.light("POINT", (0, 0, .08), 5, (1, .55, .15), .05)
    l.parent = mt
    S_ = CO.Bub(40, .6, .016, .08, 9)

    def anim(t, lt, u):
        k = ease(seg(u, .55, .72))
        on = u < .70
        gl.location = (.44, 1.02, 1.05)
        mt.location, mt.rotation_euler = (lerp(-.46, .40, k), lerp(1.02, 1.01, k), lerp(1.36, 1.44, math.sin(PI * k)) - .17 * k), (0, PI * k, 0)
        fl.scale = (.030, .030, .060 + .012 * math.sin(25 * t)) if on else (.0001,) * 3
        l.data.energy = 5 * on
        S_.set(t, (.42, 1.0, 1.25), 0 if on else 1)
        bu(T, t, lt, b, .0, 1.55, .0, look=(lerp(-.8, .8, ease(seg(u, .25, .45))), .0), brow=lerp(-.2, -.9, u), wide=.4 + .6 * (u > .7), tilt=.05 * math.sin(5 * lt), arms=(lerp(1.9, 1.3, k), 1.6), blink=lt - 1.0)
        cam((lerp(.35, -.10, u), lerp(-.75, -.55, u), 1.28), (.0, 1.4, 1.18), 22, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_slow(S, T):
    """Yes; the spark is very fast, and water slows it down. A race track of raisins: a jade spark shoots past the first raisin, whoosh, hat gone; then it falls into a pool of water, wades, puffs, and gently meets the second raisin: tick, light."""
    cavekitchen(.7, ovens=False)
    K.prim("cube", "trk", K.pbr("o_slb", (.30, .24, .13), .7, bump=.7, bscale=7, col2=(.20, .15, .08), cscale=3), None, loc=(0, 1.75, .50), scale=(1.9, .34, .06), size=2, bevel=.03)
    r1, m1 = U.raisin(None, .95, (-.95, 1.80, .70), 1)
    r2, m2 = U.raisin(None, .95, (1.12, 1.80, .70), 2)
    wm = K.pbr("o_wtb", (.03, .40, .25), .03, coat=1., alpha=.34)
    K.prim("cube", "wbx", wm, None, loc=(.15, 1.75, .85), scale=(.55, .30, .28), size=2, bevel=.06)
    Q = U.Sparks(1, .065, seed=7)
    B_ = CO.Bub(26, .30, .018, .12, 4)
    l = K.light("POINT", (1.12, 1.35, .95), 0, U.AMB, .2)
    z = P.ziad((-.10, 2.65, 0), 0)

    def anim(t, lt, u):
        if u < .30:
            a = (lt * 1.9) % 1
            x, d, zz, k = lerp(-2.4, 2.4, a), 1., 1.02, 1
        else:
            a = seg(u, .30, .84)
            x = lerp(-2.4, -.42, min(1, a / .08)) if a < .08 else lerp(-.42, .92, ease((a - .08) / .92) * .9 + .1 * (a - .08) / .92)
            d, zz, k = (1. if a < .08 else .22), (1.02 if a < .08 else .86 + .06 * math.sin(16 * a)), float(u < .84)
        Q.set([(x, 1.55, zz)], [(d, 0, 0)], k)
        B_.set(t, (x, 1.6, zz + .03), float(.33 < u < .80))
        f = seg(u, .84, .88)
        U.ES(m1, .15), U.ES(m2, .15 + 2.6 * f)
        l.data.energy = 22 * f
        w1 = math.exp(-((x + .95) / .30) ** 2) * (u < .36)
        r1.rotation_euler = (0, -.55 * w1, .3 * math.sin(2 * t))
        r2.rotation_euler, r2.scale = (0, .10 * math.sin(20 * t) * f, -.35), (.95 * (1 + .12 * f),) * 3
        zi(T, t, z, (.42, -.22, lerp(1.0, 1.24, seg(u, .3, .5)), -.6, .3), (-.42, -.22, 1.04, -.4, .4), 1, yaw=lerp(-.4, .45, seg(u, .3, .85)), pitch=.10, brows=.6, blink=lt - 1.3)
        cam((lerp(-.75, .50, ease(u)), lerp(-.75, -.35, u), lerp(1.20, 1.10, u)), (lerp(-.30, .38, ease(u)), 1.9, .98), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_pour(S, T):
    """Well well! Pour the water! The chef runs down the slope with a bucket too big, the wave leaves the bucket, hangs in the air like glass, straight towards us."""
    cavekitchen(1.05)
    b = U.burghi("chef")
    bk = K.empty("bkt", (0, 0, 0))
    V.lathe("bkt", [(0, 0), (.17, 0), (.24, .36), (.25, .37), (.235, .37), (.16, .02), (0, .02)], O.BRASS(), bk, n=70)
    wt = K.pbr("o_wtr", (.02, .30, .19), .04, coat=1., alpha=.80)
    n = 60
    a, b_ = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, 40))
    o = K.mesh("wav", np.zeros((n * 40, 3)), U.grid(n, 40), wt, None)
    Q_ = np.random.default_rng(8).random((160, 4))
    D_ = W.Dots(160, (.12, .62, .40), .25, "wdr")

    def anim(t, lt, u):
        k = ease(seg(u, 0, .42))
        f = seg(u, .42, 1.)
        y = lerp(2.55, 1.75, k)
        bu(T, t, lt, b, -.05, y, .05, z=.05 * abs(math.sin(9 * lt)) * (k < 1), look=(.1, .0), brow=.9, wide=.8, tilt=.05, arms=(1.4 + .5 * f, 1.4 + .5 * f), blink=lt - .8)
        bk.location, bk.rotation_euler = (.0, y - .55, lerp(.72, 1.0, min(1, 3 * f))), (1.35 * min(1, 3 * f), 0, 0)
        L_ = .15 + 1.35 * f
        s = b_ * L_
        r = .15 * np.sqrt(np.clip(1 - (2 * b_ - 1) ** 2, 0, 1)) * (1 + 1.1 * f) * (1 + .22 * np.sin(3 * a + 5 * b_ + 4 * t) + .12 * np.sin(7 * a - 9 * b_ + 6 * t))
        yc = y - .62 - 1.0 * f * .6 - s * .75
        zc = 1.05 + .55 * np.sin(PI * np.clip((s + .8 * f) / 1.9, 0, 1)) - .35 * f
        A.put(o, np.stack([r * 1.5 * np.cos(a), yc, zc + r * np.sin(a)], -1).reshape(-1, 3))
        o.hide_render = f <= 0
        D_.set(np.column_stack([1.7 * f * (Q_[:, 0] - .5) * (1 + Q_[:, 3]), y - .7 - 1.5 * f * Q_[:, 1], 1.1 + 1.2 * f * Q_[:, 2] - .9 * f * f]), .020 * (.3 + Q_[:, 3]) * (f > 0))
        cam((lerp(.45, .0, u), lerp(-1.55, -1.35, u), lerp(.90, 1.10, u)), (.0, 1.6, lerp(1.0, 1.12, u)), 20, roll=lerp(.06, -.04, u))
        return {}
    return anim
