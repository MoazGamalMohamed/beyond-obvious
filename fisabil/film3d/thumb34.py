"""FILM 34, picture for the thumbnail: the two alive and locked, the beak shut on the arm and the claw at the throat, in the last sun; behind them the wall of sand already leans over."""
import math

try:
    import bpy
    import gobi as Y
    import kit as K
    from m001_knock import cam, live
except ImportError:            # finish.py reads this file outside Blender
    pass
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    Y.dunes("eve34", 1.05, 3, 0, flat=4.2)
    Q = Y.Proto((-.55, 2.3, 0), 1.35, 1.)
    R = Y.Raptor(s=1.)
    gr = Y.grains(420, 3)
    K.light("AREA", (-2.0, -.6, 2.1), 95, (1, .82, .55), .8, (0, 2.2, .5)).visible_glossy = False
    K.light("AREA", (2.6, 3.8, 2.4), 190, (1, .60, .20), .9, (0, 2.2, .6)).visible_glossy = False

    def anim(t, lt, u):
        Y.locked(R, Q, t, .9, .3)
        gr(t, 1., 2.)
        cam((.95, .35, .62), (.05, 2.35, .55), 24, roll=.05)
        return {}
    return anim
