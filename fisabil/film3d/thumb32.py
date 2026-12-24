"""FILM 32, picture for the thumbnail: under the ground a giant of dark rock opens her huge eyes and looks down; in front Burghi grabs his copper helmet, the little Moon hides behind him."""
import math

try:
    import bpy
    import kit as K
    import nerves as W
    import numpy as np
    import theia as H
    from club import bu
    from m001_knock import cam, live
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    g = H.Giant(12.6, 1.)
    g.light(1.35)
    H.under((.010, .030, .026))
    b = H.burghi()
    m = H.Moon(.30)
    K.light("AREA", (-2.0, -1.8, 2.6), 105, (1, .84, .58), 1.0, (-.6, 1.9, 1.0)).visible_glossy = False
    K.light("AREA", (2.4, 3.4, 2.4), 160, (1, .66, .26), 1.4, (.2, 1.9, .9)).visible_glossy = False
    D = W.Dots(90, (1, .74, .32), 1.6, "dst")
    q = np.random.default_rng(3).random((90, 4))

    def anim(t, lt, u):
        g.set(.4, .5, open_=1., look=(-.45, -.95), blink=9)
        bu(T, t, lt, b, -.78, 1.85, .30, z=.16, look=(.35, .55), wide=1.4, brow=-1, tilt=-.10, arms=(2.6, 2.5), blink=9)
        m.set(t, (.30, 1.75, .80), (.2, .7), 1.35, 9, .55, .45, roll=.08, tear=-1)
        D.set(np.stack([-5 + 10 * q[:, 0], 3 + 5 * q[:, 1], 6 * q[:, 2]], -1), .012 + .016 * q[:, 3])
        cam((-.05, -1.55, .72), (.25, 6, 2.05), 20, roll=-.03)
        return {}
    return anim
