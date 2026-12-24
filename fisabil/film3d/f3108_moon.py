"""FILM 31, scene 8: an eye above the sea.

Lines: 0 Z they asked: is it one wave, or are there others? | 1 B who can look at all the seas? | 2 Z a satellite! sees the sea at night and through clouds | 3 B how many pictures did it take? | 4 Z thirty thousand pictures in three weeks | 5 B and what did they find in them? | 6 Z more than ten waves higher than twenty five metres! | 7 B in three weeks?! and the board said ten thousand years! | 8 Z then the biggest lie was on the board"""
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
    import taiga as A
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(2, 2, "ESA"), (4, 4, "ESA"), (6, 6, "ESA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_globe)), dict(t0=w(1) - .3, f=live(s_allseas)), dict(t0=w(2) - .3, f=live(s_moon)), dict(t0=g(2, .58), f=live(s_clouds)),
            dict(t0=w(3) - .3, f=live(s_cards)), dict(t0=w(4) - .3, f=live(s_thirty)), dict(t0=w(5) - .3, f=live(s_search)), dict(t0=w(6) - .3, f=live(s_ten)),
            dict(t0=w(7) - .3, f=live(s_leaves)), dict(t0=w(8) - .3, f=live(s_biglie))]


def s_globe(S, T):
    """One wave, or others too? A globe on the cafe table turns; Ziad stops it with a finger in the North Sea: there a single tiny wave stands up; he turns on: water everywhere."""
    c = U.Cafe("window", .8)
    U.barrel((.42, 1.55, 0), 1.1)
    e = K.empty("glb", (.42, 1.50, 1.30))
    e.rotation_euler = (0, .41, 0)
    s = G.earth((0, 0, 0), .50)
    s.parent = e
    ring(O.BRASS(), e, r=.555, w=.014, rot=(PI / 2, 0, 0))
    K.tube("glb", [(0, 0, -.62), (0, 0, .62)], .012, O.BRASS(), e)
    V.lathe("gst", [(.0, 0), (.24, .0), (.22, .04), (.05, .08), (.04, .12), (0, .14)], O.WOOD(0), None, n=60).location = (.42, 1.50, .705)
    z = U.ziad((-.42, 1.70, 0), .45)
    wv = K.empty("wvs", (0, 0, 0))
    V.lathe("wvs", [(.075, 0), (.045, .02), (.018, .07), (0, .13)], U.TEAL(), wv, n=40)
    ball(U.WHITE(), wv, (0, 0, .12), (.018, .018, .014))

    def anim(t, lt, u):
        c.set(t)
        k = ease(seg(u, .05, .42))
        a = lerp(-5.2, .0, k) - 2.4 * ease(seg(u, .72, 1.))
        s.rotation_euler.z = a
        q = ease(seg(u, .42, .52)) * (1 - seg(u, .70, .74))
        wv.location = (.24, 1.09, 1.60)
        wv.rotation_euler = (.85, -.35, 0)
        wv.scale = (q + .001,) * 3
        zi(T, t, z, (.50, -.42, 1.42 + .04 * math.sin(3 * t), 0, .2), RR, 1, yaw=.45, pitch=.02, brows=.5, blink=lt - 1.7)
        dolly(u, (-.75, -1.05, 1.40), (.45, -.65, 1.45), (.02, 1.6, 1.28), (.22, 1.5, 1.34), 21, (.05, -.05))
        return {}
    return anim


def s_allseas(S, T):
    """Who can look at all the seas? Burghi with five telescopes tied on like an umbrella, all look somewhere else; he turns round and round and gets dizzy."""
    P.air("har31", 1.1)
    o = U.Ocean(U.GLASSW(0), (-30, 30), (2.6, 90), (150, 130), -.35, 0, pw=1.6)
    U.planks(-3, 2.5, 5)
    K.light("AREA", (-2.4, -1.9, 3.1), 120, (1, .76, .42), 1.2, (0, 1.6, 1.)).visible_glossy = False
    b = U.burghi()
    e = K.empty("tls", (0, 0, .36), bpy.data.objects["b_head"])
    for i in range(6):
        a = 2 * PI * i / 6
        q = K.empty("tel", (.12 * math.cos(a), .12 * math.sin(a), .20), e)
        q.rotation_euler = (0, PI / 2 - .12, a)
        V.lathe("tel", [(.036, .05), (.036, .26), (.040, .26), (.046, .27), (.046, .44), (.052, .44), (.058, .45), (.058, .62), (.064, .63), (.05, .635)], O.BRASS(), q, n=40)
        ball(K.pbr("r_dme", (.10, .32, .30), .05, coat=1.), q, (0, 0, .625), (.05, .05, .012))

    def anim(t, lt, u):
        o.set(t, .5)
        e.rotation_euler.z = 1.2 * t
        k = seg(u, .25, .8)
        a = .3 - 2 * PI * ease(k)
        w = seg(u, .75, 1.)
        bu(T, t, lt, b, .05 * math.sin(5 * t) * (1 + w), 1.62, a, look=(math.cos(9 * t) * w, .3 + .6 * math.sin(9 * t) * w), wide=.6, brow=.5, tilt=.16 * math.sin(4 * t) * w, arms=(1.9, 1.9), blink=9)
        dolly(u, (-.75, -1.55, .85), (.45, -1.35, 1.25), (0, 1.7, 1.2), (0, 1.7, 1.25), 21, (-.06, .06))
        return {}
    return anim


