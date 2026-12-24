"""FILM 31, scene 11: one on top of the other.

Lines: 0 Z the long waves are faster than their short sisters | 1 B you mean they catch up with them? | 2 Z yes; and in one moment they all stand on top of each other! | 3 B like us in the lift! | 4 Z and sometimes the wave takes strength from her neighbours | 5 B I take from your plate too! | 6 Z and sometimes the sea runs against the waves and lifts them | 7 B and which one is guilty? | 8 Z they are still arguing. perhaps all of them!"""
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
    import radio as D
    import rogue as U
    import taiga as A
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "NOAA"), (2, 2, "NOAA"), (4, 4, "APS News"), (6, 6, "NOAA"), (8, 8, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_race)), dict(t0=w(1) - .3, f=live(s_catch)), dict(t0=w(2) - .3, f=live(s_sum)), dict(t0=g(2, .52), f=live(s_tower)),
            dict(t0=w(3) - .3, f=live(s_lift)), dict(t0=w(4) - .3, f=live(s_steal)), dict(t0=w(5) - .3, f=live(s_plate)), dict(t0=w(6) - .3, f=live(s_against)),
            dict(t0=w(7) - .3, f=live(s_guilty)), dict(t0=w(8) - .3, f=live(s_argue))]


def lanes(k=1.):
    """A racing track on the sea: three lanes between ropes with cork floats, evening."""
    P.air("day31", 1.05)
    o = U.Ocean(U.GLASSW(2), (-26, 26), (-4, 70), (190, 170), -.25, 0, pw=1.6)
    K.light("AREA", (-5, 1, 6), 520 * k, (1, .84, .56), 2.4, (0, 7, .5)).visible_glossy = False
    FL = []
    for j in range(4):
        for i in range(16):
            FL.append((ball((U.TERRA(), U.CREAM())[i % 2], None, s=(.11, .08, .08)), -7 + .95 * i, 5.0 + 1.35 * j))
    return o, FL


def s_race(S, T):
    """Long waves are faster than short ones: a race in three lanes; a small hectic wave with quick little hops, a middle one, and a long low one with sleepy eyes that glides past them."""
    o, FL = lanes()
    W3 = [U.Waveling(.95, 1).side(), U.Waveling(1.25, 2).side(), U.Waveling(1.6, 0).side()]

    def anim(t, lt, u):
        o.set(t, .22)
        for e, x, y in FL:
            e.location = (x, y, o.at(x, y) + .02)
        X = (lerp(-.9, 1.4, u), lerp(-1.9, 1.9, u), lerp(-4.6, 3.4, u ** .9))
        for i, w in enumerate(W3):
            y = 5.7 + 1.35 * i
            hop = (.16 * abs(math.sin(11 * t)), .08 * abs(math.sin(7 * t)), .02 * math.sin(2 * t))[i]
            w.set(t, ((1, .0), (.9, .1), (-.2, .0))[i], 1., (t + i) % 2.4, (.10 * math.sin(22 * t), .06 * math.sin(14 * t), 0)[i])
            w.E.rotation_euler.z = .0 - .25
            w.E.scale.x *= (1, 1.25, 1.9)[i]
            w.E.location = (X[i], y, o.at(X[i], y) - .06 + hop)
            for e, p in w.Y:
                e.scale.z *= .6 if i == 2 else 1
        dolly(u, (-3.1, .1, 1.9), (1.0, .2, 2.4), (-1.5, 7, .75), (1.3, 7, .80), 21, (.06, -.05))
        return {}
    return anim


