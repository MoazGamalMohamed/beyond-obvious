"""FILM 42, scene 11: a dinosaur of cotton.

Lines: 0 B and were all the eggs warm? | 1 Z clever question! in 2026 they built a dinosaur to find out! | 2 B built a dinosaur?! out of what?! | 3 Z of wood and cotton and cloth! and sat it on false eggs! | 4 B it sits all day?! I want this job! | 5 Z so they learned: its body does not reach every egg! | 6 B and who warms the rest?! | 7 Z the sun helps! a nanny without wages! | 8 B that is why the nest had no roof!"""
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
SOURCES = [(1, 1, "ScienceDaily"), (3, 3, "ScienceDaily"), (5, 5, "ScienceDaily"), (7, 7, "ScienceDaily")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_thermo)), dict(t0=w(1) - .3, f=live(s_plan26)), dict(t0=w(2) - .3, f=live(s_parts)), dict(t0=w(3) - .3, f=live(s_sew)),
            dict(t0=w(4) - .3, f=live(s_job)), dict(t0=w(5) - .3, f=live(s_heat)), dict(t0=w(6) - .3, f=live(s_cold)), dict(t0=w(7) - .3, f=live(s_nanny)),
            dict(t0=w(8) - .3, f=live(s_roof))]


def _boards():
    for i in range(-12, 13):
        hb(S0.WALN(i % 3), None, (.5 * i, 2.5, -.03), (.243, 5.0, .03), bevel=.006)


