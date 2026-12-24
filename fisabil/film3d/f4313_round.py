"""FILM 43, scene 13: the thief is in this room.

Lines: 0 Z Mr Paper... the thief of the pages is in this room! | 1 B lock the doors! nobody leaves! | 2 Z continents collided long ago... and the first pages were lost! | 3 B and the wall took pages! and the ice took pages! | 4 Z and the hot rock carried the book to them... and the rain took the rest! | 5 B that means... they all did it?! | 6 Z perhaps! and the scientists disagree: who took most? | 7 B but where are the pages?! the fine is still on me! | 8 Z clever question! come... we will follow one single grain of sand!"""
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
    from milpa import glow
    import strata as S0
    from strata import ROCK, SCHIST, Bill, Book, Cliff, Eyes, Heat, Ice, Paper, River, crumbs, dirham, hb, keylight, strata
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(2, 2, "PNAS 2026"), (6, 6, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_table)), dict(t0=w(1) - .3, f=live(s_locks)), dict(t0=w(2) - .3, f=live(s_rams)), dict(t0=w(3) - .3, f=live(s_pockets)),
            dict(t0=w(4) - .3, f=live(s_carry)), dict(t0=w(5) - .3, f=live(s_all)), dict(t0=w(6) - .3, f=live(s_quarrel)), dict(t0=w(7) - .3, f=live(s_fine)),
            dict(t0=w(8) - .3, f=live(s_grain))]


def _round(y=3.9, r=1.35):
    """The round table: a thick slice of a striped column with a brass edge, candle in the middle. Returns the flame."""
    zz = 0
    for i, (h, w) in enumerate(((.14, .62), (.16, .50), (.16, .52), (.14, .60))):
        cyl(ROCK((6, 1, 4, 0)[i]), None, (0, y, zz + h / 2), w, h, n=60)
        zz += h
    cyl(S0.WAL(0), None, (0, y, zz + .04), r, .08, n=90)
    ring(O.BRASS(), None, (0, y, zz + .04), r, .022)
    cyl(O.BRASS(), None, (0, y, zz + .095), .10, .025)
    cyl(S0.CREAM(), None, (0, y, zz + .21), .034, .22)
    return ball(glow("s_flm", (1, .55, .14), 7.), None, (0, y, zz + .37), (.020, .020, .046))


class Party:
    """All suspects round the table."""

    def __init__(self, y=3.9, r=1.95):
        self.y, self.r = y, r
        self.rv, self.ic, self.cl, self.ho = River(.19), S0.Ice((0, 0, 0), .92), S0.Cliff((0, 0, 0), .92), S0.Heat((0, 0, 0), 1.0)

    def at(self, a, k=1.):
        return Vector((self.r * k * math.sin(a), self.y + self.r * k * math.cos(a) * .72, 0))

    def put(self, t, lt, looks=((0, 0),) * 4, wide=.7, brow=.4, jaw=.2, bow=0., hop=(0, 0, 0, 0)):
        """Angles: river -1.25, ice -.45, cliff .45, heat 1.25 (0 = behind the table)."""
        q = self.at(-1.25)
        a = .04 * math.sin(3 * t)
        h = 1 - .18 * bow
        self.rv.put(t, [(q.x - .5, q.y + .5, .05), (q.x - .3, q.y + .3, .10), (q.x - .2, q.y + .1, .40 * h), (q.x + .05 + a, q.y + .1, .80 * h), (q.x + a, q.y, 1.12 * h), (q.x + a, q.y - .06, 1.46 * h + hop[0])], look=looks[0], wide=wide, brow=brow, yaw=.45, blink=lt - .9)
        self.ic.put(t, tuple(self.at(-.45) + Vector((0, 0, hop[1]))), .15, look=looks[1], wide=wide, brow=brow, blink=lt - 1.3, tilt=.05 * bow * math.sin(5 * t))
        self.cl.put(t, tuple(self.at(.45) + Vector((0, 0, hop[2]))), -.15, look=looks[2], wide=wide, brow=brow - .4, blink=lt - .7, jaw=jaw)
        self.ho.put(t, tuple(self.at(1.25) + Vector((0, 0, hop[3]))), -.50, look=looks[3], wide=wide, brow=brow, blink=lt - 1.7, jaw=jaw, h=1.25 * (1 - .15 * bow), w=1 + .08 * bow)


