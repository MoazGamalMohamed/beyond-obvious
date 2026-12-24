"""FILM 40, scene 8: what is in the parcel?

Lines: 0 B and what is in this parcel? cake? | 1 Z a disc that shines with gold! with the voices of the Earth! | 2 B voices?! is my voice in it?! | 3 Z a greeting in 55 languages... ours too! | 4 B and what else? hurry! | 5 Z a whale that sings... and a kiss on the cheek! | 6 B a kiss?! for whom?! | 7 Z for the one who opens the parcel first! | 8 B then I will not open it!"""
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
SOURCES = [(1, 1, "NASA"), (3, 3, "Wikipedia"), (5, 5, "Smithsonian")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_cake)), dict(t0=w(1) - .3, f=live(s_gold)), dict(t0=w(2) - .3, f=live(s_mine)), dict(t0=w(3) - .3, f=live(s_choir)),
            dict(t0=w(4) - .3, f=live(s_what)), dict(t0=w(5) - .3, f=live(s_whale)), dict(t0=w(6) - .3, f=live(s_kiss)), dict(t0=w(7) - .3, f=live(s_opener)),
            dict(t0=w(8) - .3, f=live(s_shut))]


def s_cake(S, T):
    """The parcel on the counter; Burghi has tied a napkin round his neck, knife and fork in his claws, he sniffs and shakes it by his ear."""
    st, LS = S0.office(1.15, seed=81)
    keylight(.8, (0, 2.2, 1.2))
    C_, bl = S0.counter((0, 1.95, 0), 2.2)
    pr = S0.parcel(None, (0, 0, 0), 1.15)
    b = S0.burghi()
    NP = K.mesh("nap", [(0, 0, 0)] * 49, OK.grid(7, 7), S0.CREAM(), None)
    FK = K.empty("frk", (0, 0, 0))
    cyl(O.BRASS(), FK, (0, 0, .10), .010, .26)
    for i in range(3):
        cyl(O.BRASS(), FK, (-.022 + .022 * i, 0, .275), .0055, .10)
    hb(O.BRASS(), FK, (0, 0, .23), (.030, .006, .008), bevel=0)

    def anim(t, lt, u):
        st(t)
        k = math.sin(PI * seg(u, .30, .78))
        sh = .05 * math.sin(26 * t) * (k > .7)
        x = lerp(.12, .30, k)
        bu(T, t, lt, b, -.12, 2.38, .05 + .2 * k, z=.30, look=(.5, -.35 + .5 * k), wide=.5 + .3 * k, brow=.6, tilt=-.20 * k + .3 * sh, nod=.06 * math.sin(8 * t) * (1 - k), arms=(1.45, 1.15 + .85 * k), blink=lt - 1.1)
        pr.location, pr.rotation_euler = (x + sh, 1.88, .87 + .42 * k), (0, .25 * k + sh, .12)
        FK.location, FK.rotation_euler = (-.60, 2.04, 1.12 + .03 * math.sin(5 * t)), (.2, -.2, 0)
        A.put(NP, [(-.12 + (-.5 + i / 6) * (.36 - .22 * (j / 6)) * (1 if j else 1), 2.05 - .02 * math.sin(PI * i / 6) - .012 * j, 1.06 - .055 * j + .01 * math.sin(4 * t + i)) for j in range(7) for i in range(7)])
        dolly(u, (.80, -.60, 1.10), (-.35, -.35, 1.45), (.0, 2.2, 1.10), (.02, 2.2, 1.22), 25, (.07, -.05))
        return {}
    return anim


