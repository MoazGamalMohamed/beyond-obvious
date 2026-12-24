"""FILM 49, scene 1: wanted!

Lines: 0 B shut your door! shut it quickly! they are everywhere! | 1 Z who are they? I see nobody! | 2 B there... on the tree! seven crows... and all of them look at me! | 3 Z and what have you done to them? | 4 B I took a walnut! one walnut! a week ago! | 5 Z from a crow?! Burghi... you are in great trouble! | 6 B it will forget! it is a bird... and its head is smaller than a lemon! | 7 Z it may know your face for many years! | 8 B years?! because of a walnut?!"""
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
    import roost as N0
    import milky as Y0
    from milky import Milk, Boat, insp, room, BRAS, IVOR, LUM, OLIV, STEEL
    from roost import Car, Crow, Flock, Half, Leaves, HTAN, RUBB, STONE9, SHELL, BARK, COPP, FEAT, BEAK, aim, chimney, disguise, fug, litter, mask, masked, noscrew, nut, ridge, roofs, screw, tree, wanted, ziad
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi


def hnd(q, a, y=-.16):
    """Where a person's hand is when the arm is lifted by a (0 hangs down, PI / 2 straight out, PI up); q = +1 screen right, -1 left."""
    return (q * (.26 + .32 * math.sin(a)), y, .80 - .38 * math.cos(a))
SOURCES = [(7, 7, "National Wildlife")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_door)), dict(t0=w(1) - .3, f=live(s_window)), dict(t0=w(2) - .3, f=live(s_seven)), dict(t0=w(3) - .3, f=live(s_lamp)),
            dict(t0=w(4) - .3, f=live(s_bench)), dict(t0=w(5) - .3, f=live(s_gauge)), dict(t0=w(6) - .3, f=live(s_lemon)), dict(t0=w(7) - .3, f=live(s_seasons)),
            dict(t0=w(8) - .3, f=live(s_ring))]


def s_door(S, T):
    """The door flies open, Burghi shoots in backwards, slams it, pushes home bolt after bolt, leans a chair, a cactus and himself against it; his head rattles; through the letter slot a straw beak looks in."""
    P.air("room49", 1.05)
    room(0)
    DW = K.empty("dor", (1.05, 6.9, 0))
    for q in (-1, 1):
        hb(O.WOOD(1), None, (1.55 + q * .62, 6.95, 1.15), (.09, .14, 1.15), bevel=.02)
    hb(O.WOOD(1), None, (1.55, 6.95, 2.36), (.74, .14, .09), bevel=.02)
    hb(glow("n_out", (1, .74, .34), 1.2), None, (1.55, 7.2, 1.15), (.55, .02, 1.14), bevel=0)
    hb(S0.TOM(), DW, (.50, 0, 1.14), (.50, .05, 1.12), bevel=.02)
    for z in (.62, 1.68):
        hb(LEATHER(), DW, (.50, -.055, z), (.36, .012, .36), bevel=.02)
    hb(INK(), DW, (.50, -.06, 1.16), (.16, .012, .035), bevel=.01)
    BT = []
    for i in range(5):
        cyl(BRAS(), DW, (.72, -.09, .35 + .36 * i), .022, .30, (0, PI / 2, 0))
        o = ball(BRAS(), DW, (.72, -.12, .35 + .36 * i), .040)
        BT.append(o)
    BK = K.prim("cone", "bek", BEAK(), DW, loc=(.50, -.02, 1.16), rot=(PI / 2, 0, 0), radius1=.050, radius2=.006, depth=.22, vertices=24)
    CH = K.empty("chr", (0, 0, 0))
    for x in (-.2, .2):
        for y in (-.2, .2):
            hb(O.WOOD(0), CH, (x, y, .25), (.025, .025, .25), bevel=.006)
    hb(O.WOOD(1), CH, (0, 0, .50), (.25, .25, .025), bevel=.01)
    hb(O.WOOD(1), CH, (0, .23, .85), (.24, .02, .30), bevel=.02)
    CC = K.empty("cac", (0, 0, 0))
    V.lathe("cac", [(0, 0), (.14, 0), (.19, .26), (0, .25)], K.pbr("n_ter", (.46, .17, .065), .8, bump=.3), CC, n=40)
    ball(OLIV(), CC, (0, 0, .52), (.12, .12, .32))
    for q in (-1, 1):
        K.tube("cac", [(q * .08, 0, .45), (q * .24, 0, .48), (q * .25, 0, .68)], .055, OLIV(), CC)
    b = fug()
    LV = Leaves(18, 4, ((.4, 3), (4.2, 6.8), (0, 2.4)))
    li = K.light("AREA", (1.55, 6.7, 1.3), 0, (1, .74, .36), 1.0, tgt=(.4, 3.5, .6))
    keylight(1.0, (0, 2.8, 1.4))

    def anim(t, lt, u):
        op = seg(u, .0, .03) * (1 - seg(u, .20, .24))
        DW.rotation_euler = (0, 0, -1.9 * op)
        li.data.energy = 190 * op
        LV.put(t, .9 if u < .5 else 0, 2.)
        run = ease(seg(u, .04, .17))
        bk = ease(seg(u, .30, .40))
        x = lerp(1.65, .55, run) + lerp(0, .95, ease(seg(u, .17, .24)))
        y = lerp(7.4, 5.2, run) + lerp(0, 1.10, ease(seg(u, .17, .24)))
        sh = .02 * math.sin(60 * t) * math.exp(-8 * max(0, u - .24)) * (u > .24)
        DW.location.x = 1.05 + sh
        for i, o in enumerate(BT):
            o.location.x = .72 + .10 * seg(u, .26 + .035 * i, .28 + .035 * i)
        rt = math.sin(34 * t) * (u > .24)
        bu(T, t, lt, b, x, y, lerp(PI * (u > .17) * (1 - bk), 0, bk), z=.0, look=(.7 * math.sin(4 * t), .1), wide=1.6, brow=1.4, tilt=.09 * rt, arms=(lerp(2.2 + .5 * math.sin(20 * t), 1.57, bk), lerp(2.2 - .5 * math.sin(20 * t), 1.57, bk)), blink=lt - 4)
        f = seg(u, .44, .50)
        CH.location, CH.rotation_euler = (lerp(-.4, 1.0, f), 6.35, .5 * math.sin(PI * f)), (0, .20 * f, .5)
        g = seg(u, .52, .58)
        CC.location = (lerp(3.4, 2.35, g), 6.3, .6 * math.sin(PI * g))
        BK.location.y = lerp(.12, -.13, ease(seg(u, .72, .78)))
        BK.rotation_euler = (PI / 2 + .25 * math.sin(14 * t) * (u > .78), 0, 0)
        dolly(ease(u), (-.95, .55, 1.65), (.55, 1.05, 1.35), (.70, 5.6, 1.10), (1.25, 6.2, 1.14), lerp(24, 27, u), (-.05, .05))
        return {}
    return anim