def s_table(S, T):
    """Thunder; a round table with one candle; behind it, half in shadow, all of them: the river, the ice, the wall, the hot one; on the pulpit the condor with folded wings; Ziad with his hands on his back walks round them, a detective in the last chapter."""
    S0.library(.62)
    fl = _round()
    LL = K.light("POINT", (0, 3.55, 1.25), 34, (1, .62, .26), .12)
    LL.visible_glossy = False
    Q_ = Party()
    S0.pulpit((-2.9, 5.0, 0), .85, .45)
    p = Paper(.95)
    TH = K.light("AREA", (4.5, 1.5, 5.2), 1, (.82, .92, .74), 1.4, (0, 4.2, .8))
    TH.visible_glossy = False
    z = S0.ziad()
    keylight(.85, (0, 3, 1.2))

    def anim(t, lt, u):
        c = lt % 2.9
        TH.data.energy = 900 * (math.exp(-9 * c) + .7 * math.exp(-14 * max(0, c - .22)) * (c > .22)) + .01
        fl.scale = (.020, .020, .046 + .006 * math.sin(17 * t))
        LL.data.energy = 34 + 4 * math.sin(13 * t)
        a = lerp(2.55, 3.55, u)
        x = 2.0 * math.sin(a)
        lk = max(-1, min(1, x * .5))
        Q_.put(t, lt, ((lk + .3, -.1), (lk, -.1), (lk, -.1), (lk - .3, -.1)), wide=.9, brow=.7)
        p.put(t, (-2.75, 4.85, .85), .55, look=(.5, 0), wide=.5, brow=-.3, blink=lt - 1.1)
        z.location = (x, 3.9 + 2.0 * math.cos(a) * .72, 0)
        zi(T, t, z, (.20, -.30, 1.10, .1, .1), (-.24, -.36, 1.38, 0, .7), 1, yaw=.45 * math.sin(1.3 * t), brows=.3, tilt=.03, blink=lt - .8)
        z.rotation_euler.z = -.35 * (x / 1.2)
        dolly(u, (-1.5, -.95, 1.95), (.65, -1.05, 1.50), (0, 3.9, 1.05), (0, 3.9, 1.08), 21, (-.07, .06))
        return {}
    return anim


def s_locks(S, T):
    """Burghi rushes from door to door: bolt, bolt, key, chain, plank; the last door is as big as a mouse's: he locks that too; then he finds that he himself stands outside, and knocks."""
    S0.library(1.0, shelves=False)
    DR = []
    gm = K.pbr("s_dor", (.035, .16, .090), .3, coat=.8, bump=.3)
    for i, (x, w, h) in enumerate(((-2.35, .46, 1.75), (-.85, .46, 1.75), (.65, .46, 1.75), (1.85, .17, .42))):
        y = 5.35
        hb(glow("s_dlt", (1, .74, .36), 1.3), None, (x, y + .06, h / 2), (w * 1.0, .02, h / 2), bevel=0)
        for q in (-1, 1):
            hb(S0.WAL(0), None, (x + q * (w + .06 * w / .46), y, h / 2 + .02), (.06 * w / .46, .10, h / 2 + .04), bevel=.01)
        hb(S0.WAL(0), None, (x, y, h + .05), (w * 1.28, .11, .06 * w / .46 + .01), bevel=.01)
        E = K.empty("dor", (x - w, y - .03, 0))
        hb(gm, E, (w, 0, h / 2), (w * .98, .03, h / 2 * .985), bevel=.015)
        for zz in (.30, .72):
            hb(O.BRASS(), E, (w, -.034, h * zz), (w * .70, .006, h * .17), bevel=.004)
            hb(gm, E, (w, -.040, h * zz), (w * .66, .006, h * .155), bevel=.004)
        ball(O.BRASS(), E, (w * 1.80, -.06, h * .50), .040 * w / .46 + .004)
        BT = hb(IRON(), None, (x, y - .11, h * .60), (w * 1.0, .025, .035 * w / .46 + .004), bevel=.006)
        DR.append((E, BT, x, w, h))
    b = S0.burghi()
    PF = [(ball(frost.PUFF(.22), None, (0, 0, -9), .1), i / 10) for i in range(10)]
    keylight(1.2, (0, 3, 1.2))
    XS = [-2.35, -.85, .65, 1.72]

    def anim(t, lt, u):
        for i, (E, BT, x, w, h) in enumerate(DR):
            t0 = .10 + .17 * i
            k = seg(u, t0 - .05, t0)
            E.rotation_euler = (0, 0, -1.25 * (1 - k * k))
            f = ease(seg(u, t0 + .01, t0 + .05))
            BT.location.x = x + (1 - f) * (-1.1 * w - 1.2) if u > t0 else -30
            if i == 3 and u > .84:                                                          # he opens the mouse door again: he is on the wrong side
                E.rotation_euler = (0, 0, -.9 * abs(math.sin(9 * lt)))
        P_ = [0, .10, .27, .44, .61]
        x = XS[0] - .9
        for i in range(4):
            x = lerp(x, XS[i], ease(seg(u, P_[i], P_[i] + .085)))
        mv = any(P_[i] < u < P_[i] + .085 for i in range(4))
        lo = seg(u, .60, .66)
        up = seg(u, .74, .80)
        bu(T, t, lt, b, x, lerp(4.30, 4.05, up), lerp(PI * .80, -.1, up), z=.06 * abs(math.sin(14 * lt)) * mv, look=(0, -.8 * lo * (1 - up)), wide=lerp(.9, 1.35, seg(u, .84, .88)), brow=lerp(-.7, 1., seg(u, .84, .88)), tilt=.22 * mv, nod=.35 * lo * (1 - up), arms=(1.5 + .4 * math.sin(20 * lt) * (1 - up), 1.7), blink=lt - 1.)
        for o, p in PF:
            f = (p + 2 * lt) % 1
            o.location = (x - .3 - .7 * f, 4.3, .08 + .2 * f) if mv else (0, 0, -9)
            o.scale = (.13 * math.sin(PI * f) + .001,) * 3
        dolly(u, (-1.5, -.15, 1.35), (.85, .15, 1.20), (-.9, 4.8, .98), (.85, 4.6, .82), 24, (-.07, .06))
        return {}
    return anim