def s_moon(S, T):
    """A satellite: gold foil in the black; the wing turns, under it the night side of the Earth with a thin blue morning line; from the long plate soft rings of radar run down."""
    P.air("spc31", 1.)
    s, w = U.satellite((0, 3, 1.2), .72)
    e = G.earth((0, 21, -13.5), 12.)
    O.stars(500, big=2.6)(0)
    K.light("SUN", (6, -4, 5), 2.6, (1, .82, .58), .02, (0, 3, 1))
    R_ = [ring(glow("r_rad", (1, .55, .14), 1.6), None, r=.5, w=.010) for _ in range(5)]

    def anim(t, lt, u):
        e.rotation_euler = (.2, .3, .10 * t)
        s.rotation_euler = (.16, .16 + .02 * math.sin(t), lerp(-.75, -.30, u))
        w.rotation_euler.x = lerp(.8, .1, ease(u))
        for i, r in enumerate(R_):
            k = (.45 * t + i / 5) % 1
            r.location = (.15, 3 + 1.9 * k, .85 - 2.7 * k)
            r.scale = (.35 + 1.5 * k,) * 3
            r.rotation_euler = (-.55, 0, 0)
        dolly(u, (-1.6, -1.6, 1.9), (.35, -1.9, 1.35), (.55, 3.2, .95), (.55, 3.2, .95), 23, (-.10, .06))
        return {}
    return anim


def s_clouds(S, T):
    """It sees the sea at night and through clouds: a sheet of cloud below; where the orange strip of the radar goes over it, the cloud becomes glass and the waves under it lie bare."""
    P.air("spc31", .9)
    n = 190
    x, y = np.meshgrid(np.linspace(-9, 9, n), np.linspace(1, 19, n))
    A0 = np.stack([x, y, 0 * x], -1).reshape(-1, 3)
    cl = K.mesh("cld", A0, OK.grid(n, n), K.pbr("r_cdd", (.62, .60, .54), 1., bump=1.1, bscale=9, sss=.3), None)
    o = U.Ocean(U.GLASSW(2), (-9, 9), (1, 19), (190, 190), -2.1, 0, pw=1.6)
    K.light("SUN", (-7, 2, 6), 2.4, (1, .80, .54), .05, (0, 10, 0))
    K.light("AREA", (4, 0, 7), 420, (.40, .90, .82), 5., (0, 9, -2)).visible_glossy = False
    ed = [K.tube("rde", [(q, 1, .72), (q, 19, .72)], .030, glow("r_rad", (1, .55, .14), 1.6)) for q in (-1, 1)]

    def h(x, y, t):
        return .42 * np.sin(.9 * x + .3 * t) * np.cos(.8 * y) + .26 * np.sin(2.1 * x + 1.3 * y) + .15 * np.sin(4.3 * y - 2.9 * x)

    def anim(t, lt, u):
        o.set(t, 1.2)
        c = lerp(-5.5, 4.5, u)
        d = np.abs(x - c)
        g = np.clip((d - 1.35) / .25, 0, 1)
        z = np.where(g > 0, h(x, y, t) * g - 4.5 * (1 - g), -4.5)
        A.put(cl, np.stack([x, y, z], -1).reshape(-1, 3))
        for q, e in zip((-1.42, 1.42), ed):
            e.location.x = c + q - (1 if q > 0 else -1)
        dolly(u, (-3.2, -1.6, 4.6), (.6, -1.2, 5.6), (-1.8, 8, -.6), (2.2, 8, -.8), 21, (.10, -.05))
        return {}
    return anim


