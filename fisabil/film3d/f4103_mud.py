"""FILM 41, scene 3: the mud bath.

Lines: 0 Z Aristotle! he opened many of these fish... and did not find one egg! | 1 B and what did he say? that she forgot them at home? | 2 Z he said: they are born of mud! | 3 B of mud?! without a mother?! | 4 Z without a mother... and without a father! and the people believed him! | 5 B I'll try! I go in as one... and come out as ten! | 6 Z you came out as one... but you need a bath! | 7 B this mud does not work! I want my money! | 8 Z and Lady Lawlab says: no!"""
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
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import plug as Q
    import punch as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    import eel as S0
    from eel import TOM, Eel, Leaf, hb, keylight
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "History Today"), (2, 2, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_table)), dict(t0=w(1) - .3, f=live(s_home)), dict(t0=w(2) - .3, f=live(s_mud)), dict(t0=w(3) - .3, f=live(s_pram)),
            dict(t0=w(4) - .3, f=live(s_nod)), dict(t0=w(5) - .3, f=live(s_dive)), dict(t0=w(6) - .3, f=live(s_one)), dict(t0=w(7) - .3, f=live(s_refund)),
            dict(t0=w(8) - .3, f=live(s_no))]


def _temple(k=1., tgt=(0, 3, 1.1), cols=((-2.6, 6.2, 0), (-1.0, 6.6, 0), (1.0, 6.6, 0), (2.6, 6.2, 0), (-4.2, 5.4, .5), (4.3, 5.5, .7)), floor=True):
    P.air("mud41", k, tgt)
    K.mesh("trf", [(-60, 8, -.05), (60, 8, -.05), (60, 90, -.05), (-60, 90, -.05)], [(0, 1, 2, 3)], K.pbr("e_dry", (.46, .33, .12), .95, bump=.8, bscale=12, col2=(.30, .30, .09), cscale=.8), None)
    if floor:
        ms = [mat("e_mf%d" % i, c, .28, coat=.5, bump=.05, bscale=5) for i, c in enumerate(((.66, .56, .38), (.40, .22, .085), (.55, .46, .29)))]
        for j in range(12):
            for i in range(16):
                hb(ms[(i + j) % 2 if (i * j) % 5 else 2], None, (-6 + .8 * i, -1.6 + .8 * j, -.03), (.395, .395, .03), bevel=.006)
    for x, y, br in cols:
        S0.column((x, y, 0), 3.5, .25, br)
    if cols and len(cols) > 3:
        hb(S0.MARBLE(), None, (0, 6.5, 3.62), (3.1, .34, .13), bevel=.02)
    for i in range(10):
        x = -9 + 2 * i
        ball(mat("e_olv", (.16, .20, .060), .9, bump=1., bscale=16), None, (x, 15 + (i % 3), 1.5), (.9, .9, .7))
        cyl(S0.WALN(1), None, (x, 15 + (i % 3), .6), .09, 1.3)
    keylight(.72 * k, tgt)


def _sage(loc=(0, 0, 0), rot=0., s=1.1):
    f = Z.folk("mason", loc, rot, s)
    S0.robe(f, sash=mat("e_ssh", (.44, .13, .040), .9), wreath=True, beard=(.62, .56, .42))
    return f


def s_table(S, T):
    """Between marble columns: the philosopher bends over a slab with a row of long fish; he looks through a hole in a leaf, into a mouth, under a tail; shakes his head; our lady in her bath sinks up to the bonnet."""
    _temple(1.)
    hb(S0.MARBLE(), None, (.15, 3.1, .74), (1.25, .42, .07), bevel=.03)
    for x in (-.75, 1.05):
        S0.column((x, 3.1, 0), .70, .17)
    for i in range(6):
        S0.eelstick(None, (-.20 + .02 * (i % 2), 2.84 + .10 * i, .81), 1.05, .05 * (-1) ** i, 1., i)
    f = _sage((.35, 3.92, .0), 0, 1.18)
    LF = S0.eelstick(None, (0, 0, 0), .72, 0, 1., 1)
    C_, e, z = S0.TubCart(.92), Eel(r=.070), S0.ziad()

    def anim(t, lt, u):
        k = ease(seg(u, .10, .30))
        a = .25 * math.sin(2.2 * t)
        LF.location, LF.rotation_euler = (.30 + .05 * a, 3.28, lerp(1.02, 1.36, k)), (0, .25 * a, .1)
        f.pose(t, look=(.1, -.25 + .4 * k), yaw=.5 * a, wide=.7 * k, brow=-.7 + .3 * math.sin(3 * t), lean=.10, a=(.38, -.52, lerp(.92, 1.17, k)), b=(-.42, -.52, lerp(.92, 1.17, k)), blink=lt - 1.0)
        C_.set((-1.85, 2.75, 0), .1, t, .25)
        dn = .24 * ease(seg(u, .45, .60))
        S0.ride(C_, e, t, h=.42 - dn, look=(.7, .1), wide=.8, yaw=.9, tilt=.05 * math.sin(3 * t), blink=lt - 1.4, brow=.9, smile=.2)
        z.location = (1.95, 3.0, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.40, -.46, 1.20 + .04 * math.sin(5 * t), -.3, .3), ease(seg(u, .06, .25)), yaw=-.50, pitch=.10, tilt=.05, brows=.5, blink=lt - .8)
        dolly(u, (-1.15, -.75, 1.75), (.45, -.55, 1.45), (0, 3.1, 1.02), (.10, 3.1, 1.10), 22, (-.04, .05))
        return {}
    return anim


