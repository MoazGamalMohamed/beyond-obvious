"""FILM 31, scene 12: a wave in a basin (2019).

Lines: 0 Z and in 2019 they made the same wave... in a basin! | 1 B and where is my duck? | 2 Z a round basin; the waves come from every side | 3 B a wave from here, and a wave from here... | 4 Z it only worked when the two crossed at a large angle | 5 B my duck flew! to the ceiling! | 6 Z and when they saw its shape they remembered an old Japanese picture! | 7 B I saw it! a wave with fingers! | 8 Z perhaps its painter saw... what nobody believed"""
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
SOURCES = [(0, 0, "Oxford"), (2, 2, "Oxford"), (4, 4, "Oxford"), (6, 6, "Oxford")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_hall)), dict(t0=g(0, .60), f=live(s_pool)), dict(t0=w(1) - .3, f=live(s_duck)), dict(t0=w(2) - .3, f=live(s_round)),
            dict(t0=w(3) - .3, f=live(s_two)), dict(t0=w(4) - .3, f=live(s_angle)), dict(t0=g(4, .55), f=live(s_works)), dict(t0=w(5) - .3, f=live(s_ceiling)),
            dict(t0=w(6) - .3, f=live(s_picture)), dict(t0=w(7) - .3, f=live(s_fingers)), dict(t0=w(8) - .3, f=live(s_painter))]


def hall(r=2.6, loc=(0, 5.4, .40), k=1., n=56, gantry=True):
    """The laboratory hall: a round tank, a gantry with lamps, brick walls with high windows. Returns the pool."""
    K.world((.055, .062, .054), 1)
    box(K.pbr("r_lfl", (.22, .19, .13), .5, bump=.25, bscale=14, coat=.4, col2=(.17, .14, .09), cscale=1.6), None, (0, 6, -.26), (26, 26, .10), bevel=0)
    m = K.pbr("r_brk", (.34, .13, .045), .9, bump=.9, bscale=12, col2=(.26, .085, .028), cscale=3)
    box(m, None, (0, 12.5, 3.2), (26, .3, 7.4), bevel=0)
    for s in (-1, 1):
        box(m, None, (s * 8.5, 5, 3.2), (.3, 20, 7.4), bevel=0)
    for i in range(5):
        x = -5.6 + 2.8 * i
        box(glow("r_hwn", (.62, .92, .78), 1.0), None, (x, 12.32, 4.4), (1.5, .05, 2.2), bevel=0)
        for q in (-.38, 0, .38):
            box(U.IRON(), None, (x + q, 12.28, 4.4), (.05, .05, 2.2), bevel=0)
        box(U.IRON(), None, (x, 12.27, 4.4), (1.5, .05, .05), bevel=0)
    for y in (3.6, 7.2) if gantry else ():
        box(U.SAFF(), None, (0, y, 4.9), (17, .22, .30), bevel=.02)
    for i in range(4 if gantry else 0):
        x = -3 + 2 * i
        V.lathe("hlp", [(.05, .3), (.10, .26), (.34, .0), (.32, .0), (.08, .22)], U.TEAL(), None, n=50).location = (x, 3.6, 4.3)
        ball(glow("r_hlb", (1, .74, .40), 7.), None, (x, 3.6, 4.32), .10)
    K.light("AREA", (-3.4, .6, 4.6), 470 * k, (1, .80, .52), 1.8, (0, 5.4, .6)).visible_glossy = False
    K.light("AREA", (4.2, 9.5, 4.8), 340 * k, (.55, .98, .85), 2., (0, 5.4, .5)).visible_glossy = False
    return U.Pool(r, loc, n)