def s_gold(S, T):
    """Close: the string springs off, the lid opens by itself; gold light pours over the walls; the disc rises and turns, waves of light run off its grooves."""
    st, LS = S0.office(.55, seed=82)
    C_, bl = S0.counter((0, 2.05, 0), 2.4)
    PR, LD = S0.parcel(None, (0, 1.95, .87), 1.25, lid=True)
    D_ = S0.disc(None, (0, 0, 0), .285)
    gl = K.light("POINT", (0, 1.95, 1.05), 30, (1, .74, .28), .08)
    K.light("AREA", (-1.3, .2, 2.4), 45, (1, .86, .55), .9, (0, 1.95, 1.35))
    K.light("AREA", (1.4, .4, 1.7), 26, (.62, 1, .74), .8, (0, 1.95, 1.35))
    WV = [K.tube("wav", [(math.cos(a), .06 * math.sin(6 * a), math.sin(a)) for a in np.linspace(0, 2 * PI, 120)], .008, glow("s_wv%d" % i, (1, .66, .18), .9), None) for i in range(5)]
    ST_ = [K.tube("str", [(0, 0, 0)] * 14, .010, mat("s_str", (.62, .46, .20), .9), None) for _ in range(2)]
    z = S0.ziad((-.95, 2.75, 0), .35)

    def anim(t, lt, u):
        st(t)
        o = ease(seg(u, .06, .26))
        up = ease(seg(u, .20, .55))
        LD.rotation_euler.x = -1.9 * o
        for i, q in enumerate(ST_):
            f = seg(u, .0, .16)
            q.hide_render = f >= 1
            A.pts(q, [((-.32 + .64 * j / 13) * (1 + .6 * f) * (1 if i else .3), 1.70 + .5 * (j / 13) * (1 - i), 1.26 + .9 * f + .10 * math.sin(j * .9 + 18 * t) * f + .02) for j in range(14)])
        gl.data.energy = 34 * o
        gl.location.z = 1.10 + .30 * up
        D_.location, D_.rotation_euler = (0, 1.93, .98 + .62 * up + .015 * math.sin(3 * t)), (lerp(.1, 1.15, up) + .16 * math.sin(1.7 * t), .16 * math.sin(2.2 * t), 3.2 * t)
        D_.rotation_mode = "ZXY"
        for i, w_ in enumerate(WV):
            f = (i / 5 + .45 * t) % 1
            w_.location = (0, 2.06, .98 + .62 * up)
            w_.scale = (.32 + .55 * f,) * 3
            w_.hide_render = up < .5
            OK.ES(w_.data.materials[0], .9 * (1 - f) ** 1.5)
        zi(T, t, z, (.42, -.34, 1.02, .6, .8), (-.30, -.30, 1.0, .4, .5), ease(seg(lt, .1, .6)), yaw=-.30, pitch=.06, brows=.7, blink=lt - 1.6)
        dolly(u, (.62, -.10, 1.75), (-.15, -.25, 1.42), (-.10, 2.1, 1.12), (-.12, 2.1, 1.42), 27, (.06, -.05))
        return {}
    return anim


