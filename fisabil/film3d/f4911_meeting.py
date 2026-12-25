"""FILM 49, scene 11: the meeting of the crows.

Lines: 0 Z do not move! this is a large meeting! | 1 B all of them are here! why are they so quiet? | 2 Z when a crow dies... the crows gather round it! | 3 B are they sad? | 4 Z we do not know what they feel... but they learn where the danger is! | 5 B like detectives! | 6 Z and whoever they saw in that place... of him they were wary for weeks! | 7 B even if he was innocent? | 8 Z even if he came with food... they went near him slowly!"""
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
SOURCES = [(2, 2, "KQED"), (4, 4, "University of Washington"), (6, 6, "KQED"), (8, 8, "KQED")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_still)), dict(t0=w(1) - .3, f=live(s_faces)), dict(t0=w(2) - .3, f=live(s_circle)), dict(t0=w(3) - .3, f=live(s_rain)),
            dict(t0=w(4) - .3, f=live(s_locks)), dict(t0=w(5) - .3, f=live(s_trace)), dict(t0=w(6) - .3, f=live(s_moons)), dict(t0=w(7) - .3, f=live(s_post)),
            dict(t0=w(8) - .3, f=live(s_slow))]


def s_still(S, T):
    """Burghi rolls round a tree, Ziad's arm stops him; before them a clearing in the last light, on every bough round it crows, forty of them, not a sound; the leaves stand still in the air; Burghi stops with his wheel lifted."""
    P.air("dusk49", 1.1)
    ground((.18, .16, .060), (.22, .14, .050), amp=.05, seed=71)
    litter(80, 72)
    PL = []
    for i in range(5):
        _, Q = tree((-4.6 + 2.3 * i, 8.0 + (1.0, .2, .8, .2, 1.0)[i], 0), 1.65, 201 + i, .75, 1 + i)
        PL += [(q[0], q[1] - .05, q[2]) for q in Q[:8]]
    F_ = Flock(len(PL), 0, (None, None, None, "specs", None, None, "cap"))
    cyl(BARK(), None, (-2.55, 3.9, 1.6), .24, 3.8)
    LV = [(ball(COPP(i), None, (0, 0, -9), (.055, .038, .006)), i) for i in range(46)]
    z = ziad((-1.05, 4.35, 0))
    b = fug()
    BM = K.light("SPOT", (-3.5, 9.0, 4.2), 700, (1, .62, .26), .3, tgt=(.8, 6.2, 0), angle=36)
    keylight(.95, (0, 2.8, 1.4))
    assert BM

    def anim(t, lt, u):
        s = ease(seg(u, .05, .30))
        ar = ease(seg(u, .26, .36))
        x = lerp(-3.4, -1.75, s)
        bu(T, t, lt, b, x, 4.15, -.5 * (1 - ar) - .1 * ar, z=.10 * ar, look=(.5, .2), wide=1.0 + .6 * ar, brow=lerp(.2, 1.3, ar), tilt=-.10 * ar, arms=(lerp(1.6, 2.1, ar), lerp(1.6, 2.1, ar)), blink=lt - 9)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (lerp(-.28, -.52, ar), lerp(-.24, -.22, ar), lerp(1.0, 1.10, ar), -.2, .5), 1, yaw=lerp(.5, .15, ar), brows=.9, blink=lt - 2.0)
        for i, (c, p) in enumerate(zip(F_.C, PL)):
            yw, lk = aim(p, 0, (.8, 5.6, .0))
            c.put(t * .3, p, 0, .92, lk, .3, 0, 0, .15, 0, yw, .7)
        for o, i in LV:
            v = 1 - ease(seg(u, .20, .42)) * .98
            o.location = (-4 + 8 * ((i * .618) % 1), 4.2 + 4 * ((i * .381) % 1), .35 + 3.2 * ((i * .27 - .10 * seg(u, 0, .42)) % 1))
            o.rotation_euler = (1.1 * math.sin(2 * u * v + i), .9 * math.cos(1.7 * i), i)
        dolly(ease(u), (-1.05, -.35, 1.25), (.65, .35, 1.65), (-.95, 5.0, 1.25), (-.10, 6, 1.45), lerp(24, 22, u), (-.03, .03))
        return {}
    return anim