def s_catch(S, T):
    """You mean they catch up with them? Burghi as a referee on a high chair in the water, a flag in each claw; the three waves are nose by nose."""
    o, FL = lanes(.9)
    b = U.burghi()
    c = K.empty("chr", (-.95, 4.2, 0))
    for x in (-.30, .30):
        for y in (-.26, .26):
            K.tube("chr", [(x * 1.3, y * 1.3, -.8), (x, y, 1.0)], .032, O.WOOD(1), c)
    box(U.TERRA(), c, (0, 0, 1.02), (.74, .64, .06), bevel=.02)
    for i in range(3):
        K.tube("chr", [(-.36 + .02 * i, -.31, .15 + .3 * i), (.36 - .02 * i, -.31, .15 + .3 * i)], .020, O.WOOD(0), c)
    FG = []
    n = 30
    for q in (-1, 1):
        e = K.empty("flg", (0, 0, 0))
        K.tube("flg", [(0, 0, -.12), (0, 0, .62)], .012, O.BRASS(), e)
        m = K.mesh("flg", np.zeros((n * 6, 3)), OK.grid(n, 6), (U.SAFF(), U.TEAL())[q > 0], e)
        FG.append((e, m, q))
    W3 = [U.Waveling(1.0, 1).side(), U.Waveling(1.25, 2).side(), U.Waveling(1.5, 0).side()]

    def anim(t, lt, u):
        o.set(t, .22)
        for e, x, y in FL:
            e.location = (x, y, o.at(x, y) + .02)
        s = math.sin(8 * t)
        bu(T, t, lt, b, -.95, 4.2, .35 + .25 * math.sin(2 * t), z=1.05, look=(.8, -.4), wide=.6, brow=.5, tilt=.06 * s, arms=(2.2 + .4 * s, 2.2 - .4 * s), blink=lt - .7)
        for e, m, q in FG:
            e.location, e.rotation_euler = (-.95 + q * .46, 4.05, 1.92 + .12 * q * s), (0, q * (.5 + .35 * q * s), 0)
            g, h = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, 6))
            A.put(m, np.stack([q * .46 * g, .07 * g * np.sin(9 * g - 14 * t), .30 + .30 * h], -1).reshape(-1, 3))
        for i, w in enumerate(W3):
            x, y = lerp(.6, 2.0, u) + (-.5, 0, -1.2)[i] * (1 - u) + .06 * math.sin(4 * t + i), 5.7 + 1.35 * i
            w.set(t, (.9, 0), 1., (t + i) % 2.4, .06 * math.sin(12 * t + i))
            w.E.rotation_euler.z = -.25
            w.E.location = (x, y, o.at(x, y) - .06)
        dolly(u, (-1.1, .2, 1.25), (.35, .0, 1.75), (-.35, 5, 1.35), (.1, 5, 1.35), 22, (-.06, .05))
        return {}
    return anim


def s_sum(S, T):
    """In one moment all of them...: five strings of glass beads, one over the other, each swings in its own rhythm; below, a sixth line is the sum of all five; it is nearly flat... the crests come together under each other..."""
    P.air("har31", .9)
    K.light("AREA", (-2.4, -1.6, 3.4), 130, (1, .80, .52), 1.4, (0, 2.6, 1.3)).visible_glossy = False
    for i in range(7):
        box(O.WOOD(i % 3), None, (-3.6 + 1.2 * i, 3.2, 1.6), (1.18, .08, 4.4), bevel=.02)
    n = 84
    x = np.linspace(-2.2, 2.2, n)
    KX = (3.2, 4.4, 5.8, 7.4, 9.2)
    col = ((.02, .30, .28), (.04, .20, .30), (.10, .36, .22), (.60, .34, .06), (.62, .16, .03))
    D5 = [W.Dots(n, c, .1, "bd%d" % i) for i, c in enumerate(col)]
    D6 = W.Dots(n, (.86, .56, .12), .15, "bd9")

    def anim(t, lt, u):
        tc = lt - .86 * lt / max(u, 1e-3)                                  # 0 when all crests are at x = .5
        s = 0 * x
        for i, (d, k) in enumerate(zip(D5, KX)):
            w = 3.0 * math.sqrt(k)
            y = np.cos(k * (x - .5) - w * tc * .55)
            s = s + y
            d.set(np.column_stack([x, 0 * x + 2.75, 2.42 - .25 * i + .075 * y]), .023)
        D6.set(np.column_stack([x, 0 * x + 2.60, .62 + .135 * s]), .034)
        dolly(u, (-1.25, -1.05, 1.75), (.20, -.75, 1.35), (-.25, 2.8, 1.45), (.28, 2.8, 1.30), 21, (-.06, .05))
        return {}
    return anim


