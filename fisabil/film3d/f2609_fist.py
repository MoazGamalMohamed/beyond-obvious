"""FILM 26, scene 9: ten thousand pools of rock, a fist into the water, and a wall of green glass that climbs and climbs. And the ship that came one day too early to see it."""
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
try:
    import f2607_ella as f7
    ground = f7.ground
except ImportError:
    pass
SOURCES = [(0, 0, "UCL"), (2, 2, "Quanta Magazine"), (4, 4, "UCL"), (6, 6, "Eos"), (8, 8, "Eos")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_fall)), dict(t0=w(0) - .3, f=live(s_pools)), dict(t0=w(1) - .3, f=live(s_needs)), dict(t0=w(2) - .3, f=live(s_fist)), dict(t0=e(2) + .05, f=live(s_open)), dict(t0=w(3) - .25, f=live(s_rise)),
            dict(t0=w(4) - .3, f=live(s_tower)), dict(t0=w(5) - .3, f=live(s_towel)), dict(t0=w(6) - .3, f=live(s_huts)), dict(t0=w(7) - .3, f=live(s_empty)), dict(t0=w(8) - .3, f=live(s_cruise)), dict(t0=w(9) - .3, f=live(s_late))]


ROCK = lambda i: K.pbr("n_rk%d" % (i % 4), ((.42, .235, .085), (.24, .17, .085), (.34, .20, .070), (.50, .32, .13))[i % 4], .95, bump=1.6, bscale=5)


def rocks(n, s=(.06, .4), seed=1, par=None):
    """Broken rock: shared meshes, rough. List of (object, radius)."""
    q = random.Random(seed)
    B = []
    for k in range(8):
        o = K.prim("ico_sphere", "rkb", ROCK(k), None, subdivisions=2, radius=1.)
        o.data = o.data.copy()
        r = random.Random(k)
        for v in o.data.vertices:
            v.co = v.co * r.uniform(.72, 1.12)
        o.data.materials.clear()
        o.data.materials.append(ROCK(k))
        for p in o.data.polygons:
            p.use_smooth = False
        o.hide_render = True
        B.append(o.data)
    L_ = []
    for i in range(n):
        o = bpy.data.objects.new("rko%d" % i, B[i % 8])
        bpy.context.scene.collection.objects.link(o)
        r = lerp(s[0], s[1], q.random() ** 2.5)
        o.scale = (r, r * q.uniform(.7, 1), r * q.uniform(.6, .95))
        o.parent = par
        L_.append((o, r))
    return L_


def s_fall(S, T):
    """One pebble; and then the whole mountain. The peak breaks, blocks as big as houses roll down the gully over the ice, a cloud of ochre dust; the camera shakes and backs away over the water."""
    F = G.Fjord(0, .35, "fjord26", 1.05, tgt=(-4, 9, 2.6))
    RK = rocks(420, (.07, .75), 3)
    q = np.random.default_rng(3).random((420, 6))
    DU = W.Dots(9000, (.52, .36, .17), .05, "n_dst")
    d = np.random.default_rng(4).random((9000, 6))
    SP = G.Spray(1800, 2)

    def path(f, a):
        """down the gully: f 0 top .. 1 water"""
        x = -6.4 + 4.9 * f
        return x, 9 + a * (1.5 - .8 * f)

    def anim(t, lt, u):
        F.water(t, 0, None, .03 + .05 * seg(u, .5, 1))
        go = seg(u, .12, 1.) * 1.9
        for (o, r), k in zip(RK, q):
            f = max(0, go - .75 * k[0] * (1.0 - .3 * r))
            f = f ** 1.6
            fl = min(1.12, f)
            x, y = path(fl, 2 * k[1] - 1)
            z = max(-.8, F.h(x, y)) if fl < 1 else -.3 - 1.5 * (fl - 1) * 8
            top = 2.4 * (1 - min(1, fl * 2.2)) ** 1.4 * k[2]
            o.location = (x, y, z + r * .5 + top + (.55 * abs(math.sin(9 * fl + 6 * k[3])) * (0 < fl < 1)))
            o.rotation_euler = (12 * fl * k[4] + 6 * k[3], 14 * fl, 5 * k[5])
        f = np.clip(go - .8 * d[:, 0], 0, 1.15) ** 1.6
        x = -6.4 + 4.9 * f + 1.0 * (d[:, 1] - .5)
        y = 9 + (2 * d[:, 2] - 1) * (1.7 + .5 * f)
        z = np.array([max(0, F.h(a, b_)) for a, b_ in zip(x[::1], y[::1])]) if False else 4.6 * (1 - f) ** 1.1 + .2
        gr = np.clip(f * 5, 0, 1)
        DU.set(np.column_stack([x, y, z + d[:, 3] * (1.1 + 1.0 * f) * gr]), gr * (.012 + .045 * d[:, 4] ** 3) + 1e-5)
        SP.set(max(0, u - .55) * 3.2, (-1.6, 9, 0), 1.4, 1.2)
        s = .05 * seg(u, .15, .35)
        cam((lerp(1.0, 1.35, u) + s * math.sin(41 * t), lerp(4.6, 2.6, ease(u)) + s * math.sin(37 * t), lerp(1.7, 1.45, u) + s * math.sin(47 * t)), (lerp(-4.2, -3.0, u), 9.0, lerp(3.1, 1.9, u)), 19, roll=lerp(-.05, .06, u) + .6 * s * math.sin(31 * t))
        return {}
    return anim


