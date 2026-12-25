"""FILM 49, scene 7: inside a crow's head.

Lines: 0 B how does all this fit into a small head? | 1 Z come, let us go in... and see! | 2 B what is this crowd?! there is no room for my wheel! | 3 Z these are the brain cells... small and packed very closely! | 4 B it is like being in a tin of sardines! | 5 Z there are many of them... as many as some monkeys have! | 6 B and where do they put my picture? | 7 Z there! in the room of the dangerous faces! | 8 B this is not the best picture of me!"""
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
SOURCES = [(3, 3, "Vanderbilt University"), (5, 5, "Vanderbilt University")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_measure)), dict(t0=w(1) - .3, f=live(s_door)), dict(t0=w(2) - .3, f=live(s_crowd)), dict(t0=w(3) - .3, f=live(s_boxes)),
            dict(t0=w(4) - .3, f=live(s_tin)), dict(t0=w(5) - .3, f=live(s_monkey)), dict(t0=w(6) - .3, f=live(s_post)), dict(t0=w(7) - .3, f=live(s_room)),
            dict(t0=w(8) - .3, f=live(s_photo))]


class Cell:
    """A brain cell of a crow: a honey-coloured ball with eyes, four short arms and a cap in one of three colours."""

    def __init__(self, n=0, s=1.):
        c = ((.80, .46, .10), (.66, .30, .08), (.30, .36, .12), (.10, .34, .28))[n % 4]
        m = K.pbr(f"n_cel{n % 4}", c, .35, coat=.5, sss=.3)
        self.n, self.s = n, s
        self.E = E = K.empty("cel", (0, 0, 0))
        ball(m, E, (0, 0, .16), (.135, .13, .145))
        self.a = []
        for q in (-1, 1):
            e = K.empty("cea", (q * .11, 0, .18), E)
            K.tube("cel", [(0, 0, 0), (q * .08, 0, -.02), (q * .12, -.02, .05)], .022, m, e, [1.2, 1, .8])
            self.a.append((q, e))
            ball(INK(), E, (q * .05, -.02, .02), (.045, .06, .025))
        self.e = Eyes(E, (0, -.118, .19), .34)

    def put(self, t, loc, rot=0., look=(0, 0), hop=0., brow=.2, wide=.8, arm=.3, tilt=0.):
        t_ = t + .61 * self.n
        self.E.location = Vector(loc) + Vector((0, 0, .07 * abs(math.sin(6 * t_)) * hop))
        self.E.rotation_euler, self.E.scale = (0, tilt + .05 * math.sin(2.3 * t_), rot), (self.s,) * 3
        for q, e in self.a:
            e.rotation_euler = (0, -q * (arm + .3 * math.sin(5 * t_ + q)), 0)
        self.e.put(look, wide, blink=t_, brow=brow)


def s_measure(S, T):
    """Burghi measures: a tape round the head of a patient crow, then a tea cup over it, then his own head beside it; he puts a wardrobe trunk, a school bag, a gramophone against the small head: how?"""
    P.air("room49", 1.1)
    room(1)
    hb(O.WOOD(1), None, (0, 4.6, .70), (1.9, .50, .04), bevel=.02)
    for x in (-1.75, 1.75):
        hb(O.WOOD(0), None, (x, 4.6, .34), (.05, .44, .34), bevel=.01)
    C_ = Crow(0)
    CU = V.lathe("cup", [(.19, 0), (.20, .02), (.17, .20), (.06, .30), (0, .31)], IVOR(), None, n=50)
    TP = ring(MUST(), None, (0, 0, -9), .175, .012)
    TL_ = hb(MUST(), None, (0, 0, -9), (.012, .004, .14), bevel=0)
    TH = []
    e = K.empty("tha", (0, 0, 0))
    hb(LEATHER(), e, (0, 0, .22), (.34, .18, .22), bevel=.03)
    for x in (-.2, .2):
        hb(BRAS(), e, (x, -.185, .22), (.02, .006, .22), bevel=0)
    TH.append(e)
    e = K.empty("thb", (0, 0, 0))
    hb(O.WOOD(1), e, (0, 0, .09), (.18, .18, .09), bevel=.02)
    V.lathe("grm", [(.02, 0), (.04, .20), (.12, .34), (.27, .42), (.25, .42), (.10, .33), (.0, .05)], BRAS(), e, n=50).location = (.05, .05, .20)
    TH.append(e)
    e = K.empty("thc", (0, 0, 0))
    for i in range(5):
        hb((S0.TOM(), PETR(), MUST(), OLIV(), LEATHER())[i], e, (.02 * (-1) ** i, 0, .035 + .07 * i), (.19, .14, .033), (0, 0, .15 * (-1) ** i), bevel=.008)
    TH.append(e)
    b = fug()
    keylight(1.1, (0, 2.8, 1.5))

    def anim(t, lt, u):
        k1, k2 = seg(u, .05, .13) * (1 - seg(u, .30, .35)), seg(u, .36, .44) * (1 - seg(u, .58, .63))
        C_.put(t, (.25, 4.45, .74), -.15, 1.35, (-.5 + 1.0 * k2, .2), -.6, 0, 0, 0, .0, 0, .8)
        h = Vector((.25 - .02, 4.45 - .10, .74 + 1.35 * .43))
        TP.location = h + Vector((0, 0, .02)) if k1 > .5 else (0, 0, -9)
        TP.scale = (1 + .1 * math.sin(9 * t) * (k1 < 1),) * 2 + (1,)
        TL_.location = h + Vector((-.17, -.10, -.12)) if k1 > .5 else (0, 0, -9)
        CU.location = h + Vector((0, 0, lerp(.75, .0, ease(k2)))) if k2 > 0 else (-1.2, 4.35, .74)
        for i, E in enumerate(TH):
            s_ = ease(seg(u, .62 + .09 * i, .70 + .09 * i))
            E.location = (lerp(3.6, (.95, 1.45, 1.12)[i], s_), (4.6, 4.45, 4.3)[i], .74 + (.0, .0, .0)[i] + .4 * math.sin(PI * s_) * (s_ < 1))
        TH[2].location.z = .74
        TH[2].location.x = lerp(3.6, .78, ease(seg(u, .80, .88)))
        sh = seg(u, .88, .92)
        bu(T, t, lt, b, -.62, 4.95, .35, z=.18, look=(.7, -.3), wide=1.0 + .5 * sh, brow=lerp(-.2, 1.3, sh), tilt=.08 * math.sin(4 * t) + .06 * math.sin(28 * t) * sh, nod=.10 * (1 - sh), arms=(2.0, lerp(1.6, 2.3, max(k1, k2))), blink=lt - 1.3)
        dolly(u, (-.55, .55, 1.65), (.45, .25, 1.55), (.0, 4.6, 1.18), (.35, 4.6, 1.16), lerp(28, 26, u), (-.04, .04))
        return {}
    return anim


