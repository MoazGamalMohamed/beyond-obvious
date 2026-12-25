"""FILM 54, scene 14: an original

Lines: 0 B so who made him, who gathered all this? | 1 Z nobody! every piece is his own! | 2 B and he took nothing from anybody? | 3 Z never! his family went on another way, 160 million years ago! | 4 B in the time of the dinosaurs?! | 5 Z yes! it kept the egg, and the others left it! | 6 B so he is no copy, he is the original! | 7 Z on this road only five brothers are left! | 8 B forgive me my friend, I wronged you!"""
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
SOURCES = [(3, 3, "The Nature Conservancy"), (5, 5, "The Nature Conservancy"), (7, 7, "The Nature Conservancy")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_lineup)), dict(t0=w(1) - .3, f=live(s_labels)), dict(t0=w(2) - .3, f=live(s_return)), dict(t0=w(3) - .3, f=live(s_fork)),
            dict(t0=w(4) - .3, f=live(s_feet)), dict(t0=w(5) - .3, f=live(s_kept)), dict(t0=w(6) - .3, f=live(s_original)), dict(t0=w(7) - .3, f=live(s_five)),
            dict(t0=w(8) - .3, f=live(s_sorry))]


class Quill:
    """An echidna of cloth: a ball full of pins, a long thin snout, claws; .7 long, nose to -y. put(t, loc, rot, s, look, blink, tongue, yaw)."""

    def __init__(self, i=0, seed=1):
        E = self.E = K.empty("qui", (0, 0, 0))
        m = K.pbr("h_qf%d" % i, ((.20, .105, .045), (.34, .20, .080), (.13, .085, .045), (.27, .14, .060))[i % 4], .95, bump=1.5, bscale=36)
        B = self.B = K.empty("qub", (0, 0, .20), E)
        ball(m, B, (0, .04, 0), (.20, .27, .17))
        sp = K.pbr("h_qs%d" % (i % 2), ((.74, .56, .26), (.62, .40, .16))[i % 2], .5, coat=.3)
        r = random.Random(seed)
        V_, F_ = [], []
        for k in range(230):
            a, b = r.uniform(-1.75, 1.75), r.uniform(-.75, 1.45)
            d = Vector((math.sin(a) * math.cos(b), math.sin(b), max(-.1, math.cos(a) * math.cos(b)))).normalized()
            c = Vector((d.x * .19, .04 + d.y * .26, d.z * .16))
            e = (d + Vector((0, .75, .1))).normalized()
            s = e.cross(Vector((.3, .2, 1))).normalized() * .010
            g = e.cross(s).normalized() * .010
            k0 = len(V_)
            L_ = r.uniform(.13, .20)
            V_ += [c + s, c - s * .5 + g * .87, c - s * .5 - g * .87, c + e * L_]
            F_ += [(k0, k0 + 1, k0 + 3), (k0 + 1, k0 + 2, k0 + 3), (k0 + 2, k0, k0 + 3)]
        K.mesh("qus", V_, F_, sp, B, smooth=False)
        H = self.H = K.empty("quh", (0, -.22, -.01), B)
        ball(m, H, (0, -.01, .01), (.115, .12, .10))
        K.tube("qun", [(0, -.09, .0), (0, -.20, -.03), (0, -.31, -.045 + .02 * (i % 2)), (0, -.38, -.04 + .03 * (i % 2))], .030, K.pbr("h_bill", (.075, .085, .055), .45, coat=.5, bump=.3, bscale=30), H, [1.5, 1, .8, .7])
        self.ey = Eyes(H, (0, -.085, .070), .46, .10)
        self.L = []
        for x, y in ((-1, -.12), (1, -.12), (-1, .22), (1, .22)):
            e = K.empty("qul", (x * .15, y, .10), E)
            ball(m, e, (x * .02, 0, -.03), (.055, .06, .06))
            for q in (-1, 0, 1):
                ball(IVOR(), e, (x * .02 + q * .028, -.055, -.080), (.010, .032, .010))
            self.L.append((x, y, e))

    def put(self, t, loc=(0, 0, 0), rot=0., s=1., look=(0, 0), blink=9., yaw=0., nod=0., walk=0.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (0, 0, rot), (s,) * 3
        self.B.rotation_euler = (.03 * math.sin(3 * t), .07 * math.sin(8 * t) * walk, 0)
        self.H.rotation_euler = (nod, 0, yaw)
        self.ey.put(look, .85, blink, .3)
        for x, y, e in self.L:
            e.location.z = .10 + .035 * max(0, math.sin(8 * t + (0 if x * y > 0 else PI))) * walk


def _dino(par=None, i=3):
    """A long-necked dinosaur sewn of two cloths, about 7 high; returns (E, neck, head, legs)."""
    E = K.empty("din", (0, 0, 0), par)
    m, m2 = FELT(i), FELT(i + 3)
    ball(m, E, (0, 0, 2.7), (2.2, 1.05, 1.25))
    for k in range(5):
        ball(m2, E, (-1.2 + .62 * k, -.86 + .10 * abs(k - 2), 2.9 + .25 * math.sin(2 * k)), (.24, .20, .24))
    N = K.tube("nck", [(-1.5, 0, 3.1), (-2.2, 0, 3.9), (-2.7, 0, 4.9), (-3.0, 0, 5.9), (-3.3, 0, 6.6)], .46, m, E, [1.6, 1.15, .85, .65, .5])
    H = K.empty("dih", (-3.4, 0, 6.8), E)
    ball(m, H, (-.15, 0, 0), (.60, .34, .32))
    ball(m, H, (-.55, 0, -.08), (.32, .28, .20))
    K.tube("tal", [(1.7, 0, 2.7), (3.1, 0, 2.3), (4.4, 0, 1.3), (5.4, 0, .8)], .55, m, E, [1.5, 1, .55, .1])
    LG = []
    for x, y in ((-1.25, -.45), (-.85, .45), (1.0, -.45), (1.4, .45)):
        e = K.empty("dlg", (x, y, 2.2), E)
        cyl(m, e, (0, 0, -1.05), .36, 2.2, n=40)
        for q in (-1, 0, 1):
            ball(IVOR(), e, (q * .19, -.32, -2.05), (.10, .08, .10))
        LG.append((x, e))
    return E, N, H, LG


def _anc(i=0):
    """One of the small old forefathers: a furry thing between everything, .45 long, nose to -y: (E, eyes, tail)."""
    E = K.empty("anc", (0, 0, 0))
    m = K.pbr("h_an%d" % i, ((.30, .16, .065), (.42, .26, .11))[i % 2], .95, bump=1.5, bscale=40)
    ball(m, E, (0, .05, .13), (.10, .19, .10))
    ball(m, E, (0, -.16, .20), (.085, .11, .080))
    ball(m, E, (0, -.26, .185), (.040, .06, .035))
    ball(INK(), E, (0, -.32, .195), (.016, .014, .014))
    for q in (-1, 1):
        ball(m, E, (q * .070, -.12, .285), (.035, .015, .040))
        for y in (-.06, .16):
            ball(m, E, (q * .085, y, .035), (.030, .045, .035))
    ey = Eyes(E, (0, -.215, .235), .36, .075)
    T_ = K.tube("ant", [(0, .22, .12), (0, .34, .13), (0, .46, .20), (0, .54, .30)], .026, m, E, [1.2, 1, .8, .3])
    return E, ey, T_


def s_lineup(S, T):
    """An identity parade in the shop: against a wall with a yardstick stand duck, beaver, otter, viper, hen; Burghi with lens and lamp goes along; every one shakes its head, shows empty hands; at the end he looks through the lens at us."""
    P.air("nite54", 2.0)
    hb(K.pbr("h_flr", (.24, .125, .048), .45, bump=.3, bscale=9, coat=.35, col2=(.31, .17, .065), cscale=1.4), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    hb(FELT(4), None, (0, 7.6, 2.2), (9, .06, 2.3), bevel=0)
    for i in range(9):
        hb(THR((2, 0)[i % 5 == 0]), None, (0, 7.52, .30 + .26 * i), (9, .008, .010 if i % 5 else .018), bevel=0)
    hb(O.WOOD(1), None, (0, 6.75, .10), (3.6, .70, .10), bevel=.02)
    d, bv, ot, vi, hn = Duck(), Beaver(), Otter(), Viper(), Hen()
    b, TH = burghi()
    LN = CB.lens(None, 1.9)
    LI = K.light("SPOT", (0, 3.5, 4.2), 620, (1, .80, .50), .4)
    keylight(1.0, (0, 1.6, 1.8))
    X_ = (-2.45, -1.25, -.05, 1.10, 2.25)

    def anim(t, lt, u):
        g = ease(seg(u, .02, .82))
        x = lerp(-2.7, 1.95, g)
        nr = [math.exp(-((x + .15 - a) / .45) ** 2) for a in X_]
        no = [.5 * math.sin(11 * t) * k for k in nr]
        lk = [(max(-.8, min(.8, (x - a) * .8)), -.2) for a in X_]
        wd = [.85 + .5 * k for k in nr]
        d.put(t, (X_[0], 6.75, .20), .1, 1.45, lk[0], wd[0], lt - 2.0, .4, flap=.9 * nr[0], yaw=no[0], step=0)
        bv.put(t, (X_[1], 6.8, .20), .05, 1.35, lk[1], wd[1], lt - 3.0, .5, chew=.0, yaw=no[1], a=(.17 + .12 * nr[1], -.30, .42 + .25 * nr[1]), b=(-.17 - .12 * nr[1], -.30, .42 + .25 * nr[1]))
        ot.put(t, (X_[2], 6.8, .20), 0, 1.35, lk[2], wd[2], lt - 3.7, .5, yaw=no[2], a=(.13 + .16 * nr[2], -.24, .52 + .22 * nr[2]), b=(-.13 - .16 * nr[2], -.24, .52 + .22 * nr[2]))
        vi.put(t, (X_[3], 6.75, .20), -.05, 1.15, .80, lk[3], wd[3], lt - 2.5, .5, tongue=.4, yaw=no[3])
        hn.put(t, (X_[4], 6.75, .20), -.1, 1.55, lk[4], wd[4], lt - 4.2, .3, flap=.8 * nr[4], yaw=no[4])
        bu(T, t, lt, b, x - .35, 5.05, 1.4 if u < .84 else .0, z=.02, look=(.7, .4) if u < .84 else (0, 0), wide=1.0 + .4 * (u > .84), brow=-.4 + 1.0 * (u > .84), tilt=.05 * math.sin(4 * t), arms=(1.6, 2.0), blink=lt - 9)
        LN.location = (x + .10, 4.95, 1.52 + .04 * math.sin(5 * t)) if u < .86 else (x - .35, 4.45, 1.45)
        LN.rotation_euler = (0, .1 * math.sin(3 * t), .2 if u < .86 else 0)
        dd = Vector((x + .1, 6.7, .7)) - Vector((0, 3.5, 4.2))
        LI.rotation_euler = dd.to_track_quat("-Z", "Y").to_euler()
        dolly(ease(u), (-1.65, .85, 1.25), (1.25, .95, 1.45), (-1.55, 6, 1.02), (1.15, 6, 1.12), lerp(23, 22, u), (.05, -.05))
        return {}
    return anim


def s_labels(S, T):
    """The animal turns on a tailor's stand; at bill, tail, fur, each foot hangs a little cloth label on a thread, and on each the same: the print of his own paw; Ziad turns label after label to us."""
    P.air("shop54", 1.8)
    shop(4, 8.7, 142)
    V.lathe("std", [(0, 0), (.62, 0), (.64, .06), (.52, .12), (.40, .40), (.52, .56), (.66, .60), (.66, .68), (0, .68)], O.WOOD(1), None, n=70).location = (.30, 5.75, 0)
    p = Plat()
    LB = []
    for i, c in enumerate(((0, -.52, .22), (0, .62, .20), (.21, .05, .24), (-.21, .05, .24), (.10, .28, .30))):
        e = K.empty("lbl", c, p.E)
        K.tube("lbt", [(0, 0, 0), (.02, 0, .05), (.05, 0, .12)], .006, THR(0), e)
        f = K.empty("lbf", (.05, 0, .19), e)
        hb(FELT(4), f, (0, 0, 0), (.095, .006, .070), bevel=.006)
        for q in (-1, 1):
            ball(FELT(0), f, (0, q * .008, -.018), (.030, .003, .022))
            for k in range(4):
                ball(FELT(0), f, (-.042 + .028 * k, q * .008, .018 + .010 * (k in (1, 2))), (.010, .003, .016))
        LB.append((e, f, i))
    z = ziad()
    b, TH = burghi()
    keylight(1.5, (0, 1.6, 1.8))

    def anim(t, lt, u):
        r = 2 * PI * ease(seg(u, .06, .86)) + .25
        p.put(t, (.30, 5.75, .70), r, 1.75, (0, .1), .9, lt - 2.6, .6, tail=.2, bob=.01 * math.sin(3 * t))
        for e, f, i in LB:
            f.rotation_euler = (0, .12 * math.sin(4 * t + i), -r + 2 * PI * ease(seg(u, .10 + .15 * i, .24 + .15 * i)))
        z.location = (1.75, 5.95, 0)
        k = .5 + .5 * math.sin(3.2 * t)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.42, -.42, 1.15 + .12 * k, -.4, .2), 1, yaw=-.50 + .30 * (u > .6), pitch=.08, brows=.7, blink=lt - 3.1)
        bu(T, t, lt, b, -1.35, 5.45, .65, z=.02, look=(.8, -.1), wide=1.1 + .3 * (u > .4), brow=.2 + .7 * u, tilt=.06 * math.sin(3 * t), arms=(1.5, 1.7), blink=lt - 3.8)
        dolly(ease(u), (-.75, 1.25, 1.35), (.65, 1.65, 1.45), (-.05, 6, 1.12), (.32, 6, 1.12), lerp(25, 28, u), (-.05, .05))
        return {}
    return anim


