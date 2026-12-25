"""FILM 50, scene 10: the island that moved.

Lines: 0 B and this is the second accused! it has a tail! | 1 Z a whale?! what a beautiful idea! | 2 B sailors went ashore on an island... with no sand and no trees! | 3 Z yes! this is a very old tale! | 4 B then they sat down to rest... and suddenly the ground moves! | 5 Z and they drew that island on the maps for hundreds of years! | 6 B have I bought a whale?! and where do I put the door?! | 7 Z no, Burghi! there is no whale as long as a city! | 8 B do not raise your voice! it has begun to cry!"""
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
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    import atlas as M0
    import milky as Y0
    import roost as N0
    from atlas import CHRT, PAP, PUM, SND, WAT, Chair, Chart, Crab, Hull, Land, Raft, Sea, Whale, deed, isle, mapsky, owner, palm, pum, rose, seller, swell, town, ziad
    from milky import room, BRAS, IVOR, OLIV, STEEL
    from roost import COPP, BARK, STONE9
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi


def hnd(q, a, y=-.16):
    """Where a person's hand is when the arm is lifted by a (0 hangs down, PI / 2 straight out, PI up); q = +1 screen right, -1 left."""
    return (q * (.26 + .32 * math.sin(a)), y, .80 - .38 * math.cos(a))
SOURCES = [(3, 3, "Library of Congress"), (5, 5, "Library of Congress")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_tail)), dict(t0=w(1) - .3, f=live(s_idea)), dict(t0=w(2) - .3, f=live(s_ashore)), dict(t0=w(3) - .3, f=live(s_book)),
            dict(t0=w(4) - .3, f=live(s_picnic)), dict(t0=w(5) - .3, f=live(s_atlas)), dict(t0=w(6) - .3, f=live(s_door)), dict(t0=w(7) - .3, f=live(s_ruler)),
            dict(t0=w(8) - .3, f=live(s_cry))]


def s_tail(S, T):
    """The sea is quiet; between two ships a tail as wide as a house comes up, black against the evening, water runs off it; Burghi on a buoy with a magnifying glass holds a wanted poster of a tail next to it: the same!"""
    P.air("eve50", 1.35)
    SK = mapsky(24., 137, warm=True)
    Se = Sea(.9, (1.4, 22), (-14, 14))
    wm = K.pbr("a_whl", (.050, .135, .125), .45, coat=.3, bump=.3, bscale=6)
    TL = K.empty("tal", (0, 0, 0))
    K.tube("tal", [(0, .3, -2.2), (0, .12, -1.0), (0, 0, .2)], .30, wm, TL, [1.8, 1.2, .55])
    for q in (-1, 1):
        a, f = np.meshgrid(np.linspace(0, 1, 16), np.linspace(-1, 1, 11))
        w = .46 * np.sin(PI * np.clip(a * .86 + .14, 0, 1)) ** .8
        K.mesh("tal", np.stack([q * 1.75 * a ** .85, -.06 + .16 * a ** 2, .18 + .62 * a ** 1.2 + w * f * (1 - .2 * f) - .10 * np.sin(PI * a)], -1).reshape(-1, 3), OK.grid(16, 11), wm, TL).modifiers.new("s", "SOLIDIFY").thickness = .09
    DR = [(ball(K.pbr("a_drp", (.50, .72, .56), .08, coat=1.), None, (0, 0, -9), .03), random.Random(i).uniform(-1.6, 1.6), random.Random(i + 50).random()) for i in range(46)]
    RI = [ring(IVOR(), None, (0, 0, -9), 1., .014) for _ in range(4)]
    b = owner()
    BY = K.empty("buy", (0, 0, 0))
    V.lathe("buy", [(0, -.3), (.45, -.28), (.55, 0), (.45, .14), (0, .16)], S0.TOM(), BY, n=60)
    ring(IVOR(), BY, (0, 0, .0), .55, .045)
    PO = K.empty("pos", (0, 0, 0))
    hb(IVOR(), PO, (0, 0, 0), (.27, .008, .32), bevel=.004)
    for q in (-1, 1):
        K.mesh("pos", np.array([(0, -.012, -.06), (q * .20, -.012, .10), (q * .16, -.012, .16), (q * .03, -.012, .06)]), [(0, 1, 2, 3)], INK(), PO, smooth=False)
    hb(INK(), PO, (0, -.012, -.12), (.018, .001, .08), bevel=0)
    hb(S0.TOM(), PO, (0, -.012, .25), (.20, .001, .025), bevel=0)
    hb(S0.TOM(), PO, (0, -.012, -.26), (.12, .001, .02), bevel=0)
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        r_ = ease(seg(u, .02, .30))
        dn = ease(seg(u, .84, 1.0))
        z_ = lerp(-1.5, 1.05, r_) - 2.3 * dn
        TL.location = (.85, 7.6, z_)
        TL.rotation_euler = (.10 - .45 * dn + .06 * math.sin(1.2 * t), .05 * math.sin(.9 * t), .12 * math.sin(.7 * t))
        TL.scale = (1.25,) * 3
        for o, x, p in DR:
            e = (.8 * t + p) % 1
            o.location = (.85 + 1.25 * x, 7.35, z_ + .5 + .3 * abs(x) - 1.9 * e * e) if r_ > .3 else (0, 0, -9)
            o.scale = (.018 + .02 * p, .018 + .02 * p, .04 + .04 * e)
        for i, o in enumerate(RI):
            e = (.45 * t + i / 4) % 1
            o.location = (.85, 7.5, float(Se.h(.85, 7.5, t)) + .03)
            o.scale = (.6 + 1.9 * e, .5 + 1.2 * e, 1 - e)
        h = float(Se.h(-1.35, 4.9, t))
        BY.location, BY.rotation_euler = (-1.35, 4.9, h + .05), (.05 * math.sin(1.6 * t), .07 * math.sin(1.4 * t), 0)
        bu(T, t, lt, b, -1.35, 4.88, -.75 + .5 * seg(u, .5, .58), z=h + .21, look=(.8 - .6 * seg(u, .5, .58), .6), wide=1.35, brow=1.1, tilt=.07 * math.sin(1.4 * t), arms=(lerp(1.3, 2.1, seg(u, .30, .42)), 1.6 + .3 * math.sin(7 * t)), blink=lt - 2.)
        PO.location = (-.72, 4.62, h + lerp(.7, 1.42, ease(seg(u, .30, .42))))
        PO.rotation_euler = (0, .06 * math.sin(4 * t), -.15)
        dolly(u, (-.95, .1, .75), (.45, -.15, 1.35), (-.25, 6.4, 1.35), (.05, 6.4, 1.30), lerp(22, 21, u), (-.06, .05))
        return {}
    return anim


