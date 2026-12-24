"""FILM 22, scene 14: a very long night.

Lines: 0 Z look up! The sea leaves... and the mountains rise | 1 B and what is this big star? | 2 Z an asteroid. With it ended the age of the dinosaurs... and our friend sleeps (boom; dust) | 3 B what a sleep! | 4 Z the ice came, and went, then came... us (the shovel) |
5 B stop! Somebody is asleep here! | 6 Z the digging had taken its back half, before anybody saw it | 7 B its half... lost?! | 8 Z a little further from this place, and it would have been lost altogether (the alarm rings) | 9 B good morning, dragon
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
SOURCES = [(6, 6, "The Canadian Encyclopedia"), (8, 8, "National Geographic")]


def shots(T):
    w, e = T.w, T.we
    m0 = (w(0) + e(0)) / 2
    m2 = w(2) + (e(2) - w(2)) * .5
    m4 = w(4) + (e(4) - w(4)) * .55
    return [dict(t0=0, f=live(s_sealeaves)), dict(t0=m0, f=live(s_mountains)), dict(t0=w(1) - .3, f=live(s_star)), dict(t0=w(2) - .3, f=live(s_rock)), dict(t0=m2, f=live(s_age)), dict(t0=e(2) + .1, f=live(s_boom)), dict(t0=w(3) - .3, f=live(s_what)),
            dict(t0=w(4) - .3, f=live(s_ice)), dict(t0=m4, f=live(s_us)), dict(t0=w(5) - .3, f=live(s_stop)), dict(t0=w(6) - .3, f=live(s_half)), dict(t0=w(7) - .3, f=live(s_lost)), dict(t0=w(8) - .3, f=live(s_further)), dict(t0=e(8) + .1, f=live(s_ring)),
            dict(t0=w(9) - .3, f=live(s_morning))]


LAYC = [(.30, .20, .085), (.20, .13, .06), (.40, .28, .12), (.16, .17, .09), (.34, .16, .055), (.46, .36, .19)]


class Slice:
    """A slice through the ground like a layer cake; at the bottom the sleeper in its amber-brown stone, small. up(k): layers 0..n grow on top. Front face at y = 0."""

    def __init__(self, w=4.6, n=6, seed=1, deep=6.):
        self.w, self.n = w, n
        self.X = np.linspace(-w, w, 110)
        self.O = []
        for i in range(n + 1):
            c = LAYC[i % 6]
            m = mat("ly%d" % i, c, .95, bump=1., bscale=9, col2=tuple(.62 * v for v in c), cscale=2.5)
            o = K.mesh("ly", np.zeros((110 * 4, 3)), [(a * 4 + j, a * 4 + 4 + j, a * 4 + 5 + j, a * 4 + 1 + j) for a in range(109) for j in range(3)], m, None, smooth=False)
            self.O.append(o)
        self.d = deep
        self.r = [np.array([K.fbm(x * .5, i * 3.1, seed, 4) for x in self.X]) for i in range(n + 1)]
        E = self.C = K.empty("cv", (.2, -.02, -1.35))
        K.prim("uv_sphere", "cv", mat("cv_m", (.36, .17, .045), .7, bump=1., bscale=10, col2=(.20, .10, .035), cscale=3), E, scale=(1.42, .30, .52), segments=70, ring_count=40)
        self.N = Y.Nodo((.05, -.28, -.30), -PI / 2, .44, kind="stone", par=E)
        self.N.set(0, lid=1.)

    def set(self, k, bump=0., top=None):
        """k layers on top of the first; bump = mountains."""
        base = -2.6 * np.ones(110)
        z0 = base
        for i, o in enumerate(self.O):
            th = 2.0 if i == 0 else .34 * ease(seg(k, i - 1, i))
            z1 = z0 + th * (1 + .25 * self.r[i]) + (bump * np.maximum(0, .4 + 1.3 * self.r[0]) * np.exp(-((self.X + 2.0) / 1.5) ** 2) if i == self.n else 0)
            z1 = z1 + (.06 * self.r[i] if th > .01 else 0)
            V_ = np.empty((440, 3))
            V_[0::4] = np.column_stack([self.X, 0 * z0, z0])
            V_[1::4] = np.column_stack([self.X, 0 * z0, z1])
            V_[2::4] = np.column_stack([self.X, 0 * z0 + self.d, z1])
            V_[3::4] = np.column_stack([self.X, 0 * z0 + self.d, z0])
            o.data.vertices.foreach_set("co", V_.astype(np.float32).ravel())
            o.data.update()
            z0 = z1
        self.z = z0
        return z0

    def h(self, x):
        return float(np.interp(x, self.X, self.z))


def two(T, t, lt, z, b, zp, bp, zr=.4, br=-.3, yaw=.2, pit=.0, look=(-.2, .2), blk=1.4, arms=(1.0, 1.3), za=None, brow=.7, wide=.4, mood=.7):
    g = math.sin(lt * 2.2)
    if z is not None:
        z.location, z.rotation_euler = zp, (0, 0, zr)
        a = za or ((.42, -.36, 1.24 + .03 * g, -.6, .1), (-.26, -.28, 1.05, .3, .3))
        zi(T, t, z, a[0], a[1], 1, yaw=yaw, pitch=pit, brows=mood, blink=lt - blk)
    if b is not None:
        bu(T, t, lt, b, bp[0], bp[1], br, z=bp[2], look=look, wide=wide, brow=brow, tilt=.04 * g, arms=arms, blink=lt - blk * .7)


def s_sealeaves(S, T):
    """Look up! The sea leaves. Above the slice of ground stands the sea like jelly; it sinks, runs off to the right, fish hop after it with suitcases of shells; the two stand on the shore like on a stage."""
    A.air("honey", 1.0)
    SL = Slice(seed=2)
    n = 110
    wm = K.pbr("sw_m", (.03, .32, .26), .03, coat=1., alpha=.38)
    WA = K.mesh("sw", np.zeros((n * 4, 3)), [(a * 4 + j, a * 4 + 4 + j, a * 4 + 5 + j, a * 4 + 1 + j) for a in range(n - 1) for j in range(3)], wm, None, smooth=False)
    q = random.Random(4)
    fm = [mat("fs%d" % i, c_, .3, coat=.6) for i, c_ in enumerate(((.60, .30, .04), (.42, .44, .22), (.10, .30, .20)))]
    FS = []
    for i in range(12):
        e = K.empty("fi", (0, 0, 0))
        K.prim("uv_sphere", "fi", fm[i % 3], e, scale=(.10, .03, .055), segments=20, ring_count=12)
        K.prim("cone", "fi", fm[i % 3], e, loc=(-.12, 0, 0), rot=(0, PI / 2, 0), scale=(1, .25, 1), radius1=.055, radius2=.01, depth=.08, vertices=10)
        K.prim("uv_sphere", "fi", Y.INK(), e, loc=(.065, -.024, .012), radius=.011, segments=10, ring_count=8)
        FS.append((e, q.uniform(-3.8, 3.8), q.uniform(.2, .8), q.uniform(.4, 2.4), q.uniform(0, 6)))
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi(False, False)
    A.key(1.2, (0, -.4, 1))

    def anim(t, lt, u):
        zt = SL.set(lerp(1.0, 2.2, u))
        k = ease(seg(u, .12, .95))
        X = SL.X
        lvl = zt.mean() + 1.05 * (1 - k) + .06 * np.sin(X * 2.4 - lt * 2.6) * (1 - .5 * k)
        lvl = np.maximum(zt + .002, lvl - 1.5 * k * seg_np(X, 4.5 - 0, -4.6))
        V_ = np.empty((n * 4, 3))
        for j, (yy, zz) in enumerate(((.02, zt), (.02, lvl), (5.8, lvl), (5.8, zt))):
            V_[j::4] = np.column_stack([X, 0 * X + yy, zz])
        WA.data.vertices.foreach_set("co", V_.astype(np.float32).ravel())
        WA.data.update()
        for e, x0, f, y, p in FS:
            x = x0 + 5.5 * k ** 1.5
            zz = float(np.interp(x, X, zt)) + max(.10, f * (1 - k)) + .22 * k * abs(math.sin(lt * 7 + p))
            e.location, e.rotation_euler = (x, y, zz), (0, .4 * k * math.sin(lt * 7 + p), 0)
        two(T, t, lt, z, b, (-1.35, -.75, SL.h(0) - 1.18), (-.55, -.85, SL.h(0) - 1.10), look=(.5, .3), arms=(1.0, 2.2))
        cam((lerp(-1.4, .2, ease(u)), lerp(-3.6, -4.0, u), lerp(1.4, .7, u)), (lerp(-.4, .1, u), 0, lerp(.1, -.25, u)), 23, roll=lerp(-.04, .04, u))
        return {}
    return anim


def seg_np(x, a, b):
    return np.clip((x - a) / (b - a), 0, 1)


def s_mountains(S, T):
    """And the mountains rise: the ground at the left crumples up like a tablecloth, snow comes on its tips, goats jump up on it; Burghi stands exactly there and is lifted."""
    A.air("honey", 1.0)
    SL = Slice(w=8., seed=3)
    b = Y.burghi(False, False)
    CP = K.mesh("sn", np.zeros((220, 3)), [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(109)], mat("sn_m", (.84, .82, .68), .8), None)
    A.key(1.2, (0, -.4, 1))
    GT = []
    for i in range(3):
        e = K.empty("go", (0, 0, 0))
        m = mat("go_m", (.66, .54, .34), .9)
        K.prim("uv_sphere", "go", m, e, loc=(0, 0, .16), scale=(.11, .055, .07), segments=20, ring_count=14)
        K.prim("uv_sphere", "go", m, e, loc=(.12, 0, .25), scale=(.045, .032, .04), segments=16, ring_count=10)
        for q in (-1, 1):
            K.tube("go", [(.11, q * .015, .28), (.09, q * .025, .35), (.05, q * .03, .36)], .010, Y.HORN(), e, [1.1, .8, .2])
            for x in (-.07, .07):
                K.tube("go", [(x, q * .03, .12), (x, q * .03, 0)], .013, m, e)
        GT.append(e)

    def anim(t, lt, u):
        B_ = 2.3 * ease(seg(u, .05, .9))
        zt = SL.set(2.4 + .5 * u, B_)
        X = SL.X
        sn = np.where(zt > zt.min() + 1.55, .05, -.05)
        V_ = np.empty((220, 3))
        V_[0::2], V_[1::2] = np.column_stack([X, np.where(sn > 0, -.02, .25), zt + sn - .16]), np.column_stack([X, 0 * X + .9, zt + sn + .02])
        CP.data.vertices.foreach_set("co", V_.astype(np.float32).ravel())
        CP.data.update()
        i = int(np.argmax(zt * (X < 0)))
        s = math.sin(lt * 5)
        bu(T, t, lt, b, X[i], .30, .1, z=zt[i] + .02, look=(.3 * s, lerp(.1, -.5, u)), wide=1, brow=1, tilt=.12 * s, arms=(2.3 + .2 * s, 2.3 - .2 * s), blink=9)
        for j, e in enumerate(GT):
            f = seg(u, .15 + .1 * j, .85 + .05 * j)
            x = lerp(1.6 + .5 * j, X[i] + .65 + .5 * j, f)
            e.location = (x, .12, SL.h(x) + .22 * abs(math.sin(f * 14 + j)) * (f < 1))
            e.rotation_euler.z = PI
        cam((lerp(1.6, -.4, ease(u)), lerp(-5.4, -6.4, u), lerp(-.1, 1.9, u)), (lerp(-.2, -.8, u), 0, lerp(.0, 1.25, u)), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def night(k=1.):
    """A sky full of stars, green-black."""
    K.world((.010, .030, .030), 1.)
    q = np.random.default_rng(4)
    n = 700
    a, th = q.uniform(-1.6, 1.6, n), q.uniform(-.05, 1.3, n)
    R0 = 60
    D_ = W.Dots(n, (1, .88, .60), 2.2, "sr")
    D_.set(np.column_stack([R0 * np.sin(a) * np.cos(th), R0 * np.cos(a) * np.cos(th), R0 * np.sin(th)]), .05 + .10 * q.random(n) ** 3)
    A.ground((90, 70), 14, .18, 7, mat("ni_g", (.035, .060, .034), .95, bump=.8, bscale=5, col2=(.060, .050, .028), cscale=.6), 150)


def s_star(S, T):
    """And what is this big star? Night; the two on their backs on a hill; between the stars one that grows and has a tail; Burghi measures it with thumb and claw."""
    night()
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi(False, False)
    ST = K.prim("uv_sphere", "as", K.pbr("as_e", (1, .74, .30), .3, emit=(1, .62, .18), es=9.), None, segments=40, ring_count=26)
    n = 500
    D_ = W.Dots(n, (1, .52, .12), 3., "tl")
    r_ = np.random.default_rng(3).random((n, 3))
    F = Y.Ferns([(x, y, 0, s, "f") for x, y, s in ((-2.2, .8, .8), (2.1, .5, .8), (1.7, 2.2, 1.), (-1.6, 2.4, 1.), (3., 3, 1.), (-3.2, 3, 1.1), (0.2, 3.4, 1.))] + [(-4.4, 5, 0, 1., "t"), (4.8, 6, 0, 1.1, "t")], 3)
    A.key(.8, (0, .2, 1.1))

    def anim(t, lt, u):
        F.set(t)
        s = lerp(.10, .42, u ** 1.5)
        p = Vector((lerp(2.2, 1.3, u), 14, lerp(6.6, 5.4, u)))
        ST.location, ST.scale = p, (s,) * 3
        f = r_[:, 0]
        D_.set(np.column_stack([p.x + 3.6 * f * (.5 + u) + (r_[:, 1] - .5) * (.3 + f) * s * 3, p.y + 0 * f, p.z + 2.2 * f * (.5 + u) + (r_[:, 2] - .5) * (.3 + f) * s * 3]), .035 * (1 - f) * (.5 + u) + 1e-4)
        g = math.sin(lt * 2)
        two(T, t, lt, z, b, (-.55, .75, 0), (.42, .60, 0), zr=PI - .30, br=PI + .35, yaw=.1, pit=-.40, look=(.2, .7), za=((.26, -.26, 1.05, 0, .3), (-.26, -.26, 1.05, 0, .3)), arms=(2.5 + .05 * g, .9))
        cam((lerp(-1.1, .15, ease(u)), lerp(-2.5, -2.1, u), lerp(.65, .85, u)), (lerp(.15, .30, u), 3, lerp(1.9, 2.05, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def rockball():
    E = K.empty("ab", (0, 0, 0))
    m = mat("ab_m", (.085, .060, .040), .95, bump=1.6, bscale=3, col2=(.16, .11, .065), cscale=1.4)
    o = K.prim("uv_sphere", "ab", m, E, segments=200, ring_count=120)
    q = random.Random(6)
    CR = [(Vector((q.gauss(0, 1), q.gauss(0, 1), q.gauss(0, 1))).normalized(), q.uniform(.08, .32)) for _ in range(38)]
    for v in o.data.vertices:
        d = v.co.normalized()
        k = 1 + .16 * K.fbm(d.x * 1.6, d.y * 1.6, d.z * 1.6, 5)
        for c, r in CR:
            a = math.acos(max(-1, min(1, d.dot(c)))) / r
            if a < 1.4:
                k += -.09 * r * 3 * (1 - seg(a, .3, 1.)) + .05 * r * 3 * math.exp(-((a - 1.08) / .16) ** 2)
        v.co = d * k
    return E


def s_rock(S, T):
    """An asteroid. Near: a mountain of rock turns through the stars, craters, its front glows; the small blue-green ball of the earth ahead; it passes over us like a train."""
    K.world((.010, .022, .022), 1.)
    q = np.random.default_rng(4)
    n = 800
    P = q.normal(0, 1, (n, 3))
    P = P / np.linalg.norm(P, axis=1)[:, None] * 80
    D_ = W.Dots(n, (1, .88, .60), 2.2, "sr")
    D_.set(P, .06 + .14 * q.random(n) ** 3)
    AB = rockball()
    ER = K.prim("uv_sphere", "er", K.pbr("er_m", (.03, .22, .18), .35, coat=.4, col2=(.14, .22, .06), cscale=1.6, bump=.2, bscale=4), None, segments=90, ring_count=60)
    CL = K.prim("uv_sphere", "er", K.pbr("er_c", (.80, .80, .62), .9, alpha=.35, col2=(.10, .30, .24), cscale=2.2), None, segments=90, ring_count=60)
    n2 = 700
    T_ = W.Dots(n2, (1, .50, .10), 3.5, "tl")
    r_ = q.random((n2, 4))
    K.light("SUN", (0, 0, 5), 3.2, (1, .84, .56), .05, None).rotation_euler = (1.0, -.7, .2)
    L1 = K.light("POINT", (0, 0, 0), 0, (1, .44, .08), .8)

    def anim(t, lt, u):
        ER.location, ER.scale = (lerp(3.4, 2.6, u), 30, lerp(1.0, 2.2, u)), (4.0 + 1.0 * u,) * 3
        CL.location, CL.scale = ER.location, (4.05 + 1.0 * u,) * 3
        ER.rotation_euler.z = .2 * lt
        CL.rotation_euler.z = .26 * lt
        p = Vector((lerp(-2.4, 1.3, ease(u)), lerp(-1.5, 15, ease(u)), lerp(2.6, 1.6, u)))
        AB.location, AB.scale = p, (1.7,) * 3
        AB.rotation_euler = (.35 * lt, .5 * lt, .2 * lt)
        d = (ER.location - p).normalized()
        L1.location, L1.data.energy = p + d * 2.6, 900
        f = r_[:, 0]
        a = 6.28 * r_[:, 1]
        c = np.array(p) + np.array(d) * 1.5
        rr = (.4 + 1.6 * f ** .6) * (.85 + .25 * r_[:, 2])
        T_.set(c - np.array(d) * (5.5 * f)[:, None] + np.column_stack([rr * np.cos(a), 0 * a, rr * np.sin(a)]), .05 * (1 - f) + .01)
        cam((lerp(.6, -.2, u), -3.2, lerp(-.2, .3, u)), (lerp(-.6, 1.6, ease(u)), 10, lerp(2.0, 1.8, u)), 21, roll=lerp(-.15, .10, u))
        return {}
    return anim


def s_age(S, T):
    """With it ended the age of the dinosaurs... and our friend sleeps. A row of silhouettes on a ridge before the orange sky: long neck, horns, hunter; they look up; under them, deep in the slice, a small copper heart of rock."""
    A.air("eve", 1.1)
    SL = Slice(seed=5)
    H = Y.Hunter((2.2, 1.1, 0), PI / 2 + .1, .30)
    N = Y.Nodo((-2.2, .8, 0), PI / 2, .34)
    LN = K.empty("ln", (.1, 1.4, 0))
    sk = mat("ln_s", (.10, .085, .045), .8, bump=.6, bscale=14)
    NK = K.tube("ln", [(0, 0, 0)] * 12, .30, sk, LN, [.12, .30, .50, .85, 1., 1., .9, .6, .38, .22, .12, .04])
    for x in (-.42, .30):
        for q in (-1, 1):
            K.tube("ln", [(x, q * .17, .85), (x, q * .19, .4), (x, q * .19, 0)], .095, sk, LN, taper=(1.3, .9, 1.))
    HD = K.prim("uv_sphere", "ln", sk, LN, scale=(.12, .06, .055), segments=24, ring_count=16)
    ST = K.prim("uv_sphere", "as", K.pbr("as_e", (1, .74, .30), .3, emit=(1, .62, .18), es=9.), None, segments=40, ring_count=26)
    n = 500
    D_ = W.Dots(n, (1, .52, .12), 3., "tl")
    r_ = np.random.default_rng(3).random((n, 3))
    F = Y.Ferns([(x, 1.8 + .4 * math.sin(i * 2.), 0, .34, "t") for i, x in enumerate((-3.4, -1.1, 1.2, 3.5))], 4)
    LL = K.light("POINT", (.2, -.9, -1.2), 26, (1, .60, .20), .3)

    def anim(t, lt, u):
        zt = SL.set(3.1)
        up = ease(seg(u, .05, .4))
        for e, x in ((H.E, 2.2), (N.E, -2.2), (LN, .1)):
            e.location.z = SL.h(x) - .02
        for C_, ph, x, y in F.P:
            C_.parent.location.z = SL.h(x)
        F.set(t)
        H.set(t, look=(0, -.35 * up), jaw=.2 * up)
        N.set(t, look=(0, -.35 * up), lid=.1)
        w_ = .05 * math.sin(lt * 1.2)
        P = [(-1.32 - .1 * up, 0, 2.15 + .15 * up), (-1.20, 0, 1.95 + .1 * up), (-1.02, w_, 1.6), (-.62, 0, 1.12), (-.25, 0, 1.02), (.15, 0, 1.02), (.45, 0, .98), (.80, 0, .85), (1.2, .05, .68), (1.6, .1, .50), (2.0, .1, .42), (2.4, w_, .40)]
        P[0], P[1] = (-1.28, 0, 2.08), (-1.18, 0, 1.92)
        A.pts(NK, P)
        HD.location, HD.rotation_euler = (-1.36, 0, 2.12), (0, .5 * up, 0)
        s = lerp(.16, .55, u ** 1.5)
        p = Vector((lerp(3.8, 1.6, u), 16, lerp(8.2, 4.8, u)))
        ST.location, ST.scale = p, (s,) * 3
        f = r_[:, 0]
        D_.set(np.column_stack([p.x + 4.4 * f + (r_[:, 1] - .5) * (.3 + f) * s * 3, p.y + 0 * f, p.z + 5.6 * f + (r_[:, 2] - .5) * (.3 + f) * s * 3]), .05 * (1 - f) + .004)
        LL.data.energy = lerp(8, 34, seg(u, .4, .8)) * (1 + .15 * math.sin(lt * 2))
        cam((lerp(.9, -.2, ease(u)), lerp(-4.4, -4.9, u), lerp(1.6, .3, u)), (lerp(.2, .1, u), 0, lerp(.85, .0, u)), 21, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_boom(S, T):
    """Boom. A light behind the edge of the world; a ring runs over the sky; a second later the wave: ferns lie flat, dust like a curtain covers the picture; only the small copper spot stays."""
    night()
    RG = K.prim("torus", "rg", K.pbr("rg_m", (1, .70, .26), .3, emit=(1, .56, .14), es=3.), None, rot=(PI / 2, 0, 0), major_radius=1, minor_radius=.018, major_segments=120)
    GL = K.prim("uv_sphere", "gl", K.pbr("bl_m", (1, .92, .66), .3, emit=(1, .84, .50), es=5.), None, segments=60, ring_count=36)
    L1 = K.light("POINT", (0, 26, 5), 0, (1, .66, .24), 2.)
    q = random.Random(4)
    F = Y.Ferns([(q.uniform(-5, 5), q.uniform(.4, 9), 0, q.uniform(.5, 1.), "f") for _ in range(56)] + [(q.uniform(-7, 7), q.uniform(5, 12), 0, q.uniform(.8, 1.2), "t") for _ in range(9)], 3)
    n = 5200
    r_ = np.random.default_rng(3).random((n, 5))
    D_ = W.Dots(n, (.34, .22, .10), .15, "du")

    def anim(t, lt, u):
        s = lt
        a = math.exp(-1.3 * s)
        k = 1 - math.exp(-6 * s)
        GL.location, GL.scale = (0, 34, -1.5), (9 * k * (.4 + .6 * a), 4, 7 * k * (.4 + .6 * a))
        RG.location, RG.scale = (0, 33, 0), (2 + 26 * s, 2 + 26 * s, 6)
        L1.data.energy = 90000 * a
        w_ = seg(s, .55, 1.0)
        F.set(t, 1 + 20 * w_ * math.exp(-1.2 * max(0, s - .55)))
        front = lerp(30, -4, seg(s, .35, 1.05))
        y = front + 14 * r_[:, 0]
        x = -8 + 16 * r_[:, 1]
        D_.set(np.column_stack([x + .4 * np.sin(5 * s + 9 * r_[:, 3]), y, 5.5 * r_[:, 2] ** 1.5 * (.6 + .4 * np.sin(x))]), (.015 + .085 * r_[:, 4]) * (s > .3))
        q_ = .10 * w_ * math.exp(-2 * max(0, s - .6))
        cam((q_ * math.sin(lt * 57), -2.6 + .4 * u, 1.1 + q_ * math.cos(lt * 49)), (0, 8, 2.1), 20, roll=q_ * .6 * math.sin(lt * 40) + lerp(-.03, .05, u))
        return {}
    return anim


def s_what(S, T):
    """What a sleep! In grey-gold dust: Burghi and Ziad, covered with dust like two statues, only eyes; from below a soft snore lifts a small sand hill, up and down."""
    A.air("burnt", .8)
    A.ground((60, 50), 14, .12, 3, mat("wh_g", (.30, .24, .145), .95, bump=.8, bscale=6, col2=(.20, .155, .09), cscale=1))
    n, m = 60, 20
    HL = K.mesh("hl", np.zeros((n * m, 3)), [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], mat("wh_g", (.30, .24, .145), .95, bump=.8, bscale=6, col2=(.20, .155, .09), cscale=1), None)
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi(False, False)
    q = random.Random(3)
    dm = mat("wh_d", (.40, .32, .19), 1., bump=1., bscale=30)
    HP = K.prim("uv_sphere", "hp", dm, None, scale=(.24, .22, .07), segments=40, ring_count=24)
    BB = Y.dust(700, (0, .8, 1.), (3, 2, 1.4), 5, (.62, .50, .30))
    A.key(1.2, (0, .2, 1.1))

    def anim(t, lt, u):
        BB(1.2 + .1 * lt, .6)
        br = .5 + .5 * math.sin(lt * 3.2)
        V_ = []
        for j in range(m):
            f = j / (m - 1)
            for i in range(n):
                a = 2 * PI * i / n
                V_.append((.02 + .55 * f * math.cos(a), -.42 + .32 * f * math.sin(a), (.05 + .20 * br) * math.exp(-(f / .5) ** 2) - .01))
        HL.data.vertices.foreach_set("co", np.array(V_, np.float32).ravel())
        HL.data.update()
        g = math.sin(lt * 2)
        two(T, t, lt, z, b, (-.55, .45, 0), (.42, .35, 0), zr=.3, br=-.25, yaw=.15, pit=.28, look=(-.3, -.6), za=((.26, -.26, 1.05, 0, .3), (-.26, -.26, 1.05, 0, .3)), arms=(.8, .8), wide=.6)
        bpy.context.view_layer.update()
        HP.matrix_world = bpy.data.objects["b_head"].matrix_world @ Matrix.Translation((.05, 0, .275)) @ Matrix.Diagonal((.24, .22, .07, 1))
        cam((lerp(.75, -.35, ease(u)), lerp(-2.9, -2.6, u), lerp(1.75, 1.45, u)), (-.03, .1, lerp(.70, .74, u)), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_ice(S, T):
    """The ice came, and went: a wall of blue-green ice pushes in from the right, Burghi skates on it with a mammoth; then it melts to the right again and leaves boulders."""
    A.air("snowd", 1.0)
    SL = Slice(seed=6)
    n, m = 60, 26
    ic = K.pbr("ic_m", (.22, .56, .44), .10, coat=1., bump=.6, bscale=5, col2=(.46, .72, .56), cscale=1.4, alpha=.86, sss=.4)
    IC = K.mesh("ic", np.zeros((n * m, 3)), [(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(n - 1) for j in range(m - 1)], ic, None)
    U_, V0 = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m), indexing="ij")
    nz = np.array([[K.fbm(a * 9, b_ * 4, 3, 4) for b_ in np.linspace(0, 1, m)] for a in np.linspace(0, 1, n)])
    MM = K.empty("mm", (0, 0, 0))
    fu = mat("mm_f", (.24, .10, .035), 1., bump=2.2, bscale=26, col2=(.13, .055, .02), cscale=9)
    K.prim("uv_sphere", "mm", fu, MM, loc=(0, 0, .62), scale=(.44, .27, .34), segments=44, ring_count=30)
    K.prim("uv_sphere", "mm", fu, MM, loc=(-.45, 0, .84), scale=(.22, .20, .26), segments=36, ring_count=24)
    for q in (-1, 1):
        for x in (-.24, .24):
            K.tube("mm", [(x, q * .14, .5), (x, q * .14, 0)], .085, fu, MM)
        K.tube("mm", [(-.58, q * .10, .72), (-.78, q * .16, .52), (-.98, q * .15, .58), (-1.02, q * .08, .76)], .030, Y.CREAM(), MM, [1.2, 1, .7, .15])
        K.prim("uv_sphere", "mm", Y.INK(), MM, loc=(-.625, q * .115, .90), radius=.020, segments=12, ring_count=8)
        K.prim("uv_sphere", "mm", fu, MM, loc=(-.38, q * .21, .84), scale=(.06, .03, .10), segments=16, ring_count=10)
    TK = K.tube("mm", [(0, 0, 0)] * 6, .065, fu, MM, [1.3, 1.1, .9, .75, .6, .45])
    BO = [Y.stone((-1.4 + .75 * i, .5 + .3 * math.sin(i * 2.), 0), .16 + .06 * (i % 3), i) for i in range(6)]
    b = Y.burghi(False, False)
    A.key(1.2, (0, -.3, 1))

    def anim(t, lt, u):
        zt = SL.set(4.3)
        g0 = float(zt.mean())
        k = ease(seg(u, .02, .42)) * (1 - ease(seg(u, .60, .98)))
        x0 = lerp(4.6, -2.6, k)
        H0 = .75 * (.35 + .65 * k)
        X = x0 + (4.7 - x0) * U_ if x0 < 4.69 else 4.6 + .1 * U_
        fr = np.minimum(1, (U_ * (4.7 - x0)) / .6) ** .5
        top = g0 + H0 * fr * (1 + .18 * nz)
        f = np.clip(V0 / .35, 0, 1)
        Z = np.where(V0 < .35, lerp(g0 - .05, 1, 0) * (1 - f) + top * f, top)
        Y0 = np.where(V0 < .35, -.03 - .04 * nz, (V0 - .35) / .65 * 5.5)
        IC.data.vertices.foreach_set("co", np.stack([X, Y0, Z], -1).astype(np.float32).ravel())
        IC.data.update()
        for i, o in enumerate(BO):
            o.location.z = SL.h(o.location.x) + .06
            o.hide_render = not (u > .5 and x0 > o.location.x - .1)
        xb = max(x0 + 1.0, -1.5) + .4 * math.sin(lt * 1.6)
        zt_ = g0 + H0 if x0 < xb else g0
        s = math.sin(lt * 3.2)
        bu(T, t, lt, b, min(xb, 3.6), .55, -.4 + .5 * s, z=zt_, look=(-.2, .1), wide=.7, brow=.8, tilt=.22 * s, arms=(2.0 + .4 * s, 2.0 - .4 * s), blink=lt - .8)
        MM.location = (min(xb + 1.35, 4.2), .8, zt_ - .02)
        MM.rotation_euler = (0, .06 * s, .1 * s)
        A.pts(TK, [(-.62, 0, .78), (-.76, 0, .56), (-.82, .02 * s, .36), (-.88, .04 * s, .24), (-.98, .05 * s, .22), (-1.04, .05 * s, .32 + .05 * s)])
        cam((lerp(-1.2, .9, ease(u)), lerp(-4.9, -5.2, u), lerp(1.9, 1.6, u)), (lerp(-.3, .3, u), 0, lerp(.98, .96, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_us(S, T):
    """Then came... us. In the slice from above: a steel bucket with teeth bites in, layer after layer goes; it comes nearer and nearer to the copper heart; lamps, noise."""
    A.air("dusk", .8)
    K.world((.018, .022, .018), 1)
    SL = Slice(seed=7)
    SH = Y.Shovel((1.2, 1.0, 0), 0, .1, lamps=0)
    SH.E.location.z = -90
    BK = K.empty("bk", (0, 0, 0))
    st = K.pbr("bk_s", (.16, .15, .12), .35, .8, bump=.5, bscale=14)
    a = np.linspace(-.5, 2.3, 16)
    v = [(q * .75 * 0 + .62 * math.sin(f) - .2, q * .60 + .3, -.62 * math.cos(f)) for q in (-1, 1) for f in a]
    K.mesh("bk", v, [(i, i + 1, 17 + i, 16 + i) for i in range(15)], st, BK).modifiers.new("s", "SOLIDIFY").thickness = .06
    for q in (-1, 1):
        K.mesh("bk", [(.62 * math.sin(f) - .2, q * .60 + .3, -.62 * math.cos(f)) for f in a], [tuple(range(16))], st, BK, smooth=False)
    for i in range(7):
        K.prim("cone", "bk", Y.STEEL(), BK, loc=(.62 * math.sin(-.62) - .24, -.28 + .19 * i, -.62 * math.cos(-.62) + .02), rot=(0, -PI / 2 - .5, 0), radius1=.07, radius2=.012, depth=.26, vertices=8)
    ye = mat("d_yel", (.62, .30, .018), .45, coat=.35, bump=.25, bscale=10, col2=(.40, .17, .016), cscale=3)
    K.prim("cube", "bk", ye, BK, loc=(.55, .3, 1.2), rot=(0, .35, 0), scale=(.16, .16, 1.4), size=2, bevel=.04)
    S0 = [o.data.vertices for o in SL.O]
    z0 = SL.set(5.6).copy()
    PIT = K.mesh("pt", np.zeros((220, 3)), [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(109)], mat("pt_m", (.040, .034, .024), .95), None)
    BR = [Y.Burst((.0, .1, .2), 26, 5 + i, (1., 2.), (.03, .12), way=(1, -.4, 1), floor=-2.4) for i in range(3)]
    L1 = K.light("SPOT", (2.6, -2.6, 3.2), 900, (1, .78, .44), .15, (0, 0, -.4))
    L1.data.spot_size = .9
    LL = K.light("POINT", (.2, -.9, -1.2), 30, (1, .60, .20), .3)

    def anim(t, lt, u):
        zt = SL.set(5.6)
        X = SL.X
        d = np.zeros(110)
        for i in range(3):
            k = ease(seg(u, .12 + .27 * i, .26 + .27 * i))
            d = np.maximum(d, k * (.62 + .50 * i) * np.clip(1.25 - np.abs((X - .35 + .1 * i) / (1.35 - .15 * i)) ** 2, 0, 1))
        V_ = np.empty((220, 3))
        V_[0::2], V_[1::2] = np.column_stack([X, 0 * X - .012, zt + .03]), np.column_stack([X, 0 * X - .012, zt + .03 - d])
        PIT.data.vertices.foreach_set("co", V_.astype(np.float32).ravel())
        PIT.data.update()
        i = min(2, int(max(0, u - .02) / .27))
        c = seg(u, .02 + .27 * i, .27 + .27 * i)
        dp = .55 + .50 * i
        zz = zt.mean() + lerp(1.0, .55 - dp, ease(seg(c, 0, .45))) + 1.6 * ease(seg(c, .62, 1))
        BK.location = (lerp(1.4, -.3, ease(seg(c, .2, .8))) + .3, -.55, zz)
        BK.rotation_euler = (0, lerp(-.5, .9, ease(seg(c, .3, .8))), 0)
        for j, B_ in enumerate(BR):
            B_.set(lt - (.14 + .27 * j) * lt / max(u, .01))
        LL.data.energy = lerp(12, 46, u)
        q_ = .02 * math.sin(lt * 45) * seg(c, .3, .4) * (1 - seg(c, .7, .8))
        cam((lerp(-1.5, .5, ease(u)), lerp(-4.4, -3.7, u), lerp(1.3, .2, u) + q_), (lerp(.2, .15, u), 0, lerp(.10, -.60, u) + q_), 23, roll=lerp(.05, -.05, u) + q_)
        return {}
    return anim


def pitnight(k=1.):
    A.air("dusk", .20 * k)
    K.world((.018, .024, .020), 1)
    n, m = 170, 80
    v = []
    for i in range(n):
        x = -17 + 34 * i / (n - 1)
        for j in range(m):
            z = 9.5 * j / (m - 1)
            s = math.floor(z / 2.4)
            y = 4.6 + 1.5 * s + .5 * seg(z / 2.4 % 1, .8, 1) * 2
            v.append((x, y + .55 * K.fbm(x * .55, z * .7, 3, 5) + .12 * K.fbm(x * 3, z * 3, 5, 3), z - .1))
    K.mesh("pw", v, [(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(n - 1) for j in range(m - 1)], Y.ROCK(), None)
    A.ground((40, 30), 4, .12, 4, Y.ROCK())
    K.light("AREA", (7, -5, 8), 700 * k, (.35, 1, .74), 3., (0, 2, 1)).visible_glossy = False


def s_stop(S, T):
    """Stop! Somebody is asleep here! Burghi stands before the giant bucket with a round red-brown traffic sign, on it a sleeping eye; the bucket stops a hand's width before his nose; its lamps blink."""
    pitnight(1.2)
    SH = Y.Shovel((1.2, 2.2, 0), .55, .72, lamps=120)
    b = Y.burghi(False, False)
    SG = K.empty("sg", (0, 0, 0))
    K.prim("cylinder", "sg", mat("sg_r", (.52, .11, .015), .4, coat=.6), SG, loc=(0, 0, .40), rot=(PI / 2, 0, 0), radius=.24, depth=.025, vertices=60, bevel=.005)
    K.prim("cylinder", "sg", Y.CREAM(), SG, loc=(0, -.014, .40), rot=(PI / 2, 0, 0), radius=.19, depth=.008, vertices=60)
    K.tube("sg", [(.12 * math.cos(a), -.022, .42 + .07 * math.sin(a)) for a in np.linspace(PI, 2 * PI, 20)], .012, Y.INK(), SG)
    for i in range(5):
        a = PI + PI * (i + .5) / 5
        K.tube("sg", [(.12 * math.cos(a), -.022, .42 + .07 * math.sin(a)), (.16 * math.cos(a), -.022, .42 + .125 * math.sin(a))], .008, Y.INK(), SG)
    K.tube("sg", [(0, 0, -.35), (0, 0, .18)], .016, Y.STEEL(), SG)
    A.key(1.2, (-.3, .1, 1.1))

    def anim(t, lt, u):
        k = 1 - (1 - seg(u, 0, .28)) ** 3
        SH.dig(lerp(.30, .86, k), .05 * math.exp(-8 * max(0, u - .28)) * (u > .28), t)
        s = math.sin(lt * 5)
        bu(T, t, lt, b, -.55, .15, lerp(.4, .05, seg(u, .4, .6)), look=(lerp(.6, .1, seg(u, .4, .6)), .1), wide=.6, brow=-.9, tilt=.03 * s, arms=(2.35 + .03 * s, 1.75), blink=lt - 1.2)
        bpy.context.view_layer.update()
        SG.location, SG.rotation_euler = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((0, -.03, .02)), (0, .05 * s, .1)
        cam((lerp(-1.8, -.5, ease(u)), lerp(-2.5, -2.2, u), lerp(.7, 1.0, u)), (lerp(-.1, -.25, u), .6, lerp(1.25, 1.20, u)), 22, roll=lerp(.09, -.04, u))
        return {}
    return anim


