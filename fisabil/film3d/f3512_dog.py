"""FILM 35, scene 12: the scientist and the dog.

Lines: 0 Z and there were those who came and did not want to go back: the scientists! | 1 B who is this who writes faster than the volcano? | 2 Z Foshag. he went on studying him until the end of his life | 3 B why? there are many volcanoes in the world! | 4 Z they were all born before we came. this is the first volcano whose whole life we see, to the end! | 5 B a moment. what end? | 6 Z um... how sweet this dog is! look! | 7 B it sleeps on a volcano?! | 8 Z yes! it went up with them to the top, and slept in the ash! | 9 B Ziad... you run away from my question. what end?"""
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
SOURCES = [(2, 2, "Wikipedia"), (4, 4, "San Diego State University"), (8, 8, "Atlas Obscura")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_tents)), dict(t0=w(1) - .3, f=live(s_writes)), dict(t0=w(2) - .3, f=live(s_foshag)), dict(t0=w(3) - .3, f=live(s_many)),
            dict(t0=w(4) - .3, f=live(s_first)), dict(t0=w(5) - .3, f=live(s_end)), dict(t0=w(6) - .3, f=live(s_dog)), dict(t0=w(7) - .3, f=live(s_sleeps)),
            dict(t0=w(8) - .3, f=live(s_top)), dict(t0=w(9) - .3, f=live(s_question))]


def fills(k=1.):
    K.light("AREA", (-2.2, -1.4, 2.6), 60 * k, (1, .82, .52), 1., (0, 2.2, .9)).visible_glossy = False


def prof(loc=(0, 0, 0), rot=0., s=1., coat=0):
    """A scientist: a field hat of leather, round glasses, a waistcoat, a pipe."""
    f = M.man(loc, rot, s, False)
    lt = K.pbr("w_lha%d" % coat, ((.17, .068, .024), (.10, .12, .045), (.28, .15, .05))[coat], .8, bump=.7, bscale=30)
    V.lathe("fed", [(0, .235), (.09, .24), (.15, .20), (.185, .10), (.205, .03), (.30, .010), (.36, .028), (.362, .018), (.30, -.004), (.19, .01)], lt, f.hat, n=80)
    V.lathe("feb", [(.196, .035), (.196, .075), (.186, .078), (.186, .035)], K.pbr("w_fbd", (.022, .020, .016), .7), f.hat, n=80)
    return f


def notebook(par=None, s=1.):
    E = K.empty("nbk", (0, 0, 0), par)
    E.scale = (s,) * 3
    box(K.pbr("w_nbk", (.020, .11, .075), .7, bump=.4, bscale=40), E, (0, 0, 0), (.26, .20, .016), bevel=.003)
    box(M.CREAM(), E, (0, 0, .012), (.245, .186, .010), bevel=.002)
    box(O.INK(), E, (0, 0, .0175), (.004, .186, .001), bevel=0)
    return E