def _shop(k=1.):
    """A workshop with a high window: tools on pegs, rolls of cloth, a bench, shavings on the floor."""
    P.air("bak42", .9 * k)
    _boards()
    hb(mat("e_shw", (.050, .125, .080), .95, bump=.4, bscale=5, col2=(.040, .10, .065)), None, (0, 5.6, 2.0), (6.5, .08, 2.6), bevel=0)
    hb(S0.WALN(1), None, (-1.7, 5.45, 1.9), (1.1, .04, .60), bevel=.01)
    r = random.Random(3)
    ir = K.pbr("v_irn", (.022, .032, .026), .38, metal=.75, bump=.25, bscale=20, coat=.3)
    for i in range(6):
        x = -2.55 + .34 * i
        hb(S0.WALN(2), None, (x, 5.38, 1.78), (.022, .02, .20), bevel=.006)
        if i % 3 == 0:
            hb(ir, None, (x, 5.37, 2.02), (.10, .035, .040), bevel=.008)
        elif i % 3 == 1:
            hb(ir, None, (x, 5.37, 2.16), (.045, .008, .20), (0, .1, 0), .004)
        else:
            ring(ir, None, (x, 5.37, 2.06), .065, .018, (PI / 2, 0, 0))
    cs = [(.46, .10, .035), (.62, .40, .10), (.055, .20, .13), (.70, .56, .32), (.30, .14, .045)]
    for i in range(9):
        cyl(K.pbr("e_rl%d" % (i % 5), cs[i % 5], .95, bump=.6, bscale=30), None, (1.35 + .24 * (i % 5) + .12 * (i // 5), 5.2, .13 + .21 * (i // 5)), .105, .9, (PI / 2, 0, 0), 30)
    hb(S0.WALN(0), None, (1.9, 5.3, 1.65), (1.0, .22, .03), bevel=.008)
    for i in range(6):
        cyl(K.pbr("e_rl%d" % (i % 5), cs[(i * 2) % 5], .95, bump=.6, bscale=30), None, (1.15 + .30 * i, 5.25, 1.78), .055, .20, (0, 0, 0), 24)
        for q in (-1, 1):
            cyl(S0.WALN(2), None, (1.15 + .30 * i, 5.25, 1.78 + q * .11), .075, .02, (0, 0, 0), 24)
    sv = K.pbr("e_shv", (.72, .47, .18), .8)
    for i in range(60):
        x, y = r.uniform(-2.6, 2.6), r.uniform(1.6, 5)
        a = r.uniform(0, 6)
        K.tube("shv", [(x + .03 * q * math.cos(a) + .02 * math.cos(2.2 * q), y + .03 * q * math.sin(a), .02 + .02 * math.sin(2.2 * q)) for q in range(6)], .008, sv, None)
    keylight(1.05 * k, (0, 2.9, 1.1))


def _cotton(n=0):
    return K.pbr("e_ctn%d" % n, ((.82, .70, .46), (.72, .54, .27))[n], 1., bump=1.2, bscale=14, sss=.15)


class Model:
    """The model of wood, cotton and cloth: a dome on a wooden frame with patches, buttons for eyes. put(t, loc, sit); parts can hang apart: apart 0..1."""

    def __init__(self, s=1.1):
        E = self.E = K.empty("mdl", (0, 0, 0))
        E.scale = (s,) * 3
        self.FR = K.empty("fr", (0, 0, 0), E)
        for i in range(7):
            x = -.42 + .14 * i
            h = .34 * math.sqrt(max(0, 1 - (x / .56) ** 2))
            K.tube("mdr", [(x, -.40 * h / .34, .0), (x, -.30 * h / .34, h * .72), (x, 0, h), (x, .30 * h / .34, h * .72), (x, .40 * h / .34, .0)], .016, S0.WALN(2), self.FR)
        hb(S0.WALN(2), self.FR, (0, 0, .33), (.48, .018, .014), bevel=.004)
        self.BO = K.empty("bo", (0, 0, 0), E)
        a, c = np.meshgrid(np.linspace(0, 2 * PI, 70), np.linspace(0, PI / 2, 26))
        K.mesh("mdb", np.stack([.60 * np.cos(c) ** .8 * np.cos(a), .46 * np.cos(c) ** .8 * np.sin(a), .37 * np.sin(c) + .01 * np.sin(8 * a) * np.cos(c)], -1).reshape(-1, 3), OK.grid(70, 26), _cotton(0), self.BO)
        self.PT = []
        for i, (x, z, w, col) in enumerate(((-.30, .20, .10, (.46, .10, .035)), (.02, .26, .11, (.055, .20, .13)), (.30, .18, .095, (.62, .40, .10)))):
            P_ = K.empty("pt", (x, -.46 * math.sqrt(max(0, 1 - (x / .60) ** 2 - (z / .42) ** 2 * .8)) - .012, z), self.BO)
            P_.rotation_euler = (-.55, 0, x * 1.2)
            hb(K.pbr("e_ptc%d" % i, col, .95, bump=.8, bscale=40), P_, (0, 0, 0), (w, .012, w * .85), (0, .2 * (i - 1), 0), .01)
            for q in range(8):
                g = 2 * PI * q / 8
                hb(S0.CREAM(), P_, (w * .95 * math.cos(g), -.016, w * .80 * math.sin(g)), (.016, .004, .005), (0, g, 0), .001)
            self.PT.append(P_)
        self.WG = []
        for q in (-1, 1):
            W_ = K.empty("wg", (q * .44, -.05, .20), E)
            for i in range(5):
                ball(K.pbr("e_wgc%d" % (i % 3), ((.42, .23, .075), (.055, .20, .13), (.62, .40, .10))[i % 3], .95, bump=.8, bscale=30), W_, (q * (.10 + .05 * i), .10 - .10 * i, -.06), (.17, .055, .028), (0, q * .45, q * (-.35 + .22 * i)))
            self.WG.append((q, W_))
        self.NK = K.empty("nk", (0, -.34, .24), E)
        K.tube("mdn", [(0, .04, -.04), (0, -.06, .16), (0, -.04, .40)], .085, _cotton(1), self.NK, [1.4, 1., .95])
        H_ = self.H = K.empty("mh", (0, -.05, .46), self.NK)
        ball(_cotton(1), H_, (0, 0, 0), (.135, .15, .125))
        V.lathe("mdk", [(0, 0), (.040, .02), (.07, .09)], S0.WALN(0), H_, n=24).rotation_euler = (-PI / 2 + .5, 0, 0)
        H_.children[-1].location = (0, -.225, -.055)
        ball(K.pbr("e_ptc0", (.46, .10, .035), .95, bump=.8, bscale=40), H_, (0, -.01, .155), (.026, .065, .075))
        for q in (-1, 1):
            cyl(O.BRASS(), H_, (q * .065, -.125, .035), .040, .02, (PI / 2, 0, q * .35), 30)
            for w in (-1, 1):
                ball(S0.INK(), H_, (q * .069 + w * .010, -.138, .035), .007)

    def put(self, t, loc, yaw=0., apart=0., cover=1., frame=1., nod=0., turn=0.):
        self.E.location, self.E.rotation_euler = loc, (0, 0, yaw)
        self.FR.scale = (max(.0001, frame),) * 3
        self.BO.location.z = 1.1 * apart
        self.BO.scale = (max(.0001, cover),) * 3
        for q, W_ in self.WG:
            W_.location = (q * (.44 + .55 * apart), -.05, .20 + .25 * apart)
            W_.rotation_euler = (0, q * (.6 * apart + .02 * math.sin(3 * t)), 0)
        self.NK.location = (0, -.34 - .15 * apart, .24 + 1.35 * apart)
        self.NK.rotation_euler = (nod, 0, turn)


def _reggs(E, n=14, r=.70, loc=(0, 0, .10)):
    """False eggs of resin in a ring, in E; returns their materials' emission inputs too."""
    L = []
    for i in range(n):
        a = 2 * PI * i / n
        m = K.pbr("e_rsn%d" % i, (.70, .54, .26), .22, coat=1., sss=.35, emit=(1, .22, .03), es=0.)
        e = egg(E, (loc[0] + r * math.cos(a), loc[1] + r * .82 * math.sin(a), loc[2]), 2.0, (0, PI / 2 - .2, a), i, m)
        L.append((a, e, m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]))
    return L


def s_thermo(S, T):
    """Burghi goes round the nest with a thermometer as long as himself and touches egg after egg: at one the red column shoots up, at the next it drops with a sigh; Rishe lifts one wing after another for him, like at the doctor's."""
    S0.gobi(1.05, flat=9)
    v, b = Rishe(False, 1.08), S0.burghi()
    S0.Nest((.32, 3.15, 0), 15, .52, 1.15, 1, 1.75)
    TM = K.empty("thm", (0, 0, 0))
    V.lathe("thm", [(0, 0), (.06, .02), (.075, .07), (.05, .13), (.045, 1.05), (0, 1.10)], K.pbr("e_gls", (.65, .85, .70), .02, alpha=.22, coat=1.), TM, n=30)
    rd = K.pbr("e_red", (.75, .085, .020), .2, coat=1., emit=(1, .10, .02), es=.3)
    ball(rd, TM, (0, 0, .07), .055)
    CO = cyl(rd, TM, (0, 0, .5), .020, 1.0)
    for i in range(9):
        hb(S0.INK(), TM, (.030, -.036, .22 + .09 * i), (.018, .003, .004), bevel=0)
    keylight(1.05, (0, 3, 1.0))
    cz = CO.scale.z

    def anim(t, lt, u):
        c = u * 3.3
        n, f = min(3, int(c)), c % 1
        g = [-2.45, -1.95, -1.30, -.85]
        a = lerp(g[max(0, n - 1)], g[n], ease(seg(f, 0, .30))) if n else g[0]
        e = Vector((.32 + .62 * math.cos(a), 3.15 + .60 * math.sin(a), .26))
        hop = .22 * math.sin(PI * seg(f, 0, .30))
        d = Vector((-.40 + .10 * math.sin(3 * t), -.12, .92)).normalized()
        TM.location = e + Vector((0, 0, hop))
        TM.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        hv = (.85, .28, .92, .25)
        h = lerp(hv[max(0, n - 1)] if n else .2, hv[n], ease(seg(f, .32, .60)))
        CO.scale.z = cz * h
        CO.location.z = .07 + h * .5
        bu(T, t, lt, b, e.x - .72, e.y - .10, .55, z=hop * .5, look=(.7, -.4), wide=.9 + .3 * (n % 2 == 0), brow=(1.1, -.2, 1.1, -.3)[n], nod=.10, tilt=.06 * math.sin(3 * t), arms=(1.0, 1.55), blink=lt - 1.2)
        w = n % 2
        v.put(t, (.32, 3.30, .06), .10 * math.sin(1.3 * t), crouch=.95, look=(-.6, -.5), wide=.6, blink=lt - .9, brow=.4, wing=(.95 if w else .55), wing2=(.55 if w else .95), lift=.20 * math.sin(PI * f), turn=-.25)
        dolly(u, (.55, -.55, 1.45), (-.25, -.50, 1.20), (.0, 3.0, .88), (.05, 3.0, .85), 24, (.05, -.05))
        return {}
    return anim


def s_plan26(S, T):
    """A great sheet of plans rolls down from the ceiling: the outline of a sitting dinosaur in lines of light with measures; 2026 beside it; Ziad steps out of the drawing by lifting its corner like a curtain."""
    _shop()
    PL = K.empty("pln", (.05, 4.6, 0))
    bl = mat("e_blp", (.030, .115, .080), .9, bump=.2, bscale=40)
    SH = K.mesh("pln", np.zeros((40 * 30, 3)), OK.grid(40, 30), bl, PL)
    a, c = np.meshgrid(np.linspace(-1.45, 1.45, 40), np.linspace(0, 1, 30))
    cyl(S0.WALN(0), PL, (0, 0, 2.92), .05, 3.1, (0, PI / 2, 0))
    gm = glow("e_chk", (1, .74, .32), 1.3)
    LN = K.empty("lns", (0, -.04, 0), PL)
    g = np.linspace(0, PI, 40)
    st = [[(.75 * math.cos(x), 1.0 + .52 * math.sin(x)) for x in g], [(-.95, 1.0), (.95, 1.0)],
          [(-.62, 1.30), (-.78, 1.70), (-.70, 2.05), (-.58, 2.16), (-.44, 2.08), (-.42, 1.94), (-.55, 1.80), (-.45, 1.42)],
          [(-.72, 2.08), (-.86, 1.98), (-.74, 1.94)], [(.70, 1.12), (1.10, 1.22), (1.28, 1.40)]]
    for p in st:
        K.tube("lin", [(x, 0, z) for x, z in p], .014, gm, LN)
    for i in range(8):
        ring(gm, LN, (-.84 + .24 * i, 0, .88), .085, .009, (PI / 2, 0, 0)).scale = (.75, 1.15, 1)
    for x0, x1, z in ((-.95, .95, .62),):
        K.tube("lin", [(x0, 0, z), (x1, 0, z)], .007, gm, LN)
        for x in (x0, x1):
            K.tube("lin", [(x, 0, z - .06), (x, 0, z + .06)], .009, gm, LN)
    S0.num("2026", .36, LN, (.72, -.01, 2.05), glow("e_nmg", (1, .60, .16), 1.2))
    z, b = S0.ziad(), S0.burghi()
    LR = K.light("AREA", (0, 3.6, 2.6), 60, (1, .82, .5), 1.5, (0, 4.6, 1.5))
    LR.visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .0, .26))
        ln = 2.55 * k
        cu = ease(seg(u, .26, .40)) * (1 - ease(seg(u, .62, .78)))
        X_, Z_ = a.copy(), 2.92 - ln * c
        Y_ = .015 * np.sin(3 * t + 5 * c)
        w = np.clip((c - .30) / .70, 0, 1) * np.clip((-.25 - a) / 1.2, 0, 1) * cu
        X_ += .95 * w
        Y_ = Y_ - .55 * np.sin(PI * np.clip(w * 1.1, 0, 1)) - .10 * w
        Z_ += .50 * w
        A.put(SH, np.stack([X_, Y_, Z_], -1).reshape(-1, 3))
        q = ease(seg(u, .20, .28)) * (1 - ease(seg(u, .27, .30))) + ease(seg(u, .74, .84))
        LN.scale = (max(.0001, q),) * 3
        LN.location.z = 1.5 * (1 - q)
        zx = lerp(-.75, -1.35, ease(seg(u, .40, .62)))
        z.location = (zx, lerp(5.0, 3.2, ease(seg(u, .32, .60))), 0)
        zi(T, t, z, (lerp(.30, .56, ease(seg(u, .55, .75))), -.34, 1.42, .4, .7), (-.24, -.30, 1.0, -.1, .1), 1, yaw=.30 * (u > .55), brows=.8, lean=.06, blink=lt - .8)
        bu(T, t, lt, b, 1.45, 3.0, -.45, z=.05 * abs(math.sin(7 * t)) * (u > .74), look=(-.6, .5), wide=1.1, brow=1.0, tilt=.06 * math.sin(2 * t), arms=(1.3, 1.3), blink=lt - 1.2)
        dolly(u, (.55, -.85, 1.25), (-.25, -.55, 1.45), (.0, 3.8, 1.30), (.02, 3.8, 1.35), 23, (.05, -.04))
        return {}
    return anim