def s_return(S, T):
    """The office of lost things: everybody comes to check: the duck feels for her bill: there! the beaver looks round for his tail: there! the otter strokes his fur: there! the viper gives a look at her tooth in a hand mirror: there! four ticks of thread on a list as long as Burghi; he scratches the thimble."""
    P.air("shop54", 1.8)
    shop(2, 8.7, 143)
    h = bench(.35, 6.1, 1.95, .45, .60, 5)
    d, bv, ot, vi = Duck(), Beaver(), Otter(), Viper()
    b, TH = burghi()
    LS = K.empty("lst", (0, 0, 0))
    hb(PAPER(), LS, (0, 0, 0), (.24, .006, .52), bevel=0)
    TK = []
    for i in range(4):
        hb(INK(), LS, (.06, -.010, .36 - .24 * i), (.12, .002, .010), bevel=0)
        TK.append(K.tube("tck", [(-.19, -.014, .37 - .24 * i), (-.155, -.014, .33 - .24 * i), (-.085, -.014, .43 - .24 * i)], .012, THR(0), LS))
    MR = K.empty("mir", (0, 0, 0))
    ring(BRAS(), MR, (0, 0, 0), .13, .018, (PI / 2, 0, 0))
    cyl(K.pbr("h_mr2", (.30, .42, .32), .2, coat=.6), MR, (0, .01, 0), .125, .015, (PI / 2, 0, 0), n=40)
    cyl(BRAS(), MR, (0, 0, -.22), .018, .18, n=16)
    keylight(1.5, (0, 1.6, 1.8))

    def anim(t, lt, u):
        k = [math.sin(PI * seg(u, .04 + .20 * i, .24 + .20 * i)) for i in range(4)]
        hp = lambda i: .10 * abs(math.sin(9 * t)) * (seg(u, .18 + .20 * i, .20 + .20 * i) > 0) * (u < .30 + .20 * i)
        d.put(t, (-.95, 5.95, h + hp(0)), .1, 1.35, (0, -.8 * k[0]), .9 + .4 * k[0], lt - 3.2, .5, jaw=.8 * k[0] * abs(math.sin(8 * t)), flap=.6 * k[0], nod=.25 * k[0], step=0)
        bv.put(t, (.02, 6.0, h + hp(1)), .1 + 1.9 * k[1], 1.25, (.8 * k[1], -.2), .9 + .4 * k[1], lt - 4.0, .5, tail=.9 * k[1], yaw=.6 * k[1])
        ot.put(t, (.95, 6.0, h + hp(2)), -.05, 1.25, (-.4 * k[2], -.5 * k[2]), .9 + .4 * k[2], lt - 2.8, .5, a=(.13, -.24, .52 - .20 * k[2] * abs(math.sin(5 * t))), b=(-.13, -.24, .52 - .20 * k[2] * abs(math.cos(5 * t))), tilt=.12 * k[2])
        vi.put(t, (1.95, 5.95, h + hp(3)), -.25, 1.05, .70, (-.5, .1), .9 + .4 * k[3], lt - 3.6, .5, tongue=0, yaw=-.2)
        MR.location = (1.55, 5.42, h + .72 - .5 * (1 - min(1, 2 * k[3]))) if k[3] > .02 else (0, 0, -30)
        MR.rotation_euler = (0, 0, 1.0)
        LS.location, LS.rotation_euler = (-1.42, 4.72, 1.00), (-.12, 0, -.25)
        for i, o in enumerate(TK):
            o.location.z = 0 if u > .20 + .20 * i else -30
        q = max(0, math.sin(16 * t)) * (u > .82)
        bu(T, t, lt, b, -2.05, 5.25, .75 if u < .84 else .25, z=.02, look=(.8, .1) if u < .84 else (0, .1), wide=1.0 + .4 * (u > .8), brow=-.1 + 1.0 * (u > .8), tilt=.05 * math.sin(3 * t) + .10 * (u > .84), arms=(1.5 if u < .82 else 2.9 + .12 * q, 1.85), blink=lt - 9)
        dolly(ease(u), (-1.05, .85, 1.35), (.65, 1.05, 1.45), (-.85, 6, 1.12), (.25, 6, 1.12), lerp(23, 21, u), (.05, -.05))
        return {}
    return anim


