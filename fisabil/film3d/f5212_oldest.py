"""FILM 52, scene 12: the oldest fire in the world.

Lines: 0 B is our fire the oldest one? | 1 Z no! in Australia a mountain has been burning for six thousand years! | 2 B before we learned to write! | 3 Z the coal in its belly... burns very slowly! | 4 B and does the fire stay in its place? | 5 Z it walks one metre a year! | 6 B faster than you in the morning! | 7 Z people thought it was a volcano... and it is an old stove! | 8 B a stove that everybody forgot... like our hole!"""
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
    import lostprop as L0
    import firehole as B0
    from firehole import Blaze, Camel, Engine, Flames, Gas, Germ, Micro, Mountain, Pit, Sparks, Splash, bucket, burghi, phone, rig, station, suit, well, yurt, FM, RED, SANDN, SCORCH, SILV, TILE
    import milky as Y0
    import roost as N0
    from atlas import Chart, Crab, Sea, coast, palm, swell, town
    from lostprop import BELL, BONE, DUNE, PAPR, PURP, SAIL, SKIN, Bones, Report, Sawfish, Spino, carton, counter, dbell, crate, dunes, guide, hammer, nizar, person, purple, rain, shelves, slab, spine, stamp, straw, stromer, table, tashman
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
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Wikipedia"), (5, 5, "Wikipedia"), (7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_cake)), dict(t0=w(1) - .3, f=live(s_mount)), dict(t0=w(2) - .3, f=live(s_tablet)), dict(t0=w(3) - .3, f=live(s_seam)),
            dict(t0=w(4) - .3, f=live(s_rug)), dict(t0=w(5) - .3, f=live(s_metre)), dict(t0=w(6) - .3, f=live(s_morning)), dict(t0=w(7) - .3, f=live(s_stove)),
            dict(t0=w(8) - .3, f=live(s_tea))]


def _sleeper(c=(0, 11.), w=5., h=3.3):
    """The old mountain with thin smoke out of its top; returns (mountain, put(t))."""
    MO = Mountain(c, w, h)
    sm = K.pbr("f_smo", (.26, .205, .125), 1., bump=.7, bscale=3, sss=.15)
    SM = [(ball(sm, None, (0, 0, -30), .1), i / 16, (i * .618) % 1) for i in range(16)]

    def put(t, k=1.):
        for o, p, a in SM:
            e = (.16 * t + p) % 1
            o.location = (MO.top[0] + .25 * math.sin(3 * e + 6 * a) + .9 * e * e, MO.top[1], MO.top[2] + 2.4 * e)
            o.scale = (k * (.10 + .42 * math.sin(PI * min(1, e * .95))),) * 3
    return MO, put


def s_cake(S, T):
    """A birthday cake in the shape of the hole, fifty candles round the rim; the big flame behind it with a gold medal; Burghi counts with a finger, loses the thread, begins again; a candle burns his finger tip."""
    P.air("nite52", 1.9)
    stars(150, 131, (24, 44))
    dunes(-.02, 132, (1.2, 14.5), (-14, 14), .05, SCORCH())
    dunes(-.4, 133, (13, 32), (-18, 18), .30, SANDN())
    hb(O.WOOD(1), None, (.35, 5.9, .55), (1.45, .85, .05), bevel=.03)
    for a in (-1, 1):
        for q in (-1, 1):
            cyl(O.WOOD(1), None, (.35 + 1.2 * a, 5.9 + .6 * q, .26), .05, .52, n=20)
    V.lathe("cke", [(0, .10), (.42, .10), (.55, .26), (.80, .30), (.98, .28), (1.02, .18), (1.02, .02), (1.04, 0)], K.pbr("f_cke", (.38, .19, .065), .8, bump=.7, bscale=16), None, n=90).location = (.35, 5.9, .60)
    V.lathe("cke", [(1.03, .22), (1.05, .25), (.99, .315), (.80, .335), (.60, .30)], CREAM(), None, n=90).location = (.35, 5.9, .60)
    for i in range(24):
        a = 2 * PI * i / 24
        V.lathe("dol", [(.07, 0), (.065, .04), (.03, .08), (0, .11)], CREAM(), None, n=20).location = (.35 + 1.02 * math.cos(a), 5.9 + 1.02 * math.sin(a), .60)
    CP = []
    for i in range(50):
        a = 2 * PI * i / 50
        rr = .90 if i % 2 else .76
        x, y = .35 + rr * math.cos(a), 5.9 + rr * math.sin(a)
        cyl((MUST(), OLIV(), S0.TOM())[i % 3], None, (x, y, 1.02), .016, .22, n=12)
        CP.append((x, y, 1.12, .105))
    FC = Flames(CP + [(.35 + .24 * math.cos(a), 5.9 + .24 * math.sin(a), .72, .24) for a in np.linspace(0, 5.4, 8)], 71)
    K.light("POINT", (.35, 5.7, 1.5), 70, (1, .60, .22), .4)
    BZ = Blaze(1.55)
    MD = K.empty("mdl", (0, 0, 0))
    cyl(GOLD(), MD, (0, 0, -.12), .11, .025, (PI / 2, 0, 0), n=50, bevel=.006)
    for q in (-1, 1):
        K.tube("mdl", [(0, 0, -.02), (q * .10, .03, .16), (q * .17, .08, .34)], .020, S0.TOM(), MD)
    b = burghi()
    keylight(1.2, (0, 1.9, 1.9))

    def anim(t, lt, u):
        FC.put(t)
        th = math.sin(6 * t)
        BZ.put((.45, 7.7, .25), t, 1, (-.5 + .3 * math.sin(1.4 * t), -.4), 1.1, lt - 2.0, .7, .15, .15, 0, ((.56, -.36, .60 + .03 * th), (-.52, -.36, .50 + .30 * seg(u, .1, .2))), 1, .03 * th, mood=.9)
        MD.location = BZ.E.matrix_basis @ Vector((0, -.46, .36))
        c1 = seg(u, .06, .52)
        ou = math.exp(-6 * max(0, u - .82) * 3) * (u > .82)
        bu(T, t, lt, b, -1.45, 5.55, .55, z=.02 + .12 * ou * abs(math.sin(14 * t)), look=(.8, -.3) if .55 > u or u > .66 else (0, .7), wide=1.25 + .5 * ou, brow=1.0 - .5 * (.55 < u < .66), tilt=.05 * math.sin(3 * t) + .03 * math.sin(9 * lt) * (c1 < 1), arms=(2.05 + .12 * abs(math.sin(9 * lt)) * (u < .52 or .66 < u < .82) + .7 * ou, 1.7 + .5 * ou), blink=lt - 3.1)
        dolly(ease(u), (-.75, .45, 1.45), (.45, .75, 1.75), (-.15, 6, 1.15), (.15, 6, 1.22), lerp(23, 25, u), (-.05, .05))
        return {}
    return anim


