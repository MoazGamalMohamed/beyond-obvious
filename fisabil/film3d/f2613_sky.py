"""FILM 26, scene 13: the witness in the sky. A month later the neighbour does it again, and this time an eye with a long arm flies over it and sees the sea lean."""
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
SOURCES = [(1, 1, "Science"), (3, 3, "University of Oxford"), (5, 5, "University of Oxford"), (7, 7, "University of Oxford")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_ping)), dict(t0=w(0) - .3, f=live(s_sums)), dict(t0=w(1) - .3, f=live(s_again)), dict(t0=w(2) - .3, f=live(s_learn)), dict(t0=w(3) - .3, f=live(s_swot)), dict(t0=w(4) - .3, f=live(s_ride)),
            dict(t0=w(5) - .3, f=live(s_tilt)), dict(t0=w(6) - .3, f=live(s_fish)), dict(t0=w(7) - .3, f=live(s_other)), dict(t0=w(8) - .3, f=live(s_caught))]


def beams(E, n=700, seed=2):
    """Two curtains of honey light from the ends of the long arm down to the ground."""
    D = W.Dots(n, (1, .70, .24), .9, "n_bea", E)
    q = np.random.default_rng(seed).random((n, 4))

    def f(t, L_=4., wd=.9, k=1.):
        g_ = (q[:, 0] + .8 * t) % 1
        s = np.where(q[:, 1] > .5, 1., -1.)
        x0 = 1.62 * s
        x1 = s * wd * (.15 + .85 * q[:, 2])
        D.set(np.column_stack([x0 + (x1 - x0) * g_, .35 * (q[:, 3] - .5) * (1 - .3 * g_), -.4 - L_ * g_]), k * .010 * np.sin(PI * g_) + 1e-5)
    return f


def s_ping(S, T):
    """A slow ping in space. Far out hangs something with a long arm and wings; it opens one eye."""
    O.space()
    st = O.stars(900, 91)
    E = G.earth((2.6, 9.0, -5.6), 6.2)
    G.aim(E, -40, 66, (-.3, -1, .7))
    SW, ey = G.swot((0, 1.6, .1), .62, .5)
    O.key(1.3, (0, 1.2, .2))
    K.light("SUN", (-6, -8, 7), 2.0, (1, .84, .56), .02, (0, 0, 0))
    RG = [K.prim("torus", "rg", K.pbr("n_rng", (.95, .60, .12), .4, emit=(1, .52, .08), es=.8), None, major_radius=1., minor_radius=.006, major_segments=120) for _ in range(2)]

    def anim(t, lt, u):
        st(t)
        SW.rotation_euler = (.55, .10 * math.sin(.7 * t), lerp(.9, .35, u))
        SW.location = (lerp(-.5, .05, u), 1.6, .15)
        G.Z5.look(ey, .1, .0, .062, .09 if u < .5 else 9, .3 * seg(u, .5, .7))
        for i, o in enumerate(RG):
            f = (lt / 1.3 - .5 * i)
            o.hide_render = not 0 < f % 1 < 1 or f < 0
            o.location, r = SW.location, .3 + 2.4 * (f % 1)
            o.rotation_euler, o.scale = (.9, 0, .3), (r, r, max(.01, 1 - f % 1))
        cam((lerp(-1.1, -.2, u), lerp(-1.6, -.65, u), lerp(-.55, .05, u)), (lerp(.1, .0, u), 1.6, lerp(.0, .08, u)), 21, roll=lerp(-.20, .05, u))
        return {}
    return anim


