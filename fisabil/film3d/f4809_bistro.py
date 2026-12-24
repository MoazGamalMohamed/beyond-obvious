"""FILM 48, scene 9: a restaurant that eats its owner.

Lines: 0 B and what does she gain from all this light? | 1 Z nobody is sure... but there is a funny idea! | 2 B I love the funny ideas! | 3 Z perhaps it is a sign for a restaurant... that invites the fish! | 4 B and what does the fish eat? | 5 Z it eats her! | 6 B a restaurant where the guest eats the owner?! | 7 Z yes! for in the belly of the fish... you may find a house and food! | 8 B I shall never open a restaurant!"""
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
    import milky as Y0
    from milky import BRAS, Bac, Bill, Boat, Bucket, Crow, Eye, Fish, IVOR, LUM, Meter, Milk, Noct, OLIV, STEEL, Yacht, insp, room, specks, spoon, swim
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_gain)), dict(t0=w(1) - .3, f=live(s_idea)), dict(t0=w(2) - .3, f=live(s_love)), dict(t0=w(3) - .3, f=live(s_sign)),
            dict(t0=w(4) - .3, f=live(s_menu)), dict(t0=w(5) - .3, f=live(s_gulp)), dict(t0=w(6) - .3, f=live(s_owner)), dict(t0=w(7) - .3, f=live(s_belly)),
            dict(t0=w(8) - .3, f=live(s_never))]


def tablet(x, y, s=1.):
    """A small round table with a cloth of tomato and cream."""
    E = K.empty("tbl", (x, y, 0))
    E.scale = (s,) * 3
    cyl(O.WOOD(0), E, (0, 0, .28), .035, .56)
    cyl(O.WOOD(0), E, (0, 0, .02), .20, .03)
    V.lathe("tbl", [(.46, .40), (.43, .56), (.40, .585), (0, .59)], S0.TOM(), E, n=70)
    ring(IVOR(), E, (0, 0, .43), .452, .014, (0, 0, 0))
    return E


def plate(par, loc):
    V.lathe("plt", [(0, .008), (.14, .008), (.23, .040), (.235, .048), (.14, .020), (0, .020)], CREAM(), par, n=60).location = loc
    ring(PETR(), par, (loc[0], loc[1], loc[2] + .046), .225, .006, (0, 0, 0))


def s_gain(S, T):
    """Accounts: a big old balance; in one pan Burghi puts a heap of brass coins for "light", in the other a rod sits and swings her cord: the pan with the coins sinks, hers rises, she waves; he puts his abacus on her side: nothing."""
    P.air("room48", 1.1)
    room(1)
    SC = K.empty("scl", (.55, 4.5, 0))
    V.lathe("scl", [(0, 0), (.50, 0), (.50, .06), (.12, .14), (.06, .30), (.05, 1.75), (.09, 1.80), (0, 1.90)], BRAS(), SC, n=60)
    BM = K.empty("bem", (0, 0, 1.70), SC)
    K.tube("bem", [(-1.05, 0, -.05), (-.5, 0, .06), (0, 0, 0), (.5, 0, .06), (1.05, 0, -.05)], .032, BRAS(), BM)
    PN = []
    for q in (-1, 1):
        E = K.empty("pan", (0, 0, 0), SC)
        V.lathe("pan", [(0, -.02), (.25, .0), (.40, .09), (.385, .09), (.24, .015), (0, .0)], PETR(), E, n=60)
        for i in range(3):
            a = 2.094 * i + .5
            K.tube("pan", [(.39 * math.cos(a), .39 * math.sin(a), .09), (0, 0, .98)], .007, BRAS(), E)
        PN.append((E, q))
    r = random.Random(3)
    CN = []
    for i in range(34):
        a, q = 6.28 * r.random(), .24 * r.random() ** .6
        o = cyl(GOLDF(), PN[0][0], (q * math.cos(a), q * math.sin(a), 0), .075, .022, (.4 * (r.random() - .5), .4 * (r.random() - .5), 0))
        CN.append((o, .03 + .012 * i * (1 - q * 1.6)))
    M_ = Bac()
    b = insp()
    keylight(1.2, (0, 2.8, 1.4))

    def anim(t, lt, u):
        n_ = 34 * seg(u, .05, .55)
        k = ease(seg(u, .12, .58))
        ti = .26 * k + .03 * math.sin(3 * t) * (1 - .6 * k)
        BM.rotation_euler = (0, -ti, 0)
        for E, q in PN:
            E.location = (q * 1.05 * math.cos(ti), 0, 1.65 + q * 1.05 * math.sin(ti) - .98)
            E.rotation_euler = (0, .06 * math.sin(2.4 * t + q), 0)
        for i, (o, z_) in enumerate(CN):
            f = n_ - i
            o.location.z = z_ + 1.1 * max(0, 1 - f) if f > 0 else -9
        p = PN[1][0].location
        M_.put(t, (.55 + p.x, 4.42, p.z + .18 + .05 * abs(math.sin(5 * t))), 1.25, (0, .16 * math.sin(4 * t), 0), .35 + .3 * math.sin(3 * t) ** 2, (-.7, -.3), 1.0, .4 * abs(math.sin(6 * t)), .7)
        up = seg(u, .62, .70)
        bu(T, t, lt, b, -1.18, 3.75, .50, look=(.7, lerp(-.1, .5, up)), wide=lerp(1.0, 1.4, up), brow=lerp(.0, 1.1, up), tilt=.06 * math.sin(3 * t) - .12 * up, nod=.05, arms=(1.8, 2.2 + .2 * math.sin(9 * t) * (1 - up)), blink=lt - 1.5)
        dolly(u, (.75, -.35, .85), (-.35, -.65, 1.45), (.0, 4.4, 1.0), (.05, 4.4, 1.08), 25, (.05, -.05))
        return {}
    return anim