def s_tower(S, T):
    """They stand on each other: the waves jump on each other's heads, hop, hop, hop, a tower of seven waves, higher than the lamps; the lowest one squints under the weight; Ziad looks up."""
    P.air("har31", 1.25)
    o = U.Ocean(U.GLASSW(0), (-26, 26), (2.4, 70), (150, 140), -.25, 0, pw=1.6)
    U.planks(-3, 2.6, 5)
    K.light("AREA", (-3, -1.4, 4.2), 230, (1, .76, .42), 1.6, (0, 3, 1.8)).visible_glossy = False
    z = U.ziad((-1.15, 1.75, 0), PI - .75)
    N = 6
    WV = [U.Waveling(1.10 - .09 * i, i) for i in range(N)]
    H = [0]
    for i in range(N - 1):
        H.append(H[-1] + .80 * (1.10 - .09 * i))

    def anim(t, lt, u):
        o.set(t, .45)
        a = .06 * math.sin(2.4 * t)
        for i, w in enumerate(WV):
            k = seg(u, .02 + .11 * i, .14 + .11 * i)
            e = ease(k)
            ln = max(0, math.sin(PI * seg(u, .12 + .11 * i, .22 + .11 * i)))
            w.set(t, (.3 * math.sin(2 * t + i), .4 - .8 * (i < 2)), 1., (t + .7 * i) % 2.2, -.14 * ln - (.10 * u if i == 0 else 0))
            hh = H[i]
            w.E.location = (lerp((-1) ** i * 3.4, .62, e) + a * hh * .35, lerp(6.5, 4.3, e), lerp(-1.0, hh - .10, e) + 1.3 * math.sin(PI * k) * (k < 1))
            w.E.rotation_euler.x = .0
        zi(T, t, z, RL, (-.44, -.26, 1.30, 0, .4), 1, yaw=-.1, pitch=-.30 * u, brows=.7, blink=9)
        dolly(u, (.55, -1.85, .75), (-.25, -2.35, 1.35), (.0, 4, 1.05), (.1, 4, 2.05), 20, (.06, -.05))
        return {}
    return anim


