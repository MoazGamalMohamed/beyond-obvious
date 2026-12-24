"""FILM 43, scene 7: the barber of mountains.

Lines: 0 Z this is the barber of mountains! his tools: wind and rain and ice! | 1 B a mountain on the barber's chair! take a little off above the ears! | 2 Z grain after grain... until the mountain becomes a plain! | 3 B oh dear! he has become completely bald! | 4 Z as long as the rock is high... its pages are not written, they are wiped out! | 5 B and when are the pages written then? | 6 Z when the land sinks... and the sea covers it with sand and mud! | 7 B so we look for the one who raised the land... then let it down! | 8 Z well done! and there is a man who understood this long before us!"""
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
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_shop)), dict(t0=w(1) - .3, f=live(s_ears)), dict(t0=w(2) - .3, f=live(s_grain)), dict(t0=w(3) - .3, f=live(s_bald)),
            dict(t0=w(4) - .3, f=live(s_wiped)), dict(t0=w(5) - .3, f=live(s_pencil)), dict(t0=w(6) - .3, f=live(s_sink)), dict(t0=w(7) - .3, f=live(s_lever)),
            dict(t0=w(8) - .3, f=live(s_portrait))]


class Goat:
    """The barber: a mountain goat with a striped apron, big horns, a beard and small round glasses."""

    def __init__(self, s=1.):
        E = self.E = K.empty("goa", (0, 0, 0))
        E.scale = (s,) * 3
        iv = K.pbr("s_goa", (.66, .58, .42), .85, bump=1., bscale=26, col2=(.74, .68, .52), cscale=6, sss=.12)
        hn = K.pbr("s_hrn", (.20, .125, .065), .5, bump=.8, bscale=16)
        self.B = B = K.empty("gob", (0, 0, 0), E)
        ball(iv, B, (0, 0, .72), (.27, .23, .36))
        gs = K.pbr("s_grc", (.035, .20, .11), .6)
        for i in range(9):
            a = -1.15 + 2.3 * i / 8
            hb(gs if i % 2 else S0.CREAM(), B, (.285 * math.sin(a), -.245 * math.cos(a), .62), (.040, .010, .30), (0, 0, a), bevel=.004)
        ring(O.BRASS(), B, (0, -.01, .93), .19, .010)
        self.H = H_ = K.empty("goh", (0, -.03, 1.17), B)
        ball(iv, H_, (0, 0, .04), (.17, .18, .19))
        ball(iv, H_, (0, -.17, -.05), (.105, .14, .095))
        ball(K.pbr("s_nos", (.10, .055, .035), .4, coat=.5), H_, (0, -.300, -.02), (.052, .025, .035))
        for q in (-1, 1):
            K.tube("hrn", [(q * .07, .02, .19), (q * .12, .08, .38), (q * .20, .22, .46), (q * .27, .34, .36), (q * .29, .36, .22)], .050, hn, H_, [1.1, 1., .85, .6, .15])
            o = ball(iv, H_, (q * .235, .02, .08), (.115, .030, .050))
            o.rotation_euler = (0, q * .35, 0)
        for i in range(7):
            K.prim("cone", "brd", iv, H_, loc=(.028 * (i - 3), -.20 - .01 * (i % 2), -.20 + .008 * abs(i - 3)), rot=(PI, 0, 0), radius1=.030, radius2=.003, depth=.20 - .02 * abs(i - 3), vertices=12)
        self.Y = S0.Eyes(H_, (0, -.155, .10), .85, gap=.095, brow=hn)
        for q in (-1, 1):
            ring(O.BRASS(), H_, (q * .080, -.205, .10), .072, .006, (PI / 2, 0, 0))
        self.L = []
        for q in (-1, 1):
            cyl(iv, E, (q * .12, 0, .20), .060, .40)
            ball(hn, E, (q * .12, -.02, .04), (.075, .095, .045))
            self.L.append([q, K.tube("arm", [(0, 0, 0)] * 4, .058, iv, E, [1.15, 1., .95, .9]), ball(hn, E, (0, 0, 0), (.066, .066, .055))])

    def put(self, t, loc, yaw=0., look=(0, 0), wide=.7, blink=9., brow=.2, a=(.35, -.35, .85), b=(-.35, -.35, .85), nod=0., turn=0., tilt=0.):
        """a = the hand on the right of the picture, b = the other one."""
        self.E.location, self.E.rotation_euler = loc, (0, 0, yaw)
        self.B.location.z = .012 * math.sin(2 * t)
        self.H.rotation_euler = (nod, tilt, turn)
        self.Y.put(look, wide, blink, brow)
        for (q, o, hd), h in zip(self.L, (b, a)):
            s, h = Vector((q * .24, -.02, .90)), Vector(h)
            m = (s + h) / 2 + Vector((q * .09, .06, -.10))
            A.pts(o, [tuple(s), tuple(s.lerp(m, .6)), tuple(m.lerp(h, .3)), tuple(h)])
            hd.location = h


