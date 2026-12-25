"""FILM 45, scene 4: an iceberg is a bad airport.

Lines: 0 B why not land on an iceberg? it is ready made! | 1 Z nice idea... try it! | 2 B a soft landing! I am a skilled pilot! | 3 Z but most of the mountain is under water! | 4 B and why does it not sink whole? | 5 Z when water freezes it stretches... and gets lighter! | 6 B Ziad... why is the airport leaning?! | 7 Z because icebergs roll over all at once! | 8 B you should have begun with that!"""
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
    import marac as L
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import plug as Q
    import punch as R
    import taiga as A
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import cam, live
    from lake import rowboat
    from milpa import glow
    from post import CREAM, INK, LEATHER
    import strata as S0
    import taxi as T0
    import iceship as D0
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "Wikipedia"), (7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_ready)), dict(t0=w(1) - .3, f=live(s_try)), dict(t0=w(2) - .3, f=live(s_soft)), dict(t0=w(3) - .3, f=live(s_under)),
            dict(t0=w(4) - .3, f=live(s_why)), dict(t0=w(5) - .3, f=live(s_swell)), dict(t0=w(6) - .3, f=live(s_tilt)), dict(t0=w(7) - .3, f=live(s_roll)),
            dict(t0=w(8) - .3, f=live(s_wet))]


def _rock(par, loc, s, m, seed=1, sub=3, rough=.22):
    """One lump of ice with broken faces."""
    o = K.prim("ico_sphere", "brg", m, par, loc=loc, radius=1, subdivisions=sub, scale=s)
    r = np.random.default_rng(seed)
    N = r.normal(size=(9, 3))
    N /= np.linalg.norm(N, axis=1)[:, None]
    D = r.uniform(1 - rough * 1.6, 1.02, 9)
    P_ = np.array([v.co[:] for v in o.data.vertices])
    for n_, d in zip(N, D):
        e = P_ @ n_ - d
        P_ -= np.where(e > 0, e, 0)[:, None] * n_
    A.put(o, P_)
    return o


def _field(par, r=1.5):
    """The airport: two rows of lamps, stripes, a wind sock, a hut."""
    for i in range(6):
        for q in (-1, 1):
            cyl(O.BRASS(), par, (-r + r * .4 * i, q * .34, .04), .018, .08)
            ball(glow("i_lmp", (1, .62, .18), 1.2), par, (-r + r * .4 * i, q * .34, .10), .035)
        hb(INK(), par, (-r + .1 + r * .36 * i, 0, .012), (.12, .025, .004), bevel=0)
    K.tube("pol", [(r * .8, .55, 0), (r * .8, .55, .75)], .014, O.WOOD(1), par)
    return K.prim("cone", "sck", S0.TOM(), par, loc=(r * .8 + .17, .55, .72), rot=(0, PI / 2 + .15, 0), radius1=.085, radius2=.045, depth=.34, vertices=24)


def s_ready(S, T):
    """A white mountain with a flat top swims past, lamps lit, a wind sock, a seal in the tower with ear flaps waves two paddles: come in! Burghi on the bow of a boat measures it with both arms."""
    P.air("sea45", 1.2)
    sea = Sea()
    E = K.empty("ber", (0, 0, 0))
    _rock(E, (0, 0, -.35), (2.0, 1.1, 1.10), WICE(), 4)
    _rock(E, (1.1, .5, .2), (.8, .6, .95), WICE(), 8)
    TP = K.empty("top", (0, 0, .62), E)
    cyl(WICE(), TP, (0, 0, -.12), 1.35, .22, n=9).scale = (1.15, .62, 1)
    so = _field(TP, 1.2)
    SL = K.empty("sel", (-.95, .48, .05), TP)
    gm = K.pbr("i_sel", (.14, .12, .085), .35, coat=.6)
    ball(gm, SL, (0, 0, .16), (.15, .20, .20))
    ball(gm, SL, (0, -.05, .40), (.13, .13, .125))
    ey = Eyes(SL, (0, -.155, .43), .5)
    ball(CREAM(), SL, (0, -.15, .355), (.07, .05, .042))
    ball(INK(), SL, (0, -.20, .375), .018)
    for q in (-1, 1):
        ball(S0.TOM(), SL, (q * .135, -.02, .41), (.03, .055, .055))
    PD = [K.empty("pdl", (q * .15, -.04, .22), SL) for q in (-1, 1)]
    for q, o in zip((-1, 1), PD):
        K.tube("pdl", [(0, 0, 0), (q * .16, -.03, 0)], .028, gm, o)
        cyl(MUST(), o, (q * .26, -.03, 0), .08, .014, (PI / 2, 0, 0))
    rb = rowboat((0, 0, 0), 0, 1., (.62, .15, .055))
    b, ts = agent()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        sea.put(t)
        E.location = (lerp(.95, .45, u), 5.8, .20 + .05 * math.sin(1.1 * t))
        E.rotation_euler = (.0, .02 * math.sin(.9 * t), -.12)
        so.rotation_euler = (0, PI / 2 + .15 + .08 * math.sin(6 * t), .1 * math.sin(4 * t))
        for q, o in zip((-1, 1), PD):
            o.rotation_euler = (0, -q * (.5 + .7 * math.sin(6 * t)), 0)
        ey.put(look=(-.3, -.2), blink=lt - 1.4, wide=1.)
        w = .04 * math.sin(1.7 * t)
        rb.location, rb.rotation_euler = (-1.05, 3.1, .02 + w), (0, .05 * math.sin(1.4 * t), .9)
        a = 1.5 + .35 * math.sin(3 * t)
        bu(T, t, lt, b, -1.0, 2.95, .45, z=.16 + w, look=(.6, .1), wide=1.25, brow=.9, tilt=.05 * math.sin(3 * t), arms=(a, a), blink=lt - 1.)
        ts.put(t, 0)
        dolly(u, (-.35, -1.35, 1.35), (.15, -.85, 1.40), (-.05, 4.6, .85), (-.05, 4.6, .92), 27, (.04, -.05))
        return {}
    return anim


