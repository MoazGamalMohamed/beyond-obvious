"""FILM 3, scene 11: the culprit is the customer.

Lines: 0 B the customer! Saturn! | 1 Z when the moon comes near Saturn the cracks are pressed shut | 2 Z and when it goes far they open, and the water bursts out | 3 B like an orange! |
4 Z and all this squeezing warms the moon from the inside, so the sea does not freeze | 5 B hello? Saturn? it was YOU who broke the tap! | 6 Z what did he say? | 7 B he says he was hugging it |
8 Z he hugs it with gravity, for a very long time | 9 B and did he say sorry? | 10 Z he cannot let it go. if he did, the moon would be lost in the dark | 11 B he squeezes it because he loves it. like my grandmother! |
12 Z you have no grandmother | 13 B I shall double the bill
"""
import math
import random

try:
    import bpy
    import numpy as np
    import cast as C
    import f214_moon as M14
    import kit as K
    import sea5 as Z5
    import space3 as S3
    import vents as V
    from f302_client import Client
    from f303_powder import field, pair
    from f306_ring import space, plume
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(1, 2, "Hedman 2013, Nature"), (4, 4, "NASA")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_him)), dict(t0=w(1) - .3, f=live(s_near)), dict(t0=w(1, 5) - .3, f=live(s_shut)), dict(t0=w(2) - .3, f=live(s_far)), dict(t0=w(2, 2) - .3, f=live(s_open)),
            dict(t0=w(3) - .3, f=live(s_orange)), dict(t0=w(4) - .3, f=live(s_rub)), dict(t0=w(4, 3) - .3, f=live(s_warm)), dict(t0=w(5) - .3, f=live(s_hello)), dict(t0=w(6) - .3, f=live(s_what)),
            dict(t0=w(7) - .3, f=live(s_hug)), dict(t0=w(8) - .3, f=live(s_sheet)), dict(t0=w(9) - .3, f=live(s_sorry)), dict(t0=w(10) - .3, f=live(s_hold)), dict(t0=w(10, 4) - .3, f=live(s_dark)),
            dict(t0=w(11) - .3, f=live(s_love)), dict(t0=w(11, 3) - .2, f=live(s_gran)), dict(t0=w(12) - .3, f=live(s_none)), dict(t0=w(13) - .3, f=live(s_bill))]


def gloves(s=1.):
    """Two fat cartoon gloves of Saturn's gold. Returns [(root, fingers)] left, right; palms face each other."""
    m = K.pbr("gv", (1, .62, .22), .45, coat=.5, sss=.2)
    G = []
    for q in (-1, 1):
        E = K.empty("glv")
        K.prim("uv_sphere", "g0", m, E, scale=(.16 * s, .22 * s, .24 * s), segments=56, ring_count=36)
        for i in range(3):
            K.tube("g1", [(0, -.06 * s, (.14 - .13 * i) * s), (-q * .10 * s, -.30 * s, (.18 - .15 * i) * s), (-q * .26 * s, -.36 * s, (.16 - .14 * i) * s)], .078 * s, m, E, (1.1, 1, .8))
            K.prim("uv_sphere", "g2", m, E, loc=(-q * .26 * s, -.36 * s, (.16 - .14 * i) * s), scale=(.066 * s,) * 3, segments=28, ring_count=18)
        K.tube("g3", [(0, .02 * s, .18 * s), (-q * .16 * s, -.06 * s, .34 * s), (-q * .27 * s, -.10 * s, .34 * s)], .080 * s, m, E, (1.1, 1, .8))
        K.prim("torus", "g4", K.pbr("gc", (.95, .93, .88), .5), E, loc=(q * .10 * s, .12 * s, -.10 * s), rot=(1.0, q * .5, 0), major_radius=.15 * s, minor_radius=.055 * s, major_segments=60)
        G.append(E)
    return G


def s_him(S, T):
    """He points with the whole of himself. The one he points at looks the other way."""
    space()
    c = Client(3.0, (1.6, 7, 2.3), .26)
    g, h = S3.snow(91., amp=.5, size=(40, 24))
    b = S3.burghi()
    b.location, b.rotation_euler = (-.75, -.4, h(-.75, -.4)), (0, 0, 1.2)
    S3.lights(1., (-.4, 0, 1.2))
    K.light("AREA", (-3, -1, 6), 900, (1, .93, .82), 3, (1.6, 7, 2.3))

    def anim(t, lt, u):
        k = ease(seg(lt, .1, .35))
        b.rotation_euler = (0, .10 * k, lerp(.2, 1.25, k))
        C.act(t, T.amp(t, "B"), look=(.3, .6), wide=.5, brow=-.8, arms=(.2, lerp(.2, 2.0, k)), nod=-.12, shake=.3, blink=9)
        q = ease(seg(lt, .6, 1.0))
        c.pose(t, (lerp(-.6, .95, q), lerp(-.2, .8, q)), .4 * (1 - q), .3 * (1 - q), blink=lt - 1.3)
        c.root.rotation_euler.z = .12 * q
        cam((lerp(-2.6, -.2, ease(u)), lerp(-4.4, -5.0, u), lerp(1.0, 1.4, u)), (.35, 1, lerp(1.4, 1.75, u)), 27, roll=lerp(-.12, .08, u))
        return {}
    return anim


