"""FILM 32, scene 14: presents to the top.

Lines: 0 B she is pushing us! up! | 1 Z from her edges hot rock rises | 2 B and what glitters there with us? | 3 Z diamonds! most of the volcanoes that carried them came out above the edges of the two giants | 4 B a present from a mother to her son! | 5 Z these are beautiful words... and not science | 6 B but the Moon liked the words! | 7 Z hold on! we shall fly out of here! | 8 B Ziad! I forgot to open the roof!"""
import math
import random

try:
    import bpy
    import bronze as Z
    import cola as CO
    import godwit as P
    import kit as K
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import taiga as A
    import theia as H
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Live Science"), (3, 3, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_push)), dict(t0=w(1) - .3, f=live(s_edges)), dict(t0=w(2) - .3, f=live(s_glitter)), dict(t0=w(3) - .3, f=live(s_diamond)),
            dict(t0=g(3, .48), f=live(s_pipes)), dict(t0=w(4) - .3, f=live(s_gift)), dict(t0=w(5) - .3, f=live(s_words)), dict(t0=w(6) - .3, f=live(s_liked)),
            dict(t0=w(7) - .3, f=live(s_fly)), dict(t0=w(8) - .3, f=live(s_roof))]


def hot(es=.05):
    return K.pbr("t_hrk", (.30, .060, .008), .6, coat=.3, bump=.9, bscale=2.4, col2=(.62, .20, .018), cscale=.8, emit=(1, .20, .0), es=es)


def dia(par=None, s=.1, n=8):
    """A cut diamond of honey glass."""
    q = [(0, -.95), (1.0, .0), (.92, .10), (.55, .38), (0, .38)]
    o = V.lathe("dia", q, K.pbr("t_dia", (.62, .36, .07), .08, alpha=.90, coat=1., emit=(1, .56, .10), es=.05), par, n=n)
    o.scale = (s,) * 3
    for f in o.data.polygons:
        f.use_smooth = False
    return o


class Gems:
    """Many diamonds in a rising stream: real cut ones and twinkles. set(t, v)."""

    def __init__(self, n=26, box_=((-2.6, 2.6), (1.2, 6), (-3, 7)), s=(.05, .15), seed=2, keep=.9):
        q = random.Random(seed)
        self.g = []
        while len(self.g) < n:
            x, y = q.uniform(*box_[0]), q.uniform(*box_[1])
            if abs(x) < keep and y < 3.6:
                continue
            self.g.append((dia(None, q.uniform(*s)), x, y, q.random(), q.uniform(.7, 1.3), q.uniform(0, 6)))
        self.z = box_[2]
        self.D = W.Dots(n, (1, .92, .66), 7., "twk")

    def set(self, t, v=1.):
        a, b = self.z
        P_, S = [], []
        for o, x, y, p, w, r in self.g:
            z = a + (b - a) * ((p + .10 * v * w * t) % 1)
            o.location = (x + .08 * math.sin(2 * t + r), y, z)
            o.rotation_euler = (1.3 * t * w + r, .9 * t + r, r)
            P_.append((o.location[0] - .3 * o.scale[0], y - o.scale[0], z + .3 * o.scale[0]))
            S.append(.022 * max(0, math.sin(5 * t * w + r)) ** 8)
        self.D.set(np.array(P_), np.array(S))


def ride(es=.035, r=3.6, seed=3):
    """The inside of the hot stream: a glowing chimney with fast walls."""
    H.under((.050, .020, .006))
    tb = H.tube(r, 14, hot(es), seed, .30, c=(0, 3.4), gap=1.)
    K.light("AREA", (-2.0, -1.5, 3.4), 120, (1, .84, .58), 1.2, (0, 2.8, 1.6)).visible_glossy = False
    K.light("AREA", (2.2, -.4, .2), 30, (.70, .92, .66), 1.2, (0, 2.8, 1.4)).visible_glossy = False
    K.light("AREA", (0, 2.6, -3.0), 260, (1, .46, .06), 2., (0, 3, 2)).visible_glossy = False
    return tb


