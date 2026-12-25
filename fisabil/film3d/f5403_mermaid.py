"""FILM 54, scene 3: half an ape and half a fish

Lines: 0 B and why did he doubt? I believe everything! | 1 Z because people had fooled the scholars many times before! | 2 B I want an example, and let it be funny! | 3 Z a new butterfly, then they found the ink on its wings! | 4 B they coloured it with ink?! that is a painter, not a hunter! | 5 Z and the mermaid was half an ape and half a fish! | 6 B an ape in the tail of a fish?! who believes that? | 7 Z many people! so the scholars became careful! | 8 B and now, I hear somebody knock at the door!"""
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
    from tailor import FC, FELT, FUR, PAPER, THR, Beaver, Duck, Hen, Mach, Moth, Otter, Plat, Sciss, Viper, baby, bench, burghi, button, cushion, egg, flow, moon, needle, patch, pin, ribbon, shop, spool, stitches, thimble, threadriver, ziad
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
SOURCES = [(1, 1, "Atlas Obscura"), (3, 3, "Atlas Obscura"), (5, 5, "Atlas Obscura")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_believe)), dict(t0=w(1) - .3, f=live(s_parade)), dict(t0=w(2) - .3, f=live(s_crank)), dict(t0=w(3) - .3, f=live(s_wash)),
            dict(t0=w(4) - .3, f=live(s_painter)), dict(t0=w(5) - .3, f=live(s_tank)), dict(t0=w(6) - .3, f=live(s_unzip)), dict(t0=w(7) - .3, f=live(s_testers)),
            dict(t0=w(8) - .3, f=live(s_knock))]


