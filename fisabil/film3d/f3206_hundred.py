"""FILM 32, scene 6: a hundred mountains.

Lines: 0 B and how big is this thing? | 1 Z each of the two is about twice the Moon! | 2 B a big mother... and a small son | 3 Z thousands of kilometres wide, like a whole continent! | 4 B and is it as tall as a mountain? | 5 Z the big one is taller than a hundred mountains like Everest! | 6 B I remember now... I have an important appointment in the kitchen | 7 Z Burghi! the Moon is looking at you | 8 B all right, all right! I am going down"""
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
SOURCES = [(1, 1, "Caltech"), (3, 3, "Wikipedia"), (5, 5, "Live Science")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_tape)), dict(t0=w(1) - .3, f=live(s_scales)), dict(t0=w(2) - .3, f=live(s_son)), dict(t0=w(3) - .3, f=live(s_wide)),
            dict(t0=w(4) - .3, f=live(s_one)), dict(t0=w(5) - .3, f=live(s_pile)), dict(t0=g(5, .50), f=live(s_hundred)), dict(t0=w(6) - .3, f=live(s_flee)),
            dict(t0=w(7) - .3, f=live(s_look)), dict(t0=w(8) - .3, f=live(s_down))]


def lump(loc, s=1., par=None, seed=1, face=True):
    """One of the two giants as a model of garnet brown clay, with closed eyes."""
    E = K.empty("lmp", loc, par)
    E.scale = (s,) * 3
    n, k = 110, 60
    a, b = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, k))
    f = CO.noise(2.1 * np.cos(a) + seed, 2.1 * np.sin(a) + 2.2 * b, seed)
    r = np.cos(b * PI / 2) ** .62 * (1 + .16 * f) + .10 * np.sin(4 * a) * (1 - b)
    z = .92 * np.sin(b * PI / 2) * (1 + .12 * f * b)
    K.mesh("lmp", np.stack([r * np.cos(a), .72 * r * np.sin(a), z], -1).reshape(-1, 3), OK.grid(n, k), H.GARNET(), E)
    if face:
        for q in (-1, 1):
            K.tube("lme", [(q * .26 + .13 * v, -.665 - .05 * (1 - v * v), .50 - .06 * (1 - v * v)) for v in np.linspace(-1, 1, 9)], .024, mat("t_las", (.055, .018, .010), .9), E, [.4, 1, 1, 1, .4])
        K.tube("lme", [(.10 * v, -.70, .30 - .03 * (1 - v * v)) for v in np.linspace(-1, 1, 7)], .018, mat("t_las", (.055, .018, .010), .9), E, [.4, 1, .4])
    return E


def key(tgt=(0, 2, 1), k=1.):
    K.light("AREA", (-2.2, -1.7, 2.8), 95 * k, (1, .84, .58), 1.2, tgt).visible_glossy = False


def s_tape(S, T):
    """How big? Burghi at the hole lets a measuring tape run down; the reel in his claw spins faster and faster, smoke, the tape does not end."""
    c = U.Cafe("stage", .8)
    H.hole((.35, 2.0, 0), 1.0, .9)
    b = H.burghi()
    D = K.empty("rel", (0, 0, 0))
    cyl(U.SAFF(), D, (0, 0, 0), .15, .09, (PI / 2, 0, 0))
    R = K.empty("rel", (0, -.052, 0), D)
    for i in range(3):
        box(O.INK(), R, (0, 0, 0), (.24, .008, .022), (0, PI / 3 * i, 0), bevel=0)
    tape = box(U.CREAM(), None, (.12, 1.72, .5), (.055, .004, 1.1), bevel=0)
    tk = [box(U.TERRA(), None, (.12, 1.716, 0), (.055, .004, .012), bevel=0) for _ in range(12)]
    D2 = W.Dots(60, (.72, .62, .46), .3, "smk")
    q = np.random.default_rng(4).random((60, 3))

    def anim(t, lt, u):
        c.set(t)
        sp = 2 + 26 * u * u
        sh = .012 * u * math.sin(50 * t)
        D.location = (.12 + sh, 1.72, 1.12)
        R.rotation_euler.y = 1.5 * t + 24 * u ** 3
        for i, o in enumerate(tk):
            o.location.z = 1.02 - ((i / 12 + .3 * t + 3.2 * u ** 3) % 1) * 1.05
        a = (q[:, 0] + .9 * t) % 1
        D2.set(np.stack([.12 + .22 * a * (q[:, 1] - .5) * 2, 1.72 + .1 * q[:, 2], 1.22 + .6 * a], -1), .035 * a * (1 - a) * 3 * seg(u, .4, .8))
        bu(T, t, lt, b, -.42, 2.0, .45, look=(.5, -.6), wide=.7 + .5 * u, brow=.6 + .4 * u, tilt=.06 * math.sin(9 * t) * u, arms=(1.2, 1.7 + sh), blink=lt - 1.)
        dolly(u, (.35, -1.35, 1.75), (.0, -1.05, 1.45), (.0, 2.0, .85), (-.05, 2.0, .92), 22, (-.05, .05))
        return {}
    return anim