def s_faces(S, T):
    """A slow drive along the lowest bough, face after face, close: nobody winks; at the end of the row, between two crows, Burghi, who has put a feather duster on his head and whispers without moving his mouth."""
    P.air("dusk49", 1.15)
    for i in range(9):
        cyl(BARK(), None, (-6 + 1.5 * i, 9.5 + (i % 3), 2.), .20, 5)
    K.tube("bgh", [(-4.6, 4.7, .80), (-1.5, 4.6, .72), (1.5, 4.6, .74), (4.6, 4.7, .66)], .10, BARK(), None, [1.3, 1, 1, 1.2])
    F_ = [Crow(i, hat=(None, "specs", None, None, "tie", None, None)[i % 7]) for i in range(8)]
    b = fug(False)
    H_ = bpy.data.objects["b_head"]
    r = random.Random(3)
    for i in range(60):
        a, q = 2.4 * i, math.sqrt((i + .5) / 60)
        K.tube("dst", [(0, 0, .43), (.12 * q * math.cos(a), .12 * q * math.sin(a), .66), (.36 * q * math.cos(a), .30 * q * math.sin(a), .74 - .30 * q + r.uniform(-.03, .03))], .016, FEAT(i), H_, [1, 1.2, .4])
    FL = [(ball(glow("n_gnt", (1, .74, .30), 1.8), None, (0, 0, -9), .012), i) for i in range(18)]
    li = K.light("AREA", (-3.0, 6.5, 2.6), 160, (1, .56, .22), 2.0, tgt=(.5, 4.6, 1.0))
    keylight(1.1, (0, 2.8, 1.3))
    assert li

    def anim(t, lt, u):
        k = ease(seg(u, .0, .72))
        cx = lerp(-2.45, 1.45, k)
        for i, c in enumerate(F_):
            x = -3.3 + .66 * i + (.72 if i > 6 else 0)
            z_ = .82 - .02 * (x > 0)
            nd = ease(seg(u, .80, .90)) * (i in (6, 7))
            c.put(t * .4, (x, 4.6, z_), 0, 1.35, (0, -.25), .3 - .8 * nd, 0, 0, .12 * (1 - nd), 0, (1.0 if i == 6 else -1.0) * nd, .72)
        bu(T, t, lt, b, 1.40, 4.72, 0, z=.10, look=(.7 * math.sin(2.2 * t) * (u > .55), 0), wide=1.0 + .5 * seg(u, .82, .88), brow=.9 + .5 * seg(u, .82, .88), tilt=.02 * math.sin(4 * t), arms=(.5, .5), blink=lt - 3.0)
        for o, i in FL:
            o.location = (-4 + 8 * ((i * .618 + .01 * t) % 1), 5.5 + 2 * ((i * .3) % 1), .6 + 1.7 * ((i * .43) % 1) + .10 * math.sin(1.5 * t + i))
        cam((cx - .25, lerp(1.85, 1.10, k), 1.38), (cx, 4.6, 1.26), 29, roll=.03 * math.sin(.6 * t))
        return {}
    return anim


def s_circle(S, T):
    """From above: a round of thirty crows on golden leaves, all heads towards the middle; there, in one beam of light, lies a single dark feather; one crow steps forward, lays a small twig beside it, steps back; the ring closes."""
    P.air("dusk49", 1.05)
    ground((.26, .17, .060), (.30, .16, .045), amp=.02, seed=73)
    litter(320, 74, ((-4, 4), (2.0, 9)))
    cx, cy = .0, 5.2
    F_ = [Crow(i) for i in range(30)]
    PL = []
    for i in range(30):
        ring_ = i >= 12
        n, R_ = (18, 2.15) if ring_ else (12, 1.42)
        a = 2 * PI * ((i - 12) if ring_ else i) / n + .15 * ring_
        PL.append((cx + R_ * math.cos(a), cy + R_ * .92 * math.sin(a), a))
    FE = K.empty("fea", (cx, cy, .06))
    FE.rotation_euler = (.0, .0, .7)
    n = 14
    f = np.linspace(-1, 1, n)
    for q in (-1, 1):
        w = .075 * np.sqrt(np.clip(1 - f ** 2, 0, 1))
        K.mesh("fea", np.concatenate([np.stack([0 * f, .30 * f, .012 + 0 * f], -1), np.stack([q * w, .30 * f - .06, .022 + .03 * f ** 2], -1)]), OK.grid(n, 2), FEAT(0), FE)
    K.tube("fea", [(0, -.42, .02), (0, 0, .016), (0, .30, .02)], .008, IVOR(), FE)
    TW = K.empty("twg", (0, 0, -9))
    K.tube("twg", [(-.12, 0, 0), (0, .01, .01), (.13, 0, 0)], .010, BARK(), TW)
    for q in (0, 1):
        ball(COPP(3 + q), TW, (.05 + .06 * q, .03, .01), (.035, .022, .006))
    K.light("SPOT", (.6, 6.0, 5.6), 900, (1, .76, .40), .15, tgt=(cx, cy, 0), angle=17)
    LV = Leaves(16, 75, ((-3, 3), (3, 8), (0, 4)))
    keylight(.8, (0, 3.4, 4.0))

    def anim(t, lt, u):
        LV.put(t, 1, .2)
        for i, (c, (x, y, a)) in enumerate(zip(F_, PL)):
            face = math.atan2(cx - x, -(cy - y))
            k = 0
            if i == 8:
                k = math.sin(PI * .5 * seg(u, .16, .38)) - ease(seg(u, .60, .80))
                k = max(0, k)
            xx, yy = lerp(x, cx, .68 * k), lerp(y, cy, .68 * k)
            nd = math.sin(PI * seg(u, .38, .54)) if i == 8 else 0
            c.put(t * .4, (xx, yy, .02), face, .98, (0, -.6), .4, 0, .5 * (i == 8) * (0 < k < 1) * (nd == 0), .28 + .7 * nd, 0, 0, .6)
            if i == 8:
                d = Vector((cx - xx, cy - yy, 0)).normalized()
                if u < .46:
                    TW.location = Vector((xx, yy, .36 - .22 * nd)) + d * .30
                    TW.rotation_euler = (0, 0, face)
        if u >= .46:
            TW.location, TW.rotation_euler = Vector((PL[8][0], PL[8][1], 0)).lerp(Vector((cx, cy, 0)), .86) + Vector((0, 0, .07)), (0, 0, .6)
        k = ease(u)
        dolly(k, (-.55, .75, 4.6), (.35, 1.65, 3.6), (0, 5.15, .1), (0, 5.2, .1), 23, (-.10, .10))
        return {}
    return anim