def s_cards(S, T):
    """How many pictures did it take? A photo falls on Burghi's hat, then another, then ten; he looks up."""
    c = U.Cafe("stage", .95)
    b = U.burghi()
    q = np.random.default_rng(4).random((34, 5))
    PH = [photo(i) for i in range(34)]

    def anim(t, lt, u):
        c.set(t)
        k = seg(u, .45, .7)
        for i, e in enumerate(PH):
            t0 = .10 + 1.9 * (1 - (1 - i / 34) ** 1.6) if i else .02
            h = lt - t0
            x0, y0 = (.02, 1.45) if i < 2 else (2.4 * (q[i, 0] - .5), .9 + 1.5 * q[i, 1])
            zz = 2.9 - 1.5 * h if h > 0 else 9
            fl = 1.63 if i < 2 else .02 + .004 * i
            e.location = (x0 + .22 * math.sin(3 * h + 5 * q[i, 2]) * (zz > fl), y0, max(fl, zz))
            f = zz > fl
            e.rotation_euler = (-PI / 2 * (0 if f else 1) + (.9 * math.sin(2.6 * h + i) if f else 0), 0, 2 * PI * q[i, 3]) if i > 1 else (-1.35, 0, .2 + .5 * i)
        bu(T, t, lt, b, .02, 1.70, .05, look=(.3 * math.sin(3 * t), .9), wide=.3 + .7 * k, brow=.5, nod=-.16 * k, arms=(1.5 + .5 * k, 1.5 + .5 * k), blink=lt - .5)
        dolly(u, (-.55, -1.45, 1.05), (.35, -1.15, 1.35), (0, 1.7, 1.25), (0, 1.7, 1.25), 21, (-.05, .05))
        return {}
    return anim


def photo(i, w=.30, h=.24):
    """A radar picture: cream border, dark sea, a few pale crests; every one is different. Stands upright, readable from -y."""
    q = np.random.default_rng(100 + i)
    e = K.empty("pho", (0, -20, 0))
    box(U.CREAM(), e, size=(w, .005, h), bevel=0)
    m = mat("r_ph%d" % (i % 3), ((.018, .10, .11), (.030, .14, .15), (.045, .10, .15))[i % 3], .5)
    box(m, e, (0, -.004, .012), (w * .88, .004, h * .76), bevel=0)
    s = np.linspace(-.40 * w, .40 * w, 14)
    for j in range(3):
        a, f, p = .008 + .012 * q.random(), 25 + 30 * q.random(), 6 * q.random()
        K.tube("pho", [(x, -.007, .012 + h * (-.22 + .22 * j) + a * math.sin(f * x + p)) for x in s], .0032, U.CREAM(), e)
    return e


def s_thirty(S, T):
    """Thirty thousand pictures in three weeks: a hall of cards; two endless walls of pictures left and right, the camera flies between them; Ziad stands at the end, tiny; three golden numbers wait there."""
    P.air("spc31", 1.)
    U.planks(-3, 32, 4, across=True)
    m = [mat("r_pw%d" % i, c, .5) for i, c in enumerate(((.018, .10, .11), (.03, .16, .16), (.05, .11, .16), (.035, .20, .17)))]
    q = np.random.default_rng(5)
    for s in (-1, 1):
        for i in range(34):
            for j in range(6):
                x, y, z = s * 2.0, 1.2 + .92 * i, .30 + .56 * j
                box(U.CREAM(), None, (x, y, z), (.02, .84, .50), bevel=0)
                box(m[int(q.integers(0, 4))], None, (x - s * .008, y, z + .02), (.02, .76, .38), bevel=0)
                k = np.linspace(-.34, .34, 9)
                if i < 20:
                    for r in range(2):
                        K.tube("crl", [(x - s * .021, y + a, z - .06 + .15 * r + .03 * math.sin(14 * a + i + 2 * j + r)) for a in k], .007, U.CREAM())
    for i in range(7):
        K.light("AREA", (0, 2 + 4.6 * i, 3.6), 46, (1, .78, .46), .8, (0, 2 + 4.6 * i, 0)).visible_glossy = False
    z = U.ziad((-1.0, 24.0, 0), .15)
    U.number("30000", .86, U.GOLD(), None, (.35, 27.5, 1.45), ext=.10)

    def anim(t, lt, u):
        k = ease(seg(u, 0, .92))
        zi(T, t, z, (.44, -.30, 1.30, 0, .3), (-.44, -.30, 1.10, .1, .4), 1, yaw=.1, brows=.6, blink=lt - 2.)
        cam((lerp(-1.1, .55, k), lerp(-1.4, 19.8, k), lerp(.75, 1.40, k)), (lerp(.4, -.05, k), lerp(8, 27, k), 1.42), 21, roll=lerp(-.16, .02, k))
        return {}
    return anim


