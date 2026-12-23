"""FILM 15, scene 14: who plants whom?

Lines: 0 B I have understood! the ants own this fungus! | 1 Z or does the fungus own the ants? | 2 B do not tire my head, Ziad! | 3 Z 27 million years ago many forests dried out | 4 Z and so the ants carried this fungus with them into a dry land | 5 Z and there the fungus forgot how to live alone | 6 B and do the ants live without this fungus? |
7 Z no; each of the two needs the other | 8 B then there is no boss here... but two partners! | 9 Z and we have planted only for about twelve thousand years | 10 B and we thought we were the first to plant! | 11 Z farmers came before us... the tallest as big as a broad bean!
"""
import math
import random

try:
    import ants as A
    import bpy
    import cast as C
    import club as Q
    import grove as G
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 8, "Smithsonian 2024"), (7, 5, "Smithsonian 2024"), (9, 6, "National Geographic")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_leash)), dict(t0=w(1) - .3, f=live(s_flip)), dict(t0=w(2) - .3, f=live(s_head)), dict(t0=w(3) - .3, f=live(s_dry)), dict(t0=w(4) - .3, f=live(s_carry)), dict(t0=w(5) - .3, f=live(s_forgot)), dict(t0=w(6) - .3, f=live(s_without)),
            dict(t0=w(7) - .3, f=live(s_tandem)), dict(t0=w(8) - .3, f=live(s_chairs)), dict(t0=w(9) - .3, f=live(s_dial)), dict(t0=w(10) - .3, f=live(s_podium)), dict(t0=w(11) - .3, f=live(s_bean))]


class Ball:
    """The fungus as a person: a white tufted ball with two eyes. set(t, x, y, z, r, look, sad)."""

    def __init__(self, r=.5, seed=5):
        self.E = E = K.empty("fun", (0, 0, 0))
        self.r = r
        if "fgs" not in bpy.data.materials:
            A.Garden([(0, 0, -60, .2)], 5, 4, 0, .10)
        m, pm = bpy.data.materials["fgs"], bpy.data.materials["prl"]
        q = random.Random(seed)
        self.B = K.empty("fub", (0, 0, 0), E)
        L.blob(self.B, (0, 0, 0), r * .92, m, seed, .45, .16, 5)
        for i in range(46):
            h = 1 - 2 * (i + .5) / 46
            a = i * 2.4
            s = math.sqrt(1 - h * h)
            p = (s * math.cos(a), s * math.sin(a), h)
            if p[1] < -.62 and -.35 < p[2] < .55:
                continue
            L.blob(self.B, tuple(c * r * .86 for c in p), r * q.uniform(.17, .28), m, 10 + i, .6, .2, 3)
            if i % 4 == 0:
                for k in range(4):
                    K.prim("uv_sphere", "prl", pm, self.B, loc=tuple(c * r * 1.08 + r * q.uniform(-.09, .09) for c in p), radius=r * .070, segments=22, ring_count=14)
        self.P, self.LD = [], []
        for s in (-1, 1):
            e = K.empty("fue", (s * r * .30, -r * .86, r * .22), self.B)
            K.prim("uv_sphere", "few", R.mat("few", (.95, .90, .72), .2, coat=.8), e, scale=(r * .20, r * .13, r * .23), segments=30, ring_count=20)
            p = K.prim("uv_sphere", "fep", Q.BLACK(), e, loc=(0, -r * .10, 0), scale=(r * .095, r * .05, r * .11), segments=24, ring_count=16)
            g = K.prim("uv_sphere", "feg", K.pbr("feg", (1, 1, .9), .1, emit=(1, 1, .85), es=1.), p, loc=(-.35, -.85, .40), radius=.22, segments=12, ring_count=8)
            b = K.tube("feb", [(-r * .20, -r * .10, r * .30), (0, -r * .13, r * .34), (r * .20, -r * .10, r * .30)], r * .035, Q.BLACK(), e)
            self.P.append(p)
            self.LD.append((e, b, s))

    def put(self, x, y, z, rot=0.):
        self.E.location, self.E.rotation_euler = (x, y, z + self.r * .88), (0, 0, rot)

    def set(self, t, look=(0, 0), sad=0., blink=9., sq=0.):
        k = 1 - .9 * math.exp(-((blink) / .07) ** 2)
        self.B.scale = (1 + .06 * sad + .5 * sq, 1 + .06 * sad + .5 * sq, 1 - .22 * sad - sq + .02 * math.sin(t * 3))
        for p, (e, b, s) in zip(self.P, self.LD):
            p.location = (look[0] * self.r * .085, -self.r * .10, look[1] * self.r * .09)
            e.scale = (1, 1, k * (1 - .25 * sad))
            b.rotation_euler = (0, s * .5 * sad, 0)


def rope(name, P, r=.018, m=None):
    return K.tube(name, [tuple(p) for p in P], r, m or R.mat("rop", (.10, .40, .06), .6), None)


def leash(n=16):
    """A leash out of n little links. Returns set(a, b, sag)."""
    m = R.mat("rop", (.10, .42, .06), .5, coat=.4)
    O = [K.prim("uv_sphere", "lsh", m, None, scale=(.035, .024, .024), segments=16, ring_count=10) for _ in range(n)]

    def set_(a, b, sag=.2):
        for i, o in enumerate(O):
            f = i / (n - 1)
            o.location = a.lerp(b, f) - Vector((0, 0, sag * 4 * f * (1 - f)))
            o.rotation_euler = (b - a).to_track_quat("X", "Z").to_euler()
            o.scale = ((b - a).length / n * .62, .022, .022)
    return set_


def collar(par, r, loc=(0, 0, 0), rot=(0, 0, 0)):
    K.tube("col", [(r * math.cos(a), r * math.sin(a), 0) for a in np.linspace(0, 2 * PI, 36)], .030, R.mat("clr", (.62, .06, .015), .4, coat=.6), K.empty("col", loc, par)).parent.rotation_euler = rot


def s_leash(S, T):
    """The ants own this fungus! A proud ant takes her white ball for a walk on a green leash, like a lady with her poodle; the ball hops behind; Burghi points: there you see it."""
    fh, GD, tick = A.garden([(-3.6, 3.6, 0, 1.6), (3.6, 3.8, 0, 1.7), (0, 5.8, 0, 2.2)], seed=111)
    a = A.Ant(1.1)
    F = Ball(.36)
    ls = leash()
    b = A.burghi()

    def anim(t, lt, u):
        tick(t)
        x = lerp(-.9, 1.9, u)
        a.put(x, -.65, fh(x, -.6), 0)
        a.set(t, 1.0, pitch=-.22, lid=.35, brow=.4, blink=lt - 1.4)
        h = abs(math.sin(lt * 7))
        xb = x - 1.55
        F.put(xb, -.75, fh(xb, -.7) + .20 * h, .55)
        F.set(t, (.4, .2), 0, lt - .9, .10 * (1 - h) ** 4)
        bpy.context.view_layer.update()
        ls(a.H.matrix_world @ Vector((.28, 0, -.08)), F.E.matrix_world @ Vector((.10, 0, .10)), .16)
        bu(T, t, lt, b, .25, .75, .1 + .35 * (u - .5), z=fh(.2, .7) + .02, look=(.6 * (u - .3), -.5), wide=.5, brow=.9, nod=.06, arms=(2.0 + .4 * math.sin(lt * 5), 1.3), blink=lt - 1.1)
        A.jiggle(t, 1.)
        cam((lerp(-1.2, .8, ease(u)), lerp(-4.2, -3.8, u), lerp(1.2, 1.5, u)), (lerp(-.1, .35, u), 0, .98), 27, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_flip(S, T):
    """Or does the fungus own the ants? The same walk from the other side: now the ball is big, looks down its cheeks and holds the leash; six little ants run in front of it like a team of sledge dogs."""
    fh, GD, tick = A.garden([(-3.6, 3.6, 0, 1.6), (3.6, 3.8, 0, 1.7), (0, 5.8, 0, 2.2)], seed=112)
    F = Ball(.92, 7)
    a0 = A.Ant(.55)
    AN = [a0] + [A.clone(a0) for _ in range(5)]
    LS = [leash(18) for _ in range(6)]

    def anim(t, lt, u):
        tick(t)
        x = lerp(2.6, .55, u)
        h = abs(math.sin(lt * 4.4))
        F.put(x, .15, fh(x, .1) + .07 * h, -.35)
        F.set(t, (-.6, -.5), 0, lt - 1.2, .05 * (1 - h) ** 3)
        for p, (e, b, s) in zip(F.P, F.LD):
            b.rotation_euler = (0, -s * .25, 0)
        bpy.context.view_layer.update()
        o = F.E.matrix_world @ Vector((-.62, -.55, -.10))
        for i, (a, l) in enumerate(zip(AN, LS)):
            xa, ya = x - 1.75 - .72 * (i // 2), -.75 + .62 * (i % 2) + .08 * (i // 2)
            a.put(xa, ya, fh(xa, ya), PI + .03 * math.sin(lt * 5 + i))
            a.set(t * 1.3 + i * .2, 1.7, jaw=.3, wide=.3, brow=.2, blink=(lt + i * .5) % 2.3)
            bpy.context.view_layer.update()
            l(o, a.B.matrix_world @ Vector((.05, 0, .13)), .10)
        cam((lerp(1.3, -.9, ease(u)), lerp(-4.4, -4.0, u), lerp(1.0, 1.5, u)), (lerp(.35, -.35, u), 0, .95), 27, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_head(S, T):
    """Do not tire my head! Steam shoots from under his cap, both spoons spin, over his head an ant and a ball chase each other round and round."""
    fh, GD, tick = A.garden(seed=113)
    b = A.burghi()
    H = bpy.data.objects["b_head"]
    a = A.Ant(.36)
    F = Ball(.15, 3)
    n = 140
    D = W.Dots(n, (.92, .88, .70), .5, "stm")
    q = np.random.default_rng(3)
    j0 = np.column_stack([q.uniform(0, 1, n), q.normal(0, 1, n), q.normal(0, 1, n), np.where(np.arange(n) % 2, 1, -1)])
    SF = {s: bpy.data.objects["sfeel.%d" % s] for s in (-1, 1)}

    def anim(t, lt, u):
        tick(t)
        bu(T, t, lt, b, 0, -.35, .12 * math.sin(lt * 7), z=fh(0, -.3) + .02, look=(.75 * math.cos(lt * 6), .6 * math.sin(lt * 6)), wide=1., brow=-1., tilt=.12 * math.sin(lt * 6), arms=(2.75, 2.75), blink=9)
        A.jiggle(t, 1.5)
        for s, e in SF.items():
            e.rotation_euler = (0, 0, s * lt * 14)
        an = lt * 6
        for o, w in ((a, an), (F, an + PI)):
            x, y, z = .62 * math.cos(w), -.35 + .50 * math.sin(w), fh(0, 0) + 1.86 + .05 * math.sin(2 * w)
            o.put(x, y, z, w + PI / 2 if o is a else 0)
        a.set(t * 2, 2., wide=.6, blink=9)
        F.set(t, (0, 0), 0, 9)
        bpy.context.view_layer.update()
        M = H.matrix_world
        f = (j0[:, 0] + lt * 1.3) % 1
        P = np.column_stack([j0[:, 3] * (.36 + .75 * f) + .10 * f * j0[:, 1], .10 * f * j0[:, 2], .12 + .28 * f + .10 * f * j0[:, 1]])
        D.set(np.array([tuple(M @ Vector(p)) for p in P]), .028 * np.sin(PI * f) + 1e-5)
        cam((lerp(-.8, .7, ease(u)), lerp(-3.2, -2.8, u), lerp(1.5, 1.7, u)), (0, 0, 1.42), 28, roll=.08 * math.sin(lt * 3))
        return {}
    return anim


def s_dry(S, T):
    """27 million years ago many forests dried out. A sun as big as a house; from right to left a hot wind goes through the wood: crown after crown turns from green to gold to bare twigs, leaves storm past the lens."""
    K.world((.46, .34, .13), .75)
    K.light("SUN", (0, 0, 9), 3.2, (1, .78, .42), .04).rotation_euler = (.85, .1, -.7)
    K.prim("uv_sphere", "sud", K.pbr("sud", (1, .60, .08), .5, emit=(1, .60, .07), es=3.2), None, loc=(5.5, 30, 6.5), radius=3.0, segments=60, ring_count=36).visible_shadow = False
    K.prim("plane", "hzn", K.pbr("hzn", (.80, .50, .10), 1., emit=(.95, .56, .10), es=.42), None, loc=(0, 42, 6), rot=(PI / 2, 0, 0), size=120)
    H = lambda x, y: .35 * K.fbm(x * .18, y * .18, 3, 4)
    n, m = 140, 110
    v = [(lerp(-16, 16, i / (n - 1)), lerp(-6, 32, j / (m - 1))) for j in range(m) for i in range(n)]
    gm = R.mat("grd", (.42, .25, .06), .95, bump=1., bscale=3, col2=(.62, .40, .12), cscale=1.)
    K.mesh("grd", [(x, y, H(x, y)) for x, y in v], [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], gm)
    q = random.Random(4)
    bk = R.mat("brk", (.26, .13, .045), .9, bump=1., bscale=12)
    TR = []
    for i in range(24):
        x, y = -8.5 + 17 * ((i * .618) % 1), 1.0 + 15 * i / 24
        if abs(x) < 1.0 and y < 4:
            x += 2.2
        h = q.uniform(2.6, 4.0)
        K.tube("trk", [(x, y, H(x, y) - .1), (x + q.uniform(-.2, .2), y, h * .5), (x + q.uniform(-.3, .3), y, h)], .16, bk, None, [1.7, 1.1, .5])
        for k in range(6):
            a = k * 1.05 + q.random()
            K.tube("trk", [(x, y, h * (.55 + .06 * k)), (x + .7 * math.cos(a), y + .5 * math.sin(a), h * (.75 + .06 * k)), (x + 1.15 * math.cos(a), y + .8 * math.sin(a), h * (.92 + .06 * k))], .06, bk, None, [1.3, .8, .2])
        gm_ = R.mat("crn%02d" % i, (.10, .34, .05), .75, bump=1.2, bscale=9, sss=.1)
        C_ = []
        for k in range(9):
            a = k * 2.4
            C_.append((L.blob(None, (x + .85 * math.cos(a) * (k > 0), y + .6 * math.sin(a) * (k > 0), h * (.90 + .055 * k)), .72, gm_, i * 9 + k, .75, .30, 4), q.random()))
        TR.append((x, C_, gm_.node_tree.nodes["Principled BSDF"].inputs["Base Color"], [e for nd in gm_.node_tree.nodes if nd.type == "VALTORGB" for e in nd.color_ramp.elements]))
    lm = [R.mat("lf%d" % i, c, .6, sss=.2) for i, c in enumerate(((.80, .42, .04), (.62, .20, .02), (.46, .42, .05)))]
    N = 150
    l0 = [K.prim("uv_sphere", "lvs", lm_, None, loc=(0, 0, -30), scale=(.09, .045, .006), segments=12, ring_count=8) for lm_ in lm]
    LV = []
    for i in range(N):
        o = l0[i % 3].copy()
        bpy.context.scene.collection.objects.link(o)
        LV.append((o, q.random(), q.uniform(-2.2, 7), q.uniform(.2, 4.2), q.uniform(0, 6)))

    def anim(t, lt, u):
        w = lerp(11, -11, seg(u, .02, .80))                                             # the hot wind comes from the right
        for x, C_, bc, rp in TR:
            g = seg(w - x, -3.2, 0) if False else 1 - seg(x - w, 0, 4.0)
            c = tuple(lerp(a, b, ease(1 - g)) for a, b in zip((.10, .34, .05), (.74, .36, .03)))
            bc.default_value = c + (1,)
            for e in rp:
                e.color = c + (1,)
            for o, r in C_:
                k = 1 - ease(seg(x - w, 2.6 + 2.2 * r, 4.4 + 2.2 * r))
                o.scale = (max(1e-3, k),) * 3
        for o, f0, y, z, p in LV:
            f = (lt * .55 + f0) % 1
            o.location = (lerp(8, -8, f), y, max(.05, z * (1 - .5 * f) + .4 * math.sin(f * 9 + p)))
            o.rotation_euler = (lt * 6 + p, lt * 4, p)
            o.hide_render = u < .1 * f0 * 3
        cam((lerp(2.2, -1.8, ease(u)), lerp(-4.6, -3.6, u), lerp(1.2, 1.7, u)), (lerp(.7, -.5, u), 4, 2.05), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def dunes(seed=3, k=1.):
    """A desert like gold: dunes with sharp ridges, a deep warm sky, low sun. Returns the height."""
    K.world((.16, .26, .17), .7 * k)
    s = K.light("SUN", (0, 0, 9), 4.2 * k, (1, .74, .34), .02)
    s.rotation_euler = (1.22, .0, -1.0)
    H = lambda x, y: .85 * seg(y, 1.5, 9) * (1 - abs(2 * ((.11 * x + .13 * y + .22 * K.fbm(x * .12, y * .12, seed, 3)) % 1) - 1)) ** .8 * 2 + .025 * math.sin(9 * x + 5 * y + 3 * K.fbm(x * .6, y * .6, seed, 3)) + .08 * K.fbm(x * .5, y * .5, seed, 3)
    n, m = 230, 170
    v = [(lerp(-18, 18, i / (n - 1)), lerp(-6, 30, (j / (m - 1)) ** 1.3)) for j in range(m) for i in range(n)]
    K.mesh("dns", [(x, y, H(x, y)) for x, y in v], [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], R.mat("dns", (.62, .30, .055), .9, bump=.35, bscale=30, col2=(.74, .42, .10), cscale=.6))
    K.prim("plane", "sky", K.pbr("dsk", (.20, .40, .28), 1., emit=(.42, .60, .30), es=.42), None, loc=(0, 44, 6), rot=(PI / 2, 0, 0), size=140)
    K.prim("uv_sphere", "sud", K.pbr("sud", (1, .60, .08), .5, emit=(1, .50, .04), es=2.0), None, loc=(-7.5, 40, 9.5), radius=1.7, segments=60, ring_count=36).visible_shadow = False
    return H


def s_carry(S, T):
    """And so the ants carried this fungus with them into a dry land. A caravan over golden dunes: every ant has a white ball on her back and a green leaf over it as a sunshade; the shadows are long, the air trembles."""
    H = dunes(3)
    N = 7
    AN = [A.Ant(.9) for _ in range(N)] if False else None
    a0 = A.Ant(.85)
    AN = [a0] + [A.clone(a0) for _ in range(N - 1)]
    BL, LF = [], []
    A.Garden([(0, 0, -60, .2)], 5, 4, 0, .10)
    fm = bpy.data.materials["fgs"]
    for i in range(N):
        E = K.empty("lod", (0, 0, 0))
        L.blob(E, (0, 0, 0), .26, fm, i, .5, .18, 4)
        for k in range(9):
            c = k * 2.4
            L.blob(E, (.17 * math.cos(c), .17 * math.sin(c), .08 + .10 * math.sin(k * 1.7)), .10, fm, 20 + k, .5, .2, 2)
        K.tube("stl", [(.0, 0, .1), (.02, 0, .62)], .014, R.mat("stg", (.50, .42, .10), .6), E)
        p = A.piece(E, .46, i, i % 3)
        p.rotation_euler, p.location = (-PI / 2 + .1, 0, 0), (0, -.20, .62)
        BL.append(E)

    def anim(t, lt, u):
        for i, (a, e) in enumerate(zip(AN, BL)):
            s = lt * .55 - i * 1.35 + 2.4
            f = lambda q_: (-.4 + 1.9 * math.sin(q_ * .42), 5.6 - q_ * 1.05)
            (x, y), (x1, y1) = f(s), f(s + .05)
            z = H(x, y)
            a.put(x, y, z, math.atan2(y1 - y, x1 - x))
            a.E.rotation_euler.y = -math.atan2(H(x1, y1) - z, math.hypot(x1 - x, y1 - y)) * .8
            a.set(t + i * .3, 1., lid=.2, blink=(lt + i * .6) % 2.5)
            bpy.context.view_layer.update()
            e.location = a.B.matrix_world @ Vector((-.10, 0, .36))
            e.rotation_euler = (.06 * math.sin(t * 5 + i), .08 * math.sin(t * 4 + i), a.E.rotation_euler.z)
        cam((lerp(-2.4, 1.6, ease(u)), lerp(-4.2, -3.6, u), lerp(1.0, 1.7, u)), (lerp(.2, -.1, u), 2, lerp(1.15, .95, u)), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_forgot(S, T):
    """And there the fungus forgot how to live alone. The ball sits all alone on the sand, looks left, looks right, sinks into itself like an old balloon; an ant comes running with a drop of water, and it springs round again."""
    H = dunes(8)
    F = Ball(.55, 4)
    a = A.Ant(1.05)
    dr = K.prim("uv_sphere", "drp", K.pbr("drw", (.70, .95, .80), .02, coat=1., alpha=.70, emit=(.5, 1, .7), es=.12), None, radius=.13, segments=30, ring_count=20)

    def anim(t, lt, u):
        s = ease(seg(u, .12, .50)) * (1 - ease(seg(u, .80, .88)))
        po = .10 * math.sin(PI * seg(u, .86, .97)) * -1
        F.put(-.35, -.25, H(-.35, -.25), .15)
        F.set(t, (.8 * math.sin(lt * 1.8) * (1 - seg(u, .5, .6)) + .8 * seg(u, .6, .65), -.4 * s), 1.6 * s, lt - 1.1, po)
        x = lerp(6.0, .95, ease(seg(u, .42, .74)))
        a.put(x, -.35, H(x, -.35), PI + .05)
        a.set(t * 1.3, 2.0 * (1 - seg(u, .72, .76)), jaw=.3, pitch=.05, wide=.3, blink=lt - 2.)
        bpy.context.view_layer.update()
        g = ease(seg(u, .76, .82))
        dr.location = (a.H.matrix_world @ Vector((.42, 0, .02))).lerp(Vector((-.25, -.45, H(-.3, -.3) + .95)), g) + Vector((0, 0, .25 * math.sin(PI * g)))
        dr.scale = (max(1e-3, 1 - seg(u, .81, .84)),) * 3
        cam((lerp(-1.3, .8, ease(u)), lerp(-3.7, -3.4, u), lerp(.8, 1.3, u)), (lerp(-.2, .25, u), 0, .80), 28, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_without(S, T):
    """And do the ants live without this fungus? Burghi lifts the ball away from the ant, just to try; her feelers sink, her legs give way one after another, plop; quickly he puts it back: she stands."""
    fh, GD, tick = A.garden([(-3.6, 3.6, 0, 1.6), (3.6, 3.8, 0, 1.7), (0, 5.8, 0, 2.2)], seed=116)
    a = A.Ant(1.3)
    F = Ball(.34, 6)
    b = A.burghi()

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .12, .28)) * (1 - ease(seg(u, .72, .84)))
        s = ease(seg(u, .32, .60)) * (1 - ease(seg(u, .82, .90)))
        a.put(1.05, -.05, fh(1, 0) - .36 * s, PI + .30)
        a.set(t, 0, pitch=.10 + .30 * s, feel=1 - 1.6 * s, lid=.75 * s, brow=-.6 * s, wide=.4 * (1 - s), blink=9, spread=.9 * s)
        F.put(lerp(.22, -.40, k), -.62, fh(.2, -.6) + .85 * k, .1)
        F.set(t, (.8 * k, -.3 * k), 0, lt - 1.7)
        bu(T, t, lt, b, -.92, -.35, .72, z=fh(-.9, -.3) + .02, look=(.6, .1 - .3 * s), wide=.5 + .5 * s, brow=lerp(.7, -.8, s), arms=(1.2 + .8 * k, 1.5 + .7 * k), blink=lt - .9)
        A.jiggle(t, .8)
        cam((lerp(-1.1, .7, ease(u)), lerp(-3.6, -3.2, u), lerp(1.3, 1.45, u)), (.08, 0, 1.0), 28, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_tandem(S, T):
    """No; each of the two needs the other. A tandem out of twigs and seed wheels: in front the ant pedals with six feet, behind sits the ball and rings a bell; through the white city, over a bump, both in the air."""
    fh, GD, tick = A.garden([(-5.4, 2.6, 0, 1.4), (-2.6, 3.4, 0, 1.6), (.4, 2.8, 0, 1.4), (3.2, 3.6, 0, 1.6), (6.0, 2.8, 0, 1.5), (-.8, 6.0, 0, 2.2)], (11, 11, 5.4), seed=117)
    E = K.empty("tdm", (0, 0, 0))
    tw = R.mat("twg", (.34, .17, .05), .7, bump=.6, bscale=16)
    WH = []
    for x in (-1.0, 1.0):
        w = K.empty("whl", (x, 0, .42), E)
        K.prim("torus", "whl", R.mat("whr", (.12, .05, .02), .5, coat=.5), w, rot=(PI / 2, 0, 0), major_radius=.40, minor_radius=.045, major_segments=60, minor_segments=14)
        K.prim("cylinder", "whl", R.mat("whh", (.78, .46, .08), .4, coat=.6), w, rot=(PI / 2, 0, 0), radius=.09, depth=.10, vertices=30)
        for i in range(8):
            c = PI * i / 4
            K.tube("whl", [(.08 * math.cos(c), 0, .08 * math.sin(c)), (.38 * math.cos(c), 0, .38 * math.sin(c))], .015, tw, w)
        WH.append(w)
    for P in ([(-1.0, 0, .42), (-.72, 0, .92), (.62, 0, .92), (1.0, 0, .42)], [(-1.0, 0, .42), (-.35, 0, .40), (.30, 0, .40), (.62, 0, .92)], [(-.35, 0, .40), (-.72, 0, .92)], [(.62, 0, .92), (.78, 0, 1.22)], [(.78, -.22, 1.24), (.78, 0, 1.22), (.78, .22, 1.24)]):
        K.tube("tdm", P, .035, tw, E)
    for x, s in ((-.55, .24), (.22, .20)):
        K.prim("uv_sphere", "tdm", R.mat("sdl", (.50, .10, .02), .5, coat=.4), E, loc=(x, 0, .98), scale=(s, .15, .05), segments=30, ring_count=16)
    be = K.prim("uv_sphere", "tdm", K.pbr("gol", (.95, .62, .12), .2, 1.), E, loc=(.78, -.12, 1.30), scale=(.06, .06, .045), segments=24, ring_count=14)
    a = A.Ant(.78)
    a.E.parent = E
    F = Ball(.36, 8)
    F.E.parent = E

    def anim(t, lt, u):
        tick(t)
        x = lerp(-3.4, 1.7, u)
        c = seg(u, .55, .75)
        h = .55 * math.sin(PI * c)
        E.location = (x, -.45, fh(x, -.4) + h + .02 * abs(math.sin(lt * 13)))
        E.rotation_euler = (.05 * math.sin(lt * 4), -.30 * math.cos(PI * c) * (0 < c < 1), .06)
        for w in WH:
            w.rotation_euler.y = x / .42
        a.put(.12, 0, .88 + .5 * h * .3, 0)
        a.E.rotation_euler.y = -.55
        a.set(t * 1.5, 1.6, pitch=.50, wide=.3 + .7 * (0 < c < 1), brow=.6, jaw=.25, blink=lt - 1.2)
        F.E.location, F.E.rotation_euler = (-.62, 0, 1.28 + .35 * h), (0, 0, .75 + .25 * math.sin(lt * 3))
        F.set(t, (.3, .3), 0, lt - 1.6, .04 * abs(math.sin(lt * 9)))
        be.rotation_euler.x = .5 * math.sin(lt * 30)
        cam((x * .72 + lerp(-.9, .6, u), lerp(-4.3, -3.9, u), lerp(1.0, 1.5, u)), (x * .85 + .1, 0, 1.0 + .3 * h), 27, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_chairs(S, T):
    """There is no boss here, but two partners! Burghi pulls the high red chair apart in the middle like a cracker: two small chairs; on one the ant plumps down, on the other the ball; claw and tuft shake."""
    fh, GD, tick = A.garden([(-3.8, 3.8, 0, 1.6), (3.8, 4.0, 0, 1.7), (0, 6.0, 0, 2.2)], seed=118)
    ch = R.mat("chr", (.11, .035, .010), .45, coat=.8, bump=.3, bscale=9)
    go = K.pbr("gol", (.95, .62, .12), .2, 1.)
    CH = []
    for s in (-1, 1):
        E = K.empty("chr", (0, 0, 0))
        K.prim("cube", "chr", ch, E, loc=(s * .36, 0, .24), scale=(.36, .42, .24), size=2, bevel=.04)
        K.prim("cube", "chr", ch, E, loc=(s * .36, .40, .85), scale=(.36, .08, .62), size=2, bevel=.04)
        K.prim("cube", "chr", R.mat("chc", (.16, .36, .05), .8, sss=.2), E, loc=(s * .36, -.02, .50), scale=(.31, .36, .05), size=2, bevel=.04)
        for x in (.04, .68):
            K.prim("uv_sphere", "chr", go, E, loc=(s * x, .40, 1.53), radius=.075, segments=26, ring_count=16)
        CH.append((E, s))
    a = A.Ant(.85)
    F = Ball(.36, 9)
    b = A.burghi()

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .18, .38))
        sh = math.sin(lt * 40) * .015 * seg(u, .08, .16) * (1 - seg(u, .18, .22))
        for E, s in CH:
            x = s * .62 * k + sh
            E.location, E.rotation_euler = (x, .35, fh(x, .3)), (0, 0, -s * .30 * k)
        d = seg(u, .42, .56)
        hp = .9 * math.sin(PI * min(1, d)) ** 1
        a.put(lerp(-3.4, -.98, d), lerp(-.3, .20, d), fh(-1, .2) + .42 * d + hp * (d < 1), lerp(.1, -.55, d))
        a.set(t, 1.2 * (d < 1), pitch=-.10, wide=.3, brow=.6, blink=lt - 2., bob=0)
        F.put(lerp(3.2, .98, d), lerp(-.4, .22, d), fh(1, .2) + .52 * d + hp * (d < 1), -.25)
        F.set(t, (-.6, .0), 0, lt - 1.6, .16 * math.sin(PI * seg(u, .56, .66)))
        j = ease(seg(u, .60, .70))
        bu(T, t, lt, b, 0, .95 - .25 * j, .15 * math.sin(lt * 2.5), z=fh(0, .9) + .02 + .06 * j * abs(math.sin(lt * 7)), look=(.6 * math.sin(lt * 3), -.3), wide=.6, brow=.9, arms=(1.55 + .7 * j, 1.55 + .7 * j), blink=lt - 1.2)
        A.jiggle(t, 1.2)
        cam((lerp(-1.1, .8, ease(u)), lerp(-4.2, -3.6, u), lerp(1.4, 1.6, u)), (0, 0, 1.0), 27, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_dial(S, T):
    """We have planted only for about twelve thousand years. A dial as big as a square lies in the dark; the farm of the ants is a ring of gold almost all round; our part is one hair of green light at the very end; Burghi looks for it with a magnifying glass."""
    K.world((.018, .022, .012), 1)
    K.light("AREA", (-3, -5, 6), 420, (1, .82, .48), 2, (0, 0, .5)).visible_glossy = False
    K.light("AREA", (5, 5, 5), 300, (.40, 1, .50), 2, (0, 1, 0)).visible_glossy = False
    K.prim("cylinder", "dil", R.mat("dil", (.055, .085, .035), .35, coat=.7, bump=.25, bscale=6), None, loc=(0, 2.6, -.10), radius=5.4, depth=.2, vertices=160)
    go = K.pbr("gol", (.95, .62, .12), .2, 1.)
    K.prim("torus", "dil", go, None, loc=(0, 2.6, 0), major_radius=5.4, minor_radius=.07, major_segments=160, minor_segments=14)
    for i in range(66):
        a = PI / 2 - 2 * PI * i / 66 - PI
        r0 = 4.55 if i % 10 else 4.25
        K.tube("tik", [(r0 * math.cos(a), 2.6 + r0 * math.sin(a), .02), (4.85 * math.cos(a), 2.6 + 4.85 * math.sin(a), .02)], .028 if i % 10 else .05, go)
    am = K.pbr("arc", (1, .56, .05), .4, emit=(1, .42, .02), es=.55)
    N = 120
    SG = []
    for i in range(N):                                                               # the ring of the ants grows from the bottom clockwise
        a0, a1 = [-PI / 2 - 2 * PI * (i + q_) / N for q_ in (.02, .98)]
        v = [(r * math.cos(a), 2.6 + r * math.sin(a), z) for z in (.02, .12) for a in (a0, a1) for r in (3.55, 4.10)]
        SG.append(K.mesh("arc", v, [(4, 5, 7, 6), (0, 4, 6, 2), (1, 3, 7, 5), (0, 1, 5, 4), (2, 6, 7, 3)], am))
    hr = K.pbr("har", (.30, 1, .20), .4, emit=(.25, 1, .12), es=6.)
    ax = -PI / 2 + .012
    K.tube("har", [(3.45 * math.cos(ax), 2.6 + 3.45 * math.sin(ax), .14), (4.25 * math.cos(ax), 2.6 + 4.25 * math.sin(ax), .14)], .012, hr)
    hd = K.empty("hnd", (0, 2.6, .2))
    K.tube("hnd", [(0, 0, 0), (0, 3.4, 0)], .07, go, hd, [1.4, .3])
    K.prim("uv_sphere", "hnd", go, hd, scale=(.24, .24, .12), segments=36, ring_count=20)
    hl = K.light("POINT", (.05, -1.45, .35), 0, (.35, 1, .22), .1)
    hl.visible_glossy = False
    b, z = A.burghi(), A.ziad((-1.25, -.75, 0), .55)
    MG = K.empty("mgn", (0, 0, 0))
    K.prim("torus", "mgn", go, MG, rot=(PI / 2, 0, 0), major_radius=.17, minor_radius=.018, major_segments=50, minor_segments=12)
    K.prim("uv_sphere", "mgn", K.pbr("mgl", (.85, 1, .85), .02, coat=1., alpha=.22), MG, scale=(.165, .02, .165), segments=40, ring_count=24)
    K.tube("mgn", [(0, 0, -.18), (0, 0, -.42)], .022, R.mat("wod", (.42, .19, .035), .6, coat=.4), MG)

    def anim(t, lt, u):
        k = ease(seg(u, .04, .60))
        for i, o in enumerate(SG):
            o.hide_render = i > k * (N - 1)
        hd.rotation_euler.z = PI - 2 * PI * k + .0
        g = seg(u, .60, .68)
        hl.data.energy = 26 * g * (1 + .25 * math.sin(lt * 8))
        zi(T, t, z, (.44, -.34, .98, -.9, .3), (-.28, -.30, 1.04, -1.1, .3), ease(seg(u, .5, .64)), brows=.6, yaw=-.2 + .3 * u, pitch=.15 * g, blink=lt - 1.8)
        j = ease(seg(u, .52, .66))
        bu(T, t, lt, b, .85, -1.55 + .1 * j, -.55 * j + .2, z=.02, look=(-.6 * j, -.7 * j), wide=.7, brow=.4, nod=.20 * j, arms=(1.4 + .2 * j, 1.2), blink=lt - 1.3)
        b.rotation_euler.x = .10 * j
        A.jiggle(t, .5)
        MG.location, MG.rotation_euler = (lerp(.62, .22, j), lerp(-1.95, -1.78, j), lerp(.9, .56, j)), (-.55 * j, .25, .3)
        e = ease(u)
        cam((lerp(-2.6, .9, e), lerp(-5.2, -4.4, e), lerp(3.6, 2.1, e)), (0, .4, lerp(.35, .68, e)), 25, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_podium(S, T):
    """And we thought we were the first to plant! Burghi climbs with straw hat and wheat onto the winner's stand; on the top step, very small, an ant already stands with the cup, chewing; he takes the step below, claps."""
    fh, GD, tick = A.garden([(-3.8, 3.8, 0, 1.6), (3.8, 4.0, 0, 1.7), (0, 6.0, 0, 2.2)], seed=120)
    wd = R.mat("wod", (.42, .19, .035), .6, coat=.4, bump=.4, bscale=12)
    go = K.pbr("gol", (.95, .62, .12), .2, 1.)
    for x, h, w in ((.75, .95, .48), (-.28, .48, .52), (1.72, .28, .46)):
        K.prim("cube", "pod", wd, None, loc=(x, .15, h / 2), scale=(w, .46, h / 2), size=2, bevel=.03)
        K.prim("cube", "pod", go, None, loc=(x, .15, h - .03), scale=(w + .015, .475, .025), size=2, bevel=.008)
    for i, x in enumerate((.75, -.28, 1.72)):                                             # one, two, three drops as numbers
        for j in range(i + 1):
            K.prim("uv_sphere", "pod", go, None, loc=(x + .13 * (j - i / 2), -.32, (.55, .24, .12)[i]), scale=(.048, .02, .048), segments=20, ring_count=12)
    a = A.Ant(.52)
    CP = K.empty("cup", (0, 0, 0))
    V.lathe("cup", [(0, 0), (.09, 0), (.085, .03), (.025, .05), (.025, .12), (.10, .18), (.14, .32), (.125, .32), (.08, .19), (0, .17)], go, CP, n=50)
    for s in (-1, 1):
        K.tube("cup", [(s * .125, 0, .29), (s * .20, 0, .28), (s * .18, 0, .20), (s * .09, 0, .19)], .013, go, CP)
    b = A.burghi()
    hd = bpy.data.objects["b_head"]
    st = R.mat("str", (.72, .50, .12), .85, bump=.9, bscale=30, col2=(.50, .31, .06), cscale=9)
    V.lathe("hat", [(.0, .24), (.14, .235), (.20, .20), (.225, .06), (.24, .03), (.40, .02), (.58, -.03), (.60, -.015), (.40, .045), (.26, .055)], st, hd, n=60).location = (0, 0, .30)
    WT = K.empty("wht", (0, 0, 0))
    for i in range(7):
        x = -.09 + .03 * i
        K.tube("wht", [(0, 0, 0), (x * .5, 0, .35), (x * 1.6, 0, .62)], .008, st, WT)
        for k in range(8):
            K.prim("uv_sphere", "wht", R.mat("grn", (.86, .58, .12), .5), WT, loc=(x * 1.6 + x * .03 * k + .012 * (-1) ** k, 0, .60 + .028 * k), scale=(.014, .012, .024), segments=12, ring_count=8)
    q = np.random.default_rng(3)
    n = 160
    CF = [W.Dots(n // 2, c, .8, "cf%d" % i) for i, c in enumerate(((1, .62, .08), (.30, .80, .18)))]
    j0 = [np.column_stack([q.uniform(-2.4, 2.4, n // 2), q.uniform(-.9, 1.6, n // 2), q.uniform(0, 1, n // 2)]) for _ in range(2)]

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .10, .32))
        lk = ease(seg(u, .40, .52))
        x, z_ = lerp(-1.5, -.28, k), lerp(fh(-1.5, -.2), .48, ease(seg(u, .14, .30))) + .20 * math.sin(PI * seg(u, .12, .32))
        bu(T, t, lt, b, x, lerp(-.45, .10, k), .10 + .55 * lk, z=z_ + .01, look=(.7 * lk, .1 - .3 * lk), wide=.4 + .6 * lk, brow=lerp(.9, -.5, lk), arms=(1.3 + .5 * math.sin(lt * 12) * seg(u, .72, .76), 2.1 - .5 * seg(u, .7, .76) + .5 * math.sin(lt * 12) * seg(u, .72, .76)), blink=lt - 1.)
        A.jiggle(t, 1.)
        WT.location, WT.rotation_euler = (x - .50, lerp(-.85, -.30, k), z_ + .62), (.1, -.2 + .06 * math.sin(lt * 3), 0)
        a.put(.72, .10, .95, -PI / 2 - .45)
        a.set(t, 0, pitch=-.10, jaw=.15 + .15 * math.sin(lt * 7), lid=.3, brow=.3, blink=lt - 1.6)
        CP.location, CP.rotation_euler = (1.0, -.12, .97), (0, 0, .3)
        for D, j in zip(CF, j0):
            f = (j[:, 2] + lt * .28) % 1
            D.set(np.column_stack([j[:, 0] + .12 * np.sin(lt * 4 + j[:, 2] * 20), j[:, 1], 3.0 - 3.0 * f]), .018 * seg(u, .45, .6) + 1e-5)
        cam((lerp(-1.4, .9, ease(u)), lerp(-4.0, -3.4, u), lerp(1.3, 1.8, u)), (lerp(.0, .30, u), 0, 1.18), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_bean(S, T):
    """Farmers came before us, the tallest as big as a broad bean! Like children at the door frame: a green bean stands upright, beside it the biggest ant stretches on tiptoe, Ziad lays his hand flat on her head: just so; all the small ones cheer."""
    fh, GD, tick = A.garden([(-3.8, 3.4, 0, 1.6), (3.8, 3.6, 0, 1.7), (0, 5.6, 0, 2.2)], seed=121)
    g = A.Ant(1.15, "guard")
    bn = R.mat("bnf", (.40, .56, .12), .35, coat=.6, sss=.3, bump=.12, bscale=6, col2=(.52, .62, .18), cscale=1.5)
    B = K.empty("bn", (.95, .15, fh(.9, .1)))
    n, m = 60, 40
    v = []
    for j in range(m):
        q = j / (m - 1)
        for i in range(n):
            a = 2 * PI * i / n
            r = math.sin(PI * min(1, q * .98 + .01)) ** .48
            x = .40 * r * math.cos(a) + .14 * math.sin(PI * q) - .10 * math.exp(-((q - .55) / .12) ** 2) * max(0, -math.cos(a))
            v.append((x, .21 * r * math.sin(a), .02 + 1.16 * q))
    K.mesh("bn", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], bn, B)
    K.tube("bn", [(-.30, -.05, .42), (-.33, -.08, .62), (-.29, -.05, .84)], .035, R.mat("bne", (.08, .04, .015), .5), B)
    z = A.ziad((-.72, .05, fh(-.7, 0)), .75)
    MN = [A.Ant(.42, "minim")]
    MN += [A.clone(MN[0]) for _ in range(5)]

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .15, .32))
        g.put(.28, -.22, fh(.2, -.2) + .30 * k, -PI / 2 - .10)
        g.E.rotation_euler = (0, -.95 * k, -PI / 2 - .10)
        g.set(t, 0, pitch=.75 * k, brow=.4, lid=.25 * (1 - k), wide=.5 * k, feel=.8, blink=lt - 1.7)
        zi(T, t, z, (.62, -.40, 1.34, -1.6, .1), (-.26, -.30, 1.04, -1.1, .3), ease(seg(u, .28, .42)), brows=.9, yaw=.2, pitch=.06, lean=.05, blink=lt - 1.3)
        for i, a in enumerate(MN):
            x, y = (-1.75, -1.35, 1.55, 1.95, 1.75, -1.55)[i], (-.35, -.80, -.70, -.25, .35, .2)[i]
            h = max(0, math.sin(lt * 7 + i * 1.3)) * seg(u, .5, .56)
            a.put(x, y, fh(x, y) + .16 * h, math.atan2(-.2 - y, .3 - x))
            a.set(t + i, 0, pitch=-.2, feel=1 + h, wide=.4, brow=.6, blink=(lt + i * .5) % 2.3)
        cam((lerp(-1.3, .8, ease(u)), lerp(-3.9, -3.5, u), lerp(1.1, 1.5, u)), (.10, 0, 1.0), 28, roll=lerp(-.05, .05, u))
        return {}
    return anim
