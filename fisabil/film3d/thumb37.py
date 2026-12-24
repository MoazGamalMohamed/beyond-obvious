"""FILM 37, picture for the thumbnail: the lawn bursts open at night in front of a lit house and a cicada as big as a man comes out, eyes red as lamps; Burghi in the golden jacket, thrown back, mouth open."""
import math
import random

try:
    import bpy
    import band as R
    import kit as K
    from band import Zeez, key
    from club import bu
    from m001_knock import cam, live
    from rogue import ball, mat
except ImportError:            # finish.py reads this file outside Blender
    pass
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    R.street(1.15, "nit37", ((.62, 2.3, .62),), 7, 26000, 1.2, 2.2)
    key(1.5, (0, 2.0, 1.))
    md = mat("n_mud2", (.19, .092, .038), .95, bump=1., bscale=10)
    r = random.Random(3)
    for i in range(46):
        a = 2 * math.pi * i / 46
        q = r.uniform(.55, .80)
        ball(md, None, (.62 + q * math.cos(a), 2.3 + .75 * q * math.sin(a), r.uniform(.0, .14)), (r.uniform(.07, .17),) * 3)
    for i in range(26):
        ball(md, None, (.62 + r.uniform(-1.3, 1.3), 2.3 + r.uniform(.4, 1.1), r.uniform(.5, 2.1)), (r.uniform(.02, .055),) * 3)
    q = Zeez("adult", 1.75)
    em = q.em.node_tree.nodes["Principled BSDF"].inputs
    em["Emission Color"].default_value, em["Emission Strength"].default_value = (1, .035, .006, 1), .75
    K.light("POINT", (.62, 1.75, .25), 46, (1, .62, .22), .25).visible_glossy = False
    b = R.burghi()

    def anim(t, lt, u):
        q.pose(1.2, (.66, 2.35, -.12), -.16, stand=1., wide=1.5, look=(-.35, -.05), wing=.80, arms=((.16, 0, .14), (-.16, 0, .14)), talk=1., tilt=.08, blink=9)
        bu(T, 1., 1., b, -.78, 1.85, .30, z=.02, look=(.8, .15), wide=1.6, brow=.95, tilt=-.14, arms=(1.9, 1.5), blink=9)
        cam((-.05, -.62, .92), (.06, 3.0, 1.12), 24, roll=.05)
        return {}
    return anim