def s_door(S, T):
    """The head of a crow as large as a house; between the feathers a round brass hatch opens like that of a submarine; warm light comes out; a rope ladder unrolls; Ziad goes up first and holds out his hand to Burghi; the giant eye squints at the two."""
    P.air("gold49", 1.0)
    ground((.24, .15, .055), (.17, .13, .045), amp=.05, seed=51)
    C_ = Crow(0)
    HT = K.empty("hch", (1.02, 4.62, 1.55))
    ring(BRAS(), None, (1.02, 4.62, 1.55), .36, .05, (PI / 2, 0, .22))
    cyl(glow("n_hol", (1, .66, .22), 1.6), None, (1.02, 4.66, 1.55), .345, .03, (PI / 2, 0, .22))
    LD = K.empty("hld", (.68, 4.52, 1.55))
    cyl(BRAS(), LD, (.35, 0, 0), .37, .05, (PI / 2, 0, 0))
    ring(STEEL(), LD, (.35, -.04, 0), .13, .020, (PI / 2, 0, 0))
    for i in range(8):
        a = PI * i / 4
        ball(STEEL(), LD, (.35 + .30 * math.cos(a), -.03, .30 * math.sin(a)), .024)
    RP = [K.tube("rop", [(0, 0, 0)] * 8, .012, IVOR(), None) for _ in range(2)]
    RG = [cyl(O.WOOD(1), None, (0, 0, -9), .018, .34, (0, PI / 2, 0)) for _ in range(6)]
    z = ziad()
    b = fug()
    li = K.light("AREA", (1.0, 4.4, 1.5), 0, (1, .70, .30), .5, tgt=(.7, 2.5, .3))
    LV = Leaves(26, 53)
    keylight(1.05, (0, 2.8, 1.5))

    def anim(t, lt, u):
        LV.put(t)
        C_.put(t, (.85, 6.9, -2.55), -.32, 9.6, (-.5 + .3 * math.sin(1.2 * t), -.8), -.2 + .5 * seg(u, .3, .4), 0, 0, 0, 0, 0, .85)
        o = ease(seg(u, .04, .20))
        LD.rotation_euler = (0, 0, .22 - 2.3 * o)
        li.data.energy = 110 * o
        k = ease(seg(u, .20, .34))
        top = Vector((1.02, 4.50, 1.26))
        n = 8
        for q, r_ in zip((-1, 1), RP):
            A.pts(r_, [(top.x + q * .15 + .02 * math.sin(3 * t + j), top.y - .10 * j / 7, top.z - 1.24 * k * j / 7) for j in range(n)])
        for i, o_ in enumerate(RG):
            f = (i + .7) / 6
            o_.location = (top.x + .02 * math.sin(3 * t + 6 * f), top.y - .10 * f, top.z - 1.24 * k * f) if k > .1 else (0, 0, -9)
        c = ease(seg(u, .38, .72))
        w = math.sin(9 * t) * (.38 < u < .72)
        z.location, z.rotation_euler = (lerp(.05, .98, ease(seg(u, .34, .42))), lerp(4.0, 4.05, c), lerp(0, .55, c)), (0, .04 * w, lerp(.3, -.35 * seg(u, .74, .8), c))
        r_ = ease(seg(u, .74, .84))
        zi(T, t, z, (.16, -.22, lerp(1.15, 1.30, c) + .08 * w, .1, .2), (lerp(-.16, -.48, r_), -.24, lerp(1.15 - .08 * w, .82, r_), -.1, .3), 1, yaw=-.65 * r_, pitch=.10 * r_, brows=.8, blink=lt - 1.0)
        bu(T, t, lt, b, lerp(-1.2, -.05, ease(seg(u, .5, .85))), 4.0, .15, z=0, look=(.6, .6), wide=1.4, brow=1.1, tilt=.10 * math.sin(4 * t), arms=(1.7 + .7 * r_, 1.6), blink=lt - 1.8)
        dolly(ease(u), (-.75, -.65, 1.05), (.35, .05, 1.35), (.25, 5, 1.55), (.42, 5, 1.28), lerp(21, 27, u), (.05, -.04))
        return {}
    return anim


