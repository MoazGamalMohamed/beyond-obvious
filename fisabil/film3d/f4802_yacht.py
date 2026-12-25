"""FILM 48, scene 2: seven people on a yacht.

Lines: 0 Z this really happened! a small yacht... and on it seven travellers! | 1 B and what did they see? | 2 Z suddenly... the whole sea was shining! | 3 B and did they scream? I would have screamed! | 4 Z they wrote in the ship's log... the wave at the bow is dark! | 5 B a dark wave over a shining sea? everything is upside down! | 6 Z and they sailed in it for eight hours... until dawn! | 7 B eight hours?! what a bill! | 8 Z but there is no wire there... and no generator!"""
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
SOURCES = [(0, 0, "PNAS"), (2, 2, "PNAS"), (4, 4, "PNAS"), (6, 6, "PNAS")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_yacht)), dict(t0=w(1) - .3, f=live(s_what)), dict(t0=w(2) - .3, f=live(s_sudden)), dict(t0=w(3) - .3, f=live(s_scream)),
            dict(t0=w(4) - .3, f=live(s_log)), dict(t0=w(5) - .3, f=live(s_upside)), dict(t0=w(6) - .3, f=live(s_eight)), dict(t0=w(7) - .3, f=live(s_bill)),
            dict(t0=w(8) - .3, f=live(s_wire))]