def s_search(S, T):
    """What did they find in them? Burghi swims in the pile of photos, comes up with a magnifying glass in front of one eye; the eye is as big as his head."""
    c = U.Cafe("stage", 1.)
    b = U.burghi()
    q = np.random.default_rng(6).random((90, 5))
    PH = [photo(i, .34, .27) for i in range(90)]
    for i, e in enumerate(PH):
        r = 1.35 * q[i, 0] ** .5
        a = 2 * PI * q[i, 1]
        x, y = r * math.cos(a), 1.75 + .75 * r * math.sin(a)
        e.location = (x, y, max(.02, .74 * (1 - (r / 1.45) ** 2) * (.45 + .55 * q[i, 2])))
        e.rotation_euler = (-1.1 + .9 * (q[i, 3] - .5), .7 * (q[i, 4] - .5), 6 * q[i, 1])
    m = K.empty("mag", (0, 0, 0))
    ring(O.BRASS(), m, r=.20, w=.020, rot=(PI / 2, 0, 0))
    K.tube("mag", [(.05, 0, -.20), (.12, 0, -.50)], .024, O.WOOD(0), m)
    g = ball(O.IVOR(), m, (0, .01, 0), (.185, .02, .185))
    p = ball(O.INK(), m, (0, -.012, 0), (.085, .014, .095))

    def anim(t, lt, u):
        c.set(t)
        k = ease(seg(u, .10, .38))
        for i in range(0, 90, 3):
            PH[i].rotation_euler.y = .7 * (q[i, 4] - .5) + .10 * math.sin(6 * t + i) * (1 - k)
        bu(T, t, lt, b, .02, 1.72, .05, z=lerp(-.75, .12, k), look=(.5 * math.sin(2 * t), -.2), wide=.3, brow=.5, tilt=.07 * math.sin(3 * t), arms=(1.3, 2.3), blink=9)
        s = .35 * math.sin(1.6 * t)
        m.location = (.13 + .03 * math.sin(2 * t), 1.24, lerp(.75, 1.60, k))
        m.rotation_euler.y = .1 * math.sin(2 * t)
        p.location.x, p.location.z = .06 * s * 2, -.03
        g.scale.z = p.scale.z = 1e-3 if (lt % 1.9) < .12 else 1
        g.scale.z, p.scale.z = (.02, .02) if (lt % 1.9) < .12 else (.185, .095)
        dolly(u, (.65, -1.25, .95), (-.25, -1.05, 1.35), (0, 1.7, .95), (.04, 1.7, 1.15), 21, (.05, -.05))
        return {}
    return anim


def s_ten(S, T):
    """More than ten waves above twenty five metres: the round Earth close, blue sea; on it one after another a small white crested wave stands up with a golden pin, eleven of them, plop, plop, plop."""
    P.air("spc31", 1.)
    e = K.empty("erh", (.2, 4.6, 1.15))
    s = G.earth((0, 0, 0), 1.45)
    s.parent = e
    O.stars(500, big=2.6)(0)
    K.light("SUN", (-6, -6, 5), 2.8, (1, .84, .60), .03, (0, 4, 1))
    WV = []
    A_ = [(-20, -38), (8, -20), (-48, 12), (30, 8), (-6, 32), (42, -34), (-36, -14), (18, 44), (-60, -30), (4, 6), (-26, 22), (52, 14)]
    for i, (lo, la) in enumerate(A_):
        lo, la = math.radians(lo), math.radians(la)
        d = np.array([math.cos(la) * math.sin(lo), -math.cos(la) * math.cos(lo), math.sin(la)])
        q = K.empty("wvs", tuple(1.44 * d), e)
        q.rotation_mode = "QUATERNION"
        import mathutils
        q.rotation_quaternion = mathutils.Vector(tuple(d)).to_track_quat("Z", "Y")
        o = V.lathe("wvs", [(.17, 0), (.12, .015), (.065, .08), (.02, .24), (0, .27)], U.TEAL(), q, n=50)
        o.scale = (1.2, .55, 1)
        ball(U.WHITE(), q, (0, 0, .255), (.045, .035, .035))
        K.tube("pin", [(0, 0, .28), (0, 0, .50)], .008, U.GOLD(), q)
        ball(U.GOLD(), q, (0, 0, .52), .042)
        WV.append(q)

    def anim(t, lt, u):
        e.rotation_euler = (.10, 0, lerp(.28, -.28, u))
        for i, q in enumerate(WV):
            k = seg(u, .08 + .062 * i, .16 + .062 * i)
            q.scale = (max(.001, k * (1 + .5 * math.sin(PI * k)) * (1 + .05 * math.sin(4 * t + i))),) * 3
        dolly(u, (-1.3, -.6, 1.75), (.6, .15, 1.05), (.2, 4.5, 1.15), (.2, 4.5, 1.15), 23, (.10, -.08))
        return {}
    return anim