def s_home(S, T):
    """Burghi's idea of it: a parlour under a stone; the lady, late for the market, slides out of the round door with a basket; on the armchair, in a knitted cosy, the egg stays behind and hops with rage."""
    P.air("rom41", .75, (0, 3, 1.))
    U.planks(-2, 6, 5., 0)
    V.lathe("rom", [(4.3, 0), (4.2, 1.2), (3.3, 2.7), (1.8, 3.4), (0, 3.6)], K.pbr("e_ston", (.46, .27, .11), .95, bump=.8, bscale=6, col2=(.34, .21, .09), cscale=2.), None, n=90).location = (0, 1.6, 0)
    keylight(.85, (0, 3, .9))
    K.light("POINT", (-.95, 3.6, 1.75), 45, (1, .66, .28), .12)
    V.armchair((-.75, 3.35, 0), .35, (.085, .20, .085))
    eg = K.empty("egg", (0, 0, 0))
    V.lathe("egg", [(0, 0), (.13, .03), (.19, .13), (.185, .24), (.12, .38), (0, .44)], mat("e_egg", (.80, .66, .40), .45, coat=.4), eg, n=60)
    V.lathe("csy", [(.195, .10), (.207, .16), (.205, .24), (.19, .27)], TOM(), eg, n=60, wave=.05, k=20)
    import sea5 as Z5
    EY = Z5.eyes(eg, .034, .045, -.165, .29)
    BR = [K.tube("ebr", [(s * .02, -.17, .345), (s * .085, -.155, .375)], .010, S0.INK(), eg) for s in (-1, 1)]
    dr = K.empty("dor", (1.05, 4.75, .0))
    ring(S0.WALN(1), dr, (0, 0, .82), .74, .085, (PI / 2, 0, 0))
    cyl(mat("e_dor", (.055, .15, .080), .6), dr, (-1.0, -.55, .82), .70, .07, (PI / 2, 0, 1.2))
    cyl(glow("e_day", (1, .70, .30), 1.2), dr, (0, .15, .82), .72, .02, (PI / 2, 0, 0))
    for i in range(4):
        e_ = K.empty("kys", (.05 + .0 * i, 4.9, 0))
        K.tube("kys", [(-.55 + .14 * i, 0, 1.95), (-.55 + .14 * i, -.06, 1.93), (-.55 + .14 * i, -.06, 1.80)], .010, GOLD(), e_)
        ring(GOLD(), e_, (-.55 + .14 * i, -.06, 1.72), .045, .010, (PI / 2, 0, 0))
    V.lathe("rug", [(0, .012), (1.15, .012), (1.2, .004)], K.pbr("e_rgg", (.52, .24, .050), .95, bump=.7, bscale=30, col2=(.12, .20, .070), cscale=4.), None, n=70).location = (0, 2.7, 0)
    e = Eel(r=.075)
    BK = S0.bucket(None, (0, 0, 0), .62, False)
    hb(S0.PAPER(0), BK, (.05, 0, .36), (.05, .002, .09), (0, .2, 0), .001)

    def anim(t, lt, u):
        k = ease(seg(u, .0, .62))
        C = [(.10, 2.35, .72), (-.10, 2.5, .42), (-.6, 2.5, .09), (-.9, 2.3, .09), (-1.5, 2.2, .09)]
        D_ = [(1.25, 5.1, 1.05), (1.10, 4.7, .75), (.8, 4.0, .16), (.55, 3.4, .09), (.35, 2.9, .09)]
        q = S0.mix(S0.even(C), S0.even(D_), k)
        q[:, 0] += .10 * np.sin(np.linspace(0, 9, 90) - 5 * t) * np.linspace(.1, 1, 90)
        e.put(q, t, look=(-.2, .1), wide=.4, yaw=.3 + 1.2 * k, tilt=.10 * math.sin(5 * t), blink=lt - .7)
        BK.location, BK.rotation_euler = tuple(q[14] + np.array((.05, -.12, -.36))), (0, .2 * math.sin(6 * t), 0)
        an = seg(u, .45, .55)
        hp = an * abs(math.sin(11 * t)) * .12
        eg.location, eg.rotation_euler = (-.72, 2.98, .58 + hp), (0, .14 * math.sin(11 * t) * an, .15)
        Z5.look(EY, lerp(.6, .1, seg(u, .7, .8)), .1, .034, lt - .5, .4 + .7 * an)
        for i, o in enumerate(BR):
            s = 1 if i else -1
            A.pts(o, [(s * .02, -.17, .350 - .012 * an), (s * .085, -.155, .355 + .025 * an)])
        dolly(u, (.85, -.55, 1.35), (-.35, -.05, 1.15), (.10, 3.2, .95), (-.20, 3.3, .85), 23, (.05, -.05))
        return {}
    return anim


