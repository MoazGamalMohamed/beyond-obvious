"""FILM 22, picture for the thumbnail: a knight in a cooking pot, and behind him the dragon opens one eye."""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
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
    h, F = Y.land(ferns=46, seed=15, path=lambda y: .3)
    N = Y.Nodo((.95, 2.75, 0), -.42, 1.25)
    b = Y.burghi()
    LI, SP = Y.lid(), Y.spoon()
    K.light("AREA", (1.6, -.8, 2.6), 170, (1, .78, .44), 1.0, (.9, 1.6, 1.)).visible_glossy = False
    A.key(1.35, (0, .4, 1.2))

    def anim(t, lt, u):
        F.set(t, 1.)
        N.set(t, look=(-.22, -.02), jaw=.55, lid=.05, eye=(-.5, .1))
        bu(T, t, lt, b, -.52, .30, .30, look=(.85, .15), wide=1.2, brow=1, tilt=-.12, nod=-.05, arms=(1.35, 2.5), blink=9)
        Y.arm(b, LI, SP, tip=.1)
        cam((-.05, -1.95, .92), (.10, .8, 1.02), 23, roll=.05)
        return {}
    return anim
