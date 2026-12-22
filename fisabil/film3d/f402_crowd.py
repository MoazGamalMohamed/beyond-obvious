"""FILM 4, scene 2: the jungle court fills up. One seat stays empty: he is eighty million years late.

Lines: 0 B where are we | 1 Z sixty six million years ago | 2 B and these? | 3 Z the audience. smile! | 4 B whose is that empty seat | 5 Z Stegosaurus's. he is late | 6 B how late | 7 Z he died eighty million years before us |
8 B didn't they live together | 9 Z never! T. rex is nearer to us than to Stegosaurus | 10 B all my toys lied to me | (the gavel) 11 B why doesn't he bang the gavel | 12 Z his arms do not reach | 13 B I'll help him | 14 Z no! don't touch the judge's arm
"""
import math
import random

try:
    import bpy
    import numpy as np
    import cast as C
    import court as Q
    import kit as K
    import space3 as S3
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(7, 7, "USGS"), (9, 9, "USGS")]
TALK = (.42, -.34, 1.28, -.2, .4)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_where)), dict(t0=w(1) - .3, f=live(s_valley)), dict(t0=w(2) - .3, f=live(s_crowd)), dict(t0=w(3) - .3, f=live(s_smile)), dict(t0=w(4) - .3, f=live(s_seat)),
            dict(t0=w(6) - .3, f=live(s_howlate)), dict(t0=w(7) - .3, f=live(s_fossil)), dict(t0=w(8) - .3, f=live(s_toys)), dict(t0=w(9) - .3, f=live(s_ruler)), dict(t0=w(10) - .3, f=live(s_lied)),
            dict(t0=T.we(10) + .25, f=live(s_gavel)), dict(t0=w(11) - .3, f=live(s_why)), dict(t0=w(12) - .3, f=live(s_reach)), dict(t0=w(13) - .3, f=live(s_help)), dict(t0=w(14) - .3, f=live(s_no))]


def place(b, x, y, z=0., yaw=0.):
    b.location, b.rotation_euler = (x, y, z), (0, 0, yaw)


def s_where(S, T):
    """The van's door opens. A boot, a wheel, and grass as high as a robot."""
    h, P = Q.jungle(11, n=44, r0=6.5)
    W = S3.van()
    W["root"].location, W["root"].rotation_euler = (1.5, 2.3, 0), (0, 0, .7)
    z, b = Q.ziad((.55, 0, h(.55, 0)), -.1), Q.burghi(False)
    F = Q.plants([(-1.7, -1.5, 0, .7, "f"), (1.9, -1.3, 0, .75, "p"), (-2.6, .3, 0, 1., "p")], 4)
    B = Q.Bugs(34, ((-3, 3), (-2, 4), (.3, 2.8)), 2)
    Q.lamps(1., (0, 0, 1.2))

    def anim(t, lt, u):
        Q.sway(P + F, t)
        B.move(t)
        S3.van_move(W, t, thrust=.02)
        k = ease(seg(u, .0, .45))
        hands(z, HANG, (HANG[0], (-.36, -.30, 1.05, .9, .3)), k)
        K.face(z, brows=.8, lids=.4, jaw=0, yaw=.35 * math.sin(lt * 1.1), pitch=-.12, blink=lt - .8)
        place(b, lerp(-1.3, -.45, k), .1 - .5 * (1 - k), 0, lerp(.9, .1, k))
        C.act(t, T.amp(t, "B"), look=(math.sin(lt * 2.2), .5), wide=.5, brow=.2, yaw=.5 * math.sin(lt * 1.6), arms=(.5, .9), blink=lt - .5)
        cam((lerp(-1.6, -.2, ease(u)), lerp(-3.3, -4.3, u), lerp(.45, 1.1, u)), (0, 0, lerp(.95, 1.3, u)), 29, roll=lerp(.12, -.04, u))
        return {}
    return anim


