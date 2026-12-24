"""FILM 40, scene 10: the whisper of an ant.

Lines: 0 B and with what voice does he speak to us from there? | 1 Z his voice is weak... like the lamp of a fridge! | 2 B a fridge lamp... from the end of the world?! | 3 Z and when it reaches us... it is an ant that whispers! | 4 B and how do we hear an ant?! | 5 Z with a big ear! a dish seventy metres wide! | 6 B seventy?! how much soup does it hold?! | 7 Z do not shout! they are listening! | 8 B I am very sorry... I will whisper like the ant!"""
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
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    import post as S0
    from post import TOM, Letters, Postman, hb, keylight
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Hackaday"), (5, 5, "NASA JPL")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_horn)), dict(t0=w(1) - .3, f=live(s_fridge)), dict(t0=w(2) - .3, f=live(s_far)), dict(t0=w(3) - .3, f=live(s_ant)),
            dict(t0=w(4) - .3, f=live(s_stetho)), dict(t0=w(5) - .3, f=live(s_dish)), dict(t0=w(6) - .3, f=live(s_soup)), dict(t0=w(7) - .3, f=live(s_hush)),
            dict(t0=w(8) - .3, f=live(s_tiny))]


def s_horn(S, T):
    """Burghi on a ladder above the pigeonholes, an ear trumpet longer than he stuck to his head, turns it over the whole sky; out of it falls a feather, a button, dust."""
    st, LS = S0.office(1.1, seed=111, window=(-2.6, 1.0))
    keylight(1.1, (0, 2.5, 1.7))
    LD = K.empty("ldr", (-.05, 2.75, 0))
    for s in (-1, 1):
        K.tube("ldr", [(s * .30, 0, 0), (s * .24, .10, 1.10)], .028, S0.WALN(2), LD)
    for i in range(5):
        cyl(S0.WALN(2), LD, (0, .02 * i, .16 + .20 * i), .017, .58 - .02 * i, (0, PI / 2, 0))
    hb(S0.WALN(1), LD, (0, .06, 1.12), (.32, .20, .022), bevel=.01)
    b = S0.burghi()
    HN = K.empty("htr", (0, 0, 0))
    V.lathe("htr", [(.018, 0), (.030, .02), (.038, .30), (.070, .62), (.16, .90), (.34, 1.12), (.36, 1.13), (.335, 1.11), (.15, .88), (.06, .60)], mat("s_hrn", (.72, .44, .10), .22, metal=.7, coat=.6), HN, n=90)
    TH = [ball(GOLD(), None, (0, 0, -9), (.030, .030, .010)), K.tube("fea", [(0, 0, 0), (.05, 0, .10), (.03, 0, .22)], .028, S0.CREAM(), None, [.3, 1.2, .2])]
    dr = W.Dots(120, (.60, .48, .28), .1, "s_dus")
    g = np.random.default_rng(3).random((120, 4))

    def anim(t, lt, u):
        st(t)
        a = .95 * math.sin(1.7 * t)
        bu(T, t, lt, b, 0, 2.72, .5 * math.sin(1.7 * t), z=1.12, look=(.8 * math.sin(1.7 * t), .5), wide=.7, brow=.7, tilt=.10 * math.sin(1.7 * t), arms=(2.3, 1.3), blink=lt - 1.1)
        HN.location, HN.rotation_euler = (-.20 + .05 * math.sin(1.7 * t), 2.60, 2.36), (.55, -1.0 + .45 * math.sin(1.7 * t), 0)
        m_ = HN.matrix_basis @ Vector((0, 0, 1.10))
        for i, o in enumerate(TH):
            f = seg(u, .45 + .16 * i, .85 + .15 * i)
            o.location = m_ + Vector((-.05 * i, 0, -2.4 * f * f)) if 0 < f < 1 else (0, 0, -9)
            o.rotation_euler = (5 * t, 3 * t, i)
        f = (g[:, 0] + .8 * t) % 1
        dr.set(np.array(m_) + np.stack([.25 * (g[:, 1] - .5), .25 * (g[:, 2] - .5), -1.4 * f * f], 1), .010 * g[:, 3] * (u > .4) * (1 - f))
        dolly(u, (.90, -.85, .95), (-.35, -1.15, 1.45), (-.15, 2.6, 1.75), (-.20, 2.6, 1.85), 22, (.08, -.06))
        return {}
    return anim