def s_mud(S, T):
    """The bath of mud simmers in its marble rim; every bubble that bursts lets out a new little rope fish, straight up like a flower; the philosopher waters them from a jug, proud."""
    _temple(1., cols=((-2.9, 6.4, 0), (2.9, 6.4, 0), (-4.4, 5.4, .5), (4.5, 5.5, .7), (0, 7.2, .6)))
    MP = S0.MudPool((0, 3.5), (2.05, 1.25), .20)
    r = random.Random(5)
    EE = []
    for i in range(9):
        x, y = -1.45 + .36 * i + r.uniform(-.06, .06), 3.45 + r.uniform(-.55, .65)
        EE.append((Eel(r=.040, hat=False, n=40, name="bb%d" % i), x, y, r.uniform(.05, .70)))
    f = _sage((2.05, 4.55, .0), -.55, 1.12)
    J = Z.amphora((0, 0, 0), .55)
    W_ = W.Dots(50, (.62, .72, .42), .25, "e_ppr")
    g = np.random.default_rng(1).random((50, 3))
    b = S0.burghi()

    def anim(t, lt, u):
        MP.set(t)
        for i, (e, x, y, s_) in enumerate(EE):
            k = ease(seg(u, s_ * .85, s_ * .85 + .16))
            h = .62 * k * (1 + .06 * math.sin(4 * t + i))
            sw = .10 * math.sin(2.6 * t + i)
            q = S0.even([(x + sw, y - .02, .20 + h), (x + .6 * sw, y, .20 + .72 * h), (x - .05 * k, y, .20 + .35 * h), (x, y, .16), (x + .02, y, -.05), (x, y, -.25)], 40)
            e.put(q, t, look=(.3 * math.sin(t + i), .3), wide=.9, yaw=.2 * math.sin(2 * t + i), blink=(lt - .3 * i) % 2.2, brow=.6, open_=.6 * (k > .9) * (.5 + .5 * math.sin(9 * t + i)))
        a = .10 * math.sin(2 * t)
        f.pose(t, look=(-.5, -.5), brow=.6, wide=.3, a=(.10, -.50, 1.20), b=(-.34, -.46, 1.16), blink=lt - .8, talk=0)
        J.location, J.rotation_euler = (1.62 + .05 * a, 4.05, 1.55), (0, -1.75 + a, .3)
        p = (1.18, 3.95, 1.45)
        q = (g[:, 0] + 1.2 * t) % 1
        W_.set(np.stack([p[0] - .35 * q + .05 * g[:, 1], p[1] - .2 * q + .05 * g[:, 2], p[2] - 1.35 * q * q], 1), .012 + .008 * g[:, 1])
        bu(T, t, lt, b, -2.35, 2.75, .6, z=0, look=(.6, -.1), wide=1.1, brow=.9, tilt=.08 * math.sin(3 * t), arms=(1.0, 1.2), blink=lt - 1.1)
        dolly(u, (1.05, -.65, 1.95), (-.55, -.45, 1.25), (0, 3.4, .62), (0, 3.5, .72), 22, (.05, -.05))
        return {}
    return anim