def s_rain(S, T):
    """A window from outside, drops run down the pane; inside, very close, a crow looks out, its breath makes a small round cloud; Burghi comes beside it, looks at it, at the rain, and carefully holds a leaf over its head although it is dry in here."""
    P.air("dusk49", .95)
    wl = K.pbr("n_fac", (.40, .27, .13), .9, bump=.5, bscale=9)
    for c, s_ in (((-3.1, 4.6, 1.5), (1.85, .12, 2.6)), ((3.3, 4.6, 1.5), (1.85, .12, 2.6)), ((.1, 4.6, .15), (1.4, .12, .55)), ((.1, 4.6, 3.1), (1.4, .12, .75))):
        hb(wl, None, c, s_, bevel=0)
    for c, s_ in (((.1, 4.46, .72), (1.45, .16, .045)), ((.1, 4.48, 2.36), (1.42, .07, .05)), ((-1.26, 4.48, 1.54), (.05, .06, .84)), ((1.46, 4.48, 1.54), (.05, .06, .84)), ((.1, 4.50, 1.95), (1.33, .03, .022))):
        hb(IVOR(), None, c, s_, bevel=.01)
    room(0, 8.6, 11)
    gm = K.pbr("n_gls", (.75, .80, .62), .03, alpha=.07, coat=1.)
    hb(gm, None, (.1, 4.55, 1.54), (1.33, .004, .80), bevel=0)
    K.light("POINT", (.4, 6.2, 2.5), 90, (1, .72, .36), .2)
    r = random.Random(4)
    wm = K.pbr("n_wdr", (.80, .78, .55), .04, alpha=.55, coat=1.)
    DR_ = [(ball(wm, None, (0, 0, -9), (.014, .008, .022)), r.uniform(-1.2, 1.4), r.random(), r.uniform(.05, .28)) for _ in range(80)]
    ST_ = [ball(wm, None, (r.uniform(-1.2, 1.4), 4.535, r.uniform(.8, 2.3)), (.009, .006, .010)) for _ in range(120)]
    RN = [(cyl(wm, None, (0, 0, -9), .003, .22), r.random(), r.random(), r.random()) for _ in range(70)]
    MI = K.pbr("n_mst", (.85, .80, .60), .9, alpha=.35)
    MS = cyl(MI, None, (-.10, 4.54, 1.36), .16, .003, (PI / 2, 0, 0))
    C_ = Crow(0)
    b = fug()
    LF_ = K.empty("lef", (0, 0, 0))
    ball(COPP(1), LF_, (0, 0, 0), (.26, .15, .012))
    K.tube("lef", [(-.24, 0, .014), (.24, 0, .014), (.42, 0, -.06)], .008, LEATHER(), LF_)
    keylight(1.05, (0, 2.8, 1.5))
    assert ST_

    def anim(t, lt, u):
        for o, x, q, v in DR_:
            e = (q + v * t) % 1
            o.location = (x + .012 * math.sin(20 * e), 4.535, 2.32 - 1.55 * e)
        for o, p, q, h in RN:
            o.location = (-3.5 + 7 * p, 3.2 + 1.1 * q, 3.4 * ((h - 1.7 * t) % 1))
        br = .5 + .5 * math.sin(1.6 * t)
        MS.scale = (.45 + .75 * br, .45 + .75 * br, 1)
        C_.put(t * .5, (-.18, 5.0, .78), .12, 1.55, (.1 + .4 * ease(seg(u, .6, .7)), -.1), .8, 0, 0, .06, 0, .25 * ease(seg(u, .6, .7)), .65)
        k = ease(seg(u, .06, .30))
        h = ease(seg(u, .46, .62))
        bu(T, t, lt, b, lerp(2.2, .80, k), 5.25, -.35 * h, z=.36, look=(-.6 + .3 * math.sin(1.3 * t) * (1 - h), -.05 + .2 * (u < .45)), wide=.9, brow=1.4, tilt=-.08, arms=(1.5, 1.6 + .9 * h), blink=lt - 1.8)
        LF_.location, LF_.rotation_euler = (lerp(.95, -.02, h), 4.82, lerp(1.05, 1.86, h)), (0, .10 + .04 * math.sin(2 * t), 0)
        dolly(ease(u), (.35, .95, 1.55), (-.15, 1.75, 1.45), (.10, 4.8, 1.48), (.10, 4.8, 1.46), 27, (.03, -.03))
        return {}
    return anim


