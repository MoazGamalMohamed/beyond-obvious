"""FILM 32, scene 2: how old are you, Moon?

Lines: 0 Z do you understand what the Moon says? | 1 B of course! it shines once: yes. twice: no. three times: I want soup! | 2 Z and how old are you, Moon? | 3 B it says: four and a half billions. and it never had a birthday party | 4 Z and where were you born? | 5 B it does not remember. it says: I heard a loud noise... then I found myself here | 6 Z and what is your mother's name? | 7 B it says her name is Theia | 8 Z Theia! she was a whole planet... as big as Mars! | 9 B and how do you lose a planet of this size?"""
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
SOURCES = [(3, 3, "Max Planck"), (8, 8, "NASA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_lampion)), dict(t0=w(1) - .3, f=live(s_code)), dict(t0=g(1, .62), f=live(s_three)), dict(t0=w(2) - .3, f=live(s_ask)),
            dict(t0=w(3) - .3, f=live(s_cake)), dict(t0=g(3, .55), f=live(s_candles)), dict(t0=w(4) - .3, f=live(s_born)), dict(t0=w(5) - .3, f=live(s_noise)),
            dict(t0=g(5, .55), f=live(s_alone)), dict(t0=w(6) - .3, f=live(s_name)), dict(t0=w(7) - .3, f=live(s_star)), dict(t0=w(8) - .3, f=live(s_mars)),
            dict(t0=w(9) - .3, f=live(s_pocket))]


def nook(k=1.):
    """The bar corner of the cafe: shelves with glasses, a counter."""
    c = U.Cafe("window", .72 * k)
    box(O.WOOD(1), None, (0, 1.55, .80), (3.6, .62, .07), bevel=.015)
    box(O.WOOD(2), None, (0, 1.62, .39), (3.4, .46, .76), bevel=.01)
    return c


def s_lampion(S, T):
    """Do you understand what the Moon says? The Moon hangs in a net like a lamp between the lanterns and blinks; moths fly round it; Ziad looks up at it."""
    c = U.Cafe("window", .55)
    m = H.Moon(.30)
    E = K.empty("hng", (0, 0, 0))
    for i in range(8):
        a = 2 * PI * i / 8
        K.tube("hng", [(0, 0, 1.0), (.20 * math.cos(a), .20 * math.sin(a), .34), (.325 * math.cos(a), .325 * math.sin(a), 0), (.20 * math.cos(a), .20 * math.sin(a), -.27), (0, 0, -.34)], .008, U.SAFF(), E)
    ring(U.SAFF(), E, (0, 0, .02), .325, .008)
    ring(U.SAFF(), E, (0, 0, .22), .25, .007)
    z = H.ziad((-.92, 1.75, 0), .5)
    D = W.Dots(9, (.90, .70, .36), .6, "mth")

    def anim(t, lt, u):
        c.set(t)
        s = .10 * math.sin(1.6 * t)
        E.location, E.rotation_euler = (.42 + s, 1.6, 1.80), (0, -.35 * s, 0)
        m.set(t, (.42 + s, 1.6, 1.80), (-.7, -.5), 1.05, lt - 1.2, .15, .25 + .75 * H.codes(lt, 9, .24, .26), roll=-.35 * s)
        a = np.arange(9) * .7
        D.set(np.stack([.42 + s + .50 * np.cos((1.5 + .1 * a) * t + a), 1.45 + .35 * np.sin((1.5 + .1 * a) * t + a), 1.85 + .25 * np.sin(2.3 * t + 2 * a)], -1), .014 + .006 * np.sin(20 * t + a))
        zi(T, t, z, (.42, -.34, 1.26, .2, .4), RR, 1, yaw=.40, pitch=-.28, brows=.7, blink=lt - .7)
        dolly(u, (.70, -1.55, 1.05), (.10, -1.65, 1.35), (-.2, 1.7, 1.50), (-.15, 1.7, 1.52), 21, (.05, -.06))
        return {}
    return anim


def s_code(S, T):
    """It shines once: yes. Twice: no. Burghi with a slate explains: one ring of light, two rings; the Moon on the counter shows it, very proud."""
    c = nook()
    m = H.Moon(.26)
    b = H.burghi()
    R_ = [ring(glow("t_rg", (1, .62, .16), 1.6), None, (-.18 + .30 * i, 1.28, 1.86), .085, .016, (PI / 2, 0, 0)) for i in range(3)]

    def anim(t, lt, u):
        c.set(t)
        a, d = seg(u, .28, .38), seg(u, .62, .72)
        k = H.codes(u, 1, .10, .06, .30) + H.codes(u, 2, .09, .06, .64)
        for i, r in enumerate(R_):
            r.location = ((.62 if i == 0 else .45 + .34 * (i - 1)), 1.28, 1.62 + .02 * math.sin(3 * t + i))
            v = a * (1 - seg(u, .55, .6)) if i == 0 else d * seg(u, .62 + .15 * (i - 1), .70 + .15 * (i - 1))
            r.scale = (v + .001,) * 3
        m.set(t, (.62, 1.45, 1.09), (-.5, .2), 1.1, 9, 0, .15 + .85 * min(1, k), smile=1, sq=.05 * math.sin(6 * t))
        bu(T, t, lt, b, -.42, 1.10, .25, look=(.8, .1), wide=.6, brow=.4, tilt=.07 * math.sin(3 * t), arms=(1.4 + .6 * abs(math.sin(2 * t)), 2.2), blink=lt - 1.3)
        dolly(u, (-.35, -1.75, 1.35), (.25, -1.75, 1.25), (.05, 1.3, 1.12), (.10, 1.3, 1.15), 22, (-.05, .05))
        return {}
    return anim


def s_three(S, T):
    """Three times: I want soup! Three flashes; the Moon looks at the soup pot, puzzled: it did not say that; Burghi already holds a full plate."""
    c = nook()
    m = H.Moon(.26)
    b = H.burghi()
    OK.plate(None, (.18, 1.30, .85), 1.25, U.CREAM())
    cyl(mat("t_sp", (.52, .110, .014), .12, coat=1.), None, (.18, 1.30, .885), .135, .008)
    p = V.lathe("pot", [(0, 0), (.20, 0), (.24, .03), (.25, .24), (.265, .25), (.24, .255), (.235, .04), (0, .03)], H.COPPER(), None, n=80)
    p.location = (-.95, 1.45, .84)

    def anim(t, lt, u):
        c.set(t)
        k = H.codes(u, 3, .10, .06, .06)
        v = seg(u, .58, .70)
        m.set(t, (.72, 1.40, 1.09), (lerp(.0, -.9, v), lerp(.1, -.7, v)), 1.1 + .25 * v, lt - 1.9, .5 * v, .12 + .88 * min(1, k), roll=-.18 * v)
        bu(T, t, lt, b, -.42, 1.02, .30, look=(.7, -.5), wide=1., brow=1, tilt=-.10 * math.sin(4 * t), arms=(1.6, 1.55 + .3 * abs(math.sin(5 * t))), blink=lt - 1.0)
        dolly(u, (.75, -1.55, 1.45), (.20, -1.25, 1.35), (.12, 1.3, 1.10), (.20, 1.3, 1.10), 23, (.06, -.05))
        return {}
    return anim


def s_ask(S, T):
    """And how old are you? Ziad measures the Moon with a tailor's tape round its belly; the Moon is ticklish."""
    c = U.Cafe("stage", .85)
    m = H.Moon(.34)
    z = H.ziad((-.62, 1.75, 0), .35)
    tp = [ball(O.INK(), None, (0, 0, 0), .009) for _ in range(16)]
    r = ring(U.SAFF(), None, (0, 0, 0), .352, .016)

    def anim(t, lt, u):
        c.set(t)
        s = .05 * math.sin(12 * t) * seg(u, .2, .4)
        p = (.42, 1.38, .92 + .02 * math.sin(3 * t))
        m.set(t, p, (-.7, .4), .8, lt - 1.1, 0, .35, roll=s, smile=1, sq=.4 * s)
        r.location, r.rotation_euler = (p[0], p[1], p[2] - .05), (.10, .12 + s, .4 * t)
        for i, q in enumerate(tp):
            a = 2 * PI * i / 16 + .4 * t
            q.location = (p[0] + .368 * math.cos(a), p[1] + .368 * math.sin(a), p[2] - .05 - math.sin(.12 + s) * .36 * math.cos(a) + .035 * math.sin(a))
        zi(T, t, z, (.50, -.36, 1.02, 0, .8), (.06, -.44, .92, 0, .8), 1, yaw=.45, pitch=.16, brows=.4, blink=lt - .6)
        dolly(u, (.55, -1.35, 1.05), (.05, -1.45, 1.25), (-.02, 1.55, 1.05), (.0, 1.55, 1.10), 21, (-.05, .06))
        return {}
    return anim


def s_cake(S, T):
    """Four and a half billions! A cake as wide as a table, tier on tier; Burghi on a ladder sticks in candle after candle: a whole forest of them."""
    c = U.Cafe("stage", .55)
    q = random.Random(2)
    tier = [(.95, .05, .34), (.70, .39, .30), (.46, .69, .28), (.24, .97, .24)]
    P_ = []
    for i, (r, z0, h) in enumerate(tier):
        V.lathe("cak", [(0, 0), (r, 0), (r * 1.01, .03), (r, h - .04), (r * .97, h), (0, h)], K.pbr("t_ck%d" % (i % 2), ((.44, .20, .070), (.70, .50, .24))[i % 2], .8, bump=.5, bscale=14), None, n=100).location = (.45, 2.0, z0)
        ring(U.CREAM(), None, (.45, 2.0, z0 + h - .01), r * .97, .035)
        r1 = tier[i + 1][0] + .06 if i < 3 else 0
        for j in range((60, 46, 30, 14)[i]):
            a, d = q.uniform(0, 6.28), math.sqrt(q.uniform(r1 ** 2, (r * .90) ** 2))
            P_.append((.45 + d * math.cos(a), 2.0 + d * math.sin(a), z0 + h))
    for x, y, z in P_:
        K.tube("cnd", [(x, y, z), (x, y, z + .13)], .010, (U.SAFF(), U.TEAL(), U.TERRA())[int(100 * abs(x)) % 3])
    F = W.Dots(len(P_), (1, .62, .16), 5., "flm")
    Pn = np.array(P_) + (0, 0, .16)
    K.light("POINT", (.45, 1.2, 1.55), 60, (1, .62, .22), .4)
    b = H.burghi()
    for x in (-.92, -.52):
        K.tube("ldr", [(x, 1.62, 0), (x, 1.95, 1.35)], .022, O.WOOD(0))
    for i in range(5):
        K.tube("ldr", [(-.92, 1.67 + .062 * i, .2 + .25 * i), (-.52, 1.67 + .062 * i, .2 + .25 * i)], .016, O.WOOD(1))

    def anim(t, lt, u):
        c.set(t)
        n = len(P_)
        k = np.clip(u * 1.6 * n - np.arange(n)[::-1], 0, 1)
        F.set(Pn + np.stack([.004 * np.sin(9 * t + np.arange(n)), 0 * k, .004 * np.sin(13 * t + 2 * np.arange(n))], -1), (.017 + .003 * np.sin(17 * t + np.arange(n))) * k)
        bu(T, t, lt, b, -.70, 1.66, .50, z=.66, look=(.8, .1), wide=.9, brow=.6, tilt=.08 * math.sin(3 * t), arms=(1.4, 1.7 + .5 * abs(math.sin(5 * t))), blink=lt - 1.2)
        dolly(u, (-.95, -1.75, .80), (.35, -1.95, 1.75), (.05, 1.9, .85), (.12, 1.9, .95), 19, (.07, -.06))
        return {}
    return anim


def s_candles(S, T):
    """And it never had a birthday: the Moon in a much too small paper hat before the wall of candles; it takes a deep breath, blows; ONE candle goes out."""
    c = U.Cafe("stage", .5)
    m = H.Moon(.34)
    V.lathe("hat", [(.13, 0), (.0, .30)], U.TEAL(), m.S, n=50).location = (.05, .0, .335)
    ball(U.SAFF(), m.S, (.05, 0, .64), .035)
    q = np.random.default_rng(4)
    X = np.array([(-1.1 + .15 * i + .03 * (j % 2), 1.55 + .20 * j, .0) for j in range(4) for i in range(16)])
    for i, (x, y, z) in enumerate(X):
        K.tube("cnd", [(x, y, .30), (x, y, .62 + .05 * (i % 3))], .018, (U.SAFF(), U.TEAL(), U.TERRA(), U.CREAM())[i % 4])
    box(K.pbr("t_ck1", (.70, .50, .24), .8, bump=.5, bscale=14), None, (.03, 1.85, .18), (2.7, .95, .26), bevel=.05)
    F = W.Dots(len(X), (1, .62, .16), 5., "flm")
    K.light("POINT", (0, 1.2, .95), 46, (1, .62, .22), .3)
    SM = W.Dots(10, (.55, .50, .42), .2, "smk")

    def anim(t, lt, u):
        c.set(t)
        a, b = ease(seg(u, .25, .50)), seg(u, .52, .72)
        m.set(t, (.0, 2.75 - .15 * b, 1.02 + .04 * a), (0, -.5), 1 + .3 * a - .75 * (0 < b < 1), lt - .8, .25 * seg(u, .8, .9), .30, sq=-.10 * a + .16 * seg(u, .52, .56), nod=.14 + .10 * b, smile=1)
        n = len(X)
        out = np.ones(n)
        out[23] = 1 - seg(u, .60, .62)
        w = .05 * math.sin(PI * b)
        F.set(X + np.stack([.006 * np.sin(9 * t + np.arange(n)), 0 * out - w, .66 + .05 * (np.arange(n) % 3) - .3 * w], -1), (.026 + .004 * np.sin(17 * t + np.arange(n))) * out)
        j = np.arange(10)
        z = np.clip((u - .62) * 6 - j * .12, 0, 2)
        SM.set(np.stack([X[23, 0] + .03 * np.sin(5 * z + j), X[23, 1] + 0 * z, .72 + .28 * z], -1), .014 * (z > 0) * (1 + z))
        dolly(u, (-.55, -.65, 1.25), (.25, -.35, 1.10), (0, 2.2, .86), (.05, 2.2, .86), 21, (-.06, .05))
        return {}
    return anim


def s_born(S, T):
    """And where were you born? Ziad holds a globe on one palm and the Moon on the other like on scales; the Moon shrugs with its whole body."""
    c = U.Cafe("window", .85)
    z = H.ziad((0, 1.7, 0), 0)
    e = G.earth((0, 0, 0), .19)
    m = H.Moon(.16)

    def anim(t, lt, u):
        c.set(t)
        s = .06 * math.sin(2.2 * t)
        a = seg(u, .55, .65) * (1 - seg(u, .75, .85))
        zi(T, t, z, (.48, -.42, 1.08 + s, 0, .3), (-.48, -.42, 1.08 - s, 0, .3), 1, yaw=.45 * math.sin(1.4 * t), pitch=.10, brows=.8, blink=lt - .9)
        G.aim(e, 30 + 30 * t, 15)
        e.location = (.50, 1.25, 1.36 + s)
        m.set(t, (-.50, 1.25, 1.34 - s + .04 * a), (.5, .3), 1.1, lt - .5, .3, .45, sq=-.25 * a, roll=.25 * a)
        dolly(u, (-.35, -1.25, 1.15), (.35, -1.25, 1.25), (0, 1.6, 1.25), (0, 1.6, 1.27), 22, (.05, -.05))
        return {}
    return anim


def s_noise(S, T):
    """I heard a loud noise: a shadow play on the sail: Burghi beats two pot lids together; behind him the shadow of two round things that meet; everything on the shelf jumps."""
    c = U.Cafe("stage", .55)
    b = H.burghi()
    L = [V.lathe("lid", [(0, .07), (.08, .065), (.26, .02), (.30, 0), (.30, -.012), (.25, .005), (0, .05)], H.COPPER(), None, n=80) for _ in (0, 1)]
    K.light("SPOT", (.1, -2.4, .75), 700, (1, .78, .44), .02, (0, 2.8, 1.5), None, 60).visible_glossy = False

    def anim(t, lt, u):
        c.set(t, wind=.04)
        k = 1 - abs(math.sin(PI * min(1, max(0, (u - .10) / .28)) + (0 if u < .38 else 0))) if u < .38 else .85 * ease(seg(u, .38, .7))
        k = lerp(.55, .02, ease(seg(u, .12, .30))) if u < .32 else lerp(.02, .50, ease(seg(u, .32, .75)))
        h = max(0, lt - .30 * lt / max(u, 1e-3))
        s = math.exp(-5 * h) * (h > 0)
        bu(T, t, lt, b, 0, 1.55, 0, look=(0, .1), wide=1.2, brow=1, tilt=.05 * s * math.sin(40 * t), arms=(1.75, 1.75), blink=lt - 1.6, shake=s)
        for q, o in zip((-1, 1), L):
            o.location = (q * (.20 + k), 1.20, 1.18 + .02 * s * math.sin(50 * t))
            o.rotation_euler = (0, q * PI / 2 + .1 * s * math.sin(60 * t + q), 0)
        dolly(u, (.55, -1.45, 1.0), (-.35, -1.60, 1.15), (0, 1.9, 1.20), (0, 1.9, 1.25), 21, (.05, -.05))
        return {}
    return anim


def s_alone(S, T):
    """Then I found myself here: tiny, the Moon hangs alone in the big black; a slow turn round it; one tear floats off."""
    P.air("spc32", .8)
    O.stars(700, big=2.2)(0)
    m = H.Moon(.42)
    d = ball(mat("t_tea", (.10, .42, .44), .05, coat=1.), None, (0, 0, 0), .035)

    def anim(t, lt, u):
        m.set(t, (.0, 5 + .4 * u, 1.2 + .05 * math.sin(1.4 * t)), (.5 * math.sin(1.3 * t), .3), 1.05, lt - 1., .85, .06, roll=.14 * math.sin(.8 * t))
        d.location = (.26 + .25 * u, 4.55 - .2 * u, 1.08 + .30 * u)
        d.scale = (.035 * min(1, 5 * u),) * 3
        a = lerp(-.35, .30, u)
        cam((3.4 * math.sin(a), 5.2 - 4.4 * math.cos(a) - .5 * u, 1.3 + .3 * u), (.0, 5.2, 1.2), 20, roll=.10 - .16 * u)
        return {}
    return anim


def s_name(S, T):
    """And what is your mother's name? Ziad sits cross-legged on the counter edge, eye to eye with the Moon, a finger on his chin."""
    c = U.Cafe("window", .8)
    z = H.ziad((-.55, 1.75, 0), .55)
    m = H.Moon(.30)
    P.table(.55, 1.55, .72, .52)

    def anim(t, lt, u):
        c.set(t)
        m.set(t, (.55, 1.50, 1.03), (-.9, .25), 1.1, lt - .9, .4, .35, yaw=-.5, roll=.06 * math.sin(2 * t))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.10, -.34, 1.30, .3, .9), 1, yaw=.75, pitch=.12, brows=.6, blink=lt - .4)
        dolly(u, (.10, -1.15, 1.35), (.35, -.95, 1.20), (.02, 1.6, 1.18), (.05, 1.6, 1.16), 23, (.04, -.05))
        return {}
    return anim


