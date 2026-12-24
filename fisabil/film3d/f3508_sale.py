"""FILM 35, scene 8: volcano for sale.

Lines: 0 B what is this board? "volcano for sale"?! | 1 Z Dionisio wrote it! the volcano is in his land and he is its owner! | 2 B he sells my son?! for how much? | 3 Z people came from far away. even the planes changed their way so that the passengers could see him! | 4 B my son has become a star! | 5 Z then a famous painter bought the land | 6 B a painter buys a volcano?! | 7 Z he lived beside him and painted him again and again | 8 B and did he paint me with him? | 9 Z yes. under the ash. this is your ear"""
import math
import random

try:
    import bpy
    import bronze as Z
    import cola as CO
    import godwit as P
    import kit as K
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Atlas Obscura"), (3, 3, "Atlas Obscura"), (5, 5, "Atlas Obscura")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_sign)), dict(t0=w(1) - .3, f=live(s_owner)), dict(t0=w(2) - .3, f=live(s_sell)), dict(t0=w(3) - .3, f=live(s_plane)),
            dict(t0=w(4) - .3, f=live(s_star)), dict(t0=w(5) - .3, f=live(s_bought)), dict(t0=w(6) - .3, f=live(s_buys)), dict(t0=w(7) - .3, f=live(s_paints)),
            dict(t0=w(8) - .3, f=live(s_me)), dict(t0=w(9) - .3, f=live(s_ear))]


def fills(k=1.):
    K.light("AREA", (-2.2, -1.4, 2.6), 60 * k, (1, .82, .52), 1., (0, 2.2, .9)).visible_glossy = False


def board(loc=(0, 0, 0), rot=0.):
    E = K.empty("brd", loc)
    E.rotation_euler.z = rot
    for x in (-.52, .52):
        cyl(O.WOOD(0), E, (x, .05, .70), .035, 1.4)
    OK.sign("s35_sale.png", 1.25, .89, E, (0, 0, 1.05), O.WOOD(1))
    return E


def painter(loc=(0, 0, 0), rot=0., s=1.):
    """The painter: a wide green hat... a cap of rust felt, a smock with paint spots, a scarf."""
    f = M.man(loc, rot, s, False)
    h = V.lathe("bre", [(0, .23), (.10, .225), (.20, .18), (.245, .10), (.22, .04), (.17, .01), (.16, .04)], K.pbr("w_fel", (.40, .085, .018), .95, bump=.5, bscale=60), f.hat, n=70)
    h.rotation_euler = (0, .22, 0)
    return f


def easel(loc=(0, 0, 0), w=.8, h=.6, z=1.0, rot=0.):
    E = K.empty("esl", loc)
    E.rotation_euler.z = rot
    for x, y in ((-.28, 0), (.28, 0), (0, .45)):
        K.tube("esl", [(x * 1.25, y, 0), (x * .3, .05, z + h * .75)], .018, O.WOOD(1), E)
    box(O.WOOD(1), E, (0, -.02, z - h / 2 - .02), (w * .9, .07, .03))
    box(M.CREAM(), E, (0, 0, z), (w, .03, h), bevel=.004)
    return E