class Mount:
    """A mountain as a customer: rock with bands, pines for hair, eyes, a cape. put(t, k): k = 1 a proud peak, 0 a plain."""

    def __init__(self, s=1., seed=1, trees=26, cape=True):
        E = self.E = K.empty("mnt", (0, 0, 0))
        E.scale = (s,) * 3
        self.n, self.k = 64, 34
        r = np.random.default_rng(seed)
        self.p = r.uniform(0, 6, 6)
        self.o = [K.mesh("mnt", np.zeros((64 * 6, 3)), OK.grid(64, 6), ROCK((6, 1, 3, 4, 0, 2, 5)[j % 7]), E) for j in range(7)]
        self.Y = S0.Eyes(E, (0, 0, 0), 1.15, gap=.11, brow=mat("s_grs", (.13, .20, .060), .9, bump=1., bscale=20))
        self.mo = ball(S0.INK(), E, (0, 0, 0), (.05, .02, .02))
        rr = random.Random(seed)
        gr = mat("s_grs", (.13, .20, .060), .9, bump=1., bscale=20)
        self.T = []
        for i in range(trees):
            o = K.prim("cone", "pin", gr, E, radius1=.055, radius2=.003, depth=.20, vertices=12)
            self.T.append((o, rr.uniform(0, 2 * PI), rr.uniform(.72, 1.), rr.random()))
        self.cp = None
        if cape:
            n, k = 60, 10
            self.cp = K.mesh("cap", [((.36 + .28 * f + .020 * math.sin(9 * a) * f) * math.sin(a), -(.33 + .22 * f + .020 * math.sin(9 * a) * f) * math.cos(a), .42 - .52 * f) for f in np.linspace(0, 1, k) for a in np.linspace(0, 2 * PI, n)], OK.grid(n, k), S0.CREAM(), E)
            ring(K.pbr("s_grc", (.035, .20, .11), .6), E, (0, 0, .42), .35, .022)

    def r_(self, f, a, k):
        w = lerp(.50, .40, k) * (1 - f ** lerp(5., 1.05, k)) + .05 * k * (1 - f)
        return w * (1 + (.10 * np.sin(3 * a + self.p[0]) + .06 * np.sin(5 * a + self.p[1] + 3 * f) + .04 * np.sin(11 * a + self.p[2])) * (.25 + .75 * k))

    def put(self, t, k=1., look=(0, 0), wide=.7, blink=9., brow=.2, jaw=0., hair=1., base=.40):
        h = lerp(.16, 1.05, k)
        self.h = base + h
        for j, o in enumerate(self.o):
            a, f = np.meshgrid(np.linspace(0, 2 * PI, 64), np.linspace(j / 7, (j + 1) / 7, 6))
            bump = 1 + .03 * np.sin(PI * (f * 7 - j)) + .02 * (j % 2)
            r = self.r_(f, a, k) * bump
            A.put(o, np.stack([r * np.cos(a), .9 * r * np.sin(a), base + h * f + .02 * k * np.sin(4 * a + j)], -1).reshape(-1, 3))
        e = lerp(.45, .42, k)
        self.Y.E.location = (0, -.9 * float(self.r_(e, -PI / 2, k)) * 1.05 - .01, base + h * e)
        self.Y.put(look, wide, blink, brow)
        g = max(.05, e - lerp(.30, .20, k))
        self.mo.location, self.mo.scale = (0, -.9 * float(self.r_(g, -PI / 2, k)) * 1.06, base + h * g), (.055, .02, .012 + .05 * jaw)
        for o, a, f, q in self.T:
            on = max(.0001, min(1, 6 * (hair - q)))
            rr = float(self.r_(f * .97, a, k))
            o.location = (rr * math.cos(a) * .9, .9 * rr * math.sin(a) * .9 + .02, base + h * f * .97 + .06 * on)
            o.scale = (on,) * 3
            o.rotation_euler = (-.35 * math.sin(a), .35 * math.cos(a), 0)


def _bchair(loc, s=1.):
    """A barber's chair: brass foot, leather."""
    E = K.empty("bch", loc)
    E.scale = (s,) * 3
    V.lathe("bch", [(0, 0), (.34, 0), (.34, .03), (.10, .08), (.07, .12), (.07, .34), (0, .34)], O.BRASS(), E, n=50)
    le = K.pbr("s_lgr", (.030, .14, .085), .35, bump=.4, bscale=18, coat=.5)
    hb(le, E, (0, 0, .40), (.42, .40, .06), bevel=.04)
    hb(le, E, (0, .40, .85), (.40, .06, .42), bevel=.05)
    for q in (-1, 1):
        hb(O.BRASS(), E, (q * .46, -.02, .62), (.05, .30, .022), bevel=.012)
        cyl(O.BRASS(), E, (q * .46, .12, .50), .022, .24)
    hb(O.BRASS(), E, (0, -.48, .12), (.24, .12, .015), bevel=.008)
    return E


def _shop(k=1., chairs=(0,), my=5.1):
    """The shop: a cave of golden bands, three round mirrors with bulbs, a shelf of bottles, a floor of flagstones in two colours."""
    P.air("barb43", k)
    a_, b_ = K.pbr("s_fa", (.055, .15, .095), .25, coat=.6, bump=.2), K.pbr("s_fb", (.52, .41, .23), .25, coat=.6, bump=.2)
    for i in range(-7, 8):
        for j in range(-2, 9):
            hb(a_ if (i + j) % 2 else b_, None, (.8 * i, .8 * j + .4, -.03), (.394, .394, .03), bevel=.008)
    strata([(-9, -2), (-5.0, 2.0), (-4.2, my + .1), (0, my + .55), (4.2, my + .1), (5.0, 2.0), (9, -2)], 0, 4.6, 13, 35, .12, .20, rough=.06)
    mr = K.pbr("s_mir", (.62, .64, .52), .03, metal=1.)
    for i in (-1, 0, 1):
        x = 2.0 * i
        o = cyl(mr, None, (x, my - .10 - .12 * abs(i), 1.75), .66, .04, (PI / 2, 0, 0), n=80)
        del o
        ring(O.BRASS(), None, (x, my - .13 - .12 * abs(i), 1.75), .68, .035, (PI / 2, 0, 0))
        for j in range(12):
            a = 2 * PI * j / 12
            ball(glow("s_blb2", (1, .70, .32), 4.), None, (x + .80 * math.cos(a), my - .16 - .12 * abs(i), 1.75 + .80 * math.sin(a)), .042)
    hb(S0.WAL(0), None, (0, my - .30, .88), (3.3, .22, .03), bevel=.012)
    r = random.Random(6)
    for i in range(22):
        x = -3.0 + 6.0 * i / 21 + r.uniform(-.04, .04)
        m = K.pbr("s_bot%d" % (i % 4), ((.05, .22, .13), (.55, .30, .05), (.40, .085, .035), (.62, .55, .36))[i % 4], .08, coat=1.)
        h = r.uniform(.12, .26)
        V.lathe("bot", [(0, 0), (.045, 0), (.048, .7 * h), (.018, .85 * h), (.018, h), (.026, h), (.026, h + .03), (0, h + .03)], m, None, n=24).location = (x, my - .36, .91)
    for c in chairs:
        _bchair((c, 3.2, 0), 1.)


