"""FILM 34, scene 14: the photograph.

Lines: 0 B I caught the criminal! a handful of sand! | 1 Z leave it. we have to say thank you | 2 B thanks to the killer?! | 3 Z it covered them in a moment, and kept this picture for us! | 4 Z every bone tells us who lived; this picture tells us how they lived | 5 B and what did we learn from it? | 6 Z that Velo attacked a living animal, and did not only eat what was left over | 7 Z and that the prey bites too | 8 B let us photograph them! do not blink, Velo! | 9 Z Velo has not blinked for seventy five million years"""
import math
import random

try:
    import bpy
    import bronze as Z
    import cola as CO
    import godwit as P
    import kit as K
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import gobi as Y
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(6, 6, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_cuffs)), dict(t0=w(1) - .3, f=live(s_thanks)), dict(t0=w(2) - .3, f=live(s_killer)), dict(t0=w(3) - .3, f=live(s_block)),
            dict(t0=w(4) - .4, f=live(s_drawers)), dict(t0=g(4, .46), f=live(s_alive)), dict(t0=w(5) - .3, f=live(s_notes)), dict(t0=w(6) - .3, f=live(s_leftover)),
            dict(t0=g(6, .52), f=live(s_living)), dict(t0=w(7) - .3, f=live(s_bitesback)), dict(t0=w(8) - .3, f=live(s_camera)), dict(t0=w(9) - .6, f=live(s_noblink))]


def heap(par=None, loc=(0, 0, 0), r=.2, h=.13, m=0):
    a, q = np.meshgrid(np.linspace(0, 2 * PI, 70), np.linspace(0, 1, 26))
    z = h * (1 - q) ** 1.15 + .008 * np.sin(5 * a) * q * (1 - q)
    o = K.mesh("hep", np.stack([r * q * np.cos(a), r * q * np.sin(a), z], -1).reshape(-1, 3), OK.grid(70, 26), Y.SANDM(m), par)
    o.location = loc
    return o


def pair(kind="live", c=(0, 2.45, 0), a=1.35, s=1.):
    R, Q = Y.Raptor(kind=kind, s=s), Y.Proto(c, a, s, kind)
    Y.locked(R, Q, 0., 1.)
    return R, Q


def s_cuffs(S, T):
    """I caught the criminal! a handful of sand! On the witness stool lies a small heap of sand with hand cuffs round it; Burghi blinds it with the desk lamp; a little of it trickles away over the edge."""
    d = Y.inside()
    b = Y.burghi()
    cyl(O.WOOD(1), None, (-.30, 1.62, .58), .30, .06)
    for i in range(3):
        a = 2.1 * i + .4
        K.tube("stl", [(-.30 + .15 * math.cos(a), 1.62 + .15 * math.sin(a), .56), (-.30 + .27 * math.cos(a), 1.62 + .27 * math.sin(a), 0)], .024, O.WOOD(1))
    heap(None, (-.30, 1.62, .61), .23, .20)
    cf = K.pbr("w_cuf", (.36, .40, .34), .22, 1.)
    for q in (-1, 1):
        ring(cf, None, (-.30 + q * .13, 1.55 - .02 * q, .70), .085, .014, (.35, .3 * q, 0))
    for i in range(4):
        ring(cf, None, (-.36 + .042 * i, 1.445, .665 - .01 * (i % 2)), .024, .006, (PI / 2 * (i % 2), 0, .3))
    sp = K.light("SPOT", (.35, 1.15, 1.55), 160, (1, .86, .55), .05, (-.30, 1.62, .68))
    sp.data.spot_size, sp.data.spot_blend = .75, .3
    D = W.Dots(160, (.80, .50, .20), .1, "tri")
    r = np.random.default_rng(3).random((160, 4))

    def anim(t, lt, u):
        d["st"].data.energy = 34 * (1 + .3 * math.sin(9 * t))
        bu(T, t, lt, b, .52, 2.02, -.45, z=.03, look=(-.6, -.35), wide=1.1, brow=-.9, tilt=-.10, nod=.12, arms=(1.7 + .2 * math.sin(9 * t), 2.5), blink=lt - 1.)
        f = (r[:, 0] + 1.2 * t) % 1
        D.set(np.stack([-.58 - .05 * f + .02 * r[:, 1], 1.55 + .05 * r[:, 2], .61 - .60 * f ** 2], -1), .005 * (.4 + r[:, 3]) * (u > .3))
        dolly(u, (-.85, -.80, 1.05), (-.20, -.60, 1.05), (.05, 1.8, .85), (.08, 1.8, .88), 23, (-.05, .05))
        return {}
    return anim


