"""FILM 43, scene 12: clocks in the stone.

Lines: 0 Z we are not finished yet! we have a witness from northern China! | 1 B a witness?! this is a stone, Ziad! | 2 Z inside it are small clocks... that start when it cools! | 3 B and when does the stone cool? | 4 Z when the rock above it is lost! | 5 B understood! like me when you pull the blanket off me! | 6 Z and its clocks say: it began two billion years ago! | 7 B two billion?! before the ice and the wall?! | 8 Z yes! gather them all, Burghi... I know who did it!"""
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
    from milpa import glow
    import strata as S0
    from strata import ROCK, SCHIST, Bill, Book, Cliff, Eyes, Heat, Ice, Paper, River, crumbs, dirham, hb, keylight, strata
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "PNAS 2026"), (2, 2, "PNAS 2026"), (6, 6, "PNAS 2026")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_crate)), dict(t0=w(1) - .3, f=live(s_stone)), dict(t0=w(2) - .3, f=live(s_inside)), dict(t0=w(3) - .3, f=live(s_wait)),
            dict(t0=w(4) - .3, f=live(s_layers)), dict(t0=w(5) - .3, f=live(s_blanket)), dict(t0=w(6) - .3, f=live(s_dial)), dict(t0=w(7) - .3, f=live(s_line)),
            dict(t0=w(8) - .3, f=live(s_letters))]


class Witness:
    """The stone from China: a round grey-green boulder with crystals, eyes, a tuft of moss and one tiny pine on top. put(t, loc, yaw, look, wide, blink, brow, open): open 0..1 swings the front aside; behind it are the clocks."""

    def __init__(self, s=1., par=None, hat=True, clocks=True):
        E = self.E = K.empty("wit", (0, 0, 0), par)
        E.scale = (s,) * 3
        self.m = K.pbr("s_wst", (.17, .165, .105), .75, bump=1., bscale=6, col2=(.30, .23, .12), cscale=2.4)
        self.D = K.empty("wid", (-.40, -.16, .42), E)
        n, k = 72, 40
        r = np.random.default_rng(6)
        p = r.uniform(0, 6, 5)

        def pt(la, lo):
            q = 1 + .06 * math.sin(3 * lo + p[0]) * math.cos(la) + .05 * math.sin(4 * la + p[1]) + .035 * math.sin(5 * lo + 3 * la + p[2])
            return (.50 * q * math.cos(la) * math.sin(lo), -.44 * q * math.cos(la) * math.cos(lo), .44 + .44 * q * math.sin(la))
        v = [pt(-PI / 2 + PI * j / (k - 1), -PI + 2 * PI * i / n) for j in range(k) for i in range(n)]
        FB, FF = [], []
        for j in range(k - 1):
            for i in range(n):
                la, lo = -PI / 2 + PI * (j + .5) / (k - 1), -PI + 2 * PI * (i + .5) / n
                f = (j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i)
                (FF if (la / .72) ** 2 + (lo / .95) ** 2 < 1 else FB).append(f)
        back = K.mesh("wst", v, FB, self.m, E)
        back.modifiers.new("s", "SOLIDIFY").thickness = .05
        fr = K.mesh("wsf", [tuple(Vector(q) - Vector((-.40, -.16, .42))) for q in v], FF, self.m, self.D)
        fr.modifiers.new("s", "SOLIDIFY").thickness = .05
        ball(mat("s_wsi", (.045, .030, .018), .9), E, (0, .02, .44), (.46, .40, .41))
        rr = random.Random(5)
        for i in range(12):
            a, z_ = rr.uniform(.9, 2 * PI - .9), rr.uniform(.25, .75)
            q = Vector((.47 * math.sin(a), -.41 * math.cos(a), z_))
            c = K.prim("cone", "cry", K.pbr("s_cr%d" % (i % 3), ((.55, .34, .07), (.12, .34, .20), (.60, .52, .30))[i % 3], .08, coat=1., sss=.2), E, loc=tuple(q), radius1=.045, radius2=.010, depth=.16, vertices=6)
            c.rotation_euler = (q - Vector((0, 0, .44))).to_track_quat("Z", "Y").to_euler()
        self.Y = S0.Eyes(self.D, (.40, -.315, .10), 1.15, gap=.11, brow=K.pbr("s_wbr", (.09, .075, .045), .8))
        self.CK = []
        if clocks:
            for i, (x, z_, q) in enumerate(((-.16, .56, .095), (.05, .62, .075), (.20, .50, .085), (-.06, .40, .110), (-.24, .36, .060), (.13, .30, .075), (.28, .34, .050), (-.12, .22, .055), (.02, .75, .045))):
                self.CK.append(_clock(E, (x, -.42 + 1.2 * (x * x + (z_ - .45) ** 2) * .6, z_), q, i))
        if hat:
            gr = mat("s_grs", (.13, .20, .060), .9, bump=1., bscale=20)
            for i in range(14):
                a = 2.4 * i
                ball(gr, E, (.055 * math.sqrt(i) * math.cos(a), .05 * math.sqrt(i) * math.sin(a), .905 - .006 * i), (.075, .070, .045))
            for x, s_ in ((.04, 1.), (-.10, .6), (.14, .5)):
                K.prim("cone", "pin", gr, E, loc=(x, 0, .93 + .13 * s_), radius1=.055 * s_, radius2=.003, depth=.26 * s_, vertices=12)

    def put(self, t, loc, yaw=0., look=(0, 0), wide=.6, blink=9., brow=.2, open=0., tick=0., tilt=0.):
        self.E.location, self.E.rotation_euler = loc, (0, tilt, yaw)
        self.D.rotation_euler = (0, 0, -1.95 * open)
        self.Y.put(look, wide, blink, brow)
        for i, (C, a, b) in enumerate(self.CK):
            _tick(self.CK[i], tick * (1 + .1 * i) + i)


