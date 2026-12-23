"""Thumbnail of film 6: the Sun itself leans over the desert and sends lightning down the wire, straight into the telegraph."""
import math

try:
    import bpy  # noqa: F401
    import cast as C
    import f608_race as R8
    import f609_sneeze as R9
    import kit as K
    import wire as W
    from f402_crowd import place
    from f601_key import sparks
    from m001_knock import UP, cam, hands, live
except ImportError:
    pass


def s_thumb(S, T):
    A = W.night(1., W.RED, (0, 0, 1.4))
    h = W.desert(3)
    W.cactus((-3.1, 5.5, h(-3.1, 5.5)), 1.1, 2)
    E, f = R8.sun((1.30, 3.2, 2.20), 1.55, eyes=True)
    R9.smile(E, 1.55, .30, -.28, -.92, .10)
    z, b = W.ziad((-1.18, -1.0, 0), .30), W.burghi()
    bx = K.pbr("tbx", (.42, .17, .05), .5, bump=.3, bscale=9, coat=.3)
    br = K.pbr("tbr", (.95, .60, .18), .2, 1.)
    K.prim("cube", "tk", bx, None, loc=(.86, -1.0, .40), scale=(.40, .24, .40), bevel=.03, size=2)
    K.prim("cylinder", "tk", br, None, loc=(.86, -1.05, .84), rot=(0, math.pi / 2 - .08, 0), radius=.028, depth=.62, vertices=30, bevel=.01)
    K.prim("cylinder", "tk", K.pbr("tkn", (.02, .02, .03), .2, coat=1.), None, loc=(1.15, -1.05, .91), radius=.085, depth=.05, vertices=40, bevel=.02)
    P = [(.95, 1.62), (1.16, 1.62), (1.03, 1.36), (1.17, 1.36), (.86, .90), (.95, 1.22), (.80, 1.22)]
    K.mesh("bt", [(x - .06, -1.02, z) for x, z in P], [(0, 1, 2, 6), (2, 3, 4, 5, 6)], K.pbr("btm", (1, .80, .10), .5, emit=(1, .72, .05), es=3.2), None, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .05
    sp = [sparks(34, .020), sparks(26, .016)]
    K.light("AREA", (-3, -5, 4), 260, (1, .88, .76), 1.8, (0, 0, 1.2))
    K.light("AREA", (2.6, 1.4, 2.6), 200, (1, .50, .16), 1.2, (-.6, -1, 1))
    K.light("AREA", (-3, 2.6, 3.), 220, (.90, .20, .75), 1.4, (-.7, -.8, 1.2))
    K.light("POINT", (.7, -1.5, 1.2), 26, (1, .55, .2), .1)

    def anim(t, lt, u):
        A.move(t)
        f(t, look=(-.55, -.55), wide=.35, blink=9)
        sp[0](t, (.76, -1.10, .88), True, .60)
        sp[1](t + .1, (.86, -1.10, .88), True, .34)
        place(b, -.14, -1.25, 0, .10)
        C.act(t, .95, look=(.55, .1), wide=1, brow=-1, yaw=.10, arms=(2.4, 2.4), blink=9)
        hands(z, UP, UP, 1)
        K.face(z, brows=1, lids=1, jaw=.9, yaw=.18, pitch=-.02, blink=9)
        cam((0, -4.7, 1.25), (0, 0, 1.28), 31)
        return {}
    return anim


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]
