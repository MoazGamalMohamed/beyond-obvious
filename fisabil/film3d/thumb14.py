"""Thumbnail of film 14: Burghi in his bomb suit, both claws at his helmet; behind him, out of a red lake in the night hills, a white column stands up into the sky."""
import math

try:
    import bpy
    import kit as K
    import lake as L
    from club import bu
    from m001_knock import cam, lerp, live
except ImportError:
    pass


def s_thumb(S, T):
    W_ = L.Country("night", L.RED, c=(1.0, 9), r=(9.6, 6.6), seed=17., grass=500, trees=26, bush=24, clear=((-3, 3), (-9, 1.4)), k=2.1, moon=(-9, 13))
    b = L.burghi()
    FO = L.Fountain((2.3, 8.2, .1), 4200, .085, .30, 3)
    K.light("AREA", (2.6, 2.2, 2.6), 160, (1, .34, .08), 1.6, (-.4, 0, 1.2)).visible_glossy = False
    K.light("AREA", (2.0, 4.0, 3.0), 500, (.8, 1, .85), 2.4, (2.3, 8.2, 3)).visible_glossy = False
    h0 = W_.h(-.6, 0)

    def anim(t, lt, u):
        W_.wave(t=1.)
        FO.set(2.1, 5.6, .05)
        bu(T, t, lt, b, -.62, 0, .30, z=h0, look=(.75, .25), wide=1.1, brow=1., tilt=-.10, arms=(2.75, 2.6), blink=9)
        L.visor(.15)
        cam((.55, -3.0, h0 + 1.0), (.12, 0, h0 + 1.22), 30, roll=-.04)
        return {}
    return anim


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]