def s_idea(S, T):
    """Under water: Ziad in a brass diving bell with a round window; past the glass glides the friendly whale, its eye as large as his head; they look at each other; the eye winks; Ziad lays a hand on the pane."""
    P.air("deep50", 1.25)
    W_ = Whale()
    BL = K.empty("bel", (0, 0, 0))
    ring(BRAS(), BL, (0, 0, 1.40), 1.02, .11, (PI / 2, 0, 0))
    for k in range(12):
        a = 2 * PI * k / 12
        ball(COPP(1), BL, (1.02 * math.cos(a), -.11, 1.40 + 1.02 * math.sin(a)), .045)
    cyl(K.pbr("a_pan", (.80, .92, .74), .03, alpha=.05, coat=1.), BL, (0, .04, 1.40), .98, .02, (PI / 2, 0, 0), n=80)
    r_in = K.pbr("a_bin", (.24, .13, .045), .6, bump=.4, bscale=8)
    n = 60
    a = np.linspace(0, 2 * PI, n, endpoint=False)
    K.mesh("bin", np.concatenate([np.stack([1.02 * np.cos(a), 0 * a + .05, 1.40 + 1.02 * np.sin(a)], -1), np.stack([np.clip(9 * np.cos(a), -5, 5), 0 * a + .05, 1.4 + np.clip(9 * np.sin(a), -3, 3)], -1)]), [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], r_in, BL, smooth=False)
    BL.location = (.35, 6.0, 0)
    for i, (x, z_) in enumerate(((-1.6, .8), (-1.6, 1.7), (2.2, 1.0), (2.2, 2.0))):
        cyl(BRAS(), None, (x, 5.98, z_), .22, .08, (PI / 2, 0, 0), n=40)
        cyl(IVOR(), None, (x, 5.93, z_), .18, .02, (PI / 2, 0, 0), n=40)
        hb(S0.TOM(), None, (x + .04, 5.91, z_ + .04), (.012, .004, .10), (0, .7 * i, 0), bevel=0)
    hb(O.WOOD(0), None, (0, 5, -.06), (5, 2.2, .05), bevel=0)
    z = ziad((0, 0, 0))
    FI = [(Y0.Fish((S0.TOM(), MUST(), OLIV())[i % 3], IVOR(), False), i) for i in range(5)]
    WD = [(ball(K.pbr("a_bub", (.62, .80, .62), .08, coat=1., alpha=.35), None, (0, 0, -9), .05), random.Random(i).uniform(-1, 1.6), random.Random(i + 9).random()) for i in range(16)]
    L_ = K.light("POINT", (.35, 7.0, 2.6), 90, (.80, 1, .70), .3)
    keylight(1.0, (0, 2.6, 1.6))
    assert L_

    def anim(t, lt, u):
        x = lerp(4.6, 1.70, ease(seg(u, .0, .40))) - .5 * seg(u, .4, 1)
        wk = 1 if .62 < u < .72 else 0
        W_.put(t, (x, 8.0, 2.35 + .06 * math.sin(1.1 * t)), .12, 1.65, .25, float(wk), (-.5, -.2))
        for f, i in FI:
            f.put(t + i, (((1.9 * i - .5 * t) % 5) - 2, 9.6 + .2 * i, .7 + .35 * i), (0, 0, 0), .32, .2, (0, 0))
        for o, bx, p in WD:
            e = (.35 * t + p) % 1
            o.location = (bx, 7.0, .3 + 2.4 * e)
            o.scale = (.02 + .03 * p,) * 3
        hd = ease(seg(u, .40, .54))
        z.location = (-.55, 5.0, 0)
        zi(T, t, z, (lerp(.34, .62, hd), lerp(-.20, .62, hd), lerp(1.0, 1.42, hd), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.5, 1.15, hd) - .6 * seg(u, .80, .88), pitch=-.05, lean=.03, brows=1.0, blink=lt - 1.4)
        dolly(u, (-.65, .75, 1.45), (.45, 1.15, 1.35), (.05, 5.9, 1.35), (.15, 5.9, 1.35), lerp(24, 28, u), (.05, -.04))
        return {}
    return anim


