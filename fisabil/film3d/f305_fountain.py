"""FILM 3, scene 5: not a tap.

Lines: 0 B Ziad... this is no tap | 1 Z these are fountains, taller than all the mountains of Earth | 2 B hand me the sticky tape | 3 Z the water comes out faster than an aeroplane | 4 B then the BIG tape |
5 Z Burghi, let go of the tape! | 6 B the tape does not let go of ME | 7 Z I have lost my only employee
"""
import math
import random

try:
    import bpy
    import numpy as np
    import cast as C
    import f214_moon as M14
    import kit as K
    import space3 as S3
    import vents as V
    from f303_powder import field, pair
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(1, 1, "NASA"), (3, 3, "NASA")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_edge)), dict(t0=w(0, 1) - .3, f=live(s_reveal)), dict(t0=w(1) - .3, f=live(s_say)), dict(t0=w(1, 2) - .3, f=live(s_peaks)), dict(t0=w(2) - .3, f=live(s_hand)),
            dict(t0=w(3) - .3, f=live(s_race)), dict(t0=w(4) - .3, f=live(s_big)), dict(t0=T.we(4) + .10, f=live(s_stuck)), dict(t0=w(5, 1) - .2, f=live(s_shout)), dict(t0=w(6) - .3, f=live(s_ride)),
            dict(t0=w(7) - .3, f=live(s_lost)), dict(t0=w(7, 2) - .3, f=live(s_cap))]


def CR(x):
    return 2.4 + .8 * math.sin(x * .35) + .25 * math.sin(x * 1.3)


def edge(n=8000, hh=16, sat=(-24, 70, 18), r0=.12, r1=1.9, size=.03, gl=.045):
    """The lip of the tiger stripe: a turquoise chasm right behind the heroes, a wall of fountains out of it."""
    S3.sky(sat, 14)
    g, h = S3.snow(5., flat=0, crack=CR, n=320, size=(44, 44), amp=.45, wide=1.1)
    J = S3.Jets(n, [(-11 + .9 * k, CR(-11 + .9 * k), -3) for k in range(26)], h=hh, size=size, r0=r0, r1=r1, glow_=gl)
    F = S3.Flakes(240, ((-8, 8), (-5, 6), (0, 6)), 4)
    return g, h, J, F


def roll(R=.30, wd=.16, col=(.80, .10, .06)):
    """A roll of sticky tape: origin at its middle, axis along x. Returns root."""
    E = K.empty("tape")
    m, c = K.pbr("tp", col, .28, coat=.9), K.pbr("tc", (.70, .48, .26), .8)
    n = 96
    for q, (a, b, mm) in enumerate(((R * .55, R, m), (R * .46, R * .56, c))):
        v, f = [], []
        for i in range(n):
            t = 2 * PI * i / n
            for x, r in ((-wd / 2, a), (wd / 2, a), (wd / 2, b), (-wd / 2, b)):
                v.append((x, r * math.cos(t), r * math.sin(t)))
        for i in range(n):
            j = (i + 1) % n
            f += [(4 * i + k, 4 * i + (k + 1) % 4, 4 * j + (k + 1) % 4, 4 * j + k) for k in range(4)]
        o = K.mesh("tr%d" % q, v, f, mm, E, smooth=False)
        o.modifiers.new("b", "BEVEL").width = .008
    return E


class Strip:
    """A ribbon of tape through moving points: a flat band, drawn again in every frame."""

    def __init__(s, n=40, wd=.16, col=(.80, .10, .06)):
        s.n, s.w = n, wd
        s.o = K.mesh("strip", [(0, 0, 0)] * (2 * n), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], K.pbr("tp", col, .28, coat=.9), None)

    def move(s, P, side=(1, 0, 0), wave=0., t=0.):
        """P = 3 or 4 control points of a Bezier curve."""
        P = [Vector(p) for p in P]
        d = Vector(side).normalized() * s.w / 2
        v = []
        for i in range(s.n):
            u = i / (s.n - 1)
            q = list(P)
            while len(q) > 1:
                q = [q[k].lerp(q[k + 1], u) for k in range(len(q) - 1)]
            p = q[0] + Vector((0, 1, .4)) * wave * math.sin(u * 14 - t * 22) * math.sin(PI * u)
            v += [p - d, p + d]
        s.o.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        s.o.data.update()


