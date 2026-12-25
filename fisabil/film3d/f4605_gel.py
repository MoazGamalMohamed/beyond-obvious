"""FILM 46, scene 5: the tent that does not fall (inside a cell).

Lines: 0 B how did he do it? if my oil dries up I scream! | 1 Z come, let us go into the cell and see! | 2 B it is like a tent full of water! | 3 Z and when the water goes out... the tent falls! | 4 B Ziad! the roof is coming down on us! | 5 Z do not be afraid! here come the wonderful threads! | 6 B they tangle together... and lift the roof! | 7 Z special proteins... turn the inside into a gel! | 8 B a bear stuffed with jelly! I want one!"""
import math
import random

try:
    import aqua as AQ
    import bpy
    import bronze as Z
    import cola as CO
    import frost
    import godwit as P
    import grove as GR
    import kit as K
    import lost as O
    import marac as L
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import plug as Q
    import punch as R
    import taiga as A
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import cam, live
    from lake import rowboat
    from milpa import glow
    from post import CREAM, INK, LEATHER
    import strata as S0
    import taxi as T0
    import iceship as D0
    import circus as C0
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(7, 7, "Live Science")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_scream)), dict(t0=w(1) - .3, f=live(s_enter)), dict(t0=w(2) - .3, f=live(s_full)), dict(t0=w(3) - .3, f=live(s_falls)),
            dict(t0=w(4) - .3, f=live(s_roof)), dict(t0=w(5) - .3, f=live(s_threads)), dict(t0=w(6) - .3, f=live(s_lift)), dict(t0=w(7) - .3, f=live(s_gel)),
            dict(t0=w(8) - .3, f=live(s_jelly))]


def _skin(par=None, y0=2.9, nx=54, ny=22):
    """The cell's skin as a tent roof; put(h(x, y), t): height field from x -3.4..3.4, y y0..9."""
    m = K.pbr("o_csk", (.62, .28, .10), .30, coat=.6, sss=.4, bump=.4, bscale=4, emit=(.6, .25, .08), es=.06)
    o = K.mesh("csk", np.zeros((nx * ny, 3)), OK.grid(nx, ny), m, par)
    X, Y = np.meshgrid(np.linspace(-3.8, 3.8, nx), np.linspace(y0, 9.5, ny))
    KN = [ball(K.pbr("o_ckn", (.80, .50, .13), .35, coat=.5), par, (0, 0, -9), .10) for _ in range(40)]
    r = random.Random(4)
    KP = [(r.randrange(3, nx - 3), r.randrange(1, ny - 2)) for _ in range(40)]

    def put(h, t):
        Z_ = h(X, Y) + .035 * np.sin(1.5 * t + 2 * X + Y)
        A.put(o, np.stack([X, Y, Z_], -1).reshape(-1, 3))
        for k, (i, j) in zip(KN, KP):
            k.location = (X[j, i], Y[j, i], Z_[j, i] - .03)
    return put


def _cell(look="cold46", k=1.1, seed=3):
    """Room in the cell: soft floor, a big kernel, coloured beans and coils that float."""
    P.air(look, k)
    ground((.36, .17, .06), (.24, .10, .035))
    r = random.Random(seed)
    Q = []
    kr = K.pbr("o_krn", (.10, .30, .28), .3, coat=.6, sss=.3, bump=.6, bscale=5)
    o = ball(kr, None, (1.75, 6.9, 1.25), (.95, .9, .90))
    Q.append((o, Vector(o.location), .0, Vector(o.scale)))
    for i in range(16):
        x, y = r.uniform(-3.2, 3.2), r.uniform(4.6, 8.4)
        if (x - 1.75) ** 2 + (y - 6.9) ** 2 < 1.6:
            continue
        E = K.empty("org", (x, y, r.uniform(.35, 2.2)))
        m = (S0.TOM(), MUST(), PETR(), CREAM())[i % 4]
        s = r.uniform(.14, .28)
        ball(m, E, (0, 0, 0), (s * 1.7, s, s))
        K.tube("org", [(s * (-1.35 + .30 * j), -s * .98 + .0 * j, s * .35 * (-1) ** j) for j in range(10)], .018, LEATHER(), E)
        E.rotation_euler = (r.uniform(-.4, .4), r.uniform(-1, 1), r.uniform(-.4, .4))
        Q.append((E, Vector(E.location), r.uniform(0, 6), Vector((1, 1, 1))))
    return Q