def _clock(par, loc, r, i=0):
    """A small clock with a face of ivory. Returns (E, hand, hand)."""
    E = K.empty("clo", loc, par)
    cyl((O.BRASS(), GOLD(), K.pbr("s_cop", (.50, .20, .075), .22, metal=.9))[i % 3], E, (0, 0, 0), r, r * .5, (PI / 2, 0, 0))
    cyl(S0.CREAM(), E, (0, -r * .27, 0), r * .84, r * .06, (PI / 2, 0, 0))
    for j in range(12):
        a = 2 * PI * j / 12
        hb(S0.INK(), E, (r * .70 * math.sin(a), -r * .32, r * .70 * math.cos(a)), (r * .02, r * .015, r * (.10 if j % 3 == 0 else .05)), (0, a, 0), bevel=0)
    H_ = []
    for ln, w in ((.42, .045), (.62, .030)):
        g = K.empty("clh", (0, -r * .36, 0), E)
        hb(S0.TOM() if ln > .5 else S0.INK(), g, (0, 0, r * ln / 2), (r * w, r * .02, r * ln / 2), bevel=0)
        H_.append(g)
    return E, H_[0], H_[1]


def _tick(c, a):
    c[1].rotation_euler, c[2].rotation_euler = (0, a / 12, 0), (0, a, 0)


def s_crate(S, T):
    """Night in the library; a crate with straw and a parcel string stands on the desk; a claw hammer, crack; the crane from the tower has come along and bows; the sides fall away: in the straw sits the witness, moss on his head."""
    S0.library(1.0)
    hb(S0.WAL(0), None, (.15, 2.85, .30), (1.15, .62, .30), bevel=.03)
    C = K.empty("crt", (.15, 2.85, .62))
    w = S0.WAL(2)
    SD = []
    for i, (x, y, rz) in enumerate(((0, -.55, 0), (0, .55, PI), (.62, 0, PI / 2), (-.62, 0, -PI / 2))):
        g = K.empty("crs", (x, y, 0), C)
        g.rotation_euler = (0, 0, rz)
        q = .62 if i < 2 else .55
        for j in range(5):
            hb(w, g, (0, 0, .11 + .21 * j), (q, .018, .095), bevel=.008)
        for xx in (-q + .07, q - .07):
            hb(w, g, (xx, -.030, .53), (.06, .014, .52), bevel=.006)
        SD.append((g, rz))
    LD = K.empty("crl", (0, 0, 1.09), C)
    for j in range(5):
        hb(w, LD, (0, -.44 + .22 * j, 0), (.66, .10, .018), bevel=.008)
    r = random.Random(3)
    sm = K.pbr("s_stw", (.52, .36, .13), .8, bump=1., bscale=30)
    for i in range(110):
        a, d = r.uniform(0, 2 * PI), r.uniform(.3, .58)
        o = cyl(sm, C, (d * math.cos(a), d * .85 * math.sin(a), .05 + .22 * r.random()), .008, r.uniform(.12, .3), (r.uniform(0, 3), r.uniform(0, 3), 0), n=6)
        del o
    W = Witness(1.0, None, True, False)
    z = S0.ziad()
    HM = K.empty("ham", (0, 0, 0))
    cyl(S0.WAL(1), HM, (0, 0, -.13), .015, .30)
    hb(IRON(), HM, (0, 0, .04), (.09, .025, .025), bevel=.008)
    from f4306_phones import Keeper
    k = Keeper("crane", 1.0)
    keylight(1.2, (0, 2.8, 1.2))

    def anim(t, lt, u):
        hit = abs(math.sin(9 * lt)) if u < .32 else 0
        f = [seg(u, .34 + .03 * i, .50 + .03 * i) ** 2 for i in (0, 1, 2, 3)]
        for (g, rz), q in zip(SD, f):
            g.rotation_euler = Matrix.Rotation(rz, 3, "Z").to_euler()
            g.rotation_euler = (Matrix.Rotation(rz, 3, "Z") @ Matrix.Rotation(1.50 * q, 3, "X")).to_euler()
        l_ = seg(u, .32, .52)
        LD.location = (.5 * l_ + 1.2 * l_ * l_, .3 * l_, 1.09 + 1.6 * l_ - 2.9 * l_ * l_)
        LD.rotation_euler = (.6 * l_, 2.5 * l_, 0)
        C.location.x = .15 + .010 * math.sin(50 * lt) * (u < .34)
        W.put(t, (.15, 2.85, .66), -.05, look=(.7 * math.sin(1.3 * t), .05), wide=lerp(.3, .8, seg(u, .55, .7)), brow=.4, blink=lt - .9)
        z.location = (-1.05, 2.95, 0)
        h = Vector((-.45, 2.45, 1.95 - .30 * hit)) if u < .33 else Vector((-.55, 2.45, 1.05))
        zi(T, t, z, (.55, -.42, h.z - .12, .4, .3), (-.24, -.28, 1.05, -.1, .1), 1, yaw=.45, pitch=.05, brows=.6, blink=lt - .8)
        HM.location, HM.rotation_euler = h, (0, .9 - .9 * hit, 0)
        k.put(t, (1.50, 3.25, 0), -.45, look=(-.6, 0), wide=.6, blink=lt - 1.2, brow=.4, wings=(.5, .5), nod=.6 * math.sin(PI * seg(u, .62, .86)), lean=-.35 * math.sin(PI * seg(u, .62, .86)))
        dolly(u, (1.1, -.55, 1.75), (-.20, -.45, 1.50), (.10, 3., 1.12), (.12, 3., 1.08), 24, (.06, -.05))
        return {}
    return anim