def _fan(par=None, s=1.):
    E = K.empty("fan", (0, 0, 0), par)
    E.scale = (s,) * 3
    for r_ in (.28, .20, .11):
        ring(O.BRASS(), E, (0, -.07, 0), r_, .006, (PI / 2, 0, 0))
    ring(O.BRASS(), E, (0, .03, 0), .29, .012, (PI / 2, 0, 0))
    for i in range(10):
        a = 2 * PI * i / 10
        cyl(O.BRASS(), E, (.14 * math.cos(a), -.07, .14 * math.sin(a)), .004, .28, (0, PI / 2 - a, 0), n=8)
    cyl(K.pbr("s_grc", (.035, .20, .11), .3, coat=1.), E, (0, .09, 0), .09, .16, (PI / 2, 0, 0))
    cyl(S0.WAL(1), E, (0, .06, -.36), .024, .20)
    BL = K.empty("bla", (0, -.01, 0), E)
    for i in range(4):
        o = ball(S0.TOM(), BL, (.13 * math.cos(PI / 2 * i), 0, .13 * math.sin(PI / 2 * i)), (.12, .012, .055))
        o.rotation_euler = (0, -PI / 2 * i, 0)
        o.rotation_euler.x = .3
    return E, BL


def _can(par=None, s=1.):
    """A watering can whose rose is on the -x side."""
    E = K.empty("can", (0, 0, 0), par)
    E.scale = (s,) * 3
    m = K.pbr("s_cop", (.50, .20, .075), .22, metal=.9)
    V.lathe("can", [(0, 0), (.13, 0), (.135, .02), (.12, .24), (.10, .25), (0, .24)], m, E, n=40)
    K.tube("can", [(-.11, 0, .05), (-.24, 0, .14), (-.36, 0, .27)], .022, m, E, [1.2, 1., .9])
    ball(m, E, (-.39, 0, .30), (.045, .07, .07), (0, .6, 0))
    K.tube("can", [(.12, 0, .05), (.24, 0, .10), (.25, 0, .22), (.10, 0, .27)], .014, m, E)
    return E


def s_shop(S, T):
    """The door springs open on a shop full of light: in the chairs sit three mountains in capes; between them dances the barber, a mountain goat: in one hoof a fan, in the other a watering can, and an icicle for a comb."""
    _shop(1.15, (-1.9, 0, 1.9))
    MT = [Mount(.86, i + 1, 20 + 5 * i) for i in range(3)]
    for i, m in enumerate(MT):
        m.E.location = (-1.9 + 1.9 * i, 3.15, .10)
    g = Goat(1.12)
    F_, BL = _fan(None, .9)
    C = _can(None, .9)
    r = random.Random(3)
    dr = K.pbr("s_drp", (.55, .75, .60), .05, coat=1.)
    DR = [(ball(dr, None, (0, 0, -9), .014), r.random(), r.uniform(-.09, .09), r.uniform(-.09, .09)) for _ in range(50)]
    IC = K.prim("cone", "icc", K.pbr("s_ice", (.42, .60, .48), .12, coat=1.), g.H, loc=(.20, .02, .22), rot=(PI + .3, .5, 0), radius1=.035, radius2=.003, depth=.34, vertices=10)
    del IC
    keylight(1.25, (0, 2.8, 1.2))

    def anim(t, lt, u):
        for i, m in enumerate(MT):
            m.put(t, (.9, 1., .8)[i], look=(.7 * math.sin(1.1 * t + i), .1), wide=.7, brow=(.2, -.3, .7)[i], blink=lt - .7 - .6 * i)
        x = .95 * math.sin(1.5 * t - .5)
        y = 2.05 + .12 * math.cos(3 * t)
        sw = math.sin(6 * t)
        a, b = (.52, -.30, 1.12 + .10 * sw), (-.50, -.28, 1.20 - .10 * sw)
        yw = .30 * math.cos(1.5 * t - .5)
        g.put(t, (x, y, .05 * abs(sw)), yw, look=(.4, .1), wide=.9, blink=lt - 1., brow=.6, a=a, b=b, tilt=.08 * sw)
        bpy.context.view_layer.update()
        F_.location = g.E.matrix_world @ Vector((b[0] - .02, b[1] - .04, b[2] + .36))
        F_.rotation_euler = (0, 0, -.5 + yw)
        BL.rotation_euler = (0, 25 * t, 0)
        C.location = g.E.matrix_world @ Vector((a[0] - .10, a[1] - .02, a[2] - .05))
        C.rotation_euler = (0, -.55 - .15 * sw, PI + .3 + yw)
        bpy.context.view_layer.update()
        q0 = C.matrix_world @ Vector((-.42, 0, .30))
        for o, p, dx, dy in DR:
            f = (p + 1.7 * lt) % 1
            o.location = q0 + Vector((.30 * f + dx * (1 + f), dy * (1 + f), -.2 * f - 1.0 * f * f))
            if o.location.z < .01:
                o.location.z = .01
        dolly(u, (-1.7, -.95, 1.15), (.9, -.75, 1.75), (0, 3.4, 1.15), (0, 3.4, 1.2), 22, (-.08, .07))
        return {}
    return anim