def s_locks(S, T):
    """Two cupboards in the shape of a crow: on the first a heart of brass with a lock; Ziad tries keys: none fits; on the second a map: it opens by itself; behind it a wood in small, tomato flags go up in one place, and small crows of tin make a wide bend round it."""
    P.air("room49", 1.1)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    room(2, 8.0, 5, False)

    def cup(x, m):
        E = K.empty("cup", (x, 5.6, 0))
        ball(m, E, (0, .1, .92), (.72, .42, .92))
        ball(m, E, (0, .02, 1.98), (.46, .38, .42))
        K.prim("cone", "cpb", BEAK(), E, loc=(0, -.48, 1.90), rot=(PI / 2, 0, 0), radius1=.10, radius2=.01, depth=.34, vertices=30)
        for q in (-1, 1):
            ball(IVOR(), E, (q * .17, -.30, 2.08), (.12, .08, .13))
            ball(INK(), E, (q * .17, -.375, 2.07), (.05, .02, .055))
            K.tube("cpl", [(q * .22, 0, .1), (q * .22, -.05, .02), (q * .24, -.30, .02)], .04, BEAK(), E)
        return E

    c1, c2 = cup(-.75, FEAT(0)), cup(1.15, FEAT(1))
    for q in (-1, 1):
        ball(BRAS(), c1, (q * .095, -.33, 1.05), (.14, .06, .13), (0, 0, 0))
    K.prim("cone", "hrt", BRAS(), c1, loc=(0, -.33, .90), rot=(PI, 0, 0), radius1=.215, radius2=.01, depth=.28, vertices=40).scale = (1, .28, 1)
    ball(INK(), c1, (0, -.395, 1.02), (.030, .012, .030))
    hb(INK(), c1, (0, -.398, .965), (.012, .010, .04), bevel=0)
    KY = K.empty("key", (0, 0, 0))
    ring(STEEL(), KY, (.20, 0, 0), .05, .012, (PI / 2, 0, 0))
    cyl(STEEL(), KY, (.05, 0, 0), .011, .22, (0, PI / 2, 0))
    for i in range(2):
        hb(STEEL(), KY, (-.04 + .035 * i, 0, -.025), (.010, .006, .022), bevel=0)
    DR_ = K.empty("dor", (1.15 - .42, 5.12, .92))
    hb(IVOR(), DR_, (.42, 0, 0), (.42, .015, .46), bevel=.01)
    for i in range(4):
        K.tube("dmp", [(.06, -.02, -.3 + .2 * i), (.35, -.02, -.22 + .2 * i), (.78, -.02, -.32 + .2 * i)], .010, (OLIV(), PETR())[i % 2], DR_)
    hb(glow("n_inn", (1, .70, .30), .9), None, (1.15, 5.24, .92), (.41, .01, .45), bevel=0)
    TB = K.empty("mod", (1.15, 4.80, .50))
    hb(O.WOOD(1), TB, (0, 0, 0), (.46, .34, .025), bevel=.01)
    hb(OLIV(), TB, (0, 0, .028), (.43, .31, .006), bevel=0)
    r = random.Random(3)
    for i in range(20):
        x, y = r.uniform(-.40, .40), r.uniform(-.27, .28)
        if math.hypot(x - .05, y + .02) < .16:
            continue
        K.prim("cone", "mtr", COPP(i), TB, loc=(x, y, .10), radius1=.045, radius2=.002, depth=.14, vertices=12)
    FG = []
    for i in range(3):
        e = K.empty("mfg", (.0 + .05 * i, -.03 + .04 * (i % 2), .03), TB)
        cyl(STEEL(), e, (0, 0, .09), .004, .18)
        hb(S0.TOM(), e, (.035, 0, .155), (.035, .003, .022), bevel=0)
        FG.append(e)
    MC = [Crow(i) for i in range(5)]
    z = ziad((-1.75, 4.75, 0))
    keylight(1.1, (0, 2.8, 1.6))

    def anim(t, lt, u):
        g = u * 8
        tr = u < .40
        kx = .03 * math.sin(26 * t) * (tr and (g % 1.0) > .4)
        kp = Vector((-.62, 5.06, 1.0)) if (g % 1.0) > .3 else Vector((-.72, 4.8, 1.05))
        KY.location = kp if tr else (-1.25, 4.42, 1.0)
        KY.rotation_euler = (0, 0, PI / 2 + .1) if tr else (0, .6, 0)
        KY.rotation_euler.y += kx * 6
        op = ease(seg(u, .48, .62))
        DR_.rotation_euler = (0, 0, -2.0 * op)
        TB.location = (1.15, lerp(5.2, 4.72, op), .50)
        TB.scale = (max(.001, op),) * 3
        for i, e in enumerate(FG):
            e.scale = (max(.001, ease(seg(u, .64 + .03 * i, .68 + .03 * i))) * 1.2,) * 3
        for i, c in enumerate(MC):
            a = 1.1 * t + 2 * PI * i / 5
            c.put(t, (1.15 + .36 * math.cos(a), 4.72 + .26 * math.sin(a), .78 + .02 * math.sin(4 * t + i)), a + PI, .26 * max(.001, op), (0, 0), -.4, 0, 0, 0, .3, 0, .8, 1.)
        sh = ease(seg(u, .40, .46))
        h = Vector((kp.x + .13 - (-1.75), kp.y - .25 - 4.75, kp.z)) if tr else Vector((.50, -.33, 1.0))
        zi(T, t, z, (min(.66, h.x * .72), max(-.3, h.y * .5 - .05), h.z + .05, .1, .1), (lerp(-.28, -.44, sh), -.22, lerp(1.0, 1.18, sh), -.1, .5), 1, yaw=lerp(.8, .95, sh), pitch=.06, brows=.8, blink=lt - 2.3)
        z.location = (-1.55, 4.75, 0)
        dolly(ease(u), (-.65, .15, 1.45), (.75, .85, 1.45), (-.55, 5.2, 1.22), (.45, 5.2, 1.05), lerp(25, 29, u), (.03, -.04))
        return {}
    return anim