def s_thanks(S, T):
    """Leave it. We have to say thank you: Ziad lets the handful run back to the desert between the fingers: a golden thread in the low sun; it makes a small dune with a curved crest."""
    Y.dunes("eve34", 1., 6)
    Y.key(1.1, (0, 2, .7))
    z = Y.ziad((-.45, 2.35, 0), .35)
    h = heap(None, (0, 0, .0), .42, .26)
    D = W.Dots(900, (1, .62, .22), .7, "thk")
    r = np.random.default_rng(3).random((900, 4))

    def anim(t, lt, u):
        zi(T, t, z, (.38, -.44, 1.10, 1.3, .2), RR, 1, yaw=.12, pitch=.35, lean=.05, brows=.35, blink=lt - 1.)
        c, s = math.cos(.35), math.sin(.35)
        hx, hy = -.45 + .38 * c + .50 * s, 2.35 + .38 * s - .50 * c
        k = seg(u, .02, 1.)
        h.location, h.scale = (hx, hy, .0), (.35 + .65 * k, .35 + .65 * k, .15 + .85 * k)
        f = (r[:, 0] + 1.3 * t) % 1
        w = .012 + .05 * f
        D.set(np.stack([hx + w * np.sin(9 * r[:, 1]) + .03 * f * math.sin(3 * t), hy + w * np.cos(9 * r[:, 2]), 1.08 - (1.08 - .22 * k) * f ** 1.6], -1), .0045 * (.4 + r[:, 3]) * (1 - .9 * seg(u, .9, 1.)))
        dolly(u, (.95, -.85, .55), (.35, -.65, .85), (.0, 2.1, .72), (.05, 2.1, .78), 23, (-.05, .05))
        return {}
    return anim


def s_killer(S, T):
    """Thanks to the killer?! Burghi before a wanted sheet: on it a drawing of a dune with a moustache of chalk; hits it with the stick: dust; the sheet falls on the head."""
    d = Y.inside()
    b = Y.burghi()
    pg = K.empty("wnt", (.75, 2.62, 1.95))
    box(Y.CREAM(), pg, (0, 0, -.55), (.86, .010, 1.08), bevel=.004)
    ln = mat("w_num", (.30, .060, .010), .5)
    K.tube("wnt", [(-.34, -.012, -.80), (-.16, -.012, -.52), (.02, -.012, -.28), (.10, -.012, -.55), (.22, -.012, -.72), (.34, -.012, -.80)], .013, ln, pg)
    K.tube("wnt", [(.02, -.012, -.28), (-.02, -.012, -.50), (.03, -.012, -.70), (-.04, -.012, -.80)], .009, ln, pg)
    for q in (-1, 1):
        ball(O.INK(), pg, (.0 + q * .10, -.014, -.60), (.028, .008, .036))
        K.tube("wnm", [(.0, -.014, -.70), (q * .09, -.014, -.675), (q * .17, -.014, -.715), (q * .20, -.014, -.67)], .014, O.INK(), pg, [1.4, 1.2, .8, .2])
    K.tube("wnt", [(-.38, -.012, -.08), (.38, -.012, -.08), (.38, -.012, -1.02), (-.38, -.012, -1.02), (-.38, -.012, -.08)], .006, ln, pg)

    def anim(t, lt, u):
        d["st"].data.energy = 34 * (1 + .3 * math.sin(9 * t))
        k = seg(u, .35, .42)
        pg.rotation_euler = (.0, .05 * math.sin(30 * t) * k * math.exp(-5 * max(0, u - .4)) + .0, -.12)
        hop = abs(math.sin(9 * t))
        bu(T, t, lt, b, -.25, 2.0, .25, z=.03 + .06 * hop * (u < .8), look=(.35 * (1 - k) - .1, .1), wide=1.4, brow=lerp(-.9, .9, k), tilt=.06 * math.sin(9 * t), arms=(1.5, 2.3 - .6 * math.sin(PI * seg(u, .25, .45))), blink=lt - .9)
        dolly(u, (-.65, -.95, 1.15), (.10, -.80, 1.15), (.12, 2.1, 1.08), (.15, 2.1, 1.12), 22, (.05, -.05))
        return {}
    return anim


