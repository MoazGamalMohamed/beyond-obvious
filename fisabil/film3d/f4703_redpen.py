"""FILM 47, scene 3: the red pen.

Lines: 0 B and who saw her first? | 1 Z Jerry Ehman! he helped the observatory without pay! | 2 B a bicycle brings him the papers of the stars? I want this job! | 3 Z he sat at his kitchen table... reading pages of numbers! | 4 B one... two... one... one... I am falling asleep! | 5 Z then he saw six marks... he had never seen their like before! | 6 B and what did he do? did he fall off the chair? | 7 Z he took a red pen... and wrote beside them... wow! | 8 B wow? a lovely name for a princess! where are you, Wow?"""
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
SOURCES = [(1, 1, "Wikipedia"), (2, 2, "NPR"), (3, 3, "NPR"), (7, 7, "NPR")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_street)), dict(t0=w(1) - .3, f=live(s_man)), dict(t0=w(2) - .3, f=live(s_bike)), dict(t0=w(3) - .3, f=live(s_table)),
            dict(t0=w(4) - .3, f=live(s_sleep)), dict(t0=w(5) - .3, f=live(s_six)), dict(t0=w(6) - .3, f=live(s_chair)), dict(t0=w(7) - .3, f=live(s_pen)),
            dict(t0=w(8) - .3, f=live(s_name))]


def _jerry(s=1.):
    """The volunteer: a friendly man with glasses."""
    return Z.folk("clerk1", (0, 0, 0))


def _kitchen(night=False):
    """A kitchen of the seventies: mustard tiles, a round window, a lamp over a table; returns the lamp shade."""
    P.air("nite47" if night else "home47", 1.15)
    hb(K.pbr("b_kfl", (.42, .24, .10), .4, coat=.4, col2=(.34, .18, .07), cscale=4), None, (0, 4, -.03), (5, 4, .03), bevel=0)
    hb(K.pbr("b_kwl", (.24, .30, .15), .8, bump=.2, bscale=20), None, (0, 6.2, 1.8), (5, .06, 1.8), bevel=0)
    tm = [K.pbr("b_til%d" % i, c, .25, coat=.7) for i, c in enumerate(((.66, .42, .10), (.58, .34, .07), (.72, .55, .28)))]
    r = random.Random(2)
    for i in range(20):
        for j in range(3):
            hb(tm[r.randrange(3)], None, (-3.8 + .4 * i, 6.12, 1.0 + .4 * j), (.19, .02, .19), bevel=.012)
    hb(O.WOOD(0), None, (-2.2, 5.8, .42), (1.4, .34, .42), bevel=.02)
    hb(CREAM(), None, (-2.2, 5.78, .87), (1.45, .38, .03), bevel=.01)
    V.lathe("ket", [(.0, 0), (.17, .0), (.19, .10), (.12, .24), (.05, .27), (.03, .32), (0, .33)], S0.TOM(), None, n=60).location = (-2.6, 5.7, .90)
    for i in range(5):
        V.lathe("jar", [(0, 0), (.085, 0), (.09, .20), (.06, .24), (.07, .27), (0, .28)], (MUST(), PETR(), CREAM(), S0.TOM(), MUST())[i], None, n=40).location = (-1.9 + .26 * i, 5.75, .90)
    cyl(GILD(), None, (1.9, 6.12, 2.35), .58, .06, (PI / 2, 0, 0), n=80)
    cyl(glow("b_wn%d" % night, (.030, .055, .050) if night else (1, .66, .30), .9), None, (1.9, 6.08, 2.35), .50, .06, (PI / 2, 0, 0), n=80)
    LS_ = V.lathe("lsh", [(.05, .22), (.10, .20), (.34, 0), (.33, 0), (.09, .18)], S0.TOM(), None, n=70)
    LS_.location = (.15, 3.7, 2.15)
    cyl(INK(), None, (.15, 3.7, 3.4), .008, 2.1)
    ball(glow("b_lmp", (1, .72, .30), 1.5), None, (.15, 3.7, 2.17), .075)
    K.light("POINT", (.15, 3.6, 2.0), 70, (1, .74, .42), .10)
    return LS_