def s_try(S, T):
    """Ziad winds a mustard plane up like a toy with a brass key as large as his arm; Burghi inside pulls a flying cap over his ears; the plane trembles on its hind wheel."""
    P.air("cold45", 1.15)
    hb(WICE(), None, (0, 4, -.05), (5, 3, .05), bevel=0)
    alps(3, (12, 18), 3.6)
    PE = K.empty("ply", (0, 0, 0))
    m = MUST()
    ball(m, PE, (0, 0, .62), (.48, .95, .40))
    hb(m, PE, (0, -.12, .52), (1.5, .24, .035), bevel=.03)
    hb(S0.TOM(), PE, (0, .92, .78), (.42, .12, .025), bevel=.02)
    hb(S0.TOM(), PE, (0, .95, .98), (.025, .14, .22), bevel=.02)
    cyl(INK(), PE, (0, -.02, .97), .31, .06, n=40)
    for q in (-1, 1):
        ring(INK(), PE, (q * .38, -.35, .12), .10, .04, (0, PI / 2, 0))
        K.tube("lgg", [(q * .38, -.35, .14), (q * .30, -.25, .42)], .022, O.WOOD(1), PE)
    cyl(O.BRASS(), PE, (0, -.97, .62), .07, .12, (PI / 2, 0, 0))
    PR = K.empty("prp", (0, -1.04, .62), PE)
    hb(O.WOOD(1), PR, (0, 0, 0), (.42, .014, .05), bevel=.012)
    KY = K.empty("key", (-.52, .30, .68), PE)
    cyl(O.BRASS(), KY, (-.12, 0, 0), .025, .26, (0, PI / 2, 0))
    for q in (-1, 1):
        ring(O.BRASS(), KY, (-.30, 0, q * .11), .10, .028, (PI / 2, 0, 0))
    b, ts = agent(hat_=False, coat=False)
    H_ = bpy.data.objects["b_head"]
    V.lathe("avc", [(.40, .02), (.40, .12), (.30, .30), (.12, .38), (0, .39)], LEATHER(), H_, n=50).location = (0, .06, .12)
    for q in (-1, 1):
        hb(LEATHER(), H_, (q * .385, .02, .08), (.03, .09, .16), bevel=.03)
        ring(O.BRASS(), H_, (q * .11, -.24, .47), .085, .018, (PI / 2 - .5, 0, 0))
    z = D0.ziad()
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        sh = .012 * math.sin(38 * t) * (.3 + u)
        PE.location, PE.rotation_euler = (.45, 3.55, sh), (.03 * math.sin(31 * t) * u, 0, .55)
        PR.rotation_euler = (0, 3 * t + 14 * u * u * lt, 0)
        an = 3.2 * lt
        KY.rotation_euler = (an, 0, 0)
        bpy.context.view_layer.update()
        hd = KY.matrix_world @ Vector((-.30, 0, .13))
        z.location = (-.55, 3.25, 0)
        h = hd - z.location
        zi(T, t, z, (min(.46, h.x + .02), h.y - .05, h.z, .1, .5), (-.30, -.19, .98, 1.05, .35), 1, yaw=.55, lean=.05, brows=.9, blink=lt - .8)
        bu(T, t, lt, b, .43, 3.60, .35, z=.52 + sh, look=(-.3, -.1), wide=1.3, brow=.8, tilt=.05 * math.sin(20 * t) * u, arms=(1.8, 1.8), blink=lt - 1.)
        ts.put(t, 0)
        dolly(u, (-.45, -1.35, 1.35), (.25, -1.05, 1.25), (.05, 3.6, .98), (.10, 3.6, 1.0), 27, (-.04, .05))
        return {}
    return anim


