"""FILM 20, picture for the thumbnail: the pilot falls upwards through the thunder cloud, Burghi watches from his lift."""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import store as I
    import taiga as A
    import club as Q
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import radio as D
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Quaternion, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
    mat = R.mat
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    A.air("volt", 1.5)
    SH = I.Shaft("storm", r=6.4, seed=3, front=-9, n=120, span=20, k2="dark")
    p, ch = I.Pilot((-.55, .0, .15), .15, 1.15), I.Chute(None, 2.0, 1.9)
    B = [I.Bolt((-3.4, 4, 5), (-2.6, 2.6, -2), 5, .05, .15, 14, 6, watt=700), I.Bolt((3.4, 5, 5), (2.9, 3.6, -2), 9, .04, .15, 14, 6, watt=350)]
    L_ = I.Lift(loc=(1.95, 1.7, .15), lamp=120)
    L_.dial(.98)
    b = I.burghi()
    WM = I.warm(700, ((-1.9, 1.3), (-.4, 2.2), (-1, 4)), 5)
    K.light("AREA", (-.4, -2.2, .2), 130, (1, .62, .24), 1.2, (-.5, 0, 1.6)).visible_glossy = False
    I.key(1.4, (0, 0, 1.6))

    def anim(t, lt, u):
        SH.set(1.3 * lt)
        WM(lt, 5., .1)
        for x in B:
            x.on(1.)
        a = .16
        p.E.rotation_euler = (0, a, .12)
        p.pose(t + .4, ((-.40, -.12, 1.80), (.40, -.12, 1.80)), 1.3, 6)
        p.look(.0, .1, 1, 1)
        for e_, q in p.EY:
            e_.scale = (1.35,) * 3
        ch.E.location, ch.E.rotation_euler = (-.25, .1, 1.75), (0, .12, 0)
        ch.set(1, lt, .8)
        ch.glow(.18)
        bu(T, t, lt, b, 1.62, .95, -.25, z=.18, look=(-.7, .5), wide=1.15, brow=.8, nod=-.12, tilt=-.10, arms=(2.6, 2.7), blink=9)
        cam((.15, -3.0, .60), (.28, 0, 1.55), 26, roll=-.07)
        return {}
    return anim
