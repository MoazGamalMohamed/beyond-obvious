"""FILM 50, scene 9: the town that became real.

Lines: 0 Z people saw its name on the map... and opened a shop there! | 1 B a real shop... in an unreal town?! | 2 Z and they gave it its name too: Agloe shop! | 3 B and so the lie became true?! | 4 Z that is what is told! and some of the neighbours say: we saw no shop! | 5 B my head is spinning! am I real, Ziad? | 6 Z you eat my lunch every day... so you are real! | 7 B and is my island a trap too? | 8 Z no! the maps of the sea do not play this game... ships trust them!"""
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
SOURCES = [(0, 0, "NPR"), (2, 2, "NPR"), (4, 4, "Wikipedia"), (8, 8, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_shop)), dict(t0=w(1) - .3, f=live(s_half)), dict(t0=w(2) - .3, f=live(s_name)), dict(t0=w(3) - .3, f=live(s_true)),
            dict(t0=w(4) - .3, f=live(s_neighbours)), dict(t0=w(5) - .3, f=live(s_spin)), dict(t0=w(6) - .3, f=live(s_lunch)), dict(t0=w(7) - .3, f=live(s_trapped)),
            dict(t0=w(8) - .3, f=live(s_trust))]


class Shop:
    """A paper shop of Agloe: a front with an awning, two windows with goods, a door with a bell. grow(u 0..1) folds it up piece by piece; sign = with its name."""

    def __init__(self, loc=(0, 0, 0), s=1., sign=False):
        self.E = E = K.empty("shp", loc)
        E.scale = (s,) * 3
        self.W = W_ = K.empty("shp", (0, 0, 0), E)
        hb(IVOR(), W_, (0, .55, .75), (1.25, .55, .75), bevel=.02)
        hb(PETR(), W_, (0, -.01, .10), (1.27, .03, .10), bevel=.01)
        for q in (-1, 1):
            hb(glow("a_shw", (1, .74, .36), .75), W_, (q * .74, -.02, .68), (.36, .02, .36), bevel=0)
            hb(O.WOOD(1), W_, (q * .74, -.06, .30), (.42, .08, .03), bevel=.01)
            for w in (-1, 1):
                hb(O.WOOD(1), W_, (q * .74 + w * .38, -.03, .68), (.025, .03, .40), bevel=.005)
            hb(O.WOOD(1), W_, (q * .74, -.03, 1.07), (.42, .03, .03), bevel=.005)
            for i in range(4):
                m = (S0.TOM(), MUST(), OLIV(), PETR(), COPP(1))[(i + (q > 0) * 2) % 5]
                x = q * .74 - .25 + .165 * i
                if i % 2:
                    cyl(m, W_, (x, -.08, .41), .055, .16, n=24)
                else:
                    ball(m, W_, (x, -.08, .40), (.065, .055, .07))
        self.D = K.empty("shd", (-.22, -.03, 0), W_)
        hb(S0.TOM(), self.D, (.22, 0, .50), (.21, .02, .50), bevel=.01)
        ball(BRAS(), self.D, (.36, -.04, .48), .025)
        self.R = K.empty("shr", (0, 0, 1.5), E)
        hb(PETR(), self.R, (0, .5, .06), (1.36, .66, .06), bevel=.02)
        hb(IVOR(), self.R, (0, -.10, .32), (1.0, .03, .22), bevel=.02)
        self.A = K.empty("sha", (0, -.02, 1.20), E)
        for k in range(12):
            hb((S0.TOM(), IVOR())[k % 2], self.A, (-1.21 + .22 * k, -.24, -.09), (.111, .27, .012), (.36, 0, 0), bevel=.003)
        self.S = None
        if sign:
            self.S = OK.sign("s50_shop.png", 1.7, .39, self.R, (0, -.18, .33))
        self.B = K.empty("shb", (.0, -.12, 1.12), E)
        V.lathe("shb", [(0, .02), (.03, .01), (.05, -.05), (.075, -.10), (.075, -.11), (0, -.08)], BRAS(), self.B, n=30)

    def grow(self, u):
        self.W.scale = (1, 1, max(.001, ease(seg(u, 0, .4)) * (1 + .15 * math.sin(PI * seg(u, 0, .4)))))
        self.R.location.z = 1.5 + 2.5 * (1 - ease(seg(u, .35, .62)))
        self.R.scale = (1, 1, 1) if u > .35 else (.001,) * 3
        k = ease(seg(u, .60, .85))
        self.A.scale = (1, max(.001, k), max(.001, k))
        self.B.scale = (max(.001, ease(seg(u, .85, .95))),) * 3


def country(n=80, seed=1, trees=22, hole=(0, 7.2, 3.0)):
    """Green paper hills round a dusty crossing."""
    X, Y = np.meshgrid(np.linspace(-10, 10, n), np.linspace(1.0, 20, 60))

    def hh(x, y):
        d = np.minimum(np.hypot((x - hole[0]) / hole[2], (y - hole[1]) / 3.4), np.abs(x - hole[0]) / 1.4 + (y > hole[1]) * 9)
        return np.clip((d - 1), 0, 1) ** 1.3 * (.7 + .55 * np.sin(.9 * x + seed) * np.cos(.6 * y)) + .055 * np.maximum(0, y - 9.5)
    K.mesh("cou", np.stack([X, Y, hh(X, Y) - .02], -1).reshape(-1, 3), OK.grid(n, 60), K.pbr("a_val", (.19, .23, .080), .9, col2=(.34, .32, .12), cscale=.5, bump=.3, bscale=22), None, smooth=False)
    xs = np.linspace(-10, 10, 60)
    K.mesh("rd2", np.concatenate([np.stack([xs, 5.35 + .12 * np.sin(.6 * xs) + q * .52, hh(xs, 5.35 + 0 * xs) + .012], -1) for q in (-1, 1)]), OK.grid(60, 2), K.pbr("a_rd", (.62, .42, .20), .95, bump=.6, bscale=22), None)
    r = random.Random(seed + 30)
    k = 0
    while k < trees:
        x, y = r.uniform(-7.5, 7.5), r.uniform(8.6, 15)
        if abs(x) > 1.8 or y > 10:
            D0.fir((x, y, float(hh(x, y)) - .05), r.uniform(.6, 1.05), OLIV())
            k += 1
    return hh


