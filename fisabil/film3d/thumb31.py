"""FILM 31, picture for the thumbnail: a green wall of water with a white edge and two huge eyes leans over a small boat; Burghi in the boat grabs his head and stares at us."""
import math

try:
    import bpy
    import bronze as Z
    import godwit
    import kit as K
    import oklo as OK
    import lost as O
    import rogue as U
    from club import bu
    from m001_knock import cam, live
    from rogue import ball, lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    godwit.air("har31", 1.25)
    o = U.Ocean(U.GLASSW(1), (-40, 40), (-3, 60), (300, 300), 0., 4000, pw=1.4)
    K.light("AREA", (-9, 3, 12), 2300, (1, .80, .50), 4., (0, 13, 4)).visible_glossy = False
    K.light("AREA", (5, 24, 12), 5200, (.50, 1, .70), 6., (0, 13, 5)).visible_glossy = False
    K.light("AREA", (-1.6, -2.2, 3.4), 90, (1, .82, .58), 1.0, (-.8, 1.8, 1.1))
    b = U.burghi()
    bt = Z.Boat(1.0, False)
    for q in list(bt.E.children):                               # no mast in front of the eyes
        if q.name[:3] in ("btm", "bts", "spo"):
            bpy.data.objects.remove(q)
    ey = []
    for q in (-1, 1):
        e = K.empty("tye", (1.75 + q * 1.02, 10.0, 4.55), None)
        e.rotation_euler = (.30, 0, 0)
        ball(O.IVOR(), e, s=(.86, .42, 1.02))
        p = ball(O.INK(), e, (-.30, -.38, -.40), (.36, .14, .44))
        ball(O.IVOR(), e, (-.36, -.52, -.18), (.09, .05, .10))
        ey.append((e, p))

    def anim(t, lt, u):
        o.set(t + 2.2, .34, (7.6, 13.2, 3.2, 8., .35), .62, 2.0)
        h = o.at(-.80, 1.9)
        bt.E.location, bt.E.rotation_euler = (-.55, 1.95, h + .10), (-.05, .12, .10)
        bu(T, t, lt, b, -.80, 1.9, .22, z=h + .36, look=(.25, .15), wide=1.35, brow=-1, tilt=-.10, arms=(2.6, 2.5), blink=9)
        cam((-.10, -1.40, 1.05), (.20, 6, 1.25), 20, roll=-.05)
        return {}
    return anim
