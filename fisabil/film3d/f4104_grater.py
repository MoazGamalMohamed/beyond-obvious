"""FILM 41, scene 4: the grater.

Lines: 0 Z then a Roman came with an even stranger idea! | 1 B stranger than mud?! that is very hard! | 2 Z he said: she rubs her skin on the rocks... and the flakes become babies! | 3 B like cheese on a grater?! | 4 Z and another said: from the foam of the sea... or from dew! | 5 B I'll rub my back! perhaps a little Burghi comes! | 6 Z nothing came but rust! | 7 B and why did they not say: we do not know? | 8 Z that is the hardest word... for clever people!"""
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
    import eel as S0
    from eel import TOM, Eel, Leaf, hb, keylight
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(2, 2, "Weird Science History"), (4, 4, "Weird Science History")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_scroll)), dict(t0=w(1) - .3, f=live(s_scale)), dict(t0=w(2) - .3, f=live(s_rocks)), dict(t0=w(3) - .3, f=live(s_cheese)),
            dict(t0=w(4) - .3, f=live(s_dew)), dict(t0=w(5) - .3, f=live(s_back)), dict(t0=w(6) - .3, f=live(s_rust)), dict(t0=w(7) - .3, f=live(s_whistle)),
            dict(t0=w(8) - .3, f=live(s_stone))]


def _kitchen(k=1., tgt=(0, 3, 1.1), wall=4.6, things=True, w=7):
    """A Roman kitchen: ochre wall with a terracotta base, a hearth, hanging pans, onions, a mosaic floor."""
    P.air("rom41", .9 * k, tgt)
    r = random.Random(2)
    ms = [mat("e_mz%d" % i, c, .5, coat=.3) for i, c in enumerate(((.62, .46, .24), (.40, .15, .050), (.22, .25, .12), (.70, .58, .36)))]
    for j in range(10):
        for i in range(2 * w):
            hb(ms[(i + 2 * j) % 4 if (i + j) % 3 else 3], None, (-w / 2 - 1.2 + .60 * i, -1.2 + .60 * j, -.03), (.292, .292, .03), bevel=.004)
    hb(K.pbr("e_plq", (.58, .32, .10), .95, bump=.4, bscale=7, col2=(.66, .42, .16), cscale=1.2), None, (0, wall + .1, 2.2), (w, .1, 2.2))
    hb(mat("e_trk", (.36, .10, .035), .9, bump=.4, bscale=7), None, (0, wall, .45), (w, .04, .45))
    hb(mat("e_trl", (.70, .56, .32), .8), None, (0, wall - .02, .92), (w, .04, .025))
    if things:
        cyl(IRON(), None, (0, wall - .35, 2.62), .018, 6.4, (0, PI / 2, 0))
        for i in range(9):
            x = -2.9 + .72 * i
            if i % 3 == 2:
                for q in range(5):
                    ball(mat("e_onn", (.62, .30, .075), .4, coat=.6), None, (x + .05 * (-1) ** q, wall - .35, 2.45 - .11 * q), (.070, .070, .062))
            else:
                E = K.empty("pan", (x, wall - .35, 2.60))
                E.rotation_euler.y = r.uniform(-.1, .1)
                K.tube("pan", [(0, 0, 0), (0, 0, -.32)], .014, IRON(), E)
                V.lathe("pan", [(0, 0), (.17, .0), (.20, .06), (.19, .065), (.16, .02), (0, .02)], K.pbr("e_cop", (.62, .24, .070), .24, 1., bump=.10, bscale=9, col2=(.44, .20, .070), cscale=2.), E, n=50).rotation_euler = (PI / 2, 0, 0)
                E.children[-1].location = (0, 0, -.50)
    keylight(.8 * k, tgt)


def _roman(loc=(0, 0, 0), rot=0., s=1.1):
    f = Z.folk("curator", loc, rot, s)
    S0.robe(f, (.80, .72, .52), sash=mat("e_sr", (.50, .075, .025), .9), wreath=True)
    return f


def _grater(par=None, loc=(0, 0, 0), h=1., w=.42):
    """A flat grater of tin: rows of raised teeth, a wooden handle; stands in the x-z plane, teeth to -y."""
    E = K.empty("grt", loc, par)
    tn = K.pbr("e_tin", (.56, .54, .42), .30, 1., bump=.05, bscale=30)
    n, m = 2, 24
    v = [(w / 2 * math.sin(a), -.09 * math.cos(a) + .09, z * h) for z in (0, 1) for a in np.linspace(-1.25, 1.25, m)]
    K.mesh("grt", v, OK.grid(m, n), tn, E)
    for j in range(int(15 * h)):
        for i in range(9):
            a = -1.05 + 2.1 * (i + .5 * (j % 2)) / 9
            ring(tn, E, (w / 2 * math.sin(a), -.09 * math.cos(a) + .085, .05 + .92 * h * j / int(15 * h)), .013, .0055, (PI / 2 + .5, 0, a))
    for z in (0, h):
        K.tube("grt", [(w / 2 * math.sin(a), -.09 * math.cos(a) + .09, z) for a in np.linspace(-1.25, 1.25, 12)], .014, tn, E)
    K.tube("grt", [(-w * .40, .05, h), (-w * .36, .05, h + .18), (0, .05, h + .24), (w * .36, .05, h + .18), (w * .40, .05, h)], .024, S0.WALN(0), E)
    return E