class Fliv:
    """An old motor car of 1930, about 1.5 long, front to +x. put(loc, rot, t, v)."""

    def __init__(self, m=None):
        self.E = E = K.empty("flv", (0, 0, 0))
        m = m or MUST()
        hb(m, E, (-.20, 0, .52), (.42, .30, .24), bevel=.05)
        hb(INK(), E, (-.22, 0, .84), (.44, .32, .03), bevel=.02)
        for q in (-1, 1):
            hb(K.pbr("a_gls", (.09, .17, .13), .08, coat=1.), E, (-.20, q * .302, .62), (.30, .006, .11), bevel=0)
        hb(m, E, (.42, 0, .43), (.26, .22, .15), bevel=.05)
        hb(BRAS(), E, (.69, 0, .43), (.02, .19, .15), bevel=.02)
        for q in (-1, 1):
            ball(glow("a_hdl", (1, .82, .45), 1.6), E, (.70, q * .23, .46), .055)
        self.w = []
        for x in (-.42, .46):
            for q in (-1, 1):
                w = K.empty("flw", (x, q * .30, .20), E)
                ring(INK(), w, (0, 0, 0), .165, .038, (PI / 2, 0, 0))
                for k in range(3):
                    hb(BRAS(), w, (0, 0, 0), (.15, .010, .012), (0, PI * k / 3, 0), bevel=0)
                self.w.append(w)

    def put(self, loc=(0, 0, 0), rot=0., t=0., v=1.):
        self.E.location, self.E.rotation_euler = (loc[0], loc[1], loc[2] + .015 * abs(math.sin(11 * t)) * min(1, abs(v))), (0, .015 * math.sin(9 * t) * min(1, abs(v)), rot)
        for w in self.w:
            w.rotation_euler = (0, 6 * t * v, 0)


def s_shop(S, T):
    """At the empty crossing two people get out of an old car with an unfolded map, look at the map, look at the grass, look at the map; one of them shrugs and pulls a string: a complete little shop folds itself up out of the ground, awning last."""
    P.air("sea50", 1.3)
    SK = mapsky(24., 101)
    country(seed=1)
    SH = Shop((.65, 7.0, 0), 1.15)
    CA = Fliv()
    f1, f2 = folk("lady", (0, 0, 0), 0, 1.), folk("mason", (0, 0, 0), 0, 1.)
    M_ = Chart(.62, .46, 1, 4)
    PF = [(ball(K.pbr("a_dst", (.55, .40, .22), .95, alpha=.5), None, (0, 0, -9), .1), i / 14) for i in range(14)]
    keylight(1.2, (0, 2.8, 1.6))

    def anim(t, lt, u):
        SK(t)
        ar = ease(seg(u, 0, .18))
        CA.put((lerp(-5.5, -2.35, ar), 5.45, .02), .06, t, 1 - ar)
        on = seg(u, .16, .22)
        g = seg(u, .46, .78)
        SH.grow(g)
        lk = math.sin(5 * t) > 0
        f1.R.location = (lerp(-2.2, -1.05, ease(seg(u, .14, .26))), 5.0, 0) if on > 0 else (0, 0, -9)
        f1.R.rotation_euler = (0, 0, .55)
        f1.pose(t, (.6, -.8 if lk and g <= 0 else .5), 1.1 + .4 * (g > .1), .8 + .4 * (g > 0), 0, .20 * (lk and g <= 0), 0, 0, blink=lt - 1., a=(.26, -.40, 1.02), b=(-.26, -.40, 1.02))
        q = f1.R.matrix_basis @ Vector((0, -.50, 1.10))
        M_.put(tuple(q) if on > 0 else (0, 0, -9), (-.45, 0, .55), 1.)
        f2.R.location = (lerp(-1.6, -.10, ease(seg(u, .18, .34))), 5.15, 0) if on > 0 else (0, 0, -9)
        f2.R.rotation_euler = (0, 0, .25)
        pl = seg(u, .42, .48)
        sh = math.sin(PI * seg(u, .30, .42))
        f2.pose(t, (.5, .3), 1.1, .5 + .6 * sh, 0, 0, .10 * sh, 0, blink=lt - 1.8, a=hnd(1, lerp(.4 + .9 * sh, 2.4 - 1.2 * seg(u, .46, .50), pl), -.2), b=hnd(-1, .4 + .9 * sh, -.2), bob=.05 * sh)
        for o, p in PF:
            e = (1.2 * t + p) % 1
            o.location = (.65 + 2.6 * (p - .5) * 1.1, 6.6 - .4 * e, .05 + .35 * e) if 0 < g < 1 else (0, 0, -9)
            o.scale = (.08 + .22 * e * (1 - e) * 3,) * 3
        dolly(u, (-1.1, .1, 1.35), (.55, .2, 1.65), (-.55, 6.0, 1.05), (.20, 6.0, 1.12), lerp(21, 22, u), (.05, -.05))
        return {}
    return anim


