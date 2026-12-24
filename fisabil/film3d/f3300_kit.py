"""FILM 33, test sheet of the kit."""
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
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_a)), dict(t0=1, f=live(s_b)), dict(t0=2, f=live(s_c)), dict(t0=3, f=live(s_d)), dict(t0=4, f=live(s_e)), dict(t0=5, f=live(s_f)), dict(t0=6, f=live(s_g)), dict(t0=7, f=live(s_h)), dict(t0=8, f=live(s_i))]


def s_a(S, T):
    oc = L.lake()
    L.village()
    st = L.Storm()
    c = L.canoe()
    b, z = L.burghi(), L.ziad((0, 0, 0), .5)
    K.light("AREA", (-2.0, -.6, 2.4), 60, (1, .80, .50), 1., (0, 3, 1)).visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .04)
        st.set(t, 1, [(.45, 1)], u)
        c.location = (0, 3.4, .02)
        z.location = (-.45, 3.4, .06)
        zi(T, t, z, (.44, -.30, 1.25, .1, .8), RR, 1, yaw=.2, blink=9)
        bu(T, t, lt, b, .48, 3.4, -.2, z=.08, look=(0, .5), arms=(1.4, 1.8), blink=9)
        dolly(u, (-.5, -2.4, 1.35), (-.4, -2.4, 1.35), (.05, 6, 1.9), (.1, 6, 1.9), 19)
        return {}
    return anim


def s_b(S, T):
    oc = L.lake()
    st = L.Storm(s=.9)
    r = L.raft((0, 3, .28))
    d = L.desk(r, (.2, .1, 0))
    L.lamp(d, (-.42, .1, .74), 12)
    R = L.Register(d, (.08, -.04, .742), .85, .1, tilt=.0)
    c = L.Clock(r, (1.3, .5, 0), 1., -.25)
    b = L.burghi()
    K.light("AREA", (-2.0, -.6, 2.8), 90, (1, .80, .50), 1., (0, 3, 1)).visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .04)
        st.set(t, 1)
        R.set(11, .3)
        c.set(7.02, u)
        bu(T, t, lt, b, .2, 3.75, 0, z=.30, look=(-.2, -.6), arms=(1.4, 1.6), blink=9)
        dolly(u, (-.3, -.6, 2.0), (-.2, -.6, 2.0), (.3, 3.2, 1.05), (.3, 3.2, 1.05), 22)
        return {}
    return anim


def s_c(S, T):
    P.air("nit33", .5)
    s = L.Swamp((0, 2.6, 0))
    L.reeds(50, ((-3, 3), (3.2, 5)), gap=0)
    K.light("SPOT", (0, .8, 3.6), 260, (1, .80, .44), .1, (0, 2.4, .5)).visible_glossy = False
    b = L.burghi()

    def anim(t, lt, u):
        s.set(t, (.3, .1), .8, 9, .4, .7)
        bu(T, t, lt, b, -1.2, 2.0, .5, look=(.8, 0), arms=(1.4, 1.9), blink=9)
        dolly(u, (.1, -2, 1.3), (.1, -2, 1.3), (-.1, 2.4, .85), (-.1, 2.4, .85), 24)
        return {}
    return anim


def s_d(S, T):
    P.air("dsk33", 1.)
    E, h, j, pu = L.cow((-1.1, 3, 0), .5)
    L.stoneguy((.2, 2.6, 0))
    L.owl(None, (1.0, 2.4, 0))
    L.balloon(.6).location = (1.7, 3.2, 1.2)
    L.cup(None, (2.0, 2.4, 0))
    k, f = L.kite(None, .8)
    k.location = (-2.0, 3.2, 1.9)

    def anim(t, lt, u):
        f(t)
        dolly(u, (0, -2.4, 1.3), (.1, -2.4, 1.3), (0, 2.8, .8), (0, 2.8, .8), 22)
        return {}
    return anim


def s_e(S, T):
    o = L.ridgeland()
    w = L.Wind(lambda v, j: (-3 + .24 * j, lerp(-4, 12, v), .5 + .4 * math.sin(3 * v + j) + 3.5 * v ** 3), name="wda")

    def anim(t, lt, u):
        o.set(t, .02)
        w.set(t)
        dolly(u, (0, -9, 10), (.2, -9, 10), (0, 13, .5), (0, 13, .5), 24)
        return {}
    return anim


def s_f(S, T):
    oc = L.lake(1., "day33")
    L.village(lit=False)
    z = L.ziad((0, 2.6, .1), .2)

    def anim(t, lt, u):
        oc.set(t, .04)
        zi(T, t, z, RL, RR, 1, yaw=.2, blink=9)
        dolly(u, (-.5, -2.4, 1.35), (-.4, -2.4, 1.35), (.05, 6, 1.4), (.1, 6, 1.4), 19)
        return {}
    return anim


def s_g(S, T):
    oc = L.lake(1., "dry33")

    def anim(t, lt, u):
        oc.set(t, .04)
        dolly(u, (-.5, -2.4, 1.35), (-.4, -2.4, 1.35), (.05, 6, 1.4), (.1, 6, 1.4), 19)
        return {}
    return anim


def s_h(S, T):
    b = L.burghi()
    P.air("dwn33", 1.)

    def anim(t, lt, u):
        bu(T, t, lt, b, 0, 1.6, .0, look=(0, 0), arms=(1.4, 1.9), blink=9)
        dolly(u, (.2, -.4, 1.5), (.2, -.4, 1.5), (0, 1.6, 1.15), (0, 1.6, 1.15), 24)
        return {}
    return anim


def s_i(S, T):
    oc = L.lake()
    st = L.Storm()

    def anim(t, lt, u):
        oc.set(t, .04)
        st.set(t, 1, [(0, 0), (0, 3)], 0)
        dolly(u, (0, -2.4, 1.35), (0, -2.4, 1.35), (.05, 6, 2.9), (.1, 6, 2.9), 24)
        return {}
    return anim
