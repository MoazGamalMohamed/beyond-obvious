"""FILM 34, scene 9: the fight.

Lines: 0 Z imagine with me: sunset, dunes, Proto eats alone | 1 Z Velo comes near, light as a shadow | 2 B Proto! look behind you! | 3 Z jumps, and holds the head with both hands | 4 Z and sinks the claw at the neck | 5 B I can not look! what is happening? | 6 Z Proto does not run: opens the beak... and bites! | 7 B I heard something break! | 8 Z this is Velo's arm | 9 B a point for Proto! a draw! | 10 Z and neither of them lets go of the other"""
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
SOURCES = [(4, 4, "AMNH"), (8, 8, "AMNH")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_alone)), dict(t0=w(1) - .3, f=live(s_shadow)), dict(t0=w(2) - .3, f=live(s_behind)), dict(t0=w(3) - .3, f=live(s_leap)),
            dict(t0=w(4) - .3, f=live(s_claw)), dict(t0=w(5) - .3, f=live(s_cannot)), dict(t0=w(6) - .3, f=live(s_bite)), dict(t0=w(7) - .3, f=live(s_heard)),
            dict(t0=w(8) - .3, f=live(s_arm)), dict(t0=w(9) - .3, f=live(s_draw)), dict(t0=w(10) - .3, f=live(s_locked))]


A.SKY["dusk34"] = ((.60, .23, .04), [(0, (.10, .032, .008)), (.27, (.88, .33, .045)), (.33, (.50, .19, .035)), (.44, (.060, .10, .065)), (1, (.008, .035, .036))], (4, 9, 3), 1.6, (1, .56, .24))


def dusk(k=.55, y=40, z=4.6, r=4.4, x=0.):
    """The evening of that day: a huge low sun in rust and honey, a warm light from behind, a cool one from the front."""
    h = Y.dunes("dusk34", k, 4, flat=6, amp=1.5)
    ball(glow("w_sud", (1, .40, .035), 1.5), None, (x, y, z), r)
    K.light("AREA", (x * .2, 7.5, 3.2), 170, (1, .50, .14), 2., (0, 2, .5)).visible_glossy = False
    K.light("AREA", (-2.2, -1.2, 2.2), 42, (.62, 1, .74), 1.2, (0, 2, .7)).visible_glossy = False
    return h


def bush(loc, n=18, s=1.):
    for i in range(n):
        a = 2.4 * i
        K.tube("bsh", [loc, (loc[0] + .10 * s * math.cos(a), loc[1] + .10 * s * math.sin(a), loc[2] + .16 * s), (loc[0] + .24 * s * math.cos(a), loc[1] + .24 * s * math.sin(a), loc[2] + (.26 + .06 * math.sin(3 * i)) * s)], .012 * s, mat("l_rd%d" % (i % 2), ((.055, .150, .035), (.13, .20, .040))[i % 2], .7), None, [1.2, 1.6, .3])


def s_alone(S, T):
    """Imagine with me: sunset, dunes, Proto eats alone: the sun as big as a mountain, Proto small before it at a bush, chews; we glide low over the ripples; the wind draws veils."""
    dusk(x=.6)
    Q = Y.Proto((.45, 4.2, 0), -1.15)
    bush((-.62, 3.75, 0))
    G1 = Y.grains(260, 3, es=.8)

    def anim(t, lt, u):
        Q.set(t, look=(.10, .38 - .40 * seg(u, .55, .75)), jaw=.10 + .10 * max(0, math.sin(8 * t)), chew=1., lid=.35, breathe=1.)
        G1(t, .8, 3, ((-5, 5), (1.2, 8), (.02, .5)))
        dolly(u, (-1.9, -1.6, .35), (-.25, .3, .50), (.5, 5, 1.2), (.15, 5, .80), 20, (-.05, .04))
        return {}
    return anim


