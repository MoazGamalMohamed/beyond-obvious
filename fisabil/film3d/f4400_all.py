"""test"""
import math
import random

try:
    import aqua as AQ
    import bpy
    import bronze as Z
    import cola as CO
    import frost
    import godwit as P
    import grove as GR
    import kit as K
    import lost as O
    import marac as L
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import plug as Q
    import punch as R
    import taiga as A
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import cam, live
    from milpa import glow
    import strata as S0
    import taxi as T0
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, clouds, cobbles, house, stars, street
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    return [dict(t0=0., f=live(s_a)), dict(t0=2., f=live(s_b)), dict(t0=4., f=live(s_c)), dict(t0=6., f=live(s_d))]


def s_a(S, T):
    P.air("morn44", 1.2)
    sea = Sea()
    isl = Isle((4.2, 19, -.3), 1.25)
    tx = Taxi(1.)
    bm = Boom()
    b, z = T0.burghi(), T0.ziad()
    for o in (b, z, bm.E):
        tx.ride(o)
    keylight(1.2, (0, 3, 1.2))
    c = clouds()

    def anim(t, lt, u):
        c(t)
        sea.put(t)
        isl.put(t, 1.)
        tx.put(t, (0, 3.2, .35), .25, .03, .04 * math.sin(t), km=1234)
        bm.put(t, (0, 1.0, .25), .95, look=(0, .1), jaw=.3)
        bu(T, t, lt, b, -.33, -.15, 0, z=.12, look=(.3, 0), wide=1., brow=.5, arms=(1.2, 1.2), blink=9)
        z.location = (.36, -.10, .13)
        zi(T, t, z, (.34, -.36, 1.12, .3, .3), (-.24, -.36, 1.02, 0, 0), 1, yaw=-.3, brows=.6, blink=9)
        dolly(u, (-.3, -1.2, 1.7), (.1, -1.2, 1.7), (0, 3.2, 1.2), (0, 3.2, 1.25), 24, (0, 0))
        return {}
    return anim


def s_b(S, T):
    P.air("town44", 1.1)
    cobbles()
    street()
    n = Needle((-1.0, 3., 0), 1.7)
    d = Dusty()
    bm = Boom("b2")
    keylight(1.2, (0, 3, 1.))

    def anim(t, lt, u):
        n.put(t, lambda s: .1 * math.sin(3 * s) + 1.0 * math.exp(-((s - .5) / .06) ** 2))
        d.put(t, (.65, 2.7, 0), -.2, arm=.8)
        bm.put(t, (1.75, 3., 0), .6, -.3, clear=.6)
        dolly(u, (0, -1.2, 1.4), (.1, -1.2, 1.4), (0, 3.2, 1.0), (0, 3.2, 1.), 26, (0, 0))
        return {}
    return anim


def s_c(S, T):
    P.air("spc44", 1.)
    stars()
    G_ = Earth(1.3, (0, 4, 1.2))
    hs = [G_.hoop() for _ in range(4)]

    def anim(t, lt, u):
        G_.E.rotation_euler = (0, 0, -1.3)
        for i, h in enumerate(hs):
            G_.lay(h, .4 + .5 * i)
        dolly(u, (0, -1.2, 1.4), (.1, -1.2, 1.4), (0, 4, 1.2), (0, 4, 1.2), 30, (0, 0))
        return {}
    return anim


def s_d(S, T):
    P.air("sun44", 1.1)
    sea = Sea()
    isl = Isle((0, 14, -.3), 1.3, full=False, face=True)
    keylight(.8, (0, 3, 1.2))

    def anim(t, lt, u):
        sea.put(t)
        isl.put(t, .3)
        dolly(u, (0, -1.2, 1.7), (.1, -1.2, 1.7), (0, 6, 1.6), (0, 6, 1.6), 26, (0, 0))
        return {}
    return anim