def orbit(S, T, a0, a1, power):
    """The moon on its egg-shaped track round the golden giant."""
    space()
    R = K.empty("sat")
    M14.saturn(R, 1.35)
    R.rotation_euler = (0, .12, 0)
    A, B, cx = 5.2, 4.0, 1.5
    P = lambda a: Vector((cx + A * math.cos(a), B * math.sin(a), 0))
    K.tube("trk", [P(2 * PI * i / 160) for i in range(161)], .018, K.pbr("tk", (.3, .75, 1), .4, emit=(.15, .55, 1), es=2.2))
    M = K.empty("mn")
    M14.moon(M, .46, face=False)
    e = Z5.eyes(M, .15 * .46, .24 * .46, -.92 * .46, .22 * .46)
    J = plume(M, 5000, 2.6, .62, .46, es=1.5)
    K.light("SUN", (0, 0, 0), 3.4, (1, .95, .86), .02, (.35, .85, -.4))
    M14.matte()

    def anim(t, lt, u):
        a = lerp(a0, a1, ease(u))
        M.location = P(a)
        d = seg(M.location.length, 3.7, 6.4)
        k = lerp(.12, 1.0, d) * power
        J(t, max(.05, k), .006 + .022 * k)
        s = 1 - .10 * (1 - d)
        M.scale = (s, s, 1 + .14 * (1 - d))
        Z5.look(e, 0, 0, .15 * .46, lt - .8, lerp(.6, -.1, d))
        p = M.location
        c = Vector((p.x * .55, p.y * .5 - 9.4, 3.4))
        cam((c.x + lerp(-1., 1., u), c.y, c.z), (p.x * .55, p.y * .6, -.25), 27, roll=lerp(.12, -.10, u))
        return {}
    return anim


def s_near(S, T):
    """Near him: the moon goes thin, its eyes go wide, its plume is a thread."""
    return orbit(S, T, 2.25, 3.75, 1.)


def s_far(S, T):
    """Far from him: a long breath out."""
    return orbit(S, T, -1.15, -.35, 1.)


def jaws(k_of):
    """The crack from the side, cut open like a cake: two cliffs of ice, blue water between."""
    K.world((.010, .012, .040), 1)
    M14.stars()
    V.glow("w1", (.40, .08, .70), .30, (0, 24, 7), (20, 2, 8))
    ic = K.pbr("ic", (.38, .72, .92), .16, coat=.8, sss=.35, bump=.4, bscale=2.2, col2=(.78, .93, 1), cscale=1.2)
    sn = K.pbr("sn", S3.SNOW, .55, bump=.2, bscale=20, sss=.15)
    SD = []
    n, m = 60, 70
    for s in (-1, 1):
        E = K.empty("side")
        v = []
        for j in range(m):
            z = 1.6 - 5.4 * j / (m - 1)
            for i in range(n):
                q = i / (n - 1)
                x = s * (.02 + 5.5 * q ** 1.4) + s * (.22 * K.fbm(z * 1.4, 1, 3, 5) * (1 - q)) + .16 * K.fbm(z * 1.4, 7, 3, 5) * (1 - q)
                v.append((x, .12 * K.fbm(x * 1.2, z * 1.2, 5 + s, 5), z + (.14 * K.fbm(x * .8, 2, 1, 4) if j == 0 else 0)))
        o = K.mesh("cl", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], ic, E)
        t_ = []
        k = 40
        for j in range(k):
            y = 9. * j / (k - 1)
            for i in range(n):
                p = v[i]
                q = i / (n - 1)
                t_.append((p[0] + .3 * K.fbm(y * .6, 3, s, 3) * (1 - q) * min(1, y), y, p[2] + .25 * K.fbm(p[0] * .5, y * .5, 9, 4) * min(1, y)))
        K.mesh("tp", t_, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(k - 1) for i in range(n - 1)], sn, E)
        SD.append((E, s))
    K.prim("cube", "bk", K.pbr("bkw", (.02, .30, .62), .1, coat=1., emit=(.02, .40, .85), es=.9), None, loc=(0, 1.0, -1.9), scale=(2.6, .02, 3.1), size=2)
    J = S3.Jets(5200, [(x, .5, 1.2) for x in (-.18, 0, .18)], h=7.5, size=.040, r0=.10, r1=1.5, glow_=0)
    J2 = S3.Jets(1500, [(x, .55, -4.4) for x in (-.15, 0, .15)], h=5.4, size=.032, r0=.12, r1=.24, seed=4, glow_=0)
    K.light("AREA", (-4, -6, 5), 700, (1, .95, .88), 3, (0, 0, .3))
    K.light("AREA", (4, -4, -2), 240, (.45, .3, 1), 3, (0, 0, -1))
    ar = K.pbr("arw", (1, .55, .08), .35, coat=.6, emit=(1, .40, .03), es=.9)
    AR = []
    for s in (-1, 1):
        E = K.empty("arr")
        p = [(-.55, .11), (.05, .11), (.05, .27), (.50, 0), (.05, -.27), (.05, -.11), (-.55, -.11)]
        o = K.mesh("ar", [(x, 0, z) for x, z in p], [tuple(range(7))], ar, E, smooth=False)
        o.modifiers.new("s", "SOLIDIFY").thickness = .12
        o.modifiers.new("b", "BEVEL").width = .02
        AR.append((E, s))

    def pose(t, gap, power, dirn):
        """gap: half width of the crack; dirn: +1 arrows press, -1 arrows pull."""
        for E, s in SD:
            E.location.x = s * gap
        J.move(t, max(.02, power), 1.3)
        J.o.hide_render = power < .03
        J2.move(t, 1., 1.1)
        J2.o.hide_render = gap < .10
        for E, s in AR:
            w_ = .12 * math.sin(t * 8)
            E.location = (s * (gap + 1.55 + (w_ if dirn > 0 else -w_)), -.35, -.55)
            E.rotation_euler = (0, 0 if (s < 0) == (dirn > 0) else PI, 0)
    return pose


