"""FILM 32, scene 5: the late runners.

Lines: 0 Z every earthquake sends waves that run through the inside of the Earth | 1 B like letter carriers! | 2 Z yes, and each of them has an appointment | 3 B and these here? why did they come late? | 4 Z because they passed something heavy that slowed them down | 5 B something that stops everybody who passes... like my aunt! | 6 Z they found two. one under Africa, and one under the Pacific! | 7 B two?! does the Moon have two mothers? | 8 Z no. perhaps one mother... who became two halves"""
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
    import theia as H
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "National Geographic"), (4, 4, "Caltech"), (6, 6, "Caltech")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_start)), dict(t0=g(0, .45), f=live(s_through)), dict(t0=w(1) - .3, f=live(s_mail)), dict(t0=w(2) - .3, f=live(s_clock)),
            dict(t0=w(3) - .3, f=live(s_late)), dict(t0=w(4) - .3, f=live(s_mud)), dict(t0=w(5) - .3, f=live(s_aunt)), dict(t0=w(6) - .3, f=live(s_two)),
            dict(t0=w(7) - .3, f=live(s_moms)), dict(t0=w(8) - .3, f=live(s_half))]


def track(k=1.):
    """The inside of the Earth as a running track: honey coloured lanes that bend away into the dark, layers behind them."""
    H.under((.050, .024, .010))
    n, m = 160, 60
    x, y = np.meshgrid(np.linspace(-9, 9, n), np.linspace(-3, 24, m))
    o = K.mesh("trk", np.stack([x, y, -.012 * y ** 2 * .5 + .05 * CO.noise(.8 * x, .8 * y, 2) * (np.abs(x) > 2.2)], -1).reshape(-1, 3), OK.grid(n, m), H.CE.vcol("t_trk", .85, 1.1, 6), None)
    f = CO.noise(.5 * x, .3 * y, 3)
    c = np.array((.36, .125, .022)) * (1 + .35 * f)[..., None]
    H.CE.paint(o, np.clip(c, .004, 1).reshape(-1, 3))
    for i in range(5):
        X = -2.2 + 1.1 * i
        K.tube("lan", [(X, y_, -.006 * y_ ** 2 + .012) for y_ in np.linspace(-3, 24, 16)], .022, U.CREAM())
    for i in range(5):                                                # hanging rock arches
        yy = 6 + 4.2 * i
        a = np.linspace(0, PI, 24)
        K.tube("arc", [((4.4 + .3 * math.sin(5 * q)) * math.cos(q), yy, -.006 * yy * yy - .2 + (3.4 + .25 * math.sin(7 * q)) * math.sin(q)) for q in a], .55, H.GARNET() if i % 2 else K.pbr("t_arc", (.30, .10, .022), .85, bump=1.3, bscale=2.6, col2=(.42, .17, .040), cscale=.9))
    K.light("AREA", (-2.4, -2.0, 3.0), 290 * k, (1, .80, .50), 1.4, (0, 2, .6)).visible_glossy = False
    K.light("AREA", (2.6, .4, 2.0), 120 * k, (.52, .92, .76), 1.4, (0, 2, .6)).visible_glossy = False
    K.light("POINT", (0, 15, 1.6), 800 * k, (1, .55, .16), 1.).visible_glossy = False


def s_start(S, T):
    """Every earthquake: a starting hall under the ground: a rock slips with a jolt (the starting shot); a row of runners with lamps, caps and letter bags jumps off towards us."""
    track()
    r = [H.Runner(.95, i) for i in range(5)]
    a = box(H.GARNET(), None, (-2.4, 6.4, 1.0), (3.4, 1.2, 2.4), (0, .12, 0), bevel=.05)
    b = box(H.GARNET(), None, (2.4, 6.4, 1.0), (3.4, 1.2, 2.4), (0, .12, 0), bevel=.05)

    def anim(t, lt, u):
        k = seg(u, .22, .27)
        s = .05 * math.exp(-5 * max(0, u - .22) * 3) * (u > .22)
        a.location.z, b.location.z = 1.0 + .26 * k, 1.0 - .22 * k
        for i, q in enumerate(r):
            v = seg(u, .28 + .02 * ((i * 2) % 3), 1.05) ** 1.5
            q.set(t + .1 * i, (-1.5 + .75 * i, lerp(3.6, .1, v), -.006 * lerp(3.6, .1, v) ** 2 + .02), seg(u, .26, .3), 0, (0, .1), 0, (lt + .4 * i) % 2.2, 1. + .2 * (u > .22))
        cam((lerp(.8, -.2, u) + s * math.sin(50 * t), -2.4, lerp(1.5, .8, u) + s * math.sin(43 * t)), (0, 3, .65), 21, roll=.05 - .10 * u)
        return {}
    return anim


