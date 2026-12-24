"""FILM 40, scene 12: the sleeping engines.

Lines: 0 Z and he grows weaker every year... so they switch off his machines one by one. | 1 B he will freeze! who gives him a blanket?! | 2 Z and his small engines began to clog! | 3 B like my nose in winter! | 4 Z and he has older engines... dead for twenty years! | 5 B dead? then they will not help him! | 6 Z an engineer said: perhaps they are asleep! so they woke them... and they worked! | 7 B and if he had been wrong?! | 8 Z perhaps there would have been an explosion... a small explosion!"""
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
SOURCES = [(0, 0, "NASA"), (2, 2, "NASA JPL"), (4, 4, "NASA JPL"), (6, 6, "NASA JPL"), (8, 8, "NASA JPL")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_lamps)), dict(t0=w(1) - .3, f=live(s_blanket)), dict(t0=w(2) - .3, f=live(s_clog)), dict(t0=w(3) - .3, f=live(s_nose)),
            dict(t0=w(4) - .3, f=live(s_cellar)), dict(t0=w(5) - .3, f=live(s_mourn)), dict(t0=w(6) - .3, f=live(s_wake)), dict(t0=w(7) - .3, f=live(s_helmet)),
            dict(t0=w(8) - .3, f=live(s_poof))]


def engine(par=None, loc=(0, 0, 0), s=1., cap=True, c=0):
    """A small rocket engine as a sleeper: bell below, round head with eyes and a night cap. Returns (E, eyes, lids, flame, cap)."""
    import sea5 as Z5
    E = K.empty("eng", loc, par)
    E.scale = (s,) * 3
    m = mat("s_eng", (.60, .36, .12), .35, metal=.4, coat=.5, bump=.2, bscale=10)
    V.lathe("eng", [(.055, .20), (.075, .14), (.13, .04), (.17, .0), (.158, 0), (.12, .045), (.05, .15)], m, E, n=70)
    ball(m, E, (0, 0, .33), (.145, .135, .15))
    ring(GOLD(), E, (0, 0, .20), .07, .016)
    ey = Z5.eyes(E, .045, .058, -.115, .36)
    LDS = [ball(mat("s_enl", (.46, .26, .08), .4, coat=.4), E, (q * .058, -.118, .365), (.050, .046, .050)) for q in (-1, 1)]
    CP = K.empty("ncp", (0, 0, .43), E)
    if cap:
        K.tube("ncp", [(0, .01, -.01), (.01, .01, .10), (.09, .0, .17), (.19, -.02, .10)], .115, (U.SAFF(), mat("s_ncg", (.10, .30, .12), .85), mat("s_ncb", (.36, .20, .07), .85), mat("s_nct", (.05, .27, .24), .85))[c % 4], CP, [1.05, .75, .40, .12])
        ball(GOLD(), CP, (.20, -.02, .08), .026)
        ring(S0.LEATHER(), CP, (0, .01, -.01), .118, .020)
    FL_ = K.tube("enf", [(0, 0, -.02 - .10 * i) for i in range(6)], .10, glow("s_enf", (1, .50, .08), 1.6), E, [.9, 1.1, .9, .6, .3, .05])
    return E, ey, LDS, FL_, CP