def picture(E, w, h, z, sky=0, k=1.):
    """A small painting of the volcano on the canvas of E: flat shapes that grow with set(q)."""
    S_ = ((.75, .33, .05), (.055, .24, .20), (.62, .48, .16), (.42, .13, .03))[sky % 4]
    P_ = []

    def flat(nm, V_, c, y):
        o = K.mesh(nm, [(a, 0, b) for a, b in V_], [tuple(range(len(V_)))], mat("w_pt%d%d%d" % tuple(int(99 * q) for q in c), c, .7), E, smooth=False)
        o.location = (0, y, z)
        P_.append(o)
        return o
    flat("psk", [(-w * .47, -h * .1), (w * .47, -h * .1), (w * .47, h * .46), (-w * .47, h * .46)], S_, -.018)
    flat("pgr", [(-w * .47, -h * .46), (w * .47, -h * .46), (w * .47, -h * .08), (-w * .47, -h * .14)], (.10, .22, .06) if sky % 2 else (.20, .09, .03), -.0195)
    flat("pcn", [(-w * .34, -h * .16), (w * .30, -h * .14), (w * .06, h * .16), (w * .0, h * .13), (-w * .06, h * .17)], (.045, .032, .025), -.021)
    flat("pfr", [(-w * .05, h * .16), (w * .055, h * .155), (w * .12, h * .33), (w * .03, h * .27), (-w * .02, h * .40), (-w * .04, h * .27), (-w * .12, h * .31)], (.85, .27, .02), -.0225)
    flat("plv", [(-w * .02, h * .13), (w * .02, h * .13), (w * .10, -h * .15), (w * .20, -h * .30), (w * .10, -h * .28), (w * .04, -h * .10)], (.80, .20, .012), -.0225)
    return P_


def s_sign(S, T):
    """What is this board? a hammer knocks the last nail; Burghi's head comes up behind the board from below, bends over the edge, reads it upside down, letter by letter."""
    M.ground("mrn35", .95)
    fills(1.3)
    cn = M.Cone((-1.6, 13.0, 0), 4, 160, 60, 200, 60, watt=500)
    board((0, 1.95, 0), .06)
    b = M.burghi()

    def anim(t, lt, u):
        cn.set(t, 4.6, 4.4, .5 + .5 * math.sin(3 * t), smk=1., sh=4.5, ss=1., sw=1.5, bs=.8)
        k = ease(seg(u, .08, .30))
        q = ease(seg(u, .40, .56))
        bu(T, t, lt, b, .16, 2.42, .05, z=lerp(-.95, .52, k) + .02 * math.sin(3 * t), look=(.4 * math.sin(3 * t), -.8), wide=lerp(1.0, 1.45, q), brow=lerp(.2, .95, q), nod=.30 * k, tilt=lerp(.0, .30, q), arms=(2.3, 2.3), blink=lt - .8)
        dolly(u, (-.65, -.45, 1.0), (.20, -.75, 1.12), (.0, 2.0, 1.12), (.05, 2.0, 1.28), 23, (-.06, .05))
        return {}
    return anim


def s_owner(S, T):
    """The owner: Dionisio beside his volcano like a farmer beside his best cow: one hand on the... on a rope that leads to the mountain, chest out; polishes the board with the sleeve; the volcano puffs, he nods."""
    M.ground("mrn35", .95)
    fills(1.3)
    cn = M.Cone((1.5, 9.0, 0), 4, 160, 60, 200, 50, watt=300)
    board((-1.0, 2.75, 0), .20)
    f = M.farmer((.10, 2.5, 0), -.05)
    rp = K.tube("rop", [(0, 0, 0), (.3, 0, -.2), (.8, 0, -.1), (1.2, 0, .3)], .016, K.pbr("w_rop", (.52, .33, .13), .95, bump=.8, bscale=50))
    rg = ring(K.pbr("w_rop", (.52, .33, .13), .95, bump=.8, bscale=50), None, (1.5, 9.0, 2.05), .95, .05)

    def anim(t, lt, u):
        pf = max(math.exp(-4 * max(0, u - x)) * (u > x) for x in (.35, .75))
        cn.set(t, 3.0, 3.0, .3 + pf, smk=.9 + .4 * pf, sh=3.6, ss=.75, bs=.6 + .7 * pf)
        rg.scale = (1.02, 1.02, 1)
        rg.location.z = 1.95 + .04 * pf
        n = .16 * math.exp(-4 * max(0, u - .42)) * (u > .42)
        f.pose(t, look=(.1 + .3 * math.sin(2 * t), .1), yaw=.15, nod=-.06 + n, lean=-.08, wide=.2, brow=.35, a=(.40, -.32, 1.02 + .03 * math.sin(9 * t) * pf), b=(-.52, -.12, .98), blink=lt - 1.1)
        w = .05 * math.sin(3 * t)
        A.pts(rp, [(.48, 2.18, 1.0), (.75, 3.6, .62 + w), (1.05, 5.8, .80 - w), (1.30, 8.1, 1.90)])
        dolly(u, (.60, -.75, .85), (-.25, -.85, 1.10), (.05, 3, 1.02), (.15, 3, 1.22), 22, (.05, -.05))
        return {}
    return anim