def duck(s=1.):
    """The rubber duck: honey yellow, a rust beak, big eyes. Water line at z = .05. Returns E, set(look, wide)."""
    E = K.empty("dck", (0, 0, 0))
    E.scale = (s,) * 3
    m = K.pbr("r_dck1", (.95, .56, .04), .18, coat=1., sss=.2)
    ball(m, E, (0, .02, .10), (.17, .23, .13))
    ball(m, E, (0, .22, .17), (.07, .12, .08), (.6, 0, 0))
    ball(m, E, (0, -.12, .31), (.125, .125, .125))
    ball(U.TERRA(), E, (0, -.255, .285), (.060, .075, .020))
    for q in (-1, 1):
        ball(m, E, (q * .155, .05, .12), (.04, .13, .075), (0, q * .3, 0))
    Y = []
    for q in (-1, 1):
        e = K.empty("dcy", (q * .055, -.215, .355), E)
        ball(O.IVOR(), e, s=(.040, .025, .046))
        Y.append((e, ball(O.INK(), e, (0, -.018, 0), (.017, .010, .021))))

    def f(look=(0, 0), wide=0., blink=9.):
        for e, p in Y:
            e.scale = (1 + .4 * wide, 1, (1 + .5 * wide) if not 0 <= blink < .13 else .1)
            p.location = (.016 * look[0], -.018, .018 * look[1])
    return E, f


def train(a, k, w, x0=0.):
    """A plane wave running along the angle a (radians)."""
    c, s = math.cos(a), math.sin(a)
    return lambda X, Y, t: np.cos(k * (c * X + s * Y - x0) - w * t)


def s_hall(S, T):
    """They made the same wave: a big hall of brick; in the middle a round tank with coloured paddles all round; the camera flies over the gantry down to it; people in work coats look small."""
    p = hall()
    F_ = [folk(k, (x, y, -.21), r, .95) for k, x, y, r in (("clerk1", -3.5, 4.6, 1.2), ("curator", 3.5, 6.0, -1.3), ("mason", 3.3, 3.8, -.9))]
    h = train(.9, 3.2, 5., 0)

    def anim(t, lt, u):
        p.set(t, lambda X, Y: .05 * h(X, Y, t) + .02 * np.cos(7 * X + 4 * t), lambda b, t: .22 * math.sin(5 * t + 3 * b))
        for i, f in enumerate(F_):
            f.pose(t + i, look=(.3, -.3), a=(.22, -.32, .95 + .06 * math.sin(3 * t + i)), b=(-.22, -.32, .92), blink=(t + i) % 2.7)
        dolly(u, (-5.2, -2.2, 5.6), (-2.2, -.6, 3.5), (0, 6.2, 1.4), (.1, 5.6, .7), 20, (-.16, .05))
        return {}
    return anim


def s_pool(S, T):
    """In a basin! Close over the edge: paddles in rust and yellow bow and push; ripples run away from them into the light; Ziad leans on the rim like at a kitchen sink."""
    p = hall(k=1.05)
    z = U.ziad((.95, 2.35, -.21), PI - .35)
    h = train(PI / 2, 4.6, 6., 0)

    def anim(t, lt, u):
        p.set(t, lambda X, Y: .055 * h(X, Y, t) * (1 + .3 * np.cos(2 * X)), lambda b, t: .30 * math.sin(6 * t) * max(0, -math.sin(b)))
        zi(T, t, z, (.40, -.40, .92, .1, .4), (-.40, -.40, .92, .1, .4), 1, yaw=.55, pitch=.14, brows=.4, blink=lt - .8)
        dolly(u, (-1.9, .25, 1.25), (-.95, .75, 1.75), (.15, 4.4, .45), (.35, 4.6, .45), 21, (-.05, .05))
        return {}
    return anim


def s_duck(S, T):
    """Where is my duck? Burghi with swimming ring and goggles puts a rubber duck on the water; it looks round, very uneasy."""
    p = hall()
    b = U.burghi()
    d, f = duck(1.3)
    rg = ring(U.TERRA(), b, (0, 0, .62), .32, .085)
    h = train(1.1, 4.0, 5., 0)

    def anim(t, lt, u):
        H = lambda X, Y: .035 * h(X, Y, t) + .015 * np.cos(6 * Y - 5 * t)
        p.set(t, H, lambda b_, t: .15 * math.sin(5 * t + b_))
        k = ease(seg(u, .10, .42))
        dx, dy = lerp(-.30, .10, k) + .05 * math.sin(1.2 * t), lerp(-2.55, -1.75, k)
        zz = float(H(np.array([dx]), np.array([dy]))[0])
        d.location = (dx, 5.4 + dy, lerp(1.00, .36 + zz, k) + .15 * math.sin(PI * k))
        d.rotation_euler = (.08 * math.sin(4 * t), .10 * math.sin(3 * t), .25 * math.sin(1.4 * t))
        f((.9 * math.sin(3 * t), .3), seg(u, .5, .7), (lt % 1.7))
        bu(T, t, lt, b, -.72, 2.42, 2.35, z=-.18, look=(.6, -.4), wide=.4, brow=.6, tilt=.06 * math.sin(2 * t), arms=(1.5, 2.1 - .4 * k), blink=lt - .9)
        dolly(u, (.95, .55, 1.15), (.30, .85, 1.35), (-.15, 3.2, .72), (-.10, 3.4, .66), 21, (.05, -.05))
        return {}
    return anim