def crew(p, z, b, m, T, t, lt, zl=(.30, -.42, 1.18, .1, .3), zr=(-.30, -.42, 1.18, .1, .3), look=(0, 0), ml=None, **k):
    c = p.at(-.34, .10)
    z.location = c
    zi(T, t, z, zl, zr, 1, yaw=k.get("yaw", .1), pitch=k.get("pitch", .05), brows=k.get("brows", .8), blink=lt - 1.)
    c = p.at(.40, .12)
    bu(T, t, lt, b, c[0], c[1], -.1, z=c[2], look=look, wide=k.get("wide", 1.), brow=.8, tilt=.05 * math.sin(6 * t), arms=k.get("arms", (2.2, 2.3)), blink=lt - .7)
    c = p.at(.02, -.72, .95)
    m.set(t, (c[0], c[1] - .12, c[2] + .18), ml or look, 1.15, lt - 1.4, 0, .5, smile=1)


def s_push(S, T):
    """She pushes us up: from below the ground bulges glowing under the pot; whoosh, it shoots up past us; lid flutters; the giant's big eye follows from the side."""
    g = H.Giant(12.5, 1.)
    g.light(.8)
    p = H.Pod(.72)
    z = H.ziad((0, 0, 0), .1)
    b = H.burghi()
    m = H.Moon(.19)
    n = 90
    a, r = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, 60))
    bl = K.mesh("bul", np.zeros((n * 60, 3)), OK.grid(n, 60), hot(.07), None)
    l = K.light("POINT", (0, 2.6, .6), 0, (1, .50, .10), .5)
    l.visible_glossy = False

    def anim(t, lt, u):
        g.set(t, .8, open_=.8, look=(0, lerp(-.8, .4, u)), blink=lt - 1.2)
        k = seg(u, .12, 1.) ** 1.8
        h = .15 + 6.2 * k
        rr = 2.4 * r
        A.put(bl, np.stack([rr * np.cos(a), 3.4 + rr * np.sin(a), -.1 + h * np.exp(-(r / (.55 - .16 * k)) ** 2.6) * (1 + .05 * np.sin(5 * a + 4 * t))], -1).reshape(-1, 3))
        l.data.energy, l.location.z = 70 * seg(u, .05, .4), .8 + h * .8
        sh = seg(u, .02, .15)
        p.set(t, (0, 3.4, h + .70), 5, (0, .05 * math.sin(7 * t)), 1.8 * sh, .1 * math.sin(2 * t), .10 * abs(math.sin(9 * t)) * sh)
        crew(p, z, b, m, T, t, lt, look=(0, -.4), wide=1.3)
        dolly(u, (.6, -2.2, 1.3), (-.35, -2.5, .9), (0, 4, 1.9), (0, 4, 4.2), 19, (.05, -.05))
        return {}
    return anim


def s_edges(S, T):
    """From her edges hot rock rises: cut Earth, the dark lump on the core: from its two rims thin glowing plumes grow like flowers up to the crust, spread there; Ziad shows with a long stalk."""
    P.air("spc32", .9)
    O.stars(500, big=2.3)(0)
    E, _ = H.cutaway((.75, 6, .1), 3.0)
    K.light("AREA", (-2, -1.2, 4), 120, (1, .84, .60), 2., (0, 6, 1)).visible_glossy = False
    PL = []
    g = glow("t_plg", (1, .28, .0), .40)
    for s in (-1, 1):
        for a0 in (-.68, .68):
            c = a0 if s > 0 else PI - a0
            e = K.empty("plu", (0, -2.16, 0), E)
            seg_ = []
            for i in range(26):
                v = i / 25
                r = lerp(1.10, 1.86, v)
                th = c + .10 * math.sin(5 * v) * (1 if a0 > 0 else -1) * .5
                seg_.append((ball(g, e, (r * math.cos(th), 0, r * math.sin(th)), .040 + .030 * math.exp(-(v / .12) ** 2)), v))
            for j in range(-5, 6):
                th = c + .045 * j
                seg_.append((ball(g, e, (1.87 * math.cos(th), 0, 1.87 * math.sin(th)), .05 - .003 * abs(j)), 1. + .06 * abs(j)))
            PL.append((seg_, .10 + .07 * (a0 > 0) + .12 * (s < 0)))
    z = H.ziad((-1.95, 3.0, -.55), .8)

    def anim(t, lt, u):
        for sg, d in PL:
            k = 1.45 * seg(u, d, d + .55)
            for o, v in sg:
                s = max(.0001, min(1, (k - v) * 9))
                o.scale = (s * (.045 + .010 * math.sin(6 * v * 3 - 7 * t)),) * 3
        zi(T, t, z, (.50, -.30, 1.30, .1, .8), RR, 1, yaw=.65, pitch=-.05, brows=.6, blink=lt - 1.)
        dolly(u, (.9, -1.7, 1.6), (.0, -1.2, 1.2), (.1, 6, 1.25), (.05, 6, 1.35), 21, (-.05, .06))
        return {}
    return anim