def s_shut(S, T):
    """Two cliffs of ice are pushed together, and the fountain is cut like a thread."""
    pose = jaws(None)
    d = T.we(1) - T.w(1, 5) + .2

    def anim(t, lt, u):
        k = ease(seg(lt, .1, d))
        pose(t, lerp(.42, -.02, k), lerp(.8, 0, k), 1)
        j = .02 * math.sin(t * 60) * seg(k, .8, 1.)
        cam((lerp(-2.6, 1.0, ease(u)) + j, lerp(-7.2, -6.0, u), lerp(1.8, .8, u)), (0, 0, lerp(.5, .1, u)), 27, roll=lerp(.12, -.08, u))
        return {}
    return anim


def s_open(S, T):
    """They let go of each other: the sea jumps out into space."""
    pose = jaws(None)

    def anim(t, lt, u):
        k = ease(seg(lt, .1, .65))
        pose(t, lerp(-.02, .50, k), 1.15 * ease(seg(lt, .3, .9)), -1)
        cam((lerp(2.8, -1.4, ease(u)), lerp(-6.4, -8.0, u), lerp(-.2, 1.8, u)), (0, 0, lerp(.2, 1.7, ease(u))), 26, roll=lerp(-.14, .10, u))
        return {}
    return anim


def s_orange(S, T):
    """He squeezes an orange to demonstrate. The demonstration goes into his eye."""
    g, h, F = field(92., sat=(-15, 50, 13))
    b = S3.burghi()
    b.location = (0, 0, h(0, 0))
    O = K.prim("uv_sphere", "or", K.pbr("orm", (1, .33, .01), .38, coat=.6, bump=.25, bscale=60, sss=.2), None, scale=(.17,) * 3, segments=80, ring_count=56)
    ju = K.pbr("ju", (1, .55, .03), .05, coat=1., emit=(1, .32, .0), es=.5)
    D = [K.prim("uv_sphere", "jd", ju, None, segments=20, ring_count=14) for _ in range(40)]
    r = random.Random(4)
    Q = [(r.uniform(-1, 1), r.random(), r.uniform(-1, 1), r.uniform(.6, 1.3)) for _ in D]
    S3.lights(1., (0, 0, 1.1))
    d = .55

    def anim(t, lt, u):
        F.move(t)
        k = ease(seg(lt, d - .2, d))
        O.location = (.06, -.56, h(0, 0) + .92)
        O.scale = (.17 * (1 - .30 * k), .17, .17 * (1 + .22 * k))
        for o, (a, ph, y, v) in zip(D, Q):
            p = (ph + lt * 1.6) % 1
            q = lt - d
            hit = seg(p, 0, .55)
            o.location = (.06 + .10 * hit + .10 * a * p, -.56 + .12 * hit + .08 * y * p, h(0, 0) + 1.08 + .42 * hit - .5 * max(0, p - .55))
            s = .020 * v * (q > 0) + 1e-4
            o.scale = (s, s, s * 1.5)
        w_ = seg(lt, d + .1, d + .25)
        C.act(t, T.amp(t, "B"), look=(.1, -.5 + .4 * w_), wide=lerp(.5, -.2, w_), brow=lerp(.9, -.9, w_), nod=lerp(.10, -.18, w_), tilt=-.18 * w_, arms=(1.55, 1.55), blink=0.06 if w_ > .5 and lt < d + .9 else 9)
        cam((lerp(-1.2, .8, ease(u)), lerp(-2.7, -2.2, u), lerp(1.5, 1.15, u)), (.03, 0, 1.12), 29, roll=lerp(.11, -.09, u))
        return {}
    return anim