def _float(Q, t, a=1., low=1.):
    for o, p, f, s in Q:
        o.location = (p.x + .06 * a * math.sin(.7 * t + f), p.y, max(s.z * (.5 if s.z < 1 else .25), p.z * low + .07 * a * math.sin(.9 * t + 2 * f)))


def _bubbles(n=26, seed=5):
    r = random.Random(seed)
    return [(ball(GLASS(.22), None, (0, 0, -9), 1.), r.uniform(-2.6, 2.6), r.uniform(2.7, 6.), r.random(), r.uniform(.02, .07)) for _ in range(n)]


def _rise(BB, t, top=2.8, on=1.):
    for o, x, y, p, s in BB:
        f = (.22 * t + p) % 1
        o.location, o.scale = (x + .05 * math.sin(3 * t + 9 * p), y, .1 + top * f), (s * on + .0001,) * 3


def s_scream(S, T):
    """Ring at night: Burghi's oil can gives one last drop; he squeaks, stiffens joint by joint, screams soundlessly at the ceiling; Dabdoub oils him with his paw and a drop of water."""
    P.air("tent46", 1.05)
    tent()
    b = master()
    d = Dab()
    OC = K.empty("oil", (0, 0, 0))
    V.lathe("oil", [(0, -.14), (.13, -.14), (.135, -.10), (.11, .02), (.035, .10), (.03, .13), (0, .13)], S0.TOM(), OC, n=50)
    K.tube("oil", [(0, 0, .12), (.03, 0, .24), (.14, 0, .33), (.24, 0, .35)], .014, O.BRASS(), OC, [1.4, 1, .8, .6])
    DR = ball(K.pbr("o_oil", (.35, .19, .03), .06, coat=1.), None, (0, 0, -9), .03)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        dur = lt / max(u, 1e-6)
        k = seg(u, .36, .44)
        sh = .03 * math.sin(44 * t) * k * (1 - seg(u, .8, .86))
        c = Vector((.10, 2.82, 1.62)).lerp(Vector((.20, 2.9, .16)), seg(u, .30, .36) ** 2)
        OC.location, OC.rotation_euler = c, (0, 1.9 - .1 * math.sin(16 * t) * (u < .3) if u < .33 else 1.45, 0)
        f = (u - .16) * dur
        DR.location = c + Vector((.26, 0, -.24 - 2.2 * f * f)) if 0 < f < .6 else (0, 0, -9)
        d.put(t, (.95, 3.0, .02), -.85, up=ease(seg(u, .52, .66)), walk=.6 * (u < .5), look=(-.6, .4), wide=1.15, brow=.8, wave=.6, blink=lt - 1.3, s=.85)
        bu(T, t, lt, b, -.30 + sh, 3.25, .15 + sh, look=(.2 * (1 - k), lerp(-.1, .5, k)), wide=lerp(1.05, 1.7, k), brow=lerp(.4, 1.3, k), tilt=.05 * k + sh, nod=lerp(.05, -.24, k), arms=(lerp(1.4, 2.7, k) + 2 * sh, lerp(2.2, 2.7, k) - 2 * sh), blink=lt - .7)
        dolly(u, (-.35, .15, 1.30), (.20, .65, 1.30), (.0, 3.6, .98), (.05, 3.6, .98), 27, (-.04, .04))
        return {}
    return anim


