"""FILM 13, scene 5: the guest they opened.

Lines: 0 B this chair is reserved! For whom? | 1 Z for a clam, her name is Ming. She was born more than five hundred years ago | 2 B and why did she not come? | 3 Z scientists brought her up with many other clams. And they did not know who she was |
4 B and how did they find out her age? | 5 Z they opened her, and counted the lines. One line for every year | (a needle plays the rings) 6 B five hundred and seven lines! | 7 Z yes. And when they knew her age, she was already dead |
8 B she lived for five centuries... then they asked her about her age! | 9 B lay a rose on her chair
"""
import math

try:
    import bpy
    import cast as C
    import club as Q
    import hotel as H_
    import kit as K
    import nerves as W
    import numpy as np
    import rain as R
    import space3 as S3
    import tambora as TB
    import sea5 as Z5
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Ocean Conservancy"), (5, 6, "Ocean Conservancy")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_seat)), dict(t0=w(1) - .3, f=live(s_ming)), dict(t0=w(1, 4) - .3, f=live(s_born)), dict(t0=w(2) - .3, f=live(s_why)), dict(t0=w(3) - .3, f=live(s_net)), dict(t0=w(4) - .3, f=live(s_how)), dict(t0=w(5) - .3, f=live(s_lines)),
            dict(t0=T.we(5) + .3, f=live(s_play)), dict(t0=w(6) - .3, f=live(s_507)), dict(t0=w(7) - .3, f=live(s_dead)), dict(t0=w(8) - .3, f=live(s_asked)), dict(t0=w(9) - .3, f=live(s_rose))]


def rose(par=None, s=1.):
    """A sea rose: golden petals, a thin green stalk."""
    E = K.empty("rse", (0, 0, 0), par)
    E.scale = (s,) * 3
    rd, gr = Q.mat("rsr", (.95, .50, .06), .6, sss=.2, bump=.2, bscale=20), Q.mat("rsg", (.05, .22, .05), .6)
    for k in range(3):
        for i in range(5):
            a = 2 * PI * i / 5 + k * .6
            r = .018 + .020 * k
            o = K.prim("uv_sphere", "rp", rd, E, loc=(r * math.cos(a), r * math.sin(a), .010 * (2 - k)), scale=(.030 + .006 * k, .010, .034), segments=20, ring_count=14)
            o.rotation_euler = (-.35 - .25 * k, 0, a + PI / 2)
    K.tube("rp", [(0, 0, 0), (.015, 0, -.12), (-.01, 0, -.26)], .006, gr, E)
    for q in (-1, 1):
        K.prim("uv_sphere", "rp", gr, E, loc=(q * .03, 0, -.13), rot=(0, q * .7, 0), scale=(.032, .004, .013), segments=16, ring_count=10)
    return E


