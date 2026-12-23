"""FILM 18, scene 7: the identity parade.

Lines: 0 B stand in line! faces to the wall! who is the first? | 1 Z this is a ship from space; a writer of fantasy stories wrote about it | 2 B you! why did you knock down the wood? answer! | 3 Z there is no proof against him, Burghi; he is from a story | 4 B go away! and you, what is this smell? |
5 Z this is gas; they said: it came out of the earth and caught fire | 6 B it was not me! I swear it was not me! | 7 Z but people saw the fire come from the sky, not from the earth | 8 B two are left; one is wet, and one wears a hat! | 9 Z a comet of ice and dust, and an asteroid of stone | 10 B and which of them is the liar?
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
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
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Scientific American"), (5, 5, "Scientific American"), (9, 9, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_line)), dict(t0=w(1) - .3, f=live(s_saucer)), dict(t0=w(2) - .3, f=live(s_grill)), dict(t0=w(3) - .3, f=live(s_book)), dict(t0=w(4) - .3, f=live(s_smell)), dict(t0=w(5) - .3, f=live(s_gas)),
            dict(t0=w(6) - .3, f=live(s_swear)), dict(t0=w(7) - .3, f=live(s_sky)), dict(t0=w(8) - .3, f=live(s_two)), dict(t0=w(9) - .3, f=live(s_apart)), dict(t0=w(10) - .3, f=live(s_liar))]


def hall(k=1., marks=True):
    """The police hall: an ochre wall with height lines, a green floor, five lamps."""
    K.world((.030, .034, .018), 1)
    wl = R.mat("hlw", (.50, .30, .085), .85, bump=.25, bscale=26, col2=(.40, .22, .055), cscale=1.5)
    K.prim("cube", "wl", wl, None, loc=(0, 3.4, 2.2), scale=(9, .05, 2.6), size=2)
    K.prim("cube", "wl", R.mat("hlg", (.045, .16, .075), .6, coat=.3), None, loc=(0, 3.33, .45), scale=(9, .03, .5), size=2, bevel=.01)
    for i in range(24):
        for j in range(8):
            if (i + j) % 2:
                K.prim("cube", "fl", R.mat("hf1", (.055, .13, .06), .3, coat=.5), None, loc=(-7.2 + .62 * i, -1.2 + .62 * j, -.01), scale=(.308, .308, .012), size=2)
    K.prim("cube", "fl", R.mat("hf2", (.46, .34, .15), .3, coat=.5), None, loc=(0, 1, -.03), scale=(9, 4, .02), size=2)
    if marks:
        for i in range(11):
            z = .4 + .25 * i
            K.prim("cube", "mk", A.INK(), None, loc=(0, 3.345, z), scale=(5.2, .004, .010 if i % 2 else .020), size=2)
    for i in range(5):
        x = -3.6 + 1.8 * i
        V.lathe("lp", [(.24, 0), (.16, .12), (.04, .18), (.03, .8), (0, .8)], R.mat("lms", (.03, .20, .08), .4, coat=.6), None, n=40).location = (x, 2.2, 3.35)
        K.prim("uv_sphere", "lp", A.AMBER(4.), None, loc=(x, 2.2, 3.36), radius=.09, segments=24, ring_count=14)
        K.light("SPOT", (x, 1.7, 3.6), 190 * k, (1, .78, .42), .09, (x, 2.4, .8), None, 62, .7)


def visitor(loc=(0, 0, 0), par=None):
    """A flying saucer of tin with a small green pilot, both cut out of a story: act(t, open_, look)."""
    E = K.empty("vs", loc, par)
    tn = R.mat("tin", (.42, .45, .30), .22, metal=.7, coat=.6)
    V.lathe("vs", [(0, -.12), (.18, -.12), (.40, -.04), (.66, .04), (.68, .07), (.64, .10), (.34, .18), (.26, .20), (.25, .18), (0, .16)], tn, E, n=80)
    for i in range(12):
        a = i * PI / 6
        K.prim("uv_sphere", "vs", A.AMBER(2.4), E, loc=(.57 * math.cos(a), .57 * math.sin(a), .115), radius=.030, segments=16, ring_count=10)
    K.prim("uv_sphere", "vs", K.pbr("dog", (.95, 1, .85), .02, coat=1., alpha=.08), E, loc=(0, 0, .18), scale=(.27, .27, .40), segments=60, ring_count=34)
    g = R.mat("vgr", (.24, .42, .04), .35, coat=.6, sss=.2)
    P = K.empty("vp", (0, 0, .28), E)
    K.prim("uv_sphere", "vs", g, P, loc=(0, 0, .10), scale=(.13, .115, .135), segments=44, ring_count=28)
    K.prim("uv_sphere", "vs", g, P, loc=(0, 0, -.08), scale=(.08, .07, .11), segments=34, ring_count=20)
    PU = []
    for x, z in ((-.062, .11), (0, .165), (.062, .11)):
        K.prim("uv_sphere", "vs", A.CREAM(), P, loc=(x, -.092, z), radius=.034, segments=24, ring_count=16)
        PU.append((K.prim("uv_sphere", "vs", A.BLACK(), P, loc=(x, -.124, z), radius=.012, segments=14, ring_count=10), x, z))
    MO = K.prim("uv_sphere", "vs", A.BLACK(), P, loc=(0, -.112, .035), scale=(.03, .01, .006), segments=20, ring_count=10)
    for s in (-1, 1):
        K.tube("vs", [(s * .05, 0, .21), (s * .09, 0, .27), (s * .08, -.01, .31)], .006, g, P)
        K.prim("uv_sphere", "vs", A.RUST(), P, loc=(s * .08, -.01, .315), radius=.016, segments=16, ring_count=10)

    def act(t, look=(0, 0), mouth=0., sp=.4):
        for o, x, z in PU:
            o.location = (x + .014 * look[0], -.124, z + .014 * look[1])
        MO.scale = (.03, .01, .006 + .018 * mouth)
        P.rotation_euler = (0, .10 * math.sin(t * 2), .3 * look[0])
    return E, act


class Gas:
    """A yellow green cloud with sleepy eyes; it cannot stand still."""

    def __init__(self, loc=(0, 0, 0), n=2200, r=.62):
        self.E = K.empty("gas", loc)
        self.D = W.Dots(n, (.46, .50, .06), .18, "gs", self.E)
        q = self.q = np.random.default_rng(8).random((n, 5))
        self.r = r
        self.EY = []
        for s in (-1, 1):
            e = K.empty("ge", (s * .16, -.52, .10), self.E)
            K.prim("uv_sphere", "ge", A.CREAM(), e, scale=(.10, .06, .11), segments=34, ring_count=20)
            p = K.prim("uv_sphere", "ge", A.BLACK(), e, loc=(0, -.052, 0), scale=(.042, .018, .046), segments=22, ring_count=14)
            l = K.prim("uv_sphere", "ge", R.mat("gsl", (.40, .42, .05), .8), e, loc=(0, .004, .06), scale=(.112, .07, .10), segments=30, ring_count=18)
            self.EY.append((e, p, l))
        self.M = K.prim("uv_sphere", "ge", R.mat("gmo", (.06, .05, .01), .7), self.E, loc=(0, -.55, -.15), scale=(.07, .03, .03), segments=24, ring_count=14)

    def act(self, t, look=(0, 0), mouth=0., lid=.5, k=1.):
        q = self.q
        C_ = np.array([(-.30, 0, -.10, .40), (.32, .0, -.06, .42), (0, 0, .20, .46), (-.12, 0, -.30, .34), (.18, .05, -.32, .32), (0, .05, -.02, .50)])
        i = (q[:, 4] * 6).astype(int)
        th, ph = 2 * PI * q[:, 0] + .5 * t * (.5 - q[:, 3]), np.arccos(2 * q[:, 1] - 1)
        r = C_[i, 3] * q[:, 2] ** .33 * k * (1 + .06 * np.sin(t * 3 + i))
        self.D.set(np.column_stack([C_[i, 0] * k + r * np.sin(ph) * np.cos(th), C_[i, 1] + .85 * r * np.sin(ph) * np.sin(th), C_[i, 2] * k + r * np.cos(ph) + .02 * np.sin(t * 2 + i)]) * self.r / .62, .026 + .034 * q[:, 3])
        for e, p, l in self.EY:
            p.location = (.035 * look[0], -.052, .03 * look[1])
            l.location.z = .165 - .11 * lid
        self.M.scale = (.07 - .02 * mouth, .03, .018 + .06 * mouth)


def dais():
    for i in range(4):
        x = -2.1 + 1.4 * i
        K.prim("cylinder", "ds", A.WOOD(), None, loc=(x, 2.6, .10), radius=.52, depth=.20, vertices=60, bevel=.02)


def s_line(S, T):
    """Stand in line! Faces to the wall! The lamps go on, one after the other: bang, bang; under each a suspect: a saucer, a cloud, a wet comet, a stone with a hat; they shuffle round to the wall; Burghi marches along with a whistle."""
    hall()
    dais()
    V_, va = visitor((-2.1, 2.6, .55))
    G = Gas((-.7, 2.6, .90))
    CO = A.Comet((.7, 2.6, .78), .40)
    RK = A.Rock((2.1, 2.6, .78), .55, 3, hat=True)
    b = A.burghi()
    PU = W.Dots(90, (.60, .80, .50), .5, "pu")
    d = np.random.default_rng(3).random((90, 4))
    LT = [l for l in bpy.data.objects if l.type == "LIGHT" and l.data.type == "SPOT"]
    E0 = [l.data.energy for l in LT]
    A.key(.55, (0, 1.6, 1.2))

    def anim(t, lt, u):
        for i, l in enumerate(LT):
            l.data.energy = E0[i] * (u > .03 + .035 * i)
        tn = ease(seg(u, .56, .74))
        s = math.sin(lt * 8)
        va(lt, (.6 * math.sin(lt * 2), 0))
        V_.rotation_euler = (0, .05 * s * (tn < 1), PI * tn)
        V_.location.z = .62 + .03 * math.sin(lt * 3)
        G.act(lt, (.5, 0))
        G.E.rotation_euler.z = PI * tn
        CO.act(lt, (.4 * math.sin(lt), 0))
        CO.E.rotation_euler.z = PI * tn
        RK.act(lt, (-.4, 0))
        RK.E.rotation_euler = (0, .05 * math.sin(lt * 14) * (0 < tn < 1), PI * tn)
        x = lerp(-2.0, 1.4, ease(u))
        bu(T, t, lt, b, x, 1.25, lerp(2.6, .4, ease(seg(u, .72, .86))), z=.03 * abs(s), look=(0, .1), wide=.6, brow=1., tilt=.06 * s, arms=(1.5 + .5 * s, 1.5 - .5 * s), blink=9)
        cam((lerp(-1.9, 1.0, ease(u)), lerp(-1.9, -2.3, u), lerp(1.0, 1.6, u)), (lerp(-.8, .25, ease(u)), 2.2, lerp(1.15, 1.10, u)), 21, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_saucer(S, T):
    """This is a ship from space; a writer of fantasy stories wrote about it. The saucer hums, the pilot greets with a tiny suitcase; Ziad pulls a string: behind it a page of a story opens like a stage; ink letters run round the pilot."""
    hall(.8)
    V_, va = visitor((-.25, 1.9, 1.05))
    V_.scale = (1.25,) * 3
    # the open book behind it
    BO = K.empty("bk", (-.25, 2.75, 0))
    PG = []
    for s in (-1, 1):
        o = M.sheet("pg", 26, 4, (lambda s_: lambda a, b_: (s_ * 1.25 * a, -.20 * math.sin(PI * a) * .6, .25 + 1.9 * b_))(s), A.PAPER(), BO)
        PG.append(o)
        for r in range(11):
            w_ = .42 if r % 4 != 3 else .26
            K.prim("cube", "tx", A.INK(), BO, loc=(s * .62 - (.42 - w_), -.150, 1.95 - .15 * r), scale=(w_, .003, .016), size=2)
    K.prim("cube", "cv", A.RUST(), BO, loc=(0, .06, 1.2), scale=(1.32, .02, 1.02), size=2, bevel=.02)
    IN = [K.prim("cube", "ik", A.INK(), None, scale=(.022, .004, .035), size=2) for _ in range(40)]
    q = np.random.default_rng(5).random((40, 4))
    z = A.ziad((1.25, 1.55, 0), -.55)
    A.key(.8, (0, 1.6, 1.3))

    def anim(t, lt, u):
        s = math.sin(lt * 2.5)
        k = ease(seg(u, .02, .30))
        BO.scale = (max(.02, k), 1, 1)
        V_.location, V_.rotation_euler = (-.25 + .05 * s, 1.85, 1.02 + .06 * math.sin(lt * 3.1)), (.05 * s, .08 * math.sin(lt * 2), 0)
        va(lt, (.8 * math.sin(lt * 1.3), .2), .5 * abs(math.sin(lt * 5)) * (u < .3))
        for i, o in enumerate(IN):
            a = lt * (.9 + .3 * q[i, 0]) + i * 2 * PI / 40
            r = lerp(2.2, 1.02 + .10 * q[i, 1], ease(seg(u, .25, .55)))
            o.location = (-.25 + r * math.cos(a), 1.85 + .55 * math.sin(a), 1.15 + .14 * math.sin(a * 2 + i) + .3 * (q[i, 2] - .5))
            o.rotation_euler = (0, a * 2, a)
            o.scale = (max(1e-4, seg(u, .25, .40)) * .022, .004, .035 * (.4 + q[i, 3]))
        zi(T, t, z, None, (-.34, -.42, 1.28 + .05 * s, -1.9, .1), 1., brows=.6, yaw=-.35, pitch=.05, blink=lt - 2.2)
        cam((lerp(1.1, -.75, ease(u)), lerp(-1.2, -.95, u), lerp(1.0, 1.6, u)), (lerp(.25, .20, u), 1.8, 1.25), 23, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_grill(S, T):
    """You! Why did you knock down the wood? Answer! Burghi's nose on the glass dome, the lamp in his claw; the green pilot gets smaller and smaller, shows an empty suitcase, then a holiday picture."""
    hall(.35, False)
    V_, va = visitor((.38, 1.45, .95))
    V_.scale = (1.45,) * 3
    b = A.burghi()
    LM = K.empty("lm", (0, 0, 0))
    V.lathe("lm", [(.09, 0), (.07, .08), (.03, .14), (.03, .24), (0, .24)], A.BRASS(), LM, n=40)
    K.prim("cylinder", "lm", A.AMBER(3.), LM, loc=(0, 0, .0), radius=.08, depth=.01, vertices=40)
    l = K.light("SPOT", (0, 0, 0), 75, (1, .84, .46), .04, (0, 0, 0), None, 46, .5)
    PC = K.empty("pc", (0, 0, 0))
    K.prim("cube", "pc", A.PAPER(), PC, scale=(.10, .004, .075), size=2)
    K.prim("cube", "pc", R.mat("pca", (.60, .34, .06), .7), PC, loc=(0, -.006, .012), scale=(.088, .002, .052), size=2)
    K.prim("uv_sphere", "pc", R.mat("pcb", (.80, .52, .10), .7), PC, loc=(.04, -.009, .035), scale=(.020, .003, .020), segments=20, ring_count=12)
    K.mesh("pc", [(-.08, -.010, -.035), (-.03, -.010, .025), (.0, -.010, -.01), (.02, -.010, .01), (.06, -.010, -.035)], [(0, 1, 2, 3, 4)], A.LEAF(), PC, smooth=False)
    A.key(.8, (.1, 1.3, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 4)
        k = ease(seg(u, .02, .30))
        bu(T, t, lt, b, lerp(-1.1, -.46, k), 1.25, .80, z=.14 + .05 * k, look=(.5, -.1), wide=.5, brow=1.1, tilt=.14 * k + .03 * s, nod=.05, arms=(1.3, 2.15 + .1 * s), blink=9)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        LM.location = h + Vector((.0, 0, .08))
        tg = Vector((.38, 1.35, 1.45))
        d = (tg - LM.location).normalized()
        LM.rotation_euler = (-d).to_track_quat("Z", "Y").to_euler()
        l.location, l.rotation_euler = LM.location + d * .05, d.to_track_quat("-Z", "Y").to_euler()
        V_.location = (.38 + .012 * math.sin(lt * 34), 1.45, .92)
        V_.rotation_euler = (0, .10 * k, -.35)
        va(lt, (-.9, .3), .8 * (u > .55))
        g = ease(seg(u, .55, .70))
        bpy.data.objects["vp"].scale = (1 - .25 * k * (1 - g),) * 3
        PC.location = V_.matrix_basis @ Vector((-.02, -.36, .34)) if g > .02 else (0, -50, 0)
        PC.rotation_euler, PC.scale = (0, .1 * s, -.35), (1.5 * g + 1e-4,) * 3
        cam((lerp(.95, -.25, ease(u)), lerp(-.75, -.60, u), lerp(1.15, 1.55, u)), (.03, 1.35, lerp(1.28, 1.34, u)), 25, roll=lerp(-.09, .08, u))
        return {}
    return anim


def s_book(S, T):
    """There is no proof against him; he is from a story. Ziad opens a book; the saucer becomes flat as paper, folds up, wing to wing, and flutters between the pages; the book shuts; one antenna still looks out."""
    hall(.7)
    V_, va = visitor((0, 0, 0))
    z = A.ziad((.0, 1.75, 0), 0)
    BK = K.empty("bk", (0, 0, 0))
    CV = []
    for s in (-1, 1):
        e = K.empty("cv", (0, 0, 0), BK)
        K.prim("cube", "cv", A.RUST(), e, loc=(s * .17, 0, 0), scale=(.17, .23, .010), size=2, bevel=.004)
        K.prim("cube", "cv", A.PAPER(), e, loc=(s * .165, 0, .020), scale=(.158, .215, .014), size=2)
        for r in range(7):
            K.prim("cube", "cv", A.INK(), e, loc=(s * .165, .15 - .05 * r, .0345), scale=(.12, .007, .0008), size=2)
        CV.append((e, s))
    AN = K.tube("an", [(0, 0, .02), (.03, .23, .03), (.05, .32, .04)], .006, R.mat("vgr", (.24, .42, .04), .35, coat=.6, sss=.2), BK)
    AB = K.prim("uv_sphere", "an", A.RUST(), BK, loc=(.05, .33, .04), radius=.018, segments=16, ring_count=10)
    b = A.burghi()
    A.key(1.0, (0, 1.4, 1.2))

    def anim(t, lt, u):
        f = ease(seg(u, .10, .60))
        sh = ease(seg(u, .60, .70))
        s = math.sin(lt * 4)
        BK.location, BK.rotation_euler = (.0, 1.18, 1.05 + .02 * s), (.55, 0, 0)
        for e, q in CV:
            e.rotation_euler.y = q * (-.12 - 1.40 * sh)
        for o in (AN, AB):
            o.hide_render = sh < .5
        P = Vector((-1.0, 1.25, 1.75)).lerp(Vector((0, 1.13, 1.14)), f) + Vector((.25 * math.sin(f * 9), 0, .22 * math.sin(PI * f)))
        V_.location = P if sh < .9 else (0, -50, 0)
        k = (1 - .78 * f) * .95
        V_.scale = (k, k * (1 - .9 * seg(f, .2, .5)), k)
        V_.rotation_euler = (.55 * f, .5 * math.sin(f * 14) * (1 - f), 0)
        va(lt, (.5, .3), .8)
        g = Vector((0, 1.18, 1.05 + .02 * s))
        zi(T, t, z, A.grip(z, g + Vector((.25 - .12 * sh, .03, -.05)), -1.2, .8), A.grip(z, g + Vector((-.25 + .12 * sh, .03, -.05)), -1.2, .8), 1., brows=.4, yaw=-.3 * (1 - f), pitch=.18, lean=.03, blink=lt - 2.6)
        bu(T, t, lt, b, .95, 1.45, -.5, z=.08, look=(-.7, -.1), wide=1., brow=-.5, tilt=.06 * s, arms=(1.2, 1.2), blink=lt - 1.4)
        cam((lerp(-1.0, .55, ease(u)), lerp(-1.0, -.75, u), lerp(1.4, 1.75, u)), (lerp(-.05, .15, u), 1.4, lerp(1.35, 1.24, u)), 24, roll=lerp(.07, -.07, u))
        return {}
    return anim


def s_smell(S, T):
    """Go away! And you, what is this smell? Burghi sweeps the saucer's glitter away with his bowler, sniffs, one eye waters; his tie curls up; behind him the cloud grows over the whole wall."""
    hall(.8)
    G = Gas((.95, 2.35, 1.25), 2400, .62)
    b = A.burghi()
    WV = W.Dots(300, (.50, .55, .08), .2, "wv")
    q = np.random.default_rng(4).random((300, 4))
    CP = K.empty("cp", (0, 0, 0))
    K.prim("cube", "cp", A.WOOD(), CP, scale=(.022, .010, .075), size=2, bevel=.004)
    K.prim("cube", "cp", A.WOOD(), CP, loc=(.030, 0, 0), rot=(0, .10, 0), scale=(.022, .010, .075), size=2, bevel=.004)
    A.key(1.0, (0, 1.5, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 5)
        g = ease(seg(u, .34, .95))
        G.E.scale = (.75 + .55 * g,) * 3
        G.E.location = (lerp(1.15, .55, g), 2.45, 1.30 + .05 * math.sin(lt * 2))
        G.act(lt, (-.6, -.3), 0., .75)
        f = (lt * .5 + q[:, 0]) % 1
        x = .7 - .85 * f
        WV.set(np.column_stack([x, 2.0 - .85 * f + .05 * (q[:, 2] - .5), 1.35 + .10 * np.sin(f * 12 - lt * 4) + .06 * (q[:, 1] - .5)]), (.004 + .010 * q[:, 3]) * (u > .3) * np.sin(PI * f) + 1e-5)
        sn = max(0, math.sin(lt * 16)) * (.40 < u < .66)
        tn = ease(seg(u, .26, .38))
        c = ease(seg(u, .74, .82))
        bu(T, t, lt, b, -.40, 1.40, lerp(-.55, .35, tn), z=.10 + .03 * sn, look=(lerp(-.6, .8, tn), 0), wide=.7 - .35 * c, brow=lerp(.9, -.6, tn), nod=-.10 * sn, tilt=.05 * s + .15 * c, arms=(lerp(2.2 + .4 * s, 1.2, tn), 1.3 + 1.0 * c), blink=lt - 2.6)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        CP.location = H @ Vector((.0, -.34, .17)) if c > .3 else (0, -50, 0)
        CP.rotation_euler = (0, 0, .35)
        cam((lerp(-1.3, .30, ease(u)), lerp(-1.05, -1.35, u), lerp(1.55, 1.25, u)), (lerp(-.15, .05, u), 1.6, 1.28), 23, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_gas(S, T):
    """This is gas; they said: it came out of the earth and caught fire. A doll's theatre on the table: a wood of paper; from a crack the green cloud comes up; one spark: whoosh; amber flames over the paper trees."""
    hall(.35, False)
    TB = K.prim("cube", "tb", A.WOOD(), None, loc=(0, 1.6, .60), scale=(1.5, .62, .05), size=2, bevel=.02)
    for s in (-1, 1):
        o = M.sheet("ct", 40, 4, (lambda s_: lambda a, b_: (s_ * (1.42 - .42 * a), 1.10 + .035 * math.sin(a * 26), .65 + 1.35 * b_))(s), R.mat("crt2", (.36, .045, .012), .9, bump=.4, bscale=40), None)
    K.prim("cube", "ct", A.BRASS(), None, loc=(0, 1.08, 2.04), scale=(1.5, .05, .06), size=2, bevel=.02)
    K.prim("cube", "ct", R.mat("cts", (.10, .22, .12), .9), None, loc=(0, 2.2, 1.35), scale=(1.5, .02, .75), size=2)
    pg = [R.mat("pt%d" % i, c, .9) for i, c in enumerate(((.08, .24, .06), (.13, .30, .07), (.05, .17, .07)))]
    q = random.Random(4)
    for i in range(26):
        x, y = q.uniform(-.95, .95), 1.35 + .75 * q.random()
        if abs(x) < .14 and y < 1.75:
            continue
        h = q.uniform(.40, .72)
        K.mesh("pt", [(x - .13 * h * 1.6, y, .66 + .12 * h), (x, y, .66 + h), (x + .13 * h * 1.6, y, .66 + .12 * h)], [(0, 1, 2)], pg[i % 3], None, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .012
        K.prim("cube", "pt", A.WOOD(), None, loc=(x, y, .67), scale=(.012, .006, .05), size=2)
    K.prim("uv_sphere", "ck", A.BLACK(), None, loc=(0, 1.42, .655), scale=(.13, .03, .006), segments=30, ring_count=12)
    G = Gas((0, 1.5, .8), 1500, .62)
    FI = W.Dots(1600, (1, .36, .03), 1.6, "fi")
    d = np.random.default_rng(3).random((1600, 4))
    l = K.light("POINT", (0, 1.3, 1.1), 0, (1, .50, .13), .2)
    SK = K.prim("uv_sphere", "sk", K.pbr("spk", (1, .8, .3), .4, emit=(1, .75, .25), es=6.), None, radius=.016, segments=16, ring_count=10)
    z = A.ziad((1.62, 1.55, 0), -.85)
    A.key(.75, (0, 1.4, 1.2))

    def anim(t, lt, u):
        r = ease(seg(u, .08, .46))
        fr = seg(u, .60, .66)
        G.E.location = (.04 * math.sin(lt * 3), 1.46, lerp(.66, 1.25, r))
        G.E.scale = (max(1e-3, .56 * r * (1 - fr)),) * 3
        G.act(lt, (0, .4), .3, .5 - .5 * (u > .54))
        p = seg(u, .50, .60)
        SK.location = Vector((.95, 1.2, 1.75)).lerp(Vector((.05, 1.42, 1.30)), p) + Vector((0, 0, .15 * math.sin(PI * p))) if 0 < p < 1 else (0, -50, 0)
        g = ease(seg(u, .60, .74))
        f = (lt * 1.3 + d[:, 0]) % 1
        x = (d[:, 1] - .5) * 2.0 * g
        FI.set(np.column_stack([x + .03 * np.sin(lt * 9 + f * 8), 1.40 + .7 * d[:, 2], .70 + (.25 + .75 * d[:, 3]) * f * g * (1.1 - .5 * np.abs(x))]), .021 * (1 - f) ** 1.1 * g * (.4 + d[:, 3]) + 1e-5)
        l.data.energy = 70 * g * (1 + .2 * math.sin(lt * 13)) + 260 * math.exp(-((u - .62) / .02) ** 2)
        s = math.sin(lt * 3)
        zi(T, t, z, None, (-.30, -.48, 1.34 + .06 * s, -1.8, .2), 1., brows=.5, yaw=-.35, pitch=.12, blink=lt - 1.8)
        cam((lerp(-1.0, .5, ease(u)), lerp(-1.55, -1.25, u), lerp(1.25, 1.65, u)), (lerp(.05, .20, u), 1.5, 1.22), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_swear(S, T):
    """It was not me! I swear it was not me! All look at Burghi: Ziad, the cloud, the comet and the stone with the hat lean away from him with held noses; he points at the cloud."""
    hall(.9)
    G = Gas((-1.35, 2.45, 1.25), 1800, .58)
    CO = A.Comet((-.45, 2.75, 1.42), .33)
    RK = A.Rock((.62, 2.75, 1.32), .48, 3, hat=True)
    z = A.ziad((1.45, 2.2, 0), -.45)
    b = A.burghi()
    A.key(1.1, (0, 1.3, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 9)
        bk = ease(seg(u, .06, .24))
        G.act(lt, (.8, -.4), .2, .2)
        G.E.location.x = -1.35 - .15 * bk
        CO.act(lt, (.3, -.8))
        CO.E.rotation_euler = (-.25 * bk, -.15 * bk, 0)
        RK.act(lt, (-.4, -.8), .1, .1)
        RK.E.rotation_euler = (-.22 * bk, .18 * bk, 0)
        zi(T, t, z, None, (.02, -.20, 1.50, -2.3, .9), bk, brows=.7, yaw=-.45, pitch=.12, lean=-.06, blink=lt - 1.6)
        pt = ease(seg(u, .55, .66))
        bu(T, t, lt, b, .02 * s, 1.15, .25 * s * (1 - pt) - .45 * pt, z=.05 + .04 * abs(s), look=(.7 * math.sin(lt * 5) * (1 - pt) - .7 * pt, .1), wide=1.15, brow=-.8, tilt=.07 * s, arms=(lerp(1.7 + .5 * s, 2.0, pt), 1.7 - .5 * s), blink=9)
        cam((lerp(.75, -.55, ease(u)), lerp(-1.6, -1.25, u), lerp(1.05, 1.5, u)), (0, 1.7, lerp(1.20, 1.24, u)), 21, roll=lerp(-.08, .08, u))
        return {}
    return anim


def s_sky(S, T):
    """But people saw the fire come from the sky, not from the earth. Ziad turns a picture with a crank: the crack below is painted over, from above a ball of fire; the cloud blushes, creeps out by the door."""
    hall(.8, False)
    PN = K.empty("pn", (-.55, 2.55, 1.35))
    K.prim("cube", "pn", R.mat("pnb", (.22, .30, .13), .9), PN, scale=(.95, .02, .72), size=2)
    A.frame([(-.95, -.02, -.72), (.95, -.02, -.72), (.95, -.02, .72), (-.95, -.02, .72), (-.95, -.02, -.72)], .045, A.WOOD(), PN)
    HI = K.mesh("hi", [(-.93, -.03, -.68), (.93, -.03, -.68), (.93, -.03, -.36), (.4, -.03, -.26), (-.2, -.03, -.40), (-.93, -.03, -.30)], [(0, 1, 2, 3, 4, 5)], R.mat("pt2", (.05, .17, .07), .9), PN, smooth=False)
    for i in range(15):
        x = -.86 + .123 * i
        h = .28 + .08 * (i % 3)
        z0 = -.42 + .05 * math.sin(i)
        K.mesh("tr", [(x - .06, -.045, z0), (x, -.045, z0 + h), (x + .06, -.045, z0)], [(0, 1, 2)], R.mat("pt%d" % (i % 3), ((.08, .24, .06), (.13, .30, .07), (.05, .17, .07))[i % 3], .9), PN, smooth=False)
    FB = K.empty("fb", (0, 0, 0), PN)
    K.prim("uv_sphere", "fb", K.pbr("fbp", (1, .55, .12), .5, emit=(1, .50, .10), es=2.6), FB, scale=(.10, .03, .10), segments=40, ring_count=22)
    TL = W.Dots(260, (1, .42, .05), 1.6, "tl", PN)
    q = np.random.default_rng(3).random((260, 4))
    MN = [A.Man((-1.35 + .62 * i, 1.75, -.35), PI + .3 * (1 - i), coat=((.30, .16, .04), (.06, .15, .07), (.36, .12, .03))[i], hat=("ear", "scarf", "ear")[i], beard=None, s=.85) for i in range(3)]
    G = Gas((1.0, 2.0, 1.15), 1500, .5)
    z = A.ziad((.72, 2.1, 0), -.35)
    A.key(1.0, (0, 1.8, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .12, .62))
        p = Vector((.75, -.06, .62)).lerp(Vector((-.30, -.06, -.02)), k)
        FB.location = p
        f = q[:, 0]
        TL.set(np.column_stack([p.x + 1.05 * f * k + .10 * (q[:, 1] - .5) * (1 + f), np.full(260, -.05), p.z + .64 * f * k + .10 * (q[:, 2] - .5) * (1 + f)]), (.008 + .024 * q[:, 3]) * (1 - f) * (k > .02) + 1e-5)
        for i, P in enumerate(MN):
            pt = ease(seg(u, .25 + .08 * i, .40 + .08 * i))
            P.arm(1 if i != 1 else -1, ((1 if i != 1 else -1) * .30, -.34 * pt - .06, .8 + .78 * pt))
            P.H.rotation_euler = (-.18, 0, .1 * math.sin(lt * 2 + i))
        g = ease(seg(u, .55, 1))
        G.E.location = (1.45 + 1.4 * g, 1.65, .95 + .04 * math.sin(lt * 3))
        G.act(lt, (-.7 + 1.4 * g, -.6), .1, .8)
        s = math.sin(lt * 3)
        zi(T, t, z, A.grip(z, PN.location + Vector((p.x + .30, -.22, p.z - .02)), -1.6, .3), None, ease(seg(u, .05, .2)), brows=.4, yaw=.25, pitch=.0, blink=lt - 2.0)
        cam((lerp(.95, -.35, ease(u)), lerp(-.95, -1.15, u), lerp(1.2, 1.5, u)), (lerp(-.15, .10, u), 2.2, 1.28), 23, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_two(S, T):
    """Two are left. One is wet, and one wears a hat! The comet drips a puddle on the chequered floor, Burghi skates in it; the stone does not move an eyelid; he lifts the hat with one claw: under it a smaller hat."""
    hall()
    CO = A.Comet((-.85, 2.35, 1.05), .50)
    RK = A.Rock((.95, 2.35, 1.0), .66, 3, hat=True)
    HA = bpy.data.objects["ash"]
    h2 = K.empty("h2", (.06, 0, .80), RK.E)
    V.lathe("ah", [(.40, .02), (.41, .04), (.25, .03), (.24, .16), (.20, .24), (0, .24)], R.mat("a_ha2", (.42, .14, .02), .9, bump=.4, bscale=30), h2, n=50)
    PD = K.prim("cylinder", "pd", A.WATER(), None, loc=(-.75, 1.75, .012), radius=1, depth=.006, vertices=80)
    DR = W.Dots(60, (.60, .85, .55), .4, "dr")
    q = np.random.default_rng(3).random((60, 4))
    b = A.burghi()
    A.key(1.1, (0, 1.7, 1.2))
    hz = HA.location.z

    def anim(t, lt, u):
        CO.act(lt, (.6 * math.sin(lt * 1.6), -.3))
        CO.E.location.z = 1.05 + .03 * math.sin(lt * 2)
        PD.scale = (.35 + .45 * u, .25 + .35 * u, 1)
        f = (lt * 1.1 + q[:, 0]) % 1
        an = 6.283 * q[:, 1]
        DR.set(np.column_stack([-.85 + .32 * np.cos(an), 2.30 + .32 * np.sin(an) - .3 * f, .65 - .64 * f * f]), .008 + .010 * q[:, 3])
        k = ease(seg(u, .30, .56))
        s = math.sin(lt * 9)
        sl = math.sin(PI * seg(u, .10, .34))
        x = lerp(-.95, .30, k)
        bu(T, t, lt, b, x, 1.35, lerp(.3, -.5, k) + .5 * math.sin(lt * 7) * sl, z=.03 + .16 * ease(seg(u, .52, .66)), look=(lerp(-.4, .6, k), .3 * k), wide=.8 + .3 * (u > .75), brow=.3 - .8 * (u > .75), tilt=.28 * math.sin(lt * 8) * sl, arms=(1.6 + .8 * sl * s, lerp(1.6, 2.35, ease(seg(u, .56, .68)))), blink=9)
        li = ease(seg(u, .66, .80))
        HA.location = (.06 - .35 * li, -.25 * li, hz + .75 * li)
        HA.rotation_euler = (-.05, .14 - .5 * li, 0)
        RK.act(lt, (-.7 * k, .1), 0., .45)
        cam((lerp(-1.3, .75, ease(u)), lerp(-1.5, -1.1, u), lerp(.95, 1.55, u)), (lerp(-.45, .45, ease(u)), 2.0, lerp(1.05, 1.22, u)), 22, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_apart(S, T):
    """A comet of ice and dust, and an asteroid of stone. Ziad cuts both open like fruit: in the comet ice, holes and dust; in the stone nothing but stone with metal grains; steam rises from the one, sparks from the other."""
    A.air("dusk", .5)
    K.prim("cube", "tb", A.WOOD(), None, loc=(0, 1.35, .62), scale=(1.4, .55, .05), size=2, bevel=.02)
    K.prim("cube", "wl", R.mat("hlg", (.045, .16, .075), .6, coat=.3), None, loc=(0, 3.4, 1.8), scale=(6, .05, 2.2), size=2)
    ice = R.mat("cmi", (.42, .58, .42), .18, bump=.7, bscale=7, col2=(.22, .24, .13), cscale=3, coat=.8, sss=.2)
    out = R.mat("cmo", (.085, .075, .04), .9, bump=1., bscale=6)
    gr = R.mat("asi", (.24, .18, .11), .85, bump=.8, bscale=11, col2=(.34, .24, .12), cscale=5)
    HF = []
    q = random.Random(3)
    for k, (cx, mo, mi) in enumerate(((-.62, out, ice), (.62, A.STONE(), gr))):
        for s in (-1, 1):
            e = K.empty("hf", (cx, 1.3, .98))
            o = K.prim("ico_sphere", "hf", mo, e, radius=.33, subdivisions=6)
            o.data.materials.append(mi)
            for v in o.data.vertices:
                c = v.co.normalized()
                r = .33 * (1 + .16 * K.fbm(c.x * 1.6 + k * 5, c.y * 1.6, c.z * 1.6, 4))
                p = c * r
                if p.x * s < 0:
                    p = Vector((.012 * K.fbm(p.y * 14 + k, p.z * 14, 2, 2) * s, p.y, p.z))
                v.co = p
            for p in o.data.polygons:
                if abs(p.center.x) < .02:
                    p.material_index = 1
            for i in range(26 if k else 16):
                a, r = q.uniform(0, 6.3), .27 * math.sqrt(q.random())
                y, z_ = r * math.cos(a), r * math.sin(a)
                if k:
                    K.prim("ico_sphere", "gn", A.BRASS() if i % 3 else A.STEEL(), e, loc=(0, y, z_), radius=q.uniform(.006, .017), subdivisions=2)
                else:
                    K.prim("uv_sphere", "gn", A.BLACK(), e, loc=(0, y, z_), scale=(.010, q.uniform(.012, .040), q.uniform(.010, .028)), segments=18, ring_count=12)
            HF.append((e, s, cx, k))
    ST = W.Dots(320, (.66, .80, .56), .3, "st")
    d = np.random.default_rng(3).random((320, 4))
    WR = K.tube("wr", [(0, 0, 0)] * 3, .006, A.STEEL(), None)
    z = A.ziad((0, 2.15, 0), 0)
    K.light("AREA", (-1.6, -.6, 2.6), 170, (1, .80, .46), 1.0, (0, 1.3, 1)).visible_glossy = False
    K.light("AREA", (1.9, .2, 2.2), 80, (.55, 1, .70), 1.0, (0, 1.3, 1)).visible_glossy = False

    def anim(t, lt, u):
        for e, s, cx, k in HF:
            g = ease(seg(u, (.16, .52)[k], (.32, .68)[k]))
            e.location = (cx + s * .27 * g, 1.3 - .05 * g, .99)
            e.rotation_euler = (0, 0, s * 1.18 * g)
        f = (lt * .5 + d[:, 0]) % 1
        ST.set(np.column_stack([-.62 + .5 * (d[:, 1] - .5) + .10 * np.sin(f * 7 + 6 * d[:, 3]), 1.28 + .2 * (d[:, 2] - .5), 1.05 + .75 * f]), (.004 + .009 * d[:, 3]) * (1 - f) * (u > .20) + 1e-5)
        w = u < .42
        cx = -.62 if w else .62
        p = seg(u, .06, .18) if w else seg(u, .42, .54)
        a, b_ = Vector((cx - .02, .95, lerp(1.55, 1.0, p))), Vector((cx + .02, 1.72, lerp(1.62, 1.05, p)))
        mx = lerp(-.62, .62, ease(seg(u, .34, .46)))
        A.pts(WR, [Vector((mx, 1.0, a.z)), Vector((mx, 1.35, a.z + .02)), Vector((mx, 1.68, b_.z))])
        s = math.sin(lt * 3)
        z.location.x = .55 * mx
        zi(T, t, z, A.grip(z, (mx - .02, 1.68, b_.z + .02), -1.3, .9) if mx < 0 else (-.34, -.34, 1.10 + .04 * s, -1.2, .1), A.grip(z, (mx + .02, 1.68, b_.z + .02), -1.3, .9) if mx >= 0 else (.34, -.34, 1.10 + .04 * s, -1.2, .1), 1., brows=.3, yaw=.2 * (1 if mx < 0 else -1), pitch=.25, lean=.08, blink=lt - 2.1)
        cam((lerp(-.75, .65, ease(u)), lerp(-.75, -.60, u), lerp(1.75, 1.60, u)), (lerp(-.25, .25, ease(u)), 1.5, lerp(1.10, 1.12, u)), 25, roll=lerp(-.06, .07, u))
        return {}
    return anim


def s_liar(S, T):
    """And which of them is the liar? Nose to nose: the comet and the stone point at each other with their eyes; Burghi's face comes up between them like the sun, looks left, looks right; sweat, a drop of water, a grain of sand."""
    hall(.7, False)
    CO = A.Comet((-.62, 1.35, 1.22), .44)
    RK = A.Rock((.66, 1.35, 1.20), .52, 3, hat=True)
    b = A.burghi()
    A.key(1.0, (0, 1.2, 1.3))

    def anim(t, lt, u):
        s = math.sin(lt * 3)
        tn = ease(seg(u, .55, .70))
        CO.E.rotation_euler = (0, .06 * s, lerp(.75, .25, tn))
        RK.E.rotation_euler = (0, .03 * s, lerp(-.75, -.25, tn))
        CO.act(lt, (lerp(.8, .2, tn), .1))
        RK.act(lt, (lerp(-.8, -.2, tn), .1), 0., .25)
        k = ease(seg(u, .02, .28))
        bu(T, t, lt, b, .01, 1.85, 0, z=lerp(-.75, .16, k), look=(.95 * math.sin(lt * 3.4), 0), wide=.6, brow=.6 * math.sin(lt * 3.4), tilt=.10 * math.sin(lt * 1.7), arms=(1.6, 1.6), blink=lt - 2.2)
        cam((lerp(.40, -.32, ease(u)), lerp(-1.05, -.50, ease(u)), lerp(1.05, 1.40, u)), (.01, 1.5, 1.27), 25, roll=lerp(.10, -.08, u))
        return {}
    return anim
