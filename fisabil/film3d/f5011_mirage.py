"""FILM 50, scene 11: five days behind a mirage.

Lines: 0 Z and the third accused... is your eyes! | 1 B my eyes?! they are new! | 2 Z a hundred years ago an explorer saw mountains behind the ice! | 3 B new mountains?! how much does he sell them for? | 4 Z his guide, who was from that place, told him: this is mist! | 5 B and of course... he did not listen to the guide! | 6 Z he walked after them for five days... over a frozen sea! | 7 B and what did he find on the fifth day? | 8 Z no mountains... and no valleys! it was a mirage!"""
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
    from atlas import CHRT, PAP, PUM, SND, WAT, Chair, Chart, Crab, Hull, Land, Raft, Sea, Whale, deed, isle, mapsky, owner, palm, pum, rose, seller, swell, town, ziad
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
SOURCES = [(2, 2, "Wikipedia"), (4, 4, "Wikipedia"), (6, 6, "Wikipedia"), (8, 8, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_accuse)), dict(t0=w(1) - .3, f=live(s_eyes)), dict(t0=w(2) - .3, f=live(s_peaks)), dict(t0=w(3) - .3, f=live(s_price)),
            dict(t0=w(4) - .3, f=live(s_mist)), dict(t0=w(5) - .3, f=live(s_deaf)), dict(t0=w(6) - .3, f=live(s_five)), dict(t0=w(7) - .3, f=live(s_fifth)),
            dict(t0=w(8) - .3, f=live(s_mirage))]


def snow(z=0., seed=1, y=(.8, 24), x=(-13, 13), amp=.10):
    """Frozen sea: straw-coloured snow in long drifts with green cracks."""
    n, k = 120, 80
    X, Y = np.meshgrid(np.linspace(*x, n), np.linspace(*y, k))

    def hh(a, b):
        return z + amp * (np.sin(.8 * a + .5 * b + seed) * np.cos(.45 * b) + .35 * np.sin(2.3 * a - .9 * b + seed))
    K.mesh("sno", np.stack([X, Y, hh(X, Y)], -1).reshape(-1, 3), OK.grid(n, k), K.pbr("a_sno", (.70, .60, .36), .75, bump=.5, bscale=9, sss=.15), None)
    r = random.Random(seed)
    for i in range(6):
        a, b = r.uniform(-7, 7), r.uniform(6, 15)
        p = []
        for j in range(12):
            p.append((a, b, float(hh(a, b)) + .012))
            a += r.uniform(.2, .55)
            b += r.uniform(-.35, .35)
        K.tube("crk", p, .022, PETR(), None, [.2] + [1] * 10 + [.2])
    return hh


def fur(kind="clerk1", s=1., m=None, col=(.24, .15, .070)):
    """A traveller of the far north: a thick coat with a fur collar, a fur cap."""
    f = folk(kind, (0, 0, 0), 0, s)
    m = K.pbr("a_fur%d" % int(1000 * col[0]), col, 1., bump=2.2, bscale=26, col2=tuple(1.4 * q for q in col), cscale=9)
    V.lathe("fur", [(.262, .0), (.292, .04), (.292, .12), (.24, .17), (.22, .24), (.10, .27), (0, .27)], m, f.H, n=60).location = (0, .02, .22)
    for q in (-1, 1):
        ball(m, f.H, (q * .262, .02, .12), (.055, .10, .13))
    for k in range(12):
        a = 2 * PI * k / 12
        ball(m, f.B, (.22 * math.cos(a), .18 * math.sin(a), .98), (.09, .08, .08))
    return f


class Sled:
    """A long wooden sledge with a load under a tomato blanket; runners along x."""

    def __init__(self):
        self.E = E = K.empty("sld", (0, 0, 0))
        for q in (-1, 1):
            K.tube("sld", [(-.75, q * .24, .03), (.55, q * .24, .03), (.85, q * .24, .12), (.95, q * .24, .30)], .022, O.WOOD(1), E)
            for x in (-.6, -.1, .4):
                cyl(O.WOOD(1), E, (x, q * .24, .11), .016, .17)
        for i in range(7):
            hb(O.WOOD(0), E, (-.68 + .20 * i, 0, .20), (.07, .27, .012), bevel=.004)
        ball(S0.TOM(), E, (-.15, 0, .36), (.52, .25, .19))
        for x in (-.4, -.1, .2):
            ring(LEATHER(), E, (x, 0, .34), .235, .012, (0, PI / 2, 0))
        cyl(BRAS(), E, (.35, 0, .44), .10, .16)


def peaks(seed=3, y=20., n=9, k=1.):
    """The mountains of a mirage: tall soft golden towers that hang over the horizon. Returns (material, mesh, put(t, a, shift))."""
    m = K.pbr("a_mir", (.80, .34, .07), .9, alpha=.85, emit=(.95, .38, .07), es=.50)
    x = np.linspace(-9, 9, 150)
    r = np.random.default_rng(seed)
    top = np.zeros_like(x) + .5
    for i in range(n):
        c, h, w = r.uniform(-7, 7), r.uniform(1.6, 3.8) * k, r.uniform(.5, 1.2)
        top = np.maximum(top, h - (np.abs(x - c) / w) ** 1.25)
    o = K.mesh("mir", np.zeros((300, 3)), OK.grid(150, 2), m, None, smooth=False)

    def put(t, a=1., tear=0., z=0.):
        w = .10 * np.sin(2.2 * x + 2.1 * t) + .05 * np.sin(5 * x - 3 * t)
        b = z + .28 + tear * (1.2 + .5 * np.sin(1.7 * x + t)) + .06 * np.sin(3 * x + 2 * t)
        tp = z + np.maximum(.3, top * (1 - .75 * tear)) + w * (1 + 2 * tear) + tear * 1.4
        A.put(o, np.concatenate([np.stack([x + .15 * np.sin(2 * t + x), 0 * x + y, b], -1), np.stack([x, 0 * x + y, np.maximum(tp, b)], -1)]))
        B = m.node_tree.nodes["Principled BSDF"].inputs
        B["Alpha"].default_value = .88 * a
        B["Emission Strength"].default_value = .50 * a
    return put


