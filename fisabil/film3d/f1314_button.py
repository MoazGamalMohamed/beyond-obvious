"""FILM 13, scene 14: the button of the beginning.

Lines: 0 B I want this button! I press it and I am new again! | 1 Z scientists have read the whole book of her life | 2 B and what did they find? | 3 Z she has twice the repair tools that her relative has | 4 B twice the repairmen! That is why she does not rust! |
5 Z but... do you want to forget everything and begin anew? | 6 B and forget you too? | 7 Z yes. And I cannot do that either. But we may learn from her how to repair our own bodies | 8 B then I do not want the button. I want new oil and an old friend!
"""
import math
import random

try:
    import bpy
    import cast as C
    import club as Q
    import f1215_ponds as Pd
    import grove as G
    import hotel as H_
    import kit as K
    import nerves as W
    import numpy as np
    import rain as R
    import space3 as S3
    import tambora as TB
    import sea5 as Z5
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "PNAS 2022"), (3, 3, "PNAS 2022")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_button)), dict(t0=w(0, 4) - .3, f=live(s_new)), dict(t0=w(1) - .3, f=live(s_book)), dict(t0=w(2) - .3, f=live(s_found)), dict(t0=w(3) - .3, f=live(s_twice)), dict(t0=w(4) - .3, f=live(s_rust)), dict(t0=w(5) - .3, f=live(s_but)),
            dict(t0=w(6) - .3, f=live(s_you)), dict(t0=w(7) - .3, f=live(s_yes)), dict(t0=w(7, 6) - .3, f=live(s_learn)), dict(t0=w(8) - .3, f=live(s_friend))]


def shop(k=1.):
    """The workshop behind the stage: a tower of dark teal with brass pipes; round lamps; far below a warm glow. Returns bubbles."""
    K.world((.010, .028, .024), 1)
    Q.shaft(40, k=.6)
    Q.floor((16, 14), 4.)
    m = Q.mat("twr", (.05, .16, .13), .8, bump=.3, bscale=6)
    n = 40
    for i in range(n):
        a = lerp(-1.3, 1.3, i / (n - 1))
        Q.box((5.2 * math.sin(a), -.6 + 5.2 * math.cos(a), 3), (.17, .05, 3), m, None, (0, 0, -a), .01)
    for j, (a, r) in enumerate(((-.95, .07), (-.80, .05), (.78, .06), (.95, .08), (-.35, .045))):
        x, y = 5.0 * math.sin(a), -.6 + 5.0 * math.cos(a)
        K.tube("pip", [(x, y, 0), (x, y, 1.5 + .3 * j), (x + .3, y, 1.9 + .3 * j), (x + .3, y, 6)], r, Q.GOLD())
        for z in (.6, 1.2, 3.2):
            K.prim("cylinder", "pip", Q.GOLD(), None, loc=(x + (.3 if z > 2 else 0), y, z), radius=r * 1.45, depth=.10, vertices=30, bevel=.01)
    for x, z in ((-2.4, 2.5), (2.5, 2.7), (-3.2, 1.3), (3.3, 1.5)):
        K.prim("uv_sphere", "wlp", Q.LAMP(3), None, loc=(x, 2.9, z), radius=.10, segments=30, ring_count=20)
        K.prim("torus", "wlp", Q.GOLD(), None, loc=(x, 2.95, z), rot=(PI / 2, 0, 0), major_radius=.14, minor_radius=.02)
        l = K.light("POINT", (x, 2.6, z), 26 * k, (1, .66, .30), .10)
        l.visible_glossy = False
    Q.lights(k)
    return Q.bubbles()


def helix(h=5., r=.62, turns=2.2, par=None, s=1.):
    """A spiral staircase of DNA: two golden rails, steps in four colours. Returns (empty, step places)."""
    E = K.empty("hlx", (0, 0, 0), par)
    n = 90
    for p in (0, PI * .88):
        K.tube("hx", [(r * math.cos(2 * PI * turns * i / n + p), r * math.sin(2 * PI * turns * i / n + p), h * i / n) for i in range(n + 1)], .045, Q.GOLD(), E)
    c = [Q.mat("hx%d" % i, q, .4, coat=.5) for i, q in enumerate(((.95, .46, .04), (.05, .42, .32), (.66, .07, .02), (.90, .74, .40)))]
    P, m = [], int(h * 5.2)
    rr = random.Random(3)
    for i in range(m):
        z = h * (i + .5) / m
        a = 2 * PI * turns * z / h
        A, B = Vector((r * math.cos(a), r * math.sin(a), z)), Vector((r * math.cos(a + PI * .88), r * math.sin(a + PI * .88), z))
        M = (A + B) / 2
        k = rr.randrange(2) * 2
        f = rr.random() < .5
        K.tube("hx", [tuple(A), tuple(M)], .030, c[k + f], E)
        K.tube("hx", [tuple(M), tuple(B)], .030, c[k + 1 - f], E)
        P.append((A, B))
    return E, P


