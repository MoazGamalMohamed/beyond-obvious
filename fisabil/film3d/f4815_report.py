"""FILM 48, scene 15: the inspector's report.

Lines: 0 B I have written the report! the culprit... bacteria! the reason... a party! | 1 Z and where is the evidence? | 2 B an empty bucket... and a smile! | 3 Z and you... if you see a sea that shines... write down the hour and the place! | 4 B for a scientist may look for your log book... in a hundred years! | 5 Z well done, Mr inspector! | 6 B Ziad... why is this crow looking at me? | 7 Z what did you do to it?! follow us... in the next film a bird that never forgets your face! | 8 B I took its nut! just once!"""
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
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_report)), dict(t0=w(1) - .3, f=live(s_evidence)), dict(t0=w(2) - .3, f=live(s_smile)), dict(t0=w(3) - .3, f=live(s_you)),
            dict(t0=w(4) - .3, f=live(s_century)), dict(t0=w(5) - .3, f=live(s_medal)), dict(t0=w(6) - .3, f=live(s_crow)), dict(t0=w(7) - .3, f=live(s_never)),
            dict(t0=w(8) - .3, f=live(s_nut))]


def crowp():
    """The crow of the next film."""
    return Crow()


def s_report(S, T):
    """The report is a parade: Burghi rides on a type writer as large as a car, hops from key to key; the paper comes out of it as a sail; on it a rod with a party hat behind bars, stamped; the bell rings, the carriage throws him back."""
    P.air("room48", 1.1)
    room(1)
    TW = K.empty("tpw", (.10, 5.0, 0))
    hb(S0.TOM(), TW, (0, .25, .42), (1.35, .55, .42), bevel=.12)
    hb(S0.TOM(), TW, (0, -.35, .16), (1.35, .40, .16), bevel=.08)
    KY = []
    for j in range(3):
        for i in range(8):
            E = K.empty("key", (-1.02 + .29 * i + .07 * j, -.62 + .23 * j, .36 + .13 * j), TW)
            cyl(CREAM(), E, (0, 0, .05), .105, .035)
            ring(BRAS(), E, (0, 0, .05), .108, .012, (0, 0, 0))
            cyl(STEEL(), E, (0, 0, -.05), .018, .18)
            KY.append(E)
    CA = K.empty("car", (0, .35, 1.02), TW)
    cyl(INK(), CA, (0, 0, 0), .13, 2.7, (0, PI / 2, 0))
    for q in (-1, 1):
        cyl(BRAS(), CA, (q * 1.42, 0, 0), .16, .10, (0, PI / 2, 0))
    BE = ball(BRAS(), TW, (1.18, -.05, .92), (.13, .13, .10))
    PG = K.empty("ppg", (0, -.02, .10), CA)
    hb(IVOR(), PG, (0, .10, .72), (.72, .010, .78), bevel=0)
    for i in range(5):
        hb(INK(), PG, (-.15 * (i % 2), .085, 1.36 - .09 * i), (.50 - .15 * (i % 2), .003, .012), bevel=0)
    ball(OLIV(), PG, (0, .085, .52), (.13, .006, .23))
    for q in (-1, 1):
        ball(CREAM(), PG, (q * .05, .078, .60), (.035, .005, .045))
        ball(INK(), PG, (q * .05, .073, .60), (.014, .004, .020))
    K.mesh("hat", [(-.10, .078, .72), (.10, .078, .72), (0, .078, .94)], [(0, 1, 2)], S0.TOM(), PG)
    for i in range(6):
        hb(INK(), PG, (-.30 + .12 * i, .068, .55), (.012, .003, .36), bevel=0)
    b = insp()
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        n = 9
        f = min(u, .72) / .72 * n
        i = min(int(f), n - 1)
        fr = f - i if u < .72 else 1.
        seq = [2, 11, 5, 14, 6, 10, 3, 13, 7, 15]
        p = [Vector(KY[j].location) + Vector((.10, 5.0, .08)) for j in seq]
        q = p[i].lerp(p[i + 1], ease(min(1, fr * 1.5)))
        hz = .32 * math.sin(PI * min(1, fr * 1.5)) if u < .72 else 0
        back = ease(seg(u, .76, .84))
        bx = lerp(q.x, -1.0, back)
        for j, E in enumerate(KY):
            z0 = .36 + .13 * (j // 8)
            E.location.z = z0 - (.06 if j in (seq[i + (fr > .66)], ) and hz < .03 else 0)
        CA.location.x = lerp(.45, -.45, min(1, u / .72)) + .90 * back
        PG.scale = (1, 1, lerp(.35, 1, ease(min(1, u / .70))))
        BE.scale = (.13 * (1 + .12 * math.sin(60 * t) * (.73 < u < .84)),) * 3
        w = math.sin(14 * t) * (u < .72)
        bu(T, t, lt, b, bx, q.y - .10, .10 * w, z=q.z + hz + .03, look=(.2, -.5 * (u < .72)), wide=1.3, brow=.6 + .6 * back, tilt=.08 * w - .25 * math.sin(PI * back), arms=(2.3 + .4 * w, lerp(2.3 - .4 * w, 2.95, seg(u, .84, .90))), blink=lt - 2)
        dolly(u, (.65, -.65, 1.95), (-.45, -.95, 1.55), (.12, 4.8, 1.28), (.05, 4.8, 1.36), 23, (-.05, .05))
        return {}
    return anim


def s_evidence(S, T):
    """The court of the sea: a crab as judge with a hammer, seven sailors' caps as jury; Ziad as counsel strides in front of the empty table for the evidence: a velvet cushion, a glass bell: nothing under it; he lifts the bell, looks through it."""
    P.air("room48", 1.05)
    room(0)
    hb(O.WOOD(0), None, (1.45, 5.9, .75), (1.0, .35, .75), bevel=.04)
    hb(O.WOOD(1), None, (1.45, 5.85, 1.52), (1.1, .42, .035), bevel=.015)
    CR = K.empty("crb", (1.45, 5.8, 1.56))
    ball(S0.TOM(), CR, (0, 0, .20), (.36, .24, .21))
    ce = Eyes(CR, (0, -.14, .47), .70)
    for q in (-1, 1):
        for j in range(3):
            K.tube("crl", [(q * .28, -.05 + .08 * j, .16), (q * (.46 + .04 * j), -.05 + .08 * j, .22), (q * (.52 + .05 * j), -.06 + .09 * j, .0)], .022, S0.TOM(), CR)
    CL = [K.empty("crc", (q * .40, -.16, .24), CR) for q in (-1, 1)]
    for c in CL:
        ball(S0.TOM(), c, (0, -.03, .12), (.12, .08, .15))
    HA = K.empty("ham", (0, -.10, .14), CL[1])
    cyl(O.WOOD(1), HA, (0, -.12, 0), .016, .34, (PI / 2, 0, 0))
    cyl(O.WOOD(0), HA, (0, -.30, 0), .07, .20)
    CK = K.empty("ctb", (-.10, 4.35, 0))
    cyl(O.WOOD(0), CK, (0, 0, .42), .07, .84)
    cyl(O.WOOD(0), CK, (0, 0, .03), .28, .06)
    cyl(O.WOOD(1), CK, (0, 0, .86), .40, .05)
    hb(PETR(), CK, (0, 0, .94), (.27, .22, .055), bevel=.05)
    for q in (-1, 1):
        for w_ in (-1, 1):
            ball(MUST(), CK, (q * .27, w_ * .22, .94), .035)
    BL = K.empty("bll", (-.10, 4.35, 1.0))
    V.lathe("bll", [(.24, 0), (.24, .26), (.18, .40), (0, .46)], K.pbr("w_gls", (.70, .82, .62), .04, alpha=.13, coat=1.), BL, n=60)
    ring(BRAS(), BL, (0, 0, .01), .245, .012, (0, 0, 0))
    ball(BRAS(), BL, (0, 0, .49), .035)
    z = Y0.ziad((-1.05, 4.1, 0))
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        k = ease(seg(u, .30, .48))
        BL.location = (lerp(-.10, -.42, k), lerp(4.35, 3.80, k), 1.0 + .34 * k)
        BL.rotation_euler = (0, .10 * math.sin(2 * t) * k, 0)
        ce.put((-.6, -.3), 1.0, blink=lt - 1.4, brow=-.6)
        kn = max(0, math.sin(2 * PI * seg(u, .62, .82) * 2)) if .62 < u < .82 else 0
        CL[1].rotation_euler = (-.9 * kn, 0, 0)
        CL[0].rotation_euler = (0, -.3 * math.sin(3 * t), 0)
        CR.location.z = 1.56 + .02 * math.sin(2 * t)
        zi(T, t, z, (lerp(.46, .62, k), lerp(-.10, -.32, k), lerp(1.22, 1.32, k), .1, .2), (lerp(-.28, -.50, seg(u, .6, .7)), -.20, lerp(1.0, 1.24, seg(u, .6, .7)), -.1, .5), 1, yaw=.80, pitch=.04, brows=.4 + .6 * k, blink=lt - 1.2)
        dolly(u, (-.65, -.15, 1.55), (.45, -.35, 1.75), (.10, 4.8, 1.32), (.20, 4.8, 1.36), 23, (.05, -.05))
        return {}
    return anim


def s_smile(S, T):
    """Burghi puts the empty bucket on the scales of evidence and, on the other pan, his smile: a cheese-moon grin carved out of brass that he takes off his face; it outweighs the bucket; the bucket flies up and lands on his head."""
    P.air("tent46", .95)
    hb(O.WOOD(1), None, (0, 4.6, .10), (3.2, 1.1, .10), bevel=.03)
    for i in range(44):
        cyl(S0.TOM(), None, (-6.7 + .31 * i, 6.4 + .06 * (i % 2), 2.0), .17, 4.4)
    SC = K.empty("scl", (.55, 4.6, .20))
    V.lathe("scl", [(0, 0), (.30, 0), (.28, .06), (.07, .12), (.05, 1.2), (.09, 1.30), (0, 1.36)], BRAS(), SC, n=60)
    BM = K.empty("scb", (0, 0, 1.25), SC)
    K.tube("scb", [(-.80, 0, 0), (-.4, 0, .07), (0, 0, .10), (.4, 0, .07), (.80, 0, 0)], .030, BRAS(), BM)
    PN = []
    for q in (-1, 1):
        E = K.empty("spn", (q * .80, 0, 0), BM)
        V.lathe("spn", [(0, -.62), (.24, -.58), (.30, -.50), (.28, -.50), (.22, -.56), (0, -.595)], BRAS(), E, n=50)
        for a in (0, 2.1, 4.2):
            K.tube("spn", [(0, 0, 0), (.29 * math.cos(a), .29 * math.sin(a), -.50)], .007, BRAS(), E)
        PN.append(E)
    BK = Bucket(n=1)
    GR_ = K.empty("grn", (0, 0, 0))
    K.tube("grn", [(.22 * math.cos(q), 0, -.16 * math.sin(q)) for q in np.linspace(.0, PI, 22)], .040, IVOR(), GR_, [.3] + [1] * 20 + [.3])
    K.tube("grn", [(.22 * math.cos(q), .015, -.13 * math.sin(q) + .01) for q in np.linspace(.0, PI, 22)], .034, S0.TOM(), GR_, [.3] + [1] * 20 + [.3])
    b = insp()
    ST = [ball(LUM(1.6), None, (0, 0, -9), .02) for _ in range(26)]
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        g = ease(seg(u, .44, .56))
        tl = -.20 * seg(u, .16, .24) + .46 * seg(u, .57, .63) - .06 * math.sin(20 * t) * math.exp(-8 * max(0, u - .60)) * (u > .6)
        BM.rotation_euler = (0, tl, 0)
        for E in PN:
            E.rotation_euler = (0, -tl, 0)
        L_ = Vector((.55 - .80 * math.cos(tl), 4.6, 1.45 + .80 * math.sin(tl)))
        R_ = Vector((.55 + .80 * math.cos(tl), 4.6, 1.45 - .80 * math.sin(tl)))
        hd = Vector((-1.02, 4.25, .20))
        pan = L_ + Vector((0, 0, -.58))
        e = seg(u, .60, .76)
        if u < .16:
            BK.put(t, tuple(Vector((-.62, 3.95, 1.25)).lerp(pan, ease(u / .16))), 0)
        elif u < .60:
            BK.put(t, tuple(pan), 0)
        else:
            q = pan.lerp(hd + Vector((0, 0, 1.72)), e) + Vector((0, 0, 1.2 * math.sin(PI * e)))
            BK.put(t, tuple(q), 0)
            BK.E.rotation_euler = (0, -PI * ease(e), 0)
        GR_.location = Vector((-1.0, 3.92, 1.32)).lerp(R_ + Vector((0, -.05, -.34)), g) + Vector((0, 0, .45 * math.sin(PI * g)))
        GR_.scale = (1 + .35 * g,) * 3 if u > .40 else (.001,) * 3
        dn = seg(u, .75, .78)
        w = math.sin(8 * t)
        bu(T, t, lt, b, hd.x, hd.y, .45, z=hd.z - .04 * math.exp(-12 * max(0, u - .76)) * (u > .76), look=(.6, .0 + .7 * seg(u, .60, .66) * (1 - dn)), wide=1.1 + .4 * dn, brow=.9, tilt=.05 * w * (1 - dn), nod=.03, arms=(lerp(2.2, 1.6, dn), lerp(1.8 + .3 * w, 1.5, dn)), blink=lt - 1.2)
        for i, o in enumerate(ST):
            q = 2.4 * i
            f = (u - .60) * 5 - .4 * ((i * .37) % 1)
            o.location = tuple(R_ + Vector((.75 * f * math.cos(q), -.1, -.35 + .75 * f * math.sin(q)))) if 0 < f < 1 else (0, 0, -9)
            o.scale = (.024 * (1 - f),) * 3 if 0 < f < 1 else (.001,) * 3
        dolly(u, (.55, -.25, 1.55), (-.35, -.65, 1.75), (.0, 4.6, 1.22), (.0, 4.6, 1.38), 22, (.05, -.05))
        return {}
    return anim


def s_you(S, T):
    """To you: Ziad stands on a small bridge deck; round him the glowing sea of the night; he holds out an open log book to the viewer, a clock and a globe rise beside it: the hour, the place; the pencil hangs on a string, for you."""
    P.air("nite48", 1.05)
    stars(520, 151)
    Se = Milk(amp=.55, k=.42)
    hb(O.WOOD(1), None, (0, 4.2, .06), (1.9, .8, .06), bevel=.02)
    for x in (-1.8, -.6, .6, 1.8):
        cyl(BRAS(), None, (x, 4.92, .55), .022, 1.0)
    for h in (.6, 1.05):
        K.tube("rai", [(x, 4.92, h) for x in np.linspace(-1.9, 1.9, 8)], .026, O.WOOD(0), None)
    z = Y0.ziad((-.45, 4.2, .12))
    BO = K.empty("lbo", (0, 0, 0))
    for q in (-1, 1):
        hb(S0.TOM(), BO, (q * .135, .012, 0), (.14, .008, .185), (0, 0, .22 * q), bevel=.004)
        hb(IVOR(), BO, (q * .130, -.004, 0), (.125, .008, .170), (0, 0, .22 * q), bevel=.002)
        for i in range(6):
            hb(INK(), BO, (q * .130, -.016, .12 - .048 * i), (.095, .0015, .0022), (0, 0, .22 * q), bevel=0)
    CK = K.empty("clk", (0, 0, 0))
    cyl(MUST(), CK, (0, 0, 0), .24, .08, (PI / 2, 0, 0))
    cyl(IVOR(), CK, (0, -.045, 0), .205, .01, (PI / 2, 0, 0))
    ring(BRAS(), CK, (0, -.045, 0), .225, .022, (PI / 2, 0, 0))
    for i in range(12):
        a = PI * i / 6
        hb(INK(), CK, (.175 * math.cos(a), -.053, .175 * math.sin(a)), (.018, .002, .006), (0, -a, 0), bevel=0)
    HN = [K.empty("hnd", (0, -.060, 0), CK) for _ in range(2)]
    hb(INK(), HN[0], (0, 0, .055), (.010, .003, .060), bevel=0)
    hb(S0.TOM(), HN[1], (0, -.004, .075), (.007, .003, .085), bevel=0)
    for q in (-1, 1):
        ball(BRAS(), CK, (q * .14, 0, .25), .07)
    GE = K.empty("gle", (0, 0, 0))
    E_ = Earth(.26)
    E_.E.parent = GE
    PN = K.empty("pin", (0, 0, 0))
    ball(S0.TOM(), PN, (0, 0, .16), .055)
    K.prim("cone", "pin", STEEL(), PN, loc=(0, 0, .06), rot=(PI, 0, 0), radius1=.018, radius2=.002, depth=.13, vertices=16)
    PC = K.empty("pnc", (0, 0, 0))
    cyl(MUST(), PC, (0, 0, .09), .018, .20)
    K.prim("cone", "pnc", IVOR(), PC, loc=(0, 0, -.035), rot=(PI, 0, 0), radius1=.018, radius2=.002, depth=.05, vertices=16)
    ST = K.tube("str", [(0, 0, 0)] * 12, .005, IVOR(), None)
    ll = K.light("AREA", (.4, 2.5, -.1), 50, (.75, 1., .50), 3., tgt=(0, 4.1, 1.3))
    keylight(1.05, (0, 2.8, 1.4))
    assert ll

    def anim(t, lt, u):
        Se.put(t)
        o = ease(seg(u, .10, .24))
        h = Vector(z.location) + Vector((lerp(.35, .22, o), lerp(-.30, -.50, o), lerp(1.02, 1.05, o)))
        zi(T, t, z, (h.x - z.location.x, h.y - z.location.y, h.z - z.location.z, .1, .1), (lerp(-.28, -.42, seg(u, .3, .4)), -.26, lerp(1.0, 1.32, seg(u, .3, .4)), -.2, .5), 1, yaw=-.06, pitch=-.02, brows=.8, blink=lt - 2.4)
        BO.location, BO.rotation_euler = h + Vector((.10, -.06, .08)), (-.10, .06 * math.sin(1.3 * t), -.06)
        BO.scale = (1.15,) * 3
        c, g = ease(seg(u, .52, .62)), ease(seg(u, .68, .78))
        CK.location = (.72, 4.0, lerp(-1.0, 1.72, c) + .03 * math.sin(2 * t))
        CK.scale = (1.0 + .05 * math.sin(30 * t) * (.60 < u < .66),) * 3
        HN[0].rotation_euler, HN[1].rotation_euler = (0, .5 + .4 * t, 0), (0, 4.8 * t, 0)
        GE.location = (.86, 4.0, lerp(-1.0, 1.02, g) + .03 * math.sin(2 * t + 1))
        GE.rotation_euler = (0, 0, .8 * t)
        pn = seg(u, .80, .84)
        PN.location, PN.rotation_euler = (.80, 3.78, lerp(2.1, 1.10, pn ** 2) if g > .5 else -9), (.5, 0, 0)
        p0 = BO.location + Vector((.0, -.02, -.20))
        s = .16 * math.sin(2.2 * t)
        PC.location, PC.rotation_euler = p0 + Vector((s, -.03, -.34)), (0, -.5 * math.cos(2.2 * t), 0)
        A.pts(ST, [p0 + Vector((s * q * q, -.02 * q, -.16 * q)) for q in np.linspace(0, 1, 12)])
        dolly(ease(u), (.55, .15, 1.55), (-.25, .55, 1.45), (.05, 4.1, 1.22), (.12, 4.1, 1.30), lerp(25, 27, u), (-.04, .04))
        return {}
    return anim


def s_century(S, T):
    """A hundred years later: a museum: the log book lies under glass on a cushion like a crown; a queue of scientists with big lenses; an old, rusty Burghi with a cobweb and a stick guards it, proud."""
    P.air("room48", 1.0)
    room(0)
    PE = K.empty("ped", (.60, 4.6, 0))
    hb(STONE(), PE, (0, 0, .42), (.42, .34, .42), bevel=.03)
    hb(S0.TOM(), PE, (0, 0, .90), (.34, .27, .06), bevel=.05)
    BO = K.empty("lbo", (0, -.04, 1.03), PE)
    BO.rotation_euler = (-.9, 0, 0)
    for q in (-1, 1):
        hb(LEATHER(), BO, (q * .135, .012, 0), (.14, .008, .185), (0, 0, .22 * q), bevel=.004)
        hb(IVOR(), BO, (q * .130, -.004, 0), (.125, .008, .170), (0, 0, .22 * q), bevel=.002)
        for i in range(6):
            hb(INK(), BO, (q * .130, -.016, .12 - .048 * i), (.095, .0015, .0022), (0, 0, .22 * q), bevel=0)
    hb(K.pbr("w_gls", (.70, .82, .62), .04, alpha=.09, coat=1.), PE, (0, 0, 1.24), (.41, .33, .40), bevel=.01)
    for q in (-1, 1):
        cyl(BRAS(), None, (.60 + q * .85, 3.95, .42), .025, .84)
        ball(BRAS(), None, (.60 + q * .85, 3.95, .87), .05)
    K.tube("rop", [(.60 + .85 * q, 3.95, .80 - .22 * (1 - q * q)) for q in np.linspace(-1, 1, 20)], .028, S0.TOM(), None)
    FK = [Z.folk(k_, (0, 0, 0)) for k_ in ("curator", "expert1", "lady")]
    MG = []
    for i in range(3):
        E = K.empty("mag", (0, 0, 0))
        ring(BRAS(), E, (0, 0, .30), .15, .014, (PI / 2, 0, 0))
        cyl(K.pbr("w_gls", (.70, .82, .62), .04, alpha=.13, coat=1.), E, (0, 0, .30), .145, .012, (PI / 2, 0, 0))
        cyl(O.WOOD(0), E, (0, 0, .05), .016, .24)
        MG.append(E)
    b = insp()
    KN = K.tube("stk", [(0, 0, 0), (0, 0, .75), (-.05, 0, .86), (-.14, 0, .84)], .022, O.WOOD(1), None)
    r = random.Random(9)
    for i in range(16):
        g_, c_ = r.uniform(0, 2 * PI), r.uniform(-.7, .7)
        ball(LEATHER(), bpy.data.objects["b_head"], (.235 * math.cos(g_) * math.cos(c_), .235 * math.sin(g_) * math.cos(c_), .20 * math.sin(c_)), (.035, .035, .025)) if math.sin(g_) > -.55 else None
    WB = [K.tube("web", [(0, 0, 0)] * 8, .004, IVOR(), None) for _ in range(5)]
    keylight(1.1, (0, 2.8, 1.5))

    def anim(t, lt, u):
        nd = seg(u, .55, .62) * (1 - seg(u, .74, .78))
        bu(T, t, lt, b, -.62, 4.35, .25, z=.05, look=(.4, .1), wide=.8, brow=.3, tilt=.06 * math.sin(1.5 * t), nod=.10 + .12 * nd, arms=(1.75 + .15 * math.sin(3 * t), 1.9), blink=lt - 2.5)
        KN.location = (-1.02, 3.98, .03)
        KN.rotation_euler = (0, .05 * math.sin(3 * t), 0)
        for i, o in enumerate(WB):
            a0 = Vector((-.92, 4.35, 1.10 + .12 * i))
            a1 = Vector((-1.75, 5.6, 1.4 + .22 * i))
            A.pts(o, [a0.lerp(a1, q) + Vector((0, 0, -.14 * math.sin(PI * q))) for q in np.linspace(0, 1, 8)])
        for i, f in enumerate(FK):
            j = seg(u, .04 + .06 * i, .30 + .06 * i)
            x, y = lerp(4.2, (1.30, 1.95, 2.60)[i], ease(j)), (5.25, 5.0, 5.45)[i]
            f.R.location = (x, y, .04 * abs(math.sin(9 * t + i)) * (0 < j < 1))
            f.R.rotation_euler = (0, 0, -.75)
            f.R.scale = (.92,) * 3
            f.pose(t, (-.6, -.4), 1.3, 1., .05 * math.sin(2 * t + i), .18, blink=lt - 1.5 - i)
            MG[i].location = (x - .42, y - .42, 1.12 + .04 * math.sin(3 * t + i))
            MG[i].rotation_euler = (.1, .2, -.5)
        dolly(u, (-.55, -.25, 1.65), (.55, -.45, 1.45), (.10, 4.7, 1.06), (.45, 4.7, 1.08), 23, (.05, -.05))
        return {}
    return anim


def s_medal(S, T):
    """The medal: Ziad hangs it round Burghi's neck: it is a light switch on a ribbon; Burghi clicks it: the whole sea behind them goes on, click: off, click: on; he is quite pale: was it me after all?"""
    P.air("nite48", 1.05)
    stars(480, 152)
    Se = Milk(amp=.5, k=.44)
    hb(O.WOOD(1), None, (0, 4.1, .06), (2.2, .8, .06), bevel=.02)
    for x in (-2.0, -.7, .7, 2.0):
        cyl(O.WOOD(0), None, (x, 3.4, .0), .07, 1.0)
    z = Y0.ziad((-.72, 4.15, .12))
    b = insp()
    MD = K.empty("mdl", (0, 0, 0))
    hb(BRAS(), MD, (0, 0, 0), (.105, .020, .13), bevel=.018)
    hb(CREAM(), MD, (0, -.020, 0), (.070, .008, .095), bevel=.008)
    TG_ = K.empty("tgl", (0, -.030, 0), MD)
    hb(S0.TOM(), TG_, (0, -.015, 0), (.024, .030, .040), bevel=.010)
    RB = [K.tube("rib", [(0, 0, 0)] * 8, .016, S0.TOM(), None) for _ in range(2)]
    ll = K.light("AREA", (.4, 2.5, -.1), 50, (.75, 1., .50), 3., tgt=(0, 4.1, 1.3))
    keylight(1.05, (0, 2.8, 1.4))

    def anim(t, lt, u):
        hg = ease(seg(u, .08, .30))
        c1, c2 = seg(u, .56, .58), seg(u, .72, .74)
        k = 1 - .93 * c1 + .93 * c2
        Se.put(t, k=k)
        ll.data.energy = 6 + 48 * k
        zz = .12
        bx = .42
        M0, M1 = Vector((.05, 3.62, 1.62)), Vector((bx - .02, 3.66, zz + .62))
        MD.location = M0.lerp(M1, hg)
        MD.rotation_euler = (.0, .12 * math.sin(5 * t) * (1 - .6 * hg), 0)
        TG_.rotation_euler = ((.45 if (c1 < .5 or c2 > .5) else -.45), 0, 0)
        for o, q in zip(RB, (-1, 1)):
            e = Vector((bx + q * .17, 3.95, zz + .98)) if hg > .5 else MD.location + Vector((q * .10, .05, .40))
            A.pts(o, [(MD.location + Vector((q * .03, .01, .12))).lerp(e, f) for f in np.linspace(0, 1, 8)])
        rl = ease(seg(u, .32, .42))
        zi(T, t, z, (lerp(lerp(.78, .92, hg), .34, rl), lerp(-.50, -.30, rl), lerp(lerp(1.72, 1.02, hg), 1.0, rl), .1, .2), (lerp(-.28, -.44, rl), -.24, lerp(1.0, 1.20, rl), -.1, .4), 1, yaw=.75, pitch=.04, brows=.7 + .5 * c1, blink=lt - 1.4)
        pr = seg(u, .50, .55) * (1 - seg(u, .80, .86))
        bu(T, t, lt, b, bx, 4.05, -.20, z=zz, look=(lerp(-.3, .5 * math.sin(4 * t), c1), lerp(.2, -.4, pr) + .5 * c2), wide=1.1 + .6 * c1, brow=lerp(.9, 1.4, c1), tilt=.05 * math.sin(3 * t), nod=.05 + .06 * pr, arms=(1.6, lerp(1.6, 2.2, pr)), blink=lt - 1.0)
        dolly(u, (.55, .05, 1.65), (-.35, -.25, 1.45), (-.05, 4.1, 1.18), (.05, 4.2, 1.18), lerp(25, 23, u), (-.05, .05))
        return {}
    return anim


def s_crow(S, T):
    """Morning on the jetty; a crow on a post stares at him; he moves left, its head follows; right, it follows; he hides behind his own bucket: when he looks out again there are three crows."""
    P.air("day48", 1.0)
    Se = Milk(amp=.5, k=.05)
    hb(O.WOOD(1), None, (0, 4.1, .06), (2.6, .8, .06), bevel=.02)
    for x in (-2.3, -.8, .75, 1.55, 2.3):
        cyl(O.WOOD(0), None, (x, 3.45 if x < 0 else 4.55, .30), .085, 1.2 if x < 0 else 1.4)
    C_ = [crowp() for _ in range(3)]
    b = insp()
    BK = Bucket(n=1)
    K.light("SUN", (3, 9, 6), 1.5, (1, .82, .54), .05, tgt=(0, 4, 0))
    keylight(1.05, (0, 2.8, 1.3))

    def anim(t, lt, u):
        Se.put(t, k=.05)
        x = lerp(-.55, -1.25, ease(seg(u, .14, .26))) if u < .34 else lerp(-1.25, -.35, ease(seg(u, .34, .48)))
        hi = ease(seg(u, .56, .62)) * (1 - ease(seg(u, .80, .86)))
        pk = seg(u, .86, .88)
        g = lambda cx: max(-1., min(1., (x - cx) * .9))
        for i, (c, (cx, cy, cz)) in enumerate(zip(C_, ((.75, 4.55, 1.0), (1.55, 4.55, 1.0), (.10, 4.86, .12)))):
            v = i == 0 or u > .66
            q = seg(u, .66, .72) if i else 1
            c.put(t, (cx + 2.2 * (1 - q), cy, cz + 1.8 * (1 - q)) if v else (0, 0, -9), -.75, 1.25, (g(cx) * .6, -.1), -1., 0., 0, .05, .10 * g(cx), .75)
            c.H.rotation_euler = (.05, .05 * math.sin(2 * t + i), -.55 * g(cx) + .35)
        BK.put(t, (x + .02, 3.45, lerp(.12, .95, hi)), 0)
        BK.E.scale = (1 + .55 * hi,) * 3
        bu(T, t, lt, b, x, 4.0, .35 * (1 - hi), z=.12 - .10 * hi, look=(.9 * (1 - hi) + .2 * hi, .2 + .1 * pk), wide=1.0 + .7 * pk, brow=lerp(.4, 1.5, pk), tilt=.10 * math.sin(3 * t) * (1 - hi), nod=.03, arms=(lerp(1.6, 2.0, hi) + .8 * pk, lerp(1.6, 2.0, hi) + .8 * pk), blink=lt - 1.1)
        dolly(u, (-.65, -.05, 1.45), (.45, -.25, 1.65), (.0, 4.3, 1.12), (.30, 4.4, 1.12), 23, (.05, -.05))
        return {}
    return anim


def s_never(S, T):
    """The archive of the crows: a whole wall of wanted pictures, all of Burghi: with hat, with beard, with false nose, as a flower pot; the crow marches along them with a pointer; Ziad with folded brows; the last frame is empty: a mirror: you."""
    P.air("room48", 1.05)
    hb(PETR(), None, (0, 6.4, 1.9), (4.6, .06, 1.9), bevel=0)
    hb(O.WOOD(1), None, (0, 5.0, -.03), (4.6, 2.6, .03), bevel=0)
    FR = []
    tl = K.pbr("w_brg", (.045, .30, .28), .4, coat=.4)
    for i in range(8):
        E = K.empty("wfr", (-2.05 + 1.05 * (i % 4), 6.30, 2.30 if i < 4 else 1.18))
        hb((MUST(), S0.TOM(), OLIV(), O.WOOD(0))[i % 4], E, (0, 0, 0), (.40, .025, .46), bevel=.015)
        hb(IVOR(), E, (0, -.026, 0), (.34, .006, .40), bevel=0)
        if i < 7:
            ball(tl, E, (0, -.045, .04), (.19, .03, .155))
            for q in (-1, 1):
                ball(CREAM(), E, (q * .075, -.075, .07), (.065, .012, .075))
                ball(INK(), E, (q * .075 + .02, -.088, .06), (.024, .006, .030))
                ball(S0.TOM(), E, (q * .20, -.04, .04), (.035, .02, .055))
            hb(INK(), E, (0, -.078, -.06), (.055, .006, .014), bevel=.004)
            ball(tl, E, (0, -.040, -.27), (.12, .025, .10))
        if i == 1:
            hb(INK(), E, (0, -.05, .19), (.20, .01, .015), bevel=0)
            hb(INK(), E, (0, -.05, .27), (.11, .01, .075), bevel=.01)
        if i == 2:
            for j in range(7):
                ball(LEATHER(), E, (-.13 + .043 * j, -.07, -.13 - .06 * math.sin(PI * j / 6)), (.045, .015, .06))
        if i == 3:
            ball(S0.TOM(), E, (0, -.10, .01), (.045, .02, .045))
        if i == 4:
            for j in range(8):
                a = PI * j / 4
                ball(MUST(), E, (.23 * math.cos(a), -.030, .04 + .20 * math.sin(a)), (.075, .012, .060), (0, -a, 0))
        if i == 5:
            for q in (-1, 1):
                ring(INK(), E, (q * .078, -.095, .07), .075, .010, (PI / 2, 0, 0))
        if i == 6:
            for q in (-1, 1):
                ball(IVOR(), E, (q * .09, -.030, .27), (.040, .012, .13), (0, .15 * q, 0))
        FR.append(E)
    hb(K.pbr("w_mir", (.62, .66, .52), .03, 1.), FR[7], (0, -.036, 0), (.33, .004, .39), bevel=0)
    C_ = crowp()
    PT = K.empty("ptr", (0, 0, 0))
    K.tube("ptr", [(0, 0, 0), (0, .5, .55)], .012, O.WOOD(0), PT)
    ball(S0.TOM(), PT, (0, .5, .55), .025)
    z = Y0.ziad((-1.55, 4.3, 0))
    spt = K.light("AREA", (0, 4.2, 3.4), 45, (1, .84, .55), .9, tgt=(0, 6.3, 1.8))
    keylight(1.1, (0, 2.8, 1.5))
    spt.visible_glossy = False

    def anim(t, lt, u):
        n = 5.
        f = min(u / .84, 1) * n
        i = min(int(f), 4)
        k = ease(seg(f - i, .55, 1.))
        P_ = [-.75, -.10, .45, .85, 1.15, 1.28]
        x = lerp(P_[i], P_[i + 1], k) if f < n else P_[5]
        mv = .55 < f - i < 1 and f < n
        C_.put(t, (x, 4.9, .0), -.5, 1.75, (-.3, .1), -1., 0., 1. if mv else 0, .04, .05, .8)
        PT.location = (x + .30, 4.95, .62)
        PT.rotation_euler = (.10 * math.sin(16 * t) * (not mv), 0, -.25)
        for j, E in enumerate(FR):
            hit = math.exp(-((u - (.04 + .115 * j)) / .035) ** 2)
            E.rotation_euler = (0, .07 * math.sin(26 * t) * hit, 0)
            E.location.y = 6.30 - .16 * hit
        p = ease(seg(u, .18, .28))
        q = ease(seg(u, .56, .64))
        zi(T, t, z, (lerp(.30, .42, p), -.28, lerp(1.0, 1.26, p) + .04 * math.sin(4 * t), .1, .4), (lerp(-.28, -.42, q), -.26, lerp(1.0, 1.26, q), -.1, .5), 1, yaw=lerp(.85, .15, q), pitch=-.04, brows=1.0, blink=lt - 2.0)
        dolly(ease(u), (-.75, -.35, 1.55), (.55, -.05, 1.65), (-.35, 5, 1.40), (.45, 5.2, 1.42), lerp(22, 24, u), (-.04, .04))
        return {}
    return anim


def s_nut(S, T):
    """Burghi confesses very low on his wheel: a walnut in his claw, offered like a ring; the crow looks at the nut, at him, at the nut; takes it; and out of the sky a rain of crows sets on him from head to wheel: a scarecrow in reverse."""
    P.air("day48", 1.05)
    ground((.24, .19, .070), (.17, .16, .055), amp=.05, seed=23)
    for i in range(7):
        x, y = -4.2 + 1.4 * i, 8.5 + .5 * (i % 3)
        cyl(LEATHER(), None, (x, y, .7), .10, 1.5)
        ball((OLIV(), GREEN())[i % 2], None, (x, y, 1.9), (.75, .6, .85))
    b = insp()
    NU = K.empty("nut", (0, 0, 0))
    ball(K.pbr("w_nut", (.34, .18, .07), .6, bump=1.2, bscale=16), NU, (0, 0, 0), (.075, .065, .085))
    ring(LEATHER(), NU, (0, 0, 0), .076, .008, (0, PI / 2, 0))
    C_ = [crowp() for _ in range(8)]
    SPT = [(-.62, 4.05, 1.10), (.02, 4.0, 1.60), (.38, 4.05, 1.10), (-.95, 3.75, .0), (-.45, 3.45, .0), (.25, 3.42, .0), (.62, 4.5, .0)]
    FE = [ball(K.pbr("w_crw", (.022, .040, .038), .35, coat=.4), None, (0, 0, -9), (.05, .012, .02)) for _ in range(20)]
    K.light("SUN", (3, 9, 6), 1.5, (1, .82, .54), .05, tgt=(0, 4, 0))
    keylight(1.05, (0, 2.8, 1.3))

    def anim(t, lt, u):
        tk = seg(u, .34, .40)
        ar = [seg(u, .48 + .055 * i, .58 + .055 * i) for i in range(7)]
        sh = sum(math.exp(-((u - .58 - .055 * i) / .015) ** 2) for i in range(7))
        zb = .03
        look = (.45, -.5) if u < .42 else (.3 * math.sin(5 * t), .75 * (1 - seg(u, .8, .9)))
        bu(T, t, lt, b, -.12, 4.05, lerp(.45, .0, seg(u, .42, .5)), z=zb - .02 * sh, look=look, wide=lerp(1.0, 1.7, seg(u, .44, .5)), brow=1.5, tilt=0, nod=lerp(.14, .02, seg(u, .42, .5)), arms=(lerp(1.85, 1.57, seg(u, .44, .5)), lerp(1.3, 1.57, seg(u, .44, .5))), blink=lt - 1.2)
        C_[0].put(t, (lerp(1.55, 1.10, ease(seg(u, .0, .12))), 3.85, .0), -1.15, 1.7, (-.4, .25 * math.sin(5 * t) * (u < .34)), -.9 + 1.2 * tk, .9 * tk, float(u < .12 or u > .5) * .7, -.05 + .18 * tk, 0, .85)
        n0, n1 = Vector((.42, 3.62, .80)), Vector((.78, 3.62, .58))
        NU.location = n0.lerp(n1, tk)
        NU.scale = (1.35,) * 3
        for i, (c, p, e) in enumerate(zip(C_[1:], SPT, ar)):
            s = Vector(((-1) ** i * 2.4, p[1] + .8, p[2] + 2.6))
            q = s.lerp(Vector(p), ease(e))
            c.put(t, tuple(q) if e > 0 else (0, 0, -9), (.35, -.1, -.45, .7, .3, -.3, -.6)[i], .95 if i < 3 else 1.15, (.2 * math.sin(2 * t + i), -.2), -.9, .8 * abs(math.sin(8 * t + 2 * i)) * (e >= 1), 0, 0, .12 * math.sin(3 * t + i), .8)
        for i, o in enumerate(FE):
            e = (u - .52) * 2.2 - .05 * i
            o.location = (1.6 * math.sin(2.4 * i) + .12 * math.sin(6 * t + i), 3.4 + .06 * i, 2.7 - 2.6 * e) if 0 < e < 1 else (0, 0, -9)
            o.rotation_euler = (.5 * math.sin(4 * t + i), .6 * math.sin(5 * t + 2 * i), i)
        dolly(ease(seg(u, .0, .55)), (.65, .35, 1.25), (-.15, -.55, 1.35), (.30, 4.0, .88), (.08, 4.0, 1.02), lerp(27, 23, seg(u, .3, .6)), (-.04, .04))
        return {}
    return anim