def s_accuse(S, T):
    """A court of ice: Ziad on a stool of snow lets a mustard spot light swing over the empty seats, over a bear of paper, over the chair: it stops on Burghi's face; his two eyes are larger than ever and try to look away in two directions."""
    P.air("ice50", 1.15)
    SK = mapsky(24., 173)
    hh = snow(seed=2)
    for j in range(2):
        for i in range(7):
            hb(K.pbr("a_blc", (.56, .66, .50), .3, coat=.6, bump=.3, bscale=7), None, (-3.6 + 1.2 * i + .6 * (j % 2), 9.0 + .55 * j, .22 + .44 * j), (.57, .27, .215), (0, 0, .02 * math.sin(5 * i)), bevel=.04)
    BR_ = K.empty("bea", (-1.95, 7.6, .02))
    fm = K.pbr("a_bea", (.66, .54, .32), 1., bump=1.6, bscale=30)
    ball(fm, BR_, (0, 0, .42), (.36, .30, .44))
    ball(fm, BR_, (0, -.10, .98), (.25, .24, .23))
    ball(fm, BR_, (0, -.32, .92), (.11, .10, .09))
    ball(INK(), BR_, (0, -.42, .95), (.035, .025, .028))
    for q in (-1, 1):
        ball(fm, BR_, (q * .17, -.04, 1.17), .075)
        ball(INK(), BR_, (q * .09, -.315, 1.03), .02)
        ball(fm, BR_, (q * .33, -.12, .50), (.10, .12, .24))
        ball(fm, BR_, (q * .18, -.26, .08), (.13, .18, .09))
    CH = Chair()
    b = owner()
    z = ziad((0, 0, 0))
    hb(K.pbr("a_blc", (.56, .66, .50), .3, coat=.6, bump=.3, bscale=7), None, (-1.45, 5.35, .14), (.36, .32, .16), bevel=.05)
    LP = K.empty("lmp", (-1.02, 4.95, 1.62))
    K.prim("cone", "lmp", S0.TOM(), LP, loc=(.02, 0, 0), rot=(0, -PI / 2, 0), radius1=.16, radius2=.05, depth=.22, vertices=40)
    ball(glow("a_lm6", (1, .84, .5), 2.4), LP, (.10, 0, 0), .07)
    L_ = K.light("SPOT", (0, 0, 0), 900, (1, .80, .42), .06)
    L_.data.spot_size, L_.data.spot_blend = .34, .25
    keylight(.95, (0, 2.6, 1.6))

    def anim(t, lt, u):
        SK(t)
        k = seg(u, .02, .62)
        P_ = [Vector((-1.95, 7.4, .9)), Vector((.4, 9.0, .6)), Vector((2.6, 7.2, .5)), Vector((1.15, 4.8, 1.28))]
        s = 3 * k
        j = min(2, int(s))
        tg = P_[j].lerp(P_[j + 1], ease(s - j)) if s < 3 else P_[3]
        L_.location = (-.95, 4.80, 1.64)
        d = tg - L_.location
        L_.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
        LP.rotation_euler = (0, -math.atan2(d.z, math.hypot(d.x, d.y)), math.atan2(d.y, d.x))
        z.location = (-1.45, 5.25, .30)
        zi(T, t, z, (.42, -.32, 1.30, .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.3 + .35 * k, pitch=.05, lean=.06, brows=.8, blink=lt - 1.6)
        CH.put((2.5, 6.6, float(hh(2.5, 6.6))), .2, 1.2, 0)
        f = seg(u, .60, .66)
        bu(T, t, lt, b, 1.15, 4.85, -.05 - .3 * (1 - f), z=float(hh(1.15, 4.85)) + .03, look=(lerp(.7, .95 * math.sin(5 * t), f), lerp(.2, .1, f)), wide=1.0 + .6 * f, brow=lerp(.2, 1.3, f), tilt=.06 * math.sin(9 * t) * f, arms=(1.2 + 1.0 * f, 1.2 + 1.0 * f), blink=lt - 1. if f < .5 else 9)
        dolly(u, (-.95, .35, 1.15), (.75, .65, 1.45), (-.05, 5.9, .98), (.35, 5.6, 1.08), lerp(22, 26, u), (.05, -.05))
        return {}
    return anim


def s_eyes(S, T):
    """An optician of snow: both his eyes lie in an open velvet case with guarantee tape round them, he himself wears two buttons instead; he polishes an eye with his bow tie, screws it in: click: now it looks at the ceiling; he turns it like a radio knob."""
    P.air("room50", 1.25)
    room(4, 8.0, 179)
    hb(O.WOOD(1), None, (0, 5.0, .62), (1.7, .55, .04), bevel=.02)
    for q in (-1, 1):
        hb(O.WOOD(1), None, (q * 1.5, 5.0, .30), (.05, .45, .30), bevel=.01)
    BX = K.empty("cse", (-.75, 4.85, .665))
    hb(INK(), BX, (0, 0, .04), (.40, .22, .045), bevel=.02)
    hb(S0.TOM(), BX, (0, 0, .085), (.36, .18, .010), bevel=.01)
    LI = K.empty("cli", (0, .21, .08), BX)
    LI.rotation_euler = (1.8, 0, 0)
    hb(INK(), LI, (0, -.21, .02), (.40, .22, .03), bevel=.02)
    hb(S0.TOM(), LI, (0, -.21, -.012), (.36, .18, .006), bevel=0)
    b = owner()
    H_ = bpy.data.objects["b_head"]
    EY = []
    for i in range(2):
        E = K.empty("eyb", (0, 0, 0))
        ball(CREAM(), E, (0, 0, 0), .135)
        cyl(INK(), E, (0, -.118, 0), .062, .03, (PI / 2, 0, 0), n=40)
        ball(IVOR(), E, (-.025, -.138, .03), .016)
        cyl(BRAS(), E, (0, .14, 0), .035, .07, (PI / 2, 0, 0), n=20)
        TG = K.empty("tag", (.12, -.04, -.10), E)
        hb(MUST(), TG, (.05, 0, -.05), (.055, .004, .032), (0, .5, 0), bevel=.003)
        EY.append((E, TG, i))
    for i in range(6):
        ball((MUST(), PETR(), S0.TOM())[i % 3], None, (.55 + .16 * i, 5.15 + .05 * (i % 2), .69), .045)
    keylight(1.25, (0, 2.6, 1.6))

    def anim(t, lt, u):
        k = [seg(u, .10, .34), seg(u, .40, .60)]
        s = math.sin(12 * t)
        bu(T, t, lt, b, .42, 5.75, -.08 + .10 * math.sin(2 * t), z=.20, look=(0, 0), wide=.02 if u < .62 else 1.3, brow=1.0, tilt=.06 * math.sin(3 * t), arms=(1.75 + .15 * s * (u < .6), 1.8 - .15 * s), blink=.05 if u < .60 else 9)
        for E, TG, i in EY:
            q = 1 - 2 * i
            p0 = Vector((-.75 + .17 * (1 if i == 0 else -1), 4.83, .86))
            hold = Vector((.42 - .42, 5.28, 1.16 + .03 * s))
            p1 = Vector((.42 + q * .155, 5.42, 1.44))
            v = k[i]
            if v < .5:
                p = p0.lerp(hold, ease(2 * v)) + Vector((0, 0, .3 * math.sin(PI * 2 * v) * .5))
            else:
                p = hold.lerp(p1, ease(2 * v - 1))
            E.location = p if u < .62 else (0, 0, -9)
            E.rotation_euler = (.9 * (1 - ease(2 * v)) if v < .5 else -.8 * (v >= 1), 6 * PI * seg(v, .8, 1.) + .3 * s * (.3 < v < .6), 0)
            TG.scale = (1 if v < .7 else .001,) * 3
        dolly(u, (.65, .95, 1.35), (-.25, 1.65, 1.45), (-.10, 5.2, 1.12), (.20, 5.2, 1.22), lerp(25, 30, u), (-.05, .04))
        return {}
    return anim


def s_peaks(S, T):
    """The golden wide of the north: on a ridge of frozen sea a small figure in fur with a spy glass; behind the flat horizon a whole range of glowing mountains grows up into the sky, valleys, needles, snow caps; two sledges stop; the scarf blows."""
    P.air("ice50", 1.25)
    SK = mapsky(26., 181)
    hh = snow(seed=5, y=(.8, 25))
    PK = peaks(4, 21.)
    f = fur("clerk1", 1.)
    g = fur("clerk2", .98, col=(.40, .27, .12))
    TB = K.empty("tel", (0, 0, 0))
    cyl(BRAS(), TB, (0, 0, 0), .045, .24, (PI / 2, 0, 0))
    cyl(LEATHER(), TB, (0, -.20, 0), .058, .20, (PI / 2, 0, 0))
    S1, S2 = Sled(), Sled()
    a, w = np.meshgrid(np.linspace(0, 1, 16), np.linspace(-1, 1, 4))
    SC = K.mesh("scf", np.zeros((64, 3)), OK.grid(16, 4), S0.TOM(), None)
    FL = [(ball(IVOR(), None, (0, 0, -9), .012), random.Random(i).random(), i) for i in range(50)]
    b = owner()
    keylight(1.15, (0, 2.6, 1.6))

    def anim(t, lt, u):
        SK(t)
        gk = ease(seg(u, .16, .62))
        PK(t, min(1, 1.6 * gk), .25 * (1 - gk), -2.4 * (1 - gk) + .1)
        fx = .55
        f.R.location, f.R.rotation_euler = (fx, 7.2, float(hh(fx, 7.2)) - .02), (0, 0, PI - .35)
        f.pose(t, (0, .3), 1.2, 1., 0, 0, .03 * math.sin(2 * t), .06, blink=lt - 1., a=(.12, -.42, 1.28), b=(-.14, -.44, 1.26))
        q = f.R.matrix_basis @ Vector((.02, -.40, 1.30))
        TB.location, TB.rotation_euler = q, (-.06, 0, PI - .35)
        g.R.location, g.R.rotation_euler = (1.65, 6.8, float(hh(1.65, 6.8)) - .02), (0, 0, -.5)
        g.pose(t, (-.5, .3), .8, .2, .25 * math.sin(1.4 * t), 0, 0, 0, blink=lt - 2., a=hnd(1, .5, -.2), b=hnd(-1, .5, -.2))
        S1.E.location, S1.E.rotation_euler = (2.9, 6.2, float(hh(2.9, 6.2))), (0, 0, 2.7)
        S2.E.location, S2.E.rotation_euler = (-2.6, 8.2, float(hh(-2.6, 8.2))), (0, 0, .4)
        p = Vector(f.R.location) + Vector((-.10, .05, 1.08))
        A.put(SC, np.stack([p.x - .9 * a, p.y + .06 * np.sin(6 * a - 6 * t), p.z + .10 * a + .10 * a * np.sin(7 * a - 7 * t) + .055 * w], -1).reshape(-1, 3))
        for o, v, i in FL:
            e = (.35 * t * (.6 + v) + v) % 1
            o.location = (4 - 8 * e, 3.5 + 5 * random.Random(i + 7).random(), .3 + 2.6 * random.Random(i + 77).random() + .2 * math.sin(6 * e + i))
        bu(T, t, lt, b, -1.35, 4.9, -.7 + .3 * math.sin(t), z=float(hh(-1.35, 4.9)) + .03 + .06 * abs(math.sin(5 * t)) * (u > .4), look=(.7, .6), wide=1.35, brow=1.2, tilt=.07 * math.sin(3 * t), arms=(1.6, lerp(1.2, 2.3, gk)), blink=lt - 2.4)
        dolly(ease(u), (-.95, .35, .95), (.45, .85, 1.65), (.05, 8, 1.25), (.15, 9, 1.65), lerp(24, 21, u), (.05, -.05))
        return {}
    return anim


def s_price(S, T):
    """Burghi has set up a stall in the snow: he sells the mirage: price tags hang from the sky on every summit; he pulls one golden mountain nearer with a rope, it drifts like a balloon, sags, slips through his claws like smoke."""
    P.air("ice50", 1.25)
    SK = mapsky(26., 191)
    hh = snow(seed=7)
    PK = peaks(9, 21., 8, .8)
    hb(O.WOOD(1), None, (1.2, 5.7, .42), (.85, .32, .40), bevel=.02)
    hb(O.WOOD(0), None, (1.2, 5.66, .84), (.95, .40, .03), bevel=.01)
    for q in (-1, 1):
        cyl(BRAS(), None, (1.2 + q * .85, 5.9, 1.2), .025, 2.4)
    for k in range(8):
        hb((S0.TOM(), IVOR())[k % 2], None, (.36 + .24 * k, 5.65, 2.38), (.12, .42, .015), (.4, 0, 0), bevel=.004)
    TG = []
    for i, (x, z_) in enumerate(((-3.6, 3.9), (-1.4, 4.6), (1.2, 4.3), (4.2, 4.8))):
        E = K.empty("tag", (x, 14, z_))
        hb(MUST(), E, (0, 0, 0), (.42, .02, .24), bevel=.03)
        ball(INK(), E, (-.33, -.02, 0), .035)
        for k in range(3):
            hb(INK(), E, (.02 + .11 * (k % 2) * 0, -.025, .10 - .10 * k), (.22 - .05 * k, .004, .018), bevel=0)
        K.tube("tgs", [(-.33, 0, 0), (-.40, 0, 1.2), (-.38, 0, 3.4)], .012, LEATHER(), E)
        TG.append((E, i))
    MT = K.empty("mtn", (0, 0, 0))
    mm = K.pbr("a_mi2", (.85, .40, .09), .9, alpha=.8, emit=(.95, .42, .08), es=.40)
    CN = [K.prim("cone", "mtn", mm, MT, loc=((-.42, 0, .40)[k], .05 * k, (.38, .60, .34)[k]), radius1=(.42, .56, .40)[k], radius2=.02, depth=(.76, 1.2, .68)[k], vertices=10) for k in range(3)]
    RP = K.tube("rop", [(0, 0, .1 * k) for k in range(8)], .014, LEATHER(), None)
    b = owner()
    CH = Chair()
    z = ziad((2.55, 5.2, 0))
    PF = [(ball(mm, None, (0, 0, -9), .1), i) for i in range(18)]
    keylight(1.2, (0, 2.6, 1.6))
    assert CN

    def anim(t, lt, u):
        SK(t)
        PK(t, 1., .10 + .05 * math.sin(t), .05)
        for E, i in TG:
            E.rotation_euler = (0, .16 * math.sin(1.8 * t + 1.3 * i), 0)
        pl = ease(seg(u, .06, .50))
        va = seg(u, .66, .90)
        s = 1 + .04 * math.sin(3 * t)
        m = Vector((-3.0, 9.0, 1.5)).lerp(Vector((-1.75, 5.3, .55)), pl) + Vector((0, 0, .08 * math.sin(2 * t)))
        MT.location = m
        MT.scale = (s * (1 + .6 * va), s, s * max(.001, 1 - va))
        mm.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = .75 * (1 - va)
        for o, i in PF:
            r = random.Random(i)
            e = seg(u, .66 + .1 * r.random(), .98)
            o.location = m + Vector((r.uniform(-.6, .6) * (1 + e), -.2 * e, .1 + r.random() * .8 + .9 * e)) if 0 < e < 1 else (0, 0, -9)
            o.scale = (.05 + .14 * e,) * 3
        x = -.45
        tg = .10 * math.sin(6 * t) * (u < .5)
        bu(T, t, lt, b, x, 5.05, .45 * (1 - va) - .1, z=float(hh(x, 5.05)) + .03, look=(-.7 * (1 - va), .1 + .3 * va), wide=1.2 + .2 * va, brow=lerp(.9, .3, va), tilt=.10 + tg - .15 * va, arms=(1.5 + .8 * va, 1.8 + 2 * tg), blink=lt - 1.4)
        CH.put((-.02, 5.55, float(hh(0, 5.5))), .2, 1.05, 0)
        h = Vector((x - .42, 4.85, .98))
        A.pts(RP, [tuple(h.lerp(m + Vector((.35, 0, .45)), k / 7) + Vector((0, 0, -.14 * math.sin(PI * k / 7)))) for k in range(8)] if va <= 0 else [tuple(h + Vector((-.05 * k, .02 * k, -.10 * k))) for k in range(8)])
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.40, -.32, 1.18 + .04 * math.sin(3 * t), .1, .3), 1, yaw=-.55, pitch=.03, lean=.03, brows=.8, blink=lt - 1.)
        dolly(u, (.85, .15, 1.25), (-.65, .35, 1.55), (.15, 6.2, 1.35), (-.15, 6.2, 1.25), lerp(21, 23, u), (-.05, .05))
        return {}
    return anim


