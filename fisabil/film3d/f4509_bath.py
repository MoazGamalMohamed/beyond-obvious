"""FILM 45, scene 9: the bath story.

Lines: 0 B and there is a story about a bath tub... I heard it from a spy! | 1 Z one man tells it... perhaps he decorated it a little! | 2 B the prime minister is bathing... and somebody knocks! | 3 Z an important man comes in... and throws a cube into the hot water! | 4 B into his tub?! where are manners?! | 5 Z then they waited... and waited... | 6 B and it did not melt! it is swimming with the duck! | 7 Z so the prime minister loved the idea! | 8 B and I want a towel!"""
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
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "99% Invisible"), (3, 3, "99% Invisible"), (7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_spy)), dict(t0=w(1) - .3, f=live(s_tale)), dict(t0=w(2) - .3, f=live(s_bath)), dict(t0=w(3) - .3, f=live(s_throw)),
            dict(t0=w(4) - .3, f=live(s_manners)), dict(t0=w(5) - .3, f=live(s_wait)), dict(t0=w(6) - .3, f=live(s_swim)), dict(t0=w(7) - .3, f=live(s_love)),
            dict(t0=w(8) - .3, f=live(s_towel))]


def _bathroom():
    """Tiles, a round window, a brass boiler, a plant. Floor at 0."""
    for i in range(12):
        for j in range(8):
            hb(CREAM() if (i + j) % 2 else PETR(), None, (-3.3 + .6 * i, 1.6 + .6 * j, -.03), (.30, .30, .03), bevel=0)
    hb(K.pbr("i_til", (.075, .27, .20), .25, coat=.6), None, (0, 6.0, 1.7), (4.5, .05, 2.3), bevel=0)
    for i in range(18):
        for j in range(5):
            hb(K.pbr("i_ti2", (.10, .34, .26), .2, coat=.8), None, (-3.4 + .4 * i, 5.94, .20 + .4 * j), (.188, .02, .188), bevel=.012)
    hb(MUST(), None, (0, 5.93, 2.12), (4.5, .03, .05), bevel=.01)
    ring(O.BRASS(), None, (1.45, 5.92, 2.75), .42, .05, (PI / 2, 0, 0))
    cyl(K.pbr("i_sky", (.22, .42, .36), .9), None, (1.45, 5.95, 2.75), .42, .02, (PI / 2, 0, 0), n=60)
    cyl(O.BRASS(), None, (-2.3, 5.3, 1.7), .30, 1.6, n=50)
    ball(O.BRASS(), None, (-2.3, 5.3, 2.5), (.30, .30, .14))


class Tub:
    """A white tub on lion's feet, full of hot water and foam. put(t, k) k = how much foam. Water at z .78; the man sits on the left, faces us half."""

    def __init__(self, loc=(0, 3.9, 0), man=True, foam=46):
        self.E = E = K.empty("tub", loc)
        n, k = 70, 9
        a = np.linspace(0, 2 * PI, n)
        prof = [(.62, .16), (.80, .20), (.93, .36), (.98, .60), (1., .84), (1.05, .88), (1.05, .91), (.98, .90), (.94, .62)]
        ex = np.cos(a) * 1.05, np.sin(a) * .48
        o = K.mesh("tub", np.concatenate([np.stack([ex[0] * q, ex[1] * q, 0 * a + z_ + .10 * np.maximum(0, np.abs(np.cos(a)) - .5) * (z_ > .8)], -1) for q, z_ in prof]), OK.grid(n, k), K.pbr("i_enm", (.80, .78, .64), .12, coat=1.), E)
        for x in (-.62, .62):
            for y in (-.24, .24):
                K.tube("tub", [(x, y, .22), (x * 1.12, y * 1.25, .12), (x * 1.06, y * 1.3, .03)], .05, O.BRASS(), E, [1.2, .8, 1.3])
        K.mesh("wat", np.concatenate([np.stack([ex[0] * .95, ex[1] * .95, 0 * a + .78], -1), [[0, 0, .78]]]), [(i, i + 1, n) for i in range(n - 1)], K.pbr("i_bwt", (.05, .34, .27), .04, coat=1.), E)
        r = random.Random(4)
        fm = K.pbr("i_foa", (.86, .88, .74), .6, sss=.4)
        self.F = [(ball(fm, E, (0, 0, 0), 1), .93 * math.cos(b), .40 * math.sin(b), s, r.uniform(0, 6)) for b, s in ((r.uniform(0, 2 * PI), r.uniform(.07, .16)) for _ in range(foam))]
        r2 = random.Random(9)
        self.F = [(o_, x * q, y * q, s, p) for (o_, x, y, s, p) in self.F for q in (math.sqrt(r2.random()),)]
        self.m = None
        if man:
            f = self.m = Z.folk("curator", (0, 0, 0), 0, .98)
            f.R.parent = E
            for i in range(12):                                                               # foam round his neck and shoulders
                b = i * PI / 6
                ball(fm, E, (-.42 + .30 * math.cos(b), .02 + .24 * math.sin(b), .90), (.15, .14, .12))
            V.lathe("bow", [(.33, .0), (.36, .02), (.335, .05), (.255, .03), (.25, .16), (.19, .24), (0, .26)], INK(), f.H, n=60).location = (0, .02, .20)
        self.D = D = K.empty("duk", (0, 0, 0), E)
        ball(MUST(), D, (0, 0, .05), (.10, .14, .08))
        ball(MUST(), D, (0, -.09, .17), .068)
        ball(MUST(), D, (0, .13, .10), (.04, .06, .04), (.6, 0, 0))
        ball(S0.TOM(), D, (0, -.165, .16), (.034, .045, .014))
        for q in (-1, 1):
            ball(INK(), D, (q * .035, -.140, .195), .013)
        self.S = Puffs(12, (.78, .84, .68), .16)

    def put(self, t, look=(0, 0), wide=1., brow=.4, a=(.46, -.34, 1.18), b=(-.40, -.34, 1.12), duck=(.35, -.18), yaw=0., nod=0., blink=9., talk=0., foam=1., dy=0., tilt=0.):
        l = self.E.location
        for o, x, y, s, p in self.F:
            q = s * foam
            o.location, o.scale = (x, y, .80 + .012 * math.sin(2 * t + p)), (q + .001, q * .9 + .001, q * .7 + .001)
        if self.m:
            a, b = (a[0] * .8, a[1], a[2] - .30), (b[0] * .8, b[1], b[2] - .30)
            self.m.R.location, self.m.R.rotation_euler = (-.42, .05, .08 + dy), (0, 0, .25)
            self.m.pose(t, look=look, wide=wide, brow=brow, yaw=yaw, nod=nod, tilt=tilt, lean=0, talk=talk, blink=blink, a=a, b=b, bob=.004)
        self.D.location, self.D.rotation_euler = (duck[0], duck[1], .80 + .012 * math.sin(2.4 * t)), (.06 * math.sin(2 * t), .08 * math.sin(2.4 * t), duck[2] if len(duck) > 2 else -.5)
        self.S.put(t, (l[0] + .2, l[1], l[2] + 1.0), (.03, 0, .32), .11)


