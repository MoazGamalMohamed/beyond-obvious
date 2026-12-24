"""FILM 21, picture for the thumbnail: an employee without a brain, his map of Tokyo behind him, and a manager who cannot believe it."""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import slime as Y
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
    Y.office(1.0, map_=False, window=False, clock=None, night=False, tgt=(0, .4, 1.4))
    D_ = Y.Tokyo((0, 0, 0), .84, r=.060)
    D_.E.location, D_.E.rotation_euler = (-.42, 1.55, 1.70), (PI / 2 - .05, 0, 0)
    b = Y.burghi()
    B = Y.Blob((-.52, .10, .805), None, True, 5, 2)
    KP = Y.kepi()
    K.light("AREA", (-.4, -.6, 2.6), 60, (1, .82, .52), 1.0, (-.4, 1.5, 1.6)).visible_glossy = False
    A.key(1.5, (0, .3, 1.4))

    def anim(t, lt, u):
        D_.set(26., t)
        B.set(t, .30, .44, (.02, 0), ((-.38, -.05, .52), (.36, -.10, .34)), .14, pw=3.)
        bpy.context.view_layer.update()
        KP.location, KP.rotation_euler, KP.scale = B.at() + Vector((0, 0, -.04)), (.05, -.12, 0), (.66,) * 3
        bu(T, t, lt, b, .72, .52, -.30, z=.16, look=(-.75, .05), wide=1.2, brow=1, tilt=.12, nod=-.05, arms=(2.5, 2.6), blink=9)
        cam((.08, -1.80, 1.34), (.04, .5, 1.40), 25, roll=-.05)
        return {}
    return anim