def s_block(S, T):
    """It covered them in a moment and kept this picture: the two bodies in the middle of the move, and round them the sand becomes clear like honey glass: a big block with the fight inside, light goes through it."""
    P.air("nit34", .55)
    Y.dunes("nit34", .55, 7)
    R, Q = pair(c=(-.1, 2.6, .10))
    gm = K.pbr("w_hny", (.95, .52, .12), .10, coat=1., alpha=.30)
    ge = K.pbr("w_hne", (1, .55, .10), .3, emit=(1, .42, .05), es=.9)
    bk = box(gm, None, (.12, 2.45, .72), (3.0, 1.55, 1.40), bevel=.05)
    bk.visible_shadow = False
    bf = K.empty("hne", (.12, 2.45, .02))
    for x in (-1, 1):
        for y in (-1, 1):
            cyl(ge, bf, (1.5 * x, .775 * y, 0), .012, 1.40)
        for h in (-1, 1):
            cyl(ge, bf, (1.5 * x, 0, .70 * h), .012, 1.55, (PI / 2, 0, 0))
            cyl(ge, bf, (0, .775 * x, .70 * h), .012, 3.0, (0, PI / 2, 0))
    q = np.random.default_rng(4)
    D = W.Dots(500, (1, .64, .24), .5, "hon")
    c = q.random((500, 4))
    K.light("AREA", (.4, 4.6, 2.6), 230, (1, .62, .22), 1.2, (0, 2.4, .5)).visible_glossy = False
    K.light("AREA", (-2.2, -.4, 2.4), 70, (1, .80, .5), .8, (0, 2.4, .5)).visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .18, .34))
        Y.locked(R, Q, t * (1 - k) + 1.3 * k, 1., .8 * (1 - k))
        bk.scale.z = .70 * max(k, .001)
        bk.location.z = bf.location.z = .02 + .70 * k
        bf.scale.z = max(k, .001)
        f = c[:, 2]
        D.set(np.stack([.12 + 2.8 * (c[:, 0] - .5), 2.45 + 1.4 * (c[:, 1] - .5), .04 + lerp(2.6, 1.30, k) * f], -1), .007 * c[:, 3] * seg(u, .05, .2))
        dolly(u, (-1.55, -1.1, .95), (.75, -1.15, 1.10), (.05, 2.5, .62), (.10, 2.5, .62), 22, (-.06, .06))
        return {}
    return anim


