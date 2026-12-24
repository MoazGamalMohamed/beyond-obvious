"""FILM 29, picture for the thumbnail: a huge copper pot in a kitchen of rock boils without a fire; glowing raisins with worried eyes jump out of it; the chef holds the lid and is terrified."""
import math

try:
    import bpy
    import kit as K
    import oklo as U
    import f2908_recipe as E8
    from club import bu
    from m001_knock import cam, live
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    E8.cavekitchen(.95, False)
    p = U.Pot((.62, 1.55, .30), 2.15)
    b = U.burghi("chef")
    K.light("POINT", (.62, 1.35, 1.45), 30, (1, .52, .10), .3)
    K.light("POINT", (.10, .70, 1.0), 9, (1, .62, .22), .3)
    for i, (x, y, z, s, rz) in enumerate(((.32, 1.05, 1.46, 1.25, .2), (.86, 1.10, 1.62, 1.55, -.25), (1.18, 1.30, 1.34, 1.0, -.4), (.58, 1.35, 1.92, 1.0, .1), (1.20, 1.45, 1.90, .8, -.3), (.12, 1.35, 1.80, .75, .4))):
        r, m = U.raisin(None, s, (x, y, z), i)
        r.rotation_euler = (.1, .3 * (-1) ** i, rz)
        U.ES(m, .28)

    def anim(t, lt, u):
        p.set(1., .0, .35)
        p.L.location, p.L.rotation_euler = (-.30, .10, .62), (0, -.9, 0)
        bu(T, t, lt, b, -.60, 1.35, .35, look=(.9, .15), wide=1.3, brow=-1, tilt=-.14, arms=(2.6, 2.4), blink=9)
        cam((-.10, -1.05, 1.42), (.16, 1.5, 1.28), 22, roll=-.05)
        return {}
    return anim