def s_scales(S, T):
    """Twice the Moon: huge brass balance scales on the stage; on one side the sleeping lump, on the other one moon after another (clay copies) falls: one is not enough, with two it is level; Ziad pulls the string."""
    c = U.Cafe("stage", .85)
    key((0, 2.4, 1.2))
    K.tube("blc", [(.25, 2.9, 0), (.25, 2.9, 2.15)], .045, U.GOLD())
    cyl(U.GOLD(), None, (.25, 2.9, .05), .34, .10)
    B = K.empty("blb", (.25, 2.84, 2.12))
    K.tube("blb", [(-1.05, 0, 0), (0, 0, .07), (1.05, 0, 0)], .035, U.GOLD(), B, [.6, 1.3, .6])
    ball(U.GOLD(), B, (0, 0, .07), .08)
    PN = []
    for s in (-1, 1):
        e = K.empty("pan", (0, 0, 0))
        for i in range(3):
            a = 2 * PI * i / 3 + .5
            K.tube("pan", [(0, 0, 0), (.44 * math.cos(a), .44 * math.sin(a), -1.05)], .008, U.GOLD(), e)
        V.lathe("pan", [(0, -1.12), (.34, -1.10), (.46, -1.04), (.47, -1.05), (.35, -1.12), (0, -1.14)], U.GOLD(), e, n=70)
        PN.append(e)
    l = lump((0, -.02, -1.11), .44, PN[0])
    M = [H.Moon(.205, None, False) for _ in range(2)]
    z = H.ziad((-1.62, 2.2, 0), .7)

    def anim(t, lt, u):
        c.set(t)
        a = .30 - .15 * ease(seg(u, .20, .30)) - .15 * ease(seg(u, .50, .60)) + .03 * math.sin(6 * t) * math.exp(-8 * max(0, u - .55)) * (u > .2)
        B.rotation_euler.y = -a
        for s, e in zip((-1, 1), PN):
            e.location = (.25 + s * 1.05 * math.cos(a), 2.84, 2.12 + s * 1.05 * math.sin(a))
            e.rotation_euler.y = .05 * math.sin(3 * t + s)
        px, pz = PN[1].location.x, PN[1].location.z
        for i, m in enumerate(M):
            k = seg(u, .08 + .30 * i, .20 + .30 * i)
            m.set(t, (px - .19 + .38 * i, 2.80, pz - .89 + 1.9 * (1 - k * k)), (-.8, .2), .9 + .2 * i, lt - .9 - i, 0, .06, sq=.16 * math.exp(-((k - 1) / .03) ** 2) if u < .22 + .3 * i else 0)
        zi(T, t, z, (.46, -.30, 1.25, .1, .8), RR, 1, yaw=.75, pitch=-.06, brows=.6, blink=lt - 1.3)
        dolly(u, (.55, -2.3, 1.05), (-.10, -2.0, 1.35), (-.05, 2.7, 1.18), (.0, 2.7, 1.20), 21, (.05, -.05))
        return {}
    return anim