def s_fridge(S, T):
    """The postman opens a fridge that floats among the stars: only one small yellow lamp, a carrot and one egg; he holds the lamp out to us between two fingers: this is all he has to send with."""
    st = S0.night(1300, 112)
    S0.sunlight((-.6, .6, -.35), 1.6)
    keylight(.8, (0, 3.2, 1.0))
    E_, DR = S0.fridge40((.55, 3.35, .0), -.10, 1.25)
    ball(mat('s_egg', (.72, .50, .28), .6), E_, (-.12, -.05, .53), (.045, .045, .058))
    lm = ball(glow("s_flp", (1, .78, .36), 5.), None, (0, 0, 0), .032)
    lg = K.light("POINT", (0, 0, 0), 22, (1, .74, .36), .05)
    v = Postman(False, s=.92)
    gl = [ring(glow("s_wrr%d" % i, (1, .66, .24), .8), None, (0, 0, 0), 1, .010, (PI / 2, 0, 0)) for i in range(4)]

    def anim(t, lt, u):
        st(t)
        o = ease(seg(u, .04, .26))
        DR.rotation_euler.z = 1.95 * o
        tk = ease(seg(u, .34, .60))
        p = Vector((.42, 3.05, 1.55)).lerp(Vector((-.18, 2.45, 1.32)), tk)
        lm.location, lg.location = p, p + Vector((0, -.05, 0))
        lm.hide_render = o < .1
        lg.data.energy = 22 * o * (.85 + .15 * math.sin(23 * t) * (u > .7))
        v.E.location, v.E.rotation_euler = (-.62, 3.05, .02 + .03 * math.sin(2 * t)), (0, .04 * math.sin(2 * t), .35 - .30 * tk)
        q = v.E.matrix_basis.inverted() @ p
        v.pose(t, look=(.8 - .5 * tk, .1), wide=.5 + .4 * tk, brow=.6, blink=lt - 1.0, smile=1. - .8 * tk, hands=((-.46, -.10, .86), (min(.75, q.x - .02), max(-.6, q.y + .03), q.z - .05)))
        for i, w_ in enumerate(gl):
            f = (i / 4 + .5 * t) % 1
            w_.location, w_.scale = p, (.06 + .42 * f,) * 3
            w_.hide_render = tk < .95
            OK.ES(w_.data.materials[0], .8 * (1 - f) ** 1.5)
        dolly(u, (-1.1, -.95, 1.05), (.35, -.95, 1.42), (.05, 3.2, 1.05), (-.10, 3.0, 1.18), 24, (-.07, .05))
        return {}
    return anim