def s_idea(S, T):
    """Ziad sits at the edge of a theatre box in the sea and lets a curtain go up for a secret: an idea in a covered silver dish comes on a rail, he lifts the lid by a finger's breadth, light and laughter come out, he shuts it again and grins."""
    P.air("deep48", 1.0)
    for i in range(23):
        x = -4.4 + .40 * i
        ball(S0.TOM(), None, (x, 6.4, 1.9), (.215, .15, 3.2))
    hb(O.WOOD(1), None, (0, 5.0, .10), (4.6, 1.5, .10), bevel=.02)
    TR = K.empty("trl", (0, 0, .20))
    hb(BRAS(), TR, (0, 0, .62), (.52, .32, .02), bevel=.01)
    hb(BRAS(), TR, (0, 0, .24), (.52, .32, .02), bevel=.01)
    for x in (-.48, .48):
        for y in (-.28, .28):
            cyl(BRAS(), TR, (x, y, .36), .018, .62)
            cyl(INK(), TR, (x, y, .05), .05, .03, (PI / 2, 0, 0))
    V.lathe("dsh", [(0, .64), (.40, .64), (.46, .67), (.0, .67)], STEEL(), TR, n=70)
    LD = K.empty("lid", (-.38, 0, .68), TR)
    V.lathe("dsh", [(.39, 0), (.38, .12), (.30, .28), (.14, .37), (0, .39)], STEEL(), LD, n=70).location = (.38, 0, 0)
    ball(S0.TOM(), LD, (.38, 0, .43), .045)
    GI = [ball(LUM(1.8), None, (0, 0, -9), .02) for _ in range(26)]
    li = K.light("POINT", (.7, 4.0, 1.1), 0, (.75, 1., .5), .15)
    z = Y0.ziad((-.72, 3.95, .20))
    keylight(1.05, (0, 2.8, 1.4))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .30))
        x = lerp(3.0, .55, k)
        TR.location = (x, 4.25, .20)
        op = (ease(seg(u, .42, .54)) - ease(seg(u, .72, .78))) * (1 + .1 * math.sin(20 * t))
        LD.rotation_euler = (0, -.50 * op, 0)
        li.location, li.data.energy = (x + .25, 3.85, 1.05), 14 * op
        for i, o in enumerate(GI):
            e = (1.3 * t + i / 26) % 1
            o.location = (x + .30 + .55 * e * math.cos(.5 + .09 * i), 3.95, .95 + .75 * e * math.sin(.3 + .11 * i)) if op > .2 else (0, 0, -9)
            o.scale = (.018 * math.sin(PI * e) + .0005,) * 3
        zi(T, t, z, (lerp(.34, .84, seg(u, .32, .42)) if u < .8 else .84, -.12, lerp(1.04, .98 + .28 * op, seg(u, .32, .42)), .1, .3), (-.26, -.30, lerp(1.0, 1.40, seg(u, .54, .62) * (1 - seg(u, .72, .8))), -.1, .3), 1, yaw=.55 - .35 * seg(u, .54, .62), pitch=.12 * op, tilt=.10 * op, brows=.6 + .6 * op, blink=lt - 2.2)
        dolly(u, (-.55, .15, 1.25), (.35, .65, 1.45), (.05, 4.4, 1.02), (.10, 4.3, 1.08), 26, (-.05, .05))
        return {}
    return anim