def s_sell(S, T):
    """He sells my son?! for how much? Burghi throws himself in front of the mountain with wide arms; then, very quietly, empties the belly pocket: two buttons, a nut, a corn; counts on the claw."""
    M.ground("mrn35", .95)
    fills(1.3)
    cn = M.Cone((.0, 11.0, 0), 4, 160, 60, 200, 60, watt=400)
    b = M.burghi()
    IT = [cyl(U.TERRA(), None, (0, 0, -9), .045, .014, (PI / 2, 0, 0)), cyl(M.Y_G(), None, (0, 0, -9), .040, .014, (PI / 2, 0, 0)), ring(H.COPPER(), None, (0, 0, -9), .034, .014, (PI / 2, 0, 0)), ball(U.SAFF(), None, (0, 0, -9), (.022, .018, .030)), ball(U.SAFF(), None, (0, 0, -9), (.020, .018, .028))]

    def anim(t, lt, u):
        cn.set(t, 3.9, 3.8, .5 + .5 * math.sin(3 * t), smk=1., sh=4., ss=.9, sw=1.2, bs=.8)
        k = ease(seg(u, .0, .14))
        q = ease(seg(u, .50, .62))
        bu(T, t, lt, b, lerp(-.9, 0, k), 2.2, -.05, z=.03 + .16 * math.sin(PI * k), look=(lerp(0, .3, q), lerp(.1, -.55, q)), wide=lerp(1.45, .9, q), brow=lerp(-.7, .55, q), nod=.10 * q, tilt=lerp(-.15 * (1 - k), .08, q), arms=(lerp(2.0, 1.15, q), lerp(2.0, 1.75, q)), blink=lt - 2.)
        for i, o in enumerate(IT):
            j = seg(u, .60 + .06 * i, .68 + .06 * i)
            o.location = (.12 + .095 * i, 1.60, .74 + .16 * math.sin(PI * j) + .012 * math.sin(4 * t + i)) if j > 0 else (0, 0, -9)
        dolly(u, (-.60, -.65, .95), (.20, -.25, 1.05), (.0, 2.3, .98), (.05, 2.1, .95), 22, (-.05, .04))
        return {}
    return anim


