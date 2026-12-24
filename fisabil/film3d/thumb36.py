"""FILM 36, picture for the thumbnail: the glowing stranger shoots through the lanes of the roundabout right over Burghi the traffic policeman, who holds up his palm: stop!"""
import math

try:
    import bpy
    import kit as K
    import lost as O
    import radar as R
    from club import bu
    from m001_knock import cam, live
    from radar import Mumu, Round, Siren, Trail, key, road
except ImportError:            # finish.py reads this file outside Blender
    pass
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    ST = O.stars(700, 5, 70, 1.6, up=True)
    road("nit36", 1.2)
    key(1.5, (-.5, 1.9, 1.))
    Q = Round((1.1, 6.6, 0), 1.0, 520)
    m = Mumu("cigar", .62)
    TR = Trail(900, (1, .56, .12), 3.0, 4)
    l_ = K.light("POINT", (.55, 1.9, 1.6), 60, (1, .58, .18), .2)
    l_.visible_glossy = False
    b = R.burghi()
    sr = Siren(bpy.data.objects["b_head"], (.0, .06, .60), 1.4, 40)

    def anim(t, lt, u):
        ST(1.)
        Q.set(.6)
        sr.set(.7)
        m.E.location, m.E.rotation_euler = (.72, 2.6, 1.55), (.6, .12, .30)
        TR.set((1.0, 2.75, 1.52), (-1, -.30, .10), 4.2, .16, 1.5)
        bu(T, 1., 1., b, -.60, 1.95, .16, z=.02, look=(.8, -.05), wide=1.6, brow=.95, tilt=.08, arms=(.7, 2.2), blink=9)
        cam((-.02, -.20, .98), (.10, 3.0, 1.20), 24, roll=-.05)
        return {}
    return anim