def curt(x, y, z0=.7, z1=2.9, w=.42, m=None):
    """One curtain of soft folds."""
    n, k = 40, 8
    a, f = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, k))
    return K.mesh("cur", np.stack([x + w * a, y + .05 * np.sin(14 * a) * (.4 + .6 * f), z1 + (z0 - z1) * f], -1).reshape(-1, 3), OK.grid(n, k), m or S0.TOM(), None)


def s_window(S, T):
    """Ziad draws the curtain a finger wide, then half, looks left, right: an innocent golden street; he turns to us: nobody!... and behind his back seven heads rise over the sill, one after another; he turns: gone."""
    P.air("room49", 1.0)
    y = 5.4
    wl = K.pbr("n_wl1", (.10, .13, .075), .85, bump=.3, bscale=6)
    hb(wl, None, (-3.3, y, 2.), (2.35, .08, 2.6), bevel=0)
    hb(wl, None, (4.2, y, 2.), (2.35, .08, 2.6), bevel=0)
    hb(wl, None, (.45, y, .30), (1.42, .08, .60), bevel=0)
    hb(wl, None, (.45, y, 3.75), (1.42, .08, .95), bevel=0)
    for z in (.92, 2.80):
        hb(IVOR(), None, (.45, y - .08, z), (1.50, .10, .05), bevel=.01)
    for x in (-.98, .45, 1.88):
        hb(IVOR(), None, (x, y - .05, 1.86), (.045, .06, .95), bevel=.01)
    hb(O.WOOD(0), None, (0, 2.7, -.06), (9, 2.8, .05), bevel=0)
    ground((.24, .15, .055), (.17, .13, .045), amp=.05, seed=3)
    T0.street(11.5, 9, 4, -6.4, 1.6, .3, .03, 0)
    tree((2.6, 9.0, 0), 1.3, 3)
    hb(glow("n_sky", (1, .72, .32), .9), None, (0, 17, 3), (14, .05, 6), bevel=0)
    cu = [curt(-1.05, y - .25), curt(1.95, y - .25)]
    cyl(BRAS(), None, (.45, y - .25, 2.98), .03, 4.2, (0, PI / 2, 0))
    C_ = [Crow(i, hat=(None, None, "specs", None, "bow", None, "tie")[i]) for i in range(7)]
    z = ziad((-.95, 4.2, 0))
    K.light("AREA", (.5, 6.4, 3.0), 160, (1, .76, .40), 2.4, tgt=(-.4, 3.8, .8))
    keylight(.9, (0, 2.8, 1.4))

    def anim(t, lt, u):
        o = .35 * ease(seg(u, .0, .14)) + .65 * ease(seg(u, .20, .34))
        cu[0].location.x, cu[1].location.x = .95 * (1 - o), -.95 * (1 - o)
        aw = ease(seg(u, .50, .60)) * (1 - ease(seg(u, .84, .90)))
        for i, c in enumerate(C_):
            r = ease(seg(u, .58 + .028 * i, .64 + .028 * i)) * (1 - seg(u, .84, .87))
            c.put(t, (-.72 + .39 * i, 5.75 + .12 * (i % 2), lerp(.10, .52, r)), 0, .95, (-.4, -.1), -1., 0, 0, .05, 0, -.35, .8)
        ps = seg(u, .0, .1) * (1 - seg(u, .36, .46))
        zi(T, t, z, (lerp(.32, .50, ps), lerp(-.24, -.02, ps), lerp(1.0, 1.42, ps), .1, .2), (lerp(-.28, -.46, aw), lerp(-.18, -.30, aw), lerp(1., 1.18, aw), -.2, .5), 1, yaw=lerp(1.35 + .25 * math.sin(3 * t), -.15, aw), pitch=-.03, brows=.3 + .6 * aw, blink=lt - 2.2)
        z.rotation_euler = (0, 0, lerp(1.1, .1, aw))
        dolly(u, (-.65, -.35, 1.60), (.35, .15, 1.50), (-.1, 4.8, 1.40), (.10, 5, 1.45), 29, (.04, -.05))
        return {}
    return anim