def grid(n=100, a=.16, b=.09, gap=.05):
    """n x n swimming pools in two meshes: rims and water."""
    px, py = 2 * a + gap, 2 * b + gap
    V1, F1, V2, F2 = [], [], [], []
    for j in range(n):
        for i in range(n):
            x, y = (i - n / 2) * px, j * py
            k = len(V1)
            for s in (1., 1.16):
                V1 += [(x - a * s, y - b * s * 1.05, .02), (x + a * s, y - b * s * 1.05, .02), (x + a * s, y + b * s * 1.05, .02), (x - a * s, y + b * s * 1.05, .02)]
            F1 += [(k + c, k + 4 + c, k + 4 + (c + 1) % 4, k + (c + 1) % 4) for c in range(4)]
            k = len(V2)
            V2 += [(x - a, y - b, .008), (x + a, y - b, .008), (x + a, y + b, .008), (x - a, y + b, .008)]
            F2.append((k, k + 1, k + 2, k + 3))
    K.mesh("pl", V1, F1, G.IVOR(), None, smooth=False)
    K.mesh("pl", V2, F2, K.pbr("n_pol", (.018, .33, .235), .05, coat=1., bump=.15, bscale=14), None, smooth=False)
    return px, py


def s_pools(S, T):
    """Rock enough to fill ten thousand big swimming pools! From one single pool the camera rises: rows and rows of pools to the horizon, and a rain of blocks fills them."""
    A.air("fjord26", 1.1, (0, 4, 0))
    K.prim("cube", "gr", mat("n_grs", (.40, .27, .11), .95, bump=.8, bscale=6), None, loc=(0, 15, -.05), scale=(60, 60, .05), size=2)
    px, py = grid()
    K.light("SUN", (-6, -8, 7), 2.4, (1, .82, .52), .05, (0, 4, 0))
    RK = rocks(360, (.03, .09), 5)
    q = np.random.default_rng(5).random((360, 5))

    def anim(t, lt, u):
        for (o, r), k in zip(RK, q):
            i, j = int((k[0] - .5) * 34), int(k[1] ** 1.5 * 44)
            f = (lt * .55 + k[2]) % 1.4
            zz = max(.02, 6 * (1 - f / .85))
            o.location = (i * px + .1 * (k[3] - .5), j * py + .05 * (k[4] - .5), zz + r * .3)
            o.rotation_euler = (9 * t * (zz > .03) + 6 * k[3], 7 * t * (zz > .03), 0)
        k = ease(u)
        cam((lerp(.35, -1.4, k), lerp(-.75, -4.6, k), lerp(.38, 3.6, k)), (lerp(0, .4, k), lerp(.5, 5.5, k), 0), lerp(24, 20, k), roll=lerp(-.12, .05, u))
        return {}
    return anim


