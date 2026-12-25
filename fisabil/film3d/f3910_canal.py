"""FILM 39, scene 10: the canal that turned back.

Lines: 0 B Ziad! that river is walking backwards! | 1 Z this is a canal to the sea... and its direction changed! | 2 B you mean the sea itself is coming?! | 3 Z yes! and it falls into the pit... fifty metres! | 4 B a waterfall! as tall as a building! | 5 Z it was the highest waterfall in the state... and lived a few days! | 6 B take my picture quickly... before it ends! | 7 Z I took it! but you are wet! | 8 B this is sweat! the sweat of the guilty!"""
import math
import random

try:
    import aqua as AQ
    import bpy
    import bronze as Z
    import cola as CO
    import godwit as P
    import grove as GR
    import kit as K
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import plug as Q
    import punch as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from plug import Plug, whirl
    from punch import key
    from rogue import GOLD, IRON, RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Wikipedia"), (5, 5, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_back)), dict(t0=w(1) - .3, f=live(s_canal)), dict(t0=w(2) - .3, f=live(s_sea)), dict(t0=w(3) - .3, f=live(s_fall)),
            dict(t0=w(4) - .3, f=live(s_tall)), dict(t0=w(5) - .3, f=live(s_medal)), dict(t0=w(6) - .3, f=live(s_pose)), dict(t0=w(7) - .3, f=live(s_wet)),
            dict(t0=w(8) - .3, f=live(s_sweat))]


class Fall:
    """A curtain of falling water, x0..x1 wide, from z1 to z0 in the plane y (bulges towards -y). set(t); foam and drops at its foot."""

    def __init__(self, x0, x1, y, z1, z0, n=70, m=60, seed=1, drops=260, s=1.):
        self.a = (x0, x1, y, z1, z0, s)
        self.n, self.m = n, m
        self.q = np.random.default_rng(seed).random((drops, 6))
        self.o = K.mesh("fal", [(0, 0, 0)] * (n * m), OK.grid(n, m), mat("g_fll", (.200, .400, .230), .30, coat=.6, bump=.7, bscale=7, col2=(.66, .70, .47), cscale=2.6), None)
        fo = mat("g_foa", (.86, .82, .62), .7)
        self.L = [K.tube("fls", [(0, 0, 0)] * 14, (.014 + .040 * ((i * .37) % 1) ** 2) * s, fo, None, [.2, 1, 1.4, 1, .7, .2]) for i in range(90)]
        self.N = np.array([[K.fbm(9 * i / n, 2.2 * j / m, seed, 3) for i in range(n)] for j in range(2 * m)])
        self.M = [ball(mat("g_msw", (.84, .82, .62), .9), None, (0, 0, -99), .1) for _ in range(26)]
        self.D = W.Dots(drops, (.80, .84, .60), .3, "g_fd%d" % seed)
        self.u, self.w = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m))

    def P(self, u, w, t):
        x0, x1, y, z1, z0, s = self.a
        h = z1 - z0
        b = .55 * s * np.sqrt(np.maximum(w, 0)) + .05 * s * np.sin(17 * u + 3 * np.sin(5 * u) - 0 * t) + .06 * s * np.sin(9 * w * h / s - 9 * t + 11 * u) * w
        return x0 + (x1 - x0) * u + .04 * s * np.sin(6 * w - 5 * t + 20 * u) * w, y - b, z1 + .10 * s * np.exp(-w * 30) - h * w

    def set(self, t):
        x, y, z = self.P(self.u, self.w, t)
        k = int(t * 1.1 * self.m) % (2 * self.m)
        d = np.roll(self.N, k, 0)[:self.m]
        s = self.a[5]
        y = y - .42 * s * d * np.minimum(1, 6 * self.w)
        x = x + .55 * s * d * (np.abs(2 * self.u - 1) ** 6) * np.minimum(1, 4 * self.w)
        for i, o in enumerate(self.M):
            f = (i * .618 + .5 * t) % 1
            o.location = (lerp(self.a[0], self.a[1], (i * .382) % 1), self.a[2] - (.5 + .5 * f) * s, self.a[4] + .30 * f * s)
            q_ = (.20 + .24 * ((i * .27) % 1)) * s * math.sin(PI * f)
            o.scale = (1.2 * q_ + .001, q_ + .001, .75 * q_ + .001)
        A.put(self.o, np.stack([x, y, z], -1).reshape(-1, 3))
        for i, o in enumerate(self.L):
            g = (i * .618) % 1
            v = (t * (.55 + .25 * ((i * 7) % 5) / 5) + i * .37) % 1.25
            a = np.clip(np.linspace(v - .28, v, 14), 0, 1)
            x, y, z = self.P(np.full(14, g), a, t)
            A.pts(o, [(float(p), float(q_) - .02 * self.a[5], float(r)) for p, q_, r in zip(x, y, z)])
        x0, x1, y, z1, z0, s = self.a
        q = self.q
        v = (q[:, 0] + t * (.7 + .5 * q[:, 1])) % 1
        self.D.set(np.column_stack([x0 - .3 * s + (x1 - x0 + .6 * s) * q[:, 2], y - (.6 + 1.7 * v * q[:, 3]) * s, z0 + (2.4 * v - 2.6 * v * v) * (.4 + q[:, 4]) * s]), .055 * s * (.2 + q[:, 5]) * (1 - v))


