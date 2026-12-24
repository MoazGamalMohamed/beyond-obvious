"""FILM 26, scene 7: Ella island. Somebody has shaken a hut like a box: the broom on the roof, the bed on the beach, sea weed on the door mat."""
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
SOURCES = [(1, 1, "Science"), (3, 3, "Science"), (5, 5, "Science"), (7, 7, "UCL")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_isle)), dict(t0=w(0) - .3, f=live(s_window)), dict(t0=w(1) - .3, f=live(s_station)), dict(t0=w(2) - .3, f=live(s_broom)), dict(t0=g(2, .50), f=live(s_seal)), dict(t0=w(3) - .3, f=live(s_line)),
            dict(t0=w(4) - .3, f=live(s_tap)), dict(t0=w(5) - .3, f=live(s_wave)), dict(t0=w(6) - .3, f=live(s_whence)), dict(t0=w(7) - .3, f=live(s_trail)), dict(t0=w(8) - .3, f=live(s_wheel))]


PLNK = lambda i=0: K.pbr("n_pl%d" % (i % 4), ((.36, .125, .030), (.42, .155, .040), (.30, .10, .026), (.46, .19, .055))[i % 4], .85, bump=1.1, bscale=9)


def ground(x, y):
    """Beach towards -y and -x, rising to the hills behind."""
    s = .16 * (y + 1.2)
    z = max(-1.2, s if y < 1 else .35 + .05 * (y - 1)) + .05 * K.fbm(x * 1.1, y * 1.1, 3, 4)
    b = max(0, (y - 6) / 7)
    return z + 3.6 * b ** 1.3 * (1 + .55 * K.fbm(x * .22, y * .2, 5, 4)) + .3 * b * K.fbm(x * .9, y * .9, 2, 4)


def shore(k=1., tgt=(0, .6, .8), sea=True, stones=70, look="fjord26"):
    """Ella island: ochre shingle, tufts, slate hills with snow, green water in front. Returns set(t) of the sea."""
    A.air(look, k, tgt)
    m = K.pbr("n_bch", (.46, .33, .150), .95, bump=1.0, bscale=16, col2=(.24, .23, .10), cscale=1.3)
    o = K.terrain("gr", m, (34, 30), 190, lambda x, y: ground(x, y + 10), None)
    o.location = (0, 10, 0)
    o.data.materials.append(G.SNOW())
    for p in o.data.polygons:                                       # snow on the hills
        c = p.center
        if c.z > 2.5 + .7 * K.fbm(c.x * .7, c.y * .7, 4, 4) and p.normal.z > .52:
            p.material_index = 1
    K.light("SUN", (-6, -8, 7), 1.5, (1, .80, .48), .05, tgt)
    q = random.Random(11)
    for i in range(stones):
        x, y = q.uniform(-5, 5), q.uniform(-1.3, 4)
        r = q.uniform(.03, .13)
        K.prim("ico_sphere", "so", K.pbr("n_so%d" % (i % 3), ((.17, .17, .11), (.40, .25, .10), (.24, .20, .12))[i % 3], .9, bump=1.2, bscale=5), None, loc=(x, y, ground(x, y) + r * .2), rot=(q.uniform(0, 3), q.uniform(0, 3), 0), scale=(r, r * q.uniform(.6, .9), r * .6), subdivisions=3)
    for i in range(60):
        x, y = q.uniform(-5, 5), q.uniform(1.2, 6)
        for j in range(5):
            a = q.uniform(0, 6.28)
            K.tube("tu", [(x, y, ground(x, y) - .02), (x + .04 * math.cos(a), y + .04 * math.sin(a), ground(x, y) + .09), (x + .10 * math.cos(a), y + .10 * math.sin(a), ground(x, y) + q.uniform(.10, .18))], .006, G.OLIV() if i % 3 else G.SAFF(), None, [1, .8, .2])
    n, mm = 70, 40
    S_ = K.mesh("se", [(0, 0, 0)] * (n * mm), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(mm - 1) for i in range(n - 1)], G.WATER(), None)
    X_, Y_ = np.meshgrid(np.linspace(-9, 9, n), np.linspace(-9, -.4, mm))

    def f(t, up=0.):
        z = -.10 + up + .05 * np.sin(1.6 * Y_ + 1.3 * t + .4 * np.sin(X_)) + .02 * np.sin(3.3 * X_ + 2.2 * t)
        A.put(S_, np.stack([X_, Y_, z], -1).reshape(-1, 3))
    f(0)
    return f


