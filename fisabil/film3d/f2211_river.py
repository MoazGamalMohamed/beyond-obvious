"""FILM 22, scene 11: the golden river.

Lines: 0 B why has the river turned brown? | 1 Z rain over the mountains | 2 B I will guard it! | 3 Z you cannot change the dream, my friend (rain... roar) | 4 B the water is rising! Come, dragon! | 5 Z no one knows how it died. Perhaps a sudden flood |
6 B hold on to me! Hold on! (quiet) | 7 B it never looked at me at all | 8 Z it did. Turn round (the last look) | 9 B sleep, my friend. I am staying
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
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
SOURCES = [(5, 5, "National Geographic")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_brown)), dict(t0=w(1) - .3, f=live(s_mountain)), dict(t0=w(2) - .3, f=live(s_guard)), dict(t0=w(3) - .3, f=live(s_cannot)), dict(t0=e(3) + .1, f=live(s_wall)), dict(t0=w(4) - .3, f=live(s_rising)), dict(t0=w(5) - .3, f=live(s_nobody)),
            dict(t0=w(6) - .3, f=live(s_hold)), dict(t0=e(6) + .1, f=live(s_quiet)), dict(t0=w(7) - .3, f=live(s_never)), dict(t0=w(8) - .3, f=live(s_turn)), dict(t0=e(8) + .1, f=live(s_look)), dict(t0=w(9) - .3, f=live(s_stay))]


class Stream:
    """A river along x between y0 and y1: moving water with foam lines. set(t, z, rough, v)."""

    def __init__(self, y0=1.6, y1=9., col=(.26, .155, .045), w=13, seed=1, foam=260):
        self.n, self.m = 190, 80
        self.X, self.Y = np.meshgrid(np.linspace(-w, w, self.n), np.linspace(y0, y1, self.m), indexing="ij")
        n, m = self.n, self.m
        self.o = K.mesh("ri", np.zeros((n * m, 3)), [(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(n - 1) for j in range(m - 1)], K.pbr("ri%.2f" % col[1], col, .10, coat=1., bump=.35, bscale=3), None)
        r_ = self.r = np.random.default_rng(seed).random((foam, 5))
        self.w, self.y0, self.y1 = w, y0, y1
        self.D = W.Dots(foam, (.86, .72, .46), .10, "fo")

    def h(self, x, y, t, a, v):
        return a * (np.sin(1.1 * x - 2.2 * v * t + .8 * y) * .5 + .32 * np.sin(2.3 * x - 3.9 * v * t - 1.3 * y + 1) + .20 * np.sin(4.9 * x - 7 * v * t + 2.6 * y) + .12 * np.sin(8.5 * x - 11 * v * t - 4 * y))

    def set(self, t, z=0., a=.06, v=1., slope=0.):
        Z = z + self.h(self.X, self.Y, t, a, v)
        self.o.data.vertices.foreach_set("co", np.stack([self.X, self.Y, Z], -1).astype(np.float32).ravel())
        self.o.data.update()
        r = self.r
        x = -self.w + 2 * self.w * ((r[:, 0] + v * t * (.05 + .05 * r[:, 1])) % 1)
        y = self.y0 + (self.y1 - self.y0) * r[:, 2]
        self.D.set(np.column_stack([x, y, z + self.h(x, y, t, a, v) + .01]), .012 + .030 * r[:, 3] * min(1, a * 6))


def rain(n=420, seed=2, box=((-5, 5), (-2, 8), 5.5), col=(.62, .66, .48)):
    v = np.zeros((n * 3, 3))
    o = K.mesh("ra", v, [(3 * i, 3 * i + 1, 3 * i + 2) for i in range(n)], K.pbr("ra_m", col, .2, emit=col, es=.35, alpha=.55), None, smooth=False)
    r = np.random.default_rng(seed).random((n, 4))

    def f(t, k=1., wind=.12):
        z = box[2] * (1 - (r[:, 2] + t * (1.5 + .5 * r[:, 3])) % 1)
        x = box[0][0] + (box[0][1] - box[0][0]) * r[:, 0] + wind * (box[2] - z)
        y = box[1][0] + (box[1][1] - box[1][0]) * r[:, 1]
        s = np.where(r[:, 3] < k, 1., 0.)
        L_ = .34 * s
        V_ = np.empty((3 * n, 3))
        V_[0::3], V_[1::3] = np.column_stack([x - .004 * s, y, z]), np.column_stack([x + .004 * s, y, z])
        V_[2::3] = np.column_stack([x - wind * L_, y, z + L_])
        o.data.vertices.foreach_set("co", V_.astype(np.float32).ravel())
        o.data.update()
    return f


def bank(look="honey", k=1., seed=1, ferns=34, y=1.5):
    """The near bank: moss with ferns; it falls into the water at y; the far bank with umbrella trees."""
    A.air(look, k)
    g = mat("bk_g", (.060, .110, .028), .95, bump=.8, bscale=6, col2=(.115, .090, .034), cscale=.8)
    n, m = 200, 90
    v = []
    for i in range(n):
        x = -22 + 44 * i / (n - 1)
        for j in range(m):
            yy = -6 + 26 * j / (m - 1)
            ed = y + .35 * K.fbm(x * .5, 3, seed, 3)
            fe = 9.3 + .7 * K.fbm(x * .3, 5, seed, 3)
            z_ = .08 * K.fbm(x * .8, yy * .8, seed, 4) - 1.4 * seg(yy, ed, ed + 1.3) + 1.7 * seg(yy, fe, fe + 1.4)
            v.append((x, yy, z_))
    K.mesh("bk", v, [(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(n - 1) for j in range(m - 1)], g, None)
    q = random.Random(seed)
    P = []
    while len(P) < ferns:
        a, b = q.uniform(-7, 7), q.uniform(-.6, y - .1)
        if abs(a) < 1.6:
            continue
        P.append((a, b, 0, q.uniform(.3, .75), "f"))
    for i in range(26):
        P.append((q.uniform(-12, 12), q.uniform(11, 13), .3, q.uniform(.6, 1.2), "f"))
    for i in range(7):
        P.append((q.uniform(-12, 12), q.uniform(11, 14), .3, q.uniform(.8, 1.2), "t"))
    Y.far(seed * 3, 0)
    return Y.Ferns(P, seed)


def dark(ls=None):
    LS = [o for o in bpy.data.objects if o.type == "LIGHT"]
    E0 = [o.data.energy for o in LS]

    def f(k):
        for o, e in zip(LS, E0):
            o.data.energy = e * k
    return f


def s_brown(S, T):
    """Why has the river turned brown? A wide gold river in evening light; brown streaks pull through it like milk through tea; Burghi holds a glass of it against the sun: a twig and a surprised beetle in it."""
    F = bank("honey", 1.1, 1)
    R_ = Stream(col=(.42, .26, .065))
    b = Y.burghi(False)
    N = Y.Nodo((2.4, 1.0, 0), PI - .55, .9)
    GL = K.empty("gl", (0, 0, 0))
    V.lathe("gl", [(0, 0), (.055, 0), (.062, .17), (.056, .17), (.050, .012), (0, .012)], K.pbr("gl_g", (.86, .92, .70), .02, coat=1., alpha=.2), GL, n=50)
    K.prim("cylinder", "gl", K.pbr("gl_w", (.34, .17, .035), .05, coat=1., alpha=.75), GL, loc=(0, 0, .075), radius=.052, depth=.125, vertices=40)
    BT = K.empty("be", (0, -.03, .12), GL)
    K.prim("uv_sphere", "be", Y.COPPER(), BT, scale=(.022, .016, .016), segments=20, ring_count=12)
    for q in (-1, 1):
        K.prim("uv_sphere", "be", Y.CREAM(), BT, loc=(q * .010, -.016, .010), radius=.008, segments=12, ring_count=8)
    A.key(1.3, (0, .3, 1.))

    def anim(t, lt, u):
        F.set(t)
        R_.set(t, -.28, .05, .9)
        N.set(t, look=(.1, .25), jaw=.03, lid=.35)
        s = math.sin(lt * 2.6)
        bu(T, t, lt, b, -.15, .25, -.05, look=(.35, -.05), wide=.6, brow=.8, tilt=.10, arms=(.9, 2.15 + .04 * s), blink=lt - 1.1)
        bpy.context.view_layer.update()
        GL.location, GL.rotation_euler = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((.02, -.05, -.02)), (.05 * s, .10 * s, 0)
        BT.location.z = .115 + .012 * s
        cam((lerp(-1.6, .35, ease(u)), lerp(-2.4, -1.9, u), lerp(1.7, 1.25, u)), (lerp(.3, .08, u), .9, lerp(.85, 1.02, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_mountain(S, T):
    """Rain over the mountains: far behind the river, over blue-green mountains, stands a tower of cloud like an anvil; grey curtains; lightning inside like in a lamp."""
    A.air("flood", 1.0)
    A.ground((120, 60), 20, .12, 5, mat("mo_g", (.045, .085, .028), .95, bump=.8, bscale=4, col2=(.10, .080, .030), cscale=.5), 150)
    n, m = 200, 60
    for l, (y0, H0, c) in enumerate(((26, 5.5, (.040, .085, .060)), (36, 9.5, (.065, .115, .085)), (48, 13., (.11, .15, .105)))):
        v = []
        for i in range(n):
            x = -50 + 100 * i / (n - 1)
            top = H0 * (.35 + .8 * abs(K.fbm(x * .09 + l * 7, 2, l, 5)) + .5 * math.exp(-((x - 4 + 9 * l) / 12) ** 2))
            for j in range(m):
                f = j / (m - 1)
                v.append((x + .8 * K.fbm(x * .3, f * 5, l, 4), y0 + 7 * f + 1.2 * K.fbm(x * .3, f * 5, l + 3, 4), top * f - .3))
        K.mesh("mt", v, [(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(n - 1) for j in range(m - 1)], mat("mt%d" % l, c, 1., bump=1., bscale=1.2, col2=tuple(.6 * x for x in c), cscale=.3), None)
    q = random.Random(4)
    cm = K.pbr("cu_m", (.20, .19, .14), 1., sss=.2)
    for i in range(70):
        z_ = q.uniform(11, 26)
        r = lerp(7, 3.2, seg(z_, 11, 18)) if z_ < 19 else lerp(4, 15, seg(z_, 19, 25))
        o = K.prim("uv_sphere", "cu", cm, None, loc=(3 + q.uniform(-1, 1) * r, 44 + q.uniform(-3, 3), z_ * .72 + 2), scale=(q.uniform(1.8, 3.4), 1.8, q.uniform(1.1, 2.)), segments=30, ring_count=20)
        for v_ in o.data.vertices:
            c_ = v_.co
            v_.co = c_ * (1 + .30 * K.fbm(c_.x * 1.9 + i, c_.y * 1.9, c_.z * 1.9, 4))
    LB = [K.light("POINT", (x, 40.5, z_), 0, (1, .88, .56), 1.2) for x, z_ in ((1, 13), (5, 16.5), (2, 19))]
    ZG = K.tube("zg", [(4 + q.uniform(-.8, .8) + .25 * i, 40, 11.5 - .95 * i) for i in range(9)], .10, K.pbr("zg_m", (1, .90, .55), .3, emit=(1, .84, .42), es=14.), None, [1.2] * 5 + [.6, .5, .3, .1])
    R_ = rain(700, 5, ((-6, 12), (37, 41), 11), (.40, .42, .30))
    z = Y.ziad((0, 0, 0), 0)
    F = Y.Ferns([(q.uniform(-6, 6), q.uniform(1, 9), 0, q.uniform(.4, 1.), "f") for _ in range(60)], 5)
    A.key(1.1, (0, .5, 1.2))

    def anim(t, lt, u):
        F.set(t, 1.6)
        R_(t, 1., .05)
        for i, l in enumerate(LB):
            p = (lt * .9 + .37 * i) % 1
            l.data.energy = 26000 * (math.exp(-14 * p) + .6 * math.exp(-20 * abs(p - .16)))
        p = (lt * .9) % 1
        ZG.hide_render = not (p < .07 or .14 < p < .20)
        g = math.sin(lt * 2)
        z.location, z.rotation_euler = (-.95, .6, 0), (0, 0, PI - .55)
        zi(T, t, z, (.26, -.26, 1.06, -.3, .3), (-.40, -.46, 1.44 + .02 * g, .4, .1), 1, yaw=.05, pitch=-.12, brows=.8, blink=9)
        cam((lerp(-1.9, -.6, ease(u)), lerp(-2.6, -2.2, u), lerp(1.2, 1.5, u)), (lerp(.6, 1.0, u), 12, lerp(4.2, 4.7, u)), 20, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_guard(S, T):
    """I will guard it! Burghi plants himself, spread claws, spoon as a halberd, before the enormous sleeping-tired head; first drops ring on his pot like on a tin roof."""
    F = bank("flood", 1.05, 2)
    RV = Stream()
    R_ = rain(300, 3)
    N = Y.Nodo((.55, 1.15, 0), -.45)
    b = Y.burghi()
    LI, SP = Y.lid(), Y.spoon()
    n = 50
    D_ = W.Dots(n, (.72, .76, .55), .2, "sp")
    r_ = np.random.default_rng(3).random((n, 4))
    A.key(1.2, (0, .2, 1.1))

    def anim(t, lt, u):
        F.set(t, 2), RV.set(t, -.22, .09, 1.4), R_(t, lerp(.2, .8, u))
        N.set(t, look=(.10, .12), jaw=.02, lid=.45)
        s = math.sin(lt * 5)
        k = 1 - (1 - seg(u, .10, .28)) ** 3
        bu(T, t, lt, b, -.45, -.62, .12, z=.12 * math.sin(PI * seg(u, .10, .28)), look=(.1 * s, .1), wide=.3, brow=-.8, tilt=.04 * s, arms=(lerp(.9, 1.8, k), lerp(1., 2.5, k)), blink=lt - 1.2)
        Y.arm(b, LI, SP, tip=.05 * s)
        f = (r_[:, 2] + lt * 3) % 1
        a = 6.28 * r_[:, 0]
        D_.set(np.column_stack([-.42 + (.20 + .16 * f) * np.cos(a), -.60 + (.2 + .1 * f) * np.sin(a), 1.58 + .14 * f - .30 * f * f]), .006 * (1 - f) * u + 1e-5)
        cam((lerp(.75, -.75, ease(u)), lerp(-2.7, -2.4, u), lerp(.6, .9, u)), (lerp(.0, -.10, u), .0, lerp(.98, 1.05, u)), 23, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_cannot(S, T):
    """You cannot change the dream, my friend. Ziad's hand comes to lie on the shield and presses it slowly down; behind them the light goes out of the clouds."""
    F = bank("flood", 1.0, 3)
    RV = Stream()
    R_ = rain(420, 4)
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi()
    LI, SP = Y.lid(), Y.spoon()
    A.key(1.1, (0, .3, 1.1))
    dk = dark()

    def anim(t, lt, u):
        F.set(t, 2), RV.set(t, -.15, .10, 1.6), R_(t, 1)
        dk(lerp(1, .6, u))
        g = math.sin(lt * 1.6)
        k = ease(seg(u, .10, .30))
        d = ease(seg(u, .40, .70))
        z.location, z.rotation_euler = (-.60, .32, 0), (0, 0, .75)
        zi(T, t, z, (lerp(.26, .42, k), lerp(-.26, -.46, k), lerp(1.05, lerp(1.16, .98, d), k), -.5, .1), (-.26, -.28, 1.05 + .01 * g, .3, .3), 1, yaw=.22, pitch=.14, brows=.3, blink=lt - 1.7)
        bu(T, t, lt, b, .25, .10, -.35, look=(lerp(.2, -.5, d), lerp(.1, .35, d)), wide=.4, brow=lerp(-.7, 1., d), tilt=-.06 * d, arms=(lerp(1.8, 1.1, d), lerp(2.4, 1.2, d)), blink=lt - 2.1)
        Y.arm(b, LI, SP, tip=lerp(.05, -.5, d))
        cam((lerp(-.75, .45, ease(u)), lerp(-2.2, -1.8, u), lerp(1.2, 1.25, u)), (lerp(-.05, -.02, u), .2, lerp(1.08, 1.12, u)), 24, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_wall(S, T):
    """Rain... roar. Round the bend of the river comes a wall of brown water with trunks in it, high as a house, spray at the top; ferns bow in the wind before it."""
    F = bank("flood", .95, 4, ferns=44)
    sk = H_.gradient((0, 0, 0), (300, 130), A.SKY["flood"][1], 1.)      # a round sky: no corner where the camera turns
    rd = K.mesh("sky", [(58 * math.cos(a), 58 * math.sin(a), z) for a in np.linspace(-.3, PI + .5, 60) for z in (-30, 100)], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(59)], sk.data.materials[0], None)
    rd.visible_shadow = False
    sk.hide_render = True
    K.light("AREA", (3.5, -1.5, 5.5), 1500, (1, .80, .48), 2.5, (-4, 4, 1.2)).visible_glossy = False
    RV = Stream(foam=100)
    R_ = rain(500, 6)
    n, m = 90, 60
    WL = K.mesh("wl", np.zeros((n * m, 3)), [(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(n - 1) for j in range(m - 1)], K.pbr("wl_m", (.22, .125, .040), .14, coat=1., bump=.8, bscale=2.5), None)
    Yv, Fv = np.meshgrid(np.linspace(.6, 11, n), np.linspace(0, 1, m), indexing="ij")
    nz = np.array([[K.fbm(yy * .7, f * 3, 4, 4) for f in np.linspace(0, 1, m)] for yy in np.linspace(.6, 11, n)])
    ns = 900
    D_ = W.Dots(ns, (.84, .72, .48), .12, "fo")
    r_ = np.random.default_rng(4).random((ns, 4))
    bk = mat("ls_l", (.24, .13, .055), .95, bump=1.2, bscale=9, col2=(.10, .15, .04), cscale=3)
    LG = [K.tube("lg", [(0, -1.3, 0), (.1, 0, .05), (0, 1.5, 0)], .16, bk, None, taper=(1.2, 1, .5)) for _ in range(6)]

    def anim(t, lt, u):
        F.set(t, 5), RV.set(t, -.12, .14, 2.2), R_(t, 1, .35)
        X = lerp(-13.5, -3.8, ease(u) * .6 + .4 * u)
        H0 = lerp(1.6, 2.9, u)
        a = Fv * 2.5
        rg = .35 * np.sin(Yv * 1.7 + lt * 5) + .7 * nz
        x = X + H0 * (.55 * np.sin(a) - .9 * (1 - Fv)) + .35 * rg * Fv + .8 * np.cos((Yv - 5) * .3)
        z_ = -.35 + H0 * np.sin(np.minimum(a, PI / 2 + .55) * .92) * (1 + .12 * rg)
        WL.data.vertices.foreach_set("co", np.stack([x, Yv, z_], -1).astype(np.float32).ravel())
        WL.data.update()
        f = (r_[:, 2] + lt * 1.3) % 1
        yy = .8 + 10 * r_[:, 0]
        D_.set(np.column_stack([X + H0 * .5 + .8 * np.cos((yy - 5) * .3) + (1.8 * r_[:, 1]) * f, yy, -.3 + H0 * (.95 + .10 * np.sin(yy * 1.7 + lt * 5)) + 1.2 * r_[:, 3] * f * 1.6 - 2.6 * f * f]), .018 + .05 * r_[:, 3] * (1 - f))
        for i, o in enumerate(LG):
            o.location = (X + .9 + .3 * math.sin(i * 2.), 1.8 + 1.4 * i, H0 * (.35 + .45 * abs(math.sin(lt * 1.6 + i * 1.3))))
            o.rotation_euler = (.5 * math.sin(lt * 2 + i), lt * 2.5 + i, .3 * math.sin(i))
        q_ = .025 * math.sin(lt * 34) * u
        cam((lerp(2.2, 1.6, ease(u)), lerp(-2.6, -2.0, u), lerp(1.1, .9, u) + q_), (lerp(-3.8, -2.4, u), 3.2, lerp(1.1, 1.35, u) + q_), 20, roll=lerp(.08, -.07, u))
        return {}
    return anim


def s_rising(S, T):
    """The water is rising! Come, dragon! Burghi pulls with both claws on the great front foot; the water already goes round his wheel; the giant stands like a rock and looks into the rain."""
    F = bank("flood", .95, 5)
    RV = Stream(y0=-2.6, foam=500)
    R_ = rain(500, 7)
    N = Y.Nodo((.75, 1.35, 0), -.62)
    b = Y.burghi()
    A.key(1.1, (0, .2, .9))

    def anim(t, lt, u):
        z_ = lerp(-.05, .24, u)
        F.set(t, 4), RV.set(t, z_, .07, 1.8), R_(t, 1, .3)
        N.set(t, look=(.05, -.10), jaw=.03, lid=.25, eye=(-.2, 0))
        p = math.sin(lt * 5)
        bu(T, t, lt, b, -.62 - .05 * max(0, p), .10, 1.05, look=(.2, .5), wide=.9, brow=1, tilt=.18 + .12 * max(0, p), nod=-.05, arms=(1.55, 1.5), blink=9, shake=.4)
        cam((lerp(-1.9, -.2, ease(u)), lerp(-2.5, -2.3, u), lerp(1.0, .75, u)), (lerp(-.15, .0, u), .4, lerp(.95, .92, u)), 23, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_nobody(S, T):
    """No one knows how it died. Perhaps a sudden flood. Ziad stands up to the hips in brown water, rain on his face, holds on to a trunk and speaks against the noise; leaves, twigs, a nest float past."""
    F = bank("flood", .95, 6)
    RV = Stream(y0=-2.8, foam=600)
    R_ = rain(560, 8)
    z = Y.ziad((0, 0, 0), 0)
    bk = mat("d_bk", (.13, .060, .030), .95, bump=1., bscale=9, col2=(.070, .034, .018), cscale=5)
    K.tube("tr", [(.52, .15, -.6), (.48, .20, 1.2), (.62, .3, 4)], .13, bk, None, taper=(1.4, 1, .9))
    LF = [K.mesh("lv", *Y.J.leaf("f", L=1., W=.24, bend=.2, teeth=20), Y.greens()[i % 3]) for i in range(9)]
    for o in LF:
        o.scale = (.7,) * 3
    A.key(1.2, (0, .1, 1.2))

    def anim(t, lt, u):
        F.set(t, 4), R_(t, 1, .3)
        RV.set(t, .60, .07, 1.9)
        g = math.sin(lt * 2.4)
        sway = .05 * math.sin(lt * 1.8)
        z.location, z.rotation_euler = (-.05 + sway, .05, 0), (0, .04 * g, .10)
        k = ease(seg(u, .3, .5))
        zi(T, t, z, (.44, -.12, 1.32, -.3, .2), (lerp(-.26, -.42, k), lerp(-.30, -.36, k), lerp(1.12, 1.24, k) + .03 * g, .6, .1), 1, yaw=lerp(.1, -.25, k), pitch=.0, brows=.9, blink=lt - .9)
        for i, o in enumerate(LF):
            x = (i * .73 + lt * (1.0 + .1 * i)) % 5.6 - 2.8
            y = -1.1 + .42 * (i * 1.7 % 5)
            o.location = (x, y, .62 + .07 * float(RV.h(x, y, t, 1., 1.9)))
            o.rotation_euler = (.1 * math.sin(lt * 3 + i), .1, i + .4 * lt)
        cam((lerp(-.9, .30, ease(u)), lerp(-2.2, -1.75, u), lerp(1.0, 1.35, u)), (.05, .1, lerp(1.10, 1.22, u)), 25, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_hold(S, T):
    """Hold on to me! Hold on! Brown foam up to the neck; Burghi holds on to the great shoulder spike with one claw and stretches the other out for the head; a wave goes over both; the pot floats away."""
    A.air("flood", .9)
    RV = Stream(y0=-4, y1=14, foam=900)
    R_ = rain(600, 9, ((-5, 5), (-2, 6), 5))
    N = Y.Nodo((.55, 1.5, 0), -.75)
    b = Y.burghi()
    PT = bpy.data.objects["kpot"]
    A.key(1.2, (0, .3, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 2.2)
        RV.set(t, .95, .16, 2.3), R_(t, 1, .4)
        N.E.location = (.55 + .12 * s, 1.5, .10 + .10 * math.sin(lt * 2.2 + .8) - .12 * u)
        N.E.rotation_euler = (.05 * s, .10 * math.sin(lt * 1.7), -.75)
        N.set(t, look=(-.15, -.25), jaw=.05, lid=.3)
        w_ = seg(u, .45, .75)
        bu(T, t, lt, b, -.42 + .08 * s, .15, .35, z=.45 + .12 * math.sin(lt * 2.2 + .4), look=(.4, .3), wide=1, brow=1, tilt=.20 * s - .1, arms=(2.2 + .3 * s, 1.75), blink=9)
        f = seg(u, .50, 1.)
        PT.delta_location = (-.9 * f, -.3 * f, -.28 * seg(f, 0, .3))
        PT.delta_rotation_euler = (.4 * f, .9 * f, 0)
        cam((lerp(-1.3, -.4, ease(u)), lerp(-2.3, -2.0, u), lerp(1.45, 1.6, u) + .06 * s), (lerp(-.05, .05, u), .5, lerp(1.32, 1.34, u) + .04 * s), 23, roll=.10 * math.sin(lt * 1.6))
        return {}
    return anim


def s_quiet(S, T):
    """Quiet. The noise falls off. A huge, calm golden river; mist; light breaks through; on the water only a pot turning slowly, in it a small green coil of fern."""
    A.air("burnt", 1.)
    RV = Stream(y0=-3, y1=70, w=40, col=(.16, .20, .075), foam=60)
    PN = K.empty("pn", (0, 0, 0))
    V.lathe("pn", [(0, 0), (.24, 0), (.27, .02), (.285, .17), (.272, .17), (.26, .03), (0, .015)], Y.COPPER(), PN, n=90)
    K.tube("pn", [(-.27, 0, .13), (-.45, 0, .16), (-.62, 0, .16)], .018, Y.BRASS(), PN)
    G = K.pbr("bu_n0", (.10, .42, .04), .45, coat=.4, col2=(.22, .56, .06), cscale=2., sss=.25)
    K.tube("co", [(0, 0, .02), (.02, 0, .16), (.03, 0, .30)] + [(.03 - .065 + .065 * (1 - f) * math.cos(9 * f), 0, .33 + .065 * (1 - f) * math.sin(9 * f)) for f in np.linspace(0, .92, 18)], .013, G, PN, [1.2] * 3 + [1.] * 9 + [.5] * 9)
    DU = Y.dust(900, (0, 6, .3), (9, 5, .35), 6, (.80, .64, .34))

    def anim(t, lt, u):
        RV.set(t, 0, .025, .35)
        DU(1 + .05 * lt, .7)
        x = lerp(-.35, .35, u)
        PN.location, PN.rotation_euler = (x, .7, -.06 + .02 * math.sin(lt * 1.6)), (.05 * math.sin(lt * 1.3), .06 * math.sin(lt * 1.7), .5 * lt)
        cam((lerp(-.9, .4, ease(u)), lerp(-1.6, -1.3, u), lerp(.95, .55, u)), (lerp(-.05, .1, u), lerp(1.2, 1.6, u), lerp(.15, .28, u)), 24, roll=lerp(-.04, .03, u))
        return {}
    return anim


def _raft(S):
    """Burghi and Ziad on a drifting trunk on the calm golden river; the dragon floats beside them, asleep to the shoulders."""
    A.air("burnt", .95)
    RV = Stream(y0=-4, y1=60, w=36, col=(.13, .20, .080), foam=60)
    bk = mat("ls_l", (.24, .13, .055), .95, bump=1.2, bscale=9, col2=(.10, .15, .04), cscale=3)
    LG = K.tube("lg", [(-2.4, 0, 0), (0, .06, .03), (2.0, 0, .02)], .24, bk, None, taper=(1, 1.1, .8))
    return RV, LG


def s_never(S, T):
    """It never looked at me at all. Burghi sits on the trunk, soaked, without pot, his chilli hanging; beside him Ziad; he throws small bits of bark into the water."""
    RV, LG = _raft(S)
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi(False, False)
    BK = Y.stone((0, 0, 0), .03, 4)
    A.key(1.1, (0, .1, 1.))

    def anim(t, lt, u):
        RV.set(t, 0, .02, .3)
        bo = .02 * math.sin(lt * 1.4)
        LG.location = (0, .3, .02 + bo)
        g = math.sin(lt * 1.5)
        z.location, z.rotation_euler = (-.55, .60, -.36 + bo), (0, 0, .30)
        zi(T, t, z, (.20, -.32, .98, .1, .5), (-.20, -.32, .96, -.1, .5), 1, yaw=lerp(.1, .4, seg(u, .4, .55)), pitch=.10, brows=.3, blink=lt - 1.)
        f = seg(u, .55, .90)
        bu(T, t, lt, b, .38, .20, -.12, z=.18 + bo, look=(.1, -.6), wide=.1, brow=1., tilt=.06, nod=.16, arms=(.7, lerp(1.0, 1.7, math.sin(PI * seg(u, .42, .66)))), blink=lt - 1.5)
        BK.location = (.72 + .35 * f, -.10 - .8 * f, .72 + .55 * f - 1.4 * f * f)
        BK.hide_render = f >= .98
        cam((lerp(.75, -.30, ease(u)), lerp(-2.1, -1.8, u), lerp(1.0, 1.1, u)), (lerp(.05, -.02, u), .2, lerp(.90, .94, u)), 24, roll=lerp(.03, -.04, u))
        return {}
    return anim


def s_turn(S, T):
    """It did. Turn round. Ziad only moves his chin; the camera goes round the two: behind them, close, the great head lies on the water, and it looks at them."""
    RV, LG = _raft(S)
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi(False, False)
    N = Y.Nodo((-.10, 3.55, -.72), .06)
    A.key(1.1, (0, .5, 1.))

    def anim(t, lt, u):
        RV.set(t, 0, .02, .3)
        bo = .02 * math.sin(lt * 1.4)
        LG.location = (0, .3, .02 + bo)
        N.E.location.z = -.62 + .015 * math.sin(lt * 1.2)
        N.set(t, look=(.02, -.10), jaw=.0, lid=.38, eye=(0, .1), breathe=1.4)
        g = math.sin(lt * 1.5)
        k = ease(seg(u, .30, .75))
        z.location, z.rotation_euler = (-.62, .60, -.36 + bo), (0, 0, .30)
        zi(T, t, z, (.20, -.32, .98, .1, .5), (-.20, -.32, .96, -.1, .5), 1, yaw=lerp(.35, -.6, seg(u, .25, .4)), pitch=.0, brows=.5, blink=lt - .8)
        bu(T, t, lt, b, .62, .20, lerp(-.12, -PI + .75, k), z=.18 + bo, look=(lerp(-.3, 0, k), .1), wide=.7, brow=1., tilt=.04, arms=(.8, .8), blink=9)
        cam((lerp(.15, -.05, ease(u)), lerp(-1.9, -2.2, u), lerp(1.25, 1.35, u)), (.0, lerp(.5, 1.4, u), lerp(.92, .74, u)), lerp(22, 25, u), roll=lerp(-.03, .03, u))
        return {}
    return anim


def s_look(S, T):
    """The last look. The amber eye, near; in it, small and bent, Burghi; it looks for a long time; then the lid sinks slowly, slowly."""
    RV, LG = _raft(S)
    N = Y.Nodo((0, 2.0, -.62), .72)
    b = Y.burghi(False, False)
    bpy.context.view_layer.update()
    N.set(0, look=(0, -.05), lid=.3)
    e1, e2 = N.eye(1), N.eye(-1)
    p = e1 if e1.y < e2.y else e2
    K.light("AREA", (p.x - .9, p.y - 1.4, p.z + .9), 26, (1, .82, .48), .5, p).visible_glossy = True

    def anim(t, lt, u):
        RV.set(t, 0, .015, .25)
        N.E.location.z = -.62 + .008 * math.sin(lt * 1.2)
        k = ease(seg(u, .42, .95))
        N.set(t, look=(0, -.05 + .10 * k), jaw=0, lid=lerp(.22, 1, k) + .3 * math.sin(PI * seg(u, .18, .26)), eye=(lerp(-.25, -.10, u), .05), breathe=1.5)
        bu(T, t, lt, b, p.x - .9, p.y - .75, 2.4, z=.25, look=(0, .1), wide=.7, brow=1., arms=(.8, .8), blink=9)
        cam((p.x - lerp(.30, .02, ease(u)), p.y - lerp(.95, .72, u), p.z + lerp(.16, .10, u)), (p.x - .01, p.y, p.z - .01), 40, roll=lerp(-.04, .03, u))
        return {}
    return anim


def s_stay(S, T):
    """Sleep, my friend. I am staying. Burghi lays his soaked, woollen scarf... no: the small pot lid over the closed eye like a parasol; sits down on the great neck; the river takes all of them into the light."""
    RV, LG = _raft(S)
    LG.location.z = -9
    N = Y.Nodo((.15, 2.2, -.62), -.55)
    b = Y.burghi(False, False)
    z = Y.ziad((0, 0, 0), 0)
    LI = Y.lid(None, .7)
    A.key(1., (0, 1, 1.2))
    DU = Y.dust(700, (0, 7, .5), (8, 4, .4), 6, (.85, .66, .34))
    D2 = W.Dots(70, (1, .74, .30), 1.6, "gl")
    r_ = np.random.default_rng(5).random((70, 4))

    def anim(t, lt, u):
        RV.set(t, 0, .02, .35)
        DU(1 + .05 * lt, .7)
        bo = .02 * math.sin(lt * 1.2)
        N.E.location = (.15, 2.2 + .5 * u, -.62 + bo)
        N.set(t, look=(0, .05), lid=1., breathe=1.4)
        bu(T, t, lt, b, -.18, 1.38 + .5 * u, .15, z=.62 + bo, look=(-.2, lerp(-.5, -.2, u)), wide=.1, brow=.8, tilt=-.07, nod=.12, arms=(1.15 + .12 * math.sin(lt * 2), .7), blink=lt - 1.8)
        z.location, z.rotation_euler = (.85, 2.5 + .5 * u, .10 + bo), (0, 0, -.35)
        zi(T, t, z, (.20, -.32, .98, .1, .5), (-.20, -.32, .96, -.1, .5), 1, yaw=-.2, pitch=.12, brows=.2, blink=lt - 1.1)
        LI.location, LI.rotation_euler = (-1.02, .30 + .5 * u, .62 + bo), (1.2, .2, .4)
        f = (r_[:, 2] + lt * .12) % 1
        D2.set(np.column_stack([-2.5 + 5 * r_[:, 0] + .2 * np.sin(lt + 9 * r_[:, 3]), .3 + 5 * r_[:, 1], .1 + 2 * f]), .008 * np.sin(PI * f))
        cam((lerp(-1.2, -.3, ease(u)), lerp(-2.0, -3.4, ease(u)), lerp(1.2, 1.9, u)), (lerp(-.15, .1, u), 2.2, lerp(.80, .95, u)), 23, roll=lerp(-.03, .03, u))
        return {}
    return anim