def s_needs(S, T):
    """And who needs ten thousand pools? Burghi in a saffron rubber ring in one of them, a small umbrella in his drink; a block plumps into the next pool and the water falls on him."""
    A.air("fjord26", 1.1, (0, .6, .6))
    K.prim("cube", "gr", mat("n_grs", (.40, .27, .11), .95, bump=.8, bscale=6), None, loc=(0, 9, -.12), scale=(30, 30, .05), size=2)
    for x, y in ((0, .6), (3.0, .6), (-3.0, .6), (0, 2.9), (3.0, 2.9), (-3.0, 2.9), (0, 5.2), (3, 5.2), (-3, 5.2)):
        for p, c in (((x, y - 1.0, 0), (1.35, .10, .07)), ((x, y + 1.0, 0), (1.35, .10, .07)), ((x - 1.3, y, 0), (.10, 1.0, .07)), ((x + 1.3, y, 0), (.10, 1.0, .07))):
            K.prim("cube", "ri", G.IVOR(), None, loc=p, scale=c, size=2, bevel=.02)
        K.prim("cube", "wa", K.pbr("n_pol", (.018, .33, .235), .05, coat=1., bump=.15, bscale=14), None, loc=(x, y, -.04), scale=(1.22, .92, .05), size=2)
        for i in range(2):
            K.tube("ri", [(x + .95 + .16 * i, y + .98, -.1), (x + .95 + .16 * i, y + .98, .42), (x + .95 + .16 * i, y + 1.12, .42), (x + .95 + .16 * i, y + 1.18, .0)], .016, O.BRASS(), None)
    K.light("SUN", (-6, -8, 7), 2.2, (1, .82, .52), .05, (0, 4, 0))
    b = G.burghi()
    RG = K.empty("rng", (0, 0, 0))
    for i in range(8):
        a0, a1 = 2 * PI * i / 8, 2 * PI * (i + 1) / 8
        K.tube("rg", [(.40 * math.cos(a), .40 * math.sin(a), 0) for a in np.linspace(a0, a1, 14)], .125, (G.SAFF(), G.RUST())[i % 2], RG)
    BK = rocks(1, (.55, .55), 9)[0][0]
    SP = G.Spray(1500, 4)

    def anim(t, lt, u):
        w_ = .04 * math.sin(2 * t)
        RG.location, RG.rotation_euler = (-.1 + .05 * math.sin(t), .5, .10 + w_), (.05 * math.sin(2 * t), .06 * math.sin(1.7 * t), .3 * math.sin(.5 * t))
        k = seg(u, .55, .66)
        wet = seg(u, .70, .80)
        bu(T, t, lt, b, RG.location.x, .5, .12, z=-.32 + w_, look=(lerp(0, .8, k), lerp(-.1, .3, k)), wide=lerp(-.1, 1, k), brow=lerp(.7, -.9, k), tilt=.05 * math.sin(2 * t), arms=(1.7, 1.5 + .8 * k), blink=lt - .9 if u < .55 else 9)
        BK.location = (2.75, .75, lerp(4.5, -.05, k * k))
        BK.rotation_euler = (2 * t * (k < 1), 1, 0)
        SP.set(max(0, u - .66) * 2.6, (2.3, .7, 0), .62, 1.0, (-2.6, -.1), 1.1, 1.3)
        cam((lerp(-.75, .05, u), lerp(-1.75, -1.55, u), lerp(1.05, .85, u)), (lerp(.05, .30, u), .7, .58), 21, roll=lerp(-.07, .05, u))
        return {}
    return anim


def fist(par=None, s=1.):
    """A fist of layered rock with a wrist, knuckles towards -z."""
    E = K.empty("fst", (0, 0, 0), par)
    E.scale = (s,) * 3
    m = G.SLATE()
    K.prim("ico_sphere", "fi", m, E, loc=(0, .05, .05), scale=(.62, .46, .46), subdivisions=5)
    for i in range(4):
        x = -.45 + .30 * i
        z = -.36 - .05 * (i in (1, 2))
        K.tube("fi", [(x, .28, .10), (x, .25, z + .02), (x, -.02, z - .06), (x, -.32, z + .02), (x, -.36, z + .28), (x, -.16, z + .36)], .165, m, E, [.9, 1.05, 1.15, 1.05, 1., .8])
    K.tube("fi", [(.62, .10, .20), (.60, -.30, .05), (.30, -.52, -.05), (-.02, -.52, -.02)], .155, m, E, [1.1, 1.05, 1., .85])
    K.tube("fi", [(0, .05, .3), (0, .06, .9), (.03, .05, 1.7), (0, .0, 3.2)], .42, m, E, [1., .86, 1.0, 1.5])
    return E


def s_fist(S, T):
    """And it hit the water like a fist! Out of the dust comes a fist of rock, big as the bay, lifts itself, and drives down; the water under it draws back."""
    F = G.Fjord(0, .3, "fjord26", 1.05, tgt=(-.4, 6, 1.5))
    E = fist(None, 1.0)
    DU = W.Dots(4000, (.52, .36, .17), .05, "n_dst")
    q = np.random.default_rng(4).random((4000, 5))
    c = (-.35, 6.0)

    def anim(t, lt, u):
        k = seg(u, .66, .94) ** 2.2
        z = lerp(lerp(3.2, 3.7, ease(seg(u, .1, .62))), .42, k)
        E.location, E.rotation_euler = (c[0] - .5 * (1 - k), c[1], z), (.05, lerp(-.42, -.02, k), .25)
        dn = ease(seg(u, .5, .94))
        F.water(t, 0, lambda x, y: -.30 * dn * np.exp(-((x - c[0]) ** 2 + (y - c[1]) ** 2) / .9), .02 + .02 * dn)
        a = 6.283 * q[:, 0]
        r = .5 + .8 * q[:, 1]
        DU.set(np.column_stack([E.location.x + r * np.cos(a + .6 * t), c[1] + .3 + r * np.sin(a + .6 * t), z + .1 + 2.6 * q[:, 2] ** 1.3 + .5]), (.010 + .04 * q[:, 3] ** 3))
        s = .02 * k
        cam((lerp(.95, .45, u) + s * math.sin(40 * t), lerp(1.9, 2.5, u), lerp(1.4, .85, u) + s * math.sin(44 * t)), (lerp(-.25, -.30, u), 5.6, lerp(2.75, 1.45, ease(seg(u, .4, 1)))), 19, roll=lerp(.06, -.05, u))
        return {}
    return anim