def s_half(S, T):
    """Burghi examines the border: with one half of him he stands on the coloured meadow, where the shop is real and rings; with the other in a town that is only pencil lines; he puts his arm over: it turns to a line drawing; he pulls it back: teal again."""
    P.air("map50", 1.2)
    SK = mapsky(24., 103)
    hb(IVOR(), None, (-5, 9, -.06), (5, 9, .05), bevel=0)
    hb(K.pbr("a_val", (.19, .23, .080), .9, col2=(.34, .32, .12), cscale=.5, bump=.3, bscale=22), None, (5.02, 9, -.055), (5, 9, .055), bevel=0)
    SH = Shop((1.75, 7.0, 0), 1.0)
    SH.grow(1)
    ln = K.pbr("a_pcl", (.10, .11, .075), .9)

    def house_(x, y, w, h):
        for p in ([(-w, 0, 0), (-w, 0, h), (0, 0, h * 1.45), (w, 0, h), (w, 0, 0), (-w, 0, 0)], [(-w, 0, h), (w, 0, h)], [(-.14, 0, 0), (-.14, 0, .42), (.14, 0, .42), (.14, 0, 0)]):
            K.tube("skt", [(x + a, y, b) for a, _, b in p], .016, ln, None)
        for q in (-1, 1):
            c = (x + q * w * .58, h * .62)
            K.tube("skt", [(c[0] - .11, y, c[1] - .12), (c[0] + .11, y, c[1] - .12), (c[0] + .11, y, c[1] + .12), (c[0] - .11, y, c[1] + .12), (c[0] - .11, y, c[1] - .12)], .012, ln, None)
    for x, y, w, h in ((-1.15, 7.4, .50, .95), (-2.45, 7.0, .60, 1.2), (-3.75, 7.8, .55, 1.0), (-1.9, 9.2, .6, 1.5)):
        house_(x, y, w, h)
    for x, y in ((-.55, 6.6), (-3.1, 6.3)):
        K.tube("skt", [(x, y, 0), (x, y, .35)], .016, ln, None)
        K.tube("skt", [(x + .22 * math.cos(2 * PI * k / 14) * (1 + .15 * (k % 2)), y, .58 + .24 * math.sin(2 * PI * k / 14)) for k in range(15)], .014, ln, None)
    b = owner()
    CH = Chair()
    AR = K.tube("arl", [(0, 0, .1 * k) for k in range(6)], .022, ln, None)
    HN = [K.tube("arh", [(0, 0, .1 * k) for k in range(5)], .018, ln, None) for _ in range(2)]
    DV = K.tube("div", [(0, 1, .01), (0, 18, .01)], .03, S0.TOM(), None)
    CV = ball(IVOR(), None, (0, 0, -9), .2)
    keylight(1.2, (0, 2.8, 1.6))
    assert DV and CV

    def anim(t, lt, u):
        SK(t)
        k = ease(seg(u, .20, .34)) - ease(seg(u, .56, .66)) + ease(seg(u, .76, .84))
        x = lerp(1.0, .52, k)
        bu(T, t, lt, b, x, 5.1, -.10 - .3 * k, z=.04 * abs(math.sin(5 * t)), look=(-.8 * k + .3 * (1 - k), .0), wide=1.15 + .3 * k, brow=1.1, tilt=-.08 * k, arms=(1.4, lerp(1.5, -.2, k)), blink=lt - 1.4)
        CH.put((x + .46, 5.35, .74), PI / 2, .95, .85, (0, -PI / 2 + .15))
        SH.B.rotation_euler = (0, .7 * math.sin(12 * t) * (k < .3), 0)
        SH.D.rotation_euler = (0, 0, -.7 - .5 * math.sin(1.5 * t))
        w = .10 * math.sin(6 * t)
        s, h = Vector((x - .28, 4.95, .74)), Vector((x - .28 - .72 * k, 4.75, .92 + .5 * w))
        A.pts(AR, [tuple(s.lerp(h, i / 5) + Vector((0, 0, -.07 * math.sin(PI * i / 5)))) for i in range(6)] if k > .3 else [(0, 0, -9 - .1 * i) for i in range(6)])
        for q, o in zip((-1, 1), HN):
            A.pts(o, [(h.x - .10 * math.sin(PI * i / 5) - .045 * i, h.y, h.z + q * (.09 * math.sin(PI * i / 4.6)) + w * .02 * i) for i in range(5)] if k > .3 else [(0, 0, -9 - .1 * i) for i in range(5)])
        dolly(u, (.95, .55, 1.15), (-.65, .75, 1.45), (.35, 5.6, 1.0), (-.05, 5.6, 1.02), lerp(22, 25, u), (-.05, .05))
        return {}
    return anim