def s_shadow(S, T):
    """Light as a shadow: we see only the shadow: long claws, a tail, a jaw; it glides over the ripples, over a small lizard that freezes, up to Proto's tail."""
    dusk()
    P0 = K.empty("shd", (0, 0, .035))
    P0.scale = (1.5, 1.8, .004)
    R = Y.Raptor((0, 0, 0), 0, 1., par=P0)
    bk = mat("w_blk2", (.030, .010, .004), 1.)
    todo = [R.E]
    while todo:
        o = todo.pop()
        todo += list(o.children)
        if o.type in ("MESH", "CURVE"):
            for sl in o.material_slots:
                sl.material = bk
    Q = Y.Proto((1.75, 3.6, 0), 2.2)

    def anim(t, lt, u):
        x = lerp(-1.9, .15, ease(u))
        P0.location = (x, 1.75 + .55 * u, .045)
        P0.rotation_euler = (0, 0, PI / 2 + .16)
        R.set(t, walk=1.7 * x, look=(0, .10), jaw=.05 + .3 * seg(u, .7, .9), arms=((-1.1, -.5, .2),) * 2)
        R.E.rotation_euler = (0, PI / 2, 0)
        Q.set(t, look=(0, .25), jaw=.1, chew=1., lid=.3)
        dolly(u, (-1.0, -.9, 1.35), (.35, -.35, 1.05), (-.5, 2.3, .1), (.75, 2.6, .30), 22, (.10, -.06))
        return {}
    return anim


def s_behind(S, T):
    """Look behind you! Burghi on a dune crest with a brass speaking trumpet hops and waves; in front Proto's big head with the bush between the beak: chews, hears nothing."""
    dusk(x=-1.5)
    b = Y.burghi()
    Q = Y.Proto((.95, 2.15, 0), -.75)
    n = 120
    a, q = np.meshgrid(np.linspace(-6, 6, n), np.linspace(-1, 1, 40))
    K.mesh("crs", np.stack([a, 4.6 + 1.6 * q, (.60 + .10 * np.sin(1.1 * a)) * np.exp(-(q / .6) ** 2) - .08], -1).reshape(-1, 3), OK.grid(n, 40), Y.SANDM(0))
    tr = K.empty("trm", (0, 0, 0))
    V.lathe("trm", [(.17, .42), (.15, .40), (.075, .25), (.032, .10), (.026, 0)], U.GOLD(), tr, n=60)

    def anim(t, lt, u):
        hop = abs(math.sin(7 * t))
        bu(T, t, lt, b, -.62, 4.5, .15, z=.50 + .22 * hop, look=(.4, -.25), wide=1.35, brow=.9, tilt=.10 * math.sin(7 * t), arms=(2.5, 2.7 + .25 * math.sin(16 * t)), blink=9)
        tr.location, tr.rotation_euler = (-.60, 4.16, 1.60 + .22 * hop), (PI / 2 + .25, 0, .12)
        Q.set(t, look=(-.15, -.05), jaw=.10 + .14 * max(0, math.sin(9 * t)), chew=1., lid=.45, breathe=1.)
        dolly(u, (-.95, -.95, .95), (-.45, -.75, .85), (.05, 3, .95), (.05, 3, .92), 22, (.05, -.04))
        return {}
    return anim


def s_leap(S, T):
    """The jump, very slow: Velo in the air before the sun, arms and feathers spread, feet forward, sand drops from the toes; Proto turns the head; both hands land on the frill."""
    dusk(x=.3, z=3.6, r=5.)
    R, Q = Y.Raptor((0, 0, 0), PI / 2 - .15, 1.), Y.Proto((1.25, 2.55, 0), PI / 2 + .55)
    D = W.Dots(200, (1, .60, .22), .9, "lpd")
    r = np.random.default_rng(8).random((200, 4))

    def anim(t, lt, u):
        k = lerp(0, 1, u) ** .85
        x, z = lerp(-1.75, .15, k), .10 + 2.6 * k * (1 - k) * 1.05 + .16 * k
        R.E.location = (x, 2.45, z)
        R.set(t, look=(0, .22), jaw=.45 * seg(u, .15, .4), pitch=lerp(-.35, .10, k), arms=((-1.6 - .4 * k, -.3, 1.1 - .7 * k),) * 2, legs=((lerp(.2, -1.25, k), .9), (lerp(.5, -1.0, k), .75)), claw=(-.7, -.7), tail=(.1, .25), lid=0)
        Q.set(t, look=(lerp(0, .75, ease(seg(u, .3, .7))), lerp(.15, -.25, seg(u, .3, .7))), jaw=.10 + .2 * seg(u, .5, .7), lid=0, crouch=.05 + .06 * seg(u, .8, 1.))
        q = np.clip(k * 1.3 - .3 * r[:, 0], 0, 1)
        D.set(np.stack([-1.7 + 1.4 * q * (.6 + .6 * r[:, 1]), 2.45 + .3 * (r[:, 2] - .5), .05 + (1.6 + r[:, 3]) * q * (1 - q)], -1), .010 * r[:, 3] * (q > 0) * (q < 1))
        dolly(u, (-.95, -.8, .45), (.45, -.6, .60), (-.35, 2.4, .80), (.35, 2.5, .72), 22, (-.08, .08))
        return {}
    return anim


