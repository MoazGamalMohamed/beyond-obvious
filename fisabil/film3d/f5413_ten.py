"""FILM 54, scene 13: ten pieces

Lines: 0 Z we still have to see the recipe inside his body! | 1 B every dress has a pattern, and every animal a recipe! | 2 Z and we have two pieces that decide: a boy or a girl! | 3 B two pieces, that is very easy! | 4 Z but our customer has ten whole pieces! | 5 B ten?! that is no dress, that is a tent! | 6 Z and some of them resemble what the birds have! | 7 B so he is a bird! I knew it! | 8 Z no, Burghi! his story is older than that!"""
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
    import club as CB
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
    from taxi import CANV, LAVA, MUST, PETR, clouds, stars
    from iceship import parcel
    import atlas as M0
    import lostprop as L0
    import firehole as B0
    from firehole import RED
    import skymeat as M3
    import tailor as M4
    from skymeat import Puff, cloud, doctor, meadow, postman, prof, tree
    from tailor import FC, FELT, FUR, PAPER, THR, Beaver, Duck, Hen, Mach, Moth, Otter, Plat, Sciss, Viper, baby, bench, burghi, button, cushion, egg, flow, moon, needle, patch, pin, ribbon, shop, shrimp, spool, stitches, thimble, threadriver, ziad
    import milky as Y0
    from atlas import coast, palm
    from lostprop import carton, crate, dbell, hammer, person
    from milky import room, BRAS, IVOR, OLIV, STEEL
    from circus import DROP, GLASS, tophat
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi


def hnd(q, a, y=-.16):
    """Where a person's hand is when the arm is lifted by a (0 hangs down, PI / 2 straight out, PI up); q = +1 screen right, -1 left."""
    return (q * (.26 + .32 * math.sin(a)), y, .80 - .38 * math.cos(a))
SOURCES = [(2, 2, "The Nature Conservancy"), (4, 4, "The Nature Conservancy"), (6, 6, "The Nature Conservancy")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_lantern)), dict(t0=w(1) - .3, f=live(s_patterns)), dict(t0=w(2) - .3, f=live(s_two)), dict(t0=w(3) - .3, f=live(s_easy)),
            dict(t0=w(4) - .3, f=live(s_ten)), dict(t0=w(5) - .3, f=live(s_tent)), dict(t0=w(6) - .3, f=live(s_match)), dict(t0=w(7) - .3, f=live(s_bird)),
            dict(t0=w(8) - .3, f=live(s_unroll))]


def _piece(par=None, i=0, s=1.):
    """One piece of the recipe as a tailor would see it: a rolled band of felt with stripes, tied in the middle with thread like a bow; about .5 high, faces -y."""
    E = K.empty("pce", (0, 0, 0), par)
    E.scale = (s,) * 3
    m, n = FELT(i), FELT(i + 3)
    for q in (-1, 1):
        K.tube("pce", [(q * .115, 0, .25), (q * .085, 0, .13), (q * .038, 0, .0), (q * .085, 0, -.13), (q * .115, 0, -.25)], .058, m, E, [.9, 1.05, .7, 1.05, .9])
        for z_ in (-.25, .25):
            ball(m, E, (q * .117, 0, z_), (.052, .052, .045))
        for z_ in (-.18, -.11, .11, .19):
            ring(n, E, (q * (.050 + .27 * abs(z_)), 0, z_), .058, .011, (0, 0, 0))
    ring(THR(1), E, (0, 0, .012), .070, .018)
    ring(THR(1), E, (0, 0, -.016), .070, .018)
    return E