def s_parts(S, T):
    """Burghi knocks at the model: its cover flies up, wings aside, head up on a spring, wooden ribs come to light; he puts his head in: hello? echo; everything falls back with him inside: two eyes look out between the buttons."""
    _shop(.95)
    M = Model(1.35)
    b, v = S0.burghi(), Rishe(True, 1.0)
    SP = K.tube("spr", [(0, 0, 0)] * 80, .012, O.BRASS(), None)
    ss = np.linspace(0, 1, 80)
    EY = []
    for q in (-1, 1):
        o = ball(glow("e_eyc", (1, .80, .42), 1.3), None, (0, 0, -9), (.060, .018, .070))
        p = ball(S0.INK(), None, (0, 0, -9), (.024, .012, .030))
        EY.append((q, o, p))

    def anim(t, lt, u):
        ap = ease(seg(u, .20, .30)) * (1 - ease(seg(u, .66, .70)))
        ap += .05 * math.sin(14 * t) * math.exp(-5 * max(0, u - .30) * 4) * (u > .3) * (u < .66)
        sh = .02 * math.sin(40 * t) * (seg(u, .70, .71) - seg(u, .80, .86))
        M.put(t, (.35 + sh, 3.15, .0), -.10, apart=max(0, ap), nod=.1 * math.sin(3 * t) * ap, turn=.6 * ap * math.sin(2 * t) - .1)
        a0 = Vector((.35, 3.0, .45))
        hd = Vector((.35, 2.72, .32 + 1.82 * max(0, ap)))
        A.pts(SP, [(a0.lerp(hd, s) + Vector((.06 * math.cos(44 * s), .06 * math.sin(44 * s), 0)))[:] if ap > .03 else (0, 0, -9) for s in ss])
        inn = ease(seg(u, .40, .56))
        gone = u > .69
        kn = max(0, math.sin(20 * t)) * (u < .18)
        bu(T, t, lt, b, lerp(-1.02, -.42, inn), lerp(2.65, 2.80, inn), lerp(.7, 1.1, inn), z=(.18 * inn if not gone else -9), look=(.7, 0), wide=1.0, brow=.9, tilt=.28 * inn, nod=.10 * inn, arms=(1.0, 1.4 + .3 * kn), blink=lt - 1.2)
        for q, o, p in EY:
            x, y, h = .35 + q * .095 + sh, 2.55, .30
            bl = 0 if (.86 < u < .885) else 1
            o.location = (x, y, h) if gone else (0, 0, -9)
            o.scale = (.060, .018, .070 * max(.08, bl))
            p.location = (x + .018 * math.sin(3 * t), y - .02, h) if gone and bl else (0, 0, -9)
        v.put(t, (1.55, 3.35, 0), -.5, look=(-.6, -.1 + .5 * ap), wide=lerp(.6, 1.2, max(0, min(1, ap))), blink=lt - .9, brow=.8, head=(-.04, -.04, 0), tilt=.1)
        dolly(u, (.45, -.75, 1.35), (-.25, -.35, 1.15), (.05, 3.0, 1.12), (.18, 3.0, .85), 24, (.05, -.05))
        return {}
    return anim