def river(w=2.4, y=(0, 30), z=0., m=None):
    """A straight canal along y: set(t, v): the pattern walks with speed v (+ away from us)."""
    n, k = 60, 170
    X, Y = np.meshgrid(np.linspace(-w, w, n), np.linspace(*y, k))
    o = K.mesh("cnl", np.stack([X, Y, 0 * X], -1).reshape(-1, 3), OK.grid(n, k), m or Q.LAKE(), None)
    fo = mat("g_foa", (.86, .82, .62), .7)
    F = [K.tube("cnf", [(0, 0, 0)] * 8, .016, fo, None, [.2, 1, 1, .2]) for _ in range(22)]

    def f(t, s=0.):
        """s = the way the water has gone."""
        Z_ = .035 * np.sin(2.6 * (Y - s) + 1.2 * np.sin(X)) + .022 * np.sin(5.1 * (Y - s) - 2 * X) + .012 * np.sin(4 * X + 2 * t)
        A.put(o, np.stack([X, Y, z + Z_], -1).reshape(-1, 3))
        for i, c in enumerate(F):
            L_ = y[1] - y[0]
            yy = y[0] + (i * 1.37 + s * (1 + .15 * (i % 3))) % L_
            x = -w * .8 + 1.6 * w * ((i * .618) % 1)
            A.pts(c, [(x + .06 * math.sin(3 * j + i), yy + .10 * j, z + .055) for j in range(8)])
    return f


def banks(w=2.4, y=(-2, 30), z=.35, trees=True, seed=3):
    g = mat("g_bnk", (.150, .165, .050), .95, bump=.7, bscale=8, col2=(.27, .20, .080), cscale=1.2)
    for sd in (-1, 1):
        K.terrain("cbk", g, (9, y[1] - y[0]), 90, lambda a, b, sd=sd: z - 1.0 * max(0, -(sd * a) - 4.0 + .15 * math.sin(1.7 * b)) ** .8 + .07 * K.fbm(a, b * .6, seed, 3)).location = (sd * (w + 4.15), (y[0] + y[1]) / 2, 0)
        if trees:
            for i in range(5):
                Q.tree((sd * (w + 1.7 + .8 * (i % 2)), 5.5 + 4.6 * i, z), 2.6 + .5 * ((i + sd) % 3), 5 * i + sd + 2)


def s_back(S, T):
    """A canal between oaks: leaves, a duck and a small boat drift away from us; they slow down, stand still, tremble... and come back, past Burghi on the wooden bridge, whose head turns with them."""
    Q.shore("hol39", 1.1, y=34., house=False, trees=False)
    L.key(1.15, (0, 2.8, 1.2))
    rv = river()
    banks()
    for i in range(12):
        box(O.WOOD(i % 2), None, (-2.9 + .53 * i, 2.75, .62), (.50, 1.0, .07), bevel=.01)
    for y in (2.25, 3.25):
        K.tube("brr", [(-3.0, y, 1.10), (0, y, 1.18), (3.0, y, 1.10)], .035, O.WOOD(0), None) if y > 3 else None
        for i in range(5):
            if y > 3:
                cyl(O.WOOD(0), None, (-2.6 + 1.3 * i, y, .88), .035, .52, n=20)
    b = Q.burghi()
    b.scale = (1.,) * 3
    dk = O.duck(1.5)
    c = L.canoe(.9, 1, False)
    q = np.random.default_rng(3).random((26, 3))
    LV = [ball(mat("g_lv%d" % (i % 3), ((.62, .30, .030), (.40, .12, .030), (.22, .26, .050))[i % 3], .8), None, (0, 0, 0), (.12, .07, .012)) for i in range(26)]

    def way(lt, d):
        a = lt / d
        return 2.4 * math.sin(PI * min(a, .5) / .5 * .5) - 5.4 * max(0, a - .42) ** 1.6 * 2.2

    def anim(t, lt, u):
        s = way(lt, lt / u if u > .01 else 3.)
        rv(t, s)
        for i, o in enumerate(LV):
            o.location = (-2 + 4 * q[i, 0], 3.2 + 9 * q[i, 1] + s, .07)
            o.rotation_euler.z = 6 * q[i, 2] + .3 * t
        dk.location, dk.rotation_euler = (.75, 6.2 + s, .06 + .03 * math.sin(3 * t)), (0, 0, PI / 2 + .15 * math.sin(2 * t))
        c.location, c.rotation_euler = (-1.1, 8.4 + s, .06 + .03 * math.sin(2 * t)), (.05 * math.sin(2 * t), 0, PI / 2 + .1 * math.sin(t))
        k = seg(u, .45, .6)
        bu(T, t, lt, b, -.15, 2.75, lerp(2.7, .2, ease(k)), z=.66, wide=.5 + .5 * k, look=(.4 * math.sin(3 * t) * k, -.4 * k), brow=-.7 * k, nod=.10, tilt=.08 * math.sin(3 * t) * k, arms=(.5 + 1.2 * k, .5 + 1. * k), blink=lt - 2.2)
        dolly(u, (1.5, -1.2, 2.2), (.4, -1.0, 1.9), (.1, 5.0, .75), (0, 4.6, .85), 22, (.04, -.04))
        return {}
    return anim