def tent(loc, rot=0., s=1., m=None):
    E = K.empty("tnt", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    m = m or K.pbr("w_tnt", (.60, .43, .19), .95, bump=.5, bscale=50, sss=.1)
    for q in (-1, 1):
        K.mesh("tnt", [(q * .85, -.9, 0), (q * .85, .9, 0), (0, .9, 1.35), (0, -.9, 1.35)], [(0, 1, 2, 3)], m, E, smooth=False)
        K.mesh("tnt", [(q * .85, -.9, 0), (q * .30, -.95, 0), (0, -.9, 1.35)], [(0, 1, 2)], m, E, smooth=False)
    K.mesh("tnt", [(-.85, .9, 0), (.85, .9, 0), (0, .9, 1.35)], [(0, 1, 2)], m, E, smooth=False)
    for y in (-.9, .9):
        cyl(O.WOOD(1), E, (0, y, .70), .022, 1.45)
    ball(glow("w_tin", (1, .55, .14), .8), E, (0, .3, .55), (.10, .10, .13))
    return E


def s_tents(S, T):
    """Those who came and did not want to go back: tents on the black slope in the evening, lit from inside; three hats beside each other in the grass... in the ash, telescopes on the mountain; it puffs; three pencils move at once."""
    M.ground("aft35", .8, M.ASCHE())
    fills()
    cn = M.Cone((.4, 12.0, 0), 4, 200, 60, 260, 60, watt=500)
    tent((-2.4, 5.2, 0), .4)
    tent((2.8, 5.8, 0), -.35, 1.05, K.pbr("w_tn2", (.10, .17, .070), .95, bump=.5, bscale=50))
    F = [prof((-.95 + .95 * i, 2.9 + .10 * (i % 2), 0), PI + .1 * (1 - i), .96, i) for i in range(3)]
    NB = [notebook(None, 1.) for _ in F]
    PC = [K.tube("pcl", [(0, 0, 0), (0, 0, .15)], .009, U.SAFF()) for _ in F]

    def anim(t, lt, u):
        pf = max(math.exp(-5 * max(0, u - x)) * (u > x) for x in (.18, .52, .80))
        cn.set(t, 4.4, 4.2, .3 + pf, smk=.9 + .4 * pf, sh=4.6, ss=1., sw=1.5, bs=.7 + .5 * pf)
        for i, f in enumerate(F):
            w = math.sin(24 * t + i) * (pf > .12)
            f.pose(t, look=(0, .3), nod=.16 if pf > .12 else -.14, tilt=.03 * w, a=(.30, -.40, 1.02 + .02 * w), b=(-.16, -.44, 1.0), blink=9)
            x, y = f.R.location.x, f.R.location.y
            NB[i].location, NB[i].rotation_euler = (x + .10, y + .44, .98), (-.35, 0, 0)
            PC[i].location, PC[i].rotation_euler = (x - .26 + .02 * w, y + .42, 1.0), (.3, -.4 + .1 * w, 0)
        dolly(u, (-.75, -.35, 1.35), (.40, -.75, 1.45), (.0, 4, 1.10), (.05, 4, 1.35), 22, (-.05, .05))
        return {}
    return anim


def s_writes(S, T):
    """Who writes faster than the volcano? close: glasses, a pencil that smokes; pages fly over the shoulder; Burghi beside him tries to catch them all, has one on the face."""
    M.ground("aft35", .85, M.ASCHE())
    fills(1.4)
    cn = M.Cone((-1.6, 12.0, 0), 4, 160, 60, 220, 60, watt=400)
    f = prof((-.42, 2.35, 0), .12, 1., 0)
    nb = notebook(None, 1.35)
    pc = K.tube("pcl", [(0, 0, 0), (0, 0, .17)], .011, U.SAFF())
    SM = M.smoke(8, 3, (.34, .28, .20))
    b = M.burghi()
    r = np.random.default_rng(4).random((14, 5))
    PG = [box(M.CREAM(), None, (0, 0, -9), (.22, .16, .003), bevel=0) for _ in range(14)]
    fp = box(M.CREAM(), None, (0, 0, -9), (.24, .004, .17), bevel=0)

    def anim(t, lt, u):
        cn.set(t, 4.3, 4.1, .5 + .5 * math.sin(3 * t), smk=1., sh=4.5, ss=1., sw=1.5, bs=.8)
        w = math.sin(38 * t)
        f.pose(t, look=(.1 * w, -.7), nod=.18, wide=.6, brow=.4, a=(.16, -.52, .92), b=(-.20 + .06 * w, -.54, 1.02 + .02 * w), blink=9)
        nb.location, nb.rotation_euler = (-.44, 1.83, .90), (.55, 0, .12)
        pc.location, pc.rotation_euler = (-.60 + .06 * w, 1.79, .97), (.1, -.35 + .2 * w, 0)
        SM(t, (-.58, 1.80, 1.02), .7, .7, .2, .5, .05)
        for i, o in enumerate(PG):
            q = (u * 2.6 + r[i, 0]) % 1
            o.location = (lerp(-.40, 1.6 * (r[i, 1] - .25), q), lerp(1.95, 2.0 + 1.4 * r[i, 2], q), .95 + 1.5 * q - 1.35 * q * q + .10 * math.sin(8 * q + i))
            o.rotation_euler = (4 * q + i, 5 * q * r[i, 3], 6 * q)
        k = seg(u, .55, .60)
        x = .58
        s = math.sin(9 * t)
        bu(T, t, lt, b, x, 2.45, .15 * s, z=.03 + .08 * abs(s), look=(-.4 * s, .4), wide=1.35, brow=.8, tilt=.10 * s, arms=(2.1 + .5 * s, 2.1 - .5 * s), blink=9)
        yw = .15 * s
        fp.location, fp.rotation_euler = ((x + .42 * math.sin(yw) + .06, 2.45 - .44 * math.cos(yw), 1.20 + .08 * abs(s)), (.05, .25, yw)) if k > 0 else ((0, 0, -9), (0, 0, 0))
        dolly(u, (-.40, -.45, 1.05), (.25, -.30, 1.12), (.0, 2.4, 1.0), (.10, 2.4, 1.05), 22, (-.05, .05))
        return {}
    return anim


def s_foshag(S, T):
    """Foshag, until the end of his life: the same man on the same stool, the same view; the seasons go over him: the hair goes white under the hat, the notebooks beside him become a tower, the mountain behind grows; he writes."""
    M.ground("aft35", .9, M.ASCHE())
    fills(1.3)
    cn = M.Cone((1.5, 11.0, 0), 4, 200, 60, 240, 60, watt=400)
    f = prof((.0, 2.4, -.16), .10, 1., 0)
    cyl(O.WOOD(1), None, (0, 2.62, .16), .24, .32)
    nb = notebook(None, 1.25)
    ST = [box(K.pbr("w_bk%d" % (i % 4), ((.020, .11, .075), (.30, .075, .018), (.42, .22, .045), (.10, .055, .030))[i % 4], .8, bump=.4, bscale=40), None, (-.82 + .02 * math.sin(3 * i), 2.25 + .02 * math.cos(5 * i), .03 + .058 * i), (.34, .26, .052), (0, 0, .12 * math.sin(7 * i)), bevel=.004) for i in range(22)]
    wh = K.pbr("w_whr", (.72, .66, .54), .9, bump=.8, bscale=50)
    HR = [ball(wh, f.hat, (.205 * q, -.02 + .05 * j, -.075 - .03 * j), (.035, .055, .060)) for q in (-1, 1) for j in range(2)]
    HR += [ball(wh, f.hat, (.045 * q, -.262, -.215), (.050, .022, .020), (0, .3 * q, 0)) for q in (-1, 1)]
    sn = K.light("AREA", (-3, 2, 5), 260, (1, .80, .46), 1.5, (0, 2.4, .6))
    sn.visible_glossy = False
    D = W.Dots(160, (.12, .095, .072), .05, "ash")
    r = np.random.default_rng(3).random((160, 4))

    def anim(t, lt, u):
        k = ease(seg(u, .02, .95))
        cn.set(t, 2.2 + 2.4 * k, 2.4 + 2.0 * k, .5 + .5 * math.sin(4 * t), smk=1., sh=4.5, ss=.9, sw=1.4, bs=.8)
        a = 2 * PI * 5 * u
        sn.location = (4.5 * math.cos(a), 2.0, 1.2 + 4 * abs(math.sin(a)))
        sn.rotation_euler = (Vector((0, 2.4, .6)) - sn.location).to_track_quat("-Z", "Y").to_euler()
        sn.data.energy = 320 * abs(math.sin(a)) + 20
        w = math.sin(20 * t)
        f.pose(t, look=(.1 * w, lerp(-.6, .25, seg(u, .86, .94))), nod=lerp(.14, -.03, seg(u, .86, .94)), wide=.3, brow=.4, a=(.18, -.50, .84), b=(-.18 + .04 * w, -.52, .92), blink=lt - 1.2)
        nb.location, nb.rotation_euler = (.02, 1.86, .70), (.5, 0, .1)
        for i, o in enumerate(ST):
            q = seg(u * 23, i, i + 1)
            o.location.z = .03 + .058 * i + .5 * (1 - q) ** 2 if q > 0 else -9
        wq = seg(u, .45, .75)
        for i, o in enumerate(HR):
            b_ = (.035, .055, .060) if i < 4 else (.050, .022, .020)
            o.scale = tuple(v * wq + 1e-4 for v in b_)
        g = (r[:, 0] + .20 * t) % 1
        D.set(np.stack([3 * (r[:, 1] - .5), 1.5 + 1.6 * r[:, 2], 2.4 * (1 - g)], -1), .005 + .008 * r[:, 3])
        dolly(u, (-.55, -.65, 1.05), (.10, -.60, 1.05), (-.12, 2.5, .80), (-.15, 2.5, .88), 22, (-.04, .04))
        return {}
    return anim


def s_many(S, T):
    """There are many volcanoes in the world: Burghi with a big globe between the claws; on it little cones smoke everywhere; he spins it, all smoke in spirals; a small cone falls off, he puts it back, the wrong way up."""
    M.ground("aft35", .9, M.ASCHE())
    fills(1.5)
    b = M.burghi()
    G_ = K.empty("glb", (0, 0, 0))
    G_.scale = (.82,) * 3
    ball(K.pbr("w_sea", (.020, .20, .19), .35, bump=.3, bscale=9, coat=.4), G_, (0, 0, 0), .36)
    ld = K.pbr("w_lnd", (.36, .27, .070), .9, bump=.6, bscale=20)
    r = random.Random(7)
    for i in range(9):
        a, e = 2.4 * i, math.asin(-.8 + 1.6 * i / 8)
        for j in range(5):
            a2, e2 = a + r.uniform(-.35, .35), e + r.uniform(-.3, .3)
            d = Vector((math.cos(a2) * math.cos(e2), math.sin(a2) * math.cos(e2), math.sin(e2)))
            o = ball(ld, G_, d * .325, (.105 + .05 * r.random(), .105, .045))
            o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    CN = []
    for i in range(26):
        a, e = 2.4 * i + .4, math.asin(-.92 + 1.84 * i / 25)
        d = Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)))
        c = K.prim("cone", "cns", K.pbr("w_cns", (.085, .046, .028), .95, bump=.6, bscale=30), G_, loc=d * .395, radius1=.038, radius2=.012, depth=.06, vertices=20)
        c.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        ball(glow("w_cnl", (1, .20, 0), 1.2), G_, d * .425, .011)
        CN.append(d)
    CNa = np.array(CN)
    D = W.Dots(26 * 9, (.22, .17, .13), .06, "pfs")
    q0 = np.random.default_rng(3).random((26, 9))
    fc = K.prim("cone", "cnf", K.pbr("w_cns", (.085, .046, .028), .95), None, loc=(0, 0, -9), radius1=.045, radius2=.014, depth=.075, vertices=20)

    def anim(t, lt, u):
        sp = 2.2 * u + 9 * ease(seg(u, .35, .70))
        p = Vector((.10, 1.62, .62 + .02 * math.sin(3 * t)))
        G_.location, G_.rotation_euler = p, (.35, .12, sp)
        R = np.array(G_.rotation_euler.to_matrix())
        g = (q0 + .5 * t) % 1
        P_ = (CNa @ R.T)[:, None, :] * (.355 + .20 * g[..., None]) + np.array(p)
        P_[..., 2] += .10 * g
        D.set(P_.reshape(-1, 3), (.007 + .020 * g * (1 - g) * 4 * .6).reshape(-1))
        f = seg(u, .70, .84)
        fc.location, fc.rotation_euler = ((.45 + .35 * f, 1.5, .86 + .35 * f - 1.1 * f * f) if 0 < f else (0, 0, -9)), (6 * f, 4 * f, 0)
        bu(T, t, lt, b, .10, 2.35, 0, z=.03, look=(.5 * seg(u, .72, .8), lerp(-.25, -.7, seg(u, .72, .8))), wide=1.2 + .2 * seg(u, .72, .8), brow=.7, tilt=.08 * math.sin(3 * t), arms=(1.5, 1.5 + .4 * seg(u, .72, .8)), blink=lt - .9)
        dolly(u, (-.50, -.50, 1.10), (.35, -.40, 1.15), (.08, 2.1, .95), (.12, 2.1, .98), 22, (-.05, .05))
        return {}
    return anim