class Roo:
    """A kangaroo: put(t, loc, rot, s, hop 0..1, look, blink)."""

    def __init__(self, s=1.):
        self.E = E = K.empty("roo", (0, 0, 0))
        self.s = s
        m = K.pbr("f_roo", (.36, .185, .070), .9, bump=.6, bscale=40)
        be = K.pbr("f_rob", (.62, .45, .23), .9, bump=.5, bscale=40)
        self.B = B = K.empty("rob", (0, 0, .55), E)
        K.tube("roo", [(.10, 0, -.12), (.02, 0, .10), (-.06, 0, .36), (-.12, 0, .56)], .22, m, B, [1.25, 1.15, .75, .42])
        ball(be, B, (-.10, 0, .02), (.19, .17, .22))
        self.H = H = K.empty("roh", (-.15, 0, .64), B)
        ball(m, H, (-.02, 0, .06), (.12, .095, .11))
        K.tube("roo", [(-.08, 0, .05), (-.19, 0, .02), (-.27, 0, .0)], .065, m, H, [1.1, .85, .6])
        ball(INK(), H, (-.31, 0, .02), (.028, .035, .025))
        for q in (-1, 1):
            K.tube("roo", [(.03, q * .05, .13), (.06, q * .10, .28), (.05, q * .12, .40)], .040, m, H, [.7, 1.2, .3])
        self.ey = Eyes(H, (-.06, -.085, .10), .42, .075)
        self.t = K.tube("rot", [(0, 0, 0)] * 6, .10, m, E, [1.3, 1.1, .9, .7, .5, .3])
        self.l = [(q, K.tube("rol", [(0, 0, 0)] * 4, .075, m, E, [1.7, 1.1, .8, .9]), K.tube("rof", [(0, 0, 0)] * 3, .055, m, E, [1.0, 1.1, .7])) for q in (-1, 1)]
        self.a = [K.tube("roa", [(-.10, q * .13, .38), (-.24, q * .14, .28), (-.30, q * .10, .36)], .034, m, B, [1.2, .9, 1]) for q in (-1, 1)]

    def put(self, t, loc, rot=0., hop=0., look=(0, 0), blink=9., k=0.):
        """hop = height; k = 0 crouched .. 1 stretched."""
        self.E.location, self.E.rotation_euler, self.E.scale = (loc[0], loc[1], loc[2] + hop), (0, 0, rot), (self.s,) * 3
        self.B.location.z = .52 + .10 * k
        self.B.rotation_euler = (0, -.45 * k, 0)
        self.H.rotation_euler = (0, .40 * k, 0)
        self.ey.put(look, 1.1, blink, .3)
        z_ = self.B.location.z
        A.pts(self.t, [(.18 + .19 * i, 0, z_ - .12 - .10 * i + (.03 * i * i) * (.55 + .6 * k) + .02 * math.sin(4 * t + i)) for i in range(6)])
        for q, o, f in self.l:
            kn = Vector((-.16 - .02 * k, q * .17, .30 + .04 * k))
            an = Vector((lerp(.12, .34, k), q * .17, lerp(.09, -.02, k)))
            A.pts(o, [(.10, q * .13, z_ - .12), ((.10 + kn.x) / 2 - .02, q * .17, (z_ - .12 + kn.z) / 2 + .02), kn, an])
            A.pts(f, [an, an + Vector((-.17, 0, -.05 - .10 * k)), an + Vector((-.34, 0, -.05 - .16 * k))])