def s_mine(S, T):
    """Burghi has put the disc on a gramophone with a horn larger than he; he sings into the horn from the wrong side: his own voice blows his cap off."""
    st, LS = S0.office(1.15, seed=83, window=(-.4, 2.6))
    keylight(.9, (0, 2.3, 1.2))
    bx = K.empty("gbx", (.62, 2.35, 0))
    hb(S0.WALN(1), bx, (0, 0, .36), (.34, .28, .36), bevel=.02)
    hb(S0.TOM(), bx, (0, -.285, .36), (.22, .006, .20), bevel=.004)
    D_ = S0.disc(None, (.62, 2.35, .745), .27)
    HN = K.empty("hrn", (.80, 2.55, .82))
    n, m = 60, 26
    v_ = []
    for j in range(m):
        f = j / (m - 1)
        c = Vector((-.02 - .62 * f * f, -.35 * f, .75 * math.sin(1.9 * f)))
        r_ = .022 + .42 * f ** 3.2
        d = Vector((-1.24 * f - .02, -.35, .75 * 1.9 * math.cos(1.9 * f))).normalized()
        a = d.cross(Vector((0, 0, 1))).normalized()
        b_ = d.cross(a).normalized()
        for i in range(n):
            q = 2 * PI * i / n
            k_ = 1 + .05 * f ** 3 * math.cos(9 * q)
            v_.append(tuple(c + r_ * k_ * (a * math.cos(q) + b_ * math.sin(q))))
    f_ = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)]
    K.mesh("hrn", v_, f_, mat("s_hrn", (.72, .44, .10), .22, metal=.7, coat=.6), HN)
    b = S0.burghi(cap_=False)
    CP = S0.cap(None, (0, 0, 0), 1.)
    CPE = CP[0] if isinstance(CP, (tuple, list)) else CP
    NT = [S0.letter(None, (0, 0, -9), .5, i % 3) for i in range(9)]

    def anim(t, lt, u):
        st(t)
        D_.rotation_euler.z = 5 * t
        bl_ = ease(seg(u, .55, .62))
        HN.scale = (1 + .06 * math.sin(20 * t) * bl_,) * 3
        sh = .02 * math.sin(33 * t) * bl_
        bu(T, t, lt, b, -.55 - .22 * bl_, 2.18, .85 - .35 * bl_, z=.30, look=(.8, .1), wide=.6 + .8 * bl_, brow=.7 + .2 * bl_, tilt=-.10 - .30 * bl_ + sh, arms=(1.4 + .9 * bl_, 1.8 + .6 * bl_), blink=lt - .9)
        f = seg(u, .55, 1)
        CPE.location = (-.55 - .22 * bl_ - 1.0 * f, 2.18, 1.72 + 1.3 * f * (1 - .45 * f) + sh)
        CPE.rotation_euler = (0, -7 * f, .8 + 3 * f)
        for i, o in enumerate(NT):
            q = (i / 9 + 1.3 * t) % 1
            o.location = (-.05 - 1.9 * q, 2.0 + .3 * math.sin(2.4 * i), 1.50 + .5 * math.sin(1.7 * i) * q) if bl_ > .5 else (0, 0, -9)
            o.rotation_euler = (4 * t, 5 * t + i, i)
        dolly(u, (-.35, -1.0, .95), (.30, -1.10, 1.40), (-.05, 2.3, 1.05), (-.10, 2.3, 1.18), 23, (-.07, .05))
        return {}
    return anim


def s_choir(S, T):
    """The disc as a stage: 55 small singers, round as eggs and all different in colour and hat, stand in rows on the turning gold and greet, each in his own beat."""
    P.air("daw40", .9)
    st = O.stars(500, 91, 70., .8)
    keylight(1.5, (0, 3.6, .6))
    K.light("AREA", (0, 1.4, 4.2), 120, (1, .84, .55), 1.6, (0, 3.6, .3))
    D_ = S0.disc(None, (0, 3.6, 0), 2.35)
    r = random.Random(9)
    cs = ((.78, .46, .07), (.60, .15, .035), (.10, .30, .12), (.42, .22, .08), (.055, .26, .23), (.74, .60, .32), (.30, .36, .08), (.50, .30, .055))
    EG = []
    k_ = 0
    ink = S0.INK()
    for n, rr in ((7, .70), (12, 1.12), (16, 1.55), (20, 1.98)):
        for i in range(n):
            a = 2 * PI * i / n + .3 * n
            e = K.empty("egg", (0, 0, 0))
            s = r.uniform(.105, .135)
            ball(mat("s_eg%d" % (k_ % 8), cs[k_ % 8], .45, coat=.4), e, (0, 0, s * 1.2), (s, s, s * 1.28))
            for q in (-1, 1):
                ball(S0.CREAM(), e, (q * s * .36, -s * .84, s * 1.55), s * .23)
                ball(ink, e, (q * s * .34, -s * 1.02, s * 1.55), s * .11)
            mo = ball(ink, e, (0, -s * .96, s * 1.02), (s * .20, s * .10, s * .24))
            h = k_ % 5
            if h == 0:
                V.lathe("hat", [(0, s * 2.9), (s * .7, s * 2.25), (0, s * 2.3)], S0.TOM(), e, n=30)
            elif h == 1:
                cyl(S0.WALN(1), e, (0, 0, s * 2.5), s * .5, s * .4, n=40)
            elif h == 2:
                V.lathe("hat", [(0, s * 2.7), (s * .55, s * 2.45), (s * 1.15, s * 2.25), (s * .5, s * 2.3)], U.SAFF(), e, n=30)
            elif h == 3:
                ball(mat("s_htg", (.07, .20, .09), .7), e, (0, 0, s * 2.35), (s * .7, s * .7, s * .35))
            EG.append((e, mo, a, rr, r.random(), s))
            k_ += 1

    def anim(t, lt, u):
        st(t)
        w_ = .22 * t
        D_.rotation_euler.z = w_
        for i, (e, mo, a, rr, q, s) in enumerate(EG):
            up = ease(seg(u, .02 + .25 * q, .12 + .25 * q))
            x, y = rr * math.cos(a + w_), rr * math.sin(a + w_)
            j = abs(math.sin(5.2 * t + 6.28 * q))
            e.location = (x, 3.6 + y, .02 + .07 * j)
            e.scale = (max(.001, up), max(.001, up), max(.001, up * (1 + .08 * j)))
            e.rotation_euler = (0, .14 * math.sin(5.2 * t + 6.28 * q), .10 * x)
            mo.scale.z = s * .24 * (.35 + .9 * abs(math.sin((7 + 5 * q) * t + 9 * q)))
        dolly(u, (1.4, -1.0, 1.95), (-.55, -.1, 1.25), (0, 3.7, .15), (0, 3.6, .22), 24, (.08, -.06))
        return {}
    return anim


