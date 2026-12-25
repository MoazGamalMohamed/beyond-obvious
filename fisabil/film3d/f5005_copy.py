"""FILM 50, scene 5: a copy of a copy.

Lines: 0 Z every map is drawn from a map before it! | 1 B and if there is a mistake in the first one? | 2 Z the mistake grows... and travels! | 3 B I will try! this is a drop of coffee... I will copy it! | 4 Z in the tenth copy it got a name and a palm! | 5 B and in the twentieth copy it got a hotel! | 6 Z then they moved the paper into the computers, and the mistake went in as well! | 7 B it went in without a ticket?! | 8 Z and the whole world took it for free!"""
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
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    import atlas as M0
    import milky as Y0
    import roost as N0
    from atlas import CHRT, PAP, PUM, SND, WAT, Chair, Chart, Crab, Hull, Land, Raft, Sea, Whale, deed, isle, mapsky, owner, palm, pum, rose, seller, swell, ziad
    from milky import room, BRAS, IVOR, OLIV, STEEL
    from roost import COPP, BARK, STONE9
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi


def hnd(q, a, y=-.16):
    """Where a person's hand is when the arm is lifted by a (0 hangs down, PI / 2 straight out, PI up); q = +1 screen right, -1 left."""
    return (q * (.26 + .32 * math.sin(a)), y, .80 - .38 * math.cos(a))
SOURCES = [(6, 6, "phys.org"), (8, 8, "phys.org")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_drawers)), dict(t0=w(1) - .3, f=live(s_domino)), dict(t0=w(2) - .3, f=live(s_rolls)), dict(t0=w(3) - .3, f=live(s_drop)),
            dict(t0=w(4) - .3, f=live(s_tenth)), dict(t0=w(5) - .3, f=live(s_hotel)), dict(t0=w(6) - .3, f=live(s_feed)), dict(t0=w(7) - .3, f=live(s_ticket)),
            dict(t0=w(8) - .3, f=live(s_rain))]


def BRN():
    """Coffee."""
    return K.pbr("a_cof", (.085, .032, .010), .18, coat=.8)


class Blot:
    """The mistake as a person: a drop of coffee with eyes, two legs, a small suitcase. put(t, loc, rot, s, walk, look, sq)."""

    def __init__(self, case=True):
        self.E = E = K.empty("blt", (0, 0, 0))
        self.B = B = K.empty("blt", (0, 0, .30), E)
        ball(BRN(), B, (0, 0, 0), (.24, .20, .21))
        for i in range(5):
            a = 2 * PI * i / 5 + .5
            ball(BRN(), B, (.20 * math.cos(a), .15 * math.sin(a), -.06 + .10 * math.sin(3 * a)), (.09, .08, .08))
        K.tube("blt", [(0, 0, .18), (.02, 0, .27), (-.02, 0, .34)], .035, BRN(), B, [1, .7, .2])
        self.y = Eyes(B, (0, -.195, .05), .95, .085)
        self.m = ball(K.pbr("a_mou", (.16, .035, .018), .6), B, (0, -.20, -.08), (.05, .02, .02))
        self.g = []
        for q in (-1, 1):
            G_ = K.empty("blt", (q * .09, 0, .16), E)
            K.tube("blt", [(0, 0, 0), (0, 0, -.13)], .020, BRN(), G_)
            ball(S0.TOM(), G_, (0, -.03, -.135), (.045, .075, .028))
            self.g.append((G_, q))
        self.c = None
        if case:
            C = self.c = K.empty("blt", (.33, -.02, .16), E)
            hb(MUST(), C, (0, 0, 0), (.10, .04, .075), bevel=.012)
            K.tube("blt", [(-.03, 0, .075), (-.02, 0, .11), (.02, 0, .11), (.03, 0, .075)], .008, INK(), C)

    def put(self, t, loc=(0, 0, 0), rot=0., s=1., walk=1., look=(0, 0), wide=.9, sq=0., mouth=.3):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (0, 0, rot), (s,) * 3
        w = math.sin(9 * t)
        self.B.location.z = .30 + .03 * abs(w) * walk
        self.B.scale = (1 + .22 * sq, 1 + .22 * sq, 1 - .25 * sq)
        self.B.rotation_euler = (0, .08 * w * walk, 0)
        for G_, q in self.g:
            G_.rotation_euler = (.6 * q * w * walk, 0, 0)
        if self.c:
            self.c.rotation_euler = (.2 * w * walk, .15 * w * walk, 0)
        self.y.put(look, wide, t, .7)
        self.m.scale = (.055, .02, .012 + .04 * mouth)


