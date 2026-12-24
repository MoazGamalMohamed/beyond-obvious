"""FILM 34, scene 12: fifteen lanterns.

Lines: 0 Z and at the very same place, years later, they found a nest in the sand | 1 B and what was in it? eggs? | 2 Z fifteen little ones, all like Proto | 3 B fifteen?! a crowded house! | 4 Z they were not born on that day, they were a little bigger | 5 Z so maybe there was somebody who cared for them | 6 B and what happened to them? | 7 Z a sand storm came... and they did not come out | 8 B was... was Proto their father? | 9 Z nobody knows | 10 B I will leave fifteen lanterns for them"""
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
SOURCES = [(0, 0, "University of Rhode Island"), (2, 2, "Smithsonian"), (5, 5, "University of Rhode Island"), (7, 7, "Smithsonian")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_find)), dict(t0=w(1) - .3, f=live(s_dive)), dict(t0=w(2) - .3, f=live(s_fifteen)), dict(t0=w(3) - .5, f=live(s_crowd)),
            dict(t0=w(4) - .3, f=live(s_ruler)), dict(t0=w(5) - .3, f=live(s_carer)), dict(t0=w(6) - .3, f=live(s_quiet)), dict(t0=w(7) - .5, f=live(s_sand)),
            dict(t0=w(8) - .6, f=live(s_father)), dict(t0=w(9) - .3, f=live(s_nobody)), dict(t0=w(10) - .5, f=live(s_lanterns))]


class Herd:
    """Many little Protos from few: k of them are posed, the others are their doubles (shared meshes). place(i, loc, rot, s); follow() copies the poses."""

    def __init__(self, n=15, k=3, kind="live"):
        self.P = [Y.Proto((0, 0, -20), 0, 1., kind) for _ in range(k)]
        self.k, self.C = k, []
        for i in range(n):
            mp = []

            def dup(o, par):
                c = o.copy()
                bpy.context.scene.collection.objects.link(c)
                c.parent = par
                mp.append((o, c))
                for ch in o.children:
                    dup(ch, c)
                return c
            self.C.append((dup(self.P[i % k].E, None), mp))

    def place(self, i, loc, rot=0., s=.2, tilt=0.):
        e = self.C[i][0]
        e.location, e.rotation_euler, e.scale = loc, (tilt, 0, rot), (s,) * 3

    def follow(self):
        for e, mp in self.C:
            for o, c in mp[1:]:
                if o.type == "EMPTY":
                    c.location, c.rotation_euler, c.scale = o.location, o.rotation_euler, o.scale


def bowl(c=(0, 2.1, 0), r=.85, m=0):
    """A round hollow in the sand with a soft rim, .16 deep. Returns set(fill 0..1)."""
    a, q = np.meshgrid(np.linspace(0, 2 * PI, 140), np.linspace(0, 1, 60))
    x, y = c[0] + r * 1.7 * q * np.cos(a), c[1] + r * 1.7 * q * np.sin(a)
    n = CO.noise(x * 2.5, y * 2.5, 3)
    o = K.mesh("bwl", np.zeros((140 * 60, 3)), OK.grid(140, 60), Y.SANDM(m))
    q_ = q * 1.7

    def f(fill=0.):
        z = .20 * np.exp(-((q_ - 1.08) / .22) ** 2) + .03 + .28 * fill * np.exp(-(q_ / .9) ** 4) - .12 * np.clip(q_ - 1.35, 0, 1) + .02 * n
        A.put(o, np.stack([x, y, c[2] + z], -1).reshape(-1, 3))
    f(0.)
    return f


def ringpos(i, n=15, r=.50):
    """Where the little ones lie: ten outside, five inside, all look the same way round."""
    if i < 10:
        a, k = 2 * PI * i / 10, r
    else:
        a, k = 2 * PI * (i - 10) / 5 + .3, r * .42
    return k * math.cos(a), k * math.sin(a), a + PI


