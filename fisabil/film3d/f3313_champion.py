"""FILM 33, scene 13: the world championship.

Lines: 0 B and now, the world championship of lightning! | 1 Z the referee is a satellite; it counted lightning for sixteen years! | 2 B and who was the champion? | 3 Z before that the champion was in the middle of Africa | 4 B I am afraid! I cannot look! | (a drum roll) | 5 Z and the winner: Lake Maracaibo! | 6 B we won! I thank my mother, the mountains and the vapour! | 7 Z more than two hundred flashes a year over every square kilometre! | 8 B and I wrote them all in the register!"""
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
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "NASA"), (3, 3, "NASA"), (5, 5, "NASA"), (7, 7, "NASA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_stadium)), dict(t0=w(1) - .3, f=live(s_referee)), dict(t0=g(1, .5), f=live(s_counts)), dict(t0=w(2) - .3, f=live(s_champ)),
            dict(t0=w(3) - .3, f=live(s_congo)), dict(t0=w(4) - .3, f=live(s_afraid)), dict(t0=e(4) + .05, f=live(s_drum)), dict(t0=w(5) - .3, f=live(s_winner)),
            dict(t0=g(5, .5), f=live(s_burst)), dict(t0=w(6) - .3, f=live(s_thanks)), dict(t0=w(7) - .3, f=live(s_square)), dict(t0=g(7, .5), f=live(s_two)),
            dict(t0=w(8) - .3, f=live(s_wrote))]