def s_scroll(S, T):
    """Through a curtain of beads steps the Roman, finger up, chin up; from his hand a scroll unrolls down the step, over the mosaic, under the table, and stops against Burghi's wheel."""
    _kitchen(1., wall=4.8)
    hb(S0.K.pbr("e_drk", (.09, .055, .025), .95), None, (.95, 4.68, 1.15), (.55, .03, 1.15))
    for s in (-1, 1):
        hb(S0.WALN(1), None, (.95 + s * .60, 4.62, 1.18), (.06, .08, 1.18))
    hb(S0.WALN(1), None, (.95, 4.62, 2.40), (.74, .09, .07))
    BD = []
    bm = [U.SAFF(), TOM(), mat("e_bdg", (.10, .22, .08), .4, coat=.6)]
    for i in range(13):
        E = K.empty("bds", (.44 + .085 * i, 4.55, 2.34))
        for j in range(20):
            ball(bm[(i + j) % 3], E, (0, 0, -.05 - .108 * j), (.026, .026, .040))
        BD.append(E)
    f = _roman((.95, 3.9, 0), 0, 1.12)
    SC = K.mesh("scr", [(0, 0, 0)] * 240, OK.grid(4, 60), S0.PAPER(0), None)
    LN = W.Dots(300, (.10, .070, .030), .0, "e_lnn")
    RLL = cyl(S0.PAPER(1), None, (0, 0, 0), .075, .40, (0, PI / 2, 0))
    b, z, e = S0.burghi(), S0.ziad(), Eel(r=.07)
    BK = S0.bucket(None, (-1.75, 2.4, 0), 1.2)                        # noqa: F841
    PT = S0.even([(.62, 3.38, 1.18), (.55, 3.20, .75), (.48, 3.05, .14), (.30, 2.75, .03), (.0, 2.45, .03), (-.25, 2.15, .03), (-.42, 1.98, .03)], 60)

    def anim(t, lt, u):
        for i, E in enumerate(BD):
            d = (.44 + .085 * i) - .95
            E.rotation_euler = (-.55 * math.exp(-4 * lt) * math.exp(-(d / .3) ** 2) + .03 * math.sin(4 * t + i), .5 * d * math.exp(-1.6 * lt) + .03 * math.sin(3 * t + i), 0)
        k = ease(seg(u, .14, .70))
        f.pose(t, look=(-.2, .6), lean=-.05, yaw=.12 * math.sin(2 * t), brow=.7, wide=0, lids=.35 if False else 0, talk=0, a=(.34, -.30, 1.52 + .03 * math.sin(6 * t)), b=(-.30, -.44, 1.08), blink=lt - 1.0) if False else f.pose(t, look=(-.2, .6), lean=-.05, yaw=.12 * math.sin(2 * t), brow=.7, wide=0, a=(.34, -.30, 1.52 + .03 * math.sin(6 * t)), b=(-.30, -.44, 1.08), blink=lt - 1.0)
        i_ = np.minimum(np.arange(60), 2 + k * 57)
        P_ = np.stack([np.interp(i_, np.arange(60), PT[:, q]) for q in range(3)], 1)
        d = np.gradient(PT, axis=0)
        nx = np.stack([-d[:, 1], d[:, 0], 0 * d[:, 0]], 1)
        nx /= np.linalg.norm(nx, axis=1)[:, None] + 1e-9
        A.put(SC, np.stack([P_ + nx * w_ for w_ in (-.18, -.06, .06, .18)], 1).reshape(-1, 3))
        q = np.arange(300)
        a = 4 + (q // 7) * 1.28
        s_ = -.13 + .042 * (q % 7)
        LN.set(np.stack([np.interp(a, np.arange(60), PT[:, 0]) + np.interp(a, np.arange(60), nx[:, 0]) * s_, np.interp(a, np.arange(60), PT[:, 1]) + np.interp(a, np.arange(60), nx[:, 1]) * s_, np.interp(a, np.arange(60), PT[:, 2]) + .012], 1), .008 * (a < i_[-1] - 1) + 1e-5)
        RLL.location = tuple(P_[-1] + np.array((0, 0, .06)))
        RLL.rotation_euler = (9 * k, PI / 2, math.atan2(nx[int(i_[-1])][1], nx[int(i_[-1])][0]))
        bu(T, t, lt, b, -.72, 1.95, .35, z=.02 + .05 * math.exp(-8 * max(0, u - .7)) * (u > .7), look=(.5, -.4 * (u > .6) + .2), wide=.5, brow=.6, tilt=-.08, arms=(.7, .8), blink=lt - 1.4)
        z.location = (1.95, 2.9, 0)
        zi(T, t, z, (.36, -.36, 1.10, .3, .3), (-.46, -.38, 1.12 + .05 * math.sin(5 * t), -.3, .3), ease(seg(u, .05, .25)), yaw=-.4, brows=.5, tilt=.06, blink=lt - .7)
        e.put(S0.even([(-1.75, 2.33, 1.10 + .02 * math.sin(3 * t)), (-1.75, 2.4, .85), (-1.8, 2.45, .5), (-1.7, 2.45, .28), (-1.65, 2.35, .26), (-1.8, 2.32, .26)]), t, look=(.7, .1), wide=.3, lids=.2, yaw=.6, blink=lt - 1.8, brow=-.5, smile=.1)
        dolly(u, (.55, -1.25, 1.75), (-.30, -.95, 1.25), (.10, 3.0, 1.05), (.10, 2.9, .95), 22, (.05, -.05))
        return {}
    return anim


def s_scale(S, T):
    """A shop balance for oddness: on the left pan the jar of mud, on the right Burghi lays a small rolled idea with a bow; bang, the pan with the idea hits the table and the mud flies to the ceiling."""
    _kitchen(1.)
    hb(S0.WALN(0), None, (0, 3.0, .72), (1.6, .42, .05), bevel=.02)
    for x in (-1.4, 1.4):
        hb(S0.WALN(1), None, (x, 3.0, .35), (.07, .30, .35))
    br = O.BRASS()
    V.lathe("bas", [(0, 0), (.24, 0), (.22, .05), (.06, .10), (.04, .30), (.05, .32), (.03, .36), (.035, .98), (0, 1.02)], br, None, n=50).location = (0, 3.0, .77)
    BM = K.empty("bam", (0, 2.98, 1.72))
    K.tube("bam", [(-.78, 0, .0), (-.40, 0, .05), (0, 0, .03), (.40, 0, .05), (.78, 0, .0)], .022, br, BM, [.5, 1, 1.4, 1, .5])
    ball(br, BM, (0, 0, .05), .05)
    PN = []
    for s in (-1, 1):
        E = K.empty("spn", (0, 0, 0))
        V.lathe("spn", [(0, 0), (.20, .02), (.27, .07), (.265, .08), (.19, .035), (0, .015)], br, E, n=50)
        for i in range(3):
            a = 2 * PI * i / 3 + .5
            K.tube("spc", [(.26 * math.cos(a), .26 * math.sin(a), .07), (0, 0, .58)], .004, br, E)
        PN.append(E)
    JR = K.empty("jrr", (0, 0, 0))
    V.lathe("jrr", [(0, 0), (.11, .01), (.14, .13), (.12, .25), (.095, .28), (.115, .30), (.09, .285), (0, .27)], K.pbr("z_amp", (.44, .17, .06), .85, bump=.8, bscale=14, col2=(.30, .24, .15), cscale=4), JR, n=50)
    ball(S0.MUD(), JR, (0, 0, .28), (.09, .09, .05))
    ID = K.empty("ida", (0, 0, 0))
    cyl(S0.PAPER(0), ID, (0, 0, .05), .045, .28, (0, PI / 2, 0))
    ring(TOM(), ID, (0, 0, .05), .047, .010, (0, PI / 2, 0))
    for s in (-1, 1):
        ball(TOM(), ID, (.0, s * .035, .105), (.014, .035, .020), (s * .4, 0, 0))
    b, f = S0.burghi(), _roman((1.15, 4.0, 0), -.3)
    SP = S0.Splash(80, seed=8, r=.026)

    def anim(t, lt, u):
        dr = .52
        td = lt / max(u, 1e-6) * dr
        q = lt - td
        a = -.26 + (.04 * math.sin(3 * t) if q < 0 else 0)
        if q >= 0:
            a = lerp(-.26, .40, min(1, q / .10)) - .16 * math.exp(-4 * q) * abs(math.sin(16 * q))
        BM.rotation_euler.y = a
        for s, E in zip((-1, 1), PN):
            p = (s * .78 * math.cos(a), 2.98, 1.72 - s * .78 * math.sin(a))
            E.location = (p[0], p[1], p[2] - .58)
            E.rotation_euler.y = .05 * math.sin(5 * t + s)
        L0 = PN[0].location
        z_ = L0.z + .02
        if q > .06:
            z_ = max(z_, 1.35 + 5.2 * (q - .06) - 4.6 * (q - .06) ** 2)
        JR.location, JR.rotation_euler = (L0.x, L0.y, z_), (0, -3.5 * max(0, min(q, 1.1)) * (z_ > L0.z + .05), 0)
        SP.set(lt, td + .06, (L0.x, L0.y, 1.6), .6)
        h = seg(u, .16, .46)
        ID.location = l3((.62, 2.35, 1.35), (.70, 2.96, 1.62), h) if q < -.10 else (PN[1].location.x, 2.96, PN[1].location.z + .03) if q >= 0 else l3((.70, 2.96, 1.62), (PN[1].location.x, 2.96, PN[1].location.z + .03), 1 + q / .10)
        bu(T, t, lt, b, .28 if False else .55, 2.15, .15 + .3 * (u > .55), z=-.05, look=(.2 - .8 * (q > 0), .2 + .5 * (q > .05)), wide=.5 + .8 * (q > 0), brow=.7, tilt=.08 * math.sin(2 * t), arms=(.7, lerp(.7, 1.45, h) - .6 * (q > .1)), blink=lt - .8)
        f.pose(t, look=(-.5, .2 + .5 * (q > .05)), brow=.2 + .7 * (q > 0), wide=.3 + .6 * (q > 0), a=(.34, -.34, .84), b=(-.34, -.36, .90 + .5 * (q > 0)), blink=lt - 1.2)
        dolly(u, (-.95, -.75, 1.35), (.15, -.95, 1.55), (.0, 3.0, 1.30), (0, 3.0, 1.45), 22, (-.05, .05))
        return {}
    return anim


def s_rocks(S, T):
    """Under water, as he thought it: the lady rubs her back on a rock like a bear on a tree, eyes shut with pleasure; golden flakes come off, spin, and each one wakes up as a small eel."""
    S0.under(1.1)
    r = random.Random(4)
    for x, y, s in ((.55, 3.7, 1.0), (1.55, 4.3, 1.3), (-2.4, 5., 1.2), (2.7, 3.6, .8), (-1.0, 5.6, .9), (.1, 6.8, 1.6)):
        o = A.Rock if False else None                                   # noqa: F841
        v = K.prim("ico_sphere", "rck", K.pbr("e_rck", (.24, .22, .12), .9, bump=1., bscale=6, col2=(.12, .17, .085), cscale=2.), None, loc=(x, y, .15 + .5 * s), rot=(r.random(), r.random(), r.random()), scale=(.62 * s, .55 * s, .95 * s), subdivisions=5, radius=1.)
        v.data.update()
    K.mesh("snd", [(-22, -4, 0), (22, -4, 0), (22, 16, 0), (-22, 16, 0)], [(0, 1, 2, 3)], K.pbr("e_sea", (.34, .30, .13), .95, bump=.8, bscale=9), None)
    e = Eel(r=.090)
    MT = S0.Motes(90)
    FK = []
    g = np.random.default_rng(3)
    for i in range(16):
        FK.append((Eel(r=.022, hat=False, n=24, name="fk%d" % i), g.uniform(-2.0, .0), g.uniform(2.7, 3.5), g.uniform(0, .62), g.uniform(0, 6)))
    fl = [ball(mat("e_flk", (.66, .50, .12), .3, coat=.8), None, (0, 0, 0), (.050, .008, .036)) for _ in FK]

    def anim(t, lt, u):
        MT.set(t)
        rb = .13 * math.sin(6 * t)
        q = S0.even([(-.18, 3.0, 1.72 + rb), (-.12, 3.10, 1.45 + rb), (-.02, 3.14, 1.10 + rb), (.0, 3.12, .75 + rb), (-.10, 3.05, .42 + .5 * rb), (-.40, 2.9, .16), (-.85, 2.8, .12), (-1.3, 2.85, .12 + .05 * math.sin(3 * t))])
        e.put(q, t, look=(.2, .3), wide=0, lids=.80, yaw=-.15, tilt=.18 * math.sin(3 * t), blink=9, brow=.9, smile=1.6)
        for (k_, x, y, s_, ph), o in zip(FK, fl):
            f = seg(u, s_ * .8, 1.02)
            w_ = ease(seg(f, .30, .50))
            c = (lerp(-.05, x, min(1, 1.7 * f)), y, lerp(1.35, .65 + .5 * math.sin(ph), f) + .05 * math.sin(3 * t + ph))
            o.location, o.rotation_euler = c, (5 * f * 3 + ph, 4 * t, ph)
            o.hide_render = not (0 < f < .42)
            on = f > .30
            k_.show(on)
            if on:
                L_ = .10 + .42 * w_
                yaw = PI if ph < 3 else 0
                k_.put(S0.swim(t + ph, (c[0] + .4 * L_ * math.cos(yaw), c[1], c[2]), L_, 24, .05 * w_ + .01, yaw, 0., 9.), t, look=(.4 * math.cos(yaw), 0), wide=1., yaw=.7 * math.cos(yaw), blink=(t + ph) % 2)
        dolly(u, (.55, -.70, .85), (-.55, -.45, 1.15), (-.30, 3.1, 1.0), (-.45, 3.1, 1.0), 23, (.06, -.05))
        return {}
    return anim


def s_cheese(S, T):
    """On the kitchen table: Burghi rubs a wheel of cheese on a grater as tall as himself; the curls fall, wriggle, grow eyes and hop off the board; the lady, deeply offended, turns her head away with her chin up."""
    _kitchen(1.)
    hb(S0.WALN(0), None, (0, 2.9, .56), (1.8, .52, .05), bevel=.02)
    for x in (-1.6, 1.6):
        hb(S0.WALN(1), None, (x, 2.9, .27), (.08, .36, .27))
    GR_ = _grater(None, (.05, 2.95, .61), 1.05, .50)
    CH = K.empty("chs", (0, 0, 0))
    V.lathe("chs", [(0, 0), (.30, 0), (.32, .03), (.32, .15), (.30, .18), (0, .18)], K.pbr("e_chs", (.86, .55, .11), .45, coat=.3, bump=.15, bscale=10, sss=.1), CH, n=60)
    for i in range(9):
        a = 2 * PI * i / 9
        ball(mat("e_chh", (.60, .33, .050), .6), CH, ((.12 + .13 * (i % 2)) * math.cos(a), (.12 + .13 * (i % 2)) * math.sin(a), .175), (.035, .030, .012))
    b, e = S0.burghi(), Eel(r=.070)
    S0.bucket(None, (1.25, 2.75, .61), .95)
    CU = []
    g = np.random.default_rng(7)
    for i in range(15):
        CU.append((K.tube("crl", [(0, 0, 0)] * 14, .020, mat("e_crl", (.92, .62, .16), .45, sss=.1), None, [.4, 1, 1, 1, .4]), [ball(S0.CREAM(), None, (0, 0, 0), .021) for _ in range(2)], [ball(S0.INK(), None, (0, 0, 0), .011) for _ in range(2)], g.uniform(-.75, .75), g.uniform(-.28, .12), g.uniform(0, .75), g.uniform(0, 6)))

    def anim(t, lt, u):
        rb = math.sin(7 * t)
        CH.location, CH.rotation_euler = (.02, 2.80, 1.18 + .22 * rb), (PI / 2 - .12, 0, .4 * t)
        GR_.rotation_euler.x = .03 * rb
        bu(T, t, lt, b, -.62, 2.48, .50, z=.14, look=(.5, -.2 + .15 * rb), wide=.8, brow=.3, tilt=.07 * rb, nod=.05 * rb, arms=(1.0, 1.45 + .30 * rb), blink=lt - .8)
        for o, ey, pu, x, y, s_, ph in CU:
            f = seg(u, s_, s_ + .20)
            hp = abs(math.sin(8 * t + ph)) * .10 * (f >= 1)
            fr = Vector((.05 + .25 * math.sin(ph), 2.74, 1.05))
            to = Vector((x + .25 * (u - s_) * math.copysign(1, x), 2.9 + y, .635 + hp))
            c = fr.lerp(to, f)
            c.z = lerp(fr.z, to.z, f * f)
            wg = .035 * math.sin(9 * t + ph)
            A.pts(o, [(c.x + (.055 - .0025 * i) * math.cos(.62 * i + ph) + wg * i / 13, c.y + .012 * i - .07, c.z + (.055 - .0025 * i) * (1 + math.sin(.62 * i + ph))) for i in range(14)])
            hd = Vector((c.x + .055 * math.cos(ph), c.y - .085, c.z + .055 * (1 + math.sin(ph)) + .015))
            for j in range(2):
                ey[j].location = hd + Vector((.020 * (2 * j - 1), -.012, .010))
                pu[j].location = hd + Vector((.020 * (2 * j - 1) + .003 * math.sin(3 * t), -.030, .010))
                ey[j].hide_render = pu[j].hide_render = f < 1
            o.hide_render = f <= 0
        k = ease(seg(u, .35, .50))
        e.put(S0.even([(1.24, 2.66, 1.62 + .05 * k), (1.24, 2.72, 1.40), (1.20, 2.78, 1.10), (1.28, 2.78, .86), (1.32, 2.70, .84), (1.18, 2.70, .84)]), t, look=(-.6 + 1.2 * k, .1 + .3 * k), wide=.5 - .4 * k, lids=.35 * k, yaw=lerp(-.5, .9, k), nod=-.22 * k, blink=lt - 1.2, brow=-.8 * k, smile=.3 - 1.3 * k)
        dolly(u, (-.75, -.60, 1.55), (.45, -.75, 1.25), (.10, 2.85, 1.05), (.12, 2.85, 1.08), 23, (-.05, .05))
        return {}
    return anim


def s_dew(S, T):
    """A dawn as small as a finger nail: blades of grass as high as towers, on every blade drops like lamps, in every drop a sleeping eel curled round itself; one drop lets go and falls past us."""
    P.air("daw40" if "daw40" in A.SKY else "mud41", .9, (0, 3, 1.4))
    ball(glow("e_sun", (1, .56, .16), 2.4), None, (2.6, 24, 4.4), 2.4)
    keylight(1., (0, 3, 1.4))
    r = random.Random(6)
    gm = [K.pbr("e_bg%d" % i, c, .45, coat=.5, sss=.2, col2=tuple(1.5 * q for q in c), cscale=2) for i, c in enumerate(((.085, .20, .030), (.13, .25, .040), (.055, .15, .030)))]
    DP = []
    dm = K.pbr("e_dew", (.86, .92, .66), .02, coat=1., alpha=.22, emit=(1, .72, .30), es=.06)
    for i in range(20):
        x, y = -3.2 + .34 * i + r.uniform(-.1, .1), r.uniform(2.6, 6.2)
        h, b_ = r.uniform(2.4, 4.4), r.uniform(-1., 1.)
        P_ = [(x + b_ * q ** 2.2, y, h * q - .3 - .5 * abs(b_) * q ** 3) for q in np.linspace(0, 1, 18)]
        v = []
        for j, p in enumerate(P_):
            w_ = .13 * (1 - (j / 17) ** 2.2) + .004
            v += [(p[0] - w_, p[1], p[2]), (p[0], p[1] + .05, p[2]), (p[0] + w_, p[1], p[2])]
        K.mesh("blg", v, OK.grid(3, 18), gm[i % 3], None)
        for q in (r.randrange(8, 12), r.randrange(13, 17)):
            if len(DP) < 24 and y < 5.4:
                R_ = r.uniform(.12, .21)
                E = K.empty("dew", (P_[q][0], P_[q][1] - R_ * .8, P_[q][2]))
                ball(dm, E, (0, 0, 0), (R_, R_, R_ * 1.06))
                ball(S0.CREAM(), E, (-R_ * .42, -R_ * .82, R_ * .45), (R_ * .13, R_ * .05, R_ * .10))
                c = K.tube("dwe", [((R_ * (.62 - .028 * k)) * math.cos(.62 * k + i), 0, (R_ * (.62 - .028 * k)) * math.sin(.62 * k + i)) for k in range(17)], R_ * .13, mat("e_stk%d" % (i % 3), ((.12, .13, .035), (.17, .15, .040), (.085, .11, .040))[i % 3], .3, coat=1., bump=.1, bscale=18), E, [1.2, 1.1, 1, .9, .7, .3])
                hd = Vector((R_ * .62 * math.cos(i), -R_ * .12, R_ * .62 * math.sin(i)))
                for s in (-1, 1):
                    K.tube("dwl", [tuple(hd + Vector((s * R_ * .10 + d_ * R_ * .07, -R_ * .07, -abs(d_) * -R_ * .03))) for d_ in (-1, 0, 1)], R_ * .018, S0.INK(), E)
                DP.append((E, c, r.uniform(0, 6)))
    F_ = DP[7][0]
    f0 = F_.location.copy()
    MT = S0.Motes(60, 5, (1, .74, .34), .9, ((-3, 3), (2, 6)), .008)

    def anim(t, lt, u):
        MT.set(t, .03, (0, 3.4))
        for E, c, ph in DP:
            c.rotation_euler.y = .10 * math.sin(1.3 * t + ph)
            s = 1 + .025 * math.sin(2.2 * t + ph)
            E.scale = (1 / s, 1 / s, s)
        q = max(0, u - .55) / .45
        F_.location = f0 + Vector((-.1 * q, -1.2 * q, -.35 * q - 2.6 * q * q))
        F_.scale = (1 - .15 * min(1, 4 * q),) * 2 + (1 + .3 * min(1, 4 * q),)
        dolly(u, (-.85, -.55, .95), (.55, -.10, 1.75), (-.20, 3.6, 1.55), (.10, 3.6, 1.95), 24, (-.06, .05))
        return {}
    return anim


def s_back(S, T):
    """The grater stands against the wall, higher than a door; Burghi rubs his back on it up and down, sparks fly, his wheel sings, and he keeps a tiny cap ready in his claw for the baby."""
    _kitchen(1., things=False)
    _grater(None, (.0, 4.15, .0), 2.35, 1.25)
    b = S0.burghi()
    CP = S0.cap(None, (0, 0, 0), .42, (.34, .17, .050))
    CPE = CP[0] if isinstance(CP, (tuple, list)) else CP
    D = W.Dots(150, (1, .56, .14), 5., "e_spk")
    g = np.random.default_rng(5).random((150, 5))
    e, z = Eel(r=.07), S0.ziad()
    S0.bucket(None, (-1.65, 2.9, 0), 1.2)

    def anim(t, lt, u):
        rb = math.sin(8 * t)
        bu(T, t, lt, b, .0 + .03 * math.sin(16 * t), 3.62, .12 * math.sin(3 * t), z=.34 + .24 * rb, look=(.45, -.2), wide=.2 + .4 * abs(rb), brow=.6 * rb, tilt=.10 * math.sin(4 * t), arms=(.55 + .1 * rb, 1.25), blink=(lt - .5) % 1.4)
        CPE.location, CPE.rotation_euler = (.60, 3.24, 1.18 + .24 * rb), (.1, .15 * rb, .2)
        f = (g[:, 0] + (1.7 + g[:, 1]) * t) % 1
        s = np.where(g[:, 2] > .5, 1, -1)
        v = .5 + 1.0 * g[:, 3]
        D.set(np.stack([s * (.28 + v * f), 3.75 - .7 * f * g[:, 4], 1.0 + .5 * g[:, 4] + 1.0 * f * (.3 + g[:, 1]) - 1.9 * f * f], 1), (.010 + .008 * g[:, 3]) * (1 - f) * (abs(math.cos(8 * t)) > .25) + 1e-5)
        e.put(S0.even([(-1.65, 2.82, 1.12 + .02 * math.sin(3 * t)), (-1.65, 2.9, .85), (-1.7, 2.95, .5), (-1.6, 2.95, .28), (-1.55, 2.85, .26), (-1.7, 2.82, .26)]), t, look=(.7, .3 * rb), wide=.9, yaw=.65, blink=lt - 1.1, brow=.8, tilt=.08)
        z.location = (1.75, 3.0, 0)
        zi(T, t, z, (.16, -.40, 1.42, .1, .4), (-.30, -.36, 1.08, -.2, .3), ease(seg(u, .1, .3)), yaw=-.55, pitch=.05, tilt=.10, brows=.8, blink=lt - .8)
        dolly(u, (-.75, -.70, .95), (.50, -.45, 1.45), (0, 3.5, 1.12), (.05, 3.5, 1.22), 23, (-.06, .05))
        return {}
    return anim


def s_rust(S, T):
    """Close, at the foot of the grater: a small neat heap of rust; Burghi's claw sets the tiny cap on it, straightens it, and waits; the heap says nothing; Ziad's hand comes with a dustpan."""
    _kitchen(1., tgt=(0, 3, .4), things=False)
    _grater(None, (.35, 4.05, .0), 2.35, 1.25)
    r = random.Random(7)
    rs = [mat("e_rst%d" % i, c, .98, bump=1., bscale=30) for i, c in enumerate(((.42, .145, .035), (.30, .095, .025), (.52, .22, .055)))]
    for i in range(420):
        q, a = r.random() ** .6, r.uniform(0, 6.28)
        ball(rs[i % 3], None, (.05 + .40 * q * math.cos(a), 2.75 + .32 * q * math.sin(a), .02 + .30 * (1 - q) ** 1.3 * r.uniform(.8, 1.05)), (r.uniform(.016, .04), r.uniform(.016, .04), r.uniform(.008, .020)), (r.random(), r.random(), r.random() * 6))
    CP = S0.cap(None, (0, 0, 0), .46, (.34, .17, .050))
    CPE = CP[0] if isinstance(CP, (tuple, list)) else CP
    b, z = S0.burghi(), S0.ziad()
    DP_ = K.empty("dpn", (0, 0, 0))
    tn = mat("e_dpn", (.075, .23, .13), .4, coat=.6)
    hb(tn, DP_, (0, 0, .012), (.24, .19, .010), bevel=.004)
    hb(tn, DP_, (.0, .18, .07), (.24, .010, .07), bevel=.004)
    for s in (-1, 1):
        hb(tn, DP_, (s * .235, .02, .05), (.008, .17, .05), bevel=.003)
    cyl(S0.WALN(0), DP_, (0, .34, .13), .020, .34, (PI / 2 + .25, 0, 0))
    BM = K.empty("brm", (0, 0, 0))
    hb(S0.WALN(0), BM, (0, 0, .14), (.13, .035, .025), bevel=.012)
    for i in range(48):
        K.tube("brm", [(-.12 + .24 * (i % 12) / 11, -.025 + .017 * (i // 12), .13), (-.14 + .28 * (i % 12) / 11, -.035 + .022 * (i // 12), .0)], .006, U.SAFF(), BM)

    def anim(t, lt, u):
        k = ease(seg(u, .05, .32))
        j = .02 * math.sin(20 * t) * (0 < seg(u, .34, .5) < 1)
        CPE.location, CPE.rotation_euler = tuple(Vector((-.30, 2.45, .95)).lerp(Vector((.05, 2.74, .335)), k)), (.05, .10 + j * 3, .05 + j * 6)
        bu(T, t, lt, b, -.78, 2.85, .75, z=-.30, look=(.6, -.6), wide=.7, brow=.9, tilt=.16, nod=.22, arms=(.5, 1.25 - .55 * k + .15 * seg(u, .5, .6)), blink=lt - 1.0)
        q = ease(seg(u, .56, .74))
        DP_.location, DP_.rotation_euler = (lerp(1.5, .72, q), 2.65, .0), (0, 0, -PI / 2 - .1)
        sw = .10 * math.sin(6 * t) * (u > .72)
        BM.location, BM.rotation_euler = (lerp(1.2, -.42, q) + sw * .4, 2.40, .02 + .12 * (1 - q)), (0, .15 * math.sin(6 * t), 1.3)
        z.location = (1.25, 3.05, -.52)
        zi(T, t, z, (.12, -.52, .92, .1, .2), (-.40, -.46, .86, -.3, .2), ease(seg(u, .40, .65)), yaw=-.35, pitch=.25, lean=.10, brows=.9, tilt=.12, blink=lt - .9)
        dolly(u, (.45, .25, .55), (-.15, .10, .95), (.02, 2.8, .45), (.12, 2.8, .58), 25, (.05, -.05))
        return {}
    return anim


def s_whistle(S, T):
    """Three learned men on a bench look at the ceiling, at their toes, at a fly, and whistle; Burghi rolls along the row and looks each of them in the eye; the lady follows him with her neck like a periscope."""
    _kitchen(1.)
    hb(S0.MARBLE(), None, (0, 3.5, .46), (1.75, .30, .06), bevel=.02)
    for x in (-1.4, 1.4):
        hb(S0.MARBLE(), None, (x, 3.5, .20), (.14, .24, .20), bevel=.02)
    F_ = [Z.folk("mason", (-1.10, 3.30, -.08), .08, 1.08), Z.folk("curator", (0, 3.30, -.08), 0, 1.08), Z.folk("expert1", (1.10, 3.30, -.08), -.08, 1.08)]
    S0.robe(F_[0], sash=mat("e_ssh", (.44, .13, .040), .9), wreath=True, beard=(.62, .56, .42))
    S0.robe(F_[1], (.80, .72, .52), sash=mat("e_sr", (.50, .075, .025), .9), wreath=True)
    S0.robe(F_[2], (.60, .42, .13), sash=mat("e_sg", (.10, .20, .070), .9), wreath=True)
    NT = []
    for i in range(7):
        E = K.empty("not", (0, 0, 0))
        ball(U.SAFF() if i % 2 else TOM(), E, (0, 0, 0), (.042, .020, .032), (0, -.4, 0))
        K.tube("not", [(.036, 0, .01), (.036, 0, .17), (.09, 0, .12)], .008, U.SAFF() if i % 2 else TOM(), E)
        NT.append(E)
    b, e = S0.burghi(), Eel(r=.07)
    FY = ball(S0.INK(), None, (0, 0, 0), (.022, .016, .016))

    def anim(t, lt, u):
        for i, f in enumerate(F_):
            lk_ = ((-.4, .9), (.1, -.9), (.8 * math.sin(3 * t), .5 + .3 * math.cos(4 * t)))[i]
            f.pose(t + i, look=lk_, yaw=(-.25, 0, .25)[i], brow=.6, wide=.1, lean=0, blink=(lt - .5 * i) % 2.3, a=(.30, -.38, .66), b=(-.30, -.38, .66))
            f.mouth.scale = (.020, .02, .022 + .006 * math.sin(11 * t + i))
        for i, E in enumerate(NT):
            f = (i / 7 + .33 * t) % 1
            x = (-1.10, 0, 1.10)[i % 3]
            E.location, E.rotation_euler = (x + .16 * math.sin(6 * f + i) + .1, 2.92, 1.30 + .85 * f), (0, .35 * math.sin(5 * t + i), 0)
            E.scale = (min(1, 5 * f) * (1 - f ** 4) + .001,) * 3
        FY.location = (1.10 + .35 * math.sin(3 * t), 2.85, 1.70 + .12 * math.cos(4 * t))
        x = lerp(-1.35, 1.0, ease(seg(u, .05, .95)))
        bu(T, t, lt, b, x, 2.05, 2.6 + .5 * math.sin(3 * t) if False else .15 - .5 * u, z=.02, look=(-.1, .3), wide=.6, brow=-.5, tilt=.10 * math.sin(3 * t), nod=0, arms=(1.35, 1.35), blink=lt - .8)
        hx = x - .62
        e.put(S0.even([(hx, 2.0, 1.28 + .10 * math.sin(3 * t)), (hx - .02, 2.08, 1.0), (hx - .10, 2.1, .55), (hx - .3, 2.1, .14), (hx - .7, 2.15, .09), (hx - 1.2, 2.1 + .1 * math.sin(5 * t), .09)]), t, look=(.3, .4), wide=.5, yaw=.35, blink=lt - 1.5, brow=-.6, smile=-.3)
        dolly(u, (-.95, -1.15, 1.15), (.85, -.95, 1.45), (-.25, 3.0, 1.05), (.20, 3.0, 1.12), 22, (-.05, .05))
        return {}
    return anim


def s_stone(S, T):
    """A square of marble: on the ground lies a stone with a question mark on it, no bigger than a loaf; the three great men pull at it with ropes, purple... red with effort; a small girl comes, picks it up with one hand and carries it off."""
    P.air("mud41", 1., (0, 3, .8))
    ms = [mat("e_mf%d" % i, c, .28, coat=.5, bump=.05, bscale=5) for i, c in enumerate(((.66, .56, .38), (.40, .22, .085), (.55, .46, .29)))]
    for j in range(12):
        for i in range(18):
            hb(ms[(i + j) % 2 if (i * j) % 5 else 2], None, (-6.8 + .8 * i, -1.6 + .8 * j, -.03), (.395, .395, .03), bevel=.006)
    K.mesh("trf", [(-60, 7.8, -.05), (60, 7.8, -.05), (60, 90, -.05), (-60, 90, -.05)], [(0, 1, 2, 3)], K.pbr("e_dry", (.46, .33, .12), .95, bump=.8, bscale=12, col2=(.30, .30, .09), cscale=.8), None)
    for x in (-3.6, -1.8, 0, 1.8, 3.6):
        S0.column((x, 7.2, 0), 3.4, .25, (0, 0, 0, .5, 0)[int((x + 3.6) / 1.8 + .5)])
    keylight(.75, (0, 3, .8))
    F_ = [Z.folk("mason", (0, 0, 0), 0, 1.05), Z.folk("curator", (0, 0, 0), 0, 1.05), Z.folk("expert1", (0, 0, 0), 0, 1.05)]
    S0.robe(F_[0], sash=mat("e_ssh", (.44, .13, .040), .9), wreath=True, beard=(.62, .56, .42))
    S0.robe(F_[1], (.80, .72, .52), sash=mat("e_sr", (.50, .075, .025), .9), wreath=True)
    S0.robe(F_[2], (.60, .42, .13), sash=mat("e_sg", (.10, .20, .070), .9), wreath=True)
    GL_ = Z.folk("lady", (0, 0, 0), 0, .62)
    ST = K.empty("sta", (0, 0, 0))
    hb(S0.STONE(2), ST, (0, 0, .16), (.24, .16, .16), bevel=.05)
    K.tube("stq", [(a * .19, -.170, .045 + c * .19) for a, c in S0.even(S0.SIGN["ask"], 24)], .014, TOM(), ST)
    ball(TOM(), ST, (0, -.168, .055), .017)
    RP = [K.tube("rop", [(0, 0, 0)] * 8, .016, mat("e_rop", (.46, .32, .13), .95, bump=.8, bscale=50), None) for _ in range(3)]
    z = S0.ziad()
    X0 = (1.05, 1.75, 2.45)

    def anim(t, lt, u):
        fall = ease(seg(u, .60, .68))
        pl = .05 * math.sin(7 * t) * (1 - fall)
        k = seg(u, .66, .98)
        gx = lerp(-2.7, -.42, ease(seg(u, .25, .58))) - 2.0 * ease(k)
        st = seg(u, .60, .66)
        ST.location = (lerp(0, gx + .02, st), lerp(2.9, 2.32, st), .62 * st)
        ST.rotation_euler = (0, .02 * math.sin(20 * t) * (1 - st), .1 * st)
        for i, f in enumerate(F_):
            f.R.location = (X0[i] + pl + .35 * fall, 2.95 + .18 * (i % 2), 0)
            f.R.rotation_euler = (0, .28 * (1 - fall) + pl - 1.15 * 0, -PI / 2 + .55)
            f.pose(t + i, look=(-.7, -.3), brow=-.9 + 1.8 * fall, wide=.2 + .9 * fall, lean=-.15 * (1 - fall), blink=(lt - .3 * i) % 2.6 if fall else .09 * (math.sin(5 * t) > .5) + 9 * (math.sin(5 * t) <= .5), a=(.10, -.52, .92 + pl), b=(-.10, -.52, .86 + pl))
            for q in [f.R]:
                q.rotation_euler.y = (.30 * (1 - fall) - .55 * fall)
            y = 2.80 + .12 * (i % 2)
            a = Vector((.25, 2.85, .22)) if not st else Vector((.55 + .3 * i, 2.8, .03))
            c = Vector((X0[i] - .42 + pl + .35 * fall, y, .92 - .5 * fall))
            A.pts(RP[i], [tuple(a.lerp(c, j / 7) - Vector((0, 0, .5 * fall * math.sin(PI * j / 7)))) for j in range(8)])
        GL_.R.location = (gx, 2.45, .05 * abs(math.sin(8 * t)) * (0 < seg(u, .25, .58) < 1 or k > 0))
        GL_.R.rotation_euler.z = lerp(.55, -.45, ease(seg(u, .62, .74)))
        GL_.pose(t, look=(.3, .1), brow=.6, wide=.5, a=(.30, -.40, .62 + .75 * st), b=(-.30, -.36, .72), blink=lt - 1.0)
        z.location = (-1.55, 4.1, 0)
        zi(T, t, z, (.42, -.36, 1.12, .3, .3), (-.40, -.36, 1.10 + .05 * math.sin(4 * t), -.3, .3), ease(seg(u, .05, .2)), yaw=.35, pitch=.10, brows=.6, tilt=-.06, blink=lt - .7)
        dolly(u, (1.0, -.95, 1.0), (-.65, -.80, 1.25), (.55, 3.0, .85), (.05, 3.0, .90), 21, (.05, -.05))
        return {}
    return anim