def s_sew(S, T):
    """The sewing machine sings, a needle as long as an arm; cotton comes like a cloud out of a sack, cloth rolls itself round the ribs, patches fly to their places, and it sits down with a plop on a ring of eggs of resin, which shine like honey."""
    _shop()
    M = Model(1.3)
    EE = K.empty("rse", (.45, 3.2, .0))
    LG = _reggs(EE, 14, .92, (0, 0, .13))
    SM = K.empty("sew", (-1.72, 3.6, 0))
    hb(S0.WALN(0), SM, (0, 0, .70), (.46, .26, .03), bevel=.01)
    for q in (-1, 1):
        K.tube("sew", [(q * .38, -.2, 0), (q * .30, 0, .35), (q * .38, .2, .68)], .022, S0.INK(), SM)
    bk = K.pbr("e_smb", (.022, .032, .026), .25, coat=1.)
    hb(bk, SM, (0, 0, .78), (.34, .13, .05), bevel=.02)
    hb(bk, SM, (.26, 0, 1.0), (.07, .09, .22), bevel=.03)
    hb(bk, SM, (0, 0, 1.20), (.33, .085, .06), bevel=.03)
    hb(bk, SM, (-.27, 0, 1.10), (.055, .075, .13), bevel=.02)
    WH = K.empty("swh", (.36, 0, 1.12), SM)
    ring(O.BRASS(), WH, (0, 0, 0), .12, .020, (0, PI / 2, 0))
    for i in range(3):
        cyl(O.BRASS(), WH, (0, 0, 0), .010, .24, (PI * i / 3, 0, 0))
    ND = cyl(O.BRASS(), SM, (-.27, 0, .92), .008, .20)
    q = np.random.default_rng(3).random((40, 4))
    CT = [ball(_cotton(i % 2), None, (0, 0, -9), .08) for i in range(40)]
    z = S0.ziad()

    def anim(t, lt, u):
        WH.rotation_euler = (-22 * t, 0, 0)
        ND.location.z = .92 + .05 * math.sin(44 * t)
        k = ease(seg(u, .18, .62))
        dn = ease(seg(u, .66, .76))
        bo = -.06 * math.sin(PI * seg(u, .76, .84))
        M.put(t, (.45, 3.2, lerp(.55, .05, dn) + bo), -.08, apart=0, cover=k, frame=1, nod=.05 * math.sin(2 * t), turn=.15 * math.sin(1.4 * t))
        for i, P_ in enumerate(M.PT):
            f = ease(seg(u, .46 + .06 * i, .58 + .06 * i))
            P_.scale = (max(.0001, f),) * 3
        for i, o in enumerate(CT):
            f = (lt * .55 + q[i, 0]) % 1
            on = u < .64
            s0 = Vector((-1.5, 3.0, .85))
            e = Vector((.45 + .5 * (q[i, 1] - .5), 3.0, .85 + .3 * q[i, 2]))
            p = s0.lerp(e, ease(f)) + Vector((0, .75 * math.sin(PI * f), .75 * math.sin(PI * f) + .15 * math.sin(6 * f + i)))
            o.location = p if on else (0, 0, -9)
            o.scale = ((.06 + .06 * q[i, 3]) * min(1, 6 * (1 - f), 6 * f + .1) + .0001,) * 3
        for a, e, s in LG:
            s.default_value = .10 + .12 * ease(seg(u, .72, .9)) * (.6 + .4 * math.sin(4 * t + a))
        z.location = (-1.02, 2.75, 0)
        zi(T, t, z, (.42, -.38, 1.15 + .05 * math.sin(6 * t), .4, .5), (-.36, -.20, 1.10, -.4, .3), 1, yaw=.40, brows=.7, tilt=.05, blink=lt - .8)
        dolly(u, (-.65, -.85, 1.35), (.35, -.55, 1.20), (-.10, 3.1, 1.02), (.10, 3.1, .82), 23, (-.05, .05))
        return {}
    return anim