def s_rams(S, T):
    """On the table two old continents, eyes closed to slits, run at each other like rams: crash; between them a mountain chain shoots up out of folded pages; the topmost pages fly off, the first to be lost."""
    P.air("bed43", 1.25)
    K.mesh("pln", [(x, y, -.03 + .02 * math.sin(3 * x + y)) for y in np.linspace(-3, 50, 50) for x in np.linspace(-26, 26, 60)], OK.grid(60, 50), K.pbr("s_osea", (.030, .10, .095), .10, coat=1., bump=.3, bscale=5, col2=(.055, .17, .14), cscale=1.4), None)
    n, m = 120, 7
    LA = [[K.mesh("cla", np.zeros((n * 4, 3)), OK.grid(n, 4), SCHIST(j) if j < 2 else ROCK(((3, 0, 1, 2, 7), (6, 4, 5, 1, 3))[s][j - 2]), None, smooth=False) for j in range(m)] for s in range(2)]
    EN = [[K.mesh("cle", np.zeros((8, 3)), [(0, 1, 2, 3), (7, 6, 5, 4)], SCHIST(j) if j < 2 else ROCK(((3, 0, 1, 2, 7), (6, 4, 5, 1, 3))[s][j - 2]), None) for j in range(m)] for s in range(2)]
    YS = [S0.Eyes(None, (0, 0, 0), 2.0, gap=.12, brow=S0.INK()) for _ in range(2)]
    r = random.Random(4)
    SH = [(hb(ROCK(i), None, (0, 0, -9), (r.uniform(.08, .2), r.uniform(.06, .14), .012), bevel=.004), r.uniform(-1.5, 1.5), r.uniform(.8, 2.2), r.uniform(-.6, .3), r.random()) for i in range(44)]
    PF = [(ball(K.pbr("s_pfd", (.62, .39, .145), .95, alpha=.5), None, (0, 0, -9), .1), 2 * PI * i / 18) for i in range(18)]
    z = S0.ziad()
    Y0, th = 4.2, .115
    keylight(1.35, (0, 3.2, 1.2))

    def anim(t, lt, u):
        h = .26
        run = seg(u, .02, h) ** 1.8
        cr = ease(seg(u, h, .62))
        qk = .03 * math.exp(-6 * max(0, u - h) * 2.5) * math.sin(70 * (u - h)) if u > h else 0
        for s, q in enumerate((-1, 1)):
            x0 = q * lerp(1.9, .0, run)                                                   # the front edge
            f = np.linspace(0, 1, n)                                                      # 0 = front, 1 = back
            L_ = 3.0
            xs = x0 + q * (L_ * f - .75 * cr * (1 - np.exp(-3 * f)) * 0 + .0)
            env = cr * np.exp(-(f * L_ / .95) ** 2)
            base = 1.35 * env * (1 + .16 * np.cos(11 * f * L_)) + .10 * cr * np.exp(-(f * L_ / 2.) ** 2) * np.sin(7 * f * L_)
            for j in range(m):
                z0, z1 = base + j * th * (1 + .1 * env), base + (j + .97) * th * (1 + .1 * env)
                y0, y1 = np.full(n, Y0 - .95 + .02 * (j % 2)), np.full(n, Y0 + .95)
                A.put(LA[s][j], np.stack([np.stack([xs, y1, z0], -1), np.stack([xs, y0, z0], -1), np.stack([xs, y0, z1], -1), np.stack([xs, y1, z1], -1)], 0).reshape(-1, 3) + (0, 0, qk))
                A.put(EN[s][j], np.array([(xs[i], y, zz) for i in (0, -1) for y, zz in ((y1[0], z0[i]), (y0[0], z0[i]), (y0[0], z1[i]), (y1[0], z1[i]))]) + (0, 0, qk))
            YS[s].E.location = (x0 + q * 1.35, Y0 - .99, .46 + .18 * cr + qk)
            YS[s].put((-q * .8, .1), lerp(.35, 1.35, seg(u, h, h + .04)), 9, lerp(-1.2, 1., seg(u, h, h + .04)))
        d = max(0, u - h) * lt / max(u, 1e-6)
        for o, vx, vz, vy, p in SH:
            dl = max(0, d - .9 * p)
            zz = 1.6 + vz * dl - .75 * dl * dl
            o.location = (vx * dl * (.5 + .5 * dl / (1 + dl)), Y0 - .5 + vy * dl, zz) if dl > 0 and zz > 0 else (0, 0, -9)
            o.rotation_euler = (3 * dl * vx, 4 * dl, 2 * p + dl)
        for o, a in PF:
            g = seg(u, h, h + .24)
            o.location = ((.3 + 1.4 * g) * math.cos(a), Y0 - 1.0 - .3 * g, .5 + (.2 + .8 * g) * math.sin(a)) if 0 < g < 1 else (0, 0, -9)
            o.scale = (.26 * math.sin(PI * g) + .001,) * 3
        z.location = (-1.15, 2.35, .0)
        zi(T, t, z, (.44, -.26, 1.25, .4, .2), (-.24, -.28, 1.05, -.1, .1), 1, yaw=.35, brows=.8, lean=-.06 * seg(u, h, h + .05), blink=lt - .8)
        dolly(u, (1.35, -1.0, 1.35), (-.15, -1.2, 1.65), (.05, 4, 1.15), (.05, 4, 1.35), 23, (.06, -.05))
        return {}
    return anim