def s_love(S, T):
    """Burghi laughs before he has heard it: he rolls on his back round his own wheel through the picture like a ball, slaps the ground, wipes a tear of oil, sits up: seriously?... and falls over again."""
    P.air("day48", 1.05)
    ground((.16, .15, .055), (.20, .17, .060), amp=.05, seed=11)
    for i in range(13):
        x, y = -5.2 + .85 * i, 7.2 + .6 * (i % 3)
        o = V.lathe("shl", [(0, 0), (.30, .02), (.42, .22), (.34, .50), (.16, .72), (0, .80)], (S0.TOM(), MUST(), IVOR(), OLIV())[i % 4], None, n=40)
        o.location, o.rotation_euler = (x, y, .0), (.15, .2 * (-1) ** i, 0)
        for j in range(3):
            ring(LEATHER(), None, (x, y, .20 + .17 * j), .41 - .07 * j, .012, (.15, .2 * (-1) ** i, 0))
    Se = Milk(y=(10.5, 60), amp=.5)
    b = insp()
    TE = [ball(PETR(), None, (0, 0, -9), .03) for _ in range(8)]
    keylight(1.0, (0, 2.8, 1.4))

    def anim(t, lt, u):
        Se.put(t, k=.05)
        r1, r2 = seg(u, .08, .42), seg(u, .74, .92)
        sp = lerp(-2.0, .55, ease(r1))
        g = 2 * PI * r1 if u < .46 else 1.5 * ease(r2)                 # rolls over his wheel, sits up, falls on his side
        ha = 1 if (.08 < u < .44 or u > .74) else 0
        x = sp + .5 * r2
        zc = lerp(.78, .42, abs(math.sin(g)))
        bu(T, t, lt, b, x - .78 * math.sin(g), 3.95, 0, z=zc - .78 * math.cos(g), look=(.3 * math.sin(6 * t), .6 * ha), wide=.6 if ha else 1.4, brow=1.2 if ha else -.2, nod=.05 * math.sin(22 * t) * ha, arms=(2.2 + .35 * math.sin(18 * t) * ha, 2.2 - .35 * math.sin(18 * t) * ha), blink=lt - 9)
        b.rotation_euler = (0, g, 0)
        for i, o in enumerate(TE):
            e = (1.6 * t + i / 8) % 1
            q = -1 if i % 2 else 1
            o.location = (x + q * (.25 + .6 * e), 3.6, 1.2 + .7 * e - 1.4 * e * e) if ha else (0, 0, -9)
        dolly(u, (-.65, -.65, .85), (.45, -.35, 1.15), (-.25, 4.2, .82), (.35, 4.2, .85), 25, (-.06, .06))
        return {}
    return anim


def s_sign(S, T):
    """On the sea floor stands a small bistro of coral; above its door a sign of rods: they switch on one after the other and form a fish and an arrow; Ziad holds the ladder; from the dark come eyes, then fishes with hats, in a queue."""
    P.air("deep48", .95)
    ground((.075, .10, .050), (.050, .085, .045), amp=.08, seed=9)
    HS = K.empty("bis", (.75, 6.2, 0))
    hb(HONEY(), HS, (0, 0, .85), (1.45, .55, .85), bevel=.06)
    hb(S0.TOM(), HS, (0, -.62, 1.50), (1.40, .28, .025), (.38, 0, 0), bevel=.02)
    for i in range(9):
        if i % 2:
            hb(IVOR(), HS, (-1.24 + .31 * i, -.63, 1.522), (.155, .275, .008), (.38, 0, 0), bevel=0)
    hb(PETR(), HS, (.72, -.56, .58), (.30, .03, .58), bevel=.02)
    cyl(BRAS(), HS, (.52, -.60, .58), .03, .04, (PI / 2, 0, 0))
    hb(glow("w_prt", (.50, .95, .32), .42), HS, (-.45, -.56, .72), (.52, .02, .34), bevel=.02)
    for q in (0, 1):
        hb(O.WOOD(1), HS, (-.45, -.59, .72), (.54, .02, .02) if q else (.02, .02, .36), bevel=0)
    hb(INK(), HS, (0, -.30, 2.42), (1.35, .05, .62), bevel=.03)
    for x in (-.8, .8):
        cyl(BRAS(), HS, (x, -.2, 1.75), .03, .5)
    pts = [(-.95 + .62 + .52 * math.cos(a) * 1.15, .30 * math.sin(a) * (1 + .0 * a)) for a in np.linspace(.45, 2 * PI - .45, 13)] + [(.42, .24), (.42, -.24), (.40, .0)]
    arw = [(.66, 0), (.80, 0), (.94, 0), (1.08, 0), (.98, .13), (.98, -.13)]
    RD = [(Bac(eyes=False), x - .12, z_) for x, z_ in pts + arw]
    FS_ = [Fish(m, m2, napkin=i % 2 == 0) for i, (m, m2) in enumerate(((S0.TOM(), MUST()), (MUST(), OLIV()), (OLIV(), S0.TOM()), (PETR(), MUST())))]
    for i, f in enumerate(FS_):
        if i % 2:
            tophat(f.E, .42, (-.10, 0, .27))
    li = K.light("POINT", (.75, 5.0, 2.4), 0, (.75, 1., .5), .3)
    z = Y0.ziad((-1.40, 4.35, 0))
    LA = K.empty("ldr", (-.62, 5.35, 0))
    LA.rotation_euler = (-.18, 0, 0)
    for q in (-1, 1):
        cyl(O.WOOD(1), LA, (q * .17, 0, 1.1), .022, 2.2)
    for i in range(8):
        cyl(O.WOOD(1), LA, (0, 0, .2 + .26 * i), .016, .34, (0, PI / 2, 0))
    keylight(.95, (0, 2.8, 1.4))

    def anim(t, lt, u):
        n_ = len(RD)
        on_ = 0
        for i, (c, x, z_) in enumerate(RD):
            on = seg(u, .08 + .36 * i / n_, .10 + .36 * i / n_)
            if u > .5 and i >= len(pts):
                on *= .35 + .65 * ((2.5 * t - .25 * (i - len(pts))) % 1 < .6)
            on_ += on / n_
            a = math.atan2(z_, x + .4) if i < 13 else 1.2
            c.put(t, (.75 + x, 5.84, 2.32 + z_ + .02 * math.sin(6 * t + i)), .36, (0, a + 1.2, 0), on, k=1.3)
        li.data.energy = 42 * on_
        for i, f in enumerate(FS_):
            k = ease(seg(u, .46 + .08 * i, .74 + .08 * i))
            f.put(t, (lerp(4.4 + .5 * i, 1.10 + .78 * i - .0, k), 4.75 - .12 * i, .62 + .10 * math.sin(2 * t + i) + .10 * (i % 2)), (0, .08 * math.sin(3 * t + i), .10), .62 + .06 * (i % 3), .25 * abs(math.sin(4 * t + i)), (.4, .5))
        zi(T, t, z, (.52, .28, 1.12, .3, .3), (lerp(.18, -.45, seg(u, .5, .62)), lerp(.12, -.22, seg(u, .5, .62)), lerp(1.30, 1.38, seg(u, .5, .62)), -.1, .4), 1, yaw=lerp(.75, .45, seg(u, .5, .6)), pitch=-.12, brows=.8, blink=lt - 2.7)
        dolly(u, (-.85, -.15, .75), (.45, -.75, 1.35), (-.10, 5, 1.45), (.45, 5, 1.32), 24, (.05, -.05))
        return {}
    return anim


