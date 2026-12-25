"""FILM 41, scene 11: a fish on the grass.

Lines: 0 Z a rainy night without a moon... this is her hour! | 1 B and how does she get out of the well? shall I call a car? | 2 Z she walks over the wet grass! | 3 B a fish that walks on grass?! and the cow is looking! | 4 Z her skin breathes... as long as it is wet! | 5 B hurry! I am rusting in the rain! | 6 Z there is the river! and after it the sea! | 7 B farewell, well! put out the light after us! | 8 Z and before her now... more than five thousand kilometres!"""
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
    import eel as S0
    from eel import TOM, Eel, Leaf, hb, keylight
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(2, 2, "Wikipedia"), (8, 8, "Scientific Reports")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_hour)), dict(t0=w(1) - .3, f=live(s_taxi)), dict(t0=w(2) - .3, f=live(s_walk)), dict(t0=w(3) - .3, f=live(s_cow)),
            dict(t0=w(4) - .3, f=live(s_skin)), dict(t0=w(5) - .3, f=live(s_rust)), dict(t0=w(6) - .3, f=live(s_river)), dict(t0=w(7) - .3, f=live(s_farewell)),
            dict(t0=w(8) - .3, f=live(s_road))]


def _rain(k=1., tgt=(0, 3, 1.), houses=((-4.6, 9., .5, 0), (4.4, 10., -.45, 1), (-7.8, 14, .4, 2), (8., 15., -.5, 2)), blades=2800, h=.22):
    S0.green(.95 * k, "rai41", (.050, .100, .032), blades=blades, tgt=tgt, h=h)
    for x, y, r, c in houses:
        S0.cottage((x, y, 0), 1.25, r, c)
    keylight(.95 * k, tgt)
    return U.rain(620, seed=3)


def _lady(**k):
    e = Eel(**k)
    e.silver(1.)
    e.big = 1.7
    return e


def _shade(par=None, s=1., m=None, m2=None):
    """An umbrella: handle at the origin, the canopy .95 above."""
    E = K.empty("umb", (0, 0, 0), par)
    E.scale = (s,) * 3
    cyl(S0.WALN(0), E, (0, 0, .48), .014, .98)
    K.tube("umh", [(0, 0, 0), (0, 0, -.06), (.04, 0, -.10), (.08, 0, -.06)], .016, S0.WALN(1), E)
    n, w = 49, 9
    v = [(.62 * j / (w - 1) * math.cos(2 * PI * i / (n - 1)), .62 * j / (w - 1) * math.sin(2 * PI * i / (n - 1)), 1.0 - .30 * (j / (w - 1)) ** 1.9 + .02 * abs(math.sin(4 * 2 * PI * i / (n - 1))) * j / (w - 1)) for j in range(w) for i in range(n)]
    for k in range(8):
        i0 = 6 * k
        K.mesh("umc", [v[j * n + i0 + i] for j in range(w) for i in range(7)], OK.grid(7, w), (m or TOM()) if k % 2 else (m2 or U.SAFF()), E)
    ball(O.BRASS(), E, (0, 0, 1.03), .022)
    return E


def s_hour(S, T):
    """Rain over the village; from the well rises first an umbrella, then a straw bonnet, then two huge eyes that look left and right; a little trunk stands on the rim."""
    rn = _rain(1.)
    wl = S0.Well((.15, 3.2, 0))
    e, z = _lady(r=.085), S0.ziad()
    UM = _shade(None, .95)
    TK, LI = S0.trunk(None, (.62, 2.72, .75), .55)
    TK.rotation_euler.z = -.4
    LT = K.light("POINT", (-.65, 2.5, 1.7), 30, (1, .62, .24), .10)
    LT.visible_glossy = False
    K.light("AREA", (.2, 1.2, 2.6), 26, (1, .78, .46), .8, (.15, 3.1, 1.2)).visible_glossy = False
    UZ = _shade(None, 1.05, U.SAFF(), S0.CREAM())

    def anim(t, lt, u):
        rn(t)
        wl.set(.0, -.4, 0)
        k = ease(seg(u, .06, .50))
        zt = lerp(.35, 1.62, k) + .015 * math.sin(2.4 * t)
        lk = .8 * math.sin(2.4 * max(0, lt - 1.6)) * seg(u, .5, .56)
        e.put(S0.even([(.05, 3.02, zt), (.08, 3.10, zt - .32), (.17, 3.16, zt - .8), (.12, 3.2, zt - 1.5), (.15, 3.2, zt - 2.4)]), t, look=(lk, .1), wide=.7, yaw=.5 * lk, blink=lt - 2.4, brow=.6)
        UM.location, UM.rotation_euler = (.24, 3.12, zt - .15), (0, .12 * math.sin(1.5 * t), 0)
        TK.location.z = .75 + .06 * abs(math.sin(9 * lt)) * (u > .7) * (u < .8)
        z.location = (-1.45, 2.95, 0)
        zi(T, t, z, (.26, -.38, 1.10, .1, .3), (-.40, -.34, 1.12, -.3, .3), 1, yaw=.45, brows=.5, blink=lt - .9)
        UZ.location, UZ.rotation_euler = (-1.19, 2.56, 1.12), (0, .08, 0)
        dolly(u, (-.75, -.75, 1.05), (.35, -.55, 1.50), (-.10, 3.2, 1.30), (.0, 3.2, 1.42), 22, (-.05, .05))
        return {}
    return anim


