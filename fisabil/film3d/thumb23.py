"""FILM 23, picture for the thumbnail: a bridegroom made of ice, a wedding planner in despair."""
import math
import random

try:
    import bpy
    import cast as C
    import frost as X
    import taiga as A
    import kit as K
    import numpy as np
    import rain as R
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
    h = X.wood("snow", "wnight", 1.05, 5, trees=14, clear=2.0, near=3.0)
    X.Lanterns((-2.6, 1.9, 2.05), (2.6, 2.0, 2.2), 8, .40, .14, 1, 12).set(0, 1.)
    SN = X.Fall(460, ((-4, 4), (-1.0, 6), 4.), seed=5)
    b = X.burghi()
    F = X.Frog((-.42, -.70, .74), .42, 1.45)
    K.prim("cylinder", "st", mat("x_stu", (.17, .10, .05), .9, bump=1.6, bscale=9, col2=(.09, .055, .03), cscale=3), None, loc=(-.42, -.70, .32), radius=.50, depth=.84, vertices=40)
    CK = X.cake(s=.95)
    K.light("AREA", (-1.9, -1.5, 1.8), 55, (.55, 1, .80), .8, (1.1, 1.5, 1.1)).visible_glossy = False
    A.key(1.35, (0, 0, 1.0), cool=(.4, 1, .8))

    def anim(t, lt, u):
        SN(t, .6)
        F.set(ice=1, breathe=0)
        bu(T, t, lt, b, .50, .30, -.25, z=h(.50, .3) + .16, look=(-.6, -.45), wide=1.2, brow=1, tilt=.12, nod=.05, arms=(1.75, 2.0), blink=9)
        bpy.context.view_layer.update()
        CK.location = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((.05, -.04, .05))
        cam((-.02, -2.35, 1.10), (.05, 0, .98), 24, roll=-.05)
        return {}
    return anim
