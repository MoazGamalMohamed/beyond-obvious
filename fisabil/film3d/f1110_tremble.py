"""FILM 11, scene 10: spring. Why does he tremble? A whole wood of small green hands, a flat stalk, and a form that has to be corrected.

Lines: 0 B Ziad, he is trembling! Is he afraid? | 1 Z this is the neck of the leaf. It is not round. It is flat | 2 B like a ribbon! | 3 Z so the smallest breeze makes it dance | 4 B so he is not afraid. He is dancing! | 5 Z and that is why they called him: the trembling giant |
6 B a giant who dances... and I wrote: afraid! | 7 Z then correct it | 8 B I will correct it in three copies!
"""
import math
import os
import random

try:
    import bpy
    import cast as C
    import grove as G
    import kit as K
    import nerves as W
    import numpy as np
    import sea5 as Z5
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    from sea4 import tag_plane
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(1, 3, "USDA Forest Service")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_fear)), dict(t0=w(1) - .3, f=live(s_neck)), dict(t0=w(2) - .3, f=live(s_ribbon)), dict(t0=w(3) - .3, f=live(s_breeze)), dict(t0=w(4) - .3, f=live(s_waltz)),
            dict(t0=w(5) - .3, f=live(s_giant)), dict(t0=w(6) - .3, f=live(s_wrote)), dict(t0=w(7) - .3, f=live(s_correct)), dict(t0=w(8) - .3, f=live(s_copies))]


def spring(seed=1, xs=(-3.4, -2.2, -1.05, .15, 1.3, 2.5, 3.6), y=1.0, sunx=1, far=150):
    G.light("spring", sunx)
    G.ground("spring")
    P = G.rows(seed, xs, y, far)
    q = random.Random(seed)
    for i in range(16):
        a, b = q.uniform(-3.4, 3.4), q.uniform(.2, 2.6)
        K.prim("ico_sphere", "fw", K.pbr("fl%d" % (i % 2), ((.98, .72, .06), (.96, .44, .03))[i % 2], .6, emit=(1, .5, .02), es=.2), None, loc=(a, b, .09), scale=(.035, .035, .025), subdivisions=3)
        K.tube("fw", [(a, b, 0), (a, b, .08)], .006, K.pbr("shs", (.42, .50, .10), .6, sss=.2), None)
    return P


