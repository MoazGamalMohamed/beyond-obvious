"""Thumbnail of film 2: Burghi holds his own head and screams, Ziad screams, and a black shape with a full sack tiptoes away between the smoking towers."""
import math

import f209_witness as F  # noqa: F401  (loads the kit)

try:
    import cast as C
    import f201_melt as M1
    import kit as K
    import sea6 as Z6
    import vents as V
    from m001_knock import UP, cam, hands, live
    from mathutils import Vector
except ImportError:
    pass


def s_thumb(S, T):
    ctx = M1.set_out(11, (2.55, 2.6))
    h = ctx[0]
    z = C.ziad((0, 0, 0), .25)
    z.location = (-1.02, -1.45, h(-1.02, -1.45))
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (.02, -1.25, h(0, -1.25)), (0, 0, -.05), (1.12,) * 3
    D = Z6.drop()
    D["root"].location, D["root"].rotation_euler, D["root"].scale = (1.38, .15, h(1.38, .15)), (0, 0, .30), (1.62,) * 3
    for p in D["pockets"]:
        for o in p.children:
            o.hide_render = True
    K.light("AREA", (-2.4, -4.6, 3.0), 170, (1, .90, .78), 1.6, (-.4, -.6, 1.2))
    K.light("AREA", (2.8, 2.4, 2.4), 260, (1, .30, .05), 1.4, (1.3, .1, 1.2))
    K.light("AREA", (.2, 2.4, 2.8), 130, (.10, .85, .80), 1.4, (0, -.8, 1.2))

    def anim(t, lt, u):
        M1.run(ctx, t + 6, .24)
        C.act(t, .95, look=(.75, .2), wide=1, brow=-1, yaw=.10, tilt=-.10, arms=(2.4, 2.4), blink=9)
        hands(z, UP, UP, 1)
        K.face(z, brows=1, lids=1, jaw=.9, yaw=.25, pitch=-.02, blink=9)
        Z6.drop_act(D, t, 0, 1, (-.7, .1), .7, 9, .2, (.5, 1.2), .6)
        D["mat"]["Base Color"].default_value = (.006, .005, .010, 1)
        D["mat"]["Emission Strength"].default_value = 0
        cam((0, -4.5, 1.25), (0, 0, 1.12), 31)
        return {}
    return anim


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]