def s_far(S, T):
    """Burghi inside the fridge, shelves off, door ajar: he opens and shuts it to catch the lamp going out; frost on his cap, a carrot for a telescope."""
    S0.kitchen(1.0, y=3.6, seed=9)
    E_, DR = S0.fridge40((0, 2.75, 0), 0, 1.62, 1, False)
    b = S0.burghi()
    lm = ball(glow("s_flp", (1, .78, .36), 5.), None, (.36, 2.62, 2.05), .040)
    lg = K.light("POINT", (.1, 2.35, 2.05), 20, (1, .76, .38), .06)
    CR = K.empty("crt", (0, 0, 0))
    V.lathe("crt", [(0, 0), (.022, .05), (.050, .26), (.056, .32), (.03, .345), (0, .34)], U.SAFF() if False else mat("s_car", (.80, .28, .030), .6, bump=.3, bscale=18), CR, n=40)
    for i in range(5):
        K.tube("crl", [(0, 0, .33), (.03 * math.cos(1.3 * i), .03 * math.sin(1.3 * i), .42), (.07 * math.cos(1.3 * i), .07 * math.sin(1.3 * i), .50)], .008, mat("s_leaf", (.10, .30, .06), .7), CR)
    fz = W.Dots(60, (.86, .84, .72), .3, "s_fro")
    g = np.random.default_rng(8).random((60, 3))

    def anim(t, lt, u):
        q = .5 + .5 * math.cos(2 * PI * 1.05 * lt)
        q = ease(seg(q, .05, .75)) if u < .62 else 1
        DR.rotation_euler.z = lerp(.35, 2.0, q)
        lit = q > .30
        OK.ES(lm.data.materials[0], 5 * lit + .02)
        lg.data.energy = 20 * lit
        bu(T, t, lt, b, .0, 2.62, 0, z=.24, look=(.7 if u < .62 else 0, .8 if u < .62 else .1), wide=1.0, brow=.8, tilt=.06 * math.sin(30 * t) * .6, arms=(1.4, 1.2), blink=lt - 1.0)
        CR.location, CR.rotation_euler = (-.10, 2.20, .62), (1.2, .3 + .1 * math.sin(3 * t), .2)
        fz.set(np.stack([-.25 + .5 * g[:, 0], 2.50 + .2 * g[:, 1], 1.72 - .02 * g[:, 2] + .06 * np.sin(PI * g[:, 0])], 1), .010 * (.4 + g[:, 1]))
        dolly(u, (.95, -.65, 1.35), (-.25, -.55, 1.25), (.05, 2.6, 1.15), (.05, 2.6, 1.20), 23, (.06, -.05))
        return {}
    return anim


