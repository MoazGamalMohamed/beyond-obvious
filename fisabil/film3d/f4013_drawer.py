"""FILM 40, scene 13: the old drawer.

Lines: 0 Z then November came... and he fell silent once more! | 1 B and the humming stayed! that means he is alive! | 2 Z yes! but who understands a computer fifty years old? | 3 B my grandfather does! but he is asleep! | 4 Z then we search the old papers! | 5 B paper... and dust... and a spider! hello, madam! | 6 Z I found it! this happened to him forty five years ago! | 7 B and how did they mend him then? | 8 Z they put everything back as it was at the start... and his voice came back!"""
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
SOURCES = [(0, 0, "NASA"), (4, 4, "NASA"), (6, 6, "NASA"), (8, 8, "NASA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_silent)), dict(t0=w(1) - .3, f=live(s_hum)), dict(t0=w(2) - .3, f=live(s_museum)), dict(t0=w(3) - .3, f=live(s_grandpa)),
            dict(t0=w(4) - .3, f=live(s_archive)), dict(t0=w(5) - .3, f=live(s_drawer)), dict(t0=w(6) - .3, f=live(s_found)), dict(t0=w(7) - .3, f=live(s_tools)),
            dict(t0=w(8) - .3, f=live(s_domino))]


def s_silent(S, T):
    """He sings out letters into the night, one flock after another... they stop in mid air, hang, and fall like leaves in autumn; his mouth still moves; nothing comes."""
    st = S0.night(1300, 141)
    S0.sunlight((-.5, .66, -.42), 2.2)
    keylight(1.15, (0, 3.2, 1.2))
    v = Postman(True)
    n = 26
    LT = [S0.letter(None, (0, 0, -9), .62, i % 3) for i in range(n)]
    LV = [K.mesh("lvs", [(-.05, 0, 0), (0, -.012, .035), (.06, 0, 0), (0, -.012, -.035)], [(0, 1, 2, 3)], mat("s_lvs%d" % (i % 3), ((.66, .24, .03), (.74, .46, .06), (.46, .14, .03))[i % 3], .7), None) for i in range(40)]
    g = np.random.default_rng(4).random((40, 5))

    def anim(t, lt, u):
        st(t)
        ts = .40                                                 # part of the shot where it stops
        D = lt / max(u, 1e-4) if u > 0 else 1.
        tc = min(lt, ts * D)
        fl = max(0, lt - ts * D - .35)
        for i, o in enumerate(LT):
            f = tc * .55 - i * .055
            on = f > 0 and f < 1.15
            p = Vector((.0, 2.85, 1.12)).lerp(Vector((1.9, 2.2 + 1.2 * g[i, 0], 1.0 + 1.5 * g[i, 1])), max(0, f)) + Vector((0, 0, .12 * math.sin(7 * f + i)))
            d = max(0, fl - .5 * g[i, 2])
            p.z -= .55 * d * d + .15 * d
            p.x += .12 * math.sin(4 * d + i) * min(1, d * 2)
            o.location = p if on else (0, 0, -9)
            o.scale = (.62 * min(1, max(0, f) * 4),) * 3
            o.rotation_euler = (.5 * math.sin(3 * tc + i) + .6 * d, .4 * math.sin(2 * tc + i) + 1.2 * d * (-1) ** i, .3)
        for i, o in enumerate(LV):
            q = (g[i, 0] + .16 * t) % 1
            o.location = (-2.8 + 5.6 * g[i, 1] + .3 * math.sin(3 * q * 3 + i), 1.8 + 2.6 * g[i, 2], 3.2 - 3.6 * q)
            o.rotation_euler = (3 * t * g[i, 3] + i, 2 * t, i)
            s = 1.2 * seg(u, ts, ts + .15)
            o.scale = (max(.001, s),) * 3
        si = u > ts
        v.E.location, v.E.rotation_euler = (-.75, 3.1, .06 + .03 * math.sin(2 * t)), (0, 0, .10)
        v.pose(t, go=1.5 * tc, look=(.7, .1 - .5 * seg(u, .6, .75)), wide=.7 + .6 * si, brow=.6 + .4 * si, blink=lt - ts * D - .7 if si else lt - .8, hum=1.0 * (not si), smile=.9 if not si else -.7 + .5 * abs(math.sin(9 * t)) * (u < .7))
        dolly(u, (1.05, -1.35, .95), (-.20, -1.40, 1.30), (.15, 3, 1.18), (.0, 3, 1.18), 23, (.07, -.05))
        return {}
    return anim


def s_hum(S, T):
    """From the far postman a brass string runs to Burghi's claw; it shivers; he lays his ear on it, his whole body begins to hum, his bow tie turns like a propeller; he beams."""
    st = S0.night(1200, 142)
    S0.sunlight((-.5, .66, -.42), 2.2)
    keylight(1.25, (-.6, 2.6, 1.3))
    U.planks(1.5, 3.8, 2.2, 0)
    v = Postman(True, s=.8)
    K.light("POINT", (1.9, 6.2, 2.4), 60, (1, .84, .56), .3)
    b = S0.burghi()
    ST_ = K.tube("stg", [(0, 0, 0)] * 90, .010, GOLD(), None)
    RG = [ring(glow("s_hmr%d" % i, (1, .70, .28), .6), None, (0, 0, 0), 1, .006, (PI / 2, 0, 0)) for i in range(5)]

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .15, .38))
        v.E.location, v.E.rotation_euler = (2.1, 7.4, .72 + .05 * math.sin(2 * t)), (0, 0, -.3)
        v.pose(t, go=1.5 * t, look=(-.6, -.1), wide=.4, brow=.7, blink=lt - 1.6, hum=.9, smile=.2)
        a = Vector((-.12, 2.18, 1.34))
        e = v.E.matrix_basis @ Vector((0, -.36, 1.02))
        d = (e - a)
        up = Vector((0, 0, 1))
        A.pts(ST_, [tuple(a.lerp(e, q) + up * (-.18 * math.sin(PI * q) * (1 - .8 * k) + .050 * math.sin(PI * q) ** .5 * math.sin(26 * q - 34 * t) * (.35 + .65 * k)) + Vector((0, .03 * math.sin(PI * q) * math.sin(31 * t + 19 * q), 0))) for q in np.linspace(0, 1, 90)])
        sh = .010 * math.sin(52 * t) * k
        bu(T, t, lt, b, -.52 + sh, 2.40, .45, z=.13 + abs(sh), look=(.6, .3), wide=.5 + .5 * (u > .5), brow=.7, tilt=-.20 * k + sh, arms=(1.2 + 1.0 * seg(u, .5, .65), 1.85), blink=lt - 1.0)
        for i, o in enumerate(RG):
            f = (i / 5 + .9 * t) % 1
            o.location, o.scale = (-.52, 2.55, 1.28), (.30 + .55 * f,) * 3
            o.hide_render = k < .9
            OK.ES(o.data.materials[0], .6 * (1 - f) ** 1.5)
        dolly(u, (-1.15, -.95, 1.05), (.25, -1.15, 1.45), (-.05, 3.2, 1.22), (.10, 3.2, 1.35), 24, (-.06, .05))
        return {}
    return anim