def s_star(S, T):
    """Her name is Theia: the Moon beams on the ceiling a picture of light: round, with two kind eyes; Burghi reads it from below, claws folded, moved."""
    c = U.Cafe("stage", .4)
    m = H.Moon(.25)
    b = H.burghi()
    p = H.Planet(.52, "theia", face=.9)
    K.light("POINT", (.2, 1.3, 1.75), 26, (1, .66, .28), .2)

    def anim(t, lt, u):
        c.set(t)
        k = ease(seg(u, .10, .40))
        m.set(t, (-.02, 1.10, .27), (.2, .95), 1.15, lt - 1.2, .1, .8, nod=-.45, smile=1)
        p.set(t, (.55, 2.1, 1.78 + .03 * math.sin(1.5 * t)), .5 * t, (-.5, -.7), 1., lt - .9, sq=0)
        p.E.scale = (k + .001,) * 3
        bu(T, t, lt, b, -.72, 1.6, .35, look=(.7, .7), wide=1., brow=.8, tilt=.12, nod=-.12, arms=(1.45, 1.6), blink=lt - 1.5)
        dolly(u, (-.25, -1.75, .75), (.15, -1.85, .95), (.0, 1.7, 1.10), (.02, 1.7, 1.14), 20, (-.07, .05))
        return {}
    return anim