def s_what(S, T):
    """Burghi's upper half is gone in the box; one thing after another flies out behind him: letters, an old boot, a fish, a cup; the wheel spins in the air."""
    st, LS = S0.office(1.2, seed=84, window=(-2.4, .3))
    keylight(1., (0, 2.4, .9))
    PR, LD = S0.parcel(None, (0, 2.3, 0), 2.6, lid=True)
    LD.rotation_euler.x = -2.0
    b = S0.burghi(cap_=False)
    TH = [S0.letter(None, (0, 0, -9), 1., i % 3) for i in range(5)]
    BO = K.empty("bot", (0, 0, 0))
    ball(S0.LEATHER(), BO, (0, -.08, .05), (.075, .15, .06))
    cyl(S0.LEATHER(), BO, (0, .03, .15), .062, .22)
    hb(Q.RUBBER(), BO, (0, -.06, .0), (.075, .15, .012), bevel=.008)
    CPS = K.empty("cup", (0, 0, 0))
    V.lathe("cup", [(0, 0), (.06, 0), (.085, .06), (.09, .13), (.08, .13), (.07, .05), (0, .02)], S0.TOM(), CPS, n=40)
    ring(S0.TOM(), CPS, (.10, 0, .07), .035, .010, (PI / 2, 0, 0))
    BN = K.empty("bnn", (0, 0, 0))
    K.tube("bnn", [(-.16, 0, .06), (-.08, 0, .0), (.04, 0, -.01), (.15, 0, .05)], .034, U.SAFF(), BN, [.4, 1, 1, .4])
    TH += [BO, CPS, BN]

    def anim(t, lt, u):
        st(t)
        LD.rotation_euler.x = -2.0 + .06 * math.sin(9 * t)
        PR.rotation_euler = (0, .02 * math.sin(17 * t), .02 * math.sin(11 * t))
        # he hangs head down in the box: body and spinning wheel look out
        b.location = (0, 2.3, 1.95 + .05 * math.sin(11 * t))
        bu(T, t, lt, b, .05 * math.sin(7 * t), 2.3, .4 * math.sin(3 * t), z=0, look=(0, 0), wide=.5, brow=0, tilt=0, arms=(1.2, 1.2), blink=9)
        b.location.z = 1.78 + .04 * math.sin(11 * t)
        b.rotation_euler.x = PI + .12 * math.sin(8 * t)
        n = len(TH)
        for i, o in enumerate(TH):
            f = (i / n + .62 * lt) % 1
            s = -1 if i % 2 else 1
            o.location = (s * (.2 + 1.5 * f), 2.1 - .8 * f, .75 + 3.2 * f - 3.6 * f * f)
            o.rotation_euler = (5 * t + i, 3 * t, 4 * t + 2 * i)
        dolly(u, (-.85, -1.1, 1.65), (.45, -1.25, 1.05), (0, 2.4, .95), (0, 2.4, 1.02), 22, (-.08, .06))
        return {}
    return anim


