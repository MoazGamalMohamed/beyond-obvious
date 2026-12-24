"""FILM 37, scene 10: the plan.

Lines: 0 B this dog isn't moving! has it died? | 1 Z no. it's full! all of them are full! | 2 B and the plates are still heaped! | 3 Z this is the weapon... their number! nobody can eat millions | 4 B they drowned the restaurant in food! | 5 Z and had they come out a few every year... none would be left | 6 B and who are those dancing over there? | 7 Z caterpillars! all the birds forgot them... so their number doubled! | 8 B a party inside a party! I want the ticket money! | 9 Z eighty kinds of forest birds changed their food that spring"""
import math
import random

try:
    import bpy
    import bronze as Z
    import cola as CO
    import godwit as P
    import grove as GR
    import kit as K
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import band as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from band import Zeez, home, key, lawn
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "Wikipedia"), (7, 7, "UMD"), (9, 9, "UMD")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_dog)), dict(t0=w(1) - .3, f=live(s_full)), dict(t0=w(2) - .3, f=live(s_plates)), dict(t0=w(3) - .3, f=live(s_weapon)),
            dict(t0=w(4) - .3, f=live(s_drowned)), dict(t0=w(5) - .3, f=live(s_few)), dict(t0=w(6) - .3, f=live(s_who)), dict(t0=w(7) - .3, f=live(s_worms)),
            dict(t0=w(8) - .3, f=live(s_money)), dict(t0=w(9) - .3, f=live(s_eighty))]


KN = (("squirrel", -2.05, .92), ("robin", -1.05, .86), ("dog", 0., 1.12), ("turtle", 1.10, .95), ("fox", 2.10, 1.0))


def after(seed=1, look="sum37", k=1., table=True, heap=70, guests=True, h=.30):
    """The same table three days later, bright noon: hills of singers on the plates, everybody round and sleepy."""
    P.air(look, k)
    R.lawn(look, k, (), seed, 22000)
    R.oak((-3.3, 6.4, 0), 6.6, .44, seed + 3)
    R.oak((3.4, 6.8, 0), 6.4, .42, seed + 4)
    R.home((-6.6, 10.5, 0), 1.0, .2, 2, 0)
    R.home((6.4, 10.5, 0), 1.0, -.2, 0, 0)
    G_, H_ = [], []
    if table:
        R.bench((0, 2.75, 0), 5.3, .72, .62)
        box(mat("n_cl2", (.80, .36, .05), .9, bump=.3, bscale=70), None, (0, 2.75, .632), (4.9, .50, .012), bevel=.004)
    if guests:
        for i, (kd, x, s) in enumerate(KN):
            G_.append(R.Beast(kd, (x, 3.42, .22), 0, s, True, False))
            box(O.WOOD(0), None, (x, 3.5, .11), (.66, .56, .22), bevel=.02)
            if heap:
                R.dish((x, 2.60, .64), 1.45)

                def pl(j, r, x=x):
                    a, q = r.uniform(0, 2 * PI), r.random() ** .6
                    zz = (1 - q) * h
                    return (x + .20 * q * math.cos(a), 2.60 + .15 * q * math.sin(a), .665 + zz), (r.uniform(-.5, .5), r.uniform(-.6, .6), r.uniform(-PI, PI))
                H_ += [(o, b, f) for o, b, f in R.crowd("adult", heap, pl, (.085, .115), 20 + i)]
    key(.55, (0, 2.5, .9))
    return G_, H_


def wig(H_, t, a=.010):
    for o, b, f in H_:
        o.location = b + Vector((0, 0, a * abs(math.sin(5 * t + 6 * f))))


def doze(G_, t, lt, full=1.):
    for i, g in enumerate(G_):
        b_ = .5 + .5 * math.sin(1.6 * t + i)
        g.pose(t + i, (.0, -.3), jaw=.12 * b_, a=-.15, wide=-.35, full=full + .08 * b_, lean=-.12, tilt=.10 * (1 if i % 2 else -1), blink=.08 if i % 2 else 9)