def s_lift(S, T):
    """Like us in the lift! A narrow lift, the doors open: eight guests, a fish and Burghi on top of each other; one more pushes in; the doors shut, a hat stays outside."""
    K.world((.022, .020, .016), 1)
    U.planks(-3, 1.55, 6)
    m = K.pbr("r_lfw", (.42, .30, .14), .85, bump=.3, bscale=30)
    for x in (-2.35, 2.35):
        box(m, None, (x, 1.8, 1.6), (3.0, .16, 3.4), bevel=0)
    box(m, None, (0, 1.8, 2.75), (1.8, .16, 1.2), bevel=0)
    for q in (-1, 1):
        box(O.BRASS(), None, (q * .86, 1.72, 1.08), (.08, .12, 2.18), bevel=.01)
    box(O.BRASS(), None, (0, 1.72, 2.18), (1.80, .122, .08), bevel=.01)
    box(U.CREAM(), None, (0, 2.9, 1.1), (1.9, .06, 2.3), bevel=0)
    a = K.empty("arw", (0, 1.66, 2.50))
    V.lathe("dil", [(0, 0), (.30, 0), (.32, .02), (.30, .04), (0, .04)], U.CREAM(), a, n=60).rotation_euler = (PI / 2, 0, 0)
    nd = K.empty("ndl", (0, -.06, -.05), a)
    box(U.TERRA(), nd, (0, 0, .12), (.025, .01, .25), bevel=0)
    l1 = K.light("AREA", (0, 2.3, 2.15), 24, (1, .82, .54), .8, (0, 2.3, 0))
    K.light("AREA", (-1.6, -1.4, 2.6), 105, (1, .76, .44), 1.3, (0, 1.8, 1.)).visible_glossy = False
    F_ = [folk(k, p, r, .72) for k, p, r in (("mason", (-.52, 2.45, 0), .2), ("clerk2", (.02, 2.55, 0), 0), ("sailor", (.54, 2.45, 0), -.2), ("officer", (-.30, 2.55, .88), .3), ("expert1", (.40, 2.55, .90), -.3), ("clerk1", (.45, 2.05, 0), -.15))]
    b = U.burghi()
    g = U.Fish(.62, (.05, 2.05, 1.62), base=False)
    DR = [box(K.pbr("r_ldr", (.10, .26, .22), .5, coat=.5), None, (q * 1.3, 1.90, 1.08), (.86, .05, 2.16), bevel=.01) for q in (-1, 1)]
    hat = V.lathe("cap", [(.0, .10), (.12, .095), (.17, .05), (.17, 0), (.20, -.005), (.17, .0)], U.TEAL(), None, n=60)

    def anim(t, lt, u):
        s = [math.sin(9 * t + 1.9 * i) for i in range(8)]
        for i, f in enumerate(F_):
            f.pose(t + i, look=(.6 * s[i], .2), wide=.5, brow=(-.5, .6)[i % 2], tilt=.18 * s[i] * .6 + (.25, -.2, .15, .3, -.35, .1)[i], a=(.22, -.24, 1.1), b=(-.22, -.24, 1.1), blink=(t + i) % 2.1, bob=.015 * s[i])
        k = ease(seg(u, .08, .42))
        bu(T, t, lt, b, lerp(-1.3, -.36, k), lerp(.9, 1.98, k), lerp(PI - .7, .05, ease(seg(u, .30, .48))), look=(.5 * s[0], .1), wide=.7, brow=.5, tilt=.07 * s[1], arms=(1.7, 1.7), blink=9)
        g.E.location = (.08 + .02 * s[2], 1.98, 1.62)
        g.set(t, 1., (s[3], 0), .3 * s[4])
        d = ease(seg(u, .60, .86))
        for q, o in zip((-1, 1), DR):
            o.location.x = q * lerp(1.30, .43, d)
        h = lt - .72 * lt / max(u, 1e-3)
        hat.location = (.40, 1.45 - .1 * max(0, h), max(.02, 1.75 - 4.9 * max(0, h) ** 2)) if h > 0 else (0, -30, 0)
        hat.rotation_euler = (.3 * max(0, h), .5, 0)
        nd.rotation_euler.y = lerp(-1.1, -1.0, u) + .05 * s[5]
        dolly(u, (.85, -1.55, 1.25), (-.15, -1.85, 1.30), (0, 1.8, 1.18), (0, 1.8, 1.20), 21, (.05, -.04))
        return {}
    return anim