def s_pockets(S, T):
    """Burghi grabs the Wall and the Ice by the feet, turns them upside down and shakes: out of their pockets fall page after page, clack, clack, a pile as high as he is; both look innocently at the ceiling."""
    S0.library(1.05)
    cl, ic = S0.Cliff((0, 0, 0), .86), S0.Ice((0, 0, 0), .86)
    b = S0.burghi()
    r = random.Random(4)
    PG = [(hb(ROCK(i), None, (0, 0, -9), (r.uniform(.12, .18), r.uniform(.09, .13), .013), bevel=.004), i / 34, (-1) ** i, r.uniform(-.12, .12), r.uniform(-.3, .3)) for i in range(34)]
    keylight(1.25, (0, 2.8, 1.2))

    def anim(t, lt, u):
        sk = math.sin(10 * lt)
        zt = 2.05 + .08 * abs(sk)
        cl.put(t, (-1.02 + .05 * sk, 3.0, zt), .10, look=(.4, -.7), wide=1.2, brow=1., blink=lt - .9, jaw=.4)
        cl.E.rotation_euler = (0, PI + .06 * sk, 0)
        ic.put(t, (1.10 + .05 * sk, 3.0, zt - .05), -.10, look=(.4, -.7), wide=1.2, brow=1., blink=lt - 1.2)
        ic.E.rotation_euler = (0, PI - .06 * sk, 0)
        bu(T, t, lt, b, .02, 3.05, .12 * sk, z=.45 + .05 * abs(sk), look=(.7 * math.sin(3 * t), -.2), wide=1., brow=-.6, tilt=.06 * sk, arms=(2.55 + .1 * sk, 2.55 + .1 * sk), blink=lt - 1.)
        for o, p, q, dx, a in PG:
            t0 = .06 + .82 * p
            f = seg(u, t0, t0 + .09)
            k = int(p * 34) // 2
            z1 = .02 + .030 * k
            x0 = q * 1.05
            x1 = q * .98 + dx
            o.location = (lerp(x0, x1, f), 2.75, lerp(1.35, z1, f * f)) if f > 0 else (0, 0, -9)
            o.rotation_euler = (2.2 * (1 - f), 1.5 * (1 - f) * q, a)
        dolly(u, (1.0, -.95, .90), (-.40, -.75, 1.45), (.02, 3., 1.20), (.02, 3., 1.12), 24, (.06, -.05))
        return {}
    return anim