def s_dog(S, T):
    """This dog isn't moving: noon; the dog lies back in its chair, belly like a ball, tongue out; Burghi with his ear on the belly, lifts an eyelid, waves a napkin."""
    G_, H_ = after(61, guests=False, table=False)
    d = R.Beast("dog", (.42, 2.75, .20), -.15, 1.55, True, False)
    box(O.WOOD(0), None, (.42, 2.85, .10), (1.0, .8, .20), bevel=.02)
    tg = ball(mat("n_tng", (.62, .10, .05), .4, coat=.7), d.H, (.05, -.36, -.14), (.06, .035, .10), (.3, 0, .2))
    b = R.burghi()

    def anim(t, lt, u):
        c = math.sin(1.6 * t)
        d.pose(t, (0, -.2), jaw=.5, a=-.2, wide=-.4, full=1.25 + .08 * c, lean=-.18, tilt=.22, blink=.08)
        k = ease(seg(u, .08, .35))
        bu(T, t, lt, b, lerp(-1.4, -.62, k), 2.05, .75, z=.02 + .02 * abs(math.sin(9 * t)) * (k < 1), look=(.8, -.2), wide=1.35, brow=.9, tilt=.30 * k, nod=.12 * k, arms=(1.2, 1.4 + .3 * math.sin(7 * t) * seg(u, .5, .6)), blink=lt - 1.5)
        dolly(u, (.55, -1.05, 1.0), (-.10, -.75, 1.05), (.05, 2.4, .80), (.05, 2.4, .85), 23, (.05, -.05))
        return {}
    return anim


def s_full(S, T):
    """All of them are full: along the table: robin with a loosened napkin, turtle on its back in the chair, squirrel asleep on the plate's edge; Ziad covers one with a napkin."""
    G_, H_ = after(62, heap=26, h=.12)
    z = R.ziad((-2.75, 2.15, 0), .60)

    def anim(t, lt, u):
        doze(G_, t, lt, .95)
        wig(H_, t)
        zi(T, t, z, (.55, -.25, 1.08 + .03 * math.sin(3 * t), .9, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .25)), yaw=.30, pitch=.05, brows=.7, blink=lt - 1.4)
        dolly(u, (1.35, -.95, 1.15), (-.35, -1.35, 1.35), (.9, 3.0, .85), (-.35, 2.9, .92), 21, (-.05, .04))
        return {}
    return anim


def s_plates(S, T):
    """The plates are still heaped: from above the cloth: hills of singers on every plate; Burghi with a waiter's napkin counts plates and gives up."""
    G_, H_ = after(63, heap=95, h=.42)
    b = R.burghi()

    def anim(t, lt, u):
        doze(G_, t, lt, .9)
        wig(H_, t, .016)
        k = ease(seg(u, .05, .7))
        bu(T, t, lt, b, lerp(-1.5, .75, k), 1.80, .15, z=.02 + .04 * abs(math.sin(8 * t)) * (k < 1), look=(.4, -.3), wide=1.4, brow=.9, tilt=.08 * math.sin(4 * t), arms=(1.5, 1.5 + .2 * math.sin(6 * t)), blink=lt - 2.1)
        dolly(u, (-.95, -.75, 1.65), (.25, -.95, 1.75), (-.45, 2.6, .85), (.15, 2.6, .85), 22, (.05, -.05))
        return {}
    return anim


