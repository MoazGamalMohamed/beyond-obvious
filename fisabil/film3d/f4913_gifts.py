"""FILM 49, scene 13: another way.

Lines: 0 Z there is another way than running away! | 1 B shall I buy two wings? | 2 Z a girl fed the crows every day! | 3 B and did they bite her finger? | 4 Z no! she found presents: shiny glass... and the lens cap she had lost! | 5 B do they bring lost things back?! | 6 Z not always, and we do not know why, but it happened often! | 7 B I have found the solution! where is the nearest market? | 8 Z why? what will you buy?"""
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
SOURCES = [(2, 2, "Audubon"), (4, 4, "Audubon"), (6, 6, "Audubon")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_fork)), dict(t0=w(1) - .3, f=live(s_wings)), dict(t0=w(2) - .3, f=live(s_girl)), dict(t0=w(3) - .3, f=live(s_finger)),
            dict(t0=w(4) - .3, f=live(s_gifts)), dict(t0=w(5) - .3, f=live(s_lostfound)), dict(t0=w(6) - .3, f=live(s_chart)), dict(t0=w(7) - .3, f=live(s_idea)),
            dict(t0=w(8) - .3, f=live(s_market))]


def s_fork(S, T):
    """A fork in the road: on the left a road with a hundred wheel tracks and a sign with a running robot; on the right a small untouched path of moss with a sign of a nut; Burghi is running on the spot to the left, Ziad holds him by the scarf and points right."""
    P.air("gold49", 1.1)
    ground((.20, .18, .060), (.25, .155, .050), amp=.05, seed=111)
    litter(100, 112)
    for i in range(6):
        tree((-7 + 2.8 * i, 11 + (i % 3), 0), 1.7, 271 + i, 1.1, i)
    n = 30
    def road(x1, w0, w1, m, dz=0):
        a, f = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, 5))
        x = .15 + x1 * a ** 1.4
        K.mesh("rod", np.stack([x + f * (w0 + (w1 - w0) * a), 3.4 + 7.0 * a, .035 + dz + .0006 * np.cos(3 * f) + 0 * a], -1).reshape(-1, 3), OK.grid(n, 5), m, None)
    road(-5.2, .75, .75, K.pbr("n_rd1", (.30, .20, .105), .95, bump=1.2, bscale=14))
    road(5.0, .75, .34, K.pbr("n_rd2", (.20, .28, .075), .95, bump=1.4, bscale=26), -.012)
    for k in range(6):
        K.tube("trk", [(.15 - 5.2 * a ** 1.4 + .10 * (k - 2.5) * 1.6 + .05 * math.sin(9 * a + k), 3.4 + 7.0 * a, .05) for a in np.linspace(.02, 1, 26)], .013, LEATHER(), None)
    PS = K.empty("pst", (.25, 6.3, 0))
    cyl(O.WOOD(1), PS, (0, 0, 1.15), .055, 2.3)
    for q, z_ in ((-1, 1.95), (1, 1.50)):
        B2 = K.empty("brd", (q * .55, -.06, z_), PS)
        B2.rotation_euler = (0, -q * .05, 0)
        hb(O.WOOD(0), B2, (0, 0, 0), (.52, .03, .19), bevel=.02)
        e = K.prim("cone", "arr", O.WOOD(0), B2, loc=(q * .60, 0, 0), rot=(PI / 2, 0, 0), radius1=.21, radius2=.21, depth=.06, vertices=3)
        e.rotation_euler = (PI / 2, 0, q * PI / 2)
        if q < 0:
            ball(S0.TOM(), B2, (0, -.035, .07), (.055, .012, .045))
            ball(S0.TOM(), B2, (.02, -.035, -.02), (.055, .012, .05))
            ring(INK(), B2, (.03, -.04, -.11), .035, .009, (PI / 2, 0, 0))
            for j in range(3):
                hb(INK(), B2, (.15 + .05 * j, -.035, .05 - .07 * j), (.05, .004, .007), bevel=0)
        else:
            nut(B2, (0, -.05, 0), 1.1)
    z = ziad((.62, 4.65, 0))
    b = fug(False)
    SC = K.mesh("scf", np.zeros((60, 3)), OK.grid(20, 3), S0.TOM(), None)
    SC.modifiers.new("s", "SOLIDIFY").thickness = .014
    PF = [(ball(K.pbr("n_dst", (.55, .38, .20), 1., alpha=.6), None, (0, 0, -9), .05), i / 9) for i in range(9)]
    C_ = Crow(2, hat="cap")
    keylight(1.1, (0, 2.8, 1.5))

    def anim(t, lt, u):
        pl = ease(seg(u, .50, .64))
        x = lerp(-.95, -.55, pl) + .03 * math.sin(16 * t) * (1 - pl)
        bu(T, t, lt, b, x, 4.55, lerp(-.95, .85, pl), z=.02 * abs(math.sin(16 * t)) * (1 - pl), look=(lerp(-.7, .8, pl), .1), wide=lerp(1.4, 1.1, pl), brow=1.2, tilt=lerp(.26, -.04, pl), arms=(lerp(2.3, 1.6, pl) + .3 * math.sin(16 * t) * (1 - pl), 2.2), blink=lt - 9)
        zi(T, t, z, (.58, -.15, 1.32 + .04 * math.sin(3 * t), -.1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(-.6, .35, pl), pitch=-.04, lean=-.06 * (1 - pl), brows=.9, blink=lt - 1.6)
        a, f = np.meshgrid(np.linspace(0, 1, 20), np.linspace(-1, 1, 3))
        p, q = Vector((x + .16, 4.45, .47)), Vector((.62 - .44, 4.40, 1.02))
        sag = .02 + .22 * pl
        A.put(SC, np.stack([p.x + (q.x - p.x) * a, p.y + (q.y - p.y) * a, p.z + (q.z - p.z) * a - sag * np.sin(PI * a) + .06 * f], -1).reshape(-1, 3))
        for o, h in PF:
            e = (h + 2.2 * t) % 1
            o.location = (x + .15 + .8 * e, 4.6, .06 + .30 * e) if pl < .4 else (0, 0, -9)
            o.scale = (.03 + .07 * e,) * 3
        C_.put(t, (.25, 6.25, 2.30), 0, 1.1, (.5 * math.sin(1.4 * t), -.4), .2, 0, 0, .05, .2 * math.sin(1.4 * t), 0, .8)
        dolly(u, (-.55, .15, 1.55), (.35, -.05, 1.75), (-.10, 5.5, 1.15), (.25, 5.5, 1.22), 24, (-.03, .03))
        return {}
    return anim


def s_wings(S, T):
    """Burghi on a hill with wings of cardboard, an umbrella tail and a propeller hat; run-up, jump, beat... he hangs in the air; the camera goes back: two crows carry him by the wing tips, look at each other, and let go."""
    P.air("dusk49", 1.15)
    ridge(6.2, 2.3, 1.15, 2)
    hb(K.pbr("n_wsd", (.60, .43, .23), .85, bump=.3), None, (0, 5.9, -2.3), (2.15, .3, 2.45), bevel=0)
    roofs(10, 7, 115, .2, .9)
    b = fug(False)
    disguise("top")
    WG = []
    for q in (-1, 1):
        W = K.empty("wng", (0, 0, 0))
        n, m = 14, 6
        a, f = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m))
        o = K.mesh("wng", np.stack([q * 1.05 * a, 0 * a, .10 * np.sin(PI * a) - f * (.16 + .30 * np.sin(PI * np.clip(a * .9 + .1, 0, 1)) + .04 * np.abs(np.sin(5 * PI * a)))], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("n_kar", (.56, .36, .165), .95, bump=.6, bscale=16), W)
        o.modifiers.new("s", "SOLIDIFY").thickness = .012
        for j in range(3):
            hb(IVOR(), W, (q * (.25 + .26 * j), -.02, -.14), (.07, .006, .022), (0, .4 * (-1) ** j, 0), bevel=0)
        WG.append(W)
    CR_ = [Crow(1), Crow(4, hat="bow")]
    LV = Leaves(26, 116)
    keylight(1.1, (0, 2.8, 1.8))

    def anim(t, lt, u):
        LV.put(t, 1, 1.2)
        j = seg(u, .20, .34)
        dr = seg(u, .84, 1.0)
        x = lerp(-1.6, -.2, seg(u, 0, .30))
        z_ = 1.22 + .45 * ease(j) + .05 * math.sin(3 * t) * (j >= 1) - 1.6 * dr ** 2
        fp = 14 * t if u < .55 else 4 * t
        bu(T, t, lt, b, x, 4.75, -.15, z=z_, look=(.6 * (u > .60) * math.sin(5 * t), .1 + .7 * (u > .74)), wide=1.1 + .5 * (u > .6), brow=1.2, tilt=.10 * math.sin(3 * t), arms=(1.9 + .35 * math.sin(fp), 1.9 + .35 * math.sin(fp)), blink=lt - 9)
        for k, W in enumerate(WG):
            q = (-1, 1)[k]
            W.location = (x + q * .20, 4.62, z_ + .33)
            W.rotation_euler = (0, -q * (.10 + .32 * math.sin(fp)), 0)
            up = ease(seg(u, .30, .42))
            a = .10 + .32 * math.sin(fp)
            h = Vector((x + q * (.20 + 1.0 * math.cos(a)), 4.60, z_ + .33 + 1.0 * math.sin(a)))
            fr = Vector((x + q * 3.2, 5.4, 3.6))
            aw = ease(dr)
            CR_[k].put(t, fr.lerp(h + Vector((0, 0, .02)), up) + Vector((q * .5 * aw, 0, .5 * aw)), -q * (.9 - .5 * (u > .76)), 1.0, (-q * .6, -.3 + .3 * (u > .76)), .5, .3 * (.78 < u < .82), 0, .1, 0, 0, 1., 1., 11 * t + k)
        dolly(ease(u), (-.6, 1.15, 1.95), (.15, -.95, 2.35), (-.45, 5, 2.05), (-.05, 5, 2.30), 25, (.05, -.04))
        return {}
    return anim


def s_girl(S, T):
    """A garden through one year in one shot: a girl in a yellow coat sprinkles peanuts into a dish at the fence; autumn leaves, bare boughs, blossoms, high grass; each time more crows sit on the fence and she is a little taller."""
    P.air("park49", 1.2)
    ground((.22, .24, .070), (.27, .20, .055), amp=.03, seed=119)
    for i in range(15):
        hb(O.WOOD(0), None, (-5.6 + .8 * i, 6.3, .62), (.10, .03, .62), bevel=.03)
    for z_ in (.35, .95):
        hb(O.WOOD(1), None, (0, 6.36, z_), (6, .03, .05), bevel=.01)
    hb(O.WOOD(1), None, (0, 6.3, 1.27), (6, .07, .03), bevel=.01)
    H0 = T0.house((3.9, 9.4, 0), 1.9, 1)[0]
    H0.rotation_euler = (0, 0, -.2)
    E, _ = tree((-2.5, 7.6, 0), 1.45, 281, 0, 1)
    r = random.Random(9)
    ms = [K.pbr(f"n_yr{i}", c, .75, sss=.2, bump=.6, bscale=20) for i, c in enumerate(((.60, .22, .035), (.66, .40, .045), (.80, .72, .46), (.22, .32, .070)))]
    TR = []
    for i in range(110):
        a, R_ = r.uniform(0, 2 * PI), 1.45 * math.sqrt(r.random())
        TR.append((ball(ms[(0, 1, 2, 3)[i % 4]], None, (-2.5 + R_ * math.cos(a), 7.2 + .6 * R_ * math.sin(a), 3.15 + r.uniform(-.45, 1.0) * (1 - .3 * R_)), (.001,) * 3), i % 4, r.uniform(.17, .32)))
    f = Z.folk("lady", (0, 5.0, 0), 0, .74)
    cyl(BRAS(), None, (.75, 5.15, .20), .05, .40)
    V.lathe("dsh", [(0, .40), (.26, .42), (.33, .50), (.31, .50), (.25, .44), (0, .42)], PETR(), None, n=50).location = (.75, 5.15, 0)
    PN = [(ball(K.pbr("n_pnt", (.62, .40, .17), .8, bump=.6), None, (0, 0, -9), (.030, .020, .020)), r.random(), r.uniform(-.2, .2), r.uniform(-.15, .15)) for i in range(26)]
    F_ = [Crow(i, hat=(None, "specs", None, "bow", None, "tie", None, "cap", None)[i]) for i in range(9)]
    GR = [K.tube("grs", [(x, y, 0), (x + .03, y, .10), (x + .08, y, .17)], .010, OLIV(), None, [1, .8, .2]) for x, y in [(r.uniform(-4, 4), r.uniform(5.5, 6.2)) for _ in range(70)]]
    LV = Leaves(40, 120)
    keylight(1.15, (0, 2.8, 1.5))
    assert E

    def anim(t, lt, u):
        yr = 4 * u * .999
        LV.put(t, 1. if yr < 1.2 else .02, 1)
        for o, k, s_ in TR:
            g = max(0, min(1, (yr - (0, 0, 2, 3)[k]) / .35 + (1 if k < 2 else 0))) * (1 - max(0, min(1, (yr - (.9, .9, 2.95, 9)[k]) / .35)))
            o.scale = (max(.0005, s_ * ease(g)),) * 3
        for i, o in enumerate(GR):
            o.scale = (1, 1, lerp(.3, 1.6, ease(seg(yr, 2, 3.4))))
        f.R.scale = (lerp(.70, .84, u),) * 3
        f.R.location, f.R.rotation_euler = (-.05, 4.95, .03 * abs(math.sin(5 * t))), (0, .04 * math.sin(2.5 * t), .75)
        th = .5 + .5 * math.sin(2 * PI * 4 * u * 1.5)
        f.pose(t, (.6, -.3 + .5 * (th < .3)), 1.1, .9, .5, .10, .08 * math.sin(2 * t), blink=lt - 1.3, a=(.44, -.30, .75 + .30 * th), b=hnd(-1, .5))
        for o, h, dx, dy in PN:
            e = (h + 1.5 * t) % 1
            o.location = (.36 + (.39 + dx) * e, 4.75 + (.38 + dy) * e, .85 + .5 * e - .92 * e * e) if th > .35 or e > .4 else (0, 0, -9)
        for i, c in enumerate(F_):
            on = ease(seg(yr, .30 + .38 * i, .55 + .38 * i))
            p = Vector((-2.35 + .60 * i, 6.27, 1.30))
            c.put(t, p.lerp(p + Vector((3 * (-1) ** i, 1.5, 3)), 1 - on), .25 * (1.5 - .4 * i), .92, (.5 * (2.5 - i) / 4, -.5), .5, .4 * (i == 2) * abs(math.sin(5 * t)), .3 * (math.sin(3 * t + i) > .8), .2, .2 * math.sin(1.2 * t + i), 0, .9, 1 - on, 12 * t + i)
        dolly(u, (-.85, .55, 1.25), (.75, .35, 1.45), (-.30, 5.6, 1.18), (.30, 5.6, 1.25), 24, (.02, -.03))
        return {}
    return anim


def s_finger(S, T):
    """Burghi's fear: the shadow of a beak grows on the wall behind him, he counts his claws and hides them in a pan, a boot and a tea pot; the tiny crow that casts the shadow stands before a lamp and holds out a napkin."""
    P.air("room49", .9)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    hb(K.pbr("n_wfg", (.42, .28, .12), .9, bump=.3), None, (0, 6.8, 2.2), (8, .08, 2.6), bevel=0)
    hb(LEATHER(), None, (0, 6.72, .15), (8, .03, .15), bevel=.01)
    sh = K.pbr("n_shw", (.060, .035, .018), 1.)
    SH = K.empty("shw", (1.05, 6.70, .9))
    k_ = 40
    P0 = [(.62 * math.cos(a), .72 * math.sin(a)) for a in np.linspace(0, 2 * PI, k_, endpoint=False)]
    K.mesh("shb", np.array([(x, 0, z_ - .30) for x, z_ in P0]), [tuple(range(k_))], sh, SH)
    K.mesh("shh", np.array([(.40 * math.cos(a) - .12, -.004, .52 + .38 * math.sin(a)) for a in np.linspace(0, 2 * PI, k_, endpoint=False)]), [tuple(range(k_))], sh, SH)
    BU_ = K.empty("bku", (-.42, 0, .56), SH)
    K.mesh("bku", np.array([(.08, -.008, .16), (.08, -.008, -.03), (-.62, -.008, -.06)]), [(0, 1, 2)], sh, BU_)
    BL_ = K.empty("bkl", (-.42, 0, .50), SH)
    K.mesh("bkl", np.array([(.08, -.008, .02), (.08, -.008, -.12), (-.50, -.008, -.02)]), [(0, 1, 2)], sh, BL_)
    b = fug()
    PNN = K.empty("pan", (0, 0, 0))
    V.lathe("pan", [(0, 0), (.13, 0), (.15, .10), (.14, .10), (.12, .012), (0, .012)], INK(), PNN, n=40)
    hb(O.WOOD(1), PNN, (.26, 0, .07), (.12, .018, .012), bevel=.008)
    TP = K.empty("tea", (0, 0, 0))
    V.lathe("tea", [(0, 0), (.09, 0), (.135, .07), (.11, .16), (.06, .19), (0, .20)], S0.TOM(), TP, n=44)
    K.tube("tea", [(.12, 0, .06), (.19, 0, .10), (.22, 0, .19)], .02, S0.TOM(), TP)
    ring(S0.TOM(), TP, (-.14, 0, .10), .055, .013, (PI / 2, 0, 0))
    ball(BRAS(), TP, (0, 0, .21), .022)
    C_ = Crow(2, hat="bow")
    LP = K.empty("lmp", (2.05, 4.55, 0))
    cyl(BRAS(), LP, (0, 0, .03), .12, .05)
    cyl(BRAS(), LP, (0, 0, .25), .016, .45)
    ball(glow("n_blb", (1, .78, .40), 2.0), LP, (0, 0, .52), .06)
    K.light("POINT", (2.0, 4.3, .6), 14, (1, .78, .44), .08)
    NP = hb(IVOR(), None, (0, 0, 0), (.09, .006, .08), bevel=.004)
    keylight(.9, (0, 2.8, 1.5))

    def anim(t, lt, u):
        g = ease(seg(u, .02, .55))
        SH.scale = (lerp(.45, 1.28, g),) * 3
        SH.location = (lerp(1.7, 1.25, g), 6.69, lerp(.65, 1.30, g))
        o = .30 * abs(math.sin(6 * t)) * (.15 < u < .68) + .02
        BU_.rotation_euler, BL_.rotation_euler = (0, o, 0), (0, -o, 0)
        hd = ease(seg(u, .30, .42))
        a1, a2 = lerp(2.5 + .15 * math.sin(7 * t), 1.15, hd), lerp(2.5 - .15 * math.sin(7 * t), 1.15, hd)
        rl = ease(seg(u, .76, .86))
        bu(T, t, lt, b, -.65 + .012 * math.sin(38 * t) * (1 - rl), 4.75, .45 * hd, z=0, look=(.75, .55 - 1.0 * rl), wide=1.5 - .4 * rl, brow=1.4, tilt=-.10 * hd, nod=.10 * rl, arms=(a1, a2), blink=lt - 9)
        for E, q, w_ in ((PNN, -1, a1), (TP, 1, a2)):
            y_ = ease(seg(u, .26, .40))
            hx, hz = -.65 + q * .42, .25
            E.location = (hx + q * 1.4 * (1 - y_), 4.50, hz - .10 + .02 * math.sin(38 * t) * y_)
            E.rotation_euler = (.9, 0, .3 * q)
        C_.put(t, (1.25, 4.45, .02), -.95, .72, (-.6, .35), .9, .95 * abs(math.sin(6 * t)) * (.15 < u < .68), 0, -.10 * (u < .7) + .15 * rl, 0, 0, .7)
        NP.location, NP.rotation_euler = (1.06, 4.20, .22 + .04 * math.sin(4 * t) * rl) if rl > 0 else (1.12, 4.24, .16), (.2, .05 * math.sin(4 * t), -.4)
        dolly(ease(u), (-.85, 1.05, 1.25), (.40, .45, 1.15), (-.10, 6, 1.35), (.45, 6, 1.05), lerp(24, 26, u), (-.04, .04))
        return {}
    return anim


def s_gifts(S, T):
    """The dish is empty of nuts... and a crow lays a piece of glass into it that sparkles; another brings a button, a paper clip, a small bead; the last comes with the lost lens cap in its beak; the girl's camera and her wide-open eyes above the edge."""
    P.air("park49", 1.2)
    ground((.22, .24, .070), (.27, .20, .055), amp=.03, seed=123)
    for i in range(5):
        tree((-6 + 3 * i, 11, 0), 1.7, 291 + i, 1.1, i)
    hb(O.WOOD(1), None, (0, 5.4, .42), (1.9, .75, .05), bevel=.03)
    for x in (-1.6, 1.6):
        cyl(O.WOOD(1), None, (x, 5.4, .2), .08, .42)
    V.lathe("dsh", [(0, 0), (.40, .02), (.56, .13), (.54, .13), (.39, .045), (0, .03)], PETR(), None, n=70).location = (.05, 5.05, .47)
    G1 = K.mesh("gls", np.array([(-.10, 0, 0), (.06, -.02, -.01), (.12, 0, .09), (0, .02, .15), (-.08, .05, .02), (.07, .05, .02), (.10, .05, .09), (0, .06, .13)]), [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], K.pbr("n_sgl", (.30, .52, .20), .06, coat=1., emit=(.3, .5, .15), es=.15), None)
    G2 = K.empty("btn", (0, 0, 0))
    cyl(S0.TOM(), G2, (0, 0, 0), .065, .018)
    ring(S0.TOM(), G2, (0, 0, .008), .058, .010)
    for q in (-1, 1):
        cyl(INK(), G2, (q * .016, 0, .011), .008, .006)
    G3 = K.tube("clp", [(-.09, 0, 0), (.06, 0, 0), (.08, .02, 0), (.06, .045, 0), (-.06, .045, 0), (-.075, .03, 0), (-.06, .013, 0), (.04, .013, 0)], .007, BRAS(), None)
    G4 = ball(K.pbr("n_bed", (.70, .30, .04), .12, coat=1.), None, (0, 0, 0), .042)
    G5 = K.empty("cap", (0, 0, 0))
    cyl(INK(), G5, (0, 0, 0), .125, .028, n=60)
    ring(PETR(), G5, (0, 0, .012), .116, .010)
    ring(BRAS(), G5, (0, 0, .015), .055, .006)
    GF = (G1, G2, G3, G4, G5)
    GL = [ball(glow("n_spk", (1, .85, .5), 3.), None, (0, 0, -9), .012) for _ in range(8)]
    F_ = [Crow(i, hat=("specs", None, "bow", None, "cap")[i]) for i in range(5)]
    f = Z.folk("lady", (0, 6.6, 0), 0, .84)
    CM = K.empty("cam", (0, 0, 0))
    hb(LEATHER(), CM, (0, 0, 0), (.13, .055, .08), bevel=.015)
    hb(BRAS(), CM, (0, 0, .09), (.10, .045, .015), bevel=.008)
    cyl(INK(), CM, (0, -.08, 0), .062, .08, (PI / 2, 0, 0))
    ball(K.pbr("n_lns", (.10, .16, .11), .04, coat=1.), CM, (0, -.115, 0), (.05, .014, .05))
    keylight(1.15, (0, 2.8, 1.6))

    def anim(t, lt, u):
        PL = ((-.18, 5.00, .545), (.20, 4.92, .525), (.05, 5.18, .525), (-.02, 4.88, .55), (.08, 5.02, .56))
        for i, (c, g) in enumerate(zip(F_, GF)):
            a = (.02, .24, .35, .45, .60)[i]
            i1, i2, i3 = ease(seg(u, a, a + .10)), ease(seg(u, a + .12, a + .16)), ease(seg(u, a + .18, a + .28)) if i < 4 else 0
            q = (-1, 1)[i % 2]
            st = Vector((PL[i][0] + q * .50, PL[i][1] + .06, .475))
            if i == 4:
                st = Vector((-.52, 4.95, .475))
                q = -1
            aw = Vector((q * (1.05 + .22 * (i // 2)), 5.65, .475))
            p = (st + Vector((q * 2.4, .5, 1.8)) * (1 - i1)).lerp(aw, i3)
            nod = .75 * i2 * (1 - ease(seg(u, a + .17, a + .20)))
            c.put(t, p, -q * lerp(1.25, .6, i3), 1.0, (-q * .5, -.6), .5, .15 * (i2 > 0), 0, nod, 0, 0, .8, (1 - i1) * (u >= a), 13 * t)
            if u < a:
                c.E.location = (0, 0, -9)
            bpy.context.view_layer.update()
            h = c.H.matrix_world @ Vector((0, -.27, -.03))
            g.location = h.lerp(Vector(PL[i]), i2) if u >= a else (0, 0, -9)
            g.rotation_euler = (lerp(1.2, .25 if i == 4 else 0, i2), 0, .5 * i + 4 * (1 - i2))
        for i, o in enumerate(GL):
            e = (1.1 * t + i / 8) % 1
            k = 0 if u < .56 else 4
            on = u > .16
            o.location = (PL[k][0] + .16 * math.cos(2.4 * i) * (.4 + e), PL[k][1] - .06, PL[k][2] + .06 + .16 * e) if on else (0, 0, -9)
            o.scale = (.013 * math.sin(PI * e),) * 3
        up = ease(seg(u, .70, .80))
        f.R.location, f.R.rotation_euler = (.35, 6.35, -.25 + .28 * up), (.10, .04 * math.sin(3 * t), 0)
        f.pose(t, (-.2, -.7), 1.1 + .5 * up, .9, .2 + .6 * up, .22, .10 * math.sin(2 * t), blink=lt - 9, a=hnd(1, .6 + 1.6 * up), b=(-.20, -.42, .75))
        bpy.context.view_layer.update()
        CM.location = f.B.matrix_world @ Vector((-.05, -.46, .78))
        CM.rotation_euler = (-.2, 0, .1)
        dolly(ease(u), (-.55, 2.75, 1.15), (.15, 2.05, 1.32), (-.05, 5.2, .72), (.10, 5.4, .84), lerp(27, 25, u), (.05, -.03))
        return {}
    return anim


def s_lostfound(S, T):
    """The crows' lost-property office: a wall of drawers, a scale, a parcel string; on the counter one sock, a key, a glove, a false tooth on a cushion; Burghi leafs in the big book, the clerk crow pulls a red scarf out of a drawer; Burghi feels for his neck: it is his own!"""
    P.air("room49", 1.1)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    hb(O.WOOD(1), None, (0, 7.0, 2.0), (4.6, .12, 2.3), bevel=0)
    KB = []
    for i in range(13):
        for j in range(6):
            x, z_ = -3.6 + .60 * i, .75 + .42 * j
            D = K.empty("drw", (x, 6.86, z_))
            hb((O.WOOD(0), O.WOOD(2), O.WOOD(0))[(i + 2 * j) % 3], D, (0, 0, 0), (.27, .04, .18), bevel=.012)
            hb(IVOR(), D, (0, -.045, .05), (.10, .004, .035), bevel=0)
            ball(BRAS(), D, (0, -.055, -.06), .024)
            KB.append(D)
    hb(O.WOOD(1), None, (0, 5.5, .42), (2.7, .36, .40), bevel=.03)
    hb(LEATHER(), None, (0, 5.5, .84), (2.75, .40, .025), bevel=.01)
    K.tube("sck", [(-1.95, 5.35, .92), (-1.70, 5.35, .92), (-1.60, 5.36, .95), (-1.58, 5.42, 1.16)], .055, S0.TOM(), None, [.8, 1, 1, .95])
    ring(MUST(), None, (-1.58, 5.42, 1.15), .055, .012)
    ring(BRAS(), None, (-1.28, 5.30, .90), .055, .013)
    hb(BRAS(), None, (-1.13, 5.30, .90), (.10, .010, .012), bevel=.003)
    hb(BRAS(), None, (-1.06, 5.27, .90), (.010, .030, .012), bevel=.003)
    ball(MUST(), None, (1.72, 5.35, .90), (.17, .13, .055))
    ball(IVOR(), None, (1.72, 5.33, .985), (.038, .032, .045))
    for q in (-1, 1):
        ball(IVOR(), None, (1.72 + q * .018, 5.33, .945), (.014, .02, .03))
    BK = K.empty("bok", (-.55, 5.25, .88))
    for q in (-1, 1):
        hb(LEATHER(), BK, (q * .19, 0, 0), (.19, .14, .012), bevel=.004)
        hb(IVOR(), BK, (q * .175, 0, .022), (.17, .125, .014), bevel=.004)
        for j in range(4):
            hb(INK(), BK, (q * .175, .075 - .045 * j, .038), (.12, .004, .001), bevel=0)
    PG = [hb(IVOR(), BK, (0, 0, -9), (.085, .12, .002), bevel=0) for _ in range(3)]
    b = fug(False)
    C_ = Crow(1, hat="specs")
    ER = K.empty("scf", (0, 0, -9))
    a, f = np.meshgrid(np.linspace(0, 1, 16), np.linspace(-1, 1, 4))
    o = K.mesh("scf", np.stack([.075 * f + .03 * np.sin(5 * a), .03 * np.sin(7 * a + 2 * f), -.52 * a], -1).reshape(-1, 3), OK.grid(16, 4), S0.TOM(), ER)
    o.modifiers.new("s", "SOLIDIFY").thickness = .014
    for i in range(5):
        hb(S0.TOM(), ER, (-.03 + .03 * i - .03, .02, -.55), (.008, .008, .04), bevel=.003)
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        for i, o in enumerate(PG):
            e = (1.6 * t + i / 3) % 1
            a = PI * e
            o.location, o.rotation_euler = ((.085 * math.cos(a), 0, .04 + .085 * math.sin(a)), (0, -a, 0)) if u < .4 else ((0, 0, -9), (0, 0, 0))
        op = ease(seg(u, .34, .46))
        D = KB[8 * 6 + 1]
        D.location.y = 6.86 - .22 * op * (1 - .6 * seg(u, .6, .7))
        gv = ease(seg(u, .54, .70))
        cx = lerp(1.05, .62, gv)
        C_.put(t, (cx, 5.62, .87), lerp(PI - .2, -.55, ease(seg(u, .50, .60))) if u > .32 else -.75, 1.15, (-.5, -.1), .6, .3 * (u > .56), 0, .15, .15 * math.sin(3 * t) * (u > .7), 0, .8)
        bpy.context.view_layer.update()
        h = C_.H.matrix_world @ Vector((0, -.28, -.05))
        ER.location = h if u > .50 else (0, 0, -9)
        ER.rotation_euler = (0, .2 * math.sin(3 * t), .3)
        gp = ease(seg(u, .74, .84))
        bu(T, t, lt, b, -.45, 5.95, .35 * gp + .15, z=.42, look=(lerp(-.1, .8, seg(u, .34, .4)), lerp(-.7, .1, seg(u, .34, .4))), wide=1 + .6 * gp, brow=.7 + .7 * gp, tilt=-.10 * gp, nod=.20 * (u < .36), arms=(1.5, lerp(1.5, 3.0, gp)), blink=lt - 1.2)
        dolly(ease(u), (-.95, .95, 1.75), (.55, 1.25, 1.45), (-.25, 6, 1.18), (.15, 6, 1.22), lerp(24, 27, u), (-.03, .04))
        return {}
    return anim


def s_chart(S, T):
    """Ziad balances on a seesaw of science: on one side a heap of presents, on the other a question mark of brass, mirrored for Arabic; it tips to and fro; a crow lays a bottle cap to the presents, another sits on the question; Ziad shrugs with a smile."""
    P.air("head49", 1.2)
    hb(K.pbr("n_flr", (.12, .155, .085), .5, coat=.3), None, (0, 6, -.06), (9, 6, .05), bevel=0)
    PV = K.prim("cone", "piv", S0.TOM(), None, loc=(0, 5.3, .22), radius1=.34, radius2=.05, depth=.46, vertices=40)
    SW = K.empty("see", (0, 5.3, .50))
    hb(O.WOOD(0), SW, (0, 0, 0), (2.25, .26, .045), bevel=.03)
    r = random.Random(11)
    ms = (BRAS(), S0.TOM(), MUST(), OLIV(), COPP(1), K.pbr("n_sgl", (.30, .52, .20), .06, coat=1.))
    for i in range(34):
        x, h = r.gauss(0, .20), r.random()
        x *= 1 - .6 * h
        p = (-1.70 + x, r.uniform(-.16, .16) * (1 - .6 * h), .09 + .42 * h)
        k = i % 4
        if k == 0:
            cyl(ms[i % 6], SW, p, .06, .03, (r.uniform(-.6, .6), r.uniform(-.6, .6), 0))
        elif k == 1:
            ball(ms[i % 6], SW, p, .05)
        elif k == 2:
            ring(ms[i % 6], SW, p, .05, .013, (r.uniform(0, 1.5), r.uniform(0, 1.5), 0))
        else:
            hb(ms[i % 6], SW, p, (.05, .035, .03), (r.uniform(-.5, .5), r.uniform(-.5, .5), r.random()), bevel=.01)
    ball(ms[0], SW, (-1.70, 0, .12), (.36, .20, .12))
    Q = K.empty("que", (1.70, 0, .06), SW)
    pts = [(-(.20 * math.cos(a)), 0, .62 + .20 * math.sin(a)) for a in np.linspace(PI * 1.02, -PI * .35, 22)]
    pts = [(-x, y, z_) for x, y, z_ in pts]
    pts = [(-x, y, z_) for x, y, z_ in pts] + [(0, 0, .36), (0, 0, .22)]
    K.tube("que", pts, .055, BRAS(), Q)
    ball(BRAS(), Q, (0, 0, .075), .07)
    z = ziad((0, 5.3, 0))
    C1, C2 = Crow(0, hat="tie"), Crow(3)
    CP = cyl(COPP(1), None, (0, 0, 0), .06, .03)
    for i in range(7):
        a = PI * (.12 + .76 * i / 6)
        ball((MUST(), COPP(1), OLIV())[i % 3], None, (4.4 * math.cos(a), 10, .5 + 3.4 * math.sin(a)), .20 + .05 * (i % 3))
    keylight(1.15, (0, 2.8, 1.6))
    assert PV

    def anim(t, lt, u):
        l1, l2 = ease(seg(u, .26, .34)), ease(seg(u, .56, .64))
        th = .055 * math.sin(2.1 * t) - .09 * math.exp(-5 * max(0, u - .34)) * (u > .34) + .10 * math.sin(PI * seg(u, .64, .84))
        SW.rotation_euler = (0, th, 0)
        z.location, z.rotation_euler = (0, 5.3, .545), (0, -.5 * th, 0)
        sh = .5 + .5 * math.sin(3 * t)
        zi(T, t, z, (.48, -.20, 1.12 + .16 * sh, .3, .5), (-.48, -.20, 1.12 + .16 * sh, -.3, .5), 1, yaw=.45 * math.sin(1.3 * t), pitch=-.02, tilt=.10 * math.sin(1.7 * t), lean=-1.2 * th, brows=1.0, blink=lt - 1.7)
        w1 = Vector((-1.70 * math.cos(th), 5.25, .50 + 1.70 * math.sin(th) + .58))
        w2 = Vector((1.70 * math.cos(th), 5.28, .50 - 1.70 * math.sin(th) + .93))
        p1 = (w1 + Vector((-.35, -.15, -.25))) + Vector((-1.8, 0, 1.4)) * (1 - l1) + Vector((-.6, 0, .9)) * ease(seg(u, .42, .60))
        C1.put(t, p1, 1.1, .95, (.4, -.3), .6, 0, 0, .3 * l1 * (u < .42), 0, 0, .8, 1. if u < .26 or u > .38 else .5, 12 * t)
        CP.location = p1 + Vector((.26, -.12, .24)) if u < .38 else w1 + Vector((0, 0, .02))
        C2.put(t, w2 + Vector((1.6, 0, 1.6)) * (1 - l2), -.35, .95, (-.5, -.2), 1., 0, 0, .1, .25 * l2 * math.sin(1.5 * t), 0, .7, 1 - l2, 11 * t)
        dolly(u, (.55, .05, 1.35), (-.45, .15, 1.55), (.05, 5.5, 1.28), (-.05, 5.5, 1.32), 24, (.04, -.04))
        return {}
    return anim


def s_idea(S, T):
    """The solution strikes: from Burghi's head a street lantern pops up instead of a light bulb, lights, moths come; he takes a basket, spins it, sets off at once in the wrong direction... comes back past Ziad the other way."""
    P.air("dusk49", 1.1)
    hb(K.pbr("n_cob", (.20, .17, .11), .8, bump=1.2, bscale=14), None, (0, 6, -.05), (9, 6, .05), bevel=0)
    for i in range(6):
        T0.house((-6.4 + 2.1 * i, 8.6 + .3 * (i % 2), 0), 1.55, i, 0, .9)
    z = ziad((.75, 4.95, 0))
    b = fug()
    L_ = K.empty("lan", (0, 0, .40), bpy.data.objects["b_head"])
    cyl(INK(), L_, (0, 0, .20), .018, .40)
    li = K.pbr("n_lgl", (.85, .62, .28), .5, emit=(1, .70, .26), es=0)
    cyl(li, L_, (0, 0, .50), .070, .17, n=6)
    cyl(BRAS(), L_, (0, 0, .41), .085, .02, n=6)
    K.prim("cone", "ltp", BRAS(), L_, loc=(0, 0, .62), radius1=.11, radius2=.01, depth=.09, vertices=6)
    LT = K.light("POINT", (0, 0, 0), 0, (1, .74, .36), .08)
    BA = K.empty("bas", (0, 0, 0))
    V.lathe("bas", [(0, 0), (.14, 0), (.20, .17), (.185, .17), (.13, .02), (0, .02)], K.pbr("n_bsk", (.52, .33, .12), .9, bump=2., bscale=26), BA, n=40)
    K.tube("bas", [(.19 * math.cos(a), 0, .16 + .20 * math.sin(a)) for a in np.linspace(0, PI, 14)], .012, O.WOOD(0), BA)
    MT = [(ball(IVOR(), None, (0, 0, -9), (.024, .010, .016)), i) for i in range(6)]
    keylight(1.05, (0, 2.8, 1.5))

    def anim(t, lt, u):
        pp = seg(u, .04, .12)
        k = pp * (1 + .35 * math.sin(PI * pp)) if pp < 1 else 1 + .08 * math.exp(-20 * (u - .12)) * math.sin(60 * (u - .12))
        L_.scale = (max(.001, k),) * 3
        on = (u > .14) * (1 if u > .20 else .5 + .5 * math.sin(60 * t))
        li.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.2 * on
        g1, g2 = ease(seg(u, .56, .70)), ease(seg(u, .76, .98))
        x = -.55 - 2.9 * g1 + 5.4 * g2
        ro = .15 if u < .5 else lerp(-1.3, 1.3, seg(u, .71, .76))
        bu(T, t, lt, b, x, 4.55 - .35 * seg(u, .70, .76), ro, z=.12 * math.sin(PI * seg(u, .10, .20)), look=(.5, .1), wide=1.4, brow=1.2, tilt=.05 * math.sin(6 * t), arms=(2.1 + .3 * math.sin(5 * t) * (u < .5), 2.3), blink=lt - 9)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_head"].matrix_world @ Vector((0, -.15, .88))
        LT.location, LT.data.energy = h, 26 * on
        bi = ease(seg(u, .32, .42))
        BA.location, BA.rotation_euler = (x + .42, 4.35 - .35 * seg(u, .70, .76), .42 + .5 * math.sin(PI * bi)) if bi > 0 else (0, 0, -9), (0, 2 * PI * bi, .3)
        for o, i in MT:
            a = 3.4 * t + 1.05 * i
            o.location = h + Vector((.26 * math.cos(a), .2 * math.sin(a), .10 * math.sin(2.3 * a + i))) if u > .24 else (0, 0, -9)
            o.rotation_euler = (0, .8 * math.sin(30 * t + i), a)
        dx = max(-1, min(1, .5 * (x - .75)))
        zi(T, t, z, (.40, -.24, 1.05 + .1 * (u > .8), .1, .2), (-.36, -.26, 1.10, -.1, .2), 1, yaw=.85 * dx, pitch=-.02, brows=.8 + .4 * (u > .6), blink=lt - 1.5)
        dolly(u, (-.65, .35, 1.25), (.35, .15, 1.45), (-.20, 5.2, 1.12), (.15, 5.2, 1.18), 24, (-.03, .03))
        return {}
    return anim


def s_market(S, T):
    """The market at evening, lanterns, pumpkins, cheeses, brass; Ziad calls after Burghi between the stalls; the basket comes back at speed out of the crowd, on a mountain of sacks; on the sack is drawn a nut; the seller has a feather in his hat."""
    P.air("dusk49", 1.15)
    hb(K.pbr("n_cob", (.20, .17, .11), .8, bump=1.2, bscale=14), None, (0, 6, -.05), (9, 6, .05), bevel=0)
    r = random.Random(12)
    for i in range(5):
        x, y = (-2.9, -1.75, 1.9, 3.0, .1)[i], (6.2, 8.0, 6.4, 8.2, 9.6)[i]
        for q in (-1, 1):
            cyl(O.WOOD(1), None, (x + q * .85, y - .4, 1.05), .035, 2.1)
        for j in range(7):
            hb((S0.TOM(), IVOR(), MUST(), IVOR(), OLIV(), IVOR(), COPP(1))[2 * (i % 3) if j % 2 == 0 else 1], None, (x - .81 + .27 * j, y - .35, 2.10), (.133, .62, .02), (.35, 0, 0), bevel=0)
        hb(O.WOOD(0), None, (x, y - .3, .62), (.85, .42, .05), bevel=.02)
        hb(O.WOOD(1), None, (x, y - .3, .30), (.78, .36, .30), bevel=.02)
        for j in range(15):
            p = (x - .66 + .33 * (j % 5), y - .55 + .24 * (j // 5), .76)
            if i % 3 == 0:
                ball((COPP(1), MUST(), OLIV())[j % 3], None, p, (.14, .13, .11))
            elif i % 3 == 1:
                cyl((MUST(), IVOR())[j % 2], None, p, .13, .11)
            else:
                V.lathe("pot", [(0, -.09), (.08, -.09), (.12, 0), (.05, .09), (.07, .13), (0, .13)], (BRAS(), COPP(0), PETR())[j % 3], None, n=26).location = p
    for i in range(9):
        x = -4 + i
        ball(glow("n_ltn", (1, .66, .26), 1.6), None, (x, 6.9 + .3 * (i % 2), 2.55 - .16 * math.sin(PI * ((i * .37) % 1))), (.10, .10, .13))
    K.tube("ltn", [(-4.5 + .5 * i, 7.05, 2.72 - .10 * math.sin(PI * (i % 2))) for i in range(19)], .008, INK(), None)
    FK = [Z.folk(k, (0, 0, 0), 0, 1.0) for k in ("mason", "clerk1", "captain")]
    FE = K.tube("fea", [(0, 0, 0), (.06, .02, .14), (.16, .03, .22)], .022, INK(), FK[0].H, [1, .9, .2])
    FE.location = (.15, -.05, .32)
    z = ziad((-.95, 4.85, 0))
    b = fug()
    CT = K.empty("crt", (0, 0, 0))
    hb(O.WOOD(0), CT, (0, 0, .28), (.55, .34, .04), bevel=.02)
    WH = [K.empty("whl", (q * .36, -.38, .19), CT) for q in (-1, 1)]
    for W in WH:
        ring(O.WOOD(1), W, (0, 0, 0), .17, .024, (PI / 2, 0, 0))
        for j in range(4):
            hb(O.WOOD(1), W, (0, 0, 0), (.16, .012, .013), (0, PI * j / 4, 0), bevel=0)
    for i in range(7):
        x, z_ = ((-.32, .50), (.0, .50), (.32, .50), (-.17, .82), (.17, .82), (-.02, 1.12), (.38, .80))[i][0], ((-.32, .50), (.0, .50), (.32, .50), (-.17, .82), (.17, .82), (-.02, 1.12), (.38, .80))[i][1]
        if i == 6:
            continue
        E = K.empty("sck", (x, 0, z_), CT)
        ball(K.pbr("n_sac", (.56, .41, .22), .95, bump=1.2, bscale=40), E, (0, 0, 0), (.20, .20, .19))
        ball(K.pbr("n_sac", (.56, .41, .22), .95, bump=1.2, bscale=40), E, (0, 0, .20), (.07, .07, .06))
        ring(S0.TOM(), E, (0, 0, .165), .058, .014)
        nut(E, (0, -.19, .0), .62)
    keylight(1.1, (0, 2.8, 1.5))

    def anim(t, lt, u):
        e = ease(seg(u, .36, .80))
        x = lerp(3.9, .95, e)
        CT.location, CT.rotation_euler = (x, 4.75, .02 * abs(math.sin(14 * t)) * (1 - e)), (0, .06 * math.sin(PI * seg(u, .74, .90)) + .015 * math.sin(16 * t) * (1 - e), 0)
        for W in WH:
            W.rotation_euler = (0, -x / .17, 0)
        bu(T, t, lt, b, x + .02, 4.80, -.30, z=1.36 + .04 * math.sin(9 * t) * (1 - e), look=(-.7, -.2), wide=1.2, brow=.9, tilt=.08 * math.sin(7 * t) * (1 - e), arms=(2.5, 2.4 + .2 * math.sin(6 * t)), blink=lt - 1.9)
        dg = math.sin(PI * seg(u, .60, .86))
        zi(T, t, z, (.44, -.22, 1.10 + .20 * dg, .2, .4), (-.36, -.24, 1.14, -.1, .2), 1, yaw=.65, pitch=.06 * dg, lean=-.08 * dg, brows=.9 + .5 * dg, blink=lt - 1.2)
        for i, f in enumerate(FK):
            f.R.location, f.R.rotation_euler = ((1.95, 6.95, 0), (-.35 + .5 * math.sin(.5 * t), 7.6, .02 * abs(math.sin(5 * t))), (-2.7, 7.0, 0))[i], (0, .03 * math.sin(2 * t + i), (-.4, .5, .3)[i])
            f.pose(t, (.5 * math.sin(t + i), 0), 1, .7, .5, 0, .05 * math.sin(2 * t + i), blink=lt - 1 - .4 * i, a=hnd(1, .5 + 1.2 * (i == 0) * (.5 + .5 * math.sin(4 * t))), b=hnd(-1, .5))
        dolly(u, (-.55, .15, 1.35), (.55, -.05, 1.55), (-.25, 5.6, 1.22), (.10, 5.6, 1.35), 24, (.03, -.03))
        return {}
    return anim
