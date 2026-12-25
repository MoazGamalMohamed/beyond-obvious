"""FILM 44, scene 11: the second passenger.

Lines: 0 B I'll carry nobody any more! my heart can't bear it! | 1 Z but there is a second passenger... and he is very slow! | 2 B who's this shaggy one?! he's soiling the seat! | 3 Z the dust of the volcano! he climbed to the top of the sky! | 4 B and what's in his bag? colours?! | 5 Z he's a painter! and his canvas is the sunset! | 6 B red! and orange! and green! the sky's gone mad! | 7 Z a man in London painted this sunset... more than five hundred times! | 8 B five hundred?! as for me, I draw a cat... and it turns into a potato!"""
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
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(7, 7, "Public Domain Review")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_closed)), dict(t0=w(1) - .3, f=live(s_slow)), dict(t0=w(2) - .3, f=live(s_dirt)), dict(t0=w(3) - .3, f=live(s_climb)),
            dict(t0=w(4) - .3, f=live(s_box)), dict(t0=w(5) - .3, f=live(s_paint)), dict(t0=w(6) - .3, f=live(s_mad)), dict(t0=w(7) - .3, f=live(s_london)),
            dict(t0=w(8) - .3, f=live(s_potato))]


def _easel(par=None, s=1.):
    """A field easel with a canvas .62 x .44, its middle at z 1.12; front to -y. Returns the empty."""
    E = K.empty("esl", (0, 0, 0), par)
    E.scale = (s,) * 3
    for x, y in ((-.24, -.08), (.24, -.08), (0, .34)):
        K.tube("esl", [(x, y, 0), (x * .15, .04, 1.62)], .018, O.WOOD(1), E)
    hb(O.WOOD(2), E, (0, -.06, .87), (.34, .035, .015), bevel=.004)
    hb(CREAM(), E, (0, -.045, 1.12), (.32, .012, .23), bevel=.004)
    return E


def _sunset(par, loc, w, h, seed=1):
    """A small painted sunset: bands and a sun, no letters."""
    r = random.Random(seed)
    cs = ((.10, .22, .13), (.52, .36, .10), (.80, .40, .070), (.76, .20, .035), (.42, .12, .030))
    n = 5
    for i in range(n):
        hb(K.pbr("t_ss%d" % i, cs[(i + (seed % 2)) % n], .8), par, (loc[0], loc[1], loc[2] + h - (2 * h) * (i + .5) / n), (w, .003, h / n * 1.02), bevel=0)
    o = cyl(glow("t_ssu", (1, .60, .18), 1.0), par, (loc[0] + r.uniform(-.5, .5) * w, loc[1] - .004, loc[2] - .1 * h), .16 * h + .10 * h * r.random(), .003, (PI / 2, 0, 0))
    return o


def s_closed(S, T):
    """The taxi stands on her landing stage, blinds down: Burghi in black tie before her, turns the sign round, nails a board across the seat, sniffs into a handkerchief as big as a sheet; one tear rolls down the bonnet; the bell at the counter rings: ding."""
    P.air("sun44", 1.05)
    sea = Sea(amp=.6)
    hb(O.WOOD(1), None, (0, 3.4, -.02), (3.2, 1.5, .07), bevel=.03)
    for i in range(16):
        hb(O.WOOD(2), None, (-3.0 + .4 * i, 3.4, .052), (.185, 1.48, .008), bevel=.004)
    tx = Taxi(1.)
    b = T0.burghi()
    BO = hb(O.WOOD(1), None, (.38, 2.62, 1.02), (.66, .02, .075), bevel=.008)
    SG = K.empty("sgn", (-1.75, 3.1, 0))
    cyl(O.WOOD(1), SG, (0, 0, .75), .035, 1.5)
    SP = K.empty("sgp", (0, -.05, 1.35), SG)
    hb(S0.TOM(), SP, (0, 0, 0), (.33, .02, .20), bevel=.02)
    for q in (-1, 1):
        for a in (-1, 1):
            hb(CREAM(), SP, (0, q * .026, 0), (.17, .004, .026), (0, a * PI / 4, 0), .0)
    n = 18
    a, d = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, n))
    HK = K.mesh("hkf", np.zeros((n * n, 3)), OK.grid(n, n), CREAM(), None)
    HK.modifiers.new("s", "SOLIDIFY").thickness = .008
    BL = K.empty("bll", (1.75, 2.75, .06))
    cyl(O.WOOD(1), BL, (0, 0, .42), .18, .84)
    V.lathe("bll", [(.13, .86), (.12, .92), (.06, .98), (0, .99)], O.BRASS(), BL, n=50)
    KN = ball(O.BRASS(), BL, (0, 0, 1.01), .022)
    keylight(1.15, (0, 2.8, 1.4))

    def anim(t, lt, u):
        sea.put(t)
        tx.put(t, (.45, 3.75, .32), .35, 0, 0, .0, spin=0, km=140000, puff=False, speed=0)
        sb = max(0, math.sin(5 * t)) * (1 - seg(u, .80, .84))
        rg = seg(u, .82, .84)
        bu(T, t, lt, b, -.62, 2.55, lerp(.35, .95, rg), z=.06, look=(.2 + .5 * rg, -.4 + .5 * rg), wide=.8 + .3 * rg, brow=1., tilt=.14 * (1 - rg) + .05 * sb, nod=.16 * (1 - rg) + .08 * sb, arms=(lerp(2.35, 1.4, rg), 2.2 - .8 * rg), blink=lt - 1.)
        p = Vector((-.62, 2.12, 1.34 - .06 * sb))
        w_ = .30 * (1 - .15 * sb)
        A.put(HK, np.stack([p.x + w_ * a * (1 - .25 * d), p.y - .05 * np.cos(6 * a + 3 * t) * d - .03, p.z - (.62 * d) + .05 * np.cos(3 * a)], -1).reshape(-1, 3) if rg < .5 else np.full((n * n, 3), -9.))
        SP.rotation_euler = (0, .06 * math.sin(2 * t), PI * ease(seg(u, .12, .24)))
        BO.location = (.42, 2.60, 1.06)
        BO.rotation_euler = (0, -.16, .35)
        KN.location.z = 1.01 - .02 * rg * (math.sin(22 * t) > 0)
        BL.rotation_euler = (0, .02 * rg * math.sin(40 * t), 0)
        dolly(u, (-.65, -1.3, 1.35), (.40, -1.1, 1.50), (-.08, 3.0, .98), (.10, 3.0, 1.05), 25, (-.05, .05))
        return {}
    return anim


