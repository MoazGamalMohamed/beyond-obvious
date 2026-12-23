"""Thumbnail of film 15: Burghi in his cardboard ant suit, face to face with two ants as tall as he is, who have just noticed; behind them the white city."""
import math

try:
    import ants as A
    import bpy
    import kit as K
    from club import bu
    from m001_knock import cam, live
except ImportError:
    pass


def s_thumb(S, T):
    fh, GD, tick = A.garden([(-2.4, 2.6, 0, 1.8), (2.5, 2.7, 0, 1.8), (0, 4.4, 0, 2.6), (-5, 4.6, 0, 2), (5, 4.6, 0, 2)], seed=62)
    b = A.burghi()
    P = A.Ant(1.75, "guard"), A.Ant(1.75)
    K.light("AREA", (.8, -3.2, 2.6), 170, (1, .95, .80), 1.6, (0, 0, 1.1)).visible_glossy = False
    K.light("AREA", (0, 2.2, 3.2), 260, (.75, 1, .55), 2.0, (0, 0, 1.3)).visible_glossy = False

    def anim(t, lt, u):
        tick(t)
        bu(T, t, lt, b, 0, -.35, 0, z=fh(0, 0) + .02, look=(.85, .10), wide=1.2, brow=-1., tilt=.08, arms=(1.5, 1.5), blink=9)
        A.jiggle(t, .3)
        for a, s in zip(P, (-1, 1)):
            a.put(s * 2.15, .55, fh(s * 2, .5) - .10, math.pi * (s > 0) - s * .0 + (.52 if s > 0 else -.52))
            a.set(t, 0, yaw=0, pitch=-.05, jaw=.6, feel=1.5, brow=-.8, wide=.4, blink=9)
        cam((.1, -3.3, 1.05), (0, 0, 1.0), 27, roll=-.04)
        return {}
    return anim


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]