def s_first(S, T):
    """The first whose whole life we see: a row of drawings on a cord between two tents, like washing: the crack, the small heap, the house high hill, the mountain, the mountain with smoke; the last sheet is empty; it moves in the wind; the camera stops at it."""
    M.ground("aft35", .95, M.ASCHE())
    fills(1.4)
    cn = M.Cone((3.0, 14.0, 0), 4, 160, 60, 220, 60, watt=500)
    K.tube("cln", [(-3.4, 2.7, 1.72), (0, 2.72, 1.58), (3.4, 2.7, 1.72)], .010, M.CREAM())
    dk, rd, gr = mat("w_dd1", (.045, .032, .025), .8), mat("w_dd2", (.80, .22, .012), .7), mat("w_dd3", (.14, .22, .06), .8)
    SH = []
    for i in range(6):
        E = K.empty("sht", (-1.75 + .78 * i, 2.70, 1.60 + .010 * (i - 2.5) ** 2))
        box(M.CREAM(), E, (0, 0, -.38), (.66, .006, .72), bevel=.002)
        for q in (-1, 1):
            box(O.WOOD(1), E, (.22 * q, -.004, 0), (.024, .030, .075))

        def flat(V_, m, y):
            o = K.mesh("dfl", [(a, y, -.38 + c) for a, c in V_], [tuple(range(len(V_)))], m, E, smooth=False)
            return o
        if i < 5:
            flat([(-.30, -.32), (.30, -.32), (.30, -.18), (-.30, -.18)], gr if i < 3 else dk, -.0045)
        if i == 0:
            flat([(-.22, -.26), (-.08, -.22), (.06, -.27), (.20, -.21), (.21, -.23), (.06, -.295), (-.08, -.245), (-.22, -.28)], rd, -.007)
        elif i < 5:
            h, w = (.10, .24, .38, .44)[i - 1], (.12, .20, .27, .29)[i - 1]
            flat([(-w, -.19), (w, -.19), (.04, -.19 + h), (-.04, -.19 + h)], dk, -.007)
            flat([(-.04, -.19 + h), (.04, -.19 + h), (.07, -.11 + h), (.02, -.14 + h), (0, -.08 + h), (-.03, -.14 + h), (-.06, -.11 + h)], rd, -.008)
        SH.append(E)
    z = M.ziad((-1.75, 3.15, 0), .1)

    def anim(t, lt, u):
        cn.set(t, 4.8, 4.6, .5 + .5 * math.sin(3 * t), smk=1., sh=4.6, ss=1., sw=1.5, bs=.8)
        for i, e in enumerate(SH):
            e.rotation_euler = (.14 * math.sin(2.1 * t + .9 * i) + .05, .03 * math.sin(1.7 * t + i), 0)
        k = ease(seg(u, .04, .90))
        x = lerp(-1.95, 1.75, k)
        s = math.sin(6 * t) * (.05 < u < .88)
        z.location = (x - .55, 2.25, .03 * abs(s))
        zi(T, t, z, (.44, -.36, 1.12, .3, .2), (-.44, -.36, 1.12 + .05 * s, .3, .2), 1, yaw=.25, tilt=.03 * s, pitch=-.02, brows=.4, blink=lt - 1.1)
        dolly(k, (-1.95, -.35, 1.10), (1.75, -.10, 1.15), (-1.55, 2.8, 1.20), (1.95, 2.8, 1.25), 23, (-.03, .03))
        return {}
    return anim