def s_through(S, T):
    """Through the inside of the Earth: the cut-open Earth: rays with little lamps run from one point on the rim fan-wise through the honey, bend, come out on the other side."""
    P.air("spc32", 1.)
    O.stars(500, big=2.4)(0)
    E, _ = H.cutaway((0, 6, 1.2), 2.2, lumps=False)
    st = ball(glow("t_st", (1, .30, .03), 4.), E, (0, -2.12, 1.86), .07)
    rs = [ring(glow("t_st", (1, .30, .03), 4.), E, (0, -2.12, 1.86), 1, .010, (PI / 2, 0, 0)) for _ in range(3)]
    A_ = np.linspace(-1.12, 1.12, 11)
    n = 24
    D = W.Dots(11 * n, (1, .74, .28), 4.5, "ray", E)

    def path(a, s):
        c = 2 * 1.86 * math.cos(a) * s
        x, z = c * math.sin(a), 1.86 - c * math.cos(a)
        b = .22 * math.sin(PI * s) * (1 if a >= 0 else -1) * math.sin(min(1.2, abs(2.2 * a)))
        return x + b * math.cos(a), z + b * abs(math.sin(a)) * .4

    def anim(t, lt, u):
        for i, r in enumerate(rs):
            v = (1.4 * t + i / 3) % 1
            r.scale = (.05 + .5 * v,) * 3
        P_, R = [], []
        for i, a in enumerate(A_):
            hd = 1.35 * ease(u) / (.55 + .45 * math.cos(a))
            for j in range(n):
                s = min(1, hd) - .022 * j
                x, z = path(a, max(0, s))
                P_.append((x, -2.15, z))
                R.append((.042 if j == 0 else .020 * (1 - j / n)) * (s > 0))
        D.set(np.array(P_), np.array(R))
        dolly(u, (-1.2, -2.3, 2.0), (.6, -1.6, 1.1), (0, 6, 1.2), (0, 6, 1.2), 22, (-.08, .06))
        return {}
    return anim


def s_mail(S, T):
    """Like letter carriers! Burghi stands at the rim of the track with a letterbox on a stick; every runner throws a letter in as it dashes past; one hits his face."""
    track()
    r = [H.Runner(.85, i) for i in range(4)]
    b = H.burghi()
    P_ = K.empty("mlb", (.10, 2.35, 0))
    K.tube("mlb", [(0, 0, 0), (0, 0, .82)], .035, O.WOOD(1), P_)
    box(U.TERRA(), P_, (0, 0, 1.0), (.36, .30, .40), bevel=.04)
    box(O.INK(), P_, (0, -.155, 1.08), (.24, .01, .045), bevel=0)
    L = [box(U.CREAM(), None, (0, 0, 0), (.20, .012, .13), bevel=0) for _ in range(4)]

    def anim(t, lt, u):
        for i, q in enumerate(r):
            v = 1.55 * u + .25 * (3 - i) - .55
            x = lerp(-3.2, 3.4, v)
            q.set(t + .13 * i, (x, 1.45, 0), 1, 0, (.4, .1), PI / 2 - .35, 9, 1.1)
            k = seg(x, -.6, .1)
            tgt = (-.52, 2.02, 1.02) if i == 1 else (.10, 2.17, 1.09)
            L[i].location = (lerp(-.55, tgt[0], k), lerp(1.40, tgt[1], k), lerp(.55, tgt[2], k) + .30 * math.sin(PI * k)) if 0 < k < 1 or (i == 1 and x < 1.4 and k >= 1) else (0, 0, -3)
            L[i].rotation_euler = (0, 9 * k * (k < 1), 0)
        bu(T, t, lt, b, -.52, 2.30, .15, look=(.6 * math.sin(3 * t), -.2), wide=.8, brow=.6, tilt=.08 * math.sin(4 * t), arms=(2.4, 1.5), blink=lt - .6)
        dolly(u, (.65, -1.55, 1.05), (.05, -1.65, 1.15), (.0, 2, .88), (-.05, 2, .90), 21, (.05, -.05))
        return {}
    return anim


