"""FILM 47, scene 9: the other ear.

Lines: 0 Z and there is something that puzzled them... the telescope has two ears! | 1 B just like me! a right one and a left one! | 2 Z every star passes in front of the first... and after three minutes, in front of the second! | 3 B so they heard Wow twice! | 4 Z no! only once! and in the other ear... silence! | 5 B did she fall silent before she reached it?! | 6 Z or she began after it had passed! we do not know which ear heard her! | 7 B o Wow! by which door did you come in?! | 8 Z to this day there are two places in the sky where we search!"""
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
    from circus import Lens, spot, moss, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    import ballkit as B0
    from ballkit import BigEar, CAPE, Cloud, Comet, GILD, Guests, HERS, Lady, MARB, Oven, Pulsar, Sat, Scrap, Shoe, coach, column, crown, cushion, floor47, foot, palace, prince, printout, six, stairs
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "Wikipedia"), (2, 2, "Wikipedia"), (4, 4, "Wikipedia"), (6, 6, "arXiv"), (8, 8, "arXiv")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_horns)), dict(t0=w(1) - .3, f=live(s_mine)), dict(t0=w(2) - .3, f=live(s_pass)), dict(t0=w(3) - .3, f=live(s_twice)),
            dict(t0=w(4) - .3, f=live(s_silent)), dict(t0=w(5) - .3, f=live(s_stop)), dict(t0=w(6) - .3, f=live(s_start)), dict(t0=w(7) - .3, f=live(s_door)),
            dict(t0=w(8) - .3, f=live(s_two))]


