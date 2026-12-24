"""FILM 32, scene 9: the voice of a bird.

Lines: 0 B I hear a whistle! the machine leaks air! | 1 Z this is not air. this is helium! | 2 B and who put it here? | 3 Z it has been here since the Earth was born. it was found in old lava, on Baffin Island | 4 B Ziad! why has my voice become like this?! | 5 Z because this gas is very light. and sound runs faster in it | 6 B I am a bird! I am a little bird! | 7 Z did you hear? the Moon is laughing! | 8 B for the first time... in four billion years!"""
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
SOURCES = [(1, 1, "Phys.org"), (3, 3, "Phys.org")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_leak)), dict(t0=w(1) - .3, f=live(s_hall)), dict(t0=w(2) - .3, f=live(s_who)), dict(t0=w(3) - .3, f=live(s_born)),
            dict(t0=g(3, .50), f=live(s_baffin)), dict(t0=w(4) - .3, f=live(s_voice)), dict(t0=w(5) - .3, f=live(s_race)), dict(t0=w(6) - .3, f=live(s_bird)),
            dict(t0=w(7) - .3, f=live(s_heard)), dict(t0=w(8) - .3, f=live(s_laugh))]


def gas(n=1.):
    return K.pbr("t_bub", (.10, .46, .36), .03, alpha=.16, coat=1., emit=(.10, .70, .48), es=.05)


class Bubbles:
    """Round glassy bubbles that rise. set(t)."""

    def __init__(self, n=40, seed=1, box_=((-4, 4), (2.6, 8), (-1, 5)), s=(.05, .5)):
        q = random.Random(seed)
        self.o = []
        for i in range(n):
            r = s[0] + (s[1] - s[0]) * q.random() ** 2.2
            self.o.append((ball(gas(), None, s=r), q.uniform(*box_[0]), q.uniform(*box_[1]), q.random(), .10 + .10 * q.random(), q.uniform(0, 6)))
        self.z = box_[2]

    def set(self, t):
        a, b = self.z
        for o, x, y, p, v, w in self.o:
            u = (p + v * t) % 1
            o.location = (x + .15 * math.sin(1.3 * t + w), y, a + (b - a) * u)
            s = 1 + .05 * math.sin(4 * t + w)
            o.scale = tuple(q for q in (o.scale[0],) * 3)
            o.rotation_euler = (0, 0, w)


def bhall(k=1., seed=3):
    """A round hall full of old gas: teal glow, honey lamp, foam of bubbles on dark rock."""
    H.under((.010, .034, .026))
    H.tube(5.6, 14, K.pbr("t_brk2", (.035, .115, .085), .6, bump=1.3, bscale=3, col2=(.11, .085, .030), cscale=1.1, coat=.4), seed, .22, c=(0, 4), gap=1.)(0)
    x, y = np.meshgrid(np.linspace(-7, 7, 110), np.linspace(-4, 10, 110))
    K.mesh("bfl", np.stack([x, y, -.02 + .25 * CO.noise(.9 * x, .9 * y, seed) * np.clip(np.hypot(x, y - 2) - 1.6, 0, 1)], -1).reshape(-1, 3), OK.grid(110, 110), K.pbr("t_bfl", (.040, .090, .065), .45, bump=1., bscale=4, col2=(.12, .10, .035), cscale=1.2, coat=.6), None)
    K.light("AREA", (-2.3, -1.6, 3.0), 115 * k, (1, .84, .58), 1.2, (0, 2.2, 1)).visible_glossy = False
    K.light("AREA", (2.4, .6, 2.8), 95 * k, (.35, 1, .74), 1.4, (0, 2.6, 1)).visible_glossy = False
    for p in ((-3, 6, 1), (3, 6.5, 2.4), (0, 7, .4)):
        K.light("POINT", p, 130 * k, (.26, 1, .70), .6).visible_glossy = False