def s_round(S, T):
    """Waves from every side: from straight above; the paddles run round like a stadium wave; a ring of water closes from the rim to the middle again and again."""
    p = hall(k=1.15, gantry=False)
    d, f = duck(1.2)

    def anim(t, lt, u):
        def H(X, Y):
            r = np.sqrt(X * X + Y * Y) + 1e-6
            return .085 * np.cos(4.2 * r + 6 * t) / np.sqrt(.35 + r) * 1.15
        p.set(t, H, lambda b, t: .32 * math.sin(6 * t + 4.2 * 2.6))
        d.location = (0, 5.4, .36 + .9 * float(H(np.array([0.]), np.array([0.]))[0]))
        d.rotation_euler.z = 1.1 * t
        f((0, .9), 1.)
        a = -.6 + .9 * u
        cam((lerp(-1.4, .5, u), lerp(2.4, 4.0, u), lerp(5.0, 6.8, u)), (0, 5.45, .35), 24, roll=a * .5)
        return {}
    return anim


def s_two(S, T):
    """A wave from here, and a wave from here: Burghi conducts at the rim with both claws; from the left one train, from the right another; where they cross the water is a checked cloth."""
    p = hall(k=1.05)
    b = U.burghi()
    d, f = duck(1.2)
    h1, h2 = train(PI / 2 - 1.05, 4.2, 6., 0), train(PI / 2 + 1.05, 4.2, 6., 0)

    def anim(t, lt, u):
        k1, k2 = ease(seg(u, .08, .3)), ease(seg(u, .45, .68))
        H = lambda X, Y: .075 * (k1 * h1(X, Y, t) * np.clip(1.6 * k1 * 3 - (X + 2.6) * .4, 0, 1) + k2 * h2(X, Y, t))
        p.set(t, H, lambda b_, t: .30 * math.sin(6 * t) * (k1 * max(0, -math.cos(b_)) + k2 * max(0, math.cos(b_))))
        d.location = (0, 5.1, .36 + float(H(np.array([0.]), np.array([-.3]))[0]))
        d.rotation_euler = (.2 * math.sin(6 * t), .25 * math.sin(5 * t), .4 * math.sin(t))
        f((math.sin(6 * t), 0), 1.)
        a1, a2 = max(0, math.sin(PI * seg(u, .05, .35))), max(0, math.sin(PI * seg(u, .45, .80)))
        bu(T, t, lt, b, .0, 2.35, PI + .30 * a1 - .30 * a2, z=-.18, look=(0, .2), wide=.3, brow=.5, tilt=.10 * (a2 - a1), arms=(1.6 + 1.0 * a2, 1.6 + 1.0 * a1), blink=9)
        dolly(u, (-.75, -.65, 2.35), (.60, -.45, 2.65), (0, 4.6, .75), (0, 4.7, .72), 21, (.04, -.04))
        return {}
    return anim