def s_whale(S, T):
    """The needle runs in the groove; the groove becomes a sea of gold; out of it a whale jumps, sings and lands with a kiss on the cheek of the disc label... on Ziad's side: a blown kiss of golden spray."""
    P.air("daw40", .8)
    st = O.stars(500, 92, 70., .8)
    keylight(1.2, (0, 4.5, .8))
    S0.sunlight((-.5, .72, -.42), 2.4)
    n, m = 120, 44
    gs = K.mesh("gsa", [(0, 0, 0)] * (n * m), OK.grid(n, m), mat("s_gsa", (.80, .50, .10), .22, metal=.6, coat=.7), None)
    WH = K.empty("wha", (0, 0, 0))
    bk, bl = mat("s_whb", (.030, .16, .15), .30, coat=.8, bump=.15, bscale=5), mat("s_whc", (.80, .66, .40), .5, coat=.3)
    N, M_ = 90, 44
    v_, cc = [], []
    for j in range(N):
        f = j / (N - 1)
        r_ = .52 * (math.sin(PI * min(1, f * 1.02) ** .62) ** .8) * (1 - .72 * f ** 1.6) + .012
        for i in range(M_):
            a = 2 * PI * i / M_
            v_.append((r_ * 1.02 * math.cos(a), -1.1 + 2.7 * f, r_ * .92 * math.sin(a) + .10 * math.sin(PI * f)))
    W1 = K.mesh("whb", v_, [(j * M_ + i, j * M_ + (i + 1) % M_, (j + 1) * M_ + (i + 1) % M_, (j + 1) * M_ + i) for j in range(N - 1) for i in range(M_)], bk, WH)
    W1.data.materials.append(bl)
    for p in W1.data.polygons:
        if p.index % M_ > M_ * .54 and p.index // M_ < N * .55 and p.index % M_ < M_ * .96:
            p.material_index = 1
    for s in (-1, 1):
        K.tube("whf", [(s * .40, -.45, -.12), (s * .85, -.20, -.30), (s * 1.18, .10, -.34)], .085, bk, WH, [1, 1.1, .3])
        K.tube("whk", [(0, 1.55, .02), (s * .34, 1.78, .06), (s * .64, 1.98, .02)], .085, bk, WH, [1., 1.1, .25])
    import sea5 as Z5
    ey = Z5.eyes(WH, .085, .40, -.72, .16)
    lp = K.tube("lip", [(.24 * math.cos(a), -1.10 - .06 * math.sin(3 * a) ** 2, .02 + .10 * math.sin(a)) for a in np.linspace(0, 2 * PI, 20)], .045, S0.TOM(), WH)
    dr = W.Dots(500, (1, .70, .24), .35, "s_wdr")
    g = np.random.default_rng(5).random((500, 4))
    HT = [K.tube("not", [(-.06, 0, 0), (-.06, 0, .30), (.10, 0, .24), (.10, 0, .10)], .014, S0.TOM(), None) for _ in range(6)]
    for i, o in enumerate(HT):
        ball(S0.TOM(), o, (-.095, 0, 0), (.045, .02, .035))
        ball(S0.TOM(), o, (.065, 0, .10), (.045, .02, .035))

    def anim(t, lt, u):
        st(t)
        A.put(gs, [(-7 + 14 * i / (n - 1), 2.2 + 9 * (j / (m - 1)), -.35 + .10 * math.sin(3.2 * (j / (m - 1)) * 9 - 3 * t + .4 * math.sin(.8 * (-7 + 14 * i / (n - 1)))) + .06 * math.sin(1.1 * (-7 + 14 * i / (n - 1)) + 2 * t)) for j in range(m) for i in range(n)])
        q = seg(u, .02, .98)
        a = lerp(-.62, .62, q)
        WH.location = (3.1 * a, 5.4 - .5 * q, -1.7 + 3.6 * math.sin(PI * (.10 + .80 * q)))
        WH.rotation_euler = (0, 0, 0)
        d = Vector((3.0, -.9, 3.6 * PI * .8 * math.cos(PI * (.10 + .80 * q)) * .75))
        WH.rotation_mode = "QUATERNION"
        WH.rotation_quaternion = (-d.normalized()).to_track_quat("Y", "Z")
        Z5.look(ey, .2, .2, .085, 9 if q < .75 else 0., .5)
        p = WH.location
        f = (g[:, 0] + .8 * t) % 1
        dr.set(np.stack([p.x + 1.7 * (g[:, 1] - .5) * (.4 + f) - .6 * f, p.y + .8 * (g[:, 2] - .5), np.maximum(-.4, p.z - .2 + 1.0 * f - 3.0 * f * f)], 1), .022 * (.4 + g[:, 3]) * (1 - .5 * f))
        for i, o in enumerate(HT):
            f = (i / 6 + .35 * t) % 1
            o.location = (p.x + .9 + 1.3 * f, 4.4, p.z + .2 + .9 * f + .12 * math.sin(5 * t + i))
            o.scale = (.6 + .8 * f,) * 3
            for w_ in O.under(o):
                w_.hide_render = f < .06 or f > .94
        dolly(u, (-1.0, -1.4, .75), (.55, -1.5, 1.05), (-.5, 5, .85), (.55, 5, .95), 22, (-.09, .06))
        return {}
    return anim


