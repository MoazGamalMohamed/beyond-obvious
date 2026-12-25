"""FILM 49, scene 6: a far quarter.

Lines: 0 B I shall flee to another quarter! nobody knows me there! | 1 Z and how far will you go? | 2 B a whole kilometre! | 3 Z not enough! the news has reached farther than that! | 4 B good morning, neighbours! I am new here! | 5 Z Burghi... do not look behind you! | 6 B there is one behind me... is there not? | 7 Z no: seventeen! | 8 B how did they arrive before me?! they have no car!"""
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
SOURCES = [(3, 3, "Royal Society")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_pack)), dict(t0=w(1) - .3, f=live(s_ruler)), dict(t0=w(2) - .3, f=live(s_tram)), dict(t0=w(3) - .3, f=live(s_table)),
            dict(t0=w(4) - .3, f=live(s_garden)), dict(t0=w(5) - .3, f=live(s_hedge)), dict(t0=w(6) - .3, f=live(s_spoon)), dict(t0=w(7) - .3, f=live(s_all)),
            dict(t0=w(8) - .3, f=live(s_car))]


def s_pack(S, T):
    """Burghi packs: a suitcase that will not shut; he jumps on it; it spits out a kettle, a rubber duck, a cactus; he jumps again: shut; his own scarf is caught in it and he drags the thing out of the picture backwards."""
    P.air("room49", 1.1)
    room(3)
    ring(K.pbr("n_rg2", (.42, .10, .035), .95, bump=.6), None, (.2, 4.5, .0), 1.2, .02)
    cyl(K.pbr("n_rg3", (.50, .32, .10), .95, bump=.6), None, (.2, 4.5, .002), 1.2, .008)
    SC = K.empty("sut", (0, 0, 0))
    hb(LEATHER(), SC, (0, 0, .17), (.52, .32, .17), bevel=.04)
    for x in (-.32, .32):
        hb(BRAS(), SC, (x, -.325, .17), (.035, .010, .17), bevel=.004)
    LD = K.empty("sld", (0, .32, .34), SC)
    hb(LEATHER(), LD, (0, -.32, .05), (.53, .33, .055), bevel=.04)
    for x in (-.32, .32):
        hb(BRAS(), LD, (x, -.655, .05), (.035, .010, .05), bevel=.004)
    hb(INK(), LD, (0, -.66, .03), (.10, .020, .018), bevel=.01)
    r = random.Random(2)
    CLO = [ball((S0.TOM(), MUST(), PETR(), IVOR(), OLIV())[i % 5], SC, (r.uniform(-.42, .42), r.uniform(-.24, .24), .36), (r.uniform(.12, .20), .12, .07), (0, 0, r.uniform(0, 3))) for i in range(12)]
    TH = []
    e = K.empty("th0", (0, 0, 0))
    V.lathe("th0", [(0, 0), (.13, 0), (.16, .10), (.11, .21), (0, .24)], STEEL(), e, n=40)
    K.tube("th0", [(-.12, 0, .09), (-.22, 0, .15), (-.24, 0, .21)], .02, STEEL(), e)
    TH.append(e)
    e = K.empty("th1", (0, 0, 0))
    ball(MUST(), e, (0, 0, .08), (.15, .10, .09))
    ball(MUST(), e, (-.09, 0, .20), .075)
    K.prim("cone", "th1", S0.TOM(), e, loc=(-.18, 0, .19), rot=(0, -PI / 2, 0), radius1=.035, radius2=.012, depth=.07, vertices=16)
    ball(INK(), e, (-.12, -.055, .225), .014)
    TH.append(e)
    e = K.empty("th2", (0, 0, 0))
    V.lathe("th2", [(0, 0), (.08, 0), (.11, .15), (0, .14)], K.pbr("n_ter", (.46, .17, .065), .8, bump=.3), e, n=30)
    ball(OLIV(), e, (0, 0, .27), (.075, .075, .16))
    TH.append(e)
    b = fug()
    C_ = Crow(0)
    keylight(1.1, (0, 2.8, 1.5))

    def anim(t, lt, u):
        j1, j2 = seg(u, .10, .24), seg(u, .56, .70)
        op = .95 - .75 * (.24 < u < .30) - (.93 * (u > .70))
        op = lerp(.95, .22, seg(u, .22, .24)) if u < .30 else lerp(.22, 1.0, seg(u, .30, .34)) if u < .68 else lerp(1.0, 0, seg(u, .68, .70))
        dr = ease(seg(u, .78, 1.))
        SC.location = (.25 + 1.5 * dr, 4.45, .02 * abs(math.sin(20 * t)) * (0 < dr < 1))
        SC.rotation_euler = (0, .05 * math.sin(18 * t) * (0 < dr < 1), 0)
        LD.rotation_euler = (-1.05 * op, 0, 0)
        for i, o in enumerate(CLO):
            o.location.z = .30 + .10 * op
        for i, E in enumerate(TH):
            e = seg(u, .31 + .03 * i, .50 + .03 * i)
            E.location = (.25 + (i - 1) * .35 + ((-1.35, 1.35, -.75)[i] - (i - 1) * .35) * e, 4.45 - (.35, .45, .75)[i] * e, .30 * (1 - e) + 1.5 * math.sin(PI * e))
            E.rotation_euler = (0, 2 * PI * e, 0)
            E.scale = ((.001 if e == 0 else 1.),) * 3
        jz = max(1.1 * math.sin(PI * j1) * (j1 < 1), 1.3 * math.sin(PI * j2) * (j2 < 1))
        on = .55 if (u > .24 and u < .31) or (u > .70 and u < .78) else 0
        thr = seg(u, .31, .40)
        x = lerp(-.95, .25, ease(max(seg(u, .10, .24) * (u < .31), seg(u, .56, .70)))) if u < .31 or u > .56 else lerp(.25, -.95, ease(thr))
        x = x + 1.5 * dr + .75 * ease(seg(u, .76, .80))
        z_ = max(jz, on * (1 - seg(u, .76, .80))) + (.9 * math.sin(PI * thr) if .31 < u < .40 else 0)
        bu(T, t, lt, b, x, 4.40, 0, z=z_, look=(.4 * (x < .25) - .5 * (dr > 0), -.4), wide=1.2, brow=.5 + .6 * (thr > 0 and thr < 1), tilt=.10 * math.sin(7 * t) - .12 * dr, arms=(1.8 + .9 * (z_ > .3), 1.8 + .9 * (z_ > .3)), blink=lt - 9)
        C_.put(t, (-1.9, 5.6, .02), .5, 1.05, (.6, .1), -.9, 0, 0, 0, 0, .4, .75)
        dolly(u, (-.35, .15, 1.45), (.45, -.05, 1.55), (.10, 4.5, .80), (.35, 4.5, .82), 23, (-.04, .04))
        return {}
    return anim