def s_trace(S, T):
    """The commission at work: seven crows with felt hats and magnifying glasses; one draws a chalk line round a boot print, one measures, one takes its picture, one writes; Burghi in the middle with a pipe of soap bubbles: elementary."""
    P.air("park49", 1.05)
    ground((.20, .18, .060), (.25, .155, .050), amp=.03, seed=77)
    litter(70, 78)
    for i in range(5):
        tree((-6 + 3 * i, 9.4 + (i % 2), 0), 1.6, 211 + i, 1.1, i)
    BT = K.empty("btp", (.25, 4.35, .03))
    dk = K.pbr("n_mud", (.060, .038, .018), .95)
    ball(dk, BT, (0, -.10, 0), (.14, .22, .008))
    ball(dk, BT, (0, .22, 0), (.10, .10, .008))
    CK = K.tube("chk", [(0, 0, 0)] * 30, .012, IVOR(), None)
    F_ = [Crow(i) for i in range(6)]
    for i, c in enumerate(F_):
        hat(c.H, (0, .02, .085), .30, (LEATHER(), PETR(), OLIV())[i % 3])
    MG = []
    for i in range(2):
        e = K.empty("mgn", (0, 0, 0))
        ring(BRAS(), e, (0, 0, .15), .10, .015, (PI / 2, 0, 0))
        cyl(O.WOOD(0), e, (0, 0, -.03), .015, .18)
        MG.append(e)
    CA = K.empty("cma", (0, 0, 0))
    hb(INK(), CA, (0, 0, 0), (.11, .06, .075), bevel=.02)
    cyl(STEEL(), CA, (0, -.08, 0), .045, .07, (PI / 2, 0, 0))
    V.lathe("fls", [(.02, 0), (.09, .04), (.10, .05)], STEEL(), CA, n=30).location = (.09, -.03, .10)
    FL = K.light("POINT", (1.6, 3.9, .9), 0, (1, .92, .70), .15)
    TP = hb(MUST(), None, (0, 0, -9), (.30, .015, .002), bevel=0)
    NB = hb(IVOR(), None, (0, 0, -9), (.08, .006, .10), bevel=.004)
    b = fug()
    hat(bpy.data.objects["b_head"], (0, .02, .40), .80, LEATHER())
    PI_ = K.empty("pip", (0, 0, 0))
    V.lathe("pip", [(0, 0), (.045, .01), (.055, .10), (.045, .10), (.035, .02)], O.WOOD(1), PI_, n=30)
    K.tube("pip", [(.03, 0, .02), (.12, 0, .02), (.20, 0, .10)], .012, INK(), PI_)
    BB = [(ball(K.pbr("n_bub", (.9, .8, .5), .03, alpha=.25, coat=1.), None, (0, 0, -9), .05), i) for i in range(8)]
    keylight(1.1, (0, 2.8, 1.5))

    def anim(t, lt, u):
        g = seg(u, .04, .70)
        pts = []
        for j in range(30):
            a = -PI / 2 + 2 * PI * g * j / 29
            pts.append((.25 + .21 * math.cos(a), 4.38 + .40 * math.sin(a), .05))
        A.pts(CK, pts)
        p = pts[-1]
        F_[0].put(t, (p[0] + .34 * math.cos(-PI / 2 + 2 * PI * g), p[1] + .34 * math.sin(-PI / 2 + 2 * PI * g) + .05, .02), math.atan2(-math.cos(-PI / 2 + 2 * PI * g), math.sin(-PI / 2 + 2 * PI * g)), .85, (0, -.6), -.4, 0, .4, .75, 0, 0, .7)
        for i, (x, y, r_) in enumerate(((-.75, 4.25, .95), (1.25, 4.65, -.95))):
            w = .10 * math.sin(2.4 * t + 2 * i)
            F_[1 + i].put(t, (x + w, y, .02), r_, 1.0, (0, -.4), -.3, 0, .3, .30, 0, 0, .7)
            MG[i].location, MG[i].rotation_euler = (x + w + .28 * math.sin(r_), y - .32, .30), (.2, .35 * math.sin(r_), 0)
        F_[3].put(t, (1.85, 4.15, .02), -.85, 1.0, (0, -.2), -.3, 0, 0, .05, 0, 0, .7)
        CA.location, CA.rotation_euler = (1.58, 3.92, .42), (0, 0, -.85)
        FL.data.energy = 120 * (math.exp(-((u - .40) / .010) ** 2) + math.exp(-((u - .74) / .010) ** 2))
        F_[4].put(t, (-1.55, 4.75, .02), .55, 1.0, (.1, -.6), -.2, 0, 0, .25, .05 * math.sin(9 * t), 0, .6)
        NB.location, NB.rotation_euler = (-1.38, 4.42, .28), (-.8, 0, .5)
        TP.location, TP.rotation_euler = (.25, 4.02, .05), (0, 0, .06 * math.sin(3 * t))
        F_[5].put(t, (.72, 3.95, .02), -1.4, .85, (0, -.7), -.2, 0, 0, .65, 0, 0, .6)
        nd = math.sin(PI * seg(u, .5, .7))
        bu(T, t, lt, b, .15, 5.35, .1, z=0, look=(.2 * math.sin(1.5 * t), -.3), wide=.75, brow=-.4 + .3 * nd, tilt=.05 * math.sin(2 * t), nod=.12 * nd, arms=(1.7, 2.25), blink=lt - 1.1)
        PI_.location = (-.26, 4.92, 1.00 + .01 * math.sin(3 * t))
        for o, i in BB:
            e = (.45 * t + i / 8) % 1
            o.location, o.scale = (-.27 + .15 * math.sin(4 * e + i), 4.9, 1.14 + 1.1 * e), (.02 + .045 * e,) * 3
        dolly(u, (-.65, .35, 1.75), (.55, .55, 1.35), (.05, 4.7, .68), (.15, 4.7, .75), lerp(25, 28, u), (.05, -.04))
        return {}
    return anim


