"""FILM 29, scene 9: the spark: one becomes a thousand; nobody can stop it; and then the water runs away.

Lines: 0 Z a very small spark, its name is neutron, hits a raisin... | 1 B the raisin breaks! and new sparks come out! | 2 Z and each spark looks for another raisin | 3 B one... ten... a thousand... Ziad, stop it! | 4 Z there is nobody here to stop it | 5 B we will explode! and I have not paid for the coat! | 6 Z we will not explode; watch what the water does | 7 B it warms... it boils... it runs away! | 8 Z and without water... the fire goes out by itself!"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import cola as CO
    import oklo as U
    import f2807_album as E7
    import grove as GR
    import sea5 as Z5
    import lost as O
    import neigh as G
    import godwit as P
    import island as N
    import store as I
    import taiga as A
    import club as Q
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import radio as D
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Quaternion, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
    mat = R.mat
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(6, 6, "George Cowan, 1976"), (8, 8, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_drop)), dict(t0=w(0) - .3, f=live(s_spark)), dict(t0=w(1) - .3, f=live(s_break)), dict(t0=w(2) - .3, f=live(s_each)), dict(t0=w(3) - .3, f=live(s_thousand)), dict(t0=w(4) - .3, f=live(s_nobody)),
            dict(t0=w(5) - .3, f=live(s_explode)), dict(t0=w(6) - .3, f=live(s_calm)), dict(t0=w(7) - .3, f=live(s_boil)), dict(t0=w(8) - .3, f=live(s_out))]


def inside(n=90, seed=1, k=1., box=((-3.4, 3.4), (1.8, 6.5), (-1.0, 3.6)), clear=None, water=.5):
    """Inside the wet rock: bottle green water between dark crystals, raisins hang in it. Returns list of (empty, material, place)."""
    P.air("nite27", .5 * k, (0, 3, 1.3))
    K.world((.007, .055 * water * 2, .036 * water * 2), 1.)
    q = random.Random(seed)
    m = [K.pbr("o_xt%d" % i, c, .22, coat=.6, bump=.5, bscale=5) for i, c in enumerate(((.10, .12, .07), (.055, .10, .065), (.16, .13, .06)))]
    X_ = []
    for i in range(70):
        p = (q.uniform(-5, 5), q.uniform(3.2, 8.5), q.uniform(-1.6, 4.4))
        s = q.uniform(.25, .75)
        o = K.prim("ico_sphere", "xtl", m[i % 3], None, loc=p, scale=(s, s * .7, s * q.uniform(.7, 1.3)), rot=(q.uniform(0, 3), q.uniform(0, 3), 0), subdivisions=1)
        for f in o.data.polygons:
            f.use_smooth = False
    R_ = []
    for i in range(4000):
        p = tuple(q.uniform(*b_) for b_ in box)
        if clear and (p[0] - clear[0]) ** 2 + (p[2] - clear[2]) ** 2 < clear[3] ** 2:
            continue
        if all(sum((a - b_) ** 2 for a, b_ in zip(p, r[2])) > .30 for r in R_):
            e_, rm = U.raisin(None, .72, p, i)
            R_.append((e_, rm, p))
        if len(R_) >= n:
            break
    K.light("AREA", (-2.2, -.8, 3.4), 150 * k, (1, .82, .48), 1.1, (0, 2.6, 1.2)).visible_glossy = False
    K.light("AREA", (2.8, 0, 1.0), 80 * k, (.40, 1, .66), 1.2, (0, 2.6, 1.2)).visible_glossy = False
    return R_


def s_drop(S, T):
    """One drop falls through the crack in the rock, deeper, deeper; in it our two, small, in a glass ball; then: a very small tick."""
    P.air("nite27", .7, (0, 3, 0))
    q = random.Random(3)
    m = K.pbr("o_slb", (.30, .24, .13), .7, bump=.9, bscale=5, col2=(.17, .12, .06), cscale=2)
    n, h = 60, 160
    a, b_ = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(3, -14, h))
    r = 1.75 + .28 * np.sin(3 * a + .8 * b_) + .16 * np.sin(5 * a - 1.7 * b_) + .10 * np.sin(2.6 * b_)
    K.mesh("crk", np.stack([r * np.cos(a), 2.6 + r * np.sin(a), b_], -1).reshape(-1, 3), U.grid(n, h), m, None)
    D = K.empty("drp", (0, 0, 0))
    K.prim("uv_sphere", "drp", K.pbr("o_dgl", (.45, 1, .68), .02, coat=1., alpha=.20), D, radius=.62, segments=80, ring_count=50)
    b = U.burghi("chef")
    b.parent = D
    z = P.ziad((-.22, 0, -.46), .1)
    z.parent = D
    z.scale = tuple(.46 * s for s in z.scale)
    l = K.light("POINT", (0, 0, 0), 80, (1, .84, .54), .3)
    gl = [(q.uniform(0, 6.28), q.uniform(-13, 1)) for _ in range(26)]
    for a_, z_ in gl:
        r_ = 1.62
        e_, rm = U.raisin(None, .5, (r_ * math.cos(a_), 2.6 + r_ * math.sin(a_), z_), int(10 * a_))
        U.ES(rm, .9)

    def anim(t, lt, u):
        zz = lerp(1.5, -8.5, u ** 1.3)
        D.location, D.rotation_euler = (.10 * math.sin(2 * lt), 3.0, zz), (.05 * math.sin(3 * lt), .10 * math.sin(2.3 * lt), 0)
        D.scale = (1 - .04 * math.sin(6 * lt), 1, 1 + .06 * math.sin(6 * lt))
        zi(T, t, z, (.34, -.30, 1.2, -.7, .3), (-.34, -.30, 1.2, -.7, .3), 0, brows=.8, blink=lt - .8)
        bu(T, t, lt, b, .24, .02, -.1, z=-.50, look=(0, -.6), wide=.9, brow=-.6, arms=(2.2, 2.2), blink=lt - 1.2)
        b.scale = (.42,) * 3
        l.location = (.7, 1.9, zz + .9)
        cam((lerp(.5, -.2, u), lerp(1.35, 1.45, u), zz + lerp(1.3, .30, u)), (0, 3.0, zz - .02), 20, roll=.10 * math.sin(3 * u))
        return {}
    return anim


def s_spark(S, T):
    """A very small spark, its name is neutron, hits a raisin... One jade spark comes slowly through the water toward a great sleepy raisin; Ziad in a glass bell beside, he follows it with a finger."""
    inside(34, 2, clear=(0, 0, 1.3, 1.3))
    r, m = U.raisin(None, 2.0, (.62, 2.35, 1.25), 77)
    Q = U.Sparks(1, .055, seed=3)
    z = P.ziad((-.72, 1.75, .0), .45)
    B_ = CO.Bub(16, .4, .012, .08, 5)

    def anim(t, lt, u):
        k = ease(u) * .92
        x, zz = lerp(-1.6, .28, k), 1.55 + .16 * math.sin(7 * k)
        Q.set([(x, 1.62, zz)], [(.6, 0, .3 * math.cos(7 * k))], 1.)
        B_.set(t, (x, 1.65, zz), 1.)
        U.ES(m, .15)
        r.rotation_euler = (.05 * math.sin(2 * t), .06 * math.sin(1.4 * t), -.35)
        zi(T, t, z, (lerp(.10, .50, k), -.42, 1.28, -.9, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(-.1, .5, k), brows=.6, blink=lt - 1.0)
        cam((lerp(-.75, .15, ease(u)), lerp(-1.0, -.55, u), lerp(1.25, 1.42, u)), (lerp(-.35, .05, u), 2.0, 1.32), 22, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_break(S, T):
    """The raisin breaks! And new sparks come out! Tick: the raisin gets round eyes, swells, falls in two halves of gold, three jade sparks fly off, a warm ring runs through the water. Burghi's hat jumps."""
    inside(30, 3, clear=(0, 0, 1.3, 1.5))
    r, m = U.raisin(None, 2.3, (.45, 2.35, 1.30), 78)
    H_ = [U.raisin(None, 1.5, (.45, 2.35, 1.30), 79 + i) for i in range(2)]
    Q = U.Sparks(4, .055, seed=4)
    b = U.burghi("chef")
    l = K.light("POINT", (.45, 1.75, 1.35), 0, U.AMB, .3)
    rg = K.prim("torus", "rng", K.pbr("o_rng", (1, .7, .3), .4, emit=(1, .55, .12), es=1.2, alpha=.35), None, loc=(.45, 2.4, 1.3), rot=(PI / 2, 0, 0), major_radius=1, minor_radius=.012, major_segments=120)

    def anim(t, lt, u):
        h = seg(u, .16, .22)
        f = seg(u, .30, 1.)
        sw = seg(u, .20, .30)
        r.scale = (2.3 * (1 + .28 * sw) * (f <= 0) + .0001,) * 3
        r.rotation_euler = (0, .10 * math.sin(38 * lt) * sw, -.2)
        U.ES(m, .15 + 1.0 * sw)
        for i, (e_, mm) in enumerate(H_):
            s = (-1) ** i
            e_.scale = (1.5 * (f > 0) + .0001,) * 3
            e_.location = (.45 + s * (.22 + .75 * f ** .6), 2.35, 1.30 + .10 * s * f)
            e_.rotation_euler = (0, s * 3.2 * f ** .6, 0)
            U.ES(mm, 1.0 * math.exp(-2.2 * f) + .2)
        X_, D_, K_ = [(lerp(-.4, .20, h), 1.72, 1.32)], [(1, 0, 0)], [float(h < 1)]
        for a in (.5, 2.2, 3.9):
            d = Vector((math.cos(a), -.25, math.sin(a)))
            X_.append(Vector((.45, 1.95, 1.30)) + d * 2.2 * f)
            D_.append(d)
            K_.append(float(f > 0))
        Q.set(X_, D_, K_)
        l.data.energy = 90 * math.exp(-5 * f) * (f > 0) + 8 * sw
        rg.scale = (max(.001, 2.6 * f),) * 3
        rg.hide_render = f <= 0 or f > .8
        bu(T, t, lt, b, -.62, 1.65, .45, look=(.8, .05), wide=.3 + .7 * (u > .2), brow=.4, tilt=-.12 * math.exp(-4 * f) * (f > 0), arms=(1.0 + 1.2 * (f > 0), 1.3 + 1.0 * (f > 0)), blink=lt - .3)
        cam((lerp(.55, -.10, ease(u)), lerp(-.70, -.95, u), lerp(1.20, 1.38, u)), (lerp(.12, -.02, u), 2.0, 1.28), 22, roll=lerp(.07, -.05, u))
        return {}
    return anim