def s_leaves(S, T):
    """In three weeks! And the board said ten thousand years! Burghi in front of the blackboard with 10000; he wipes nought after nought away with a wet cloth, looks at it, and wipes again."""
    c = U.Cafe("stage", 1.)
    e = U.board((.30, 2.05, 0), 1.75, 1.05)
    N = [U.number(d, .46, U.CHALK(), e, (-.62 + .31 * i, -.030, 1.35), ext=.002) for i, d in enumerate("10000")]
    b = U.burghi()
    r = ball(K.pbr("r_rag", (.72, .34, .06), .95, bump=1.2, bscale=14), None, s=(.10, .035, .085))
    q = np.random.default_rng(2).random((26, 3))
    D = W.Dots(26, (.55, .85, .80), .2, "drp")

    def anim(t, lt, u):
        c.set(t)
        k = seg(u, .12, .82) * 4
        i = min(3, int(k))
        f = k - i if k < 4 else 1
        x = .30 - .62 + .31 * (4 - i - (ease(seg(f, .7, 1)) if i < 3 else 0))
        r.location = (x + .09 * math.sin(20 * t), 1.95, 1.36 + .15 * math.sin(2 * PI * min(1, f / .7)))
        r.rotation_euler.y = .4 * math.sin(20 * t)
        for j, o in enumerate(N):
            g = 1 - seg(k, 4 - j + .1, 4 - j + .65) if j else 1
            o.scale = (g + .001, g + .001, 1)
        s = math.sin(20 * t)
        j = (q[:, 0] + .9 * t) % 1
        D.set(np.column_stack([r.location.x + .15 * (q[:, 1] - .5), np.full(26, 1.90), 1.30 - .9 * j * j]), .010 * (k < 4))
        bu(T, t, lt, b, x - .80, 1.50, PI - 1.10 if False else 1.05, look=(.7, .5), wide=.5, brow=-.7, tilt=.06 * s, arms=(1.4, 2.35 + .15 * s), blink=lt - 1.1)
        dolly(u, (-.95, -1.25, 1.25), (-.05, -1.05, 1.35), (.05, 1.9, 1.20), (.02, 1.9, 1.24), 21, (.05, -.05))
        return {}
    return anim


def s_biglie(S, T):
    """The biggest lie was on the board: Ziad puts the Golden Fish on top of the blackboard; the board gets eyes, red cheeks of shame, and lowers its wooden shoulders."""
    c = U.Cafe("stage", 1.)
    e = U.board((.28, 2.0, 0), 1.7, 1.0)
    E = []
    for q in (-1, 1):
        y = K.empty("bye", (q * .26, -.05, 1.48), e)
        ball(O.IVOR(), y, s=(.13, .06, .16))
        E.append((y, ball(O.INK(), y, (0, -.05, 0), (.055, .022, .065))))
        ball(K.pbr("r_chk2", (.55, .10, .03), .9), e, (q * .52, -.022, 1.22), (.12, .012, .075))
    mo = U.Chalk(np.array([(.17 * math.cos(a), 1.10 + .07 * math.sin(a)) for a in np.linspace(.15 * PI, .85 * PI, 40)]), e, .012, -.026)
    mo.set(1)
    g = U.Fish(.78, (.28, 1.95, 1.0), base=False)
    z = U.ziad((-.98, 1.60, 0), .55)

    def anim(t, lt, u):
        c.set(t)
        k = ease(seg(u, .12, .45))
        s = ease(seg(u, .55, .8))
        e.scale.z = 1 - .10 * s
        e.rotation_euler.x = .05 * s
        for i, (y, p) in enumerate(E):
            p.location = (lerp(-.05, .0, k) + .02 * math.sin(3 * t), -.05, lerp(.06, -.07, s))
            y.scale.z = .08 if (lt % 2.2) < .13 else 1 - .35 * s
        g.E.location = (lerp(-.60, .28, k), 1.60 + .36 * k, lerp(1.35, 2.23, k) + .12 * math.sin(PI * k) - .19 * s)
        g.set(t, .5, (0, -.5 * s))
        zi(T, t, z, (.42, -.30, lerp(1.38, 1.62, k), 0, .3), RR, 1, yaw=.35, pitch=-.10, brows=.5, blink=lt - 1.2)
        dolly(u, (-1.05, -1.45, 1.35), (.10, -1.35, 1.45), (-.10, 1.8, 1.35), (.08, 1.8, 1.42), 22, (-.05, .05))
        return {}
    return anim
