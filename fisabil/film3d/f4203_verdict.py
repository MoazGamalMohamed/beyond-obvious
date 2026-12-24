"""FILM 42, scene 3: the quick verdict.

Lines: 0 Z a great scholar looked at the beak and the eggs... and said: thief! | 1 B this fast?! without a question?! without tea?! | 2 Z he thought the eggs belonged to another dinosaur... one that filled the place! | 3 B and that she came to steal breakfast... and died while stealing! | 4 Z so he named her: egg thief... lover of the horned ones! | 5 B this is not a name! this is a police report! | 6 Z but he wrote himself: perhaps this name deceives us! | 7 B and nobody read this line?! | 8 Z nobody! and she remained a thief... for seventy years!"""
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
SOURCES = [(0, 0, "Arizona State University"), (2, 2, "Arizona State University"), (4, 4, "Arizona State University"), (6, 6, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_stamp)), dict(t0=w(1) - .3, f=live(s_tea)), dict(t0=w(2) - .3, f=live(s_horned)), dict(t0=w(3) - .3, f=live(s_stage)),
            dict(t0=w(4) - .3, f=live(s_plate)), dict(t0=w(5) - .3, f=live(s_report)), dict(t0=w(6) - .3, f=live(s_line)), dict(t0=w(7) - .3, f=live(s_readers)),
            dict(t0=w(8) - .3, f=live(s_seventy))]


def _study(k=1., books=True):
    """The scholar's study: ochre wall, a round window, books up to the ceiling."""
    P.air("bak42", .75 * k)
    hb(mat("e_ocw", (.36, .20, .055), .95, bump=.4, bscale=5, col2=(.30, .165, .048)), None, (0, 5.6, 2.0), (6.5, .08, 2.6), bevel=0)
    for i in range(-12, 13):
        hb(S0.WALN(i % 3), None, (.5 * i, 2.5, -.03), (.243, 5.0, .03), bevel=.006)
    r = random.Random(6)
    if books:
        for s in (-1, 1):
            hb(S0.WALN(0), None, (s * 3.0, 5.3, 1.7), (1.25, .20, 1.75), bevel=.01)
            for j in range(6):
                hb(S0.WALN(1), None, (s * 3.0, 5.06, .10 + .58 * j), (1.22, .10, .02), bevel=0)
                x = -1.15
                while x < 1.1:
                    w, h = r.uniform(.030, .060), r.uniform(.17, .25)
                    k = r.randrange(5)
                    hb(mat("e_bk%d" % k, ((.34, .075, .030), (.09, .17, .075), (.52, .33, .10), (.17, .095, .040), (.07, .10, .060))[k], .8), None, (s * 3.0 + x + w, 5.02, .13 + .58 * j + h), (w, .11, h), (0, r.uniform(-.06, .06), 0), .006)
                    x += 2 * w + .004
    keylight(1.05 * k, (0, 3, 1.1))


def _scholar(loc=(0, 3, 0), rot=0., s=1.12):
    f = Z.folk("expert1", loc, rot, s)
    S0.specs(f)
    return f


def s_stamp(S, T):
    """A study full of books; the great scholar looks through his glasses at a beak, at an egg, at his watch; behind him, on ropes, hangs a stamp as large as a door; he pulls the cord; the house jumps."""
    _study()
    f = _scholar((-.95, 3.0, 0), .35)
    v = Rishe(True, .95)
    ST = K.empty("stp", (0, 0, 0))
    hb(S0.WALN(1), ST, (0, 0, .12), (.62, .55, .12), bevel=.03)
    V.lathe("stp", [(.16, .24), (.10, .40), (.09, .62), (.19, .80), (.22, .95), (.12, 1.08), (0, 1.10)], S0.WALN(0), ST, n=50)
    hb(TOM(), ST, (0, 0, -.02), (.60, .53, .02), bevel=.01)
    for s in (-1, 1):
        K.tube("rop", [(s * .5, 0, .24), (s * .5, 0, 5)], .018, U.SAFF(), ST)
    CD = K.tube("crd", [(0, 0, 0)] * 8, .010, TOM(), None)
    PF = S0.Splash(80, (.80, .55, .24), .2, 5, .016)
    MK = hb(TOM(), None, (.75, 2.95, .008), (.60, .53, .006), bevel=0)

    def anim(t, lt, u):
        k = seg(u, .62, .70)
        up = ease(seg(u, .84, 1.))
        z_ = lerp(2.05, .06, k ** 2) + .55 * up
        ST.location, ST.rotation_euler = (.75, 2.95, z_ + .015 * math.sin(2 * t) * (k == 0)), (0, .02 * math.sin(1.5 * t) * (k == 0), 0)
        hit = u > .70
        q = math.exp(-14 * max(0, u - .70)) * hit
        PF.set(lt, .70 * lt / max(u, 1e-6), (.75, 2.8, .05), .8) if hit else PF.set(0, 1, (0, 0, -9), .1)
        MK.location.z = .008 if hit else -1
        h = lerp(1.25, .85, seg(u, .56, .64))
        A.pts(CD, [(lerp(-.58, .10, j / 7), 2.70, lerp(h, 3.4, (j / 7) ** 1.0)) for j in range(8)])
        sm = .30 if hit else 1.
        v.put(t, (.75 + 1.25 * ease(seg(u, .62, .68)), 2.75, 0), lerp(-.35, -.8, seg(u, .62, .68)), look=(-.6, .1 + .8 * seg(u, .40, .55)), wide=.7 + .5 * seg(u, .4, .7), blink=lt - .9, brow=.4 * sm, turn=-.2, wing=.6 * ease(seg(u, .60, .68)))
        f.pose(t, look=(.6 * math.cos(3 * PI * min(u, .55) * 1.2), -.2), wide=.5, brow=-.5, yaw=.15, nod=.05, tilt=.05 * math.sin(2 * t), lean=0, talk=.5 * (u < .7), blink=lt - 1.2, a=(-.24, -.36, 1.0), b=(.34, -.30, h / 1.12), bob=.01 + .05 * q)
        dolly(u, (.45, -1.0, 1.05 + .05 * q * math.sin(60 * u)), (-.30, -.85, 1.45 + .05 * q * math.sin(60 * u)), (.0, 3.2, 1.28), (.12, 3.2, 1.12), 23, (.05, -.05))
        return {}
    return anim


def s_tea(S, T):
    """Burghi on the carpet with a tray: the teapot is still pouring into the first cup, the tea has not even arrived; he looks at the stamp, at the cup, at his stopwatch; steam curls into a question mark."""
    _study()
    b = S0.burghi()
    TR = K.empty("tra", (0, 0, 0))
    cyl(O.BRASS(), TR, (0, 0, 0), .34, .018, (0, 0, 0), 60)
    V.lathe("tpt", [(0, .02), (.12, .02), (.17, .10), (.15, .19), (.07, .23), (.03, .25), (.02, .28), (0, .285)], K.pbr("e_tpt", (.42, .085, .030), .2, coat=1.), TR, n=50).location = (-.12, 0, 0)
    K.tube("tpt", [(.04, 0, .10), (.12, 0, .13), (.16, 0, .20), (.21, 0, .22)], .022, K.pbr("e_tpt", (.42, .085, .030), .2, coat=1.), TR, [1.3, 1, .8, .7])
    for x, y in ((.24, 0), (.10, -.20)):
        V.lathe("tcp", [(0, .01), (.04, .01), (.075, .07), (.080, .10), (.072, .10), (.03, .02)], S0.CREAM(), TR, n=36).location = (x, y, .01)
    TE = K.tube("tea", [(0, 0, 0)] * 8, .008, K.pbr("e_tea", (.34, .10, .015), .1, coat=1.), TR)
    WA = K.empty("wat", (0, 0, 0))
    cyl(O.BRASS(), WA, (0, 0, 0), .13, .05, (PI / 2, 0, 0))
    cyl(S0.CREAM(), WA, (0, -.027, 0), .11, .004, (PI / 2, 0, 0))
    cyl(O.BRASS(), WA, (0, 0, .15), .025, .05)
    HD = hb(TOM(), WA, (0, -.034, .040), (.006, .003, .045), bevel=0)
    SM = W.Dots(110, (.86, .80, .56), .5, "e_stm")
    ask = np.array([(.13, .52), (.15, .64), (.06, .74), (-.06, .72), (-.10, .62), (-.03, .53), (0, .44), (0, .34)])
    ask = np.stack([np.interp(np.linspace(0, 7, 100), range(8), ask[:, i]) for i in (0, 1)], 1)
    r = np.random.default_rng(2).random((110, 3))

    def anim(t, lt, u):
        ro = .05 * math.sin(3 * t)
        TR.location, TR.rotation_euler = (-.40, 2.05, 1.02), (0, ro, 0)
        q = seg(u, .0, .5)
        A.pts(TE, [(.21 + .03 * (j / 7), 0, lerp(.22, lerp(.20, .06, q), (j / 7) ** 1.5)) for j in range(8)])
        bu(T, t, lt, b, .12, 2.75, -.05, z=.03 * abs(math.sin(6 * t)), look=(.7 * math.sin(2.4 * t), -.4 + .3 * math.sin(3.1 * t)), wide=1.1, brow=1.1, tilt=.10 * math.sin(3 * t), arms=(1.45, 1.55), blink=lt - 1.1)
        WA.location, WA.rotation_euler = (.72, 2.30, 1.18), (0, .10 * math.sin(3 * t), -.2)
        HD.rotation_euler.y = 6 * t
        HD.location = (.040 * math.sin(6 * t), -.034, .040 * math.cos(6 * t))
        k = seg(u, .15, .55)
        p = np.zeros((110, 3))
        p[:100] = np.stack([ask[:, 0], 0 * ask[:, 0], ask[:, 1]], 1)
        p[100:] = np.array([0, 0, .24]) + .03 * (r[100:] - .5)
        up = np.stack([.10 * (r[:, 0] - .5), .04 * (r[:, 1] - .5), .12 + .5 * r[:, 2]], 1)
        P2 = up * (1 - k) + p * k
        SM.set(P2 * np.array([1.25, 1, 1.25]) + np.array([-.16, 2.05, 1.02]) + .014 * np.stack([np.sin(3 * t + 9 * r[:, 0]), 0 * r[:, 0], np.cos(2.4 * t + 9 * r[:, 1])], 1), .010 + .012 * r[:, 2])
        dolly(u, (-.50, -.25, 1.50), (.30, -.10, 1.32), (.05, 2.6, 1.20), (.05, 2.6, 1.26), 27, (-.04, .05))
        return {}
    return anim


def _proto(name="ptc", s=1., c=0):
    """A small horned-faced neighbour: a barrel body, a frill like a collar, a parrot beak. Returns (E, head)."""
    E = K.empty(name, (0, 0, 0))
    E.scale = (s,) * 3
    m = K.pbr("e_pt%d" % c, ((.24, .22, .070), (.40, .24, .075), (.17, .20, .085))[c % 3], .85, bump=.9, bscale=18, col2=((.17, .15, .050), (.29, .16, .055), (.12, .14, .060))[c % 3], cscale=3.)
    h = K.pbr("e_pth", (.52, .36, .14), .6, bump=.5, bscale=20)
    ball(m, E, (0, .30, .42), (.30, .50, .28))
    for x in (-1, 1):
        for y in (.02, .56):
            K.tube(name, [(x * .20, y, .36), (x * .24, y - .02, .18), (x * .23, y - .05, .03)], .080, m, E, [1.3, 1., 1.1])
    K.tube(name, [(0, .70, .42), (0, 1.0, .32), (.10, 1.3, .22)], .12, m, E, [1.3, .8, .2])
    H_ = K.empty(name + "h", (0, -.22, .52), E)
    ball(m, H_, (0, 0, 0), (.20, .22, .18))
    a, c_ = np.meshgrid(np.linspace(-1.9, 1.9, 40), np.linspace(0, 1, 10))
    R_ = .13 + .27 * c_ * (1 + .06 * np.cos(9 * a))
    K.mesh(name, np.stack([R_ * np.sin(a) * 1.05, .06 + .16 * c_, .05 + R_ * np.cos(a) * .95 + .05 * c_], -1).reshape(-1, 3), OK.grid(40, 10), h, H_).modifiers.new("s", "SOLIDIFY").thickness = .035
    V.lathe(name, [(0, 0), (.05, .02), (.10, .10), (.11, .18)], h, H_, n=30).location = (0, -.33, -.10)
    H_.children[-1].rotation_euler = (-1.25, 0, 0)
    ball(h, H_, (0, -.19, .06), (.030, .05, .055))
    for x in (-1, 1):
        ball(h, H_, (x * .20, -.02, -.06), (.075, .06, .045))
        ball(S0.CREAM(), H_, (x * .115, -.135, .070), .058)
        ball(S0.INK(), H_, (x * .125, -.185, .070), (.024, .018, .030))
    return E, H_


def s_horned(S, T):
    """The neighbours: as far as the dunes reach the desert is full of small fat dinosaurs with collars; they queue, they push, they chat, one wears a tea cosy; in the middle of them one nest, and one finger from the sky that points: yours!"""
    S0.gobi(1.05, flat=9)
    PR = [_proto("pt%d" % i, .92 if i < 9 else .8, i) for i in range(15)]
    XY = [(-2.0, 3.3), (-1.05, 4.2), (1.15, 4.1), (2.05, 3.2), (-2.9, 4.6), (.05, 5.1), (2.7, 4.7), (-1.7, 5.7), (1.4, 5.9), (-3.8, 6.4), (-.4, 7.0), (3.3, 6.8), (-2.2, 7.8), (1.8, 8.4), (4.6, 8.2)]
    Nest((0, 2.95, 0), 14, .40, 1., 2)
    HN = K.empty("fng", (0, 0, 0))
    K.tube("fng", [(0, 0, 0), (0, .06, .28), (0, .10, .60)], .085, mat("e_fgs", (.50, .30, .17), .6, sss=.2), HN, [.85, 1., 1.1])
    cyl(S0.CREAM(), HN, (0, .11, .72), .15, .16, (-.10, 0, 0))
    cyl(mat("e_slv", (.10, .16, .075), .9), HN, (0, .20, 1.35), .17, 1.15, (-.12, 0, 0))
    keylight(1., (0, 3.4, .8))
    DS = S0.dust(140)

    def anim(t, lt, u):
        DS(t)
        k = ease(seg(u, .45, .62))
        for i, ((E, H_), (x, y)) in enumerate(zip(PR, XY)):
            E.location = (x + .10 * math.sin(.9 * t + i), y, .04 * abs(math.sin(4 * t + 2 * i)) * (i % 3 == 0))
            E.rotation_euler = (0, 0, .25 * math.sin(.7 * t + 2 * i) - .20 * x * .4)
            H_.rotation_euler = (.12 * math.sin(2.3 * t + i) + .15 * k, .10 * math.sin(1.7 * t + i), lerp(.7 * math.sin(1.1 * t + 2.1 * i), -.32 * x * (y < 6), k))
        HN.location, HN.rotation_euler = (.02, 2.80, lerp(3.0, .62, k) + .05 * abs(math.sin(8 * t)) * (u > .62)), (-.12, .05 * math.sin(2 * t), 0)
        dolly(u, (-1.1, -1.0, .95), (.30, -.75, 1.75), (.0, 4.0, .75), (.0, 3.7, .75), 22, (-.05, .05))
        return {}
    return anim


def s_stage(S, T):
    """The crime as Burghi plays it on a tiny stage with a red curtain: a dinosaur puppet with a mask on tiptoe, an egg cup, a spoon; it grabs, clutches its heart, turns round three times, falls over with its feet in the air."""
    S0.newsroom(.55, press=False)
    b, z = S0.burghi(), S0.ziad()
    ST = K.empty("stg", (.35, 3.0, 0))
    hb(S0.WALN(0), ST, (0, 0, .45), (.98, .30, .45), bevel=.02)
    for s in (-1, 1):
        hb(S0.WALN(2), ST, (s * .92, 0, 1.35), (.06, .28, .50), bevel=.01)
    hb(GOLD(), ST, (0, -.02, 1.93), (1.02, .30, .10), bevel=.02)
    hb(mat("e_bkd", (.070, .14, .060), .95), ST, (0, .27, 1.38), (.90, .01, .50), bevel=0)
    a, c = np.meshgrid(np.linspace(0, 1, 40), np.linspace(0, 1, 12))
    CU = [K.mesh("cur", np.zeros((480, 3)), OK.grid(40, 12), mat("e_cur", (.50, .040, .016), .8, sss=.05), ST) for _ in range(2)]
    v = Rishe(True, .50)
    MA = [ball(S0.INK(), v.H, (s_ * .105, -.112, .052), (.086, .050, .060)) for s_ in (-1, 1)]
    hb(S0.INK(), v.H, (0, -.15, .055), (.05, .012, .022), bevel=.004)
    for o in MA:
        o.scale = (.086, .046, .070)
    ST_ = [K.tube("str", [(0, 0, 0), (0, 0, 1)], .004, U.SAFF(), None) for _ in range(3)]
    for i in range(3):
        egg(ST, (.42 + .10 * i, -.02, 1.0), .95, (0, 0, 0), i)
    K.light("SPOT", (.35, .9, 2.6), 420, (1, .80, .46), .1, (.35, 3.0, 1.1), angle=34, blend=.4).visible_glossy = False
    keylight(.8, (0, 3, 1.1))

    def anim(t, lt, u):
        op = ease(seg(u, .0, .12))
        for i, o in enumerate(CU):
            s = (-1, 1)[i]
            w = lerp(.90, .20, op)
            A.put(o, np.stack([s * (.90 - w * a), -.20 + .035 * np.sin(38 * a + 2 * t), .90 + .95 * c], -1).reshape(-1, 3))
        k = seg(u, .10, .45)
        d = ease(seg(u, .56, .72))
        x = lerp(-.50, .16, ease(k)) - .28 * d
        w_ = 16 * k
        v.put(t, (.35 + x, 3.0, .90 + .05 * abs(math.sin(w_)) * (k < 1) + .10 * d), lerp(.85, .85 + 6 * PI, seg(u, .48, .62)), look=(.4, -.2), wide=1.1, blink=lt - .8, brow=lerp(-1, 1., seg(u, .46, .5)), step=w_ if 0 < k < 1 else None, wing=.9 * (seg(u, .40, .46) - seg(u, .60, .70)), lift=.4 * seg(u, .40, .46), jaw=.8 * seg(u, .46, .5))
        v.E.rotation_euler.y = 1.5 * d
        for i, o in enumerate(ST_):
            q = Vector((.35 + x + (-.12, 0, .12)[i], 3.0, 1.45 - .3 * d))
            A.pts(o, [tuple(q), (q.x + .02, 3.0, 2.4)])
        bu(T, t, lt, b, -.95, 2.55, .55, z=0, look=(.75, .1), wide=.9, brow=.7, tilt=.10 * math.sin(3 * t), arms=(1.2, 1.55 + .15 * math.sin(7 * t)), blink=lt - 1.3)
        z.location = (1.95, 3.0, 0)
        zi(T, t, z, (.20, -.40, 1.28, -.4, .4), (-.20, -.40, 1.28, .4, .4), 1, yaw=-.55, brows=.2 + .7 * d, tilt=.05, blink=lt - .7)
        dolly(u, (-.35, -.85, 1.45), (.30, -.45, 1.38), (.25, 3.0, 1.22), (.28, 3.0, 1.28), 24, (-.04, .04))
        return {}
    return anim


def s_plate(S, T):
    """The scholar on a ladder paints her door plate, and it gets longer and longer, letter after letter round the corner of the house; under it Rishe looks at a framed heart with a small horned dinosaur in it, and at us: I do not even know him."""
    _study(1., books=False)
    f = _scholar((-1.45, 4.2, .62), .55)
    v = Rishe(True, 1.05)
    LA = K.empty("lad", (-1.45, 4.35, 0))
    for s in (-1, 1):
        hb(S0.WALN(2), LA, (s * .24, 0, .75), (.025, .03, .78), (.08, 0, 0), .004)
    for i in range(5):
        hb(S0.WALN(1), LA, (0, -.02, .16 + .27 * i), (.24, .035, .014), bevel=.004)
    hb(O.BRASS(), None, (.55, 5.48, 2.18), (2.9, .02, .26), bevel=.01)
    r = random.Random(5)
    LT = []
    x = -1.75
    while x < 3.2:
        w = r.uniform(.05, .11)
        E = K.empty("ltr", (x + w, 5.44, 2.18))
        hb(S0.INK(), E, (0, 0, -.06), (w * .92, .006, .022), bevel=.003)
        for i in range(r.randrange(1, 4)):
            hb(S0.INK(), E, (r.uniform(-w, w) * .8, 0, .01), (.018, .006, r.uniform(.05, .13)), bevel=.003)
        if r.random() < .6:
            ball(S0.INK(), E, (0, 0, -.15 if r.random() < .5 else .17), (.022, .010, .022))
        LT.append(E)
        x += 2 * w + .012
    FR = K.empty("frm", (0, 0, 0))
    q = np.linspace(0, 2 * PI, 60)
    HX, HZ = .030 * 16 * np.sin(q) ** 3 / 1.6, .030 * (13 * np.cos(q) - 5 * np.cos(2 * q) - 2 * np.cos(3 * q) - np.cos(4 * q)) / 1.6
    K.tube("frm", list(zip(HX, 0 * q, HZ)), .030, GOLD(), FR)
    K.mesh("frm", [(0, .01, 0)] + list(zip(HX, 0 * q + .01, HZ)), [(0, i + 1, i + 2) for i in range(59)], mat("e_frb", (.40, .10, .035), .9), FR, smooth=False)
    E, H_ = _proto("ptf", .30, 1)
    E.parent = FR
    E.location = (0, -.04, -.17)
    BR = K.empty("brs", (0, 0, 0))
    cyl(S0.WALN(0), BR, (0, 0, -.10), .012, .22)
    ball(S0.INK(), BR, (0, 0, .04), (.022, .022, .045))
    KL = K.light("AREA", (.5, 3.6, 3.4), 60, (1, .84, .55), 1., (.6, 5.4, 2.2))
    KL.visible_glossy = False

    def anim(t, lt, u):
        n = seg(u, .02, .62) * len(LT)
        for i, o in enumerate(LT):
            k = min(1, max(0, n - i))
            o.scale = (max(.0001, k),) * 3
        xb = LT[min(len(LT) - 1, int(n))].location.x
        fx = max(-1.45, xb - .55)
        LA.location.x = f.R.location.x = fx
        BR.location = (xb, 5.25, 2.20 + .05 * math.sin(14 * t))
        BR.rotation_euler = (-.6, .4, 0)
        f.pose(t, look=(.4, .4), wide=.7, brow=.6, yaw=0, nod=-.1, tilt=.05 * math.sin(4 * t), lean=0, talk=0, blink=lt - 1., a=(-.24, -.30, .95), b=(.38, .10, 1.35 + .03 * math.sin(14 * t)), bob=.02)
        lk = seg(u, .60, .70)
        v.put(t, (.30, 2.75, 0), -.12, look=(lerp(.7, 0, lk), lerp(-.2, .1, lk)), wide=.6 + .4 * lk, blink=lt - .9, brow=.8 * lk - .2, turn=lerp(.55, .0, lk), tilt=.12 * lk, wing2=.55, lift=.05, wing=.05)
        FR.location, FR.rotation_euler = (1.10, 2.45, 1.02 + .02 * math.sin(2 * t)), (0, .06 * math.sin(2 * t), .2)
        H_.rotation_euler.z = .5 * math.sin(1.5 * t)
        dolly(u, (-.65, -.65, 1.40), (.40, -.75, 1.50), (.15, 3.6, 1.42), (.35, 3.6, 1.42), 23, (-.04, .05))
        return {}
    return anim


def s_report(S, T):
    """A police station of index cards: Burghi hangs a height chart behind her, fingerprints her claw, holds the number board under her beak; click, front; click, side; she poses, chin up, bag forward."""
    P.air("grn42", .9)
    hb(mat("e_pol", (.085, .13, .060), .95, bump=.3, bscale=6), None, (0, 4.4, 2), (6, .06, 2.4), bevel=0)
    for i in range(-10, 11):
        hb(S0.WALN(i % 3), None, (.6 * i, 2.5, -.03), (.292, 5.0, .03), bevel=.006)
    for i in range(12):
        hb(S0.CREAM(), None, (.35 if i % 2 else .45, 4.33, .3 + .17 * i), (1.35 if i % 2 else 1.45, .003, .007 if i % 4 else .016), bevel=0)
    v, b = Rishe(True, 1.12), S0.burghi()
    BD = K.empty("brd", (0, 0, 0))
    hb(S0.INK(), BD, (0, 0, 0), (.30, .012, .13), bevel=.008)
    S0.num("1923", .17, BD, (0, -.022, -.045), S0.CREAM())
    PD = K.empty("pad", (1.30, 2.6, .92))
    hb(S0.WALN(1), PD, (0, 0, -.48), (.30, .24, .44), bevel=.01)
    hb(S0.CREAM(), PD, (0, 0, -.03), (.22, .18, .008), bevel=.002)
    PR = []
    for i in range(3):
        for a in (-.5, 0, .5):
            o = ball(S0.INK(), PD, (-.12 + .12 * i + .045 * math.sin(a), .02 + .06 * math.cos(a), -.016), (.013, .026, .003), (0, 0, -a))
            PR.append((i, o))
    FL = K.light("AREA", (-.6, .3, 1.9), 0, (1, .90, .66), .5, (.1, 3.2, 1.2))
    FL.visible_glossy = False
    keylight(1., (0, 3.0, 1.2))

    def anim(t, lt, u):
        fl = sum(math.exp(-30 * (u - q)) for q in (.22, .56) if u > q)
        FL.data.energy = 520 * fl
        s = ease(seg(u, .34, .46))
        yw = lerp(0, -1.45, s)
        v.put(t, (.10, 3.35, 0), yw, look=(0, .25), wide=.55, blink=lt - .9, brow=.2, nod=-.14, tilt=.0, turn=.12 * math.sin(2 * t) * (u > .62), wing=.05)
        BD.location = (.10 - .30 * s, 2.72 + .20 * s, .98 + .02 * math.sin(3 * t))
        bu(T, t, lt, b, -1.12, 2.6, .50, z=.06 * abs(math.sin(7 * t)), look=(.6, .2), wide=1.0, brow=-.7, tilt=.06 * math.sin(5 * t), arms=(1.55, 1.15), blink=lt - 1.2)
        for i, o in PR:
            o.scale = (.013, .026, .003) if u > .66 + .08 * i else (.0001,) * 3
        dolly(u, (.45, -.55, 1.30), (-.25, -.65, 1.20), (.02, 3.2, 1.12), (.08, 3.2, 1.12), 25, (.04, -.05))
        return {}
    return anim


def s_line(S, T):
    """The page of his article like a wide field of ink lines at night; Ziad walks over it with a lamp; right at the bottom, tiny, one line glows; he kneels; the scholar's face, grown thoughtful, looks up out of the paper."""
    P.air("ngt42", 1.)
    a, c = np.meshgrid(np.linspace(-14, 14, 80), np.linspace(-2, 34, 90))
    K.mesh("pap", np.stack([a, c, .10 * np.sin(.5 * a) * np.sin(.35 * c) * np.clip((c - 5) / 6, 0, 1) + 3.2 * np.clip((c - 20) / 14, 0, 1) ** 2], -1).reshape(-1, 3), OK.grid(80, 90), S0.PAPER(0), None)
    r = random.Random(7)
    for j in range(30):
        x = -7.5
        while x < 7.5:
            w = r.uniform(.12, .55)
            y = 3.7 + .62 * j
            hb(S0.INK(), None, (x + w, y, .012), (w * .9, .055, .006), bevel=0)
            if r.random() < .7:
                hb(S0.INK(), None, (x + r.uniform(.2, 1.6) * w, y + .10, .012), (.030, .10, .006), bevel=0)
            if r.random() < .5:
                ball(S0.INK(), None, (x + w, y - .15, .012), (.045, .045, .006))
            x += 2 * w + .12
    GL = glow("e_gln", (1, .56, .14), 1.1)
    x, LL = -1.35, []
    while x < 1.4:
        w = r.uniform(.05, .16)
        LL.append(hb(GL, None, (x + w, 2.55, .016), (w * .9, .024, .008), bevel=0))
        if r.random() < .6:
            LL.append(hb(GL, None, (x + w, 2.60, .016), (.014, .05, .008), bevel=0))
        x += 2 * w + .05
    z = S0.ziad()
    f = _scholar((.95, 4.05, -.82), -.35, 1.12)
    PN = K.empty("pen", (0, 0, 0))
    cyl(S0.INK(), PN, (0, 0, .24), .022, .42)
    K.prim("cone", "pen", GOLD(), PN, loc=(0, 0, 0), rot=(PI, 0, 0), radius1=.020, radius2=.002, depth=.09, vertices=16)
    LN = K.empty("lnt", (0, 0, 0))
    cyl(O.BRASS(), LN, (0, 0, -.12), .075, .03)
    cyl(glow("e_lnf", (1, .60, .20), 4.), LN, (0, 0, 0), .045, .16)
    cyl(O.BRASS(), LN, (0, 0, .11), .06, .04)
    ring(O.BRASS(), LN, (0, 0, .20), .07, .008, (PI / 2, 0, 0))
    LT = K.light("POINT", (0, 0, 0), 60, (1, .70, .34), .08)
    LT.visible_glossy = False
    G2 = K.light("AREA", (0, 2.3, .35), 0, (1, .62, .24), 1.6, (0, 3.2, 1.2))
    G2.visible_glossy = False
    keylight(.8, (0, 3.0, .9))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .34))
        g = ease(seg(u, .30, .48))
        x = lerp(-2.3, -.72, k)
        z.location = (x, lerp(4.0, 3.0, k), 0)
        zi(T, t, z, (.42, -.46, 1.02, .3, .3), (-.24, -.24 - .1 * math.sin(8 * t) * (k < 1), 1.0, -.1, .1), 1, yaw=.30, pitch=.22 * g, lean=.10 * g, brows=.4 + .5 * g, blink=lt - .8)
        LN.location = (x + .42, z.location.y - .50, .92)
        LT.location = LN.location + Vector((0, -.05, 0))
        for o in LL:
            o.location.z = .016 if g > .02 else -.1
        G2.data.energy = 26 * g
        f.R.location.z = lerp(-1.6, -.10, ease(seg(u, .36, .60)))
        f.pose(t, look=(-.5, -.5), wide=.6, brow=.9, yaw=-.10, nod=.16, tilt=.08, lean=0, talk=0, blink=lt - 1.3, a=(-.30, -.38, 1.02), b=(.12, -.30, 1.22), bob=.01)
        PN.location, PN.rotation_euler = (.60, 3.50, .98 + f.R.location.z + .02 * math.sin(5 * t)), (.5, -.35, 0)
        dolly(u, (.50, -.55, 1.55), (-.10, -.05, 1.30), (.0, 3.3, .85), (.10, 3.2, .78), 25, (.05, -.05))
        return {}
    return anim


def s_readers(S, T):
    """A reading room: seven heads behind seven newspapers; every one reads only the headline, nods, turns the page, passes it on; Burghi crawls along the table with a magnifier and taps on the small line: here, here!"""
    _study(.95)
    hb(S0.WALN(0), None, (0, 3.0, .70), (3.0, .42, .03), bevel=.01)
    for x in (-2.4, 0, 2.4):
        hb(S0.WALN(1), None, (x, 3.05, .34), (.06, .30, .34), bevel=.01)
    KS = ("clerk1", "lady", "captain", "sailor", "clerk2", "curator", "officer")
    F, PP = [], []
    for i, k in enumerate(KS):
        x = -2.25 + .75 * i
        F.append(Z.folk(k, (x, 3.75, .08), 0, .95))
        PP.append(page(None, (x, 3.32, 1.08), .62, kind="thief"))
        if i % 2:
            V.lathe("tcp", [(0, .01), (.04, .01), (.075, .07), (.080, .10), (.072, .10), (.03, .02)], S0.CREAM(), None, n=36).location = (x + .30, 2.85, .73)
    b = S0.burghi()
    b.scale = (.62,) * 3
    MG = K.empty("mgn", (0, 0, 0))
    ring(O.BRASS(), MG, (0, 0, 0), .17, .018, (PI / 2, 0, 0))
    cyl(K.pbr("e_mgg", (.9, .95, .8), .02, coat=1., alpha=.16), MG, (0, 0, 0), .165, .01, (PI / 2, 0, 0))
    cyl(S0.WALN(1), MG, (.0, 0, -.27), .020, .22)

    def anim(t, lt, u):
        for i, (f, p) in enumerate(zip(F, PP)):
            q = 1.6 * t + .8 * i
            f.pose(t + i, look=(.2 * math.sin(q), .1), wide=.40, brow=.1, yaw=0, nod=.10 * max(0, math.sin(2 * q)), tilt=.04 * math.sin(q), lean=0, talk=0, blink=lt - .3 * i, a=(-.22, -.40, 1.05), b=(.22, -.40, 1.05), bob=.01)
            p.location.z = 1.02 + .02 * math.sin(q)
            p.rotation_euler = (-.12, .03 * math.sin(q), .5 * max(0, math.sin(.8 * t + 1.7 * i)) ** 8)
        x = lerp(-1.55, .95, u)
        bu(T, t, lt, b, x, 2.82, .35, z=.735 + .04 * abs(math.sin(9 * t)), look=(.4, .3), wide=1.1, brow=1.1 - 1.4 * (u > .5), tilt=.10 * math.sin(4 * t), arms=(1.3, 1.6), blink=lt - 1.)
        MG.location, MG.rotation_euler = (x + .40, 2.62, 1.22 + .04 * abs(math.sin(9 * t))), (0, .3, .1)
        dolly(u, (-1.05, .05, 1.45), (.55, .10, 1.35), (-.75, 3.4, 1.12), (.55, 3.4, 1.12), 26, (-.04, .04))
        return {}
    return anim