def s_son(S, T):
    """A big mother and a small son: a height chart on the wall for children; the Moon stands under it and stretches on tip toe; over it the shadow of the giant fills the curtain; Burghi puts a book under the Moon."""
    c = U.Cafe("stage", .8)
    m = H.Moon(.21)
    b = H.burghi()
    box(U.CREAM(), None, (.50, 2.72, .85), (.36, .03, 1.7), bevel=.01)
    for i in range(9):
        box(U.TERRA() if i % 2 else U.TEAL(), None, (.42, 2.70, .16 + .18 * i), (.18 if i % 2 else .11, .008, .016), bevel=0)
    bk = [box((U.TEAL(), U.TERRA(), U.SAFF())[i], None, (.50, 2.32, 0), (.44, .32, .09), (0, 0, .2 * (i - 1)), bevel=.01) for i in range(3)]
    sh = lump((.4, 2.80, -.2), 2.4, None, 3, False)
    sh.scale = (2.5, .10, 2.5)
    for o in sh.children:
        o.data.materials.clear()
        o.data.materials.append(mat("t_shd", (.022, .010, .006), 1.))
    key((.2, 2.3, .6), .7)

    def anim(t, lt, u):
        c.set(t)
        sh.location.z = lerp(-2.6, -.10, ease(seg(u, .1, .8)))
        n = [seg(u, .15 + .2 * i, .28 + .2 * i) for i in range(3)]
        for i, o in enumerate(bk):
            o.location = (.50 - .9 * (1 - ease(n[i])), 2.32, .045 + .09 * i if n[i] > 0 else -.5)
        z = .21 + .09 * sum(ease(k) for k in n)
        m.set(t, (.50, 2.30, z + .02 * abs(math.sin(5 * t))), (.1, .9), 1.15, lt - 1.3, .15, .35, sq=-.10 * abs(math.sin(5 * t)))
        bu(T, t, lt, b, -.42, 2.0, .5, look=(.6, .2), wide=.7, brow=.4, tilt=-.06, arms=(1.2, 1.3 + .4 * math.sin(6 * t) * (u < .7)), blink=lt - .6)
        dolly(u, (-.45, -1.45, .95), (.2, -1.6, 1.05), (.05, 2.4, .78), (.05, 2.4, .95), 22, (-.05, .05))
        return {}
    return anim


def s_wide(S, T):
    """Thousands of kilometres wide: from above: the Earth's green glassy continent of Africa lies as a wooden cut-out on the sea, and under it the garnet lump slides in like a tray: almost the same size."""
    P.air("gld32", 1.2)
    U.planks(-6, 14, 9)
    import neigh as G_
    pts = []
    for la in np.linspace(37, -35, 74):
        xs = [lo for lo in np.linspace(-18, 52, 141) if G_.land(lo, la) and not (lo > 43 and la < -11) and not (lo > 33.5 + max(0, 30 - la) * .55 and la > 12)]
        if xs:
            pts.append((min(xs), max(xs), la))
    sc = 1 / 26
    v, f = [], []
    for i, (a, b, la) in enumerate(pts):
        for h in (.14, 0):
            v += [((a - 18) * sc, la * sc, h), ((b - 18) * sc, la * sc, h)]
        if i:
            p, q = 4 * (i - 1), 4 * i
            f += [(p, p + 1, q + 1, q), (p, q, q + 2, p + 2), (p + 1, p + 3, q + 3, q + 1)]
    n = 4 * len(pts) - 4
    f += [(0, 2, 3, 1), (n, n + 1, n + 3, n + 2)]
    AF = K.empty("afr", (0, 3.0, 1.0))
    K.mesh("afr", v, f, K.pbr("t_afr", (.10, .28, .085), .6, coat=.5, bump=.8, bscale=8, col2=(.36, .30, .09), cscale=1.6), AF, smooth=False)
    l = lump((0, 0, 0), 1., None, 5, False)
    l.scale = (1.32, 1.75, .55)
    z = H.ziad((-2.1, 3.2, 0), 1.2)
    m = H.Moon(.22)
    key((0, 3, .5), 1.6)

    def anim(t, lt, u):
        k = ease(seg(u, .12, .65))
        AF.location = (.10, 2.95, lerp(.75, 1.25, k) + .03 * math.sin(2 * t))
        AF.rotation_euler = (.10 * math.sin(1.1 * t), .08 * math.sin(1.4 * t), 0)
        l.location = (lerp(4.6, .1, k), 2.95, .0)
        m.set(t, (lerp(1.5, 1.95, k), 1.55, .24), (-.8, .5), 1.2, lt - 1.4, .1, .3)
        zi(T, t, z, (.42, -.42, 1.25, .1, .8), RR, 1, yaw=.7, pitch=.22, brows=.8, blink=lt - .9)
        dolly(u, (.6, -2.6, 4.6), (-.4, -2.4, 3.9), (-.05, 2.7, .5), (-.05, 2.8, .6), 23, (.06, -.06))
        return {}
    return anim