def chain(R_, seed=1, gens=6, dur=.9, start=0, fan=2):
    """A plan of the chain reaction over the raisins: list of (from, to, t0). Raisin i is hit at H[i] (generations)."""
    q = random.Random(seed)
    left = set(range(len(R_))) - {start}
    H, E_, cur = {start: 0.}, [], [start]
    for g in range(1, gens + 1):
        nx = []
        for a in cur:
            c = sorted(left, key=lambda j: sum((u_ - v) ** 2 for u_, v in zip(R_[a][2], R_[j][2])))[:7]
            q.shuffle(c)
            for j in c[:fan]:
                left.discard(j)
                H[j] = g + q.uniform(-.15, .15)
                E_.append((a, j, H[a], H[j]))
                nx.append(j)
        cur = nx
    return H, E_


def run(R_, H, E_, Q, L_, t, g):
    """Draw the chain at generation time g."""
    n = Q.n
    X_, D_, K_ = np.zeros((n, 3)), np.zeros((n, 3)), np.zeros(n)
    i = 0
    for a, b_, t0, t1 in E_:
        if t0 <= g < t1 and i < n:
            p, r = Vector(R_[a][2]), Vector(R_[b_][2])
            k = (g - t0) / (t1 - t0)
            v = r - p
            X_[i], D_[i], K_[i] = p + v * k + Vector((0, -.10, 0)), v.normalized(), 1.
            i += 1
    Q.set(X_, D_, K_)
    lit = []
    for j, (e_, m, p) in enumerate(R_):
        d = g - H.get(j, 1e9)
        f = math.exp(-1.6 * d) if d >= 0 else 0.
        U.ES(m, .12 + 1.3 * f)
        s = .72 * (1 + .55 * f)
        e_.scale = (s,) * 3
        e_.rotation_euler = (0, .20 * math.sin(2 * t + j) + 6 * f, .2 * math.sin(1.3 * t + j))
        if f > .05:
            lit.append((f, p))
    lit.sort(reverse=True)
    for k, l in enumerate(L_):
        if k < len(lit):
            l.location, l.data.energy = (lit[k][1][0], lit[k][1][1] - .5, lit[k][1][2]), 26 * lit[k][0]
        else:
            l.data.energy = 0