def s_taxi(S, T):
    """Burghi whistles on two claws and waves: out of the wet dark comes a taxi: a snail as large as a cow with a lamp on its shell and a chequered band; it brakes, for a whole second."""
    rn = _rain(1.05, houses=((-5.2, 9., .5, 0), (5.4, 10., -.45, 1), (-1., 15, .1, 2)))
    SN = K.empty("snl", (0, 0, 0))
    sk = K.pbr("e_snk", (.50, .36, .14), .35, coat=.8, bump=.6, bscale=22, col2=(.36, .24, .08), cscale=2.)
    n, m = 34, 14
    v = []
    for i in range(n):
        q = i / (n - 1)
        w_ = .30 * math.sin(PI * min(1, .12 + q * .95)) ** .6
        h = .24 * math.sin(PI * min(.97, .10 + .85 * q)) ** .7 + .02
        for j in range(m):
            a = PI * j / (m - 1)
            v.append((-1.05 + 1.95 * q, w_ * math.cos(a), h * math.sin(a)))
    BD = K.mesh("snb", v, OK.grid(m, n), sk, SN)                                       # noqa: F841
    NK = K.empty("snn", (.80, 0, .12), SN)
    K.tube("snk", [(-.25, 0, -.02), (.0, 0, .12), (.12, 0, .38), (.14, 0, .62)], .16, sk, NK, [1.2, 1.1, .95, .85])
    ball(sk, NK, (.17, -.02, .70), (.20, .17, .16))
    EY = []
    for s in (-1, 1):
        K.tube("sns", [(.18, s * .07, .80), (.24, s * .11, 1.0), (.26, s * .14, 1.16)], .028, sk, NK)
        ball(S0.CREAM(), NK, (.27, s * .145, 1.20), .082)
        EY.append(ball(S0.INK(), NK, (.30, s * .145 - .062, 1.20), .034))
    K.tube("snm", [(.335, -.10, .66), (.37, -.04, .63), (.37, .04, .63)], .010, S0.INK(), NK)
    sh = K.pbr("e_shs", (.62, .36, .10), .4, coat=.8, bump=.4, bscale=9, col2=(.36, .13, .035), cscale=1.5)
    p = []
    for i in range(90):
        a = 5.4 * PI * i / 89
        r_ = .62 * (1 - i / 89) ** .9 + .02
        p.append((-.18 + r_ * math.cos(a - .5) * .93, 0, .82 + r_ * math.sin(a - .5)))
    K.tube("shl", p, .30, sh, SN, [max(.08, (1 - i / 89) ** .75 * 1.05) for i in range(90)])
    for i in range(16):
        a = PI * i / 15
        hb(S0.INK() if i % 2 else S0.CREAM(), SN, (-.18 + .70 * math.cos(a) * 1.0, -.285, .84 + .70 * math.sin(a) * 1.0), (.062, .012, .045), (0, -a + PI / 2, 0), .004)
    LP = K.empty("txl", (-.16, 0, 1.78), SN)
    hb(glow("e_txl", (1, .66, .20), 2.2), LP, (0, 0, 0), (.24, .10, .09), bevel=.03)
    hb(S0.INK(), LP, (0, 0, -.10), (.27, .12, .02), bevel=.008)
    for s in (-1, 1):
        ball(glow("e_hdl", (1, .80, .42), 3.), SN, (.93, s * .16, .20), .055)
    BMH = ball(K.beam_mat("e_hdb", (1, .78, .40), .35), SN, (2.0, -.05, .16), (1.1, .34, .20))      # noqa: F841
    b, z = S0.burghi(), S0.ziad()
    TR = [ball(K.pbr("e_slm", (.50, .56, .34), .05, coat=1., alpha=.55), None, (0, 0, -5), (.16, .10, .012)) for _ in range(20)]

    def anim(t, lt, u):
        rn(t)
        k = seg(u, .16, .78)
        x = lerp(-4.0, .35, 1 - (1 - k) ** 1.5)
        st = .05 * math.sin(6 * t) * (0 < k < 1)
        sq = math.sin(PI * seg(u, .76, .90))
        SN.location, SN.rotation_euler = (x, 3.55, 0), (0, .06 * sq, -.28)
        SN.scale = (1.05 + st - .08 * sq, 1.05, 1.05 - st * .5 + .05 * sq)
        NK.rotation_euler = (0, .10 * math.sin(3 * t) + .22 * sq, 0)
        for i, o in enumerate(EY):
            o.location.x = .30 + .012 * math.sin(2 * t)
        for i, o in enumerate(TR):
            tx = -4.6 + .28 * i
            o.location = (tx, 3.75 - .28 * (tx - x) * .28, .012) if tx < x - .8 else (0, 0, -5)
        wv = math.sin(10 * t)
        bu(T, t, lt, b, 1.62, 2.62, -.55, z=0, look=(-.7, .1), wide=.7 + .5 * (u > .4), brow=.8, tilt=.08 * math.sin(3 * t), arms=(1.55 + .2 * wv, 1.45), blink=lt - 1.2)
        z.location = (2.35, 3.45, 0)
        zi(T, t, z, (.24, -.36, 1.02, .1, .2), (-.16, -.42, 1.40, -.1, .5), ease(seg(u, .45, .6)), yaw=-.5, brows=.9, tilt=.10, blink=lt - .8)
        dolly(u, (.65, -.85, 1.05), (-.35, -.65, 1.40), (.30, 3.3, 1.08), (.15, 3.3, 1.12), 21, (.05, -.05))
        return {}
    return anim