def s_weapon(S, T):
    """The weapon is their number: a scale as tall as a man: left all the guests on one pan; right a mountain of singers: the pan sinks, and it goes on raining singers."""
    after(64, table=False, guests=False)
    cyl(O.WOOD(1), None, (0, 3.2, 1.05), .055, 2.1, bevel=.01)
    cyl(O.WOOD(1), None, (0, 3.2, .05), .42, .10, bevel=.02)
    ball(R.GOLD(), None, (0, 3.2, 2.14), (.075,) * 3)
    BM = K.empty("bmm", (0, 3.2, 1.98))
    box(O.WOOD(0), BM, (0, 0, 0), (3.0, .07, .09), bevel=.012)
    PN = []
    for s in (-1, 1):
        E = K.empty("pan", (0, 0, 0))
        V.lathe("pan", [(0, 0), (.45, .02), (.66, .10), (.68, .14), (.65, .13), (.44, .045), (0, .025)], R.GOLD(), E, n=70)
        for a in (.5, 2.6, 4.7):
            K.tube("chn", [(.64 * math.cos(a), .64 * math.sin(a), .12), (0, 0, 1.12)], .008, R.GOLD(), E)
        PN.append(E)
    G_ = [R.Beast(kd, (x, y, .05), 0, .50, True, False) for kd, x, y in (("dog", 0, .12), ("fox", -.30, .05), ("robin", .30, .05), ("turtle", -.12, -.25), ("squirrel", .18, -.25))]
    for g in G_:
        g.E.parent = PN[0]

    def pl(j, r):
        a, q = r.uniform(0, 2 * PI), r.random() ** .6
        return (.55 * q * math.cos(a), .55 * q * math.sin(a), .10 + .62 * (1 - q) * (j / 260) ** .4), (r.uniform(-.6, .6), r.uniform(-.6, .6), r.uniform(-PI, PI))
    H_ = R.crowd("adult", 260, pl, (.10, .14), 9)
    for o, _, _ in H_:
        o.parent = PN[1]
    z = R.ziad((-1.95, 2.45, 0), .45)

    def anim(t, lt, u):
        k = seg(u, .12, .85)
        a = lerp(-.16, .24, ease(k)) + .015 * math.sin(3 * t)
        BM.rotation_euler.y = a
        for s, E in zip((-1, 1), PN):
            E.location = (s * 1.42 * math.cos(a), 3.2, 1.98 - s * 1.42 * math.sin(a) - 1.14)
            E.rotation_euler = (0, .05 * math.sin(2 * t + s), 0)
        for i, (o, b_, f) in enumerate(H_):
            g = seg(k, i / 300, i / 300 + .12)
            o.location = b_ + Vector((0, 0, 2.6 * (1 - g) ** 1.6 if g < 1 else .008 * abs(math.sin(5 * t + 6 * f))))
            o.hide_render = g <= 0
        for i, g in enumerate(G_):
            g.pose(t + i, (.6, .3 * k), jaw=.2, a=.4 + .4 * k, wide=.5 + .6 * k, full=.9, blink=(lt + i) % 2.8)
        zi(T, t, z, (.55, -.25, 1.20, .5, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .22)), yaw=.32, brows=.8, blink=lt - 1.7)
        dolly(u, (-.45, -1.35, 1.25), (.15, -1.75, 1.45), (-.10, 3.0, 1.10), (0, 3.0, 1.15), 21, (.05, -.05))
        return {}
    return anim


