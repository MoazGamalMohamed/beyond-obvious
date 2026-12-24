"""a sheet with everybody"""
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
    from strata import ROCK, SCHIST, Bill, Book, Cliff, Eyes, Heat, Ice, Paper, River, crumbs, dirham, hb, keylight, strata
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0., f=live(s_all))]


def s_all(S, T):
    S0.library(1.2)
    p = Paper()
    pl = S0.pulpit((0, 4.3, 0))
    bk = Book((0, 4.2, 1.07), .8)
    r = River()
    i = Ice((-1.9, 2.9, 0), .9)
    c = Cliff((1.95, 2.9, 0), .9)
    h = Heat((-3.0, 3.6, 0), .9)
    dirham(None, (.2, 2.2, .1), 1.)
    S0.stamper(None, 1.).location = (.5, 2.2, 0)
    S0.bookclosed(None, (-.3, 2.3, 0), .5, (0, 0, .4))
    z = S0.ziad((-.95, 3.1, 0))
    b = S0.burghi()

    def anim(t, lt, u):
        p.put(t, (0, 4.9, .55) if t < 1.05 else (-.3, 1.6, 0), wing=0 if t < 1.05 else .6, look=(-.3, -.5))
        bk.set(1, 1., .4)
        r.put(t, [(3.4, 4.2, .1), (2.6, 3.8, .12), (3.0, 3.3, .3), (3.2, 3.4, .9), (3.1, 3.3, 1.5)])
        i.put(t)
        c.put(t, jaw=.5)
        h.put(t, jaw=.5)
        zi(T, t, z, (.36, -.36, .98, .3, -.1), (-.24, -.30, 1.0, -.1, .1), 1, yaw=.2)
        bu(T, t, lt, b, .95, 2.9, -.3)
        cam((.5, 1.4, 1.9), (0, 4.5, 1.45), 30) if t < 1.05 else cam((-.2, -1.2, 1.3), (-.1, 3.5, .9), 28)
    return anim