def s_carry(S, T):
    """How they worked together: the hot one carries the big book up on his head like a waiter; at the top the wall holds the cover open, the ice scrapes, and the river pours itself over the pages and drinks up what is left; a well rehearsed team."""
    S0.library(1.05)
    ho = S0.Heat((0, 3.6, 0), 1.25, cap=False)
    BK = S0.Book((0, 3.5, 1.6), .92, (.38, 0, 0))
    rv = River(.15)
    cl, ic = S0.Cliff((0, 0, 0), .80), S0.Ice((0, 0, 0), .80)
    for q in (-1, 1):
        hb(ROCK(3 if q < 0 else 0), None, (q * 1.75, 4.1, .45), (.48, .45, .45), bevel=.05)
    r = random.Random(4)
    PG = [(hb(ROCK(i), None, (0, 0, -9), (.13, .10, .012), bevel=.004), r.random(), r.uniform(-1, 1), r.uniform(.4, 1.2)) for i in range(26)]
    z = S0.ziad()
    keylight(1.2, (0, 2.8, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .04, .36))
        h = lerp(.55, 1.05, k)
        ho.put(t, None, .06 * math.sin(2 * t), look=(.2 * math.sin(2 * t), .5), wide=.7, brow=lerp(-.7, .4, k), blink=lt - .9, jaw=.4, h=h, w=1.12)
        zb = 1.25 * h + .06
        BK.E.location = (0, 3.42, zb + .10)
        BK.E.rotation_euler = (.38, .03 * math.sin(3 * t), 0)
        BK.set(ease(seg(u, .20, .42)), seg(u, .5, .9), (1.8 * lt) % 1. if u > .44 else -1)
        hop = .05 * abs(math.sin(8 * lt)) * (u > .40)
        cl.put(t, (-1.72, 4.05, .90 + hop), .45, look=(.6, -.2), wide=.8, brow=-.3, blink=lt - .8, jaw=.4)
        ic.put(t, (1.72 - .12 * abs(math.sin(5 * lt)) * (u > .4), 4.05, .90), -.45, look=(-.6, -.2), wide=.8, brow=-.3, blink=lt - 1.2, tilt=-.14 * abs(math.sin(5 * lt)) * (u > .4))
        w = ease(seg(u, .48, .72))
        a = .07 * math.sin(4 * t)
        rv.put(t, [(1.35, 2.6, .05), (.95, 2.45, .30), (.85, 2.6, .9), (.70 - .4 * w, 2.75, 1.6 + .2 * w), (.45 - .55 * w, 2.95, 2.05 + .1 * w), (.35 - .70 * w + a, 2.95, lerp(1.95, 1.72, w) + .1), (.30 - .78 * w + a, 2.85, lerp(1.95, 1.72, w))], look=(-.3, -.4), wide=.8, brow=.6, yaw=-.1, blink=lt - .9)
        for o, p, y, v in PG:
            f = (p + .9 * lt) % 1
            o.location = (1.1 * y * (1 + .8 * f), 3.2 - .7 * f, zb + .35 + .9 * v * f - 2.6 * f * f) if u > .46 else (0, 0, -9)
            if o.location.z < .02:
                o.location.z = .02 if u > .46 else -9
            o.rotation_euler = (5 * f, 4 * f * v, 6 * p)
        z.location = (-1.95 + .15, 2.35, 0)
        zi(T, t, z, (.46, -.20, 1.35, .5, .4), (-.24, -.28, 1.05, -.1, .1), 1, yaw=.45, brows=.8, blink=lt - .8)
        dolly(u, (1.15, -1.0, 1.45), (-.15, -1.15, 1.75), (.0, 3.4, 1.25), (-.05, 3.4, 1.35), 23, (.06, -.05))
        return {}
    return anim


def s_all(S, T):
    """The camera goes round the table with Burghi's finger: you? and you? and you? all of them?!; one after the other they look at their feet; the condor's glasses fall off his beak and swing on their chain."""
    S0.library(.85)
    fl = _round()
    LL = K.light("POINT", (0, 3.45, 1.35), 40, (1, .62, .26), .12)
    LL.visible_glossy = False
    Q_ = Party(3.9, 1.95)
    b = S0.burghi()
    p = Paper(1.0)
    keylight(1.0, (0, 3, 1.2))

    def anim(t, lt, u):
        fl.scale = (.020, .020, .046 + .006 * math.sin(17 * t))
        ks = [seg(u, .10 + .13 * i, .16 + .13 * i) for i in range(4)]
        fin = seg(u, .70, .80)
        lo = [(0, lerp(.1, -.95, k)) for k in ks]
        Q_.put(t, lt, lo, wide=lerp(.9, .5, fin), brow=.9, bow=fin, hop=tuple(.10 * math.sin(PI * k) for k in ks))
        ang = lerp(-1.25, 1.25, seg(u, .08, .62))
        rt = PI + .95 * math.sin(ang) if u < .66 else lerp(PI + .9, 2 * PI + .1, ease(seg(u, .66, .80)))
        bu(T, t, lt, b, 0, 2.15, rt, look=(.2, .2), wide=lerp(.9, 1.45, fin), brow=lerp(-.5, 1.1, fin), tilt=.06 * math.sin(4 * t), arms=(1.0 + .9 * fin, 1.65 + .3 * fin + .1 * math.sin(9 * t)), blink=lt - 1.)
        p.put(t, (3.0, 4.6, .35), -.6, look=(-.4, 0), wide=1. + .3 * fin, brow=.9 * fin, blink=lt - 1.1)
        a = lerp(-.55, .55, ease(u))
        dolly(u, (1.35 * math.sin(a - .2) - .6, -.35, 1.75), (1.35 * math.sin(a) + .2, -.65, 1.60), (-.35, 3.8, 1.02), (.15, 3.7, 1.02), 21, (-.05, .05))
        return {}
    return anim