def s_ashore(S, T):
    """An old wood-cut in motion: a paper rowing boat with four small sailors lands on a dark, smooth, wet hill in the sea; they walk about, look for a palm, for sand, knock on the ground: hollow; one plants a tiny folding chair."""
    P.air("sea50", 1.3)
    SK = mapsky(24., 139)
    Se = Sea(.8, (1.4, 22), (-14, 14))
    W_ = Whale()
    RB = rowboat((0, 0, 0), 0., .62, (.40, .085, .030))
    fs = []
    for i in range(4):
        f = folk(("mason", "clerk2", "clerk1", "lady")[i], (0, 0, 0), 0, .42)
        cyl((S0.TOM(), MUST(), IVOR(), OLIV())[i], f.H, (0, .02, .36), .25, .10, n=40)
        fs.append((f, i))
    CH = Chair()
    V_ = Hull("old")
    keylight(1.2, (0, 2.8, 1.6))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        V_.put((3.3, 13.0, .10 + .06 * math.sin(1.4 * t)), .3, 1.0, (.04 * math.sin(1.4 * t), 0))
        W_.put(t, (.45, 6.4, .62 + .02 * math.sin(1.1 * t)), 0, 1.75, 0, 1., (0, 0))
        la = ease(seg(u, 0, .22))
        h = float(Se.h(-1.9, 5.4, t))
        RB.location = (lerp(-4.6, -1.95, la), 5.45, h + .10)
        RB.rotation_euler = (.05 * math.sin(2 * t), .05 * math.sin(1.7 * t), .06)
        for f, i in fs:
            k = seg(u, .22 + .05 * i, .46 + .05 * i)
            tx = (-.75, -.15, .5, 1.05)[i]
            sx = RB.location.x - .5 + .32 * i
            x = lerp(sx, tx, ease(k))
            top = .62 - 1.75 * .08 * ((x - .15) / 1.2) ** 2 + .0
            f.R.location = (x, lerp(5.45, 5.95, k), lerp(h + .18, top, ease(min(1, 2 * k))) + .10 * abs(math.sin(9 * t + i)) * (0 < k < 1))
            f.R.rotation_euler = (0, 0, lerp(.6, .3 * math.sin(1.5 * t + 2 * i), k))
            s = math.sin(5 * t + 2 * i)
            if i == 1 and k >= 1:
                f.pose(t, (0, -.9), 1.1, .7, 0, .35, 0, .35, blink=lt, a=(.25, -.45, .35 + .12 * abs(math.sin(8 * t))), b=None)
            else:
                f.pose(t, (.7 * s, -.3), 1.2, .9, .4 * s * (k >= 1), .05, 0, 0, blink=lt - i, a=hnd(1, 1.3 + .8 * (k >= 1) * abs(s), -.2), b=hnd(-1, 1.0, -.2))
        c = ease(seg(u, .62, .74))
        CH.put((.78, 5.75, .57), .1, .52, 1 - c)
        dolly(u, (-.95, .55, 1.05), (.65, .65, 1.35), (-.55, 6.0, .72), (.25, 6.0, .72), lerp(24, 28, u), (-.05, .05))
        return {}
    return anim