def s_menu(S, T):
    """At the table: the fish in its napkin studies a menu as tall as itself; Burghi is the waiter, a cloth over his arm, a moustache, writes with a pencil longer than he; the fish turns the menu round: a picture of... Burghi looks at it, looks at the kitchen door, swallows."""
    P.air("deep48", 1.2)
    room(4, y=7.5)
    tablet(.62, 3.85, 1.15)
    F_ = Fish()
    b = insp(cap=False, bag=False)
    H_ = bpy.data.objects["b_head"]
    for q in (-1, 1):
        K.tube("mst", [(q * .02, -.275, -.085), (q * .10, -.27, -.075), (q * .18, -.24, -.045), (q * .21, -.225, -.005)], .020, LEATHER(), H_, [1.2, 1.2, .8, .3])
    hb(INK(), bpy.data.objects["b_body"], (0, -.262, .16), (.075, .015, .035), bevel=.012)
    MN = K.empty("mnu", (0, 0, 0))
    hb(LEATHER(), MN, (0, 0, 0), (.30, .015, .44), bevel=.015)
    hb(IVOR(), MN, (0, .018, 0), (.27, .004, .41), bevel=0)
    hb(IVOR(), MN, (0, -.018, 0), (.27, .004, .41), bevel=0)
    PC = K.empty("pic", (0, -.030, .02), MN)
    ball(LUM(.8), PC, (0, 0, 0), (.075, .008, .15))
    for q in (-1, 1):
        ball(INK(), PC, (q * .028, -.008, .05), (.012, .004, .018))
    ring(S0.TOM(), PC, (0, 0, 0), .22, .012, (PI / 2, 0, 0))
    CN = K.empty("cnd", (.62, 3.85, .69))
    cyl(BRAS(), CN, (.18, .10, .02), .06, .03)
    c_ = Bac(CN)
    DH = K.empty("clo", (0, 0, 0))
    hb(CREAM(), DH, (0, 0, -.14), (.09, .012, .17), bevel=.005)
    PL = K.empty("pen", (0, 0, 0))
    cyl(MUST(), PL, (0, 0, .28), .020, .56)
    K.prim("cone", "pen", INK(), PL, loc=(0, 0, -.02), rot=(PI, 0, 0), radius1=.020, radius2=.002, depth=.06, vertices=16)
    keylight(1.1, (0, 2.8, 1.4))

    def anim(t, lt, u):
        tn = ease(seg(u, .46, .60))
        F_.put(t, (1.38, 4.05, .98 + .04 * math.sin(2 * t)), (0, .04 * math.sin(2 * t), .12), .95, .20 * abs(math.sin(3 * t)) * (u > .4), (.3, lerp(-.4, .3, tn)))
        MN.location = (.66 - .10 * tn, 3.55, 1.20 + .02 * math.sin(3 * t))
        MN.rotation_euler = (.10, 0, .35 + PI * (1 - tn))
        c_.put(t, (.18, .10, .13), .55, (0, 0, 0), .8 + .2 * math.sin(9 * t), (0, 0), .8)
        lk = seg(u, .66, .74) * (1 - seg(u, .82, .88))
        w = math.sin(16 * t) * (u < .46)
        bu(T, t, lt, b, -.68, 3.80, .45, look=(lerp(.7, -.8, lk), lerp(.1 - .5 * (u < .46), .1, tn)), wide=lerp(.85, 1.7, tn), brow=lerp(.2, 1.3, tn), tilt=-.10 * (1 - tn) + .08 * math.sin(20 * t) * seg(u, .88, .9), nod=.06, arms=(1.75, 2.15 + .05 * w), blink=lt - 1.1)
        DH.location, DH.rotation_euler = (-1.18, 3.50, .92), (.0, .05 * math.sin(2 * t), .4)
        PL.location, PL.rotation_euler = (-.16 + .02 * w, 3.36, 1.02), (-.35, .45 + .08 * w, 0)
        dolly(u, (.55, -.25, 1.55), (-.30, .10, 1.35), (.25, 3.9, 1.02), (.18, 3.9, 1.12), 26, (.05, -.05))
        return {}
    return anim


