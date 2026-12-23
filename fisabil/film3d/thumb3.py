"""Thumbnail of film 3: a cracked little moon sprays the furious Saturn, and the two plumbers of space have been called much too late."""
import math

import f311_client2 as F  # noqa: F401  (loads the kit)

try:
    import cast as C
    import f214_moon as M14
    import kit as K
    import sea5 as Z5
    import space3 as S3
    from f302_client import Client
    from m001_knock import UP, cam, hands, live
except ImportError:
    pass


def s_thumb(S, T):
    F.space()
    c = Client(1.62, (.52, 3.0, 1.62), .30)
    M = K.empty("mn", (1.02, -1.55, 1.02))
    M14.moon(M, .42)
    M.scale = (1, 1, 1)
    e = Z5.eyes(M, .115, .135, -.37, .08)
    mo = K.prim("uv_sphere", "mm", K.pbr("mmm", (.05, .01, .03), .4), M, loc=(0, -.40, -.16), scale=(.085, .03, .075), segments=40, ring_count=24)
    ck = K.pbr("crk", (.02, .30, .9), .3, emit=(.10, .60, 1), es=2.)
    K.tube("cr", [(.02, -.06, .425), (-.09, -.20, .375), (.06, -.27, .33), (-.05, -.34, .26)], .022, ck, M, (.8, 1.2, 1.1, .3))
    J = S3.Jets(9000, [(1.02, -1.55, 1.42)], .95, .03, .50, .0055, 3, 1.3, (.75, .95, 1), .10)
    z, b = S3.ziad((-1.15, -1.25, .02), .25), S3.burghi()
    b.location, b.rotation_euler, b.scale = (-.18, -1.35, .05), (0, 0, .05), (1.,) * 3
    K.light("AREA", (-3, -5, 4), 330, (1, .94, .86), 2.0, (0, 0, 1.2))
    K.light("AREA", (3.4, -3, .6), 90, (1, .3, .5), 1.6, (.8, 0, 1.2))
    K.light("AREA", (-2.6, 2.4, 2.8), 260, (.35, .45, 1), 1.4, (-.7, -1.2, 1.2))

    def anim(t, lt, u):
        c.pose(t, (-.35, -.55), .35, 1., .95, blink=9)
        Z5.look(e, -.7, .1, .115, 9, .9)
        J.move(t + 4, 1., .55, (-.30, .3))
        C.act(t, .95, look=(.6, .4), wide=1, brow=-1, yaw=.10, arms=(2.4, 2.4), blink=9)
        hands(z, UP, UP, 1)
        K.face(z, brows=1, lids=1, jaw=.9, yaw=.15, pitch=-.02, blink=9)
        S3.wear(z)
        cam((0, -4.6, 1.30), (0, 0, 1.18), 31)
        return {}
    return anim


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]
