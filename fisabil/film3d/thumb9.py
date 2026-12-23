"""Thumbnail of film 9: a stone with a number and a head band, a hundred metres of track behind her, nobody near; and a commentator who does not believe his eyes."""
import math

import numpy as np

try:
    import cast as C
    import kit as K
    import race as R
    from f402_crowd import place
    from m001_knock import cam, live
except ImportError:
    pass


def s_thumb(S, T):
    R.lake("noon", seed=9, sunx=1.6)
    b = R.burghi()
    ST = R.bolt(.84)
    ST.location, ST.rotation_euler.z = (1.08, .10, 0), -.25
    TR = R.Track(lambda u: (1.08 - 1.7 * math.sin((1 - u) * 7.5) * math.exp(-1.1 * (1 - u)) - .5 * (1 - u), 17 - 16.9 * u), .52, 240)
    P = np.array([TR.path(q) for q in np.linspace(0, 1, 200)])
    d = np.gradient(P, axis=0)
    N_ = np.stack([-d[:, 1], d[:, 0]], 1) / np.linalg.norm(d, axis=1)[:, None] * .47
    K.mesh("dk", [(*p, .010) for q in zip(P - N_, P + N_) for p in q], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(199)], K.pbr("dkt", (.13, .045, .015), .8, bump=.4, bscale=9), None)
    TR.cut(1.)
    FL = R.Flag((-2.45, .9, 0), 2.35, 1.7)
    FL.move(1.3, 1.2)
    K.light("AREA", (-3.2, -4.6, 3.4), 150, (1, .86, .64), 1.6, (0, 0, 1.))
    K.light("AREA", (3.6, 2.4, 3.6), 520, (1, .56, .16), 1.2, (.9, -.3, .8)).visible_glossy = False
    K.light("AREA", (-3.4, 2.2, 3.0), 300, (.10, .85, .80), 1.4, (-1., 0, 1.1)).visible_glossy = False

    def anim(t, lt, u):
        place(b, -1.02, -.25, 0, .42)
        C.act(.4, .95, look=(.75, -.35), wide=1, brow=1, yaw=.15, tilt=-.10, nod=.02, arms=(2.5, 1.9), blink=9)
        cam((0, -4.9, 1.95), (.02, .1, .98), 29)
        return {}
    return anim


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]