def s_soft(S, T):
    """The landing: the plane touches the ice, turns on it like a skater on one foot, three times, leaves a flower in the snow, stops on the last stripe; Burghi bows."""
    P.air("sea45", 1.2)
    sea = Sea()
    TP = K.empty("top", (0, 4.6, .30))
    cyl(WICE(), TP, (0, 0, -.35), 2.7, .7, n=11).scale = (1.1, .62, 1)
    _rock(TP, (2.2, 1.2, .1), (.7, .5, .9), WICE(), 3)
    so = _field(TP, 1.9)
    PL, pr = plane(None, (0, 0, 0), .78)
    SN = Puffs(18, (.88, .92, .76), .3)
    n = 260
    TK = K.mesh("trk", np.zeros((n * 2, 3)), OK.grid(n, 2), K.pbr("i_trk", (.26, .33, .27), .4), None)
    b, ts = agent(hat_=False)
    keylight(1.2, (0, 3., 1.3))

    def pos(k):
        x = lerp(3.6, -.10, 1 - (1 - k) ** 1.7)
        a = 6 * PI * ease(max(0, min(1, (k - .22) / .72)))
        q = .42 * math.sin(PI * max(0, min(1, (k - .25) / .75)))
        return x + q * math.cos(a) * .7, 4.35 + q * math.sin(a) * .7, a

    def anim(t, lt, u):
        sea.put(t)
        k = seg(u, .0, .74)
        x, y, a = pos(k)
        h = 1.15 * max(0, 1 - k / .24) ** 1.6
        PL.location, PL.rotation_euler = (x, y, .33 + h), (.10 * (h > .02), 0, -PI / 2 + a)
        for o in pr:
            o.rotation_euler = (0, 22 * t * (k < 1) + .5, 0)
        P1, P2 = [], []
        for i in range(n):
            kk = min(k, .25 + .75 * i / (n - 1)) if k > .25 else .25
            x1, y1, a1 = pos(kk)
            P1.append((x1 + .014 * math.cos(a1), y1 + .014 * math.sin(a1), .309))
            P2.append((x1 - .014 * math.cos(a1), y1 - .014 * math.sin(a1), .309))
        A.put(TK, np.array(P1 + P2))
        SN.put(t, (x + .1, y, .36), (.7, 0, .5), .13 * (.24 < k < .98) + .001)
        g = ease(seg(u, .74, .84))
        bw = max(0, math.sin(PI * seg(u, .84, .99)))
        bu(T, t, lt, b, x - .05 - .50 * g, y - .02 - .62 * g, lerp(-PI / 2 + a - 6 * PI, .15, g), z=.40 + h - .09 * g + .25 * math.sin(PI * g), look=(0, 0), wide=lerp(1.4, .8, g), brow=lerp(.4, .9, g), nod=.32 * bw, arms=(lerp(.8, 1.9 - .8 * bw, g), .8), blink=lt - 2.)
        ts.put(t, 0)
        so.rotation_euler = (0, PI / 2 + .15 + .08 * math.sin(6 * t), .1 * math.sin(4 * t))
        dolly(u, (.75, -.95, 1.85), (-.05, -.55, 1.50), (.45, 4.4, .72), (-.20, 4.1, .86), 27, (.06, -.04))
        return {}
    return anim


def _cut(top=1.55):
    """The sea cut open like a cake: green water below, sky above. Returns put(t)."""
    hb(K.pbr("i_wcut", (.012, .115, .098), .9), None, (0, 10, top - 6), (14, .05, 6), bevel=0)
    WV = []
    for j, (y, c) in enumerate(((9.6, (.03, .22, .17)), (8.9, (.05, .32, .23)))):
        n = 90
        o = K.mesh("wvc", np.zeros((n * 2, 3)), OK.grid(n, 2), K.pbr("i_wvc%d" % j, c, .7), None)
        WV.append((o, y, j, n))

    def put(t):
        for o, y, j, n in WV:
            x = np.linspace(-9, 9, n)
            zz = top + .07 * np.sin(1.9 * x + 1.3 * t + 2 * j) + .035 * np.sin(4.1 * x - 1.7 * t)
            A.put(o, np.concatenate([np.stack([x, 0 * x + y, zz - .13], -1), np.stack([x, 0 * x + y, zz], -1)]))
    return put