def s_drawers(S, T):
    """Every bone tells us who lived: a wall of drawers in a museum: they open one after the other, in each lies a single bone, a tooth, a claw; Ziad between them with a lamp."""
    P.air("nit34", .25)
    box(O.WOOD(1), None, (0, 2, -.03), (10, 8, .06), bevel=0)
    gn = K.pbr("w_drw", (.030, .15, .095), .5, coat=.3)
    box(O.WOOD(0), None, (.75, 3.55, 1.35), (3.5, .9, 2.8))
    DR, r = [], random.Random(5)
    for j in range(6):
        for i in range(5):
            e = K.empty("drw", (-.62 + .68 * i, 3.08, .30 + .43 * j))
            box(gn, e, (0, 0, 0), (.62, .04, .37))
            ring(U.GOLD(), e, (0, -.04, .0), .035, .008, (PI / 2, 0, 0))
            box(O.WOOD(1), e, (0, .30, -.15), (.56, .58, .02), bevel=0)
            for q in (-1, 1):
                box(O.WOOD(1), e, (q * .28, .30, -.09), (.02, .58, .13), bevel=0)
            box(K.pbr("w_vlv", (.36, .080, .015), .95, bump=.6, bscale=60), e, (0, .30, -.135), (.53, .55, .012), bevel=0)
            k = r.randrange(4)
            if k == 0:
                Y.bn(e, (-.18, .22, -.08), (.18, .30, -.08), .035, Y.BONE())
            elif k == 1:
                c = Y.sickle(e, .34, 1)
                c.location, c.rotation_euler = (.0, .36, -.08), (0, PI / 2, .6)
            elif k == 2:
                for v in range(4):
                    ball(Y.BONE(), e, (-.16 + .105 * v, .26, -.085), (.045, .06, .04))
            else:
                Y.bn(e, (-.14, .16, -.08), (.10, .42, -.08), .024, Y.BONE())
                Y.bn(e, (.02, .16, -.08), (.18, .36, -.08), .018, Y.BONE())
            DR.append((e, r.random(), k))
    z = Y.ziad((-1.35, 2.35, 0), .70)
    ln, on = Y.lantern((0, 0, 0), .9, 26)
    K.light("AREA", (-.6, .4, 2.9), 90, (1, .74, .42), 1., (.6, 3, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        for e, p, k in DR:
            e.location.y = 3.08 - .46 * ease(seg(u, .05 + .60 * p, .25 + .60 * p))
        zi(T, t, z, (.42, -.36, 1.30, .3, .9), RR, 1, yaw=.45, pitch=-.05, brows=.4, blink=lt - .8)
        c, s = math.cos(.70), math.sin(.70)
        ln.location = (-1.35 + .42 * c + .44 * s, 2.35 + .42 * s - .44 * c, 1.06)
        on(1., t)
        dolly(u, (-1.0, -.7, 2.35), (.25, -.15, 2.55), (.0, 3, 1.05), (.45, 3, .95), 21, (-.05, .05))
        return {}
    return anim


def s_alive(S, T):
    """This picture tells us how they lived: we go round the locked bones: with a wave of warm light feathers and skin grow over them from the tail to the nose, and for a breath the two fight again."""
    P.air("nit34", .5)
    Y.dunes("nit34", .5, 7)
    R, Q = pair("bone")
    R2, Q2 = pair("live")
    K.light("AREA", (-1.8, -.4, 2.4), 84, (1, .76, .44), .8, (0, 2.4, .4)).visible_glossy = False
    K.light("AREA", (2.2, 4.0, 2.0), 110, (1, .58, .20), .8, (0, 2.4, .4)).visible_glossy = False
    D = W.Dots(500, (1, .60, .20), 2., "wav")
    r = np.random.default_rng(3).random((500, 4))

    def anim(t, lt, u):
        k = seg(u, .30, .62)
        a = 1.05 + .5 * u
        for q_ in (Q, Q2):
            q_.E.rotation_euler.z = a
        Y.locked(R, Q, t, 1., .0)
        Y.locked(R2, Q2, t, 1., 1. * seg(u, .55, .65))
        live_ = k > .5
        for x, on in ((R, not live_), (Q, not live_), (R2, live_), (Q2, live_)):
            x.E.scale = (1, 1, 1) if on else (.0001,) * 3
        f = math.sin(PI * k)
        w = lerp(-1.5, 1.4, k)
        D.set(np.stack([w + .35 * (r[:, 0] - .5), 2.4 + 1.1 * (r[:, 1] - .5), .05 + 1.25 * r[:, 2]], -1), (.006 + .012 * r[:, 3]) * f)
        dolly(u, (-.95, -.75, .85), (.65, -.75, .75), (.05, 2.4, .52), (.15, 2.4, .52), 22, (-.06, .06))
        return {}
    return anim


def s_notes(S, T):
    """And what did we learn from it? Burghi with a tiny note book and an enormous pencil behind the ear; licks the point; waits."""
    Y.dunes("eve34", 1., 8)
    Y.key(1.3, (0, 1.9, 1.))
    b = Y.burghi()
    nb = K.empty("nbk", (0, 0, 0))
    box(Y.ORANGE(), nb, (0, 0, 0), (.20, .015, .26))
    box(Y.CREAM(), nb, (0, -.012, 0), (.185, .014, .245), bevel=.003)
    pc = K.empty("pnc", (0, 0, 0))
    cyl(U.SAFF(), pc, (0, 0, .22), .030, .44)
    V.lathe("pnc", [(.030, 0), (.010, -.075), (0, -.10)], O.WOOD(1), pc, n=20)
    ball(O.INK(), pc, (0, 0, -.092), .010)

    def anim(t, lt, u):
        s = math.sin(16 * t) * (.2 < u < .7)
        bu(T, t, lt, b, .02, 2.0, .06, z=.03, look=(.1, lerp(-.4, .15, seg(u, .6, .75))), wide=1.2, brow=.6, tilt=.12 * seg(u, .65, .8), arms=(1.55, 1.75 + .05 * s), blink=lt - .8)
        nb.location, nb.rotation_euler = (-.24, 1.60, .88), (-.45, 0, .1)
        pc.location, pc.rotation_euler = (.02 + .03 * s, 1.56, .90 + .012 * s), (.30, 1.05, 0)
        dolly(u, (.55, -.55, 1.10), (.10, -.35, 1.10), (.02, 1.9, 1.02), (.02, 1.9, 1.05), 24, (.05, -.05))
        return {}
    return anim


def s_leftover(S, T):
    """Velo did not only eat what was left over: a dish with an old bone on a stone; Velo smells at it, turns up the nose, pushes it away with one claw."""
    Y.dunes("eve34", 1., 8)
    Y.key(1.2, (0, 2, .5))
    R = Y.Raptor((-.85, 2.2, .015), PI / 2 - .1, 1.05)
    st = K.prim("ico_sphere", "stn", Y.SANDM(2), None, loc=(.55, 2.05, .10), scale=(.42, .34, .20), subdivisions=4)     # noqa: F841
    ds = K.empty("dsh", (0, 0, 0))
    V.lathe("dsh", [(0, 0), (.20, .004), (.28, .030), (.285, .036), (.20, .014), (0, .012)], U.GOLD(), ds, n=70)
    Y.bn(ds, (-.16, 0, .06), (.16, .03, .07), .032, Y.BONE())
    FL = [ball(O.INK(), None, (0, 0, 0), .010) for _ in range(4)]

    def anim(t, lt, u):
        k = ease(seg(u, .48, .58))
        q = seg(u, .66, .80)
        R.set(t, look=(-.05 - .85 * k, .35 - .50 * k), pitch=.16 * (1 - k), jaw=.05, lid=lerp(.15, .55, k), arms=((-.7 - .6 * math.sin(PI * seg(u, .6, .76)), -.4, .1),) * 2)
        ds.location, ds.rotation_euler = (.55 + .55 * q, 2.05, .31 + .25 * q * (1 - q) - .24 * q * q), (0, .9 * q, 0)
        for i, o in enumerate(FL):
            a = 4 * t + 1.6 * i
            o.location = (ds.location.x + .16 * math.cos(a), 2.05 + .1 * math.sin(1.3 * a), ds.location.z + .22 + .05 * math.sin(2.1 * a))
        dolly(u, (.45, -.95, .62), (.10, -.80, .72), (-.05, 2.1, .52), (-.02, 2.1, .56), 23, (.05, -.04))
        return {}
    return anim


def s_living(S, T):
    """Velo attacked a living animal: Velo low in the grass of the dune edge, only the back and the eyes; in front, large, Proto's tail goes by; the claw taps the ground: tik, tik, tik."""
    Y.dunes("eve34", 1., 8)
    Y.key(1.1, (0, 2, .5))
    R = Y.Raptor((-.55, 2.6, .0), PI / 2 - .55, 1.05)
    Q = Y.Proto((1.4, 1.95, 0), PI / 2 + .1, 1.)
    for j in range(9):
        for i in range(12):
            a = 2.4 * i + j
            x, y = -1.6 + .30 * j, 2.02 + .12 * math.sin(2 * j)
            K.tube("bsh", [(x, y, 0), (x + .04 * math.cos(a), y + .04 * math.sin(a), .20), (x + .16 * math.cos(a), y + .10 * math.sin(a), .36 + .08 * math.sin(3 * i + j))], .010, mat("l_rd%d" % (i % 2), ((.055, .150, .035), (.13, .20, .040))[i % 2], .7), None, [1.2, 1.4, .3])

    def anim(t, lt, u):
        tp = max(0, math.sin(14 * t)) * (u > .35)
        Q.E.location.x = lerp(.55, 1.9, u)
        Q.set(t, walk=1.35 * u, look=(0, -.1), jaw=.05, lid=.4)
        R.set(t, look=(.25 - .2 * u, .02), crouch=.20, pitch=.12, jaw=.12 * seg(u, .5, .7), lid=0, claw=(-.3 + .6 * tp, -.3), arms=((-1.0, -.7, .1),) * 2, tail=(.22 * math.sin(4 * t), .1))
        dolly(u, (-.85, -.55, .55), (-.35, -.40, .62), (-.15, 2.3, .52), (.05, 2.3, .52), 23, (-.04, .04))
        return {}
    return anim


def s_bitesback(S, T):
    """And that the prey bites too: Velo sits proud beside Proto; clack: the beak has the tail; Velo goes straight up like a rocket, feathers stay in the air."""
    Y.dunes("eve34", 1., 8)
    Y.key(1.2, (0, 2, .7))
    Q = Y.Proto((1.15, 2.45, 0), -PI / 2 - .15, 1.05)
    R = Y.Raptor((-.75, 2.15, .015), -PI / 2 + .35, 1.)
    F = [P.feather(.20, .042, ("dark", "mid")[i % 2], None)[0] for i in range(9)]

    def anim(t, lt, u):
        k = seg(u, .34, .38)
        f = seg(u, .38, .95)
        z = 2.3 * f * (1 - f)
        R.E.location.z = .015 + z
        R.set(t, look=(lerp(-.2, .0, k), lerp(.0, -.50, k)), jaw=.55 * k * (f < .95), lid=lerp(.45, 0, k), arms=((lerp(-.5, -2.2, k), -.3, lerp(.1, 1.0, k)),) * 2, legs=((-.5 * k, .5 * k), (.4 * k, .5 * k)) if k > 0 and f < .97 else None, tail=(.1, .1 + .3 * k))
        Q.set(t, look=(-.10, lerp(.02, .08, k)), jaw=lerp(.42 * seg(u, .1, .28), .02, k), lid=lerp(.3, .55, seg(u, .5, .6)), chew=.6 * (u > .55))
        for i, o in enumerate(F):
            g = seg(u, .37 + .01 * i, 1.)
            o.location = (.12 + .5 * math.sin(2.4 * i) * g, 2.1 + .2 * math.cos(3 * i), .55 + 1.3 * g * (1.2 - g) * (.6 + .06 * i))
            o.rotation_euler = (2 * math.sin(3 * t + i), 1.5 * math.cos(2 * t + i), i)
            o.scale = (1 if g > 0 else .0001,) * 3
        dolly(u, (.35, -1.15, .75), (-.05, -.95, .85), (.05, 2.2, .62), (.05, 2.2, .78), 21, (.05, -.05))
        return {}
    return anim


def s_camera(S, T):
    """Let us photograph them! do not blink, Velo! The old camera on three legs before the bones, Burghi's back under a green cloth, only the wheel and one hand with the rubber ball look out; the hand waves them closer together."""
    Y.dunes("eve34", 1., 6)
    Y.key(1.2, (.2, 2.2, .7))
    R, Q = pair("bone", (.55, 2.9, 0), 1.2)
    C, fl = Y.camera_(None, .95)
    C.location, C.rotation_euler = (-.75, 1.55, 0), (0, 0, PI - .75)
    b = Y.burghi(hat=False)
    n = 70
    a, q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, 36))
    rr = .06 + .33 * np.sin(PI / 2 * np.clip(q * 1.5, 0, 1)) + .05 * q * np.sin(8 * a)
    cl = K.mesh("ccl", np.stack([rr * np.cos(a), rr * np.sin(a) * 1.15, .40 - .92 * q ** 1.6], -1).reshape(-1, 3), OK.grid(n, 36), K.pbr("w_ccl", (.020, .12, .075), .85, bump=.4, bscale=60))
    cl.modifiers.new("t", "SOLIDIFY").thickness = .012

    def anim(t, lt, u):
        w = .05 * math.sin(7 * t)
        bu(T, t, lt, b, -1.10 + w * .5, 1.20, PI - .75, z=.10, look=(0, 0), wide=1., tilt=w, arms=(1.3, 2.35 + .35 * math.sin(10 * t)), blink=9)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_head"].matrix_world.translation
        cl.location, cl.rotation_euler = (h.x + .08, h.y + .08, h.z + .12), (0, w, 0)
        fl.scale = (.0001,) * 3
        dolly(u, (-1.55, -1.15, 1.45), (-.95, -1.35, 1.35), (.0, 2.3, .85), (-.05, 2.3, .85), 20, (.05, -.05))
        return {}
    return anim