def s_edge(S, T):
    """Four eyes come up over a drift, and everything they see is mirrored in the bowl."""
    g, h, F = field(15., sat=(12, 50, 15), blocks=6)
    z, b = pair(h, .42, -.45, .0, .10)
    K.light("AREA", (0, -5, 2.2), 260, (.35, .85, 1), 3., (0, 0, 1))
    S3.lights(.6, (0, 0, 1.1))
    d = K.terrain("dr", K.pbr("sn", S3.SNOW, .55, bump=.2, bscale=20, sss=.15), (9, 3), 90, lambda x, y: .95 * math.exp(-(y / .55) ** 2) + .06 * K.fbm(x, y * 2, 4))
    d.location = (0, -1.25, h(0, 0) - .30)

    def anim(t, lt, u):
        F.move(t)
        k = ease(seg(lt, .1, .7))
        q = .70 * (1 - k)
        z.location.z = h(.42, 0) - q
        hands(z, ((.44, -.75, 1.02, .2, .5), (-.44, -.75, 1.02, .2, .5)))
        K.face(z, brows=1., lids=.9, jaw=.25 * k, pitch=-.10 - .16 * u, yaw=-.05, blink=9)
        S3.wear(z)
        b.location.z = h(-.45, 0) - q * 1.1
        C.act(t, T.amp(t, "B"), look=(0, .8 * k), wide=k, brow=-.6 * k, arms=(.4, .4), nod=-.10 * k, blink=lt - .3)
        cam((lerp(-1.0, .5, ease(u)), lerp(-4.2, -3.2, u), lerp(1.2, 1.35, u)), (0, 0, 1.30), 31, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_reveal(S, T):
    """Two dots, and in front of them a curtain of water that has no top."""
    g, h, J, F = edge(11000, 26, (-20, 70, 14), size=.045, r1=2.6, gl=.07)
    z, b = pair(h, .5, -.4, PI - .1, PI + .15, -1.2)
    S3.lights(1.6, (0, 0, 1.4), (-6, -6, 5))
    K.light("AREA", (0, 2, .4), 700, (.3, .85, 1), 5, (0, -2, 2))

    def anim(t, lt, u):
        F.move(t)
        J.move(t)
        hands(z, HANG)
        K.face(z, pitch=-.45, brows=1.)
        S3.wear(z)
        C.act(t, T.amp(t, "B"), look=(0, 1), nod=-.35, arms=(.3, .3), wide=1.)
        k = ease(seg(u, 0, .9))
        cam((lerp(-1.6, 1.2, k), lerp(-5.0, -13.5, k), lerp(1.4, 1.0, k)), (0, 0, lerp(1.6, 7.8, k)), lerp(27, 20, k), roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_say(S, T):
    """Ziad in profile against white fire. His hair would stand up if the bowl allowed it."""
    g, h, J, F = edge(9000, 15, size=.026)
    z = S3.ziad((0, 0, h(0, 0)), -.5)
    S3.lights(1., (0, 0, 1.4))
    K.light("AREA", (1.5, 1.6, .8), 160, (.3, .85, 1), 2, (0, 0, 1.4))

    def anim(t, lt, u):
        F.move(t)
        J.move(t)
        hands(z, HANG, (HANG[0], (-.72, -.12, 1.62, -.5, .2)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.9, lids=.6, jaw=T.amp(t, "Z"), yaw=.1, pitch=-.12, blink=lt - .7)
        S3.wear(z)
        cam((lerp(-1.4, .1, ease(u)), lerp(-2.7, -2.2, u), lerp(1.2, 1.5, u)), (-.05, 0, 1.42), 28, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_peaks(S, T):
    """The highest mountains of Earth, in a row, like children being measured; the fountain does not stop at their tops."""
    K.world((.010, .008, .034), 1)
    M14.stars()
    V.glow("w1", (.35, .08, .70), .25, (-12, 34, 12), (26, 2, 18))
    V.glow("w2", (.02, .30, .60), .20, (16, 36, 10), (22, 2, 16))
    rk, sw = [K.pbr("rk%d" % i, c, .85, bump=.5, bscale=6, col2=d, cscale=2) for i, (c, d) in enumerate((((.22, .13, .30), (.10, .07, .18)), ((.42, .16, .10), (.22, .08, .08)), ((.10, .22, .30), (.05, .10, .18))))], K.pbr("sw", S3.SNOW, .5, bump=.2)
    MS = []
    for i, (x, hh, r_) in enumerate(((-6.6, 2.6, 2.0), (-3.9, 3.3, 2.1), (-1.1, 4.0, 2.3))):
        E = K.empty("mt", (x, 0, 0))

        def f(X, Y, i=i, hh=hh, r_=r_):
            q = math.hypot(X, Y) / r_
            return hh * max(0, 1 - q) ** 1.25 * (1 + .30 * K.ridge(X * .9 + i * 7, Y * .9, 3) - .15) + .12 * K.fbm(X * 3, Y * 3, i) * max(0, 1 - q)
        n = 150
        a = K.terrain("m0", rk[i], (2 * r_, 2 * r_), n, f, E)
        c = K.terrain("m1", sw, (2 * r_, 2 * r_), n, lambda X, Y: f(X, Y) + .03 + (0 if f(X, Y) > hh * (.62 + .10 * K.fbm(X * 3, Y * 3, 9)) else -.3), E)
        MS.append((E, hh))
    g, h = S3.snow(8., flat=0, crack=lambda x: 0 * x + 99, n=120, size=(60, 60), amp=.3)
    J = S3.Jets(6000, [(3.4, 0, -.2)], h=17, size=.055, r0=.10, r1=3.0, glow_=0)
    V.glow("jc", (.35, .85, 1), .35, (3.4, .4, 5), (1.2, 1, 6))
    K.light("SUN", (0, 0, 0), 3.2, (1, .94, .84), .03, (.6, .7, -.45))
    K.light("AREA", (6, -4, 3), 700, (.3, .85, 1), 4, (-3, 0, 2))
    d = max(1.2, T.we(1) - T.w(1, 2))

    def anim(t, lt, u):
        J.move(t)
        for i, (E, hh) in enumerate(MS):
            k = seg(lt, .05 + i * .16, .45 + i * .16)
            E.scale = (1, 1, max(1e-3, ease(k) + .14 * math.sin(PI * k)))
        q = ease(seg(lt, .30 * d, d + .2))
        cam((lerp(-7, 2.2, ease(u)), lerp(-11, -15.5, u), lerp(1.2, 5.5, q)), (lerp(-3.2, .6, ease(u)), 0, lerp(1.8, 6.2, q)), lerp(24, 21, u), roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_hand(S, T):
    """A surgeon asks for his scalpel. The scalpel is a roll of tape."""
    g, h, J, F = edge(8000, 15, (20, 60, 16), size=.026)
    z, b = pair(h, .75, -.35, -.55, .25)
    R = roll(.17, .12)
    S3.lights(1., (0, 0, 1.2))
    K.light("AREA", (-1, 1.6, .8), 140, (.3, .85, 1), 2, (0, 0, 1.2))
    c0 = max(.35, T.w(2, 1) - T.w(2) + .3)

    def anim(t, lt, u):
        F.move(t)
        J.move(t)
        k = ease(seg(lt, c0 - .35, c0 + .1))
        hands(z, HANG, (HANG[0], (-.50, -.52, 1.18, .4, .8)), k)
        K.face(z, brows=-.2, lids=-.2, jaw=0, yaw=.45, pitch=.05, blink=lt - .5)
        S3.wear(z)
        C.act(t, T.amp(t, "B"), look=(-.1, .8), brow=.9, wide=.2, nod=-.05, arms=(.1, 1.45), blink=lt - .9)
        R.location = Vector((lerp(.62, .12, k), -.62, lerp(.95, 1.22, k)))
        R.rotation_euler = (t * 1.2, .2, 1.2)
        cam((lerp(1.1, -.9, ease(u)), lerp(-3.1, -2.6, u), lerp(1.0, 1.35, u)), (.12, 0, 1.15), 29, roll=lerp(.09, -.09, u))
        return {}
    return anim


def plane():
    """A small red passenger plane, nose to +z, startled eyes for windows."""
    E = K.empty("plane")
    rd, wh, dk = K.pbr("ar", (.90, .06, .04), .3, coat=.8), K.pbr("aw", (.95, .93, .88), .35, coat=.7), K.pbr("ak", (.02, .05, .12), .1, coat=1.)
    K.prim("uv_sphere", "a0", wh, E, scale=(.42, .42, 1.7), segments=72, ring_count=48)
    for s in (-1, 1):
        K.prim("cube", "a1", rd, E, loc=(s * 1.05, .05, -.15), rot=(0, s * .30, 0), scale=(.85, .05, .30), bevel=.045, size=2)
        K.prim("cube", "a2", rd, E, loc=(s * .42, .05, -1.35), rot=(0, s * .30, 0), scale=(.36, .04, .16), bevel=.035, size=2)
        K.prim("cylinder", "a3", rd, E, loc=(s * 1.0, -.16, .02), radius=.13, depth=.42, vertices=40, bevel=.04)
        K.prim("uv_sphere", "ae", K.pbr("eyw", (1, 1, 1), .06, coat=1.), E, loc=(s * .17, -.33, .85), scale=(.15, .10, .17), segments=40, ring_count=26)
        K.prim("uv_sphere", "ap", K.pbr("eyk", (.01, .01, .02), .04, coat=1.), E, loc=(s * .15, -.42, .89), scale=(.055, .03, .065), segments=32, ring_count=20)
    K.prim("cube", "a4", rd, E, loc=(0, .38, -1.35), scale=(.04, .34, .24), bevel=.035, size=2)
    for k in range(5):
        for s in (-1, 1):
            K.prim("cube", "a5", dk, E, loc=(s * .30, -.27, .35 - .26 * k), rot=(0, 0, s * .8), scale=(.05, .03, .07), bevel=.02, size=2)
    K.prim("torus", "a6", K.pbr("am", (.35, .02, .03), .4), E, loc=(0, -.405, .62), rot=(PI / 2, 0, 0), major_radius=.055, minor_radius=.018, major_segments=40)
    return E


def s_race(S, T):
    """Water against aeroplane, straight up. The plane is sweating."""
    K.world((.010, .008, .034), 1)
    M14.stars()
    V.glow("w1", (.40, .08, .70), .35, (-8, 20, 0), (16, 2, 14))
    V.glow("w2", (.02, .35, .60), .30, (9, 22, 3), (14, 2, 12))
    A = plane()
    J = S3.Jets(5000, [(2.0, .3, -14)], h=30, size=.035, r0=.25, r1=1.1, glow_=0)
    V.glow("jc", (.35, .85, 1), .55, (2.0, .8, -4), (.9, 1, 8))
    hd = K.prim("uv_sphere", "hd", K.pbr("wt", (.35, .85, 1), .05, coat=1., emit=(.04, .30, .45), es=.7), None, scale=(.42, .42, .75), segments=64, ring_count=44)
    LN = [K.prim("cube", "ln", K.pbr("ln", (1, 1, 1), .4, emit=(.6, .8, 1), es=2.), None, scale=(.008, .008, .5), size=2) for _ in range(34)]
    r = random.Random(5)
    LP = [(r.uniform(-5, 5), r.uniform(1, 7), r.random(), r.uniform(.8, 1.6)) for _ in LN]
    D = [K.prim("uv_sphere", "dr", K.pbr("sw", (.5, .85, 1), .05, coat=1.), None, scale=(.04, .04, .07), segments=20, ring_count=14) for _ in range(8)]
    K.light("AREA", (-3, -5, 3), 420, (1, .95, .88), 3, (0, 0, 0))
    K.light("AREA", (3.5, -1, 0), 260, (.3, .85, 1), 3, (-1, 0, 0))

    def anim(t, lt, u):
        J.move(t, speed=1.5)
        p = lerp(.2, -1.6, ease(u))
        A.location = (-1.0 + .03 * math.sin(t * 60), 0, p)
        A.rotation_euler = (0, .05 * math.sin(t * 5), .20)
        hd.location = (2.0 + .05 * math.sin(t * 9), .2, lerp(-1.6, 2.3, ease(u)))
        hd.scale = (.42 + .03 * math.sin(t * 17), .42, .75 + .05 * math.sin(t * 23))
        for o, (x, y, ph, k) in zip(LN, LP):
            o.location = (x, y, 7 - ((ph + t * 1.9 * k) % 1) * 14)
        for i, o in enumerate(D):
            q = (i / 8 + t * 1.6) % 1
            o.location = (-1.0 + (-1) ** i * (.45 + .5 * q), -.3, p + 1.0 - 2.2 * q)
            o.scale = (.04, .04, .07)
        cam((lerp(-2.2, 1.6, ease(u)), -7.6, lerp(-1.8, .4, u)), (.45, 0, lerp(-.2, .3, u)), 28, roll=lerp(-.22, .16, u))
        return {}
    return anim


def s_big(S, T):
    """The BIG tape. He rolls it in from the left like a millstone."""
    g, h, J, F = edge(8000, 15, (-22, 60, 16), size=.026)
    b = S3.burghi()
    b.rotation_euler.z = -.45
    R = roll(1.05, .62)
    S3.lights(1.2, (0, 0, 1.1))
    K.light("AREA", (1, 1.4, .8), 140, (.3, .85, 1), 2, (0, 0, 1.2))

    def anim(t, lt, u):
        F.move(t)
        J.move(t)
        k = ease(seg(lt, 0, .9))
        x = lerp(-3.8, .55, k)
        R.location = (x, .05, h(x, .05) + 1.03)
        R.rotation_euler = (-x / 1.05, 0, PI / 2 + .12)
        b.location = (x - 1.45, -.15, h(x - 1.45, -.15))
        C.act(t, T.amp(t, "B"), look=(.6, .3), brow=.9, wide=.3, tilt=-.12, arms=(1.4, 1.4), nod=.06, blink=lt - .8)
        cam((lerp(-1.2, .5, ease(u)), lerp(-4.9, -4.4, u), lerp(.5, 1.1, u)), (lerp(-1.2, -.25, k), 0, 1.10), 26, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_stuck(S, T):
    """He slaps one end over the crack. For half a second it holds. The tape grows a belly."""
    S3.sky((-22, 60, 14), 13)
    fc = lambda x: .6 + .15 * math.sin(x * 1.7)
    g, h = S3.snow(5., flat=0, crack=fc, n=320, size=(30, 30), amp=.35, wide=.55)
    J = S3.Jets(4000, [(x, fc(x), -2) for x in (-6, -5, -4, -3, 2.6, 3.6, 4.6, 5.6)], h=11, size=.028, r0=.10, r1=1.2, glow_=.14)
    n = 40
    m = K.pbr("tp", (.80, .10, .06), .28, coat=.9)
    P = K.mesh("patch", [(0, 0, 0)] * (n * n), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], m, None)
    P.modifiers.new("s", "SOLIDIFY").thickness = .02
    b = S3.burghi()
    d = max(.45, T.w(5, 1) - T.w(5))
    b.location, b.rotation_euler = (-1.35, -1.05, h(-1.35, -1.05)), (0, 0, .75)
    S3.lights(1.3, (0, 0, .6))

    def anim(t, lt, u):
        J.move(t)
        k = ease(seg(lt, .12, d))
        v = []
        for j in range(n):
            for i in range(n):
                a, c = i / (n - 1), j / (n - 1)
                x, y = lerp(-1.15, 1.5, a), lerp(-.55, 1.75, c)
                z = max(h(x, y), .05) if abs(y - fc(x)) > .7 else .10
                z += 1.35 * k * (math.sin(PI * a) * math.sin(PI * c)) ** .7 + .03 * math.sin(a * 19 + t * 40) * k * math.sin(PI * c)
                v.append((x, y, z + .03))
        P.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        P.data.update()
        C.act(t, 0, look=(.5, -.3 + .8 * k), wide=k, brow=lerp(.8, -.8, k), shake=.8 * k, arms=(.9, .9), blink=9)
        cam((lerp(-2.6, .4, ease(u)), lerp(-5.0, -4.4, u), lerp(1.2, 1.7, u)), (-.2, .3, .85), 27, roll=lerp(.10, -.10, u))
        return {}
    return anim


def s_shout(S, T):
    """Ziad runs up with both arms in the air. In this gravity running is swimming."""
    g, h, F = field(18., sat=(16, 50, 13))
    z = S3.ziad((0, 0, 0), .15)
    P = S3.puff(200, 4, .05)
    S3.lights(1., (0, 0, 1.3))

    def anim(t, lt, u):
        F.move(t)
        y = lerp(1.2, -.5, ease(u))
        q = lt * 6
        z.location = (.25 * math.sin(q * .5), y, h(0, y) + .22 * abs(math.sin(q)))
        z.rotation_euler = (.12 * math.sin(q), .10 * math.cos(q), .15)
        w = .12 * math.sin(q * 1.7)
        hands(z, ((.55, -.25, 1.95 + w, -1., .2), (-.55, -.25, 1.95 - w, -1., .2)))
        K.face(z, brows=.9, lids=.9, jaw=T.amp(t, "Z"), yaw=-.1, pitch=-.08, blink=9)
        S3.wear(z)
        P((0, y + .3, h(0, y)), .2 + .4 * abs(math.cos(q)), .9)
        cam((lerp(-1.3, .8, ease(u)), lerp(-3.3, -2.9, u), lerp(.8, 1.2, u)), (0, y * .4, 1.38), 27, roll=lerp(-.14, .12, u))
        return {}
    return anim


def s_ride(S, T):
    """Straight up, wrapped to the elbows, a red ribbon behind him, the moon shrinking under the wheel."""
    S3.sky((-15, 44, 6), 11)
    g, h = S3.snow(9., flat=0, amp=1.6, size=(150, 150), n=240)
    g.location.z = -30
    K.light("AREA", (.5, 1.4, -2), 260, (.3, .85, 1), 2.5, (0, 0, 1))
    J = S3.Jets(7000, [(0, 1.2, -16), (.8, 1.8, -16), (-.9, 1.6, -16)], h=34, size=.045, r0=.3, r1=2.4, glow_=0)
    V.glow("jc", (.35, .85, 1), .30, (0, 2.4, -2), (2.4, 1, 14))
    b = S3.burghi()
    m = K.pbr("tp", (.80, .10, .06), .28, coat=.9)
    W = K.empty("wrap", (0, 0, 0), b)
    r = random.Random(3)
    for i, (z0, R_, tx, ty) in enumerate(((.62, .30, .25, .1), (.50, .315, -.30, .15), (.74, .26, .1, -.25))):
        n = 60
        v = []
        for k in range(n):
            a = 2 * PI * k / n
            for d in (-.055, .055):
                v.append((R_ * math.cos(a), R_ * math.sin(a), z0 + d + tx * R_ * math.cos(a) + ty * R_ * math.sin(a)))
        K.mesh("wr", v, [(2 * k, 2 * ((k + 1) % n), 2 * ((k + 1) % n) + 1, 2 * k + 1) for k in range(n)], m, W).modifiers.new("s", "SOLIDIFY").thickness = .012
    X = [Strip(50, .16), Strip(50, .16)]
    S3.lights(1., (0, 0, .9))

    def anim(t, lt, u):
        z = .15 * math.sin(t * 7)
        b.location = (.1 * math.sin(t * 5), 0, z)
        b.rotation_euler = (.15 * math.sin(t * 6), .22 * math.sin(t * 4.3), .5 * math.sin(t * 2.2))
        q = math.sin(lt * 13)
        C.act(t, T.amp(t, "B"), look=(.2, -.5), wide=1., brow=-.9, shake=.6, arms=(1.9 + .5 * q, 1.9 - .5 * q), blink=9)
        X[0].move([(.28, 0, .6 + z), (1.2, .5, .2), (.9, .8, -1.6), (1.8, 1.5, -4.5)], (1, 0, .3), .16, t)
        X[1].move([(-.28, 0, .5 + z), (-1.0, .2, .8), (-1.5, .5, -1.0), (-1.2, 1.5, -4.)], (1, 0, -.3), .16, t + 1)
        J.move(t, speed=1.2)
        cam((lerp(1.8, -1.3, ease(u)), lerp(-3.5, -3.0, u), lerp(2.3, 1.5, u)), (0, 0, .72), 25, roll=lerp(.28, -.20, u))
        return {}
    return anim


def s_lost(S, T):
    """A red dot high in the curtain, and a man with his hand over his brow."""
    g, h, J, F = edge(9000, 22, (17, 70, 20), size=.036)
    z = S3.ziad((.35, -1.0, h(.35, -1.0)), 2.6)
    b = S3.burghi()
    b.scale = (.8,) * 3
    X = Strip(40, .3)
    S3.lights(1.3, (0, 0, 1.6), (-5, -6, 5))
    K.light("AREA", (0, 2, .4), 500, (.3, .85, 1), 4, (0, -2, 2))

    def anim(t, lt, u):
        F.move(t)
        J.move(t)
        hands(z, HANG, (HANG[0], (-.22, -.34, 1.98, -.3, 1.2)), ease(seg(lt, .05, .4)))
        K.face(z, pitch=-.55, brows=.5, jaw=T.amp(t, "Z"))
        S3.wear(z)
        p = lerp(4.6, 9.5, u)
        b.location = (-1.6 + .5 * math.sin(t * 2), 1.4, p)
        b.rotation_euler = (t * 2.2, t * 1.3, 0)
        X.move([(-1.6, 1.4, p), (-.6, 1.4, p - 1), (-2.6, 1.5, p - 2.2), (-1.2, 1.6, p - 3.6)], (1, 0, .2), .3, t)
        cam((lerp(2.2, .9, ease(u)), lerp(-5.8, -6.6, u), lerp(.6, .5, u)), (-.4, 0, lerp(2.6, 3.9, u)), 22, roll=lerp(.08, -.07, u))
        return {}
    return anim


def s_cap(S, T):
    """The cap comes down alone, very slowly. He watches it, and it settles on top of his bowl."""
    g, h, F = field(18., sat=(-15, 50, 12))
    z = S3.ziad((0, 0, h(0, 0)), .1)
    E = K.empty("cap")
    rd = K.pbr("cpr", (.85, .05, .04), .5, coat=.3)
    o = K.prim("uv_sphere", "c0", rd, E, scale=(.27, .27, .20), segments=64, ring_count=44)
    K.keep(o, lambda c: c.z > -.05)
    K.prim("cylinder", "c1", rd, E, loc=(0, -.20, -.005), scale=(1, 1.15, 1), radius=.20, depth=.03, vertices=64, bevel=.012)
    K.prim("uv_sphere", "c2", rd, E, loc=(0, 0, .20), scale=(.03, .03, .02), segments=20, ring_count=14)
    S3.lights(1., (0, 0, 1.4))

    def anim(t, lt, u):
        F.move(t)
        k = ease(seg(lt, .1, .5)) * (1 - ease(seg(u, .7, .95)))
        q = min(1, u / .85) ** .8
        hands(z, HANG, ((.17, -.50, 1.20, .8, .9), (-.17, -.50, 1.20, .8, .9)), k)
        E.location = (.16 * math.sin(lt * 2.2) * (1 - q), lerp(-.35, 0, q), h(0, 0) + lerp(2.75, 1.93, q))
        E.rotation_euler = (.30 * math.sin(lt * 2.0) * (1 - q), .35 * math.sin(lt * 2.2 + 1) * (1 - q), lerp(1.2, .15, q))
        p = lerp(-.45, .10, ease(seg(u, .3, 1.)))
        K.face(z, brows=lerp(.8, .2, u), lids=.1, jaw=T.amp(t, "Z"), pitch=p, yaw=0, blink=lt - .9)
        S3.wear(z)
        cam((lerp(.9, -.5, ease(u)), lerp(-2.9, -2.3, u), lerp(1.7, 1.45, u)), (0, -.1, lerp(1.80, 1.62, u)), 27, roll=lerp(.07, -.05, u))
        return {}
    return anim