def s_seven(S, T):
    """The tree from below: a copper crown in the evening light, on the boughs seven crows like seven commas; the camera goes up to them; one after another turns its head to us; the seventh wears a police cap and writes in a note book."""
    P.air("gold49", 1.05)
    ground((.24, .15, .055), (.17, .13, .045), amp=.05, seed=5)
    litter(70, 2)
    _, Q = tree((0, 5.4, 0), 1.45, 11, .9)
    tree((-4.2, 9, 0), 1.5, 12, 1.1, 1)
    tree((4.6, 10, 0), 1.7, 13, 1.1, 2)
    Q = [tuple(lerp(Q[2 * j][k_], Q[2 * j + 1][k_], (f_ - .55) / .30) for k_ in range(3)) for j, f_ in ((0, .92), (0, .60), (1, .34), (1, .64), (1, .94), (2, .88), (2, .52))]
    F_ = Flock(7, 0, (None, None, None, "cap", None, None, None))
    LV = Leaves(46, 7)
    NB = hb(IVOR(), None, (0, 0, -9), (.09, .008, .12), bevel=.004)
    PC = cyl(MUST(), None, (0, 0, -9), .010, .20)
    keylight(1.05, (0, 3.4, 2.4))

    def anim(t, lt, u):
        LV.put(t, 1., .6)
        pl = [(q[0], q[1] - .05, q[2], .25 * (-1) ** i) for i, q in enumerate(Q[:7])]
        for i, (c, p) in enumerate(zip(F_.C, pl)):
            k = ease(seg(u, .10 + .08 * i, .15 + .08 * i))
            yw, lk = aim(p[:3], p[3], (.0, .3, 1.6))
            c.put(t, p[:3], p[3], .92, (lk[0] * k, lk[1] * k), lerp(.2, -1., k), .9 * (.0 < u - .15 - .08 * i < .05), 0, .15 * k, .18 * (-1) ** i * k, lerp(1.2 * (-1) ** i, yw, k), .8)
        x, y, z_, r = pl[3]
        w = .015 * math.sin(18 * t)
        NB.location, NB.rotation_euler = (x + .24, y - .30, z_ + .20), (-.5, .15, .2)
        PC.location, PC.rotation_euler = (x + .20 + w, y - .42, z_ + .27 + .5 * w), (.6, -.5, 0)
        dolly(ease(u), (-.75, .25, .55), (.45, .75, 1.95), (.0, 5.0, 2.0), (.0, 5.2, 2.75), lerp(27, 31, u), (-.09, .06))
        return {}
    return anim