def s_clock(S, T):
    """Each has an appointment: the finish: a ribbon under a big station clock; runners come in, ding, ding, on the second; Ziad with a stop watch nods."""
    track(.9)
    r = [H.Runner(.80, i) for i in range(4)]
    z = H.ziad((-1.35, 2.2, 0), .7)
    for x in (-.72, 1.75):
        K.tube("gat", [(x, 3.0, 0), (x, 3.0, 2.05)], .05, O.WOOD(1))
    K.tube("gat", [(-.80, 3.0, 2.05), (.5, 3.0, 2.12), (1.83, 3.0, 2.05)], .05, O.WOOD(1))
    D = K.empty("clk", (.52, 2.9, 1.92))
    cyl(U.CREAM(), D, (0, 0, 0), .33, .10, (PI / 2, 0, 0))
    ring(U.GOLD(), D, (0, -.055, 0), .335, .032, (PI / 2, 0, 0))
    for i in range(12):
        box(O.INK(), D, (.27 * math.sin(PI / 6 * i), -.055, .27 * math.cos(PI / 6 * i)), (.018, .01, .05), (0, PI / 6 * i, 0), bevel=0)
    h2 = K.empty("h2", (0, -.065, 0), D)
    box(U.TERRA(), h2, (0, 0, .11), (.018, .01, .25), bevel=0)

    def anim(t, lt, u):
        h2.rotation_euler.y = math.floor(3 * lt) * PI / 6
        for i, q in enumerate(r):
            v = seg(u, .02 + .20 * i, .34 + .20 * i)
            q.set(t + .1 * i, (-.35 + .55 * i, lerp(9, 1.75 + .15 * (i % 2), 1 - (1 - v) ** 2), .0), 1 - seg(v, .9, 1.), 0, (0, .1), 0, (lt + .3 * i) % 1.9, 1.)
        zi(T, t, z, (.42, -.38, 1.10, .1, .8), RR, 1, yaw=.55, pitch=.10 + .12 * abs(math.sin(4 * t)), brows=.3, blink=lt - 1.)
        dolly(u, (.75, -1.95, 1.25), (.15, -1.75, 1.05), (.05, 2.6, 1.0), (.10, 2.6, 1.02), 21, (-.05, .05))
        return {}
    return anim


def s_late(S, T):
    """And these? The finish is empty and swept already; two last runners drag themselves in, caps askew, tongue out, dark mud up to the eyes; Burghi with a broom looks at his wrist."""
    track(.85)
    r = [H.Runner(.95, i) for i in range(2)]
    for q in r:
        ball(H.GARNET(), q.B, (0, .01, -.12), (.275, .245, .20))
        for i in range(5):
            ball(H.GARNET(), q.B, (.20 * math.sin(1.3 * i), -.17 - .02 * (i % 2), -.02 + .06 * math.cos(2 * i)), .045)
    b = H.burghi()
    br = K.empty("brm", (0, 0, 0))
    K.tube("brm", [(0, 0, 0), (0, 0, 1.15)], .020, O.WOOD(0), br)
    K.prim("cone", "brm", mat("t_strw", (.80, .54, .18), .8, bump=.6, bscale=40), br, loc=(0, 0, -.10), scale=(1, .5, 1), radius1=.18, radius2=.03, depth=.26, vertices=40)

    def anim(t, lt, u):
        for i, q in enumerate(r):
            q.set(t * .8 + .4 * i, (.15 + .72 * i, lerp(4.4 + .8 * i, 1.55 + .3 * i, u), 0), .8, 1, (-.4, -.1), -.1, (lt + .8 * i) % 1.6, .95)
        s = math.sin(3.2 * t)
        bu(T, t, lt, b, -.72, 1.85, .45, look=(.7, -.2), wide=.5, brow=-.8, tilt=.05 * s, arms=(1.9, 1.5), blink=lt - .9)
        br.location, br.rotation_euler = (-1.08, 1.45, .24), (.12, .20 + .12 * s, 0)
        dolly(u, (.85, -1.6, .85), (.25, -1.45, 1.0), (-.05, 2, .72), (.0, 2, .72), 21, (.05, -.05))
        return {}
    return anim