def s_mist(S, T):
    """The guide, warm and calm in a coat of honey-coloured fur, breathes into the cold air: his breath makes the same small mountains; he wipes them away with one mitten, looks at the explorer, points to the horizon; the mountains there tremble in the same rhythm."""
    P.air("ice50", 1.2)
    SK = mapsky(26., 193)
    hh = snow(seed=9)
    PK = peaks(4, 21.)
    g = fur("clerk2", 1.06, col=(.40, .27, .12))
    f = fur("clerk1", 1.02)
    mm = K.pbr("a_mi3", (.92, .56, .18), .9, alpha=.7, emit=(1, .55, .16), es=.45)
    BR = [K.prim("cone", "brm", mm, None, loc=(0, 0, -9), radius1=.17, radius2=.012, depth=.42, vertices=10) for _ in range(5)]
    PF = [(ball(mm, None, (0, 0, -9), .1), i / 14, i) for i in range(14)]
    S1 = Sled()
    keylight(1.2, (0, 2.6, 1.6))

    def anim(t, lt, u):
        SK(t)
        PK(t, .9, .10 + .35 * max(0, math.sin(PI * seg(u, .62, .90))), .05)
        gx, fx = -.95, 1.05
        wp = seg(u, .44, .58)
        pt = ease(seg(u, .60, .70))
        g.R.location, g.R.rotation_euler = (gx, 5.2, float(hh(gx, 5.2)) - .02), (0, 0, .50 - .2 * pt)
        g.pose(t, (.5, lerp(.1, .3, pt)), .8, .3, .15 * (wp > 0) * math.sin(6 * t), -.05 * seg(u, .02, .1) * (u < .3), 0, .06 * (u < .3), .8 * (.04 < u < .30), blink=lt - 1.7, a=(lerp(.30, .62, math.sin(PI * wp)) if u < .60 else lerp(.30, .58, pt), -.42, lerp(1.02, 1.36, math.sin(PI * wp)) if u < .60 else lerp(1.0, 1.42, pt)), b=hnd(-1, .5, -.2))
        f.R.location, f.R.rotation_euler = (fx, 5.35, float(hh(fx, 5.35)) - .02), (0, 0, -.45)
        f.pose(t, (lerp(-.6, .4, seg(u, .74, .82)), lerp(-.1, .5, seg(u, .74, .82))), 1.2, .8, .10 * math.sin(2 * t), 0, .05 * math.sin(2 * t), 0, blink=lt - 1., a=(.30, -.36, 1.05), b=(-.30, -.36, 1.05))
        S1.E.location, S1.E.rotation_euler = (2.7, 7.0, float(hh(2.7, 7.0))), (0, 0, 2.9)
        ap = ease(seg(u, .08, .34))
        c = Vector((.08, 4.95, 1.28))
        for i, o in enumerate(BR):
            q = (-.30, -.14, .02, .19, .33)[i]
            w = seg(wp, .15 * i, .15 * i + .3)
            o.location = c + Vector((q + .5 * w, 0, .02 * math.sin(3 * t + i) + (.0, .06, .10, .05, -.02)[i] + .2 * w)) if ap > .01 and w < 1 else (0, 0, -9)
            s = max(.001, seg(ap, .12 * i, .12 * i + .5) * (.9 + .25 * (i % 2)))
            o.scale = (s * (1 + w), s, s * (1 - w))
        for o, p, i in PF:
            e = (1.3 * t + p) % 1
            s0 = Vector((gx + .26, 4.93, 1.30))
            o.location = s0.lerp(c + Vector((.2 * math.sin(7 * p), 0, -.1)), e) if .05 < u < .34 else (0, 0, -9)
            o.scale = (.025 + .06 * e,) * 3
        dolly(u, (-.65, 1.05, 1.35), (.55, 1.0, 1.55), (.05, 5.6, 1.18), (.10, 6.5, 1.40), lerp(26, 24, u), (.04, -.05))
        return {}
    return anim