def s_lamp(S, T):
    """An interrogation: Burghi on a stool under a swinging lamp, very small; Ziad walks round him, claps the lamp down; on the wall behind Burghi his own shadow shakes its head and points at him."""
    P.air("dusk49", .55)
    hb(K.pbr("n_wl2", (.20, .12, .050), .85, bump=.3, bscale=6), None, (0, 6.4, 2.), (7, .08, 2.6), bevel=0)
    hb(O.WOOD(0), None, (0, 3.5, -.06), (9, 3.4, .05), bevel=0)
    cyl(O.WOOD(1), None, (.35, 4.6, .40), .24, .05)
    for a in (.5, 2.6, 4.7):
        K.tube("sto", [(.35 + .12 * math.cos(a), 4.6 + .12 * math.sin(a), .38), (.35 + .24 * math.cos(a), 4.6 + .24 * math.sin(a), 0)], .022, O.WOOD(1), None)
    LP = K.empty("lmp", (.35, 4.5, 4.2))
    cyl(INK(), LP, (0, 0, -.65), .012, 1.3)
    V.lathe("lmp", [(.05, -1.25), (.10, -1.32), (.42, -1.62), (.40, -1.62), (.09, -1.36), (0, -1.33)], PETR(), LP, n=60)
    ball(glow("n_blb", (1, .82, .46), 2.4), LP, (0, 0, -1.52), .085)
    sp = K.light("SPOT", (0, 0, -1.6), 420, (1, .82, .50), .08, tgt=(0, 0, -4), parent=LP, angle=78)
    b = fug()
    sm = K.pbr("n_sh9", (.045, .028, .012), .95)
    SB = K.empty("shb", (1.75, 6.28, 0))
    ball(sm, SB, (0, 0, 1.28), (.42, .012, .32))
    ball(sm, SB, (0, 0, .66), (.34, .012, .36))
    hb(sm, SB, (0, 0, 1.0), (.07, .010, .10), bevel=0)
    AR = K.empty("sha", (-.28, 0, .80), SB)
    hb(sm, AR, (-.24, 0, 0), (.26, .010, .035), bevel=0)
    ball(sm, AR, (-.52, 0, 0), (.06, .010, .06))
    HD = SB.children[0]
    z = ziad()
    keylight(.75, (0, 2.8, 1.4))
    assert sp

    def anim(t, lt, u):
        LP.rotation_euler = (0, .20 * math.sin(2.4 * t), 0)
        g = lerp(-1.25, -.95, ease(u))
        z.location = (.35 + 1.45 * math.sin(g) - .15, 4.7 - 1.05 * math.cos(g) * .55, 0)
        z.rotation_euler = (0, 0, .55 - .75 * u)
        s = ease(seg(u, .40, .52))
        zi(T, t, z, (lerp(.24, .52, s), lerp(-.24, -.36, s), lerp(1.02, 1.28, s), .1, .1), (-.16, .16, .96, -.1, .1), 1, yaw=.45, pitch=.10, brows=-.1 + .5 * u, blink=lt - 1.2)
        bu(T, t, lt, b, .35, 4.6, -.15, z=.42, look=(-.8, .2 * math.sin(3 * t)), wide=1.2, brow=1.3, tilt=.05 * math.sin(30 * t), nod=.10, arms=(.9, .9), blink=lt - 2.4)
        HD.location.x = .04 * math.sin(9 * t) * (u > .35)
        AR.rotation_euler = (0, -.12 * math.sin(8 * t), 0)
        dolly(u, (-.65, -.35, 1.95), (.45, -.15, 1.45), (.35, 4.8, 1.12), (.55, 4.9, 1.10), 31, (.05, -.05))
        return {}
    return anim


def s_bench(S, T):
    """A week ago, in the park: a crow lays its walnut on the bench, polishes it, turns to fetch a napkin; an orange claw rises behind the back rest, feels, taps, takes; the crow looks at the empty place, at the claw, at his face: click, a picture."""
    P.air("park49", 1.1)
    ground((.20, .19, .060), (.24, .15, .050), amp=.05, seed=6)
    litter(80, 5)
    tree((-3.6, 8, 0), 1.5, 21, 1.1, 0)
    tree((3.4, 8.8, 0), 1.6, 22, 1.1, 1)
    for x in (-1.15, 1.15):
        for y in (4.0, 4.55):
            hb(INK(), None, (x, y, .22), (.03, .03, .24), bevel=.008)
        K.tube("bnh", [(x, 4.55, .40), (x, 4.62, .80), (x, 4.72, 1.02)], .028, INK(), None)
    for i in range(4):
        hb(O.WOOD(1), None, (0, 4.02 + .16 * i, .48), (1.35, .065, .022), bevel=.012)
    for i in range(3):
        hb(O.WOOD(1), None, (0, 4.62 + .045 * i, .66 + .15 * i), (1.35, .018, .058), (-.28, 0, 0), bevel=.010)
    C_ = Crow(0)
    NK = hb(IVOR(), None, (0, 0, -9), (.10, .10, .004), bevel=0)
    N_ = nut(None, (0, 0, 0), 1.25)
    b = fug(False)
    FL = K.light("POINT", (.1, 3.2, 1.6), 0, (1, .92, .70), .2)
    LV = Leaves(26, 9)
    keylight(1.0, (0, 2.8, 1.2))

    def anim(t, lt, u):
        LV.put(t)
        tk = ease(seg(u, .40, .52))
        go = ease(seg(u, .20, .28)) * (1 - ease(seg(u, .60, .66)))
        up = seg(u, .28, .38)
        bz = lerp(-1.6, lerp(-.42, .02, ease(seg(u, .56, .64))), ease(up))
        bu(T, t, lt, b, .55, 5.25, 0, z=bz, look=(-.6 * (u < .56) + -.5, -.6 * (u < .56)), wide=lerp(.9, 1.6, seg(u, .70, .74)), brow=lerp(-.6, 1.4, seg(u, .70, .74)), tilt=.06 * math.sin(5 * t), nod=.10, arms=(1.8, 1.9), blink=lt - 3)
        pt = Vector((.05, 4.22, .60)) + Vector((0, 0, .03 * abs(math.sin(16 * t)) * (u < .16)))
        cl = Vector((.30, 4.92, bz + 1.02))
        N_.location = pt.lerp(cl, tk) + Vector((0, 0, .25 * math.sin(PI * tk)))
        N_.rotation_euler = (0, 0, 3 * t * (u < .16) + 3 * tk)
        jw = 0 if u < .74 else .9
        C_.put(t, (lerp(-.38, -.85, go), 4.18, .50), lerp(.75, -.95, go), 1.15, (.3, .0), lerp(.6, -1., seg(u, .66, .74)), jw * abs(math.sin(9 * t)), .5 * (0 < go < 1), lerp(.25 * abs(math.sin(16 * t)), 0, min(1, u / .16)), 0, lerp(0, .9, seg(u, .66, .74)), .8 + .6 * seg(u, .66, .72))
        NK.location, NK.rotation_euler = (-1.0, 4.05, .52), (0, 0, .4)
        FL.data.energy = 170 * math.exp(-((u - .80) / .010) ** 2)
        dolly(ease(u), (-.85, .65, 1.15), (.45, -.15, 1.35), (-.12, 4.3, .78), (.02, 4.6, .92), lerp(30, 26, u), (-.04, .05))
        return {}
    return anim