def s_museum(S, T):
    """A computer as a dinosaur of steel cupboards: two reels as eyes, a beard of cable, a walking stick; in front young engineers with tablets shrug one after another; it yawns out punched paper."""
    M.people()
    P.air("arc40", 1.)
    U.planks(-3, 7, 6., 0)
    hb(mat("s_hwl", (.11, .17, .10), .8), None, (0, 6.0, 1.7), (5, .05, 1.8), bevel=0)
    keylight(1.3, (0, 3.8, 1.2))
    for x in (-2.0, 2.0):
        S0.lamp((x, 3.6, 2.9), 60, 1.2)
    CM = K.empty("cmp", (0, 4.6, 0))
    bd = mat("s_cbd", (.62, .52, .30), .5, coat=.4)
    for x, h_ in ((-1.05, 1.75), (0, 2.35), (1.05, 1.75)):
        hb(bd, CM, (x, 0, h_ / 2), (.50, .36, h_ / 2), bevel=.05)
    hb(S0.WALN(1), CM, (0, -.42, .30), (.48, .12, .30), bevel=.02)
    RE = []
    for s in (-1, 1):
        e = K.empty("rel", (s * .235, -.385, 1.80), CM)
        cyl(S0.CREAM(), e, (0, 0, 0), .20, .03, (PI / 2, 0, 0), 70, .006)
        ball(S0.INK(), e, (0, -.022, 0), (.095, .010, .095))
        for i in range(3):
            a = 2 * PI * i / 3
            ball(S0.WALN(0), e, (.145 * math.cos(a), -.018, .145 * math.sin(a)), (.030, .006, .030))
        RE.append((e, s))
        ring(O.BRASS(), CM, (s * .235, -.405, 1.80), .225, .014, (PI / 2, 0, 0))
    K.tube("gls", [(-.03, -.42, 1.82), (0, -.43, 1.85), (.03, -.42, 1.82)], .010, O.BRASS(), CM)
    BRW = [K.tube("brw", [(s * .06, -.41, 2.09), (s * .22, -.43, 2.15), (s * .42, -.41, 2.07)], .035, mat("s_bun", (.62, .58, .46), .8, bump=.8, bscale=20), CM, [.6, 1.2, .3]) for s in (-1, 1)]
    MO = hb(S0.INK(), CM, (0, -.365, 1.36), (.27, .012, .045), bevel=.01)
    PPR = K.mesh("ppt", [(0, 0, 0)] * 60, OK.grid(2, 30), S0.PAPER(1), None)
    r = random.Random(3)
    BRD = []
    for i in range(24):
        x = -.36 + .72 * i / 23
        BRD.append((K.tube("brd", [(0, 0, 0)] * 6, .014, (S0.TOM(), U.SAFF(), S0.CREAM(), mat("s_c1", (.090, .24, .11), .6))[i % 4], CM), x, r.uniform(.45, .85), r.random()))
    LMP = [ball(glow("s_cl%d" % (i % 4), ((1, .30, .03), (1, .70, .2), (.45, 1, .40), (1, .5, .08))[i % 4], 1.5), CM, (s * (.75 + .15 * (i % 5)), -.37, .75 + .16 * (i // 5)), .022) for s in (-1, 1) for i in range(20)]
    K.tube("stk", [(1.75, -.30, 0), (1.72, -.30, 1.0), (1.62, -.30, 1.14), (1.50, -.30, 1.05)], .030, S0.WALN(1), CM)
    FK = [folk(k, (x, 2.75, 0), PI + a) for k, x, a in (("clerk2", -1.35, .35), ("clerk1", -.72, .15), ("mason", .80, -.2), ("sailor", 1.42, -.4))]
    TB_ = [hb(S0.INK(), None, (0, 0, 0), (.10, .008, .14), bevel=.01) for _ in FK]

    def anim(t, lt, u):
        ya = math.sin(PI * seg(u, .42, .86))
        bl = 1 if (lt % 1.9) > .12 else .1
        for e, s in RE:
            e.rotation_euler.y = 2.2 * t * s
            e.scale.z = (1 - .72 * ya) * bl
        for o, s in zip(BRW, (-1, 1)):
            o.location.z = .07 * ya + .015 * math.sin(3 * t)
        MO.scale.z = .045 * 1 + .12 * ya
        CM.scale = (1 - .015 * ya, 1, 1 + .035 * ya)
        for o, x, l_, q in BRD:
            A.pts(o, [(x * (1 - .25 * j / 5) + .03 * math.sin(2 * t + 5 * q + j * .8) * j / 5, -.40 - .05 * math.sin(PI * j / 5), 1.24 - l_ * j / 5) for j in range(6)])
        for i, o in enumerate(LMP):
            o.hide_render = math.sin(5 * t + 2.3 * i) < -.2
        le = 2.4 * ease(seg(u, .46, .95))
        A.put(PPR, [((s * .16) + .05 * math.sin(4 * le * j / 29 + t), 4.22 - min(.9, le * j / 29 * .9) - .15 * math.sin(3 * le * j / 29), max(.03, 1.36 - max(0, le * j / 29 - .25) ** 1.4 * .85)) for j in range(30) for s in (-1, 1)])
        PPR.hide_render = le <= .02
        for i, (f, tb) in enumerate(zip(FK, TB_)):
            q = max(0, math.sin(2.6 * t - 1.4 * i))
            f.R.location.z = .04 * q
            f.R.rotation_euler.y = .10 * math.sin(2.6 * t - 1.4 * i)
            f.pose(t, look=(0, .5), wide=.8, brow=.8 * q)
            tb.location = (f.R.location.x + .18, 2.98, .92 + .05 * q)
            tb.rotation_euler = (.5, 0, .2)
        dolly(u, (-.95, -1.1, 1.85), (.65, -1.35, 1.45), (0, 4.2, 1.22), (0, 4.2, 1.28), 22, (-.07, .05))
        return {}
    return anim


def s_grandpa(S, T):
    """Grandfather Burghi: copper and rust, moustache of wire wool, a steam whistle for a cap; he sleeps in a hammock under two cog wheels, every snore blows the whistle and lifts Burghi's cap; Burghi tiptoes."""
    P.air("ktc40", 1.)
    U.planks(-3, 6, 6., 1)
    hb(mat("s_gwl", (.34, .23, .09), .9, bump=.2, bscale=5), None, (0, 4.6, 1.8), (5, .05, 1.9), bevel=0)
    keylight(1.2, (0, 2.8, 1.2))
    for i in range(5):
        ring(S0.WALN(1), None, (-1.8 + .9 * i, 4.5, 2.35 + .12 * (i % 2)), .24, .035, (PI / 2, 0, 0))
        ball(S0.CREAM(), None, (-1.8 + .9 * i, 4.52, 2.35 + .12 * (i % 2)), (.22, .01, .22))
        ball((S0.TOM(), U.SAFF(), mat("s_c1", (.090, .24, .11), .6))[i % 3], None, (-1.8 + .9 * i, 4.50, 2.32 + .12 * (i % 2)), (.11, .01, .13))
    ru = mat("s_gcp", (.52, .24, .075), .4, metal=.5, coat=.3, bump=.4, bscale=7, col2=(.30, .30, .15), cscale=2)
    for s in (-1, 1):
        K.tube("pst", [(.45 + s * 1.45, 3.2, 0), (.45 + s * 1.45, 3.2, 1.9)], .05, S0.WALN(1), None)
        ball(GOLD(), None, (.45 + s * 1.45, 3.2, 1.95), .075)
    n, m = 40, 12
    HM = K.mesh("hmk", [(0, 0, 0)] * (n * m), OK.grid(n, m), mat("s_hmk", (.66, .50, .22), .95, bump=.8, bscale=26, col2=(.60, .20, .05), cscale=5), None)
    RP = [K.tube("rop", [(0, 0, 0)] * 4, .012, S0.LEATHER(), None) for _ in range(6)]
    GP = K.empty("gpa", (0, 0, 0))
    ball(ru, GP, (0, 0, 0), (.33, .30, .29))
    ring(O.BRASS(), GP, (0, 0, 0), .325, .022, (0, PI / 2, 0))
    HD = K.empty("ghd", (-.55, 0, .16), GP)
    K.tube("gnk", [(-.30, 0, .04), (-.42, 0, .10)], .07, IRON(), GP)
    ball(ru, HD, (0, 0, 0), (.27, .25, .25))
    for s in (-1, 1):
        ball(mat("s_glid", (.42, .18, .05), .5, coat=.3), HD, (-.02 + s * .095, -.205, .055), (.080, .06, .080))
        K.tube("gld", [(-.02 + s * .095 - .065, -.262, .04), (-.02 + s * .095, -.272, .022), (-.02 + s * .095 + .065, -.262, .04)], .008, S0.INK(), HD)
        ring(O.BRASS(), HD, (-.02 + s * .095, -.245, .055), .092, .009, (PI / 2, 0, 0))
        for j in range(5):
            K.tube("mst", [(-.02 + s * .01, -.255, -.055), (-.02 + s * .13, -.285, -.06 - .012 * j), (-.02 + s * .25, -.26, -.02 - .035 * j)], .016, mat("s_bun", (.62, .58, .46), .8, bump=.8, bscale=20), HD, [.6, 1, .2])
    WHS = K.empty("whs", (-.04, 0, .25), HD)
    V.lathe("whs", [(.03, 0), (.03, .06), (.055, .07), (.055, .17), (.035, .18), (.035, .20), (.055, .21), (.05, .27), (0, .30)], GOLD(), WHS, n=50)
    WHL = K.empty("gwh", (.52, 0, -.02), GP)
    ring(Q.RUBBER(), WHL, (0, 0, 0), .12, .045, (PI / 2, 0, 0))
    K.tube("gfk", [(.28, 0, 0), (.52, 0, -.02)], .025, O.BRASS(), GP)
    ARM = K.tube("gar", [(0, -.28, .02), (.02, -.36, -.2), (.04, -.38, -.50)], .030, IRON(), GP)
    ball(ru, GP, (.04, -.38, -.53), .05)
    SM_ = S0.Smoke(14, (.80, .66, .42), 7, "s_gst")
    b = S0.burghi(cap_=False)
    CP = S0.cap(None, (0, 0, 0), 1.)
    CPE = CP[0] if isinstance(CP, (tuple, list)) else CP

    def anim(t, lt, u):
        ph = 2.4 * t
        q = math.sin(ph)
        ex = max(0, q)
        sw = .06 * math.sin(1.2 * t)
        c = Vector((.45 + sw, 3.2, .92))
        A.put(HM, [(c.x + (i / (n - 1) - .5) * 2.3, 3.2 + (j / (m - 1) - .5) * .66 * (.35 + .65 * math.sin(PI * i / (n - 1))), 1.38 - .72 * math.sin(PI * i / (n - 1)) ** .8 + .30 * abs(j / (m - 1) - .5) ** 1.5 * math.sin(PI * i / (n - 1))) for j in range(m) for i in range(n)])
        for i, o in enumerate(RP):
            s = -1 if i < 3 else 1
            A.pts(o, [(.45 + s * 1.45, 3.2, 1.72), (.45 + s * 1.38, 3.2 + .03 * (i % 3 - 1), 1.62), (.45 + s * 1.26 + sw, 3.2 + .07 * (i % 3 - 1), 1.48), (c.x + s * 1.15, 3.2 + .11 * (i % 3 - 1), 1.38)])
        GP.location = c + Vector((.10, 0, .10 + .015 * q))
        GP.scale = (1 + .02 * q, 1, 1 + .05 * q)
        HD.rotation_euler = (0, -.12 - .06 * q, 0)
        WHS.scale = (1 + .15 * ex, 1 + .15 * ex, 1 + .25 * ex)
        w_ = GP.location + Vector((-.62, 0, .72))
        P_, R_ = [], []
        for i in range(14):
            f = ((ph / (2 * PI)) % 1) * 1.6 - .05 * i * .6
            on = 0 < f < 1
            P_.append((w_.x - .35 * f + .10 * math.sin(3 * i) * f, w_.y - .25 * f, w_.z + .85 * f))
            R_.append(.16 * math.sin(PI * f) * (.5 + .5 * ((i * .37) % 1)) if on else 0)
        SM_.set(np.array(P_), np.array(R_))
        tp = abs(math.sin(4.2 * t))
        x = lerp(-1.75, -1.05, ease(seg(u, 0, .75)))
        bu(T, t, lt, b, x, 2.45, .55, z=.12 + .06 * tp * (u < .75), look=(.7, .0) if u < .7 else (-.1, .2), wide=.6 + .4 * ex, brow=.8, tilt=.06 * math.sin(4.2 * t), arms=(1.3, 1.9 + .25 * math.sin(3 * t)), blink=lt - 1.2)
        CPE.location, CPE.rotation_euler = (x + .01, 2.45, 1.52 + .12 + .06 * tp * (u < .75) + .20 * ex), (0, -.25 * ex, .55)
        dolly(u, (.85, -1.0, 1.35), (-.55, -1.2, 1.25), (-.05, 3, 1.08), (-.10, 3, 1.10), 22, (.07, -.05))
        return {}
    return anim


def drawers(E, x, s, n=30, seed=1):
    """A cliff of drawers along y at x, facing the aisle."""
    r = random.Random(seed)
    for j in range(9):
        for i in range(n):
            y = -1.5 + .78 * i
            hb((S0.WALN(1), S0.WALN(2), S0.WALN(0))[r.randrange(3)], E, (x, y, .24 + .44 * j), (.05, .37, .20), bevel=.014)
            hb(S0.CREAM(), E, (x - s * .054, y, .30 + .44 * j), (.003, .10, .045), bevel=.002)
            ball(O.BRASS(), E, (x - s * .075, y, .17 + .44 * j), .028)
            if r.random() < .07:
                hb(S0.WALN(0), E, (x - s * .20, y, .24 + .44 * j), (.16, .34, .17), bevel=.01)
                for q in range(5):
                    hb(S0.PAPER(q % 3), E, (x - s * (.10 + .05 * q), y, .40 + .44 * j + .03 * r.random()), (.004, .28, .14), (0, .1 * s * r.random(), 0), 0)


def s_archive(S, T):
    """A canyon of drawers that ends nowhere, lamp after lamp; Ziad stands on a rolling ladder and shoots along the wall, papers whirl after him."""
    P.air("arc40", .7)
    hb(mat("s_shf", (.24, .15, .06), .35, coat=.6), None, (0, 12, -.02), (1.8, 16, .02), bevel=0)
    for s in (-1, 1):
        drawers(None, s * 1.75, s, 30, 5 + s)
        cyl(O.BRASS(), None, (s * 1.62, 12, 2.62), .022, 32, (PI / 2, 0, 0), 16)
    for i in range(8):
        S0.lamp((0, .8 + 3.2 * i, 2.75), 58, 1.2)
    keylight(.55, (0, 3, 1.2))
    LD = K.empty("ldr", (0, 0, 0))
    for y in (-.22, .22):
        K.tube("ldr", [(.62, y, .10), (1.60, y, 2.66)], .026, S0.WALN(2), LD)
        ring(Q.RUBBER(), LD, (.62, y, .07), .05, .022, (0, PI / 2, 0))
    for i in range(8):
        f = (i + .6) / 8.6
        cyl(S0.WALN(2), LD, (.62 + .98 * f, 0, .10 + 2.56 * f), .018, .44, (PI / 2, 0, 0))
    z = S0.ziad((0, 0, 0), 0)
    PP_ = [hb(S0.PAPER(i % 3), None, (0, 0, -9), (.10, .13, .002), bevel=0) for i in range(34)]
    g = np.random.default_rng(6).random((34, 5))

    def anim(t, lt, u):
        y = lerp(13.5, 2.5, ease(seg(u, -.12, .90)))
        vy = 1 if u < .85 else 0
        LD.location = (0, y, 0)
        z.location = (.66, y - .02, .62)
        z.rotation_euler = (0, .06, .15)
        zi(T, t, z, (.52, .12, 1.28, .4, .8), (-.62, -.30 + .06 * math.sin(6 * t), 1.38, 1.0, .8), 1, yaw=.15 * math.sin(2 * t), lean=.02, brows=.8, blink=lt - 1.1)
        for i, o in enumerate(PP_):
            q = (g[i, 0] + .55 * t) % 1
            o.location = (-1.3 + 2.4 * g[i, 1] + .2 * math.sin(6 * q + i), y + .4 + 5.5 * q, .5 + 1.9 * g[i, 2] + .3 * math.sin(5 * q + 3 * i) - .5 * q)
            o.rotation_euler = (5 * t * g[i, 3] + i, 4 * t * g[i, 4], i)
        dolly(u, (-.95, -1.35, .85), (.25, -1.25, 1.55), (0, 5, 1.25), (.10, 3, 1.35), 21, (-.09, .06))
        return {}
    return anim


def s_drawer(S, T):
    """Inside a giant drawer: hills of old paper; Burghi dives up out of it with a sheet on his cap, sneezes dust, stands nose to nose with a spider that wears glasses and knits; he lifts the sheet politely."""
    P.air("ktc40", .55)
    hb(S0.WALN(1), None, (0, 4.6, 1.3), (3.2, .06, 1.4), bevel=0)
    for s in (-1, 1):
        hb(S0.WALN(0), None, (s * 2.6, 2.6, 1.0), (.06, 3., 1.2), bevel=0)
    keylight(1.25, (0, 2.6, 1.0))
    K.light("AREA", (0, 3.6, 4.), 60, (1, .80, .48), 1.4, (0, 2.8, .4))
    g = np.random.default_rng(15)
    for i in range(210):
        x, y = g.uniform(-2.5, 2.5), g.uniform(1.6, 4.5)
        h_ = .25 + .50 * math.exp(-((x + 1.6) / .8) ** 2) + .55 * math.exp(-((x - 1.7) / .8) ** 2) + .25 * (y - 1.6) / 3
        hb(S0.PAPER(i % 3), None, (x, y, g.uniform(.0, 1) ** .5 * h_), (.26, .34, .004), (g.normal() * .22, g.normal() * .22, g.uniform(0, 6)), 0)
    b = S0.burghi(cap_=True)
    SH_ = hb(S0.PAPER(1), None, (0, 0, 0), (.20, .27, .004), bevel=0)
    SP = K.empty("spd", (0, 0, 0))
    m = mat("s_spd", (.095, .060, .035), .5, bump=.6, bscale=26, coat=.3)
    ball(m, SP, (.18, .0, .08), (.23, .20, .20))
    ball(m, SP, (-.10, 0, .02), (.155, .15, .14))
    import sea5 as Z5
    ey = Z5.eyes(SP, .050, .062, -.125, .055)
    for e, _ in ey:
        e.location.x += -.10
    for s in (-1, 1):
        ring(GOLD(), SP, (-.10 + s * .062, -.175, .055), .060, .007, (PI / 2, 0, 0))
    ball(mat("s_bun", (.62, .58, .46), .8, bump=.8, bscale=20), SP, (-.08, .03, .19), (.09, .08, .075))
    LG = [K.tube("spl", [(0, 0, 0)] * 6, .016, m, SP, [1.2, 1.1, 1, .9, .7, .4]) for _ in range(8)]
    TH_ = K.tube("thr", [(0, 0, 0)] * 2, .003, S0.CREAM(), None)
    ND = [cyl(O.BRASS(), SP, (0, 0, 0), .006, .30) for _ in range(2)]
    SF = K.mesh("spf", [(0, 0, 0)] * 40, OK.grid(4, 10), mat("s_scf", (.70, .30, .040), .95, bump=1., bscale=30, col2=(.80, .52, .10), cscale=9), SP)
    DS = W.Dots(200, (.66, .54, .32), .15, "s_ddu")
    q = g.random((200, 4))

    def anim(t, lt, u):
        up = ease(seg(u, .04, .18))
        z_ = lerp(-1.0, .22, up)
        sz = math.exp(-((u - .30) / .035) ** 2)
        hl = ease(seg(u, .66, .76))
        bu(T, t, lt, b, -.52, 2.45, .55 * seg(u, .45, .55), z=z_ + .05 * sz, look=(.8 * seg(u, .45, .55), .1), wide=.7 - 1.3 * sz + .5 * (u > .5), brow=.7, tilt=.05 * math.sin(3 * t), nod=.25 * sz + .10 * math.sin(PI * seg(u, .72, .90)), arms=(1.2 + 1.2 * hl, 1.2), blink=9)
        SH_.location, SH_.rotation_euler = (-.52 - .16 * hl, 2.40, z_ + 1.53 + .30 * hl + .05 * sz), (.08, -.10 - .5 * hl, .4)
        dn = ease(seg(u, .34, .54))
        p = Vector((.42, 2.35, lerp(3.1, 1.42, dn) + .03 * math.sin(2.2 * t)))
        SP.location, SP.rotation_euler = p, (0, .05 * math.sin(2 * t), .0)
        A.pts(TH_, [tuple(p + Vector((.18, .05, .25))), (.60, 2.4, 4.2)])
        Z5.look(ey, -.9, -.1, .050, lt - 2.6, .5)
        for i, o in enumerate(LG):
            s = -1 if i % 2 else 1
            k_ = i // 2
            if k_ == 0:
                h = Vector((-.14 + s * .05, -.30, -.12 + .02 * math.sin(12 * t + PI * (i % 2))))
                A.pts(o, [S0._bez(Vector((-.10 + s * .10, -.08, -.04)), Vector((-.12 + s * .24, -.28, .10)), h, j / 5) for j in range(6)])
            else:
                a = .35 + .55 * k_
                A.pts(o, [(.05 + s * .12 + s * r_ * .52 * math.cos(a * .5 - .2), .02 + (.12 * k_ - .2) * r_, .04 + .55 * math.sin(PI * r_ ** .8) * (.9 - .15 * k_) - (.30 + .10 * k_) * r_ + .03 * math.sin(3 * t + i) * r_) for r_ in np.linspace(0, 1, 6)])
        for i, o in enumerate(ND):
            s = -1 if i == 0 else 1
            o.location, o.rotation_euler = (-.14 + s * .06, -.32, -.10 + .02 * math.sin(12 * t + PI * i)), (.2, s * (.8 + .15 * math.sin(12 * t + PI * i)), 0)
        A.put(SF, [(-.22 + .055 * i, -.32 + .01 * math.sin(i + j), -.14 - .040 * j) for j in range(10) for i in range(4)])
        f = np.clip(seg(u, .29, .62) * (1.3 - .5 * q[:, 0]), 0, 1)
        DS.set(np.stack([-.45 + 1.8 * (q[:, 1] - .5) * f ** .5, 2.1 - 1.2 * f ** .5 * q[:, 2], 1.25 + .8 * (q[:, 3] - .4) * f ** .5 - .4 * f * f], 1), .011 * (f > 0) * (1 - f))
        dolly(u, (.55, -.95, 1.35), (-.25, -.75, 1.45), (-.10, 2.6, 1.02), (0, 2.5, 1.28), 25, (.06, -.05))
        return {}
    return anim


def s_found(S, T):
    """Ziad shoots up out of a mountain of paper, a yellow sheet in the raised hand; all other sheets fly up round him in a spiral; on the sheet a small drawing of the postman and a red ring round one line."""
    P.air("arc40", .7)
    U.planks(-3, 6, 6., 0)
    for s in (-1, 1):
        E = K.empty("dwl", (s * 2.6, 0, 0))
        drawers(E, 0, s, 12, 9 + s)
    hb(mat("s_hwl", (.11, .17, .10), .8), None, (0, 6.0, 1.7), (5, .05, 2.2), bevel=0)
    for x in (-1.3, 1.3):
        S0.lamp((x, 4.0, 2.8), 60, 1.2)
    keylight(1.35, (0, 2.8, 1.4))
    g = np.random.default_rng(16)
    for i in range(150):
        a, r_ = g.uniform(0, 6.28), 1.5 * g.random() ** .7
        hb(S0.PAPER(i % 3), None, (r_ * math.cos(a), 2.9 + .7 * r_ * math.sin(a), max(.01, (.62 - .42 * r_) * g.random() ** .5)), (.13, .18, .003), (g.normal() * .3, g.normal() * .3, a), 0)
    FL_ = [hb(S0.PAPER(i % 3), None, (0, 0, -9), (.11, .15, .002), bevel=0) for i in range(46)]
    q = g.random((46, 4))
    z = S0.ziad((0, 2.9, 0), 0)
    SH_ = K.empty("shh", (0, 0, 0))
    hb(mat("s_old", (.74, .56, .22), .85, bump=.2, bscale=9), SH_, (0, 0, 0), (.20, .003, .26), bevel=.002)
    for i in range(7):
        hb(S0.INK(), SH_, (-.01 + .02 * (i % 2), -.005, -.02 - .032 * i), (.14 - .03 * (i % 3), .001, .0035), bevel=0)
    K.tube("shr", [(.17 * math.cos(a), -.008, -.084 + .030 * math.sin(a)) for a in np.linspace(0, 6.5, 40)], .005, S0.TOM(), SH_)
    V.lathe("shd", [(0, 0), (.05, .008), (.085, .03), (.05, .014), (0, .006)], S0.INK(), SH_, n=30, sy=.05).location = (0, -.006, .17)
    hb(S0.INK(), SH_, (0, -.006, .14), (.040, .002, .024), bevel=0)
    K.tube("shd", [(-.10, -.006, .14), (.13, -.006, .155)], .004, S0.INK(), SH_)
    lg = K.light("POINT", (0, 0, 0), 14, (1, .80, .42), .1)

    def anim(t, lt, u):
        k = ease(seg(u, .0, .22))
        z.location = (0, 2.9, lerp(-1.1, .12, k) + .16 * math.sin(PI * seg(u, .10, .30)))
        zi(T, t, z, (.40, -.30, 1.02 + .45 * k, .8, .5), (-.42, -.24, .98 + .30 * k + .03 * math.sin(6 * t), .9, .6), 1, yaw=.10, pitch=-.08, brows=.9, blink=lt - 1.5)
        p = Vector((.47, 2.56, z.location.z + 1.12 + .48 * k))
        SH_.location, SH_.rotation_euler = p + Vector((0, 0, .18)), (.05, .10 * math.sin(3 * t), -.05)
        SH_.scale = (1.25,) * 3
        lg.location = p + Vector((0, -.5, .2))
        for i, o in enumerate(FL_):
            f = (q[i, 0] + .33 * t) % 1
            a = 6.28 * q[i, 1] + 4.5 * f
            r_ = .75 + 1.1 * f
            o.location = (r_ * math.cos(a), 3.95 + .8 * r_ * math.sin(a), .1 + 2.7 * f) if u > .02 * i * .3 else (0, 0, -9)
            o.rotation_euler = (4 * t * q[i, 2] + i, 3 * t, a)
        dolly(u, (-.75, -.85, .75), (.35, -.95, 1.30), (0.05, 2.8, 1.05), (.10, 2.8, 1.38), 23, (-.08, .06))
        return {}
    return anim


def s_tools(S, T):
    """How did they mend him? Burghi holds one tool after another to his own head: a hammer larger than he, a saw, a plunger; tries the plunger: it sticks; he pulls and his spring neck grows long."""
    st, LS = S0.office(1.15, seed=145, window=(-1.7, .8))
    keylight(1.1, (0, 2.4, 1.2))
    b = S0.burghi(cap_=False)
    HMR = K.empty("hmr", (0, 0, 0))
    cyl(S0.WALN(2), HMR, (0, 0, .35), .026, .9)
    cyl(IRON(), HMR, (0, 0, .82), .14, .46, (0, PI / 2, 0), 50, .02)
    SAW = K.empty("saw", (0, 0, 0))
    n = 26
    v_ = [(0, 0, 0), (0, 0, .85)] + [(.16 + (.03 if i % 2 else 0), 0, .85 - .85 * i / n) for i in range(n + 1)]
    K.mesh("saw", v_, [tuple(range(len(v_))), tuple(range(len(v_)))[::-1]], mat("s_sws", (.62, .58, .46), .25, metal=.8), SAW, smooth=False)
    ring(S0.TOM(), SAW, (.09, 0, -.10), .085, .030, (PI / 2, 0, 0))
    PLG = K.empty("plg", (0, 0, 0))
    V.lathe("plg", [(.155, 0), (.165, .01), (.13, .10), (.05, .15), (0, .155)], S0.TOM(), PLG, n=60)
    cyl(S0.WALN(2), PLG, (0, 0, .42), .020, .58)
    ST_ = [O.under(e) for e in (HMR, SAW, PLG)]

    def anim(t, lt, u):
        i = 0 if u < .28 else 1 if u < .48 else 2
        for j, os_ in enumerate(ST_):
            for o in os_:
                o.hide_render = j != i
        j = .03 * math.sin(10 * t)
        pl = seg(u, .62, .70) * (1 - seg(u, .90, .93))
        st_ = u > .56
        z_ = .13 + .06 * abs(math.sin(9 * t)) * pl
        bu(T, t, lt, b, -.05, 2.45, 0, z=z_, look=(.7, .8) if u < .52 else (0, .9), wide=1.1, brow=.9, tilt=.06 * math.sin(7 * t) + .05 * math.sin(20 * t) * pl, nod=-.10 * pl, arms=(1.2 + 1.45 * st_, 2.5 if not st_ else 2.65), blink=lt - 1.3)
        HMR.location, HMR.rotation_euler = (.56, 2.25, .95 + j), (0, .25 + .06 * math.sin(6 * t), 0)
        HMR.scale = (1.15,) * 3
        SAW.location, SAW.rotation_euler = (.42, 2.22, 1.02 + 2 * j), (0, .18, .2)
        k = ease(seg(u, .50, .57))
        PLG.location, PLG.rotation_euler = (lerp(.5, -.02, k), 2.42, lerp(1.95, 1.50 + z_ - .13 + .0, k) + .10 * pl * (.5 + .5 * math.sin(20 * t))), (0, .10 * math.sin(20 * t) * pl, 0)
        PLG.children[0].scale.z = 1 + .5 * pl * (.5 + .5 * math.sin(20 * t))
        dolly(u, (.65, -1.0, .95), (-.40, -1.05, 1.45), (.10, 2.4, 1.22), (.05, 2.4, 1.38), 23, (.07, -.05))
        return {}
    return anim


def s_domino(S, T):
    """Everything back to its start: a long bent row of fallen dominoes stands up again one after the other, backwards; at its end the postman, asleep; the last one tips a switch: his lamp, his eyes, his voice: letters."""
    st, LS = S0.office(.8, seed=146, window=(-3.4, 3.4))
    keylight(1.1, (0, 3.2, .8))
    N = 70
    PT = []
    for i in range(N):
        f = i / (N - 1)
        PT.append(Vector((-1.9 * math.cos(2.7 * PI * f ** .9) * (1 - .55 * f), 2.35 + 2.0 * f - .5 * math.sin(2.7 * PI * f), 0)))
    DM = []
    cs = [S0.CREAM(), S0.TOM(), U.SAFF(), mat("s_c1", (.090, .24, .11), .6), mat("s_dmt", (.055, .25, .22), .5)]
    for i in range(N):
        d = (PT[min(N - 1, i + 1)] - PT[max(0, i - 1)]).normalized()
        e = K.empty("dmo", PT[i])
        e.rotation_mode = "XYZ"
        h_ = K.empty("dmh", (0, -.018, 0), e)
        hb(cs[(i // 3) % 5], h_, (0, .018, .13), (.062, .018, .13), bevel=.006)
        ball(S0.INK() if (i // 3) % 5 != 4 else S0.CREAM(), h_, (0, -.002, .18), (.014, .004, .014))
        e.rotation_euler.z = math.atan2(d.y, d.x) - PI / 2
        DM.append(h_)
    v = Postman(True, s=.95)
    L_ = Letters(18, 5, .75)

    def anim(t, lt, u):
        st(t)
        k = seg(u, .03, .56) * (N + 6)
        for i, h_ in enumerate(DM):
            # they lie toward the end of the row; the wave of standing up runs from the start to the end
            f = min(1, max(0, (k - i) / 5))
            h_.rotation_euler.x = -1.22 * (1 - ease(f)) + .10 * math.exp(-6 * max(0, f)) * 0
        aw = ease(seg(u, .60, .70))
        v.E.location, v.E.rotation_euler = (.62, 4.35, .02 + .05 * abs(math.sin(7 * t)) * (u > .7)), (0, 0, .12)
        v.pose(t, look=(-.2 * aw, .1), wide=.3 + .9 * aw, lids=1 - aw, brow=.9 * aw, blink=9, hum=1.1 * (u > .72), smile=-.2 + 1.7 * aw, dish=(-.15 * (1 - aw), 0), k=.05 + 1.3 * aw)
        r = L_.r
        t0 = max(0, u - .72)

        def path(i, tt):
            f = max(0, min(1.2, (seg(u, .72, 1.) + (tt - t) * .25) * 1.5 - .035 * i))
            return (.62 + (-2.4 + 4.2 * r[i, 3]) * f, 3.95 - 1.6 * f, 1.1 + 1.6 * f * (.5 + r[i, 4]) + .10 * math.sin(5 * tt + i))
        L_.set(t, path, 1. if u > .72 else .0001)
        dolly(u, (-1.45, -.65, 1.55), (.30, -.80, 1.55), (-.55, 3.1, .35), (.35, 3.7, .95), 22, (-.07, .05))
        return {}
    return anim