def s_ant(S, T):
    """A drop of light falls from space, becomes smaller and smaller, lands on a fern leaf and is an ant; it holds a megaphone of a flower and whispers with all its might; the leaf does not move."""
    P.air("ktc40", .8)
    K.light("AREA", (-1.4, .3, 3.2), 95, (1, .84, .52), 1.2, (0, 2.2, 1.0))
    K.light("AREA", (1.8, 1., 1.6), 50, (.62, 1, .66), 1., (0, 2.2, 1.0))
    g = np.random.default_rng(11)
    for i in range(46):                                            # a soft wood of leaves behind
        x, y, z = g.uniform(-4, 4), g.uniform(4.0, 7.5), g.uniform(-.6, 3.0)
        a = g.uniform(-1, 1)
        K.mesh("lfb", [(x + (.55 * c * math.cos(a) - s * .16 * math.sin(a) * math.sin(PI * (c * .5 + .5))), y, z + .55 * c * math.sin(a) + s * .16 * math.cos(a) * math.sin(PI * (c * .5 + .5))) for c in np.linspace(-1, 1, 14) for s in (-1, 1)], OK.grid(2, 14), mat("s_lb%d" % (i % 4), ((.050, .15, .045), (.08, .22, .06), (.13, .26, .05), (.22, .28, .045))[i % 4], .7), None)
    n, m = 60, 15
    LF = K.mesh("lef", [(0, 0, 0)] * (n * m), OK.grid(n, m), mat("s_lef", (.17, .40, .070), .42, bump=.3, bscale=9, coat=.5, sss=.1), None)
    MD = K.tube("lem", [(0, 0, 0)] * n, .014, mat("s_lem", (.40, .54, .14), .5), None, list(np.linspace(1.5, .3, n)))
    VN = [K.tube("lev", [(0, 0, 0)] * 8, .007, mat("s_lem", (.40, .54, .14), .5), None, list(np.linspace(1, .3, 8))) for _ in range(18)]
    AN, HD, ey = S0.ant(None, (0, 0, 0), .62)
    import sea5 as Z5
    FW = K.empty("flw", (.0, -.30, -.02), HD)
    FW.rotation_euler = (PI / 2 + .15, 0, 0)
    V.lathe("flw", [(.02, 0), (.045, .08), (.07, .20), (.15, .32), (.24, .37), (.145, .325), (.05, .2)], U.SAFF(), FW, n=70)
    dp = ball(glow("s_drp", (1, .74, .30), 4.), None, (0, 0, 0), .05)
    WV = [ring(glow("s_awv%d" % i, (1, .70, .26), .7), None, (0, 0, 0), 1, .006, (PI / 2 + .1, 0, 0)) for i in range(4)]

    def lf(p, q, t):
        x = -2.3 + 4.0 * p
        w_ = .62 * math.sin(PI * min(1, p * .98 + .02)) ** .75
        return Vector((x, 2.5 + w_ * q, .62 + .28 * math.sin(2.1 * p + .3) - .16 * q * q - .5 * max(0, p - .75) + .010 * math.sin(2 * t + 3 * p) + .05 * abs(q) ** .5 * w_))

    def anim(t, lt, u):
        A.put(LF, [tuple(lf(i / (n - 1), -1 + 2 * j / (m - 1), t)) for j in range(m) for i in range(n)])
        A.pts(MD, [tuple(lf(i / (n - 1), 0, t) + Vector((0, 0, .006))) for i in range(n)])
        for k, o in enumerate(VN):
            s = -1 if k % 2 else 1
            p0 = .08 + .095 * (k // 2)
            A.pts(o, [tuple(lf(min(1, p0 + .07 * i / 7), s * .92 * i / 7, t) + Vector((0, 0, .004))) for i in range(8)])
        f = seg(u, 0, .22)
        c = lf(.52, -.10, t)
        dp.location = Vector((1.8, 3.2, 3.0)).lerp(c + Vector((0, 0, .1)), f ** 1.4)
        dp.scale = (.05 * (1.6 - 1.2 * f),) * 3
        dp.hide_render = f >= 1
        gr = ease(seg(u, .20, .30))
        AN.scale = (.62 * max(.001, gr) * (1 + .12 * math.sin(PI * seg(u, .26, .34))),) * 3
        AN.location, AN.rotation_euler = c, (0, .03 * math.sin(3 * t), -.28)
        HD.rotation_euler = (.10 * math.sin(9 * t) * (u > .4) - .05, .05 * math.sin(4 * t), 0)
        Z5.look(ey, .1, .1, .075, lt - 1.8, .5 - .9 * (u > .4) * abs(math.sin(4.5 * t)) * .6)
        for i, o in enumerate(WV):
            h = (i / 4 + 1.1 * t) % 1
            o.location = AN.location + Vector((-.14 - .10 * h, -.52 - .45 * h, .24))
            o.scale = (.10 + .16 * h,) * 3
            o.hide_render = u < .42
            OK.ES(o.data.materials[0], .7 * (1 - h) ** 1.4)
        dolly(u, (.90, .10, 1.45), (-.60, .45, 1.10), (0, 2.5, .98), (-.02, 2.4, .96), 27, (.06, -.05))
        return {}
    return anim


def s_stetho(S, T):
    """Burghi lies... leans over the ant with a doctor's listening tube: the ant screams into the cup; he hears nothing, knocks on the cup; the ant falls over from the knock."""
    P.air("ktc40", .9)
    U.planks(-2, 6, 5., 1)
    S0.kitchen(.9, y=3.9, seed=12)
    keylight(.9, (0, 2.3, 1.1))
    hb(S0.WALN(1), None, (0, 1.95, .72), (1.2, .45, .03), bevel=.012)
    for s in (-1, 1):
        hb(S0.WALN(0), None, (s * 1.05, 1.95, .35), (.04, .36, .35), bevel=.006)
    b = S0.burghi()
    AN, HD, ey = S0.ant(None, (.52, 1.75, .75), .30)
    import sea5 as Z5
    TB = [K.tube("stt", [(0, 0, 0)] * 14, .012, S0.INK(), None) for _ in range(3)]
    CPP = K.empty("stc", (0, 0, 0))
    V.lathe("stc", [(0, 0), (.055, 0), (.060, .012), (.045, .030), (.02, .045), (0, .045)], O.BRASS(), CPP, n=50)

    def anim(t, lt, u):
        kn = [.52, .60, .68]
        kk = sum(math.sin(PI * seg(u, a, a + .06)) for a in kn)
        fa = ease(seg(u, .66, .74))
        bu(T, t, lt, b, -.42, 2.42, .25, z=.24, look=(.7, -.6), wide=.3 + .8 * (u > .74), brow=.4 + .5 * (u > .74), tilt=-.16 + .05 * math.sin(2 * t), nod=.12, arms=(1.4 + .8 * kk, 1.35), blink=lt - 1.2)
        cp = Vector((.18, 1.72, .98 - .02 * kk))
        CPP.location, CPP.rotation_euler = cp, (0, PI / 2 + .3, .2)
        hd = Vector((-.42, 2.32, 1.38))
        j = Vector((-.28, 2.0, 1.02))
        for i, s in enumerate((-1, 1)):
            A.pts(TB[i], [S0._bez(hd + Vector((s * .30, -.02, .05)), hd + Vector((s * .26, -.22, -.30)), j, k_ / 13) for k_ in range(14)])
        A.pts(TB[2], [S0._bez(j, Vector((-.10, 1.72, .72)), cp - Vector((.03, 0, 0)), k_ / 13) for k_ in range(14)])
        sc = (u < .5) * abs(math.sin(13 * t))
        AN.location = (.52 + .10 * fa, 1.75, .75 + .02 * sc)
        AN.rotation_euler = (0, 0 + 2.9 * fa, -.95)
        if fa > 0:
            AN.location.z = .75 + .17 * fa + .12 * math.sin(PI * fa)
        HD.scale = (1 + .10 * sc, 1 + .10 * sc, 1 + .16 * sc)
        Z5.look(ey, 0, 0, .075, 9, .3 + sc)
        dolly(u, (.80, -.15, 1.55), (-.10, .15, 1.15), (.05, 2.1, 1.05), (.10, 2.1, 1.05), 27, (.06, -.05))
        return {}
    return anim


def s_dish(S, T):
    """A desert at night: the white ear, as wide as a field, tips over slowly toward us with a hum; at its foot a van like a toy and Ziad like a match with a lamp; stars run over its rim."""
    st = S0.night(1500, 116, look="arc40", k=.55)
    K.terrain("dst", mat("s_dst", (.36, .23, .10), .95, bump=.6, bscale=5, col2=(.24, .14, .06), cscale=.8), (60, 40), 140, lambda x, y: .16 * math.sin(.5 * x + .3 * y) + .08 * math.sin(1.3 * x - .7 * y) + 3.5 * max(0, (math.hypot(x, y) - 17) / 14) ** 2 * (.6 + .4 * math.sin(.7 * x))).location = (0, 14, -.12)
    E_, H_ = S0.bigdish((.55, 11.5, -.15), 4.6)
    K.light("AREA", (-7, 1.5, 7), 1500, (1, .84, .58), 4., (.5, 11.5, 3.2)).visible_glossy = False
    K.light("AREA", (8, 5, 5), 700, (.62, 1, .72), 4., (.5, 11.5, 3.)).visible_glossy = False
    for x in (-1.3, 2.4):
        K.light("SPOT", (x, 8.2, .1), 320, (1, .72, .36), .1, (.55, 11.5, 3.6)).data.spot_size = .9
    z = S0.ziad((-.62, 4.9, -.10), .25)
    z.scale = tuple(.55 * c for c in z.scale)
    VN_ = K.empty("van", (2.6, 8.3, .02))
    VN_.rotation_euler.z = .5
    hb(S0.TOM(), VN_, (0, 0, .26), (.42, .17, .17), bevel=.05)
    hb(S0.CREAM(), VN_, (.04, 0, .43), (.34, .15, .07), bevel=.04)
    for x in (-.24, .24):
        for y in (-.17, .17):
            cyl(Q.RUBBER(), VN_, (x, y, .08), .085, .05, (PI / 2, 0, 0), 30)
    for s in (-1, 1):
        ball(glow("s_hdl", (1, .80, .44), 3.), VN_, (-.43, s * .10, .22), .028)
    rl = glow("s_rdl", (1, .24, .03), 3.)
    RL_ = [ball(rl, H_, (.72 * math.cos(a), .72 * math.sin(a), .33), .010) for a in np.linspace(0, 2 * PI, 9)[:-1]]
    BM = [ring(glow("s_dbm%d" % i, (1, .70, .28), .6), H_, (0, 0, 0), 1., .006) for i in range(5)]

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .02, .72))
        H_.rotation_euler = (lerp(.15, .98, k), 0, 0)
        E_.rotation_euler.z = lerp(-.55, -.10, k)
        for i, o in enumerate(BM):
            f = 1 - (i / 5 + .35 * t) % 1
            o.location.z = .53 + 1.1 * f
            o.scale = (.05 + .22 * f,) * 3
            o.hide_render = k < .95
            OK.ES(o.data.materials[0], .6 * (1 - f))
        zi(T, t, z, (.40, -.30, .98, .4, .5), (-.42, -.20, 1.55, .6, .6), ease(seg(lt, 0, .5)), yaw=.3, pitch=-.2, brows=.6, blink=lt - 1.6)
        dolly(u, (-1.7, .2, .55), (.65, -.4, .95), (.3, 11, 2.2), (.35, 11, 2.55), 20, (-.05, .04))
        return {}
    return anim