def s_name(S, T):
    """The sign goes up: Ziad on a ladder holds one end, two people pull the other with a rope over a brass wheel; it hangs crooked, straight, bang: Agloe shop; the lamps round it light up one by one; everyone claps."""
    P.air("eve50", 1.4)
    SK = mapsky(24., 107, warm=True)
    country(seed=2)
    SH = Shop((.35, 6.6, 0), 1.3)
    SH.grow(1)
    SG = K.empty("sgn", (.35, 6.28, 2.40))
    OK.sign("s50_shop.png", 2.2, .50, SG, (0, 0, 0))
    LA = [(glow("a_sl%d" % i, (1, .74, .32), .1), i) for i in range(11)]
    for m, i in LA:
        ball(m, SG, (-1.05 + .21 * i, -.03, .34), .042)
    RP = K.tube("rop", [(0, 0, .1 * k) for k in range(8)], .016, LEATHER(), None)
    WH = K.empty("whe", (1.55, 6.25, 3.05))
    ring(BRAS(), WH, (0, 0, 0), .11, .03, (PI / 2, 0, 0))
    K.tube("whe", [(0, .02, 0), (0, .4, .10)], .02, INK(), WH)
    LD = K.empty("lad", (-1.45, 5.95, 0))
    LD.rotation_euler = (-.10, 0, 0)
    for q in (-.2, .2):
        cyl(O.WOOD(1), LD, (q, 0, 1.0), .025, 2.0)
    for k in range(7):
        cyl(O.WOOD(1), LD, (0, 0, .2 + .26 * k), .02, .4, (0, PI / 2, 0))
    z = ziad((0, 0, 0))
    fs = [folk("clerk2", (2.15, 5.3, 0), -.2, 1.), folk("lady", (2.95, 5.7, 0), -.3, 1.)]
    keylight(1.15, (0, 2.8, 1.6))

    def anim(t, lt, u):
        SK(t)
        k = ease(seg(u, .04, .46))
        st = math.exp(-6 * max(0, u - .46)) * math.sin(50 * (u - .46)) * (u > .46)
        a = lerp(.55, 0, k) + .12 * st
        SG.rotation_euler = (0, a, 0)
        SG.location = (.35, 6.28, 2.40 - 1.1 * math.sin(a))
        e = SG.matrix_basis @ Vector((1.05, 0, .1))
        cl = seg(u, .74, .80)
        P_ = [Vector((2.02, 4.98, 1.15 + .12 * math.sin(6 * t) * (k < 1))), Vector((1.62, 6.12, 3.12)), Vector((1.48, 6.2, 3.08)), e]
        q = []
        for i in range(8):
            s = i / 7 * 3
            j = min(2, int(s))
            q.append(tuple(P_[j].lerp(P_[j + 1], s - j)))
        A.pts(RP, q)
        for m, i in LA:
            on = u > .52 + .02 * i
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = (1.7 if on else .05) * (1 + .15 * math.sin(9 * t + i))
        z.location = (-1.45, 5.72, .95)
        c = abs(math.sin(9 * t)) * cl
        zi(T, t, z, (lerp(.55, .10 + .16 * c, cl), lerp(.20, -.36, cl), lerp(1.40 + .5 * math.sin(a), 1.28, cl), .1, .2), (lerp(-.12, -.10 - .16 * c, cl), lerp(-.05, -.36, cl), lerp(1.10, 1.28, cl), -.1, .2), 1, yaw=lerp(.6, .15, cl), pitch=-.12 * (1 - cl), lean=.02, brows=.9, blink=lt - 1.5)
        for i, f in enumerate(fs):
            pl = .10 * math.sin(6 * t + .4 * i) * (k < 1)
            f.pose(t, (-.5, .7), 1.2, .9, 0, -.08 * (1 - cl), 0, -.10 * (1 - cl), blink=lt - i, a=(lerp(.10, .10 + .16 * c, cl), -.36, 1.14 + pl), b=(lerp(-.14, -.10 - .16 * c, cl), -.36, lerp(1.0, 1.14, cl) + pl))
        dolly(u, (.95, .1, .95), (-.55, .2, 1.75), (.35, 6.1, 1.65), (.30, 6.1, 1.65), lerp(21, 22, u), (-.05, .05))
        return {}
    return anim


def s_true(S, T):
    """A pair of brass scales: on one pan a paper town, on the other a real brick shop; Burghi sets a tiny shop on the paper side, both pans meet at the same height; the needle trembles between two doors of a judge's box; he scratches his head, and his hat turns round."""
    P.air("room50", 1.35)
    room(0, 8.2, 109)
    hb(O.WOOD(1), None, (0, 6.0, .16), (2.1, .6, .16), bevel=.03)
    cyl(BRAS(), None, (0, 6.0, 1.25), .05, 1.9)
    V.lathe("scb", [(0, 0), (.42, 0), (.30, .10), (.10, .20), (0, .20)], BRAS(), None, n=50).location = (0, 6.0, .32)
    BM = K.empty("bem", (0, 5.95, 2.15))
    K.tube("bem", [(-1.35, 0, -.05), (-.7, 0, .06), (0, 0, 0), (.7, 0, .06), (1.35, 0, -.05)], .038, BRAS(), BM)
    ball(S0.TOM(), BM, (0, 0, .02), .09)
    ND = hb(S0.TOM(), BM, (0, -.05, -.30), (.012, .008, .30), bevel=0)
    PN = []
    for q in (-1, 1):
        G_ = K.empty("pan", (0, 0, 0))
        V.lathe("pan", [(0, -.06), (.36, -.03), (.52, .05), (.54, .05), (.38, -.05), (0, -.08)], BRAS(), G_, n=60)
        for k in range(3):
            a = 2 * PI * k / 3 + PI / 2
            K.tube("pch", [(.52 * math.cos(a), .52 * math.sin(a), .05), (0, 0, 1.0)], .010, INK(), G_)
        PN.append(G_)
    E, HS = town(PN[0], (0, 0, -.03), .62, 6, 41)
    T0.house((0, .05, -.03), .44, 1, 0., 1., PN[1])
    SS = T0.house((0, 0, -9), .24, 2, 0., 1.)[0]
    b = owner(hat=False)
    HT = K.empty("hat", (0, 0, 0))
    m = K.pbr("a_stw", (.62, .42, .16), .9, bump=2., bscale=26)
    V.lathe("sth", [(.40, -.01), (.40, .01), (.225, .025), (.205, .17), (.18, .19), (0, .195)], m, HT, n=70)
    V.lathe("sth", [(.228, .02), (.235, .03), (.222, .085), (.21, .085)], S0.TOM(), HT, n=70)
    K.prim("cone", "fea", S0.TOM(), HT, loc=(.22, 0, .16), rot=(0, .4, 0), radius1=.03, radius2=.005, depth=.22, vertices=16)
    keylight(1.2, (0, 2.6, 1.7))
    assert E and HS and ND

    def anim(t, lt, u):
        p = ease(seg(u, .10, .36))
        k = ease(seg(u, .36, .60))
        a = lerp(.26, 0, k) + .07 * math.sin(5 * t) * (1 - .6 * k)
        BM.rotation_euler = (0, a, 0)
        for q, G_ in zip((-1, 1), PN):
            G_.location = (q * 1.35 * math.cos(a), 5.95, 2.15 - .05 - q * 1.35 * math.sin(a) - 1.0)
            G_.rotation_euler = (0, .05 * math.sin(4 * t + q), 0)
        s = Vector((-.62, 4.9, 1.35))
        d = PN[0].location + Vector((.05, -.22, .0))
        SS.location = s.lerp(d, p) + Vector((0, 0, .35 * math.sin(PI * p)))
        sc = seg(u, .62, .70)
        bx = lerp(-.2, .10, sc)
        bu(T, t, lt, b, bx, 4.6, lerp(PI * .75, .05, ease(seg(u, .55, .68))), z=.02, look=(.4 * math.sin(3 * t), .4), wide=1.2, brow=.9, tilt=.10 * math.sin(3 * t) + .10 * sc, arms=(lerp(1.2, 2.75 + .15 * math.sin(12 * t), sc), lerp(2.2, 1.3, p)), blink=lt - 1.9)
        HT.location = (bx, 4.60, 1.52)
        HT.rotation_euler = (0, .10 * math.sin(3 * t), 5.5 * ease(seg(u, .66, .92)))
        dolly(u, (.85, .25, 1.55), (-.55, .55, 1.65), (.0, 5.6, 1.45), (.0, 5.6, 1.42), lerp(22, 24, u), (.05, -.05))
        return {}
    return anim