def pair(kind="live", c=(0, 2.35, 0), a=1.35, s=1.):
    R, Q = Y.Raptor(kind=kind, s=s), Y.Proto(c, a, s, kind)
    Y.locked(R, Q, 0., 0.)
    return R, Q


def s_claw(S, T):
    """The claw at the neck: very near: the curved black claw slides over the frill's edge to the neck and holds; feathers tremble; behind it Proto's round eye."""
    dusk()
    R, Q = pair()

    def anim(t, lt, u):
        Y.locked(R, Q, t, .0, 1.)
        k = ease(seg(u, .15, .45))
        R.set(t, look=(.25, -.45), jaw=.40, arms=((-.95, -.55, .10), (-1.25, .15, .35)), legs=((lerp(-.75, -1.25, k), lerp(1.0, 1.5, k)), (-.95, .85)), claw=(lerp(.5, -.5, k), -.7), breathe=1.)
        R.B.location.z = 0
        dolly(u, (.95, .55, .62), (.55, .70, .45), (.62, 2.2, .46), (.58, 2.2, .42), 27, (.06, -.05))
        return {}
    return anim


def s_cannot(S, T):
    """I can not look! Burghi has pulled the hat over both eyes and turns on the spot; behind the back a ball of dust from which feathers, a foot, a tail look out; two fingers lift the brim a little."""
    dusk(x=1.)
    b = Y.burghi()
    R, Q = Y.Raptor((.65, 5.2, .3), 1.1, .9), Y.Proto((.75, 5.2, .1), -1.2, .9)
    D = W.Dots(1500, (.50, .22, .06), .06, "cld")
    r = np.random.default_rng(2).random((1500, 5))
    F = [P.feather(.22, .045, ("dark", "mid")[i % 2], None)[0] for i in range(10)]
    hd = K.empty("hnd", (0, 0, 0))
    ball(U.SAFF(), hd, (0, 0, 0), (.21, .055, .115))
    for q in (-1, 1):
        for z in (-1, 1):
            ball(Y.ORANGE(), hd, (q * .185, 0, z * .088), .024)

    def anim(t, lt, u):
        s = math.sin(9 * t)
        R.E.rotation_euler, Q.E.rotation_euler = (.6 * s, .5 * math.sin(7 * t), 5 * t), (.3 * math.sin(8 * t), .4 * s, -4 * t)
        R.set(t, look=(.4 * s, .2), jaw=.4, arms=((-1.5 + .6 * s, -.4, .8),) * 2, legs=((-.8 * s, .6), (.8 * s, .6)))
        Q.set(t, look=(.4 * s, .1), jaw=.3, legs=(.5 * s, -.5 * s, .5 * s, -.5 * s))
        a, e = 2 * PI * r[:, 0] + 3 * t * (.5 + r[:, 1]), np.arccos(1 - r[:, 2])
        rr = .75 + .45 * r[:, 3] + .10 * np.sin(9 * t + 9 * r[:, 4])
        D.set(np.stack([.7 + rr * np.sin(e) * np.cos(a), 5.1 + rr * np.sin(e) * np.sin(a), .05 + .95 * rr * np.cos(e)], -1), .012 + .045 * r[:, 4] ** 2)
        for i, f in enumerate(F):
            q = (.5 * t + i * .1) % 1
            f.location = (.7 + (.4 + 1.5 * q) * math.cos(2.4 * i), 5.0 - .3 * q, .7 + 1.9 * q * (1.25 - q))
            f.rotation_euler = (3 * t + i, 2 * t, i)
        k = seg(u, .70, .80)
        bu(T, t, lt, b, -.55 + .05 * math.sin(20 * t) * (1 - k), 2.1, .25 + .15 * math.sin(3 * t), z=.03, look=(.5 * k, .1), wide=1.2 * k + .15, brow=.95, tilt=.05 * math.sin(20 * t), nod=.1, arms=(2.75, 2.75), blink=9)
        h = bpy.data.objects["b_head"].matrix_world.translation
        hd.location, hd.rotation_euler = (h.x, h.y - .36, h.z + .14 - .27 * k), (.1, .06 * math.sin(20 * t), 0)
        dolly(u, (.45, -1.2, 1.05), (.0, -1.0, 1.15), (-.10, 3, 1.0), (.0, 3, 1.0), 22, (.05, -.05))
        return {}
    return anim