def s_gauge(S, T):
    """A measuring tower for trouble, like at a fair: Ziad strikes it with a hammer of wood; the red ball climbs past a snail, a cloud, a crow... bell! the bell falls down on Burghi, who stands under it."""
    P.air("park49", 1.05)
    ground((.24, .15, .055), (.17, .13, .045), amp=.05, seed=8)
    litter(60, 8)
    for i in range(5):
        tree((-6 + 3 * i, 11 + (i % 2), 0), 1.5, 31 + i, 1.15, i)
    TW = K.empty("twr", (1.0, 5.2, 0))
    hb(PETR(), TW, (0, 0, 2.0), (.36, .08, 2.0), bevel=.03)
    hb(IVOR(), TW, (0, -.085, 2.0), (.12, .010, 1.85), bevel=.01)
    for i in range(11):
        hb(MUST() if i < 7 else S0.TOM(), TW, (.22, -.09, .40 + .32 * i), (.06, .008, .025), bevel=0)
    BL = ball(S0.TOM(), TW, (0, -.14, .2), .10)
    BE = K.empty("bel", (1.0, 5.1, 4.05))
    V.lathe("bel", [(0, .34), (.10, .33), (.17, .20), (.30, .02), (.32, 0), (.29, 0), (.15, .18), (0, .30)], BRAS(), BE, n=60)
    hb(LEATHER(), None, (.35, 4.5, .07), (.24, .16, .07), bevel=.03)
    HM = K.empty("hmr", (0, 0, 0))
    cyl(O.WOOD(1), HM, (0, 0, .42), .025, .90)
    cyl(O.WOOD(0), HM, (0, 0, .92), .13, .36, (0, PI / 2, 0))
    for q in (-1, 1):
        ring(BRAS(), HM, (q * .13, 0, .92), .132, .012, (0, PI / 2, 0))
    C_ = Crow(1)
    z = ziad((-.75, 4.45, 0))
    b = fug()
    keylight(1.05, (0, 2.8, 1.6))

    def anim(t, lt, u):
        sw = seg(u, .20, .27)
        th = lerp(-.7 - .5 * math.sin(PI * seg(u, 0, .20)), 1.55, sw ** 2) * (1 - .35 * ease(seg(u, .34, .45)))
        hd = Vector((-.33, 4.10, 1.02 - .20 * sw))
        HM.location, HM.rotation_euler = hd, (0, th, 0)
        zi(T, t, z, (hd.x + .75, hd.y - 4.45, hd.z, .1, .1), (hd.x + .75 - .10, hd.y - 4.45 - .05, hd.z - .12, -.1, .1), 1, yaw=.60, pitch=lerp(.05, -.30, seg(u, .28, .40)), lean=.10 * sw, brows=.6 + .5 * seg(u, .6, .7), blink=lt - 2.6)
        c = ease(seg(u, .27, .56))
        BL.location.z = lerp(.2, 3.80, c) - 2.6 * seg(u, .60, .84) ** 2
        rg = seg(u, .56, .57)
        fall = seg(u, .66, .75)
        BE.location = (lerp(1.0, 1.42, fall), lerp(5.1, 4.40, fall), lerp(4.05, 1.10, fall ** 2) + .03 * math.sin(50 * t) * rg * (fall == 0))
        BE.scale = (lerp(1, 1.62, fall),) * 3
        BE.rotation_euler = (0, .25 * math.sin(26 * t) * rg * (1 - .8 * fall), 0)
        C_.put(t, (1.32, 5.15, 4.0), -.5, .9, (-.5, -.8), -1., 1. * rg * abs(math.sin(8 * t)), 0, .35, .15, -.3)
        bu(T, t, lt, b, 1.42, 4.40, -.3, z=-.05 * seg(u, .745, .76), look=(-.5, lerp(.2, .9, c)), wide=1.2 + .4 * c, brow=1.3, tilt=.05 * math.sin(26 * t) * (u > .75), arms=(1.9, 1.9), blink=lt - 1.7)
        dolly(u, (-.35, -1.05, 1.15), (.35, -1.35, 1.55), (.30, 4.7, 1.55), (.42, 4.8, 1.95), 22, (.05, -.05))
        return {}
    return anim


