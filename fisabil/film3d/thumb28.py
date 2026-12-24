"""FILM 28, picture for the thumbnail: out of the kitchen basin rises the strict face of the blue fish, eyebrows down; beside her Burghi holds the death certificate and is terrified."""
import math

try:
    import bpy
    import kit as K
    import store as V
    import slime as Q
    import cola as CO
    from club import bu
    from m001_knock import cam, live
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    CO.basin()
    F, act = CO.cola(None, 2.9)
    b = CO.burghi()
    c = CO.cert(None, .62, .76, "s28_dead.png")

    def anim(t, lt, u):
        F.location, F.rotation_euler = (1.15, 2.05, 1.12), (0, .42, .62)
        act(t, .05, .9, .55, (.55, .05), 9)
        c.location, c.rotation_euler = (-.10, .82, 1.02), (-.10, .12, .10)
        bu(T, t, lt, b, -.66, 1.22, .30, look=(.9, .25), wide=1.3, brow=-.9, tilt=-.12, arms=(2.6, 1.3), blink=9)
        cam((-.12, -1.10, 1.50), (.10, 1.5, 1.30), 22, roll=-.06)
        return {}
    return anim