def _horn(par, loc, s=1., m=None):
    """One feed horn of the telescope, a square funnel that opens to -y, 1 wide at s = 1."""
    E = K.empty("hrn", loc, par)
    E.scale = (s,) * 3
    a, b, d = .50, .16, .85
    v = np.array([(x * a, 0, z * a) for x, z in ((-1, -1), (1, -1), (1, 1), (-1, 1))] + [(x * b, d, z * b) for x, z in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    K.mesh("hrn", v, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], m or O.BRASS(), E)
    for q in (-1, 1):
        hb(GILD(), E, (q * .50, 0, 0), (.022, .03, .522), bevel=.006)
        hb(GILD(), E, (0, .004, q * .50), (.478, .026, .020), bevel=.006)
    cyl(IRON(), E, (0, 1.0, 0), .14, .34, (PI / 2, 0, 0))
    return E


def s_horns(S, T):
    """At the focus of the big ear in the evening: two brass funnels as high as doors, side by side on a rail cart; Ziad knocks at one: a deep bong, at the other: a second bong; swallows fly out of one; the dish walls far behind."""
    P.air("ball47", 1.25)
    stars(160, 201)
    ground((.12, .14, .055), (.085, .105, .045))
    BE = BigEar((.3, 13, 0), .55)
    CT = K.empty("crt", (.45, 4.9, 0))
    hb(IRON(), CT, (0, .35, .22), (1.25, .55, .05), bevel=.01)
    for x in (-.95, .95):
        for y in (-.1, .8):
            cyl(IRON(), CT, (x, y, .12), .12, .06, (PI / 2, 0, 0), n=40)
    for y in (4.78, 5.72):
        hb(STONE(), None, (0, y, .012), (6, .04, .025), bevel=.004)
    HO = [_horn(CT, (q * .60, 0, .86), 1.12) for q in (-1, 1)]
    RG = [ring(glow("b_rng", (1, .66, .24), 1.6), None, (0, 0, -9), 1., .016, (PI / 2, 0, 0)) for _ in range(6)]
    SW = []
    for i in range(5):
        E = K.empty("swl", (0, 0, -9))
        ball(INK(), E, (0, 0, 0), (.09, .035, .03))
        w = [K.mesh("swg", np.array([(.03, 0, 0), (-.05, 0, 0), (-.06, q * .22, .05)]), [(0, 1, 2)], INK(), E) for q in (-1, 1)]
        SW.append((E, w, i))
    z = B0.ziad()
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        BE.put(.5)
        for i, h in enumerate(HO):
            k = seg(u, (.26, .56)[i], (.26, .56)[i] + .22)
            a = math.exp(-5 * k) * math.sin(34 * k) * (0 < k < 1)
            h.scale = (1.12 * (1 + .05 * a), 1.12, 1.12 * (1 - .05 * a))
        for i, o in enumerate(RG):
            j = i // 3
            e = seg(u, (.26, .56)[j] + .03 * (i % 3), (.26, .56)[j] + .24 + .03 * (i % 3))
            o.location, o.scale = ((.45 + (-.60, .60)[j], 4.80 - .45 * e, .86) if 0 < e < 1 else (0, 0, -9)), (.30 + .22 * e,) * 3
        for E, w, i in SW:
            e = seg(u, .58 + .03 * i, .98)
            E.location = (1.05 + (-.4 + .5 * i) * e, 4.8 - 1.0 * e, .9 + (1.0 + .2 * i) * e + .05 * math.sin(20 * t + i)) if e > 0 else (0, 0, -9)
            E.rotation_euler = (0, -.4, .9 + .4 * i)
            for q, m in zip((-1, 1), w):
                m.rotation_euler = (q * .7 * math.sin(24 * t + i), 0, 0)
        mv = ease(seg(u, .36, .52))
        z.location = (lerp(-1.25, -.15, mv), lerp(4.25, 3.85, mv), 0)
        kn = math.sin(PI * seg(u, .22, .28)) + math.sin(PI * seg(u, .52, .58))
        zi(T, t, z, (lerp(.52, .62, mv), lerp(.18, .30, kn), 1.02 + .10 * kn, .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.7, .5, mv), brows=.7 + .5 * kn, blink=lt - 1.9)
        dolly(u, (-.65, .0, 1.05), (.35, -.55, 1.35), (.05, 5.0, .98), (.20, 5.0, 1.08), 27, (.05, -.05))
        return {}
    return anim


def s_mine(S, T):
    """Burghi compares: his head between two mirrors, he knocks at his own coral ears: pling, pling; pulls them out: springs; screws the brass funnels on instead: now he hears everything: a snail, a star, his own oil; too loud!"""
    P.air("home47", 1.2)
    ground((.36, .18, .065), (.30, .15, .05))
    for q in (-1, 1):
        E = K.empty("mir", (.10 + q * 1.30, 4.4, 1.15))
        E.rotation_euler = (0, 0, -q * .55)
        ball(K.pbr("b_mir", (.42, .44, .34), .05, metal=1.), E, (0, 0, 0), (.42, .012, .62))
        o = ring(GILD(), E, (0, -.012, 0), 1., .055, (PI / 2, 0, 0))
        o.scale = (.43, .63, .6)
        cyl(GILD(), E, (0, 0, -.88), .035, .55)
        cyl(GILD(), E, (0, 0, -1.12), .22, .04, n=50)
    b = prince()
    FU = []
    for q in (-1, 1):
        E = K.empty("fun", (0, 0, -9))
        V.lathe("fun", [(.03, 0), (.04, .10), (.09, .24), (.20, .36), (.21, .365), (.18, .34), (.03, .1)], O.BRASS(), E, n=60).rotation_euler = (0, q * PI / 2, 0)
        FU.append((E, q))
    SN = K.empty("snl", (.95, 3.35, 0))
    ball(MUST(), SN, (0, 0, .04), (.20, .06, .045))
    ball(BRICK(), SN, (.04, 0, .16), (.13, .09, .13))
    for q in (-1, 1):
        K.tube("snh", [(-.17, q * .03, .06), (-.21, q * .04, .17)], .007, MUST(), SN)
        ball(INK(), SN, (-.21, q * .04, .18), .015)
    WV = [ring(glow("b_rng", (1, .66, .24), 1.6), None, (0, 0, -9), 1., .010, (0, 0, 0)) for _ in range(6)]
    keylight(1.25, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k1, k2 = math.sin(PI * seg(u, .08, .16)), math.sin(PI * seg(u, .20, .28))
        g = seg(u, .46, .56)
        lo = seg(u, .66, .74)
        x, y = .0, 3.55
        a = .10 * k1 - .10 * k2 + .10 * lo * math.sin(18 * t)
        bu(T, t, lt, b, x, y, .0 + .1 * math.sin(1.5 * t) * (1 - g), look=(-.7 * k1 + .7 * k2 + .6 * lo * math.sin(11 * t), 0), wide=lerp(1.0, 1.7, lo), brow=lerp(.6, 1.3, lo), tilt=a, arms=(lerp(1.8, 2.75, max(k1, g)), lerp(1.8, 2.75, max(k2, g))), blink=lt - 1.4)
        for E, q in FU:
            e = ease(seg(u, .36, .50))
            E.location = (x + q * lerp(1.0, .30, e) + .02 * lo * math.sin(30 * t), y - .02, lerp(.7, 1.34, e) + a * -q * .3) if u > .34 else (0, 0, -9)
            E.scale = (1 + .10 * lo * math.sin(26 * t),) * 3
            E.rotation_euler = (0, a, 0)
        SN.location.x = lerp(1.05, .80, u)
        for i, o in enumerate(WV):
            f = (.9 * t + i / 6) % 1
            o.location = Vector((.85, 3.3, .2)).lerp(Vector((.55, 3.5, 1.34)), f) if g > .9 else (0, 0, -9)
            o.scale, o.rotation_euler = (.04 + .14 * f,) * 3, (0, -.3, 0)
        dolly(u, (.45, -.25, 1.30), (-.15, .25, 1.40), (.05, 4.0, 1.02), (.0, 4.0, 1.12), 27, (.05, -.05))
        return {}
    return anim


def s_pass(S, T):
    """A model railway of the sky: stars sit in small open wagons on a track that runs past two funnels; at the first a lamp goes on: ding; then a sand clock turns, three strokes; at the second: ding; Ziad waves a flag as stationmaster."""
    P.air("nite47", 1.15)
    stars(280, 203)
    floor47()
    TB = K.empty("tbl", (0, 4.7, 0))
    hb(CAPE(), TB, (.2, 0, .36), (2.5, .52, .36), bevel=.02)
    hb(GILD(), TB, (.2, 0, .735), (2.55, .56, .022), bevel=.008)
    for y in (-.26, -.10):
        hb(IRON(), TB, (.2, y, .77), (2.5, .010, .012), bevel=.002)
    for i in range(28):
        hb(O.WOOD(1), TB, (-2.2 + .175 * i, -.18, .761), (.03, .13, .006), bevel=.002)
    HO, LP = [], []
    for i, x in enumerate((-.55, 1.15)):
        HO.append(_horn(TB, (x, .16, 1.02), .46))
        m = K.pbr("b_sg%d" % i, (.66, .30, .05), .4, emit=(1, .60, .16), es=.001)
        LP.append((ball(m, TB, (x, .12, 1.37), .07), m))
    SG = K.empty("sgl", (.30, 4.62, 1.0))
    for zz in (-.20, .20):
        cyl(O.WOOD(0), SG, (0, 0, zz), .12, .03)
    for q in (-1, 1):
        ball(GLASS(.10), SG, (0, 0, q * .09), .085)
        cyl(GILD(), SG, (q * .10, 0, 0), .008, .40)
    s1, s2 = ball(MUST(), SG, (0, 0, .07), (.06, .06, .04)), ball(MUST(), SG, (0, 0, -.12), (.06, .06, .03))
    WG = []
    for i in range(5):
        E = K.empty("wag", (0, 0, 0))
        hb((S0.TOM(), PETR(), MUST())[i % 3], E, (0, 0, .07), (.14, .09, .04), bevel=.01)
        for x in (-.08, .08):
            for y in (-.09, .09):
                cyl(IRON(), E, (x, y, .025), .028, .015, (PI / 2, 0, 0), n=20)
        ball(glow("b_st%d" % (i % 2), ((1, .78, .36), (1, .60, .22))[i % 2], .85), E, (0, 0, .20), .10)
        WG.append((E, Eyes(E, (0, -.092, .22), .34), i))
    FL = K.empty("flg", (0, 0, 0))
    cyl(O.WOOD(0), FL, (0, 0, .12), .010, .42)
    hb(GREEN(2), FL, (.13, 0, .25), (.12, .004, .08), bevel=.002)
    z = B0.ziad((-1.55, 3.75, 0))
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        q = lerp(0, 1, seg(u, .04, .97))
        for E, ey, i in WG:
            x = -2.0 + 4.9 * q - .36 * i + .30
            E.location = (x, 4.52, .775)
            ey.put(look=(.5, .1), wide=1.1, blink=t + i)
        x0 = -2.0 + 4.9 * q + .30
        for (o, m), x in zip(LP, (-.55, 1.15)):
            d = abs(min((x0 - .36 * i - x for i in range(5)), key=abs))
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.2 * max(0, 1 - d / .09)
        f = seg(u, .34, .70)
        SG.rotation_euler = (0, PI * ease(seg(u, .30, .38)), 0)
        s1.scale, s2.scale = (.06, .06, .012 + .034 * f), (.06, .06, .046 - .034 * f)
        w = math.sin(PI * seg(u, .02, .12)) + math.sin(PI * seg(u, .30, .42)) + math.sin(PI * seg(u, .74, .86))
        zi(T, t, z, (.44, -.18, 1.20 + .28 * w, .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.60, brows=.7 + .3 * w, blink=lt - 1.6)
        FL.location, FL.rotation_euler = (-1.55 + .46, 3.75 - .24, 1.22 + .28 * w), (0, .3 * math.sin(7 * t) * w, .2)
        dolly(u, (-.65, .45, 1.10), (.45, .15, 1.35), (-.35, 4.6, .98), (.30, 4.6, 1.0), 27, (.05, -.05))
        return {}
    return anim


def s_twice(S, T):
    """Burghi draws his logic with cream on a cake: ear plus ear is two Wows; he pulls two golden shoes out from under two silver domes like a magician; the second one is made of cake and bends; he licks the evidence."""
    palace(.95, True, garland=False)
    b = prince()
    hb(CREAM(), None, (.45, 4.0, .38), (1.15, .30, .38), bevel=.03)
    hb(CAPE(), None, (.45, 3.985, .72), (1.18, .33, .05), bevel=.02)
    sh, s2 = Shoe(), Shoe()
    DM = []
    for x in (.0, 1.0):
        E = K.empty("dom", (0, 0, 0))
        V.lathe("dom", [(.40, 0), (.39, .10), (.30, .25), (.14, .33), (0, .35)], K.pbr("b_slv", (.66, .62, .48), .16, metal=.35, coat=.8), E, n=90)
        ball(GILD(), E, (0, 0, .39), .045)
        cyl(K.pbr("b_slv", (.66, .62, .48), .16, metal=.35, coat=.8), None, (x, 3.95, .775), .42, .02, n=90)
        DM.append((E, x))
    CK = [ball(CREAM(), None, (0, 0, -9), .05) for _ in range(9)]
    U1 = U.number("2", .42, GILD(), None, (0, 0, -9), ext=.05)
    gs = Guests(14, 58)
    keylight(1.25, (0, 2.8, 1.3))

    def anim(t, lt, u):
        gs.put(t, .8, wide=1.4)
        k = [ease(seg(u, .18, .32)), ease(seg(u, .42, .56))]
        for (E, x), e in zip(DM, k):
            E.location, E.rotation_euler = (x + .30 * e, 3.95 + .5 * e, .785 + 1.15 * e), (0, .55 * e, 0)
        mel = seg(u, .66, .90)
        sh.put((.0, 3.95, .80), (0, 0, .3), 1.15, (3 * t) % 7)
        s2.put((1.0, 3.95, .80), (.0, .25 * mel, .3), 1.15, -1)
        s2.E.scale = (1.15 * (1 + .35 * mel), 1.15 * (1 + .35 * mel), 1.15 * (1 - .50 * mel)) if hasattr(s2, "E") else (1, 1, 1)
        for i, o in enumerate(CK):
            a = 2.4 * i
            o.location = (1.0 + .30 * math.cos(a), 3.95 + .20 * math.sin(a), .80 + .02 * i * (1 - mel)) if k[1] > .2 else (0, 0, -9)
            o.scale = (.05 + .04 * mel, .05 + .04 * mel, .045)
        g = seg(u, .56, .64) * (1 - seg(u, .84, .92))
        U1.location, U1.scale = ((.5, 4.3, 1.75) if g > 0 else (0, 0, -9)), (max(.001, g),) * 3
        bu(T, t, lt, b, -.95, 3.55, .70, look=(.6, -.3 * mel), wide=lerp(1.1, 1.6, mel), brow=lerp(.8, -.2, mel), tilt=.07 * math.sin(4 * t), arms=(1.8, lerp(2.0, 2.65, k[0]) - .4 * mel), blink=lt - 1.7)
        dolly(u, (-.45, .05, 1.25), (.25, -.15, 1.35), (.0, 4.0, 1.0), (.15, 4.0, 1.02), 27, (-.05, .05))
        return {}
    return anim


def s_silent(S, T):
    """Two funnels as huge as cave mouths at night: through the left the lady of light steps, the whole funnel glows; the right one is black; Ziad goes in with a lamp: cobwebs, a sleeping mouse in a matchbox, a little sign with a finger on lips."""
    P.air("nite47", 1.0)
    stars(240, 205)
    floor47()
    h1, h2 = _horn(None, (-.95, 5.6, 1.25), 1.75, K.pbr("b_hb1", (.50, .28, .07), .5, metal=.2)), _horn(None, (1.10, 5.6, 1.25), 1.75, K.pbr("b_hb2", (.20, .12, .045), .8))
    assert h1 and h2
    ld = Lady(60)
    L1 = K.light("POINT", (-.95, 5.7, 1.2), 0, (1, .70, .30), .3)
    CB = []
    c0 = Vector((1.62, 5.55, 1.75))
    for i in range(6):
        a = PI + .10 + .26 * i
        K.tube("web", [tuple(c0), (c0.x + .55 * math.cos(a), 5.55, c0.z + .55 * math.sin(a))], .004, CREAM(), None)
    for r in (.15, .28, .42, .53):
        K.tube("web", [(c0.x + r * math.cos(PI + .10 + .13 * i), 5.55, c0.z + r * math.sin(PI + .10 + .13 * i)) for i in range(11)], .0035, CREAM(), None)
    MX = K.empty("mtb", (.88, 5.45, .42))
    hb(S0.TOM(), MX, (0, 0, .04), (.17, .09, .04), bevel=.008)
    hb(CREAM(), MX, (0, -.01, .085), (.12, .07, .012), bevel=.008)
    mm = K.pbr("b_mou", (.34, .24, .13), .8, sss=.3)
    ball(mm, MX, (.02, 0, .12), (.10, .06, .055))
    HD = ball(mm, MX, (-.10, -.02, .13), (.055, .045, .042))
    for q in (-1, 1):
        ball(BRICK(), MX, (-.085, -.02 + q * .035, .175), (.026, .012, .028))
    K.tube("mtl", [(.11, 0, .12), (.19, -.05, .10), (.17, -.12, .06)], .008, mm, MX)
    ZZ = [U.number("z", .13, MUST(), None, (0, 0, -9), ext=.01) for _ in range(3)]
    z = B0.ziad()
    LA = K.empty("lan", (0, 0, 0))
    cyl(IRON(), LA, (0, 0, .0), .055, .02)
    cyl(glow("b_lmp", (1, .72, .30), 1.5), LA, (0, 0, .07), .040, .11)
    cyl(IRON(), LA, (0, 0, .135), .055, .02)
    ring(IRON(), LA, (0, 0, .18), .04, .006, (PI / 2, 0, 0))
    ll = K.light("POINT", (0, 0, 0), 0, (1, .72, .36), .08)
    keylight(.80, (0, 2.8, 1.3))
    assert HD

    def anim(t, lt, u):
        g = seg(u, .0, .12) * (1 - seg(u, .30, .42))
        L1.data.energy = 130 * g
        ld.put(t, (-.95, lerp(6.1, 5.2, seg(u, 0, .4)), .45), .85 * max(.01, g), g, turn=1.5 * t, arms=.7)
        k = ease(seg(u, .30, .62))
        x = lerp(-.25, .38, k)
        z.location = (x, lerp(3.6, 4.35, k), 0)
        zi(T, t, z, (lerp(.34, .46, k), lerp(-.20, .10, k), lerp(1.0, 1.10, k), .1, .3), (-.28, -.24, lerp(1.0, 1.35, seg(u, .74, .8)), -.1, .3), 1, yaw=lerp(-.35, .8, k), pitch=.06 * k, brows=lerp(1.0, .4, k), blink=lt - 2.)
        LA.location = Vector(z.location) + Vector((lerp(.34, .48, k), lerp(-.26, .06, k), lerp(.80, .90, k)))
        ll.location, ll.data.energy = Vector(LA.location) + Vector((0, -.10, .1)), 26 * seg(u, .30, .40)
        for i, o in enumerate(ZZ):
            f = (.45 * t + i / 3) % 1
            o.location = (.75 - .10 * f, 5.40, .70 + .55 * f) if u > .4 else (0, 0, -9)
            o.scale = (.5 + .6 * f,) * 3
        dolly(u, (-.35, -.45, 1.05), (.45, .55, 1.15), (-.10, 5.2, 1.10), (.55, 5.2, .92), 26, (.05, -.05))
        return {}
    return anim


def s_stop(S, T):
    """Burghi's first idea on a toy stage: the lady runs along a line towards the second ear, singing, the lamp of her song runs down like a candle; one step before the funnel: pff, out; only a small smoke ring drifts into it; Burghi cries a drop of oil."""
    P.air("ball47", 1.0)
    floor47()
    ST = K.empty("stg", (.25, 5.0, 0))
    hb(O.WOOD(0), ST, (0, 0, .42), (1.75, .55, .42), bevel=.02)
    hb(GILD(), ST, (0, -.56, .80), (1.75, .02, .05), bevel=.008)
    for q in (-1, 1):
        for i in range(4):
            K.tube("cur", [(q * (1.70 - .11 * i), -.35, 2.5), (q * (1.72 - .11 * i), -.38, 1.7), (q * (1.70 - .08 * i), -.35, .84)], .075, S0.TOM(), ST)
    for i in range(9):
        ball(S0.TOM(), ST, (-1.6 + .4 * i, -.38, 2.45), (.24, .07, .20))
    hb(PETR(), ST, (0, .50, 1.6), (1.6, .02, .85), bevel=.005)
    for i in range(12):
        ball(glow("b_spk", (1, .76, .36), 2.2), ST, (-1.4 + .25 * i, .47, 1.55 + .5 * math.sin(2.3 * i)), .014)
    for x in (-1.10, 1.12):
        _horn(ST, (x, -.05, 1.18), .52)
    ld = Lady(40)
    SM = [ring(CREAM(), None, (0, 0, -9), 1., .16, (0, PI / 2, 0)) for _ in range(2)]
    b = prince()
    TR = ball(K.pbr("b_oil", (.62, .28, .03), .08, coat=1.), None, (0, 0, -9), (.03, .03, .045))
    ll = K.light("POINT", (0, 4.5, 1.3), 0, (1, .72, .32), .2)
    keylight(1.0, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = seg(u, .06, .56)
        x = .25 - 1.0 + 1.62 * k
        g = (1 - .55 * k) * (1 - seg(u, .56, .60))
        ld.put(t, (x, 4.72, .84 + .03 * abs(math.sin(9 * t))) if g > 0 else (0, 0, -9), .78, max(.02, g), turn=.5 * math.sin(4 * t), arms=.6)
        ll.location, ll.data.energy = (x, 4.3, 1.3), 40 * g
        f = seg(u, .60, .92)
        for i, o in enumerate(SM):
            e = min(1, max(0, f * 1.2 - .2 * i))
            o.location = (x + .08 + .62 * e, 4.72 - .1, 1.22 + .02 * math.sin(5 * t)) if 0 < e < 1 else (0, 0, -9)
            o.scale = (.05 + .06 * e,) * 3
        s = seg(u, .60, .68)
        bu(T, t, lt, b, -.98, 3.35, .85, look=(.6, .05), wide=lerp(1.0, 1.4, s), brow=lerp(.3, 1.3, s), tilt=lerp(.03 * math.sin(3 * t), .16, s), arms=(1.8 + .4 * s, 2.0 + .5 * s), blink=lt - 1.5)
        h = Vector(b.location) + Vector((.13, -.30, 1.25))
        e = seg(u, .74, .90)
        TR.location = h + Vector((0, -.02, -.02 - 1.1 * e * e)) if 0 < e < 1 else (0, 0, -9)
        dolly(u, (-.35, -.35, 1.15), (.20, .35, 1.30), (.0, 4.8, 1.12), (.05, 4.7, 1.14), 27, (-.05, .05))
        return {}
    return anim


def s_start(S, T):
    """The same toy stage from behind the scenes, played backwards: Ziad as stage hand pulls ropes: the first ear rolls by: dark; then he lights the lady with a match the size of a broom; she sings into the second; he shrugs: left or right? both arms up like scales."""
    P.air("home47", 1.0)
    ground((.36, .18, .065), (.30, .15, .05))
    for i in range(5):
        x = -2.6 + 1.3 * i
        hb(O.WOOD(1), None, (x, 6.4, 1.5), (.04, .04, 1.5), bevel=.005)
        hb(CREAM(), None, (x + .65, 6.45, 1.5), (.60, .015, 1.35), bevel=.004)
        for q in (-1, 1):
            hb(O.WOOD(1), None, (x + .65, 6.41, 1.5 + q * .8), (.62, .02, .03), (0, q * .5, 0), bevel=.004)
    RO = [K.tube("rop", [(0, 0, 0)] * 6, .012, MUST(), None) for _ in range(2)]
    CT = K.empty("crt", (0, 5.2, 0))
    hb(O.WOOD(0), CT, (0, .1, .25), (1.45, .40, .05), bevel=.01)
    for x in (-1.2, 0, 1.2):
        cyl(IRON(), CT, (x, -.28, .12), .12, .05, (PI / 2, 0, 0), n=40)
    for x in (-.85, .85):
        _horn(CT, (x, .0, .78), .85)
    ld = Lady(50)
    z = B0.ziad()
    MC = K.empty("mch", (0, 0, 0))
    hb(O.WOOD(1), MC, (0, 0, .32), (.018, .018, .36), bevel=.004)
    ball(S0.TOM(), MC, (0, 0, .70), (.045, .045, .06))
    FL = ball(glow("b_cfl", (1, .62, .18), 2.4), MC, (0, 0, .80), (.045, .045, .10))
    ll = K.light("POINT", (.4, 4.4, 1.2), 0, (1, .72, .32), .2)
    WV = [ring(glow("b_rng", (1, .66, .24), 1.6), None, (0, 0, -9), 1., .016, (.9, 0, 0)) for _ in range(5)]
    keylight(1.05, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .04, .34))
        CT.location = (lerp(2.35, -.10, k), 5.2, 0)
        for i, o in enumerate(RO):
            A.pts(o, [tuple(Vector((-1.0 + .1 * i, 3.65, 1.05 - .1 * i)).lerp(Vector((CT.location.x - 1.45, 5.1, .30)), q) - Vector((0, 0, .15 * math.sin(PI * q)))) for q in np.linspace(0, 1, 6)] if u < .38 else [(0, 0, -9)] * 6)
        li = seg(u, .46, .54)
        g = seg(u, .74, .82)
        on = li
        ld.put(t, (.75, 4.25, .02) if on > 0 else (0, 0, -9), .95 * max(.02, ease(on)), on, turn=1.5 * t, arms=.8)
        ll.data.energy = 46 * on
        z.location = (lerp(-1.10, -.55, seg(u, .36, .46)), 3.6, 0)
        pl = math.sin(9 * t) * (u < .34)
        a = Vector((lerp(.20 + .06 * pl, .52, seg(u, .38, .46)), lerp(-.32, -.10, seg(u, .38, .46)), lerp(1.02, .98, seg(u, .38, .46))))
        r_ = lerp(0, .22 * math.sin(3.4 * t), g)
        zi(T, t, z, (lerp(a.x, .50, g), lerp(a.y, -.16, g), lerp(a.z, 1.22 + r_, g), .1, .8 * g + .2), (lerp(-.10 + .06 * pl, -.50, g), lerp(-.34, -.16, g), lerp(.95, 1.22 - r_, g), -.1, .8 * g + .2), 1, yaw=lerp(.55, .1, g), brows=lerp(.6, 1.3, g), lean=-.08 * abs(pl), tilt=.12 * r_ / .22 * g, blink=lt - 1.9)
        mk = (.40 < u < .74)
        MC.location = Vector(z.location) + Vector((.54, -.14, .72)) if mk else (0, 0, -9)
        MC.rotation_euler = (-.3, lerp(-.2, .85, seg(u, .42, .50)), 0)
        FL.scale = (.045, .045, .10 + .02 * math.sin(19 * t)) if u < .60 else (.001,) * 3
        for i, o in enumerate(WV):
            f = (.8 * t + i / 5) % 1
            o.location = Vector((.75, 4.3, 1.0)).lerp(Vector((.75, 5.1, .82)), f) if on >= 1 else (0, 0, -9)
            o.scale = (.10 + .25 * f,) * 3
        dolly(u, (.45, -.35, 1.05), (-.20, -.05, 1.40), (.10, 4.6, .92), (.02, 4.5, 1.02), 27, (.05, -.05))
        return {}
    return anim


def s_door(S, T):
    """The palace has two doors, left and right, both ajar, before each a row of golden footprints; Burghi rolls from one to the other, his magnifying glass makes his eye as big as a plate; he compares the prints: the same; he runs in a circle, dizzy."""
    palace(.95, False)
    for x in (-.95, 1.35):
        hb(glow("b_dor", (1, .66, .28), .9), None, (x, 5.72, .95), (.44, .02, .95), bevel=.01)
        for q in (-1, 1):
            hb(GILD(), None, (x + q * .50, 5.68, .98), (.05, .06, 1.0), bevel=.01)
        hb(GILD(), None, (x, 5.68, 1.99), (.56, .064, .05), bevel=.01)
        D_ = K.empty("dor", (x + (.45 if x > 0 else -.45), 5.62, 0))
        q = -1 if x > 0 else 1
        hb(PETR(), D_, (q * .45, 0, .95), (.44, .03, .94), bevel=.015)
        ball(GILD(), D_, (q * .78, -.05, .92), .045)
        D_.rotation_euler = (0, 0, -q * .75)
        for i in range(6):
            for w in ((0, 0, .055, .10), (0, .15, .030, .035)):
                ball(GILD(), None, (x + .09 * (-1) ** i - .15 * (x / 1.2) * i * .35 + w[0], 5.2 - .33 * i + w[1], .012), (w[2], w[3], .008))
    b = prince()
    MG = K.empty("mag", (0, 0, 0))
    ring(GILD(), MG, (0, 0, 0), .27, .026, (PI / 2, 0, 0))
    ball(GLASS(.06), MG, (0, 0, 0), (.26, .02, .26))
    cyl(O.WOOD(0), MG, (0, 0, -.40), .026, .28)
    BE = ball(CREAM(), MG, (0, .06, 0), (.245, .015, .245))
    BP = ball(INK(), MG, (0, .035, 0), (.10, .015, .10))
    SR = [(ball(MUST(), None, (0, 0, -9), .045), i) for i in range(5)]
    keylight(1.2, (0, 2.8, 1.3))
    assert BE

    def anim(t, lt, u):
        w = seg(u, .06, .58) * 3
        i = int(min(2.99, w))
        f = ease(seg(w - i, .35, 1.)) if w < 3 else 1.
        XS = (-.80, 1.0, -.80, 1.0)
        x = lerp(XS[i], XS[i + 1], f)
        dz = seg(u, .60, .96)
        a = 5 * PI * dz
        if dz > 0:
            x, y = .10 + .9 * math.cos(a), 3.9 - .35 * math.sin(a)
        else:
            y = 3.9
        d = math.copysign(1, XS[i + 1] - XS[i]) * math.sin(PI * f) if dz == 0 else 0
        bu(T, t, lt, b, x, y, .7 * d + (a * .5 if dz > 0 else 0) * 0 + .35 * math.sin(a), z=.03 * abs(math.sin(9 * t)), look=(.4 * math.sin(3 * t), -.3 * (dz == 0)), wide=1.3 + .4 * dz, brow=lerp(-.3, 1.2, dz), tilt=.12 * d + .22 * dz * math.sin(8 * t), nod=.05, arms=(1.8 + .6 * dz, 2.35 + .3 * dz), blink=lt - 1.3)
        if dz == 0:
            MG.location, MG.rotation_euler = (x + .20, y - .42, 1.32), (0, .06 * math.sin(4 * t), 0)
            BP.location = (.08 * math.sin(4 * t), .035, -.05)
        else:
            MG.location, MG.rotation_euler = (-1.25, 3.3, .04), (PI / 2, 0, .5)
        for o, j in SR:
            q = 6 * t + 2 * PI * j / 5
            o.location = (x + .30 * math.cos(q), y + .22 * math.sin(q), 1.78 + .03 * math.sin(2 * q)) if dz > .5 else (0, 0, -9)
        dolly(u, (.35, -.55, 1.05), (-.25, -.25, 1.45), (.10, 4.4, 1.0), (.12, 4.3, 1.0), 26, (-.05, .05))
        return {}
    return anim


def s_two(S, T):
    """The night sky as a chart on a big slanted desk: two small gold flags stick in it a hand apart, from each a thread goes up into the real sky to two dark spots between the stars; Ziad sits on the desk's edge, a lamp, his telescope turns from one to the other."""
    P.air("nite47", 1.25)
    stars(420, 211)
    ground((.12, .14, .055), (.085, .105, .045))
    DK = K.empty("dsk", (.25, 4.35, .62))
    DK.rotation_euler = (.42, 0, 0)
    hb(O.WOOD(0), DK, (0, 0, -.03), (1.15, .60, .03), bevel=.01)
    hb(PETR(), DK, (0, 0, .004), (1.05, .52, .008), bevel=.002)
    r = random.Random(17)
    for i in range(70):
        ball(CREAM(), DK, (r.uniform(-1, 1), r.uniform(-.47, .47), .014), r.uniform(.006, .015))
    for i in range(6):
        K.tube("chl", [(-1.0 + .4 * i, -.50, .013), (-1.0 + .4 * i, .50, .013)], .003, GILD(), DK)
    for x in (-.95, 1.35):
        for y in (4.0, 4.75):
            cyl(O.WOOD(0), None, (x, y, .30), .03, .62 + .25 * (y > 4.5))
    FG = []
    for x in (-.02, .42):
        E = K.empty("flg", (x, .12, .01), DK)
        cyl(GILD(), E, (0, 0, .13), .008, .26)
        hb(S0.TOM(), E, (.07, 0, .21), (.065, .004, .045), bevel=.002)
        FG.append(E)
    TH = [K.tube("thr", [(0, 0, 0)] * 24, .007, GILD(), None) for _ in range(2)]
    SP = []
    for x, zz in ((.45, 3.55), (1.75, 3.85)):
        o = ring(glow("b_rng", (1, .66, .24), 1.6), None, (x, 11, zz), .34, .016, (PI / 2, 0, 0))
        SP.append((o, x, zz))
    TS = K.empty("tsc", (1.55, 3.7, .95))
    for q in range(3):
        a = 2 * PI * q / 3
        K.tube("leg", [(1.55, 3.7, .95), (1.55 + .30 * math.cos(a), 3.7 + .30 * math.sin(a), 0)], .018, O.WOOD(1), None)
    cyl(GILD(), TS, (0, .12, 0), .07, .62, (PI / 2, 0, 0), n=40)
    cyl(O.BRASS(), TS, (0, .45, 0), .085, .08, (PI / 2, 0, 0), n=40)
    cyl(INK(), TS, (0, -.22, 0), .045, .08, (PI / 2, 0, 0), n=40)
    z = B0.ziad((-.95, 3.55, 0))
    K.light("POINT", (-.35, 3.9, 1.35), 14, (1, .74, .42), .1)
    keylight(1.05, (0, 2.8, 1.3))

    def anim(t, lt, u):
        for i, (o, (rg, x, zz)) in enumerate(zip(TH, SP)):
            k = ease(seg(u, .20 + .18 * i, .50 + .18 * i))
            a = Vector((.25 + (-.02, .42)[i], 4.42, .92))
            c = Vector((x, 11, zz - .34))
            A.pts(o, [tuple(a.lerp(c, k * q) + Vector((0, 0, .35 * math.sin(PI * k * q)))) for q in np.linspace(0, 1, 24)] if k > 0 else [(0, 0, -9)] * 24)
            s = ease(seg(u, .46 + .18 * i, .54 + .18 * i)) * (1 + .06 * math.sin(4 * t + 2 * i))
            rg.scale = (max(.001, s),) * 3
        w = .5 + .5 * math.sin(1.3 * t)
        TS.rotation_euler = (.42, 0, lerp(.18, -.02, w))
        g = seg(u, .22, .34)
        zi(T, t, z, (lerp(.42, .46, g), lerp(-.05, -.18, g), lerp(1.05, 1.42, g), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.60, pitch=lerp(.08, -.14, g), brows=lerp(.4, .9, g), blink=lt - 1.8)
        dolly(u, (-.35, .15, 1.35), (.25, -.65, 1.35), (.05, 4.6, 1.02), (.15, 5.6, 1.62), 25, (.05, -.05))
        return {}
    return anim