def s_pram(S, T):
    """An orphan of mud: in a wicker pram sits a clod of clay with two eyes and a bow; Burghi rocks it, sobs a drop of oil and gives it a feeding bottle; it eats the bottle."""
    _temple(.95, cols=((-2.2, 6.0, 0), (2.4, 6.4, 0), (4.6, 5.5, .7), (-4.6, 7.5, .3)))
    PR = K.empty("prm", (0, 0, 0))
    wk = K.pbr("e_wik", (.52, .32, .10), .85, bump=1., bscale=30, col2=(.36, .21, .07), cscale=12.)
    V.lathe("prm", [(0, .42), (.30, .43), (.42, .58), (.46, .84), (.44, .86), (.40, .62), (.28, .50), (0, .49)], wk, PR, n=70, sx=1.25, sy=.80)
    n = 40
    v = [(.55 * math.cos(b_) * math.cos(a), .37 * math.sin(a), .84 + .52 * math.sin(b_) * 1 + 0) for b_ in np.linspace(0, 1.35, 9) for a in np.linspace(-1.75, 1.75, n)]
    v = [(.55 * math.cos(a) * 1. * math.cos(b_) + 0, .38 * math.sin(a) * math.cos(b_ * .55), .84 + .55 * math.sin(b_)) for b_ in np.linspace(0, 1.5, 9) for a in np.linspace(-1.5, 1.5, n)]
    K.mesh("hod", v, OK.grid(n, 9), mat("e_hod", (.40, .10, .030), .8), PR)
    WH = []
    for x in (-.36, .36):
        for y in (-.34, .34):
            e_ = K.empty("pwh", (x, y, .19), PR)
            ring(IRON(), e_, (0, 0, 0), .17, .014, (PI / 2, 0, 0))
            for i in range(6):
                K.tube("psp", [(0, 0, 0), (.17 * math.cos(i * PI / 3), 0, .17 * math.sin(i * PI / 3))], .006, GOLD(), e_)
            WH.append(e_)
    K.tube("phn", [(-.50, -.24, .82), (-.88, -.24, 1.08), (-.88, .24, 1.08), (-.50, .24, .82)], .018, S0.WALN(0), PR)
    CL = K.empty("cld", (-.16, -.09, .84), PR)
    r = random.Random(3)
    for i in range(16):
        a, c = r.uniform(0, 6.28), r.uniform(-.4, 1)
        ball(S0.MUD(), CL, (.13 * math.cos(a) * math.sqrt(1 - min(1, c * c)), .11 * math.sin(a) * math.sqrt(1 - min(1, c * c)), .10 + .11 * c), r.uniform(.09, .13))
    import sea5 as Z5
    EY = Z5.eyes(CL, .050, .068, -.185, .16)
    MO = ball(mat("e_mh", (.10, .020, .010), .5), CL, (0, -.215, .06), (.045, .02, .010))
    for s in (-1, 1):
        ball(U.SAFF(), CL, (s * .060, -.02, .335), (.060, .024, .036), (0, s * .35, 0))
    BT = K.empty("btl", (0, 0, 0))
    V.lathe("btl", [(0, 0), (.045, .005), (.048, .13), (.030, .16), (.030, .18), (.016, .19), (.013, .23), (0, .24)], S0.CREAM(), BT, n=40)
    ring(TOM(), BT, (0, 0, .165), .034, .008)
    b, z = S0.burghi(), S0.ziad()
    TR = ball(mat("e_oil", (.20, .13, .030), .05, coat=1.), None, (0, 0, 0), (.022, .022, .032))

    def anim(t, lt, u):
        rk = .06 * math.sin(4 * t)
        PR.location, PR.rotation_euler = (.42 + .10 * math.sin(2 * t), 2.6, 0), (0, rk, -.18)
        for e_ in WH:
            e_.rotation_euler.y = .55 * math.sin(2 * t)
        g = seg(u, .58, .72)
        bt = seg(u, .74, .78)
        Z5.look(EY, -.6 * (1 - g), .2, .050, lt - 1.2, .8)
        MO.scale = (.045 + .02 * g, .02, .010 + .05 * g * (1 - bt) + .012 * abs(math.sin(14 * t)) * (u > .78))
        BT.location, BT.rotation_euler = l3((-.18, 2.18, 1.15), (.34, 2.22, .92), g), (0, lerp(.6, 1.7, g), 0)
        BT.scale = (1 - .999 * bt,) * 3
        bu(T, t, lt, b, -.80, 2.62, .55, z=.04, look=(.5, -.35), wide=.6, brow=1., tilt=.10 * math.sin(2 * t), nod=.08, arms=(.55, 1.30 + .10 * math.sin(4 * t)), blink=lt - .8)
        f = (lt / 1.3) % 1
        TR.location = (-.60, 2.28, 1.42 - .75 * f * f)
        TR.scale = tuple(q * min(1, 5 * f) for q in (.022, .022, .032))
        z.location = (1.75, 3.3, 0)
        zi(T, t, z, (.20, -.30, 1.10, .2, .2), (-.30, -.19, .98, 1.05, .35), ease(seg(u, .2, .4)), yaw=-.5, pitch=.15, tilt=.1, brows=.6, blink=lt - 1.5)
        dolly(u, (.55, -.70, 1.30), (-.30, -.45, 1.35), (-.05, 2.6, .90), (.0, 2.6, .98), 24, (-.05, .05))
        return {}
    return anim


