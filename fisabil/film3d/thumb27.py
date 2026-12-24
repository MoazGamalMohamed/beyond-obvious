"""FILM 27, picture for the thumbnail: over the green ocean: the bird's huge worn-out face, Burghi in flying cap on his neck holds on for dear life."""
import math

try:
    import bpy
    import kit as K
    import godwit as P
    from club import bu
    from m001_knock import cam, live
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    P.air("dusk27", 1.15, (0, 2, 1.4))
    P.sun((26, 150, 16), 15.)
    sea = P.Sea(-2.4)
    B = P.Bird(4.2, "fly", loc=(.55, 3.0, .75), rot=-.42)
    b = P.burghi()
    P.key(1., (0, 1.8, 1.3))

    def anim(t, lt, u):
        sea.set(t, 1., .2)
        B.set(1.25, 4., .75, look=(.25, .10), wide=1.1, brow=-.9, jaw=.7, nod=.06, blink=9)
        bu(T, t, lt, b, .50, 2.25, -.10, z=1.12, look=(-.1, -.2), wide=1.3, brow=-.9, tilt=.14, arms=(2.8, 2.8), blink=9)
        cam((-.10, -1.15, 1.62), (.02, 1.8, 1.50), 23, roll=-.09)
        return {}
    return anim