def s_bite(S, T):
    """Proto does not run: opens the beak... and bites: near the beak: it opens as wide as a gate, Velo's thin arm in it; a breath of silence; snap! dust jumps from both."""
    dusk()
    R, Q = pair()
    D = W.Dots(160, (1, .62, .24), .8, "bte")
    r = np.random.default_rng(5).random((160, 4))

    def anim(t, lt, u):
        k = seg(u, .74, .775)
        Y.locked(R, Q, t, k, 1. - .6 * k)
        Q.set(t, crouch=.09, look=(.10, .16 + .12 * ease(seg(u, .2, .6)) * (1 - k)), jaw=lerp(lerp(.12, .62, ease(seg(u, .15, .55))), .17, k), lid=.0 + .35 * k, pitch=.06)
        q = np.clip((u - .75) / .22, 0, 1)
        p = Q.H.matrix_world.translation
        a = 2 * PI * r[:, 0]
        D.set(np.stack([p.x - .15 + .7 * q * np.cos(a) * r[:, 1], p.y - .35 + .4 * q * np.sin(a) * r[:, 1], p.z - .15 + .5 * q * r[:, 2] - .5 * q * q], -1), .009 * r[:, 3] * (0 < q < 1))
        dolly(u, (1.35, .45, .70), (.95, .60, .60), (.72, 2.2, .52), (.72, 2.2, .50), 26, (-.05, .05), f2=28)
        return {}
    return anim


def s_heard(S, T):
    """I heard something break! Burghi stands stiff, a long bread stick in both hands is broken; crumbs; the eyes go to the left half, to the right half."""
    dusk(x=-2.)
    b = Y.burghi()
    bm = K.pbr("w_brd", (.60, .29, .075), .7, bump=.5, bscale=25, col2=(.74, .46, .17), cscale=7)
    ST = []
    for q in (-1, 1):
        e = K.empty("brd", (0, 0, 0))
        K.tube("brd", [(0, 0, 0), (q * .18, 0, .004), (q * .37, 0, 0)], .027, bm, e, [1, 1.1, .8])
        ST.append((e, q))
    CR = [ball(bm, None, (0, 0, -3), .010) for _ in range(14)]

    def anim(t, lt, u):
        k = seg(u, .12, .16)
        bu(T, t, lt, b, .02, 2.0, .0, z=.04, look=(.75 * math.sin(6 * u) * k, -.5 * k), wide=1.35, brow=.9 * k, tilt=.0, arms=(1.45 + .1 * k, 1.45 + .1 * k), blink=lt - 1.0)
        for e, q in ST:
            e.location, e.rotation_euler = (.02 + q * (.01 + .07 * k), 1.66, .83 + .04 * math.sin(PI * seg(u, .12, .3))), (0, -q * .45 * k, 0)
        for i, o in enumerate(CR):
            f = seg(u, .13, .5)
            o.location = (.02 + .22 * math.sin(2.4 * i) * f, 1.62 + .1 * math.cos(3 * i) * f, .83 + (.7 + .3 * math.sin(i)) * f * (1 - f) - .85 * f * f) if k > 0 else (0, 0, -3)
        dolly(u, (.55, -.55, 1.25), (.15, -.35, 1.12), (.02, 2.0, 1.02), (.02, 2.0, 1.02), 24, (.05, -.04))
        return {}
    return anim


