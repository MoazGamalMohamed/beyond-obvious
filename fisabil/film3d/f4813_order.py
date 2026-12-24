"""FILM 48, scene 13: an order from the company.

Lines: 0 B the company has ordered me to switch the sea off! | 1 Z and how will you switch off a whole sea? | 2 B with a very large spoon! I shall stir it till it is afraid! | 3 Z and you will switch off the largest party in the world? | 4 B a moment... how many of them lit their light here? | 5 Z all of them together... and not one can do this alone! | 6 B very small... and with her friends the satellite sees her! | 7 Z this is the most beautiful thing in the story! | 8 B I shall not switch them off! I shall write... paid in full!"""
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
    return [dict(t0=0, f=live(s_order)), dict(t0=w(1) - .3, f=live(s_how)), dict(t0=w(2) - .3, f=live(s_spoon)), dict(t0=w(3) - .3, f=live(s_party2)),
            dict(t0=w(4) - .3, f=live(s_moment)), dict(t0=w(5) - .3, f=live(s_all)), dict(t0=w(6) - .3, f=live(s_seen)), dict(t0=w(7) - .3, f=live(s_beauty)),
            dict(t0=w(8) - .3, f=live(s_paid))]


def s_order(S, T):
    """A pigeon with a uniform cap lands on Burghi's head and drops a telegram as long as a scarf; he reads, stands to attention so hard that his springs ring; the pigeon salutes; behind them the sea shines and knows of nothing."""
    P.air("nite48", 1.05)
    stars(420, 131)
    Se = Milk(amp=.55, k=.42)
    bt = Boat(meter=True, lamp=False, s=1.15)
    b = insp()
    PG = K.empty("pig", (0, 0, 0))
    gm = K.pbr("w_pig", (.36, .33, .24), .7, bump=.2, bscale=12)
    ball(gm, PG, (0, .02, .16), (.13, .19, .13), (.25, 0, 0))
    ball(gm, PG, (0, .24, .13), (.06, .13, .025))
    PH = K.empty("pgh", (0, -.13, .34), PG)
    ball(gm, PH, (0, 0, 0), (.080, .085, .085))
    K.prim("cone", "pig", MUST(), PH, loc=(0, -.105, -.015), rot=(PI / 2, 0, 0), radius1=.022, radius2=.003, depth=.06, vertices=12)
    pe = Eyes(PH, (0, -.065, .020), .40)
    V.lathe("pcp", [(.075, .05), (.080, .075), (.092, .10), (.080, .115), (0, .12)], S0.TOM(), PH, n=40)
    hb(INK(), PH, (0, -.085, .055), (.050, .035, .005), (.2, 0, 0), bevel=.003)
    WG = [ball(gm, PG, (q * .15, .03, .18), (.16, .12, .022)) for q in (-1, 1)]
    for q in (-1, 1):
        K.tube("pgl", [(q * .04, .02, .06), (q * .045, 0, 0), (q * .05, -.05, 0)], .009, S0.TOM(), PG)
    TG = Bill(40, 18)
    ll = K.light("AREA", (.4, 2.3, -.1), 45, (.75, 1., .50), 3., tgt=(0, 3.9, 1.3))
    keylight(1.05, (0, 2.8, 1.3))
    assert ll

    def anim(t, lt, u):
        Se.put(t)
        zz = Se.at(0, 4.0) * .5 + .05
        bt.put(t, (.05, 4.0, zz), .05)
        dn = ease(seg(u, .0, .24))
        at = seg(u, .58, .62)
        sp = .03 * math.sin(50 * t) * math.exp(-14 * max(0, u - .60)) * (u > .6)
        bu(T, t, lt, b, .05, 3.95, .05, z=zz + .12 + .05 * at + sp, look=(lerp(.0, .4, seg(u, .3, .4)) * (1 - at), lerp(.8, -.5, seg(u, .22, .34)) * (1 - at)), wide=1.2 + .4 * at, brow=lerp(.6, -.2, at), tilt=.05 * math.sin(4 * t) * (1 - at), nod=.05 * (1 - at), arms=(lerp(2.1, 1.3, at), lerp(2.2, 2.95, at)), blink=lt - 1.4)
        fl = 1 - seg(u, .22, .27)
        PG.location = Vector((1.9, 5.2, 3.4)).lerp(Vector((.05, 3.98, zz + 1.72)), dn) + Vector((0, 0, sp + .05 * at))
        PG.rotation_euler = (0, 0, .25 * math.sin(1.4 * t) * (1 - fl))
        PG.scale = (1.15,) * 3
        for q, o in zip((-1, 1), WG):
            sa = seg(u, .66, .72) * (q > 0) * (1 - seg(u, .92, .97))
            o.location = (q * (.15 - .03 * (1 - fl)), .03, .18 + .10 * sa)
            o.rotation_euler = (0, q * (.9 * math.sin(22 * t) * fl + 1.15 * (1 - fl) - 1.9 * sa), 0)
        pe.put((-.2, -.5 * (1 - at)), .95, blink=lt - 2.3, brow=-.2)
        PH.rotation_euler = (.15 * math.sin(6 * t) * (1 - fl), 0, 0)
        op = ease(seg(u, .26, .44))
        L_ = .10 + 1.15 * op
        TG.put([(.52, 3.52, zz + 1.42), (.53, 3.48 - .02 * math.sin(5 * t), zz + 1.42 - .4 * L_), (.55, 3.50 + .04 * math.sin(4 * t), zz + 1.42 - .8 * L_), (.60 + .04 * math.sin(3 * t), 3.42, zz + 1.42 - L_)], .115, (1, .1, 0), (0, -1, 0))
        dolly(u, (.75, -.25, 1.75), (-.25, .25, 1.25), (.10, 4.0, 1.38), (.12, 4.0, 1.30), lerp(24, 27, u), (.05, -.05))
        return {}
    return anim