def s_walk(S, T):
    """Down in the grass: blades as tall as trees, drops as large as lamps; between them the silver lady winds towards us, bonnet askew, the trunk on her back on a strap; a beetle steps aside and lifts its hat."""
    P.air("rai41", 1., (0, 3.4, .8))
    a, c = np.meshgrid(np.linspace(-14, 14, 80), np.linspace(-3, 30, 80))
    K.mesh("trf", np.stack([a, c, .05 * np.sin(1.3 * a) * np.sin(1.1 * c)], -1).reshape(-1, 3), OK.grid(80, 80), K.pbr("e_mdl", (.085, .070, .030), .35, coat=.8, bump=.8, bscale=16, col2=(.050, .085, .030), cscale=.8), None)
    r = random.Random(7)
    gm = [K.pbr("e_bl%d" % i, c_, .35, coat=.7, sss=.15, bump=.2, bscale=20) for i, c_ in enumerate(((.10, .26, .045), (.14, .32, .06), (.075, .20, .045)))]
    DR = K.pbr("e_drp", (.7, .85, .6), .02, coat=1., alpha=.35)
    BL = []
    for i in range(74):
        x, y = r.uniform(-4.6, 4.6), r.uniform(1.7, 9.5)
        if abs(x - .5 * math.sin(1.1 * y)) < .62 and y < 7:
            continue
        h, b_, w = r.uniform(1.5, 3.4), r.uniform(-.9, .9), r.uniform(.05, .10)
        o = K.tube("bld", [(x, y, 0)] * 8, w, gm[i % 3], None, [1, 1, .95, .85, .7, .5, .3, .06])
        o.scale.y = 1
        d = ball(DR, None, (0, 0, 0), .06)
        BL.append((o, d, x, y, h, b_, r.uniform(0, 6)))
    rn = U.rain(260, ((-5, 5), (.6, 9), (0, 6)), 4, .25)
    e = _lady(r=.15, n=90)
    TK, LI = S0.trunk(None, (0, 0, 0), .62)
    BT = K.empty("btl", (1.15, 2.35, 0))
    ball(mat("e_btl", (.060, .13, .050), .15, coat=1.), BT, (0, 0, .13), (.17, .13, .12))
    ball(S0.INK(), BT, (-.17, -.02, .13), (.07, .07, .065))
    for s in (-1, 1):
        ball(S0.CREAM(), BT, (-.215, s * .035 - .02, .16), .022)
        for j in range(3):
            K.tube("bll", [(-.08 + .08 * j, s * .10, .10), (-.10 + .10 * j, s * .20, .10), (-.12 + .12 * j, s * .23, 0)], .010, S0.INK(), BT)
    HT = K.empty("bht", (0, 0, 0))
    cyl(S0.INK(), HT, (0, 0, 0), .075, .010)
    cyl(S0.INK(), HT, (0, 0, .05), .045, .10)
    ring(TOM(), HT, (0, 0, .015), .047, .006)
    keylight(1.1, (0, 3, .8))
    K.light("AREA", (0, 6.5, 3.), 60, (.80, 1, .60), 1.5, (0, 3, .5)).visible_glossy = False

    def anim(t, lt, u):
        rn(t)
        s0 = lerp(5.6, 2.05, u)
        ys = s0 + np.linspace(0, 3.6, 90)
        xs = .42 * np.sin(2.3 * ys + 1.2)
        zs = .15 + .03 * np.sin(4 * ys)
        up = np.clip(1 - np.linspace(0, 1, 90) / .20, 0, 1) ** 1.4
        e.put(np.stack([xs + .12 * math.sin(2 * t) * up, ys - .15 * up, zs + .62 * up], 1), t, look=(.2 * math.sin(2 * t), -.1), wide=.5, yaw=.25 * math.sin(2 * t), tilt=.10 * math.sin(3 * t), blink=lt - 1.3, brow=.7, smile=1.2)
        i = 38
        TK.location = (float(xs[i]), float(ys[i]), float(zs[i]) + .14)
        TK.rotation_euler = (.06 * math.sin(6 * t), .10 * math.sin(5 * t), math.atan2(float(ys[i - 3] - ys[i + 3]), float(xs[i - 3] - xs[i + 3])) + PI / 2)
        for o, d, x, y, h, b_, ph in BL:
            sw = b_ + .10 * math.sin(1.7 * t + ph)
            A.pts(o, [(x + sw * (j / 7) ** 2, y + .1 * (j / 7) ** 2, h * (j / 7) * (1 - .12 * abs(b_) * (j / 7) ** 2)) for j in range(8)])
            q = (.23 * t + ph) % 1
            f = min(1, q / .8)
            j = 7 * (.35 + .6 * f)
            d.location = (x + sw * (j / 7) ** 2, y - .07 + .1 * (j / 7) ** 2, h * (j / 7) * (1 - .12 * abs(b_) * (j / 7) ** 2) - (4 * (q - .8)) ** 2 * 3 * (q > .8))
            d.scale = (.045, .045, .060 + .03 * (q > .8))
        k = ease(seg(u, .35, .6))
        BT.location = (1.02 + .28 * k, 2.25, 0)
        BT.rotation_euler = (0, -.10 * k, -.15 + .04 * math.sin(20 * t) * (0 < k < 1))
        HT.location = (BT.location.x - .17, 2.22, .20 + .20 * math.sin(PI * seg(u, .55, .9)))
        HT.rotation_euler = (0, -.4 * math.sin(PI * seg(u, .55, .9)), 0)
        dolly(u, (-.50, -.30, .62), (.35, -.20, .95), (.0, 3.2, .72), (.05, 3.0, .70), 24, (-.06, .05))
        return {}
    return anim