def s_ruler(S, T):
    """A town map as large as a carpet on the floor; Ziad walks over it with giant dividers, step by step; Burghi as a small tin counter is pushed along with a croupier's rake; every step makes a little pin flag."""
    P.air("room49", 1.1)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5.5, .05), bevel=0)
    room(0, 9.0, 3, False)
    hb(K.pbr("n_map", (.68, .52, .27), .9, bump=.25, bscale=5, col2=(.60, .43, .20), cscale=1.4), None, (0, 5.0, .004), (2.5, 1.9, .006), (0, 0, .04), bevel=0)
    r = random.Random(4)
    for i in range(7):
        hb((OLIV(), COPP(0), PETR())[i % 3], None, (r.uniform(-2.1, 2.1), r.uniform(3.5, 6.5), .012), (r.uniform(.15, .38), r.uniform(.12, .30), .002), (0, 0, r.uniform(-.3, .3)), bevel=.0)
    for i in range(6):
        y = 3.4 + .62 * i
        K.tube("rod", [(-2.4, y, .014), (-.8, y + .25 * math.sin(i), .014), (.9, y - .2 * math.sin(2 * i), .014), (2.4, y + .1, .014)], .022, IVOR(), None)
    K.tube("riv", [(-2.4, 5.9, .016), (-1.2, 5.2, .016), (.2, 5.4, .016), (1.3, 4.6, .016), (2.4, 4.4, .016)], .055, PETR(), None)
    for i in range(24):
        x, y = r.uniform(-2.2, 2.2), r.uniform(3.5, 6.5)
        E = K.empty("mhs", (x, y, .01))
        hb((IVOR(), MUST(), S0.TOM())[i % 3], E, (0, 0, .045), (.05, .045, .045), bevel=.004)
        K.prim("cone", "mhs", COPP(1), E, loc=(0, 0, .12), rot=(0, 0, PI / 4), radius1=.078, radius2=.002, depth=.07, vertices=4)
    DV = [K.empty("div", (0, 0, 0)) for _ in range(2)]
    for E in DV:
        cyl(BRAS(), E, (0, 0, -.62), .020, 1.25)
        K.prim("cone", "div", STEEL(), E, loc=(0, 0, -1.30), rot=(PI, 0, 0), radius1=.020, radius2=.002, depth=.12, vertices=12)
    HG = ball(BRAS(), None, (0, 0, 0), .055)
    FL = []
    for i in range(5):
        E = K.empty("pfl", (0, 0, 0))
        cyl(STEEL(), E, (0, 0, .12), .008, .24)
        hb(S0.TOM(), E, (.06, 0, .20), (.06, .004, .035), bevel=.0)
        FL.append(E)
    z = ziad()
    b = fug()
    b.scale = tuple(.42 * q for q in b.scale)
    RK = K.empty("rak", (0, 0, 0))
    hb(O.WOOD(0), RK, (0, 0, .04), (.025, .16, .035), bevel=.01)
    cyl(O.WOOD(1), RK, (-.55, 0, .30), .014, 1.25, (0, PI / 2 + .45, 0))
    C_ = Crow(0, hat="cap")
    keylight(1.1, (0, 2.8, 1.8))

    def anim(t, lt, u):
        n = 4 * u
        i, e = int(min(3.999, n)), n - int(min(3.999, n))
        L_ = .62
        k = ease(e)
        p0 = -1.35 + L_ * i
        # one leg stands at p0 + L_, the other swings from p0 to p0 + 2 L_
        f1, f2 = Vector((p0 + L_, 4.55, 0)), Vector((p0 + 2 * L_ * k, 4.55 - .35 * math.sin(PI * k), .16 * math.sin(PI * k)))
        hd = (f1 + f2) / 2 + Vector((0, .05, 1.30))
        HG.location = hd
        for E, f in zip(DV, (f1, f2)):
            d = (f - hd).normalized()
            E.location, E.rotation_euler = hd, (-d).to_track_quat("Z", "Y").to_euler()
        for j, E in enumerate(FL):
            on = seg(n, j - .1, j + .1)
            E.location = (-1.35 + L_ * j, 4.55, .02 + .3 * (1 - on)) if on > 0 else (0, 0, -9)
        z.location, z.rotation_euler = (hd.x - .28, 5.05, .02 * abs(math.sin(6 * t))), (0, 0, .25)
        zi(T, t, z, (hd.x - z.location.x, hd.y - 5.05 + .02, hd.z, .1, .1), (hd.x - z.location.x - .10, hd.y - 5.05, hd.z - .08, -.1, .1), 1, yaw=.30, pitch=.28, brows=.6, blink=lt - 1.4)
        x = lerp(-.55, 1.45, ease(u))
        bu(T, t, lt, b, x, 3.95, .20, z=.02, look=(-.6, .8), wide=1.2, brow=1.0, tilt=.12 * math.sin(9 * t), arms=(1.6, 1.6), blink=lt - 9)
        RK.location = (x - .20, 3.95, .02)
        C_.put(t, (2.05, 5.6, .02), -.5, 1.05, (-.4, -.1), -1., 0, 0, .15, 0, -.2)
        dolly(u, (-.35, .35, 2.35), (.65, .55, 1.95), (-.15, 4.7, .55), (.35, 4.7, .60), 24, (.05, -.05))
        return {}
    return anim


