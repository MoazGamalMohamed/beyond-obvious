"""Thumbnail of film 4: the judge in his wig leans over everybody, the accused weeps lava, the two lawyers would like to go home."""
import math

import f404_charge as F  # noqa: F401  (loads the kit)

try:
    import cast as C
    import court as Q
    import kit as K
    from f402_crowd import place
    from m001_knock import UP, cam, hands, live
except ImportError:
    pass


def s_thumb(S, T):
    h, P = Q.jungle(404, n=34, r0=7.5)
    J = Q.Rex()
    J.R.location, J.R.scale = (.05, 1.7, 2.35), (1.18,) * 3
    V = Q.Volcano(.92, chains=False)
    V.R.location, V.R.rotation_euler.z = (1.75, -.25, -.25), -.25
    z, b = Q.ziad((-1.95, -.75, 0), .45), Q.burghi(True)
    K.light("AREA", (-3, -4.5, 4), 620, (1, .86, .70), 2.2, (0, 0, 1.6))
    K.light("AREA", (3.4, -4, 2.2), 260, (1, .30, .50), 1.6, (0, 0, 1.5))
    K.light("AREA", (0, 4, 4.5), 520, (.30, .85, 1), 2., (0, 1, 2.4))
    K.light("AREA", (0, -.6, .6), 90, (1, .40, .16), .8, (0, 1.4, 2.4))

    def anim(t, lt, u):
        J.pose(t, jaw=.95, look=(.05, -.5), lids=0, wide=.6, pitch=.12, arms=(1.2, 1.2), blink=9)
        V.pose(t, cry=1, smile=-1, brow=-.6, look=(-.6, .8), arms=(1.6, 1.6), blink=9)
        place(b, -.95, -1.15, .02, -.05)
        C.act(t, .95, look=(.1, .9), wide=1, brow=-1, arms=(2.4, 2.4), blink=9)
        hands(z, UP, UP, 1)
        K.face(z, brows=1, lids=1, jaw=.9, yaw=.12, pitch=-.02, blink=9)
        cam((0, -5.4, 1.30), (0, 0, 1.72), 29)
        return {}
    return anim


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]