def s_deaf(S, T):
    """The explorer pulls two ear flaps down and ties them with a bow, marches off, map over the eyes; the guide shrugs, takes a cup of tea; Burghi rolls beside him, copies the shrug and the sip; the tracks go straight past a warning post."""
    P.air("ice50", 1.25)
    SK = mapsky(26., 197)
    hh = snow(seed=12)
    PK = peaks(6, 21., 9, .9)
    g = fur("clerk2", 1.04, col=(.40, .27, .12))
    f = fur("clerk1", 1.02)
    fm = K.pbr("a_fur240", (.24, .15, .070), 1., bump=2.2, bscale=26, col2=(.34, .21, .10), cscale=9)
    FP = []
    for q in (-1, 1):
        E = K.empty("flp", (q * .27, .0, .30), f.H)
        ball(fm, E, (0, 0, -.16), (.05, .12, .19))
        FP.append((E, q))
    BW = K.empty("bow", (0, -.20, -.10), f.H)
    for q in (-1, 1):
        K.prim("cone", "bow", S0.TOM(), BW, loc=(q * .07, 0, 0), rot=(0, -q * PI / 2, 0), radius1=.07, radius2=.012, depth=.13, vertices=20)
    M_ = Chart(.80, .56, 1, 8)
    CU = []
    for i in range(2):
        E = K.empty("cup", (0, 0, 0))
        V.lathe("cup", [(0, 0), (.055, 0), (.07, .11), (.062, .11), (.05, .015), (0, .012)], BRAS(), E, n=30)
        cyl(K.pbr("a_tea", (.34, .12, .025), .15, coat=1.), E, (0, 0, .09), .060, .008)
        CU.append(E)
    b = owner()
    FT = [ball(K.pbr("a_ftp", (.50, .45, .30), .9), None, (0, 0, -9), (.07, .045, .012)) for _ in range(20)]
    ST = [(ball(IVOR(), None, (0, 0, -9), .03), i / 10, i) for i in range(10)]
    keylight(1.2, (0, 2.6, 1.6))

    def anim(t, lt, u):
        SK(t)
        PK(t, .95, .10, .05)
        tie = ease(seg(u, .02, .16))
        go = seg(u, .22, 1.0)
        fx, fy = lerp(.55, 3.4, go), lerp(5.4, 10.5, go)
        w = math.sin(9 * t) * (go > 0)
        f.R.location = (fx, fy, float(hh(fx, fy)) - .02 + .04 * abs(w))
        f.R.rotation_euler = (0, .03 * w, lerp(0, 2.6, ease(seg(u, .16, .26))))
        for E, q in FP:
            E.rotation_euler = (0, q * 1.7 * (1 - tie), 0)
        BW.scale = (max(.001, ease(seg(u, .12, .18))),) * 3
        up = seg(u, .20, .28)
        f.pose(t, (0, .1), .4, -.6, 0, .05, .04 * w, .05, blink=.05, a=(lerp(.20, .28, up), lerp(-.25, -.42, up), lerp(1.12, 1.30, up)), b=(lerp(-.20, -.28, up), lerp(-.25, -.42, up), lerp(1.12, 1.30, up)))
        q = f.R.matrix_basis @ Vector((0, -.50, 1.40))
        M_.put(tuple(q) if up > .2 else (0, 0, -9), (-.1, 0, f.R.rotation_euler[2]), 1.)
        for i, o in enumerate(FT):
            k = i / 20
            x, y = lerp(.55, 3.4, k) + .09 * (-1) ** i, lerp(5.4, 10.5, k)
            o.location = (x, y, float(hh(x, y)) + .006) if go > k + .02 else (0, 0, -9)
        sh = math.sin(PI * seg(u, .40, .56))
        si = math.sin(PI * seg(u, .62, .90)) ** .6 if u > .62 else 0
        gx = -1.75
        g.R.location, g.R.rotation_euler = (gx, 5.3, float(hh(gx, 5.3)) - .02), (0, 0, .30)
        ca = Vector((.22, -.42, lerp(.98, 1.18, si)))
        g.pose(t, (.6 * (1 - si), .1), .8, .3 + .6 * sh, 0, -.10 * si, .12 * sh, 0, 0, blink=lt - 1. if si < .4 else .05, a=tuple(ca), b=hnd(-1, .4 + .9 * sh, -.2), bob=.05 * sh)
        CU[0].location = g.R.matrix_basis @ (ca + Vector((-.02, -.05, .0)))
        CU[0].rotation_euler = (-.5 * si, 0, 0)
        s2, i2 = math.sin(PI * seg(u, .46, .62)), (math.sin(PI * seg(u, .66, .94)) ** .6 if u > .66 else 0)
        bx = -.55
        bu(T, t, lt, b, bx, 5.05, lerp(.1, .25, sh), z=float(hh(bx, 5.05)) + .03 + .04 * s2, look=(.5 * (1 - i2), .1), wide=1.0, brow=.5 + .7 * s2, tilt=.14 * s2, nod=-.22 * i2, arms=(lerp(1.5, 2.2, i2), 1.2 + 1.0 * s2), blink=lt - 1.7 if i2 < .5 else .05)
        CU[1].location = (bx + .40, 4.80, .92 + .26 * i2)
        CU[1].rotation_euler = (0, -.4 * i2, 0)
        for o, p, i in ST:
            e = (.6 * t + p) % 1
            c = CU[i % 2].location
            o.location = c + Vector((.03 * math.sin(6 * e + i), 0, .14 + .35 * e))
            o.scale = (.012 + .028 * e * (1 - e) * 3,) * 3
        dolly(u, (.55, .75, 1.35), (-.65, .55, 1.35), (.0, 5.8, 1.10), (.05, 6.4, 1.12), lerp(24, 23, u), (-.05, .04))
        return {}
    return anim