def s_gulp(S, T):
    """The little hostess comes out of her door on the plate, bows, says welcome... the fish bends over, one gulp: the plate is empty and turns; through the belly of the fish a lamp shines; it pats its mouth with the napkin; a small hiccup of light."""
    P.air("deep48", 1.05)
    tb = tablet(0, 3.9, 1.7)
    plate(None, (0, 3.75, 1.00))
    for q in (-1, 1):
        hb(STEEL(), None, (q * .42, 3.70, 1.012), (.012, .15, .004), bevel=0)
        hb(STEEL(), None, (q * .42, 3.88, 1.012), (.030, .05, .004), bevel=.004)
    M_ = Bac()
    ap = K.mesh("apr", [(-.085, -.105, .20), (.085, -.105, .20), (.10, -.112, .03), (-.10, -.112, .03)], [(0, 1, 2, 3)], CREAM(), M_.E)
    F_ = Fish()
    BL = ball(K.pbr("w_bly", (.72, .80, .30), .4, emit=(.72, 1., .44), es=0., alpha=.75), F_.E, (-.02, -.10, -.06), (.24, .145, .19))
    be = BL.active_material.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    li = K.light("POINT", (0, 3.0, 1.4), 0, (.75, 1., .5), .2)
    SPK = specks(60, .016, 1., seed=22)
    for i in range(7):
        ball((OLIV(), PETR())[i % 2], None, (-3.6 + 1.2 * i, 8.0, .3), (.9, .5, .8 + .4 * (i % 3)))
    keylight(1.1, (0, 2.8, 1.5))
    assert tb and ap

    def anim(t, lt, u):
        cm = ease(seg(u, .0, .14))
        bw = math.sin(PI * seg(u, .16, .32))
        dv = ease(seg(u, .36, .46)) * (1 - ease(seg(u, .50, .62)))
        eat = u > .465
        M_.put(t, (0, 3.75, 1.10 + .06 * abs(math.sin(9 * t)) * (cm < 1)), 1.35 * cm if not eat else .001, (.45 * bw, .10 * math.sin(5 * t), 0), .8, (.2, .1), 1.0 + .8 * seg(u, .36, .42), .8 * (.16 < u < .36) * abs(math.sin(9 * t)), .9 + .5 * seg(u, .36, .4))
        hc = math.exp(-((u - .84) / .02) ** 2)
        F_.put(t, (lerp(lerp(1.45, .62, dv), .75, seg(u, .62, .7)), 3.95, lerp(1.85, 1.38, dv) + .05 * math.sin(2 * t) + .12 * hc), (0, lerp(.10, -.55, dv), .15), 1.25 * (1 + .04 * hc), max(.95 * seg(u, .33, .40) * (1 - seg(u, .46, .49)), .7 * hc), (0, lerp(.0, -.7, seg(u, .30, .40) * (1 - seg(u, .5, .6)))))
        gl = seg(u, .50, .58) * (.75 + .25 * math.sin(6 * t)) + .8 * hc
        be.default_value = 1.0 * gl
        li.location, li.data.energy = (.7, 3.1, 1.75), 10 * gl
        for i, (o, p, q, h) in enumerate(SPK):
            if i < 14:
                e = (u - .84) / .14 - .1 * p
                o.location = (.25 - .8 * e, 3.7 + .2 * q, 1.75 + .5 * h * e + .2 * e) if 0 < e < 1 else (0, 0, -9)
                o.scale = (.03 * (1 - e),) * 3 if 0 < e < 1 else (.001,) * 3
            else:
                o.location = (8 * (p - .5), 4.6 + 4 * q, 3.8 * h + .1 * math.sin(t + i))
        dolly(u, (-.65, .35, 1.75), (.25, -.15, 1.65), (.10, 3.9, 1.32), (.25, 3.9, 1.52), 27, (-.05, .05))
        return {}
    return anim