def s_spy(S, T):
    """A bench in the fog: a big newspaper with two holes, eyes in it; beside it Burghi with an ear trumpet through a second newspaper; the papers move closer to each other; a pigeon with sun glasses takes notes."""
    P.air("noir45", 1.25)
    hb(K.pbr("i_wet", (.050, .045, .034), .12, bump=1.6, bscale=8, coat=1., kind="voronoi"), None, (0, 6, -.05), (5, 9, .05), bevel=0)
    hb(BRICK(), None, (0, 6.4, 1.7), (4.5, .06, 2.1), bevel=0)
    for i in range(4):
        hb(O.WOOD(1), None, (0, 3.75 + .14 * i, .50), (1.45, .06, .025), bevel=.01)
        hb(O.WOOD(1), None, (0, 4.28, .72 + .15 * i), (1.45, .02, .06), bevel=.01)
    for q in (-1, 1):
        K.tube("ben", [(q * 1.3, 3.75, 0), (q * 1.3, 3.8, .48), (q * 1.3, 4.3, .5), (q * 1.3, 4.36, 1.25)], .035, INK(), None)
    f = Z.folk("captain", (0, 0, 0), 0, .84)
    hat(f.H, (0, .02, .22), .82)
    r = random.Random(4)

    def paper():
        E = K.empty("npp", (0, 0, 0))
        for q in (-1, 1):
            p = hb(CREAM(), E, (q * .27, -.05, 0), (.28, .006, .36), (0, 0, q * .22), 0)
            for i in range(11):
                if i in (3, 4) :
                    continue
                for j in range(2):
                    hb(INK(), E, (q * (.15 + .22 * j), -.034 - .058 * (1 - .0) + .049 * (1 - j) * .9 - .008, .28 - .055 * i), (.085, .003, .009 if i else .022), (0, 0, q * .22), 0)
        for q in (-1, 1):
            cyl(INK(), E, (q * .095, -.036, .10), .062, .008, (PI / 2, 0, 0), n=30)
        return E, Eyes(E, (0, -.030, .10), .55)
    N1, y1 = paper()
    N2, y2 = paper()
    b, ts = agent()
    PG = K.empty("pig", (.05, 2.75, 0))
    gm = K.pbr("i_pig", (.20, .24, .19), .6)
    ball(gm, PG, (0, 0, .16), (.10, .16, .11))
    ball(gm, PG, (0, -.12, .30), .065)
    K.prim("cone", "pbk", MUST(), PG, loc=(0, -.20, .29), rot=(PI / 2, 0, 0), radius1=.018, radius2=.002, depth=.06, vertices=12)
    for q in (-1, 1):
        ball(INK(), PG, (q * .036, -.172, .315), (.032, .012, .024))
        cyl(S0.TOM(), PG, (q * .04, 0, .03), .010, .07)
    PN = cyl(MUST(), None, (0, 0, 0), .010, .16)
    keylight(1.1, (0, 2.8, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .20, .80))
        x1, x2 = lerp(-.92, -.52, k), lerp(.92, .50, k)
        f.R.location, f.R.rotation_euler = (x1, 4.10, -.12), (0, 0, 0)
        f.pose(t, look=(.6, 0), wide=1., brow=.4, yaw=.15, nod=0, tilt=0, lean=0, talk=0, blink=lt - 1.4, a=(.36, -.46, 1.10), b=(-.36, -.46, 1.10), bob=0)
        dn = .30 * ease(seg(u, .84, .94))
        N1.location, N1.rotation_euler = (x1, 3.52, 1.26), (-.06, .02 * math.sin(2 * t), .05)
        y1.put(look=(lerp(0, .8, k), 0), wide=.95, blink=lt - .9, brow=0)
        bu(T, t, lt, b, x2, 4.05, -.1, z=.10, look=(-.6, 0), wide=1., brow=.8, tilt=0, arms=(1.6, 1.6), blink=lt - 1.6)
        ts.put(t, 0)
        N2.location, N2.rotation_euler = (x2, 3.46, 1.22 - dn), (-.06, .02 * math.sin(2 * t + 1), -.05)
        y2.put(look=(lerp(0, -.8, k), 0), wide=1.05, blink=lt - 2.0, brow=.5)
        s = math.sin(13 * t)
        PG.rotation_euler = (.10 * abs(s), 0, .4 * math.sin(1.5 * t))
        PN.location, PN.rotation_euler = (.17 + .01 * s, 2.62, .16), (.5, .4 + .1 * s, 0)
        dolly(u, (.55, -1.05, 1.15), (-.05, -.95, 1.20), (0, 3.9, 1.0), (0, 3.9, 1.0), 27, (.05, -.04))
        return {}
    return anim


