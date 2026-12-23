"""FILM 11, scene 3: from the census balloon, sewn out of forms. One patch of the green hills turns gold in one breath, sharp as if cut with scissors.

Lines: 0 Z come, let us look from above. What do you see? | 1 B a green hill. And in it... a yellow patch! | 2 Z all the trees of the patch turn yellow together | 3 B together? and who gave the signal? | 4 Z nobody shouts. Nobody rings | 5 Z and their neighbours are still green. As if there were a border between them |
6 B perhaps they have a telephone! | 7 Z or something that ties them. Something we do not see | 8 B I register only what I see! | 9 Z then let us go down. The answer is under your feet | 10 B I have no feet. I have a wheel!
"""
import math
import random

try:
    import bpy
    import cast as C
    import grove as G
    import hotel as H_
    import kit as K
    import numpy as np
    import sea5 as Z5
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(2, 2, "NPS")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_up)), dict(t0=w(1) - .3, f=live(s_patch)), dict(t0=w(2) - .3, f=live(s_turn)), dict(t0=w(3) - .3, f=live(s_signal)), dict(t0=w(4) - .3, f=live(s_bell)), dict(t0=w(5) - .3, f=live(s_border)),
            dict(t0=w(6) - .3, f=live(s_phone)), dict(t0=w(7) - .3, f=live(s_tie)), dict(t0=w(8) - .3, f=live(s_see)), dict(t0=w(9) - .3, f=live(s_down)), dict(t0=w(10) - .3, f=live(s_wheel))]


def crew(zx=.38, bx=-.38, zr=0., zs=True):
    """The balloon with both on board; set(loc, rock) moves all; pose the two after it."""
    E = G.balloon()
    b = G.burghi()
    z = G.ziad((0, 0, 0), zr) if zs else None

    def mv(p, rock=0., yawb=0., yawz=0., zx=zx, bx=bx, by=0., bz=0.):
        E.location, E.rotation_euler = p, (0, rock, 0)
        place(b, p[0] + bx, p[1] + by, p[2] + .02 + bz - bx * rock, yawb)
        if z:
            z.location, z.rotation_euler = (p[0] + zx, p[1], p[2] + .02 - zx * rock), (0, 0, yawz)
    return E, b, z, mv