def s_book(S, T):
    """A book older than the two of them together opens on a stone lectern; out of its page a paper sea with a paper whale folds up on two brass wires; Ziad turns a crank in the binding and the picture sails up and down; dust everywhere."""
    P.air("nite50", 1.5)
    room(0, 8.2, 141)
    hb(K.pbr("a_stn", (.36, .29, .17), .95, bump=.9, bscale=7), None, (.35, 5.6, .40), (.95, .55, .42), bevel=.04)
    BK = []
    for q in (-1, 1):
        G_ = K.empty("bkh", (.35, 5.5, .86))
        hb(LEATHER(), G_, (q * .62, 0, 0), (.64, .52, .022), bevel=.01)
        hb(PAP(), G_, (q * .60, 0, .05), (.58, .48, .034), bevel=.006)
        for cx in (-1, 1):
            hb(BRAS(), G_, (q * 1.20, cx * .46, .0), (.06, .06, .03), bevel=.01)
        BK.append((G_, q))
    PG = K.empty("pop", (.35, 5.5, .95))
    WV = []
    for j in range(4):
        E = K.empty("wvl", (0, .30 - .20 * j, 0), PG)
        n = 40
        x = np.linspace(-1.0, 1.0, n)
        top = .16 + .05 * np.abs(np.sin(4.5 * x + j))
        K.mesh("wvl", np.concatenate([np.stack([x, 0 * x, 0 * x], -1), np.stack([x, 0 * x, top], -1)]), OK.grid(n, 2), (PETR(), CHRT())[j % 2], E, smooth=False)
        K.tube("wvl", [(a_, -.004, b_) for a_, b_ in zip(x, top)], .009, IVOR(), E)
        WV.append((E, j))
    WP = K.empty("whp", (0, .19, .26), PG)
    a = np.linspace(0, 2 * PI, 60, endpoint=False)
    K.mesh("whp", np.stack([.52 * np.cos(a) - .05, 0 * a, .24 * np.sin(a) * np.where(np.sin(a) < 0, .6, 1)], -1), [tuple(range(60))], K.pbr("a_whp", (.10, .20, .17), .85), WP, smooth=False)
    K.mesh("whp", np.array([(.42, .002, .02), (.70, .002, .30), (.80, .002, .20), (.92, .002, .32), (.86, .002, .05), (.62, .002, -.04)]), [(0, 1, 2, 3, 4, 5)], K.pbr("a_whp", (.10, .20, .17), .85), WP, smooth=False)
    cyl(IVOR(), WP, (-.32, -.006, .05), .035, .006, (PI / 2, 0, 0))
    cyl(INK(), WP, (-.33, -.012, .05), .016, .006, (PI / 2, 0, 0))
    K.tube("whp", [(-.10, 0, .24), (-.12, 0, .40), (-.22, 0, .46)], .012, IVOR(), WP)
    K.tube("whp", [(-.10, 0, .24), (-.08, 0, .40), (.02, 0, .46)], .012, IVOR(), WP)
    TN = K.empty("tnt", (.02, -.004, .235), WP)
    K.mesh("tnt", np.array([(-.07, 0, 0), (.07, 0, 0), (0, 0, .13)]), [(0, 1, 2)], S0.TOM(), TN, smooth=False)
    CR = K.empty("crk", (1.62, 5.35, .86))
    hb(BRAS(), CR, (0, 0, .11), (.018, .02, .12), bevel=.005)
    ball(S0.TOM(), CR, (0, -.07, .22), .045)
    z = ziad((0, 0, 0))
    b = owner()
    DU = [(ball(glow("a_mot", (1, .78, .42), 1.3), None, (0, 0, -9), .008), random.Random(i).uniform(-1.2, 1.9), random.Random(i + 70).random()) for i in range(40)]
    L_ = K.light("SPOT", (.35, 4.6, 4.2), 330, (1, .82, .50), .2)
    L_.rotation_euler = (.24, 0, 0)
    keylight(1.0, (0, 2.6, 1.6))
    assert L_

    def anim(t, lt, u):
        op = ease(seg(u, .02, .22))
        for G_, q in BK:
            G_.rotation_euler = (0, -q * (1 - op) * PI / 2 * .96, 0)
        up = ease(seg(u, .16, .36))
        PG.scale = (min(1, .2 + op), 1, max(.001, up))
        s = 4 * t
        for E, j in WV:
            E.location.x = .06 * math.sin(s * .7 + 1.6 * j)
            E.location.z = .02 * math.sin(s * .7 + j)
        WP.location = (.05 * math.sin(.5 * s), .19, .26 + .06 * math.sin(.7 * s))
        WP.rotation_euler = (0, .14 * math.sin(.7 * s + 1), 0)
        CR.rotation_euler = (0, s, 0)
        z.location = (2.15, 5.55, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.53 + .22 * math.sin(s) * .9, -.30, .86 + .22 * math.cos(s), .1, .2), 1, yaw=-.60, pitch=.14, lean=.10, brows=.7, blink=lt - 1.2)
        bu(T, t, lt, b, -1.35, 5.2, .55, z=.0, look=(.7, -.1), wide=1.35, brow=1.1, tilt=.08 * math.sin(2 * t), arms=(1.5, 1.3), blink=lt - 1.9)
        for o, x, p in DU:
            e = (.25 * t + p) % 1
            o.location = (x + .2 * math.sin(3 * e + 9 * p), 5.0 - .5 * p, .9 + 1.4 * e) if op > .2 else (0, 0, -9)
        dolly(u, (-.75, .95, 1.75), (.65, 1.15, 1.45), (.30, 5.5, 1.10), (.40, 5.5, 1.12), lerp(25, 29, u), (.05, -.04))
        return {}
    return anim