def s_job(S, T):
    """The office for the best job in the world: Burghi sits in the nest instead of the model, with slippers, a cup and a time clock that he stamps with his claw; the model stands in the queue behind him with a cardboard suitcase."""
    P.air("grn42", .95)
    _boards()
    hb(mat("e_ocw", (.36, .21, .060), .95, bump=.4, bscale=5, col2=(.30, .17, .05)), None, (0, 5.4, 2.0), (6.5, .08, 2.6), bevel=0)
    V.lathe("nsb", [(0, .05), (.45, .06), (.62, .16), (.80, .20), (1.05, .0)], K.pbr("e_nsm", (.50, .21, .070), .95, bump=.7, bscale=9), None, n=70).location = (-.15, 2.95, 0)
    EE = K.empty("rse", (-.15, 2.95, .10))
    _reggs(EE, 14, .72, (0, 0, .13))
    b = S0.burghi()
    b2 = Model(1.15)
    CK = K.empty("clk", (1.10, 3.25, 0))
    hb(S0.WALN(0), CK, (0, 0, .85), (.24, .16, .85), bevel=.02)
    cyl(S0.CREAM(), CK, (0, -.165, 1.38), .175, .03, (PI / 2, 0, 0), 50)
    ring(O.BRASS(), CK, (0, -.17, 1.38), .18, .022, (PI / 2, 0, 0))
    H1 = K.empty("h1", (0, -.19, 1.38), CK)
    hb(S0.INK(), H1, (0, 0, .055), (.009, .003, .065), bevel=0)
    H2 = K.empty("h2", (0, -.195, 1.38), CK)
    hb(TOM(), H2, (0, 0, .07), (.006, .003, .085), bevel=0)
    hb(O.BRASS(), CK, (0, -.17, .95), (.13, .02, .05), bevel=.006)
    CD = hb(S0.CREAM(), None, (0, 0, 0), (.065, .004, .13), bevel=.001)
    CP = K.empty("cup", (0, 0, 0))
    V.lathe("cup", [(0, 0), (.05, 0), (.07, .10), (.062, .10), (.045, .01)], TOM(), CP, n=30)
    ring(TOM(), CP, (.085, 0, .055), .032, .010, (PI / 2, 0, 0))
    SL = [ball(K.pbr("e_slp", (.62, .30, .06), .95, bump=1.2, bscale=26), None, (0, 0, 0), (.085, .15, .055)) for _ in range(2)]
    SU = K.empty("sui", (0, 0, 0))
    hb(S0.LEATHER(), SU, (0, 0, .15), (.22, .08, .15), bevel=.02)
    K.tube("sui", [(-.07, 0, .30), (-.05, 0, .36), (.05, 0, .36), (.07, 0, .30)], .013, S0.INK(), SU)
    keylight(1.1, (0, 2.9, 1.1))

    def anim(t, lt, u):
        H1.rotation_euler, H2.rotation_euler = (0, .5 + 1.2 * lt, 0), (0, 14 * lt, 0)
        st = math.sin(PI * seg(u, .28, .44))
        bu(T, t, lt, b, -.15, 3.0, .15 * st, z=.14 + .02 * math.sin(3 * t), look=(.8 * st, .1), wide=lerp(.45, .9, st), brow=.6, tilt=.06 * math.sin(1.5 * t), nod=-.03, arms=(1.45, 1.1 + .7 * st), blink=lt - 1.2)
        CP.location, CP.rotation_euler = (-.66, 2.72, .98 + .03 * math.sin(1.5 * t)), (0, .10 * math.sin(1.5 * t), 0)
        p0, p1 = Vector((.42, 2.66, .90)), Vector((1.08, 3.05, 1.02))
        CD.location = p0.lerp(p1, st)
        CD.rotation_euler = (0, .3 * (1 - st), 0)
        for i, o in enumerate(SL):
            o.location, o.rotation_euler = (-.30 + .30 * i, 2.20, .28 + .02 * math.sin(4 * t + i)), (.7 + .12 * math.sin(4 * t + 2 * i), 0, (i - .5) * -.4)
        b2.put(t, (1.95, 3.0, .02 * abs(math.sin(5 * t))), -.75, nod=.10 * math.sin(2.2 * t), turn=.25 * math.sin(1.3 * t))
        SU.location = (1.55, 2.45, 0)
        dolly(u, (.55, -.75, 1.15), (.0, -.55, 1.30), (.25, 3.0, .92), (.32, 3.0, .95), 24, (.05, -.05))
        return {}
    return anim