def s_slow(S, T):
    """Far away on the endless pier something woolly comes: one step, a rest, a step; a snail with a suitcase overtakes him; the shadows wander over the planks, day becomes evening, Ziad looks at his wrist, plants a flower which grows to its bloom meanwhile."""
    P.air("sun44", 1.2)
    sea = Sea(amp=.6)
    for i in range(46):
        hb(O.WOOD(2 if i % 2 else 1), None, (.35, 1.2 + .42 * i, -.02), (1.55, .20, .05), bevel=.008)
    for i in range(8):
        for q in (-1, 1):
            cyl(O.WOOD(1), None, (.35 + q * 1.5, 1.8 + 2.4 * i, .30), .055, .9)
    du = Dusty()
    SN = K.empty("snl", (0, 0, 0))
    ball(K.pbr("t_snb", (.46, .32, .14), .4, coat=.6), SN, (0, 0, .045), (.20, .06, .05))
    K.tube("snh", [(-.15, 0, .06), (-.22, 0, .15)], .035, K.pbr("t_snb", (.46, .32, .14), .4, coat=.6), SN)
    for q in (-1, 1):
        K.tube("sne", [(-.23, q * .02, .16), (-.27, q * .045, .25)], .009, CREAM(), SN)
        ball(INK(), SN, (-.27, q * .045, .255), .017)
    K.tube("sns", [((.03 + .11 * f) * math.cos(9 * f) + .03, .02, .15 + (.03 + .11 * f) * math.sin(9 * f)) for f in np.linspace(0, 1, 50)], .045, S0.TOM(), SN, [.5 + .7 * f for f in np.linspace(0, 1, 50)])
    hb(O.BRASS(), SN, (.02, 0, .33), (.06, .035, .04), bevel=.008)
    z = T0.ziad()
    FL = K.empty("flw", (-.55, 2.35, .03))
    V.lathe("pot", [(0, 0), (.10, 0), (.14, .17), (.15, .17), (.15, .20), (0, .19)], S0.TOM(), FL, n=40)
    SM = K.tube("stm", [(0, 0, .18)] * 10, .012, K.pbr("t_stm", (.10, .24, .045), .6), FL)
    BM = K.empty("blm", (0, 0, .2), FL)
    ball(MUST(), BM, (0, 0, 0), .045)
    for i in range(9):
        ball(CREAM(), BM, (.085 * math.cos(i * PI / 4.5), 0, .085 * math.sin(i * PI / 4.5)), (.045, .012, .045))
    keylight(1.2, (0, 2.9, 1.4))

    def anim(t, lt, u):
        sea.put(t)
        st = lt * .8
        f = int(st) + ease(min(1, (st % 1) * 2.4))
        du.put(t, (.75, 8.2 - .42 * f, .03), 0, look=(-.2, .1), wide=.38, brow=-.3, blink=(t % 2.1) - .4, step=3.1 * f, arm=.1, s=1.35)
        SN.location = (.95 - .45 * u, 7.6 - 4.2 * u, .03)
        SN.rotation_euler = (0, 0, 1.45)
        SN.scale = (1.25 + .1 * math.sin(6 * t), 1.25, 1.25)
        g = ease(seg(u, .10, .85))
        h = .10 + .62 * g
        A.pts(SM, [(.03 * math.sin(4 * q + t), 0, .18 + h * q) for q in np.linspace(0, 1, 10)])
        BM.location = (.03 * math.sin(4 + t), -.01, .18 + h)
        BM.scale = (max(.001, ease(seg(u, .55, .85))),) * 3
        z.location = (-1.02, 2.75, .03)
        lk = seg(u, .12, .22) * (1 - seg(u, .60, .70))
        zi(T, t, z, (lerp(.34, .10, lk), lerp(-.24, -.40, lk), lerp(1.06, 1.30, lk), .1, .3), (-.24, -.28, 1.04 + .03 * math.sin(9 * t) * lk, -.1, .1), 1, yaw=lerp(.45, .05, lk), pitch=.22 * lk, brows=.6, tilt=.05 * lk, blink=lt - .8)
        dolly(u, (-.35, -.9, 1.35), (.45, -.65, 1.20), (-.02, 4.2, 1.02), (.05, 4.2, 1.02), 25, (-.05, .05))
        return {}
    return anim