def _fish(m, s=1.):
    E = K.empty("fsh", (0, 0, 0))
    E.scale = (s,) * 3
    ball(m, E, (0, 0, 0), (.20, .07, .11))
    K.prim("cone", "fsh", m, E, loc=(.24, 0, 0), rot=(0, -PI / 2, 0), radius1=.11, radius2=.01, depth=.16, vertices=16).scale = (1, .3, 1)
    for q in (-1, 1):
        ball(CREAM(), E, (-.12, q * .062, .035), .032)
        ball(INK(), E, (-.135, q * .085, .035), .017)
    return E


def s_under(S, T):
    """The sea cut open: on top a small white hat with an airport on it; below, down and down, a mountain; a whale swims behind it and needs a long time; Burghi's lamps are a crumb."""
    P.air("sea45", 1.3)
    wv = _cut(3.05)
    E = K.empty("ber", (0, 0, 0))
    _rock(E, (0, 7.2, 3.25), (.92, .7, .42), WICE(), 6)
    dm = K.pbr("i_dice", (.20, .52, .42), .18, bump=.7, bscale=3, coat=.7)
    _rock(E, (0, 7.2, 1.05), (2.15, 1.2, 2.15), dm, 7, 3, .20)
    _rock(E, (.7, 6.9, -.55), (1.2, .8, 1.35), dm, 9, 3, .24)
    TP = K.empty("top", (0, 7.0, 3.64), E)
    TP.scale = (.34,) * 3
    _field(TP, 1.3)
    PL, pr = plane(TP, (.3, 0, .05), .45, -PI / 2)
    bm = K.pbr("i_whl", (.045, .075, .070), .35, coat=.4)
    W_ = K.empty("whl", (0, 0, 0))
    ball(bm, W_, (0, 0, 0), (1.05, .34, .36))
    ball(CREAM(), W_, (-.25, -.03, -.13), (.78, .30, .25))
    TL = K.empty("tll", (.95, 0, .02), W_)
    K.tube("tll", [(-.15, 0, 0), (.45, 0, .03)], .13, bm, TL, [1.1, .4])
    for q in (-1, 1):
        ball(bm, TL, (.55, q * .20, .04), (.13, .24, .03), (0, 0, -q * .5))
    ey = ball(INK(), W_, (-.66, -.262, .02), .032)
    r = random.Random(3)
    FS = [(_fish((MUST(), S0.TOM(), CREAM())[i % 3], r.uniform(.5, .9)), r.uniform(-3.4, 3.4), r.uniform(4.6, 5.6), r.uniform(-.9, 2.2), r.uniform(.25, .5)) for i in range(16)]
    z = D0.ziad()
    keylight(1.1, (0, 5., 1.3))

    def anim(t, lt, u):
        wv(t)
        E.rotation_euler = (0, .012 * math.sin(.9 * t), 0)
        W_.location, W_.rotation_euler = (lerp(3.6, -2.9, u), 5.35, .30 + .2 * math.sin(1.2 * t)), (0, .06 * math.cos(1.2 * t), 0)
        TL.rotation_euler = (0, .35 * math.sin(2.6 * t), 0)
        for o, x, y, zz, v in FS:
            o.location = ((x - v * t + 3.6) % 7.2 - 3.6, y, zz + .06 * math.sin(3 * t + x))
            o.rotation_euler = (0, 0, .22 * math.sin(9 * t + x))
        z.location = (1.30, 3.45, lerp(1.62, .45, ease(u)))
        zi(T, t, z, (.36, -.24, 1.12, .2, .6), (-.44, -.22, lerp(1.25, .85, u), -.4, .8), 1, yaw=-.40, pitch=.25 * u, tilt=.05 * math.sin(2 * t), brows=.9, blink=lt - .8)
        dolly(ease(u), (.05, -3.2, 3.05), (.05, -3.6, 1.45), (.05, 6, 3.05), (.05, 6, 1.55), 27)
        return {}
    return anim