def s_glitter(S, T):
    """What glitters with us? In the hot stream: stones fly with the pot; one bangs on the lid: ping, one lands on Burghi's hat; he squints at it with a magnifier."""
    tb = ride()
    G_ = Gems(30, seed=4)
    p = H.Pod(.88)
    z = H.ziad((0, 0, 0), .3)
    b = H.burghi()
    m = H.Moon(.20)
    d = dia(None, .10)

    def anim(t, lt, u):
        tb(-7 * t)
        G_.set(t, 2.2)
        p.set(t, (0, 2.9, .55 + .05 * math.sin(3 * t)), 3, (0, .05 * math.sin(4 * t)), 1.4, .08 * math.sin(2 * t), .12 * math.exp(-((u - .2) / .04) ** 2))
        k = seg(u, .22, .42)
        c = p.at(.40, .12)
        crew(p, z, b, m, T, t, lt, (.44, -.36, 1.30, .1, .8), look=(-.1, .9 * k), yaw=.35, arms=(2.3, 1.8))
        d.location = (c[0] + .02 + 1.1 * (1 - k), c[1] - .20, c[2] + 1.42 + 1.2 * k * (1 - k) + .5 * (1 - k))
        d.rotation_euler = (6 * k, 5 * k, 2 * t)
        dolly(u, (.65, -1.75, 1.1), (.10, -1.45, 1.55), (.05, 2.8, 1.35), (.10, 2.8, 1.50), 21, (.06, -.06))
        return {}
    return anim


def s_diamond(S, T):
    """Diamonds! one single diamond large in the picture, turns, throws honey sparks on Ziad's face behind it; his hand comes and catches it."""
    tb = ride(.03, seed=6)
    G_ = Gems(18, ((-2.8, 2.8), (3.2, 6), (-3, 7)), (.05, .12), 5)
    z = H.ziad((-.22, 2.2, 0), .1)
    d = dia(None, .19)
    TW = W.Dots(12, (1, .92, .66), 8., "tw2")
    q = np.random.default_rng(3).normal(size=(12, 3))
    q /= np.linalg.norm(q, axis=1)[:, None]
    l = K.light("POINT", (.25, 1.45, 1.4), 8, (1, .74, .30), .04)
    l.visible_glossy = False

    def anim(t, lt, u):
        tb(-7 * t)
        G_.set(t, 2.2)
        X = np.array((.24 + .03 * math.sin(2 * t), 1.40, 1.30 + .04 * math.sin(3 * t)))
        d.location, d.rotation_euler = tuple(X), (.35, .15 * math.sin(2 * t), 1.5 * t)
        l.data.energy = 3 + 1.5 * math.sin(7 * t)
        TW.set(X + .20 * q, .014 * np.abs(np.sin(3.5 * t + 1.9 * np.arange(12))) ** 10)
        k = ease(seg(u, .55, .75))
        zi(T, t, z, (.46, -.50, lerp(.92, 1.0, k), .3, lerp(.9, .3, k)), RR, 1, yaw=.28, pitch=.06, brows=1, blink=lt - 1.1)
        z.location.z = .03 * math.sin(3 * t)
        dolly(u, (.55, -.75, 1.20), (.10, -.45, 1.35), (.0, 2., 1.32), (.02, 2., 1.36), 23, (-.05, .05))
        return {}
    return anim


