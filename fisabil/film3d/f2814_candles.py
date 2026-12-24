"""FILM 28, scene 14: a hundred candles: how old she grows; and why the paper could still come true.

Lines: 0 Z in her scales are rings. And each ring is a year | 1 B one... ten... fifty... how old are you, madam? | 2 Z she may live a hundred years! | 3 B she says: do not ask a lady her age | 4 Z and she carries her young in her belly... five years! | 5 B five?! and I get tired of carrying my bag! | 6 Z that is why she is very rare. And nets do not ask whom they carry | 7 B so... the paper may come true? | 8 Z her family survived a rock that killed the dinosaurs of the world. And may not survive us | 9 B not today"""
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
try:
    import f2808_wanted as E8
    import f2812_down as E12
    import f2813_head as E13
except ImportError:
    pass
SOURCES = [(0, 0, "National Geographic"), (2, 2, "National Geographic"), (4, 4, "National Geographic"), (6, 6, "National Geographic"), (8, 8, "Natural History Museum")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_match)), dict(t0=w(0) - .3, f=live(s_scale)), dict(t0=w(1) - .3, f=live(s_count)), dict(t0=w(2) - .3, f=live(s_cake)), dict(t0=w(3) - .3, f=live(s_lady)), dict(t0=w(4) - .3, f=live(s_young)), dict(t0=w(5) - .3, f=live(s_bag)),
            dict(t0=w(6) - .3, f=live(s_rare)), dict(t0=g(6, .45), f=live(s_nets)), dict(t0=w(7) - .3, f=live(s_true)), dict(t0=w(8) - .3, f=live(s_rock)), dict(t0=g(8, .66), f=live(s_us)), dict(t0=e(8) + .1, f=live(s_out)), dict(t0=w(9) - .3, f=live(s_today))]


class Flames:
    """Many small flames as two clouds of beads."""

    def __init__(self, P_, s=1.):
        self.P, self.s, n = np.array(P_, float), s, len(P_)
        self.n = n
        self.D = W.Dots(3 * n, (1, .56, .10), 5., "flm")
        self.q = np.random.default_rng(2).random(n)

    def set(self, t, k):
        """k: array 0..1 per candle."""
        k = np.broadcast_to(np.asarray(k, float), (self.n,))
        w = np.sin(9 * t + 40 * self.q)
        o = np.concatenate([self.P + np.column_stack([.004 * w * j, 0 * w, (.012 + .020 * j) * np.ones(self.n)]) * self.s for j in range(3)])
        r = np.concatenate([k * (.015, .012, .007)[j] * (1 + .12 * w) * self.s for j in range(3)])
        self.D.set(o, r)


def cake(s=1., n=100):
    """Three storeys, honey and green, for a hundred candles. Returns (E, wick points in world space for E at the origin)."""
    E = K.empty("cke", (0, 0, 0))
    c, g_ = mat("o_ck1", (.86, .70, .42), .6, sss=.3), mat("o_ck2", (.70, .30, .03), .3, coat=.8, sss=.2)
    gr = mat("o_ck3", (.05, .28, .17), .35, coat=.7)
    P_, z = [], 0
    cnt = (46, 32, 22)
    for l, (r, h) in enumerate(((.70, .26), (.50, .24), (.30, .22))):
        K.prim("cylinder", "ck", c, E, loc=(0, 0, z + h / 2), radius=r, depth=h, vertices=110, bevel=.025)
        for i in range(int(r * 46)):
            a = 2 * PI * i / int(r * 46)
            q = .06 + .035 * math.sin(3 * i)
            K.tube("ck", [((r + .004) * math.cos(a), (r + .004) * math.sin(a), z + h - .01), ((r + .014) * math.cos(a), (r + .014) * math.sin(a), z + h - q * .5), ((r + .007) * math.cos(a), (r + .007) * math.sin(a), z + h - q)], .022, g_, E, [1, 1, .9])
            if i % 2:
                K.prim("uv_sphere", "ck", gr, E, loc=((r + .012) * math.cos(a), (r + .012) * math.sin(a), z + .03), radius=.026, segments=16, ring_count=10)
        K.prim("cylinder", "ck", g_, E, loc=(0, 0, z + h), radius=r + .012, depth=.024, vertices=110, bevel=.01)
        z += h
        r2 = (.60, .40, 0)[l]
        for i in range(cnt[l]):
            if l < 2:
                a = 2 * PI * i / cnt[l]
                x, y = r2 * math.cos(a), r2 * math.sin(a)
            else:
                f = math.sqrt((i + .5) / cnt[l]) * .25
                x, y = f * math.cos(2.4 * i), f * math.sin(2.4 * i)
            K.prim("cylinder", "cnd", (O.IVOR(), G.SAFF(), O.EMER())[i % 3], E, loc=(x, y, z + .07), radius=.010, depth=.12, vertices=14)
            P_.append((x, y, z + .135))
    return E, P_