def s_why(S, T):
    """Burghi in a brass diver's bell cage stands under the mountain and pushes it up with one claw like a waiter with a tray; takes the claw off: it stays; a fish shrugs."""
    P.air("lake45", .95)
    hb(K.pbr("i_deep", (.012, .115, .098), .9), None, (0, 9, 2), (9, .05, 6), bevel=0)
    dm = K.pbr("i_dice", (.20, .52, .42), .18, bump=.7, bscale=3, coat=.7)
    M = _rock(None, (0, 4.2, 2.75), (2.3, 1.3, 1.05), dm, 12, 4, .16)
    b, ts = agent(hat_=False, coat=False)
    H_ = bpy.data.objects["b_head"]
    hm = K.pbr("i_glb", (.80, .88, .66), .03, coat=1., alpha=.06)
    G = ball(hm, H_, (0, 0, .20), .50)
    G.visible_shadow = False
    ring(O.BRASS(), H_, (0, 0, -.17), .33, .05)
    for q in (-1, 1):
        cyl(O.BRASS(), H_, (q * .49, 0, .2), .07, .06, (0, PI / 2, 0))
    HS = K.tube("hos", [(0, 0, 0)] * 9, .030, S0.TOM(), None)
    F_ = [_fish(MUST(), 1.15), _fish(S0.TOM(), .7), _fish(CREAM(), .8)]
    BB = [ball(K.pbr("i_bbl", (.7, .82, .62), .05, coat=1., alpha=.35), None, (0, 0, -9), 1) for _ in range(22)]
    keylight(1.2, (0, 2.8, 1.2))
    K.light("SPOT", (0, 2.2, .1), 160, (.75, 1, .75), .5).rotation_euler = (PI - .5, 0, 0)

    def anim(t, lt, u):
        g = ease(seg(u, .52, .66))
        M.location = (0, 4.2, 2.75 + .03 * math.sin(1.1 * t))
        M.rotation_euler = (0, .02 * math.sin(.8 * t), 0)
        s = math.sin(2.5 * t)
        bu(T, t, lt, b, -.25, 2.95, .1, z=.16 + .05 * s, look=(lerp(.1, .5, g), lerp(.8, .1, g)), wide=1.2, brow=lerp(-.2, .9, g), tilt=.05 * s + .12 * g, arms=(lerp(3.0, 1.2, g), lerp(3.0, 1.9, g)), blink=lt - 1.)
        ts.put(t, 0)
        bpy.context.view_layer.update()
        p = H_.matrix_world @ Vector((-.1, .25, .66))
        A.pts(HS, [p + Vector((-.35 * q ** 1.4 * 3, .5 * q, 2.2 * q - .35 * math.sin(PI * q) + .06 * math.sin(3 * t + 6 * q))) for q in np.linspace(0, 1, 9)])
        F_[0].location, F_[0].rotation_euler = (.68, 2.75, 1.08 + .04 * math.sin(3 * t)), (0, .25 * math.sin(2 * t) * g, .35 + .1 * math.sin(8 * t))
        for i in (1, 2):
            F_[i].location = ((1.8 - .5 * t - i) % 4 - 2, 3.5, .5 + .4 * i)
        for i, o in enumerate(BB):
            f = (.45 * t + i / 22) % 1
            o.location = (-.05 + .12 * math.sin(9 * f + i), 2.85, 1.55 + 1.4 * f)
            o.scale = (.012 + .02 * ((i * 7) % 5) / 5,) * 3
        dolly(u, (.35, -1.05, 1.05), (-.05, -.75, 1.10), (.08, 3.2, 1.22), (.12, 3.2, 1.18), 27, (.05, -.05))
        return {}
    return anim