def s_stone(S, T):
    """Burghi knocks on the stone; shines his lamp in its eyes; holds out the microphone: silence; the stone blinks, very slowly, once; Burghi writes: said nothing."""
    S0.library(1.05)
    hb(S0.WAL(0), None, (.45, 2.85, .30), (.95, .62, .30), bevel=.03)
    W = Witness(1.05, None, True, False)
    b = S0.burghi()
    MC = K.empty("mic", (0, 0, 0))
    cyl(IRON(), MC, (0, 0, -.10), .020, .20)
    ball(O.BRASS(), MC, (0, 0, .03), .045)
    ring(IRON(), MC, (0, 0, .02), .045, .007)
    PD = K.empty("pad", (0, 0, -9))
    hb(S0.CREAM(), PD, (0, 0, 0), (.13, .006, .17), bevel=.004)
    LN = [K.tube("pdl", [(-.10 + .02 * i, -.010, .08 - .06 * j + .008 * math.sin(3 * i + j)) for i in range(11)], .004, S0.INK(), PD) for j in range(3)]
    SP = K.light("SPOT", (0, 0, 0), 60, (1, .86, .55), .04, (0, 0, -1), angle=34, blend=.6)
    SP.visible_glossy = False
    keylight(1.15, (0, 2.8, 1.2))

    def anim(t, lt, u):
        kn = abs(math.sin(12 * lt)) * (u < .24)
        bl = 1 - math.sin(PI * seg(u, .60, .84)) ** .5
        W.put(t, (.50, 2.85, .62), -.30, look=(-.5, .1), wide=.7, brow=.1, blink=9)
        W.Y.put((-.5, .1), .7, 9, .1)
        for q, w, p, h, li, br in W.Y.o:
            w.scale.z = .100 * 1.0 * max(.08, bl)
            p.scale.z = .044 * max(.08, bl)
            h.scale = ((.010 if bl > .5 else .0001),) * 3
        wr = seg(u, .84, .88)
        bu(T, t, lt, b, -.62, 2.55, lerp(.75, .55, wr), look=(.6 - .4 * wr, .1 - .6 * wr), wide=.9, brow=-.5 + .8 * wr, tilt=.10, arms=(1.2, lerp(1.35 + .4 * kn, 1.70, seg(u, .28, .36))), blink=lt - 1.)
        MC.location = (-.10, 2.34, 1.20) if .28 < u < .84 else (0, 0, -9)
        MC.rotation_euler = (0, 1.1, .3)
        PD.location = (-.30, 2.22, 1.02) if u > .84 else (0, 0, -9)
        for j, o in enumerate(LN):
            o.data.bevel_factor_end = seg(u, .85 + .045 * j, .90 + .045 * j)
        SP.location = (-.52, 2.35, 1.60)
        SP.rotation_euler = (Vector((.45, 2.45, 1.1)) - SP.location).to_track_quat("-Z", "Y").to_euler()
        dolly(u, (.85, -.35, 1.35), (-.25, -.25, 1.45), (.0, 2.8, 1.12), (-.05, 2.8, 1.14), 27, (.05, -.05))
        return {}
    return anim


def s_inside(S, T):
    """Ziad taps on the stone, and its front opens like the door of a cuckoo clock: inside, tight together, sit dozens of tiny clocks in crystals; they all stand still; a cold breath from Ziad: tick, one starts, tick tick, all."""
    S0.library(.85)
    hb(S0.WAL(0), None, (.35, 2.55, .42), (.80, .55, .42), bevel=.03)
    W = Witness(1.30, None, True, True)
    LI = K.light("POINT", (.35, 1.85, 1.45), 7, (1, .72, .36), .10)
    LI.visible_glossy = False
    r = random.Random(4)
    CR = [K.prim("cone", "cry", K.pbr("s_cr%d" % (i % 3), ((.55, .34, .07), (.12, .34, .20), (.60, .52, .30))[i % 3], .06, coat=1., sss=.2, emit=((1, .6, .15), (.2, .8, .4), (1, .85, .5))[i % 3], es=.18), W.E, loc=(.40 * math.cos(a) * q, -.20 - .10 * r.random(), .44 + .36 * math.sin(a) * q), rot=(PI / 2 + r.uniform(-.4, .4), r.uniform(-.5, .5), 0), radius1=.032, radius2=.004, depth=.14, vertices=6) for i, (a, q) in enumerate((2 * PI * j / 22, .80 + .16 * (j % 2)) for j in range(22))]
    del CR
    z = S0.ziad()
    PF = [(ball(frost.PUFF(.16), None, (0, 0, -9), .1), i / 10) for i in range(10)]
    keylight(1.05, (0, 2.6, 1.2))

    def anim(t, lt, u):
        o_ = ease(seg(u, .14, .32))
        st = lt * 1.0
        g = max(0, u - .56) / .44
        W.put(t, (.35, 2.55, .84), .10, look=(-.6, .1), wide=.7, brow=.4, blink=lt - .8, open=o_)
        for i, c in enumerate(W.CK):
            go = max(0, u - .56 - .035 * i) * (lt / max(u, 1e-6))
            _tick(c, 1.7 * i + math.floor(go * 4 * (1 + .12 * i)) * .52)
            c[0].rotation_euler = (0, .10 * math.sin(16 * t + i) * (go > 0), 0)
        z.location = (-1.12, 2.55, 0)
        tp = abs(math.sin(9 * lt)) * (u < .14)
        zi(T, t, z, (.58, -.34 + .05 * tp, 1.30, .4, .2), (-.24, -.28, 1.05, -.1, .1), 1, yaw=.62, pitch=.06, lean=.08 * seg(u, .44, .54), brows=.8, blink=lt - .8)
        for o, p in PF:
            f = (p + 1.0 * lt) % 1
            o.location = (-.80 + 1.05 * f, 2.18, 1.46 - .10 * f + .04 * math.sin(9 * p + 5 * f)) if .46 < u < .62 else (0, 0, -9)
            o.scale = (.03 + .10 * f,) * 3
        LI.data.energy = 7 * o_ + 5 * g
        dolly(u, (-.55, -.15, 1.55), (.40, .55, 1.42), (-.1, 2.6, 1.30), (.30, 2.55, 1.32), 27, (-.05, .04))
        return {}
    return anim