class Ape:
    """A small ape of brown felt, faces -y, 1.0 high when he stands; legs can be left out for the fish tail. put(t, loc, rot, s, a, b, look, wide, blink, brow, jaw, yaw, nod)."""

    def __init__(self, par=None, legs=True):
        E = self.E = K.empty("ape", (0, 0, 0), par)
        fu, sk = K.pbr("h_ape", (.19, .095, .035), .95, bump=1.4, bscale=34), K.pbr("h_aps", (.55, .33, .14), .8, bump=.4, bscale=30)
        self.fu = fu
        ball(fu, E, (0, .02, .42), (.165, .145, .20))
        ball(sk, E, (0, -.075, .41), (.115, .075, .14))
        H_ = self.H = K.empty("aph", (0, -.02, .74), E)
        ball(fu, H_, (0, .02, .02), (.160, .145, .150))
        for q in (-1, 1):
            ball(sk, H_, (q * .165, .02, .03), (.060, .025, .070))
            ball(sk, H_, (q * .052, -.100, .055), (.070, .055, .070))
        ball(sk, H_, (0, -.120, -.050), (.100, .075, .070))
        for q in (-1, 1):
            ball(INK(), H_, (q * .018, -.192, -.025), (.007, .006, .008))
        self.m = ball(INK(), H_, (0, -.188, -.075), (.045, .012, .006))
        self.ey = Eyes(H_, (0, -.140, .070), .50, .085)
        self.A = [K.tube("apa", [(0, 0, .1 * i) for i in range(4)], .045, fu, E, [1.1, 1, 1, .9]) for _ in range(2)]
        self.P = [ball(sk, E, (0, 0, 0), (.045, .040, .050)) for _ in range(2)]
        if legs:
            for q in (-1, 1):
                K.tube("apl", [(q * .08, 0, .30), (q * .14, -.05, .16), (q * .11, -.01, .04)], .052, fu, E)
                ball(sk, E, (q * .12, -.07, .030), (.050, .100, .030))
            self.T = K.tube("apt", [(0, .12, .28), (.05, .28, .22), (.20, .36, .34), (.26, .34, .54), (.18, .32, .62)], .024, fu, E, [1, 1, 1, .9, .6])

    def put(self, t, loc=(0, 0, 0), rot=0., s=1., a=(.26, -.22, .40), b=(-.26, -.22, .40), look=(0, 0), wide=.8, blink=9., brow=.2, jaw=0., yaw=0., nod=0., tilt=0.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (0, tilt, rot), (s,) * 3
        self.H.rotation_euler = (nod, 0, yaw)
        self.ey.put(look, wide, blink, brow)
        self.m.scale = (.045 + .01 * jaw, .012, .006 + .040 * jaw)
        for q, p, o, h in zip((1, -1), (a, b), self.A, self.P):
            p = Vector(p)
            s_ = Vector((q * .15, .0, .53))
            A.pts(o, [s_, s_.lerp(p, .35) + Vector((q * .05, .02, -.02)), s_.lerp(p, .7) + Vector((q * .04, .0, -.03)), p])
            h.location = p


def _tail(par=None):
    """The fish tail the ape wears: scales of green sequins; its top is at z .34; curls to the screen right on the floor."""
    E = K.empty("ftl", (0, 0, 0), par)
    P_ = [(0, 0, .36), (0, 0, .24), (.04, 0, .11), (.20, 0, .055), (.40, 0, .07), (.55, 0, .14)]
    m = K.pbr("h_scl", (.075, .26, .15), .3, coat=.8, bump=.3, bscale=30)
    K.tube("ftl", P_, .165, m, E, [1.12, 1.05, .85, .62, .38, .18])
    g = K.pbr("h_sq", (.50, .42, .085), .2, coat=1.)
    r = random.Random(5)
    for i in range(60):
        k = r.uniform(0, 4.4)
        j = int(k)
        p = Vector(P_[j]).lerp(Vector(P_[j + 1]), k - j)
        rr = .165 * lerp((1.12, 1.05, .85, .62, .38, .18)[j], (1.12, 1.05, .85, .62, .38, .18)[j + 1], k - j)
        a = r.uniform(-.3, PI + .3)
        d = Vector((math.cos(a), -1, 0)).normalized() if j < 2 else Vector((0, -abs(math.sin(a)), math.cos(a))).normalized()
        ball(g, E, p + d * rr, (.020, .020, .020))
    K.mesh("ftf", [(.50, 0, .10), (.62, 0, .40), (.72, 0, .33), (.68, 0, .20), (.86, 0, .16), (.88, 0, .04), (.62, 0, .06)], [tuple(range(7))], FELT(1), E, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .03
    return E


def s_believe(S, T):
    """Burghi at a fair of lies in cloth: he buys from every stall: a jar with a cloud, a horned hare of felt, an egg with legs; his arms are full, on his thimble sits the hare; the stall keeper with a tall hat takes the coin and grins at us."""
    P.air("day54", 1.8)
    h = patch(-.05, 31, amp=.35, flat=9)
    for k, x in enumerate((-2.7, .15, 2.9)):
        y = 7.0
        hb(O.WOOD(1), None, (x, y, .42), (1.05, .42, .42), bevel=.02)
        hb(FELT((0, 2, 1)[k]), None, (x, y - .43, .42), (1.0, .02, .36), bevel=.01)
        for q in (-1, 1):
            cyl(O.WOOD(2), None, (x + q * 1.0, y - .3, 1.3), .035, 1.9)
        for i in range(8):
            hb(FELT(((0, 4), (6, 4), (1, 5))[k][i % 2]), None, (x - 1.05 + .30 * i, y - .1, 2.28), (.15, .72, .03), (.32, 0, 0), bevel=.01)
            ball(FELT(((0, 4), (6, 4), (1, 5))[k][i % 2]), None, (x - 1.05 + .30 * i, y - .79, 2.05), (.15, .025, .11))
    r = random.Random(7)
    for i in range(14):
        x = -3.5 + .5 * i
        q = i % 4
        if q == 0:
            spool(None, (x, 6.95, .84), .34, i)
        elif q == 1:
            cushion(None, (x, 6.95, .84), .5, i, 7)
        elif q == 2:
            button(None, (x, 6.9, 1.0), .15, i)
        else:
            ball(FELT(i), None, (x, 6.95, .97), (.12, .12, .13))
    for x, y, L_ in ((-5.0, 11, 4.0), (5.2, 12, 4.4)):
        needle(None, (x, y, h(x, y) - .3), L_)
    f = prof(2, 1.0)
    b, TH = burghi()
    HR = K.empty("hre", (0, 0, .33), TH)
    fu = FELT(7)
    ball(fu, HR, (0, .02, .11), (.10, .13, .10))
    ball(fu, HR, (0, -.08, .23), (.080, .080, .075))
    for q in (-1, 1):
        K.tube("ear", [(q * .035, -.06, .28), (q * .06, -.03, .42), (q * .055, -.05, .50)], .026, fu, HR, [.8, 1.1, .5])
        K.tube("hrn", [(q * .055, -.10, .28), (q * .13, -.10, .36), (q * .12, -.10, .44)], .013, IVOR(), HR, [1.3, 1, .4])
    he = Eyes(HR, (0, -.145, .245), .34, .07)
    JR = K.empty("jar", (0, 0, 0))
    V.lathe("jar", [(0, 0), (.15, 0), (.165, .03), (.165, .30), (.12, .36), (.13, .39)], K.pbr("h_gla", (.80, .88, .72), .03, coat=1., alpha=.16), JR, n=60)
    cloud(JR, .10, 2, K.pbr("h_cld", (.70, .60, .40), .95, bump=1.6, bscale=20)).location = (0, 0, .20)
    cyl(O.WOOD(1), JR, (0, 0, .41), .12, .05)
    EG = K.empty("egl", (0, 0, 0))
    ball(IVOR(), EG, (0, 0, .30), (.13, .13, .17))
    LG = [K.tube("egl", [(q * .05, 0, .16), (q * .06, 0, .08), (q * .06, -.05, .0)], .012, K.pbr("h_dkl", (.78, .42, .035), .35, coat=.6), EG) for q in (-1, 1)]
    CO_ = button(None, (0, 0, 0), .075, 1)
    keylight(1.4, (0, 1.5, 1.9))

    def anim(t, lt, u):
        sw = math.sin(3 * t)
        bu(T, t, lt, b, .30, 5.0, .06 * sw, z=.02 + .03 * abs(math.sin(5 * t)), look=(.3 * sw, .1), wide=1.4, brow=1.0, tilt=.06 * sw, arms=(1.85, 1.85), blink=lt - 2.5)
        he.put((-.4 * sw, 0), .9, lt - 1.6, .2)
        JR.location, JR.rotation_euler = (-.24, 4.60, 1.05), (0, .06 * sw, 0)
        EG.location, EG.rotation_euler = (.84, 4.60, 1.02 + .02 * abs(math.sin(9 * t))), (0, -.06 * sw, 0)
        for q, o in zip((-1, 1), LG):
            A.pts(o, [(q * .05, 0, .16), (q * .06, -.03 * math.sin(9 * t + q), .08), (q * .06 + .03 * math.sin(9 * t + q), -.05, .0)])
        g = seg(u, .30, .46)
        f.R.location = (-1.15, 6.10, .0)
        p = (.38, -.40, lerp(.95, 1.30, ease(g)))
        f.pose(t, look=(.4, 0) if u < .62 else (0, 0), wide=.7, brow=-.3 + .6 * (u > .62), tilt=.06 * sw, yaw=.35 * (u < .62), talk=.3 * (u > .66), blink=lt - 3.3, a=p, b=(-.34, -.14, .62))
        c = Vector((-.10, 4.75, 1.55)).lerp(Vector((-.77, 5.66, 1.42)), seg(u, .20, .40))
        c.z += .5 * math.sin(PI * seg(u, .20, .40))
        CO_.location, CO_.rotation_euler = c if u < .85 else (0, 0, -30), (PI / 2, 0, 12 * seg(u, .2, .4))
        dolly(ease(u), (-.65, .75, 1.15), (.35, .95, 1.55), (.05, 6, 1.50), (.05, 6, 1.58), lerp(22, 25, u), (-.04, .04))
        return {}
    return anim


def s_parade(S, T):
    """On a carousel of the shop, false beasts pass before three scholars: a hare with horns, a fish with fur, a snake with seven heads whose heads drop off one after the other; the scholars make a deeper bow at each."""
    P.air("muse54", 1.8)
    shop(0, 8.8, 33)
    CR = K.empty("car", (0, 6.1, 0))
    V.lathe("car", [(0, 0), (2.1, 0), (2.1, .16), (2.0, .20), (0, .20)], O.WOOD(1), CR, n=90)
    for i in range(20):
        a = 2 * PI * i / 20
        button(CR, (2.10 * math.cos(a), 2.10 * math.sin(a), .10), .07, i, (PI / 2, 0, a + PI / 2))
    cyl(BRAS(), CR, (0, 0, 1.6), .05, 2.8)
    n, m = 60, 6
    a, q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    K.mesh("cap", np.stack([2.2 * q * np.cos(a), 2.2 * q * np.sin(a), 3.5 - .85 * q - .10 * np.abs(np.sin(6 * a)) * (q > .99)], -1).reshape(-1, 3), OK.grid(n, m), FELT(1), CR)
    BE = []
    for k in range(4):
        e = K.empty("bst", (1.35 * math.cos(k * PI / 2), 1.35 * math.sin(k * PI / 2), .2), CR)
        cyl(BRAS(), e, (0, 0, 1.3), .022, 2.6)
        g = K.empty("bst", (0, 0, .35), e)
        g.rotation_euler = (0, 0, k * PI / 2 + PI)
        BE.append(g)
    fu = FELT(7)
    ball(fu, BE[0], (0, .05, .18), (.17, .27, .17))
    ball(fu, BE[0], (0, -.22, .38), (.13, .14, .12))
    for q in (-1, 1):
        K.tube("ear", [(q * .05, -.19, .47), (q * .09, -.14, .68), (q * .08, -.18, .80)], .036, fu, BE[0], [.8, 1.1, .5])
        K.tube("hrn", [(q * .09, -.26, .46), (q * .20, -.26, .60), (q * .18, -.26, .74)], .02, IVOR(), BE[0], [1.3, 1, .4])
    ball(FELT(2), BE[1], (0, 0, .28), (.13, .36, .20))
    r = random.Random(3)
    for i in range(70):
        d = Vector((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-1, 1))).normalized()
        p = Vector((d.x * .13, d.y * .36, .28 + d.z * .20))
        K.tube("fur", [p, p + Vector((d.x * .06, d.y * .06, d.z * .04 - .03))], .010, FUR(), BE[1], [1, .4])
    K.mesh("fin", [(0, .32, .28), (0, .58, .48), (0, .52, .28), (0, .58, .08)], [(0, 1, 2, 3)], FELT(0), BE[1], smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .04
    ball(FELT(3), BE[2], (0, 0, .18), (.26, .26, .16))
    HD = []
    for i in range(7):
        a = -1.2 + .4 * i
        t_ = (.52 * math.sin(a), -.06, .30 + .55 * math.cos(a) * .9)
        K.tube("nck", [(0, 0, .25), (.35 * math.sin(a), 0, .32 + .2 * math.cos(a)), t_], .040, FELT(3), BE[2])
        e = K.empty("hdd", t_, BE[2])
        ball(FELT((1, 3)[i % 2]), e, (0, -.04, .03), (.07, .10, .055))
        for q in (-1, 1):
            ball(IVOR(), e, (q * .035, -.09, .075), (.022, .022, .022))
            ball(INK(), e, (q * .035, -.110, .078), (.010, .008, .010))
        HD.append((e, Vector(t_), i))
    ball(FELT(0), BE[3], (0, .05, .22), (.18, .28, .18))
    for q in (-1, 1):
        K.mesh("wng", [(q * .15, 0, .3), (q * .55, .05, .62), (q * .62, .1, .42), (q * .45, .12, .25)], [(0, 1, 2, 3)], FELT(4), BE[3], smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .03
    ball(FELT(0), BE[3], (0, -.24, .42), (.13, .16, .13))
    ball(FELT(4), BE[3], (0, -.40, .40), (.055, .03, .045))
    F = [prof(i, .92) for i in range(3)]
    z = ziad()
    keylight(1.4, (0, 1.5, 1.9))

    def anim(t, lt, u):
        CR.rotation_euler = (0, 0, -.62 * t)
        for k, g in enumerate(BE):
            g.location.z = .35 + .18 * math.sin(2.6 * t + 1.6 * k)
        for e, p, i in HD:
            q = max(0, lt - 1.2 - .45 * i)
            zf = max(-.32, -4.0 * q * q) if q > 0 else 0
            e.location = p + Vector((.05 * i * min(q, .3), -.25 * min(q, .35), zf - (p.z - .25) * (zf < -.3) * 0))
            e.rotation_euler = (4 * min(q, .35), 0, 0)
        for i, f in enumerate(F):
            f.R.location, f.R.rotation_euler = (-2.55 + .62 * i, 4.75 + .22 * i, 0), (0, 0, 1.0 - .1 * i + .0)
            bw = .5 + .5 * math.sin(2.8 * t + .5 * i)
            f.pose(t, look=(.4, .1), wide=1.1, brow=.8, lean=.35 * bw, nod=.20 * bw, blink=lt - 1.7 - .3 * i, a=(.26, -.34, 1.0), b=(-.26, -.34, 1.0))
        z.location = (2.45, 4.9, 0)
        zi(T, t, z, (.62, -.22, 1.30, -.1, .3), (-.30, -.19, .98, 1.05, .35) if u < .3 else (-.40, -.34, 1.25, -.8, .2), 1, yaw=-.45, pitch=.02, brows=.4, blink=lt - 2.7)
        dolly(ease(u), (.95, .45, 1.55), (-.55, .75, 1.85), (.10, 6, 1.35), (-.10, 6, 1.35), lerp(20, 22, u), (-.05, .04))
        return {}
    return anim


def s_crank(S, T):
    """A wonder box of the fair: Burghi turns the crank, doors spring open: behind the first a boxing glove, behind the second a puppet of green felt; he laughs, a button falls out of his waistcoat; the third door creaks and glows."""
    P.air("eve54", 1.7)
    shop(5, 8.6, 34)
    E = K.empty("wbx", (.55, 6.1, 0))
    hb(O.WOOD(1), E, (0, 0, 1.25), (1.35, .45, 1.25), bevel=.03)
    hb(FELT(6), E, (0, -.45, 1.25), (1.27, .02, 1.17), bevel=.01)
    for i in range(18):
        a = 2 * PI * i / 18
        ball(glow("h_blb", (1, .78, .34), 1.0), E, (1.18 * math.cos(a), -.50, 1.30 + 1.02 * math.sin(a)), .045)
    DR = []
    for k, (x, c) in enumerate(((-.72, 0), (0, 1), (.72, 7))):
        hb(INK(), E, (x, -.475, 1.35), (.28, .01, .42), bevel=0)
        h_ = K.empty("dor", (x - .28, -.49, 1.35), E)
        hb(FELT(c), h_, (.28, -.01, 0), (.28, .025, .42), bevel=.02)
        button(h_, (.46, -.05, 0), .05, 4)
        DR.append(h_)
    GV = K.empty("glv", (0, 0, 0), E)
    SPR = K.tube("spr", [(0, 0, .1 * i) for i in range(60)], .014, STEEL(), E)
    rd = FELT(0)
    ball(rd, GV, (0, 0, 0), (.17, .20, .17))
    ball(rd, GV, (.13, -.06, .06), (.07, .10, .07))
    cyl(FELT(4), GV, (0, .20, 0), .11, .12, (PI / 2, 0, 0))
    SK = K.tube("sok", [(0, 0, 0), (0, -.2, .02), (0, -.35, .10), (0, -.45, .22), (0, -.58, .24)], .045, FELT(4), E)
    PU = K.empty("pup", (0, 0, 0), E)
    ball(FELT(6), PU, (0, 0, 0), (.24, .17, .15))
    hb(INK(), PU, (0, -.155, -.03), (.13, .02, .008), bevel=.004)
    for q in (-1, 1):
        ball(FELT(1), PU, (q * .22, 0, .02), (.07, .04, .09))
    se = Eyes(E, (0, 0, 0), .60, .09)
    CK = K.empty("crk", (1.42, -.1, 1.0), E)
    K.tube("crk", [(0, 0, 0), (.12, 0, 0), (.12, 0, .30), (.28, 0, .30)], .024, BRAS(), CK)
    ball(O.WOOD(0), CK, (.30, 0, .30), .05)
    b, _ = burghi()
    BT = button(None, (0, 0, 0), .06, 1)
    LI = K.light("POINT", (1.27, 5.35, 1.35), 1, (1, .70, .30), .1)
    keylight(1.3, (0, 1.6, 1.8))

    def anim(t, lt, u):
        CK.rotation_euler = (9 * lt * (u < .80), 0, 0)
        op = [ease(seg(u, .14, .19)), ease(seg(u, .40, .45)), .30 * ease(seg(u, .76, .98))]
        for h_, q in zip(DR, op):
            h_.rotation_euler = (0, 0, -2.2 * q + .03 * math.sin(30 * t) * (q == 0) * (u > .6))
        k = seg(u, .16, .20) * (1 - .55 * ease(seg(u, .26, .36)))
        w = 1 + .16 * math.sin(26 * t) * math.exp(-5 * max(0, u - .19) * 6) * (u > .19)
        ln = .95 * k * w
        g = Vector((-.72, -.50 - ln, 1.35 + .03 * math.sin(7 * t)))
        GV.location = g if k > 0 else (0, 0, -30)
        A.pts(SPR, [Vector((-.72, -.46, 1.35)).lerp(g + Vector((0, .22, 0)), i / 59) + (.07 * Vector((math.cos(.95 * i), 0, math.sin(.95 * i))) if k > 0 else Vector((0, .3, 0))) for i in range(60)])
        s = seg(u, .42, .50)
        sw = .10 * math.sin(5 * t)
        P_ = [Vector((0, -.42, 1.12)), Vector((0, -.42 - .28 * s, 1.14)), Vector((sw * .5, -.42 - .50 * s, 1.24)), Vector((sw, -.42 - .62 * s, 1.42)), Vector((sw * 1.3, -.42 - .82 * s, 1.44 + .04 * math.sin(9 * t)))]
        A.pts(SK, P_ if s > 0 else [Vector((0, 0, -30 - .1 * i)) for i in range(5)])
        PU.location = P_[4] if s > 0 else (0, 0, -30)
        se.E.location = P_[4] + Vector((0, -.10, .13)) if s > .3 else (0, 0, -30)
        se.put((-.7, .1), 1.1, lt - 3.4, .4)
        LI.data.energy = 1 + 34 * op[2] * (1 + .2 * math.sin(13 * t))
        la = seg(u, .20, .26) * (1 - seg(u, .74, .80))
        j = abs(math.sin(8 * t)) * la
        bu(T, t, lt, b, -1.35, 5.45, .40, z=.02 + .04 * j, look=(.8, .1), wide=1.0 + .4 * (u > .78), brow=.8, tilt=.12 * math.sin(4 * t) * la, nod=-.08 * la, arms=(1.4 + .5 * j, 1.7 + .5 * j), blink=lt - 2.6)
        q = max(0, lt - .42 * 5.5)
        BT.location = (-1.25 - .4 * min(q, .8), 5.0 - .6 * min(q, .8), max(.03, .85 + .8 * q - 3.2 * q * q)) if q > 0 else (0, 0, -30)
        BT.rotation_euler = (9 * min(q, .7), 0, 2 * q)
        dolly(ease(u), (-.85, .85, 1.45), (.45, 1.25, 1.65), (-.25, 6, 1.32), (.25, 6, 1.36), lerp(22, 25, u), (.05, -.04))
        return {}
    return anim


def s_wash(S, T):
    """A magnificent butterfly on a needle under a glass; Ziad lifts the glass, one drop of water falls from a dropper on the wing: the blots run, trickle down and leave a plain yellow lemon butterfly, who coughs, is ashamed and flies away."""
    P.air("shop54", 1.8)
    shop(1, 8.4, 35)
    h = bench(0, 5.4, 1.5, .55, .74, 6)
    M1 = Moth(None, 1, 3)
    z = ziad()
    DP = K.empty("drp", (0, 0, 0))
    V.lathe("drp", [(0, -.30), (.012, -.28), (.030, -.20), (.030, .02), (.045, .04), (.045, .07), (0, .08)], K.pbr("h_gla", (.80, .88, .72), .03, coat=1., alpha=.3), DP, n=30)
    ball(FELT(0), DP, (0, 0, .13), (.055, .055, .075))
    DR = ball(DROP(), None, (0, 0, -30), (.028, .028, .036))
    TR = [K.tube("trk", [(0, 0, .1 * k) for k in range(5)], .011, INK(), None, [.6, 1, 1, 1.2, 1.5]) for _ in range(5)]
    PL = V.lathe("pud", [(0, .012), (.8, .010), (1, 0)], INK(), None, n=50)
    needle(None, (.05, 5.42, h), .62)
    CL = V.lathe("dom", [(.46, 0), (.46, .55), (.38, .80), (.20, .94), (0, .98)], K.pbr("h_gla2", (.80, .88, .72), .03, coat=1., alpha=.09), None, n=80)
    keylight(1.4, (0, 1.7, 1.7))

    def anim(t, lt, u):
        lf = ease(seg(u, .04, .18))
        CL.location = (.05 - 1.15 * lf, 5.35, h + .55 * math.sin(PI * lf))
        dr = seg(u, .34, .40)
        ru = seg(u, .40, .60)
        fl = ease(seg(u, .72, 1.0))
        c = Vector((.05, 5.30, h + .68)) + Vector((-1.4 * fl, -.6 * fl, 1.0 * fl + .10 * math.sin(9 * t) * fl))
        co = math.sin(PI * seg(u, .62, .66)) + math.sin(PI * seg(u, .67, .71))
        M1.put(t, c, (1.15 - .3 * co, .15 * math.sin(3 * t) * fl, -.6 * fl), 1.55, 0 if u < .72 else 22, 1 - ru)
        DP.location = (.47, 5.05, 1.95 + .03 * math.sin(3 * t) + .5 * seg(u, .46, .6))
        DR.location = Vector((.47, 5.05, 1.64)).lerp(Vector((.30, 5.12, 1.55)), dr) if 0 < dr < 1 else (0, 0, -30)
        for i, o in enumerate(TR):
            x = (-.38, -.22, .20, .33, .40)[i] + .05
            q = ease(min(1, max(0, ru * 1.4 - .08 * i)))
            zt = h + .68 + (.10, .16, .20, .06, .14)[i]
            e = max(0, (u - .60) * 5)
            A.pts(o, [Vector((x + .012 * math.sin(6 * k + i), 5.10 - .03 * k * q, max(h + .012, lerp(zt, zt - 1.0 * q, k / 4) - (0 if k == 4 else e)))) for k in range(5)] if 0 < q and u < .82 else [Vector((0, 0, -30 - .1 * k)) for k in range(5)])
        s = .34 * ease(seg(u, .52, .75))
        PL.location, PL.scale = (.05, 5.02, h + .002), (s * 1.3 + 1e-4, s * .5 + 1e-4, 1)
        z.location = (1.05, 6.12, 0)
        zi(T, t, z, (.30, -.24, 1.05, .6, .3), (-.44, -.56, 1.55 + .3 * seg(u, .46, .6), -1.0, .2), 1, yaw=-.30, pitch=.12, lean=.08, brows=.3 + .7 * (u > .5), blink=lt - 3.0)
        dolly(ease(u), (-.35, 2.05, 1.55), (.25, 1.55, 1.75), (.10, 6, 1.38), (.05, 6, 1.45), lerp(29, 25, u), (.04, -.04))
        return {}
    return anim


def s_painter(S, T):
    """A painter with a beret sits at an easel in the meadow of patches; butterflies stand in a queue, one after the other sits down on the stool, gets three blots and flies off proud; Burghi stands at the end of the queue with bent head: he wants blots too, and gets one on the belly."""
    P.air("day54", 1.9)
    h = patch(-.05, 36, amp=.4, flat=10)
    tree((-5.2, 13, 0), 1.6, 1)
    tree((5.4, 14, 0), 1.7, 2)
    M3._kinds()
    f = folk("tast1", (0, 0, 0), 0, 1.)
    be = K.empty("ber", (0, 0, .30), f.H)
    ball(FELT(0), be, (-.05, .0, .06), (.285, .27, .075)).rotation_euler = (0, -.15, 0)
    ball(FELT(0), be, (-.05, 0, .145), .02)
    SM = K.tube("smk", [(-.15, -.255, .88), (0, -.29, .70), (.15, -.255, .88)], .03, FELT(4), f.B)
    hb(FELT(4), f.B, (0, -.235, .62), (.16, .02, .20), bevel=.02)
    V.lathe("stl", [(0, .50), (.20, .50), (.20, .54), (0, .54)], O.WOOD(1), None, n=40).location = (-.15, 5.2, 0)
    for a in (0, 2.1, 4.2):
        K.tube("stl", [(-.15 + .10 * math.cos(a), 5.2 + .10 * math.sin(a), .5), (-.15 + .20 * math.cos(a), 5.2 + .20 * math.sin(a), 0)], .02, O.WOOD(2), None)
    MO = [Moth(None, (1, 4, 7, 1, 4)[i], 3) for i in range(5)]
    BR = K.empty("brs", (0, 0, 0))
    cyl(O.WOOD(0), BR, (0, 0, .16), .012, .36, n=16)
    ball(INK(), BR, (0, 0, -.04), (.020, .020, .045))
    PT = K.empty("pot", (-1.0, 4.95, 0))
    V.lathe("pot", [(0, 0), (.15, 0), (.17, .24), (.15, .24), (.14, .20), (0, .20)], IVOR(), PT, n=40)
    cyl(INK(), PT, (0, 0, .205), .14, .01)
    b, _ = burghi()
    BL = ball(INK(), bpy.data.objects["b_body"], (0, -.30, -.02), (.05, .012, .05))
    keylight(1.4, (0, 1.5, 1.9))

    def anim(t, lt, u):
        f.R.location, f.R.rotation_euler = (-.88, 5.55, .0), (0, 0, .75)
        ph = (lt * .75) % 1
        n = int(lt * .75)
        db = abs(math.sin(PI * 3 * seg(ph, .28, .72)))
        ha = Vector((.30, -.46, 1.0 + .10 * db))
        last = u > .80
        f.pose(t, look=(.2, -.3), wide=.8, brow=.3, nod=.10, tilt=.08 * math.sin(2 * t), blink=lt - 2.3, a=tuple(ha), b=(-.30, -.30, .95))
        hw = Vector(f.R.location) + Matrix.Rotation(.75, 3, "Z") @ ha
        BR.location, BR.rotation_euler = hw + Vector((.14, -.10, -.06)), (.3, -.95, 0)
        for i, m in enumerate(MO):
            k = i - n
            if k < -1 or last and k >= 0:
                m.put(t, (0, 0, -30))
            elif k == -1:
                m.put(t, (-.15 - 1.2 * ph, 5.1 - .3 * ph, .75 + 2.6 * ph), (.6, .3, .5), 1.0, 20, 1)
            elif k == 0:
                q = ease(seg(ph, 0, .22))
                m.put(t, (lerp(.55, -.15, q), 5.15, .75 + .35 * math.sin(PI * q)), (1.0, 0, 0), 1.0, 0 if q == 1 else 16, seg(ph, .3, .7))
            else:
                x = .55 + .52 * (k - 1) - .52 * ease(seg(ph, .0, .22)) * (k > 0) + .52 * (1)
                m.put(t, (min(x, 3.6), 5.15, .42 + .05 * math.sin(6 * t + i)), (1.0, 0, 0), .95, 5, 0)
        bx = lerp(2.35, .75, ease(seg(u, .55, .80)))
        dn = seg(u, .84, .88)
        BL.scale = (.055 * dn + 1e-4, .012, .055 * dn + 1e-4)
        bu(T, t, lt, b, bx, 5.45, -.35, z=.02, look=(-.8, -.1 - .5 * dn), wide=1.1 + .4 * dn, brow=.7, nod=.05 + .12 * dn, tilt=.05 * math.sin(3 * t), arms=(1.4 + .8 * dn, 1.4 + .8 * dn), blink=lt - 2.9)
        dolly(ease(u), (.65, .75, 1.25), (-.25, .95, 1.35), (.35, 6, 1.05), (.05, 6, 1.12), lerp(22, 24, u), (-.05, .04))
        return {}
    return anim


def s_tank(S, T):
    """Curtains part in a tent of quilts: in a round glass tank under a lamp swims the famous mermaid: green sequins, a fin, and above it a sour ape with a comb and a mirror; the crowd says ah."""
    P.air("eve54", 1.6)
    shop(4, 8.8, 37)
    V.lathe("tnk", [(0, 0), (1.25, 0), (1.25, .30), (1.18, .34), (0, .34)], O.WOOD(1), None, n=90).location = (0, 6.1, 0)
    V.lathe("tnk", [(1.12, .34), (1.12, 2.30), (1.15, 2.34)], K.pbr("h_gla", (.80, .88, .72), .03, coat=1., alpha=.10), None, n=90).location = (0, 6.1, 0)
    ring(BRAS(), None, (0, 6.1, 2.34), 1.14, .03)
    cyl(K.pbr("h_wtr", (.22, .42, .28), .04, coat=1., alpha=.45), None, (0, 6.1, 2.05), 1.10, .01, n=80)
    a = Ape(None, False)
    tl = _tail(a.E)
    CM = K.empty("cmb", (0, 0, 0))
    hb(BRAS(), CM, (0, 0, 0), (.09, .008, .018), bevel=.004)
    for i in range(9):
        hb(BRAS(), CM, (-.08 + .02 * i, 0, -.035), (.004, .005, .025), bevel=0)
    MR = K.empty("mir", (0, 0, 0))
    ring(BRAS(), MR, (0, 0, 0), .10, .014, (PI / 2, 0, 0))
    cyl(STEEL(), MR, (0, 0, 0), .10, .008, (PI / 2, 0, 0))
    cyl(BRAS(), MR, (0, 0, -.18), .012, .16)
    BB = [ball(K.pbr("h_bub", (.80, .88, .66), .04, coat=1., alpha=.35), None, (0, 0, -30), .03) for _ in range(16)]
    n, m = 60, 14
    CT = []
    for q in (-1, 1):
        u_, v_ = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m))
        CT.append((q, u_, v_, K.mesh("crt", np.zeros((n * m, 3)), OK.grid(n, m), FELT(0), None)))
        CT[-1][3].modifiers.new("s", "SOLIDIFY").thickness = .02
    F = [prof(i, .92) for i in range(3)]
    z = ziad()
    K.light("SPOT", (0, 5.6, 4.6), 420, (1, .82, .52), .2).rotation_euler = (.12, 0, 0)
    keylight(1.2, (0, 1.6, 1.7))

    def anim(t, lt, u):
        op = ease(seg(u, .02, .24))
        for q, u_, v_, o in CT:
            w = lerp(2.3, .55, op)
            x = q * (lerp(.0, 1.95, op) + w * u_)
            A.put(o, np.stack([x, 5.0 + .08 * np.sin(34 * u_ + .5 * math.sin(3 * t)), 4.2 - 4.2 * v_], -1).reshape(-1, 3))
        x = .28 * math.sin(.9 * t)
        cz = .72 + .10 * math.sin(1.7 * t)
        cb = math.sin(5 * t)
        pa, pb = Vector((.20, -.16, .92 + .05 * cb)), Vector((-.34, -.24, .66))
        a.put(t, (x - .10, 5.75, cz), .15 * math.sin(.7 * t), 1.15, tuple(pa), tuple(pb), (-.5, 0) if u < .6 else (0, 0), .55, lt - 2.4 if u < .7 else lt - 4.6, -.7, 0, -.15, 0)
        tl.rotation_euler = (0, .12 * math.sin(3 * t), .1 * math.sin(2 * t))
        M_ = Matrix.Translation(a.E.location) @ Matrix.Rotation(a.E.rotation_euler.z, 4, "Z") @ Matrix.Scale(1.15, 4)
        CM.location = M_ @ (pa + Vector((-.02, -.03, .04)))
        MR.location, MR.rotation_euler = M_ @ (pb + Vector((-.02, -.05, .22))), (0, -.1, .7)
        for i, o in enumerate(BB):
            q = (.35 * t + i / 16) % 1
            o.location = (.85 * math.sin(2.4 * i), 5.9 + .4 * math.cos(1.7 * i), .40 + 1.6 * q) if i % 3 else M_ @ Vector((.05 * math.sin(9 * q), -.22, .70 + 1.0 * q)) if M_.translation.z + 1.15 * (.7 + q) < 2.02 else (0, 0, -30)
            o.scale = (.015 + .02 * (i % 3) / 2 + .01,) * 3
        for i, f in enumerate(F):
            f.R.location, f.R.rotation_euler = (-1.95 + .62 * i, 4.55 - .25 * (i == 1), 0), (0, 0, PI - .35 * (1 - i) - .2)
            ah = seg(u, .24, .30)
            f.pose(t, look=(0, .3), wide=1.2, brow=.9, nod=-.10, talk=.6 * ah, a=(.38, -.30, .95 + .35 * ah), b=(-.38, -.30, .95 + .35 * ah))
        z.location = (1.95, 5.0, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.52, -.30, 1.42, -.9, .2), 1, yaw=-.35, pitch=-.02, brows=.8, blink=lt - 2.8)
        dolly(ease(u), (-.25, .65, 1.35), (.25, 1.55, 1.55), (.0, 6, 1.45), (.10, 6, 1.42), lerp(21, 25, u), (.03, -.04))
        return {}
    return anim