def s_canal(S, T):
    """A model of the land as big as a table: in front the sea, behind it the lake, between them the thin line of the canal; the bright drops on it used to run to the sea; Ziad draws the way with his finger, and they turn round."""
    P.air("hol39", .8)
    key(1.05, (0, 2.8, .9))
    P_ = [(-1.75, 0), (-1.1, .22), (-.4, .02), (.30, .26), (1.0, .05), (1.55, .10)]

    def cy(x):
        return float(np.interp(x, [p[0] for p in P_], [p[1] for p in P_]))

    def h(x, y):
        z = .12 + .07 * K.fbm(x * 1.3, y * 1.3, 2, 4)
        z -= .30 * max(0, min(1, (x - 1.25 + .12 * math.sin(4 * y)) / .22))                 # the sea on the right
        d = math.hypot((x + 1.55) / 1.0, (y - .02) / .85)
        z -= .30 * max(0, 1 - (d / .52) ** 4) if d < .52 else 0                             # the lake on the left
        z -= .20 * math.exp(-((y - cy(x)) / .055) ** 2)
        return z
    E = K.empty("lnd", (0, 2.55, .72))
    o = K.terrain("lnd", mat("g_lnd", (.185, .245, .060), .95, bump=.9, bscale=22, col2=(.34, .27, .105), cscale=3), (4.6, 1.7), 230, h, E)
    o.name = "lnd"
    box(Q.LAKE(), E, (0, 0, -.045), (4.58, 1.68, .10), bevel=0)
    box(O.WOOD(1), E, (0, 0, -.16), (4.8, 1.9, .16), bevel=.02)
    for i in range(16):
        x = -1.0 + .13 * i
        y = cy(x) + (.24 if i % 2 else -.26) + .05 * math.sin(5 * i)
        Q.tree((x, y, .12), .20 + .05 * (i % 3), i, E, False)
    D = [ball(glow("g_drp", (1, .74, .26), 1.6), E, (0, 0, 0), (.026, .026, .020)) for _ in range(22)]
    z = Q.ziad((.10, 3.95, 0), 0)
    at = whirl((-1.55, 2.57, .735), .30, 90, (.55, .48), 1.2, 6)

    def anim(t, lt, u):
        k = seg(u, .42, .56)
        s = .55 * min(lt, .42 * lt / max(u, .01)) * 1. - (0 if u < .42 else .62 * (lt - .42 * lt / u))
        at(t, k)
        for i, o in enumerate(D):
            x = -1.12 + (i * .115 + s) % 2.5
            o.location = (x, cy(x), .045)
            o.scale = (.028, .022, .020)
        fx = lerp(1.2, -.95, ease(seg(u, .45, .95)))
        zi(T, t, z, (.30, -.34, 1.10, .5, .3) if fx < .1 else (min(.62, fx - .10), -.60, 1.08, .4, .2), (max(-.62, fx - .10), -.60, 1.08, .4, -.2) if fx < .1 else (-.32, -.3, 1.05, .3, .5), ease(seg(lt, .2, .6)), yaw=lerp(.35, -.35, ease(seg(u, .45, .95))), pitch=.22, brows=.6, blink=lt - 1.6)
        dolly(u, (1.35, -.35, 2.05), (-.85, -.25, 1.95), (.45, 2.75, .92), (-.35, 2.75, .92), 24, (.05, -.05))
        return {}
    return anim