def s_leak(S, T):
    """I hear a whistle: the pot hangs in a crack; from its seam a thin teal jet blows; Burghi holds one claw on it, a second jet starts, then the second claw, then a third one hits him in the face."""
    H.under((.012, .026, .020))
    H.tube(4.4, 14, H.GREENROCK(), 11, .3, c=(0, 4), gap=1.)(0)
    p = H.Pod(.95)
    b = H.burghi()
    m = H.Moon(.22)
    J = [((-.42, -.90, .62), .0), ((.10, -1.02, .62), .30), ((.44, -.90, .60), .55)]
    D = [W.Dots(70, (.40, 1, .78), 1.0, "jet%d" % i) for i in range(3)]
    q = np.random.default_rng(3).random((70, 3))
    K.light("AREA", (-1.8, -1.6, 3.0), 120, (1, .84, .58), 1.2, (0, 2.6, 1.4)).visible_glossy = False
    K.light("AREA", (2.2, -.2, 1.4), 70, (.35, 1, .74), 1.2, (0, 2.6, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        p.set(t, (0, 2.8, .62), 1.5, (0, .04 * math.sin(5 * t)), .8, 0, .05)
        for i, ((x, y, z), u0) in enumerate(J):
            on = seg(u, u0, u0 + .04) * (1 - .8 * seg(u, u0 + .20, u0 + .26) * (i < 2))
            a = (q[:, 0] + 1.8 * t) % 1
            dx = (-.25, 0., .10)[i]
            D[i].set(np.stack([.95 * x + dx * a * 2 + .32 * a * (q[:, 1] - .5), 2.8 + .95 * y - .9 * a, .62 + .95 * z + (.15 + .45 * (i == 2)) * a + .32 * a * (q[:, 2] - .5)], -1), .045 * (.25 + a) * (1 - a) ** .5 * on)
        l = seg(u, .16, .24)
        r = seg(u, .46, .54)
        hit = seg(u, .56, .62)
        bu(T, t, lt, b, .02, 2.75, 0, z=.62 + .12 * .95, look=(lerp(-.7, .5, r), -.5), wide=1. + .2 * hit, brow=1, tilt=.12 * math.sin(16 * t) * hit, nod=-.18 * hit, arms=(lerp(1.7, .9, l), lerp(1.8, .9, r)), blink=.05 if hit > .5 and math.sin(9 * t) > 0 else lt - 1.)
        m.set(t, (.98, 2.0, 1.45), (-.7, -.1), 1.2, lt - .6, .3, .4)
        dolly(u, (-.75, -1.55, 1.5), (.30, -1.45, 1.55), (.02, 2.6, 1.32), (.08, 2.6, 1.40), 21, (-.06, .05))
        return {}
    return anim


def s_hall(S, T):
    """This is helium: the pot hangs in a huge teal hall full of shining glass bubbles, as in a drop of dew; Ziad touches one: it rings, drifts up; reflections of three faces in it."""
    bhall(1.1)
    B = Bubbles(46, 2, ((-4.2, 4.2), (3.4, 8.), (-.6, 5.)), (.06, .60))
    big = ball(gas(), None, (.62, 1.75, 1.45), .36)
    z = H.ziad((-.45, 2.1, 0), .35)
    m = H.Moon(.20)

    def anim(t, lt, u):
        B.set(t)
        k = seg(u, .38, .45)
        w = .05 * math.sin(16 * t) * math.exp(-4 * max(0, u - .4)) * (u > .4)
        big.location = (.52 + .25 * u, 1.72, 1.36 + 1.1 * ease(seg(u, .45, 1.)))
        big.scale = (.36 * (1 + w), .36 * (1 + w), .36 * (1 - w))
        zi(T, t, z, (lerp(.42, .56, k), lerp(-.20, -.30, k), 1.30, .1, .2), RR, 1, yaw=.55, pitch=lerp(.0, -.22, seg(u, .5, .8)), brows=1, blink=lt - 1.1)
        m.set(t, (-1.0, 1.7, .22 + .04 * abs(math.sin(3 * t))), (.7, .6), 1.2, lt - .8, 0, .35)
        dolly(u, (.85, -1.75, .95), (.05, -1.65, 1.40), (.05, 2.4, 1.15), (.10, 2.4, 1.30), 22, (.05, -.06))
        return {}
    return anim


def s_who(S, T):
    """Who put it here? Burghi as a detective with a huge magnifier looks at a bubble: behind it his eye as big as a plate; he looks under a stone, into Ziad's... into his own pot."""
    bhall(.95, 5)
    B = Bubbles(30, 4, ((-4, 4), (3.6, 8), (-.6, 5)), (.05, .45))
    b = H.burghi()
    L = K.empty("mgn", (0, 0, 0))
    ring(U.GOLD(), L, (0, 0, 0), .24, .022, (PI / 2, 0, 0))
    ball(K.pbr("t_gls", (.60, .80, .74), .02, alpha=.14, coat=1.), L, s=(.235, .03, .235))
    K.tube("mgn", [(.0, 0, -.25), (0, 0, -.56)], .026, O.WOOD(1), L)
    ball(O.IVOR(), L, (0, .03, 0), (.185, .02, .20))
    pu = ball(O.INK(), L, (0, .005, 0), (.085, .012, .10))
    m = H.Moon(.21)

    def anim(t, lt, u):
        B.set(t)
        s = .30 * math.sin(2.4 * t)
        bu(T, t, lt, b, -.10, 2.1, .1, look=(s, -.2), wide=.8, brow=.8, tilt=.14 * math.sin(2.4 * t), arms=(1.0, 2.0), blink=lt - 1.4)
        L.location, L.rotation_euler = (.10 + .05 * s, 1.60, 1.22 + .02 * math.sin(4 * t)), (0, .10 + .2 * s, 0)
        pu.location = (.06 * math.sin(3.1 * t), .005, .05 * math.cos(2.3 * t))
        m.set(t, (.85, 1.8, .24 + .02 * math.sin(3 * t)), (-.8, .5), 1.2, lt - .9, 0, .35, roll=.12 * math.sin(2 * t))
        dolly(u, (.45, -1.25, 1.05), (.0, -.95, 1.20), (.08, 2.0, .98), (.10, 2.0, 1.05), 22, (-.05, .05))
        return {}
    return anim


def s_born(S, T):
    """Since the Earth was born: young glowing Earth folds itself like dough round a bright teal gas cloud, seals it with a lid of rock; a clasp of gold as on a purse; the clock hands behind it race."""
    P.air("spc32", 1.)
    O.stars(500, big=2.4)(0)
    e = H.Planet(1.55, "earth")
    n = 260
    D = W.Dots(n, (.35, 1, .74), 1.6, "gas")
    q = np.random.default_rng(6)
    d = q.normal(size=(n, 3))
    d /= np.linalg.norm(d, axis=1)[:, None]
    r = q.random((n, 3))
    B = H.Bits(200, H.GARNET(), "rock", seed=2)
    bd = q.normal(size=(200, 3))
    bd /= np.linalg.norm(bd, axis=1)[:, None]
    bq = q.random(200)
    K.light("AREA", (-2.6, -.8, 3.6), 240, (1, .84, .60), 1.6, (0, 6, 1)).visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .10, .85))
        C = np.array((0, 6, 1.1))
        e.set(t, tuple(C), .5 * t, (.2 * math.sin(2 * t), -.1), lerp(.7, 1.1, k), lt - 1.4, sq=.05 * math.sin(5 * t) * (1 - k))
        rr = lerp(3.4, 1.50, k) * (.7 + .5 * r[:, 0]) * (1 - .55 * k * (r[:, 1] > .1))
        a = 1.2 * t * (.5 + r[:, 2])
        x = d[:, 0] * np.cos(a) - d[:, 1] * np.sin(a)
        y = d[:, 0] * np.sin(a) + d[:, 1] * np.cos(a)
        D.set(C + rr[:, None] * np.stack([x, y, d[:, 2]], -1), .034 * (.4 + r[:, 1]))
        ra = lerp(4.4 + 2 * bq, 1.55, np.clip(1.6 * k - .6 * bq, 0, 1) ** 2)
        B.set(C + ra[:, None] * bd, .12 + .06 * np.abs(bd[:, 0]), 2 * t * (ra > 1.6))
        dolly(u, (-1.3, -2.0, 2.0), (.7, -1.0, 1.2), (0, 6, 1.1), (0, 6, 1.1), 21, (-.07, .06))
        return {}
    return anim


