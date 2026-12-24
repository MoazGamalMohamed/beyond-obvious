"""FILM 32, scene 3: the neighbour of the Earth.

Lines: 0 Z Theia was a neighbour of the Earth | 1 B was she a kind neighbour? | 2 Z perhaps she was nearer to the Sun than we are | 3 B and every day she passes near us... nearer... and nearer... | 4 Z then came a day... and she did not stop | 5 B did she say good morning? | 6 Z no. it was a huge crash, in which the rock itself melted! | 7 B and where were you, Moon? | 8 Z it was in pieces that went round the Earth. then it was born, perhaps after hours! | 9 B after hours? my soup takes longer!"""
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
SOURCES = [(0, 0, "Max Planck"), (2, 2, "Max Planck"), (6, 6, "Caltech"), (8, 8, "NASA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_street)), dict(t0=w(1) - .3, f=live(s_fence)), dict(t0=w(2) - .3, f=live(s_sun)), dict(t0=w(3) - .3, f=live(s_nearer)),
            dict(t0=w(4) - .3, f=live(s_day)), dict(t0=w(5) - .3, f=live(s_morning)), dict(t0=e(5) + .25, f=live(s_crash)), dict(t0=w(6) - .3, f=live(s_melt)),
            dict(t0=w(7) - .3, f=live(s_ask)), dict(t0=w(8) - .3, f=live(s_ring)), dict(t0=g(8, .56), f=live(s_birth)), dict(t0=w(9) - .3, f=live(s_soup))]


def space(k=1., n=600):
    P.air("spc32", k)
    O.stars(n, big=2.3)(0)


def s_street(S, T):
    """A street in space: a row of young planets on golden rails round a big sun, like houses in a lane, each with a face and a small lantern; Theia and the Earth side by side greet each other."""
    space(.7)
    s = H.Planet(3.2, "sun", face=.6)
    K.light("POINT", (-6, 13, 1.5), 5200, (1, .70, .34), 2.)
    pl = [H.Planet(r, k) for r, k in ((.50, "sand"), (.95, "theia"), (1.05, "earth"), (.55, "jade"), (.42, "teal"))]
    for i in range(6):
        r = 5.4 + 1.75 * i
        ring(mat("t_rl", (.55, .33, .08), .35, coat=1.), None, (-7.5, 15, -.6 - .16 * i), r, .022)

    def anim(t, lt, u):
        s.set(t, (-7.5, 15, 1.0), .1 * t, (.7, -.1), .8, lt - 1.2)
        X = ((-3.6, 9.2, .1), (-1.55, 7.4, .5), (1.05, 6.6, .7), (3.3, 8.6, .4), (4.9, 10.5, .6))
        for i, (q, x) in enumerate(zip(pl, X)):
            q.set(t, (x[0], x[1], x[2] + .07 * math.sin(1.6 * t + i)), .4 * t + i, ((.4, 0), (.9, .0), (-.9, .0), (-.6, 0), (-.5, 0))[i], 1., (lt + i * .37) % 2.6, tilt=.10 * math.sin(1.3 * t + 2 * i))
        dolly(u, (4.6, -1.5, 3.4), (.9, -1.0, 1.5), (.2, 8, .6), (-.1, 8, .6), 22, (-.16, .05))
        return {}
    return anim


def s_fence(S, T):
    """Was she kind? Over a garden fence in space Theia hands the little Earth a bowl of cookies; the Earth glows with joy, all its cracks light up."""
    space(1.)
    a, b = H.Planet(1.0, "theia"), H.Planet(.95, "earth")
    for i in range(9):
        x = -.62 + .155 * i
        box(U.CREAM(), None, (x, 5.0 + .05 * math.sin(i), .05), (.105, .05, 1.0), bevel=.012)
        K.prim("cone", "fnc", U.CREAM(), None, loc=(x, 5.0 + .05 * math.sin(i), .60), scale=(1, .5, 1), radius1=.060, radius2=0, depth=.11, vertices=4)
    for z in (-.2, .30):
        box(U.CREAM(), None, (0, 5.06, z), (1.5, .04, .08))
    pt = OK.plate(None, (0, 0, 0), 1.7, U.TERRA())
    ck = [ball(mat("t_ck", (.50, .24, .07), .8, bump=.6, bscale=30), None, s=(.085, .085, .035)) for _ in range(5)]

    def anim(t, lt, u):
        k = ease(seg(u, .15, .6))
        a.set(t, (-1.45, 5.6, .75 + .05 * math.sin(2 * t)), .3 * t, (.9, .1), 1., lt - .9, tilt=.12 * k)
        b.set(t, (1.45, 5.6, .70 + .09 * abs(math.sin(4 * t)) * k), .3, (-.9, .3), 1. + .2 * k, lt - 1.5, tilt=-.08)
        p = (lerp(-.60, .40, k), 4.75, .85 + .25 * math.sin(PI * k))
        if hasattr(pt, "location"):
            pt.location = p
        for i, c in enumerate(ck):
            c.location = (p[0] + .10 * math.cos(1.26 * i), p[1] + .10 * math.sin(1.26 * i), p[2] + .06 + .03 * (i % 2))
        dolly(u, (-.7, .2, 1.4), (.4, .3, 1.1), (0, 5.5, .80), (0, 5.5, .80), 21, (.05, -.05))
        return {}
    return anim


def s_sun(S, T):
    """Perhaps nearer to the Sun: Ziad stands on a small rock with a telescope; the Sun fills half the picture; before it Theia passes as a dark round, then the Earth further out, small."""
    space(.6)
    s = H.Planet(5.5, "sun", eyes=False)
    a, b = H.Planet(.62, "theia"), H.Planet(.55, "earth")
    z = H.ziad((-1.25, 3.0, -.02), .5)
    ball(K.pbr("t_ast", (.25, .17, .10), .9, bump=1.2, bscale=6, col2=(.12, .085, .055), cscale=2.4), None, (-1.25, 3.0, -.62), (1.0, .8, .62))
    K.light("AREA", (-1.8, -.6, 2.4), 120, (1, .84, .60), 1.4, (-1, 3, 1)).visible_glossy = False
    K.light("AREA", (2.2, 6, 2), 160, (1, .62, .25), 2., (-1, 3, 1)).visible_glossy = False
    tl = K.empty("tel", (0, 0, 0))
    for i, (r, h) in enumerate(((.055, .30), (.045, .28), (.035, .22))):
        cyl(U.GOLD() if i % 2 else O.WOOD(1), tl, (0, 0, .15 + .26 * i), r, h)

    def anim(t, lt, u):
        s.set(t, (4.4, 17, 2.6), .06 * t)
        a.set(t, (lerp(.2, 2.6, u), 10.5, 1.5), .3 * t, (-.6, 0), 1, lt - 1.2)
        b.set(t, (lerp(3.6, 2.9, u), 7.6, .15), .3 * t, (-.6, .3), 1, lt - .8)
        zi(T, t, z, (.34, -.44, 1.36, .4, .9), (.06, -.40, 1.36, .4, .9), 1, yaw=.55, pitch=-.08, brows=.5, blink=lt - 1.6)
        tl.location, tl.rotation_euler = (-1.06, 2.62, 1.47), (1.15, 0, -.85 - .2 * u)
        dolly(u, (-1.0, -1.7, 1.0), (.15, -1.6, 1.4), (.2, 6, 1.35), (.55, 6, 1.35), 23, (-.06, .05))
        return {}
    return anim


def s_nearer(S, T):
    """Nearer... and nearer: the face of the young Earth; behind it Theia passes three times, each time bigger; the Earth looks round, more and more worried."""
    space(1.)
    a, b = H.Planet(1.0, "theia"), H.Planet(.85, "earth")

    def anim(t, lt, u):
        n = min(2, int(u * 3))
        v = u * 3 - n
        y, z = (13, 8.5, 5.6)[n], (1.9, 1.75, 1.55)[n]
        a.set(t, (lerp(-6.5, 6.5, v) * (1.15, .95, .72)[n], y, z), .5 * t, (.0, -.3), 1.1, 9, tilt=.10)
        b.set(t, (0, 4.6, .9 + .02 * math.sin(13 * t) * n), .1, (lerp(-1, 1, v), .5), 1 + .16 * n, lt - 9, .3 * n, tilt=.04 * n * math.sin(9 * t))
        dolly(u, (-.35, .2, .8), (.25, .5, 1.0), (0, 4.8, 1.15), (0, 4.8, 1.2), 21, (.04, -.05))
        return {}
    return anim


def s_day(S, T):
    """Then came a day and she did not stop: Theia head on, she looks somewhere else, waves to someone at the side; behind the camera the Earth; she grows until she fills the picture; only now she sees us."""
    space(1.1)
    a = H.Planet(1.6, "theia", face=.95)

    def anim(t, lt, u):
        k = u ** 2.2
        v = ease(seg(u, .72, .80))
        a.set(t, (lerp(1.2, .1, u), lerp(17, 4.4, k), lerp(2.0, 1.2, u)), .35 * t, (lerp(1., 0, v), lerp(.2, -.1, v)), 1 + .45 * v, lt - .8, .5 * v, tilt=.10 * math.sin(2 * t) * (1 - v))
        cam((.06 * math.sin(3 * t) * k, 0, 1.2), (0, 6, 1.25), 20, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_morning(S, T):
    """Did she say good morning? Burghi, with a small umbrella, sits on a rock between the two planets that come together like doors, lifts his colander politely... looks left, looks right."""
    space(1.)
    a, b = H.Planet(1.9, "theia"), H.Planet(1.9, "earth")
    bg = H.burghi()
    ball(K.pbr("t_ast", (.25, .17, .10), .9, bump=1.2, bscale=6, col2=(.12, .085, .055), cscale=2.4), None, (0, 3.0, -.22), (.42, .36, .24))
    K.light("AREA", (.2, -.4, 2.2), 70, (1, .84, .60), 1., (0, 3, .8)).visible_glossy = False

    def anim(t, lt, u):
        k = ease(u)
        a.set(t, (lerp(-3.9, -2.45, k), 4.9, 1.0), .2 * t, (1, -.2), 1.1, 9)
        b.set(t, (lerp(3.9, 2.45, k), 4.9, 1.0), -.1 * t, (-1, -.2), 1.3, 9, .7)
        bu(T, t, lt, bg, 0, 3.0, 0, look=(math.sin(3.4 * t), .1), wide=.5 + .8 * k, brow=1, tilt=.06 * math.sin(3 * t), arms=(1.4 + .7 * k, 2.6), blink=lt - .7, shake=.6 * k)
        dolly(u, (-.25, -1.7, 1.1), (.20, -1.1, .95), (0, 3.5, .85), (0, 3.5, .80), 21, (.05, -.05))
        return {}
    return anim


def s_crash(S, T):
    """No word: the two planets meet: a slow squeeze like two loaves, then a flash of gold; a crown of glowing rock shoots out, big pieces tumble past the lens."""
    space(.8)
    a, b = H.Planet(1.5, "theia", eyes=False), H.Planet(1.9, "earth", eyes=False)
    n = 900
    q = np.random.default_rng(6)
    r1 = W.Dots(n, (1, .42, .05), 3.2, "eje")
    r2 = H.Bits(130, glow("t_ej2", (1, .24, .02), .9), "rock", seed=4)
    c = ball(glow("t_cr", (1, .62, .20), 7.), None, (0, 0, 0), .1)
    d = q.normal(size=(n, 3)) * (.55, .9, 1.25)
    d[:, 0] += .25
    d /= np.linalg.norm(d, axis=1)[:, None]
    sp = .6 + 3.4 * q.random(n) ** 2
    e = q.normal(size=(130, 3)) * (.7, 1., 1.)
    e[:, 1] -= .8
    e /= np.linalg.norm(e, axis=1)[:, None]
    es = 1. + 3.5 * q.random(130)
    li = K.light("POINT", (-.4, 7, 1.3), 0, (1, .56, .16), .8)

    def anim(t, lt, u):
        k = ease(seg(u, 0, .22))
        v = seg(u, .20, 1.)
        a.set(t, (lerp(-3.4, -1.55 + .75 * ease(v), k), 9, 1.7), .4 * t, sq=0)
        a.E.scale = (1 - .35 * ease(seg(u, .16, .5)), 1 + .10 * v, 1 + .14 * ease(seg(u, .16, .5)) - .5 * seg(u, .4, 1))
        b.set(t, (lerp(1.9, 1.15, k) - .25 * v, 9, 1.0), .1 * t, tilt=-.12 * v)
        b.E.scale = (1 + .06 * v, 1, 1 - .06 * v)
        p = np.array((-.45, 8.4, 1.45))
        w = 1 - (1 - v) ** 2
        r1.set(p + d * (sp * 2.6 * w)[:, None], (.030 + .05 * (np.arange(n) % 5 == 0)) * (v > 0) * (1.1 - .5 * v))
        r2.set(p + e * (es * 2.4 * v)[:, None], (.06 + .10 * (np.arange(130) % 4 == 0)) * (v > 0), 5 * v * es)
        f = math.exp(-((u - .27) / .10) ** 2) + .25 * seg(u, .22, .3)
        c.location, c.scale = p, (.35 + 1.7 * f, .35 + 1.7 * f, .35 + 2.0 * f) if u > .18 else (.001,) * 3
        li.data.energy = 9000 * f
        s = .10 * math.exp(-5 * max(0, u - .22)) * (u > .22)
        cam((lerp(-.6, .5, u) + s * math.sin(47 * t), -.5 - .8 * u, 1.3 + s * math.sin(39 * t)), (-.1, 9, 1.35), 20, roll=.08 - .16 * u + .5 * s * math.sin(31 * t))
        return {}
    return anim


def s_melt(S, T):
    """The rock itself melted: we fly low over a sea of glowing rock; stones as big as houses sink in it like sugar; Ziad on a drifting plate of crust, arm before his face."""
    o = H.goldsea(z=-.15, k=.9)
    o_ = [ball(K.pbr("t_ast", (.25, .17, .10), .9, bump=1.2, bscale=6, col2=(.12, .085, .055), cscale=2.4), None, s=.3) for _ in range(9)]
    pl = ball(K.pbr("t_crs", (.10, .045, .022), .9, bump=1.6, bscale=4, col2=(.20, .085, .035), cscale=1.8), None, (0, 0, 0), (1.05, .72, .12))
    z = H.ziad((-.55, 3.6, .1), .3)
    K.light("AREA", (-1.8, -.2, 2.6), 120, (1, .84, .60), 1.4, (-.5, 3.6, 1)).visible_glossy = False
    fl = W.Dots(180, (1, .50, .08), 4., "spk")
    q = np.random.default_rng(3).random((180, 4))

    def anim(t, lt, u):
        o.set(t, .8)
        h = o.at(-.55, 3.6)
        pl.location, pl.rotation_euler = (-.55, 3.6, h + .02), (.03 * math.sin(t), .04 * math.sin(1.3 * t), .2)
        z.location = (-.55, 3.6, h + .11)
        for i, r in enumerate(o_):
            v = (u + i * .23) % 1
            x, y = -5 + 1.45 * i, 7.5 + 2.2 * ((i * 5) % 4)
            r.location = (x, y, o.at(x, y) + .9 * (1 - 2.1 * v))
            r.scale = (.8 + .15 * (i % 3), .7, .85)
            r.rotation_euler = (.3 * t, i, .2 * t)
        a = (q[:, 2] + .25 * t) % 1
        fl.set(np.stack([-5 + 10 * q[:, 0] + .2 * np.sin(3 * t + 9 * q[:, 3]), 2.5 + 8 * q[:, 1], 4 * a], -1), .018 * (1 - a) * (.4 + q[:, 3]))
        zi(T, t, z, (.20, -.46, 1.48, .4, 1.), (-.46, -.20, 1.10, .2, .3), 1, yaw=.35, pitch=.06, brows=1., blink=lt - 1.)
        dolly(u, (1.0, -1.6, 1.5), (.25, -1.5, 1.05), (.2, 5, 1.05), (.1, 5, 1.10), 22, (.06, -.05))
        return {}
    return anim


def s_ask(S, T):
    """And where were you, Moon? In the cafe the little Moon has crept under Ziad's hat... no: into the soup bowl; two eyes look over the edge; Burghi bends to it."""
    c = U.Cafe("stage", .85)
    P.table(.42, 1.35, .72, .60)
    m = H.Moon(.25)
    b = H.burghi()
    V.lathe("bwl", [(0, 0), (.12, 0), (.13, .02), (.27, .12), (.325, .24), (.31, .245), (.25, .13), (0, .03)], U.TERRA(), None, n=90).location = (.42, 1.25, .725)

    def anim(t, lt, u):
        c.set(t)
        k = ease(seg(u, .25, .6))
        m.set(t, (.42, 1.25, .90 + .13 * k), (-.8, .4), 1.15, lt - 1.3, .8, .3, roll=.06 * math.sin(4 * t))
        bu(T, t, lt, b, -.45, 1.45, .55, look=(.9, .0), wide=.7, brow=.6, tilt=.14 * k, nod=.06, arms=(1.2, 1.7), blink=lt - .6)
        dolly(u, (.55, -1.25, 1.15), (.10, -1.15, 1.25), (.05, 1.35, 1.02), (.10, 1.35, 1.05), 23, (-.05, .05))
        return {}
    return anim


def s_ring(S, T):
    """It was in pieces that went round the Earth: a glowing ring of rocks round the molten planet; the camera flies along inside the ring; pieces knock together."""
    space(.8)
    b = H.Planet(1.7, "earth")
    n = 620
    q = np.random.default_rng(8)
    a, r = q.uniform(0, 2 * PI, n), 2.5 + 1.7 * q.random(n) ** .8
    z = q.normal(size=n) * .09
    s = .025 + .11 * q.random(n) ** 5
    m = K.pbr("t_rk", (.38, .13, .035), .8, bump=1., bscale=8, col2=(.75, .27, .035), cscale=3, emit=(1, .25, .02), es=.35)
    B = H.Bits(n, m, "rock", seed=2)
    D = W.Dots(700, (1, .50, .12), 1.6, "dsk")
    a2, r2, z2 = q.uniform(0, 2 * PI, 700), 2.4 + 2.0 * q.random(700), q.normal(size=700) * .07

    def anim(t, lt, u):
        b.set(t, (0, 9, 1.2), .2 * t, (.5, .0), .75, lt - 1.4, .3)
        w = .55 * t
        c_, s_ = math.cos(.24), math.sin(.24)
        x, y = r * np.cos(a + w * 2.6 / r), r * np.sin(a + w * 2.6 / r)
        B.set(np.stack([x, 9 + y * c_ - z * s_, 1.2 + z + y * s_ * .8], -1), s, 2 * t + 9 * z)
        x, y = r2 * np.cos(a2 + w * 2.6 / r2), r2 * np.sin(a2 + w * 2.6 / r2)
        D.set(np.stack([x, 9 + y * c_, 1.2 + z2 + y * s_ * .8], -1), .011)
        dolly(u, (-3.6, 2.4, .5), (-.8, 2.6, .9), (-.6, 9, 1.0), (.2, 9, 1.15), 22, (.16, -.05))
        return {}
    return anim


def s_birth(S, T):
    """It was born, perhaps after hours: the pieces fly together, clack, clack, into a glowing ball; it cools from gold to stone, two eyes open; the Earth behind it is very moved."""
    space(1.)
    e = H.Planet(1.5, "earth")
    m = H.Moon(.55)
    n = 260
    q = np.random.default_rng(9)
    d = q.normal(size=(n, 3))
    d /= np.linalg.norm(d, axis=1)[:, None]
    m2 = K.pbr("t_rk", (.38, .13, .035), .8, bump=1., bscale=8, col2=(.75, .27, .035), cscale=3, emit=(1, .25, .02), es=.6)
    B = H.Bits(n, m2, "rock", seed=2)
    t0 = .42 * q.random(n)

    def anim(t, lt, u):
        e.set(t, (2.0, 8.5, 1.9), .2 * t, (-.8, -.4), 1.1, lt - 2., .4, tilt=.05)
        k = np.clip((u - t0) / .16, 0, 1)
        r = lerp(3.2, .40, 1) * 0 + (3.2 * (1 - k ** 2) + .42 * k ** 2)
        a = 1.6 * (1 - k)
        x = d[:, 0] * np.cos(a) - d[:, 1] * np.sin(a)
        y = d[:, 0] * np.sin(a) + d[:, 1] * np.cos(a)
        g = ease(seg(u, .46, .58))
        B.set(np.stack([-.45 + r * x, 5 + r * y, 1.1 + r * d[:, 2]], -1), .16 * (1 - .95 * g) * (u < .60) + 1e-5, 6 * (1 - k))
        m.set(t, (-.45, 5, 1.1 + .06 * abs(math.sin(6 * t)) * seg(u, .7, .8)), (.6 * seg(u, .8, .9), .3), 1.1 * ease(seg(u, .62, .72)), lt - 9, 0, .8 * (1 - seg(u, .6, .9)) + .15, smile=1)
        m.E.scale = (max(.001, ease(seg(u, .34, .56))),) * 3
        dolly(u, (-1.5, .1, .8), (-.1, .9, 1.3), (-.2, 5, 1.1), (-.05, 5, 1.2), 22, (-.08, .06))
        return {}
    return anim


def s_soup(S, T):
    """After hours? My soup takes longer! Burghi sits by the pot, on his chin a beard of cobweb, a clock behind him runs round; the Moon taps on the lid."""
    c = U.Cafe("stage", .8)
    b = H.burghi()
    p = V.lathe("pot", [(0, 0), (.26, 0), (.31, .04), (.325, .36), (.345, .37), (.31, .375), (.30, .05), (0, .04)], H.COPPER(), None, n=90)
    p.location = (.48, 1.40, .40)
    box(O.WOOD(1), None, (.48, 1.40, .19), (.62, .5, .38), bevel=.02)
    ld = V.lathe("lid", [(.35, 0), (.35, .02), (.22, .07), (.04, .09), (.05, .13), (0, .14)], H.COPPER(), None, n=90)
    fl = [ball(glow("t_fl", (1, .42, .05), 4.), None, (.40 + .08 * i, 1.22, .385), (.03, .02, .05)) for i in range(3)]
    D = K.empty("clk", (-1.0, 2.55, 1.85))
    cyl(U.CREAM(), D, (0, 0, 0), .36, .05, (PI / 2, 0, 0))
    ring(U.GOLD(), D, (0, -.03, 0), .37, .03, (PI / 2, 0, 0))
    for i in range(12):
        box(O.INK(), D, (.30 * math.sin(PI / 6 * i), -.032, .30 * math.cos(PI / 6 * i)), (.018, .01, .05), (0, PI / 6 * i, 0), bevel=0)
    h1, h2 = K.empty("h1", (0, -.045, 0), D), K.empty("h2", (0, -.05, 0), D)
    box(O.INK(), h1, (0, 0, .09), (.024, .01, .20), bevel=0)
    box(U.TERRA(), h2, (0, 0, .13), (.014, .01, .28), bevel=0)
    m = H.Moon(.19)

    def anim(t, lt, u):
        c.set(t)
        h2.rotation_euler.y, h1.rotation_euler.y = 14 * t, 14 * t / 12
        j = abs(math.sin(7 * t))
        ld.location, ld.rotation_euler = (.48, 1.40, .775 + .025 * j), (.05 * j, .06 * math.sin(7 * t), 0)
        for i, f in enumerate(fl):
            f.scale.z = .05 * (1 + .35 * math.sin(13 * t + i))
        m.set(t, (.98, 1.25, .95 + .05 * math.sin(3 * t)), (-.9, -.4), 1.05, lt - 1., .1, .35, roll=-.1)
        bu(T, t, lt, b, -.35, 1.55, .25, look=(.8, -.3), wide=.35, brow=-.5, tilt=.16, arms=(1.1, 2.35), blink=lt - 1.4)
        dolly(u, (.55, -1.75, 1.05), (.05, -1.65, 1.15), (.02, 1.6, .98), (.0, 1.6, 1.02), 21, (.05, -.05))
        return {}
    return anim