def s_kiss(S, T):
    """Burghi looks left, looks right: a red lip mark sits on his cheek; he turns red up to the cap, his spring uncoils."""
    st, LS = S0.office(1.2, seed=85, window=(-1.1, 1.1))
    keylight(1., (0, 2.4, 1.3))
    b = S0.burghi()
    LP = K.empty("lps", (0, 0, 0))
    for s in (-1, 1):
        K.tube("lps", [(-.10, 0, 0), (-.05, -.012, s * .042), (0, -.014, s * (.030 if s > 0 else .052)), (.05, -.012, s * .042), (.10, 0, 0)], .016, S0.TOM(), LP, [.3, 1.2, 1.1, 1.2, .3])
    HR = [ball(glow("s_hrt", (1, .30, .04), .8), None, (0, 0, -9), .03) for _ in range(0)]
    SM_ = S0.Smoke(10, (.80, .62, .36), 3, "s_blw")

    def anim(t, lt, u):
        st(t)
        a = .75 * math.sin(4.6 * t) * (1 - ease(seg(u, .55, .65)))
        hp = ease(seg(u, .60, .70)) * (.5 + .5 * abs(math.sin(9 * t)))
        z_ = .13 + .10 * hp
        bu(T, t, lt, b, 0, 2.45, a, z=z_, look=(.8 * math.sin(4.6 * t + .3) * (u < .6), .1), wide=1.1, brow=.95, tilt=.04 * math.sin(13 * t), arms=(1.6 + .8 * hp, 1.6 + .8 * hp), blink=lt - 1.0)
        c = Vector((.165 * math.cos(a) + .235 * math.sin(a), 2.45 + .165 * math.sin(a) - .235 * math.cos(a), 1.16 + z_ - .02))
        LP.location, LP.rotation_euler = c, (.1, .25, a + .45)
        P_ = []
        for i in range(10):
            f = (i / 10 + 1.1 * t) % 1
            s = -1 if i % 2 else 1
            P_.append((s * (.32 + .35 * f), 2.45, 1.30 + z_ + .30 * f))
        SM_.set(np.array(P_), np.array([.09 * math.sin(PI * ((i / 10 + 1.1 * t) % 1)) * (u > .62) for i in range(10)]))
        dolly(u, (-.35, -.15, 1.35), (.30, .10, 1.42), (0, 2.4, 1.28), (0, 2.4, 1.36), 30, (-.05, .05))
        return {}
    return anim


