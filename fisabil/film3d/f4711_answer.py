"""FILM 47, scene 11: the answer.

Lines: 0 Z and after thirty five years... people decided to answer! | 1 B at last! and who wrote the answer? a great scientist? | 2 Z no, ten thousand tweets from the internet! | 3 B they will know everything about our cats! | 4 Z and before the sending was over, the machine got hot and stopped! | 5 B and did it reach Wow? | 6 Z no! they sent it to other stars... which are not in Wow's place! | 7 B we answered the neighbours... by mistake?! | 8 Z and our letter is still flying until now!"""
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
SOURCES = [(0, 0, "Wikipedia"), (2, 2, "Wikipedia"), (4, 4, "Wikipedia"), (6, 6, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_writes)), dict(t0=w(1) - .3, f=live(s_scholar)), dict(t0=w(2) - .3, f=live(s_birds)), dict(t0=w(3) - .3, f=live(s_cats)),
            dict(t0=w(4) - .3, f=live(s_hot)), dict(t0=w(5) - .3, f=live(s_reach)), dict(t0=w(6) - .3, f=live(s_wrong)), dict(t0=w(7) - .3, f=live(s_neigh)),
            dict(t0=w(8) - .3, f=live(s_flying))]


def _bird(m, s=1.):
    """A small round song bird; returns (empty, wings)."""
    E = K.empty("brd", (0, 0, 0))
    E.scale = (s,) * 3
    ball(m, E, (0, 0, 0), (.10, .085, .085))
    ball(CREAM(), E, (-.02, -.03, -.03), (.075, .062, .058))
    K.prim("cone", "bbk", S0.TOM(), E, loc=(-.115, 0, .01), rot=(0, -PI / 2, 0), radius1=.022, radius2=.002, depth=.05, vertices=10)
    ball(INK(), E, (-.07, -.068, .03), .013)
    ball(m, E, (.12, 0, .02), (.07, .03, .012), (0, -.3, 0))
    W_ = []
    for q in (-1, 1):
        w = K.empty("bwg", (.01, q * .06, .02), E)
        ball(m, w, (.02, q * .07, 0), (.055, .085, .010))
        W_.append((w, q))
    return E, W_


def _flap(W_, t, p, v=26):
    for w, q in W_:
        w.rotation_euler = (q * (.2 + .8 * math.sin(v * t + p)), 0, 0)


