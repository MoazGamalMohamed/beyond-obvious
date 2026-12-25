"""FILM 49, scene 4: the kind face.

Lines: 0 Z and they had another mask... that harmed nobody! | 1 B and did they scream at it? | 2 Z very rarely! it walked among them like a friend! | 3 B so they do not hate masks... they hate whoever did wrong! | 4 Z they know who feeds them... and who harms them! | 5 B give me that mask! quickly! | 6 Z and do YOU know one crow from another? | 7 B of course! this is a crow... and this is a crow too! | 8 Z you see? they can tell us apart... and we cannot!"""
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
SOURCES = [(0, 0, "NPR"), (2, 2, "NPR"), (4, 4, "NPR"), (8, 8, "NPR")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_two)), dict(t0=w(1) - .3, f=live(s_ask)), dict(t0=w(2) - .3, f=live(s_friend)), dict(t0=w(3) - .3, f=live(s_court)),
            dict(t0=w(4) - .3, f=live(s_album)), dict(t0=w(5) - .3, f=live(s_give)), dict(t0=w(6) - .3, f=live(s_lineup)), dict(t0=w(7) - .3, f=live(s_labels)),
            dict(t0=w(8) - .3, f=live(s_glass))]


def s_two(S, T):
    """A little theatre of two doors like a weather house: out of the left door comes the cave man, thunder; he goes in, and out of the right door comes the polite one with the moustache, sun; they never come out together; a crow sits on the roof as the weather cock."""
    P.air("gold49", 1.0)
    ground((.24, .15, .055), (.17, .13, .045), amp=.05, seed=33)
    litter(60, 34)
    for i in range(5):
        tree((-6 + 3 * i, 10 + (i % 2), 0), 1.6, 101 + i, 1.1, i)
    for i in range(9):
        hb(O.WOOD(i % 2), None, (-1.76 + .44 * i, 5.6, 1.15), (.215, .10, 1.15), bevel=.02)
    hb(O.WOOD(0), None, (0, 4.9, .10), (2.1, .75, .10), bevel=.03)
    for q in (-1, 1):
        hb(INK(), None, (q * .95, 5.485, 1.05), (.46, .02, .86), bevel=.0)
        hb(IVOR(), None, (q * .95, 5.46, 1.95), (.56, .05, .06), bevel=.01)
        for e in (-1, 1):
            hb(IVOR(), None, (q * .95 + e * .51, 5.46, 1.05), (.05, .05, .90), bevel=.01)
        hb(S0.TOM(), None, (q * 1.10, 5.25, 2.66), (1.35, .62, .06), (0, q * .55, 0), bevel=.02)
        for i in range(7):
            ball(S0.TOM() if i % 2 else MUST(), None, (q * (.16 + .28 * i), 4.68, 3.18 - .172 * i), (.09, .05, .09))
    K.prim("cone", "gbl", O.WOOD(1), None, loc=(0, 5.6, 2.72), rot=(0, 0, PI / 4), radius1=2.0, radius2=.02, depth=.95, vertices=4).scale = (.86, .06, 1)
    A_, ma = masked("mason", "cave", (0, 0, -9), 0, 1.0)
    B_, mb = masked("clerk1", "kind", (0, 0, -9), 0, 1.0)
    C_ = Crow(0)
    SU = K.empty("sun", (2.75, 6.2, 2.6))
    ball(glow("n_su", (1, .70, .22), 1.3), SU, (0, 0, 0), (.30, .06, .30))
    for i in range(12):
        a = PI * i / 6
        hb(MUST(), SU, (.44 * math.cos(a), 0, .44 * math.sin(a)), (.08, .02, .022), (0, -a, 0), bevel=.01)
    CL = K.empty("cld", (-2.75, 6.2, 2.6))
    for i in range(6):
        ball(K.pbr("n_cld", (.16, .17, .12), .9, bump=.4), CL, (-.35 + .15 * i, 0, .10 * math.sin(1.9 * i)), (.24, .10, .20))
    ZG = hb(glow("n_zg", (1, .82, .30), 2.4), CL, (0, -.05, -.42), (.035, .01, .20), (0, .4, 0), bevel=0)
    keylight(1.05, (0, 2.8, 1.5))
    assert ma and mb

    def anim(t, lt, u):
        s = ease(seg(u, .36, .50))
        a = 1 - s
        A_.R.location, B_.R.location = (-.95, lerp(5.95, 4.75, a), .20), (.95, lerp(5.95, 4.75, s), .20)
        A_.pose(t, (.2, 0), 1.2, .2, .15 * math.sin(6 * t), .1, .06 * math.sin(9 * t), blink=lt - 9, a=hnd(1, 2.0 + .3 * math.sin(8 * t), -.3), b=hnd(-1, 2.0 - .3 * math.sin(8 * t), -.3))
        bw = max(0, math.sin(2.4 * t)) * s
        B_.pose(t, (0, 0), .9, .9, .12 * math.sin(2 * t), .25 * bw, blink=lt - 9, a=hnd(1, 1.9 + .35 * math.sin(6 * t), -.2), b=(-.12, -.34, .72))
        C_.put(t, (0, 5.4, 3.12), lerp(-1.0, 1.0, s), 1.05, (0, -.5), lerp(-1., .7, s), .8 * a * abs(math.sin(8 * t)), 0, .3, 0, 0, .9)
        SU.scale = (.001 + s * (1 + .05 * math.sin(4 * t)),) * 3
        SU.rotation_euler = (0, .4 * t, 0)
        CL.scale = (.001 + a,) * 3
        ZG.scale = (1, 1, 1 if math.sin(13 * t) > .3 else .001)
        dolly(u, (-.65, -.35, 1.45), (.65, -.15, 1.65), (-.20, 5, 1.55), (.25, 5, 1.62), 23, (.04, -.04))
        return {}
    return anim