class Fixer:
    """A small mechanic no bigger than a hand: round body, cap, lamp on it, one big spanner. set(t, walk)."""

    def __init__(self, i=0, s=1., par=None):
        E = self.E = K.empty("fxr", (0, 0, 0), par)
        E.scale = (s,) * 3
        c = ((.95, .46, .04), (.05, .42, .32), (.66, .07, .02))[i % 3]
        m = Q.mat("fx%d" % (i % 3), c, .45, coat=.5)
        self.B = K.empty("fxb", (0, 0, .13), E)
        K.prim("uv_sphere", "fx", m, self.B, scale=(.105, .095, .115), segments=36, ring_count=22)
        K.prim("uv_sphere", "fx", Q.IVORY(), self.B, loc=(0, -.030, .02), scale=(.082, .075, .070), segments=30, ring_count=18)
        Q.eyes(self.B, .026, .032, -.095, .035)
        V.lathe("fx", [(.098, 0), (.095, .03), (.06, .06), (0, .07)], m, self.B, n=36).location = (0, 0, .075)
        K.prim("cylinder", "fx", m, self.B, loc=(0, -.08, .080), scale=(1, .8, 1), radius=.07, depth=.010, vertices=30)
        K.prim("uv_sphere", "fx", Q.LAMP(4), self.B, loc=(0, -.088, .115), radius=.018, segments=16, ring_count=10)
        self.L = []
        for s_ in (-1, 1):
            f = K.empty("fl", (s_ * .045, 0, .05), E)
            K.prim("uv_sphere", "fx", Q.BLACK(), f, loc=(0, -.015, -.03), scale=(.032, .048, .024), segments=20, ring_count=12)
            self.L.append((s_, f))
        W_ = self.W = K.empty("fw", (.10, -.03, .0), self.B)
        K.tube("fx", [(0, 0, 0), (.05, -.03, .02)], .018, m, W_)
        K.tube("fx", [(.05, -.03, -.06), (.05, -.03, .14)], .011, Q.GOLD(), W_)
        for s_ in (-1, 1):
            K.tube("fx", [(.05, -.03, .13), (.05 + s_ * .026, -.03, .15), (.05 + s_ * .022, -.03, .185)], .010, Q.GOLD(), W_)

    def set(self, t, walk=1., work=0.):
        for s_, f in self.L:
            f.location.y, f.location.z = .035 * walk * math.sin(t * 12 + s_ * PI / 2), .05 + .02 * walk * max(0, math.cos(t * 12 + s_ * PI / 2))
        self.B.location.z = .13 + .010 * walk * abs(math.sin(t * 12))
        self.B.rotation_euler = (0, .06 * walk * math.sin(t * 12), 0)
        self.W.rotation_euler = (0, .7 * work * math.sin(t * 9), 0)


def knob(par=None, s=1.):
    """The button: a red dome in a golden ring on a marble post. Returns (empty, dome)."""
    E = K.empty("knb", (0, 0, 0), par)
    E.scale = (s,) * 3
    V.lathe("kn", [(0, 0), (.30, 0), (.31, .03), (.20, .10), (.15, .60), (.24, .74), (.27, .78), (.27, .82), (0, .82)], Q.MARB(), E, n=70)
    K.prim("torus", "kn", Q.GOLD(), E, loc=(0, 0, .83), major_radius=.205, minor_radius=.030, major_segments=80)
    D = K.prim("uv_sphere", "kn", K.pbr("knr", (.62, .012, .004), .25, coat=1., emit=(1, .01, 0), es=.25), E, loc=(0, 0, .83), scale=(.185, .185, .125), segments=60, ring_count=36)
    return E, D