def s_baffin(S, T):
    """Found in old lava on Baffin Island: dark bare hills over a teal sea in low sun; a stone cracked open by a geologist's hammer: green grains in it, a wisp of teal gas floats out; Ziad in a parka with the hammer."""
    P.air("har31", 1.)
    oc = U.Ocean(None, (-40, 40), (7, 80), (130, 110), -.55, 0)
    n, m = 170, 120
    x, y = np.meshgrid(np.linspace(-9, 9, n), np.linspace(-3, 11, m))
    h = .30 * CO.noise(.8 * x, .8 * y, 4) * np.clip(np.hypot(x, y - 2) - 1.2, 0, 1) - 1.5 * np.clip((y - 6.5) / 3, 0, 1) ** 1.5
    K.mesh("baf", np.stack([x, y, h], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("t_baf", (.075, .050, .034), .85, bump=1.5, bscale=5, col2=(.17, .105, .050), cscale=1.4), None)
    for i, (a, b, s) in enumerate(((-12, 34, 7), (-3, 46, 9), (9, 38, 8), (19, 44, 8))):
        H.everest(None, (a, b, -1.0), s, i + 1)
    ro = K.pbr("t_bar", (.090, .058, .036), .8, bump=1.3, bscale=6, col2=(.18, .10, .045), cscale=2)
    HV = []
    for s in (-1, 1):
        e = K.empty("hlf", (0, 0, 0))
        o = K.prim("ico_sphere", "hlf", ro, e, subdivisions=5, radius=.36)
        for v in o.data.vertices:
            v.co.z *= .82
            f = 1 + .05 * math.sin(7 * v.co.x * 3 + 2) + .05 * math.sin(9 * v.co.z * 2)
            v.co = v.co * f
            if v.co.x * s < 0:
                v.co.x = 0
        for i in range(14):
            q = random.Random(20 * s + i)
            a, r = q.uniform(0, 6.28), .24 * math.sqrt(q.random())
            ball(H.PERI(i % 2), e, (-.006 * s, r * math.cos(a), .82 * r * math.sin(a)), (.012, q.uniform(.02, .045), q.uniform(.02, .04)))
        HV.append(e)
    z = H.ziad((-.62, 2.2, 0), .4)
    hm = K.empty("hmr", (0, 0, 0))
    K.tube("hmr", [(0, 0, -.12), (0, 0, .34)], .018, O.WOOD(1), hm)
    box(U.IRON(), hm, (0, 0, .36), (.20, .05, .055))
    D = W.Dots(80, (.35, 1, .74), .5, "wsp")
    q_ = np.random.default_rng(2).random((80, 3))
    K.light("AREA", (-2.0, -1.4, 2.6), 100, (1, .84, .58), 1.2, (0, 2, .7)).visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .05)
        k = ease(seg(u, .20, .34))
        for s, e in zip((-1, 1), HV):
            e.location = (.32 + s * (.004 + .30 * k), 1.75, .30)
            e.rotation_euler = (.0, 0, s * (PI / 2 - .35) * k)
        hit = math.exp(-((u - .19) / .035) ** 2)
        zi(T, t, z, (.56, -.30, lerp(1.35, .86, hit), .1, .2), RR, 1, yaw=.45, pitch=.25, brows=.6, blink=lt - 1.)
        hm.location, hm.rotation_euler = (.03, 1.83, lerp(1.24, .72, hit)), (0, lerp(.4, 1.35, hit), 0)
        a = (q_[:, 0] + .5 * t) % 1
        D.set(np.stack([.32 + .22 * a * np.sin(5 * a + 2 * t + 1.2 * q_[:, 1]) + .10 * (q_[:, 2] - .5), 1.70 + .06 * q_[:, 1], .45 + 1.3 * a], -1), .014 * (1 - a) * seg(u, .26, .36))
        dolly(u, (.85, -1.45, 1.25), (.30, -1.0, .95), (.0, 2.2, .85), (.12, 2.2, .75), 23, (-.05, .05))
        return {}
    return anim