def s_cow(S, T):
    """The cow stands under a tree and chews; under her nose passes a hat, a trunk, a tail; her jaw stops, her eyes follow, her head turns, she looks at us; the bell rings once."""
    rn = _rain(1.05, houses=((-5.6, 10., .5, 0), (6.0, 11., -.45, 1)))
    CE, CH, CJ, CP_ = L.cow((.62, 4.0, 0), -.42, 1.28)
    K.tube("trk", [(2.45, 5.2, 0), (2.4, 5.2, 1.4), (2.2, 5.2, 2.6), (2.5, 5.3, 4.2)], .24, K.pbr("e_brk", (.17, .10, .045), .95, bump=1., bscale=12, col2=(.10, .06, .03), cscale=4), None, [1.3, 1, .9, .7])
    r = random.Random(3)
    for i in range(46):
        ball(mat("e_lv%d" % (i % 3), ((.06, .15, .035), (.09, .20, .045), (.045, .11, .030))[i % 3], .8, bump=.9, bscale=9), None, (2.2 + r.uniform(-1.7, 1.5), 5.4 + r.uniform(-.8, .8), 3.5 + r.uniform(-.6, 1.2)), r.uniform(.35, .65))
    e = _lady(r=.095)
    TK, LI = S0.trunk(None, (0, 0, 0), .50)
    b, z = S0.burghi(), S0.ziad()
    P0 = [o.location.x for o in CP_]
    GR_ = [K.tube("gsm", [(.03 * i, -.10, .0), (.05 * i, -.20, -.06 + .02 * i), (.07 * i, -.26, -.14)], .008, mat("e_gsm", (.14, .30, .05), .7), CJ) for i in (-1, 0, 1, 2)]      # noqa: F841

    def anim(t, lt, u):
        rn(t)
        x0 = lerp(-1.35, 1.75, ease(seg(u, .02, .92)))
        s = np.linspace(0, 2.7, 90)
        xs = x0 - s
        ys = 2.72 + .13 * np.sin(3.6 * s - 5 * t)
        up = np.clip(1 - s / .55, 0, 1) ** 1.4
        e.put(np.stack([xs, ys, .095 + .52 * up], 1), t, look=(.4 + .3 * math.sin(3 * t), .2), wide=.6, yaw=.7, blink=lt - 1.0, brow=.8, smile=1.3)
        i = 34
        TK.location = (float(xs[i]), float(ys[i]), .19)
        TK.rotation_euler = (.05 * math.sin(6 * t), .08 * math.sin(5 * t), .3 * math.cos(3.6 * float(s[i]) - 5 * t))
        lk = max(-1, min(1, (x0 - .5 - .3) / 1.4))
        st = seg(u, .28, .32)
        CJ.location.x = .035 * math.sin(8 * t) * (1 - st)
        CJ.location.z = -.12 + .025 * math.cos(8 * t) * (1 - st) - .05 * st
        us = ease(seg(u, .80, .88))
        CH.rotation_euler = (.20 * (1 - us), 0, .55 * lk * (1 - us) + .28 * us)
        for o, p in zip(CP_, P0):
            o.location.x = p + .030 * lk * (1 - us)
        bu(T, t, lt, b, -1.62, 2.95, .55, z=0, look=(.6, -.2 + .3 * us), wide=1.0, brow=1., tilt=.08 * math.sin(3 * t), arms=(1.2, 1.35), blink=lt - 1.3)
        z.location = (2.10, 3.2, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.12, -.44, 1.42, -.05, .6), ease(seg(u, .35, .5)), yaw=-.45, brows=.7, tilt=.10, blink=lt - .8)
        dolly(u, (-.65, -.75, 1.0), (.35, -.55, 1.40), (.05, 3.2, .95), (.20, 3.3, 1.05), 22, (-.05, .05))
        return {}
    return anim