def s_fork(S, T):
    """From above a road of cloth in evening light; it forks at a needle as a signpost; two families of small old furry animals with bundles; they wave; one goes left, small, alone; the other right, a crowd: behind the bend it turns to a parade: cow, sheep, deer."""
    P.air("dino54", 1.9)
    h = patch(-.10, 144, amp=.55, flat=10, cols=(6, 3, 7, 5, 0, 1))
    for q, L_ in ((-1, 26), (1, 26)):
        PT_ = []
        for i in range(L_):
            y = 1.5 + .62 * i
            f = max(0, y - 5.0)
            x = .25 + q * (.10 * f + .055 * f * f if y > 5 else 0)
            PT_.append((x, y, h(x, y) + .035 + .004 * (q > 0)))
        ribbon("rod", PT_, .85, FELT(4 if q > 0 else 1), None, (0, 0, 1), False)
        stitches([[(x + s * .38, y, z_ + .015) for x, y, z_ in PT_] for s in (-1, 1)], THR(0), .16, .12, .025, .016)
    needle(None, (.25, 6.6, 0), 1.9)
    for q in (-1, 1):
        o = K.mesh("arw", [(0, 0, .10), (q * .42, 0, .10), (q * .58, 0, 0), (q * .42, 0, -.10), (0, 0, -.10)], [(0, 1, 2, 3, 4)], FELT((1, 0)[q > 0]), None, smooth=False)
        o.modifiers.new("s", "SOLIDIFY").thickness = .05
        o.location, o.rotation_euler = (.25 + q * .04, 6.55, 1.55 - .26 * (q > 0)), (0, 0, q * .3)
    AN = [_anc(i) for i in range(7)]
    for i, (e, _, _) in enumerate(AN):
        g = K.empty("bnd", (0, .10, .30), e)
        ball(FELT((0, 2, 1, 6)[i % 4]), g, (0, 0, 0), (.075, .075, .065))
        ball(FELT((0, 2, 1, 6)[i % 4]), g, (0, 0, .07), (.022, .022, .03))
    for i, (x, y, s) in enumerate(((-4.8, 11, 1.2), (5.2, 12.5, 1.4), (-6.5, 15, 1.7))):
        tree((x, y, h(x, y)), s, i)
    DN = _dino(None, 3)
    CW = L.cow((0, 0, 0), 0, .8)
    SHP = M3.sheep(None, .8)
    DR_ = M3.deer(None, .8)
    keylight(1.5, (0, 1.6, 2.2))

    def anim(t, lt, u):
        for i, (e, ey, T_) in enumerate(AN):
            q = -1 if i < 2 else 1
            g = seg(u, .05 + .035 * (i % 5), .92)
            y = lerp(3.5 - .32 * (i % 5) + .3 * (i < 2), 10.6 - .5 * (i % 5), g)
            f = max(0, y - 5.0)
            off = (-.16 if i % 2 else .16)
            x = .25 + q * (.10 * f + .055 * f * f) + off
            hp = abs(math.sin(9 * t + i))
            sp = q * (.10 + .11 * f) if y > 5 else 0
            wv = i == 1 and .40 < u < .62
            e.scale = (1.55,) * 3
            e.location = (x, y, h(x, y) + .06 + .06 * hp)
            e.rotation_euler = (0, .06 * math.sin(9 * t + i), PI - math.atan2(sp, 1) if not wv else .5)
            ey.put((0, 0), .9, 9, .2)
            T_.rotation_euler = (0, 0, .5 * math.sin(6 * t + i))
        w = seg(u, .55, 1.0)
        for k, (o, dy) in enumerate(((CW[0], 0), (SHP[0] if isinstance(SHP, tuple) else SHP, 1.1), (DR_[0] if isinstance(DR_, tuple) else DR_, 2.1))):
            y = 11.2 + 2.2 * w + dy * .8
            f = y - 5
            x = .25 + (.10 * f + .055 * f * f)
            hx = min(x, 5.2)
            o.location = (hx, y, h(hx, y) + .05 + .05 * abs(math.sin(7 * t + k))) if w > 0 else (0, 0, -30)
            o.rotation_euler = (0, 0, PI - .9)
        E, N, H, LG = DN
        E.location, E.scale = (-3.2 + .4 * u, 24, -.4), (.95,) * 3
        for x, e in LG:
            e.rotation_euler = (0, .10 * math.sin(1.6 * t + 3 * x), 0)
        dolly(ease(u), (-.35, .15, 3.4), (.55, .75, 4.2), (.05, 6, 1.25), (.35, 7, .75), lerp(24, 21, u), (-.05, .05))
        return {}
    return anim