def s_pipes(S, T):
    """Most volcanoes that carried them came out above the rims: a model world on the table... glass Earth: at the rims of the dark lump many small cones stand on the land in a curve; each spits a few sparks, plop plop plop, one after another."""
    P.air("spc32", .9)
    O.stars(500, big=2.3)(0)
    e = G.earth((0, 6, .2), 2.7)
    nrm = [(math.cos(math.radians(12) + 2 * PI * i / 13), math.sin(math.radians(12) + 2 * PI * i / 13)) for i in range(13)]
    C0 = (12, -5)
    PT = [(C0[0] + 27 * c, C0[1] + 27 * s) for c, s in nrm]
    CN = []
    for lo, la in PT:
        E = K.empty("pip", (0, 0, 0))
        K.prim("cone", "pip", K.pbr("t_con", (.24, .085, .028), .85, bump=1., bscale=8), E, loc=(0, 0, .07), radius1=.115, radius2=.035, depth=.17, vertices=30)
        ball(glow("t_vnt", (1, .32, .0), 1.2), E, (0, 0, .155), .034)
        CN.append((E, lo, la))
    rg = K.tube("rim", [(0, 0, 0)] * 2 + [(0, 0, .01)], .02, glow("t_rim", (1, .40, .03), .8)) if False else W.Dots(120, (1, .42, .04), 1.4, "rim")
    D = W.Dots(13 * 12, (1, .90, .60), 5., "spk")
    q = np.random.default_rng(5).random((13 * 12, 4))
    K.light("AREA", (-2.6, -1.0, 4.4), 330, (1, .84, .60), 1.6, (0, 5, .6)).visible_glossy = False
    ctr = np.array((0, 6, .2))

    def on(lo, la, l0, t0, r):
        x = math.cos(math.radians(la)) * math.sin(math.radians(lo - l0))
        y = -math.cos(math.radians(la)) * math.cos(math.radians(lo - l0))
        z = math.sin(math.radians(la))
        a = math.radians(t0)
        return np.array((x, y * math.cos(a) + z * math.sin(a) * -1 * -1 * 0 + y * 0 - z * math.sin(a) * 0, z)) * r if t0 == 0 else np.array((x, y * math.cos(a) - z * math.sin(a), z * math.cos(a) + y * math.sin(a))) * r

    def anim(t, lt, u):
        l0 = lerp(2, 22, u)
        G.aim(e, l0, 0)
        for i, (E, lo, la) in enumerate(CN):
            v = on(lo, la, l0, 0, 2.70)
            k = ease(seg(u, .04 + .035 * i, .12 + .035 * i))
            E.location = tuple(ctr + v)
            d = v / np.linalg.norm(v)
            E.rotation_euler = (math.acos(max(-1, min(1, d[2]))), 0, math.atan2(d[1], d[0]) + PI / 2)
            E.scale = (max(.001, 1.5 * k),) * 3
        P_, R = [], []
        for i in range(120):
            a = 2 * PI * i / 120
            v = on(C0[0] + 27 * math.cos(a), C0[1] + 27 * math.sin(a), l0, 0, 2.715)
            P_.append(ctr + v)
            R.append(.013 * seg(u, 0, .08))
        rg.set(np.array(P_), np.array(R))
        P2, R2 = [], []
        for i, (E, lo, la) in enumerate(CN):
            d = on(lo, la, l0, 0, 1.)
            for j in range(12):
                w = q[12 * i + j]
                a = max(0, u - .14 - .035 * i) * 3.2 * (.7 + .5 * w[0])
                a = a % 1. if a < 2.2 else 1
                P2.append(ctr + d * (2.92 + 1.1 * a * (1 - .5 * a)) + .45 * a * (w[1:4] - .5))
                R2.append(.030 * (1 - a) * (a > 0))
        D.set(np.array(P2), np.array(R2))
        dolly(u, (-1.3, -1.6, 1.8), (.7, -1.2, 1.0), (0, 6, .45), (0, 6, .45), 22, (-.06, .06))
        return {}
    return anim