def s_plane(S, T):
    """Even the planes changed their way: a small silver... ochre propeller plane banks round the smoke, so steep that the left wing hangs down; in every round window a nose and two big eyes pressed flat on the glass."""
    P.air("aft35", 1.05)
    cn = M.Cone((-1.5, 15.0, -5.5), 4, 200, 70, 260, 60, watt=1200)
    E = K.empty("pln", (0, 0, 0))
    E.scale = (1.25,) * 3
    bd = K.pbr("w_pln", (.72, .50, .19), .35, metal=.3, coat=.5)
    gr = K.pbr("w_plg", (.030, .21, .125), .4, coat=.6)
    prof = [(0, -1.45), (.10, -1.42), (.22, -1.28), (.30, -1.0), (.33, -.6), (.33, .4), (.27, .9), (.15, 1.5), (.05, 1.85), (0, 1.88)]
    V.lathe("pln", prof, bd, E, n=70).rotation_euler = (0, PI / 2, 0)
    box(gr, E, (-.15, 0, -.24), (.62, 4.2, .055), (0, .05, 0), bevel=.02)
    box(gr, E, (1.60, 0, .10), (.36, 1.3, .035), bevel=.015)
    box(gr, E, (1.66, 0, .38), (.36, .035, .58), (0, .25, 0), bevel=.015)
    PR = []
    for q in (-1, 1):
        o = V.lathe("eng", [(0, -.34), (.09, -.32), (.13, -.2), (.13, .15), (.05, .32), (0, .33)], bd, E, n=40)
        o.location, o.rotation_euler = (-.42, q * .95, -.22), (0, PI / 2, 0)
        p = K.empty("prp", (-.78, q * .95, -.22), E)
        for a in (0, PI / 2):
            box(O.WOOD(0), p, (0, 0, 0), (.02, .07, .72), (a, 0, 0), bevel=.01)
        PR.append(p)
    EY = []
    for i in range(6):
        x = -.72 + .27 * i
        cyl(mat("w_win", (.95, .62, .22), .4), E, (x, -.325, .06), .092, .02, (PI / 2, 0, 0))
        ring(gr, E, (x, -.335, .06), .094, .014, (PI / 2, 0, 0))
        ball(K.pbr("w_sk%d" % (i % 3), ((.42, .20, .09), (.60, .34, .17), (.30, .13, .055))[i % 3], .6, sss=.1), E, (x, -.32, .035), (.070, .022, .070))
        ball(K.pbr("w_sk%d" % (i % 3), ((.42, .20, .09), (.60, .34, .17), (.30, .13, .055))[i % 3], .6, sss=.1), E, (x, -.342, .022), (.018, .014, .014))
        for q in (-1, 1):
            ball(M.CREAM(), E, (x + .028 * q, -.338, .062), (.024, .012, .027))
            EY.append((ball(O.INK(), E, (x + .028 * q, -.350, .062), (.010, .006, .012)), x + .028 * q))

    def anim(t, lt, u):
        cn.set(t, 6.4, 6.0, .5 + .5 * math.sin(3 * t), smk=1.1, sh=8, ss=1.2, sw=1.5, bs=.7)
        E.location = (lerp(2.5, -1.9, u), lerp(5.4, 4.2, math.sin(PI * u)), lerp(2.25, 1.75, u) + .06 * math.sin(3 * t))
        E.rotation_euler = (.42 + .10 * math.sin(2 * t), lerp(.10, -.06, u), lerp(-.25, .25, u))
        for p in PR:
            p.rotation_euler.x = 47 * t
        for i, (o, x) in enumerate(EY):
            o.location.x, o.location.z = x + .009 * math.sin(3 * t + (i // 2)), .062 - .009 * math.cos(2 * t + i // 2)
        dolly(u, (.45, -.3, 1.0), (-.25, -.5, 1.35), (.55, 5, 1.95), (-.45, 5, 1.80), 24, (-.08, .08))
        return {}
    return anim


def s_star(S, T):
    """My son has become a star! a red carpet up to the foot of the mountain, three cameras with flash powder on legs: poff, poff; Burghi beside it in dark glasses keeps the photographers off with one claw, waves with the other."""
    M.ground("aft35", .7, M.ASCHE())
    fills(1.2)
    cn = M.Cone((.35, 7.2, 0), 4, 160, 60, 220, 50, watt=300)
    n = 60
    v = np.linspace(0, 1, n)
    yc = 1.4 + 4.2 * v
    cz = np.where(yc > 5.0, (yc - 5.0) * .9, 0) + .015
    K.mesh("cpt", np.concatenate([np.stack([.15 + .2 * v - .42, yc, cz], -1), np.stack([.15 + .2 * v + .42, yc, cz], -1)]), [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], K.pbr("w_cpt", (.36, .040, .014), .95, bump=.8, bscale=90))
    for i in range(3):
        for q in (-1, 1):
            x, y = .15 + .6 * q, 2.2 + 1.0 * i
            cyl(H.COPPER(), None, (x, y, .30), .016, .60)
            ball(H.COPPER(), None, (x, y, .62), .040)
            if i < 2:
                K.tube("crd", [(x, y, .56), (x, y + .5, .40), (x, y + 1.0, .56)], .018, U.TERRA())
    b = M.burghi()
    gl = K.empty("sgl", (0, 0, 0))
    for q in (-1, 1):
        cyl(K.pbr("w_drk", (.012, .020, .016), .06, coat=1.), gl, (.165 * q, 0, 0), .135, .03, (PI / 2, 0, 0))
        ring(U.SAFF(), gl, (.165 * q, -.012, 0), .137, .018, (PI / 2, 0, 0))
    box(U.SAFF(), gl, (0, -.01, .03), (.10, .025, .028))
    FL = []
    for i, (x, y, r_) in enumerate(((1.45, 1.55, .75), (-1.45, 2.0, -.75), (1.75, 2.6, .95))):
        e = K.empty("cam", (x, y, 0))
        e.rotation_euler.z = r_ + PI
        for j in range(3):
            a = 2.1 * j
            K.tube("cam", [(.26 * math.cos(a), .26 * math.sin(a), 0), (0, 0, .82)], .014, O.WOOD(1), e)
        box(O.WOOD(0), e, (0, 0, .96), (.30, .26, .26), bevel=.02)
        cyl(H.COPPER(), e, (0, -.18, .96), .065, .12, (PI / 2, 0, 0))
        cyl(H.COPPER(), e, (.22, 0, 1.20), .10, .02)
        l_ = K.light("POINT", (x, y - .1, 1.45), 0, (1, .90, .62), .15)
        l_.visible_glossy = False
        s_ = M.smoke(6, 3 + i, (.60, .52, .38))
        FL.append((l_, s_, (x, y, 1.2)))

    def anim(t, lt, u):
        cn.set(t, 2.7, 2.6, .5 + .5 * math.sin(3 * t), smk=.9, sh=3.2, ss=.7, bs=1.)
        for i, (l_, s_, p) in enumerate(FL):
            q = (u * 2.6 + i / 3) % 1
            l_.data.energy = 170 * math.exp(-14 * q)
            s_(t, p, .9 * (1 - q), .7, .2, .4, .10)
        w = math.sin(7 * t)
        x, y = -.62, 2.25
        bu(T, t, lt, b, x, y, -.12 + .1 * math.sin(2 * t), z=.03, look=(.2 * w, 0), wide=1., brow=.35, tilt=.05 * w, nod=-.05, arms=(1.75, 2.45 + .3 * w), blink=9)
        yw = -.12 + .1 * math.sin(2 * t)
        gl.location, gl.rotation_euler = (x + .40 * math.sin(yw), y - .40 * math.cos(yw), 1.255), (-.05, .05 * w, yw)
        dolly(u, (.55, -.95, .80), (-.25, -1.10, 1.05), (-.05, 3, .95), (-.05, 3, 1.15), 22, (.05, -.05))
        return {}
    return anim


def s_bought(S, T):
    """A famous painter bought the land: two hands shake before the mountain, coins fall from one to the other; the painter turns the board round: on the back he paints with one line a small volcano; done; takes it under the arm."""
    M.ground("aft35", .95, M.ASCHE())
    fills(1.4)
    cn = M.Cone((.1, 11.0, 0), 4, 160, 60, 220, 60, watt=400)
    f, p = M.farmer((-.62, 2.4, 0), .55), painter((.62, 2.45, 0), -.55)
    CN = [cyl(H.COPPER() if i % 2 else U.SAFF(), None, (0, 0, -9), .036, .010) for i in range(12)]
    r = np.random.default_rng(3).random((12, 3))

    def anim(t, lt, u):
        cn.set(t, 3.9, 3.8, .5 + .5 * math.sin(3 * t), smk=1., sh=4., ss=.9, sw=1.2, bs=.8)
        s = .05 * math.sin(12 * t) * (.1 < u < .5)
        b_ = ease(seg(u, .55, .66)) * (1 - ease(seg(u, .84, .95)))
        f.pose(t, look=(.35, .05), yaw=.2, nod=.10 * abs(math.sin(5 * t)), wide=.4, brow=.6, a=(.42, -.46, .98 + s), b=(-.30, -.35, .98), blink=lt - .9)
        p.pose(t, look=(-.35, .05), yaw=-.2, nod=.22 * b_, lean=.10 * b_, wide=.2, brow=.4, b=(-.42, -.46, .98 + s), a=(.34, -.36, 1.02), blink=lt - 1.6)
        for i, o in enumerate(CN):
            q = seg(u, .22 + .045 * i, .34 + .045 * i)
            o.location = (lerp(.08, -.10, q) + .08 * (r[i, 0] - .5), 1.72 + .08 * r[i, 1], lerp(1.22, .02 + .010 * (i % 4), q * q)) if q > 0 else (0, 0, -9)
            o.rotation_euler = (9 * q * (q < 1) * r[i, 1], 7 * q * (q < 1), 0)
        dolly(u, (-.65, -.55, .95), (.25, -.75, 1.10), (.0, 2.4, 1.02), (.0, 2.6, 1.15), 22, (-.05, .05))
        return {}
    return anim


def s_buys(S, T):
    """A painter buys a volcano?! Burghi with a shopping basket: loaf, tomatoes... and on top, with a price tag on a thread, a small smoking volcano; tries to imagine it: the basket burns."""
    M.ground("aft35", .95)
    fills(1.4)
    for i in range(18):
        M.maize((-3.4 + .4 * i, 5.4 + .4 * math.sin(3 * i), 0), 1.6, i)
    b = M.burghi()
    E = K.empty("bsk", (0, 0, 0))
    wk = K.pbr("w_wck", (.42, .22, .07), .9, bump=1., bscale=26, col2=(.26, .12, .035), cscale=12)
    V.lathe("bsk", [(0, 0), (.20, 0), (.25, .06), (.28, .20), (.30, .205), (.27, .215), (.24, .06), (0, .02)], wk, E, n=60)
    K.tube("bsk", [(-.28, 0, .20), (-.22, 0, .48), (0, 0, .62), (.22, 0, .48), (.28, 0, .20)], .018, wk, E)
    for i in range(6):
        ball((U.TERRA(), M.Y_G(), U.SAFF())[i % 3], E, (.17 * math.cos(1.05 * i), .17 * math.sin(1.05 * i), .20), (.065, .065, .06))
    ball(K.pbr("w_brd", (.55, .27, .075), .9, bump=.4, bscale=30), E, (.12, .08, .27), (.06, .06, .20), (.3, .5, 0))
    cn = M.Cone((-.05, -.10, .20), 4, 60, 26, 60, 16, watt=3, dark=(.13, .060, .034))
    for o in [cn.o, cn.lv] + ([cn.D.o] if hasattr(cn.D, "o") else []):
        o.parent = E
    tg = box(M.CREAM(), E, (.02, -.30, .16), (.13, .006, .08), (0, .15, 0), bevel=.002)          # noqa: F841
    fr = M.fire((0, 0, 0), .55, sticks=False)
    fE = [o for o in bpy.data.objects if o.name.startswith("fir")][-1]

    def anim(t, lt, u):
        w = .05 * math.sin(3 * t)
        p = Vector((.52, 1.78, .62 + .03 * math.sin(5 * t)))
        E.location, E.rotation_euler = p, (0, w, 0)
        cn.set(t, .33, .19, .5 + .5 * math.sin(6 * t), smk=0, bs=1.2)
        k = ease(seg(u, .62, .74))
        fr(t, k)
        fE.location = p + Vector((-.02, .0, .16))
        bu(T, t, lt, b, -.18, 2.25, .22, z=.03 + .05 * k, look=(.65, lerp(-.2, .0, k)), wide=lerp(1.0, 1.45, k), brow=lerp(.15, .95, k), tilt=lerp(.12, -.12, k), arms=(1.1 + 1.2 * k, 2.0), blink=lt - .7)
        dolly(u, (-.45, -.40, 1.05), (.20, -.10, 1.10), (.12, 2.1, .95), (.18, 2.1, .98), 22, (-.05, .04))
        return {}
    return anim


def s_paints(S, T):
    """Painted him again and again: a line of easels to the mountain; the painter runs from one to the next; on each the same mountain appears in another light: rust, green, gold, brown; the last one still drips."""
    M.ground("aft35", .95, M.ASCHE())
    fills(1.4)
    cn = M.Cone((2.2, 12.0, 0), 4, 160, 60, 220, 60, watt=400)
    EE = []
    for i in range(5):
        e = easel((-1.55 + .95 * i, 2.9 + .55 * i, 0), .86, .66, 1.02, -.12)
        EE.append(picture(e, .86, .66, 1.02, i))
    p = painter((0, 0, 0), 0)
    br = K.tube("brs", [(0, 0, 0), (0, 0, .16), (0, 0, .24)], .012, O.WOOD(1), None, [1, 1, 2.])

    def anim(t, lt, u):
        cn.set(t, 4.6, 4.4, .5 + .5 * math.sin(3 * t), smk=1., sh=4.5, ss=1., sw=1.5, bs=.8)
        n = u * 5.2
        i = min(4, int(n))
        f = n - i
        go = ease(min(1, f * 3.0))
        for j, P_ in enumerate(EE):
            for m_, o in enumerate(P_):
                q = ease(max(0, min(1, (n - j - .28 - .13 * m_) * 6)))
                o.scale = (q + .001, 1, q + .001)
        x = -1.55 + .95 * (max(0, i - 1) + (go if i else 1)) + .62
        y = 2.9 + .55 * (max(0, i - 1) + (go if i else 1)) - .25
        s = math.sin(18 * t) * (go < 1)
        p.R.location, p.R.rotation_euler.z = (x, y, .07 * abs(s)), -.9 if go < 1 else -.75
        w = math.sin(15 * t)
        b_ = (-.44, -.42, 1.12 + .10 * w)
        p.pose(t, look=(-.5, .1), yaw=-.35, wide=.6, brow=.5, a=(.36, -.30, .98), b=b_, blink=9)
        br.location, br.rotation_euler = (x - .55 + .05 * w, y - .32, 1.10 + .10 * w), (0, -.9, 0)
        dolly(u, (-1.05, -.55, 1.05), (.45, -.65, 1.30), (-.75, 3, 1.00), (.95, 4, 1.15), 22, (-.05, .05))
        return {}
    return anim


def s_me(S, T):
    """And did he paint me with him? a real gold frame stands in the maize; Burghi climbs into it, one claw on the hip, chin up, like a king; ash falls on hat and shoulder; he holds still, only the eyes move: well?"""
    M.ground("aft35", .95)
    fills(1.5)
    cn = M.Cone((-1.5, 11.0, 0), 4, 160, 60, 220, 60, watt=400)
    gd = K.pbr("w_gfr", (.66, .33, .055), .35, metal=.6, bump=.6, bscale=24, coat=.3)
    w, h, z = 1.25, 1.20, 1.10
    for q in (-1, 1):
        box(gd, None, (q * w / 2, 1.75, z), (.13, .10, h + .13), bevel=.03)
        box(gd, None, (0, 1.75, z + q * h / 2), (w + .13, .10, .13), bevel=.03)
        for q2 in (-1, 1):
            o = V.lathe("ros", [(0, .03), (.05, .03), (.10, .01), (.11, -.02), (0, -.02)], gd, None, n=30)
            o.location, o.rotation_euler = (q * w / 2, 1.69, z + q2 * h / 2), (PI / 2, 0, 0)
        K.tube("frl", [(q * .5, 1.8, .5), (q * .62, 1.95, 0)], .025, O.WOOD(1))
    b = M.burghi()
    D = W.Dots(220, (.10, .080, .060), .05, "ash")
    r = np.random.default_rng(3).random((220, 4))

    def anim(t, lt, u):
        cn.set(t, 4.0, 3.9, .5 + .5 * math.sin(3 * t), smk=1.1, sh=4., ss=.9, sw=1.4, bs=.8)
        k = ease(seg(u, .0, .22))
        q = (r[:, 0] + .28 * t) % 1
        D.set(np.stack([3 * (r[:, 1] - .5) + .1 * np.sin(3 * t + 9 * r[:, 3]), 1.4 + 1.6 * r[:, 2], 2.4 * (1 - q)], -1), .008 + .012 * r[:, 3])
        e = seg(u, .55, .60) - seg(u, .74, .79)
        bu(T, t, lt, b, lerp(1.3, .02, k), 2.15, lerp(-1.0, .28, k), z=.15 + .08 * abs(math.sin(8 * t)) * (0 < k < 1), look=(lerp(-.1, .75, e) - .6 * seg(u, .79, .84), .15), wide=.85, brow=-.15 + .5 * e, nod=-.14 * k, tilt=.05, arms=(lerp(1.4, .95, k), lerp(1.4, 1.95, k)), blink=lt - 1.9)
        dolly(u, (.45, -.55, 1.05), (-.15, -.25, 1.10), (.05, 2.0, 1.08), (.0, 2.0, 1.12), 23, (.05, -.04))
        return {}
    return anim


def s_ear(S, T):
    """Under the ash. this is your ear: very near the canvas: grey thick paint; Ziad's finger comes in, points at one small orange crumb in the grey corner; next to it, in the flesh, Burghi compares with the own ear."""
    M.ground("aft35", .75)
    fills(1.5)
    K.light("AREA", (-.9, .6, 1.8), 16, (1, .86, .6), .4, (0, 1.9, 1.2)).visible_glossy = False
    e = easel((-.25, 2.0, 0), 1.35, 1.0, 1.20, .05)
    picture(e, 1.35, 1.0, 1.20, 1)
    gy = K.pbr("w_imp", (.20, .155, .11), .9, bump=1., bscale=22, col2=(.12, .090, .062), cscale=9)
    q_ = random.Random(3)
    for i in range(34):
        ball(gy, e, (-.55 + 1.1 * q_.random(), -.024, .76 + .16 * q_.random()), (.10 + .06 * q_.random(), .010, .035), (0, q_.uniform(-.5, .5), 0))
    er = ball(K.pbr("w_ea", (.85, .27, .03), .6), e, (-.42, -.040, .885), (.034, .016, .044))            # noqa: F841
    b = M.burghi()
    z = M.ziad((-1.30, 1.95, 0), .75)

    def anim(t, lt, u):
        k = ease(seg(u, .10, .30))
        q = ease(seg(u, .55, .70))
        zi(T, t, z, (lerp(.45, .50, k), lerp(-.35, -.34, k), lerp(1.05, .95, k), 1.2, .05), RR, 1, yaw=.45, pitch=.22, brows=.3, blink=lt - .9)
        bu(T, t, lt, b, .92, 2.15, lerp(.55, .25, q), z=.0, look=(lerp(-.85, .5, q), lerp(-.30, .1, q)), wide=1.25, brow=.7, tilt=lerp(.14, -.10, q), arms=(1.1, lerp(1.2, 2.75, q)), blink=lt - 1.5)
        dolly(u, (-.45, -.55, 1.15), (.25, -.55, 1.08), (-.35, 2.0, 1.02), (.0, 2.0, 1.02), 23, (-.05, .05))
        return {}
    return anim