def s_mud(S, T):
    """They passed something heavy: slow motion: runners sink up to the belly in a dark garnet mass, legs like in honey; behind it, huge, something breathes; Ziad on the rim feels it with a stick."""
    H.under((.046, .021, .010))
    n = 170
    x, y = np.meshgrid(np.linspace(-9, 9, n), np.linspace(-2.5, 16, 130))
    base = .12 * CO.noise(.7 * x, .7 * y, 4) + 3.6 * np.clip((y - 7) / 8, 0, 1) ** 1.4 * (1 + .3 * CO.noise(.4 * x, .4 * y, 9))
    V0 = np.stack([x, y, base], -1).reshape(-1, 3)
    o = K.mesh("mud", V0, OK.grid(n, 130), H.GARNET(), None)
    r = [H.Runner(1.0, i) for i in range(3)]
    z = H.ziad((-1.55, 2.6, .05), .75)
    st = K.tube("stk", [(0, 0, 0), (0, 0, 1.3)], .020, O.WOOD(0))
    K.light("AREA", (-2.4, -1.8, 3.0), 280, (1, .80, .50), 1.4, (0, 2.6, .6)).visible_glossy = False
    K.light("AREA", (2.6, 1.0, 2.2), 90, (.52, .92, .76), 1.4, (0, 3, .8)).visible_glossy = False
    K.light("AREA", (0, 5, 6), 420, (1, .50, .14), 4., (0, 11, 2)).visible_glossy = False

    def anim(t, lt, u):
        w = V0.copy()
        w[:, 2] += (.10 + .25 * np.clip((V0[:, 1] - 6) / 8, 0, 1)) * math.sin(1.3 * t) * np.clip((V0[:, 1] - 3) / 5, 0, 1)
        P_ = [(-.35 + .95 * i, lerp(3.6, 2.4, u) + .4 * (i % 2)) for i in range(3)]
        for a, b in P_:
            d2 = (V0[:, 0] - a) ** 2 + (V0[:, 1] - b) ** 2
            w[:, 2] += .16 * np.exp(-(np.sqrt(d2) - .42) ** 2 / .02) - .05 * np.exp(-d2 / .06)
        A.put(o, w)
        for i, q in enumerate(r):
            q.set(t * .45 + .5 * i, (*P_[i], -.20 + .05 * math.sin(2 * t + i)), .7, .7, (.1, .1), .15 * math.sin(1.5 * t + i), (lt + .5 * i) % 2.1, 1.05)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), RR, 1, yaw=.7, pitch=.18, brows=.8, blink=lt - 1.2)
        st.location, st.rotation_euler = (-.98, 2.12, -.10 + .05 * math.sin(3 * t)), (.05, -.12, 0)
        dolly(u, (.95, -1.4, 1.35), (.15, -1.55, 1.1), (-.05, 3, .75), (.0, 3, .85), 21, (.05, -.06))
        return {}
    return anim


