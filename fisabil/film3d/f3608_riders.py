"""FILM 36, scene 8: passengers without an answer.

Lines: 0 B this is a craft! with passengers! | 1 Z you are not alone. a famous professor said: maybe a sail that somebody made | 2 B I'll write a fine for every passenger! | 3 Z they pointed a huge telescope at it and listened six hours | 4 B what did they say? did they ask for a lawyer? | 5 Z they heard nothing. complete silence | 6 B maybe they are shy! | 7 Z most scientists say: there is no evidence for it at all | 8 B then I'll wipe their names out... very slowly"""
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
SOURCES = [(1, 1, "Space.com"), (3, 3, "Wikipedia"), (5, 5, "Wikipedia"), (7, 7, "Space.com")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_block)), dict(t0=w(1) - .3, f=live(s_sail)), dict(t0=w(2) - .3, f=live(s_fines)), dict(t0=w(3) - .3, f=live(s_dish)),
            dict(t0=w(4) - .3, f=live(s_lawyer)), dict(t0=w(5) - .3, f=live(s_silence)), dict(t0=w(6) - .3, f=live(s_shy)), dict(t0=w(7) - .3, f=live(s_none)),
            dict(t0=w(8) - .3, f=live(s_wipe))]


def s_block(S, T):
    """A roadblock against the sky: cones, barriers, two turning lamps on a night road; Burghi behind it with a megaphone aims at the stars."""
    ST = O.stars(800, 27, 70, 1.5, up=True)
    road()
    key(1.05)
    R.barrier((-.95, 2.75, 0), 1.3, .10)
    R.barrier((.95, 2.75, 0), 1.3, -.10)
    CN = [(R.cone((x, 2.2 + .25 * (i % 2), 0), .8), i) for i, x in enumerate((-1.7, -1.15, -.55, .55, 1.15, 1.7))]
    SR = [R.Siren(None, (x, 2.75, .705), 1.3, 60) for x in (-.95, .95)]
    b = R.burghi()
    E = K.empty("meg", (0, 0, 0))
    V.lathe("meg", [(.035, 0), (.045, .10), (.15, .34), (.16, .34), (.05, .08)], R.SAFF(), E, n=50)
    mu = Mumu("cake", .30)

    def anim(t, lt, u):
        ST(t)
        for i, s in enumerate(SR):
            s.set(t + .5 * i)
        E.location, E.rotation_euler = (.16, 2.62, 1.05), (.75, .25, 0)
        mu.set((lerp(-1.0, 1.5, u), 9, 4.0), .6 * t, 1.)
        bu(T, t, lt, b, .0, 3.05, .0, z=.05 + .05 * abs(math.sin(7 * t)), look=(.3, .9), wide=1.4, brow=.9, tilt=.10 * math.sin(3 * t), arms=(2.3 + .3 * math.sin(9 * t), 1.9), blink=9)
        dolly(u, (-.70, -.85, .55), (.35, -.75, .75), (-.05, 3, 1.10), (.05, 3, 1.18), 21, (.06, -.06))
        return {}
    return anim