def s_skin(S, T):
    """On her back: a silver hillside with round pores like little mouths; every drop that lands makes one open, breathe in golden sparks and sigh; Burghi in a rain hat, small as a mite, holds a lantern over one."""
    P.air("rai41", .95, (0, 3.4, .8))
    n, m = 110, 90
    a, c = np.meshgrid(np.linspace(-1.25, 1.25, n), np.linspace(-3, 13, m))
    R_ = 6.
    X_ = np.stack([R_ * np.sin(a) * 1.15, c, -R_ + .10 + R_ * np.cos(a) + .05 * np.sin(2 * c)], -1)
    K.mesh("skn", X_.reshape(-1, 3), OK.grid(n, m), K.pbr("e_slk", (.46, .44, .30), .22, coat=1., bump=.35, bscale=30, col2=(.24, .22, .075), cscale=.7, metal=.35), None)

    def hz(x, y):
        s = max(-.95, min(.95, x / (1.15 * R_)))
        return -R_ + .10 + R_ * math.sqrt(1 - s * s) + .05 * math.sin(2 * y)
    r = random.Random(2)
    PO = []
    lip = mat("e_lip", (.52, .36, .12), .3, coat=.9)
    dk = mat("e_poi", (.045, .050, .018), .9)
    P_ = [(-1.75, 2.9), (-.55, 3.5), (.62, 2.75), (1.75, 3.6), (-1.1, 4.7), (.3, 4.9), (2.6, 5.0), (-2.8, 4.4), (-.2, 6.4), (1.6, 6.3), (-2.0, 6.6), (3.4, 6.8)]
    for i, (x, y) in enumerate(P_):
        E = K.empty("por", (x, y, hz(x, y) + .01))
        E.rotation_euler.y = x / (1.15 * R_)
        rg = ring(lip, E, (0, 0, .015), .20, .050)
        d = cyl(dk, E, (0, 0, .012), .18, .02, (0, 0, 0), 40)
        g = ball(glow("e_pog", (1, .62, .20), 1.1), E, (0, 0, .0), (.12, .12, .02))
        PO.append((E, rg, d, g, r.uniform(0, 1), x, y))
    DP = [ball(K.pbr("e_drp", (.7, .85, .6), .02, coat=1., alpha=.4), None, (0, 0, -9), .10) for _ in PO]
    N = 220
    MT = W.Dots(N, (1, .74, .28), 1.8, "e_oxy")
    q = np.random.default_rng(4).random((N, 5))
    b, z = S0.burghi(hat=False), S0.ziad()
    H_ = bpy.data.objects["b_head"]
    V.lathe("swh", [(0, .20), (.20, .16), (.27, .02), (.30, 0), (.48, -.07), (.48, -.055), (.30, .015)], U.SAFF(), H_, n=60).location = (0, .03, .355)
    LN = K.empty("lnt", (0, 0, 0))
    cyl(O.BRASS(), LN, (0, 0, -.10), .075, .04)
    cyl(glow("e_lnf", (1, .60, .20), 4.), LN, (0, 0, 0), .050, .15)
    cyl(O.BRASS(), LN, (0, 0, .10), .07, .04)
    ring(O.BRASS(), LN, (0, 0, .16), .05, .008, (PI / 2, 0, 0))
    K.light("POINT", (-.25, 2.35, 1.1), 24, (1, .62, .24), .08).visible_glossy = False
    rn = U.rain(200, ((-5, 5), (1.2, 9), (0, 6)), 4, .25)
    keylight(1., (0, 3.4, .8))

    def anim(t, lt, u):
        rn(t)
        per = 2.1
        op = []
        for i, ((E, rg, d, g, ph, x, y), dr) in enumerate(zip(PO, DP)):
            c_ = ((t / per) + ph) % 1
            z0 = hz(x, y)
            dr.location = (x, y, z0 + .10 + 4.5 * (1 - c_ / .25)) if c_ < .25 else (0, 0, -9)
            dr.scale = (.075, .075, .115)
            k = math.sin(PI * seg(c_, .25, .85)) ** .7
            op.append(k)
            s = .55 + .55 * k
            E.scale = (s, s, 1 + .8 * k)
            d.scale = (1, 1, 1)
            g.scale = (.12 * k + .001, .12 * k + .001, .02)
        X = np.zeros((N, 3)) - 50.
        for i in range(N):
            j = i % len(PO)
            E, rg, d, g, ph, x, y = PO[j]
            f = (q[i, 0] + .55 * t) % 1
            a_ = 2 * PI * q[i, 1] + 2.4 * f
            rr = (1 - f) ** 1.2 * (.65 + .5 * q[i, 2])
            if op[j] > .25:
                X[i] = (x + rr * math.cos(a_), y + rr * math.sin(a_) * .8, hz(x, y) + .04 + 1.1 * (1 - f) * q[i, 3])
        MT.set(X, .012 + .014 * q[:, 4])
        bu(T, t, lt, b, -.02 - .0, 3.05, .50, z=hz(0, 3.05) + .0, look=(.6, -.6), wide=.9, brow=.9, tilt=.10, nod=.14, arms=(.7, 1.3), blink=lt - 1.2)
        LN.location, LN.rotation_euler = (.60, 2.60, hz(.6, 2.6) + 1.02 + .02 * math.sin(3 * t)), (0, .12 * math.sin(2.4 * t), 0)
        z.location = (-1.30, 3.7, hz(-1.3, 3.7) - .01)
        zi(T, t, z, (.44, -.34, 1.14, .3, .3), (-.24, -.36, 1.02, -.2, .2), ease(seg(u, .08, .25)), yaw=.35, pitch=.12, brows=.6, blink=lt - .8)
        dolly(u, (.55, -.40, 1.15), (-.40, -.20, 1.55), (.05, 3.5, .62), (.0, 3.6, .62), 22, (.05, -.05))
        return {}
    return anim