def s_tram(S, T):
    """A tram from the side, the wall cut away: Burghi with his suitcase on a bench beside a lady with a hat box; houses fly past outside; he counts the stops on his claws; behind him, in the back row, all the passengers with newspapers have yellow feet."""
    P.air("dusk49", 1.05)
    TR = K.empty("trm", (0, 0, 0))
    m, cr = S0.TOM(), IVOR()
    hb(m, TR, (0, 5.7, .62), (2.9, .05, .40), bevel=.03)
    hb(cr, TR, (0, 5.7, 2.22), (2.9, .06, .10), bevel=.03)
    for i in range(6):
        hb(cr, TR, (-2.85 + 1.14 * i, 5.7, 1.55), (.05, .05, .62), bevel=.01)
    hb(O.WOOD(1), TR, (0, 4.9, .10), (2.9, .95, .06), bevel=.02)
    hb(m, TR, (0, 4.0, .05), (2.95, .05, .12), bevel=.03)
    hb(cr, TR, (0, 4.9, 2.36), (3.0, .98, .05), bevel=.04)
    for i in range(5):
        cyl(INK(), TR, (-2.2 + 1.1 * i, 4.6, -.10), .16, .06, (PI / 2, 0, 0))
    hb(O.WOOD(0), TR, (0, 5.45, .56), (2.6, .20, .04), bevel=.02)
    hb(O.WOOD(0), TR, (0, 5.62, .86), (2.6, .03, .22), bevel=.02)
    hb(O.WOOD(0), TR, (.2, 4.62, .50), (.95, .20, .04), bevel=.02)
    for x in (-.6, 1.0):
        hb(INK(), TR, (x, 4.62, .30), (.03, .16, .18), bevel=.01)
    ST = []
    for i in range(7):
        e = K.empty("str", (-2.3 + .75 * i, 4.75, 2.28), TR)
        hb(LEATHER(), e, (0, 0, -.12), (.014, .006, .12), bevel=.0)
        ring(IVOR(), e, (0, 0, -.30), .06, .010, (PI / 2, 0, 0))
        ST.append(e)
    F_ = [Crow(i) for i in range(6)]
    NP = []
    for i in range(6):
        E = K.empty("nws", (0, 0, 0), TR)
        for q in (-1, 1):
            hb(IVOR(), E, (q * .125, 0, 0), (.125, .004, .20), (0, 0, q * .22), bevel=0)
            for j in range(5):
                hb(INK(), E, (q * .125, -.012, .12 - .055 * j), (.09, .002, .006), (0, 0, q * .22), bevel=0)
        NP.append(E)
    b = fug()
    la = Z.folk("lady", (.95, 4.72, .10), 0, .92)
    HB = K.empty("hbx", (.95, 4.35, .60), TR)
    cyl(MUST(), HB, (0, 0, .10), .17, .20)
    cyl(S0.TOM(), HB, (0, 0, .21), .18, .05)
    SC = K.empty("sut", (0, 0, 0), TR)
    hb(LEATHER(), SC, (0, 0, .17), (.30, .11, .17), bevel=.03)
    K.tube("sut", [(-.08, 0, .34), (-.08, 0, .40), (.08, 0, .40), (.08, 0, .34)], .014, INK(), SC)
    keylight(1.05, (0, 2.8, 1.5))
    li = K.light("AREA", (0, 4.6, 2.25), 40, (1, .80, .46), 2.2, tgt=(0, 4.9, .6))
    assert li

    def anim(t, lt, u):
        jg = .012 * math.sin(17 * t) + .010 * math.sin(11 * t)
        TR.location, TR.rotation_euler = (0, 0, jg), (0, .008 * math.sin(3 * t), 0)
        for i, e in enumerate(ST):
            e.rotation_euler = (0, .25 * math.sin(3 * t + .3 * i), 0)
        for i, c in enumerate(F_):
            x = -2.35 + .92 * i
            pk = ease(seg(u, .55 + .05 * i, .62 + .05 * i)) * (1 - ease(seg(u, .86, .92)))
            c.put(t, (x, 5.42, .60 + jg), 0, 1.15, (aim((x, 5.4, .6), 0, (-.15, 4.6, 1.2))[0] * .7, -.2), -1., 0, 0, 0, 0, 0, .9)
            NP[i].location, NP[i].rotation_euler = (x, 5.08, 1.06 - .26 * pk), (-.10, .03 * math.sin(2 * t + i), 0)
        bu(T, t, lt, b, -.05, 4.66, .05, z=.38 + jg, look=(.1 + .3 * math.sin(1.5 * t), .1), wide=1.0, brow=.7, tilt=.06 * math.sin(3 * t), arms=(1.5, 2.2 + .25 * math.sin(6 * t)), blink=lt - 1.2)
        la.R.location.z = .10 + jg
        la.pose(t, (-.6, 0), .9, .3, -.2, .0, blink=lt - .9, a=(.20, -.42, .74), b=(-.20, -.42, .74))
        SC.location = (-.62, 4.35, .16)
        for i, h in enumerate(HO_):
            h.location = (((1.55 * i - 3.6 * t) % 18.6) - 9.3, 8.3, -.4)
        dolly(u, (-.75, -.15, 1.35), (.35, .15, 1.45), (-.25, 4.8, 1.05), (.05, 4.8, 1.12), lerp(23, 27, u), (.03, -.03))
        return {}
    HO_ = [T0.house((0, 0, -9), 1.5, i % 5, 0, 1.)[0] for i in range(12)]
    return anim


