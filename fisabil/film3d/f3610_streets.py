"""FILM 36, scene 10: streets that walk.

Lines: 0 B where does it live? I'll send it the fine! | 1 Z it came in from here, where the star Vega shines | 2 B we found its street! what is the number of the house? | 3 Z slowly. this journey needs six hundred thousand years | 4 B so what? maybe it has a book! | 5 Z even the stars walk! and the star was not here at that time | 6 B streets that walk?! who runs the traffic here?! | 7 Z so we do not know its house, perhaps never | 8 B why did it leave its family? | 9 Z maybe it came near a huge planet, that threw it very far | 10 B threw it? and I was angry with it..."""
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
    import radar as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from radar import Mumu, Radar, Round, Siren, Ticket, Trail, key, road
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Wikipedia"), (5, 5, "Wikipedia"), (7, 7, "Space.com")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_letter)), dict(t0=w(1) - .3, f=live(s_vega)), dict(t0=w(2) - .3, f=live(s_street)), dict(t0=w(3) - .3, f=live(s_years)),
            dict(t0=w(4) - .3, f=live(s_book)), dict(t0=w(5) - .3, f=live(s_walk)), dict(t0=w(6) - .3, f=live(s_chaos)), dict(t0=w(7) - .3, f=live(s_empty)),
            dict(t0=w(8) - .3, f=live(s_family)), dict(t0=w(9) - .3, f=live(s_throw)), dict(t0=w(10) - .3, f=live(s_sorry))]


def signpost(m=None, h=2.0, arms=2, c=0, star_=True):
    """A street sign on a post with a star on top. Returns the empty."""
    E = K.empty("sgp", (0, 0, 0))
    cyl(R.IRON(), E, (0, 0, h / 2), .028, h)
    V.lathe("sgp", [(0, 0), (.13, 0), (.12, .04), (.04, .08)], R.IRON(), E, n=30)
    b = [K.pbr("q_sg0", (.03, .24, .18), .4, coat=.6), K.pbr("q_sg1", (.45, .12, .025), .4, coat=.6), K.pbr("q_sg2", (.55, .36, .08), .4, coat=.6)]
    for i in range(arms):
        p = K.empty("sga", (0, 0, h - .16 - .24 * i))
        p.parent = E
        p.rotation_euler.z = (.25, -.55, .9)[i]
        s = 1 if i % 2 == 0 else -1
        box(b[(c + i) % 3], p, (s * .34, 0, 0), (.62, .035, .17), bevel=.012)
        o = box(b[(c + i) % 3], p, (s * .65, 0, 0), (.12, .034, .12), (0, PI / 4, 0), bevel=.01)
        for k in range(3):
            box(R.CREAM(), p, (s * (.18 + .15 * k), -.020, .0), (.10, .006, .030 + .02 * (k % 2)), bevel=0)
    if star_:
        R.star(E, .13, glow("q_sgs", (1, .74, .30), 3), (0, 0, h + .14))
    return E


def wheels(E, s=1.):
    W_ = []
    for x in (-.12, .12):
        o = ring(R.IRON(), E, (x, -.02, .07), .055, .022, (PI / 2, 0, 0))
        W_.append(o)
    return W_


def s_letter(S, T):
    """Where does it live? Burghi has an envelope as large as his body, licks the stamp, looks left and right for a letter box; there are only stars."""
    ST = O.stars(900, 41, 70, 1.5, up=True)
    road()
    key(1.1)
    b = R.burghi()
    E = K.empty("env", (0, 0, 0))
    box(R.CREAM(), E, (0, 0, 0), (.82, .03, .54), bevel=.004)
    k_ = K.pbr("q_evl", (.42, .30, .14), .9)
    for s in (-1, 1):
        box(k_, E, (s * .20, -.018, .12), (.47, .004, .010), (0, s * .57, 0), bevel=0)
    ball(K.pbr("q_tk1", (.55, .10, .015), .8), E, (0, -.018, -.01), (.05, .012, .05))
    LB = R.post((-1.5, 3.8, 0), 2.2, 0, 60)

    def anim(t, lt, u):
        ST(t)
        s = math.sin(1.9 * t)
        E.location = (.12, 1.80, .66 + .02 * abs(math.sin(5 * t)))
        E.rotation_euler = (-.10, .06 * s, .08)
        bu(T, t, lt, b, .05, 2.15, .30 * s, z=.10, look=(.9 * s, .3), wide=1.1, brow=.9, tilt=.06 * s, arms=(1.35, 1.35), blink=lt - 1.2)
        dolly(u, (-.55, -.65, .95), (.40, -.60, 1.15), (0, 2.4, 1.05), (.05, 2.4, 1.10), 22, (.06, -.05))
        return {}
    return anim