def s_unzip(S, T):
    """Behind the tent: the ape sits on a crate, pulls a zip, steps out of the tail, hangs it on a line to dry, drinks tea, counts his coins; he sees Burghi, puts a finger to his lips and offers him the tail: Burghi hops away in it."""
    P.air("eve54", 1.7)
    patch(-.05, 38, amp=.4, flat=10)
    n, m = 90, 12
    u_, v_ = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m))
    K.mesh("tnt", np.stack([-4.6 + 4.4 * u_, 8.2 + .10 * np.sin(40 * u_), 3.6 * (1 - v_) + .4 * np.sin(PI * u_) * (1 - v_)], -1).reshape(-1, 3), OK.grid(n, m), FELT(0), None)
    K.tube("lin", [(-.4, 7.6, 2.35), (1.6, 7.6, 2.15), (3.6, 7.6, 2.4)], .012, IVOR(), None)
    for x in (-.4, 3.6):
        cyl(O.WOOD(1), None, (x, 7.6, 1.2), .05, 2.5)
    a = Ape(None, True)
    tl = _tail(None)
    zp = K.tube("zip", [(0, -.18, .34), (0, -.175, .20), (.05, -.15, .10)], .012, BRAS(), tl)
    CR = crate(None, 1.0)
    CR.location = (-.35, 5.75, 0)
    CU = K.empty("cup", (0, 0, 0))
    V.lathe("cup", [(0, 0), (.05, 0), (.075, .10), (.065, .10), (.04, .012), (0, .012)], IVOR(), CU, n=30)
    for i in range(9):
        button(None, (.45 + .10 * (i % 3), 5.45, .04 + .035 * (i // 3)), .07, 1, (0, 0, i))
    b, _ = burghi()
    keylight(1.3, (0, 1.5, 1.7))
    R0 = Vector((-.35, 5.55, .50))

    def anim(t, lt, u):
        of = ease(seg(u, .12, .30))
        gv = ease(seg(u, .50, .64))
        hop = seg(u, .70, 1.0)
        si = seg(u, .32, .40)
        pa = (.05, -.22, .30) if of < .5 else (.03, -.24, .66 - .03) if si > .5 and u < .52 else (.34, -.34, .52 + .2 * gv)
        a.put(t, R0 if of > .5 else R0 + Vector((0, 0, .02)), .10, 1.15, pa, (-.24, -.22, .52 + .20 * (.40 < u < .52)), (.7, .1) if u > .36 else (0, -.5), .7, lt - 2.2, .3 - .5 * (u > .4), .5 * (.42 < u < .5), .35 * (u > .36), 0)
        c0, c1, c2 = R0 + Vector((0, -.02, .0)), R0 + Vector((.55, -.45, -.38)), Vector((1.45, 5.15, .0))
        v = c0.lerp(c1, of) if gv == 0 else c1.lerp(c2, gv) + Vector((0, 0, .45 * math.sin(PI * gv)))
        jm = abs(math.sin(PI * 3 * hop))
        bx, by = 1.45 + 1.9 * hop, 5.15
        if gv >= 1:
            v = Vector((bx, by, .32 * jm))
        tl.location, tl.rotation_euler = v, (0, .10 * math.sin(3 * t) + 1.2 * of * (1 - gv) * .0, 0)
        tl.scale = (1.15 + .55 * gv, 1.15 + .85 * gv, 1.15 + .55 * gv)
        CU.location = R0 + 1.15 * Vector((-.24, -.27, .54 + .20 * (.40 < u < .52)))
        bu(T, t, lt, b, bx if hop > 0 else 1.45, by if gv > .5 else lerp(5.45, by, gv), -.45 * (1 - hop), z=.10 * gv + .32 * jm, look=(-.8 * (1 - hop), 0) if hop < .1 else (.3, 0), wide=1.3, brow=.7, tilt=.10 * math.sin(6 * t) * (hop > 0), arms=(1.4 + .9 * jm, 1.4 + .9 * jm), blink=lt - 2.5)
        dolly(ease(u), (-.75, 1.05, 1.15), (.65, .85, 1.35), (-.15, 6, .98), (.75, 6, 1.12), lerp(25, 23, u), (.04, -.05))
        return {}
    return anim


def s_testers(S, T):
    """A long table of scholars with lenses, combs, tongs: everything is tested: a carrot is pulled, a boot is weighed, an apple is listened to with a tube, a cat is measured, and one tests the beard of the other; the beard comes off."""
    P.air("muse54", 1.8)
    shop(2, 8.6, 39)
    h = bench(0, 5.35, 2.5, .5, .74, 3)
    F = [prof(i % 3, .98) for i in range(3)] + [doctor(.98)]
    LN = CB.lens(None, 1.5)
    CA = K.empty("car", (0, 0, 0))
    V.lathe("cor", [(0, -.24), (.03, -.16), (.065, .06), (.05, .10), (0, .10)], K.pbr("h_car", (.72, .28, .040), .6, bump=.3, bscale=20), CA, n=30)
    for q in (-1, 0, 1):
        K.tube("cor", [(0, 0, .09), (q * .05, 0, .18), (q * .09, 0, .26)], .012, FELT(6), CA)
    AP = K.empty("app", (.15, 5.25, h + .10))
    ball(K.pbr("h_app", (.46, .050, .020), .3, coat=.8), AP, (0, 0, 0), (.115, .115, .105))
    K.tube("app", [(0, 0, .09), (.02, 0, .15)], .010, O.WOOD(2), AP)
    TU = V.lathe("tub", [(.02, 0), (.022, .22), (.075, .34), (.070, .34), (.016, .22), (.015, 0)], O.WOOD(0), None, n=40)
    BE = K.empty("brd", (0, 0, 0))
    m = K.pbr("g_phr2", (.36, .15, .040), .95)
    for k in range(8):
        a = -1.15 + 2.3 * k / 7
        ball(m, BE, (.195 * math.sin(a), -.205 * math.cos(a) + .20, .06 - .055 * math.cos(a)), (.060, .055, .10))
    cat = M3.Cat(None)
    TP = ribbon("tpe", [(0, 0, .02 * i) for i in range(12)], .06, None, None, (0, 1, 0), False)
    z = ziad()
    keylight(1.4, (0, 1.5, 1.9))

    def anim(t, lt, u):
        X_ = (-1.75, -.75, .95, 1.95)
        pu = seg(u, .52, .60)
        for i, f in enumerate(F):
            f.R.location = (X_[i], 6.10, 0)
        F[0].pose(t, look=(.2, -.5), wide=.6, brow=-.4, nod=.15 + .05 * math.sin(3 * t), blink=lt - 2.2, a=(.20, -.46, 1.02 + .02 * math.sin(4 * t)), b=(-.24, -.46, .95))
        LN.location = (-1.55, 5.42, 1.20)
        w = math.sin(9 * t)
        F[1].pose(t, look=(.1, -.5), wide=.7, brow=-.3, tilt=.05 * w, blink=lt - 3.1, a=(.12, -.46, 1.08 + .06 * w), b=(-.12, -.46, .92 - .04 * w))
        CA.location, CA.rotation_euler, CA.scale = (-.74, 5.55, 1.0), (0, .05 * w, 0), (1, 1, 1.15 + .15 * w)
        lb = [o for o in F[2].H.children if tuple(round(q, 3) for q in o.scale) == (.060, .055, .10)]
        for o in lb:
            o.hide_render = pu > 0
        d = ease(seg(u, .60, .70))
        F[2].pose(t, look=(.9, -.1) if u > .5 else (-.3, -.5), wide=.8 + .6 * (pu > 0), brow=.0 + .9 * (pu > 0), nod=.10 * (1 - pu), blink=lt - 1.7, a=(.30, -.30, .95), b=(-.36, -.40, 1.02 + .20 * pu))
        c0 = Vector(F[2].R.location) + .98 * Vector((0, -.20, 1.05))
        F[3].pose(t, look=(-.8, 0), wide=.9 + .5 * d, brow=.4 + .5 * d, yaw=-.5, talk=.5 * d, blink=lt - 2.8, a=(.34, -.14, .62), b=(-.46, -.34, 1.12) if d < .1 else (-.22, -.42, 1.20))
        c1 = Vector(F[3].R.location) + .98 * Vector((-.22, -.46, 1.24))
        BE.location, BE.rotation_euler = (c0.lerp(c1, d) if pu > 0 else (0, 0, -30)), (0, .8 * d + .1 * math.sin(6 * t), 0)
        TU.location, TU.rotation_euler = (.60, 5.55, 1.22), (0, -2.25, 0)
        if u > .5:
            TU.location, TU.rotation_euler = (.55, 5.35, h + .06), (0, PI / 2, 0)
        cat.put(t, (-1.05, 5.10, h), .2, .80, (.1, .3), .7, lt - 2.0, -.3, 0, 0, 0, 0)
        A.put(TP, np.array([q_ for i in range(12) for q_ in ((-1.32, 5.0 - .0 * i, h + .02 + .045 * i), (-1.26, 5.0, h + .02 + .045 * i))]))
        z.location = (-2.65, 5.15, 0)
        zi(T, t, z, (.46, -.32, 1.22, -.6, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45, pitch=.04, brows=.5, blink=lt - 2.5)
        dolly(ease(u), (-1.05, .85, 1.35), (.85, 1.05, 1.55), (-.75, 6, 1.18), (.65, 6, 1.22), lerp(23, 25, u), (.04, -.04))
        return {}
    return anim


def s_knock(S, T):
    """Night in the shop, one lamp: the door shakes at every knock; spools jump in the shelves, the buttons roll in their drawer, Burghi holds the big spool before him like a shield; under the door stand two flat orange feet; the shadow of a bill falls through the gap."""
    P.air("nite54", 1.7)
    shop(1, 8.6, 40)
    DO = K.empty("dor", (.15, 7.9, 0))
    hb(O.WOOD(1), DO, (-.92, 0, 1.4), (.10, .14, 1.5), bevel=.02)
    hb(O.WOOD(1), DO, (.92, 0, 1.4), (.10, .14, 1.5), bevel=.02)
    hb(O.WOOD(1), DO, (0, 0, 2.95), (1.06, .16, .12), bevel=.02)
    hb(glow("h_nit", (.16, .34, .28), .9), DO, (0, .10, 1.45), (.86, .02, 1.45), bevel=0)
    LF = K.empty("lef", (0, -.02, 0), DO)
    hb(O.WOOD(2), LF, (0, 0, 1.55), (.80, .05, 1.28), bevel=.02)
    for z_ in (.95, 2.15):
        hb(O.WOOD(1), LF, (0, -.06, z_), (.58, .02, .45), bevel=.02)
    ball(BRAS(), LF, (.62, -.10, 1.45), .055)
    BE = dbell(None, (1.75, 8.1, 2.06), .8)
    ye = K.pbr("h_dkl", (.78, .42, .035), .35, coat=.6)
    FT = []
    for q in (-1, 1):
        e = K.empty("fee", (0, 0, 0))
        cyl(ye, e, (0, 0, .13), .035, .26, n=16)
        K.mesh("fee", [(0, .05, .015), (-.15, -.24, .01), (0, -.29, .01), (.15, -.24, .01)], [(0, 1, 2, 3)], ye, e, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .03
        FT.append((q, e))
    z, (b, TH) = ziad(), burghi()
    SP = spool(None, (0, 0, 0), .85, 0)
    LT = K.empty("ltn", (1.75, 5.5, 0))
    r = random.Random(4)
    FY = [(spool(None, (0, 0, -30), .42, i), r.uniform(-2.6, 2.6), r.uniform(1.6, 3.2)) for i in range(7)]
    LI = K.light("POINT", (.9, 5.0, 2.7), 70, (1, .70, .34), .08)
    K.light("POINT", (.15, 7.6, .12), 9, (.55, 1, .75), .1)
    keylight(.8, (0, 1.5, 1.7))

    def anim(t, lt, u):
        kn = 0
        for k in (.10, .20, .30, .62, .72, .82):
            q = u - k
            if q > 0:
                kn += math.exp(-28 * q) * math.cos(90 * q)
        LF.rotation_euler = (.05 * kn, 0, 0)
        LF.location.y = -.02 - .07 * abs(kn)
        BE.rotation_euler = (0, .3 * kn, 0)
        LI.location.x = .9 + .25 * math.sin(5 * t) * abs(kn)
        for i, (o, x, z0) in enumerate(FY):
            ks = [k for k in (.10, .20, .30, .62, .72, .82) if u > k]
            q = (u - ks[i % len(ks)]) * 5 if ks else -1
            o.location = (x + .2 * q, 7.9 - 1.4 * min(q, .8), max(.02, z0 + 1.2 * q - 3.6 * q * q)) if 0 < q < 2.4 else (0, 0, -30)
            o.rotation_euler = (5 * min(q, .85), 2 * min(q, .85), 0)
        for q, e in FT:
            tp = max(0, math.sin(7 * t)) * (q > 0) * (.36 < u < .6)
            e.location, e.rotation_euler = (.15 + .22 * q, 7.98, .02), (-.35 * tp, 0, 0)
        j = abs(kn)
        bu(T, t, lt, b, -.95, 5.35, .15, z=.02 + .10 * j, look=(.2, .1) if u < .45 else (.8, .0), wide=1.5, brow=.9, nod=.04, tilt=.05 * math.sin(28 * t) * (u > .1), arms=(1.8, 1.8), blink=lt - 2.5)
        TH.rotation_euler = (0, .15 * kn, 0)
        SP.location, SP.rotation_euler = (-.95, 4.78, .62 + .10 * j), (0, .03 * math.sin(28 * t), 0)
        z.location = (1.15, 5.7, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.16, -.30, 1.50, -1.2, .2), 1, yaw=.5 * ease(seg(u, .3, .4)) - .2, pitch=.0, brows=.9, blink=lt - 3.0)
        dolly(ease(u), (.55, 1.05, .85), (-.25, 1.85, 1.35), (.10, 6, 1.18), (.10, 6, 1.32), lerp(22, 25, u), (-.05, .04))
        return {}
    return anim
