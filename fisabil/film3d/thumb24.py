"""FILM 24, picture for the thumbnail: the white king of the cave rises over the estate agent and his iron lid."""
import math

try:
    import bpy
    import cellar as U
    import kit as K
    from club import bu
    from m001_knock import cam, live
    lerp = K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    h = U.hall((5.4, 4.8, 3.2), (0, 1.4), seed=188, kind=1, k=1.0, doors=((-1.9, 1.4, .95), (2.0, 1.3, .85)), puddles=0, stones=5)
    KG = U.King(5.0, .40, crown=True)
    b = U.burghi(lamp=False)
    U.board("s24_sale.png", (-.66, -.42, h(-.66, -.42) - .20), .12, .98)
    K.light("AREA", (-1.5, -1.9, 1.9), 60, (1, .80, .50), .6, (0, .1, 1.1)).visible_glossy = False
    K.light("AREA", (1.7, .7, 2.3), 90, (.55, 1, .60), .5, (0, .3, 1.4)).visible_glossy = False
    U.key(1.0, (0, 0, 1.1))

    def anim(t, lt, u):
        f = lambda s: (lerp(-.10, -1.5, min(1, s / 3.4)) + .25 * math.sin(1.8 * s), .10 + .70 * s, .28 + 1.28 / (1 + (max(0, s - .25) / 1.0) ** 4))
        KG.lay(f, t, 1.2, mad=1.)
        bu(T, t, lt, b, .70, -.20, -.30, z=h(.70, -.20) - .10, look=(-.45, .75), wide=1.3, brow=-.6, tilt=-.10, nod=-.10, arms=(1.9, 2.1), blink=9)
        cam((.05, -2.85, .92), (.0, 0, .90), 25, roll=.05)
        return {}
    return anim
