"""FILM 27, scene 8: no landing. The sea looks so soft; but his feathers drink water, and he would never rise again."""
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
SOURCES = [(1, 1, "Science Learning Hub")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_soft)), dict(t0=w(0) - .3, f=live(s_tired)), dict(t0=g(0, .60), f=live(s_reach)), dict(t0=w(1) - .3, f=live(s_cannot)), dict(t0=g(1, .36), f=live(s_two)), dict(t0=w(2) - .3, f=live(s_wet)),
            dict(t0=w(3) - .3, f=live(s_heavy)), dict(t0=g(3, .50), f=live(s_sink)), dict(t0=w(4) - .3, f=live(s_floats)), dict(t0=w(5) - .3, f=live(s_tub)), dict(t0=e(5) + .15, f=live(s_offended)), dict(t0=w(6) - .3, f=live(s_ears)),
            dict(t0=w(7) - .3, f=live(s_nowhere)), dict(t0=g(7, .56), f=live(s_bottle)), dict(t0=w(8) - .3, f=live(s_there))]


def s_soft(S, T):
    """The sea looks so soft: in the evening light it is a green quilt with buttons, at the horizon stand the brass bars of a bed, two huge pillows float; the bird sails over it with heavy eyelids."""
    P.air("dusk27", 1.05, (0, 5, 1))
    P.sun((13, 150, 12), 8.)
    n = 220
    X_, Y_ = np.meshgrid(np.linspace(-26, 26, n), np.linspace(-6, 34, n))
    qm = K.pbr("g_qui", (.022, .24, .165), .62, sss=.12, coat=.25, bump=.25, bscale=40)
    QL = K.mesh("qlt", np.zeros((n * n, 3)), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], qm, None)
    BT = [K.prim("uv_sphere", "btn", O.GOLD(), None, scale=(.10, .10, .05), segments=20, ring_count=12) for _ in range(70)]
    bp = [(i * 1.7 + .85 * (j % 2), j * 1.7) for j in range(14) for i in range(-2 - j // 2, 3 + j // 2)][:70]
    for i in range(13):
        K.prim("cylinder", "bar", O.BRASS(), None, loc=(-9 + 1.5 * i, 31, 2.2), radius=.17, depth=7.0 + 1.6 * math.sin(PI * i / 12), vertices=30)
    K.tube("bar", [(-9.4, 31, 5.4), (-6, 31, 6.4), (0, 31, 7.1), (6, 31, 6.4), (9.4, 31, 5.4)], .30, O.BRASS(), None)
    for s in (-1, 1):
        K.prim("uv_sphere", "bar", O.GOLD(), None, loc=(s * 9.4, 31, 6.0), radius=.6, segments=30, ring_count=20)
        o = K.prim("cube", "pil", mat("g_pil", (.88, .72, .42), .8, sss=.2, bump=.3, bscale=30), None, loc=(s * 4.2, 27.5, 1.6), rot=(-.75, 0, s * .08), scale=(3.3, 1.9, .8), size=2, bevel=.7)
    B = P.Bird(2.0, "fly", loc=(0, 5.0, 1.9))
    P.key(.9, (0, 5, 1.5))
    f = lambda x, y, t: -.55 + .16 * np.abs(np.sin(PI * (x / 1.7 + (y / 1.7) / 2)) * np.sin(PI * (x / 1.7 - (y / 1.7) / 2))) ** .5 + .22 * np.sin(.55 * y - 1.1 * t + .3 * x) + .10 * np.sin(.9 * x + .8 * t)

    def anim(t, lt, u):
        A.put(QL, np.stack([X_, Y_, f(X_, Y_, t)], -1).reshape(-1, 3))
        for o, (x, y) in zip(BT, bp):
            o.location = (x, y, float(f(np.array(float(x)), np.array(float(y)), t)) + .02)
        B.set(t, 6., .8, blink=.06 + .05 * math.sin(2 * t), wide=-.4, brow=-.6, nod=.12 + .06 * math.sin(1.4 * t))
        B.E.location.x = lerp(.8, -.5, u)
        cam((lerp(-2.4, .4, u), lerp(-1.6, -2.2, u), lerp(1.0, 2.3, u)), (0, 8, lerp(1.7, 1.25, u)), 19, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_tired(S, T):
    """We are tired! Come, we land on the water. Burghi lies over the arm rest, tongue... pillow askew, one arm hangs down; the wings beat slower."""
    P.air("dusk27", 1.05, (0, 2, 2.8))
    P.sun((-10, 150, 12), 8.)
    sea, cl = P.Sea(-3.2), P.Clouds(9, 31)
    A_ = P.Ride(loc=(0, 2.4, 2.))
    P.key(1.)

    def anim(t, lt, u):
        sea.set(t, 5.)
        cl.set(t, 4.)
        A_.set(T, t, lt, 4.2, .9, .06, bk=dict(x=.10, rot=.25, look=(.3, -.3), wide=-.2, brow=-.8, tilt=.42 + .06 * math.sin(2 * lt), nod=.12, arms=(1.0, .6), blink=(lt - .5) % 1.3), zk=dict(brows=.2, yaw=.1), zh=((.26, -.36, 1.12, -.6, .7), None))
        cam((lerp(1.5, -.2, u), lerp(-.7, -.4, u), lerp(2.95, 3.35, u)), (.05, 2.1, 3.16), 21, roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_reach(S, T):
    """Only five minutes! From below, near the waves: his arm with five... with two claws reaches down longingly; a wave stretches up."""
    P.air("dusk27", 1.1, (0, 2, 1))
    P.sun((9, 150, 14), 8.)
    sea = P.Sea(-.45)
    A_ = P.Ride(loc=(0, 2.4, .95), z=False)
    P.key(.9, (0, 2, 1.4))

    def anim(t, lt, u):
        sea.set(t, 6., .16)
        A_.set(T, t, lt, 5., .7, .28, bk=dict(x=.22, rot=.1, look=(.4, -.7), wide=.9, brow=.8, tilt=.40, nod=.2, arms=(1.5, .35 + .15 * math.sin(6 * lt)), blink=lt - 1.0))
        cam((lerp(1.9, .9, u), lerp(-1.4, -1.1, u), lerp(-.05, .55, u)), (.15, 2.0, lerp(1.55, 1.75, u)), 20, roll=lerp(.12, -.05, u))
        return {}
    return anim


def s_cannot(S, T):
    """He can't. Ziad has pulled a big feather out of his pocket and holds a small brass jug above it; he looks at us and shakes his head."""
    P.air("dusk27", 1.0, (0, 2, 2.8))
    sea, cl = P.Sea(-3.2), P.Clouds(9, 33)
    A_ = P.Ride(b=False, seat=False)
    P.key(1.)
    F, _ = P.feather(.80, .085, "mid", A_.P)
    J = K.empty("jug", (0, 0, 0), A_.P)
    V.lathe("jg", [(0, 0), (.045, 0), (.06, .03), (.05, .08), (.030, .115), (.040, .14), (.034, .14), (.024, .115), (0, .10)], O.BRASS(), J, n=40)
    K.tube("jg", [(.05, 0, .10), (.09, 0, .09), (.085, 0, .035), (.05, 0, .03)], .007, O.BRASS(), J)

    def anim(t, lt, u):
        sea.set(t, 5.)
        cl.set(t, 4.)
        a, b_ = (.20, -.42, 1.22, -.5, .85), (-.30, -.42, 1.42, -.2, .9)
        A_.set(T, t, lt, 6., .7, zk=dict(yaw=.16 * math.sin(6.5 * lt) * (u < .6), brows=.5, pitch=.08), zh=(a, b_))
        z0 = Vector((0, .64, A_.top - .86))
        F.location, F.rotation_euler = z0 + Vector((.24, -.42, 1.24)), (.15, .25, 1.35)
        J.location, J.rotation_euler = z0 + Vector((-.24, -.47, 1.40)), (0, .9 * seg(u, .5, .9), 0)
        cam((lerp(-1.1, .10, u), lerp(.65, .95, u), lerp(3.35, 3.55, u)), (-.02, 2.75, 3.28), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_two(S, T):
    """His feathers do not keep the water out as they should: two feathers side by side; on the one of a duck the drops roll off like pearls; into the one of B6 they sink, and leave dark stains."""
    P.air("dusk27", .9, (0, 1, .5))
    K.prim("cube", "tb", O.WOOD(1), None, loc=(0, 1.2, -.12), scale=(3, 2, .05), size=2)
    F1, o1 = P.feather(1.5, .22, "buff", None, (-.42, .35, .12), (.10, 0, .06))
    F2, o2 = P.feather(1.5, .22, "mid", None, (.42, .35, .12), (.10, 0, -.06))
    dm = K.pbr("g_drp", (.50, .90, .74), .02, coat=1., alpha=.55, emit=(.06, .35, .24), es=.05)
    n = 9
    q = np.random.default_rng(3).random((2 * n, 4))
    DD = [K.prim("uv_sphere", "dr", dm, None, radius=1, segments=36, ring_count=24) for _ in range(2 * n)]
    ST = [K.prim("cylinder", "st", mat("g_stn", (.040, .022, .012), .12, coat=1.), None, radius=1, depth=.004, vertices=40) for _ in range(n)]
    K.light("AREA", (-1.8, -.6, 2.4), 90, (1, .84, .55), 1.0, (0, 1, .2)).visible_glossy = False
    K.light("AREA", (1.9, 1.4, 1.6), 45, (.6, 1, .8), .8, (0, 1, .2)).visible_glossy = False
    top = lambda x, y: .20 + .10 * (y - .35) + .05 * ((y - .35) / 1.5) ** 2 - .20 * abs(x)

    def anim(t, lt, u):
        for i, o in enumerate(DD):
            d = i < n
            a = .04 + .055 * (i % n)
            k = seg(u, a, a + .10)
            x0, y0 = (.26 * (q[i, 0] - .5)), .62 + .95 * q[i, 1]
            r = .040 + .020 * q[i, 2]
            j = seg(u, a + .10, a + .10 + (.32 if d else .22))
            if d:
                s = 1 if x0 > 0 else -1
                xx = x0 + s * .60 * j ** 2
                z = top(xx if abs(xx) < .22 else .22, y0) + r * .85 - (1.1 * max(0, abs(xx) - .22))
                o.location = (-.42 + xx, y0, lerp(1.6, z, k * k))
                o.scale = (r * (1 + .12 * math.sin(20 * j)), r, r * .92)
                o.hide_render = k <= 0 or z < -.06
            else:
                o.location = (.42 + x0, y0, lerp(1.6, top(x0, y0) + r * .6 * (1 - j), k * k))
                o.scale = (r * (1 + .5 * j), r * (1 + .5 * j), max(.001, r * (1 - j)))
                o.hide_render = k <= 0 or j >= 1
                m = ST[i - n]
                m.location, m.scale = (.42 + x0, y0, top(x0, y0) + .012), (.02 + r * 2.2 * j, .02 + r * 2.8 * j, 1)
                m.rotation_euler = (.12, .20 if x0 > 0 else -.20, 0)
                m.hide_render = j <= 0
        cam((lerp(-.75, .45, u), lerp(-.75, -.50, u), lerp(1.45, 1.20, u)), (lerp(-.15, .12, u), 1.05, .12), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_wet(S, T):
    """You mean... he gets wet? Burghi, a soaked feather in his claw, wrings it out like a cloth; water runs down his arm."""
    P.air("dusk27", 1.0, (0, 2.0, 2.8))
    sea, cl = P.Sea(-3.2), P.Clouds(9, 35)
    A_ = P.Ride(z=False)
    P.key(1.)
    F, _ = P.feather(.55, .055, "dark")
    D_ = W.Dots(60, (.45, .85, .68), .12, "dps")
    q = np.random.default_rng(2).random((60, 4))

    def anim(t, lt, u):
        sea.set(t, 5.)
        cl.set(t, 4.)
        A_.set(T, t, lt, 6.0, .7, bk=dict(look=(-.5, -.1), wide=.8, brow=-.7, tilt=-.10, arms=(2.2, 1.5), blink=lt - .7))
        bpy.context.view_layer.update()
        p = O.claw(-1) + Vector((0, -.03, .02))
        F.location, F.rotation_euler = p, (-1.35 + .05 * math.sin(5 * t), 0, PI + .2 * math.sin(3 * t))
        g = (q[:, 0] + 1.5 * lt) % 1
        D_.set(np.column_stack([p.x + .06 * (q[:, 1] - .5), p.y - .05 + .05 * (q[:, 2] - .5), p.z - .06 - .95 * g ** 2 - .4 * q[:, 3] * (g < .05)]), .007 + .010 * q[:, 3])
        cam((lerp(-1.15, -.35, u), lerp(-.45, -.20, u), lerp(3.40, 3.20, u)), (-.08, 2.0, 3.25), 22, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_heavy(S, T):
    """He gets wet, and grows heavy: on a spring balance hangs one feather; drop after drop falls on it; the pointer sinks, the spring stretches and creaks."""
    P.air("dusk27", 1.0, (0, 1, 1))
    sea = P.Sea(-1.2)
    K.tube("hk", [(0, 1.2, 3.2), (0, 1.2, 2.12)], .012, O.BRASS(), None)
    K.prim("cylinder", "bal", O.BRASS(), None, loc=(0, 1.2, 1.96), rot=(PI / 2, 0, 0), radius=.24, depth=.08, vertices=70, bevel=.015)
    K.prim("cylinder", "bal", O.IVOR(), None, loc=(0, 1.155, 1.96), rot=(PI / 2, 0, 0), radius=.205, depth=.01, vertices=70)
    for i in range(13):
        a = lerp(-2.4, 2.4, i / 12)
        K.prim("cube", "bal", G.INK(), None, loc=(.175 * math.sin(a), 1.148, 1.96 + .175 * math.cos(a)), rot=(0, a, 0), scale=(.004, .002, .016), size=2)
    nd = K.empty("nd", (0, 1.143, 1.96))
    K.prim("cube", "bal", P.RUST(), nd, loc=(0, 0, .07), scale=(.006, .002, .085), size=2)
    n = 260
    SP = K.mesh("spg", np.zeros((n * 8, 3)), [(j * 8 + i, j * 8 + (i + 1) % 8, (j + 1) * 8 + (i + 1) % 8, (j + 1) * 8 + i) for j in range(n - 1) for i in range(8)], O.BRASS(), None)
    F, _ = P.feather(.85, .11, "mid")
    dm = K.pbr("g_drp", (.50, .90, .74), .02, coat=1., alpha=.55, emit=(.06, .35, .24), es=.05)
    DD = [K.prim("uv_sphere", "dr", dm, None, radius=.045, segments=30, ring_count=20) for _ in range(5)]
    P.key(.35, (0, 1.2, 1.4))

    def anim(t, lt, u):
        c = sum(1 - math.exp(-14 * max(0, u - .10 - .17 * i)) * math.cos(40 * max(0, u - .10 - .17 * i)) if u > .10 + .17 * i else 0 for i in range(5)) / 5
        L = .20 + .42 * c
        nd.rotation_euler.y = lerp(-2.3, 2.1, c)
        a = np.linspace(0, 1, n)
        C_ = np.column_stack([.055 * np.cos(2 * PI * 11 * a), 1.2 + .055 * np.sin(2 * PI * 11 * a), 1.72 - L * a])
        e = 2 * PI * np.arange(8) / 8
        rad = np.column_stack([np.cos(2 * PI * 11 * a), np.sin(2 * PI * 11 * a), 0 * a])
        A.put(SP, (C_[:, None] + .008 * (np.cos(e)[None, :, None] * rad[:, None] + np.sin(e)[None, :, None] * np.array((0, 0, 1.)))).reshape(-1, 3))
        F.location, F.rotation_euler = (0, 1.2, 1.70 - L), (-PI / 2 - .1, 0, .15 * math.sin(2 * t))
        for i, o in enumerate(DD):
            k = seg(u, .10 + .17 * i - .10, .10 + .17 * i)
            o.location = (.04 * math.sin(3 * i) + .09, 1.12, lerp(2.6, 1.45 - L, k * k))
            o.hide_render = not 0 < k < 1
        sea.set(t, 1., .05)
        cam((lerp(.85, -.35, u), lerp(-1.15, -.95, u), lerp(1.75, 1.45, u)), (.0, 1.2, lerp(1.62, 1.35, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_sink(S, T):
    """And never goes back to the sky. Under water, in deep green light: one feather sinks slowly past us, rocking; above it the shining skin of the sea."""
    P.air("nite27", 1., (0, 2, 1))
    K.world((.010, .070, .050), 1)
    n = 90
    X_, Y_ = np.meshgrid(np.linspace(-14, 14, n), np.linspace(-4, 26, n))
    SK = K.mesh("skn", np.zeros((n * n, 3)), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], K.pbr("g_skn", (.10, .60, .42), .12, coat=1., emit=(.10, .52, .36), es=.55), None)
    F, _ = P.feather(1.0, .14, "mid")
    q = np.random.default_rng(4).random((90, 4))
    D_ = W.Dots(90, (.45, .85, .62), .5, "plk")
    K.light("AREA", (.6, 1.6, 4.2), 210, (.62, 1, .78), 1.0, (0, 1.6, 1))
    K.light("AREA", (-1.6, -.6, 1.6), 22, (1, .84, .55), .8, (0, 1.6, 1.2))

    def anim(t, lt, u):
        A.put(SK, np.stack([X_, Y_, 3.4 + .16 * np.sin(1.1 * X_ + .9 * t) + .12 * np.sin(1.6 * Y_ - 1.2 * t + X_)], -1).reshape(-1, 3))
        F.location = (.35 * math.sin(1.5 * lt), 1.6, lerp(2.35, .75, u))
        F.rotation_euler = (.35 * math.cos(1.5 * lt), .55 * math.cos(1.5 * lt), .8 + .5 * lt * .5)
        D_.set(np.column_stack([-3 + 6 * q[:, 0], .2 + 4 * q[:, 1], (4 * q[:, 2] + .10 * t) % 3.2]), .004 + .009 * q[:, 3])
        cam((lerp(-.65, .35, u), lerp(-1.0, -.75, u), lerp(1.05, .85, u)), (.0, 1.6, lerp(2.0, 1.15, u)), 22, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_floats(S, T):
    """My duck floats! Burghi holds the yellow duck up to the light, proud; why isn't he like my duck?"""
    P.air("noon27", 1.0, (0, 2.0, 2.8))
    sea, cl = P.Sea(-3.2), P.Clouds(9, 37)
    A_ = P.Ride(z=False)
    P.key(1.)
    d = O.duck(.95)

    def anim(t, lt, u):
        sea.set(t, 5.)
        cl.set(t, 4.)
        k = ease(seg(u, .42, .56))
        A_.set(T, t, lt, 6.0, .8, bk=dict(look=(lerp(.6, .0, k), lerp(.4, -.4, k)), wide=.5, brow=lerp(.8, -.4, k), tilt=.09 * math.sin(3 * lt), arms=(1.3, lerp(2.35, 1.95, k)), blink=lt - .9))
        bpy.context.view_layer.update()
        d.location, d.rotation_euler = O.claw(1) + Vector((.0, -.06, .02)), (0, .1 * math.sin(5 * lt), lerp(-1.9, -2.6, u))
        cam((lerp(.75, -.35, u), lerp(-.45, -.25, u), lerp(3.05, 3.40, u)), (.08, 2.0, 3.28), 21, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_tub(S, T):
    """Because your duck has never left the bath tub. In the middle of the great ocean, a white tub with lion's feet; in it calm water, foam, and the duck, who thinks this is the sea."""
    P.air("noon27", 1.05, (0, 3, 1))
    P.sun((-11, 150, 26), 6.)
    sea, cl = P.Sea(-.35), P.Clouds(12, 39, x=(4, 30), y=(18, 90), z=(3, 11), s=(1.3, 3.2))
    E = K.empty("tub", (0, 3.0, 0))
    o = V.lathe("tb", [(0, .16), (.42, .16), (.66, .28), (.78, .62), (.84, .86), (.90, .88), (.90, .92), (.80, .92), (.72, .62), (.58, .32), (.40, .24), (0, .24)], mat("g_tub", (.84, .78, .60), .14, coat=1.), E, n=90)
    o.scale.x = 1.55
    for a in (-1, 1):
        for c in (-1, 1):
            K.prim("uv_sphere", "tb", O.BRASS(), E, loc=(a * .75, c * .38, .10), scale=(.11, .11, .14), segments=24, ring_count=16)
    w_ = K.prim("cylinder", "tb", K.pbr("g_tw", (.05, .42, .31), .06, coat=1.), E, loc=(0, 0, .76), radius=.76, depth=.01, vertices=80)
    w_.scale.x = 1.55
    q = random.Random(4)
    for i in range(60):
        a = q.uniform(0, 6.28)
        r = q.uniform(.45, .74)
        K.prim("ico_sphere", "fm", mat("g_foa", (.92, .88, .74), .5, sss=.3, coat=.3), E, loc=(1.5 * r * math.cos(a), r * math.sin(a), .79 + q.uniform(0, .05)), scale=(q.uniform(.05, .13),) * 3, subdivisions=3)
    d = O.duck(1.05)
    d.parent = E
    P.key(.9, (0, 3, .8))

    def anim(t, lt, u):
        sea.set(t, 1., .22)
        cl.set(t, .6)
        z = float(sea.h(np.array(0.), np.array(3.), t, 1., .22))
        E.location.z, E.rotation_euler = z - .15, (.05 * math.sin(1.3 * t), .06 * math.sin(1.1 * t + 1), .15 * math.sin(.4 * t))
        d.location, d.rotation_euler = (.35 * math.sin(.9 * lt), -.10, .74 + .012 * math.sin(3 * t)), (.05 * math.sin(2 * t), 0, -.9 + .4 * math.sin(.9 * lt))
        k = ease(u)
        cam((lerp(.45, -1.6, k), lerp(1.15, -2.6, k), lerp(1.25, 2.3, k)), (0, 3.1, lerp(.72, .75, k)), 21, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_offended(S, T):
    """A squeak, deeply hurt: the duck turns her head slowly to us; a tear... a drop runs down her beak."""
    P.air("noon27", 1.0, (0, 1, .5))
    sea = P.Sea(-2.)
    d = O.duck(2.4)
    P.key(.5, (0, 1, .6))
    dr = K.prim("uv_sphere", "dr", K.pbr("g_drp", (.50, .90, .74), .02, coat=1., alpha=.55, emit=(.06, .35, .24), es=.05), None, radius=.035, segments=30, ring_count=20)
    dr.scale.z = 1.3

    def anim(t, lt, u):
        sea.set(t, 3.)
        q = math.exp(-((u - .30) / .10) ** 2)
        d.scale = (2.4 * (1 + .06 * q), 2.4 * (1 + .06 * q), 2.4 * (1 - .14 * q))
        d.location, d.rotation_euler = (-.10, 1.2, .05), (0, 0, lerp(-.5, -1.35, ease(seg(u, .35, .7))))
        k = seg(u, .60, 1.)
        a = d.rotation_euler.z
        p = Vector((-.10, 1.2, .05)) + Vector((math.cos(a) * .47 + math.sin(-a) * -.16 * 1, math.sin(a) * .47 - .10, .74))
        dr.location = p + Vector((0, 0, -.30 * k ** 2))
        dr.hide_render = k <= 0
        cam((lerp(.75, .15, u), lerp(-.55, -.35, u), lerp(.95, .80, u)), (.0, 1.0, .52), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_ears(S, T):
    """Do not listen to him, duck. Burghi presses the duck to his chest, covers the side of her head with a claw and glares back over his shoulder at Ziad."""
    P.air("noon27", 1.0, (0, 2.2, 2.9))
    sea, cl = P.Sea(-3.2), P.Clouds(9, 41)
    A_ = P.Ride()
    P.key(1.)
    d = O.duck(.85)

    def anim(t, lt, u):
        sea.set(t, 5.)
        cl.set(t, 4.)
        k = ease(seg(u, .45, .60))
        A_.set(T, t, lt, 6.0, .8, bk=dict(rot=lerp(.0, .55, k), look=(lerp(-.2, .9, k), lerp(-.7, .3, k)), wide=.1, brow=lerp(.4, -1, k), nod=lerp(.18, .0, k), arms=(1.75, 1.75), blink=lt - .8), zk=dict(yaw=.1, brows=.8, pitch=.05, tilt=.06), zh=((.34, -.22, 1.18, .2, .3), (-.34, -.22, 1.18, .2, .3)))
        bpy.context.view_layer.update()
        c = (O.claw(-1) + O.claw(1)) / 2
        d.location, d.rotation_euler = c + Vector((-.02, -.06, .02)), (0, .05 * math.sin(4 * lt), -1.9)
        cam((lerp(-1.15, -.45, u), lerp(-.55, -.30, u), lerp(3.55, 3.40, u)), (.02, 2.2, 3.28), 20, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_nowhere(S, T):
    """Below us blue... green, before us green. High over the bird, looking straight down: a small cross with feathers over an endless wrinkled skin; its shadow swims with it, alone."""
    P.air("noon27", 1.1, (0, 4, 0))
    sea = P.Sea(-9.5, 200, (-90, 150))
    A_ = P.Ride(loc=(0, 5., 0.))
    K.light("AREA", (-4, 3, 9), 900, (1, .86, .6), 2.5, (0, 5, 0)).visible_glossy = False

    def anim(t, lt, u):
        sea.set(t, 7.)
        A_.set(T, t, lt, 6., 1., .05 * math.sin(t), bk=dict(look=(0, .5)))
        a = lerp(-.25, .35, u)
        cam((lerp(-1.5, 1.0, u), 5 + lerp(-3.4, -4.6, u), lerp(9.5, 7.2, u)), (0, 5.2, lerp(-.5, 0, u)), 21, roll=a)
        return {}
    return anim


def s_bottle(S, T):
    """And no place for two feet: only a green bottle bobs on the waves; the bird hangs above it with stretched toes, measures, shakes its head, flies on."""
    P.air("dusk27", 1.1, (0, 2, .8))
    P.sun((8, 150, 13), 8.)
    sea = P.Sea(-.40)
    E = K.empty("btl", (0, 2., 0))
    V.lathe("bo", [(0, -.30), (.12, -.30), (.13, -.26), (.13, .02), (.10, .12), (.045, .20), (.045, .33), (.055, .34), (.055, .37), (0, .37)], K.pbr("g_bot", (.03, .22, .10), .05, coat=1., alpha=.75), E, n=60)
    K.prim("cylinder", "bo", O.WOOD(0), E, loc=(0, 0, .39), radius=.038, depth=.06, vertices=30)
    B = P.Bird(1.75, "fly", loc=(0, 2.0, 1.25))
    P.key(.9, (0, 2, .8))

    def anim(t, lt, u):
        sea.set(t, 1.2, .14)
        z = float(sea.h(np.array(0.), np.array(2.), t, 1.2, .14))
        E.location.z, E.rotation_euler = z + .10, (.22 * math.sin(1.8 * t), .25 * math.sin(1.5 * t + 1), 0)
        k = ease(seg(u, .62, .95))
        B.E.location = (lerp(.0, -1.8, k * k), 2.0 - .6 * k, lerp(1.02, 1.6, k))
        B.E.rotation_euler = (-.35 * (1 - k), 0, .3 - .5 * k)
        B.set(t, 13., 1.0, look=(0, -.8 * (1 - k)), nod=.55 * (1 - k), yaw=.25 * math.sin(9 * lt) * (.40 < u < .66), wide=.4, brow=-.7, blink=(lt - 1) % 2.)
        for e, _, q in B.L:
            e.rotation_euler.x = lerp(-1.35, 0, k)
        cam((lerp(-1.3, .5, u), lerp(-1.1, -.8, u), lerp(.15, .65, u)), (0, 2.0, lerp(.55, .75, u)), 21, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_there(S, T):
    """Are we there? His head slides into the picture from above, upside down, very close, goggles dangling."""
    P.air("dusk27", 1.05, (0, 1, 1))
    P.sun((-8, 150, 10), 8.)
    sea, cl = P.Sea(-2.2), P.Clouds(9, 43, y=(8, 70))
    b = P.burghi()
    P.key(.6, (0, .9, 1))

    def anim(t, lt, u):
        sea.set(t, 5.)
        cl.set(t, 4.)
        k = ease(seg(u, .02, .28))
        bu(T, t, lt, b, .0, 0, .0, z=0, look=(.2 * math.sin(3 * lt), .1), wide=.8, brow=.6, tilt=.05 * math.sin(3 * lt), arms=(.3, .3), blink=lt - .8)
        b.location, b.rotation_euler = (.05, 1.25, lerp(3.4, 2.35, k) + .03 * math.sin(3 * lt)), (PI, 0, PI + .12 * math.sin(1.6 * lt))
        cam((lerp(-.35, .20, u), lerp(-.10, .10, u), lerp(.95, 1.12, u)), (.02, 1.25, lerp(1.08, 1.12, u)), 23, roll=lerp(.05, -.04, u))
        return {}
    return anim