def s_how(S, T):
    """Ziad shows how large it is: he stretches the arms: this large; more; he walks along the horizon with a tape measure that never ends; the reel runs hot; the sea goes on behind the end of the tape."""
    P.air("nite48", .95)
    stars(520, 132)
    Se = Milk(amp=.5, k=.42)
    hb(O.WOOD(1), None, (-.9, 3.9, .06), (1.0, .75, .06), bevel=.02)
    for x in (-1.75, -.05):
        cyl(O.WOOD(0), None, (x, 3.3, -.1), .06, .8)
    z = Y0.ziad((-.75, 3.85, .12))
    TP = K.mesh("tpm", np.zeros((2 * 80, 3)), OK.grid(80, 2), MUST(), None)
    TP.modifiers.new("s", "SOLIDIFY").thickness = .012
    TK = [hb(INK(), None, (0, 0, -9), (.010, .003, .045), bevel=0) for _ in range(60)]
    RL = K.empty("rel", (0, 0, 0))
    cyl(S0.TOM(), RL, (0, 0, 0), .17, .10, (PI / 2, 0, 0))
    ring(BRAS(), RL, (0, -.055, 0), .12, .014, (PI / 2, 0, 0))
    HB = hb(BRAS(), RL, (0, -.065, 0), (.10, .008, .014), bevel=.004)
    F_ = Fish(MUST(), OLIV(), napkin=False)
    SM = [ball(K.pbr("w_smk", (.30, .27, .18), 1., alpha=.35), None, (0, 0, -9), .1) for _ in range(8)]
    ll = K.light("AREA", (.4, 2.3, -.1), 50, (.75, 1., .50), 3., tgt=(0, 3.9, 1.3))
    keylight(1.0, (0, 2.8, 1.3))
    assert ll

    def anim(t, lt, u):
        Se.put(t)
        k = ease(seg(u, .12, .92))
        h = Vector((-.75 + .42, 3.50, 1.24))
        ex, ey = lerp(-.2, 5.2, k), lerp(3.7, 19, k ** 1.4)
        ez = Se.at(ex, ey) + .45
        q = np.linspace(0, 1, 80)
        X, Y = h.x + (ex - h.x) * q, h.y + (ey - h.y) * q ** 1.25
        Z_ = h.z + (ez - h.z) * q - .35 * np.sin(PI * q) * (1 - .5 * k) + .02 * np.sin(20 * q - 9 * t)
        A.put(TP, np.stack([np.concatenate([X, X]), np.concatenate([Y, Y]), np.concatenate([Z_ - .05, Z_ + .05])], -1))
        for i, o in enumerate(TK):
            j = 1 + int(78 * (i + 1) / 61)
            o.location = (X[j], Y[j] - .012, Z_[j] - .015)
        F_.put(t, (ex + .38, ey, ez - .06), (0, .12 * math.sin(8 * t), 0), 1.0 + .6 * k, .5, (.2, .2))
        RL.location = h + Vector((.02, .0, .0))
        HB.rotation_euler = (0, -14 * t, 0)
        zi(T, t, z, (.40, -.33, 1.10, .1, .3), (lerp(-.30, -.62, seg(u, .3, .45)), -.20, lerp(1.0, 1.30, seg(u, .3, .45)), -.2, .5), 1, yaw=.62, pitch=-.03, brows=.6 + .4 * u, blink=lt - 2.1)
        for i, o in enumerate(SM):
            e = (1.0 * t + i / 8) % 1
            o.location, o.scale = (h.x + .05 * math.sin(5 * e + i), 3.55, h.z + .15 + .8 * e) if u > .5 else (0, 0, -9), (.03 + .09 * e,) * 3
        dolly(ease(u), (-.55, .45, 1.55), (.55, -.95, 1.95), (-.25, 4.2, 1.15), (.45, 6, 1.0), lerp(26, 22, u), (.04, -.05))
        return {}
    return anim