def s_ask(S, T):
    """Burghi has turned the wanted poster round: he writes on its back like a reporter: DID they scream? his pencil rolls off, he dives after it, comes up with a mask of leaves; one dry leaf falls from his nose at the end."""
    P.air("park49", 1.1)
    ground((.24, .15, .055), (.17, .13, .045), amp=.06, seed=35)
    litter(160, 36, ((-2.5, 2.5), (2.8, 6.5)))
    for i in range(5):
        tree((-5.4 + 2.7 * i, 8.4 + .8 * (i % 2), 0), 1.45, 111 + i, 1.1, i)
    r = random.Random(4)
    HP = [(ball(COPP(i), None, (.15 + r.gauss(0, .55), 4.3 + r.uniform(-.35, .5), 0), (.12, .08, .012), (r.uniform(-.6, .6), r.uniform(-.6, .6), 3 * r.random())), r.random()) for i in range(150)]
    for o, q in HP:
        o.location.z = max(.02, .42 * math.exp(-((o.location.x - .15) / .55) ** 2) * q)
    b = fug()
    H_ = bpy.data.objects["b_head"]
    LM_ = []
    for i in range(20):
        a = 2 * PI * i / 20
        LM_.append(ball(COPP(i), H_, (.30 * math.cos(a), -.21, .19 + .25 * math.sin(a)), (.085, .012, .050), (0, -a, 0)))
    NZ = ball(COPP(1), None, (0, 0, -9), (.075, .012, .05))
    PN = K.empty("pnc", (0, 0, 0))
    cyl(MUST(), PN, (0, 0, 0), .018, .26, (0, PI / 2, 0))
    K.prim("cone", "pnc", IVOR(), PN, loc=(.155, 0, 0), rot=(0, PI / 2, 0), radius1=.018, radius2=.002, depth=.05, vertices=12)
    PP = K.empty("ppr", (0, 0, 0))
    hb(IVOR(), PP, (0, 0, 0), (.17, .22, .004), bevel=0)
    for i in range(5):
        hb(INK(), PP, (0, .14 - .06 * i, .006), (.12, .006, .001), bevel=0)
    z = ziad((-1.35, 4.6, 0))
    keylight(1.1, (0, 2.8, 1.4))

    def anim(t, lt, u):
        dv = ease(seg(u, .30, .40)) * (1 - ease(seg(u, .52, .60)))
        up = seg(u, .55, .58)
        for o in LM_:
            o.scale = (.085 * up + .0002, .012, .050 * up + .0002)
        bu(T, t, lt, b, .20, 4.45, -.05, z=lerp(.02, -.95, dv), look=(-.7, lerp(.0, .2, up)), wide=1.0 + .4 * up, brow=.9, tilt=.10 * math.sin(3 * t) + .10 * math.sin(26 * t) * (.58 < u < .64), nod=.10 * (u < .3), arms=(1.6, 1.6 + .12 * math.sin(20 * t) * (u < .26)), blink=lt - 9)
        PP.location, PP.rotation_euler = ((.12, 3.98, .72) if dv < .5 and u < .45 else (.95, 3.75, .06)), ((.75, 0, .1) if u < .4 else (0, 0, .5))
        f = seg(u, .24, .32)
        PN.location, PN.rotation_euler = (lerp(.42, .75, f), 3.90, lerp(.80, .05, f ** 2) if u < .4 else .05), (0, 1.1 + 9 * f, .3)
        e = seg(u, .74, 1.)
        NZ.location = (.20 + .10 * math.sin(7 * e), 4.02, lerp(1.10, .08, e)) if e > 0 else (.20, 4.05, 1.12) if up else (0, 0, -9)
        NZ.rotation_euler = (.6 * math.sin(6 * e), .5 * e, 0)
        for i, (o, q) in enumerate(HP):
            if i % 5 == 0:
                o.location.z = max(.02, .42 * math.exp(-((o.location.x - .15) / .55) ** 2) * q) + 1.1 * q * math.sin(PI * seg(u, .55, .75))
        zi(T, t, z, (.30, -.22, 1.02, .1, .2), (-.28, -.24, 1.0, -.1, .3), 1, yaw=.75, pitch=.08 * dv, brows=.5 + .5 * up, blink=lt - 1.0)
        dolly(u, (.55, .15, 1.15), (-.35, .45, 1.25), (-.25, 4.5, .88), (-.05, 4.5, .92), lerp(26, 30, u), (.05, -.04))
        return {}
    return anim


