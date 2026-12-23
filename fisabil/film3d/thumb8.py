"""Thumbnail of film 8: the prisoner leaves his tank, sideways, with the keys, the guard's cap and a wink. The police is right behind him, and looks the wrong way."""
import math

try:
    import aqua as A
    import cast as C
    import kit as K
    import octo as Q
    from f402_crowd import place
    from f808_face import cap
    from f815_open import grab
    from m001_knock import cam, live
except ImportError:
    pass


def s_thumb(S, T):
    A.hall(1.1, 4.2)
    A.tank(.95, .75, 1.10, 1.05, .55)
    O = Q.Octo(1.62, (.88, .085, .008), (.50, .03, .02), .6, name="oc")
    O.R.location, O.R.rotation_euler = (.92, -.25, .62), (0, -.10, -.20)
    b = A.burghi(hat=True)
    KY = K.empty("kys", (0, 0, 0))
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("torus", "ky", go, KY, rot=(math.pi / 2, 0, 0), major_radius=.12, minor_radius=.015, major_segments=50)
    for i in range(4):
        E = K.empty("ke", (.12 * math.sin(.5 * i - .75), -.02 * i, -.12 * math.cos(.5 * i - .75)), KY)
        E.rotation_euler.y = -(.5 * i - .75)
        K.prim("torus", "ky", go, E, loc=(0, 0, -.06), rot=(math.pi / 2, 0, 0), major_radius=.048, minor_radius=.014)
        K.tube("ky", [(0, 0, -.10), (0, 0, -.20), (0, 0, -.33)], .016, go, E)
        for z in (-.27, -.32):
            K.prim("cube", "ky", go, E, loc=(.035, 0, z), scale=(.030, .010, .015), size=2)
    cp = cap(None, 1.15)
    K.light("AREA", (-3, -5, 3.6), 170, (1, .86, .66), 1.8, (0, 0, 1.2))
    K.light("AREA", (3.4, -3.2, 2.6), 110, (1, .60, .26), 1.4, (1., .0, 1.4))
    K.light("AREA", (-2.6, 2.4, 3.2), 260, (.10, .80, .90), 1.4, (-.5, -.6, 1.2))
    K.light("AREA", (2.8, 2.6, 3.6), 260, (1, .40, .10), 1.2, (.9, .0, 2.0))

    def anim(t, lt, u):
        kp, hp = (-.22, -.75, 2.06), (2.12, -.55, 2.12)
        O.pose(1.2, look=(-.75, .0), lid=.30, low=.45, tilt=.16, arms={6: grab(O, 6, kp, .5, .35), 1: grab(O, 1, hp, .5, .3), 5: grab(O, 5, (-.10, -.10, .82), .3, 0),
                                                                      2: grab(O, 2, (2.10, -.05, .95), .3, 0), 0: grab(O, 0, (1.55, -.85, .28), .1, 0), 7: grab(O, 7, (.45, -.95, .22), .1, 0)})
        KY.location, KY.rotation_euler = (kp[0] + .02, kp[1] - .08, kp[2] - .16), (0, .10, .15)
        cp.location, cp.rotation_euler = (hp[0], hp[1] - .10, hp[2] - .02), (.10, .25, -.2)
        place(b, -1.15, -1.05, 0, .25)
        C.act(.4, .95, look=(.75, .45), wide=1, brow=-1, yaw=.20, tilt=-.08, arms=(2.5, 2.3), blink=9)
        cam((0, -4.7, 1.25), (.02, 0, 1.28), 31)
        return {}
    return anim


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]