def s_valley(S, T):
    """Straight up out of the ferns: a valley, necks above the mist, a river of gold."""
    Q.dusk(sun=(.25, 1, .07))
    f = lambda x, y: 1.1 * K.fbm(x * .10, y * .10, 4, 5) - .9 * math.exp(-((x - 5 * math.sin(y * .10)) / 2.2) ** 2) + 5.5 * K.seg(y, 34, 58) * (.35 + abs(K.fbm(x * .06, y * .05, 7, 5)))
    K.terrain("vl", K.pbr("vlm", (.03, .13, .05), .9, bump=.8, bscale=2, col2=(.12, .14, .02), cscale=.5), (90, 100), 260, f).location.y = 0
    K.prim("cube", "rv", K.pbr("rvm", (.9, .35, .10), .05, 1., emit=(1, .32, .08), es=.30), None, loc=(0, 20, -.62), scale=(40, 40, .02), size=2)
    r = random.Random(9)
    S_ = []
    while len(S_) < 44:
        x, y = r.uniform(-18, 18), r.uniform(6, 34)
        if abs(x - 5 * math.sin(y * .10)) > 3.4:
            S_.append((x, y, f(x, y) - .1, r.uniform(.6, 1.1), "t"))
    P = Q.plants(S_, 9)
    N = [Q.longneck((x, y, f(x, y) - .2), a, s)[0] for x, y, a, s in ((-3.6, 10, .7, .85), (4.6, 13, -.8, .95), (-6.8, 17, .3, 1.05), (7.4, 21, -.4, 1.2))]
    K.light("SUN", (0, 0, 0), 2.6, (1, .52, .25), .05, (.5, -1, -.35))
    K.light("AREA", (-8, -6, 10), 2600, (1, .75, .6), 6, (0, 10, 0))
    fl = K.pbr("pt", (.10, .02, .08), .7)
    BR = []
    for i in range(7):                                                                 # pterosaurs: two wings that beat
        E = K.empty("pt", (0, 0, 0))
        w = [K.mesh("pw", [(0, -.25, 0), (q * 1.5, .1, 0), (0, .35, 0), (q * .7, -.18, .05)], [(0, 3, 2), (3, 1, 2)], fl, K.empty("pq", (0, 0, 0), E)) for q in (-1, 1)]
        K.tube("pb", [(0, -.8, .02), (0, -.2, 0), (0, .5, 0)], .07, fl, E, taper=(.2, 1, .3))
        BR.append((E, w, r.uniform(-3, 3), r.uniform(0, 5), r.uniform(-1, 1)))

    def anim(t, lt, u):
        Q.sway(P, t)
        for i, n in enumerate(N):
            n.rotation_euler.x = .06 * math.sin(t * .8 + i * 1.7)
            n.rotation_euler.y = .05 * math.sin(t * .6 + i)
        for E, w, a, d, c in BR:
            E.location = (-11 + lt * 3.2 + a * 1.4, 15 + d, 7.4 + c + .3 * math.sin(lt * 2 + a))
            E.rotation_euler = (0, 0, PI / 2)
            for o, q in zip(w, (-1, 1)):
                o.parent.rotation_euler.y = q * .55 * math.sin(t * 6 + a)
        k = ease(u)
        cam((lerp(.5, -1.0, k), lerp(-3.5, -1.0, k), lerp(1.2, 6.4, k)), (0, 14, lerp(2.4, 2.9, k)), 26, roll=lerp(-.10, .04, u))
        return {}
    return anim


def crowd(seed=3):
    """Three rows in front of the bench: everybody looks at -y."""
    h, P = Q.jungle(seed, n=50, r0=7.5)
    T1 = [Q.trike((-3.0, 2.2, 0), .25, .85), Q.trike((3.1, 2.6, 0), -.25, .92)]
    G = [Q.longneck((-1.5, 5.0, -.4), .1, .72), Q.longneck((1.9, 5.8, -.4), -.1, .80)]
    B = [Q.baby((x, y, 0), a, s) for x, y, a, s in ((-1.35, .9, .2, 1.0), (-.70, .45, .1, 1.15), (1.15, .55, -.15, 1.05), (1.75, 1.05, -.2, .95), (.25, 1.2, 0, 1.25))]
    return h, P, T1, G, B


def s_crowd(S, T):
    """They all turn their heads at once."""
    h, P, A, G, B = crowd()
    Q.lamps(1.15, (0, 1.5, 1.2))
    Fl = Q.Bugs(30, ((-4, 4), (-1, 4), (.8, 3.6)), 4)
    r = random.Random(1)
    ph = [r.uniform(0, .25) for _ in range(9)]
    r0 = [e[0].rotation_euler.z for e in A + G + B]

    def anim(t, lt, u):
        Q.sway(P, t)
        Fl.move(t)
        for (R, e), p, a in zip(A + G + B, ph, r0):
            k = ease(seg(lt, .35 + p, .75 + p))
            R.rotation_euler.z = lerp(a + (.9 if p > .12 else -.9), a, k)
            for x, q in e:
                x.scale.z = 1 if not .9 + p < lt < 1.03 + p else .1
        for i, (R, e) in enumerate(B):
            R.location.z = .06 * abs(math.sin(t * 5 + i))
        cam((lerp(2.4, .2, ease(u)), lerp(-3.4, -4.6, u), lerp(1.3, 1.9, u)), (lerp(.4, 0, u), 1.6, lerp(1.0, 1.6, u)), 27, roll=lerp(-.09, .04, u))
        return {}
    return anim