def s_friend(S, T):
    """The polite one strolls through the park with a paper bag; the crows march with him like ducklings, one carries his umbrella, one rides on his hat; he greets each one with a finger."""
    P.air("park49", 1.15)
    ground((.20, .18, .060), (.25, .155, .050), amp=.03, seed=37)
    hb(K.pbr("n_pth", (.42, .31, .16), .95, bump=.8, bscale=12), None, (0, 5.0, .0), (12, .8, .012), bevel=0)
    litter(90, 38, ((-6, 6), (2.6, 9)))
    for i in range(9):
        tree((-10.5 + 2.6 * i, 8.2 + .8 * (i % 2), 0), 1.45, 121 + i, 1.1, i)
    for i in range(4):
        cyl(PETR(), None, (-6 + 4 * i, 6.3, 1.1), .035, 2.2)
        ball(glow("n_lmp", (1, .80, .42), .9), None, (-6 + 4 * i, 6.3, 2.3), .14)
    f, m = masked("clerk1", "kind", (0, 0, 0), 0, 1.15)
    HA = hat(f.H, (0, .05, .44), .56, PETR())
    BG = K.empty("bag", (0, 0, 0))
    V.lathe("bag", [(0, 0), (.10, 0), (.12, .24), (.10, .26), (0, .22)], K.pbr("n_bag", (.52, .34, .16), .9, bump=.6), BG, n=24)
    for i in range(6):
        ball(SHELL(), BG, (.05 * math.cos(i), .05 * math.sin(i), .25), .035)
    UM = K.empty("umb", (0, 0, 0))
    cyl(O.WOOD(1), UM, (0, 0, 0), .012, .75, (0, PI / 2, 0))
    K.prim("cone", "umb", S0.TOM(), UM, loc=(.10, 0, 0), rot=(0, PI / 2, 0), radius1=.055, radius2=.012, depth=.5, vertices=16)
    K.tube("umb", [(-.37, 0, 0), (-.43, 0, .02), (-.44, 0, .08), (-.39, 0, .10)], .012, O.WOOD(1), UM)
    F_ = [Crow(i, i % 3 == 0, (None, "tie", None, "specs", "bow", None, None, None)[i]) for i in range(8)]
    LV = Leaves(24, 39)
    keylight(1.1, (0, 2.8, 1.4))
    assert HA and m

    def anim(t, lt, u):
        LV.put(t)
        x = lerp(-1.3, 1.5, u)
        w = math.sin(6 * t)
        f.R.location, f.R.rotation_euler = (x, 5.0, .03 * abs(w)), (0, .03 * w, .95)
        gr = max(0, math.sin(2.2 * t))
        f.pose(t, (.3, -.3), 1., .9, -.6 + .3 * math.sin(1.5 * t), .12 * gr, blink=lt - 9, a=(.34, -.34, 1.0), b=(-.34, -.30, lerp(.75, 1.20, gr)))
        bpy.context.view_layer.update()
        BG.location = f.B.matrix_world @ Vector((.34, -.40, .86))
        for i in range(6):
            q = x - .75 - .52 * i
            F_[i].put(t, (q, 4.75 + .20 * (i % 2), .02), 1.35, 1.0, (.2, .4), .7, .3 * (int(2 * t + i) % 3 == 0), 0, .10 * math.sin(6 * t + i), .16 * math.sin(6 * t + 1.2 * i), 0, .8)
            F_[i].E.location.z = .02 + .06 * abs(math.sin(6 * t + 1.2 * i))
        p = F_[1].E.location
        UM.location, UM.rotation_euler = (p[0] + .30, p[1] - .12, p[2] + .36), (0, .06 * math.sin(6 * t), 1.0)
        h = f.H.matrix_world.translation
        F_[6].put(t, (h.x, h.y + .06, h.z + .70), .8, .72, (.2, 0), .8, 0, 0, .1 * w, 0, 0, .8)
        F_[7].put(t, (x + .95, 4.55, .02), -1.1 + 0 * t, .95, (-.2, .6), .9, .6 * abs(math.sin(7 * t)), .6, -.15, 0, 0, 1.)
        dolly(u, (-1.45, .45, 1.15), (.85, .15, 1.55), (x - .55, 5.0, .92), (x - .55, 5.0, 1.02), 26, (-.03, .03))
        return {}
    return anim


