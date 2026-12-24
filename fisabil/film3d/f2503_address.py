"""FILM 25, scene 3: the address. A drawer opens on another galaxy; how far is that by bicycle?"""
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
SOURCES = [(1, 1, "Simons Foundation"), (3, 3, "Simons Foundation")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_index)), dict(t0=w(0) - .3, f=live(s_where)), dict(t0=w(1) - .3, f=live(s_open)), dict(t0=g(1, .55), f=live(s_village)), dict(t0=w(2) - .3, f=live(s_near)), dict(t0=g(2, .52), f=live(s_bike)), dict(t0=w(3) - .3, f=live(s_ray)), dict(t0=g(3, .52), f=live(s_far)),
            dict(t0=e(3) + .1, f=live(s_brake)), dict(t0=w(4) - .3, f=live(s_lunch)), dict(t0=w(5) - .3, f=live(s_today)), dict(t0=w(6) - .3, f=live(s_before)), dict(t0=g(6, .56), f=live(s_arrive)), dict(t0=w(7) - .3, f=live(s_slow))]


def s_index(S, T):
    """The card drawer runs out of the wall, and runs, and runs: we ride on it through the whole aisle, cards ripple under us like grass."""
    O.office(seed=41, wide=2.4, lamps=7, deep=34)
    n = 420
    B = K.empty("idx", (0, 0, 0))
    K.prim("cube", "ix", O.WOOD(1), B, loc=(0, 14, .86), scale=(.36, 16, .02), size=2)
    for s in (-1, 1):
        K.prim("cube", "ix", O.WOOD(0), B, loc=(s * .36, 14, .98), scale=(.018, 16, .14), size=2, bevel=.006)
    v = [(0, 0, 0)] * (4 * n)
    c = K.mesh("crd", v, [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(n)], O.IVOR(), B, smooth=False)
    c.data.materials.append(mat("o_tc", (.72, .42, .06), .7))
    c.data.materials.append(mat("o_tg", (.05, .26, .12), .7))
    c.data.polygons.foreach_set("material_index", [0 if i % 9 else 1 + (i // 9) % 2 for i in range(n)])
    q = np.random.default_rng(2)
    y0 = -1.8 + 31.5 * np.arange(n) / n
    dx = q.uniform(-.02, .02, n)
    h = .20 + .05 * (np.arange(n) % 9 == 0) + q.uniform(-.01, .01, n)

    def anim(t, lt, u):
        yc = lerp(-1.6, 17, ease(u))
        tilt = -.35 + 1.0 * 1 / (1 + np.exp(-(y0 - yc - 1.6) * 5)) + .10 * np.sin(1.7 * y0 - 9 * lt)
        s, k = np.sin(tilt), np.cos(tilt)
        P = np.stack([np.column_stack([dx - .31, y0, np.full(n, .88)]), np.column_stack([dx + .31, y0, np.full(n, .88)]), np.column_stack([dx + .31, y0 + h * s, .88 + h * k]), np.column_stack([dx - .31, y0 + h * s, .88 + h * k])], 1)
        A.put(c, P.reshape(-1, 3))
        cam((lerp(.35, -.15, u), yc, lerp(1.75, 1.42, u)), (0, yc + 3.2, .95), 18, roll=lerp(.14, -.10, u))
        return {}
    return anim


def s_where(S, T):
    """And where did you see it last? Burghi rides on the end of the long drawer like on a train, a card between his teeth, a lamp on his head."""
    O.office(seed=43, wide=2.4, lamps=6)
    d = O.Drawer((0, 0, .72), .80, .46, 2.6)
    b = O.burghi()
    z = O.ziad()
    c = K.prim("cube", "cd", O.IVOR(), None, scale=(.13, .003, .085), size=2)

    def anim(t, lt, u):
        y = lerp(3.0, 1.15, ease(u))
        d.E.location.y = y
        bu(T, t, lt, b, 0, y + .55, -.25, z=.56, look=(-.8, .05), wide=.5, brow=.6, tilt=.08 * math.sin(4 * lt), arms=(1.2, 1.75), blink=lt - .7)
        z.location, z.rotation_euler = (-.95, .9, 0), (0, 0, 1.0)
        zi(T, t, z, None, None, 1, yaw=.15, pitch=.0, brows=.2, blink=lt - 1.0)
        bpy.context.view_layer.update()
        c.location, c.rotation_euler = O.claw(1) + Vector((0, -.05, .04)), (.3, .2, .2)
        cam((lerp(.75, .35, u), lerp(-1.3, -1.55, u), lerp(1.35, 1.5, u)), (-.18, lerp(1.6, 1.0, u), 1.22), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_open(S, T):
    """In our big neighbour, the galaxy Andromeda. A dark drawer slides open; out of it rises a whole wheel of lamps and paints both faces gold."""
    O.back(2.7, seed=45, k=.35, lamps=())
    d = O.Drawer((0, 1.55, .72), 1.7, .5, 1.2)
    G = O.Galaxy((0, .95, .95), .95, (.38, .18, 0), 4600)
    l = K.light("POINT", (0, .75, 1.25), 2, (1, .66, .30), .3)
    z, b = O.ziad(), O.burghi()

    def anim(t, lt, u):
        k = ease(seg(lt, .05, .6))
        d.set(k)
        f = ease(seg(lt, .25, 1.3))
        G.E.location.z = lerp(.75, 1.22, f)
        G.E.scale = (lerp(.30, 1.0, f),) * 3
        G.set(t, .25)
        l.data.energy = 85 * f
        z.location, z.rotation_euler = (-1.18, 1.15, 0), (0, 0, .75)
        zi(T, t, z, (.42, -.40, 1.14, -.5, .6), None, f, yaw=.10, pitch=.10, brows=.5, lids=.2, blink=lt - 1.5)
        bu(T, t, lt, b, 1.20, 1.10, -.75, z=.08, look=(-.7, .1), wide=1.2, brow=.4, tilt=-.10, arms=(1.8, 1.8), blink=lt - 1.2)
        cam((lerp(.35, -.25, u), lerp(-1.7, -1.35, u), lerp(1.55, 1.85, u)), (0, .9, lerp(1.05, 1.20, u)), 20, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_village(S, T):
    """Close by it is a village at night: thousands of small gold windows on a dark hill, one window is black; a tiny lantern swings over its door."""
    O.space()
    st = O.stars(500, 17)
    G = O.Galaxy((0, 6, -1.6), 9., (.10, .06, 0), 7000, 3, r=.0016)
    q = random.Random(7)
    ho = [(q.uniform(-2.6, 2.6), q.uniform(1.4, 5), 0) for _ in range(26)]
    ww = mat("o_ho", (.10, .050, .020), .8, bump=.5, bscale=12)
    wi = O.AMB(3.4)
    HS = []
    for i, (x, y, _) in enumerate([(0, .9, 0)] + ho):
        if i and abs(x) < .45 and y < 2:
            continue
        E = K.empty("hse", (x, y, -.92 + .10 * math.sin(2 * x) + .06 * y))
        s = .16 if i else .24
        K.prim("cube", "hs", ww, E, loc=(0, 0, s), scale=(s, s, s), size=2, bevel=.01)
        K.prim("cone", "hs", mat("o_rf", (.24, .10, .03), .7), E, loc=(0, 0, 2.45 * s), rot=(0, 0, PI / 4), radius1=1.6 * s, radius2=.02, depth=.95 * s, vertices=4)
        for k in (-1, 1):
            K.prim("cube", "hs", wi if i else O.DARK(), E, loc=(k * .45 * s, -s - .002, 1.1 * s), scale=(.22 * s, .006, .28 * s), size=2)
        HS.append(E)
    LN = K.empty("lnt", (0, .60, -.46))
    K.tube("ln", [(0, 0, 0), (0, 0, -.10)], .003, O.BRASS(), LN)
    K.prim("uv_sphere", "ln", O.AMB(.25), LN, loc=(0, 0, -.12), radius=.026, segments=20, ring_count=12)
    O.key(.55, (0, 1.5, -.5))

    def anim(t, lt, u):
        st(t)
        G.set(t, .12)
        LN.rotation_euler.y = .4 * math.sin(3.2 * t)
        cam((lerp(-1.5, .25, ease(u)), lerp(-1.9, -.85, ease(u)), lerp(.35, -.35, u)), (0, 1.2, lerp(-.50, -.55, u)), 22, roll=lerp(.08, -.03, u))
        return {}
    return anim


def s_near(S, T):
    """Our neighbour? Then it is close! He measures the way on a paper with two fingers of his claw: that much; very pleased."""
    O.back(2.9, seed=47)
    b = O.burghi()
    z = O.ziad()

    def anim(t, lt, u):
        bu(T, t, lt, b, .15, .30, -.12, z=.03, look=(-.3, .1), wide=.4, brow=1, tilt=.13 * math.sin(4 * lt), arms=(1.3, 2.25 + .1 * math.sin(9 * lt)), blink=lt - .8)
        z.location, z.rotation_euler = (-.72, .95, 0), (0, 0, .55)
        zi(T, t, z, None, None, 1, yaw=.15, brows=-.2, lids=-.2, blink=lt - .5)
        cam((lerp(-.20, .25, u), lerp(-1.35, -1.15, u), 1.18), (.0, .4, 1.16), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_bike(S, T):
    """I will go by bicycle! He comes out from between the shelves on the office bicycle, bell ringing, cards flying up behind him."""
    O.office(seed=49, wide=2.4)
    B = O.Bike()
    b = O.burghi()
    q = np.random.default_rng(8).uniform(-1, 1, (26, 4))
    PP = [K.prim("cube", "pp", O.IVOR(), None, scale=(.06, .085, .0015), size=2) for _ in range(26)]

    def anim(t, lt, u):
        y = lerp(5.6, .55, u ** .9)
        x = .30 * math.sin(3.2 * lt)
        r = .25 * math.cos(3.2 * lt)
        B.E.location, B.E.rotation_euler = (x, y, 0), (0, .16 * math.cos(3.2 * lt), r)
        B.roll(-(5.6 - y) / .3)
        bu(T, t, lt, b, x, y + .22, r, z=.56, look=(0, 0), wide=.8, brow=1, tilt=.10 * math.sin(6 * lt), nod=-.05, arms=(1.45, 1.45), blink=9)
        for i, o in enumerate(PP):
            a, c, v, w = q[i]
            y2 = y + .6 + 2.6 * (i / 26)
            o.location = (x + .9 * a, y2, .35 + .55 * abs(math.sin(4 * lt + 5 * v)) + .3 * c)
            o.rotation_euler = (6 * lt * v, 5 * lt * w, 4 * lt)
        cam((lerp(.6, .35, u), lerp(-2.0, -1.7, u), lerp(.65, .95, u)), (lerp(.1, .05, u), lerp(3, .6, u), lerp(1.0, 1.10, u)), 21, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_ray(S, T):
    """If you rode on a ray of light... The wheels leave the office floor: he rides on a gold road of light through the black, past milestones that show nothing."""
    O.space()
    st = O.stars(1000, 21, big=1.1)
    G = O.Galaxy((3.2, 16, 1.6), 2.0, (.5, .3, 0), 3600, 5)
    ry = O.ray((0, -4, -.03), (1.8, 30, -.03), .13, 4200)
    B, b = O.Bike(), O.burghi()
    MS = [K.empty("mls", (0, 0, 0)) for _ in range(5)]
    for e in MS:
        V.lathe("ms", [(.12, 0), (.12, .32), (.09, .42), (0, .46)], O.IVOR(), e, n=40)
    K.light("AREA", (0, -.5, -.7), 25, (1, .66, .28), 1.2, (0, .3, .6)).visible_glossy = False
    O.key(.75, (0, .4, .9))

    def anim(t, lt, u):
        st(t)
        G.set(t)
        ry(3 * t)
        B.E.location, B.E.rotation_euler = (0, .4, 0), (0, .05 * math.sin(3 * lt), PI - .05)
        B.roll(-14 * lt)
        bu(T, t, lt, b, 0, .18, PI - .05, z=.56, look=(0, .1), wide=.6, brow=.6, tilt=.05 * math.sin(5 * lt), yaw=.55, arms=(1.45, 1.45), blink=lt - 1.)
        for i, e in enumerate(MS):
            y = ((i * 3.2 - 7 * lt) % 16) - 3.
            e.location = (.62 + .055 * y, y, -.25)
        cam((lerp(-1.6, -1.1, u), lerp(-1.65, -2.15, u), lerp(1.25, 1.65, u)), (.12, .7, 1.05), 18, roll=lerp(.12, -.06, u))
        return {}
    return anim


def s_far(S, T):
    """...you would arrive after two million years and a half. We pull back, and back: two wheels of lamps in the black, between them the gold thread of the ray, a finger long, and nothing else."""
    O.space()
    st = O.stars(700, 23)
    G1 = O.Galaxy((-3.3, 2, -1.1), 1.15, (.9, -.3, 0), 3800, 9)
    G2 = O.Galaxy((3.2, 5, 1.2), 1.75, (.5, .35, 0), 5200, 2)
    a, b_ = Vector((-3.0, 2, -1.0)), Vector((3.0, 5, 1.1))
    ry = O.ray(a, b_, .030, 700, es=4.)
    HD = K.prim("uv_sphere", "hd", O.AMB(8.), None, radius=.055, segments=20, ring_count=12)
    gh = W.Dots(60, (.55, .42, .22), .5, "o_gh")
    gh.set([tuple(a.lerp(b_, i / 59)) for i in range(60)], .010)

    def anim(t, lt, u):
        st(t)
        G1.set(t)
        G2.set(t)
        k = .03 + .10 * u
        ry(t, k)
        HD.location = a.lerp(b_, k)
        c = ease(seg(u, 0, .75))
        cam((lerp(-3.2, 0, c), lerp(.9, -5.6, c), lerp(-.8, .4, c)), (lerp(-2.6, .1, c), 3, lerp(-.9, .05, c)), 24, roll=lerp(-.20, .04, c))
        return {}
    return anim


def s_brake(S, T):
    """A bicycle bell that stops in the middle. The wheels stand; a wisp of dust; the foot of the wheel at the very edge of the parquet, under it stars."""
    O.space()
    st = O.stars(900, 25)
    pl = O.parquet(-.2, 6, 3)
    B, b = O.Bike(rot=0), O.burghi()
    BR = [K.prim("cube", "pq", O.WOOD(i % 2), None, scale=(.12, .035, .015), size=2, bevel=.004) for i in range(5)]
    G = O.Galaxy((1.2, -9, -4.5), 2.4, (.6, .2, 0), 3000, 5)
    O.key(1., (0, .5, .8))

    def anim(t, lt, u):
        st(t)
        G.set(t)
        y = .62 + .5 * math.exp(-9 * lt)
        B.E.location, B.E.rotation_euler = (0, y, 0), (.10 * math.exp(-5 * lt) * math.cos(12 * lt), 0, 0)
        bu(T, t, lt, b, 0, y + .22, 0, z=.56 + .04 * math.exp(-6 * lt), look=(0, -1), wide=1.4, brow=-1, tilt=.02, nod=.18, arms=(1.45, 1.45), blink=9)
        for i, o in enumerate(BR):
            a = max(0, lt - .06 * i)
            o.location = (-.3 + .16 * i, -.25 - .4 * a, -.02 - .9 * a * a)
            o.rotation_euler = (3 * a, 2 * a * (i - 2), .7)
        cam((lerp(1.3, 1.0, u), lerp(-1.9, -2.05, u), lerp(1.35, 1.15, u)), (0, .55, lerp(.95, 1.0, u)), 19, roll=lerp(.09, .03, u))
        return {}
    return anim


def s_lunch(S, T):
    """I shall need a sandwich... or two sandwiches. On the counter he builds: one, two, and the tower grows out of the picture."""
    O.back(2.9, seed=51)
    O.counter((0, .15, 0), 1.7, bell=False)
    b = O.burghi()
    S1, S2 = O.sandwich(None, 1.05, 1), O.sandwich(None, 1.05, 9)
    S1.location = (-.42, .08, .82)

    def anim(t, lt, u):
        k = ease(seg(u, .55, .72))
        S2.location = (.42, .10, lerp(-1.2, .82, k))
        S2.rotation_euler = (0, .05 * math.sin(5 * lt) * k, .2)
        for o in S2.children:
            o.hide_render = k <= 0
        S1.scale = (1.05 * ease(seg(lt, .0, .2)),) * 3
        bu(T, t, lt, b, .0, .72, .0, z=.16, look=(-.7, -.6) if u < .5 else (.8, .35), wide=.5 + .5 * k, brow=.8, tilt=-.08 + .16 * k, arms=(1.5, 1.2 + 1.2 * k), blink=lt - .9)
        cam((lerp(-.25, .10, u), lerp(-1.75, -1.55, u), lerp(1.20, 1.45, u)), (.02, .4, lerp(1.08, 1.25, u)), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_today(S, T):
    """So... it was not lost today? The thought arrives: Burghi stops chewing, counts on his claws, looks at the calendar on the wall whose leaves run backwards."""
    O.back(2.7, seed=53, lamps=((1.3, 1.6, 2.8),))
    b = O.burghi()
    CA = K.empty("cal", (-.62, 1.4, 1.55))
    K.prim("cube", "ca", O.WOOD(1), CA, loc=(0, .03, .02), scale=(.29, .02, .36), size=2, bevel=.01)
    LV = []
    for i in range(9):
        e = K.empty("lvs", (0, -.004 * i, .30), CA)
        K.prim("cube", "ca", O.IVOR(), e, loc=(0, 0, -.27), scale=(.25, .0012, .27), size=2)
        K.prim("cube", "ca", mat("o_c1", (.56, .12, .015), .7), e, loc=(0, -.002, -.06), scale=(.25, .001, .05), size=2)
        for r in range(4):
            K.prim("cube", "ca", O.INK(), e, loc=(0, -.002, -.17 - .08 * r), scale=(.20, .0008, .008), size=2)
        LV.append(e)

    def anim(t, lt, u):
        for i, e in enumerate(LV):
            a = (lt * 2.2 - i * .22)
            e.rotation_euler.x = -2.9 * ease(max(0, min(1, 1 - (a % 2)))) if a > 0 else 0
        bu(T, t, lt, b, .42, .45, .12, z=.02, look=(-.85, .35), wide=lerp(.2, 1.2, u), brow=lerp(.2, -.8, u), tilt=lerp(.02, -.14, u), arms=(1.3, 2.0), blink=lt - .8)
        cam((lerp(.35, .10, u), lerp(-1.35, -1.10, u), 1.25), (.02, .6, 1.24), 24, roll=lerp(-.04, .05, u))
        return {}
    return anim


def s_before(S, T):
    """It was lost before there was any office. An evening plain long ago: grass, one flat tree, two elephants; in the middle, quite wrong, the counter with its bell; far above a gold spark sets out."""
    A.air("dusk25", 1., (0, 6, 1))
    h = L.basin if False else None
    G_ = R.sand if False else None
    gr = mat("o_gd", (.34, .22, .055), .95, bump=1.6, bscale=10, col2=(.20, .16, .045), cscale=2.2)
    K.terrain("grd", gr, (90, 70), 170, lambda x, y: .10 * K.fbm(x * .3, y * .3, 0, 3) + .9 * seg(y, 14, 40) * (1 + K.fbm(x * .1, y * .1, 2, 3)))
    q = np.random.default_rng(4)
    n = 5200
    x, y = q.uniform(-7, 7, n), q.uniform(-1.2, 13, n)
    ok = (np.abs(x) > 1.05) | (np.abs(y - 1.3) > .6)
    x, y = x[ok], y[ok]
    n = len(x)
    hh, dx = q.uniform(.10, .34, n), q.uniform(-.09, .09, n)
    V_ = np.stack([np.column_stack([x - .010, y, np.zeros(n)]), np.column_stack([x + .010, y, np.zeros(n)]), np.column_stack([x + dx, y, hh])], 1).reshape(-1, 3)
    gs = K.mesh("grs", V_, [(3 * i, 3 * i + 1, 3 * i + 2) for i in range(n)], mat("o_gs", (.62, .42, .10), .9, sss=.2), None, smooth=False)
    tr = mat("o_tr", (.10, .045, .018), .9)
    K.tube("tre", [(3.2, 8.5, -.1), (3.3, 8.5, 1.2), (3.0, 8.5, 2.3)], .13, tr, None, [1.2, .8, .6])
    for i in range(7):
        K.prim("ico_sphere", "tre", mat("o_lf", (.11, .15, .035), .9, bump=2., bscale=9), None, loc=(3.0 + 1.1 * math.cos(i * .9), 8.5 + .7 * math.sin(i * .9), 2.45 + .1 * (i % 3)), scale=(.85, .7, .22), subdivisions=4)
    EL = [H_.Elephant((-3.0, 9.5, .35), .9, 1.0, towel=False), H_.Elephant((-1.1, 12, .35), .9, .8, towel=False)]
    O.counter((0, 1.3, 0), 1.5)
    st = O.stars(500, 27, up=True, big=.7)
    SP = K.prim("uv_sphere", "sp", O.AMB(12.), None, radius=.10, segments=20, ring_count=12)

    def anim(t, lt, u):
        st(t)
        for i, e in enumerate(EL):
            r = getattr(e, "E", None) or getattr(e, "R", None)
            if r:
                r.location.x = (-3.4, -1.4)[i] + .35 * lt
        SP.location = (lerp(1.7, 1.1, u), 20, lerp(8.6, 8.0, u))
        SP.scale = (1 + .4 * math.sin(9 * t),) * 3
        cam((lerp(-1.0, .3, u), lerp(-2.3, -1.9, u), lerp(.55, .95, u)), (0, 4, lerp(1.7, 1.45, u)), 20, roll=lerp(-.04, .03, u))
        return {}
    return anim


def s_arrive(S, T):
    """And its news has reached us now. The gold spark falls through the glass roof into the tray for letters: an envelope so old that it is a fossil; it smokes."""
    O.back(2.8, seed=55, k=.7)
    O.counter((0, .45, 0), 1.7, bell=False)
    TR = K.empty("try", (0, .32, .82))
    K.prim("cube", "ty", O.WOOD(1), TR, loc=(0, 0, .012), scale=(.27, .20, .012), size=2, bevel=.006)
    for s in (-1, 1):
        K.prim("cube", "ty", O.WOOD(1), TR, loc=(s * .27, 0, .05), scale=(.010, .20, .05), size=2, bevel=.004)
        K.prim("cube", "ty", O.WOOD(1), TR, loc=(0, s * .20, .05), scale=(.28, .010, .05), size=2, bevel=.004)
    EV = R.envelope(None, 1.)
    b, z = O.burghi(), O.ziad()
    SP = K.prim("uv_sphere", "sp", O.AMB(12.), None, radius=.03, segments=20, ring_count=12)
    l = K.light("POINT", (0, 0, 0), 0, (1, .7, .3), .1)

    def anim(t, lt, u):
        k = seg(lt, .0, .55)
        p = Vector((lerp(.9, 0, k), lerp(1.4, .32, k), lerp(3.2, .87, k ** 1.6)))
        SP.location = l.location = p
        SP.hide_render = k >= 1
        l.data.energy = 40 * (k if k < 1 else math.exp(-3 * (lt - .55)))
        EV.location, EV.rotation_euler = (0, .32, .865 + .05 * abs(math.sin(9 * (lt - .55))) * math.exp(-4 * max(0, lt - .55))), (-.9, 0, .15)
        for o in [EV] + list(EV.children_recursive):
            o.hide_render = k < 1
        bu(T, t, lt, b, .55, .95, -.35, z=.18, look=(-.6, .8 - 1.6 * k), wide=1., brow=.3, tilt=-.08, arms=(1.4, 1.4), blink=9)
        z.location, z.rotation_euler = (-.78, .85, 0), (0, 0, .60)
        zi(T, t, z, (.30, -.36, 1.12, -.4, .5), None, k, yaw=.1, pitch=.22, brows=.4, blink=lt - 1.3)
        cam((lerp(.30, -.10, u), lerp(-1.45, -1.15, u), lerp(1.65, 1.45, u)), (.0, .5, 1.06), 21, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_slow(S, T):
    """This is the slowest report in the history of the office! The postman stands on the counter: a snail with a leather bag, proud; Burghi salutes it."""
    O.back(2.8, seed=57)
    O.counter((0, .10, 0), 1.9, bell=False)
    b = O.burghi()
    SN = U.snail(.62)[0]
    O.tint(SN, (.46, .20, .05), 'sn', skip='u_shl')
    BG = K.prim("cube", "bg", mat("o_bg", (.30, .125, .035), .6, bump=.5, bscale=20, coat=.3), None, scale=(.05, .022, .036), size=2, bevel=.01)
    CP = V.lathe("cp", [(.0, .05), (.05, .05), (.062, .02), (.060, .0), (.085, -.004), (.060, -.004)], O.EMER(), K.empty("cpe"), n=50)

    def anim(t, lt, u):
        x = lerp(-.46, -.34, u)
        SN.location, SN.rotation_euler = (x, -.10, .82), (0, 0, -.5)
        BG.location = (x - .03, -.175, .875)
        CP.parent.location = (x + .245, -.235, .985 + .006 * math.sin(4 * lt))
        CP.parent.scale = (.55,) * 3
        bu(T, t, lt, b, .42, .68, -.35, z=.17, look=(-.8, -.35), wide=.6, brow=.8, tilt=-.10 + .04 * math.sin(6 * lt), nod=.05, arms=(1.2, 2.75), blink=lt - .9)
        cam((lerp(-.50, -.05, ease(u)), lerp(-1.25, -1.45, u), lerp(1.05, 1.20, u)), (.02, .30, 1.06), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim
