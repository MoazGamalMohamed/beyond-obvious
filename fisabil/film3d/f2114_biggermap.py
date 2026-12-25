"""FILM 21, scene 14: a bigger map.

Lines: 0 B a letter has come! Another person wants my employee! | 1 Z and who is this person? | 2 B the scientists of space! But he is afraid of high places! | 3 Z they did not take HIM. They wrote his rules in a computer (a great dome opens) | 4 Z and they gave it thirty seven thousand galaxies... instead of the oats! | 5 B galaxies for breakfast! |
6 Z so it drew the threads that tie them together, threads the eye does not see | 7 B and were they really there? | 8 Z the scientists searched with the Hubble telescope, and found hydrogen gas in them! | 9 B Ziad... this map looks like my office! | 10 Z and it looks like something else. Do you remember the forest? | 11 B from a wet leaf in a forest... to the map of the universe! |
12 Z try everything, then make what is useful bigger. A rule that is good for us too
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import slime as Y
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
SOURCES = [(3, 4, "NASA"), (6, 6, "NASA"), (8, 8, "NASA")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_letter)), dict(t0=w(1) - .3, f=live(s_who)), dict(t0=w(2) - .3, f=live(s_high)), dict(t0=w(3) - .3, f=live(s_rules)), dict(t0=e(3) + .15, f=live(s_dome)), dict(t0=w(4) - .3, f=live(s_oats)), dict(t0=w(5) - .3, f=live(s_breakfast)),
            dict(t0=w(6) - .3, f=live(s_threads)), dict(t0=w(7) - .3, f=live(s_really)), dict(t0=w(8) - .3, f=live(s_hubble)), dict(t0=w(9) - .3, f=live(s_office)), dict(t0=w(10) - .3, f=live(s_forest)), dict(t0=w(11) - .3, f=live(s_from)), dict(t0=w(12) - .3, f=live(s_rule))]


Y.SKYS["cosmos"] = ((.006, .012, .014), [(0, (.001, .006, .007)), (.35, (.003, .016, .018)), (.60, (.010, .020, .014)), (1, (.001, .003, .004))], (6, -5, 8), .7, (1, .82, .52))
A.SKY.update(Y.SKYS)


def cosmic(n=70, seed=5, box=(6., 4.5, 3.4)):
    """The knots and threads of the great web: points, pairs."""
    q = np.random.default_rng(seed)
    P = [q.uniform(-1, 1, 3) * box]
    while len(P) < n:
        p = q.uniform(-1, 1, 3) * box
        if min(np.linalg.norm(p - a) for a in P) > .95:
            P.append(p)
    P = np.array(P)
    D_ = np.linalg.norm(P[:, None] - P[None], axis=-1)
    E, inn = set(), {0}
    while len(inn) < n:                                                               # the shortest tree, then a few rings
        i, j = min(((i, j) for i in inn for j in range(n) if j not in inn), key=lambda e: D_[e])
        E.add((min(i, j), max(i, j)))
        inn.add(j)
    for i in range(n):
        for j in np.argsort(D_[i])[1:3]:
            if q.random() < .55:
                E.add((min(i, int(j)), max(i, int(j))))
    return P, np.array(sorted(E))


class Cosmos:
    """Galaxies like lamps along invisible threads. gal(k) lights them from the middle outwards; web(k) lets the golden threads grow; gas(k) a green breath of hydrogen along them."""

    def __init__(self, loc=(0, 7, 3.2), s=1., seed=5, n=70, per=26, r=.030, box=(6., 4.5, 3.4), gas=False, spiral=10):
        P, E = cosmic(n, seed, box)
        P = P * s
        self.E = K.empty("cos", loc)
        q = np.random.default_rng(seed + 1)
        a, b = P[E[:, 0]], P[E[:, 1]]
        i = q.integers(0, len(E), len(E) * per)
        f = q.random(len(i))
        nn = q.normal(size=(len(i), 3)) * .075 * s
        G = a[i] * (1 - f)[:, None] + b[i] * f[:, None] + nn
        C_ = np.repeat(P, 9, 0) + q.normal(size=(n * 9, 3)) * .13 * s
        self.P, self.G = P, np.vstack([G, C_])
        self.rg = r * s * q.uniform(.35, 1.1, len(self.G)) ** 1.6
        self.dg = np.linalg.norm(self.G, axis=1)
        m = len(self.G) // 2
        self.D = [W.Dots(m, (1, .66, .28), 2.6, "ga1", self.E), W.Dots(len(self.G) - m, (.66, .95, .72), 1.8, "ga2", self.E)]
        self.m = m
        self.T = []
        for (u, v) in E:
            p, z = Vector(P[u]), Vector(P[v])
            w = q.normal(size=3) * .10 * s
            c = (p + z) / 2 + Vector(w)
            o = K.tube("cw", [p, p.lerp(c, .55), c, c.lerp(z, .45), z], .024 * s, K.pbr("y_cw", (.80, .40, .02), .3, coat=.6, emit=(1, .46, .04), es=.55), self.E, [1.7, .8, .6, .8, 1.7])
            self.T.append((o, min(p.length, z.length), max(p.length, z.length)))
        self.g = None
        if gas:
            i = q.integers(0, len(E), 2600)
            f = q.random(2600)
            self.gp = a[i] * (1 - f)[:, None] + b[i] * f[:, None] + q.normal(size=(2600, 3)) * .11 * s
            self.g = W.Dots(2600, (.20, 1, .55), 1.5, "gas", self.E)
            self.gr = .013 * s * q.uniform(.4, 1.2, 2600)
        self.SP = []
        for _ in range(spiral):
            j = int(q.integers(0, n))
            O = K.empty("sp", tuple(P[j] + q.normal(size=3) * .22 * s), self.E)
            O.rotation_euler = tuple(q.uniform(0, 6.28, 3))
            galaxy(O, .20 * s * q.uniform(.7, 1.3), int(q.integers(0, 99)))
            self.SP.append((O, float(O.location.length)))
        self.mx = self.dg.max()

    def gal(self, k, t=0.):
        r = self.rg * np.clip((k * 1.15 * self.mx - self.dg) * 2.5, 0, 1) * (1 + .15 * np.sin(t * 3 + self.dg * 40)) + 1e-6
        self.D[0].set(self.G[:self.m], r[:self.m])
        self.D[1].set(self.G[self.m:], r[self.m:])
        for O, d in self.SP:
            O.scale = (max(1e-3, min(1, (k * 1.15 * self.mx - d) * 2)),) * 3
            O.rotation_euler.z += .01

    def web(self, k):
        for o, a, b in self.T:
            f = seg(k * 1.1 * self.mx, a, b + .4)
            o.hide_render = f <= 0
            o.data.bevel_factor_end = max(.001, f)

    def gas(self, k, t=0.):
        d = np.linalg.norm(self.gp, axis=1)
        self.g.set(self.gp + .02 * np.sin(t * 2 + self.gp[:, ::-1] * 5), self.gr * np.clip((k * 1.15 * self.mx - d) * 2, 0, 1) + 1e-6)


def galaxy(par, r, seed=1, n=170):
    """A small spiral of lights, one mesh."""
    q = np.random.default_rng(seed)
    a = q.random(n) ** .7
    arm = q.integers(0, 2, n) * PI
    th = arm + a * 5.2 + q.normal(size=n) * .22
    P = np.column_stack([a * r * np.cos(th), a * r * np.sin(th), q.normal(size=n) * r * .035])
    D_ = W.Dots(n, (1, .74, .36), 2.6, "gx%d" % (seed % 3), par)
    D_.set(P, r * .034 * q.uniform(.5, 1.2, n))
    K.prim("uv_sphere", "gx", Y.AMB(), par, scale=(r * .15, r * .15, r * .10), segments=26, ring_count=16)
    return D_


class Dome:
    """An observatory from inside: a dark green dome with brass ribs, its slit opens to the sky: open(k); a big brass telescope."""

    def __init__(self, R_=6., k=1., scope=True, tgt=(0, 1, 1.2), y0=1.5):
        A.air("cosmos", 1.)
        self.R = R_
        K.prim("cylinder", "fl", mat("y_obf", (.10, .050, .022), .4, bump=.3, bscale=9, col2=(.07, .032, .014), cscale=4), None, loc=(0, y0, -.03), radius=R_, depth=.06, vertices=120)
        E = K.empty("dm", (0, y0, .9))
        m = mat("y_dome", (.014, .085, .058), .45, bump=.2, bscale=6)
        n, j = 96, 22
        wd = .17
        v, f = [], []
        for a in range(n + 1):
            for b in range(j + 1):
                th, ph = 2 * PI * a / n, (PI / 2) * b / j
                v.append((R_ * math.cos(ph) * math.sin(th), R_ * math.cos(ph) * math.cos(th), R_ * math.sin(ph)))
        for a in range(n):
            for b in range(j):
                c = [a * (j + 1) + b, (a + 1) * (j + 1) + b, (a + 1) * (j + 1) + b + 1, a * (j + 1) + b + 1]
                x, y, z = np.mean([v[i] for i in c], 0)
                if y > -.6 and abs(x) < wd * R_ and z > .10 * R_:
                    continue
                f.append(tuple(c))
        K.mesh("dm", v, f, m, E)
        w_ = [(R_ * math.sin(2 * PI * a / n), R_ * math.cos(2 * PI * a / n), z) for a in range(n + 1) for z in (-.95, .02)]
        K.mesh("dm", w_, [(2 * a, 2 * a + 2, 2 * a + 3, 2 * a + 1) for a in range(n)], Y.WALN(), E)
        g = Y.GOLD()
        for a in range(16):
            th = 2 * PI * (a + .5) / 16
            if abs(math.sin(th)) < .25 and math.cos(th) > 0:
                continue
            K.tube("rb", [((R_ - .05) * math.cos(p) * math.sin(th), (R_ - .05) * math.cos(p) * math.cos(th), (R_ - .05) * math.sin(p)) for p in np.linspace(0, PI / 2 * .97, 7)], .045, g, E)
        K.prim("torus", "rb", g, E, major_radius=R_ - .06, minor_radius=.07, major_segments=140)
        self.SL = []
        for sd in (-1, 1):
            H = K.empty("sl", (0, 0, 0), E)
            v = [((R_ - .10) * math.sin(x), (R_ - .10) * math.cos(x) * math.cos(p), (R_ - .10) * math.cos(x) * math.sin(p)) for p in np.linspace(.05, PI / 2 + .12, 24) for x in np.linspace(0, sd * .19, 6)]
            K.mesh("sl", v, [(i * 6 + c, i * 6 + c + 1, (i + 1) * 6 + c + 1, (i + 1) * 6 + c) for i in range(23) for c in range(5)], m, H)
            for x in (0, .19):
                K.tube("sl", [((R_ - .13) * math.sin(sd * x), (R_ - .13) * math.cos(x) * math.cos(p), (R_ - .13) * math.cos(x) * math.sin(p)) for p in np.linspace(.05, PI / 2 + .12, 8)], .040, g, H)
            self.SL.append((H, sd))
        if scope:
            T_ = self.T = K.empty("sc", (1.7, 3.1, 1.75))
            T_.rotation_euler = (-.72, 0, .22)
            K.prim("cylinder", "sc", g, T_, loc=(0, 0, .6), radius=.40, depth=3.2, vertices=90, bevel=.03)
            for z, r in ((2.15, .46), (1.2, .43), (.1, .43), (-.95, .43)):
                K.prim("torus", "sc", Y.GREEN(), T_, loc=(0, 0, z), major_radius=r, minor_radius=.045, major_segments=90)
            K.prim("cylinder", "sc", Y.INK(), T_, loc=(0, 0, -1.2), radius=.12, depth=.6, vertices=50)
            K.prim("cylinder", "sc", Y.WALN(), None, loc=(1.7, 3.2, .75), radius=.24, depth=1.5, vertices=60, bevel=.03)
        for x, y in ((-3.4, 3.4), (3.8, 1.4), (-4.2, .4)):
            K.prim("uv_sphere", "la", Y.AMB(), None, loc=(x, y, 1.7), radius=.10, segments=26, ring_count=16)
            K.light("POINT", (x * .95, y * .95, 1.8), 95 * k, (1, .70, .34), .12)
        A.key(1.15 * k, tgt)

    def open(self, k):
        for H, sd in self.SL:
            H.rotation_euler.y = sd * .36 * k


def star(par, r, m, loc=(0, 0, 0)):
    v = [(rr * math.sin(i * PI / 5), 0, rr * math.cos(i * PI / 5)) for i, rr in ((i, r if i % 2 == 0 else r * .45) for i in range(10))]
    o = K.mesh("str", v, [tuple(range(10))], m, par, smooth=False, loc=loc)
    o.modifiers.new("s", "SOLIDIFY").thickness = .014
    return o


def s_letter(S, T):
    """A letter has come! Through the window of the office flies a paper plane, a loop round the lamp, onto the nose... into Burghi's claw; he unfolds it: a golden star as a seal."""
    Y.office(1., map_=True, window=True, clock=None, tgt=(0, .6, 1.2))
    b = Y.burghi()
    PL = K.empty("pl", (0, 0, 0))
    v = [(0, -.24, 0), (.14, .16, .03), (.02, .16, 0), (0, .16, -.06), (-.02, .16, 0), (-.14, .16, .03)]
    K.mesh("pl", v, [(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 5)], Y.PAPER(), PL, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .004
    LT = K.empty("lt", (0, 0, 0))
    K.mesh("lt", [(-.15 + .30 * i / 8, .02 * math.sin(i * .8), -.19 + .38 * j / 8) for i in range(9) for j in range(9)], [(i * 9 + j, (i + 1) * 9 + j, (i + 1) * 9 + j + 1, i * 9 + j + 1) for i in range(8) for j in range(8)], Y.PAPER(), LT).modifiers.new("s", "SOLIDIFY").thickness = .004
    star(LT, .062, Y.GOLD(), (0, .05, -.02))
    S_ = Y.Path([(2.6, 2.6, 1.9), (1.6, 1.5, 2.1), (.7, .4, 2.0), (-.5, .2, 1.7), (-.9, 1.2, 1.9), (.1, 1.5, 2.3), (.5, .7, 1.75)])

    def anim(t, lt, u):
        k = seg(u, .0, .46)
        bpy.context.view_layer.update()
        p, d = Vector(S_(k)), Vector(S_(k, 1))
        PL.location = p
        PL.rotation_euler = d.to_track_quat("-Y", "Z").to_euler()
        PL.hide_render = u > .47
        for o in PL.children:
            o.hide_render = u > .47
        s = math.sin(lt * 5)
        g = ease(seg(u, .36, .47))
        x = lerp(clamp(p.x * .8), .0, g)
        bu(T, t, lt, b, .05, 1.10, .10 * s, z=.28, look=(x, lerp(.3, -.25, seg(u, .5, .6))), wide=lerp(.9, .5, g), brow=1, tilt=.08 * s, arms=(lerp(.8, 1.2, seg(u, .5, .6)), lerp(1.2, 1.75, g)), blink=lt - 2.4)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        o_ = ease(seg(u, .47, .58))
        LT.location, LT.rotation_euler, LT.scale = h + Vector((-.06, -.08, .10)), (.05, .08 * s, .1 + (1 - o_) * 2), (max(.001, o_),) * 3
        cam((lerp(-1.0, .6, ease(u)), lerp(-1.5, -1.0, u), lerp(1.35, 1.6, u)), (.05, .9, lerp(1.32, 1.36, u)), 24, roll=lerp(-.06, .06, u))
        return {}
    return anim


def clamp(x):
    return max(-1., min(1., x))


def s_who(S, T):
    """And who is this person? Ziad pushes his head under Burghi's arm over the back of the letter: it is thin, and through the paper a drawn star shines."""
    Y.office(1., map_=True, window=False, clock=None, desk=False, tgt=(0, .6, 1.3))
    b = Y.burghi()
    z = Y.ziad((0, 0, 0), 0)
    LT = K.empty("lt", (0, 0, 0))
    K.prim("cube", "lt", K.pbr("y_lpp", (.86, .74, .52), .9, emit=(1, .72, .38), es=.10), LT, scale=(.22, .003, .28), size=2, bevel=.002)
    star(LT, .10, Y.GOLD(), (0, -.012, .04))
    for i in range(4):
        K.prim("cube", "lt", mat("y_ln", (.42, .27, .12), .9), LT, loc=(0, -.005, -.12 - .035 * i), scale=(.15 - .02 * (i % 2), .001, .004), size=2)

    def anim(t, lt, u):
        g = math.sin(lt * 3)
        LT.location, LT.rotation_euler = (-.14, .42, 1.16 + .01 * g), (-.08, .05 * g, .05)
        bu(T, t, lt, b, -.66, .98, .45, z=.30, look=(.6, -.3), wide=.4, brow=.6, tilt=.10, arms=(.7, 1.35), blink=lt - .8)
        k = ease(seg(u, .05, .35))
        z.location, z.rotation_euler = (lerp(.95, .48, k), .98, 0), (0, 0, -.30)
        zi(T, t, z, (.28, -.26, 1.04 + .02 * g, .1, .2), (lerp(-.26, -.38, k), lerp(-.26, -.46, k), lerp(1.04, 1.10, k), .2, .7), 1, yaw=-.35, pitch=.12, brows=.8, blink=lt - 1.1)
        cam((lerp(.8, -.35, ease(u)), lerp(-1.4, -1.15, u), lerp(1.35, 1.5, u)), (-.06, .75, lerp(1.32, 1.34, u)), 25, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_high(S, T):
    """The scientists of space! But he is afraid of high places! In the great dome the drop clings with both arms round the end of the brass telescope high above; Burghi runs to and fro under him with an open umbrella."""
    DM = Dome()
    DM.open(0)
    b = Y.burghi()
    tip = DM.T.matrix_basis @ Vector((0, -.10, 2.35))
    B = Y.Blob(tuple(tip), None, True, 5, 2)
    B.E.rotation_euler = (-.30, 0, .22)
    UM = K.empty("um", (0, 0, 0))
    V.lathe("um", [(.62, .0), (.60, -.07), (.45, -.19), (.22, -.27), (0, -.30)], Y.RUST(), UM, n=8)
    K.tube("um", [(0, 0, -.30), (0, 0, .2), (0, 0, .55)], .012, Y.WALN(), UM)

    def anim(t, lt, u):
        q = math.sin(lt * 30) * .008
        s = math.sin(lt * 3.6)
        B.E.location = tip + Vector((q, 0, 0))
        B.set(t, .30, .34 + .02 * math.sin(lt * 7), (.05 * s, 0), ((-.34, -.10, -.14 + q), (.34, -.10, -.14 - q)), .16, pw=3.)
        bu(T, t, lt, b, tip.x - .25 + .55 * s, 1.85, .4 * math.cos(lt * 3.6), z=.03 * abs(math.sin(lt * 9)), look=(.3, .9), wide=1, brow=1, nod=-.30, tilt=.10 * s, arms=(2.1, 2.1), shake=.4, blink=lt - 2.2)
        bpy.context.view_layer.update()
        c = (bpy.data.objects["b_hand.1"].matrix_world.translation + bpy.data.objects["b_hand.-1"].matrix_world.translation) / 2
        UM.location, UM.rotation_euler = c + Vector((0, -.30, .30)), (.1, .12 * s, lt)
        cam((lerp(-1.7, .3, ease(u)), lerp(-2.2, -1.9, u), lerp(.55, 1.1, u)), (tip.x - .35, 2.4, lerp(1.70, 1.85, u)), 21, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_rules(S, T):
    """They did not take HIM. They wrote his rules in a computer. A brass and walnut machine with a big round green screen; on it a net of light grows from dots, branch by branch; Ziad turns a knob; the drop, relieved, watches its double from a chair."""
    DM = Dome(scope=False)
    DM.open(0)
    E = K.empty("cp", (.45, 2.2, 0))
    Y.boxes("cp", [(0, 0, .95, .85, .40, .95), (0, -.50, .72, .85, .22, .04)], Y.WALN(), E, 0, 1, .03)
    K.prim("cylinder", "cp", Y.INK(), E, loc=(0, -.40, 1.32), rot=(PI / 2, 0, 0), radius=.47, depth=.03, vertices=100)
    K.prim("torus", "cp", Y.GOLD(), E, loc=(0, -.42, 1.32), rot=(PI / 2, 0, 0), major_radius=.48, minor_radius=.045, major_segments=100)
    m = K.pbr("y_scr", (.10, 1, .45), .4, emit=(.10, 1, .42), es=1.5)
    q = np.random.default_rng(4)
    P = []
    while len(P) < 46:
        p = q.uniform(-.40, .40, 2)
        if np.hypot(*p) < .40 and (not P or min(np.hypot(*(p - a)) for a in P) > .072):
            P.append(p)
    P = np.array(P)
    D_ = np.linalg.norm(P[:, None] - P[None], axis=-1)
    inn, ED = [int(np.argmin(np.hypot(*P.T)))], []
    while len(inn) < 46:
        i, j = min(((i, j) for i in inn for j in range(46) if j not in inn), key=lambda e: D_[e])
        ED.append((i, j))
        inn.append(j)
    LN = [K.tube("sc", [(P[a][0], -.425, 1.32 + P[a][1]), ((P[a][0] + P[b_][0]) / 2, -.425, 1.32 + (P[a][1] + P[b_][1]) / 2), (P[b_][0], -.425, 1.32 + P[b_][1])], .0050, m, E) for a, b_ in ED]
    DT = W.Dots(46, (.45, 1, .62), 2.4, "sd", E)
    KB = []
    for i in range(5):
        o = K.empty("kn", (-.5 + .25 * i, -.60, .78), E)
        K.prim("cylinder", "cp", Y.GOLD(), o, radius=.045, depth=.05, vertices=40, bevel=.01)
        K.prim("cube", "cp", Y.INK(), o, loc=(0, .025, .027), scale=(.005, .018, .003), size=2)
        KB.append(o)
    K.light("POINT", (.45, 1.35, 1.35), 20, (.30, 1, .55), .2)
    z = Y.ziad((0, 0, 0), 0)
    B = Y.Blob((1.45, 1.05, .52), None, True, 5, 2)
    K.prim("cylinder", "ch", Y.RUST(), None, loc=(1.45, 1.05, .47), radius=.28, depth=.09, vertices=60, bevel=.03)
    K.prim("cylinder", "ch", Y.WALN(), None, loc=(1.45, 1.05, .22), radius=.04, depth=.44, vertices=30)

    def anim(t, lt, u):
        k = seg(u, .10, .95) * len(LN)
        for i, o in enumerate(LN):
            f = min(1, max(0, k - i))
            o.hide_render = f <= 0
            o.data.bevel_factor_end = max(.001, f)
        n = np.array([inn.index(i) for i in range(46)])
        DT.set(np.column_stack([P[:, 0], np.full(46, -.43), 1.32 + P[:, 1]]), .008 + .006 * (n < k + 1))
        g = math.sin(lt * 3)
        KB[0].rotation_euler.z = lt * 1.4
        z.location, z.rotation_euler = (-.42, 1.55, 0), (0, 0, .75)
        i_ = Matrix.Rotation(-.75, 4, "Z") @ Matrix.Translation((.42, -1.55, 0))
        h = i_ @ Vector((-.06, 1.55, .87))
        zi(T, t, z, (h.x, h.y, h.z, -.1, .9), (-.32, -.30, 1.10 + .03 * g, .2, .0), 1, yaw=.10 - .5 * seg(u, .55, .7), pitch=.08, brows=.6, blink=lt - 1.8)
        B.set(t, .23, .36 + .02 * g, (-.05, .06), ((-.24, .04, .46 + .04 * g), (.26, -.06, .28)), .12, pw=3.)
        cam((lerp(-1.0, .75, ease(u)), lerp(-1.6, -1.1, u), lerp(1.45, 1.35, u)), (lerp(.25, .42, u), 1.7, lerp(1.15, 1.20, u)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_dome(S, T):
    """A great dome opens. From the floor straight up: the two halves of the slit glide apart, starlight falls in, and behind it galaxies by the hundred."""
    DM = Dome()
    CO = Cosmos((0, 15, 9.), 1.5, r=.034)
    CO.web(0)
    LL = K.light("SPOT", (0, 7.0, 6.5), 0, (.70, 1, .84), .4)
    LL.data.spot_size = .9
    LL.rotation_euler = (Vector((0, 1.6, 0)) - Vector((0, 7., 6.5))).to_track_quat("-Z", "Y").to_euler()
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi()

    def anim(t, lt, u):
        k = ease(seg(u, .05, .85))
        DM.open(k)
        CO.gal(1.1, t)
        LL.data.energy = 1500 * k
        g = math.sin(lt * 2)
        z.location, z.rotation_euler = (-.55, 2.5, 0), (0, 0, PI - .2)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.30, -.24, 1.05 + .02 * g, .1, .2), 1, yaw=0, pitch=-.30, brows=.8, blink=9)
        bu(T, t, lt, b, .35, 2.55, PI + .2, z=.03, look=(0, .8), wide=1, nod=-.35, arms=(1.2 + .6 * k, 1.2 + .6 * k), blink=9)
        cam((lerp(.6, -.2, u), lerp(-2.3, -1.6, u), lerp(.55, .75, u)), (0, 3.2, lerp(2.0, 2.7, ease(u))), lerp(16, 17, u), roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_oats(S, T):
    """They gave it thirty seven thousand galaxies, instead of the oats! Ziad throws a handful of flakes up into the slit: they rise, turn, and each one opens into a small shining spiral; the sky behind him fills from the middle."""
    A.air("cosmos", 1.)
    CO = Cosmos((0, 8.5, 3.6), 1.25, r=.032)
    CO.web(0)
    A.ground((40, 40), 10, .015, 3, Y.AGAR())
    z = Y.ziad((0, 0, 0), 0)
    q = random.Random(4)
    FL = []
    for i in range(16):
        E = K.empty("fk", (0, 0, 0))
        o = Y.oat(E, (0, 0, 0), .075, i)
        G = K.empty("gx", (0, 0, 0), E)
        galaxy(G, q.uniform(.15, .26), i)
        FL.append((E, o, G, q.uniform(-1.7, 1.7), q.uniform(-.2, 2.6), q.uniform(1.5, 3.3), q.uniform(0, .12), q.uniform(0, 6)))
    A.key(1.35, (0, .4, 1.2))

    def anim(t, lt, u):
        t0 = .16
        k = ease(seg(u, .05, t0 + .05))
        g = math.sin(lt * 2.4)
        z.location, z.rotation_euler = (-.10, .45, 0), (0, 0, .10)
        dn = ease(seg(u, .60, .75))
        zi(T, t, z, (lerp(.16, .46, k), lerp(-.42, -.18, k), lerp(lerp(.95, 1.72, k), 1.30, dn), lerp(.6, -1.0, k), lerp(.8, -.4, k)), (lerp(-.16, -.46, k), lerp(-.42, -.18, k), lerp(lerp(.95, 1.72, k), 1.30, dn), lerp(.6, -1.0, k), lerp(.8, -.4, k)), 1, yaw=.2 * g, pitch=lerp(.10, -.22, k), brows=.9, blink=lt - 2.6)
        for E, o, G, x, y, zz, d, a in FL:
            f = 1 - (1 - seg(u, t0 + d * .4, t0 + .42 + d)) ** 2.4
            E.location = (lerp(-.1 + .1 * x, x, f), lerp(.10, y, f), lerp(1.45, zz, f) + .05 * math.sin(lt * 2 + a))
            m = ease(seg(f, .45, .9))
            o.scale = (.075 * (1 - m) + 1e-4,) * 3
            G.scale = (m + 1e-4,) * 3
            E.rotation_euler = (a + 4 * (1 - f) + .3 * lt * m * .3, a * 2 + 3 * (1 - f), a + lt * .9)
            on = u > t0 - .02
            o.hide_render = not on or m > .98
        CO.gal(seg(u, .30, .95), t)
        cam((lerp(1.0, -.7, ease(u)), lerp(-2.5, -2.9, u), lerp(1.0, 1.2, u)), (0, 1.0, lerp(1.35, 1.75, ease(u))), lerp(23, 20, u), roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_breakfast(S, T):
    """Galaxies for breakfast! Burghi at a small round table under the stars with a bib, before him a bowl of milk in which spirals turn; he lifts one on his spoon, it hums, he blows on it."""
    A.air("cosmos", 1.)
    A.ground((40, 40), 10, .015, 3, Y.AGAR())
    CO = Cosmos((0, 8.5, 3.0), 1.25, r=.032)
    CO.web(0)
    K.prim("cylinder", "tb", Y.WALN(), None, loc=(0, .35, .72), radius=.62, depth=.05, vertices=90, bevel=.015)
    K.prim("cylinder", "tb", Y.GREEN(), None, loc=(0, .35, .36), radius=.05, depth=.70, vertices=30)
    V.lathe("bw", [(0, 0), (.12, 0), (.16, .02), (.30, .16), (.32, .20), (.30, .20), (.27, .15), (0, .03)], Y.RUST(), None, n=90).location = (.02, .28, .745)
    K.prim("cylinder", "bw", K.pbr("y_mlk", (.70, .62, .46), .15, coat=.6), None, loc=(.02, .28, .905), radius=.285, depth=.01, vertices=80)
    q = random.Random(3)
    GX = []
    for i in range(8):
        E = K.empty("gx", (.02 + .19 * math.cos(i * .8) * (i > 0), .28 + .17 * math.sin(i * .8) * (i > 0), .925))
        galaxy(E, q.uniform(.055, .085), i, 110)
        GX.append(E)
    SG = K.empty("sg", (0, 0, 0))
    galaxy(SG, .10, 21)
    SP = K.empty("sp", (0, 0, 0))
    V.lathe("sp", [(0, -.03), (.05, -.02), (.080, .010), (.075, .012), (.046, -.012), (0, -.02)], Y.STEEL(), SP, n=50, sy=.75)
    K.tube("sp", [(.07, 0, .005), (.17, 0, .03), (.32, 0, .05)], .009, Y.STEEL(), SP)
    b = Y.burghi()
    BB = K.mesh("bb", [(-.15, 0, .10), (.15, 0, .10), (.19, -.06, -.10), (0, -.09, -.24), (-.19, -.06, -.10)], [(0, 1, 2, 3, 4)], A.CREAM(), bpy.data.objects["b_body"], smooth=False)
    BB.location = (0, -.30, .10)
    BB.modifiers.new("s", "SOLIDIFY").thickness = .010
    A.key(1.35, (0, .5, 1.2))

    def anim(t, lt, u):
        CO.gal(1.1, t)
        for i, E in enumerate(GX):
            E.rotation_euler = (.15, .1 * math.sin(lt + i), lt * (1.2 if i % 2 else -.9) + i)
        k = ease(seg(u, .10, .45))
        s = math.sin(lt * 4)
        bu(T, t, lt, b, .0, .98, .06 * s, z=.22, look=(.35 * k, lerp(-.7, -.15, k)), wide=.6, brow=.9, nod=.08 * (1 - k), tilt=.09 * s, arms=(.9, lerp(1.0, 1.65, k)), blink=lt - 1.3)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        c = h + Vector((-.24, -.16, -.02))
        SP.location, SP.rotation_euler = c, (0, 0, .35)
        SG.location, SG.rotation_euler = c + Vector((0, 0, .055)), (.45, .1 * s, lt * 2.2)
        cam((lerp(-.9, .6, ease(u)), lerp(-1.6, -1.25, u), lerp(1.5, 1.6, u)), (.02, .65, lerp(1.18, 1.26, u)), 24, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_threads(S, T):
    """It drew the threads that tie them together, threads the eye does not see. We fly through the galaxies: golden threads shoot from knot to knot past us, branch, meet; from far away it is one great web."""
    A.air("cosmos", 1.)
    CO = Cosmos((0, 0, 0), 1.5, n=80, per=30, r=.026, spiral=16)

    def anim(t, lt, u):
        CO.gal(1.2, t)
        CO.web(lerp(.05, 1.1, seg(u, .02, .82) ** 1.2))
        k = ease(u)
        a = lerp(.9, -.35, k)
        R_ = lerp(3.4, 17.5, k ** 1.3)
        cam((R_ * math.sin(a), -R_ * math.cos(a), lerp(.6, 3.2, k)), (0, 0, 0), lerp(20, 25, k), roll=lerp(-.25, .08, u))
        return {}
    return anim


def s_really(S, T):
    """And were they really there? Burghi floats among the galaxies with a butterfly net; he wants to pluck a golden thread; his claw goes through it as through a dream; he looks at us with raised brows."""
    A.air("cosmos", 1.)
    CO = Cosmos((0, 6.0, 1.2), 1.25, r=.030, spiral=8)
    b = Y.burghi()
    TH = K.tube("th", [(-2.6, .9, .5), (-1.0, .7, 1.1), (.3, .55, 1.42), (1.4, .8, 1.9), (2.8, 1.2, 2.2)], .022, K.pbr("y_cw", (.80, .40, .02), .3, coat=.6, emit=(1, .46, .04), es=.55))
    NT = K.empty("nt", (0, 0, 0))
    K.prim("cylinder", "nt", Y.WALN(), NT, loc=(0, 0, .45), radius=.014, depth=1.1, vertices=20)
    K.prim("torus", "nt", Y.GOLD(), NT, loc=(.0, 0, 1.18), rot=(PI / 2, 0, 0), major_radius=.19, minor_radius=.012, major_segments=50)
    for i in range(9):
        x = -.16 + .04 * i
        h = math.sqrt(max(0, .19 ** 2 - x * x))
        K.tube("nt", [(x, 0, 1.18 + h), (x * .8, .22, 1.16), (x, 0, 1.18 - h)], .003, A.CREAM(), NT)
    A.key(1.35, (0, .4, 1.2))

    def anim(t, lt, u):
        CO.gal(1.2, t)
        CO.web(1.1)
        s = math.sin(lt * 1.7)
        k = math.sin(lt * 5) * (.12 < u < .55)
        e = ease(seg(u, .55, .66))
        bu(T, t, lt, b, -.15, .55 + .1, lerp(.35, .0, e) + .05 * s, z=.10 + .07 * s, look=(lerp(.7, 0, e), lerp(.1, -.02, e)), wide=lerp(.3, .8, e), brow=lerp(-.4, 1, e), tilt=.16 * s, arms=(.9, 1.75 + .22 * k), blink=lt - 1.4)
        b.rotation_euler.x = .08 * s
        bpy.context.view_layer.update()
        NT.location, NT.rotation_euler = bpy.data.objects["b_hand.-1"].matrix_world.translation, (0, -.45 + .1 * s, 0)
        cam((lerp(1.1, -.6, ease(u)), lerp(-2.2, -1.9, u), lerp(.9, 1.35, u)), (.0, .6, lerp(1.02, 1.12, u)), 22, roll=lerp(.10, -.08, u))
        return {}
    return anim


def hubble(E):
    """The space telescope: a silver tube with an open lid and two golden wings."""
    st = K.pbr("y_hst", (.62, .60, .54), .28, metal=.9)
    K.prim("cylinder", "hb", st, E, loc=(0, 0, .55), radius=.36, depth=1.7, vertices=80, bevel=.02)
    K.prim("cylinder", "hb", st, E, loc=(0, 0, -.65), radius=.48, depth=.85, vertices=80, bevel=.03)
    for z in (-.95, -.35, .1, .55, 1.0, 1.36):
        K.prim("torus", "hb", Y.GOLD(), E, loc=(0, 0, z), major_radius=.365 if z > -.2 else .487, minor_radius=.014, major_segments=80)
    K.prim("cylinder", "hb", Y.INK(), E, loc=(0, 0, 1.405), radius=.33, depth=.01, vertices=70)
    H = K.empty("lid", (0, .37, 1.40), E)
    H.rotation_euler.x = -1.0
    K.prim("cylinder", "hb", st, H, loc=(0, -.36, 0), radius=.36, depth=.03, vertices=80, bevel=.008)
    m = K.pbr("y_pan", (.42, .22, .03), .25, coat=.8, metal=.5)
    for s_ in (-1, 1):
        K.prim("cylinder", "hb", st, E, loc=(s_ * .62, 0, .15), rot=(0, PI / 2, 0), radius=.025, depth=.6, vertices=20)
        for i in range(5):
            for j in range(2):
                K.prim("cube", "hb", m, E, loc=(s_ * (1.06 + .33 * j), 0, -.55 + .35 * i), scale=(.155, .010, .165), size=2, bevel=.004)
    for s_ in (-1, 1):
        K.tube("hb", [(0, s_ * .45, -.2), (0, s_ * .85, -.2), (0, s_ * 1.0, -.2)], .014, st, E)
        V.lathe("hb", [(0, .0), (.10, .015), (.17, .06), (.165, .065), (.09, .025), (0, .01)], Y.GOLD(), E, n=40).location = (0, s_ * 1.02, -.2)


def s_hubble(S, T):
    """The scientists searched with the Hubble telescope and found hydrogen gas in them! The silver telescope turns slowly into the picture; where it looks, the golden threads begin to breathe green, thread after thread, up to the edge."""
    A.air("cosmos", 1.2)
    CO = Cosmos((0, 9.0, 1.4), 1.6, n=70, per=20, r=.022, gas=True, spiral=8)
    H = K.empty("hb", (-1.1, .6, .6))
    hubble(H)
    A.key(1.5, (-.6, .6, .8))
    l = K.light("AREA", (2.4, -2.4, 2.4), 160, (1, .80, .50), 1.4, (-.8, .6, .8))
    l.visible_glossy = True

    def anim(t, lt, u):
        CO.gal(1.2, t)
        CO.web(1.1)
        CO.gas(ease(seg(u, .30, .92)), t)
        k = ease(seg(u, 0, .45))
        H.location = (lerp(-2.6, -.95, k), lerp(-.2, .6, k), lerp(.2, .55, k) + .05 * math.sin(lt * .8))
        H.rotation_euler = (lerp(-.5, -1.05, k), lerp(.5, .28, k), lerp(-.7, -.38, k) + .04 * math.sin(lt * .7))
        cam((lerp(1.0, .35, ease(u)), lerp(-4.2, -5.0, u), lerp(.8, 1.3, u)), (lerp(-.35, .15, u), 1.5, lerp(.75, 1.0, u)), 21, roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_office(S, T):
    """This map looks like my office! Burghi holds his framed knot of red wool up against the sky: thread for thread it lies on the shining web; he swells with pride."""
    A.air("cosmos", 1.)
    A.ground((40, 40), 10, .015, 3, Y.AGAR())
    CO = Cosmos((0, 8.0, 3.0), 1.3, r=.030)
    b = Y.burghi()
    E = K.empty("fr", (0, 0, 0))
    A.frame([(-.62, 0, -.44), (.62, 0, -.44), (.62, 0, .44), (-.62, 0, .44), (-.62, 0, -.44)], .030, Y.GOLD(), E)
    q = random.Random(5)
    P = [(q.uniform(-.56, .56), 0, q.uniform(-.38, .38)) for _ in range(26)]
    for i in range(34):
        a, c, d = (Vector(q.choice(P)) for _ in range(3))
        K.tube("wo", [a, a.lerp(c, .5) + Vector((q.uniform(-.1, .1), q.uniform(-.02, .02), q.uniform(-.1, .1))), c, c.lerp(d, .5) + Vector((q.uniform(-.1, .1), q.uniform(-.02, .02), q.uniform(-.1, .1))), d], .0065, Y.WOOL(), E)
    for p in P:
        K.prim("uv_sphere", "wo", Y.GOLD(), E, loc=p, radius=.016, segments=16, ring_count=10)
    A.key(1.35, (0, .5, 1.3))

    def anim(t, lt, u):
        CO.gal(1.2, t)
        CO.web(1.1)
        k = ease(seg(u, .06, .42))
        s = math.sin(lt * 3)
        bu(T, t, lt, b, -.62, .75, .30, z=.05, look=(lerp(-.3, .7, k), lerp(-.1, .35, k)), wide=.7, brow=1, tilt=.08 * s, nod=-.06 * k, arms=(lerp(1.0, 1.6, k), lerp(1.0, 2.05, k)), blink=lt - 1.9)
        E.location = (lerp(.15, .42, k), .62, lerp(.90, 1.62, k) + .015 * s)
        E.rotation_euler = (0, .05 * s, lerp(.3, .05, k))
        cam((lerp(-1.1, .5, ease(u)), lerp(-2.4, -2.1, u), lerp(1.0, 1.35, u)), (.0, .7, lerp(1.10, 1.32, u)), 22, roll=lerp(-.06, .06, u))
        return {}
    return anim


def woods(k=1., lv=520):
    """The forest floor at night, trunks round it."""
    A.air("wood21", k)
    A.ground((50, 50), 12, .05, 3, mat("y_so", (.050, .040, .018), .95, bump=.8, bscale=18))
    Y.leaves(lv, ((-3.5, 3.5), (-1.0, 5)), .01, 9)
    q = random.Random(8)
    for i in range(14):
        x, y = q.choice((-1, 1)) * q.uniform(1.6, 6), q.uniform(3.4, 9)
        K.prim("cylinder", "tr", mat("y_bk", (.075, .050, .022), .95, bump=1., bscale=9), None, loc=(x, y, 3), rot=(q.uniform(-.05, .05), q.uniform(-.05, .05), 0), radius=q.uniform(.16, .34), depth=6.4, vertices=34)


def leafnet(loc, s=1., par=None):
    """A great wet leaf with a yellow net on it."""
    E = K.empty("ln", loc, par)
    E.scale = (s,) * 3
    a = np.linspace(0, 2 * PI, 90, endpoint=False)
    r = 1 + .13 * np.cos(5 * a) + .03 * np.cos(17 * a)
    v = [(0, 0, 0)] + [(1.0 * R_ * math.cos(b_), .8 * R_ * math.sin(b_), .05 * math.cos(2 * b_)) for R_, b_ in zip(r, a)]
    o = K.mesh("ln", v, [(0, 1 + k, 1 + (k + 1) % 90) for k in range(90)], K.pbr("y_wl", (.42, .13, .02), .18, coat=.8), E)
    o.modifiers.new("s", "SOLIDIFY").thickness = .03
    q = random.Random(2)
    TB = []

    def grow(p, b_, L_, rr, dep, d):
        P = [p]
        for _ in range(3):
            b_ += q.uniform(-.2, .2)
            P.append((P[-1][0] + L_ / 3 * math.cos(b_), P[-1][1] + L_ / 3 * math.sin(b_) * .8))
        TB.append((K.tube("fa", [(x, y, .05) for x, y in P], rr, Y.SLIME(), E, [1.15, 1.0, .9, .8]), d))
        if dep:
            for s_ in (-1, 1):
                grow(P[-1], b_ + s_ * q.uniform(.28, .5), L_ * .74, rr * .7, dep - 1, d + 1)
    for i in range(7):
        grow((0, 0), i * 2 * PI / 7, .32, .036, 3, 0)
    return E, TB


def s_forest(S, T):
    """It looks like something else. Do you remember the forest? Back under the dark trees: Ziad lifts a big wet leaf like a page of a book; on it, small and golden, the same web; a drop falls and rings."""
    woods(1.1)
    z = Y.ziad((0, 0, 0), 0)
    LF, TB = leafnet((0, 0, 0), .40)
    LL = K.light("POINT", (0, 0, 0), 24, (1, .74, .36), .10)
    A.key(1.3, (0, .7, 1.1))

    def anim(t, lt, u):
        g = math.sin(lt * 2.2)
        k = ease(seg(u, .10, .45))
        z.location, z.rotation_euler = (-.05, .95, 0), (0, 0, .08)
        c = Vector((.02, .42, lerp(.82, 1.12, k) + .01 * g))
        LF.location, LF.rotation_euler = c, (lerp(.35, 1.05, k), .04 * g, .06)
        LL.location = c + Vector((.25, -.45, .35))
        h = c - Vector((-.05, .95, 0))
        zi(T, t, z, (h.x + .34, h.y + .05, h.z - .10, .0, .8), (h.x - .34, h.y + .05, h.z - .10, .0, .8), 1, yaw=.12 * math.sin(lt * .9), pitch=lerp(.24, .08, seg(u, .5, .7)), brows=.7, blink=lt - 2.1)
        for o, d in TB:
            o.data.bevel_factor_end = max(.001, seg(u, .12 + .08 * d, .28 + .08 * d))
        cam((lerp(-.9, .30, ease(u)), lerp(-1.3, -.95, u), lerp(1.2, 1.45, u)), (.0, .62, lerp(1.12, 1.22, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_from(S, T):
    """From a wet leaf in a forest to the map of the universe! We begin close above the leaf on the ground with its golden net; the camera swings up along Burghi who stretches both arms; between the black trees stands the other net, as big as the sky."""
    woods(1.0, 420)
    CO = Cosmos((0, 16., 9.0), 2.0, r=.032, spiral=12)
    LF, TB = leafnet((.15, -.15, .10), .55)
    LF.rotation_euler = (.12, 0, .3)
    b = Y.burghi()
    K.light("POINT", (.5, -.7, 1.0), 26, (1, .74, .36), .10)
    A.key(1.3, (0, .7, 1.))

    def anim(t, lt, u):
        CO.gal(1.2, t)
        CO.web(1.1)
        k = ease(seg(u, .18, .80))
        s = math.sin(lt * 3)
        bu(T, t, lt, b, -.45, 1.25, lerp(.1, .25, k), z=.03, look=(lerp(.4, .5, k), lerp(-.8, .7, k)), wide=.9, brow=1, nod=lerp(.15, -.25, k), tilt=.07 * s, arms=(lerp(.9, 2.2, k), lerp(1.2, 2.2, k) + .06 * s), blink=lt - 2.6)
        cam((lerp(.35, -.15, k), lerp(-1.5, -3.1, k), lerp(1.65, .85, k)), (lerp(.12, .0, k), lerp(-.10, 1.6, k), lerp(.10, 1.95, k)), lerp(24, 18, k), roll=lerp(-.12, .05, u))
        return {}
    return anim


def s_rule(S, T):
    """Try everything, then make what is useful bigger. A rule that is good for us too. Ziad and the drop sit side by side on the rim of the open dome... on a hill under the web of light; many small paths of light run down the hill, most go out, one grows broad up to his feet."""
    A.air("cosmos", 1.1)
    CO = Cosmos((0, 15., 6.5), 1.9, r=.030, spiral=10)
    v, n = [], 90
    for i in range(n):
        for j in range(n):
            x, y = -9 + 18 * i / (n - 1), -3 + 13 * j / (n - 1)
            v.append((x, y, hill(x, y)))
    K.mesh("hl", v, [(i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1)], mat("y_hil", (.016, .070, .040), .95, bump=.8, bscale=16, col2=(.03, .09, .04), cscale=3), None)
    z = Y.ziad((0, 0, 0), 0)
    B = Y.Blob((.62, 1.55, hill(.62, 1.55)), None, True, 5, 2)
    q = random.Random(6)
    PA = []
    for i in range(9):
        a = -1.15 + .29 * i
        P = [(-.1 + .15 * math.sin(a), 1.25)]
        for _ in range(5):
            a += q.uniform(-.25, .25)
            P.append((P[-1][0] + .62 * math.sin(a), P[-1][1] - .62 * math.cos(a) * .8))
        PA.append(K.tube("pa", [(x, y, hill(x, y) + .02) for x, y in P], .03, K.pbr("y_cw", (.80, .40, .02), .3, coat=.6, emit=(1, .46, .04), es=.55)))
    A.key(1.3, (0, 1.4, 1.2))

    def anim(t, lt, u):
        CO.gal(1.2, t)
        CO.web(1.1)
        g = math.sin(lt * 1.9)
        k = ease(seg(u, .06, .34))
        d = seg(u, .38, .62)
        for i, o in enumerate(PA):
            best = i == 4
            o.data.bevel_factor_end = max(.001, k)
            o.data.bevel_depth = .022 * (1 + 1.9 * d) if best else .022 * max(0, 1 - d * 1.25 - .02 * (i % 3)) + 1e-5
        z.location, z.rotation_euler = (-.22, 1.62, hill(-.22, 1.62)), (0, 0, .10)
        h = ease(seg(u, .60, .74))
        zi(T, t, z, (lerp(.36, .54, h), lerp(-.32, -.10, h), lerp(1.05, .74, h) + .02 * g, lerp(.2, .1, h), lerp(-.1, .4, h)), (lerp(-.38, -.10, h), lerp(-.34, -.30, h), lerp(1.12, 1.16, h) + .03 * g, .1, lerp(-.2, .9, h)), 1, yaw=.12 * g, pitch=lerp(.14, .0, h), brows=.6, blink=lt - 2.4)
        B.set(t, .24, .40 + .015 * g, (-.05 * h, 0), ((-.27, -.06, .34 + .16 * h), (.27, -.06, .30 + .03 * g)), .11, pw=3.)
        cam((lerp(.9, -.35, ease(u)), lerp(-3.2, -2.5, u), lerp(1.5, 1.35, u)), (.10, 1.6, lerp(1.35, 1.62, u)), 20, roll=lerp(-.05, .04, u))
        return {}
    return anim


def hill(x, y):
    return .55 * math.exp(-((x / 3.2) ** 2 + ((y - 1.6) / 2.2) ** 2)) + .04 * math.sin(x * 1.3 + y)