def s_one(S, T):
    """Tall like a mountain? Burghi puts one little Mount Everest on a cafe plate, a napkin flag on it, proud."""
    c = U.Cafe("window", .85)
    b = H.burghi()
    P.table(.25, 1.55, .72, .55)
    OK.plate(None, (.25, 1.48, .735), 1.0)
    e = H.everest(None, (.25, 1.48, .76), .52, 1)
    fl = K.empty("flg", (.25, 1.48, 1.27))
    K.tube("flg", [(0, 0, 0), (0, 0, .16)], .006, O.WOOD(1), fl)
    n = 12
    fv = lambda t: [(.012 * i, .012 * math.sin(.9 * i - 9 * t), .15 - .09 * j - .002 * i) for j in (0, 1) for i in range(n)]
    fo = K.mesh("flg", fv(0), [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], U.SAFF(), fl)
    key((.2, 1.6, 1))

    def anim(t, lt, u):
        c.set(t)
        A.put(fo, np.array(fv(t)))
        k = ease(seg(u, .0, .18))
        e.location.z = .76 + .5 * (1 - k)
        fl.location.z = 1.27 + .5 * (1 - k)
        bu(T, t, lt, b, -.52, 1.85, .45, look=(.7, 0), wide=.6, brow=.7, tilt=-.10, nod=-.05, arms=(1.4, 1.6 + .3 * (1 - k)), blink=lt - 1.)
        dolly(u, (.75, -1.05, 1.25), (.25, -1.15, 1.20), (-.10, 1.7, 1.05), (-.05, 1.7, 1.05), 22, (.05, -.05))
        return {}
    return anim


def s_pile(S, T):
    """More than a hundred: mountains rain down on the plate, one on the other, thud thud thud; the tower grows out at the top of the picture; Burghi's look follows, his neck gets longer."""
    c = U.Cafe("window", .85)
    b = H.burghi()
    P.table(.25, 1.55, .72, .55)
    OK.plate(None, (.25, 1.48, .735), 1.0)
    L = [H.everest(None, (0, 0, -5), .42, i % 5 + 1) for i in range(12)]
    key((.2, 1.6, 1.4))

    def anim(t, lt, u):
        c.set(t)
        hit = 0
        for i, e in enumerate(L):
            a = .02 + .072 * i
            k = seg(u, a - .06, a)
            wob = .035 * i * math.sin(3 * t) * .3
            e.location = (.25 + wob, 1.48, .76 + .26 * i + 3.2 * (1 - k ** 2) if k > 0 else -5)
            e.rotation_euler = (0, .02 * i * math.sin(3 * t), 1.1 * i)
            hit += math.exp(-60 * max(0, u - a)) * (u >= a)
        top = .8 + .26 * 12 * u
        bu(T, t, lt, b, -.55, 1.85, .45, z=.03 * hit, look=(.5, min(1., .1 + 1.3 * u)), wide=.8 + .4 * u, brow=1, tilt=0, nod=-.10 - .42 * u, arms=(1.0, .8 + .8 * u), blink=lt - .8)
        dolly(u, (.7, -1.15, 1.15), (.4, -1.75, .95), (-.05, 1.7, 1.05), (-.02, 1.7, 1.75), 24, (.04, -.05))
        return {}
    return anim


def s_hundred(S, T):
    """A hundred mountains high: outside: the tower of mountains comes out of the cafe roof and goes up through the clouds, tiny moon lamp at the foot; the camera flies up along it; at the very top Ziad sits with a cup of tea."""
    P.air("gld32", 1.5)
    L = []
    for i in range(46):
        e = H.everest(None, (.10 * math.sin(1.9 * i), 5 + .08 * math.cos(2.3 * i), .44 * i), 1.0, i % 5 + 1)
        e.rotation_euler.z = 1.3 * i
        L.append(e)
    q = random.Random(4)
    cm = mat("t_cld", (.92, .70, .44), .95, emit=(1, .60, .26), es=.12)
    CD = []
    for i in range(34):
        e = K.empty("cld", (q.uniform(-7, 7), q.uniform(6.5, 13), q.uniform(3, 19)))
        for j in range(5):
            ball(cm, e, (.5 * (j - 2), .1 * math.sin(j), .10 * math.cos(2 * j)), (.55, .42, .30 + .07 * (j % 2)))
        CD.append((e, e.location.x, q.uniform(.1, .4)))
    z = H.ziad((0, 4.95, 20.45), .15)
    K.light("SUN", (0, 0, 30), 2.6, (1, .80, .50), .1, (6, 14, 24)).visible_glossy = False

    def anim(t, lt, u):
        for e, x, v in CD:
            e.location.x = x + v * t
        zi(T, t, z, (.44, -.36, 1.25, .1, .6), RR, 1, yaw=.2 * math.sin(2 * t), pitch=.35, brows=1, blink=lt - 1.2)
        k = ease(u)
        z_ = lerp(1.2, 21.2, k)
        a = lerp(-.5, .55, u)
        cam((4.8 * math.sin(a), 5 - 5.6 * math.cos(a), z_), (0, 5, z_ + lerp(.9, .25, k)), 24, roll=.08 * math.sin(3 * u))
        return {}
    return anim