def s_angle(S, T):
    """Only at a large angle: over the tank hang two glowing arrows; first nearly side by side: the water breaks low and tired; then they open like the hands of a clock, wider, wider."""
    p = hall(k=.85)
    ar = []
    for q in (-1, 1):
        e = K.empty("arw", (0, 5.4, .95))
        g = glow("r_aro%d" % (q > 0), ((1, .52, .10), (.16, .85, .62))[q > 0], 1.8)
        K.mesh("arw", [(-.09, -2.35, 0), (.09, -2.35, 0), (.09, -.75, 0), (.24, -.75, 0), (0, -.35, 0), (-.24, -.75, 0), (-.09, -.75, 0)], [tuple(range(7))], g, e, smooth=False)
        ar.append((e, q))
    ac = K.mesh("arc", np.zeros((40, 3)), OK.grid(20, 2), glow("r_arc", (1, .80, .40), 1.2), None, smooth=False)

    def anim(t, lt, u):
        a = math.radians(lerp(12, 60, ease(seg(u, .12, .85))))
        h1, h2 = train(PI / 2 - a, 4.2, 6., 0), train(PI / 2 + a, 4.2, 6., 0)
        g = lerp(.05, .10, seg(u, .3, .9))
        p.set(t, lambda X, Y: g * (h1(X, Y, t) + h2(X, Y, t)) * np.exp(-(X * X + Y * Y) / 5), lambda b_, t: .28 * math.sin(6 * t) * max(0, -math.sin(b_)))
        for e, q in ar:
            e.rotation_euler.z = q * a
            s = 1 + .04 * math.sin(6 * t)
            e.scale = (s, 1, 1)
        v = np.linspace(-a, a, 20)
        A.put(ac, np.concatenate([np.stack([r * np.sin(v), 5.4 - r * np.cos(v), 0 * v + .95], -1) for r in (1.32, 1.40)]))
        dolly(u, (-.95, 1.0, 4.1), (.55, .6, 4.9), (0, 5.0, .55), (0, 5.0, .55), 22, (-.08, .06))
        return {}
    return anim


def spike(X, Y, k):
    """The wave of the crossing: a tall steep peak with a curling edge, k = height."""
    r = np.sqrt((X / 1.5) ** 2 + (Y / .8) ** 2)
    return k * np.exp(-(r / .30) ** 1.25) - .10 * k * np.exp(-((r - .95) / .35) ** 2)


def s_works(S, T):
    """It worked: from the crossing a wave shoots up in the middle, higher and higher, foam on its tip; the people round the tank jump back."""
    p = hall(k=1.1)
    F_ = [folk(k, (x, y, -.21), r, .95) for k, x, y, r in (("clerk1", -3.35, 5.4, 1.4), ("curator", 3.35, 5.9, -1.4))]
    h1, h2 = train(PI / 2 - 1.05, 4.2, 6., 0), train(PI / 2 + 1.05, 4.2, 6., 0)

    def anim(t, lt, u):
        k = 1.75 * ease(seg(u, .10, .48)) * (1 - .55 * ease(seg(u, .72, 1.)))
        p.set(t, lambda X, Y: .07 * (h1(X, Y, t) + h2(X, Y, t)) + spike(X, Y, k), lambda b_, t: .28 * math.sin(6 * t) * max(0, -math.sin(b_)))
        p.jet(seg(u, .40, .95), 1.15)
        for i, f in enumerate(F_):
            j = ease(seg(u, .30, .42))
            f.R.location.x = (-1, 1)[i] * (3.35 + .45 * j)
            f.pose(t + i, look=(0, .5 * j), wide=j, brow=.6 * j, lean=-.14 * j, a=(.30, -.22, .9 + .5 * j), b=(-.30, -.22, .9 + .5 * j), blink=9, bob=.08 * math.sin(PI * seg(u, .28, .42)))
        dolly(u, (-2.6, .2, 1.15), (-1.6, .0, 1.55), (0, 5.4, .95), (0, 5.4, 1.35), 20, (.05, -.06))
        return {}
    return anim


def s_ceiling(S, T):
    """My duck flew to the ceiling! The duck rides up on the tip of the jet, past the lamps, hits the yellow beam with a squeak, and falls into Burghi's hat."""
    p = hall(k=1.1)
    b = U.burghi()
    d, f = duck(1.25)

    def anim(t, lt, u):
        k = 1.6 * math.sin(PI * seg(u, .0, .45)) * (u < .45)
        p.set(t, lambda X, Y: .05 * np.cos(4 * Y - 6 * t) + spike(X, Y, k), lambda b_, t: .2 * math.sin(6 * t))
        p.jet(seg(u, .02, .55), 1.5)
        a = seg(u, .04, .40)
        c = seg(u, .42, .78)
        if u < .42:
            pos = np.array([-.1 + .2 * a, lerp(5.2, 3.6, a), .6 + 4.0 * ease(a)])
            rot = (9 * a, 2 * a, 5 * a)
            sq = 1.
        else:
            pos = np.array([.1 + .62 * c, lerp(3.6, 2.45, c), lerp(4.6, 1.52, c * c)])
            rot = (9 + 3.5 * c, 2 * (1 - c), 5 + 1.6 * c)
            sq = 1 - .45 * math.exp(-40 * (u - .42))
        d.location, d.rotation_euler, d.scale = pos, rot if c < 1 else (12.566, 0, 6.6), (1.25, 1.25, 1.25 * sq)
        f((0, 0), 1., 9)
        j = seg(u, .78, .86)
        bu(T, t, lt, b, .72, 2.40, .15, z=-.18 - .05 * math.sin(PI * j), look=(-.2 * (1 - c), .95 * (1 - j)), wide=1 - .5 * j, brow=.6, nod=-.22 * (1 - j), arms=(2.3 - .5 * j, 2.3 - .5 * j), blink=lt - .88 * lt / max(u, 1e-3))
        q = ease(seg(u, .05, .38)) * (1 - ease(seg(u, .45, .80)))
        cam((lerp(-1.5, -.45, u), lerp(-1.0, -.55, u), 1.1 + .4 * q), (lerp(.0, .45, u), 3.6, 1.25 + 1.95 * q), 19, roll=lerp(-.06, .05, u))
        return {}
    return anim