def s_rub(S, T):
    """Ziad rubs his gloves together until they steam."""
    g, h, F = field(93., sat=(16, 50, 13))
    z = S3.ziad((0, 0, h(0, 0)), -.05)
    ho = K.pbr("ho", (1, .45, .08), .5, emit=(1, .28, .03), es=1.8)
    W = [K.tube("wv", [(.05 * math.sin(k * .9), 0, .05 * k) for k in range(9)], .013, ho, None, (.2, 1, 1, .2)) for _ in range(7)]
    L = K.light("POINT", (0, -.62, h(0, 0) + 1.25), 0, (1, .38, .08), .1)
    S3.lights(1., (0, 0, 1.3))

    def anim(t, lt, u):
        F.move(t)
        q = .07 * math.sin(lt * 26)
        hands(z, ((.045, -.50 + q, 1.22, .8, 1.), (-.045, -.50 - q, 1.22, .8, 1.)))
        for i, o in enumerate(W):
            p = (i / 7 + lt * .6) % 1
            o.location = (.16 * math.sin(i * 2.4), -.56, h(0, 0) + 1.34 + .45 * p)
            s = math.sin(PI * p) * seg(lt, .3, .9) + 1e-3
            o.scale = (s, s, s)
        L.data.energy = 26 * seg(lt, .2, 1.2)
        K.face(z, brows=.5, lids=.1, jaw=T.amp(t, "Z"), yaw=.05, pitch=.10, blink=lt - .6)
        S3.wear(z)
        cam((lerp(1.2, -.4, ease(u)), lerp(-2.7, -2.2, u), lerp(1.1, 1.5, u)), (0, 0, 1.42), 29, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_warm(S, T):
    """The moon cut open like a sweet: white shell, blue sea, and a stone heart that glows a little more with every squeeze."""
    space()
    M = K.empty("mn")
    n = 120
    ic, sea = K.pbr("mi2", (.86, .94, 1), .25, coat=.6, sss=.35, bump=.25, bscale=7, col2=(.60, .82, .95), cscale=2.2), K.pbr("mw", (.01, .22, .62), .06, coat=1., emit=(.005, .20, .60), es=.8)
    co = K.pbr("mco", (.30, .10, .04), .8, bump=.7, bscale=4, emit=(1, .20, .02), es=1.)
    hot = [q for q in co.node_tree.nodes if q.type == "BSDF_PRINCIPLED"][0].inputs["Emission Strength"]
    cut = lambda c: not (c.x > 0 and c.y < 0)
    for nm, m, r_ in (("shell", ic, 1.6), ("shin", ic, 1.33), ("sea", sea, 1.31), ("sein", sea, .97)):
        o = K.prim("uv_sphere", nm, m, M, scale=(r_,) * 3, segments=n, ring_count=n // 2)
        K.keep(o, cut)
    K.prim("uv_sphere", "core", co, M, scale=(.95,) * 3, segments=n, ring_count=n // 2)
    for r0, r1, m in ((1.33, 1.6, ic), (.95, 1.33, sea)):
        for ax in (0, 1):
            v = []
            for i in range(n + 1):
                a = PI * i / n
                for r_ in (r0, r1):
                    d = (math.sin(a) * r_, 0, math.cos(a) * r_) if ax == 0 else (0, -math.sin(a) * r_, math.cos(a) * r_)
                    v.append(d)
            K.mesh("face", v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)], m, M, smooth=False)
    P = plume(M, 5000, 2.4, .7, 1.6, es=1.4)
    G = gloves(2.0)
    bb = K.pbr("bbh", (1, .6, .2), .3, emit=(1, .35, .05), es=2.)
    r = random.Random(4)
    BB = [(K.prim("uv_sphere", "bb", bb, M, segments=16, ring_count=12), r.uniform(-1.2, 1.2), r.random(), r.uniform(.012, .03), i % 2) for i in range(40)]
    L = K.light("POINT", (.35, -.35, 0), 60, (1, .35, .08), .3, parent=M)
    K.light("AREA", (-3, -5, 4), 620, (1, .95, .88), 2.4, (0, 0, 0))
    K.light("AREA", (4, -3, 1), 220, (.5, .35, 1), 2.4, (0, 0, 0))

    def anim(t, lt, u):
        q = .5 - .5 * math.cos(lt * 4.4)
        M.scale = (1 - .09 * q, 1, 1 + .06 * q)
        M.rotation_euler = (.12, 0, -PI / 4 + .12 * math.sin(lt * .8) - .15)
        P(t, lerp(1., .35, q), .022)
        for E, s in zip(G, (-1, 1)):
            E.location = (s * lerp(2.35, 1.72, q), -.10, .05)
            E.rotation_euler = (0, 0, s * .15)
        e = lerp(.5, 2.2, u) + .8 * q
        hot.default_value = e
        L.data.energy = 40 * e
        for o, a, ph, s, k in BB:
            p = (ph + lt * .35) % 1
            rr = .98 + .30 * p
            d = Vector((math.cos(a) * rr, -.01, math.sin(a) * rr)) if k else Vector((.01, -math.cos(a) * rr, math.sin(a) * rr))
            o.location = d
            o.scale = (s, s, s)
        cam((lerp(-2.4, 1.6, ease(u)), lerp(-7.6, -6.4, u), lerp(1.8, .7, u)), (0, 0, -.15), 27, roll=lerp(.10, -.10, u))
        return {}
    return anim


def s_hello(S, T):
    """On the telephone, standing on tiptoe to be more important."""
    g, h, F = field(94., sat=(-16, 50, 14))
    b = S3.burghi()
    b.location, b.rotation_euler = (0, 0, h(0, 0)), (0, 0, .15)
    P = S3.phone(None, (.80, -.35, h(.80, -.35)))
    P["root"].scale = (1.9,) * 3
    HS = P["set"]
    HS.parent = None
    HS.scale = (1.5,) * 3
    cd = K.pbr("cd", (.05, .02, .02), .5)
    CB = K.mesh("cable", [(0, 0, 0)] * (140 * 5), [(5 * i + j, 5 * i + (j + 1) % 5, 5 * (i + 1) + (j + 1) % 5, 5 * (i + 1) + j) for i in range(139) for j in range(5)], cd)
    S3.lights(1., (.1, 0, 1.))
    y = T.w(5, 2) - T.w(5) + .3

    def anim(t, lt, u):
        F.move(t)
        k = seg(lt, y - .1, y + .1)
        a = T.amp(t, "B")
        b.location.z = h(0, 0) + .05 * k * abs(math.sin(lt * 11))
        C.act(t, a, look=(.2, lerp(.2, .7, k)), wide=.4, brow=lerp(.6, -1., k), tilt=.10, shake=.7 * k * a, arms=(lerp(.2, 1.9 + .4 * math.sin(lt * 13), k), 1.85), nod=-.06, blink=lt - .9)
        p = Vector((.40, -.26, b.location.z + 1.20))
        HS.location, HS.rotation_euler = p, (.2, 1.25, .5)
        A, Z = p + Vector((.0, 0, -.25)), Vector((.72, -.35, h(.8, -.35) + .20))
        v = []
        for i in range(140):
            q = i / 139
            c = A.lerp(Z, q) + Vector((.05 * math.sin(q * PI), 0, -.22 * math.sin(q * PI)))
            c += Vector((.035 * math.cos(q * 130), .035 * math.sin(q * 130), 0))
            for j in range(5):
                w_ = 2 * PI * j / 5
                v.append((c.x + .009 * math.cos(w_), c.y, c.z + .009 * math.sin(w_)))
        CB.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        CB.data.update()
        cam((lerp(-1.3, 1.0, ease(u)), lerp(-3.2, -2.7, u), lerp(1.2, 1.0, u)), (.18, 0, 1.0), 28, roll=lerp(-.12, .12, u))
        return {}
    return anim


def s_what(S, T):
    """Ziad has put his bowl against the other side of the receiver."""
    g, h, F = field(95., sat=(15, 50, 12))
    z, b = pair(h, .42, -.40, -.35, .30)
    P = S3.phone(None, (0, 0, 0))
    HS = P["set"]
    HS.parent = None
    HS.scale = (1.5,) * 3
    for o in P["root"].children_recursive:
        o.hide_render = True
    S3.lights(1., (0, 0, 1.3))

    def anim(t, lt, u):
        F.move(t)
        hands(z, HANG)
        k = ease(seg(lt, 0, .4))
        z.location.x = lerp(.56, .40, k)
        K.face(z, brows=.8, lids=.3, jaw=T.amp(t, "Z"), yaw=.45, pitch=.08, blink=lt - .7)
        S3.wear(z)
        C.act(t, 0, look=(.2, .5), wide=.2, brow=.2, yaw=.1, tilt=.06, arms=(.2, 1.85), blink=lt - .5)
        HS.location, HS.rotation_euler = (.02, -.28, h(0, 0) + 1.24), (.2, 1.3, .5)
        cam((lerp(-.8, .5, ease(u)), lerp(-2.6, -2.2, u), lerp(1.2, 1.5, u)), (.03, 0, 1.35), 30, roll=lerp(.08, -.08, u))
        return {}
    return anim


def hearts(n, box, seed=2):
    hm = K.pbr("hm", (1, .10, .22), .3, coat=.6, emit=(1, .03, .10), es=.7)
    r = random.Random(seed)
    H = []
    for i in range(n):
        q = K.empty("h", (0, 0, 0))
        for s in (-1, 1):
            K.prim("uv_sphere", "h0", hm, q, loc=(s * .032, 0, .02), rot=(0, s * .7, 0), scale=(.045, .03, .070), segments=24, ring_count=16)
        H.append((q, r.uniform(*box[0]), r.uniform(*box[1]), r.random(), r.uniform(.7, 1.5)))

    def move(t, z0, z1, k=1.):
        for q, x, y, ph, s in H:
            c = (ph + t * .30) % 1
            q.location = (x + .12 * math.sin(t * 2 + ph * 9), y, lerp(z0, z1, c))
            q.scale = (k * s * math.sin(PI * c) + 1e-4,) * 3
            q.rotation_euler = (0, .3 * math.sin(t * 3 + ph * 7), 0)
    return move


def s_hug(S, T):
    """The truth: a gold giant with cheeks like apricots holds a very small moon much too tight."""
    space()
    V.glow("wp", (1, .15, .35), .35, (0, 14, 0), (10, 2, 8))
    c = Client(1.7, (0, 0, .45), .20)
    M = K.empty("mn")
    M14.moon(M, .42)
    e = Z5.eyes(M, .085, .10, -.385, .10)
    G = gloves(1.0)
    ck = K.pbr("ck", (1, .30, .16), .6, sss=.3)
    for s in (-1, 1):
        K.prim("uv_sphere", "ch", ck, c.F, loc=(s * .72, -1.50, .10), rot=(0, 0, s * .45), scale=(.24, .06, .16), segments=40, ring_count=24)
    HH = hearts(14, ((-2.2, 2.2), (-2.4, -1.2)))
    K.light("AREA", (-3, -5, 4), 620, (1, .94, .86), 2.4, (0, 0, .2))
    K.light("AREA", (3.4, -3, 0), 200, (1, .3, .5), 2., (0, 0, 0))

    def anim(t, lt, u):
        q = .5 - .5 * math.cos(lt * 5.5)
        c.pose(t, (0, -.7), -.35, 0, blink=.075 + .001 * math.sin(t) if (lt % 2.2) > .5 else 9)
        c.root.rotation_euler = (0, .06 * math.sin(lt * 2.7), .05 * math.sin(lt * 1.7))
        M.location = (0, -2.15, -.62 + .02 * math.sin(lt * 5))
        M.scale = (1 - .16 * q, 1, 1 + .16 * q)
        Z5.look(e, .5 * math.sin(lt * 4), .3, .085, 9, .3 + .9 * q)
        for E, s in zip(G, (-1, 1)):
            E.location = (s * lerp(.62, .50, q), -1.95, -.62)
            E.rotation_euler = (0, s * -.1, 0)
        HH(t, -1.4, 2.4)
        cam((lerp(1.6, -.9, ease(u)), lerp(-7.4, -6.2, u), lerp(-.3, .5, u)), (0, 0, .15), 28, roll=lerp(.12, -.09, u))
        return {}
    return anim


def s_sheet(S, T):
    """Space as a dark trampoline with bright lines: Saturn makes the hole, and the little one runs round its rim."""
    K.world((.008, .006, .030), 1)
    V.glow("w1", (.40, .08, .70), .30, (-8, 26, 4), (16, 2, 10))
    f = lambda r: -3.4 / (1 + (r / 1.45) ** 1.7)
    ln = [K.pbr("gl%d" % i, c, .4, emit=c, es=1.7) for i, c in enumerate(((.10, .55, 1), (.55, .18, 1)))]
    for i in range(1, 15):
        r_ = .55 * i
        K.tube("gr", [(r_ * math.cos(2 * PI * k / 120), r_ * math.sin(2 * PI * k / 120), f(r_)) for k in range(121)], .012, ln[i % 2])
    for i in range(32):
        a = 2 * PI * i / 32
        K.tube("gs", [(r_ * math.cos(a), r_ * math.sin(a), f(r_)) for r_ in np.linspace(.55, 7.7, 40)], .009, ln[0])
    R = K.empty("sat", (0, 0, f(0) + 1.15))
    M14.saturn(R, .95)
    M = K.empty("mn")
    M14.moon(M, .30, face=True)
    P = K.pbr("tr", (1, .8, .35), .4, emit=(1, .62, .15), es=3.)
    TR = [K.prim("uv_sphere", "tr", P, None, segments=12, ring_count=8) for _ in range(46)]
    K.light("AREA", (-4, -6, 7), 900, (1, .95, .88), 3, (0, 0, -1))
    K.light("AREA", (5, 1, 4), 300, (.5, .3, 1), 3, (0, 0, -1))

    def pt(a, up=.32):
        return Vector((3.0 * math.cos(a), 3.0 * math.sin(a), f(3.0) + up))

    def anim(t, lt, u):
        a = -2.4 + lt * 2.1
        M.location = pt(a)
        M.rotation_euler = (0, .15 * math.sin(t * 9), a + PI)
        for i, o in enumerate(TR):
            o.location = pt(a - .10 - .045 * i, .30)
            o.scale = (.045 * (1 - i / 46),) * 3
        R.rotation_euler = (0, .10, t * .3)
        cam((lerp(-3.4, 2.6, ease(u)), lerp(-9.4, -8.0, u), lerp(3.6, 5.2, u)), (0, 0, -1.25), 27, roll=lerp(-.10, .10, u))
        return {}
    return anim


def s_sorry(S, T):
    """Hand on hip: the lawyer of the moon."""
    g, h, F = field(96., sat=(-15, 50, 12))
    b = S3.burghi()
    b.location, b.rotation_euler = (0, 0, h(0, 0)), (0, 0, -.12)
    S3.lights(1., (0, 0, 1.1))

    def anim(t, lt, u):
        F.move(t)
        C.act(t, T.amp(t, "B"), look=(.35, .2), wide=.1, brow=-.55, tilt=-.14, nod=.04, yaw=.08 * math.sin(lt * 5), arms=(.75, .2 + .9 * abs(math.sin(lt * 5))), blink=lt - .6)
        cam((lerp(.9, -.5, ease(u)), lerp(-2.4, -1.9, u), lerp(.95, 1.2, u)), (0, 0, 1.12), 30, roll=lerp(-.08, .09, u))
        return {}
    return anim


def s_hold(S, T):
    """He opens one glove, just a crack, to try. And closes it at once."""
    space()
    c = Client(1.7, (0, 1.2, .9), .24)
    M = K.empty("mn")
    M14.moon(M, .42)
    e = Z5.eyes(M, .085, .10, -.385, .10)
    G = gloves(1.0)
    K.light("AREA", (-3, -5, 4), 620, (1, .94, .86), 2.4, (0, 0, .2))
    K.light("AREA", (3.4, -3, 0), 160, (.4, .35, 1), 2., (0, 0, 0))
    d = max(1.0, T.w(10, 4) - T.w(10))

    def anim(t, lt, u):
        k = math.sin(PI * seg(lt, .15, d * .85))
        c.pose(t, (0, -.8), lerp(.1, .8, k), -.2, blink=lt - .3)
        M.location = (.9 * k * .6, -1.4 - .5 * k, -.65 + .75 * k)
        M.rotation_euler = (0, 0, .5 * k)
        Z5.look(e, .5 * k, .5 * k, .085, 9, .2 + .5 * k)
        for E, s in zip(G, (-1, 1)):
            E.location = (s * .55 + .2 * k + (.55 * k if s > 0 else 0), -1.25, -.65 + (.10 - .35 * k if s > 0 else 0))
            E.rotation_euler = (0, .7 * k if s > 0 else 0, 0)
        cam((lerp(-1.5, .9, ease(u)), lerp(-6.2, -5.4, u), lerp(1.0, .1, u)), (0, 0, .05), 28, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_dark(S, T):
    """What would happen: a white dot with eyes that gets smaller, and smaller, in a very large black."""
    K.world((.004, .003, .012), 1)
    M14.stars(260)
    M = K.empty("mn")
    M14.moon(M, .8)
    e = Z5.eyes(M, .15, .20, -.735, .18)
    lp = K.prim("uv_sphere", "tear", K.pbr("wt", (.30, .78, 1), .03, coat=1., emit=(.05, .4, .7), es=.9), M, segments=24, ring_count=16)
    K.light("SUN", (0, 0, 0), 2.0, (.75, .85, 1), .02, (.8, .6, -.3))
    K.light("AREA", (4, 6, 0), 200, (1, .62, .2), 2, (0, 0, 0))

    def anim(t, lt, u):
        k = ease(u)
        M.location = (lerp(-.2, 2.1, k), lerp(0, 17, k * k), lerp(0, 1.6, k))
        M.rotation_euler = (.1 * math.sin(lt), .3 * u, -.4 * k + .12)
        Z5.look(e, -.3, -.2, .15, lt - .7, .5)
        q = (lt * .7) % 1
        lp.location = (-.22, -.80, .02 - .45 * q)
        lp.scale = (.035, .03, .05)
        cam((lerp(-1.0, .5, u), lerp(-4.2, -4.6, u), lerp(.6, .1, u)), (lerp(-.1, .5, k), 4, lerp(0, .5, k)), 27, roll=lerp(.10, -.14, u))
        return {}
    return anim


def s_love(S, T):
    """The penny drops, softly. He puts a claw on the place where his heart would be."""
    g, h, F = field(97., sat=(16, 50, 14))
    b = S3.burghi()
    b.location = (0, 0, h(0, 0))
    S3.lights(1., (0, 0, 1.1))
    K.light("AREA", (1.5, -2, .5), 60, (1, .35, .4), 1, (0, 0, 1))
    HH = hearts(6, ((-.7, .7), (-.2, .5)), 5)

    def anim(t, lt, u):
        F.move(t)
        k = ease(seg(lt, .3, .8))
        C.act(t, T.amp(t, "B"), look=(.1, .6 * k), wide=lerp(.1, .5, k), brow=.8 * k, tilt=.20 * k, nod=-.06, arms=(.2, lerp(.2, 1.15, k)), blink=lt - .5)
        HH(t, h(0, 0) + .9, h(0, 0) + 2.2, k * .7)
        cam((lerp(-1.0, .4, ease(u)), lerp(-2.5, -1.9, u), lerp(1.0, 1.2, u)), (0, 0, 1.12), 30, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_gran(S, T):
    """A kitchen on the wall of his memory: a great brass screw in a grey shawl squeezes a very small robot. His eyes pop."""
    import f304_jump as F4
    K.world((.32, .12, .05), 1)
    V.glow("wm", (1, .55, .22), .55, (0, 5, 1.4), (6, 1, 4))
    wl = K.pbr("wl", (.85, .52, .26), .8)
    K.prim("cube", "wl", wl, None, loc=(0, 2.4, 2), scale=(6, .05, 4), size=2)
    r = random.Random(3)
    for i in range(9):
        for j in range(5):
            K.prim("uv_sphere", "fl", K.pbr("flw", (.95, .80, .55), .7), None, loc=(-3.4 + .85 * i + .4 * (j % 2), 2.33, .3 + .8 * j), scale=(.09, .02, .09), segments=20, ring_count=12)
    K.prim("cube", "ft", K.pbr("ft", (.35, .12, .05), .4, coat=.6), None, loc=(0, 0, -.05), scale=(6, 5, .05), size=2)
    E, e = F4.screw(None, 1.65)
    sh = K.pbr("shw", (.42, .44, .55), .9, bump=.6, bscale=40)
    sp = K.prim("cone", "sh", sh, E, loc=(0, .02, .80), radius1=.46, radius2=.24, depth=.55, vertices=72)
    gl = K.pbr("spc", (.75, .55, .12), .2, 1.)
    for s in (-1, 1):
        K.prim("torus", "sg", gl, E, loc=(s * .13, -.47, 1.32), rot=(PI / 2, 0, 0), major_radius=.115, minor_radius=.010, major_segments=60)
    b = C.robot() if False else S3.burghi()
    b.scale = (.62,) * 3
    A = []
    br = K.pbr("mb", (.95, .58, .16), .25, .85, coat=.4)
    for s in (-1, 1):
        o = K.mesh("arm", [(0, 0, 0)] * (24 * 14), [(14 * i + j, 14 * i + (j + 1) % 14, 14 * (i + 1) + (j + 1) % 14, 14 * (i + 1) + j) for i in range(23) for j in range(14)], sh)
        hd = K.prim("uv_sphere", "hd", br, None, scale=(.12, .10, .12), segments=36, ring_count=24)
        A.append((o, hd, s))
    HH = hearts(9, ((-1.4, 1.4), (-1.6, -.9)), 7)
    K.light("AREA", (-2.4, -4, 4), 420, (1, .90, .75), 2, (0, 0, 1.3))
    K.light("AREA", (2.8, -2, 1.5), 130, (1, .45, .2), 1.5, (0, 0, 1.3))

    def anim(t, lt, u):
        q = .5 - .5 * math.cos(lt * 9)
        E.location = (0, .15, 0)
        E.rotation_euler = (.05, .07 * math.sin(lt * 4.5), 0)
        Z5.look(e, .1, -.5, .10, .075 if (lt % 1.2) > .35 else 9, 0)
        b.location = (0, -.86, .32 + .05 * q)
        b.rotation_euler = (0, .10 * math.sin(lt * 4.5), 0)
        b.scale = (.62 * (1 - .15 * q), .62, .62 * (1 + .12 * q))
        C.act(t, T.amp(t, "B"), look=(.4 * math.sin(lt * 8), .4), wide=1.2, brow=-.7, arms=(-.6, -.6), blink=9)
        for o, hd, s in A:
            P = [Vector((s * .62, .15, 1.50)), Vector((s * (1.02 - .12 * q), -.45, 1.15)), Vector((s * (.62 - .10 * q), -1.20, .88)), Vector((s * .08, -1.28, .80))]
            v = []
            for i in range(24):
                w_ = i / 23
                a, bb, c = [P[k].lerp(P[k + 1], w_) for k in range(3)]
                d, f = a.lerp(bb, w_), bb.lerp(c, w_)
                p = d.lerp(f, w_)
                tn = (f - d).normalized()
                n1 = tn.cross(Vector((0, 0, 1))).normalized()
                n2 = tn.cross(n1)
                for j in range(14):
                    an = 2 * PI * j / 14
                    v.append(p + (n1 * math.cos(an) + n2 * math.sin(an)) * lerp(.15, .11, w_))
            o.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
            o.data.update()
            hd.location = P[3]
        HH(t, .6, 3.0)
        cam((lerp(1.4, -.8, ease(u)), lerp(-5.8, -4.9, u), lerp(1.2, 1.7, u)), (0, 0, 1.40), 28, roll=lerp(.12, -.09, u))
        return {}
    return anim


def s_none(S, T):
    """Three words. He is nearly sorry about them."""
    g, h, F = field(98., sat=(-15, 50, 12))
    z = S3.ziad((0, 0, h(0, 0)), .1)
    S3.lights(1., (0, 0, 1.4))

    def anim(t, lt, u):
        F.move(t)
        hands(z, HANG)
        K.face(z, brows=.25, lids=-.3, jaw=T.amp(t, "Z"), pitch=.05, yaw=lerp(-.25, .05, ease(seg(lt, .1, .5))), blink=lt - .8)
        S3.wear(z)
        cam((lerp(-.6, .25, ease(u)), lerp(-2.0, -1.5, u), lerp(1.50, 1.60, u)), (0, 0, h(0, 0) + 1.58), 32, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_bill(S, T):
    """The bill leaves his claws, runs down the hill, over a drift, and on towards the horizon."""
    g, h, F = field(99., sat=(17, 60, 16), blocks=10)
    b = S3.burghi()
    b.location, b.rotation_euler = (-.9, 0, h(-.9, 0)), (0, 0, .7)
    n = 160
    pp = K.pbr("pp", (.95, .93, .85), .8)
    L = K.mesh("bill", [(0, 0, 0)] * (2 * n), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], pp)
    L.modifiers.new("s", "SOLIDIFY").thickness = .006
    ik = K.pbr("ink", (.10, .10, .14), .8)
    BK = [K.prim("cube", "bk", ik, None, scale=(.001, .001, .001), size=2) for _ in range(46)]
    PN = K.prim("cylinder", "pn", K.pbr("pny", (1, .62, .04), .4), None, radius=.016, depth=.30, vertices=6)
    S3.lights(1.1, (0, 0, .9))

    def path(q):
        x = -.42 + 4.6 * q
        y = -.42 + .5 * math.sin(q * 5) + 3.2 * q * q
        g_ = h(x, y) + .02
        a = seg(q, 0, .09)
        return Vector((x, y, lerp(h(-.9, 0) + 1.0, g_, a ** .6) + .05 * abs(math.sin(q * 30)) * (q > .1)))

    def anim(t, lt, u):
        F.move(t)
        m = ease(seg(lt, .05, 1.25))
        v = []
        for i in range(n):
            q = i / (n - 1) * max(.03, m)
            p, p2 = path(q), path(q + .01)
            d = Vector((p2.x - p.x, p2.y - p.y, 0)).normalized()
            s = Vector((-d.y, d.x, 0)) * .13
            v += [p + s, p - s]
        L.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        L.data.update()
        for i, o in enumerate(BK):
            q = .10 + .88 * i / len(BK)
            if q > m:
                o.hide_render = True
                continue
            o.hide_render = False
            p, p2 = path(q), path(q + .01)
            o.location = p + Vector((0, 0, .012))
            o.rotation_euler = (0, -math.atan2(p2.z - p.z, math.hypot(p2.x - p.x, p2.y - p.y)), math.atan2(p2.y - p.y, p2.x - p.x))
            o.scale = (.010, (.10, .07, .09, .05)[i % 4], .002)
        C.act(t, T.amp(t, "B"), look=(.4, -.5), brow=.8, wide=.1, nod=.10, tilt=.06, arms=(1.0, 1.5 + .2 * math.sin(lt * 24)), blink=lt - 1.)
        PN.location, PN.rotation_euler = (-.42 + .03 * math.sin(lt * 24), -.45, h(-.9, 0) + 1.10), (.4, .5, 0)
        cam((lerp(-2.4, 1.4, ease(u)), lerp(-4.2, -5.6, u), lerp(1.4, 2.1, u)), (lerp(-.6, .5, u), .2, .85), 26, roll=lerp(-.09, .08, u))
        return {}
    return anim