def s_lemon(S, T):
    """A kitchen experiment: Burghi sets a lemon on one side of the scales, draws eyes on it: see?... behind it the crow's head comes up, exactly as large, and looks along him; he lifts the lemon to compare; the crow snaps it in two."""
    P.air("room49", 1.1)
    room(4)
    hb(O.WOOD(1), None, (0, 4.3, .86), (1.9, .60, .04), bevel=.015)
    for x in (-1.75, 1.75):
        hb(O.WOOD(0), None, (x, 4.3, .42), (.06, .5, .42), bevel=.01)
    LM = K.pbr("n_lmn", (.80, .54, .055), .45, bump=.5, bscale=30, coat=.3)
    LE = K.empty("lem", (0, 0, 0))
    hf = []
    for q in (-1, 1):
        e = K.empty("leh", (0, 0, 0), LE)
        V.lathe("leh", [(0, 0), (.105, 0), (.098, .06), (.060, .115), (.026, .135), (.022, .150), (0, .152)], LM, e, n=50)
        cyl(K.pbr("n_lmi", (.90, .74, .34), .4, coat=.4), e, (0, 0, .001), .098, .006)
        e.rotation_euler = (0, q * PI / 2, 0)
        hf.append((q, e))
    ey = Eyes(LE, (0, -.095, .03), .42)
    for i in range(5):
        o = ball(LM, None, (-1.35 + .19 * i, 4.55 + .1 * (i % 2), .99), (.13, .095, .095), (0, 0, .7 * i))
        assert o
    V.lathe("bwl", [(0, 0), (.16, 0), (.30, .16), (.28, .16), (.14, .02), (0, .02)], PETR(), None, n=50).location = (1.35, 4.5, .90)
    for i in range(6):
        nut(None, (1.35 + .13 * math.cos(1.05 * i), 4.5 + .12 * math.sin(1.05 * i), 1.02), 1.2)
    C_ = Crow(0)
    b = fug()
    keylight(1.1, (0, 2.8, 1.4))

    def anim(t, lt, u):
        r = ease(seg(u, .34, .48))
        lf = ease(seg(u, .56, .66))
        sn = seg(u, .78, .80)
        LE.location = (lerp(.30, .42, lf), lerp(4.05, 3.95, lf), 1.00 + .38 * lf)
        LE.rotation_euler = (0, .12 * math.sin(5 * t) * lf, .0)
        LE.scale = (1.35,) * 3
        for q, e in hf:
            e.location = (q * .16 * sn, 0, -.10 * sn)
            e.rotation_euler = (0, q * PI / 2 + q * .5 * sn, 0)
        ey.E.scale = (.42 * (1 - sn) + .001,) * 3
        ey.put((-.3, .3), 1., blink=lt - 2, brow=.5)
        C_.put(t, (.62, 4.42, lerp(.22, .88, r)), -.55, 1.10, (-.4, .1), -1., .9 * (.72 < u < .79), 0, .1 + .25 * math.exp(-((u - .79) / .02) ** 2), .16 * math.sin(1.5 * t), -.25, .85)
        bk = seg(u, .80, .86)
        bu(T, t, lt, b, -.45 - .18 * bk, 4.72, .20, z=.10, look=(.75, lerp(-.3, .1, r)), wide=1.1 + .6 * bk, brow=lerp(-.5, 1.4, bk), tilt=.06 * math.sin(4 * t), nod=.06, arms=(2.0, lerp(1.9 + .2 * math.sin(6 * t), 2.1, lf)), blink=lt - 1.6)
        dolly(u, (-.65, .15, 1.65), (.45, .35, 1.45), (.05, 4.4, 1.22), (.18, 4.4, 1.22), lerp(25, 28, u), (-.05, .05))
        return {}
    return anim