def s_button(S, T):
    """I want this button! In the workshop behind the stage, at the foot of a golden spiral stair, stands a post with a big red button; he races round it, rubs his claws, his eyes as big as the button."""
    bb = shop()
    H, _ = helix(6., .55, 2.4)
    H.location = (1.35, 1.7, 0)
    E, D = knob(None, 1.12)
    E.location = (.45, -.15, 0)
    b = Q.burghi()

    def anim(t, lt, u):
        bb(t)
        H.rotation_euler.z = lt * .35
        k = ease(seg(u, 0, .55))
        r = .85
        x, y = .45 + r * math.cos(lerp(.6, PI + .1, k)), -.15 + .7 * math.sin(lerp(.6, PI + .1, k))
        D.scale = tuple(c * (1 + .03 * math.sin(lt * 5)) for c in (.185, .185, .125))
        bu(T, t, lt, b, x, y, lerp(-1.2, .85, k), look=(.7, -.6), wide=1., brow=.4, nod=.08, arms=(1.3 + .12 * math.sin(lt * 20), 1.3 - .12 * math.sin(lt * 20)), blink=lt - 1.)
        cam((lerp(-1.3, .7, u), lerp(-3.8, -3.3, u), lerp(1.7, 1.4, u)), (.12, 0, 1.15), 30, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_new(S, T):
    """I press it and I am new again! In his dream: a conveyor belt, in goes a rusty bent Burghi with a crutch, a flash in a golden box, out comes a baby Burghi with a rattle, polished until he glitters."""
    bb = shop(1.1)
    Q.box((0, 0, .30), (2.6, .36, .05), Q.BLACK(), bev=.02)
    RL = [K.prim("cylinder", "rol", Q.GOLD(), None, loc=(-2.4 + .4 * i, 0, .20), rot=(PI / 2, 0, 0), radius=.07, depth=.74, vertices=24) for i in range(13)]
    Q.box((0, .02, 1.25), (.52, .50, .92), Q.MARB(), bev=.05)
    Q.box((0, -.46, 1.0), (.36, .06, .60), Q.BLACK(), bev=.02)
    Q.shell(None, (0, -.5, 2.16), .42, Q.GOLD(), 9)
    for s in (-1, 1):
        K.prim("torus", "bxr", Q.GOLD(), None, loc=(s * .53, 0, .98), rot=(0, PI / 2, 0), scale=(1.25, 1, 1), major_radius=.42, minor_radius=.035, major_segments=60)
    LW = K.pbr("lwn", (1, .7, .3), .4, emit=(1, .46, .10), es=.3)
    K.prim("cylinder", "lwn", LW, None, loc=(0, -.525, 1.0), rot=(PI / 2, 0, 0), radius=.24, depth=.02, vertices=50)
    L = K.light("POINT", (0, -.9, 1.), 0, (1, .72, .36), .15)
    L.visible_glossy = False
    b = Q.burghi()
    s0 = tuple(b.scale)
    RT = K.empty("rat", (0, 0, 0))
    K.tube("rat", [(0, 0, 0), (0, 0, .16)], .012, Q.GOLD(), RT)
    K.prim("uv_sphere", "rat", Q.mat("rtb", (.95, .46, .04), .4, coat=.6), RT, loc=(0, 0, .21), radius=.065, segments=24, ring_count=16)
    K.prim("torus", "rat", Q.VELV(), RT, loc=(0, 0, .21), major_radius=.066, minor_radius=.012)

    def anim(t, lt, u):
        bb(t)
        for o in RL:
            o.rotation_euler.z = 0
            o.rotation_euler.y = lt * 6
        a, c = seg(u, .02, .36), seg(u, .56, .96)
        old = u < .46
        x = lerp(-1.9, 0, a) if old else lerp(0, 1.55, ease(c))
        k = 1. if old else .62
        b.scale = tuple(k * q for q in s0)
        f = math.exp(-((u - .46) / .05) ** 2)
        LW.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .4 + 7 * f
        L.data.energy = 160 * f
        bu(T, t, lt, b, x, 0, .3, z=.35 + (.02 * abs(math.sin(lt * 5)) if old else .10 * abs(math.sin(lt * 8))), look=(.3, -.7 if old else .4), wide=0 if old else 1, brow=1. if old else .3, nod=.22 if old else -.05, tilt=.16 if old else .06 * math.sin(lt * 8), arms=(.5, .4) if old else (2.2, 2.3 + .5 * math.sin(lt * 14)), blink=lt - 1.)
        RT.scale = (1e-3 if old else 1,) * 3
        RT.location, RT.rotation_euler = (x + .28, -.12, .35 + 1.00), (0, .5 * math.sin(lt * 14), 0)
        cam((lerp(-1.0, 1.0, u), lerp(-4.4, -4.0, u), lerp(1.3, 1.5, u)), (lerp(-.35, .40, u), 0, 1.15), 31, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_book(S, T):
    """Scientists have read the whole book of her life. A spiral stair of golden rails and coloured steps winds up through the tower like the pages of a book; Ziad climbs, lamp in hand, and the steps light up under his feet."""
    bb = shop(.9)
    H, P = helix(7.5, .95, 2.0)
    H.location = (0, 1.0, -.6)
    z = Q.ziad((0, 0, 0), 0)
    LP = K.prim("uv_sphere", "lmp", Q.LAMP(4), None, radius=.05, segments=24, ring_count=16)
    LL = K.light("POINT", (0, 0, 1), 40, (1, .74, .40), .08)
    LL.visible_glossy = False
    LT = [K.prim("uv_sphere", "ltr", Q.LAMP(2.4), H, loc=tuple(a.lerp(b_, .5)), radius=.05, segments=20, ring_count=14) for a, b_ in P]

    def anim(t, lt, u):
        bb(t)
        a = -PI / 2 + .75 + lerp(-1.1, .5, u)
        zz = lerp(.05, .85, u)
        x, y = 1.02 * math.cos(a), 1.0 + 1.02 * math.sin(a)
        z.location = (x, y - .10, zz + .03 * abs(math.sin(lt * 6)))
        z.rotation_euler.z = a + PI * .5 + .75
        for i, o in enumerate(LT):
            k = seg(u, .02 + .022 * i, .08 + .022 * i)
            o.scale = (max(1e-3, k * (1 + .2 * math.sin(lt * 4 + i))),) * 3
        zi(T, t, z, (.36, -.36, 1.45, -.8, .4), None, 1, brows=.5, pitch=-.12, blink=lt - 1.2)
        LP.location = LL.location = (x + .40, y - .50, zz + 1.58)
        cam((lerp(-1.4, .8, u), lerp(-4.0, -4.6, u), lerp(1.0, 2.0, u)), (lerp(.1, .15, u), 0, lerp(1.35, 1.95, u)), 32, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_found(S, T):
    """And what did they find? His face pushes through between two steps of the stair, upside down, the hat falls past the camera."""
    bb = shop()
    H, P = helix(5., .85, .75)
    H.location = (0, .35, -1.2)
    b = Q.burghi()
    HT = bpy.data.objects["dhat"]

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .05, .3))
        H.rotation_euler.z = .5 + .12 * lt
        bu(T, t, lt, b, .05, .95, 0, z=0, look=(0, .3), wide=.8, brow=.6, arms=(1.4, 1.4), blink=lt - 1.)
        b.rotation_euler = (0, PI, .10 * math.sin(lt * 2))
        b.location = (.05, lerp(1.6, .55, k), 2.62 + .04 * math.sin(lt * 3))
        f = seg(u, .45, .85)
        HT.location = (.02, .02, .425 + 1.9 * f * f)
        HT.rotation_euler = (2.5 * f, .8 * f, 0)
        cam((lerp(-.9, .5, u), lerp(-2.6, -2.3, u), lerp(1.1, 1.4, u)), (.02, 0, 1.30), 33, roll=lerp(.08, -.08, u))
        return {}
    return anim


def s_twice(S, T):
    """She has twice the repair tools that her relative has. Two bells on two landings: under the left one five little mechanics march in, under the right one ten, spanners on their shoulders, caps with lamps."""
    bb = shop(1.05)
    J1, J2 = Pd.Jelly(.52), Pd.Jelly(.52)
    for x, w in ((-1.15, .62), (1.0, 1.02)):
        Q.box((x, .05, .20), (w, .55, .20), Q.MARB(), bev=.03)
        Q.box((x, .05, .405), (w + .02, .57, .015), Q.GOLD(), bev=.004)
    Q.box((1.1, .24, .53), (.92, .20, .13), Q.VELV(), bev=.02)
    A_ = [Fixer(i, 1.35) for i in range(5)]
    B = [Fixer(i, 1.35) for i in range(10)]
    dim = K.pbr("jhd", (.55, .30, .05), .5, emit=(1, .4, .05), es=.12)
    J1.H.data.materials[0] = dim
    for o in J1.H.children:
        o.data.materials[0] = dim
    z = Q.ziad((-.10, 1.05, 0), 0)

    def anim(t, lt, u):
        bb(t)
        for i, (J, x) in enumerate(((J1, -1.15), (J2, 1.0))):
            J.set(t + i, None, 0)
            J.E.location = (x, .35, 1.62 + .06 * math.sin(lt * 3.4 + i))
        for i, f in enumerate(A_):
            k = ease(seg(u, .06 + .05 * i, .30 + .05 * i))
            f.E.location, f.E.rotation_euler.z = (lerp(-3.0, -1.15 - .46 + .23 * i, k), -.28, .42 if k > .5 else lerp(0, .42, k * 2)), lerp(PI / 2, 0, seg(k, .9, 1))
            f.set(t + i, 1 - seg(k, .9, 1), seg(u, .7, .8))
        for i, f in enumerate(B):
            k = ease(seg(u, .10 + .045 * i, .34 + .045 * i))
            f.E.location, f.E.rotation_euler.z = (lerp(3.4, 1.0 - .82 + .41 * (i % 5) + .10 * (i // 5), k), -.36 + .36 * (i // 5), .42 + .27 * (i // 5) * ease(seg(k, .55, .9)) if k > .5 else lerp(0, .42, k * 2)), lerp(-PI / 2, 0, seg(k, .9, 1))
            f.set(t + i * .7, 1 - seg(k, .9, 1), seg(u, .7, .8))
        zi(T, t, z, (.50, -.28, 1.42, -1., .3), (-.46, -.28, lerp(1.42, 1.2, u), -1., .3), ease(seg(lt, .1, .4)), .4, brows=.4, blink=lt - 1.3)
        cam((lerp(-1.4, .7, u), lerp(-4.0, -4.6, u), lerp(1.2, 1.7, u)), (0, 0, 1.08), 32, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_rust(S, T):
    """Twice the repairmen! That is why she does not rust! Four of the mechanics are already on him: one polishes the badge, one hammers his elbow, one hangs on his nose, one squirts oil in his ear and he giggles."""
    bb = shop(1.05)
    b = Q.burghi()
    F = [Fixer(i, 1.25) for i in range(4)]
    PL = [(-.30, -.36, .60, .5), (.40, -.16, .96, -1.0), (.03, -.46, 1.16, 0), (-.40, -.10, 1.40, 1.0)]
    D = W.Dots(24, (1, .55, .08), .3, "oil")
    q = np.random.default_rng(3)
    A = q.uniform(0, 1, (24, 3))
    LD = K.empty("ldr", (.62, -.12, 0))
    for s in (-1, 1):
        K.tube("ld", [(s * .09, 0, 0), (s * .075, .10, 1.0)], .012, Q.GOLD(), LD)
    for i in range(7):
        K.tube("ld", [(-.085, .1 * i / 7, .12 + .13 * i), (.085, .1 * i / 7, .12 + .13 * i)], .008, Q.GOLD(), LD)

    def anim(t, lt, u):
        bb(t)
        w = math.sin(lt * 9)
        bu(T, t, lt, b, .03 * w, 0, .05 + .06 * math.sin(lt * 4), look=(.5 * math.sin(lt * 3), -.3), wide=.4, brow=.7, tilt=.08 * math.sin(lt * 6), arms=(1.1 + .2 * w, .8), blink=lt - .9)
        for i, (f, (x, y, z_, r)) in enumerate(zip(F, PL)):
            f.E.location = (x + .03 * w, y, z_ + .02 * math.sin(lt * 7 + i))
            f.E.rotation_euler = (0, .10 * math.sin(lt * 5 + i), r)
            f.set(t + i, .4, 1.)
        k = (A[:, 0] + lt * 1.3) % 1
        D.set(np.stack([-.34 + .14 * k - .05 * A[:, 1], -.12 - .05 * A[:, 2], 1.56 + .10 * k - .7 * k * k], 1), .010 * (1 - k) + 1e-4)
        cam((lerp(.9, -.6, u), lerp(-2.7, -2.3, u), lerp(1.2, 1.35, u)), (.05, 0, 1.12), 31, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_but(S, T):
    """But do you want to forget everything and begin anew? Burghi's claw already hangs over the button; Ziad crouches beside it; behind them in the tower pictures float like soap bubbles: a boat, a bone, a balloon of their old adventures."""
    bb = shop(.8)
    E, D = knob(None, 1.05)
    E.location = (0, -.30, 0)
    b, z = Q.burghi(), Q.ziad((.98, -.05, 0), -.65)
    BB = []
    q = random.Random(7)
    gl = K.pbr("sbb", (.75, 1, .90), .03, coat=1., alpha=.13, emit=(.6, 1, .8), es=.05)
    for i in range(7):
        P = K.empty("sb", (0, 0, 0))
        K.prim("uv_sphere", "sb", gl, P, radius=.36, segments=60, ring_count=40)
        I = K.empty("si", (0, 0, -.05), P)
        k = i % 7
        if k == 0:                                                         # the umbrella
            U = R.Um(0, .20, .30, I, (0, 0, -.12), crook=True)
            U.set(1.)
        elif k == 1:                                                       # a volcano
            K.prim("cone", "si", Q.mat("siv", (.30, .12, .05), .9, bump=.6, bscale=9), I, loc=(0, 0, -.02), radius1=.20, radius2=.05, depth=.24, vertices=40)
            K.prim("uv_sphere", "si", K.pbr("sil", (.8, .1, .01), .6, emit=(1, .12, .01), es=1.4), I, loc=(0, 0, .10), scale=(.05, .05, .04))
        elif k == 2:                                                       # a ringed planet
            K.prim("uv_sphere", "si", Q.mat("sip", (.85, .50, .16), .6, bump=.1, bscale=4), I, loc=(0, 0, .05), radius=.13, segments=40, ring_count=24)
            K.prim("torus", "si", Q.GOLD(), I, loc=(0, 0, .05), rot=(.4, .3, 0), scale=(1, 1, .15), major_radius=.21, minor_radius=.03, major_segments=70)
        elif k == 3:                                                       # a tree
            K.tube("si", [(0, 0, -.18), (.01, 0, .05)], .025, G.WOOD(), I)
            for a in range(6):
                K.prim("uv_sphere", "si", Q.mat("sit", (.85, .52, .06), .8, bump=.5, bscale=20), I, loc=(.09 * math.cos(a), .06 * math.sin(a), .10 + .03 * (a % 3)), radius=.09, segments=20, ring_count=14)
        elif k == 4:                                                       # a small submarine
            K.prim("uv_sphere", "si", Q.mat("sis", (.95, .52, .05), .4, coat=.6), I, loc=(0, 0, .04), scale=(.19, .10, .10), segments=40, ring_count=24)
            K.prim("cylinder", "si", Q.mat("sis", (.95, .52, .05), .4, coat=.6), I, loc=(0, 0, .15), radius=.045, depth=.08, vertices=24)
            for x in (-.09, 0, .09):
                K.prim("uv_sphere", "si", Q.LAMP(2), I, loc=(x, -.088, .05), radius=.022, segments=16, ring_count=10)
        elif k == 5:                                                       # a sun
            K.prim("uv_sphere", "si", K.pbr("siu", (1, .5, .1), .6, emit=(1, .38, .04), es=1.2), I, loc=(0, 0, .05), radius=.13, segments=40, ring_count=24)
        else:                                                              # a key
            K.prim("torus", "si", Q.GOLD(), I, loc=(0, 0, .14), rot=(PI / 2, 0, 0), major_radius=.07, minor_radius=.018)
            Q.box((0, 0, -.03), (.014, .010, .11), Q.GOLD(), I, bev=.003)
            Q.box((.035, 0, -.11), (.035, .010, .016), Q.GOLD(), I, bev=.003)
        BB.append((P, I, (-2.1 + .72 * i, 1.3 + .3 * (i % 3), 1.35 + .50 * ((i * 3) % 4)), q.uniform(0, 6)))

    def anim(t, lt, u):
        bb(t)
        for P, I, p, f in BB:
            P.location = (p[0] + .10 * math.sin(lt * .8 + f), p[1], p[2] + .10 * math.sin(lt * 1.1 + f * 2) + .10 * u)
            I.rotation_euler = (0, .1 * math.sin(lt + f), lt * .6 + f)
        k = seg(u, .55, .75)
        bu(T, t, lt, b, -.72, -.15, .85, look=(lerp(.5, .9, k), lerp(-.8, .3, k)), wide=lerp(.7, .4, k), brow=lerp(.1, .8, k), nod=.08 * (1 - k), arms=(.6, 1.25 + .06 * math.sin(lt * 12) * (1 - k)), blink=lt - 1.2)
        zi(T, t, z, None, (-.40, -.40, 1.12, -.8, .5), ease(seg(lt, .1, .5)), brows=.2, yaw=-.30, pitch=.05, blink=lt - 1.6)
        cam((lerp(-.8, .6, u), lerp(-4.0, -3.3, u), lerp(1.5, 1.35, u)), (.08, 0, lerp(1.30, 1.22, u)), 32, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_you(S, T):
    """And forget you too? Very close: in his two big eyes stands, small and upside down, Ziad's reflection; the claw goes slowly back."""
    bb = shop(.75)
    b = Q.burghi()
    z = Q.ziad((.85, -1.10, 0), 2.6)
    KL = K.light("AREA", (-.8, -1.9, 1.7), 26, (1, .80, .52), .5, (0, 0, 1.35))
    KL.visible_glossy = False

    def anim(t, lt, u):
        bb(t)
        bu(T, t, lt, b, -.12, .10, .40, look=(.55, .05), wide=.7, brow=1., tilt=-.10 * ease(seg(u, .3, .6)), arms=(lerp(1.5, .5, u), lerp(1.6, .6, u)), blink=lt - 1.1)
        zi(T, t, z, None, None, 0, brows=.1)
        cam((lerp(-1.0, -.35, u), lerp(-2.6, -1.9, ease(u)), lerp(1.25, 1.38, u)), (-.08, 0, lerp(1.25, 1.36, u)), 31, roll=lerp(-.03, .03, u))
        return {}
    return anim


def s_yes(S, T):
    """Yes. And I cannot do that either. Ziad sits down on the lowest step of the golden stair; the soap bubbles sink round both of them; one with a small submarine lands on his hand."""
    bb = shop(.85)
    H, _ = helix(6., .8, 2.0)
    H.location = (.35, 1.6, 0)
    b, z = Q.burghi(), Q.ziad((.45, .05, 0), -.25)
    gl = K.pbr("sbb", (.75, 1, .90), .03, coat=1., alpha=.13, emit=(.6, 1, .8), es=.05)
    P = K.empty("sb", (0, 0, 0))
    K.prim("uv_sphere", "sb", gl, P, radius=.21, segments=60, ring_count=40)
    ye = Q.mat("sis", (.95, .52, .05), .4, coat=.6)
    I = K.empty("si", (0, 0, 0), P)
    K.prim("uv_sphere", "si", ye, I, scale=(.13, .07, .07), segments=40, ring_count=24)
    K.prim("cylinder", "si", ye, I, loc=(0, 0, .075), radius=.03, depth=.05, vertices=24)
    for x in (-.06, 0, .06):
        K.prim("uv_sphere", "si", Q.LAMP(2), I, loc=(x, -.060, .005), radius=.015, segments=16, ring_count=10)
    SB = [K.prim("uv_sphere", "sb", gl, None, radius=.10 + .03 * (i % 4), segments=40, ring_count=26) for i in range(12)]

    def anim(t, lt, u):
        bb(t)
        H.rotation_euler.z = lt * .15
        k = ease(seg(u, .05, .5))
        P.location = (lerp(-.4, .02, k), -.45, lerp(2.5, 1.42, k) + .02 * math.sin(lt * 2))
        I.rotation_euler = (0, .12 * math.sin(lt * 2), .4 * math.sin(lt * .8))
        for i, o in enumerate(SB):
            o.location = (-2.2 + .42 * i + .12 * math.sin(lt + i), .4 + .3 * (i % 3), (3.6 + .8 * ((i * 5) % 7) / 7 * 3 - lt * .28) % 3.4)
        zi(T, t, z, None, (-.42, -.44, 1.16, -1.3, .2), ease(seg(u, .05, .4)), brows=.1, yaw=-.30, pitch=.08, blink=lt - 1.3)
        bu(T, t, lt, b, -.72, 0, .55, look=(.6, lerp(.6, .1, k)), wide=.3, brow=.9, tilt=.10, arms=(.7, .9), blink=lt - 1.)
        cam((lerp(.8, -.5, u), lerp(-3.7, -3.2, u), lerp(1.4, 1.35, u)), (-.08, 0, 1.22), 31, roll=lerp(-.03, .04, u))
        return {}
    return anim


def s_learn(S, T):
    """But we may learn from her how to repair our own bodies. A broken place in the golden stair, two rails and three steps are missing; the little mechanics hang on ropes, bring a step each and screw it in, and the light runs on through."""
    bb = shop(1.)
    H, P = helix(6., .85, 1.9)
    H.location = (0, .7, -1.3)
    n = len(P)
    mid = n // 2 - 2
    steps = [o for o in H.children if o.name.startswith("hx")][2:]
    gap = []
    for j in range(4):
        for o in steps[2 * (mid + j):2 * (mid + j) + 2]:
            gap.append((o, j, o.location.copy()))
    F = [Fixer(i, 1.25, H) for i in range(6)]
    RP = [K.tube("rop", [(0, 0, 0), (0, 0, 6)], .007, Q.mat("rpn", (.62, .46, .20), .8), F[i].E) for i in range(4)]
    BL = K.prim("uv_sphere", "bl", Q.LAMP(5), H, radius=.075, segments=24, ring_count=16)
    LL = K.light("POINT", (0, 0, 0), 16, (1, .62, .24), .08, None, BL)
    LL.visible_glossy = False

    def anim(t, lt, u):
        bb(t)
        H.rotation_euler.z = -.4 + .5 * u
        for o, j, l in gap:
            k = ease(seg(u, .06 + .11 * j, .30 + .11 * j))
            o.location = l + Vector((1.6 * (1 - k) * (-1) ** j, -.9 * (1 - k), 1.2 * (1 - k)))
            o.rotation_euler = (0, 2.2 * (1 - k), 1.5 * (1 - k))
        for i, f in enumerate(F):
            j = i % 4
            A_, B = P[mid + j]
            k = ease(seg(u, .06 + .11 * j, .30 + .11 * j))
            q = A_.lerp(B, .5 if i < 4 else .15) + Vector((0, 0, .04))
            f.E.location = q + (Vector((1.6 * (1 - k) * (-1) ** j, -.9 * (1 - k), 1.2 * (1 - k))) if i < 4 else Vector((0, 0, .02)))
            f.E.rotation_euler = (0, .15 * math.sin(lt * 3 + i), -H.rotation_euler.z + .4 * (-1) ** i)
            f.set(t + i, .1, 1.)
        s = lerp(-.1, 1.1, ease(seg(u, .55, .98)))
        z_ = 6 * max(0, min(1, s))
        a = 2 * PI * 1.9 * z_ / 6
        BL.location = (.85 * math.cos(a), .85 * math.sin(a), z_)
        cam((lerp(-1.2, .7, u), lerp(-3.7, -3.2, u), lerp(1.4, 1.8, u)), (.0, 0, 1.55), 32, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_friend(S, T):
    """Then I do not want the button. I want new oil and an old friend! He hangs his hat over the button, drives over to Ziad, and both stand arm in arm before the golden stair; a mechanic hands him up a little can with a bow."""
    bb = shop(1.15)
    H, _ = helix(6., .7, 2.2)
    H.location = (0, 1.8, 0)
    E, D = knob(None, 1.0)
    E.location = (-1.25, .10, 0)
    b, z = Q.burghi(), Q.ziad((.52, .05, 0), -.18)
    HT = bpy.data.objects["dhat"]
    F = Fixer(0, 1.5)
    CN = K.empty("can", (0, 0, 0))
    V.lathe("cno", [(0, 0), (.10, 0), (.10, .16), (.03, .22), (.012, .34), (0, .34)], Q.GOLD(), CN, n=40)
    K.prim("torus", "cno", Q.VELV(), CN, loc=(0, 0, .09), scale=(1, 1, 1.8), major_radius=.101, minor_radius=.010)
    for s in (-1, 1):
        K.prim("uv_sphere", "cno", Q.VELV(), CN, loc=(s * .035, -.11, .09), rot=(0, s * .5, 0), scale=(.034, .012, .022), segments=16, ring_count=10)

    def anim(t, lt, u):
        bb(t)
        H.rotation_euler.z = lt * .3
        k = ease(seg(u, .18, .50))
        h = ease(seg(u, .02, .18))
        x = lerp(-.62, -.18, k)
        r = lerp(-.8, .22, k)
        # the hat goes from his head to the button
        bu(T, t, lt, b, x, lerp(-.05, 0, k), r, look=(lerp(-.6, .5, k), lerp(-.4, .3, k)), wide=.4, brow=.6, tilt=lerp(0, .14, k), arms=(lerp(2.4 * (1 - h) + .9 * h, 1.7 + .1 * math.sin(lt * 4), k), lerp(.8, 1.6, k)), blink=lt - 1.3)
        HT.scale = (1e-3 if u > .10 else 1,) * 3
        HO.scale = (1 if u > .10 else 1e-3,) * 3
        HO.location = Vector((-.95, -.25, 1.70)).lerp(Vector((-1.25, .10, .86)), ease(seg(u, .10, .26))) + Vector((0, 0, .15 * math.sin(PI * seg(u, .10, .26))))
        HO.rotation_euler = (0, -.5 * (1 - seg(u, .10, .26)), 0)
        zi(T, t, z, None, (-.44, -.14, 1.30, -1., .5), ease(seg(u, .35, .55)), brows=.5, yaw=-.22, blink=lt - 1.7)
        F.E.location, F.E.rotation_euler.z = (lerp(-2.0, -.62, ease(seg(u, .40, .66))), -.60, 0), lerp(PI / 2, .3, seg(u, .62, .70))
        F.set(t, 1 - seg(u, .62, .68))
        CN.location, CN.rotation_euler = (F.E.location.x + lerp(0, .10, seg(u, .68, .8)), -.60, lerp(.42, .80, ease(seg(u, .70, .84)))), (0, .08 * math.sin(lt * 6), 0)
        cam((lerp(-1.2, .6, u), lerp(-3.6, -4.1, u), lerp(1.5, 1.4, u)), (lerp(-.35, -.05, u), 0, 1.18), 32, roll=lerp(.05, -.04, u))
        return {}
    HO = K.empty("ho", (0, 0, 0))
    for o in [o for o in HT.children if o.type in ("MESH", "CURVE")]:
        c = o.copy()
        bpy.context.scene.collection.objects.link(c)
        c.parent = HO
    return anim
