"""FILM 39, scene 13: the new lake.

Lines: 0 B I tasted the water... salty! | 1 Z it was sweet... and became salty! | 2 B and where are my old fish? | 3 Z new neighbours came... who had never lived here before! | 4 B and how deep is it now? | 5 Z it was three metres... and became sixty! | 6 B and what is this in the middle of the water? a chimney?! | 7 Z yes! the whole house is gone... and its chimney stayed! | 8 B hello, chimney! how is the family?"""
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
    from plug import Plug, whirl
    from punch import key
    from rogue import GOLD, IRON, RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Damn Interesting"), (5, 5, "Wikipedia"), (7, 7, "Amusing Planet")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_taste)), dict(t0=w(1) - .3, f=live(s_shaker)), dict(t0=w(2) - .3, f=live(s_old)), dict(t0=w(3) - .3, f=live(s_new)),
            dict(t0=w(4) - .3, f=live(s_line)), dict(t0=w(5) - .3, f=live(s_deep)), dict(t0=w(6) - .3, f=live(s_chim)), dict(t0=w(7) - .3, f=live(s_house)),
            dict(t0=w(8) - .3, f=live(s_hello))]


def pond(w=30, y=(0, 26), n=(150, 150), m=None):
    X, Y = np.meshgrid(np.linspace(-w / 2, w / 2, n[0]), y[0] + (y[1] - y[0]) * np.linspace(0, 1, n[1]) ** 1.5)
    o = K.mesh("pnd", np.stack([X, Y, 0 * X], -1).reshape(-1, 3), OK.grid(n[0], n[1]), m or Q.LAKE(), None)

    def hgt(x, y_, t):
        return .030 * np.sin(1.7 * x + 1.1 * t) + .026 * np.sin(2.3 * y_ - 1.4 * t + .8 * np.sin(x)) + .012 * np.sin(5 * x + 3 * y_ + 2 * t)

    def f(t, z=0.):
        A.put(o, np.stack([X, Y, z + hgt(X, Y, t)], -1).reshape(-1, 3))
    f.h = hgt
    return f