def s_mount(S, T):
    """A kangaroo hops by with Ziad's postcard in the pouch; behind it the hill opens one eye: it is a mountain, it smokes, it yawns so that stones roll; the flame with the medal looks up at it, up, up; the medal drops."""
    P.air("gold52", 1.55)
    dunes(-.02, 134, (1.0, 26), (-18, 18), .10)
    MO, sm = _sleeper((1.1, 12.0), 5.4, 3.9)
    r = random.Random(4)
    for i in range(9):
        x, y = r.uniform(-7, 7), r.uniform(8.0, 9.4)
        K.tube("gum", [(x, y, -.05), (x + .08, y, .5), (x - .04, y, 1.0)], .035, BARK(), None, [1.3, 1, .7])
        for j in range(5):
            a = 2 * PI * j / 5
            ball(K.pbr("f_gum", (.20, .24, .075), .95, bump=1.2, bscale=14), None, (x + .22 * math.cos(a), y + .16 * math.sin(a), 1.05 + .08 * (j % 2)), (.22, .18, .15))
    BZ = Blaze(.78, bags=False)
    MD = cyl(GOLD(), None, (0, 0, 0), .075, .02, (PI / 2, 0, 0), n=50, bevel=.005)
    RO = Roo(1.05)
    PC = hb(IVOR(), None, (0, 0, -30), (.13, .008, .09), bevel=0)
    z = B0.ziad()
    ST = [(ball(STONE9(), None, (0, 0, -30), .1), r.uniform(-1.4, 1.4), r.random(), r.uniform(.06, .13)) for _ in range(9)]
    keylight(1.45, (0, 1.9, 1.9))

    def anim(t, lt, u):
        sm(t, 1.1)
        wk = ease(seg(u, .40, .50))
        ya = math.sin(PI * seg(u, .62, .84))
        MO.put(t, (-.35, -.35), lerp(1, .15 + .5 * ya, wk), .9 * ya, 1.1)
        q = seg(u, .02, .46)
        hp = q * 5
        h = abs(math.sin(PI * hp))
        RO.put(t, (lerp(3.8, -4.4, q), 5.0, .02), 0, .62 * h, (-.3, 0), lt - 1.0, h)
        PC.location = (lerp(3.8, -4.4, q) - .12, 4.78, .02 + .62 * h + .72) if 0 < q < 1 else (0, 0, -30)
        up = ease(seg(u, .50, .64))
        BZ.put((.35, 5.6, .02), t, 1 - .12 * seg(u, .72, .84), (.45, .2 + .7 * up), 1.1 + .5 * up, lt - 1.8, .7 + .3 * up, .1 + .4 * up, .15 * (1 - up), 0, ((.50, -.2, .5), (-.50, -.2, .5)), 1, .08 * up, mood=.6 - 1.2 * up)
        d = seg(u, .74, .84)
        MD.location = (.35, 5.6 - .37, lerp(.30, .06, d ** 2) + .08 * math.sin(PI * seg(u, .84, .90)))
        MD.rotation_euler = (PI / 2 - 1.4 * d, 0, 3 * d)
        z.location = (-1.65, 6.0, .02)
        pt = ease(seg(u, .44, .54))
        zi(T, t, z, (lerp(.30, .60, pt), -.19, lerp(.98, 1.52, pt), .6, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=-.3 * (u < .3) + .35 * pt, pitch=-.10 * pt, brows=1.0, blink=lt - 2.7)
        for o, x, p, s in ST:
            e = seg(u, .66 + .06 * p, .92 + .06 * p)
            o.location = (1.1 + x * (1 + .5 * e), lerp(10.4, 7.2, e), max(.05, lerp(2.4, -.1, e) + .35 * abs(math.sin(9 * e + x)))) if 0 < e else (0, 0, -30)
            o.scale = (s, s, s * .85)
            o.rotation_euler = (9 * e, 0, x)
        dolly(ease(u), (-.55, .25, 1.05), (.45, .95, 1.35), (-.10, 6, 1.30), (.25, 6, 1.55), lerp(23, 23, u), (-.05, .05))
        return {}
    return anim


def s_tablet(S, T):
    """Two people in fur before a tablet of clay as high as a door: one presses a reed: a line, a hill, smoke; the other shows the real one through the cave mouth; Burghi with a school pointer hangs a gold star on it."""
    P.air("gold52", 1.45)
    rk = K.pbr("f_cav", (.27, .165, .070), .95, bump=1.3, bscale=4, col2=(.17, .10, .045), cscale=1.2)
    n, m = 140, 80
    X, Z0 = np.meshgrid(np.linspace(-7, 7, n), np.linspace(-.1, 6, m))
    F_ = [f for f in OK.grid(n, m) if not (((X.reshape(-1)[f[0]] - 2.35) / 1.25) ** 2 + ((Z0.reshape(-1)[f[0]] - .9) / 1.55) ** 2 < 1)]
    K.mesh("cav", np.stack([X, 7.6 + .15 * np.sin(1.9 * X + Z0) + .10 * np.sin(3.7 * Z0 - X) - .04 * X * X, Z0], -1).reshape(-1, 3), F_, rk, None)
    dunes(-.02, 135, (1.0, 8), (-9, 9), .04, rk)
    dunes(-.2, 136, (8, 30), (-14, 18), .10)
    MO, sm = _sleeper((4.3, 17.5), 3.4, 2.6)
    cl_ = K.pbr("f_cly", (.44, .27, .125), .9, bump=.35, bscale=14)
    hb(cl_, None, (-.35, 6.35, 1.18), (.98, .10, 1.12), (-.06, 0, 0), bevel=.08)
    LINE = [Vector((-1.10, 0, .80)), Vector((-.95, 0, .82)), Vector((-.72, 0, 1.22)), Vector((-.46, 0, 1.55)), Vector((-.24, 0, 1.56)), Vector((.0, 0, 1.26)), Vector((.20, 0, .84)), Vector((.42, 0, .80))]
    SMK = [Vector((-.34, 0, 1.62)), Vector((-.20, 0, 1.74)), Vector((-.42, 0, 1.86)), Vector((-.24, 0, 1.98)), Vector((-.36, 0, 2.10))]
    dk = K.pbr("f_grv", (.085, .045, .020), 1.)
    G1, G2 = K.tube("grv", [(0, 0, -30)] * 30, .024, dk, None), K.tube("grv", [(0, 0, -30)] * 20, .020, dk, None)

    def along(L, q):
        q = min(max(q, 0), 1) * (len(L) - 1)
        i = min(int(q), len(L) - 2)
        return L[i].lerp(L[i + 1], ease(q - i))
    f1, f2 = folk("mason", (0, 0, 0), 0, .92), folk("lady", (0, 0, 0), 0, .90)
    fu = K.pbr("f_fur", (.30, .16, .055), 1., bump=1.8, bscale=26, col2=(.44, .27, .10), cscale=6.)
    for f in (f1, f2):
        V.lathe("fur", [(.36, .22), (.35, .30), (.33, .55), (.27, .78), (.17, .93), (.12, .96)], fu, f.B, n=60, wave=.05).scale.y = .92
        for i in range(12):
            a = 2 * PI * i / 12
            K.tube("fur", [(.33 * math.cos(a), .31 * math.sin(a), .30), (.36 * math.cos(a), .33 * math.sin(a), .16)], .055, fu, f.B, [1, .2])
        for i in range(7):
            a = -1.1 + 2.2 * i / 6 - PI / 2
            ball(BONE(), f.B, (.20 * math.cos(a), .19 * math.sin(a), .92), (.022, .022, .05))
    for i in range(30):
        a = 2 * PI * i / 30
        ball(rk, None, (2.35 + 1.28 * math.cos(a), 7.45, .9 + 1.58 * math.sin(a)), (.24 + .06 * math.sin(3 * i), .26, .24 + .05 * math.cos(5 * i)))
    RD = cyl(O.WOOD(2), None, (0, 0, 0), .018, .42, n=12)
    ST = K.empty("str", (0, 0, -30))
    K.mesh("str", [(0, 0, 0)] + [((.17 if i % 2 == 0 else .075) * math.sin(PI * i / 5), 0, (.17 if i % 2 == 0 else .075) * math.cos(PI * i / 5)) for i in range(10)], [(0, i + 1, (i + 1) % 10 + 1) for i in range(10)], GOLD(), ST, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .025
    b = burghi()
    PT = K.empty("ptr", (0, 0, 0))
    cyl(O.WOOD(2), PT, (0, 0, .34), .014, .75, n=12)
    keylight(1.45, (0, 1.9, 1.8))

    def anim(t, lt, u):
        sm(t)
        MO.put(t, (0, 0), .9)
        d1, d2 = seg(u, .06, .46), seg(u, .48, .66)
        yy = 6.18
        A.pts(G1, [along(LINE, d1 * i / 29) + Vector((0, yy, 0)) for i in range(30)])
        A.pts(G2, [along(SMK, d2 * i / 19) + Vector((0, yy + .0, 0)) for i in range(20)] if d2 > 0 else [(0, 0, -30 - .001 * i) for i in range(20)])
        tip = (along(LINE, d1) if d2 <= 0 else along(SMK, d2)) + Vector((0, yy, 0))
        x1 = -1.10 + 1.0 * ease(seg(u, .10, .46)) - .72
        f1.R.location, f1.R.rotation_euler = (x1, 5.55, .02), (0, 0, 2.25 - .5 * seg(u, .70, .78))
        M1 = Matrix.Translation(f1.R.location) @ f1.R.rotation_euler.to_matrix().to_4x4() @ Matrix.Scale(.92, 4)
        hd = tip + Vector((-.10, -.36, -.02))
        lo = M1.inverted() @ hd
        dn = ease(seg(u, .68, .76))
        f1.pose(t, look=(0, .2), wide=1.0, brow=.6, nod=-.08, blink=lt - 1.9, a=(.36, -.10, .5), b=tuple(lo.lerp(Vector((-.40, -.24, .62)), dn)))
        RD.location = tip + Vector((-.05, -.20, 0)) if dn <= 0 else M1 @ Vector((-.40, -.30, .74))
        RD.rotation_euler = (PI / 2 - .25, 0, -.25) if dn <= 0 else (0, .3, 0)
        f2.R.location, f2.R.rotation_euler = (1.05, 6.1, .02), (0, 0, -.45)
        pt = ease(seg(u, .04, .14)) * (1 - ease(seg(u, .66, .74)))
        cp = abs(math.sin(10 * t)) * (u > .78)
        f2.pose(t, look=(-.4 + .8 * pt, 0), wide=1.1, brow=.8, yaw=.35 * pt, talk=.5 * abs(math.sin(8 * t)) * (u < .5), blink=lt - 1.2, a=(lerp(.12 + .08 * cp, .62, pt), -.34 + .2 * pt, lerp(.80, .98, pt)), b=(-.12 - .08 * cp, -.36, .80))
        k = ease(seg(u, .30, .46))
        hg = ease(seg(u, .72, .80))
        bu(T, t, lt, b, lerp(3.6, 1.92, k), 5.2, -.5, z=.02 + .03 * abs(math.sin(8 * t)) * (0 < k < 1), look=(-.7, .1), wide=1.3, brow=1.0, tilt=.05 * math.sin(3 * t), arms=(1.7, 2.15 + .35 * hg), blink=lt - 3.0)
        PT.location, PT.rotation_euler = (lerp(3.6, 1.92, k) - .52, 4.9, 1.15 + .15 * hg), (0, -1.0, 0)
        s0 = Vector((lerp(3.6, 1.92, k) - 1.10, 4.9, 1.75))
        ST.location = s0.lerp(Vector((.42, 6.12, 2.10)), hg) if k > 0 else (0, 0, -30)
        ST.rotation_euler = (0, .25 * math.sin(3 * t) * (1 - hg) + 2 * PI * hg, 0)
        dolly(ease(u), (.45, .45, 1.35), (-.25, .85, 1.45), (.45, 6, 1.18), (.25, 6, 1.22), lerp(23, 24, u), (.05, -.05))
        return {}
    return anim


def s_seam(S, T):
    """The mountain cut open like a cake: a dark layer of coal like a bar of chocolate, a thin glowing line eats into it; a snail crawls past the glow, looks round and shakes its head: slowcoach."""
    P.air("film52", 1.3)
    CO_ = ((.33, .22, .085), (.24, .17, .075), (.40, .26, .10), (.20, .16, .070))
    X = np.linspace(-7, 7, 120)
    top = 4.4 * np.exp(-(X / 4.4) ** 2) - .3
    bz = [-.6, .25, .62, .95, 1.55, 2.0, 2.6, 3.2, 4.2]
    for i in range(8):
        d = np.minimum(bz[i] + .10 * np.sin(.8 * X + .3 * i) - .05 * X, top)
        e = np.minimum(bz[i + 1] + .10 * np.sin(.8 * X + .3 * (i + 1)) - .05 * X, top)
        yy = 7.0
        VV = np.concatenate([np.stack([X, 0 * X + yy, d], -1), np.stack([X, 0 * X + yy, e], -1), np.stack([X, 0 * X + yy + 1.6, e], -1)])
        coal = i == 3
        K.mesh("lyr", VV, OK.grid(120, 3), K.pbr("f_col", (.020, .017, .013), .35, bump=1.4, bscale=9, coat=.5) if coal else K.pbr("f_lz%d" % (i % 4), CO_[i % 4], .92, bump=.8, bscale=10), None)

    def zc(x):
        return (.95 + 1.55) / 2 + .10 * np.sin(.8 * x + .9) - .05 * x
    for i in range(26):
        x = -5.4 + .42 * i
        hb(K.pbr("f_col", (.020, .017, .013), .35, bump=1.4, bscale=9, coat=.5), None, (x, 6.98, float(zc(x))), (.17, .05, .20), (0, .05 * math.sin(3 * i), 0), bevel=.03)
    n = 40
    GLW = K.mesh("glw", np.zeros((n * 3, 3)), OK.grid(n, 3), K.pbr("f_gl", (.14, .02, .002), .9, emit=(1, .24, .012), es=.55), None)
    ASH = K.mesh("ash", np.zeros((n * 3, 3)), OK.grid(n, 3), K.pbr("f_ash", (.20, .155, .10), 1., bump=1.2, bscale=14), None)
    HV = np.linspace(-1, 1, n)
    LI = K.light("POINT", (0, 6.3, 1.2), 9, (1, .45, .12), .15)
    FL = Flames([(0, 0, 0, .16)] * 5, 72)
    SN = K.empty("sna", (0, 0, 0))
    sk = K.pbr("f_sna", (.52, .37, .14), .3, coat=.8, sss=.3)
    K.tube("sna", [(.36, 0, .035), (.10, 0, .06), (-.20, 0, .06), (-.36, 0, .16), (-.40, 0, .28)], .065, sk, SN, [.4, 1.2, 1.2, 1., .9])
    for i in range(22):
        a, rr = .55 * i, .22 * (1 - i / 24)
        ball(K.pbr("f_shs", (.50, .17, .045), .35, coat=.8, bump=.4, bscale=14), SN, (.06 + rr * .62 * math.cos(a), .0 + .004 * i, .27 + rr * .62 * math.sin(a)), (.12 * (1 - i / 30), .09 + .004 * i, .12 * (1 - i / 30)))
    HD = K.empty("snh", (-.42, 0, .31), SN)
    ball(sk, HD, (0, 0, 0), (.08, .07, .065))
    se = Eyes(HD, (0, -.05, .19), .40, .070)
    for q in (-1, 1):
        K.tube("snt", [(q * .03, 0, .04), (q * .045, -.03, .16)], .013, sk, HD)
    z = B0.ziad()
    z.scale = (.75,) * 3
    LN = K.empty("mag", (0, 0, 0))
    ring(BRAS(), LN, (0, 0, .30), .22, .024, (PI / 2, 0, 0))
    cyl(GLASS(), LN, (0, 0, .30), .21, .012, (PI / 2, 0, 0), n=50)
    cyl(O.WOOD(0), LN, (0, 0, -.02), .028, .24, n=20)
    dunes(-.35, 137, (1.0, 7.0), (-9, 9), .04)
    hb(K.pbr("f_lz0", CO_[0], .92, bump=.8, bscale=10), None, (0, 6.55, .72), (6.5, .42, .035), (0, .05, 0), bevel=.02)
    keylight(1.6, (0, 1.9, 2.1))

    def anim(t, lt, u):
        x0 = lerp(.55, .10, u)
        xx = x0 + .06 * np.sin(5 * HV + 2) + .03 * np.sin(11 * HV)
        w = .10 + .02 * np.sin(4 * t + 6 * HV)
        c = zc(xx)
        yy = 6.90
        A.put(GLW, np.stack([np.stack([xx - w, 0 * HV + yy, c + .31 * HV], -1), np.stack([xx, 0 * HV + yy - .03, c + .31 * HV], -1), np.stack([xx + w, 0 * HV + yy, c + .31 * HV], -1)]).reshape(-1, 3))
        A.put(ASH, np.stack([np.stack([xx + w * .9, 0 * HV + yy + .005, c + .31 * HV], -1), np.stack([xx * 0 + 3.2, 0 * HV + yy, zc(3.2) + .31 * HV], -1), np.stack([xx * 0 + 6.4, 0 * HV + yy, zc(6.4) + .31 * HV], -1)]).reshape(-1, 3))
        for i in range(5):
            FL.P[i, :3] = (x0 + .02, yy - .10, float(zc(x0)) - .26 + .11 * i)
        FL.put(t, .35 + .1 * math.sin(3 * t))
        LI.location = (x0, 6.4, float(zc(x0)) + .1)
        LI.data.energy = 9 * (1 + .15 * math.sin(9 * t))
        q = seg(u, .06, .62)
        xs = lerp(2.3, -.75, q)
        sq = 1 + .10 * math.sin(7 * t) * (q < 1)
        SN.location, SN.rotation_euler = (xs, 6.30, .755 - .05 * xs + .0), (0, .05, 0)
        SN.scale = (1.25 * sq, 1.25, 1.25 / sq)
        tb = ease(seg(u, .64, .72))
        HD.rotation_euler = (0, 0, 2.2 * tb + .30 * math.sin(12 * t) * (.76 < u < .94))
        se.put((-.4 + .8 * tb, .0), 1.0, lt - 2.2, .1)
        z.location = (-2.15, 5.7, .0)
        h1 = Vector((.40, -.40, 1.40))
        zi(T, t, z, (h1.x, h1.y, h1.z, -.4, .15), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45, pitch=.02, brows=1.0, blink=lt - 2.5)
        LN.location, LN.rotation_euler = Vector(z.location) + h1 * .75, (0, .15, .2)
        dolly(ease(u), (-.75, .75, 1.35), (.35, 1.65, 1.35), (-.35, 6.5, 1.35), (-.35, 6.5, 1.12), lerp(25, 27, u), (-.05, .05))
        return {}
    return anim


def s_rug(S, T):
    """A room with a big carpet: a glowing lump runs about under it; Burghi stamps on it: it comes out behind; he lifts a corner: nobody; the lump lifts him up from below, and two eyes look out under the fringe."""
    P.air("film52", 1.55)
    hb(K.pbr("f_pla", (.46, .33, .145), .9, bump=.4, bscale=20), None, (0, 8.8, 2.4), (9, .08, 2.8), bevel=0)
    hb(O.WOOD(0), None, (0, 8.70, .18), (9, .04, .20), bevel=.01)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 4.5, .05), bevel=0)
    for i, (x, w, h, m) in enumerate(((-2.1, .45, .34, PETR()), (.1, .62, .44, S0.TOM()), (2.2, .40, .50, OLIV()))):
        hb(BRAS(), None, (x, 8.66, 2.35), (w, .03, h), bevel=.02)
        hb(m, None, (x, 8.62, 2.35), (w - .07, .02, h - .07), bevel=0)
        ball(MUST(), None, (x + .1, 8.60, 2.42), (.12, .012, .12))
    n, m_ = 130, 80
    X, Y = np.meshgrid(np.linspace(-2.7, 2.7, n), np.linspace(4.5, 7.4, m_))
    RG = K.mesh("rug", np.zeros((n * m_, 3)), OK.grid(n, m_), K.pbr("f_rug", (.30, .065, .025), .95, bump=.9, bscale=40), None)
    X2, Y2 = np.meshgrid(np.linspace(-2.35, 2.35, n), np.linspace(4.75, 7.15, m_))
    RG2 = K.mesh("rug", np.zeros((n * m_, 3)), OK.grid(n, m_), MUST(), None)
    X3, Y3 = np.meshgrid(np.linspace(-2.22, 2.22, n), np.linspace(4.88, 7.02, m_))
    RG3 = K.mesh("rug", np.zeros((n * m_, 3)), OK.grid(n, m_), PETR(), None)
    DI = []
    for i in range(5):
        for j in range(3):
            q = K.mesh("dia", np.zeros((25, 3)), OK.grid(5, 5), (MUST(), S0.TOM())[(i + j) % 2], None)
            DI.append((q, -1.75 + .875 * i, 5.25 + .70 * j))
    U5, V5 = np.meshgrid(np.linspace(-1, 1, 5), np.linspace(-1, 1, 5))
    FR = [(K.tube("frn", [(0, 0, 0)] * 3, .012, IVOR(), None), -2.65 + 5.3 * i / 60) for i in range(61)]
    LI = K.light("POINT", (0, 0, 0), 26, (1, .45, .12), .1)
    LI2 = K.light("POINT", (0, 0, 0), 20, (1, .45, .12), .1)
    PE = K.empty("pee", (0, 0, -30))
    pe = Eyes(PE, (0, 0, 0), .70, .085)
    FM_ = Flames([(0, 0, -30, .22), (0, 0, -30, .18), (0, 0, -30, .18)], 73)
    b = burghi()
    keylight(1.4, (0, 1.9, 1.8))

    def path(q):
        return 1.55 * math.sin(4.6 * q + .3), 5.95 + .62 * math.sin(9.2 * q + 1.0)

    def anim(t, lt, u):
        lift = ease(seg(u, .60, .74))
        if u < .60:
            cx, cy = path(u / .60 * 1.25)
        else:
            a = path(1.25)
            cx, cy = lerp(a[0], -.35, ease(seg(u, .60, .68))), lerp(a[1], 5.75, ease(seg(u, .60, .68)))
        amp, wd = .34 + .42 * lift, .42 + .20 * lift

        def hh(x, y, o):
            return o + amp * np.exp(-((x - cx) ** 2 + (y - cy) ** 2) / wd ** 2) + .012 * np.sin(4 * x + 3 * y)
        A.put(RG, np.stack([X, Y, hh(X, Y, .012)], -1).reshape(-1, 3))
        A.put(RG2, np.stack([X2, Y2, hh(X2, Y2, .018)], -1).reshape(-1, 3))
        A.put(RG3, np.stack([X3, Y3, hh(X3, Y3, .024)], -1).reshape(-1, 3))
        for o, x, y in DI:
            px, py = x + .30 * (U5 + V5) / 2, y + .26 * (U5 - V5) / 2
            A.put(o, np.stack([px, py, hh(px, py, .030)], -1).reshape(-1, 3))
        pk = ease(seg(u, .84, .92))
        for o, x in FR:
            z0 = float(hh(np.float64(x), np.float64(4.5), .015)) + .12 * pk * math.exp(-((x - .75) / .42) ** 2)
            A.pts(o, [(x, 4.5, z0), (x + .01 * math.sin(3 * t + 9 * x), 4.44, z0 * .8), (x, 4.36, z0 * .6 + .005)])
        gx, gy = cx, cy - .36
        LI.location, LI2.location = (gx, gy - .5, .26 + amp * .3), (cx + .5, cy - .2, .20 + amp * .3)
        LI.data.energy = 14 * (1 + .2 * math.sin(12 * t))
        PE.location = (.75, 4.28, .11) if pk > 0 else (0, 0, -30)
        pe.put((.5 * math.sin(2.4 * t), .3), 1.2 * pk + .02, lt - 9, .4)
        for i in range(3):
            FM_.P[i, :3] = (.75 + (-.13, .13, 0)[i], 4.40, .02)
        FM_.put(t, pk * .8)
        if u < .60:
            q = u / .60
            tx, ty = path(max(0, q - .13) * 1.25)
            st = abs(math.sin(PI * 4 * q))
            bx, by, bz = lerp(tx, -.35, seg(u, .52, .60)), ty - .05, .05 + .45 * st
        else:
            bx, by, bz = -.35, 5.75, float(hh(np.float64(-.35), np.float64(5.75), .03)) if lift > 0 else .05
            st = 0
        bu(T, t, lt, b, bx, by, .15, z=bz, look=(.5 * math.sin(5 * t), -.9) if u < .74 else (0, -.8), wide=1.3 + .4 * lift, brow=.7 + .5 * lift, tilt=.10 * math.sin(6 * t) * (u < .6) + .08 * math.sin(7 * t) * lift, nod=.10, arms=(2.0 + .4 * st + .4 * lift, 2.0 + .4 * st + .4 * lift), blink=lt - 2.9)
        dolly(ease(u), (.75, .95, 2.05), (-.25, .65, 1.45), (.05, 6, .85), (.05, 6, .95), lerp(23, 25, u), (.05, -.05))
        return {}
    return anim