def arena(k=1., crowd=True, y=6.):
    """A stadium of evening clouds: three rising steps of heads of cloud round an oval of glass; little clouds with eyes are the crowd; lamps on four thin masts."""
    P.air("nit33", 1.05)
    O.stars(260, big=1.5)(0)
    m = L.cloudmat(1, (.13, .16, .11), (.24, .25, .15))[0]
    q = random.Random(7)
    for r in range(4):
        n = 34 + 5 * r
        for i in range(n):
            a = lerp(-.42, PI + .42, i / (n - 1))
            ball(m, None, ((4.4 + 1.15 * r) * math.cos(a) + q.uniform(-.1, .1), y + (3.0 + .95 * r) * math.sin(a), -.35 + .62 * r + q.uniform(-.06, .06)), (.52, .50, .42 + .05 * r))
    cyl(K.pbr("l_ice", (.010, .10, .085), .10, coat=1.), None, (0, y - .4, -.12), 4.2, .10).scale.y = .78
    CR = []
    if crowd:
        cm = [K.pbr("l_cr%d" % i, c, .95, sss=.2) for i, c in enumerate(((.62, .56, .36), (.24, .42, .28), (.72, .40, .10), (.16, .34, .30)))]
        for r in range(3):
            n = 15 + 3 * r
            for i in range(n):
                a = lerp(.02, PI - .02, (i + .5 * (r % 2)) / (n - 1))
                x, yy, z = (4.4 + 1.15 * r) * math.cos(a), y + (3.0 + .95 * r) * math.sin(a), .22 + .64 * r
                e = K.empty("crd", (x, yy, z))
                mm = cm[q.randrange(4)]
                for dx, dz, s in ((-.15, 0, .15), (.15, 0, .15), (0, .08, .20)):
                    ball(mm, e, (dx, 0, dz), (s, s * .8, s))
                for dx in (-.06, .06):
                    ball(U.CREAM(), e, (dx, -.15, .11), .045)
                    ball(O.INK(), e, (dx, -.19, .11), .021)
                CR.append((e, z, q.uniform(0, 6), q.uniform(5, 9)))
    for x, yy in ((-5.6, y + .2), (5.6, y + .2), (-3.6, y + 4.6), (3.6, y + 4.6)):
        cyl(U.IRON(), None, (x, yy, 2.0), .04, 4.6)
        box(U.IRON(), None, (x, yy, 4.35), (.75, .10, .42))
        for j in range(6):
            ball(glow("l_fl", (1, .86, .52), 7.), None, (x - .25 + .25 * (j % 3), yy - .07, 4.25 + .19 * (j // 3)), .075)
    K.light("AREA", (-3.5, 2, 5.2), 460 * k, (1, .86, .58), 1.6, (0, y, .3)).visible_glossy = False
    K.light("AREA", (3.5, 2, 5.2), 300 * k, (.75, 1, .72), 1.6, (0, y, .3)).visible_glossy = False

    def wave(t, h=.10, w=0.):
        for e, z, a, f in CR:
            ph = max(0, math.sin(2.4 * t - .9 * e.location.x)) ** 6 * w
            e.location.z = z + h * abs(math.sin(f * t * .8 + a)) + .28 * ph
            e.rotation_euler.y = .10 * math.sin(f * t + a)
    return wave


def podium():
    """Three steps of driftwood: the highest in the middle."""
    for x, h in ((-.95, .34), (0, .62), (.95, .22)):
        box(O.WOOD(1 if x else 0), None, (x, 5.0, h / 2 - .08), (.93, .85, h), bevel=.02)
        for i, n in enumerate((2, 1, 3)):
            if (-.95, 0, .95)[i] == x:
                for j in range(n):
                    box(U.GOLD(), None, (x - .08 * (n - 1) / 2 + .08 * j, 4.56, h * .5 - .06), (.035, .02, .17), bevel=.004)


def sat(par=None, s=1.):
    """The referee: a satellite with one great lens eye, a whistle and a striped shirt."""
    e = K.empty("sat", (0, 0, 0), par)
    e.scale = (s,) * 3
    a, b = K.pbr("l_st1", (.80, .74, .54), .5, coat=.3), K.pbr("l_st2", (.015, .040, .036), .5, coat=.3)
    for i in range(7):
        box(a if i % 2 else b, e, (-.27 + .09 * i, 0, 0), (.09, .46, .62), bevel=.004)
    for q in (-1, 1):
        K.tube("sat", [(q * .31, 0, 0), (q * .50, 0, 0)], .025, U.GOLD(), e)
        for i in range(3):
            box(K.pbr("l_spn", (.008, .085, .080), .15, coat=1.), e, (q * (.70 + .36 * i), 0, 0), (.33, .03, .52), bevel=.004)
            for j in range(3):
                box(U.GOLD(), e, (q * (.70 + .36 * i), -.018, -.17 + .17 * j), (.33, .006, .010), bevel=0)
    V.lathe("lns", [(0, 0), (.20, 0), (.22, .03), (.22, .16), (.19, .18), (.17, .10), (0, .09)], U.GOLD(), e, n=70).rotation_euler.x = PI / 2
    ey = K.empty("sey", (0, -.26, .02), e)
    ball(U.CREAM(), ey, (0, .02, 0), (.175, .07, .175))
    p = ball(O.INK(), ey, (0, -.035, 0), (.075, .025, .075))
    li = ball(b, ey, (0, 0, 0), (.20, .11, .20))
    wh = K.empty("whi", (.10, -.33, -.24), e)
    ball(U.TERRA(), wh, (0, 0, 0), .055)
    box(U.TERRA(), wh, (-.06, 0, .025), (.12, .045, .035), bevel=.005)
    K.tube("san", [(.12, 0, .30), (.18, 0, .56)], .010, U.IRON(), e)
    ball(glow("l_led", (1, .66, .10), 3.), e, (.18, 0, .58), .03)

    def look(x, z, bl=9.):
        p.location = (.07 * x, -.040, .07 * z)
        k = math.exp(-((bl - .1) / .05) ** 2)
        li.location = (0, .012 - .05 * k, .20 * (1 - k))
        li.scale = (.19, .105, max(.02, .19 * k + .03))
    return e, look, wh


def s_stadium(S, T):
    """And now: the world championship of lightning! We fly over the brim into a stadium of clouds; the crowd of small clouds does the wave; Burghi in the ring with a tin funnel."""
    wv = arena()
    b = L.burghi()
    f = K.empty("fnl", (0, 0, 0))
    V.lathe("fnl", [(.03, -.10), (.04, .02), (.10, .16), (.20, .28), (.21, .28), (.10, .14), (.03, 0)], U.GOLD(), f, n=60)

    def anim(t, lt, u):
        wv(t, .06, 1.)
        bu(T, t, lt, b, 0, 4.6, .35 * math.sin(1.6 * t), z=-.06, look=(0, .5), wide=1.2, brow=.7, tilt=-.10, arms=(2.5, 2.35), blink=lt - 1.)
        r = .35 * math.sin(1.6 * t)
        f.location = (.0 + .42 * math.sin(r) + .02, 4.6 - .42 * math.cos(r), 1.16)
        f.rotation_euler = (1.35, 0, r)
        dolly(u, (1.6, -2.6, 4.2), (-.2, .6, 1.35), (0, 6, .9), (0, 6, 1.35), 21, (.08, -.05))
        return {}
    return anim


def s_referee(S, T):
    """The referee is a satellite: a satellite in a striped shirt sinks into the stadium on a string of light, whistle at the lens; one great eye blinks; a red... an ochre card in the grip."""
    wv = arena()
    e, look, wh = sat(None, 1.0)
    z = L.ziad((-1.15, 4.7, -.06), .35)
    cd = box(mat("l_crd", (.90, .52, .04), .6), None, (0, 0, 0), (.13, .01, .19), bevel=.004)
    K.light("AREA", (-1.6, 1.8, 2.8), 90, (1, .84, .58), .9, (-.2, 4.7, 1.3)).visible_glossy = False

    def anim(t, lt, u):
        wv(t, .05)
        k = ease(seg(u, .0, .4))
        e.location = (.42, 4.8, lerp(4.4, 1.62, k) + .05 * math.sin(2 * t))
        e.rotation_euler = (.05 * math.sin(1.5 * t), .06 * math.sin(1.2 * t), -.12)
        look(-.5 if u < .7 else .6 * math.sin(5 * t), -.2, lt - 1.7)
        wh.rotation_euler.y = .3 * math.sin(13 * t) * (.5 < u < .7)
        cd.location = (.42 + .60, 4.42, lerp(4.4, 1.62, k) + .05 * math.sin(2 * t) + lerp(-.5, .38, ease(seg(u, .55, .70))))
        zi(T, t, z, (.52, -.24, 1.30, .1, .9), RR, 1, yaw=.40, pitch=-.12, brows=.6, blink=lt - .9)
        dolly(u, (.25, .5, 1.25), (-.1, 1.1, 1.40), (-.1, 5, 1.75), (-.1, 5, 1.50), 20, (-.05, .05))
        return {}
    return anim


def s_counts(S, T):
    """It counted lightning for sixteen years: the Earth at night turns under the satellite: small sparks blink everywhere over the warm lands; each is caught as a dot on its lens; sixteen rings of its path wind round the globe."""
    P.air("nit33", .5)
    O.stars(300, big=1.4)(0)
    r = 2.1
    E = G.earth((0, 8.0, 1.0), r)
    n = 260
    R_ = np.random.default_rng(4)
    sp = np.array(((-71.5, 9.5, .5), (27, -1.5, 8), (22, -4, 7), (-73, 7.5, 3), (103, 3, 6), (110, -3, 6), (73, 34, 4), (-60, -12, 10), (-90, 32, 7), (-75, 5, 5), (18, 4, 9), (133, -14, 5)))
    I = R_.integers(0, len(sp), n)
    lo, la = sp[I, 0] + sp[I, 2] * R_.normal(size=n), sp[I, 1] + .7 * sp[I, 2] * R_.normal(size=n)
    Pn = np.array([np.array(G.unit(a, b)) for a, b in zip(lo, la)]) * 1.008
    D = W.Dots(n, (1, .84, .36), 7., "flh", E)
    f, a0 = 1.2 + 1.8 * R_.random(n), 6 * R_.random(n)
    e, look, wh = sat(None, .55)
    pa = K.tube("orb", [(0, 0, 0)] * 260, .010, glow("l_orb", (1, .60, .16), 1.4), None)
    K.light("AREA", (-4, -2, 6), 900, (1, .90, .70), 3, (0, 8, 1)).visible_glossy = False

    def sp_(v):
        a = 2 * PI * v
        q = .06 * v
        p = np.array((math.cos(a), .82 * math.sin(a), .57 * math.sin(a))) * (r * 1.28)
        c, s = math.cos(6 * q), math.sin(6 * q)
        return np.array((0, 8, 1.0)) + np.array((p[0] * c - p[2] * s * .5, p[1], p[2] + p[0] * s * .5))

    def anim(t, lt, u):
        G.aim(E, -95 + 60 * u + 20, 6)
        k = np.maximum(0, np.sin(f * 2 * PI * t * .5 + a0)) ** 24
        D.set(Pn, .034 * k)
        v = 1.0 + 3.4 * u
        A.pts(pa, [tuple(sp_(max(0, v - 1.6 * i / 259))) for i in range(260)])
        c = sp_(v)
        e.location = tuple(c)
        e.rotation_euler = (.1, .2 * math.sin(t), .3 * math.sin(.7 * t))
        look(-.6 * np.sign(c[0]), -.3, lt - 1.)
        dolly(u, (1.4, .2, 2.2), (-.6, .7, 1.6), (0, 8, 1.0), (0, 8, 1.05), 21, (.08, -.07))
        return {}
    return anim


def s_champ(S, T):
    """And who was the champion? The podium in the light; the top step is empty but for a cloth over something; Burghi creeps nearer to look under it."""
    wv = arena()
    podium()
    b = L.burghi()
    L.cup(None, (0, 5.0, .54), .85)
    v, F = [], []
    n, m = 60, 16
    for j in range(m):
        for i in range(n):
            a = 2 * PI * i / n
            k = j / (m - 1)
            r = .02 + .30 * min(1, k * 2.2) + .10 * k * (1 + .35 * math.sin(9 * a))
            v.append((r * math.cos(a), r * math.sin(a), 1.42 - .02 * k - .86 * max(0, k - .25) / .75))
    for j in range(m - 1):
        F += [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for i in range(n)]
    c = K.mesh("clt", v, F, K.pbr("l_clt", (.20, .045, .014), .8, bump=.2, bscale=30, col2=(.28, .065, .018), cscale=4), None)
    c.location = (0, 5.0, .0)
    c.modifiers.new("s", "SOLIDIFY").thickness = .012

    def anim(t, lt, u):
        wv(t, .05)
        k = ease(seg(u, .05, .6))
        bu(T, t, lt, b, lerp(-1.6, -.78, k), 4.35, .85, z=-.06, look=(.7, .3), wide=1.2, brow=.7, tilt=.16 * k, arms=(1.3, lerp(1.3, 1.9, k)), blink=lt - 1.)
        c.rotation_euler.y = .03 * math.sin(7 * t) * (u > .6)
        dolly(u, (-.95, .9, .85), (.05, 1.3, 1.15), (-.45, 5, .95), (-.30, 5, 1.0), 20, (-.05, .05))
        return {}
    return anim


def s_congo(S, T):
    """Before that, the champion was in the middle of Africa: the old champion: a big proud thunder cloud with a gold belt of lamps over a green hill land with a river; it nods politely."""
    P.air("nit33", 1.05)
    x, y = np.meshgrid(np.linspace(-12, 12, 170), np.linspace(1, 24, 150))
    hh = 1.0 * CO.noise(.32 * x, .32 * y, 3) + .25 * CO.noise(x, y, 5) + .12 * (y - 6) * (y > 6) * .6
    rv = np.exp(-((x - 1.8 * np.sin(.45 * y) - .4) / .75) ** 2)
    h = hh * (1 - rv) - .55 * rv
    K.mesh("jgl", np.stack([x, y, h], -1).reshape(-1, 3), OK.grid(170, 150), K.pbr("l_jgl", (.018, .085, .022), .9, bump=1.6, bscale=5, col2=(.055, .16, .035), cscale=1.5), None)
    U.Ocean(None, (-12, 12), (1, 24), (60, 60), .0, 0, pw=.9, z=-.22) if False else box(K.pbr("l_rvr", (.010, .10, .080), .06, coat=1.), None, (0, 12, -.32), (24, 24, .10), bevel=0)
    q = random.Random(5)
    lf = [K.pbr("l_tr%d" % i, c, .85, bump=1.2, bscale=7) for i, c in enumerate(((.022, .11, .025), (.05, .17, .035), (.10, .19, .03)))]
    for i in range(170):
        a, b_ = q.uniform(-10, 10), q.uniform(3, 21)
        if abs(a - 1.8 * math.sin(.45 * b_) - .4) < 1.1:
            continue
        zz_ = float(np.interp(a, np.linspace(-12, 12, 170), h[int((b_ - 1) / 23 * 149)]))
        r = q.uniform(.28, .55)
        ball(lf[i % 3], None, (a, b_, zz_ + r * .5), (r, r, r * .75))
    st = L.Storm(c=(.5, 24), s=.62, h=11, base=3.6, watt=1.2, w=2.0)
    e = H.Eyes(None, .80, 1.1, gap=.75, z=0, brow=mat("l_cgb", (.05, .07, .045), .9))
    for y_, *_ in e.e:
        y_.location = (2.6 * y_.location.x + .5, 17.6, 6.9)
        y_.scale = tuple(3.4 * s for s in y_.scale)
    K.light("AREA", (-6, 4, 12), 2600, (1, .86, .60), 3, (.5, 22, 7)).visible_glossy = False
    K.light("AREA", (-4, 0, 7), 900, (.85, 1, .68), 3, (0, 10, 0)).visible_glossy = False

    def anim(t, lt, u):
        st.set(t, 1.3, [(.4, 0), (1.1, 3), (1.7, 1), (2.4, 4)], lt, rate=1.6)
        e.set((0, -.5 * math.sin(PI * seg(u, .4, .8))), .7, lt - 1.4, -.3)
        dolly(u, (-1.4, -1.0, 2.0), (.8, .3, 2.6), (.2, 12, 2.6), (.4, 14, 4.0), 22, (-.07, .06))
        return {}
    return anim


def s_afraid(S, T):
    """I am afraid, I cannot look! Burghi pulls the cap right over his face with both claws, his knee... his wheel shakes; the cloud crowd behind bites its nails."""
    wv = arena()
    b = L.burghi()
    cp = bpy.data.objects["kcp"]
    K.light("AREA", (-1.4, 1.6, 2.4), 80, (1, .84, .58), .8, (0, 4.4, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        wv(t, .02)
        k = ease(seg(u, .10, .35))
        sh = .012 * math.sin(38 * t)
        cp.location = (0, .055 - .02 * k, lerp(.345, .12, k))
        cp.scale = (lerp(1, 1.12, k),) * 3
        pk = seg(u, .70, .80)
        cp.rotation_euler.x = -.20 - .30 * ease(pk)
        bu(T, t, lt, b, sh, 4.2, .05, z=-.06, look=(0, -.5 * pk), wide=.8, brow=1., tilt=.06 * math.sin(4 * t), arms=(2.62, 2.62), blink=9)
        dolly(u, (.35, 1.6, 1.05), (.05, 2.1, 1.15), (0, 4.2, 1.05), (0, 4.2, 1.15), 21, (.05, -.05))
        return {}
    return anim


def s_drum(S, T):
    """The drum roll: a rain drop... two sticks whirl on a drum so near that they blur; the envelope of the referee is torn open beside it."""
    wv = arena(1., False)
    V.lathe("drm", [(0, .30), (.62, .30), (.64, .29), (.64, -.10), (.60, -.14)], K.pbr("l_drb", (.36, .075, .018), .4, coat=.8), None, n=90).location = (0, 4.4, .55)
    cyl(K.pbr("l_dhd", (.86, .76, .52), .7, sss=.2), None, (0, 4.4, .855), .60, .012)
    for z in (.45, .84):
        ring(U.GOLD(), None, (0, 4.4, z), .642, .028)
    for i in range(16):
        a = 2 * PI * i / 16
        K.tube("rop", [(.65 * math.cos(a), 4.4 + .65 * math.sin(a), .84), (.65 * math.cos(a + .2), 4.4 + .65 * math.sin(a + .2), .45)], .010, U.CREAM())
    ST = []
    for q in (-1, 1):
        s = K.empty("stk", (q * .52, 4.0, 1.12))
        K.tube("stk", [(0, 0, 0), (-q * .42, .32, 0)], .022, O.WOOD(0), s, [1.2, .7])
        ball(O.WOOD(0), s, (-q * .44, .335, 0), (.045, .035, .035))
        ST.append(s)
    n = 60
    D = W.Dots(n, (.95, .80, .45), .5, "dsp")
    p = np.random.default_rng(4).random((n, 4))
    K.light("AREA", (-1.4, 2.0, 2.6), 90, (1, .84, .58), .8, (0, 4.4, .9)).visible_glossy = False

    def anim(t, lt, u):
        for i, s in enumerate(ST):
            s.rotation_euler.x = -.30 - .30 * abs(math.sin(21 * t + i * PI / 2))
        v = (p[:, 0] + 2.2 * t) % 1
        D.set(np.stack([.5 * (p[:, 1] - .5) + 0, 4.4 + .5 * (p[:, 2] - .5), .865 + .5 * p[:, 3] * 4 * v * (1 - v)], -1), .009)
        dolly(u, (.55, 2.7, 1.75), (.0, 3.0, 1.45), (0, 4.4, .92), (0, 4.4, .95), 22, (.05, -.05))
        return {}
    return anim


def s_winner(S, T):
    """And the winner: Lake Maracaibo! Ziad on the podium pulls the cloth away: the gold cup shines; the stadium's lamps swing to it."""
    wv = arena()
    podium()
    z = L.ziad((-.82, 4.55, -.06), .45)
    c = L.cup(None, (0, 5.0, .54), .85)
    n, m = 40, 24
    a, b_ = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m))
    cl = K.mesh("clt", [(0, 0, 0)] * (n * m), OK.grid(n, m), K.pbr("l_clt", (.20, .045, .014), .8, bump=.2, bscale=30, col2=(.28, .065, .018), cscale=4), None)
    cl.modifiers.new("s", "SOLIDIFY").thickness = .012
    sp = K.light("SPOT", (0, 2.2, 4.4), 0, (1, .84, .50), .08, (0, 5, 1.0))
    sp.data.spot_size = .42
    sp.visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .38, .60))
        wv(t, .04 + .16 * k)
        sp.data.energy = 60 + 700 * k
        h = l3((.46, -.36, 1.38), (.34, -.40, 1.72), k)
        zi(T, t, z, (*h, .7, .2), RR, 1, yaw=lerp(.35, -.05, k), brows=.9, blink=lt - .8)
        ca, sa = math.cos(.45), math.sin(.45)
        hw = np.array((-.82 + h[0] * ca - h[1] * sa, 4.55 + h[0] * sa + h[1] * ca, -.06 + h[2] + .02))
        an = 2 * PI * a
        r = .05 + .30 * np.minimum(1, 2.2 * b_) + .08 * b_ * (1 + .35 * np.sin(9 * an))
        A0 = np.stack([r * np.cos(an), 5.0 + r * np.sin(an), 1.42 - .86 * np.maximum(0, b_ - .25) / .75], -1)
        B0 = np.stack([hw[0] + .35 * b_ * (a - .5) + .10 * np.sin(6 * t + 7 * b_) * b_, hw[1] + .04 * np.sin(14 * a) * b_, hw[2] - 1.0 * b_ * (1 - .2 * np.sin(5 * t) * b_)], -1)
        X = A0 * (1 - k) + B0 * k
        cl.data.vertices.foreach_set("co", X.reshape(-1).astype("f"))
        cl.data.update()
        dolly(u, (.55, 1.7, 1.15), (.10, 1.2, 1.35), (-.25, 5, 1.05), (-.22, 5, 1.20), 20, (.05, -.05))
        return {}
    return anim


def s_burst(S, T):
    """The stadium goes mad: the crowd jumps, gold paper falls like rain, bolts drum behind the rim; the storm cloud of the lake looks over the wall and blushes gold."""
    wv = arena()
    podium()
    L.cup(None, (0, 5.0, .54), .85)
    st = L.Storm(c=(0, 34), s=.95, h=14, base=2.5, watt=1.4, w=2.2)
    n = 420
    D = W.Dots(n, (1, .62, .10), .7, "cnf")
    q = np.random.default_rng(6).random((n, 5))

    def anim(t, lt, u):
        wv(t, .34, .6)
        st.set(t, 1.7, [(.1, 0), (.4, 2), (.8, 4), (1.2, 1), (1.6, 3), (2.1, 0)], lt, rate=2.)
        v = (q[:, 0] + (.16 + .10 * q[:, 1]) * t) % 1
        D.set(np.stack([-4.5 + 9 * q[:, 2] + .25 * np.sin(4 * t + 20 * q[:, 3]), 2.6 + 6 * q[:, 4], 4.4 - 4.6 * v], -1), .018 + .012 * np.sin(11 * t + 30 * q[:, 3]))
        dolly(u, (-.9, 1.6, .55), (.7, -.4, 1.35), (0, 6, 1.6), (0, 6, 1.95), 19, (-.08, .06))
        return {}
    return anim


def s_thanks(S, T):
    """We won! Burghi on the top step with a cup far too heavy: it pulls him to the left, to the right; he speaks into a flower... into his whistle like a microphone; a tear of joy."""
    wv = arena()
    podium()
    b = L.burghi()
    c = L.cup(None, (0, 0, 0), .80)[0]
    te = ball(K.pbr("l_drp", (.25, .62, .48), .02, coat=1., alpha=.55, emit=(.45, .95, .72), es=.35), None, (0, 0, -5), (.022, .02, .032))
    K.light("AREA", (-1.6, 2.0, 3.0), 95, (1, .84, .58), .8, (0, 5, 1.6)).visible_glossy = False

    def anim(t, lt, u):
        wv(t, .14)
        s = math.sin(2.1 * t)
        bu(T, t, lt, b, .10 * s, 5.0, .05, z=.54, look=(.2 * s, .4), wide=1.25, brow=1., tilt=.17 * s, arms=(2.2 + .15 * s, 2.2 - .15 * s), blink=lt - 1.4)
        c.location = (.10 * s + .30 * s, 4.62, 1.86 + .03 * math.cos(4 * t))
        c.rotation_euler = (0, .32 * s, 0)
        v = (lt * .7) % 1
        te.location = (.17 + .10 * s, 4.70, 1.68 - .75 * v * v) if v > .1 else (0, 0, -5)
        dolly(u, (.45, 1.9, 1.35), (.0, 2.3, 1.55), (0, 5, 1.65), (0, 5, 1.80), 21, (.05, -.05))
        return {}
    return anim


def s_square(S, T):
    """More than two hundred flashes a year over every square kilometre: one square of lake, cut out like a piece of cake: over it a small cloud that drums bolt after bolt; every hit leaves a glowing pin; the square fills."""
    P.air("nit33", 1.05)
    O.stars(240, big=1.4)(0)
    U.planks(-1, 6, 7)
    box(K.pbr("l_ear", (.17, .075, .025), .95, bump=1., bscale=8, col2=(.26, .13, .045), cscale=3), None, (0, 4.2, .42), (2.3, 2.3, .55), bevel=.02)
    wt = box(K.pbr("l_lwt", (.012, .17, .115), .06, coat=1.), None, (0, 4.2, .80), (2.28, 2.28, .22), bevel=.01)
    L.house((.62, 4.75, .90), .30, -.2, 0, porch=False)
    m = L.cloudmat(2, (.12, .14, .09), (.24, .24, .14))[0]
    q = random.Random(4)
    for i in range(54):
        a, r = q.uniform(0, 2 * PI), .95 * math.sqrt(q.random())
        ball(m, None, (r * math.cos(a), 4.2 + r * math.sin(a), 2.62 + q.uniform(-.08, .42) * (1.2 - r)), q.uniform(.17, .32))
    pg = K.light("POINT", (0, 4.0, 2.3), 0, (1, .68, .24), .3)
    pg.visible_glossy = False
    NB = 12
    BB = [L.bolt(None, (.5 * math.cos(i * 2.4), 4.2 + .5 * math.sin(i * 2.4), 2.55), (.95 * math.cos(i * 2.4 + .4) * (.4 + .6 * ((i * 7) % 5) / 4), 4.2 + .95 * math.sin(i * 2.4 + .4) * (.4 + .6 * ((i * 7) % 5) / 4), .92), 60 + i, .013, glow("l_qb%d" % i, (1, .86, .46), 0), n=9, amp=.16) for i in range(NB)]
    N = 233
    gx = [(-1.05 + 2.1 * ((i * .61803) % 1), 4.2 - 1.05 + 2.1 * ((i * .41421 * 1.7) % 1)) for i in range(N)]
    D = W.Dots(N, (1, .62, .12), 4., "pin")
    Pn = np.array([(x, y, .935) for x, y in gx])
    K.light("AREA", (-2.4, 1, 3.6), 210, (1, .84, .58), 1.2, (0, 4.2, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        n = N * ease(seg(u, .04, .95))
        D.set(Pn, .026 * np.clip(n - np.arange(N), 0, 1) * (1 + 1.2 * np.exp(-np.maximum(0, n - np.arange(N)) * .25)))
        s = 0
        for i in range(NB):
            f = max(0, 1 - (((t * 1.15 + i / NB) % 1) * 9))
            H.power(bpy.data.materials["l_qb%d" % i], 11 * f)
            s = max(s, f)
        pg.data.energy = 160 * s
        dolly(u, (-1.4, .1, 2.2), (.9, .4, 2.0), (0, 4.2, 1.35), (0, 4.2, 1.45), 21, (-.10, .10))
        return {}
    return anim


def s_two(S, T):
    """Ziad shows it with a kitchen clock's hand... he counts on the fingers, gives up, throws both hands up: too many; behind him the crowd counts along."""
    wv = arena()
    z = L.ziad((0, 4.4, -.06), .1)
    K.light("AREA", (-1.4, 1.8, 2.7), 85, (1, .84, .58), .8, (0, 4.4, 1.4)).visible_glossy = False

    def anim(t, lt, u):
        wv(t, .10)
        k = ease(seg(u, .50, .66))
        c = .5 + .5 * math.sin(13 * t)
        a = l3((.36 + .05 * c, -.34, 1.36 + .05 * c), (.55, -.20, 1.78), k)
        b_ = l3((-.24, -.16, .92), (-.55, -.20, 1.78), k)
        zi(T, t, z, (*a, .1, .9), (*b_, .1, .8), 1, yaw=.05, pitch=lerp(.22, -.05, k), brows=lerp(.0, 1., k), blink=lt - 1.)
        dolly(u, (-.35, 1.7, 1.45), (.0, 2.0, 1.52), (.03, 4.4, 1.38), (.0, 4.4, 1.48), 21, (-.05, .04))
        return {}
    return anim


def s_wrote(S, T):
    """And I wrote them all in the register! Burghi opens the book: a paper strip shoots out of it, longer and longer, over the podium, through the stadium; the crowd holds it like a wave."""
    wv = arena()
    podium()
    b = L.burghi()
    R_ = L.Register(None, (.0, 0, 0), .9, 0., tilt=.5)
    n = 90
    a, v = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, 5))
    s = K.mesh("strp", [(0, 0, 0)] * (n * 5), OK.grid(n, 5), K.pbr("l_strp", (.88, .80, .58), .8), None)
    s.modifiers.new("s", "SOLIDIFY").thickness = .004
    tk = W.Dots(300, (.03, .05, .04), 0.02, "tck")
    K.light("AREA", (-1.6, 2.0, 3.0), 95, (1, .84, .58), .8, (0, 5, 1.6)).visible_glossy = False

    def cur(w, t):
        """Point on the strip at 0..1 (numpy)."""
        x = .10 + 3.9 * w * np.cos(.8 * w) - .25 * np.sin(5 * w)
        y = 4.35 + .2 * np.sin(6 * w) + 2.6 * w ** 2
        z = 1.42 + .55 * np.sin(3.3 * w) * (1 - w) + .15 * np.sin(9 * w - 4 * t) * np.minimum(1, 4 * w) + .15 * w
        return np.stack([x, y, z], -1)

    def anim(t, lt, u):
        wv(t, .12, 1.)
        bu(T, t, lt, b, -.12, 4.75, .15, z=.54, look=(.5, -.1), wide=1.2, brow=.8, tilt=.07 * math.sin(4 * t), arms=(1.75, 1.75), blink=lt - 1.1)
        try:
            R_.E.location = (.0, 4.32, 1.38)
        except Exception:
            pass
        k = max(.02, ease(seg(u, .10, .85)))
        P_ = cur(a * k, t) + np.stack([0 * a, 0 * a, .115 * v], -1)
        s.data.vertices.foreach_set("co", P_.reshape(-1).astype("f"))
        s.data.update()
        i = np.arange(300)
        w = (i // 5) / 60 * k
        Q = cur(w, t) + np.stack([(i % 5 - 2) * .010, np.full(300, -.012), (i % 5 - 2) * .008 + .02], -1)
        tk.set(Q, .009)
        dolly(u, (-.35, 2.0, 1.55), (.55, .9, 1.85), (.0, 5, 1.45), (.75, 5.4, 1.40), 21, (-.05, .06))
        return {}
    return anim
