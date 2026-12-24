"""FILM 25, picture for the thumbnail: the clerk of the lost property office holds on to a frightened star that a black hole pulls out of his arms."""
import math

try:
    import bpy
    import kit as K
    import lost as O
    from club import bu
    from m001_knock import cam, live
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    O.back(3.2, seed=250, k=.75, w=14, h=6)
    HO = O.Hole((1.02, 2.0, 1.52), .66, .20, n=16000)
    HO.R *= .55
    for D_, c in zip(HO.D, (.9, .55)):
        D_.o.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = c
    K.light("POINT", (.75, 1.0, 1.6), 30, (1, .58, .2), .2)
    b = O.burghi()
    SR = O.Star((.08, .16, 1.10), .29, es=.60, flames=18)
    K.light("AREA", (-1.6, -1.8, 2.0), 80, (1, .84, .56), .7, (-.3, .3, 1.1)).visible_glossy = False

    def anim(t, lt, u):
        HO.set(t, 1.)
        SR.E.rotation_euler.y = -.22
        SR.set(t, (.75, .25), .0, .9, 9, 1, 1, brow=.9)
        bu(T, t, lt, b, -.50, .42, .38, z=.02, look=(.75, .10), wide=1.3, brow=-.8, tilt=-.14, arms=(1.55, 1.75), blink=9)
        cam((-.10, -1.62, 1.12), (.04, .5, 1.16), 24, roll=.05)
        return {}
    return anim