def s_gift(S, T):
    """A present from a mother to her son: Burghi ties a chequered bow round the big diamond, kneels before the Moon in the front of the pot and gives it; the Moon looks at itself in it: many little moons."""
    tb = ride(.035, seed=8)
    G_ = Gems(24, seed=9)
    p = H.Pod(1.05)
    b = H.burghi()
    m = H.Moon(.24)
    d = dia(None, .15)
    bw = K.empty("bow", (0, 0, 0))
    for s in (-1, 1):
        ball(U.SAFF(), bw, (.075 * s, 0, .02), (.070, .025, .042), (0, .4 * s, 0))
        K.tube("bow", [(0, 0, 0), (.05 * s, -.01, -.09), (.08 * s, -.01, -.13)], .012, U.SAFF(), bw)
    ball(U.TERRA(), bw, (0, -.01, .01), .026)

    def anim(t, lt, u):
        tb(-6 * t)
        G_.set(t, 1.8)
        p.set(t, (0, 2.9, .30 + .03 * math.sin(3 * t)), 3, (0, .03 * math.sin(3 * t)), .9, 0, .03)
        c = p.at(-.34, .05)
        k = ease(seg(u, .15, .5))
        bu(T, t, lt, b, c[0], c[1], .55, z=c[2], look=(.7, -.2), wide=.9, brow=.6, tilt=.08, nod=.14 * k, arms=(1.2, 1.6 + .2 * k), blink=lt - 1.)
        c = p.at(.42, -.62, .95)
        m.set(t, (c[0], c[1], c[2] + .20 + .03 * abs(math.sin(5 * t)) * k), (-.7, -.1), 1.1 + .2 * k, lt - 1.2, 0, .35 + .4 * k, smile=1)
        X = (lerp(-.10, .08, k), 1.72, 1.52 + .03 * math.sin(3 * t))
        d.location, d.rotation_euler = X, (.2, 0, 1.2 * t)
        bw.location = (X[0], X[1] - .12, X[2] + .09)
        dolly(u, (-.35, -1.05, 1.75), (.20, -.75, 1.60), (.02, 2.4, 1.50), (.06, 2.4, 1.50), 22, (-.05, .05))
        return {}
    return anim


def s_words(S, T):
    """Beautiful words and not science: Ziad in the shaking pot writes on a small tablet, strikes it out, shrugs with a smile; a diamond knocks his pen out of his hand."""
    tb = ride(.035, seed=10)
    G_ = Gems(24, seed=11)
    p = H.Pod(1.05)
    z = H.ziad((0, 0, 0), .1)
    d = dia(None, .07)
    p.l.data.energy *= .12
    pn = K.tube("pen", [(0, 0, -.09), (0, 0, .09)], .010, U.GOLD())
    tb_ = box(U.CREAM(), None, (0, 0, 0), (.24, .015, .30), bevel=.01)

    def anim(t, lt, u):
        tb(-6 * t)
        G_.set(t, 1.8)
        p.set(t, (0, 2.9, .25 + .03 * math.sin(3 * t)), 3, (0, .03 * math.sin(4 * t)), 1.1, 0, .03)
        c = p.at(0, .0)
        z.location = c
        h = seg(u, .52, .56)
        k = ease(seg(u, .60, .75))
        zi(T, t, z, (lerp(.24, .46, k), lerp(-.48, -.34, k), 1.18 + .05 * k, .1, lerp(.3, .95, k)), (-.24, -.50, 1.10, .1, .3), 1, yaw=.10 * math.sin(3 * t), pitch=lerp(.28, .02, k), tilt=.10 * k, brows=lerp(.2, 1, k), blink=lt - .9)
        tb_.location, tb_.rotation_euler = (c[0] - .10, c[1] - .56, c[2] + 1.10), (-.55, 0, .15)
        f = max(0, u - .54) * 6
        pn.location = (c[0] + .14 + .8 * f, c[1] - .54, c[2] + 1.18 + .5 * f - .5 * f * f + (.012 * math.sin(30 * t) * (1 - h)))
        pn.rotation_euler = (.4 + 9 * f, .5 + 6 * f, 0)
        v = seg(u, .44, .54)
        d.location = (lerp(-1.4, .10, v) if u < .54 else .10 - 1.2 * f, c[1] - .56, c[2] + 1.20 + (.25 * f - .5 * f * f if u > .54 else .3 * (1 - v)))
        d.rotation_euler = (9 * t, 5 * t, 0)
        dolly(u, (.40, -.85, 1.75), (.0, -.55, 1.75), (.02, 2.6, 1.58), (.0, 2.6, 1.62), 23, (.05, -.05))
        return {}
    return anim