def s_find(S, T):
    """At the very same place, years later, a nest in the sand: a soft gold dawn; Ziad's hand goes over the sand like over a tablecloth: under it a round rim appears."""
    Y.dunes("dwn34", 1., 5)
    Y.key(1.2, (0, 2, .5))
    z = Y.ziad((-1.25, 2.3, -.38), 1.0)
    f = bowl((.25, 2.1, 0))
    n = 150
    a, q = np.meshgrid(np.linspace(0, 2 * PI, 100), np.linspace(0, 1, 60))
    x, y = .25 + 1.35 * q * np.cos(a), 2.1 + 1.30 * q * np.sin(a)
    cv = K.mesh("cov", np.zeros((100 * 60, 3)), OK.grid(100, 60), Y.SANDM(0))
    D = W.Dots(n, (1, .66, .28), .4, "fnd")
    r = np.random.default_rng(3).random((n, 4))

    def anim(t, lt, u):
        k = lerp(-1.25, 1.5, ease(seg(u, .15, .85)))                         # the wiping hand
        d = np.clip((x - .25 - k) / .35 + .5, 0, 1)
        A.put(cv, np.stack([x + .10 * (1 - d) * d, y, .275 * d * (1 - q ** 6) - .10 * (1 - d) + .16 * d * (1 - d) - .06 * q ** 6], -1).reshape(-1, 3))
        s = math.sin(5 * t)
        zi(T, t, z, RL, (-.12 + .10 * s, -.55, .82, .0, .2), 1, yaw=.10, pitch=.42, lean=.30, brows=.4, blink=lt - 1.6)
        p = (r[:, 0] + .8 * t) % 1
        D.set(np.stack([.25 + k + .1 + .5 * p, 2.1 + 1.6 * (r[:, 1] - .5), .25 + .5 * p * (1 - p) * r[:, 2]], -1), .008 * r[:, 3] * (.15 < u < .85))
        dolly(u, (1.35, -1.0, 1.35), (.45, -.65, 1.45), (-.1, 2.1, .45), (.0, 2.1, .35), 22, (-.05, .04))
        return {}
    return anim


def s_dive(S, T):
    """And what was in it? eggs? Burghi stands on the head in the bowl, the wheel spins in the air; pulls the head out, the hat full of sand."""
    Y.dunes("dwn34", 1., 5)
    Y.key(1.2, (0, 2, .7))
    bowl((0, 2.1, 0))
    b = Y.burghi()

    def anim(t, lt, u):
        s = math.sin(9 * t)
        bu(T, t, lt, b, .0, 2.1, .2 * math.sin(3 * t), z=0, look=(0, 0), wide=1.2, brow=.5, tilt=0, arms=(1.8 + .4 * s, 1.8 - .4 * s), blink=lt - .7)
        b.rotation_euler = (PI - .25 * math.sin(3 * t), .10 * s, .5)
        b.location = (.0, 2.1, 1.28 + .03 * s)
        dolly(u, (-.75, -1.05, .55), (.25, -.95, .75), (.0, 2.1, .72), (.0, 2.1, .78), 21, (.05, -.05))
        return {}
    return anim


def s_fifteen(S, T):
    """Fifteen little ones, all like Proto: from above the nest turns slowly: a wreath of small bodies, side by side, one yawns, one lays its head on another."""
    Y.dunes("dwn34", 1., 5)
    Y.key(1.1, (0, 2, .3))
    bowl((0, 2.1, 0), .92)
    H_ = Herd(15, 3)

    def anim(t, lt, u):
        for j, P_ in enumerate(H_.P):
            P_.set(t + 2.1 * j, look=(.20 * math.sin(1.3 * t + j), -.10 + .15 * math.sin(t + 2 * j)), jaw=.05 + .45 * math.sin(PI * seg(u, .3 + .2 * j, .5 + .2 * j)), lid=(.1, .75, .3)[j], crouch=.16, breathe=1.3, chew=0.)
        H_.follow()
        for i in range(15):
            x, y, a = ringpos(i)
            H_.place(i, (x, 2.1 + y, .02), a + PI / 2 + .35, .25 if i < 10 else .22)
        a = .5 * u
        dolly(u, (-.9, .2, 2.0), (.55, .35, 2.35), (0, 2.05, .1), (0, 2.1, .1), 26, (-.12, .12))
        return {}
    return anim