def s_seasons(S, T):
    """A crow on a window sill, unmoved, eyes on us; Ziad beside it turns a crank: outside the glass the years go by: copper leaves, snow, blossoms, sun, leaves...; the crow's brow stays as it is; only the snow on its head goes and comes."""
    P.air("room49", 1.0)
    wl = K.pbr("n_wl1", (.10, .13, .075), .85, bump=.3, bscale=6)
    y = 5.2
    hb(wl, None, (-2.45, y, 2.), (2.35, .08, 2.6), bevel=0)
    hb(wl, None, (4.55, y, 2.), (2.35, .08, 2.6), bevel=0)
    hb(wl, None, (1.05, y, .30), (1.2, .08, .60), bevel=0)
    hb(wl, None, (1.05, y, 3.75), (1.2, .08, .95), bevel=0)
    hb(O.WOOD(0), None, (0, 2.6, -.06), (9, 2.7, .05), bevel=0)
    for z_ in (.92, 2.80):
        hb(IVOR(), None, (1.05, y - .10, z_), (1.25, .16, .05), bevel=.01)
    for x in (-.12, 2.22):
        hb(IVOR(), None, (x, y - .05, 1.86), (.045, .06, .95), bevel=.01)
    SK = K.pbr("n_sky2", (.3, .3, .2), 1., emit=(.6, .6, .3), es=.8)
    hb(SK, None, (1, 15, 3), (14, .05, 6), bevel=0)
    bs = SK.node_tree.nodes["Principled BSDF"]
    GRD = K.pbr("n_grd", (.2, .2, .1), .95)
    hb(GRD, None, (1, 10, -.05), (12, 4.7, .05), bevel=0)
    gb = GRD.node_tree.nodes["Principled BSDF"]
    K.tube("tre", [(1.5, 8, -.1), (1.55, 8, .9), (1.45, 8, 1.7), (1.5, 8, 2.4)], .13, BARK(), None, [1.4, 1, .85, .5])
    for q in (-1, 1):
        K.tube("tre", [(1.5, 8, 1.4), (1.5 + q * .5, 8, 1.75), (1.5 + q * .95, 8, 2.05)], .06, BARK(), None, [1.4, 1, .5])
    CRN = K.pbr("n_crn", (.4, .2, .05), .8, bump=.7, bscale=9)
    cb = CRN.node_tree.nodes["Principled BSDF"]
    r = random.Random(5)
    CB = [ball(CRN, None, (1.5 + r.uniform(-1.1, 1.1), 8 + r.uniform(-.4, .5), 2.2 + r.uniform(-.2, 1.0)), 1.) for _ in range(22)]
    CS = [r.uniform(.26, .42) for _ in CB]
    PRT = [(ball(K.pbr("n_prt", (.8, .7, .5), .8), None, (0, 0, -9), .03), r.random(), r.random(), r.random()) for _ in range(60)]
    pb = bpy.data.materials["n_prt"].node_tree.nodes["Principled BSDF"]
    C_ = Crow(0)
    SN = [ball(IVOR(), C_.H, (.0, .02, .115), (.095, .085, .045)), ball(IVOR(), C_.B, (0, .06, .15), (.10, .13, .035))]
    z = ziad((-.75, 4.1, 0))
    CK = K.empty("crk", (.02, 4.75, 1.15))
    cyl(BRAS(), CK, (0, 0, 0), .05, .30, (PI / 2, 0, 0))
    hb(BRAS(), CK, (.0, -.16, .11), (.022, .012, .13), bevel=.004)
    cyl(O.WOOD(1), CK, (0, -.24, .22), .030, .14, (PI / 2, 0, 0))
    keylight(1.0, (0, 2.8, 1.4))
    SEA = (((.85, .50, .16), (.24, .15, .055), (.46, .17, .035), 1.0, (.50, .22, .05)), ((.50, .56, .42), (.66, .62, .46), (.60, .56, .42), .12, (.80, .76, .58)),
           ((.72, .74, .42), (.18, .24, .07), (.78, .62, .36), .8, (.80, .62, .34)), ((.95, .78, .30), (.26, .26, .07), (.17, .25, .06), 1.1, (.90, .70, .26)))

    def mix(a, b_, k):
        return tuple(lerp(p, q, k) for p, q in zip(a, b_))

    def anim(t, lt, u):
        f = 8.2 * ease(u) if u < 1 else 8.2
        i, k = int(f), ease(seg(f - int(f), .55, 1.))
        A_, B_ = SEA[i % 4], SEA[(i + 1) % 4]
        bs.inputs["Emission Color"].default_value = (*mix(A_[0], B_[0], k), 1)
        gb.inputs["Base Color"].default_value = (*mix(A_[1], B_[1], k), 1)
        cb.inputs["Base Color"].default_value = (*mix(A_[2], B_[2], k), 1)
        pb.inputs["Base Color"].default_value = (*mix(A_[4], B_[4], k), 1)
        cs = lerp(A_[3], B_[3], k)
        for o, s in zip(CB, CS):
            o.scale = (s * cs, s * cs * .9, s * cs * .75)
        for j, (o, p, q, h) in enumerate(PRT):
            e = (h + .5 * t) % 1
            o.location = (-.4 + 3.2 * p + .1 * math.sin(4 * t + j), 6.4 + 1.8 * q, 3.4 - 3.4 * e)
        w = max(0, 1 - 1.6 * abs(((f + .35) % 4) - 1.4)) if f > .4 else 0
        for o, z_ in zip(SN, (.045, .035)):
            o.scale = (.095, .10, z_ * w + .0005)
        C_.put(t, (1.15, 4.98, .97), -.25, 1.75, (-.05, -.05), -1., 0, 0, .06, 0, .08, .75)
        g = 7.5 * PI * ease(u)
        CK.rotation_euler = (0, g, 0)
        h = Vector((.02 + .22 * math.sin(g), 4.44, 1.15 + .22 * math.cos(g)))
        zi(T, t, z, (h.x + .75, h.y - 4.1, h.z, .1, .1), (-.40, -.25, 1.12 + .05 * math.sin(4 * t), -.1, .5), 1, yaw=lerp(.6, .1, seg(u, .5, .6)), brows=.9, blink=lt - 1.9)
        dolly(u, (-.35, .15, 1.65), (.65, .55, 1.55), (.20, 4.8, 1.32), (.45, 4.9, 1.38), lerp(28, 31, u), (.04, -.04))
        return {}
    return anim