def s_sums(S, T):
    """All of this is arithmetic. Has anybody seen it with his own eye? Burghi up to his neck in paper rolls full of waves; a sheet sticks on his head."""
    f = G.flat((.30, .115, .030), 2, 2.6, 24, 1.05, 2, pipe=6, lamps=((-1.6, .9, 2.7), (1.4, .9, 2.7)))
    q = random.Random(4)
    for i in range(46):
        x, y = q.uniform(-1.9, 1.9), q.uniform(.15, 1.9)
        h = .62 * math.exp(-(x / 1.2) ** 2) + .05
        r = q.uniform(.05, .10)
        e = K.empty("rl", (x, y, q.uniform(.05, h)))
        e.rotation_euler = (q.uniform(1.2, 1.9), q.uniform(-.4, .4), q.uniform(0, 3.1))
        K.prim("cylinder", "rl", G.PAPR(), e, radius=r, depth=q.uniform(.4, .75), vertices=40)
        K.tube("rl", [((r + .003) * math.cos(a), (r + .003) * math.sin(a), .10 * math.sin(3 * a)) for a in np.linspace(0, 2 * PI, 60)], .005, G.INK(), e)
        K.prim("torus", "rl", (G.RUST(), O.EMER(), G.SAFF())[i % 3], e, loc=(0, 0, .16), major_radius=r + .004, minor_radius=.008, major_segments=40)
    b = G.burghi()
    H = bpy.data.objects["b_head"]
    SHT = O.sheet((0, 0, 0), .34, .44, 0, seed=3)
    SHT.parent, SHT.location, SHT.rotation_euler = H, (.16, -.24, .52), (1.05, .25, .2)

    def anim(t, lt, u):
        f(t, .4)
        k = ease(seg(u, .40, .55))
        bu(T, t, lt, b, 0, .90, .08 * math.sin(2 * lt), z=lerp(-.12, .05, k), look=(lerp(-.5, .1, k), lerp(-.4, .2, k)), wide=lerp(.0, .6, k), brow=-.6, tilt=.08 * math.sin(2 * lt), arms=(1.6, lerp(1.5, 2.7, k)), blink=lt - 1.0)
        SHT.rotation_euler.y = .25 + .1 * math.sin(4 * t)
        cam((lerp(-.75, .30, u), lerp(-1.65, -1.25, u), lerp(1.55, 1.25, u)), (.0, .8, lerp(.85, 1.02, u)), 20, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_again(S, T):
    """About a month later another piece of rock fell, in the same place. Evening in the fjord; first snow; a second, smaller load comes down the gully, a wave goes over from wall to wall."""
    import f2609_fist as f9
    F = G.Fjord(0, .35, "cold26", 1.35, tgt=(-3, 8.5, 1.8))
    RK = f9.rocks(150, (.05, .34), 8)
    q = np.random.default_rng(3).random((150, 5))
    DU = W.Dots(3000, (.52, .36, .17), .05, "n_dst")
    d = np.random.default_rng(4).random((3000, 6))
    SP = G.Spray(1600, 3)
    SN = W.Dots(500, (.82, .84, .68), .35, "n_flk")
    s_ = np.random.default_rng(7).random((500, 4))

    def anim(t, lt, u):
        w_ = ease(seg(u, .60, .72)) * .16
        F.water(t, w_ * math.sin(3.2 * lt), None, .02)
        go = seg(u, .08, .9) * 1.9
        for (o, r), k in zip(RK, q):
            f = max(0, go - .6 * k[0]) ** 1.6
            fl = min(1.12, f)
            x, y = -6.4 + 4.9 * fl, 9 + (2 * k[1] - 1) * (.9 - .4 * fl)
            z = max(-.8, F.h(x, y)) if fl < 1 else -1.3
            o.location = (x, y, z + r * .5 + .45 * abs(math.sin(9 * fl + 6 * k[3])) * (0 < fl < 1))
            o.rotation_euler = (12 * fl * k[4], 14 * fl, 5 * k[3])
        f = np.clip(go - .7 * d[:, 0], 0, 1.1) ** 1.6
        gr = np.clip(f * 5, 0, 1)
        DU.set(np.column_stack([-6.4 + 4.9 * f + .8 * (d[:, 1] - .5), 9 + (2 * d[:, 2] - 1) * (.9 + .4 * f), 4.4 * (1 - f) ** 1.1 + .2 + .8 * d[:, 3] * gr]), gr * (.010 + .035 * d[:, 4] ** 3) + 1e-5)
        SP.set(max(0, u - .58) * 3.4, (-1.6, 9, 0), 1.1, 1.2)
        g_ = (s_[:, 0] + .07 * t) % 1
        SN.set(np.column_stack([-2.5 + 6 * s_[:, 1] + .2 * np.sin(4 * g_ + 6 * s_[:, 2]), 4.5 + 4 * s_[:, 2], 4.4 * (1 - g_)]), .006 + .012 * s_[:, 3])
        cam((lerp(1.2, .7, u), lerp(3.6, 4.4, u), lerp(1.15, 1.55, u)), (lerp(-3.4, -2.0, ease(u)), 9.0, lerp(2.5, 1.05, ease(u))), 20, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_learn(S, T):
    """A neighbour who does not learn! Burghi at the switchboard... no: at the top of the letter of complaint, he adds a second sheet and hammers it to the door with his forehead."""
    f = G.flat((.105, .125, .042), 0, 2.6, 24, 1.1, 2, pipe=6, lamps=((-1.6, .9, 2.7), (1.6, .9, 2.7)))
    D = G.Door((.35, 2.45, 0), (.07, .16, .10), 1.05)
    G.sign(D.S, "peak")
    q = random.Random(3)
    for i in range(9):
        e = O.sheet((0, 0, 0), .26, .34, 0, seed=i)
        e.parent, e.location, e.rotation_euler = D.D, (.22 + .26 * (i % 3) + q.uniform(-.03, .03), -.075 - .004 * i, .40 + .34 * (i // 3) + q.uniform(-.03, .03)), (PI / 2, q.uniform(-.15, .15), 0)
    SH = O.sheet((0, 0, 0), .28, .36, 0, seed=12)
    b = G.burghi()

    def anim(t, lt, u):
        f(t, .4)
        n = 0
        for c in (.38, .56, .74):
            n = max(n, math.exp(-((u - c) / .030) ** 2))
        D.set(0, .3 * n, 1.2 * n, t)
        bu(T, t, lt, b, .05, lerp(1.62, 1.80, n), -2.75, z=.10, look=(.2, .1), wide=.3, brow=.8, nod=.32 * n, tilt=.04, arms=(2.3, 2.3), blink=9)
        SH.location, SH.rotation_euler = (.30, 2.30, 1.16), (PI / 2, .06, 0)
        s = .02 * n
        cam((lerp(1.45, .95, u) + s * math.sin(50 * t), lerp(-.05, .20, u), lerp(1.45, 1.25, u)), (lerp(.20, .22, u), 2.1, 1.15), 21, roll=lerp(.08, -.04, u) + s * math.sin(40 * t))
        return {}
    return anim


def s_swot(S, T):
    """And this time a satellite passed over it that measures the height of water. Above the white coast: long arm, golden body, panels; two curtains of light sweep over ice and fjords."""
    O.space()
    st = O.stars(700, 93)
    E = G.earth((0, 3.5, -8.4), 7.6)
    G.aim(E, -30, 70, (0, -.40, 1))
    SW, ey = G.swot((0, 1.8, .55), .55, .3)
    bm = beams(SW)
    O.key(1.5, (0, 1.4, .4))
    K.light("SUN", (-6, -8, 9), 2.4, (1, .84, .56), .02, (0, 0, 0))

    def anim(t, lt, u):
        st(t)
        E.rotation_euler.x += 0
        G.aim(E, lerp(-44, -18, u), lerp(66, 73, u), (0, -.40, 1))
        SW.location = (lerp(-.35, .15, u), 1.8, .60 + .03 * math.sin(t))
        SW.rotation_euler = (.10, .05 * math.sin(.9 * t), .3 + .2 * u)
        G.Z5.look(ey, .0, -.8, .062, (lt - .8) % 2.6, .2)
        bm(t, 2.2, 1.1)
        cam((lerp(-1.45, .35, u), lerp(-1.6, -1.2, u), lerp(1.55, 1.05, u)), (lerp(-.15, .08, u), 1.8, lerp(.10, .30, u)), 20, roll=lerp(-.16, .08, u))
        return {}
    return anim


def s_ride(S, T):
    """And what did it find, Ziad? Burghi hangs head down from the long arm, looks through a paper tube to the ground, cap on a string."""
    O.space()
    st = O.stars(700, 94)
    E = G.earth((0, 5.0, -8.6), 7.6)
    G.aim(E, -30, 70, (0, -.40, 1))
    SW, ey = G.swot((0, 1.5, 1.35), .95, 0)
    b = G.burghi()
    b.scale = (.72,) * 3
    TB = K.empty("tub", (0, 0, 0))
    K.mesh("tb", [(.055 * math.cos(a), y, .055 * math.sin(a)) for y in (0, -.34) for a in np.linspace(0, 2 * PI, 41)], [(i, i + 1, 42 + i, 41 + i) for i in range(40)], G.PAPR(), TB).modifiers.new("s", "SOLIDIFY").thickness = .006
    O.key(1.5, (0, 1.2, .9))

    def anim(t, lt, u):
        st(t)
        G.aim(E, lerp(-34, -26, u), 71, (0, -.40, 1))
        SW.location.z = 1.42 + .02 * math.sin(1.4 * t)
        SW.rotation_euler = (0, .04 * math.sin(1.1 * t), 0)
        G.Z5.look(ey, .5, -.7, .062, (lt - .5) % 2.2, .3)
        s = .16 * math.sin(1.9 * lt)
        bu(T, t, lt, b, 0, 0, 0, z=0, look=(.2, .35), wide=.5, brow=.4, tilt=.05, arms=(.6, 2.2), blink=lt - 1.0)
        b.rotation_euler = (0, PI + s, .1)
        b.location = (.62 + .1 * s, 1.40, 1.32)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_head"].matrix_world
        TB.location = h @ Vector((.12, -.26, .27))
        TB.rotation_euler = (h.to_euler().x, h.to_euler().y, h.to_euler().z)
        TB.scale = (.8,) * 3
        cam((lerp(-.55, .55, u), lerp(-1.35, -1.05, u), lerp(.35, .62, u)), (lerp(.25, .45, u), 1.4, .82), 20, roll=lerp(-.10, .08, u))
        return {}
    return anim


def level(par, loc, s=1.):
    """A carpenter's level: wood, brass, a bubble that moves: returns set(tilt)."""
    E = K.empty("lev", loc, par)
    E.scale = (s,) * 3
    K.prim("cube", "lv", O.WOOD(0), E, scale=(.52, .05, .055), size=2, bevel=.01)
    for x in (-.5, .5):
        K.prim("cube", "lv", O.BRASS(), E, loc=(x, 0, 0), scale=(.03, .053, .058), size=2, bevel=.006)
    K.prim("cylinder", "lv", K.pbr("n_lvg", (.45, .80, .10), .06, coat=1., emit=(.4, .8, .06), es=.25), E, loc=(0, -.045, .012), rot=(0, PI / 2, 0), radius=.032, depth=.30, vertices=30)
    B = K.prim("uv_sphere", "lv", G.IVOR(), E, loc=(0, -.068, .018), scale=(.032, .016, .016), segments=20, ring_count=12)
    for x in (-.045, .045):
        K.prim("cube", "lv", G.INK(), E, loc=(x, -.077, .012), scale=(.003, .003, .033), size=2)
    return E, B


def s_tilt(S, T):
    """It found the water tilted! One side higher than the other by about two metres. The cut model stands still, the water in it leans like a desk; a spirit level floats on it, the bubble runs to the high side; Ziad measures with his hand."""
    A.air("fjord26", 1.05, (0, 1.0, 1.))
    G.paper_((.105, .125, .042), 4.2, 28, 5.4, 3, 1)
    O.parquet(-3, 4.4, 14)
    K.prim("cube", "tb", O.WOOD(1), None, loc=(.42, 1.3, .10), scale=(1.35, .75, .10), size=2, bevel=.012)
    ST = G.Stage((.42, 1.3, 1.02), .82, L=.75)
    E, B = level(None, (0, 0, 0), .46)
    z = G.ziad()

    def anim(t, lt, u):
        k = ease(seg(u, .05, .35))
        ti = .27 * k + .008 * math.sin(3 * t)
        ST.set(t, ti)
        a = math.atan(ti / .80 * 1.05)
        E.location, E.rotation_euler = (.42, .70, 1.02 + .82 * -.10 + .040), (0, -a, 0)
        B.location.x = .115 * ease(seg(u, .15, .5))
        z.location, z.rotation_euler = (-.98, .80, 0), (0, 0, .75)
        zi(T, t, z, (.15, -.46, lerp(1.0, 1.35, k), -.2, .9), None, 1, yaw=.25, pitch=.04, brows=.6, blink=lt - .9)
        cam((lerp(-.75, .30, u), lerp(-2.1, -1.75, u), lerp(1.75, 1.60, u)), (lerp(-.25, .0, u), 1.0, 1.18), 20, roll=lerp(.05, -.04, u))
        return {}
    return anim


def fish(i=0, s=1.):
    E = K.empty("fsh", (0, 0, 0))
    E.scale = (s,) * 3
    c = ((.80, .30, .03), (.10, .34, .12), (.72, .48, .08), (.46, .13, .025))[i % 4]
    m = K.pbr("n_fs%d" % (i % 4), c, .35, coat=.7, bump=.4, bscale=50)
    K.prim("ico_sphere", "fi", m, E, scale=(.17, .055, .085), subdivisions=5)
    T_ = K.empty("ftl", (-.15, 0, 0), E)
    K.mesh("fi", [(0, 0, 0), (-.11, 0, .085), (-.075, 0, 0), (-.11, 0, -.085)], [(0, 1, 2, 3)], m, T_, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .008
    K.mesh("fi", [(.05, 0, .075), (-.08, 0, .13), (-.09, 0, .055)], [(0, 1, 2)], m, E, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .008
    for y in (-1, 1):
        K.prim("uv_sphere", "fi", G.IVOR(), E, loc=(.10, y * .045, .022), radius=.026, segments=18, ring_count=10)
        K.prim("uv_sphere", "fi", G.INK(), E, loc=(.112, y * .064, .022), radius=.013, segments=14, ring_count=8)
    K.prim("torus", "fi", G.RUST(), E, loc=(.165, 0, -.012), rot=(0, PI / 2, 0), major_radius=.014, minor_radius=.006, major_segments=20)
    return E, T_


def s_fish(S, T):
    """A tilted sea? All the fish will slide down! On a sea that leans like a roof fish after fish slides past with wide mouths; at the bottom Burghi stands with a frying pan and holds it out."""
    A.air("fjord26", 1.1, (0, 1.0, .9))
    n, m = 230, 170
    TI = .42
    X_, Y_ = np.meshgrid(np.linspace(-14, 9, n), np.linspace(-4, 30, m))
    WT = K.mesh("wt", [(0, 0, 0)] * (n * m), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], G.WATER(), None)
    K.light("SUN", (-6, -8, 7), 1.6, (1, .80, .48), .05, (0, 0, 0))
    pass
    FS = [(fish(i, 1.15), i) for i in range(11)]
    q = random.Random(4)
    PH = [(q.uniform(0, 1), q.uniform(.15, 2.2), q.uniform(.5, .85)) for _ in FS]
    b = G.burghi()
    PN = K.empty("pan", (0, 0, 0))
    V.lathe("pn", [(0, 0), (.18, 0), (.215, .055), (.200, .055), (.17, .014), (0, .014)], G.IRON(), PN, n=60)
    K.tube("pn", [(-.20, 0, .045), (-.52, 0, .06)], .018, O.WOOD(1), PN)
    h = lambda x: .30 + TI * (x + .4)

    def anim(t, lt, u):
        z = h(X_) + .025 * np.sin(3 * X_ + 3 * t + Y_) + .02 * np.sin(4 * Y_ - 2 * t)
        A.put(WT, np.stack([X_, Y_, z], -1).reshape(-1, 3))
        for ((e, tl), i), (p, y, v) in zip(FS, PH):
            f = (p + v * lt) % 1
            x = lerp(3.6, -.30, f)
            y_ = lerp(y, .32 if y < .9 else y, f)
            e.location = (x, y_, h(x) + .07 + .20 * max(0, math.sin(PI * 5 * f)) * (i % 3 == 0))
            e.rotation_euler = (.3 * math.sin(9 * t + i), math.atan(TI) * -1 + .15 * math.sin(7 * t + i), PI + .2 * math.sin(5 * t + 2 * i))
            tl.rotation_euler.z = .6 * math.sin(22 * t + i)
        bu(T, t, lt, b, -.92, .62, .75, z=.16, look=(.7, .35), wide=.6, brow=-.4, tilt=.05 * math.sin(4 * lt), arms=(1.2, 1.85), blink=lt - 1.1)
        bpy.context.view_layer.update()
        PN.location, PN.rotation_euler = O.claw(1) + Vector((.42, -.10, .02)), (0, -.12, -.15)
        cam((lerp(-.95, .15, u), lerp(-2.2, -1.85, u), lerp(1.25, 1.45, u)), (lerp(-.10, .25, u), .9, 1.02), 19, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_other(S, T):
    """And another time it leaned to the other side. Two pictures from the sky on a line with pegs: in the left one the water is high on the left, in the right one high on the right; the satellite's eye looks from one to the other."""
    A.air("night26", 1.1, (0, 1.0, 1.2))
    G.paper_((.045, .12, .085), 2.6, 24, 5.4, 3, 2)
    O.parquet(-3, 2.8, 12)
    K.tube("ln", [(-3, 1.2, 2.18), (0, 1.2, 2.06), (3, 1.2, 2.18)], .008, G.IVOR(), None)
    FR = []
    for s in (-1, 1):
        E = K.empty("frm", (s * .78, 1.2, 1.30))
        K.prim("cube", "fr", G.IVOR(), E, loc=(0, .30, .06), scale=(.68, .012, .68), size=2, bevel=.006)
        K.prim("cube", "fr", K.pbr("n_fsk", (.72, .50, .22), .8), E, loc=(0, .285, .12), scale=(.62, .004, .56), size=2)
        ST = G.Stage((0, .14, .05), .44, L=.30)
        ST.E.parent = E
        for x in (-.45, .45):
            K.prim("cube", "fr", O.WOOD(1), E, loc=(x, .27, .79), scale=(.018, .022, .07), size=2, bevel=.004)
        FR.append((E, ST, s))
    SW, ey = G.swot((0, 1.0, 2.62), .30, 0)
    b = G.burghi()
    O.lamp((0, .2, 2.75), 1., 55)
    O.key(1.2, (0, 1., 1.2))

    def anim(t, lt, u):
        for E, ST, s in FR:
            ST.set(0, .26 * s * -1)
            E.rotation_euler = (.03 * math.sin(1.6 * t + s), .025 * math.sin(1.3 * t + 2 * s), 0)
        k = ease(seg(u, .35, .6))
        bu(T, t, lt, b, 0, .35, 0, z=-.78, look=(lerp(-.8, .8, k), .4), wide=.5, brow=.3, tilt=lerp(-.22, .22, k), arms=(1.2, 1.2), blink=lt - 1.0)
        G.Z5.look(ey, lerp(-.7, .7, k), -.5, .062, 9, .2)
        cam((lerp(-1.05, .75, k), lerp(-1.75, -1.65, u), lerp(1.45, 1.35, u)), (lerp(-.35, .25, k), 1.0, 1.32), 20, roll=lerp(-.06, .06, k))
        return {}
    return anim


def s_caught(S, T):
    """They caught it while it was swinging! A flash: the big soup bowl stands frozen in the light, the soup high on one side in mid swing, a carrot in the air; Burghi with the camera behind it, triumphant."""
    f = G.flat((.105, .125, .042), 1, 2.6, 24, .95, 2, pipe=6, lamps=((-1.6, .9, 2.7), (1.6, .9, 2.7)))
    K.prim("cube", "tb", O.WOOD(1), None, loc=(0, .35, .62), scale=(1.3, .45, .04), size=2, bevel=.01)
    E, L_ = G.bowl((.18, .32, .66), 1.55)
    C_ = G.Crumbs(L_, E, 17, 3)
    CR = K.prim("cylinder", "cr", mat("n_car", (.86, .24, .012), .45, coat=.4, sss=.2), None, radius=.045, depth=.018, vertices=30, bevel=.003)
    FL = K.light("POINT", (-.45, -.55, 1.5), 0, (1, .92, .72), .12)
    b = G.burghi()
    CM = K.empty("cam26", (0, 0, 0))
    K.prim("cube", "cm", G.INK(), CM, scale=(.13, .06, .085), size=2, bevel=.014)
    K.prim("cylinder", "cm", O.BRASS(), CM, loc=(0, -.08, 0), rot=(PI / 2, 0, 0), radius=.058, depth=.06, vertices=40, bevel=.006)
    K.prim("cube", "cm", O.AMB(1.5), CM, loc=(.08, -.02, .115), scale=(.045, .03, .032), size=2, bevel=.006)

    def anim(t, lt, u):
        f(t, .4)
        fr = seg(u, .0, .28)
        ph = 5.0 * min(lt, .28 * (lt / max(u, 1e-3)))                       # time stops at the flash
        a = .080 * math.cos(ph - 5.0 * .28 * (lt / max(u, 1e-3)))
        L_.set(0, a)
        C_.set(0, a)
        CR.location = (.18 + .38, .30, 1.10 + .10 * min(1, fr)) if fr > .6 else (.18 + .30, .30, .92 + .2 * fr)
        CR.rotation_euler = (.6, .5, 0)
        FL.data.energy = 240 * math.exp(-max(0, u - .28) * 9) * (u > .28) + 8
        k = ease(seg(u, .40, .55))
        bu(T, t, lt, b, -.52, .85, .45, z=.05 + .05 * abs(math.sin(5 * lt)) * k, look=(.5, -.2 + .3 * k), wide=.4, brow=1, tilt=.06 * math.sin(5 * lt) * k, arms=(lerp(2.2, 2.7, k), lerp(2.2, 1.6, k)), blink=lt - 1.6)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_head"].matrix_world
        a_ = h @ Vector((.0, -.38, .20))
        CM.location = a_.lerp(O.claw(-1) + Vector((0, -.05, .06)), k)
        CM.rotation_euler = (0, 0, .45)
        cam((lerp(.95, .15, u), lerp(-1.55, -1.35, u), lerp(1.45, 1.25, u)), (lerp(.05, -.10, u), .5, lerp(1.0, 1.10, u)), 21, roll=lerp(.07, -.05, u))
        return {}
    return anim