def s_enter(S, T):
    """Dabdoub as large as a hall: a zip in his side, warm light through the gap; Ziad opens it and climbs in, one leg, then the other; Burghi's hat sticks in the zip."""
    P.air("eve46", 1.0)
    ground((.40, .22, .08))
    n, m = 70, 40
    sk = HONEY()
    a, f = np.meshgrid(np.linspace(-.30, PI + .30, n), np.linspace(-1, 1, m))
    r = (2.75 - .5 * f ** 4) * (1 + .05 * np.cos(3 * PI * f))
    WX, WZ = 4.2 * f, -.35 + r * np.sin(a) * 1.05
    WY = 6.2 - r * np.cos(a) * .95
    K.mesh("hal", np.stack([WX, WY, WZ], -1).reshape(-1, 3), OK.grid(n, m), sk, None)
    # the zip: two brass rails over a glowing gap
    gl = glow("o_zgp", (1, .56, .20), .9)
    n2 = 30
    GP = K.mesh("zgp", np.zeros((n2 * 2, 3)), OK.grid(2, n2), gl, None)
    RL = [K.tube("zrl", [(0, 0, 0)] * n2, .035, O.BRASS(), None) for _ in range(2)]
    TH = [[hb(O.BRASS(), None, (0, 0, -9), (.040, .02, .018), bevel=.004) for _ in range(26)] for _ in range(2)]
    PL = K.empty("zpl", (0, 0, 0))
    hb(S0.TOM(), PL, (0, -.04, -.10), (.055, .015, .12), bevel=.02)
    hb(O.BRASS(), PL, (0, -.02, .04), (.075, .03, .055), bevel=.01)
    z = C0.ziad()
    b = master()
    l = K.light("POINT", (-.1, 2.9, 1.1), 20, (1, .62, .28), .4)
    l.visible_glossy = False
    keylight(1.1, (0, 2.6, 1.3))

    def surf(z_):
        s = min(.999, max(-.999, (z_ + .35) / (2.8875 * 1.05)))
        return 6.2 - 2.8875 * math.sqrt(1 - s * s) * .95 - .05

    def anim(t, lt, u):
        k = ease(seg(u, .08, .40))
        top = lerp(2.15, .30, 0)
        zs = np.linspace(.12, top, n2)
        pz = lerp(top, .20, k)
        w = np.array([.42 * k * math.sin(PI * min(1, max(0, (q - pz) / (top - pz + .01)))) ** .6 if q > pz else .012 for q in zs])
        ys = np.array([surf(q) for q in zs])
        A.put(GP, np.stack([np.stack([-w - .0, ys + .03, zs], -1), np.stack([w, ys + .03, zs], -1)], 1).reshape(-1, 3))
        for q, o in zip((-1, 1), RL):
            A.pts(o, [(q * (w[i] + .02), ys[i], zs[i]) for i in range(n2)])
            for j, e in enumerate(TH[(q + 1) // 2]):
                i = 1 + int(j * (n2 - 2) / 26)
                e.location = (q * (w[i] - .02), ys[i] - .02, zs[i] + .02 * (q > 0))
        PL.location = (0, surf(pz) - .04, pz)
        l.data.energy = 26 * k
        go = ease(seg(u, .46, .80))
        z.location = (lerp(-.78, -.02, go), lerp(3.05, 3.75, go), .10 * math.sin(PI * go))
        s = math.sin(9 * t) * go * (1 - go) * 4
        zi(T, t, z, (lerp(.50, .34, go), -.30, lerp(lerp(1.75, .75, k), 1.35, go), .1, .5), (lerp(-.28, -.34, go), -.26, 1.0 + .1 * s, -.1, .5), 1, yaw=lerp(.55, .1, go), pitch=.10 * go, lean=.08 * go, brows=.8, blink=lt - .9)
        bu(T, t, lt, b, lerp(1.35, 1.02, go), 3.15, -.55, look=(-.7, 0), wide=1.4, brow=1., tilt=.06 * math.sin(3 * t), arms=(1.8, 2.2 + .1 * math.sin(5 * t)), blink=lt - 1.2)
        dolly(u, (.45, -.55, 1.30), (.0, .35, 1.25), (.10, 4.0, 1.25), (.05, 4.0, 1.20), 27, (.05, -.04))
        return {}
    return anim


def s_full(S, T):
    """In the cell: a round hall full of water, coral ropes hold the roof, beans and coils swim by; Burghi swims with his hat as a paddle, a bean bumps him, he bows to it."""
    Q = _cell(seed=3)
    sk_ = _skin()
    for i in range(5):
        x = -2.7 + 1.35 * i
        K.tube("rop", [(x, 5.9, 0), (x + .1, 5.95, 1.4), (x, 6.0, 3.1)], .040, S0.TOM(), None)
    b = master()
    BB = _bubbles()
    BE = K.empty("ben", (0, 0, 0))
    ball(MUST(), BE, (0, 0, 0), (.36, .20, .20))
    K.tube("ben", [(-.28 + .062 * j, -.195, .07 * (-1) ** j) for j in range(10)], .02, LEATHER(), BE)
    be = Eyes(BE, (-.18, -.17, .15), .40)
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        _float(Q, t)
        sk_(lambda X, Y: 3.0 - .05 * X ** 2 + .12 * np.cos(2.2 * X), t)
        _rise(BB, t)
        k = ease(seg(u, .0, .5))
        hit = seg(u, .54, .60)
        x = lerp(-1.35, -.20, k) - .14 * ease(hit)
        BE.location = (lerp(2.2, .52, ease(seg(u, .1, .58))) + .5 * ease(seg(u, .62, 1.)), 3.0, 1.15 + .08 * math.sin(2 * t))
        BE.rotation_euler = (0, .10 * math.sin(3 * t), 0)
        be.put(look=(-.6, .1), wide=1.2, brow=.7, blink=lt - 1.2)
        bu(T, t, lt, b, x, 3.35, .35 + .10 * math.sin(2 * t), z=.34 + .10 * math.sin(1.7 * t), look=(lerp(0, .7, seg(u, .35, .5)), .1), wide=1.35, brow=.8, tilt=lerp(.30, .02, k) + .06 * math.sin(2 * t), nod=.22 * math.sin(PI * seg(u, .68, .92)), arms=(1.9 + .6 * math.sin(4 * t), 1.9 - .6 * math.sin(4 * t)), blink=lt - .8)
        dolly(u, (-.45, .10, 1.20), (.25, -.05, 1.45), (-.10, 3.8, 1.30), (.05, 3.9, 1.35), 27, (-.05, .05))
        return {}
    return anim


def s_falls(S, T):
    """A plug as big as a manhole; Ziad pulls the chain: a whirl, the water runs off round his legs, the ropes go slack, the roof comes down in folds, beans lie on the floor like cushions."""
    Q = _cell(seed=5)
    sk_ = _skin()
    RP = [(K.tube("rop", [(0, 0, 0)] * 12, .040, S0.TOM(), None), -2.7 + 1.35 * i, 6.0 - .8 * (i % 2)) for i in range(5)]
    WT = K.mesh("wtr", np.zeros((60 * 24, 3)), OK.grid(60, 24), K.pbr("o_wtr", (.16, .34, .30), .05, coat=1., alpha=.45), None)
    X, Y = np.meshgrid(np.linspace(-3.8, 3.8, 60), np.linspace(2.35, 8.5, 24))
    HO = (.55, 3.35)
    cyl(INK(), None, (HO[0], HO[1], .006), .24, .012, n=40)
    ring(O.BRASS(), None, (HO[0], HO[1], .02), .25, .03, (0, 0, 0))
    PG = K.empty("plg", (0, 0, 0))
    cyl(S0.TOM(), PG, (0, 0, 0), .22, .07, n=40)
    ring(O.BRASS(), PG, (0, 0, .07), .05, .014, (PI / 2, 0, 0))
    CH = K.tube("chn", [(0, 0, 0)] * 8, .012, O.BRASS(), None)
    z = C0.ziad()
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .20, .82))
        _float(Q, t, 1 - k, 1 - .92 * k)
        hr = lerp(3.0, 1.72, ease(seg(u, .34, 1.)))
        roof = lambda X_, Y_: hr - .05 * X_ ** 2 * (1 - k) + (.12 + .20 * k) * np.cos(2.2 * X_ + .8 * k * Y_) * (1 + .6 * k)
        sk_(roof, t)
        for o, x, y in RP:
            top = float(roof(np.array(x), np.array(y)))
            A.pts(o, [(x + .28 * k * math.sin(3 * PI * i / 11) * math.sin(PI * i / 11), y - .12 * k * math.sin(PI * i / 11), top * i / 11) for i in range(12)])
        lv = lerp(.92, -.10, k)
        dd = np.hypot(X - HO[0], Y - HO[1])
        w = seg(u, .16, .26) * (1 - seg(u, .76, .84))
        A.put(WT, np.stack([X, Y, lv + .025 * np.sin(3 * X + 3 * t) - w * .55 * np.exp(-(dd / .30) ** 2) + w * .05 * np.sin(9 * dd - 9 * t) * np.exp(-dd / .8)], -1).reshape(-1, 3))
        p = ease(seg(u, .08, .20))
        PG.location, PG.rotation_euler = Vector((HO[0], HO[1], .05)).lerp(Vector((.22, 3.0, .92 + .02 * math.sin(4 * t))), p), (.5 * p, .3 * p, 0)
        z.location = (-.45, 3.3, 0)
        h = Vector(z.location) + Vector((.42, -.26, lerp(1.05, 1.30, p)))
        e = Vector(PG.location) + Vector((0, 0, .1))
        A.pts(CH, [e.lerp(h, i / 7) for i in range(8)])
        q = ease(seg(u, .6, .8))
        zi(T, t, z, (.42, -.26, lerp(1.05, 1.30, p), .1, .3), (-.30, lerp(-.26, -.10, q), lerp(1.0, 1.55, q), -.1, .6), 1, yaw=.25, pitch=lerp(.12, -.10, q), brows=.9, blink=lt - 1.0)
        dolly(u, (.45, .05, 1.65), (-.10, .25, 1.15), (.05, 3.9, 1.10), (.0, 3.9, 1.12), 28, (.04, -.05))
        return {}
    return anim