def s_sea(S, T):
    """Round the bend of the canal comes the sea: small waves with eyes, one behind the other like tourists, the first carries a travelling bag, all in a good mood; Burghi on the bank makes himself small."""
    Q.shore("hol39", 1.1, y=34., house=False, trees=False)
    L.key(1.1, (0, 3., .8))
    rv = river(2.4)
    banks()
    WV = [U.Waveling() for _ in range(5)]
    cs = O.case(.8)
    b = Q.burghi()
    sp = [U.spray(60, 30 + i) for i in range(3)]

    def anim(t, lt, u):
        rv(t, -1.6 * lt)
        for i, w_ in enumerate(WV):
            y = 5.4 + 2.0 * i - 1.45 * lt
            x = (-.35, .75, -.65, .55, 0)[i] + .15 * math.sin(1.5 * t + i)
            w_.E.location = (x, y, .02 + .10 * abs(math.sin(4 * t + 1.3 * i)))
            w_.E.rotation_euler = (0, .10 * math.sin(4 * t + i), .12 * math.sin(2 * t + i))
            w_.set(t, (.3 * math.sin(2 * t + i), 0), 1.)
        cs.location, cs.rotation_euler = (.25, 5.4 - 1.45 * lt - .15, .30 + .10 * abs(math.sin(4 * t))), (0, .15 * math.sin(4 * t), .2)
        for i, f in enumerate(sp):
            f((lt * 1.4 + i / 3) % 1, (WV[i].E.location.x, WV[i].E.location.y - .3, .1), 1.5, .8, r=.018)
        bu(T, t, lt, b, -2.75, 3.0, .55, z=.34, wide=1., look=(.7, -.1), brow=-1., nod=.10 * seg(u, .5, .8), tilt=-.08, arms=(1.9, 1.7), shake=.7, blink=lt - 1.2)
        dolly(u, (.7, -1.3, .95), (-.35, -1.0, 1.15), (-.45, 4.6, .62), (-.75, 4.2, .72), 22, (-.05, .05))
        return {}
    return anim


def pit(look="hol39", k=1.1, seed=2, at=PI / 2, w=.30):
    """The pit where the lake was: brown terraced walls in a half circle, mist below."""
    P.air(look, k)
    K.Fog(24, 80, (.42, .36, .20), .45)
    n, m = 130, 60
    v = []
    for j in range(m):
        f = j / (m - 1)
        zz = .2 - 13.5 * f
        for i in range(n):
            a = -.35 + (PI + .7) * i / (n - 1)
            r = 11 - 1.6 * f - .55 * math.floor(f * 6) + 1.3 * K.fbm(math.cos(a) * 2.2, math.sin(a) * 2.2, f * 3.5 + seed, 5) + .28 * math.sin(38 * f)
            r = lerp(r, 11.5 + .25 * K.fbm(a * 9, f * 6, seed, 3), math.exp(-((a - at) / w) ** 6))        # the niche of the fall
            v.append((r * math.cos(a), 8 + r * math.sin(a), zz))
    K.mesh("pit", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1) for j in range(m - 1) for i in range(n - 1)], mat("g_pit", (.32, .185, .075), .92, bump=1., bscale=3.5, col2=(.19, .115, .048), cscale=.9), None)
    g = mat("g_bnk", (.150, .165, .050), .95, bump=.7, bscale=8, col2=(.27, .20, .080), cscale=1.2)
    N = 100
    X = []
    for j in range(12):
        for i in range(N):
            a = -.5 + (PI + 1.) * i / (N - 1)
            r = 10.6 + 1.3 * K.fbm(math.cos(a) * 2.2, math.sin(a) * 2.2, seed, 5) * (j == 0) + 1.6 * j
            X.append((r * math.cos(a), 8 + r * math.sin(a), .20 + .12 * K.fbm(i * .2, j * .5, 3, 3)))
    K.mesh("prm", X, OK.grid(N, 12), g, None)
    for i in range(9):
        a = .15 + (PI - .3) * i / 8
        if abs(a - PI / 2) > .28:
            Q.tree((13.4 * math.cos(a), 8 + 13.4 * math.sin(a), .25), 2.6 + .5 * (i % 3), i)