def s_moons(S, T):
    """One picture, many nights: the cave man stands on the spot in the clearing; the moon runs over the sky, wanes, waxes, again, again; the crows keep the same wide ring round him, night after night; his beard grows into the grass; he sneezes: they all go one step back."""
    P.air("dusk49", .75)
    ground((.16, .15, .060), (.20, .13, .050), amp=.04, seed=81)
    litter(70, 82)
    for i in range(7):
        cyl(BARK(), None, (-6 + 2.0 * i, 9.6 + (i % 3) * .5, 2.4), .20, 5.6)
    f, m = masked("curator", "cave", (.15, 5.3, 0), 0, 1.2)
    BD_ = K.tube("brd", [(0, 0, 0)] * 10, .13, K.pbr("n_hai", (.13, .060, .022), .9, bump=1.6, bscale=22), None, [1.5, 1.5, 1.4, 1.3, 1.2, 1.1, 1, .8, .6, .3])
    MO = cyl(glow("n_mo2", (1, .82, .46), 1.6), None, (0, 12, 3), .55, .02, (PI / 2, 0, 0))
    SH_ = cyl(K.pbr("n_msh", (.05, .05, .035), 1.), None, (0, 11.9, 3), .57, .02, (PI / 2, 0, 0))
    ST_ = [ball(glow("n_str", (1, .84, .52), 1.5), None, (-7 + 14 * ((i * .618) % 1), 13, 2.2 + 4.2 * ((i * .414) % 1)), .022) for i in range(60)]
    F_ = [Crow(i, hat=(None, None, "specs", None, "cap")[i % 5]) for i in range(13)]
    li = K.light("AREA", (0, 9, 4), 200, (1, .82, .50), 1.2, tgt=(0, 5, .4))
    keylight(.8, (0, 2.8, 1.5))
    assert ST_ and m

    def anim(t, lt, u):
        g = 5.2 * u
        e = g % 1
        MO.location = (lerp(-5.5, 5.5, e), 12, 2.5 + 2.0 * math.sin(PI * e))
        ph = lerp(-1.2, 1.2, (g / 5.2))
        SH_.location = (MO.location.x + ph, 11.9, MO.location.z)
        li.location = (MO.location.x, 9, MO.location.z)
        li.data.energy = 60 + 200 * math.sin(PI * e)
        L_ = lerp(.05, 1.0, ease(seg(u, .05, .72)))
        sz = seg(u, .76, .80)
        bk = math.sin(PI * seg(u, .765, .81))
        f.pose(t, (.4 * math.sin(3 * t), 0), 1., .5, .06 * math.sin(1.5 * t), -.25 * math.sin(PI * seg(u, .70, .77)) + .35 * bk, blink=lt - 9, a=None, b=None)
        bpy.context.view_layer.update()
        h = f.H.matrix_world @ Vector((0, -.24, .02))
        A.pts(BD_, [(h.x + .05 * math.sin(3 * t + i) * i / 9 + .28 * L_ * max(0, (i - 6) / 3), h.y - .10 - .30 * L_ * max(0, (i - 6) / 3), max(.05, h.z - 1.15 * L_ * i / 7)) for i in range(10)])
        for i, c in enumerate(F_):
            a = PI + PI * i / 12
            R_ = 1.75 + .32 * ease(sz) + .10 * math.sin(1.7 * i)
            x, y = .15 + 1.25 * R_ * math.cos(a + PI), 5.3 + .95 * R_ * math.sin(a + PI) * (1 if i % 2 else .8)
            yw, lk = aim((x, y, .02), .6 * (1 if x < 0 else -1), (.15, 5.3, .6))
            c.put(t, (x, y, .02), .6 * (1 if x < 0 else -1), 1.05, (lk[0], .3), -1., 0, 1.2 * (.76 < u < .84), 0, 0, yw * .6, .75 + .4 * (u > .77))
        dolly(u, (-.55, .15, 1.25), (.45, -.15, 1.35), (.10, 5.5, 1.35), (.15, 5.5, 1.38), 22, (.03, -.03))
        return {}
    return anim