def s_neighbours(S, T):
    """A village fence: over it lean four neighbours with a hen; one swears yes, one shakes a head, the third points left, the fourth right; the shop behind them flickers in and out with every sentence; Ziad with a notebook writes and crosses out."""
    P.air("eve50", 1.35)
    SK = mapsky(24., 113, warm=True)
    country(seed=4)
    SH = Shop((.15, 8.4, 0), 1.05)
    SH.grow(1)
    for i in range(17):
        x = -3.6 + .45 * i
        hb(IVOR(), None, (x, 5.75, .42), (.09, .02, .42), bevel=.01)
        K.prim("cone", "fnc", IVOR(), None, loc=(x, 5.75, .90), radius1=.10, radius2=.005, depth=.12, vertices=4, rot=(0, 0, PI / 4))
    for h in (.28, .62):
        hb(IVOR(), None, (0, 5.79, h), (3.8, .015, .045), bevel=.005)
    fs = [folk(k, (x, 6.25, .18), 0, 1.) for k, x in (("mason", -1.55), ("lady", -.45), ("clerk2", .75), ("expert1", 1.95))]
    HE = K.empty("hen", (2.75, 5.75, .95))
    ball(COPP(1), HE, (0, 0, .16), (.20, .13, .15))
    hh_ = K.empty("hen", (-.15, 0, .34), HE)
    ball(COPP(1), hh_, (0, 0, 0), (.085, .075, .09))
    K.prim("cone", "hnb", MUST(), hh_, loc=(-.11, 0, -.01), rot=(0, -PI / 2, 0), radius1=.03, radius2=.004, depth=.08, vertices=16)
    for k in range(3):
        ball(S0.TOM(), hh_, (-.03 + .035 * k, 0, .095), (.022, .015, .03))
    ball(INK(), hh_, (-.05, -.068, .02), .014)
    z = ziad((0, 0, 0))
    NT = K.empty("nte", (0, 0, 0))
    hb(S0.TOM(), NT, (0, 0, -.01), (.13, .17, .012), bevel=.005)
    hb(IVOR(), NT, (0, 0, .008), (.12, .16, .008), bevel=0)
    PC = K.tube("pnc", [(0, 0, 0), (.04, -.03, .17)], .010, MUST(), None)
    keylight(1.2, (0, 2.6, 1.6))

    def anim(t, lt, u):
        SK(t)
        w = int(min(3.99, 4 * seg(u, .04, .94)))
        vis = (w == 0) or (w == 2 and math.sin(17 * t) > -.2) or (w == 3 and math.sin(23 * t) > .4)
        SH.E.location.z = 0 if vis else -9
        for i, f in enumerate(fs):
            on = float(i == w)
            s = math.sin(8 * t)
            ar = ((.30, -.40, .95), (-.30, -.40, .95))
            if i == 0 and on:
                ar = (hnd(1, 2.6), ar[1])
            if i == 2 and on:
                ar = (ar[0], hnd(-1, 1.6, -.2))
            if i == 3 and on:
                ar = (hnd(1, 1.6, -.2), ar[1])
            f.pose(t, ((-.7, .0, .3, -.5)[i] * (1 - on) if i != 3 else -.4, .1), .9 + .3 * on, .4 + .6 * on, .5 * s * on if i == 1 else .1 * math.sin(2 * t + i), -.10 * abs(s) * on if i != 1 else 0, .05 * math.sin(3 * t + i), .04, on * .5, blink=lt - .7 * i, a=ar[0], b=ar[1], bob=.03 * abs(s) * on)
        hh_.location = (-.15 - .04 * math.sin(6 * t), 0, .34)
        z.location = (-2.55, 4.75, 0)
        wr = math.sin(13 * t)
        zi(T, t, z, (.20 + .05 * wr, -.34, 1.16 + .02 * math.cos(11 * t), .1, .1), (-.10, -.36, 1.05, -.1, .1), 1, yaw=.62, pitch=.18 * (math.sin(2.2 * t) > 0), lean=.04, brows=.5 + .5 * (w == 1), blink=lt - 1.3)
        NT.location, NT.rotation_euler = (-2.44, 4.32, 1.12), (.7, 0, .1)
        PC.location = (-2.35 + .05 * wr, 4.36, 1.16 + .02 * math.cos(11 * t))
        dolly(u, (-1.2, .35, 1.25), (.75, .2, 1.45), (-.75, 5.9, 1.05), (.35, 5.9, 1.12), lerp(22, 21, u), (.04, -.04))
        return {}
    return anim


