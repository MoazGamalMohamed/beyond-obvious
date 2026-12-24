"""FILM 42, scene 6: stop the press!

Lines: 0 B so she stole her own children?! | 1 Z she stole nothing! she was sitting on them! | 2 B a mother! and we called her a thief! | 3 Z imagine: you hug your children... and they take your fingerprints! | 4 B stop the press! all we wrote is a lie! | 5 Z wait, Burghi! we need proof! | 6 B proof?! is the child not enough?! | 7 Z we want a picture of her... sitting on the eggs! | 8 B a picture from millions of years ago?! and who was the photographer?!"""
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
    import marac as L
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import plug as Q
    import punch as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import cam, live
    from milpa import glow
    import rishe as S0
    from rishe import FEA, TEAL, TOM, Chick, Nest, Rishe, egg, hb, keylight, page
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_pram)), dict(t0=w(1) - .3, f=live(s_sit)), dict(t0=w(2) - .3, f=live(s_rain)), dict(t0=w(3) - .3, f=live(s_prints)),
            dict(t0=w(4) - .3, f=live(s_brake)), dict(t0=w(5) - .3, f=live(s_wait)), dict(t0=w(6) - .3, f=live(s_scale)), dict(t0=w(7) - .3, f=live(s_frame)),
            dict(t0=w(8) - .3, f=live(s_who))]


def _boards():
    for i in range(-12, 13):
        hb(S0.WALN(i % 3), None, (.5 * i, 2.5, -.03), (.243, 5.0, .03), bevel=.006)


def _wall(col, y=5.2):
    hb(mat("e_ocw%d" % int(col[0] * 1000), col, .95, bump=.4, bscale=5, col2=tuple(c * .8 for c in col)), None, (0, y, 2.0), (6.5, .08, 2.6), bevel=0)


def s_pram(S, T):
    """A pram on big brass wheels, five eggs in it under a quilt; Rishe pushes it on tiptoe through a street of lamps; Burghi beside her as a policeman holds up a lantern; the lantern falls on a sign on the pram: an egg and a heart."""
    P.air("ngt42", .9)
    hb(K.pbr("e_cob", (.13, .10, .055), .6, bump=1., bscale=6, coat=.35), None, (0, 6, -.05), (12, 9, .05), bevel=0)
    r = random.Random(5)
    for i in range(9):
        h = r.uniform(1.6, 2.5)
        hb(K.pbr("e_hs%d" % (i % 3), ((.060, .11, .070), (.17, .075, .035), (.15, .12, .045))[i % 3], .9, bump=.4, bscale=5), None, (-7 + 1.75 * i, 7.0, h), (.84, .5, h), bevel=.03)
        for j in range(3):
            for q in (-1, 1):
                if r.random() < .6:
                    hb(glow("e_wn", (1, .56, .16), .7), None, (-7 + 1.75 * i + q * .38, 6.48, .9 + 1.05 * j), (.17, .012, .25), bevel=0)
    PR = K.empty("prm", (0, 0, 0))
    gn = K.pbr("e_prg", (.030, .16, .085), .3, coat=1.)
    a, c = np.meshgrid(np.linspace(0, 2 * PI, 60), np.linspace(0, 1, 20))
    K.mesh("prm", np.stack([.52 * np.sin(c * PI / 2) ** .7 * np.cos(a), .27 * np.sin(c * PI / 2) ** .7 * np.sin(a), .48 + .32 * c ** 1.3], -1).reshape(-1, 3), OK.grid(60, 20), gn, PR).modifiers.new("s", "SOLIDIFY").thickness = .025
    WH = []
    for x, q in ((-.34, .20), (.34, .20)):
        for y in (-.24, .24):
            W_ = K.empty("prw", (x, y, q), PR)
            ring(O.BRASS(), W_, (0, 0, 0), q, .014, (PI / 2, 0, 0))
            for i in range(4):
                cyl(O.BRASS(), W_, (0, 0, 0), .006, 2 * q, (0, PI * i / 4, 0))
            WH.append(W_)
    K.tube("prh", [(-.48, 0, .74), (-.78, 0, 1.02), (-.92, 0, 1.03)], .016, S0.INK(), PR)
    for i in range(5):
        egg(PR, (-.28 + .14 * i, -.02 + .05 * (-1) ** i, .84 + .02 * (i % 2)), 1.7, (.2, .25 * (i - 2) / 2, 0), i)
    ball(K.pbr("e_qlt", (.62, .40, .12), .95, bump=.8, bscale=14), PR, (0, 0, .74), (.47, .23, .06))
    SG = K.empty("sgn", (.0, -.285, .64), PR)
    hb(S0.CREAM(), SG, (0, 0, 0), (.15, .008, .10), bevel=.004)
    ball(S0.TEAL(0), SG, (-.06, -.012, 0), (.036, .006, .055))
    for q in (-1, 1):
        ball(TOM(), SG, (.055 + q * .018, -.012, .014), (.024, .006, .024))
        ball(TOM(), SG, (.055 + q * .013, -.012, -.012), (.013, .006, .036), (0, q * -.62, 0))
    v, b = Rishe(False, 1.08), S0.burghi()
    LN = K.empty("lnt", (0, 0, 0))
    cyl(O.BRASS(), LN, (0, 0, -.10), .065, .03)
    cyl(glow("e_lnf", (1, .60, .20), 4.), LN, (0, 0, 0), .040, .15)
    cyl(O.BRASS(), LN, (0, 0, .10), .055, .035)
    LT = K.light("POINT", (0, 0, 0), 60, (1, .74, .40), .1)
    LT.visible_glossy = False
    keylight(.95, (0, 3, .9))

    def anim(t, lt, u):
        st = ease(seg(u, .50, .60))
        x = lerp(-1.75, -.20, min(1, u / .55) if u < .55 else 1)
        PR.location = (x + .62, 3.0, .012 * abs(math.sin(9 * t)) * (1 - st))
        for W_ in WH:
            W_.rotation_euler = (0, x / .20, 0)
        v.put(t, (x - .72, 3.05, 0), 1.35, step=9 * t * (1 - st) if u < .55 else 0, look=(.4 * math.sin(3 * t), .1), wide=lerp(.7, 1.2, st), blink=lt - .9, brow=.9, wing=.35, lift=.15, head=(0, -.03, 0), turn=-.7 * st)
        k = ease(seg(u, .28, .50))
        bx = lerp(2.6, 1.42, k)
        bu(T, t, lt, b, bx, 2.65, -.55, z=0, look=(-.7, -.15), wide=.75, brow=-.8, tilt=.06 * math.sin(2 * t), arms=(1.72, 1.0), blink=lt - 1.2)
        LN.location = (bx - .62, 2.50, 1.02)
        LT.location = (bx - .66, 2.42, 1.0)
        dolly(u, (-.45, -.80, 1.05), (.35, -.55, 1.20), (-.10, 3.1, .92), (.25, 3.1, .92), 24, (-.04, .05))
        return {}
    return anim


