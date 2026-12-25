"""FILM 47, scene 10: listen well.

Lines: 0 B what do you say, shall we go back and listen? | 1 Z they went back! and listened to the same place... about a hundred times! | 2 B and what did they hear? say it quickly! | 3 Z silence... then silence... then silence! | 4 B bring them a bigger ear! | 5 Z Robert Gray came... and with him twenty seven big dishes! | 6 B twenty seven ears! and what did they hear? | 7 Z silence too... but in high quality! | 8 B o Wow... your shoe is still here!"""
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
SOURCES = [(1, 1, "HowStuffWorks"), (5, 5, "HowStuffWorks")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_back)), dict(t0=w(1) - .3, f=live(s_hundred)), dict(t0=w(2) - .3, f=live(s_quick)), dict(t0=w(3) - .3, f=live(s_silence)),
            dict(t0=w(4) - .3, f=live(s_bigger)), dict(t0=w(5) - .3, f=live(s_array)), dict(t0=w(6) - .3, f=live(s_ears)), dict(t0=w(7) - .3, f=live(s_quality)),
            dict(t0=w(8) - .3, f=live(s_still))]


def _bowl(par, loc, s=1.):
    """A dish on a fork that can be aimed; returns the empty of the bowl (opens to +z)."""
    E = K.empty("dsh", loc, par)
    E.scale = (s,) * 3
    for q in (-1, 1):
        K.tube("dsl", [(q * .36, 0, 0), (q * .16, 0, .50)], .035, CREAM(), E)
    cyl(CREAM(), E, (0, 0, .50), .05, .36, (0, PI / 2, 0))
    H_ = K.empty("dsd", (0, 0, .58), E)
    V.lathe("dsd", [(0, .04), (.30, .09), (.62, .27), (.64, .27), (.30, .06), (0, 0)], CREAM(), H_, n=80)
    for i in range(3):
        a = 2 * PI * i / 3 + .3
        K.tube("dsl", [(.44 * math.cos(a), .44 * math.sin(a), .16), (0, 0, .60)], .011, IRON(), H_)
    cyl(S0.TOM(), H_, (0, 0, .61), .055, .08, n=30)
    return H_


def s_back(S, T):
    """The coach rolls backwards over the meadow, the horses-stars run backwards too, Burghi on the roof looks through the shoe as through a telescope, points; the clock tower's hands run back; the sheep chews the same grass out again."""
    P.air("dawn47", 1.2)
    ground((.30, .30, .075), (.17, .24, .050))
    BE = BigEar((1.6, 13.5, 0), .55)
    CT = K.empty("cht", (0, 0, 0))
    E, WS = coach(CT, (0, 0, 0), 1.0)
    b = prince()
    sh = Shoe()
    TW = K.empty("twr", (-2.35, 6.9, 0))
    hb(BRICK(), TW, (0, 0, 1.1), (.36, .36, 1.1), bevel=.02)
    V.lathe("rof", [(0, .75), (.52, 0), (0, 0)], S0.TOM(), TW, n=4).location = (0, 0, 2.2)
    cyl(CREAM(), TW, (0, -.37, 1.75), .28, .03, (PI / 2, 0, 0), n=70)
    HM, HH = K.empty("hnd", (0, -.40, 1.75), TW), K.empty("hnd", (0, -.41, 1.75), TW)
    hb(INK(), HM, (0, 0, .10), (.012, .006, .11), bevel=.003)
    hb(INK(), HH, (0, 0, .07), (.016, .006, .08), bevel=.003)
    TR = []
    for i in range(9):
        F = K.empty("fir", (0, 6.6 + .4 * (i % 3), 0))
        for j in range(3):
            K.prim("cone", "fir", GREEN(i + j), F, loc=(0, 0, .45 + .32 * j), radius1=.40 - .09 * j, radius2=.02, depth=.55, vertices=9)
        cyl(O.WOOD(0), F, (0, 0, .1), .06, .3)
        TR.append((F, i))
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        BE.put(.5)
        hop = .02 * abs(math.sin(11 * t))
        CT.location = (.35, 4.4, hop)
        for w_ in WS:
            w_.rotation_euler = (w_.rotation_euler[0], 7 * t, w_.rotation_euler[2])
        for F, i in TR:
            F.location.x = ((1.05 * i - 1.25 * t) % 9.4) - 4.7
        HM.rotation_euler, HH.rotation_euler = (0, -7 * t, 0), (0, -.6 * t, 0)
        g = seg(u, .50, .62)
        bu(T, t, lt, b, .35, 4.35, lerp(-.75, .35, g), z=1.12 + hop, look=(lerp(-.5, .3, g), 0), wide=1.2, brow=.8, tilt=.05 * math.sin(6 * t), arms=(lerp(2.3, 1.8, g), lerp(1.9, 2.4, g)), blink=lt - 1.9)
        sh.put((lerp(-.02, .82, g), lerp(4.0, 4.05, g), lerp(2.32, 2.22, g) + hop), (0, 0, lerp(2.2, .4, g)), .85, (2 * t) % 7)
        dolly(u, (-.35, -1.0, 1.25), (.35, -.75, 1.65), (.10, 4.6, 1.30), (.10, 4.6, 1.28), 26, (.05, -.05))
        return {}
    return anim