def s_noblink(S, T):
    """Velo has not blinked for seventy five million years: nearer and nearer to the skull, the empty ring of the eye; flash!; the picture comes out of the camera and dries: the two of them, for ever; Ziad smiles behind."""
    P.air("nit34", .5)
    Y.dunes("nit34", .5, 7)
    R, Q = Y.skel_pair((-.30, 2.4, -.02))                              # noqa: F841
    K.light("AREA", (-1.6, -.4, 2.2), 60, (1, .78, .46), .8, (0, 2.2, 1.0)).visible_glossy = False
    K.light("AREA", (2.2, 3.6, 2.0), 60, (.42, 1, .74), .8, (0, 2.2, 1.0)).visible_glossy = False
    fl = K.light("AREA", (.4, -.8, 1.6), 0, (1, .88, .62), .3, (.1, 2.2, 1.2))
    fl.visible_glossy = False
    z = Y.ziad((2.3, 6.2, 0), -.40)

    def anim(t, lt, u):
        fl.data.energy = 900 * (math.exp(-26 * max(0, u - .52)) if u > .52 else 0)
        zi(T, t, z, RL, RR, 1, yaw=-.35, pitch=.0, brows=.5, blink=lt - 1.9)
        dolly(u, (1.75, -.55, 1.25), (.95, .85, .62), (.55, 2.6, .62), (.42, 2.3, .34), 22, (.05, -.05), f2=26)
        return {}
    return anim