def s_drowned(S, T):
    """They drowned the restaurant in food: a wave of singers pours through between the trees over the table, plates and Burghi swim on it; he rows with a ladle."""
    after(65, table=False, guests=False)
    b = R.burghi()
    bt = V.lathe("bwl", [(0, 0), (.36, .02), (.58, .20), (.66, .38), (.63, .38), (.54, .20), (.34, .05), (0, .035)], mat("n_pot", (.030, .17, .125), .3, coat=.9), None, n=70)
    ld = K.empty("ldl", (0, 0, 0))
    K.tube("ldl", [(0, 0, .75), (0, 0, -.20)], .018, O.WOOD(1), ld)
    ball(O.WOOD(1), ld, (0, 0, -.26), (.10, .10, .06))

    def pl(j, r):
        return (r.uniform(-3.4, 3.4), r.uniform(1.0, 5.2), 0), (r.uniform(-.5, .5), r.uniform(-.5, .5), r.uniform(-PI, PI))
    H_ = R.crowd("adult", 620, pl, (.17, .24), 12)
    h = lambda x, y, t: .24 + .14 * math.sin(1.7 * x + 2.4 * t) + .10 * math.sin(1.3 * y - 1.9 * t + .6 * x)

    def anim(t, lt, u):
        for o, b_, f in H_:
            x = (b_.x + 3.4 + .35 * t) % 6.8 - 3.4
            zz = h(x, b_.y, t)
            o.location = (x, b_.y, zz * (.35 + .65 * f))
        x = lerp(-.35, .15, u)
        zz = h(x, 2.2, t)
        tl = .18 * math.cos(1.7 * x + 2.4 * t)
        bt.location, bt.rotation_euler = (x, 2.2, zz), (.05 * math.sin(2 * t), -tl, 0)
        bu(T, t, lt, b, x, 2.2, .25, z=zz + .06, look=(.4, .2), wide=1.4, brow=.8, tilt=-tl, arms=(1.4 + .5 * math.sin(3.5 * t), 1.4), blink=lt - 1.8)
        ld.location, ld.rotation_euler = (x - .62, 1.85, zz + .55), (.45 * math.sin(3.5 * t), .35, 0)
        dolly(u, (.45, -1.15, .95), (-.10, -1.30, 1.30), (0, 2.4, .95), (0, 2.4, .95), 22, (.07, -.07))
        return {}
    return anim


def s_few(S, T):
    """A few every year: a line of small tables: on each only one singer on a plate, over each a hungry guest: snap, snap, snap: one table after the other is empty."""
    after(66, table=False, guests=False)
    z = R.ziad((-1.85, 1.95, 0), .45)
    G_, Q = [], []
    for i, (kd, x) in enumerate((("robin", -.95), ("squirrel", .0), ("fox", .95), ("dog", 1.95))):
        R.bench((x, 2.75, 0), .72, .55, .52)
        R.dish((x, 2.66, .535), 1.3)
        G_.append(R.Beast(kd, (x, 3.30, .14), 0, .92))
        box(O.WOOD(0), None, (x, 3.36, .07), (.55, .5, .14), bevel=.02)
        Q.append(Zeez("adult", .32, detail=0))

    def anim(t, lt, u):
        for i, (g, q) in enumerate(zip(G_, Q)):
            a = .30 + .16 * i
            k = seg(u, a, a + .05)
            c = math.sin(PI * seg(u, a - .05, a + .10))
            g.pose(t + i, (0, -.5), jaw=c + (.35 * abs(math.sin(9 * t)) if .1 < u - a < .22 else 0), lean=.22 * c, nod=.25 * c, a=(.5 + .7 * c, .5), wide=.9, full=.10 * k, blink=(lt + i) % 2.9)
            x = (-.95, .0, .95, 1.95)[i]
            q.pose(t + i, (x, 2.64, .57 + .32 * c) if k < 1 else (0, 0, -9), 0, stand=1., wide=1.2, look=(0, .7), sing=.6 * (k == 0))
        zi(T, t, z, (.55, -.25, 1.02, .9, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .22)), yaw=.35, brows=-.1, blink=lt - 1.6)
        dolly(u, (-.75, -1.15, 1.20), (.35, -1.35, 1.25), (-.35, 2.8, .85), (.15, 2.8, .85), 22, (-.05, .05))
        return {}
    return anim