def s_post(S, T):
    """Who could be more innocent: a small postman with a parcel, a bow on it, tiptoes past along the hedge: creak, creak; at each step twelve heads turn a little; he bows, he smiles, he puts down his cap; Burghi behind the letter box holds his breath for him."""
    P.air("park49", 1.1)
    ground((.17, .20, .055), (.22, .17, .050), amp=.0, seed=1)
    hb(K.pbr("n_pth", (.42, .31, .16), .95, bump=.8, bscale=12), None, (0, 4.5, .0), (9, .42, .012), bevel=0)
    for i in range(24):
        ball(OLIV() if i % 4 else COPP(2), None, (-4.8 + .42 * i, 5.75 + .06 * (i % 2), .42), (.34, .30, .46))
    T0.street(10.0, 8, 41, -6.0, 1.6, .5, .15, 0)
    F_ = [Crow(i, hat=(None, "specs", None, None, "tie", None, "bow")[i % 7]) for i in range(10)]
    f = Z.folk("clerk1", (0, 0, 0), 0, 1.05)
    PC = K.empty("pcl", (0, 0, 0))
    hb(K.pbr("n_crd", (.54, .34, .15), .9), PC, (0, 0, .11), (.17, .13, .11), bevel=.01)
    hb(S0.TOM(), PC, (0, 0, .112), (.025, .133, .112), bevel=0)
    for q in (-1, 1):
        ball(S0.TOM(), PC, (q * .06, 0, .25), (.06, .02, .04), (0, q * .4, 0))
    hb(O.WOOD(0), None, (2.05, 4.95, .42), (.04, .04, .42), bevel=.01)
    hb(S0.TOM(), None, (2.05, 4.92, .95), (.18, .20, .13), bevel=.05)
    b = fug()
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        g = 5 * seg(u, .0, .78)
        i, e = int(g), g - int(g)
        x = -1.75 + .52 * (i + ease(seg(e, .2, .8)))
        st = math.sin(PI * seg(e, .2, .8))
        bw = math.sin(PI * seg(u, .80, .96))
        f.R.location, f.R.rotation_euler = (x, 4.5, .06 * st), (0, .06 * st, .75 - .9 * ease(seg(u, .78, .84)))
        f.pose(t, (.3 * math.sin(3 * t), .2), .9, 1.0, .5 * math.sin(2 * t) * (u < .78), .30 * bw, blink=lt - .9, a=(.16, -.42, .82), b=(-.16, -.42, .82), bob=.03 * st)
        bpy.context.view_layer.update()
        PC.location = f.B.matrix_world @ Vector((0, -.44, .74))
        PC.rotation_euler = (0, 0, f.R.rotation_euler.z)
        for k, c in enumerate(F_):
            cx = -2.5 + .56 * k
            c.put(t * .5, (cx, 5.62 + .04 * (k % 2), .86), 0, .95, (aim((cx, 5.62, .86), 0, (x, 4.5, 1.2))[1][0], -.1), -.9, 0, 0, .1, 0, aim((cx, 5.62, .86), 0, (x, 4.5, 1.2))[0], .75)
        bu(T, t, lt, b, 2.62, 5.15, -.55, z=0, look=(-.7, .0), wide=1.4, brow=1.5, tilt=.03 * math.sin(22 * t), arms=(2.35, 2.35), blink=lt - 9)
        dolly(u, (-.95, .45, 1.15), (.65, .35, 1.25), (-.75, 4.9, .92), (.75, 4.9, .95), 25, (.03, -.04))
        return {}
    return anim