def s_voice(S, T):
    """Why is my voice like this? Burghi floats belly up like a balloon on a string, round as a ball, claws on his throat, tiny notes of teal gas come out of his mouth grille."""
    bhall(1., 7)
    B = Bubbles(34, 6, ((-4, 4), (3.6, 8), (-.6, 5)), (.05, .5))
    b = H.burghi()
    m = H.Moon(.21)
    D = W.Dots(50, (.40, 1, .78), .35, "pfs")
    q = np.random.default_rng(8).random((50, 3))
    sr = K.tube("srg", [(0, 2.05, -.0), (.06, 2.05, .4), (-.04, 2.05, .8)], .008, U.CREAM())

    def anim(t, lt, u):
        B.set(t)
        z = .55 + .35 * ease(u) + .06 * math.sin(3 * t)
        x = .10 * math.sin(1.7 * t)
        bu(T, t, lt, b, x, 2.1, .25 * math.sin(1.5 * t), z=z, look=(.3 * math.sin(4 * t), .1), wide=1.3, brow=1, tilt=.20 * math.sin(2.2 * t), arms=(2.0, 2.0), blink=lt - 1.2)
        a = (q[:, 0] + 1.4 * t) % 1
        D.set(np.stack([x + .7 * a * (q[:, 1] - .3), 1.75 - .5 * a, z + 1.02 + .4 * a * (q[:, 2] - .2)], -1), .016 * a * (1 - a) * 3)
        sr.location = (x, 0, z - .75)
        m.set(t, (-.80, 1.75, .22), (.6, .8), 1.25, lt - .7, 0, .35, sq=.04 * math.sin(6 * t))
        dolly(u, (.35, -1.45, 1.0), (-.20, -1.35, 1.40), (-.05, 2.1, 1.25), (-.02, 2.1, 1.45), 21, (.07, -.07))
        return {}
    return anim