def s_court(S, T):
    """A pair of scales as large as a door: in one pan a heap of masks: up it flies, light as nothing; in the other one small dark footprint in clay: down it goes; Burghi, who sat with the masks, goes up with them."""
    P.air("room49", 1.05)
    room(0)
    cyl(BRAS(), None, (.1, 5.0, 1.45), .055, 2.7)
    V.lathe("bas", [(0, 0), (.55, 0), (.50, .08), (.12, .14), (0, .14)], BRAS(), None, n=70).location = (.1, 5.0, 0)
    BE = K.empty("bem", (.1, 4.95, 2.78))
    hb(BRAS(), BE, (0, 0, 0), (1.45, .045, .045), bevel=.02)
    ball(BRAS(), BE, (0, 0, .10), .10)
    PN = []
    for q in (-1, 1):
        E = K.empty("pan", (0, 0, 0))
        V.lathe("pan", [(0, 0), (.40, .03), (.56, .12), (.54, .12), (.38, .045), (0, .02)], BRAS(), E, n=70)
        for j in range(3):
            a = 2 * PI * j / 3 + PI / 2
            K.tube("pan", [(.55 * math.cos(a), .55 * math.sin(a), .12), (0, 0, 1.45)], .009, BRAS(), E)
        PN.append((q, E))
    r = random.Random(5)
    for i, (k, p, rr) in enumerate((("cave", (-.30, .02, .24), (-.9, .3, .3)), ("kind", (.30, .08, .22), (-1.0, -.3, -.4)), ("cave", (.12, .30, .30), (-.6, 0, .9)), ("kind", (-.08, -.28, .20), (-1.2, .2, 0)))):
        m = mask(k, PN[0][1], p, .72)
        m.rotation_euler = rr
    CY = V.lathe("cly", [(0, 0), (.24, 0), (.26, .05), (.24, .09), (0, .09)], K.pbr("n_cly", (.46, .19, .075), .85, bump=.6), PN[1][1], n=50)
    CY.location = (0, 0, .05)
    for i in range(1):
        ball(INK(), PN[1][1], (0, -.05, .142), (.075, .12, .004))
        ball(INK(), PN[1][1], (0, .10, .142), (.050, .050, .004))
    b = fug()
    z = ziad((2.35, 4.4, 0))
    keylight(1.1, (0, 2.8, 1.6))
    assert r

    def anim(t, lt, u):
        k = ease(seg(u, .40, .58))
        a = lerp(-.24, .30, k) + .05 * math.sin(9 * t) * math.exp(-5 * max(0, u - .56)) * (u > .56) + .015 * math.sin(2 * t)
        BE.rotation_euler = (0, a, 0)                                          # + turns the right end down
        for q, E in PN:
            E.location = (.1 + q * 1.40 * math.cos(a), 4.95, 2.78 - q * 1.40 * math.sin(a) - 1.50)
            E.rotation_euler = (0, .05 * math.sin(3 * t + q), 0)
        p = PN[0][1].location
        h = seg(u, .56, .62)
        bu(T, t, lt, b, p.x, 4.72, .15, z=p.z + .10, look=(.7, -.6), wide=1.1 + .5 * h, brow=lerp(.1, 1.3, h), tilt=.05 * math.sin(3 * t) + .08 * h * math.sin(9 * t), arms=(lerp(1.7, 2.5, h), lerp(1.4 + .3 * math.sin(5 * t), 2.5, h)), blink=lt - 1.8)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.42, -.28, lerp(1.02, 1.18, k), -.2, .5), 1, yaw=-.75, pitch=-.12 * k, brows=.8, blink=lt - 2.6)
        dolly(u, (-.35, -.45, 1.35), (.45, -.35, 1.75), (.25, 4.9, 1.30), (.25, 4.9, 1.48), 23, (.05, -.04))
        return {}
    return anim


