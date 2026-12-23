"""FILM 11, scene 2: the office of the census on a stump. The same name, the same face, the same signature 47,000 times: the greatest forgery in the history of forests.

Lines: 0 B the same name, the same face, the same signature! | 1 Z perhaps they are brothers | 2 B 47,000 brothers?! their poor mother! | 3 Z put two leaves under the lens | 4 B this... and this... there is no difference at all! | 5 Z scientists checked the fingerprint of heredity. And it was one |
6 B then this is forgery! the greatest forgery in the history of the forests! | 7 Z or a secret. And I love secrets | 8 B and I love stamps! Rejected! Rejected!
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
FULL = ("s_stamp",)
SOURCES = [(5, 5, "DeWoody et al. 2008")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_wall)), dict(t0=w(1) - .3, f=live(s_brothers)), dict(t0=w(2) - .3, f=live(s_socks)), dict(t0=w(3) - .3, f=live(s_put)), dict(t0=w(4) - .3, f=live(s_lens)),
            dict(t0=w(5) - .3, f=live(s_print)), dict(t0=w(6) - .3, f=live(s_forgery)), dict(t0=w(7) - .3, f=live(s_secret)), dict(t0=w(8) - .3, f=live(s_stamp))]


def squiggle(par, s=1., loc=(0, 0, 0)):
    return K.tube("sq", [(s * (-.075 + .15 * i / 30), 0, s * (.018 * math.sin(i * .95) + .012 * math.sin(i * .4))) for i in range(31)], .0032 * s, G.INK(), par, [.6 + .6 * abs(math.sin(i * .7)) for i in range(31)]).__setattr__("location", loc)


def s_wall(S, T):
    """The same name, the same face, the same signature! A wall of portraits between the trunks: the same yellow leaf with the same offended eyes in every frame, the same curl of ink below; Burghi races past with a pointer; as he passes, all eyes follow him."""
    G.light("dusk", 1)
    G.ground("dusk")
    G.rows(5, (-4.6, -3.0, 3.0, 4.6), y=1.5)
    EY = []
    for j in range(4):
        for i in range(9):
            x, z = -2.32 + .58 * i, .58 + .60 * j
            E = K.empty("fr", (x, 1.15 + .02 * math.sin(i * 7 + j), z))
            E.rotation_euler.y = .05 * math.sin(i * 5 + j * 3)
            K.prim("cube", "fr", G.WOOD() if (i + j) % 2 else G.GOLD(), E, loc=(0, .02, 0), scale=(.245, .018, .275), size=2, bevel=.012)
            K.prim("cube", "fr", K.pbr("frc", (.10, .36, .30), .9), E, loc=(0, .008, .03), scale=(.21, .012, .19), size=2)
            K.prim("cube", "fr", G.PAPER(), E, loc=(0, .008, -.21), scale=(.21, .012, .042), size=2)
            L, e = G.leaf(E, .125, (0, -.022, .055), face=True, veins=False)
            K.tube("fr", [(-.03, -.045, -.01), (0, -.047, -.002), (.03, -.045, -.01)], .005, G.INK(), E)
            squiggle(E, 1.7, (0, -.008, -.208))
            EY.append((e, x, z))
    b = G.burghi()
    PO = K.empty("po", (0, 0, 0))
    K.tube("po", [(0, 0, 0), (0, 0, .75)], .012, G.WOOD(), PO, [1.3, .7])
    d = T.we(0) - T.w(0) + .4

    def anim(t, lt, u):
        s = T.amp(t, "B")
        x = lerp(-1.9, 1.7, ease(seg(lt, .1, d * .92)))
        place(b, x, -.05, .04 * abs(math.sin(lt * 10)), .35)
        C.act(t, s, look=(.4, .35), wide=.6, brow=-.9, yaw=.25, arms=(2.3 + .25 * math.sin(lt * 8), 1.2), blink=lt - 1.2)
        G.hold(b, PO, 1, (0, 0, .02), (.35, .35 + .3 * math.sin(lt * 8), 0))
        for e, a, z in EY:
            G.Z5.look(e, max(-1, min(1, (x - a) * .9)), max(-1, min(1, (1.25 - z) * .7)), .125 * .30 / .30 * .038, lt - .9 - .1 * a, .1)
        cam((lerp(-1.6, 1.0, ease(u)), lerp(-1.9, -3.4, ease(u)), lerp(1.75, 1.35, u)), (lerp(-1.2, .3, ease(u)), 1.0, lerp(1.45, 1.38, u)), 21, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_brothers(S, T):
    """Perhaps they are brothers. Ziad behind the stump, a leaf in each hand like two playing cards, compares; lamp light from below, towers of paper left and right."""
    G.office("dusk", 7, sign=True)
    z = G.ziad((-.10, 1.25, 0), 0)
    LV = [G.leaf(None, .085, (0, 0, 0)) for _ in range(2)]

    def anim(t, lt, u):
        k = ease(seg(lt, .0, .4))
        c = .04 * math.sin(lt * 4)
        A, B_ = (.30, -.34, 1.42 + c, .2, .3), (-.30, -.34, 1.42 - c, .2, .3)
        hands(z, HANG, (A, B_), k)
        K.face(z, brows=.6, jaw=T.amp(t, "Z"), yaw=.28 * math.sin(lt * 3.2), pitch=.04, blink=lt - .9)
        S3.wear(z)
        bpy.context.view_layer.update()
        for E, h, q in zip(LV, (A, B_), (1, -1)):
            E.location = z.matrix_world @ Vector((h[0] - .02 * q, h[1] - .08, h[2] + .17))
            E.rotation_euler = (0, .12 * q, .2 * math.sin(lt * 5 + q))
        cam((lerp(1.0, -.4, ease(u)), lerp(-2.0, -1.55, u), lerp(1.25, 1.5, u)), (0, 1.1, lerp(1.38, 1.44, u)), 23, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_socks(S, T):
    """47,000 brothers?! Their poor mother! A washing line runs zigzag from trunk to trunk up to the horizon, on it thousands of small striped socks; Burghi with a basket on his head, a peg in his mouth."""
    G.light("gold", 1)
    G.ground()
    q = random.Random(8)
    L = [((-2.1 if i % 2 else 2.1) * (1 + .10 * (i % 3)), 1.2 + 1.35 * i, 0, q.uniform(5.6, 6.8)) for i in range(15)]
    G.aspens(L + [(x, y + .6, 0, 6) for x, y, *_ in [(-l[0] * 1.05, l[1], 0, 0) for l in L]], True, 5, .9)
    G.wood(77, 110, 17, 4, 34, (5, 8), lambda a, b: abs(a) < 2.8, .7)
    cs = [K.pbr("sk%d" % i, c, .9, bump=.6, bscale=60) for i, c in enumerate(((.90, .42, .03), (.03, .36, .30), (.92, .84, .62), (.70, .12, .03)))]
    ko = G.INK()
    SK = []
    a0 = (-2.1, .55, 2.15)
    pts = [a0] + [(x, y - .2, 2.05 + .10 * (i % 2)) for i, (x, y, *_r) in enumerate(L)]
    for i in range(len(pts) - 1):
        a, b_ = Vector(pts[i]), Vector(pts[i + 1])
        sag = lambda g: a.lerp(b_, g) + Vector((0, 0, -.22 * 4 * g * (1 - g)))
        K.tube("ln", [sag(g) for g in np.linspace(0, 1, 14)], .009, K.pbr("rop", (.70, .52, .28), .9), None)
        n = 13
        for k in range(n):
            p = sag((k + .8) / (n + .6))
            E = K.empty("so", p)
            E.rotation_euler.z = math.atan2(b_.y - a.y, b_.x - a.x) + (0 if b_.x > a.x else PI)
            c = q.randrange(4)
            K.tube("so", [(0, 0, 0), (0, 0, -.14), (.015, 0, -.20), (.09, 0, -.225)], .042, cs[c], E, [1.05, 1, 1.12, .85])
            for g in (.04, .09):
                K.prim("torus", "so", cs[(c + 1) % 4], E, loc=(0, 0, -g), major_radius=.042, minor_radius=.0075, major_segments=20, minor_segments=8)
            K.prim("cube", "so", G.WOOD(), E, loc=(0, 0, .012), scale=(.008, .012, .028), size=2)
            SK.append((E, q.random() * 6))
    b = G.burghi()
    BK = K.empty("bk", (0, 0, 0))
    for k in range(6):
        K.prim("torus", "bk", K.pbr("bsk", (.56, .32, .10), .8, bump=1.2, bscale=16), BK, loc=(0, 0, .045 * k), major_radius=.23 + .014 * k, minor_radius=.026, major_segments=40)
    for k in range(9):
        a = k * .7
        K.tube("bk", [(.12 * math.cos(a), .12 * math.sin(a), .16), (.17 * math.cos(a), .17 * math.sin(a), .30), (.26 * math.cos(a + .4), .26 * math.sin(a + .4), .27)], .045, cs[k % 4], BK)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        for E, p in SK:
            E.rotation_euler.x = .28 * math.sin(lt * 3.4 + p) * math.sin(lt * .9 + p)
        place(b, .15 + .05 * math.sin(lt * 5), .35, 0, .12 * math.sin(lt * 3))
        C.act(t, s, look=(.3 * math.sin(lt * 2.5), .4), wide=.9, brow=.6, nod=-.10, tilt=.08 * math.sin(lt * 4), arms=(2.5 + .15 * math.sin(lt * 8), 2.5 - .15 * math.sin(lt * 8)), blink=lt - 1.1)
        bpy.context.view_layer.update()
        BK.matrix_world = bpy.data.objects["b_head"].matrix_world @ G.Matrix.Translation((0, 0, .47))
        cam((lerp(-.6, .9, ease(u)), lerp(-1.7, -3.2, ease(u)), lerp(1.35, 2.15, ease(u))), (lerp(.1, .05, u), 2.4, lerp(1.55, 1.50, u)), lerp(21, 20, u), roll=lerp(.07, -.05, u))
        return {}
    return anim


def magnifier(s=1.):
    """A brass lens on a stand. The middle of the glass is the origin, it faces up."""
    E = K.empty("mg", (0, 0, 0))
    E.scale = (s,) * 3
    K.prim("torus", "mg", G.GOLD(), E, major_radius=.30, minor_radius=.026, major_segments=70)
    K.prim("torus", "mg", G.GOLD(), E, loc=(0, 0, .03), major_radius=.285, minor_radius=.012, major_segments=70)
    K.tube("mg", [(.30, .06, 0), (.46, .14, .02), (.52, .20, -.10), (.52, .22, -.34)], .018, G.GOLD(), E)
    K.prim("cylinder", "mg", G.GOLD(), E, loc=(.52, .22, -.335), radius=.11, depth=.025, vertices=50, bevel=.008)
    gl = K.pbr("mgl", (.85, .97, .92), .03, coat=1., alpha=.10)
    K.prim("uv_sphere", "mg", gl, E, scale=(.285, .285, .035), segments=60, ring_count=24)
    return E


def s_put(S, T):
    """Put two leaves under the lens. From above over the year rings of the desk: the lens like a pond of brass; Ziad's hand lays the first leaf, the second slides in beside it."""
    G.office("dusk", 9, sign=False)
    M = magnifier(.86)
    M.location = (-.06, .52, .99)
    z = G.ziad((-.02, 1.38, 0), 0)
    LV = [G.leaf(None, .12) for _ in range(2)]

    def anim(t, lt, u):
        k = ease(seg(lt, .1, .7))
        k2 = ease(seg(lt, .75, 1.35))
        hands(z, HANG, ((lerp(.42, .20, k), lerp(-.30, -.52, k), lerp(1.25, 1.02, k), .2, .2), (lerp(-.42, -.24, k2), lerp(-.30, -.52, k2), lerp(1.25, 1.02, k2), .2, .2)), 1)
        K.face(z, brows=.3, jaw=T.amp(t, "Z"), yaw=-.05, pitch=.28, blink=lt - 1.2)
        S3.wear(z)
        for E, q, kk in zip(LV, (1, -1), (k, k2)):
            E.location = (-.06 + lerp(.42, .125, kk) * q, lerp(.95, .55, kk), lerp(1.15, .80, kk))
            E.rotation_euler = (-PI / 2 * kk - .3 * (1 - kk), 0, .15 * q)
        cam((lerp(.70, -.30, ease(u)), lerp(-1.05, -.65, u), lerp(1.70, 1.95, u)), (-.02, lerp(.85, .75, u), lerp(1.20, 1.08, u)), 22, roll=lerp(.12, -.06, u))
        return {}
    return anim


