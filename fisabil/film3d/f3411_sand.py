"""FILM 34, scene 11: the third fighter.

Lines: 0 Z there was a third fighter: big... and silent | 1 B and where is this fighter? I see nobody! | 2 Z you are standing on it | 3 B I stand on the sand... oh my! the sand! | 4 Z the rain made the dune heavier and heavier, then all of it comes down at once | 5 B Velo! Proto! leave the fight and run! | 6 Z they did not run: each held the other | 7 Z then the whole place went silent | 8 B so... the sand won"""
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
    import gobi as Y
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(4, 4, "AMNH")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_third)), dict(t0=w(1) - .3, f=live(s_where)), dict(t0=w(2) - .3, f=live(s_face)), dict(t0=w(3) - .3, f=live(s_ohmy)),
            dict(t0=w(4) - .4, f=live(s_rain)), dict(t0=g(4, .62), f=live(s_slide)), dict(t0=w(5) - .4, f=live(s_run)), dict(t0=w(6) - .4, f=live(s_held)),
            dict(t0=w(7) - .9, f=live(s_silent)), dict(t0=w(8) - .4, f=live(s_won))]


def storm(k=1.):
    P.air("strm34", k)
    K.light("AREA", (-2.8, -.8, 2.8), 78, (1, .60, .20), 1.2, (0, 2.4, .7)).visible_glossy = False
    K.light("AREA", (2.8, .8, 2.0), 46, (.42, 1, .72), 1.2, (0, 2.4, .7)).visible_glossy = False


def pair(kind="live", c=(0, 2.45, 0), a=1.35, s=1.):
    R, Q = Y.Raptor(kind=kind, s=s), Y.Proto(c, a, s, kind)
    Y.locked(R, Q, 0., 1.)
    return R, Q


class Face:
    """The dune as somebody: a slope with a brow, a nose, a long mouth, two eyes under lids of sand. set(open right, open left, t, look, breath)."""

    def __init__(self, y=6., H_=6.4, w=15):
        n, m = 240, 170
        self.x, self.v = np.meshgrid(np.linspace(-w, w, n), np.linspace(0, 1, m))
        x, v = self.x, self.v
        self.y = y + 9 * v + .5 * np.sin(.33 * x)
        z = H_ * v ** .92 * (1 - .0016 * x ** 2) + .16 * CO.noise(x * .5, v * 5, 3)
        b = lambda cx, cv, sx, sv: np.exp(-((x - cx) / sx) ** 2 - ((v - cv) / sv) ** 2)      # noqa: E731
        z = z + 1.3 * b(0, .42, .42, .13) + .50 * b(0, .33, .75, .05)                          # the nose
        for q in (-1, 1):
            br = np.exp(-((v - .640 + .010 * (x * q - 2.1) ** 2) / .030) ** 2) * np.exp(-((x * q - 2.1) / 1.5) ** 4)
            z = z + .95 * br - .50 * b(q * 2.05, .53, 1.0, .055) + .32 * b(q * 3.0, .33, 1.2, .09)
        mo = np.exp(-((v - .205 - .006 * x ** 2) / .012) ** 2) * np.exp(-(x / 2.3) ** 6)
        self.z = z - .75 * mo + .14 * np.exp(-((v - .165 - .006 * x ** 2) / .022) ** 2) * np.exp(-(x / 2.) ** 6)
        self.o = K.mesh("fce", np.stack([x, self.y, self.z], -1).reshape(-1, 3), OK.grid(n, m), Y.SANDM(0))
        gx, gy = np.meshgrid(np.linspace(-26, 26, 90), np.linspace(-9, y + 2.4, 60))
        K.mesh("fgr", np.stack([gx, gy, .16 + .10 * np.sin(.5 * gx + .7 * gy) + .012 * np.sin(8 * gy + gx) + .9 * np.clip((gy - y) / 2.4, 0, 1) ** 2 - .3 * np.clip((y - gy) / 6, 0, 1)], -1).reshape(-1, 3), OK.grid(90, 60), Y.SANDM(0))
        K.light("AREA", (-9, y - 1.5, 7.), 900, (1, .56, .16), 2., (0, y + 4, 2.5)).visible_glossy = False
        self.E = []
        for q in (-1, 1):
            i = int((q * 2.05 + w) / (2 * w) * (n - 1))
            j = int(.545 * (m - 1))
            p = (q * 2.05, float(self.y[j, i]) + .05, float(self.z[j, i]) + .05)
            e = K.empty("fey", p)
            e.rotation_euler.x = -.35
            ball(K.pbr("w_few", (.80, .58, .28), .25, coat=.8), e, (0, 0, 0), .62)
            ir = K.empty("fir", (0, 0, 0), e)
            ball(K.pbr("w_fei", (.95, .42, .02), .1, coat=1., emit=(.95, .40, .02), es=.5), ir, (0, -.50, 0), (.27, .16, .27))
            ball(mat("w_pp", (.004, .003, .002), .05, coat=1.), ir, (0, -.62, 0), (.12, .07, .12))
            ld = []
            for s in (-1, 1):
                h = K.empty("fld", (0, 0, 0), e)
                o = K.prim("uv_sphere", "fld", Y.SANDM(0), h, loc=(0, 0, 0), scale=(.70, .70, .70), segments=60, ring_count=40)
                K.keep(o, lambda c: c.z > .0)
                ld.append((h, s))
            self.E.append((ir, ld))

    def set(self, a, b, look=(0, 0), k=0.):
        for (ir, ld), op in zip(self.E, (a, b)):
            ir.rotation_euler = (-look[1], 0, look[0])
            for h, s in ld:                                                  # upper lid comes down over the front, lower lid stays low
                h.rotation_euler.x = lerp(1.50, .25, op) if s > 0 else lerp(1.75, 3.35, op)
        self.o.scale.z = 1 + .012 * k