def s_hundred(S, T):
    """The radio house at night in fast time: the sky wheels over the roof, sun, moon, sun, moon; a listener with headphones whose beard grows at every turn to the floor; strokes on the wall in fives; Ziad changes the calendar sheets like cards."""
    P.air("home47", 1.1)
    hb(K.pbr("b_kfl", (.42, .24, .10), .4, coat=.4), None, (0, 4, -.03), (5, 4, .03), bevel=0)
    hb(PETR(), None, (0, 6.0, 1.8), (5, .06, 1.8), bevel=0)
    ring(GILD(), None, (-.55, 5.92, 1.75), .78, .05, (PI / 2, 0, 0))
    cyl(K.pbr("b_nsk", (.012, .020, .024), .9), None, (-.55, 5.93, 1.75), .76, .02, (PI / 2, 0, 0), n=90)
    WH = K.empty("whl", (-.55, 5.90, 1.10))
    cyl(glow("b_sun", (1, .72, .26), 1.0), WH, (0, 0, .85), .21, .02, (PI / 2, 0, 0), n=60)
    cyl(CREAM(), WH, (0, 0, -.85), .17, .02, (PI / 2, 0, 0), n=60)
    MK_ = hb(PETR(), None, (-.55, 5.885, .60), (.86, .010, .36), bevel=0)
    MRK = []
    for i in range(40):
        g, j = divmod(i, 5)
        x, zz = .62 + .36 * (g % 4), 2.10 - .42 * (g // 4)
        MRK.append((hb(CREAM(), None, (x + (.055 * j if j < 4 else .085), 5.92, zz), (.010, .006, .12 if j < 4 else .16), (0, 0 if j < 4 else 1.05, 0), bevel=.002), i))
    f = Z.folk("clerk2", (0, 0, 0))
    hb(O.WOOD(0), None, (-.45, 4.3, .30), (.62, .26, .30), bevel=.02)
    hb(IRON(), None, (-.25, 4.35, .70), (.26, .16, .11), bevel=.02)
    cyl(glow("b_dil", (1, .66, .28), .7), None, (-.25, 4.185, .72), .075, .02, (PI / 2, 0, 0), n=40)
    BD = K.tube("brd", [(0, 0, 0)] * 14, .10, K.pbr("b_brd", (.55, .46, .28), .9, bump=.8, bscale=20), None, [1, 1.1, 1.05, .95, .9, .8, .7, .6, .5, .4, .3, .2, .15, .06])
    HP = K.empty("hph", (0, 0, 0))
    K.tube("hph", [(.21 * math.cos(a), 0, .21 * math.sin(a)) for a in np.linspace(-.1, PI + .1, 20)], .018, INK(), HP)
    for q in (-1, 1):
        cyl(S0.TOM(), HP, (q * .205, 0, -.03), .075, .06, (0, PI / 2, 0), n=40)
    z = B0.ziad((1.15, 3.85, 0))
    CD = [(hb(CREAM(), None, (0, 0, -9), (.10, .003, .12), bevel=.002), i) for i in range(12)]
    keylight(1.2, (0, 2.8, 1.3))
    assert MK_

    def anim(t, lt, u):
        n = 5.5 * ease(seg(u, .08, .95))
        WH.rotation_euler = (0, 2 * PI * n, 0)
        for o, i in MRK:
            o.hide_render = i > 40 * seg(u, .10, .90)
        f.R.location, f.R.rotation_euler = (-.55, 4.75, .10), (0, 0, .1)
        f.pose(t, look=(.3 * math.sin(2 * t), .1), wide=lerp(1.2, .5, u), brow=lerp(.6, -.2, u), nod=.03, blink=t, a=(.24, -.36, .72), b=(-.24, -.36, .72))
        h = f.H.matrix_world.translation if f.H.matrix_world.translation.length > 1 else Vector((-.55, 4.75, 1.15))
        c = Vector((-.55, 4.75, 1.12))
        assert h is not None
        HP.location = c + Vector((0, 0, .06))
        L_ = .10 + 1.25 * seg(u, .10, .92)
        pts = []
        for i in range(14):
            d = L_ * i / 13
            if d < .32:
                pts.append((c.x, c.y - .20 - .25 * d, c.z - .14 - .7 * d))
            else:
                e = d - .32
                pts.append((c.x - .30 * e * 1.6, c.y - .28 - .55 * min(e, .35) / .35 * .8, c.z - .364 - .06 - (max(0, e - .30) * 1.0)))
        A.pts(BD, pts)
        for o, i in CD:
            e = (1.5 * t + i / 12 * 1.) % 1
            o.location = Vector((1.15 - .28, 3.55, 1.12)).lerp(Vector((.35 - .1 * (i % 5), 3.4, .05)), e) + Vector((0, 0, .35 * math.sin(PI * e)))
            o.rotation_euler = (6 * e + i, 4 * e, i)
        w = math.sin(10 * t)
        zi(T, t, z, (.24, -.32, 1.02, .1, .2), (-.24 - .05 * w, -.34, 1.10 + .05 * w, -.1, .3), 1, yaw=-.45, brows=.7, blink=lt - 1.6)
        dolly(u, (.45, .15, 1.15), (-.25, .35, 1.35), (.20, 4.8, 1.18), (.12, 4.8, 1.20), 26, (-.05, .05))
        return {}
    return anim


def s_quick(S, T):
    """Burghi cannot stand it: he shakes the shoe like a money box, shines a lamp into the big set, crawls into it, only the wheel sticks out and spins, his voice from inside; valves glow around his head like a town by night."""
    P.air("home47", .9)
    ground((.36, .18, .065), (.30, .15, .05))
    R_ = K.empty("rad", (.55, 4.6, 0))
    for l_, h in (((0, .40, 1.05), (1.35, .03, 1.05)), ((-1.32, 0, 1.05), (.04, .42, 1.05)), ((1.32, 0, 1.05), (.04, .42, 1.05)), ((0, 0, 2.08), (1.36, .44, .04)), ((0, 0, .04), (1.36, .44, .04))):
        hb(O.WOOD(0), R_, l_, h, bevel=.015)
    r = random.Random(6)
    VV = []
    for i in range(16):
        x, zz, y = -1.05 + .30 * (i % 8), (.10, 1.16)[i // 8], .20 - .12 * (i % 2)
        hb(IRON(), R_, (0, .18, 1.12), (1.28, .20, .025), bevel=0) if i == 8 else None
        s = r.uniform(.8, 1.25)
        m = K.pbr("b_vv%d" % i, (.40, .16, .02), .5, emit=(1, .46, .08), es=.6)
        ball(m, R_, (x, y, zz + .16 * s), (.035, .035, .10 * s))
        ball(GLASS(.12), R_, (x, y, zz + .17 * s), (.085, .085, .19 * s))
        cyl(INK(), R_, (x, y, zz + .02), .075, .05, n=30)
        VV.append((m, i))
    for i in range(9):
        K.tube("wir", [(-1.2 + .3 * i, .32, .3), (-1.0 + .28 * i, .20, .75 + .1 * (i % 3)), (-1.1 + .3 * i, .32, 1.1)], .010, (S0.TOM(), MUST(), GREEN(1))[i % 3], R_)
    b = prince(False)
    sh = Shoe()
    keylight(1.05, (0, 2.8, 1.3))

    def anim(t, lt, u):
        for m, i in VV:
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .45 + .35 * math.sin(7 * t + 1.7 * i)
        sk = 1 - seg(u, .30, .36)
        k = ease(seg(u, .40, .62))
        x, y, zz = lerp(-.62, .30, k), lerp(3.55, 4.05, k), .25 * math.sin(PI * k) + .55 * k
        w = math.sin(22 * t) * sk
        bu(T, t, lt, b, x, y, lerp(.35, 1.2, k), z=zz, look=(.5, 0), wide=1.4, brow=lerp(1.0, .6, k), tilt=1.25 * k + .05 * math.sin(6 * t), arms=(lerp(2.4, 1.5, k), lerp(2.4, 1.8, k)), blink=lt - 1.1)
        sh.put((-.62 + .28 + .06 * w, 3.12, 1.32 + .04 * w) if u < .36 else (lerp(-.30, -.75, seg(u, .36, .42)), 3.2, lerp(1.3, .02, seg(u, .36, .42) ** 2)), (0, .25 * w, .3), 1.05, (6 * t) % 7 if u < .3 else -1)
        dolly(u, (-.45, -.05, 1.15), (.20, .25, 1.30), (.0, 4.2, 1.02), (.12, 4.3, 1.05), 27, (-.05, .05))
        return {}
    return anim


def s_silence(S, T):
    """Silence in three sizes: Ziad opens a small box: in it a dark velvet nothing; from it a larger one, from that a wardrobe of nothing with cotton wool stars, very soft; a pin falls, long, one sees it ring; Ziad catches it."""
    P.air("nite47", 1.1)
    stars(240, 221)
    floor47()
    BX = []
    for i, (x, s) in enumerate(((-.42, .26), (.30, .46), (1.32, .82))):
        E = K.empty("box", (x, 4.3 + .35 * i, 0))
        m = (S0.TOM(), MUST(), PETR())[i]
        for l_, h in (((0, s * .9, s), (s, s * .06, s)), ((-s, 0, s), (s * .06, s * .9, s)), ((s, 0, s), (s * .06, s * .9, s)), ((0, 0, .04 * s), (s, s * .9, .05 * s)), ((0, 0, 2 * s), (s * 1.06, s * .96, .05 * s))):
            hb(m, E, l_, h, bevel=.012)
        hb(K.pbr("b_vlv", (.012, .018, .016), 1.), E, (0, s * .80, s), (s * .93, .01, s * .93), bevel=0)
        for j in range(5 + 3 * i):
            a = 2.4 * j + i
            ball(CREAM(), E, (.62 * s * math.cos(a) * (.4 + .6 * ((j * .37) % 1)), s * .4, s + .62 * s * math.sin(a)), (.022 + .016 * i) * 1.2)
        D_ = K.empty("bxd", (-s, -s * .93, 0), E)
        hb(m, D_, (s, 0, s), (s, s * .05, s * .97), bevel=.012)
        ring(GILD(), D_, (s * 1.7, -s * .08, s), .10 * s ** .5, .018, (PI / 2, 0, 0))
        BX.append((E, D_, i, s))
    PN = K.empty("pin", (0, 0, -9))
    cyl(IRON(), PN, (0, 0, .06), .006, .14)
    ball(S0.TOM(), PN, (0, 0, .14), .022)
    RG = [ring(glow("b_rng", (1, .66, .24), 1.6), None, (0, 0, -9), 1., .010, (0, 0, 0)) for _ in range(3)]
    z = B0.ziad()
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        ks = [ease(seg(u, .06 + .22 * i, .20 + .22 * i)) for i in range(3)]
        for (E, D_, i, s), k in zip(BX, ks):
            pre = ks[i - 1] if i else 1.
            E.scale = (max(.02, ease(pre)),) * 3
            D_.rotation_euler = (0, 0, -1.75 * k)
        z.location = (-1.18, 3.55, 0)
        g = seg(u, .74, .80)
        p = seg(u, .70, .84)
        ct = seg(u, .84, .88)
        zi(T, t, z, (lerp(lerp(.30, .46, ks[1]), .42, g), -.26, lerp(lerp(.80, 1.20, ks[1]), 1.05, g), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.60, pitch=lerp(.10, .02, ks[1]), brows=lerp(.5, 1.2, ks[2]), blink=lt - 2.4)
        PN.location, PN.rotation_euler = ((-.72, 3.25, lerp(2.3, 1.12, p * p)) if u < .84 else (-.75, 3.28, 1.10)) if p > 0 else (0, 0, -9), (.3, .5 + 3 * p, 0)
        for i, o in enumerate(RG):
            e = min(1, max(0, seg(u, .84, .99) * 1.4 - .2 * i))
            o.location, o.scale = (-.73, 3.26, 1.14) if 0 < e < 1 else (0, 0, -9), (.05 + .5 * e,) * 3
        assert ct >= 0
        dolly(u, (-.75, .35, .95), (.25, -.55, 1.35), (-.35, 4.1, .72), (.15, 4.3, .98), 27, (.05, -.05))
        return {}
    return anim


def s_bigger(S, T):
    """A shop for ears: shelves with ears of all sorts: rabbit, elephant, seashell, bat, bread bun ears; Burghi as customer tries on elephant ears, flaps, takes off; the ladder of the shop slides by; he points up: that one! a dish covers the ceiling."""
    P.air("home47", 1.25)
    ground((.36, .18, .065), (.30, .15, .05))
    for j in range(3):
        hb(O.WOOD(0), None, (0, 5.7, .55 + .78 * j), (2.8, .22, .03), bevel=.008)
        for i in range(7):
            x, zz = -2.4 + .8 * i, .58 + .78 * j
            k = (i + 2 * j) % 5
            m = K.pbr("b_ear%d" % k, ((.52, .40, .22), (.30, .26, .16), (.78, .52, .26), (.22, .13, .06), (.60, .34, .11))[k], .7, sss=.2)
            for q in (-1, 1):
                if k == 0:
                    ball(m, None, (x + q * .09, 5.55, zz + .24), (.055, .03, .22), (0, q * .15, 0))
                elif k == 1:
                    ball(m, None, (x + q * .15, 5.55, zz + .20), (.16, .025, .18))
                elif k == 2:
                    ball(m, None, (x + q * .13, 5.52, zz + .11), (.10, .09, .10))
                    ring(m, None, (x + q * .13, 5.44, zz + .12), .06, .02, (PI / 2, 0, 0))
                elif k == 3:
                    K.prim("cone", "bat", m, None, loc=(x + q * .12, 5.55, zz + .17), rot=(0, q * .25, 0), radius1=.09, radius2=.004, depth=.34, vertices=16)
                else:
                    ball(m, None, (x + q * .13, 5.52, zz + .08), (.12, .10, .08))
    b = prince()
    EL = []
    em = K.pbr("b_elm", (.34, .27, .16), .8, sss=.2, bump=.5, bscale=14)
    for q in (-1, 1):
        E = K.empty("ele", (0, 0, 0))
        ball(em, E, (q * .34, 0, -.04), (.36, .03, .38))
        ball(K.pbr("b_eli", (.58, .34, .18), .8, sss=.3), E, (q * .34, -.022, -.05), (.27, .018, .28))
        EL.append((E, q))
    LD = K.empty("ldr", (0, 5.15, 0))
    for q in (-1, 1):
        cyl(O.WOOD(1), LD, (q * .20, .0, 1.3), .025, 2.6, (-.14, 0, 0))
    for i in range(8):
        cyl(O.WOOD(1), LD, (0, -.17 + .045 * i, .25 + .31 * i), .018, .40, (0, PI / 2, 0))
    keylight(1.25, (0, 2.8, 1.3))

    def anim(t, lt, u):
        fl = seg(u, .36, .74)
        fp = .5 * math.sin(16 * t) * (0 < fl < 1)
        zz = .60 * ease(min(1, fl * 2.)) * (1 - ease(seg(u, .72, .80))) + .03 * math.sin(16 * t) * (0 < fl < 1)
        g = seg(u, .80, .88)
        x, y = lerp(-.30, .05, u), 3.65
        a = .10 + .2 * math.sin(1.4 * t)
        bu(T, t, lt, b, x, y, a, z=zz, look=(.2, .8 * g), wide=lerp(1.2, 1.5, g), brow=.9, tilt=.06 * math.sin(5 * t), arms=(lerp(1.9, 2.7, fl) - .9 * g, lerp(1.9, 2.7, fl) + .1 * g), blink=lt - 1.0)
        for E, q in EL:
            e = ease(seg(u, .08, .24))
            c, s = math.cos(a), math.sin(a)
            o = q * lerp(1.3, .27, e)
            E.location = (x + o * c, y + o * s + .02, zz + lerp(.9, 1.33, e))
            E.rotation_euler = (0, 0, a + q * (fp - .15))
        LD.location.x = lerp(1.9, -1.9, ease(seg(u, .05, .95)))
        dolly(u, (.45, -.45, 1.15), (-.25, -.25, 1.40), (.0, 4.4, 1.12), (.02, 4.3, 1.28), 26, (-.05, .05))
        return {}
    return anim


def s_array(S, T):
    """The plain in New Mexico at evening: over the rim of the world 27 dishes come rolling on rails in a Y, like a ballet, turn all together, bow; a man in a leather jacket conducts them from a ladder; Ziad counts on his fingers, gives up."""
    P.air("dawn47", 1.2)
    ground((.50, .35, .15), (.42, .28, .11))
    for i in range(6):
        ball(K.pbr("b_mou%d" % (i % 2), ((.36, .22, .12), (.30, .20, .12))[i % 2], .9), None, (-16 + 6.5 * i, 34, -.6), (5.2, 2, 2.1 + .5 * (i % 3)))
    DI = []
    AR = [(-1.0, .55), (1.0, .55), (.05, 1.0)]
    for k, (dx, dy) in enumerate(AR):
        for j in range(9):
            d = 1.1 + .95 * j * (1 + .06 * j)
            x, y = .45 + dx * d * .85, 7.8 + (dy * d if k < 2 else 1.6 * d)
            DI.append((_bowl(None, (x, y, 0), .92), k, j, x, y))
    for dx, dy in ((-1.0, .55), (1.0, .55), (.05, 1.72)):
        for q in (-.13, .13):
            K.tube("ral", [(.45 + q, 7.8, .03), (.45 + q + dx * 12, 7.8 + dy * 14, .03)], .022, IRON(), None)
    f = Z.folk("captain", (0, 0, 0))
    LD = K.empty("ldr", (.98, 4.6, 0))
    for q in (-1, 1):
        cyl(O.WOOD(1), LD, (q * .20, -.12, .30), .022, .62, (.25, 0, 0))
        cyl(O.WOOD(1), LD, (q * .20, .22, .30), .022, .62, (-.25, 0, 0))
    hb(O.WOOD(0), LD, (0, .05, .60), (.25, .18, .02), bevel=.006)
    BA = K.empty("btn", (0, 0, 0))
    cyl(CREAM(), BA, (0, 0, .15), .008, .34)
    z = B0.ziad((-1.15, 3.55, 0))
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        c = math.sin(2.2 * t)
        for H_, k, j, x, y in DI:
            p = H_.parent
            e = ease(seg(u, .02 + .03 * (8 - j), .22 + .03 * (8 - j)))
            sx, sy = (AR[k][0] * 9 * (1 - e), AR[k][1] * 9 * (1 - e))
            p.location = (x + sx, y + sy, 0)
            b_ = ease(seg(u, .56, .66)) * (1 - ease(seg(u, .78, .88)))
            H_.rotation_euler = (lerp(.45, .95, b_) + .06 * math.sin(2.2 * t + .2 * j), .35 * math.sin(1.1 * t - .15 * j) * (1 - b_), 0)
        f.R.location, f.R.rotation_euler = (.98, 4.62, .62), (0, 0, 2.6)
        f.pose(t, look=(0, .2), wide=1.1, brow=.6, tilt=.06 * c, blink=t, a=(.36, -.30, .95 + .16 * c), b=(-.36, -.30, .95 - .16 * c))
        BA.location, BA.rotation_euler = (.98 - .40, 4.88, 1.62 - .16 * c), (-.4, -.5 + .4 * c, 0)
        n = seg(u, .30, .8)
        zi(T, t, z, (.32, -.32, 1.18 + .02 * math.sin(9 * t), .1, lerp(.9, .1, n)), (-.20, -.34, 1.10, -.1, lerp(.1, .9, n)), 1, yaw=lerp(.55, .25, seg(u, .7, .8)), pitch=.04, brows=lerp(.5, 1.3, n), blink=lt - 2.2)
        dolly(u, (-.55, -.25, 1.05), (.15, -.95, 1.85), (.10, 6.4, 1.05), (.20, 6.4, 1.15), 25, (.05, -.05))
        return {}
    return anim


def s_ears(S, T):
    """Burghi has put on a crown of twenty seven little dishes that all turn after his glance; he whirls, they wind his neck spring up, it whips back; a butterfly lands, 27 dishes look at it."""
    P.air("day47", 1.2)
    ground((.50, .35, .15), (.42, .28, .11))
    for i in range(7):
        x = -3 + 1.0 * i
        ball(GREEN(i), None, (x, 7 + (i % 3), .2), (.22, .2, .30))
        for q in (-1, 1):
            K.tube("cac", [(x + q * .15, 7 + (i % 3), .2), (x + q * .36, 7 + (i % 3), .25), (x + q * .36, 7 + (i % 3), .55)], .07, GREEN(i), None)
    b = prince(False)
    CR = K.empty("cr27", (0, 0, 0))
    DI = []
    for i in range(27):
        k = 0 if i < 13 else 1 if i < 22 else 2
        n, i0 = (13, 9, 5)[k], (0, 13, 22)[k]
        a = 2 * PI * (i - i0) / n
        R_, h = (.34, .23, .11)[k], (.02, .20, .34)[k]
        H_ = K.empty("d27", (R_ * math.cos(a), R_ * .95 * math.sin(a), h), CR)
        cyl(GILD(), CR, (R_ * .8 * math.cos(a), R_ * .76 * math.sin(a), h - .06), .008, .10, (.4 * math.sin(a), -.4 * math.cos(a), 0))
        V.lathe("d27", [(0, .012), (.04, .02), (.085, .055), (.09, .055), (.04, .008), (0, 0)], CREAM(), H_, n=30)
        ball(S0.TOM(), H_, (0, 0, .065), .012)
        DI.append((H_, a))
    BF = K.empty("btf", (0, 0, 0))
    ball(INK(), BF, (0, 0, 0), (.012, .05, .012))
    WG = []
    for q in (-1, 1):
        w = K.empty("btw", (0, 0, 0), BF)
        ball(MUST(), w, (q * .07, -.02, 0), (.07, .055, .004))
        ball(S0.TOM(), w, (q * .05, .05, 0), (.05, .04, .004))
        WG.append((w, q))
    keylight(1.25, (0, 2.8, 1.3))

    def anim(t, lt, u):
        sp = seg(u, .20, .46)
        a = 2 * PI * ease(sp)
        x, y, zz = .02, 3.45, 0
        bk = seg(u, .46, .52)
        a = a * (1 - bk) if bk < 1 else 0
        k = seg(u, .54, .68)
        bf = Vector((lerp(1.6, .62, ease(k)), 3.05, lerp(2.2, 1.55, ease(k)) + .06 * math.sin(6 * t)))
        bu(T, t, lt, b, x, y, a + .08 * math.sin(2 * t), z=zz, look=(.7 * (u > .54) + .4 * math.sin(3 * t) * (u < .2), .3 * (u > .54)), wide=1.2 + .5 * bk * (1 - k), brow=1.0, tilt=.05 * math.sin(3 * t) + .15 * math.sin(20 * t) * math.exp(-8 * seg(u, .52, .8)) * (u > .5), arms=(1.9, 2.0), blink=lt - 1.2)
        CR.location, CR.rotation_euler = (x, y, zz + 1.62), (0, .05 * math.sin(3 * t), a)
        tgt = bf - Vector((x, y, 1.75)) if u > .54 else Vector((math.sin(1.7 * t), -1, .8))
        d = tgt.normalized()
        rot = d.to_track_quat("Z", "Y").to_euler()
        for H_, q in DI:
            H_.rotation_euler = rot if u > .56 else (rot[0] * .6 + .2 * math.cos(q), rot[1] * .6 + .2 * math.sin(q), 0)
        BF.location, BF.rotation_euler = bf, (.5, 0, .7)
        for w, q in WG:
            w.rotation_euler = (0, q * (.2 - .9 * abs(math.sin(11 * t))), 0)
        dolly(u, (-.35, .15, 1.15), (.25, .35, 1.50), (.05, 4.0, 1.18), (.08, 4.0, 1.30), 28, (.05, -.05))
        return {}
    return anim


def s_quality(S, T):
    """The silence served like in a fine restaurant: a silver dome, a waiter-star, Ziad with a napkin lifts it: a crystal bowl with a perfectly clear nothing that sparkles; he smells it, nods like a taster; the label: a golden ear."""
    palace(.85, False)
    ctp = cyl(CREAM(), None, (.55, 4.1, .72), 1., .03, n=120)
    ctp.scale = (.95, .54, 1)
    af, hf = np.meshgrid(np.linspace(0, 2 * PI, 160), np.linspace(0, 1, 8))
    rp = 1 + (.02 + .05 * hf) * np.cos(22 * af) + .05 * hf
    K.mesh("tcl", np.stack([.55 + .93 * rp * np.cos(af), 4.1 + .53 * rp * np.sin(af), .73 - .60 * hf], -1).reshape(-1, 3), OK.grid(160, 8), CREAM(), None)
    for q in (-1, 1):
        cyl(GILD(), None, (.55 + q * .66, 4.2, .78), .05, .06)
        cyl(CREAM(), None, (.55 + q * .66, 4.2, .98), .022, .36)
        ball(glow("b_cfl", (1, .62, .18), 2.4), None, (.55 + q * .66, 4.2, 1.20), (.018, .018, .04))
    sl = K.pbr("b_slv", (.66, .62, .48), .16, metal=.35, coat=.8)
    cyl(sl, None, (.55, 3.95, .75), .40, .02, n=90)
    DM = K.empty("dom", (0, 0, 0))
    V.lathe("dom", [(.36, 0), (.35, .12), (.27, .27), (.12, .35), (0, .37)], sl, DM, n=90)
    ball(GILD(), DM, (0, 0, .41), .045)
    V.lathe("cry", [(0, 0), (.10, 0), (.10, .015), (.03, .04), (.04, .09), (.17, .14), (.23, .27), (.215, .27), (.16, .155), (0, .11)], GLASS(.10), None, n=100).location = (.55, 3.95, .76)
    SP = [(K.empty("spk", (0, 0, -9)), i) for i in range(9)]
    for E, i in SP:
        for q in range(2):
            ball(glow("b_spk", (1, .76, .36), 2.2), E, (0, 0, 0), (.006, .006, .055) if q else (.055, .006, .006))
    TG = K.empty("tag", (.55, 3.70, .84))
    hb(CREAM(), TG, (0, 0, 0), (.075, .004, .055), bevel=.002)
    ring(GILD(), TG, (0, -.008, .005), .026, .007, (PI / 2, 0, 0))
    ball(GILD(), TG, (.0, -.008, .0), .010)
    gs = Guests(8, 61)
    z = B0.ziad((-.72, 3.75, 0))
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        gs.put(t, .3, wide=1.3)
        k = ease(seg(u, .26, .42))
        off = ease(seg(u, .42, .54))
        DM.location, DM.rotation_euler = (.55 - .10 * off, 3.95 + .10 * off, .77 + .95 * k + .4 * off), (0, .25 * k, 0)
        if off >= 1:
            DM.location = (1.45, 4.6, .74)
        for E, i in SP:
            a = 1.9 * i
            s = max(0, math.sin(4 * t + 2.1 * i)) * k
            E.location = (.55 + .14 * math.cos(a), 3.92 + .05 * math.sin(a), .96 + .10 * math.sin(2.3 * i)) if s > 0 else (0, 0, -9)
            E.scale = (s, s, s)
        g = seg(u, .56, .68)
        n = seg(u, .74, .80)
        zi(T, t, z, (lerp(lerp(.56, .62, k), .34, g), lerp(-.02, -.28, g), lerp(1.02 + .42 * k, 1.18, g), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.68, lean=.14 * g * (1 - n), pitch=.12 * g + .06 * math.sin(9 * t) * n, brows=lerp(.5, 1.2, g), blink=.05 if .60 < u < .76 else lt - 1.1)
        dolly(u, (-.35, .35, 1.25), (.25, .85, 1.25), (.05, 4.0, 1.02), (.12, 4.0, 1.05), 27, (-.05, .05))
        return {}
    return anim


def s_still(S, T):
    """Blue hour on the plain: all twenty seven dishes sleep with their faces up, dew in them; Burghi small on the rails between them, puts the shoe down on a rail, sits beside it, holds his cape over it against the cold; a star falls."""
    P.air("nite47", 1.25)
    stars(480, 223)
    ground((.12, .14, .055), (.085, .105, .045))
    for i in range(12):
        x, y = (-1) ** i * (1.35 + .30 * (i // 2)), 4.9 + 1.5 * (i // 2)
        _bowl(None, (x, y, 0), 1.15).rotation_euler = (.10, 0, 0)
    for q in (-.30, .30):
        K.tube("ral", [(.05 + q, 2.2, .05), (.05 + q, 22, .05)], .030, IRON(), None)
    for i in range(26):
        hb(O.WOOD(1), None, (.05, 2.5 + .42 * i, .018), (.50, .09, .02), bevel=.005)
    b = prince()
    sh = Shoe()
    SS = K.tube("fal", [(0, 0, 0)] * 8, .045, glow("b_spk", (1, .76, .36), 2.2), None, [.05, .2, .35, .5, .65, .8, .9, 1])
    sl = K.light("POINT", (.42, 3.25, .45), 0, (1, .70, .30), .08)
    keylight(1.05, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = seg(u, .04, .22)
        sh.put((lerp(.10, .42, k), lerp(3.35, 3.45, k), lerp(.95, .07, ease(k))), (0, 0, .35), 1.1, (1.6 * t) % 7)
        sl.data.energy = 5 + 3 * math.sin(3 * t)
        d = seg(u, .22, .36)
        bu(T, t, lt, b, -.22, 3.65, .35, z=-.10 * d, look=(.6, -.6 + .9 * seg(u, .62, .70)), wide=lerp(.9, .7, d) + .6 * seg(u, .62, .7), brow=.9, tilt=lerp(.02, .12, d) - .10 * seg(u, .62, .70), nod=.04, arms=(1.7, lerp(1.9, 2.2, d)), blink=lt - 2.)
        f = seg(u, .60, .80)
        A.pts(SS, [tuple(Vector((2.2, 17, 6.6)).lerp(Vector((-2.6, 17, 4.4)), max(0, f - .22 * (1 - q)))) for q in np.linspace(0, 1, 8)] if 0 < f < 1 else [(0, 0, -9)] * 8)
        dolly(u, (.30, .65, .75), (-.15, -.75, 1.75), (.02, 4.0, .72), (.02, 4.8, 1.12), 26, (.04, -.03))
        return {}
    return anim