def s_fall(S, T):
    """The edge of the pit in the evening sun: the canal arrives in full width and falls over the rim, down, down, past six terraces of brown earth into golden mist; far up on the edge two dots: a hat and a robot."""
    pit("gol38", 1.2)
    f = Fall(-1.7, 1.7, 18.4, .45, -13.0, s=1.5, drops=360)
    rv = river(1.75, (18.2, 34), .42)
    z, b = Q.ziad((-3.1, 16.9, .30), .2), Q.burghi()
    K.light("AREA", (-6, 3, 4), 1500, (1, .80, .46), 4, (0, 18, -5)).visible_glossy = False
    MI = [ball(K.pbr("g_mst%d" % (i % 3), (.80, .72, .48), .9, alpha=.10), None, (-3 + 1.1 * i, 15.8 + .8 * (i % 3), -12.4), (2.4, 1.8, 1.3)) for i in range(6)]

    def anim(t, lt, u):
        f.set(t)
        rv(t, -3 * t)
        for i, o in enumerate(MI):
            o.location.z = -12.2 + .4 * math.sin(.8 * t + i)
        zi(T, t, z, (.42, -.30, 1.35, 1., .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.5, brows=.8, blink=lt - 1.3)
        bu(T, t, lt, b, -4.1, 16.9, .4, z=.28, wide=1., look=(.7, -.4), brow=-.5, arms=(1.8, 1.8), blink=lt - 1.)
        k = ease(u)
        cam((lerp(-4.2, 1.6, k), lerp(5.2, 1.0, k), lerp(2.2, -5.4, k)), (lerp(-1.6, 0, k), 18, lerp(-.6, -6.6, k)), lerp(26, 20, k), roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_tall(S, T):
    """Beside the falling water a house grows out of the mist: sixteen lit storeys, a lift, washing on the lines; its roof ends exactly at the rim; Burghi on the roof nods: fits."""
    pit("gol38", 1.15, 4, 1.372, .24)
    f = Fall(.6, 3.6, 18.4, .45, -13.0, s=1.4, seed=4, drops=300)
    rv = river(1.55, (18.2, 34), .42)
    K.light("AREA", (-6, 3, 2), 1300, (1, .80, .46), 4, (-1, 17, -4)).visible_glossy = False
    H_ = K.empty("hse", (-2.0, 15.6, -20))
    H0 = .80
    w1, w2 = mat("g_hs0", (.62, .24, .060), .75, bump=.2, bscale=30), mat("g_hs1", (.74, .52, .22), .75, bump=.2, bscale=30)
    cr, gl = mat("g_cre", (.86, .78, .58), .7), glow("g_win", (1, .64, .22), 1.3)
    q = random.Random(3)
    for i in range(16):
        box(w1 if i % 2 else w2, H_, (0, 0, H0 * (i + .5)), (3.3, 2.0, H0 - .04), bevel=.01)
        box(cr, H_, (0, 0, H0 * (i + 1)), (3.42, 2.12, .05), bevel=0)
        for j in range(5):
            box(gl if q.random() < .7 else mat("g_wdk", (.05, .09, .05), .2, coat=.8), H_, (-1.28 + .64 * j, -1.01, H0 * (i + .52)), (.36, .03, .44), bevel=0)
        if i % 3 == 1:
            K.tube("wsh", [(-1.5, -1.35, H0 * (i + .75)), (1.5, -1.35, H0 * (i + .75))], .010, cr, H_)
            for j in range(5):
                box(mat("g_ws%d" % (j % 3), ((.70, .30, .040), (.20, .30, .08), (.86, .78, .58))[j % 3], .9), H_, (-1.1 + .55 * j, -1.35, H0 * (i + .75) - .17), (.26, .015, .30), bevel=0)
    b = Q.burghi()

    def anim(t, lt, u):
        f.set(t)
        rv(t, -3 * t)
        k = ease(seg(u, .02, .72))
        zz = lerp(-24, -12.45, k)
        H_.location.z = zz + .08 * math.sin(PI * seg(u, .72, .85))
        bu(T, t, lt, b, -2.0, 15.2, .15, z=zz + 16 * H0 + .04, wide=.9, look=(.8, -.2), brow=.5, nod=.20 * abs(math.sin(PI * 2 * seg(u, .74, 1.))), arms=(1.8, 2.3), blink=lt - 1.0)
        kk = ease(seg(u, 0, .85))
        cam((lerp(-1.0, .6, kk), lerp(3.0, 6.5, kk), lerp(-7.0, .6, kk)), (lerp(-.4, -.7, kk), 16, lerp(-8.4, -.5, kk)), lerp(19, 23, kk), roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_medal(S, T):
    """A podium: on step one a tall young waterfall with a gold medal, on two and three small old ones with moss beards; the young one has a birthday cake with three candles: three days old."""
    P.air("gol38", 1.05)
    key(1.1, (0, 3.2, 1.2))
    K.terrain("yrd", mat("g_bnk", (.150, .165, .050), .95, bump=.7, bscale=8, col2=(.27, .20, .080), cscale=1.2), (40, 24), 100, lambda x, y: .05 * K.fbm(x, y, 1, 3) + .35 * max(0, y + 2) * .2).location = (0, 10, 0)
    st = mat("g_pod", (.62, .20, .035), .5, coat=.4)
    F_ = []
    for i, (x, h, top) in enumerate(((0, .55, 3.1), (-1.25, .36, 1.55), (1.25, .24, 1.25))):
        box(st, None, (x, 3.6, h / 2), (1.2, 1.1, h), bevel=.02)
        U.number(str(i + 1), .30, GOLD(), None, (x, 3.04, h * .5))
        R.rock((x, 4.05, h + (top - h) / 2), (.50, .34, (top - h) / 2 + .1), i + 3, (.28, .19, .10), (.13, .17, .060))
        F_.append(Fall(x - .33, x + .33, 3.85, top, h + .02, 40, 40, 7 + i, 70, .32))
    import sea5 as Z5
    EY = []
    for (x, h, top) in ((0, .55, 3.1), (-1.25, .36, 1.55), (1.25, .24, 1.25)):
        e = K.empty("fey", (x, 3.52, top - .36))
        EY.append(Z5.eyes(e, .085, .12, -.02, 0))
    md = K.empty("mdl", (0, 3.20, 2.08))
    cyl(GOLD(), md, (0, -.02, -.12), .15, .035, (PI / 2, 0, 0), 60, .008)
    R_ = K.tube("rbn", [(-.26, .10, .42), (0, 0, .02), (.26, .10, .42)], .024, mat("g_rbn", (.60, .10, .020), .6), md)
    ck, fl = V.K.empty("cak", (.0, 2.55, 0)), []
    V.lathe("cke", [(0, 0), (.26, 0), (.27, .02), (.27, .20), (.25, .23), (0, .23)], mat("g_ck", (.52, .24, .070), .7), ck, n=70)
    V.lathe("cke", [(.0, .24), (.25, .235), (.275, .21), (.275, .15), (.262, .15)], mat("g_cre", (.86, .78, .58), .5, coat=.5), ck, n=70, wave=.10)
    for i in range(3):
        cyl(mat("g_cd%d" % i, ((.80, .30, .030), (.20, .33, .06), (.86, .56, .040))[i], .5), ck, (-.12 + .12 * i, 0, .31), .016, .16, n=20)
        o = ball(glow("g_flm", (1, .58, .14), 4.), ck, (-.12 + .12 * i, 0, .425), (.016, .016, .036))
        fl.append(o)
    z = Q.ziad((-2.35, 3.15, 0), .55)

    def anim(t, lt, u):
        for f in F_:
            f.set(t)
        for i, e in enumerate(EY):
            Z5.look(e, (.0, .6, -.6)[i], (-.5, .5, .5)[i], .085, (lt - .6 - .5 * i) % 2.4, (.8, .1, .1)[i])
        md.rotation_euler = (0, .15 * math.sin(3 * t), 0)
        md.location.z = 2.08 + 1.4 * (1 - ease(seg(lt, .3, .8)))
        for i, o in enumerate(fl):
            o.scale = (.016, .016, .036 * (1 + .25 * math.sin(17 * t + 2 * i)))
        ck.location.z = .02 + .10 * abs(math.sin(5 * t)) * (u > .6)
        zi(T, t, z, (.46, -.36, 1.32 + .05 * math.sin(6 * t), .9, .2), (-.30, -.19, .98, 1.05, .35), ease(seg(lt, .1, .5)), yaw=.45 - .65 * seg(u, .5, .65), brows=.8, blink=lt - 1.9)
        dolly(u, (1.5, -1.6, 1.0), (-.6, -1.35, 1.35), (-.10, 3.5, 1.45), (-.35, 3.5, 1.40), 21, (.05, -.05))
        return {}
    return anim


def cam_box():
    """An old wooden camera on a tripod, lens to +y."""
    E = K.empty("cmr", (0, 0, 0))
    box(O.WOOD(1), E, (0, 0, 1.12), (.34, .22, .30), bevel=.02)
    for i in range(4):
        box(mat("g_bel", (.20, .055, .020), .8), E, (0, .14 + .045 * i, 1.12), (.27 - .02 * i, .03, .24 - .02 * i), bevel=.004)
    cyl(O.BRASS(), E, (0, .36, 1.12), .065, .10, (PI / 2, 0, 0), 50, .008)
    ball(K.pbr("g_ln", (.16, .26, .10), .04, coat=1.), E, (0, .405, 1.12), (.050, .02, .050))
    for a in (0, 2.1, 4.2):
        K.tube("cmr", [(0, 0, .98), (.36 * math.cos(a + .5), .36 * math.sin(a + .5), 0)], .022, O.WOOD(0), E)
    return E


def s_pose(S, T):
    """Burghi before the thundering water: tries a pose, chin up, hand on hip, another one, a kiss... a wave of the hat; Ziad under the black... the green cloth of the camera holds up his thumb."""
    P.air("gol38", 1.15)
    L.key(1.2, (.2, 3.0, .9))
    f = Fall(-3.6, 4.0, 8.4, 5.4, -1.0, 90, 70, 6, 320, 1.1)
    K.terrain("ldg", mat("g_pit", (.32, .185, .075), .92, bump=1., bscale=3.5, col2=(.19, .115, .048), cscale=.9), (12, 6), 90, lambda x, y: .06 * K.fbm(x, y, 1, 4) - .8 * max(0, y - 2.2)).location = (0, 3.0, 0)
    for x in (-5.2, 5.4):
        R.rock((x, 8.6, 1.5), (2.0, 1.4, 4.6), int(x + 9), (.28, .165, .070), (.16, .17, .055))
    b = Q.burghi()
    c = cam_box()
    c.location = (-.95, 1.55, 0)
    c.rotation_euler.z = -.55
    z = Q.ziad((-1.25, 1.02, 0), PI - .55)

    def anim(t, lt, u):
        f.set(t)
        p = min(3, int(u * 4))
        A_ = ((2.5, .5), (.6, 2.6), (1.5, 1.5), (2.7, 2.7))
        a0, a1 = A_[max(0, p - 1)], A_[p]
        k = ease(min(1, (u * 4 - p) * 3))
        bu(T, t, lt, b, .45, 3.35, .15 + (.3, -.35, 0, .1)[p] * k, z=.02 + .10 * math.sin(PI * min(1, (u * 4 - p) * 3)), wide=(.3, .1, .8, .7)[p], look=(-.5, 0), brow=(.9, 1., .5, .9)[p], nod=(-.18, -.1, .05, -.12)[p], tilt=(.12, -.18, .0, .10)[p] * k, arms=(lerp(a0[0], a1[0], k), lerp(a0[1], a1[1], k)), blink=(lt - .8) % 1.6)
        zi(T, t, z, (.20, -.36, 1.25, .8, .3), (-.42, -.12, 1.62 if u > .4 else 1.1, 1.2, .2), 1, pitch=.12, lean=.08, brows=.5, blink=lt - 1.5)
        dolly(u, (-2.3, -.8, 1.25), (-.9, -.35, 1.45), (.05, 3.6, 1.15), (.20, 3.6, 1.05), 21, (-.05, .05))
        return {}
    return anim


def s_wet(S, T):
    """Flash! In the same moment a gust throws a bathtub of water over Burghi; when the light is gone, he stands there dripping in the same pose; Ziad fans a photo dry: on it, only a splash."""
    P.air("gol38", 1.15)
    L.key(1.2, (0, 2.8, .9))
    f = Fall(-3.6, 4.0, 8.4, 5.4, -1.0, 90, 70, 6, 320, 1.1)
    K.terrain("ldg", mat("g_pit", (.32, .185, .075), .92, bump=1., bscale=3.5, col2=(.19, .115, .048), cscale=.9), (12, 6), 90, lambda x, y: .06 * K.fbm(x, y, 1, 4) - .8 * max(0, y - 2.2)).location = (0, 3.0, 0)
    b = Q.burghi()
    z = Q.ziad((-.85, 2.55, 0), .15)
    fs = K.light("POINT", (-1.0, .8, 1.5), 0, (1, .92, .74), .2)
    sp = [U.spray(260, 40 + i) for i in range(2)]
    dr = W.Dots(60, (.72, .82, .50), .3, "g_dr")
    q = np.random.default_rng(4).random((60, 4))
    ph = K.empty("pho", (0, 0, 0))
    box(mat("g_cre", (.86, .78, .58), .6), ph, (0, 0, 0), (.26, .008, .30), bevel=.002)
    box(mat("g_phd", (.10, .17, .075), .4), ph, (0, -.006, .02), (.22, .006, .21), bevel=0)
    for i in range(9):
        ball(mat("g_foa", (.86, .82, .62), .7), ph, (.055 * math.cos(2.4 * i) * (i / 9 + .3), -.010, .02 + .055 * math.sin(2.4 * i) * (i / 9 + .3)), (.020, .003, .026))

    def anim(t, lt, u):
        f.set(t)
        fs.data.energy = 900 * math.exp(-16 * max(0, lt - .18)) * (lt > .18)
        for i, g in enumerate(sp):
            g(lt - .22 - .08 * i, (1.35, 3.2, 1.1), 2.6, 1.5, (-1.7, -.4), r=.055)
        w = seg(lt, .4, .6)
        bu(T, t, lt, b, .72, 3.0, .10, z=.02, wide=.9 * w + .2, look=(0, .0), brow=.9 - 1.2 * w, tilt=.10 + .02 * math.sin(30 * t) * w, arms=(2.7 - .5 * w, 2.7 - .9 * w), blink=(lt - .55) % 1.3)
        v = (q[:, 0] + 1.2 * t) % 1
        dr.set(np.column_stack([.72 + .75 * (q[:, 1] - .5), 2.72 + .3 * q[:, 2], 1.05 - 1.05 * v * v]), .013 * (.4 + q[:, 3]) * w)
        fl = math.sin(16 * t)
        zi(T, t, z, (.26, -.48, 1.38 + .02 * fl, .9, .4), (-.30, -.19, .98, 1.05, .35), ease(seg(lt, .4, .8)), yaw=.38 * seg(u, .3, .45), pitch=.05, brows=.8, blink=lt - 1.2)
        ph.location, ph.rotation_euler = (-.85 + .30, 2.55 - .60, 1.50 + .02 * fl), (.1, .35 * fl, .1)
        ph.scale = (ease(seg(lt, .5, .8)) + .001,) * 3
        dolly(u, (.6, -.8, 1.15), (.05, -.35, 1.25), (0, 2.8, 1.12), (-.02, 2.8, 1.20), 22, (.04, -.04))
        return {}
    return anim


def s_sweat(S, T):
    """Burghi wrings out his hat like a towel: a whole jug of water runs out, then a small fish; it looks at him; he puts the hat back on with dignity."""
    P.air("gol38", 1.1)
    L.key(1.15, (0, 2.6, .8))
    f = Fall(-3.6, 4.0, 9.4, 5.4, -1.0, 90, 70, 6, 200, 1.1)
    K.terrain("ldg", mat("g_pit", (.32, .185, .075), .92, bump=1., bscale=3.5, col2=(.19, .115, .048), cscale=.9), (12, 6), 90, lambda x, y: .06 * K.fbm(x, y, 1, 4) - .8 * max(0, y - 2.2)).location = (0, 3.0, 0)
    b = Q.burghi(True, "none")
    n = 40
    hv = []
    m = mat("g_bkt", (.215, .225, .075), .9, bump=.6, bscale=55)
    ht = K.mesh("wrg", [(0, 0, 0)] * (n * 30), [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(29) for i in range(n)], m, None)
    D = W.Dots(150, (.62, .76, .42), .25, "g_wr")
    q = np.random.default_rng(5).random((150, 4))
    fi = K.empty("fsh", (0, 0, 0))
    ball(mat("g_fs1", (.78, .42, .060), .3, coat=.9), fi, (0, 0, 0), (.095, .040, .055))
    K.mesh("fsh", [(-.08, 0, 0), (-.17, 0, .06), (-.14, 0, 0), (-.17, 0, -.06)], [(0, 1, 2, 3)], mat("g_fs1", (.78, .42, .060), .3, coat=.9), fi).modifiers.new("s", "SOLIDIFY").thickness = .01
    for s in (-1, 1):
        ball(mat("g_cre", (.86, .78, .58), .5), fi, (.055, s * .032, .016), .019)
        ball(mat("g_ink", (.012, .040, .026), .5), fi, (.062, s * .047, .017), .009)

    def anim(t, lt, u):
        f.set(t)
        tw = ease(seg(lt, .1, 1.1))
        bu(T, t, lt, b, .0, 2.75, 0, z=.02, wide=.35, look=(.0, -.5 + .5 * seg(u, .75, .85)), brow=lerp(-.3, .9, seg(u, .75, .85)), nod=.10 * (1 - seg(u, .75, .85)), tilt=.05, arms=(1.55 + .15 * tw, 1.55 + .15 * tw), blink=lt - 2.0)
        a, c = Q.hand(b, -1, (0, -.03, -.10)), Q.hand(b, 1, (0, -.03, -.10))
        v = []
        for j in range(30):
            w_ = j / 29
            p = a.lerp(c, w_) + Vector((0, -.06, -.03 * math.sin(PI * w_)))
            r = .075 * (.55 + .8 * abs(w_ - .5) * 2 * .8) * (1 + .25 * (1 - tw))
            for i in range(n):
                an = 2 * PI * i / n
                rr = r * (1 + .28 * math.sin(4 * an + 7 * tw * w_ * PI))
                v.append((p[0], p[1] + rr * math.cos(an), p[2] + rr * math.sin(an)))
        A.put(ht, np.array(v))
        g = (q[:, 0] + 1.7 * t) % 1
        md = (a + c) / 2
        on = (seg(lt, .2, .4) - .85 * seg(u, .6, .75))
        D.set(np.column_stack([md[0] + .30 * (q[:, 1] - .5) * (.4 + .6 * q[:, 3]), md[1] - .06 + .04 * (q[:, 2] - .5), md[2] - .08 - (md[2] - .1) * g * g]), .022 * (.35 + q[:, 3]) * on)
        k = max(0, lt - .62 * (lt / max(u, .01)))
        zz = max(.06, md[2] - .1 - 4.9 * k * k)
        fi.location = (md[0] + .05, md[1] - .10, zz + (.10 * abs(math.sin(9 * t)) if zz <= .06 else 0) if k > 0 else -9)
        fi.rotation_euler = (.6 * math.sin(14 * t) * (zz <= .06), 1.3 * (zz > .06), .3)
        dolly(u, (-.45, -.25, .95), (.20, .15, .82), (0, 2.6, .78), (0, 2.6, .70), 24, (-.04, .04))
        return {}
    return anim
