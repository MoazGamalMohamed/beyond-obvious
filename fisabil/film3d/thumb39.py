"""FILM 39, picture for the thumbnail: Burghi, eyes like plates, holds up the dripping plug; behind and below him the whole lake runs into one hole, barges, tower and all."""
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

SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    at = (1.25, 6.6, 0)
    Q.shore("hol39", 1.2, n=11, y=22., x=(-24, 24))
    L.key(1.15)
    lk = whirl(at, 3.1, 190, (22, 20), 2.6, 12)
    BG = [Q.Barge(i % 3, .62) for i in range(6)]
    tw = Q.Tower((at[0] + .25, at[1] + .1, -1.5), .62)
    tw.E.rotation_euler = (.12, .34, .3)
    b = Q.burghi()
    pl = Plug(1.75, 34)
    dr = W.Dots(16, (.70, .80, .50), .3, "g_dr")
    q = np.random.default_rng(2).random((16, 3))
    K.light("AREA", (-1.9, -.7, 3.2), 60, (1, .88, .66), 1.0, (-.6, 1.4, 2.0)).visible_glossy = False

    def anim(t, lt, u):
        lk(3., 1.)
        for i, g in enumerate(BG):
            r, a = 3.3 - .42 * i, .2 + 1.05 * i
            x, y = at[0] + r * math.cos(a), at[1] + r * math.sin(a)
            g.E.location = (x, y, lk.h(x, y, 3., 1.) + .06)
            sl = (lk.h(x + .3 * math.cos(a), y + .3 * math.sin(a), 3., 1.) - lk.h(x - .3 * math.cos(a), y - .3 * math.sin(a), 3., 1.)) / .6
            g.E.rotation_euler = (min(.9, .8 * sl), .1, a + PI / 2 + .25)
        bu(T, 1., 1., b, -.62, 1.20, .16, z=1.02, look=(.45, -.05), wide=1.6, brow=.95, tilt=-.10, arms=(1.5, 1.35), blink=9)
        p = (-.16, .86, 1.66)
        pl.E.location, pl.E.rotation_euler = p, (.55, -.12, .3)
        tp = pl.top()
        pl.chain([tuple(tp), (tp[0] + .12, tp[1], tp[2] + .10), (tp[0] + .24, tp[1] + .03, tp[2] - .06), (tp[0] + .22, tp[1] + .1, .9)])
        dr.set(np.column_stack([p[0] + .4 * (q[:, 1] - .5), p[1] - .1 * q[:, 2], p[2] - .05 - .6 * q[:, 0]]), .010)
        cam((.0, -1.15, 2.75), (.18, 3.0, 1.02), 24, roll=-.05)
        return {}
    return anim