class Wall:
    """The wave that shoots up: a crown of green glass around c, higher on the far side. set(t, k): k = height 0..1."""

    def __init__(self, c, r0=1.0, H=4.2, alpha=1., n=150, m=44, name="wal"):
        self.c, self.r, self.H, self.n, self.m = c, r0, H, n, m
        mt = K.pbr("n_wal%d" % int(alpha * 10), (.018, .34, .235), .06, coat=1., sss=.25, bump=.35, bscale=3, col2=(.07, .52, .36), cscale=1.2, alpha=alpha)
        self.o = K.mesh(name, [(0, 0, 0)] * (n * m), [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], mt, None)
        self.a, self.v = np.meshgrid(2 * PI * np.arange(n) / n, np.linspace(0, 1, m))
        self.F = W.Dots(5200, (.80, .90, .70), .28, "n_foa")
        self.q = np.random.default_rng(6).random((5200, 6))

    def top(self, a, t):
        return 1 + .16 * np.sin(3 * a + .7) + .10 * np.sin(7 * a + 2 * t) + .07 * np.sin(13 * a - 3 * t)

    def pt(self, a, v, t, k):
        h = self.H * k * self.top(a, t) * np.sin(np.minimum(1, v * 1.06) * PI / 2)
        r = self.r * (1 + .9 * k) * (.72 + .22 * v + .42 * v ** 3) + .05 * np.sin(9 * a + 3 * v - 5 * t) * (1 - .4 * v)
        return self.c[0] + r * np.cos(a), self.c[1] + r * np.sin(a), self.c[2] + h

    def set(self, t, k):
        x, y, z = self.pt(self.a, self.v, t, max(.01, k))
        A.put(self.o, np.stack([x, y, z], -1).reshape(-1, 3))
        q = self.q
        a = 6.283 * q[:, 0]
        g_ = (q[:, 4] + .5 * t) % 1
        x, y, z = self.pt(a, .86 + .14 * q[:, 1], t, max(.01, k))
        o = .5 * g_ * k
        self.F.set(np.column_stack([x + o * np.cos(a), y + o * np.sin(a), z + (.9 * g_ - 1.1 * g_ ** 2) * k * q[:, 2] * 1.3]), min(1, 3 * k) * (.012 + .060 * q[:, 3] ** 3) + 1e-5)


def s_open(S, T):
    """The fist strikes; the fjord opens; a wall of water stands up and up, foam at the top, the light shines through."""
    F = G.Fjord(0, .3, "fjord26", 1.05, tgt=(-.2, 6, 1.5))
    WL = Wall((-.35, 6.0, -.15), .95, 3.7)
    SP = G.Spray(3200, 6)
    K.light("SPOT", (-1.4, 11, 5.0), 1400, (1, .84, .5), .3, (-.3, 6, 1.5), angle=50)

    def anim(t, lt, u):
        k = 1 - (1 - seg(u, .0, .95)) ** 2.0
        F.water(t, 0, lambda x, y: .12 * np.sin(6 * np.hypot(x + .35, y - 6) - 9 * lt) * np.exp(-np.hypot(x + .35, y - 6) * .5) - .3 * np.exp(-((x + .35) ** 2 + (y - 6) ** 2) / .9), .04)
        WL.set(t, k)
        SP.set(lt, (-.35, 6, .1), 3.6, 2.2, (0, 0), 2.6, 1.5)
        s = .06 * math.exp(-1.6 * lt)
        cam((lerp(.55, .85, u) + s * math.sin(40 * t), lerp(2.6, 1.3, u), lerp(.75, .60, u) + s * math.sin(46 * t)), (-.25, 6, lerp(1.0, 2.35, ease(u))), 18, roll=lerp(-.05, .06, u) + s * math.sin(33 * t))
        return {}
    return anim