def s_sit(S, T):
    """The same dark picture, turned to day like a page: the house fronts fall away, behind them the red desert; she sits down on the ring with a sigh, opens both wings, the eggs disappear under feathers; Ziad draws the curtain of dusk aside."""
    S0.gobi(1.1, flat=9)
    v, z = Rishe(False, 1.12), S0.ziad()
    NS = Nest((.35, 3.2, 0), 14, .46, 1.12, 2, 1.6)
    CU = []
    dk = K.pbr("e_cud", (.050, .062, .034), .95, bump=.4, bscale=5)
    for s in (-1, 1):
        a, c = np.meshgrid(np.linspace(0, 1, 90), np.linspace(0, 1, 12))
        CU.append((s, a, c, K.mesh("cud", np.zeros((90 * 12, 3)), OK.grid(90, 12), dk, None)))
    cyl(O.BRASS(), None, (0, 2.0, 3.2), .03, 9, (0, PI / 2, 0))
    keylight(1.05, (0, 3, 1.0))
    DS = S0.dust(110)

    def anim(t, lt, u):
        DS(t)
        k = ease(seg(u, .0, .34))
        for s, a, c, o in CU:
            x0, x1 = lerp(0, 2.5, k), 4.2
            A.put(o, np.stack([s * (x0 + (x1 - x0) * a), 2.0 + (.03 + .07 * k) * np.sin(60 * a + 2 * np.sin(2 * t + 5 * a)), 3.2 * c - .02], -1).reshape(-1, 3))
        d = ease(seg(u, .34, .60))
        w = ease(seg(u, .52, .80))
        v.put(t, (.35, 3.34, .05), 0, crouch=d, look=(.0, -.5 * d), wide=lerp(.8, .3, w), blink=lt - .9, brow=.5, wing=.10 + .95 * w, lift=.12 * math.sin(PI * w) - .05 * w, nod=.12 * d, jaw=.6 * math.sin(PI * seg(u, .55, .70)), tilt=.06 * math.sin(1.4 * t))
        z.location = (-1.30, 2.85, 0)
        zi(T, t, z, (.44, -.40, 1.18, .5, .4), (lerp(-.10, -.52, k), -.42, 1.52, -.3, .3), 1, yaw=.30, brows=.6, tilt=.05, blink=lt - .8)
        dolly(u, (.30, -.95, 1.15), (-.20, -.45, 1.20), (.0, 3.1, .98), (.05, 3.1, .90), 24, (.04, -.03))
        return {}
    return anim