def s_wait(S, T):
    """Burghi puts the stone in the fridge, a thermometer in its mouth, a stop watch in his claw, and sits down to wait; candles burn down, a cobweb grows from his hat to the lamp, a snail overtakes him."""
    S0.library(.95)
    FR = K.empty("frg", (.75, 3.35, 0))
    gm = K.pbr("s_grc", (.035, .20, .11), .3, coat=1., bump=.04)
    for a in ((0, .40, .90, .60, .03, .90), (-.57, 0, .90, .03, .42, .90), (.57, 0, .90, .03, .42, .90), (0, 0, .04, .60, .42, .04), (0, 0, 1.78, .60, .42, .04)):
        hb(gm, FR, a[:3], a[3:], bevel=.015)
    hb(S0.CREAM(), FR, (0, .36, .90), (.55, .01, .85), bevel=0)
    hb(S0.CREAM(), FR, (0, 0, .42), (.54, .36, .015), bevel=0)
    FD = K.empty("frd", (.60, -.42, .90), FR)
    hb(gm, FD, (-.58, 0, 0), (.58, .05, .87), bevel=.03)
    hb(O.BRASS(), FD, (-1.05, -.08, .10), (.02, .02, .18), bevel=.008)
    FD.rotation_euler = (0, 0, 1.75)
    LI = K.light("AREA", (.75, 3.1, 1.70), 16, (.85, .95, .70), .5, (.75, 3.3, .4))
    LI.visible_glossy = False
    W = Witness(.92, None, False, False)
    TH = K.empty("thm", (0, 0, 0))
    cyl(K.pbr("s_gls", (.75, .80, .66), .05, coat=1.), TH, (0, 0, .12), .016, .30)
    RD = cyl(S0.TOM(), TH, (0, -.012, .10), .008, .22)
    b = S0.burghi()
    hb(S0.WAL(1), None, (-.62, 2.85, .20), (.24, .24, .20), bevel=.02)
    SW = _clock(None, (0, 0, 0), .11, 0)
    cr = S0.CREAM()
    CN = []
    for i in range(3):
        x = -1.55 + .22 * i
        cyl(O.BRASS(), None, (x, 3.05 + .12 * (i % 2), .82), .07, .02)
        CN.append((cyl(cr, None, (x, 3.05 + .12 * (i % 2), .9), .024, .30), ball(glow("s_flm", (1, .55, .14), 7.), None, (x, 3.05 + .12 * (i % 2), 1.2), (.013, .013, .03)), i))
    hb(S0.WAL(0), None, (-1.33, 3.10, .78), (.42, .25, .03), bevel=.01)
    for x in (-1.68, -.98):
        cyl(S0.WAL(0), None, (x, 3.10, .38), .035, .76)
    WB = [K.tube("web", [(0, 0, 0)] * 8, .0028, cr, None) for _ in range(12)]
    SN = K.empty("sna", (0, 0, 0))
    K.tube("sna", [(-.13, 0, .012), (0, 0, .022), (.10, 0, .03), (.14, 0, .075)], .026, K.pbr("s_sna", (.36, .24, .09), .5, coat=.5), SN, [.4, 1., .9, .8])
    K.tube("snb", [(.075 * (1 - a / 13) * math.cos(a), 0, .085 + .075 * (1 - a / 13) * math.sin(a)) for a in np.linspace(0, 12, 60)], .026, K.pbr("s_snb", (.40, .12, .045), .3, coat=1.), SN, [1 - .8 * i / 59 for i in range(60)])
    for q in (-1, 1):
        K.tube("sna", [(.14, q * .012, .08), (.16, q * .025, .125)], .004, K.pbr("s_sna", (.36, .24, .09), .5), SN)
    keylight(1.1, (0, 2.8, 1.2))

    def anim(t, lt, u):
        W.put(t, (.75, 3.32, .44), -.35, look=(-.5, .1), wide=.5, brow=.5, blink=lt - .8, tilt=.012 * math.sin(40 * t) * u)
        TH.location, TH.rotation_euler = (.52, 2.86, .72), (.5, -.7, 0)
        RD.scale.z = lerp(.115, .04, u)
        bu(T, t, lt, b, -.62, 2.80, .22, z=.24, look=(.4, -.4 + .3 * math.sin(.9 * t)), wide=lerp(.9, .35, u), brow=lerp(.2, -.1, u), tilt=.05 + .10 * u, nod=.10 * u, arms=(.9, 1.75), blink=lt - 1.)
        SW[0].location, SW[0].rotation_euler = (-.10, 2.30, 1.18), (0, 0, .25)
        _tick(SW, 14 * lt)
        for c, f, i in CN:
            h = lerp(.30, .03, min(1, u * (1 + .12 * i)))
            c.scale.z = h / 2 if False else c.scale.z
            c.scale = (c.scale.x, c.scale.y, h / .30)
            c.location.z = .83 + h / 2
            f.location.z = .83 + h + .035
            f.scale = (.013, .013, .030 + .004 * math.sin(19 * t + i))
        for j, o in enumerate(WB):
            k = seg(u, .22 + .05 * j, .50 + .05 * j)
            a_ = Vector((-.50, 2.80, 1.70))
            c_ = Vector((.17, 3.0, 1.80))
            if j < 6:
                e = Vector((lerp(-.45, .15, j / 5), 2.9, 2.25 - .45 * abs(j - 2.5) / 2.5 * 0 + .10 * math.sin(2 * j)))
                p0 = a_.lerp(c_, .5) + Vector((0, 0, -.02))
                A.pts(o, [tuple(p0.lerp(e, k * i / 7)) for i in range(8)])
            else:
                q = (j - 5) / 7 * .42
                p0 = a_.lerp(c_, .5)
                A.pts(o, [tuple(p0 + Vector((q * k * math.cos(PI * i / 7), 0, q * 1.05 * k * math.sin(PI * i / 7)))) for i in range(8)])
        SN.location = (lerp(-1.9, 1.7, u), 2.12, .0)
        dolly(u, (-1.05, -.35, 1.45), (.35, -.55, 1.30), (-.05, 3., .98), (-.02, 3., .98), 25, (-.05, .05))
        return {}
    return anim


