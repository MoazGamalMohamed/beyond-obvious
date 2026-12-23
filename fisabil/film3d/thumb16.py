"""Thumbnail of film 16: Burghi clings to the red telephone in his little boat; right behind him, bigger than everything, the eye of the one who calls."""
import math

try:
    import bpy
    import kit as K
    import radio as D
    from club import bu
    from m001_knock import cam, live
    import f1601_phone as F1
except ImportError:
    pass


def s_thumb(S, T):
    SE = F1.night(.35, (7, 16))
    E, b, z, mv = F1.crew(SE, -.95, .3, .15)
    z.location = (0, 0, -40)
    H = D.Whale(3.0, D.MIXED, 1, (13.0, 7.2, 1.45), .30)
    P = D.Phone((0, 0, 0), 1.35)
    CU = K.tube("cu", [(0, 0, 0)] * 6, .016, D.REDB())
    K.light("AREA", (-1.6, -3.4, 2.6), 300, (1, .86, .56), 1.5, (-.8, .2, 1.1)).visible_glossy = False
    K.light("AREA", (2.2, -2.6, 3.0), 520, (.55, 1, .74), 2.2, (1.7, 3.6, 1.2)).visible_glossy = False
    K.light("AREA", (-3.4, 2.4, 2.8), 260, (1, .62, .20), 1.6, (-.9, .3, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        SE.tick(t)
        M = mv(t)
        bu(T, t, lt, b, 0, 0, 0, z=0, look=(.95, .15), wide=1.3, brow=1., tilt=-.10, arms=(1.55, 2.1), blink=9)
        F1.sit(M, b, (.05, -.05, .16), .15)
        bpy.context.view_layer.update()
        P.E.location = b.matrix_world @ __import__("mathutils").Vector((-.10, -.66, .58))
        P.E.rotation_euler = (.1, .06, .2)
        bpy.context.view_layer.update()
        h = P.E.matrix_world.inverted() @ (bpy.data.objects["b_head"].matrix_world @ __import__("mathutils").Vector((-.56, -.12, .18)))
        P.lift(h, (0, -1.25, 0))
        H.bend(0, 0)
        H.look(.75, -.35, .0, 1.)
        cam((.35, -3.7, 1.05), (.35, 1, 1.18), 27, roll=-.05)
        return {}
    return anim


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]