def s_yacht(S, T):
    """An atlas of the seas lies open, as large as a room; out of its page a paper wave rises and on it sails the small yacht; Ziad blows gently into the sail; seven heads look over the rim and wave."""
    P.air("room48", 1.25)
    room(0)
    hb(O.WOOD(0), None, (.2, 4.7, .16), (2.7, 1.35, .16), bevel=.03)
    pg = [K.mesh("pag", np.zeros((30 * 16, 3)), OK.grid(30, 16), IVOR(), None) for _ in (0, 1)]
    a, f = np.meshgrid(np.linspace(0, 1, 30), np.linspace(0, 1, 16))
    LN = [K.tube("isl", [(.2 + x0 + s * math.cos(q) * (1 + .25 * math.sin(3 * q)), 4.6 + y0 + .7 * s * math.sin(q), .505) for q in np.linspace(0, 2 * PI, 22)], .012, S0.TOM(), None) for x0, y0, s in ((1.5, .45, .35), (1.95, -.35, .22), (-1.9, .5, .3))]
    WV = K.mesh("wav", np.zeros((60 * 12, 3)), OK.grid(60, 12), PETR(), None)
    aa, ff = np.meshgrid(np.linspace(0, 1, 60), np.linspace(0, 1, 12))
    Y_ = Yacht()
    z = Y0.ziad((-1.75, 3.55, 0))
    keylight(1.2, (0, 2.8, 1.3))
    assert LN

    def anim(t, lt, u):
        for q, o in zip((-1, 1), pg):
            A.put(o, np.stack([.2 + q * 2.45 * a, 3.55 + 2.2 * f, .36 + .12 * np.sin(PI * np.minimum(1, a * 1.15)) * (1 + .0 * f)], -1).reshape(-1, 3))
        k = ease(seg(u, .06, .30))
        x = lerp(-.55, .85, ease(u))
        A.put(WV, np.stack([-1.2 + 2.9 * aa, 4.0 + 1.0 * ff, .47 + k * (.13 + .06 * np.sin(5 * aa * 2.9 - 3 * t) + .02 * np.sin(11 * aa + 2 * t)) * np.sin(PI * aa) ** .5], -1).reshape(-1, 3))
        Y_.put(t, (x, 4.45, .50 + .15 * k + .03 * math.sin(2 * t)), .0, .62 * max(.01, k), look=1.)
        bl = seg(u, .22, .34) * (1 - seg(u, .52, .62))
        zi(T, t, z, (lerp(.34, .22, bl), lerp(-.28, -.40, bl), lerp(1.05, 1.42, bl), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.72, pitch=.10, lean=.14 * bl, brows=lerp(.6, 1.0, bl), blink=lt - 2.1)
        dolly(u, (-.25, -.45, 1.55), (.35, -.35, 1.35), (.0, 4.4, .85), (.15, 4.4, .95), 26, (-.05, .05))
        return {}
    return anim


def s_what(S, T):
    """Burghi as the eighth passenger: a folding chair on the deck, sun cream on the nose at night, binoculars held the wrong way round: Ziad's eye huge in them, then he turns them: the sea."""
    P.air("nite48", 1.1)
    stars(360, 21)
    Se = Milk()
    hb(O.WOOD(1), None, (0, 3.7, .10), (3.2, .85, .06), bevel=.01)
    for i in range(9):
        hb(O.WOOD(0), None, (0, 2.95 + .19 * i, .162), (3.2, .006, .002), bevel=0)
    for i in range(9):
        cyl(CREAM(), None, (-3 + .75 * i, 4.5, .50), .022, .75)
    for h in (.50, .87):
        K.tube("rai", [(-3.3, 4.5, h), (0, 4.5, h), (3.3, 4.5, h)], .016, BRAS(), None)
    b = insp()
    CH = K.empty("chr", (.45, 3.95, .16))
    for q in (-1, 1):
        K.tube("chr", [(q * .30, -.25, 0), (q * .30, .25, .55)], .018, O.WOOD(0), CH)
        K.tube("chr", [(q * .30, .25, 0), (q * .30, -.25, .55)], .018, O.WOOD(0), CH)
    hb(S0.TOM(), CH, (0, .24, .75), (.31, .02, .20), (.2, 0, 0), bevel=.01)
    BN = K.empty("bin", (0, 0, 0))
    for q in (-1, 1):
        K.prim("cone", "bin", PETR(), BN, loc=(q * .075, 0, 0), rot=(PI / 2, 0, 0), radius1=.085, radius2=.05, depth=.22, vertices=40)
        ring(BRAS(), BN, (q * .075, -.11, 0), .084, .010, (PI / 2, 0, 0))
        ball(LUM(.6), BN, (q * .075, -.105, 0), (.075, .012, .075))
    hb(PETR(), BN, (0, .02, 0), (.05, .04, .02), bevel=.01)
    keylight(1.05, (0, 2.8, 1.3))

    def anim(t, lt, u):
        Se.put(t, [], k=.05)
        fl = ease(seg(u, .46, .60))
        up = ease(seg(u, .08, .22))
        bu(T, t, lt, b, .05, 3.62, .30, z=.16, look=(.4 * (1 - up), .1), wide=1.3 - .3 * up, brow=.6 + .7 * fl, tilt=.08 * math.sin(2 * t), arms=(lerp(1.8, 2.45, up), lerp(1.8, 2.45, up)), blink=lt - .5)
        BN.location = (.05 + .12, 3.62 - .43 - .02 * up, lerp(1.02, 1.50, up))
        BN.rotation_euler = (.0, .05 * math.sin(3 * t), .30 + PI * (1 - fl))
        BN.scale = (1.15,) * 3
        CH.rotation_euler = (0, 0, -.3)
        dolly(u, (.45, -.25, 1.25), (-.25, .35, 1.45), (.05, 4.0, 1.05), (.10, 4.0, 1.18), 27, (.05, -.05))
        return {}
    return anim


def s_sudden(S, T):
    """The yacht sails out of the dark over a line in the water, sharp as the rim of a carpet: behind it night, before it light; the bow goes over; the sails turn from brown to green gold; seven heads turn."""
    P.air("nite48", .75)
    stars(460, 22)
    Se = Milk(amp=.6)
    DK = Milk(.004, amp=.6, z=-.085, x=(14, 34))
    Y_ = Yacht()
    ll = K.light("AREA", (.8, 4.0, -.1), 0, (.75, 1., .50), 3.0, tgt=(.5, 6, 1.6))
    SP = specks(40, .020, 1.8, 6)
    z = Y0.ziad()
    ro = hb(O.WOOD(1), None, (-1.6, 3.1, .02), (.9, .45, .06), bevel=.02)
    keylight(1.0, (0, 2.8, 1.3))
    assert ro

    def anim(t, lt, u):
        Se.put(t)
        DK.t, DK.R = t, []
        xl = lerp(1.9, -7.5, ease(seg(u, .10, .85)))
        X = np.minimum(DK.X, xl + .25 * np.sin(1.1 * DK.Y + .8 * t) + .10 * np.sin(3.1 * DK.Y))
        A.put(DK.o, np.stack([X, DK.Y, DK.f(X, DK.Y)], -1).reshape(-1, 3))
        x = lerp(-.3, .75, ease(u))
        on = ease(seg(u, .22, .52))
        Y_.put(t, (x, 6.1, Se.at(x, 6.1) + .06), .10, .95, look=on)
        ll.data.energy = 90 * on
        for o, p, q, r in SP:
            f = (.6 * t + p) % 1
            o.location = (x + 1.5 - 2.6 * f, 5.55 - .5 * q * f, .02 + .10 * r * math.sin(PI * f))
            o.scale = (.018 * on * math.sin(PI * f) + .0001,) * 3
        z.location = (-1.45, 3.12, .08)
        zi(T, t, z, (lerp(.32, .52, on), lerp(-.28, -.02, on), lerp(1.0, 1.42, on), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.75, brows=lerp(.5, 1.3, on), blink=lt - 2.)
        dolly(u, (-.35, -.95, 1.45), (.25, -.65, 1.65), (.0, 5.2, 1.15), (.20, 5.2, 1.20), 26, (-.05, .05))
        return {}
    return anim


def s_scream(S, T):
    """Burghi shows how he would have done it: takes a breath till his body swells, opens his mouth: out comes a very small squeak; a crab claps; he hides in his bag, only the cap looks out."""
    P.air("nite48", .80)
    stars(360, 23)
    Se = Milk()
    bt = Boat(meter=False, lamp=False)
    b = insp()
    G = K.empty("big", (0, 0, 0))
    V.lathe("big", [(0, 0), (.30, 0), (.36, .16), (.33, .46), (.25, .52), (.24, .50), (.31, .44), (.33, .16), (.28, .03), (0, .03)], LEATHER(), G, n=60)
    RG = [ring(MUST(), None, (0, 0, -9), 1., .02, (PI / 2, 0, 0)) for _ in range(3)]
    ll = K.light("AREA", (.0, 2.4, -.2), 45, (.75, 1., .50), 3.5, tgt=(0, 4, 1.4))
    keylight(.95, (0, 2.8, 1.3))
    assert ll

    def anim(t, lt, u):
        Se.put(t)
        z0 = Se.at(0, 3.8) + .06
        bt.put(t, (.1, 3.85, z0), .0)
        br = ease(seg(u, .08, .40)) * (1 - seg(u, .44, .47))
        sq = seg(u, .44, .47) * (1 - seg(u, .62, .66))
        hd = ease(seg(u, .66, .80))
        w = math.sin(43 * t) * .012 * br
        bu(T, t, lt, b, .0 + w, 3.76, .10, z=z0 + .10 - .62 * hd + .22 * br, look=(0, .3 * br - .2 * hd), wide=1.0 + .5 * br + .3 * hd, brow=lerp(.3, 1.3, max(br, hd)), tilt=.03 * math.sin(20 * t) * hd, nod=-.18 * br + .05 * sq, arms=(1.8 + .8 * br, 1.8 + .8 * br), blink=lt - 9)
        b.scale = (1 + .16 * br, 1 + .16 * br, 1 + .05 * br)
        G.location, G.scale = (.0, 3.66, z0 + .06), (1.0 * max(.001, hd) + .001,) * 3
        for i, o in enumerate(RG):
            f = (u - .45 - .035 * i) / .14
            o.location, o.scale = ((.0, 3.28 - .5 * f, z0 + 1.42), (.03 + .05 * f,) * 3) if 0 < f < 1 else ((0, 0, -9), (.01,) * 3)
        dolly(u, (.25, -.55, 1.15), (-.15, .05, 1.35), (.0, 3.9, 1.0), (.05, 3.9, .98), 27, (.05, -.05))
        return {}
    return anim


def s_log(S, T):
    """The cabin: a lamp that swings, the open log as large as a table; a feather pen writes by itself, and what it writes happens over the page: a little yacht of ink ploughs over a page of light, before its bow a dark wave curls."""
    P.air("room48", 1.1)
    hb(O.WOOD(1), None, (0, 6.2, 1.8), (7, .06, 2.4), bevel=0)
    for i in range(15):
        hb(O.WOOD(0), None, (-6.3 + .9 * i, 6.12, 1.8), (.02, .02, 2.4), bevel=0)
    hb(O.WOOD(0), None, (0, 3.4, -.06), (7, 3.0, .05), bevel=0)
    for i in range(9):
        hb(INK(), None, (0, 1.4 + .55 * i, -.0085), (7, .006, .002), bevel=0)
    for x in (-1.9, 1.9):
        ring(BRAS(), None, (x, 6.10, 2.05), .36, .05, (PI / 2, 0, 0))
        cyl(LUM(.6), None, (x, 6.13, 2.05), .35, .02, (PI / 2, 0, 0))
    hb(O.WOOD(0), None, (.35, 4.5, .62), (1.7, .85, .06), bevel=.03)
    for q in (-1, 1):
        cyl(O.WOOD(0), None, (.35 + q * 1.5, 4.5, .3), .06, .6)
    n, m = 60, 30
    a, f = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, m))
    PG_ = K.mesh("pgl", np.zeros((n * m, 3)), OK.grid(n, m), K.pbr("w_pgl", (.62, .60, .36), .6, emit=(.70, 1., .45), es=.22), None)
    WV = K.mesh("inw", np.zeros((40 * 10, 3)), OK.grid(40, 10), INK(), None)
    WV.modifiers.new("s", "SOLIDIFY").thickness = .012
    aa, ff = np.meshgrid(np.linspace(-1, 1, 40), np.linspace(0, 1, 10))
    Y_ = Yacht()
    QU = K.empty("qui", (0, 0, 0))
    K.tube("qui", [(0, 0, 0), (.03, 0, .25), (.12, 0, .52)], .009, CREAM(), QU)
    ball(MUST(), QU, (.075, 0, .40), (.045, .010, .16), (0, .35, 0))
    LP = K.empty("lpn", (.35, 4.6, 3.1))
    K.tube("lpn", [(0, 0, 0), (0, 0, -.7)], .010, BRAS(), LP)
    ball(glow("w_bl", (1, .70, .28), 1.6), LP, (0, 0, -.78), .085)
    ll = K.light("POINT", (0, 0, -.95), 40, (1, .74, .40), .1)
    ll.parent = LP
    z = Y0.ziad((-1.35, 3.75, 0))
    keylight(.95, (0, 2.8, 1.3))

    def anim(t, lt, u):
        A.put(PG_, np.stack([.45 + 1.05 * a, 4.05 + .85 * f, .70 + .10 * np.sin(PI * np.abs(a) ** .8) + .010 * np.sin(6 * a + 3 * t)], -1).reshape(-1, 3))
        LP.rotation_euler = (0, .16 * math.sin(1.4 * t), 0)
        x = lerp(-.15, .55, u)
        Y_.put(t, (x, 4.45, .84 + .015 * math.sin(3 * t)), .0, .34, look=.6)
        k = ease(seg(u, .30, .52))
        r = .05 + .10 * k
        th = 3.6 * ff * k
        A.put(WV, np.stack([x + .56 + .05 * (1 - np.abs(aa)) + r * np.sin(th) * .9, 4.42 + .20 * aa, .80 + r * (1 - np.cos(th)) * (1 - .5 * aa ** 2)], -1).reshape(-1, 3))
        w = seg(u, .02, .30)
        QU.location, QU.rotation_euler = (-.35 + 1.6 * w, 4.12 + .02 * math.sin(26 * t) * (w < 1), .82 + .25 * seg(u, .30, .36)), (-.2, .15 + .10 * math.sin(13 * t) * (w < 1), 0)
        zi(T, t, z, (lerp(.34, .55, k), lerp(-.28, -.10, k), lerp(1.05, 1.22, k), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.70, pitch=.14, brows=lerp(.5, 1.1, k), blink=lt - 2.2)
        dolly(u, (-.25, .05, 1.65), (.35, .35, 1.55), (.05, 4.5, .98), (.22, 4.5, .98), 27, (.05, -.05))
        return {}
    return anim


def s_upside(S, T):
    """So then: upside down! the camera turns right over: the sea of light hangs above as a sky, the stars lie below as a sea; Burghi hangs from the boat by his wheel, his cap falls up; he holds the bill to see which way is right."""
    P.air("nite48", .75)
    stars(620, 25)
    Se = Milk()
    bt = Boat(meter=False, lamp=False)
    b = insp()
    ll = K.light("AREA", (.0, 2.4, -.2), 45, (.75, 1., .50), 3.5, tgt=(0, 4, 1.4))
    BI = hb(IVOR(), None, (0, 0, 0), (.16, .005, .20), bevel=0)
    C = bpy.data.objects.get("cap")
    keylight(.95, (0, 2.8, 1.3))
    assert ll

    def anim(t, lt, u):
        Se.put(t, [(1.3, 3.6, .1 + 1.2 * ((.6 * t + j / 2) % 1), .016, .06) for j in range(2)])
        z0 = Se.at(0, 3.8) + .06
        bt.put(t, (.1, 3.85, z0), .0, roll=.05)
        k = ease(seg(u, .12, .46))
        bu(T, t, lt, b, -.05, 3.74, .15, z=z0 + .10, look=(.5 * math.sin(2 * t), .4 * k), wide=1.5, brow=1.1, tilt=.35 * math.sin(1.5 * t) * k, arms=(lerp(1.8, 2.9, k), lerp(1.8, 2.3, k)), blink=lt - 1.6)
        if C:
            C.location.z = .40 + .30 * k * (.8 + .2 * math.sin(4 * t))
            C.rotation_euler.y = .06 + .5 * k
        BI.location, BI.rotation_euler = (.62, 3.34, z0 + lerp(1.0, 1.18, k)), (0, 2 * PI * ease(seg(u, .5, .85)), .2)
        a = PI * k
        cam((lerp(-.35, .15, u), lerp(-.35, -.75, u), lerp(1.25, 1.55, u)), (.05, 4.0, lerp(.98, 1.25, k)), 27, roll=a + .04 * math.sin(1.2 * t))
        return {}
    return anim


def s_eight(S, T):
    """Eight hours: the yacht small on the light sails round the rim of a clock as large as the sea itself; stars wheel overhead; at every hour one of the seven falls asleep; at the eighth the edge of the sky turns to apricot."""
    P.air("nite48", .80)
    stars(420, 26)
    SK = K.empty("skw", (0, 24, 1))
    r = random.Random(7)
    for i in range(150):
        a, q = r.random() * 2 * PI, 3 + 13 * r.random()
        ball(glow("w_str", (1, .92, .66), 1.6), SK, (q * math.cos(a), 0, q * math.sin(a)), r.uniform(.02, .045))
    Se = Milk(amp=.35)
    CK = K.empty("clo", (.35, 6.2, -.02))
    for i in range(12):
        a = PI / 2 - 2 * PI * i / 12
        hb(PETR(), CK, (2.15 * math.cos(a), 1.75 * math.sin(a), .03), (.13 if i % 3 == 0 else .08, .035, .03), (0, 0, a), bevel=.01)
    HN = K.empty("hnd", (0, 0, .05), CK)
    hb(S0.TOM(), HN, (.75, 0, 0), (.75, .035, .025), bevel=.01)
    cyl(BRAS(), HN, (0, 0, 0), .10, .07)
    Y_ = Yacht()
    DW = K.empty("daw", (0, 0, 0))
    dm = K.pbr("w_dwn", (.6, .3, .1), .9, emit=(1, .52, .16), es=0.)
    ball(dm, DW, (6, 44, -3.6), (9, 1, 4.6))
    z = Y0.ziad((-1.55, 3.35, .0))
    ro = hb(O.WOOD(1), None, (-1.6, 3.3, -.04), (.8, .45, .05), bevel=.02)
    ll = K.light("AREA", (.0, 2.4, -.2), 30, (.75, 1., .50), 3.5, tgt=(0, 4, 1.4))
    keylight(1.0, (0, 2.8, 1.3))
    assert ll and ro

    def anim(t, lt, u):
        Se.put(t)
        n = 8 * ease(seg(u, .06, .84))
        a = PI / 2 - 2 * PI * n / 12
        HN.rotation_euler = (0, 0, a)
        Y_.put(t, (.35 + 1.75 * math.cos(a), 6.2 + 1.4 * math.sin(a), .04), a - PI / 2, .42, look=max(0, 1 - n / 7))
        for i, (G, p) in enumerate(Y_.c):
            G.rotation_euler = (0, .9 * ease(min(1, max(0, n - i))) * (1 if i % 2 else -1), 0)
        SK.rotation_euler = (0, -.9 * n / 8, 0)
        dm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .8 * seg(u, .72, .98)
        g = seg(u, .02, .12)
        zi(T, t, z, (lerp(.32, .54, g), lerp(-.28, -.04, g), 1.22 + .08 * math.sin(1.2 * t), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.70, pitch=.05, brows=.8, blink=lt - 1.5)
        dolly(u, (-.35, -.65, 2.35), (.25, -.35, 2.55), (.10, 5.6, .45), (.20, 5.6, .55), 26, (-.05, .05))
        return {}
    return anim


def s_bill(S, T):
    """The sum: Burghi at an adding machine as big as a piano works its lever with his whole weight; the strip comes out, comes out, wraps round him like a mummy, only the eyes free; he adds one more nought."""
    P.air("room48", 1.25)
    room(1)
    AM = K.empty("add", (.75, 4.1, 0))
    hb(PETR(), AM, (0, 0, .42), (.62, .36, .42), bevel=.06)
    hb(PETR(), AM, (0, .10, .94), (.55, .22, .16), bevel=.05)
    KY = []
    for i in range(5):
        for j in range(4):
            KY.append((cyl((CREAM(), MUST(), S0.TOM())[(i + j) % 3], AM, (-.42 + .21 * i, -.42 + .02 * j, .66 - .15 * j), .062, .06, (PI / 2 - .2, 0, 0)), i, j))
    LV = K.empty("lev", (.66, 0, .62), AM)
    cyl(BRAS(), LV, (0, 0, .30), .022, .62)
    ball(S0.TOM(), LV, (0, 0, .64), .065)
    BL = Bill(90, 40)
    b = insp()
    r = random.Random(6)
    KP = [r.random() for _ in KY]
    keylight(1.25, (0, 2.8, 1.3))

    def anim(t, lt, u):
        c = (2.1 * t) % 1
        LV.rotation_euler = (0, .9 * math.sin(PI * min(1, c * 1.4)) ** 2, 0)
        for (o, i, j), p in zip(KY, KP):
            o.location.y = -.42 + .02 * j + .03 * (math.sin(17 * t + 9 * p) > .7)
        wr = ease(seg(u, .12, .85))
        x = -.72
        tw = .10 * math.sin(4 * t)
        bu(T, t, lt, b, x, 3.75, .30 + tw, look=(.4, .1), wide=1.1 + .5 * wr, brow=lerp(.2, 1.4, wr), tilt=.05 * math.sin(5 * t), arms=(lerp(2.2, .5, wr), lerp(2.2, .5, wr)), blink=lt - 1.9)
        p = [(.75, 3.98, 1.10), (.60, 3.72, 1.24), (.25, 3.50, 1.18)]
        N = 5.2 * wr
        for q in np.linspace(0, 1, 60):
            a = -.6 - 2 * PI * N * q
            h = 1.14 - .72 * q * wr
            R_ = .30 + .06 * math.sin(3 * a)
            p.append((x + R_ * math.sin(-a) * -1, 3.75 - R_ * math.cos(a), h))
        BL.put(p, .055, (0, 0, 1), (0, -1, 0))
        dolly(u, (.35, -.45, 1.15), (-.15, -.10, 1.35), (.05, 4.0, .92), (.0, 4.0, .92), 27, (.05, -.05))
        return {}
    return anim


def s_wire(S, T):
    """The map room of the inspector: a wall of wires to all lamps of the world, every lamp on a wire to one big wheel; one lamp in the middle, large and green gold, hangs on nothing; Ziad passes his hand above, below it, all round: no thread."""
    P.air("room48", 1.05)
    room(3)
    hb(PETR(), None, (0, 6.0, 1.7), (6.8, .06, 2.4), bevel=0)
    WH = K.empty("whe", (-2.05, 5.3, .75))
    ring(S0.TOM(), WH, (0, 0, 0), .55, .06, (PI / 2, 0, 0))
    for i in range(6):
        cyl(MUST(), WH, (.27 * math.cos(PI * i / 3), 0, .27 * math.sin(PI * i / 3)), .022, .54, (0, PI / 2 - PI * i / 3, 0))
    r = random.Random(12)
    lm = glow("w_bl", (1, .70, .28), 1.6)
    LL = []
    for i in range(16):
        x, zz = -1.6 + 4.6 * r.random(), .5 + 2.6 * r.random()
        if math.hypot(x - .75, zz - 1.65) < .75:
            zz = 3.0 if zz > 1.65 else .40
        LL.append((ball(lm, None, (x, 5.7, zz), .06), r.random() * 6))
        cyl(BRAS(), None, (x, 5.7, zz + .07), .032, .05)
        K.tube("wir", [(-2.05, 5.4, .75), (lerp(-2.05, x, .4), 5.8, lerp(.75, zz, .2) - .15), (lerp(-2.05, x, .8), 5.82, zz + .25), (x, 5.72, zz + .10)], .010, INK(), None)
    BG = ball(LUM(.75), None, (.75, 4.9, 1.65), .34)
    ll = K.light("POINT", (.75, 4.2, 1.65), 30, (.75, 1., .5), .15)
    z = Y0.ziad((-.30, 3.95, 0))
    keylight(1.0, (0, 2.8, 1.3))
    assert LL

    def anim(t, lt, u):
        WH.rotation_euler = (0, 1.6 * t, 0)
        zz = 1.65 + .05 * math.sin(1.6 * t)
        BG.location.z = ll.location.z = zz
        a = lerp(2.6, -2.4, ease(seg(u, .10, .80)))
        zi(T, t, z, (.62 + .30 * math.cos(a), -.05, 1.52 + .36 * math.sin(a), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.60, pitch=-.06, brows=.9 + .3 * math.sin(2 * t), blink=lt - 2.2)
        dolly(u, (-.45, -.05, 1.25), (.35, -.30, 1.45), (.10, 4.8, 1.32), (.25, 4.8, 1.35), 27, (-.05, .05))
        return {}
    return anim