def s_layers(S, T):
    """Cut open: the stone lies deep under a tower of layers, red hot and asleep; wind, water and ice take one layer after another off; with every one it gets cooler and its clocks begin; at last it sticks its head out into the sun."""
    P.air("riv43", 1.15)
    n = 9
    LY = []
    zz = .72
    for i in range(n):
        h = (.24, .18, .26, .20, .24, .17, .25, .20, .22)[i]
        for q, (x, w) in enumerate(((.35, 2.2),)):
            o = hb(ROCK((3, 6, 0, 1, 5, 2, 4, 7, 3)[i]), None, (x, 3.75, zz + h / 2), (w, .85, h / 2), bevel=.03)
            LY.append((o, zz, h, i))
        zz += h
    for q in (-1, 1):                                                                     # the bed of dark rock, with a hollow for the witness
        hb(SCHIST(0), None, (.35 + q * 1.40, 3.75, .35), (.80, .85, .36), bevel=.03)
    hb(SCHIST(1), None, (.35, 4.35, .35), (.75, .25, .36), bevel=.02)
    hb(SCHIST(2), None, (.35, 3.75, .04), (2.2, .85, .05), bevel=.02)
    W = Witness(.80, None, False, True)
    HB_ = K.pbr("s_wht", (.40, .10, .025), .7, bump=1., bscale=6, col2=(.55, .20, .04), cscale=2.4, emit=(1, .27, .035), es=1.)
    for o in W.E.children_recursive:
        if o.type == "MESH" and o.data.materials and o.data.materials[0] == W.m:
            o.data.materials[0] = HB_
    em = HB_.node_tree.nodes["Principled BSDF"].inputs
    r = random.Random(4)
    CR = [(ball(ROCK(i), None, (0, 0, -9), r.uniform(.012, .045)), r.random(), r.uniform(-1, 1), r.uniform(.6, 1.6), r.uniform(-.7, .7)) for i in range(90)]
    GL = K.light("POINT", (.35, 2.9, .5), 14, (1, .36, .09), .2)
    GL.visible_glossy = False
    z = S0.ziad()
    K.mesh("pln", [(x, y, -.03 + .02 * math.sin(3 * x + y)) for y in np.linspace(-3, 50, 50) for x in np.linspace(-26, 26, 60)], OK.grid(60, 50), K.pbr("s_dun", (.62, .39, .145), .95, bump=.5, bscale=20, col2=(.72, .50, .21), cscale=.7), None)
    keylight(1.3, (0, 3, 1.2))

    def anim(t, lt, u):
        w = n * seg(u, .14, .80)
        top = .72
        for o, z0, h, i in LY:
            g = seg(w, n - 1 - i, n - i)
            o.scale = (2.2 * (1 - .05 * g), .85, max(.0001, h / 2 * (1 - g)))
            o.location.z = z0 + h / 2 * (1 - g) if g < .999 else -9
            if g < .999:
                top = max(top, z0 + h * (1 - g))
        c = seg(u, .20, .85)
        em["Emission Strength"].default_value = 1.1 * (1 - c) ** 1.5
        GL.data.energy = 14 * (1 - c)
        up = ease(seg(u, .82, .94))
        W.put(t, (.35, 3.45, .10 + .25 * up), 0, look=(.3 * math.sin(2 * t) * up, .4 * up), wide=.2 + .8 * up, brow=.2 + .5 * up, blink=0. if u < .55 else lt - 1.3)
        for o, p, x, v, y in CR:
            f = (p + 1.0 * lt) % 1
            o.location = (.35 + 2.1 * x + 1.6 * v * f, 3.4 + y, top + .5 * v * f - 2.0 * f * f)
            if not .14 < u < .80 or o.location.z < 0:
                o.location.z = -9
        z.location = (-1.95 + .25, 2.45, 0)
        zi(T, t, z, (.46, -.22, 1.40 - .35 * u, .4, .4 - .3 * u), (-.24, -.28, 1.05, -.1, .1), 1, yaw=.45, brows=.7, blink=lt - .8)
        dolly(u, (1.35, -1.05, 1.55), (-.25, -.75, 1.45), (.1, 3.4, 1.35), (.15, 3.4, .95), 24, (.06, -.05))
        return {}
    return anim


def s_blanket(S, T):
    """Burghi asleep in a hammock under seven blankets, a glowing cheek; Ziad pulls them off, one, two, three, seven: at the last one his alarm clock starts, his teeth chatter, and frost grows on his nose."""
    S0.library(.8)
    for q in (-1, 1):
        cyl(S0.WAL(0), None, (.10 + q * 1.55, 2.95, .85), .06, 1.7)
        K.tube("rop", [(.10 + q * 1.55, 2.95, 1.45), (.10 + q * 1.05, 2.95, .95)], .014, mat("s_rop", (.52, .38, .18), .95), None)
    HM = K.mesh("hmk", [(.10 + 1.08 * a, 2.95 + .42 * c, .62 + .34 * a * a + .22 * c * c) for c in np.linspace(-1, 1, 16) for a in np.linspace(-1, 1, 40)], OK.grid(40, 16), S0.CREAM(), None)
    HM.modifiers.new("s", "SOLIDIFY").thickness = .02
    BL = []
    for i in range(7):
        m = K.pbr("s_bk%d" % i, ((.035, .16, .090), (.50, .30, .070), (.36, .085, .035), (.030, .15, .14), (.60, .52, .34), (.22, .24, .075), (.42, .20, .06))[i], .9, bump=.7, bscale=26)
        o = K.mesh("blk", np.zeros((40 * 20, 3)), OK.grid(40, 20), m, None)
        o.modifiers.new("s", "SOLIDIFY").thickness = .03
        BL.append((o, i))
    b, z = S0.burghi(), S0.ziad()
    AC = _clock(None, (0, 0, 0), .13, 1)
    for q in (-1, 1):
        ball(O.BRASS(), AC[0], (q * .08, 0, .14), .045)
    hb(S0.WAL(1), None, (1.25, 2.35, .30), (.20, .20, .30), bevel=.02)
    fr = [(ball(mat("s_snw", (.78, .78, .64), .9, bump=.8, bscale=12, sss=.2), None, (0, 0, -9), .02), i) for i in range(12)]
    PF = [(ball(frost.PUFF(.2), None, (0, 0, -9), .1), i / 8) for i in range(8)]
    keylight(1.1, (0, 2.8, 1.2))

    def anim(t, lt, u):
        c0 = seg(u, .68, .72)
        ch = .014 * math.sin(60 * t) * c0
        bu(T, t, lt, b, -.42 + ch, 2.90, 0, z=.62, look=(0, 0), wide=lerp(.3, 1.4, c0), brow=lerp(.3, 1.1, c0), tilt=0, arms=(.7 + 1.1 * c0, .7 + 1.1 * c0), blink=0. if c0 < .5 else 9)
        b.rotation_euler = (0, 0, 0)
        # lying: the head to the left, the face to us
        b.location = (.62 + ch, 2.92, .84 + .02 * math.sin(1.6 * t))
        b.rotation_euler = (-.55, -1.32, 0)
        a, c = np.meshgrid(np.linspace(-1, 1, 40), np.linspace(-1, 1, 20))
        for o, i in BL:
            k = ease(seg(u, .64 - .08 * i, .74 - .08 * i))                                         # the topmost (6) goes first
            bx = .32 + .62 * a
            by = 2.92 + (.46 + .02 * i) * c
            bz = 1.10 + .042 * i + .05 * np.cos(2 * a) - .50 * c ** 4 + .03 * math.sin(1.6 * t) + .012 * np.sin(9 * a + i)
            fx = bx - 2.1 * k
            fz = bz + .7 * math.sin(PI * k) - .95 * k * k + .12 * np.sin(5 * a - 9 * t) * math.sin(PI * k)
            fy = by - .55 * k
            fz = np.maximum(.03 + .035 * (6 - i) + .05 * np.abs(np.sin(5 * a + 3 * c + i)), fz) if k > .5 else fz
            A.put(o, np.stack([fx, fy, fz], -1).reshape(-1, 3))
        w = (u - .10) / .64 * 8 % 1 if .10 < u < .74 else 0
        z.location = (-1.30, 2.70, 0)
        zi(T, t, z, (lerp(.55, .10, w), -.40, 1.25 + .10 * w, .2, .3), (lerp(.40, -.25, w), -.42, 1.15 + .10 * w, 0, .3), 1, yaw=.45, lean=lerp(.10, -.08, w), brows=.6, blink=lt - .8)
        rg = c0
        AC[0].location = (1.25 + .015 * math.sin(75 * t) * rg, 2.35, .74 + .03 * abs(math.sin(40 * t)) * rg)
        AC[0].rotation_euler = (0, .15 * math.sin(60 * t) * rg, -.15)
        _tick(AC, 20 * max(0, u - .70))
        bpy.context.view_layer.update()
        for o, i in fr:
            o.location = b.matrix_world @ Vector((.10 * math.cos(2.1 * i), -.31 + .01 * (i % 3), 1.02 + .035 * math.sin(3.3 * i))) if u > .76 else (0, 0, -9)
            o.scale = (.026 * seg(u, .76 + .01 * i, .84 + .01 * i) + .0001,) * 3
        for o, p in PF:
            f = (p + 1.4 * lt) % 1
            o.location = (-.50 - .25 * f, 2.45, 1.10 + .25 * f) if u > .72 else (0, 0, -9)
            o.scale = (.02 + .08 * f,) * 3
        dolly(u, (.95, -.55, 1.75), (-.25, -.55, 1.55), (.0, 2.9, 1.0), (-.05, 2.9, .98), 25, (.06, -.05))
        return {}
    return anim