def s_owner(S, T):
    """Burghi in the cook's hat over his moustache behind the glass counter, understands: he shuts blind after blind, turns the sign on the door, builds a wall of pans; through the last gap a fish eye as big as he is looks in, friendly."""
    P.air("room48", .95)
    room(4, y=7.0)
    hb(S0.TOM(), None, (0, 4.6, .45), (2.6, .28, .45), bevel=.03)
    hb(O.WOOD(1), None, (0, 4.6, .92), (2.75, .36, .03), bevel=.015)
    b = insp(cap=False, bag=False)
    H_ = bpy.data.objects["b_head"]
    V.lathe("cok", [(.235, 0), (.245, .16), (.0, .16)], CREAM(), H_, n=60).location = (0, .02, .22)
    for i in range(7):
        a = 2 * PI * i / 7
        ball(CREAM(), H_, (.15 * math.cos(a), .02 + .15 * math.sin(a), .43), .125)
    ball(CREAM(), H_, (0, .02, .48), .14)
    PA = []
    for i in range(12):
        E = K.empty("pan", (0, 0, -9))
        V.lathe("pan", [(0, 0), (.17, 0), (.21, .13), (.195, .13), (.16, .015), (0, .015)], (STEEL(), BRAS(), PETR())[i % 3], E, n=40)
        hb(INK(), E, (.36, 0, .10), (.16, .022, .012), bevel=.008)
        PA.append((E, -1.35 + .54 * (i % 6) + .13 * (i // 6), .96 + .15 * (i // 6)))
    EY = K.empty("bye", (1.75, 6.5, 1.75))
    cyl(INK(), EY, (0, .35, 0), .86, .02, (PI / 2, 0, 0))
    ring(BRAS(), EY, (0, .28, 0), .86, .07, (PI / 2, 0, 0))
    ball(S0.TOM(), EY, (0, .42, 0), (.80, .10, .80))
    ball(CREAM(), EY, (0, .30, 0), (.56, .10, .60))
    PU = ball(INK(), EY, (0, .20, 0), (.24, .05, .30))
    GL_ = ball(CREAM(), EY, (0, .16, 0), (.06, .02, .07))
    BD = K.mesh("bld", np.zeros((2 * 24, 3)), OK.grid(2, 24), MUST(), None)
    keylight(1.15, (0, 2.8, 1.4))

    def anim(t, lt, u):
        for i, (E, x, z_) in enumerate(PA):
            f = seg(u, .06 + .045 * i, .12 + .045 * i)
            E.location = (x, 4.40, z_ + 1.2 * (1 - f) ** 2) if f > 0 else (0, 0, -9)
            E.rotation_euler = (0, .06 * math.sin(30 * t) * (0 < f < 1), .5 * (i % 3 - 1) - .6)
        d = seg(u, .14, .34) - 1.0 * ease(seg(u, .62, .72))
        zz = lerp(2.72, .84, max(0, d))
        A.put(BD, np.array([(1.75 + s * .92, 6.42 + .02 * (j % 2), lerp(2.75, zz, j / 23)) for j in range(24) for s in (-1, 1)]))
        k = seg(u, .66, .76)
        PU.location = (-.22 * k - .03 * math.sin(3 * t), .20, -.14 * k)
        GL_.location = (PU.location.x - .08, .15, PU.location.z + .12)
        w = math.sin(15 * t) * (u < .62)
        tn = ease(seg(u, .72, .80))
        bu(T, t, lt, b, lerp(-.9 + 1.2 * seg(u, .05, .6), .25, 0), 5.15, lerp(.15 * w, .85, tn), z=.12, look=(.5 * w if tn < .5 else .6, lerp(-.4, .5, tn)), wide=lerp(1.2, 1.9, tn), brow=lerp(.7, 1.4, tn), tilt=.07 * w, nod=.05, arms=(2.3 + .35 * w, 2.3 - .35 * w), blink=lt - 9)
        dolly(u, (-.65, .05, 1.35), (.35, -.35, 1.60), (.05, 5, 1.30), (.35, 5, 1.42), 25, (.05, -.05))
        return {}
    return anim


def s_belly(S, T):
    """In the belly of the fish: not a dark cave but a cosy flat: ribs as arches, sofa, reading lamp, a full table; the hostess in slippers has put her feet up and shines; Ziad has come to tea and drinks out of a tiny cup."""
    P.air("room48", 1.0)
    n, m = 70, 26
    a, f = np.meshgrid(np.linspace(-.35, PI + .35, n), np.linspace(-1, 1, m))
    SK = K.mesh("bly", np.stack([4.4 * f, 5.4 + 3.0 * np.cos(a), .4 + 3.0 * np.sin(a)], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("w_bel", (.40, .13, .050), .55, bump=.5, bscale=2.5, sss=.2, col2=(.50, .20, .075), cscale=2), None)
    for i in range(6):
        x = -3.5 + 1.4 * i
        K.tube("rib", [(x + .10 * math.sin(3 * q), 5.35 + 2.75 * math.cos(q), .4 + 2.75 * math.sin(q)) for q in np.linspace(-.1, PI + .1, 40)], .075, IVOR(), None)
    hb(MUST(), None, (.3, 4.6, .0), (2.1, 1.0, .02), bevel=.01)
    for q in (-1, 1):
        hb(S0.TOM(), None, (.3 + q * 1.85, 4.6, .012), (.05, 1.0, .015), bevel=0)
    SF = K.empty("sof", (1.0, 5.1, 0))
    hb(OLIV(), SF, (0, 0, .28), (.85, .36, .20), bevel=.08)
    hb(OLIV(), SF, (0, .34, .68), (.85, .12, .40), bevel=.09)
    for q in (-1, 1):
        hb(OLIV(), SF, (q * .86, -.02, .46), (.13, .36, .30), bevel=.08)
    hb(S0.TOM(), SF, (-.45, .16, .64), (.20, .07, .18), (.2, .3, 0), bevel=.06)
    LP = K.empty("flp", (2.35, 5.3, 0))
    cyl(BRAS(), LP, (0, 0, .75), .018, 1.5)
    cyl(BRAS(), LP, (0, 0, .02), .18, .03)
    V.lathe("flp", [(.27, 1.35), (.15, 1.72)], K.pbr("w_lps", (.80, .56, .20), .6, emit=(1, .70, .28), es=.8), LP, n=50)
    K.light("POINT", (2.35, 5.05, 1.35), 40, (1, .74, .40), .15)
    tablet(.05, 4.35, .82)
    for i in range(4):
        ball((HONEY(), S0.TOM(), OLIV(), MUST())[i], None, (.05 + .20 * math.cos(1.7 * i), 4.35 + .16 * math.sin(1.7 * i), .54), (.075, .075, .055))
    hb(O.WOOD(0), None, (-1.25, 6.9, 1.35), (.42, .04, .32), bevel=.02)
    hb(PETR(), None, (-1.25, 6.85, 1.35), (.36, .01, .26), bevel=0)
    ball(LUM(.9), None, (-1.25, 6.84, 1.33), (.09, .01, .17))
    M_ = Bac()
    for q in (-1, 1):
        ball(S0.TOM(), M_.E, (q * .07, -.06, .0), (.055, .085, .040))
    C2 = [Bac() for _ in range(3)]
    li = K.light("POINT", (.9, 4.3, 1.1), 12, (.75, 1., .5), .2)
    z = Y0.ziad((-.95, 4.35, 0))
    CU = K.empty("cup", (0, 0, 0))
    V.lathe("cup", [(0, 0), (.035, 0), (.055, .075), (.048, .075), (.030, .01), (0, .01)], CREAM(), CU, n=40)
    ring(S0.TOM(), CU, (0, 0, .055), .052, .005, (0, 0, 0))
    keylight(1.05, (0, 2.6, 1.4))
    assert SK and li

    def anim(t, lt, u):
        br = .02 * math.sin(1.6 * t)
        M_.put(t, (1.05, 4.86, .58 + .02 * math.sin(2 * t)), 1.35, (-.40, .10 * math.sin(2 * t), 0), .85 + .15 * math.sin(3 * t), (-.6, .3), .9, .6 * abs(math.sin(7 * t)) * (u > .4), .7)
        for i, c in enumerate(C2):
            c.put(t, ((1.55, .55, 1.65)[i], (4.95, 5.0, 4.2)[i], (.55, .60, .08)[i] + .08 * abs(math.sin(4 * t + 2 * i))), (.85, .75, .8)[i], (0, .2 * math.sin(4 * t + i), 0), .55 + .3 * math.sin(4 * t + i) ** 2, (-.4, .2), 1.0, .5 * abs(math.sin(5 * t + i)))
        sp = seg(u, .22, .32) * (1 - seg(u, .44, .52))
        zi(T, t, z, (lerp(.26, .10, sp), lerp(-.38, -.34, sp), lerp(1.12, 1.44, sp), .1, .2), (lerp(-.26, -.46, seg(u, .55, .65)), -.24, lerp(1.0, 1.26, seg(u, .55, .65)), -.1, .4), 1, yaw=.55, pitch=.02 - .10 * sp, brows=.8, blink=lt - 1.9)
        CU.location = Vector(z.location) + Vector((lerp(.27, .09, sp), lerp(-.44, -.38, sp), lerp(1.15, 1.44, sp)))
        CU.rotation_euler = (.5 * sp, 0, 0)
        dolly(u, (-.75, .35, 1.65), (.35, .15, 1.45), (.10, 4.7, .98 + br), (.30, 4.8, .95 + br), 25, (-.05, .05))
        return {}
    return anim


def s_never(S, T):
    """The bistro with boards nailed over the door; Burghi hangs the last nail in, throws hat, moustache and keys into the sea; behind his back the fishes queue again, this time in front of him: the first ties on its napkin."""
    P.air("deep48", 1.2)
    ground((.075, .10, .050), (.050, .085, .045), amp=.08, seed=9)
    HS = K.empty("bis", (-.95, 5.7, 0))
    hb(HONEY(), HS, (0, 0, .85), (1.15, .55, .85), bevel=.06)
    hb(S0.TOM(), HS, (0, -.62, 1.50), (1.12, .28, .025), (.38, 0, 0), bevel=.02)
    hb(PETR(), HS, (0, -.56, .58), (.36, .03, .58), bevel=.02)
    BD = [hb(O.WOOD(i % 2), HS, (0, -.62, .35 + .28 * i), (.52, .02, .065), (0, (.25, -.20, .16)[i], 0), bevel=.01) for i in range(3)]
    b = insp(bag=False)
    HM = K.empty("ham", (0, 0, 0))
    cyl(O.WOOD(1), HM, (0, 0, 0), .020, .40)
    hb(STEEL(), HM, (0, 0, .21), (.10, .045, .045), bevel=.012)
    HT = K.empty("cok", (0, 0, -9))
    V.lathe("cok", [(.235, 0), (.245, .16), (.0, .16)], CREAM(), HT, n=60)
    for i in range(7):
        ball(CREAM(), HT, (.15 * math.cos(.9 * i), .15 * math.sin(.9 * i), .21), .125)
    FS_ = [Fish(m, m2, napkin=i == 0) for i, (m, m2) in enumerate(((S0.TOM(), MUST()), (MUST(), OLIV()), (OLIV(), S0.TOM()), (PETR(), MUST()), (HONEY(), PETR())))]
    KN = [hb(STEEL(), FS_[0].E, (-.38, q * .22, -.22), (.008, .012, .13), (0, .3, 0), bevel=0) for q in (-1, 1)]
    SPK = specks(60, .013, .9, seed=24)
    keylight(1.15, (0, 2.8, 1.4))
    assert BD and KN

    def anim(t, lt, u):
        hm = u < .34
        w = abs(math.sin(8 * t)) if hm else 0
        th = seg(u, .36, .58)
        tn = ease(seg(u, .60, .70))
        bu(T, t, lt, b, -.55, 4.35, lerp(-.55 if hm else -.2, .55, tn), look=(lerp(-.5, .8, tn), .1), wide=lerp(.9, 1.8, tn), brow=lerp(-.8, 1.4, tn), tilt=.06 * w - .10 * tn, nod=.05, arms=(lerp(2.2 + .4 * w, 2.0, tn), lerp(1.8 + 1.0 * math.sin(PI * th), 2.4, tn)), blink=lt - 1.6)
        HM.location = (-1.02, 4.32 + .45 * w, 1.10 + .30 * (1 - w)) if hm else (-1.05, 4.0, .06)
        HM.rotation_euler = (-1.2 * w, .2, 0) if hm else (0, PI / 2, .5)
        HT.location = (.0 + 2.6 * th, 4.2, 1.3 + 1.7 * th - 1.3 * th * th) if 0 < th < 1 else (0, 0, -9)
        HT.rotation_euler = (4 * th, 5 * th, 0)
        for i, f in enumerate(FS_):
            k = ease(seg(u, .30 + .05 * i, .62 + .05 * i))
            f.put(t, (lerp(4.6 + .6 * i, .72 + .74 * i, k), 4.55 + .16 * i, .88 + .08 * math.sin(2 * t + i) + .05 * i), (0, .06 * math.sin(3 * t + i), .12), .66 + .05 * (i % 2), (.75 * abs(math.sin(5 * t)) if i == 0 and u > .7 else .1), (.2, .2))
        for i, (o, p, q, h) in enumerate(SPK):
            o.location = (9 * (p - .5), 5 + 6 * q, 4 * h + .1 * math.sin(t + i))
        dolly(u, (-.65, -.15, 1.35), (.55, -.55, 1.25), (-.55, 4.8, 1.05), (.45, 4.8, 1.05), 24, (.05, -.05))
        return {}
    return anim