def s_quarrel(S, T):
    """At the next desk: five scientists and one cake of stone: each cuts it differently; one gives the ice the biggest piece, one the wall; compasses and rulers wave, papers fly, a slice is thrown back and forth; they enjoy it."""
    S0.library(1.05)
    hb(S0.WAL(0), None, (0, 2.75, .70), (1.45, .55, .05), bevel=.02)
    for x in (-1.25, 1.25):
        for y in (2.35, 3.15):
            cyl(S0.WAL(0), None, (x, y, .33), .055, .66)
    MS = [ROCK((3, 1, 0, 5, 2)[j]) for j in range(5)]
    WD = []
    for a0, a1, i in ((0, 2.3, 0), (2.3, 4.4, 1), (4.4, 5.5, 2), (5.5, 2 * PI, 3)):
        E = K.empty("wdg", (0, 2.70, .76))
        for j in range(5):
            z0, z1 = .058 * j, .058 * j + .056
            n = max(3, int((a1 - a0) / .08))
            v = [(0, 0, z0), (0, 0, z1)] + [(.40 * math.cos(a), .40 * math.sin(a), zz) for a in np.linspace(a0, a1, n) for zz in (z0, z1)]
            F = [(2 + 2 * k, 4 + 2 * k, 5 + 2 * k, 3 + 2 * k) for k in range(n - 1)] + [(1, 3 + 2 * k, 5 + 2 * k) for k in range(n - 1)] + [(0, 4 + 2 * k, 2 + 2 * k) for k in range(n - 1)] + [(0, 2, 3, 1), (0, 1, 2 * n + 1, 2 * n)]
            K.mesh("wdg", v, F, MS[j], E, smooth=False)
        WD.append((E, (a0 + a1) / 2, i))
    FK = [Z.folk(k, (0, 0, 0), 0, .92) for k in ("expert1", "clerk2", "lady", "curator", "clerk1")]
    PS = [(-1.72, 2.75), (-.85, 3.55), (.05, 3.70), (.95, 3.55), (1.75, 2.70)]
    KN = []
    for i in range(2):
        E = K.empty("knf", (0, 0, 0))
        hb(K.pbr("s_stl", (.55, .56, .46), .15, metal=.9), E, (.20, 0, 0), (.20, .006, .032), bevel=.003)
        cyl(S0.WAL(0), E, (-.08, 0, 0), .018, .16, (0, PI / 2, 0))
        KN.append(E)
    RU = K.empty("rul", (0, 0, 0))
    hb(K.pbr("s_yel", (.62, .36, .045), .4, coat=1.), RU, (0, 0, 0), (.32, .006, .030), bevel=.003)
    for i in range(12):
        hb(S0.INK(), RU, (-.29 + .052 * i, -.008, .015), (.002, .002, .012 if i % 4 else .020), bevel=0)
    r = random.Random(4)
    SH = [(K.mesh("sht", np.zeros((6 * 4, 3)), OK.grid(6, 4), S0.CREAM(), None), r.random(), r.uniform(-1.8, 1.8), r.uniform(.6, 1.2)) for _ in range(12)]
    z = S0.ziad()
    keylight(1.25, (0, 2.8, 1.2))

    def anim(t, lt, u):
        for i, (f, (x, y)) in enumerate(zip(FK, PS)):
            f.R.location = (x, y, .04 * abs(math.sin(5 * t + 1.7 * i)))
            f.R.rotation_euler = (0, 0, (1.1, .35, 0, -.35, -1.1)[i])
            a = 6 * t + 1.9 * i
            f.pose(t + i, look=(.6 * math.sin(2 * t + i), -.2), wide=.9, brow=-.3 + .9 * math.sin(2 * t + 2 * i), yaw=.35 * math.sin(1.7 * t + i), nod=.08 * math.sin(4 * t + i), tilt=.06 * math.sin(3 * t + i), lean=.08 * math.sin(2 * t + i), talk=.5 + .5 * math.sin(11 * t + i), blink=(t + .7 * i) % 3 - 1, a=(.36 + .06 * math.cos(a), -.40, 1.05 + .16 * math.sin(a)), b=(-.36, -.38, .95 + .14 * math.sin(a + 2)), bob=.01)
        for E, am, i in WD:
            q = .10 + .10 * (.5 + .5 * math.sin(3 * t + 1.6 * i))
            E.location = (q * math.cos(am), 2.70 + q * math.sin(am), .76)
            E.rotation_euler = (0, 0, 0)
            if i == 3:                                                                     # the small slice flies to and fro
                w = (lt * .9) % 2
                f = w if w < 1 else 2 - w
                E.location = (lerp(-1.25, 1.25, f), 2.45, .95 + 1.0 * math.sin(PI * (w % 1)))
                E.rotation_euler = (3 * f, 5 * f, 0)
        for i, E in enumerate(KN):
            F = FK[(1, 3)[i]]
            bpy.context.view_layer.update()
            a = 6 * t + 1.9 * (1, 3)[i]
            E.location = F.R.matrix_world @ Vector((.40, -.46, 1.05 + .16 * math.sin(a)))
            E.rotation_euler = (0, .5 * math.sin(a), -1.4)
        a = 6 * t
        RU.location = FK[0].R.matrix_world @ Vector((.42, -.48, 1.12 + .16 * math.sin(a)))
        RU.rotation_euler = (0, .8 * math.sin(a), .3)
        for o, p, x, v in SH:
            f = (p + .45 * lt) % 1
            c, d = np.meshgrid(np.linspace(-.5, .5, 6), np.linspace(-.5, .5, 4))
            th = 5 * f + 6 * p
            A.put(o, np.stack([x + .5 * math.sin(4 * f + p) + .26 * c * math.cos(th), 3.1 + .2 * d - .9 * f * p, 1.0 + 1.6 * v * math.sin(PI * f) * .9 + .26 * c * math.sin(th) + .03 * np.sin(8 * c + 9 * t)], -1).reshape(-1, 3))
        z.location = (-2.45 + .35, 2.0, 0)
        zi(T, t, z, (.42, -.22, 1.25, .4, .4), (-.30, -.24, 1.20, -.2, .4), 1, yaw=.40, brows=.8, tilt=.05, blink=lt - .8)
        dolly(u, (.95, -.95, 1.45), (-.25, -.85, 1.65), (-.1, 3., 1.12), (-.05, 3., 1.15), 23, (.06, -.05))
        return {}
    return anim