def s_aunt(S, T):
    """Like my aunt! A garden lane: a big round robot aunt with a flowered hat and a tea pot stops everybody who comes along: a runner, a cat, a postman... all sit already in a row with cups; Burghi tries to creep past behind."""
    P.air("gld32", 1.6)
    U.planks(-3, 9, 6)
    q = random.Random(2)
    for i in range(26):
        ball(K.pbr("t_hdg", (.060, .16, .040), .9, bump=1.4, bscale=9), None, (-4.4 + .36 * i, 4.2 + .1 * math.sin(i), .55), (.34, .30, .62 + .06 * (i % 3)))
    A0 = K.empty("aun", (.55, 2.6, 0))
    m = mat("t_aun", (.52, .11, .025), .3, coat=1.)
    ball(m, A0, (0, 0, .62), (.52, .46, .56))
    HD = K.empty("aun", (0, 0, 1.38), A0)
    ball(m, HD, s=(.36, .33, .33))
    ey = H.Eyes(HD, .315, .62, .36, .18, O.INK())
    for s in (-1, 1):
        ring(U.GOLD(), HD, (s * .115, -.345, .06), .10, .010, (PI / 2, 0, 0))
    V.lathe("aht", [(.52, 0), (.53, .015), (.26, .05), (.24, .20), (.18, .25), (0, .26)], mat("t_strw", (.80, .54, .18), .8, bump=.6, bscale=40), HD, n=80).location = (0, 0, .24)
    for i in range(9):
        a = 2 * PI * i / 9
        ball((U.TERRA(), U.SAFF(), U.CREAM())[i % 3], HD, (.27 * math.cos(a), .27 * math.sin(a), .34), .055)
    sm = K.tube("asm", [(-.09, -.325, -.10), (0, -.34, -.14), (.09, -.325, -.10)], .014, O.INK(), HD)
    ar = [K.tube("aar", [(0, 0, 0), (s * .20, -.18, -.06), (s * .22, -.44, .10)], .055, m, A0) for s in (-1, 1)]
    for s, o in zip((-1, 1), ar):
        o.location = (s * .44, -.10, .86)
    tp = K.empty("tpt", (0, 0, 0))
    ball(U.TEAL(), tp, s=(.17, .15, .14))
    K.tube("tpt", [(-.14, 0, .0), (-.24, 0, .04), (-.29, 0, .14)], .025, U.TEAL(), tp)
    K.tube("tpt", [(.14, 0, .07), (.25, 0, .06), (.23, 0, -.07), (.13, 0, -.06)], .018, U.TEAL(), tp)
    box(O.WOOD(1), None, (-1.15, 2.45, .34), (1.5, .34, .06), bevel=.01)
    for x in (-1.75, -.55):
        box(O.WOOD(1), None, (x, 2.45, .16), (.06, .3, .32))
    r = [H.Runner(.72, i) for i in range(3)]
    for i in range(3):
        P.cup((-1.62 + .48 * i, 2.12, .62), .8)
    b = H.burghi()
    K.light("AREA", (-2.0, -1.6, 2.8), 110, (1, .82, .52), 1.3, (0, 2.4, .8)).visible_glossy = False

    def anim(t, lt, u):
        for i, q_ in enumerate(r):
            q_.set(t, (-1.62 + .48 * i, 2.45, .34), 0, .8, (.3, .2), .1, (lt + .6 * i) % 2., 1.)
        ey.set((-.4 + .3 * math.sin(2 * t), -.1), .8, lt - 1.)
        HD.rotation_euler = (.04 * math.sin(3 * t), .10 * math.sin(2 * t), -.2)
        tp.location, tp.rotation_euler = (.14, 2.02, 1.02 + .02 * math.sin(3 * t)), (0, -.35 - .15 * math.sin(2 * t), 0)
        x = lerp(2.3, 1.15, ease(u))
        bu(T, t, lt, b, x, 3.35, -.4, z=.02 * abs(math.sin(8 * t)), look=(-.7, .1), wide=1., brow=1, tilt=.12, arms=(2.0, 2.0), blink=lt - 1.4)
        dolly(u, (.35, -2.1, 1.35), (-.25, -1.9, 1.15), (.05, 2.6, .92), (.10, 2.6, .92), 20, (.05, -.05))
        return {}
    return anim


def s_two(S, T):
    """They found two: the globe turns: through its glassy skin two dark lumps are to be seen; a finger of light on Africa; half a turn: a second one under the great ocean."""
    P.air("spc32", .9)
    O.stars(600, big=2.4)(0)
    K.light("AREA", (-2, -1, 4), 200, (1, .84, .60), 2., (0, 6, 1)).visible_glossy = False
    E = K.empty("glb", (0, 6, 1.15))
    m = K.pbr("t_gsk", (.05, .30, .26), .05, alpha=.13, coat=1.)
    ball(m, E, s=2.0)
    n = 90
    lm = K.pbr("t_glm", (.44, .30, .10), .6, coat=.3)
    lat, lon = np.meshgrid(np.linspace(-1.4, 1.52, 170), np.linspace(-PI, PI, 361))
    V_, F_ = [], []
    LD = np.vectorize(lambda a, b: G.land(math.degrees(a), math.degrees(b)))(lon, lat)
    for i in range(360):
        for j in range(169):
            if float(LD[i, j]) > 0:
                k = len(V_)
                for a, b in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)):
                    lo, la = lon[a, b], lat[a, b]
                    V_.append((2.02 * math.cos(la) * math.cos(lo), 2.02 * math.cos(la) * math.sin(lo), 2.02 * math.sin(la)))
                F_.append((k, k + 1, k + 2, k + 3))
    K.mesh("lnd", V_, F_, lm, E, smooth=False)
    ball(glow("t_cre", (1, .46, .08), 1.5), E, s=.95)
    gl = K.pbr("t_gl2", (.30, .080, .025), .7, bump=1.2, bscale=3, emit=(1, .20, .02), es=.25)
    for lo, s in ((math.radians(18), 1.), (math.radians(-165), .72)):
        for i in range(12):
            q = random.Random(i + int(9 * s))
            a, b = lo + q.uniform(-.42, .42), -.12 + q.uniform(-.35, .35)
            R = .98 + .20 * s * q.random()
            ball(gl, E, (R * math.cos(b) * math.cos(a), R * math.cos(b) * math.sin(a), R * math.sin(b)), tuple(s * q.uniform(.26, .42) for _ in range(3)))

    def anim(t, lt, u):
        k = ease(seg(u, .42, .72))
        lo = lerp(8, 195, k) + 5 * math.sin(.8 * t)
        E.rotation_euler = (.14, 0, -PI / 2 - math.radians(lo))
        dolly(u, (-.9, -1.2, 1.7), (.7, -.7, 1.35), (0, 6, 1.15), (0, 6, 1.15), 21, (-.05, .06))
        return {}
    return anim