def s_swell(S, T):
    """Three milk bottles in the frost: the milk freezes, stretches and climbs out of the neck, pushing its little cap up like a polite gentleman; next to it a balance: the cube of ice goes up, the cube of water goes down."""
    P.air("cold45", 1.15)
    hb(O.WOOD(1), None, (0, 3.6, .30), (3, 1.0, .05), bevel=.02)
    for i in range(9):
        hb(O.WOOD(2), None, (-2.8 + .7 * i, 5.6, 1.7), (.33, .05, 1.9), bevel=.02)
    gm = K.pbr("i_gla", (.80, .84, .62), .03, coat=1., alpha=.12)
    BT = []
    for i in range(3):
        x = -1.25 + .52 * i
        g = V.lathe("btl", [(.19, 0), (.20, .03), (.20, .50), (.10, .72), (.10, .86), (.115, .88)], gm, None, n=60)
        g.location, g.visible_shadow = (x, 3.2, .35), False
        V.lathe("mlk", [(0, .02), (.185, .02), (.185, .50), (.088, .71), (.088, .84), (0, .84)], CREAM(), None, n=50).location = (x, 3.2, .35)
        c = cyl(CREAM(), None, (x, 3.2, 1.20), .088, .5)
        E = K.empty("cap", (0, 0, 0))
        V.lathe("cap", [(.125, 0), (.12, .035), (.0, .045)], (S0.TOM(), MUST(), PETR())[i], E, n=40)
        BT.append((c, E, x))
    BE = K.empty("bal", (.86, 3.35, 1.42))
    cyl(O.BRASS(), None, (.86, 3.35, .85), .025, 1.1)
    cyl(O.BRASS(), None, (.86, 3.35, .38), .22, .05, n=40)
    hb(O.BRASS(), BE, (0, 0, 0), (.50, .018, .022), bevel=.01)
    PN = []
    for q in (-1, 1):
        E = K.empty("pan", (0, 0, 0))
        V.lathe("pan", [(0, 0), (.16, .02), (.22, .07)], O.BRASS(), E, n=40)
        for a in range(3):
            K.tube("pan", [(.20 * math.cos(2.1 * a), .20 * math.sin(2.1 * a), .07), (0, 0, .50)], .006, O.BRASS(), E)
        PN.append((q, E))
    block(PN[0][1], (0, 0, .19), (.13, .13, .13))
    wm = K.pbr("i_wcb", (.02, .20, .16), .03, coat=1., alpha=.8)
    WC = hb(wm, PN[1][1], (0, 0, .175), (.115, .115, .115), bevel=.02)
    z = D0.ziad()
    keylight(1.2, (0, 2.6, 1.4))

    def anim(t, lt, u):
        for i, (c, E, x) in enumerate(BT):
            k = ease(seg(u, .05 + .10 * i, .38 + .10 * i))
            h = .36 * k
            c.location = (x, 3.2, 1.19 + h - .25)
            E.location, E.rotation_euler = (x, 3.2, 1.19 + h), (0, .30 * math.sin(3 * t + i) * k, 0)
        g = ease(seg(u, .55, .76)) + .10 * math.sin(7 * t) * seg(u, .55, .7) * (1 - seg(u, .8, 1))
        BE.rotation_euler = (0, .32 * g, 0)
        for q, E in PN:
            E.location = (.86 + q * .48 * math.cos(.32 * g), 3.33, 1.42 - .53 - q * .48 * math.sin(.32 * g))
        WC.rotation_euler = (0, .05 * math.sin(6 * t), 0)
        z.location = (.12, 4.25, 0)
        zi(T, t, z, (.42, -.30, 1.22, .2, .7), (-.42, -.30, lerp(1.35, 1.1, u), -.3, .7), 1, yaw=lerp(-.4, .4, ease(seg(u, .45, .6))), pitch=.08, brows=.9, blink=lt - .8)
        dolly(u, (-.65, -.45, 1.55), (.25, -.45, 1.55), (-.55, 3.4, .98), (.22, 3.4, 1.02), 27, (-.04, .04))
        return {}
    return anim