def s_vega(S, T):
    """It came in from here: Ziad points up a dark road of stars; at its far end one great star, white and honey; the stone comes out of it along a thin line."""
    P.air("nit36", 1.05)
    ST = O.stars(1300, 42, 80, 1.6, up=True)
    road()
    key(1.)
    z = R.ziad((-1.0, 2.7, 0), .5)
    V_ = R.star(None, .62, glow("q_veg", (1, .90, .66), 5), (1.6, 22, 9.0), n=4)
    V2 = R.star(None, .30, glow("q_veg", (1, .90, .66), 5), (1.6, 21.9, 9.0), n=8)
    sg = signpost(arms=1, c=0)
    sg.location = (1.55, 3.6, 0)
    m = Mumu("cigar", .22)
    n = 160
    D = W.Dots(n, (1, .70, .28), 1.8, "vln")
    q = np.linspace(0, 1, n)
    PW = np.stack([1.6 - .9 * q, 22 - 18.8 * q, 9.0 - 7.2 * q ** .8], -1)

    def anim(t, lt, u):
        ST(t)
        k = seg(u, .12, 1.)
        i = min(n - 1, int(k * n))
        D.set(PW, (.03 * (1 - q) + .006) * (q < k - .01) * (.35 + .65 * (np.arange(n) % 4 < 2)))
        m.E.location, m.E.rotation_euler = PW[i], (.7 * t, .5 * t, .9 * t)
        w = 1 + .10 * math.sin(6 * t)
        V_.scale, V2.scale = (w,) * 3, (2 - w,) * 3
        V2.rotation_euler = (0, .4, 0)
        zi(T, t, z, (.52, -.12, 1.62, .3, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .02, .18)), yaw=.42, pitch=-.22, brows=.7, blink=lt - 1.6)
        dolly(u, (-.25, -.85, .85), (.30, -.65, 1.05), (.05, 3, 1.42), (.18, 3, 1.52), 21, (.05, -.05))
        return {}
    return anim