def s_roof(S, T):
    """The roof sinks to their heads; Burghi stretches his neck and holds it up with the top of his hat, the hat folds like an accordion; knees... wheel sinks in; Ziad on his knees with both hands up."""
    Q = _cell(seed=6)
    sk_ = _skin(y0=3.28)
    b = master(hat_=False)
    HT = K.empty("hts", (0, 0, 0))
    tophat(HT, 1.)
    z = C0.ziad()
    keylight(1.1, (0, 2.6, 1.2))

    def anim(t, lt, u):
        _float(Q, t, .1, .10)
        k = ease(seg(u, .02, .55))
        sh = .015 * math.sin(30 * t) * k
        top = lerp(2.15, 1.80, k) + sh
        xb, xz = -.52, .62
        sk_(lambda X, Y: lerp(2.35, 1.30, k) + .10 * np.cos(2.6 * X + Y) + (top - lerp(2.35, 1.30, k)) * np.exp(-((X - xb) / .38) ** 2 - ((Y - 3.35) / .5) ** 2) + .66 * k * np.exp(-((X - xz) / .42) ** 2 - ((Y - 3.4) / .5) ** 2), t)
        HT.location, HT.scale = (xb, 3.33, 1.66 + .06 * (1 - k) + sh * .5), (1.08 + .10 * k, 1.08 + .1 * k, lerp(.95, .28, k))
        bu(T, t, lt, b, xb, 3.35, .12, look=(.3 * math.sin(5 * t), .5), wide=1.65, brow=1.3, tilt=sh * 2, nod=-.05, arms=(2.75 + .06 * math.sin(20 * t), 2.75 - .06 * math.sin(20 * t)), blink=lt - 1.6)
        z.location = (xz, 3.45, -.12 * k)
        zi(T, t, z, (.30, -.12, lerp(1.2, 1.72, k) + sh, .1, .8), (-.30, -.12, lerp(1.2, 1.72, k) - sh, -.1, .8), 1, yaw=-.25, pitch=-.10, brows=1.1, blink=lt - .8)
        dolly(u, (.35, .55, 1.05), (-.10, .85, 1.00), (.0, 3.6, 1.20), (.02, 3.6, 1.18), 28, (-.06, .06))
        return {}
    return anim