def s_spin(S, T):
    """Burghi's head really spins: round and round on its spring with the hat and the eyes, the parchment sky turns with it the other way; his body runs after it; at the end he pinches himself with his claw: bing."""
    P.air("map50", 1.25)
    SK = mapsky(24., 127)
    hb(PAP(), None, (0, 8, -.06), (9, 8, .05), bevel=0)
    RO = rose(None, (0, 6.2, .004), 1.9)
    b = owner()
    CH = Chair()
    ST = []
    for i in range(7):
        E = K.empty("sst", (0, 0, 0))
        T0.house((0, 0, 0), .24, i % 3, 0., 1., E) if i % 2 else palm(E, (0, 0, 0), .34, .1, i)
        ST.append((E, i))
    H_ = bpy.data.objects["b_head"]
    z = ziad((-1.85, 6.0, 0))
    keylight(1.2, (0, 2.6, 1.6))

    def anim(t, lt, u):
        SK(t)
        w = seg(u, .02, .10) * (1 - ease(seg(u, .50, .64)))
        RO.rotation_euler = (0, 0, -1.6 * ease(seg(u, 0, .7)) * PI)
        pn = seg(u, .72, .78)
        bu(T, t, lt, b, .25 + .18 * math.sin(3.5 * t) * w, 5.0 + .12 * math.cos(3.5 * t) * w, .5 * math.sin(3.5 * t) * w, z=.05 * w * abs(math.sin(9 * t)), look=(lerp(.5 * math.sin(9 * t), 0, pn), lerp(.3, .1, pn)), wide=1.35, brow=1.1, tilt=.16 * math.sin(5 * t) * w, arms=(lerp(1.7 + .4 * math.sin(9 * t) * w, 1.4, pn), lerp(1.7 - .4 * math.sin(9 * t) * w, .85, pn)), blink=lt - 2.4)
        H_.rotation_euler[2] += 2 * PI * 3 * ease(seg(u, .02, .64))
        for E, i in ST:
            a = 2 * PI * i / 7 + 4.2 * t
            E.location = (.25 + .72 * math.cos(a), 5.0 + .42 * math.sin(a), 1.72 + .06 * math.sin(3 * a)) if w > .15 else (0, 0, -9)
        CH.put((.95, 5.6, .02), .3, 1.1, .0)
        zi(T, t, z, (.46, -.30, 1.25 + .05 * math.sin(3 * t), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.55, pitch=.02, lean=.04, brows=.9, blink=lt - 1.2)
        dolly(u, (.75, .75, 1.95), (-.45, 1.15, 1.35), (-.05, 5.2, 1.12), (.0, 5.2, 1.10), lerp(23, 27, u), (.10, -.06))
        return {}
    return anim


def s_lunch(S, T):
    """The proof: on a folding table in the meadow lies Ziad's lunch box, open; a bite of flat bread is missing, a tomato, a boiled egg; behind the box Burghi chews with crumbs on his bow tie and freezes; Ziad lifts an empty wrapper with two fingers."""
    P.air("sea50", 1.3)
    SK = mapsky(24., 131)
    country(seed=6)
    hb(O.WOOD(0), None, (0, 5.2, .66), (1.25, .55, .03), bevel=.02)
    for q in (-1, 1):
        K.tube("tbl", [(q * 1.05, 4.85, 0), (q * .75, 5.5, .64)], .025, O.WOOD(1), None)
        K.tube("tbl", [(q * 1.05, 5.5, 0), (q * .75, 4.85, .64)], .025, O.WOOD(1), None)
    BX = K.empty("box", (.05, 5.15, .69))
    hb(PETR(), BX, (0, 0, .09), (.46, .27, .09), bevel=.02)
    hb(INK(), BX, (0, 0, .175), (.42, .23, .008), bevel=0)
    LI = K.empty("lid", (0, .27, .18), BX)
    LI.rotation_euler = (1.95, 0, 0)
    hb(PETR(), LI, (0, -.27, .02), (.46, .27, .025), bevel=.015)
    br = K.pbr("a_brd", (.62, .38, .14), .85, bump=.8, bscale=20)
    n = 40
    a = np.linspace(0, 2 * PI, n, endpoint=False)
    rr = np.where((a > .3) & (a < 1.7), .13 + .02 * np.abs(np.sin(9 * a)), .21)
    K.mesh("brd", np.concatenate([np.stack([rr * np.cos(a) - .14, rr * np.sin(a) - .02, 0 * a + h], -1) for h in (.19, .235)]), [tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], br, BX, smooth=False)
    ball(S0.TOM(), BX, (.18, -.10, .24), .075)
    hb(OLIV(), BX, (.18, -.10, .315), (.03, .03, .006), bevel=0)
    ball(IVOR(), BX, (.33, .06, .235), (.075, .06, .06))
    for k in range(3):
        ball(OLIV(), BX, (.10 + .07 * k, .13, .215), (.035, .026, .026))
    CB = [ball(br, None, (0, 0, -9), .012) for _ in range(12)]
    b = owner()
    z = ziad((-1.15, 5.35, 0))
    WR = K.mesh("wrp", np.zeros((36, 3)), OK.grid(6, 6), IVOR(), None)
    PC_ = ball(br, None, (0, 0, -9), (.07, .03, .06))
    keylight(1.2, (0, 2.6, 1.6))

    def anim(t, lt, u):
        SK(t)
        fz = seg(u, .44, .48)
        ch = math.sin(13 * t) * (1 - fz) * (u < .9)
        bu(T, t, lt, b, .95, 5.65, -.30, z=.04, look=(lerp(.2, -.9, fz) + 1.2 * seg(u, .72, .78), lerp(-.3, .3, fz)), wide=1.0 + .45 * fz, brow=.6 + .7 * fz, tilt=.05 * ch, nod=.06 * ch, arms=(1.2, lerp(1.9 + .1 * ch, 1.5, fz)), blink=lt - 1.1)
        PC_.location = (.62, 5.30, 1.08 + .02 * ch) if u < .60 else (0, 0, -9)
        for i, o in enumerate(CB):
            e = (.9 * t + i / 12) % 1
            o.location = (.88 + .12 * math.sin(5 * i), 5.38, 1.05 - .30 * e) if fz < .5 else (.80 + .035 * i, 5.42 - .02 * (i % 3), .70)
        li = ease(seg(u, .16, .34))
        zi(T, t, z, (lerp(.36, .40, li), -.34, lerp(.92, 1.46, li) + .02 * math.sin(4 * t), .1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.60 - .15 * math.sin(2 * t) * li, pitch=.10 - .06 * li, tilt=.06, lean=.05, brows=.4 + .6 * li, blink=lt - 1.6)
        g, h = np.meshgrid(np.linspace(-1, 1, 6), np.linspace(0, 1, 6))
        A.put(WR, np.stack([-1.15 + lerp(.36, .42, li) + .16 * g * (.35 + .65 * h), 4.92 + .03 * np.sin(5 * g + 4 * t) + .02 * h, lerp(.95, 1.46, li) - .34 * h + .02 * np.sin(6 * h + 3 * t)], -1).reshape(-1, 3))
        dolly(u, (-.55, .95, 1.65), (.55, 1.25, 1.35), (-.05, 5.2, 1.08), (.0, 5.2, 1.05), lerp(25, 28, u), (-.05, .04))
        return {}
    return anim


def s_trapped(S, T):
    """Night at sea: his dream island lies on the plate of the giant mouse trap; Burghi tiptoes over the spring towards it with the chair, holds the deed before him like a shield; the steel bar trembles above; a gull lands on it: he freezes."""
    P.air("nite50", 1.4)
    stars(200, 53, (18, 32))
    Se = Sea(.4, (1.4, 20), (-12, 12))
    TR = K.empty("trp", (.35, 6.2, .10))
    hb(O.WOOD(0), TR, (0, 0, 0), (2.1, 1.05, .09), bevel=.03)
    K.tube("tsp", [(-.25 + .06 * math.sin(k * 1.1), -.85 + 1.7 * k / 80, .22 + .09 * math.cos(k * 1.1)) for k in range(81)], .022, BRAS(), TR)
    BR = K.empty("tbr", (-.25, 0, .22), TR)
    K.tube("tbr", [(0, -.85, 0), (1.75, -.85, 0), (1.75, .85, 0), (0, .85, 0)], .038, STEEL(), BR)
    hb(BRAS(), TR, (.95, 0, .13), (.62, .60, .025), bevel=.01)
    I_ = isle(TR, (.95, 0, .16), .55, 2, True)
    G_ = K.empty("gul", (0, 0, 0))
    ball(IVOR(), G_, (0, 0, .09), (.16, .10, .09))
    gh = K.empty("gul", (.13, 0, .20), G_)
    ball(IVOR(), gh, (0, 0, 0), .070)
    K.prim("cone", "glb", MUST(), gh, loc=(.10, 0, -.01), rot=(0, PI / 2, 0), radius1=.024, radius2=.004, depth=.09, vertices=20)
    ball(INK(), gh, (.03, -.062, .02), .013)
    WG = [K.mesh("gwg", np.array([(-.08, 0, .10), (.10, 0, .12), (.02, q * .42, .22), (-.08, q * .38, .20)]), [(0, 1, 2, 3)], IVOR(), G_, smooth=False) for q in (-1, 1)]
    b = owner()
    CH = Chair()
    D = deed(None, (0, 0, 0), .8)
    L_ = K.light("SPOT", (1.2, 5.2, 4.4), 420, (1, .86, .58), .2)
    L_.rotation_euler = (Vector((1.2, 6.2, .3)) - Vector((1.2, 5.2, 4.4))).to_track_quat("-Z", "Y").to_euler()
    keylight(1.0, (0, 2.6, 1.6))
    assert I_ and WG

    def anim(t, lt, u):
        Se.put(t)
        Se.o.location.z = -.22
        TR.rotation_euler = (.015 * math.sin(1.3 * t), .02 * math.sin(1.6 * t), 0)
        BR.rotation_euler = (0, -PI * .62 + .02 * math.sin(25 * t) * seg(u, .3, .5), 0)
        k = seg(u, .02, .56)
        st = 4 * k
        x = lerp(-1.95, -.75, (int(st) + ease(st % 1)) / 4 if k < 1 else 1)
        fz = seg(u, .66, .70)
        bu(T, t, lt, b, x, 5.55, .75 - .45 * fz, z=.20 + .09 * abs(math.sin(PI * st)) * (k < 1), look=(lerp(.8, .5, fz), lerp(-.3, .95, fz)), wide=1.1 + .4 * fz, brow=.6 + .7 * fz, tilt=.10 * math.sin(PI * st), arms=(1.75, 1.4), blink=lt - 1.5 if fz < .5 else 9)
        CH.put((x - .42, 5.75, .98), PI / 2, .95, .85, (0, -PI / 2 - .15))
        D.location, D.rotation_euler = (x + .46, 5.25, 1.12 + .03 * math.sin(20 * t) * fz), (0, .05 * math.sin(3 * t), .55)
        l_ = ease(seg(u, .50, .68))
        tip = Vector((.35 - .25 + 1.75 * math.cos(PI * .62), 6.2, .10 + .22 + 1.75 * math.sin(PI * .62)))
        G_.location = Vector((3.2, 6.0, 3.6)).lerp(tip, l_)
        G_.rotation_euler = (0, 0, PI * (1 - seg(l_, .98, 1)) * 0 + PI)
        for q, o in zip((-1, 1), WG):
            o.rotation_euler = (q * (.6 * math.sin(12 * t) if l_ < 1 else -.9), 0, 0)
        gh.rotation_euler = (0, 0, .5 * math.sin(4 * t) * (l_ >= 1))
        dolly(u, (-.95, .4, 1.25), (.65, .65, 1.75), (-.35, 5.9, 1.15), (.25, 5.9, 1.25), lerp(23, 24, u), (.05, -.05))
        return {}
    return anim


def s_trust(S, T):
    """Night watch: a ship as tall as the picture feels its way between black rocks; its captain has only the chart, over which a small brass lamp swings; Ziad puts a finger on it: the drawn rocks light up on the paper, and at the same moment outside the window."""
    P.air("nite50", 1.5)
    stars(240, 59, (20, 34))
    Se = Sea(.9, (7.6, 24), (-16, 16))
    r = random.Random(33)
    RK = []
    for i in range(9):
        x, y = -6 + 1.5 * i + r.uniform(-.3, .3), r.uniform(10.5, 14)
        h = r.uniform(.9, 2.3)
        m = K.pbr("a_rk%d" % i, (.050, .055, .036), .9, bump=1.5, bscale=5, emit=(1, .66, .24), es=.0)
        K.prim("cone", "rck", m, None, loc=(x, y, h / 2 - .35), radius1=.75, radius2=.12, depth=h, vertices=7, rot=(r.uniform(-.1, .1), r.uniform(-.1, .1), r.random()))
        RK.append((m, x, i))
    hb(O.WOOD(0), None, (0, 4.2, -.06), (6, 2.5, .05), bevel=0)
    # the bridge: a frame of wood round the picture, a table with the chart
    for q in (-1, 1):
        hb(O.WOOD(1), None, (q * 3.1, 6.6, 1.9), (.12, .12, 2.1), bevel=.02)
        hb(O.WOOD(1), None, (q * 1.05, 6.6, 1.9), (.05, .06, 2.1), bevel=.01)
    hb(O.WOOD(1), None, (0, 6.6, .55), (3.2, .10, .40), bevel=.02)
    hb(O.WOOD(1), None, (0, 6.6, 3.35), (3.2, .10, .20), bevel=.02)
    hb(O.WOOD(1), None, (0, 5.35, .80), (1.45, .62, .05), bevel=.02)
    CT = K.empty("ctb", (0, 5.30, .86))
    CT.rotation_euler = (.16, 0, 0)
    hb(PAP(), CT, (0, 0, 0), (1.15, .52, .006), bevel=0)
    hb(CHRT(), CT, (0, 0, .004), (1.08, .46, .006), bevel=0)
    PK = []
    for i in range(9):
        m = glow("a_pk%d" % i, (1, .66, .24), .1)
        x, y = -.95 + .24 * i, .12 + .10 * math.sin(3 * i)
        K.prim("cone", "pck", m, CT, loc=(x, y, .04), radius1=.05, radius2=.008, depth=.07, vertices=7)
        PK.append((m, x))
    SH = K.tube("shw", [(-.9 + .1 * k, -.22 + .03 * math.sin(.8 * k), .014) for k in range(19)], .008, S0.TOM(), CT)
    LP = K.empty("lmp", (.15, 5.3, 3.1))
    cyl(INK(), LP, (0, 0, -.55), .008, 1.1)
    K.prim("cone", "lps", BRAS(), LP, loc=(0, 0, -1.14), radius1=.17, radius2=.03, depth=.15, vertices=40)
    ball(glow("a_lm5", (1, .80, .44), 2.6), LP, (0, 0, -1.22), .05)
    PL_ = K.light("POINT", (0, 0, -1.35), 40, (1, .80, .46), .06)
    PL_.parent = LP
    f = folk("mason", (1.05, 6.05, 0), -.3, 1.06)
    cyl(PETR(), f.H, (0, .02, .34), .25, .10, n=50)
    hb(INK(), f.H, (0, -.22, .30), (.16, .10, .012), bevel=.01)
    z = ziad((-.95, 5.95, 0))
    keylight(.95, (0, 2.6, 1.7))
    assert SH

    def anim(t, lt, u):
        Se.put(t)
        Se.o.location.z = -.35 + .10 * math.sin(1.1 * t)
        LP.rotation_euler = (.06 * math.sin(1.7 * t), .22 * math.sin(1.4 * t), 0)
        k = seg(u, .22, .80)
        for m, x, i in RK:
            on = seg(k, .10 * i, .10 * i + .12)
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .16 * on * math.exp(-1.2 * max(0, k - .10 * i)) + .05 * on
        for i, (m, x) in enumerate(PK):
            on = seg(k, .10 * i, .10 * i + .12)
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.5 * on + .06
        px = lerp(-.95, .97, k)
        zi(T, t, z, (max(-.1, min(.62, px + .95)), -.52, 1.0, .1, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.1, .5, k), pitch=.22, lean=.16, brows=.6, blink=lt - 1.4)
        f.pose(t, (-.5, lerp(-.7, .4, seg(u, .6, .7))), 1., .5, .15 * math.sin(1.3 * t), .16 * (1 - seg(u, .6, .7)), 0, .08, blink=lt - 2., a=(.32, -.45, 1.0), b=(-.34, -.45, 1.0))
        dolly(u, (.95, .9, 1.75), (-.55, 1.15, 2.05), (.05, 6.0, 1.25), (.0, 6.6, 1.35), lerp(23, 24, u), (-.06, .06))
        return {}
    return anim