def s_metre(S, T):
    """An old small flame with a walking stick on a wooden ruler: while it lifts one foot, the tree behind it turns gold, bare, green; a snail passes; at the end of the ruler it wipes its forehead: one metre, a whole year."""
    P.air("gold52", 1.75)
    dunes(-.02, 138, (1.0, 26), (-18, 18), .10)
    RU = K.empty("rul", (.05, 5.6, .14))
    hb(O.WOOD(2), RU, (0, 0, 0), (2.35, .30, .05), bevel=.015)
    for i in range(101):
        x = -2.25 + 4.5 * i / 100
        L_ = .20 if i % 10 == 0 else .14 if i % 5 == 0 else .08
        hb(INK(), RU, (x, -.30 + L_, .0515), (.004 if i % 10 else .008, L_, .001), bevel=0)
        hb(INK(), RU, (x, -.301, .05 - L_ * .25), (.004 if i % 10 else .008, .002, L_ * .25), bevel=0)
    BZ = Blaze(.85)
    CA = K.tube("can", [(0, 0, 0)] * 6, .022, O.WOOD(0), None)
    K.tube("trk", [(.9, 8.2, -.1), (.95, 8.2, .9), (.85, 8.2, 1.7)], .17, BARK(), None, [1.5, 1, .8])
    r = random.Random(13)
    for i in range(9):
        a = -1.25 + 2.5 * i / 8
        K.tube("bra", [(.86, 8.2, 1.6), (.86 + .7 * math.sin(a), 8.2, 1.7 + .75 * math.cos(a)), (.86 + 1.45 * math.sin(a), 8.2, 1.75 + 1.40 * math.cos(a))], .05, BARK(), None, [1.2, .8, .3])
    C3 = ((.12, .27, .045), (.62, .34, .040), (.17, .34, .055))
    LV = []
    for i in range(190):
        a, q = r.uniform(-1.6, 1.6), r.uniform(.45, 1.) ** .6
        p = Vector((.86 + 1.65 * q * math.sin(a), 8.2 + r.uniform(-.5, .4), 1.72 + 1.62 * q * math.cos(a)))
        LV.append(([ball(K.pbr("f_lf%d" % j, C3[j], .8, sss=.2), None, (0, 0, -30), .1) for j in range(3)], p, r.random(), r.uniform(.09, .15), r.uniform(0, 6)))
    SN = K.empty("sna", (0, 0, 0))
    sk = K.pbr("f_sna", (.52, .37, .14), .3, coat=.8, sss=.3)
    K.tube("sna", [(.30, 0, .03), (.05, 0, .05), (-.22, 0, .05), (-.33, 0, .14), (-.36, 0, .24)], .055, sk, SN, [.4, 1.2, 1.2, 1., .9])
    ball(K.pbr("f_shs", (.50, .17, .045), .35, coat=.8, bump=.4, bscale=14), SN, (.03, 0, .19), (.17, .11, .16))
    se = Eyes(SN, (-.37, -.05, .32), .36, .070)
    z = B0.ziad()
    keylight(1.45, (0, 1.9, 1.8))

    def anim(t, lt, u):
        s = seg(u, .06, .84)
        x = lerp(-1.95, 1.85, ease(s))
        stp = math.sin(PI * ((s * 4) % 1)) if 0 < s < 1 else 0
        BZ.put((x, 5.62, .20 + .05 * stp), t, 1, (.5, -.1), .9, lt - 1.7, .3, .1 + .2 * stp, .45 - .2 * (u > .86), 0, ((.44, -.26, .44 + .06 * stp), (-.40, -.24, .40) if u < .88 else (-.12, -.36, .86)), 1 + .04 * stp, .10 + .06 * stp, mood=.3)
        hd = Vector((x + .85 * .46, 5.62 - .22, .20 + .85 * (.44 + .06 * stp)))
        ft = Vector((x + .50 + .10 * (1 - stp), 5.40, .20 + .10 * stp))
        A.pts(CA, [ft, ft.lerp(hd, .5), hd, hd + Vector((0, 0, .10)), hd + Vector((-.05, 0, .16)), hd + Vector((-.12, 0, .12))])
        for O_, p, q, sc, f in LV:
            g1 = 1 - seg(s, .20 + .08 * q, .28 + .08 * q)
            g2 = seg(s, .20 + .08 * q, .28 + .08 * q) * (1 - seg(s, .44 + .10 * q, .46 + .10 * q))
            g3 = ease(seg(s, .76 + .10 * q, .86 + .10 * q))
            fa = seg(s, .44 + .10 * q, .60 + .12 * q)
            sw = Vector((.03 * math.sin(2 * t + f), 0, 0))
            for o, g, w in zip(O_, (g1, max(g2, 1 if 0 < fa else 0), g3), (p, Vector((p.x + .5 * math.sin(5 * fa + f), p.y - .8 * fa, lerp(p.z, .05, fa ** 1.2))), p)):
                on = g > .02
                o.location = w + sw * (1 if w is p else 0) if on else (0, 0, -30)
                o.scale = (sc * g + .001, sc * .5 * g + .001, sc * .8 * g + .001)
                o.rotation_euler = (0, f + 5 * fa * (w is not p), 0)
        q = seg(u, .22, .62)
        SN.location = (lerp(-3.6, 3.9, q), 4.75, .03)
        SN.scale = (-1.2, 1.2, 1.2)
        se.put((.3, .5), 1, lt - 2.0, 0)
        z.location = (-2.35, 6.9, .02)
        ta = .10 * math.sin(6 * t)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.16, -.44, 1.18 + .3 * ta * (u > .2), .3, .3), 1, yaw=.35 - .2 * (u > .5), pitch=.10, brows=1.0, blink=lt - 2.3)
        dolly(ease(u), (-.85, .55, 1.15), (.65, .75, 1.25), (-.45, 6, 1.02), (.35, 6, 1.12), lerp(23, 24, u), (-.05, .05))
        return {}
    return anim