def s_steal(S, T):
    """The wave takes strength from her neighbours: three waves side by side; the one in the middle has two straws in her neighbours and drinks; she grows, they shrink and get wrinkles."""
    P.air("har31", 1.25)
    o = U.Ocean(U.GLASSW(0), (-26, 26), (-4, 70), (180, 160), -.10, 0, pw=1.6)
    K.light("AREA", (-3, 1.0, 4.4), 330, (1, .78, .46), 1.6, (0, 6, 1.)).visible_glossy = False
    WV = [U.Waveling(1.15, i) for i in range(3)]
    n = 40
    ST = [K.mesh("strw", np.zeros((n * 10, 3)), [(j * n + i, j * n + i + 1, ((j + 1) % 10) * n + i + 1, ((j + 1) % 10) * n + i) for j in range(10) for i in range(n - 1)], (U.SAFF(), U.TERRA())[k], None) for k in range(2)]
    D = W.Dots(60, (.30, .86, .70), .8, "sip")

    def anim(t, lt, u):
        o.set(t, .35)
        k = ease(seg(u, .12, .85))
        gl = math.sin(9 * t)
        ks = (lerp(1., .52, k), lerp(1., 2.05, k) * (1 + .02 * gl), lerp(1., .52, k))
        P3 = []
        for i, w in enumerate(WV):
            x = (-1.75, 0, 1.75)[i] * lerp(1., 1.12, k)
            y = 6.2 + (.0, .35, .0)[i]
            look = ((.9, .5), (.7 * math.sin(2.2 * t), -.2 - .5 * k), (-.9, .5))[i]
            w.set(t, look, ks[i], (t + .8 * i) % 2.3, (-.12 * k, 0, -.12 * k)[i])
            zz = o.at(x, y) - .10
            w.E.location = (x, y, zz)
            P3.append((x, y, zz))
        pts = []
        for j, m in enumerate(ST):
            q = (-1, 1)[j]
            a = np.array([P3[j * 2][0] - q * .05, P3[j * 2][1] - .20, P3[j * 2][2] + .92 * 1.15 * ks[j * 2]])
            c = np.array([q * .16 * ks[1], P3[1][1] - .62 * ks[1], P3[1][2] + .42 * ks[1]])
            md = np.array([q * 1.0, (a[1] + c[1]) / 2 - .1, max(a[2], c[2]) + .55])
            v = np.linspace(0, 1, n)[:, None]
            p = (1 - v) ** 2 * a + 2 * v * (1 - v) * md + v * v * c
            d = np.gradient(p, axis=0)
            d /= np.linalg.norm(d, axis=1)[:, None]
            n1 = np.cross(d, (0, 1, 0))
            n1 /= np.linalg.norm(n1, axis=1)[:, None]
            n2 = np.cross(d, n1)
            A.put(m, np.concatenate([p + .045 * (n1 * math.cos(2 * PI * h / 10) + n2 * math.sin(2 * PI * h / 10)) for h in range(10)]))
            pts.append(p)
        f = (np.arange(30) / 30 + .8 * t) % 1
        i_ = np.minimum((f * (n - 1)).astype(int), n - 1)
        D.set(np.concatenate([pts[0][i_], pts[1][i_]]), .062)
        dolly(u, (-1.7, .3, 1.35), (.45, -.35, 1.75), (-.1, 6, 1.0), (.05, 6, 1.45), 21, (.05, -.05))
        return {}
    return anim


def s_plate(S, T):
    """I take from your plate too! At the cafe table Burghi's claw comes from below again and again and takes one shrimp after another from Ziad's plate, while he looks out of the window."""
    c = U.Cafe("window", 1.)
    P.table(.0, 1.42, .66, .74)
    z = U.ziad((.52, 1.98, -.04), -.15)
    b = U.burghi()
    P.plate((.30, 1.28, .68), .19)
    P.plate((-.42, 1.30, .68), .19)
    m = K.pbr("r_shr", (.90, .36, .10), .45, coat=.5, sss=.2)
    SH = []
    for i in range(6):
        e = K.empty("shr", (0, 0, 0))
        K.tube("shr", [(.050 * math.cos(a), 0, .050 * math.sin(a)) for a in np.linspace(-.4, 3.6, 14)], .020, m, e, [1.2, 1., .9, .5])
        SH.append(e)

    def anim(t, lt, u):
        c.set(t)
        v = u * 6.2
        for i, e in enumerate(SH):
            k = ease(np.clip((v - i - .15) / .7, 0, 1))
            p0 = np.array([.30 + .085 * math.cos(1.05 * i), 1.28 + .075 * math.sin(1.05 * i), .725])
            p1 = np.array([-.42 + .085 * math.cos(1.05 * i), 1.30 + .075 * math.sin(1.05 * i), .725 + .02 * i])
            p = p0 + (p1 - p0) * k
            p[2] += .34 * math.sin(PI * k)
            e.location, e.rotation_euler = p, (1.2 * (1 - math.sin(PI * k)), 0, i + 3 * k)
        s = abs(math.sin(PI * v))
        zi(T, t, z, (.40, -.40, 1.00, .1, .4), (-.34, -.40, .98, .1, .4), 1, yaw=lerp(.75, .55, u) - .85 * ease(seg(u, .85, .95)), pitch=.02 + .15 * seg(u, .85, .95), brows=.2 - .7 * seg(u, .88, .95), blink=lt - .8)
        bu(T, t, lt, b, -.50, 1.98, .15, z=.05, look=(.9 - .9 * (math.sin(PI * v) > .7), -.3), wide=.2, brow=.4, tilt=.05 * s, arms=(1.3, 1.5 + .35 * s), blink=lt - 1.4, shake=.1)
        dolly(u, (-.75, -1.05, 1.35), (.25, -.85, 1.25), (0, 1.6, .98), (0, 1.6, 1.02), 22, (-.05, .05))
        return {}
    return anim