def s_rain(S, T):
    """It rains newspapers in the printing house: hundreds of front pages with the masked thief whirl round Burghi, who sinks his head; one lands on his face; he lifts it: from the hole looks his eye."""
    S0.newsroom(.95, press=False)
    b, v = S0.burghi(), Rishe(True, .98)
    PG = [S0.page(None, (0, 0, -9), .62) for _ in range(10)]
    PL = [hb(S0.CREAM(), None, (0, 0, -9), (.18, .003, .24), bevel=0) for _ in range(46)]
    q = np.random.default_rng(8).random((56, 5))
    FP = S0.page(None, (0, 0, 0), .92)
    keylight(1.05, (0, 2.8, 1.1))
    r = random.Random(3)
    for i in range(40):
        hb(S0.CREAM(), None, (r.uniform(-2.4, 2.4), r.uniform(2.2, 5), .006 + .0015 * i), (.18, .24, .002), (0, 0, r.uniform(-2, 2)), 0)

    def anim(t, lt, u):
        for i, o in enumerate(PG + PL):
            f = (t * (.17 + .08 * q[i, 0]) + q[i, 1]) % 1
            a = 2 * PI * q[i, 2] + 1.8 * t
            rr = 1.0 + 1.3 * q[i, 3]
            y = 3.3 + rr * math.sin(a) * .8
            if i < 10:
                y = max(y, 3.4)
            o.location = (rr * math.cos(a) * 1.2, max(1.7, y), 3.2 * (1 - f))
            o.rotation_euler = (.5 * math.sin(3 * t + 9 * q[i, 4]), .5 * math.sin(2.3 * t + 5 * q[i, 0]), (.4 * math.sin(2 * t + i)) if i < 10 else 3 * t * (q[i, 4] - .5))
        ld = ease(seg(u, .30, .44))
        up = ease(seg(u, .60, .74))
        sd = ease(seg(u, .0, .3))
        bu(T, t, lt, b, -.15, 2.95, 0, z=0, look=(.2, lerp(-.4, -.1, up)), wide=lerp(.6, 1.1, up), brow=1.2, nod=.22 * sd * (1 - up), tilt=.07 * math.sin(2 * t), arms=(lerp(.8, 1.75, ease(seg(u, .5, .6))), lerp(.8, 1.75, ease(seg(u, .5, .6)))), blink=lt - 1.1)
        FP.location = (-.15 + .8 * (1 - ld) * math.sin(6 * ld), 2.40 - .06 * up, lerp(3.1, 1.02, ld) - .52 * up)
        FP.rotation_euler = (.5 * (1 - ld) - .25 * up, .5 * (1 - ld) * math.sin(9 * ld), .08)
        v.put(t, (1.42, 3.45, 0), -.55, look=(-.6, .0), wide=.45, blink=lt - .9, brow=-.2, tilt=.10, head=(-.05, 0, 0))
        dolly(u, (.55, -.75, 1.45), (-.25, -.45, 1.10), (.05, 3.0, 1.12), (.0, 3.0, 1.10), 24, (.05, -.05))
        return {}
    return anim