def s_end(S, T):
    """A moment. what end? the empty sheet between us and Burghi: his shadow behind the paper; he lifts it from below with a claw, looks under it; nothing; his face; the wind stops."""
    M.ground("aft35", .9, M.ASCHE())
    fills(1.4)
    K.light("AREA", (.4, 5.2, 2.0), 160, (1, .72, .34), .6, (0, 2, 1.1)).visible_glossy = False
    b = M.burghi()
    n = 40
    a, v = np.meshgrid(np.linspace(-.62, .62, n), np.linspace(0, 1.05, n))
    pp = K.mesh("pps", np.zeros((n * n, 3)), OK.grid(n, n), K.pbr("w_pps2", (.80, .66, .42), .9, sss=.4))
    K.tube("cln", [(-3, 1.75, 1.74), (0, 1.75, 1.68), (3, 1.75, 1.74)], .009, O.WOOD(0))
    for q in (-1, 1):
        box(O.WOOD(1), None, (.42 * q, 1.745, 1.68), (.026, .035, .085))

    def anim(t, lt, u):
        k = ease(seg(u, .22, .45))
        th = 2.35 * k
        s = v / 1.05
        cz = 1.68 - v * math.cos(th * .9)
        cy = 1.75 - v * math.sin(th * .9) - .03 * np.sin(5 * a + 2.5 * t) * s * (1 - k)
        A.put(pp, np.stack([a, cy, cz], -1).reshape(-1, 3))
        bu(T, t, lt, b, 0, 2.30, .0, z=.03, look=(.25 * math.sin(2.5 * t) * (1 - k), lerp(0, .15, k)), wide=lerp(1.0, 1.2, k), brow=lerp(.2, .85, k), tilt=lerp(0, .14, seg(u, .5, .7)), arms=(1.0, lerp(1.1, 2.55, k)), blink=lt - 2.)
        dolly(u, (.30, -.75, 1.10), (-.05, -.20, 1.12), (.0, 2.0, 1.12), (.0, 2.1, 1.10), 23, (.04, -.03))
        return {}
    return anim