def s_heat(S, T):
    """Night in the workshop, and we see warmth: the model glows orange from inside; the eggs close to it glow too, those further out stay dark; Ziad stretches his arms from one to another and cannot reach both ends."""
    P.air("ngt42", .55)
    _boards()
    M = Model(1.35)
    hm = K.pbr("e_htm", (.40, .10, .015), .7, emit=(1, .20, .01), es=.34)
    hm2 = K.pbr("e_htn", (.42, .12, .03), .7, emit=(1, .22, .03), es=.28)

    def paint(e, m):
        for o in e.children:
            if getattr(o, "data", None) is not None and hasattr(o.data, "materials"):
                o.data.materials.clear()
                o.data.materials.append(m)
            paint(o, m)
    paint(M.BO, hm)
    paint(M.NK, hm2)
    for q, W_ in M.WG:
        paint(W_, hm2)
    EE = K.empty("rse", (.20, 3.1, .0))
    LG = _reggs(EE, 12, .98, (0, 0, .13)) + _reggs2(EE)
    hb(K.pbr("e_nsn", (.10, .070, .032), .95, bump=.8, bscale=9), None, (.20, 3.1, .02), (1.9, 1.35, .03), bevel=.02)
    WV = [ring(glow("e_wv", (1, .34, .05), 1.2), None, (0, 0, 0), 1., .008) for _ in range(3)]
    HL = K.light("POINT", (.2, 2.7, .6), 55, (1, .42, .10), .5)
    HL.visible_glossy = False
    z = S0.ziad()
    keylight(.62, (0, 3, 1.1))

    def anim(t, lt, u):
        k = ease(seg(u, .04, .20))
        br = 1 + .05 * math.sin(2.4 * t)
        HL.data.energy = 26 * k * br
        M.put(t, (.20, 3.1, .05), 0, nod=.04 * math.sin(2 * t), turn=.2 * math.sin(1.2 * t))
        for i, (a, e, s) in enumerate(LG):
            inner = i < 12
            f = ease(seg(u, .20 + .012 * (i % 12), .36 + .012 * (i % 12)))
            s.default_value = (.36 if inner else .012) * f * br
        for i, o in enumerate(WV):
            f = (lt * .40 + i / 3) % 1
            o.location = (.20, 3.1, .20)
            r = .55 + .62 * f
            o.scale = (r, r * .82, 1 - .7 * f)
        w = .5 + .5 * math.sin(2.2 * t)
        z.location = (-1.52, 2.55, -.10)
        zi(T, t, z, (.60, -.24, lerp(.72, .95, w), .5, .2), (-.50, -.30, lerp(1.0, .80, w), -.5, .2), 1, yaw=.40, pitch=.15, brows=.9, lean=.10 * (w - .3), tilt=.05, blink=lt - .8)
        dolly(u, (.45, -.55, 1.95), (-.15, -.35, 1.65), (.0, 3.0, .75), (.05, 3.0, .72), 24, (.05, -.04))
        return {}
    return anim


def _reggs2(E):
    """The outer ring of eggs."""
    L = []
    for i in range(16):
        a = 2 * PI * (i + .5) / 16
        m = K.pbr("e_rso%d" % i, (.50, .42, .26), .22, coat=1., emit=(1, .22, .03), es=0.)
        e = egg(E, (1.42 * math.cos(a), 1.16 * math.sin(a), .13), 2.0, (0, PI / 2 - .2, a), i, m)
        L.append((a, e, m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]))
    return L


def s_cold(S, T):
    """At the edge of the nest a cold egg shivers with little teeth; Burghi knits, breathes on it, wraps it in his bow tie, puts it under his arm; a second shivers, a third, ten; he runs along the row, out of breath."""
    S0.gobi(.80, "ngt42", flat=9)
    O.stars(260, 6, 62., 1.4)
    b = S0.burghi(bow=False)
    EG = []
    for i in range(9):
        E = egg(None, (-1.7 + .46 * i, 2.55 + .10 * math.sin(2 * i), .20), 3.1, (0, 0, 0), i)
        ey = []
        for q in (-1, 1):
            ball(S0.CREAM(), E, (q * .015, -.036, .020), .0145)
            ey.append((q, ball(S0.INK(), E, (q * .016, -.050, .020), .0062)))
        mt = hb(S0.CREAM(), E, (0, -.0395, -.012), (.013, .003, .0055), bevel=.001)
        EG.append((E, ey, mt))
    SC = []
    for i in range(3):
        a, c = np.meshgrid(np.linspace(0, 2 * PI, 40), np.linspace(0, 1, 8))
        SC.append(K.mesh("scr", np.stack([.125 * np.cos(a) * (1 + .05 * np.sin(9 * a)), .125 * np.sin(a), .10 * c - .10], -1).reshape(-1, 3), OK.grid(40, 8), K.pbr("e_swl%d" % i, ((.55, .12, .035), (.68, .42, .08), (.055, .22, .12))[i], .95, bump=1.6, bscale=20), None))
    PF = [ball(K.pbr("e_flr", (.86, .78, .60), 1., sss=.3), None, (0, 0, -9), .05) for _ in range(14)]
    q = np.random.default_rng(3).random((14, 3))
    keylight(.95, (0, 2.6, .8))

    def anim(t, lt, u):
        x = -1.55 + 3.3 * ease(seg(u, .10, .92)) if u > .1 else -1.55
        for i, (E, ey, mt) in enumerate(EG):
            sv = 1. if not (i < 3 and u > (.28, .46, .62)[i]) else .0
            E.rotation_euler = (0, .07 * math.sin(38 * t + 2 * i) * sv, .05 * math.sin(33 * t + i) * sv)
            E.location.x = -1.7 + .46 * i + .008 * math.sin(41 * t + i) * sv
            for s, p in ey:
                p.location.x = s * .016 + .005 * max(-1, min(1, (x - E.location.x) * 1.5))
                p.location.z = .024
            mt.scale.z = MZ * (1 + .8 * math.sin(38 * t + i) * sv)
        for i, o in enumerate(SC):
            o.location = (EG[i][0].location.x, EG[i][0].location.y, .20) if u > (.28, .46, .62)[i] else (0, 0, -9)
        for i, o in enumerate(PF):
            f = (lt * 1.4 + q[i, 0]) % 1
            o.location = (x + .06 + .1 * (q[i, 1] - .5), 2.72 - .35 * f, .98 - .45 * f + .1 * q[i, 2])
            o.scale = (.055 * math.sin(PI * f) + .0001,) * 3
        rn = .1 < u < .92
        bu(T, t, lt, b, x - .02, 3.12, .25 * math.sin(5 * t) * rn, z=.05 * abs(math.sin(10 * t)) * rn, look=(.3, -.8), wide=1.1, brow=1.2, nod=.16, tilt=.10 * math.sin(6 * t), arms=(1.3 + .5 * math.sin(9 * t), 1.3 - .5 * math.sin(9 * t)), blink=lt - 1.2)
        dolly(u, (-1.05, -.35, .95), (.85, -.35, 1.05), (-.85, 2.8, .72), (.75, 2.8, .72), 25, (-.04, .05))
        return {}
    MZ = EG[0][2].scale.z
    return anim