def s_ears(S, T):
    """Burghi ties the cape round the mountain's neck, turns the chair, holds a hand mirror behind him, and shows with his claws how much: this little; the mountain looks at him with one brow."""
    _shop(1.15, (.15,))
    m = Mount(1.0, 2, 34)
    m.E.location = (.15, 3.15, .10)
    for q in (-1, 1):
        ball(ROCK(1), m.E, (q * .46, .02, .74), (.10, .05, .13))
    b = S0.burghi()
    g = Goat(1.05)
    MR = K.empty("hmr", (0, 0, 0))
    cyl(K.pbr("s_mir", (.62, .64, .52), .03, metal=1.), MR, (0, 0, .30), .17, .02, (PI / 2, 0, 0), n=60)
    ring(O.BRASS(), MR, (0, 0, .30), .175, .016, (PI / 2, 0, 0))
    cyl(O.BRASS(), MR, (0, 0, .06), .016, .16)
    SC = [K.empty("sci", (0, 0, 0)) for _ in range(2)]
    for q, E in zip((-1, 1), SC):
        ring(O.BRASS(), E, (q * .055, 0, -.12), .045, .010, (PI / 2, 0, 0))
        hb(K.pbr("s_stl", (.55, .56, .46), .15, metal=.9), E, (0, 0, .10), (.016, .006, .16), bevel=.004)
    keylight(1.25, (0, 2.8, 1.2))

    def anim(t, lt, u):
        m.E.rotation_euler = (0, 0, .18 * math.sin(1.3 * t))
        m.put(t, 1., look=(-.7 + .5 * math.sin(1.7 * t), -.05), wide=.6, brow=-.5 + .9 * seg(u, .6, .7), blink=lt - 1.1)
        k = ease(seg(u, .50, .66))
        bu(T, t, lt, b, -.98, 2.55, .45, z=.0, look=(.5, .2), wide=.9, brow=.7, tilt=.06 * math.sin(3 * t), arms=(1.9 + .15 * math.sin(8 * t) * k, 1.95 + .1 * math.sin(8 * t) * k), blink=lt - 1.)
        MR.location = (-.60, 2.32, 1.02 + .05 * math.sin(2 * t))
        MR.rotation_euler = (0, .15 * math.sin(2 * t), .8)
        g.put(t, (1.25, 3.0, 0), -.40, look=(-.6, .1), wide=.8, blink=lt - .8, brow=.5, a=(.36, -.30, .85), b=(-.40, -.40, 1.32), nod=.05 * math.sin(3 * t))
        bpy.context.view_layer.update()
        h = g.E.matrix_world @ Vector((-.42, -.44, 1.40))
        s = .32 * abs(math.sin(7 * t)) + .03
        for q, E in zip((-1, 1), SC):
            E.location, E.rotation_euler = h, (0, -.7 + q * s, -.4)
        dolly(u, (1.1, -.75, 1.25), (-.55, -.65, 1.45), (.1, 3.2, .98), (.05, 3.2, 1.0), 25, (.06, -.05))
        return {}
    return anim


def s_grain(S, T):
    """Close: the fan blows, the can rains, grain after grain flies away; the years fall like hair on the floor; before our eyes the peak sinks, grows round, a hill, a hump, a plain; his eyes get lower and lower and look up."""
    _shop(1.1, (0,))
    m = Mount(1.18, 3, 40)
    m.E.location = (0, 3.10, .02)
    F_, BL = _fan(None, 1.25)
    C = _can(None, 1.2)
    r = random.Random(3)
    dr = K.pbr("s_drp", (.55, .75, .60), .05, coat=1.)
    DR = [(ball(dr, None, (0, 0, -9), .012), r.random(), r.uniform(-.14, .14), r.uniform(-.14, .14)) for _ in range(70)]
    CR = [(ball(ROCK(i), None, (0, 0, -9), r.uniform(.010, .030)), r.random(), r.uniform(0, 1), r.uniform(-1, 1), r.uniform(.6, 1.5)) for i in range(130)]
    HP = K.mesh("hea", np.zeros((40 * 12, 3)), OK.grid(40, 12), K.pbr("s_dun", (.62, .39, .145), .95, bump=.5, bscale=20, col2=(.72, .50, .21), cscale=.7), None)
    keylight(1.3, (0, 2.8, 1.2))

    def anim(t, lt, u):
        k = 1 - ease(seg(u, .06, .92))
        m.put(t, k, look=(.3 * math.sin(2 * t), .7 * (1 - k)), wide=lerp(1.2, .6, k), brow=lerp(1., -.2, k), blink=lt - 1.1, hair=1.1 * k ** .6)
        zt = m.E.location.z + 1.18 * m.h
        F_.location = (-1.22, 2.55, max(1.15, zt - .1) + .03 * math.sin(3 * t))
        F_.rotation_euler = (0, 0, PI / 2 + .15 + .2 * math.sin(1.6 * t))
        BL.rotation_euler = (0, 25 * t, 0)
        C.location = (.62, 3.0, max(1.35, zt + .16))
        C.rotation_euler = (0, -.62 - .08 * math.sin(4 * t), 0)
        bpy.context.view_layer.update()
        q0 = C.matrix_world @ Vector((-.42, 0, .30))
        for o, p, dx, dy in DR:
            f = (p + 1.6 * lt) % 1
            o.location = q0 + Vector((-.20 * f + dx * (1 + f), dy * (1 + f), -.15 * f - .9 * f * f))
            if o.location.z < zt - .35:
                o.location.z = -9
        for o, p, h, d, v in CR:
            f = (p + .9 * lt) % 1
            z0 = lerp(.55, zt, h)
            o.location = (.25 * (1 - h) + 1.9 * f * v, 2.85 + .35 * d * (1 + f), z0 + .45 * f - 1.9 * f * f)
            o.location.z = max(.02, o.location.z)
            if u > .94:
                o.location.z = .02
        a, f = np.meshgrid(np.linspace(0, 2 * PI, 40), np.linspace(0, 1, 12))
        g = seg(u, .06, .95)
        A.put(HP, np.stack([1.35 + .95 * g * f * np.cos(a), 2.6 + .6 * g * f * np.sin(a), .004 + .34 * g * (1 - f) ** 1.3], -1).reshape(-1, 3))
        dolly(u, (.85, -.10, 1.55), (-.45, -.30, 1.05), (.0, 3.1, 1.05), (.05, 3.1, .80), 27, (.05, -.05))
        return {}
    return anim