def s_sail(S, T):
    """Maybe a sail that somebody made: a thin square of metal cloth as large as a field, stiff with light, comes over a rim of dark; it fills and flutters; honey light comes through it."""
    P.air("blk36", .8)
    ST = O.stars(900, 28, 60, 1.3)
    n = 46
    a, b = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n))
    sl = K.mesh("sal", np.stack([a, 0 * a, b], -1).reshape(-1, 3), OK.grid(n, n), K.pbr("q_sal", (.70, .40, .10), .28, metal=.75, bump=.12, bscale=30), None)
    sl.modifiers.new("t", "SOLIDIFY").thickness = .008
    E = K.empty("sle", (0, 0, 0))
    sl.parent = E
    for x in (-1, 1):
        K.tube("sls", [(x, 0, -1), (0, .0, 1 * 0), (-x, 0, 1)], .014, R.IRON(), E)
    K.light("AREA", (-2.6, .6, 2.6), 330, (1, .78, .42), .9, (.2, 4, 1.3)).visible_glossy = True
    K.light("AREA", (2.8, 2.0, .4), 140, (.35, 1, .74), .9, (.2, 4, 1.3)).visible_glossy = True
    z = R.ziad((-1.05, 2.6, -.15), .45)
    key(.6, (-1, 2.6, 1.1))

    def anim(t, lt, u):
        ST(t)
        q = 1 - np.maximum(np.abs(a), np.abs(b)) ** 2
        A.put(sl, np.stack([a, .30 * (1 - a * a) * (1 - b * b) + .035 * np.sin(5 * a + 4 * t) * np.cos(4 * b - 3 * t) * (.3 + q), b], -1).reshape(-1, 3))
        k = ease(seg(u, .0, .75))
        E.location = (lerp(2.6, .62, k), lerp(6.5, 4.1, k), lerp(2.6, 1.45, k))
        E.rotation_euler = (.25 * math.sin(.8 * t), .5 + .12 * lt, .55 + .30 * math.sin(.6 * t))
        E.scale = (.82,) * 3
        zi(T, t, z, (.50, -.24, 1.36, .3, .1), (-.38, -.22, 1.05, .9, 0), seg(u, .1, .25), yaw=.42, pitch=-.06, brows=.6, blink=lt - 2.1)
        dolly(u, (.35, -.75, 1.05), (-.25, -.80, 1.20), (.0, 3, 1.22), (.05, 3, 1.25), 22, (.05, -.05))
        return {}
    return anim


def s_fines(S, T):
    """A fine for every passenger: he tears and stamps; sheets rise around him like doves until only cap and eyes are seen."""
    road()
    key(1.1)
    b = R.burghi()
    R.desk((0, 2.0, 0), 1.6, .6, .60)
    r = np.random.default_rng(14).random((60, 6))
    SH = [box(R.CREAM(), None, (0, 0, -60), (.17, .004, .24), bevel=0) for _ in range(60)]
    st = R.Ticket and K.empty("bs8", (0, 0, 0))
    V.lathe("bs8", [(0, .24), (.035, .235), (.04, .20), (.018, .14), (.018, .07), (.06, .05), (.06, 0), (0, 0)], K.pbr("q_sh1", (.52, .14, .03), .4, coat=.7), st, n=40)

    def anim(t, lt, u):
        for i, o in enumerate(SH):
            q = (lt * (.45 + .3 * r[i, 0]) + r[i, 1]) % 1
            on = lt * .55 > r[i, 1] * .9
            an = 2 * PI * r[i, 2] + 2.2 * q
            o.location = ((.25 + .75 * q ** .6) * math.cos(an), 2.35 + (.2 + .5 * q) * math.sin(an), .65 + 1.6 * q) if on else (0, 0, -60)
            o.rotation_euler = (3 * lt + 9 * r[i, 3], 2 * r[i, 4] + lt, 5 * r[i, 5])
        hit = max(0, math.sin(9 * t))
        st.location = (.22, 1.95, .61 + .18 * (1 - hit))
        bu(T, t, lt, b, .0, 2.55, .0, z=.10, look=(.4 * math.sin(8 * t), -.3), wide=1.2, brow=-.8, tilt=.05 * math.sin(9 * t), arms=(1.3 + .5 * math.sin(10 * t), 1.3 + .5 * (1 - hit)), blink=9)
        dolly(u, (.45, -.55, 1.15), (-.35, -.50, 1.25), (0, 2.5, 1.10), (0, 2.5, 1.14), 22, (-.05, .06))
        return {}
    return anim