class Grub:
    """A caterpillar that dances on its hind end: green balls, big eyes, a tiny hat for some."""

    def __init__(self, s=.3, hat=0, seed=1):
        self.E = K.empty("grb", (0, 0, 0))
        self.E.scale = (s,) * 3
        self.f = random.Random(seed).random() * 6
        a, b = mat("n_g1", (.36, .52, .045), .5, coat=.6, bump=.2, bscale=20), mat("n_g2", (.74, .62, .07), .5, coat=.6)
        self.S = [ball(a if i % 2 else b, self.E, (0, 0, 0), ((.17 - .008 * i),) * 3) for i in range(7)]
        self.F = [ball(mat("n_gft", (.62, .24, .03), .6), self.E, (0, 0, 0), (.035,) * 3) for _ in range(10)]
        H_ = self.H = K.empty("grh", (0, 0, 0), self.E)
        ball(a, H_, (0, 0, 0), (.21, .20, .19))
        for q in (-1, 1):
            ball(mat("n_gew", (.94, .88, .72), .1, coat=1.), H_, (q * .085, -.15, .05), (.075, .06, .085))
            ball(mat("n_pup", (.004, .004, .004), .08, coat=1.), H_, (q * .080, -.205, .05), (.034, .016, .042))
            K.tube("ant", [(q * .06, 0, .16), (q * .12, -.02, .30)], .012, b, H_)
            ball(b, H_, (q * .12, -.02, .31), (.028,) * 3)
        K.tube("smi", [(-.07, -.180, -.055), (0, -.196, -.085), (.07, -.180, -.055)], .010, O.INK(), H_)
        if hat:
            V.lathe("cap", [(.13, .15), (.06, .30), (0, .44)], mat("n_cap%d" % hat, ((.80, .30, .03), (.05, .24, .16))[hat % 2], .6), H_, n=30)

    def pose(self, t, loc, rot=0., k=1.):
        self.E.location, self.E.rotation_euler = loc, (0, 0, rot)
        w = lambda i: .055 * i * math.sin(6 * t + self.f - .5 * i) * k
        for i, o in enumerate(self.S):
            o.location = (w(i), .10 - .02 * i + (.12 if i == 0 else 0), .13 + .19 * i)
        for j, o in enumerate(self.F):
            i = j // 2 + 2
            q = -1 if j % 2 else 1
            o.location = (w(i) + q * .19, .02, .15 + .19 * i + .05 * math.sin(9 * t + j) * k)
        self.H.location = (w(7), -.06, .13 + .19 * 7 + .05)
        self.H.rotation_euler = (.05, .22 * math.sin(6 * t + self.f - 3) * k, 0)


def leafy(seed, look="sum37", k=1.):
    """A world among the leaves: one bough as a dance floor, great leaves around."""
    P.air(look, k)
    K.tube("bgh", [(-4.6, 3.2, .10), (-1.6, 2.9, -.10), (1.4, 2.95, -.12), (4.6, 3.3, .15)], .34, R.bark(), None, [1.1, 1, 1, .8])
    R.leaves([(-3.2, 5.2, 1.0, 1.2), (-1.2, 6.0, 2.2, 1.2), (1.1, 6.2, 2.4, 1.2), (3.2, 5.2, 1.2, 1.2), (0, 6.6, .4, 1.3), (-3.6, 4.4, 2.9, 1.0), (3.8, 4.4, 2.9, 1.0)], 2300, .34, seed, (.060, .19, .035), (.22, .38, .05))
    R.garland((-3.0, 4.3, 2.35), (3.0, 4.3, 2.35), 15, .45)
    key(.8, (0, 2.8, .7))