def hoku(par=None, s=1., n=9):
    """A great wave in the manner of an old woodcut: dark blue body, pale bands, claws of foam. Flat paper layers in x-z, faces -y. Returns fingers."""
    E = K.empty("hok", (0, 0, 0), par)
    E.scale = (s,) * 3
    c = [K.pbr("r_hk%d" % i, k, .9, bump=.25, bscale=60) for i, k in enumerate(((.012, .045, .11), (.09, .25, .31), (.78, .70, .52)))]

    def sp(P_, m=140):
        P_ = np.array(P_, float)
        d = np.r_[0, np.cumsum(np.hypot(*np.diff(P_, axis=0).T))]
        u = np.linspace(0, d[-1], m)
        q = np.stack([np.interp(u, d, P_[:, i]) for i in (0, 1)], -1)
        ke = np.ones(11) / 11
        return np.stack([np.convolve(np.pad(q[:, i], 5, "edge"), ke, "valid") for i in (0, 1)], -1)
    back = sp([(-2.2, .10), (-1.75, .75), (-1.35, 1.45), (-.75, 1.95), (-.05, 2.05), (.45, 1.75), (.62, 1.35)])
    belly = sp([(1.3, .05), (.35, .12), (-.30, .45), (-.52, .95), (-.35, 1.35), (.05, 1.52), (.42, 1.42), (.62, 1.35)])

    def poly(a, b, m, y):
        v = np.concatenate([np.stack([a[:, 0], 0 * a[:, 0] + y, a[:, 1]], -1), np.stack([b[:, 0], 0 * b[:, 0] + y, b[:, 1]], -1)])
        o = K.mesh("hok", v, OK.grid(len(a), 2), m, E, smooth=False)
        o.modifiers.new("t", "SOLIDIFY").thickness = .02
    poly(back, belly, c[0], 0)
    for i, (f0, f1) in enumerate(((.12, .24), (.40, .52), (.68, .78))):
        w = np.sin(np.linspace(0, PI, len(back)))[:, None] ** .5
        mid = (f0 + f1) / 2
        poly(back + (belly - back) * (mid + (f0 - mid) * w), back + (belly - back) * (mid + (f1 - mid) * w), c[1], -.03 - .004 * i)
    FG = []
    for i in range(n):
        v = i / (n - 1)
        j = int(lerp(62, 139, v))
        p = back[j]
        e = K.empty("fgr", (p[0], -.07 - .012 * i, p[1]), E)
        k = .85 + .35 * math.sin(2.3 * i)
        a = np.linspace(0, 1, 20)
        x, z = .30 * k * np.sin(2.1 * a), -.34 * k * a ** 1.4 + .10 * np.sin(PI * a)
        w = .085 * k * (1 - a) ** .6 + .006
        o = K.mesh("fgr", np.concatenate([np.stack([x + w, 0 * x, z + w], -1), np.stack([x - w, 0 * x, z - w], -1)]), OK.grid(20, 2), c[2], e, smooth=False)
        o.modifiers.new("t", "SOLIDIFY").thickness = .02
        for q in range(3):
            cyl(c[2], e, (x[-1 - 5 * q] + .05 * q, -.006 - .003 * q, z[-1 - 5 * q] - .03), .035 + .018 * q, .02, (PI / 2, 0, 0), 24, 0)
        FG.append((e, i))
    for i in range(26):
        q = (i * .618) % 1, (i * .755) % 1
        cyl(c[2], E, (.55 + 1.0 * q[0], -.05, 1.0 + 1.05 * q[1]), .012 + .014 * ((i * .37) % 1), .02, (PI / 2, 0, 0), 20, 0)
    return E, FG