def s_dirt(S, T):
    """Dusty has got in: the seat, the board, the meter, everything grey, at each breath a cloud goes up; Burghi in an apron, with a feather duster in each claw, dusts the seat, the passenger, himself: Dusty sneezes: everything is grey again, Burghi too."""
    P.air("sun44", 1.15)
    sea, c = Sea(), clouds(8, 61, col=(.70, .46, .20))
    tx = Taxi(1.)
    b = T0.burghi()
    du = Dusty()
    b.parent = du.E.parent = tx.E
    r = random.Random(4)
    gm = K.pbr("t_dst", (.30, .27, .18), 1., alpha=.35)
    PF = [(ball(gm, None, (0, 0, -9), 1.), r.uniform(-1, 1), r.uniform(-1, .3), r.uniform(.1, 1.), r.uniform(.12, .30), r.random()) for _ in range(46)]
    DD = []
    for i in range(2):
        E = K.empty("dst", (0, 0, 0))
        cyl(O.WOOD(1), E, (0, 0, 0), .014, .34)
        for k in range(34):
            a = r.uniform(0, 2 * PI)
            h = r.uniform(.12, .34)
            K.tube("fea", [(0, 0, h), (.07 * math.cos(a), .07 * math.sin(a), h + .05), (.13 * math.cos(a), .13 * math.sin(a), h + .02)], .014, (S0.TOM(), MUST())[i], E, [1, .8, .2])
        DD.append(E)
    keylight(1.2, (0, 2.8, 1.5))

    def anim(t, lt, u):
        c(t)
        sea.put(t)
        q = .72
        d = max(0, u - q) * lt / max(u, 1e-6)
        th = seg(u, q - .12, q - .01) * (d == 0)
        j = math.exp(-4 * d) * (d > 0)
        tx.put(t, (0, 3.15 + .15 * j, .35 + .03 * math.sin(2 * t)), .12, -.12 * j, .03 * math.sin(1.2 * t), .10, km=0, puff=False, speed=0)
        w = math.sin(13 * t) * (d == 0)
        x = lerp(-.42, -.30, .5 + .5 * math.sin(1.3 * t))
        du.put(t, (.36, -.10, .14), -.25 + .3 * th, look=(-.4, .2 - .5 * j), wide=.40 + .2 * th - .3 * j, brow=-.1 + .6 * th, blink=9 if th or d else (t % 2.5) - .5, jaw=.10 + .6 * th + .7 * j, step=0, arm=.1, s=.95 * (1 + .12 * th - .15 * j))
        bu(T, t, lt, b, x, -.12, .9, z=.13, look=(.6, .1), wide=.9 + .5 * (d > 0), brow=lerp(-.8, 1., d > 0), tilt=.10 * w, arms=(2.3 + .4 * w, 1.9 - .4 * w) if d == 0 else (1., 1.), blink=lt - 1.)
        m = tx.E.matrix_basis
        for i, E in enumerate(DD):
            E.location = m @ Vector((x + (.10, .42)[i] + .10 * w, -.62, (1.52, 1.22)[i] + .10 * w * (-1) ** i))
            E.rotation_euler = (.5, (.5, .9)[i] + .5 * w, 0)
        for o, vx, vy, vz, s_, p in PF:
            if d > 0:
                e = 1 - math.exp(-3 * d)
                o.location = m @ Vector((.30 + 1.5 * vx * e, -.45 + 1.4 * vy * e, 1.1 + 1.1 * vz * e + .15 * d))
                o.scale = (s_ * (.5 + 1.3 * e),) * 3
            else:
                f = (.5 * lt + p) % 1
                o.location = m @ Vector((.36 + .5 * vx * f, -.35 + .3 * vy, .55 + .9 * f)) if p < .5 else (0, 0, -9)
                o.scale = (s_ * .55 * (1 - .5 * f),) * 3
        dolly(u, (.55, -.95, 1.60), (-.35, -.80, 1.65), (.02, 2.95, 1.25), (.05, 2.95, 1.30), 26, (.05, -.05))
        return {}
    return anim


