"""Thumbnail of film 7: the victim is a tree. It is the only one who saw the axe coming, and it looks at us for help."""
import math

try:
    import cast as C
    import f701_body as B1
    import f712_stamp as B12
    import kit as K
    import space3 as S3
    import wood as O
    from f402_crowd import place
    from f705_chain import Eyes
    from m001_knock import HANG, cam, hands, live
    from mathutils import Vector  # noqa: F401
except ImportError:
    pass


def s_thumb(S, T):
    B1.scene(1., 1.1)
    O.bristle((.95, .9, 0), 1.42, 5, 0.)
    y = Eyes(None, (1.02, .30, 1.95), .21, 1.05, (.20, .135, .075))
    mo = K.pbr("tmo", (.05, .012, .01), .6)
    K.prim("uv_sphere", "tm", mo, None, loc=(1.02, .32, 1.44), scale=(.16, .10, .24), segments=48, ring_count=30)
    td = K.pbr("ttd", (.55, .85, 1), .05, emit=(.25, .60, 1), es=.35, coat=1.)
    for x, z, r in ((.76, 1.62, .060), (.73, 1.34, .075), (1.30, 1.58, .065)):
        K.prim("uv_sphere", "tt", td, None, loc=(x, .16, z), scale=(1, .8, 1.35), segments=30, ring_count=20, radius=r)
    ax = B12.axe(False, 1.75)
    ax.location, ax.rotation_euler = (2.17, .50, .74), (0, .55, math.pi)
    chip = K.pbr("tch", (.96, .62, .28), .6)
    for i in range(12):
        K.prim("cube", "tc", chip, None, loc=(1.62 + .30 * math.sin(i * 2.3), .0 - .06 * (i % 4), 1.02 + .28 * math.cos(i * 1.7)), rot=(i, i * 2, i * 3), scale=(.05, .028, .012), bevel=.004, size=2)
    z, b = O.ziad((-1.22, -.95, 0), .30), O.burghi()
    K.light("AREA", (-3, -5, 4), 240, (1, .86, .70), 1.8, (0, 0, 1.2))
    K.light("AREA", (3.4, -2.6, 2.4), 200, (1, .45, .18), 1.4, (1., .4, 1.4))
    K.light("AREA", (-2.8, 2.6, 3.2), 260, (.15, .75, .85), 1.4, (-.5, -.6, 1.2))
    K.light("AREA", (2.8, 3.2, 3.4), 380, (.20, .75, .95), 1.2, (.9, .9, 2.2))

    def anim(t, lt, u):
        y.look(-.35, -.35, 0)
        place(b, -.16, -1.25, 0, .10)
        C.act(t, .95, look=(.6, .5), wide=1, brow=-1, yaw=.10, arms=(2.4, 2.4), blink=9)
        hands(z, HANG, ((.62, -.30, 1.50, .1, .8), (-.36, -.36, 1.30, .1, .5)), 1)
        K.face(z, brows=1, lids=1, jaw=.7, yaw=.25, pitch=-.02, blink=9)
        S3.wear(z)
        cam((0, -4.7, 1.25), (0, 0, 1.28), 31)
        return {}
    return anim


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]