def s_half(S, T):
    """The digging had taken its back half before anybody saw it. The sleeper on the ground of the pit; where the hip should be the stone stops, broken; dotted in golden points the missing back, legs and tail appear and fade."""
    pitnight(1.1)
    N = Y.Nodo((-.55, 2.1, 0), -PI / 2, 1., kind="stone", front=True)
    N.set(0, lid=1.)
    F_ = Y.Nodo((0, 0, -50), 0, 1., kind="stone")
    F_.set(0, lid=1.)
    P = []
    for o in F_.B.children:
        if o.type == "MESH" and o.name.startswith(("n22_body", "n22_armour")):
            c = np.empty(len(o.data.vertices) * 3, np.float32)
            o.data.vertices.foreach_get("co", c)
            P.append(c.reshape(-1, 3))
    for e, ph, q, z_ in F_.LG:
        if e.location.y > 0:
            for o in e.children:
                c = np.empty(len(o.data.vertices) * 3, np.float32)
                o.data.vertices.foreach_get("co", c)
                P.append(c.reshape(-1, 3) + np.array(e.location))
    P = np.concatenate(P)
    P = P[P[:, 1] > 1.05]
    r_ = np.random.default_rng(3)
    P = P[r_.choice(len(P), min(2600, len(P)), replace=False)]
    X = np.column_stack([-.55 + P[:, 1], 2.1 - P[:, 0], P[:, 2]])
    D_ = W.Dots(len(X), (1, .56, .12), 2.2, "gp")
    ph = r_.random(len(X))
    z = Y.ziad((0, 0, 0), 0)
    A.key(1.1, (-.2, .9, 1.))
    K.light("SPOT", (-2.6, -1.4, 3.6), 420, (1, .78, .46), .2, (-.6, 2.1, .6)).data.spot_size = .8

    def anim(t, lt, u):
        k = seg(u, .30, .55) * (1 - seg(u, .82, 1.))
        w_ = seg(u, .82, 1.) ** 2
        on = np.clip((seg(u, .22, .58) * 1.4 - (X[:, 0] - X[:, 0].min()) / 2.8) / .3, 0, 1)
        D_.set(X + np.column_stack([.5 * w_ * ph, 0 * ph, 1.2 * w_ * ph + .01 * np.sin(lt * 4 + 20 * ph)]), .0085 * on * (1 - w_) * (.6 + .6 * ph) + 1e-5)
        g = math.sin(lt * 2)
        q = ease(seg(u, .2, .4))
        z.location, z.rotation_euler = (lerp(-1.5, -1.0, q), .85, 0), (0, 0, .75)
        zi(T, t, z, (lerp(.26, .50, q), lerp(-.26, -.40, q), lerp(1.05, 1.12 + .02 * g, q), -.4, .1), (-.26, -.26, 1.05, .3, .3), 1, yaw=lerp(-.5, .35, q), pitch=.05, brows=.5, blink=lt - 1.9)
        cam((lerp(-1.9, .9, ease(u)), lerp(-1.9, -2.2, u), lerp(1.3, 1.5, u)), (lerp(-.7, .45, ease(u)), 1.8, lerp(.80, .85, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_lost(S, T):
    """Its half... lost?! Burghi sadly draws the missing half with chalk on the rock: a sausage with a bow; holds his claw on his heart."""
    pitnight(1.2)
    N = Y.Nodo((-1.9, 2.0, 0), -PI / 2, 1., kind="stone", front=True)
    N.set(0, lid=1.)
    ck = mat("ck_c", (.86, .80, .60), .95)
    DR = [K.tube("dr", [(x, 1.72 + .12 * math.sin(x * 3), z_) for x, z_ in P], .014, ck) for P in ([(-.85, 1.42), (-.3, 1.40), (.2, 1.22), (.75, .95), (1.25, .70), (1.5, .60), (1.25, .52), (.7, .55), (.2, .50), (-.85, .45)], [(1.5, .60), (1.68, .74), (1.70, .50), (1.5, .60), (1.44, .80), (1.58, .84), (1.5, .60)], [(-.1, .48), (-.08, .10), (.12, .10), (.14, .50)])]
    b = Y.burghi(False, False)
    CH = K.prim("cylinder", "ck", ck, None, radius=.018, depth=.10, vertices=16)
    A.key(1.2, (0, .5, 1.))

    def anim(t, lt, u):
        for i, o in enumerate(DR):
            o.data.bevel_factor_end = max(.001, seg(u, .02 + .22 * i, .30 + .20 * i))
        q = ease(seg(u, .58, .72))
        s = math.sin(lt * 7) * (1 - q)
        bu(T, t, lt, b, lerp(.0, .55, seg(u, 0, .5)), .75, lerp(PI - .5, .15, q), look=(lerp(.1, -.2, q), lerp(.1, .1, q)), wide=.5, brow=1., tilt=.08 * q, arms=(lerp(.9, 1.35, q), lerp(1.9 + .15 * s, .7, q)), blink=lt - 1.9)
        bpy.context.view_layer.update()
        CH.location = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((0, .03, .04))
        cam((lerp(-.9, .75, ease(u)), lerp(-2.1, -1.7, u), lerp(1.3, 1.2, u)), (lerp(.0, .35, u), 1.0, lerp(.95, .98, u)), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_further(S, T):
    """A little further from this place, and it would have been lost altogether. Ziad lays his hand flat beside the scar in the rock which the teeth left: from the tooth mark to the eye it is one hand's breadth... and he lays his forehead against the stone."""
    N = Y.mine(.62)
    z = Y.ziad((0, 0, 0), 0)
    sc = mat("sc_m", (.34, .24, .13), .9, bump=.6, bscale=20)
    for i in range(4):
        K.tube("sc", [(-1.75 + .13 * i, 2.42 + .02 * i, 1.55), (-1.70 + .13 * i, 2.10, 1.22), (-1.62 + .13 * i, 1.80, .98)], .022, mat("sc_d", (.035, .024, .014), .9), None, taper=(.3, 1, .3))
    LA, L_ = Y.lamp(None, .9, 55)
    LA.location = (-2.55, .95, .02)
    A.key(.7, (-1.6, 1.0, 1.))

    def anim(t, lt, u):
        g = math.sin(lt * 1.8)
        k = ease(seg(u, .08, .28))
        q = ease(seg(u, .68, .88))
        z.location, z.rotation_euler = (-2.45, 1.12, 0), (.06 * q, 0, 1.2)
        zi(T, t, z, (lerp(.26, .46, k), lerp(-.26, -.30, k), lerp(1.05, .86, k), .1, .8), (-.24, -.24, 1.00 + .02 * g, .3, .3), 1, yaw=lerp(-.7, .25, k) * (1 - .3 * q), pitch=lerp(.05, .32, k), brows=.5, blink=lt - 1.6 if u < .7 else .09)
        L_.data.energy = 55 * (1 + .06 * math.sin(lt * 9))
        cam((lerp(-.7, -1.5, ease(u)), lerp(-1.3, -.95, u), lerp(1.5, 1.2, u)), (lerp(-2.0, -2.15, u), 1.4, lerp(.92, .94, u)), 23, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_ring(S, T):
    """Rrring! In the dust before the stone nose stands the old alarm clock, green with age, a mussel on it; it jumps round itself with ringing; dust falls from the plates."""
    N = Y.mine(.85)
    E = K.empty("al", (-2.05, 1.05, .0))
    E.scale = (1.8,) * 3
    pt = mat("al_p", (.16, .30, .19), .6, .5, bump=.7, bscale=20, col2=(.36, .14, .045), cscale=5)
    K.prim("cylinder", "al", pt, E, loc=(0, 0, .17), rot=(PI / 2, 0, 0), radius=.15, depth=.10, vertices=70, bevel=.02)
    K.prim("cylinder", "al", Y.CREAM(), E, loc=(0, -.053, .17), rot=(PI / 2, 0, 0), radius=.128, depth=.006, vertices=70)
    for a in range(12):
        K.prim("cube", "al", Y.INK(), E, loc=(.108 * math.sin(a * PI / 6), -.058, .17 + .108 * math.cos(a * PI / 6)), rot=(0, a * PI / 6, 0), scale=(.004, .002, .010), size=2)
    for l, w_, a in ((.060, .006, 3.67), (.092, .004, 0)):
        h = K.empty("ah", (0, -.062, .17), E)
        h.rotation_euler.y = a
        K.prim("cube", "al", Y.INK(), h, loc=(0, 0, l / 2), scale=(w_, .002, l / 2), size=2)
    for q in (-1, 1):
        K.tube("al", [(q * .08, 0, .05), (q * .13, 0, -.005)], .014, pt, E)
        K.prim("uv_sphere", "al", pt, E, loc=(q * .085, 0, .335), scale=(.062, .062, .048), segments=30, ring_count=20)
    HM = K.empty("hm", (0, 0, .31), E)
    K.tube("al", [(0, 0, 0), (0, 0, .07)], .006, Y.STEEL(), HM)
    K.prim("uv_sphere", "al", Y.STEEL(), HM, loc=(0, 0, .075), radius=.017, segments=16, ring_count=10)
    for i in range(4):
        K.prim("cone", "al", Y.CREAM(), E, loc=(.09 + .025 * i, -.045 + .02 * i, .27 - .035 * i), rot=(.5, .6, 0), radius1=.020, radius2=.006, depth=.025, vertices=12)
    n = 260
    D_ = W.Dots(n, (.46, .34, .18), .12, "du")
    r_ = np.random.default_rng(3).random((n, 4))
    A.key(1., (-2.1, .7, .7))

    def anim(t, lt, u):
        k = 1 if lt > .12 else 0
        j = abs(math.sin(lt * 21)) * k
        E.location = (-2.05 + .05 * math.sin(lt * 5) * k, 1.0 - .10 * u, .05 * j)
        E.rotation_euler = (.05 * math.sin(lt * 33) * k, .14 * math.sin(lt * 27) * k, .25 * math.sin(lt * 4) * k)
        HM.rotation_euler.y = .75 * math.sin(lt * 90) * k
        f = (r_[:, 2] + lt * .9) % 1
        D_.set(np.column_stack([-2.2 + 2.6 * r_[:, 0], 1.6 + .5 * r_[:, 1], 1.1 * (1 - f * f)]), .009 * (.4 + r_[:, 3]) * k + 1e-5)
        q_ = .006 * math.sin(lt * 80) * k
        cam((lerp(-2.75, -2.0, ease(u)), lerp(-.85, -.65, u), lerp(.45, .62, u) + q_), (lerp(-2.0, -1.95, u), 1.3, lerp(.42, .45, u) + q_), 25, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_morning(S, T):
    """Good morning, dragon. Burghi whispers it into the stone ear; the first sun comes through a crack over the edge of the mine and lays a gold stripe exactly over the closed eye."""
    N = Y.mine(.42)
    b = Y.burghi(False, False)
    SP = K.light("SPOT", (-4.2, -1.8, 3.9), 0, (1, .70, .30), .03, (-1.95, 1.7, .62))
    SP.data.spot_size, SP.data.spot_blend = .20, .4
    n = 160
    D_ = W.Dots(n, (1, .76, .38), 1.2, "mo")
    r_ = np.random.default_rng(3).random((n, 4))
    A.key(.75, (-2.4, 1.0, .9))

    def anim(t, lt, u):
        k = ease(seg(u, .10, .60))
        SP.data.energy = 1500 * k
        s = math.sin(lt * 1.6)
        bu(T, t, lt, b, -2.62, 1.08, .95, look=(.35, lerp(-.2, -.35, u)), wide=.1, brow=.8, tilt=.12 + .02 * s, nod=.12, arms=(1.0, 1.45), blink=lt - 1.1)
        f = (r_[:, 0] + .03 * lt) % 1
        D_.set(np.column_stack([-4.2 + 2.25 * f + .14 * (r_[:, 1] - .5), -1.8 + 3.5 * f + .14 * (r_[:, 2] - .5), 3.9 - 3.28 * f + .2 * (r_[:, 3] - .5)]), .0038 * k + 1e-5)
        cam((lerp(-1.2, -1.75, ease(u)), lerp(-.95, -.55, u), lerp(1.3, 1.0, u)), (lerp(-2.2, -2.15, u), 1.4, lerp(.90, .82, u)), 25, roll=lerp(-.04, .04, u))
        return {}
    return anim