def s_threads(S, T):
    """Out of the dark floor golden threads shoot up, from every side, bend, look round with small bright tips like snakes... like curious noodles; one takes Ziad's hand and shakes it."""
    Q = _cell(k=.9, seed=7)
    sk_ = _skin()
    r = random.Random(12)
    TM = [K.pbr("o_thr%d" % i, c, .3, coat=.6, emit=c, es=.18) for i, c in enumerate(((.95, .56, .10), (.88, .36, .10), (.20, .50, .42)))]
    TH = []
    for i in range(34):
        x, y = r.uniform(-2.7, 2.7), r.uniform(3.6, 7.)
        TH.append((K.tube("thr", [(0, 0, 0)] * 14, .034, TM[i % 3], None, [1.2] * 10 + [1, .9, .8, .7]), ball(TM[i % 3], None, (0, 0, -9), .055), x, y, r.uniform(1.1, 2.0), r.uniform(0, 6.28), r.uniform(.0, .35)))
    HD = K.tube("thr", [(0, 0, 0)] * 20, .036, TM[0], None)
    z = C0.ziad()
    keylight(1.1, (0, 2.8, 1.3))

    def anim(t, lt, u):
        _float(Q, t, .1, .15)
        sk_(lambda X, Y: 1.95 + .16 * np.cos(2.4 * X + Y) + .30 * np.exp(-((X + .55) / .6) ** 2 - ((Y - 3.4) / .8) ** 2), t)
        for o, e, x, y, h, a, d0 in TH:
            k = ease(seg(u, .06 + d0, .34 + d0))
            P_ = [(x + .32 * f * f * math.cos(a + 1.1 * t) * k + .07 * math.sin(6 * f + 2 * t + a), y + .20 * f * math.sin(a + t) * k, max(.0, h * f * k) - .02) for f in np.linspace(0, 1, 14)]
            A.pts(o, P_)
            e.location = P_[-1]
        z.location = (-.55, 3.35, 0)
        s = math.sin(11 * t) * (u > .62)
        q = ease(seg(u, .40, .56))
        hz = 1.12 + .07 * s
        w = Vector((.50, -.30, hz)) + Vector(z.location)
        g = Vector((1.55, 3.4, -.02))
        A.pts(HD, [g.lerp(w, f * q) + Vector((0, 0, .55 * math.sin(PI * f) * q)) + Vector((.05 * math.sin(9 * f + 3 * t), 0, 0)) * (1 - f) for f in np.linspace(0, 1, 20)])
        zi(T, t, z, (lerp(.34, .50, q), -.30, lerp(1.2, hz, q), .1, .35), (-.30, -.19, .98, 1.05, .35), 1, yaw=.30, pitch=lerp(.0, .08, q), brows=1.1, blink=lt - .9)
        dolly(u, (-.40, .35, .95), (.25, .25, 1.20), (.10, 3.9, 1.05), (.0, 3.9, 1.02), 28, (.05, -.04))
        return {}
    return anim