def s_third(S, T):
    """There was a third fighter, big and silent: from the two locked ones the look goes up and up: behind them stands a dune as high as a house, the wind smokes from its crest."""
    storm()
    R, Q = pair(c=(-.1, 2.6, 0))
    F = Y.Fall(H_=13., y1=17)
    F.set(0, 0)
    z = Y.ziad((1.35, 1.75, 0), .35)
    D = W.Dots(700, (.86, .46, .14), .25, "smk")
    r = np.random.default_rng(3).random((700, 4))

    def anim(t, lt, u):
        Y.locked(R, Q, t, 1., .3)
        f = (r[:, 0] + .35 * t) % 1
        D.set(np.stack([(r[:, 1] - .5) * 26 + 3.5 * f, 17.2 - 1.5 * f, 12.6 + 1.2 * f * r[:, 2] + .25 * np.sin(9 * r[:, 1] + 4 * f)], -1), (.02 + .05 * r[:, 3]) * (1 - f))
        k = ease(seg(u, .35, .95))
        zi(T, t, z, RL, RR, 1, yaw=lerp(.5, .15, k), pitch=lerp(.25, -.45, k), brows=.5 * k, blink=lt - .8)
        dolly(u, (.55, -1.3, .75), (.35, -1.9, .85), (.1, 2.6, .55), (.2, 8, 4.4), 19, (-.05, .03))
        return {}
    return anim


def s_where(S, T):
    """And where is this fighter? I see nobody! Burghi on the very top of a crest with a long brass spy glass turns round and round; the sky is empty; under the wheel a wrinkle of sand moves a little."""
    storm()
    Y.dunes("strm34", 1., 4, flat=2)
    n = 150
    a, q = np.meshgrid(np.linspace(-6, 6, n), np.linspace(-1, 1, 50))
    K.mesh("crs", np.stack([a, 2.4 + 1.5 * q, (.95 - .035 * a ** 2) * np.exp(-(np.abs(q) / .62) ** 1.6) - .15], -1).reshape(-1, 3), OK.grid(n, 50), Y.SANDM(0))
    b = Y.burghi()
    sg = K.empty("spy", (0, 0, 0))
    for i in range(3):
        cyl(U.GOLD() if i % 2 == 0 else Y.ORANGE(), sg, (0, -.10 - .20 * i, 0), .075 - .016 * (2 - i), .22, (PI / 2, 0, 0))
    cyl(mat("w_ln", (.006, .030, .025), .03, coat=1.), sg, (0, -.615, 0), .066, .004, (PI / 2, 0, 0))

    def anim(t, lt, u):
        a_ = .9 * math.sin(3.2 * t)
        bu(T, t, lt, b, 0, 2.35, a_, z=.80, look=(0, .1 * math.sin(5 * t)), wide=1.2, brow=-.3, tilt=.05 * math.sin(6 * t), arms=(2.2, 2.4), blink=9)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_head"].matrix_world.translation
        sg.location = (h.x + .30 * math.sin(a_) - .11 * math.cos(a_), h.y - .30 * math.cos(a_) - .11 * math.sin(a_), h.z + .13)
        sg.rotation_euler = (.06 * math.sin(5 * t), 0, a_)
        dolly(u, (-1.1, -1.1, 1.35), (.3, -1.25, 1.55), (.0, 2.3, 1.55), (.0, 2.3, 1.60), 21, (.05, -.05))
        return {}
    return anim