def curl(par=None, loc=(0, 0, 0), s=1.):
    """The dog asleep: curled up like a bun in the ash. Returns (E, act(t))."""
    E = K.empty("dgs", loc, par)
    E.scale = (s,) * 3
    fu, wh, dk = K.pbr("dgf", (.52, .24, .07), .85, bump=.9, bscale=34, sss=.1), K.pbr("dgw", (.95, .84, .64), .85, bump=.9, bscale=34, sss=.15), O.INK()
    P_ = []
    for i in range(15):
        a = -.4 + 3.9 * i / 14
        r = .17 + .045 * math.sin(PI * i / 14)
        P_.append((ball(fu, E, (.27 * math.cos(a), .23 * math.sin(a), .15), (r, r, r * .95)), .15))
    K.tube("dgs", [(-.28, -.10, .10), (-.18, -.30, .10), (.02, -.34, .10), (.14, -.30, .14)], .045, fu, E, [1.3, 1.1, .9, .4])
    hd = K.empty("dhd", (.22, -.20, .17), E)
    ball(fu, hd, (0, 0, .02), (.15, .15, .125))
    ball(wh, hd, (-.10, -.08, -.03), (.095, .070, .060), (0, 0, .65))
    ball(dk, hd, (-.185, -.125, -.005), (.028, .024, .020))
    for q, (x, y) in ((1, (.06, .12)), (-1, (.10, -.10))):
        ball(K.pbr("dge", (.30, .12, .035), .85, bump=.9, bscale=34), hd, (x, y, .06), (.075, .045, .11), (.5 * q, .9, 0))
    for x, y in ((-.075, -.128), (-.125, .010)):
        K.tube("lid", [(x - .025, y - .012, .055), (x, y - .018, .043), (x + .025, y - .005, .055)], .007, dk, hd)
    for y in (-.12, .02):
        ball(wh, E, (.02, -.26 + y * .5, .055), (.10, .048, .042))

    def act(t, k=1.):
        b_ = .5 + .5 * math.sin(1.9 * t)
        for o, z in P_:
            o.location.z = z + .012 * b_
        hd.location.z = .17 + .010 * b_
        hd.rotation_euler = (0, .03 * b_, 0)
    return E, act


