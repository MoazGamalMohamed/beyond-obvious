"""Thumbnail of film 17: Doctor Burghi before a white glacier that bleeds; he holds a tiny sticking plaster up to the giant red fall."""
import math

try:
    import bpy
    import clinic as M
    import kit as K
    from club import bu
    from m001_knock import cam, live
    from mathutils import Vector
except ImportError:
    pass


def s_thumb(S, T):
    M.air("eve")
    G = M.Glacier()
    b = M.burghi() if hasattr(M, "burghi") else M.doctor()
    P = M.plaster(.62, None, (0, 0, 0))
    K.light("AREA", (-3.0, -2.6, 3.2), 330, (1, .84, .54), 1.5, (-1, 0, 1.2)).visible_glossy = False
    K.light("AREA", (2.6, -.6, 1.6), 160, (1, .22, .03), 1.2, (-.8, .2, 1.2)).visible_glossy = False
    K.light("AREA", (.5, 3.0, 6), 700, (.9, 1, .75), 3, (.5, 9, 3)).visible_glossy = False

    def anim(t, lt, u):
        G.flow(2.0)
        bu(T, t, lt, b, -.95, .2, .25, z=.05, look=(.8, .45), wide=1.35, brow=-1., tilt=-.10, arms=(1.6, 2.6), blink=9)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        E = getattr(P, "E", P[0] if isinstance(P, tuple) else P)
        E.location, E.rotation_euler = h + Vector((.10, -.10, .16)), (.1, -.35, .1)
        cam((.0, -2.75, 1.05), (.22, 2, 1.42), 26, roll=-.05)
        return {}
    return anim


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]