def s_face(S, T):
    """You are standing on it: far away: Burghi is a dot on the forehead of a sleeping giant of sand: brow, nose, long mouth; one eye opens."""
    storm(.9)
    F = Face()
    b = Y.burghi()
    b.scale = (1., 1., 1.)

    def anim(t, lt, u):
        k = ease(seg(u, .35, .60))
        F.set(k * .9, .0, (.10, .30), math.sin(2 * t))
        bu(T, t, lt, b, .35, 13.1, .5 * math.sin(3 * t), z=5.15, look=(0, .2), wide=1.2, arms=(2., 2.), blink=9)
        dolly(u, (-.8, -.6, 2.6), (.2, -3.0, 2.2), (.0, 9, 3.4), (.0, 9, 3.2), 24, (-.04, .03))
        return {}
    return anim


def s_ohmy(S, T):
    """I stand on the sand... oh my, the sand! Burghi looks at the wheel: it sinks; jumps up on the own hat; behind the back two huge eyes are open and look at them."""
    storm(.9)
    F = Face(y=3.4)
    b = Y.burghi()

    def anim(t, lt, u):
        k = seg(u, .45, .56)
        F.set(.8, .8, (-.05, -.40 - .06 * math.sin(3 * t)), math.sin(2 * t))
        j = abs(math.sin(11 * t)) * (u > .56)
        bu(T, t, lt, b, .02, 1.7, 0, z=lerp(-.02 - .10 * seg(u, .1, .45), .22, k) + .20 * j, look=(0, lerp(-.75, .0, k)), wide=1.35, brow=.9, nod=.25 * (1 - k), tilt=.10 * math.sin(11 * t) * k, arms=(1.2 + 1.5 * k, 1.2 + 1.5 * k), blink=9)
        dolly(u, (.7, -2.1, 1.0), (.0, -3.0, 1.55), (.02, 2.2, 1.0), (.0, 5, 2.4), 22, (-.05, .04))
        return {}
    return anim


def s_rain(S, T):
    """The rain made the dune heavier and heavier: the dune cut open like a cake: honey layers; rain falls; a dark wet front goes down layer by layer; the slope leans, a crack opens at the foot."""
    P.air("strm34", .8)
    K.light("AREA", (-2.6, -1.4, 3.0), 150, (1, .76, .46), 1.2, (0, 3, 1)).visible_glossy = False
    K.light("AREA", (2.8, .2, 2.4), 60, (.42, 1, .72), 1.2, (0, 3, 1)).visible_glossy = False
    box(O.WOOD(1), None, (0, 3.4, -.06), (6.4, 3.2, .12))
    n, m = 200, 60
    a, v = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m))
    top = lambda s: .10 + 2.15 * np.clip(s / .68, 0, 1) ** 1.5 * (s < .68) + (.10 + 2.15 * np.clip(1 - (s - .68) / .30, 0, 1) ** .95 - .10) * (s >= .68)       # noqa: E731
    X, H0 = lerp(-2.7, 2.7, a), top(a)
    J_ = K.mesh("cut", np.stack([X, 0 * X + 2.4, H0 * v], -1).reshape(-1, 3), OK.grid(n, m), Y.J.skin("w_cut", .85, .6, 40., .0, .0))
    J_.data.color_attributes.new("c", "FLOAT_COLOR", "POINT")
    b, w = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, 40))
    K.mesh("bak", np.stack([lerp(-2.7, 2.7, b), 2.4 + 2.2 * w, top(b)], -1).reshape(-1, 3), OK.grid(n, 40), Y.SANDM(0))
    RN = U.rain(420, ((-3, 3), (1.6, 4.4), (0, 4.6)), 2, .12)
    c1, c2, wt = np.array((.72, .37, .10)), np.array((.86, .56, .22)), np.array((.17, .065, .016))
    st = (.5 + .5 * np.sin(38 * (H0 * v - .42 * X) + 1.5 * CO.noise(X * 1.5, H0 * v * 2, 3)))[..., None] ** 1.5
    wob = CO.noise(X * 2.2, 0 * X + 3, 3) * .16

    def anim(t, lt, u):
        RN(t)
        d = lerp(-.1, 1.75, ease(u)) + wob
        k = np.clip((d - (H0 - H0 * v)) / .10, 0, 1)[..., None]
        c = (c1 * (1 - st) + c2 * st) * (1 - k) + (wt * (.8 + .5 * st)) * k
        J_.data.color_attributes["c"].data.foreach_set("color", np.c_[c.reshape(-1, 3), np.ones(n * m)].astype(np.float32).ravel())
        J_.data.update()
        dolly(u, (-1.0, -2.2, 1.9), (.15, -1.75, 1.45), (.0, 3, 1.05), (.20, 3, 1.05), 21, (-.06, .05))
        return {}
    return anim