def s_lift(S, T):
    """The threads knot to a net like a climbing frame, heave ho, the roof rises on it; Burghi hangs in the net upside down, conducts them: up, up; the hat springs open again."""
    Q = _cell(seed=8)
    sk_ = _skin()
    TM = [K.pbr("o_thr%d" % i, c, .3, coat=.6, emit=c, es=.18) for i, c in enumerate(((.95, .56, .10), (.88, .36, .10), (.20, .50, .42)))]
    nx, nz = 9, 6
    ED = []
    r = random.Random(3)
    J = {(i, j): (-3.2 + .8 * i + (.4 if j % 2 else 0) + r.uniform(-.10, .10), 4.75 + r.uniform(-.35, .35), j / (nz - 1)) for i in range(nx) for j in range(nz)}
    for (i, j) in J:
        for a, b_ in ((i + 1, j), (i, j + 1), (i + (1 if j % 2 else -1), j + 1)):
            if (a, b_) in J:
                ED.append((K.tube("net", [(0, 0, 0)] * 5, .032, TM[(i + 2 * j) % 3], None), (i, j), (a, b_)))
    KN = {k: ball(TM[(k[0] + k[1]) % 3], None, (0, 0, -9), .070) for k in J}
    b = master()
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        _float(Q, t, .2, .5)
        st = u * 4
        k = (int(st) + ease(min(1, (st % 1) * 1.8))) / 4
        H_ = lerp(1.45, 3.0, min(1, k))
        g = ease(seg(u, .0, .25))
        sk_(lambda X, Y: H_ - .04 * X ** 2 + .12 * (1.3 - k) * np.cos(2.2 * X + Y), t)
        p = {}
        for q, (x, y, z_) in J.items():
            w = .06 * math.sin(3 * t + x * 2 + 5 * z_) * (1.2 - .8 * k)
            p[q] = Vector((x + w, y, z_ * (H_ - .04 * x * x) * (.4 + .6 * g)))
            KN[q].location = p[q]
        for o, a, c in ED:
            A.pts(o, [p[a].lerp(p[c], f) + Vector((0, 0, -.05 * (1 - k) * math.sin(PI * f))) for f in np.linspace(0, 1, 5)])
        up = math.sin(PI * (st % 1))
        bu(T, t, lt, b, .05 + .06 * math.sin(2 * t), 3.35, .15, z=.10 + .22 * k + .05 * up, look=(.3 * math.sin(2 * t), .45), wide=1.4, brow=.9, tilt=.10 * math.sin(2 * t), nod=-.10, arms=(1.9 + .85 * up, 1.9 + .85 * up), blink=lt - 1.0)
        dolly(u, (.45, .20, .85), (-.25, -.10, 1.35), (.05, 4.0, 1.10), (.0, 4.2, 1.45), 27, (-.05, .04))
        return {}
    return anim