def s_nanny(S, T):
    """The sun itself gets up over the dunes with an apron and round cheeks, long arms of light; it rolls up its sleeves and strokes the outer eggs; they turn golden and stop shivering; it wants no money: Ziad offers a coin, it waves it away."""
    S0.gobi(1.15, "dus42", flat=9)
    SN = K.empty("snn", (.75, 8.2, 0))
    gm = K.pbr("e_snb", (.95, .50, .070), .6, emit=(1, .42, .05), es=.32, sss=.2)
    ball(gm, SN, (0, 0, 0), (1.35, .55, 1.35))
    RY = K.empty("rys", (0, .3, 0), SN)
    for i in range(18):
        g = 2 * PI * i / 18
        K.tube("ray", [(1.45 * math.cos(g), 0, 1.45 * math.sin(g)), ((1.85 + .12 * (i % 2)) * math.cos(g), 0, (1.85 + .12 * (i % 2)) * math.sin(g))], .085, gm, RY, [1.3, .3])
    EY = []
    for q in (-1, 1):
        ball(S0.CREAM(), SN, (q * .40, -.50, .28), (.23, .10, .27))
        EY.append((q, ball(S0.INK(), SN, (0, 0, 0), (.095, .05, .12))))
        ball(K.pbr("e_chk2", (.95, .33, .050), .7), SN, (q * .78, -.46, -.14), (.19, .05, .13))
    K.tube("smi", [(-.34, -.56, -.20), (-.17, -.60, -.34), (0, -.61, -.38), (.17, -.60, -.34), (.34, -.56, -.20)], .035, S0.INK(), SN, [.6, 1, 1, 1, .6])
    AP = K.empty("apr", (0, -.62, -1.12), SN)
    hb(S0.CREAM(), AP, (0, 0, 0), (.62, .03, .34), bevel=.05)
    for i in range(7):
        ball(TOM(), AP, (-.5 + .167 * i, -.035, -.20), .035)
    AR = [(q, K.tube("arm", [(0, 0, 0)] * 14, .085, gm, None, [1.4] + [1.] * 12 + [1.4]), [ball(gm, None, (0, 0, 0), .07) for _ in range(4)]) for q in (-1, 1)]
    EE = K.empty("rse", (.45, 3.6, .02))
    LG = _reggs2(EE)
    M = Model(1.15)
    z = S0.ziad()
    CN = cyl(GOLD(), None, (0, 0, 0), .075, .018, (PI / 2, 0, 0), 40)
    KL = K.light("AREA", (.5, 6.5, 2.8), 0, (1, .70, .28), 1.8, (.4, 3.4, 0))
    KL.visible_glossy = False
    keylight(.9, (0, 3.2, 1.0))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .30))
        SN.location.z = lerp(-1.4, 1.95, k) + .03 * math.sin(2 * t)
        SN.rotation_euler = (0, .05 * math.sin(1.7 * t), 0)
        RY.rotation_euler = (0, .35 * t, 0)
        KL.data.energy = 420 * k
        for q, p in EY:
            p.location = (q * .40 + .07 * math.sin(1.4 * t), -.61, .20)
        g = ease(seg(u, .28, .46))
        wv = seg(u, .74, .78) * (1 - seg(u, .94, .97))
        for q, o, F in AR:
            s0 = Vector((.75 + q * 1.15, 7.75, SN.location.z - .25))
            a = 1.5 * t * q + (0 if q > 0 else PI)
            e = Vector((.45 + 1.42 * math.cos(-.6 + .9 * math.sin(a * .7)) * q, 3.6 + .5 * math.sin(a), .42 + .03 * math.sin(5 * t)))
            if q < 0 and wv > 0:
                e = e.lerp(Vector((-.62 + .20 * math.sin(11 * t), 3.0, 1.35)), wv)
            e = s0.lerp(e, max(.02, g))
            P_ = [s0.lerp(e, i / 13) + Vector((q * .55 * math.sin(PI * i / 13), 0, .75 * math.sin(PI * i / 13))) for i in range(14)]
            A.pts(o, [tuple(p) for p in P_])
            for i, f in enumerate(F):
                f.location = e + Vector((.07 * (i - 1.5), -.09 + .02 * abs(i - 1.5), -.03))
                f.scale = (.042, .085, .035)
        for i, (a, e, s) in enumerate(LG):
            s.default_value = .30 * ease(seg(u, .40 + .015 * i, .55 + .015 * i))
            e.rotation_euler.x = .10 * math.sin(36 * t + i) * (1 - ease(seg(u, .40 + .015 * i, .55 + .015 * i)))
        M.put(t, (.45, 3.6, .04), 0, nod=-.10 * k + .04 * math.sin(2 * t), turn=.2 * math.sin(1.2 * t))
        z.location = (-1.45, 2.80, 0)
        co = ease(seg(u, .58, .70)) * (1 - ease(seg(u, .84, .94)))
        zi(T, t, z, (.44, -.34, lerp(1.02, 1.30, co), .4, .5), (-.24, -.30, 1.0, -.1, .1), 1, yaw=.42, brows=.8, tilt=.05, blink=lt - .8)
        CN.location = (-.97, 2.42, lerp(1.10, 1.38, co)) if u > .52 else (0, 0, -9)
        dolly(u, (.45, -.95, 1.25), (-.30, -.75, 1.45), (.10, 4.0, 1.28), (.05, 4.0, 1.42), 21, (.05, -.05))
        return {}
    return anim