def s_nod(S, T):
    """The people: twelve heads in three rows between the columns nod in time like the hammers of a piano; one baby in the front row shakes its head; a donkey nods as well."""
    _temple(1., cols=((-2.9, 6.6, 0), (2.9, 6.6, 0), (-4.6, 6.0, 0), (4.6, 6.0, .4)))
    ks = ("lady", "clerk2", "sailor", "mason", "clerk1", "curator", "lady", "expert1", "clerk2", "officer")
    F_ = []
    cs = ((.62, .36, .08), (.46, .11, .030), (.78, .68, .46), (.055, .17, .10))
    for i, k_ in enumerate(ks):
        j = 0 if i < 3 else 1 if i < 6 else 2
        n_ = (3, 3, 4)[j]
        x = (i - (0, 3, 6)[j] - (n_ - 1) / 2) * 1.02 + .16 * j
        hb(S0.MARBLE(), None, (x, 3.3 + .85 * j, .20 * j), (.52, .42, .20 * j + .001), bevel=.02) if j else None
        f = Z.folk(k_ if k_ != "officer" else "clerk1", (x, 3.3 + .85 * j, .40 * j), -.12 * x, 1.05)
        if k_ != "lady":
            S0.robe(f, cs[i % 4], sash=mat("e_ss%d" % (i % 3), ((.44, .13, .040), (.10, .20, .070), (.70, .42, .08))[i % 3], .9), wreath=i % 3 == 0)
        F_.append(f)
    BB = Z.folk("sailor", (-1.95, 2.55, 0), .35, .58)
    e, z = Eel(r=.07), S0.ziad()
    BK = S0.bucket(None, (1.35, 2.25, 0), 1.2)

    def anim(t, lt, u):
        for i, f in enumerate(F_):
            nd = math.sin(5.2 * t - .35 * i)
            f.pose(t, look=(0, .5 * nd - .1), lean=.10 * nd, brow=.6, wide=.3, blink=(lt - .2 * i) % 2.4, a=(.30, -.34, .84), b=(-.30, -.34, .84 + (.45 + .05 * nd) * (i in (1, 5, 8))), bob=.02)
            f.H.rotation_euler.x = .16 + .22 * nd
        BB.pose(t, look=(.3, .3), brow=-.8, wide=.6, blink=lt - 1.0, a=(.26, -.36, .86), b=(-.26, -.36, .86))
        BB.H.rotation_euler.z = .45 * math.sin(7 * t)
        z.location = (2.25, 2.7, 0)
        zi(T, t, z, (.42, -.30, 1.10 + .06 * math.sin(4 * t), .3, .3), (-.46, -.34, 1.12 + .06 * math.sin(4 * t + 1), -.3, .3), ease(seg(u, .05, .2)), yaw=-.35, brows=.7, tilt=.06, blink=lt - .8)
        h = (1.35, 2.18, 1.08 + .02 * math.sin(3 * t))
        q = S0.even([h, (1.36, 2.24, .84), (1.32, 2.3, .55), (1.28, 2.28, .30), (1.40, 2.32, .26), (1.42, 2.2, .26), (1.32, 2.2, .26)])
        e.put(q, t, look=(-.7, .3), wide=.2, lids=.35, yaw=-.2 + .35 * math.sin(6 * t) * (u > .55), blink=lt - 1.9, brow=-.8, smile=-.7)
        dolly(u, (-1.0, -.75, 1.05), (.75, -.65, 1.55), (-.05, 3.8, 1.05), (.15, 3.8, 1.12), 21, (-.05, .05))
        return {}
    return anim