def s_against(S, T):
    """The sea runs against the waves: a moving walkway like in an airport, made of dark water with arrows, runs to the left; waves walk to the right on it, push against each other, get steeper and higher."""
    P.air("day31", 1.05)
    o = U.Ocean(U.GLASSW(2), (-30, 30), (-3.0, 80), (170, 190), -.35, 0, pw=1.6)
    K.light("AREA", (-4, 0, 5), 380, (1, .84, .56), 2., (0, 5, .6)).visible_glossy = False
    n = 200
    x = np.linspace(-6, 6, n)
    bl = K.mesh("blt", np.zeros((n * 2, 3)), OK.grid(n, 2), K.pbr("r_blt", (.008, .060, .085), .12, coat=1.), None)
    for q in (0, 1):
        box((U.SAFF(), U.SAFF())[q], None, (0, 4.10 + 1.7 * q, .42), (12, .10, .10), bevel=.03)
        for i in range(10):
            K.tube("blp", [(-5.4 + 1.2 * i, 4.10 + 1.7 * q, -.3), (-5.4 + 1.2 * i, 4.10 + 1.7 * q, .40)], .03, U.IRON())
    AR = []
    for i in range(10):
        a = K.mesh("arr", [(-.34, 0, 0), (0, -.30, 0), (0, -.12, 0), (.36, -.12, 0), (.36, .12, 0), (0, .12, 0), (0, .30, 0)], [tuple(range(7))], U.CREAM(), None, smooth=False)
        AR.append(a)
    WV = [U.Waveling(.92, i).side() for i in range(5)]
    b = U.burghi()

    def anim(t, lt, u):
        o.set(t, .35)
        z0 = .10 + .025 * np.sin(5 * x + 5 * t)
        A.put(bl, np.concatenate([np.stack([x, 0 * x + 4.15, z0], -1), np.stack([x, 0 * x + 5.75, z0], -1)]))
        for i, a in enumerate(AR):
            xx = (1.2 * i - 1.9 * t) % 12 - 6
            a.location = (xx, 4.45, .145)
        for i, w in enumerate(WV):
            k = ease(seg(u, .05 + .06 * i, .75))
            xx = lerp(-3.6 + 1.15 * i, -.85 + .62 * i, k)
            sq = .10 + 1.05 * k * (1 + .1 * math.sin(7 * t + i))
            w.set(t, (.9, .1), 1., (t + .6 * i) % 2.2, sq)
            w.E.scale.x *= 1 - .30 * k
            w.E.rotation_euler.z = -.25
            for e, p in w.Y:
                e.scale.z *= 1 / (1 + .6 * sq)
            w.E.location = (xx + .04 * math.sin(9 * t + 2 * i), 5.0, .06 + .03 * abs(math.sin(8 * t + i)))
        bu(T, t, lt, b, 2.35 + .12 * math.sin(4 * t), 4.95, -1.15, z=.14, look=(-.8, .2), wide=.6, brow=-.7, tilt=.10 * math.sin(8 * t), arms=(2.1, 2.1), blink=9)
        dolly(u, (-1.9, -.7, 1.5), (.25, -.35, 1.25), (-.6, 5, .85), (.55, 5, .95), 21, (.05, -.05))
        return {}
    return anim