def hut(loc=(0, 0, 0), rot=0., s=1., broken=True):
    """A small red-brown station hut 2.4 x 1.8: planks, a window, a crooked chimney; broken: planks loose, the door on one hinge. Returns (E, door set(a, t), roof empty)."""
    E = K.empty("hut", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    q = random.Random(5)
    n = 17
    for sd in (0, 1):
        for i in range(n):
            x = lerp(-1.2, 1.2, (i + .5) / n)
            if sd == 0 and (-.30 < x < .32):
                continue
            h = 1.55
            if sd == 0 and .55 < x < 1.05:
                for z0, z1 in ((0, .62), (1.22, 1.55)):
                    K.prim("cube", "hu", PLNK(i), E, loc=(x, -.9, (z0 + z1) / 2), scale=(.066, .02, (z1 - z0) / 2), size=2, bevel=.006)
                continue
            r = q.uniform(-.10, .10) if broken and q.random() < .35 else 0
            K.prim("cube", "hu", PLNK(i), E, loc=(x, -.9 + 1.8 * sd, h / 2), rot=(0, r, 0), scale=(.066, .02, h / 2 * (.8 if broken and q.random() < .15 else 1)), size=2, bevel=.006)
        for i in range(12):
            y = lerp(-.9, .9, (i + .5) / 12)
            h = 1.55 + .62 * (1 - abs(y) / .9)
            r = q.uniform(-.12, .12) if broken and q.random() < .3 else 0
            K.prim("cube", "hu", PLNK(i + 1), E, loc=(-1.2 + 2.4 * sd, y, h / 2), rot=(r, 0, 0), scale=(.02, .070, h / 2), size=2, bevel=.006)
    K.prim("cube", "hu", O.WOOD(1), E, loc=(0, 0, .02), scale=(1.18, .88, .02), size=2)
    Rf = K.empty("hrf", (0, 0, 0), E)
    for sd in (-1, 1):
        for i in range(9):
            if broken and sd == -1 and i in (6, 7):
                continue
            K.prim("cube", "hu", K.pbr("n_rf", (.085, .13, .085), .8, bump=.8, bscale=12), Rf, loc=(-1.28 + .32 * i, sd * .50, 1.90), rot=(-sd * -.60 if sd > 0 else .60, 0, q.uniform(-.06, .06) if broken else 0), scale=(.152, .66, .022), size=2, bevel=.006)
    K.prim("cylinder", "hu", G.IRON(), Rf, loc=(.72, .35, 2.35), rot=(.12, .30 if broken else 0, 0), radius=.075, depth=.8, vertices=30)
    for p, c in (((.80, -.92, .62), (.30, .03, .03)), ((.80, -.92, 1.22), (.30, .03, .03)), ((.52, -.92, .92), (.03, .03, .32)), ((1.08, -.92, .92), (.03, .03, .32)), ((-.33, -.92, .75), (.035, .03, .76)), ((.35, -.92, .75), (.035, .03, .76)), ((0, -.92, 1.50), (.36, .03, .035))):
        K.prim("cube", "hu", G.IVOR(), E, loc=p, rot=(0, .05 * broken * (c[0] > .2), 0), scale=c, size=2, bevel=.006)
    DR = K.empty("hdo", (-.29, -.93, .02), E)
    for i in range(4):
        K.prim("cube", "hu", G.SAFF() if i % 2 else mat("n_sfd", (.62, .30, .03), .85, bump=.7, bscale=30), DR, loc=(.08 + .15 * i, 0, .71), scale=(.072, .016, .70), size=2, bevel=.005)
    for z in (.3, 1.1):
        K.prim("cube", "hu", O.WOOD(1), DR, loc=(.30, -.022, z), scale=(.29, .010, .045), size=2)

    def f(a, t=0., drop=1.):
        DR.rotation_euler = (0, .16 * drop, -a)
    f(.7)
    return E, f, Rf


def kelp(x, y, z=None, s=1., rot=0., par=None):
    """A strand of sea weed on the shingle."""
    q = random.Random(int(x * 97 + y * 31))
    P, a = [(x, y)], rot
    for i in range(9):
        a += q.uniform(-.8, .8)
        P.append((P[-1][0] + .07 * s * math.cos(a), P[-1][1] + .07 * s * math.sin(a)))
    K.tube("ke", [(p[0], p[1], (ground(*p) if z is None else z) + .018) for p in P], .020 * s, K.pbr("n_kel", (.10, .15, .02), .3, coat=.8, bump=.6, bscale=20), par, [.4, 1, 1.3, .8, 1.3, .8, 1.3, .8, 1, .2])


def star(loc, s=1., par=None, col=(.80, .22, .02)):
    e = K.empty("sst", loc, par)
    for i in range(5):
        a = 2 * PI * i / 5 + .3
        K.tube("ss", [(0, 0, .02), (.06 * s * math.cos(a), .06 * s * math.sin(a), .018), (.12 * s * math.cos(a), .12 * s * math.sin(a), .008)], .026 * s, K.pbr("n_sst", col, .8, bump=1.2, bscale=60), e, [1.1, .9, .25])
    return e


def s_isle(S, T):
    """Wind; the hut on its island, crooked, planks missing, the door swings on one hinge; behind it hills with snow and green water. A tin mug rolls past."""
    f = shore(1.1)
    E, d, R_ = hut((.25, 2.6, ground(.25, 2.6) - .05), .18, 1.15)
    CP = K.empty("mug", (0, 0, 0))
    V.lathe("mg", [(0, 0), (.06, 0), (.065, .12), (.058, .12), (.054, .01), (0, .01)], O.EMER(), CP, n=40)
    for i in range(7):
        kelp(-2.0 + .7 * i, .9 + .35 * math.sin(3 * i), None, 1.4, i)

    def anim(t, lt, u):
        f(t)
        d(.9 + .55 * math.sin(1.9 * t) + .1 * math.sin(5 * t))
        x = lerp(1.6, -1.6, u)
        CP.location, CP.rotation_euler = (x, .35, ground(x, .35) + .075), (PI / 2, -x / .065, 0)
        cam((lerp(-2.2, -.6, u), lerp(-2.0, -1.4, u), lerp(.95, 1.25, u)), (lerp(-.1, .15, u), 2.0, lerp(1.25, 1.30, u)), 20, roll=lerp(-.07, .04, u))
        return {}
    return anim


def s_window(S, T):
    """Oh my, who has broken this hut? Burghi's head pops out of the broken window from the inside, a curtain over one eye, a fish in the frame beside him."""
    f = shore(1.1, (0, 1.2, 1.2))
    z0 = ground(0, 2.0)
    E, d, R_ = hut((-.9, 2.35, z0 - .02), 0, 1.25)
    b = G.burghi()
    CU = K.mesh("cu", [(0, 0, 0)] * 600, [(j * 30 + i, j * 30 + i + 1, (j + 1) * 30 + i + 1, (j + 1) * 30 + i) for j in range(19) for i in range(29)], G.SAFF(), None)
    CU.modifiers.new("s", "SOLIDIFY").thickness = .006
    a_, b_ = np.meshgrid(np.linspace(0, 1, 30), np.linspace(0, 1, 20))

    def anim(t, lt, u):
        f(t)
        d(.8 + .3 * math.sin(2 * t))
        k = ease(seg(u, .0, .18))
        bu(T, t, lt, b, .10, lerp(1.75, 1.02, k), .10 * math.sin(2 * lt), z=z0 + .30, look=(.7 * math.sin(2.4 * lt), .1), wide=.8, brow=-.6, tilt=.08 * math.sin(3 * lt), arms=(1.9, 1.9), blink=lt - 1.0)
        w_ = .22 * np.sin(6 * b_ + 4 * t + 3 * a_) * b_
        x, y, z = -.27 + .26 * a_ + .5 * w_ - .25 * b_, 1.17 - .35 * b_ - .3 * np.abs(w_), z0 + 1.55 - .52 * b_ + .25 * b_ * (.6 + .4 * np.sin(3 * t))
        A.put(CU, np.stack([x, y, z], -1).reshape(-1, 3))
        cam((lerp(.95, .15, u), lerp(-.95, -.55, u), z0 + lerp(1.45, 1.25, u)), (lerp(.05, .10, u), 1.1, z0 + 1.20), 21, roll=lerp(.09, -.04, u))
        return {}
    return anim


def s_station(S, T):
    """A station for scholars; luckily it stood empty. Inside: a bunk on its side, a table on the ceiling beam, a kettle on the nail, light through the missing planks; Ziad lifts an empty mug."""
    A.air("cold26", .8, (0, .8, 1.))
    O.parquet(-3, 3, 5)
    q = random.Random(2)
    for i in range(44):
        x = -4.4 + .205 * i
        if i in (12, 13, 21, 29, 30):
            continue
        K.prim("cube", "wl", PLNK(i), None, loc=(x, 2.6, 1.6), rot=(0, q.uniform(-.03, .03), 0), scale=(.095, .03, 1.7), size=2, bevel=.008)
    K.terrain("hl", G.SNOW(), (30, 12), 60, lambda x, y: 1.2 + .8 * K.fbm(x * .3, y * .3, 3, 4), None).location = (0, 12, -1.4)
    for x in (-2.6, 0, 2.6):
        K.prim("cube", "bm", O.WOOD(1), None, loc=(x, 1.2, 2.75), scale=(.08, 2., .08), size=2, bevel=.01)
    B, bl = G.bed((1.45, 1.95, .55), 1.35, .95)
    B.rotation_euler = (0, 1.15, 1.45)
    e = K.empty("tb", (-.95, 1.7, 2.62), None)
    e.rotation_euler = (PI, .25, .3)
    K.prim("cylinder", "tb", O.WOOD(0), e, loc=(0, 0, .5), radius=.42, depth=.05, vertices=60, bevel=.01)
    for a in (0, 2.1, 4.2):
        K.tube("tb", [(.28 * math.cos(a), .28 * math.sin(a), 0), (.20 * math.cos(a), .20 * math.sin(a), .5)], .022, O.WOOD(1), e)
    KT = K.empty("ktl", (.35, 2.45, 1.75))
    V.lathe("kt", [(0, 0), (.13, 0), (.155, .05), (.13, .17), (.05, .20), (.02, .23), (0, .235)], G.COP(), KT, n=60)
    K.tube("kt", [(.12, 0, .07), (.21, 0, .11), (.25, 0, .20)], .022, G.COP(), KT, [1.2, .9, .6])
    K.tube("kt", [(-.10, 0, .17), (-.05, 0, .30), (.05, 0, .30), (.10, 0, .17)], .010, O.BRASS(), KT)
    for i in range(9):
        O.sheet((q.uniform(-1.8, 1.8), q.uniform(.2, 1.9), .012), .22, .30, q.uniform(0, 6), seed=i)
    for i in range(8):
        kelp(q.uniform(-1.6, 1.6), q.uniform(.1, 1.6), .0, 1.2, i)
    star((-.35, .35, .01), 1.2)
    SH = K.light("SPOT", (-.8, 6.5, 4.6), 900, (1, .82, .5), .15, (.2, .6, .4), angle=42)
    O.key(.9, (0, .8, 1.1))
    z = G.ziad()
    CP = K.empty("mug", (0, 0, 0))
    V.lathe("mg", [(0, 0), (.045, 0), (.05, .09), (.044, .09), (.040, .01), (0, .01)], O.EMER(), CP, n=40)

    def anim(t, lt, u):
        bl(0, 1., .02)
        KT.rotation_euler.y = .25 * math.sin(2.2 * t)
        z.location, z.rotation_euler = (-.25, .95, 0), (0, 0, .1)
        P = Vector((.18, .50, 1.18))
        zi(T, t, z, (.34, -.40, 1.18, -.3, .9), None, 1, yaw=lerp(-.35, .25, ease(u)), pitch=.10, brows=.45, lids=.1, blink=lt - 1.2)
        bpy.context.view_layer.update()
        CP.location = z.matrix_world @ Vector((.335, -.47, 1.20))
        CP.rotation_euler = (.2, .7 + .5 * math.sin(2 * lt), 0)
        cam((lerp(1.55, .35, u), lerp(-1.85, -1.55, u), lerp(1.05, 1.45, u)), (lerp(.25, -.02, u), 1.0, 1.22), 19, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_broom(S, T):
    """A broom on the roof! It stands on the ridge like a weather cock and turns in the wind; a small fat bird sits on it and is not amused."""
    f = shore(1.1, (0, 2.0, 2.2), stones=10)
    z0 = ground(0, 2.6)
    E, d, R_ = hut((0, 2.6, z0), .35, 1.1)
    BR = K.empty("brm", (.0, 2.6, z0 + 2.42))
    K.tube("br", [(0, 0, 0), (0, 0, .95)], .020, O.WOOD(0), BR)
    q = random.Random(4)
    for i in range(46):
        a, r = q.uniform(0, 6.28), .085 * q.random() ** .5
        K.tube("br", [(r * .5 * math.cos(a), r * .4 * math.sin(a), .93), (r * 2.1 * math.cos(a), r * 1.2 * math.sin(a), 1.32 + .05 * q.random())], .006, G.SAFF(), BR)
    K.prim("torus", "br", G.RUST(), BR, loc=(0, 0, .99), scale=(1, .8, 1.4), major_radius=.052, minor_radius=.016, major_segments=30)
    import wire as W_
    bd = W_.bird((0, 0, 0), 1.1, (.80, .42, .06), 1)
    bE = bd[0] if isinstance(bd, tuple) else getattr(bd, "E", bd)
    b = G.burghi()

    def anim(t, lt, u):
        f(t)
        BR.rotation_euler = (.10 * math.sin(3 * t), .16 * math.sin(2.1 * t), .9 * math.sin(1.6 * t))
        bpy.context.view_layer.update()
        bE.location = BR.matrix_world @ Vector((0, 0, 1.36))
        bE.rotation_euler = (0, .1 * math.sin(3 * t), .9 * math.sin(1.6 * t))
        bu(T, t, lt, b, -1.75, 1.7, -2.3, z=ground(-1.75, 1.7) + .06 * abs(math.sin(5 * lt)), look=(0, .9), wide=.7, brow=.3, nod=-.2, tilt=.1, arms=(1.2, 2.9), blink=9)
        cam((lerp(-1.2, -.35, u), lerp(-.75, -.45, u), z0 + lerp(.75, 1.25, u)), (lerp(-.35, -.10, u), 2.2, z0 + lerp(1.95, 2.35, u)), 18, roll=lerp(-.12, .05, u))
        return {}
    return anim


def seal(loc=(0, 0, 0), s=1.):
    """A sleepy round seal in the blanket: returns (E, head)."""
    E = K.empty("sel", loc)
    E.scale = (s,) * 3
    m = K.pbr("n_sea", (.62, .55, .36), .35, coat=.6, bump=.2, bscale=14, col2=(.36, .30, .17), cscale=6)
    H = K.empty("seh", (0, .66, .84), E)
    K.prim("ico_sphere", "sl", m, H, scale=(.205, .20, .18), subdivisions=5)
    for x in (-1, 1):
        K.prim("ico_sphere", "sl", G.IVOR(), H, loc=(x * .055, -.165, -.030), scale=(.070, .055, .050), subdivisions=4)
        K.tube("sl", [(x * .05, -.182, .075), (x * .085, -.180, .060), (x * .12, -.160, .075)], .009, G.INK(), H)
        for k in (-1, 0, 1):
            K.tube("sl", [(x * .08, -.205, -.03 + .015 * k), (x * .26, -.20, -.03 + .045 * k)], .003, G.INK(), H)
        K.prim("ico_sphere", "sl", m, E, loc=(x * .34, .32, .68), rot=(0, x * .5, x * -.6), scale=(.17, .07, .03), subdivisions=4)
    K.prim("uv_sphere", "sl", G.INK(), H, loc=(0, -.215, .005), scale=(.034, .02, .024), segments=20, ring_count=12)
    return E, H


def s_seal(S, T):
    """And a bed on the beach! The brass bed stands with two feet in the water, a wave goes under it; under the patchwork sleeps a seal."""
    f = shore(1.1, (0, .2, .6), stones=40)
    B, bl = G.bed((.10, -.75, .02), -.35, 1.0)
    E, H = seal((0, 0, 0), 1.)
    E.parent = B
    for i in range(5):
        kelp(-1.4 + .7 * i, -.1 + .2 * math.sin(i * 2), None, 1.3, i)
    star((-.95, .35, ground(-.95, .35) + .01), 1.3)

    def anim(t, lt, u):
        f(t, .24 + .06 * math.sin(1.3 * lt))
        br = .5 + .5 * math.sin(2.4 * lt)
        B.location.z = .0 + .035 * math.sin(1.3 * lt)
        B.rotation_euler = (.02 * math.sin(1.3 * lt), .03 * math.sin(1.1 * lt), -.35)
        bl(2.4 * lt, 1., .22 + .05 * br)
        H.scale = (1 + .02 * br, 1, 1 + .04 * br)
        cam((lerp(-1.75, -1.0, u), lerp(-2.0, -1.75, u), lerp(1.75, 1.45, u)), (lerp(.0, .20, u), lerp(-.55, -.35, u), .62), 23, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_line(S, T):
    """And the water came up to here, eighty metres. We run low over the shingle from the sea: wrack, sea stars, a crab on the door mat, up to Ziad's shoes at the door with the end of the tape."""
    f = shore(1.1, (0, 2, .4), stones=50)
    z0 = ground(.2, 4.6)
    E, d, R_ = hut((.2, 5.1, z0 - .03), 0, 1.0)
    q = random.Random(8)
    for i in range(26):
        y = lerp(-.8, 3.9, i / 25)
        kelp(q.uniform(-1.0, 1.1), y, None, q.uniform(1., 1.6), q.uniform(0, 6))
    for i, (x, y) in enumerate(((-.45, .4), (.55, 1.3), (-.30, 2.3), (.40, 3.0))):
        star((x, y, ground(x, y) + .02), 1.2, None, ((.80, .22, .02), (.86, .50, .04))[i % 2])
    TP = K.tube("tp", [(.05 + .02 * math.sin(y), y, ground(.05, y) + .035) for y in np.linspace(-.9, 3.95, 60)], .013, G.SAFF(), None)
    z = G.ziad()
    zz = ground(-.35, 4.0)

    def anim(t, lt, u):
        f(t, .05 * math.sin(1.3 * t))
        d(.5 + .2 * math.sin(2 * t))
        z.location, z.rotation_euler = (-.32, 4.05, zz), (0, 0, .05)
        zi(T, t, z, (.24, -.40, .95, -.2, .8), None, 1, yaw=.05, pitch=.18, brows=.35, blink=lt - 2.2)
        y = lerp(-1.4, 1.75, ease(u))
        cam((lerp(.35, -.05, u), y, ground(.1, y) + lerp(.28, .95, u ** 1.5)), (lerp(.1, -.12, u), y + 1.8, ground(0, y + 1.8) + lerp(.10, 1.05, u ** 1.5)), 19, roll=lerp(-.09, .04, u))
        return {}
    return anim


def s_tap(S, T):
    """Has somebody forgotten to turn off the tap? On the hill stands a brass tap as tall as a tower; a drop as large as he is hangs from it; he hangs on the wheel and turns."""
    f = shore(1.1, (0, 2.0, 1.8), stones=30)
    z0 = ground(.9, 3.2)
    E = K.empty("tap", (.85, 3.2, z0))
    K.tube("ta", [(.55, .3, -.3), (.55, .3, 2.1), (.45, .28, 2.35), (.2, .2, 2.5), (-.35, 0, 2.5), (-.62, -.1, 2.40), (-.70, -.12, 2.15)], .20, O.BRASS(), E, [1.2, 1, 1, 1, 1, .95, .95])
    K.prim("torus", "ta", O.BRASS(), E, loc=(-.70, -.12, 2.14), major_radius=.19, minor_radius=.05, major_segments=50)
    K.prim("cylinder", "ta", O.BRASS(), E, loc=(.02, .12, 2.75), radius=.09, depth=.45, vertices=30)
    WH = K.empty("whl", (.02, .12, 3.0), E)
    K.prim("torus", "ta", G.RUST(), WH, major_radius=.40, minor_radius=.055, major_segments=70)
    for a in range(3):
        c, s = .4 * math.cos(a * PI / 3), .4 * math.sin(a * PI / 3)
        K.tube("ta", [(-c, -s, 0), (c, s, 0)], .035, G.RUST(), WH)
    DP = K.prim("ico_sphere", "dp", K.pbr("n_drp", (.05, .42, .30), .05, coat=1., sss=.2), None, subdivisions=5, radius=.17)
    b = G.burghi()
    b.scale = (.72,) * 3

    def anim(t, lt, u):
        f(t)
        a = .55 * math.sin(2.8 * lt)
        WH.rotation_euler.z = a
        p = Vector((.85 + .02, 3.2 + .12, z0 + 3.0))
        r = .42
        bu(T, t, lt, b, p.x - r * math.cos(a), p.y - r * math.sin(a) - .10, .15 + .5 * a, z=p.z - .93, look=(.2, .2), wide=.6, brow=-.6, tilt=.12 * math.sin(5.6 * lt), arms=(2.9, 2.9), blink=lt - .9)
        b.rotation_euler.y = .18 * math.sin(5.6 * lt)
        k = (lt * .75) % 1
        g_ = seg(k, .55, 1)
        DP.location = (.85 - .70, 3.2 - .12, z0 + 2.05 - 2.6 * g_ ** 2)
        DP.scale = (seg(k, 0, .5) * (1 - .25 * g_),) * 2 + (seg(k, 0, .5) * (1 + .5 * g_),)
        cam((lerp(-1.1, -.25, u), lerp(.35, .65, u), z0 + lerp(.85, 1.65, u)), (lerp(.35, .50, u), 3.1, z0 + lerp(1.75, 2.15, u)), 18, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_wave(S, T):
    """No: a wave, four metres high. Where the hut stands the wave stands up once more out of memory, green glass, higher than the roof, foam on its edge; Ziad raises his arm and does not reach half of it."""
    f = shore(1., (0, 1.4, 1.2), stones=30)
    z0 = ground(.9, 2.8)
    E, d, R_ = hut((1.15, 2.9, z0 - .03), .1, .85)
    n, m = 110, 46
    m_ = K.pbr("n_mem", (.05, .52, .36), .04, coat=1., alpha=.55, sss=.2)
    WV = K.mesh("wv", [(0, 0, 0)] * (n * m), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], m_, None)
    X.thin(WV)
    U_, V_ = np.meshgrid(np.linspace(-8, 8, n), np.linspace(0, 1, m))
    FO = W.Dots(2600, (.80, .88, .70), .30, "n_foa")
    q = np.random.default_rng(6).random((2600, 5))
    z = G.ziad()
    zz = ground(-.35, 1.1)

    def crest(x, v, t, k):
        """v 0 foot behind .. 1 lip: a profile that rises and curls to -y."""
        h = 2.75 * k * (1 + .06 * np.sin(1.7 * x + 1.5 * t))
        a = v * 2.55
        y = 2.25 + .12 * np.sin(1.1 * x + t) - (.35 + .55 * np.sin(np.clip(a - .9, 0, 9) * .95)) * k * v * 1.1 + .55 * (1 - v) ** 2
        z_ = zz - .15 + h * np.sin(np.minimum(a, 2.1) * .748)  - .30 * k * np.clip(a - 2.1, 0, 1) ** 1.2
        return y, z_

    def anim(t, lt, u):
        f(t)
        k = ease(seg(u, .08, .55)) + .02 * math.sin(3 * t)
        y, z_ = crest(U_, V_, t, max(.02, k))
        A.put(WV, np.stack([U_, y, z_], -1).reshape(-1, 3))
        x = -8 + 16 * q[:, 0]
        y, z_ = crest(x, .90 + .10 * q[:, 1], t, max(.02, k))
        FO.set(np.column_stack([x, y - .10 * q[:, 2], z_ + .16 * (q[:, 3] - .3) * k + .03 * np.sin(5 * t + 9 * q[:, 4])]), k * (.010 + .030 * q[:, 4] ** 3) + 1e-5)
        z.location, z.rotation_euler = (-.42, 1.05, zz), (0, 0, .30)
        r = ease(seg(u, .30, .55))
        zi(T, t, z, (lerp(.35, .30, r), lerp(-.35, -.12, r), lerp(1.1, 2.0, r), -.3, .8), None, 1, yaw=.20, pitch=lerp(0, -.18, r), brows=.6, lids=.15, blink=lt - .8)
        cam((lerp(-1.1, .05, u), lerp(-2.25, -1.95, u), zz + lerp(1.15, 1.0, u)), (lerp(-.05, .10, u), 1.5, zz + lerp(1.05, 1.50, u)), 18, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_whence(S, T):
    """And where did it come from? Burghi on a rock at the water, a kelp moustache on his face, two mugs as field glasses; he turns along the horizon."""
    f = shore(1.1, (0, .2, .9), stones=60)
    K.prim("ico_sphere", "rk", G.SLATE(), None, loc=(0, .35, -.02), scale=(.62, .45, .30), subdivisions=5)
    b = G.burghi()
    H = bpy.data.objects["b_head"]
    K.tube("ms", [(-.22, -.26, .10), (-.12, -.31, .125), (0, -.315, .115), (.12, -.31, .125), (.22, -.26, .10)], .030, K.pbr("n_kel", (.10, .15, .02), .3, coat=.8, bump=.6, bscale=20), H, [.4, 1.3, 1, 1.3, .4])
    MG = []
    for s in (-1, 1):
        e = K.empty("mg%d" % s, (s * .115, -.30, .27), H)
        e.rotation_euler = (PI / 2, 0, 0)
        V.lathe("mg", [(.085, 0), (.095, .17), (.085, .17), (.075, 0)], O.EMER(), e, n=40)
        MG.append(e)

    def anim(t, lt, u):
        f(t, .03 * math.sin(1.3 * t))
        k = ease(seg(u, .60, .78))
        for e in MG:
            e.location = (e.location.x, lerp(-.30, -.36, k), lerp(.27, .02, k))
            e.hide_render = False
        a = .75 * math.sin(1.5 * lt) * (1 - k)
        bu(T, t, lt, b, 0, .32, a, z=.26, look=(0, .0), wide=.4, brow=-.3, tilt=.08 * math.sin(2 * lt), arms=(lerp(2.55, 1.9, k), lerp(2.55, 1.9, k)), blink=lt - 1.5)
        cam((lerp(-.95, .10, u), lerp(-1.75, -1.35, u), lerp(.75, 1.15, u)), (.02, .4, lerp(1.10, 1.22, u)), 21, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_trail(S, T):
    """Come, we follow the trace: seventy kilometres inland. We fly low over green water into the mouth between two walls; the little boat with the lantern below us draws a line of light."""
    F = G.Fjord(0, 1, "fjord26", 1.)
    B = O.boat(.30)
    B = B[0] if isinstance(B, tuple) else getattr(B, "E", B)
    LP = K.light("POINT", (0, 0, 0), 14, (1, .62, .24), .05)
    LG = K.prim("uv_sphere", "lg", O.AMB(3.), None, radius=.035, segments=20, ring_count=12)
    WK = W.Dots(500, (.70, .90, .62), .35, "n_wak")
    q = np.random.default_rng(3).random((500, 4))

    def anim(t, lt, u):
        F.water(t, .0, None, .022)
        y = lerp(1.2, 6.8, u)
        x = .45 * math.sin(.55 * y)
        h = math.atan(.45 * .55 * math.cos(.55 * y))
        B.location, B.rotation_euler = (x, y, .03 + .015 * math.sin(3 * t)), (.04 * math.sin(2 * t), .05 * math.sin(2.7 * t), PI / 2 - h)
        LG.location = (x, y + .05, .42)
        LP.location = (x, y - .1, .50)
        d = q[:, 0] * 2.8
        s = np.sign(q[:, 1] - .5)
        yy = y - .25 - d
        WK.set(np.column_stack([.45 * np.sin(.55 * yy) + s * (.06 + .20 * d) + .04 * (q[:, 2] - .5), yy, .03 + .01 * np.sin(9 * yy)]), .010 * np.exp(-d * .7) * (.4 + q[:, 3]))
        cam((x * .6 + lerp(-.8, .5, u), y - lerp(3.4, 2.7, u), lerp(1.9, .95, u)), (x * .8, y + 1.6, lerp(.45, .85, u)), 18, roll=lerp(.10, -.08, u))
        return {}
    return anim


def s_wheel(S, T):
    """Seventy? I have only one wheel! He looks down at it; it spins on the wet shingle and throws gravel, and he does not move at all; Ziad pulls him by the cap into the boat."""
    f = shore(1.1, (0, .5, .7), stones=60)
    b = G.burghi()
    D = W.Dots(260, (.45, .32, .15), .05, "n_grv")
    q = np.random.default_rng(4).random((260, 5))
    zz = ground(0, .45)

    def anim(t, lt, u):
        f(t)
        k = seg(u, .40, .52) * (1 - .6 * seg(u, .85, 1))
        s = math.sin(30 * t) * .012 * k
        bu(T, t, lt, b, s, .45, -.55, z=zz + .02 * k * abs(math.sin(26 * t)), look=(lerp(.2, .1, u), lerp(-.1, -.95, ease(seg(u, .2, .4)))), wide=.7, brow=-.8, nod=.18 * ease(seg(u, .2, .4)), tilt=.06 * math.sin(4 * lt), arms=(2.2 + .5 * math.sin(9 * lt) * k, 2.2 - .5 * math.sin(9 * lt) * k), blink=lt - .8)
        for o in bpy.data.objects:
            if o.name.startswith("b_wheel"):
                o.rotation_euler.x = 25 * t * k
        g_ = (q[:, 0] + 1.4 * t) % 1
        v = .5 + q[:, 1]
        P = np.column_stack([.05 + 1.5 * g_ * v * .55 + .1 * (q[:, 2] - .5), .45 + .9 * g_ * v * .8 * (q[:, 3] - .2), zz + .05 + 2.6 * v * g_ * (1 - g_) * .55])
        D.set(P, k * (.006 + .016 * q[:, 4] ** 2) + 1e-5)
        cam((lerp(-1.25, -.35, u), lerp(-1.45, -1.05, u), zz + lerp(.95, .50, u)), (.05, .45, zz + lerp(.95, .72, u)), 20, roll=lerp(.09, -.06, u))
        return {}
    return anim