def s_table(S, T):
    """A model town under glass lamps; Ziad pulls a string from the middle: a kilometre, a small ring of light; then he lets go of the switch: the glow runs on over the edge of the ring, house by house to the end of the table and the crow that carries it is already sitting on his shoulder."""
    P.air("dusk49", .75)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5.5, .05), bevel=0)
    room(1, 8.6, 4, False)
    cyl(O.WOOD(1), None, (.35, 4.9, .74), 1.75, .10, n=100)
    cyl(OLIV(), None, (.35, 4.9, .795), 1.66, .012, n=100)
    cyl(O.WOOD(0), None, (.35, 4.9, .35), .30, .70)
    r = random.Random(6)
    LH, XY = [], []
    gl = []
    for i in range(60):
        a, R_ = 2.4 * i, 1.55 * math.sqrt((i + .5) / 60)
        x, y = .35 + R_ * math.cos(a), 4.9 + R_ * math.sin(a)
        E = K.empty("mhs", (x, y, .80))
        s_ = r.uniform(.85, 1.25)
        E.scale = (s_,) * 3
        hb((IVOR(), MUST(), K.pbr("n_trm", (.46, .24, .11), .8))[i % 3], E, (0, 0, .075), (.065, .055, .075), bevel=.004)
        K.prim("cone", "mhs", (COPP(0), PETR(), S0.TOM())[i % 3], E, loc=(0, 0, .195), rot=(0, 0, PI / 4), radius1=.105, radius2=.002, depth=.10, vertices=4)
        m = glow(f"n_w{i}", (1, .66, .20), .02)
        for q in (-1, 1):
            hb(m, E, (q * .027, -.057, .08), (.014, .003, .020), bevel=0)
        gl.append((m, R_))
        XY.append((x, y))
    rg = ring(glow("n_kmr", (1, .74, .28), 1.3), None, (.35, 4.9, .84), .72, .010)
    F_ = [Crow(i, hat=(None, "cap", None, "specs", None)[i % 5]) for i in range(9)]
    b = fug()
    b.scale = tuple(.24 * q for q in b.scale)
    z = ziad((-1.95, 4.75, 0))
    LT = K.light("POINT", (.35, 4.7, 2.6), 60, (1, .78, .42), .2)
    keylight(.75, (0, 2.8, 1.6))
    assert LT

    def anim(t, lt, u):
        R0 = 2.2 * ease(seg(u, .10, .92))
        for i, (m, R_) in enumerate(gl):
            on = ease(seg(R0, R_, R_ + .15))
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .02 + 1.5 * on
        k = .4 + .6 * ease(seg(u, .0, .12))
        rg.scale = (k, k, 1)
        for i, c in enumerate(F_[:8]):
            a = .6 + 2 * PI * i / 8
            R_ = (.55, 1.0, 1.45)[i % 3]
            on = ease(seg(R0, R_, R_ + .25))
            x, y = .35 + R_ * math.cos(a), 4.9 + R_ * math.sin(a)
            c.put(t, (x, y, 1.02 + .5 * (1 - on)) if on > .02 else (0, 0, -9), .4 * math.sin(i), .34, (0, .1), -1., .9 * abs(math.sin(8 * t + i)) * on, .5, 0, 0, 0, .9)
        w = math.sin(3 * t)
        z.rotation_euler = (0, 0, .45)
        zi(T, t, z, (.52, -.10, 1.18 + .06 * w, .1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45 - .9 * ease(seg(u, .84, .92)), pitch=.12, brows=.8, blink=lt - 1.8)
        F_[8].put(t, (-2.13, 4.80, lerp(2.6, 1.335, ease(seg(u, .66, .78)))) if u > .64 else (0, 0, -9), .5, .62, (.3, .2), -.6, 0, 0, 0, 0, .3 * math.sin(2 * t), .8, 1 - seg(u, .74, .79))
        a = lerp(-.4, .9, u)
        bu(T, t, lt, b, .35 + .72 * math.cos(a) * k, 4.9 - .62 * math.cos(a * .5) * k - .02, .2, z=.82, look=(0, .3), wide=1.3, brow=1.2, tilt=.10 * math.sin(8 * t), arms=(1.8, 1.8), blink=lt - 9)
        dolly(ease(u), (-.65, .35, 1.95), (.65, .75, 1.85), (-.15, 4.8, .98), (.15, 4.8, .95), 25, (-.04, .05))
        return {}
    return anim


def s_garden(S, T):
    """A new house in the morning sun, a picket fence, everything polished; Burghi in his granny scarf opens the gate, waters flowers, bows left and right; behind the hedges of the neighbours only tea cups can be seen, lifted to greet: held by black claws."""
    P.air("park49", 1.2)
    ground((.17, .20, .055), (.22, .17, .050), amp=.0, seed=1)
    T0.house((-.2, 7.4, 0), 2.0, 1, 0, .5)
    T0.house((-4.0, 8.4, 0), 1.9, 3, 0, .5)
    T0.house((3.7, 8.2, 0), 1.9, 4, 0, .5)
    hb(K.pbr("n_pth", (.42, .31, .16), .95, bump=.8, bscale=12), None, (-.2, 5.3, .0), (.42, 1.7, .012), bevel=0)
    for i in range(29):
        x = -4.2 + .30 * i
        if abs(x + .2) < .42:
            continue
        hb(IVOR(), None, (x, 4.0, .30), (.055, .018, .30), bevel=.008)
        K.prim("cone", "pck", IVOR(), None, loc=(x, 4.0, .64), rot=(0, 0, PI / 4), radius1=.075, radius2=.003, depth=.10, vertices=4).scale = (1, .35, 1)
    for x in (-2.4, 2.25):
        hb(IVOR(), None, (x, 4.025, .40), (1.85, .012, .035), bevel=.004)
    GT = K.empty("gat", (-.62, 4.0, 0))
    for i in range(3):
        hb(IVOR(), GT, (.12 + .28 * i, 0, .32), (.055, .018, .30), bevel=.008)
    hb(IVOR(), GT, (.40, .02, .40), (.40, .012, .035), bevel=.004)
    HG = []
    for q in (-1, 1):
        for i in range(14):
            ball(OLIV(), None, (q * (1.45 + .22 * (i % 7)), 5.4 + .15 * (i // 7), .38 + .32 * (i // 7)), (.26, .24, .26))
    CP = []
    for i, x in enumerate((-2.35, -1.60, 1.55, 2.35)):
        E = K.empty("cup", (x, 5.25, 0))
        V.lathe("cup", [(0, 0), (.05, 0), (.105, .12), (.095, .12), (.045, .015), (0, .015)], (IVOR(), S0.TOM(), MUST(), IVOR())[i], E, n=36)
        ring(BRAS(), E, (.115, 0, .065), .038, .009, (PI / 2, 0, 0))
        for j in (-1, 0, 1):
            K.tube("clw", [(.17 + .02 * j, .02, -.06), (.17 + .03 * j, -.01, .05), (.12, -.045, .07 + .025 * j)], .013, FEAT(0), E, [1.2, 1, .5])
        CP.append(E)
        HG.append(x)
    FLW = []
    for i in range(10):
        x = -1.9 + .42 * i
        if abs(x + .2) < .45:
            continue
        E = K.empty("fwr", (x, 4.45, 0))
        K.tube("fwr", [(0, 0, 0), (.02, 0, .22), (0, 0, .42)], .012, OLIV(), E)
        for j in range(7):
            a = 2 * PI * j / 7
            ball((S0.TOM(), MUST(), COPP(3))[i % 3], E, (.055 * math.cos(a), -.01, .45 + .055 * math.sin(a)), (.036, .012, .024), (0, -a, 0))
        ball(LEATHER(), E, (0, -.02, .45), .025)
        FLW.append(E)
    b = fug(False)
    disguise("gran")
    CN = K.empty("can", (0, 0, 0))
    V.lathe("can", [(0, 0), (.12, 0), (.12, .22), (.10, .23), (0, .20)], PETR(), CN, n=40)
    K.tube("can", [(-.11, 0, .05), (-.24, 0, .17), (-.32, 0, .26)], .020, PETR(), CN)
    K.prim("cone", "can", BRAS(), CN, loc=(-.35, 0, .285), rot=(0, -PI / 4 * 1.1, 0), radius1=.018, radius2=.055, depth=.06, vertices=20)
    K.tube("can", [(.11, 0, .19), (.22, 0, .17), (.20, 0, .05), (.11, 0, .04)], .014, PETR(), CN)
    DR_ = [ball(K.pbr("n_wtr", (.55, .60, .40), .05, alpha=.6, coat=1.), None, (0, 0, -9), .014) for _ in range(20)]
    keylight(1.15, (0, 2.8, 1.5))
    assert HG

    def anim(t, lt, u):
        GT.rotation_euler = (0, 0, 1.5 * ease(seg(u, .02, .14)))
        o = ease(seg(u, .04, .20))
        bw = math.sin(PI * seg(u, .30, .46)) + math.sin(PI * seg(u, .54, .70))
        yw = .5 * ease(seg(u, .26, .32)) - 1.0 * ease(seg(u, .48, .55)) + .5 * ease(seg(u, .72, .78))
        x = -.2 + .10 * math.sin(2 * t)
        bu(T, t, lt, b, x, lerp(5.6, 3.95, o), yw, z=0, look=(.3 * math.sin(2 * t), .0), wide=1.0, brow=1.1, tilt=.12 * math.sin(4 * t), nod=.30 * bw, arms=(1.6 + .4 * bw, 1.9), blink=lt - 1.1)
        cx, cy = x - .42, lerp(5.3, 3.72, o)
        CN.location, CN.rotation_euler = (cx, cy, .66 + .03 * math.sin(4 * t)), (0, -.35, 0)
        for i, d in enumerate(DR_):
            e = (1.8 * t + i / 20) % 1
            d.location = (cx - .42 - .22 * e, cy + .02 * math.sin(9 * i), .84 - .80 * e ** 1.6)
        for i, E in enumerate(CP):
            r_ = ease(seg(u, (.30, .36, .56, .62)[i], (.36, .42, .62, .68)[i])) * (1 - ease(seg(u, .84, .92)))
            E.location.z = lerp(.35, 1.02, r_) + .02 * math.sin(4 * t + i)
            E.rotation_euler = (0, -.35 * r_ * (1 + .4 * math.sin(3 * t + i)), 0)
        for i, E in enumerate(FLW):
            E.rotation_euler = (0, .08 * math.sin(2 * t + i), 0)
        dolly(u, (-.75, .35, 1.25), (.55, .05, 1.45), (-.15, 4.8, .92), (-.05, 4.8, .98), lerp(26, 24, u), (-.04, .04))
        return {}
    return anim


def s_hedge(S, T):
    """From inside the hedge: a periscope, a leaf hat: Ziad crouches there with a tin-can telephone and whispers; through the hole in the leaves one sees Burghi far away in the garden, happy; behind him on the fence the tails settle, one by one."""
    P.air("park49", 1.1)
    ground((.17, .20, .055), (.22, .17, .050), amp=.0, seed=1)
    T0.house((2.0, 11.5, 0), 2.3, 1, 0, .5)
    r = random.Random(9)
    LF = []
    for i in range(620):
        a, R_ = r.uniform(0, 2 * PI), r.uniform(0, 3.4)
        x, z_ = -1.0 + 1.5 * R_ * math.cos(a), 1.0 + R_ * math.sin(a)
        if ((x - 1.05) / 1.15) ** 2 + ((z_ - 1.1) / .82) ** 2 < 1 or (-1.35 < x < -.2 and z_ < 1.75):
            continue
        LF.append((ball(OLIV() if i % 4 else COPP(2), None, (x, 3.6 + r.uniform(-.25, .25), z_), (.125, .012, .070), (r.uniform(-.5, .5), r.uniform(-1.5, 1.5), 0)), i))
    for i in range(15):
        hb(IVOR(), None, (-.3 + .32 * i, 8.4, .38), (.06, .02, .38), bevel=.008)
    hb(IVOR(), None, (2.0, 8.42, .52), (2.4, .012, .04), bevel=0)
    F_ = [Crow(i) for i in range(6)]
    b = fug()
    z = ziad((-.80, 4.0, -.42))
    H_ = K.empty("lfh", (0, 0, 0))
    for i in range(16):
        ball(OLIV() if i % 3 else COPP(1), H_, (.13 * math.cos(2.4 * i), .13 * math.sin(2.4 * i), .02 + .05 * (i % 3)), (.10, .012, .055), (.5 * math.sin(i), .9 * math.cos(2 * i), 2.4 * i))
    TN = K.empty("tin", (0, 0, 0))
    cyl(STEEL(), TN, (0, 0, 0), .055, .13, (0, PI / 2, 0))
    ring(S0.TOM(), TN, (0, 0, 0), .056, .008, (0, PI / 2, 0))
    SG = K.tube("sgr", [(0, 0, 0)] * 12, .005, IVOR(), None)
    keylight(1.0, (0, 2.8, 1.4))

    def anim(t, lt, u):
        for o, i in LF:
            o.rotation_euler.x = .3 * math.sin(1.7 * t + i)
        for i, c in enumerate(F_):
            s_ = seg(u, .20 + .11 * i, .30 + .11 * i)
            x = (1.35, 2.05, .70, 2.70, .15, 3.3)[i]
            c.put(t, (x + 1.5 * (1 - ease(s_)), 8.4 + 1.2 * (1 - s_), .78 + 1.6 * (1 - ease(s_))) if s_ > 0 else (0, 0, -9), 0, 1.25, (.0, -.1), -1., 0, 0, 0, 0, aim((x, 8.4, .8), 0, (1.35, 7.2, 1))[0] * .6, .85, 1 - seg(s_, .7, 1.))
        bu(T, t, lt, b, 1.35, 7.1, 0, z=0, look=(-.2, .3), wide=1.0, brow=1.1, tilt=.15 * math.sin(3 * t), arms=(2.2 + .3 * math.sin(5 * t), 1.6), blink=lt - 1.)
        m = Vector((-.62, 3.72, .94))
        zi(T, t, z, (.16, -.28, 1.36, .1, .2), (-.24, -.22, 1.20 + .02 * math.sin(3 * t), -.2, .5), 1, yaw=.35 + .35 * math.sin(1.7 * t), pitch=.03, brows=1.1, blink=lt - 1.5)
        H_.location = (-.82, 3.98, 1.36)
        TN.location = m
        p, q = m + Vector((.07, 0, 0)), Vector((1.5, 7.1, .9))
        A.pts(SG, [p.lerp(q, j / 11) - Vector((0, 0, .10 * math.sin(PI * j / 11))) + Vector((0, 0, .01 * math.sin(30 * t + 2 * j))) for j in range(12)])
        dolly(u, (-.25, .45, 1.25), (.45, .75, 1.20), (.10, 4.8, 1.08), (.45, 4.8, 1.05), lerp(26, 29, u), (.03, -.04))
        return {}
    return anim


def s_spoon(S, T):
    """Very close: Burghi does not turn; slowly he lifts a tea spoon; in its hollow the garden stands on its head and in it one crow; he breathes on it, wipes: two; wipes again: four."""
    P.air("park49", 1.1)
    hb(IVOR(), None, (0, 7.5, .5), (6, .02, .5), bevel=0)
    for i in range(22):
        ball(OLIV() if i % 3 else COPP(1), None, (-4.4 + .42 * i, 8.0, 1.0 + .25 * math.sin(2 * i)), (.42, .3, .40))
    b = fug(False)
    SP = K.empty("spn", (0, 0, 0))
    ball(STEEL(), SP, (0, .035, .0), (.42, .06, .54))
    cyl(K.pbr("n_spg", (.72, .60, .30), .25, emit=(1, .72, .32), es=.30, coat=1.), SP, (0, -.022, 0), .36, .012, (PI / 2, 0, 0)).scale = (1, 1.28, 1)
    K.tube("spn", [(0, .03, -.50), (0, .05, -.66), (0, .06, -1.05), (0, .07, -1.5)], .045, STEEL(), SP, [1.5, .8, .8, 1.4])
    for i in range(7):
        hb(IVOR(), SP, (-.24 + .08 * i, -.034, .22), (.018, .003, .085), bevel=0)
    hb(IVOR(), SP, (0, -.035, .20), (.28, .003, .012), bevel=0)
    F_ = [Crow(i, hat=(None, "specs", None, "cap")[i]) for i in range(4)]
    for c in F_:
        c.E.parent = SP
    RG = hb(S0.TOM(), None, (0, 0, -9), (.20, .05, .16), bevel=.05)
    CLW = ball(S0.TOM(), None, (0, 0, -9), .08)
    keylight(1.1, (0, 2.8, 1.4))

    def anim(t, lt, u):
        r_ = ease(seg(u, .06, .24))
        n = 1 if u < .46 else 2 if u < .70 else 4
        SP.location = (.62, 3.45, lerp(-.2, 1.16, r_) + .01 * math.sin(2 * t))
        SP.rotation_euler = (0, .08 * math.sin(1.4 * t), -.18)
        PL = {1: [(0, 0)], 2: [(-.12, 0), (.12, 0)], 4: [(-.18, .02), (-.06, -.03), (.06, .02), (.18, -.03)]}[n]
        for i, c in enumerate(F_):
            if i < n:
                x, z_ = PL[i]
                c.put(t, (x, -.10, .10 + z_), 0, .36 if n < 4 else .30, (0, -.2), -1., 0, 0, 0, 0, 0, .9)
                c.E.rotation_euler = (0, PI, 0)
            else:
                c.put(t, (0, 0, -20))
        wp = .40 < u < .47 or .64 < u < .71
        RG.location = (.62 + .20 * math.sin(28 * t), 3.18, 1.16 + .16 * math.cos(28 * t)) if wp else (0, 0, -9)
        RG.rotation_euler = (0, .4 * math.sin(28 * t), 0)
        CLW.location = (.62 + .20 * math.sin(28 * t), 3.24, 1.02 + .16 * math.cos(28 * t)) if wp else (0, 0, -9)
        bu(T, t, lt, b, -.42, 4.15, .12, z=.10, look=(.85, .0), wide=1.2 + .4 * (n > 1), brow=.6 + .4 * n * .6, tilt=.03 * math.sin(26 * t) * (u > .5), arms=(2.0, 1.5), blink=lt - 9)
        dolly(ease(u), (-.15, .85, 1.25), (.15, 1.35, 1.28), (.05, 3.9, 1.14), (.22, 3.8, 1.16), 30, (.02, -.02))
        return {}
    assert T
    return anim


def s_all(S, T):
    """The camera swings round and rises: seventeen: on the fence, the roof, the letter box, the watering can, the washing line, the chimney; and the seventeenth on Burghi's own granny scarf."""
    P.air("park49", 1.15)
    ground((.17, .20, .055), (.22, .17, .050), amp=.0, seed=1)
    ridge(6.8, 1.9, 2.05, 0)
    hb(K.pbr("n_hsw", (.62, .44, .20), .9, bump=.5), None, (0, 6.9, .65), (1.6, .5, .75), bevel=0)
    for x in (-.95, .95):
        hb(glow("n_wnl", (1, .74, .34), .8), None, (x, 6.39, .72), (.24, .01, .28), bevel=0)
        hb(IVOR(), None, (x, 6.38, .72), (.015, .012, .28), bevel=0)
    hb(S0.TOM(), None, (0, 6.39, .55), (.27, .02, .55), bevel=.01)
    chimney((1.2, 6.85, 1.95), .55, .9)
    for i in range(27):
        x = -3.9 + .30 * i
        hb(IVOR(), None, (x, 5.35, .30), (.055, .018, .30), bevel=.008)
    hb(IVOR(), None, (0, 5.375, .40), (4.0, .012, .035), bevel=0)
    cyl(O.WOOD(0), None, (-2.1, 4.7, .45), .035, .9)
    hb(S0.TOM(), None, (-2.1, 4.65, .98), (.15, .22, .12), bevel=.05)
    CN = K.empty("can", (1.15, 4.0, 0))
    V.lathe("can", [(0, 0), (.14, 0), (.14, .28), (0, .27)], PETR(), CN, n=40)
    K.tube("can", [(-.13, 0, .06), (-.28, 0, .20), (-.36, 0, .32)], .022, PETR(), CN)
    cyl(O.WOOD(0), None, (2.5, 5.0, .8), .04, 1.6)
    b = fug(False)
    disguise("gran")
    PL = [(-2.7, 5.35, .60, 0), (-2.1, 5.35, .60, 0), (-1.5, 5.35, .60, 0), (1.5, 5.35, .60, 0), (2.1, 5.35, .60, 0), (.9, 5.35, .60, 0), (-.9, 5.35, .60, 0),
          (-2.1, 4.62, 1.10, .4), (1.15, 4.0, .28, -.4), (2.5, 5.0, 1.6, -.4), (1.2, 6.75, 2.75, -.2), (-1.4, 6.8, 2.16, 0), (-.75, 6.8, 2.16, 0), (-.1, 6.8, 2.16, 0), (.5, 6.8, 2.16, 0), (-1.15, 3.95, .0, .6), (0, 0, 0, 0)]
    F_ = Flock(17, 5, (None, "specs", None, "cap", None, None, "bow", "tie", None))
    keylight(1.15, (0, 2.8, 1.6))

    def anim(t, lt, u):
        ps = [list(p) for p in PL]
        sq = seg(u, .72, .78)
        bz = .0
        bu(T, t, lt, b, .05, 4.15, 0, z=bz, look=(.9 * math.sin(2.2 * t) * (u < .72), .9 * sq), wide=1.4 + .3 * sq, brow=1.5, tilt=.04 * math.sin(28 * t), arms=(1.4, 1.4), blink=lt - 9)
        ps[16] = [.05, 4.12, lerp(3.2, 1.58, ease(sq)), 0]
        F_.put(t, [tuple(p) for p in ps], .95, gaze=(.05, 4.1, 1.1), nod=.05)
        F_.C[16].put(t, ps[16][:3], 0, .82, (0, -.7), -1., .8 * (u > .85) * abs(math.sin(9 * t)), 0, .35, 0, 0, .9, 1 - sq)
        k = ease(seg(u, .0, .75))
        dolly(k, (.15, 1.45, 1.15), (-.35, -1.0, 1.85), (.0, 4.4, 1.02), (.0, 5.2, 1.22), lerp(28, 25, k), (.05, -.05))
        return {}
    return anim


def s_car(S, T):
    """They have no car? Hoot, hoot: a mustard car drives through the picture: a crow with cap at the wheel, one with specs reads the map, three on the roof rack with Burghi's own suitcase; it brakes, lets a snail cross, hoots, and drives on; Burghi's jaw drops to the ground."""
    P.air("park49", 1.2)
    T0.cobbles((14, 1.3), 4.35)
    hb(K.pbr("n_grs", (.17, .20, .055), .95, bump=1.2, bscale=14), None, (0, 8, -.09), (14, 7, .04), bevel=0)
    T0.street(8.2, 9, 21, -6.0, 1.45, .4, .25, 0)
    for i in range(7):
        ball(OLIV(), None, (-4.8 + 1.6 * i, 6.6, .30), (.55, .3, .38))
    CA = Car(MUST())
    for x in (-.25, .40):
        hb(STEEL(), CA.E, (x, 0, .77), (.015, .30, .015), bevel=0)
    SC = K.empty("sut", (.08, .0, .79), CA.E)
    hb(LEATHER(), SC, (0, 0, .11), (.24, .15, .11), bevel=.03)
    F_ = [Crow(i, hat=("cap", "specs", None, "bow", "tie")[i]) for i in range(5)]
    MP = K.empty("map", (0, 0, 0))
    for i in range(4):
        hb((IVOR(), MUST())[i % 2], MP, (-.09 + .06 * i, 0, 0), (.032, .003, .09), (0, 0, .5 * (-1) ** i), bevel=0)
    SN = K.empty("snl", (0, 0, 0))
    ball(OLIV(), SN, (0, 0, .03), (.13, .035, .030))
    ball(COPP(1), SN, (.02, 0, .09), (.075, .05, .075))
    for y in (-.012, .012):
        K.tube("snl", [(-.10, y, .04), (-.13, y * 1.6, .12)], .006, OLIV(), SN)
        ball(IVOR(), SN, (-.13, y * 1.6, .125), .014)
    b = fug(False)
    disguise("gran")
    PF = [ball(IVOR(), None, (0, 0, -9), .05) for _ in range(6)]
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        a, c_ = ease(seg(u, .0, .34)), seg(u, .66, 1.) ** 2
        cx = lerp(4.4, .55, a) - 5.2 * c_
        br = math.exp(-((u - .33) / .025) ** 2)
        CA.put(t, (cx, 4.25, .0), 0, 1.12, -cx / .16, br)
        CA.E.rotation_euler = (0, -.05 * br + .04 * (c_ > 0) * (1 - c_), 0)
        hk = .37 < u < .42 or .46 < u < .54
        s_ = 1.12
        F_[0].put(t, (cx - .18, 4.0, .46), -1.0, .62, (-.3, -.3), -1., .9 * hk, 0, 0, 0, 0)
        F_[1].put(t, (cx + .28, 4.0, .46), -.7, .60, (-.2, -.7), .5, 0, 0, .1, 0, .2 * math.sin(2 * t))
        for i in range(2, 5):
            F_[i].put(t, (cx + .09 * s_ + (-.30, .02, .34)[i - 2], 4.25, (.80, 1.0 + .13, .80)[i - 2] * s_), -.8, .62, (-.4, 0), .2, 0, .5 * (c_ > 0 or a < 1), 0, .10 * math.sin(7 * t + i), 0)
        MP.location = (cx + .16, 3.72, .82)
        SN.location, SN.scale = (lerp(-.35, -.75, u), lerp(3.75, 4.75, ease(seg(u, .10, .70))), .03), (1.2,) * 3
        SN.rotation_euler = (0, 0, -PI / 2 + .3)
        for i, o in enumerate(PF):
            e = (1.5 * t + i / 6) % 1
            o.location, o.scale = (cx + .95 + .5 * e, 4.25, .22 + .35 * e), (.03 + .06 * e,) * 3
        w = seg(u, .58, .64)
        bu(T, t, lt, b, -1.35, 5.45, lerp(.6, -.5 if cx < -1.2 else .3, ease(c_)), z=0, look=(max(-.9, min(.9, .5 * (cx + 1.35))), -.2), wide=1.4 + .3 * w, brow=1.5, tilt=.05 * math.sin(20 * t), arms=(1.6 + .8 * w, 1.6 + .8 * w), blink=lt - 9)
        dolly(u, (.65, -.25, 1.15), (-.25, .05, 1.35), (.0, 4.7, .82), (-.15, 4.7, .88), 23, (-.04, .04))
        return {}
    return anim