def _table(x=.15, y=3.7, r=.95):
    cyl(O.WOOD(1), None, (x, y, .74), r, .06, n=90)
    cyl(O.WOOD(0), None, (x, y, .37), .07, .74)
    cyl(O.WOOD(0), None, (x, y, .03), .34, .05)


def s_street(S, T):
    """A quiet street in the morning, 1977: the pumpkin coach parks between two long tin cars, a parking ticket already on it; Burghi knocks at doors with the shoe on the cushion, a dog tries it on first; Ziad reads house numbers."""
    P.air("day47", 1.1)
    ground((.30, .30, .075), (.17, .24, .050))
    hb(K.pbr("b_rod", (.23, .165, .10), .9, bump=.5, bscale=20), None, (0, 3.4, .0), (9, .95, .03), bevel=0)
    for i in range(5):
        house((-5.4 + 2.6 * i, 8.2, 0), 1.15, i % 3)
    coach(None, (1.45, 4.0, .03), .85)
    CR_ = K.empty("car", (-1.9, 4.2, .03))
    cm = K.pbr("b_car", (.62, .36, .07), .2, coat=1.)
    hb(cm, CR_, (0, 0, .33), (.92, .34, .15), bevel=.09)
    hb(cm, CR_, (.05, 0, .55), (.45, .30, .14), bevel=.10)
    hb(PETR(), CR_, (.05, -.302, .56), (.38, .006, .085), bevel=.02)
    for x in (-.55, .55):
        cyl(INK(), CR_, (x, -.30, .16), .15, .10, (PI / 2, 0, 0), n=40)
        cyl(CREAM(), CR_, (x, -.36, .16), .07, .02, (PI / 2, 0, 0), n=40)
    tk = hb(CREAM(), None, (1.28, 3.42, 1.05), (.055, .004, .085), (0, .2, 0), bevel=.004)
    assert tk
    D_ = K.empty("dog", (.55, 2.95, .03))
    fm = K.pbr("b_dog", (.40, .20, .070), .8, sss=.3, bump=.5, bscale=30)
    ball(fm, D_, (0, 0, .26), (.24, .13, .14))
    H1 = K.empty("dgh", (-.24, -.02, .42), D_)
    ball(fm, H1, (0, 0, 0), (.13, .12, .12))
    ball(CREAM(), H1, (-.10, -.03, -.035), (.085, .065, .055))
    ball(INK(), H1, (-.175, -.03, -.015), .026)
    for q in (-1, 1):
        ball(LEATHER(), H1, (.03, q * .11, .02), (.05, .025, .10), (q * .3, 0, 0))
        for x in (-.15, .15):
            cyl(fm, D_, (x, q * .07, .10), .032, .22)
    de = Eyes(H1, (-.055, -.105, .055), .38, rot=(0, 0, -.6))
    TL = K.tube("dgt", [(.22, 0, .32), (.30, 0, .44), (.34, 0, .56)], .022, fm, D_, [1, .8, .5])
    b = prince()
    sh, cu = Shoe(), cushion()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        TL.rotation_euler = (0, 0, .5 * math.sin(16 * t))
        k = ease(seg(u, .0, .34))
        q = seg(u, .45, .55)
        x = lerp(-1.7, -.72, k)
        bu(T, t, lt, b, x, 2.85, lerp(.8, .45, q), look=(.6, lerp(.1, -.6, q)), wide=lerp(1.1, 1.5, q), brow=.6, tilt=.05 * math.sin(5 * t), arms=(1.8, 1.9), blink=lt - 1.1)
        h = lerp(.92, .60, q)
        cu.location, cu.scale = (x + .48, 2.56, h), (.8,) * 3
        sh.put((x + .48, 2.56, h + .085), (0, 0, -1.2), .95, (2 * t) % 7)
        D_.location = (lerp(1.5, .52, ease(seg(u, .25, .48))), 2.72, .03 + .05 * abs(math.sin(10 * t)) * (u < .48))
        H1.rotation_euler = (0, .25 * math.sin(8 * t) * (u > .55), 0)
        de.put(look=(-.6, .1), wide=1.2, blink=t)
        dolly(u, (.45, -.55, 1.35), (.05, -.05, 1.20), (-.05, 3.8, 1.05), (-.05, 3.5, .85), 27, (.05, -.05))
        return {}
    return anim


