"""FILM 49, scene 9: a nutcracker on four wheels.

Lines: 0 B even if they find the nuts... the shell is hard! | 1 Z in a city in Japan... the crows found a solution! | 2 B a hammer? | 3 Z no: cars! they put the nuts on the road... and wait! | 4 B and the car comes by... crack! | 5 Z then the cars stop at the lights... and they eat in peace! | 6 B I stop at the lights... and forget where I am going! | 7 Z but the scientists do not agree... is it a plan... or a coincidence? | 8 B I saw their look! it is a plan!"""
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
SOURCES = [(1, 1, "Nihei & Higuchi"), (3, 3, "Nihei & Higuchi"), (5, 5, "Nihei & Higuchi"), (7, 7, "The Auk")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_vice)), dict(t0=w(1) - .3, f=live(s_city)), dict(t0=w(2) - .3, f=live(s_smith)), dict(t0=w(3) - .3, f=live(s_kerb)),
            dict(t0=w(4) - .3, f=live(s_crack)), dict(t0=w(5) - .3, f=live(s_dinner)), dict(t0=w(6) - .3, f=live(s_lights)), dict(t0=w(7) - .3, f=live(s_ring)),
            dict(t0=w(8) - .3, f=live(s_wall))]


class Light:
    """A traffic light on a pole. put(k) with 0 = stop, 1 = wait, 2 = go."""

    def __init__(self, loc=(0, 0, 0), s=1., tag="a", rot=0.):
        self.E = E = K.empty("trl", loc)
        E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
        cyl(PETR(), E, (0, 0, .95), .04, 1.9)
        hb(INK(), E, (0, -.02, 2.15), (.15, .10, .40), bevel=.04)
        self.m = []
        for i, c in enumerate(((1, .16, .05), (1, .62, .10), (.42, .85, .16))):
            m = K.pbr(f"n_tl{tag}{i}", tuple(.25 * q for q in c), .4, emit=c, es=.05, coat=.5)
            ball(m, E, (0, -.12, 2.40 - .25 * i), (.090, .035, .090))
            hb(INK(), E, (0, -.17, 2.50 - .25 * i), (.10, .07, .012), (.25, 0, 0), bevel=.004)
            self.m.append(m)

    def put(self, k):
        for i, m in enumerate(self.m):
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 2.0 if i == k else .04


def road(y=4.6, w=1.0, x=9):
    """Asphalt with a kerb on both sides and a broken middle line."""
    hb(K.pbr("n_asp", (.085, .078, .060), .85, bump=.8, bscale=30), None, (0, y, -.04), (x, w, .04), bevel=0)
    for q in (-1, 1):
        hb(STONE9(), None, (0, y + q * (w + .10), .03), (x, .10, .06), bevel=.015)
    for i in range(int(x * 2 / .9)):
        hb(IVOR(), None, (-x + .9 * i, y, .002), (.24, .030, .002), bevel=0)


def zebra(x, y, w=1.0, n=7, b=.42):
    for i in range(n):
        hb(IVOR(), None, (x, y - w + 2 * w * (i + .5) / n, .004), (b, w / n * .55, .003), bevel=0)


def s_vice(S, T):
    """Burghi tests a nut: he puts it in a bench vice and turns: the handle bends like liquorice; he sits on it, it squeaks; he bites: a tooth of brass flies past us; the nut lies there without a scratch and a crow on the shelf yawns."""
    P.air("room49", 1.1)
    room(1, 7.8, 5)
    hb(O.WOOD(1), None, (0, 4.6, .60), (1.9, .55, .06), bevel=.02)
    for x in (-1.7, 1.7):
        hb(O.WOOD(0), None, (x, 4.6, .27), (.08, .48, .27), bevel=.01)
    hb(PETR(), None, (.35, 4.35, .74), (.16, .14, .08), bevel=.02)
    hb(PETR(), None, (.12, 4.35, .93), (.05, .15, .13), bevel=.015)
    JW = hb(PETR(), None, (.55, 4.35, .93), (.05, .15, .13), bevel=.015)
    SW = cyl(STEEL(), None, (.75, 4.35, .90), .028, .42, (0, PI / 2, 0))
    HD = K.tube("hdl", [(0, 0, 0)] * 9, .020, STEEL(), None)
    N_ = nut(None, (0, 0, -9), 1.9)
    TO = hb(BRAS(), None, (0, 0, -9), (.03, .02, .035), bevel=.01)
    b = fug()
    C_ = Crow(2)
    hb(O.WOOD(0), None, (1.55, 5.6, 1.18), (.55, .18, .025), bevel=.01)
    SP_ = [(ball(glow("n_spk", (1, .84, .36), 3.), None, (0, 0, -9), .014), i) for i in range(12)]
    keylight(1.1, (0, 2.8, 1.5))

    def anim(t, lt, u):
        a = u < .42
        g = seg(u, .02, .30)
        op = lerp(.62, .515, seg(u, .02, .14))
        JW.location.x = op if a else .60
        SW.location.x = JW.location.x + .20
        bnd = seg(u, .16, .36)
        an = 9 * min(g, .55)
        hx = SW.location.x + .20
        pts = []
        for i in range(9):
            r_ = (i - 4) / 4 * .20
            c = bnd * 1.6 * abs(r_ / .20) ** 2 * .16
            pts.append((hx + c, 4.35 + r_ * math.sin(an), .90 + r_ * math.cos(an)))
        A.pts(HD, pts)
        sit = seg(u, .42, .48) * (1 - seg(u, .62, .66))
        bite = seg(u, .66, .72)
        if a:
            N_.location = (.33 + .004 * math.sin(50 * t) * g, 4.33, .93)
        elif u < .66:
            N_.location = (-.75, 4.45, .72)
        else:
            N_.location = (-.30, 4.18, lerp(.72, 1.22, ease(bite))) if u < .86 else (-.30 + .25 * seg(u, .86, .92), 4.2, lerp(1.22, .72, seg(u, .86, .92) ** 2))
        x = lerp(.95, -.75, ease(seg(u, .40, .47))) if u < .64 else lerp(-.75, -.30, ease(seg(u, .62, .68)))
        bu(T, t, lt, b, x, 4.98 if not (.42 < u < .64) else 4.62, -.25 if a else .15, z=.10 + .64 * sit + .05 * sit * abs(math.sin(14 * t)), look=(-.6 if a else 0, -.6 + .4 * bite), wide=1.0 + .5 * bite, brow=lerp(-.8, 1.2, seg(u, .78, .82)), tilt=.05 * math.sin(26 * t) * (g < 1 or bite > 0), nod=.12, arms=(1.7, 1.9 + .3 * math.sin(12 * t) * a), blink=lt - 9)
        e = seg(u, .78, .90)
        TO.location = (lerp(-.30, .25, e), lerp(4.5, 2.1, e), 1.25 + .5 * math.sin(PI * e)) if 0 < e < 1 else (0, 0, -9)
        TO.rotation_euler = (20 * e, 13 * e, 0)
        for o, i in SP_:
            q = (2.6 * t + i / 12) % 1
            o.location = (.33 + .35 * q * math.cos(2.4 * i), 4.25, .98 + .35 * q * abs(math.sin(2.4 * i))) if .14 < u < .38 else (0, 0, -9)
        yn = math.sin(PI * seg(u, .52, .74))
        C_.put(t, (1.55, 5.6, 1.205), -.55, 1.05, (-.4, -.3), .6 * yn, 1.5 * yn, 0, -.25 * yn, 0, 0, .7 * (1 - .8 * yn))
        dolly(u, (-.35, .65, 1.45), (.35, .45, 1.55), (.15, 4.6, 1.05), (.10, 4.6, 1.10), lerp(26, 29, u), (-.04, .04))
        return {}
    return anim