def s_prints(S, T):
    """A police desk gone soft: Rishe holds three chicks in cardigans in one wing; from the other hand they press claw after claw on the ink pad and onto a sheet: toe prints like little stars; one chick stamps a print on Burghi's belly."""
    P.air("grn42", .85)
    _wall((.30, .19, .060))
    _boards()
    hb(S0.WALN(0), None, (0, 2.45, .66), (1.25, .38, .035), bevel=.012)
    for x in (-1.1, 1.1):
        hb(S0.WALN(1), None, (x, 2.5, .32), (.06, .30, .32), bevel=.01)
    hb(S0.CREAM(), None, (-.42, 2.38, .70), (.36, .26, .004), bevel=.001)
    hb(S0.INK(), None, (.30, 2.36, .705), (.13, .10, .015), bevel=.004)
    v, z, b = Rishe(False, 1.1), S0.ziad(), S0.burghi()
    PT = []
    for i in range(6):
        E = K.empty("prt", (-.66 + .23 * (i % 3), 2.48 - .20 * (i // 3), .7055))
        for a in (-.55, 0, .55):
            ball(S0.INK(), E, (.040 * math.sin(a), .040 * math.cos(a), 0), (.010, .030, .0015), (0, 0, -a))
        ball(S0.INK(), E, (0, -.004, 0), (.016, .016, .0015))
        PT.append(E)
    CH = [S0.Chick(.92, "chk%d" % i) for i in range(3)]
    FT = K.empty("foo", (0, 0, 0))
    m = S0.SKIN()
    K.tube("foo", [(0, .06, .16), (0, .02, .05), (0, 0, .015)], .020, m, FT)
    for a in (-.55, 0, .55):
        K.tube("foo", [(0, 0, .015), (.075 * math.sin(a), -.075 * math.cos(a), .010)], .015, m, FT, [1., .5])
    keylight(1.05, (0, 2.8, 1.0))

    def anim(t, lt, u):
        c = min(5.999, u * 7.5)
        i, f = int(c), c % 1
        done = u * 7.5 >= 6
        for j, E in enumerate(PT):
            E.scale = (1 if (j < i or (j == i and f > .55) or done) else .0001,) * 3
        ink, tg = Vector((.30, 2.36, .73)), PT[i].location + Vector((0, 0, .008))
        p = ink.lerp(tg, ease(seg(f, .15, .5))) if f < .75 else tg.lerp(ink, ease(seg(f, .75, 1.)))
        FT.location = p + Vector((0, 0, .16 * abs(math.sin(PI * (seg(f, .15, .5) if f < .75 else seg(f, .75, 1.)))) + .25 * ease(seg(u, .80, .86))))
        v.put(t, (.12, 3.15, 0), 0, look=(-.35, -.7), wide=1.0, blink=lt - .9, brow=1.1, wing=.35, lift=.15, head=(-.08, -.06, -.06), nod=.25, jaw=.5 * (math.sin(6 * t) > .5), tilt=.10 * math.sin(1.6 * t))
        for j, ch in enumerate(CH):
            ch.put((-.10 + .52 * j, 2.62 + .06 * (j % 2), .70), (.3, 0, -.4)[j], t + j, look=(-.4, .3), wide=.9, blink=lt - .3 * j - .6, jaw=.7 * (math.sin(9 * t + 2 * j) > .3), hop=.5 * (math.sin(5 * t + j) > .7))
        z.location = (-1.38, 3.05, 0)
        zi(T, t, z, (.46, -.42, 1.05, .4, .3), (-.20, -.32, 1.45, .1, .8), 1, yaw=.35, brows=.9, tilt=.06, blink=lt - .8)
        bu(T, t, lt, b, 1.42, 3.0, -.4, z=0, look=(-.6, -.2), wide=1.1, brow=1.1, tilt=.06 * math.sin(3 * t), arms=(1.2, 1.0), blink=lt - 1.3)
        dolly(u, (-.65, -.30, 1.65), (.25, -.55, 1.40), (.0, 2.9, .98), (.02, 2.9, 1.0), 24, (-.05, .05))
        return {}
    return anim


def s_brake(S, T):
    """The great press at full speed; Burghi hangs on the brake lever with his whole weight, sparks fly off the flywheel, he is swung round; it groans, stops, and then turns backwards and swallows its own pages."""
    PR = S0.newsroom(1.0)
    b, z = S0.burghi(), S0.ziad()
    PR.E.location = (.2, 4.3, 0)
    LV = K.empty("lev", (-1.42, 3.95, .55))
    cyl(TOM(), LV, (0, 0, .55), .028, 1.1)
    ball(TOM(), LV, (0, 0, 1.12), .075)
    hb(S0.INK(), None, (-1.42, 3.95, .28), (.12, .14, .28), bevel=.02)
    SP = W.Dots(90, (1, .62, .18), 5., "e_spk")
    q = np.random.default_rng(3).random((90, 4))
    keylight(.95, (0, 3.2, 1.1))

    def anim(t, lt, u):
        # the angle: fast, braking, a standstill, backwards
        D = lt / max(u, 1e-6)
        a1 = 9 * min(u, .38) * D
        x = seg(u, .38, .62)
        a2 = 9 * .24 * D * (x - x * x / 2)
        a3 = -7 * max(0, u - .68) * D
        PR.set(a1 + a2 + a3, 1.)
        br = ease(seg(u, .26, .40))
        LV.rotation_euler = (0, -1.0 * br + .04 * math.sin(40 * t) * (.38 < u < .62), 0)
        hnd = LV.location + Vector((-1.10 * math.sin(1.0 * br), 0, 1.10 * math.cos(1.0 * br)))
        on = .36 < u < .62
        f = (lt * 2.6 + q[:, 0]) % 1
        fl = np.array(PR.E.location) + np.array((1.49, -.10, .72))
        P_ = np.stack([fl[0] + (.2 + 1.6 * q[:, 1]) * f * .5, fl[1] - (1.0 + 1.5 * q[:, 2]) * f, fl[2] + (1.6 * q[:, 3] - .2) * f - 1.4 * f * f], 1)
        SP.set(P_, (.004 + .009 * q[:, 1]) * on * (1 - f))
        jm = math.sin(PI * seg(u, .12, .28))
        bx = lerp(-.35, hnd.x + .30, ease(seg(u, .08, .28)))
        hz = br * .30 + .35 * jm + .05 * math.sin(30 * t) * on
        bu(T, t, lt, b, bx, 3.35, -.25 * br, z=hz * (1 - ease(seg(u, .62, .70))), look=(-.4 + 1.1 * ease(seg(u, .66, .74)), .2), wide=1.2, brow=lerp(-.9, 1.1, ease(seg(u, .62, .72))), tilt=-.18 * br * (1 - ease(seg(u, .62, .70))), arms=(1.95, 1.7), blink=lt - 1.2)
        z.location = (1.42, 2.65, 0)
        zi(T, t, z, (.36, -.36, 1.45, .4, .8), (-.36, -.36, 1.45, -.4, .8), 1 - ease(seg(u, .64, .74)), yaw=-.40, brows=.9, tilt=.05, blink=lt - .8)
        dolly(u, (.55, -.95, 1.25), (-.30, -.65, 1.05), (.0, 3.6, 1.12), (-.02, 3.6, 1.10), 23, (.05, -.05))
        return {}
    return anim


def s_wait(S, T):
    """Burghi has written a new headline as long as himself and runs off with it; Ziad catches the end of the paper: it unrolls right through the picture, Burghi runs on the spot; snap, he rolls back like a blind."""
    S0.newsroom(1.05, press=False)
    b, z = S0.burghi(), S0.ziad()
    a = np.linspace(0, 1, 120)
    RB = K.mesh("rbn", np.zeros((240, 3)), OK.grid(120, 2), S0.CREAM(), None)
    IK_ = K.mesh("rbi", np.zeros((40 * 4, 3)), [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(40)], S0.INK(), None)
    q = np.random.default_rng(4).random((40, 2))
    keylight(1.05, (0, 2.8, 1.1))

    def anim(t, lt, u):
        k = ease(seg(u, .04, .34))
        bk = ease(seg(u, .66, .80))
        x1 = lerp(-.45, 1.55, k) + .05 * math.sin(17 * t) * (.3 < u < .66) - 1.85 * bk
        x0 = -1.02
        z.location = (-1.52, 2.9, 0)
        g = ease(seg(u, .16, .30))
        zi(T, t, z, (lerp(.30, .50, g), -.42, 1.10, .3, .3), (-.24, -.30, 1.0, -.1, .1), 1, yaw=.45, lean=-.10 * g * (1 - bk), brows=.5, blink=lt - .8)
        w = .02 * np.sin(9 * a - 8 * t) * (1 - k * .7)
        X_ = x0 + (x1 - .28 - x0) * a
        H_ = 1.10 + w + .10 * np.sin(PI * a) * -1
        A.put(RB, np.concatenate([np.stack([X_, np.full(120, 2.45), H_ - .17], 1), np.stack([X_, np.full(120, 2.45), H_ + .17], 1)]))
        V_ = []
        for i in range(40):
            f0 = .03 + .94 * i / 40
            f1 = f0 + .012 + .010 * q[i, 0]
            for f, d in ((f0, -1), (f1, -1), (f1, 1), (f0, 1)):
                V_.append((x0 + (x1 - .28 - x0) * f, 2.440, 1.10 + .02 * math.sin(9 * f - 8 * t) * (1 - k * .7) - .10 * math.sin(PI * f) + d * (.05 + .07 * q[i, 1])))
        A.put(IK_, np.array(V_))
        run = .3 < u < .66
        bu(T, t, lt, b, x1, 2.72, .75 - 1.1 * bk, z=.05 * abs(math.sin(16 * t)) * run + .3 * math.sin(PI * bk), look=(.6 - 1.2 * bk, .1), wide=.8 + .4 * bk, brow=lerp(-.8, 1.2, bk), nod=-.02, tilt=lerp(.14 * k, -.05, bk), arms=(1.5, 1.4), blink=lt - 1.2)
        b.rotation_euler.x = .16 * run
        dolly(u, (-.70, -.85, 1.25), (.35, -.75, 1.45), (-.05, 2.9, 1.10), (.05, 2.9, 1.12), 23, (-.05, .05))
        return {}
    return anim


def s_scale(S, T):
    """The scales of justice as high as a door: in one pan sits the chick in its half shell, in the other falls a mountain of newspapers: the chick shoots up; Burghi pulls at the pan with the chick in vain."""
    P.air("bak42", .9)
    _wall((.055, .115, .060))
    _boards()
    ch = S0.Chick(1.35, "chk", shell=True)
    b, z = S0.burghi(), S0.ziad()
    V.lathe("scb", [(0, .10), (.05, .10), (.30, .05), (.34, 0)], O.BRASS(), None, n=50).location = (0, 3.35, 0)
    cyl(O.BRASS(), None, (0, 3.35, 1.15), .032, 2.2)
    ball(GOLD(), None, (0, 3.35, 2.30), .075)
    BM = K.empty("bem", (0, 3.35, 2.12))
    K.tube("bem", [(-1.0, 0, -.02), (-.5, 0, .05), (0, 0, .0), (.5, 0, .05), (1.0, 0, -.02)], .028, O.BRASS(), BM)
    PN = []
    for s in (-1, 1):
        E = K.empty("pan", (0, 0, 0))
        V.lathe("pan", [(0, 0), (.24, .015), (.40, .09), (.415, .085), (.25, 0)], O.BRASS(), E, n=60)
        for i in range(3):
            g = 2.1 * i + .5
            K.tube("pan", [(.40 * math.cos(g), .40 * math.sin(g), .09), (0, 0, 1.05)], .006, O.BRASS(), E)
        PN.append((s, E))
    BN = []
    for i in range(12):
        E = K.empty("bnd", (0, 0, -9))
        hb(S0.CREAM(), E, (0, 0, 0), (.21, .15, .045), bevel=.008)
        hb(TOM(), E, (0, 0, 0), (.022, .153, .047), bevel=.004)
        hb(S0.INK(), E, (0, -.152, .02), (.17, .002, .006), bevel=0)
        BN.append(E)
    keylight(1.05, (0, 3, 1.3))

    def anim(t, lt, u):
        dr = [.10 + .035 * i for i in range(12)]
        load = sum(ease(seg(u, d + .05, d + .09)) for d in dr) / 12
        an = lerp(-.32, .42, load) + .03 * math.sin(9 * t) * (1 if u > .15 else 0) * (1 - seg(u, .75, .95))
        BM.rotation_euler = (0, an, 0)
        for s, E in PN:
            E.location = (s * math.cos(an), 3.35, 2.10 - s * math.sin(an) - 1.05)
            E.rotation_euler = (0, .03 * math.sin(3 * t + s), 0)
        L_, R_ = PN[0][1].location, PN[1][1].location
        ch.put((L_.x, 3.32, L_.z + .03), 0, t, look=(.5 * math.sin(3 * t), -.5 * load), wide=1.1, blink=lt - 1., jaw=.8 * (math.sin(8 * t) > .2))
        for i, E in enumerate(BN):
            f = seg(u, dr[i], dr[i] + .07)
            tz = .07 + .095 * (i // 2)
            tx = (-.11 if i % 2 else .11) * (1 if i < 10 else .0)
            E.location = (R_.x + tx, 3.30, R_.z + tz + 2.2 * (1 - f * f)) if f > 0 else (0, 0, -9)
            E.rotation_euler = (0, 0, .25 * math.sin(3.7 * i))
        pl = ease(seg(u, .60, .70))
        bu(T, t, lt, b, lerp(-1.75, -1.15, pl), 2.75, .35, z=.10 * abs(math.sin(7 * t)) * pl, look=(.4, .6), wide=1.1, brow=-.6 + 1.6 * (u > .8), nod=-.10, tilt=.08 * math.sin(5 * t), arms=(1.3, 1.95), blink=lt - 1.1)
        z.location = (1.72, 2.85, 0)
        zi(T, t, z, (.24, -.32, 1.0, .1, .2), (-.42, -.42, 1.12, -.4, .4), 1, yaw=-.40, brows=.5, tilt=-.05, blink=lt - .7)
        dolly(u, (.55, -1.05, 1.15), (-.35, -.85, 1.45), (.0, 3.2, 1.22), (-.02, 3.2, 1.25), 23, (.05, -.05))
        return {}
    return anim


def s_frame(S, T):
    """An empty golden frame walks along the wall of pictures; Ziad draws into it with a glowing chalk: a ring, a back, two open wings, a neck with a crest; the line drawing breathes once and vanishes: only a question mark remains."""
    P.air("ngt42", .85)
    _wall((.045, .100, .055))
    _boards()
    for s in (-1, 1):
        hb(GOLD(), None, (.25, 4.95, 1.62 + s * .92), (1.42, .05, .055), bevel=.02)
        hb(GOLD(), None, (.25 + s * 1.38, 4.95, 1.62), (.055, .05, .92), bevel=.02)
    for i, (x, h, w) in enumerate(((-2.1, 1.9, .34), (-2.2, 1.0, .28), (2.5, 1.9, .38), (2.45, .95, .30))):
        hb(GOLD(), None, (x, 5.05, h), (w, .03, w * .8), bevel=.02)
        hb(mat("e_pt%d" % i, ((.20, .10, .04), (.06, .15, .08), (.24, .17, .05), (.17, .07, .03))[i], .8), None, (x, 5.015, h), (w - .05, .005, w * .8 - .05), bevel=0)
    gm = glow("e_chk", (1, .74, .32), 1.5)
    ST = []

    def stroke(p, r_=.013):
        p = np.array(p, float)
        d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
        s = np.linspace(0, d[-1], 40)
        P_ = np.stack([.25 + np.interp(s, d, p[:, 0]), np.full(40, 4.84), 1.62 + np.interp(s, d, p[:, 1])], 1)
        ST.append((K.tube("chk", [tuple(x) for x in P_], r_, gm, None), P_))
    g = np.linspace(0, 2 * PI, 40)
    stroke(np.stack([.78 * np.cos(g), -.50 + .17 * np.sin(g)], 1))
    for i in range(7):
        c = -.60 + .20 * i
        stroke(np.stack([c + .055 * np.cos(g), -.56 + .09 * np.sin(g) - .05 * (1 - (c / .6) ** 2)], 1), .008)
    stroke([(-.42, -.40), (-.30, -.14), (0, -.04), (.30, -.14), (.42, -.40)])
    stroke([(-.28, -.14), (-.62, -.16), (-.92, -.42), (-.70, -.40), (-.52, -.36)])
    stroke([(.28, -.14), (.62, -.16), (.92, -.42), (.70, -.40), (.52, -.36)])
    stroke([(-.05, -.05), (-.08, .15), (-.12, .32), (-.10, .42), (.02, .46), (.10, .38), (.24, .30), (.12, .26), (.07, .14), (.08, -.05)])
    stroke([(-.10, .42), (-.08, .62), (.03, .46)])
    n0 = len(ST)
    stroke([(.22, .30), (.10, .48), (-.10, .48), (-.22, .34), (-.16, .16), (.0, .04), (.0, -.14)], .030)
    stroke([(-.012, -.32), (.012, -.32)], .040)
    z, b = S0.ziad(), S0.burghi()
    WD = K.light("POINT", (0, 0, 0), 14, (1, .74, .36), .05)
    WD.visible_glossy = False
    TP = ball(glow("e_tip", (1, .72, .30), 4.), None, (0, 0, 0), .022)
    keylight(.9, (0, 3.4, 1.2))

    def anim(t, lt, u):
        k = seg(u, .06, .62) * n0
        tip = None
        out = ease(seg(u, .70, .78))
        qm = seg(u, .78, .90)
        for i, (o, P_) in enumerate(ST):
            f = min(1, max(0, k - i)) if i < n0 else min(1, max(0, 2 * qm - (i - n0)))
            m = max(1, int(f * 39))
            X_ = P_.copy()
            X_[m:] = P_[m]
            if i < n0:
                br = 1 + .03 * math.sin(PI * seg(u, .63, .70))
                X_[:, 2] = 1.0 + (X_[:, 2] - 1.0) * br
            A.pts(o, [tuple(x) for x in X_])
            o.scale = (1, 1, 1) if f > 0 and not (i < n0 and out > .5) else (.0001, .0001, .0001)
            if 0 < f < 1:
                tip = P_[m]
        z.location = (-1.55, 3.55, 0)
        w = tip if tip is not None else np.array((-.7, 4.8, 1.5))
        h = (min(.62, max(.30, .30 + .22 * (w[0] + .9))), -.12, 1.35 + .55 * (w[2] - 1.3))
        zi(T, t, z, (*h, .5, .6), (-.24, -.28, 1.0, -.1, .1), 1, yaw=.55, brows=.6, blink=lt - .8)
        TP.location = tuple(w) if tip is not None else (0, 0, -9)
        WD.location = (w[0], w[1] - .15, w[2])
        WD.data.energy = 14 if tip is not None else 0
        bu(T, t, lt, b, 1.62, 3.2, -.45, z=0, look=(-.5, .5), wide=1.0, brow=.8, tilt=.07 * math.sin(2 * t), nod=-.10, arms=(1.1, 1.75 if u > .78 else 1.), blink=lt - 1.2)
        dolly(u, (-.55, -.65, 1.10), (.45, -.35, 1.30), (.0, 4.2, 1.40), (.08, 4.2, 1.42), 25, (-.04, .05))
        return {}
    return anim


def s_who(S, T):
    """Before Burghi's feet the ground opens in time: a stair of red layers down and down; at the very bottom, tiny, a camera on three legs, a cloth over it, and nobody under the cloth; its flash goes off by itself."""
    P.air("dus42", .85)
    r = random.Random(3)
    for i in range(12):                                                                 # a stepped pit: four walls to each layer
        c = [(.46, .175, .055), (.30, .115, .042), (.60, .30, .090), (.40, .20, .075)][i % 4]
        m = K.pbr("e_ly%d" % (i % 4), c, .95, bump=.8, bscale=6)
        w, y0, y1, h = 2.9 - .17 * i, 3.25 + .10 * i, 14.5 - .30 * i, -.36 * i - .18
        for s in (-1, 1):
            hb(m, None, (s * (w + 6), 6, h), (6, 16, .18), bevel=.03)
        hb(m, None, (0, y0 - 6, h), (w + .1, 6, .18), bevel=.03)
        hb(m, None, (0, y1 + 8, h), (w + .1, 8, .18), bevel=.03)
        for _ in range(7):
            s = r.choice((-1, 1))
            ball(mat("e_pbb", (.62, .44, .20), .9), None, (s * (w + r.uniform(.04, .14)), r.uniform(6, 12), h + .20), (.07, .06, .05))
    hb(K.pbr("e_ly0", (.46, .175, .055), .95, bump=.8, bscale=6), None, (0, 8, -4.42), (4, 9, .1), bevel=0)
    CM = K.empty("cam", (.0, 9.6, -4.32))
    CM.scale = (2.4,) * 3
    for i in range(3):
        g = 2.1 * i - PI / 2
        K.tube("cml", [(0, 0, .62), (.24 * math.cos(g), .24 * math.sin(g), 0)], .016, S0.WALN(0), CM)
    hb(S0.WALN(1), CM, (0, 0, .74), (.13, .11, .11), bevel=.01)
    cyl(O.BRASS(), CM, (0, -.15, .74), .055, .12, (PI / 2, 0, 0))
    ball(K.pbr("e_clo", (.030, .085, .050), .95, bump=.5, bscale=9), CM, (0, .12, .72), (.17, .20, .20))
    FL = glow("e_fla", (1, .80, .46), 0.)
    ball(FL, CM, (.22, 0, .98), .09)
    es = [n for n in FL.node_tree.nodes if "Strength" in n.inputs or "Emission Strength" in n.inputs][0]
    es = es.inputs["Strength"] if "Strength" in es.inputs else es.inputs["Emission Strength"]
    LF = K.light("POINT", (.55, 8.8, -1.7), 0, (1, .80, .46), .3)
    LF.visible_glossy = False
    K.light("AREA", (0, 7, 4), 380, (1, .74, .42), 3., (0, 9, -5)).visible_glossy = False
    b, z = S0.burghi(), S0.ziad()
    keylight(.9, (0, 2.6, 1.1))
    DS = S0.dust(150, box_=((-2, 2), (3, 9), (-4, 2)))

    def anim(t, lt, u):
        DS(t)
        f = max(0, 1 - abs(u - .72) / .035)
        es.default_value = 5 * f
        LF.data.energy = 1500 * f
        k = ease(seg(u, .08, .3))
        bu(T, t, lt, b, -1.12, 2.85, .55, z=.10 * math.sin(PI * seg(u, .72, .80)), look=(.6, -.8), wide=1.0 + .4 * f, brow=1., nod=.20 * k, tilt=.10 * k, arms=(1.0, 1.6), blink=lt - 1.2)
        z.location = (1.20, 2.80, 0)
        zi(T, t, z, (.24, -.32, 1.0, .1, .2), (-.40, -.40, 1.02, -.3, .3), 1, yaw=-.45, pitch=.38 * k, lean=.08 * k, brows=.6, blink=lt - .8)
        dolly(u, (.10, -.35, 2.25), (-.10, .10, 2.85), (.0, 3.6, .55), (.02, 4.6, -.75), 22, (.04, -.05))
        return {}
    return anim