def s_crowd(S, T):
    """Inside: a station at rush hour: hundreds of round cells with caps push along two levels, escalators, sparks jump between them like tickets; Burghi is pushed out of the lift, squeezed flat, carried away over the heads."""
    P.air("head49", 1.25)
    for j in range(3):
        hb(LEATHER(), None, (0, 5.4 + 1.1 * j, -.05 + .85 * j), (5, .60, .06), bevel=.03)
        hb(BRAS(), None, (0, 4.82 + 1.1 * j, .0 + .85 * j), (5, .02, .025), bevel=0)
    for i in range(7):
        x = -4.2 + 1.4 * i
        K.tube("ner", [(x, 8.4, -.2), (x + .1, 8.2, 1.6), (x - .1, 7.4, 3.0), (x, 5.6, 3.9)], .13, K.pbr("n_ner", (.50, .20, .06), .5, coat=.4, sss=.3), None, [1.6, 1, 1, 1.5])
    for i in range(16):
        a = 2.4 * i
        ball(glow("n_lt7", (1, .74, .30), 1.3), None, (-4 + .54 * i, 6.8 + .5 * math.sin(a), 3.2 + .3 * math.cos(a)), .055)
    CL = [Cell(i, 1.0 + .25 * ((i * 7) % 5) / 4) for i in range(42)]
    b = fug()
    SP_ = [(ball(glow("n_spk", (1, .84, .36), 3.), None, (0, 0, -9), .028), i) for i in range(16)]
    li = K.light("AREA", (0, 3.6, 3.4), 150, (1, .80, .48), 2.5, tgt=(0, 5.6, .4))
    li.visible_glossy = False
    keylight(1.05, (0, 2.8, 1.5))

    def anim(t, lt, u):
        P0 = []
        for i, c in enumerate(CL):
            j = 0 if i < 20 else 1 if i < 32 else 2
            q = (1, -1, 1)[j]
            n0, n = (0, 20, 32)[j], (20, 12, 10)[j]
            v = (i - n0) / n
            x = ((v * 8.4 + q * .75 * t * (1 + .15 * (i % 3))) % 8.4) - 4.2
            y = 5.15 + 1.1 * j + .34 * (i % 3) - .1
            if j == 0 and i % 3 == 0:
                y = 4.55
            c.put(t, (x, y, -.02 + .85 * j if y > 4.8 else -.02), q * .9, (.4 * q, .1), 1., .3 * math.sin(i), .8, .6, 0)
            P0.append(Vector((x, y, .85 * j + .28)))
        r = ease(seg(u, .40, .62))
        x = lerp(-.9, .95, seg(u, .10, 1.))
        sq = .5 * (1 - r) * abs(math.sin(7 * t)) * (u > .06)
        bu(T, t, lt, b, x, 4.80, lerp(.4, 0, r), z=lerp(-.02, .42, r) + .05 * abs(math.sin(6 * t)) * r, look=(.7 * math.sin(4 * t), .1), wide=1.5, brow=1.4, tilt=.10 * math.sin(9 * t), arms=(2.4 + .3 * math.sin(9 * t), 2.4 - .3 * math.sin(9 * t)), blink=lt - 9)
        b.rotation_euler = (0, 1.15 * r, lerp(.4, 0, r))
        b.scale = tuple(v for v in (1 - .25 * sq, 1, 1 + .10 * sq))
        for o, i in SP_:
            e = (2.2 * t + i / 5.3) % 1
            k = int(2.2 * t + i / 5.3)
            a_, b_ = P0[(i * 5 + k * 7) % 42], P0[(i * 5 + k * 7 + 3) % 42]
            o.location = a_.lerp(b_, e) + Vector((0, -.1, .4 * math.sin(PI * e)))
        dolly(u, (-.75, .35, 1.55), (.65, .15, 1.75), (-.35, 5.2, .85), (.45, 5.2, .95), lerp(26, 23, u), (-.05, .06))
        return {}
    return anim


