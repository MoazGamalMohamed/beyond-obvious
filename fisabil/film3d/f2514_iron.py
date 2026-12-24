"""FILM 25, scene 14: is our Sun going to get lost? No: it is small. And what we owe the loud ones: air and iron."""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import lost as O
    import island as N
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
SOURCES = [(1, 1, "NASA"), (3, 3, "NASA"), (6, 6, "OpenStax")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_worry)), dict(t0=w(1) - .3, f=live(s_pages)), dict(t0=w(2) - .3, f=live(s_hug)), dict(t0=w(3) - .3, f=live(s_grow)), dict(t0=g(3, .50), f=live(s_rock)), dict(t0=w(4) - .3, f=live(s_vanish)),
            dict(t0=w(5) - .3, f=live(s_half)), dict(t0=w(6) - .3, f=live(s_sow)), dict(t0=g(6, .50), f=live(s_rain)), dict(t0=w(7) - .3, f=live(s_belly)), dict(t0=w(8) - .3, f=live(s_blood)), dict(t0=w(9) - .3, f=live(s_found))]


def s_worry(S, T):
    """A heart like an alarm clock. Morning light through a round window; Burghi stands on two cases at it, both claws on the glass; outside the Sun comes up over the clouds; and our Sun?"""
    A.air("office", .7, (0, 0, 1))
    K.world((.10, .085, .045), 1.)
    n = 80
    v = []
    for i in range(n):
        a = 2 * PI * i / n
        k = 1 / max(abs(math.cos(a)) / 4.2, abs(math.sin(a)) / 3.0)
        v += [(1.0 * math.cos(a), 1.2, 1.5 + 1.0 * math.sin(a)), (k * math.cos(a), 1.2, 1.5 + k * math.sin(a))]
    K.mesh("wl", v, [(2 * i, 2 * i + 1, 2 * ((i + 1) % n) + 1, 2 * ((i + 1) % n)) for i in range(n)], O.WOOD(1), None, smooth=False)
    K.prim("torus", "wf", O.BRASS(), None, loc=(0, 1.19, 1.5), rot=(PI / 2, 0, 0), major_radius=1.0, minor_radius=.06, major_segments=100)
    for a in (0, PI / 2):
        K.prim("cylinder", "wf", O.BRASS(), None, loc=(0, 1.2, 1.5), rot=(0, a, 0), radius=.018, depth=2.0, vertices=16)
    SR = O.Star((.35, 9, .6), 1.15, es=.75)
    q = random.Random(4)
    cl = [K.pbr("o_cl%d" % i, c, .95, emit=c, es=.12, bump=.6, bscale=6) for i, c in enumerate(((.80, .56, .26), (.66, .44, .20), (.86, .70, .42)))]
    for i in range(110):
        K.prim("ico_sphere", "cl", cl[i % 3], None, loc=(q.uniform(-7, 7), q.uniform(5, 14), -1.4 + q.uniform(-.3, .3)), subdivisions=4, radius=q.uniform(.5, 1.1))
    CS = [O.case(1.5), O.case(1.35, (.05, .22, .12))]
    CS[0].location, CS[1].location, CS[1].rotation_euler.z = (-.30, .62, 0), (-.28, .62, .43), .15
    b = O.burghi()
    K.light("SUN", (.6, 9, 3), 2.2, (1, .72, .38), .03, (0, 0, 1))
    K.light("AREA", (-1.6, -1.8, 2.2), 26, (.7, 1, .74), .9, (0, .6, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        SR.E.location.z = lerp(-.6, 2.0, u)
        SR.set(t, (-.2, -.2), .1, .15, lt - 1.4, 1, 1, brow=.6)
        k = ease(seg(u, .42, .56))
        j = .03 * abs(math.sin(8.4 * lt))
        bu(T, t, lt, b, -.28, .66, lerp(PI - .25, .55, k), z=.84 + j, look=(lerp(.1, -.5, k), -.1), wide=1, brow=-.9, tilt=.05 * math.sin(8.4 * lt), arms=(lerp(2.3, 1.3, k), lerp(2.3, 1.7, k)), blink=9)
        b.scale = (.72,) * 3
        cam((lerp(1.0, .30, u), lerp(-1.65, -1.35, u), lerp(1.25, 1.50, u)), (lerp(.05, -.05, u), .9, lerp(1.45, 1.55, u)), 20, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_pages(S, T):
    """No. It is small, and has billions of years before it. The little Sun with reading glasses sits on the desk before a calendar as thick as a tower; pages fly off the top and the tower does not get lower."""
    O.back(3.0, seed=182, w=12, h=7)
    O.counter((0, .7, 0), 2.4, bell=False)
    SR = O.Star((-.52, .55, 1.09), .24, es=.55, flames=16)
    for s in (-1, 1):
        K.prim("torus", "sg", O.BRASS(), SR.E, loc=(s * .33, -1.02, .13), rot=(PI / 2, 0, 0), major_radius=.27, minor_radius=.03, major_segments=50)
    K.tube("sg", [(-.07, -1.03, .16), (0, -1.06, .20), (.07, -1.03, .16)], .025, O.BRASS(), SR.E)
    q = random.Random(3)
    for i in range(130):
        K.prim("cube", "pg", (O.IVOR(), mat("o_pg7", (.70, .58, .34), .8))[i % 2], None, loc=(.42 + .006 * q.uniform(-1, 1), .62 + .006 * q.uniform(-1, 1), .853 + .017 * i), rot=(0, 0, .05 * q.uniform(-1, 1)), scale=(.27, .20, .0078), size=2)
    m, n = 9, 14
    PG = [K.mesh("fp", [(0, 0, 0)] * (2 * m), [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(m - 1)], O.IVOR(), None) for _ in range(n)]
    r = np.random.default_rng(2).random((n, 4))
    z = O.ziad()

    def anim(t, lt, u):
        SR.set(t, (.7, .55), .3, .1, lt - .9, 1, 1, brow=.5, tilt=-.10)
        for o, p in zip(PG, r):
            f = (p[0] + .55 * lt) % 1
            c = Vector((.42 - 2.4 * f * (.3 + p[1]), .62 - 1.2 * f * p[2], 3.05 + .35 * f - 2.6 * f * f))
            V_ = []
            for j in range(m):
                a = (j / (m - 1) - .5) * .5
                V_ += [tuple(c + Vector((a, s * .19, .10 * math.sin(4 * a + 9 * f + 6 * p[3]) + .25 * a * math.sin(7 * f)))) for s in (-1, 1)]
            A.put(o, np.array(V_))
        z.location, z.rotation_euler = (1.18, .75, 0), (0, 0, -.50)
        zi(T, t, z, None, (-.38, -.30, 1.30, -.2, .5), ease(seg(lt, .1, .5)), yaw=-.10, pitch=-.08, brows=.3, blink=lt - .8)
        cam((lerp(-.65, .15, u), lerp(-1.75, -1.85, u), lerp(1.05, 1.35, u)), (.12, .7, lerp(1.25, 1.72, ease(u))), 19, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_hug(S, T):
    """Did you hear, Sun? You are small! That is the nicest news! He hugs it so that its flames bend, and they spin round once together."""
    O.back(3.0, seed=183, w=12, h=6)
    b = O.burghi()
    SR = O.Star((0, 0, 0), .27, es=.55, flames=18)

    def anim(t, lt, u):
        sq = .5 + .5 * math.sin(5 * lt)
        k = ease(seg(u, .55, .95))
        rz = .10 - 2 * PI * k
        x, y = 0, .55
        bu(T, t, lt, b, x, y, rz, z=.04 * abs(math.sin(7 * lt)), look=(.2, -.3), wide=.1, brow=1, tilt=.16 * math.sin(3.5 * lt), arms=(1.75, 1.75), blink=.09 if u > .5 else lt - .7)
        d = Vector((math.sin(rz), -math.cos(rz), 0))
        SR.E.location = Vector((x, y, .84 + .04 * abs(math.sin(7 * lt)))) + d * .46
        SR.E.scale = (.27 * (1 + .06 * sq), .27, .27 * (1 - .10 * sq))
        SR.set(t, (0, .5), .6, .2 + .2 * sq, 9, 1, 1, brow=1.0, yaw=rz, tilt=.12 * math.sin(3.5 * lt))
        cam((lerp(.45, -.20, u), lerp(-1.75, -1.45, u), 1.08), (0, .4, 1.02), 21, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_grow(S, T):
    """It will get big and red. In space: the Sun takes a deep breath, for ages; gold, orange, deep red, so wide that it does not fit into the picture; a small burnt planet passes before it."""
    O.space()
    st = O.stars(900, 184)
    SR = O.Star((0, 5.0, 0), .5, es=.75)
    MP = K.prim("ico_sphere", "mp", mat("o_mr", (.20, .12, .07), .9, bump=1.4, bscale=6), None, subdivisions=5, radius=.09)
    r = [n for n in SR.m.node_tree.nodes if n.type == "VALTORGB"][0].color_ramp
    c0, c1 = [tuple(e.color) for e in r.elements][:2]
    fe = SR.fm.node_tree.nodes["Principled BSDF"].inputs["Emission Color"]
    l = K.light("POINT", (0, 2.4, 1.5), 30, (1, .6, .3), .3)

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .08, .95))
        SR.E.scale = (lerp(.5, 2.35, k),) * 3
        r.elements[0].color = tuple(lerp(a, b, k) for a, b in zip(c0, (.90, .16, .003, 1)))
        r.elements[1].color = tuple(lerp(a, b, k) for a, b in zip(c1, (.50, .035, .001, 1)))
        fe.default_value = tuple(lerp(a, b, k) for a, b in zip((1, .31, .003, 1), (.60, .05, .001, 1)))
        SR.set(t, (0, 0), .2 + .4 * k, .15 + .5 * k * abs(math.sin(2 * lt)), lt - 1.2, 1, 1 - .6 * k, brow=lerp(.4, -.3, k))
        a = lerp(-2.6, -.6, u)
        MP.location = (2.9 * math.cos(a), 5.0 + 2.9 * math.sin(a), .35 * math.sin(a) - .45)
        cam((lerp(-.6, .25, u), lerp(-1.4, -1.0, u), lerp(.3, 0, u)), (0, 5, 0), 20, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_rock(S, T):
    """Then it cools down quietly; but after a long, long time. A tiny pale ember with a wool blanket and reading glasses in a rocking chair by the round window, stars outside; it rocks, and nods off."""
    A.air("office", .55, (0, 0, 1))
    O.parquet()
    K.prim("cube", "wl", O.WOOD(1), None, loc=(0, 2.2, 1.6), scale=(4, .05, 2.2), size=2)
    K.prim("cylinder", "wn", O.DARK(), None, loc=(-.75, 2.13, 1.75), rot=(PI / 2, 0, 0), radius=.55, depth=.02, vertices=80)
    K.prim("torus", "wf", O.BRASS(), None, loc=(-.75, 2.12, 1.75), rot=(PI / 2, 0, 0), major_radius=.56, minor_radius=.045, major_segments=90)
    q = np.random.default_rng(3)
    a, r = q.uniform(0, 6.28, 50), .50 * q.random(50) ** .5
    D_ = W.Dots(50, (1, .72, .34), 3., "o_s1")
    D_.set(np.column_stack([-.75 + r * np.cos(a), np.full(50, 2.11), 1.75 + r * np.sin(a)]), .004 + .010 * q.random(50) ** 3)
    RC = K.empty("rck", (.10, 1.0, 0))
    for s in (-1, 1):
        K.tube("rc", [(s * .30, -.55, .16), (s * .30, -.25, .04), (s * .30, .10, .015), (s * .30, .40, .07), (s * .30, .62, .19)], .025, O.WOOD(1), RC)
        for y, z in ((-.22, .04), (.26, .04)):
            K.tube("rc", [(s * .30, y, z), (s * .28, y, .42)], .020, O.WOOD(1), RC)
        K.tube("rc", [(s * .28, .26, .42), (s * .27, .38, .85), (s * .25, .48, 1.22)], .022, O.WOOD(1), RC)
        K.tube("rc", [(s * .30, -.24, .42), (s * .32, -.24, .66), (s * .32, .05, .68), (s * .29, .34, .68)], .020, O.WOOD(1), RC)
    K.prim("cube", "rc", mat("o_se9", (.030, .16, .085), .9, sss=.05), RC, loc=(0, 0, .45), scale=(.28, .26, .045), size=2, bevel=.03)
    for i in range(5):
        x = -.18 + .09 * i
        K.tube("rc", [(x, .28, .45), (x, .40, .85), (x * .95, .47, 1.18)], .012, O.WOOD(0), RC)
    K.tube("rc", [(-.27, .47, 1.20), (0, .50, 1.28), (.27, .47, 1.20)], .032, O.WOOD(1), RC)
    SR = O.Star((0, -.02, .72), .20, es=.50, flames=12, par=RC)
    r_ = [n for n in SR.m.node_tree.nodes if n.type == "VALTORGB"][0].color_ramp
    r_.elements[0].color, r_.elements[1].color = (1, .70, .30, 1), (.80, .42, .12, 1)
    for s in (-1, 1):
        K.prim("torus", "sg", O.BRASS(), SR.E, loc=(s * .33, -1.02, .13), rot=(PI / 2, 0, 0), major_radius=.27, minor_radius=.03, major_segments=50)
    n, m = 22, 14
    v = []
    for i in range(n):
        for j in range(m):
            x, f = -.27 + .54 * i / (n - 1), j / (m - 1)
            y = lerp(-.06, -.36, min(1, f * 1.6))
            v.append((x, y, lerp(.70, .52, min(1, f * 2)) - .30 * max(0, f - .5) * 2 + .010 * math.sin(20 * x)))
    K.mesh("blk", v, [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)], mat("o_bk9", (.60, .28, .04), .95, bump=1., bscale=60, sss=.08), RC).modifiers.new("s", "SOLIDIFY").thickness = .02
    O.lamp((.85, 1.1, 2.0), 1.0, 40)
    K.light("AREA", (-1.4, -1.2, 1.8), 26, (.8, 1, .72), .8, (0, 1, .7)).visible_glossy = False

    def anim(t, lt, u):
        RC.rotation_euler.x = .10 * math.sin(2.1 * lt)
        SR.set(t, (0, -.3), 0, .04, lerp(.5, .07, seg(u, .1, .5)), .9 + .1 * math.sin(2 * t), .25, brow=.5, nod=.10 * ease(seg(u, .3, .8)), tilt=.12 * ease(seg(u, .3, .8)))
        cam((lerp(-.75, -.20, u), lerp(-1.15, -.75, u), lerp(1.15, .95, u)), (.02, 1.0, lerp(.85, .78, u)), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_vanish(S, T):
    """But think: if all the great stars had gone in silence, we should not be here. Ziad at a table in the office; one thing after the other is not there any more: the lamp, the cup, the chair, the wall, the floor... he stands in the black alone and gets thin himself."""
    O.space(.8)
    st = O.stars(700, 186)
    G = []

    def grp(fn):
        a = set(bpy.data.objects)
        fn()
        G.append([o for o in bpy.data.objects if o not in a])
    grp(lambda: O.lamp((-.55, .7, 1.95), 1.0, 30))
    grp(lambda: [setattr(O.things(7, 1, ((-.5, -.49), (.2, .21)), 0, .01)[0], "scale", (0, 0, 0)), O.ring((-.45, .25, .845))])
    grp(lambda: setattr(O.case(1.2), "location", (1.0, .75, 0)))
    grp(lambda: O.counter((-.45, .35, 0), 1.2, bell=False))
    for y in (3, 2, 1, 0):
        def wall(y=y):
            for i in range(-6, 6):
                for j in range(3):
                    D9 = O.Drawer((.60 * i + .3, 1.9, .30 + 1.5 * y / 1 * .33 * 3 + .50 * j), .56, .46, .10, m=(i + j) % 3)
        grp(wall)
    grp(lambda: [K.prim("cube", "pq", O.WOOD(i % 3), None, loc=(-2.4 + .4 * i, 1.0, -.03), scale=(.195, 1.6, .03), size=2, bevel=.004) for i in range(13)])
    z = O.ziad((.35, .55, 0), -.05)
    K.light("AREA", (-1.6, -1.6, 2.6), 130, (1, .82, .54), 1.0, (0, .6, 1.1)).visible_glossy = False
    K.light("AREA", (1.8, 2.2, 2.6), 110, (.62, 1, .72), .8, (.3, .5, 1.2)).visible_glossy = False
    N_ = len(G)

    def anim(t, lt, u):
        st(t)
        for i, L_ in enumerate(G):
            t0 = .14 + .66 * i / N_
            for o in L_:
                if o.type in ("MESH", "LIGHT"):
                    o.hide_render = u > t0
        z.location, z.rotation_euler = (.35, .55, 0), (0, 0, .10 * math.sin(1.4 * lt))
        zi(T, t, z, (.34, -.30, 1.12, -.6, .3), (-.34, -.30, 1.12, -.6, .3), ease(seg(u, .3, .5)), yaw=.35 * math.sin(1.8 * lt), pitch=.05, brows=.4, lids=.3 * seg(u, .4, .8), blink=lt - .8)
        cam((lerp(-.60, .55, u), lerp(-1.75, -1.55, u), lerp(1.15, 1.35, u)), (lerp(.0, .32, u), .6, lerp(1.05, 1.18, u)), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_half(S, T):
    """And what has that got to do with us? Burghi in the black: only his face, his claws and the pencil are there, everything of iron is missing; he pats where his belly was."""
    O.space()
    st = O.stars(800, 187)
    b = O.burghi()
    keep = [bpy.data.objects["b_head"]] + [bpy.data.objects[n] for n in ("hand.1", "hand.-1") if n in bpy.data.objects]
    ok = set()
    for k in keep:
        ok |= set(O.under(k))
    BL = [o for o in O.under(b) if o not in ok and o.type != "EMPTY"]
    O.key(1., (0, .45, 1.1))

    def anim(t, lt, u):
        st(t)
        for i, o in enumerate(BL):
            o.hide_render = True
        bu(T, t, lt, b, 0, .45, .10 * math.sin(2 * lt), z=.02 + .03 * math.sin(2 * lt), look=(.0, lerp(.1, -.9, ease(seg(u, .4, .6)))), wide=.9, brow=lerp(.5, -.8, seg(u, .4, .6)), tilt=.08 * math.sin(3 * lt), nod=.18 * ease(seg(u, .4, .6)), arms=(1.3 + .25 * math.sin(10 * lt) * (u > .5), 1.3 - .25 * math.sin(10 * lt) * (u > .5)), blink=lt - .7)
        cam((lerp(.40, -.15, u), lerp(-1.50, -1.25, u), lerp(1.15, 1.10, u)), (0, .45, 1.12), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_sow(S, T):
    """When old stars exploded... An old star with a farmer's straw hat walks over the black field of the sky and throws gold seed with both flames; where it lands, sparks glimmer; at the end it bursts into seed itself."""
    K.world((.0020, .0026, .0018), 1.)
    st = O.stars(800, 188, up=True)
    K.terrain("fld", mat("o_fd", (.060, .042, .018), .95, bump=1.2, bscale=8), (18, 16), 200, lambda x, y: .07 * math.sin(7 * x + .3 * y) - .10)
    SR = O.Star((0, 3.2, 1.05), .72, es=.62)
    H = K.empty("sth", (0, .04, .90), SR.E)
    H.rotation_euler = (-.06, .10, 0)
    st_ = mat("o_str", (.72, .46, .12), .9, bump=1.2, bscale=50)
    V.lathe("sh", [(.86, .02), (.88, .035), (.50, .05), (.44, .08), (.40, .34), (.26, .42), (0, .43)], st_, H, n=70, wave=.03, k=7)
    V.lathe("sh", [(.455, .07), (.47, .075), (.44, .17), (.43, .17)], O.EMER(), H, n=70)
    n = 1600
    q = np.random.default_rng(4)
    p = q.random((n, 5))
    D1, D2 = W.Dots(n // 2, (1, .46, .06), 1.8, "o_g1"), W.Dots(n // 2, (1, .66, .24), 2.0, "o_g2")
    d = q.normal(size=(n, 3))
    d /= np.linalg.norm(d, axis=1)[:, None]
    l = K.light("POINT", (0, 2.0, 1.2), 60, (1, .58, .18), .4)
    K.light("AREA", (-2.4, -1.2, 3.4), 60, (1, .82, .54), 1.2, (0, 3, 1)).visible_glossy = False

    def anim(t, lt, u):
        st(t)
        x = lerp(-1.0, .55, u)
        b_ = seg(u, .74, 1)
        z = 1.05 + .06 * abs(math.sin(6 * lt))
        SR.E.location.x, SR.E.location.z = x, z
        SR.E.scale = (.72 * (1 + .2 * seg(u, .66, .74)),) * 3
        SR.set(t, (.3, -.5), .1, .25, lt - 1.0, 1 + 1.2 * seg(u, .64, .74), 1, brow=.7, tilt=.10 * math.sin(6 * lt))
        for o in O.under(SR.E):
            o.hide_render = b_ > 0
        a = (p[:, 0] + .75 * lt) % 1
        s = np.where(p[:, 1] < .5, -1, 1)
        X_ = np.column_stack([x - .5 * a + s * (.75 + 1.9 * a * (.4 + p[:, 2])), 2.7 - 1.6 * a * p[:, 3], np.maximum(-.06, z + .9 * a - 2.7 * a * a + .2 * (p[:, 4] - .5))])
        if b_ > 0:
            X_ = np.array([x, 3.2, z]) + d * ((.5 + 3.2 * p[:, 2]) * (1 - (1 - b_) ** 2))[:, None]
            X_[:, 2] = np.maximum(-.06, X_[:, 2] - 1.0 * b_ * b_)
        r = .009 + .014 * p[:, 3]
        D1.set(X_[:n // 2], r[:n // 2])
        D2.set(X_[n // 2:], r[n // 2:])
        l.location.x, l.data.energy = x, 60 + 260 * math.exp(-5 * b_) * (b_ > 0)
        cam((lerp(-.9, .5, u), lerp(-1.0, -1.3, u), lerp(.65, .95, u)), (lerp(-.35, .25, u), 3.0, lerp(.85, .95, u)), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_rain(S, T):
    """...they strewed the oxygen of our air and much iron. The seed rains through clouds on a green valley: it sinks into a lake, into a leaf, into red rock; where it goes in, a warm ring of light."""
    K.world((.10, .085, .045), 1.)
    A.air("dusk25", 1., (0, 3, 0))
    hf = lambda x, y: .55 * math.sin(.7 * x + 1) * math.cos(.5 * y) + .10 * math.sin(2.3 * x + 1.7 * y) + .22 * max(0, y - 5) - .25 - .75 * math.exp(-((x - .3) ** 2 + (y - 2.6) ** 2) / 1.3)
    K.terrain("val", mat("o_vl9", (.10, .22, .05), .95, bump=1., bscale=20, col2=(.30, .26, .06), cscale=2), (24, 22), 160, hf)
    K.prim("cylinder", "lk", mat("o_rv", (.05, .34, .26), .08, coat=1.), None, loc=(.3, 2.6, -.62), radius=1.45, depth=.01, vertices=80)
    q = random.Random(3)
    for i in range(150):
        x, y = q.uniform(-7, 7), q.uniform(1.0, 11)
        z = hf(x, y)
        if z < -.5:
            continue
        s = q.uniform(.12, .26)
        K.prim("cone", "tr", mat("o_tr%d" % (i % 3), ((.030, .14, .055), (.05, .19, .06), (.14, .20, .04))[i % 3], .9, bump=1.2, bscale=20), None, loc=(x, y, z + 1.3 * s), radius1=s * .62, radius2=.005, depth=2.4 * s, vertices=14)
    for i in range(16):
        x, y = q.uniform(-3.2, 3.2), q.uniform(.6, 3.6)
        if hf(x, y) > -.5:
            K.prim("ico_sphere", "rk", mat("o_rr", (.44, .15, .04), .9, bump=1.5, bscale=8), None, loc=(x, y, hf(x, y)), subdivisions=3, radius=q.uniform(.08, .20))
    n = 700
    p = np.random.default_rng(5).random((n, 4))
    P0 = np.column_stack([9 * (p[:, 0] - .5), .4 + 8 * p[:, 1]])
    zg = np.array([max(-.61, hf(x, y)) for x, y in P0])
    D1 = W.Dots(n, (1, .56, .12), 2.6, "o_g1")
    RG = [K.prim("torus", "rg", K.pbr("o_rg7", (1, .6, .2), .5, emit=(1, .52, .10), es=1.4), None, major_radius=1., minor_radius=.05, major_segments=50) for _ in range(40)]

    def anim(t, lt, u):
        a = (p[:, 2] + (.45 + .2 * p[:, 3]) * lt) % 1
        z = zg + 4.2 * (1 - a / .8) * (a < .8)
        D1.set(np.column_stack([P0[:, 0] + .5 * (.8 - np.minimum(a, .8)), P0[:, 1], z + .02]), np.where(a < .8, .017, .017 * (1 - (a - .8) / .2)))
        for i, o in enumerate(RG):
            f = (a[i] - .8) / .2
            o.hide_render = f <= 0
            s = .04 + .24 * max(0, f)
            o.location, o.scale = (P0[i, 0], P0[i, 1], zg[i] + .02), (s, s, s * (1 - max(0, f)))
        cam((lerp(-1.1, .6, u), lerp(-2.4, -1.4, u), lerp(1.9, .85, ease(u))), (.15, 3.0, lerp(.35, .05, u)), 19, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_belly(S, T):
    """My iron... from a star? The round lid of his belly clock stands open; inside, between brass wheels, a tiny gold star hangs on a thread and rings like a bell; the light falls on his chin."""
    O.back(2.8, seed=189, k=.55)
    b = O.burghi()
    B = bpy.data.objects["b_body"]
    HB = K.empty("bhl", (0, -.262, .20), B)
    K.prim("cylinder", "bh", O.DARK(), HB, loc=(0, .006, 0), rot=(PI / 2, 0, 0), radius=.118, depth=.01, vertices=60)
    K.prim("torus", "bh", O.BRASS(), HB, rot=(PI / 2, 0, 0), major_radius=.122, minor_radius=.012, major_segments=70)
    GW = []
    for x, z, r, n in ((-.055, -.045, .046, 11), (.052, -.055, .036, 9), (.058, .045, .040, 10)):
        E = K.empty("gw", (x, -.012, z), HB)
        K.prim("cylinder", "bh", O.BRASS(), E, rot=(PI / 2, 0, 0), radius=r, depth=.008, vertices=40)
        for i in range(n):
            a = 2 * PI * i / n
            K.prim("cube", "bh", O.BRASS(), E, loc=(r * math.cos(a), 0, r * math.sin(a)), rot=(0, -a, 0), scale=(.007, .004, .006), size=2)
        GW.append((E, .046 / r))
    PV = K.empty("spv", (-.01, -.040, .095), HB)
    K.tube("bh", [(0, 0, 0), (0, 0, -.07)], .002, O.BRASS(), PV)
    SR = O.Star((0, 0, -.100), .036, es=.75, flames=12, par=PV)
    l = K.light("POINT", (0, -.10, .02), 2.2, (1, .60, .20), .03, None, HB)
    LD = K.empty("bld", (-.125, 0, 0), HB)
    K.prim("cylinder", "bh", O.IVOR(), LD, loc=(.122, -.004, 0), rot=(PI / 2, 0, 0), radius=.120, depth=.010, vertices=60)
    K.prim("torus", "bh", O.BRASS(), LD, loc=(.122, -.004, 0), rot=(PI / 2, 0, 0), major_radius=.118, minor_radius=.008, major_segments=60)

    def anim(t, lt, u):
        k = ease(seg(u, .08, .32))
        LD.rotation_euler.z = -2.2 * k
        for i, (E, r) in enumerate(GW):
            E.rotation_euler.y = (-1) ** i * r * 1.6 * t
        PV.rotation_euler.y = .55 * math.sin(6.5 * lt)
        SR.set(t, (.3 * math.sin(3 * lt), .4), .4, .2, lt - 1.4, 1, 1)
        l.data.energy = 2.4 * k
        bu(T, t, lt, b, 0, .45, .04, z=0, look=(0, lerp(-.2, -.9, k)), wide=.8, brow=.6 * k, tilt=.06 * math.sin(2 * lt), nod=.30 * k, arms=(1.2, 1.2), blink=lt - .9)
        cam((lerp(-.35, .12, u), lerp(-1.45, -.90, ease(u)), lerp(1.05, .92, u)), (0, .3, lerp(1.0, .86, ease(u))), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_blood(S, T):
    """And the iron of my own blood too. Down a warm tunnel among red cells like soft cushions; each carries a few gold pips; Ziad on one of them like on a raft, small, amazed."""
    K.world((.05, .012, .006), 1.)
    n, m = 60, 60
    wl = mat("o_ves", (.46, .075, .030), .45, bump=.7, bscale=5, coat=.5, sss=.2)
    CX = lambda y: (.9 * math.sin(.32 * y), .5 * math.sin(.27 * y + .8))
    v = [((1.9 + .12 * math.sin(3 * a + y)) * math.cos(a) + CX(y)[0], y, (1.9 + .12 * math.sin(3 * a + y)) * math.sin(a) + CX(y)[1]) for y in np.linspace(-4, 26, n) for a in np.linspace(0, 2 * PI, m, endpoint=False)]
    K.mesh("vs", v, [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(n - 1) for j in range(m)], wl, None)
    rc = mat("o_rc", (.62, .060, .015), .35, coat=.6, sss=.25)
    gp = K.pbr("o_gp9", (1, .50, .10), .3, emit=(1, .46, .06), es=.9, coat=.6)
    q = random.Random(6)
    CL = []
    for i in range(54):
        E = K.empty("rbc", (0, 0, 0))
        V.lathe("rb", [(0, .030), (.10, .040), (.19, .085), (.26, .080), (.30, .0), (.26, -.080), (.19, -.085), (.10, -.040), (0, -.030)], rc, E, n=40)
        for h in range(5):
            a = 2 * PI * h / 5
            K.prim("uv_sphere", "rb", gp, E, loc=(.12 * math.cos(a), .12 * math.sin(a), .050), radius=.020, segments=14, ring_count=10)
        CL.append((E, q.random(), q.uniform(0, 6.28), q.uniform(.55, 1.5), q.uniform(0, 6)))
    RF = K.empty("rft", (0, 0, 0))
    V.lathe("rb", [(0, .060), (.26, .075), (.46, .16), (.62, .15), (.70, .0), (.62, -.15), (.46, -.16), (.26, -.075), (0, -.060)], rc, RF, n=60)
    for h in range(12):
        a = 2 * PI * h / 12
        K.prim("uv_sphere", "rb", gp, RF, loc=(.36 * math.cos(a), .36 * math.sin(a), .118), radius=.035, segments=18, ring_count=12)
    z = O.ziad()
    z.scale = (.72,) * 3
    LG = [K.light("POINT", (0, 0, 0), w_, c, .4) for w_, c in ((60, (1, .80, .55)), (110, (1, .50, .22)))]

    def anim(t, lt, u):
        Y0 = 3.2 * lt
        cx, cz = CX(Y0)
        for E, p, a, r, ph in CL:
            y = Y0 + 2.0 + 15 * ((p - .10 * lt) % 1)
            X_, Z_ = CX(y)
            E.location = (X_ + r * math.cos(a + .2 * t), y, Z_ + r * math.sin(a + .2 * t))
            E.rotation_euler = (ph + .7 * t, .5 * t + ph, 0)
        X1, Z1 = CX(Y0 + 2.4)
        P = Vector((X1 + .05, Y0 + 2.4, Z1 - .72 + .05 * math.sin(2 * lt)))
        RF.location, RF.rotation_euler = P, (.06 * math.sin(2 * lt), .08 * math.sin(1.7 * lt), .4 * lt)
        z.location, z.rotation_euler = P + Vector((0, .05, .08)), (0, .05 * math.sin(1.7 * lt), .15)
        zi(T, t, z, (.44, -.22, 1.18, -.3, .4), (-.20, -.34, 1.12, -.2, 1.0), 1, yaw=.15 * math.sin(1.5 * lt), brows=.5, lids=.2, blink=lt - .8)
        LG[0].location, LG[1].location = (cx + .5, Y0 + .3, cz + .9), (CX(Y0 + 7)[0], Y0 + 7, CX(Y0 + 7)[1] + .6)
        cam((cx + lerp(-.35, .30, u), Y0, cz + lerp(.25, .05, u)), (X1, Y0 + 2.6, Z1 - .02), 19, roll=lerp(-.12, .10, u))
        return {}
    return anim


def s_found(S, T):
    """Then we are the lost property... and somebody has found us! Both of them sit in one big open drawer of the wall with numbered tags round their necks, legs over the edge, and beam."""
    O.back(1.9, seed=190, w=11, h=6)
    DR = O.Drawer((0, 1.86, .50), 1.75, .62, 1.0)
    DR.set(1)
    z, b = O.ziad(), O.burghi()
    TG = []
    for x in (-.40, .42):
        E = K.empty("tag", (0, 0, 0))
        O.label(E, (0, 0, 0), 1.5)
        TG.append(E)

    def anim(t, lt, u):
        j = .015 * math.sin(6 * lt)
        DR.set(1, .3 * math.sin(6 * lt))
        z.location, z.rotation_euler = (-.42, 1.52, -.18), (0, 0, .14)
        zi(T, t, z, None, (-.50, -.20, lerp(1.0, 1.62, ease(seg(u, .5, .7))), .2, .3), 1, wob=.02, yaw=.25, brows=.6, tilt=.06, blink=lt - .8)
        bu(T, t, lt, b, .44, 1.45, -.12, z=.12 + j, look=(-.3, .0), wide=.4, brow=1, tilt=.10 * math.sin(4 * lt), arms=(1.3, lerp(1.4, 2.8, ease(seg(u, .5, .65))) + .2 * math.sin(9 * lt)), blink=lt - 1.2)
        bpy.context.view_layer.update()
        TG[0].location, TG[0].rotation_euler = (-.38, 1.20, 1.00), (.05, .10 * math.sin(4 * lt), .14)
        TG[1].location, TG[1].rotation_euler = (.42, 1.13, .74), (.05, -.10 * math.sin(4 * lt), -.12)
        cam((lerp(-.65, .15, ease(u)), lerp(-1.25, -.85, u), lerp(1.45, 1.25, u)), (.02, 1.4, 1.12), 20, roll=lerp(-.05, .04, u))
        return {}
    return anim