def s_roof(S, T):
    """Burghi the builder: he has already put a roof on the nest, with tiles, a chimney and a weathercock; he hears the answer, looks up, turns red; the sun leans on the roof, it slides off like a hat; Rishe sits under it with folded wings and says nothing."""
    S0.gobi(1.1, flat=9)
    v, b = Rishe(False, 1.0), S0.burghi()
    S0.Nest((.35, 3.3, 0), 15, .52, 1.15, 1, 1.75)
    for x in (-.55, 1.25):
        for y in (2.85, 3.85):
            cyl(S0.WALN(1), None, (x, y, .62), .035, 1.24)
    RF = K.empty("rof", (0, 0, 0))
    tl = [K.pbr("e_til%d" % i, c, .85, bump=.6, bscale=12) for i, c in enumerate(((.46, .13, .045), (.38, .10, .035), (.54, .18, .06)))]
    for s in (-1, 1):
        for j in range(6):
            for i in range(9):
                p = (.02 + .185 * j) * s
                hb(tl[(i * 2 + j) % 3], RF, (p * .92, -.70 + .175 * i, .58 - .50 * abs(p)), (.105, .085, .014), (0, s * .46, 0), .012)
    cyl(tl[1], RF, (0, 0, .62), .045, 1.6, (PI / 2, 0, 0))
    hb(K.pbr("e_brk", (.36, .13, .055), .95, bump=1., bscale=9), RF, (.48, .2, .62), (.11, .11, .24), bevel=.015)
    WC = K.empty("wck", (-.35, -.2, .98), RF)
    cyl(S0.INK(), RF, (-.35, -.2, .72), .010, .5)
    ball(O.BRASS(), WC, (0, 0, 0), (.12, .018, .06))
    ball(O.BRASS(), WC, (.10, 0, .085), (.035, .018, .05))
    ball(O.BRASS(), WC, (-.12, 0, .06), (.05, .014, .085), (0, -.6, 0))
    HM = K.empty("hmr", (0, 0, 0))
    cyl(S0.WALN(2), HM, (0, 0, .12), .016, .30)
    hb(S0.INK(), HM, (0, 0, .28), (.085, .035, .035), bevel=.008)
    SU = K.light("SPOT", (1.5, 1.2, 5.), 0, (1, .80, .42), .2, (.35, 3.3, .4), angle=36, blend=.4)
    SU.visible_glossy = False
    keylight(1.05, (0, 3, 1.0))
    DS = S0.dust(110)

    def anim(t, lt, u):
        DS(t)
        f = seg(u, .58, .88)
        q = f * f
        an = -.75 * ease(seg(u, .56, .72))
        RF.location = (.35 + 2.0 * q + .012 * math.sin(30 * t) * (.5 < u < .58), 3.3, 1.22 + .10 * math.sin(PI * min(1, 2 * f)) - 1.35 * q)
        RF.rotation_euler = (0, -an + .6 * q, 0)
        WC.rotation_euler = (0, 0, 2.6 * t)
        SU.data.energy = 1500 * ease(seg(u, .66, .84))
        hm = max(0, math.sin(15 * t)) * (u < .26)
        h = ease(seg(u, .28, .40))
        bu(T, t, lt, b, -1.12, 2.75, .50 - .15 * h, z=.04 * hm, look=(.6, lerp(.4, .9, h) - 1.2 * ease(seg(u, .84, .92))), wide=lerp(.8, 1.3, h), brow=lerp(.2, 1.2, h), nod=-.08 * h, tilt=.06 * math.sin(3 * t), arms=(1.1, lerp(1.7 + .3 * hm, 1.2, h)), blink=lt - 1.2)
        HM.location = (-.58, 2.42, lerp(1.10 + .12 * hm, .84, h))
        HM.rotation_euler = (0, lerp(.3 + .9 * (1 - hm), 1.9, h), 0)
        v.put(t, (.35, 3.42, .05), 0, crouch=1., look=(-.5 + 1.2 * ease(seg(u, .60, .85)), .1 + .4 * h), wide=lerp(.25, .5, f), blink=lt - .9, brow=-.8 + 1.2 * f, wing=.75, turn=.30 * ease(seg(u, .62, .85)), lift=0)
        dolly(u, (.50, -.95, 1.10), (-.20, -.85, 1.30), (.05, 3.1, .98), (.25, 3.1, .95), 23, (.05, -.05))
        return {}
    return anim