def s_spoon(S, T):
    """The spoon comes: a crane of a tug lets it down, as high as a light house; Burghi rides on its handle like a gondolier, braces his wheel against the bowl, makes a grim face, turns the first round: a dark ring opens in the light."""
    P.air("nite48", 1.05)
    stars(520, 133)
    Se = Milk(amp=.6, k=.42)
    SP = spoon(5.2)
    b = insp()
    DK = K.mesh("dkr", np.zeros((80 * 8, 3)), OK.grid(80, 8), K.pbr("w_drk", (.010, .040, .034), .15, coat=.6), None)
    a, f = np.meshgrid(np.linspace(0, 1, 80), np.linspace(-1, 1, 8))
    bt = Boat(meter=False, lamp=True, s=.8)
    z = Y0.ziad()
    DR = [(ball(LUM(1.6), None, (0, 0, -9), .03), i) for i in range(34)]
    ll = K.light("AREA", (.4, 2.3, -.1), 55, (.75, 1., .50), 3.4, tgt=(0, 4.8, 1.6))
    keylight(1.1, (0, 2.8, 1.8))
    assert ll

    def anim(t, lt, u):
        dn = ease(seg(u, .0, .22))
        g = 1.7 * PI * ease(seg(u, .34, 1.)) + .6
        cx, cy = .55 + .55 * math.cos(g), 5.6 + .42 * math.sin(g)
        zz = lerp(2.9, .05, dn)
        SP.location = (cx, cy, zz)
        SP.rotation_euler = (.10 * math.sin(g), .16 * math.cos(g) - .02, 0)
        k = max(.001, ease(seg(u, .34, 1.)))
        th = .6 + 1.7 * PI * a * k
        w = .23 * np.sin(PI * np.clip(a, .02, .98)) ** .5 * seg(u, .34, .42)
        X = .55 + (.62 + w * f) * np.cos(th) * 1.05
        Y = 5.6 + (.62 + w * f) * np.sin(th) * .85
        q = .03 * np.sin(8 * th - 4 * t)
        A.put(DK, np.stack([X, Y, np.full_like(X, .05) + q * .4 + .02], -1).reshape(-1, 3))
        Se.put(t, [(cx, cy, 2.0 * u + .2, .10 * (u > .2), .16)])
        x, zb = cx + 1.72 * math.sin(SP.rotation_euler[1]), zz + 1.25
        bu(T, t, lt, b, x + .02, cy - .36, .5 * math.cos(g) * (u > .34), z=zb, look=(.2, -.7), wide=.95, brow=-.8, tilt=.12 * math.cos(g), nod=.12, arms=(2.2, 2.2), blink=lt - 1.8)
        bt.put(t, (-1.55, 5.0, .05), .15)
        z.location = (-1.45, 4.95, .13)
        zi(T, t, z, (lerp(.32, .20, u), -.36, 1.40, .1, .2), (-.20, -.36, 1.40, -.1, .2), .8, yaw=.75, pitch=-.14, brows=1.1, blink=lt - 2.6)
        for o, i in DR:
            e = (1.1 * t + i / 34) % 1
            o.location = (cx + (.3 + .5 * e) * math.cos(2.4 * i), cy + (.25 + .4 * e) * math.sin(2.4 * i), .1 + 1.5 * e * (1 - e)) if u > .20 else (0, 0, -9)
            o.scale = (.035 * (1 - e) + .001,) * 3
        dolly(u, (-.55, -.95, .95), (.45, -1.15, 1.85), (.05, 5, 1.75), (.15, 5, 1.55), 21, (-.06, .06))
        return {}
    return anim