def s_slide(S, T):
    """Then all of it comes down at once: the whole wall lets go: a wave of sand rolls towards us, dust before it."""
    storm()
    F = Y.Fall(H_=8., y1=15, deep=1.2)

    def anim(t, lt, u):
        k = .12 + .46 * ease(u)
        F.set(k, t)
        s = .02 * u
        dolly(u, (-1.4 + s * math.sin(47 * t), -1.6, .8), (.3 + s * math.sin(41 * t), -2.6, .9), (.0, 9, 3.0), (.0, 6, 1.9), 20, (.06, -.06))
        return {}
    return anim


def s_run(S, T):
    """Leave the fight and run! Burghi rolls towards us as fast as the wheel can, waves, looks back; behind the whole horizon is a wave of sand, a tent peg, a kettle fly on it."""
    storm()
    F = Y.Fall(H_=7., y1=15, deep=1.2, seed=5)
    b = Y.burghi()
    kt = Y.kettle()

    def anim(t, lt, u):
        F.set(.08 + .27 * u, t)
        y = lerp(5.2, 1.9, u)
        x = .45 * math.sin(4 * t)
        bu(T, t, lt, b, x, y, .25 * math.cos(4 * t), z=.05 + .08 * abs(math.sin(12 * t)), look=(.6 * math.sin(3 * t), .1), wide=1.4, brow=.95, tilt=-.16 * math.cos(4 * t), nod=-.05, arms=(2.6 + .4 * math.sin(15 * t), 2.6 - .4 * math.sin(15 * t)), blink=9)
        E = kt[0] if isinstance(kt, tuple) else kt
        E.location, E.rotation_euler = (-1.15 + .3 * u, y + 1.4, 1.5 + .4 * math.sin(6 * t)), (5 * t, 3 * t, 0)
        s = .02
        dolly(u, (-.7 + s * math.sin(47 * t), -2.0, .55), (.35 + s * math.sin(43 * t), -2.1, .75), (x * .5, 3.5, 1.05), (x * .4, 2.5, 1.0), 21, (-.08, .08))
        return {}
    return anim


def s_held(S, T):
    """They did not run: each held the other: near: the beak on the arm, the claw at the neck; the light on them goes out: the shadow of the wave climbs over them; both eyes turn up."""
    P.air("strm34", .8)
    F = Y.Fall(H_=8., y1=15, deep=1.2, seed=3)
    R, Q = pair()
    kl = K.light("AREA", (-2.0, -.6, 2.6), 80, (1, .60, .20), .8, (.3, 2.3, .5))
    kl.visible_glossy = False
    K.light("AREA", (2.6, .4, 1.4), 26, (.42, 1, .72), .8, (.3, 2.3, .5)).visible_glossy = False
    G1 = Y.grains(300, 4, es=.4)

    def anim(t, lt, u):
        F.set(.28 + .20 * u, t)
        Y.locked(R, Q, t, 1., .6)
        Q.set(t, crouch=.09, look=(.10 + .25 * seg(u, .5, .8), .16 + .10 * seg(u, .5, .8)), jaw=.17, lid=.25 * seg(u, .8, 1.), pitch=.06)
        kl.data.energy = lerp(80, 8, ease(seg(u, .35, .95)))
        G1(t, .9, 7, ((-3, 3), (1.4, 5), (.02, 1.2)))
        s = .012 * u
        dolly(u, (1.35 + s * math.sin(40 * t), -.15, .80), (.95 + s * math.sin(37 * t), .20, .62), (.30, 2.4, .60), (.55, 2.4, .55), 24, (-.05, .05))
        return {}
    return anim