def s_man(S, T):
    """A portrait gallery of one: a golden frame on a mustard wall, in it a man with glasses and rolled up sleeves; he steps out of it, over the edge, with a stack of paper; Ziad takes his coat; a jar for his wages: in it only a paper star."""
    _kitchen()
    F = K.empty("frm", (.55, 4.5, 1.35))
    for q in (-1, 1):
        hb(GILD(), F, (q * .72, 0, 0), (.06, .06, 1.01), bevel=.02)
        hb(GILD(), F, (0, .004, q * .95), (.70, .05, .06), bevel=.02)
    f = _jerry()
    st_ = K.empty("stk", (0, 0, 0))
    r = random.Random(3)
    for i in range(12):
        hb(CREAM(), st_, (r.uniform(-.01, .01), r.uniform(-.01, .01), .018 * i), (.17, .13, .007), (0, 0, r.uniform(-.06, .06)), bevel=0)
    V.lathe("wjr", [(.0, 0), (.13, 0), (.14, .26), (.10, .30), (.10, .33)], GLASS(.09), None, n=60).location = (1.55, 3.4, .62)
    cyl(O.WOOD(0), None, (1.55, 3.4, .31), .22, .62, n=60)
    for j in range(5):
        a = PI / 2 + 2 * PI * j / 5
        ball(MUST(), None, (1.55 + .045 * math.cos(a), 3.38, .73 + .045 * math.sin(a)), (.034, .012, .034))
    z = B0.ziad((-1.05, 3.3, 0))
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .22, .50))
        hop = .16 * math.sin(PI * k)
        f.R.location, f.R.rotation_euler = (.55, lerp(4.75, 3.65, k), lerp(.34, 0, k) + hop), (0, 0, .05)
        f.pose(t, look=(lerp(0, -.3, k), 0), wide=1.1, brow=.6, tilt=.04 * math.sin(2 * t), blink=lt - 1.5, a=(.22, -.36, .74), b=(-.22, -.36, .74))
        st_.location = Vector(f.R.location) + Vector((0, -.36, .66))
        g = ease(seg(u, .52, .66))
        zi(T, t, z, (lerp(.30, .52, g), -.30, lerp(1.0, 1.22, g), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.55, brows=.8, blink=lt - .8)
        dolly(u, (.25, -.35, 1.45), (-.20, .10, 1.30), (.15, 4.0, 1.22), (.10, 3.7, 1.12), 27, (-.04, .04))
        return {}
    return anim


def s_bike(S, T):
    """Down a green hill comes a bicycle with a pile of paper as high as a chimney; it is Burghi himself who rides it, on his own wheel with handlebars, sheets fly off behind him like gulls, he rings, a cat jumps off the wall."""
    P.air("day47", 1.15)
    ground((.30, .30, .075), (.17, .24, .050))
    RD = K.mesh("rod", np.array([(x, 3.3 + .5 * math.sin(.55 * x) + q, .035) for q in (-.55, .55) for x in np.linspace(-9, 9, 60)]), OK.grid(60, 2), K.pbr("b_rod", (.40, .28, .13), .9, bump=.5, bscale=20), None)
    assert RD
    TR_ = []
    for i in range(10):
        x = -9 + 2 * i
        cyl(O.WOOD(0), None, (x, 6.4 + .5 * (i % 2), .6), .09, 1.2)
        for j in range(4):
            ball(GREEN(j), None, (x + .35 * math.cos(1.6 * j), 6.4 + .5 * (i % 2), 1.45 + .25 * (j % 2)), (.48, .42, .42))
        TR_.append(x)
    b = prince()
    BK = K.empty("bik", (0, 0, 0))
    K.tube("bik", [(-.10, -.32, .62), (.0, -.42, .66), (.10, -.42, .66), (.16, -.32, .60)], .016, IRON(), BK)
    K.tube("bik", [(0, -.40, .65), (0, -.20, .40), (0, 0, .24)], .018, S0.TOM(), BK)
    BL = ball(GILD(), BK, (.10, -.44, .70), .035)
    CT = K.empty("bct", (0, .52, .0), BK)
    hb(O.WOOD(1), CT, (0, 0, .30), (.24, .22, .03), bevel=.01)
    for q in (-1, 1):
        ring(IRON(), CT, (q * .27, 0, .17), .17, .016, (0, PI / 2, 0))
    r = random.Random(8)
    for i in range(46):
        hb(CREAM(), CT, (.03 * math.sin(.5 * i), .02 * math.cos(.7 * i), .345 + .026 * i), (.19, .15, .010), (0, 0, r.uniform(-.12, .12)), bevel=0)
    FL = [(hb(CREAM(), None, (0, 0, -9), (.13, .10, .003), bevel=0), i) for i in range(16)]
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        x = lerp(-1.6, .55, u)
        y = 3.3 + .5 * math.sin(.55 * x)
        hop = .05 * abs(math.sin(8 * t))
        rot = 1.05
        bu(T, t, lt, b, x, y, rot, z=hop, look=(-.25, .1), wide=1.35, brow=.9, tilt=.08 * math.sin(4 * t), arms=(1.45, 1.45), blink=lt - 2.)
        BK.location, BK.rotation_euler = (x, y, hop), (0, .05 * math.sin(4 * t), rot)
        CT.rotation_euler = (0, .06 * math.sin(4 * t + 1), 0)
        BL.rotation_euler = (0, 0, 20 * t)
        for o, i in FL:
            f = (.45 * t + i / 16) % 1
            o.location = (x - .5 - 2.2 * f, y + .1 + .7 * math.sin(3 * i), 1.45 + .5 * math.sin(PI * f) + .15 * math.sin(6 * t + i))
            o.rotation_euler = (.6 * math.sin(5 * t + i), .6 * math.cos(4 * t + i), i + t)
        for i, xx in enumerate(TR_):
            pass
        dolly(u, (lerp(-1.6, .55, u) + .65, .15, 1.10), (lerp(-1.6, .55, u) - .30, -.15, 1.35), (x + .02, y, .98), (x - .02, y, 1.02), 27, (.08, -.06))
        return {}
    return anim


def s_table(S, T):
    """The kitchen table under the coral lamp: the man in glasses, a mug, a fan of folded paper that runs from the table over the floor to the door and back; the camera follows the paper; Ziad lifts the end of it like a train of a gown."""
    _kitchen(True)
    _table()
    f = _jerry()
    n = 150
    P_ = []
    for i in range(n):
        q = i / (n - 1)
        if q < .25:
            P_.append((lerp(-.10, .95, q * 4), 3.25, .785 + .010 * abs(math.sin(40 * q))))
        elif q < .36:
            e = (q - .25) / .11
            P_.append((.95 + .22 * math.sin(e * PI / 2), 3.25, lerp(.785, .05, e ** 1.6)))
        else:
            e = (q - .36) / .64
            P_.append((1.17 - 2.6 * e, 3.25 - .75 * math.sin(e * PI * .8), .05 + .05 * abs(math.sin(24 * e))))
    pm = K.pbr("b_pap", (.80, .70, .48), .9, bump=.05)
    PP = K.mesh("ppr", np.array([(x, y + w, zz) for w in (-.21, .21) for x, y, zz in P_]), OK.grid(n, 2), pm, None)
    r = random.Random(5)
    for i in range(130):                                                                  # small dark marks on it
        x, y, zz = P_[r.randrange(4, n - 4)]
        hb(INK(), None, (x + r.uniform(-.01, .01), y + r.uniform(-.17, .17), zz + .012), (.007, .012, .001), bevel=0)
    V.lathe("mug", [(0, 0), (.065, 0), (.07, .14), (.06, .14), (.055, .02)], PETR(), None, n=40).location = (-.45, 3.3, .77)
    ST = Puffs(6, (.80, .76, .58), .08)
    z = B0.ziad((-1.45, 2.65, 0))
    keylight(1.0, (0, 2.8, 1.3))
    assert PP

    def anim(t, lt, u):
        f.R.location, f.R.rotation_euler = (.15, 4.35, .10), (0, 0, 0)
        f.pose(t, look=(.5 * math.sin(1.6 * t), -.6), wide=.95, brow=.2, nod=.16, blink=lt - 1.7, a=(.18, -.46, .82), b=(-.24 + .16 * math.sin(1.6 * t), -.46, .82))
        ST.put(.6 * t, (-.45, 3.3, .95), (0, 0, .35), .05)
        zi(T, t, z, (.32, -.30, .92 + .04 * math.sin(2 * t), .2, .2), (-.24, -.26, .95, -.1, .3), 1, yaw=.55, pitch=.10, brows=.7, blink=lt - .9)
        dolly(u, (.95, .85, .60), (-.15, .10, 1.45), (.75, 3.2, .45), (.0, 3.7, 1.02), 27, (-.08, .04))
        return {}
    return anim


def s_sleep(S, T):
    """Inside the numbers: Burghi walks along a line of ones and twos as tall as sheep, jumps over them, counts, gets slower, lies down on a 2 as on a sofa; the ones tiptoe past; a star lamp goes out."""
    P.air("nite47", 1.1)
    stars(160, 21)
    ground((.62, .52, .32), (.55, .45, .27), amp=.03)
    r = random.Random(4)
    NU = []
    for i in range(14):
        ch = "2" if i % 4 == 1 else "1"
        E = K.empty("num", (0, 0, 0))
        U.number(ch, .85, (S0.TOM(), PETR(), MUST())[i % 3], E, (0, 0, .33), ext=.07)
        ey = Eyes(E, (0, -.10, .45), .40, gap=.12)
        for q in (-1, 1):
            cyl(INK(), E, (q * .08, 0, .03), .014, .10)
        NU.append((E, ey, i, r.random() * 6))
    b = prince(False)
    SF = K.empty("sof", (.35, 3.2, 0))
    o = U.number("2", 1.05, S0.TOM(), SF, (0, 0, .39), rot=(0, 0, 0), ext=.16)
    assert o
    ZZ = [U.number("z", .20, MUST(), None, (0, 0, -9), ext=.012) for _ in range(3)]
    keylight(1.1, (0, 2.8, 1.3))

    def anim(t, lt, u):
        for E, ey, i, p in NU:
            x = ((.55 * t + .62 * i) % 8.7) - 4.3
            E.location, E.rotation_euler = (x, 4.75 + .25 * (i % 2), .06 * abs(math.sin(5 * t + p)) + .02), (0, .08 * math.sin(5 * t + p), 0)
            ey.put(look=(.4, -.2), wide=.8, blink=t + p)
        k = ease(seg(u, .0, .55))
        d = ease(seg(u, .60, .76))
        x = lerp(-1.5, .10, k)
        hop = .30 * abs(math.sin(3 * PI * k)) * (1 - d)
        bu(T, t, lt, b, x, 3.10, .25, z=hop + .80 * d, look=(.3, -.2 * d), wide=lerp(.9, .15, seg(u, .3, .75)), brow=-.3 * d, tilt=lerp(.05, 1.15, d) + .03 * math.sin(1.6 * t) * d, arms=(lerp(1.9, 1.2, d), lerp(2.1, 1.3, d)), blink=0. if u > .72 else lt - 1.)
        for i, o_ in enumerate(ZZ):
            f = (.5 * t + i / 3) % 1
            o_.location = (.75 + .2 * f + .05 * math.sin(6 * f), 2.95, 1.45 + .6 * f) if u > .72 else (0, 0, -9)
            o_.scale = (.5 + .6 * f,) * 3
        dolly(u, (-.45, -.25, 1.05), (.25, .15, 1.25), (-.35, 3.6, .80), (.10, 3.6, .78), 27, (.05, -.03))
        return {}
    return anim


def s_six(S, T):
    """The paper stands like a cliff; Ziad with a lamp in front of it, pale small numbers all the way up; then six marks light up one under the other in gold, every one with its note; his face in their light; the glasses of the man above the edge, two round moons."""
    P.air("nite47", 1.0)
    ground((.62, .52, .32), (.55, .45, .27), amp=.02)
    hb(K.pbr("b_pap", (.80, .70, .48), .9, bump=.05), None, (0, 5.2, 2.4), (2.9, .03, 2.6), bevel=.01)
    r = random.Random(12)
    for i in range(11):
        for j in range(9):
            if r.random() < .45 or i == 6:
                continue
            U.number(r.choice("1112"), .28, K.pbr("b_pal", (.36, .27, .14), .8), None, (-2.55 + .51 * i, 5.15, .35 + .48 * j), ext=.006)
    HE = []
    for j, ch in enumerate(B0.NOTE):
        m = K.pbr("b_hi%d" % j, (.74, .36, .04), .3, coat=.6, emit=(1, .52, .10), es=.001)
        o = U.number(ch, .44, m, None, (.51, 5.12, 3.35 - .48 * j), ext=.03)
        HE.append((o, m))
    f = _jerry()
    f.R.scale = tuple(2.6 * q for q in f.R.scale)
    z = B0.ziad((-.85, 3.35, 0))
    L_ = K.light("POINT", (.5, 4.2, 2.0), 0, (1, .64, .24), .4)
    keylight(.9, (0, 2.8, 1.3))

    def anim(t, lt, u):
        s = seg(u, .22, .62) * 6
        for j, (o, m) in enumerate(HE):
            k = min(1, max(0, s - j))
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .75 * k
            o.scale = (1 + .35 * math.sin(PI * min(1, k)),) * 3
        L_.data.energy, L_.location = 26 * min(6, s) / 6 * 3, (.5, 4.2, 3.2 - .4 * min(6, s))
        f.R.location, f.R.rotation_euler = (.55, 6.4, lerp(1.0, 2.35, ease(seg(u, .55, .75)))), (0, 0, 0)
        f.pose(t, look=(0, -.8), wide=1.6, brow=1.2, blink=lt - 3., a=(.2, -.3, .8), b=(-.2, -.3, .8))
        g = ease(seg(u, .2, .35))
        zi(T, t, z, (lerp(.30, .50, g), lerp(-.3, .15, g), lerp(1.0, 1.45, g), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.3, .85, g), pitch=-.14 * g, brows=lerp(.6, 1.3, g), blink=lt - 1.2)
        dolly(u, (-.65, .75, 1.15), (-.10, -.75, 1.60), (.15, 5.0, 1.65), (.10, 5.0, 2.05), 26, (.05, -.04))
        return {}
    return anim


def s_chair(S, T):
    """Burghi plays it for us, three ways: he sits on a chair at the table and tips over backwards like a tree; the chair stands up by itself; tips again, legs, wheel in the air; the real man sits still, only his mug tilts and pours."""
    _kitchen()
    _table()
    f = _jerry()
    b = prince()
    CH = K.empty("chr", (0, 0, 0))
    hb(O.WOOD(1), CH, (0, 0, .42), (.24, .22, .025), bevel=.01)
    for x in (-.20, .20):
        for y in (-.18, .18):
            cyl(O.WOOD(1), CH, (x, y, .21 if y < 0 else .50), .022, .42 if y < 0 else 1.0)
    for i in range(2):
        hb(O.WOOD(1), CH, (0, .18, .70 + .20 * i), (.20, .014, .05), bevel=.01)
    M_ = K.empty("mug", (.50, 3.35, .77))
    V.lathe("mug", [(0, 0), (.065, 0), (.07, .14), (.06, .14), (.055, .02)], PETR(), M_, n=40)
    TE = K.tube("tea", [(0, 0, 0)] * 8, .014, K.pbr("b_tea", (.30, .12, .025), .1, coat=1.), None)
    PF = Puffs(10, (.80, .66, .44), .10)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        c = (u * 3) % 1
        k = ease(seg(c, .38, .62)) * (1 - ease(seg(c, .86, 1.))) if u < .68 else ease(seg(c, .38, .62))
        a = 1.45 * k
        x, y = -1.0, 3.35
        CH.location, CH.rotation_euler = (x, y + .10 * k, .0 + .06 * math.sin(PI * k)), (-a, 0, 0)
        bu(T, t, lt, b, x, y - .04 + .62 * k, .30, z=.30 * (1 - k) + .20 * k, look=(.5 * (1 - k), .8 * k), wide=1.2 + .5 * k, brow=1.1, tilt=-.02, arms=(1.8 + .9 * k, 2.0 + .7 * k), blink=lt - 1.8)
        b.rotation_euler = (-a, 0, .30)
        PF.put(t, (x, y + .9, .1), (0, 0, .4), .22 * math.sin(PI * seg(c, .60, .90)))
        f.R.location, f.R.rotation_euler = (.65, 4.45, .10), (0, 0, -.05)
        f.pose(t, look=(0, 0), wide=1.7, brow=1.4, blink=9., a=(.18, -.46, .82), b=(-.24, -.46, .82))
        q = seg(u, .35, .50)
        M_.rotation_euler = (0, 1.05 * q, 0)
        A.pts(TE, [(.62 + .16 * f_ * q, 3.35, .87 - .60 * f_ * f_ * q - .05) for f_ in np.linspace(0, 1, 8)] if q > .5 else [(0, 0, -9)] * 8)
        dolly(u, (.55, .05, 1.40), (.05, .25, 1.20), (-.10, 3.8, .95), (-.18, 3.8, .88), 27, (-.04, .06))
        return {}
    return anim


def s_pen(S, T):
    """A red pen as long as an oar in Ziad's hand; the camera close over the paper: a ring goes round six marks, slowly, squeaking; then beside it one word grows out of the tip; the drop of ink at the end is the dot."""
    P.air("home47", 1.15)
    ground((.36, .18, .065), (.30, .15, .05))
    E, R_, W_ = printout(None, s=2.5)
    DT = K.last(E)
    E.location = (.25, 3.9, 1.35)
    z = B0.ziad((-1.15, 3.45, 0))
    PN = K.empty("pen", (0, 0, 0))
    red = K.pbr("b_red", (.62, .030, .012), .5, emit=(1, .06, .02), es=.10)
    cyl(red, PN, (0, 0, .52), .032, .72, n=30)
    cyl(CREAM(), PN, (0, 0, .14), .030, .10, n=30)
    K.prim("cone", "pen", INK(), PN, loc=(0, 0, .055), rot=(PI, 0, 0), radius1=.028, radius2=.003, depth=.10, vertices=24)
    OB = [R_] + W_
    V_ = []
    for o in OB:
        me = o.data
        if hasattr(me, "splines"):
            me.bevel_factor_mapping_end = "SPLINE"
        V_.append(hasattr(me, "splines"))
    keylight(1.3, (0, 2.8, 1.3))
    x0 = -.62 / 2 + .07 + 5 * (.62 - .14) / 8
    dz = (.80 - .12) / 12
    z0 = .80 / 2 - .06 - 5.5 * dz

    def anim(t, lt, u):
        ks = [seg(u, .10, .48), seg(u, .54, .64), seg(u, .65, .71), seg(u, .72, .82), seg(u, .84, .87), seg(u, .87, .89)]
        for o, c, k in zip(OB, V_, ks):
            if c:
                o.data.bevel_factor_end = max(.001, k)
            else:
                o.scale = (1, 1, 1) if k > .0 else (0, 0, 0)
            o.hide_render = k <= 0
        DT.hide_render = u < .885
        if u < .5:
            a = 1.4 + (2 * PI + .3) * ks[0]
            p = (x0 + .050 * math.cos(a), -.010, z0 + 3.3 * dz * math.sin(a))
        else:
            q = seg(u, .54, .82)
            p = (x0 - .325 + .24 * q, -.010, z0 + .02 * math.sin(24 * q))
            if u > .83:
                p = (x0 - .070, -.010, z0 + .055 - .10 * seg(u, .84, .9))
        w = Vector(E.location) + 2.5 * Vector(p)
        PN.location, PN.rotation_euler = w, (.62, -.75, 0)
        h = w + Vector((-.30, -.20, .30)) - Vector(z.location)
        zi(T, t, z, (min(.72, h.x), max(-.35, min(.2, h.y)), min(1.72, max(.9, h.z)), .1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.75, pitch=-.03, brows=.9, blink=lt - 2.)
        dolly(u, (.35, 1.15, 1.75), (.0, .35, 1.50), (.42, 3.9, 1.55), (.05, 3.9, 1.42), 28, (.05, -.04))
        return {}
    return anim


def s_name(S, T):
    """Burghi on the kitchen roof at night with the shoe held up to the sky like a horn, calls her name in all four directions; the word goes up in rings; in the dark house windows light up one after another; a cat answers."""
    P.air("nite47", 1.2)
    stars(320, 31)
    rm = [K.pbr("b_rf%d" % i, c, .7, bump=.4, bscale=14) for i, c in enumerate(((.50, .14, .040), (.42, .105, .030), (.56, .19, .055)))]
    r = random.Random(2)
    for j in range(9):
        for i in range(17):
            hb(rm[r.randrange(3)], None, (-4 + .5 * i + (.25 if j % 2 else 0), 2.4 + .36 * j, .10 + .15 * j), (.235, .24, .03), (.38, 0, 0), bevel=.02)
    for i in range(8):
        house((-8.6 + 2.5 * i, 12 + (i % 3), -2.2), 1.5, i % 3)
    WN = [(ball(glow("b_win2", (1, .64, .22), 1.3), None, (0, 0, -9), (.10, .02, .13)), -6 + 1.35 * i, i) for i in range(10)]
    hb(BRICK(), None, (1.55, 4.4, 1.35), (.26, .24, .55), bevel=.02)
    CT = K.empty("cat", (1.55, 4.35, 1.92))
    fm = K.pbr("b_cat", (.60, .32, .08), .8, sss=.3, bump=.5, bscale=30)
    ball(fm, CT, (0, 0, .16), (.12, .13, .17))
    ball(fm, CT, (0, -.05, .40), (.115, .10, .10))
    for q in (-1, 1):
        K.prim("cone", "cte", fm, CT, loc=(q * .065, -.04, .50), radius1=.045, radius2=.004, depth=.10, vertices=12)
    ce = Eyes(CT, (0, -.135, .42), .42)
    TL = K.tube("ctt", [(0, .1, .06), (.16, .1, .02), (.26, .06, .12), (.24, .04, .26)], .026, fm, CT, [1, .9, .8, .5])
    b = prince()
    sh = Shoe()
    RG = [ring(glow("b_rng", (1, .66, .24), 1.6), None, (0, 0, -9), 1., .016, (0, 0, 0)) for _ in range(5)]
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        a = lerp(-.5, .7, .5 + .5 * math.sin(1.5 * t))
        c = T.amp(t, "B")
        bu(T, t, lt, b, -.35, 3.05, a, z=.42, look=(.2, .6), wide=1.3, brow=1.0, tilt=-.10, nod=-.14, arms=(2.4, 2.55 + .15 * c), blink=lt - 2.1)
        d = Vector((math.sin(a), -math.cos(a), 0))
        p = Vector((-.35, 3.05, 1.72)) + .52 * d
        sh.put(p, (-.75, 0, a), 1.15, (3 * t) % 7)
        for i, o in enumerate(RG):
            f = (.6 * t + i / 5) % 1
            o.location = p + d * (.4 + 2.0 * f) + Vector((0, 0, .35 + 1.5 * f))
            o.rotation_euler = (.9, 0, a)
            s = (.10 + .55 * f) * (.35 + .65 * seg(u, .02, .1))
            o.scale = (s, s, 1 - f + .01)
        for o, x, i in WN:
            o.location = (x, 10.9, .1 + .55 * (i % 2)) if u > .30 + .06 * i else (0, 0, -9)
        ce.put(look=(-.7, -.1), wide=1.1, blink=t)
        TL.rotation_euler = (0, .2 * math.sin(3 * t), 0)
        dolly(u, (.55, -.45, 1.35), (-.35, -.65, 1.95), (.10, 3.6, 1.45), (.15, 4.2, 1.85), 27, (.06, -.05))
        return {}
    return anim