def s_bald(S, T):
    """The barber whips off the cape and holds up the mirror: in the chair lies a flat, shining pancake with two eyes; one single pine is left, and it bends over; Burghi's jaw drops to his wheel."""
    _shop(1.2, (.10,))
    m = Mount(1.05, 3, 0, cape=False)
    m.E.location = (.10, 3.05, .04)
    PN = K.prim("cone", "pin", mat("s_grs", (.13, .20, .060), .9, bump=1., bscale=20), None, radius1=.055, radius2=.003, depth=.22, vertices=12)
    b = S0.burghi()
    g = Goat(1.05)
    CP = K.mesh("cp2", np.zeros((20 * 12, 3)), OK.grid(20, 12), S0.CREAM(), None)
    MR = K.empty("hmr", (0, 0, 0))
    cyl(K.pbr("s_mir", (.62, .64, .52), .03, metal=1.), MR, (0, 0, .30), .22, .02, (PI / 2, 0, 0), n=60)
    ring(O.BRASS(), MR, (0, 0, .30), .225, .018, (PI / 2, 0, 0))
    cyl(O.BRASS(), MR, (0, 0, .02), .018, .16)
    keylight(1.35, (0, 2.8, 1.2))

    def anim(t, lt, u):
        w = .06 * math.exp(-4 * lt) * math.sin(16 * t)
        m.put(t, .05 + w, look=(-.2 + .8 * math.sin(1.4 * t), .5), wide=1.25, brow=1.1, blink=lt - 1.1, jaw=.6 * seg(u, .3, .4))
        PN.location = (.22, 3.02, .04 + 1.05 * m.h + .07)
        PN.rotation_euler = (0, 1.1 * seg(u, .40, .60) + .08 * math.sin(9 * t), 0)
        f = seg(u, 0, .30)
        x, zz = np.meshgrid(np.linspace(0, 1, 20), np.linspace(0, 1, 12))
        A.put(CP, np.stack([.95 + 1.2 * f * x * .7 - .7 * (1 - f) * (1 - x), 2.45 + .12 * np.sin(7 * x + 9 * t) - .3 * x, 1.55 - .75 * zz + .25 * f + .10 * np.sin(6 * x - 11 * t)], -1).reshape(-1, 3))
        g.put(t, (1.10, 2.95, 0), -.30, look=(-.5, 0), wide=.7, blink=lt - .8, brow=.8, a=(.42, -.38, 1.35 + .2 * f), b=(-.44, -.34, 1.02), nod=-.06)
        bpy.context.view_layer.update()
        MR.location = g.E.matrix_world @ Vector((-.46, -.36, 1.05))
        MR.rotation_euler = (0, -.15 + .1 * math.sin(2 * t), .5)
        bu(T, t, lt, b, -.98, 2.60, .50, look=(.5, -.2), wide=1.4, brow=1.2, tilt=-.08, arms=(2.3 + .1 * math.sin(20 * t), 2.3 + .1 * math.sin(20 * t)), blink=lt - 1.)
        dolly(u, (-1.05, -.45, 1.55), (.40, -.55, 1.30), (.05, 3., .95), (.05, 3., .95), 26, (-.05, .05))
        return {}
    return anim