def s_lamps(S, T):
    """The postman hung with twelve small lamps like a winter tree... like a merry-go-round; Ziad at a board of switches turns one after the other: click, a lamp dies; the last three stay."""
    st = S0.night(1400, 131, look="drk40")
    keylight(.65, (0, 3.2, 1.2))
    keylight(.9, (-1.2, 2.7, 1.4))
    v = Postman(True)
    LM = []
    for i in range(12):
        a = 2 * PI * i / 12
        p = (.60 * math.cos(a), .60 * math.sin(a) - .02, 1.60)
        K.tube("lms", [(p[0] * .85, p[1] * .85, 1.63), (p[0], p[1], 1.58), (p[0], p[1], 1.50)], .006, O.BRASS(), v.E)
        g_ = glow("s_lm%d" % i, (1, .66, .24), 3.)
        o = ball(g_, v.E, (p[0], p[1], 1.46), (.036, .036, .046))
        LM.append(o)
    lg = K.light("POINT", (.4, 2.7, 1.5), 40, (1, .74, .36), .4)
    z = S0.ziad((-1.25, 2.75, 0), .55)
    BD = K.empty("brd", (-.80, 2.30, 0))
    BD.rotation_euler.z = .30
    hb(S0.WALN(1), BD, (0, 0, .48), (.22, .10, .48), bevel=.02)
    e = K.empty("bdt", (0, -.03, 1.0), BD)
    e.rotation_euler.x = .45
    hb(mat("s_dsg", (.050, .16, .085), .5, coat=.4), e, (0, 0, 0), (.27, .16, .02), bevel=.01)
    SW = []
    for i in range(12):
        q = K.empty("swt", (-.20 + .08 * (i % 6), .06 - .12 * (i // 6), .025), e)
        cyl(O.BRASS(), q, (0, 0, .025), .008, .055, n=16)
        ball(S0.TOM(), q, (0, 0, .055), .014)
        SW.append(q)
    U.planks(1.9, 3.3, 1.9, 0)

    def anim(t, lt, u):
        st(t)
        on = 0
        for i in range(12):
            q = (i * 5) % 12
            a = seg(u, .18 + .07 * i, .20 + .07 * i) if i < 9 else 0
            OK.ES(LM[q].data.materials[0], 3. * (1 - a) * (1 + 1.4 * math.sin(PI * a)))
            SW[i].rotation_euler.x = lerp(-.5, .5, a)
            on += 1 - a
        lg.data.energy = 4 * on
        dm = 1 - on / 12
        v.E.location, v.E.rotation_euler = (.55, 3.2, .06 + .03 * math.sin(1.6 * t) - .05 * dm), (0, .03 * math.sin(1.6 * t), .10)
        v.pose(t, go=2.5 * t - 1.2 * u * u, look=(-.6, .5 - .7 * dm), wide=.6 - .4 * dm, lids=.35 * dm, brow=.7, blink=lt - 2.0, smile=.7 - 1.2 * dm, dish=(-.10 * dm, 0))
        k = .04 * math.sin(2 * PI * seg(u, .18, .81) * 9)
        zi(T, t, z, (.47, -.42, 1.07 + k, .8, .6), (-.34, -.20, .95, .3, .3), 1, yaw=-.12, pitch=.16, brows=.2, blink=lt - 1.4)
        dolly(u, (-1.0, -1.35, 1.25), (.35, -1.45, 1.55), (-.10, 3, 1.18), (-.02, 3, 1.22), 23, (-.06, .05))
        return {}
    return anim


def s_blanket(S, T):
    """Burghi drags a patchwork blanket as large as a tent through space, trips over its corner, is under it: only the cap and two eyes look out; it hops on."""
    st = S0.night(1100, 132)
    S0.sunlight((-.5, .66, -.45), 2.2)
    keylight(1.3, (0, 2.8, 1.0))
    U.planks(1.4, 4.4, 5., 0)
    b = S0.burghi()
    n = 44
    PC = [mat("s_pw%d" % i, c, .95, bump=.7, bscale=30) for i, c in enumerate(((.62, .16, .040), (.74, .46, .08), (.10, .28, .11), (.70, .58, .34), (.055, .25, .22), (.40, .22, .08)))]
    BK = K.mesh("blk", [(0, 0, 0)] * (n * n), OK.grid(n, n), PC[0], None)
    for m in PC[1:]:
        BK.data.materials.append(m)
    for i, p in enumerate(BK.data.polygons):
        a, c = (i % (n - 1)) * 7 // (n - 1), (i // (n - 1)) * 7 // (n - 1)
        p.material_index = (a * 2 + c * 3) % 6

    def anim(t, lt, u):
        st(t)
        x = lerp(-.9, .10, ease(seg(u, 0, .46)))
        k = ease(seg(u, .46, .62))
        hp = .16 * abs(math.sin(7 * t)) * (u > .70)
        x += .30 * seg(u, .70, 1)
        P_ = []
        for j in range(n):
            for i in range(n):
                p, q = i / (n - 1), j / (n - 1)
                # dragged: from his claws back and down over the floor
                A0 = Vector((x + .30 - 2.6 * p, 2.0 + 1.5 * q, max(.02, 1.02 - 2.4 * p) + .05 * (1 + math.sin(9 * p + 5 * q - 6 * t)) * (p > .2)))
                # thrown over him: a tent with folds
                X, Y = (p - .5) * 2.5, (q - .5) * 2.5
                r_ = math.hypot(X, Y)
                a = math.atan2(Y, X)
                R1 = .30 * min(1, r_ / .30) if r_ < .34 else .30 + .30 * (r_ - .34) + .05 * math.sin(7 * a) * min(1, r_ - .34)
                Z1 = 1.66 + .02 * math.cos(5 * r_) - 0 if r_ < .34 else max(.02, 1.66 - 1.55 * (r_ - .34) * 1.05)
                B0 = Vector((x + R1 * math.cos(a), 2.5 + R1 * math.sin(a), Z1 * (1 if Z1 > .1 else 1) + hp))
                M0 = A0.lerp(B0, k)
                M0.z += .9 * math.sin(PI * k) * (1 - .3 * p)
                P_.append(tuple(M0))
        A.put(BK, P_)
        bu(T, t, lt, b, x, 2.5, .4 * (1 - k), z=.10 + hp + .05 * abs(math.sin(9 * t)) * (1 - k), look=(.6, 0), wide=.9, brow=.9, tilt=-.10 * (1 - k), arms=(1.3, 1.3), blink=lt - 1.0)
        dolly(u, (.95, -1.15, 1.35), (-.35, -1.35, 1.10), (-.25, 2.7, .82), (.05, 2.6, .85), 22, (.08, -.06))
        return {}
    return anim


def s_clog(S, T):
    """Very near: four little bells under his body; one puffs, puffs, coughs; brown crumbs fall out; it swells, turns, gives only a hiccup; he bends down and looks, upside down."""
    st = S0.night(1000, 133)
    S0.sunlight((-.6, .60, -.35), 2.6)
    keylight(1.1, (0, 2.6, 1.0))
    K.light("AREA", (.8, .6, .3), 26, (1, .84, .56), .8, (0, 2.6, .9))
    v = Postman(False, bag=False)
    BL = []
    for i in range(4):
        e = K.empty("noz", (-.36 + .24 * i, -.10, .80), v.E)
        V.lathe("noz", [(.020, .10), (.030, .04), (.062, -.05), (.072, -.08), (.062, -.08), (.028, .03)], O.BRASS(), e, n=50)
        cyl(IRON(), e, (0, 0, .13), .034, .07)
        BL.append(e)
    CR = W.Dots(90, (.24, .13, .045), .05, "s_crb")
    g = np.random.default_rng(4).random((90, 5))
    SM_ = S0.Smoke(18, (.74, .58, .34), 4, "s_ncl")

    def anim(t, lt, u):
        st(t)
        v.E.location, v.E.rotation_euler = (0, 2.7, .30 + .02 * math.sin(2 * t)), (0, .02 * math.sin(9 * t), 0)
        cf = max(0, math.sin(5.5 * t)) ** 4
        bd = ease(seg(u, .30, .55))
        v.pose(t, look=(.1, -1.), wide=.8 + .4 * cf, brow=.8, blink=lt - .8, smile=-.7, feet=((-.42, .10, .30), (.42, .10, .30)), hands=((-.55, -.15, 1.25), (.55, -.15, 1.25)))
        for i, e in enumerate(BL):
            s = 1 + (.30 * cf if i == 1 else .05 * max(0, math.sin(5.5 * t + i)))
            e.scale = (s, s, 1 + .15 * cf * (i == 1))
            e.rotation_euler = (0, .10 * math.sin(17 * t) * (i == 1), 0)
        P_, R_ = [], []
        for i in range(18):
            k_ = i % 3
            c = (-.36 + .24 * (0, 2, 3)[k_], 2.6, .30 + .72)
            f = (i / 18 + 1.0 * t) % 1
            P_.append((c[0] + .05 * math.sin(7 * f + i), c[1], c[2] - .75 * f))
            R_.append((.018 + .085 * f) * (1 - f) ** .5)
        SM_.set(np.array(P_), np.array(R_))
        f = (g[:, 0] + 1.1 * t) % 1
        CR.set(np.stack([-.12 + .20 * (g[:, 1] - .5) * (1 + 2 * f), 2.58 + .2 * (g[:, 2] - .5), 1.0 - .15 * f - 1.1 * f * f], 1), .013 * (.4 + g[:, 3]))
        dolly(u, (.45, .55, .55), (-.30, .35, .85), (0, 2.6, .98), (0, 2.6, 1.05), 30, (.06, -.05))
        return {}
    return anim


def s_nose(S, T):
    """Burghi on a snowed-in deck, scarf up to the eyes, a red... a carrot drop at his nose place; draws breath, more, more... sneeze: he rolls back the whole deck, snow falls from the lamp on him."""
    st = S0.night(900, 134, look="ktc40", k=.4)
    keylight(1.3, (0, 2.6, 1.2))
    K.light("AREA", (0, 5.0, 4.), 70, (.70, 1, .80), 2., (0, 3, 1))
    g = np.random.default_rng(17)
    K.terrain("snw", mat("s_snw", (.70, .72, .62), .8, bump=.3, bscale=12, sss=.2), (9, 8), 100, lambda x, y: .06 * math.sin(1.7 * x) * math.cos(1.4 * y) + .30 * math.exp(-((y - 1.9) / .8) ** 2) * (1 + .3 * math.sin(2 * x))).location = (0, 3.6, -.06)
    for i in range(12):                                            # firs with snow
        x, y, s = (-1) ** i * g.uniform(1.1, 3.6), g.uniform(4.0, 6.8), g.uniform(.8, 1.5)
        for j in range(3):
            V.lathe("fir", [(0, .75), (.12, .50), (.42 - .09 * j, 0), (.36 - .09 * j, .02), (0, .05)], mat("s_fir", (.48, .30, .045), .9), None, n=12).location = (x, y, s * (.25 + .38 * j))
            bpy.context.view_layer.objects.active = None
        cyl(S0.WALN(0), None, (x, y, .15), .06, .4)
    b = S0.burghi()
    SC = [ring(mat("s_scf", (.70, .30, .040), .95, bump=1., bscale=30, col2=(.80, .52, .10), cscale=9), None, (0, 0, 0), .15 + .03 * (i % 2), .065) for i in range(3)]
    TL_ = K.tube("sct", [(0, 0, 0)] * 6, .06, mat("s_scf", (.70, .30, .040), .95), None)
    SN_ = W.Dots(900, (.86, .88, .76), .25, "s_snf")
    q = g.random((900, 4))
    BU = W.Dots(260, (.86, .88, .76), .35, "s_snb")
    w_ = g.random((260, 4))
    LP = K.empty("hlp", (.0, 2.35, 2.35))

    def anim(t, lt, u):
        st(t)
        f = (q[:, 0] + .10 * t) % 1
        SN_.set(np.stack([-4 + 8 * q[:, 1] + .15 * np.sin(2 * t + 9 * q[:, 2]), 1.2 + 5 * q[:, 2], 3.6 - 3.7 * f], 1), .008 + .012 * q[:, 3])
        br = ease(seg(u, .05, .48)) * (u < .52) * (1 + .15 * math.sin(14 * t))
        sn = u >= .52
        k = ease(seg(u, .52, .72))
        y, z_ = lerp(2.4, 3.5, k), .12 + .10 * math.sin(PI * seg(u, .52, .72))
        hd = -.35 * br + (.45 * math.exp(-9 * (u - .52)) if sn else 0)
        bu(T, t, lt, b, 0, y, .05 * math.sin(20 * t) * br, z=z_, look=(0, .7 * br), wide=.7 - 1.0 * br + (.9 if u > .62 else 0), brow=.9, tilt=0, nod=hd * .5, arms=(1.2 + .6 * br, 1.2 + .6 * br), blink=9 if u < .5 else lt - 99)
        for i, o in enumerate(SC):
            o.location, o.rotation_euler = (0, y - .01, z_ + .90 + .055 * i), (.12 * math.sin(i), .10 * math.cos(2 * i), 0)
        fl = .5 * k * (1 - k) * 4
        A.pts(TL_, [(.14 + .03 * i, y - .15 - .10 * i * fl, z_ + .92 - .085 * i * (1 - fl)) for i in range(6)])
        f = np.clip((seg(u, .52, .80) * 1.25 - .25 * w_[:, 0]), 0, 1)
        BU.set(np.stack([.9 * (w_[:, 1] - .5) * (1 + 2 * f), 2.15 - 1.8 * f * (.4 + w_[:, 2]), z_ + 1.12 + .9 * (w_[:, 3] - .5) * f - .9 * f * f], 1), .022 * (f > 0) * (f < 1) * (.4 + w_[:, 2]))
        dolly(u, (-.70, -.65, 1.15), (.35, -.85, 1.40), (0, 2.6, 1.05), (0, 2.9, 1.10), 24, (-.06, .05))
        return {}
    return anim


def s_cellar(S, T):
    """A cellar in his belly: cobwebs, a candle; in four small beds four old engines, night caps down to the lids, blankets to the chin; dust; a calendar with many many torn sheets."""
    P.air("arc40", .30)
    U.planks(-2, 6, 5., 0)
    r = random.Random(3)
    st_ = [mat("s_stn%d" % i, c, .95, bump=.7, bscale=8) for i, c in enumerate(((.20, .16, .10), (.15, .125, .08), (.25, .19, .11)))]
    for j in range(8):
        for i in range(-7, 8):
            hb(r.choice(st_), None, (.52 * i + (.26 if j % 2 else 0), 4.6, .16 + .34 * j), (.25, .06, .16), bevel=.03)
    EN = []
    PC = ((.10, .27, .11), (.58, .16, .04), (.70, .43, .08), (.05, .24, .21))
    for i in range(4):
        x, y = -1.35 + .90 * i, 3.4 + .15 * (i % 2)
        hb(S0.WALN(1), None, (x, y + .62, .42), (.33, .03, .42), bevel=.04)
        hb(S0.WALN(1), None, (x, y - .62, .26), (.33, .03, .26), bevel=.03)
        hb(S0.WALN(0), None, (x, y, .20), (.31, .60, .05), bevel=.01)
        ball(S0.CREAM(), None, (x, y + .38, .32), (.24, .17, .09))
        ball(mat("s_bl4%d" % i, PC[i], .95, bump=.8, bscale=22), None, (x, y - .16, .28), (.31, .46, .17))
        e = engine(None, (x + .001, y + .26, .30), .95, c=i)
        e[0].rotation_euler.x = -.85
        e[3].hide_render = True
        EN.append((e, x, y))
    cd = K.empty("cdl", (.0, 2.55, .0))
    V.lathe("cdl", [(0, 0), (.13, 0), (.14, .03), (.03, .05), (.03, .40), (.08, .42), (.08, .45), (0, .45)], O.BRASS(), cd, n=50)
    cyl(S0.CREAM(), cd, (0, 0, .56), .034, .24)
    fl = K.tube("cfl", [(0, 0, .69 + .03 * i) for i in range(5)], .026, glow("s_cfl", (1, .66, .22), 4.), cd, [.6, 1.2, 1., .5, .05])
    lg = K.light("POINT", (0, 2.45, .95), 60, (1, .68, .30), .06)
    K.light("AREA", (-2.4, .2, 3.), 46, (.62, 1, .72), 1.6, (0, 3.4, .4))
    WBS = mat("s_web", (.55, .52, .42), .8)
    for sx, cx, cz in ((1, -2.6, 2.6), (-1, 2.4, 2.6)):
        for i in range(6):
            a = .15 + 1.25 * i / 5
            K.tube("web", [(cx, 4.5, cz), (cx + sx * 1.1 * math.cos(a), 4.45, cz - 1.1 * math.sin(a))], .0035, WBS, None)
        for j in range(5):
            K.tube("web", [(cx + sx * (.22 + .19 * j) * math.cos(.15 + 1.25 * i / 10) * (1 - .05 * (i % 2)), 4.46, cz - (.22 + .19 * j) * math.sin(.15 + 1.25 * i / 10) * (1 - .05 * (i % 2))) for i in range(11)], .0028, WBS, None)
    DS = W.Dots(220, (.80, .62, .34), .30, "s_dst2")
    g = np.random.default_rng(9).random((220, 4))

    def anim(t, lt, u):
        for i, (e, x, y) in enumerate(EN):
            q = math.sin(1.7 * t + 1.1 * i)
            e[0].scale = (.95 * (1 + .03 * q), .95 * (1 + .03 * q), .95 * (1 + .05 * q))
            for l_ in e[2]:
                l_.hide_render = False
            e[4].rotation_euler.y = .10 * q
        fk = 1 + .10 * math.sin(17 * t) + .06 * math.sin(29 * t)
        lg.data.energy = 60 * fk
        fl.scale.z = fk
        fl.location.z = .69 * (1 - fk)
        DS.set(np.stack([-2.6 + 5.2 * ((g[:, 0] + .01 * t) % 1), 1.8 + 2.4 * g[:, 1], .2 + 2.2 * ((g[:, 2] - .012 * t) % 1)], 1), .0045 * (.4 + g[:, 3]))
        dolly(u, (-1.45, -.40, 1.75), (.75, -.15, 1.45), (-.40, 3.5, .52), (.20, 3.5, .52), 24, (-.07, .06))
        return {}
    return anim


def s_mourn(S, T):
    """Burghi has put on a black bow tie, his cap against his chest, a handkerchief as large as a sheet; he blows a trumpet solo with his nose into it; one of the engines behind him opens one eye and shuts it again."""
    P.air("arc40", .5)
    U.planks(-2, 6, 5., 0)
    r = random.Random(4)
    st_ = [mat("s_stn%d" % i, c, .95, bump=.7, bscale=8) for i, c in enumerate(((.20, .16, .10), (.15, .125, .08), (.25, .19, .11)))]
    for j in range(8):
        for i in range(-7, 8):
            hb(r.choice(st_), None, (.52 * i + (.26 if j % 2 else 0), 4.0, .16 + .34 * j), (.25, .06, .16), bevel=.03)
    keylight(1.1, (0, 2.6, 1.2))
    K.light("POINT", (.9, 2.6, 1.6), 26, (1, .68, .30), .1)
    b = S0.burghi(cap_=False, tie=False)
    CP = S0.cap(None, (0, 0, 0), .9)
    CPE = CP[0] if isinstance(CP, (tuple, list)) else CP
    HK = K.mesh("hkf", [(0, 0, 0)] * 169, OK.grid(13, 13), S0.CREAM(), None)
    e = engine(None, (.95, 3.0, .55), 1.7, c=3)
    hb(S0.WALN(1), None, (.95, 3.0, .30), (.42, .30, .24), bevel=.03)
    e[3].hide_render = True
    import sea5 as Z5
    FLW = K.empty("flw", (.45, 2.55, 0))
    V.lathe("vas", [(0, 0), (.06, 0), (.09, .10), (.05, .22), (.065, .25), (0, .24)], mat("s_tpt", (.055, .26, .23), .3, coat=.9), FLW, n=40)
    for i in range(3):
        K.tube("stm", [(0, 0, .2), (.05 * (i - 1), 0, .38), (.12 * (i - 1), 0, .50 + .04 * (i == 1))], .008, mat("s_leaf", (.10, .30, .06), .7), FLW)
        for k_ in range(7):
            a = 2 * PI * k_ / 7
            ball(U.SAFF(), FLW, (.12 * (i - 1) + .045 * math.cos(a), -.01, .50 + .04 * (i == 1) + .045 * math.sin(a)), (.028, .010, .028))
        ball(S0.WALN(1), FLW, (.12 * (i - 1), -.02, .50 + .04 * (i == 1)), .026)

    def anim(t, lt, u):
        bl = seg(u, .45, .80)
        k = math.sin(PI * bl) ** .4 if 0 < bl < 1 else 0
        tr = .03 * math.sin(34 * t) * k
        bu(T, t, lt, b, -.45 + tr, 2.35, .15, z=.14, look=(.2, -.4), wide=.35, brow=1., tilt=.10, nod=.12 + .08 * k, arms=(1.1, 1.35 + .75 * k), blink=lt - 1.0)
        CPE.location, CPE.rotation_euler = (-.66, 1.98, .70), (.55, .15, 0)
        c = Vector((-.24 - .20 * k, 1.98, .98 + .34 * k))
        A.put(HK, [tuple(c + Vector(((i - 6) * .045 * (1 - .4 * (1 - j / 12) * k), -.05 * k * math.sin(j * .5) * (1 + math.sin(30 * t + i)) - .03 * math.cos(.9 * i), -(j * .042) * (1 - .25 * k) + .04 * k * math.sin(28 * t + .7 * i)))) for j in range(13) for i in range(13)])
        op = math.sin(PI * seg(u, .72, .94)) ** .5 if .72 < u < .94 else 0
        e[2][0].hide_render = False
        e[2][1].hide_render = op > .3
        Z5.look(e[1], -.8, .0, .045, 9, .4)
        e[0].scale = (1.7 * (1 + .02 * math.sin(2 * t)),) * 3
        dolly(u, (.75, -.55, 1.45), (-.30, -.75, 1.25), (.10, 2.5, .98), (.15, 2.5, 1.02), 24, (.06, -.05))
        return {}
    return anim


def s_wake(S, T):
    """An alarm clock with two brass bells between the beds rings; four pairs of eyes spring open; one, two, three, four: flames; the caps fly off, the beds lift from the floor like small rockets."""
    P.air("arc40", .55)
    st = O.stars(600, 137, 60., .8)
    U.planks(-2, 6, 5., 0)
    keylight(1.1, (0, 3.2, .8))
    EN = []
    PC = ((.10, .27, .11), (.58, .16, .04), (.70, .43, .08), (.05, .24, .21))
    for i in range(4):
        x = -1.35 + .90 * i
        R0 = K.empty("bed", (x, 3.6, 0))
        hb(S0.WALN(1), R0, (0, .30, .42), (.33, .03, .42), bevel=.04)
        hb(S0.WALN(1), R0, (0, -.32, .24), (.33, .03, .16), bevel=.03)
        hb(S0.WALN(0), R0, (0, 0, .24), (.31, .30, .04), bevel=.01)
        ball(mat("s_bl4%d" % i, PC[i], .95, bump=.8, bscale=22), R0, (0, -.12, .34), (.30, .22, .12))
        e = engine(R0, (0.001, .02, .36), 1.25, c=i)
        CP2 = e[4]
        EN.append((R0, e, x))
    AC = K.empty("alc", (0, 2.35, .0))
    cyl(S0.TOM(), AC, (0, 0, .27), .19, .12, (PI / 2, 0, 0), 70, .02)
    cyl(S0.CREAM(), AC, (0, -.062, .27), .155, .01, (PI / 2, 0, 0), 60, .002)
    K.tube("hnd", [(0, -.072, .27), (0, -.072, .37)], .010, S0.INK(), AC)
    K.tube("hnd", [(0, -.072, .27), (.07, -.072, .29)], .012, S0.INK(), AC)
    for s in (-1, 1):
        V.lathe("bll", [(0, .09), (.05, .075), (.085, .0), (.078, .0), (0, .07)], GOLD(), AC, n=50).location = (s * .12, 0, .47)
        AC.children[-1].rotation_euler.y = s * .45
        cyl(O.BRASS(), AC, (s * .10, 0, .05), .014, .13, (0, s * .35, 0))
    HM = K.empty("hmr", (0, 0, .46), AC)
    cyl(O.BRASS(), HM, (0, 0, .05), .008, .11)
    ball(O.BRASS(), HM, (0, 0, .115), .026)
    lg = K.light("POINT", (0, 3.0, .5), 1, (1, .56, .16), .3)
    SM_ = S0.Smoke(28, (.70, .54, .32), 6, "s_wks")
    import sea5 as Z5
    z = S0.ziad((-2.05, 2.9, 0), .6)

    def anim(t, lt, u):
        st(t)
        rg = seg(u, .12, .14) * (1 - seg(u, .44, .46))
        AC.location = (.04 * math.sin(37 * t) * rg, 2.35, .06 * abs(math.sin(19 * t)) * rg)
        AC.rotation_euler.y = .10 * math.sin(41 * t) * rg
        HM.rotation_euler.y = .55 * math.sin(60 * t) * rg
        tot = 0
        P_, R_ = [], []
        for i, (R0, e, x) in enumerate(EN):
            o = u > .30 + .05 * i
            f = seg(u, .50 + .07 * i, .56 + .07 * i)
            up = ease(seg(u, .60 + .06 * i, 1.05))
            tot += f
            for l_ in e[2]:
                l_.hide_render = o
            Z5.look(e[1], .0, .2, .045, lt - 9, 1.2 if u < .6 else .8)
            R0.location = (x + .03 * math.sin(33 * t + i) * f, 3.6, .55 * up + .02 * math.sin(4 * t + i) * up)
            R0.rotation_euler.y = .06 * math.sin(3 * t + 2 * i) * up
            e[3].hide_render = f <= 0
            e[3].scale = (1, 1, max(.01, f * (1.0 + .25 * math.sin(31 * t + 2 * i))))
            c = seg(u, .50 + .07 * i, .95)
            e[4].location = (.25 * c * (-1) ** i, 0, .43 + 1.9 * c * (1 - .55 * c))
            e[4].rotation_euler = (0, 6 * c * (-1) ** i, 0)
            for j in range(7):
                q = (j / 7 + .8 * t) % 1
                P_.append((x + (.2 + .7 * q) * math.cos(2.4 * j) * .6, 3.5 - .5 * q, .06 + .12 * q))
                R_.append(.16 * math.sin(PI * q) * f)
        SM_.set(np.array(P_), np.array(R_))
        lg.data.energy = 26 * tot
        zi(T, t, z, (.42, -.40, 1.10 + .30 * seg(u, .5, .6), .8, .8), (-.40, -.30, 1.05 + .40 * seg(u, .5, .6), .8, .8), 1, yaw=-.2, brows=.4 + .5 * seg(u, .5, .6), blink=lt - 1.9)
        dolly(u, (1.05, -1.25, .75), (-.45, -1.55, 1.15), (-.10, 3.3, .66), (-.10, 3.3, .92), 21, (.08, -.06))
        return {}
    return anim


def s_helmet(S, T):
    """Burghi behind sandbags... behind sacks of letters, a cooking pot over his head, he pushes a plunger box away from him with a ladle, stops up the pot with two corks and shivers so that the pot rings."""
    st, LS = S0.office(1.15, seed=138, window=(-2.2, .1))
    keylight(1.1, (0, 2.3, 1.0))
    SK = []
    g = np.random.default_rng(21)
    for i, (x, z_) in enumerate(((-.95, .20), (-.32, .20), (.32, .20), (.95, .20), (-.62, .54), (.0, .54), (.62, .54))):
        o = ball(mat("s_sk%d" % (i % 3), ((.48, .34, .15), (.40, .27, .11), (.55, .41, .20))[i % 3], .95, bump=.8, bscale=34), None, (x, 2.0 + .04 * (i % 2), z_), (.36, .22, .20))
        SK.append(o)
        K.tube("skt", [(x - .30, 1.98, z_ + .05), (x - .40, 1.97, z_ + .12)], .04, S0.LEATHER(), None)
    for i in range(6):
        S0.letter(None, (-.9 + .36 * i, 1.79, .36 + .34 * (i % 2)), .5, i % 3, (-.3, 0, .8 * math.sin(3 * i)))
    b = S0.burghi(cap_=False)
    PT = K.empty("ptt", (0, 0, 0))
    V.lathe("ptt", [(.335, 0), (.350, .01), (.345, .24), (.28, .31), (0, .33)], mat("s_pot", (.50, .14, .035), .25, coat=.9), PT, n=90)
    ring(O.BRASS(), PT, (0, 0, .008), .345, .014)
    for s in (-1, 1):
        K.tube("pth", [(s * .34, 0, .16), (s * .44, 0, .17), (s * .44, 0, .10), (s * .345, 0, .09)], .018, O.BRASS(), PT)
        cyl(mat("s_crk", (.58, .36, .15), .9, bump=.5, bscale=30), PT, (s * .36, -.06, -.06), .045, .10, (0, PI / 2, 0), 30, .01)
    RG = [ring(glow("s_ptg%d" % i, (1, .70, .28), .5), None, (0, 0, 0), 1, .006) for i in range(4)]

    def anim(t, lt, u):
        st(t)
        up = ease(seg(u, .02, .20)) - .75 * ease(seg(u, .56, .68)) + .55 * ease(seg(u, .84, .92))
        sh = .022 * math.sin(46 * t)
        z_ = lerp(-.55, .34, up)
        bu(T, t, lt, b, sh, 2.55, 0, z=z_, look=(.9 * math.sin(2.6 * t), .1), wide=1.3, brow=1., tilt=.4 * sh, arms=(2.1, 2.1), blink=lt - 1.2)
        PT.location = (sh * 1.2, 2.55, z_ + 1.36 + .010 * abs(math.sin(46 * t)))
        PT.rotation_euler = (0, .05 * math.sin(46 * t + .5), 0)
        for i, o in enumerate(RG):
            f = (i / 4 + 1.6 * t) % 1
            o.location = (0, 2.55, z_ + 1.55)
            o.scale = (.36 + .35 * f,) * 3
            OK.ES(o.data.materials[0], .5 * (1 - f) ** 1.5)
        for i, o in enumerate(SK):
            o.scale.z = .20 * (1 + .02 * math.sin(23 * t + i))
        dolly(u, (-.75, -.85, 1.15), (.45, -.75, 1.35), (0, 2.2, .85), (0, 2.2, .95), 24, (-.06, .05))
        return {}
    return anim


def s_poof(S, T):
    """What the engineers feared: a silent flash, a cream-coloured cloud with the face of a cauliflower; it clears: the postman without a scratch, his dish turned inside out like an umbrella in the wind, one smoke ring over it; he blinks."""
    st = S0.night(1200, 139)
    S0.sunlight((-.5, .66, -.42), 2.4)
    keylight(1.2, (0, 3.1, 1.2))
    v = Postman(True)
    SM_ = S0.Smoke(120, (.80, .62, .36), 9, "s_pof")
    q = np.random.default_rng(8).normal(size=(120, 3))
    q /= np.linalg.norm(q, axis=1)[:, None]
    q2 = np.random.default_rng(9).random((120, 3))
    fl = K.light("POINT", (0, 2.2, 1.2), 1, (1, .80, .46), .4)
    RG = ring(mat("s_rgs", (.80, .62, .36), 1., bump=.6, bscale=6), None, (0, 0, 0), 1., .24)
    BT = [ball((GOLD(), O.BRASS(), IRON())[i % 3], None, (0, 0, -9), .022) for i in range(14)]

    def anim(t, lt, u):
        st(t)
        e0 = .30
        a = seg(u, e0, e0 + .05)
        k = ease(seg(u, e0, e0 + .16))
        cl = ease(seg(u, .56, .80))
        fl.data.energy = 900 * math.exp(-((u - e0 - .02) / .022) ** 2)
        c = np.array((0, 3.0, 1.15))
        SM_.set(c + q * (.10 + .72 * k + .95 * cl)[..., None] * (.5 + .7 * q2[:, :1]) if False else c + q * (.10 + .72 * k + .95 * cl) * (.5 + .7 * q2[:, :1]), (.07 + .19 * q2[:, 1]) * k * (1 - cl))
        v.E.location, v.E.rotation_euler = (0, 3.1, .08 + .04 * math.sin(2 * t) + .15 * math.sin(PI * seg(u, e0, .5))), (0, .06 * math.sin(3 * t), .12 + 2 * PI * ease(seg(u, e0, .52)))
        inv = u > e0 + .05
        v.D.scale.z = -1.0 if inv else 1.
        v.D.location.z = 1.66 if inv else 1.52
        v.pose(t, go=3 * t, look=(-.3 if u < e0 else 0, .1), wide=.7 if u < e0 else 1.4, brow=.6 if u < e0 else 1., blink=lt - .6 if u < e0 else (0. if (lt * 1.7) % 1 < .12 and u > .80 else 9), smile=.6 if u < e0 else -.05)
        f = seg(u, .62, 1.)
        RG.location, RG.rotation_euler = (0, 3.1, 2.05 + .75 * f), (.25, .10 * math.sin(3 * t), 0)
        RG.scale = (.16 + .20 * f,) * 3
        RG.hide_render = f <= 0
        for i, o in enumerate(BT):
            f = seg(u, e0, .75)
            d = q[i]
            o.location = c + np.array((d[0] * 2.4 * f, -abs(d[1]) * 1.4 * f, d[2] * .9 * f + 1.4 * f - 3.4 * f * f)) if 0 < f < 1 else (0, 0, -9)
        dolly(u, (.95, -1.35, .85), (-.45, -1.15, 1.45), (0, 3, 1.2), (0, 3, 1.32), 23, (.08, -.06))
        return {}
    return anim