def s_liked(S, T):
    """But the Moon liked the words: the Moon wears the diamond like a brooch, turns before the lid as before a mirror, light runs round the pot in hundred spots; Ziad has to laugh."""
    tb = ride(.03, seed=12)
    G_ = Gems(20, seed=13)
    p = H.Pod(1.0)
    m = H.Moon(.28)
    z = H.ziad((0, 0, 0), .35)
    d = dia(None, .09)
    p.l.data.energy *= .3
    SP = W.Dots(90, (1, .84, .44), 2.2, "spt")
    q = np.random.default_rng(3).random((90, 3))

    def anim(t, lt, u):
        tb(-6 * t)
        G_.set(t, 1.8)
        p.set(t, (0, 2.9, .28 + .03 * math.sin(3 * t)), 3, (0, .03 * math.sin(3 * t)), .9)
        c = p.at(-.42, .05)
        z.location = c
        zi(T, t, z, (.42, -.30, 1.15, .1, .6), RR, 1, yaw=.55, pitch=.12, tilt=.08, brows=.9, blink=.05 if u > .7 and math.sin(8 * t) > .6 else lt - 1.)
        c = p.at(.30, -.60, .95)
        yw = .55 * math.sin(2.4 * t)
        X = (c[0], c[1], c[2] + .26 + .05 * abs(math.sin(5 * t)))
        m.set(t, X, (.3 * math.sin(2.4 * t), .1), .75, lt - 1.1, 0, .75, yaw=yw, roll=.10 * math.sin(4.8 * t), smile=1)
        d.location = (X[0] + .30 * math.sin(yw + .1), X[1] - .30 * math.cos(yw), X[2] - .19)
        d.rotation_euler = (PI / 2 - .2, 0, yw)
        a = 6.28 * q[:, 0] + .9 * t
        r = 1.25 + .5 * q[:, 2]
        SP.set(np.stack([r * np.cos(a), 2.9 + r * np.sin(a) * .8, .5 + 1.9 * q[:, 1]], -1), .012 + .008 * np.sin(5 * t + 30 * q[:, 2]))
        dolly(u, (.50, -1.05, 1.55), (.05, -.80, 1.65), (.0, 2.5, 1.48), (.03, 2.5, 1.50), 22, (.05, -.05))
        return {}
    return anim