def s_arm(S, T):
    """This is Velo's arm: the picture turns to bones: the same pose, dark sand, only the arm in the beak glows like iron from the fire."""
    P.air("nit34", .5)
    Y.dunes("nit34", .5, 4, m=2)
    R, Q = pair("bone")
    K.light("AREA", (-1.8, .2, 2.4), 60, (1, .78, .46), .8, (0, 2.2, .3)).visible_glossy = False
    g = mat("w_hot", (1, .30, .03), .4, emit=(1, .26, .02), es=2.2)
    todo = [R.AR[0][0]]
    while todo:
        o = todo.pop()
        todo += list(o.children)
        if o.type in ("MESH", "CURVE"):
            for sl in o.material_slots:
                sl.material = g
    lp = K.light("POINT", (-.4, 1.7, .5), 6, (1, .4, .08), .1)
    lp.visible_glossy = False

    def anim(t, lt, u):
        Y.locked(R, Q, t, 1., 0.)
        g.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.4 + 1.2 * math.sin(6 * t) ** 2
        lp.data.energy = 4 + 4 * math.sin(6 * t) ** 2
        p = R.AR[0][1].matrix_world.translation
        lp.location = (p.x, p.y - .15, p.z + .15)
        dolly(u, (1.25, .15, .95), (.55, .25, .85), (.45, 2.2, .38), (.50, 2.2, .36), 24, (-.06, .06))
        return {}
    return anim


def s_draw(S, T):
    """A point for Proto! a draw! The score board: the leaf turns: one and one; Burghi rings a brass bell with the whole body."""
    dusk(x=2.)
    E, st = Y.board((-.62, 2.4, .0), 1.0, .12)
    b = Y.burghi()
    be = K.empty("bel", (1.12, 2.0, 1.72))
    V.lathe("bel", [(.17, -.26), (.16, -.24), (.12, -.14), (.10, -.04), (.05, 0), (0, .005)], U.GOLD(), be, n=70)
    cl = K.empty("blc", (0, 0, -.05), be)
    K.tube("blc", [(0, 0, 0), (0, 0, -.22)], .010, O.WOOD(0), cl)
    ball(O.WOOD(0), cl, (0, 0, -.24), .032)
    K.tube("bls", [(1.45, 2.05, 0), (1.45, 2.05, 1.75), (1.12, 2.0, 1.80), (1.12, 2.0, 1.72)], .028, O.WOOD(1))

    def anim(t, lt, u):
        st(1, ease(seg(u, .15, .45)))
        s = math.sin(13 * t)
        be.rotation_euler, cl.rotation_euler = (0, .35 * s, 0), (0, -.7 * s, 0)
        bu(T, t, lt, b, .62, 2.05, -.12, z=.04 + .07 * abs(s), look=(-.4, .1), wide=1.2, brow=.6, tilt=.08 * s, arms=(2.3, 2.5 + .25 * s), blink=lt - 1.)
        dolly(u, (.75, -1.35, 1.0), (.2, -1.15, 1.15), (.05, 2.1, 1.0), (.10, 2.1, 1.05), 22, (-.05, .05))
        return {}
    return anim


def s_locked(S, T):
    """Neither lets go: the two in the last light, locked, breathe hard; we go round them; behind them, very quiet, a thin stream of sand comes down the high dune."""
    dusk(x=.8, z=3.4)
    R, Q = pair()
    n = 90
    a, q = np.meshgrid(np.linspace(-9, 9, 160), np.linspace(0, 1, n))
    H_ = 3.4 * q ** 1.15 * (1 + .10 * np.sin(.5 * a)) - .10
    K.mesh("big", np.stack([a, 5.2 + 7 * q + .4 * np.sin(.8 * a), H_], -1).reshape(-1, 3), OK.grid(160, n), Y.SANDM(0))
    D = W.Dots(600, (1, .58, .20), .7, "trk")
    r = np.random.default_rng(6).random((600, 4))

    def anim(t, lt, u):
        Y.locked(R, Q, t, 1., .35)
        f = (r[:, 0] + .22 * t) % 1
        f = np.where(f < u * 1.4, f, 0)
        q_ = 1 - f
        x = 1.25 + .35 * (r[:, 1] - .5) * (1 + 2 * f) + .12 * np.sin(5 * f)
        D.set(np.stack([x, 5.2 + 7 * q_ - .10 + .4 * np.sin(.8 * x), 3.4 * q_ ** 1.15 * (1 + .10 * np.sin(.5 * x)) - .05], -1), (.010 + .020 * r[:, 3]) * (f > 0))
        dolly(u, (-1.25, -.35, .55), (.55, -.55, .85), (.05, 2.3, .55), (.15, 2.4, .75), 22, (-.07, .06))
        return {}
    return anim