def s_guilty(S, T):
    """And which one is guilty? In the police room three waves stand before the height chart, each with a board round her neck: 1, 2, 3; each points at the next; Burghi walks along with a lamp."""
    from f3110_suspects import wall
    wall(1.)
    WV = [U.Waveling(1.02, i) for i in range(3)]
    for i, w in enumerate(WV):
        e = K.empty("sgn", (.44, 0, .10), w.E)
        e.rotation_euler.z = PI / 2
        box(U.CREAM(), e, size=(.34, .02, .22), bevel=.004)
        U.number(str(i + 1), .17, O.INK(), e, (0, -.014, 0), ext=.004)
    b = U.burghi()
    l = U.Lantern((0, 0, 0), .8, 22, None, .1)

    def anim(t, lt, u):
        x = lerp(-1.65, 1.15, ease(seg(u, .0, .9)))
        for i, w in enumerate(WV):
            xi = -.55 + .95 * i
            nr = math.exp(-((x + .35 - xi) / .45) ** 2)
            w.set(t, (np.clip((x - xi), -1, 1) if nr > .3 else (1, 1, -1)[i], -.2), 1., (t + .8 * i) % 2.4, .10 * nr + .03 * math.sin(4 * t + i))
            w.E.location = (xi, 2.45, .02)
        bu(T, t, lt, b, x - .20, 1.35, .75, look=(.9, .1), wide=.2, brow=-1, tilt=.05 * math.sin(4 * t), arms=(1.4, 2.0), blink=lt - .8)
        l.E.location = (x + .26, 1.18, 1.12 + .02 * math.sin(5 * t))
        l.E.rotation_euler.y = .15 * math.sin(4 * t)
        dolly(u, (-.75, -1.45, 1.35), (.45, -1.25, 1.10), (-.10, 2.1, .92), (.30, 2.1, .90), 21, (.05, -.05))
        return {}
    return anim


def s_argue(S, T):
    """They are still arguing: four scholars at a round table, a small rogue wave of plaster in the middle; all talk at once, bang on the table, cups jump; Ziad between them raises his hands."""
    c = U.Cafe("stage", 1.)
    P.table(0, 1.75, .66, .72)
    z = U.ziad((0, 2.62, 0), 0)
    F_ = [folk(k, p, r, .92) for k, p, r in (("expert1", (-.98, 1.95, 0), .95), ("clerk1", (.98, 1.95, 0), -.95), ("mason", (-.86, 1.12, 0), 2.1), ("curator", (.86, 1.12, 0), -2.1))]
    mw = V.lathe("mdl", [(.26, 0), (.20, .02), (.10, .10), (.03, .30), (0, .33)], U.TEAL(), None, n=60)
    ball(U.WHITE(), mw, (0, 0, .32), (.045, .03, .03))
    mw.scale.y = .6
    C4 = [P.cup((.42 * math.cos(a), 1.72 + .34 * math.sin(a), .67), .6) for a in (.6, 2.5, 3.9, 5.5)]

    def anim(t, lt, u):
        c.set(t)
        bang = max(0, math.sin(3.4 * t)) ** 8
        for i, f in enumerate(F_):
            s = math.sin(7 * t + 1.7 * i)
            f.pose(t + i, look=(.5 * s, .1), wide=.4, brow=-1, lean=.10 + .06 * s, a=(.26, -.36, 1.02 + .24 * s), b=(-.26, -.36, 1.02 - .24 * s), talk=abs(s), blink=(t + i) % 2.6, bob=.02 * abs(s))
        for i, q in enumerate(C4):
            q.location.z = .67 + .07 * bang * (1 + .3 * i)
            q.rotation_euler.y = .3 * bang * (-1) ** i
        mw.location = (0, 1.75, .665 + .04 * bang)
        zi(T, t, z, (.50, -.30, 1.42 + .05 * math.sin(4 * t), 0, .6), (-.50, -.30, 1.42 - .05 * math.sin(4 * t), 0, .6), 1, yaw=.5 * math.sin(2.2 * t), pitch=.08, brows=.8, blink=lt - 1.)
        dolly(u, (.95, -1.75, 1.65), (-.45, -1.65, 1.45), (0, 1.9, 1.05), (0, 1.9, 1.08), 21, (-.06, .06))
        return {}
    return anim