def s_five(S, T):
    """Five days in one shot: the sun jumps over the sky five times, each time a small tomato flag more is planted in the snow; two sledges, two figures; every day the mountains take exactly one step back; under the ice big fish keep them company."""
    P.air("ice50", 1.2)
    A_ = [bpy.data.objects]
    SK = mapsky(26., 199, sun=False)
    hh = snow(seed=15, y=(4.6, 25), amp=.06)
    PK = peaks(4, 22.)
    hb(K.pbr("a_ics", (.30, .52, .40), .12, coat=1., bump=.2, bscale=6, alpha=.55), None, (0, 3.9, -.75), (12, .72, .72), bevel=.02)
    hb(glow("a_dpp", (.02, .10, .075), .6), None, (0, 5.0, -2.4), (14, .1, 1.7), bevel=0)
    SN = K.empty("sun", (0, 22.6, 0))
    ball(glow("a_sn3", (1, .70, .26), 1.3), SN, (0, 0, 0), (.75, .1, .75))
    ring(S0.TOM(), SN, (0, -.12, 0), .92, .035, (PI / 2, 0, 0))
    FG = []
    for i in range(5):
        E = K.empty("flg", (-2.9 + 1.45 * i, 5.2, .0))
        cyl(O.WOOD(1), E, (0, 0, .42), .018, .84)
        hb(S0.TOM(), E, (.15, 0, .74), (.14, .008, .085), bevel=.004)
        FG.append((E, i))
    f, g = fur("clerk1", .86), fur("clerk2", .84, col=(.40, .27, .12))
    S1, S2 = Sled(), Sled()
    FI = [(Y0.Fish((S0.TOM(), MUST(), OLIV())[i % 3], IVOR(), False), i) for i in range(4)]
    keylight(1.1, (0, 2.6, 1.6))
    assert A_

    def anim(t, lt, u):
        SK(t)
        k = 5 * seg(u, .02, .96)
        d = min(4, int(k))
        e = k - d
        SN.location = (-9 + 18 * e, 22.6, -1.2 + 6.2 * math.sin(PI * e))
        PK(t, .9 - .06 * d, .06 + .03 * d, .05 - .16 * (d + ease(seg(e, .8, 1))))
        for E, i in FG:
            q = ease(seg(k, i + .66, i + .84))
            E.scale = (max(.001, q),) * 3
            E.rotation_euler = (0, .12 * math.sin(5 * t + i), 0)
        x = lerp(-3.6, 2.7, seg(u, .02, .96))
        w = math.sin(10 * t)
        for o, dx, ph in ((f, .9, 0), (g, -.75, 1.5)):
            v = math.sin(10 * t + ph)
            o.R.location = (x + dx, 5.8, float(hh(x + dx, 5.8)) - .02 + .05 * abs(v))
            o.R.rotation_euler = (0, .10, 1.15)
            o.pose(t, (0, .1 if ph == 0 else .3), .9 - .1 * d, (.8 - .3 * d) if ph == 0 else .3, 0, .06 * d, .05 * v, .10, .4 * abs(v), blink=lt - ph, a=(.18, -.38 - .08 * v, .98), b=(-.18, -.38 + .08 * v, .98))
        for S_, dx in ((S1, -1.65), (S2, .05)):
            S_.E.location = (x + dx, 6.15, float(hh(x + dx, 6.1)) + .02 * abs(w))
        for h, i in FI:
            h.put(t + i, (x - 1.2 + 1.0 * i + .2 * math.sin(t + i), 3.05, -.70 - .30 * (i % 2) + .06 * math.sin(2 * t + i)), (0, 0, PI), .42, .3 + .3 * math.sin(3 * t + i), (0, .8))
        cam((lerp(-1.5, 1.2, u), -.9, .85), (lerp(-1.1, .85, u), 6.2, .78), 23, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_fifth(S, T):
    """Burghi can hardly bear it: he sits on the sledge between both, five fingers in the air, one after another folds down; on the last he pulls away a curtain of frost from a round window in the ice wall and presses his nose on it; we see him from the other side."""
    P.air("ice50", 1.15)
    SK = mapsky(26., 211)
    hh = snow(seed=18)
    n = 72
    a = np.linspace(0, 2 * PI, n, endpoint=False)
    ic = K.pbr("a_ics2", (.42, .60, .46), .25, coat=.8, bump=.6, bscale=5)
    W_ = K.empty("wal", (0, 4.5, 1.25))
    r0 = .74 + .03 * np.sin(5 * a)
    for y, sg in ((0, 1),):
        K.mesh("wal", np.concatenate([np.stack([r0 * np.cos(a), 0 * a, r0 * np.sin(a)], -1), np.stack([np.clip(12 * np.cos(a), -5, 5), 0 * a, np.clip(12 * np.sin(a), -1.6, 3)], -1)]), [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], ic, W_, smooth=False)
        K.mesh("wal", np.concatenate([np.stack([r0 * np.cos(a), 0 * a, r0 * np.sin(a)], -1), np.stack([r0 * np.cos(a), 0 * a + .30, r0 * np.sin(a)], -1)]), [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], K.pbr("a_ics3", (.66, .74, .52), .2, coat=1.), W_)
    for i in range(16):
        r = random.Random(i)
        K.prim("cone", "ici", K.pbr("a_ics3", (.66, .74, .52), .2, coat=1.), W_, loc=(-1.9 + .25 * i, -.06, 1.02 + .1 * r.random()), rot=(PI, 0, 0), radius1=.06, radius2=.004, depth=r.uniform(.2, .55), vertices=12)
    FR = K.mesh("frs", np.zeros((40 * 6, 3)), OK.grid(40, 6), K.pbr("a_frs", (.86, .82, .62), .7, bump=1., bscale=18), None)
    b = owner()
    FN = []
    for i in range(5):
        E = K.empty("fng", (-.42 + .21 * i, 4.32, 2.35))
        cyl(S0.TOM(), E, (0, 0, .11), .055, .20, n=30)
        ball(S0.TOM(), E, (0, 0, .21), .055)
        FN.append((E, i))
    ND = hb(IVOR(), None, (0, 4.32, 2.32), (.58, .06, .045), bevel=.02)
    keylight(1.2, (0, 2.2, 1.6))
    assert ND

    def anim(t, lt, u):
        SK(t)
        for E, i in FN:
            E.rotation_euler = (1.75 * ease(seg(u, .02 + .055 * i, .055 + .055 * i)), 0, 0)
        op = ease(seg(u, .30, .42))
        g, h = np.meshgrid(np.linspace(-1, 1, 40), np.linspace(-1, 1, 6))
        x = -.84 + (g + 1) * .84 * (1 - .92 * op)
        A.put(FR, np.stack([x, 4.42 - .05 * np.abs(np.sin(9 * g)) * op - .02 * np.sin(3 * h + 2 * g), 1.25 + .84 * h], -1).reshape(-1, 3))
        pr = ease(seg(u, .44, .58))
        bu(T, t, lt, b, .02, lerp(6.4, 5.02, pr), .08 * math.sin(3 * t), z=float(hh(0, 5)) - .02 + .04 * abs(math.sin(6 * t)), look=(.8 * math.sin(3 * t) * pr, .0), wide=1.5, brow=1.3, tilt=.10 * math.sin(2.2 * t), arms=(2.2, 2.2), blink=lt - 2.6)
        dolly(u, (.55, 1.0, 1.75), (-.25, 1.55, 1.30), (.0, 4.5, 1.72), (.0, 4.8, 1.32), lerp(26, 31, u), (.05, -.04))
        return {}
    return anim


def s_mirage(S, T):
    """The fifth day: the mountains tear like wet paper, float up, thin out, and are gone; nothing left but a flat bright plain to the edge of the world; the two tiny travellers beside the last flag; the explorer drops the map, the guide lays an arm round his shoulder."""
    P.air("ice50", 1.3)
    SK = mapsky(26., 223)
    hh = snow(seed=21, y=(.8, 25), amp=.05)
    PK = peaks(4, 21.5)
    f, g = fur("clerk1", 1.), fur("clerk2", .98, col=(.40, .27, .12))
    M_ = Chart(.62, .46, 1, 8)
    E = K.empty("flg", (1.75, 7.1, float(hh(1.75, 7.1))))
    cyl(O.WOOD(1), E, (0, 0, .55), .022, 1.1)
    FL = K.mesh("flg", np.zeros((64, 3)), OK.grid(16, 4), S0.TOM(), None)
    S1 = Sled()
    z = ziad((0, 0, 0))
    a, w = np.meshgrid(np.linspace(0, 1, 16), np.linspace(-1, 1, 4))
    keylight(1.2, (0, 2.6, 1.6))

    def anim(t, lt, u):
        SK(t)
        k = seg(u, .10, .70)
        PK(t, max(0, 1 - 1.15 * k), 1.3 * k, .05 + .8 * k * k)
        dr = seg(u, .40, .54)
        hg = ease(seg(u, .56, .72))
        fx, gx = .25, lerp(1.05, .82, hg)
        f.R.location, f.R.rotation_euler = (fx, 6.9, float(hh(fx, 6.9)) - .02), (0, 0, lerp(PI - .3, .15, ease(seg(u, .56, .70))))
        f.pose(t, (0, lerp(.4, -.6, hg)), 1.2 - .5 * hg, lerp(1.1, -.3, hg), 0, .20 * hg, .04 * math.sin(2 * t), 0, 0, blink=lt - 1.2, a=(.28, -.36, 1.08) if dr <= 0 else hnd(1, .3, -.15), b=(-.28, -.36, 1.08) if dr <= 0 else hnd(-1, .3, -.15))
        g.R.location, g.R.rotation_euler = (gx, 6.95, float(hh(gx, 6.95)) - .02), (0, 0, lerp(PI - .1, -.15, ease(seg(u, .56, .70))))
        g.pose(t, (-.4 * hg, .1), .9, .3, 0, 0, -.06 * hg, 0, 0, blink=lt - 2., a=hnd(1, .4, -.15), b=(lerp(-.30, -.52, hg), lerp(-.20, -.12, hg), lerp(.6, 1.02, hg)))
        q = f.R.matrix_basis @ Vector((0, -.48, 1.12)) if dr <= 0 else Vector((fx + .1 - 1.6 * dr, 6.4 - .8 * dr, lerp(1.1, .05, dr) + .3 * math.sin(PI * dr)))
        M_.put(tuple(q), (-.3 - 1.25 * dr, .8 * math.sin(6 * dr), (PI - .3) * (1 - dr)), 1.)
        A.put(FL, np.stack([1.75 + .55 * a, 7.1 + .05 * np.sin(6 * a - 5 * t), E.location.z + .92 + .04 * a * np.sin(7 * a - 6 * t) + .12 * w], -1).reshape(-1, 3))
        S1.E.location, S1.E.rotation_euler = (3.0, 7.4, float(hh(3.0, 7.4))), (0, 0, 2.8)
        z.location = (-1.65, 4.9, float(hh(-1.65, 4.9)))
        s = seg(u, .16, .30)
        zi(T, t, z, (lerp(.42, .55, s), -.30, lerp(1.15, 1.30, s), .1, .3), (lerp(-.36, -.55, s), -.28, lerp(1.08, 1.25, s), -.1, .3), 1, yaw=.45, pitch=-.03, lean=.02, brows=1.0, blink=lt - 1.5)
        dolly(ease(u), (-.55, .55, 1.35), (.35, -.75, 2.05), (-.05, 7.0, 1.35), (.10, 8.0, 1.15), lerp(26, 20, u), (.04, -.04))
        return {}
    return anim