def s_match(S, T):
    """A match under water, somehow: in a bubble of air Burghi strikes it; in the bubble a flame; the dark turns gold; two large eyes behind him."""
    E13.bottom(.22)
    b = CO.burghi()
    F, act = CO.cola(None, 2.3)
    bu_ = K.prim("uv_sphere", "bbl", K.pbr("c_ptr3", (.7, 1, .8), .01, coat=1., alpha=.12), None, radius=.20, segments=60, ring_count=40)
    st = K.tube("mtc", [(0, 0, -.12), (0, 0, .06)], .010, O.WOOD(1), K.empty("me", (0, 0, 0)))
    fl = Flames([(0, 0, 0)], 2.6)
    l = K.light("POINT", (0, 0, 0), 0, (1, .62, .22), .06)
    lamp_ = K.light("AREA", (-2.0, -.6, 3.), 24, (.5, 1, .74), 1., (0, 2, 1))

    def anim(t, lt, u):
        k = ease(seg(u, .26, .36))
        p = Vector((.25, 1.25, 1.18 + .02 * math.sin(2 * t)))
        bu_.location = p
        st.parent.location = p + Vector((0, 0, -.06))
        fl.P = np.array([tuple(p + Vector((0, 0, .0)))])
        fl.set(t, k)
        l.location, l.data.energy = p + Vector((0, -.05, .06)), 26 * k * (1 + .08 * math.sin(21 * t))
        bu(T, t, lt, b, -.28, 1.75, .15, look=(.5, .0), wide=.6 * k, brow=.8, arms=(1.0, 1.75), blink=lt - .3)
        F.location, F.rotation_euler = (.75, 3.1, 1.40), (0, .1, .75)
        act(t, .1, .6, .1, (.5, 0), lt - 1.7)
        cam((lerp(-.75, .20, u), lerp(-.75, -.35, u), lerp(1.05, 1.22, u)), (.05, 2.0, 1.16), 21, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_scale(S, T):
    """In her scales are rings. And each ring is a year. One scale as large as a window, held against the lamp: thin rings light up from the middle outwards, one after the other, like in a tree."""
    D.deep(.45, "green", 220)
    E = K.empty("scl", (0, 2.6, 1.25))
    n, m = 140, 60
    a, r = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    sh = lambda a: 1.02 * (1 + .10 * np.cos(2 * a) + .05 * np.sin(3 * a))
    X_, Z_ = r * sh(a) * np.cos(a), r * sh(a) * np.sin(a) * .92
    K.mesh("sc", np.stack([X_, .22 * r ** 2 + .008 * np.sin(100 * r), Z_], -1).reshape(-1, 3), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], K.pbr("c_scw", (.10, .30, .26), .12, coat=1., sss=.4, alpha=.92), E)
    RG = []
    q = random.Random(2)
    N_ = 34
    for i in range(N_):
        f = (i + 1) / (N_ + 1)
        mt = K.pbr("c_rl%d" % (i % 3), ((1, .70, .24), (.9, .52, .12), (1, .80, .40))[i % 3], .3, emit=((1, .60, .14), (1, .42, .06), (1, .70, .26))[i % 3], es=1.7)
        RG.append(K.tube("rn", [(f * float(sh(b)) * math.cos(b), .22 * f * f - .016, f * float(sh(b)) * math.sin(b) * .92) for b in np.linspace(0, 2 * PI, 60)], .0065 * (.7 + .6 * q.random()), mt, E))
    K.light("AREA", (0, 4.2, 1.6), 120, (.7, 1, .74), 1.4, (0, 2.6, 1.2)).visible_camera = False
    K.light("AREA", (-1.8, -.4, 2.6), 70, (1, .80, .48), .8, (0, 2.6, 1.2)).visible_glossy = False
    z = P.ziad((1.35, 2.2, 0), -.45)

    def anim(t, lt, u):
        k = seg(u, .08, .88) * N_
        for i, o in enumerate(RG):
            o.hide_render = i > k
        E.rotation_euler = (0, .05 * math.sin(.8 * t), .28 * math.sin(.7 * t))
        zi(T, t, z, (.26, -.16, .92, .1, .6), (-.36, -.46, 1.30 + .04 * math.sin(2 * t), -.5, .3), 1, yaw=-.3, brows=.4, blink=lt - .9)
        cam((lerp(.35, .30, u), lerp(1.0, -1.15, ease(u)), 1.28), (lerp(.0, .32, ease(u)), 2.6, 1.25), 23, roll=lerp(.12, -.04, u))
        return {}
    return anim