def s_fly(S, T):
    """Hold on, we fly out: the camera above looks down the chimney: the pot shoots towards us out of the glow, stones, sparks, everybody screams... grows until it fills the picture."""
    H.under((.040, .016, .005))
    tb = H.tube(2.9, 14, hot(.03), 14, .28, c=(0, 0))
    p = H.Pod(.80)
    z = H.ziad((0, 0, 0), PI + .1)
    b = H.burghi()
    m = H.Moon(.20)
    D = W.Dots(260, (1, .50, .06), 1.6, "spk")
    q = np.random.default_rng(6).random((260, 4))
    K.light("POINT", (0, 0, -9), 380, (1, .40, .03), 1.4).visible_glossy = False
    L = K.light("AREA", (-.8, -.6, 8), 260, (1, .84, .58), 1.2, (0, 0, 0))
    L.visible_glossy = False

    def anim(t, lt, u):
        tb(-11 * t)
        k = u ** 1.7
        zz = lerp(-8.5, 3.6, k)
        p.set(t, (.25 * math.sin(3 * t), .2 * math.cos(2.6 * t), zz), 4, (.10 * math.sin(3 * t), .10 * math.cos(2.7 * t)), 1.6, .4 * math.sin(1.5 * t))
        p.L.location.z = 40
        c = p.at(-.34, .1)
        z.location = c
        zi(T, t, z, (.44, -.30, 1.62, .1, .2), (-.44, -.30, 1.62, .1, .2), 1, yaw=0, pitch=-.55, brows=1, blink=lt - .8)
        c = p.at(.40, .1)
        bu(T, t, lt, b, c[0], c[1], PI, z=c[2], look=(0, .9), wide=1.4, brow=1, nod=-.4, arms=(2.6, 2.6), blink=9)
        c = p.at(.02, -.72, .95)
        m.set(t, (c[0], c[1], c[2] + .18), (0, .8), 1.3, 9, 0, .5, nod=-.7, smile=1)
        a = (q[:, 0] + 1.1 * t * (.7 + .6 * q[:, 1])) % 1
        g = 6.28 * q[:, 2]
        r = 1.0 + 1.4 * q[:, 3]
        D.set(np.stack([r * np.cos(g), r * np.sin(g), -10 + 18 * a], -1), .022 * (.4 + q[:, 1]))
        cam((.5 * math.sin(2 * u), .9 + .2 * math.cos(3 * u), 7.6), (0, 0, lerp(-3, 2.5, u)), 22, roll=.5 * u - .2)
        return {}
    return anim