def s_ring(S, T):
    """Burghi on the roof of his little house with the tiny walnut held high: for THIS?; the camera draws back and up: on every ridge, chimney, wire round him sit crows: a whole city that looks at one robot."""
    P.air("gold49", 1.1)
    roofs(8.6, 8, 3, -1.9, 1.5, .8)
    ridge(4.2, 1.7, .0, 0)
    chimney((-1.15, 4.35, -.15), .7, .9)
    hb(K.pbr("n_hsw", (.62, .44, .20), .9, bump=.5), None, (0, 4.3, -1.55), (1.6, .75, 1.0), bevel=0)
    for q in (-1, 1):
        cyl(O.WOOD(0), None, (q * 2.9, 5.6, .6), .06, 5.)
        hb(O.WOOD(0), None, (q * 2.9, 5.6, 3.12), (.42, .05, .05), bevel=.01)
    WR = [[(x, 5.6 - .02, 2.66 - .30 * (1 - (x / 2.9) ** 2) - .32 * j) for x in np.linspace(-2.9, 2.9, 30)] for j in (0,)]
    for w_ in WR:
        K.tube("wir", w_, .014, INK(), None)
    PL = [(x, 5.55, 2.67 - .30 * (1 - (x / 2.9) ** 2), 0) for x in (-2.4, -1.75, -1.1, -.45, .3, .95, 1.6, 2.3)]
    PL += [(-1.05, 4.35, .72, .6), (1.35, 4.2, .05, -.9), (-1.6, 4.2, .05, .8), (.95, 3.9, -.16, -.5)]
    r = random.Random(2)
    PL += [(-4.6 + 1.02 * i, 8.4 + .2 * (i % 2), .55 + r.uniform(-.1, .25), 0) for i in range(10)]
    F_ = Flock(22, 0, (None, "specs", None, None, "cap", None, "bow", None, None, "tie"))
    N_ = nut(None, (0, 0, 0), 1.3)
    b = fug()
    LV = Leaves(40, 12, ((-5, 5), (2.8, 8), (-1, 4)))
    keylight(1.05, (0, 2.8, 1.2))

    def anim(t, lt, u):
        LV.put(t, 1, .8)
        F_.put(t, PL, 1.0, gaze=(0, 4.2, 1.2), jaw=lambda i: .8 * (u > .72) * abs(math.sin(7 * t + i)), nod=.05)
        sh = ease(seg(u, .70, .80))
        bu(T, t, lt, b, .05, 4.15, 0, z=-.01, look=(.35 * (1 - sh) + .8 * sh * math.sin(5 * t), .6 * (1 - sh)), wide=1.3 + .4 * sh, brow=1.2, tilt=.06 * math.sin(32 * t) * sh, arms=(lerp(2.0, 1.5, sh), lerp(2.75, 1.9, sh)), blink=lt - 1.1)
        N_.location = (.36, 3.86, lerp(1.32, .95, sh))
        N_.rotation_euler = (0, .3 * math.sin(3 * t), t)
        k = ease(seg(u, .12, .95))
        dolly(k, (.35, .85, 1.25), (-.45, -2.6, 2.55), (.10, 4.2, 1.02), (.0, 5.4, 1.45), lerp(29, 23, k), (.05, -.05))
        return {}
    return anim