def s_lantern(S, T):
    """The room is dark; a cloth is stretched, behind it burns a lamp; the platypus goes behind it: his shadow, bill, tail; and in his belly a knot of thread begins to glow; Ziad puts a hook into the cloth and pulls: out comes a glowing thread, longer and longer, round his arm."""
    P.air("nite54", 1.7)
    shop(2, 9.4, 131)
    sc = glow("h_scr", (.98, .74, .36), .80)
    hb(sc, None, (.45, 6.6, 1.35), (1.75, .015, 1.05), bevel=0)
    for q in (-1, 1):
        cyl(O.WOOD(1), None, (.45 + q * 1.80, 6.6, 1.25), .05, 2.5)
        ball(BRAS(), None, (.45 + q * 1.80, 6.6, 2.55), (.075,) * 3)
    hb(O.WOOD(1), None, (.45, 6.6, 2.44), (1.85, .06, .05), bevel=.01)
    sh = K.pbr("h_shd", (.075, .050, .018), 1.)
    X = K.empty("shp", (0, 0, 0))
    for x, z_, a, c in ((0, 0, .62, .27), (-.10, .02, .50, .30), (.62, .0, .30, .11), (.88, .01, .24, .10), (-.66, .10, .24, .19), (-.92, .05, .22, .055), (-1.02, .04, .17, .05)):
        ball(sh, X, (x, 0, z_), (a, .006, c))
    FT = [ball(sh, X, (x, 0, -.27), (.12, .006, .05)) for x in (-.40, -.30, .34, .44)]
    KN = [K.tube("knt", [(.24 * math.sin(3 * a + k) * math.cos(a), -.02 - .004 * k, .13 * math.sin(2 * a + 1.3 * k)) for a in np.linspace(0, 2 * PI, 40)], .014, glow("h_knt", (1, .36, .08), 1.1), X) for k in range(3)]
    TD = K.tube("trd", [(0, 0, .1 * i) for i in range(30)], .014, glow("h_knt", (1, .36, .08), 1.1), None)
    z = ziad()
    b, TH = burghi()
    keylight(.9, (0, 1.6, 1.7))

    def anim(t, lt, u):
        g = ease(seg(u, .02, .30))
        X.location = (lerp(2.9, .55, g), 6.575, 1.20 + .02 * math.sin(3 * t) + .02 * abs(math.sin(8 * t)) * (0 < g < 1))
        for i, o in enumerate(FT):
            o.location.x = (-.40, -.30, .34, .44)[i] + .07 * math.sin(9 * t + PI * (i % 2)) * (0 < g < 1)
        k = seg(u, .34, .46)
        for i, o in enumerate(KN):
            s = k * (1 + .08 * math.sin(5 * t + i)) * (1 - .30 * seg(u, .55, 1)) + 1e-4
            o.scale = (s, 1, s)
            o.rotation_euler = (0, .5 * math.sin(.9 * t + 2 * i), 0)
        pl = seg(u, .52, 1.)
        z.location = (-1.28, 5.55, 0)
        a_ = 3.2 * t
        hk = Vector((lerp(-.32, -.36, pl) + .10 * math.cos(a_) * (pl > 0), -.50, 1.18 + .10 * math.sin(a_) * (pl > 0)))
        zi(T, t, z, (.44, -.50, 1.22, -.4, .2), (hk.x, hk.y, hk.z, -.6, .3), 1, yaw=.35 + .1 * math.sin(1.7 * t), pitch=.04, brows=.8, blink=lt - 2.7)
        h1 = z.matrix_basis @ Vector((.46, -.52, 1.25))
        if pl > 0:
            s0 = Vector((X.location.x, 6.55, X.location.z))
            P_ = [s0.lerp(h1, min(1, i / 9)) + Vector((0, 0, -.10 * math.sin(PI * min(1, i / 9)))) for i in range(10)]
            n = 20
            for i in range(n):
                a = 2 * PI * i / 7 * min(1, pl * 1.6)
                f = i / (n - 1)
                P_.append(h1 + Vector((-.06 - .34 * min(1, pl * 1.6) * f, .10 * math.sin(a), .02 + .10 * (math.cos(a) - 1) - .12 * f)))
            A.pts(TD, P_)
        else:
            A.pts(TD, [Vector((0, 0, -30 - .01 * i)) for i in range(30)])
        bu(T, t, lt, b, 2.35, 5.05, -.65, z=.02, look=(-.8, .1), wide=1.1 + .4 * (u > .36), brow=.7, tilt=.05 * math.sin(3 * t), arms=(1.6, 1.5), blink=lt - 3.1)
        dolly(ease(u), (.95, .85, 1.45), (-.35, 1.05, 1.35), (.45, 6, 1.25), (.10, 6, 1.18), lerp(23, 25, u), (.05, -.05))
        return {}
    return anim