def s_party2(S, T):
    """Under the surface: the party is still going on; the shadow of the spoon falls on it: the music stops, the paper hats turn upwards, a band of three rods holds its trumpets still, the smallest hides behind the cake."""
    P.air("deep48", 1.05)
    ground((.075, .10, .050), (.050, .085, .045), amp=.08, seed=17)
    RD = []
    r = random.Random(3)
    for i in range(17):
        c = Bac()
        K.prim("cone", "pht", (S0.TOM(), MUST(), PETR())[i % 3], c.E, loc=(0, 0, .47), radius1=.075, radius2=.004, depth=.17, vertices=24)
        ball(IVOR(), c.E, (0, 0, .56), .020)
        RD.append((c, -2.5 + .62 * (i % 9) + r.uniform(-.1, .1), 4.6 + 1.0 * (i // 9) + r.uniform(-.2, .2), .22 + .32 * (i // 9)))
    CK = K.empty("cke", (.30, 3.95, 0))
    for r_, z0, m_ in ((.46, .0, IVOR()), (.32, .24, S0.TOM())):
        cyl(m_, CK, (0, 0, z0 + .12), r_, .24)
        for i in range(12):
            a = PI * i / 6
            ball(MUST(), CK, (r_ * math.cos(a), r_ * math.sin(a), z0 + .23), .042)
    LT = Bac()
    TRP = []
    for i in range(3):
        E = K.empty("trp", (0, 0, 0))
        K.prim("cone", "trp", BRAS(), E, loc=(-.20, 0, 0), rot=(0, PI / 2, 0), radius1=.09, radius2=.015, depth=.22, vertices=24)
        K.tube("trp", [(-.10, 0, 0), (.12, 0, 0)], .013, BRAS(), E)
        TRP.append(E)
    GA = [K.prim("cone", "gar", (S0.TOM(), MUST(), OLIV(), IVOR())[i % 4], None, loc=(-3.6 + .30 * i, 5.8, 2.35 - .22 * abs(math.sin(.55 * i))), rot=(PI, 0, 0), radius1=.09, radius2=.004, depth=.17, vertices=3) for i in range(25)]
    SF = K.mesh("srf", np.zeros((60 * 40, 3)), OK.grid(60, 40), K.pbr("w_srf", (.08, .20, .09), .3, emit=(.46, .96, .30), es=.55), None)
    sa, sf = np.meshgrid(np.linspace(-7, 7, 60), np.linspace(1.5, 14, 40))
    SW = ball(K.pbr("w_shd2", (.006, .022, .018), .9), None, (0, 0, -9), (.95, .60, .12))
    HA = cyl(K.pbr("w_shd2", (.006, .022, .018), .9), None, (0, 0, -9), .07, 3.)
    li = K.light("AREA", (0, 4.6, 3.0), 120, (.75, 1., .5), 5, tgt=(0, 4.6, 0))
    keylight(.90, (0, 2.8, 1.4))
    assert GA

    def anim(t, lt, u):
        st = seg(u, .38, .44)
        A.put(SF, np.stack([sa, sf, 3.35 + .08 * np.sin(1.7 * sa + 1.4 * t) * np.cos(1.3 * sf - t)], -1).reshape(-1, 3))
        g = lerp(-4.2, .4, ease(seg(u, .18, .52)))
        SW.location = (g, 5.2, 3.05 + .05 * math.sin(2 * t))
        SW.rotation_euler = (0, .15, 0)
        HA.location, HA.rotation_euler = (g + 1.2, 5.6, 3.95), (.2, 1.05, 0)
        li.data.energy = 120 - 85 * seg(u, .30, .50)
        for i, (c, x, y, z_) in enumerate(RD):
            dn = 1 - st
            c.put(t, (x, y, z_ + .16 * abs(math.sin(6 * t + i)) * dn), 1.15, (-.30 * st, .24 * math.sin(4 * t + i) * dn, 0), .85 - .55 * st, (lerp(.4 * math.sin(3 * t + i), max(-.8, min(.8, (g - x) * .6)), st), .9 * st), 1.0 + .7 * st, lerp(.8 * abs(math.sin(7 * t + i)), .35, st), .7 + .6 * st)
        for i, E in enumerate(TRP):
            x, y, z_ = RD[2 + i][1:4]
            E.location = (x - .16, y - .22, z_ + .22 + .05 * math.sin(9 * t + i) * (1 - st) - .12 * st)
            E.rotation_euler = (0, .35 - .9 * st, .4)
        h = ease(seg(u, .56, .72))
        LT.put(t, (lerp(-.55, -.18, h), lerp(3.62, 4.15, h), .10 + .10 * abs(math.sin(7 * t)) * (1 - st)), .72, (0, -.35 * h, 0), .8 - .55 * st, (.3, .9 * st), 1.1 + .7 * st, .3, 1.0)
        dolly(u, (.55, -.15, .85), (-.35, -.65, 1.15), (.0, 4.6, .98), (.0, 4.8, 1.42), 24, (.05, -.05))
        return {}
    return anim


def s_moment(S, T):
    """On the spoon's handle Burghi stops: he has seen something in the bowl: a puddle with a dozen lights that look up at him; he bends down very close: eye to eye with one; the grim brow lets go."""
    P.air("nite48", 1.0)
    stars(360, 135)
    Se = Milk(amp=.45, k=.42)
    SP = K.empty("spb", (.10, 3.55, .10))
    n, m = 60, 22
    a, f = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    o = K.mesh("spb", np.stack([.95 * f * np.cos(a), .62 * f * np.sin(a), .34 * f ** 2.4], -1).reshape(-1, 3), OK.grid(n, m), STEEL(), SP)
    o.modifiers.new("s", "SOLIDIFY").thickness = .035
    K.tube("spb", [(.90, 0, .30), (1.4, .1, .62), (2.6, .3, 1.25)], .075, STEEL(), SP, [1.3, 1, .9])
    WT = K.mesh("wts", np.stack([.82 * f * np.cos(a), .53 * f * np.sin(a), 0 * a + .24], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("w_wtc", (.06, .20, .10), .04, alpha=.55, coat=1., emit=(.5, 1., .34), es=.20), SP)
    RD = [Bac() for _ in range(8)]
    PT = [(.0, -.18), (-.42, .02), (.40, .05), (-.20, .20), (.22, .24), (-.60, -.12), (.60, -.14), (.05, .38)]
    b = insp()
    pl = K.light("POINT", (.05, 3.0, .95), 8, (.75, 1., .5), .15)
    keylight(1.0, (0, 2.6, 1.4))
    assert WT and pl

    def anim(t, lt, u):
        Se.put(t)
        SP.location.z = .10 + .02 * math.sin(1.4 * t)
        lk = ease(seg(u, .22, .42))
        for i, (c, (x, y)) in enumerate(zip(RD, PT)):
            up = .5 + .5 * math.sin(2 * t + 1.3 * i)
            c.put(t, (.10 + x, 3.55 + y, .28 + .03 * up + (.10 * lk if i == 0 else 0)), .95 if i else 1.15, (0, .10 * math.sin(1.6 * t + i), 0), .75 + .25 * math.sin(3 * t + i), (-.3 * x, .85), 1.2, .25 * (i == 0) * abs(math.sin(8 * t)) * (u > .7), 1.0)
        bu(T, t, lt, b, .08, 4.42, 0, z=-.02 - .16 * lk, look=(0, lerp(-.2, -.9, lk)), wide=lerp(.8, 1.5, lk), brow=lerp(-.9, 1.2, lk), tilt=.10 * math.sin(1.4 * t) * lk, nod=.40 * lk, arms=(lerp(2.3, 1.8, lk), lerp(2.3, 1.8, lk)), blink=lt - 2.7)
        dolly(ease(u), (-.75, .25, 1.75), (.25, .95, 1.15), (.05, 3.9, .95), (.08, 3.9, .88), lerp(25, 29, u), (-.05, .04))
        return {}
    return anim


def s_all(S, T):
    """One lamp alone on a black hill: nothing to be seen; a second; ten; a hundred; the hills all round become a land of light, valley after valley; Ziad stands in it with one little rod on his open hand, she is his torch, the smallest and the first."""
    P.air("nite48", .85)
    stars(420, 136)
    n = 110
    x, y = np.meshgrid(np.linspace(-16, 16, n), np.linspace(1.6, 34, n))

    def H_(x, y):
        return .10 * np.sin(.9 * x + 1) * np.cos(.7 * y) + .05 * np.sin(2.3 * x + y) + 2.6 / (1 + np.exp(-(y - 17) / 3.)) * (1 + .45 * np.sin(.55 * x + .8)) - .05
    K.mesh("hil", np.stack([x, y, H_(x, y)], -1).reshape(-1, 3), OK.grid(n, n), K.pbr("w_hil", (.040, .075, .036), .9, bump=.8, bscale=5), None)
    r = random.Random(6)
    LT = []
    for i in range(620):
        d = 4.0 + 24 * r.random() ** .75
        g = r.uniform(-1, 1)
        X, Y = g * (1.0 + .62 * d), d
        LT.append((ball(LUM(1.8), None, (X, Y, float(H_(X, Y)) + .07), .001), math.hypot(X + .4, Y - 4.0), .020 + .0028 * d))
    z = Y0.ziad((-.45, 4.0, float(H_(-.45, 4.0))))
    M_ = Bac()
    pl = K.light("POINT", (0, 0, 0), 5, (.75, 1., .5), .08)
    ll = K.light("AREA", (.2, 7, .2), 0, (.75, 1., .5), 6, tgt=(0, 4, 1.4))
    keylight(.80, (0, 2.8, 1.4))

    def anim(t, lt, u):
        R_ = 30 * max(0, u - .24) ** 1.5 * 1.7
        for i, (o, d, s) in enumerate(LT):
            k = min(1, max(0, (R_ - d) / 1.2))
            o.scale = (s * k * (1 + .25 * math.sin(3 * t + i)) + .0001,) * 3
        ll.data.energy = 160 * seg(u, .4, .9)
        op = ease(seg(u, .50, .70))
        L_ = (.40, -.38, 1.14 + .06 * op)
        zi(T, t, z, (*L_, .1, .2), (lerp(-.27, -.70, op), lerp(-.26, -.10, op), lerp(1.0, 1.36, op), -.2, .5), 1, yaw=lerp(.40, -.10, op), pitch=lerp(.16, -.08, op), brows=.7 + .4 * op, blink=lt - 2.9)
        p = Vector(z.location) + Vector((L_[0] + .03, L_[1] - .07, L_[2] + .12))
        M_.put(t, tuple(p + Vector((0, 0, .03 * abs(math.sin(4 * t))))), .62, (0, .10 * math.sin(3 * t), 0), 1., (-.5, .3), 1.1, .3 * abs(math.sin(6 * t)), .9)
        pl.location = p + Vector((0, -.12, .15))
        k = ease(u)
        dolly(k, (.15, .65, 1.35), (-.15, -2.6, 2.35), (-.10, 4, 1.18), (.05, 7, 1.30), lerp(28, 22, k), (.04, -.04))
        return {}
    return anim


def s_seen(S, T):
    """The rod on Burghi's claw waves upwards; the camera follows her look: up, up, through the dark, past the stars to the satellite: its big eye bends down, blinks: and waves with a solar wing; back at her: she is so proud that she grows."""
    P.air("nite48", 1.05)
    stars(620, 137, y=(16, 40))
    Se = Milk(amp=.5, k=.42)
    bt = Boat(meter=False, lamp=False, s=1.1)
    b = insp()
    M_ = Bac()
    HT = K.prim("cone", "pht", S0.TOM(), M_.E, loc=(0, 0, .47), radius1=.075, radius2=.004, depth=.17, vertices=24)
    HK = K.tube("hkf", [(0, 0, 0)] * 6, .014, IVOR(), M_.E)
    Ey = Eye()
    pl = K.light("POINT", (0, 0, 0), 6, (.75, 1., .5), .08)
    K.light("AREA", (.5, 3.4, 5.2), 70, (1, .84, .55), 1.5, tgt=(.35, 5.6, 5.4))
    keylight(1.05, (0, 2.8, 1.4))
    assert HT

    def anim(t, lt, u):
        Se.put(t)
        zz = .05 + .02 * math.sin(1.4 * t)
        bt.put(t, (-.35, 4.0, zz), .05)
        up = ease(seg(u, .24, .44)) * (1 - ease(seg(u, .72, .90)))
        bu(T, t, lt, b, -.35, 3.95, .30, z=zz + .11, look=(.45, lerp(-.2, .9, up)), wide=1.2 + .3 * up, brow=1.0, tilt=.05 * math.sin(2 * t), nod=lerp(.06, -.16, up), arms=(1.9, 2.35), blink=lt - 1.5)
        gr = 1 + .8 * ease(seg(u, .86, .97))
        p = Vector((.32, 3.52, zz + 1.22))
        M_.put(t, tuple(p), .95 * gr, (0, .14 * math.sin(6 * t), 0), .95, (.0, .8 * up), 1.2, .5 * abs(math.sin(8 * t)), 1.1)
        pl.location = p + Vector((0, -.25, .25))
        A.pts(HK, [(.10 + .14 * q, -.05, .22 + .16 * q + .10 * q * math.sin(12 * t - 2 * q)) for q in np.linspace(0, 1, 6)])
        bl = 1 if .55 < u < .575 else 0
        Ey.put(t, (.55, 6.0, 6.1 + .05 * math.sin(1.3 * t)), (.40, .28 * math.sin(7 * t) * seg(u, .50, .54), -.12), 1.35, (-.35, -.7), max(bl, 1 - seg(u, .34, .42)))
        zc = lerp(1.32, 5.7, up)
        cam((lerp(.45, -.10, u), lerp(-.05, .35, u) - .6 * up, lerp(1.35, 2.9, up)), (.02 + .45 * up, 4.4 + 1.4 * up, zc), lerp(27, 26, u), roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_beauty(S, T):
    """The two of them sit on the giant spoon that floats like a log, legs dangling, wheel dangling; round them the shine to the end of the world; nobody talks; a wave lifts them, a small fish jumps over the spoon; far away, two small figures."""
    P.air("nite48", 1.05)
    stars(700, 138)
    Se = Milk(amp=.65, k=.46)
    SP = spoon(4.6)
    b = insp()
    z = Y0.ziad()
    F_ = Fish(MUST(), OLIV(), napkin=False)
    ll = K.light("AREA", (.2, 2.6, -.2), 80, (.75, 1., .50), 3.6, tgt=(0, 4.8, 1.0))
    SHT = [(ball(glow("t_sho", (1, .86, .55), 2.4), None, (0, 0, -90), .05), i) for i in range(2)]
    keylight(1.0, (0, 2.8, 1.3))
    assert ll

    def anim(t, lt, u):
        e = (u - .50) / .18
        Se.put(t, [(1.55, 4.3, 1.6 * max(0, u - .68) * 6, .08 * (u > .68), .15)])
        lz = Se.at(0, 5.0) + .10
        ro = .04 * math.sin(1.1 * t)
        SP.location, SP.rotation_euler = (1.05, 5.0, lz), (0, -PI / 2 + ro, 0)
        z.location = (-.95, 4.92, lz - .52)
        zi(T, t, z, (.42, -.12, .74, .1, .5), (-.38, -.12, .74, -.1, .5), 1, yaw=lerp(.15, .55, ease(seg(u, .3, .5))), pitch=-.10, lean=-.05, brows=.8, blink=lt - 2.2)
        bu(T, t, lt, b, .02, 4.92, .15, z=lz - .10, look=(lerp(.1, -.5, ease(seg(u, .55, .7))), .5), wide=1.0, brow=.9, tilt=.08 * math.sin(1.1 * t) - .12 * ease(seg(u, .6, .8)), arms=(1.3, 1.3), blink=lt - 3.1)
        F_.put(t, (lerp(2.3, .8, e), 4.3, 1.35 * math.sin(PI * e) - .1) if 0 < e < 1 else (0, 0, -9), (0, 1.0 * math.cos(PI * e) if 0 < e < 1 else 0, 0), .42, .3, (0, .3))
        for o, i in SHT:
            f = (u - .22 - .42 * i) / .10
            o.location = (-9 + 9 * i + 9 * f, 26, 13 - 4.5 * f) if 0 < f < 1 else (0, 0, -90)
        k = ease(u)
        dolly(k, (.15, .15, 1.25), (-.45, -3.1, 1.95), (-.35, 5, .98), (-.10, 5.5, 1.35), lerp(27, 22, k), (-.03, .03))
        return {}
    return anim


def s_paid(S, T):
    """The giant stamp: Burghi hangs on its handle, it comes down on the endless bill, thump: a smiling rod in a round border; confetti of torn bills; the bucket company of rods on the desk cheers and lights up all at once."""
    P.air("room48", 1.1)
    room(1)
    hb(O.WOOD(0), None, (0, 4.2, .34), (1.9, .75, .34), bevel=.03)
    hb(O.WOOD(1), None, (0, 4.2, .70), (2.0, .82, .03), bevel=.015)
    hb(IVOR(), None, (0, 4.1, .738), (1.35, .55, .005), bevel=0)
    for i in range(6):
        hb(INK(), None, (-.78, 3.72 + .13 * i, .745), (.40 - .06 * (i % 3), .010, .001), bevel=0)
    IM = K.empty("imp", (.45, 4.05, .747))
    ring(S0.TOM(), IM, (0, 0, 0), .38, .018, (0, 0, 0))
    ring(S0.TOM(), IM, (0, 0, 0), .33, .008, (0, 0, 0))
    ball(S0.TOM(), IM, (0, 0, 0), (.13, .22, .006))
    for q in (-1, 1):
        ball(IVOR(), IM, (q * .045, .07, .005), (.025, .035, .004))
    K.tube("imp", [(-.06, -.05, .010), (0, -.085, .010), (.06, -.05, .010)], .010, IVOR(), IM)
    SM = K.empty("stm", (0, 0, 0))
    cyl(INK(), SM, (0, 0, .035), .41, .07)
    cyl(BRAS(), SM, (0, 0, .09), .39, .05)
    V.lathe("stm", [(.30, .11), (.12, .20), (.09, .45), (.10, .62), (.18, .72), (.20, .86), (.13, .98), (0, 1.0)], O.WOOD(1), SM, n=60)
    b = insp()
    RD = [Bac() for _ in range(9)]
    r = random.Random(5)
    CF = [(hb((IVOR(), IVOR(), MUST(), S0.TOM())[i % 4], None, (0, 0, -9), (.045, .003, .028), bevel=0), r.random(), r.random(), r.random()) for i in range(70)]
    z = Y0.ziad((-1.55, 3.45, 0))
    li = K.light("POINT", (.2, 3.0, 1.8), 0, (.75, 1., .5), .3)
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        dn = seg(u, .40, .46)
        up = ease(seg(u, .58, .72))
        h = lerp(1.95 + .06 * math.sin(6 * t), .75, dn ** 2) + 1.05 * up
        x = .45 + 1.05 * up
        SM.location = (x, 4.05, h)
        SM.rotation_euler = (0, .06 * math.sin(6 * t) * (1 - dn) + .35 * up, 0)
        on = u > .455
        IM.scale = (1, 1, 1) if on else (.001,) * 3
        th = math.exp(-16 * max(0, u - .455)) * on
        bu(T, t, lt, b, x + .12 * up, 4.45, .05 * math.sin(6 * t), z=h + .10 - .05 * th, look=(-.1, lerp(-.5, .1, up)), wide=1.2 + .4 * up, brow=lerp(-.3, 1.1, up), tilt=.35 * up + .05 * math.sin(7 * t) * (1 - dn), nod=.10 * (1 - up), arms=(lerp(1.5, 2.8, up), lerp(1.5, 2.4, up)), blink=lt - 1.0)
        for i, c in enumerate(RD):
            j_ = seg(u, .47, .51)
            c.put(t, (-1.45 + .25 * i if i < 4 else -.30 + .32 * (i - 4) + (.35 if i > 6 else 0), 4.72 if i >= 4 else 4.55, .76 + .06 * th + .20 * abs(math.sin(7 * t + i)) * j_), .82, (0, .20 * math.sin(6 * t + i) * j_, 0), .10 + .88 * j_, (.3, .4 * (1 - j_)), 1.0 + .3 * j_, .9 * j_ * abs(math.sin(8 * t + i)), .8)
        li.data.energy = 22 * seg(u, .47, .52)
        for o, p, q, g in CF:
            e = (u - .47) * 2.1 - .3 * p
            o.location = (.2 + 3.6 * (q - .5) * min(1, 2 * e), 3.2 + 1.3 * g, .9 + 2.5 * e * (1.5 - 1.25 * e)) if 0 < e < 1.25 else (0, 0, -9)
            o.rotation_euler = (5 * t + 9 * p, 4 * t, 3 * q)
        k = seg(u, .48, .58)
        zi(T, t, z, (lerp(.30, .46, k), -.24, lerp(1.0, 1.50 + .06 * math.sin(14 * t), k), .1, .5), (lerp(-.28, -.46, k), -.24, lerp(1.0, 1.50 - .06 * math.sin(14 * t), k), -.1, .5), 1, yaw=.70, brows=.6 + .5 * k, blink=lt - 2.3)
        dolly(u, (.55, -.15, 2.55), (-.45, -.75, 1.75), (.0, 4.1, 1.35), (.05, 4.1, 1.40), 23, (-.05 + .10 * th, .05))
        return {}
    return anim