def s_soup(S, T):
    """The dish full of lentil soup, a lake with onion rings like islands; Burghi rows a bread loaf over it with a wooden spoon, tastes, wants salt; a crouton floats by with a flag... no: with a parsley tree."""
    P.air("daw40", .9)
    st = O.stars(400, 117, 70., .7)
    keylight(1.5, (0, 3.6, .9))
    S0.sunlight((-.45, .75, -.5), 2.2)
    cr, st_ = S0.CREAM(), mat("s_bst", (.50, .40, .24), .6, coat=.2)
    V.lathe("dsh", [(0, -2.2), (2.2, -1.9), (4.2, -.9), (5.3, .10), (5.5, .36), (5.62, .38), (5.45, .10), (4.4, -.95)], cr, None, n=180).location = (0, 6.0, 0)
    n, m = 110, 90
    SP = K.mesh("sup", [(0, 0, 0)] * (n * m), OK.grid(n, m), mat("s_sup", (.74, .36, .050), .16, coat=1., bump=.15, bscale=6), None)
    ON = []
    g = np.random.default_rng(15)
    for i in range(16):
        a, r_ = g.uniform(0, 6.28), 1.4 + 3.5 * g.random() ** .6
        o = ring((S0.CREAM(), mat("s_car", (.80, .28, .030), .6), mat("s_prs", (.10, .30, .06), .7))[i % 3], None, (0, 0, 0), (.24, .13, .09)[i % 3], (.035, .11, .035)[i % 3])
        ON.append((o, r_ * math.cos(a), 6.0 + .95 * r_ * math.sin(a), g.uniform(0, 6)))
    LFB = K.empty("lof", (0, 0, 0))
    bk = mat("s_brd", (.56, .29, .080), .75, bump=.6, bscale=7, col2=(.72, .45, .16), cscale=2)
    V.lathe("lof", [(0, -.16), (.42, -.13), (.66, .05), (.68, .20), (.60, .22), (.50, .12), (0, .06)], bk, LFB, n=90, sy=.60)
    for i in range(4):
        K.tube("lfs", [(-.45 + .30 * i, -.36, .16), (-.38 + .30 * i, -.42, .05)], .02, S0.CREAM(), LFB)
    b = S0.burghi()
    PD = K.empty("pdl", (0, 0, 0))
    cyl(S0.WALN(2), PD, (0, 0, .1), .022, 1.35)
    ball(S0.WALN(2), PD, (0, 0, -.68), (.13, .035, .19))
    ST_ = S0.Smoke(14, (.86, .66, .38), 4, "s_stm")

    def wv(x, y, t, bx):
        d = math.hypot(x - bx, y - 3.5)
        return -.10 + .025 * math.sin(2.1 * x + 1.7 * t) + .02 * math.sin(2.7 * y - 2 * t) + .035 * math.exp(-.8 * d) * math.sin(9 * d - 7 * t)

    def anim(t, lt, u):
        st(t)
        bx = lerp(-.75, .35, u)
        V_ = []
        for j in range(m):
            for i in range(n):
                p, q = -1 + 2 * i / (n - 1), -1 + 2 * j / (m - 1)
                x, y = p * math.sqrt(1 - q * q / 2) * 5.25, 6.0 + q * math.sqrt(1 - p * p / 2) * 5.25
                V_.append((x, y, wv(x, y, t, bx)))
        A.put(SP, V_)
        for o, x, y, a in ON:
            o.location = (x, y, wv(x, y, t, bx) + .01)
            o.rotation_euler = (.10 * math.sin(2 * t + a), .10 * math.cos(1.7 * t + a), a + .2 * t)
        rk = .07 * math.sin(3.2 * t)
        LFB.location, LFB.rotation_euler = (bx, 3.5, .06 + .03 * math.sin(2.4 * t)), (0, rk, .15)
        rw = math.sin(3.2 * t)
        bu(T, t, lt, b, bx - .05, 3.5, .20 + .15 * rw, z=.20 + .03 * math.sin(2.4 * t), look=(.5, -.2), wide=.9, brow=.8, tilt=-rk, arms=(1.5 + .35 * rw, 1.7 + .35 * rw), blink=lt - 1.1)
        PD.location, PD.rotation_euler = (bx + .52 + .05 * rw, 3.12, .55 + .06 * rw), (.25 - .3 * rw, -.35 + .25 * rw, 0)
        P_, R_ = [], []
        for i in range(14):
            f = (i / 14 + .25 * t) % 1
            P_.append((-2.6 + 5.2 * ((i * .618) % 1) + .2 * math.sin(2 * t + i), 6.2 + 2.5 * ((i * .37) % 1), .1 + 1.5 * f))
            R_.append(.22 * math.sin(PI * f) * (1 - .4 * f))
        ST_.set(np.array(P_), np.array(R_))
        dolly(u, (-1.0, -1.05, 1.85), (.60, -1.25, 1.35), (-.1, 4.0, .60), (.1, 4.0, .78), 21, (-.08, .06))
        return {}
    return anim