def s_feet(S, T):
    """The ground jumps, cups jump, Burghi jumps: beside him a foot as big as an oven comes down, sewn, with buttons for nails; and on the other side the second; he looks up, and up, and up: a neck like a tower, on top a tiny head that chews on a tree and looks back; he takes off his thimble, politely."""
    P.air("dino54", 2.0)
    h = patch(-.05, 145, amp=.5, flat=10, cols=(6, 3, 7, 5, 0, 1))
    tree((-4.9, 11.5, 0), 2.3, 1)
    m, m2 = FELT(2), FELT(6)
    LG = []
    for q in (-1, 1):
        e = K.empty("leg", (0, 0, 0))
        V.lathe("leg", [(0, 0), (.62, 0), (.66, .10), (.56, .55), (.50, 1.6), (.62, 3.4), (.80, 5.2)], m, e, n=70)
        for k in range(4):
            ball(IVOR(), e, (-.36 + .24 * k, -.56 + .10 * abs(k - 1.5), .13), (.115, .09, .14))
        stitches([[(.02 * math.sin(3 * z_), -.53, z_) for z_ in np.linspace(.5, 3.4, 26)]], THR(1), .12, .08, .03, .02, e)
        for k in range(3):
            ball(m2, e, (.30 * (-1) ** k, -.40, .9 + .7 * k), (.16, .16, .16))
        LG.append((q, e))
    BY = K.empty("bdy", (.35, 8.2, 5.0))
    ball(m, BY, (0, 0, 0), (2.4, 2.0, 1.35))
    for k in range(6):
        ball(m2, BY, (-1.5 + .6 * k, -1.35 + .1 * abs(k - 2.5), -.85 + .12 * (k % 2)), (.28, .26, .20))
    NK = K.tube("nck", [(0, 0, .1 * i) for i in range(7)], .42, m, None, [1.6, 1.3, 1.0, .85, .75, .65, .55])
    H = K.empty("hea", (0, 0, 0))
    ball(m, H, (0, 0, 0), (.34, .40, .30))
    ball(m, H, (0, -.32, -.08), (.27, .28, .19))
    for q in (-1, 1):
        ball(INK(), H, (q * .09, -.58, -.02), (.025, .02, .02))
    ey = Eyes(H, (0, -.20, .24), 1.2, .15)
    K.tube("twg", [(-.55, -.52, -.16), (0, -.56, -.16), (.55, -.52, -.12)], .03, O.WOOD(1), H)
    for q in (-1, 1):
        for k in range(3):
            ball(FELT(6), H, (q * (.40 + .12 * k), -.52, -.13 + .06 * k), (.13, .06, .09))
    b, TH = burghi()
    PF = [Puff(14, (.42, .34, .20), .45, 145 + i) for i in range(2)]
    keylight(1.6, (0, 1.6, 2.2))

    def anim(t, lt, u):
        BG = (.03, .24)
        J = 0
        for (q, e), a, p_ in zip(LG, BG, PF):
            f = seg(u, a, a + .055)
            z0 = lerp(4.2, 0, f * f)
            e.location = (.05 + q * 1.35, 6.2 + .3 * (q > 0), z0)
            e.scale = (1 + .05 * math.exp(-60 * max(0, u - a - .055)) * (f == 1),) * 2 + (1,)
            J = max(J, math.sin(PI * min(1, max(0, (u - a - .05) * 14))))
            p_.put(seg(u, a + .05, a + .34), (.05 + q * 1.35, 5.4, .1), .9)
        look = seg(u, .36, .50)
        of = ease(seg(u, .74, .86))
        bu(T, t, lt, b, .05, 4.95, .0, z=.02 + .45 * J, look=(-.8 if u < .22 else .8, 0) if look <= 0 else (.3, .8), wide=1.35, brow=.9, tilt=.10 * J, nod=-.30 * look, arms=(1.4 + 1.0 * J + 1.1 * of, 1.4 + 1.0 * J), blink=lt - 9)
        TH.location = (.02 + .52 * of, -.05 * of, .225 - .10 * of + .25 * math.sin(PI * of))
        BY.location.z = 5.0 + .04 * math.sin(2 * t)
        y_ = .22 * math.sin(.9 * t)
        N_ = [Vector((.35, 6.9, 5.0)), Vector((.40, 5.9, 5.5)), Vector((.55, 5.2, 5.6)), Vector((.8 + .3 * y_, 4.85, 5.2)), Vector((.95 + .6 * y_, 4.85, 4.6)), Vector((1.0 + .9 * y_, 4.9, 4.0)), Vector((1.0 + y_, 4.85, 3.55))]
        A.pts(NK, N_)
        H.location = N_[-1] + Vector((0, -.12, -.05))
        H.rotation_euler = (.35, .05 * math.sin(5 * t), .1 * math.sin(.9 * t))
        ey.put((-.3, -.6), .75, lt - 4.4, -.1)
        dolly(ease(u), (-.45, .55, .55), (.35, -.35, .75), (.0, 6, 1.15), (.32, 6, 2.35), lerp(24, 20, ease(seg(u, .3, .8))), (-.05, .05))
        return {}
    return anim