def s_drawers(S, T):
    """A chain without end: a row of charts at easels, each chart has two paper arms and draws the next one, while it looks over the shoulder of the one before; the camera runs along the row; at the very end Ziad stands and holds the first, old, brown one."""
    P.air("room50", 1.35)
    hb(O.WOOD(0), None, (4, 7, -.06), (14, 5, .05), bevel=0)
    hb(K.pbr("a_hw", (.16, .085, .035), .85, bump=.3, bscale=5), None, (4, 9.4, 2.6), (15, .1, 2.8), bevel=0)
    for i in range(13):
        hb(O.WOOD(1), None, (-7 + 1.9 * i, 9.28, 2.6), (.05, .04, 2.7), bevel=0)
    CS = []
    for i in range(7):
        x = -.95 + 1.62 * i
        c = Chart(1.18, .98, 0, i + 30)
        e = Eyes(c.B, (0, -.05, .22), .95, .12)
        am = [K.tube("arm", [(0, 0, k * .1) for k in range(6)], .024, PAP(), None) for _ in range(2)]
        ah = [ball(PAP(), None, (0, 0, 0), (.045, .035, .045)) for _ in range(2)]
        pn = K.tube("pen", [(0, 0, 0), (.05, -.04, .20)], .014, S0.TOM(), None)
        for q in (-1, 1):
            K.tube("esl", [(x + q * .42, 6.2, 0), (x + q * .10, 6.35, 1.85)], .024, O.WOOD(1), None)
        K.tube("esl", [(x, 6.9, 0), (x, 6.4, 1.8)], .024, O.WOOD(1), None)
        CS.append((c, e, am, ah, pn, x, i))
    z = ziad((-2.35, 5.4, 0))
    C0 = Chart(.8, .62, 0, 2)
    keylight(1.25, (0, 2.6, 1.8))

    def anim(t, lt, u):
        for c, e, am, ah, pn, x, i in CS:
            c.put((x, 6.05, 1.32), (0, .04 * math.sin(4 * t + i), .16 * math.sin(2 * t + i)), 1.)
            k = math.sin(1.6 * t + i)
            e.put((-.8 if k > .2 else .85, .1), .9, lt - .5 * i, .5)
            for j in range(2):
                p0 = Vector((x + (.55, -.55)[j], 5.95, 1.25))
                p1 = Vector((x + 1.10 + .12 * math.sin(7 * t + i), 5.78, 1.28 + .10 * math.cos(6 * t + i))) if j == 0 else Vector((x - .72, 5.7, .95 + .06 * math.sin(4 * t + i)))
                A.pts(am[j], [tuple(p0.lerp(p1, q / 5) + Vector((0, -.06, -.12)) * math.sin(PI * q / 5)) for q in range(6)])
                ah[j].location = p1
                if j == 0:
                    pn.location = p1
        zi(T, t, z, (.40, -.34, 1.18, .1, .2), (-.02, -.36, 1.18, .1, .2), 1, yaw=.45, pitch=.04, lean=.03, brows=.8, blink=lt - 1.)
        C0.put((-2.16, 4.92, 1.34), (0, 0, .12), 1.)
        cam((lerp(5.6, -1.1, ease(u)), lerp(1.6, .9, u), lerp(1.75, 1.35, u)), (lerp(4.2, -1.45, ease(u)), 5.9, lerp(1.10, 1.24, u)), lerp(23, 24, u), roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_domino(S, T):
    """Burghi has set up a row of charts like dominoes on a table landscape; the first one has a tiny brown spot; he only breathes at it: it tips, all the others fall in a big curve, each lands with a larger spot on it."""
    P.air("map50", 1.2)
    SK = mapsky(24., 31)
    hb(O.WOOD(1), None, (0, 7.5, -.06), (7, 5.2, .05), bevel=.02)
    CS = []
    n = 17
    for i in range(n):
        a = -1.9 + 3.3 * i / (n - 1)
        x, y = 2.35 * math.sin(a) + .10, 7.3 - 2.05 * math.cos(a) * (1 if a < 1.7 else 1)
        G_ = K.empty("dmc", (x, y, 0))
        F = K.empty("dmf", (0, 0, 0), G_)
        hb(PAP(), F, (0, 0, .36), (.27, .025, .36), bevel=.01)
        hb(CHRT(), F, (0, .012, .36), (.23, .020, .32), bevel=0)
        hb(CHRT(), F, (0, -.012, .36), (.23, .020, .32), bevel=0)
        s = .02 + .165 * i / (n - 1)
        for q in (-1, 1):
            cyl(BRN(), F, (.02, q * .036, .38), s, .008, (PI / 2, 0, 0), n=30)
            ring(S0.TOM(), F, (.02, q * .040, .38), s * 1.12, .006, (PI / 2, 0, 0))
        G_.rotation_euler = (0, 0, a + PI / 2)
        F.rotation_euler = (0, 0, PI / 2)
        G_.rotation_euler = (0, 0, a)
        F.rotation_euler = (0, 0, PI / 2)
        E = K.empty("dmr", (0, 0, 0), G_)
        F.parent = E
        CS.append((E, i))
    b = owner()
    CH = Chair()
    PU = [(ball(IVOR(), None, (0, 0, -9), .03), i / 6) for i in range(6)]
    keylight(1.2, (0, 2.6, 2.))

    def anim(t, lt, u):
        SK(t)
        for E, i in CS:
            q = seg(u, .30 + .032 * i, .30 + .032 * i + .09)
            E.rotation_euler = (0, lerp(0, 1.20 if i < n - 1 else PI / 2, q * q), 0)
        bl = seg(u, .20, .34)
        bu(T, t, lt, b, -2.75 + .2 * bl, 5.55 + .3, -.95 + .5 * seg(u, .5, .6), z=.10, look=(.8, -.6 + .4 * u), wide=1.2, brow=.9 * (1 - bl) + 1.2 * seg(u, .5, .6), tilt=.18 * bl * (u < .4), arms=(1.2 + 1.4 * seg(u, .55, .65), 1.2 + 1.4 * seg(u, .55, .65)), blink=lt - 1.)
        CH.put((-3.1, 6.2, .88), PI / 2, .95, .85, (0, -PI / 2 - .1))
        for o, p in PU:
            e = (2.2 * t + p) % 1
            o.location = (lerp(-2.35, -2.1, e), 6.6 + .9 * e * 0 + .4 * e, 1.15 - .4 * e) if 0 < bl < 1 else (0, 0, -9)
            o.scale = (.02 + .05 * e,) * 3
        dolly(ease(u), (-1.4, .8, 1.75), (1.35, 1.35, 2.45), (-.75, 6.4, .75), (.65, 6.4, .40), lerp(22, 23, u), (.05, -.05))
        return {}
    return anim


def s_rolls(S, T):
    """The mistake sets out: a tiny coffee blot with eyes and a suitcase strides over rolling hills made of maps, and with every hill it is larger, waves to the fields; on the last hill it covers the sun."""
    P.air("eve50", 1.35)
    SK = mapsky(24., 37, warm=True)
    n = 110
    xs = np.linspace(-9, 16, n)
    ys = np.linspace(3.4, 17, 34)
    X, Y = np.meshgrid(xs, ys)

    def hh(x, y):
        return .42 * np.sin(1.15 * x + .5) * np.exp(-((y - 7.2) / 5) ** 2) + .16 * np.sin(.7 * y + .8 * x) + .05 * np.abs(((x + .3 * y) / .9) % 2 - 1)
    K.mesh("hil", np.stack([X, Y, hh(X, Y)], -1).reshape(-1, 3), OK.grid(n, 34), K.pbr("a_mpl", (.62, .50, .28), .9, col2=(.34, .36, .18), cscale=.35, bump=.3, bscale=22), None, smooth=False)
    for k in range(9):
        y = 4.4 + 1.2 * k
        q = np.linspace(-9, 16, 130)
        yy = y + .3 * np.sin(.8 * q + k)
        K.tube("hil", [tuple(v) for v in np.stack([q, yy, hh(q, yy) + .016], -1)], .012, (PETR(), S0.TOM(), OLIV())[k % 3], None)
    r = random.Random(3)
    for i in range(9):
        x, y = -6 + 2.1 * i, r.uniform(8.2, 11)
        T0.house((x, y, float(hh(x, y)) - .05), .55, i % 3, .1, 1.)
    B_ = Blot()
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        SK(t)
        x = lerp(-3.2, 7.6, u)
        s = lerp(.38, 2.9, u ** 1.5)
        B_.put(t, (x, 6.4, float(hh(x, 6.4)) - .02), .35 + .5 * math.sin(2 * t), s, 1., (.5 + .4 * math.sin(2 * t), .2), 1.0, .25 * abs(math.sin(9 * t)), .5)
        d = .25 + .75 * u
        cam((x - .7 + 1.2 * u, 4.6 - 3.9 * d, .95 + .75 * u), (x + .15, 6.6, .45 + 1.05 * u * u), lerp(23, 21, u), roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_drop(S, T):
    """Burghi's experiment: from a brass coffee pot held high one single drop falls, slowly, with its own reflection of him; splash on the white sheet; he looks at it like a scientist and pulls the lever of a copying machine with a crank."""
    P.air("room50", 1.3)
    room(4, 7.8, 23)
    hb(O.WOOD(1), None, (0, 5.2, .70), (2.3, .75, .05), bevel=.02)
    hb(IVOR(), None, (-.42, 4.95, .757), (.50, .36, .006), (0, 0, .06), bevel=0)
    PO = K.empty("pot", (0, 0, 0))
    V.lathe("pot", [(0, 0), (.17, 0), (.20, .05), (.15, .30), (.11, .38), (.13, .41), (0, .45)], BRAS(), PO, n=60)
    K.tube("pot", [(-.15, 0, .16), (-.27, 0, .24), (-.33, 0, .36)], .032, BRAS(), PO, [1.3, 1, .7])
    K.tube("pot", [(.13, 0, .33), (.28, 0, .30), (.27, 0, .12), (.18, 0, .08)], .022, O.WOOD(1), PO)
    DR = ball(BRN(), None, (0, 0, -9), .05)
    SP_ = [K.prim("uv_sphere", "spl", BRN(), None, loc=(-.42 + .16 * math.cos(1.1 * i) * (i > 0), 4.95 + .12 * math.sin(1.1 * i) * (i > 0), .765), scale=((.13, .10, .008) if i == 0 else (.035, .03, .006)), segments=30, ring_count=14) for i in range(7)]
    FL = [ball(BRN(), None, (0, 0, -9), .02) for _ in range(9)]
    M_ = K.empty("cpm", (1.25, 5.35, .75))
    hb(PETR(), M_, (0, 0, .26), (.52, .38, .26), bevel=.06)
    hb(BRAS(), M_, (-.10, -.36, .16), (.32, .06, .03), bevel=.01)
    ball(glow("a_red", (1, .30, .10), 1.4), M_, (.36, -.38, .40), .035)
    CR = K.empty("crk", (.54, 0, .30), M_)
    cyl(BRAS(), CR, (.05, 0, 0), .025, .14, (0, PI / 2, 0))
    hb(BRAS(), CR, (.12, 0, .11), (.018, .025, .13), bevel=.005)
    ball(S0.TOM(), CR, (.17, 0, .23), .055)
    b = owner()
    keylight(1.2, (0, 2.6, 1.8))

    def anim(t, lt, u):
        dt = seg(u, .22, .44)
        px, pz = -.09, 1.72
        tl = .75 * ease(seg(u, .05, .20)) - .75 * ease(seg(u, .46, .56))
        PO.location, PO.rotation_euler = (px + .10, 4.95, pz), (0, -tl, 0)
        DR.location = (-.42, 4.95, lerp(1.86, .78, dt * dt)) if 0 < dt < 1 else (0, 0, -9)
        DR.scale = (.045, .045, .062)
        sp = seg(u, .44, .50)
        for i, o in enumerate(SP_):
            o.scale = tuple(max(.0001, q * sp) for q in ((.13, .10, .008) if i == 0 else (.035, .03, .006)))
        e = seg(u, .44, .60)
        for i, o in enumerate(FL):
            a = 2 * PI * i / 9
            o.location = (-.42 + .5 * e * math.cos(a), 4.95 + .35 * e * math.sin(a), .77 + 1.3 * e - 1.35 * e * e) if 0 < e < 1 else (0, 0, -9)
            o.scale = (.018,) * 3
        cr = seg(u, .66, .72)
        CR.rotation_euler = (7 * t * cr, 0, 0)
        M_.location = (1.25, 5.35, .75 + .02 * abs(math.sin(14 * t)) * cr)
        mv = ease(seg(u, .56, .68))
        bu(T, t, lt, b, lerp(.72, 1.15, mv), 5.95 + .15, -.25 + .3 * mv, z=.42, look=(lerp(-.6, .6, mv), lerp(-.3 - .5 * dt, -.5, mv)), wide=1.25, brow=.9, tilt=lerp(-.12 * dt, .06 * math.sin(10 * t), mv), arms=(1.6 + .3 * math.sin(7 * t) * cr, lerp(2.3, 1.3, seg(u, .48, .58))), blink=lt - 2.)
        dolly(u, (-.95, 1.4, 1.35), (.55, 1.2, 1.75), (-.25, 5.0, 1.15), (.35, 5.2, 1.10), lerp(27, 24, u), (.05, -.04))
        return {}
    return anim


def s_tenth(S, T):
    """A conveyor belt of copies runs past a brass arch: under every blow of the stamp the spot on the sheet changes: first a coast line, then a small flag with a name, and on the tenth a paper palm jumps up, with a coconut; Ziad counts them with a finger."""
    P.air("room50", 1.3)
    room(3, 8.2, 25)
    hb(PETR(), None, (0, 5.6, .50), (7, .52, .06), bevel=.02)
    RL_ = [cyl(BRAS(), None, (-6 + .6 * i, 5.6, .42), .10, 1.02, (PI / 2, 0, 0)) for i in range(21)]
    for i in range(6):
        hb(O.WOOD(1), None, (-5 + 2 * i, 5.6, .18), (.06, .4, .2), bevel=.01)
    AR = K.empty("arc", (.0, 5.6, 0))
    for q in (-1, 1):
        cyl(BRAS(), AR, (q * .62, .60, .95), .055, 1.7)
    hb(BRAS(), AR, (0, .60, 1.80), (.72, .10, .12), bevel=.04)
    hb(BRAS(), AR, (0, .25, 1.80), (.16, .42, .12), bevel=.04)
    ST = K.empty("stp", (0, 0, 1.35), AR)
    cyl(STEEL(), ST, (0, 0, .15), .05, .5)
    hb(S0.TOM(), ST, (0, 0, -.12), (.34, .30, .05), bevel=.015)
    SH = []
    for i in range(12):
        E = K.empty("sht", (0, 5.6, .57))
        hb(IVOR(), E, (0, 0, 0), (.42, .36, .006), bevel=0)
        d = ball(BRN(), E, (0, 0, .008), (.09, .07, .006))
        L_ = Land(E, (0, 0, .008), .62, .40, 0, lines=1)
        fl = K.empty("flg", (-.10, .02, .01), E)
        cyl(O.WOOD(1), fl, (0, 0, .15), .010, .30)
        hb(MUST(), fl, (.10, 0, .25), (.10, .005, .05), bevel=.003)
        for k in range(3):
            hb(INK(), fl, (.05 + .045 * k, -.007, .25), (.016, .001, .010), bevel=0)
        p = palm(E, (.12, .03, .01), .01, .16, i + 1)
        SH.append((E, d, L_, fl, p, i))
    z = ziad((0, 0, 0))
    b = owner()
    keylight(1.25, (0, 2.6, 1.8))

    def anim(t, lt, u):
        n = 9.4 * ease(seg(u, .02, .72)) + 0
        k = n % 1
        ST.location.z = 1.35 - .60 * max(0, 1 - abs(k - .0) * 7) - .60 * max(0, 1 - abs(k - 1) * 7)
        for o in RL_:
            o.rotation_euler = (PI / 2, 0, 0)
        for E, d, L_, fl, p, i in SH:
            j = n - i                                               # how many stations this sheet is behind the arch
            E.location = (1.12 * j - .0, 5.6, .57)
            lv = i if j > 0 else max(0, i - 1)
            g = i / 9
            d.scale = (max(.0001, .09 * (lv < 3)), max(.0001, .07 * (lv < 3)), .006)
            L_.put((.35 + .65 * g) if (lv >= 3 and j > 0) else 0)
            fl.scale = (max(.001, float(i >= 6 and j > 0) * (.5 + .1 * i)),) * 3
            hop = ease(seg(j, .15, .55)) if i >= 9 else 0
            p.scale = (max(.001, .72 * hop * (1 + .3 * math.sin(PI * min(1, hop)))),) * 3
        z.location = (-.95, 6.75, 0)
        zi(T, t, z, (.42 + .10 * math.sin(2.5 * t), -.44, 1.22 + .05 * abs(math.sin(5 * t)), .1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.35, pitch=.18, lean=.10, brows=.8, blink=lt - 1.3)
        bu(T, t, lt, b, 1.65, 6.75, -.35, z=.35 + .10 * abs(math.sin(5 * t)) * seg(u, .72, .78), look=(-.4 + .6 * u, -.6), wide=1.3, brow=1.1, tilt=.06 * math.sin(4 * t), arms=(1.5 + 1.2 * seg(u, .74, .82), 1.5 + 1.2 * seg(u, .74, .82)), blink=lt - 2.)
        dolly(u, (-1.05, 1.0, 1.75), (.75, 1.45, 1.65), (.05, 5.7, .98), (.55, 5.7, .95), lerp(23, 26, u), (-.05, .04))
        return {}
    return anim


def s_hotel(S, T):
    """The twentieth copy unfolds like a pop-up book: out of the sheet rises an island with a hotel of cream and tomato, parasols, a pool, a bathing hut; paper gulls on wires; Burghi lies in his folding chair in the middle with a tall glass, and lifts his hat."""
    P.air("sea50", 1.25)
    SK = mapsky(23., 41)
    hb(CHRT(), None, (0, 7.4, -.04), (6, 3.4, .03), bevel=0)
    for q in (-1, 1):
        hb(PAP(), None, (q * 3.1, 7.4, .0), (3.0, 3.3, .02), (0, -q * .06, 0), bevel=0)
    I_ = isle(None, (0, 7.2, .06), 2.2, 3, False)
    HT = K.empty("hot", (-.30, 7.7, .45))
    for j in range(5):
        w = 1.05 - .10 * j
        hb(IVOR(), HT, (0, 0, .22 + .40 * j), (w, .34, .19), bevel=.02)
        hb(S0.TOM(), HT, (0, -.06, .42 + .40 * j), (w + .05, .40, .022), bevel=.01)
        for i in range(6 - j // 2):
            n = 6 - j // 2
            hb(glow("a_win", (1, .72, .34), .9), HT, ((i - (n - 1) / 2) * 1.8 * w / n, -.345, .23 + .40 * j), (.085, .006, .10), bevel=0)
    K.prim("cone", "hrf", MUST(), HT, loc=(0, 0, 2.30), radius1=.42, radius2=.02, depth=.42, vertices=40)
    cyl(BRAS(), HT, (0, 0, 2.62), .012, .35)
    UM = []
    for i, (x, y) in enumerate(((-1.75, 6.35), (2.35, 6.35), (-.75, 5.9))):
        E = K.empty("umb", (x, y, .16))
        cyl(IVOR(), E, (0, 0, .38), .018, .76)
        for k in range(8):
            a0, a1 = 2 * PI * k / 8, 2 * PI * (k + 1) / 8
            K.mesh("umb", np.array([(0, 0, .92), (.42 * math.cos(a0), .42 * math.sin(a0), .72), (.42 * math.cos(a1), .42 * math.sin(a1), .72)]), [(0, 1, 2)], ((S0.TOM(), MUST(), PETR())[i], IVOR())[k % 2], E, smooth=False)
        UM.append(E)
    GU = []
    for i in range(5):
        E = K.empty("gul", (0, 0, 0))
        for q in (-1, 1):
            K.mesh("gul", np.array([(0, 0, 0), (q * .22, .04, .10), (q * .40, .02, .02), (q * .20, -.05, .05)]), [(0, 1, 2, 3)], IVOR(), E, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .01
        cyl(INK(), E, (0, 0, 1.6), .004, 3.2)
        GU.append((E, i))
    b = owner()
    CH = Chair()
    GL_ = K.empty("gls", (0, 0, 0))
    cyl(K.pbr("a_ora", (.90, .42, .06), .15, coat=1.), GL_, (0, 0, .07), .045, .13)
    cyl(K.pbr("a_gl2", (.85, .85, .62), .05, alpha=.10, coat=1.), GL_, (0, 0, .09), .052, .18)
    K.tube("gls", [(0, 0, .05), (.03, 0, .24)], .006, S0.TOM(), GL_)
    keylight(1.25, (0, 2.8, 1.6))

    def anim(t, lt, u):
        SK(t)
        up = ease(seg(u, .02, .16))
        I_.rotation_euler = (-(1 - up) * 1.45, 0, 0)
        I_.scale = (2.2, 2.2, 2.2 * max(.02, up))
        h = ease(seg(u, .14, .32))
        HT.scale = (1, 1, max(.005, h * (1 + .10 * math.sin(PI * h))))
        HT.rotation_euler = (0, .03 * math.sin(4 * t) * (1 - seg(u, .4, .6)), 0)
        for i, E in enumerate(UM):
            q = ease(seg(u, .28 + .05 * i, .38 + .05 * i))
            E.scale = (max(.01, q),) * 3
            E.rotation_euler = (0, .10 * math.sin(2 * t + i), 0)
        for E, i in GU:
            E.location = (-2.2 + 1.1 * i + .2 * math.sin(1.1 * t + i), 6.8 + .3 * (i % 2), 2.75 + .15 * math.sin(2 * t + 2 * i) + .3 * (i % 2))
            E.rotation_euler = (0, .2 * math.sin(2 * t + i), 0)
        CH.put((1.25, 5.45, .20), PI * .06, 1.45, 1 - ease(seg(u, .20, .34)), (0, 0))
        on = ease(seg(u, .26, .38))
        ht = ease(seg(u, .70, .78))
        bu(T, t, lt, b, 1.25, 5.35, -.20, z=lerp(-1.9, .34, on), look=(.1 * math.sin(2 * t), .15), wide=1.0, brow=.7, tilt=-.10 + .05 * math.sin(2 * t), arms=(1.55, 1.5 + .9 * ht), blink=lt - 1.8)
        GL_.location = (.80, 5.20, 1.02 + .02 * math.sin(3 * t)) if on > .9 else (0, 0, -9)
        dolly(u, (.95, -.1, 1.9), (-.55, .45, 1.35), (.10, 6.6, 1.25), (.20, 6.3, 1.18), lerp(21, 24, u), (.05, -.05))
        return {}
    return anim


def s_feed(S, T):
    """A brass scanner as big as a bus eats a long paper map; on the other side the same map leaves as lines of green light and climbs into a tower of drawers full of lamps; the blot sits on the paper and rides along, waving; it comes out as a glowing blot."""
    P.air("nite50", 1.5)
    room(1, 8.6, 29)
    MC = K.empty("mch", (0, 6.0, 0))
    hb(BRAS(), MC, (0, 0, .95), (.75, .85, .92), bevel=.12)
    hb(INK(), MC, (-.75, 0, .92), (.03, .62, .16), bevel=.02)
    hb(INK(), MC, (.75, 0, .92), (.03, .62, .16), bevel=.02)
    for i in range(3):
        cyl(PETR(), MC, (-.35 + .35 * i, -.86, 1.42), .11, .05, (PI / 2, 0, 0))
    LA = [ball(glow("a_ld%d" % i, (1, .55, .16), 1.), MC, (-.45 + .18 * i, -.87, .45), .035) for i in range(6)]
    ga, gf = np.meshgrid(np.linspace(0, 1, 40), np.linspace(-1, 1, 7))
    PA = K.mesh("pap", np.zeros((280, 3)), OK.grid(40, 7), CHRT(), None)
    for q in (-1, 1):
        pass
    ED = [K.tube("ped", [(0, 0, k * .1) for k in range(40)], .022, PAP(), None) for _ in range(2)]
    LI = [K.tube("lil", [(0, 0, k * .1) for k in range(30)], .010, glow("a_grn", (.45, 1, .50), 1.2), None) for _ in range(9)]
    TW = K.empty("tow", (3.05, 6.4, 0))
    hb(PETR(), TW, (0, 0, 1.5), (.62, .5, 1.5), bevel=.04)
    TL_ = [ball(glow("a_tl%d" % (i % 4), (.55, 1, .42), 1.1), TW, (-.42 + .28 * (i % 4), -.51, .35 + .32 * (i // 4)), .045) for i in range(32)]
    B1, B2 = Blot(), Blot()
    for o in B2.B.children:
        if o.type == "MESH" and o.active_material and o.active_material.name.startswith("a_cof"):
            o.data.materials[0] = glow("a_gbl", (.42, .95, .40), .8)
    z = ziad((-1.55, 4.55, 0))
    keylight(1.1, (0, 2.6, 1.8))
    assert LA

    def path(e, t):
        """The paper from the floor roll up into the slot."""
        x = -4.6 + 3.85 * e
        return x, .30 + .62 * e ** 1.4 + .05 * math.sin(9 * e - 5 * t) * (1 - e)

    def anim(t, lt, u):
        e = np.linspace(0, 1, 40)
        px = np.array([path(q, t) for q in e])
        A.put(PA, np.stack([np.tile(px[:, 0], (7, 1)), 6.0 + .58 * gf, np.tile(px[:, 1], (7, 1))], -1).reshape(-1, 3))
        for q, o in zip((-1, 1), ED):
            A.pts(o, [(x, 6.0 + q * .58, z_) for x, z_ in px])
        for j, o in enumerate(LI):
            y = 5.55 + .11 * j
            A.pts(o, [(lerp(.78, 2.5, k / 29), lerp(y, 6.2 + .04 * j, k / 29), .92 + 1.1 * (k / 29) ** 2 + .05 * math.sin(8 * k / 29 - 9 * t + j)) for k in range(30)])
        MC.scale = (1 + .015 * math.sin(16 * t), 1, 1 - .015 * math.sin(16 * t))
        for i, o in enumerate(TL_):
            o.scale = (.045 if math.sin(5 * t + 2.4 * i) > -.2 else .012,) * 3
        k = seg(u, .02, .46)
        x, z_ = path(min(1, .30 + .75 * k), t)
        B1.put(t, (x, 5.7, z_ + .02) if k < .92 else (0, 0, -9), .3, .95, .2, (.6, .1), 1., .3 * seg(k, .8, .92), .6)
        g = seg(u, .54, .95)
        B2.put(t, (lerp(.95, 2.35, g), 5.65, .95 + 1.05 * g * g) if g > 0 else (0, 0, -9), .2, .95 * min(1, 4 * g + .1), .6, (.6, .4), 1.2, .2 * math.sin(10 * t), .7)
        z.location = (-1.65, 4.7, 0)
        zi(T, t, z, (.44, -.28, 1.36 + .04 * math.sin(3 * t), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.55, pitch=.0, lean=.03, brows=.6, blink=lt - 1.2)
        dolly(u, (-1.5, .45, 1.55), (1.05, .6, 1.45), (-.75, 5.8, 1.05), (.85, 5.8, 1.25), lerp(22, 23, u), (.05, -.05))
        return {}
    return anim


def s_ticket(S, T):
    """A turnstile in front of a computer screen as high as a gate; honest little numbers queue with tickets; the blot jumps over the bar with its suitcase; Burghi as a ticket inspector with a brass punch looks at the empty air behind it, then at us."""
    P.air("nite50", 1.6)
    room(3, 8.4, 31)
    GT = K.empty("gat", (.85, 6.9, 0))
    hb(BRAS(), GT, (0, .1, 1.45), (1.25, .16, 1.45), bevel=.10)
    hb(glow("a_scn", (.10, .52, .36), .75), GT, (0, -.07, 1.45), (1.05, .02, 1.25), bevel=.01)
    for i in range(1, 7):
        hb(glow("a_scl", (.34, .80, .50), .8), GT, (0, -.10, .2 + .357 * i), (1.05, .002, .005), bevel=0)
    TS = K.empty("trn", (-.35, 5.4, .62))
    cyl(BRAS(), None, (-.35, 5.75, .40), .14, .80)
    BR_ = []
    for k in range(3):
        G_ = K.empty("tb", (0, 0, 0), TS)
        cyl(STEEL(), G_, (0, -.42, 0), .025, .80, (PI / 2, 0, 0))
        BR_.append((G_, k))
    NB = []
    for i in range(4):
        E = K.empty("nbr", (0, 0, 0))
        U.number(str((3, 8, 5, 2)[i]), .52, (MUST(), S0.TOM(), OLIV(), IVOR())[i], E, (0, 0, .30), ext=.06)
        e = Eyes(E, (0, -.10, .42), .55, .085)
        for q in (-.07, .07):
            K.tube("nbl", [(q, 0, .10), (q, 0, .0)], .016, INK(), E)
        hb(S0.TOM() if i != 1 else MUST(), E, (.24, -.08, .34), (.07, .005, .04), (0, .3, 0), bevel=.004)
        NB.append((E, e, i))
    B1 = Blot()
    b = owner(hat=False)
    H_ = bpy.data.objects["b_head"]
    cyl(PETR(), H_, (0, .02, .40), .24, .14, n=60)
    hb(BRAS(), H_, (0, -.20, .36), (.17, .10, .012), bevel=.01)
    ball(BRAS(), H_, (0, -.225, .42), .035)
    keylight(1.1, (0, 2.6, 1.8))

    def anim(t, lt, u):
        j = seg(u, .12, .46)
        x = lerp(-2.6, 1.0, j)
        jz = 1.45 * max(0, math.sin(PI * seg(j, .28, .82)))
        B1.put(t, (x, 5.1 + 1.4 * seg(j, .75, 1), jz + .02), .5, 1.15 * (1 - .9 * seg(j, .94, 1)) if j < 1 else .001, 1., (.7, .3), 1.1, .3 * (jz > .05), .8)
        TS.rotation_euler = (0, 6 * seg(u, .28, .5), 0)
        for G_, k in BR_:
            G_.rotation_euler = (2.1 * k + 0, 0, 0)
        for E, e, i in NB:
            E.location = (-1.35 - .55 * i, 5.75, .03 * abs(math.sin(5 * t + i)))
            E.rotation_euler = (0, .06 * math.sin(4 * t + i), .3)
            e.put((.8 if u < .3 else .4, .3 if u < .3 else .6 * math.sin(3 * t)), 1.0, lt - .6 * i, .9)
        lk = lerp(-.7, .8, ease(seg(u, .20, .40)))
        bu(T, t, lt, b, 1.95, 4.75, -.25 + .3 * lk * (u < .66), z=.10 * abs(math.sin(6 * t)) * (u > .66), look=(lk * (1 - seg(u, .62, .68)), .1), wide=1.4, brow=1.2, tilt=.10 * math.sin(5 * t) * (u > .66), arms=(1.2 + 1.3 * seg(u, .66, .74), 1.5 + 1.0 * seg(u, .66, .74)), blink=lt - 1.5)
        dolly(u, (-1.05, .35, 1.15), (.75, .55, 1.35), (-.35, 5.6, 1.05), (.45, 5.6, 1.12), lerp(22, 24, u), (-.05, .04))
        return {}
    return anim


def s_rain(S, T):
    """Paper maps rain on a town of paper houses; people of all kinds stretch their arms and catch one each, unfold it, show it to each other: the same tomato island on every one; Ziad under an umbrella collects a pile on top of it."""
    P.air("map50", 1.25)
    SK = mapsky(24., 43)
    ground((.36, .27, .13), (.25, .18, .08), amp=.015, seed=52)
    street(9.2, 9, 8, -5.6, 1.2, 1.1)
    fs = [folk(k, (x, y, 0), rt, s) for k, x, y, rt, s in (("lady", -2.2, 6.2, .4, 1.), ("mason", -1.15, 7.2, .1, 1.), ("clerk2", 1.25, 7.0, -.2, 1.), ("expert1", 2.35, 6.1, -.4, 1.))]
    MP = []
    for i in range(22):
        E = K.empty("mpr", (0, 0, 0))
        hb(PAP(), E, (0, 0, 0), (.25, .18, .004), bevel=0)
        hb(CHRT(), E, (0, 0, .002), (.23, .16, .004), bevel=0)
        L_ = Land(E, (0, 0, .004), .40, .22, 0, lines=0)
        r = random.Random(i + 7)
        MP.append((E, r.uniform(-3.6, 3.6), r.uniform(5.2, 9), r.random(), r.uniform(.6, 1.), i))
        assert L_
    HM = []
    for i in range(4):
        E = K.empty("mph", (0, 0, -9))
        hb(PAP(), E, (0, 0, 0), (.27, .20, .004), bevel=0)
        hb(CHRT(), E, (0, 0, .002), (.25, .18, .004), bevel=0)
        Land(E, (0, 0, .006), .44, .25, 0, lines=0)
        HM.append(E)
    z = ziad((0, 0, 0))
    UB = K.empty("umb", (0, 0, 0))
    cyl(O.WOOD(1), UB, (0, 0, .42), .014, 1.1)
    for k in range(10):
        a0, a1 = 2 * PI * k / 10, 2 * PI * (k + 1) / 10
        K.mesh("umb", np.array([(0, 0, 1.0), (.36 * math.cos(a0), .36 * math.sin(a0), .92), (.36 * math.cos(a1), .36 * math.sin(a1), .92), (.62 * math.cos(a0), .62 * math.sin(a0), .74), (.62 * math.cos(a1), .62 * math.sin(a1), .74)]), [(0, 1, 2), (1, 3, 4, 2)], (S0.TOM(), MUST())[k % 2], UB, smooth=False)
    PI_ = []
    for i in range(9):
        E = K.empty("pil", (0, 0, 1.03 + .018 * i), UB)
        hb(PAP(), E, (.02 * math.sin(4 * i), 0, 0), (.24, .17, .005), (0, 0, .8 * math.sin(5 * i)), bevel=0)
        PI_.append((E, i))
    keylight(1.2, (0, 2.8, 1.6))

    def anim(t, lt, u):
        SK(t)
        for E, x, y, p, v, i in MP:
            e = (.30 * v * t + p) % 1
            E.location = (x + .35 * math.sin(5 * e * PI + i), y, 4.4 - 4.5 * e)
            E.rotation_euler = (.9 + .6 * math.sin(7 * e + i), .5 * math.sin(9 * e + 2 * i), .6 * math.sin(i))
        for i, f in enumerate(fs):
            c = ease(seg(u, .10 + .08 * i, .22 + .08 * i))
            d = ease(seg(u, .30 + .08 * i, .42 + .08 * i))
            hz = lerp(1.62, 1.12, d)
            hy = lerp(-.12, -.38, d)
            f.pose(t, ((.3, -.3, .3, -.3)[i], lerp(.9, -.4, d)), 1.1, .9, 0, lerp(-.10, .10, d), .05 * math.sin(2 * t + i), 0, .25 * d, blink=lt - .8 * i, a=(.26, hy, lerp(.9, hz, max(c, d))), b=(-.26, hy, lerp(.9, hz, max(c, d))))
            q = f.R.matrix_basis @ Vector((0, hy - .06, hz + .06))
            HM[i].location = (q.x, q.y, q.z) if c > .5 else (0, 0, -9)
            HM[i].rotation_euler = (lerp(.3, 1.25, d), 0, f.R.rotation_euler[2] * d)
        z.location = (.05, 5.3, 0)
        zi(T, t, z, (.16, -.34, 1.30 + .01 * math.sin(4 * t), .1, .1), (-.46, -.32, 1.22 + .06 * math.sin(3 * t), -.1, .3), 1, yaw=-.2 + .4 * math.sin(1.1 * t), pitch=-.02, lean=.0, brows=.7, blink=lt - 1.4)
        UB.location = (.21, 4.96, 1.30 + .01 * math.sin(4 * t))
        for E, i in PI_:
            E.location.z = 1.03 + .018 * i if u > .08 + .08 * i else -9
        dolly(u, (-.95, .1, 1.05), (.75, -.35, 1.55), (-.05, 6.2, 1.45), (.05, 6.2, 1.55), lerp(22, 21, u), (-.05, .05))
        return {}
    return anim