def s_tale(S, T):
    """By the fire an old sea lord in an arm chair shows how big the fish was: his hands go apart, and between them the fish grows from sprat to whale; Ziad looks at it with one eyebrow and saws a slice off."""
    P.air("warm45", 1.15)
    hb(O.WOOD(1), None, (0, 4, -.05), (5, 3, .05), bevel=0)
    hb(TOBA(), None, (0, 6., 1.7), (5, .05, 2.2), bevel=0)
    hb(STONE(), None, (1.5, 5.8, .8), (.75, .25, .8), bevel=.04)
    hb(INK(), None, (1.5, 5.53, .55), (.48, .02, .42), bevel=.02)
    FM = [ball(glow("i_fl%d" % (i % 3), ((1, .34, .05), (1, .55, .12), (.9, .16, .02))[i % 3], 1.6), None, (0, 0, -9), 1) for i in range(12)]
    fl = K.light("POINT", (1.4, 5.0, .7), 60, (1, .45, .14), .3)
    fl.visible_glossy = False
    ball(S0.TOM(), None, (.15, 4.75, .95), (.62, .16, .70))
    ball(S0.TOM(), None, (.15, 4.4, .42), (.60, .42, .20))
    for q in (-1, 1):
        ball(S0.TOM(), None, (.15 + q * .60, 4.35, .60), (.13, .42, .15))
        cyl(O.WOOD(0), None, (.15 + q * .5, 4.1, .10), .04, .22)
    f = Z.folk("captain", (0, 0, 0), 0, .92)
    for j in range(4):
        cyl((O.BRASS(), PETR(), MUST())[j % 3], f.R, (.07 + .055 * j, -.25, 1.04), .022, .01, (PI / 2, 0, 0))
    FI = K.empty("fis", (0, 0, 0))
    fm = K.pbr("i_fsg", (.20, .42, .30), .25, coat=.7)
    ball(fm, FI, (0, 0, 0), (.5, .11, .17))
    ball(CREAM(), FI, (-.04, -.01, -.05), (.40, .105, .11))
    K.prim("cone", "fis", fm, FI, loc=(.58, 0, 0), rot=(0, -PI / 2, 0), radius1=.22, radius2=.02, depth=.26, vertices=20).scale = (1, .25, 1)
    ey = Eyes(FI, (-.33, -.105, .05), .5)
    z = D0.ziad()
    keylight(1.15, (0, 2.9, 1.3))

    def anim(t, lt, u):
        for i, o in enumerate(FM):
            g = (1.2 * t + i / 12) % 1
            o.location, o.scale = (1.5 + .3 * math.sin(2.1 * i) * (1 - .6 * g), 5.42, .20 + .55 * g), ((.11 * (1 - g) + .001),) * 3
        fl.data.energy = 60 + 14 * math.sin(15 * t) * math.sin(7 * t)
        st = [(0, .22), (.22, .40), (.42, .66), (.62, 1.02), (.80, 1.30)]
        w = .16
        for a, v in st:
            w = lerp(w, v, ease(seg(u, a, a + .08)))
        f.R.location, f.R.rotation_euler = (.15, 4.45, -.16), (0, 0, 0)
        f.pose(t, look=(-.3, .1), wide=1.1 + .2 * u, brow=.9, yaw=.05 * math.sin(3 * t), nod=0, tilt=.05 * math.sin(3 * t), lean=0, talk=.5 * abs(math.sin(8 * t)), blink=lt - 1.1, a=(min(.62, .5 * w + .06), -.42, 1.10), b=(-min(.62, .5 * w + .06), -.42, 1.10), bob=.01)
        FI.location, FI.scale = (.13, 3.85, 1.02 + .13 * w + .02 * math.sin(4 * t)), (w * .95,) * 3
        FI.rotation_euler = (0, .06 * math.sin(6 * t), .1 * math.sin(5 * t))
        ey.put(look=(.5, .2), wide=1.3, blink=lt - 1.6, brow=.8)
        z.location = (-1.05, 3.1, 0)
        k = ease(seg(u, .5, .6))
        zi(T, t, z, (lerp(.22, .30, k), lerp(-.30, -.32, k), lerp(1.02, 1.28, k), .1, .6), (-.30, -.19, .98, 1.05, .35), 1, yaw=.60, pitch=-.03, tilt=.10 * k, brows=1., blink=lt - .8)
        dolly(u, (-.35, -.95, 1.45), (.05, -1.35, 1.50), (-.15, 4.0, 1.10), (-.10, 4.0, 1.15), 27, (-.05, .04))
        return {}
    return anim