def s_who(S, T):
    """Who are those? Burghi parts two great leaves like a curtain and looks into a small ballroom: garlands, a mirror ball, a crowd of green and yellow dancers."""
    leafy(5, "gol37", .95)
    GB = [Grub(.36 if i < 5 else .28, i % 3, i) for i in range(11)]
    MB = ball(K.pbr("n_mbl", (.95, .74, .36), .12, 1., bump=.0), None, (.35, 3.6, 2.0), (.20,) * 3)
    b = R.burghi()
    lf = [box(mat("n_blf", (.075, .22, .04), .55, coat=.5, bump=.3, bscale=9), None, (0, 0, 0), (1, 1, 1)) for _ in range(0)]

    def anim(t, lt, u):
        for i, g in enumerate(GB):
            x = -.75 + .36 * (i % 6) + .18 * (i // 6)
            g.pose(t, (x, 2.78 + .45 * (i // 6), .22 + .05 * abs(math.sin(6 * t + i))), .3 * math.sin(t + i))
        MB.rotation_euler.z = 2 * t
        k = ease(seg(u, .05, .3))
        bu(T, t, lt, b, lerp(-2.4, -1.45, k), 2.25, .85, z=.0, look=(.9, .1), wide=1.4, brow=.9, tilt=.10, nod=.04, arms=(1.9, 1.7), blink=lt - 1.3)
        dolly(u, (-.75, -.75, 1.05), (.15, -.45, 1.0), (-.35, 2.8, .85), (-.05, 2.8, .80), 23, (-.05, .05))
        return {}
    return anim


def s_worms(S, T):
    """Caterpillars, twice as many: on the bough a row of dancers; above them five empty nests with a sign... the birds sit with their backs turned, beaks full; every beat another dancer pops up between."""
    leafy(6)
    GB = [Grub(.40, i % 3, 30 + i) for i in range(12)]
    z = R.ziad((-1.75, 2.35, -.75), .55)
    BD = [R.Beast("robin", (x, 4.0, 1.55), 0, .62, False, False) for x in (-.4, .7, 1.8)]
    K.tube("bgh", [(-1.4, 4.1, 1.62), (.6, 4.05, 1.55), (3.4, 4.2, 1.75)], .10, R.bark(), None)

    def anim(t, lt, u):
        for i, g in enumerate(GB):
            row = i // 6
            x = -.75 + .46 * (i % 6) + .23 * row
            k = 1 if row == 0 else ease(seg(u, .35 + .06 * (i % 6), .41 + .06 * (i % 6)))
            g.E.scale = (.40 * k + .0001,) * 3
            g.pose(t, (x, 2.72 + .30 * row, .20 + .05 * abs(math.sin(6 * t + i))), .2 * math.sin(t + i))
        for i, o in enumerate(BD):
            o.E.rotation_euler.z = PI
            o.pose(t + i, (0, -.3), a=.1, full=.8, wide=-.2, tilt=.1 * math.sin(2 * t + i), blink=.08)
        zi(T, t, z, (.55, -.25, 1.22, .9, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .22)), yaw=.38, tilt=.06 * math.sin(6 * t), brows=.9, blink=lt - 1.6)
        dolly(u, (-.65, -1.05, 1.05), (.25, -.95, 1.15), (-.25, 2.8, .78), (.05, 2.8, .85), 23, (.05, -.05))
        return {}
    return anim


def s_money(S, T):
    """I want the ticket money! Burghi with an open ticket box goes along the dancers; each one drops in... a leaf; he looks into the box: leaves."""
    leafy(7, "gol37", 1.)
    GB = [Grub(.40, i % 3, 50 + i) for i in range(6)]
    b = R.burghi()
    E = K.empty("tbx", (0, 0, 0))
    m = O.WOOD(1)
    for x, y, w, d in ((-.17, 0, .02, .26), (.17, 0, .02, .26), (0, -.12, .36, .02), (0, .12, .36, .02)):
        box(m, E, (x, y, .09), (w, d, .18), bevel=.003)
    box(m, E, (0, 0, .01), (.36, .26, .02), bevel=.002)
    L_ = R.leaves([(0, 0, .10, .10)], 26, .10, 8, (.10, .30, .04), (.34, .48, .06), 0, .1)
    L_.parent = E
    FL = [R.leaves([(0, 0, 0, .001)], 1, .15, 60 + i, (.10, .30, .04), (.34, .48, .06), 0, .1) for i in range(3)]

    def anim(t, lt, u):
        for i, g in enumerate(GB):
            g.pose(t, (-.15 + .42 * i, 2.80, .20 + .05 * abs(math.sin(6 * t + i))), -.2)
        bu(T, t, lt, b, -.85, 2.05, .55, z=.02, look=(.7, .0 - .8 * seg(u, .6, .7)), wide=1.1 + .3 * seg(u, .65, .72), brow=-.5 + 1.4 * seg(u, .65, .72), tilt=.07 * math.sin(4 * t), arms=(1.4, 1.5), blink=lt - 1.1)
        E.location, E.rotation_euler = (-.50, 1.70, .74), (.25, 0, .3)
        for i, o in enumerate(FL):
            f = seg(u, .15 + .14 * i, .30 + .14 * i)
            a, c = Vector((-.15 + .42 * i, 2.65, 1.15)), Vector((-.50, 1.70, .90))
            o.location = a.lerp(c, f) + Vector((0, 0, .45 * math.sin(PI * f))) if 0 < f < 1 else (0, 0, -9)
            o.rotation_euler = (5 * f, 0, 3 * f)
        dolly(u, (.35, -.75, 1.25), (-.10, -.55, 1.30), (-.15, 2.4, .92), (-.25, 2.3, .92), 23, (.05, -.05))
        return {}
    return anim


def s_eighty(S, T):
    """Eighty kinds of birds changed their food: a feathered choir on five boughs, each bird a different size and colour of the forest; all turn their heads at once to the singer in the middle."""
    P.air("sum37", 1.)
    bk = R.bark()
    for i in range(5):
        K.tube("bgh", [(-4.2, 4.2 + .25 * i, .05 + .55 * i), (0, 4.0 + .25 * i, -.05 + .55 * i), (4.2, 4.2 + .25 * i, .08 + .55 * i)], .075, bk, None)
    K.tube("bgh", [(-4.4, 2.7, -.10), (-1.4, 2.35, -.32), (1.2, 2.38, -.32), (4.4, 2.8, -.05)], .32, bk, None, [1.1, 1, 1, .8])
    R.leaves([(-4.0, 5.8, 1.2, 1.1), (-2.2, 6.6, 2.8, 1.2), (0, 7.0, 3.4, 1.3), (2.2, 6.6, 2.8, 1.2), (4.0, 5.8, 1.2, 1.1)], 2400, .26, 9)
    key(.9, (0, 3.6, 1.2))
    C = [((.115, .095, .060), (.78, .22, .030)), ((.30, .16, .05), (.80, .62, .32)), ((.42, .30, .04), (.85, .66, .12)), ((.05, .16, .12), (.62, .56, .30)), ((.33, .055, .025), (.75, .42, .16)), ((.09, .075, .055), (.70, .60, .42))]
    MT = mat.__globals__["_M"]
    r = random.Random(5)
    BD = []
    keep_ = R.Beast.C["robin"]
    for i in range(40):
        row = i // 8
        cc = C[(i * 5 + row) % 6]
        R.Beast.C["robin"] = cc
        for q in ("n_b1robin", "n_b2robin"):                                          # a fresh pair of feathers for every kind
            MT.pop(q, None)
        o = R.Beast("robin", (-2.75 + .78 * (i % 8) + .2 * (row % 2), 3.95 + .25 * row, .02 + .55 * row), 0, r.uniform(.34, .52), False, False)
        BD.append((o, r.random() * 6))
    R.Beast.C["robin"] = keep_
    q = Zeez("adult", .55)
    cyl(O.WOOD(1), None, (.55, 2.45, .17), .30, .34, bevel=.02)
    z = R.ziad((-.75, 2.30, 0), .25)

    def anim(t, lt, u):
        k = ease(seg(u, .42, .52))
        for o, f in BD:
            o.pose(t + f, (.3 * math.sin(t + f), -.2 * k), jaw=.7 * abs(math.sin(5 * t + f)) * (1 - k), yaw=lerp(.6 * math.sin(.9 * t + f), -.30 * o.E.location.x / 3, k), nod=.22 * k, a=.1, wide=.6 + .4 * k, blink=(lt + f) % 3)
        q.pose(t, (.55, 2.45, .35), -.1, stand=1., wide=.8 + .6 * k, sing=1 - k, look=(0, .3), blink=lt - 1.2)
        zi(T, t, z, (.55, -.22, 1.55, .3, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .22)), yaw=.22, brows=.8, blink=lt - 2.)
        dolly(u, (.75, -1.35, 1.15), (.05, -1.55, 1.45), (-.05, 3.0, 1.15), (0, 3.2, 1.30), 21, (.05, -.05))
        return {}
    return anim