def s_count(S, T):
    """One... ten... fifty... how old are you, madam? Burghi walks along her with a reading glass, scale by scale; numbers of light beads string up over him; she turns the eye."""
    E13.bottom()
    E13.lamp()
    F, act = CO.cola(None, 2.8)
    b = CO.burghi()
    lp = K.empty("lup", (0, 0, 0))
    K.prim("torus", "lp", O.BRASS(), lp, rot=(PI / 2, 0, 0), major_radius=.13, minor_radius=.014, major_segments=60)
    K.prim("cylinder", "lp", K.pbr("c_ptr2", (.5, .8, .6), .02, coat=1., alpha=.22), lp, rot=(PI / 2, 0, 0), radius=.125, depth=.01, vertices=50)
    K.tube("lp", [(.09, 0, -.09), (.22, 0, -.22)], .016, O.WOOD(1), lp)
    BD = W.Dots(50, (1, .72, .24), 3., "bds")
    P_ = np.array([(-1.05 + .235 * (i % 10), 2.95, 1.85 + .16 * (i // 10)) for i in range(50)])

    def anim(t, lt, u):
        F.location, F.rotation_euler = (.05, 2.85, 1.10 + .02 * math.sin(t)), (0, 0, .05)
        act(t, .08, .6, .05, (lerp(-.7, .9, ease(seg(u, .55, .7))), -.1), lt - 1.4)
        x = lerp(.9, -.95, ease(seg(u, 0, .72)))
        bu(T, t, lt, b, x, 1.9, lerp(.4, -.15, seg(u, .55, .7)), look=(lerp(-.2, -.6, u), lerp(-.2, .3, seg(u, .6, .7))), wide=.2, brow=.4, arms=(1.0, 1.35), blink=lt - 1.1)
        lp.location = (x + .32, 1.55, 1.02)
        c = 1 if u < .22 else 10 if u < .42 else 50
        n = 1 + 49 * seg(u, .22, .62) ** 1.6
        BD.set(P_, .030 * np.clip(n - np.arange(50), 0, 1))
        cam((lerp(.95, -.45, ease(u)), lerp(-1.35, -1.05, u), lerp(1.45, 1.25, u)), (lerp(.25, -.22, u), 2.3, 1.22), 20, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_cake(S, T):
    """She may live a hundred years! A cake of three storeys on the sea bed, a hundred candles: the light runs up it like a fuse; the fish behind it is suddenly all gold; Burghi throws spots of paper."""
    E13.bottom(.5)
    F, act = CO.cola(None, 2.6)
    E, P_ = cake(1.)
    E.location = (0, 2.1, .02)
    fl = Flames(np.array(P_) + np.array([0, 2.1, .02]), 1.35)
    l = K.light("POINT", (0, 1.9, 1.4), 0, (1, .62, .22), .25)
    l2 = K.light("POINT", (0, 2.9, 1.1), 0, (1, .62, .22), .25)
    K.light("AREA", (-2., -.8, 2.8), 50, (1, .80, .48), 1., (0, 2.2, .8)).visible_glossy = False
    K.light("AREA", (2.2, -.4, 1.4), 40, (.5, 1, .74), 1., (0, 2.2, .8)).visible_glossy = False
    b = CO.burghi()
    q = np.random.default_rng(3).random((160, 4))
    CF = [W.Dots(80, c, .1, "cnf%d" % i) for i, c in enumerate(((.95, .62, .10), (.08, .45, .28)))]

    def anim(t, lt, u):
        k = np.clip((seg(u, .08, .62) * 112 - np.arange(100)) / 6, 0, 1)
        fl.set(t, k)
        m = float(k.mean())
        l.data.energy, l2.data.energy = 60 * m * (1 + .05 * math.sin(17 * t)), 90 * m
        F.location, F.rotation_euler = (.0, 3.45, 1.35 + .03 * math.sin(1.4 * t)), (0, 0, .12)
        act(t, .15, .9, .30 * seg(u, .5, .7), (.3, -.5), lt - 1.5)
        bu(T, t, lt, b, 1.30, 1.75, -.35, look=(-.6, .2), wide=.6, brow=.9, arms=(2.0, 2.0) if u > .6 else (1.1, 1.1), blink=lt - 1.2)
        for i, D_ in enumerate(CF):
            v = q[i * 80:(i + 1) * 80]
            a = seg(u, .60, 1.0)
            D_.set(np.column_stack([1.2 - 2.4 * v[:, 0] * a + .05 * np.sin(6 * t + 9 * v[:, 1]), 1.7 + .5 * v[:, 1], 1.5 + 1.3 * v[:, 2] * a - .9 * a * a]), .020 * (a > 0))
        cam((lerp(-1.2, .30, ease(u)), lerp(-1.1, -1.35, u), lerp(.65, 1.45, u)), (lerp(.0, .15, u), 2.4, lerp(.75, .95, u)), 20, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_lady(S, T):
    """She says: do not ask a lady her age. The fish turns her head away with half closed eyes; a pearl ear ring... she has put one candle behind the other and shows only three; Burghi bows."""
    E13.bottom(.6)
    E13.lamp(1., (0, 2.4, 1.1))
    F, act = CO.cola(None, 2.6)
    b = CO.burghi()
    fn = K.empty("fan", (0, 0, 0))
    CO.fan(fn, G.SAFF(), O.EMER(), 13, .34, -1.15, 1.15, .02)

    def anim(t, lt, u):
        k = ease(seg(u, .30, .55))
        F.location, F.rotation_euler = (.75, 2.6, 1.15 + .02 * math.sin(1.4 * t)), (0, .12 * k, lerp(.35, .75, k))
        act(t, .08, .6, .12 * abs(math.sin(5 * lt)) * (u < .6), (lerp(.6, -.4, k), .4 * k), lt - 1.3, brow=.65 * k)
        fn.location = (-.35, 1.75, .85 + .03 * math.sin(7 * lt))
        fn.rotation_euler = (.0, -PI / 2 + .25 * math.sin(7 * lt), PI / 2)
        bu(T, t, lt, b, -.95, 1.75, .4, look=(.6, -.3 * k), brow=lerp(.4, -.8, k), tilt=.18 * k, arms=(lerp(1.1, .7, k), lerp(1.1, .8, k)), blink=lt - .9)
        cam((lerp(-.85, .25, ease(u)), lerp(-1.1, -.70, u), lerp(1.35, 1.20, u)), (lerp(-.10, .05, u), 2.2, 1.08), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def pup(s=.42):
    return CO.cola(None, s)


def s_young(S, T):
    """And she carries her young in her belly... five years! Her flank turns clear as amber glass: inside five small ones curl on golden yolk balls, one yawns, one kicks; above her five little moons go by."""
    D.deep(.55, "green", 260)
    E13.lamp(.8, (0, 2.6, 1.1))
    F, act = CO.cola(None, 3.3)
    PU = [pup(.50) for _ in range(5)]
    YK = [K.prim("uv_sphere", "ylk", K.pbr("c_ylk", (1, .56, .06), .15, coat=1., sss=.4, emit=(1, .44, .04), es=.55), None, radius=.105, segments=40, ring_count=26) for _ in range(5)]
    gl = K.prim("uv_sphere", "blg", K.pbr("c_blg", (1, .60, .16), .03, coat=1., alpha=.22, emit=(1, .46, .08), es=.10), None, scale=(.98, .16, .40), segments=90, ring_count=50)
    bk = K.prim("uv_sphere", "blg", K.pbr("c_blk", (.16, .055, .018), .8), None, scale=(.95, .05, .375), segments=90, ring_count=50)
    MO = [K.prim("uv_sphere", "moo", K.pbr("c_moo", (.80, .84, .62), .6, emit=(.70, .84, .56), es=1.0, bump=.6, bscale=5), None, radius=.14, segments=36, ring_count=24) for _ in range(5)]
    l = K.light("POINT", (-.1, 1.75, 1.15), 0, (1, .62, .22), .2)

    def anim(t, lt, u):
        k = ease(seg(u, .10, .34))
        F.location, F.rotation_euler = (.10, 2.9, 1.10 + .02 * math.sin(1.2 * t)), (0, 0, .0)
        act(t, .0, .5, .05, (.4, -.3), lt - 1.6)
        z0 = 1.05 + .02 * math.sin(1.2 * t)
        gl.location, gl.scale = (.0, 2.42, z0), (.98 * k + .001, .16, .40 * k + .001)
        bk.location, bk.scale = (.0, 2.42, z0), (.95 * k + .001, .05, .375 * k + .001)
        l.data.energy = 9 * k
        for i, ((p, a), y) in enumerate(zip(PU, YK)):
            q = ease(seg(u, .24 + .04 * i, .40 + .04 * i))
            x = -.68 + .34 * i
            p.location = (x, 2.33, z0 + .07 * (-1) ** i + .02 * math.sin(2 * t + i))
            p.scale = (.50 * q + .001,) * 3
            p.rotation_euler = (0, .5 * (-1) ** i + .2 * math.sin(1.4 * t + 2 * i) + (.5 * math.sin(9 * lt) if i == 3 and .6 < u < .75 else 0), 0 if i % 2 else PI)
            a(t + i, .5, 1.2, .8 * math.sin(PI * seg(u, .55, .75)) if i == 1 else .05, (.3, .2), lt - .8 - .3 * i)
            y.location, y.scale = (x + .02, 2.30, z0 + .07 * (-1) ** i - .10), (q + .001,) * 3
        for i, o in enumerate(MO):
            q = seg(u, .42 + .09 * i, .52 + .09 * i)
            o.location = (-.95 + .48 * i, 3.4, 2.05 + .10 * math.sin(PI * i / 4))
            o.scale = (q + .001,) * 3
        cam((lerp(-1.1, .30, ease(u)), lerp(-1.1, -.80, u), lerp(1.45, 1.25, u)), (lerp(-.12, .05, u), 2.5, lerp(1.1, 1.28, u)), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_bag(S, T):
    """Five?! And I get tired of carrying my bag! Burghi drags a tiny bag as if it were a rock; he sits down on it, out of breath; the bag squeaks: the duck is in it."""
    E13.bottom()
    E13.lamp()
    b = CO.burghi()
    c = O.case(.62, (.50, .14, .03))
    c = c[0] if isinstance(c, tuple) else c
    d = O.duck(.62)
    bb = CO.Bub(20, .9, .028, .05, 5)

    def anim(t, lt, u):
        k = seg(u, 0, .58)
        x = lerp(-.95, .10, k)
        s_ = abs(math.sin(6 * lt)) * (u < .58)
        h = ease(seg(u, .62, .74))
        bu(T, t, lt, b, x + .25 * h, 2.1, lerp(.55, .0, h), z=.16 * h, look=(lerp(.5, 0, h), -.1), brow=-.9, tilt=.14 * (1 - h) + .04 * math.sin(9 * lt), arms=(lerp(1.4, .7, h), .8), blink=(lt - .6) % 1.1)
        c.location, c.rotation_euler = (x - .62 + .55 * h, 2.15, .02 + .03 * s_), (0, .05 * s_, .2)
        d.location, d.rotation_euler = (x - .62 + .55 * h, 1.98, .26 + .20 * ease(seg(u, .78, .9))), (0, .1 * math.sin(6 * t), -PI / 2 + .2)
        bb.set(t, (x + .2, 1.8, 1.4), h)
        cam((lerp(.85, -.20, u), lerp(-1.05, -.65, u), lerp(1.05, 1.15, u)), (lerp(-.25, .05, u), 2.1, .86), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_rare(S, T):
    """That is why she is very rare. The great dark sea seen from far: one small blue fish; slowly far away a second one; that is all."""
    D.deep(.9, "jade", 700)
    F, act = CO.cola(None, 1.5)
    F2, a2 = CO.cola(None, 1.3)
    K.light("AREA", (-2., -.8, 4.4), 180, (.7, 1, .76), 1.2, (0, 3, 1.2)).visible_glossy = False
    q = np.random.default_rng(5).random((500, 4))
    RY = []

    def anim(t, lt, u):
        F.location, F.rotation_euler = (lerp(.6, -.3, u), 3.2, 1.15 + .05 * math.sin(t)), (0, .1, .5)
        act(t, .4, 1, 0, (.3, .2), lt - .8)
        F2.location, F2.rotation_euler = (lerp(4.4, 3.2, u), 11, 3.0), (0, 0, .3)
        a2(t, .4, 1)
        cam((lerp(-.3, .3, u), lerp(1.0, -4.0, ease(u)), lerp(1.2, 1.6, u)), (lerp(.3, .7, u), 3.4, lerp(1.15, 1.55, u)), 20, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_nets(S, T):
    """And nets do not ask whom they carry. A wall of rope comes out of the dark, wide, silent, with floats on top; small fish pour out of its way; it passes over the lens; behind the meshes a golden eye."""
    D.deep(.6, "green", 300)
    E13.lamp(.6)
    n, m = 60, 36
    N_ = E8.fishnet(n, m)
    N_.modifiers["w"].thickness = .022 if "w" in N_.modifiers else .02
    X_, Z_ = np.meshgrid(np.linspace(-4.5, 4.5, n), np.linspace(-1.2, 3.2, m))
    FL = [K.prim("uv_sphere", "flo", P.RUST() if i % 2 else G.SAFF(), None, radius=.15, segments=30, ring_count=20) for i in range(12)]
    F, act = CO.cola(None, 2.3)
    import aqua as AQ
    from f2802_fin import FCOL
    sh = [AQ.fish(None, *FCOL[i % 5], 1.1, i) for i in range(26)]
    q = random.Random(4)
    H0 = [(q.uniform(-2.2, 2.2), q.uniform(0, 2.), q.uniform(.0, 2.3)) for _ in sh]

    def anim(t, lt, u):
        y0 = lerp(7.0, 1.3, ease(u))
        f = lambda x, z: y0 + .28 * np.sin(.8 * x + 1.1 * t) + .22 * np.sin(1.3 * z - .9 * t) + .10 * x * x * .5 * 0 - .06 * x * x
        A.put(N_, np.stack([X_, f(X_, Z_), Z_], -1).reshape(-1, 3))
        for i, o in enumerate(FL):
            x = -4.4 + .8 * i
            o.location = (x, float(f(np.array(x), np.array(3.2))), 3.2)
        F.location, F.rotation_euler = (.45, y0 + 1.1, 1.25 + .05 * math.sin(2 * t)), (0, .15 * math.sin(2 * t), .9)
        act(t, .7, 1.3, .3 * abs(math.sin(4 * lt)), (.5, .2), lt - 1.5, f=2.2)
        for i, ((e, mv), (x, y, z)) in enumerate(zip(sh, H0)):
            yy = y0 - 1.0 - y * .8 - .8 * u
            e.location = (x * (1 + .8 * u) + .05 * math.sin(3 * t + i), yy, z)
            e.rotation_euler = (0, 0, .4 * math.sin(2 * t + i) + (0 if i % 2 else .5))
            mv(3 * t + i) if callable(mv) else None
        cam((lerp(-.6, .25, u), lerp(-2.2, -1.1, u), lerp(.8, 1.25, u)), (lerp(.0, .25, u), 3, 1.25), 20, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_true(S, T):
    """So... the paper may come true? The old death certificate sinks past Burghi, turning; the round stamp begins to glow; he catches it by the corner."""
    E13.bottom(.5)
    E13.lamp(.8)
    b = CO.burghi()
    c = CO.cert(None, .50, .62, "s28_dead.png")
    l = K.light("POINT", (0, 0, 0), 0, (1, .36, .08), .06)

    def anim(t, lt, u):
        k = ease(seg(u, .0, .55))
        c.location = (lerp(.7, .42, k) + .16 * math.sin(3 * lt) * (1 - k), 1.40, lerp(2.3, .98, k))
        c.rotation_euler = (.35 * math.cos(3 * lt) * (1 - k) - .10, .25 * math.sin(3 * lt) * (1 - k), -.10)
        l.location, l.data.energy = c.location + Vector((.12, -.12, -.19)), 1.6 * seg(u, .5, .7) * (.8 + .2 * math.sin(11 * lt))
        bu(T, t, lt, b, -.30, 1.80, .30, look=(.6, lerp(.9, -.2, k)), wide=.7, brow=-.9, tilt=.06, arms=(1.0, lerp(1.9, 1.35, k)), blink=lt - 1.2)
        cam((lerp(-.80, .20, ease(u)), lerp(-1.0, -.45, u), lerp(1.25, 1.12, u)), (lerp(.02, .10, u), 1.8, lerp(1.25, 1.02, k)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_rock(S, T):
    """Her family survived a rock that killed the dinosaurs of the world. The burning rock falls through a sky of rust into the sea: light, a ring of steam; under water the same fish, quite calm, swims through falling ash."""
    P.air("dusk27", 1., (0, 12, 1))
    sea = P.Sea(1.15, y=(1.2, 170))
    rk = K.prim("ico_sphere", "ast", K.pbr("c_ast", (.10, .055, .03), .9, bump=1.6, bscale=5, col2=(1, .30, .03), cscale=4, emit=(1, .26, .02), es=.8), None, radius=.75, subdivisions=6)
    q = np.random.default_rng(3).random((900, 4))
    TR = W.Dots(600, (1, .50, .10), 3.5, "trl")
    AS = W.Dots(300, (.42, .30, .17), .15, "ash")
    F, act = CO.cola(None, 2.1)
    l = K.light("POINT", (0, 0, 0), 900, (1, .50, .14), .6)
    K.light("AREA", (-1.8, -1.2, 1.6), 80, (1, .74, .42), .8, (0, 2, .4)).visible_glossy = False
    K.light("AREA", (1.8, -1.0, 1.0), 40, (.5, 1, .74), .8, (0, 2, .4)).visible_glossy = False
    K.prim("cube", "wtr", K.pbr("c_wbk", (.012, .11, .085), .9, emit=(.010, .12, .09), es=.35), None, loc=(0, 6, -2.4), scale=(14, .05, 3.55), size=2)

    def anim(t, lt, u):
        k = seg(u, .02, .50)
        p = Vector((lerp(5.5, .9, k), lerp(26, 15, k), lerp(11, .8, k)))
        rk.location, rk.rotation_euler = p, (3 * lt, 2 * lt, 0)
        rk.hide_render = k >= 1
        l.location = p + Vector((0, -1.5, .5))
        l.data.energy = 1500 * (k < 1) + 9000 * math.exp(-9 * max(0, u - .50)) * (k >= 1)
        a = q[:600, 0]
        an = 2 * PI * q[:600, 1]
        if k < 1:
            TR.set(np.column_stack([p.x + 6 * a + .5 * (1 - a) * np.cos(an) * q[:600, 2], p.y + 9 * a, p.z + 9 * a * 1.0 + .5 * (1 - a) * np.sin(an) * q[:600, 2]]), .10 * (1 - a) * (.4 + q[:600, 3]))
        else:
            g_ = min(1, (u - .50) * 3)
            r = (.6 + 7 * g_ ** .6) * (.75 + .25 * q[:600, 2])
            TR.set(np.column_stack([.9 + r * np.cos(an), 15 + .5 * r * np.sin(an), 1.2 + (3.2 * a) * g_ * (1.4 - g_)]), .16 * (1 - .8 * g_) * (.4 + q[:600, 3]))
        z_ = (q[600:, 2] - .10 * t) % 1
        AS.set(np.column_stack([-3 + 6 * q[600:, 0], 1.3 + 2.4 * q[600:, 1], -1.2 + 2.3 * z_]), .012 * seg(u, .6, .8) * (.5 + q[600:, 3]))
        F.location, F.rotation_euler = (lerp(1.3, -.45, u), 2.3, .25 + .03 * math.sin(2 * t)), (0, .03, .10)
        act(t, .5, 1, 0, (.3, lerp(.6, .0, u)), lt - 1.1)
        cam((lerp(-.6, .25, u), lerp(-2.6, -2.2, u), lerp(1.0, .75, u)), (lerp(.15, -.05, u), 2.6, lerp(1.35, .85, u)), 18, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_us(S, T):
    """And may not survive us. Over the same calm fish a shadow of a boat, and from it, very slowly, a net comes down like an evening."""
    D.deep(.9, "jade", 300)
    E13.lamp(.8)
    F, act = CO.cola(None, 2.1)
    B = O.boat(2.6)
    B = B[0] if isinstance(B, tuple) else B
    n, m = 34, 26
    N_ = E8.fishnet(n, m)
    X_, Z_ = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    l = [x for x in bpy.data.objects if x.type == "LIGHT" and x.data.energy > 1500]
    E0 = [x.data.energy for x in l]

    def anim(t, lt, u):
        for x, e in zip(l, E0):
            x.data.energy = e * (1 - .55 * u)
        B.location, B.rotation_euler = (.3, 4.2, 4.0 + .05 * math.sin(t)), (.03 * math.sin(t), 0, .3)
        k = ease(seg(u, .05, 1))
        z1 = lerp(3.7, .85, k)
        r = 1.75 * np.sqrt(Z_) * (1 + .05 * np.sin(7 * X_ + 2 * t))
        A.put(N_, np.stack([.0 + r * np.cos(X_), 2.9 + .75 * r * np.sin(X_), 3.9 + (z1 - 3.9) * Z_ ** 1.6 + .04 * np.sin(5 * X_ + 3 * t)], -1).reshape(-1, 3))
        F.location, F.rotation_euler = (.05, 2.9, .95 + .03 * math.sin(1.6 * t)), (0, .08, .15)
        act(t, .15, .8, 0, (.2, .9), lt - 1.2)
        cam((lerp(.9, -.2, u), lerp(-1.6, -1.9, u), lerp(.6, .75, u)), (.02, 2.8, lerp(1.35, 1.55, u)), 18, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_out(S, T):
    """One candle goes out. The cake again, near; a bead of dark; a thin thread of bubbles goes up from the wick; the gold on her scales gets one shade darker."""
    E13.bottom(.35)
    E, P_ = cake(1.)
    E.location = (0, 2.3, .02)
    W0 = np.array(P_) + np.array([0, 2.3, .02])
    fl = Flames(W0, 1.35)
    j = int(np.argmin(W0[:, 1] + 10 * (np.arange(100) < 78)))
    F, act = CO.cola(None, 2.6)
    l = K.light("POINT", (0, 2.0, 1.4), 60, (1, .62, .22), .25)
    l2 = K.light("POINT", (0, 3.0, 1.1), 80, (1, .62, .22), .25)
    q = np.random.default_rng(3).random((26, 3))
    SM = W.Dots(26, (.62, .66, .50), .1, "smk")

    def anim(t, lt, u):
        k = np.ones(100)
        k[j] = 1 - seg(u, .32, .44)
        fl.set(t, k)
        l.data.energy, l2.data.energy = 60 - 14 * seg(u, .32, .5), 80 - 22 * seg(u, .32, .5)
        a = (q[:, 0] + .5 * t) % 1
        SM.set(np.column_stack([W0[j, 0] + .03 * np.sin(9 * a + 3 * t) * a, W0[j, 1] + 0 * a, W0[j, 2] + .02 + .5 * a]), .010 * (1 - a) * seg(u, .42, .5))
        F.location, F.rotation_euler = (.25, 3.6, 1.35), (0, 0, .12)
        act(t, .1, .6, .0, (.2, -.7), lt - 1.4)
        cam((lerp(.75, W0[j, 0] + .05, ease(u)), lerp(-.2, .85, ease(u)), lerp(1.35, 1.05, u)), (lerp(0, W0[j, 0], ease(u)), 2.3, lerp(.85, W0[j, 2] + .02, ease(u))), 24, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_today(S, T):
    """Not today. Burghi's claw with the match; the wick takes the light; his face, for once quite serious, gold; behind him she closes her eyes for a moment."""
    E13.bottom(.35)
    E, P_ = cake(1.)
    E.location = (0, 1.75, -.10)
    W0 = np.array(P_) + np.array([0, 1.75, -.10])
    fl = Flames(W0, 1.35)
    j = 78
    b = CO.burghi()
    F, act = CO.cola(None, 2.6)
    st = K.tube("mtc", [(0, 0, 0), (.05, -.03, .16)], .008, O.WOOD(1), K.empty("me", (0, 0, 0)))
    f1 = Flames([(0, 0, 0)], 1.7)
    l = K.light("POINT", (0, 1.4, 1.35), 46, (1, .62, .22), .25)
    l2 = K.light("POINT", (.2, 2.7, 1.2), 60, (1, .62, .22), .25)
    w = W0[j]

    def anim(t, lt, u):
        k = np.ones(100)
        k[j] = seg(u, .40, .52)
        fl.set(t, k)
        l.data.energy = 40 + 16 * k[j]
        q = ease(seg(u, .05, .36)) * (1 - .8 * ease(seg(u, .58, .8)))
        p = Vector((lerp(.62, w[0] + .02, q), lerp(1.55, w[1] - .01, q), lerp(1.15, w[2] + .015, q)))
        st.parent.location = p
        f1.P = np.array([tuple(p)])
        f1.set(t, 1 if u < .82 else 0)
        bu(T, t, lt, b, .15, 2.55, -.05, z=.22, look=(-.05, lerp(-.6, .1, ease(seg(u, .55, .7)))), brow=lerp(-.5, .1, u), wide=0, arms=(1.0, 1.35), blink=lt - 1.1)
        F.location, F.rotation_euler = (.55, 3.6, 1.55), (0, .08, .35)
        act(t, .08, .6, 0, (.4, -.4), lt - .8, brow=lerp(0, .9, seg(u, .7, .8)))
        cam((lerp(.75, .02, ease(u)), lerp(-.55, -.05, u), lerp(1.35, 1.25, u)), (.10, 2.2, lerp(.98, 1.10, u)), 22, roll=lerp(.05, -.03, u))
        return {}
    return anim
