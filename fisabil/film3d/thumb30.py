"""FILM 30, picture for the thumbnail: the bronze box stands open on a rock under a black sun with its crown of light; a hand of gold points at the dark; Burghi grabs his head and stares at us."""
import math

try:
    import bpy
    import kit as K
    import bronze as Z
    from club import bu
    from m001_knock import cam, live
    from cola import noise  # noqa: F401
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    Z.air("ecl30", 1.25, (0, 2, 1))
    s = Z.Sun((-3.2, 30, 11.6), 2.9)
    x = Z.Box(1.75)
    x.E.location, x.E.rotation_euler = (.72, 1.95, -.05), (0, 0, -.10)
    b = Z.burghi("cook")
    K.light("POINT", (-.10, -.9, 2.9), 60, (1, .66, .28), .3)
    K.light("POINT", (-.75, .20, 1.7), 13, (1, .74, .45), .4)
    K.light("AREA", (.2, 4.2, 3.6), 160, (1, .80, .55), 1.2, (0, 1.5, .9))

    def anim(t, lt, u):
        s.set(0, t)
        x.set(.72, .72, .4, .5, 1.)
        bu(T, t, lt, b, -.98, 1.30, .38, look=(.75, .35), wide=1.3, brow=-1, tilt=-.12, arms=(2.6, 2.5), blink=9)
        cam((-.05, -1.75, 1.05), (.08, 1.5, 1.40), 24, roll=-.04)
        return {}
    return anim
