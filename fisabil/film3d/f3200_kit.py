"""FILM 32, test sheet of the kit."""
import math

try:
    import bpy
    import kit as K
    import lost as O
    import numpy as np
    import rogue as U
    import theia as H
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, dolly
except ImportError:
    pass
PI = math.pi
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_a)), dict(t0=1, f=live(s_b)), dict(t0=2, f=live(s_c)), dict(t0=3, f=live(s_d)), dict(t0=4, f=live(s_e)), dict(t0=5, f=live(s_f)), dict(t0=6, f=live(s_g)), dict(t0=7, f=live(s_h)), dict(t0=8, f=live(s_i)), dict(t0=9, f=live(s_j))]


def s_a(S, T):
    c = U.Cafe("stage", .8)
    H.hole((.0, 1.2, 0))
    m = H.Moon(.30)
    b, z = H.burghi(), H.ziad((-1.0, 1.9, 0), .3)

    def anim(t, lt, u):
        c.set(t)
        m.set(t, (.95, 1.6, .33), (-.6, .3), 1., 9, .7, .5, tear=.6)
        bu(T, t, lt, b, .15, 2.1, 0, look=(.5, 0), arms=(1.4, 1.6), blink=9)
        zi(T, t, z, RL, RR, 1, yaw=.4, blink=9)
        dolly(u, (.1, -1.6, 1.3), (.1, -1.6, 1.3), (0, 1.8, 1.0), (0, 1.8, 1.0), 24)
        return {}
    return anim


def s_b(S, T):
    H.under()
    K.light("AREA", (-2, -1, 3), 160, (1, .8, .5), 1.2, (0, 2, 1))
    K.light("AREA", (2, 0, 2), 80, (.5, .9, .8), 1.2, (0, 2, 1))
    m = [H.Moon(.55) for _ in range(3)]

    def anim(t, lt, u):
        for i, q in enumerate(m):
            q.set(t, (-1.3 + 1.3 * i, 2, 1), ((.6, .5), (0, 0), (-.5, -.4))[i], (1, 1.2, .5)[i], 9, (1, 0, .4)[i], (0, .4, 1)[i], tear=(.5, -1, -1)[i])
        cam((0, -1.4, 1.1), (0, 2, 1), 28)
        return {}
    return anim


def s_c(S, T):
    U.P.air("spc32", 1.)
    O.stars(500, big=2.4)(0)
    p = [H.Planet(1.3, "theia"), H.Planet(1.3, "earth"), H.Planet(.5, "teal"), H.Planet(.5, "jade"), H.Planet(.45, "sand"), H.Planet(.45, "sun")]

    def anim(t, lt, u):
        for i, (q, x) in enumerate(zip(p, ((-1.7, 6, 1.6), (1.7, 6, 1.6), (-3.4, 7, .2), (-1.2, 7, -.2), (1.0, 7, -.2), (3.2, 7, .1)))):
            q.set(t, x, .3 * t + i, (.3, .2), 1, 9, .3 * (i % 2))
        cam((0, -2.5, 1.3), (0, 6, 1.1), 24)
        return {}
    return anim


def s_d(S, T):
    H.under()
    K.light("AREA", (-3, -2, 4), 300, (1, .8, .5), 1.6, (0, 3, 1.5))
    K.light("AREA", (3, 0, 2), 120, (.5, .9, .8), 1.6, (0, 3, 1.5))
    p = H.Pod()
    b, z = H.burghi(), H.ziad((0, 0, 0), .1)
    m = H.Moon(.20)

    def anim(t, lt, u):
        p.set(t, (0, 3, 1.3))
        x = p.at(.42, .1)
        z.location = p.at(-.40, .15)
        bu(T, t, lt, b, x[0], x[1], 0, z=x[2], look=(0, 0), arms=(1.6, 1.6), blink=9)
        zi(T, t, z, RL, RR, 1, blink=9)
        m.set(t, p.at(.0, -.72, 1.05), (0, 0), 1, 9, 0, .5)
        cam((-.6, -2.6, 2.6), (0, 3, 2.1), 24)
        return {}
    return anim


def s_e(S, T):
    H.cave()
    b = H.burghi(30)

    def anim(t, lt, u):
        bu(T, t, lt, b, .5, 1.6, .2, look=(-.5, .5), arms=(2.2, 1.6), blink=9)
        cam((-.3, -2.6, 1.3), (0, 2, 1.4), 19)
        return {}
    return anim


def s_f(S, T):
    o = H.goldsea()
    p = H.Pod(.6)

    def anim(t, lt, u):
        o.set(t, .8)
        p.set(t, (.6, 6, 1.0))
        cam((0, -1.5, 1.3), (0, 6, 1.4), 21)
        return {}
    return anim


def s_g(S, T):
    g = H.Giant(13)
    g.light()
    b = H.burghi()
    m = H.Moon(.2)

    def anim(t, lt, u):
        g.set(t, 1, 0)
        bu(T, t, lt, b, .5, 4.6, PI - .3, blink=9, arms=(1, 1))
        m.set(t, (-.4, 4.6, .4), lit=.5, yaw=PI)
        cam((0, -4, 1.3), (0, 10, 3.6), 21)
        return {}
    return anim


def s_h(S, T):
    g = H.Giant(13)
    g.light()

    def anim(t, lt, u):
        g.set(t, 1, 1, (-.5, -.6))
        cam((2, 1, 1.3), (0, 10, 4.0), 21)
        return {}
    return anim


def s_i(S, T):
    U.P.air("spc32", 1.)
    E, L = H.cutaway((0, 6, 1.2))
    r = [H.Runner(.9, i) for i in range(3)]

    def anim(t, lt, u):
        for i, q in enumerate(r):
            q.set(t, (-1.2 + 1.2 * i, 1.5, -.1), 1, (0, 0, 1)[i], (0, 0), (0, .8, 0)[i])
        cam((0, -2.0, 1.2), (0, 6, 1.0), 24)
        return {}
    return anim


def s_j(S, T):
    U.P.air("spc32", 1.)
    s = H.belt()
    e = [H.everest(None, (-1.6 + .1 * (i % 2), 5, -.6 + .7 * i), 1, i + 1) for i in range(3)]
    G = H.Bits(60, K.pbr("t_dia", (.55, .80, .70), .03, coat=1.), "gem")
    q = np.random.default_rng(1).random((60, 3))

    def anim(t, lt, u):
        s(t)
        G.set(np.stack([.6 + 2 * q[:, 0], 4 + q[:, 1], 2 * q[:, 2]], -1), .10, t + 6 * q[:, 0])
        cam((0, -2.0, 1.0), (0, 6, 1.0), 24)
        return {}
    return anim