def s_smile(S, T):
    """A selfie with the Cretaceous. Everybody shows what they have: some have a lot."""
    h, P, A, G, B = crowd(5)
    z, b = Q.ziad((.50, -1.55, 0), -.10), Q.burghi(False)
    X = Q.Rex(wig=False, robe=False, s=.8)
    X.R.location, X.R.rotation_euler = (.05, 1.25, 2.12), (0, 0, 0)
    Q.lamps(1.1, (0, 0, 1.4))
    fl = K.light("AREA", (0, -4.2, 1.8), 0, (1, .97, .92), .8, (0, 0, 1.3))
    sn = T.w(3, 1) - T.w(3) + .55

    def anim(t, lt, u):
        Q.sway(P, t)
        k = ease(seg(lt, sn - .5, sn - .1))
        f = math.exp(-max(0, lt - sn) * 9) * (lt > sn)
        fl.data.energy = 900 * f
        hands(z, HANG, ((.62, -.62, 1.62, -.5, .5), HANG[1]), ease(seg(lt, .2, .6)))
        K.face(z, brows=.8 * k, lids=.1, jaw=max(T.amp(t, "Z"), .55 * k), yaw=lerp(-.3, 0, k), pitch=-.03, blink=lt - sn - .15)
        place(b, -.35, -1.62, .10 * k, .1)
        C.act(t, .7 * k, look=(0, .1), wide=.6 * k, brow=1, yaw=0, tilt=.16 * k, arms=(2.7 * k, .4), blink=lt - sn - .1)
        X.pose(t, jaw=.10 + .35 * k, look=(0, -.5), lids=.12, wide=.3 * k, pitch=.12, roll=-.12 * k, blink=lt - sn - .2, arms=(.8 * k, .8 * k))
        for i, (R, e) in enumerate(B):
            R.location.z = .10 * abs(math.sin(t * 6 + i)) * k
        cam((lerp(.9, .25, ease(u)), lerp(-3.6, -4.1, u), lerp(1.9, 1.65, u)), (0, 0, 1.38), 27, roll=lerp(.12, .05, u))
        return {}
    return anim


def web(a, b, c, parent=None, n=7):
    """A cobweb in the corner a (towards b and c)."""
    m = K.pbr("wbm", (.92, .90, .95), .4, emit=(.8, .7, .8), es=.18)
    a, b, c = Vector(a), Vector(b), Vector(c)
    R = [a.lerp(b, 1).lerp(a.lerp(c, 1), i / 4) for i in range(5)]
    for p in R:
        K.tube("wb", [a, a.lerp(p, .5) + Vector((0, 0, -.015)), p], .0035, m, parent)
    for j in range(1, n):
        q = j / n
        pts = [a.lerp(p, q) for p in R]
        pts = [x for i, p in enumerate(pts[:-1]) for x in (p, p.lerp(pts[i + 1], .5) + Vector((0, 0, -.02 * q)))] + [pts[-1]]
        K.tube("wb", pts, .0028, m, parent)


def chair(loc=(0, 0, 0)):
    """A stone chair whose back is a row of plates. Nobody has sat in it for a while."""
    E = K.empty("chr", loc)
    st, mo = K.pbr("chs", (.34, .25, .30), .85, bump=.8, bscale=7, col2=(.50, .40, .40), cscale=2.4), K.pbr("chm", (.06, .26, .05), .95, bump=1., bscale=30)
    K.prim("cube", "c0", st, E, loc=(0, 0, .30), scale=(.52, .42, .30), bevel=.09, size=2)
    K.prim("cube", "c1", st, E, loc=(0, .36, .85), scale=(.50, .10, .55), bevel=.08, size=2)
    og = K.pbr("chp", (.95, .30, .05), .5, coat=.3, bump=.4, bscale=12, col2=(.75, .05, .12), cscale=3)
    for i, x in enumerate((-.36, -.12, .12, .36)):
        h = .34 if i in (1, 2) else .25
        o = K.prim("cylinder", "c2", og, E, loc=(x, .36, 1.40 + h * .55), rot=(PI / 2, 0, 0), radius=h, depth=.06, vertices=4, bevel=.015)
        o.scale = (.52, 1, 1)
    for q in (-1, 1):
        K.prim("cube", "c3", st, E, loc=(q * .50, -.02, .70), scale=(.09, .38, .08), bevel=.05, size=2)
    r = random.Random(5)
    for i in range(16):
        K.prim("ico_sphere", "c4", mo, E, loc=(r.uniform(-.5, .5), r.uniform(-.35, .30), .61 + r.uniform(-.01, .01)), scale=(r.uniform(.05, .13), r.uniform(.05, .13), .022), subdivisions=3)
    web((-.50, .26, 1.32), (.10, .22, 1.34), (-.50, -.25, .78), E)
    web((.50, .26, 1.32), (-.05, .22, 1.10), (.50, -.30, .78), E)
    return E