def s_album(S, T):
    """What a crow keeps in its drawer: two card indexes; on the left golden acorns next to a hand with nuts, a child, a cook; on the right tomato claws next to a boot, a net, and Burghi, three times; the crow with specs sorts with its beak."""
    P.air("room49", 1.0)
    for i in range(12):
        for j in range(6):
            x, z_ = -3.3 + .60 * i, .25 + .50 * j
            hb(O.WOOD((i + j) % 2), None, (x, 6.0, z_), (.285, .06, .235), bevel=.02)
            hb(IVOR(), None, (x, 5.935, z_ + .07), (.10, .008, .045), bevel=.004)
            ball(BRAS(), None, (x, 5.92, z_ - .08), .035)
    hb(O.WOOD(1), None, (0, 4.35, .86), (2.0, .55, .04), bevel=.02)
    hb(O.WOOD(0), None, (0, 2.9, -.06), (9, 3.2, .05), bevel=0)
    for x in (-1.85, 1.85):
        hb(O.WOOD(0), None, (x, 4.35, .42), (.05, .5, .42), bevel=.01)
    CD = []

    def card(kind, side):
        E = K.empty("crd", (0, 0, 0))
        hb(IVOR(), E, (0, 0, 0), (.20, .006, .26), bevel=.006)
        hb((MUST() if side < 0 else S0.TOM()), E, (0, -.009, .215), (.19, .003, .030), bevel=0)
        if kind == "hand":
            ball(K.pbr("n_hnd", (.62, .36, .20), .7), E, (0, -.012, -.06), (.10, .012, .06))
            for i in range(4):
                hb(bpy.data.materials["n_hnd"], E, (-.066 + .044 * i, -.012, .02), (.016, .010, .05), bevel=.010)
            ball(SHELL(), E, (0, -.024, -.04), (.040, .012, .034))
        elif kind == "child":
            ball(K.pbr("n_hnd", (.62, .36, .20), .7), E, (0, -.012, .02), (.095, .012, .095))
            for q in (-1, 1):
                ball(COPP(1), E, (q * .11, -.012, .05), (.045, .010, .055))
                ball(INK(), E, (q * .035, -.024, .03), (.012, .004, .015))
            hb(S0.TOM(), E, (0, -.012, -.12), (.08, .008, .05), bevel=.02)
        elif kind == "cook":
            ball(K.pbr("n_hnd", (.62, .36, .20), .7), E, (0, -.012, -.02), (.09, .012, .09))
            for i in range(3):
                ball(K.pbr("n_cap", (.72, .66, .48), .8), E, (-.06 + .06 * i, -.016, .11), (.05, .010, .05))
            for q in (-1, 1):
                ball(INK(), E, (q * .035, -.024, .0), (.012, .004, .015))
        elif kind == "boot":
            hb(LEATHER(), E, (.03, -.012, .04), (.05, .010, .11), bevel=.02)
            hb(LEATHER(), E, (-.02, -.012, -.09), (.10, .010, .04), bevel=.02)
        elif kind == "net":
            ring(BRAS(), E, (0, -.012, .04), .10, .010, (PI / 2, 0, 0))
            for i in range(4):
                hb(INK(), E, (-.06 + .04 * i, -.012, .04), (.003, .003, .085), bevel=0)
                hb(INK(), E, (0, -.012, -.02 + .04 * i), (.085, .003, .003), bevel=0)
            hb(O.WOOD(1), E, (0, -.012, -.14), (.010, .008, .08), bevel=0)
        else:
            tl = K.pbr("n_brg", (.045, .30, .28), .4, coat=.4)
            ball(tl, E, (0, -.012, .04), (.115, .014, .095))
            for q in (-1, 1):
                ball(IVOR(), E, (q * .045, -.024, .055), (.036, .006, .042))
                ball(INK(), E, (q * .045 + .008, -.031, .055), (.014, .004, .018))
            ball(tl, E, (0, -.012, -.12), (.07, .012, .06))
        CD.append((E, side))

    for k, sd in (("hand", -1), ("brg", 1), ("child", -1), ("boot", 1), ("cook", -1), ("brg", 1), ("net", 1), ("brg", 1)):
        card(k, sd)
    for q, m in ((-1, MUST()), (1, S0.TOM())):
        hb(m, None, (q * 1.10, 4.45, .93), (.62, .17, .05), bevel=.02)
        for i in range(5):
            if q < 0:
                ball(BRAS(), None, (q * 1.10 - .4 + .2 * i, 4.265, .93), (.030, .014, .038))
            else:
                K.prim("cone", "clw", INK(), None, loc=(q * 1.10 - .4 + .2 * i, 4.27, .93), rot=(PI, 0, 0), radius1=.024, radius2=.002, depth=.07, vertices=10)
    C_ = Crow(1, hat="specs")
    for x in (-1.7, 1.75):
        V.lathe("lmp", [(0, 0), (.10, 0), (.02, .05), (.015, .40), (.16, .42), (.07, .60), (0, .60)], OLIV(), None, n=40).location = (x, 4.65, .90)
        K.light("POINT", (x, 4.45, 1.25), 14, (1, .78, .42), .06)
    keylight(1.0, (0, 2.8, 1.5))

    def anim(t, lt, u):
        n = len(CD)
        g = n * seg(u, .0, .94) + .35
        yw, nd = 0, 0
        cnt = {-1: 0, 1: 0}
        for i, (E, sd) in enumerate(CD):
            e = g - i
            c = cnt[sd]
            cnt[sd] += 1
            tg = Vector((sd * 1.10 + (-.42 + .28 * c if sd < 0 else -.45 + .22 * c), 4.42 + .012 * c, 1.18))
            if e < 0:
                E.location, E.rotation_euler = (0, 4.75 + .015 * i, lerp(.4, 1.0, 0)), (0, 0, 0)
                E.location.z = -9 if e < -1 else .6
            elif e < 1.0:
                k = ease(seg(e, .40, .95))
                p = Vector((0, 4.10, 1.30)).lerp(tg, k) + Vector((0, 0, .32 * math.sin(PI * k)))
                E.location, E.rotation_euler = p, (0, sd * .5 * math.sin(PI * k), 0)
                yw, nd = sd * 1.0 * k, .1
            else:
                E.location, E.rotation_euler = tg, (-.08, .04 * math.sin(3 * i), 0)
        C_.put(t, (0, 4.52, .90), 0, 1.45, (.0, .0), -.5 if yw > 0 else .4, .35 * (abs(yw) > .8), 0, nd, 0, yw * .8, .8)
        dolly(u, (-.65, .35, 1.75), (.55, .45, 1.65), (-.10, 4.5, 1.25), (.10, 4.5, 1.25), lerp(25, 28, u), (-.03, .04))
        return {}
    return anim