def s_patterns(S, T):
    """The machine of recipes: Burghi feeds a paper pattern of a coat in the front, at the back a coat jumps on a hanger; a pattern of a duck: out waddles a duck; a pattern of a hen: a hen."""
    P.air("shop54", 1.8)
    shop(3, 8.9, 132)
    h = bench(.15, 5.9, .85, .5, .72, 5)
    M_ = Mach()
    b, TH = burghi()
    PP = []
    for i in range(3):
        e = K.empty("pat", (0, 0, -30))
        if i == 0:
            v = [(-.10, 0, .24), (.10, 0, .24), (.30, 0, .10), (.24, 0, .0), (.15, 0, .05), (.16, 0, -.30), (-.16, 0, -.30), (-.15, 0, .05), (-.24, 0, .0), (-.30, 0, .10)]
        elif i == 1:
            v = [(-.30, 0, .16), (-.17, 0, .22), (-.10, 0, .10), (.12, 0, .06), (.28, 0, .14), (.20, 0, -.14), (-.05, 0, -.20), (-.17, 0, -.06), (-.18, 0, .10)]
        else:
            v = [(-.24, 0, .12), (-.12, 0, .22), (-.04, 0, .05), (.10, 0, .02), (.22, 0, .24), (.28, 0, .0), (.12, 0, -.20), (-.10, 0, -.18), (-.18, 0, -.0)]
        K.mesh("pat", v, [tuple(range(len(v)))], PAPER(), e, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .008
        stitches([[(x * .85, -.008, z_ * .85) for x, _, z_ in v + v[:1]]], THR(0), .05, .035, .010, .006, e)
        PP.append(e)
    CT = K.empty("cot", (0, 0, 0))
    v = [(-.14, 0, .34), (.14, 0, .34), (.42, 0, .14), (.34, 0, .0), (.21, 0, .07), (.23, 0, -.42), (-.23, 0, -.42), (-.21, 0, .07), (-.34, 0, .0), (-.42, 0, .14)]
    K.mesh("cot", v, [tuple(range(10))], FELT(0), CT, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .10
    for i in range(3):
        button(CT, (0, -.065, .15 - .17 * i), .035, 1)
    K.tube("hgr", [(-.16, 0, .32), (0, 0, .42), (.16, 0, .32)], .014, BRAS(), CT)
    K.tube("hgr", [(0, 0, .42), (0, 0, .50), (.05, 0, .54), (.03, 0, .59)], .012, BRAS(), CT)
    d, hn = Duck(), Hen()
    PF = [Puff(8, (.44, .38, .26), .3, 132 + i) for i in range(3)]
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        M_.put(t, (.15, 5.7, h), .0, 1.35, 1.6)
        M_.E.rotation_euler = (0, .02 * math.sin(40 * t), 0)
        BG = (.06, .36, .62)
        f_ = 0
        for i, e in enumerate(PP):
            q = seg(u, BG[i], BG[i] + .13)
            f_ = max(f_, math.sin(PI * q))
            s, g = Vector((-1.15, 4.95, 1.35)), Vector((-.32, 5.30, h + .30))
            e.location = s.lerp(g, ease(min(1, q * 1.4))) if 0 < q < 1 else (0, 0, -30)
            k = max(.05, 1 - max(0, q - .6) * 2.4)
            e.scale = (k, 1, k)
            e.rotation_euler = (0, .5 * q, 0)
            PF[i].put(seg(u, BG[i] + .12, BG[i] + .30), (1.05, 5.5, h + .25), .4)
        o = [seg(u, a + .12, a + .24) for a in BG]
        c = [Vector((.80, 5.5, h + .1)).lerp(Vector(g), ease(q)) + Vector((0, 0, .8 * math.sin(PI * q))) for g, q in zip(((1.55, 6.6, 1.80), (1.45, 4.9, .02), (2.20, 5.15, .02)), o)]
        CT.location = c[0] + Vector((0, 0, .02 * math.sin(4 * t))) if o[0] > 0 else (0, 0, -30)
        k = max(.05, min(1, o[0] * 1.5))
        CT.scale, CT.rotation_euler = (k, k, k), (0, .10 * math.sin(3 * t), 0)
        d.put(t, c[1] if o[1] > 0 else (0, 0, -30), -.6 + 6.28 * o[1] * (o[1] < 1), 1.35 * max(.1, min(1, o[1] * 1.6)), (-.4, .2), 1.0, lt - 3.8, -.5, jaw=.5 * max(0, math.sin(6 * t)), flap=1.0 * (o[1] < 1))
        hn.put(t, c[2] if o[2] > 0 else (0, 0, -30), -.5 + 6.28 * o[2] * (o[2] < 1), 1.35 * max(.1, min(1, o[2] * 1.6)), (-.4, .2), 1.0, lt - 9, .3, flap=1.0 * (o[2] < 1), yaw=.3 * math.sin(3 * t))
        bu(T, t, lt, b, -1.55, 5.35, .7, z=.02, look=(.8, .0), wide=1.2, brow=.6, tilt=.07 * math.sin(5 * t), arms=(1.6, 1.75 + .3 * f_), blink=lt - 3.0)
        dolly(ease(u), (-.75, 1.05, 1.35), (.75, 1.15, 1.55), (-.35, 6, 1.12), (.45, 6, 1.15), lerp(24, 23, u), (-.05, .05))
        return {}
    return anim


def s_two(S, T):
    """Ziad on the counter like a magician: in each hand one piece of the recipe; he lets them turn on a thread; two small doors in the wall of drawers open: behind one a boy, behind the other a girl, both of felt, with a button for a nose; they wave."""
    P.air("eve54", 1.6)
    shop(2, 8.6, 133)
    h = bench(.10, 5.6, 1.1, .5, .70, 2)
    A_, B_ = _piece(None, 0, 1.0), _piece(None, 2, .92)
    z = ziad()
    DO = []
    for q in (-1, 1):
        x = .10 + q * 1.55
        hb(O.WOOD(2), None, (x, 7.9, 1.55), (.58, .10, .75), bevel=.03)
        hb(FELT((1, 3)[q > 0]), None, (x, 7.79, 1.55), (.48, .02, .65), bevel=0)
        e = K.empty("dor", (x + q * .48, 7.74, 1.55))
        hb(O.WOOD(1), e, (-q * .48, 0, 0), (.47, .03, .64), bevel=.015)
        ball(BRAS(), e, (-q * .86, -.06, 0), (.045,) * 3)
        F_ = K.empty("dol", (x, 7.55, 1.02))
        sk = FELT(5)
        ball(sk, F_, (0, 0, .78), (.20, .16, .20))
        for a in (-1, 1):
            ball(INK(), F_, (a * .075, -.150, .81), (.022, .012, .026))
            K.tube("arm", [(a * .13, 0, .48), (a * .27, -.05, .44), (a * .33, -.08, .56 if a == q else .34)], .045, sk, F_)
        K.tube("smi", [(-.06, -.155, .72), (0, -.165, .70), (.06, -.155, .72)], .009, INK(), F_)
        button(F_, (0, -.165, .765), .024, 0)
        if q < 0:
            ball(FELT(2), F_, (0, 0, .36), (.17, .12, .22))
            for a in (-1, 1):
                cyl(FELT(6), F_, (a * .075, 0, .10), .05, .22)
            for i in range(7):
                ball(THR(5), F_, (-.12 + .04 * i, .0, .96), (.04, .10, .05), (0, -.6 + .2 * i, 0))
        else:
            V.lathe("skt", [(.24, .02), (.22, .10), (.13, .42), (.10, .52), (0, .54)], FELT(0), F_, n=40)
            for a in (-1, 1):
                K.tube("brd", [(a * .16, .02, .90), (a * .27, 0, .78), (a * .28, -.02, .58)], .048, THR(5), F_, [1.1, 1, .7])
                ball(FELT(1), F_, (a * .28, -.02, .60), (.05, .04, .03))
            ball(THR(5), F_, (0, .04, .88), (.205, .17, .14))
        DO.append((q, e, F_))
    TD = [K.tube("trd", [(0, 0, .1 * i) for i in range(5)], .007, THR(4), None) for _ in (0, 1)]
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        z.location = (.10, 6.35, .0)
        r = ease(seg(u, .06, .26))
        zi(T, t, z, (lerp(.30, .56, r), lerp(-.19, -.42, r), lerp(.98, 1.58, r), lerp(1.05, -.6, r), .3), (lerp(-.30, -.56, r), lerp(-.19, -.42, r), lerp(.98, 1.58, r), lerp(1.05, -.6, r), .3), 1, yaw=.5 * math.sin(1.9 * t), pitch=.0, brows=.7, blink=lt - 2.6)
        for q, e, td in ((-1, A_, TD[0]), (1, B_, TD[1])):
            hd = Vector((.10 + q * .58, 5.90, lerp(1.0, 1.55, r)))
            sw = .10 * math.sin(2.8 * t + q)
            e.location = hd + Vector((sw, 0, -.50))
            e.rotation_euler = (0, -sw * .6, 1.6 * t * q)
            A.pts(td, [hd.lerp(Vector(e.location) + Vector((0, 0, .22)), i / 4) for i in range(5)])
        for q, e, F_ in DO:
            o = ease(seg(u, (.38, .58)[q > 0], (.50, .70)[q > 0]))
            e.rotation_euler = (0, 0, q * 1.9 * o)
            F_.location.y = 7.70 - .32 * ease(seg(u, (.42, .62)[q > 0], (.54, .74)[q > 0]))
            F_.rotation_euler = (0, .10 * math.sin(6 * t + q) * o, 0)
            F_.location.z = 1.02 if o > .02 else -30
        dolly(ease(u), (-.45, .95, 1.55), (.45, 1.35, 1.55), (.05, 6, 1.32), (.12, 6, 1.38), lerp(25, 24, u), (.05, -.05))
        return {}
    return anim


def s_easy(S, T):
    """Burghi juggles the two pieces with one hand, whistles, rolls on a tightrope of thread between two spools over the shop; far too sure of himself."""
    P.air("day54", 1.8)
    h = patch(-.05, 134, amp=.42, flat=10)
    button(None, (-3.8, 24, 6.2), 1.15, 1)
    for q in (-1, 1):
        for i in range(2):
            spool(None, (q * 2.45, 6.0, .98 * i), 1., (0, 2)[i])
    RP = K.tube("rop", [(0, 0, .1 * i) for i in range(21)], .022, THR(4), None)
    A_, B_ = _piece(None, 0, .85), _piece(None, 2, .80)
    b, TH = burghi()
    UM = K.empty("umb", (0, 0, 0))
    n = 8
    for i in range(n):
        a0, a1 = 2 * PI * i / n, 2 * PI * (i + 1) / n
        v = []
        for r_ in (0., .18, .34, .44):
            for a in (a0, (a0 + a1) / 2, a1):
                v.append((r_ * math.cos(a), r_ * math.sin(a), .62 - .55 * r_ * r_ * 1.4))
        K.mesh("umb", v, OK.grid(3, 4), FELT((1, 0)[i % 2]), UM).modifiers.new("s", "SOLIDIFY").thickness = .012
    cyl(O.WOOD(0), UM, (0, 0, .28), .014, .72, n=12)
    d = Duck()
    NT = [(K.tube("nte", [(0, 0, 0), (0, 0, .18), (.08, 0, .15)], .012, BRAS(), None), ball(BRAS(), None, (0, 0, -30), (.035, .02, .028)), i) for i in range(4)]
    keylight(1.5, (0, 1.6, 1.9))

    def anim(t, lt, u):
        g = seg(u, .0, 1.)
        x = lerp(-1.75, 1.45, ease(g)) + .08 * math.sin(3 * t)
        y = 6.0
        zr = lambda a: 1.98 - .16 * math.cos(a / 2.45 * PI / 2) - .22 * math.exp(-((a - x) / .7) ** 2)
        A.pts(RP, [Vector((-2.45 + .245 * i, y, zr(-2.45 + .245 * i))) for i in range(21)])
        ti = .16 * math.sin(3.4 * t)
        bu(T, t, lt, b, x, y, .25, z=zr(x) - .01, look=(.3 * math.sin(3 * t), .6), wide=.75, brow=-.3, tilt=ti, arms=(1.9 + .35 * abs(math.sin(5.2 * t)), 2.2), blink=lt - 2.1)
        c = Vector((x - .62, y - .35, zr(x) + 1.15))
        for k, e in enumerate((A_, B_)):
            q = (1.66 * t + k * .5) % 1
            e.location = c + Vector((-.17 * math.cos(2 * PI * q), 0, 1.15 * 4 * q * (1 - q) * .8))
            e.rotation_euler = (0, 2 * PI * q, .3)
        UM.location = Vector((x + .60, y - .33, zr(x) + 1.12))
        UM.rotation_euler = (.1, -ti * 1.4 + .15, .5 * t)
        for o, bl, i in NT:
            q = (.5 * t + i / 4) % 1
            p_ = Vector((x + .15 + .35 * q + .1 * math.sin(6 * q + i), y - .45, zr(x) + 1.55 + .75 * q))
            o.location, bl.location = p_, p_ + Vector((-.03, 0, 0))
        d.put(t, (.95, 4.75, .02), .35, 1.25, (-.3 + .8 * ease(g), .9), 1.0, lt - 2.9, .6, jaw=.5 * (u > .6), nod=-.3, yaw=-.2 + .5 * g)
        dolly(ease(u), (-.55, .55, 1.05), (.55, .95, 1.75), (-.55, 6, 2.05), (.45, 6, 2.15), lerp(22, 24, u), (-.06, .05))
        return {}
    return anim


def s_ten(S, T):
    """A washing line right through the shop: Ziad hangs up piece by piece, with pegs: one, two, three... ten; each a different colour; they hold hands like a chain; the line bends down under the weight to the floor; the platypus bows below like an artist after the show."""
    P.air("shop54", 1.8)
    shop(5, 8.8, 135)
    for q in (-1, 1):
        cyl(O.WOOD(1), None, (.05 + q * 2.75, 6.4, 1.25), .05, 2.5)
        ball(BRAS(), None, (.05 + q * 2.75, 6.4, 2.55), (.08,) * 3)
    LN = K.tube("lin", [(0, 0, .1 * i) for i in range(23)], .012, THR(4), None)
    PC, PG = [], []
    for i in range(10):
        PC.append(_piece(None, (0, 2, 1, 6, 7, 3, 5, 0, 2, 1)[i], 1.0 - .035 * i))
        PG.append(hb(O.WOOD(0), None, (0, 0, -30), (.018, .03, .055), bevel=.006))
    z = ziad()
    p = Plat()
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        n_ = 10 * seg(u, .05, .68)
        sg = .10 + .50 * ease(seg(u, .05, .70)) + .03 * math.sin(5 * t)

        def ln(x):
            a = (x - .05) / 2.75
            return 2.42 - sg * (1 - a * a)
        A.pts(LN, [Vector((-2.70 + .25 * i, 6.4, ln(-2.70 + .25 * i))) for i in range(23)])
        for i, (e, g) in enumerate(zip(PC, PG)):
            x = -2.15 + .49 * i
            q = min(1, max(0, n_ - i))
            hx = Vector((x, 6.4, ln(x) - .30))
            if q <= 0:
                e.location = g.location = (0, 0, -30)
                continue
            e.location = Vector((x + .15, 5.6, .95)).lerp(hx, ease(q))
            e.rotation_euler = (0, .16 * math.sin(4 * t + .8 * i) + .5 * (1 - q), .25 * math.sin(2 * t + i))
            g.location = (x, 6.37, ln(x)) if q == 1 else (0, 0, -30)
        k = min(9.4, n_)
        zx = lerp(-2.35, 2.15, k / 9.4)
        st = abs(math.sin(8 * t)) * (0 < n_ < 10)
        z.location = (zx + .1, 5.75 - .35 * (u > .72) * ease(seg(u, .72, .8)), .02 * st)
        up = .5 + .5 * math.sin(2 * PI * n_ - PI / 2) if n_ < 10 else 0
        sh = ease(seg(u, .72, .80))
        zi(T, t, z, (lerp(.24, .30, sh), lerp(-.10 + .2 * up, -.19, sh), lerp(1.25 + .55 * up, .98, sh), lerp(-1.4, 1.05, sh), .3), (lerp(-.20, -.52, sh), lerp(-.10 + .2 * up, -.36, sh), lerp(1.25 + .55 * up, 1.18, sh), lerp(-1.4, -.3, sh), .3), 1, yaw=(.2 if n_ < 10 else -.45), pitch=-.12 * (n_ < 10), brows=.7, blink=lt - 2.8)
        bw = ease(seg(u, .74, .82)) * (1 - ease(seg(u, .92, .98)))
        p.put(t, (-.35, 4.85, .02), .15 * math.sin(1.4 * t), 1.65, (0, .3), .9, lt - 3.4, .5, tail=.5, pitch=-.75 + .70 * bw, nod=.45)
        dolly(ease(u), (-1.25, 1.15, 1.35), (.65, .75, 1.35), (-1.05, 6, 1.38), (.15, 6, 1.28), lerp(26, 21, ease(seg(u, 0, .8))), (-.05, .05))
        return {}
    return anim


def s_tent(S, T):
    """Burghi has sewn: a gigantic tent of patches rises in front of the hills on a pin as a pole; flags, a button as a window; he pulls the entrance open proudly; the tent sighs, sinks down on him; a bump wanders around under the cloth; the thimble looks out at the top."""
    P.air("day54", 1.9)
    h = patch(-.05, 136, amp=.45, flat=11)
    tree((5.2, 13, 0), 1.6, 2)
    n, m = 49, 15
    A2, R2 = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    TT = []
    for k in range(6):
        f = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1) if (i // 4 + j // 3) % 6 == k]
        o = K.mesh("tnt", np.zeros((n * m, 3)), f, FELT((0, 1, 2, 4, 6, 7)[k]), None)
        o.modifiers.new("s", "SOLIDIFY").thickness = .03
        TT.append(o)
    PO = pin(None, (.35, 6.8, 0), 0, (0, 0, 0), 16.)
    FL = [K.mesh("flg", [(0, 0, 0), (.34, 0, -.10), (0, 0, -.22)], [(0, 1, 2)], FELT((0, 1, 2)[i % 3]), None, smooth=False) for i in range(6)]
    for o in FL:
        o.modifiers.new("s", "SOLIDIFY").thickness = .015
    b, TH = burghi()
    PF = Puff(18, (.42, .38, .22), .5, 136)
    keylight(1.5, (0, 1.6, 1.9))

    def anim(t, lt, u):
        up = ease(seg(u, .0, .26))
        dn = ease(seg(u, .56, .72))
        H_ = lerp(.35, 3.15, up) * (1 - .84 * dn) + .02
        sw = .03 * math.sin(2 * t)
        prof_ = H_ * (1 - R2) ** 1.35 + .10 * np.sin(8 * A2) * R2 * (1 - R2) * 2 * (1 - .5 * dn)
        rr = 1.75 * R2 * (1 + .06 * np.sin(8 * A2)) + .02
        X_, Y_ = .35 + rr * np.cos(A2) + sw * (1 - R2) * 3, 6.8 + rr * .85 * np.sin(A2)
        Z_ = prof_ + .02
        a = 2.2 * t
        bx, by = .35 + .75 * math.cos(a) * dn, 6.6 + .45 * math.sin(a) * dn
        if dn > .3:
            bp = np.exp(-(((X_ - bx) / .42) ** 2 + ((Y_ - by) / .42) ** 2)) * 1.45 * min(1, (dn - .3) / .5)
            Z_ = np.maximum(Z_, bp + .04 * np.sin(9 * A2) * R2)
            Z_ = np.maximum(Z_, .05 + .08 * np.abs(np.sin(11 * A2 + 5 * R2)) * (1 - R2))
        V_ = np.stack([X_, Y_, Z_], -1).reshape(-1, 3)
        for o in TT:
            A.put(o, V_)
        PO.location = (.35 + sw * 3, 6.8, lerp(-2.9, -.05, up) - 4.5 * dn)
        top = .02 + H_
        for i, o in enumerate(FL):
            q = i / 6
            o.location = (.35 - 1.5 * q - .1, 6.0 - .2 * q, max(.1, top * (1 - q) ** 1.2 + .28)) if dn < .5 else (0, 0, -30)
            o.rotation_euler = (0, .25 * math.sin(7 * t + i), 0)
        if u < .60:
            bu(T, t, lt, b, -1.95 + 1.75 * ease(seg(u, .40, .54)), 5.0 + .3 * ease(seg(u, .40, .54)), .55 - .5 * (.28 < u < .4), z=.02, look=(.6, .5) if u < .28 else (0, 0), wide=1.1, brow=.6, tilt=.06 * math.sin(4 * t), arms=(1.5, 2.4 if .2 < u < .42 else 1.7), blink=lt - 2.5)
            TH.scale = (.95,) * 3
        PF.put(seg(u, .60, .95), (.35, 5.4, .2), 1.1)
        if u >= .60:
            b.location = (bx, by, -.52 + .03 * abs(math.sin(9 * t)))
        dolly(ease(u), (-.85, .15, 1.15), (.65, .85, 1.55), (-.25, 6, 1.35), (.25, 6, 1.02), lerp(21, 23, u), (.05, -.05))
        return {}
    return anim


def s_match(S, T):
    """On the light table two pieces side by side: the last of the ten and one that the hen pulls from under her wing; Ziad pushes them together: stripe to stripe they fit; the lamp under the table turns warm; the hen and the platypus look at each other, slowly, very slowly; the hen offers half of her shawl."""
    P.air("eve54", 1.5)
    shop(4, 8.8, 137)
    h = bench(.10, 5.5, 1.35, .55, .74, 6)
    hb(glow("h_ltb", (1, .80, .46), .75), None, (.10, 5.2, h + .02), (.72, .26, .02), bevel=.01)
    hb(O.WOOD(1), None, (.10, 5.2, h + .005), (.78, .32, .02), bevel=.01)
    A_, B_ = _piece(None, 1, 1.0), _piece(None, 1, .96)
    hn, p = Hen(), Plat()
    z = ziad()
    GL = [(ball(glow("h_gln", (1, .88, .50), 1.3), None, (0, 0, -30), .03), i) for i in range(8)]
    SW = K.tube("shw", [(0, 0, .1 * i) for i in range(9)], .055, FELT(6), None, [.7, 1, 1, 1, 1, 1, 1, 1, .7])
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        a = ease(seg(u, .08, .24))
        j = ease(seg(u, .30, .46))
        A_.location = Vector((lerp(-.38, -.13, j) + .10, 5.10, h + .32))
        A_.rotation_euler = (0, .05 * math.sin(3 * t) * (1 - j), 0)
        B_.location = Vector((1.15, 5.25, h + .35)).lerp(Vector((lerp(.38, .13, j) + .10, 5.10, h + .32)), a) + Vector((0, 0, .25 * math.sin(PI * a)))
        B_.rotation_euler = (0, 1.2 * (1 - a) + .05 * math.sin(3 * t + 1) * (1 - j), 0)
        for o, i in GL:
            q = seg(u, .46, .62)
            an = 2 * PI * i / 8
            o.location = Vector((.10, 4.98, h + .32)) + Vector((math.cos(an) * (.25 + .30 * q), 0, math.sin(an) * (.3 + .28 * q))) if 0 < q < 1 else (0, 0, -30)
            o.scale = (.026 * (1 - q) + 1e-4,) * 3
        sl = ease(seg(u, .62, .76))
        hn.put(t, (1.45, 5.55, h), -.75, 1.45, (-.4, -.2) if u < .6 else (-.6 * sl, .0), .9 + .2 * sl, lt - 2.7, .3 + .4 * sl, nod=.12 * (1 - sl), flap=1.0 * (.06 < u < .16), yaw=-.15 - .15 * sl)
        p.put(t, (-1.25, 5.55, h), .85, 1.45, (.4, -.2) if u < .6 else (.6 * sl, 0), .9 + .2 * sl, lt - 3.5, .3 + .5 * sl, tail=.3, pitch=-.35, nod=.20)
        z.location = (.10, 6.35, 0)
        zi(T, t, z, (lerp(.42, .24, j), -.56, 1.10, -.3, .2), (lerp(-.42, -.24, j), -.56, 1.10, -.3, .2), 1, yaw=(.45 if u < .2 else 0) + .5 * math.sin(2 * t) * (u > .64), pitch=.18 - .15 * (u > .64), brows=.8, blink=lt - 3.0)
        of = ease(seg(u, .80, .94))
        s0 = Vector((1.25, 5.15, h + .52))
        A.pts(SW, [s0 + Vector((-(1.95 * of) * i / 8, -.10 * math.sin(PI * i / 8), .10 * math.sin(3 * t + i) * .3 - .22 * math.sin(PI * i / 8) * of)) for i in range(9)] if of > .02 else [Vector((0, 0, -30 - .01 * i)) for i in range(9)])
        dolly(ease(u), (.55, 1.35, 1.35), (-.35, 1.15, 1.55), (.32, 6, 1.12), (.0, 6, 1.22), lerp(27, 25, u), (.05, -.05))
        return {}
    return anim


def s_bird(S, T):
    """Burghi at once: he straps two wings of feathers and patches to the platypus, carries him up on a tower of spools, counts with his fingers, lets go: one flap, two flaps, he hangs in the air as if it worked; then he falls like a pillow into a mountain of pillows; feathers."""
    P.air("day54", 1.9)
    h = patch(-.05, 138, amp=.42, flat=10)
    button(None, (4.1, 24, 6.4), 1.15, 1)
    for i in range(3):
        spool(None, (-1.75, 6.2, .98 * i), 1., (0, 2, 1)[i])
    for i in range(9):
        a = 2.4 * i
        cushion(None, (1.05 + .55 * math.cos(a) * (i > 0), 5.8 + .40 * math.sin(a) * (i > 0), .18 + .24 * (i < 4) * (i > 0) + .40 * (i == 0)), 1.25, i, 0)
    p = Plat()
    W_ = []
    for q in (-1, 1):
        e = K.empty("wng", (q * .18, .0, .26), p.E)
        for i in range(6):
            o = K.mesh("wfe", [(0, -.04, 0), (0, .04, 0), (q * (.42 + .09 * (i % 3) + .05 * i), .07 + .05 * i, 0), (q * (.45 + .09 * (i % 3) + .05 * i), .01 + .05 * i, 0)], [(0, 1, 2, 3)], FELT((1, 4, 0)[i % 3]), e, smooth=False)
            o.modifiers.new("s", "SOLIDIFY").thickness = .012
            o.rotation_euler = (0, 0, q * (.10 + .20 * i))
            o.location.z = .006 * i
        W_.append((q, e))
    ring(THR(1), p.E, (0, .0, .17), .205, .02, (PI / 2, 0, 0))
    b, TH = burghi()
    FE = [(K.mesh("fth", [(-.03, 0, 0), (0, 0, .13), (.03, 0, 0), (0, 0, -.10)], [(0, 1, 2, 3)], FELT((4, 1)[i % 2]), None, smooth=False), i) for i in range(16)]
    for o, _ in FE:
        o.modifiers.new("s", "SOLIDIFY").thickness = .006
    z = ziad()
    keylight(1.5, (0, 1.6, 1.9))

    def anim(t, lt, u):
        g = seg(u, .30, .56)
        f = seg(u, .60, .70)
        c = Vector((-1.35, 5.95, 3.02)).lerp(Vector((1.05, 5.75, 3.05)), ease(g)) + Vector((0, 0, .18 * math.sin(3 * PI * g)))
        c.z = lerp(c.z, .95, f * f)
        bn = max(0, u - .70) * 5
        c.z += .30 * abs(math.sin(5 * bn)) * math.exp(-3 * bn) if f == 1 else 0
        k = math.sin(21 * t) if 0 < g < 1 or f == 0 and u > .3 else (.0 if u < .3 else -.7)
        p.put(t, c, lerp(.75, .95, g) - .8 * f, 1.35, (.3, .2) if g < 1 else (0, -.7 * (f < .5)), .9 + .5 * (g == 1), lt - 9, .5 + .4 * (g == 1), tail=.6, swim=.8 * (0 < g and f < 1), pitch=-.25 + .3 * f)
        for q, e in W_:
            e.rotation_euler = (0, -q * (.15 + .65 * k), 0)
        bu(T, t, lt, b, -1.95, 6.2, .75, z=2.96, look=(.7, .1) if u < .6 else (.8, -.7), wide=1.1 + .3 * (g > 0), brow=.6 + .3 * f, tilt=.08 * math.sin(5 * t), arms=(1.5 + .9 * (g > 0), 1.9 + .5 * (g > 0)), blink=lt - 3.0)
        for o, i in FE:
            q = seg(u, .69 + .004 * i, 1.10 + .01 * i)
            a = 2.4 * i
            r = .25 + .9 * min(1, q * 3)
            o.location = (1.05 + r * math.cos(a) + .15 * math.sin(9 * q + i), 5.6 + .4 * r * math.sin(a), 1.1 + 1.6 * math.sin(min(PI, 3.6 * q)) * (.5 + .05 * i) - .5 * q) if q > 0 else (0, 0, -30)
            o.rotation_euler = (2 * math.sin(5 * q + i), 1.5 * math.sin(4 * q + i), i)
        z.location = (2.55, 5.3, .0)
        cv = seg(u, .56, .60)
        zi(T, t, z, (.10 if cv > .5 else .30, -.32 if cv > .5 else -.19, 1.56 if cv > .5 else .98, -1.2 if cv > .5 else 1.05, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=-.55, pitch=-.25 + .35 * f, brows=.9, blink=lt - 2.6)
        dolly(ease(u), (-1.05, .15, 1.55), (.75, .55, 1.35), (-1.05, 6, 2.55), (.75, 6, 1.35), lerp(22, 21, u), (-.05, .05))
        return {}
    return anim


def s_unroll(S, T):
    """Ziad shakes his head, takes a big old roll of cloth from the shelf, kneels, gives it a push: it rolls out of the shop, over the threshold, far, far into a landscape of evening light; on it, printed, small steps, ever older; at the end of the road something huge moves; the wind blows in their faces."""
    P.air("dino54", 1.9)
    h = patch(-.35, 139, amp=.9, flat=13, cols=(6, 3, 7, 5, 0, 1))
    hb(O.WOOD(1), None, (0, 4.5, -.05), (6, 1.9, .05), bevel=0)
    for q in (-1, 1):
        hb(O.WOOD(1), None, (.35 + q * 1.55, 6.5, 1.6), (.14, .25, 1.65), bevel=.03)
        hb(FELT(7), None, (.35 + q * 4.7, 6.6, 1.7), (3.0, .10, 1.8), bevel=0)
    hb(O.WOOD(1), None, (.35, 6.5, 3.3), (1.70, .28, .14), bevel=.02)
    hb(FELT(7), None, (.35, 6.6, 4.4), (8, .10, 1.0), bevel=0)
    PTS = [(.35 + .55 * math.sin(.32 * i) * min(1, i / 6), 5.0 + .62 * i, .03 + (.0 if i < 3 else -.03 - .22 * min(1, (i - 2) / 3) + .02 * math.sin(i))) for i in range(34)]
    n = len(PTS)
    R3 = ribbon("rol", PTS, .60, FELT(0), None, (0, 0, 1), False)
    ST = []
    for i in range(3, 40):
        k = i * .75
        j = min(n - 2, int(k))
        a, b_ = Vector(PTS[j]), Vector(PTS[j + 1])
        c = a.lerp(b_, k - j)
        q = 1 if i % 2 else -1
        e = K.empty("stp", (c.x + q * .17, c.y, c.z + .025))
        for w in (-.05, 0, .05):
            ball(FELT(1), e, (w, .07 - abs(w) * .4, 0), (.022, .05, .010))
        ball(FELT(1), e, (0, 0, 0), (.055, .05, .010))
        ST.append((e, k))
    RL = K.empty("rll", (0, 0, 0))
    K.tube("rll", [(-.62, 0, 0), (0, 0, 0), (.62, 0, 0)], .16, FELT(0), RL)
    for q in (-1, 1):
        cyl(O.WOOD(0), RL, (q * .68, 0, 0), .06, .14, (0, PI / 2, 0), n=24)
    DI = K.empty("din", (3.2, 27, -.2))
    m = FELT(3)
    ball(m, DI, (0, 0, 2.6), (2.3, 1.1, 1.35))
    NK = K.tube("nck", [(0, 0, .1 * i) for i in range(6)], .45, m, DI, [1.5, 1.1, .85, .7, .6, .5])
    HE = ball(m, DI, (0, 0, 0), (.55, .38, .32))
    K.tube("tal", [(1.7, 0, 2.6), (3.2, 0, 2.2), (4.6, 0, 1.2), (5.6, 0, .7)], .5, m, DI, [1.5, 1, .55, .1])
    for x in (-1.3, -.8, .9, 1.4):
        cyl(m, DI, (x, .4 * (-1) ** int(x * 10), 1.0), .34, 2.2)
    z, (b, TH) = ziad(), burghi()
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        g = seg(u, .28, .82)
        k = (n - 2) * (1 - (1 - g) ** 1.6)
        j = min(n - 2, int(k))
        c = Vector(PTS[j]).lerp(Vector(PTS[j + 1]), k - j)
        rr = max(.35, 1 - .02 * k)
        hold = ease(seg(u, .10, .24))
        if g == 0:
            RL.location = Vector((-.15, 5.0, 1.12)).lerp(Vector((.35, 5.0, .20)), hold)
            RL.rotation_euler = (0, 0, .35 * (1 - hold))
        else:
            RL.location, RL.rotation_euler = c + Vector((0, 0, .17 * rr)), (-k * 3.6, 0, 0)
        RL.scale = (1, rr, rr)
        V_ = []
        P_ = [Vector(p_) if i <= k else c + Vector((0, .001 * (i - k), 0)) for i, p_ in enumerate(PTS)]
        for i in range(n):
            a, d = P_[max(0, i - 1)], P_[min(n - 1, i + 1)]
            s = (d - a).cross(Vector((0, 0, 1)))
            s = s.normalized() * .60 if s.length > 1e-6 else Vector((.6, 0, 0))
            V_ += [tuple(P_[i] - s), tuple(P_[i] + s)]
        A.put(R3, np.array(V_))
        for e, kk in ST:
            e.scale = (1, 1, 1) if kk < k - .5 else (1e-4,) * 3
        y_ = .5 * math.sin(.8 * t)
        N_ = [Vector((-1.6, 0, 3.0)), Vector((-2.3, 0, 3.9)), Vector((-2.8 + .1 * y_, 0, 5.0)), Vector((-3.1 + .25 * y_, 0, 6.0)), Vector((-3.4 + .4 * y_, 0, 6.8)), Vector((-3.7 + .5 * y_, 0, 7.1))]
        A.pts(NK, N_)
        HE.location = N_[-1] + Vector((-.25, 0, .02))
        kn = ease(seg(u, .10, .24))
        z.location = (.05, 5.65 - .25 * kn, -.42 * kn)
        z.rotation_euler = (0, 0, PI)
        zi(T, t, z, (.40, -.40, lerp(1.10, .72, kn), -.4, .2), (-.40, -.40, lerp(1.10, .72, kn), -.4, .2), 1, yaw=(.7 * math.sin(7 * t) if u < .08 else 0), pitch=.10, brows=.5, blink=lt - 9)
        z.location.y = 4.55
        w = seg(u, .5, .6)
        bu(T, t, lt, b, -1.35, 5.0, 2.4 if u > .3 else .9, z=.02, look=(.4, .4), wide=1.3, brow=.9, tilt=-.10 * w + .04 * math.sin(6 * t), arms=(1.6, 1.8), blink=lt - 3.3)
        dolly(ease(u), (-.35, .95, 1.55), (.35, .55, 2.05), (-.10, 6, 1.02), (.45, 6, 1.65), lerp(24, 23, u), (-.05, .05))
        return {}
    return anim
