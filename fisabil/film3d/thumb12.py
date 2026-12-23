"""Thumbnail of film 12: the umbrella seller on the blue planet; a rain of glass comes in from the side and has gone straight through his best umbrella."""
import math
import random

try:
    import bpy
    from mathutils import Vector
    import cast as C
    import f1205_glass as F
    import kit as K
    import rain as R
    from f402_crowd import place
    from m001_knock import cam, live
except ImportError:
    pass


def s_thumb(S, T):
    F.blue(1.1)
    b = R.burghi()
    U = R.Um(1, .86, .92, holes=7, seed=4)
    q = random.Random(8)
    m = [K.pbr("tg%d" % i, c, .04, coat=1., alpha=.92, emit=c, es=.55) for i, c in enumerate(((.01, .16, .70), (.02, .38, .80), (.03, .60, .72)))]
    for i in range(46):
        near = i < 9
        L, w = (q.uniform(.30, .55), q.uniform(.07, .13)) if near else (q.uniform(.14, .34), q.uniform(.03, .07))
        x, y, z = (q.uniform(-1.7, 1.7), q.uniform(-2.1, -1.3), q.choice((q.uniform(.35, .85), q.uniform(1.95, 2.3)))) if near else (q.uniform(-3, 3), q.uniform(-.6, 3.5), q.uniform(.1, 3.2))
        v = [(-L, 0, 0), (-.25 * L, w, .2 * w), (L, .1 * w, 0), (.1 * L, -w, 0), (-.05 * L, 0, w * .8), (0, 0, -w * .6)]
        o = K.mesh("tsh", v, [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (1, 0, 5), (2, 1, 5), (3, 2, 5), (0, 3, 5)], m[i % 3], None, smooth=False)
        o.location, o.rotation_euler = (x, y, z), (q.uniform(-1, 1), q.uniform(.05, .40), q.uniform(-.25, .25))
    K.light("AREA", (2.8, -2.6, 1.0), 150, (1, .55, .18), 1.2, (0, 0, 1.4)).visible_glossy = False
    K.light("AREA", (-2.6, -4.2, 3.2), 110, (1, .90, .70), 1.6, (-.3, 0, 1.4))

    def anim(t, lt, u):
        place(b, -.55, -.55, 0, .20)
        C.act(.4, .9, look=(.75, .1), wide=1., brow=-.8, yaw=.14, tilt=-.12, arms=(2.6, 2.3), blink=9)
        R.hold(b, U.E, 1, (.02, -.02, 0), (.10, .62, .3))
        cam((.05, -4.3, 1.25), (.10, .1, 1.42), 25)
        return {}
    return anim


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]
