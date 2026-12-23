"""Thumbnail of film 13: the doorman in his red top hat, nose to nose with the guest: a bell of glass with a red heart, and in her light ten birthday candles."""
import math

try:
    import bpy
    import cast as C
    import club as Q
    import f1215_ponds as Pd
    import kit as K
    from m001_knock import cam, lerp, live
except ImportError:
    pass


def s_thumb(S, T):
    bb = Q.hall(.95, 3.0, window=True, xs=(-3.0, 3.0))
    b = Q.burghi()
    J = Pd.Jelly(1.12)
    Q.table((.72, -.2, 0), .5, .60)
    E, F = Q.cake((.72, -.2, .60), .72, None, 10)
    K.light("AREA", (2.6, -2.8, 2.6), 70, (.30, 1, .80), 1.2, (.6, 0, 1.6)).visible_glossy = False
    K.light("POINT", (.62, -.55, 1.75), 8, (1, .30, .06), .15).visible_glossy = False

    def anim(t, lt, u):
        bb(t)
        Q.bu(T, t, lt, b, -.52, -.55, .42, look=(.8, .2), wide=1., brow=.9, tilt=-.12, nod=-.05, arms=(2.7, 2.2), blink=9)
        J.set(.35, None, 0)
        J.E.location, J.E.rotation_euler = (.68, -.30, 1.76), (.30, -.18, .5)
        cam((1.05, -3.35, 1.35), (.07, .1, 1.24), 29)
        return {}
    return anim


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]