def s_seat(S, T):
    """This chair is reserved! For whom? In the round hall, among full tables, one velvet chair under its own lamp, on it a little sign; Burghi has already nearly sat down on it and hangs in the air."""
    bb = Q.hall(.8, 3.8, window=True, xs=(-3.6, -2.2, 2.2, 3.6))
    Q.chair((.35, .1, 0), 0, 1.25)
    b = Q.burghi()
    P = K.empty("sg", (.35, -.10, .86))
    Q.box((0, .012, 0), (.19, .008, .095), Q.IVORY(), P, (-.2, 0, 0), .003)
    o = Q.tag_plane("sg", Q.IMG + "/s13_seat.png", .18, .085, P)
    o.rotation_euler.x = -.2
    SP = K.light("SPOT", (.35, -.6, 4.2), 420, (1, .82, .5), .15, (.35, .1, .4), None, 34)
    SP.visible_glossy = False

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .12, .34))
        bu(T, t, lt, b, lerp(-.2, -.75, k), lerp(-.25, -.35, k), lerp(-.3, .7, k), z=.30 * (1 - k) + .05 * abs(math.sin(lt * 9)) * (1 - k), look=(.8, -.3), wide=1 - .6 * seg(u, .5, .7), brow=-.4, arms=(lerp(2.6, .5, k), lerp(2.6, 1.5, k)), blink=lt - 1.)
        cam((lerp(-1.4, .9, ease(u)), lerp(-4.0, -3.4, u), lerp(1.9, 1.25, u)), (.0, 0, lerp(1.1, .98, u)), 26, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_ming(S, T):
    """For a clam, her name is Ming. An oval portrait in a gold frame; the clam in it opens a crack, two shy eyes; Ziad bows before the picture."""
    bb = Q.hall(1., 3.0, xs=(-3.4, 3.4))
    z = Q.ziad((-.85, .1, 0), .6)
    F = K.empty("ptr", (.65, .9, 1.55))
    K.prim("torus", "ptr", Q.GOLD(), F, rot=(PI / 2, 0, 0), scale=(1.2, 1, 1), major_radius=.62, minor_radius=.075, major_segments=90)
    K.prim("cylinder", "ptr", Q.mat("ptb", (.05, .13, .09), .8, bump=.2, bscale=8, col2=(.10, .20, .12), cscale=1.5), F, loc=(0, .10, 0), rot=(PI / 2, 0, 0), scale=(1.2, 1, 1), radius=.62, depth=.03, vertices=80)
    for i in range(4):
        a = PI / 4 + i * PI / 2
        Q.shell(F, (.74 * 1.0 * math.cos(a) * 1.15, -.06, .66 * math.sin(a) - .05), .13, None, 7)
    M = Q.Clam((.65, .72, 1.45), .86)

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .2, .6))
        M.set(.65 * k, (-.6 * k, .1))
        M.E.rotation_euler = (.12, 0, .05 * math.sin(lt * 2))
        zi(T, t, z, (.42, -.34, 1.30, -.6, .2), None, ease(seg(lt, .1, .5)), brows=.5, yaw=.25, pitch=.12 * ease(seg(u, .4, .7)), lean=.08 * ease(seg(u, .4, .7)), blink=lt - .9)
        cam((lerp(-.7, .4, u), lerp(-3.4, -2.9, u), 1.5), (lerp(-.1, .1, u), 0, 1.40), 27, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_born(S, T):
    """Born more than five hundred years ago. The deep cold floor; a grain falls, a clam as big as a pea buries itself; above it the keels of ships go by, each one newer: a sail, a steamer, a liner; and she grows by one ring for each."""
    bb = Q.seabed(.9, 3., rocks=6, far=46)
    M = Q.Clam((0, 0, .1), .2, .1)
    SH = []
    dk = Q.mat("shp", (.015, .035, .030), .8)
    for i in range(3):
        E = K.empty("shp", (0, 0, 0))
        L_ = (1.0, 1.6, 2.6)[i]
        n, m = 30, 12
        v = []
        for j in range(m):
            q = j / (m - 1) * PI - PI / 2
            for k in range(n):
                s = -1 + 2 * k / (n - 1)
                w = .20 * L_ * (1 - abs(s) ** 3)
                v.append((L_ * s, w * math.sin(q), -.17 * L_ * (1 - .3 * s ** 4) * math.cos(q)))
        K.mesh("shp", v, [(j * n + k, j * n + k + 1, (j + 1) * n + k + 1, (j + 1) * n + k) for j in range(m - 1) for k in range(n - 1)], dk, E)
        if i == 0:
            for x in (-.3, .35):
                K.prim("cylinder", "shp", dk, E, loc=(x, 0, .55), radius=.02, depth=1.1, vertices=10)
                K.prim("uv_sphere", "shp", Q.mat("sll", (.62, .52, .28), .8), E, loc=(x, 0, .65), scale=(.26, .04, .32), segments=24, ring_count=16)
        else:
            for x in np.linspace(-.3 * L_, .3 * L_, i + 1):
                K.prim("cylinder", "shp", dk, E, loc=(x, 0, .32 * L_ * .7), radius=.07 * L_, depth=.36 * L_, vertices=24)
            Q.box((0, 0, .06 * L_), (.6 * L_, .10 * L_, .07 * L_), dk, E)
        SH.append(E)

    def anim(t, lt, u):
        bb(t)
        for i, E in enumerate(SH):
            k = seg(u, .08 + .28 * i, .46 + .28 * i)
            E.location = (lerp(-7.5, 7.5, k), 5.5, 3.6 + .06 * math.sin(lt * 2 + i))
            E.rotation_euler.y = .04 * math.sin(lt * 2 + i)
        g = lerp(.10, 1.05, ease(seg(u, .1, .9)))
        M.E.scale = (g * (1 + .02 * math.sin(lt * 9)),) * 3
        M.E.location.z = .22 * g
        M.set(.25 + .2 * math.sin(lt * 2.2), (math.sin(lt * 1.5), 1.))
        cam((lerp(.9, -.7, u), lerp(-2.2, -4.0, ease(u)), lerp(.35, .75, u)), (0, lerp(0, 1.2, u), lerp(.3, 1.5, ease(u))), 24, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_why(S, T):
    """And why did she not come? He leafs through a guest book as big as himself: feet, fins, claws as signatures; one line is empty."""
    bb = Q.hall(1., 3.0, xs=(-2.8, 2.8))
    b = Q.burghi()
    BK = K.empty("bk", (.55, -.30, .92))
    BK.rotation_euler = (.55, 0, -.15)
    pp = Q.mat("bkp", (.88, .77, .52), .8, bump=.1, bscale=30)
    Q.box((0, 0, -.03), (.56, .38, .02), Q.VELV(), BK)
    for s in (-1, 1):
        Q.box((s * .27, 0, .01), (.26, .35, .025), pp, BK, (0, s * .06, 0), .01)
        for i in range(6):
            Q.box((s * .27, .25 - .10 * i, .040), (.20, .003, .001), Q.BLACK(), BK, (0, s * .06, 0), 0)
            if not (s == 1 and i == 3):
                for k in range(3):
                    K.prim("uv_sphere", "bk", Q.mat("ink%d" % (i % 3), ((.03, .16, .11), (.30, .02, .02), (.10, .05, .02))[i % 3], .7), BK, loc=(s * .27 + .05 * (k - 1), .285 - .10 * i, .042), scale=(.020, .013 + .004 * (k == 1), .002), segments=16, ring_count=8)
    PG = Q.box((0, 0, 0), (.26, .34, .002), pp, BK, bev=0)
    V.lathe("ls", [(.22, 0), (.22, .03), (.04, .06), (.03, .78), (.07, .84)], Q.GOLD(), K.empty("ls", (.55, -.22, 0)), n=40)

    def anim(t, lt, u):
        bb(t)
        p = (lt * 1.5) % 1 if u < .5 else 1
        a = lerp(.05, PI - .05, ease(p))
        PG.location, PG.rotation_euler = (.26 * math.cos(a), 0, .045 + .26 * math.sin(a)), (0, -a, 0)
        PG.hide_render = p >= 1
        bu(T, t, lt, b, -.35, .10, .5, look=(.8, -.7), wide=.5, brow=-.6 if u > .5 else .2, nod=.16, arms=(.6, 1.3 + .2 * math.sin(lt * 9) * (u < .5)), blink=lt - 1.)
        cam((lerp(1.5, .4, u), lerp(-2.6, -2.9, u), lerp(2.0, 1.7, u)), (.18, 0, 1.08), 26, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_net(S, T):
    """Scientists brought her up with many other clams, and did not know who she was. A net full of clams rises out of the sand into the light; dozens of the same; one of them, with two eyes, looks back down."""
    bb = Q.seabed(1., 5., rocks=5)
    q = np.random.default_rng(6)
    m = Q.mat("cm2", (.42, .27, .11), .55, coat=.2, bump=.5, bscale=14, col2=(.20, .11, .04), cscale=4)
    N = K.empty("net", (0, 0, 0))
    M = Q.Clam((.05, -.55, .62), .42, .1)
    M.E.parent = N
    for i in range(46):
        a, z = q.uniform(0, 2 * PI), q.uniform(.12, 1.15)
        r = .62 * math.sin(PI * min(1, .15 + z * .62)) * q.uniform(.3, .95)
        if r * math.sin(a) < -.30 and abs(z - .62) < .3 and abs(r * math.cos(a)) < .35:
            continue
        o = K.prim("uv_sphere", "cm", m, N, loc=(r * math.cos(a), r * math.sin(a), z), scale=(.17, .14, .075), segments=30, ring_count=18)
        o.rotation_euler = tuple(q.uniform(-1, 1, 3))
    rp = Q.mat("rpn", (.62, .46, .20), .8)
    for i in range(14):
        a = 2 * PI * i / 14
        for d in (-1, 1):
            K.tube("net", [(.72 * math.sin(PI * min(1, .1 + s * .9) * .62 + .0) * (1 - .92 * max(0, s - .72) / .28) * math.cos(a + d * s * 1.6), .72 * math.sin(PI * min(1, .1 + s * .9) * .62) * (1 - .92 * max(0, s - .72) / .28) * math.sin(a + d * s * 1.6), 2.05 * s) for s in np.linspace(0, 1, 9)], .008, rp, N)
    K.prim("cylinder", "net", rp, N, loc=(0, 0, 4.0), radius=.022, depth=4, vertices=14)
    D = W.Dots(160, (.62, .52, .30), .12, "snd")
    X = q.normal(0, 1, (160, 3))

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .08, 1.))
        N.location = (.04 * math.sin(lt * 2), 0, lerp(-.75, 1.7, k))
        N.rotation_euler = (0, .05 * math.sin(lt * 1.7), .25 * math.sin(lt * .8))
        M.set(.45, (.3 * math.sin(lt), -1.))
        D.set((0, 0, .1) + X * (.5, .5, .3) * (1 + .8 * u) + np.stack([0 * X[:, 0], 0 * X[:, 0], np.abs(X[:, 2]) * -.0 + .25 * u * np.abs(X[:, 1])], 1), .020 * (1 - u) + .002)
        cam((lerp(1.0, -.6, u), lerp(-3.4, -3.9, u), lerp(1.0, .6, u)), (0, 0, lerp(.5, 1.8, k)), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_how(S, T):
    """And how did they find out her age? Burghi looks for a birthday cake inside a clam: he lifts it to his ear, shakes it, knocks."""
    bb = Q.hall(1., 3.2, xs=(-3., 3.))
    b = Q.burghi()
    M = Q.Clam((0, 0, 0), .48)

    def anim(t, lt, u):
        bb(t)
        k = math.sin(lt * 13) * seg(u, .3, .4)
        bu(T, t, lt, b, -.1, 0, .1, look=(.9, .2), wide=.3, brow=.2, tilt=.16 + .03 * k, arms=(.5, 2.0 + .10 * k), blink=lt - .7)
        M.E.location, M.E.rotation_euler = (.40 + .02 * k, -.22, 1.24 + .03 * k), (.2, .5 + .15 * k, .5)
        M.set(.05 + .45 * seg(u, .75, .85), (-1, .3))
        cam((lerp(.9, -.2, u), lerp(-2.6, -2.3, u), 1.25), (.10, 0, 1.17), 26, roll=lerp(.05, -.05, u))
        return {}
    return anim


def disc(par=None):
    """The cut shell as a record: pale, a fine dark line for every year. The radius is 1."""
    E = K.empty("dsc", (0, 0, 0), par)
    n, m = 200, 170
    v = [((j / (m - 1)) * math.cos(2 * PI * i / n), (j / (m - 1)) * .86 * math.sin(2 * PI * i / n), .012 * math.sin(j * 1.45) * (j / m) ** .5 + .05 * (1 - (j / m) ** 2)) for j in range(m) for i in range(n)]
    mt = TB.painted("dscm", .32, 0, 9, 0)
    mt.node_tree.nodes["Principled BSDF"].inputs["Coat Weight"].default_value = .5
    o = K.mesh("dsc", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], mt, E)

    def col(c, nn):
        r = math.hypot(c.x, c.y / .86) * (m - 1)
        k = .5 + .5 * math.sin(r * 1.45 + .8 * K.fbm(r * .15, 0, 0, 2))
        return (*TB.mix((.16, .07, .02), (.84, .66, .36), k * (.75 + .25 * math.sin(r * .21))), .5)
    TB.paint(o, col)
    return E


def s_lines(S, T):
    """They opened her and counted the lines, one line for every year. The cut shell as a landscape of a hundred hills; the camera flies low over them; Ziad walks from line to line and at each step a small lamp goes on."""
    K.world((.030, .024, .016), 1)
    Q.shaft(40)
    D = disc()
    D.scale, D.location = (9, 9, 6), (0, 7.0, 0)
    z = Q.ziad((0, .6, 0), .9)
    z.scale = tuple(.62 * q for q in z.scale)
    K.light("AREA", (-4, -2, 5), 620, (1, .78, .45), 2.5, (0, 3, 0)).visible_glossy = False
    K.light("AREA", (5, 9, 3), 700, (.3, 1, .75), 3, (0, 5, 0)).visible_glossy = False
    L = [(K.prim("uv_sphere", "ll", K.pbr("ll%d" % i, (1, .8, .4), .3, emit=(1, .55, .15), es=0), None, radius=.045, segments=24, ring_count=16), i) for i in range(9)]

    def anim(t, lt, u):
        x = lerp(-1.7, 1.2, u)
        z.location = (x, .3, .05 + .03 * abs(math.sin(lt * 6)))
        from m001_knock import hands as hd
        zi(T, t, z, (.44, -.34, 1.10, -.5, .3), None, 1., brows=.4, yaw=.1, pitch=.12, blink=lt - .9)
        for o, i in L:
            X = -1.6 + .36 * i
            o.location = (X, -.10, .13)
            o.active_material.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 5 * seg(x - X, -.02, .12)
        cam((x + lerp(-1.4, .5, u), lerp(-3.0, -2.5, u), lerp(1.5, .75, ease(u))), (x + .15, .5, lerp(.55, .62, u)), 25, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_play(S, T):
    """The shell on an old gramophone: the needle runs over the rings, out of the great brass horn come notes, first low and slow, then higher and higher: every year a note."""
    bb = Q.hall(.85, 3.4, xs=(-3.2, 3.2))
    Q.table((0, 0, 0), .55, .74)
    Q.box((0, 0, .82), (.36, .32, .075), Q.mat("grw", (.30, .11, .03), .4, coat=.5, bump=.3, bscale=9), bev=.02)
    D = disc()
    D.scale, D.location = (.30, .30, .22), (0, 0, .91)
    HN = K.empty("hn", (.28, .22, .95))
    HN.rotation_euler = (0, 0, .35)
    n, m = 60, 40
    pts = [Vector((0, 0, 0)), Vector((.02, .10, .22)), Vector((-.05, .06, .48)), Vector((-.30, -.22, .62)), Vector((-.52, -.50, .66))]

    def P(q):
        q = q * 4
        i = min(3, int(q))
        a, b_, c, d = pts[max(0, i - 1)], pts[i], pts[i + 1], pts[min(4, i + 2)]
        k = q - i
        return .5 * ((2 * b_) + (-a + c) * k + (2 * a - 5 * b_ + 4 * c - d) * k * k + (-a + 3 * b_ - 3 * c + d) * k ** 3)
    v = []
    for j in range(m):
        q = j / (m - 1)
        p, d = P(q), (P(min(1, q + .01)) - P(max(0, q - .01))).normalized()
        a = d.cross(Vector((0, 0, 1)) if abs(d.z) < .95 else Vector((1, 0, 0))).normalized()
        b_ = d.cross(a)
        r = .018 + .30 * q ** 3.6
        for i in range(n):
            w = 2 * PI * i / n
            rr = r * (1 + .06 * q ** 4 * math.cos(w * 9))
            v.append(tuple(p + a * rr * math.cos(w) + b_ * rr * math.sin(w)))
    K.mesh("hrn", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], Q.GOLD(), HN).modifiers.new("t", "SOLIDIFY").thickness = .008
    AR = K.empty("ar", (.27, .22, .97))
    K.tube("ar", [(0, 0, 0), (-.08, -.10, .03), (-.16, -.17, -.02)], .012, Q.GOLD(), AR)
    NT = []
    for i in range(16):
        E = K.empty("nt", (0, 0, 0))
        g = Q.LAMP(1.6)
        K.prim("uv_sphere", "nt", g, E, scale=(.042, .015, .032), segments=20, ring_count=12)
        K.prim("cylinder", "nt", g, E, loc=(.036, 0, .075), radius=.006, depth=.15, vertices=8)
        if i % 2:
            K.tube("nt", [(.036, 0, .15), (.070, 0, .12), (.075, 0, .08)], .007, g, E, [1.4, 1, .3])
        NT.append(E)

    def anim(t, lt, u):
        bb(t)
        D.rotation_euler.z = lt * 3.2
        AR.rotation_euler.z = lerp(.0, .38, u) + .02 * math.sin(lt * 12)
        HN.scale = (1 + .02 * math.sin(lt * 14),) * 3
        for i, E in enumerate(NT):
            k = (lt - .14 * i) / 1.8
            E.scale = (max(1e-3, 1.2 * seg(k, 0, .12) * (1 - seg(k, .85, 1))),) * 3
            k = max(0, min(1, k))
            E.location = (-.35 - 1.5 * k + .10 * math.sin(i * 2.1), -.42 - .35 * k, 1.55 + (.02 + .055 * i) * k * 1.2 + .10 * math.sin(k * 9 + i))
            E.rotation_euler = (0, .2 * math.sin(lt * 5 + i), 0)
        cam((lerp(1.4, -.6, ease(u)), lerp(-2.4, -3.1, u), lerp(1.6, 1.5, u)), (lerp(.1, -.35, u), 0, lerp(1.05, 1.35, u)), 27, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_507(S, T):
    """Five hundred and seven lines! The number of gold jumps out of the horn, digit by digit, and knocks Burghi's hat off."""
    bb = Q.hall(1., 3.2, xs=(-3., 3.))
    b = Q.burghi()
    N = [V.digits(c, Q.NUM(), .95, .09, .015) for c in "507"]
    H = bpy.data.objects["dhat"]

    def anim(t, lt, u):
        bb(t)
        for i, o in enumerate(N):
            k = ease(seg(u, .06 + .16 * i, .24 + .16 * i))
            o.location = (lerp(-2.6, -.10 + .56 * i, k), lerp(1.5, -.1, k), .75 + 1.1 * math.sin(PI * k) * .6 + .02 * math.sin(lt * 4 + i))
            o.rotation_euler = (PI / 2, 0, lerp(5, .05 * math.sin(lt * 3 + i), k))
        q = seg(u, .38, .7)
        H.location = (-.55 * q, .02, .425 + .9 * math.sin(PI * min(1, q * .8)))
        H.rotation_euler = (-.07, .09 - 3.4 * q, 0)
        bu(T, t, lt, b, -1.05, -.2, .5, look=(.8, .2 + .6 * q), wide=1., brow=-.2, arms=(2.6, 2.4), blink=lt - 1.2)
        cam((lerp(-.8, .3, u), lerp(-3.2, -3.7, u), lerp(1.0, 1.35, u)), (-.05, 0, 1.18), 26, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_dead(S, T):
    """And when they knew her age, she was already dead. The lamp over the empty chair goes slowly down to a glow; Ziad takes a step back, hand on his chest."""
    bb = Q.hall(.42, 3.8, window=True, xs=(-3.6, -2.2, 2.2, 3.6))
    Q.chair((.55, .2, 0), -.15, 1.2)
    z = Q.ziad((-.75, -.1, 0), .5)
    SP = K.light("SPOT", (.55, -.5, 4.2), 420, (1, .78, .44), .15, (.55, .2, .5), None, 30)
    SP.visible_glossy = False
    KL = K.light("AREA", (-1.8, -2.4, 2.2), 60, (1, .8, .52), .9, (-.7, 0, 1.45))
    KL.visible_glossy = False

    def anim(t, lt, u):
        bb(t)
        SP.data.energy = lerp(420, 90, ease(seg(u, .35, .95)))
        zi(T, t, z, (.10, -.27, 1.28, -.9, 1.2), None, ease(seg(u, .15, .45)), brows=-.1, yaw=.25, pitch=.16 * ease(seg(u, .4, .8)), blink=lt - 1.4)
        cam((lerp(.4, -.4, u), lerp(-3.6, -4.2, u), lerp(1.35, 1.5, u)), (-.05, 0, 1.12), 26, roll=lerp(-.02, .03, u))
        return {}
    return anim


def s_asked(S, T):
    """She lived for five centuries... then they asked her about her age! Burghi plays both: a clam in a wig of seaweed fans itself, very offended, and snaps shut on a pencil."""
    bb = Q.hall(1., 3.2, xs=(-3.2, 3.2))
    b = Q.burghi()
    Q.table((.55, -.05, 0), .5, .62)
    M = Q.Clam((.55, -.05, .84), .92, -.1)
    gr = Q.mat("wig", (.10, .24, .04), .6, sss=.2)
    WG = K.empty("wg", (0, 0, 0), M.S[0][0])
    q = np.random.default_rng(3)
    for i in range(26):
        a = lerp(-1.9, 1.9, i / 25) + PI
        r = .42
        x, y = r * math.sin(a), -.42 - .10 + r * math.cos(a) * .55
        K.tube("wg", [(0, -.36, .27), (x * .6, y * .6 - .14, .30), (x * 1.05, y, .12), (x * 1.15 + q.uniform(-.04, .04), y * 1.05, -.12)], .030, gr, WG, [1, 1.1, 1, .3])
    PN = K.prim("cylinder", "pc", Q.mat("pnc", (.90, .42, .03), .5), None, radius=.016, depth=.40, vertices=14)

    def anim(t, lt, u):
        bb(t)
        s = seg(u, .62, .67)
        M.set(lerp(.62 + .10 * math.sin(lt * 7), .04, s), (-.7, .4))
        M.E.location.z = .84 + .05 * math.sin(PI * seg(u, .62, .75))
        PN.location, PN.rotation_euler = (lerp(-.30, .08, seg(u, .4, .6)), -.45, .90), (0, PI / 2 + .1, .15)
        bu(T, t, lt, b, -.65, 0, .55, look=(.7, -.5), wide=.4 + .6 * s, brow=lerp(.4, -.7, s), arms=(.5, lerp(1.4, 2.3, s)), blink=lt - 1.2, shake=s * (1 - seg(u, .7, .85)))
        cam((lerp(.8, -.3, u), lerp(-3.2, -2.8, u), 1.3), (.02, 0, 1.08), 26, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_rose(S, T):
    """Lay a rose on her chair. No joke now: his hat in one claw, he lays a golden rose on the velvet; the camera rises, all the tables put out their lamps for a moment."""
    bb = Q.hall(.62, 3.8, window=True, xs=(-3.6, -2.2, 2.2, 3.6))
    Q.chair((.25, .15, 0), 0, 1.25)
    b = Q.burghi()
    H = bpy.data.objects["dhat"]
    RS = rose(None, 1.5)
    SP = K.light("SPOT", (.25, -.6, 4.2), 380, (1, .80, .48), .15, (.25, .1, .5), None, 32)
    SP.visible_glossy = False

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .1, .5))
        H.location, H.rotation_euler = (-.36, -.32, -.30), (-.5, -.3, 0)
        bu(T, t, lt, b, lerp(-.70, -.62, k), -.35, .75, look=(.7, -.6), wide=0, brow=-1., nod=.22 * k, arms=(1.5, lerp(1.9, 1.1, k)), blink=lt - 1.6)
        RS.location = (lerp(-.22, .30, k), lerp(-.62, -.08, k), lerp(1.08, .80, k))
        RS.rotation_euler = (lerp(-.3, -PI / 2 + .1, k), lerp(0, .7, k), 0)
        cam((lerp(.9, .1, u), lerp(-2.7, -3.8, ease(u)), lerp(1.2, 2.1, ease(u))), (0, 0, lerp(.95, .92, u)), 26, roll=lerp(-.03, .03, u))
        return {}
    return anim