def s_fear(S, T):
    """He is trembling! Is he afraid? All green leaves shiver in a wind that you cannot feel; Burghi has laid a blanket round the trunk, holds a hot cup to it and strokes the bark; the two eyes in the bark look at him, puzzled."""
    spring(3, (-3.4, -2.3, 2.3, 3.4), 1.5)
    G.aspens([(.55, .62, 0, 10.5)], False, 3, 1.4)
    BL = K.tube("bl", [(.55 + .37 * math.cos(a), .62 + .37 * math.sin(a), .88 + .05 * math.sin(3 * a)) for a in np.linspace(0, 2 * PI, 60)], .10, K.pbr("bla", (.86, .30, .05), .95, bump=1.2, bscale=40, col2=(.94, .62, .14), cscale=3), None)
    BL.scale = (1, 1, 1)
    K.tube("bl", [(.55 + .385 * math.cos(a), .62 + .385 * math.sin(a), 1.03 + .03 * math.sin(4 * a)) for a in np.linspace(0, 2 * PI, 60)], .075, K.pbr("bl2", (.06, .36, .28), .95, bump=1.2, bscale=40), None)
    ey = Z5.eyes(K.empty("te", (.55, .29, 1.78)), .085, .095, 0, 0)
    F = G.bough(4, (-3, 3), (-.5, .5), (2.12, 2.6), 9, 30)
    b = G.burghi()
    CU = K.empty("cu", (0, 0, 0))
    V.lathe("cu", [(0, 0), (.05, 0), (.065, .10), (.058, .10), (.045, .012), (0, .012)], K.pbr("prt", G.RED, .4), CU, n=36)
    K.prim("torus", "cu", K.pbr("prt", G.RED, .4), CU, loc=(-.075, 0, .05), rot=(PI / 2, 0, 0), major_radius=.03, minor_radius=.009)
    ST = [K.prim("ico_sphere", "stm", K.pbr("brt", (1, .98, .94), 1., alpha=.22), None, subdivisions=3) for _ in range(6)]
    G.tint()

    def anim(t, lt, u):
        s = T.amp(t, "B")
        F.set(t, .9)
        place(b, -.42, -.05, 0, .55)
        C.act(t, s, look=(.35, .5), wide=.8, brow=-.7, tilt=.15 * math.sin(lt * 2), nod=-.12, arms=(1.9, 1.5 + .2 * math.sin(lt * 5)), blink=lt - 1.7)
        G.hold(b, CU, 1, (.02, -.03, .02), (0, .08 * math.sin(lt * 9), 0))
        for i, o in enumerate(ST):
            g = (lt * .7 + i / 6) % 1
            o.location = CU.location + Vector((.05 * math.sin(i * 2 + lt * 2), 0, .10 + .30 * g))
            o.scale = (.015 + .045 * g,) * 3
        Z5.look(ey, -.55 + .1 * math.sin(lt * 3), -.55, .085, lt - 1.2, .25)
        cam((lerp(1.5, -.4, ease(u)), lerp(-3.0, -2.6, u), lerp(1.2, 1.55, u)), (.02, .1, lerp(1.62, 1.52, u)), 22, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_neck(S, T):
    """This is the neck of the leaf. Not round, but flat. One leaf as large as a shield stands before the wood; Ziad runs two fingers down its stalk, turns it: from the front broad like a ruler, from the side thin as paper; beside it a round stalk for comparison."""
    spring(9, (-3.4, -2.3, 2.3, 3.4), 1.9, -1)
    L = K.empty("big", (.30, .10, 1.52))
    G.leaf(L, .42, (0, 0, .30), (.30, .55, .06))
    m = K.pbr("nkk", (.62, .74, .18), .5, sss=.3, emit=(.4, .6, .05), es=.12, bump=.3, bscale=20)
    bpy.context.view_layer.update()
    K.prim("cube", "nk", m, L, loc=(0, -.04, -.55), scale=(.072, .009, .52), size=2, bevel=.008)
    for x in (-.035, 0, .035):
        K.tube("nk", [(x, -.052, -1.05), (x, -.052, -.05)], .0045, K.pbr("nk2", (.34, .50, .08), .6), L)
    R = K.empty("rd", (1.12, .15, 1.52))
    G.leaf(R, .26, (0, 0, .20), (.62, .40, .06))
    K.tube("rd", [(0, -.02, -1.05), (0, -.02, -.06)], .040, K.pbr("rdk", (.50, .30, .08), .6, bump=.3, bscale=20), R)
    F = G.bough(6, (-3, 3), (.7, 1.5), (2.3, 2.8), 8, 26)
    z = G.ziad((-.55, .0, 0), .35)
    d = T.we(1) - T.w(1) + .3
    G.tint()

    def anim(t, lt, u):
        F.set(t, .8)
        k = seg(lt, d * .40, d * .95)
        L.rotation_euler.z = 2.0 * PI * ease(k) + .10 * math.sin(lt * 15) * (1 - k)
        R.rotation_euler.z = 2.0 * PI * ease(k)
        zz = lerp(1.38, 1.02, ease(seg(lt, .2, d * .45)))
        hands(z, HANG, ((.62, -.18, zz, .5, .3), (-.34, -.12, 1.0, .1, .6)), ease(seg(lt, 0, .35)))
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=lerp(.40, -.05, ease(seg(lt, d * .6, d * .75))), blink=lt - 1.3)
        S3.wear(z)
        cam((lerp(-.9, .9, ease(u)), lerp(-3.0, -2.6, u), lerp(1.75, 1.35, u)), (.16, 0, lerp(1.42, 1.34, u)), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_ribbon(S, T):
    """Like a ribbon! Burghi as a gymnast: an endless orange ribbon on a stick writes spirals round him."""
    spring(15, (-3.3, -2.2, 2.2, 3.3), 1.7)
    b = G.burghi()
    n = 120
    o = K.mesh("rb", np.zeros((2 * n, 3)), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], K.pbr("rbb", (.96, .40, .03), .45, sss=.2, emit=(1, .3, .01), es=.25), None)
    SK = K.empty("sk", (0, 0, 0))
    K.tube("sk", [(0, 0, 0), (0, 0, .30)], .012, G.WOOD(), SK)
    G.tint()

    def anim(t, lt, u):
        s = T.amp(t, "B")
        place(b, .0, -.05, .06 * abs(math.sin(lt * 8)), 1.1 * math.sin(lt * 3.2))
        C.act(t, s, look=(.5 * math.sin(lt * 6), .4), wide=.7, brow=.9, tilt=.25 * math.sin(lt * 6), arms=(2.6 + .3 * math.sin(lt * 9), 2.0), blink=lt - 1.)
        G.hold(b, SK, 1, (0, -.02, 0), (.5 * math.sin(lt * 9), .5 * math.cos(lt * 9), 0))
        bpy.context.view_layer.update()
        p = SK.matrix_world @ Vector((0, 0, .30))
        g = np.linspace(0, 1, n)
        A = lt * 5.5 - g * 13
        r = .75 * np.minimum(1, g * 4) * (1 - .25 * g)
        X = p.x * (1 - np.minimum(1, g * 3)) + r * np.cos(A)
        Y = p.y * (1 - np.minimum(1, g * 3)) + r * np.sin(A) * .8 - .05
        Z = p.z * (1 - g) + .30 * g + .05 * np.sin(A * 2)
        v = np.zeros((2 * n, 3))
        v[::2], v[1::2] = np.stack([X, Y, Z - .045], 1), np.stack([X, Y, Z + .045], 1)
        o.data.vertices.foreach_set("co", v.astype(np.float32).ravel())
        o.data.update()
        cam((lerp(-1.0, .9, ease(u)), lerp(-3.4, -3.0, u), lerp(1.1, 1.6, u)), (0, 0, lerp(1.15, 1.10, u)), 21, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_breeze(S, T):
    """The smallest breeze makes it dance. On a twig sits a ladybird with a cold: a tiny sneeze, and a wave of trembling runs from leaf to leaf through the whole picture up to Ziad's hair."""
    spring(21, (-3.4, -2.4, 2.4, 3.4), 2.2, -1)
    q = random.Random(2)
    tw = K.pbr("twg", (.42, .36, .27), .9)
    P = []
    for i in range(7):
        z0 = 1.92 - .16 * i + q.uniform(-.03, .03)
        a, b_ = Vector((-1.7, -.10 + .10 * (i % 3), z0 + .05)), Vector((1.7, .05 + .12 * (i % 2), z0 + q.uniform(-.05, .12)))
        if i in (0, 1, 5, 6):
            K.tube("tw", [a, a.lerp(b_, .5) + Vector((0, 0, .06)), b_], .014, tw, None, [1.3, 1., .5])
            P += [a.lerp(b_, g) + Vector((0, q.uniform(-.06, .06), .02)) for g in np.linspace(.03, .97, 26)]
    F = G.Flutter(P, .062, 3)
    TW = K.tube("tw", [(-1.7, -.55, 1.22), (-.6, -.55, 1.30), (.0, -.55, 1.26)], .020, tw, None, [1.3, 1, .4])
    B = K.empty("lb", (-.52, -.56, 1.335))
    K.prim("ico_sphere", "lb", K.pbr("prt", G.RED, .25), B, scale=(.095, .075, .070), loc=(0, 0, .045), subdivisions=5)
    for x, y, zz in ((-.03, -.066, .06), (.03, -.064, .07), (-.055, -.045, .085), (.01, -.05, .10), (.055, -.05, .045)):
        K.prim("ico_sphere", "lb", G.BLACK(), B, loc=(x, y, zz), scale=(.013, .010, .013), subdivisions=3)
    HD = K.empty("lh", (.095, -.005, .05), B)
    K.prim("ico_sphere", "lb", G.BLACK(), HD, scale=(.050, .046, .048), subdivisions=4)
    ey = Z5.eyes(HD, .019, .021, -.040, .012)
    NS = K.prim("ico_sphere", "lb", K.pbr("nos", (.95, .36, .06), .4), HD, loc=(.030, -.045, -.012), radius=.013, subdivisions=3)
    z = G.ziad((.62, .85, 0), -.35)
    PF = W.Dots(40, (.96, .96, .84), .6, "snz")
    d = T.we(3) - T.w(3) + .3
    ts = d * .42
    G.tint()

    def anim(t, lt, u):
        k = ease(seg(lt, .1, ts))
        go = max(0, lt - ts)
        X = np.array([p[0] for p in P])
        amp = np.clip((go * 3.2 - (X + .45)) * 2.5, 0, 1) * (X > -.6) * (1.25 * math.exp(-go * .15)) + np.clip((go * 2.6 - (-.45 - X)) * 2.5, 0, 1) * (X <= -.6) + .04
        F.set(t, amp)
        HD.rotation_euler = (0, lerp(0, -.5, k) if lt < ts else lerp(.7, 0, ease(seg(go, .05, .5))), 0)
        B.scale = (1, 1, 1 + .15 * k * (lt < ts))
        Z5.look(ey, .3, .1, .019, 0 if ts - .25 < lt < ts + .35 else 9, .3)
        ps = [(-.36 + 1.5 * (go * (.7 + .5 * math.sin(i * 7) ** 2)) ** .6, -.58 + .10 * math.sin(i * 3) * go * 2, 1.38 + .16 * math.sin(i * 5) * min(1, go * 3)) for i in range(40)]
        PF.set(ps, .007 * (lt >= ts) * math.exp(-go * 2.2) + .00001)
        hands(z, HANG, UP, .0)
        w = seg(go, .5, .8)
        K.face(z, brows=lerp(.1, .9, w), jaw=T.amp(t, "Z"), yaw=-.25 * w, pitch=.05, blink=lt - ts - .55)
        S3.wear(z)
        cam((lerp(-.75, .25, ease(u)), lerp(-1.75, -2.25, u), lerp(1.42, 1.5, u)), (lerp(-.36, .05, ease(u)), -.3, lerp(1.41, 1.46, u)), lerp(24, 23, u), roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_waltz(S, T):
    """So he is not afraid. He is dancing! Burghi waltzes with a leaf as tall as himself that has a face and is blissful; all round them the falling catkins and leaves turn in the same step."""
    spring(27, (-3.4, -2.4, -1.4, 1.4, 2.4, 3.4), 1.8)
    b = G.burghi()
    L = K.empty("dl", (0, 0, 0))
    _, ey = G.leaf(L, .40, (0, 0, .86), (.34, .60, .07), face=True)
    K.tube("sm", [(-.10, -.055, .80), (-.05, -.062, .765), (0, -.064, .755), (.05, -.062, .765), (.10, -.055, .80)], .011, G.INK(), L)
    F = G.bough(8, (-3, 3), (.6, 1.4), (2.2, 2.8), 8, 24)
    mv = G.falling(26, 5, ((-3, 3), (-.8, 3), (0, 3)))
    G.tint()

    def anim(t, lt, u):
        mv(t)
        s = T.amp(t, "B")
        F.set(t, 1)
        a = lt * 2.6 + .3
        c = Vector((.30 * math.sin(lt * 1.3), .05 + .15 * math.cos(lt * 1.3), 0))
        dx, dy = math.cos(a) * .40, math.sin(a) * .34
        st = .05 * abs(math.sin(lt * 5.2))
        place(b, c.x - dx, c.y - dy, st, .55 * math.cos(a))
        C.act(t, s, look=(.6 * math.cos(a), .15), wide=.4, brow=.9, tilt=.16 * math.sin(lt * 2.6), arms=(2.0, 2.0), blink=lt - 1.2)
        L.location = (c.x + dx, c.y + dy, st + .10)
        L.rotation_euler = (0, .16 * math.sin(lt * 2.6 + 1), -.55 * math.cos(a) + .10 * math.sin(lt * 15))
        Z5.look(ey, -.5 * math.cos(a), 0, .12, lt - 1.0, -.1)
        cam((lerp(-1.1, 1.0, ease(u)), lerp(-3.3, -2.9, u), lerp(1.7, 1.2, u)), (0, 0, lerp(1.12, 1.16, u)), 21, roll=lerp(-.09, .08, u))
        return {}
    return anim


def s_giant(S, T):
    """That is why they called him the trembling giant. Behind Ziad the whole hill of crowns lifts itself: two eyes as large as houses open in the leaves, look down over him; the giant shakes with bliss and leaves rain."""
    G.light("spring", -1)
    G.ground("spring")
    q = random.Random(5)
    E = K.empty("gi", (0, 9, 0))
    P = []
    for i in range(1500):
        a, h = q.uniform(-PI, 0), q.random()
        R = 4.2 * (1 - (2 * h - 1) ** 2 * .62) ** .5
        P.append((R * 1.15 * math.cos(a), R * .55 * math.sin(a), 2.4 + 6.2 * h))
    core = K.prim("ico_sphere", "gc", K.pbr("gcr", (.10, .24, .04), .9, bump=1., bscale=3), E, loc=(0, .1, 5.5), scale=(4.5, 1.9, 3.5), subdivisions=5)
    F = G.Flutter(P, .24, 3)
    F.o.parent = E
    G.aspens([(x, 9 + .5 * math.sin(x * 9), 0, 6.2) for x in np.linspace(-3.6, 3.6, 10)], False, 4, 1.2)
    ey = Z5.eyes(E, .78, 1.15, -2.75, 6.1)
    MO = K.prim("ico_sphere", "gm", K.pbr("gmo", (.10, .05, .02), .8), E, loc=(0, -2.45, 4.5), scale=(1.1, .25, .28), subdivisions=5)
    G.wood(60, 70, 24, 13, 40, (5, 8), None, .8)
    z = G.ziad((-.42, -.1, 0), .1)
    mv = G.falling(40, 6, ((-3, 3), (-1, 6), (0, 4)))
    d = T.we(5) - T.w(5) + .3
    G.tint()

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, d * .25, d * .62))
        F.set(t, .5 + .9 * k)
        E.location.z = lerp(-1.0, 0, k) + .05 * k * math.sin(lt * 30)
        E.rotation_euler = (.0, .03 * math.sin(lt * 5) * k, 0)
        Z5.look(ey, -.1, lerp(.0, -.6, k), .78, 0 if lt < d * .33 else (lt - d * .75), .1)
        MO.scale = (1.1, .25, .05 + .30 * k)
        hands(z, HANG, ((.42, -.20, lerp(1.05, 1.42, k), .6, .5), (-.42, -.20, lerp(1.0, 1.42, k), .6, .5)), ease(seg(lt, .1, .5)))
        K.face(z, brows=lerp(.3, .8, k), jaw=T.amp(t, "Z"), yaw=.1 * math.sin(lt), pitch=-.03, blink=lt - .9)
        S3.wear(z)
        cam((lerp(-.7, .5, ease(u)), lerp(-2.6, -3.2, u), lerp(1.45, .75, u)), (lerp(-.3, 0, u), .5, lerp(1.45, 1.75, u)), lerp(23, 18, ease(u)), roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_wrote(S, T):
    """A giant who dances... and I wrote: afraid! He looks into his form, turns it to us: a fat red stamp; he hides behind it, only the eyes above the edge."""
    spring(33, (-3.3, -2.2, -1.1, 1.2, 2.3, 3.4), 1.4)
    b = G.burghi()
    SH = K.empty("shh", (0, 0, 0))
    G.sheet(.46, .62, SH, lines=6)
    tag_plane("npa", os.path.join(G.IMG, "s11_afraid.png"), .38, .177, SH).location = (0, -.012, -.02)
    F = G.bough(9, (-3, 3), (.5, 1.2), (2.1, 2.6), 8, 24)
    d = T.we(6) - T.w(6) + .3
    G.tint()

    def anim(t, lt, u):
        s = T.amp(t, "B")
        F.set(t, .9)
        k = ease(seg(lt, d * .45, d * .62))
        h = ease(seg(lt, d * .74, d * .88))
        place(b, 0, -.05, 0, lerp(-.35, 0, k))
        C.act(t, s, look=(lerp(-.3, .1 * math.sin(lt * 9), k), lerp(-.5, .2, h)), wide=lerp(.3, 1., k), brow=lerp(.5, -.9, k), nod=lerp(.12, 0, k), arms=(1.75, 1.75), blink=lt - 1.0, shake=.5 * h)
        SH.location = (0, -.50, lerp(1.02, 1.12, h) - .06 * (1 - k))
        SH.rotation_euler = (lerp(-.5, 0, k), .03 * math.sin(lt * 18) * h, PI * (1 - k))
        cam((lerp(.9, -.35, ease(u)), lerp(-2.8, -2.4, u), lerp(1.65, 1.25, u)), (0, -.1, lerp(1.22, 1.22, u)), 23, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_correct(S, T):
    """Then correct it. Ziad, dry, offers a pencil as long as an arm."""
    spring(39, (-3.4, -2.3, -1.3, 1.5, 2.6, 3.6), 1.5, -1)
    z = G.ziad((.0, .1, 0), .0)
    PN = K.empty("pn", (0, 0, 0))
    K.prim("cylinder", "pn", K.pbr("pny", (.94, .56, .04), .45), PN, radius=.032, depth=.62, vertices=6)
    K.prim("cone", "pn", K.pbr("pnw", (.86, .62, .36), .8), PN, loc=(0, 0, .37), radius1=.032, radius2=.008, depth=.12, vertices=24)
    K.prim("cone", "pn", G.INK(), PN, loc=(0, 0, .435), radius1=.0085, radius2=.001, depth=.03, vertices=16)
    K.prim("cylinder", "pn", K.pbr("prt", G.RED, .4), PN, loc=(0, 0, -.34), radius=.034, depth=.07, vertices=24)
    F = G.bough(10, (-3, 3), (.5, 1.2), (2.1, 2.6), 8, 24)
    G.tint()

    def anim(t, lt, u):
        F.set(t, .9)
        k = ease(seg(lt, .0, .45))
        p = (lerp(.30, .16, k), lerp(-.20, -.62, k), lerp(1.0, 1.28, k))
        hands(z, HANG, ((p[0], p[1], p[2], .4, .2), (-.34, -.12, 1.0, .1, .6)), 1)
        PN.location = (p[0] - .02, p[1] - .05, p[2] + .03)
        PN.rotation_euler = (.25, lerp(.2, -.9, k), 0)
        K.face(z, brows=lerp(0, .5, k), lids=.12, jaw=T.amp(t, "Z"), yaw=.12, pitch=.04, blink=lt - .8)
        S3.wear(z)
        cam((lerp(-.7, .3, ease(u)), lerp(-2.4, -2.0, u), lerp(1.3, 1.45, u)), (.0, -.1, lerp(1.38, 1.42, u)), 25, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_copies(S, T):
    """I will correct it in three copies! Three sheets hang on a cord between two trunks like washing; at every word the giant stamp falls: green; he dances along beneath."""
    spring(45, (-3.4, -2.4, 2.4, 3.4), 1.8)
    G.aspens([(-1.62, .45, 0, 7), (1.62, .45, 0, 7)], False, 6, 1.4)
    K.tube("co", [(-1.45, .42, 1.92), (0, .36, 1.80), (1.45, .42, 1.92)], .012, G.WOOD(), None)
    b = G.burghi()
    Q = []
    for i, x in enumerate((-.92, 0, .92)):
        E = K.empty("sq", (x, .34, 1.83 + (.04 if i != 1 else -.02)))
        G.sheet(.52, .64, E, (0, 0, -.33), lines=5)
        for s in (-1, 1):
            K.prim("cube", "pg", G.WOOD(), E, loc=(s * .18, -.012, .0), scale=(.012, .014, .045), size=2, bevel=.004)
        p = tag_plane("npd%d" % i, os.path.join(G.IMG, "s11_dance.png"), .43, .20, E)
        p.location = (0, -.016, -.34)
        Q.append((E, p))
    ST = K.empty("st", (0, 0, 0))
    V.lathe("st", [(0, 0), (.15, 0), (.15, .06), (.05, .10), (.04, .24), (.075, .30), (.05, .37), (0, .38)], G.WOOD(), ST, n=40)
    F = G.bough(12, (-3, 3), (.8, 1.5), (2.3, 2.8), 8, 24)
    d = T.we(8) - T.w(8)
    HT = [.3 + d * f for f in (.30, .60, .92)]
    mv = G.falling(24, 8, ((-3, 3), (-.8, 3), (0, 3)))
    G.tint()

    def anim(t, lt, u):
        mv(t)
        s = T.amp(t, "B")
        F.set(t, 1)
        n = sum(lt >= h for h in HT)
        i = min(n, 2)
        c = min((abs(lt - h) for h in HT))
        for k, (E, p) in enumerate(Q):
            p.scale = (1, 1, 1) if lt >= HT[k] else (.0001,) * 3
            E.rotation_euler.x = .5 * math.exp(-max(0, lt - HT[k]) * 5) * math.sin(max(0, lt - HT[k]) * 14) * (lt >= HT[k]) + .04 * math.sin(lt * 3 + k)
        g = ease(seg(c, 0, .16))
        pr = (0 if n == 0 else HT[n - 1])
        nx = [-.92, 0, .92]
        x = lerp(nx[max(0, n - 1)], nx[i], ease(seg(lt, pr + .08, max(pr + .1, HT[i] - .08)))) if n < 3 else .92
        place(b, x - .10, -.38, .05 * abs(math.sin(lt * 9)), .4 * math.sin(lt * 4))
        C.act(t, s, look=(.2, .6), wide=.6, brow=.9, tilt=.12 * math.sin(lt * 9), nod=-.12, arms=(2.5 - .2 * g, 2.2 + .3 * math.sin(lt * 9)), blink=lt - .9)
        ST.location = (x + .02, lerp(.20, -.18, g), lerp(1.50, 1.62, g))
        ST.rotation_euler = (PI / 2, 0, 0)
        cam((lerp(-1.0, .7, ease(u)), lerp(-3.3, -3.7, u), lerp(1.2, 1.5, u)), (lerp(-.4, .25, u), 0, lerp(1.35, 1.38, u)), 21, roll=lerp(-.07, .05, u))
        return {}
    return anim