def s_picnic(S, T):
    """The sailors sit in a circle round a pot on the hill, yawn, one puts up his feet; the soup in the pot tilts; the horizon tilts; the hill breathes in, rises, opens an eye as large as a cart wheel; all of them hang on to the pot; fountain!"""
    P.air("eve50", 1.4)
    SK = mapsky(24., 149, warm=True)
    Se = Sea(.8, (1.4, 22), (-14, 14))
    W_ = Whale()
    fs = []
    for i in range(4):
        f = folk(("mason", "clerk2", "clerk1", "lady")[i], (0, 0, 0), 0, .46)
        cyl((S0.TOM(), MUST(), IVOR(), OLIV())[i], f.H, (0, .02, .36), .25, .10, n=40)
        fs.append((f, i))
    PT = K.empty("pot", (0, 0, 0))
    V.lathe("pot", [(0, 0), (.12, .01), (.16, .09), (.14, .19), (.155, .20), (.13, .19), (0, .17)], INK(), PT, n=40)
    cyl(K.pbr("a_sou", (.72, .32, .06), .2, coat=1.), PT, (0, 0, .175), .13, .01, n=40)
    FN = [(ball(K.pbr("a_drp", (.50, .72, .56), .08, coat=1.), None, (0, 0, -9), .03), i) for i in range(60)]
    b = owner()
    CH = Chair()
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        w = seg(u, .44, .56)
        ri = ease(seg(u, .46, .70))
        zt = .55 + .95 * ri + .03 * math.sin(1.4 * t)
        tl = -.16 * ri + .03 * math.sin(2 * t) * ri
        W_.put(t, (.55, 6.6, zt), .12, 1.85, .5 * w, 1 - w, (-.2 * w, .6 * w))
        W_.E.rotation_euler = (0, tl, .12)
        M4 = W_.E.matrix_basis
        for f, i in fs:
            p = M4 @ Vector(((-.62, -.30, .05, .36)[i], -.05 - .14 * (i % 2), -.05 - .05 * (i in (0, 3))))
            hp = .22 * abs(math.sin(9 * t + 2 * i)) * w
            f.R.location = p + Vector((0, 0, hp))
            f.R.rotation_euler = (0, tl, (.5, .2, -.2, -.5)[i])
            f.pose(t, ((.5, .2, -.2, -.5)[i], -.2 + .6 * w), .5 + 1.0 * w, .1 + 1.1 * w, 0, -.10 * (1 - w), .15 * math.sin(8 * t + i) * w, 0, .5 * max(0, math.sin(1.3 * t + 1.4 * i)) * (1 - w), blink=9 if w > .5 else (lt if i % 2 else .05), a=hnd(1, lerp(.5, 2.7, w)), b=hnd(-1, lerp(.5, 2.7, w)))
        p = M4 @ Vector((-.12, -.24, -.03))
        PT.location = p + Vector((0, 0, .10 * abs(math.sin(8 * t)) * w))
        PT.rotation_euler = (0, tl * 2 + .15 * math.sin(8 * t) * w, 0)
        PT.scale = (.8,) * 3
        fo = seg(u, .66, .72)
        q0 = M4 @ Vector((-.75, 0, -.02))
        for o, i in FN:
            r = random.Random(i)
            e = (1.1 * t + r.random()) % 1
            a = 2 * PI * r.random()
            o.location = q0 + Vector((.75 * e * math.cos(a) * r.random(), .4 * e * math.sin(a), 2.6 * e - 2.0 * e * e)) if fo > .5 else (0, 0, -9)
            o.scale = (.02 + .03 * r.random(),) * 3
        h = float(Se.h(-2.4, 4.7, t))
        bu(T, t, lt, b, -2.15, 4.75, .65, z=h + .15 + .10 * abs(math.sin(7 * t)) * w, look=(.8, .2 + .4 * w), wide=1.0 + .5 * w, brow=.6 + .7 * w, tilt=.10 * math.sin(3 * t), arms=(1.4 + 1.2 * w, 1.3 + 1.2 * w), blink=lt - 1.8)
        CH.put((-2.15, 4.95, h + .02), .3, 1.1, .02)
        dolly(u, (-.75, .35, 1.15), (.45, .15, 1.85), (-.05, 6.2, .95), (-.05, 6.2, 1.45), lerp(26, 21, u), (.0, -.10))
        return {}
    return anim