def s_slow(S, T):
    """Grandmother's footsteps: the masked one turns his back beside a dish of peanuts as big as a cart wheel; whenever he looks away, twelve crows are one step nearer; he looks: all stand like stones, one on one leg; at last a beak, very long and very slow, comes to the edge of the dish."""
    P.air("gold49", 1.1)
    ground((.20, .18, .060), (.25, .155, .050), amp=.02, seed=85)
    litter(90, 86)
    for i in range(5):
        tree((-6 + 3 * i, 11 + (i % 2), 0), 1.6, 221 + i, 1.1, i)
    f, m = masked("curator", "cave", (1.75, 5.0, 0), 0, 1.15)
    DS = V.lathe("dsh", [(0, 0), (.42, .02), (.58, .10), (.56, .11), (.40, .045), (0, .03)], PETR(), None, n=70)
    DS.location = (.80, 4.15, .02)
    r = random.Random(3)
    for i in range(80):
        a, R_ = r.uniform(0, 2 * PI), .42 * math.sqrt(r.random())
        ball(K.pbr("n_pea", (.70, .48, .20), .7, bump=.6), None, (.80 + R_ * math.cos(a), 4.15 + R_ * math.sin(a), .09 + .05 * (1 - R_ / .42)), (.050, .030, .028), (0, r.uniform(-.4, .4), r.uniform(0, 3)))
    F_ = [Crow(i, hat=(None, None, "specs", None, "bow", None, "cap")[i % 7]) for i in range(11)]
    z = ziad((-2.3, 6.2, 0))
    keylight(1.1, (0, 2.8, 1.5))
    assert m

    def anim(t, lt, u):
        n = 4
        g = n * seg(u, .0, .82)
        i, e = int(min(n - .001, g)), g - int(min(n - .001, g))
        away = 1 if u > .82 else ease(seg(e, .0, .12)) * (1 - ease(seg(e, .62, .72)))
        f.R.rotation_euler = (0, 0, lerp(-.85, 1.9, away))
        f.pose(t, (0, 0), 1.0, .2, .1 * math.sin(4 * t) * away, 0, blink=lt - 9, a=(.36, .10, .55), b=(-.36, .10, .55))
        stp = i + ease(seg(e, .12, .60)) if u < .82 else n
        mv = .12 < e < .60 and u < .82
        for k, c in enumerate(F_):
            x0, y0 = -2.55 - .52 * (k % 4) + .1 * (k // 4), 3.75 + .62 * (k // 4) + .1 * (k % 2)
            x = x0 + .56 * stp
            y = y0 + (4.15 - y0) * .10 * stp
            tt = t if mv else 3.0 + k
            ld = k == 4
            st_ = ease(seg(u, .84, .97)) * ld
            c.put(tt, (x + .42 * st_, y, .02 + .05 * abs(math.sin(9 * t + k)) * mv), 1.25, 1.05, (.35, .1), -.3, 0, 0, .12 + .40 * st_, (.22 if k % 3 == 0 else 0) * (not mv), 0, .85)
            if ld:
                c.H.location = (0, -.075 - .16 * st_, .19 - .05 * st_)
        zi(T, t, z, (.28, -.24, 1., .1, .3), (-.10, -.34, 1.36, -.2, .4), 1, yaw=.7, brows=.9, blink=lt - 2.0)
        z.rotation_euler = (0, 0, .3)
        k = ease(seg(u, .60, .95))
        dolly(k, (-.55, -.15, 1.35), (.15, 1.45, .75), (-.10, 4.8, .82), (.35, 4.4, .42), lerp(23, 27, k), (.03, -.04))
        return {}
    return anim