def s_opener(S, T):
    """Who will open it? The parcel floats in space; round it stand five guesses, all eyes: a jelly with a crown, a tall reed, a stone with one eye, a cloud, twins on one body; every one stretches an arm out and draws it back."""
    st = S0.night(1100, 93)
    S0.sunlight((-.5, .70, -.45), 2.6)
    keylight(1.3, (0, 3.6, .9))
    pr = S0.parcel(None, (0, 0, 0), .9)
    import sea5 as Z5
    AL = []
    cs = ((.16, .42, .10), (.74, .42, .05), (.40, .24, .10), (.055, .30, .27), (.60, .16, .04))
    for i in range(5):
        e = K.empty("aln", ((-1.55, -.85, .0, .85, 1.55)[i], (3.7, 4.4, 4.8, 4.4, 3.7)[i], (-.1, .0, .25, .0, -.1)[i]))
        m = mat("s_al%d" % i, cs[i], .35, coat=.8, bump=.25, bscale=9)
        E_ = []
        if i == 0:
            V.lathe("al", [(.30, 0), (.38, .20), (.34, .55), (.18, .78), (0, .84)], m, e, n=70)
            for j in range(7):
                a = 2 * PI * j / 7
                K.tube("al", [(.30 * math.cos(a), .30 * math.sin(a), .04), (.36 * math.cos(a), .36 * math.sin(a), -.14), (.28 * math.cos(a), .28 * math.sin(a), -.30)], .040, m, e, [1, .8, .3])
                ball(GOLD(), e, (.17 * math.cos(a), .17 * math.sin(a), .86), .035)
            E_ = Z5.eyes(e, .10, .13, -.31, .48)
        elif i == 1:
            K.tube("al", [(0, 0, -.2), (.05, 0, .3), (-.05, 0, .8), (0, 0, 1.25)], .13, m, e, [1.3, .9, .8, 1.])
            ball(m, e, (0, 0, 1.35), (.22, .19, .20))
            E_ = Z5.eyes(e, .085, .095, -.155, 1.38)
        elif i == 2:
            ball(m, e, (0, 0, .35), (.46, .40, .46))
            E_ = Z5.eyes(e, .20, 0, -.34, .45)
            for o in O.under(E_[0][0]):
                o.scale = (.001,) * 3
        elif i == 3:
            for a, b_, c, q in ((0, 0, .35, .34), (.26, .02, .26, .22), (-.26, .02, .28, .24), (.10, 0, .60, .22), (-.12, 0, .58, .20)):
                ball(m, e, (a, b_, c), q)
            E_ = Z5.eyes(e, .095, .13, -.33, .42)
        else:
            ball(m, e, (0, 0, .15), (.30, .24, .28))
            for s in (-1, 1):
                K.tube("al", [(s * .08, 0, .30), (s * .20, 0, .60), (s * .22, 0, .85)], .075, m, e)
                ball(m, e, (s * .23, 0, .95), .17)
                E_ += [Z5.eyes(e, .075, .075, -.13, .98)[0 if s < 0 else 1]]
                E_[-1][0].location.x = s * .23
        ar = K.tube("ala", [(0, 0, 0)] * 8, .040, m, None, [1, 1, .9, .9, .8, .8, .8, 1.3])
        AL.append((e, E_, ar))

    def anim(t, lt, u):
        st(t)
        pr.location, pr.rotation_euler = (0, 3.0, .32 + .05 * math.sin(2 * t)), (.15 * math.sin(1.3 * t), .12 * math.sin(1.7 * t), .5 * t)
        for i, (e, E_, ar) in enumerate(AL):
            z0 = (-.1, .0, .25, .0, -.1)[i]
            j = .05 * math.sin(3 * t + 1.7 * i)
            e.location.z = z0 + j
            e.rotation_euler.y = .07 * math.sin(2.3 * t + i)
            Z5.look(E_, -.9 * e.location.x / 1.6, -.4 + .5 * math.sin(2 * t + i) * .3, (.10, .085, .20, .095, .075)[i], lt - .5 - .4 * i, .7)
            r_ = max(0, math.sin(2.9 * t - 1.25 * i)) ** .7
            a = Vector((e.location.x * (1 - .16), e.location.y - .25, e.location.z + (.35, 1.0, .25, .3, .2)[i]))
            c = a.lerp(Vector((.24 * (1 if e.location.x > 0 else -1) * (i != 2), 2.95, .55)), .22 + .66 * r_)
            A.pts(ar, [S0._bez(a, (a + c) / 2 + Vector((0, 0, .22)), c, k_ / 7) for k_ in range(8)])
        dolly(u, (-1.0, -1.35, 1.05), (.75, -1.45, .95), (0, 3.8, .52), (0, 3.8, .56), 29, (-.08, .07))
        return {}
    return anim