def s_give(S, T):
    """Burghi climbs up the tall Ziad on a ladder of books, a chair, a cake stand, for the kind mask held high; everything sways; he gets it, puts it on back to front, the tower tips, he sails out of the picture; the mask stays in the air a moment."""
    P.air("room49", 1.1)
    room(2)
    z = ziad((-.95, 4.6, 0))
    TW = [K.empty("twr", (0, 0, 0)) for _ in range(7)]
    m_ = (S0.TOM(), PETR(), MUST(), OLIV(), LEATHER())
    H7 = (.10, .09, .30, .08, .16, .09, .08)
    for i, E in enumerate(TW):
        h = H7[i]
        if i == 2:
            hb(O.WOOD(1), E, (0, 0, .27), (.24, .22, .025), bevel=.01)
            for a in (-1, 1):
                for c in (-1, 1):
                    hb(O.WOOD(0), E, (a * .19, c * .17, .13), (.022, .022, .13), bevel=.004)
        elif i == 4:
            V.lathe("cks", [(0, 0), (.14, 0), (.03, .03), (.03, .12), (.24, .14), (.24, .16), (0, .16)], IVOR(), E, n=50)
        else:
            hb(m_[i % 5], E, (0, 0, h / 2), (.26 - .012 * i, .19, h / 2 - .004), (0, 0, .25 * (-1) ** i), bevel=.012)
            hb(IVOR(), E, (.012, -.012, h / 2), (.255 - .012 * i, .187, h / 2 - .018), (0, 0, .25 * (-1) ** i), bevel=0)
    MK = mask("kind", None, (0, 0, 0), .95)
    b = fug()
    keylight(1.1, (0, 2.8, 1.6))

    def anim(t, lt, u):
        fall = seg(u, .76, .96)
        sw = .05 * math.sin(3.2 * t) * seg(u, .1, .5) + .10 * seg(u, .62, .76)
        up = ease(seg(u, .02, .26))
        zc = 0
        x0 = .15
        for i, E in enumerate(TW):
            k = (i + 1) / 7
            g = fall
            E.location = (x0 + sw * 3 * k * k + 1.6 * g * k, 4.35 + .3 * g * (i % 3 - 1), max(0, zc * (1 - g ** 2)) + .35 * math.sin(PI * g) * k)
            E.rotation_euler = (0, sw * 1.4 * k + 2.4 * g * k * (1 - .2 * i / 7), .4 * g * i)
            zc += H7[i]
        zc *= (1 - .0)
        gr = ease(seg(u, .46, .54))
        on = ease(seg(u, .58, .66))
        bx = x0 + sw * 3.4 + 2.9 * fall
        bz = lerp(0, zc, up) + .5 * math.sin(PI * fall) - .3 * fall
        bu(T, t, lt, b, bx, 4.35, .15, z=bz, look=(-.8, .3), wide=1.2, brow=.8 + .6 * fall, tilt=-sw + .5 * fall, arms=(1.8 + 1.0 * fall, lerp(2.0 + .25 * math.sin(9 * t), 2.3, gr)), blink=lt - 9)
        hz = Vector((-.40, 4.15, 1.95 + .03 * math.sin(3 * t)))
        hb_ = Vector((bx - .02, 3.98, bz + 1.05))
        MK.location = hz.lerp(Vector((bx - .40, 4.0, bz + 1.05)), gr).lerp(hb_, on) if fall < .15 else hb_.lerp(Vector((.95, 4.0, 1.55 - 1.45 * seg(u, .90, 1.) ** 2)), 1) if fall > .3 else hb_
        MK.rotation_euler = (0, .4 * math.sin(4 * t) * (1 - on) + PI * on * 0 + .3 * fall, PI * on * (fall < .15))
        zi(T, t, z, (.55, -.36, lerp(1.95, 1.30, gr), .1, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=.75, pitch=-.12, brows=.6 + .6 * seg(u, .7, .76), blink=lt - 1.3)
        dolly(u, (-.45, -.15, 1.25), (.55, -.25, 1.55), (-.20, 4.5, 1.20), (.15, 4.5, 1.32), 27, (-.05, .05))
        return {}
    return anim


def s_lineup(S, T):
    """A police line-up on its head: the height wall with bars, five crows step out, with number plates of acorns; Ziad behind a desk lamp swings the light from one to the next; each one makes the same face; the third coughs."""
    P.air("dusk49", .8)
    hb(K.pbr("n_wl2", (.42, .32, .16), .85, bump=.3, bscale=6), None, (0, 5.6, 2.), (6, .08, 2.6), bevel=0)
    for i in range(12):
        hb(INK(), None, (0, 5.515, .18 + .15 * i), (4.2, .004, .006 if i % 2 else .014), bevel=0)
    hb(O.WOOD(0), None, (0, 5.0, .16), (3.2, .50, .16), bevel=.02)
    hb(O.WOOD(0), None, (0, 2.6, -.06), (9, 2.9, .05), bevel=0)
    F_ = [Crow(3 * i) for i in range(5)]
    PT = []
    for i in range(5):
        E = K.empty("plt", (0, 0, 0))
        hb(IVOR(), E, (0, 0, 0), (.13, .008, .065), bevel=.006)
        for j in range(i + 1):
            ball(S0.TOM(), E, ((j - i / 2) * .044, -.012, 0), (.017, .006, .024))
        PT.append(E)
    z = ziad((-1.75, 3.75, 0))
    LP = K.empty("lmp", (-1.15, 3.55, 1.16))
    V.lathe("lmp", [(0, 0), (.05, .0), (.16, .20), (.15, .20), (.04, .02), (0, .02)], PETR(), LP, n=50)
    ball(glow("n_blb", (1, .82, .46), 2.4), LP, (0, 0, .12), .05)
    sp = K.light("SPOT", (0, 0, 0), 420, (1, .84, .52), .04, tgt=(0, 0, 1), angle=20)
    keylight(.8, (0, 2.8, 1.5))

    def anim(t, lt, u):
        st = ease(seg(u, .0, .14))
        g = min(4., 5.2 * seg(u, .16, .86))
        gx = -1.0 + .70 * (int(g) + ease(seg(g - int(g), .6, 1.)))
        for i, c in enumerate(F_):
            x = -1.0 + .70 * i
            lit = max(0, 1 - abs(gx - x) / .4)
            cg = math.exp(-((u - .55) / .015) ** 2) * (i == 2)
            c.put(t, (x + 3.4 * (1 - st) + .0, 4.85, .32), lerp(-1.2, 0, st), 1.12, (-.35 * (1 - lit), -.05), -1. + .3 * lit, .9 * cg, .8 * (st < 1), .25 * cg, 0, 0, lerp(.55, .95, lit))
            PT[i].location, PT[i].rotation_euler = (x + 3.4 * (1 - st), 4.55, .47 + .02 * cg), (-.15, 0, 0)
        d = (Vector((gx, 4.85, .75)) - Vector(LP.location)).normalized()
        LP.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        sp.location, sp.rotation_euler = Vector(LP.location) + d * .22, d.to_track_quat("-Z", "Y").to_euler()
        zi(T, t, z, (.54, -.18, 1.14, .1, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.6, .95, seg(u, .8, .9)), pitch=.05, brows=.5, blink=lt - 2.0)
        dolly(u, (.55, -.25, 1.45), (.05, .25, 1.25), (.05, 4.8, .92), (.20, 4.8, .82), lerp(24, 28, u), (.04, -.03))
        return {}
    return anim


def s_labels(S, T):
    """Burghi as an expert with a pointer and a flip board of portraits: crow, crow, crow; proudly he sticks a flag on each: the same flag; the last one is a kettle: a crow too, says he, and the seven behind him in the school bench put their wings over their eyes."""
    P.air("room49", 1.1)
    room(0)
    hb(PETR(), None, (.65, 6.2, 1.72), (1.72, .03, .72), bevel=.02)
    hb(O.WOOD(1), None, (.65, 6.23, 1.72), (1.80, .02, .80), bevel=.02)
    PS = []
    for i in range(3):
        c = Crow(i * 2, hat=(None, "specs", None)[i])
        x = -.42 + 1.07 * i
        ring(BRAS(), None, (x, 6.10, 1.74), .44, .030, (PI / 2, 0, 0))
        PS.append((c, x))
    KT = K.empty("ktl", (1.72, 6.02, 1.42))
    V.lathe("ktl", [(0, 0), (.20, 0), (.25, .14), (.18, .32), (.05, .36), (0, .40)], FEAT(0), KT, n=60)
    K.tube("ktl", [(-.20, 0, .14), (-.34, 0, .22), (-.38, 0, .32)], .035, BEAK(), KT, [1.3, 1, .7])
    K.tube("ktl", [(-.14, 0, .30), (-.10, 0, .48), (.10, 0, .48), (.14, 0, .30)], .016, BEAK(), KT)
    PS[2][0].E.scale = (.0001,) * 3
    FG = []
    for i in range(3):
        E = K.empty("flg", (0, 0, 0))
        cyl(BRAS(), E, (0, 0, .10), .008, .22)
        hb(S0.TOM(), E, (.085, 0, .165), (.08, .004, .045), bevel=.004)
        FG.append(E)
    b = fug()
    PO = K.empty("ptr", (0, 0, 0))
    cyl(O.WOOD(0), PO, (0, 0, .45), .012, .90)
    ball(S0.TOM(), PO, (0, 0, .91), .028)
    BK = [Crow(i + 9, hat=("bow", None, "tie", None)[i]) for i in range(4)]
    hb(O.WOOD(1), None, (.1, 3.15, .28), (1.75, .16, .02), bevel=.01)
    keylight(1.1, (0, 2.8, 1.6))

    def anim(t, lt, u):
        g = 3 * seg(u, .04, .90)
        i = min(2, int(g))
        e = g - i
        x = PS[i][1]
        px = PS[max(0, i - 1)][1] if i else -1.6
        gx = lerp(px, x, ease(seg(e, 0, .4)))
        for j, (c, cx) in enumerate(PS):
            if j < 2:
                c.put(t, (cx, 6.08, 1.44), 0, .92, (max(-.8, min(.8, gx - .5 - cx)), -.3), -1., 0, 0, 0, 0, 0, .85)
            s = seg(g - j, .45, .60)
            FG[j].location = (cx + .10, lerp(5.2, 5.95, s), 1.98 if j < 2 else 1.88) if s > 0 else (0, 0, -9)
            FG[j].rotation_euler = (0, .25 * math.sin(20 * t) * math.exp(-6 * max(0, g - j - .6)), 0)
        bu(T, t, lt, b, gx - .62, 5.05, .15, z=.0, look=(.7 if e < .7 else -.1, .5 if e < .7 else 0), wide=1.0, brow=.9, tilt=.10 * math.sin(5 * t), nod=-.05, arms=(2.1, 1.3), blink=lt - 1.1)
        PO.location = (gx - .28, 4.80, 1.02)
        PO.rotation_euler = (-.35, .42 + .06 * math.sin(9 * t), 0)
        for j, c in enumerate(BK):
            k = ease(seg(u, .78 + .02 * j, .86 + .02 * j))
            c.put(t, (-1.05 + .75 * j, 3.15, .30), PI + .25 * (1.5 - j) * .4, .85, (0, .3), -1., 0, 0, .45 * k, 0, 0, .8)
        dolly(u, (-.75, -.25, 1.55), (.45, -.15, 1.75), (.20, 5.3, 1.18), (.60, 5.3, 1.25), lerp(25, 27, u), (-.04, .04))
        return {}
    return anim


def s_glass(S, T):
    """A two-way window: on our side Ziad and Burghi, noses to the glass, look at seven identical crows; the glass turns like a revolving door: now we sit among the crows and look at those two: the crows have drawn both exactly, freckle by freckle."""
    P.air("room49", 1.0)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5.5, .05), bevel=0)
    wl = K.pbr("n_wl1", (.10, .13, .075), .85, bump=.3, bscale=6)
    hb(wl, None, (0, 8.6, 2.), (9, .08, 2.6), bevel=0)
    TT = K.empty("ttb", (0, 5.1, 0))
    cyl(O.WOOD(1), TT, (0, 0, .02), 2.35, .06)
    hb(BRAS(), TT, (0, 0, 2.55), (2.2, .06, .05), bevel=.01)
    for x in (-2.2, 2.2):
        hb(BRAS(), TT, (x, 0, 1.3), (.05, .06, 1.27), bevel=.01)
    hb(PETR(), TT, (0, 0, .42), (2.15, .05, .40), bevel=0)
    hb(O.WOOD(1), TT, (0, .42, .81), (2.15, .28, .025), bevel=.01)
    # side A (towards us first): the two, seen from behind their glass; side B: the crows with their drawings
    z = ziad((0, 0, 0))
    z.parent = TT
    b = fug()
    b.parent = TT
    F_ = [Crow(i, hat=None) for i in range(7)]
    for c in F_:
        c.E.parent = TT
    DR = []
    for k in (0, 1):
        E = K.empty("drw", (0, 0, 0), TT)
        hb(O.WOOD(1), E, (0, .02, 0), (.30, .010, .38), bevel=.01)
        hb(IVOR(), E, (0, 0, 0), (.27, .008, .35), bevel=0)
        if k:
            tl = K.pbr("n_brg", (.045, .30, .28), .4, coat=.4)
            ball(tl, E, (0, -.012, .08), (.15, .014, .13))
            for q in (-1, 1):
                ball(IVOR(), E, (q * .06, -.026, .10), (.050, .006, .058))
                ball(INK(), E, (q * .06 + .012, -.033, .10), (.020, .004, .025))
                ball(S0.TOM(), E, (q * .155, -.012, .07), (.022, .010, .035))
            hb(S0.TOM(), E, (0, -.014, -.06), (.08, .008, .020), bevel=.01)
            ball(tl, E, (0, -.012, -.19), (.11, .012, .10))
        else:
            sk = K.pbr("n_zsk", (.24, .12, .065), .6)
            ball(sk, E, (0, -.012, .08), (.105, .012, .13))
            ball(INK(), E, (0, -.016, .19), (.105, .012, .055))
            ball(INK(), E, (0, -.016, .265), (.045, .012, .040))
            for q in (-1, 1):
                ball(IVOR(), E, (q * .042, -.024, .09), (.022, .005, .015))
                ball(INK(), E, (q * .042, -.028, .09), (.010, .003, .012))
            hb(LEATHER(), E, (0, -.024, .0), (.030, .003, .006), bevel=0)
            hb(MUST(), E, (0, -.014, -.20), (.18, .008, .12), bevel=.05)
        DR.append(E)
    keylight(1.05, (0, 2.0, 1.6))

    def anim(t, lt, u):
        k = ease(seg(u, .42, .60))
        TT.rotation_euler = (0, 0, PI * k)
        z.location, z.rotation_euler = (-.75, -.80, .05), (0, 0, 0)
        pt = ease(seg(u, .05, .15))
        zi(T, t, z, (lerp(.30, .46, pt), -.30, lerp(1.0, 1.30, pt) + .03 * math.sin(6 * t), .1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45 * math.sin(1.3 * t), brows=.7, blink=lt - 1.2)
        bu(T, t, lt, b, .70, -.85, 0, z=.05, look=(-.5, .1), wide=1.2, brow=.9, tilt=.10 * math.sin(4 * t), arms=(1.6, 2.3 + .2 * math.sin(6 * t)), blink=lt - 1.9)
        b.location = (.70, -.85, .05)
        for i, c in enumerate(F_):
            x = -1.68 + .56 * i
            front = k > .5
            c.put(t, (x, .55 if i % 2 else .42, .84), PI, .98, (0, .1), -.6, .5 * front * (int(3 * t) % 7 == i), .5 * front, 0, 0, .3 * math.sin(1.1 * t + i), .85)
        for q, E in enumerate(DR):
            E.location, E.rotation_euler = ((.52, -.52)[q], .12, 2.08), (0, .03 * math.sin(3 * t + q), PI)
        dolly(u, (-.45, -.15, 1.55), (.35, .15, 1.45), (.0, 4.8, 1.02), (.0, 4.8, 1.00), 25, (.04, -.04))
        return {}
    return anim