def s_climb(S, T):
    """A ladder leans on the sky: Dusty climbs it, floor by floor: at the kites, the geese, the highest cloud peaks, higher; up there he sits down on the edge of the blue-green, dangles his slippers; his wool spreads as a thin veil round the whole round Earth."""
    P.air("wide44", 1.15)
    H = 9.
    stars(90, 62, (22, 40))
    m = K.pbr("t_cl1", (.78, .68, .44), .95, bump=.4, bscale=8)
    r = random.Random(5)
    for zz, n_ in ((2.4, 7), (4.6, 8), (6.0, 6)):
        for i in range(n_):
            x = r.uniform(-4.5, 4.5)
            for k in range(5):
                ball(m, None, (x + .32 * (k - 2), 6 + r.uniform(-.8, 1.5), zz + r.uniform(-.12, .12)), (.36, .30, .20))
    for q in (-1, 1):
        cyl(O.WOOD(1), None, (.55 + q * .30, 4.0, H / 2 - .5), .035, H + 1)
    for i in range(34):
        cyl(O.WOOD(2), None, (.55, 4.0, -.6 + .30 * i), .024, .60, (0, PI / 2, 0))
    du = Dusty()
    KT = []
    for i, (x, zz) in enumerate(((-1.4, 1.5), (2.2, 1.9))):
        E = K.empty("kit", (x, 5.0, zz))
        K.mesh("kit", [(0, 0, .40), (.26, 0, .08), (0, 0, -.40), (-.26, 0, .08)], [(0, 1, 2, 3)], (S0.TOM(), MUST())[i], E)
        TL = K.tube("ktl", [(0, 0, 0)] * 14, .012, PETR(), None)
        KT.append((E, TL))
    GE = []
    for i in range(7):
        E = K.empty("gos", (0, 0, 0))
        ball(CREAM(), E, (0, 0, 0), (.20, .08, .08))
        K.tube("gos", [(-.15, 0, .02), (-.28, 0, .10), (-.36, 0, .10)], .030, CREAM(), E, [1, .8, .8])
        K.prim("cone", "gos", S0.TOM(), E, loc=(-.41, 0, .10), rot=(0, -PI / 2, 0), radius1=.022, radius2=.003, depth=.07, vertices=12)
        W_ = []
        for q in (-1, 1):
            w = K.empty("gow", (.02, q * .05, .03), E)
            ball(CREAM(), w, (.02, q * .20, 0), (.09, .22, .015))
            W_.append((w, q))
        GE.append((E, W_, i))
    VM = K.pbr("t_vel", (.52, .42, .24), 1., alpha=.13)
    VL = [ball(VM, None, (0, 0, -9), (3.4, .6, .16)) for _ in range(7)]
    for o in VL:
        o.visible_shadow = False
    z = T0.ziad()
    BK = K.empty("bsk", (-1.5, 3.4, 0))
    V.lathe("bsk", [(0, 0), (.42, 0), (.50, .55), (.47, .55), (.40, .05), (0, .05)], O.WOOD(1), BK, n=50)
    V.lathe("bal", [(.10, 1.95), (.55, 2.35), (.86, 3.0), (.70, 3.65), (0, 3.95)], (S0.TOM()), BK, n=70, wave=.02, k=14)
    for i in range(6):
        a = i * PI / 3
        K.tube("rop", [(.48 * math.cos(a), .48 * math.sin(a), .55), (.50 * math.cos(a), .50 * math.sin(a), 2.35)], .008, INK(), BK)
    z.parent = BK
    keylight(1.3, (0, 3.4, 4.))

    def anim(t, lt, u):
        zz = lerp(.1, 6.55, ease(seg(u, .02, .80)))
        sit = seg(u, .80, .86)
        k = 5.5 * zz
        du.put(t, (.55, 3.62, zz + .02 * abs(math.sin(k))), .25 * math.sin(k) * .4, look=(-.3, .3), wide=.45 + .1 * sit, brow=-.1 + .3 * sit, step=k, arm=.6 + .3 * math.sin(k), s=1., blink=(t % 2.3) - .4)
        BK.location = (-1.35, 3.6, zz - .95 + .06 * math.sin(1.5 * t))
        BK.rotation_euler = (0, .04 * math.sin(1.3 * t), .2 * math.sin(.6 * t))
        z.location = (0, 0, .06)
        zi(T, t, z, (.44, -.18, 1.42 + .04 * math.sin(3 * t), .1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.6, pitch=-.05, brows=.8, blink=lt - .8)
        for i, (E, TL) in enumerate(KT):
            E.location.x = (-2.2, 2.3)[i] + .25 * math.sin(1.1 * t + 2 * i)
            E.rotation_euler = (0, .25 * math.sin(1.6 * t + i), 0)
            A.pts(TL, [(E.location.x + .16 * math.sin(5 * q + 4 * t) * q, 5.0, E.location.z - .40 - .8 * q) for q in np.linspace(0, 1, 14)])
        for E, W_, i in GE:
            s_ = (i + 1) // 2 * (1 if i % 2 else -1)
            E.location = (2.6 - 4.5 * u + .45 * abs(s_), 5.0 + .1 * s_, 3.35 + .28 * s_)
            E.scale = (.95,) * 3
            for w, q in W_:
                w.rotation_euler = (q * .7 * math.sin(8 * t + i), 0, 0)
        for i, o in enumerate(VL):
            g = ease(seg(u, .80, 1.))
            o.location = (-6 + 2. * i, 5.2 + .1 * i, 6.95 + .10 * math.sin(i + t)) if g > 0 else (0, 0, -9)
            o.scale = (3.4 * g + .01, .6, .16)
        dolly(u, (-.65, -1.6, zz + 1.0), (-.65, -1.6, zz + 1.0), (-.18, 3.9, zz + .62), (-.18, 3.9, zz + .62), 25, (-.04, .04))
        return {}
    return anim


def s_box(S, T):
    """The latches click: the box unfolds like a stair: drawers with glowing pots of sunset: coral, orange, mustard, leaf green, gold; light falls on Burghi's face from below; he dips a claw in one: his nose turns orange; Dusty shyly pushes a brush towards him."""
    P.air("nit44", 1.15)
    stars(110, 63)
    sea = Sea(SEA44(1))
    hb(O.WOOD(1), None, (.25, 2.9, .30), (1.35, .55, .06), bevel=.03)
    cs = ((.80, .16, .030), (.86, .36, .050), (.80, .56, .090), (.22, .40, .070), (.055, .22, .14), (.70, .10, .025), (.90, .62, .22), (.42, .30, .050))
    TR, PT = [], []
    for j in range(3):
        for q in (-1, 1):
            E = K.empty("try", (0, 0, 0))
            hb(O.WOOD(2), E, (0, 0, 0), (.30, .16, .018), bevel=.005)
            for w in (-1, 1):
                hb(O.WOOD(2), E, (0, w * .155, .035), (.30, .010, .045), bevel=.004)
                hb(O.WOOD(2), E, (w * .295, 0, .035), (.010, .16, .045), bevel=.004)
            for i in range(4):
                c_ = cs[(i + 3 * j + (q > 0) * 4) % 8]
                cyl(CREAM(), E, (-.21 + .14 * i, 0, .05), .058, .075, n=30)
                PT.append((cyl(K.pbr("t_pt%d" % ((i + 3 * j + (q > 0) * 4) % 8), c_, .15, coat=1., emit=c_, es=.9), E, (-.21 + .14 * i, 0, .088), .050, .012, n=30), i))
            TR.append((E, j, q))
    hb(O.BRASS(), None, (.25, 2.95, .42), (.40, .20, .055), bevel=.01)
    LP = K.light("AREA", (.25, 2.6, .70), 0, (1, .60, .24), .8)
    LP.rotation_euler, LP.visible_glossy = (PI - .3, 0, 0), False
    b = T0.burghi()
    du = Dusty(box_=False)
    BR = K.empty("bru", (0, 0, 0))
    cyl(O.WOOD(1), BR, (0, 0, 0), .014, .36)
    ball(MUST(), BR, (0, 0, .21), (.024, .024, .05))
    keylight(1.05, (0, 2.8, 1.3))
    DB = ball(K.pbr("t_pt1", cs[1], .15, coat=1.), None, (0, 0, -9), (.045, .03, .045))

    def anim(t, lt, u):
        sea.put(t)
        op = ease(seg(u, .16, .46))
        for E, j, q in TR:
            k = ease(seg(op, .15 * j, .55 + .15 * j))
            E.location = (.25 + q * (.12 + (.22 + .26 * j) * k), 2.95 - .02 * j, .50 + .04 * j + (.05 + .16 * j) * k)
            E.scale = (1, 1, 1) if k > .02 else (.7, .8, .5)
            E.rotation_euler = (.62 * k, 0, 0)
        LP.data.energy = 34 * op
        dp = ease(seg(u, .56, .64)) * (1 - ease(seg(u, .70, .78)))
        nz = seg(u, .78, .79)
        bu(T, t, lt, b, -.92, 2.72, .55, z=.0, look=(.6, -.5 + .3 * nz), wide=1.05 + .35 * op, brow=.6 + .4 * op, tilt=.08 * math.sin(2 * t), nod=.10, arms=(lerp(1.4, 2.5, ease(seg(u, .70, .78))), 1.3 + .3 * dp), blink=lt - 1.)
        DB.location = (-.70, 2.33, 1.30) if nz > 0 else (0, 0, -9)
        du.put(t, (1.42, 3.0, .0), -.55, look=(-.6, .1), wide=.44, brow=.2, blink=(t % 2.6) - .5, jaw=.06, step=0, arm=.35 + .25 * seg(u, .80, .90), s=1.15)
        BR.location = (lerp(1.05, .55, ease(seg(u, .80, .92))), 2.45, 1.02)
        BR.rotation_euler = (.2, -1.1, 0)
        dolly(u, (.25, -.65, 2.05), (.0, -.35, 1.95), (.12, 2.9, .82), (.12, 2.9, .86), 26, (.05, -.05))
        return {}
    return anim


def s_paint(S, T):
    """The canvas is the real sky: Dusty on a tall ladder dips a broom-size brush, draws it over the horizon: a band of coral, one of gold, one of leaf green, and where he paints, the sea colours too; Ziad holds the ladder and gets a drop on the head."""
    P.air("grey44", 1.1)
    sea = Sea(amp=.7)
    cs = ((1, .16, .030), (1, .36, .050), (1, .60, .12), (.38, .50, .10), (.09, .28, .15))
    BN = []
    n = 90
    for i, c_ in enumerate(cs):
        o = K.mesh("bnd", np.zeros((n * 2, 3)), [(j, j + 1, n + j + 1, n + j) for j in range(n - 1)], glow("t_bn%d" % i, c_, .62), None)
        o.visible_shadow = False
        BN.append(o)
    LD = K.empty("ldr", (.55, 3.6, 0))
    for q in (-1, 1):
        K.tube("ldr", [(q * .30, -.35, 0), (q * .20, 0, 2.1)], .03, O.WOOD(1), LD)
        K.tube("ldr", [(q * .30, .45, 0), (q * .20, 0, 2.1)], .03, O.WOOD(1), LD)
    for i in range(7):
        f = (i + .7) / 7.4
        cyl(O.WOOD(2), LD, (0, -.35 * (1 - f), 2.1 * f), .022, .60 - .2 * f, (0, PI / 2, 0))
    hb(O.WOOD(2), LD, (0, 0, 2.12), (.30, .22, .025), bevel=.01)
    hb(MUST(), None, (0, 3.4, -.02), (2.3, .95, .06), bevel=.04)
    du = Dusty(box_=False)
    BR = K.empty("bro", (0, 0, 0))
    cyl(O.WOOD(1), BR, (0, 0, 0), .022, 1.3)
    r = random.Random(4)
    for _ in range(40):
        a, q = r.uniform(0, 2 * PI), r.uniform(0, .07)
        K.tube("brs", [(q * math.cos(a), q * math.sin(a), .62), (1.5 * q * math.cos(a), 1.5 * q * math.sin(a), .92)], .012, S0.TOM(), BR, [1, .4])
    DR = ball(K.pbr("t_drt", (.80, .16, .030), .1, coat=1.), None, (0, 0, -9), (.03, .03, .045))
    z = T0.ziad()
    LR = K.light("AREA", (0, 9, 3.5), 0, (1, .46, .16), 5.)
    LR.rotation_euler, LR.visible_glossy = (-1.25, 0, 0), False
    LR.visible_camera = False
    keylight(1.05, (0, 3.0, 1.6))

    def anim(t, lt, u):
        sea.put(t)
        g = seg(u, .06, .86) * 5
        for i, o in enumerate(BN):
            f = ease(min(1, max(0, g - i)))
            z0 = -.8 + 2.5 * i
            xs = np.linspace(-26, -26 + 52 * f + .01, n) if i % 2 == 0 else np.linspace(26, 26 - 52 * f - .01, n)
            w = .30 * np.sin(.5 * xs + i) + .10 * np.sin(1.7 * xs + 2 * i)
            A.put(o, np.concatenate([np.stack([xs, 40 + 0 * xs + .2 * i, z0 + w - .3], -1), np.stack([xs, 40 + 0 * xs + .2 * i, z0 + 2.7 + .30 * np.sin(.5 * xs + i + 1) + .10 * np.sin(1.7 * xs + 2 * i + 2)], -1)]) if f > 0 else np.full((n * 2, 3), -99.))
        LR.data.energy = 520 * g / 5
        i = min(4, int(g))
        f = ease(min(1, g - i))
        sw = (2 * f - 1) * (1 if i % 2 == 0 else -1) if g < 5 else 0
        du.put(t, (.55, 3.55, 2.14), .25 * sw, look=(.5 * sw, .5), wide=.48, brow=.2, blink=9, jaw=.08, step=0, arm=.8, s=.92)
        BR.location = (.55 + .62 * sw, 3.25, 2.95 + .16 * (1 - sw * sw))
        BR.rotation_euler = (-.35, .85 * sw, 0)
        d = (u - .50) * lt / max(u, 1e-6)
        zt = 1.70
        DR.location = (-.02, 3.05, 2.9 - 2.4 * d * d) if 0 < d and 2.9 - 2.4 * d * d > zt else (0, 0, -9)
        hit = d > 0 and 2.9 - 2.4 * d * d <= zt
        z.location = (-.05, 3.15, .04)
        zi(T, t, z, (.38, .10, 1.10, .3, .4), (-.22, -.26, 1.04, -.1, .1), 1, yaw=.25 * (1 - hit), pitch=-.22 if not hit else .0, brows=.8 + .3 * hit, tilt=.08 * hit, blink=lt - .8)
        dolly(u, (-.65, -1.6, 1.15), (.35, -1.45, 1.35), (.05, 3.6, 1.62), (.05, 3.6, 1.68), 23, (-.05, .05))
        return {}
    return anim


def s_mad(S, T):
    """The craziest sunset: the whole picture: tongues of coral and gold, a green ray above the sun; clouds blush one after the other; Burghi rolls to and fro on the bonnet with sunglasses in the shape of two suns and conducts; the sea throws everything back doubled."""
    P.air("sun44", 1.35)
    sea = Sea(amp=.9)
    SU = ball(glow("t_su3", (1, .42, .07), 1.25), None, (.4, 40, 3.2), 3.0)
    GR_ = glow("t_grr", (.34, .62, .10), .7)
    HL = [ring(m_, None, (.4, 41 + i, 3.2), 3.6 + 1.1 * i, .42) for i, m_ in enumerate((glow("t_h0", (1, .56, .10), .8), glow("t_h1", (1, .30, .05), .55), GR_))]
    for o in HL:
        o.rotation_euler = (PI / 2, 0, 0)
    c1 = clouds(16, 65, box_=((-15, 15), (22, 34), (3.5, 11)), s=(1.4, 2.8), col=(.86, .30, .085))
    c2 = clouds(9, 66, box_=((-9, 9), (12, 20), (2.6, 6)), s=(.7, 1.4), col=(.80, .52, .14))
    tx = Taxi(1.)
    b = T0.burghi()
    b.parent = tx.E
    BT = K.empty("btn", (0, 0, 0))
    cyl(CREAM(), BT, (0, 0, .16), .010, .40)
    ball(S0.TOM(), BT, (0, 0, -.05), .028)
    H_ = bpy.data.objects["b_head"]
    for q in (-1, 1):
        E = K.empty("sgl", (q * .108, -.300, .22), H_)
        cyl(K.pbr("t_sgl", (.030, .045, .035), .05, coat=1.), E, (0, 0, 0), .090, .02, (PI / 2, 0, 0))
        ring(MUST(), E, (0, -.005, 0), .094, .014, (PI / 2, 0, 0))
        for i in range(12):
            a = i * PI / 6
            hb(MUST(), E, (.120 * math.cos(a), 0, .120 * math.sin(a)), (.020, .008, .008), (0, -a, 0), .003)
    keylight(1.25, (0, 2.8, 1.5))

    def anim(t, lt, u):
        sea.put(t)
        c1(t)
        c2(t)
        k = 1 + .05 * math.sin(3 * t)
        SU.scale = (3.0 * k,) * 3
        for i, o in enumerate(HL):
            v = 1 + .10 * math.sin(2.4 * t - 1.1 * i)
            o.scale = (v,) * 3
        s_ = math.sin(3.1 * t)
        tx.put(t, (.10 * s_, 3.3, .35 + .06 * abs(s_)), .10 * s_, 0, .08 * s_, .28 + .1 * math.sin(6 * t), km=0, puff=False, speed=0)
        bu(T, t, lt, b, .10 * s_, -.18, .35 * math.sin(1.5 * t), z=.13 + .05 * abs(math.sin(6.2 * t)), look=(0, .2), wide=1.2, brow=1., tilt=.18 * s_, arms=(2.2 + .55 * s_, 2.2 - .55 * s_), blink=9)
        BT.location = (.62 + .18 * s_, 2.75, 1.75 + .22 * s_)
        BT.rotation_euler = (.2, .7 * s_ + .3, 0)
        dolly(u, (-.75, -1.45, 1.05), (.35, -1.15, 1.15), (.0, 3.2, 1.42), (.02, 3.2, 1.50), 24, (-.07, .07))
        return {}
    return anim


def s_london(S, T):
    """An attic in London with a roof window: a gentleman in a paint smock, a brush in each hand and one behind the ear, paints and paints; sketches with little sunsets fly from him, the walls, the ceiling, the floor are full of them; Ziad in the door up to his knees in paper."""
    P.air("sun44", .9)
    wm = K.pbr("t_atw", (.30, .20, .10), .95, bump=.5, bscale=10)
    hb(wm, None, (0, 6.0, 1.6), (4.2, .05, 1.9), bevel=0)
    for i in range(14):
        hb(O.WOOD(1 + i % 2), None, (0, .8 + .42 * i, -.03), (4.2, .20, .03), bevel=.008)
    for q in (-1, 1):
        hb(wm, None, (q * 2.9, 3.6, 2.3), (.05, 2.6, 1.7), (0, q * -.55, 0), 0)
        for i in range(4):
            hb(O.WOOD(1), None, (q * 2.75, 2.0 + 1.2 * i, 2.25), (.05, .07, 1.7), (0, q * -.55, 0), .01)
    hb(glow("t_wns", (1, .38, .07), .9), None, (.10, 5.93, 2.05), (.62, .02, .48), bevel=0)
    for x in (-.52, .10, .72):
        hb(O.WOOD(1), None, (x, 5.90, 2.05), (.025, .03, .50), bevel=.004)
    for zz in (1.55, 2.05, 2.55):
        hb(O.WOOD(1), None, (.10, 5.90, zz), (.66, .03, .025), bevel=.004)
    r = random.Random(4)
    n = 0
    for i in range(9):
        for j in range(5):
            x, zz = -2.35 + .62 * i, .35 + .50 * j
            if -.8 < x < .95 and 1.35 < zz < 2.7 or abs(x) > 2.75 - .55 * max(0, zz - 1.2):
                continue
            E = K.empty("skt", (x + r.uniform(-.05, .05), 5.92, zz + r.uniform(-.04, .04)))
            E.rotation_euler = (0, r.uniform(-.12, .12), 0)
            hb(CREAM(), E, (0, 0, 0), (.24, .006, .17), bevel=0)
            _sunset(E, (0, -.009, 0), .20, .13, n)
            n += 1
    for i in range(24):
        E = K.empty("skf", (r.uniform(-2.4, 2.4), r.uniform(1.9, 5.4), .012 + .004 * i))
        E.rotation_euler = (-PI / 2, 0, 0)
        F_ = K.empty("skg", (0, 0, 0), E)
        F_.rotation_euler = (0, r.uniform(-1.4, 1.4), 0)
        hb(CREAM(), F_, (0, 0, 0), (.24, .006, .17), bevel=0)
        _sunset(F_, (0, -.009, 0), .20, .13, i)
    ES = _easel(None, 1.05)
    ES.location, ES.rotation_euler = (.95, 3.9, 0), (0, 0, -.55)
    _sunset(ES, (0, -.062, 1.12), .28, .19, 3)
    f = Z.folk("expert1", (.18, 3.35, 0), .9, 1.02)
    BR = [K.empty("bru", (0, 0, 0)) for _ in range(2)]
    for i, E in enumerate(BR):
        cyl(O.WOOD(1), E, (0, 0, 0), .012, .30)
        ball((S0.TOM(), MUST())[i], E, (0, 0, .17), (.022, .022, .045))
    FL = []
    for i in range(9):
        E = K.empty("sky", (0, 0, 0))
        hb(CREAM(), E, (0, 0, 0), (.22, .006, .155), bevel=0)
        _sunset(E, (0, -.009, 0), .19, .125, i + 5)
        FL.append((E, r.uniform(-1.4, .4), r.uniform(-1.6, -.2), r.uniform(1.2, 2.), i / 9))
    z = T0.ziad()
    LM = K.light("POINT", (-.3, 2.2, 2.9), 95, (1, .70, .36), .3)
    LM.visible_glossy = False
    keylight(1.05, (0, 3.2, 1.4))

    def anim(t, lt, u):
        s_, c_ = math.sin(9 * t), math.cos(7 * t)
        f.pose(t, look=(.4, .1), wide=1.1, brow=.6 + .4 * s_, yaw=.25 + .3 * max(0, math.sin(1.7 * t)), nod=.05 * s_, tilt=.05 * c_, lean=.06, talk=.2, blink=lt - 1.2, a=(.36, -.42 + .05 * c_, 1.15 + .12 * s_), b=(-.10, -.50, 1.12 - .12 * s_), bob=.02)
        m = f.R.matrix_basis
        for E, p, q in ((BR[0], (.36, -.52 + .05 * c_, 1.22 + .12 * s_), s_), (BR[1], (-.10, -.60, 1.20 - .12 * s_), c_)):
            E.location = m @ Vector(p)
            E.rotation_euler = (.9, .5 + .3 * q, 0)
        for E, vx, vy, vz, p in FL:
            g = ((.55 * lt + p) % 1) * 1.5
            zz = 1.25 + vz * g - 1.75 * g * g
            E.location = (.55 + vx * g, 3.3 + vy * g, max(.03, zz))
            E.rotation_euler = (3 * g + p, 4 * g, 2 * g) if zz > .03 else (-PI / 2, 0, 0)
        z.location = (-1.35, 3.15, -.16)
        zi(T, t, z, (.40, -.30, 1.42 + .04 * math.sin(4 * t), .2, .7), (-.34, -.30, 1.24 + .05 * math.sin(5 * t), .2, .7), 1, yaw=.45, brows=1., pitch=-.05, blink=lt - .8)
        dolly(u, (-.65, -1.35, 1.50), (.35, -1.05, 1.65), (-.12, 3.6, 1.22), (-.02, 3.6, 1.30), 24, (-.05, .05))
        return {}
    return anim


def s_potato(S, T):
    """Exhibition on the bonnet: Burghi pulls off the cloth, very proud: his picture: a potato with whiskers and tail; next to it sits the model, a real cat; the cat looks at the picture, looks at itself, turns its back; Dusty hangs a small medal on the frame."""
    P.air("sun44", 1.15)
    sea = Sea(amp=.6)
    hb(MUST(), None, (0, 3.2, -.02), (2.7, .95, .06), bevel=.04)
    ES = _easel(None, 1.15)
    ES.location, ES.rotation_euler = (.38, 3.35, .03), (0, 0, .08)
    pm = K.pbr("t_pot", (.42, .25, .090), .9)
    pt = [(.17 * math.cos(a) * (1 + .10 * math.sin(2 * a + 1)), -.062, 1.10 + .115 * math.sin(a) * (1 + .13 * math.cos(3 * a))) for a in np.linspace(0, 2 * PI, 40, endpoint=False)]
    K.mesh("ptt", pt, [tuple(range(40))], pm, ES)
    K.tube("pto", [(x, y - .003, z_) for x, y, z_ in pt] + [(pt[0][0], pt[0][1] - .003, pt[0][2])], .007, INK(), ES)
    for q in (-1, 1):
        ball(INK(), ES, (-.05 + q * .045, -.066, 1.13), (.014, .004, .018))
        for k in (-1, 0, 1):
            K.tube("wsk", [(-.05 + q * .05, -.066, 1.085 + .008 * k), (-.05 + q * .19, -.066, 1.085 + .035 * k)], .0035, INK(), ES)
        K.mesh("erd", [(-.05 + q * .03 - .03, -.064, 1.20), (-.05 + q * .03 + .03, -.064, 1.20), (-.05 + q * .05, -.064, 1.255)], [(0, 1, 2)], pm, ES)
    K.tube("ptl", [(.15, -.066, 1.08), (.22, -.066, 1.12), (.20, -.066, 1.20), (.25, -.066, 1.25)], .010, INK(), ES)
    n = 16
    a, d = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, n))
    CL = K.mesh("clo", np.zeros((n * n, 3)), OK.grid(n, n), S0.TOM(), None)
    CL.modifiers.new("s", "SOLIDIFY").thickness = .008
    fm = K.pbr("t_cat", (.52, .24, .065), .95, bump=.5, bscale=50)
    CT = K.empty("cat", (1.45, 3.05, .04))
    ball(fm, CT, (0, 0, .22), (.17, .15, .24))
    HD = K.empty("chd", (0, -.06, .52), CT)
    ball(fm, HD, (0, 0, 0), .150)
    for q in (-1, 1):
        K.prim("cone", "ear", fm, HD, loc=(q * .08, 0, .145), radius1=.052, radius2=.002, depth=.115, vertices=16)
        ball(CREAM(), HD, (q * .055, -.122, .02), .038)
        for k in (-1, 0, 1):
            K.tube("cws", [(q * .05, -.145, -.045 + .01 * k), (q * .20, -.13, -.045 + .035 * k)], .0035, CREAM(), HD)
    PU = [ball(INK(), HD, (q * .055, -.155, .02), (.014, .008, .020)) for q in (-1, 1)]
    ball(S0.TOM(), HD, (0, -.150, -.025), .016)
    TL = K.tube("tal", [(0, 0, 0)] * 12, .034, fm, CT)
    b = T0.burghi()
    du = Dusty()
    MD = K.empty("mdl", (0, 0, 0))
    cyl(O.BRASS(), MD, (0, 0, -.12), .06, .015, (PI / 2, 0, 0))
    K.mesh("rbn", [(-.035, 0, 0), (.035, 0, 0), (.022, 0, -.08), (-.022, 0, -.08)], [(0, 1, 2, 3)], PETR(), MD)
    keylight(1.2, (0, 2.8, 1.4))

    def anim(t, lt, u):
        sea.put(t)
        q = .26
        k = ease(seg(u, q, q + .12))
        fl = max(0, u - q - .10) * lt / max(u, 1e-6)
        cx, cz = .38 - 1.3 * k - .5 * fl, 1.62 + .30 * math.sin(PI * k) - 1.4 * fl
        if cz < -.4:
            A.put(CL, np.full((n * n, 3), -9.))
        else:
            A.put(CL, np.stack([cx + .44 * a * (1 - .5 * k * d), 3.18 - .25 * k + .04 * np.sin(6 * a + 8 * t) * d, cz - .70 * d * (1 - .6 * k) + .10 * k * np.sin(5 * a + 4 * d)], -1).reshape(-1, 3))
        bu(T, t, lt, b, -.72, 2.85, .30, z=.04, look=(.5 - .5 * seg(u, .5, .55), .1), wide=1.05, brow=.6, tilt=.06 * math.sin(2 * t), nod=-.06, arms=(1.35 + .9 * k, 1.75 + .15 * math.sin(4 * t)), blink=lt - 1.)
        l1 = seg(u, .40, .46) * (1 - seg(u, .52, .56))
        l2 = seg(u, .54, .58) * (1 - seg(u, .64, .68))
        tn = ease(seg(u, .70, .80))
        CT.rotation_euler = (0, 0, PI * tn)
        HD.rotation_euler = (-.35 * l2, 0, -.95 * l1)
        for q_, o in zip((-1, 1), PU):
            o.location = (q_ * .055 - .012 * l1, -.155, .02 - .010 * l2)
        A.pts(TL, [(.10 + .30 * math.sin(1.6 * f), .10 + .05 * f, .06 + .42 * f * f + .05 * math.sin(6 * t + 4 * f) * f) for f in np.linspace(0, 1, 12)])
        du.put(t, (2.15, 3.75, .04), -.35, look=(-.5, .1), wide=.46, brow=.1, blink=(t % 2.4) - .4, jaw=.05, step=0, arm=.5 * seg(u, .8, .9), s=1.05)
        g = ease(seg(u, .82, .92))
        MD.location = Vector((1.55, 3.0, 1.75)).lerp(Vector((.66, 3.18, 1.55)), g) if u > .80 else (0, 0, -9)
        MD.rotation_euler = (0, .12 * math.sin(8 * t) * (1 - g), 0)
        dolly(u, (-.55, -1.05, 1.45), (.45, -.95, 1.40), (.15, 3.1, 1.0), (.42, 3.1, 1.02), 26, (-.05, .05))
        return {}
    return anim