def s_dive(S, T):
    """Burghi, swimming goggles, a rubber ring in the shape of a duck, stands on a broken column, takes three steps, turns a somersault and falls into the mud like a stone."""
    _temple(1., cols=((-3.3, 6.6, 0), (3.3, 6.6, 0), (4.8, 5.5, .7)))
    MP = S0.MudPool((.35, 3.6), (2.0, 1.25), .20)
    S0.column((-1.75, 3.6, 0), 3.6, .40, 1.)
    b = S0.burghi(hat=False)
    H_ = bpy.data.objects["b_head"]
    for s in (-1, 1):
        ring(TOM(), H_, (s * .115, -.262, .075), .115, .020, (PI / 2, 0, s * .25))
    B_ = bpy.data.objects["b_body"]
    ring(U.SAFF(), B_, (0, 0, .10), .33, .085)
    K.tube("dck", [(0, -.36, .14), (0, -.44, .26), (0, -.43, .40)], .050, U.SAFF(), B_)
    ball(U.SAFF(), B_, (0, -.45, .42), .085)
    ball(TOM(), B_, (0, -.545, .405), (.035, .045, .016))
    SP = S0.Splash(170, seed=6, r=.045)
    e = Eel(r=.075)

    def anim(t, lt, u):
        tj, th = .50, .76
        k = seg(u, tj, th)
        t0 = getattr(anim, "t0", None)
        if u >= th and t0 is None:
            anim.t0 = t0 = t - (u - th) * 1.0
        hit = lt / max(u, 1e-6) * th                                # the time of the splash inside the shot
        q = lt - hit
        MP.set(t, [(.35, 3.5, t - q)] if q > 0 else [])
        SP.set(t, t - q if q > 0 else t + 9, (.35, 3.5, .2), 1.05)
        x = lerp(-2.0, -1.55, seg(u, .30, tj)) if u < tj else lerp(-1.55, .35, k)
        z_ = 1.67 + .05 * abs(math.sin(9 * t)) * (u < tj) if u < tj else 1.67 + 3.6 * k * 1.0 - 5.6 * k * k
        bu(T, t, lt, b, x, 3.55, .55 - .4 * k, z=z_, look=(.5, -.3 * (u > .3)), wide=.9, brow=.4, tilt=0, arms=(1.2 + .5 * (u > tj) + .2 * math.sin(9 * t) * (u < tj), 1.2 + .5 * (u > tj)), blink=lt - .7)
        b.rotation_euler.y = 2 * PI * 1.5 * ease(k)
        b.scale = (1, 1, 1) if u < th else (.001,) * 3
        q_ = S0.even([(2.05, 2.62, .95 + .02 * math.sin(3 * t)), (2.08, 2.7, .7), (2.15, 2.75, .36), (1.95, 2.65, .10), (1.6, 2.35, .08), (1.9, 2.2, .08), (2.3, 2.35, .08)])
        e.put(q_, t, look=(-.7, .4 - .6 * k), wide=.7, yaw=-.6, blink=lt - 1.3, brow=.6, lids=.0, open_=.8 * (u > .7))
        dolly(u, (.9, -1.35, .85), (.10, -1.15, 1.30), (-.35, 3.5, 1.35), (.20, 3.5, .95), 22, (.05, -.05))
        return {}
    return anim