def s_rise(S, T):
    """It rises! and rises! and rises! We ride upward along the green wall; Burghi in a paper boat on its edge, up past the cliffs, past the peaks, past a surprised gull, to the sky."""
    F = G.Fjord(0, .3, "fjord26", 1.1, tgt=(0, 6, 3))
    WL = Wall((-.25, 7.2, -.2), 1.35, 5.4)
    b = G.burghi()
    b.scale = (.62,) * 3
    BT = O.boat(1.0)
    import wire as W_
    bd, bf = W_.bird((1.35, 5.2, 4.1), 2.2, (.72, .66, .46), 2)

    def anim(t, lt, u):
        k = lerp(.10, 1., (ease(seg(u, .02, .30)) + ease(seg(u, .36, .63)) + ease(seg(u, .70, .97))) / 3)
        F.water(t, 0, None, .05)
        WL.set(t, k)
        a = -1.62 + .07 * math.sin(2 * t)
        x, y, z = (float(v) for v in WL.pt(np.array(a), np.array(1.), t, k))
        BT.location, BT.rotation_euler = (x, y - .10, z + .10), (.10 * math.sin(5 * t), .22 * math.sin(4 * t), .2 * math.sin(2 * t))
        bu(T, t, lt, b, x, y - .10, .12 * math.sin(2 * t), z=z + .12, look=(.1, .95 if math.sin(5 * lt) > 0 else -.7), wide=1., brow=-1, tilt=.14 * math.sin(4 * t), arms=(2.7 + .2 * math.sin(9 * t), 2.7 - .2 * math.sin(9 * t)), blink=9)
        bd.location = (lerp(1.7, .95, u), 5.0, 4.35 + .1 * math.sin(6 * t))
        bd.rotation_euler.z = .5 + .4 * math.sin(2 * t)
        cam((lerp(.75, -.35, u), lerp(1.3, 1.7, u), lerp(.9, z + .35, .93)), (x * .7, 5.6, lerp(.6, z + .30, .95)), 18, roll=.09 * math.sin(2.2 * lt))
        return {}
    return anim