def s_moms(S, T):
    """Two mothers? In the cafe Burghi holds two family photographs left and right of the Moon and compares; the Moon looks from one to the other and gets dizzy."""
    c = U.Cafe("stage", .85)
    m = H.Moon(.30)
    b = H.burghi()
    P.table(.0, 1.10, .60, .46)
    F = []
    for s in (-1, 1):
        e = K.empty("frm", (0, 0, 0))
        box(U.GOLD(), e, (0, .02, 0), (.42, .03, .42), bevel=.012)
        box(U.CREAM(), e, (0, .0, 0), (.36, .02, .36), bevel=0)
        p = H.Planet(.13, "theia", e)
        p.set(0, (0, -.02, 0), s, (-.5 * s, 0), 1.)
        p.E.scale = (1, .35, 1)
        F.append(e)

    def anim(t, lt, u):
        c.set(t)
        w = math.sin(5 * t)
        m.set(t, (0, 1.05, .90), (.95 * w, .1), 1.1, lt - 1.8, .2, .35, roll=.16 * w, yaw=.3 * w)
        bu(T, t, lt, b, .0, 1.72, 0, z=.28, look=(-.7 * w, -.3), wide=1., brow=1, tilt=-.08 * w, arms=(1.75, 1.75), blink=lt - .9)
        for s, e in zip((-1, 1), F):
            e.location, e.rotation_euler = (s * .62, 1.22, 1.12 + .03 * math.sin(4 * t + s)), (0, .08 * s * math.sin(3 * t), -.25 * s)
        dolly(u, (-.35, -1.45, 1.25), (.30, -1.45, 1.15), (0, 1.35, 1.05), (0, 1.35, 1.06), 22, (-.05, .05))
        return {}
    return anim


def s_half(S, T):
    """One mother who became two halves: Theia as a loaf of light; she sinks into the honey of the young Earth and parts slowly to the left and to the right, two dark drops with one closed eye each."""
    P.air("spc32", .8)
    O.stars(500, big=2.4)(0)
    E, _ = H.cutaway((0, 6, 1.2), 2.3, lumps=False)
    gm = K.pbr("t_thm", (.12, .040, .018), .85, bump=1.2, bscale=4, col2=(.20, .065, .025), cscale=1.5)
    L = []
    for s in (-1, 1):
        e = K.empty("hlf", (0, 0, 0), E)
        ball(gm, e, s=(.36, .10, .34))
        K.tube("hle", [(-.13, -.10, .02), (0, -.115, -.03), (.13, -.10, .02)], .016, O.INK(), e, [.5, 1, .5])
        L.append(e)

    def anim(t, lt, u):
        k = ease(seg(u, .05, .45))
        v = ease(seg(u, .45, .95))
        for s, e in zip((-1, 1), L):
            z = lerp(1.62, 1.18, k)
            a = lerp(PI / 2, PI / 2 - s * PI / 2, v)
            e.location = (s * .16 * (1 - v) + z * math.cos(a) * 1.03, -2.10, z * math.sin(a))
            e.rotation_euler.y = lerp(0, s * PI / 2 * .15, v)
            e.scale = (1 - .1 * v, 1, 1 + .5 * v)
        dolly(u, (.9, -1.9, 1.9), (-.4, -1.2, 1.2), (0, 6, 1.3), (0, 6, 1.2), 22, (.07, -.05))
        return {}
    return anim