def s_rust(S, T):
    """Burghi's belly gets orange spots that grow by the second; every step squeaks; he runs in place under a mushroom that is too small, holds an oil can to his own shoulder; the oil runs out."""
    rn = _rain(1.1)
    b, z, e = S0.burghi(), S0.ziad(), _lady(r=.085)
    B_ = b
    rs = mat("e_rst", (.42, .150, .030), .95, bump=1.2, bscale=45)
    r = random.Random(6)
    H_ = bpy.data.objects["b_head"]
    SPT = []
    for i in range(16):
        a, h = r.uniform(-1.25, 1.25), r.uniform(-.12, .16)
        w_ = math.sqrt(max(.02, 1 - (h / .27) ** 2))
        o = ball(rs, B_, (.262 * w_ * math.sin(a), -.252 * w_ * math.cos(a), .575 + h), .05)
        SPT.append((o, r.uniform(.035, .075), r.random() * .5, (a, h)))
    for i in range(9):
        a, h = r.uniform(-1.35, 1.35), r.choice((-.10, -.06, .20, .24))
        w_ = math.sqrt(max(.02, 1 - ((h - .05) / .30) ** 2))
        o = ball(rs, H_, (.335 * w_ * math.sin(a), -.285 * w_ * math.cos(a), .06 + h), .04)
        SPT.append((o, r.uniform(.025, .05), .2 + r.random() * .5, (a, h)))
    MU = K.empty("msh", (-.75, 3.3, 0))
    V.lathe("mst", [(.10, 0), (.075, .5), (.07, 1.0)], S0.CREAM(), MU, n=40)
    V.lathe("mcp", [(.02, 1.02), (.34, .98), (.40, 1.04), (.34, 1.22), (.18, 1.36), (0, 1.40)], TOM(), MU, n=60)
    for i in range(9):
        a = 2.4 * i
        q = .10 + .024 * i
        ball(S0.CREAM(), MU, (q * math.cos(a), q * math.sin(a), 1.375 - 1.15 * q * q * 1.1), (.032, .032, .014))
    OC = K.empty("ocn", (0, 0, 0))
    V.lathe("ocn", [(0, 0), (.085, 0), (.085, .09), (.03, .16), (.018, .30), (.012, .30), (0, .30)], O.BRASS(), OC, n=40)
    DR = [ball(K.pbr("e_oil", (.34, .20, .040), .08, coat=1.), None, (0, 0, -5), .018) for _ in range(8)]
    UZ = _shade(None, 1.05, U.SAFF(), S0.CREAM())

    def anim(t, lt, u):
        rn(t)
        for o, s, d, (a, h) in SPT:
            k = ease(seg(u, .05 + d, .35 + d))
            o.scale = (s * k + .0005, .012 * k + .0005, s * .85 * k + .0005)
            o.rotation_euler = (0, 0, a)
        jk = math.floor(7 * t) / 7
        x = -.10 + .35 * math.sin(2.6 * jk)
        bu(T, t, lt, b, x, 2.75, .35 * math.sin(4 * jk), z=.05 * abs(math.sin(11 * t)), look=(.4, .4), wide=1.1, brow=1.1, tilt=.14 * math.sin(5 * jk), arms=(1.5, 1.35), blink=lt - 1.0)
        MU.rotation_euler = (0, .05 * math.sin(3 * t), 0)
        OC.location, OC.rotation_euler = (x - .55, 2.45, 1.32 + .02 * math.sin(20 * t)), (0, 2.3, 0)
        for i, o in enumerate(DR):
            q = (1.4 * t + i / 8) % 1
            o.location = (x - .33 + .05 * q, 2.42, 1.10 - .55 * q * q) if u < .7 else (0, 0, -5)
        z.location = (1.42, 3.2, 0)
        zi(T, t, z, (.24, -.38, 1.10, .1, .3), (-.42, -.38, 1.18, -.3, .3), 1, yaw=-.45, brows=.6, tilt=.08, blink=lt - .8)
        UZ.location, UZ.rotation_euler = (1.66, 2.82, 1.12), (0, -.05, 0)
        s = np.linspace(0, 2.4, 90)
        x0 = lerp(-1.9, -2.6, u) if False else lerp(.65, 1.15, u)
        up = np.clip(1 - s / .5, 0, 1) ** 1.4
        e.put(np.stack([x0 - s, 2.15 + .11 * np.sin(4 * s - 6 * t), .085 + .38 * up], 1), t, look=(-.5, .4), wide=.5, yaw=.35, tilt=.10, blink=lt - 1.6, brow=.8)
        dolly(u, (.60, -.75, 1.05), (-.40, -.55, 1.40), (.10, 3.0, .98), (.10, 3.0, 1.02), 22, (.05, -.05))
        return {}
    return anim


def s_river(S, T):
    """Over the crest of the hill: a silver river winds through the whole land down to a bright strip of sea; at the crest three figures in the rain, the lady stands upright like an arrow."""
    P.air("rai41", 1.1, (0, 5, 1))
    a, c = np.meshgrid(np.linspace(-30, 30, 170), np.linspace(0, 1, 170) ** 1.4 * 62 - 1.)
    rv = 3.2 * np.sin(.17 * c + .4) * np.clip(c / 18, .25, 1) + 1.2 * np.sin(.41 * c)
    w = .55 + .055 * c
    d = np.abs(a - rv)
    H = np.where(c < 5.2, .0, -2.6 * np.clip((c - 5.2) / 6, 0, 1) ** 2 * (3 - 2 * np.clip((c - 5.2) / 6, 0, 1)))
    H = H + .55 * np.sin(.35 * a + .2 * c) * np.clip((c - 8) / 10, 0, 1) * np.clip((d - w) / 2.5, 0, 1) - .30 * np.clip(1.15 - d / w, 0, 1) * (c > 7)
    K.mesh("lnd", np.stack([a, c, H], -1).reshape(-1, 3), OK.grid(170, 170), K.pbr("e_lnd", (.060, .115, .034), .95, bump=.8, bscale=12, col2=(.11, .16, .045), cscale=.35), None)
    cs = np.linspace(7.4, 61, 200)
    rs_ = 3.2 * np.sin(.17 * cs + .4) * np.clip(cs / 18, .25, 1) + 1.2 * np.sin(.41 * cs)
    ws = .52 + .053 * cs
    hz_ = np.interp(cs, c[:, 0], np.where(c[:, 0] < 5.2, 0, -2.6 * np.clip((c[:, 0] - 5.2) / 6, 0, 1) ** 2 * (3 - 2 * np.clip((c[:, 0] - 5.2) / 6, 0, 1)))) - .16
    RV = np.stack([np.stack([rs_ - ws, cs, hz_], 1), np.stack([rs_ + ws, cs, hz_], 1)], 1).reshape(-1, 3)
    K.mesh("riv", RV, OK.grid(2, 200), K.pbr("e_riv", (.42, .50, .34), .12, coat=1., emit=(.60, .66, .40), es=.16, metal=.3), None)
    K.mesh("sst", [(-70, 61, -3.), (70, 61, -3.), (70, 61, .1), (-70, 61, .1)], [(0, 1, 2, 3)], glow("e_sst", (.60, .58, .34), .38), None)
    r = random.Random(5)
    for i in range(26):
        y = r.uniform(13, 44)
        x = r.uniform(-18, 18)
        rx = 3.2 * math.sin(.17 * y + .4) * min(1, max(.25, y / 18)) + 1.2 * math.sin(.41 * y)
        if abs(x - rx) > 1.6 + .06 * y:
            S0.cottage((x, y, -2.6), .55, r.uniform(-.5, .5), i % 3)
    S0.grass(1500, ((-5, 5), (1.2, 5.2)), .20, 1, (.10, .18, .055))
    e, b, z = _lady(r=.09), S0.burghi(), S0.ziad()
    UZ = _shade(None, 1.05, U.SAFF(), S0.CREAM())
    rn = U.rain(520, ((-7, 7), (1, 18), (-2, 8)), 3)
    keylight(1., (0, 3.6, 1.1))
    TK, LI = S0.trunk(None, (.62, 3.15, 0), .6)
    TK.rotation_euler.z = -.3

    def anim(t, lt, u):
        rn(t)
        k = ease(seg(u, .06, .30))
        e.put(S0.even([(.12 + .05 * math.sin(2 * t), 3.35, lerp(.6, 1.45, k)), (.14, 3.45, lerp(.45, 1.1, k)), (.16, 3.55, .55), (.10, 3.5, .11), (-.3, 3.3, .09), (-.1, 3.0, .09), (.35, 2.95, .09)]), t, look=(.05, .5), wide=.8, yaw=lerp(.2, 2.55, ease(seg(u, .42, .58))), blink=lt - 1.0, brow=.9, smile=1.6)
        bu(T, t, lt, b, -1.08, 3.05, lerp(.35, 2.75, ease(seg(u, .36, .52))), z=.05 * abs(math.sin(8 * t)) * (u > .5), look=(.4, .2), wide=.9, brow=.9, tilt=.06 * math.sin(3 * t), arms=(1.4, 1.45 + .1 * math.sin(8 * t)), blink=lt - 1.3)
        z.location = (1.38, 3.35, 0)
        zi(T, t, z, (.24, -.38, 1.10, .1, .3), (-.50, -.10, 1.30, -.5, .5), ease(seg(u, .04, .2)), yaw=-.35, brows=.8, blink=lt - .8)
        UZ.location = (1.62, 2.97, 1.12)
        dolly(u, (-.35, -1.6, 1.45), (.25, -1.0, 2.25), (.05, 5, .85), (.05, 6, .72), 23, (-.05, .05))
        return {}
    return anim


