"""Thumbnail of film 19: a huge guilty tomato on black lava, caught by the officer; behind them the young volcano."""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import island as I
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
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi


def s_thumb(S, T):
    I.lava(look="pre", k=1.5, seed=9, amp=.10, clear=2.6, up=lambda x, y: 0)
    V_ = I.Volcano((1.2, 30, -1.2), 1.15)
    TM = I.Tomato((.92, .55, -.55), 3.0)
    TM.E.rotation_euler.z = -.30
    b = I.burghi()
    B = I.Barrier((-2.05, -.35, -.62), 4.6, h=1.0)
    I.key(1.8, (0, .4, 1.1))

    def anim(t, lt, u):
        V_.act(6. + lt)
        B.set(.06)
        TM.act(.8, (-.95, .55), 1.1, .15)
        bu(T, t, lt, b, -.80, .35, .42, z=.0, look=(.85, .05), wide=1.35, brow=-1., tilt=.10, arms=(2.75, 1.9), blink=9)
        cam((.02, -2.7, 1.05), (.06, 1.0, 1.10), 25, roll=-.04)
        return {}
    return anim


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]