class Fish:
    """A little fish of any kind: body, tail, eyes. Swims towards +x. set(p, t, yaw)."""

    def __init__(self, s=.2, col=(.70, .40, .060), deep=.55, lip=False, stripe=None, par=None):
        E = self.E = K.empty("fsh", (0, 0, 0), par)
        m = mat("g_f%02d%02d%02d" % tuple(int(99 * c) for c in col), col, .3, coat=.9)
        V_, n, k = [], 26, 18
        for j in range(n):
            u = j / (n - 1)
            r = math.sin(PI * u ** .8) ** .75 * (1 - .45 * u) + .02
            for i in range(k):
                a = 2 * PI * i / k
                V_.append((s * (1 - 1.7 * u), s * .30 * r * math.cos(a), s * deep * r * math.sin(a)))
        K.mesh("fsh", V_, [(j * k + i, j * k + (i + 1) % k, (j + 1) * k + (i + 1) % k, (j + 1) * k + i) for j in range(n - 1) for i in range(k)], m, E)
        self.T = K.empty("ftl", (-.62 * s, 0, 0), E)
        fm = m if stripe is None else mat("g_f%02d%02d%02d" % tuple(int(99 * c) for c in stripe), stripe, .4, coat=.6)
        for v in ([(0, 0, 0), (-.55 * s, 0, .42 * s), (-.38 * s, 0, 0), (-.55 * s, 0, -.42 * s)],):
            K.mesh("ftl", v, [(0, 1, 2), (0, 2, 3)], fm, self.T, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .02 * s
        K.mesh("ftl", [(.35 * s, 0, deep * s * .8), (-.1 * s, 0, deep * s * 1.45), (-.35 * s, 0, deep * s * .55)], [(0, 1, 2)], fm, E, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .02 * s
        for sd in (-1, 1):
            ball(mat("g_cre", (.86, .78, .58), .5), E, (.62 * s, sd * .20 * s, .13 * s), .125 * s)
            ball(mat("g_ink", (.012, .040, .026), .5), E, (.67 * s, sd * .30 * s, .13 * s), .060 * s)
        if stripe:
            for i in range(3):
                x = .35 * s - .35 * s * i
                u = (1 - x / s) / 1.7
                r = math.sin(PI * u ** .8) ** .75 * (1 - .45 * u) + .035
                K.tube("fst", [(x, s * .30 * r * math.cos(a), s * deep * r * math.sin(a)) for a in np.linspace(0, 2 * PI, 24)], .035 * s, fm, E)

    def set(self, p, t, yaw=0., f=9.):
        self.E.location = p
        self.E.rotation_euler = (0, .06 * math.sin(3 * t), yaw + .10 * math.sin(f * t))
        self.T.rotation_euler.z = .55 * math.sin(f * t - 1)


def s_taste(S, T):
    """A tall glass of lake water, a straw, close to the lens; behind it Burghi's face, large through the glass; he sucks, the cheeks sink, one eye closes, the whole head shrinks into the collar like a tortoise."""
    Q.shore("hol39", 1.15, y=14., house=True)
    L.key(1.2, (0, 2.4, 1.0))
    pd = pond(m=None)
    c = L.canoe(1.0, 1, False)
    b = Q.burghi()
    G_ = K.empty("gls", (0, 0, 0))
    m = K.pbr("g_gls", (.80, .84, .60), .03, coat=1., alpha=.22)
    V.lathe("gls", [(0, 0), (.075, 0), (.095, .26), (.098, .262), (.090, .26), (.070, .015), (0, .015)], m, G_, n=70)
    wt = V.lathe("gwt", [(0, .016), (.069, .016), (.086, .215), (0, .216)], K.pbr("g_gwt", (.24, .40, .15), .05, coat=1., alpha=.7), G_, n=60)
    frost.thin(*[o for o in G_.children if o.type == "MESH"])
    sw = K.tube("stw", [(0, 0, 0)] * 6, .009, mat("g_stw", (.80, .30, .040), .5, coat=.5), None)

    def anim(t, lt, u):
        pd(t, 0)
        r = .02 * math.sin(1.7 * t)
        c.location, c.rotation_euler = (0, 2.9, .02 + r), (.02 * math.sin(2 * t), .02 * math.sin(1.5 * t), .1)
        k = ease(seg(u, .40, .52))
        sh = math.sin(38 * t) * math.exp(-4 * max(0, lt - .45 * lt / max(u, .01))) * k
        bu(T, t, lt, b, .02 * sh, 2.85, .10 * sh, z=.12 + r, wide=.5 * (1 - k) + .1 + .8 * seg(u, .72, .8), look=(-.2, -.5), brow=lerp(.5, -1., k), nod=lerp(.12, .30, k), tilt=.14 * k, arms=(1.30, 1.55), shake=1.0 * k, blink=(lt - .3) % 9 if k < .3 else .08 if u < .70 else 9)
        h = Q.hand(b, -1, (0, -.07, .02))
        G_.location = (h[0], h[1], h[2] - .10)
        G_.rotation_euler = (.0, .05 * sh, 0)
        wt.scale.z = 1 - .3 * seg(u, .1, .42)
        mth = Vector((b.location.x + .02, 2.85 - .30, .12 + r + .80))
        a = Vector((h[0], h[1], h[2] - .06))
        A.pts(sw, [tuple(a.lerp(mth, i / 5) + Vector((0, 0, .06 * math.sin(PI * i / 5)))) for i in range(6)])
        dolly(u, (-.75, -.1, 1.05), (.35, .25, 1.12), (-.10, 2.6, .80), (-.04, 2.6, .80), 24, (-.05, .05))
        return {}
    return anim


def s_shaker(S, T):
    """The old lake on the left half, green and still, with sugar cubes and a lemon on its rim; a giant salt cellar of the size of the church tilts over it: the salt falls like snow, the colour turns, a crab moves in."""
    Q.lawn("hol39", 1.1)
    key(1.15, (0, 2.9, .8))
    dirt = mat("g_bnk", (.150, .165, .050), .95, bump=.7, bscale=8, col2=(.27, .20, .080), cscale=1.2)
    E = K.empty("bwl", (0, 3.0, .30))
    V.lathe("bwl", [(0, -.24), (.80, -.22), (1.30, .02), (1.42, .10), (1.55, .06), (1.60, -.05), (1.2, -.34), (0, -.38)], dirt, E, n=120, wave=.03)
    w0, w1 = Q.LAKE(), mat("g_slk", (.070, .27, .19), .10, coat=1.)
    wa = V.lathe("wlk", [(0, .001), (1.28, .0)], w0, E, n=100)
    wb = V.lathe("wlk", [(0, .005), (1.0, .004)], w1, E, n=100)
    for i in range(13):
        a = 2 * PI * i / 13 + .2
        if math.sin(a) > -.3:
            Q.tree((1.48 * math.cos(a), 1.48 * math.sin(a), .06), .38 + .06 * (i % 3), i, E, False)
    SH = K.empty("slt", (0, 0, 0))
    V.lathe("slt", [(0, 0), (.24, 0), (.26, .03), (.20, .52), (.19, .56)], K.pbr("g_sgl", (.72, .74, .50), .05, coat=1., alpha=.35), SH, n=8)
    V.lathe("slt", [(0, .02), (.225, .02), (.195, .38), (0, .40)], mat("g_scr", (.84, .74, .52), .95, bump=.8, bscale=90), SH, n=50)
    V.lathe("slt", [(.205, .54), (.205, .60), (.16, .70), (0, .72)], IRON(), SH, n=60)
    for i in range(7):
        a = 2 * PI * i / 6
        r = .09 if i else 0
        ball(mat("g_ink", (.012, .040, .026), .5), SH, (r * math.cos(a), r * math.sin(a), .712 - .3 * r), (.016, .016, .006))
    G_ = W.Dots(420, (.88, .80, .58), .35, "g_grn")
    q = np.random.default_rng(4).random((420, 5))
    F = [Fish(.13, c_) for c_ in ((.72, .42, .060), (.60, .24, .040), (.34, .36, .080))]
    z = Q.ziad((-1.95, 3.2, 0), .45)

    def anim(t, lt, u):
        k = ease(seg(u, .32, .46))
        sh = math.sin(19 * t) * k
        SH.location = (.75, 3.0, 1.72 + .05 * sh)
        SH.rotation_euler = (0, -(.2 + 2.0 * k) + .06 * sh, 0)
        r = seg(u, .45, .95)
        wb.scale = (.02 + 1.26 * r ** .7, .02 + 1.26 * r ** .7, 1)
        mo = SH.location + Vector((-.55, 0, -.38))
        v = (q[:, 0] + 1.6 * t) % 1
        G_.set(np.column_stack([mo[0] + .28 * (q[:, 1] - .5) - .30 * v, mo[1] + .28 * (q[:, 2] - .5), mo[2] - (mo[2] - .32) * v * v]), .013 * (.5 + q[:, 3]) * (k > .9) * np.ones(420))
        for i, f in enumerate(F):
            hp = max(0, math.sin(3.1 * t + 2.1 * i))
            a = .9 * t + 2.1 * i
            f.set((.75 * math.cos(a), 3.0 + .5 * math.sin(a), .27 + .22 * hp), t, a + PI / 2)
        zi(T, t, z, (.50, -.38, 1.20 + .22 * k, .8, .2), (-.30, -.19, .98, 1.05, .35), ease(seg(lt, .1, .4)), yaw=.45, pitch=.08, brows=.7, blink=lt - 1.6)
        dolly(u, (1.0, -1.3, 1.9), (-.65, -1.0, 1.55), (-.15, 3.0, .92), (-.25, 3.0, .95), 24, (.04, -.04))
        return {}
    return anim


def s_old(S, T):
    """A photo album under water: three old fish on yellowed pictures; Burghi's hand turns the page... the pictures are empty, only the outlines of fish are left; a real one with a suitcase swims past: goodbye."""
    Q.lawn("hol39", 1.)
    key(1.15, (0, 2.6, .9))
    box(O.WOOD(1), None, (0, 3.0, .32), (4.2, 2.0, .10), bevel=.02)
    E = K.empty("alb", (0, 2.62, .42))
    E.rotation_euler.x = .62
    cv = mat("g_alb", (.36, .115, .030), .7, bump=.4, bscale=40)
    pg = mat("g_apg", (.52, .40, .21), .9)
    cr = mat("g_cre", (.86, .78, .58), .7)
    for s in (-1, 1):
        box(cv, E, (s * .56, 0, 0), (1.10, .86, .03), bevel=.008)
        box(pg, E, (s * .54, 0, .022), (1.02, .80, .02), bevel=.003)
    PG = K.empty("apg", (0, 0, .036), E)
    box(pg, PG, (.54, 0, 0), (1.02, .80, .006), bevel=.002)
    CO_ = ((.72, .42, .060), (.60, .24, .040), (.34, .36, .080))

    def photo(par, x, y, i, full, z_, r):
        e = K.empty("pht", (x, y, z_), par)
        e.rotation_euler.z = r
        box(cr, e, (0, 0, 0), (.36, .30, .008), bevel=.001)
        box(mat("g_phg", (.13, .22, .085), .6), e, (0, .012, .003), (.31, .23, .008), bevel=0)
        if full:
            f = Fish(.105, CO_[i])
            f.E.parent = e
            f.E.location, f.E.rotation_euler, f.E.scale = (0, .012, .02), (PI / 2, 0, 0), (1, .25, 1)
        else:
            for j in range(16):
                a = 2 * PI * j / 16
                ball(cr, e, (.095 * math.cos(a) + .01, .012 + .050 * math.sin(a), .009), (.007, .007, .002))
            for y_ in (-.03, 0, .03):
                ball(cr, e, (-.105 - .01, .012 + y_, .009), (.007, .007, .002))
    for i, (x, y, r) in enumerate(((.27, .17, .08), (.77, .12, -.10), (.50, -.21, .04))):
        photo(PG, x, y, i, True, .008, r)
        photo(E, x, y, i, False, .036, -r)
    for i, (x, y, r) in enumerate(((-.30, .15, -.06), (-.76, -.02, .10))):
        photo(E, x, y, i, i == 5, .036, r)
    b = Q.burghi()
    f = Fish(.20, (.72, .42, .060))
    cs = O.case(.55)

    def anim(t, lt, u):
        k = ease(seg(u, .30, .55))
        PG.rotation_euler.y = -PI * k * .985
        PG.location.z = .036 + .012 * k
        bu(T, t, lt, b, 0, 3.55, .0, z=.22, wide=.3 + .7 * seg(u, .5, .62), look=(lerp(.5, -.2, k), -.8 + 1.0 * seg(u, .70, .8)), brow=-.4 * seg(u, .5, .62), nod=.30 - .25 * seg(u, .72, .82), tilt=.06, arms=(1.35, 1.35 + .5 * math.sin(PI * k)), blink=(lt - .5) % 1.6)
        x = lerp(-2.0, 1.7, seg(u, .60, 1.))
        f.set((x, 2.75, 1.62 + .05 * math.sin(5 * t)), t, 0)
        cs.location, cs.rotation_euler = (x + .10, 2.68, 1.24 + .05 * math.sin(5 * t)), (0, .15 * math.sin(5 * t), 0)
        dolly(u, (.65, .1, 2.05), (-.30, -.25, 1.75), (.18, 2.95, .72), (.0, 2.95, .92), 27, (-.05, .04))
        return {}
    return anim


def s_new(S, T):
    """Move-in day on the lake bed: a removals van pulled by a sea turtle... a crab with a sofa on its back, a flat fish as a carpet, a shrimp with a floor lamp, a fat drum fish beats on a drum; Ziad's canoe is a shadow above."""
    P.air("hol39", 1.0)
    K.Fog(7, 26, (.060, .17, .085), .8)
    L.key(1.0, (0, 3., .6))
    K.terrain("bed", mat("g_bed", (.42, .33, .155), .95, bump=.8, bscale=20, col2=(.27, .24, .095), cscale=2), (26, 20), 130, lambda x, y: .10 * K.fbm(x, y, 2, 4) + .03 * math.sin(6 * x + 2 * math.sin(2 * y))).location = (0, 8, 0)
    for i in range(16):
        x, y = -5 + .7 * i, 6.2 + 1.7 * ((i * .618) % 1) * 2
        K.tube("wed", [(x, y, 0), (x + .10, y, .6), (x - .08, y, 1.2), (x + .06, y, 1.7 + .4 * (i % 3))], .05, mat("g_wee", (.075, .15, .030), .7, coat=.4), None, [1.2, 1, .7, .2])
    import sea5 as Z5
    sh = mat("g_crb", (.72, .24, .040), .35, coat=.8, bump=.4, bscale=30)
    cb = K.empty("crb", (0, 0, 0))
    ball(sh, cb, (0, 0, .20), (.34, .25, .16))
    LG = [K.tube("clg", [(0, 0, 0)] * 4, .030, sh, None, [1.2, 1, .8, .3]) for _ in range(6)]
    CW = [ball(sh, cb, (s * .44, -.18, .22), (.12, .15, .09)) for s in (-1, 1)]
    ce = Z5.eyes(cb, .062, .11, -.18, .40)
    so = K.empty("sfa", (0, 0, .37), cb)
    sm = mat("g_sfa", (.84, .54, .070), .85, bump=.3, bscale=40)
    box(sm, so, (0, 0, .08), (.80, .36, .16), bevel=.03)
    box(sm, so, (0, .16, .26), (.80, .10, .34), bevel=.03)
    for s in (-1, 1):
        box(sm, so, (s * .40, 0, .16), (.10, .36, .26), bevel=.03)
    fl = K.mesh("flt", [(0, 0, 0)] * (36 * 24), OK.grid(36, 24), mat("g_flt2", (.50, .36, .13), .8, bump=.5, bscale=20, col2=(.70, .54, .20), cscale=5), None)
    U_, V_ = np.meshgrid(np.linspace(-1, 1, 36), np.linspace(-1, 1, 24))
    fe = K.empty("fle", (0, 0, 0))
    FE = Z5.eyes(fe, .055, .09, -.02, .03)
    sp = K.empty("shr", (0, 0, 0))
    sm2 = mat("g_shp", (.80, .44, .16), .3, coat=.8)
    for i in range(8):
        a = -.3 + .30 * i
        ball(sm2, sp, (.24 * math.sin(a) - .05, 0, .30 + .24 * math.cos(a) - .2), (.085 - .006 * i, .07 - .005 * i, .085 - .006 * i))
    SE = Z5.eyes(sp, .040, .055, -.075, .36)
    for s in (-1, 1):
        K.tube("ant", [(-.05, s * .03, .42), (-.20, s * .10, .62), (-.42, s * .14, .60)], .007, sm2, sp)
    lp = K.empty("lap", (.20, -.10, .1), sp)
    cyl(O.BRASS(), lp, (0, 0, .40), .014, .9, n=20)
    V.lathe("lsh", [(.17, .78), (.10, 1.0)], glow("g_lsh", (1, .74, .30), 1.1), lp, n=40)
    dr = Fish(.46, (.52, .50, .24), .62, stripe=(.20, .17, .070))
    dm = K.empty("drm", (0, 0, 0))
    cyl(mat("g_drm", (.72, .20, .035), .5, coat=.5), dm, (0, 0, .17), .24, .30, n=60, bevel=.01)
    cyl(mat("g_cre", (.86, .78, .58), .7), dm, (0, 0, .33), .235, .02, n=60)
    ST = [K.tube("dst", [(0, 0, 0)] * 2, .014, O.WOOD(1), None) for _ in range(2)]
    F = [Fish(.10, (.78, .60, .14), .4) for _ in range(9)]
    sha = ball(mat("g_sha", (.030, .060, .025), .9), None, (.9, 7.5, 3.9), (1.5, .42, .18))
    BB = [ball(K.pbr("g_abb", (.86, .74, .42), .06, coat=1., alpha=.34), None, (0, 0, -9), 1) for _ in range(12)]

    def anim(t, lt, u):
        x = lerp(1.75, .15, ease(u))
        cb.location, cb.rotation_euler = (x, 3.4, .06 + .03 * abs(math.sin(11 * t))), (0, .05 * math.sin(11 * t), 0)
        Z5.look(ce, -.6, .1, .062, (lt - .7) % 1.9, .5)
        for i, o in enumerate(LG):
            s = 1 if i % 2 else -1
            j = i // 2
            f = math.sin(11 * t + 2 * i)
            A.pts(o, [(x + s * .22, 3.32 + .12 * j, .22), (x + s * .46, 3.28 + .16 * j, .36), (x + s * .62 + .05 * f, 3.22 + .2 * j, .14), (x + s * .66 + .08 * f, 3.2 + .2 * j, .02 + .06 * max(0, f))])
        fx = lerp(-.2, -1.55, u)
        w_ = .10 * np.sin(5 * U_ - 9 * t) * (np.abs(V_) ** 1.5 + .15)
        r = np.sqrt(np.maximum(0, 1 - U_ ** 2)) ** .6
        A.put(fl, np.stack([fx + .62 * U_, 2.75 + .40 * V_ * r, .75 + w_ + .03 * (1 - V_ ** 2) * r], -1).reshape(-1, 3))
        fe.location = (fx - .36, 2.70, .80)
        Z5.look(FE, -.3, .1, .055, (lt - 1.1) % 2.2, .3)
        sp.location, sp.rotation_euler = (lerp(-.35, -.95, u), 4.35, .62 + .06 * math.sin(4 * t)), (0, .08 * math.sin(4 * t), 0)
        Z5.look(SE, -.4, 0, .040, (lt - .4) % 1.7, .4)
        dr.set((1.55, 4.9, .92 + .03 * math.sin(16 * t)), t, PI + .25, 5.)
        dm.location = (.80, 4.55, 0)
        for i, o in enumerate(ST):
            a = .5 + .5 * math.sin(16 * t + PI * i)
            A.pts(o, [(1.12, 4.70 + .10 * i, .78), (.80, 4.50 + .10 * i, .38 + .22 * a)])
        for i, f in enumerate(F):
            f.set((((i * .53 - .55 * t) % 7) - 3.5, 5.4 + .22 * (i % 4), 1.75 + .22 * math.sin(1.7 * i) + .05 * math.sin(3 * t + i)), t + i, PI)
        for i, o in enumerate(BB):
            f = (.31 * i + .3 * t) % 1
            o.location = (-2 + .4 * i + .05 * math.sin(5 * t + i), 3.6 + .3 * (i % 5), 3 * f)
            o.scale = (.02 + .012 * (i % 4),) * 3
        sha.location.x = 1.2 - .25 * lt
        dolly(u, (.9, -1.4, .75), (-.85, -1.1, 1.05), (.20, 3.8, .72), (-.10, 3.8, .78), 25, (.05, -.05))
        return {}
    return anim


def s_line(S, T):
    """Burghi in the canoe lets a line with a bell down: ten metres, twenty, the reel spins, the line grows short, he hangs over the side, only his feet in the canoe, the last metre of the string goes round his ankle."""
    Q.shore("gol38", 1.15, y=18., house=True)
    L.key(1.15, (0, 2.9, .9))
    pd = pond()
    c = L.canoe(1.05, 1, False)
    b = Q.burghi()
    E = K.empty("rel", (0, 0, 0), c)
    E.location = (.10, 0, .52)
    for s in (-1, 1):
        cyl(O.WOOD(1), E, (0, s * .12, 0), .22, .03, (PI / 2, 0, 0), 60, .006)
        cyl(O.WOOD(0), E, (0, s * .16, -.22), .022, .44, n=20)
    RP = cyl(mat("g_rop", (.72, .52, .22), .9, bump=.8, bscale=60), E, (0, 0, 0), .19, .20, (PI / 2, 0, 0), 60, 0)
    HD = K.empty("hdl", (0, -.16, 0), E)
    K.tube("hdl", [(0, 0, 0), (.12, -.02, 0), (.12, -.10, 0)], .014, O.BRASS(), HD)
    ln = K.tube("lne", [(0, 0, 0)] * 12, .010, mat("g_rop", (.72, .52, .22), .9, bump=.8, bscale=60), None)
    dr = W.Dots(80, (.74, .84, .56), .3, "g_dr")
    q = np.random.default_rng(4).random((80, 4))

    def anim(t, lt, u):
        pd(t, 0)
        k = ease(seg(u, .12, .85))
        r = .02 * math.sin(1.7 * t)
        lean = .16 * k
        c.location, c.rotation_euler = (0, 3.0, .04 + r), (.02 * math.sin(2 * t), lean + .02 * math.sin(2.7 * t), .0)
        HD.rotation_euler.y = 26 * lt * (u < .88)
        E.rotation_euler = (0, .02 * math.sin(40 * t), 0)
        s = lerp(1., .30, k)
        RP.scale.x, RP.scale.y = .19 * s if RP.scale.x < .5 else s, .19 * s if RP.scale.x < .5 else s
        a = Vector((.10, 3.0, .60 + r))
        e = Vector((1.55, 2.75, .0))
        vib = .02 * math.sin(50 * t)
        A.pts(ln, [tuple(a.lerp(Vector((1.42, 2.80, .36 - .15 * k)), min(1, i / 6)) + Vector((0, 0, vib * math.sin(PI * min(1, i / 6)))) if i <= 6 else Vector((1.42 + .02 * (i - 6), 2.80, .36 - .15 * k - .14 * (i - 6)))) for i in range(12)])
        bu(T, t, lt, b, lerp(-.70, .72, ease(seg(u, .30, .80))), 2.95, lerp(.6, .15, k), z=.17 + r - .02 * k, wide=.4 + .6 * k, look=(.8, -.8), brow=-.7 * k, nod=.12 + .22 * k, tilt=.25 * k, arms=(1.0 + .8 * k + .15 * math.sin(26 * lt) * (u < .3), 1.4 + .4 * k), shake=.4 * k, blink=(lt - 1.0) % 1.8)
        v = (q[:, 0] + 2 * t) % 1
        dr.set(np.column_stack([1.45 + .5 * (q[:, 1] - .5) * v, 2.8 + .3 * (q[:, 2] - .5), .02 + .6 * v * (1 - v) * q[:, 3]]), .012 * (1 - v))
        dolly(u, (-.9, -1.0, 1.15), (.85, -.85, 1.35), (.05, 3.0, .68), (.30, 3.0, .66), 25, (.05, -.06))
        return {}
    return anim


def s_deep(S, T):
    """A cut through the lake, like a cake: first a puddle, a giraffe... a lamp post would look out; then the ground falls, and into the shaft sink, one on the other: a bus, a lighthouse, a whale standing on its tail; twenty storeys of green."""
    P.air("gol38", 1.1)
    key(1.05, (0, 3.2, 1.8))
    E = K.empty("cut", (.35, 6.0, 0))
    g = mat("g_bnk", (.150, .165, .050), .95, bump=.7, bscale=8, col2=(.27, .20, .080), cscale=1.2)
    so = mat("g_pit", (.32, .185, .075), .92, bump=1., bscale=3.5, col2=(.19, .115, .048), cscale=.9)
    TOP, DP = 3.15, 6.0
    for s in (-1, 1):
        box(so, E, (s * 3.05, .3, TOP - 3.2), (3.3, 1.8, 6.4), bevel=.03)
        box(g, E, (s * 3.05, .3, TOP + .02), (3.34, 1.84, .10), bevel=.03)
        for i in range(3):
            Q.tree((s * (1.95 + .85 * i), .5, TOP + .05), 1.0 + .15 * i, i + 3 * s + 5, E, False)
        for i in range(12):
            R.rock((s * (2.0 + .75 * (i % 3)), -.62, TOP - .7 - .5 * i), (.20, .10, .13), i, (.50, .33, .13), (.36, .22, .085), E)
    box(mat("g_bkw", (.13, .20, .070), .9), E, (0, 1.1, TOP - 3.2), (2.9, .1, 6.4), bevel=0)
    fl = box(so, E, (0, .3, 0), (2.8, 1.75, 6.4), bevel=0)
    wa = box(K.pbr("g_wtr", (.10, .22, .11), .08, coat=1., alpha=.45), E, (0, .3, 0), (2.8, 1.7, 1), bevel=0)
    frost.thin(wa)
    TK = [box(GOLD(), E, (-1.55, -.66, TOP - .6 * i), (.34 if i % 5 == 0 else .20, .03, .035), bevel=0) for i in range(11)]
    BS = K.empty("bus", (0, 0, 0), E)
    by = mat("g_bus", (.80, .50, .040), .4, coat=.6)
    box(by, BS, (0, 0, .24), (1.10, .36, .40), bevel=.04)
    for i in range(5):
        box(mat("g_wdk", (.05, .09, .05), .2, coat=.8), BS, (-.40 + .20 * i, -.185, .32), (.15, .02, .14), bevel=0)
    for x in (-.33, .33):
        cyl(RUBBER_(), BS, (x, -.17, .06), .09, .08, (PI / 2, 0, 0), 40, .01)
    LH = K.empty("lth", (0, 0, 0), E)
    V.lathe("lth", [(.30, 0), (.17, 1.45), (.23, 1.46), (.23, 1.52), (.13, 1.53), (.13, 1.74), (.19, 1.75), (0, 1.94)], mat("g_cre", (.86, .78, .58), .6), LH, n=60)
    for i in range(3):
        V.lathe("lth", [(.288 - .045 * i * 1.6, .18 + .46 * i), (.250 - .045 * i * 1.6, .42 + .46 * i)], mat("g_drm", (.72, .20, .035), .5, coat=.5), LH, n=60)
    ball(glow("g_lmp", (1, .78, .34), 4.), LH, (0, 0, 1.64), .10)
    WH = Fish(1.05, (.15, .25, .14), .42)
    WH.E.parent = E
    F = [Fish(.13, (.78, .60, .14), .4) for _ in range(6)]
    z = Q.ziad((-1.55, 5.15, TOP + .08), .3)
    z.scale = (z.scale[0] * .72,) * 3

    def anim(t, lt, u):
        k = ease(seg(u, .36, .62))
        dp = lerp(.40, DP, k)
        fl.location.z = TOP - dp - 3.2
        wa.scale = (wa.scale.x, wa.scale.y, dp * W1)
        wa.location.z = TOP - .06 - dp / 2
        f = TOP - dp

        def drop(a, h):
            j = ease(seg(u, a, a + .13))
            return lerp(TOP + 2.8, f + h, j) + .06 * math.sin(3 * t) * (j < 1)
        BS.location, BS.rotation_euler = (0, .1, drop(.60, 0)), (0, .05, .1)
        LH.location = (-.25, .1, drop(.68, .46))
        WH.set((.55, .2, drop(.76, 3.3) if u > .7 else 20), t, 0, 3.)
        WH.E.rotation_euler = (0, PI / 2 + .1 * math.sin(2 * t), .4)
        for i, o in enumerate(TK):
            o.hide_render = TOP - .6 * i < f - .02
        for i, f_ in enumerate(F):
            a = .8 * t + i
            f_.set((.35 + .9 * math.cos(a), 5.6 + .25 * math.sin(a), TOP - .2 - (dp - .3) * ((i * .37 + .1) % 1)), t + i, a + PI / 2)
        zi(T, t, z, (.42, -.42, lerp(1.0, .85, k), .7, .2), (-.40, -.30, 1.2 + .4 * k, 1., .2), ease(seg(lt, .1, .4)), yaw=.35, pitch=.25 * k, brows=.5 + .5 * k, blink=lt - 2.)
        cam((lerp(-1.3, .5, k), lerp(-1.5, -7.4, k), lerp(4.6, 1.6, k)), (lerp(-.4, .15, k), 5.6, lerp(3.55, .95, k)), lerp(27, 26, k), roll=lerp(.05, -.03, u))
        return {}
    W1 = .5
    return anim


def RUBBER_():
    return mat("g_rub", (.030, .034, .024), .6)


def s_chim(S, T):
    """The canoe glides through golden mist; out of it grows something tall and red-brown: a brick chimney, standing in the open water, a gull on its pot; Burghi pushes his hat back."""
    Q.shore("gol38", 1.1, y=24., house=False)
    K.Fog(10, 34, (.50, .42, .22), .5)
    L.key(1.1, (-.7, 2.6, 1.))
    pd = pond()
    ch = Q.chimney(None, (1.3, 7.8, -.35), 1.35)
    c = L.canoe(1.0, 1, False)
    b = Q.burghi()
    MI = [ball(K.pbr("g_mst%d" % (i % 3), (.80, .70, .45), .9, alpha=.12), None, (-4 + 1.5 * i, 6.5 + 1.2 * (i % 3), .25), (1.9, .9, .45)) for i in range(8)]
    gu = K.empty("gul", (0, 0, 0))
    ball(mat("g_cre", (.86, .78, .58), .6), gu, (0, 0, .14), (.17, .10, .11))
    ball(mat("g_cre", (.86, .78, .58), .6), gu, (-.15, 0, .28), .070)
    K.tube("gbk", [(-.20, 0, .275), (-.31, 0, .262)], .018, mat("g_gbk", (.82, .44, .030), .5), gu, [1, .2])
    ball(mat("g_ink", (.012, .040, .026), .5), gu, (-.185, -.052, .295), .013)
    for s in (-1, 1):
        ball(mat("g_gwg", (.44, .40, .27), .7), gu, (.05, s * .09, .16), (.18, .025, .065))
        cyl(mat("g_gbk", (.82, .44, .030), .5), gu, (.01, s * .035, .02), .008, .08, n=10)

    def anim(t, lt, u):
        pd(t, 0)
        x = lerp(-1.6, -.85, ease(u))
        r = .02 * math.sin(1.7 * t)
        c.location, c.rotation_euler = (x, 2.9, .03 + r), (.02 * math.sin(2 * t), .02 * math.sin(1.5 * t), .25)
        bu(T, t, lt, b, x + .1, 2.9, .55, z=.13 + r, wide=.4 + .6 * seg(u, .3, .45), look=(.7, .3), brow=.6, nod=-.12, tilt=.10, arms=(1.0, 1.4 + 1.2 * seg(u, .55, .7)), blink=(lt - .8) % 1.7)
        for i, o in enumerate(MI):
            o.location.x = -4 + 1.5 * i + (.9 * t if i % 2 else -.9 * t)
        gu.location, gu.rotation_euler = (1.3, 7.7, 2.98), (0, .10 * math.sin(5 * t) * (math.sin(2 * t) > 0), .3)
        dolly(u, (-1.4, -1.6, 1.05), (.1, -1.4, 1.40), (-.35, 4.5, .95), (.10, 4.5, 1.28), 25, (-.04, .04))
        return {}
    return anim


def s_house(S, T):
    """The chimney, then the camera sinks below the surface: under it, faint and golden like a memory, the whole house, lamps in the windows, a family of catfish at the dinner table; a light goes out, and only the chimney is real."""
    P.air("gol38", 1.0)
    K.Fog(9, 30, (.10, .19, .070), .8)
    pd = pond(30, (0, 26), (150, 150), K.pbr("g_und", (.16, .30, .10), .10, coat=1., alpha=.60))
    H, ch = Q.villa((.35, 8.2, -4.05), 1.35)
    m = mat("g_bed", (.42, .33, .155), .95, bump=.8, bscale=20, col2=(.27, .24, .095), cscale=2)
    K.terrain("bed", m, (30, 24), 110, lambda x, y: -4.05 + .14 * K.fbm(x, y, 2, 4)).location = (0, 10, 0)
    K.light("AREA", (-1.5, 4.5, -1.0), 520, (1, .80, .42), 3, (.3, 8, -2.6)).visible_glossy = False
    L.key(1.0, (-1.2, 3.0, 1.0))
    z = Q.ziad((-1.05, 3.4, .1), .35)
    c = L.canoe(.95, 1, False)
    F = [Fish(.17, (.52, .50, .24), .5, stripe=(.20, .17, .070)) for _ in range(3)] + [Fish(.11, (.78, .60, .14), .4) for _ in range(6)]
    for i in range(12):
        x = -5 + .95 * i
        K.tube("wed", [(x, 6.4 + (i % 3) * 1.6, -4.1), (x + .1, 6.4 + (i % 3) * 1.6, -3.4), (x - .1, 6.4 + (i % 3) * 1.6, -2.7)], .05, mat("g_wee", (.075, .15, .030), .7, coat=.4), None, [1.2, 1, .2])
    BB = [ball(K.pbr("g_abb", (.86, .74, .42), .06, coat=1., alpha=.34), None, (0, 0, -9), 1) for _ in range(14)]

    def anim(t, lt, u):
        pd(t, 0)
        r = .02 * math.sin(1.7 * t)
        c.location, c.rotation_euler = (-1.05, 3.4, .03 + r), (.02 * math.sin(2 * t), .02 * math.sin(1.5 * t), .25)
        z.location.z = .10 + r
        zi(T, t, z, (.50, -.42, 1.25, .8, .2), (-.30, -.19, .98, 1.05, .35), ease(seg(lt, .1, .4)), yaw=.35, pitch=.05, brows=.6, blink=lt - 1.2)
        for i, f in enumerate(F):
            if i < 3:
                f.set((-.65 + .75 * i, 6.55 + .1 * math.sin(t + i), -2.75 + .10 * math.sin(2 * t + 2 * i)), t + i, .3 * math.sin(t + i) + (PI if i == 2 else 0), 5.)
            else:
                a = .5 * t + i
                f.set((.3 + 2.4 * math.cos(a), 7.0 + .8 * math.sin(a), -1.4 - .25 * (i % 3)), t + i, a + PI / 2)
        for i, o in enumerate(BB):
            f = (.31 * i + .25 * t) % 1
            o.location = (1.35 + .15 * math.sin(4 * t + i), 7.6, -2.6 + 2.5 * f)
            o.scale = (.03 + .015 * (i % 4),) * 3
        k = ease(seg(u, .30, .72))
        cam((lerp(-.9, .9, k), lerp(-.5, .4, k), lerp(1.45, -1.9, k)), (lerp(-.25, .35, k), 7.0, lerp(1.15, -2.0, k)), lerp(25, 24, k), roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_hello(S, T):
    """Burghi knocks on the bricks, lifts his bucket hat, puts an ear to the chimney; from the pot rises, politely, a smoke ring... a bubble ring; the gull bows."""
    Q.shore("gol38", 1.15, y=20., house=False)
    L.key(1.2, (0, 2.9, 1.3))
    pd = pond()
    ch = Q.chimney(None, (.85, 3.55, -.75), 1.0)
    c = L.canoe(1.0, 1, False)
    b = Q.burghi(True, "none")
    HT = K.empty("hhh", (0, 0, 0))
    V.lathe("hbk", [(0, .26), (.13, .26), (.17, .23), (.215, .04), (.225, .02), (.36, -.06), (.355, -.075), (.21, 0), (.16, .22), (0, .245)], mat("g_bkt", (.215, .225, .075), .9, bump=.6, bscale=55), HT, n=80)
    RG = [K.tube("brg", [(math.cos(2 * PI * i / 40), math.sin(2 * PI * i / 40), 0) for i in range(41)], .20, K.pbr("g_abb", (.86, .74, .42), .06, coat=1., alpha=.34), None) for _ in range(3)]
    f = Fish(.16, (.52, .50, .24), .5, stripe=(.20, .17, .070))

    def anim(t, lt, u):
        pd(t, 0)
        r = .02 * math.sin(1.7 * t)
        c.location, c.rotation_euler = (-.45, 2.95, .03 + r), (.02 * math.sin(2 * t), .02 * math.sin(1.5 * t), .15)
        k = ease(seg(u, .04, .18)) * (1 - ease(seg(u, .50, .62)))
        e = ease(seg(u, .60, .74))
        kn = max(0, math.sin(16 * lt)) * (u > .24) * (u < .46)
        bu(T, t, lt, b, lerp(-.35, -.05, e), 2.95, .45, z=.13 + r, wide=.4, look=(.8, .3), brow=.8, nod=.10 * k, tilt=.30 * e, arms=(1.0 + 1.7 * k, 1.75 + .30 * kn + .5 * e), blink=(lt - .7) % 1.7)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_head"].matrix_world @ Vector((0, .035, .290))
        a = Q.hand(b, -1, (0, -.04, .02))
        HT.location = tuple(h.lerp(a, k))
        HT.rotation_euler = (-.12, -.5 * k + .30 * e, 0)
        for i, o in enumerate(RG):
            v = seg(u, .66 + .10 * i, 1.05 + .10 * i)
            s = (.08 + .22 * v) * (v > 0) + 1e-3
            o.location, o.scale = (.85 + .05 * math.sin(4 * t), 3.55, 1.72 + .85 * v), (s, s, s * .8)
        j = math.sin(PI * seg(u, .74, .98))
        f.set((.85, 3.45, 1.35 + .55 * j), t, PI + .5, 7.)
        f.E.rotation_euler.y = -.6 + 1.2 * seg(u, .74, .98)
        dolly(u, (-1.0, -.9, 1.0), (.55, -.75, 1.35), (.12, 3.1, .92), (.22, 3.1, 1.10), 24, (.04, -.05))
        return {}
    return anim