def s_city(S, T):
    """An autumn morning in a city of the north: a wide avenue of golden trees, a small tram, a mountain with a little snow; the camera flies with a crow along the wires, past the roofs, down to a crossing where five others already sit on the traffic light."""
    P.air("gold49", 1.15)
    hb(K.pbr("n_asp", (.085, .078, .060), .85, bump=.8, bscale=30), None, (0, 9, -.05), (1.9, 12, .05), bevel=0)
    hb(STONE9(), None, (0, 9, -.07), (9, 12, .05), bevel=0)
    for q in (-1, 1):
        hb(STONE9(), None, (q * 1.98, 9, .02), (.09, 12, .06), bevel=.01)
        for j in range(7):
            tree((q * 2.55, 4.4 + 2.4 * j, 0), .95, 151 + j + 10 * (q > 0), 1.15, 2 * j)
        for j in range(8):
            x, h = q * (4.3 + .3 * (j % 2)), 2.2 + 1.0 * ((j * 5) % 4) / 2
            m = (K.pbr("n_bd1", (.50, .38, .20), .85, bump=.2), K.pbr("n_bd2", (.30, .32, .20), .85, bump=.2), K.pbr("n_bd3", (.48, .24, .11), .85, bump=.2))[j % 3]
            hb(m, None, (x, 4.6 + 2.2 * j, h / 2), (1.0, .95, h / 2), bevel=.02)
            for k in range(int(h / .5)):
                for w_ in range(4):
                    hb(glow("n_wnc", (1, .78, .40), .55) if (j + k + w_) % 3 else INK(), None, (x - q * 1.005, 3.95 + 2.2 * j + .43 * w_, .45 + .5 * k), (.008, .13, .15), bevel=0)
    for i in range(12):
        hb(IVOR(), None, (0, 2.5 + 1.3 * i, .002), (.035, .35, .002), bevel=0)
    zebra(0, 5.2, .42, 1)
    for i in range(9):
        hb(IVOR(), None, (-1.65 + .41 * i, 6.6, .004), (.12, .42, .003), bevel=0)
    K.prim("cone", "mtn", K.pbr("n_mtn", (.14, .17, .11), .95, bump=.4), None, loc=(-1.6, 34, 1.0), radius1=14, radius2=1.1, depth=9.5, vertices=60)
    K.prim("cone", "mts", IVOR(), None, loc=(-1.6, 33.9, 5.1), radius1=2.75, radius2=1.12, depth=1.35, vertices=60)
    LG = Light((1.75, 6.0, 0), 1.0, "c", 0)
    TM = K.empty("trm", (0, 0, 0))
    hb(OLIV(), TM, (0, 0, .42), (.48, 1.2, .28), bevel=.06)
    hb(IVOR(), TM, (0, 0, .92), (.46, 1.17, .24), bevel=.06)
    hb(INK(), TM, (0, -1.175, .92), (.38, .01, .18), bevel=.02)
    hb(MUST(), TM, (0, 0, 1.20), (.44, 1.1, .05), bevel=.03)
    ball(glow("n_hed", (1, .84, .50), 1.6), TM, (0, -1.21, .42), (.07, .03, .07))
    CR_ = [Car(m) for m in (S0.TOM(), MUST(), PETR())]
    F_ = [Crow(i, hat=(None, "specs", None, "tie", None)[i]) for i in range(5)]
    HR = Crow(6)
    LV = Leaves(50, 55, ((-4, 4), (2.5, 14), (0, 4)))
    keylight(1.05, (0, 2.8, 2.6))

    def anim(t, lt, u):
        LV.put(t, 1, .6)
        LG.put(0)
        TM.location = (.95, lerp(16, 9.2, u), 0)
        for i, c in enumerate(CR_):
            c.put(t, (-.75, lerp(8.0, 18, u) + 2.6 * i, 0), -PI / 2, .85, -20 * u)
        for i, c in enumerate(F_):
            x, y, z_ = ((1.62, 6.0, 2.56), (1.88, 6.0, 2.56), (1.45, 6.0, 2.10), (2.52, 6.7, 1.45), (-2.35, 6.7, 1.45))[i]
            if i == 2:
                x, y, z_ = -1.15, 5.7, .02
            c.put(t, (x, y, z_), -.35 if x > 0 else .5, .80, (-.4, .1), .5, .7 * (int(2 * t) % 5 == i), .4 * (i == 2), 0, .1 * math.sin(2 * t + i), 0, .85)
        k = ease(u)
        f = Vector((-1.4, 4.0, 3.5)).lerp(Vector((.35, 5.35, 1.15)), k) + Vector((.35 * math.sin(PI * u), 0, .10 * math.sin(3 * t)))
        HR.put(t, f, PI + .4 - .8 * u, 1.0, (0, 0), .5, .5 * abs(math.sin(4 * t)), 0, 0, .25 * math.sin(2 * t), 0, .8, 1.)
        dolly(k, (-.95, .45, 3.65), (.25, 1.75, 1.75), (-.45, 8, 2.15), (.45, 7, 1.35), 24, (-.12, .06))
        return {}
    return anim