def s_silent(S, T):
    """Then the whole place went silent: the last edge of the frill and a feather look out of the smooth sand; grains run down, the edge is gone; the dust goes, the evening star comes."""
    P.air("nit34", 1.)
    O.stars(300, big=.35)(0)
    n = 160
    a, b = np.meshgrid(np.linspace(-7, 7, n), np.linspace(0, 1, 120))
    y = -1.5 + 12 * b
    z0 = .14 * np.sin(.6 * a + .4 * y) + .012 * np.sin(9 * y + 2 * a) + 1.4 * np.clip((y - 4) / 7, 0, 1) ** 1.6
    o = K.mesh("smo", np.zeros((n * 120, 3)), OK.grid(n, 120), Y.SANDM(1))
    K.light("AREA", (-2.2, -.4, 2.0), 80, (1, .74, .42), .8, (0, 2.4, .1)).visible_glossy = False
    Q = Y.Proto((-.35, 2.9, -.62), 1.0)
    Q.set(0., look=(.1, .30), breathe=0)
    fe = P.feather(.42, .07, "dark", None, (.85, 2.05, -.05), (1.0, .3, -.4))[0]
    D = W.Dots(420, (.86, .60, .30), .2, "dsl")
    r = np.random.default_rng(3).random((420, 4))

    def anim(t, lt, u):
        k = ease(seg(u, .15, .75))
        h = z0 + (.10 + .62 * k) * np.exp(-((a - .1) / 1.5) ** 2 - ((y - 2.7) / 1.1) ** 2)
        A.put(o, np.stack([a, y, h - .05], -1).reshape(-1, 3))
        fe.rotation_euler.z = -.4 + .08 * math.sin(5 * t) * (1 - k)
        D.set(np.stack([(r[:, 0] - .5) * 6, 1 + 4 * r[:, 1], .15 + 1.8 * r[:, 2] * (1 - .6 * u) + .1 * np.sin(t + 9 * r[:, 3])], -1), .010 * r[:, 3] * (1 - ease(u)))
        dolly(u, (-.9, -1.1, .75), (-.25, -1.5, 1.15), (.0, 2.7, .55), (.0, 4, .95), 22, (-.04, .03))
        return {}
    return anim


def s_won(S, T):
    """So... the sand won: moonlight; Burghi has taken the hat off; hangs the gold medal on a small stick in the smooth sand; bows the head."""
    Y.dunes("nit34", 1., 8)
    O.stars(300, big=.35)(0)
    K.light("AREA", (-1.8, -.4, 2.2), 70, (1, .74, .42), .8, (0, 2.1, .5)).visible_glossy = False
    b = Y.burghi(hat=False)
    ht = K.empty("hat2", (0, 0, 0))
    V.lathe("hat2", [(0, .16), (.12, .155), (.17, .11), (.18, .03), (.30, .0), (.31, -.012), (.18, .0), (0, .0)], Y.ORANGE(), ht, n=70)
    cyl(O.WOOD(0), None, (-.42, 1.75, .28), .016, .60)
    cyl(O.WOOD(0), None, (-.42, 1.75, .55), .012, .22, (0, PI / 2, 0))
    md = Y.medal(None, 1.05)

    def anim(t, lt, u):
        k = ease(seg(u, .12, .40))
        bu(T, t, lt, b, .42, 2.0, -.45, z=.02, look=(-.35, -.35 * k), wide=.9, brow=.95, tilt=-.08, nod=.22 * seg(u, .5, .7), arms=(1.9 - .8 * k, 1.0), blink=lt - 1.)
        md.location, md.rotation_euler = (lerp(.05, -.42, k), lerp(1.55, 1.715, k), lerp(.95, .56, k) + .15 * math.sin(PI * k)), (0, .35 * math.sin(6 * t) * math.exp(-4 * max(0, u - .4)) * (u > .4), 0)
        ht.location, ht.rotation_euler = (.78, 1.68, .55), (.9, .2, 0)
        dolly(u, (-.75, -.85, .85), (-.05, -1.5, 1.05), (.05, 2.0, .68), (.05, 2.4, .85), 22, (.04, -.03))
        return {}
    return anim
