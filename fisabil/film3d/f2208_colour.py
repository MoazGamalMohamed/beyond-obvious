"""FILM 22, scene 8: the colour nobody sees.

Lines: 0 B do we know its colour? | 1 Z yes! In the skin remained traces of its pigment: red like copper | 2 B red?! Then everyone will see it! | 3 Z look again: its back is dark, and its belly is light | 4 B forgot to finish the painting? |
5 Z an old trick! The light comes from above, and the shadow falls below... so the shape vanishes. The gazelle does it today (it melts into the ferns) | 6 B where did it go? | 7 Z the question is: a beast of more than a tonne... hides from whom? (a heavy step, far away) | 8 B nice question. I do not want the answer
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import store as I
    import taiga as A
    import club as Q
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import radio as D
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Quaternion, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
    mat = R.mat
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Current Biology 2017"), (3, 3, "Current Biology 2017"), (5, 5, "Current Biology 2017")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_palette)), dict(t0=w(1) - .3, f=live(s_pigment)), dict(t0=(w(1) + 2 * e(1)) / 3, f=live(s_copper)), dict(t0=w(2) - .3, f=live(s_red)), dict(t0=w(3) - .3, f=live(s_again)), dict(t0=w(4) - .3, f=live(s_brush)), dict(t0=w(5) - .3, f=live(s_ball)),
            dict(t0=(w(5) + e(5)) / 2, f=live(s_gazelle)), dict(t0=e(5) + .1, f=live(s_melt)), dict(t0=w(6) - .3, f=live(s_where)), dict(t0=w(7) - .3, f=live(s_whom)), dict(t0=e(7) + .1, f=live(s_far)), dict(t0=w(8) - .3, f=live(s_answer))]


PAINT = ((.52, .10, .02), (.70, .42, .05), (.10, .24, .08), (.26, .13, .05), (.80, .68, .42))


def palette():
    E = K.empty("pal", (0, 0, 0))
    P = [(.24 * math.cos(a) * (1.25 + .10 * math.cos(2 * a)), .17 * math.sin(a) * (1 + .15 * math.cos(a)), 0) for a in np.linspace(0, 2 * PI, 60)[:-1]]
    n = len(P)
    K.mesh("pa", [(x, y, z) for z in (-.009, .009) for x, y, _ in P], [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], Y.WALN(), E, smooth=False)
    for i, c in enumerate(PAINT):
        a = .5 + i * .75
        K.prim("uv_sphere", "pa", mat("pn%d" % i, c, .15, coat=1.), E, loc=(.19 * math.cos(a), .105 * math.sin(a), .012), scale=(.045, .038, .018), segments=30, ring_count=18)
    return E


def brush(col=(.52, .10, .02)):
    E = K.empty("bru", (0, 0, 0))
    K.tube("br", [(0, 0, -.02), (0, 0, .16), (0, 0, .36)], .013, Y.WALN(), E, [.8, 1.1, .5])
    K.prim("cylinder", "br", Y.BRASS(), E, loc=(0, 0, -.045), radius=.017, depth=.07, vertices=20)
    K.tube("br", [(0, 0, -.07), (0, 0, -.12), (0, .004, -.17)], .020, mat("brh", col, .5), E, [1, 1.1, .1])
    return E


def s_palette(S, T):
    """Do we know its colour? Burghi in a painter's beret stands before an easel, thumb out; on the canvas the dragon has stripes, spots and checks."""
    h, F = Y.land(ferns=65, seed=31, path=lambda y: .9)
    N = Y.Nodo((1.55, 4.3, 0), -.85)
    b = Y.burghi(False)
    PA, BR = palette(), brush()
    BT = K.empty("bt", (0, 0, 0))
    K.prim("uv_sphere", "bt", mat("bt_m", (.07, .20, .11), .95, bump=.6, bscale=50), BT, loc=(.05, 0, .035), scale=(.40, .36, .085), segments=60, ring_count=30)
    K.tube("bt", [(.05, 0, .10), (.06, 0, .17)], .014, mat("bt_m", (.07, .20, .11), .95, bump=.6, bscale=50), BT)
    EA = K.empty("ea", (-.42, .30, 1.02))
    EA.rotation_euler = (-.10, 0, .55)
    K.prim("cube", "ea", Y.CREAM(), EA, scale=(.40, .015, .30), size=2, bevel=.008)
    for x, q in ((-.25, 0), (.25, 0), (0, .5)):
        K.tube("ea", [(x * .4, .03, .42), (x, .03 + q, -1.02)], .018, Y.WALN(), EA)
    P = [(-.9, .02), (-.75, .13), (-.5, .17), (-.2, .33), (.2, .36), (.5, .26), (.95, .06), (.5, .04), (.42, -.15), (.30, -.15), (.26, .0), (-.25, .0), (-.30, -.15), (-.42, -.15), (-.42, .02), (-.7, -.03)]
    K.mesh("ea", [(.34 * x, -.020, .34 * z_ - .03) for x, z_ in P], [tuple(range(len(P)))], mat("pn1", PAINT[1], .5), EA, smooth=False)
    for i in range(6):
        K.prim("cube", "ea", mat("pn%d" % (i % 3), PAINT[(i * 2) % 5], .5), EA, loc=(-.13 + .055 * i, -.024, .035), rot=(0, .2, 0), scale=(.010, .003, .055), size=2)
    for i in range(5):
        K.prim("cylinder", "ea", mat("pn3", PAINT[3], .5), EA, loc=(-.10 + .05 * i, -.027, .0), rot=(PI / 2, 0, 0), radius=.014, depth=.004, vertices=24)
    A.key(1.3, (0, .3, 1.))

    def anim(t, lt, u):
        F.set(t)
        N.set(t, look=(.1, .15), jaw=Y.chew(t), lid=.3)
        s = math.sin(lt * 4)
        bu(T, t, lt, b, .35, .15, -.35, look=(lerp(-.5, .6, seg(u, .45, .55)), .1), wide=.4, brow=.3, tilt=.10 + .03 * s, arms=(1.5 + .15 * s, 1.1), blink=lt - 1.)
        bpy.context.view_layer.update()
        BT.matrix_world = bpy.data.objects["b_head"].matrix_world @ Matrix.Translation((.02, .05, .325)) @ Matrix.Rotation(.15, 4, "Y") @ Matrix.Rotation(-.14, 4, "X") @ Matrix.Scale(.86, 4)
        h_ = bpy.data.objects["b_hand.-1"].matrix_world.translation
        BR.location, BR.rotation_euler = h_ + Vector((-.02, -.04, .02)), (.3, 2.1 + .15 * s, .3)
        PA.location, PA.rotation_euler = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((.10, -.06, .03)), (.5, .15, 0)
        cam((lerp(.95, -.15, ease(u)), lerp(-2.2, -1.9, u), lerp(1.2, 1.35, u)), (lerp(.1, .15, u), .4, lerp(1.05, 1.08, u)), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_pigment(S, T):
    """Yes! In the skin remained traces of its pigment. Huge: a landscape of skin scales, grey; the camera dives between two scales; there small beads begin to glow copper red, more and more."""
    A.air("honey", .30)
    sk = mat("pg_s", (.20, .135, .08), .8, bump=1., bscale=8, col2=(.12, .08, .045), cscale=3)
    q = random.Random(4)
    P = []
    for i in range(11):
        for j in range(12):
            P.append((-3.2 + .62 * i + .31 * (j % 2) + q.uniform(-.05, .05), -1.2 + .55 * j + q.uniform(-.05, .05)))
    for x, y in P:
        K.prim("uv_sphere", "pg", sk, None, loc=(x, y, .0), rot=(q.uniform(-.1, .1), q.uniform(-.1, .1), q.uniform(0, 1)), scale=(.30, .27, .20 + .05 * q.random()), segments=40, ring_count=24)
    K.prim("cube", "pg", mat("pg_d", (.05, .032, .018), .9), None, loc=(0, 2, -.06), scale=(6, 6, .05), size=2)
    n = 520
    r_ = np.random.default_rng(5)
    X = np.column_stack([r_.uniform(-2.6, 2.6, n), r_.uniform(-.9, 4.4, n)])
    PA = np.array(P)
    D2 = np.sort(np.hypot(X[:, None, 0] - PA[None, :, 0], X[:, None, 1] - PA[None, :, 1]), 1)
    keep = D2[:, 0] > .20
    X = X[keep]
    n = len(X)
    D_ = W.Dots(n, (.55, .055, .006), .38, "pm")
    st = r_.random(n)
    L1 = K.light("POINT", (0, .6, .55), 0, (1, .30, .08), .3)
    K.light("AREA", (-2.5, 3.5, 2.2), 90, (1, .82, .5), 1., (0, 1, 0)).visible_glossy = False

    def anim(t, lt, u):
        k = np.clip((u * 1.3 - st * .8 - .15) / .15, 0, 1)
        D_.set(np.column_stack([X, .055 + .012 * np.sin(t * 2 + 9 * st)]), .050 * k * (.6 + .6 * np.modf(st * 7)[0]) + 1e-5)
        L1.data.energy = 34 * seg(u, .2, .9)
        cam((lerp(-.8, .35, ease(u)), lerp(-.9, -.05, ease(u)), lerp(2.3, 1.05, ease(u))), (lerp(0, .15, u), lerp(1.0, .95, u), .0), 25, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_copper(S, T):
    """Red like copper! Ziad breathes on a copper pan and polishes it; in it the dragon mirrors itself, and beside it stands the dragon: the same red."""
    h, F = Y.land(ferns=65, seed=32, path=lambda y: 1.2)
    N = Y.Nodo((1.30, 2.6, 0), -1.0)
    z = Y.ziad((0, 0, 0), 0)
    PN = K.empty("pn", (0, 0, 0))
    V.lathe("pn", [(0, 0), (.20, 0), (.235, .02), (.245, .065), (.235, .065), (.225, .025), (.19, .008), (0, .008)], Y.COPPER(), PN, n=80)
    K.tube("pn", [(.23, 0, .05), (.40, 0, .075), (.56, 0, .08)], .016, Y.BRASS(), PN)
    CL = K.prim("uv_sphere", "cl", mat("cl_c", (.62, .46, .20), .95, bump=.8, bscale=30), None, scale=(.06, .05, .04), segments=26, ring_count=18)
    A.key(1.4, (0, .5, 1.2))

    def anim(t, lt, u):
        F.set(t)
        N.set(t, look=(-.15, .1), jaw=Y.chew(t), lid=.25)
        a = lt * 9
        k = seg(u, .55, .7)
        z.location, z.rotation_euler = (-.55, .45, 0), (0, 0, .5)
        p = Vector((.12, -.46, 1.20))
        zi(T, t, z, (lerp(.12 + .07 * math.cos(a), .42, k), lerp(-.52, -.38, k), lerp(1.22 + .07 * math.sin(a), 1.30, k), -.3, .6), (-.20, -.40, 1.12, .5, .6), 1, yaw=lerp(.05, .5, k), pitch=lerp(.2, .0, k), brows=.8, blink=lt - 1.4)
        PN.location = z.matrix_basis @ p
        PN.rotation_euler = (PI / 2 - .12, .15 * math.sin(lt), .35)
        CL.location = z.matrix_basis @ Vector((lerp(.12 + .07 * math.cos(a), .42, k), lerp(-.55, -.43, k), lerp(1.22 + .07 * math.sin(a), 1.27, k)))
        cam((lerp(-1.1, .15, ease(u)), lerp(-2.1, -1.9, u), lerp(1.3, 1.4, u)), (lerp(.0, .3, u), .7, lerp(1.10, 1.06, u)), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_red(S, T):
    """Red?! Then everyone will see it! Burghi holds two fern leaves before the giant; it sticks out left, right, above and below."""
    h, F = Y.land(ferns=65, seed=33, clear=2.0)
    N = Y.Nodo((.15, 2.5, 0), -PI / 2 + .3)
    b = Y.burghi()
    v, f = Y.J.leaf("f", L=1., W=.30, bend=.5, teeth=24)
    LV = [K.mesh("lv", v, f, Y.greens()[i]) for i in range(2)]
    A.key(1.3, (0, .8, 1.))

    def anim(t, lt, u):
        F.set(t)
        N.set(t, look=(.2, .05), jaw=Y.chew(t), lid=.3)
        s = math.sin(lt * 5)
        bu(T, t, lt, b, .10 + .35 * math.sin(lt * 1.5), .45, .1 * s, look=(.5 * s, .3), wide=.8, brow=1., tilt=.07 * s, arms=(2.3 + .2 * s, 2.3 - .2 * s), blink=lt - .9)
        bpy.context.view_layer.update()
        for q, o in zip((-1, 1), LV):
            o.location = bpy.data.objects["b_hand.%d" % q].matrix_world.translation
            o.rotation_euler = (1.25, q * .35 + .1 * s, PI)
        cam((lerp(-1.6, .9, ease(u)), lerp(-2.9, -2.6, u), lerp(.8, 1.35, u)), (.05, 1.4, lerp(1.05, 1.10, u)), 22, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_again(S, T):
    """Look again: its back is dark, and its belly is light. The camera sinks from the back down over the flank to the belly, Ziad crouches there and lights it with the lantern: pale like cream."""
    h, F = Y.land("honey", .75, ferns=60, seed=34, clear=2.2)
    N = Y.Nodo((.1, 2.4, .0), -PI / 2 + .12, 1.12)
    z = Y.ziad((0, 0, 0), 0)
    LA, L_ = Y.lamp(None, 1., 70)
    A.key(1.0, (-.5, 1.1, .9))

    def anim(t, lt, u):
        F.set(t)
        N.set(t, look=(-.1, .1), jaw=Y.chew(t), lid=.35)
        k = ease(seg(u, .40, .62))
        g = math.sin(lt * 2)
        z.location, z.rotation_euler = (-1.30, .62, lerp(0, -.45, k)), (0, 0, PI - .95)
        h_ = Vector((-.24, -.50, lerp(1.50, .98, k) + .01 * g))
        zi(T, t, z, (.28, -.30, 1.08, -.3, .3), (h_.x, h_.y, h_.z, .1, .8), 1, yaw=-.40, pitch=lerp(-.05, .15, k), brows=.8, blink=lt - 1.9)
        LA.location = z.matrix_basis @ (h_ + Vector((0, -.03, -.03)))
        cam((lerp(1.3, .35, ease(u)), lerp(-1.1, -1.3, u), lerp(2.1, .55, ease(seg(u, .1, .8)))), (lerp(.1, -.35, u), 1.8, lerp(1.25, .80, ease(seg(u, .1, .8)))), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_brush(S, T):
    """Forgot to finish the painting? Burghi lies on a creeper board under the belly like a mechanic, brush and tin of paint; a drop falls on his nose."""
    h, F = Y.land(ferns=50, seed=35, clear=2.2)
    N = Y.Nodo((.4, 1.15, .30), -PI / 2, 1.2)
    b = Y.burghi(False)
    BR = brush()
    K.prim("cube", "cb", Y.WALN(), None, loc=(.75, .55, .09), scale=(.45, .26, .02), size=2, bevel=.01)
    for x in (.4, 1.1):
        for y in (-.2, .2):
            K.prim("cylinder", "cb", Y.INK(), None, loc=(x, .55 + y, .04), rot=(PI / 2, 0, 0), radius=.04, depth=.03, vertices=24)
    K.prim("cylinder", "cb", K.pbr("d_tin2", (.55, .52, .42), .25, .85), None, loc=(-1.0, .15, .11), radius=.12, depth=.22, vertices=50, bevel=.01)
    K.prim("cylinder", "cb", mat("pn0", PAINT[0], .15, coat=1.), None, loc=(-1.0, .15, .215), radius=.11, depth=.012, vertices=50)
    DR = K.prim("uv_sphere", "dr", mat("pn0", PAINT[0], .15, coat=1.), None, scale=(.016, .016, .024), segments=20, ring_count=14)
    A.key(1.3, (-.2, .3, .5))

    def anim(t, lt, u):
        F.set(t)
        N.set(t, look=(-.2, -.1), jaw=Y.chew(t), lid=.4)
        s = math.sin(lt * 5)
        bu(T, t, lt, b, -.42, .20, -.30, z=-.18, look=(.4, .6), wide=.6, brow=.7, tilt=.12, nod=-.12, arms=(.9, 2.35 + .25 * s), blink=lt - 1.)
        bpy.context.view_layer.update()
        h_ = bpy.data.objects["b_hand.1"].matrix_world.translation
        BR.location, BR.rotation_euler = h_ + Vector((0, 0, .04)), (PI - .5, .35 * s, 0)
        k = seg(u, .55, .72)
        H = bpy.data.objects["b_head"].matrix_world.translation
        DR.location = (H.x, H.y - .30, lerp(H.z + .75, H.z + .16, k * k))
        DR.scale = (.016 * (k < 1) + 1e-4, .016, .024)
        cam((lerp(-1.5, -.3, ease(u)), lerp(-1.9, -1.7, u), lerp(.65, .85, u)), (-.25, .5, lerp(.80, .85, u)), 23, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_ball(S, T):
    """An old trick: the light comes from above, and the shadow falls below. Two eggs on two stones: one of one colour, round and plain to see; one dark above, light below: under the lamp it becomes flat and is gone against the wall. Ziad moves the lamp above."""
    K.world((.10, .075, .032), .30)
    A.ground((14, 14), 2, .01, 2, mat("bl_g", (.30, .19, .075), .95))
    wl = mat("bl_w", (.30, .19, .075), .95)
    K.prim("cube", "bl", wl, None, loc=(0, 1.35, 1.5), scale=(6, .05, 2), size=2)
    for x in (-.35, .62):
        K.prim("cylinder", "bl", Y.ROCK(), None, loc=(x, .30, .42), radius=.20, depth=.86, vertices=9, bevel=.03)
    K.prim("uv_sphere", "bl", wl, None, loc=(-.35, .30, 1.13), scale=(.24, .24, .29), segments=70, ring_count=50)
    ms = bpy.data.materials.new("bl_c")
    ms.use_nodes = True
    N_, L_ = ms.node_tree.nodes, ms.node_tree.links
    bs = next(x for x in N_ if x.type == "BSDF_PRINCIPLED")
    bs.inputs["Roughness"].default_value = .95
    tc, sx, rp = N_.new("ShaderNodeTexCoord"), N_.new("ShaderNodeSeparateXYZ"), N_.new("ShaderNodeValToRGB")
    L_.new(tc.outputs["Generated"], sx.inputs[0]), L_.new(sx.outputs[2], rp.inputs[0]), L_.new(rp.outputs[0], bs.inputs["Base Color"])
    rp.color_ramp.elements[0].position, rp.color_ramp.elements[1].position = .12, .92
    rp.color_ramp.elements[0].color, rp.color_ramp.elements[1].color = (1, .82, .44, 1), (.055, .033, .013, 1)
    K.prim("uv_sphere", "bl", ms, None, loc=(.62, .30, 1.13), scale=(.24, .24, .29), segments=70, ring_count=50)
    z = Y.ziad((0, 0, 0), 0)
    LA, L2 = Y.lamp(None, 1.2, 20)
    SU = K.light("AREA", (.1, .1, 3.0), 0, (1, .84, .54), .7, (.1, .4, 1.))
    SU.visible_glossy = False
    K.light("AREA", (-1.6, -2.4, 1.6), 9, (1, .78, .46), 1., (-1., 0, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        g = math.sin(lt * 2)
        k = ease(seg(u, .10, .42))
        z.location, z.rotation_euler = (-1.05, .30, 0), (0, 0, .75)
        h_ = Vector((.38, -.38, lerp(1.10, 1.66, k) + .01 * g))
        zi(T, t, z, (h_.x, h_.y, h_.z, -.1, .8), (-.26, -.28, 1.05, .3, .3), 1, yaw=.45, pitch=lerp(.1, -.1, k), brows=.8, blink=lt - 2.2)
        LA.location = z.matrix_basis @ (h_ + Vector((0, -.03, -.03)))
        SU.data.energy = 170 * k
        cam((lerp(-.5, .45, ease(u)), lerp(-2.3, -1.9, u), lerp(1.2, 1.3, u)), (lerp(-.10, .05, u), .4, lerp(1.18, 1.16, u)), 24, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_gazelle(S, T):
    """So the shape vanishes. The gazelle does it today: in golden grass stands a gazelle; its belly is white; it holds still, and the grass closes: only two horns are left."""
    A.air("honey", 1.1)
    g_ = mat("gz_g", (.40, .24, .070), .95, bump=.7, bscale=6, col2=(.28, .17, .05), cscale=1)
    A.ground((60, 60), 20, .10, 3, g_)
    E = K.empty("gz", (.1, 2.4, 0))
    E.rotation_euler.z = -PI / 2 + .35
    tn, wh = mat("gz_t", (.42, .20, .055), .75), mat("gz_w", (.86, .74, .50), .8)
    K.tube("gz", [(0, .52, .88), (0, .20, .92), (0, -.20, .90), (0, -.42, .95)], .185, tn, E, [.75, 1.05, 1.0, .8])
    K.tube("gz", [(0, .46, .80), (0, .15, .81), (0, -.22, .79)], .150, wh, E, [.7, 1.05, .9])
    K.tube("gz", [(0, -.38, .98), (0, -.50, 1.22), (0, -.58, 1.42)], .085, tn, E, [1.3, .9, .85])
    H = K.empty("gh", (0, -.60, 1.46), E)
    K.prim("uv_sphere", "gz", tn, H, loc=(0, -.05, 0), scale=(.075, .12, .080), segments=36, ring_count=24)
    K.tube("gz", [(0, -.10, -.01), (0, -.20, -.045), (0, -.27, -.065)], .050, tn, H, [1.1, .8, .6])
    K.prim("uv_sphere", "gz", Y.INK(), H, loc=(0, -.29, -.055), scale=(.028, .022, .020), segments=18, ring_count=12)
    for q in (-1, 1):
        K.prim("uv_sphere", "gz", Y.INK(), H, loc=(q * .066, -.085, .018), scale=(.020, .030, .026), segments=20, ring_count=14)
        K.tube("gz", [(q * .03, .0, .07), (q * .07, .06, .24), (q * .10, .05, .40), (q * .08, -.02, .52)], .021, mat("gz_h", (.075, .045, .022), .5, bump=1., bscale=60), H, [1.2, 1, .7, .15])
        K.prim("uv_sphere", "gz", tn, H, loc=(q * .13, .03, .055), rot=(0, q * .9, 0), scale=(.026, .035, .085), segments=20, ring_count=14)
        for y in (-.34, .44):
            K.tube("gz", [(q * .10, y, .80), (q * .10, y + .02, .42), (q * .10, y, .0)], .050, tn, E, [1.3, .55, .5])
    q = np.random.default_rng(4)
    n = 5200
    X, Y_ = q.uniform(-4.2, 4.2, n), q.uniform(.3, 7.5, n)
    H0 = q.uniform(.75, 1.35, n)
    AN, B_ = q.uniform(0, PI, n), q.uniform(-.14, .14, n)
    V0 = np.zeros((n, 3, 3))
    GR = K.mesh("gr", np.zeros((n * 3, 3)), [(3 * i, 3 * i + 1, 3 * i + 2) for i in range(n)], mat("gz_b", (.58, .35, .085), .8, col2=(.40, .24, .06), cscale=2), None, smooth=False)
    A.key(1.2, (0, 1.6, 1.))

    def anim(t, lt, u):
        k = ease(seg(u, .40, .80))
        side = np.where(X > .1, 1, -1)
        op = np.exp(-((X - .1) / .95) ** 2) * (Y_ < 2.3)
        hh = H0 * (1 - .72 * op * (1 - k)) + .20 * op * k
        sway = .08 * np.sin(t * 1.7 + X * 1.3 + Y_)
        V0[:, 0] = np.column_stack([X - .014 * np.cos(AN), Y_ - .014 * np.sin(AN), 0 * X])
        V0[:, 1] = np.column_stack([X + .014 * np.cos(AN), Y_ + .014 * np.sin(AN), 0 * X])
        V0[:, 2] = np.column_stack([X + (B_ + sway) * hh + .3 * side * op * (1 - k), Y_ + .05, hh])
        GR.data.vertices.foreach_set("co", V0.astype(np.float32).ravel())
        GR.data.update()
        H.rotation_euler = (.05 * math.sin(lt * 2), 0, lerp(.9, .55, seg(u, .2, .3)) + .04 * math.sin(lt * 5))
        cam((lerp(-1.0, .7, ease(u)), lerp(-2.0, -1.6, u), lerp(.9, 1.15, u)), (.05, 2.2, lerp(1.0, 1.05, u)), 27, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_melt(S, T):
    """It melts into the ferns: step by step backwards; mist, spots of sun; two breaths later there is only wood."""
    h, F = Y.land("eve", 1.0, ferns=120, trees=16, seed=36, clear=.7, y=(1.4, 14))
    N = Y.Nodo((.3, 3.2, 0), -.9)
    M1 = Y.Ferns([(x, y, 0, s, "f") for x, y, s in ((-1.6, 1.8, 1.1), (-.7, 1.5, 1.0), (.3, 1.6, 1.1), (1.2, 1.7, 1.0), (2.0, 2.0, 1.2), (-.2, 2.2, 1.2))], 7)
    DU = Y.dust(900, (.3, 3., .8), (3.6, 1.8, .8), 6, (.50, .40, .20))
    for i, x in enumerate((-1.2, .2, 1.5)):
        s = K.light("SPOT", (x - .8, 2.4, 5.), 240, (1, .76, .36), .06, (x, 3., .4))
        s.data.spot_size = .28

    def anim(t, lt, u):
        k = ease(seg(u, .1, .85))
        N.E.location = (lerp(.3, .9, k), lerp(3.2, 7.2, k), 0)
        N.set(t, walk=-lt * .9, look=(-.1, .1), lid=lerp(.2, .9, k))
        F.set(t, 1, (N.E.location.x, N.E.location.y, 1.3))
        for i, (c, ph, x, y) in enumerate(M1.P):
            c.scale = (lerp(.35, 1.15, ease(seg(u, .15 + .08 * i, .5 + .08 * i))),) * 3
        M1.set(t, 1.4)
        DU(.9 + .08 * lt, lerp(.2, .75, k))
        cam((lerp(-.9, .5, ease(u)), lerp(-1.9, -1.5, u), lerp(1.0, 1.2, u)), (.3, 3, lerp(1.0, 1.10, u)), 24, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_where(S, T):
    """Where did it go? Burghi parts the ferns: nothing; he looks behind a leaf as small as a hand; behind him an amber eye opens in the green."""
    h, F = Y.land("eve", 1.1, ferns=70, trees=12, seed=37, clear=1.0, y=(2.8, 14))
    N = Y.Nodo((1.35, 2.3, 0), -.55, 1.)
    N.E.location.z = -.05
    F2 = Y.Ferns([(.7, 1.05, 0, .95, "f"), (1.9, 1.0, 0, 1.0, "f"), (1.35, 1.35, -.1, 1., "f"), (2.4, 1.9, 0, 1.2, "f"), (.35, 1.9, 0, 1.2, "f")], 9)
    b = Y.burghi()
    A.key(1.2, (-.3, .3, 1.1))

    def anim(t, lt, u):
        F.set(t), F2.set(t)
        N.set(t, look=(-.35, .05), lid=lerp(1, .15, ease(seg(u, .50, .66))), breathe=.6, eye=(-.5, 0))
        s = math.sin(lt * 5)
        bu(T, t, lt, b, -.45, .30, .20 * math.sin(lt * 2.4), look=(.8 * math.sin(lt * 2.4), -.1), wide=.8, brow=.9, tilt=.08 * s, arms=(1.8 + .2 * s, 1.8 - .2 * s), blink=lt - 1.)
        cam((lerp(-1.2, -.1, ease(u)), lerp(-2.1, -1.9, u), lerp(1.2, 1.25, u)), (lerp(-.1, .30, u), .7, lerp(1.02, 1.0, u)), 24, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_whom(S, T):
    """The question is: a beast of more than a tonne... hides from whom? Ziad lowers his voice; it gets darker; the light goes out of the ferns; birds rise."""
    h, F = Y.land("eve", .9, ferns=85, trees=14, seed=38, y=(1.2, 15))
    z = Y.ziad((0, 0, 0), 0)
    K_ = A.key(1.3, (0, .3, 1.3))
    lights = [o for o in bpy.data.objects if o.type == "LIGHT"]
    E0 = [o.data.energy for o in lights]

    def anim(t, lt, u):
        F.set(t, lerp(1, 1.8, u))
        d = lerp(1, .42, ease(seg(u, .35, .9)))
        for o, e in zip(lights, E0):
            o.data.energy = e * d
        g = math.sin(lt * 1.8)
        z.location, z.rotation_euler = (0, .25, 0), (0, 0, .10)
        k = ease(seg(u, .5, .7))
        zi(T, t, z, (lerp(.34, .26, k), lerp(-.42, -.26, k), lerp(1.24 + .03 * g, 1.05, k), -.5, .3), (-.28, lerp(-.28, -.40, k), lerp(1.06, 1.20, k), .3, .3), 1, yaw=lerp(.1, -.55, seg(u, .72, .82)), pitch=.02, brows=lerp(.6, 1, k), blink=lt - 2.6)
        cam((lerp(-.65, .30, ease(u)), lerp(-2.1, -1.35, u), lerp(1.2, 1.38, u)), (.02, .25, lerp(1.22, 1.34, u)), 26, roll=lerp(-.04, .06, u))
        return {}
    return anim


def s_far(S, T):
    """A heavy step, far away. Wide: the dark row of trees against the last red; one treetop shakes; then the next, nearer; a shadow with a back like a hill passes between the trunks."""
    A.air("eve", 1.0)
    A.ground((80, 70), 20, .15, 4, mat("fr_g", (.030, .055, .022), .95, bump=.8, bscale=4))
    H = Y.Hunter((-5, 17, 0), PI / 2, 1.05)
    WD = A.Wood([(x + .3 * math.sin(x * 5), 13.5 + 2.4 * math.sin(x * 2.3)) for x in np.arange(-12, 12.5, 1.15)], seed=9, kind="green", h=(5, 8), slim=.75)
    q = random.Random(3)
    F = Y.Ferns([(q.uniform(-5, 5), q.uniform(1.2, 7), 0, q.uniform(.6, 1.1), "f") for _ in range(46)], 3)

    def anim(t, lt, u):
        x = lerp(-7.5, -1.2, u)
        H.E.location.x = x
        H.set(t, walk=x, look=(.2, 0), jaw=.10)
        F.set(t, 1.6)
        p = (lt % 1.1)
        j = .03 * math.exp(-5 * p) * math.sin(p * 45)
        cam((lerp(-1.6, -.6, ease(u)), lerp(-2.0, -1.2, u), lerp(.9, 1.1, u) + j), (lerp(-2.6, -1.4, u), 12, 3.0 + j), 24, roll=lerp(.04, -.03, u))
        return {}
    return anim


def s_answer(S, T):
    """Nice question. I do not want the answer. Burghi puts the colander over his face and rolls slowly backwards out of the picture."""
    h, F = Y.land("eve", .95, ferns=75, seed=39)
    b = Y.burghi(True, True)
    CO = bpy.data.objects["kcol"]
    A.key(1.2, (0, .3, 1.1))

    def anim(t, lt, u):
        F.set(t, 1.4)
        k = ease(seg(u, .30, .48))
        r = ease(seg(u, .58, 1.))
        s = math.sin(lt * 16) * .01
        bu(T, t, lt, b, lerp(.0, -1.25, r), lerp(.15, .9, r), .10 + s, look=(lerp(.7, 0, k), .1), wide=1, brow=1, tilt=s * 2, arms=(lerp(1.0, 2.3, k), lerp(1.0, 2.3, k)), blink=lt - .9)
        CO.delta_location = (0, -.06 * k, .52 * k)
        cam((lerp(.6, -.2, ease(u)), lerp(-1.9, -2.2, u), lerp(1.2, 1.05, u)), (lerp(0, -.3, u), .25, lerp(1.08, 1.02, u)), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim
