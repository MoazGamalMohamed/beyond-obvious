"""FILM 42, scene 8: the secret of the cake.

Lines: 0 B why are we in a bakery? never mind! cake! | 1 Z look well! in the heart of the cake there is a hole! | 2 B that is the saddest place in a cake! | 3 Z and the cleverest place in a nest! she sits in the hole... and the eggs are round her! | 4 B so nothing breaks! what an engineer! | 5 Z and some of her relatives were heavier than a hippopotamus! | 6 B a hippopotamus sitting on eggs?! | 7 Z and their nest was wider than three metres! | 8 B that is no nest! that is a playground!"""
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
SOURCES = [(3, 3, "CBC"), (5, 5, "CBC"), (7, 7, "CBC")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_bakery)), dict(t0=w(1) - .3, f=live(s_peek)), dict(t0=w(2) - .3, f=live(s_sad)), dict(t0=w(3) - .3, f=live(s_section)),
            dict(t0=w(4) - .3, f=live(s_engineer)), dict(t0=w(5) - .3, f=live(s_balance)), dict(t0=w(6) - .3, f=live(s_hippo)), dict(t0=w(7) - .3, f=live(s_giant)),
            dict(t0=w(8) - .3, f=live(s_ground))]


CAKE = lambda n=0: K.pbr("e_ck%d" % (n % 4), ((.62, .32, .085), (.50, .22, .055), (.72, .43, .13), (.38, .15, .045))[n % 4], .75, bump=.9, bscale=16, sss=.12)
ICE = lambda n=0: K.pbr("e_ic%d" % (n % 4), ((.90, .76, .46), (.14, .34, .10), (.78, .40, .06), (.22, .085, .030))[n % 4], .25, coat=.8, sss=.2)


def _ringcake(par, loc, r=.30, q=.12, n=0, rot=(0, 0, 0), seed=1):
    """A ring cake with dripping icing and sprinkles."""
    E = K.empty("rck", loc, par)
    E.rotation_euler = rot
    a, c = np.meshgrid(np.linspace(0, 2 * PI, 70), np.linspace(0, 2 * PI, 30))
    fl = 1 + .05 * np.cos(9 * a)
    K.mesh("rck", np.stack([(r + q * np.cos(c) * fl) * np.cos(a), (r + q * np.cos(c) * fl) * np.sin(a), q * .92 * np.sin(c)], -1).reshape(-1, 3), OK.grid(70, 30), CAKE(n), E)
    d = np.linspace(-.35, PI + .35, 24)
    a, c = np.meshgrid(np.linspace(0, 2 * PI, 90), d)
    e = .16 * np.sin(7 * a + seed) + .10 * np.sin(13 * a)
    c = PI / 2 + (c - PI / 2) * (.80 + e * .9)
    K.mesh("rci", np.stack([(r + q * 1.07 * np.cos(c)) * np.cos(a), (r + q * 1.07 * np.cos(c)) * np.sin(a), q * 1.0 * np.sin(c) + .004], -1).reshape(-1, 3), OK.grid(90, 24), ICE(n), E)
    g = random.Random(seed)
    for i in range(26):
        b_, f = g.uniform(0, 2 * PI), g.uniform(.6, 2.5)
        cyl((TOM(), U.SAFF(), S0.TEAL(0))[i % 3], E, ((r + q * 1.09 * math.cos(f)) * math.cos(b_), (r + q * 1.09 * math.cos(f)) * math.sin(b_), q * 1.03 * math.sin(f) + .006), .007, .034, (PI / 2, 0, g.uniform(0, 3)))
    return E


def _bakery(k=1.):
    """Tiles the colour of butter, shelves of ring cakes, an oven with a fire inside, copper pans."""
    P.air("bak42", .85 * k)
    r = random.Random(2)
    for i in range(24):
        for j in range(8):
            hb(K.pbr("e_ti%d" % ((i + j) % 2), ((.62, .42, .15), (.10, .21, .10))[(i + j) % 2], .25, coat=.8), None, (-4.8 + .42 * i, 5.4, .21 + .42 * j), (.205, .03, .205), bevel=.008)
    for i in range(-12, 13):
        for j in range(12):
            hb(K.pbr("e_tf%d" % ((i + j) % 2), ((.40, .17, .060), (.60, .40, .15))[(i + j) % 2], .4, coat=.4), None, (.5 * i, .2 + .5 * j, -.03), (.245, .245, .03), bevel=.006)
    for j, h in enumerate((1.45, 2.15)):
        hb(S0.WALN(0), None, (-1.75, 5.05, h), (1.5, .28, .03), bevel=.008)
        for i in range(5):
            _ringcake(None, (-2.95 + .62 * i, 5.0, h + .13), .17, .078, r.randrange(4), (.35, 0, 0), i + 9 * j)
    hb(K.pbr("e_ovb", (.28, .10, .045), .9, bump=1., bscale=8), None, (1.95, 5.2, 1.05), (.95, .45, 1.05), bevel=.05)
    ball(glow("e_ovg", (1, .36, .06), 1.8), None, (1.95, 4.76, .82), (.48, .02, .36))
    ring(O.BRASS(), None, (1.95, 4.74, .82), .50, .04, (PI / 2, 0, 0)).scale = (1, .76, 1)
    K.light("POINT", (1.95, 4.4, .85), 40 * k, (1, .42, .10), .3).visible_glossy = False
    for i in range(4):
        E = K.empty("pnn", (.9 + .55 * i, 5.2, 2.62))
        V.lathe("pnn", [(0, 0), (.16, .01), (.19, .10), (.175, .10)], O.BRASS(), E, n=40).rotation_euler = (PI / 2, 0, 0)
        hb(S0.INK(), E, (0, -.02, .32), (.014, .01, .16), bevel=.003)
    keylight(1.05 * k, (0, 2.9, 1.1))


def _steam(n=26):
    m = K.pbr("e_flr", (.86, .78, .60), 1., sss=.3)
    O_ = [ball(m, None, (0, 0, -9), .05) for _ in range(n)]
    q = np.random.default_rng(3).random((n, 4))

    def f(t, src, w=.3, h=.8, k=1.):
        for i, o in enumerate(O_):
            a = (t * (.35 + .2 * q[i, 0]) + q[i, 1]) % 1
            o.location = (src[0] + w * (q[i, 2] - .5) * 2 * (.3 + a), src[1] + w * (q[i, 3] - .5) * a, src[2] + h * a)
            o.scale = (max(.0001, .055 * k * math.sin(PI * a)),) * 3
    return f


def s_bakery(S, T):
    """A bell rings over the door; the three stand in a bakery of nothing but rings: on the shelves, on hooks, one rolls over the floor like a wheel; Burghi's eyes go round with it; he has a cake on each arm and one round his neck."""
    _bakery()
    z, b, v = S0.ziad(), S0.burghi(), Rishe(True, 1.0)
    RL = _ringcake(None, (0, 0, 0), .24, .10, 2, seed=5)
    N1 = _ringcake(None, (0, 0, 0), .20, .070, 1, seed=6)
    A1, A2 = _ringcake(None, (0, 0, 0), .11, .045, 0, seed=7), _ringcake(None, (0, 0, 0), .11, .045, 3, seed=8)
    BE = K.empty("bel", (0.35, 4.4, 2.75))
    V.lathe("bel", [(0, .0), (.05, -.01), (.09, -.10), (.15, -.18), (.14, -.18), (.07, -.09)], O.BRASS(), BE, n=40)

    def anim(t, lt, u):
        BE.rotation_euler = (0, .5 * math.sin(14 * t) * math.exp(-1.5 * lt), 0)
        x = lerp(-2.4, 2.8, seg(u, .02, .75))
        RL.location, RL.rotation_euler = (x, 2.20, .35 + .06 * abs(math.sin(5 * t))), (PI / 2, -x / .34, 0)
        ad = ease(seg(u, .52, .62))
        yh = .06 * abs(math.sin(8 * t)) * ad
        bu(T, t, lt, b, .02, 3.0, 0, z=yh, look=(max(-.8, min(.8, x * .6)), lerp(-.5, .4, ad)), wide=1.1 + .2 * ad, brow=1.1, tilt=.10 * math.sin(3 * t), arms=(1.35 + .3 * ad, 1.35 + .3 * ad), blink=lt - 1.1)
        N1.location, N1.rotation_euler = (.02, 2.97, 1.02 + yh + 1.4 * (1 - ease(seg(u, .50, .60)))), (.15, 0, t)
        for s, E, d in ((-1, A1, .56), (1, A2, .64)):
            E.location = (.02 + s * .54, 2.84, .92 + yh + 1.6 * (1 - ease(seg(u, d, d + .08))))
            E.rotation_euler = (.3, s * .5, 0)
        z.location = (-1.38, 3.0, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.40, -.40, 1.20, -.4, .5), 1, yaw=.35, brows=.6, tilt=.05, blink=lt - .7)
        v.put(t, (1.40, 3.2, 0), -.45, look=(-.4, .3), wide=.6, blink=lt - .9, brow=.3, head=(0, -.05 * max(0, math.sin(5 * t)), .03), turn=.3 * math.sin(1.3 * t))
        dolly(u, (.65, -.95, 1.30), (-.35, -.55, 1.40), (.0, 3.3, 1.16), (.02, 3.2, 1.18), 23, (.05, -.05))
        return {}
    return anim


def s_peek(S, T):
    """Through the hole of a cake as through a round window: outside Ziad looks in, holds a magnifying glass in front: his eye fills the ring; he goes back, and Burghi and Rishe push in beside him."""
    _bakery()
    C_ = _ringcake(None, (0, 1.35, 1.32), .43, .19, 0, (PI / 2 - .02, 0, 0), 4)
    z, b, v = S0.ziad(), S0.burghi(), Rishe(False, 1.05)

    def anim(t, lt, u):
        C_.rotation_euler = (PI / 2 - .02, .12 * t, 0)
        k = ease(seg(u, .38, .60))
        z.location = (-.06 - .16 * k, lerp(2.15, 2.75, k), -.18)
        zi(T, t, z, (.34, -.30, 1.0, .2, .2), (-.34, -.30, 1.05, -.2, .2), 1, yaw=.08 * math.sin(2 * t), brows=.8, tilt=.12 * math.sin(1.4 * t), blink=lt - .8)
        bu(T, t, lt, b, lerp(1.6, .34, ease(seg(u, .55, .72))), 2.75, -.1, z=-.16, look=(-.1, .2), wide=1.1, brow=1., tilt=-.14, arms=(1.2, 1.2), blink=lt - 1.2)
        v.put(t, (lerp(1.2, .10, ease(seg(u, .66, .80))), 3.6, lerp(-.4, .12, ease(seg(u, .66, .80)))), 0, look=(0, -.2), wide=.9, blink=lt - .9, brow=.7, nod=.1)
        dolly(u, (.16, -.55, 1.42), (-.10, -.25, 1.30), (.0, 1.35, 1.33), (.0, 1.35, 1.32), 30, (-.10, .06))
        return {}
    return anim


def s_sad(S, T):
    """A little stage of sorrow: Burghi alone on a stool, rain falls from a small cloud of flour, he holds the ring up and puts his claw through the hole; it comes out empty on the other side; a tear of oil; a violin plays by itself."""
    P.air("ngt42", .75)
    _pl()
    b = S0.burghi(visor=False)
    V.lathe("stl", [(0, .30), (.24, .30), (.25, .26), (0, .24)], S0.WALN(1), None, n=40).location = (0, 3, 0)
    for g in range(3):
        a = 2.1 * g + .5
        K.tube("stl", [(.16 * math.cos(a), 3 + .16 * math.sin(a), .26), (.24 * math.cos(a), 3 + .24 * math.sin(a), 0)], .022, S0.WALN(0), None)
    CL = K.empty("cld", (0, 3.0, 2.55))
    for i in range(9):
        ball(K.pbr("e_clw", (.52, .47, .36), 1., sss=.3), CL, (-.52 + .13 * i, .05 * math.sin(3 * i), .06 * math.sin(2.1 * i)), .17 + .05 * math.sin(1.7 * i))
    q = np.random.default_rng(3).random((70, 3))
    DR = W.Dots(70, (.90, .78, .46), .5, "e_rai")
    CK = _ringcake(None, (0, 0, 0), .20, .085, 0, seed=4)
    TE = ball(K.pbr("e_oil", (.30, .16, .03), .08, coat=1.), None, (0, 0, -9), (.024, .02, .036))
    VI = K.empty("vio", (0, 0, 0))
    wd = K.pbr("e_vio", (.42, .13, .035), .25, coat=1., bump=.2, bscale=20)
    for p, s in (((0, 0, 0), (.13, .045, .13)), ((0, 0, .19), (.10, .045, .10)), ((0, 0, .10), (.075, .044, .12))):
        ball(wd, VI, p, s)
    hb(S0.INK(), VI, (0, -.045, .36), (.016, .010, .20), bevel=.004)
    ball(wd, VI, (0, -.045, .58), .030)
    for i in range(4):
        cyl(O.BRASS(), VI, (-.009 + .006 * i, -.060, .24), .0018, .60)
    BO = K.empty("bow", (0, 0, 0))
    cyl(S0.WALN(2), BO, (0, 0, 0), .008, .74, (0, PI / 2, 0))
    cyl(S0.CREAM(), BO, (0, .015, -.025), .004, .70, (0, PI / 2, 0))
    SP = K.light("SPOT", (0, 1.6, 4.2), 900, (1, .82, .50), .1, (0, 3, .7), angle=34, blend=.4)
    SP.visible_glossy = False
    keylight(.62, (0, 2.9, 1.1))

    def anim(t, lt, u):
        CL.location.x = .05 * math.sin(1.1 * t)
        f = (t * 1.1 + q[:, 0]) % 1
        DR.set(np.stack([-.55 + 1.1 * q[:, 1] + .05 * math.sin(1.1 * t), 2.6 + .8 * q[:, 2], 2.45 * (1 - f)], 1), .008 * np.ones(70))
        g = ease(seg(u, .30, .48))
        bu(T, t, lt, b, 0, 3.0, 0, z=.30, look=(-.35, .10), wide=.85, brow=1.2, nod=.06, tilt=-.10 + .04 * math.sin(1.2 * t), arms=(1.85, lerp(.8, 1.55, g)), blink=lt - 1.1)
        CK.location, CK.rotation_euler = (-.48, 2.52, 1.36), (PI / 2, .1 * math.sin(2 * t), .35)
        f = (max(0, lt - 1.2) / 1.6) % 1
        TE.location = (-.16, 2.55, 1.32 - .62 * f * f) if lt > 1.2 else (0, 0, -9)
        VI.location, VI.rotation_euler = (1.22, 3.1, 1.12 + .04 * math.sin(2 * t)), (0, .45, 0)
        BO.location, BO.rotation_euler = (1.28 + .16 * math.sin(2.6 * t), 2.99, 1.30 + .04 * math.sin(2 * t)), (0, .45 + .06 * math.sin(2.6 * t), 0)
        dolly(u, (.45, -1.15, 1.05), (-.15, -.55, 1.35), (.12, 3.0, 1.25), (.10, 3.0, 1.28), 25, (.04, -.03))
        return {}
    return anim


def _pl():
    for i in range(-12, 13):
        hb(S0.WALN(i % 3), None, (.5 * i, 2.5, -.03), (.243, 5.0, .03), bevel=.006)


def s_section(S, T):
    """The ring cake turns, icing becomes sand, sprinkles become eggs; the nest on a turning cake stand; Rishe comes down from above like a lift, exactly into the hole; arrows of light press down on the empty middle, not on the eggs."""
    P.air("dus42", 1.)
    _pl()
    hb(K.pbr("e_dkw", (.055, .115, .060), .95, bump=.4, bscale=4), None, (0, 6.0, 2.0), (7, .08, 2.6), bevel=0)
    ST = K.empty("sta", (.25, 3.1, 0))
    V.lathe("sta", [(.36, 0), (.34, .03), (.08, .08), (.07, .40), (.14, .46), (1.28, .50), (1.30, .53), (0, .54)], O.BRASS(), ST, n=80)
    CK = _ringcake(ST, (0, 0, .72), .68, .22, 0, seed=4)
    NS = S0.Nest((0, 0, .545), 16, .62, 1.0, 2, 1.7)
    NS.E.parent = ST
    v, z = Rishe(False, 1.0), S0.ziad()
    AR = []
    for s in (-1, 0, 1):
        E = K.empty("arr", (0, 0, 0))
        g = glow("e_arr", (1, .60, .16), 1.6)
        cyl(g, E, (0, 0, .14), .018, .22)
        V.lathe("arr", [(0, -.08), (.055, .03), (0, .03)], g, E, n=24)
        AR.append((s, E))
    keylight(1.1, (0, 3, 1.1))

    def anim(t, lt, u):
        k = ease(seg(u, .06, .26))
        ST.rotation_euler = (0, 0, .5 * t)
        CK.scale = (max(.0001, 1 - k), max(.0001, 1 - k), max(.0001, 1 - k))
        NS.E.scale = (max(.0001, k),) * 3
        d = ease(seg(u, .28, .66))
        v.put(t, (.25, 3.18, lerp(2.6, .62, d)), 0, crouch=lerp(.55, 1., d), look=(.1 * math.sin(2 * t), -.7), wide=lerp(1.1, .5, d), blink=lt - .9, brow=.6, wing=lerp(.9, .75, d), lift=.35 * (1 - d) + .12 * math.sin(12 * t) * (1 - d), nod=.15)
        for s, E in AR:
            q = seg(u, .70, .76)
            E.location = (.25 + .10 * s, 2.72, .92 - .16 * ((1.4 * t + .3 * s) % 1)) if q > 0 else (0, 0, -9)
            E.scale = (max(.0001, .9 * q),) * 3
        z.location = (-1.52, 2.75, 0)
        zi(T, t, z, (.46, -.34, lerp(1.45, 1.05, d), .5, .4), (-.24, -.30, 1.0, -.1, .1), 1, yaw=.45, brows=.6, tilt=.05, blink=lt - .8)
        dolly(u, (-.60, -.45, 1.75), (.30, -.75, 1.50), (.0, 3.1, 1.18), (.02, 3.1, .98), 24, (-.05, .05))
        return {}
    return anim


def s_engineer(S, T):
    """A building site with a crane: Rishe in a yellow helmet, a plan rolled out over the red sand; the crane sets the last egg into the ring; Burghi with a plumb line and a spirit level nods to every egg: straight."""
    S0.gobi(1.1, flat=9)
    v, b = Rishe(False, 1.1), S0.burghi(visor=False)
    HE = K.empty("hel", (0, 0, .30), v.H)
    a, c = np.meshgrid(np.linspace(0, 2 * PI, 50), np.linspace(0, PI / 2, 16))
    ylw = K.pbr("e_hlm", (.88, .50, .035), .25, coat=1.)
    K.mesh("hel", np.stack([.155 * np.sin(c) * np.cos(a), .175 * np.sin(c) * np.sin(a), .11 * np.cos(c)], -1).reshape(-1, 3), OK.grid(50, 16), ylw, HE)
    ball(ylw, HE, (0, -.05, .0), (.18, .225, .012))
    HE.location = (0, .0, .115)
    HE.rotation_euler = (.12, 0, 0)
    NS = S0.Nest((.05, 2.75, 0), 13, .46, 1.2, 1, 1.75)
    G = NS.eggs[8]
    base = G.location.copy()
    cr = K.pbr("e_crn", (.80, .36, .035), .4, coat=.5)
    for s in (-1, 1):
        cyl(cr, None, (2.35 + .14 * s, 5.2, 1.9), .030, 3.8)
    for i in range(13):
        K.tube("crn", [(2.21, 5.2, .3 * i), (2.49, 5.2, .3 * i + .3)], .014, cr, None)
    JB = K.empty("jib", (2.35, 5.2, 3.55))
    for q in (-.08, .08):
        cyl(cr, JB, (-1.9, 0, q), .022, 4.6, (0, PI / 2, 0))
    for i in range(16):
        K.tube("jib", [(-4.1 + .28 * i, 0, -.08), (-3.96 + .28 * i, 0, .08), (-3.82 + .28 * i, 0, -.08)], .010, cr, JB)
    RP = K.tube("rop", [(0, 0, 0), (0, 0, 1)], .010, S0.INK(), None)
    SL = ring(TOM(), None, (0, 0, 0), .075, .012)
    LV = K.empty("lvl", (0, 0, 0))
    hb(TOM(), LV, (0, 0, 0), (.20, .020, .030), bevel=.006)
    ball(glow("e_bub", (.55, .80, .10), .7), LV, (0, -.020, .006), (.036, .008, .014))
    keylight(1.05, (0, 2.9, 1.0))
    DS = S0.dust(110)

    def anim(t, lt, u):
        DS(t)
        k = ease(seg(u, .08, .55))
        w0 = NS.E.location + Vector((base.x * 1.2, base.y * 1.2, base.z * 1.2))
        off = Vector((lerp(-.9, 0, k), lerp(1.2, 0, k), lerp(1.7, 0, k)))
        G.location = base + off / 1.2
        G.rotation_euler.z = .5 * math.sin(3 * t) * (1 - k)
        p = w0 + off
        up = ease(seg(u, .60, .75))
        top = Vector((p.x, max(p.y, 2.7), 3.4))
        e = p + Vector((0, 0, .10 + 1.6 * up))
        A.pts(RP, [tuple(e), tuple(top)])
        SL.location = e
        JB.rotation_euler = (0, 0, lerp(.42, .52, k))
        hd = math.sin(6 * t) * .10
        v.put(t, (.95, 3.35, 0), -.40, look=(-.6, lerp(.2, -.6, k)), wide=.35, blink=lt - .9, brow=-.5, wing=.55, wing2=.10, lift=.25 + hd, turn=.15, nod=.1)
        bu(T, t, lt, b, -1.18, 2.85, .45, z=0, look=(.5, -.5), wide=.8, brow=.5 + .6 * (u > .6), nod=.10 + .10 * math.sin(7 * t), tilt=.05, arms=(1.0, 1.35), blink=lt - 1.2)
        LV.location, LV.rotation_euler = (-.66, 2.45, .82), (0, .10 * math.sin(3 * t) * (1 - k), .2)
        dolly(u, (.55, -.75, 1.05), (-.20, -.65, 1.45), (.02, 3.0, 1.08), (.0, 3.0, .95), 23, (.05, -.04))
        return {}
    return anim


def _hippo(name="hip", s=1.):
    """A hippopotamus with tiny ears and a small hat. put(t, loc, yaw, sit, jaw, look)."""
    E = K.empty(name, (0, 0, 0))
    E.scale = (s,) * 3
    m = K.pbr("e_hip", (.30, .19, .115), .45, bump=.5, bscale=9, coat=.4, col2=(.42, .25, .14), cscale=2.)
    B_ = K.empty(name + "b", (0, 0, .62), E)
    ball(m, B_, (0, .15, 0), (.56, .74, .50))
    ball(m, B_, (0, -.12, -.06), (.50, .45, .46))
    LG = []
    for x in (-1, 1):
        for y in (-.32, .52):
            o = K.empty(name + "l", (x * .32, y, .38), E)
            cyl(m, o, (0, 0, -.17), .145, .40)
            for i in (-1, 0, 1):
                ball(S0.CREAM(), o, (.065 * i, -.13, -.345), (.032, .026, .030))
            LG.append(o)
    H_ = K.empty(name + "h", (0, -.62, .28), B_)
    ball(m, H_, (0, 0, .02), (.32, .32, .29))
    ball(m, H_, (0, -.34, -.06), (.34, .26, .20))
    J_ = K.empty(name + "j", (0, -.10, -.18), H_)
    ball(m, J_, (0, -.20, -.02), (.30, .28, .085))
    ball(K.pbr("e_hmo", (.36, .070, .030), .6), J_, (0, -.20, .050), (.25, .23, .03))
    for x in (-1, 1):
        ball(m, H_, (x * .14, -.46, .12), (.080, .070, .050))
        ball(S0.INK(), H_, (x * .14, -.515, .135), (.026, .014, .020))
        cyl(S0.CREAM(), J_, (x * .17, -.38, .075), .026, .09)
        ball(m, H_, (x * .22, .08, .28), (.055, .035, .075), (0, x * .4, 0))
    EY = []
    for x in (-1, 1):
        ball(m, H_, (x * .135, -.10, .235), .105)
        ball(S0.CREAM(), H_, (x * .135, -.145, .255), .080)
        EY.append((x, ball(S0.INK(), H_, (0, 0, 0), (.036, .016, .040))))
    HT = K.empty(name + "t", (.05, .02, .33), H_)
    cyl(U.SAFF(), HT, (0, 0, 0), .15, .018)
    cyl(U.SAFF(), HT, (0, 0, .07), .085, .13)
    cyl(TOM(), HT, (0, 0, .025), .088, .035)
    HT.rotation_euler = (0, .18, 0)

    def put(t, loc, yaw=0., sit=0., jaw=0., look=(0, 0), go=0.):
        E.location, E.rotation_euler = loc, (0, 0, yaw)
        B_.location.z = .62 - .20 * sit + .012 * math.sin(2 * t)
        B_.rotation_euler = (.35 * sit, 0, .03 * math.sin(4 * t) * go)
        for i, o in enumerate(LG):
            o.rotation_euler = (.45 * math.sin(6 * t + (0, PI, PI, 0)[i]) * go - .9 * sit * (i % 2), 0, 0)
        H_.rotation_euler = (-.30 * sit + .05 * math.sin(1.7 * t), .05 * math.sin(1.3 * t), 0)
        J_.rotation_euler.x = .75 * jaw
        for x, p in EY:
            p.location = (x * .135 + .034 * look[0], -.218, .258 + .030 * look[1])
    return put, E, H_


def s_balance(S, T):
    """A see-saw in the desert: on one end a hippo with a straw hat eats ring cakes, sure of itself; on the other end a claw as big as a tree root steps down: the hippo flies out of the picture upwards; crumbs rain; the hat follows."""
    S0.gobi(1.1, "dus42", flat=11)
    hp, hE, hH = _hippo(s=.95)
    BR = K.empty("brd", (0, 4.0, .50))
    hb(TOM(), BR, (0, 0, 0), (2.35, .32, .045), bevel=.02)
    V.lathe("piv", [(0, .50), (.10, .48), (.34, 0)], O.BRASS(), None, n=40, sy=1.).location = (0, 4.0, 0)
    LG = K.empty("leg", (1.72, 4.0, 0))
    m, f = S0.SKIN(), S0.BODY()
    K.tube("leg", [(.35, .5, 3.2), (.30, .45, 1.5), (0, .10, .75), (0, 0, .15)], .20, m, LG, [2.6, 1.8, 1., 1.])
    ball(f, LG, (.36, .5, 2.9), (.85, .8, 1.3))
    for a in (-.6, 0, .6):
        K.tube("leg", [(0, 0, .16), (.42 * math.sin(a), -.42 * math.cos(a), .10), (.62 * math.sin(a), -.62 * math.cos(a), .03)], .105, m, LG, [1.2, 1., .5])
        ball(S0.INK(), LG, (.68 * math.sin(a), -.68 * math.cos(a), .04), (.05, .09, .05), (0, 0, a))
    CR = S0.Splash(50, (.62, .32, .09), .15, 4, .022)
    z = S0.ziad()
    CK = _ringcake(None, (0, 0, 0), .13, .055, 2, seed=3)
    keylight(1.1, (0, 3.6, 1.2))
    DS = S0.dust(140)

    def anim(t, lt, u):
        DS(t)
        D = lt / max(u, 1e-6)
        c = .56
        dn = seg(u, c - .10, c)
        LG.location.z = lerp(3.8, .30, dn * dn) if u < c else .10
        an = lerp(-.21, .21, seg(u, c - .008, c + .012))
        BR.rotation_euler = (0, an, 0)
        fy = max(0, lt - c * D)
        top = .50 + 1.72 * math.sin(.21)
        zh = top - .02 + (5.5 * fy - 1.2 * fy * fy if fy > 0 else 0)
        hp(t, (-1.62 - .25 * fy, 3.95, zh if fy > 0 else .50 - 1.62 * math.sin(.21) + .08), .55, sit=.8, jaw=.5 * max(0, math.sin(9 * t)) if fy == 0 else 1., look=(.5, .1 if fy == 0 else -.8))
        hE.rotation_euler = (1.2 * fy, .8 * fy, .55 + .6 * fy)
        CK.location = (-1.05, 3.05, 1.08 + .02 * math.sin(9 * t)) if fy == 0 else (-1.05 + .3 * fy, 3.0, 1.1 + 3 * fy - 4 * fy * fy)
        CK.rotation_euler = (PI / 2, 5 * fy, 0)
        CR.set(lt, c * D, (-1.3, 3.6, 1.1), 1.3) if fy > 0 else CR.set(0, 1, (0, 0, -9), .1)
        z.location = (.38, 2.85, 0)
        zi(T, t, z, (.36, -.40, 1.12, .3, .4) if u < c else (.30, -.30, 1.5, .3, .9), (-.42, -.40, 1.18, -.4, .4) if u < c else (-.32, -.30, 1.5, -.3, .9), 1, yaw=-.20 if u < c else .25, brows=.5 + .6 * (u > c), blink=lt - .8)
        dolly(u, (-.35, -1.05, .85), (.25, -1.35, 1.25), (-.10, 3.8, 1.28), (.0, 3.8, 1.42), 22, (-.04, .05))
        return {}
    return anim


def s_hippo(S, T):
    """Burghi imagines it: a hippo in a feather boa sits down in a nest with great care, turns three times, tucks one egg under its chin, and falls asleep; the egg looks at us with two eyes and a small helmet."""
    P.air("grn42", 1.0)
    _pl()
    hp, hE, hH = _hippo(s=1.05)
    V.lathe("nst", [(0, .06), (.55, .06), (.75, .20), (.98, .30), (1.22, .16), (1.40, 0)], K.pbr("e_nsb", (.46, .27, .085), .95, bump=1.6, bscale=10), None, n=70).location = (.15, 3.35, 0)
    r = random.Random(3)
    st = [K.pbr("e_st%d" % i, c, .8) for i, c in enumerate(((.72, .47, .13), (.60, .36, .085), (.80, .56, .20)))]
    for i in range(230):
        a, q = r.uniform(0, 6.3), r.uniform(.70, 1.30)
        cyl(st[i % 3], None, (.15 + q * math.cos(a), 3.35 + q * math.sin(a), .30 - .20 * abs(q - .98) / .3 * .7 + .02), .009, r.uniform(.2, .42), (PI / 2 + r.uniform(-.3, .3), 0, a + r.uniform(-.5, .5)))
    for i in range(22):
        g = -2.6 + 5.2 * i / 21
        ball(S0.FEA(i), hH, (.40 * math.sin(g), .16 + .10 * math.cos(g), -.10 - .28 * math.cos(g)), (.11, .09, .10))
    EG = S0.egg(None, (0, 0, 0), 2.6, (0, 0, 0), 1)
    EE = []
    for x in (-1, 1):
        ball(S0.CREAM(), EG, (x * .016, -.036, .020), .015)
        EE.append((x, ball(S0.INK(), EG, (x * .017, -.050, .020), .0065)))
    a, c = np.meshgrid(np.linspace(0, 2 * PI, 40), np.linspace(0, PI / 2, 12))
    K.mesh("ehl", np.stack([.040 * np.sin(c) * np.cos(a), .040 * np.sin(c) * np.sin(a), .046 + .034 * np.cos(c)], -1).reshape(-1, 3), OK.grid(40, 12), TOM(), EG)
    b = S0.burghi()
    keylight(1.1, (0, 3, 1.1))
    ZZ = [S0.num("z", .22, None, (0, 0, -9), U.SAFF()) for _ in range(3)]

    def anim(t, lt, u):
        k = ease(seg(u, .0, .46))
        s = ease(seg(u, .46, .62))
        yaw = 2 * PI * 1.0 * (1 - k)
        hp(t, (.15, 3.45, .30 - .22 * s + .03 * abs(math.sin(7 * t)) * (k < 1)), yaw - .25 * s, sit=.0, jaw=0, look=(0, -.4), go=1. * (k < 1))
        hH.rotation_euler.x += .22 * s
        ec = Vector((-.28, 2.30, .40))
        EG.location = ec + Vector((0, 0, .02 * math.sin(3 * t)))
        EG.rotation_euler = (0, .08 * math.sin(4 * t), 0)
        for x, p in EE:
            p.location.x = x * .017 + .004 * math.sin(2.2 * t)
        for i, o in enumerate(ZZ):
            f = (lt * .5 + i / 3) % 1
            o.location = (.55 + .5 * f, 2.5, 1.15 + .9 * f) if u > .66 else (0, 0, -9)
            o.scale = (.4 + .9 * f,) * 3
        bu(T, t, lt, b, -1.52, 2.75, .45, z=0, look=(.6, .1), wide=1.2, brow=1.1, tilt=.06 * math.sin(3 * t), arms=(1.6, 1.3), blink=lt - 1.2)
        dolly(u, (.45, -.95, 1.35), (-.25, -.55, 1.15), (.0, 3.1, 1.02), (.0, 3.1, .92), 24, (.05, -.05))
        return {}
    return anim


def s_giant(S, T):
    """The great nest: a ring of eggs as long as a loaf and more, the ring wider than two cars; Ziad lies down in it head to foot, twice, to measure; over him stands on column legs the great cousin; its shadow passes over him like a cloud."""
    S0.gobi(1.05, flat=12)
    m = K.pbr("e_nsm", (.50, .21, .070), .95, bump=.7, bscale=9)
    V.lathe("gns", [(0, .03), (1.05, .04), (1.45, .18), (1.75, .20), (2.35, .0)], m, None, n=90).location = (.1, 4.2, 0)
    for i in range(24):
        a = 2 * PI * i / 24
        egg(None, (.1 + 1.42 * math.cos(a), 4.2 + 1.42 * math.sin(a), .24 + .02 * (i % 2)), 3.9, (0, PI / 2 - .15, a), i)
    G = Rishe(False, 3.3, "gnt")
    z = S0.ziad()
    for i in range(12):
        hb((S0.CREAM(), TOM())[i % 2], None, (.1 - 1.65 + .30 * i, 1.80, .05), (.148, .035, .035), bevel=.004)
    keylight(1.0, (0, 3.4, 1.0))
    DS = S0.dust(140)

    def anim(t, lt, u):
        DS(t)
        st = 5.0 * t
        G.put(t, (lerp(1.5, .9, u), 8.6, 0), -.12, step=st if u < .45 else 0, look=(-.4, -.9), wide=.6, blink=lt - .9, brow=.4, head=(-.1, -.10, -.05), nod=.35, tilt=.05 * math.sin(1.2 * t))
        z.location = (lerp(-1.75, 1.65, ease(seg(u, .06, .80))), 3.0, 0)
        zi(T, t, z, (.62, -.20, 1.36, .6, .3), (-.62, -.20, 1.36, -.6, .3), 1, yaw=.0, brows=.9, lean=.06 * math.sin(7 * t), tilt=.05 * math.sin(7 * t), blink=lt - .8)
        dolly(u, (.55, -1.75, 2.05), (-.35, -1.95, 1.70), (.0, 4.4, 1.48), (.0, 4.4, 1.55), 22, (.04, -.04))
        return {}
    return anim


def s_ground(S, T):
    """The nest is a stadium: Burghi in the middle with a whistle and a ball kicks off between the eggs; the eggs do a wave one after the other; Rishe keeps the goal; the camel in the stand holds a flag of feathers; the ball lands in her handbag."""
    S0.gobi(1.15, flat=11)
    gr = K.pbr("e_grs", (.075, .20, .045), .95, bump=1.2, bscale=26, col2=(.11, .27, .060), cscale=1.2)
    V.lathe("gns", [(0, .03), (1.75, .04)], gr, None, n=90).location = (0, 3.8, 0)
    V.lathe("gnt", [(1.75, .035), (1.95, .22), (2.25, .22), (2.8, .0)], K.pbr("e_nsm", (.50, .21, .070), .95, bump=.7, bscale=9), None, n=90).location = (0, 3.8, 0)
    ln = mat("e_lin", (.80, .70, .46), .9)
    ring(ln, None, (0, 3.8, .045), .42, .012)
    hb(ln, None, (0, 3.8, .043), (.012, 1.70, .004), bevel=0)
    EG = []
    for i in range(30):
        a = 2 * PI * i / 30
        if -2.2 < a - 2 * PI * (a > PI) < -.95:
            continue
        E = egg(None, (2.02 * math.cos(a), 3.8 + 2.02 * math.sin(a), .35), 3.4, (0, 0, 0), i)
        for x in (-1, 1):
            g = -PI / 2 + x * .42
            ball(S0.CREAM(), E, (.040 * math.cos(g), .040 * math.sin(g), .018), .014)
            ball(S0.INK(), E, (.052 * math.cos(g), .052 * math.sin(g), .018), .006)
        EG.append((a, E))
    for y in (3.25, 4.35):
        cyl(S0.CREAM(), None, (1.52, y, .50), .022, 1.0)
    cyl(S0.CREAM(), None, (1.52, 3.8, 1.0), .022, 1.1, (PI / 2, 0, 0))
    v, b = Rishe(True, .92), S0.burghi()
    c = S0.Camel(1.0, "cml", load=False)
    BL = ball(TOM(), None, (0, 0, 0), .10)
    for i in range(3):
        ring(S0.CREAM(), BL, (0, 0, 0), 1.0, .05, (PI * i / 3, PI / 2 * (i % 2), 0))
    keylight(1.1, (0, 3.6, 1.1))

    def anim(t, lt, u):
        for a, E in EG:
            w = max(0, math.sin(3.2 * t - 2 * a)) ** 4
            E.location.z = .35 + .26 * w
            E.scale = (3.4 * (1 - .06 * w), 3.4 * (1 - .06 * w), 3.4 * (1 + .10 * w))
        kk = seg(u, .28, .70)
        p = Vector((-.55, 3.35, .14)).lerp(Vector((1.05, 3.30, .42)), kk) + Vector((0, 0, 1.35 * math.sin(PI * kk)))
        BL.location = p if kk < 1 else (0, 0, -9)
        BL.rotation_euler = (9 * t, 5 * t, 0)
        j = ease(seg(u, .20, .28))
        ce = seg(u, .72, .80)
        bu(T, t, lt, b, -.95 + .16 * j, 3.35, .45 - .4 * ce, z=.10 * math.sin(PI * seg(u, .22, .34)) + .16 * abs(math.sin(9 * t)) * ce, look=(.7, .3 + .5 * math.sin(PI * kk)), wide=1.1, brow=.9, tilt=.10 * math.sin(4 * t), arms=(1.2 + .7 * ce, 1.4 + .5 * ce), blink=lt - 1.2)
        v.put(t, (1.32, 3.72, 0), -.95 + .7 * ce, look=(-.5, .4), wide=1. - .6 * ce, blink=lt - .9, brow=.6, wing=.75 * (1 - ce), wing2=.35, lift=.3 * (1 - ce), crouch=.2 * (1 - ce), tilt=.1 * math.sin(6 * t))
        c.put(t, (-.35, 7.4, .1), 0, 0, 0, look=(.3 * math.sin(3 * t), -.4), wide=.6, jaw=.8 * (math.sin(5 * t) > 0), nod=.10 * math.sin(6 * t))
        dolly(u, (-.75, -.95, 1.95), (.45, -.75, 1.65), (-.05, 3.8, .85), (.12, 3.8, .82), 23, (-.05, .06))
        return {}
    return anim