def s_tower(S, T):
    """Two hundred metres! Like a tower of sixty floors. Beside the green wall stands a tower of lit windows, floor on floor; the camera climbs both, counts, and arrives at the same height."""
    A.air("fjord26", .8, (0, 6, 4))
    K.prim("cube", "gr", G.WATER(), None, loc=(0, 12, -.1), scale=(40, 40, .1), size=2)
    V1, F1 = [], []
    E = K.empty("tow", (1.35, 6.2, 0))
    m = K.pbr("n_twr", (.42, .23, .085), .7, bump=.5, bscale=10)
    K.prim("cube", "tw", m, E, loc=(0, 0, 3.0), scale=(.62, .62, 3.0), size=2, bevel=.01)
    Lg = [O.AMB(1.0), K.pbr("n_dkw", (.010, .030, .026), .15, coat=1.), O.AMB(.45)]
    q = random.Random(5)
    B = {0: ([], []), 1: ([], []), 2: ([], [])}
    for f in range(60):
        z = .05 + .1 * f
        for sd in range(2):
            for i in range(9):
                k = q.choice((0, 1, 1, 2))
                v, fc = B[k]
                c = -.52 + .13 * i
                n = len(v)
                if sd == 0:
                    v += [(c - .045, -.626, z - .028), (c + .045, -.626, z - .028), (c + .045, -.626, z + .028), (c - .045, -.626, z + .028)]
                else:
                    v += [(-.626, c + .045, z - .028), (-.626, c - .045, z - .028), (-.626, c - .045, z + .028), (-.626, c + .045, z + .028)]
                fc.append((n, n + 1, n + 2, n + 3))
        if f % 10 == 0:
            K.prim("cube", "tw", O.BRASS(), E, loc=(0, 0, .1 * f), scale=(.645, .645, .012), size=2)
    for k, (v, fc) in B.items():
        K.mesh("tw", v, fc, Lg[k], E, smooth=False)
    K.tube("tw", [(0, 0, 6.0), (0, 0, 6.6)], .02, G.IRON(), E, [1, .3])
    n, m_ = 130, 60
    WV = K.mesh("wv", [(0, 0, 0)] * (n * m_), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m_ - 1) for i in range(n - 1)], K.pbr("n_wal10", (.018, .34, .235), .06, coat=1., sss=.25, bump=.35, bscale=3, col2=(.07, .52, .36), cscale=1.2), None)
    U_, V_ = np.meshgrid(np.linspace(-7.5, .45, n), np.linspace(0, 1, m_))
    FO = W.Dots(2600, (.80, .90, .70), .28, "n_foa")
    Q_ = np.random.default_rng(6).random((2600, 5))
    K.light("SUN", (-6, -8, 7), 1.6, (1, .82, .52), .05, (0, 6, 3))
    b = G.burghi()
    b.scale = (.42,) * 3

    def prof(x, v, t):
        top = 6.0 + .14 * np.sin(1.9 * x + 1.4 * t) + .08 * np.sin(5 * x - 2 * t)
        return 7.0 + .3 * np.sin(1.3 * x + .5 * t) - 1.25 * v ** 4 + .10 * np.sin(3 * x + 4 * v - 3 * t), top * np.sin(v * PI / 2) ** .9

    def anim(t, lt, u):
        y, z = prof(U_, V_, t)
        A.put(WV, np.stack([U_, y, z], -1).reshape(-1, 3))
        x = -7.5 + 7.95 * Q_[:, 0]
        y, z = prof(x, .95 + .05 * Q_[:, 1], t)
        FO.set(np.column_stack([x, y - .35 * Q_[:, 2], z + .32 * (Q_[:, 3] - .45)]), .014 + .055 * Q_[:, 4] ** 3)
        k = ease(seg(u, .04, .88))
        zc = lerp(.8, 5.75, k)
        bu(T, t, lt, b, 1.05, 5.55, -.2, z=6.0, look=(-.7, -.3), wide=.8, brow=-.5, tilt=.08 * math.sin(5 * t), arms=(2.6, 1.3), blink=lt - 1.4)
        cam((lerp(.95, -.15, u), lerp(1.7, 1.2, u), lerp(.5, 5.9, k)), (lerp(.35, .28, u), 6.0, zc), 18, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_towel(S, T):
    """I shall need a towel... a very big one. He stands dripping, the cap hangs over his eyes, kelp round his neck, a sea star on his belly; Ziad hands him a towel as big as a stamp."""
    f = f7.shore(1.1, (0, .5, .9), stones=50)
    b, z = G.burghi(), G.ziad()
    zz = ground(.1, .55)
    B, H = bpy.data.objects["b_body"], bpy.data.objects["b_head"]
    q = random.Random(2)
    kl = K.pbr("n_kel", (.10, .15, .02), .3, coat=.8, bump=.6, bscale=20)
    K.tube("ke", [(.24 * math.cos(a), -.02 + .22 * math.sin(a), .50 + .03 * math.sin(3 * a)) for a in np.linspace(0, 2 * PI, 40)], .035, kl, B)
    K.tube("ke", [(-.12, -.24, .50), (-.15, -.32, .35), (-.13, -.33, .15), (-.17, -.30, .0)], .030, kl, B, [1, 1.2, .9, .3])
    K.tube("ke", [(.25, -.1, .52), (.36, -.16, .40), (.34, -.22, .18)], .030, kl, H, [1, 1.1, .3]).location = (0, 0, .15)
    e = f7.star((.10, -.275, .20), 1.0, B)
    e.rotation_euler = (PI / 2 - .2, 0, 0)
    C_ = bpy.data.objects["bncap"]
    C_.rotation_euler, C_.location = (.22, .1, 0), (0, -.03, .33)
    D = W.Dots(150, (.45, .88, .68), .3, "n_wdr")
    Q_ = np.random.default_rng(5).random((150, 4))
    TW = K.empty("twl", (0, 0, 0))
    K.prim("cube", "tw", G.IVOR(), TW, scale=(.075, .006, .10), size=2, bevel=.004)
    K.prim("cube", "tw", G.RUST(), TW, loc=(0, -.002, -.06), scale=(.077, .006, .012), size=2)

    def anim(t, lt, u):
        f(t)
        s = .02 * math.sin(31 * t)
        bu(T, t, lt, b, .15 + s, .55, -.10, z=zz, look=(lerp(0, -.6, ease(seg(u, .5, .65))), lerp(-.3, .1, u)), wide=.3, brow=-1, tilt=.05 + s, arms=(lerp(.9, 1.5, seg(u, .5, .7)), .9), blink=lt - .9)
        z.location, z.rotation_euler = (-.78, .65, ground(-.78, .65)), (0, 0, .75)
        k = ease(seg(u, .28, .50))
        zi(T, t, z, (lerp(.32, .20, k), lerp(-.12, -.50, k), lerp(.85, 1.02, k), -.2, .9), None, 1, yaw=.30, pitch=.06, brows=.3, lids=.2, blink=lt - 1.3)
        bpy.context.view_layer.update()
        TW.location = z.matrix_world @ Vector((lerp(.32, .20, k), lerp(-.12, -.56, k), lerp(.85, .98, k) - .05))
        TW.rotation_euler = (.1, .15 * math.sin(3 * t), .3)
        g_ = (Q_[:, 0] + 1.1 * t) % 1
        a = 6.28 * Q_[:, 1]
        r = .28 + .05 * Q_[:, 2]
        D.set(np.column_stack([.15 + r * np.cos(a), .55 + r * np.sin(a) * .8, zz + 1.25 * Q_[:, 3] + .1 - .9 * g_ ** 2]), .006 + .010 * Q_[:, 2])
        cam((lerp(.85, .05, u), lerp(-1.75, -1.35, u), zz + lerp(.85, 1.0, u)), (lerp(.0, -.12, u), .6, zz + .90), 21, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_huts(S, T):
    """The wave swept old huts away, a hundred years old. A small grey hut with a horse shoe over the door; the green front comes round the corner, lifts it like a cork, turns it once and carries it off."""
    f = f7.shore(1.1, (0, 2, .9), stones=60)
    z0 = ground(.1, 2.4)
    E, d, R_ = f7.hut((0, 0, 0), .1, .95, broken=False)
    for o in O.under(E):
        if o.type == "MESH" and o.material_slots and o.material_slots[0].material.name.startswith("n_pl"):
            o.data = o.data.copy()
            o.data.materials[0] = K.pbr("n_old%d" % (hash(o.name) % 3), ((.34, .25, .14), (.27, .19, .10), (.40, .30, .17))[len(o.name) % 3], .95, bump=1.6, bscale=9)
    d(.05, 0, 0)
    n, m = 120, 40
    WV = K.mesh("wv", [(0, 0, 0)] * (n * m), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], K.pbr("n_wal10", (.018, .34, .235), .06, coat=1., sss=.25, bump=.35, bscale=3, col2=(.07, .52, .36), cscale=1.2), None)
    U_, V_ = np.meshgrid(np.linspace(-1.5, 7, n), np.linspace(0, 1, m))
    FO = W.Dots(2400, (.80, .90, .70), .28, "n_foa")
    Q_ = np.random.default_rng(6).random((2400, 5))

    def hh(x, y, t, xf):
        """Height of the flood: its front runs from the right to the left; x = distance behind the front."""
        s = np.clip((x - xf) / .9, 0, 1)
        return ground_line(y) + 1.0 * np.sin(s * PI / 2) ** .7 + .10 * np.sin(3 * x + 2 * y - 6 * t) * s + .3 * np.exp(-((x - xf - .55) / .35) ** 2)

    def ground_line(y):
        return .16 * (np.minimum(y, 1) + 1.2) + .05 * np.maximum(0, y - 1)

    def anim(t, lt, u):
        f(t)
        xf = lerp(3.6, -7.5, seg(u, .18, 1.0))
        X_ = xf + U_ * 0 + (U_ + 1.5) * 1.7
        Y_ = -1.6 + 7.6 * V_
        xs = X_ + .35 * np.sin(1.3 * Y_ + t)
        z = hh(xs, Y_, t, xf)
        z = np.where(xs - xf < .02, -1.2, z)
        A.put(WV, np.stack([X_, Y_, z], -1).reshape(-1, 3))
        y = -1.6 + 7.6 * Q_[:, 0]
        x = xf + .9 * Q_[:, 1] + .1
        FO.set(np.column_stack([x - .35 * np.sin(1.3 * y + t), y, hh(x, y, t, xf) + .12 * Q_[:, 2]]), .012 + .045 * Q_[:, 3] ** 3)
        k = ease(seg(u, .46, 1.))
        lift = ease(seg(u, .44, .58))
        E.location = (.15 - 3.4 * k ** 1.5, 2.5 - .3 * k, z0 + .85 * lift + .10 * math.sin(4 * t) * lift)
        E.rotation_euler = (.12 * math.sin(3 * t) * lift, -.22 * lift * math.sin(2.3 * t + 1), .1 + 1.7 * k)
        cam((lerp(-1.3, -.7, u), lerp(-2.0, -2.3, u), lerp(1.45, 1.85, u)), (lerp(.15, -.35, u), 2.2, 1.05), 19, roll=lerp(.05, -.07, u))
        return {}
    return anim


def s_empty(S, T):
    """And were there people here? In the silent fjord he calls through a cone of paper from the small boat; only his echo comes back as rings on the water."""
    F = G.Fjord(0, .3, "fjord26", 1.05, tgt=(0, 3, 1.2))
    import f2608_fjord as f8
    B = f8.rowboat(.8)
    b = G.burghi()
    b.scale = (.8,) * 3
    CN = K.empty("cne", (0, 0, 0))
    K.mesh("cn", [(r * math.cos(a), y, r * math.sin(a)) for y, r in ((0, .035), (-.34, .15)) for a in np.linspace(0, 2 * PI, 41)], [(i, i + 1, 42 + i, 41 + i) for i in range(40)], G.PAPR(), CN).modifiers.new("s", "SOLIDIFY").thickness = .006

    def anim(t, lt, u):
        s = max(0, T.amp(t, "B"))
        F.water(t, 0, lambda x, y: .035 * np.sin(11 * np.hypot(x, y - 1.2) - 9 * t) * np.exp(-np.hypot(x, y - 1.2) * .45), .010)
        B.location, B.rotation_euler = (-.05, 1.35, .10 + .015 * math.sin(2 * t)), (.02 * math.sin(2 * t), .04 * math.sin(1.7 * t), .5)
        a = lerp(-.55, .45, ease(u))
        bu(T, t, lt, b, -.08, 1.30, a, z=.17 + .015 * math.sin(2 * t), look=(.3 * math.sin(lt), .2), wide=.4, brow=-.4, tilt=.04 * math.sin(2 * t), arms=(1.2, 2.2), blink=lt - .8)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_head"].matrix_world
        CN.location = h @ Vector((0, -.27, .10))
        CN.rotation_euler = (h.to_euler().x - .12, h.to_euler().y, h.to_euler().z)
        CN.scale = (1 + .10 * s,) * 3
        cam((lerp(1.05, .30, u), lerp(-.95, -1.25, u), lerp(.70, .95, u)), (lerp(-.05, .05, u), 1.8, lerp(1.0, 1.15, u)), 19, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_cruise(S, T):
    """Nobody. But only one day before, a ship with tourists passed close by here! Evening; an ivory ship with rows of lit windows slides through calm water, music; above it, still, the mountain leans and looks down."""
    F = G.Fjord(1, .35, "fjord26", .8, tgt=(0, 6, 1.8))
    E = G.ship("tour", (0, 0, 0), .62)
    b_ = [K.light("POINT", (x, y, .6), 2.2, (1, .62, .25), .1, None, E) for x in (-.8, .5) for y in (-.6, .6)]
    q = random.Random(4)
    for i in range(24):
        f = i / 23
        K.prim("uv_sphere", "fl", O.AMB(2.6), E, loc=(lerp(-1.35, 1.35, f), 0, 1.45 - .55 * (2 * f - 1) ** 2 - .10 * math.sin(PI * 4 * f) ** 2), radius=.022, segments=12, ring_count=8)
    K.tube("fl", [(lerp(-1.35, 1.35, f), 0, 1.45 - .55 * (2 * f - 1) ** 2 - .10 * math.sin(PI * 4 * f) ** 2 + .02) for f in np.linspace(0, 1, 80)], .004, G.INK(), E)
    WK = W.Dots(900, (.80, .88, .62), .30, "n_wak")
    Q_ = np.random.default_rng(3).random((900, 4))
    ey = G.Z5.eyes(K.empty("pke", (-4.05, 8.05, 4.25)), .17, .26, 0, 0)

    def anim(t, lt, u):
        F.water(t, 0, None, .010)
        y = lerp(3.6, 8.4, u)
        E.location, E.rotation_euler = (.25, y, .06), (0, .012 * math.sin(1.7 * t), PI / 2)
        d = Q_[:, 0] * 4
        s = np.sign(Q_[:, 1] - .5)
        WK.set(np.column_stack([.25 + s * (.12 + .28 * d) + .08 * (Q_[:, 2] - .5), y - .8 - d, np.full(900, .03)]), .016 * np.exp(-d * .5) * (.3 + Q_[:, 3]))
        k = seg(u, .52, .62)
        G.Z5.look(ey, lerp(.7, .95, u), -.7, .17, lt - .55 * 5 if u < .6 else (lt * .7) % 2, .1)
        cam((lerp(1.55, 1.05, u), lerp(1.6, 3.6, u), lerp(1.15, .75, u)), (lerp(-.1, -1.0, ease(u)), lerp(6.0, 8.6, u), lerp(.95, 2.15, ease(u))), 18, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_late(S, T):
    """One single day! From now on I shall never again hate a delay! He hugs a station clock as large as he is and kisses the glass; its hand runs backwards with joy."""
    import f2508_fall as f8_
    f = G.flat((.105, .125, .042), 0, 2.6, 24, 1.05, 3, pipe=6, lamps=((-1.4, .9, 2.7), (1.5, .9, 2.7)))
    E, H = f8_.watch(1.25)
    K.tube("ps", [(.38, .82, 0), (.38, .82, .45)], .05, G.IRON(), None)
    K.prim("cylinder", "ps", G.IRON(), None, loc=(.38, .82, .03), radius=.28, depth=.06, vertices=50, bevel=.01)
    b = G.burghi()

    def anim(t, lt, u):
        f(t, .5)
        s = .07 * math.sin(3.2 * lt)
        E.location, E.rotation_euler = (.38, .82, 1.02), (0, s, -.32)
        H.rotation_euler.y = -3.5 * lt
        bu(T, t, lt, b, -.42 + .3 * s, .52, .18, z=.05 + .05 * abs(math.sin(3.2 * lt)), look=(.6, .1), wide=.1, brow=1, yaw=.12, tilt=.20 + s, arms=(1.4, 1.75), blink=.09 if u > .45 else lt - .9)
        cam((lerp(-1.05, -.10, u), lerp(-1.45, -1.15, u), lerp(1.25, 1.10, u)), (.06, .75, 1.08), 21, roll=lerp(-.07, .06, u))
        return {}
    return anim