def s_writes(S, T):
    """A letter table as long as a street under the stars, hundreds of candles; people of all sorts write with quills: a sailor, a lady, a cook... all look up together; Ziad fills their ink from a watering can as he runs along."""
    P.air("nite47", 1.2)
    stars(420, 231)
    ground((.12, .14, .055), (.085, .105, .045))
    hb(CREAM(), None, (.55, 9.5, .62), (.55, 6.0, .03), bevel=.01)
    for i in range(9):
        for q in (-1, 1):
            hb(CREAM(), None, (.55 + q * .555, 4.1 + 1.35 * i, .46), (.012, .66, .15), bevel=.004)
    FO = []
    for i in range(10):
        k = ("sailor", "lady", "mason", "expert1", "curator", "clerk1", "captain", "officer", "clerk2", "lady")[i]
        q = -1 if i % 2 else 1
        y = 4.2 + 1.05 * (i // 2)
        FO.append((Z.folk(k, (0, 0, 0)), i, .55 + q * 1.0, y, q))
        hb(CREAM(), None, (.55 + q * .33, y, .66), (.14, .19, .003), bevel=.001)
    for i in range(9):
        y = 3.9 + .95 * i
        cyl(MUST(), None, (.55, y, .71), .024, .13)
        ball(glow("b_cfl", (1, .62, .18), 2.4), None, (.55, y, .81), (.015, .015, .036))
        if i < 4:
            K.light("POINT", (.55, y, 1.0), 12, (1, .66, .30), .08)
    QL = [K.tube("qil", [(0, 0, 0), (.02, .02, .16), (.07, .05, .30)], .016, CREAM(), None, [.2, 1, .5]) for _ in FO]
    z = B0.ziad()
    CN = K.empty("can", (0, 0, 0))
    cyl(PETR(), CN, (0, 0, 0), .10, .18, n=50)
    K.tube("spt", [(.08, 0, -.04), (.20, 0, .05), (.28, 0, .13)], .020, PETR(), CN)
    ring(PETR(), CN, (-.09, 0, .02), .07, .012, (PI / 2, 0, 0))
    keylight(1.0, (0, 2.8, 1.3))

    def anim(t, lt, u):
        g = ease(seg(u, .60, .70))
        for (f, i, x, y, q), o in zip(FO, QL):
            f.R.location, f.R.rotation_euler = (x, y, .06), (0, 0, -q * 1.25)
            w = .05 * math.sin(13 * t + 2 * i) * (1 - g)
            f.pose(t, look=(0, lerp(-.6, .9, g)), wide=lerp(.9, 1.4, g), brow=lerp(.1, 1.1, g), nod=lerp(.12, -.16, g), blink=t + .4 * i, a=(.16 + w, -.44, .80), b=(-.18, -.42, .78))
            o.location = (.55 + q * (.40 + .5 * w), y + w, .67)
            o.rotation_euler = (0, .3 * math.sin(13 * t + i) * (1 - g), 0)
        r = seg(u, .0, .60)
        z.location = (lerp(-1.75, -.82, ease(r)), lerp(3.2, 3.55, r), .03 * abs(math.sin(10 * t)) * (r < 1))
        zi(T, t, z, (lerp(.44, .36, g), lerp(-.10, -.22, g), lerp(1.10, 1.0, g), .1, .2), (-.28, -.24, 1.0, -.1, .3), 1, yaw=lerp(.75, .4, g), pitch=-.16 * g, brows=lerp(.6, 1.1, g), blink=lt - 2.1)
        CN.location, CN.rotation_euler = Vector(z.location) + Vector((lerp(.50, .42, g), lerp(-.14, -.26, g), lerp(1.02, .84, g))), (0, lerp(.45 + .1 * math.sin(6 * t), 0, g), .1)
        dolly(u, (-.65, .35, 1.25), (.10, -.55, 1.85), (.05, 5.2, .92), (.10, 5.4, 1.10), 26, (.05, -.05))
        return {}
    return anim


def s_scholar(S, T):
    """What Burghi expects: a marble hall, the pedestal of the greatest mind of all, organ light; on a throne of books an enormous head, the curtain rises: it is Burghi himself in a wig of wool with a moustache, writes one word, thinks for a year."""
    palace(.9, True)
    r = random.Random(3)
    for i in range(46):
        lv = i // 8
        n = 8 - lv
        a = 2 * PI * (i % 8) / 8 + lv * .3
        if (i % 8) >= n:
            continue
        R_ = .75 - .11 * lv
        hb((S0.TOM(), PETR(), MUST(), BRICK(), LEATHER())[r.randrange(5)], None, (.25 + R_ * math.cos(a), 4.6 + R_ * .7 * math.sin(a), .065 + .13 * lv), (.24, .17, .06), (0, 0, a + r.uniform(-.2, .2)), bevel=.012)
    cyl(LEATHER(), None, (.25, 4.6, .36), .48, .72, n=60)
    CU = [K.tube("cur", [(0, 0, 0)] * 5, .13, CAPE(), None) for _ in range(14)]
    b = prince()
    wm = K.pbr("b_wol", (.76, .70, .54), .95, bump=.8, bscale=22, sss=.3)
    WI = K.empty("wig", (0, 0, 0))
    for i in range(26):
        a = PI * (i % 13) / 12
        ball(wm, WI, (.33 * math.cos(a), .04 + .10 * (i // 13), .24 * math.sin(a) - .02 + .05 * (i // 13)), r.uniform(.09, .13))
    MO = K.empty("mou", (0, 0, 0))
    for q in (-1, 1):
        ball(wm, MO, (q * .085, 0, 0), (.11, .045, .045), (0, q * .35, 0))
    QF = K.empty("qf", (0, 0, 0))
    K.tube("qil", [(0, 0, 0), (.04, .02, .20), (.14, .05, .42)], .030, CREAM(), QF, [.1, 1, .5])
    PG = hb(CREAM(), None, (.25, 4.02, .92), (.30, .19, .006), (.35, 0, 0), bevel=.002)
    spot(None, (.25, 4.3, 0), .95, .028)
    keylight(1.2, (0, 2.8, 1.3))
    assert PG

    def anim(t, lt, u):
        k = ease(seg(u, .16, .40))
        for i, o in enumerate(CU):
            q = -1 if i < 7 else 1
            x0 = .25 + (i - 6.5) * .22
            x1 = .25 + q * (1.75 + .09 * (i % 7))
            x = lerp(x0, x1, k)
            A.pts(o, [(x + .04 * math.sin(5 * s + 3 * t + i) * (1 - k), 3.75 + .04 * math.sin(2 * i), 2.9 * (1 - s) + .02) for s in np.linspace(0, 1, 5)])
        wr = seg(u, .50, .64)
        th = seg(u, .68, .78)
        bu(T, t, lt, b, .25, 4.62, .0, z=.74, look=(lerp(0, .5, th), lerp(-.4, .7, th)), wide=lerp(.9, .6, th), brow=lerp(.4, -.3, th), tilt=lerp(.03 * math.sin(2 * t), .16, th), arms=(1.8, lerp(1.7, 2.35, th)), blink=lt - 1.6)
        h = Vector((.25, 4.62, .74))
        a = lerp(.03 * math.sin(2 * t), .16, th)
        WI.location, WI.rotation_euler = h + Vector((.0 + 1.4 * math.sin(a), .05, 1.36)), (0, a, 0)
        MO.location, MO.rotation_euler = h + Vector((1.15 * math.sin(a), -.40, 1.12)), (0, a, 0)
        QF.location, QF.rotation_euler = (lerp(.20 + .12 * wr, .62, th), lerp(4.0, 4.15, th), lerp(.95 + .02 * abs(math.sin(20 * wr)), 1.55, th)), (0, .1 * math.sin(9 * t) * (1 - th), 0)
        dolly(u, (-.30, -.35, .85), (.25, .55, 1.65), (.15, 4.3, 1.25), (.20, 4.5, 1.60), 27, (.05, -.05))
        return {}
    return anim


def s_birds(S, T):
    """Ten thousand small round birds, each with a letter in its beak, whirl out of phones, kettles, windows into one funnel of feathers over the town, into the mouth of the big dish; Ziad in the middle with arms up, one bird on his head."""
    P.air("dawn47", 1.2)
    ground((.30, .30, .075), (.17, .24, .050))
    for i in range(8):
        house((-7 + 2.1 * i, 11 + (i % 3), 0), 1.05, i % 3)
    E = K.empty("dsh", (1.35, 7.6, 0))
    cyl(STONE(), E, (0, 0, .5), .38, 1.0, n=60)
    H_ = K.empty("dsd", (0, 0, 1.05), E)
    V.lathe("dsd", [(0, .04), (.55, .14), (1.15, .46), (1.18, .46), (.55, .09), (0, 0)], CREAM(), H_, n=100)
    H_.rotation_euler = (.35, -.25, 0)
    mm = (S0.TOM(), MUST(), PETR(), CREAM())
    BI = []
    r = random.Random(14)
    for i in range(110):
        e, w = _bird(mm[i % 4], r.uniform(.75, 1.15))
        hb(CREAM(), e, (-.17, 0, -.01), (.045, .004, .030), bevel=.001)
        BI.append((e, w, r.random(), r.uniform(0, 2 * PI), r.uniform(.75, 1.25)))
    hb_, hw = _bird(MUST(), 1.0)
    z = B0.ziad((-.75, 3.75, 0))
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .30))
        for e, w, p, a0, s in BI:
            f = (p + .16 * t) % 1
            a = a0 + 2.2 * t + 4 * f
            R_ = lerp(2.6, .25, f ** .8) * s
            c = Vector((-.2, 5.6, .7)).lerp(Vector((1.25, 7.3, 1.6)), f ** 1.5)
            zz = c.z + 1.6 * math.sin(PI * min(1, f * 1.1)) * (.6 + .4 * math.sin(a0 * 3))
            e.location = (c.x + R_ * math.cos(a), c.y + .8 * R_ * math.sin(a), max(.25, zz) + (1 - k) * -4)
            e.rotation_euler = (0, .15 * math.sin(3 * t + a0), a - PI / 2 + PI)
            _flap(w, t, a0)
        g = seg(u, .40, .52)
        hb_.location, hb_.rotation_euler = (Vector((1.2, 2.6, 2.4)).lerp(Vector((-.74, 3.78, 2.02)), ease(g))), (0, 0, .5)
        _flap(hw, t, 0, 26 if g < 1 else 3)
        a = math.sin(3 * t)
        zi(T, t, z, (.42, -.12, 1.42 + .10 * a, .1, .7), (-.42, -.12, 1.42 - .10 * a, -.1, .7), 1, yaw=.30 * math.sin(1.5 * t), pitch=-.12 * (1 - seg(u, .55, .65)), brows=1.1, blink=lt - 1.6)
        dolly(u, (-.55, -.65, .95), (.45, -.85, 1.65), (-.05, 5.0, 1.30), (.05, 5.0, 1.40), 25, (.06, -.06))
        return {}
    return anim


def s_cats(S, T):
    """Far away on an alien sofa: three green ones before a big screen, on it only cats: cat in a box, cat on a cake, cat with a tie; they take notes with great care, bow before the screen; one has already put on cat ears; Burghi's head peeps from behind, ashamed."""
    P.air("nite47", 1.0)
    stars(260, 233)
    ground((.62, .52, .32), (.55, .45, .27), amp=.03)
    hb(GILD(), None, (.45, 5.9, 1.42), (1.15, .06, .80), bevel=.04)
    hb(PETR(), None, (.45, 5.83, 1.42), (1.06, .02, .71), bevel=.01)
    fm = [K.pbr("b_cat%d" % i, c, .8, sss=.3, bump=.4, bscale=30) for i, c in enumerate(((.62, .30, .07), (.40, .30, .17), (.72, .60, .38)))]
    CA = []
    for i in range(3):
        E = K.empty("cat", (.45, 5.72, 0))
        ball(fm[i], E, (0, 0, .20), (.25, .10, .24))
        ball(fm[i], E, (0, -.05, .58), (.21, .11, .18))
        for q in (-1, 1):
            K.prim("cone", "cte", fm[i], E, loc=(q * .13, -.04, .77), radius1=.075, radius2=.004, depth=.17, vertices=12)
            for j in (-1, 1):
                K.tube("whs", [(q * .06, -.165, .53), (q * .26, -.17, .54 + .04 * j)], .004, INK(), E)
        ball(S0.TOM(), E, (0, -.165, .555), (.022, .012, .016))
        ey = Eyes(E, (0, -.155, .62), .62)
        if i == 0:
            hb(K.pbr("b_box", (.50, .32, .13), .9), E, (0, -.10, .12), (.34, .10, .16), bevel=.006)
        elif i == 1:
            cyl(CREAM(), E, (0, -.02, .02), .40, .16, n=60)
            for j in range(7):
                ball(S0.TOM(), E, (-.33 + .11 * j, -.36, .10), .038)
        else:
            ball(S0.TOM(), E, (0, -.12, .38), (.035, .02, .03))
            K.prim("cone", "tie", S0.TOM(), E, loc=(0, -.13, .22), rot=(0, 0, 0), radius1=.07, radius2=.018, depth=.26, vertices=4)
        CA.append((E, ey, i))
    hb(BRICK(), None, (.45, 4.05, .22), (1.05, .30, .16), bevel=.06)
    AL = []
    for i in range(3):
        E = K.empty("aln", (-.20 + .65 * i, 4.15, .36))
        g = GREEN(1 + (i % 2) * 2)
        ball(g, E, (0, 0, .20), (.13, .11, .20))
        ball(g, E, (0, 0, .52), (.20, .16, .17))
        for q in (-1, 1):
            if i == 1:
                K.prim("cone", "cte", fm[0], E, loc=(q * .11, -.02, .72), radius1=.06, radius2=.004, depth=.15, vertices=12)
            else:
                K.tube("ant", [(q * .07, 0, .66), (q * .12, 0, .80)], .010, g, E)
                ball(MUST(), E, (q * .12, 0, .82), .03)
        P_ = hb(CREAM(), E, (.0, .16, .30), (.09, .006, .11), (-.6, 0, 0), bevel=.002)
        Q_ = K.tube("pcl", [(0, .22, .40), (.06, .24, .52)], .010, MUST(), E)
        assert P_
        AL.append((E, Q_, i))
    b = prince()
    sc = K.light("POINT", (.45, 5.1, 1.4), 26, (.9, .95, .60), .4)
    keylight(.95, (0, 2.8, 1.3))
    assert sc

    def anim(t, lt, u):
        q = 3 * seg(u, .0, .92)
        for E, ey, i in CA:
            on = int(min(2.999, q)) == i
            E.location = (.45, 5.72, 1.0 + .04 * math.sin(6 * t)) if on else (0, 0, -9)
            E.rotation_euler = (0, .10 * math.sin(4 * t), 0)
            ey.put(look=(.5 * math.sin(2 * t), -.2), wide=(1.5, .5, 1.0)[i], blink=t + i, brow=(1.2, -.4, .3)[i])
        bow = math.sin(PI * seg(u, .72, .94))
        for E, Q_, i in AL:
            E.rotation_euler = (-.65 * bow, .05 * math.sin(4 * t + i), 0)
            Q_.location = (.02 * math.sin(17 * t + i), 0, .02 * math.sin(13 * t + i))
        k = ease(seg(u, .10, .26))
        bu(T, t, lt, b, lerp(-2.2, -.98, k), 3.75, .35, look=(.5 - .6 * seg(u, .5, .6), .1), wide=1.1, brow=lerp(.4, 1.3, seg(u, .5, .6)), tilt=.08 + .03 * math.sin(3 * t), arms=(1.8, lerp(1.9, 2.75, seg(u, .5, .62))), blink=lt - 1.5)
        dolly(u, (.45, .15, 1.15), (-.25, .05, 1.55), (.10, 4.8, 1.12), (.02, 4.8, 1.15), 27, (.05, -.05))
        return {}
    return anim


def s_hot(S, T):
    """The sender: a machine with pipes, a red-hot belly, dials all to the right, it hops, whistles like a kettle; Ziad fans with a palm leaf, fries an egg on it; bang, a small black cloud, one last bird falls out singed, coughs a feather."""
    P.air("home47", 1.05)
    ground((.36, .18, .065), (.30, .15, .05))
    M_ = K.empty("mac", (.55, 4.6, 0))
    hb(PETR(), M_, (0, 0, .75), (.72, .40, .62), bevel=.05)
    hm = K.pbr("b_hot", (.30, .09, .03), .5, emit=(1, .36, .02), es=.001)
    cyl(hm, M_, (0, -.39, .72), .33, .06, (PI / 2, 0, 0), n=80)
    ring(O.BRASS(), M_, (0, -.42, .72), .35, .032, (PI / 2, 0, 0))
    for q in (-1, 1):
        K.tube("pip", [(q * .70, 0, .9), (q * .95, 0, 1.0), (q * .95, 0, 1.6), (q * .60, 0, 1.75)], .05, O.BRASS(), M_)
        cyl(IRON(), M_, (q * .5, 0, .07), .09, .14)
    hb(IRON(), M_, (0, 0, 1.40), (.48, .32, .03), bevel=.01)
    DL = []
    for i in range(3):
        cyl(CREAM(), M_, (-.42 + .42 * i, -.41, 1.20), .10, .03, (PI / 2, 0, 0), n=50)
        N_ = K.empty("ndl", (-.42 + .42 * i, -.435, 1.18), M_)
        hb(S0.TOM(), N_, (0, 0, .035), (.007, .004, .045), bevel=.001)
        DL.append(N_)
    EG = ball(CREAM(), M_, (0, -.06, 1.445), (.17, .13, .016))
    ball(MUST(), M_, (.02, -.07, 1.465), (.055, .055, .03))
    PF = Puffs(16, (.075, .065, .05), .20)
    ST = Puffs(10, (.72, .66, .48), .07)
    bi, bw = _bird(K.pbr("b_sng", (.10, .07, .045), .9), 1.15)
    ll = K.light("POINT", (.55, 3.9, .75), 0, (1, .34, .06), .2)
    z = B0.ziad((-.85, 3.65, 0))
    LF = K.empty("plf", (0, 0, 0))
    K.tube("plm", [(0, 0, -.12), (0, 0, .15), (.02, 0, .55)], .012, O.WOOD(1), LF)
    for i in range(9):
        for q in (-1, 1):
            ball(GREEN(i), LF, (q * .10, 0, .18 + .04 * i), (.12 - .006 * i, .006, .018), (0, -q * .55, 0))
    keylight(1.1, (0, 2.8, 1.3))
    assert EG

    def anim(t, lt, u):
        h = seg(u, .05, .60)
        x = seg(u, .62, .70)
        k = h * (1 - x)
        hm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .85 * k
        ll.data.energy = 46 * k
        M_.location, M_.rotation_euler = (.55, 4.6, .07 * k * abs(math.sin(15 * t))), (0, .05 * k * math.sin(21 * t), 0)
        M_.scale = (1 + .10 * k * (1 + math.sin(12 * t)) / 2, 1, 1 - .12 * math.sin(PI * seg(u, .62, .74)))
        for i, N_ in enumerate(DL):
            N_.rotation_euler = (0, lerp(-1.3, 1.5, h) + .15 * k * math.sin(25 * t + i) if x == 0 else lerp(1.5, -1.5, x), 0)
        PF.put(t, (.55, 4.2, 1.5), (0, -.1, .7), .55 * math.sin(PI * seg(u, .62, .99)))
        ST.put(t, (.98, 4.5, 1.8), (.1, 0, .6), .25 * k)
        f = seg(u, .70, .82)
        bi.location = (lerp(.55, .32, f), lerp(4.3, 3.55, f), lerp(1.5, .11, f * f)) if f > 0 else (0, 0, -9)
        bi.rotation_euler = (0, 2 * PI * f, .3 + .1 * math.sin(20 * t) * (f >= 1))
        _flap(bw, t, 0, 24 if f < 1 else 2)
        w = math.sin(13 * t) * (1 - x)
        zi(T, t, z, (.42, -.20, 1.22 + .10 * w, .1, .3), (-.30, -.24, 1.0 + .3 * x, -.1, .4), 1, yaw=.62, pitch=.10 * f, lean=-.10 * math.sin(PI * seg(u, .62, .78)), brows=lerp(.7, 1.4, x), blink=.05 if .62 < u < .68 else lt - 1.3)
        LF.location, LF.rotation_euler = (-.85 + .46, 3.65 - .24, 1.25 + .10 * w), (0, .35 + .55 * w, .2)
        dolly(u, (-.45, -.15, 1.15), (.25, .15, 1.35), (.0, 4.2, 1.02), (.10, 4.1, .95), 27, (.05, -.06))
        return {}
    return anim


def s_reach(S, T):
    """Burghi as a sender's postman on a hill holds his ear out to the sky, a letter box with a flag beside him on a pole, looks in: an owl; looks again: another owl; asks with his whole body; his neck spring grows up to the moon, looks behind it."""
    P.air("nite47", 1.25)
    stars(360, 235)
    ground((.12, .14, .055), (.085, .105, .045))
    MN = K.empty("mon", (.95, 7.5, 2.75))
    ball(K.pbr("b_mon", (.70, .58, .34), .9, bump=.6, bscale=5, emit=(1, .82, .46), es=.16), MN, (0, 0, 0), .72)
    for i in range(7):
        a = 2.4 * i
        ball(K.pbr("b_mnc", (.52, .42, .24), .9), MN, (.45 * math.cos(a) * (i / 7) ** .5, -.62, .45 * math.sin(a) * (i / 7) ** .5), (.09 + .02 * (i % 3), .03, .09 + .02 * (i % 3)))
    MB = K.empty("mbx", (.62, 4.0, 0))
    cyl(O.WOOD(0), MB, (0, 0, .45), .045, .90)
    hb(S0.TOM(), MB, (0, 0, 1.06), (.23, .19, .16), bevel=.05)
    hb(INK(), MB, (0, -.188, 1.06), (.17, .008, .115), bevel=.02)
    LD = K.empty("mbl", (0, -.20, .94), MB)
    hb(S0.TOM(), LD, (0, 0, .12), (.18, .010, .125), bevel=.02)
    ball(GILD(), LD, (0, -.02, .20), .02)
    FL = K.empty("mfl", (.245, 0, 1.06), MB)
    hb(MUST(), FL, (0, 0, .12), (.008, .012, .12), bevel=.003)
    hb(MUST(), FL, (0, -.05, .21), (.008, .06, .04), bevel=.003)
    OW = []
    for i in range(2):
        E = K.empty("owl", (0, 0, 0), MB)
        m = (BRICK(), MUST())[i]
        ball(m, E, (0, 0, 0), (.085, .06, .10))
        for q in (-1, 1):
            K.prim("cone", "owe", m, E, loc=(q * .05, 0, .10), radius1=.022, radius2=.002, depth=.05, vertices=8)
        K.prim("cone", "owb", GILD(), E, loc=(0, -.065, .01), rot=(PI / 2, 0, 0), radius1=.014, radius2=.001, depth=.035, vertices=8)
        OW.append((E, Eyes(E, (0, -.055, .04), .40)))
    b = prince(False)
    keylight(1.05, (0, 2.8, 1.3))

    def anim(t, lt, u):
        op = ease(seg(u, .14, .22)) * (1 - ease(seg(u, .34, .38))) + ease(seg(u, .44, .50))
        LD.rotation_euler = (1.7 * op, 0, 0)
        FL.rotation_euler = (1.4 * seg(u, .6, .7), 0, 0)
        for i, (E, ey) in enumerate(OW):
            on = seg(u, .22, .26) if i == 0 else seg(u, .50, .54)
            E.location = ((-.075, .075)[i], lerp(.05, -.17, on), 1.04)
            E.scale = (.9,) * 3
            ey.put(look=(-.6, 0), wide=1.5, blink=t + i)
        g = seg(u, .66, .76)
        k = seg(u, .22, .60) * (1 - g)
        bu(T, t, lt, b, -.45, 3.6, lerp(.95, .35, g), z=.10 * abs(math.sin(5 * t)) * g, look=(.6, lerp(0, .9, g)), wide=lerp(1.2, 1.6, k), brow=lerp(.4, 1.2, max(k, g)), tilt=lerp(.10 * math.sin(2 * t), -.14, g), arms=(lerp(1.8, 2.5, g), lerp(2.0, 2.8, g)), blink=lt - 1.8)
        MN.rotation_euler = (0, 0, .2 * math.sin(t))
        dolly(u, (-.35, .15, 1.15), (.15, -.65, 1.05), (.05, 4.2, 1.10), (.12, 4.6, 1.45), 27, (-.05, .05))
        return {}
    return anim


def s_wrong(S, T):
    """A town of stars at night, streets with lamps, doors with numbers: the flock of birds follows a coral arrow that points left, to three strange little star houses; on the other side, far right, the golden palace door stands lit, empty, a doormat, no post."""
    P.air("nite47", 1.15)
    stars(420, 237)
    ground((.12, .14, .055), (.085, .105, .045))
    PO = K.empty("sgn", (.05, 4.9, 0))
    cyl(O.WOOD(0), PO, (0, 0, .85), .045, 1.7)
    for q, zz, m in ((-1, 1.45, S0.TOM()), (1, 1.12, GILD())):
        E = K.empty("arr", (0, -.05, zz), PO)
        hb(m, E, (q * .30, 0, 0), (.32, .025, .10), bevel=.008)
        K.prim("cone", "arh", m, E, loc=(q * .70, 0, 0), rot=(0, q * PI / 2, 0), radius1=.17, radius2=.004, depth=.20, vertices=4)
        if q < 0:
            for i in range(3):
                ball(CREAM(), E, (-.15 - .16 * i, -.03, 0), (.035, .008, .035))
        else:
            U.number("Q", .15, CAPE(), E, (.30, -.028, 0), ext=.006)
    HS = []
    for i in range(3):
        E = K.empty("sth", (-1.35 - .85 * i, 6.4 + .8 * i, 0))
        ball((MUST(), PETR(), BRICK())[i], E, (0, 0, .55), (.40, .36, .50))
        K.prim("cone", "roo", (S0.TOM(), MUST(), PETR())[i], E, loc=(0, 0, 1.15), radius1=.42, radius2=.01, depth=.5, vertices=30)
        hb(O.WOOD(0), E, (0, -.35, .30), (.13, .03, .24), bevel=.02)
        for q in (-1, 1):
            ball(glow("b_win2", (1, .64, .22), 1.3), E, (q * .19, -.30, .68), (.07, .03, .08))
        HS.append((E, i))
    hb(GILD(), None, (2.0, 6.6, .85), (.52, .06, .85), bevel=.03)
    ring(GILD(), None, (2.0, 6.6, 1.70), .46, .07, (PI / 2, 0, 0))
    hb(glow("b_dor", (1, .66, .28), .9), None, (2.0, 6.53, .75), (.38, .02, .74), bevel=.01)
    hb(S0.TOM(), None, (2.0, 6.0, .03), (.45, .22, .015), bevel=.005)
    K.light("POINT", (2.0, 5.9, .9), 26, (1, .70, .30), .2)
    mm = (S0.TOM(), MUST(), PETR(), CREAM())
    r = random.Random(19)
    BI = []
    for i in range(46):
        e, w = _bird(mm[i % 4], r.uniform(.8, 1.1))
        hb(CREAM(), e, (-.17, 0, -.01), (.045, .004, .030), bevel=.001)
        BI.append((e, w, i / 46, r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(0, 6)))
    z = B0.ziad((1.02, 3.55, 0))
    keylight(1.0, (0, 2.8, 1.3))

    def anim(t, lt, u):
        for e, w, p, a, c, q in BI:
            f = (p + .20 * t) % 1
            i = int(abs(a) * 2.99)
            P0, P1, P2 = Vector((3.6 + a, 5.8, 3.0 + .4 * c)), Vector((.3 + .3 * a, 4.6 + .4 * c, 1.9 + .4 * c)), Vector((-1.35 - .85 * i, 6.0 + .8 * i, .75))
            v = P0 * (1 - f) ** 2 + P1 * 2 * f * (1 - f) + P2 * f ** 2
            e.location = v + Vector((0, 0, .06 * math.sin(6 * t + q)))
            d = (P1 - P0) * (1 - f) + (P2 - P1) * f
            e.rotation_euler = (0, 0, math.atan2(-d.y, -d.x))
            s = 1 - seg(f, .9, 1.)
            e.scale = (max(.01, s),) * 3
            _flap(w, t, q)
        g = seg(u, .50, .62)
        zi(T, t, z, (lerp(.30, .50, g), lerp(-.28, -.02, g), lerp(1.0, 1.32, g), .1, .3), (lerp(-.46, -.28, g), lerp(-.12, -.24, g), lerp(1.36, 1.0, g), -.1, .3), 1, yaw=lerp(-.60, .55, g), brows=lerp(.6, 1.2, g), blink=lt - 1.5)
        dolly(u, (-.65, .15, 1.15), (.65, -.45, 1.35), (-.25, 5.0, 1.10), (.35, 5.0, 1.10), 25, (.05, -.05))
        return {}
    return anim


def s_neigh(S, T):
    """A star in a nightcap opens its house door: at once ten thousand letters fall over it in one heap, only its eyes look out; it holds up one letter: a photo of a cat; Burghi before it bows, bows again, wants to take it all back, stuffs his cape full."""
    P.air("nite47", 1.1)
    stars(260, 239)
    floor47()
    hb(MUST(), None, (.75, 5.6, 1.15), (1.15, .10, 1.15), bevel=.02)
    K.prim("cone", "roo", S0.TOM(), None, loc=(.75, 5.6, 2.75), radius1=1.55, radius2=.02, depth=1.0, vertices=40)
    hb(K.pbr("b_drk", (.06, .04, .025), .9), None, (.75, 5.49, .80), (.42, .02, .80), bevel=.01)
    DO = K.empty("dor", (1.17, 5.46, 0))
    hb(PETR(), DO, (-.42, 0, .80), (.42, .03, .80), bevel=.015)
    ball(GILD(), DO, (-.74, -.05, .78), .04)
    SR = K.empty("str", (0, 0, 0))
    sm = glow("b_st1", (1, .60, .22), .85)
    for i in range(5):
        a = PI / 2 + 2 * PI * i / 5
        ball(sm, SR, (.22 * math.cos(a), 0, .22 * math.sin(a)), (.16, .10, .13), (0, -a, 0))
    ball(sm, SR, (0, 0, 0), (.24, .14, .23))
    ey = Eyes(SR, (0, -.135, .05), .70)
    CP = K.tube("ncp", [(-.02, 0, .30), (.06, 0, .46), (.22, 0, .50), (.32, 0, .36)], .11, PETR(), SR, [1.2, .9, .5, .2])
    ball(MUST(), SR, (.32, 0, .33), .055)
    r = random.Random(9)
    LT = []
    for i in range(210):
        a, q = r.uniform(0, 2 * PI), r.random() ** .6
        h = .78 * (1 - q) ** .8
        p = Vector((.72 + .95 * q * math.cos(a), 4.72 + .55 * q * math.sin(a), .03 + h * r.random() ** .4))
        o = hb((CREAM(), CREAM(), S0.TOM(), MUST())[i % 4], None, (0, 0, -9), (.10, .07, .005), (r.uniform(-.6, .6), r.uniform(-.6, .6), r.uniform(0, 3)), bevel=0)
        LT.append((o, p, r.random()))
    LC = K.empty("ltc", (0, 0, -9))
    hb(CREAM(), LC, (0, 0, 0), (.15, .006, .12), bevel=.002)
    ball(LEATHER(), LC, (0, -.010, -.01), (.055, .008, .05))
    for q in (-1, 1):
        K.prim("cone", "cte", LEATHER(), LC, loc=(q * .035, -.010, .045), radius1=.020, radius2=.002, depth=.05, vertices=8)
        ball(MUST(), LC, (q * .020, -.020, .0), .009)
    b = prince()
    keylight(1.15, (0, 2.8, 1.3))
    assert CP

    def anim(t, lt, u):
        k = ease(seg(u, .06, .16))
        DO.rotation_euler = (0, 0, 1.9 * k)
        for o, p, q in LT:
            f = min(1, max(0, (seg(u, .14, .46) - .55 * q) / .45))
            o.location = Vector((p.x * .6 + .3, p.y - .5, 3.2)).lerp(p, f * f) if f > 0 else (0, 0, -9)
        s = seg(u, .24, .42)
        SR.location, SR.rotation_euler = (.72, lerp(5.1, 4.66, k), lerp(.75, .86, s) + .02 * math.sin(4 * t)), (0, .06 * math.sin(3 * t), 0)
        ey.put(look=(-.5, 0), wide=lerp(.4, 1.6, s), blink=lt - 2.4, brow=lerp(-.2, 1.2, s))
        g = ease(seg(u, .54, .64))
        LC.location, LC.rotation_euler = (lerp(.45, .28, g), 4.18, lerp(.4, 1.02, g)) if g > 0 else (0, 0, -9), (0, .08 * math.sin(5 * t), -.2)
        bw = abs(math.sin(4.2 * t)) * (u > .40)
        bu(T, t, lt, b, -.72, 3.6, .75, look=(.6, 0), wide=lerp(1.0, 1.6, s), brow=lerp(.6, 1.4, s), tilt=.10 * bw, nod=.16 * bw, arms=(1.8 + .4 * s, 1.9 + .6 * s), blink=lt - 1.2)
        dolly(u, (-.45, .05, 1.05), (.20, -.15, 1.35), (.05, 4.6, .98), (.10, 4.4, .92), 27, (-.05, .05))
        return {}
    return anim


def s_flying(S, T):
    """Deep space, silent: the flock in a long V, behind them the Earth small as a pea; the last bird, singed, coughs, hurries; Ziad with a lantern sits on the tail of the V in a paper boat made of the last letter, wind in his scarf; stars go by."""
    P.air("nite47", 1.05)
    stars(620, 241)
    EA = earth((-3.1, 17, 3.7), .28)
    mm = (S0.TOM(), MUST(), CREAM(), PETR())
    BI = []
    for i in range(23):
        q = 0 if i == 0 else (-1 if i % 2 else 1)
        j = (i + 1) // 2
        e, w = _bird(mm[i % 4] if i < 22 else K.pbr("b_sng", (.10, .07, .045), .9), 1.25)
        hb(CREAM(), e, (-.17, 0, -.01), (.045, .004, .030), bevel=.001)
        BI.append((e, w, Vector((1.45 - .34 * j * .8, 5.0 + q * .42 * j, 1.62 + .03 * j)), i))
    BO = K.empty("pbt", (0, 0, 0))
    v = np.array([(-.62, 0, .36), (.62, 0, .36), (-.36, -.24, .20), (.36, -.24, .20), (-.36, .24, .20), (.36, .24, .20), (-.30, 0, 0), (.30, 0, 0)])
    K.mesh("pbt", v, [(0, 2, 6), (2, 3, 7, 6), (3, 1, 7), (0, 6, 4), (4, 6, 7, 5), (5, 7, 1)], CREAM(), BO)
    RO = [K.tube("rop", [(0, 0, 0)] * 8, .007, MUST(), None) for _ in range(2)]
    z = B0.ziad()
    LA = K.empty("lan", (0, 0, 0))
    cyl(IRON(), LA, (0, 0, .0), .055, .02)
    cyl(glow("b_lmp", (1, .72, .30), 1.5), LA, (0, 0, .07), .040, .11)
    cyl(IRON(), LA, (0, 0, .135), .055, .02)
    ll = K.light("POINT", (0, 0, 0), 14, (1, .72, .36), .08)
    r = random.Random(8)
    DS = [(ball(glow("b_spk", (1, .76, .36), 2.2), None, (0, 0, -9), .016), r.uniform(3.2, 8), r.uniform(.1, 3.2), r.random()) for _ in range(40)]
    keylight(1.05, (0, 2.8, 1.3))

    def anim(t, lt, u):
        sw = .06 * math.sin(1.7 * t)
        for e, w, p, i in BI:
            lag = -.35 * (1 - seg(u, .3, .8)) + .06 * math.sin(9 * t) if i == 22 else 0
            e.location = p + Vector((.05 * math.sin(2 * t + i) + lag, 0, .05 * math.sin(3 * t + .7 * i)))
            e.rotation_euler = (0, .08 + (.25 * math.sin(16 * t) * (math.sin(2 * t) > .6) if i == 22 else 0), PI)
            _flap(w, t, .5 * i, 17 if i < 22 else 27)
        BO.location, BO.rotation_euler = (-.95, 3.9, .28 + sw), (.05 * math.sin(1.3 * t), .06 * math.sin(1.7 * t + 1), .15)
        z.location = (-.95, 3.95, .22 + sw - .42)
        for i, o in enumerate(RO):
            a, c = Vector((-.40, 3.9, .62 + sw)), Vector(BI[21 - i][0].location)
            A.pts(o, [tuple(a.lerp(c, q) - Vector((0, 0, .10 * math.sin(PI * q)))) for q in np.linspace(0, 1, 8)])
        zi(T, t, z, (.36, -.26, 1.28 + .03 * math.sin(2 * t), .1, .3), (-.30, -.26, 1.02, -.1, .3), 1, yaw=.55, lean=.05, brows=.8, blink=lt - 2.1)
        LA.location = Vector(z.location) + Vector((.38, -.30, 1.02))
        ll.location = Vector(LA.location) + Vector((0, -.1, .1))
        for o, y, zz, p in DS:
            f = (p + .30 * t) % 1
            o.location = (lerp(3.6, -3.6, f), y, zz)
        dolly(u, (-.45, -.45, 1.35), (.55, -1.05, 1.15), (.0, 4.8, 1.25), (.05, 4.8, 1.30), 25, (.07, -.07))
        return {}
    return anim