def s_street(S, T):
    """We found its street! what number? Burghi reads doors: a row of small star houses, each with a round lit window; he rolls from one to the next and knocks."""
    ST = O.stars(700, 43, 70, 1.4, up=True)
    road()
    key(1.0)
    c = [(.46, .20, .06), (.06, .22, .16), (.56, .40, .18), (.33, .10, .03), (.09, .28, .22), (.50, .28, .08)]
    LT = []
    for i in range(6):
        E = K.empty("hs", (-2.7 + 1.08 * i, 3.9, 0))
        m = K.pbr("q_hs%d" % i, c[i], .7, bump=.3, bscale=20)
        h = 1.15 + .25 * ((i * 5) % 3)
        box(m, E, (0, 0, h / 2), (.86, .7, h), bevel=.03)
        V.lathe("hr", [(.62, 0), (.05, .62), (0, .64)], K.pbr("q_hrf", (.17, .055, .02), .8, bump=.4, bscale=20), E, n=4).location = (0, 0, h)
        box(O.WOOD(1), E, (-.14, -.36, .36), (.30, .04, .70), bevel=.02)
        ball(R.GOLD(), E, (-.04, -.39, .36), (.02,) * 3)
        g = K.pbr("q_hw%d" % i, (.12, .08, .03), .1, coat=1., emit=(1, .60, .18), es=.1)
        cyl(g, E, (.20, -.355, h * .66), .13, .02, (PI / 2, 0, 0))
        ring(R.GOLD(), E, (.20, -.365, h * .66), .135, .018, (PI / 2, 0, 0))
        R.star(E, .10, R.GOLD(), (-.14, -.37, .86))
        LT.append(g.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"])
    b = R.burghi()

    def anim(t, lt, u):
        ST(t)
        k = u * 4.99
        i = int(k)
        f = ease(seg(k - i, 0, .45))
        x = -2.3 + 1.08 * (i + f) * .9
        kn = (k - i) > .5
        for j, s in enumerate(LT):
            s.default_value = 2.8 if j < i or (j == i and k - i > .75) else .12
        bu(T, t, lt, b, x, 2.85, .8, z=.02 + .05 * abs(math.sin(8 * t)) * (not kn), look=(.6, .3), wide=1.0, brow=.8, tilt=.08 * math.sin(8 * t), arms=(.6, 1.7 + .5 * abs(math.sin(16 * t)) * kn), blink=9)
        dolly(u, (-1.3, -.75, 1.20), (.95, -.85, 1.35), (-1.3, 3.4, 1.05), (1.0, 3.4, 1.05), 22, (.05, -.05))
        return {}
    return anim


def s_years(S, T):
    """Six hundred thousand years: the road unrolls like a carpet with small lamps to the horizon, over hills, beyond; the stone moves on it like a snail; a calendar with fluttering leaves flies by."""
    ST = O.stars(1000, 44, 80, 1.5, up=True)
    P.air("nit36", 1.1)
    h = M.ground("nit36", .35, m=K.pbr("q_val", (.030, .085, .040), .95, bump=.6, bscale=5, col2=(.055, .070, .025), cscale=.7), amp=.8, flat=5., hills=True, seed=6)
    n = 260
    y = 1.6 + 46 * np.linspace(0, 1, n) ** 1.7
    x = 1.7 * np.sin(.55 * (y - 1.6) ** .8) * np.minimum(1, (y - 1.6) / 6) + .1
    zz = np.array([h(a, b) for a, b in zip(x, y)]) + .10
    rb = K.mesh("rbn", np.stack([np.stack([x + d, y, zz], -1) for d in (-.42, .42)], 1).reshape(-1, 3), OK.grid(2, n), K.pbr("q_rbn", (.33, .16, .05), .8, bump=.2, bscale=20), None)
    rb.modifiers.new("t", "SOLIDIFY").thickness = .06
    LP = W.Dots(150, (1, .64, .20), 3.2, "rlp")
    j = np.linspace(0, n - 1, 75).astype(int)
    pl = np.concatenate([np.stack([x[j] + d, y[j], zz[j] + .10], -1) for d in (-.46, .46)])
    key(1.1, (0, 2.6, .5))
    m = Mumu("cigar", .20)
    r = np.random.default_rng(8).random((26, 5))
    CL = [box(R.CREAM(), None, (0, 0, -60), (.20, .003, .24), bevel=0) for _ in range(26)]

    def anim(t, lt, u):
        ST(t)
        k = ease(seg(u, .0, .75))
        LP.set(pl, .034 * (np.concatenate([np.linspace(0, 1, 75)] * 2) < k))
        i = int(lerp(6, 24, u))
        m.E.location, m.E.rotation_euler = (float(np.interp(lerp(6, 24, u), np.arange(n), x)), float(np.interp(lerp(6, 24, u), np.arange(n), y)), .42), (.5 * t, 0, 1.4)
        for q, o in enumerate(CL):
            f = (r[q, 0] + .30 * lt) % 1
            o.location = (lerp(-2.6, 3.0, f), 2.4 + 1.8 * r[q, 1], 1.0 + 1.1 * r[q, 2] + .25 * math.sin(5 * f * PI + 6 * r[q, 3]))
            o.rotation_euler = (5 * lt * r[q, 3] + q, 4 * lt * r[q, 4], 2 * lt)
        dolly(u, (-.35, -.45, 1.05), (.25, -.55, 2.15), (.05, 4, .85), (.15, 6, 1.10), 22, (.05, -.05))
        return {}
    return anim


def s_book(S, T):
    """Maybe it has a book! the stone on a deck chair with small round glasses and a book bigger than itself; a page turns every blink."""
    P.air("blk36", .9)
    ST = O.stars(900, 45, 60, 1.4)
    key(1.15, (0, 2.6, .9))
    E = K.empty("dck", (0, 2.6, .35))
    for y in (-.28, .28):
        K.tube("dck", [(-.95, y, .0), (.25, y, .30), (.95, y, .95)], .026, O.WOOD(1), E)
        K.tube("dck", [(.55, y, -.02), (.10, y, .55)], .024, O.WOOD(1), E)
    n = 40
    s = np.linspace(0, 1, n)
    cx, cz = np.interp(s, (0, .6, 1), (-.9, .25, .93)), np.interp(s, (0, .6, 1), (.02, .24, .92)) - .07 * np.sin(PI * s)
    cl = K.mesh("dcl", np.stack([np.stack([cx, np.full(n, d), cz], -1) for d in (-.27, .27)], 1).reshape(-1, 3), OK.grid(2, n), K.pbr("q_dcl", (.055, .22, .10), .9, bump=.3, bscale=70), E)
    cl.modifiers.new("t", "SOLIDIFY").thickness = .015
    m = Mumu("cigar", .55, E)
    m.E.location, m.E.rotation_euler = (.32, 0, .58), (0, -.62, 0)
    for k in (-1, 1):
        ring(R.GOLD(), E, (.42 + .095 * k, -.14, .74 + .07 * k), .070, .010, (PI / 2, 0, 0))
    bk = K.empty("bk0", (-.38, -.16, .62))
    bk.parent = E
    bk.rotation_euler = (0, 0, 1.0)
    for k in (-1, 1):
        box(K.pbr("q_cov", (.33, .10, .025), .5, coat=.5), bk, (k * .20, .03 * 0, 0), (.40, .02, .52), (0, 0, -k * .25), bevel=.006)
        box(R.CREAM(), bk, (k * .195, -.03, 0), (.37, .03, .48), (0, 0, -k * .25), bevel=.004)
    pg = K.empty("pg0", (0, -.05, 0))
    pg.parent = bk
    box(R.CREAM(), pg, (.185, 0, 0), (.36, .003, .47), bevel=0)

    def anim(t, lt, u):
        ST(t)
        E.location.z = .35 + .04 * math.sin(1.4 * t)
        E.rotation_euler = (.03 * math.sin(1.1 * t), .04 * math.sin(.9 * t), .15)
        q = (lt * .8) % 1
        pg.rotation_euler = (0, 0, -.25 - (PI - .5) * ease(seg(q, .35, .8)))
        dolly(u, (-.70, -.35, 1.15), (.50, -.45, 1.25), (0, 2.6, .90), (.0, 2.6, .95), 23, (.06, -.05))
        return {}
    return anim


def s_walk(S, T):
    """Even the stars walk: signposts with stars on top stand along a crossing; as soon as Burghi looks away they roll on small wheels to other places; he turns: they stand still."""
    ST = O.stars(800, 46, 70, 1.4, up=True)
    road()
    key(1.05)
    b = R.burghi()
    r = random.Random(20)
    SG = []
    for i in range(7):
        e = signpost(h=1.5 + .5 * r.random(), arms=1 + i % 2, c=i)
        wh = wheels(e)
        SG.append((e, wh, -2.3 + .77 * i, 3.4 + .9 * (i % 3) * .8, r.uniform(-1, 1)))
    z = R.ziad((-1.45, 2.35, 0), .55)

    def anim(t, lt, u):
        ST(t)
        q = (lt * .42) % 1
        away = q < .62
        n = int(lt * .42)
        mv = n + ease(seg(q, .08, .58))
        for i, (e, wh, x, y, a) in enumerate(SG):
            dx = .42 * math.sin(1.9 * mv + 2.1 * i)
            e.location = (x + dx, y + .22 * math.cos(1.7 * mv + i), .0)
            e.rotation_euler = (0, .05 * math.sin(18 * t + i) * (.08 < q < .58), .5 * math.sin(mv + i))
            for w in wh:
                w.rotation_euler = (PI / 2, 9 * dx, 0)
        s = -1 if n % 2 else 1
        bu(T, t, lt, b, .30, 2.3, (.5 * s if away else 0), z=.02, look=(.9 * s if away else 0, .1), wide=.7 if away else 1.5, brow=.8 if away else -.6, yaw=.3 * s if away else 0, tilt=.05, arms=(.4, .4) if away else (1.7, 1.7), blink=9)
        zi(T, t, z, (.45, -.25, 1.30, .3, .1), (-.38, -.22, 1.05, .9, 0), seg(u, .05, .2) * (1 - seg(u, .7, .85)), yaw=.40, brows=.6, blink=lt - 2.)
        dolly(u, (-.45, -1.05, 1.15), (.45, -.95, 1.30), (-.05, 3, 1.12), (.05, 3, 1.15), 21, (.05, -.05))
        return {}
    return anim


def s_chaos(S, T):
    """Who runs the traffic here?! Burghi on a small round stand in the middle with white gloves waves like a windmill; the signs roll round him in a ring, faster and faster."""
    ST = O.stars(700, 47, 70, 1.4, up=True)
    road()
    key(1.1)
    V.lathe("pod", [(0, 0), (.42, 0), (.42, .16), (.38, .20), (0, .20)], R.SAFF(), None, n=60).location = (0, 2.9, 0)
    b = R.burghi()
    SG = [signpost(h=1.1 + .12 * (i % 3), arms=1, c=i) for i in range(9)]
    WH = [wheels(e) for e in SG]

    def anim(t, lt, u):
        ST(t)
        a0 = 1.1 * lt + 1.2 * lt * u
        for i, e in enumerate(SG):
            a = a0 + 2 * PI * i / 9
            rr = 1.45 + .12 * math.sin(3 * t + 2 * i)
            e.location = (rr * 1.25 * math.cos(a), 2.95 + rr * .95 * math.sin(a), 0)
            e.rotation_euler = (.10 * math.sin(a), .12 * math.cos(a), a + PI / 2)
            for w in WH[i]:
                w.rotation_euler = (PI / 2, 14 * lt, 0)
        bu(T, t, lt, b, 0, 2.9, .8 * math.sin(2.6 * t), z=.22 + .03 * abs(math.sin(9 * t)), look=(math.sin(5 * t), 0), wide=1.4, brow=-.9, tilt=.10 * math.sin(6 * t), arms=(1.5 + 1.1 * math.sin(9 * t), 1.5 + 1.1 * math.cos(9 * t)), blink=9)
        dolly(u, (.55, -.95, 1.75), (-.45, -1.0, 1.45), (0, 2.9, .98), (0, 2.9, 1.02), 21, (-.07, .07))
        return {}
    return anim


def s_empty(S, T):
    """We do not know its house, perhaps never: Ziad opens a small garden gate: behind it no house, only an empty round place in the grass and the night with a gap where a star was."""
    ST = O.stars(1000, 48, 70, 1.4, up=True)
    P.air("nit36", 1.0)
    M.ground("nit36", .4, m=K.pbr("q_val", (.030, .085, .040), .95, bump=.6, bscale=5, col2=(.055, .070, .025), cscale=.7), amp=.4, flat=6., hills=True, seed=8)
    key(1.05, (-.3, 3, .9))
    z = R.ziad((-1.05, 2.75, 0), .55)
    wd = O.WOOD(1)
    for x in (-3.4, -2.9, -2.4, -1.9, -1.4, 1.35, 1.85, 2.35, 2.85, 3.35):
        box(wd, None, (x, 3.5, .40), (.10, .05, .80), bevel=.012)
    for x0, x1 in ((-3.5, -.62), (.95, 3.5)):
        for h_ in (.25, .60):
            box(wd, None, ((x0 + x1) / 2, 3.53, h_), (x1 - x0, .04, .07), bevel=.01)
    for x in (-.55, .90):
        cyl(R.IRON(), None, (x, 3.5, .55), .045, 1.1)
        ball(R.GOLD(), None, (x, 3.5, 1.14), (.065,) * 3)
    G_ = K.empty("gat", (.88, 3.5, 0))
    for i in range(7):
        box(wd, G_, (-.14 - .19 * i, 0, .46), (.09, .04, .80 + .10 * math.sin(PI * i / 6)), bevel=.012)
    for h_ in (.24, .66):
        box(wd, G_, (-.70, .03, h_), (1.32, .035, .07), bevel=.01)
    cyl(K.pbr("q_bar", (.12, .075, .035), .95, bump=.6, bscale=20), None, (.35, 6.4, .05), 1.25, .05)
    lp = K.light("SPOT", (.35, 5.6, 4.2), 260, (1, .80, .50), .2, (.35, 6.4, 0), angle=36, blend=.6)
    lp.visible_glossy = False

    def anim(t, lt, u):
        ST(t)
        k = ease(seg(u, .05, .42))
        G_.rotation_euler = (0, 0, -1.35 * k)
        zi(T, t, z, (lerp(.58, .46, k), -.05, lerp(1.0, .95, k), .4, 0), (-.38, -.22, 1.02, .9, 0), 1 - .5 * seg(u, .5, .7), yaw=.42, pitch=.06, tilt=.05, brows=-.25, blink=lt - 1.4)
        dolly(u, (-.25, -.95, 1.15), (.15, -.30, 1.35), (.0, 4, .95), (.12, 4.5, .88), 22, (.04, -.04))
        return {}
    return anim


def s_family(S, T):
    """Why did it leave its family? he sees a picture frame on a wall of night: big honey lamp as mother, small planets as children, one small stone at the rim, drawn with a wobbly line."""
    ST = O.stars(400, 49, 60, 1.2)
    P.air("blk36", .8)
    key(1.05)
    b = R.burghi()
    Q = Round((.62, 3.4, 1.10), .150, 420)
    Q.E.rotation_euler = (1.05, 0, 0) if hasattr(Q, "E") else (0, 0, 0)
    for x, zc, a, c in ((.62, 1.86, 1.75, .09), (.62, .42, 1.75, .09), (-.22, 1.14, .09, 1.53), (1.46, 1.14, .09, 1.53)):
        box(R.GOLD(), None, (x, 3.1, zc), (a, .09, c), bevel=.02)
    m = Mumu("stone", .085)

    def anim(t, lt, u):
        ST(t)
        Q.set(t)
        a = .5 * t
        k = ease(seg(u, .5, 1.))
        m.set((.62 + .70 * math.cos(a) * (1 - k) + 1.05 * k, 3.0 - .5 * k, 1.12 + .42 * math.sin(a) * (1 - k) + .55 * k), t, 1.)
        bu(T, t, lt, b, -.62, 2.35, .35, z=.02, look=(.8, .1), wide=.7, brow=-.1, tilt=.10, yaw=.15, arms=(.4, .7), blink=lt - 1.1)
        dolly(u, (-.35, -.60, 1.20), (.25, -.40, 1.18), (.02, 2.8, 1.08), (.12, 2.9, 1.10), 23, (.04, -.05))
        return {}
    return anim


def s_throw(S, T):
    """It came near a huge planet, that threw it very far: a giant striped with honey and rust turns; the stone falls towards it, whips round its back and shoots out over our heads."""
    P.air("blk36", 1.)
    ST = O.stars(1000, 50, 60, 1.4)
    n = 128
    pl = K.prim("uv_sphere", "gnt", K.pbr("q_gnt", (.50, .22, .06), .7), None, scale=(1.75,) * 3, segments=128, ring_count=64)
    pl.location, pl.rotation_euler = (.35, 7.4, 1.35), (.25, .28, 0)
    mt = pl.data.materials[0]
    nt = mt.node_tree
    N, L_ = nt.nodes, nt.links.new
    co, sp, no, ad, rp = (N.new("ShaderNode" + q) for q in ("TexCoord", "SeparateXYZ", "TexNoise", "Math", "ValToRGB"))
    no.inputs["Scale"].default_value, no.inputs["Detail"].default_value = 3.2, 6
    ad.operation = "MULTIPLY_ADD"
    ad.inputs[1].default_value = .10
    L_(co.outputs["Object"], sp.inputs[0])
    L_(co.outputs["Object"], no.inputs["Vector"])
    L_(no.outputs[0], ad.inputs[0])
    hh = N.new("ShaderNodeMath")
    hh.operation = "MULTIPLY_ADD"
    hh.inputs[1].default_value, hh.inputs[2].default_value = .5, .45
    L_(sp.outputs[2], hh.inputs[0])
    L_(hh.outputs[0], ad.inputs[2])
    e = rp.color_ramp.elements
    CC = [(.20, .065, .02), (.52, .26, .08), (.36, .11, .03), (.66, .46, .20), (.42, .15, .04), (.60, .36, .12), (.28, .09, .025), (.55, .32, .12)]
    e[0].position, e[0].color, e[1].position, e[1].color = 0, (*CC[0], 1), 1, (*CC[7], 1)
    for i in range(1, 7):
        x = e.new(i / 7 + .03 * (-1) ** i)
        x.color = (*CC[i], 1)
    L_(ad.outputs[0], rp.inputs[0])
    L_(rp.outputs[0], N["Principled BSDF"].inputs["Base Color"])
    K.light("AREA", (-5, .5, 4.5), 1300, (1, .84, .58), 1.5, (.35, 7.4, 1.3)).visible_glossy = False
    K.light("AREA", (4, 3, -.5), 200, (.35, 1, .76), 1.2, (.35, 7.4, 1.3)).visible_glossy = False
    m = Mumu("cigar", .30)
    TR = R.Trail(300, (1, .66, .28), 1.6, 9, "thr")
    pts = [Vector(p) for p in ((-3.6, 5.0, 2.7), (-2.2, 5.6, 1.7), (-.9, 6.0, .55), (.6, 5.35, -.10), (1.9, 4.9, .55), (1.7, 4.0, 1.45), (.65, 2.8, 1.75), (-.6, 1.2, 1.95), (-2.4, -.8, 2.3))]

    def path(s):
        s = max(0, min(.9999, s)) * (len(pts) - 1)
        i = int(s)
        f = s - i
        p = [pts[max(0, min(len(pts) - 1, i + d))] for d in (-1, 0, 1, 2)]
        return .5 * ((2 * p[1]) + (p[2] - p[0]) * f + (2 * p[0] - 5 * p[1] + 4 * p[2] - p[3]) * f * f + (3 * p[1] - p[0] - 3 * p[2] + p[3]) * f ** 3)

    def anim(t, lt, u):
        ST(t)
        pl.rotation_euler.z = .35 * t
        s = .42 * seg(u, 0, .55) + .58 * seg(u, .55, 1.) ** 1.35
        a, b_ = path(s), path(s + .012)
        d = (b_ - a) if (b_ - a).length > 1e-5 else Vector((1, 0, 0))
        m.E.location, m.E.rotation_euler = a, d.to_track_quat("X", "Z").to_euler()
        TR.set(a, d, 1.1, .05, .5 + .5 * seg(u, .5, .7))
        dolly(u, (.35, -.45, 1.05), (-.20, -.75, 1.35), (.0, 6, 1.20), (.05, 6, 1.32), 23, (.06, -.06))
        return {}
    return anim


def s_sorry(S, T):
    """Threw it? and I was angry with it... Burghi small on the pavement beside the huge envelope; he takes off his cap; a lamp above him hums."""
    ST = O.stars(800, 51, 70, 1.4, up=True)
    road()
    key(.75)
    R.post((.95, 3.0, 0), 2.3, 0, 170)
    b = R.burghi(hat=False)
    cp = K.empty("cp0", (0, 0, 0))
    R.cap(cp)
    E = K.empty("env", (.80, 2.6, .30))
    E.rotation_euler = (-.22, 0, -.2)
    box(R.CREAM(), E, (0, 0, 0), (.82, .03, .54), bevel=.004)
    k_ = K.pbr("q_evl", (.42, .30, .14), .9)
    for s in (-1, 1):
        box(k_, E, (s * .20, -.018, .12), (.47, .004, .010), (0, s * .57, 0), bevel=0)
    ball(K.pbr("q_tk1", (.55, .10, .015), .8), E, (0, -.018, -.01), (.05, .012, .05))

    def anim(t, lt, u):
        ST(t)
        k = ease(seg(u, .05, .35))
        cp.location = (-.10, 1.98, .66 + .01 * math.sin(3 * t))
        cp.rotation_euler = (.35, .05 * math.sin(2 * t), .2)
        cp.scale = (.9,) * 3
        bu(T, t, lt, b, -.12, 2.35, .12, z=.02 - .02 * k, look=(.4, -.6), wide=.35, brow=-.65, tilt=.12 * k, nod=.10 * k, arms=(1.15, 1.15), blink=lt - 1.)
        dolly(u, (-.30, -.45, 1.10), (.25, -1.15, 1.35), (.10, 2.6, .95), (.25, 2.8, 1.10), 22, (.03, -.04))
        return {}
    return anim