def s_crowd(S, T):
    """Fifteen?! a crowded house! Burghi in the tent under a heap of little ones: one on the hat, one on each arm, some climb, one chews the sash; Burghi's eyes look for help."""
    d = Y.inside()
    b = Y.burghi()
    H_ = Herd(11, 3)

    def anim(t, lt, u):
        d["st"].data.energy = 34 * (1 + .3 * math.sin(9 * t))
        w = .05 * math.sin(5 * t)
        bu(T, t, lt, b, w, 1.95, .1 * math.sin(3 * t), z=.02, look=(.5 * math.sin(5 * t), .25), wide=1.3, brow=.95, tilt=w, arms=(1.75 + w, 1.75 - w), blink=lt - 1.)
        for j, P_ in enumerate(H_.P):
            s = math.sin(8 * t + 2 * j)
            P_.set(t + j, look=(.4 * s, .15), jaw=.12 + .2 * max(0, s), lid=0, legs=(.4 * s, -.4 * s, -.4 * s, .4 * s), breathe=1.3)
        H_.follow()
        L_ = [(w * 1.4, 1.93, 1.55, .6), (-.42, 1.80, .84, .4), (.42, 1.80, .84, -.5), (-.55, 1.55, .0, .9), (.55, 1.45, .0, -.8), (-.95, 1.9, .0, 1.2), (.98, 1.8, .0, -1.3), (.05, 1.35, .0, .1), (-1.3, 1.5, .0, .7), (1.35, 2.3, 0, -.9), (-.30, 2.6, .0, .3)]
        for i, (x, y, z, a) in enumerate(L_):
            hop = .06 * abs(math.sin(6 * t + 1.7 * i)) if i > 2 else 0
            H_.place(i, (x, y, z + hop), a + .25 * math.sin(2.3 * t + i), .27)
        dolly(u, (.6, -1.1, .75), (-.15, -.95, 1.0), (.0, 1.9, .78), (.0, 1.9, .85), 22, (.05, -.05))
        return {}
    return anim


def s_ruler(S, T):
    """Not born on that day, a little bigger: a measuring stick with rust and honey marks; a little one stands on tiptoe at it, beside a hatchling that is only half as high; Ziad's flat hand comes down on the frill."""
    Y.dunes("dwn34", 1., 5)
    Y.key(1.2, (0, 1.9, .4))
    for i in range(8):
        box((Y.ORANGE(), U.SAFF())[i % 2], None, (.02, 2.05, .06 + .12 * i), (.09, .05, .12), bevel=0)
    a, c = Y.Proto((.30, 1.95, 0), .35, .46), Y.Proto((-.38, 1.80, 0), -.25, .24)
    z = Y.ziad((1.05, 2.45, -.42), -.55)
    sh = ball(K.pbr("w_egg", (.30, .36, .24), .45, bump=.5, bscale=60, col2=(.42, .42, .25), cscale=8, coat=.15), None, (-.42, 1.90, .03), (.13, .17, .10))
    K.keep(sh, lambda p: p.z < .15)

    def anim(t, lt, u):
        k = ease(seg(u, .25, .5))
        a.E.location.z = .035 * k * abs(math.sin(5 * t))
        a.set(t, look=(.25 * math.sin(2 * t), -.22 * k), jaw=.06, lid=.05, pitch=-.12 * k, breathe=1.2)
        c.set(t, look=(-.55, -.35), jaw=.25 * max(0, math.sin(7 * t)), lid=0, breathe=1.4)
        zi(T, t, z, RL, (-.42, -.50, 1.05 - .12 * k, .0, 1.2), 1, yaw=-.25, pitch=.42, lean=.18, brows=.35, blink=lt - 1.2)
        dolly(u, (-.75, -.45, .55), (-.10, -.25, .62), (.12, 2.0, .42), (.15, 2.0, .46), 23, (-.05, .05))
        return {}
    return anim


def s_carer(S, T):
    """So maybe there was somebody who cared for them: a big one comes to the bowl with a green branch in the beak; fifteen heads go up."""
    Y.dunes("dwn34", 1., 6)
    Y.key(1.2, (0, 2.2, .5))
    bowl((-.35, 1.9, 0), .80)
    H_ = Herd(15, 3)
    Q = Y.Proto((1.3, 2.6, 0), -1.0, 1.15)
    br = K.empty("brc", (0, -.30, -.10), Q.H)
    K.tube("brc", [(-.42, 0, .05), (-.1, -.02, 0), (.25, 0, .02), (.45, .02, .10)], .014, O.WOOD(0), br)
    for i in range(16):
        x = -.40 + .053 * i
        ball(mat("l_rd%d" % (i % 2), ((.055, .150, .035), (.13, .20, .040))[i % 2], .7), br, (x, -.03 * (-1) ** i, .05 + .05 * (-1) ** i), (.032, .012, .055), (.5 * (-1) ** i, .4, 0))

    def anim(t, lt, u):
        k = ease(seg(u, .05, .55))
        Q.E.location = (lerp(1.75, .95, k), lerp(2.75, 2.45, k), 0)
        Q.set(t, walk=1.2 * k if k < 1 else None, look=(-.10, lerp(-.05, .38, seg(u, .5, .7))), jaw=.12, lid=.25)
        for j, P_ in enumerate(H_.P):
            s = max(0, math.sin(9 * t + 2 * j)) * (u > .4)
            P_.set(t + j, look=(.25, .10 - .45 * seg(u, .3, .5)), jaw=.06 + .38 * s, lid=0, crouch=.10 - .06 * seg(u, .3, .5), breathe=1.2)
        H_.follow()
        for i in range(15):
            x, y, a = ringpos(i, r=.46)
            face = math.atan2(1.3 - (-.35 + x), -(2.55 - (1.9 + y)))
            H_.place(i, (-.35 + x, 1.9 + y, .02), lerp(a + PI / 2, face, ease(seg(u, .2, .5))), .23)
        dolly(u, (-1.1, -.95, 1.15), (-.25, -.75, .95), (.05, 2.1, .38), (.20, 2.2, .50), 23, (.06, -.05))
        return {}
    return anim