def spider(s=1.):
    E = K.empty("spd")
    m = K.pbr("spm", (.05, .02, .06), .4, coat=.6)
    K.prim("uv_sphere", "p0", m, E, scale=(.055 * s, .065 * s, .06 * s), segments=32, ring_count=20)
    L = []
    for q in (-1, 1):
        for i in range(4):
            a = (i - 1.5) * .42
            L.append(K.tube("p1", [(q * .03 * s, .03 * s * (i - 1.5), .01), (q * .12 * s, .10 * s * math.sin(a), .07 * s), (q * .17 * s, .16 * s * math.sin(a), -.03 * s)], .007 * s, m, E))
    K.tube("p2", [(0, 0, .05 * s), (0, 0, 3.)], .003, K.pbr("spw", (.9, .9, .95), .4, emit=(.8, .7, .8), es=.2), E)
    from sea5 import eyes
    return E, eyes(E, .020 * s, .022 * s, -.055 * s, .015 * s)


def s_seat(S, T):
    """An empty chair between two triceratops. A spider has moved in."""
    h, P = Q.jungle(7, n=40, r0=6.)
    A = [Q.trike((-2.0, .7, 0), .15, .9), Q.trike((2.05, .8, 0), -.2, .9)]
    chair((0, .5, 0))
    X, e = spider(1.)
    Q.lamps(1.1, (0, .4, 1.))

    def anim(t, lt, u):
        Q.sway(P, t)
        X.location = (.16, .05, 1.9 - .75 * ease(seg(u, .25, .7)) + .02 * math.sin(lt * 5))
        X.rotation_euler = (0, 0, .5 * math.sin(lt * 1.8))
        k = ease(seg(lt, T.w(5) - T.w(4), T.w(5) - T.w(4) + .5))
        for (R, ey), q in zip(A, (1, -1)):
            for x, p in ey:
                p.location.x = q * .045 * lerp(0, 1, k)
            R.rotation_euler.y = q * .05 * k
        cam((lerp(-1.1, .25, ease(u)), lerp(-3.9, -2.7, u), lerp(1.5, 1.15, u)), (0, .4, lerp(1.0, 1.02, u)), 29, roll=lerp(.08, -.04, u))
        return {}
    return anim


