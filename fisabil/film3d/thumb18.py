"""Thumbnail of film 18: the hat flies from Burghi head; behind them a whole wood lies flat, all trees point at us; in the sky the burst."""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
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
    A.fallen(71, 420, "dusk", 1.6, 44, 1.25, c=(0, 48), bare=.35)
    C0 = Vector((3.4, 40, 13.5))
    K.prim("uv_sphere", "fb", K.pbr("fbm", (1, .8, .4), .5, emit=(1, .72, .30), es=6.), None, loc=C0, radius=2.6, segments=60, ring_count=36)
    d = np.random.default_rng(3).random((16000, 5))
    a, q = 6.283 * (np.floor(d[:, 0] * 22) + .4 * d[:, 1]) / 22, d[:, 2] ** .7
    r = 2.4 + (7 + 9 * np.modf(np.floor(d[:, 0] * 22) * .618)[0]) * q
    W.Dots(16000, (1, .36, .03), .75, "ry").set(np.column_stack([C0.x + r * np.cos(a), 40 + 2 * d[:, 3], C0.z + r * np.sin(a) * .8]), (.03 + .085 * d[:, 4]) * (1.1 - q))
    K.light("SUN", C0, 3.2, (1, .60, .20), .03, (0, 3, 0))
    q = random.Random(3)
    A.Wood([(3.0 + q.uniform(-2.2, 2.2), q.uniform(17, 25)) for _ in range(22)], 5, kind="bare", h=(3.0, 4.4), slim=1.3)
    b = A.burghi()
    bow = bpy.data.objects["bow"]
    A.key(1.7, (-.55, 0, 1.4))

    def anim(t, lt, u):
        bu(T, t, lt, b, -.80, .1, .22, z=.1, look=(.75, .65), wide=1.35, brow=-1., tilt=-.12, arms=(2.75, 2.75), blink=9)
        bow.location, bow.rotation_euler = (.12, .02, .86), (-.1, .55, 0)
        cam((.05, -2.55, 1.02), (.14, 1.2, 1.49), 25.5, roll=.05)
        return {}
    return anim


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]