def s_kept(S, T):
    """At the fork a shelf with a sign of an egg: cloakroom; one after another the travellers put their egg down on it and go on, lighter, whistling; the last one, with a small flat tail, comes, looks at the shelf, at the egg, holds it tighter and goes the other way; behind him the shelf bends and all the eggs roll after."""
    P.air("dino54", 1.9)
    h = patch(-.05, 146, amp=.45, flat=10, cols=(6, 3, 7, 5, 0, 1))
    tree((4.9, 11, 0), 1.7, 2)
    tree((-5.6, 13, 0), 2.0, 1)
    for q in (-1, 1):
        cyl(O.WOOD(1), None, (.35 + q * 1.25, 6.9, .75), .05, 1.5)
    SF = hb(O.WOOD(1), None, (.35, 6.8, .70), (1.35, .28, .035), bevel=.012)
    SG = K.empty("sgn", (.35, 6.9, 1.62))
    hb(O.WOOD(2), SG, (0, 0, 0), (.95, .05, .30), bevel=.03)
    for k in range(3):
        ball(IVOR(), SG, (-.45 + .45 * k, -.06, 0), (.105, .02, .14))
    AN = [_anc(i) for i in range(4)]
    EG = [egg(None, .95) for _ in range(5)]
    p = Plat()
    WL_ = [(K.tube("nte", [(0, 0, 0), (0, 0, .15), (.07, 0, .12)], .010, BRAS(), None), ball(BRAS(), None, (0, 0, -30), (.030, .018, .024)), i) for i in range(3)]
    keylight(1.5, (0, 1.6, 1.9))

    def anim(t, lt, u):
        for i, (e, ey, T_) in enumerate(AN):
            a = .02 + .13 * i
            c = seg(u, a - .02, a + .10)
            g = seg(u, a + .15, a + .42)
            sx = -.45 + .52 * i
            x = lerp(-3.0, sx, c) if g == 0 else lerp(sx, 4.0, g)
            y = 6.15 - .10 * i
            hp = abs(math.sin(10 * t + i)) * (0 < c < 1 or 0 < g < 1)
            e.scale = (1.9,) * 3
            st = ease(seg(u, a + .09, a + .12)) * (1 - ease(seg(u, a + .14, a + .16)))
            e.location = (x, y, h(x, y) + .03 + .10 * hp * (1 + (g > 0)))
            e.rotation_euler = (-.55 * st, 0, lerp(PI / 2, PI, st) if g == 0 else PI / 2)
            ey.put((.4, .2), .9 + .2 * (g > 0), 9, .3)
            T_.rotation_euler = (0, 0, .5 * math.sin(8 * t + i))
            o = EG[i]
            hd = e.matrix_basis @ Vector((0, -.30, .40))
            on = Vector((sx, 6.62, .84))
            q = seg(u, a + .10, a + .14)
            rl = seg(u, .84, 1.12)
            o.location = hd.lerp(on, q)
            if rl > 0:
                w = max(0, rl * 1.5 - .10 * (3 - i))
                o.location = on + Vector((-1.9 * w, -1.5 * min(w, .6), -min(.72, 2.2 * w * w)))
                o.rotation_euler = (0, -9 * w, 0)
            if u < a - .02:
                e.location = o.location = (0, 0, -30)
        SF.rotation_euler = (0, -.10 * ease(seg(u, .82, .88)), 0)
        g1 = ease(seg(u, .50, .66))
        g2 = ease(seg(u, .82, 1.0))
        px = lerp(-3.1, -.55, g1) if g2 == 0 else lerp(-.55, -1.65, g2)
        lk = ((.8, .4) if u < .72 else (0, -.8)) if g2 == 0 else (-.4, 0)
        wk = (0 < g1 < 1) or g2 > 0
        p.put(t, (px, 5.15, .02 + .02 * abs(math.sin(9 * t)) * wk), .35 if g2 == 0 else -.75, 1.75, lk, 1.0, lt - 5.6, .6, tail=.4, pitch=-.80, nod=.60, swim=.4 * wk)
        EG[4].location = p.E.matrix_basis @ Vector((0, -.12, -.09))
        for o, bl, i in WL_:
            q = (.7 * t + i / 3) % 1
            on = .16 < u < .80
            c = Vector((lerp(1.0, 3.2, seg(u, .16, .8)) + .15 * math.sin(6 * q), 6.0, 1.05 + .7 * q))
            o.location = c if on else (0, 0, -30)
            bl.location = c + Vector((-.03, 0, 0)) if on else (0, 0, -30)
        dolly(ease(u), (.75, .85, 1.15), (-.45, 1.15, 1.35), (.35, 6, 1.02), (-.25, 6, .98), lerp(22, 25, u), (.05, -.05))
        return {}
    return anim


