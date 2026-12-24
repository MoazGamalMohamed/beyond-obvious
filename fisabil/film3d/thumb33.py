"""FILM 33, picture for the thumbnail: a burning thunder cloud hangs over the night lake like a lamp; from it hangs a lamp cord, and Burghi, keeper's cap awry, has just pulled it."""
import math

try:
    import bpy
    import kit as K
    import marac as L
    import numpy as np
    import perf as P
    from club import bu
    from m001_knock import cam, live
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    oc = L.lake(1.25)
    L.village(1.)
    st = L.Storm(c=(4.6, 26), s=1.05, h=15, base=4.6, watt=2.0, w=2.3)
    b = L.burghi()
    L.raft((-.5, 2.6, .0), 2.6, 1.8)
    x, y = .14, 2.05
    K.tube("crd", [(x + .55, 6, 6.), (x + .10, 2.6, 3.1), (x, y, 1.62)], .014, L.CREAM())
    e = K.empty("knb", (x, y, 1.52))
    K.prim("uv_sphere", "knb", L.GOLD(), e, loc=(0, 0, 0), scale=(.065, .065, .085))
    K.light("AREA", (-1.9, -.4, 2.3), 135, (1, .84, .58), .9, (-.5, 2.4, 1.2)).visible_glossy = False
    K.light("AREA", (2.6, 3.6, 2.4), 170, (1, .72, .30), 1.2, (-.4, 2.4, 1.2)).visible_glossy = False
    c = bpy.data.objects["kcp"]
    c.rotation_euler.y = .22

    def anim(t, lt, u):
        oc.set(t, .035)
        st.set(t, 2.0, [(lt, 0), (lt, 2), (lt, 4), (lt, 1)], lt, rate=0, base=.75)
        bu(T, t, lt, b, -.50, 2.4, .22, z=.04, look=(.75, .55), wide=1.45, brow=1., tilt=-.08, arms=(2.1, 2.52), blink=9)
        cam((-.05, -.55, .95), (.30, 5, 1.95), 20, roll=-.03)
        return {}
    return anim