def s_bath(S, T):
    """The hall of steam: foam mountains, in them a round gentleman with a bowler hat paddles with a toy oar, sings, the duck conducts; knock knock knock: the door jumps in its frame; foam falls from his nose."""
    P.air("lake45", 1.05)
    _bathroom()
    tb = Tub((.10, 3.9, 0))
    DR = K.empty("dor", (-1.55, 5.85, 0))
    hb(O.WOOD(1), DR, (0, -.05, 1.0), (.46, .05, 1.0), bevel=.02)
    for zz in (.55, 1.45):
        hb(O.WOOD(2), DR, (0, -.105, zz), (.32, .015, .34), bevel=.02)
    ball(O.BRASS(), DR, (.36, -.14, .95), .05)
    OR = K.empty("oar", (0, 0, 0))
    cyl(O.WOOD(2), OR, (0, 0, 0), .016, .80)
    hb(O.WOOD(2), OR, (0, 0, -.46), (.06, .012, .12), bevel=.02)
    DN = [Ship(False, 0, True, "toy")]
    keylight(1.15, (0, 2.9, 1.3))

    def anim(t, lt, u):
        kn = 0
        for q in (.62, .69, .76):
            kn = max(kn, 1 - abs(u - q) / .025)
        kn = max(0, kn)
        k = ease(seg(u, .64, .70))
        s = math.sin(4.2 * t) * (1 - k)
        tb.put(t, look=(lerp(.3 * s, -.7, k), .2), wide=lerp(.7, 1.35, k), brow=lerp(.7, 1., k), a=(.48 + .08 * s, -.40, 1.20 + .06 * s), b=(-.30, -.42, 1.24 - .06 * s), duck=(.50, -.15, .8 + .5 * s), yaw=lerp(.1 * s, -.45, k), nod=-.08 * (1 - k), tilt=.10 * s, talk=(.6 * abs(math.sin(7 * t))) * (1 - k), blink=lt - 1.3)
        OR.location, OR.rotation_euler = (.12 + .10 * s, 3.42, 1.10 + .04 * s), (.25, .75 + .3 * s, 0)
        DR.location = (-1.55 + .02 * kn, 5.85 - .05 * kn, .03 * kn)
        DR.rotation_euler = (0, .02 * kn * math.sin(50 * t), 0)
        DN[0].put(t, (.72, 3.72, .72), .7, .055)
        dolly(u, (.45, -1.05, 1.55), (-.35, -.95, 1.60), (.10, 4.0, 1.12), (-.22, 4.2, 1.16), 26, (.05, -.05))
        return {}
    return anim


def s_throw(S, T):
    """In marches a tall officer, heels, salute, takes from the inner pocket a cube in a handkerchief, throws it in a high arc: plop: a crown of water; foam on the gentleman's hat and on the medals; the duck dives."""
    P.air("lake45", 1.05)
    _bathroom()
    tb = Tub((-.35, 3.9, 0))
    m = Z.folk("officer", (0, 0, 0), 0, .98)
    for j in range(4):
        cyl((O.BRASS(), S0.TOM(), MUST())[j % 3], m.R, (.07 + .055 * j, -.245, 1.02), .022, .01, (PI / 2, 0, 0))
    CU = block(None, (0, 0, 0), (.095, .095, .095), True)
    wm = K.pbr("i_bwt", (.05, .34, .27), .04, coat=1.)
    r = random.Random(5)
    SP = [(ball(wm if i % 3 else K.pbr("i_foa", (.86, .88, .74), .6, sss=.4), None, (0, 0, -9), r.uniform(.015, .05)), r.uniform(0, 2 * PI), r.uniform(.3, 1.2), r.uniform(1.8, 3.6)) for i in range(70)]
    FH = ball(K.pbr("i_foa", (.86, .88, .74), .6, sss=.4), tb.m.H, (.05, -.05, .50), (.13, .12, .08))
    keylight(1.15, (0, 2.9, 1.3))
    hit = .66

    def anim(t, lt, u):
        g = ease(seg(u, .02, .24))
        st = math.sin(12 * t) * (0 < g < 1)
        x = lerp(2.6, 1.15, g)
        sa = ease(seg(u, .24, .30)) * (1 - ease(seg(u, .36, .42)))
        th = ease(seg(u, .44, .50))
        go = seg(u, .50, .54)
        m.R.location, m.R.rotation_euler = (x, 4.25, .03 * abs(st)), (0, 0, lerp(-1.2, -.55, g))
        hb_ = Vector((lerp(lerp(.24, .16, sa), lerp(-.10, .42, go), th), -.36, lerp(lerp(.95, 1.62, sa), lerp(1.12, 1.55, go), th)))
        m.pose(t, look=(-.5, -.1), wide=1.1, brow=.5, yaw=-.35, nod=0, tilt=0, lean=.05 * go, talk=0, blink=lt - 1.2, a=tuple(hb_), b=(-.28, -.18, .85), bob=0)
        p0, p1 = Vector((.98, 3.72, 1.55)), Vector((.05, 3.72, .80))
        f = seg(u, .52, hit)
        d = max(0, u - hit) * lt / max(u, 1e-6)
        CU.location = p0.lerp(p1, f) + Vector((0, 0, 3.4 * f * (1 - f))) if 0 < f < 1 else ((0, 0, -9) if f <= 0 else p1 + Vector((0, 0, .02 - .12 * math.exp(-3 * d) * math.cos(9 * d))))
        CU.rotation_euler = (7 * f, 5 * f, 0)
        for o, a, v, w in SP:
            zz = .80 + w * d - 4.9 * d * d
            o.location = (p1.x + .12 * math.cos(a) + v * d * math.cos(a), p1.y + .10 * math.sin(a) + .6 * v * d * math.sin(a), zz) if d > 0 and zz > (.8 if v < .6 else .03) else (0, 0, -9)
        k = seg(u, .20, .26)
        e = seg(u, hit, hit + .04)
        tb.put(t, look=(lerp(0, .7, k), .1 - .5 * e), wide=lerp(1., 1.6, e), brow=lerp(.4, 1.1, max(k, e)), duck=(.62 + .5 * d if e < 1 else .80, -.10, -.5), yaw=.45 * k, a=(.40, -.40, 1.12 + .25 * e), b=(-.42, -.36, 1.12 + .25 * e), blink=lt - .9 if e <= 0 else 9)
        FH.scale = tuple(v * (e + .001) for v in (.13, .12, .08))
        dolly(u, (.65, -1.05, 1.50), (.05, -.95, 1.45), (.45, 4.0, 1.18), (.02, 4.0, 1.02), 26, (.05, -.05))
        return {}
    return anim