def s_mars(S, T):
    """A whole planet, as big as Mars! Space: Theia glides past us, huge, warm, with bands of garnet and ochre; beside her the red-brown Mars, the same size; the two nod to each other."""
    P.air("spc32", 1.)
    O.stars(700, big=2.4)(0)
    p = H.Planet(1.75, "theia")
    q = H.Planet(1.75, "sand", eyes=True)

    def anim(t, lt, u):
        p.set(t, (lerp(-2.6, -1.95, ease(u)), 7.2, 1.3), .25 * t, (.8, .1), 1., lt - 1.4, tilt=.06 * math.sin(t))
        q.set(t, (lerp(4.6, 2.15, ease(seg(u, .25, .75))), 7.8, 1.2), -.2 * t, (-.8, .1), .8, lt - 2.2, tilt=-.05)
        dolly(u, (-1.4, .4, .6), (.35, -.6, 1.7), (-1.0, 7.2, 1.3), (.1, 7.2, 1.25), 19, (.10, -.05))
        return {}
    return anim


def s_pocket(S, T):
    """And how do you lose a planet of this size? Burghi turns his pockets out: a key, a sock, a clock, a carrot... no planet; the Moon looks into the bag."""
    c = U.Cafe("stage", .85)
    b = H.burghi()
    m = H.Moon(.25)
    q = random.Random(3)
    cr = [K.prim("cone", "car", mat("t_car", (.86, .28, .02), .5), None, radius1=.05, radius2=.01, depth=.26, vertices=30),
          O.keyr(None, 1.1), ball(U.SAFF(), None, s=.07), P.spoon((0, 0, 0), (0, 0, 0), None, 1.3), P.cup((0, 0, 0), .9), ball(U.TEAL(), None, s=.055)]

    def anim(t, lt, u):
        c.set(t)
        d = lt / max(u, 1e-3)
        for i, o in enumerate(cr):
            h = lt - (.10 + .12 * i) * d
            x = (-1) ** i * (.35 + .12 * i)
            z = max(.05, .75 + 2.1 * h - 4.2 * h * h) if h > 0 else -3
            o.location = (x * min(1, 1.6 * max(0, h)) - .05, 1.40 - .25 * min(1, max(0, h)), z)
            o.rotation_euler = (4 * min(h, .75), 3 * min(h, .75) + i, i)
        m.set(t, (.78, 1.35, .26), (-.8, .3), 1.15, lt - .8, .3, .35, roll=.08 * math.sin(3 * t))
        bu(T, t, lt, b, -.10, 1.62, .08, look=(.5 * math.sin(3 * t), -.7), wide=.8, brow=.8, tilt=.12 * math.sin(4 * t), nod=.10, arms=(1.1 + .8 * abs(math.sin(5 * t)), 1.1 + .8 * abs(math.cos(5 * t))), blink=lt - 1.7)
        dolly(u, (-.45, -1.75, 1.05), (.25, -1.75, .90), (.05, 1.5, .78), (.12, 1.5, .74), 21, (.05, -.06))
        return {}
    return anim