def s_up(S, T):
    """Come, let us look from above. The balloon of forms bursts out of the golden crowns, leaves fly; Ziad holds a rope and points down; the camera rides up beside them and the hills open."""
    G.high(1)
    HL = G.Hills(-15, 4200, 3)
    HL.set(.25)
    P = [(-2.6, 2.6, -8.2, 7), (2.7, 3.0, -8.4, 7), (-.9, 4.2, -8.6, 7), (1.5, 5.0, -8.6, 7), (-4.2, 4.4, -8.6, 7), (4.4, 4.8, -8.4, 7), (.1, 6.4, -8.8, 7)]
    G.aspens(P, True, 3, 2.0)
    E, b, z, mv = crew()
    fl = G.falling(70, 5, ((-3, 3), (-1, 5), (-3, 3)))

    def anim(t, lt, u):
        fl(lt * 2)
        k = ease(seg(lt, -.4, T.we(0) - T.w(0)))
        p = (0, 0, lerp(-3.4, 0, k))
        mv(p, .04 * math.sin(lt * 1.7), .35, .0)
        hands(z, HANG, ((.52, -.40, 1.02, .5, .3), (-.30, -.12, 1.72, .3, .2)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.7, jaw=T.amp(t, "Z"), yaw=lerp(-.3, .1, seg(u, .3, .6)), pitch=.10, blink=lt - 1.0)
        S3.wear(z)
        C.act(t, 0, look=(.5, -.3), wide=.8, brow=.6, nod=.10, yaw=.2, arms=(1.2, 1.2), blink=lt - 1.5)
        cam((lerp(-1.7, 1.5, ease(u)), lerp(-3.9, -5.6, u), lerp(-.6, 2.4, ease(u))), (0, 1.0, lerp(-.8, 1.55, k)), 20, roll=lerp(.09, -.05, u))
        return {}
    return anim


def scope(b):
    E = K.empty("tsc", (0, 0, 0))
    for i, (r, a, c) in enumerate(((.075, 0, .24), (.062, .22, .44), (.050, .42, .62))):
        V.lathe("ts", [(0, a), (r, a), (r, c), (0, c)], G.GOLD() if i % 2 else G.WOOD(), E, n=40)
        K.prim("torus", "ts", G.GOLD(), E, loc=(0, 0, a + .01), major_radius=r, minor_radius=.010, major_segments=40)
    return E


def s_patch(S, T):
    """A green hill. And in it... a yellow patch! Over his shoulder: the brass spyglass sweeps over green hills and stops dead at one patch of gold, with an edge like a cut."""
    G.high(1)
    HL = G.Hills(-15, 5600, 3, patch=(5., 34., 11.))
    HL.set(1.)
    E, b, z, mv = crew(zs=False, bx=.0)
    SC = scope(b)
    d = T.we(1) - T.w(1) + .3

    def anim(t, lt, u):
        s = T.amp(t, "B")
        k = ease(seg(lt, d * .30, d * .52))
        a = lerp(PI + .35 + .15 * math.sin(lt * 2), PI - .42, k)
        mv((-1.5, 0, 0), .03 * math.sin(lt * 1.6), a, by=.05)
        C.act(t, s, look=(0, -.2), wide=.8, brow=.5, nod=.12, arms=(1.9, 1.7), blink=lt - 1.0, shake=.5 * (lt > d * .5) * (lt < d * .75))
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_head"].matrix_world.translation
        SC.location = h + Vector((.27 * math.sin(a) + .10 * math.cos(a), -.27 * math.cos(a) + .10 * math.sin(a), .10))
        SC.rotation_euler = (PI / 2 + .28, 0, a)
        cam((lerp(-1.2, .2, ease(u)), lerp(-2.5, -2.9, u), lerp(2.5, 2.2, u)), (lerp(-.6, 1.6, ease(seg(u, .2, .7))), 9, lerp(-1.6, -2.6, u)), 20, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_turn(S, T):
    """All the trees of the patch turn yellow together. Free flight: a green hill; from its middle the gold runs outward like ink in water and stops at an invisible line; the balloon is a small dot with its shadow above."""
    G.high(-1, (0, 20, 0))
    HL = G.Hills(-14, 7000, 7, patch=(0., 32., 13.), y=(4, 74))
    E = G.balloon((-7, 24, -1))
    E.scale = (.62,) * 3
    d = T.we(2) - T.w(2) + .3

    def anim(t, lt, u):
        HL.set(ease(seg(lt, d * .12, d * .80)))
        E.location = (lerp(-9, -4, u), lerp(22, 27, u), lerp(-3, -1.6, u))
        E.rotation_euler = (0, .04 * math.sin(lt * 1.6), .1 * lt)
        cam((lerp(-7, 7, ease(u)), lerp(3, 7, u), lerp(4.5, 8.5, u)), (0, 31, -10.5), 21, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_signal(S, T):
    """Together? And who gave the signal? He hangs half over the rim, looks for the culprit left and right, a whistle in one claw, a small flag in the other."""
    G.high(1)
    HL = G.Hills(-13, 4600, 7, patch=(-6., 34., 12.))
    HL.set(1.)
    E, b, z, mv = crew(zs=False)
    FL = K.empty("fl", (0, 0, 0))
    K.tube("fl", [(0, 0, -.12), (0, 0, .50)], .012, G.WOOD(), FL)
    n = 14
    CL = K.mesh("fl", [(0, 0, 0)] * (n * 5), [(i * 5 + j, i * 5 + j + 1, (i + 1) * 5 + j + 1, (i + 1) * 5 + j) for i in range(n - 1) for j in range(4)], K.pbr("flg", (.92, .46, .03), .8), FL)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        c = 1 if lt < 1.0 else -1
        c = c if lt < 1.8 else .4
        mv((0, 0, 0), .05 * math.sin(lt * 2), 0, bx=lerp(-.25, .05, u), by=-.20, bz=.10)
        b.rotation_euler.x = .16
        C.act(t, s, look=(.9 * c, -.45), wide=.9, brow=-.7, yaw=.40 * c, nod=.22, tilt=.10 * c, arms=(2.2 + .3 * math.sin(lt * 9), 1.5), blink=lt - 1.75)
        G.hold(b, FL, 1, (0, 0, .02), (0, .3 + .35 * math.sin(lt * 9), 0))
        co = []
        for i in range(n):
            for j in range(5):
                co += (.36 * i / (n - 1), .045 * math.sin(i * .7 - lt * 15) * i / n, .48 - .055 * j)
        CL.data.vertices.foreach_set("co", co)
        CL.data.update()
        cam((lerp(1.2, -.7, ease(u)), lerp(-2.3, -2.7, u), lerp(1.0, 1.75, u)), (.0, .1, lerp(1.28, 1.24, u)), 22, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_bell(S, T):
    """Nobody shouts. Nobody rings. Between two golden crowns hangs the biggest bell of the world, motionless, a spider's thread from the clapper to the rim; round it, without a sound, one leaf after another turns."""
    G.light("gold", -1)
    P = [(-2.0, 1.6, -5.2, 7.6), (2.1, 1.8, -5.2, 7.4), (-3.4, 3.4, -5.2, 7.6), (3.5, 3.6, -5.2, 7.8), (-.8, 4.8, -5.2, 7.7), (1.0, 6.0, -5.2, 7.6), (-4.8, 5.4, -5.2, 7.6), (4.9, 6.2, -5.2, 7.6)]
    G.aspens(P[:2], True, 3, 2.4)
    G.aspens(P[2:], True, 4, 1.4)
    G.wood(33, 90, 20, 8, 34, (6.5, 8.2), None, .7)
    for o in list(bpy.data.objects):
        if o.name.startswith("as") and o.location.length == 0 and len(o.data.vertices) and max(v.co.z for v in o.data.vertices) > 6:
            o.location.z = -5.2 if min(v.co.z for v in o.data.vertices) > -1 else 0
    K.tube("bm", [(-2.6, 1.3, 1.62), (0, 1.25, 1.70), (2.7, 1.3, 1.60)], .085, G.WOOD(), None)
    BL = K.empty("bbl", (0, 1.25, 1.55))
    pr = [(0, 0), (.16, 0), (.30, -.05), (.36, -.22), (.40, -.55), (.50, -.88), (.66, -1.08), (.68, -1.13), (.62, -1.13), (.46, -.90), (.36, -.55), (.30, -.2), (0, -.12)]
    V.lathe("bb", pr, G.GOLD(), BL, n=90)
    for h, r in ((-.24, .375), (-.92, .53), (-1.02, .61)):
        K.prim("torus", "bb", G.GOLD(), BL, loc=(0, 0, h), major_radius=r, minor_radius=.016, major_segments=90)
    K.prim("torus", "bb", G.GOLD(), BL, loc=(0, 0, .08), rot=(PI / 2, 0, 0), major_radius=.10, minor_radius=.032, major_segments=40)
    K.tube("bb", [(0, 0, -.3), (0, 0, -1.12)], .022, G.WOOD(), BL)
    K.prim("ico_sphere", "bb", G.GOLD(), BL, loc=(0, 0, -1.20), radius=.095, subdivisions=4)
    sl = K.pbr("web", (.95, .95, .90), .4, emit=(1, .95, .8), es=.35)
    for i in range(6):
        a = -2.6 + i * .42
        K.tube("wb", [(0, 0, -1.2), (.34 * math.cos(a), .34 * math.sin(a), -1.19), (.665 * math.cos(a), .665 * math.sin(a), -1.13)], .0035, sl, BL)
    for r in (.2, .34, .48):
        K.tube("wb", [(r * math.cos(-2.6 + i * .42), r * math.sin(-2.6 + i * .42), -1.2 + .07 * r + .012 * (i % 2)) for i in range(6)], .003, sl, BL)
    SP = K.empty("sp", (0, 0, 0), BL)
    K.prim("ico_sphere", "sp", G.BLACK(), SP, radius=.042, subdivisions=3)
    K.prim("ico_sphere", "sp", G.BLACK(), SP, loc=(0, -.045, .008), radius=.027, subdivisions=3)
    EY = Z5.eyes(SP, .014, .022, -.066, .012)
    for q in (-1, 1):
        for i in range(4):
            a = -.7 + .45 * i
            K.tube("sp", [(q * .03, a * .04, .01), (q * .085, a * .09, .055), (q * .12, a * .14, -.015)], .006, G.BLACK(), SP)
    fl = G.falling(60, 7, ((-4, 4), (-1.5, 4), (-2.5, 3)))

    def anim(t, lt, u):
        fl(t)
        g = lerp(.15, .85, ease(seg(lt, .3, 2.2)))
        a = -2.6 + 1.05
        SP.location = (.60 * g * math.cos(a), .60 * g * math.sin(a), -1.165 + .015 * math.sin(lt * 14) * .3)
        SP.rotation_euler = (0, 0, .6 * math.sin(lt * 3))
        Z5.look(EY, .6 * math.sin(lt * 3), 0, .014, lt - 1.2, .4)
        cam((lerp(-1.9, 1.0, ease(u)), lerp(-1.5, -2.0, u), lerp(-1.35, .55, ease(u))), (0, 1.25, lerp(.62, .92, u)), 22, roll=lerp(.12, -.06, u))
        return {}
    return anim


def s_border(S, T):
    """And their neighbours are still green. As if there were a border between them. On the ground: left the green wood, right the golden one, between them a line one could draw; a barrier pole with Burghi as customs man, a deer passes under it politely."""
    G.light("gold", 1)
    o = G.ground()
    G.TB.paint(o, lambda c, n: (0, 0, 0)) if False else None
    q = random.Random(5)
    L1, R1 = [(-1.3 - .95 * i - q.uniform(0, .3), 1.0 + 1.1 * (i % 3) + q.uniform(0, .3), 0, q.uniform(5.4, 6.6)) for i in range(6)], [(1.3 + .95 * i + q.uniform(0, .3), 1.0 + 1.1 * (i % 3) + q.uniform(0, .3), 0, q.uniform(5.4, 6.6)) for i in range(6)]
    G.green(G.aspens(L1, True, 4, 1.6))
    G.aspens(R1, True, 5, 1.6)
    G.green(G.wood(8, 85, 17, 3.6, 34, (5, 8), lambda a, b: a > -.55 - .02 * b, .9))
    G.wood(9, 85, 17, 3.6, 34, (5, 8), lambda a, b: a < .55 + .02 * b, .9)
    PO = K.empty("bp", (-1.0, .55, .95))
    for i in range(9):
        K.prim("cylinder", "bp", K.pbr("cre", G.CREAM, .6) if i % 2 else K.pbr("prt", G.RED, .55), PO, loc=(.125 + .25 * i, 0, 0), rot=(0, PI / 2, 0), radius=.042, depth=.25, vertices=30)
    K.prim("ico_sphere", "bp", G.GOLD(), PO, loc=(-.10, 0, 0), radius=.10, subdivisions=4)
    K.prim("cylinder", "bp", G.WOOD(), None, loc=(-1.0, .62, .5), radius=.055, depth=1.05, vertices=30)
    b = G.burghi()
    D = G.Deer((1.6, .95, 0), PI / 2 * -1, .82, True)
    fl = G.falling(40, 8, ((.4, 5), (-1, 4), (0, 5)))
    d = T.we(5) - T.w(5) + .3

    def anim(t, lt, u):
        fl(t)
        k = ease(seg(lt, d * .22, d * .45)) * (1 - ease(seg(lt, d * .88, d * .99)))
        PO.rotation_euler = (0, -1.0 * k, 0)
        place(b, -1.30, -.02, 0, .55)
        C.act(t, 0, look=(.7, .1), wide=.1, brow=.8, yaw=.2, nod=-.05, arms=(lerp(1.0, 2.6, k), 1.0), blink=lt - .8)
        x = lerp(2.5, -.9, seg(lt, d * .10, d * 1.0))
        D.E.location.x = x
        D.pose(t, walk=lt * 7.5, look=(-.2, .0), wide=.15, yaw=.5 * seg(lt, d * .3, d * .5) * (1 - seg(lt, d * .7, d * .9)), nod=.12 * math.sin(PI * seg(lt, d * .55, d * .75)), blink=lt - 1.9, ears=.5)
        cam((lerp(1.0, -.4, ease(u)), lerp(-3.4, -4.4, u), lerp(1.0, 1.75, u)), (lerp(.2, 0, u), .8, lerp(1.25, 1.45, u)), 22, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_phone(S, T):
    """Perhaps they have a telephone! He has the receiver of an old brass telephone at his ear, its cord winds down round a golden trunk; he dials on a knot, listens, beams."""
    G.light("gold", -1)
    G.ground()
    G.rows(41, xs=(-3.3, -2.2, .62, 2.0, 3.2), y=.62)
    b = G.burghi()
    bk, gd = G.BLACK(), G.GOLD()
    BX = K.empty("ph", (.60, .34, 1.28))
    K.prim("cube", "ph", G.WOOD(), BX, scale=(.16, .06, .22), size=2, bevel=.02)
    for x in (-.07, .07):
        K.prim("ico_sphere", "ph", gd, BX, loc=(x, -.06, .16), scale=(.055, .04, .055), subdivisions=4)
    DL = K.empty("dl", (0, -.075, -.03), BX)
    K.prim("cylinder", "ph", bk, DL, rot=(PI / 2, 0, 0), radius=.115, depth=.02, vertices=60, bevel=.006)
    for i in range(10):
        a = i * .52
        K.prim("cylinder", "ph", K.pbr("cre", G.CREAM, .6), DL, loc=(.080 * math.cos(a), -.012, .080 * math.sin(a)), rot=(PI / 2, 0, 0), radius=.016, depth=.006, vertices=20)
    K.prim("cylinder", "ph", gd, DL, loc=(0, -.012, 0), rot=(PI / 2, 0, 0), radius=.035, depth=.01, vertices=30)
    RC = K.empty("rc", (0, 0, 0))
    K.tube("rc", [(0, .0, -.12), (0, .05, -.07), (0, .06, 0), (0, .05, .07), (0, 0, .12)], .024, bk, RC, [1.1, .9, .8, .9, 1.1])
    for q in (-1, 1):
        K.prim("cylinder", "rc", gd, RC, loc=(0, -.02, .125 * q), rot=(PI / 2, 0, 0), radius=.052, depth=.05, vertices=40, bevel=.01)
    n = 120
    CO = K.tube("co", [(0, 0, 0)] * 2, .008, bk, None)
    CO.hide_render = True
    CB = [K.prim("ico_sphere", "cb", bk, None, radius=.013, subdivisions=2) for _ in range(70)]
    fl = G.falling(40, 11)

    def anim(t, lt, u):
        fl(t)
        s = T.amp(t, "B")
        place(b, -.12, -.10, 0, .40)
        C.act(t, s, look=(.6, .1), wide=.8, brow=.9, yaw=.15, tilt=.14 + .04 * math.sin(lt * 5), arms=(1.6 + .2 * math.sin(lt * 13) * (lt < .9), 2.35), blink=lt - 1.2)
        DL.rotation_euler.y = 2.2 * abs(math.sin(lt * 3.4)) * (lt < 1.4)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_head"].matrix_world
        RC.matrix_world = h @ G.Matrix.Translation((-.40, -.06, .02)) @ G.Matrix.Rotation(-PI / 2, 4, "Z")
        a, e = RC.matrix_world @ Vector((0, 0, -.16)), BX.matrix_world @ Vector((0, -.02, -.23))
        for i, o in enumerate(CB):
            g = i / (len(CB) - 1)
            p = a.lerp(e, g) + Vector((0, 0, -.55 * 4 * g * (1 - g) * .5))
            o.location = p + Vector((.025 * math.cos(i * 1.1), .025 * math.sin(i * 1.1), 0))
        cam((lerp(-1.1, .7, ease(u)), lerp(-2.7, -2.4, u), lerp(1.15, 1.45, u)), (lerp(.05, .18, u), .1, lerp(1.24, 1.28, u)), 23, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_tie(S, T):
    """Or something that ties them. Something we do not see. Ziad on the rim of the basket, chin on the hand, the evening sun on the scarf; below glides the golden patch with the shadow of the balloon."""
    G.high(-1)
    HL = G.Hills(-13, 5600, 7, patch=(4., 30., 12.))
    HL.set(1.)
    E, b, z, mv = crew(zx=.12, bx=-.52, zr=0)

    def anim(t, lt, u):
        mv((0, 0, 0), .03 * math.sin(lt * 1.5), .9, .18)
        z.location.y = -.12
        hands(z, HANG, ((.24, -.44, .98, .3, .5), (-.16, -.44, 1.00, .3, .5)), 1)
        k = ease(seg(lt, 1.0, 1.6))
        K.face(z, brows=lerp(.3, .8, k), lids=.08, jaw=T.amp(t, "Z"), yaw=lerp(.40, .02, k), pitch=lerp(.16, .02, k), blink=lt - 1.5)
        S3.wear(z)
        C.act(t, 0, look=(.6, .1), wide=.2, brow=-.5, yaw=.2, arms=(1.0, 1.0), blink=lt - .6)
        cam((lerp(-1.4, .5, ease(u)), lerp(-2.3, -1.75, u), lerp(2.15, 1.80, u)), (lerp(.1, .14, u), .2, lerp(1.32, 1.46, u)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_see(S, T):
    """I register only what I see! He turns round: field glasses in front of his eyes, in each lens an eye as big as a plate; he leans into the picture until they fill it, then lifts them off."""
    G.high(1)
    HL = G.Hills(-13, 4200, 3, patch=(-4., 32., 12.))
    HL.set(1.)
    E, b, z, mv = crew(zs=False, bx=0.)
    bpy.context.view_layer.update()
    FG = K.empty("fg", (0, 0, 0))
    bk, wh, pk = G.BLACK(), K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, .95, .85), es=.35), K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    PU = []
    for q in (-1, 1):
        V.lathe("fg", [(0, 0), (.10, 0), (.11, .10), (.155, .24), (.19, .34), (.19, .37), (.165, .37), (.150, .34), (0, .33)], bk, FG, n=60).matrix_local = G.Matrix.Translation((q * .20, 0, 0)) @ G.Matrix.Rotation(PI / 2, 4, "X")
        K.prim("torus", "fg", G.GOLD(), FG, loc=(q * .20, -.365, 0), rot=(PI / 2, 0, 0), major_radius=.178, minor_radius=.014, major_segments=60)
        K.prim("uv_sphere", "fg", wh, FG, loc=(q * .20, -.33, 0), scale=(.160, .055, .160), segments=50, ring_count=30)
        p = K.empty("pu", (q * .20, -.375, 0), FG)
        K.prim("uv_sphere", "fg", pk, p, scale=(.068, .022, .078), segments=30, ring_count=20)
        K.prim("uv_sphere", "fg", wh, p, loc=(.022, -.018, .028), scale=(.018, .008, .018), segments=16, ring_count=10)
        PU.append((p, q))
    K.prim("cylinder", "fg", G.GOLD(), FG, loc=(0, -.12, .02), rot=(PI / 2, 0, 0), radius=.035, depth=.2, vertices=30)
    d = T.we(8) - T.w(8) + .3

    def anim(t, lt, u):
        s = T.amp(t, "B")
        k = ease(seg(lt, .0, .5))
        mv((0, 0, 0), .04 * math.sin(lt * 2), lerp(2.2, .0, k), by=-.05)
        off = ease(seg(lt, d * .86, d * .98))
        C.act(t, s, look=(0, 0), wide=.5, brow=-.6, yaw=0, nod=.05 + .08 * math.sin(lt * 7), arms=(2.35, 2.35), blink=9)
        bpy.context.view_layer.update()
        FG.matrix_world = bpy.data.objects["b_head"].matrix_world @ G.Matrix.Translation((0, -.24, .24 - .5 * off))
        c = math.sin(lt * 3.6)
        for p, q in PU:
            p.location = (q * .20 + .060 * c, -.375, .045 * math.sin(lt * 5.1))
        cam((lerp(.9, -.05, ease(u)), lerp(-2.7, -1.75, ease(u)), lerp(1.7, 1.42, u)), (0, 0, lerp(1.32, 1.36, u)), 22, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_down(S, T):
    """Then let us go down. The answer is under your feet. From above through the ropes: Ziad pulls the cord; the envelope sighs, the golden crowns rush up round the basket like a sea, close over the camera."""
    G.high(1, (0, 0, -3))
    G.ground(z=-13.4, y=4)
    G.wood(21, 200, 13, -9, 16, (7, 8.6), lambda a, b: math.hypot(a, b) < 1.7, 1.1)
    for o in bpy.data.objects:
        if o.name.startswith("as"):
            o.location.z = -13.4
    E, b, z, mv = crew(zx=.36, bx=-.36)
    d = T.we(9) - T.w(9) + .4
    fl = G.falling(70, 13, ((-3, 3), (-3, 3), (-11, 0)))

    def anim(t, lt, u):
        fl(-lt * 1.6)
        k = seg(lt, .3, d) ** 1.7
        p = (0, 0, lerp(0, -9.4, k))
        mv(p, .06 * math.sin(lt * 2.4), .5, -.1)
        hands(z, HANG, ((.24, -.10, lerp(1.95, 1.72, seg(lt, .3, .6)), .2, .2), (-.42, -.40, 1.02, .3, .4)), ease(seg(lt, .0, .3)))
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=-.35, pitch=.02, blink=lt - 1.3)
        S3.wear(z)
        C.act(t, 0, look=(.3, -.7), wide=1., brow=.5, nod=.18, arms=(1.8, 1.8), blink=lt - 1.0)
        a = lerp(-.5, .5, ease(u))
        cam((3.1 * math.sin(a), -3.1 * math.cos(a), p[2] + lerp(2.9, 2.25, u)), (0, 0, p[2] + lerp(1.05, 1.30, u)), 21, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_wheel(S, T):
    """I have no feet. I have a wheel! From the wheel upwards to his offended face: it spins on golden leaves, the leaves fly backwards; then below it the ground gives a crack, he looks down, at us, down: a hole."""
    G.light("gold", 1)
    G.ground()
    G.rows(51)
    b = G.burghi()
    q = random.Random(8)
    m = K.pbr("asg", (.95, .56, .03), .55, sss=.3, emit=(1, .46, .01), es=.16, col2=(.98, .74, .10), cscale=5)
    LV = [(G.leaf(None, q.uniform(.04, .075), veins=False), q.uniform(-1.3, 1.3), q.uniform(-1.0, .5), q.random(), q.uniform(2, 6)) for _ in range(46)]
    HO = K.prim("cylinder", "ho", K.pbr("hol", (.012, .006, .003), 1.), None, loc=(0, -.02, .012), radius=.46, depth=.02, vertices=60)
    RM = [K.prim("ico_sphere", "ho", K.pbr("ert", (.24, .10, .03), .95, bump=1., bscale=12), None, loc=(.47 * math.cos(a), -.02 + .47 * math.sin(a), .02), scale=(.09 * q.uniform(.7, 1.3), .08, .06 * q.uniform(.7, 1.4)), subdivisions=3) for a in np.linspace(0, 2 * PI, 22, endpoint=False)]
    d = T.we(10) - T.w(10) + 1.3

    def anim(t, lt, u):
        s = T.amp(t, "B")
        g = seg(lt, d * .66, d * .70)
        f = max(0, lt - d * .90)
        HO.scale = (g + .001, g + .001, 1)
        for o in RM:
            o.location.x, o.location.y = o.location.x, o.location.y
            o.hide_render = g < .5
        place(b, 0, 0, -7.5 * f * f + (.02 * math.sin(lt * 40) if lt < d * .55 else 0), .15 * math.sin(lt * 2) * (g < .1))
        dn = seg(lt, d * .70, d * .74) * (1 - seg(lt, d * .78, d * .81)) + seg(lt, d * .86, d * .88)
        C.act(t, s, look=(0, -.9 * dn), wide=.2 + .8 * g, brow=lerp(-.9, .9, g), nod=lerp(-.05, .28, dn), arms=(1.3 + 1.1 * g, 1.3 + 1.1 * g), blink=lt - .9)
        for E, x, y, a, w in LV:
            h = (lt * .9 + a) % 1
            fly = lt < d * .55 and abs(x) < .6
            E.location = (x, y + (.9 * h if fly else 0), .03 + (.55 * math.sin(PI * h) if fly else 0))
            E.rotation_euler = (-1.45 + (h * w * 2 if fly else .1 * a), (h * w if fly else 0), a * 6)
        k = ease(seg(lt, .15, d * .42))
        cam((lerp(.55, -.25, k), lerp(-1.0, -2.8, k), lerp(.22, lerp(1.45, 1.75, seg(u, .6, .9)), k)), (0, 0, lerp(.20, lerp(1.12, .85, seg(u, .62, .8)), k)), 23, roll=lerp(.12, -.04, u))
        return {}
    return anim
