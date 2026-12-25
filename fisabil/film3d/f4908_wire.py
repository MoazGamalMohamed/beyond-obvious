"""FILM 49, scene 8: a straight wire.

Lines: 0 B I shall hide the nuts in a deep tube! they will not reach them! | 1 Z a bad idea! have you not heard of Betty? | 2 B who is she? a famous detective? | 3 Z a crow, a female! she saw her food in a small bucket... far from her! | 4 B so she wept... and went away! | 5 Z no: she took a straight wire... and bent it with her beak! | 6 B she made a hook?! alone?! | 7 Z and she succeeded nine times out of ten! | 8 B and I need a book... to open a tin!"""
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
SOURCES = [(3, 3, "Scientific American"), (5, 5, "Scientific American"), (7, 7, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_vault)), dict(t0=w(1) - .3, f=live(s_popup)), dict(t0=w(2) - .3, f=live(s_noir)), dict(t0=w(3) - .3, f=live(s_bucket)),
            dict(t0=w(4) - .3, f=live(s_weep)), dict(t0=w(5) - .3, f=live(s_bend)), dict(t0=w(6) - .3, f=live(s_hook)), dict(t0=w(7) - .3, f=live(s_ten)),
            dict(t0=w(8) - .3, f=live(s_tin))]


def gls():
    return K.pbr("n_gls", (.75, .80, .62), .03, alpha=.09, coat=1.)


def pipe(loc, r=.16, h=.9, par=None):
    """A clear tube that stands on a wooden foot, open at the top."""
    V.lathe("pip", [(r, 0), (r, h), (r + .02, h + .01)], gls(), par, n=60).location = loc
    ring(STEEL(), par, (loc[0], loc[1], loc[2] + h), r + .008, .010)
    cyl(O.WOOD(0), par, (loc[0], loc[1], loc[2] - .02), r + .09, .05)


def bucket(par=None, s=1.):
    """A tiny bucket with a handle and a snack in it; the origin is the top of the handle."""
    E = K.empty("bkt", (0, 0, 0), par)
    E.scale = (s,) * 3
    V.lathe("bkt", [(0, -.26), (.060, -.26), (.085, -.12), (.076, -.12), (.055, -.245), (0, -.245)], S0.TOM(), E, n=40)
    K.tube("bkt", [(.080 * math.cos(a), 0, -.125 + .125 * math.sin(a)) for a in np.linspace(0, PI, 14)], .006, STEEL(), E)
    for i in range(3):
        ball((MUST(), SHELL())[i % 2], E, (.030 * math.cos(2.1 * i), .030 * math.sin(2.1 * i), -.125), .034)
    return E


def wire(p, k, L_=.62, up=(0, 0, 1), side=(1, 0, 0), n=22):
    """Points of a wire that hangs from p against `up`; its last third curls to a hook by k * 200 degrees."""
    p, up, side = Vector(p), Vector(up), Vector(side)
    out, a, ds = [p.copy()], 0., L_ / n
    for i in range(n):
        if i > .68 * n:
            a += k * math.radians(200) / (.32 * n)
        p = p - up * ds * math.cos(a) + side * ds * math.sin(a)
        out.append(p.copy())
    return out