def s_hush(S, T):
    """A row of listeners with headphones like bowls, all bent back by Burghi's shout, hair on end, needles against the stop; Ziad jumps in between with both hands: quiet!"""
    M.people()
    P.air("arc40", .9)
    U.planks(-3, 7, 6., 0)
    hb(mat("s_hwl", (.11, .17, .10), .8), None, (0, 5.0, 1.7), (5, .05, 1.8), bevel=0)
    keylight(1.2, (0, 3.0, 1.3))
    for x in (-1.6, 0, 1.6):
        S0.lamp((x, 3.6, 2.9), 60, 1.2)
    hb(S0.WALN(1), None, (0, 3.75, .82), (2.4, .34, .03), bevel=.012)
    hb(mat("s_dsg", (.050, .16, .085), .5, coat=.4), None, (0, 3.75, .41), (2.35, .28, .40), bevel=.01)
    DI = []
    for i in range(6):
        x = -2.0 + .8 * i
        cyl(S0.CREAM(), None, (x, 3.45, .50), .17, .02, (PI / 2, 0, 0), 60, .004)
        ring(O.BRASS(), None, (x, 3.44, .50), .175, .014, (PI / 2, 0, 0))
        e = K.empty("ndl", (x, 3.42, .42))
        cyl(S0.TOM(), e, (0, 0, .09), .007, .19)
        DI.append(e)
    KD = ("expert1", "clerk2", "clerk1", "mason")
    FK = []
    for i, k in enumerate(KD):
        f = folk(k, (-1.75 + 1.15 * i + (.15 if i > 1 else -.15), 4.35, .12), 0)
        hp = K.empty("hph", (0, 0, 0), f.H)
        K.tube("hph", [(-.27, .02, .15), (-.22, .02, .40), (0, .02, .50), (.22, .02, .40), (.27, .02, .15)], .022, S0.INK(), hp)
        for s in (-1, 1):
            cyl((S0.TOM(), U.SAFF(), S0.CREAM(), mat("s_c1", (.090, .24, .11), .6))[i], hp, (s * .275, .02, .12), .11, .07, (0, PI / 2, 0), 40, .015)
        FK.append(f)
    z = S0.ziad((.0, 2.65, 0), 0)

    def anim(t, lt, u):
        bk = (1 - ease(seg(u, .35, .60)))
        for i, f in enumerate(FK):
            f.R.rotation_euler = (-.24 * bk + .02 * math.sin(41 * t + i) * bk, .10 * bk * math.sin(i * 2.), 0)
            f.pose(t, look=(.6 * math.sin(1.3 * t + i) * (1 - bk), -.1), wide=.3 + 1.2 * bk, brow=.9 * bk, blink=lt - 1.5 - .3 * i, talk=.8 * bk)
        for i, e in enumerate(DI):
            e.rotation_euler.y = lerp(-.9 + .15 * math.sin(3 * t + i), 1.05 + .06 * math.sin(43 * t + i), bk)
        k = ease(seg(u, 0, .16))
        z.location = (0, lerp(2.95, 2.55, k), .10 * math.sin(PI * seg(u, 0, .16)))
        q = .04 * math.sin(9 * t)
        zi(T, t, z, (.44, -.34, 1.18 + q, 1.2, .9), (-.44, -.34, 1.18 + q, 1.2, .9), ease(seg(lt, 0, .3)), pitch=.05, lean=.06, brows=.9, blink=lt - 1.3)
        dolly(u, (.80, -.95, 1.15), (-.45, -.75, 1.45), (0, 3.3, 1.10), (0, 3.2, 1.22), 23, (.07, -.05))
        return {}
    return anim


