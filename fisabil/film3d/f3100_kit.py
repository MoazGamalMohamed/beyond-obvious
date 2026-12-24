"""kit test"""
import math
import random

try:
    import bpy
    import bronze as Z
    import cola as CO
    import godwit as P
    import kit as K
    import lost as O
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import taiga as A
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    return [dict(t0=0., f=live(s_a)), dict(t0=2., f=live(s_b)), dict(t0=4., f=live(s_c)), dict(t0=6., f=live(s_d)), dict(t0=8., f=live(s_e)), dict(t0=10., f=live(s_f)), dict(t0=12., f=live(s_g)), dict(t0=14., f=live(s_h)), dict(t0=16., f=live(s_i)), dict(t0=18., f=live(s_j)), dict(t0=20., f=live(s_k)), dict(t0=22., f=live(s_l))]


def s_a(S, T):
    c = U.Cafe("stage", crowd=5)
    b = U.burghi()
    z = U.ziad((.75, 1.9, 0), -.2)
    f = U.Fish(1., (-.95, 1.7, .65))
    U.barrel((-.95, 1.7, 0))
    U.mic((.05, 1.25, 0), .82)

    def anim(t, lt, u):
        c.set(t, 1.)
        f.set(t, .3)
        bu(T, t, lt, b, -.1, 1.75, .0, arms=(1.5, 2.2))
        zi(T, t, z, RL, RR, 1)
        dolly(u, (-.5, -2.1, 1.5), (.3, -2., 1.4), (0, 1.7, 1.1), (.1, 1.7, 1.1), 22)
        return {}
    return anim


def s_b(S, T):
    c = U.Cafe("window")
    b = U.burghi()

    def anim(t, lt, u):
        c.set(t)
        bu(T, t, lt, b, .3, 1.75, .2)
        dolly(u, (-.5, -1.1, 1.3), (.3, -1., 1.4), (0, 1.7, 1.1), (.1, 1.7, 1.1), 20)
        return {}
    return anim


def s_c(S, T):
    P.air("sto31", 1.)
    o = U.Ocean(U.GLASSW(1))
    r = U.Rig((0, 14, 0))
    rn = U.rain(400)

    def anim(t, lt, u):
        rn(t)
        o.set(t, 1., (6.5, 17, 2.5, 6.))
        r.L.set(t, length=4.)
        dolly(u, (-3, -3, 3.), (-2., -3, 3.), (0, 14, 3.5), (0, 14, 3.5), 24)
        return {}
    return anim


def s_d(S, T):
    P.air("sto31", 1.)
    o = U.Ocean(U.GLASSW(1))
    l = U.liner((0, 0, 0), .8)

    def anim(t, lt, u):
        o.set(t, .8, (7, 20, 3, 6.))
        o.ride(l, -.5, 10, .5, .8, .1)
        dolly(u, (-3, -2, 2.2), (-2., -2, 2.4), (0, 12, 2.5), (0, 12, 2.5), 22)
        return {}
    return anim


def s_e(S, T):
    P.air("day31", 1.)
    o = U.Ocean(U.GLASSW(2))
    U.skerry((2, 13, -1.2), 3.6, 2.6)
    E, R_, pn, bm = U.lighthouse(None, (2, 13, 1.1), 1.)

    def anim(t, lt, u):
        o.set(t, .5)
        bm.rotation_euler.z = t
        dolly(u, (-3, -2, 1.5), (-2., -2, 1.7), (1, 13, 3.8), (1, 13, 3.8), 22)
        return {}
    return anim


def s_f(S, T):
    P.air("har31", 1.)
    K.light("AREA", (-2, -2, 3), 100, (1, .8, .5), 1., (0, 1.7, 1))
    x = U.laser(None, (.4, 1.6, 1.9), 1.6)
    b = U.Buoy(1., None, (-.6, 1.8, .6))

    def anim(t, lt, u):
        x.set(t, (0, .6), length=1., tilt=-.9)
        b.set(t, (.5, .2), .5)
        dolly(u, (-.3, -1.2, 1.2), (.3, -1.2, 1.2), (0, 1.7, 1.1), (0, 1.7, 1.1), 22)
        return {}
    return anim


def s_g(S, T):
    P.air("spc31", 1.)
    s, w = U.satellite((0, 3, 1.2), .8)

    def anim(t, lt, u):
        s.rotation_euler = (.2, .3, -.6 + .3 * u)
        dolly(u, (-.8, -2.2, 1.8), (.3, -2.2, 1.6), (.5, 3, 1.2), (.5, 3, 1.2), 22)
        return {}
    return anim


def s_h(S, T):
    P.air("day31", 1.)
    U.planks(-3, 9, 7, across=True)
    p = U.Pool()

    def anim(t, lt, u):
        p.set(t, lambda x, y: .10 * np.sin(4 * x + 3 * t) + 1.1 * np.exp(-(x * x + y * y) / .10), lambda b, t: .3 * math.sin(3 * t + b))
        p.jet(.3)
        dolly(u, (-1.5, -2.2, 2.4), (.3, -2.2, 2.4), (0, 3, .5), (0, 3, .5), 21)
        return {}
    return anim


def s_i(S, T):
    c = U.Cafe("stage")
    U.paperstage()
    p = U.Paper()
    h = U.papership()

    def anim(t, lt, u):
        c.set(t)
        p.set(t, 1., (3, .4, .9))
        h.location = (-.6, 2.0 + .16 * 2.5, .75)
        dolly(u, (-.5, -1.5, 1.4), (.3, -1.5, 1.4), (0, 1.7, 1.2), (0, 1.7, 1.2), 20)
        return {}
    return anim


def s_j(S, T):
    c = U.Cafe("stage")
    e = U.board((.4, 2.0, 0))
    q = np.linspace(-.7, .7, 80)
    k = U.Chalk(np.column_stack([q, 1.05 + .55 * np.exp(-(q / .25) ** 2)]), e)
    U.number("10000", .2, U.CHALK(), e, (.4, -.03, 1.72), ext=.002)
    f = U.Fish(1.6, (-.8, 1.5, .5))

    def anim(t, lt, u):
        c.set(t)
        k.set(min(1, 2 * u))
        f.set(t, 1., (0, 0), .5)
        dolly(u, (-.5, -1.0, 1.4), (.3, -1.0, 1.4), (0, 1.7, 1.2), (0, 1.7, 1.2), 20)
        return {}
    return anim


def s_k(S, T):
    c = U.Cafe("hall", crowd=7)

    def anim(t, lt, u):
        c.set(t, 1.)
        dolly(u, (-.5, -1.0, 1.4), (.3, -1.0, 1.4), (0, 2.6, .8), (0, 2.6, .8), 20)
        return {}
    return anim


def s_l(S, T):
    P.air("daw31", 1.)
    o = U.Ocean(U.GLASSW(2))
    b = Z.Boat(1.1, False)

    def anim(t, lt, u):
        o.set(t, .8, (3.4, 11, 1.6, 4.))
        o.ride(b.E, 0, 7.5, .3)
        dolly(u, (-1.5, -2, 1.5), (-1., -2, 1.7), (0, 9, 1.6), (0, 9, 1.6), 22)
        return {}
    return anim