def s_fine(S, T):
    """The bill is still there: it comes down from the pulpit, round Burghi, round his wheel, round his neck, under the door and back; at its end hangs the condor's stamp, and he points with one feather at the hour glass."""
    S0.library(1.0)
    S0.pulpit((1.45, 4.4, 0), 1.0, -.20)
    p = Paper(1.05)
    BL = S0.Bill(.13, 120, "bil")
    b = S0.burghi()
    HG = K.empty("hgl", (2.05, 4.1, 1.07))
    for zz in (0, .34):
        cyl(O.BRASS(), HG, (0, 0, zz), .11, .025)
    V.lathe("hgl", [(.085, .02), (.085, .10), (.015, .17), (.085, .24), (.085, .33)], K.pbr("s_gls", (.75, .80, .66), .05, coat=1., alpha=.35), HG, n=40)
    sa = K.pbr("s_dun", (.62, .39, .145), .95)
    UP = K.prim("cone", "sup", sa, HG, loc=(0, 0, .225), rot=(PI, 0, 0), radius1=.065, radius2=.01, depth=.08, vertices=30)
    DN = K.prim("cone", "sdn", sa, HG, loc=(0, 0, .05), radius1=.075, radius2=.005, depth=.07, vertices=30)
    keylight(1.2, (0, 2.8, 1.2))

    def anim(t, lt, u):
        g = ease(seg(u, .02, .55))
        w = .03 * math.sin(3 * t)
        P_ = [(1.05, 4.00, 1.08), (.85, 3.75, 1.0), (.70, 3.5, .45), (.55, 3.25, .20)]
        for i in range(34):
            f = i / 33
            a = PI * .2 + f * 6.2 * PI
            q = .52 - .12 * f
            P_.append((-.25 + q * math.cos(a), 2.75 + q * math.sin(a), .16 + 1.02 * f + .02 * math.sin(5 * a + 4 * t)))
        P_ += [(-1.0, 2.5, 1.05 + w), (-1.45, 2.3, .55), (-1.7, 2.1, .06), (-2.1, 1.8, .03)]
        n = max(3, int(len(P_) * lerp(.10, 1, g)))
        Q = P_[:n]
        BL.put(Q, side=(0, 0, 1), front=(0, -1, 0))
        st = 1 - seg(u, .5, .62)
        bu(T, t, lt, b, -.25, 2.75, .10 + .25 * math.sin(4 * t) * st, look=(.5, .4), wide=1.35, brow=1.1, tilt=.08 * math.sin(5 * t), arms=(.45 + .25 * math.sin(9 * t), .45 + .25 * math.sin(9 * t + 2)), blink=lt - 1.)
        pt = ease(seg(u, .58, .70))
        p.put(t, (1.35, 4.65, 1.02), -.25, look=(-.4 + .9 * pt, -.4), wide=.4, brow=-.6, blink=lt - 1.1, wing2=.9 * pt)
        UP.scale = (1 - .5 * u, 1 - .5 * u, 1 - .6 * u)
        DN.scale = (.7 + .3 * u, .7 + .3 * u, .5 + .6 * u)
        dolly(u, (-1.25, -.55, 1.45), (.35, -.65, 1.50), (.05, 3.2, 1.08), (.25, 3.3, 1.15), 25, (-.06, .05))
        return {}
    return anim