def s_shut(S, T):
    """Burghi slams the lid, sits on it, winds string, nails a board over it, puts a cactus on top and crosses his arms; under him the parcel hums a kiss and lifts him."""
    st, LS = S0.office(1.2, seed=86, window=(-.5, 2.2))
    keylight(1., (0, 2.4, 1.0))
    pr = S0.parcel(None, (0, 2.3, 0), 1.9)
    b = S0.burghi()
    BD = [hb(S0.WALN(2), pr, (0, -.20, .15), (.30, .010, .028), (0, s * .52, 0), .004) for s in (-1, 1)]
    for s in (-1, 1):
        for q in (-1, 1):
            ball(O.BRASS(), pr, (s * .24, -.213, .15 + q * s * .137), .012)
    CT = K.empty("cct", (.62, 2.1, 0))
    V.lathe("cct", [(0, 0), (.10, 0), (.135, .16), (.145, .17), (.13, .175), (0, .16)], S0.TOM(), CT, n=50)
    m = mat("s_cct", (.09, .26, .09), .6, bump=.4, bscale=14)
    ball(m, CT, (0, 0, .36), (.10, .10, .22))
    K.tube("cct", [(.07, 0, .32), (.18, 0, .34), (.19, 0, .47)], .038, m, CT)
    K.tube("cct", [(-.07, 0, .40), (-.16, 0, .41), (-.17, 0, .52)], .034, m, CT)
    g = random.Random(2)
    for i in range(40):
        a, z_ = g.uniform(0, 6.28), g.uniform(.2, .55)
        r_ = .10 * math.sqrt(max(0, 1 - ((z_ - .36) / .22) ** 2))
        cyl(S0.CREAM(), CT, (r_ * math.cos(a), r_ * math.sin(a), z_), .0022, .05, (0, PI / 2, a), bevel=0, n=5)

    def anim(t, lt, u):
        st(t)
        lf = .10 * abs(math.sin(8 * t)) * seg(u, .55, .65)
        sq = 1 + .05 * math.sin(16 * t) * (u > .55)
        pr.location.z = lf
        pr.scale = (1.9 / sq ** .5, 1.9 / sq ** .5, 1.9 * sq)
        pr.rotation_euler.y = .04 * math.sin(11 * t) * (u > .55)
        dn = ease(seg(u, 0, .12))
        bu(T, t, lt, b, 0, 2.35, 0, z=lerp(1.4, .60, dn) + lf, look=(.0, -.5 * (u > .55)), wide=.4 + .8 * (u > .57), brow=.3 + .6 * (u > .57), tilt=.05 * math.sin(3 * t), arms=(1.15, 1.15), blink=lt - 1.3)
        dolly(u, (.70, -1.0, .65), (-.45, -1.05, 1.25), (0.05, 2.3, .95), (.05, 2.3, 1.10), 23, (.08, -.05))
        return {}
    return anim