def s_quiet(S, T):
    """And what happened to them? Burghi, quiet, holds a little one like a cup of tea; both look up at us; the light goes behind a cloud."""
    Y.dunes("dwn34", .8, 5)
    kl = K.light("AREA", (-2.4, -1.4, 2.8), 100, (1, .84, .58), 1., (0, 2, .9))
    kl.visible_glossy = False
    b = Y.burghi()
    a = Y.Proto((.02, 1.62, .74), .1, .26)

    def anim(t, lt, u):
        kl.data.energy = lerp(100, 34, ease(u))
        bu(T, t, lt, b, .02, 2.05, 0, z=.03, look=(0, lerp(-.7, .05, ease(seg(u, .35, .6)))), wide=.9, brow=.95, nod=.18 * (1 - seg(u, .35, .6)), tilt=.06, arms=(1.35, 1.35), blink=lt - 1.1)
        a.set(t, look=(.1, lerp(-.45, -.05, ease(seg(u, .4, .65)))), jaw=.03, lid=.1, crouch=.16, breathe=1.4)
        dolly(u, (.35, -.35, 1.15), (.05, -.15, 1.05), (.02, 2.0, .98), (.02, 2.0, .98), 25, (.03, -.03))
        return {}
    return anim


def s_sand(S, T):
    """A sand storm came and they did not come out: low light, sand streams over the rim; the little ones creep closer together, eyes shut; the bowl fills like a cup; then only smooth sand."""
    P.air("strm34", .55)
    Y.dunes("strm34", .55, 6)
    K.light("AREA", (-2.4, -.4, 2.0), 60, (1, .60, .22), 1., (0, 2.1, .2)).visible_glossy = False
    f = bowl((0, 2.1, 0), .92)
    H_ = Herd(15, 3)
    G1, G2 = Y.grains(600, 3, es=.5), Y.grains(500, 7, es=.5)

    def anim(t, lt, u):
        k = ease(seg(u, .25, .95))
        f(1.1 * k)
        for j, P_ in enumerate(H_.P):
            P_.set(t + j, look=(.12, .25), jaw=.02, lid=lerp(.5, 1., seg(u, .1, .3)), crouch=.20, breathe=1.4 * (1 - k))
        H_.follow()
        for i in range(15):
            x, y, a = ringpos(i, r=lerp(.52, .43, ease(seg(u, 0, .4))))
            H_.place(i, (x, 2.1 + y, .02 - .02 * k), a + PI / 2 + .35, .25 if i < 10 else .22)
        G1(t, .8, 7, ((-3, 3), (1.1, 4), (.05, .9)))
        G2(t, .7, 9, ((-3, 3), (1.1, 3.4), (.05, .5)))
        dolly(u, (.75, -.35, 1.35), (.15, -.55, 1.15), (.0, 2.0, .10), (.0, 2.2, .25), 25, (.05, -.04))
        return {}
    return anim


SKY_P = [(-1.05, .42), (-.80, .70), (-.62, .74), (-.30, 1.16), (-.24, .72), (.12, .80), (.50, .68), (1.25, .28), (.55, .34), (.56, .0), (.30, .32), (-.15, .28), (-.20, .0), (-.42, .30), (-.80, .28), (-1.05, .42)]