def s_dog(S, T):
    """Um... how sweet this dog is: Ziad's face: the eyes go left, right, up; finds help; the finger; we follow: at the rim of the crater, in the warm ash, a bun of fur."""
    M.ground("aft35", .85, M.ASCHE())
    fills(1.4)
    cn = M.Cone((-1.7, 9.5, 0), 4, 160, 60, 200, 50, watt=300)
    z = M.ziad((-.55, 2.6, 0), .10)
    E, act = curl(None, (.72, 2.1, .02), 1.15)
    ball(M.ASCHE(), None, (.72, 2.12, -.02), (.62, .52, .07))

    def anim(t, lt, u):
        cn.set(t, 3.0, 3.0, .5 + .5 * math.sin(3 * t), smk=.9, sh=3.6, ss=.75, bs=.9)
        act(t)
        k = ease(seg(u, .40, .52))
        y_ = .35 * math.sin(6 * t) * (1 - k)
        zi(T, t, z, (lerp(.16, .60, k), lerp(-.30, -.38, k), lerp(1.50, .92, k), lerp(2.0, 1., k), .1), RR, 1, yaw=lerp(y_, .50, k), pitch=lerp(-.12, .22, k), brows=.75, blink=lt - .7)
        dolly(ease(seg(u, .25, .95)), (-.60, -.35, 1.35), (.20, -.15, .95), (-.35, 2.5, 1.32), (.30, 2.4, .72), 23, (-.04, .04))
        return {}
    return anim