def s_farewell(S, T):
    """Back at the well for one last look: a lantern hangs under its roof; Burghi waves a handkerchief as large as a sheet; the bucket nods; a tiny frog hand comes over the rim, turns the lantern's key: dark; two frog eyes blink."""
    rn = _rain(1.)
    wl = S0.Well((.55, 3.6, 0))
    LN = K.empty("lnt", (.55, 3.35, 1.62))
    cyl(O.BRASS(), LN, (0, 0, -.12), .10, .05)
    LF = glow("e_lnw", (1, .60, .20), 4.)
    cyl(LF, LN, (0, 0, 0), .065, .20)
    cyl(O.BRASS(), LN, (0, 0, .13), .095, .05)
    ring(O.BRASS(), LN, (0, 0, .21), .06, .009, (PI / 2, 0, 0))
    LT = K.light("POINT", (.55, 3.0, 1.62), 60, (1, .62, .24), .10)
    LT.visible_glossy = False
    FG = K.empty("frg", (0, 0, 0))
    fm = K.pbr("e_frg2", (.16, .26, .050), .3, coat=1., bump=.4, bscale=30)
    ball(fm, FG, (0, 0, 0), (.15, .12, .10))
    for s in (-1, 1):
        ball(fm, FG, (s * .075, -.03, .095), .052)
        ball(glow("e_fre", (1, .74, .24), 1.6), FG, (s * .075, -.070, .100), (.036, .018, .036))
        ball(S0.INK(), FG, (s * .075, -.086, .100), (.024, .010, .012))
    AR_ = K.tube("fra", [(0, 0, 0)] * 6, .022, fm, None, [1.1, 1, .9, .8, .8, .9])
    HN = ball(fm, None, (0, 0, 0), .035)
    b, e = S0.burghi(), _lady(r=.085)
    HK = K.mesh("hkc", [(0, 0, 0)] * 196, OK.grid(14, 14), S0.CREAM(), None)
    z = S0.ziad()

    def anim(t, lt, u):
        rn(t)
        off = seg(u, .74, .76)
        wl.set(0, .88, .3 * math.sin(2 * t))
        LN.rotation_euler = (0, .10 * math.sin(2.2 * t), 0)
        OK.ES(LF, 4. * (1 - off) + .02)
        LT.data.energy = 60 * (1 - off)
        up = ease(seg(u, .46, .56))
        FG.location = (.42, 3.22, lerp(.45, .86, up))
        FG.scale = (1.15, 1.15, 1.15)
        r_ = ease(seg(u, .60, .72)) - ease(seg(u, .80, .90))
        a0, a1 = Vector((.50, 3.18, FG.location.z + .02)), Vector((.55, 3.20, 1.46))
        hd = a0.lerp(a1, r_)
        A.pts(AR_, [tuple(a0.lerp(hd, j / 5) + Vector((.06 * math.sin(PI * j / 5) * r_, 0, 0))) for j in range(6)])
        HN.location = hd
        for o in FG.children:
            if abs(o.location.y + .070) < .02 and abs(o.location.z - .1) < .01:
                o.scale.z = .036 * (0.1 if .92 < u < .95 else 1)
        wv = math.sin(7 * t)
        bu(T, t, lt, b, -.95, 2.75, .65, z=0, look=(.6, .2), wide=.6, brow=1.2, tilt=.10 * math.sin(2 * t), arms=(1.0, 1.55 + .14 * wv), blink=lt - 1.2)
        hx = Vector((-.45 + .10 * wv, 2.35, 1.62))
        HP = []
        for j in range(14):
            for i in range(14):
                s, d = i / 13, j / 13
                HP.append((hx.x + .62 * s + .05 * math.sin(6 * s - 8 * t), hx.y - .04 * math.sin(9 * s - 9 * t) - .05 * s, hx.z + .24 * (.5 - d) - .22 * s * s + .07 * wv * s + .03 * math.sin(7 * s - 9 * t)))
        A.put(HK, np.array(HP))
        s = np.linspace(0, 2.2, 90)
        upx = np.clip(1 - s / .6, 0, 1) ** 1.4
        e.put(np.stack([-2.05 - .0 * s + .9 * s * .8, 2.35 + .10 * np.sin(4 * s - 4 * t) + .35 * s * .3, .085 + .55 * upx], 1), t, look=(.7, .3), wide=.3, lids=.1, yaw=.75, blink=lt - 1.5, brow=1., smile=.9)
        z.location = (1.95, 3.5, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.36, -.34, 1.40 + .08 * math.sin(5 * t), -.3, .6), 1, yaw=-.45, brows=.6, tilt=.08, blink=lt - .8)
        dolly(u, (-.60, -.75, 1.15), (.40, -.35, 1.45), (.05, 3.2, 1.08), (.25, 3.3, 1.15), 22, (-.05, .05))
        return {}
    return anim


