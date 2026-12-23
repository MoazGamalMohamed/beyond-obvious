"""Thumbnail of film 11: a golden wood in which every trunk has the same tired face; in front the census clerk with his stamp, who begins to understand."""
import math

try:
    import bpy
    import cast as C
    import grove as G
    import kit as K
    import sea5 as Z5
    import villa as V
    from f402_crowd import place
    from m001_knock import cam, live
except ImportError:
    pass


def s_thumb(S, T):
    G.light("gold", 1)
    G.ground("gold")
    XS = ((-2.25, 1.3, 10), (-1.15, 2.7, 9.5), (.25, 3.7, 9.5), (1.05, 1.0, 13), (2.35, 2.5, 10.5), (3.4, 4.0, 10), (-3.4, 3.8, 10))
    G.aspens([(x, y, 0, h) for x, y, h in XS], True, 5, 1.2)
    G.wood(9, 130, 16, 5.6, 30, (5, 8), None, 1.)
    li, ink = K.pbr("asb2", (.70, .64, .48), .85, bump=.6, bscale=16), G.INK()
    EY = []
    for x, y, h in XS:
        r = .055 * h ** .7
        s, z = r * .42, 1.78
        f = y - r * .94
        EY.append((Z5.eyes(K.empty("te", (x, f, z)), s, s * 1.12, 0, 0), s))
        for q in (-1, 1):
            K.prim("uv_sphere", "ld", li, None, loc=(x + q * s * 1.12, f - s * .12, z + s * .62), scale=(s * 1.08, s * .92, s * .62), segments=30, ring_count=20)
        K.tube("mo", [(x + s * 1.2 * math.cos(a), f - s * .30, z - s * 2.3 + s * .35 * math.sin(a)) for a in (.2, .9, 1.57, 2.24, 2.94)], s * .13, ink, None)
    b = G.burghi()
    ST = K.empty("st", (0, 0, 0))
    V.lathe("st", [(0, 0), (.15, 0), (.15, .06), (.05, .10), (.04, .24), (.075, .30), (.05, .37), (0, .38)], G.WOOD(), ST, n=40)
    K.prim("cylinder", "st", K.pbr("prt", G.RED, .5), ST, loc=(0, 0, -.012), radius=.148, depth=.026, vertices=40)
    K.light("AREA", (-2.6, -4.2, 3.2), 130, (1, .86, .62), 1.6, (-.5, 0, 1.2))

    def anim(t, lt, u):
        for e, s in EY:
            Z5.look(e, -.25, -.55, s, 9, -.35)
        place(b, -.78, -.75, 0, .30)
        C.act(.4, .9, look=(.35, .1), wide=1., brow=-.8, yaw=.12, tilt=-.10, nod=-.03, arms=(2.5, 2.2), blink=9)
        G.hold(b, ST, 1, (.02, -.05, .04), (.15, .35, 0))
        cam((0, -4.7, 1.25), (.05, .1, 1.40), 25)
        return {}
    return anim


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]