def s_dial(S, T):
    """They stand inside the stone, small as fleas: over them clocks like full moons in a sky of crystals; all their hands run backwards, faster and faster, sparks fly; and all stop at once: 2, and nine golden zeros rise over the horizon."""
    P.air("lib43", .75)
    r = random.Random(6)
    n, m = 70, 40
    x, y = np.meshgrid(np.linspace(-12, 12, n), np.linspace(-3, 22, m))
    K.mesh("flr", np.stack([x, y, -.05 + .25 * np.sin(.8 * x + 1) * np.cos(.7 * y) * np.clip((y - 4) / 4, 0, 1)], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("s_wsf", (.10, .085, .050), .55, bump=1., bscale=4, col2=(.20, .15, .075), cscale=1.4, coat=.3), None)
    cm = [K.pbr("s_cy%d" % i, c, .05, coat=1., sss=.2, emit=e, es=.10) for i, (c, e) in enumerate((((.55, .34, .07), (1, .6, .15)), ((.10, .32, .19), (.2, .8, .4)), ((.60, .52, .30), (1, .85, .5))))]
    for i in range(80):
        q = -1 if i % 2 else 1
        xx, yy = q * r.uniform(2.4, 9), r.uniform(4, 17)
        h = r.uniform(.6, 3.2)
        o = K.prim("cone", "cry", cm[i % 3], None, loc=(xx, yy, h * .42), rot=(r.uniform(-.3, .3), -q * r.uniform(0, .45), 0), radius1=h * .16, radius2=h * .10, depth=h, vertices=6)
        tp = K.prim("cone", "cry", cm[i % 3], o, loc=(0, 0, h * .58), radius1=h * .10, radius2=.001, depth=h * .17, vertices=6)
        del tp
    CK = [(_clock(None, p, q, i), i) for i, (p, q) in enumerate((((.2, 10.5, 4.1), 1.75), ((-3.7, 11.5, 3.6), 1.15), ((4.0, 11.5, 4.4), 1.3), ((-6.6, 13.5, 5.6), 1.0), ((2.3, 13.5, 7.0), 1.0), ((-2.2, 14., 7.1), 1.15), ((6.9, 13.5, 3.0), .95)))]
    DG = [U.number(c, .46, GOLD(), None, (0, 0, -9)) for c in "2000000000"]
    SP = [(ball(glow("s_spk", (1, .62, .20), 6.), None, (0, 0, -9), .022), r.random(), r.uniform(0, 2 * PI), i % 7) for i in range(90)]
    LL = K.light("AREA", (0, 5.5, 5.5), 420, (1, .74, .38), 3., (0, 9, 2.5))
    LL.visible_glossy = False
    z = S0.ziad()
    keylight(1.2, (0, 3, 1.2))

    def anim(t, lt, u):
        h = .58
        s = min(u, h) / h
        a = -46 * s ** 2.2
        for c, i in CK:
            ov = .25 * math.exp(-9 * max(0, u - h) * 3) * math.sin(60 * (u - h)) if u > h else 0
            _tick(c, a * (1 + .13 * i) * (1 if u < h else 1) * (1 - (u > h)) + (ov + 2 * PI * 2 / 12 if u > h else 0))
            c[0].rotation_euler = (0, .03 * math.sin(30 * t + i) * s * (u < h), 0)
        for o, p, w, i in SP:
            f = (p + 1.8 * lt) % 1
            c = CK[i][0][0].location
            q = (1.75, 1.15, 1.3, 1., 1., 1.15, .95)[i] * (1 + .5 * f)
            o.location = (c.x + q * math.cos(w - 2 * f), c.y - .6, c.z + q * math.sin(w - 2 * f) - .6 * f * f) if .22 < u < h else (0, 0, -9)
        for i, o in enumerate(DG):
            k = ease(seg(u, h + .02 + .022 * i, h + .12 + .022 * i))
            x = -2.05 + .40 * i + .10 * ((i + 2) // 3)
            o.location = (x, 6.2, lerp(-1.0, .72, k) + .03 * math.sin(3 * t + i) * k)
        z.location = (-.95, 3.1, 0)
        k2 = seg(u, h, h + .06)
        zi(T, t, z, (.46, -.18, 1.45 + .1 * k2, .4, .5), (-.42, -.24, 1.10 + .30 * k2, -.3, .2 + .3 * k2), 1, yaw=.40, pitch=-.15, brows=.9, blink=lt - .8)
        dolly(u, (.9, -.55, .85), (-.15, -1.05, 1.15), (.05, 8, 2.35), (.0, 8, 2.05), 21, (.06, -.06))
        return {}
    return anim


def s_line(S, T):
    """A washing line right across the room, a time line: at the front end hangs the picture of the Ice, a bit behind that of the Wall; Burghi runs along it backwards with the picture of the witness, further and further, out of the room, over the hill, until the line ends."""
    P.air("day43", 1.2)
    K.mesh("lwn", [(x, y, .12 * math.sin(.35 * x) * math.cos(.3 * y) - .12) for y in np.linspace(-3, 60, 60) for x in np.linspace(-34, 34, 70)], OK.grid(70, 60), K.pbr("s_dun", (.62, .39, .145), .95, bump=.5, bscale=20, col2=(.72, .50, .21), cscale=.7), None)
    r = random.Random(5)
    for i in range(10):
        xx = -22 + 4.8 * i
        strata([(xx - 2.6, 20 + i % 3), (xx, 19.4 + i % 3), (xx + 2.6, 20.3 + i % 3)], -.2, r.uniform(1.4, 3.6), 8, 300 + i, .16, .6, rough=.2, step=.6)
    X = np.linspace(-9.5, 3.4, 12)
    PZ = []
    for i, x in enumerate(X):
        yy = 3.9 + .05 * (x - 3) ** 2 * .35
        cyl(S0.WAL(1), None, (x, yy, .80), .032, 1.75)
        PZ.append(Vector((x, yy, 1.62)))
    LN = []
    for i in range(len(PZ) - 1):
        LN += [PZ[i].lerp(PZ[i + 1], j / 8) + Vector((0, 0, -.09 * math.sin(PI * j / 8))) for j in range(8)]
    LN.append(PZ[-1])
    K.tube("lin", [tuple(p) for p in LN], .010, S0.CREAM(), None)

    def pic(kind):
        E = K.empty("pic", (0, 0, 0))
        hb(S0.CREAM(), E, (0, 0, -.30), (.23, .008, .28), bevel=.006)
        hb((K.pbr("s_pa", (.045, .15, .125), .7), K.pbr("s_pb", (.44, .27, .085), .7), K.pbr("s_pc", (.25, .06, .03), .7))[kind], E, (0, -.007, -.27), (.195, .004, .20), bevel=0)
        if kind == 0:
            K.prim("cone", "ici", K.pbr("s_ice", (.42, .60, .48), .12, coat=1.), E, loc=(0, -.016, -.28), radius1=.13, radius2=.04, depth=.30, vertices=8).scale = (1, .08, 1)
        elif kind == 1:
            for j in range(5):
                hb(ROCK(j), E, (0, -.018, -.43 + .068 * j), (.11 + .01 * (j % 2), .008, .032), bevel=.005)
        else:
            ball(K.pbr("s_wst", (.17, .165, .105), .75, bump=1., bscale=6, col2=(.30, .23, .12), cscale=2.4), E, (0, -.016, -.29), (.13, .012, .12))
        Y = S0.Eyes(E, (0, -.030, -.24), .42, gap=.10, brow=S0.INK())
        Y.put((0, 0), .8, 9, .3)
        for q in (-1, 1):
            hb(S0.WAL(2), E, (q * .15, -.012, .0), (.012, .014, .045), bevel=.004)
        return E
    P0, P1, P2 = pic(0), pic(1), pic(2)
    b = S0.burghi()
    PF = [(ball(frost.PUFF(.25), None, (0, 0, -9), .1), i / 12) for i in range(12)]
    keylight(1.35, (0, 3, 1.2))

    def yl(x):
        return 3.9 + .05 * (x - 3) ** 2 * .35

    def zl(x):
        i = min(len(X) - 2, max(0, int((x - X[0]) / (X[1] - X[0]))))
        f = (x - X[i]) / (X[1] - X[0])
        return 1.62 - .09 * math.sin(PI * f)

    def anim(t, lt, u):
        for E, x, i in ((P0, 2.45, 0), (P1, 1.85, 1)):
            E.location = (x, yl(x) - .02, zl(x))
            E.rotation_euler = (.10 * math.sin(2.4 * t + i), 0, .05 * math.sin(1.7 * t + i))
        s = ease(seg(u, .10, .86))
        x = lerp(1.25, -6.6, s)
        dn = seg(u, .86, .92)
        y = yl(x) - .55
        bu(T, t, lt, b, x, y, lerp(-1.0, .35, dn), z=.05 * abs(math.sin(9 * lt)) * (1 - dn), look=(-.4 + .5 * dn, .2), wide=lerp(1., 1.4, seg(u, .4, .8)), brow=lerp(.3, 1.1, seg(u, .4, .8)), tilt=-.16 * (1 - dn) * (u > .1), arms=(2.0, 1.8), blink=lt - 1.)
        px, pz = x - .42, 1.45
        P2.location = Vector((px, y - .18, pz)).lerp(Vector((x - .35, yl(x) - .02, zl(x - .35))), dn)
        P2.rotation_euler = (0, .12 * math.sin(9 * lt) * (1 - dn), -.2 * (1 - dn))
        for o, p in PF:
            f = (p + 1.3 * lt) % 1
            o.location = (x + .2 + .9 * f, y, .08 + .20 * f) if .1 < u < .86 else (0, 0, -9)
            o.scale = (.16 * math.sin(PI * f) + .001,) * 3
        cx = lerp(1.1, -4.3, ease(seg(u, .12, .92)))
        dolly(u, (cx + .5, -.45, 1.45), (cx + .5, -.25, 1.60), (cx, 4.0, 1.12), (cx, 4.2, 1.12), 23, (.05, -.05))
        return {}
    return anim


def s_letters(S, T):
    """Ziad writes invitations; a brass tube post swallows them, flop, flop, flop; they shoot out: to the river, who swallows his; to the ice, whose letter freezes to him; to the wall, on whose nose it lands; to the hot one, where it goes up in flames, and he reads it all the same."""
    P.air("lib43", 1.)
    S0.flags((16, 12), 3.6)
    strata([(-9, -2), (-5.6, 2.2), (-4.9, 6.2), (0, 6.9), (4.9, 6.2), (5.6, 2.2), (9, -2)], 0, 5.2, 15, 95, .12, .25, rough=.06)
    for i in range(3):                                                                  # walls between four boxes
        hb(S0.WAL(0), None, (-1.75 + 1.75 * i, 5.4, 1.35), (.045, .75, 1.35), bevel=.02)
    hb(S0.WAL(0), None, (0, 5.4, 2.72), (3.55, .75, .045), bevel=.02)
    for x in (-3.5, 3.5):
        hb(S0.WAL(0), None, (x, 5.4, 1.35), (.045, .75, 1.35), bevel=.02)
    CX = [-2.62, -.87, .87, 2.62]
    rv = River(.20)
    ic = S0.Ice((CX[1], 5.35, 0), 1.0)
    cl = S0.Cliff((CX[2], 5.35, 0), 1.0)
    ho = S0.Heat((CX[3], 5.35, 0), 1.15)
    for x in CX:
        S0.lamp(x, 5.0, 2.45, 20, .7, .2)
    for x in CX:                                                                        # tube post: a brass pipe to each box
        K.tube("tub", [(x, 5.0, 2.70), (x, 4.9, 3.2), (x * .6, 4.3, 3.45), (-.2, 3.4, 3.4), (-1.42, 2.9, 3.0), (-1.42, 2.75, 2.4)], .055, O.BRASS(), None)
    V.lathe("fun", [(.16, 0), (.08, .12), (.06, .3)], O.BRASS(), None, n=40).location = (-1.42, 2.75, 1.98)
    LT = []
    for i in range(4):
        E = K.empty("ltr", (0, 0, -9))
        hb(S0.CREAM(), E, (0, 0, 0), (.15, .008, .10), bevel=.004)
        K.tube("ltr", [(-.15, -.010, .10), (0, -.012, -.01), (.15, -.010, .10)], .004, S0.INK(), E)
        ball(S0.TOM(), E, (0, -.012, -.005), (.026, .010, .026))
        LT.append(E)
    FL = [(ball(glow("s_fr", (1, .45, .10), 5.), None, (0, 0, -9), .03), i / 14, math.sin(5 * i)) for i in range(14)]
    z = S0.ziad()
    dsk = hb(S0.WAL(1), None, (-1.95, 2.35, .80), (.42, .24, .025), bevel=.01)
    del dsk
    for x in (-2.3, -1.6):
        cyl(S0.WAL(1), None, (x, 2.35, .39), .03, .78)
    keylight(1.15, (0, 3, 1.2))

    def anim(t, lt, u):
        T0 = [.16, .24, .32, .40]
        for i, E in enumerate(LT):
            f = seg(u, T0[i] - .08, T0[i])
            g = seg(u, T0[i] + .05, T0[i] + .16)
            if u < T0[i]:
                E.location = Vector((-1.80, 2.22, .95)).lerp(Vector((-1.42, 2.74, 2.05)), ease(f)) if f > 0 else (0, 0, -9)
                E.rotation_euler = (0, 1.2 * f, 0)
            elif g <= 0:
                E.location = (0, 0, -9)
            else:
                tg = (Vector((CX[0], 4.70, 1.30)), Vector((CX[1] + .08, 4.86, .80)), Vector((CX[2], 4.86, 1.30)), Vector((CX[3], 4.70, .95)))[i]
                E.location = Vector((CX[i], 4.85, 2.55)).lerp(tg, g * g)
                E.rotation_euler = (0, .7 * math.sin(6 * g) + (0, .25, .1, 0)[i], 0)
                if i == 0 and u > T0[0] + .20:
                    s = seg(u, T0[0] + .20, T0[0] + .27)
                    E.location = tg.lerp(Vector((CX[0], 5.0, 1.15)), s)
                    E.scale = (max(.001, 1 - s),) * 3
                if i == 3:
                    E.scale = (max(.001, 1 - seg(u, .66, .86)),) * 3
        a = .06 * math.sin(3 * t)
        gu = math.sin(PI * seg(u, .36, .46))
        rv.put(t, [(CX[0] + .7, 5.6, .05), (CX[0] + .3, 5.3, .10), (CX[0] - .3, 5.3, .30), (CX[0] - .1 + a, 5.4, .75), (CX[0] + a, 5.3, 1.10), (CX[0] + a, 5.22, 1.48 + .08 * gu)], look=(.3, .3), wide=.8 + .5 * gu, brow=.6, blink=lt - .9, head=1.15 + .25 * gu)
        ic.put(t, None, .05, look=(.1, -.6 * seg(u, .4, .5)), wide=.8, brow=.6, blink=lt - 1.2, tilt=.04 * math.sin(9 * t) * seg(u, .4, .5))
        cl.put(t, None, 0, look=(0, .2), wide=.7, brow=-.4 + 1.2 * seg(u, .48, .54), blink=lt - .7, jaw=.6 * seg(u, .48, .54))
        ho.put(t, None, -.1, look=(-.2, -.2), wide=.8, brow=.6, blink=lt - 1.5, jaw=.4 * abs(math.sin(5 * t)) * (u > .6))
        for o, p, x in FL:
            g = (p + 1.6 * lt) % 1
            o.location = (CX[3] + .13 * x, 4.68, .95 + .38 * g) if .60 < u < .90 else (0, 0, -9)
            o.scale = (.045 * (1 - g) + .001, .03 * (1 - g) + .001, .08 * (1 - g) + .001)
        w = 1 if u < .42 else 0
        z.location = (-2.02, 2.85, 0)
        zi(T, t, z, (.54, -.14, (1.50 + .20 * math.sin(26 * u)) * w + (1.05 + .45 * seg(u, .5, .6)) * (1 - w), .3, .3), (-.24, -.26, 1.05, -.1, .1), 1, yaw=.40, brows=.8, blink=lt - .8)
        dolly(u, (-1.05, -.55, 1.55), (.35, -1.35, 1.65), (-.35, 4.2, 1.45), (.0, 4.6, 1.35), 23, (-.06, .05))
        return {}
    return anim