def s_tilt(S, T):
    """On the ice: a cup of tea slides off the little table, then the table, then the plane, tail first; Burghi leans the other way and holds on to the wind sock pole."""
    P.air("sea45", 1.2)
    sea = Sea()
    TP = K.empty("top", (0, 4.2, .30))
    cyl(WICE(), TP, (0, 0, -.35), 2.7, .7, n=11).scale = (1.1, .62, 1)
    _rock(TP, (2.1, 1.2, .1), (.7, .5, .9), WICE(), 3)
    for i in range(6):
        cyl(O.BRASS(), TP, (-1.9 + .76 * i, .55, .04), .018, .08)
        ball(glow("i_lmp", (1, .62, .18), 1.2), TP, (-1.9 + .76 * i, .55, .10), .035)
    K.tube("pol", [(.30, -.55, 0), (.30, -.55, 1.75)], .026, O.WOOD(1), TP)
    so = K.prim("cone", "sck", S0.TOM(), TP, loc=(.52, -.55, 1.68), rot=(0, PI / 2 + .15, 0), radius1=.12, radius2=.06, depth=.44, vertices=24)
    PL, pr = plane(TP, (0, 0, 0), .80)
    TB = K.empty("tbl", (0, 0, 0), TP)
    cyl(O.WOOD(1), TB, (0, 0, .46), .24, .03, n=40)
    cyl(O.WOOD(1), TB, (0, 0, .23), .025, .46)
    cyl(O.WOOD(1), TB, (0, 0, .015), .14, .03)
    CP = K.empty("cup", (0, 0, 0), TP)
    V.lathe("cup", [(0, .01), (.05, .01), (.075, .10), (.07, .10), (.045, .02)], CREAM(), CP, n=36)
    cyl(K.pbr("i_tea", (.24, .075, .015), .1), CP, (0, 0, .085), .066, .006)
    HK = K.empty("hld", (0, 0, 0), TP)
    b, ts = agent()
    keylight(1.2, (0, 3., 1.3))

    def anim(t, lt, u):
        sea.put(t)
        k = ease(seg(u, .05, 1))
        TP.rotation_euler = (0, .42 * k, 0)                         # right side goes down
        TP.location = (0, 4.2, .30 + .10 * k)
        c = max(0, u - .16) * 5.5
        CP.location = (.95 + min(c * c * .5, 3.4), -.40, .475 if c < .7 else max(.0, .475 - 1.6 * (c - .7) ** 2))
        CP.rotation_euler = (0, 0 if c < .6 else 3 * (c - .6), 0)
        g = max(0, u - .42) * 4.2
        TB.location, TB.rotation_euler = (.95 + min(3.2, .5 * g * g), -.40, .0), (0, min(PI / 2, 1.1 * g), 0)
        p = max(0, u - .30) * 3.6
        PL.location, PL.rotation_euler = (-.95 + min(4, .42 * p * p), .15, .03), (0, 0, PI / 2 + .35 * p)
        so.rotation_euler = (0, PI / 2 + .15 + .08 * math.sin(6 * t), .1 * math.sin(4 * t))
        a = .42 * k
        px, pz = .30 * math.cos(a), -.30 * math.sin(a)
        bu(T, t, lt, b, px - .42, 3.52, lerp(.35, .1, k), z=.30 + .10 * k + pz + .14 * k, look=(lerp(.5, 0, seg(u, .6, .7)), -.1), wide=lerp(1., 1.6, k), brow=1., tilt=-.32 * k + .04 * math.sin(6 * t), arms=(1.7, lerp(1., 2.2 + .3 * math.sin(9 * t), k)), blink=lt - .9)
        ts.put(t, .9 * k)
        dolly(u, (.35, -1.25, 1.35), (.05, -.95, 1.45), (.10, 3.9, .88), (.10, 3.9, .88), 27)
        return {}
    return anim


def s_roll(S, T):
    """From far: the white mountain leans, stops, thinks... and turns over whole; the green belly comes up, streaming; a ring of water runs to us and throws a paper boat with a duck up."""
    P.air("sea45", 1.25)
    sea = Sea()
    E = K.empty("ber", (0, 9, 0))
    _rock(E, (0, 0, .95), (1.55, 1.1, .85), WICE(), 6)
    dm = K.pbr("i_dice", (.20, .52, .42), .18, bump=.7, bscale=3, coat=.7)
    _rock(E, (0, 0, -1.55), (2.35, 1.4, 1.95), dm, 7, 3, .18)
    TP = K.empty("top", (0, 0, 1.66), E)
    TP.scale = (.55,) * 3
    _field(TP, 1.3)
    r = random.Random(7)
    DR = [(ball(K.pbr("i_spr", (.80, .88, .72), .2), None, (0, 0, -9), r.uniform(.03, .09)), r.uniform(-2.6, 2.6), r.uniform(.6, 2.6), r.uniform(-1, 1)) for _ in range(150)]
    RG = [ring(CREAM(), None, (0, 9, .03), 1., .012 + .006 * i) for i in range(3)]
    PB = K.empty("pbt", (0, 0, 0))
    for q in (-1, 1):
        K.mesh("pbt", np.array([(-.34, 0, .16), (.34, 0, .16), (.18, q * .13, 0), (-.18, q * .13, 0), (0, q * .15, .17)]), [(0, 3, 2, 1), (0, 4, 1)], CREAM(), PB)
    K.mesh("pbt", np.array([(-.17, 0, .10), (.17, 0, .10), (0, 0, .42)]), [(0, 1, 2)], CREAM(), PB)
    ball(MUST(), PB, (0, -.02, .20), (.09, .12, .07))
    ball(MUST(), PB, (0, -.10, .31), .06)
    ball(S0.TOM(), PB, (0, -.17, .30), (.03, .04, .013))
    for q in (-1, 1):
        ball(INK(), PB, (q * .035, -.148, .33), .012)
    z = D0.ziad()
    rb = rowboat((0, 0, 0), 0, 1., (.42, .22, .07))
    keylight(1.15, (0, 3., 1.3))

    def anim(t, lt, u):
        k = seg(u, .22, .62)
        a = .20 * ease(seg(u, 0, .2)) + (PI - .20 + 0) * (k * k * (3 - 2 * k)) + .16 * math.sin(6 * (u - .62) * 3) * max(0, 1 - (u - .62) / .38) * (u > .62)
        E.rotation_euler = (0, a, -.15)
        E.location = (.35, 9, lerp(.05, .35, k))
        w = 1.1 * max(0, lt - .30 * lt / max(u, 1e-6))
        sea.put(t)
        for i, o in enumerate(RG):
            q = max(.01, 1.6 + 2.9 * (w - .30 * i))
            o.scale = (q, q * .8, 1) if w > .3 * i else (.001,) * 3
        for o, x, h, v in DR:
            f = max(0, w - .1) * .75
            zz = 4 * h * f * (1.5 - f)
            o.location = (.35 + x * (.6 + .6 * f), 7.8 + v, zz) if f > 0 and zz > 0 else (0, 0, -9)
        q = max(0, 1 - abs(w - 1.9) / .7)
        h = .55 * math.sin(PI / 2 * q)
        PB.location, PB.rotation_euler = (.72, 3.0, .06 + h + .03 * math.sin(2 * t)), (.1, .45 * h * math.sin(9 * t), .5)
        rb.location, rb.rotation_euler = (-1.05, 3.25, .02 + .5 * h), (0, -.3 * h, .7)
        z.location = (-1.02, 3.20, .10 + .5 * h)
        zi(T, t, z, (lerp(.34, .52, k), -.22, lerp(1.0, 1.32, k), .2, .8), (lerp(-.26, -.46, k), -.22, lerp(1.0, 1.30, k), -.2, .8), 1, yaw=.55, pitch=-.03, brows=1., blink=lt - .7)
        dolly(u, (-.25, -1.6, 1.45), (.05, -1.25, 1.50), (.02, 6, 1.12), (.02, 6, 1.12), 27)
        return {}
    return anim