def s_tiny(S, T):
    """Burghi as small as the ant on the edge of the counter: hat over his mouth, both whisper to each other behind a letter; the ant holds a finger... a feeler to its lips; the brass bell behind them is a dome."""
    st, LS = S0.office(1.0, seed=119)
    keylight(1.1, (0, 1.9, 1.1))
    hb(S0.WALN(1), None, (0, 2.6, .80), (3., .95, .06), bevel=.02)
    BLL = K.empty("bll", (1.10, 2.75, .86))
    V.lathe("bll", [(0, 0), (.78, 0), (.80, .05), (.74, .08)], S0.WALN(0), BLL, n=80)
    V.lathe("bll", [(.70, .08), (.68, .28), (.52, .52), (.25, .66), (0, .70)], GOLD(), BLL, n=100)
    ball(O.BRASS(), BLL, (0, 0, .76), .07)
    PN = cyl(S0.TOM(), None, (-1.30, 3.0, .96), .09, 2.6, (0, PI / 2, .5), 6, .01)
    LT = S0.letter(None, (-1.0, 3.15, 1.42), 4.6, 1, (-.16, 0, .22))
    b = S0.burghi()
    AN, HD, ey = S0.ant(None, (.42, 2.0, .86), .80)
    import sea5 as Z5
    SLP = K.mesh("slp", [(0, 0, 0)] * 12, OK.grid(4, 3), S0.PAPER(0), None)

    def anim(t, lt, u):
        st(t)
        a = .5 + .5 * math.sin(3.4 * t)
        bu(T, t, lt, b, -.44, 2.1, .45, z=.86 + .02 * math.sin(7 * t), look=(.8, -.1), wide=.25, brow=.5, tilt=-.14, nod=.08, arms=(1.1, 2.25), blink=lt - 1.0)
        AN.location, AN.rotation_euler = (.50, 2.0, .86), (0, .03 * math.sin(4 * t), -.95)
        HD.rotation_euler = (-.12 + .06 * math.sin(5 * t), .10 * math.sin(2 * t), 0)
        Z5.look(ey, -.4, .5, .075, lt - 1.7, .4)
        c = Vector((.0, 1.78, 1.92))
        A.put(SLP, [tuple(c + Vector(((i - 1.5) * .10, .02 * math.sin(i), (j - 1) * .10 + .01 * math.sin(3 * t + i)))) for j in range(3) for i in range(4)])
        SLP.hide_render = True
        dolly(u, (-.75, -.75, 1.45), (.30, -.50, 1.62), (.02, 2.2, 1.45), (.02, 2.1, 1.52), 26, (-.05, .05))
        return {}
    return anim