def s_morning(S, T):
    """Morning in Ziad's room: the alarm clock rings; Ziad creeps out of bed like a caterpillar with the blanket on his back; the old flame with the stick overtakes him on the floor, politely lifts its hat; Burghi waves a chequered cloth."""
    P.air("film52", 1.5)
    hb(K.pbr("f_pl2", (.13, .27, .19), .9, bump=.4, bscale=20), None, (0, 8.6, 2.4), (9, .08, 2.8), bevel=0)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 4.5, .05), bevel=0)
    hb(glow("f_win", (1, .72, .34), 1.1), None, (1.9, 8.50, 2.3), (.62, .02, .72), bevel=0)
    for q in (-1, 0, 1):
        hb(O.WOOD(1), None, (1.9 + .64 * q, 8.46, 2.3), (.04, .04, .78), bevel=.01)
    for q in (-1, 0, 1):
        hb(O.WOOD(1), None, (1.9, 8.46, 2.3 + .74 * q), (.66, .04, .04), bevel=.01)
    BD = K.empty("bed", (-2.35, 7.0, 0))
    hb(O.WOOD(1), BD, (0, 0, .24), (1.25, .62, .10), bevel=.03)
    hb(O.WOOD(1), BD, (-1.27, 0, .55), (.06, .66, .55), bevel=.04)
    hb(IVOR(), BD, (.02, 0, .42), (1.18, .58, .12), bevel=.08)
    hb(IVOR(), BD, (-.88, 0, .60), (.26, .42, .10), bevel=.09)
    CK = K.empty("clk", (.15, 7.6, .0))
    hb(O.WOOD(1), CK, (0, 0, .30), (.26, .24, .30), bevel=.02)
    C2 = K.empty("cl2", (0, -.05, .80), CK)
    cyl(S0.TOM(), C2, (0, 0, 0), .19, .12, (PI / 2, 0, 0), n=60, bevel=.02)
    cyl(IVOR(), C2, (0, -.065, 0), .155, .01, (PI / 2, 0, 0), n=60)
    for a, l in ((.6, .10), (2.4, .13)):
        cyl(INK(), C2, (l / 2 * math.sin(a), -.075, l / 2 * math.cos(a)), .008, l, (0, a, 0), n=8)
    for q in (-1, 1):
        ball(BRAS(), C2, (q * .12, 0, .20), (.075, .075, .055))
        cyl(BRAS(), C2, (q * .10, 0, -.19), .012, .08, n=10)
    HM = ball(BRAS(), C2, (0, 0, .25), .025)
    z = B0.ziad()
    n, m = 60, 24
    X, V_ = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, m))
    BL = K.mesh("blk", np.zeros((n * m, 3)), OK.grid(n, m), K.pbr("f_bkt", (.60, .33, .055), .95, bump=.9, bscale=30), None)
    BL.modifiers.new("s", "SOLIDIFY").thickness = .035
    BZ = Blaze(.62)
    CA = K.tube("can", [(0, 0, 0)] * 6, .018, O.WOOD(0), None)
    HT = K.empty("hat", (0, 0, 0))
    V.lathe("hat", [(.17, 0), (.165, .012), (.10, .015), (.095, .10), (.06, .13), (0, .135)], LEATHER(), HT, n=50)
    b = burghi()
    FG = K.empty("flg", (0, 0, 0))
    cyl(O.WOOD(1), FG, (0, 0, .25), .018, .75, n=12)
    X1, V1 = np.meshgrid(np.linspace(0, 1, 7), np.linspace(0, 1, 5))
    CQ = [K.mesh("chq", np.zeros((35, 3)), [f for j, f in enumerate(OK.grid(7, 5)) if (j % 6 + j // 6) % 2 == k], (INK(), IVOR())[k], FG, smooth=False) for k in (0, 1)]
    keylight(1.4, (0, 1.9, 1.7))

    def anim(t, lt, u):
        rg = math.sin(60 * lt) * (u < .55) * (1 if (1.3 * lt) % 1 < .65 else 0)
        C2.rotation_euler = (0, .09 * rg, 0)
        C2.location.z = .80 + .03 * abs(rg)
        HM.location.x = .08 * rg
        cr = .9 * u + .02 * math.sin(2 * PI * 5 * u)
        zx = lerp(-1.05, -.15, cr)
        hp = .10 * abs(math.sin(PI * 5 * u))
        z.location, z.rotation_euler = (zx - 1.30, 5.75, .30 + .3 * hp), (0, 1.40, 0)
        zi(T, t, z, (.30, -.32, 1.72 + .10 * math.sin(10 * PI * u), -1.2, .2), (-.24, -.30, 1.66 - .10 * math.sin(10 * PI * u), -1.2, .2), 1, yaw=0, pitch=-.35, brows=-.2, blink=.05 if u < .62 else 9)
        xs = zx - 1.75 + 1.65 * X
        yy = 5.80 + .42 * V_
        zz = .30 + (.34 + hp * np.sin(PI * X)) * np.sqrt(np.clip(1 - (V_ * .95) ** 2, 0, 1)) - .20 * (np.abs(V_) > .9) + .02 * np.sin(9 * X + 4 * V_) - .30 * np.clip(.25 - X, 0, 1) * 2
        A.put(BL, np.stack([xs, yy, np.maximum(.03, zz)], -1).reshape(-1, 3))
        q = ease(seg(u, .10, .92))
        x = lerp(-3.4, 1.75, q)
        stp = abs(math.sin(PI * 9 * q))
        ti = ease(seg(u, .50, .56)) * (1 - ease(seg(u, .68, .74)))
        BZ.put((x, 4.75, .02 + .05 * stp), t, 1, (-.3 if ti > .2 else .5, .1), 1.0, lt - 1.5, .5, .1, .30, 0, ((.44, -.26, .46), (-.16 - .24 * ti, -.32, 1.08 + .10 * ti) if ti > 0 else (-.44, -.2, .46)), 1, .08, mood=.8)
        M_ = BZ.E.matrix_basis
        HT.location = (M_ @ Vector((.02, -.03, .90))).lerp(M_ @ Vector((-.40, -.32, 1.24)), ti)
        HT.rotation_euler = (0, -.5 * ti, 0)
        hd = M_ @ Vector((.46, -.26, .46))
        ft = Vector((hd.x + .12, hd.y, .02 + .08 * stp))
        A.pts(CA, [ft, ft.lerp(hd, .5), hd, hd + Vector((0, 0, .07)), hd + Vector((-.04, 0, .11)), hd + Vector((-.09, 0, .08))])
        wv = math.sin(9 * t)
        bu(T, t, lt, b, 2.35, 6.0, -.35, z=.02, look=(-.8, -.3), wide=1.3, brow=1.0, tilt=.05 * wv, arms=(1.7, 2.3 + .30 * wv), blink=lt - 2.5)
        FG.location, FG.rotation_euler = (1.84, 5.72, 1.28 + .10 * wv), (0, -.35 - .40 * wv, 0)
        for o in CQ:
            A.put(o, np.stack([-.62 * X1, .06 * np.sin(5 * X1 - 9 * t) * X1, .60 - .40 * V1], -1).reshape(-1, 3))
        dolly(ease(u), (-.65, .55, 1.15), (.45, .75, 1.35), (-.35, 6, .92), (.25, 6, 1.0), lerp(23, 24, u), (-.05, .05))
        return {}
    return anim


def s_stove(S, T):
    """People run from the smoke with suitcases and a cat basket: volcano! Ziad stays, knocks on the belly of the mountain: a stove door opens: glowing coal, a pan with eggs; the runners stop, one comes back with a plate."""
    P.air("gold52", 1.55)
    dunes(-.02, 139, (1.0, 26), (-18, 18), .08)
    MO, sm = _sleeper((.75, 10.6), 4.6, 3.6)
    DR = K.empty("sdr", (.18, 6.77, .06))
    fr = IRON()
    hb(fr, None, (.80, 7.45, .74), (.78, .72, .74), bevel=.06)
    hb(K.pbr("f_ovi", (.16, .070, .025), .8, bump=.4, bscale=12), None, (.80, 6.77, .74), (.60, .08, .56), bevel=.02)
    r = random.Random(5)
    for i in range(26):
        ball(K.pbr("f_ebl", (.26, .055, .010), .9, emit=(1, .26, .02), es=.55, bump=1.6, bscale=9) if i % 2 else K.pbr("f_col", (.020, .017, .013), .35, bump=1.4, bscale=9, coat=.5), None, (.80 + r.uniform(-.50, .50), 6.63, .30 + .14 * r.random()), r.uniform(.07, .12))
    FL = Flames([(.80 + .10 * i, 6.61, .38, .34 + .1 * (i % 2)) for i in range(-4, 5)], 74)
    LI = K.light("POINT", (.80, 6.1, .8), 0, (1, .5, .15), .2)
    hb(fr, DR, (.62, -.10, .68), (.62, .05, .58), bevel=.05)
    for i in range(4):
        hb(K.pbr("f_ovi", (.16, .070, .025), .8, bump=.4, bscale=12), DR, (.40 + .15 * i, -.155, .42), (.045, .01, .12), bevel=.01)
    K.tube("shd", [(1.06, -.15, .56), (1.06, -.26, .62), (1.06, -.26, .78), (1.06, -.15, .84)], .022, BRAS(), DR)
    PN = K.empty("pan", (.80, 6.23, .86))
    V.lathe("pan", [(0, 0), (.30, .005), (.36, .08), (.345, .08), (.29, .025), (0, .02)], fr, PN, n=60)
    cyl(O.WOOD(0), PN, (.60, 0, .07), .028, .52, (0, PI / 2, 0), n=16)
    for q in (-1, 1):
        ball(IVOR(), PN, (q * .12, -.02, .04), (.13, .12, .022))
        ball(MUST(), PN, (q * .12, -.03, .065), (.05, .05, .035))
    RU = [folk(k_, (0, 0, 0), 0, .84) for k_ in ("clerk2", "lady", "expert1", "mason")]
    SC = []
    for i in range(4):
        E = K.empty("sui", (0, 0, 0))
        c = (LEATHER(), S0.TOM(), PETR(), MUST())[i]
        hb(c, E, (0, 0, -.17), (.20, .08, .14), bevel=.04)
        K.tube("sui", [(-.06, 0, -.03), (0, 0, .02), (.06, 0, -.03)], .014, c, E)
        SC.append(E)
    PL_ = V.lathe("pla", [(0, 0), (.13, .005), (.19, .03), (.185, .04), (.12, .018), (0, .015)], IVOR(), None, n=50)
    z = B0.ziad()
    keylight(1.45, (0, 1.9, 1.8))

    def anim(t, lt, u):
        sm(t, 1.0)
        op = ease(seg(u, .48, .58))
        MO.put(t, (-.4, -.5), .75 - .4 * op, 0)
        DR.rotation_euler = (0, 0, -2.0 * op)
        FL.put(t, .2 + .8 * op)
        LI.data.energy = 90 * op * (1 + .12 * math.sin(12 * t))
        PN.location = (.80, 6.57 - .40 * op, .86) if op > .1 else (0, 0, -30)
        PN.rotation_euler = (.30, 0, 0)
        for i, f in enumerate(RU):
            q = seg(u, .0, .40)
            x = 2.2 - 1.15 * i - 5.2 * q * (1 + .12 * i)
            rn = q < 1 and u < .40
            back = ease(seg(u, .62, .84)) if i == 0 else 0
            if u >= .40:
                x = max(x, -3.4 - .5 * i)
                x = lerp(x, -.55, back)
            mv = rn or 0 < back < 1
            st = 12 * lt + 1.3 * i
            f.R.location, f.R.rotation_euler = (x, 4.95 + .22 * (i % 2), .02 + .10 * abs(math.sin(st)) * mv), (0, .10 * (-1 if rn else 1) * mv, -1.0 if u < .42 else .7)
            f.pose(t, look=(.2, 0), wide=1.5 if rn else 1.0, brow=1.1, talk=.9 * rn, blink=lt - 1.0 - .3 * i, a=(.40, -.20, 1.20 + .1 * math.sin(st)) if rn else (.34, -.36, .84), b=(-.42, -.10, .62))
            M_ = Matrix.Translation(f.R.location) @ f.R.rotation_euler.to_matrix().to_4x4() @ Matrix.Scale(.84, 4)
            SC[i].location = M_ @ Vector((-.42, -.10, .60))
            SC[i].rotation_euler = (0, .4 * math.sin(st) * mv, f.R.rotation_euler.z)
            if i == 0:
                PL_.location = M_ @ Vector((.34, -.44, .90)) if back > 0 else (0, 0, -30)
        z.location = (-.62, 5.85, .02)
        kn = seg(u, .36, .47)
        ho = ease(seg(u, .60, .70))
        h1 = Vector((.62, .34 - .10 * abs(math.sin(PI * 3 * kn)), 1.12)) if .30 < u < .48 else Vector((.30, -.19, .98))
        if .24 < u <= .30:
            h1 = Vector((.30, -.19, .98)).lerp(Vector((.62, .34, 1.12)), ease(seg(u, .24, .30)))
        if u >= .48:
            h1 = Vector((.62, .34, 1.12)).lerp(Vector((.58, -.16, 1.18)), ho)
        zi(T, t, z, (h1.x, h1.y, h1.z, .4, .4), (-.30, -.19, .98, 1.05, .35), 1, yaw=(-.5 * (u < .24) + .55 * (.28 < u < .5) + .0), pitch=.05, brows=1.0, blink=lt - 2.1)
        dolly(ease(u), (.65, .25, 1.15), (-.15, 1.75, 1.25), (-.10, 6.4, 1.25), (.10, 7, 1.0), lerp(22, 25, u), (.05, -.05))
        return {}
    return anim


def s_tea(S, T):
    """Evening: Burghi sits on top of the mountain by the smoke hole as if by a kitchen fire and holds a kettle over it; below on the left the hole with its flame, on the right the engine asleep; the kettle whistles, the mountain opens an eye: for me with sugar."""
    P.air("nite52", 1.85)
    stars(170, 140, (24, 44))
    MO, sm = _sleeper((.95, 11.4), 4.6, 3.5)
    PT = Pit((-2.6, 7.4), 1.25, .8, None, 30, lit=520, seed=3)
    FL = Flames(PT.spots(46, 9, .4, (.9, 1.8)), 75)
    BZ = Blaze(.75)
    b = burghi()
    KT = K.empty("ket", (0, 0, 0))
    V.lathe("ket", [(0, 0), (.20, 0), (.25, .05), (.25, .15), (.17, .27), (.08, .30), (0, .31)], COPP(), KT, n=60)
    ball(INK(), KT, (0, 0, .33), .03)
    K.tube("ket", [(-.20, 0, .12), (-.33, 0, .20), (-.38, 0, .30)], .035, COPP(), KT, [1.2, .9, .7])
    K.tube("ket", [(-.17, 0, .25), (-.10, 0, .46), (.10, 0, .46), (.17, 0, .25)], .018, INK(), KT)
    sm2 = K.pbr("f_stm", (.62, .54, .38), 1., bump=.5, bscale=3, sss=.2)
    SM = [(ball(sm2, None, (0, 0, -30), .1), i / 12, (i * .618) % 1) for i in range(12)]
    CPS = []
    for i in range(2):
        E = K.empty("cup", (0, 0, 0))
        V.lathe("cup", [(0, 0), (.07, 0), (.10, .07), (.11, .15), (.10, .15), (.09, .07), (0, .03)], IVOR(), E, n=40)
        CPS.append(E)
    GL = K.light("POINT", (.95, 9.6, 3.9), 70, (1, .50, .16), .2)
    keylight(1.3, (0, 1.9, 2.2))

    def anim(t, lt, u):
        sm(t, .55)
        PT.light(t)
        FL.put(t)
        wh = seg(u, .40, .46) * (1 - seg(u, .78, .84))
        ey = ease(seg(u, .52, .62))
        MO.put(t, (.0, .5 * ey), 1 - .75 * ey, .5 * abs(math.sin(7 * t)) * (.62 < u < .82), 1.1)
        GL.data.energy = 70 * (1 + .15 * math.sin(9 * t))
        top = Vector(MO.top)
        bx, by, bz = top.x - 1.0, top.y - .9, 2.62
        b.scale = (1.05,) * 3
        bu(T, t, lt, b, bx, by, .45, z=bz, look=(.7, -.1) if u < .60 else (.4, -.9), wide=1.25 + .3 * ey, brow=1.0, tilt=.05 * math.sin(2.4 * t), arms=(2.15, 1.75), blink=lt - 2.6)
        kp = Vector((bx + .72, by - .36, bz + 1.02 + .02 * math.sin(40 * t) * wh))
        KT.location, KT.rotation_euler = kp, (0, .05 * math.sin(50 * t) * wh, 0)
        for o, p, c in SM:
            e = (1.5 * t + p) % 1
            o.location = kp + Vector((-.38 - .75 * e, 0, .32 + .55 * e + .1 * (c - .5))) if wh > .3 else (0, 0, -30)
            o.scale = (.02 + .11 * math.sin(PI * e),) * 3
        BZ.put((-2.55, 7.1, -.40 + .10 * math.sin(3 * t)), t, 1, (.7, .7), 1.1, lt - 1.7, .7, .1, .2, 0, ((.46, -.3, .75), (-.46, -.2, .6)), 1, 0, mood=.7)
        CPS[0].location = BZ.E.matrix_basis @ Vector((.48, -.34, .80))
        CPS[1].location = (bx - .52, by - .30, bz + .02)
        dolly(ease(u), (-.75, .15, 1.35), (.15, 1.10, 2.35), (-.55, 8, 1.75), (.05, 9, 2.45), lerp(24, 25, u), (-.05, .05))
        return {}
    return anim