def s_howlate(S, T):
    """Burghi looks at his wrist, where a watch would be."""
    h, P = Q.jungle(8, n=36, r0=5.5)
    b = Q.burghi(False)
    ch = chair((1.35, 1.0, 0))
    ch.rotation_euler.z = -.3
    Q.lamps(1., (0, 0, 1.1))

    def anim(t, lt, u):
        Q.sway(P, t)
        k = ease(seg(u, .1, .4))
        place(b, -.10, 0, 0, lerp(-.5, .15, k))
        C.act(t, T.amp(t, "B"), look=(lerp(1, -.5, k), lerp(.2, -.7, k)), wide=.2, brow=.9, yaw=lerp(.5, -.15, k), tilt=.10 * k, nod=.12 * k, arms=(lerp(.2, 1.75, k), .2), blink=lt - .4)
        cam((lerp(.9, .1, ease(u)), lerp(-2.0, -2.3, u), lerp(1.0, 1.25, u)), (.08, .1, 1.02), 30, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_fossil(S, T):
    """The ground opens like a layered cake. Far, far down, a skeleton with plates is waiting politely."""
    K.world((.20, .06, .10), .45)
    r = random.Random(3)
    cols = ((.62, .28, .12), (.80, .52, .26), (.42, .10, .10), (.92, .70, .42), (.55, .20, .16), (.30, .10, .16), (.75, .38, .16))
    for i in range(24):
        c = cols[i % 7]
        m = K.pbr("ly%d" % i, c, .9, bump=.8, bscale=5, col2=tuple(x * .72 for x in c), cscale=1.5)
        z = -.55 * i
        f = lambda x, i=i: .16 * math.sin(x * .8 + i * .35) + .07 * math.sin(x * 2.3 + i)
        n = 90
        v = []
        for j in range(n + 1):
            x = lerp(-7, 7, j / n)
            y = .10 * K.fbm(x * 1.4, i * 3.1, 0, 4)
            v += [(x, y, z + f(x)), (x, y + .04, z - .57 + f(x, i + 1))]
        K.mesh("ly", v, [(2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1) for j in range(n)], m)
    bn = K.pbr("bn", (.95, .88, .72), .55, bump=.3, bscale=14, coat=.2)
    E = K.empty("skl", (0, -.12, -10.6))
    sp = [(-1.45, 0, -.42), (-1.0, 0, -.18), (-.4, 0, .22), (.15, 0, .30), (.8, 0, .02), (1.4, 0, -.25), (2.0, 0, -.30)]
    K.tube("sp", sp, .055, bn, E, taper=(1, 1, 1.2, 1.2, 1, .7, .3))
    K.prim("uv_sphere", "sk", bn, E, loc=(-1.62, -.02, -.48), rot=(0, -.3, 0), scale=(.24, .09, .12), segments=40, ring_count=24)
    K.prim("uv_sphere", "se", K.pbr("bnk", (.05, .02, .02), .9), E, loc=(-1.60, -.10, -.43), scale=(.045, .03, .045), segments=24, ring_count=16)
    for i in range(9):
        x = -.75 + .155 * i
        K.tube("rb", [(x, -.02, .16), (x - .08, -.09, -.15), (x + .02, -.04, -.45)], .024, bn, E, taper=(1, 1, .4))
    for x in (-.65, .55):
        K.tube("lg", [(x, -.05, -.1), (x + .08, -.08, -.5), (x - .04, -.06, -.92)], .05, bn, E, taper=(1.2, .8, 1.2))
    for i in range(8):
        x = -1.0 + .30 * i
        h = .30 * math.exp(-((x - .0) / .9) ** 2) + .09
        o = K.prim("cylinder", "pl", bn, E, loc=(x, -.03, .34 - .45 * (x - .1) ** 2 * .5 + h * .7), rot=(PI / 2, 0, 0), radius=h, depth=.045, vertices=4, bevel=.01)
        o.scale = (.62, 1, 1)
    L = K.light("SPOT", (-1.5, -6, -8), 1300, (1, .85, .62), .3, (0, 0, -10.6), angle=34, blend=.8)
    K.light("AREA", (-4, -6, 3), 700, (1, .62, .38), 3, (0, 0, -1))
    K.light("AREA", (4, -5, -6), 330, (.5, .35, 1), 3, (0, 0, -8))
    e2 = T.w(7, 2) - T.w(7) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, .15, e2 + .7))
        E.rotation_euler.y = .02 * math.sin(t * 1.5)
        cam((lerp(1.6, -.3, k), lerp(-4.4, -5.2, k), lerp(-.4, -10.2, k)), (0, 0, lerp(-1.6, -10.45, k)), 30, roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_toys(S, T):
    """Two toys fight in two claws. They have done this every evening for years."""
    h, P = Q.jungle(12, n=34, r0=5.5)
    b = Q.burghi(False)
    X = Q.Rex(wig=False, robe=False, s=.105)
    G, e = Q.stego(s=.16)
    Q.lamps(1., (0, 0, 1.))
    K.light("AREA", (-.8, -2.2, 1.6), 40, (1, .85, .7), .6, (0, -.5, 1.))

    def anim(t, lt, u):
        Q.sway(P, t)
        place(b, 0, 0, 0, .05)
        q = abs(math.sin(lt * 5.2))
        C.act(t, T.amp(t, "B"), look=(.25 * math.sin(lt * 5.2), -.7), wide=.2, brow=-.2, tilt=.08 * math.sin(lt * 2.6), nod=.14, arms=(1.75, 1.75), blink=lt - .7)
        X.R.location = (-.30 + .07 * q, -.60, 1.02 + .03 * q)
        X.R.rotation_euler = (0, .25 * q, PI / 2)
        X.pose(t, jaw=.7 * q, lids=.1, frown=.5, look=(0, 0))
        G.location = (.36 - .06 * q, -.60, .68 + .03 * (1 - q))
        G.rotation_euler = (0, -.20 * q, -PI / 2)
        cam((lerp(-.75, .35, ease(u)), lerp(-2.05, -1.85, u), lerp(1.35, 1.12, u)), (.03, -.3, .98), 33, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_ruler(S, T):
    """One road of time, marked by eggs: a long way from Stegosaurus to the king, a shorter one from the king to us."""
    Q.dusk(top=(.02, .02, .12), mid=(.16, .04, .34), low=(.70, .10, .38), sun=None)
    m = K.pbr("rd", (.95, .72, .36), .6, bump=.4, bscale=8, col2=(.85, .50, .22), cscale=1.2)
    f = lambda q: Vector((-7.3 + 14.6 * q, 1.2 * math.sin(q * 5.2), .35 * math.sin(q * 7)))
    n = 160
    v = []
    for i in range(n + 1):
        p, d = f(i / n), (f(min(1, i / n + .01)) - f(max(0, i / n - .01))).normalized()
        s = Vector((-d.y, d.x, 0)) * .55
        v += [p - s, p + s, p + s - Vector((0, 0, .16)), p - s - Vector((0, 0, .16))]
    K.mesh("road", v, [(4 * i + j, 4 * i + (j + 1) % 4, 4 * i + 4 + (j + 1) % 4, 4 * i + 4 + j) for i in range(n) for j in range(4)], m)
    tot = 146.
    A, Bq = 0., 80. / tot
    eg = [K.pbr("eg%d" % i, c, .3, coat=.7, emit=c, es=.5) for i, c in enumerate(((1, .32, .05), (.02, .62, .60)))]
    EG = []
    for k in range(1, 15):                                                           # an egg for every ten million years
        q = .02 + .96 * k * 10 / tot
        p = f(q)
        o = K.prim("uv_sphere", "eg", eg[0] if k <= 8 else eg[1], None, loc=p + Vector((0, 0, .13)), scale=(.10, .10, .135), segments=36, ring_count=24)
        EG.append((o, q))
    G, _ = Q.stego(s=.42)
    p = f(.02)
    G.location, G.rotation_euler = p, (0, 0, .9)
    X = Q.Rex(robe=True, s=.42)
    p = f(.02 + .96 * Bq)
    X.R.location = p + Vector((0, 0, 3.3 * .42))
    X.R.rotation_euler.z = .35
    z, b = Q.ziad((0, 0, 0), -.4), Q.burghi(False)
    p = f(.98)
    z.scale = (.62,) * 3
    z.location = p + Vector((.05, .25, 0))
    b.scale = (.62,) * 3
    b.location, b.rotation_euler = p + Vector((-.38, -.20, 0)), (0, 0, -.5)
    K.light("AREA", (-5, -6, 6), 900, (1, .75, .55), 3, (0, 0, 0))
    K.light("AREA", (6, -4, 5), 700, (.55, .5, 1), 3, (3, 0, 0))
    K.light("AREA", (0, 6, 4), 500, (1, .3, .6), 3, (0, 0, 0))
    r = random.Random(4)
    for i in range(160):
        a = r.uniform(0, PI)
        K.prim("ico_sphere", "st", bpy.data.materials.get("stm") or K.pbr("stm", (1, 1, 1), .4, emit=(1, .9, .8), es=5.), None, loc=(40 * math.cos(a), r.uniform(20, 36), r.uniform(0, 26)), subdivisions=1, radius=r.uniform(.03, .08))
    a1 = T.w(9, 1) - T.w(9) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, .1, a1 + .5)) * .55 + ease(seg(lt, a1 + .8, a1 + 2.6)) * .45
        for o, q in EG:
            g = seg(k - q, -.03, .03)
            o.scale = (.10 * (.6 + .5 * g), .10 * (.6 + .5 * g), .135 * (.6 + .5 * g))
            o.location.z = f(q).z + .13 + .16 * math.sin(PI * g)
        X.pose(t, look=(.6 if u > .5 else -.6, -.2), lids=.25, yaw=lerp(-.6, .6, ease(seg(u, .45, .6))), blink=lt - 1.8)
        hands(z, HANG, (HANG[0], (-.50, -.32, 1.50, -1.2, .2)), seg(u, .7, .8))
        K.face(z, brows=.6, lids=.1, jaw=T.amp(t, "Z"), yaw=-.3, pitch=-.04, blink=lt - 2.)
        C.act(t, 0, look=(-.7, .2), wide=.4, brow=.5, yaw=-.3, arms=(.3, .3), blink=lt - 1.6)
        cam((lerp(-6.4, 4.6, ease(k)), lerp(-3.1, -3.7, math.sin(PI * k)), lerp(1.5, 1.8, u)), (lerp(-6.0, 5.8, ease(k)), 0, .55), 25, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_lied(S, T):
    """He lets go of the toys. They fall for a very long time."""
    h, P = Q.jungle(12, n=34, r0=5.5)
    b = Q.burghi(False)
    X = Q.Rex(wig=False, robe=False, s=.105)
    G, e = Q.stego(s=.16)
    Q.lamps(1., (0, 0, 1.))
    K.light("AREA", (-.8, -2.2, 1.6), 40, (1, .85, .7), .6, (0, -.5, 1.))
    d = .9

    def anim(t, lt, u):
        Q.sway(P, t)
        place(b, 0, 0, 0, 0)
        k = seg(lt, d, d + .42) ** 2
        C.act(t, T.amp(t, "B"), look=(0, lerp(-.6, .35, seg(lt, d, d + .3))), wide=.5, brow=-1, tilt=.05, nod=lerp(.12, -.06, seg(lt, d, d + .3)), arms=(lerp(1.7, .3, seg(lt, d, d + .5)),) * 2, blink=lt - .5, shake=.3)
        X.pose(t, jaw=.3, lids=.1, look=(0, 0))
        X.R.location, X.R.rotation_euler = (-.32, -.60, lerp(1.12, .16, k)), (0, 1.45 * k, PI / 2)
        G.location, G.rotation_euler = (.38, -.60, lerp(.76, .10, k)), (0, -1.35 * k, -PI / 2)
        cam((lerp(.55, -.1, ease(u)), lerp(-2.0, -2.7, u), lerp(1.45, 1.05, u)), (0, -.1, lerp(1.10, .82, u)), 30, roll=lerp(-.08, .05, u))
        return {}
    return anim


def bench_set(seed=3, n=46):
    h, P = Q.jungle(seed, n=n)
    V = Q.bench()
    J = Q.Rex()
    J.R.location = (0, 1.02, 2.85)
    Q.lamps(1.05, (0, .4, 2.))
    return h, P, V, J


def s_gavel(S, T):
    """Order in the court! He reaches. He stretches. He reaches with his whole body. The gavel does not notice."""
    h, P, V, J = bench_set()
    V.location = (-.12, -.30, 1.66)
    V.rotation_euler.z = 1.2

    def anim(t, lt, u):
        Q.sway(P, t)
        w = math.sin(lt * 15)
        k = ease(seg(u, .05, .25))
        l = ease(seg(u, .35, .55)) * (1 - ease(seg(u, .85, 1)))
        J.R.location = (0, 1.02 - .22 * l, 2.85 - .26 * l)
        J.pose(t, look=(0, -1), lids=.15, frown=.5 * k, pitch=.30 * k, lean=.12 * l, arms=((1.25 + .18 * w) * k, (1.25 - .18 * w) * k), jaw=.10 + .12 * l, coo=.25 * l, blink=lt - .3)
        V.location.x = -.12
        cam((lerp(-1.7, .5, ease(u)), lerp(-3.4, -3.0, u), lerp(2.0, 2.5, u)), (0, .2, lerp(2.05, 2.15, u)), 30, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_why(S, T):
    """Two chins on the edge of the bench."""
    h, P, V, J = bench_set(4, 36)
    V.location = (-.2, -.25, 1.66)
    z, b = Q.ziad((.75, -.95, .38), 2.7), Q.burghi(False)
    st = K.pbr("stp", (.30, .20, .22), .8, bump=.8, bscale=6)
    for x in (-.55, .75):
        K.prim("cylinder", "stp", st, None, loc=(x, -.95, .19), radius=.36, depth=.40, vertices=40, bevel=.05)

    def anim(t, lt, u):
        Q.sway(P, t)
        hands(z, ((.30, -.42, 1.28, .0, .7), (-.30, -.42, 1.28, .0, .7)))
        K.face(z, brows=.5, lids=.2, jaw=0, yaw=lerp(0, .5, ease(seg(u, .3, .6))), pitch=-.10, blink=lt - .8)
        place(b, -.55, -.95, .39, lerp(2.9, 2.2, ease(seg(u, .2, .5))))
        C.act(t, T.amp(t, "B"), look=(-.4, .5), wide=.3, brow=.7, yaw=lerp(0, -.7, ease(seg(u, .2, .5))), arms=(1.5, 1.5), blink=lt - .5)
        w = math.sin(lt * 13)
        J.pose(t, look=(0, -1), lids=.18, frown=.6, pitch=.36, arms=(1.2 + .22 * w, 1.2 - .22 * w), blink=lt - 1.1)
        cam((lerp(-2.2, -1.5, ease(u)), lerp(-2.7, -3.1, u), lerp(2.5, 2.2, u)), (.05, .1, lerp(1.95, 2.05, u)), 28, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_reach(S, T):
    """The arm, the gavel, and the air between them, very close."""
    h, P, V, J = bench_set(5, 30)
    V.location = (-.10, -.36, 1.66)
    V.rotation_euler.z = 1.3
    K.light("AREA", (-1.0, -1.8, 2.8), 45, (1, .85, .7), .5, (0, .2, 1.8))

    def anim(t, lt, u):
        Q.sway(P, t)
        w = math.sin(lt * 12)
        J.R.location = (0, .98, 2.80)
        J.pose(t, look=(0, -1), lids=.2, frown=.3, pitch=.42, arms=(1.0 + .22 * w, 1.0 - .22 * w), blink=lt - .7)
        cam((lerp(-1.35, -.95, ease(u)), lerp(-.9, -1.25, u), lerp(1.95, 2.10, u)), (lerp(.05, 0, u), .22, lerp(1.76, 1.90, u)), 27, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_help(S, T):
    """Burghi rolls along the top of the bench, arms out, full of good will."""
    h, P, V, J = bench_set(6, 36)
    V.location = (.55, -.22, 1.66)
    b = Q.burghi(False)

    def anim(t, lt, u):
        Q.sway(P, t)
        k = ease(seg(u, .05, .8))
        place(b, lerp(-1.55, -.62, k), .02, 1.60, lerp(PI / 2 + .1, PI - .8, k))
        bpy.data.objects["wheel"].rotation_euler.x = -lt * 6
        C.act(t, T.amp(t, "B"), look=(.2, .5), wide=.4, brow=1, yaw=.15, arms=(1.5 + .3 * math.sin(lt * 7), 1.7), nod=-.05, blink=lt - .4)
        J.pose(t, look=(-.7, -.8), lids=lerp(.15, .35, k), frown=.5 * k, pitch=.30, yaw=-.30 * k, arms=(.9, 1.1), blink=lt - .9)
        cam((lerp(-2.6, -1.2, ease(u)), lerp(-2.6, -3.0, u), lerp(2.3, 2.5, u)), (lerp(-.7, -.25, u), .3, 2.18), 28, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_no(S, T):
    """Ziad flies in from the left. Everything stops one finger from the judge's arm."""
    h, P, V, J = bench_set(7, 36)
    V.location = (.75, -.22, 1.66)
    z, b = Q.ziad((-1.6, -.1, 1.60), 1.8), Q.burghi(False)
    c1 = .38

    def anim(t, lt, u):
        Q.sway(P, t)
        k = ease(seg(lt, .0, c1))
        z.location = (lerp(-2.4, -1.12, k), -.05, 1.60 + .28 * math.sin(PI * k))
        z.rotation_euler = (0, 0, 1.95)
        hands(z, ((.10, -.60, 1.30, .0, .3), (-.10, -.60, 1.22, .0, .3)), wob=.5)
        K.face(z, brows=1., lids=.7, jaw=T.amp(t, "Z"), yaw=lerp(0, -.4, seg(u, .5, .65)), pitch=-.05, lean=.10, blink=9)
        place(b, -.52 - .05 * k, .05, 1.60, PI - .9)
        C.act(t, 0, look=(-1, .2), wide=.9, brow=-.9, yaw=lerp(0, -.8, ease(seg(lt, c1, c1 + .2))), arms=(1.55, 1.9), shake=1.2 * (lt > c1))
        g = ease(seg(u, .45, .65))
        J.pose(t, look=(-.5, -.9), lids=lerp(.15, .50, g), frown=1.0 * g, pitch=.30, yaw=-.32, arms=(.8, .8), jaw=.12 * g, blink=lt - 1.0)
        cam((lerp(-1.4, -.5, ease(u)), lerp(-3.3, -2.9, u), lerp(2.7, 2.35, u)), (-.35, .3, 2.32), 28, roll=lerp(.12, -.05, u))
        return {}
    return anim