def s_wet(S, T):
    """The mountain is now green and smooth and Burghi sits on its top like a cherry, dripping, the wind sock on his head, a fish in his coat; the plane's tail sticks out of the water."""
    P.air("sea45", 1.2)
    sea = Sea()
    dm = K.pbr("i_dice", (.20, .52, .42), .18, bump=.7, bscale=3, coat=.7)
    M = _rock(None, (.10, 3.7, -.55), (1.75, 1.1, 1.12), dm, 7, 4, .12)
    PL, pr = plane(None, (0, 0, 0), .75)
    b, ts = agent(hat_=False)
    H_ = bpy.data.objects["b_head"]
    SK = K.prim("cone", "sck", S0.TOM(), H_, loc=(.02, .04, .55), rot=(.05, .10, 0), radius1=.30, radius2=.10, depth=.42, vertices=40, bevel=.01)
    ring(CREAM(), H_, (0, .04, .40), .29, .02)
    F_ = _fish(MUST(), .9)
    r = random.Random(2)
    DR = [(ball(K.pbr("i_spr", (.80, .88, .72), .2), None, (0, 0, -9), .016), r.uniform(-.42, .42), r.uniform(-.2, .1), r.random()) for _ in range(26)]
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        sea.put(t)
        w = .05 * math.sin(1.3 * t)
        M.rotation_euler = (0, .03 * math.sin(1.1 * t), 0)
        PL.location, PL.rotation_euler = (1.45, 4.6, -.12 + w), (-1.15, .1 * math.sin(1.2 * t), .4)
        s = math.sin(22 * t) * (.30 < u < .55)
        bu(T, t, lt, b, .0, 3.1, .10 + .10 * s, z=.55 + w, look=(-.35, .1), wide=.85, brow=-.5, tilt=.05 * math.sin(1.1 * t), arms=(1.15, 1.15 + .9 * ease(seg(u, .55, .65))), blink=lt - 1.)
        ts.put(t, 1)
        f = 9 * t
        F_.location, F_.rotation_euler = (.36, 2.72, 1.10 + w), (0, -1.0 + .35 * math.sin(f), .2)
        for o, x, y, p in DR:
            q = (1.1 * t + p) % 1
            o.location = (x * (1 + q * (1 + 1.5 * abs(s))), 2.9 + y, .55 + 1.15 * (1 - q * q))
        dolly(u, (-.45, -1.05, 1.25), (.15, -.45, 1.42), (.10, 3.3, 1.05), (.05, 3.2, 1.20), 27, (-.05, .04))
        return {}
    return anim