def s_each(S, T):
    """And each spark looks for another raisin. Two sparks, two raisins, four sparks... the camera runs with one of them between dark crystals."""
    R_ = inside(60, 5)
    s0 = min(range(len(R_)), key=lambda j: (R_[j][2][0] + .9) ** 2 + (R_[j][2][1] - 2.2) ** 2 + (R_[j][2][2] - 1.2) ** 2)
    H, E_ = chain(R_, 2, 5, start=s0)
    Q = U.Sparks(60, .036, seed=5)
    L_ = [K.light("POINT", (0, 0, 0), 0, U.AMB, .2) for _ in range(6)]

    def anim(t, lt, u):
        run(R_, H, E_, Q, L_, t, lerp(-.2, 4.2, u))
        cam((lerp(-1.5, .75, ease(u)), lerp(-.35, -.95, u), lerp(1.0, 1.65, u)), (lerp(-.75, .15, ease(u)), 2.6, lerp(1.15, 1.35, u)), 21, roll=lerp(-.12, .08, u))
        return {}
    return anim


def s_thousand(S, T):
    """One... ten... a thousand... Ziad, stop it! Burghi counts on his claws while the whole water behind him goes from dark green to gold; at the end he waves with both arms."""
    R_ = inside(110, 7, clear=(0, 0, 1.1, .75))
    H, E_ = chain(R_, 3, 7, start=0)
    Q = U.Sparks(110, .034, seed=6)
    L_ = [K.light("POINT", (0, 0, 0), 0, U.AMB, .2) for _ in range(10)]
    b = U.burghi("chef")
    gl = K.light("AREA", (0, 4.2, 1.4), 0, (1, .60, .18), 3., (0, 0, 1.2))

    def anim(t, lt, u):
        run(R_, H, E_, Q, L_, t, lerp(-.2, 6.6, u))
        gl.data.energy = 170 * seg(u, .45, 1.)
        k = seg(u, .62, .72)
        s = math.sin(13 * lt) * k
        bu(T, t, lt, b, .0, 1.60, .25 * math.sin(3 * lt) * (1 - k), look=(.6 * math.sin(4 * lt), .2), wide=.2 + .9 * u, brow=lerp(.5, -1, u), tilt=.08 * math.sin(9 * lt) * u, arms=(lerp(1.4, 2.4 + .4 * s, k), lerp(1.4 + .3 * math.sin(6 * lt), 2.4 - .4 * s, k)), blink=lt - .8)
        cam((lerp(-.45, .20, u), lerp(-.75, -1.15, u), 1.25), (.0, 2.0, 1.20), 20, roll=lerp(.05, -.07, u) + .015 * math.sin(30 * lt) * k)
        return {}
    return anim