def s_sleeps(S, T):
    """It sleeps on a volcano?! Burghi lies with the chin on the ground before the dog's nose; the nose blows a small hole into the ash with every breath; boom behind: stones fly; the ear moves once; it snores on."""
    M.ground("aft35", .8, M.ASCHE())
    fills(1.4)
    cn = M.Cone((.2, 8.5, 0), 4, 200, 60, 320, 60, watt=350)
    E, act = curl(None, (.42, 2.0, .02), 1.25)
    ball(M.ASCHE(), None, (.42, 2.02, -.02), (.66, .56, .07))
    b = M.burghi()
    D = W.Dots(60, (.30, .24, .18), .05, "snf")
    r = np.random.default_rng(3).random((60, 4))

    def anim(t, lt, u):
        pf = math.exp(-4 * max(0, u - .52)) * (u > .52)
        cn.set(t, 2.9, 2.9, .3 + 1.3 * pf, smk=.9 + .6 * pf, sh=3.6 + pf, ss=.75, bs=.8 + .9 * pf)
        act(t)
        q = (r[:, 0] + .30 * t) % 1
        D.set(np.stack([.42 + 1.25 * (.03 - .32 * q * (.5 + r[:, 1])), 2.0 + 1.25 * (-.33 - .06 * q + .10 * (r[:, 2] - .5)), .03 + .10 * q * r[:, 3]], -1), .008 * r[:, 3] * (1 - q))
        k = seg(u, .52, .56)
        bu(T, t, lt, b, -.62, 2.15, .60 - .4 * k, z=-.36 + .16 * k, look=(lerp(.7, .3, k), lerp(-.55, .55, k)), wide=lerp(1.0, 1.45, k), brow=.8, nod=.16 * (1 - k), tilt=.10, arms=(1.8 + .6 * k, 1.8 + .6 * k), blink=lt - .8)
        sx, sz = M.shock(t, .016 * pf)
        dolly(u, (-.30 + sx, -.35, .62 + sz), (.25 + sx, -.45, .72), (.0, 2.2, .58), (.05, 2.2, .72), 22, (-.05, .04))
        return {}
    return anim