def s_grain(S, T):
    """Ziad picks a single grain of sand from the table with tweezers and holds it to the light; under Burghi's magnifying glass it is as big as a pumpkin, golden, and has a face; it waves goodbye, jumps, and splashes into the river, who carries it off."""
    S0.library(1.0)
    hb(S0.WAL(0), None, (.25, 2.75, .70), (1.35, .50, .05), bevel=.02)
    for x in (-.95, 1.45):
        for y in (2.4, 3.1):
            cyl(S0.WAL(0), None, (x, y, .33), .055, .66)
    MG = K.empty("mag", (0, 0, 0))
    ring(O.BRASS(), MG, (0, 0, 0), .36, .030, (PI / 2, 0, 0))
    GL_ = cyl(K.pbr("s_gls", (.75, .80, .66), .02, coat=1., alpha=.14), MG, (0, 0, 0), .35, .012, (PI / 2, 0, 0))
    GL_.visible_shadow = False
    cyl(S0.WAL(0), MG, (0, 0, -.52), .030, .34)
    GR_ = K.empty("grn", (0, 0, 0))
    r = np.random.default_rng(4)
    v = []
    for la in np.linspace(-PI / 2, PI / 2, 14):
        for lo in np.linspace(0, 2 * PI, 20, endpoint=False):
            q = 1 + .10 * math.sin(3 * lo + 2 * la) + .07 * math.sin(5 * la + lo) + r.uniform(-.03, .03)
            v.append((q * math.cos(la) * math.sin(lo), -q * math.cos(la) * math.cos(lo), .88 * q * math.sin(la)))
    K.mesh("grn", v, [(j * 20 + i, j * 20 + (i + 1) % 20, (j + 1) * 20 + (i + 1) % 20, (j + 1) * 20 + i) for j in range(13) for i in range(20)], K.pbr("s_grn", (.66, .38, .080), .12, coat=1., bump=.5, bscale=3, col2=(.80, .56, .22), cscale=1.2, sss=.3), GR_, smooth=False).modifiers.new("b", "BEVEL").width = .03
    Y = S0.Eyes(GR_, (0, -1.02, .16), 2.7, gap=.115, brow=K.pbr("s_wbr", (.09, .075, .045), .8))
    MO = ball(S0.INK(), GR_, (0, -1.0, -.28), (.14, .04, .05))
    HN = [ball(K.pbr("s_grn2", (.66, .38, .080), .2, coat=1.), GR_, (q * 1.15, -.2, -.1), .17) for q in (-1, 1)]
    TW = K.empty("twz", (0, 0, 0))
    for q in (-1, 1):
        K.tube("twz", [(q * .004, 0, 0), (q * .018, 0, .10), (0, 0, .22)], .006, K.pbr("s_stl", (.55, .56, .46), .15, metal=.9), TW)
    rv = River(.17)
    b, z = S0.burghi(), S0.ziad()
    keylight(1.25, (0, 2.7, 1.2))

    def anim(t, lt, u):
        jp = seg(u, .66, .84)
        big = ease(seg(u, .30, .42))
        s = lerp(.016, .235, big) * (1 - .6 * seg(jp, .3, 1))
        c = Vector((.10, 2.30, 1.38))
        z.location = (-.98, 2.95, 0)
        zi(T, t, z, (.74, -.46, 1.30 + .02 * math.sin(2 * t), .2, .3), (-.24, -.28, 1.05, -.1, .1), 1, yaw=.42, brows=.8, blink=lt - .8)
        TW.location, TW.rotation_euler = (c.x - .02, c.y, c.z + .02), (0, -1.0, 0)
        if big > .1:
            TW.location = (0, 0, -9)
        tg = Vector((1.55, 1.95, .55))
        GR_.location = c.lerp(tg, jp) + Vector((0, 0, .55 * math.sin(PI * jp) + .02 * math.sin(5 * t))) if jp < 1 else Vector((1.50, 1.85, .62 + .05 * math.sin(5 * t)))
        GR_.scale = (s,) * 3
        GR_.rotation_euler = (0, .10 * math.sin(3 * t) + 5 * jp * (jp < 1), 0)
        wv = seg(u, .46, .50) * (1 - seg(u, .64, .66))
        HN[1].location = (1.12, -.3, .25 + .9 * wv + .35 * math.sin(16 * t) * wv)
        Y.put((.3 * math.sin(2 * t), .1), 1., lt - 1.4, .7)
        MO.scale = (.14, .04, .04 + .07 * abs(math.sin(7 * t)) * big)
        out = seg(u, .62, .72)
        MG.location = Vector((.10 + .9 * out, 2.02, 1.38 - .3 * out)) if u > .20 else Vector((lerp(1.6, .10, ease(seg(u, .05, .20))), 2.02, 1.38))
        MG.rotation_euler = (0, .04 * math.sin(2 * t) - .6 * out, 0)
        bu(T, t, lt, b, 1.30, 3.15, -.42, look=(-.5, -.1 - .5 * jp), wide=1.15, brow=.8, tilt=.05 * math.sin(3 * t), arms=(1.95, 1.0), blink=lt - 1.)
        g = ease(seg(u, .56, .70))
        go = seg(u, .86, 1.)
        rv.put(t, [(3.0 + go, 2.1, .05), (2.6 + go, 1.95, .12), (2.2 + go, 1.9, .30), (1.95 + .6 * go, 1.9, lerp(.1, .50, g)), (1.60 + .7 * go, 1.9, lerp(.1, .46, g)), (1.35 + .8 * go, 1.85, lerp(.1, .50, g)), (1.10 + .9 * go, 1.80, lerp(.1, .66, g))], look=(-.2, .5), wide=.9, brow=.7, yaw=-.25, blink=lt - 1.9)
        dolly(u, (-.75, -.35, 1.55), (.45, -.45, 1.45), (.05, 2.6, 1.22), (.25, 2.6, 1.12), 27, (-.05, .05))
        return {}
    return anim