def s_nobody(S, T):
    """There is nobody here to stop it. Ziad opens his hands; behind him a control desk of an engineer with an empty chair, that turns; its red button has a snail on it."""
    R_ = inside(46, 8, k=1.15, clear=(0, 0, 1.2, 1.1), water=.7)
    for _, m, _ in R_:
        U.ES(m, .75)
    z = P.ziad((-.42, 1.65, 0), .12)
    K.prim("cube", "dsk", mat("o_ds", (.045, .22, .14), .3, coat=.8), None, loc=(.80, 2.35, .50), rot=(-.12, 0, 0), scale=(.42, .22, .50), size=2, bevel=.04)
    K.prim("cylinder", "btn", P.RUST(), None, loc=(.80, 2.25, 1.04), rot=(-.12, 0, 0), radius=.11, depth=.08, vertices=60, bevel=.02)
    ch = K.empty("chr", (.80, 1.70, 0))
    K.prim("cylinder", "chr", O.WOOD(1), ch, loc=(0, 0, .48), radius=.21, depth=.05, vertices=50, bevel=.012)
    K.tube("chr", [(0, 0, 0), (0, 0, .47)], .03, O.BRASS(), ch)
    K.prim("cube", "chr", O.WOOD(1), ch, loc=(0, .20, .78), scale=(.18, .02, .20), size=2, bevel=.02)

    def anim(t, lt, u):
        ch.rotation_euler.z = 1.4 * lt
        k = ease(seg(u, .15, .40))
        zi(T, t, z, (lerp(.30, .50, k), lerp(-.20, -.30, k), lerp(.95, 1.22, k), -.3, 1.0), (lerp(-.30, -.50, k), lerp(-.20, -.30, k), lerp(.95, 1.22, k), -.3, 1.0), 1, yaw=.10, tilt=.05 * k, brows=.8, blink=lt - .9)
        cam((lerp(.45, -.05, u), lerp(-.85, -.60, u), 1.38), (.12, 1.8, 1.22), 21, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_explode(S, T):
    """We will explode! And I have not paid for the coat! Burghi in his inspector's coat again, under a tiny umbrella, eyes shut, all of the water behind him bright gold."""
    R_ = inside(60, 9, clear=(0, 0, 1.1, .8), water=.9)
    b = U.burghi("sleuth")
    gl = K.light("AREA", (0, 4.2, 1.4), 200, (1, .56, .15), 3., (0, 0, 1.2))
    cp = K.empty("cap", (0, 0, 0))
    V.lathe("cap", [(.42, 0), (.40, .06), (.30, .17), (.15, .24), (0, .26), (0, .245), (.14, .225), (.29, .155), (.39, .05)], G.SAFF(), cp, n=48)
    K.tube("cap", [(0, 0, .30), (0, 0, -.62)], .012, O.WOOD(1), cp)

    def anim(t, lt, u):
        for j, (e_, m, p) in enumerate(R_):
            f = .5 + .5 * math.sin(9 * t + 1.9 * j)
            U.ES(m, .3 + .9 * f)
            e_.location = Vector(p) + Vector((.02 * math.sin(40 * t + j), 0, .02 * math.cos(37 * t + j)))
        gl.data.energy = 170 + 90 * math.sin(12 * t)
        s = .012 * math.sin(45 * lt)
        cp.location, cp.rotation_euler = (.30 + s, 1.25, 1.82), (0, .12 + .5 * s, 0)
        bu(T, t, lt, b, s, 1.60, .10, look=(.2, .3), wide=.2 + .8 * (u > .5), brow=-1, tilt=.4 * s, arms=(1.0, 2.0), blink=(lt - .35) if u < .45 else 9)
        cam((lerp(.35, -.25, u) + s, lerp(-.95, -.65, u), lerp(1.10, 1.32, u)), (.05, 1.7, 1.28), 21, roll=lerp(.05, -.06, u) + s)
        return {}
    return anim


def s_calm(S, T):
    """We will not explode. Watch what the water does. Ziad lays a finger on his lips, points up: between the raisins the first round bubbles."""
    R_ = inside(46, 10, clear=(-.3, 0, 1.3, .8), water=.9)
    z = P.ziad((-.30, 1.60, 0), .10)
    B_ = [CO.Bub(18, 2.4, .040, 1.2, i + 1) for i in range(4)]
    gl = K.light("AREA", (0, 4.2, 1.4), 150, (1, .56, .15), 3., (0, 0, 1.2))

    def anim(t, lt, u):
        for j, (e_, m, p) in enumerate(R_):
            U.ES(m, .7 + .25 * math.sin(6 * t + 1.9 * j))
        for i, b_ in enumerate(B_):
            b_.set(t, (-1.4 + .95 * i, 2.5, -.2), seg(u, .25 + .1 * i, .6 + .1 * i))
        k = ease(seg(u, .35, .58))
        zi(T, t, z, (lerp(.08, .46, k), lerp(-.26, -.20, k), lerp(1.42, 1.56, k), -1.1, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.0, .35, k), pitch=-.12 * k, brows=.3, blink=lt - .8)
        cam((lerp(-.45, .10, u), lerp(-.55, -.45, u), 1.42), (lerp(-.15, .08, u), 1.8, lerp(1.35, 1.48, u)), 22, roll=lerp(-.04, .03, u))
        return {}
    return anim


def s_boil(S, T):
    """It warms... it boils... it runs away! The water stands in the rock like in a glass, with a surface; it trembles, bubbles, sinks, sinks, turned into gold steam that flees up the cracks with small legs."""
    E7.rock(3.6, .5, (0, 2.6, 1.3))
    R_ = []
    q = random.Random(3)
    for i in range(400):
        p = (q.uniform(-1.7, 1.7), q.uniform(2.6, 3.1), q.uniform(.25, 1.65))
        if all(sum((a - b_) ** 2 for a, b_ in zip(p, r[2])) > .085 for r in R_):
            e_, m = U.raisin(None, .62, p, i)
            R_.append((e_, m, p))
    n = 90
    x = np.linspace(-2.3, 2.3, n)
    wt = K.pbr("o_wtb", (.03, .40, .25), .03, coat=1., alpha=.34)
    o = K.mesh("wtr", np.zeros((n * 3, 3)), U.grid(n, 3), wt, None)
    Q_ = np.random.default_rng(6).random((700, 4))
    B_ = W.Dots(260, (.62, 1, .72), .6, "bbl")
    S_ = W.Dots(440, (.92, .72, .36), .4, "stm")
    b = U.burghi("chef")
    U.lamplight(.65, (0, 2.2, 1.2))
    l = K.light("POINT", (0, 2.0, .9), 40, U.AMB, .5)

    def anim(t, lt, u):
        k = seg(u, .30, .92)
        top = lerp(1.95, .12, k ** 1.4)
        w_ = .010 + .035 * seg(u, .15, .5)
        s = top + w_ * np.sin(9 * x + 7 * t) + .6 * w_ * np.sin(17 * x - 11 * t)
        o.data.vertices.foreach_set("co", np.concatenate([np.column_stack([x, 0 * x + 2.42, 0 * x]), np.column_stack([x, 0 * x + 2.42, s]), np.column_stack([x, 0 * x + 3.4, s])]).astype(np.float32).ravel())
        o.data.update()
        for j, (e_, m, p) in enumerate(R_):
            wet = p[2] < top
            U.ES(m, (.8 + .25 * math.sin(7 * t + j)) if wet else .2)
        a = (Q_[:260, 0] + .7 * t) % 1
        B_.set(np.column_stack([-2.1 + 4.2 * Q_[:260, 1], 2.40 + .5 * Q_[:260, 2], a * top]), .034 * (.3 + Q_[:260, 3]) * seg(u, .1, .4) * (a < .97))
        c = (Q_[260:, 0] + .55 * t) % 1
        S_.set(np.column_stack([-2.0 + 4.0 * Q_[260:, 1] + .14 * np.sin(7 * c + 9 * Q_[260:, 2]), 2.35 + .5 * Q_[260:, 2], top + (3.4 - top) * c]), .030 * (.3 + Q_[260:, 3]) * seg(u, .3, .5) * np.sin(PI * np.minimum(1, c * 1.1)))
        l.data.energy = 60 * (1 - .7 * k)
        bu(T, t, lt, b, -.72, 1.55, .55, look=(.7, lerp(.1, .8, k)), wide=.3 + .6 * k, brow=lerp(-.7, .6, u), tilt=lerp(.05, -.12, k), arms=(1.0, 1.3 + 1.1 * k), blink=lt - .9)
        cam((lerp(.75, .0, ease(u)), lerp(-.95, -1.25, u), lerp(1.0, 1.40, u)), (lerp(.05, -.05, u), 2.2, lerp(1.05, 1.22, u)), 20, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_out(S, T):
    """And without water... the fire goes out by itself! Dry rock; raisin after raisin closes its eyes; the last spark flies past Ziad, finds nothing, waves, and is gone in the dark."""
    E7.rock(3.2, .45, (0, 2.6, 1.3))
    q = random.Random(5)
    R_ = []
    for i in range(300):
        p = (q.uniform(-1.8, 1.9), q.uniform(2.35, 2.9), q.uniform(.1, 1.9))
        if abs(p[0] + .45) < .36:
            continue
        if all(sum((a - b_) ** 2 for a, b_ in zip(p, r[2])) > .10 for r in R_):
            e_, m = U.raisin(None, .62, p, i)
            R_.append((e_, m, p, q.uniform(.15, .75)))
    z = P.ziad((-.45, 1.70, 0), .10)
    Q = U.Sparks(1, .05, seed=9)
    l = K.light("POINT", (.4, 1.6, 1.0), 40, U.AMB, .5)
    U.lamplight(.42, (0, 1.8, 1.3))

    def anim(t, lt, u):
        for e_, m, p, d in R_:
            U.ES(m, .85 * (1 - seg(u, d, d + .12)))
        l.data.energy = 44 * (1 - seg(u, .15, .85)) + 1.5
        k = seg(u, .40, 1.)
        x, zz = lerp(-1.5, 2.4, k), 1.62 + .10 * math.sin(9 * k)
        Q.set([(x, 1.18, zz)], [(1, 0, 0)], 1. if k > 0 else 0.)
        zi(T, t, z, (lerp(.30, .44, u), -.30, lerp(1.0, 1.16, u), -.5, .6), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(-.35, .55, seg(u, .42, .85)), pitch=-.04, brows=.4, blink=lt - 1.2)
        cam((lerp(-.65, .20, ease(u)), lerp(-.75, -.40, u), 1.40), (lerp(-.15, .08, u), 1.9, 1.32), 21, roll=lerp(-.05, .03, u))
        return {}
    return anim