def s_dish(S, T):
    """A huge dish listens: a white... a cream bowl as wide as a valley turns on its tower towards the sky; tiny Ziad with a lamp at its foot; a circle of six lamps goes out one by one: six hours."""
    ST = O.stars(1000, 29, 80, 1.6, up=True)
    P.air("nit36", 1.15)
    M.ground("nit36", .5, m=K.pbr("q_val", (.030, .085, .040), .95, bump=.6, bscale=5, col2=(.055, .070, .025), cscale=.7), amp=.5, flat=7., hills=True)
    E = K.empty("dsh", (.75, 10.5, 3.1))
    pn = K.pbr("q_dsh", (.60, .50, .32), .45, coat=.3)
    q = np.linspace(0, 1, 26)
    o = V.lathe("dsh", [(2.7 * s, .95 * s * s) for s in q] + [(2.7 * s, .95 * s * s - .07) for s in q[::-1]], pn, E, n=96)
    for i in range(24):
        an = 2 * PI * i / 24
        K.tube("dsr", [(2.69 * s * math.cos(an), 2.69 * s * math.sin(an), .95 * s * s + .008) for s in np.linspace(.08, 1, 8)], .008, R.IRON(), E)
    for s in (.35, .62, .85):
        ring(R.IRON(), E, (0, 0, .95 * s * s + .008), 2.7 * s, .008)
    for i in range(4):
        an = PI / 4 + PI / 2 * i
        K.tube("dsf", [(2.3 * math.cos(an), 2.3 * math.sin(an), .70), (0, 0, 2.0)], .035, R.IRON(), E)
    cyl(R.GOLD(), E, (0, 0, 2.0), .16, .34)
    TW = K.empty("dtw", (.75, 10.5, 0))
    for i in range(8):
        an = 2 * PI * i / 8
        K.tube("dtw", [(1.5 * math.cos(an), 1.5 * math.sin(an), 0), (.45 * math.cos(an + .4), .45 * math.sin(an + .4), 2.9)], .045, R.IRON(), TW)
    cyl(R.IRON(), TW, (0, 0, 2.85), .55, .30)
    LM = []
    for i in range(6):
        b_ = K.pbr("q_l6%d" % i, (.30, .20, .08), .2, emit=(1, .58, .12), es=0)
        ball(b_, TW, (-1.25 + .5 * i, -1.95, .30), (.10,) * 3)
        LM.append(b_.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"])
    K.light("AREA", (-4, 3, 6), 900, (1, .78, .46), 2., (.75, 10.5, 3)).visible_glossy = False
    K.light("AREA", (6, 5, 2), 420, (.35, 1, .78), 2., (.75, 10.5, 3)).visible_glossy = False
    z = R.ziad((-.95, 5.2, .02), .35)
    M.lamp((-.60, 5.0, .02), .9, 16)

    def anim(t, lt, u):
        ST(t)
        k = ease(seg(u, .02, .45))
        E.rotation_euler = (lerp(.15, .85, k), lerp(-.55, .15, k), 0)
        for i, s in enumerate(LM):
            s.default_value = 5 * (1 - seg(u, .42 + .085 * i, .46 + .085 * i)) + .05
        zi(T, t, z, (.42, -.28, 1.45, .3, .1), (-.38, -.22, 1.02, .9, 0), seg(u, .1, .25) * (1 - seg(u, .8, .95)), yaw=.35, pitch=-.12, brows=.5, blink=lt - 1.7)
        dolly(u, (-1.1, .2, .75), (.15, .5, 1.15), (.2, 9, 2.2), (.35, 9, 2.35), 22, (.04, -.04))
        return {}
    return anim


def s_lawyer(S, T):
    """Did they ask for a lawyer? Burghi with a horn at his ear leans towards the sky; he puts on tiny glasses... a judge's bow tie and a law book ready."""
    ST = O.stars(600, 30, 60, 1.3, up=True)
    road()
    key(1.1)
    b = R.burghi()
    E = K.empty("hrn", (0, 0, 0))
    V.lathe("hrn", [(.012, 0), (.03, .12), (.07, .28), (.19, .42), (.20, .42), (.08, .26), (.035, .10)], R.GOLD(), E, n=60)
    bk = box(K.pbr("q_cov", (.33, .10, .025), .5, coat=.5), None, (0, 0, 0), (.30, .11, .38), bevel=.015)
    pg = box(R.CREAM(), None, (0, 0, 0), (.27, .085, .39), bevel=.004)

    def anim(t, lt, u):
        ST(t)
        l_ = ease(seg(u, .05, .3))
        E.location, E.rotation_euler = (.24, 1.95, 1.22), (.25, .75 + .05 * math.sin(3 * t), 0)
        for o in (bk, pg):
            o.location = (-.40, 1.92, .72 + .02 * math.sin(5 * t))
            o.rotation_euler = (0, -.15, .3)
        bu(T, t, lt, b, .0, 2.2, .10, z=.02, look=(.8, .8 * l_), wide=1.1, brow=.8, tilt=.18 * l_ + .02 * math.sin(3 * t), arms=(1.25, 2.35), blink=lt - 1.3)
        dolly(u, (-.35, -.55, .95), (.25, -.45, 1.10), (-.02, 2.2, 1.08), (.02, 2.2, 1.12), 22, (.06, -.05))
        return {}
    return anim


def s_silence(S, T):
    """They heard nothing: the needle of a recorder draws a line, straight, straight; the paper runs over the desk, over the edge, down to the floor; one small moth walks along it."""
    P.air("blk36", .7)
    box(O.WOOD(0), None, (0, 3, -.03), (9, 12, .06))
    R.desk((0, 2.6, 0), 2.8, 1.1, .74)
    K.light("AREA", (-2.0, -.6, 2.6), 75, (1, .82, .52), .8, (0, 2.4, .8)).visible_glossy = False
    K.light("SPOT", (.6, 2.2, 2.6), 130, (1, .76, .42), .05, (.3, 2.4, .8), angle=60, blend=.6).visible_glossy = False
    K.light("AREA", (2.8, 2.4, 1.8), 35, (.45, 1, .82), .8, (0, 2.6, .9)).visible_glossy = False
    dr = K.empty("drm", (.95, 2.45, .95))
    cyl(R.CREAM(), dr, (0, 0, 0), .17, .56, (PI / 2, 0, 0))
    for y in (-.31, .31):
        cyl(R.GOLD(), dr, (0, y, 0), .20, .04, (PI / 2, 0, 0))
    n = 90
    s = np.linspace(0, 1, n)
    x = np.where(s < .62, .95 - 2.42 * s / .62, -1.47 - .10 * np.sin(np.minimum(1, (s - .62) / .1) * PI / 2))
    zz = np.where(s < .62, .757 + .18 * np.exp(-((s / .05) ** 2)), .757 - 1.7 * (s - .62))
    pp = K.mesh("ppr", np.stack([np.stack([x, np.full(n, 2.45 + d), zz], -1) for d in (-.25, .25)], 1).reshape(-1, 3), OK.grid(2, n), R.CREAM(), None)
    pp.modifiers.new("t", "SOLIDIFY").thickness = .002
    ln = K.tube("pln", [(float(a), 2.42, float(b) + .004) for a, b in zip(x[2:], zz[2:])], .006, K.pbr("q_tk1", (.55, .10, .015), .8), None)
    nd = K.empty("ndl", (.80, 2.42, .80))
    K.tube("ndl", [(0, 0, 0), (.06, .25, .22), (.10, .60, .22)], .010, R.IRON(), nd)
    mo = K.empty("mth", (0, 0, 0))
    ball(K.pbr("q_mth", (.22, .13, .06), .9), mo, (0, 0, .012), (.032, .011, .011))
    WG = []
    for k in (-1, 1):
        w = ball(K.pbr("q_mtw", (.62, .42, .18), .9, sss=.2), mo, (-.008, k * .035, .018), (.030, .036, .003))
        WG.append((w, k))

    def anim(t, lt, u):
        dr.rotation_euler = (0, -1.1 * lt, 0)
        nd.rotation_euler = (0, .012 * math.sin(3 * t), 0)
        mo.location = (lerp(-.95, .35, u), 2.44 + .03 * math.sin(3 * t), .762)
        mo.rotation_euler = (0, 0, .25 * math.cos(3 * t))
        for w, k in WG:
            w.rotation_euler = (k * (.35 + .5 * abs(math.sin(4 * t)) * (math.sin(1.3 * t) > .4)), 0, 0)
        dolly(u, (-1.25, .95, 1.30), (-.25, 1.15, 1.18), (-.35, 2.45, .80), (.35, 2.45, .82), 25, (.05, -.04))
        return {}
    return anim


def s_shy(S, T):
    """Maybe they are shy: the stone with three round little windows peeps from behind a cone; Burghi waves with two fingers: the windows go dark at once."""
    road()
    key(1.)
    b = R.burghi()
    R.cone((.72, 2.35, 0), 1.7)
    E = K.empty("shy", (0, 0, 0))
    m = Mumu("stone", .42, E)
    WN = []
    for i in range(3):
        g = K.pbr("q_wns%d" % i, (.10, .07, .03), .1, coat=1., emit=(1, .60, .16), es=0)
        x = -.16 + .15 * i
        ring(R.GOLD(), E, (x, -.165 + .02 * abs(i - 1), .02), .042, .010, (PI / 2, 0, 0))
        ball(g, E, (x, -.150 + .02 * abs(i - 1), .02), (.038, .02, .038))
        WN.append(g.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"])

    def anim(t, lt, u):
        k = ease(seg(u, .05, .30)) * (1 - ease(seg(u, .72, .86)))
        E.location = (lerp(.74, 1.18, k), 2.75, .78 + .03 * math.sin(4 * t))
        E.rotation_euler = (0, .12 * math.sin(2 * t), 0)
        for s in WN:
            s.default_value = 3.2 * (1 - seg(u, .62, .66))
        bu(T, t, lt, b, -.42, 2.4, .30, z=.02, look=(.8, -.2), wide=.8 + .3 * k, brow=.9, tilt=.10, yaw=.2, arms=(.6, 1.9 + .4 * math.sin(12 * t) * (.3 < u < .75)), blink=lt - .5)
        dolly(u, (.35, -.70, .95), (-.10, -.55, 1.10), (.15, 2.5, .95), (.22, 2.5, .95), 22, (.05, -.05))
        return {}
    return anim


def s_none(S, T):
    """No evidence at all: Ziad opens the evidence cupboard: many small drawers; he pulls one, two, all of them come out by themselves: each is empty."""
    P.air("blk36", .7)
    box(O.WOOD(0), None, (0, 3, -.03), (9, 12, .06))
    box(K.pbr("q_wal", (.045, .15, .115), .85, bump=.25, bscale=40), None, (0, 4.4, 2), (9, .1, 4.2))
    K.light("AREA", (-2.4, -1.2, 2.9), 100, (1, .82, .52), 1., (0, 2.4, 1.)).visible_glossy = False
    K.light("AREA", (2.8, 1.0, 2.4), 45, (.45, 1, .82), 1., (0, 3.4, 1.4)).visible_glossy = False
    z = R.ziad((-.95, 2.9, 0), .45)
    wd, dk, br = O.WOOD(1), K.pbr("q_drk", (.030, .016, .008), .9), R.GOLD()
    box(wd, None, (.72, 4.0, 1.10), (2.0, .45, 2.10), bevel=.02)
    DW = []
    for j in range(6):
        for i in range(5):
            p = K.empty("dw", (0, 0, 0))
            c = (-.02 + .37 * i, 3.76, .28 + .33 * j)
            box(wd, p, (0, 0, 0), (.33, .025, .29), bevel=.008)
            ball(br, p, (0, -.03, 0), (.022,) * 3)
            box(br, p, (0, -.014, .08), (.12, .004, .05), bevel=0)
            for x in (-.15, .15):
                box(wd, p, (x, .19, -.03), (.012, .36, .20), bevel=0)
            box(dk, p, (0, .19, -.13), (.30, .36, .012), bevel=0)
            DW.append((p, c, ((i * 3 + j * 5) % 11) / 11))

    def anim(t, lt, u):
        for i, (p, c, r) in enumerate(DW):
            k = ease(seg(u, .10 + .55 * r, .22 + .55 * r))
            p.location = (c[0], c[1] - .34 * k + .01 * math.sin(20 * t) * (0 < k < 1), c[2])
        zi(T, t, z, (.55, .15, 1.12 + .25 * math.sin(2 * t), .3, .1), (-.42, -.26, 1.12, .2, .2), 1, yaw=.40 * (1 - seg(u, .7, .85)), brows=.2, blink=lt - 1.2)
        dolly(u, (-.65, -.35, 1.55), (.35, -.15, 1.70), (.05, 3.2, 1.12), (.25, 3.4, 1.12), 22, (.05, -.05))
        return {}
    return anim


def s_wipe(S, T):
    """I'll wipe their names out, very slowly: a long list on a board, he wipes one line after the other with a feather duster, sadly; crumbs of chalk fall."""
    road()
    key(1.05)
    b = R.burghi()
    E = K.empty("brd", (.42, 2.75, 1.15))
    E.rotation_euler.z = -.12
    box(K.pbr("q_brd8", (.012, .062, .046), .85, bump=.2, bscale=30), E, (0, 0, 0), (1.05, .03, 1.35), bevel=.004)
    for x, zc, a, c in ((0, .70, 1.17, .07), (0, -.70, 1.17, .07), (-.55, 0, .07, 1.47), (.55, 0, .07, 1.47)):
        box(O.WOOD(1), E, (x, 0, zc), (a, .06, c), bevel=.01)
    for x in (-.45, .45):
        box(O.WOOD(1), E, (x, .06, -.35), (.05, .04, 1.6), bevel=.005)
    ch = K.pbr("q_chk", (.68, .60, .40), .95, bump=.6, bscale=120)
    r = random.Random(17)
    LN = []
    for i in range(8):
        w = r.uniform(.45, .82)
        pts = [(.44 - w * k / 16, -.022, .52 - .145 * i + .022 * math.sin(2.1 * k + i) * (k % 3 > 0)) for k in range(17)]
        LN.append((K.tube("chk", pts, .010, ch, E), w))
    D_ = K.empty("dst", (0, 0, 0))
    K.tube("dst", [(0, 0, -.35), (0, 0, 0)], .013, O.WOOD(1), D_)
    for i in range(26):
        an = 2.4 * i
        o = ball(K.pbr("q_fth", (.50, .24, .06), .95, sss=.2), D_, (.05 * math.cos(an), .05 * math.sin(an), .09 + .006 * (i % 9)), (.018, .018, .10))
        o.rotation_euler = (-.45 * math.sin(an), .45 * math.cos(an), 0)
    q_ = np.random.default_rng(9).random((160, 4))
    D = W.Dots(160, (.75, .66, .45), .5, "crm")

    def anim(t, lt, u):
        n = seg(u, .04, .96) * 3.2
        for i, (o, w) in enumerate(LN):
            k = max(0, min(1, n - i))
            o.data.bevel_factor_start = k
            o.location.y = 0 if k < 1 else .06
        i = min(7, int(n))
        x = .44 - LN[i][1] * (n - i)
        p = E.matrix_basis @ Vector((x, -.09, .50 - .145 * i))
        D_.location = p + Vector((-.06, -.02, -.04 + .012 * math.sin(16 * t)))
        D_.rotation_euler = (.1, .85, 0)
        q = (q_[:, 0] + .6 * lt) % 1
        D.set(np.stack([p.x + .16 * (q_[:, 1] - .5), p.y - .02 - .05 * q_[:, 2], p.z - 1.0 * q ** 1.6], -1), .0055 * q_[:, 3] * (1 - q))
        bu(T, t, lt, b, -.40, 2.25, .45, z=.05, look=(.7, .3), wide=.4, brow=-.35, tilt=.10, nod=.06, yaw=.15, arms=(.25, 1.75 + .10 * math.sin(8 * t)), blink=lt - .9)
        dolly(u, (-.25, -.70, 1.20), (.25, -.60, 1.15), (.05, 2.5, 1.08), (.10, 2.5, 1.10), 22, (.04, -.05))
        return {}
    return anim