def s_manners(S, T):
    """A shower curtain with ducks jerks aside: Burghi, bath cap, brush in his claw, one claw before his eyes, peeps through it; scolds with the brush; the curtain rings come off one by one; it falls on him."""
    P.air("lake45", 1.1)
    _bathroom()
    K.tube("rod", [(-1.4, 3.9, 2.42), (1.4, 3.9, 2.42)], .02, O.BRASS(), None)
    n, k = 70, 14
    CU = K.mesh("cur", np.zeros((n * k, 3)), OK.grid(n, k), S0.TOM(), None)
    RG = [ring(O.BRASS(), None, (0, 3.9, 2.42), .035, .007, (0, PI / 2, 0)) for _ in range(9)]
    DK = [cyl(MUST(), None, (0, 0, -9), .075, .008, (PI / 2, 0, 0), n=24) for _ in range(12)]
    b, ts = agent(hat_=False, coat=False)
    H_ = bpy.data.objects["b_head"]
    V.lathe("cpb", [(.37, .0), (.40, .03), (.36, .06), (.38, .20), (.26, .34), (0, .40)], CREAM(), H_, n=60).location = (0, .04, .16)
    for i in range(14):
        a = i * PI / 7
        ball(MUST(), H_, (.33 * math.cos(a), .04 + .33 * math.sin(a), .33), .03)
    BR = K.empty("brs", (0, 0, 0))
    cyl(O.WOOD(1), BR, (0, 0, -.12), .018, .44)
    hb(O.WOOD(1), BR, (0, 0, .15), (.055, .03, .10), bevel=.02)
    hb(CREAM(), BR, (0, -.05, .15), (.045, .03, .09), bevel=.01)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        o_ = ease(seg(u, .04, .14))
        dr = [seg(u, .62 + .03 * i, .66 + .03 * i) for i in range(9)]
        x = np.linspace(0, 1, n)
        xx = lerp(-1.2, .45, o_) + (1.2 - lerp(-1.2, .45, o_)) * x
        fall = np.interp(x, np.linspace(0, 1, 9), [ease(d) for d in dr[::-1]])
        P_ = []
        for j in range(k):
            zz = 2.36 - (2.25 * j / (k - 1))
            sg = zz - fall * (1.05 * (1 - j / (k - 1)))
            P_.append(np.stack([xx, 3.9 - .30 * fall + .055 * np.sin(44 * x + .4 * j) * (.6 + .4 * o_), np.maximum(.03, sg)], -1))
        P_ = np.concatenate(P_)
        A.put(CU, P_)
        for i, o in enumerate(RG):
            f = i / 8
            q = dr[8 - i]
            o.location = (float(np.interp(f, x, xx)) + .4 * q, 3.9, max(.04, 2.42 - 2.4 * q * q))
        for i, o in enumerate(DK):
            a, j = (i % 4) * 17 + 9, 3 + 4 * (i // 4)
            p = P_[j * n + a]
            o.location = (p[0], p[1] - .06, p[2])
        w = math.sin(10 * t) * (.24 < u < .62)
        bu(T, t, lt, b, -.35, 3.35, .05, look=(.4, -.2), wide=1.1, brow=-.8, tilt=.05 * w, arms=(1.75 + .30 * w, 2.05), blink=lt - 1.)
        ts.put(t, .3)
        BR.location, BR.rotation_euler = (.12, 3.0, 1.30 + .08 * w), (0, .3 + .35 * w, 0)
        dolly(u, (.25, -.75, 1.45), (-.15, -.65, 1.40), (.0, 3.6, 1.20), (-.05, 3.6, 1.18), 27, (.05, -.05))
        return {}
    return anim


def s_wait(S, T):
    """Waiting: the hands of the clock fly; the light in the round window goes from morning to evening; both men stare into the water, chins on fists, exactly alike; a spider spans a thread from the bowler to the officer's nose; the duck snores."""
    P.air("lake45", 1.0)
    _bathroom()
    tb = Tub((-.25, 3.9, 0))
    m = Z.folk("officer", (0, 0, 0), 0, .98)
    CU = block(None, (0, 0, 0), (.095, .095, .095), True)
    CK = K.empty("clk", (-.55, 5.88, 2.62))
    cyl(O.WOOD(1), CK, (0, 0, 0), .42, .06, (PI / 2, 0, 0), n=60)
    cyl(CREAM(), CK, (0, -.04, 0), .36, .02, (PI / 2, 0, 0), n=60)
    for i in range(12):
        ball(INK(), CK, (.30 * math.sin(i * PI / 6), -.055, .30 * math.cos(i * PI / 6)), .014)
    HA = [K.empty("hnd", (0, -.06 - .01 * i, 0), CK) for i in range(2)]
    hb(INK(), HA[0], (0, 0, .13), (.012, .004, .13), bevel=0)
    hb(S0.TOM(), HA[1], (0, 0, .09), (.016, .004, .09), bevel=0)
    SUN = ball(glow("i_sun9", (1, .62, .22), 1.2), None, (0, 0, -9), (.10, .02, .10))
    WB = K.tube("web", [(0, 0, 0)] * 8, .004, CREAM(), None)
    SPD = K.empty("spd", (0, 0, 0))
    ball(INK(), SPD, (0, 0, 0), .035)
    for i in range(6):
        q = 1 if i % 2 else -1
        K.tube("spd", [(0, 0, 0), (q * .05, 0, .03 + .012 * (i // 2)), (q * .08, 0, -.02 + .02 * (i // 2))], .004, INK(), SPD)
    ZZ = [ball(CREAM(), None, (0, 0, -9), .03) for _ in range(3)]
    keylight(1.1, (0, 2.9, 1.3))

    def anim(t, lt, u):
        HA[0].rotation_euler, HA[1].rotation_euler = (0, 34 * u, 0), (0, 34 * u / 12, 0)
        SUN.location = (1.15 + .60 * u, 5.90, 2.62 + .26 * math.sin(PI * u))
        bl = lt - .7 if u < .3 else (lt * 2) % 3 - .5
        tb.put(t, look=(.45, -.6), wide=.75, brow=-.2, nod=.22, yaw=.25, a=(.20, -.34, 1.30), b=(-.40, -.34, 1.02), duck=(.62, -.18, -1.2), blink=bl, foam=lerp(1, .45, u), tilt=.05)
        m.R.location, m.R.rotation_euler = (.98, 4.15, -.22), (0, 0, -.75)
        m.pose(t, look=(-.3, -.7), wide=.75, brow=-.2, yaw=-.10, nod=.24, tilt=-.05, lean=.08, talk=0, blink=bl - .1, a=(.26, -.3, .95), b=(-.12, -.36, 1.30), bob=0)
        CU.location, CU.rotation_euler = (.28 + .03 * math.sin(.9 * t), 3.70, .82), (.05 * math.sin(1.3 * t), .06 * math.sin(1.1 * t), .6 * u)
        a, b_ = Vector((-.48, 3.72, 1.58)), Vector((.72, 3.78, 1.32))
        k = ease(seg(u, .25, .85))
        A.pts(WB, [a.lerp(a.lerp(b_, k), i / 7) + Vector((0, 0, -.10 * math.sin(PI * i / 7) * k)) for i in range(8)])
        SPD.location = a.lerp(b_, k) + Vector((0, -.01, -.02)) if u > .22 else (0, 0, -9)
        for i, o in enumerate(ZZ):
            f = (.6 * t + i / 3) % 1
            o.location, o.scale = (.42 + .15 * f, 3.62, 1.02 + .45 * f), (.4 + f,) * 3
        dolly(u, (.25, -.85, 1.65), (.10, -1.05, 1.60), (.18, 4.2, 1.35), (.18, 4.2, 1.32), 27, (.03, -.03))
        return {}
    return anim


def s_swim(S, T):
    """At the level of the water: the cube lies on its back in sun glasses with a tiny umbrella; the duck pulls it on a thread; a race round the island of the gentleman's big toe; the thermometer in the water is coral to the top."""
    P.air("lake45", 1.15)
    n = 70
    x, y = np.meshgrid(np.linspace(-3.6, 3.6, n), np.linspace(1.2, 6., 50))
    W_ = K.mesh("wat", np.zeros((n * 50, 3)), OK.grid(n, 50), K.pbr("i_bwt", (.05, .34, .27), .04, coat=1.), None)
    hb(K.pbr("i_enm", (.80, .78, .64), .12, coat=1.), None, (0, 6.4, .7), (5, .3, .85), bevel=.2)
    fm = K.pbr("i_foa", (.86, .88, .74), .6, sss=.4)
    r = random.Random(3)
    FO = [(ball(fm, None, (0, 0, 0), 1), r.uniform(-3, 3), r.uniform(4.9, 6.), r.uniform(.16, .5)) for _ in range(36)]
    sk = K.pbr("i_toe", (.66, .41, .27), .5, sss=.3)
    TO = K.empty("toe", (.95, 4.4, 0))
    for i, (dx, s) in enumerate(((0, .20), (.34, .14), (.60, .125), (.82, .115), (1.02, .10))):
        K.tube("toe", [(dx, 0, -.5), (dx, 0, .28 - .05 * i)], s, sk, TO, [1, 1])
        ball(sk, TO, (dx, 0, .30 - .05 * i), (s * 1.02, s, s * 1.1))
        ball(CREAM(), TO, (dx, -s * .78, .34 - .05 * i), (s * .62, s * .30, s * .62))
    CU = K.empty("cub", (0, 0, 0))
    block(CU, (0, 0, .16), (.30, .28, .26), True)
    for q in (-1, 1):
        ball(INK(), CU, (q * .12, -.29, .25), (.105, .03, .075))
    hb(INK(), CU, (0, -.295, .27), (.30, .012, .014), bevel=0)
    K.tube("smi", [(-.12, -.288, .08), (0, -.296, .02), (.12, -.288, .08)], .013, INK(), CU)
    UB = K.empty("umb", (.16, 0, .42), CU)
    V.lathe("umb", [(.30, .32), (.16, .42), (0, .47)], MUST(), UB, n=12)
    cyl(O.WOOD(2), UB, (0, 0, .20), .010, .5)
    DK = K.empty("duk", (0, 0, 0))
    DK.scale = (2.3,) * 3
    ball(MUST(), DK, (0, 0, .05), (.10, .14, .08))
    ball(MUST(), DK, (0, -.09, .17), .068)
    ball(MUST(), DK, (0, .13, .10), (.04, .06, .04), (.6, 0, 0))
    ball(S0.TOM(), DK, (0, -.165, .16), (.034, .045, .014))
    for q in (-1, 1):
        ball(INK(), DK, (q * .035, -.140, .195), .013)
    ST = K.tube("str", [(0, 0, 0)] * 8, .010, S0.TOM(), None)
    TH = K.empty("thm", (-1.75, 4.5, 0))
    cyl(O.WOOD(2), TH, (0, 0, .5), .10, 1.4, n=40)
    cyl(S0.TOM(), TH, (0, -.095, .60), .028, .9)
    for i in range(7):
        hb(INK(), TH, (.055, -.092, .25 + .12 * i), (.03, .006, .006), bevel=0)
    b, ts = agent(hat_=False, coat=False)
    keylight(1.15, (0, 3., 1.1))

    def H(px, py, t):
        return .035 * np.sin(2.6 * px + 2.1 * t) + .03 * np.sin(2.1 * py - 1.7 * t + 1.)

    def anim(t, lt, u):
        A.put(W_, np.stack([x, y, H(x, y, t)], -1).reshape(-1, 3))
        for o, a, c, s in FO:
            o.location, o.scale = (a, c, H(a, c, t) + .1 * s), (s, s * .8, s * .65)

        def pos(q):
            an = -.6 - 4.6 * q
            return Vector((.05 + 1.30 * math.cos(an) * .75, 3.75 + .85 * math.sin(an), 0)), an
        p, an = pos(u)
        q_, a2 = pos(max(-.2, u - .16))
        yaw = an - PI / 2 + PI / 2
        d = pos(u + .01)[0] - p
        DK.location, DK.rotation_euler = (p.x, p.y, float(H(p.x, p.y, t))), (.08 * math.sin(3 * t), .1 * math.sin(2.6 * t), math.atan2(d.x, -d.y))
        CU.location, CU.rotation_euler = (q_.x, q_.y, float(H(q_.x, q_.y, t))), (.08 * math.sin(2.3 * t) - .12, .09 * math.sin(2 * t), .3 * math.sin(1.1 * t))
        m0, m1 = p + Vector((0, 0, .22)), q_ + Vector((0, 0, .22))
        A.pts(ST, [m0.lerp(m1, i / 7) + Vector((0, 0, -.10 * math.sin(PI * i / 7))) for i in range(8)])
        TH.rotation_euler = (0, .10 * math.sin(1.4 * t), 0)
        TO.location.z = .06 * math.sin(3 * t)
        bu(T, t, lt, b, -.95, 5.35, .35, z=-.35, look=(.4, -.3), wide=1.35, brow=1., tilt=.06 * math.sin(3 * t), arms=(2.2 + .3 * math.sin(9 * t), 2.2 - .3 * math.sin(9 * t)), blink=lt - 1.)
        ts.put(t, 0)
        dolly(u, (.55, -.75, .95), (-.15, -.95, 1.10), (.05, 4.0, .48), (.0, 4.0, .52), 26, (.08, -.06))
        return {}
    return anim


def s_love(S, T):
    """The gentleman stands... sits up, foam epaulettes, folds a paper hat for the cube, salutes it with the oar; fountain from the taps, foam balls fly like cannon salutes; Ziad and the officer clap in rhythm."""
    P.air("lake45", 1.15)
    _bathroom()
    tb = Tub((-.05, 3.9, 0))
    m = Z.folk("officer", (0, 0, 0), 0, .92)
    CU = K.empty("cub", (0, 0, 0))
    block(CU, (0, 0, 0), (.12, .12, .12), True)
    ey = Eyes(CU, (0, -.13, .02), .48)
    PH = K.empty("pht", (0, 0, 0))
    for q in (-1, 1):
        K.mesh("pht", np.array([(-.17, q * .02, 0), (.17, q * .02, 0), (0, 0, .17)]), [(0, 1, 2) if q < 0 else (0, 2, 1)], CREAM(), PH)
        hb(CREAM(), PH, (0, q * .035, .025), (.18, .006, .03), bevel=0)
    fm = K.pbr("i_foa", (.86, .88, .74), .6, sss=.4)
    r = random.Random(5)
    FB = [(ball(fm, None, (0, 0, -9), 1), r.uniform(-1.3, 1.3), r.uniform(2.6, 3.9), r.uniform(.05, .13), i / 26, r.uniform(-.5, .4)) for i in range(26)]
    z = D0.ziad()
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        g = ease(seg(u, .20, .34))
        s = math.sin(8 * t)
        tb.put(t, look=(.4, -.3 + .4 * g), wide=1.25, brow=1., a=(lerp(.42, .28, g), -.42, lerp(1.15, 1.62, g) + .02 * s), b=(-.42, -.40, 1.20 + .08 * abs(s)), duck=(.68, -.16, -.9 + .3 * s), yaw=.15, tilt=.05 * s, talk=.5 * abs(math.sin(9 * t)), blink=lt - 1.4, dy=.10 * g)
        CU.location = (.30, 3.62, .90 + .03 * abs(s))
        CU.rotation_euler = (0, .08 * s, -.2)
        ey.put(look=(-.5, .5), wide=1.2, blink=lt - 1.8, brow=.8)
        PH.location = Vector((.18, 3.55, 1.45)).lerp(Vector((.30, 3.62, 1.015 + .03 * abs(s))), ease(seg(u, .08, .24)))
        PH.rotation_euler = (0, .08 * s, -.2)
        for o, x, w, q, p, y in FB:
            f = (.9 * t + p) % 1
            d = 1.5 * f
            zz = .9 + w * d - 4.0 * d * d
            o.location, o.scale = ((-.05 + .4 * x * d + .6 * x, 4.1 + y * d, zz) if zz > .05 else (0, 0, -9)), (q,) * 3
        cl = .10 * abs(math.sin(8 * t))
        m.R.location, m.R.rotation_euler = (1.35, 4.35, 0), (0, 0, -.5)
        m.pose(t, look=(-.4, -.1), wide=1.1, brow=.9, yaw=-.2, nod=0, tilt=.04 * s, lean=0, talk=0, blink=lt - 1.1, a=(.04 + cl, -.42, 1.12), b=(-.04 - cl, -.42, 1.12), bob=.02)
        z.location = (-1.30, 3.35, .02 * abs(s))
        zi(T, t, z, (.05 + cl, -.40, 1.18, .1, .7), (-.05 - cl, -.40, 1.18, -.1, .7), 1, yaw=.45, tilt=.04 * s, brows=1., blink=lt - .8)
        dolly(u, (.45, -1.25, 1.55), (-.05, -.95, 1.45), (.02, 4.0, 1.12), (.05, 4.0, 1.10), 26, (.05, -.05))
        return {}
    return anim


def s_towel(S, T):
    """The tub is empty, the floor is a lake; Burghi, soaked, foam beard, hat brim down, sparks... drips; Ziad throws a big towel: it lands on him whole, a tea cosy with a wheel, that shakes itself like a dog: drops all over the picture."""
    P.air("lake45", 1.1)
    _bathroom()
    hb(K.pbr("i_bwt", (.05, .34, .27), .04, coat=1.), None, (0, 4, .004), (4, 3, .006), bevel=0)
    fm = K.pbr("i_foa", (.86, .88, .74), .6, sss=.4)
    r = random.Random(3)
    for i in range(26):
        ball(fm, None, (r.uniform(-2.3, 2.3), r.uniform(3.6, 5.6), .02), (r.uniform(.05, .22), r.uniform(.05, .2), r.uniform(.04, .12)))
    b, ts = agent()
    H_ = bpy.data.objects["b_head"]
    for i in range(9):
        ball(fm, H_, (-.16 + .04 * i, -.27, .0 - .05 * math.sin(PI * i / 8)), (.055, .05, .06))
    n, k = 60, 16
    a = np.linspace(0, 2 * PI, n)
    TW = K.mesh("twl", np.zeros((n * k, 3)), OK.grid(n, k), MUST(), None)
    TW.modifiers.new("s", "SOLIDIFY").thickness = .02
    STR = [K.mesh("tws", np.zeros((n * 2, 3)), OK.grid(n, 2), S0.TOM(), None) for _ in range(2)]
    DR = [(ball(K.pbr("i_bdr", (.10, .44, .35), .05, coat=1.), None, (0, 0, -9), r.uniform(.012, .035)), r.uniform(0, 2 * PI), r.uniform(1., 3.2), r.uniform(.2, 2.4), r.random()) for _ in range(110)]
    z = D0.ziad()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        th = ease(seg(u, .18, .26))
        f = seg(u, .24, .40)
        l = ease(seg(u, .38, .50))
        sh = math.sin(34 * t) * (.60 < u < .92)
        bx = .55
        bu(T, t, lt, b, bx, 3.35, -.2 + .30 * sh, look=(-.4, .1), wide=.9, brow=-.8, tilt=.05 * math.sin(3 * t) + .10 * sh, arms=(1.0, 1.0), blink=lt - .8)
        ts.put(t, .9)
        c = Vector((-.55, 3.1, 1.35)).lerp(Vector((bx, 3.37, 1.62)), f) + Vector((0, 0, 1.6 * f * (1 - f)))
        P_ = []
        for j in range(k):
            q = j / (k - 1)
            wv = 1 + .10 * np.sin(7 * a + 3 * q) * q
            flat = np.stack([c.x + .85 * q * np.cos(a) * (.4 + .6 * f), c.y + .5 * q * np.sin(a), c.z + .12 * np.sin(3 * a + 6 * t) * q], -1)
            R = np.interp(q, [0, .25, .45, 1], [0.02, .36, .45, .50]) * wv
            zz = np.interp(q, [0, .25, .45, 1], [1.70, 1.60, 1.34, .84])
            tw = .30 * sh * (1 - .5 * q)
            hang = np.stack([bx + R * np.cos(a + tw) + .05 * sh, 3.37 + R * .95 * np.sin(a + tw), zz + .03 * np.sin(5 * a)], -1)
            P_.append(flat * (1 - l) + hang * l)
        if u < .22:
            P_ = [np.stack([-.55 + .16 * j / k * np.cos(a), 2.95 + .10 * j / k * np.sin(a), 1.35 - .5 * j / k + 0 * a], -1) for j in range(k)]
        A.put(TW, np.concatenate(P_))
        for s_, o in enumerate(STR):
            j = 12 + 2 * s_
            cc = np.array([bx, 3.37, 0]) if l > .5 else np.array([c.x, c.y, 0])
            q0, q1 = P_[j] + (P_[j] - cc) * np.array([.02, .02, 0]), P_[j] * .4 + P_[j + 1] * .6
            q1 = q1 + (q1 - cc) * np.array([.02, .02, 0])
            A.put(o, np.concatenate([q0, q1]) + np.array([0, 0, 0 if l > .5 else .02]))
        for o, an, v, w, p in DR:
            g = (1.7 * t + p) % 1
            on = .60 < u < .97 or p < .12
            zz = 1.25 + w * .5 * g - 1.5 * g * g
            o.location = (bx + (.45 + v * .5 * g) * math.cos(an), 3.35 - (.45 + v * .55 * g) * abs(math.sin(an)), zz) if on and zz > .02 else (0, 0, -9)
        z.location = (-.95, 3.25, 0)
        k_ = ease(seg(u, .60, .68))
        zi(T, t, z, (lerp(lerp(.42, .62, th), .30, k_), -.32, lerp(lerp(1.20, 1.38, th), 1.38, k_), .3, .8), (lerp(-.10, -.28, k_), -.34, lerp(1.15, 1.32, k_), -.1, .7), 1, yaw=.5 - .3 * k_, lean=.06 * th, brows=1., blink=lt - .7 if u < .6 else 9)
        dolly(u, (-.45, -1.05, 1.45), (.25, -.85, 1.35), (-.15, 3.7, 1.10), (.20, 3.6, 1.05), 27, (-.05, .05))
        return {}
    return anim
