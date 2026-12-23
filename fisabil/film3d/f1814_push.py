"""FILM 18, scene 14: the small push (DART).

Lines: 0 B do we just wait until the next one falls on my head? | 1 Z no; for the first time in history we can push! | 2 B push / pay what? I pay nothing! | 3 Z we push the stone, Burghi! They sent a small craft to collide with a far asteroid | 4 B they hit it... on purpose?! |
5 Z yes; it was no danger to us; a test | (three, two, one: a silent bloom of dust) | 6 B did it move? | 7 Z its orbit became shorter by more than half an hour! | 8 B a small box moved a mountain! | 9 Z and if we push early, a small touch is enough to pass far from us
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
SOURCES = [(1, 1, "NASA"), (3, 3, "NASA"), (5, 5, "NASA"), (7, 7, "NASA")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_target)), dict(t0=w(1) - .3, f=live(s_peak)), dict(t0=w(2) - .3, f=live(s_wallet)), dict(t0=w(3) - .3, f=live(s_launch)), dict(t0=w(3) + .5 * (e(3) - w(3)), f=live(s_craft)),
            dict(t0=w(4) - .3, f=live(s_billiard)), dict(t0=w(5) - .3, f=live(s_waltz)), dict(t0=e(5) + .05, f=live(s_hit)), dict(t0=w(6) - .3, f=live(s_level)), dict(t0=w(7) - .3, f=live(s_dial)),
            dict(t0=w(8) - .3, f=live(s_mountain)), dict(t0=w(9) - .3, f=live(s_early))]


def space(k=1., n=900, seed=3):
    K.world((.008, .016, .014), 1)
    d = np.random.default_rng(seed).random((n, 4))
    SR = W.Dots(n, (1, .92, .72), 1.6, "sr")
    a, b_ = 6.283 * d[:, 0], np.arcsin(2 * d[:, 1] - 1)
    SR.set(np.column_stack([80 * np.cos(a) * np.cos(b_), 80 * np.sin(a) * np.cos(b_), 80 * np.sin(b_)]), .04 + .15 * d[:, 2] ** 4)
    d2 = np.random.default_rng(seed + 1).random((700, 4))
    DU = W.Dots(700, (.75, .42, .12), .5, "du")
    x = -70 + 140 * d2[:, 0]
    DU.set(np.column_stack([x, 70 + 4 * d2[:, 1], .35 * x + 9 + 14 * (d2[:, 2] - .5) * d2[:, 3]]), .05 + .22 * d2[:, 3] ** 3)


def craft(loc=(0, 0, 0), s=1., par=None):
    """A small golden box with two long rolled out wings; returns (E, wings)."""
    E = K.empty("cr", loc, par)
    E.scale = (s,) * 3
    K.prim("cube", "cr", R.mat("fol", (.62, .33, .05), .25, bump=1.2, bscale=30, coat=.6), E, scale=(.20, .22, .20), size=2, bevel=.02)
    K.prim("cylinder", "cr", A.STEEL(), E, loc=(0, -.25, .02), rot=(PI / 2, 0, 0), radius=.09, depth=.10, vertices=40, bevel=.01)
    K.prim("cylinder", "cr", R.mat("lns", (.02, .05, .035), .02, coat=1.), E, loc=(0, -.305, .02), rot=(PI / 2, 0, 0), radius=.075, depth=.01, vertices=40)
    V.lathe("cr", [(0, .0), (.10, .01), (.14, .05), (.145, .05), (.10, .0), (0, -.02)], A.CREAM(), E, n=40).location = (0, .02, .24)
    WG = []
    for q in (-1, 1):
        e = K.empty("wg", (q * .21, 0, 0), E)
        for i in range(6):
            K.prim("cube", "wg", R.mat("pvl", (.03, .12, .09), .15, coat=1.), e, loc=(q * (.16 + .27 * i), 0, 0), scale=(.125, .012, .15), size=2, bevel=.004)
        for z in (-.16, .16):
            K.tube("wg", [(0, 0, z), (q * .8, 0, z), (q * 1.65, 0, z)], .008, A.BRASS(), e)
        WG.append((e, q))
    return E, WG


def s_target(S, T):
    """Do we just wait until the next one falls on my head? He sits in a folding chair in the middle of a painted target on the moss, a wash tub on his head; the round shadow of something slides over him and stops."""
    A.air("day", 1.)
    A.ground((140, 140), 40, .05, 12)
    A.Wood(130, 12, (-22, 22, 7, 36), h=(3, 5))
    for i, r in enumerate((2.1, 1.6, 1.1, .6)):
        K.prim("cylinder", "tg", (A.CREAM, A.REDB)[i % 2](), None, loc=(0, 2.2, .055 + .004 * i), radius=r, depth=.02, vertices=120)
    for s in (-1, 1):
        K.tube("ch", [(s * .42, 1.95, .06), (s * .42, 2.3, .55), (s * .42, 2.75, 1.45)], .025, A.WOOD(), None)
        K.tube("ch", [(s * .42, 2.75, .06), (s * .42, 2.35, .45), (s * .42, 1.75, .52)], .025, A.WOOD(), None)
    M.sheet("cn", 20, 30, lambda a, b_: (-.42 + .84 * a, 1.78 + .95 * b_, .52 - .16 * math.sin(PI * min(1, b_ * 1.6)) + .92 * max(0, b_ - .42) ** 1.1 * 1.7), R.mat("cnv", (.46, .20, .035), .9, bump=.4, bscale=50), None)
    b = A.burghi()
    H = bpy.data.objects["b_head"]
    TB = K.empty("tb", (0, .02, .70), H)
    V.lathe("tb", [(.42, -.22), (.44, -.22), (.37, .10), (0, .11)], A.STEEL(), TB, n=80)
    for i in (0, 1):
        K.prim("torus", "tb", A.BRASS(), TB, loc=(0, 0, -.16 + .20 * i), major_radius=.425 - .04 * i, minor_radius=.012, major_segments=70)
    SH = A.Rock((0, 0, 0), 1.0, 5, face=False)
    A.key(1.1, (0, 2.1, 1.0))

    def anim(t, lt, u):
        k = ease(seg(u, .15, .62))
        SH.E.location = Vector((-8, -5, 8)).normalized() * 9 + Vector((lerp(-6, 0, k), lerp(2.2 - 1.5, 2.2, k), .9))
        SH.E.rotation_euler = (lt * .5, lt * .3, 0)
        s = math.sin(lt * 9)
        fr = seg(u, .55, .7)
        bu(T, t, lt, b, 0, 2.15, .10 * math.sin(lt * 1.4), z=.28 - .05 * fr, look=(lerp(-.6, 0, k), .9), wide=1. + .1 * fr, brow=-.9, nod=-.18, tilt=.04 * s * fr, arms=(1.2 + .5 * fr, 1.2 + .5 * fr), blink=lt - 1.3)
        TB.rotation_euler = (.03 * s * fr, .05 * math.sin(lt * 2) + .03 * s * fr, 0)
        cam((lerp(1.5, -1.0, ease(u)), lerp(-2.0, -1.6, u), lerp(2.7, 1.9, u)), (0, 2.2, lerp(.98, 1.08, u)), 23, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_peak(S, T):
    """No; for the first time in history we can push! On a mountain needle over the clouds a boulder as big as a house is balanced; Ziad puts one finger on it: it tips, rolls off, and far below the clouds part."""
    A.air("glow", 1.1)
    A.clouds(-4.4, 1., 5, 45, (190, 130))
    K.terrain("pk", A.STONE(), (14, 14), 170, lambda x, y: -.03 - 5.5 * max(0, (math.hypot(x + .1, y) - 1.7 - .5 * K.fbm(x, y, 3, 3)) / 1.5) ** 1.2 + .06 * K.fbm(x * 2, y * 2, 5, 3) + .42 * math.exp(-((x - .6) ** 2 + y * y) / .05), None).location = (0, 4, 0)
    RK = A.Rock((.55, 4.0, 1.9), 1.55, 7, face=True)
    z = A.ziad((-.95, 3.55, -.02), .9)
    q = random.Random(5)
    for i in range(12):
        x = q.choice((-1, 1)) * q.uniform(9, 30)
        y = q.uniform(18, 60)
        M.chunk(None, q.uniform(2, 4), i, A.STONE(), .35, 4).location = (x, y, -3.0)
    A.key(1.4, (-.3, 3.6, 1.6))

    def anim(t, lt, u):
        k = seg(u, .42, .95) ** 2
        RK.E.location = (.62 + 3.3 * k + .02 * math.sin(lt * 3) * (k == 0), 4.0, 1.86 - 5.0 * k ** 1.6)
        RK.E.rotation_euler = (0, .05 * math.sin(lt * 3) * (k == 0) + 3.2 * k, -.35)
        RK.act(lt, (-.7, -.2), .8 * (k > 0), .5 * (k == 0))
        g = Vector((lerp(-.55, -.42, ease(seg(u, .2, .42))) + .10 * min(1, k * 6), 3.32, 1.42))
        zi(T, t, z, A.grip(z, g, -1.5, .15), None, 1., brows=.6 + .3 * (k > 0), yaw=.35 * (1 - ease(seg(u, .6, .75))) - .2, pitch=.02, lean=.05, blink=lt - 1.1)
        cam((lerp(-2.0, 1.3, ease(u)), lerp(-1.6, -2.5, u), lerp(1.7, 2.7, u)), (lerp(-.1, .7, u), 4, lerp(1.45, .95, u)), 22, roll=lerp(-.09, .09, u))
        return {}
    return anim


def s_wallet(S, T):
    """Pay what? I pay nothing! In Arabic push and pay are one word. He pulls out his purse, turns it over: a moth and a button fall out; behind his back a gold coin drops on the ground; he puts his wheel on it."""
    A.air("dusk", 1.1)
    A.ground((140, 140), 40, .06, 14)
    A.Wood(140, 14, (-20, 20, 6, 34), h=(3, 5))
    b = A.burghi()
    PU = K.empty("pu", (0, 0, 0))
    lm = A.LEATH()
    for s in (-1, 1):
        e = K.empty("ph", (0, 0, 0), PU)
        e.rotation_euler.x = s * .30
        K.prim("cube", "pu", lm, e, loc=(0, s * .012, -.13), scale=(.17, .010, .13), size=2, bevel=.012)
        K.prim("cube", "pu", A.BRASS(), e, loc=(0, s * .014, -.255), scale=(.17, .014, .012), size=2, bevel=.005)
    MW = []
    MO = K.empty("mo", (0, 0, 0))
    K.prim("uv_sphere", "mo", A.WOOD(), MO, scale=(.012, .035, .012), segments=18, ring_count=10)
    for s in (-1, 1):
        e = K.empty("mw", (0, 0, 0), MO)
        K.prim("uv_sphere", "mo", R.mat("mth", (.50, .36, .16), .9, bump=.4, bscale=40), e, loc=(s * .045, 0, 0), scale=(.045, .035, .003), segments=26, ring_count=12)
        MW.append((e, s))
    BT = K.prim("torus", "bt", A.AMBER(), None, major_radius=.030, minor_radius=.012, major_segments=30)
    CO = K.prim("cylinder", "co", A.BRASS(), None, radius=.075, depth=.014, vertices=50, bevel=.004)
    A.key(1.3, (0, 1.6, 1.3))

    def anim(t, lt, u):
        s = math.sin(lt * 11)
        sk = 1 if .22 < u < .60 else 0
        P = Vector((.02, 1.12, 1.04 + .05 * s * sk))
        PU.location, PU.rotation_euler = P, (0, .10 * s * sk, .1)
        f = max(0, u - .28) * 3.0
        MO.location = P + Vector((.10 + .30 * f + .06 * math.sin(lt * 5), -.05, -.28 + .25 * f)) if f > 0 else (0, -50, 0)
        for e, q in MW:
            e.rotation_euler.y = q * .9 * math.sin(lt * 26)
        g = max(0, u - .34) * 3.0
        BT.location = P + Vector((-.06, -.03, -.28 - 1.6 * g * g)) if g > 0 else (0, -50, 0)
        BT.location.z = max(BT.location.z, .10)
        BT.rotation_euler = (g * 9, g * 5, 0) if BT.location.z > .11 else (0, 0, 0)
        c = max(0, u - .60) * 3.2
        cx = Vector((.62, 1.75, max(.10, .95 - 2.4 * c * c)))
        CO.location = cx if c > 0 else (0, -50, 0)
        CO.rotation_euler = (c * 10, 0, c * 4) if cx.z > .11 else (0, 0, 0)
        r = ease(seg(u, .84, .95))
        bu(T, t, lt, b, lerp(.0, .55, r), 1.72, lerp(-.05, .2, r), z=.12, look=(lerp(0, .8, ease(seg(u, .72, .80))) * (1 - r), lerp(-.4, -.8, seg(u, .72, .80)) * (1 - r)), wide=.9 + .2 * (u > .72), brow=lerp(.9, -.6, seg(u, .72, .8)), tilt=.06 * math.sin(lt * 4), arms=(2.0 + .1 * s * sk, 2.0 + .1 * s * sk), blink=lt - 1.2 if u < .7 else 9)
        cam((lerp(-1.0, .9, ease(u)), lerp(-1.4, -1.2, u), lerp(1.2, 1.5, u)), (lerp(0, .22, u), 1.7, lerp(1.12, .95, u)), 24, roll=lerp(.08, -.08, u))
        return {}
    return anim


def s_launch(S, T):
    """We push the stone, Burghi! They sent a small craft... Night on a coast; a slim rocket rises on a pillar of light over palms and still water; the whole bay is gold for a moment."""
    A.air("night", 1.5)
    K.prim("cube", "lk", K.pbr("lkw2", (.02, .075, .055), .05, coat=1.), None, loc=(0, 40, -.06), scale=(90, 60, .05), size=2)
    K.terrain("sh", A.MOSS(), (16, 9), 90, lambda x, y: .28 * math.exp(-(x / 5) ** 2 - (y / 2.4) ** 2) * 2 - .10 + .04 * K.fbm(x, y, 3, 3), None).location = (0, 15, 0)
    RO = K.empty("ro", (0, 15, .5))
    V.lathe("ro", [(0, 0), (.16, 0), (.17, .1), (.17, 2.6), (.19, 2.65), (.19, 3.1), (.12, 3.4), (0, 3.6)], A.CREAM(), RO, n=60)
    for z_ in (.55, 1.9, 2.62):
        K.prim("cylinder", "ro", A.RUST(), RO, loc=(0, 0, z_), radius=.176, depth=.07, vertices=60)
    for i in range(4):
        a = i * PI / 2 + .4
        K.tube("ro", [(.16 * math.cos(a), .16 * math.sin(a), .5), (.30 * math.cos(a), .30 * math.sin(a), .1), (.33 * math.cos(a), .33 * math.sin(a), -.1)], .03, A.STEEL(), RO)
    K.prim("cube", "tw", A.STEEL(), None, loc=(.75, 15.1, 2.2), scale=(.10, .10, 2.0), size=2)
    for i in range(7):
        K.tube("tw", [(.65, 15.0, .5 + .5 * i), (.75, 14.98, .75 + .5 * i), (.85, 15.0, 1.0 + .5 * i)], .018, A.BRASS(), None)
    q = random.Random(6)
    for i in range(16):
        x, y = q.uniform(-6, 6), q.uniform(10.5, 13.2)
        if abs(x) < 1.6:
            continue
        h, le = q.uniform(1.0, 1.9), q.uniform(-.3, .3)
        K.tube("pl", [(x, y, 0), (x + le * .4, y, h * .5), (x + le, y, h)], .045, A.BARK(), None, [1.3, 1, .8])
        for k in range(8):
            a = k * PI / 4 + q.random()
            K.tube("pl", [(x + le, y, h), (x + le + .32 * math.cos(a), y + .32 * math.sin(a), h + .14), (x + le + .60 * math.cos(a), y + .60 * math.sin(a), h - .12)], .045, A.LEAF(), None, [.6, 1, .1])
    FI = W.Dots(7000, (1, .58, .16), 2.2, "fi")
    SM = W.Dots(7000, (.62, .40, .18), .10, "smk")
    d = np.random.default_rng(3).random((7000, 5))
    l = K.light("POINT", (0, 14, 1), 0, (1, .62, .24), .3)

    def anim(t, lt, u):
        k = max(0, u - .10) / .9
        z_ = .5 + 8.5 * k ** 2.0
        sh = .012 * math.sin(lt * 50)
        RO.location = (sh, 15, z_)
        e = d[:, 0]
        on = u > .04
        ln = min(3.4, 5 * max(0, u - .04) * 3)
        FI.set(np.column_stack([sh + (d[:, 1] - .5) * (.18 + .20 * e), 15 + (d[:, 2] - .5) * (.18 + .2 * e), np.maximum(.1, z_ - ln * e)]), (.006 + .024 * (1 - e) * d[:, 3]) * on + 1e-5)
        a = 6.283 * d[:, 1]
        ag = np.clip(u - .04 - .5 * e, 0, 1)
        sp = 5.5 * ag ** .7 * (.3 + d[:, 2])
        SM.set(np.column_stack([sp * np.cos(a), 15 + .5 * sp * np.sin(a), .1 + .5 * sp * d[:, 3] ** 2 + np.where(d[:, 4] < .3, z_ * d[:, 3] * .9, 0)]), (.015 + .075 * ag * d[:, 4]) * (ag > 0) + 1e-5)
        l.location, l.data.energy = (0, 13.6, max(.8, z_ - .6)), 2600 * on * min(1, (u - .04) * 12) * (1 + .1 * math.sin(lt * 37))
        cam((lerp(-2.6, 2.2, ease(u)), lerp(.5, 1.6, u), lerp(1.0, 1.3, u)), (lerp(-.2, .1, u), 15, lerp(2.0, 5.2, ease(u))), 24, roll=lerp(-.07, .07, u))
        return {}
    return anim


def s_craft(S, T):
    """...to collide with a far asteroid. The nose cap opens like a flower; the golden box floats out and unrolls its two long wings; behind it the earth, small and warm."""
    space()
    C_, WG = craft((0, 5, 0), 1.)
    EA = K.prim("uv_sphere", "ea", R.mat("eag4", (.04, .20, .13), .5, coat=.5, bump=.5, bscale=1.2, col2=(.24, .20, .06), cscale=.22), None, loc=(6.5, 26, 3.5), radius=3.4, segments=120, ring_count=70)
    PT = []
    for i in range(5):
        a = i * 2 * PI / 5
        e = K.empty("pt", (0, 5, 0))
        n = K.empty("pn", (0, .75, 0), e)
        e.rotation_euler.y = a
        h = K.empty("pq", (0, 0, .48), n)
        M.sheet("pt", 14, 16, lambda x, y: (.33 * (2 * x - 1) * (1 - y) ** .6 * (1.0), -1.7 * y, -.02 - .46 * y ** 2 + .11 * (1 - (2 * x - 1) ** 2) * (1 - y)), A.CREAM(), h).modifiers.new("t", "SOLIDIFY").thickness = .02
        PT.append((e, h))
    K.light("SUN", (-9, -8, 7), 3.4, (1, .80, .48), .02, (0, 5, 0))
    K.light("AREA", (3, 1, -3), 160, (.45, 1, .75), 2, (0, 5, 0)).visible_glossy = False

    def anim(t, lt, u):
        o = ease(seg(u, .0, .30))
        g = ease(seg(u, .12, .9))
        for e, h in PT:
            h.rotation_euler.x = -1.9 * o
            e.location = (0, 5 + 5.0 * ease(seg(u, .22, 1)), 0)
            e.rotation_euler.x = .0
        C_.location = (0, 5 - 1.4 * g, 0)
        C_.rotation_euler = (.25 + .1 * math.sin(lt), .3 * u, .35 + .3 * u)
        w = ease(seg(u, .34, .78))
        for e, q in WG:
            n = len(e.children)
            for i, c in enumerate(e.children):
                if i < 6:
                    c.location.x = q * (.16 + .27 * i * w)
                else:
                    c.scale.x = max(.06, w)
        EA.rotation_euler.z = lt * .1
        cam((lerp(-2.6, 1.6, ease(u)), lerp(-1.4, -2.6, u), lerp(1.4, .5, u)), (lerp(0, .25, u), 5 - 1.0 * u, .0), 24, roll=lerp(.16, -.08, u))
        return {}
    return anim


def s_billiard(S, T):
    """They hit it... on purpose?! A billiard table floats among the stars; the balls are planets; Burghi with the cue slips, hits: a small golden box ball strikes the stone; it runs over the cloth with frightened eyes and falls into the pocket."""
    space(seed=5)
    TB = K.empty("tb", (0, 3.4, .55))
    K.prim("cube", "tb", R.mat("clt", (.03, .20, .09), .95, bump=.4, bscale=90), TB, scale=(1.9, .95, .05), size=2)
    for p, s in (((0, 1.03, .06), (2.05, .09, .10)), ((0, -1.03, .06), (2.05, .09, .10)), ((1.98, 0, .06), (.09, 1.0, .10)), ((-1.98, 0, .06), (.09, 1.0, .10))):
        K.prim("cube", "tb", A.WOOD(), TB, loc=p, scale=s, size=2, bevel=.03)
    for x in (-1.9, 0, 1.9):
        for y in (-.96, .96):
            K.prim("cylinder", "pk", A.BLACK(), TB, loc=(x, y, .055), radius=.115, depth=.012, vertices=40)
            K.prim("torus", "pk", A.BRASS(), TB, loc=(x, y, .06), major_radius=.118, minor_radius=.014, major_segments=40)
    for i, (x, y, c, c2, r) in enumerate(((.9, .55, (.42, .22, .06), (.25, .11, .03), .13), (1.35, -.5, (.05, .22, .12), (.22, .20, .05), .11), (.35, -.62, (.50, .10, .02), (.32, .05, .01), .09), (-.2, .66, (.60, .46, .20), (.40, .26, .08), .14))):
        K.prim("uv_sphere", "pb", R.mat("plb%d" % i, c, .25, coat=.8, bump=.2, bscale=6, col2=c2, cscale=4), TB, loc=(x, y, .05 + r), radius=r, segments=60, ring_count=36)
    RK = A.Rock((0, 0, 0), .13, 3, par=TB)
    BX = K.prim("cube", "bx", R.mat("fol", (.62, .33, .05), .25, bump=1.2, bscale=30, coat=.6), TB, scale=(.065, .065, .065), size=2, bevel=.012)
    CU = K.tube("cu", [(0, 0, 0), (.8, 0, 0), (1.7, 0, 0)], .022, A.WOOD(), None, [.5, .8, 1.3])
    b = A.burghi()
    A.key(1.5, (0, 3, 1.1))
    K.light("AREA", (0, 3.4, 4.0), 260, (1, .80, .46), 1.6, (0, 3.4, .6)).visible_glossy = False

    def anim(t, lt, u):
        h = .40
        pr = math.sin(seg(u, 0, h - .04) * 3 * PI) * .10
        st = seg(u, h - .04, h)
        k = max(0, u - h)
        bx = lerp(-1.25, -.35, min(1, k / .10))
        BX.location = (bx, -.10, .115)
        BX.rotation_euler = (0, 0, .3 * min(1, k * 10))
        k2 = max(0, u - h - .10)
        f = 1 - math.exp(-k2 * 7)
        fx, fy = lerp(-.20, 1.88, min(1, f * 1.04)), lerp(-.08, .95, min(1, f * 1.04))
        dn = max(0, k2 - .40) * 3
        RK.E.location = (fx, fy, .05 + .125 - min(.5, dn * 1.2) * (f > .93))
        RK.E.rotation_euler = (0, .3 * math.sin(lt * 14) * (0 < k2 < .4), .3)
        RK.act(lt, (-.9 if k2 <= 0 else .8, 0), .2 + .8 * (k2 > 0), .1)
        tip = Vector((-1.36 - .10 + pr * 1. + .12 * st, 3.30, .665 + .05))
        CU.location, CU.rotation_euler = tip, (0, PI + .06, -.0)
        s = math.sin(lt * 6)
        bu(T, t, lt, b, -2.35, 3.75, lerp(.9, .35, ease(seg(u, .55, .7))), z=.10, look=(lerp(.6, .9, u), -.3), wide=.9 + .25 * (u > h), brow=lerp(.6, -.9, seg(u, h, h + .1)), nod=.10 * (u < h), tilt=-.14 * (u < h) + .05 * s, arms=(1.9 + pr, 1.9 + pr if u < h else 2.6 + .1 * s), blink=lt - .8)
        TB.location.z = .55 + .02 * math.sin(lt * 1.6)
        cam((lerp(.3, -1.2, ease(u)), lerp(-1.6, -.8, u), lerp(1.7, 2.5, u)), (lerp(-.85, -.15, ease(u)), 3.4, lerp(.95, .75, u)), 25, roll=lerp(-.10, .09, u))
        return {}
    return anim


def s_waltz(S, T):
    """Yes; it was no danger to us; a test. Two stones waltz round each other in the light of the far sun: a big quiet lady with a feather, a small one who holds a paper number: test."""
    space(seed=7)
    B1 = A.Rock((0, 8, 0), 1.35, 9)
    B2 = A.Rock((0, 8, 0), .42, 4, hat=True)
    fm = R.mat("fth", (.44, .16, .02), .9, bump=.5, bscale=40)
    fe = K.empty("fe", (.25, .1, .84), B1.E)
    for i in range(18):
        s = i / 17
        c = Vector((.10 * s + .25 * s * s, 0, .75 * s))
        for q in (-1, 1):
            K.tube("fe", [c, c + Vector((q * .13 * math.sin(PI * (s * .85 + .1)), .02, .05)), c + Vector((q * .22 * math.sin(PI * (s * .85 + .1)), .04, .03))], .018, fm, fe, [.8, 1, .1])
    K.light("SUN", (-9, -6, 6), 3.6, (1, .78, .46), .02, (0, 8, 0))
    K.light("AREA", (5, 2, -2), 320, (.45, 1, .75), 2, (0, 8, 0)).visible_glossy = False
    DU = W.Dots(700, (.9, .60, .26), .8, "du2")
    d = np.random.default_rng(5).random((700, 4))

    def anim(t, lt, u):
        a = -2.2 + 3.0 * u
        s = math.sin(lt * 3.2)
        B1.E.location = (-.25 * math.cos(a), 8 - .25 * math.sin(a), .06 * s)
        B1.E.rotation_euler = (0, .07 * s, .25 * math.sin(a))
        B1.act(lt, (.8 * math.cos(a), .1), .1, .55)
        p = Vector((2.5 * math.cos(a), 8 + 2.5 * math.sin(a), .25 + .10 * math.sin(lt * 3.2 + 1.6)))
        B2.E.location = p
        B2.E.rotation_euler = (0, -.16 * s, -.3 * math.cos(a))
        B2.act(lt, (-.8 * math.cos(a), .1), .3 + .3 * abs(s), .15)
        q = a - .9 * d[:, 0]
        r = 2.5 + (d[:, 1] - .5) * .25
        DU.set(np.column_stack([r * np.cos(q), 8 + r * np.sin(q), .25 + (d[:, 2] - .5) * .25]), (.006 + .018 * d[:, 3]) * (1 - d[:, 0]) + 1e-5)
        fe.rotation_euler = (0, .15 * math.sin(lt * 3.2 - .8), 0)
        cam((lerp(-2.2, 1.9, ease(u)), lerp(-1.6, -.9, u), lerp(1.6, .7, u)), (lerp(.2, -.1, u), 8, lerp(.12, .20, u)), 24, roll=lerp(-.12, .10, u))
        return {}
    return anim


def s_hit(S, T):
    """Three, two, one. We fly behind the golden box; the small stone grows and grows, its eyes grow too; contact: no sound; a silent cream coloured bloom of dust opens like a flower with rays."""
    space(seed=9)
    RK = A.Rock((0, 40, 0), 3.0, 4, hat=True)
    BG = A.Rock((-13, 62, 6), 7.5, 9, face=False)
    C_, WG = craft((0, 4, -.2), .55)
    K.light("SUN", (-9, -12, 8), 3.6, (1, .78, .46), .02, (0, 20, 0))
    n = 5200
    BL = W.Dots(n, (1, .84, .54), 1.1, "bl")
    d = np.random.default_rng(3).random((n, 6))
    FL = K.prim("uv_sphere", "fl", K.pbr("fls", (1, .9, .6), .5, emit=(1, .86, .52), es=3., alpha=.45), None, radius=1., segments=50, ring_count=30)
    l = K.light("POINT", (0, 30, 0), 0, (1, .82, .5), .5)
    N = 15
    ray = np.random.default_rng(8).random((N, 3))

    def anim(t, lt, u):
        H = .52
        k = seg(u, 0, H)
        y = lerp(44, 7.6, k ** .8)
        RK.E.location = (0, y, 0)
        RK.E.rotation_euler = (0, .1 * math.sin(lt), .1)
        wd = seg(u, .22, .5)
        RK.act(lt, (0, -.1), .2 + .8 * wd, .4 * (1 - wd))
        for e, p, _ in RK.L:
            e.scale = (1 + .25 * wd,) * 3
        BG.E.location = (lerp(-15, -9, k), lerp(78, 30, k), lerp(8, 5, k))
        hit = u > H
        C_.location = (.10 * math.sin(lt * 2), 4.0 if not hit else -50, -.28 + .05 * math.sin(lt * 3))
        if u > H - .06 and not hit:
            C_.location.y = 4.0 + (u - H + .06) / .06 * 1.2
        C_.rotation_euler = (0, .10 * math.sin(lt * 1.7), PI)
        g = max(0, u - H) / (1 - H)
        e = 1 - np.exp(-g * 3.2 * (.35 + d[:, 0]))
        j = (d[:, 1] * N).astype(int)
        isr = d[:, 5] < .6
        a = np.where(isr, 6.283 * (j + .30 * d[:, 2]) / N, 6.283 * d[:, 2])
        el = np.where(isr, .25 + .6 * ray[j, 1], 1.4 * d[:, 3])
        ln = np.where(isr, 5.5 * (.5 + .9 * ray[j, 0]), 3.4) * e * d[:, 0] ** .6
        P = np.column_stack([ln * np.cos(a) * np.cos(el * .8), 5.0 - ln * np.sin(el * .8) * .55, -.2 + ln * np.sin(a) * np.cos(el * .8)])
        BL.set(P, (.006 + .030 * d[:, 4] ** 2) * hit * (1 - .4 * g) + 1e-5)
        fl = math.exp(-g * 14) * hit
        FL.location, FL.scale = ((0, 5.2, -.2), (.1 + .8 * fl,) * 3) if fl > .03 else ((0, -80, 0), (1,) * 3)
        l.location, l.data.energy = (0, 4.2, .1), 900 * hit * math.exp(-g * 2.2)
        sh = .04 * math.exp(-g * 6) * math.sin(g * 90) * hit
        cam((lerp(.9, -.5, ease(u)) + sh, lerp(1.6, -.6, ease(seg(u, H, 1))), lerp(.35, .5, u) + sh), (0, 9, lerp(.0, -.05, u)), lerp(24, 21, u), roll=lerp(.14, -.10, u))
        return {}
    return anim


def s_level(S, T):
    """Did it move? Burghi stands on the big stone with a spirit level, a tape measure and one eye shut, measures the sky to the small one; the bubble of the level creeps... creeps... to the side!"""
    space(seed=11)
    BS = A.Rock((0, 3.6, -5.6), 6.0, 9, face=False)
    B2 = A.Rock((2.0, 9, 2.6), .75, 4, hat=True)
    cr = K.prim("uv_sphere", "bn", A.CREAM(), B2.E, loc=(.45, -.75, .55), rot=(0, .6, .4), scale=(.30, .06, .11), segments=30, ring_count=16)
    b = A.burghi()
    LV = K.empty("lv", (0, 0, 0))
    K.prim("cube", "lv", A.WOOD(), LV, scale=(.46, .05, .07), size=2, bevel=.012)
    K.prim("cylinder", "lv", R.mat("lvg", (.45, .55, .04), .05, coat=1., emit=(.6, .7, .05), es=.35), LV, loc=(0, -.045, .02), rot=(0, PI / 2, 0), radius=.030, depth=.34, vertices=30)
    BB = K.prim("uv_sphere", "lv", A.CREAM(), LV, loc=(0, -.070, .028), scale=(.040, .014, .018), segments=24, ring_count=14)
    for x in (-.055, .055):
        K.prim("torus", "lv", A.BLACK(), LV, loc=(x, -.045, .02), rot=(0, PI / 2, 0), major_radius=.031, minor_radius=.003, major_segments=30)
    TP = K.tube("tp", [(0, 0, 0)] * 4, .018, R.mat("tpm", (.75, .52, .08), .5), None)
    K.light("SUN", (-9, -8, 7), 3.4, (1, .80, .48), .02, (0, 4, 0))
    A.key(1., (0, 2.4, 1.4))

    def anim(t, lt, u):
        s = math.sin(lt * 3)
        P = Vector((0, 1.55, 1.20 + .01 * s))
        LV.location, LV.rotation_euler = P, (0, .03 * s * (1 - u), .0)
        BB.location.x = .012 * math.sin(lt * 2) + .125 * ease(seg(u, .45, .85))
        B2.E.location = (2.0 - .5 * u, 9, 2.6 + .2 * u)
        B2.E.rotation_euler = (0, .2 * math.sin(lt), -.2)
        B2.act(lt, (-.4, -.6), .1, .5)
        TP.data.splines[0]
        A.pts(TP, [Vector((.35, 2.1, 1.35)), Vector((.8, 4.0, 1.9 + .1 * s)), Vector((1.3, 6.5, 2.3)), B2.E.location + Vector((-.3, -.7, -.1))])
        w = seg(u, .55, .75)
        bu(T, t, lt, b, .0, 2.25, .05 * s, z=.16, look=(.0, -.6), wide=.85 + .3 * w, brow=lerp(.7, -.9, w), nod=.12, tilt=lerp(.10, -.06, w), arms=(1.95, 1.95), blink=lt - 1.7)
        cam((lerp(-1.1, .8, ease(u)), lerp(-.7, -.35, u), lerp(1.9, 1.45, u)), (lerp(.18, .10, u), 2.4, lerp(1.45, 1.38, u)), 24, roll=lerp(-.12, .10, u))
        return {}
    return anim


def s_dial(S, T):
    """Its orbit became shorter by more than half an hour! The orbit is a big clock among the stars, the small stone runs on its rim; then the rim draws in, and one piece of the clock face, thirty minutes and more, falls out like a slice of cake: Ziad catches it."""
    space(seed=13)
    C0 = Vector((.35, 4.2, 1.45))
    E = K.empty("dl", C0)
    n = 24
    SL = []
    for i in range(n):
        a0, a1 = PI / 2 - 2 * PI * i / n, PI / 2 - 2 * PI * (i + 1) / n
        p = [(0, 0)] + [(1.25 * math.cos(lerp(a0, a1, j / 6)), 1.25 * math.sin(lerp(a0, a1, j / 6))) for j in range(7)]
        v = [(x, -.05, z) for x, z in p] + [(x, .05, z) for x, z in p]
        m = len(p)
        f = [tuple(range(m)), tuple(range(2 * m - 1, m - 1, -1))] + [(j, (j + 1) % m, (j + 1) % m + m, j + m) for j in range(m)]
        f = [q[::-1] for q in f]
        o = K.mesh("sl", v, f, (A.PAPER, A.AMBER)[i % 2]() if i % 2 == 0 else R.mat("dlb", (.60, .34, .09), .7), E, smooth=False)
        SL.append(o)
    for i in range(12):
        a = i * PI / 6
        K.prim("cube", "nm", A.INK(), E, loc=(1.08 * math.sin(a), -.062, 1.08 * math.cos(a)), rot=(0, a, 0), scale=(.018, .006, .07 if i % 3 == 0 else .04), size=2)
    RM = K.prim("torus", "rm", A.BRASS(), E, rot=(PI / 2, 0, 0), major_radius=1.42, minor_radius=.022, major_segments=140)
    B1 = A.Rock((0, -.16, 0), .30, 9, par=E)
    B2 = A.Rock((0, 0, 0), .15, 4, hat=True, par=E)
    HD = K.tube("hd", [(0, 0, 0)] * 3, .014, A.BLACK(), E, [.6, 1, .5])
    z = A.ziad((-1.55, 3.6, 0), .55)
    A.key(1.5, (-.5, 3.7, 1.5))
    K.light("AREA", (2.5, 0, 3.4), 240, (1, .80, .46), 1.5, C0).visible_glossy = False

    def anim(t, lt, u):
        a = 2 * PI * (1.15 * u) + .4
        k = ease(seg(u, .30, .50))
        r = lerp(1.42, 1.29, k)
        RM.scale = (r / 1.42,) * 3
        B1.act(lt, (.8 * math.sin(a), .8 * math.cos(a)), .1, .3)
        q = Vector((r * math.sin(a), -.02, r * math.cos(a)))
        B2.E.location = q
        B2.E.rotation_euler = (0, .3 * math.sin(lt * 6), 0)
        B2.act(lt, (.6, 0), .5, .1)
        A.pts(HD, [Vector((0, -.09, 0)), q * .45 + Vector((0, -.09, 0)), q * .82 + Vector((0, -.09, 0))])
        g = seg(u, .46, .80)
        en = E.matrix_world.inverted() @ Vector((-.98, 3.05, 1.12))
        for i in (21, 22):
            o = SL[i]
            f = ease(g)
            o.location = Vector((en.x * f + .62 * f, en.y * f, (en.z + .25) * f + .45 * math.sin(PI * f) - .10 * f * (i == 21)))
            o.rotation_euler = (.3 * math.sin(PI * f), -.35 * f, 0)
        c = Vector((-.98, 3.02, 1.10))
        rz = ease(seg(u, .40, .62))
        s = math.sin(lt * 2.6)
        zi(T, t, z, A.grip(z, c + Vector((.10, 0, .03 * s)), -1.7, .2) if rz > 0 else (.38, -.40, 1.35 + .05 * s, -1.7, .1), A.grip(z, c + Vector((-.22, 0, .03 * s)), -1.7, .2) if rz > 0 else (-.34, -.30, 1.0, -.9, .2), 1. if rz <= 0 else max(.3, rz), brows=.6, yaw=.35 - .5 * ease(seg(u, .75, .9)), pitch=-.05, blink=lt - 2.2)
        cam((lerp(.9, -1.0, ease(u)), lerp(-1.5, -1.1, u), lerp(1.9, 1.4, u)), (lerp(-.10, -.30, u), 4, 1.42), 26, roll=lerp(.10, -.08, u))
        return {}
    return anim


def s_mountain(S, T):
    """A small box moved a mountain! A tiny carton box with two brave eyes presses its back against a mountain with snow and a sleepy face; the mountain says oh and slides: trees on its shoulders wobble; Burghi hops beside it with a flag."""
    A.air("dawn", 1.15)
    A.ground((160, 160), 50, .06, 15)
    MT = K.empty("mt", (0, 0, 0))

    def hh(x, y):
        r = math.hypot(x, y)
        return max(-.3, 4.3 * max(0, 1 - r / 3.0) ** .85 + .5 * K.fbm(x * .9, y * .9, 3, 4) * max(0, 1 - r / 3.2)) - .02
    K.terrain("mt", A.STONE(), (6.6, 6.6), 130, hh, MT)
    K.terrain("ms", R.mat("snw", (.62, .56, .40), .9, bump=.4, bscale=9, sss=.25), (6.6, 6.6), 130, lambda x, y: hh(x, y) + .05 + min(0, (hh(x, y) - 2.35 - .35 * K.fbm(x * 3, y * 3, 5, 2)) * 1.2), MT)
    EY = []
    for s in (-1, 1):
        e = K.empty("me", (s * .42, -1.62, 2.05), MT)
        K.prim("uv_sphere", "me", A.CREAM(), e, scale=(.27, .20, .28), segments=40, ring_count=24)
        p = K.prim("uv_sphere", "me", A.BLACK(), e, loc=(0, -.17, 0), scale=(.11, .05, .13), segments=26, ring_count=16)
        l = K.prim("uv_sphere", "me", A.STONE(), e, loc=(0, .01, .12), scale=(.30, .22, .24), segments=40, ring_count=24)
        EY.append((e, p, l))
    MM = K.prim("uv_sphere", "me", A.BLACK(), MT, loc=(0, -2.12, 1.36), scale=(.22, .08, .10), segments=30, ring_count=16)
    TR = []
    q = random.Random(5)
    for i in range(16):
        a, r = q.uniform(-2.9, -.2), q.uniform(2.0, 2.7)
        x, y = r * math.cos(a), r * math.sin(a)
        e = K.empty("te", (x, y, hh(x, y) - .05), MT)
        K.tube("te", [(0, 0, 0), (0, 0, .2), (0, 0, .4)], .02, A.BARK(), e)
        for k in range(3):
            K.prim("cone", "te", A.LEAF(), e, loc=(0, 0, .22 + .13 * k), radius1=.15 - .035 * k, radius2=.005, depth=.22, vertices=18)
        TR.append(e)
    MT.location = (.9, 6.2, 0)
    BX = K.empty("bx", (0, 0, 0))
    K.prim("cube", "bx", R.mat("crt", (.42, .24, .08), .95, bump=.4, bscale=40), BX, loc=(0, 0, .22), scale=(.22, .20, .20), size=2, bevel=.012)
    K.prim("cube", "bx", A.CREAM(), BX, loc=(0, 0, .423), scale=(.05, .202, .002), size=2)
    be = []
    for s in (-1, 1):
        e = K.empty("bxe", (s * .08, -.20, .27), BX)
        K.prim("uv_sphere", "bx", A.CREAM(), e, scale=(.060, .035, .065), segments=26, ring_count=16)
        K.prim("uv_sphere", "bx", A.BLACK(), e, loc=(0, -.030, 0), scale=(.024, .012, .030), segments=20, ring_count=12)
        K.tube("bx", [(s * .02, -.215, .345), (s * .08, -.225, .365), (s * .14, -.215, .385)], .011, A.BLACK(), BX)
    LG = [(K.tube("bl", [(0, 0, 0)] * 3, .024, A.LEATH(), None), K.prim("uv_sphere", "bf", A.BLACK(), None, scale=(.075, .045, .035), segments=22, ring_count=12)) for _ in (0, 1)]
    b = A.burghi()
    DU = W.Dots(700, (.52, .36, .16), .15, "du")
    d = np.random.default_rng(3).random((700, 4))
    A.key(1.2, (-1.2, 2.8, 1.0))

    def anim(t, lt, u):
        k = ease(seg(u, .34, .95)) * 1.5
        mv = .34 < u < .95
        MT.location = (1.25 + k, 6.2, 0)
        MT.rotation_euler = (0, .012 * math.sin(lt * 22) * mv, 0)
        wk = seg(u, .30, .40)
        for e, p, l in EY:
            p.location = (-.09 * wk, -.17, -.10 * wk)
            l.location.z = lerp(.10, .36, wk)
        MM.scale = (.22 - .06 * wk, .08, .05 + .14 * wk)
        for i, e in enumerate(TR):
            e.rotation_euler = (0, -.16 * mv + .10 * math.sin(lt * 12 + i) * mv, 0)
        x = MT.location.x - 2.72
        push = seg(u, 0, .3)
        BX.location = (x, 4.55, .16 + .015 * abs(math.sin(lt * 16)))
        BX.rotation_euler = (0, .22 + .03 * math.sin(lt * 16), .30)
        for i, (c, f) in enumerate(LG):
            ph = lt * (13 if u > .3 else 8) + i * PI
            fx = x - .12 + .13 * math.sin(ph)
            fz = .05 + .07 * max(0, math.cos(ph))
            A.pts(c, [Vector((x + (.08 if i else -.08), 4.50, .20)), Vector(((x + fx) / 2 - .04, 4.46, .14)), Vector((fx, 4.48, fz + .02))])
            f.location = (fx + .02, 4.45, fz)
        g = (d[:, 0] + lt * .7) % 1
        DU.set(np.column_stack([x - .1 - .9 * g + .3 * d[:, 1], 4.55 + (d[:, 1] - .5) * .5, .06 + .5 * g * d[:, 2]]), (.006 + .022 * d[:, 3]) * (1 - g) * (u > .05) + 1e-5)
        s = math.sin(lt * 7)
        hop = abs(math.sin(lt * 5)) * .16 * (u > .36)
        bu(T, t, lt, b, -1.95 + .6 * u, 3.35, .75, z=.10 + hop, look=(.8, .0 + .4 * (u > .4)), wide=1. + .1 * (u > .36), brow=.6, tilt=.08 * s, arms=(2.2 + .4 * s, 2.3 - .4 * s), blink=lt - 1.1)
        cam((lerp(-2.4, .4, ease(u)), lerp(-2.4, -3.0, u), lerp(.8, 1.7, u)), (lerp(-.85, .15, u), 4.8, lerp(1.10, 1.55, u)), 25, roll=lerp(.08, -.08, u))
        return {}
    return anim


def s_early(S, T):
    """And if we push early, a small touch is enough to pass far from us. A long glowing path through the stars leads to a small earth; far in front Ziad flicks the tiny stone with one finger: the path bends by a hair at his hand, and at the earth it passes a hand's breadth beside it; the earth breathes out."""
    space(seed=15)
    EA = K.prim("uv_sphere", "ea", R.mat("eag3", (.05, .22, .12), .5, coat=.5, bump=.5, bscale=9, col2=(.20, .19, .06), cscale=3), None, loc=(3.4, 9.5, 2.2), radius=.62, segments=90, ring_count=54)
    K.prim("uv_sphere", "at", K.pbr("atm", (.3, .9, .55), .9, emit=(.35, .85, .45), es=.25, alpha=.10), None, loc=(3.4, 9.5, 2.2), radius=.72, segments=70, ring_count=44)
    ES = []
    for s in (-1, 1):
        e = K.empty("ee", (3.4 - .10 + s * .17, 9.5 - .56, 2.24))
        K.prim("uv_sphere", "ee", A.CREAM(), e, scale=(.11, .07, .12), segments=30, ring_count=18)
        p = K.prim("uv_sphere", "ee", A.BLACK(), e, loc=(-.02, -.06, 0), scale=(.045, .02, .055), segments=20, ring_count=12)
        ES.append((e, p))
    EM = K.prim("uv_sphere", "ee", A.BLACK(), None, loc=(3.30, 8.88, 1.98), scale=(.08, .03, .05), segments=22, ring_count=12)
    a0, a1 = Vector((-.10, 2.05, 1.32)), Vector((3.4, 9.5, 2.2))
    PO = W.Dots(420, (1, .30, .05), 1.6, "po")
    PN = W.Dots(420, (1, .74, .28), 2.0, "pn")
    RK = A.Rock((0, 0, 0), .085, 3, hat=True)
    z = A.ziad((-.62, 2.35, 0), .45)
    A.key(1.4, (-.4, 2.2, 1.4))
    K.light("SUN", (-9, -8, 7), 1.6, (1, .80, .48), .02, (0, 6, 0))
    s_ = np.linspace(0, 1, 420)

    def path(s, b_):
        p = a0.lerp(a1, s)
        return p + Vector((-1.5 * b_ * s * s * .9, 0, .55 * math.sin(PI * min(s, 1)) + 1.75 * b_ * s ** 1.25))

    def anim(t, lt, u):
        fl = seg(u, .26, .30)
        bnd = ease(seg(u, .29, .50))
        PO.set(np.array([path(x, 0) for x in s_]), np.where((s_ * 60) % 2 < 1.1, .009 + .012 * s_, 0) * (1 - .0 * bnd) + 1e-5)
        PN.set(np.array([path(x, bnd) for x in s_ * 1.12]), (.008 + .018 * s_) * (bnd > 0) + 1e-5)
        k = seg(u, .30, .92) ** 1.25
        p = path(k * 1.10, bnd) if u > .29 else path(0, 0)
        RK.E.location = p
        RK.E.scale = (.085 + .16 * k,) * 3
        RK.E.rotation_euler = (0, lt * 3 * (u > .3), 0)
        RK.act(lt, (.5, 0), .3 + .5 * (u > .29), .1)
        g = a0 + Vector((-.10 + .07 * fl, .02, -.02))
        zi(T, t, z, A.grip(z, g, -1.6, .55 - .5 * fl), None, 1., brows=.5, yaw=.42, pitch=.05, blink=lt - 1.8)
        nr = seg(u, .55, .85)
        for e, q in ES:
            q.location = (lerp(-.035, .01, nr), -.06, .03 * nr)
            e.scale.z = 1. if u < .88 else .25
        EM.scale = (.08 - .02 * nr, .03, .03 + .05 * nr * (u < .88))
        cam((lerp(-1.1, .55, ease(u)), lerp(-.55, -.2, u), lerp(1.45, 1.75, u)), (lerp(.15, 1.25, ease(u)), 5, lerp(1.62, 2.05, u)), 27, roll=lerp(-.08, .07, u))
        return {}
    return anim