def s_vault(S, T):
    """A glass tube taller than a house, with bolts and a ladder; Burghi on the top rung drops in nut after nut like coins into a bank: plink, plonk, plink; at the bottom a small golden heap; two crows outside press their beaks flat on the glass."""
    P.air("room49", 1.1)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    room(4, 8.6, 7, False)
    V.lathe("vlt", [(.62, 0), (.62, 3.2), (.66, 3.24)], gls(), None, n=90).location = (.55, 5.0, .10)
    for z_ in (.10, 1.1, 2.1, 3.2):
        ring(BRAS(), None, (.55, 5.0, z_), .64, .030)
        for i in range(12):
            a = PI * i / 6
            ball(STEEL(), None, (.55 + .67 * math.cos(a), 5.0 + .67 * math.sin(a), z_), .025)
    cyl(O.WOOD(1), None, (.55, 5.0, .05), .85, .10)
    for q in (-1, 1):
        cyl(O.WOOD(1), None, (-.62, 5.0 + q * .20, 1.2), .03, 2.5, (0, .16, 0))
    for i in range(8):
        cyl(O.WOOD(1), None, (-.80 + .046 * i, 5.0, .22 + .28 * i), .022, .40, (PI / 2, 0, 0))
    r = random.Random(4)
    HP = [nut(None, (.55 + .5 * math.sqrt(r.random()) * math.cos(2.4 * i), 5.0 + .5 * math.sqrt(r.random()) * math.sin(2.4 * i), .16 + .10 * (i // 9)), 1.1) for i in range(24)]
    DN = [nut(None, (0, 0, -9), 1.25) for _ in range(5)]
    C_ = [Crow(0), Crow(3, hat="cap")]
    b = fug()
    keylight(1.1, (0, 2.8, 1.8))
    assert HP

    def anim(t, lt, u):
        for i, o in enumerate(DN):
            e = (.9 * t + i / 5) % 1
            z_ = lerp(3.5, .52, min(1, e / .7) ** 2) + (.25 * abs(math.sin(PI * (e - .7) / .15)) * (1 - (e - .7) / .3) if e > .7 else 0)
            o.location = (.45 + .18 * math.sin(5 * i + 3 * e), 4.95, z_)
            o.rotation_euler = (6 * e, 4 * e, i)
        w = .5 + .5 * math.sin(2 * PI * .9 * t)
        bu(T, t, lt, b, -.42, 4.98, .35, z=2.02, look=(.6, -.8 + .5 * w), wide=1.0, brow=.3, tilt=.06 * math.sin(4 * t), nod=.12, arms=(1.7 + .5 * w, 1.5), blink=lt - 1.4)
        for c, x, q in zip(C_, (1.62, 1.95), (0, 1)):
            f = ease(seg(u, .35 + .15 * q, .5 + .15 * q))
            c.put(t, (lerp(3.4, x, f), 4.45 - .35 * q, .0), lerp(-1.4, -1.25 + .2 * q, f), 1.25, (-.4, -.1), -.8, 0, 1 - f, .05, .10 * math.sin(3 * t + q), 0, .9)
        dolly(ease(u), (-.55, .15, 2.45), (.45, -.05, 1.45), (.0, 5, 2.55), (.35, 5, 1.80), lerp(26, 21, ease(u)), (.05, -.05))
        return {}
    return anim


def s_popup(S, T):
    """Ziad opens a book as large as a door on the floor: out of the fold a paper forest rises, layer behind layer, and on the highest twig a paper crow turns into a real one, with a mustard bow: Betty; the moon of brass is hoisted up on a thread."""
    P.air("room49", 1.05)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    room(2, 8.4, 3, False)
    BO = K.empty("bok", (.45, 4.9, .03))
    pg = []
    for q in (-1, 1):
        E = K.empty("bkp", (0, 0, 0), BO)
        hb(S0.TOM(), E, (q * .86, 0, -.01), (.88, .72, .012), bevel=.006)
        hb(IVOR(), E, (q * .84, 0, .022), (.83, .68, .018), bevel=.006)
        pg.append((q, E))
    LY = []
    for j in range(4):
        E = K.empty("lyr", (0, .45 - .28 * j, .04), BO)
        m = (PETR(), OLIV(), COPP(1), COPP(0))[j]
        r = random.Random(j + 3)
        n = 5 - (j == 3)
        for i in range(n):
            x = -1.15 + 2.3 * (i + .5) / n + r.uniform(-.08, .08)
            h = (1.35, 1.1, .8, .45)[j] * r.uniform(.8, 1.1)
            hb(LEATHER(), E, (x, 0, h * .35), (.030, .006, h * .35), bevel=0)
            for k in range(4):
                a = PI * k / 3
                cyl(m, E, (x + .15 * math.cos(a), -.004 * k, h * .75 + .14 * math.sin(a)), .17, .010, (PI / 2, 0, 0))
        LY.append(E)
    K.tube("twg", [(-.1, 0, .8), (.25, -.02, 1.25), (.62, -.02, 1.42)], .022, LEATHER(), LY[0])
    MO = K.empty("moo", (0, 0, 0))
    cyl(BRAS(), MO, (0, 0, 0), .24, .02, (PI / 2, 0, 0))
    TH_ = cyl(IVOR(), MO, (0, 0, 1.2), .004, 2.0)
    BT = Crow(0, hat="bow")
    z = ziad((-1.35, 4.35, 0))
    b = fug()
    keylight(1.05, (0, 2.8, 1.6))
    assert TH_

    def anim(t, lt, u):
        o = ease(seg(u, .04, .28))
        for q, E in pg:
            E.rotation_euler = (0, q * -(PI / 2 - .02) * (1 - o), 0)
        for j, E in enumerate(LY):
            k = ease(seg(u, .20 + .05 * (3 - j), .38 + .05 * (3 - j)))
            E.rotation_euler = (-(PI / 2) * (1 - k) + .04 * math.sin(3 * t + j) * k, 0, 0)
            E.scale = (1, 1, max(.02, k))
        MO.location = (1.0, 5.5, lerp(-.4, 1.55, ease(seg(u, .42, .60))) + .02 * math.sin(2 * t))
        MO.scale = (1 if u > .40 else .001,) * 3
        k = seg(u, .56, .62)
        BT.put(t, (.45 + .55, 5.32, 1.46), -.35, .95, (-.2, .1), .1, 0, 0, 0, 0, .3 * math.sin(1.6 * t), .85)
        BT.E.scale = (.95 * max(.001, k), .95 * (.05 + .95 * ease(seg(u, .62, .70))) * max(.001, k), .95 * max(.001, k))
        zi(T, t, z, (lerp(.30, .52, o), -.20, lerp(.80, 1.12, o), .1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.65, pitch=lerp(.15, -.05, o), lean=.10 * (1 - o), brows=.6 + .5 * k, blink=lt - 1.9)
        bu(T, t, lt, b, 2.05, 5.15, -.45, z=0, look=(-.6, lerp(-.2, .4, o)), wide=1.2, brow=.9, tilt=.10 * math.sin(3 * t), arms=(1.6, 1.8), blink=lt - 1.2)
        dolly(u, (-.65, .15, 1.75), (.35, .35, 1.65), (.15, 4.9, .92), (.35, 4.9, 1.05), lerp(23, 26, u), (-.04, .04))
        return {}
    return anim


def s_noir(S, T):
    """What Burghi imagines: a night of rain, one lamp, a brick wall; a crow in a trench coat and a felt hat, a magnifying glass; steps, a long shadow; she turns, the glass before her eye: the eye becomes huge."""
    P.air("dusk49", .55)
    T0.cobbles((12, 8), 5.0, (.11, .105, .085))
    hb(K.pbr("n_brw", (.20, .085, .045), .85, bump=.6, bscale=8), None, (0, 7.2, 2.2), (6, .1, 2.6), bevel=0)
    r = random.Random(3)
    for i in range(70):
        hb(K.pbr("n_brw2", (.27, .12, .055), .85, bump=.6, bscale=8), None, (r.uniform(-4.5, 4.5), 7.09, .15 + .19 * r.randrange(22)), (.17, .012, .075), bevel=.008)
    cyl(INK(), None, (1.45, 5.9, 1.45), .045, 2.9)
    K.tube("lpp", [(1.45, 5.9, 2.85), (1.40, 5.85, 3.05), (1.10, 5.8, 3.05), (1.02, 5.8, 2.95)], .035, INK(), None)
    V.lathe("lpp", [(.05, .12), (.26, -.05), (.25, -.05), (.04, .10)], PETR(), None, n=40).location = (1.02, 5.8, 2.85)
    ball(glow("n_blb", (1, .82, .46), 2.4), None, (1.02, 5.8, 2.80), .075)
    K.light("SPOT", (1.02, 5.8, 2.75), 620, (1, .82, .48), .06, tgt=(.7, 5.4, 0), angle=74)
    BT = Crow(0)
    HA = hat(BT.H, (0, .02, .085), .30, LEATHER())
    V.lathe("cot", [(.17, .30), (.21, .16), (.25, -.02), (.235, -.02), (.19, .16), (.15, .30)], K.pbr("n_cot", (.42, .27, .11), .8, bump=.4), BT.B, n=50).location = (0, .02, -.12)
    for q in (-1, 1):
        hb(K.pbr("n_cot", (.42, .27, .11), .8, bump=.4), BT.B, (q * .06, -.17, .13), (.05, .02, .055), (0, q * .5, 0), bevel=.01)
    MG = K.empty("mgn", (0, 0, 0))
    ring(BRAS(), MG, (0, 0, .16), .115, .016, (PI / 2, 0, 0))
    cyl(O.WOOD(0), MG, (0, 0, -.04), .018, .20)
    cyl(gls(), MG, (0, 0, .16), .11, .010, (PI / 2, 0, 0))
    BE_ = Eyes(MG, (0, .02, .16), .62, brow=FEAT(0))
    DP = [(cyl(K.pbr("n_rai", (.65, .62, .45), .1, alpha=.5), None, (0, 0, -9), .0035, .16), r.random(), r.random(), r.random()) for _ in range(90)]
    PD = [ring(K.pbr("n_rai", (.65, .62, .45), .1, alpha=.5), None, (0, 0, -9), .1, .004) for _ in range(12)]
    b = fug()
    keylight(.65, (0, 2.8, 1.4))
    assert HA

    def anim(t, lt, u):
        for i, (o, p, q, h) in enumerate(DP):
            o.location = (-3 + 6 * p, 3.6 + 3.2 * q, 3.6 * ((h - 1.9 * t) % 1))
        for i, o in enumerate(PD):
            e = (1.6 * t + i / 12) % 1
            k = int(1.6 * t + i / 12)
            o.location = (-2 + 4 * ((i * .37 + k * .61) % 1), 4.0 + 2 * ((i * .53 + k * .29) % 1), .008)
            o.scale = (.2 + 1.4 * e, .2 + 1.4 * e, 1)
        w = ease(seg(u, .0, .42))
        x = lerp(2.6, .62, w)
        BT.put(t, (x, 5.3, 0), lerp(-1.1, -.10, ease(seg(u, .40, .50))), 1.75, (-.2, 0), -.7, 0, .5 * (w < 1), .05, 0, 0, .55)
        g = ease(seg(u, .56, .66))
        MG.location = (x - .44 + .30 * g, 4.82, .66 + .22 * g + .01 * math.sin(3 * t))
        MG.rotation_euler = (0, .25 * (1 - g), 0)
        BE_.E.location = (0, .02, .16) if g > .6 else (0, 0, -20)
        BE_.put((-.6 + .5 * math.sin(2 * t), 0), 1.1, blink=lt - 9, brow=-.8)
        bu(T, t, lt, b, -1.15, 5.1, .35, z=0, look=(.7, .0), wide=1.2 + .4 * g, brow=.9, tilt=.05 * math.sin(6 * t) - .08 * g, arms=(1.6 + .3 * g, 1.6 + .3 * g), blink=lt - 1.1)
        dolly(u, (-.85, -.15, .95), (.25, .35, 1.15), (.15, 5.2, 1.05), (.10, 5.2, .98), lerp(22, 27, u), (.09, -.05))
        return {}
    return anim


def s_bucket(S, T):
    """The real Betty at the laboratory bench: a clear tube, deep below the little bucket; she looks in from the top, from the side (the glass makes her eye huge), knocks; she sticks her head in up to the shoulders: too short; Ziad beside it with a stop watch, holds his breath."""
    P.air("room49", 1.15)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    room(1, 8.4, 9, False)
    hb(IVOR(), None, (.3, 4.6, .62), (1.75, .50, .035), bevel=.015)
    for x in (-1.3, 1.9):
        hb(STEEL(), None, (x, 4.6, .30), (.03, .42, .30), bevel=.01)
    pipe((.55, 4.55, .70), .17, .78)
    BK = bucket(None, 1.35)
    BK.location = (.55, 4.55, 1.09)
    for i in range(4):
        V.lathe("fls", [(0, 0), (.11, 0), (.03, .16), (.03, .24), (.05, .25), (0, .23)], (MUST(), OLIV(), S0.TOM(), PETR())[i], None, n=36).location = (1.25 + .25 * i, 4.85 - .1 * (i % 2), .655)
    BT = Crow(0, hat="bow")
    z = ziad((-1.35, 4.65, 0))
    SW = K.empty("stw", (0, 0, 0))
    cyl(BRAS(), SW, (0, 0, 0), .075, .03, (PI / 2, 0, 0))
    cyl(IVOR(), SW, (0, -.016, 0), .062, .006, (PI / 2, 0, 0))
    HD = hb(INK(), SW, (0, -.022, .024), (.005, .002, .026), bevel=0)
    cyl(BRAS(), SW, (0, 0, .09), .012, .04)
    keylight(1.1, (0, 2.8, 1.6))

    def anim(t, lt, u):
        BK.rotation_euler = (0, .06 * math.sin(20 * t) * (.42 < u < .5), 0)
        a, b_, c_ = ease(seg(u, .26, .34)), ease(seg(u, .50, .60)), seg(u, .62, .70)
        if u < .30:                                                              # from the side
            p, rot = (lerp(.0, .05, u / .3), 4.42, .655), 1.25
            BT.put(t, p, rot, 1.05, (.4, -.2 + .4 * math.sin(3 * t)), .2, 0, 0, .15, 0, 0, 1.0)
        elif u < .52:                                                            # behind the glass, knocks
            k = max(0, math.sin(14 * t)) ** 3 * (.40 < u < .50)
            BT.put(t, (lerp(.05, .60, a), lerp(4.42, 4.98, a), .655), lerp(1.25, 0, a), 1.05, (0, -.3), -.3, 0, .5 * (a < 1), .1 + .2 * k, 0, 0, 1.2)
        else:                                                                    # on the rim, head first
            k = c_ - seg(u, .84, .90)
            BT.put(t, (.55 + .02, 4.62, lerp(.655, 1.49, b_)), .0, 1.0, (0, -.7), lerp(.1, -.8, k), .3 * k, .0, 1.25 * k, .12 * math.sin(12 * t) * k, 0, .9, .5 * math.sin(PI * b_))
            BT.B.rotation_euler.x += .55 * k
        SW.location = (-.98, 4.30, 1.20)
        HD.rotation_euler = (0, 6 * t, 0)
        HD.location = (.024 * math.sin(6 * t), -.022, .024 * math.cos(6 * t))
        zi(T, t, z, (.37, -.33, 1.12, .1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.70, pitch=.05, brows=.7 + .4 * c_, blink=lt - 2.0)
        dolly(u, (-.35, .35, 1.45), (.65, .85, 1.75), (-.05, 4.6, 1.10), (.35, 4.6, 1.32), lerp(25, 29, u), (.04, -.04))
        return {}
    return anim


def s_weep(S, T):
    """Burghi's opera: a stage with paper waves; he plays Betty himself with a black feather boa and a fan, two jets of tears from his eyes into two tin buckets, a violin of crows; he sinks down slowly; the curtain falls on his head."""
    P.air("dusk49", .85)
    hb(O.WOOD(1), None, (0, 5.4, .14), (3.2, 1.5, .14), bevel=.02)
    for q in (-1, 1):
        for i in range(5):
            cyl(S0.TOM(), None, (q * (2.1 + .24 * i), 4.6 + .08 * (i % 2), 2.0), .15, 3.8)
    hb(K.pbr("n_psk4", (.10, .20, .17), .9, bump=.2), None, (0, 7.0, 2.0), (3.6, .04, 2.0), bevel=0)
    cyl(glow("n_moo", (1, .78, .36), .8), None, (-1.0, 6.92, 2.7), .42, .02, (PI / 2, 0, 0))
    WV = []
    for j in range(3):
        n = 60
        x = np.linspace(-2.6, 2.6, n)
        h = .42 - .10 * j + .09 * np.abs(np.sin(5 * x + 1.4 * j))
        yy = 6.5 - .35 * j
        o = K.mesh("wvs", np.concatenate([np.stack([x, 0 * x + yy, .28 + h], -1), np.stack([x, 0 * x + yy, 0 * x + .28], -1)]), OK.grid(n, 2), (PETR(), OLIV(), PETR())[j], None)
        o.modifiers.new("s", "SOLIDIFY").thickness = .02
        WV.append(o)
    n, k = 60, 12
    a, f = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, k))
    CU = K.mesh("cur", np.zeros((n * k, 3)), OK.grid(n, k), S0.TOM(), None)
    b = fug(False)
    H_, B_ = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    r = random.Random(2)
    for i in range(70):
        a_ = 2 * PI * i / 70
        ball(FEAT(i), B_, (.28 * math.cos(a_), .24 * math.sin(a_) - .02, .47 + r.uniform(-.03, .03)), (.055, .055, .075), (r.uniform(-1, 1), r.uniform(-1, 1), 0))
    K.prim("cone", "bbk", BEAK(), H_, loc=(0, -.40, .10), rot=(PI / 2, 0, 0), radius1=.085, radius2=.006, depth=.24, vertices=30)
    for q in (-1, 1):
        ball(MUST(), H_, (.16 + q * .06, -.05, .47), (.062, .028, .044), (0, .4 * q, 0))
    TR = [(ball(K.pbr("n_wtr", (.55, .60, .40), .05, alpha=.7, coat=1.), None, (0, 0, -9), .026), i) for i in range(44)]
    BK = []
    for q in (-1, 1):
        V.lathe("tbk", [(0, 0), (.13, 0), (.18, .26), (.165, .26), (.12, .02), (0, .02)], STEEL(), None, n=40).location = (-.1 + q * .85, 4.5, .28)
        BK.append(cyl(K.pbr("n_wt2", (.40, .50, .36), .05, coat=1.), None, (-.1 + q * .85, 4.5, .35), .14, .01))
    F_ = [Crow(i, hat="tie") for i in range(2)]
    VI, BW = [], []
    for i in range(2):
        e = K.empty("vio", (0, 0, 0))
        ball(O.WOOD(1), e, (0, 0, 0), (.085, .03, .06))
        ball(O.WOOD(1), e, (.09, 0, 0), (.065, .03, .05))
        hb(INK(), e, (.20, -.01, 0), (.09, .010, .010), bevel=0)
        VI.append(e)
        BW.append(cyl(O.WOOD(0), None, (0, 0, 0), .006, .42))
    spot(None, (-.1, 4.75, .285), .8)
    keylight(.95, (0, 2.8, 1.6))

    def anim(t, lt, u):
        for j, o in enumerate(WV):
            o.location.x = .18 * math.sin(1.6 * t + 2 * j)
        sk = ease(seg(u, .55, .85))
        fall = seg(u, .84, .94)
        z0 = lerp(3.95, .22, fall ** 2)
        A.put(CU, np.stack([2.2 * a, 4.25 + .07 * np.sin(26 * a) + .02 * np.sin(5 * t + 9 * a), z0 + (4.6 - z0) * (1 - f)], -1).reshape(-1, 3))
        bu(T, t, lt, b, -.10, 4.85, 0, z=.28 - .30 * sk, look=(0, .8), wide=.9, brow=1.6, tilt=.22 * math.sin(1.8 * t), nod=-.30, arms=(2.55, lerp(2.0, 1.2, sk)), blink=lt - 9)
        bpy.context.view_layer.update()
        h = H_.matrix_world
        for o, i in TR:
            q = -1 if i % 2 else 1
            e = (1.5 * t + i / 44 * 7) % 1
            p = h @ Vector((q * .17, -.33, .23))
            tg = Vector((-.1 + q * .85, 4.5, .55))
            o.location = p.lerp(tg, e) + Vector((0, 0, .75 * 4 * e * (1 - e)))
        for o in BK:
            o.location.z = .35 + .16 * u
        for i, c in enumerate(F_):
            x = (-1.70, 1.62)[i]
            c.put(t, (x, 5.0, .28), (.45, -.45)[i], 1.35, (.0, .2), .9, 0, 0, .0, .25 * math.sin(2.2 * t + i), 0, .2)
            VI[i].location, VI[i].rotation_euler = (x + (.06, -.30)[i], 4.70, .82), (0, -.25 + .1 * math.sin(2 * t), 0)
            g = .11 * math.sin(4.4 * t + i)
            BW[i].location, BW[i].rotation_euler = (x + (.06, -.30)[i] + g, 4.64, .90), (0, 1.25, 0)
        dolly(u, (.35, -.45, 1.35), (-.25, .05, 1.55), (-.05, 5, 1.30), (-.05, 5, 1.18), lerp(23, 27, u), (-.04, .04))
        return {}
    return anim


def s_bend(S, T):
    """So close that one sees every feather: a straight steel wire; Betty takes it by the end, pushes the other end into a crack, leans her whole weight on it, walks round; the wire groans, gives, curls; she looks at it: a hook."""
    P.air("room49", 1.1)
    room(3, 7.6, 6, False)
    hb(O.WOOD(1), None, (0, 4.6, .62), (3.2, .9, .10), bevel=.02)
    for i in range(6):
        hb(INK(), None, (0, 4.0 + .25 * i, .7205), (3.2, .005, .001), bevel=0)
    cyl(STEEL(), None, (.92, 4.35, .77), .15, .10, n=50)
    hb(INK(), None, (.92, 4.35, .822), (.02, .16, .003), bevel=0)
    for i in range(3):
        cyl(BRAS(), None, (1.55 + .12 * i, 4.6 - .1 * i, .74), .05, .04)
    WR = K.tube("wre", [(0, 0, 0)] * 23, .013, STEEL(), None)
    TW = K.tube("wr2", [(-1.7, 4.0, .735), (-1.0, 3.95, .735)], .010, STEEL(), None)
    BT = Crow(0, hat="bow")
    SK_ = [(ball(glow("n_spk", (1, .84, .36), 3.), None, (0, 0, -9), .012), i) for i in range(10)]
    keylight(1.1, (0, 2.8, 1.5))
    assert TW

    def anim(t, lt, u):
        pk = ease(seg(u, .06, .14))
        kk = ease(seg(u, .30, .66))
        sh = ease(seg(u, .72, .82))
        strn = .010 * math.sin(44 * t) * (.28 < u < .66)
        # she stands left of the anvil, moves round it while the wire curls
        px, py = lerp(-.25, .12, kk) - .20 * sh, lerp(4.45, 4.72, kk) - .25 * sh
        rot = lerp(1.05, .75, kk) - .85 * sh
        nd = lerp(.75 * math.sin(PI * seg(u, .02, .12)), .25, pk) * (1 - sh) - .10 * sh
        BT.put(t, (px, py, .72), rot + strn, 1.75, (.25, -.3 + .3 * sh), lerp(-.8, .7, sh), .15, 0, nd, .10 * sh * math.sin(3 * t), 0, .85, .25 * (.34 < u < .62), None)
        bpy.context.view_layer.update()
        m = BT.H.matrix_world @ Vector((0, -.30, -.045))
        if pk < .5:
            A.pts(WR, [(-.75 + 1.0 * i / 22, 4.1, .735) for i in range(23)])
        elif sh < .02:
            tip = Vector((.92, 4.35, .835))
            d = (m - tip)
            L_ = d.length
            up = d.normalized()
            sd = Vector((.3, -.2, .9)).normalized()
            pts = wire(m, kk, L_ * (1 + .55 * kk), up, sd)
            A.pts(WR, [tuple(p) for p in pts])
        else:
            pts = wire(m, 1., 1.05, (.25 * math.sin(3 * t), 0, 1), (1, -.2, 0))
            A.pts(WR, [tuple(p) for p in pts])
        for o, i in SK_:
            e = (2.4 * t + i / 10) % 1
            o.location = (.92 + .4 * e * math.cos(2.4 * i), 4.35 + .3 * e * math.sin(2.4 * i), .84 + .35 * e - .5 * e * e) if .34 < u < .64 else (0, 0, -9)
        dolly(u, (-.65, 1.25, 1.25), (.35, 1.05, 1.45), (.25, 4.5, 1.05), (.15, 4.5, 1.20), lerp(28, 31, u), (.03, -.03))
        return {}
    return anim


def s_hook(S, T):
    """Burghi has pressed his face on the other side of the tube: the glass makes it broad; the hook comes down, misses, catches the handle; the bucket floats up past his eyes, his eyes ride up with it; plop, it is out; his jaw knocks on the bench."""
    P.air("room49", 1.15)
    room(0, 7.8, 4, False)
    hb(IVOR(), None, (0, 4.6, .62), (2.2, .55, .035), bevel=.015)
    pipe((.10, 4.25, .70), .25, 1.05)
    BK = bucket(None, 1.9)
    WR = K.tube("wre", [(0, 0, 0)] * 23, .013, STEEL(), None)
    BT = Crow(0, hat="bow")
    b = fug()
    C2 = [Crow(i + 3, hat=(None, "specs", "cap")[i]) for i in range(3)]
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        dn = ease(seg(u, .04, .22))
        ms = math.sin(PI * seg(u, .22, .34))
        ct = seg(u, .38, .42)
        up = ease(seg(u, .46, .76))
        z0 = 1.24
        zb = lerp(z0, 2.15, up)
        x_ = .10 + .07 * ms
        # the hook's own height: its bend sits at the handle when it has caught
        ztop = lerp(3.0, zb + .80, dn) - .05 * ms
        pts = wire((x_, 4.25, ztop), 1., 1.02, (0, 0, 1), (1, 0, 0))
        dz = zb + .0 - min(p.z for p in pts) if ct > 0 else 0
        A.pts(WR, [(p.x - .09, p.y, p.z + dz) for p in pts])
        BK.location = (.10 + .10 * up * 0, 4.25, zb)
        BK.rotation_euler = (0, .10 * math.sin(5 * t) * (up > 0) + .12 * ms * math.sin(24 * t), 0)
        BT.put(t, (.42, 4.30, 1.76), -.95, 1.05, (-.3, -.7 + .8 * up), lerp(-.6, .8, up), .1, .5 * (u > .80), .25 - .35 * up, 0, 0, .9)
        jaw_ = ease(seg(u, .78, .84))
        bu(T, t, lt, b, .02, 5.05, 0, z=.20 - .12 * jaw_, look=(0, lerp(-.6, .9, up)), wide=1.3 + .4 * up, brow=.5 + 1.1 * up, tilt=.05 * math.sin(4 * t), nod=lerp(.10, -.12, up), arms=(1.9, 1.9), blink=lt - 9)
        for i, c in enumerate(C2):
            x = (-1.55, -1.05, 1.55)[i]
            c.put(t, (x, 4.65, .655), aim((x, 4.65, .66), 0, (.1, 4.25, 1.5))[0], 1.0, (.3 * (-1) ** (i == 2), .3), .5, .7 * (u > .8) * abs(math.sin(8 * t + i)), .8 * (u > .8), -.1, 0, 0, .9)
        dolly(u, (-.35, .75, 1.25), (.25, .45, 1.55), (.0, 4.6, 1.20), (.05, 4.6, 1.52), lerp(29, 26, u), (-.03, .03))
        return {}
    return anim


def s_ten(S, T):
    """Ten tubes in a half circle like an organ; Ziad conducts: hook down, bucket up, a bell: one, two, three... nine lamps; the tenth bucket slips off, tumbles, the nuts roll; Betty looks to the left, to the right, picks them up from the floor and eats them: that counts too."""
    P.air("room49", 1.1)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    for i in range(15):
        a = PI * i / 14
        cyl((OLIV(), PETR())[i % 2], None, (5.2 * math.cos(a), 5.4 + 3.0 * math.sin(a), 2.2), .58, 5.)
    BK, WR, LP, XY = [], [], [], []
    for i in range(10):
        a = PI * (1.06 - .1244 * i)
        x, y = .15 + 2.05 * math.cos(a), 5.1 + 1.25 * math.sin(a)
        XY.append((x, y))
        cyl(O.WOOD(1), None, (x, y, .22), .24, .44)
        V.lathe("pip", [(.15, 0), (.15, .62), (.165, .63)], gls(), None, n=40).location = (x, y, .44)
        ring(STEEL(), None, (x, y, 1.06), .155, .010)
        BK.append(bucket(None, 1.1))
        WR.append(K.tube("wre", [(0, 0, 0)] * 23, .010, STEEL(), None))
        m = glow(f"n_tl{i}", (1, .74, .24), .03)
        ball(m, None, (x, y - .25, .30), .055)
        LP.append(m)
    F_ = [Crow(i, hat="bow" if i == 9 else (None, "specs", None, "cap", "tie")[i % 5]) for i in range(10)]
    z = ziad((.15, 4.35, 0))
    ST = cyl(IVOR(), None, (0, 0, 0), .009, .42)
    NT = [nut(None, (0, 0, -9), .7) for _ in range(3)]
    keylight(1.1, (0, 2.8, 1.8))

    def anim(t, lt, u):
        for i in range(10):
            x, y = XY[i]
            s_ = .04 + .066 * i
            up = ease(seg(u, s_, s_ + .10))
            zb = lerp(.80, 1.52, up)
            fl = seg(u, .76, .82) if i == 9 else 0
            BK[i].location = (x - .35 * fl, y - .35 * fl, lerp(zb, .30, fl ** 2))
            BK[i].rotation_euler = (0, .12 * math.sin(6 * t + i) * (up > 0) - 2.2 * fl, 0)
            pts = wire((x, y, zb + .60), 1., .74, (0, 0, 1), (1, 0, 0))
            dz = zb - min(p.z for p in pts)
            A.pts(WR[i], [(p.x - .065, p.y, p.z + dz) for p in pts])
            LP[i].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .03 + 2.0 * (u > s_ + .08) * (i < 9)
            if i < 9:
                F_[i].put(t, (x + .02, y + .12, 1.09), .3 * (x - .15) * -.6, .78, (0, -.4 + .6 * up), .6 * up - .2, .8 * (s_ + .08 < u < s_ + .14), .5 * (s_ + .08 < u < s_ + .16), .3 * (1 - up), 0, 0, .85)
            else:
                g = ease(seg(u, .86, .90))
                F_[9].put(t, (lerp(x, x - .42, g), lerp(y + .12, y - .45, g), lerp(1.09, .0, g) + .3 * math.sin(PI * g)), -.4 - .3 * g, .82, (.9 * math.sin(9 * t) * (.82 < u < .87), -.3), .6, 0, 0, .9 * max(0, math.sin(16 * t)) * (u > .92), 0, 0, 1.)
        for i, o in enumerate(NT):
            e = seg(u, .80, .86)
            o.location = (XY[9][0] - .40 - .14 * i * e, XY[9][1] - .55 - .10 * (i % 2), .035) if e > 0 else (0, 0, -9)
        g = u * 10
        w1, w2 = math.sin(2 * PI * g * .75), math.cos(2 * PI * g * .75)
        a_ = lerp(-.9, .9, u)
        zi(T, t, z, (.40 + .06 * w1, -.24, 1.22 + .14 * w2, .1, .1), (-.40 - .06 * w1, -.24, 1.18 - .10 * w2, -.1, .4), 1, yaw=a_ * .8, brows=.8 + .3 * w2, blink=lt - 1.5)
        z.rotation_euler = (0, 0, .25 * a_)
        ST.location, ST.rotation_euler = (.15 + .50 + .06 * w1, 4.06, 1.36 + .14 * w2), (0, .55 + .3 * w1, 0)
        dolly(u, (-.65, -.25, 1.75), (.75, -.05, 1.65), (-.05, 5, .98), (.30, 5, .98), 27, (.05, -.05))
        return {}
    return anim


def s_tin(S, T):
    """Burghi's kitchen: page 812 of a manual as thick as a bench, a tin with a ring pull; he turns it, knocks, uses drill, umbrella, his own head; shuts the book on it: it only gets flat; a crow at the window reaches in and lifts the ring: click."""
    P.air("room49", 1.15)
    room(4, 7.2, 3)
    hb(O.WOOD(1), None, (0, 4.5, .74), (1.9, .55, .04), bevel=.02)
    for x in (-1.75, 1.75):
        hb(O.WOOD(0), None, (x, 4.5, .36), (.05, .48, .36), bevel=.01)
    BO = K.empty("man", (-.95, 4.45, .78))
    hb(S0.TOM(), BO, (0, 0, .015), (.56, .36, .012), bevel=.006)
    for q in (-1, 1):
        hb(IVOR(), BO, (q * .27, 0, .10), (.26, .34, .08), (0, q * .10, 0), bevel=.01)
        for i in range(6):
            hb(INK(), BO, (q * .27, .22 - .085 * i, .186 - 0 * q), (.18, .008, .002), (0, q * .10, 0), bevel=0)
    PG = hb(IVOR(), None, (0, 0, 0), (.25, .33, .003), bevel=0)
    TN = K.empty("tnn", (0, 0, 0))
    cyl(STEEL(), TN, (0, 0, .13), .15, .26, n=60)
    cyl(MUST(), TN, (0, 0, .13), .152, .17, n=60)
    ball(S0.TOM(), TN, (0, -.150, .13), (.065, .012, .050))
    ring(STEEL(), TN, (0, 0, .262), .145, .010)
    LD = K.empty("tld", (0, .13, .266), TN)
    cyl(STEEL(), LD, (0, -.13, 0), .135, .008, n=50)
    RI = K.empty("tri", (0, -.20, .008), LD)
    ring(BRAS(), RI, (0, -.045, 0), .042, .008)
    TL = []
    e = K.empty("tl0", (0, 0, 0))
    cyl(STEEL(), e, (0, 0, .12), .02, .26)
    ball(S0.TOM(), e, (0, 0, .30), (.09, .07, .08))
    TL.append(e)
    e = K.empty("tl1", (0, 0, 0))
    cyl(O.WOOD(0), e, (0, 0, .30), .012, .60)
    K.prim("cone", "umb", OLIV(), e, loc=(0, 0, .28), radius1=.02, radius2=.07, depth=.40, vertices=16)
    TL.append(e)
    b = fug()
    C_ = Crow(0, hat="bow")
    keylight(1.1, (0, 2.8, 1.5))

    def anim(t, lt, u):
        h1 = .06 <= u < .26
        h2 = .26 <= u < .44
        hd = .44 <= u < .62
        w = abs(math.sin(9 * t))
        rat = .02 * math.sin(40 * t) * (h1 or h2 or hd)
        TN.location, TN.rotation_euler = (.48 + rat, 4.30, .78), (0, 0, .5 * math.sin(2 * t) * (u < .06))
        TL[0].location, TL[0].rotation_euler = ((.48 + rat, 4.30, 1.06 + .05 * w) if h1 else (1.5, 4.5, .78)), (0, 0 if h1 else 1.4, 30 * t if h1 else 0)
        TL[1].location, TL[1].rotation_euler = ((.48 + .02, 4.30, 1.06 + .16 * w) if h2 else (1.2, 4.7, .80)), (0, 0 if h2 else 1.5, .3)
        rp = seg(u, .02, .98)
        fl = (rp * 6) % 1
        PG.location = (-.95 + .25 * math.cos(PI * fl), 4.45, .97 + .25 * math.sin(PI * fl))
        PG.rotation_euler = (0, -PI * fl, 0)
        dw = .55 * w if hd else 0
        ap = ease(seg(u, .74, .82))
        bu(T, t, lt, b, lerp(.42, .02, seg(u, .62, .70)), 4.98, lerp(.0, .35, seg(u, .62, .70)), z=.16 - .12 * dw, look=(-.7 if u > .64 and u < .84 else .1 + .7 * (u > .84), -.6), wide=1.1 + .5 * (u > .86), brow=-.7 + 1.6 * (u > .84), tilt=.08 * math.sin(18 * t) * (h1 or h2), nod=.10 + .55 * dw, arms=(lerp(1.9, 2.3, w) if (h1 or h2) else 1.7, 1.6), blink=lt - 9)
        C_.put(t, (lerp(2.6, .98, ap), 4.38, .78), -1.05, 1.15, (-.3, -.3), .4, .0, .8 * (0 < ap < 1), .55 * math.sin(PI * seg(u, .82, .90)), 0, 0, .85)
        op = ease(seg(u, .86, .93))
        RI.rotation_euler = (1.2 * seg(u, .83, .87) - 0, 0, 0)
        LD.rotation_euler = (-1.9 * op, 0, 0)
        dolly(u, (-.55, .55, 1.55), (.55, .45, 1.45), (-.15, 4.6, 1.10), (.32, 4.6, 1.10), lerp(27, 29, u), (.04, -.04))
        return {}
    return anim