def s_race(S, T):
    """Sound runs faster in it: two glass pipes: in the honey one (air) a fat ring wave rolls slowly, in the teal one (helium) small rings dash three times as fast; Ziad blows into both; at the ends bells ring."""
    bhall(.9, 9)
    z = H.ziad((-1.35, 2.25, 0), .75)
    PI_ = []
    for i, (zz, c) in enumerate(((1.42, (1, .60, .16)), (.92, (.30, 1, .72)))):
        o = cyl(K.pbr("t_pip%d" % i, c, .03, alpha=.13, coat=1.), None, (.62, 2.0, zz), .165, 2.6, (0, PI / 2, 0), 60, 0)
        for x in (-.68, 1.92):
            ring(U.GOLD(), None, (x, 2.0, zz), .170, .018, (0, PI / 2, 0))
        g = glow("t_wv%d" % i, c, .8)
        rs = [ring(g, None, (0, 0, -5), .11, .016, (0, PI / 2, 0)) for _ in range(9)]
        bl = K.empty("bel", (2.12, 2.0, zz))
        V.lathe("bel", [(.14, -.14), (.12, -.08), (.075, .02), (.05, .09), (0, .11)], U.GOLD(), bl, n=60)
        PI_.append((zz, rs, bl, (.55, 1.6)[i]))
    for x in (-.4, 1.6):
        K.tube("std", [(x, 2.05, 0), (x, 2.05, 1.26)], .025, O.WOOD(1))

    def anim(t, lt, u):
        for zz, rs, bl, v in PI_:
            for i, o in enumerate(rs):
                d = v * lt - .24 * i - .05
                o.location = (-.68 + d, 2.0, zz) if 0 < d < 2.6 else (0, 0, -5)
                o.scale = (1 + .2 * math.sin(9 * t + i),) * 3
            hit = v * lt - 2.6
            bl.rotation_euler = (0, .35 * math.sin(16 * t) * (0 < hit < 2.4), 0)
        zi(T, t, z, (.46, -.30, 1.30, .1, .6), RR, 1, yaw=.75, pitch=.05, brows=.7, blink=lt - 1.)
        dolly(u, (-.30, -2.0, 1.45), (.45, -1.85, 1.15), (.15, 2.1, 1.05), (.40, 2.1, 1.05), 21, (.05, -.05))
        return {}
    return anim


def s_bird(S, T):
    """I am a little bird: Burghi sits on a swing in a golden cage of whisk wire... no: open perch ring, paper wings on his arms, flaps, a feather floats; bubbles pop round him."""
    bhall(1.05, 12)
    B = Bubbles(30, 9, ((-4, 4), (3.6, 8), (-.6, 5)), (.05, .5))
    b = H.burghi()
    SW = K.empty("swg", (0, 2.25, 3.2))
    for s in (-1, 1):
        K.tube("swg", [(s * .42, 0, 0), (s * .42, 0, -2.45)], .012, U.GOLD(), SW)
    K.tube("swg", [(-.50, 0, -2.45), (.50, 0, -2.45)], .035, O.WOOD(1), SW)
    WG = []
    for s in (-1, 1):
        e = K.empty("wng", (0, 0, 0))
        for i in range(6):
            f = K.empty("fth", (0, 0, 0), e)
            f.rotation_euler = (0, s * (.55 + .26 * i), 0)
            ball((U.SAFF(), U.TEAL(), U.CREAM())[i % 3], f, (0, 0, .30), (.065, .012, .30))
        WG.append(e)
    ft = ball(U.SAFF(), None, (0, 0, 0), (.035, .010, .13))

    def anim(t, lt, u):
        B.set(t)
        a = .22 * math.sin(2.1 * t)
        SW.rotation_euler.y = a
        x, z = -2.45 * math.sin(a), 3.2 - 2.45 * math.cos(a)
        fl = math.sin(10 * t)
        bu(T, t, lt, b, x, 2.2, .15 * math.sin(t), z=z + .02, look=(.4 * math.sin(3 * t), .4), wide=1., brow=1, tilt=-a, arms=(1.75 + .5 * fl, 1.75 + .5 * fl), blink=lt - .9)
        for s, e in zip((-1, 1), WG):
            e.location = (x + s * .36, 2.24, z + .70)
            e.rotation_euler = (0, s * (.10 - .45 * fl), 0)
        k = (lt * .35) % 1
        ft.location, ft.rotation_euler = (.55 + .25 * math.sin(4 * t), 1.6, 2.0 - 1.9 * k), (.3, .9 * math.cos(4 * t), 0)
        dolly(u, (-.45, -1.95, 1.25), (.40, -1.75, 1.35), (.0, 2.2, 1.45), (.0, 2.2, 1.45), 21, (.06, -.06))
        return {}
    return anim