def s_flee(S, T):
    """I have an appointment in the kitchen: Burghi rolls backwards past the counter, in his claw a much too small alarm clock, he smiles crookedly; sweat of oil."""
    c = U.Cafe("window", .85)
    b = H.burghi()
    ck = K.empty("alm", (0, 0, 0))
    cyl(U.TERRA(), ck, (0, 0, 0), .085, .05, (PI / 2, 0, 0))
    cyl(U.CREAM(), ck, (0, -.027, 0), .070, .006, (PI / 2, 0, 0))
    box(O.INK(), ck, (0, -.033, .018), (.008, .004, .045), bevel=0)
    box(O.INK(), ck, (.014, -.033, 0), (.035, .004, .008), bevel=0)
    for s in (-1, 1):
        ball(U.GOLD(), ck, (.055 * s, 0, .095), .032)
    dr = [ball(mat("t_oil", (.36, .16, .02), .05, coat=1.), None, (0, 0, -3), (.018, .018, .028)) for _ in range(3)]
    key((0, 2, 1))

    def anim(t, lt, u):
        c.set(t)
        x = lerp(-.45, .95, ease(seg(u, .15, 1)))
        z = .02 * abs(math.sin(9 * t)) * (u > .15)
        bu(T, t, lt, b, x, 1.75, -.25, z=z, look=(-.8, -.1), wide=1., brow=1, tilt=.14, arms=(1.9, 1.35), blink=lt - .7)
        ck.location, ck.rotation_euler = (x + .37, 1.44, .78 + .01 * math.sin(60 * t)), (0, .15 * math.sin(40 * t), .2)
        for i, d in enumerate(dr):
            a = (1.1 * t + i / 3) % 1
            d.location = (x + .26 * (-1 if i == 1 else 1), 1.50, 1.42 - .5 * a)
        dolly(u, (-.05, -1.30, 1.30), (.35, -1.25, 1.2), (-.10, 1.75, .95), (.45, 1.75, .95), 22, (-.06, .05))
        return {}
    return anim


def s_look(S, T):
    """The Moon looks at you: very close: the Moon, huge wet eyes, a trembling mouth, one tear; behind it Ziad with raised brows, arms crossed... open."""
    c = U.Cafe("window", .85)
    m = H.Moon(.34)
    z = H.ziad((-.62, 2.3, 0), .3)
    key((0, 1.6, .9))

    def anim(t, lt, u):
        c.set(t)
        m.set(t, (.28, 1.35, .90 + .015 * math.sin(3 * t)), (-.15, .45), 1.12 + .10 * ease(u), lt - 1.9, .9, .3, roll=-.10 + .04 * math.sin(2 * t), yaw=-.10, tear=seg(u, .35, .95) if u > .35 else -1)
        zi(T, t, z, (.42, -.36, 1.10, .1, .8), RR, 1, yaw=.5, pitch=.12, brows=1., blink=lt - .8)
        dolly(u, (-.30, -.95, 1.25), (.12, -.55, 1.12), (-.08, 1.7, 1.08), (.05, 1.6, 1.02), 22, (.04, -.04))
        return {}
    return anim


def s_down(S, T):
    """All right, I am going down: Burghi ties a soup pot under his arm, a rope round the belly, a dive ring, stands at the rim of the hole; the Moon hops with joy round him, he sighs."""
    c = U.Cafe("stage", .8)
    H.hole((.55, 1.9, 0), 1.0, .9)
    b = H.burghi()
    m = H.Moon(.21)
    r = ring(U.TERRA(), None, (0, 0, 0), .33, .10)
    key((0, 2, 1), .7)

    def anim(t, lt, u):
        c.set(t)
        d = .04 * math.sin(2.2 * t)
        bu(T, t, lt, b, -.38, 2.0, .35, z=0, look=(.5 * math.sin(3 * t), -.5), wide=.6, brow=-.5, tilt=.05 * math.sin(2 * t), nod=.12 * math.sin(2.2 * t), arms=(1.0, 1.1 + .4 * seg(u, .5, .8)), blink=lt - .7)
        r.location, r.rotation_euler = (-.38, 2.0, .50 + d), (.08, .06, 0)
        w = 2.4 * t
        h = abs(math.sin(5 * t))
        m.set(t, (-.38 + 1.0 * math.sin(w), 1.75 - .5 * math.cos(w), .22 + .45 * h), (-.6 * math.sin(w), .3), 1.15, lt - 1.1, 0, .5, sq=.10 * (1 - h), smile=1)
        dolly(u, (.55, -1.6, 1.3), (-.05, -1.45, 1.55), (-.05, 1.9, .78), (.05, 1.9, .72), 22, (.05, -.05))
        return {}
    return anim