def s_gel(S, T):
    """Everything sets: a clear golden jelly with beans in it like fruit; Ziad taps it with a spoon: it wobbles, all of it; he leans on it, it holds him."""
    P.air("eve46", 1.15)
    ground((.40, .22, .08))
    JM = K.pbr("o_gel", (.92, .40, .045), .06, coat=1., alpha=.58, sss=.3, emit=(.9, .36, .04), es=.06)
    n, m = 90, 30
    JE = K.empty("jel", (.55, 4.1, 0))
    JB = K.mesh("jel", np.zeros((n * m, 3)), OK.grid(n, m), JM, JE)
    pr = [(1.02, 0), (1.05, .06), (1.0, .5), (.92, 1.05), (.80, 1.40), (.62, 1.50), (.30, 1.46), (0, 1.45)]
    pp = np.array([np.interp(np.linspace(0, 7, m), range(8), [q[i] for q in pr]) for i in (0, 1)])
    a = np.linspace(0, 2 * PI, n)
    r = random.Random(4)
    IN_ = []
    for i in range(16):
        E = K.empty("fru", (0, 0, 0), JE)
        g, rr, zz = r.uniform(0, 6.28), .62 * math.sqrt(r.random()), r.uniform(.22, 1.2)
        s = r.uniform(.09, .15)
        ball((S0.TOM(), MUST(), PETR(), CREAM())[i % 4], E, (0, 0, 0), (1.6 * s, s, s))
        IN_.append((E, rr * math.cos(g), rr * math.sin(g) - .15, zz))
    K1 = [K.tube("thr", [(rr * math.cos(g), rr * math.sin(g), .1 + .16 * k + .1 * (j % 2)) for j, g in enumerate(np.linspace(0, 6, 9)) for rr in (.7,)], .012, CREAM(), JE) for k in range(7)]
    assert K1
    cyl(CREAM(), None, (.55, 4.1, .012), 1.45, .025, n=90)
    SP = K.empty("spo", (0, 0, 0))
    K.tube("spo", [(0, 0, 0), (0, 0, .5)], .018, O.BRASS(), SP)
    ball(O.BRASS(), SP, (0, 0, .58), (.075, .025, .10))
    z = C0.ziad()
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        dur = lt / max(u, 1e-6)
        w = 0
        for h in (.22, .36, .62):
            f = (u - h) * dur
            w += (math.sin(13 * f) * math.exp(-2.4 * f)) if f > 0 else 0
        fl = 1 + .10 * np.cos(9 * a) ** 3 * 1.
        V_ = []
        for i in range(m):
            zz = pp[1, i]
            sx = .11 * w * zz
            V_.append(np.stack([pp[0, i] * fl * np.cos(a) + sx, pp[0, i] * fl * np.sin(a), 0 * a + zz * (1 - .02 * w)], -1))
        A.put(JB, np.concatenate(V_))
        for E, x, y, zz in IN_:
            E.location = (x + .11 * w * zz, y, zz)
            E.rotation_euler = (0, .2 * w, .3 * x)
        le = ease(seg(u, .56, .66))
        z.location = (lerp(-.98, -.72, le), 3.15, 0)
        tp = max(0, 1 - abs(u - .22) * dur * 5) + max(0, 1 - abs(u - .36) * dur * 5)
        hx = lerp(.48 + .10 * tp, .42, le)
        c = Vector(z.location) + Vector((hx, -.12, lerp(1.10, 1.30, le)))
        SP.location, SP.rotation_euler = c, (0, lerp(.9 + .4 * tp, .2, le), 0)
        zi(T, t, z, (hx, -.12, lerp(1.10, 1.30, le), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.50, tilt=.10 * le, lean=.06 * le, brows=.8, blink=lt - 1.2)
        dolly(u, (-.40, -.15, 1.45), (.30, .15, 1.15), (.0, 4.0, .95), (.05, 4.0, .92), 28, (.04, -.04))
        return {}
    return anim


def s_jelly(S, T):
    """A tea table: a jelly bear on a plate in front of Burghi, bib, spoon; the bear blinks: it is Dabdoub himself sitting in it; both scream, then he eats the jelly too."""
    P.air("tent46", 1.1)
    tent()
    b = master()
    TB = K.empty("tbl", (.38, 2.95, 0))
    cyl(O.WOOD(1), TB, (0, 0, .62), .62, .05, n=70)
    cyl(CREAM(), TB, (0, 0, .652), .56, .015, n=70)
    for i in range(3):
        K.tube("tbl", [(.35 * math.cos(2.1 * i), .35 * math.sin(2.1 * i), .6), (.48 * math.cos(2.1 * i), .48 * math.sin(2.1 * i), 0)], .035, O.WOOD(1), TB)
    V.lathe("tbl", [(0, .665), (.36, .665), (.42, .70), (.43, .705)], PETR(), TB, n=70)
    JM = K.pbr("o_gel", (.92, .40, .045), .06, coat=1., alpha=.58, sss=.3, emit=(.9, .36, .04), es=.06)
    JE = K.empty("jbr", (0, 0, .69), TB)
    ball(JM, JE, (0, 0, .24), (.32, .28, .26))
    ball(JM, JE, (0, -.02, .58), (.24, .21, .20))
    for q in (-1, 1):
        ball(JM, JE, (q * .17, 0, .75), .07)
        ball(JM, JE, (q * .26, -.12, .28), (.09, .10, .09))
        ball(JM, JE, (q * .17, -.22, .08), (.10, .12, .08))
    d = Dab(par=TB)
    SP = K.empty("spo", (0, 0, 0))
    K.tube("spo", [(0, 0, 0), (0, 0, .30)], .014, O.BRASS(), SP)
    ball(O.BRASS(), SP, (0, 0, .36), (.055, .02, .075))
    LU = ball(JM, SP, (0, 0, .39), .055)
    keylight(1.2, (0, 2.6, 1.3))
    hit = .56

    def anim(t, lt, u):
        dur = lt / max(u, 1e-6)
        f = max(0, u - hit) * dur
        w = math.sin(14 * lt) * .5 * (.12 < u < .3) + math.sin(18 * f) * math.exp(-2 * f) * (u > hit)
        JE.rotation_euler, JE.scale = (0, .06 * w, 0), (1 - .03 * w, 1 - .03 * w, 1 + .05 * w)
        d.put(t, (0, .10, .68), .0, up=.85, look=(-.5, .1), wide=1.4 if u > hit else .8, blink=9. if u > hit + .02 else 0., brow=1., s=.52, wave=1. if u > hit else 0, jaw=.8 * (hit < u < hit + .2), nod=-.05)
        k = ease(seg(u, .30, .50))
        bk = ease(seg(u, hit + .02, hit + .08)) * (1 - ease(seg(u, .84, .92)))
        c = Vector((lerp(-.22, -.06, k), 2.62, lerp(1.10, 1.15, k)))
        c = c.lerp(Vector((-.34, 2.7, 1.45)), bk)
        SP.location, SP.rotation_euler = c, (0, lerp(.5, 1.2, k) - 1.2 * bk, 0)
        LU.scale = (.055 * (u > .5),) * 3 if u > .5 else (.001,) * 3
        bu(T, t, lt, b, lerp(-.62, -.80, bk), 3.05, .40, look=(.6, -.3), wide=lerp(1.0, 1.7, bk), brow=lerp(.4, 1.3, bk), tilt=.05 * math.sin(3 * t), nod=lerp(.08, -.12, bk), arms=(lerp(1.5, 2.5, bk), lerp(2.0, 2.5, bk)), blink=lt - .8)
        dolly(u, (.45, .15, 1.35), (.0, .55, 1.25), (.05, 3.2, 1.10), (-.08, 3.2, 1.14), 28, (-.04, .04))
        return {}
    return anim