def s_picture(S, T):
    """They remembered an old Japanese picture: a paper screen slides open; behind it layers of cut paper: a great wave with claws, narrow boats, a small snowy mountain far away; all moves."""
    K.world((.045, .034, .018), 1)
    K.light("AREA", (-2.8, -1.8, 3.4), 190, (1, .84, .58), 1.6, (0, 2.6, 1.3)).visible_glossy = False
    pp = K.pbr("r_hpp", (.72, .60, .38), .95, bump=.2, bscale=60, col2=(.62, .49, .28), cscale=1.2)
    box(pp, None, (0, 3.7, 1.5), (9, .05, 5), bevel=0)
    mt = K.mesh("fuj", [(-.95, 0, 0), (.95, 0, 0), (.13, 0, .72), (.04, 0, .69), (-.04, 0, .73), (-.13, 0, .70)], [tuple(range(6))], K.pbr("r_hk0", (.012, .045, .11), .9), None, smooth=False)
    mt.location = (.95, 3.4, .62)
    sn = K.mesh("fuj", [(-.42, 0, .42), (-.20, 0, .36), (-.05, 0, .44), (.12, 0, .35), (.40, 0, .43), (.13, 0, .725), (.04, 0, .695), (-.04, 0, .735), (-.13, 0, .705)], [tuple(range(9))], K.pbr("r_hk2", (.78, .70, .52), .9), None, smooth=False)
    sn.location = (.95, 3.38, .62)
    e, FG = hoku(None, 1.05)
    p = U.Paper(1.9, 3, 7.0, .42, .22)
    BT = []
    for i in range(2):
        q = K.empty("hbt", (0, 0, 0))
        a = np.linspace(-1, 1, 30)
        o = K.mesh("hbt", np.concatenate([np.stack([.95 * a, 0 * a, .10 + .26 * a * a], -1), np.stack([.80 * a, 0 * a, -.04 + .20 * a * a], -1)]), OK.grid(30, 2), K.pbr("r_hbt", (.62, .36, .10), .9), q, smooth=False)
        o.modifiers.new("t", "SOLIDIFY").thickness = .02
        for j in range(5):
            ball(K.pbr("r_hhd", (.10, .06, .035), .9), q, (-.45 + .20 * j, -.02, .24), (.05, .02, .055))
        BT.append(q)
    SC = []
    for s in (-1, 1):
        w = K.empty("shj", (0, 1.35, 0))
        box(K.pbr("r_sjp", (.80, .70, .48), .95, sss=.4), w, (0, 0, 1.3), (2.6, .015, 3.4), bevel=0)
        for i in range(5):
            box(O.WOOD(0), w, (-1.3 + .65 * i, -.02, 1.3), (.045, .04, 3.4), bevel=0)
        for i in range(6):
            box(O.WOOD(0), w, (0, -.022, -.2 + .62 * i), (2.6, .036, .04), bevel=0)
        SC.append((w, s))

    def anim(t, lt, u):
        k = ease(seg(u, .06, .38))
        for w, s in SC:
            w.location.x = s * lerp(1.32, 3.7, k)
        p.set(t, 1.2)
        e.location, e.rotation_euler = (-.35 + .10 * math.sin(.9 * t), 2.75, .30 + .05 * math.sin(1.3 * t)), (0, .05 * math.sin(.9 * t + 1), 0)
        for f, i in FG:
            f.rotation_euler.y = .22 * math.sin(2.6 * t + .8 * i)
        for i, q in enumerate(BT):
            q.location = ((.95, -.95)[i] + .12 * math.sin(t + i), (2.40, 2.02)[i], (.66, .56)[i] + .05 * math.sin(1.7 * t + 2 * i))
            q.rotation_euler.y = (.22, -.12)[i] + .10 * math.sin(1.7 * t + 2 * i + 1)
        dolly(u, (-.45, -2.3, 1.2), (.30, -1.35, 1.40), (0, 2.6, 1.2), (.0, 2.6, 1.35), 21, (-.04, .04))
        return {}
    return anim