def s_original(S, T):
    """A gallery at night, a spotlight, a golden frame, in it he: he steps halfway out over the edge; left and right hang copies: a duck with a glued-on tail, a beaver with a paper bill, a sock with fur: one after another they fall off the wall; Burghi salutes."""
    P.air("muse54", 1.7)
    hb(K.pbr("h_flr", (.24, .125, .048), .45, bump=.3, bscale=9, coat=.35, col2=(.31, .17, .065), cscale=1.4), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    hb(FELT(2), None, (0, 7.8, 2.4), (9, .06, 2.5), bevel=0)
    hb(O.WOOD(1), None, (0, 7.72, .14), (9, .06, .16), bevel=.02)

    def frame(x, z_, w, hh, m, par=None):
        E = K.empty("frm", (x, 7.62, z_), par)
        hb(FELT(6 if w > .8 else 7), E, (0, .04, 0), (w, .02, hh), bevel=0)
        for q in (-1, 1):
            hb(m, E, (q * w, 0, 0), (.07, .07, hh + .07), bevel=.03)
            hb(m, E, (0, 0, q * hh), (w + .07, .07, .07), bevel=.03)
            for a in (-1, 1):
                ball(m, E, (q * w, -.06, a * hh), (.10, .05, .10))
        return E
    frame(.35, 1.55, .95, .85, BRAS())
    p = Plat()
    FS = []
    for i, x in enumerate((-1.75, 2.35, 3.55)):
        E = frame(x, 1.75, .45, .50, O.WOOD(1))
        if i == 0:
            d = Duck(E)
            ball(K.pbr("h_fd", (.16, .075, .028), .95, bump=1.6, bscale=36), E, (.30, -.20, -.22), (.16, .04, .10), (0, -.4, 0))
        elif i == 1:
            d = Beaver(E)
            K.mesh("pbl", [(-.13, -.36, .20), (.13, -.36, .20), (.15, -.58, .16), (-.15, -.58, .16)], [(0, 1, 2, 3)], PAPER(), E, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .02
        else:
            d = None
            K.tube("sck", [(0, -.05, .30), (0, -.06, .0), (-.05, -.10, -.16), (-.22, -.12, -.20)], .115, FELT(5), E)
            for q in (-1, 1):
                button(E, (-.10 + q * .055, -.20, -.02), .035, 1)
        FS.append((E, d, i, x))
    LI = K.light("SPOT", (.35, 3.8, 4.6), 760, (1, .84, .56), .3)
    LI.rotation_euler = (.88, 0, 0)
    b, TH = burghi()
    keylight(1.2, (0, 1.6, 1.8))

    def anim(t, lt, u):
        o = ease(seg(u, .10, .34))
        p.put(t, (.35, lerp(7.42, 7.05, o), .82 + .02 * math.sin(3 * t)), .25 * math.sin(1.4 * t) * (1 - o), 1.75, (0, .1), .9, lt - 2.8, .7, tail=.4, pitch=-.95, nod=.75, yaw=.15 * math.sin(2 * t))
        for E, d, i, x in FS:
            a = .44 + .10 * i
            wb = .06 * math.sin(22 * t) * (a - .05 < u < a)
            f = max(0, u - a) * 6
            E.location.z = max(.52, 1.75 - 2.6 * f * f)
            E.location.y = 7.62 - .25 * min(1, f)
            E.rotation_euler = (-.16 * min(1, f * 1.4) * (f > .6), wb + (.5 - .3 * i) * min(1, f), 0)
            if d:
                d.put(t, (0, -.08, -.42), 0, .72, (0, -.7 * (f > 0)), .9 + .4 * (f > 0), 9, .8 * (f > 0) - .2)
        sl = ease(seg(u, .72, .80))
        bu(T, t, lt, b, -.95, 4.95, .55 * (1 - .4 * sl), z=.02, look=(.6, .3), wide=1.1 + .3 * o, brow=.6, tilt=.04 * math.sin(3 * t), arms=(1.5, lerp(1.6, 2.85, sl)), blink=lt - 3.4)
        dolly(ease(u), (-.85, .75, 1.35), (.75, 1.35, 1.55), (-.05, 6, 1.35), (.35, 6, 1.38), lerp(20, 24, u), (.05, -.05))
        return {}
    return anim


def s_five(S, T):
    """On the empty road, in the low sun, five walk side by side towards us like heroes of a film: he in the middle, on both sides two and two brothers full of pins with long thin noses; behind them tumble threads in the wind; the five stop, all blink at once."""
    P.air("dino54", 2.0)
    h = patch(-.05, 148, amp=.5, flat=13, cols=(6, 3, 7, 5, 0, 1))
    ribbon("rod", [(.10, 1.0 + .6 * i, h(.10, 1.0 + .6 * i) + .035) for i in range(34)], 5.0, FELT(1), None, (0, 0, 1), False)
    stitches([[(.10 + s * 2.35, 1.0 + .6 * i, h(.1, 1.0 + .6 * i) + .055) for i in range(34)] for s in (-1, 1)], THR(0), .22, .16, .035, .022)
    stitches([[(.10, 1.0 + .6 * i, h(.1, 1.0 + .6 * i) + .055) for i in range(34)]], THR(4), .40, .35, .05, .022)
    button(None, (.10, 25, 2.4), 2.5, 1)
    for x, y, s in ((-4.6, 10, 1.5), (4.9, 11, 1.7), (-6.5, 15, 2.0), (6.8, 16, 2.1)):
        tree((x, y, h(x, y)), s, int(x))
    p = Plat()
    QU = [Quill(i, 3 + i) for i in range(4)]
    TB = []
    r = random.Random(5)
    for k in range(3):
        E = K.empty("tum", (0, 0, 0))
        for j in range(5):
            ring(THR((1, 0, 4)[k]), E, (0, 0, 0), .20, .012, (r.uniform(0, 3), r.uniform(0, 3), 0))
        TB.append((E, k))
    PF = Puff(16, (.46, .36, .20), .35, 148)
    keylight(1.7, (0, 1.6, 1.9))

    def anim(t, lt, u):
        g = seg(u, .0, .74)
        y = lerp(11.8, 5.35, g)
        wk = 1. if g < 1 else 0
        bl = lt - 5.35
        p.put(t, (.10, y - .25, .06 + .03 * abs(math.sin(8 * t)) * wk), .06 * math.sin(8 * t) * wk, 1.75, (0, .1), .8, bl, -.4, tail=.4, swim=.5 * wk)
        for i, qd in enumerate(QU):
            x = .10 + (-1.95, -1.0, 1.0, 1.95)[i]
            qd.put(t + .2 * i, (x, y + .28 * abs(i - 1.5), .06), .05 * math.sin(8 * t + i) * wk, 1.55 + .08 * (i % 2), (0, .1), bl, yaw=.10 * math.sin(1.3 * t + i), walk=wk)
        for E, k in TB:
            q = (.16 * t + k / 3) % 1
            E.location = (lerp(-5.5, 5.5, q), 9.0 + 2.2 * k, .28 + .35 * abs(math.sin(7 * PI * q)))
            E.rotation_euler = (0, 26 * q, .4 * k)
        PF.put((.55 * t) % 1 if wk else 1.3, (.10, y + .6, .1), 1.2)
        dolly(ease(u), (.45, .15, .65), (-.35, .55, 1.05), (.18, 6, 1.02), (.02, 6, .72), lerp(24, 20, u), (.05, -.05))
        return {}
    return anim


def s_sorry(S, T):
    """Quiet: Burghi takes the big scissors from the first scene, ties the blades together with a bow, lays them at the feet of the animal; kneels, takes off his thimble; the animal looks at it for a long time, then lays its bill on his head; the thimble goes on the animal's head: too big, down to the bill; both laugh; Ziad blows his nose in a piece of cloth."""
    P.air("eve54", 1.6)
    shop(0, 8.7, 149)
    p = Plat()
    b, TH = burghi()
    SC = Sciss(None, 0)
    BW = K.empty("bow", (0, 0, 0))
    for q in (-1, 1):
        K.tube("bow", [(0, 0, 0), (q * .10, 0, .07), (q * .17, 0, .0), (q * .10, 0, -.06), (0, 0, 0)], .022, FELT(1), BW)
        K.tube("bow", [(0, 0, 0), (q * .06, 0, -.10), (q * .12, 0, -.18)], .018, FELT(1), BW)
    ball(FELT(1), BW, (0, 0, 0), (.035, .03, .035))
    hat = thimble(None, (0, 0, -30), .92)
    cushion(None, (.75, 5.45, .0), 1.75, 4, 0)
    z = ziad()
    HK = K.mesh("hky", [(x, .02 * math.sin(20 * x + 14 * y), y) for y in np.linspace(-.13, .13, 7) for x in np.linspace(-.12, .12, 7)], OK.grid(7, 7), FELT(4), None)
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        k = ease(seg(u, .06, .22))
        lay = ease(seg(u, .10, .26))
        SC.put(Vector((-.45, 4.75, 1.0)).lerp(Vector((.0, 4.45, .06)), lay), (lerp(0, -PI / 2 + .03, lay), 0, lerp(0, .9, lay)), .95, 0)
        d = SC.E.rotation_euler.to_matrix()
        BW.location = Vector(SC.E.location) + d @ Vector((0, -.05, .22))
        BW.rotation_euler = SC.E.rotation_euler
        tk = ease(seg(u, .30, .42))
        pt = ease(seg(u, .66, .78))
        lf = seg(u, .80, .84)
        hk = ease(seg(u, .46, .56)) * (1 - ease(seg(u, .60, .66)))
        bx = -.62
        nb = .20 * k * (1 - lf)
        bu(T, t, lt, b, bx, 5.15, .95, z=.02 - .38 * k + .02 * abs(math.sin(14 * t)) * lf, look=(.7, .3 * (1 - k) - .5 * k * (tk < .5) + .3 * tk), wide=1.0 + .2 * tk, brow=1.0 - .4 * lf, tilt=.05 * math.sin(16 * t) * lf, nod=nb, arms=(1.4, lerp(1.6, 2.1, max(tk, pt)) if u < .80 else 1.6), blink=lt - 4.0)
        TH.scale = (1e-3,) * 3 if u > .31 else (.95,) * 3
        h0 = Vector((bx, 5.15, 1.66))
        h1 = Vector((bx + .62, 4.75, 1.02))
        p.put(t, (.75, 5.45, .38), -.70 if u < .44 else -.70 - .15 * hk, 1.75, (-.3, -.2) if u < .46 else (-.4, .1), .9 if u < .78 else .05, lt - 9, .7, tail=.25 + .3 * lf, pitch=-.55 - .03 * math.sin(14 * t) * lf, nod=.35 + .20 * hk, bob=.10 * hk, open=.6 * lf * abs(math.sin(9 * t)))
        pm = p.E.matrix_basis @ (Vector(p.H.location) + Vector((0, -.02, .05)))
        hat.location = (h0.lerp(h1, tk).lerp(pm, pt) + Vector((0, 0, .25 * math.sin(PI * pt)))) if u > .31 else (0, 0, -30)
        hat.rotation_euler = (-.25 * pt, .10 * math.sin(14 * t) * lf, 0)
        hat.scale = (.92 + .10 * pt,) * 3
        z.location = (2.35, 6.05, 0)
        nz = ease(seg(u, .60, .70))
        zi(T, t, z, (lerp(.22, .05, nz), lerp(-.30, -.31, nz), lerp(1.05, 1.42, nz), -.9, .2), (lerp(-.22, -.05, nz), lerp(-.30, -.31, nz), lerp(1.05, 1.42, nz), -.9, .2), 1, yaw=-.50, pitch=.05 + .06 * math.sin(20 * t) * (.72 < u < .80), brows=1.0, blink=lt - 2.9)
        HK.location = z.matrix_basis @ Vector((0, -.36, lerp(1.05, 1.46, nz)))
        dolly(ease(u), (-.75, 1.05, 1.15), (.55, 1.45, 1.25), (-.10, 6, .98), (.15, 6, .98), lerp(23, 27, u), (-.05, .05))
        return {}
    return anim