def s_one(S, T):
    """The mud lifts, opens, and there he is, one Burghi, a clay statue of himself; only his eyes and one tooth are clean; he counts himself on his claw: one. Ziad holds a brush and a towel."""
    _temple(1., cols=((-2.8, 6.4, 0), (2.8, 6.4, 0), (-4.4, 5.4, .5)))
    MP = S0.MudPool((0, 3.5), (2.0, 1.2), .20)
    b, z = S0.burghi(hat=False), S0.ziad()
    mu = S0.MUD()
    keep = ("ey", "ew", "ep", "eg", "pu", "b_eye", "tooth")
    for o in [bpy.data.objects["b_head"], bpy.data.objects["b_body"], b] + list(b.children_recursive):
        for sl in getattr(o, "material_slots", ()):
            c = sl.material.node_tree.nodes.get("Principled BSDF") if sl.material and sl.material.node_tree else None
            if c is None or o.name.lower().startswith(keep):
                continue
            q = c.inputs["Base Color"]
            v_ = q.default_value[:]
            if not q.is_linked and (min(v_[:3]) > .7 or max(v_[:3]) < .05):      # eyes and pupils stay clean
                continue
            sl.material = mu
    r = random.Random(1)
    DR = [ball(mu, None, (0, 0, 0), (.030, .030, .055)) for _ in range(16)]
    dq = [(r.uniform(-.30, .30), r.uniform(-.25, -.05), r.uniform(.5, 1.5), r.uniform(.6, 1.5), r.random()) for _ in DR]
    BR = K.empty("brs", (0, 0, 0))
    hb(S0.WALN(0), BR, (0, 0, .04), (.15, .055, .022), bevel=.015)
    for i in range(40):
        K.tube("brh", [(-.13 + .26 * (i % 10) / 9, -.04 + .027 * (i // 10), .02), (-.14 + .28 * (i % 10) / 9, -.045 + .030 * (i // 10), -.07)], .006, S0.CREAM(), BR)
    TW = K.mesh("twl", [(0, 0, 0)] * 100, OK.grid(10, 10), S0.CREAM(), None)

    def anim(t, lt, u):
        k = ease(seg(u, .02, .28))
        MP.set(t, [(-.15, 3.3, t - lt + .1)])
        bu(T, t, lt, b, -.25, 3.25, .05, z=lerp(-1.75, .02, k), look=(.0 + .5 * seg(u, .6, .7), -.2 * (u < .55)), wide=.5, brow=.6 - 1.2 * seg(u, .5, .6), tilt=.05 * math.sin(3 * t), arms=(1.25 * k, .5), blink=lt - 1.6)
        for o, (x, y, z_, p, ph) in zip(DR, dq):
            f = (t / p + ph) % 1
            o.location = (-.25 + x, 3.25 + y, .25 + z_ * k * (1 - f * f))
            o.hide_render = k < .5
        z.location = (1.30, 2.70, .0)
        zi(T, t, z, (.40, -.42, 1.10 + .05 * math.sin(6 * t), .3, .3), (-.44, -.46, 1.22 + .06 * math.sin(6 * t), -.3, .3), ease(seg(u, .12, .32)), yaw=-.55, pitch=.05, tilt=-.10, brows=.8, blink=lt - .9)
        a = ease(seg(u, .12, .32))
        BR.location, BR.rotation_euler = (.86, 2.22, lerp(.8, 1.30, a) + .06 * math.sin(6 * t)), (.5, -.4, .3)
        A.put(TW, [(1.56 + .040 * i + .01 * math.sin(3 * t + j), 2.24 + .02 * math.sin(1.4 * i), lerp(.75, 1.10, a) - .055 * j) for j in range(10) for i in range(10)])
        dolly(u, (.85, -.60, 1.05), (-.10, -.30, 1.30), (.15, 3.1, .90), (.22, 3.0, 1.05), 23, (.05, -.05))
        return {}
    return anim


def s_refund(S, T):
    """A market stall with a striped awning and forty jars of the best mud; Burghi slams one on the counter, it splashes the shopkeeper's beard; coins hop on a little scale; the shopkeeper shows a tablet with many small lines."""
    _temple(1., cols=((-4.2, 6.0, 0), (4.2, 6.0, 0), (5.4, 7.0, .5)))
    w = S0.WALN(1)
    hb(w, None, (0, 3.0, .45), (1.55, .30, .45), bevel=.02)
    hb(S0.WALN(0), None, (0, 2.98, .93), (1.65, .40, .035), bevel=.012)
    for x in (-1.6, 1.6):
        cyl(w, None, (x, 3.0, 1.35), .045, 2.7)
        cyl(w, None, (x, 4.1, 1.45), .045, 2.9)
    n = 61
    for c_, m_ in ((0, U.SAFF()), (1, mat("e_prg", (.055, .20, .110), .8))):
        v = [(-1.85 + 3.7 * i / (n - 1), y, z_ - (.05 * abs(math.sin(PI * i / 6)) if j == 0 else 0)) for j, (y, z_) in enumerate(((2.35, 2.25), (2.36, 2.42), (3.0, 2.68), (4.2, 2.95))) for i in range(n)]
        K.mesh("awn", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(3) for i in range(n - 1) if (i // 6) % 2 == c_], m_, None)
    for j in range(3):
        hb(w, None, (0, 4.25, 1.15 + .52 * j), (1.5, .16, .02))
        for i in range(9):
            q = Z.amphora((-1.30 + .325 * i, 4.22, 1.17 + .52 * j), .50) if (i + j) % 3 else None
            if q is None:
                V.lathe("mjr", [(0, 0), (.10, .01), (.13, .12), (.11, .24), (.08, .27), (.10, .29), (0, .285)], S0.MUD(), None, n=40).location = (-1.30 + .325 * i, 4.22, 1.17 + .52 * j)
    f = _sage((.62, 3.62, .12), -.2, 1.12)
    b = S0.burghi()
    JR = K.empty("jrr", (0, 0, 0))
    V.lathe("jrr", [(0, 0), (.11, .01), (.14, .13), (.12, .25), (.095, .28), (.115, .30), (.09, .285), (0, .27)], K.pbr("z_amp", (.44, .17, .06), .85, bump=.8, bscale=14, col2=(.30, .24, .15), cscale=4), JR, n=50)
    ball(S0.MUD(), JR, (0, 0, .275), (.095, .095, .03))
    SP = S0.Splash(90, seed=9, r=.028)
    CN = [cyl(GOLD(), None, (-.05 + .10 * (i % 3), 2.72 + .05 * (i // 3), .98), .036, .012) for i in range(7)]
    TB = K.empty("tbt", (0, 0, 0))
    hb(S0.WALN(0), TB, (0, 0, 0), (.21, .014, .27), bevel=.01)
    hb(S0.CREAM(), TB, (0, -.014, 0), (.18, .006, .24), bevel=.002)
    for i in range(17):
        hb(S0.INK(), TB, (-.02 * (i % 3 == 0), -.022, .215 - .0265 * i), (.155 - .02 * (i % 3), .001, .004), bevel=0)

    def anim(t, lt, u):
        per = 1.25
        p = (lt % per) / per
        up = math.sin(PI * min(1, p / .55)) ** 1. if p < .55 else 0
        th = lt - (lt % per) + .55 * per
        JR.location, JR.rotation_euler = (-.42, 2.72, .97 + .42 * up), (0, .15 * up, 0)
        SP.set(lt, th if lt > th else th - per, (-.42, 2.72, 1.26), .55)
        for i, c in enumerate(CN):
            q = lt - th if lt > th else lt - th + per
            c.location.z = .985 + max(0, (1.1 + .15 * i) * q - 4.4 * q * q)
            c.rotation_euler = (8 * q * (c.location.z > .99), 0, 0)
        bu(T, t, lt, b, -.95, 2.35, .55, z=.10, look=(.6, .15), wide=.5, brow=-1., tilt=.08 * up, nod=.05, arms=(.7, 1.05 + .5 * up), blink=lt - 1.0)
        k = ease(seg(u, .40, .60))
        f.pose(t, look=(-.5, -.1), lean=-.10 * up, brow=.9, wide=.5, a=(.30, -.44, lerp(.92, 1.36, k)), b=(-.24, -.44, lerp(.92, 1.20, k)), blink=lt - .8)
        TB.location, TB.rotation_euler = (.66, 3.02, lerp(.55, 1.42, k)), (.10, .08 * math.sin(3 * t), -.12)
        TB.hide_render = k < .01
        dolly(u, (.55, -.55, 1.55), (-.35, -.35, 1.35), (.0, 3.0, 1.12), (.05, 3.1, 1.25), 22, (.05, -.05))
        return {}
    return anim


def s_no(S, T):
    """On the wide floor of marble squares, seen from a little above, she lays herself down with great care: two arms, a foot, a loop: the word NO in her own hand; she underlines it with a look."""
    _temple(1., tgt=(0, 3, .3), cols=((-3.2, 7.4, 0), (-1.1, 7.8, 0), (1.1, 7.8, 0), (3.2, 7.4, 0)))
    e = Eel(r=.075)
    b, z, f = S0.burghi(), S0.ziad(), _sage((2.15, 4.6, 0), -.7, 1.1)
    P0 = S0.crawl(0, (-2.6, 2.6, .12), 2.4)

    def anim(t, lt, u):
        k = ease(seg(u, .05, .50))
        s_ = np.asarray(S0.sign("no", (0, 0, 0), 1.45, wob=.004, t=t))
        F_ = np.stack([s_[:, 0] - .05, 2.55 + .22 * s_[:, 2], .10 + .86 * s_[:, 2]], 1)
        A_ = S0.crawl(t, (-.6, 2.5, .14), 2.4)
        q = S0.mix(A_, F_, k)
        e.put(q, t, look=(-.1, .1), wide=.4, lids=.18, yaw=-.1, tilt=.06 * math.sin(2 * t), blink=lt - 1.7, brow=-.9 * k, smile=-.4)
        bu(T, t, lt, b, -1.65, 3.35, .45, z=0, look=(.5, -.2), wide=.5, brow=.5, tilt=.07 * math.sin(4 * t), nod=.08 * math.sin(4 * t), arms=(.8, .9), blink=lt - 1.1)
        z.location = (1.30, 3.45, 0)
        zi(T, t, z, (.40, -.34, 1.10, .3, .3), (-.42, -.38, 1.08 + .04 * math.sin(4 * t), -.3, .3), ease(seg(u, .08, .3)), yaw=-.3, pitch=.12, brows=.7, blink=lt - .6)
        f.pose(t, look=(-.6, -.2), brow=-.9, wide=.8, a=(.30, -.30, .80), b=(-.10, -.40, 1.10), blink=lt - 1.3)
        dolly(u, (.85, -.55, 1.95), (-.20, -.40, 1.50), (0, 3.0, .75), (0, 3.0, .92), 23, (.05, -.04))
        return {}
    return anim