def s_wiped(S, T):
    """High up on a needle of rock lies the great book, open; it rains; the lines run off the pages like black tears, the wind tears off sheet after sheet; far below, in the lowland, lies a book that grows."""
    P.air("riv43", .95)
    S_ = S0
    r = random.Random(9)
    for i in range(12):
        hb(ROCK(r.randrange(8)), None, (.25, 3.2, -4.6 + .43 * i), (.70 + .10 * math.sin(2.3 * i) + .03 * (12 - i), .75 + .08 * math.cos(3 * i), .225), (0, 0, .3 * math.sin(i)), bevel=.05)
    for i in range(16):
        x, y = r.uniform(-34, 34), r.uniform(26, 60)
        strata([(x - 3, y), (x, y - 1), (x + 3, y)], -8, r.uniform(-3, 2.5), 8, 100 + i, .3, 1.2, rough=.4, step=1.)
    K.mesh("lwl", [(x, y, -7.8 + .3 * math.sin(.4 * x + .3 * y)) for y in np.linspace(5, 90, 30) for x in np.linspace(-60, 60, 40)], OK.grid(40, 30), K.pbr("s_dun", (.62, .39, .145), .95, bump=.5, bscale=20, col2=(.72, .50, .21), cscale=.7), None)
    BK = S0.Book((.25, 3.05, .62), .95, (.30, 0, 0))
    bpy.context.view_layer.update()
    IK = []
    for i in range(16):
        q = -1 if i % 2 else 1
        IK.append((K.tube("ink", [(0, 0, 0)] * 5, .011, S0.INK(), BK.E, [.6, .9, 1., 1.1, 1.5]), q * (.12 + .10 * (i // 2)), r.random()))
    RN = U.rain(420, ((-3.2, 3.6), (1.2, 6), (-1, 4)), 3, .5)
    SH = [(K.mesh("sht", np.zeros((8 * 5, 3)), OK.grid(8, 5), S_.CREAM(), None), i / 6) for i in range(6)]
    z = S0.ziad()
    hb(ROCK(2), None, (-1.15, 3.35, -.22), (.62, .55, .22), bevel=.05)
    hb(ROCK(4), None, (-1.10, 3.35, -2.6), (.55, .5, 2.2), bevel=.08)
    keylight(1.15, (0, 3, 1.1))

    def anim(t, lt, u):
        BK.set(1., 0., (1.4 * lt) % 1.)
        RN(t)
        for o, x, p in IK:
            d = ease(seg(u, .10 + .3 * p, .55 + .4 * p))
            y0 = .45 - .5 * p
            A.pts(o, [(x + .01 * math.sin(5 * k + 9 * p), lerp(y0, -.80, d * k / 4), .245 - .12 * max(0, d * k / 4 - .85)) for k in range(5)])
        for o, p in SH:
            f = (p + .55 * lt) % 1
            a, c = np.meshgrid(np.linspace(-.5, .5, 8), np.linspace(-.5, .5, 5))
            th = 5 * f + 6 * p
            wv = .10 * np.sin(6 * a + 9 * t)
            A.put(o, np.stack([.4 + 4.2 * f * f + .75 * a * math.cos(th) + wv * math.sin(th), 3.0 - .4 * f + .55 * c, .95 + 1.5 * f + .75 * a * math.sin(th) + wv * math.cos(th)], -1).reshape(-1, 3))
        z.location = (-1.10, 3.25, 0)
        zi(T, t, z, (.40, -.30, 1.18, .3, .2), (-.20, -.34, 1.52, .2, .7), 1, yaw=.45, brows=.7, tilt=-.05, blink=lt - .8)
        dolly(u, (-1.0, -.55, 2.35), (.55, -.60, 1.75), (-.1, 3.4, .75), (-.1, 3.4, .70), 23, (-.07, .06))
        return {}
    return anim


def s_pencil(S, T):
    """Burghi has sharpened a pencil as long as a mast and tries to write on the wet stone; the letters drip off as fast as he writes; the pencil's lead breaks, and he looks at the stump."""
    P.air("riv43", 1.05)
    strata([(-9, 5.6), (-3, 5.0), (0, 4.9), (3, 5.0), (9, 5.6)], -.2, 6, 15, 45, .10, .3, rough=.10)
    S0.flags((16, 9), 2.2)
    SB = K.empty("tab", (-.55, 4.35, 1.15))
    hb(ROCK(3), SB, (0, 0, 0), (.95, .10, .82), bevel=.05)
    SQ = []
    for i in range(5):
        o = K.tube("scr", [(-.75 + .055 * k, -.115, .52 - .26 * i + .05 * math.sin(1.9 * k + i) + .02 * math.sin(4.1 * k)) for k in range(28)], .012, S0.INK(), SB)
        dr = [(K.tube("dri", [(0, 0, 0)] * 4, .009, S0.INK(), SB, [.6, .9, 1.1, 1.6]), -.7 + .24 * k + .03 * i, .50 - .26 * i, k / 7) for k in range(7)]
        SQ.append((o, dr))
    PC = K.empty("pnc", (0, 0, 0))
    cyl(K.pbr("s_yel", (.62, .36, .045), .35, coat=1.), PC, (1.15, 0, 0), .050, 1.9, (0, PI / 2, 0), n=6)
    K.prim("cone", "pnc", S0.WAL(2), PC, loc=(.13, 0, 0), rot=(0, -PI / 2, 0), radius1=.050, radius2=.012, depth=.16, vertices=30)
    TIP = K.prim("cone", "pnc", S0.INK(), PC, loc=(.03, 0, 0), rot=(0, -PI / 2, 0), radius1=.014, radius2=.001, depth=.06, vertices=20)
    cyl(S0.TOM(), PC, (2.18, 0, 0), .052, .14, (0, PI / 2, 0))
    cyl(O.BRASS(), PC, (2.09, 0, 0), .054, .07, (0, PI / 2, 0))
    RN = U.rain(260, ((-3, 3), (1.5, 4.5), (0, 4)), 5, .3)
    b = S0.burghi()
    keylight(1.3, (0, 3, 1.1))

    def anim(t, lt, u):
        RN(t)
        w = seg(u, .05, .60)
        row = min(4, int(5 * w))
        fr = 5 * w - row if w < 1 else 1
        for i, (o, dr) in enumerate(SQ):
            o.data.bevel_factor_end = 1. if i < row else fr if i == row else 0.
            for q, x, zz, p in dr:
                d = ease(seg(u, .05 + .11 * i + .08 * p, .40 + .11 * i + .15 * p))
                A.pts(q, [(x, -.112, zz - .55 * d * k / 3) for k in range(4)] if d > 0 else [(0, 0, -9)] * 4)
        br = seg(u, .62, .66)
        tip = Vector((-.55 - .75 + 1.5 * fr, 4.22, 1.15 + .52 - .26 * row))
        tip = tip.lerp(Vector((.0, 3.1, 1.30)), ease(seg(u, .64, .80)))
        PC.location = tip
        PC.rotation_euler = (0, lerp(.12, -.25, br) + .03 * math.sin(20 * lt) * (1 - br), lerp(-.95, -.35, ease(seg(u, .64, .8))))
        TIP.scale = (1, 1, 1) if br == 0 else (.0001,) * 3
        bu(T, t, lt, b, .72 + .03 * math.sin(20 * lt) * (1 - br), 2.95, lerp(-.9, -.15, ease(seg(u, .66, .8))), look=(-.5, .2 * (1 - br)), wide=lerp(.7, 1.3, br), brow=lerp(-.5, 1.1, br), tilt=.05, arms=(2.0, 1.6), blink=lt - 1.)
        dolly(u, (1.35, -.75, 1.35), (-.10, -.95, 1.45), (-.05, 3.8, 1.10), (.05, 3.6, 1.10), 26, (.05, -.05))
        return {}
    return anim


def s_sink(S, T):
    """A tank of glass, as in a shop window: in it a land like a tray sinks slowly; the sea closes over it, it snows sand and mud, and line after line, golden, green, red, new pages come to lie; Ziad drips the last grain in."""
    S0.library(.95)
    hb(S0.WAL(0), None, (.25, 2.9, .30), (1.55, .70, .30), bevel=.03)
    X0, Y0, Z0, W, D, H_ = .25, 2.9, .62, 1.30, .50, 1.35
    for x in (-1, 1):
        for y in (-1, 1):
            hb(O.BRASS(), None, (X0 + x * W, Y0 + y * D, Z0 + H_ / 2), (.018, .018, H_ / 2), bevel=.004)
    for y in (-1, 1):
        for zz in (0, H_):
            hb(O.BRASS(), None, (X0, Y0 + y * D, Z0 + zz), (W, .018, .018), bevel=.004)
    for x in (-1, 1):
        for zz in (0, H_):
            hb(O.BRASS(), None, (X0 + x * W, Y0, Z0 + zz), (.018, D, .018), bevel=.004)
    wm = K.pbr("s_wtk", (.05, .26, .24), .03, coat=1., alpha=.30)
    WT = hb(wm, None, (X0, Y0, Z0), (W - .02, D - .02, .1), bevel=0)
    WT.visible_shadow = False
    LD = K.empty("lnd", (X0, Y0, Z0))
    hb(SCHIST(0), LD, (0, 0, .05), (W - .05, D - .05, .05), bevel=.01)
    hb(SCHIST(2), LD, (0, 0, .13), (W - .05, D - .05, .03), bevel=.01)
    gr = mat("s_grs", (.13, .20, .060), .9, bump=1., bscale=20)
    r = random.Random(3)
    TR = [K.prim("cone", "pin", gr, LD, loc=(r.uniform(-1.1, 1.1), r.uniform(-.4, .4), .22), radius1=.035, radius2=.002, depth=.12, vertices=10) for _ in range(26)]
    LY = [hb(ROCK((3, 6, 0, 1, 5, 2, 4)[i]), None, (0, 0, -9), (W - .05, D - .05, .04), bevel=.008) for i in range(7)]
    SN = [(ball(ROCK((3, 6, 0, 1)[i % 4]), None, (0, 0, -9), r.uniform(.006, .015)), r.random(), r.uniform(-1.2, 1.2), r.uniform(-.42, .42)) for i in range(170)]
    z = S0.ziad()
    keylight(1.3, (0, 2.6, 1.2))

    def anim(t, lt, u):
        d = ease(seg(u, .05, .40))
        zl = Z0 + lerp(.80, .02, d)
        LD.location.z = zl
        for o in TR:
            o.scale = (max(.001, 1 - seg(u, .22, .36)),) * 3
        ws = Z0 + 1.02 + .008 * math.sin(3 * t)
        WT.location.z, WT.scale.z = (Z0 + ws) / 2, (ws - Z0) / 2
        zz = zl + .16
        for i, o in enumerate(LY):
            k = seg(u, .36 + .075 * i, .44 + .075 * i)
            h = (.10, .06, .09, .07, .10, .06, .08)[i] * k
            o.scale.z = max(.0001, h / 2)
            o.location = (X0, Y0, zz + h / 2) if k > 0 else (0, 0, -9)
            zz += h
        for o, p, x, y in SN:
            f = (p + .55 * lt) % 1
            o.location = (X0 + x + .04 * math.sin(6 * f + 9 * p), Y0 + y, lerp(ws - .02, zz, f)) if u > .30 else (0, 0, -9)
        z.location = (-1.55, 2.75, 0)
        zi(T, t, z, (.52, -.12, 1.50 + .06 * math.sin(3 * t), .5, .5), (-.22, -.30, 1.05, -.1, .1), 1, yaw=.60, pitch=.08, brows=.6, blink=lt - .8)
        dolly(u, (1.35, -.45, 1.75), (-.35, -.65, 1.45), (-.1, 2.9, 1.10), (-.1, 2.9, 1.08), 25, (.06, -.05))
        return {}
    return anim


def s_lever(S, T):
    """A machine room in Burghi's head: a whole country on a platform, next to it a lever as big as he is, with two arrows; he hangs on it: up shoots the country, and it rains; down it goes, and a wave closes over it; and there sits nobody at the controls."""
    S0.library(.85, shelves=False)
    PF = K.empty("plt", (.75, 3.5, 0))
    for i in range(5):
        hb(ROCK((3, 1, 0, 5, 2)[i]), PF, (0, 0, .06 + .10 * i), (.95, .65, .05), bevel=.02)
    gr = mat("s_grs", (.13, .20, .060), .9, bump=1., bscale=20)
    r = random.Random(5)
    for i in range(24):
        K.prim("cone", "pin", gr, PF, loc=(r.uniform(-.85, .85), r.uniform(-.55, .55), .60), radius1=.045, radius2=.002, depth=.16, vertices=10)
    ball(gr, PF, (.3, .1, .50), (.42, .32, .20))
    SC = [ring(O.BRASS(), None, (.75, 3.5, 0), .16 + .03 * (i % 2), .030) for i in range(14)]
    WV = K.mesh("wvs", np.zeros((60 * 26, 3)), OK.grid(60, 26), S0.WATER(), None)
    LB = K.empty("lvb", (-.42, 2.85, 0))
    hb(IRON(), LB, (0, 0, .10), (.24, .20, .10), bevel=.02)
    for q in (-1, 1):
        K.prim("cone", "arw", GOLD(), LB, loc=(q * 0, -.21, .13 + .055 * q), rot=(0 if q > 0 else PI, 0, 0), radius1=.055, radius2=.001, depth=.07, vertices=3)
    LV = K.empty("lvr", (-.42, 2.85, .18))
    cyl(O.BRASS(), LV, (0, 0, .62), .028, 1.24)
    ball(S0.TOM(), LV, (0, 0, 1.28), .085)
    dr = K.pbr("s_drp", (.55, .75, .60), .05, coat=1.)
    DR = [(ball(dr, None, (0, 0, -9), (.007, .007, .035)), r.random(), r.uniform(-1, 1), r.uniform(-.6, .6)) for _ in range(90)]
    CL = K.empty("cld", (.75, 3.5, 2.75))
    for i in range(12):
        ball(frost.PUFF(.6), CL, (r.uniform(-.8, .8), r.uniform(-.4, .4), r.uniform(-.06, .12)), (r.uniform(.25, .4), .25, .18))
    b = S0.burghi()
    keylight(1.25, (0, 2.8, 1.2))

    def anim(t, lt, u):
        s = math.sin(PI * (u * 2.4 - .5))                                                    # -1 low ... +1 high
        zz = .42 + .62 * (s * .5 + .5) * 1.4
        PF.location.z = zz - .10
        for i, o in enumerate(SC):
            o.location.z = (i + .5) / 14 * max(.05, zz - .12)
        a, c = np.meshgrid(np.linspace(-1.75, 1.75, 60), np.linspace(-1.15, 1.15, 26))
        wl = .62 + .06 * np.sin(4 * a - 5 * t) + .04 * np.sin(5 * c + 4 * t)
        edge = np.clip(6 * (1.75 - np.abs(a)), 0, 1) * np.clip(6 * (1.15 - np.abs(c)), 0, 1)
        A.put(WV, np.stack([.75 + a, 3.5 + c, wl * edge + .01], -1).reshape(-1, 3))
        for o, p, x, y in DR:
            f = (p + 1.4 * lt) % 1
            o.location = (.75 + x, 3.5 + y, lerp(2.65, zz + .45, f)) if s > -.1 else (0, 0, -9)
        CL.scale = (max(.01, seg(s, -.3, .4)),) * 3
        an = -.75 * s
        LV.rotation_euler = (0, an, 0)
        h = Vector((-.42 + 1.05 * math.sin(an), 2.85, .18 + 1.05 * math.cos(an)))
        bu(T, t, lt, b, h.x - .48, 2.62, .35, z=.10 * max(0, 1 - abs(s) * 2), look=(.6, .3 * s), wide=1.1, brow=.9, tilt=.25 * s, arms=(1.3, 1.75), blink=lt - 1.)
        dolly(u, (-1.4, -.85, 1.45), (.45, -1.05, 1.65), (.05, 3.2, 1.15), (.10, 3.2, 1.15), 24, (-.06, .06))
        return {}
    return anim


def s_portrait(S, T):
    """On the wall of the shop hangs one portrait among the mountains: a gentleman with a wig; Ziad taps on the frame; the painted sea in it swells, a real wave jumps out and washes the hair off the floor, and them with it."""
    _shop(1.0, (), 5.3)
    FR = K.empty("frm", (.45, 4.72, 1.50))
    for a in ((0, .72, .80, .07), (0, -.72, .80, .07), (.75, 0, .07, .72), (-.75, 0, .07, .72)):
        hb(GOLD(), FR, (a[0], 0, a[1]), (a[2], .06, a[3]), bevel=.025)
    hb(K.pbr("s_cv", (.24, .27, .15), .6, bump=.5, bscale=20, col2=(.42, .33, .14), cscale=2.), FR, (0, .05, 0), (.72, .01, .68), bevel=0)
    F = Z.folk("clerk1", (0, 0, -9), 0, 1.)
    F.R.parent = FR
    F.R.location, F.R.scale = (0, -.02, -.66), (.76, .25, .76)
    wg = mat("s_wig", (.70, .64, .50), .9, bump=1., bscale=24)
    for q in (-1, 1):
        for j in range(4):
            ball(wg, F.H, (q * (.245 + .012 * j), .02, .22 - .085 * j), (.070, .10, .052))
    for i in range(14):
        a = PI * i / 13
        ball(wg, F.H, (.22 * math.cos(a), .02, .27 + .12 * math.sin(a)), (.075, .16, .070))
    hb(ROCK(0), FR, (0, -.03, -.56), (.70, .035, .13), bevel=.02)
    WV = K.mesh("wvs", np.zeros((50 * 40, 3)), OK.grid(50, 40), S0.WATER(), None)
    r = random.Random(4)
    fo = mat("s_foa", (.72, .74, .56), .9, bump=1., bscale=16)
    FO = [(ball(fo, None, (0, 0, -9), r.uniform(.02, .055)), r.random(), r.uniform(-1, 1)) for _ in range(70)]
    b, z = S0.burghi(), S0.ziad()
    keylight(1.2, (0, 2.8, 1.2))

    def anim(t, lt, u):
        F.pose(t, look=(.4 * math.sin(1.4 * t), 0), wide=.8, brow=.4 * math.sin(2 * t), yaw=.12 * math.sin(1.1 * t), nod=0, tilt=0, lean=0, talk=0, blink=lt - 1.3, a=None, b=None, bob=0)
        k = ease(seg(u, .55, .95))
        s, c = np.meshgrid(np.linspace(0, 1, 50), np.linspace(-1, 1, 40))                    # s: along the fall, c: across
        L_ = s * k
        w = .66 + 2.4 * L_ ** 1.3
        y = 4.66 - 3.2 * L_
        zz = np.where(L_ < .28, 1.05 + .30 * np.sin(PI * np.clip(L_ / .28, 0, 1) * .5) - .9 * (L_ / .28) ** 2 * .9, .42) * (1 - s ** 12)
        zz = np.where(L_ >= .28, .45 * (1 - .7 * L_) * (1 - s ** 8), zz) + .05 * np.sin(6 * c + 9 * t) * np.minimum(1, 4 * L_)
        A.put(WV, np.stack([.45 + w * c, y + .06 * np.sin(4 * c + 5 * t), np.maximum(.005, zz)], -1).reshape(-1, 3) if k > .01 else np.full((2000, 3), (0., 0., -9.)))
        for o, p, x in FO:
            q = min(1, k * (.75 + .3 * p))
            o.location = (.45 + (.66 + 2.4 * q ** 1.3) * x, 4.66 - 3.2 * q - .05, (.50 * (1 - .6 * q) if q > .28 else 1.2 - .5 * q) + .06 * math.sin(9 * t + 9 * p)) if k > .05 else (0, 0, -9)
        up = .22 * seg(k, .45, .8)
        z.location = (-1.05, 3.05, up)
        tp = abs(math.sin(8 * lt)) * (u < .5)
        zi(T, t, z, (.55, -.06 + .06 * tp, 1.45, .5, .4), (-.24, -.26, 1.0, -.1, .1), 1, yaw=.55, brows=.6 + .4 * k, tilt=.10 * k * math.sin(5 * t), blink=lt - .8)
        bu(T, t, lt, b, 1.55, 2.75, lerp(2.4, -.4, seg(u, .55, .7)), z=1.3 * up, look=(-.5, .2), wide=lerp(.8, 1.35, k), brow=.9, tilt=.14 * k * math.sin(5 * t), arms=(1.3 + .9 * k, 1.3 + .9 * k), blink=lt - 1.)
        dolly(u, (-.55, .15, 1.45), (.45, -1.05, 1.40), (.25, 4., 1.30), (.15, 3.8, 1.10), 24, (-.04, .06))
        return {}
    return anim