def s_lens(S, T):
    """This... and this... From under the glass: two leaves as big as rooms, every vein the same; above them behind the lens a giant eye swings from the one to the other, then two."""
    K.world((.03, .05, .045), 1)
    G.H_.gradient((0, 9, -8), (30, 20), [(0, (.30, .12, .03)), (.45, (.44, .20, .05)), (1, (.03, .13, .12))], .55)
    K.light("AREA", (-1.6, -2.8, 2.6), 120, (1, .84, .55), 1.6, (0, 0, .9)).visible_glossy = False
    K.light("AREA", (1.8, 2.6, 2.2), 90, (.35, .95, .75), 1.4, (0, .5, 1.2)).visible_glossy = False
    LV = [G.leaf(None, .56, (x, .0, .74)) for x in (-.70, .70)]
    n = 90
    K.prim("torus", "rm", G.GOLD(), None, loc=(0, -.62, 1.08), rot=(PI / 2, 0, 0), major_radius=1.33, minor_radius=.09, major_segments=n)
    K.prim("torus", "rm", G.GOLD(), None, loc=(0, -.70, 1.08), rot=(PI / 2, 0, 0), major_radius=1.24, minor_radius=.03, major_segments=n)
    b = G.burghi()
    b.scale = (3.0,) * 3
    RG = [K.prim("torus", "rg", K.pbr("rgr", (.95, .30, .04), .5, emit=(1, .3, .03), es=.8), None, loc=(0, -.16, 0), rot=(PI / 2, 0, 0), major_radius=.115, minor_radius=.010, major_segments=40) for _ in range(2)]
    SPOT = ((0, .42), (.26, .10), (-.24, -.12), (.10, -.36))
    d = T.we(4) - T.w(4) + .3

    def anim(t, lt, u):
        s = T.amp(t, "B")
        c = lerp(-1, 1, ease(seg(lt, .75, 1.05))) if lt < 1.55 else math.sin(lt * 5) * (1 - seg(u, .8, .9))
        place(b, .55 * c, 2.0, -1.75, 0)
        C.act(t, s, look=(.5 * c, -.35), wide=1., brow=.2, yaw=.12 * c, nod=.10, tilt=.06 * c, arms=(.6, .6), blink=lt - 1.35)
        k = min(3, int(max(0, lt - .5) / max(.4, d * .2)))
        for R, x in zip(RG, (-.70, .70)):
            R.location = (x + SPOT[k][0], -.14, .74 + SPOT[k][1])
            R.scale = (1 + .10 * math.sin(lt * 14),) * 3
        for E, q in zip(LV, (0, 1)):
            E.rotation_euler = (0, .03 * math.sin(lt * 2 + q), .06 * math.sin(lt * 1.7 + q))
        cam((lerp(-.65, .45, ease(u)), lerp(-2.7, -3.35, u), lerp(.95, 1.15, u)), (lerp(-.15, .08, u), .3, lerp(1.08, 1.12, u)), 24, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_print(S, T):
    """Scientists checked the fingerprint of heredity. And it was one. Out of two trunks rise two ladders of light beads, amber and green; they turn, glide together, and every rung fits: one ladder."""
    G.light("night", -1)
    G.ground("night")
    G.rows(17, (-3.6, -2.7, -1.75, 1.75, 2.7, 3.6), y=1.2, back=90, col="night")
    z = G.ziad((-.02, 1.2, 0), 0)
    n = 34
    A = [W.Dots(n * 2, c, 1.7, "hx%d" % i) for i, c in enumerate(((1, .52, .06), (.08, .85, .42)))]
    R = [W.Dots(n * 5, c, .9, "hr%d" % i) for i, c in enumerate(((1, .74, .34), (.40, .95, .60)))]
    LT = [K.light("POINT", (x, .1, 1.4), 26, c, .5) for x, c in ((-1.2, (1, .6, .2)), (1.2, (.3, 1, .6)))]
    d = T.we(5) - T.w(5) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, d * .42, d * .74))
        up = ease(seg(lt, .0, .8))
        fl = math.exp(-3 * max(0, lt - d * .74)) * (lt > d * .74)
        for i, q in enumerate((-1, 1)):
            x0 = q * 1.16 * (1 - k)
            a0 = lt * 1.6 + (0 if i == 0 else lerp(1.9, 0, k))
            P, Q = [], []
            for j in range(n):
                g = j / (n - 1)
                h = .12 + 2.55 * g * up
                a = a0 + g * 7.5
                r = .27
                c, s_ = r * math.cos(a), r * math.sin(a)
                P += [(x0 + c, -.12 + s_, h), (x0 - c, -.12 - s_, h)]
                Q += [(x0 + c * w, -.12 + s_ * w, h) for w in (-.62, -.31, 0, .31, .62)]
            A[i].set(P, .036 + .012 * fl)
            R[i].set(Q, .013 + .006 * fl)
            LT[i].location.x = x0
        hands(z, HANG, ((lerp(.72, .30, k), -.20, 1.12, .7, .4), (lerp(-.72, -.30, k), -.20, 1.12, .7, .4)), ease(seg(lt, .2, .7)))
        K.face(z, brows=.6, jaw=T.amp(t, "Z"), yaw=.35 * math.sin(lt * 1.4) * (1 - k), pitch=-.02, blink=lt - 1.4)
        S3.wear(z)
        cam((lerp(-1.1, .7, ease(u)), lerp(-3.6, -2.7, u), lerp(1.0, 1.55, u)), (0, .3, lerp(1.32, 1.38, u)), 22, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_forgery(S, T):
    """Then this is forgery! He stands on the desk in a storm of forms, both claws in the air; red thread runs from trunk to trunk to every leaf that is pinned there; the camera climbs around him."""
    P = G.office("dusk", 13, sign=False)
    q = random.Random(5)
    th = K.pbr("thr", (.80, .05, .01), .6, emit=(.9, .05, .01), es=.35)
    pts = [(p[0] + q.uniform(-.05, .05), p[1] - .24, h) for p in P for h in (.9 + .3 * q.random(), 1.75 + .4 * q.random(), 2.5 + .3 * q.random())]
    for a in pts:
        G.leaf(None, .11, a, veins=False)
        K.prim("ico_sphere", "pn", K.pbr("prt", G.RED, .55), None, loc=(a[0], a[1] - .035, a[2] + .05), radius=.018, subdivisions=2)
    for _ in range(34):
        a, b_ = q.sample(pts, 2)
        K.tube("th", [(a[0], a[1] - .04, a[2] + .05), (b_[0], b_[1] - .04, b_[2] + .05)], .005, th, None)
    b = G.burghi()
    PP = [(G.sheet(.21, .29, lines=4), q.uniform(.5, 1.9), q.uniform(0, 6.3), q.random(), q.uniform(1.5, 4)) for _ in range(34)]
    d = T.we(6) - T.w(6) + .4

    def anim(t, lt, u):
        s = T.amp(t, "B")
        jump = math.sin(PI * seg(lt, .0, .35))
        place(b, -.05, lerp(.0, .5, ease(seg(lt, 0, .35))), lerp(.2, .79, ease(seg(lt, 0, .3))) + .25 * jump, .35 * math.sin(lt * 2.2))
        C.act(t, s, look=(.4 * math.sin(lt * 3), .1), wide=1., brow=-1., yaw=.3 * math.sin(lt * 2.6), nod=-.08, arms=(2.6 + .25 * math.sin(lt * 7), 2.6 - .25 * math.sin(lt * 9)), blink=lt - 1.6, shake=.25)
        for E, r, a, h, w in PP:
            g = max(0, lt - .15 - .5 * h)
            an = a + g * w * .7
            E.location = (r * math.cos(an) * min(1, .4 + g), .55 + r * math.sin(an) * .8 * min(1, .4 + g), .7 + 2.3 * ((h + g * .22) % 1))
            E.rotation_euler = (g * w, g * w * .6 + a, an)
            E.scale = (1 if g > 0 else .001,) * 3
        a = lerp(-.75, .55, ease(u))
        cam((3.0 * math.sin(a), .55 - 3.2 * math.cos(a), lerp(.75, 2.6, ease(u))), (0, .7, lerp(1.75, 1.70, u)), 21, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_secret(S, T):
    """Or a secret. And I love secrets. Close: Ziad pulls the lamp down to his face, looks past it straight at us, one corner of the mouth up; forms still fall behind him."""
    G.office("dusk", 15, sign=False)
    z = G.ziad((.30, .02, 0), 0)
    LP = G.lampdesk(None, (.95, -.34, 1.10), .95, 22)
    q = random.Random(2)
    PP = [(G.sheet(.21, .29, lines=4), q.uniform(-1.6, 2), q.uniform(.8, 1.7), q.random(), q.uniform(1, 3)) for _ in range(16)]

    def anim(t, lt, u):
        for E, x, y, h, w in PP:
            E.location = (x + .25 * math.sin(lt * w + h * 9), y, 2.9 - ((h + lt * .16) % 1) * 2.9)
            E.rotation_euler = (lt * w * .6, .5 * math.sin(lt * w), h * 6)
        k = ease(seg(lt, .75, 1.15))
        hands(z, HANG, ((lerp(.46, .40, k), -.26, lerp(1.10, 1.32, k), .3, .4), (lerp(-.34, -.10, k), lerp(-.24, -.30, k), lerp(1.04, 1.30, k), .1, .3)), ease(seg(lt, .05, .4)))
        K.face(z, brows=lerp(.2, .8, k), lids=.12, jaw=T.amp(t, "Z"), yaw=lerp(-.25, .05, k), pitch=.03, blink=lt - .85)
        S3.wear(z)
        LP.rotation_euler = (0, -.10 * k, .1 * math.sin(lt * 1.5))
        cam((lerp(-.75, .25, ease(u)), lerp(-1.75, -1.35, u), lerp(1.42, 1.55, u)), (lerp(.30, .36, u), 0, lerp(1.46, 1.50, u)), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_stamp(S, T):
    """And I love stamps! He swings the stamp of the state, as tall as himself, over a form as big as a carpet: bang: rejected! Bang: rejected! Paper dust; the third time it is the leaf on his own visor."""
    G.office("dusk", 19, sign=False, desk_at=(0, 2.9, 0))
    K.prim("cube", "cp", G.PAPER(), None, loc=(0, -.10, .012), scale=(1.6, .95, .010), size=2)
    for i in range(5):
        K.prim("cube", "cp", G.INK(), None, loc=(-.75, .62 - .32 * i, .024), scale=(.55, .012, .002), size=2)
        K.prim("cube", "cp", K.pbr("frb", (.10, .30, .26), .8), None, loc=(1.35, .62 - .32 * i, .024), scale=(.085, .085, .002), size=2)
    PR = []
    for x, y, a in ((.42, -.52, .10), (-.62, -.40, -.14)):
        E = K.empty("pr", (x, y, .028))
        E.rotation_euler = (-PI / 2, 0, 0)
        F = K.empty("pf", (0, 0, 0), E)
        F.rotation_euler.y = a
        tag_plane("np", os.path.join(G.IMG, "s11_no.png"), .43, .20, F)
        PR.append((E, x, y, a))
    ST = K.empty("big", (0, 0, 0))
    V.lathe("bs", [(0, .10), (.34, .10), (.34, .22), (.12, .34), (.09, .66), (.19, .84), (.17, 1.0), (0, 1.05)], G.WOOD(), ST, n=60)
    K.prim("torus", "bs", G.GOLD(), ST, loc=(0, 0, .22), major_radius=.30, minor_radius=.03, major_segments=60)
    K.prim("cube", "bs", K.pbr("prt", G.RED, .55), ST, loc=(0, 0, .05), scale=(.44, .21, .05), size=2, bevel=.02)
    b = G.burghi()
    q = random.Random(4)
    DU = W.Dots(70, (.94, .86, .66), .15, "dst")
    DD = [(q.uniform(0, 6.3), q.uniform(.5, 1.5), q.uniform(.4, 1.6), q.uniform(.008, .022)) for _ in range(70)]
    ws = T.words(8) if hasattr(T, "words") else None
    t0 = T.w(8)
    L = T.we(8) - t0
    hit = (t0 + .56 * L, t0 + .84 * L)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        a = 0 if t < hit[0] + .16 else 1
        h = hit[a]
        x, y = PR[a][1], PR[a][2]
        v = t - h
        z = 1.05 * ease(seg(-v, 0, .30)) if v < 0 else .35 * ease(seg(v, .10, .30)) * (a == 0) + .55 * ease(seg(v, .18, .5)) * (a == 1)
        if a == 0 and v < -.5:
            z = 1.0 + .05 * math.sin(lt * 7)
        if a == 0:
            sx = x
        else:
            sx = lerp(PR[0][1], x, ease(seg(t, hit[0] + .16, h - .18)))
            z = max(z, .5 * math.sin(PI * seg(t, hit[0] + .16, h - .05)))
        ST.location, ST.rotation_euler = (sx, y, .03 + z), (.10 * z, .22 * z * math.sin(lt * 5), PR[a][3])
        place(b, sx, y + .62, .15 + z * .75, 0)
        C.act(t, s, look=(0, -.5 * (v > -.25) + .1), wide=.7, brow=-.9 if v > -.3 else .8, nod=.10 * (v > -.2), arms=(1.25, 1.25), blink=lt - .7)
        for (E, *_r), hh in zip(PR, hit):
            E.scale = (1, 1, 1) if t >= hh else (.001,) * 3
        w = max(0, v) if v > 0 else 9
        DU.set([(x + .5 * math.cos(g) + math.cos(g) * r * min(w, 1.) ** .6, y + .25 * math.sin(g) + math.sin(g) * r * min(w, 1.) ** .6, .05 + h_ * .5 * math.sin(PI * min(1, w / .8))) for g, r, h_, _ in DD], [e * (w < .8) + .0001 for *_, e in DD])
        sh = .035 * math.exp(-9 * w) * math.sin(w * 70) if w < 1 else 0
        cam((lerp(1.0, -.7, ease(u)), lerp(-2.7, -2.9, u), lerp(1.5, 2.0, u) + sh), (lerp(.1, -.05, u), .05, lerp(.98, .78, u) + sh), 22, roll=lerp(.09, -.05, u) + sh)
        return {}
    return anim
