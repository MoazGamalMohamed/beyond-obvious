"""Thumbnail of film 10: the Sun, big as the sky, drinks the last of a sea through a striped straw; ships lie on dry salt, and the manager of the hotel does not believe his eyes."""
import math

try:
    import bpy
    import cast as C
    import hotel as H_
    import kit as K
    from f402_crowd import place
    from m001_knock import cam, live
except ImportError:
    pass


def s_thumb(S, T):
    H_.air("day", .55, tgt=(0, 0, 1), sunx=0, y=70, z=-6, disc=False)
    H_.salt(scale=1.5)
    H_.walls(60, 4.2, 25, 150)
    SU = H_.Sun((3.5, 16, 6.35), 3.5, es=.62)
    H_.straw([(3.25, 12.5, 5.1), (2.8, 10.5, 4.3), (2.2, 8.0, 2.7), (1.75, 5.6, 1.0), (1.65, 4.4, .05)], .20)
    H_.pool((1.65, 4.2, .02), 1.75, (.01, .40, .40), 30)
    H_.rowboat((3.2, 2.6, .28), (.75, .1, .5), 1.1, (.62, .14, .03))
    H_.rowboat((-3.6, 9.5, .35), (-.7, .1, 2.6), 1.6, (.02, .28, .28))
    b = H_.burghi()
    K.light("AREA", (-3.0, -4.4, 3.4), 95, (1, .88, .68), 1.6, (-.9, 0, 1.))
    K.light("AREA", (2.8, 2.6, 3.6), 380, (1, .56, .16), 1.2, (-.8, 0, .9)).visible_glossy = False

    def anim(t, lt, u):
        SU.set(.6, look=(-.35, -.75), wide=.4, mouth=.22, blink=9, nod=.22, tilt=.10)
        place(b, -.98, -1.05, 0, .42)
        C.act(.4, .95, look=(.75, .30), wide=1, brow=-.8, yaw=.18, tilt=-.10, nod=-.05, arms=(2.3, 2.3), blink=9)
        cam((0, -4.9, 1.35), (.10, .1, 1.52), 25)
        return {}
    return anim


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]