def s_father(S, T):
    """Was Proto their father? Night: the stars over the dunes are joined by thin lines of light: a big one with a frill; under it on the ground fifteen small sparks; Burghi, small, looks up."""
    Y.dunes("nit34", 1., 6)
    O.stars(420, big=.35)(0)
    b = Y.burghi()
    K.light("AREA", (-1.8, -.6, 2.0), 40, (1, .76, .44), .8, (0, 2.2, .8)).visible_glossy = False
    pt = [np.array((.9 + 5.4 * x, 22, 4.6 + 4.6 * z)) for x, z in SKY_P]
    ST = [ball(glow("w_str", (1, .80, .42), 5), None, tuple(p), .001) for p in pt[:-1]]
    LN = [K.tube("cln", [tuple(p), tuple(q)], .020, glow("w_cln", (.95, .62, .22), .9)) for p, q in zip(pt[:-1], pt[1:])]
    ey = ball(glow("w_str", (1, .80, .42), 5), None, (.9 - 5.4 * .80, 22, 4.6 + 4.6 * .54), .11)
    SP = []
    for i in range(15):
        x, y, a = ringpos(i, r=.40)
        SP.append(ball(glow("w_spk", (1, .56, .12), 3), None, (1.0 + x, 3.0 + y, .10), .001))

    def anim(t, lt, u):
        for i, o in enumerate(ST):
            o.scale = (.10 * (1 + .25 * math.sin(5 * t + 2 * i)) * seg(u, .02 + .04 * i, .08 + .04 * i) + .001,) * 3
        for i, (o, p, q) in enumerate(zip(LN, pt[:-1], pt[1:])):
            k = seg(u, .05 + .04 * i, .11 + .04 * i)
            A.pts(o, [tuple(p), tuple(p + (q - p) * max(k, .001))])
            o.hide_render = k <= 0
        ey.scale = (.13 * seg(u, .5, .6) * (0 if math.sin(1.9 * t) > .97 else 1) + .001,) * 3
        for i, o in enumerate(SP):
            o.scale = (.022 * (1 + .3 * math.sin(4 * t + i)),) * 3
        bu(T, t, lt, b, -.75, 2.4, .55, z=.02, look=(.35, .70), wide=1.1, brow=.95, tilt=-.08, arms=(1.0, 1.0), blink=lt - 1.)
        dolly(u, (-.35, -2.2, .75), (.0, -2.6, .85), (.1, 4, 1.35), (.2, 4, 1.65), 20, (-.03, .03))
        return {}
    return anim


def s_nobody(S, T):
    """Nobody knows: Ziad beside Burghi in the starlight, shakes the head slowly, lays a hand on the robot's back."""
    Y.dunes("nit34", 1., 6)
    O.stars(420, big=.35)(0)
    K.light("AREA", (-1.8, -1.0, 2.4), 78, (1, .74, .42), .9, (0, 2.1, 1.1)).visible_glossy = False
    K.light("AREA", (2.4, .8, 1.8), 30, (.42, 1, .74), .9, (0, 2.1, 1.1)).visible_glossy = False
    z = Y.ziad((-.42, 2.2, 0), .15)
    b = Y.burghi()

    def anim(t, lt, u):
        zi(T, t, z, (.50, -.14, 1.02, .0, .3), RR, 1, yaw=.25 + .16 * math.sin(4.5 * t) * (u < .7), pitch=.05, tilt=.05, brows=.5, blink=lt - .5)
        bu(T, t, lt, b, .46, 2.15, -.25, z=.02, look=(-.35, .35), wide=.95, brow=.95, tilt=-.10, arms=(1.0, 1.0), blink=lt - 1.1)
        dolly(u, (.45, -.65, 1.20), (.10, -.50, 1.25), (.02, 2.1, 1.12), (.02, 2.1, 1.15), 25, (.03, -.03))
        return {}
    return anim


def s_lanterns(S, T):
    """I leave fifteen lanterns for them: round the smooth place in the sand lanterns light one after the other; Burghi sets down the last; we rise: a wreath of small lights in the wide dark desert."""
    Y.dunes("nit34", .9, 7)
    O.stars(420, big=.35)(0)
    f = bowl((0, 2.6, 0), .92)
    f(1.0)
    b = Y.burghi(hat=False)
    LT = []
    for i in range(15):
        a = -PI / 2 + 2 * PI * (i + .5) / 15
        LT.append(Y.lantern((1.12 * math.cos(a), 2.6 + 1.02 * math.sin(a), .12), 1.05, 5))

    def anim(t, lt, u):
        for i, (E, on) in enumerate(LT):
            on(seg(u, .02 + .042 * i, .08 + .042 * i), t)
        k = ease(seg(u, .0, .62))
        a = -PI / 2 + .2 + 2 * PI * .93 * k
        bu(T, t, lt, b, 1.62 * math.cos(a), 2.6 + 1.5 * math.sin(a), a + PI / 2 + PI if k < 1 else -.6, z=.02, look=(0, -.35), wide=.9, brow=.9, nod=.12, arms=(1.3, 1.0), blink=lt - 1.)
        dolly(u, (-.9, -1.3, 1.05), (.2, -3.4, 3.1), (.0, 2.6, .35), (.0, 3.6, .55), 21, (-.05, .05))
        return {}
    return anim