def s_smith(S, T):
    """A hammer? Burghi sees it before him: a smithy with fire; a crow with a leather apron swings a hammer three times her own size, tips over backwards with it, hangs on its handle, comes down with her whole weight: bong! the nut jumps away and cracks Burghi's window."""
    P.air("dusk49", .8)
    hb(K.pbr("n_brw", (.20, .085, .045), .85, bump=.6, bscale=8), None, (0, 6.8, 2.2), (6, .1, 2.6), bevel=0)
    hb(STONE9(), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    hb(STONE9(), None, (-1.55, 6.1, .45), (.75, .45, .45), bevel=.03)
    r = random.Random(3)
    FR = [(ball(glow("n_fir", (1, .34, .06), 2.6) if i % 3 else glow("n_fi2", (1, .66, .16), 3.), None, (0, 0, -9), .1), r.random(), r.random()) for i in range(26)]
    K.prim("cone", "hod", PETR(), None, loc=(-1.55, 6.25, 2.55), radius1=.85, radius2=.22, depth=.9, vertices=4, rot=(0, 0, PI / 4))
    cyl(PETR(), None, (-1.55, 6.3, 3.5), .16, 1.2)
    for i in range(5):
        cyl(O.WOOD(1), None, (1.0 + .35 * i, 6.62, 1.75), .015, .55)
        hb(STEEL(), None, (1.0 + .35 * i, 6.6, 1.45), (.07 + .02 * (i % 2), .03, .05), bevel=.01)
    cyl(O.WOOD(1), None, (.55, 4.9, .22), .26, .44)
    hb(INK(), None, (.55, 4.9, .52), (.17, .12, .08), bevel=.02)
    hb(INK(), None, (.50, 4.9, .65), (.30, .15, .06), bevel=.03)
    K.prim("cone", "anv", INK(), None, loc=(.92, 4.9, .65), rot=(0, PI / 2, 0), radius1=.075, radius2=.008, depth=.26, vertices=20)
    N_ = nut(None, (0, 0, -9), 1.5)
    HM = K.empty("hmr", (0, 0, 0))
    cyl(O.WOOD(1), HM, (0, 0, .48), .026, .98)
    hb(STEEL(), HM, (0, 0, 1.02), (.21, .12, .12), bevel=.03)
    C_ = Crow(0)
    hb(LEATHER(), C_.B, (0, -.155, -.01), (.105, .012, .13), (.12, 0, 0), bevel=.02)
    b = fug()
    li = K.light("POINT", (-1.4, 5.4, 1.2), 90, (1, .46, .14), .25)
    ST_ = [(ball(glow("n_spk", (1, .84, .36), 3.), None, (0, 0, -9), .016), i) for i in range(20)]
    keylight(.8, (0, 2.8, 1.5))

    def anim(t, lt, u):
        li.data.energy = 90 + 25 * math.sin(13 * t) * math.sin(7 * t)
        for i, (o, p, q) in enumerate(FR):
            e = (q + 1.3 * t) % 1
            o.location = (-1.55 + 1.0 * (p - .5) * (1 - .6 * e), 6.0, .92 + .75 * e)
            o.scale = (.11 * (1 - e) + .01,) * 3
        lift = ease(seg(u, .04, .30))
        back = seg(u, .30, .42)
        hit = seg(u, .54, .62) ** 2
        th = lerp(1.25, -.10, lift) - 1.0 * math.sin(PI * back) * .55 + 1.45 * hit
        px = -.35
        up = .30 * hit * (1 - seg(u, .64, .72))
        bn = .08 * abs(math.sin(24 * t)) * math.exp(-9 * max(0, u - .62) * 3) * (u > .62)
        HM.location = (px + .12, 4.72, .28 + up * .8)
        HM.rotation_euler = (0, th - bn, 0)
        C_.put(t, (px - .10 - .18 * math.sin(PI * back), 4.80, up), 1.0, 1.3, (.2, .3 * lift), -.9 + 1.5 * (u > .74), .4 * (.05 < u < .6), 0, -.3 * math.sin(PI * back), -.35 * math.sin(PI * back) + .25 * hit, 0, .9 + .4 * (u > .64), .9 * hit * (u < .70), None)
        e = seg(u, .62, .76)
        N_.location = (.55, 4.86, .755) if e <= 0 else (lerp(.55, 1.9, e), lerp(4.86, 5.4, e), .755 + 1.6 * math.sin(PI * e) - .7 * e)
        N_.rotation_euler = (0, 12 * e, 0)
        for o, i in ST_:
            q = seg(u, .62, .74)
            o.location = (.55 + 1.1 * q * math.cos(2.4 * i), 4.85, .78 + .9 * q * abs(math.sin(2.4 * i)) - .8 * q * q) if 0 < q < 1 else (0, 0, -9)
        du = seg(u, .70, .76)
        bu(T, t, lt, b, 1.75, 5.35, -.45, z=-.35 * math.sin(PI * seg(u, .68, .86)), look=(-.7, .1), wide=1.2 + .4 * du, brow=1.2, tilt=.05 * math.sin(5 * t), arms=(1.7 + .8 * du, 1.7 + .8 * du), blink=lt - 9)
        dolly(u, (-.55, .05, 1.25), (.45, .25, 1.35), (.15, 5, 1.05), (.40, 5, 1.02), 24, (.05, -.05))
        return {}
    return anim


def s_kerb(S, T):
    """At the kerb: a crow lays its nut exactly on the wheel track, measures with one eye, moves it a finger to the left, hops back in line with the others; all look left, right, left; a snail wants to cross and is carried back; the lights of a car come round the corner."""
    P.air("gold49", 1.1)
    road(4.9, 1.0)
    T0.street(8.8, 9, 25, -6.0, 1.4, .5, .02, 0)
    hb(STONE9(), None, (0, 7.6, -.02), (9, 1.6, .06), bevel=0)
    hb(STONE9(), None, (0, 2.6, -.02), (9, 1.2, .06), bevel=0)
    for i in range(4):
        tree((-4.8 + 3.2 * i, 7.0, 0), 1.0, 171 + i, 1.1, i)
    F_ = [Crow(i, hat=(None, "specs", None, "cap", None, "bow")[i]) for i in range(6)]
    NT = [nut(None, (0, 0, -9), 1.3) for _ in range(3)]
    CA = Car(S0.TOM())
    LV = Leaves(30, 57)
    SN = K.empty("snl", (0, 0, 0))
    ball(OLIV(), SN, (0, 0, .03), (.13, .035, .030))
    ball(COPP(1), SN, (.02, 0, .09), (.075, .05, .075))
    for y in (-.012, .012):
        K.tube("snl", [(-.10, y, .04), (-.13, y * 1.6, .12)], .006, OLIV(), SN)
    keylight(1.1, (0, 2.8, 1.3))

    def anim(t, lt, u):
        LV.put(t, 1, .6)
        a, b_ = ease(seg(u, .04, .20)), ease(seg(u, .46, .58))
        k = a - b_
        x, y = lerp(-.65, -.10, k), lerp(6.12, 4.62, k)
        ad = ease(seg(u, .32, .38))
        N0_ = Vector((-.10 - .16 * ad, 4.42, .035))
        nd = math.sin(PI * seg(u, .19, .27)) + math.sin(PI * seg(u, .30, .40))
        nd = min(1, nd)
        F_[0].put(t, (x, y, .02 * (k < .1) + .06 * (k < .05)), lerp(.2, -.15, k) if b_ == 0 else lerp(PI, 0, ease(seg(u, .54, .62))), 1.15, (0, -.4 * k), -.6, 0, 1. * (0 < a < 1 or 0 < b_ < 1), .85 * nd, .3 * math.sin(PI * seg(u, .26, .31)), 0, .9 - .5 * (.26 < u < .31))
        NT[0].location = Vector((x, y - .34, .42)).lerp(N0_ + Vector((.16 * ad * 0, 0, 0)), ease(seg(u, .20, .24))) if u < .30 else N0_
        NT[1].location, NT[2].location = (1.35, 4.42, .035), (-1.75, 4.42, .035)
        s = math.sin(2 * PI * 1.1 * t)
        lk = max(-1, min(1, 2.2 * s)) if u < .80 else 1
        for i in range(1, 6):
            xx = (-1.75, -1.20, -.10, .45, 1.0)[i - 1]
            F_[i].put(t, (xx, 6.12, .08), 0, 1.10, (.7 * lk, 0), -.5, 0, 0, 0, 0, .9 * lk, .85)
        cr = ease(seg(u, .60, .72))
        SN.location, SN.rotation_euler, SN.scale = (.80, lerp(5.5, 5.95, cr), .10 + .16 * math.sin(PI * cr)), (0, 0, PI / 2 + .2), (1.3,) * 3
        CA.put(t, (lerp(7.5, 3.0, ease(seg(u, .72, 1.))), 4.42, 0), 0, 1.15, 20 * u)
        dolly(u, (-.55, .55, .95), (.45, .85, 1.05), (-.25, 5.2, .55), (.25, 5.2, .60), lerp(25, 28, u), (.03, -.04))
        return {}
    return anim


def s_crack(S, T):
    """The camera lies on the asphalt beside the nut: a wheel as large as a house rolls towards us, over it: crack!, and in slow motion the halves sail apart, the kernel turns golden in the light; above the kerb six beaks open at once."""
    P.air("gold49", 1.15)
    road(5.4, 2.2)
    hb(STONE9(), None, (0, 9.2, .10), (9, 1.4, .12), bevel=.03)
    T0.street(11.5, 9, 27, -7.0, 1.9, .5, .02, 0)
    TY = K.empty("tyr", (0, 0, 0))
    cyl(INK(), TY, (0, 0, 0), 1.05, .62, (PI / 2, 0, 0), n=90)
    cyl(IVOR(), TY, (0, -.03, 0), .62, .60, (PI / 2, 0, 0), n=70)
    cyl(STEEL(), TY, (0, -.05, 0), .22, .62, (PI / 2, 0, 0), n=40)
    for i in range(5):
        a = 2 * PI * i / 5
        ball(STEEL(), TY, (.40 * math.cos(a), -.335, .40 * math.sin(a)), .06)
    for i in range(30):
        a = 2 * PI * i / 30
        hb(K.pbr("n_trd", (.05, .045, .035), .9), TY, (1.045 * math.cos(a), 0, 1.045 * math.sin(a)), (.022, .30, .050), (0, -a, 0), bevel=.006)
    FD = hb(S0.TOM(), None, (0, 0, 0), (2.2, .42, .45), bevel=.30)
    H_ = Half()
    N_ = nut(None, (0, 0, -9), 3.2)
    HV = [Half() for _ in range(2)]
    CK = [(ball(SHELL(), None, (0, 0, -9), (.05, .03, .04)), i) for i in range(18)]
    F_ = [Crow(i, hat=("cap", None, "specs", None, "bow", None)[i]) for i in range(6)]
    keylight(1.1, (0, 2.8, 1.2))

    def anim(t, lt, u):
        x = lerp(4.6, -5.2, seg(u, .0, .72) ** 1.15)
        TY.location, TY.rotation_euler = (x, 5.0, 1.05), (0, x / 1.05, 0)
        FD.location = (x + 1.2, 5.45, 2.0)
        uc = .72 * ((4.6 - .15) / 9.8) ** (1 / 1.15)
        e = seg(u, uc, uc + .42)
        N_.location = (.15, 4.45, .10) if e <= 0 else (0, 0, -9)
        f = 1 - (1 - e) ** 2
        for q, h in zip((-1, 1), HV):
            h.put((.15 + q * .85 * f, 4.45 - .55 * f, .10 + 1.5 * f - 1.35 * f * f), 3.2, 1., (3.0 * f * q, 2.2 * f, .5)) if e > 0 else h.put((0, 0, -9), 1., 0.)
        H_.put((.15, 4.35 - .4 * f, .16 + 2.1 * f - 1.2 * f * f), 3.0, 1., (2.5 * f, 1.4 * f, 0)) if e > 0 else H_.put((0, 0, -9), 1., 0.)
        for i, h in enumerate(HV):
            h.h[1 - i][1].scale = (.001,) * 3
            h.k.scale = (.001,) * 3
        for _, x_ in H_.h:
            x_.scale = (.001,) * 3
        for o, i in CK:
            a = 2.4 * i
            o.location = (.15 + 1.5 * f * math.cos(a), 4.45 + .8 * f * math.sin(a), max(.02, .10 + (1.1 + .5 * (i % 3)) * f - 1.7 * f * f)) if e > 0 else (0, 0, -9)
            o.rotation_euler = (7 * f + i, 5 * f, 0)
        for i, c in enumerate(F_):
            xx = -2.35 + .95 * i
            yw, lk = aim((xx, 8.2, .22), 0, (x if e <= 0 else .15, 4.6, .8))
            c.put(t, (xx, 8.2, .22), 0, 1.75, lk, lerp(-.6, 1., seg(u, uc, uc + .1)), 1.1 * seg(u, uc + .02, uc + .06), 1. * (e > 0), -.1 * (e > 0), 0, yw, .9 + .4 * (e > 0))
        shk = .03 * math.exp(-8 * max(0, e)) * (e > 0) * math.sin(60 * t)
        dolly(u, (-.35, 1.25, .42), (.35, 1.55, .65), (.25, 6, .95 + shk), (.10, 6, .85 + shk), 25, (.06, -.05))
        return {}
    return anim


def s_dinner(S, T):
    """Red light: the cars stand with folded lamps and wait; on the zebra crossing between them a white... no, a mustard table cloth, candles, six crows with napkins, nut kernels on plates; one pours tea; a waiter with a tray; the light turns: all pack up in one second."""
    P.air("dusk49", 1.1)
    road(5.0, 1.35)
    zebra(.0, 5.0, 1.30, 9, 1.0)
    T0.street(9.0, 9, 29, -6.2, 1.5, 1.2, .02, 0)
    hb(STONE9(), None, (0, 7.7, -.02), (9, 1.25, .06), bevel=0)
    LG = Light((1.65, 6.55, 0), 1.0, "d", 0)
    CR_ = [Car(m) for m in (S0.TOM(), OLIV(), PETR())]
    CL = K.empty("clo", (0, 0, 0))
    hb(MUST(), CL, (0, 0, .19), (.72, .36, .012), bevel=.01)
    for q in (-1, 1):
        hb(MUST(), CL, (0, q * .365, .12), (.72, .008, .08), bevel=0)
        hb(MUST(), CL, (q * .725, 0, .12), (.008, .36, .08), bevel=0)
        cyl(BRAS(), CL, (q * .32, 0, .27), .014, .14)
    FL = [ball(glow("n_cdl", (1, .74, .34), 2.6), CL, (q * .32, 0, .37), (.018, .018, .038)) for q in (-1, 1)]
    for i in range(6):
        p = (-.48 + .48 * (i % 3), (-.20, .20)[i // 3])
        cyl(IVOR(), CL, (p[0], p[1], .208), .095, .012)
        ball(SHELL(), CL, (p[0], p[1], .235), (.045, .040, .025))
    F_ = [Crow(i, hat=("specs", None, "bow", None, "cap", None)[i]) for i in range(6)]
    for c in F_:
        hb(IVOR(), c.B, (0, -.165, .02), (.055, .010, .075), (.15, 0, 0), bevel=.01)
    WT = Crow(7, hat="tie")
    TR = K.empty("try", (0, 0, 0))
    cyl(STEEL(), TR, (0, 0, 0), .16, .015)
    V.lathe("tpt", [(0, 0), (.07, .01), (.085, .07), (.04, .12), (0, .13)], IVOR(), TR, n=36)
    K.tube("tpt", [(-.07, 0, .05), (-.13, 0, .08), (-.15, 0, .12)], .012, IVOR(), TR)
    keylight(1.0, (0, 2.8, 1.4))

    def anim(t, lt, u):
        LG.put(0 if u < .88 else 2)
        pk = ease(seg(u, .89, .96))
        for i, c in enumerate(CR_):
            x = (-2.25, 2.35, 4.2)[i]
            c.put(t, (x + (1.4 if i else -1.4) * 0, 4.75 + .45 * (i > 0), 0), PI if i == 0 else 0, 1.05, 0, .25 * abs(math.sin(9 * t)) * (.4 < u))
        CL.location, CL.scale = (0, 4.75, 1.6 * pk), (1 - .8 * pk,) * 3
        for i, o in enumerate(FL):
            o.scale = (.018, .018, .038 * (1 + .2 * math.sin(12 * t + i)))
        for i, c in enumerate(F_):
            x, y = -.48 + .48 * (i % 3), 4.75 + (-.56, .56)[i // 3]
            pk_ = max(0, math.sin(5 * t + 1.9 * i)) ** 2
            r_ = PI if i < 3 else 0
            c.put(t, (x + (x + .01) * 2.2 * pk, y + 1.4 * pk * (1 if i > 2 else 1), .02 + .4 * pk), r_ + (.45 * (i % 3 - 1) * (-1 if i < 3 else 1)), .85, (.2 * math.sin(2 * t + i), -.1), .8, 0, 0, .55 * pk_ * (pk == 0), 0, 0, .6, min(1, 4 * pk))
        wx = lerp(-1.35, -.95, .5 + .5 * math.sin(1.5 * t))
        WT.put(t, (wx, 4.35, .0), .75, 1.05, (.3, 0), .7, 0, .3, 0, .06 * math.sin(3 * t), 0, .7)
        TR.location, TR.rotation_euler = (wx + .20, 4.20, .62 + .01 * math.sin(3 * t)), (0, .08 * math.sin(3 * t), 0)
        dolly(u, (-.65, .55, 1.35), (.45, .85, 1.15), (-.05, 5.0, .75), (.10, 5.0, .68), 25, (-.04, .04))
        return {}
    return anim


def s_lights(S, T):
    """Burghi at the pedestrian light: green, he looks into the air and thinks; red; green; leaves pile up to his wheel, a spider spans a thread from his hand to the pole, a snail overtakes him, a crow builds a nest on his head; he: where was I going?"""
    P.air("park49", 1.1)
    road(6.6, .95)
    zebra(.4, 6.6, .9, 7, .5)
    hb(STONE9(), None, (0, 4.0, -.02), (9, 1.6, .06), bevel=0)
    hb(STONE9(), None, (0, 9.0, -.02), (9, 1.4, .06), bevel=0)
    T0.street(10.2, 9, 31, -6.6, 1.6, .5, .02, 0)
    LG = Light((1.15, 5.2, 0), .82, "e", 0)
    r = random.Random(6)
    HP = [(ball(COPP(i), None, (.10 + r.gauss(0, .45), 4.55 + r.uniform(-.3, .4), 0), (.085, .058, .010), (r.uniform(-.5, .5), r.uniform(-.5, .5), 3 * r.random())), r.random(), i / 130) for i in range(130)]
    b = fug()
    H_ = bpy.data.objects["b_head"]
    NS = K.empty("nes", (0, 0, .43), H_)
    TW = []
    for i in range(60):
        a, h = r.uniform(0, 2 * PI), r.uniform(-.02, .11)
        TW.append((K.tube("nst", [((.21 + .5 * h) * math.cos(a + d), (.21 + .5 * h) * math.sin(a + d), h + r.uniform(-.02, .02)) for d in (-.35, 0, .35)], .011, (BARK(), LEATHER())[i % 2], NS), i / 60))
    WB = [K.tube("web", [(0, 0, 0)] * 8, .003, IVOR(), None) for _ in range(5)]
    SP = K.empty("spd", (0, 0, 0))
    ball(INK(), SP, (0, 0, 0), (.032, .032, .028))
    for i in range(8):
        q = 1 if i % 2 else -1
        K.tube("spd", [(0, 0, 0), (q * .05, .02 * (i // 2 - 1.5), .035), (q * .08, .03 * (i // 2 - 1.5), -.02)], .004, INK(), SP)
    C_ = Crow(1)
    SN = K.empty("snl", (0, 0, 0))
    ball(OLIV(), SN, (0, 0, .03), (.13, .035, .030))
    ball(COPP(1), SN, (-.02, 0, .09), (.075, .05, .075))
    for y in (-.012, .012):
        K.tube("snl", [(.10, y, .04), (.13, y * 1.6, .12)], .006, OLIV(), SN)
    LV = Leaves(30, 59)
    CA = Car(MUST())
    keylight(1.1, (0, 2.8, 1.4))

    def anim(t, lt, u):
        LV.put(t)
        LG.put((2, 0, 2, 0, 2, 0)[min(5, int(6 * u))])
        x, y = .10, 4.60
        for o, q, k in HP:
            on = seg(u, .08 + .75 * k, .12 + .75 * k)
            o.location.z = lerp(1.6, .045 + .34 * q * math.exp(-((o.location.x - .1) / .5) ** 2) * (.3 + .7 * k), on) if on > 0 else -9
        for o, k in TW:
            on = seg(u, .25 + .4 * k, .28 + .4 * k)
            o.scale = (max(.001, on),) * 3
        th = .5 + .5 * math.sin(5 * t)
        bu(T, t, lt, b, x, y, -.12, z=.02, look=(.5 * math.sin(.9 * t), .75), wide=.9, brow=.7, tilt=.14 + .05 * math.sin(1.4 * t), arms=(1.25, 2.55 + .10 * th), blink=lt - 1.2)
        bpy.context.view_layer.update()
        p = H_.matrix_world @ Vector((0, 0, .47))
        f = ease(seg(u, .55, .66))
        C_.put(t, (lerp(-2.4, p.x, f), lerp(6, p.y, f), lerp(2.7, p.z + .0, f)), lerp(.9, -.2, f), .78, (.2, -.2), .9, 0, 0, .25 * f, 0, .3 * math.sin(2 * t), lerp(.8, .35, f), 1 - seg(f, .8, 1.))
        a, c = Vector((.52, 4.40, .82)), Vector((1.13, 5.10, 1.45))
        for j, w in enumerate(WB):
            on = ease(seg(u, .30 + .08 * j, .40 + .08 * j))
            s_, e_ = a + Vector((0, 0, -.05 * j)), c + Vector((0, 0, -.30 * j))
            A.pts(w, [s_.lerp(e_, i / 7 * max(.001, on)) - Vector((0, 0, .12 * math.sin(PI * i / 7) * on)) for i in range(8)])
            if on <= 0:
                w.location.z = -9
            else:
                w.location.z = 0
        g = (.9 * t) % 2
        g = g if g < 1 else 2 - g
        SP.location = a.lerp(c, g) - Vector((0, 0, .12 * math.sin(PI * g) - .02)) if u > .30 else (0, 0, -9)
        SN.location, SN.scale = (lerp(-1.6, 1.5, u), 3.75, .03), (1.35,) * 3
        cx = lerp(-7, 7, (.55 * t) % 1)
        CA.put(t, (cx, 6.9, 0), PI, 1.0, cx / .15)
        dolly(u, (-.65, .55, 1.15), (.45, .85, 1.35), (.15, 4.9, 1.05), (.25, 4.9, 1.12), lerp(25, 29, u), (.04, -.04))
        return {}
    return anim


def s_ring(S, T):
    """A tug of war in a lecture hall: a scientist with a blueprint on her side, a scientist with dice on his; between them on the rope sits a crow that sways with it and files its claws; the red flag in the middle does not move a finger's breadth."""
    P.air("room49", 1.1)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    for j in range(4):
        hb(O.WOOD(1), None, (0, 7.2 + .6 * j, .20 + .34 * j), (4.6, .30, .17 + .02), bevel=.02)
    AU = [Crow(i, hat=(None, "specs", None, None, "bow", "tie", None)[i % 7]) for i in range(14)]
    fa = Z.folk("lady", (-1.55, 5.0, 0), .55, 1.05)
    fb = Z.folk("expert1", (1.75, 5.0, 0), -.55, 1.05)
    RP = K.tube("rpe", [(0, 0, 0)] * 24, .028, HTAN(), None)
    FG = hb(S0.TOM(), None, (0, 0, 0), (.05, .008, .08), bevel=0)
    hb(IVOR(), None, (.1, 4.8, .003), (.02, .5, .002), bevel=0)
    C_ = Crow(0, hat="cap")
    NF = hb(STEEL(), None, (0, 0, 0), (.09, .008, .012), bevel=0)
    BP_ = K.empty("bpr", (-2.35, 5.9, 0))
    hb(PETR(), BP_, (0, 0, 1.35), (.52, .015, .42), bevel=.005)
    for q in (-1, 1):
        cyl(O.WOOD(1), BP_, (q * .40, .06, .55), .022, 1.2)
    for a_, b_ in (((-.2, -.02, 1.22), (.24, .003, .006)), ((-.2, -.02, 1.38), (.24, .003, .006)), ((.28, -.02, 1.38), (.006, .003, .16))):
        hb(IVOR(), BP_, a_, b_, bevel=0)
    ring(IVOR(), BP_, (-.05, -.02, 1.30), .055, .006, (PI / 2, 0, 0))
    ring(IVOR(), BP_, (.18, -.02, 1.56), .085, .006, (PI / 2, 0, 0))
    K.tube("bpr", [(.10, -.02, 1.52), (.02, -.02, 1.46), (-.03, -.02, 1.37)], .006, IVOR(), BP_)
    DC = []
    for i in range(3):
        e = K.empty("dce", (0, 0, 0))
        hb(IVOR(), e, (0, 0, 0), (.17, .17, .17), bevel=.03)
        for (x, z_) in ((0, 0),) if i == 0 else ((-.07, .07), (.07, -.07), (0, 0)):
            ball(S0.TOM(), e, (x, -.172, z_), (.030, .008, .030))
            ball(S0.TOM(), e, (x, z_, .172), (.030, .030, .008))
        DC.append(e)
    z = ziad((.1, 6.1, .0))
    keylight(1.1, (0, 2.8, 1.6))

    def anim(t, lt, u):
        s = .10 * math.sin(2.6 * t) + .04 * math.sin(7 * t)
        st = .02 * math.sin(23 * t)
        for f, x0, q in ((fa, -1.55, 1), (fb, 1.75, -1)):
            f.R.location.x = x0 + s
            f.R.rotation_euler = (0, -q * (.24 + .05 * math.sin(2.6 * t + (q > 0))), q * .55)
            f.pose(t, (q * .5, 0), 1.0, -.8, 0, .1, .05 * math.sin(20 * t), blink=lt - 9, a=(.10, -.50, .80 + st), b=(-.12, -.46, .80 - st))
        bpy.context.view_layer.update()
        a = fa.B.matrix_world @ Vector((0, -.52, .80))
        b_ = fb.B.matrix_world @ Vector((0, -.52, .80))
        d = (b_ - a)
        A.pts(RP, [a + d * lerp(-.18, 1.18, i / 23) - Vector((0, 0, .055 * max(0, math.sin(PI * i / 23)) + .012 * math.sin(30 * t + i))) for i in range(24)])
        m = (a + b_) / 2
        FG.location = (m.x, m.y - .03, m.z - .14)
        C_.put(t, (m.x + .05, m.y, m.z - .045), .0, 1.05, (0, -.5), .7, 0, 0, .35, .12 * math.sin(2.6 * t), 0, .55)
        NF.location = (m.x + .05 + .05 * math.sin(16 * t), m.y - .28, m.z + .10)
        for i, c in enumerate(AU):
            j = i // 7
            x = -2.7 + .88 * (i % 7) + .3 * j
            c.put(t, (x, 7.2 + .6 * j, .39 + .34 * j), 0, .95, (.6 * math.sin(2.6 * t), -.2), .2, .5 * (int(2 * t + i) % 6 == 0), .5 * (int(2 * t + i) % 6 == 0), 0, 0, .4 * math.sin(2.6 * t), .8)
        for i, e in enumerate(DC):
            k = seg(u, .1 + .1 * i, .3 + .1 * i)
            e.location = (lerp(3.8, (2.55, 2.95, 2.70)[i], k), (5.6, 5.4, 5.45)[i], (.17, .17, .52)[i] + .5 * abs(math.sin(3 * PI * k)) * (1 - k))
            e.rotation_euler = (0, 6 * (1 - k), .2 * i)
        zi(T, t, z, (.42, -.22, 1.10 + .10 * math.sin(2.6 * t), .1, .5), (-.42, -.22, 1.10 - .10 * math.sin(2.6 * t), -.1, .5), 1, yaw=.5 * math.sin(1.3 * t), brows=.9, blink=lt - 1.8)
        dolly(u, (-.55, .05, 1.25), (.55, .25, 1.55), (.05, 5.2, 1.05), (.15, 5.2, 1.08), 24, (.04, -.04))
        return {}
    return anim


def s_wall(S, T):
    """Burghi's detective wall: photographs, pins, tomato threads that all lead to one nut; he draws the last thread, steps back, proves it: a plan!; a crow hands him a pin, another holds the lamp; he says thank you and only then notices."""
    P.air("dusk49", .85)
    hb(K.pbr("n_crk", (.46, .28, .12), .95, bump=1.2, bscale=40), None, (.1, 6.0, 1.72), (2.35, .04, 1.05), bevel=.0)
    hb(O.WOOD(0), None, (.1, 6.03, 1.72), (2.45, .03, 1.15), bevel=.02)
    hb(K.pbr("n_wl2", (.20, .12, .050), .85, bump=.3, bscale=6), None, (0, 6.4, 2.), (7, .08, 2.6), bevel=0)
    hb(O.WOOD(0), None, (0, 3.5, -.06), (9, 3.4, .05), bevel=0)
    XY = [(-1.75, 2.35), (-.95, 2.45), (.95, 2.45), (1.85, 2.30), (-1.80, 1.35), (1.90, 1.30), (-1.0, 1.05), (1.15, 1.02)]
    for i, (x, z_) in enumerate(XY):
        E = K.empty("pic", (x, 5.945, z_))
        E.rotation_euler = (0, .12 * math.sin(3 * i), 0)
        hb(IVOR(), E, (0, 0, 0), (.27, .006, .22), bevel=.004)
        hb((PETR(), OLIV(), MUST(), LEATHER())[i % 4], E, (0, -.008, .02), (.23, .004, .165), bevel=0)
        if i % 2 == 0:
            ball(FEAT(0), E, (0, -.016, 0), (.09, .010, .11))
            for q in (-1, 1):
                ball(IVOR(), E, (q * .035, -.028, .05), (.030, .005, .034))
                ball(INK(), E, (q * .035, -.034, .05), (.013, .003, .015))
            K.prim("cone", "pbk", BEAK(), E, loc=(0, -.03, -.01), rot=(PI, 0, 0), radius1=.018, radius2=.002, depth=.06, vertices=10)
        elif i in (1, 5):
            hb(S0.TOM(), E, (0, -.016, -.01), (.13, .008, .035), bevel=.02)
            hb(S0.TOM(), E, (.01, -.016, .045), (.07, .008, .035), bevel=.02)
            for q in (-1, 1):
                ball(INK(), E, (q * .075, -.020, -.05), (.030, .006, .030))
        else:
            for k, m in enumerate((S0.TOM(), MUST(), OLIV())):
                ball(m, E, (0, -.018, .10 - .075 * k), (.030, .006, .030))
        ball(BRAS(), None, (x, 5.90, z_ + .20), .025)
    hb(IVOR(), None, (0, 5.945, 1.78), (.24, .006, .24), bevel=.004)
    nut(None, (0, 5.88, 1.78), 1.9)
    ST = [K.tube("str", [(0, 0, 0)] * 8, .008, S0.TOM(), None) for _ in XY]
    b = fug()
    C1, C2 = Crow(0, hat="specs"), Crow(1)
    LP = K.empty("lmp", (0, 0, 0))
    V.lathe("lmp", [(0, 0), (.05, .0), (.15, .18), (.14, .18), (.04, .02), (0, .02)], PETR(), LP, n=50)
    ball(glow("n_blb", (1, .82, .46), 2.4), LP, (0, 0, .10), .045)
    sp = K.light("SPOT", (0, 0, 0), 420, (1, .84, .52), .05, tgt=(0, 0, 1), angle=62)
    hb(O.WOOD(1), None, (1.75, 4.75, .26), (.26, .22, .26), bevel=.02)
    hb(O.WOOD(1), None, (-1.45, 4.75, .20), (.24, .20, .20), bevel=.02)
    PN = ball(BRAS(), None, (0, 0, -9), .035)
    keylight(.8, (0, 2.8, 1.5))

    def anim(t, lt, u):
        for i, (o, (x, z_)) in enumerate(zip(ST, XY)):
            k = ease(seg(u, .03 + .06 * i, .10 + .06 * i)) if i < 7 else ease(seg(u, .52, .60))
            p, q = Vector((x, 5.89, z_ + .20)), Vector((0, 5.86, 1.90))
            A.pts(o, [p.lerp(q, j / 7 * max(.001, k)) - Vector((0, 0, .05 * math.sin(PI * j / 7) * k)) for j in range(8)])
        nt = seg(u, .80, .85)
        tk = ease(seg(u, .42, .50))
        bu(T, t, lt, b, .15 + .25 * math.sin(2 * t) * (u < .4), 5.0, lerp(.5 * math.sin(2 * t), -.55 + .9 * nt, seg(u, .38, .44)), z=0, look=(.75 * (.4 < u < .56) - .2 * nt + .7 * nt, .3 * (u < .4)), wide=1.1 + .5 * nt, brow=lerp(-.6, 1.5, nt), tilt=.10 * math.sin(5 * t) * (1 - nt), arms=(lerp(1.7, 2.3, (u > .4) * (u < .62)), 2.2 + .4 * math.sin(6 * t) * (1 - nt)), blink=lt - 9)
        C1.put(t, (1.75, 4.75, .52), -.75, 1.15, (-.3, .3), -.3 + .8 * nt, 0, 0, .25 * math.sin(PI * seg(u, .36, .5)), 0, 0, .8)
        PN.location = Vector((1.42, 4.60, 1.0)).lerp(Vector((.60, 4.70, 1.12)), tk) if .2 < u < .54 else (0, 0, -9)
        C2.put(t, (-1.45, 4.75, .40), .85, 1.15, (.3, .3), -.3 + .8 * nt, 0, 0, 0, 0, 0, .8)
        lp = Vector((-1.12, 4.52, .92 + .02 * math.sin(3 * t)))
        d = (Vector((.1 + .5 * math.sin(1.1 * t), 6.0, 1.8)) - lp).normalized()
        LP.location, LP.rotation_euler = lp, d.to_track_quat("Z", "Y").to_euler()
        sp.location, sp.rotation_euler = lp + d * .20, d.to_track_quat("-Z", "Y").to_euler()
        dolly(u, (.45, .15, 1.65), (-.35, .05, 1.45), (.10, 5.2, 1.52), (.05, 5.2, 1.28), lerp(26, 24, u), (-.04, .05))
        return {}
    return anim