def s_road(S, T):
    """The mouth of the river: she slips into the sea, and before her under water a road of lamps runs down and on and on to a point; over it, on the horizon, stands 5000 in brass, small, very far away."""
    S0.under(1.0, tgt=(0, 6, 1.2), y=60.)
    bpy.data.objects["bck"].scale = (6, 1, 5)
    a, c = np.meshgrid(np.linspace(-26, 26, 90), np.linspace(0, 1, 110) ** 1.5 * 58 - 2)
    K.mesh("sbd", np.stack([a, c, .5 * np.sin(.5 * a + .3 * c) * np.clip(np.abs(a) / 3 - .3, 0, 1.6) - .02 * c], -1).reshape(-1, 3), OK.grid(90, 110), K.pbr("e_sea", (.34, .30, .13), .95, bump=.8, bscale=9), None)
    LP = []
    for i in range(22):
        y = 3.2 + 1.35 * i * (1 + .035 * i)
        for s in (-1, 1):
            E = K.empty("lmp", (s * 1.55, y, -.02 * y))
            K.tube("lms", [(0, 0, 0), (0, 0, .7), (-s * .02, 0, 1.0), (-s * .14, 0, 1.12)], .028, O.BRASS(), E)
            g = ball(glow("e_lml", (1, .64, .24), 3.), E, (-s * .16, 0, 1.02), (.075, .075, .09))
            LP.append((E, g, i))
    NM = S0.number("5000", 1.9, None, (0, 41, 3.0))
    MT = S0.Motes(160)
    e = _lady(r=.12)
    TK, LI = S0.trunk(None, (0, 0, 0), .55)
    b, z = S0.burghi(), S0.ziad()
    b.scale = (.62,) * 3
    keylight(.9, (0, 3.6, 1.2))
    BB = [ball(K.pbr("e_bbq", (.85, .95, .70), .03, coat=1., alpha=.45), None, (0, 0, -5), .04) for _ in range(30)]
    q = np.random.default_rng(3).random((30, 4))

    def anim(t, lt, u):
        MT.set(t)
        for E, g, i in LP:
            k = ease(seg(u, .06 + .022 * i, .10 + .022 * i))
            g.scale = (.075 * k + .001, .075 * k + .001, .09 * k + .001)
        k = ease(seg(u, .55, .72))
        NM.scale = (k + .001,) * 3
        y0 = lerp(2.6, 5.0, ease(u))
        s = np.linspace(0, 1, 90)
        ys = y0 - 2.7 * s
        xs = .16 * np.sin(5 * s - 4.4 * t) * (.3 + s) + .1
        zs = 1.05 + .10 * np.sin(3 * s - 2 * t) - .05 * (y0 - 2.6)
        e.put(np.stack([xs, ys, zs], 1), t, look=(0, .1), wide=.6, yaw=2.75 + .2 * math.sin(2 * t), blink=9, brow=.8)
        i = 34
        TK.location = (float(xs[i]), float(ys[i]), float(zs[i]) + .11)
        TK.rotation_euler = (0, .1 * math.sin(3 * t), .1 * math.sin(4 * t))
        bu(T, t, lt, b, float(xs[52]), float(ys[52]), .35 + .4 * math.sin(1.2 * t), z=float(zs[52]) + .06, look=(.2, .2), wide=1.1, brow=1.1, tilt=.12 * math.sin(2 * t), arms=(1.3, 1.3), blink=lt - 1.1)
        z.location = (-1.12, 3.0, .28 + .06 * math.sin(1.5 * t))
        zi(T, t, z, (.42, -.10, 1.36, .4, .5), (-.34, -.30, 1.10, -.3, .3), ease(seg(u, .1, .3)), yaw=.6, brows=.8, tilt=.06, blink=lt - .8)
        for i, o in enumerate(BB):
            f = (q[i, 0] + .4 * t) % 1
            o.location = (float(xs[80]) + 1.2 * (q[i, 1] - .5), y0 - 2.4 + q[i, 2], .8 + 2.6 * f)
            o.scale = (.012 + .035 * q[i, 3],) * 3
        dolly(u, (.55, -1.3, 1.55), (-.30, -.9, 2.05), (.0, 6, 1.35), (.0, 8, 1.60), 23, (.05, -.05))
        return {}
    return anim