def s_heard(S, T):
    """Did you hear? Ziad bends to the Moon, hand at his ear: the Moon presses its mouth together, swells, shakes..."""
    bhall(1., 14)
    B = Bubbles(24, 11, ((-4, 4), (3.6, 8), (-.6, 5)), (.05, .45))
    z = H.ziad((-.50, 2.1, 0), .5)
    m = H.Moon(.30)
    P.table(.42, 1.75, .62, .34)

    def anim(t, lt, u):
        B.set(t)
        k = ease(seg(u, .25, 1.))
        m.set(t, (.42 + .012 * k * math.sin(41 * t), 1.72, .93 + .01 * k * math.sin(33 * t)), (-.5, .3), 1.1 - .75 * k, lt - .8, 0, .25 + .35 * k, sq=-.10 * k + .03 * k * math.sin(24 * t), smile=1)
        zi(T, t, z, (.34, -.20, 1.42, .1, .2), RR, 1, yaw=.62, pitch=.20, tilt=.12, brows=1, blink=lt - 1.)
        dolly(u, (.65, -1.05, 1.35), (.22, -.70, 1.22), (.0, 1.9, 1.15), (.12, 1.9, 1.10), 22, (-.04, .05))
        return {}
    return anim


def s_laugh(S, T):
    """For the first time in four billion years: the Moon laughs: it hops, spins, shines so strongly that the whole hall gets gold light; all bubbles ring and burst into sparks; Burghi (upside down at the ceiling) cries oil."""
    bhall(.8, 3)
    B = Bubbles(40, 13, ((-4, 4), (2.8, 8), (-.6, 5)), (.05, .55))
    m = H.Moon(.34)
    b = H.burghi()
    D = W.Dots(260, (1, .80, .34), 3., "spk")
    q = np.random.default_rng(12).random((260, 4))
    L = K.light("POINT", (0, 1.9, 1.2), 0, (1, .76, .36), .3)
    L.visible_glossy = False

    def anim(t, lt, u):
        B.set(t)
        k = seg(u, .05, .20)
        h = abs(math.sin(6.5 * t))
        zc = .36 + .75 * h * k
        m.set(t, (.18 + .25 * math.sin(1.7 * t), 1.9, zc), (0, .2), .42, 9, 0, .5 + .5 * h * k, roll=.35 * math.sin(3.2 * t), sq=.16 * (1 - h) * k - .05 * h, smile=1)
        m.mo.scale = (1.8, 1, 1.8)
        L.location, L.data.energy = (.18, 1.5, zc + .5), 95 * k * (.6 + .4 * h)
        a = (q[:, 0] + .8 * t) % 1
        g = 6.28 * q[:, 1]
        r = .3 + 2.6 * a * (.4 + q[:, 2])
        D.set(np.stack([.18 + r * np.cos(g), 2.4 + .6 * r * np.sin(g), .3 + 2.6 * q[:, 3] * a + .5 * a], -1), .020 * (1 - a) * k)
        bu(T, t, lt, b, -.85, 2.3, .4, z=.35 + .10 * math.sin(4 * t), look=(.7, -.1), wide=.7, brow=1, tilt=.15 * math.sin(4 * t), arms=(2.5 + .3 * math.sin(8 * t), 2.5 - .3 * math.sin(8 * t)), blink=lt - .6)
        dolly(u, (.55, -1.7, 1.15), (-.25, -1.65, .95), (-.12, 2, .95), (-.12, 2, 1.0), 22, (.06, -.06))
        return {}
    return anim