def s_top(S, T):
    """It went up with them to the top and slept in the ash: a line of small figures climbs the steep black flank; the dog in front, tail up; at the rim it turns three times and lies down; the scientists stand with open notebooks round it."""
    P.air("aft35", 1.05)
    fills()
    K.light("AREA", (5, 2, 6), 500, (1, .74, .38), 2., (0, 6, 1.5)).visible_glossy = False
    n, m = 170, 90
    x, q = np.meshgrid(np.linspace(-14, 14, n), np.linspace(0, 1, m))
    y = 2.0 + 9 * q
    z0 = -.6 + 5.2 * q ** .96 - .035 * np.abs(x - 1.2) ** 1.7 + .10 * CO.noise(x * .9, y * .9, 4)
    K.mesh("slp", np.stack([x, y, z0], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("w_slp", (.055, .038, .029), .95, bump=1., bscale=10, col2=(.13, .080, .050), cscale=3))

    def H_(x_, y_):
        qq = (y_ - 2.0) / 9
        return -.6 + 5.2 * qq ** .96 - .035 * abs(x_ - 1.2) ** 1.7
    F = [prof((0, 0, 0), 0, .62, i) for i in range(3)]
    dE, dact = W.dog(None, .62)
    cE, cact = curl(None, (0, 0, -9), .72)
    SM = M.smoke(40, 3, (.13, .10, .078))

    def path(s):
        x_, y_ = lerp(-1.7, .95, s), lerp(3.2, 6.6, s)
        return x_, y_, H_(x_, y_)

    def anim(t, lt, u):
        SM(t, (1.4, 11.0, 4.4), 1.2, 4., 1.6, .12, .9)
        s = min(1, u / .62)
        for i, f in enumerate(F):
            g = max(0, .86 * s - .13 * (i + 1) + .13)
            if u > .62:
                g = .86 - .13 * i
            x_, y_, z_ = path(g)
            st = math.sin(8 * t + 2 * i) * (u < .62)
            f.R.location, f.R.rotation_euler.z = (x_, y_, z_ + .05 * abs(st)), (PI - .65 if u < .62 else PI - .9)
            f.pose(t, look=(0, -.2), lean=.22 if u < .62 else .06, nod=.05 if u < .62 else .22, tilt=.06 * st, a=(.40, -.30, 1.0 + .15 * st), b=(-.40, -.30, 1.0 - .15 * st), blink=9)
        x_, y_, z_ = path(min(1., s + .10 * (1 - s) + .02))
        tn = ease(seg(u, .62, .80))
        dE.location = (x_, y_, z_ + .05 * abs(math.sin(11 * t)) * (u < .62)) if u < .82 else (0, 0, -9)
        dE.rotation_euler.z = PI - .8 + 6 * PI * tn
        dact(t, look=(0, .2))
        cE.location = (x_, y_ - .10, z_ + .02) if u >= .82 else (0, 0, -9)
        cact(t)
        dolly(u, (-1.4, -1.0, 1.35), (.55, 1.1, 3.0), (-.6, 5, 1.10), (.75, 6.4, 2.35), 23, (-.08, .04))
        return {}
    return anim


def s_question(S, T):
    """You run away from my question: Burghi comes from the depth, slowly, straight towards us, until the face fills the picture; behind him the mountain, whose smoke is... thinner; what end?"""
    M.ground("aft35", .85, M.ASCHE())
    fills(1.4)
    cn = M.Cone((.9, 11.0, 0), 4, 160, 60, 200, 60, watt=400)
    b = M.burghi()

    def anim(t, lt, u):
        cn.set(t, 4.2, 4.2, .5 + .3 * math.sin(2 * t), smk=lerp(1., .45, u), sh=4., ss=.9, sw=1.4, bs=lerp(.8, .3, u))
        k = ease(seg(u, .0, .75))
        bu(T, t, lt, b, lerp(-.35, .0, k), lerp(3.6, 1.55, k), .04 * math.sin(2 * t), z=.03, look=(.0, .10), wide=1.05, brow=lerp(.1, .85, seg(u, .5, .8)), nod=.02, tilt=lerp(0, .12, seg(u, .55, .8)), arms=(1.0, 1.0), blink=lt - 1.7)
        cam((lerp(.15, -.05, u), -.35, lerp(1.10, 1.16, u)), (lerp(.0, .02, u), 2, lerp(1.02, 1.12, k)), 23, roll=lerp(.03, -.03, u))
        return {}
    return anim