def s_boxes(S, T):
    """Ziad with two glass jars of the same size: into one go seven fat cells: full; into the other small ones pour like peas: it does not end; he shakes it, they squeeze up, wave; one more, one more; the lid just goes on."""
    P.air("head49", 1.3)
    room(3, 8.4, 5, False)
    hb(LEATHER(), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    hb(O.WOOD(1), None, (.35, 4.5, .68), (1.55, .48, .04), bevel=.02)
    for x in (-1.05, 1.75):
        hb(O.WOOD(0), None, (x, 4.5, .33), (.05, .42, .33), bevel=.01)
    gm = K.pbr("n_gls", (.75, .80, .62), .03, alpha=.10, coat=1.)
    JX = (-.35, 1.05)
    for x in JX:
        V.lathe("jar", [(.42, 0), (.43, .05), (.43, .92), (.40, .96)], gm, None, n=70).location = (x, 4.5, .72)
        ring(STEEL(), None, (x, 4.5, 1.68), .41, .018)
        ring(STEEL(), None, (x, 4.5, .74), .43, .016)
    BG = [Cell(i, 1.75) for i in range(5)]
    BP = [(-.17, .05, .02), (.19, .08, .04), (.0, -.10, .42), (-.18, .16, .48), (.22, .10, .50)]
    r = random.Random(3)
    SM = []
    for i in range(12):
        SM.append(Cell(i + 8, .58))
    PE = []
    for i in range(170):
        a, R_ = 2.4 * i, .36 * math.sqrt(((i * 13) % 34 + .5) / 34)
        z_ = .05 + .92 * (i // 34) / 5 + .09
        PE.append((ball((MUST(), COPP(1), COPP(3), OLIV())[i % 4], None, (0, 0, -9), .070), JX[1] + R_ * math.cos(a), 4.5 + R_ * math.sin(a), .72 + z_, i))
    LI = K.empty("lid", (0, 0, 0))
    cyl(S0.TOM(), LI, (0, 0, .03), .43, .07)
    ball(BRAS(), LI, (0, 0, .10), .045)
    z = ziad((-1.55, 4.75, 0))
    keylight(1.1, (0, 2.8, 1.6))
    assert r

    def anim(t, lt, u):
        for i, c in enumerate(BG):
            e = ease(seg(u, .02 + .045 * i, .08 + .045 * i))
            p = BP[i]
            c.put(t, (JX[0] + p[0], 4.5 + p[1], lerp(2.7, .74 + p[2], e)) if e > 0 else (0, 0, -9), 0, (.4, 0), 0, lerp(.2, -.7, seg(u, .3, .4)), .8, .1)
        for o, x, y, zz, i in PE:
            s_ = .28 + .48 * i / 170
            e = seg(u, s_, s_ + .05)
            sh = .012 * math.sin(40 * t + i) * (.60 < u < .72)
            o.location = (x + sh, y, lerp(2.9, zz - .04 * seg(u, .62, .72) * (i // 34), e ** 2)) if e > 0 else (0, 0, -9)
        for i, c in enumerate(SM):
            s_ = .34 + .036 * i
            e = seg(u, s_, s_ + .06)
            a = -PI * (i % 4 + .5) / 4
            c.put(t, (JX[1] + .30 * math.cos(a), 4.5 + .32 * math.sin(a), lerp(2.7, .75 + .30 * (i // 4), e ** 2)) if e > 0 else (0, 0, -9), 0, (.3 * math.sin(2 * t + i), .2), 0, .8, .9, 1.4)
        l = ease(seg(u, .84, .94))
        LI.location = (lerp(1.05, 1.05, l), 4.5, lerp(2.5, 1.70, l) + .02 * math.sin(30 * t) * (l == 1)) if u > .78 else (0, 0, -9)
        zi(T, t, z, (.54, -.20, lerp(1.25, 1.45, .5 + .5 * math.sin(3 * t)), .1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.75 + .1 * math.sin(2 * t), pitch=.03, brows=.6 + .5 * seg(u, .5, .6), blink=lt - 1.7)
        dolly(u, (-.55, .25, 1.55), (.55, .35, 1.65), (-.10, 4.6, 1.15), (.40, 4.6, 1.22), lerp(25, 29, u), (.04, -.04))
        return {}
    return anim


def s_tin(S, T):
    """A sardine tin as large as a bath; its lid rolls up on a key: in the oil lie cells side by side in a row, all with sleeping caps; between the third and the fourth: Burghi; one cell in its sleep puts an arm round him."""
    P.air("head49", 1.35)
    hb(O.WOOD(1), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    room(4, 8.2, 2, False)
    n = 90
    a = np.linspace(0, 2 * PI, n, endpoint=False)
    ex = lambda s_: (np.sign(np.cos(a)) * np.abs(np.cos(a)) ** .45 * 1.75 * s_, np.sign(np.sin(a)) * np.abs(np.sin(a)) ** .45 * .80 * s_)
    ry = []
    for s_, z_ in ((1., 0), (1.02, .02), (1.02, .42), (1.05, .45), (1.02, .47), (.99, .45), (.99, .06), (0, .05)):
        x, y = ex(s_)
        ry.append(np.stack([x, y, 0 * x + z_], -1))
    vv = np.concatenate(ry)
    fc = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(ry) - 1) for i in range(n)]
    TI = K.mesh("tin", vv, fc, K.pbr("n_tin", (.62, .52, .28), .16, metal=1.), None)
    TI.location = (.1, 4.5, .02)
    TI.rotation_euler = (.38, 0, 0)
    E = K.empty("tio", (.1, 4.5, .02))
    E.rotation_euler = (.38, 0, 0)
    ox, oy = ex(.985)
    K.mesh("oil", np.stack([ox, oy, 0 * ox + .22], -1), [tuple(range(n))], K.pbr("n_oyl", (.72, .42, .06), .04, alpha=.55, coat=1.), E)
    RL_ = K.empty("rol", (0, 0, 0), E)
    cyl(K.pbr("n_tin", (.62, .52, .28), .16, metal=1.), RL_, (0, 0, 0), .13, 1.60, (PI / 2, 0, 0))
    ring(STEEL(), RL_, (0, -.95, 0), .12, .020, (PI / 2, 0, 0))
    cyl(STEEL(), RL_, (0, -.84, 0), .018, .12, (PI / 2, 0, 0))
    LID = hb(S0.TOM(), E, (0, 0, .47), (1., .80, .008), bevel=0)
    CL = [Cell(i, 1.45) for i in range(5)]
    NC = []
    for i, c in enumerate(CL):
        c.E.parent = E
        e = K.prim("cone", "nca", (S0.TOM(), IVOR(), PETR(), MUST(), OLIV())[i], c.E, loc=(.03, 0, .33), rot=(0, .35, 0), radius1=.105, radius2=.01, depth=.20, vertices=30)
        ball(IVOR(), c.E, (.075, 0, .43), .028)
        NC.append(e)
    b = fug(False)
    ZZ = [ball(K.pbr("n_bub", (.9, .8, .5), .03, alpha=.25, coat=1.), None, (0, 0, -9), .06) for _ in range(4)]
    keylight(1.15, (0, 2.8, 1.7))

    def anim(t, lt, u):
        k = ease(seg(u, .02, .30))
        x0 = lerp(-1.65, 1.85, k)
        RL_.location, RL_.rotation_euler = (x0, 0, .60), (0, 6 * k, 0)
        LID.scale.x = max(.001, (1.72 - min(1.72, x0)) / 2)
        LID.location.x = (x0 + 1.72) / 2
        for i, c in enumerate(CL):
            x = (-1.35, -.88, .42, .88, 1.34)[i]
            hug = ease(seg(u, .56, .68)) * (i == 2)
            c.put(t, (x - .10 * hug, .05, .14), 0, (0, 0), 0, .6, .0, .1 + 1.0 * hug, .05 * math.sin(1.6 * t + i) - .25 * hug)
            c.e.put((0, 0), .02, blink=0, brow=.6)
            c.E.rotation_euler.x = -.55
        e = seg(u, .58, .66)
        bu(T, t, lt, b, -.12, 4.42, 0, z=-.18, look=(.75 * (u > .6) - .5 * (.40 < u < .52), lerp(0, -.2, e)), wide=lerp(.9, 1.6, seg(u, .32, .38)), brow=lerp(.4, 1.4, e), tilt=.03 * math.sin(20 * t) * e, arms=(.35, .35), blink=lt - 9)
        for i, o in enumerate(ZZ):
            q = (.4 * t + i / 4) % 1
            o.location, o.scale = (-1.0 + .75 * i + .08 * math.sin(4 * t + i), 4.2, .95 + .6 * q), (.03 + .06 * q,) * 3
        dolly(ease(u), (-.35, .85, 2.35), (.25, 1.15, 1.95), (.05, 4.5, .45), (.0, 4.5, .55), 27, (.05, -.05))
        return {}
    return anim


def s_monkey(S, T):
    """A quiz on two podiums: a little monkey with a huge basket against a crow with a small one; cells jump into both counters; the two columns of lamps climb level, level, bell; the monkey peels its banana very slowly and offers the crow half."""
    P.air("head49", 1.3)
    for i in range(9):
        cyl((S0.TOM(), MUST())[i % 2], None, (-4.4 + 1.1 * i, 7.8, 2.), .56, 4.6)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    hb(PETR(), None, (0, 5.2, .10), (2.5, .95, .10), bevel=.04)
    PX = (-1.15, 1.15)
    LM_ = []
    for k, x in enumerate(PX):
        hb((OLIV(), S0.TOM())[k], None, (x, 4.75, .52), (.42, .26, .34), bevel=.05)
        ring(BRAS(), None, (x, 4.48, .55), .15, .018, (PI / 2, 0, 0))
        ball(COPP(3), None, (x, 4.48, .55), (.10, .02, .10))
        hb(INK(), None, (x * .42, 5.75, 1.30), (.13, .05, 1.10), bevel=.02)
        for j in range(12):
            m = glow(f"n_qz{k}{j}", (1, .74, .24), .02)
            ball(m, None, (x * .42, 5.68, .36 + .17 * j), (.085, .03, .062))
            LM_.append((k, j, m))
    fr, sk = K.pbr("n_mky", (.24, .115, .045), .9, bump=1.4, bscale=24), K.pbr("n_mks", (.60, .36, .19), .6, sss=.3)
    MK = K.empty("mky", (PX[0], 5.05, .20))
    ball(fr, MK, (0, 0, .42), (.21, .18, .30))
    ball(sk, MK, (0, -.10, .40), (.13, .10, .20))
    MH = K.empty("mkh", (0, -.02, .84), MK)
    ball(fr, MH, (0, 0, .02), (.23, .20, .21))
    ball(sk, MH, (0, -.09, -.04), (.17, .13, .13))
    for q in (-1, 1):
        ball(sk, MH, (q * .085, -.105, .065), (.085, .10, .080))
        ball(fr, MH, (q * .235, .02, .02), (.075, .035, .085))
        ball(sk, MH, (q * .240, -.01, .02), (.048, .025, .058))
        ball(INK(), MH, (q * .025, -.222, -.025), (.010, .008, .014))
    ME = Eyes(MH, (0, -.175, .075), .40, brow=fr)
    MM = ball(LEATHER(), MH, (0, -.215, -.090), (.060, .014, .008))
    TA = K.tube("mkt", [(.10, .15, .2), (.35, .25, .12), (.48, .25, .40), (.38, .25, .56), (.28, .25, .46)], .032, fr, MK, [1.2, 1, .9, .8, .6])
    AR = [K.tube("mka", [(0, 0, 0)] * 6, .045, fr, None, [1.2, 1, 1, .9, .9, 1]) for _ in range(2)]
    HN = [ball(sk, None, (0, 0, 0), (.055, .050, .055)) for _ in range(2)]
    BN = [K.empty("ban", (0, 0, 0)) for _ in range(2)]
    for e in BN:
        K.tube("ban", [(0, 0, -.12), (.03, 0, 0), (0, 0, .12)], .034, IVOR(), e, [.8, 1.1, .7])
        for i in range(3):
            a = 2 * PI * i / 3
            K.tube("ban", [(0, 0, -.10), (.05 * math.cos(a), .05 * math.sin(a), -.03), (.11 * math.cos(a), .11 * math.sin(a), -.09)], .016, MUST(), e, [1.5, 1.2, .4])
    C_ = Crow(0, hat="tie")
    CL = [Cell(i, .62) for i in range(10)]
    BE = V.lathe("bel", [(0, .10), (.05, .10), (.11, .02), (.12, 0), (0, 0)], BRAS(), None, n=40)
    BE.location = (0, 5.68, 2.45)
    z = ziad((0, 4.35, .0))
    keylight(1.15, (0, 2.8, 1.6))
    assert TA

    def anim(t, lt, u):
        c = 12 * ease(seg(u, .05, .52))
        for k, j, m in LM_:
            on = seg(c + (.5 * math.sin(6 * t + k * PI) if .06 < u < .50 else 0), j, j + .5)
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .02 + 1.6 * on * (1 if u < .54 else .6 + .4 * math.sin(16 * t + j))
        BE.rotation_euler = (0, .5 * math.sin(30 * t) * (.52 < u < .64), 0)
        for i, d in enumerate(CL):
            q = -1 if i % 2 else 1
            e = (1.1 * t + i / 10) % 1
            d.put(t, (q * lerp(2.9, 1.15, e), 5.1, lerp(.25, .95, e) + .9 * math.sin(PI * e)) if u < .54 else (0, 0, -9), 0, (0, 0), 0, .8, .9, 1.4)
        gv = ease(seg(u, .72, .86))
        MH.rotation_euler = (0, .08 * math.sin(2 * t), .35 * gv)
        ME.put((.6 * gv, -.3 + .3 * gv), .75, blink=lt - 1.4, brow=.5)
        MM.scale = (.060, .014, .008 + .012 * abs(math.sin(5 * t)) * (u > .62) * (gv < .1))
        for q, o, h in zip((-1, 1), AR, HN):
            s_ = Vector((PX[0] + q * .19, 5.0, .82))
            tg = Vector((PX[0] + q * .10, 4.68, 1.02)) if q < 0 else Vector((PX[0] + .12, 4.68, 1.04)).lerp(Vector((PX[0] + .72, 4.66, 1.12)), gv)
            md = (s_ + tg) / 2 + Vector((q * .10, -.05, -.16))
            A.pts(o, [s_ * (1 - f) ** 2 + md * 2 * f * (1 - f) + tg * f * f for f in np.linspace(0, 1, 6)])
            h.location = tg
        BN[0].location = HN[0].location + Vector((0, -.03, .12))
        BN[1].location = HN[1].location + Vector((0, -.03, .12)) if u > .66 else (0, 0, -9)
        for e in BN:
            e.rotation_euler = (0, .15 * math.sin(3 * t), 0)
        C_.put(t, (PX[1], 5.05, .20), -.25 - .35 * gv, 1.25, (-.6 * gv, .1), lerp(-.6, .5, gv), 0, .5 * (.52 < u < .64), 0, 0, -.6 * gv, .85)
        C_.E.location.z += .28
        zi(T, t, z, (.42, -.20, 1.12 + .10 * math.sin(3 * t), .1, .4), (-.42, -.20, 1.12 - .10 * math.sin(3 * t), -.1, .4), 1, yaw=.4 * math.sin(1.6 * t), brows=.8, blink=lt - 2.1)
        z.location.x = 2.35
        dolly(u, (-.55, -.05, 1.45), (.45, .15, 1.65), (.10, 5, 1.12), (.05, 5, 1.15), 26, (-.04, .04))
        return {}
    return anim


def s_post(S, T):
    """The sorting office of memory: glass tubes along the ceiling, capsules whoosh through; cells at pigeon holes stamp and throw: food, nests, weather...; Burghi climbs over the counter and holds up his hand: me, me, where am I? A very old cell with specs points up with its stamp."""
    P.air("head49", 1.35)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    r = random.Random(8)
    ic = []
    for i in range(12):
        for j in range(5):
            x, z_ = -3.4 + .62 * i, .75 + .46 * j
            hb(O.WOOD(1), None, (x, 6.6, z_), (.31, .20, .23), bevel=.012)
            hb(INK(), None, (x, 6.395, z_), (.26, .01, .18), bevel=0)
            for k in range(r.randrange(1, 4)):
                hb((IVOR(), MUST(), S0.TOM(), OLIV())[r.randrange(4)], None, (x - .12 + .11 * k, 6.36, z_ - .02), (.030, .01, .13), (0, r.uniform(-.2, .2), 0), bevel=0)
            ic.append((x, z_))
    hb(O.WOOD(1), None, (0, 4.85, .36), (2.7, .30, .36), bevel=.03)
    hb(LEATHER(), None, (0, 4.85, .75), (2.8, .36, .03), bevel=.02)
    TB = []
    gm = K.pbr("n_gls", (.75, .80, .62), .03, alpha=.10, coat=1.)
    for j in range(3):
        pts = [(-5, 5.7 + .2 * j, 2.75 + .22 * j), (-1.5 + j, 5.7 + .2 * j, 2.75 + .22 * j), (-.6 + j, 5.6, 2.5 + .1 * j), (.5 + j, 5.5, 2.75 + .22 * j), (5, 5.7 + .2 * j, 2.85 + .22 * j)]
        K.tube("tbe", pts, .085, gm, None)
        for p in pts[1:4]:
            ring(BRAS(), None, p, .092, .012, (0, PI / 2, 0))
        TB.append(pts)
    CP = []
    for i in range(9):
        E = K.empty("cps", (0, 0, 0))
        hb((S0.TOM(), MUST(), IVOR())[i % 3], E, (0, 0, 0), (.11, .05, .05), bevel=.04)
        CP.append(E)
    CL = [Cell(i, 1.15) for i in range(6)]
    OL = Cell(5, 1.45)
    for q in (-1, 1):
        ring(BRAS(), OL.E, (q * .055, -.165, .19), .055, .007, (PI / 2, 0, 0))
        ball(IVOR(), OL.E, (q * .05, -.12, .085), (.055, .03, .022))
    SM = K.empty("stm", (0, 0, 0))
    cyl(O.WOOD(0), SM, (0, 0, .06), .025, .12)
    cyl(S0.TOM(), SM, (0, 0, 0), .05, .03)
    LT_ = [hb((IVOR(), MUST(), S0.TOM())[i % 3], None, (0, 0, -9), (.075, .004, .05), bevel=0) for i in range(8)]
    b = fug()
    keylight(1.15, (0, 2.8, 1.6))

    def anim(t, lt, u):
        for i, E in enumerate(CP):
            pts = TB[i % 3]
            f = ((.55 * t + i / 3.0) % 1) * 4
            k = min(3, int(f))
            p, q = Vector(pts[k]), Vector(pts[k + 1])
            E.location = p.lerp(q, f - k)
            E.rotation_euler = (0, -math.atan2(q.z - p.z, q.x - p.x), 0)
        for i, c in enumerate(CL):
            x = (-2.3, -1.65, -1.0, .55, 1.2, 1.85)[i] + .10 * math.sin(3 * t + i)
            c.put(t, (x, 5.65, .62), PI * 0 + .3 * math.sin(4 * t + i), (.4 * math.sin(5 * t + i), .2), .8, .2, .9, .9)
        for i, o in enumerate(LT_):
            e = (1.3 * t + i / 8) % 1
            k = ic[(i * 17 + 5 * int(1.3 * t + i / 8)) % len(ic)]
            s_ = Vector(((-2.3, -1.65, -1.0, .55, 1.2, 1.85)[i % 6], 5.6, 1.0))
            o.location = s_.lerp(Vector((k[0], 6.35, k[1])), e) + Vector((0, 0, .5 * math.sin(PI * e)))
            o.rotation_euler = (0, 9 * e, 0)
        up = ease(seg(u, .06, .18))
        pt = ease(seg(u, .56, .66))
        bu(T, t, lt, b, -.40, 4.55, .15 + .35 * pt, z=lerp(-.35, .16, up) + .05 * abs(math.sin(7 * t)) * (u < .56), look=(.7, lerp(.1, .8, seg(u, .7, .8))), wide=1.2, brow=.8 + .5 * pt, tilt=.12 * math.sin(7 * t) * (u < .56), arms=(1.6, 2.7 + .25 * math.sin(12 * t) * (u < .56)), blink=lt - 1.1)
        OL.put(t, (.95, 4.75, .78), -.3, (-.5 * (1 - pt) + .3 * pt, .8 * pt), 0, .9, .7, .3 + 1.6 * pt)
        SM.location, SM.rotation_euler = (.95 + .30, 4.62, lerp(.95, 1.38, pt) + .05 * math.sin(4 * t)), (0, lerp(0, .5, pt), 0)
        dolly(u, (-.55, .35, 1.35), (.55, .15, 1.45), (-.15, 5, 1.20), (.20, 5, 1.35), lerp(25, 27, u), (.05, -.04))
        return {}
    return anim


def s_room(S, T):
    """A steel door with seven bolts swings open: the gallery of dangerous faces; cones of light on gold frames: a cat, an owl, the cave man..., and at the end, twice as large as all, on an altar with candles and a rope: Burghi; Ziad's torch stops there."""
    P.air("head49", 1.15)
    hb(O.WOOD(0), None, (0, 6, -.06), (5, 6, .05), bevel=0)
    K.mesh("rug", np.array([(-.65, 2, .003), (.65, 2, .003), (.65, 9.6, .003), (-.65, 9.6, .003)]), [(0, 1, 2, 3)], K.pbr("n_rug", (.36, .070, .028), .95, bump=.5), None)
    wl = K.pbr("n_wl4", (.17, .095, .040), .8, bump=.4, bscale=7, coat=.1)
    for q in (-1, 1):
        hb(wl, None, (q * 2.35, 6.5, 2.0), (.06, 4.2, 2.2), bevel=0)
    hb(wl, None, (0, 10.2, 2.0), (2.4, .06, 2.2), bevel=0)

    def frame(x, y, z_, rz, s_):
        E = K.empty("frm", (x, y, z_))
        E.rotation_euler, E.scale = (0, 0, rz), (s_,) * 3
        hb(BRAS(), E, (0, .02, 0), (.46, .03, .56), bevel=.03)
        hb(K.pbr("n_cnv", (.52, .38, .18), .9, bump=.4), E, (0, -.015, 0), (.38, .01, .48), bevel=0)
        return E

    fs = [frame(q * 2.24, 4.6 + 1.7 * j, 1.55, -q * PI / 2, .95) for j in range(3) for q in (-1, 1)]
    e = fs[0]
    ball(LEATHER(), e, (0, -.05, -.02), (.21, .05, .19))
    for q in (-1, 1):
        K.prim("cone", "ctt", LEATHER(), e, loc=(q * .13, -.05, .18), rot=(0, q * .3, 0), radius1=.07, radius2=.005, depth=.15, vertices=4)
        ball(MUST(), e, (q * .075, -.095, .02), (.045, .012, .040))
        ball(INK(), e, (q * .075, -.106, .02), (.012, .006, .034))
    e = fs[1]
    ball(HTAN(), e, (0, -.05, 0), (.22, .05, .26))
    for q in (-1, 1):
        ball(IVOR(), e, (q * .085, -.09, .07), (.085, .02, .085))
        ball(INK(), e, (q * .085, -.108, .07), (.040, .008, .040))
        K.prim("cone", "owe", HTAN(), e, loc=(q * .16, -.05, .27), rot=(0, q * .5, 0), radius1=.05, radius2=.004, depth=.13, vertices=12)
    K.prim("cone", "owb", BEAK(), e, loc=(0, -.12, -.02), rot=(PI, 0, 0), radius1=.030, radius2=.003, depth=.09, vertices=12)
    mask("cave", fs[2], (0, -.08, 0), .95)
    e = fs[3]
    ring(BRAS(), e, (0, -.04, .08), .17, .016, (PI / 2, 0, 0))
    for i in range(6):
        hb(INK(), e, (-.12 + .048 * i, -.04, .08), (.004, .004, .15), bevel=0)
        hb(INK(), e, (0, -.04, -.04 + .048 * i), (.15, .004, .004), bevel=0)
    hb(O.WOOD(1), e, (0, -.04, -.26), (.016, .014, .17), bevel=0)
    for k in (4, 5):
        hb((PETR(), S0.TOM())[k - 4], fs[k], (0, -.04, -.12), (.20, .03, .13), bevel=.06)
        ball(K.pbr("n_hnd", (.62, .36, .20), .7), fs[k], (0, -.05, .12), (.12, .04, .15))
        for q in (-1, 1):
            ball(INK(), fs[k], (q * .045, -.095, .14), (.014, .006, .018))
            hb(INK(), fs[k], (q * .05, -.095, .19), (.034, .004, .008), (0, q * .4, 0), bevel=0)
    BGF = frame(0, 9.9, 1.95, 0, 2.0)
    wt = wanted(BGF, (0, -.035, 0), .88, 0)
    hb(O.WOOD(1), None, (0, 9.4, .22), (1.2, .30, .22), bevel=.02)
    CD = []
    for i in range(7):
        x = -1.0 + .333 * i
        cyl(IVOR(), None, (x, 9.35, .56), .035, .24)
        CD.append((ball(glow("n_cdl", (1, .74, .34), 2.4), None, (x, 9.35, .73), (.022, .022, .045)), i))
    for q in (-1, 1):
        cyl(BRAS(), None, (q * .9, 8.4, .42), .03, .84)
        ball(BRAS(), None, (q * .9, 8.4, .87), .05)
    K.tube("rpe", [(-.9, 8.4, .80), (-.4, 8.35, .55), (.4, 8.35, .55), (.9, 8.4, .80)], .028, S0.TOM(), None)
    DR_ = K.empty("sdr", (1.75, 3.2, 1.35))
    cyl(STEEL(), DR_, (-1.2, 0, 0), 1.25, .14, (PI / 2, 0, 0))
    for i in range(7):
        a = 2 * PI * i / 7
        ball(BRAS(), DR_, (-1.2 + 1.02 * math.cos(a), -.08, 1.02 * math.sin(a)), .07)
    ring(BRAS(), DR_, (-1.2, -.14, 0), .34, .035, (PI / 2, 0, 0))
    sps = [K.light("SPOT", (q * .9, 4.6 + 1.7 * j, 3.6), 130, (1, .80, .46), .05, tgt=(q * 2.24, 4.6 + 1.7 * j, 1.55), angle=34) for j in range(3) for q in (-1, 1)]
    K.light("SPOT", (0, 7.4, 3.7), 420, (1, .82, .50), .05, tgt=(0, 9.9, 1.95), angle=38)
    z = ziad((-.75, 5.4, 0))
    b = fug()
    tc = K.light("SPOT", (0, 0, 0), 200, (1, .86, .54), .03, tgt=(0, 1, 0), angle=15)
    keylight(.7, (0, 2.8, 1.5))
    assert wt and sps

    def anim(t, lt, u):
        DR_.rotation_euler = (0, 0, -2.1 * ease(seg(u, .0, .24)))
        DR_.location.x = 1.75 + .6 * ease(seg(u, .05, .24))
        for o, i in CD:
            o.scale = (.022, .022, .045 * (1 + .2 * math.sin(11 * t + 2 * i)))
        y = lerp(4.6, 6.7, ease(seg(u, .15, .8)))
        z.location, z.rotation_euler = (-.72, y, .015 * abs(math.sin(6 * t))), (0, 0, PI * .72)
        tg = Vector((lerp(-2.2, 0, ease(seg(u, .40, .55))), lerp(6.3, 9.9, ease(seg(u, .40, .55))), 1.7 + .1 * math.sin(2 * t)))
        h = Vector((-.55, y + .35, 1.25))
        zi(T, t, z, (.24, -.42, 1.22, .1, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=.35 * math.sin(1.4 * t), brows=.7, blink=lt - 1.2)
        d = (tg - h).normalized()
        tc.location, tc.rotation_euler = h, d.to_track_quat("-Z", "Y").to_euler()
        bu(T, t, lt, b, .55, y - .35, PI * .80 - .9 * seg(u, .72, .80), z=0, look=(.3, .4), wide=1.5, brow=1.2, tilt=.05 * math.sin(24 * t), arms=(1.6, 1.6), blink=lt - 9)
        k = ease(u)
        dolly(k, (.05, .65, 1.45), (-.05, 3.35, 1.75), (.0, 6, 1.25), (.0, 9, 1.62), lerp(23, 28, k), (-.04, .03))
        return {}
    return anim


def s_photo(S, T):
    """Very close: the picture: Burghi with full cheeks, one eye shut, a crumb on his chin, a claw in the walnut; the real one stands before it with comb and hand mirror, smooths his spring, begs a cell with an old camera for a second try; flash: exactly the same face."""
    P.air("head49", 1.35)
    room(0, 7.6, 3)
    hb(BRAS(), None, (-.85, 6.0, 1.60), (.80, .05, .95), bevel=.05)
    hb(K.pbr("n_cnv", (.52, .38, .18), .9, bump=.4), None, (-.85, 5.94, 1.60), (.70, .01, .85), bevel=0)
    tl = K.pbr("n_brg", (.045, .30, .28), .4, coat=.4)

    def face(E, s_=1.):
        ball(tl, E, (0, -.05, .18), (.46, .09, .37))
        for q in (-1, 1):
            ball(tl, E, (q * .34, -.10, -.02), (.20, .10, .18))
            ball(S0.TOM(), E, (q * .52, -.05, .18), (.07, .05, .12))
        ball(IVOR(), E, (.17, -.135, .26), (.16, .03, .18))
        ball(INK(), E, (.20, -.165, .23), (.06, .012, .08))
        ball(tl, E, (-.17, -.14, .26), (.15, .03, .13))
        K.tube("lid", [(-.30, -.175, .25), (-.17, -.182, .21), (-.04, -.175, .25)], .014, INK(), E)
        ball(INK(), E, (0, -.155, -.03), (.10, .02, .06))
        ball(SHELL(), E, (.02, -.19, -.05), (.10, .04, .07))
        for i in range(5):
            ball(SHELL(), E, (-.14 + .07 * i, -.13, -.19 - .02 * (i % 2)), .016)
        E.scale = (s_,) * 3
        return E
    face(K.empty("fc1", (-.85, 5.93, 1.55)), 1.15)
    b = fug()
    CB = K.empty("cmb", (0, 0, 0))
    hb(MUST(), CB, (0, 0, 0), (.12, .012, .018), bevel=.006)
    for i in range(9):
        hb(MUST(), CB, (-.10 + .025 * i, 0, -.04), (.005, .008, .035), bevel=0)
    MR = K.empty("mir", (0, 0, 0))
    ring(BRAS(), MR, (0, 0, .16), .115, .018, (PI / 2, 0, 0))
    cyl(K.pbr("n_mir", (.55, .58, .46), .06, metal=1.), MR, (0, 0, .16), .11, .012, (PI / 2, 0, 0))
    cyl(BRAS(), MR, (0, 0, -.02), .016, .14)
    CE = Cell(1, 1.5)
    CA = K.empty("cma", (1.75, 4.45, 0))
    for a in (.3, 2.4, 4.5):
        K.tube("tri", [(0, 0, .72), (.24 * math.cos(a), .24 * math.sin(a), 0)], .014, O.WOOD(0), CA)
    hb(O.WOOD(1), CA, (0, 0, .86), (.15, .15, .14), bevel=.02)
    for i in range(4):
        hb(INK(), CA, (-.17 - .035 * i, 0, .86), (.010, .11 - .008 * i, .11 - .008 * i), bevel=.004)
    cyl(BRAS(), CA, (-.34, 0, .86), .055, .10, (0, PI / 2, 0))
    FP = cyl(BRAS(), CA, (-.02, -.22, 1.12), .10, .03, (0, PI / 2, 0))
    FL = K.light("POINT", (1.45, 4.0, 1.4), 0, (1, .92, .70), .2)
    PH = K.empty("pho", (0, 0, 0))
    hb(IVOR(), PH, (0, .0, 0), (.30, .008, .32), bevel=.004)
    hb(K.pbr("n_cnv", (.52, .38, .18), .9, bump=.4), PH, (0, -.012, .03), (.25, .003, .25), bevel=0)
    face(K.empty("fc2", (0, -.012, .01), PH), .40)
    keylight(1.15, (0, 2.8, 1.6))
    assert FP

    def anim(t, lt, u):
        cm = u < .40
        ps = ease(seg(u, .40, .48))
        fl = math.exp(-((u - .60) / .012) ** 2)
        FL.data.energy = 260 * fl
        bu(T, t, lt, b, .42, 4.75, lerp(-.35, .55, ps), z=0, look=(lerp(-.6, .5, ps), .1), wide=lerp(1.0, .7, ps) + .8 * seg(u, .80, .84), brow=lerp(.9, .4, ps) + .8 * seg(u, .80, .84), tilt=.10 * math.sin(3 * t) * (1 - ps) - .12 * ps, arms=(lerp(2.2 + .25 * math.sin(7 * t), 1.1, ps), lerp(2.3, 1.7, ps)), blink=.05 if abs(u - .60) < .02 else lt - 9)
        CB.location, CB.rotation_euler = ((.72, 4.42, 1.36 + .06 * math.sin(7 * t)) if cm else (1.0, 4.3, .03)), (0, 1.2 if cm else 0, .3)
        MR.location, MR.rotation_euler = ((.02, 4.30, 1.02) if cm else (.0, 4.2, -9)), (.0, -.15, .8)
        CE.put(t, (1.92, 4.75, .02), -.8, (-.5, .3), .4, .8, .9, .8 + .8 * fl)
        e = ease(seg(u, .70, .82))
        PH.location = (lerp(1.45, .98, e), lerp(4.4, 3.72, e), lerp(.75, 1.30, e)) if u > .68 else (0, 0, -9)
        PH.scale = (lerp(.3, 1.05, e),) * 3
        PH.rotation_euler = (0, .3 * math.sin(9 * t) * (1 - e) + .04, -.05)
        dolly(u, (-.75, 1.05, 1.60), (.35, .55, 1.50), (-.55, 5.3, 1.48), (.55, 5, 1.12), lerp(29, 27, ease(u)), (.04, -.03))
        return {}
    return anim