def s_roof(S, T):
    """I forgot to open the roof: outside at night: the small cafe by the sea, all quiet; a rumble, the roof bulges once, twice, and the pot breaks through it: shingles, planks, a chair, diamonds fly; it hangs for a moment in front of the stars."""
    P.air("har31", 1.)
    oc = U.Ocean(None, (-40, 40), (9, 80), (140, 120), -.35, 0)
    x, y = np.meshgrid(np.linspace(-14, 14, 140), np.linspace(-4, 10.5, 90))
    K.mesh("grd", np.stack([x, y, .12 * CO.noise(.8 * x, .8 * y, 4) - .8 * np.clip((y - 8.4) / 1.6, 0, 1)], -1).reshape(-1, 3), OK.grid(140, 90), K.pbr("t_shr", (.13, .095, .035), .9, bump=1.2, bscale=8, col2=(.24, .15, .055), cscale=1.5), None)
    H_ = K.empty("hou", (0, 6, 0))
    for i in range(9):
        box(O.WOOD(i % 3), H_, (0, 0, .12 + .24 * i), (3.8, 2.8, .235), bevel=.012)
    wl = glow("t_win", (1, .50, .12), 1.1)
    for a in (-1.15, 1.15):
        box(wl, H_, (a, -1.41, 1.15), (.75, .03, .75), bevel=0)
        for r in ((.80, .06, .06, .40), (.80, .06, .06, -.40), (.06, .06, .80, 0)):
            box(O.WOOD(2), H_, (a, -1.44, 1.15 + r[3]), r[:3])
    box(O.WOOD(1), H_, (0, -1.42, .82), (.75, .05, 1.6))
    ball(U.GOLD(), H_, (.27, -1.47, .85), .045)
    RF = []
    q = random.Random(4)
    for s in (-1, 1):
        for i in range(6):
            for j in range(10):
                e = box((U.TERRA(), U.SAFF())[(i + j) % 7 == 0], None, (0, 0, 0), (.42, .36, .05), bevel=.008)
                v = (i + .5) / 6
                RF.append((e, s * 2.1 * (1 - v), -1.45 + .32 * j, 2.2 + 1.15 * v, s * .50, q.uniform(.5, 1.6), q.uniform(-1, 1), q.uniform(-6, 6)))
    p = H.Pod(.62)
    z = H.ziad((0, 0, 0), .1)
    b = H.burghi()
    m = H.Moon(.18)
    G_ = [(dia(None, q.uniform(.05, .10)), q.uniform(-1, 1), q.uniform(-1.2, .2), q.uniform(.7, 1.6)) for _ in range(12)]
    D = W.Dots(160, (1, .52, .08), 1.8, "spk")
    w = np.random.default_rng(6).random((160, 4))
    l = K.light("POINT", (0, 5.4, 3.2), 0, (1, .55, .14), .5)
    l.visible_glossy = False
    K.light("AREA", (-4, -1.6, 4.4), 420, (1, .80, .50), 2., (0, 6, 1.8)).visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .05)
        B0 = .40
        pre = math.exp(-((u - .16) / .03) ** 2) * .16 + math.exp(-((u - .28) / .03) ** 2) * .28
        f = max(0, u - B0) * T_
        for e, x_, y_, z_, a, v, sd, sp in RF:
            c = math.exp(-((x_ / 1.1) ** 2 + (y_ / 1.0) ** 2))
            if c > .20 and f > 0:
                e.location = (x_ + (x_ * 1.3 + .5 * sd) * f, 6 + y_ + (-.9 + .6 * sd) * f, max(.05, z_ + 4.4 * v * c * f - 3.2 * f * f))
                e.rotation_euler = (sp * f, a + sp * f, sd * f)
            else:
                e.location, e.rotation_euler = (x_, 6 + y_, z_ + pre * c), (0, a, 0)
        H_.scale = (1 + .05 * pre, 1, 1 - .06 * pre)
        h = 1.0 if f <= 0 else 1.6 + 3.1 * (1 - math.exp(-2.6 * f))
        p.set(t, (0, 5.9, h if f > 0 else -4), 4, (0, .10 * math.sin(4 * t)), 1.2, .15 * math.sin(2 * t), .25 * abs(math.sin(8 * t)) * (f > 0))
        c = p.at(-.34, .1)
        z.location = c
        zi(T, t, z, (.44, -.30, 1.55, .1, .4), (-.44, -.30, 1.55, .1, .4), 1, yaw=.1, pitch=-.1, brows=1, blink=lt - .8)
        c = p.at(.40, .1)
        bu(T, t, lt, b, c[0], c[1], -.1, z=c[2], look=(0, .2), wide=1.35, brow=1, arms=(2.6, 2.6), blink=9)
        c = p.at(.02, -.72, .95)
        m.set(t, (c[0], c[1] - .1, c[2] + .16), (0, .3), 1.2, 9, 0, .6, smile=1)
        for o, x_, y_, v in G_:
            o.location = (x_ * (.3 + 1.6 * f), 5.6 + y_ * (.4 + f), 2.6 + 4.6 * v * f - 3.0 * f * f) if f > 0 else (0, 0, -5)
            o.rotation_euler = (7 * f * v, 5 * f, 0)
        g = 6.28 * w[:, 0]
        D.set(np.stack([(.3 + 2.0 * f * w[:, 1]) * np.cos(g), 5.9 + (.3 + 2.0 * f * w[:, 1]) * np.sin(g), 2.8 + 5 * w[:, 2] * f - 2.6 * f * f], -1), .026 * (.4 + w[:, 3]) * (f > 0) * max(0, 1 - f / 1.8))
        l.data.energy = 500 * (f > 0) * math.exp(-1.2 * f) + 90 * pre
        sh = .05 * math.exp(-3 * f) * (f > 0) + .08 * pre
        k = ease(seg(u, B0 - .05, .85))
        cam((.8 - .9 * u + sh * math.sin(50 * t), lerp(-3.4, -3.9, k), 1.25 + sh * math.sin(43 * t)), (0, 6, lerp(1.9, 3.1, k)), 21, roll=.04 - .08 * u)
        return {}
    T_ = 2.6
    return anim