def s_atlas(S, T):
    """Hundred-year pages turn like the vanes of a mill: on each one another map, another sea, and on every one the same small whale-island in another place, with another flag; a snail crawls over the top of the frame in the meantime."""
    P.air("room50", 1.3)
    room(3, 8.0, 151)
    AX = K.empty("axl", (.15, 6.0, 1.65))
    cyl(BRAS(), AX, (0, 0, 0), .09, 3.3, (0, PI / 2, 0))
    for q in (-1, 1):
        ball(S0.TOM(), AX, (q * 1.70, 0, 0), .13)
        K.tube("axs", [(.15 + q * 1.62, 6.0, 1.65), (.15 + q * 1.62, 6.1, 0)], .05, O.WOOD(1), None)
    VN = []
    r = random.Random(14)
    for k in range(9):
        E = K.empty("vne", (0, 0, 0), AX)
        for sd in (0, 1):
            F = K.empty("vnf", (0, (-.012, .012)[sd], .78), E)
            F.rotation_euler = (PI / 2, 0, PI * sd)
            hb(PAP(), F, (0, 0, 0), (1.48, .66, .004), bevel=0)
            hb((CHRT(), K.pbr("a_ch2", (.30, .24, .10), .85), K.pbr("a_ch3", (.12, .21, .11), .85))[(k + sd) % 3], F, (0, 0, .004), (1.40, .58, .004), bevel=0)
            a_, rr = M0.coast(k + 20, 40)
            for q in (-1, 1):
                x = np.clip(q * 1.40 - q * np.abs(1.5 * rr * np.cos(a_)), -1.4, 1.4)
                K.mesh("vnl", np.stack([x, np.clip(1.15 * rr * np.sin(a_), -.55, .55), 0 * a_ + .009], -1), [tuple(range(40))], (OLIV(), SND(), IVOR())[(k + sd) % 3], F, smooth=False)
            c = (r.uniform(-.6, .6), r.uniform(-.3, .3))
            W2 = K.empty("vnw", (c[0], c[1], .012), F)
            w = np.linspace(0, 2 * PI, 30, endpoint=False)
            K.mesh("vnw", np.stack([.24 * np.cos(w), .11 * np.sin(w), 0 * w], -1), [tuple(range(30))], INK(), W2, smooth=False)
            K.mesh("vnw", np.array([(.20, 0, 0), (.36, .12, 0), (.36, -.06, 0)]), [(0, 1, 2)], INK(), W2, smooth=False)
            hb((S0.TOM(), MUST(), IVOR(), OLIV())[(k * 2 + sd) % 4], W2, (.02, .19, .004), (.055, .035, .002), bevel=0)
            hb(INK(), W2, (-.04, .15, .002), (.006, .07, .002), bevel=0)
        VN.append((E, k))
    SN = K.empty("snl", (0, 0, 0))
    V.lathe("snl", [(0, -.05), (.07, -.045), (.10, 0), (.07, .045), (0, .05)], COPP(1), SN, n=30).rotation_euler = (PI / 2, 0, 0)
    K.tube("snl", [(-.16, 0, -.09), (0, 0, -.10), (.13, 0, -.09), (.18, 0, .0)], .030, MUST(), SN, [.4, 1, 1, .9])
    for q in (-1, 1):
        K.tube("snl", [(.18, q * .015, .02), (.21, q * .03, .09)], .008, MUST(), SN)
        ball(INK(), SN, (.21, q * .03, .10), .012)
    hb(O.WOOD(1), None, (.15, 6.0, 2.62), (1.75, .06, .045), bevel=.01)
    for q in (-1, 1):
        hb(O.WOOD(1), None, (.15 + q * 1.72, 6.0, 1.3), (.045, .06, 1.35), bevel=.01)
    z = ziad((-2.05, 5.0, 0))
    keylight(1.25, (0, 2.6, 1.7))

    def anim(t, lt, u):
        w = 5.2 * ease(seg(u, .02, .92))
        for E, k in VN:
            q = w - k + 4.5
            a = 2 * PI * (q % 9) / 9
            E.rotation_euler = (a, 0, 0)
        SN.location = (lerp(-.95, 1.25, u), 5.98, 2.77 + .008 * math.sin(6 * t))
        SN.scale = (1 + .10 * math.sin(6 * t), 1, 1)
        k = .16 * math.sin(4 * t)
        zi(T, t, z, (.50, -.25 + .5 * k, 1.36 + k, .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.60, pitch=-.02, lean=.03, brows=.7, blink=lt - 1.3)
        dolly(u, (-.95, .55, 1.15), (.65, .85, 1.65), (-.20, 5.8, 1.45), (.05, 5.8, 1.50), lerp(23, 25, u), (-.05, .05))
        return {}
    return anim


def s_door(S, T):
    """Burghi has a door with frame under his arm and tries it on the whale: on the back, on the flank, over the eye: the eye looks through the letter slot; he knocks; it opens from inside: a small jet of water in his face."""
    P.air("sea50", 1.3)
    SK = mapsky(24., 157)
    Se = Sea(.6, (1.4, 22), (-14, 14))
    W_ = Whale()
    DR = K.empty("dor", (0, 0, 0))
    for q in (-1, 1):
        hb(IVOR(), DR, (q * .36, 0, .62), (.05, .06, .64), bevel=.01)
    hb(IVOR(), DR, (0, 0, 1.27), (.44, .07, .06), bevel=.01)
    LF = K.empty("lef", (-.31, 0, 0), DR)
    hb(S0.TOM(), LF, (.31, 0, .28), (.305, .025, .27), bevel=.008)
    hb(S0.TOM(), LF, (.31, 0, .98), (.305, .025, .24), bevel=.008)
    for q in (-1, 1):
        hb(S0.TOM(), LF, (.31 + q * .27, 0, .64), (.035, .025, .11), bevel=.004)
    ball(BRAS(), LF, (.54, -.05, .52), .032)
    ring(BRAS(), LF, (.31, -.045, .92), .06, .012, (PI / 2, 0, 0))
    b = owner()
    CH = Chair()
    B_ = Y0.Boat(False, False)
    JT = [(ball(K.pbr("a_drp", (.50, .72, .56), .08, coat=1.), None, (0, 0, -9), .02), i / 22) for i in range(22)]
    keylight(1.2, (0, 2.6, 1.6))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        zt = 1.62 + .04 * math.sin(1.2 * t)
        W_.put(t, (1.45, 6.6, zt), .0, 1.75, .25, 1. if (t % 2.9) < .14 else 0, (lerp(-.3, .2, u) + .2 * math.sin(2 * t), -.1), .2)
        ey = W_.E.matrix_basis @ Vector((-.92, -.50, -.52))
        k = 3 * seg(u, .04, .46)
        P_ = [Vector((-1.35, 5.2, .35)), Vector((2.0, 5.55, .20)), Vector((1.0, 5.55, .20)), Vector((ey.x, ey.y - .22, ey.z - .64))]
        j = min(2, int(k))
        d = P_[j].lerp(P_[j + 1], ease(k - j)) if k < 3 else P_[3]
        DR.location = d + Vector((0, 0, .15 * abs(math.sin(PI * k)) * (k < 3)))
        DR.rotation_euler = (0, .10 * math.sin(6 * t) * (k < 3), 0)
        op = ease(seg(u, .70, .76))
        LF.rotation_euler = (0, 0, -1.7 * op)
        h = float(Se.h(-1.3, 4.8, t))
        bx = lerp(-1.25, -.45, ease(seg(u, .1, .5)))
        B_.put(t, (bx - .3, 4.85, h + .02), .06, 1, 0, .05)
        kn = seg(u, .54, .58) * (u < .70)
        hit = seg(u, .78, .82)
        bu(T, t, lt, b, bx, 4.75, .55 - .4 * hit, z=h + .15, look=(.6, .2), wide=1.1 + .4 * hit, brow=.8 + .4 * hit, tilt=.06 * math.sin(3 * t) - .20 * hit, arms=(1.3 + 1.2 * hit, 1.9 + .25 * math.sin(16 * t) * kn), blink=lt - 1.5 if hit < .5 else .05)
        CH.put((bx - .55, 5.05, h + .70), PI / 2, .95, .85, (0, -PI / 2 - .15))
        for o, p in JT:
            e = (1.7 * t + p) % 1
            q = Vector((ey.x - .05, ey.y - .35, ey.z)).lerp(Vector((bx + .12, 4.5, h + 1.35)), e)
            o.location = q + Vector((.04 * math.sin(30 * p), 0, .25 * math.sin(PI * e))) if op > .8 else (0, 0, -9)
            o.scale = (.026,) * 3
        dolly(u, (.55, .25, 1.25), (-.55, .45, 1.45), (.45, 6.0, 1.05), (-.05, 6.0, 1.12), lerp(21, 25, u), (.05, -.04))
        return {}
    return anim


def s_ruler(S, T):
    """The proof on a table: Ziad lays a paper city, street after street, next to a whale from the toy box: the whale ends at the first corner; the city goes on past the lamp, over the edge of the table, out of the door."""
    P.air("room50", 1.35)
    room(1, 8.6, 163)
    hb(O.WOOD(1), None, (1.0, 5.7, .72), (4.6, .62, .05), bevel=.02)
    for x in (-3.2, -.2, 2.8):
        hb(O.WOOD(1), None, (x, 5.7, .34), (.06, .5, .34), bevel=.01)
    W_ = Whale()
    CT = []
    r = random.Random(8)
    for i in range(26):
        x = -2.05 + .255 * i
        E = K.empty("cty", (x, 5.92, .775))
        hb(PAP(), E, (0, -.05, .0), (.127, .28, .006), bevel=0)
        for j in range(2):
            h, _ = T0.house((0, .06 - .20 * j, .005), r.uniform(.17, .30) * (1.3 if j == 0 else .85), (i + j) % 3, r.uniform(-.1, .1), 1., E)
        CT.append((E, i))
    RL_ = K.empty("rul", (0, 5.30, .78))
    hb(MUST(), RL_, (1.1, 0, 0), (3.3, .055, .010), bevel=.002)
    for i in range(53):
        hb(INK(), RL_, (-2.15 + .125 * i, -.03 + .008 * (i % 4 == 0), .011), (.004, .018 + .012 * (i % 4 == 0), .001), bevel=0)
    z = ziad((0, 0, 0))
    b = owner()
    keylight(1.25, (0, 2.6, 1.7))

    def anim(t, lt, u):
        W_.put(t, (-1.78, 5.48, 1.02), 0, .19, .3, float((t % 2.3) < .14), (0, .2))
        n = 27 * seg(u, .10, .80)
        for E, i in CT:
            q = seg(n, i, i + 1.6)
            E.scale = (max(.001, ease(q)),) * 2 + (max(.001, ease(q) * (1 + .5 * math.sin(PI * q))),)
        x = -2.05 + .255 * min(25, n)
        z.location = (lerp(-2.4, 1.9, ease(seg(u, .10, .84))), 6.55, 0)
        zi(T, t, z, (max(.1, min(.62, x - z.location.x + .1)), -.44, 1.05 + .06 * abs(math.sin(9 * t)), .1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45, pitch=.20, lean=.08, brows=.7, blink=lt - 1.3)
        bu(T, t, lt, b, lerp(-.3, 2.6, ease(seg(u, .2, .9))), 4.55, .2, z=.02, look=(.7, -.3), wide=1.25, brow=1.0, tilt=-.10 + .05 * math.sin(4 * t), arms=(1.4, 1.5), blink=lt - 2.)
        c = ease(seg(u, .08, .92))
        cam((lerp(-2.0, 1.55, c), 1.35, lerp(1.65, 1.95, u)), (lerp(-1.75, 2.0, c), 5.7, lerp(.98, 1.0, u)), lerp(28, 24, u), roll=lerp(-.04, .05, u))
        return {}
    return anim


def s_cry(S, T):
    """Close at the whale's eye: a tear as large as a balloon swells and rolls; Burghi strokes the cheek, dabs with the deed as a handkerchief, throws Ziad an angry look, finger on his mouth; the tear falls into the boat: plump: it is full."""
    P.air("eve50", 1.4)
    SK = mapsky(24., 167, warm=True)
    Se = Sea(.5, (1.4, 22), (-14, 14))
    W_ = Whale()
    TR = ball(K.pbr("a_ter", (.62, .86, .66), .04, coat=1., alpha=.55), None, (0, 0, -9), .2)
    SP_ = [(ball(K.pbr("a_drp", (.50, .72, .56), .08, coat=1.), None, (0, 0, -9), .03), i) for i in range(34)]
    b = owner()
    z = ziad((0, 0, 0))
    B1, B2 = Y0.Boat(False, False), Y0.Boat(False, False)
    WF = cyl(K.pbr("a_ter2", (.10, .36, .27), .1, coat=1.), B1.E, (.1, 0, .30), .42, .02, n=50)
    WF.scale = (2.2, .95, 1)
    D = deed(None, (0, 0, 0), .7)
    keylight(1.2, (0, 2.6, 1.6))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        zt = 2.35 + .04 * math.sin(1.2 * t)
        W_.put(t, (2.55, 7.0, zt), .10, 2.35, .1, .35 + .15 * math.sin(2 * t), (-.4, -.5), .9)
        ey = W_.E.matrix_basis @ Vector((-.92, -.52, -.60))
        g = ease(seg(u, .06, .44))
        ro = seg(u, .44, .62)
        fa = seg(u, .62, .70)
        p = ey + Vector((-.04, -.10, -.10 - .42 * ro))
        if fa > 0:
            p = p.lerp(Vector((-.15, 5.2, .45)), fa) + Vector((0, 0, -.3 * math.sin(PI * fa) * 0))
        TR.location = p if fa < 1 else (0, 0, -9)
        s = .05 + .17 * g
        TR.scale = (s * (1 - .12 * fa), s * (1 - .12 * fa), s * (1.15 + .35 * fa))
        e = seg(u, .70, .84)
        for o, i in SP_:
            r = random.Random(i)
            a, q = r.uniform(0, 2 * PI), r.uniform(.4, 1)
            o.location = (-.15 + 1.1 * q * e * math.cos(a), 5.2 + .6 * q * e * math.sin(a), .45 + 2.3 * q * e - 2.6 * e * e) if 0 < e < 1 else (0, 0, -9)
            o.scale = (.02 + .03 * r.random(),) * 3
        fu = ease(seg(u, .70, .76))
        h = float(Se.h(0, 5.2, t))
        B1.put(t, (-.15, 5.2, h + .02 - .10 * fu), .05, 1, 0, .05)
        WF.location.z = .12 + .24 * fu
        an = seg(u, .40, .46) * (1 - seg(u, .60, .66))
        st = math.sin(4 * t)
        bu(T, t, lt, b, .55, 5.15, lerp(.55, -.75, an), z=h + .14 + .08 * fu, look=(lerp(.5, -.8, an), lerp(.6, .1, an)), wide=lerp(1.0, 1.2, an) + .3 * fu, brow=lerp(.7, -1.1, an) + 1.5 * fu * (1 - an), tilt=.08 * st * (1 - an), arms=(lerp(2.35 + .12 * st, 1.6, an), lerp(1.4, 2.15, an)), blink=lt - 1.5)
        D.location = (1.02, 5.35, h + 1.40 + .06 * st) if an < .5 else (1.05, 5.05, h + .95)
        D.rotation_euler = (.1, .5 + .2 * st, -.2)
        h2 = float(Se.h(-2.2, 5.0, t))
        B2.put(t, (-2.55, 5.3, h2 + .02), .10, 1, 0, .05)
        z.location = (-1.95, 5.2, h2 + .13)
        zi(T, t, z, (.20, -.36, 1.34, .1, .2), (-.20, -.36, 1.34, -.1, .2), 1, yaw=.60, pitch=.05, tilt=-.06, lean=-.05, brows=1.0, blink=lt - 1.)
        dolly(u, (-.55, .65, 1.25), (.45, .35, 1.55), (.25, 5.8, 1.30), (-.15, 5.8, 1.25), lerp(26, 22, u), (.04, -.05))
        return {}
    return anim