def s_seventy(S, T):
    """Seventy years in one shot: she stands on a corner under a lamp with her handbag, and the world runs past: hats, prams, a tram, taller houses, moons; on every wall the same poster, always the same mask; snow and leaves fall on her crest."""
    P.air("ngt42", 1.05)
    for i in range(-14, 15):
        for j in range(5):
            hb(K.pbr("e_cob", (.13, .105, .060), .7, bump=.5, bscale=9, col2=(.18, .14, .075)), None, (.42 * i + .21 * (j % 2), 1.4 + .42 * j, -.06), (.20, .20, .06), bevel=.05)
    HO = []
    r = random.Random(9)
    for i in range(8):
        E = K.empty("hou", (-6 + 1.72 * i, 5.4, 0))
        w = (.24, .10, .040) if i % 3 == 0 else (.34, .22, .075) if i % 3 == 1 else (.10, .14, .070)
        hb(mat("e_ho%d" % (i % 3), w, .95, bump=.5, bscale=6), E, (0, 0, 1.6), (.84, .5, 1.6), bevel=.01)
        for x in (-.42, .42):
            for z_ in (1.6, 2.45):
                hb(glow("e_wn%d" % r.randrange(2), (1, .58, .18), r.choice((.35, .75))), E, (x, -.505, z_), (.17, .01, .24), bevel=.004)
        page(E, (0, -.52, .92), .78, kind="thief", old=True)
        HO.append(E)
    MO = ball(glow("e_mo", (1, .66, .26), .9), None, (0, 40, 14), (1.8, .2, 1.8))
    v = Rishe(True, 1.12)
    cyl(S0.INK(), None, (.85, 3.0, 1.35), .035, 2.7)
    V.lathe("lpp", [(.02, .34), (.16, .22), (.13, .0), (.05, -.05)], O.BRASS(), None, n=6).location = (.85, 3.0, 2.68)
    ball(glow("e_lpb", (1, .66, .26), 4.), None, (.85, 3.0, 2.78), .09)
    K.light("SPOT", (.75, 2.7, 2.75), 260, (1, .76, .42), .12, (.1, 2.9, .4), angle=75, blend=.7).visible_glossy = False
    WK = [Z.folk(k, (0, 0, 0), s * PI / 2, .95) for k, s in (("captain", 1), ("lady", -1), ("clerk2", 1), ("curator", -1), ("sailor", 1), ("clerk1", -1))]
    SN = W.Dots(260, (.86, .78, .52), .35, "e_snw")
    LE = W.Dots(150, (.66, .27, .050), .1, "e_lea")
    q = np.random.default_rng(4).random((260, 4))
    keylight(.85, (0, 3.0, 1.1))

    def anim(t, lt, u):
        g = lt * 1.0
        for i, E in enumerate(HO):
            E.location.x = -6 + (1.72 * i - 1.1 * g) % 13.76
            E.scale.z = 1 + .7 * max(0, u - .1) * (.4 + .6 * (i % 3) / 2)
        an = 2 * PI * (2.2 * u) + .6
        MO.location = (-15 * math.cos(an), 40, 3 + 15 * math.sin(an))
        v.put(t, (-.10, 2.95, 0), 0, look=(.5 * math.sin(2.2 * t), .0), wide=.55 - .2 * u, blink=lt - .9, brow=.8, tilt=.06, nod=.05 + .12 * u, wing=.03)
        for i, f in enumerate(WK):
            s = 1 if i % 2 == 0 else -1
            p = (lt / 2.1 + i / 6) % 1
            f.R.location = (s * lerp(-4.5, 4.5, p), 3.75 + .25 * (i % 3), .03 * abs(math.sin(16 * t + i)))
            f.pose(t + i, look=(0, 0), wide=.5, brow=0, yaw=0, nod=0, tilt=0, lean=.08, talk=0, blink=lt - .2 * i, a=(-.24, -.25 * math.sin(16 * t + i), .82), b=(.24, .25 * math.sin(16 * t + i), .82), bob=.03)
        se = math.sin(2 * PI * 2.2 * u)
        z_ = 3.4 * (1 - (q[:, 0] + .28 * t * (.6 + q[:, 1])) % 1)
        X_ = np.stack([-3.5 + 7 * q[:, 2] + .15 * np.sin(2 * t + 9 * q[:, 3]), 1.6 + 2.8 * q[:, 3], z_], 1)
        SN.set(X_ if se > 0 else X_ - 50, .010 + .012 * q[:, 1])
        LE.set(X_[:150] if se <= 0 else X_[:150] - 50, .018 + .020 * q[:150, 1])
        dolly(u, (-.65, -.90, 1.15), (.35, -.55, 1.40), (.10, 3.0, 1.22), (.0, 3.0, 1.22), 24, (-.05, .04))
        return {}
    return anim