def s_fingers(S, T):
    """A wave with fingers! Burghi shows them: both claws high over his head, he makes a wave himself; behind him the big paper wave does the same with its foam fingers and pokes his hat."""
    c = U.Cafe("stage", 1.)
    e, FG = hoku(None, .88)
    b = U.burghi()

    def anim(t, lt, u):
        c.set(t)
        e.location = (-.05, 2.15, .02 + .03 * math.sin(2 * t))
        e.rotation_euler.y = .06 * math.sin(2 * t) + .10 * seg(u, .55, .72)
        for f, i in FG:
            f.rotation_euler.y = .45 * math.sin(6 * t + .7 * i)
        s = math.sin(6 * t)
        j = max(0, math.sin(PI * seg(u, .62, .78)))
        bu(T, t, lt, b, .52, 1.45, -.10, z=.04 * abs(s), look=(-.3, .5 * j), wide=.5 + .5 * j, brow=.4, tilt=.14 * s, arms=(2.8 + .25 * s, 2.6 - .25 * s), blink=lt - 1.)
        dolly(u, (.65, -1.45, 1.05), (-.25, -1.65, 1.35), (.05, 1.8, 1.05), (.02, 1.8, 1.10), 21, (.05, -.05))
        return {}
    return anim


def s_painter(S, T):
    """Perhaps its painter saw what nobody believed: evening shore; an old man with a brush sits before his paper; behind him, out at sea, for one breath the same wave stands up, real, and sinks."""
    P.air("har31", 1.15)
    o = U.Ocean(U.GLASSW(0), (-34, 34), (3.2, 80), (210, 190), -.30, 260, pw=1.6)
    A0 = K.mesh("bch", [(-9, -4, .0), (9, -4, .0), (9, 3.6, -.1), (-9, 3.6, -.1)], [(0, 1, 2, 3)], K.pbr("r_bch", (.36, .23, .10), .95, bump=.8, bscale=30, col2=(.28, .17, .07), cscale=2), None)
    K.light("AREA", (-2.4, -1.2, 2.8), 110, (1, .74, .40), 1.2, (0, 1.8, .7)).visible_glossy = False
    f = folk("expert1", (-.55, 1.70, -.22), .75, 1.)
    e = K.empty("pnt", (.35, 1.72, 0))
    box(O.WOOD(1), e, (0, 0, .28), (.95, .52, .05), (.0, 0, 0), bevel=.01)
    for x in (-.42, .42):
        for y in (-.2, .2):
            box(O.WOOD(0), e, (x, y, .12), (.05, .05, .28), bevel=0)
    pg = K.empty("ppp", (0, .12, .62), e)
    pg.rotation_euler.x = -.25
    box(K.pbr("r_hpp", (.72, .60, .38), .95), pg, size=(.86, .012, .60), bevel=0)
    h, FG = hoku(pg, .20, 7)
    h.location = (.02, -.012, -.27)
    h.scale.y = .10
    br = K.empty("brs", (0, 0, 0))
    K.tube("brs", [(0, 0, 0), (-.10, -.05, .26)], .012, O.WOOD(1), br)
    V.lathe("brs", [(0, -.05), (.018, -.01), (.014, .02)], O.INK(), br, n=20)
    l = U.Lantern((-1.45, 2.1, .28), 1., 16, None, .0)

    def anim(t, lt, u):
        k = math.sin(PI * seg(u, .30, .95)) ** 1.5
        o.set(t, .45, (.05 + 3.6 * k, 13.5, 1.0, 3.0, .3), .7, k)
        s = math.sin(3 * t)
        br.location = (.35 + .16 * math.cos(2 * t), 1.68, .66 + .10 * math.sin(3 * t))
        f.pose(t, look=(.6, -.2), brow=.2, nod=.08, lean=.06, a=(.42 + .10 * math.cos(2 * t), -.40, .80 + .08 * s), b=(-.20, -.28, .62), blink=lt - 1.2)
        dolly(u, (-1.15, -1.35, 1.25), (-.15, -1.65, 1.40), (.05, 2.6, .78), (.20, 3.2, .98), 21, (.04, -.03))
        return {}
    return anim
