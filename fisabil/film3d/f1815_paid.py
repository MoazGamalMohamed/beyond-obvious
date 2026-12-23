"""FILM 18, scene 15: paid.

Lines: 0 B report of the inspector: the culprit came from the sky, and the air broke it | 1 Z and will you pay for eighty million trees? | 2 B no need! look, the trees came back by themselves! | 3 Z yes; the place is green again | (he hangs the stamp on a branch; the tree throws it back: refused) |
4 Z I think it refused the file! | 5 Z and you, if you saw a light in the sky, what would you do first? | 6 B write to us in the comments! follow us, I have many files! | 7 Z in the next film: an island born from fire, entry forbidden! | 8 B forbidden? then we go in! | 9 Z who enters finds something strange there: a tomato!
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
SOURCES = [(3, 3, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_report)), dict(t0=w(1) - .3, f=live(s_bill)), dict(t0=w(2) - .3, f=live(s_grow)), dict(t0=w(3) - .3, f=live(s_green)), dict(t0=e(3) + .05, f=live(s_branch)), dict(t0=w(4) - .3, f=live(s_stuck)),
            dict(t0=w(5) - .3, f=live(s_ask)), dict(t0=w(6) - .3, f=live(s_files)), dict(t0=w(7) - .3, f=live(s_island)), dict(t0=w(8) - .3, f=live(s_boat)), dict(t0=w(9) - .3, f=live(s_tomato))]


def today(k=1., seed=21, n=200, clear=6., look="day"):
    """The place today: young green larches, soft moss, a few silver trunks from 1908 lying in it, yellow flowers."""
    A.air(look, k)
    h = A.ground((160, 160), 45, .10, seed)
    A.Wood(n, seed, (-24, 24, clear, 44), h=(2.6, 5.2), z=h)
    q = random.Random(seed)
    for i in range(9):
        x, y = q.uniform(-7, 7), q.uniform(3.4, 9)
        a = q.uniform(-.3, .3)
        K.tube("ot", [(x, y, .12), (x + 1.2 * math.cos(a), y + 1.2 * math.sin(a), .14), (x + 2.6 * math.cos(a), y + 2.6 * math.sin(a), .10)], .11, A.BARE(), None, [1.2, 1, .5])
    FL = W.Dots(500, (1, .62, .06), .5, "flw")
    P = [(q.uniform(-7, 7), q.uniform(.2, 12)) for _ in range(500)]
    FL.set(np.array([(x, y, h(x, y) + q.uniform(.05, .14)) for x, y in P]), np.array([q.uniform(.012, .026) for _ in P]))
    return h


def s_report(S, T):
    """Report of the inspector: the culprit came from the sky, and the air broke it. On a tree stump as a stage he reads from a paper that is much too large, looks over its rim, folds it, folds it again, until it is a stamp."""
    today(1.05)
    V.lathe("st", [(0, 0), (.52, 0), (.44, .12), (.42, .34), (0, .34)], A.BARK(), None, n=50).location = (0, 1.8, .02)
    K.prim("cylinder", "st", A.BARE(), None, loc=(0, 1.8, .365), radius=.415, depth=.012, vertices=60)
    b = A.burghi()
    PP = K.empty("pp", (0, 0, 0))
    K.prim("cube", "pp", A.PAPER(), PP, scale=(.50, .004, .36), size=2)
    for i in range(3):                                                                          # the drawing of what happened: a line from the sky, a wall of air, the stone in pieces
        K.prim("cube", "pp", A.INK(), PP, loc=(.0, -.006, -.17 - .055 * i), scale=(.40 - .06 * (i % 3), .002, .010), size=2)
    K.tube("pp", [(-.42, -.006, .29), (-.24, -.006, .21), (-.06, -.006, .125)], .008, A.REDB(), PP)
    for i in range(3):
        K.tube("pp", [(-.10 + .035 * i, -.006, .03 - .02 * i), (.0 + .035 * i, -.006, .08 - .02 * i), (.03 + .035 * i, -.006, .18 - .02 * i)], .005, A.INK(), PP)
    for i in range(9):
        a = i * 2.4
        K.prim("uv_sphere", "pp", A.INK(), PP, loc=(.18 + .035 * i * math.cos(a) * .5, -.006, .02 + .03 * i * math.sin(a) * .5), scale=(.016 + .004 * (i % 3), .004, .014), segments=14, ring_count=8)
    RK = A.Rock((0, .012, -.02), .14, 3, hat=True, par=PP)
    RK.E.scale, RK.E.rotation_euler = (.0001,) * 3, (0, 0, PI)
    A.key(1.2, (0, 1.7, 1.5))

    def anim(t, lt, u):
        s = math.sin(lt * 4)
        f1, f2, f3 = (ease(seg(u, a, a + .07)) for a in (.62, .72, .82))
        PP.scale = ((1 - .5 * f1) * (1 - .5 * f3), 1, 1 - .5 * f2)
        PP.location = (0, 1.28, 1.12 - .06 * f2 + .012 * s)
        PP.rotation_euler = (.12, .03 * s, .04 * math.sin(lt * 2))
        pk = seg(u, .24, .32) * (1 - seg(u, .46, .52))
        bu(T, t, lt, b, .0, 1.82, .04 * s, z=.50 + .10 * pk, look=(.5 * math.sin(lt * 1.2) * pk, lerp(-.6, .0, max(pk, f1))), wide=.95 + .1 * pk, brow=.5, nod=.02, tilt=.05 * s, arms=(1.75 - .25 * f1, 1.75 - .25 * f1), blink=lt - 1.9)
        cam((lerp(-1.3, 1.0, ease(u)), lerp(-1.5, -1.15, u), lerp(1.2, 1.75, u)), (0, 1.8, lerp(1.45, 1.52, u)), 22, roll=lerp(-.07, .07, u))
        return {}
    return anim


def s_bill(S, T):
    """And will you pay for eighty million trees? Ziad lets go of the end of a bill: the roll leaps down the hill, over moss and trunks, on and on, a white road that never ends; Burghi stands on it and is carried away a little."""
    today(1.05, 22)
    BL = M.sheet("bl", 4, 220, lambda a, b_: (0, 0, 0), A.PAPER(), None)
    ND = 190
    IN = K.mesh("bn", np.zeros((4 * ND, 3)), [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(ND)], A.INK(), None, smooth=False)
    DW = np.random.default_rng(4).uniform(.12, .27, ND)
    D.picture("hd", "s18_bill.png", .62, .227, None, .05, (0, 0, 0))
    hd = bpy.data.objects["hd"]
    hd.rotation_mode = "XYZ"
    RL = K.prim("cylinder", "rl", A.PAPER(), None, rot=(0, PI / 2, 0), radius=.20, depth=.80, vertices=60)
    z = A.ziad((-.95, 1.7, 0), .55)
    b = A.burghi()
    X, V_ = np.meshgrid(np.linspace(-.4, .4, 4), np.linspace(0, 1, 220))
    A.key(1.2, (0, 1.8, 1.2))

    def road(s, L):
        """from Ziad's hand down to the moss, then away"""
        d = s * L
        k = np.clip(d / 1.2, 0, 1)
        y = 1.05 + .10 * np.sin(k * PI) + np.maximum(0, d - 1.1) * 1.0
        x = -.30 + .55 * k + .5 * np.sin(np.maximum(0, d - 1.1) * .35) + .20 * np.maximum(0, d - 1.1) * .4
        z_ = 1.42 * (1 - k) ** 2 + .17
        return x, y, z_ + .03 * np.sin(d * 5) * (k >= 1)

    def anim(t, lt, u):
        L = lerp(.6, 24, ease(seg(u, .12, .92)))
        x, y, z_ = road(V_, L)
        A.put(BL, np.column_stack([(x + X).ravel(), y.ravel(), z_.ravel()]))
        dd = .56 + .125 * np.arange(ND)
        q = []
        for e, sg in ((0, -1), (0, 1), (.045, 1), (.045, -1)):
            x, y, z_ = road((dd + e) / L, L)
            q.append(np.column_stack([x + sg * DW, y - .010, z_ + .012 - 60 * (dd + e > L)]))
        A.put(IN, np.stack(q, 1).reshape(-1, 3))
        x, y, z_ = road(np.array([.20, .22, .24]) / L, L)
        th = math.atan2(y[2] - y[0], -(z_[2] - z_[0]))
        hd.location = (x[1], y[1] - .03 * math.cos(th), z_[1] - .03 * math.sin(th))
        hd.rotation_euler = (th, 0, 0)
        x, y, z_ = road(np.array([1.]), L)
        RL.location, RL.rotation_euler.x = (x[0], y[0] + .05, max(.3, z_[0] + .12)), -L * 4
        s = math.sin(lt * 3)
        g = Vector((-.42, 1.02, 1.56))
        zi(T, t, z, A.grip(z, g + Vector((.30, 0, .02)), -1.4, .85), A.grip(z, g + Vector((-.22, 0, .02)), -1.4, .85), 1., brows=.5, yaw=-.2, pitch=.12, blink=lt - 1.5)
        bu(T, t, lt, b, .95, 2.3 + .4 * u, lerp(-.5, .35, ease(seg(u, .4, .6))), z=.12 + .03 * abs(s), look=(lerp(-.7, .8, ease(seg(u, .4, .6))), -.5), wide=1.12, brow=-1., tilt=.08 * s, arms=(2.3 + .2 * s, 2.3 - .2 * s), blink=9)
        cam((lerp(-1.0, 1.3, ease(u)), lerp(-1.35, -1.9, u), lerp(1.5, 2.6, u)), (lerp(-.05, .35, u), 2.4, lerp(1.12, .95, u)), 24, roll=lerp(.08, -.08, u))
        return {}
    return anim


def s_grow(S, T):
    """No need! Look, the trees came back by themselves! He sticks one match into the moss and blows: it becomes a sapling, a tree, tall as a house; round him all grey fallen trunks sink and green tops shoot up like a crowd that rises."""
    A.air("day", 1.05)
    h = A.ground((160, 160), 45, .08, 23)
    q = random.Random(9)
    P = []
    while len(P) < 170:
        x, y = q.uniform(-20, 20), q.uniform(3.2, 38)
        if abs(x) < 1.3 and y < 7:
            continue
        P.append((x, y, q.uniform(2.6, 5.0), q.uniform(0, 1)))
    WD = A.Wood([(x, y) for x, y, _, _ in P] + [(1.05, 2.05)], 3, h=(1, 1), z=h)
    TR = [(o, hh, y / 38 * .5 + .25 * d) for o, (x, y, hh, d) in zip(WD.T, P)]
    e0 = WD.T[-1]
    OL = []
    for i in range(26):
        x, y = q.uniform(-9, 9), q.uniform(3, 16)
        o = K.tube("ot", [(0, 0, 0), (0, 1.3, .03), (0, 2.8, 0)], .11, A.BARE(), None, [1.2, 1, .4])
        o.location, o.rotation_euler.z = (x, y, .14), math.atan2(-x, y) + q.uniform(-.15, .15)
        OL.append(o)
    MT = A.match(None, (.95, 1.95, .02), .42)
    b = A.burghi()
    A.key(1.2, (.2, 1.8, 1.3))

    def anim(t, lt, u):
        for e, hh, d in TR:
            k = seg(u, .24 + .5 * d, .24 + .5 * d + .24)
            k = 1 + 2.2 * (k - 1) ** 3 + 1.2 * (k - 1) ** 2 if k > 0 else 0
            e.scale = (hh * k * (.9 + .1 * k) + 1e-4, hh * k + 1e-4, hh * k + 1e-4)
        k = ease(seg(u, .16, .55))
        WD.fall(None, t)
        e0.scale = (.05 + 3.0 * k,) * 3 if u > .15 else (1e-4,) * 3
        MT.location.z = lerp(.30, .02, ease(seg(u, .02, .08))) - .5 * k
        for i, o in enumerate(OL):
            o.location.z = .14 - .45 * ease(seg(u, .2 + .015 * i, .5 + .015 * i))
        s = math.sin(lt * 6)
        bu(T, t, lt, b, .0, 1.75, lerp(.55, -.1, ease(seg(u, .3, .5))), z=.12 + .10 * abs(s) * (u > .3), look=(.7 * (1 - seg(u, .5, .7)), lerp(-.6, .6, seg(u, .14, .5)) * (1 - .8 * seg(u, .6, .8))), wide=1., brow=.4, tilt=.07 * s, arms=(lerp(1.5, 2.7, ease(seg(u, .25, .45))) + .1 * s, 2.0 + .7 * ease(seg(u, .3, .5)) - .1 * s), blink=lt - 1.5)
        cam((lerp(1.1, -1.2, ease(u)), lerp(-1.2, -2.6, u), lerp(1.0, 1.9, u)), (lerp(.25, .05, u), 2.4, lerp(1.02, 1.55, u)), 24, roll=lerp(-.07, .07, u))
        return {}
    return anim


def s_green(S, T):
    """Yes; the place is green again. We fly low over a green sea of tops, a round lake like an eye flashes, birds draw across, sun in the haze."""
    A.air("day", 1.45)
    A.ground((220, 220), 60, .5, 31)
    A.Wood(1500, 31, (-48, 48, 4, 110), h=(3.0, 5.0), avoid=lambda x, y: math.hypot((x - 3) / 1.35, y - 38) < 9.5)
    K.prim("cylinder", "lk", K.pbr("lkw3", (.05, .20, .13), .06, coat=1.), None, loc=(3, 38, .42), scale=(1.35, 1, 1), radius=9.2, depth=.05, vertices=120)
    BD = [K.tube("bd", [(-.9, .1, .1), (-.4, 0, .22), (0, 0, 0), (.4, 0, .22), (.9, .1, .1)], .07, A.CREAM(), None, [.1, .8, 1.3, .8, .1]) for _ in range(5)]

    def anim(t, lt, u):
        for i, e in enumerate(BD):
            w = math.sin(lt * 7 + i)
            A.pts(e, [(-.9, .1, .1 + .35 * w), (-.4, 0, .15 + .18 * w), (0, 0, 0), (.4, 0, .15 + .18 * w), (.9, .1, .1 + .35 * w)])
            e.location = (lerp(-6, 7, u) - .9 * abs(i - 2), 17 + 3 * u + .5 * i, 7.8 + .35 * math.sin(lt * 2 + i) - .2 * abs(i - 2))
            e.rotation_euler = (0, 0, PI / 2 + .1)
        cam((lerp(-5, 4, ease(u)), lerp(-6, 7, u), lerp(9.5, 8.2, u)), (lerp(1, 3, u), 36, lerp(2.2, 1.6, u)), 24, roll=lerp(-.14, .12, u))
        return {}
    return anim


def s_branch(S, T):
    """He hangs the big stamp on a branch of the young tree, pats it, turns to us, content; the branch bends like a bow, and shoots: the stamp hits his forehead: refused. He looks up at the word, cross-eyed."""
    today(1.05, 24)
    b = A.burghi()
    H = bpy.data.objects["b_head"]
    K.tube("tk", [(1.05, 2.0, 0), (1.08, 2.0, 1.4), (1.02, 2.0, 3.4)], .10, A.BARK(), None, [1.3, 1, .5])
    BR = K.tube("br", [(0, 0, 0)] * 4, .035, A.BARK(), None, [1.3, 1, .8, .4])
    ND = []
    for i in range(9):
        o = K.empty("nd", (0, 0, 0))
        for k in range(7):
            a = k * 2 * PI / 7
            K.tube("nd", [(0, 0, 0), (.08 * math.cos(a), .08 * math.sin(a), .03), (.15 * math.cos(a), .15 * math.sin(a), .0)], .010, A.LEAF(), o, [1, .8, .1])
        ND.append(o)
    q = random.Random(4)
    for i in range(26):
        z_ = 1.75 + 1.7 * i / 26
        a = i * 2.4
        r = 1.0 * (1 - .5 * i / 26)
        e = Vector((1.05 + r * math.cos(a), 2.05 + .8 * r * abs(math.sin(a)), z_ - .10))
        K.tube("tb", [(1.05, 2.0, z_), tuple(Vector((1.05, 2.0, z_)).lerp(e, .5) + Vector((0, 0, .05))), tuple(e)], .022, A.BARK(), None, [1.2, 1, .3])
        for k in range(5):
            p = Vector((1.05, 2.0, z_)).lerp(e, .3 + .17 * k)
            K.prim("cone", "tb", A.LEAF(), None, loc=p, rot=(q.uniform(-.5, .5), q.uniform(-.5, .5), a), radius1=.13, radius2=.01, depth=.12, vertices=12)
    SP = A.stamp(None, .75)
    ST = A.refused(H, .30, (.0, -.335, .40), (-.45, 0, .06))
    A.key(1.3, (.2, 1.7, 1.5))
    L0 = T.w(4) - .3 - T.we(3)

    def anim(t, lt, u):
        hg = ease(seg(u, .02, .16))
        bd = ease(seg(u, .30, .60))
        sh = u > .62
        g = max(0, u - .62) * L0
        w = math.exp(-g * 6) * math.sin(g * 34) * sh
        tip = Vector((.42, 1.52, 1.62)) + Vector((.16 * bd * (not sh), .10 * bd * (not sh), -.42 * bd * (not sh) - .05 * hg + .30 * w))
        a = Vector((1.05, 2.0, 1.55))
        P = [a, a.lerp(tip, .35) + Vector((0, 0, .10 + .06 * bd * (not sh))), a.lerp(tip, .7) + Vector((0, 0, .10 + .05 * bd * (not sh))), tip]
        A.pts(BR, P)
        for i, o in enumerate(ND):
            k = .2 + .8 * i / 8
            o.location = P[0].lerp(P[1], k * 3) if k < .333 else P[1].lerp(P[2], k * 3 - 1) if k < .667 else P[2].lerp(P[3], k * 3 - 2)
        bpy.context.view_layer.update()
        hd = H.matrix_world @ Vector((.0, -.36, .42))
        f = seg(g, .0, .10)
        if not sh:
            SP.location = tip + Vector((0, -.02, -.46)) if u > .02 else tip
            SP.rotation_euler = (.0, .10 * math.sin(lt * 3), .3)
        elif g < .13:
            SP.location = (tip + Vector((0, 0, -.40))).lerp(hd + Vector((0, -.10, .0)), f)
            SP.rotation_euler = (-PI / 2 * f, 0, .3 * (1 - f))
        else:
            k = g - .13
            SP.location = hd + Vector((-.5 * k, -.25 - .9 * k, .25 + 1.2 * k - 3.4 * k * k))
            SP.location.z = max(.10, SP.location.z)
            SP.rotation_euler = (-PI / 2 + k * 6, k * 3, 0) if SP.location.z > .11 else (1.45, .2, .6)
        ST.scale = (1.,) * 3 if g > .10 else (1e-4,) * 3
        hit = math.exp(-max(0, g - .10) * 5) * (g > .10)
        tn = ease(seg(u, .20, .34))
        bu(T, t, lt, b, .0, 1.72, lerp(-.55, .02, tn), z=.12, look=(lerp(.7, 0, tn), lerp(.2, 0, tn) + 1.0 * (g > .10)), wide=1. + .15 * (g > .10), brow=lerp(.5, -.8, float(g > .10)), nod=-.35 * hit, tilt=.05 * math.sin(lt * 3), arms=(lerp(2.3, 1.4, tn), lerp(2.4, 1.4, tn) + .4 * hit), blink=lt - 1.0 if u < .55 else 9)
        cam((lerp(-1.1, .55, ease(u)), lerp(-1.2, -.95, u), lerp(1.35, 1.5, u)), (lerp(.25, .08, u), 1.7, lerp(1.35, 1.42, u)), 24, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_stuck(S, T):
    """I think it refused the file! Ziad reads the word on Burghi's forehead with one finger, bites back a laugh, then both look up at the tree, which stands there quite innocent and lets one cone fall on the bowler."""
    today(1.05, 24)
    b = A.burghi()
    H = bpy.data.objects["b_head"]
    A.refused(H, .30, (.0, -.335, .40), (-.45, 0, .06))
    z = A.ziad((-.72, 1.75, 0), .55)
    CN = K.prim("uv_sphere", "cn", A.BARK(), None, scale=(.045, .045, .070), segments=24, ring_count=16)
    A.key(1.3, (0, 1.8, 1.5))

    def anim(t, lt, u):
        s = math.sin(lt * 3)
        up = ease(seg(u, .56, .70))
        bu(T, t, lt, b, .30, 1.85, lerp(-.25, .05, up), z=.08, look=(-.4 * (1 - up), .8), wide=1.05, brow=-.6, nod=-.10 * up + .08 * math.exp(-max(0, u - .86) * 30) * (u > .86), tilt=.05 * s, arms=(1.3, 1.3), blink=lt - 1.2)
        bpy.context.view_layer.update()
        g = H.matrix_world @ Vector((-.17 + .22 * seg(u, .10, .42), -.40, .42))
        zi(T, t, z, A.grip(z, g, -1.6, .1), None, 1 - up, brows=.6, yaw=lerp(-.25, -.05, up), pitch=lerp(.0, -.28, up), blink=lt - 1.6)
        k = seg(u, .74, .86)
        tp = H.matrix_world @ Vector((.02, 0, .72))
        CN.location = tp + Vector((0, 0, 1.5 * (1 - k * k))) if u < .86 else tp + Vector((1.2 * (u - .86) * 3, -.3 * (u - .86) * 3, .25 * math.sin(min(1, (u - .86) * 9) * PI) - 1.4 * ((u - .86) * 3) ** 2))
        CN.rotation_euler = (lt * 4, lt * 3, 0)
        cam((lerp(.95, -.60, ease(u)), lerp(-.95, -1.2, u), lerp(1.55, 1.25, u)), (lerp(-.12, -.14, u), 1.8, lerp(1.45, 1.52, u)), 24, roll=lerp(.06, -.07, u))
        return {}
    return anim


def s_ask(S, T):
    """And you, if you saw a light in the sky, what would you do first? Evening; Ziad comes near and points at us; behind him over the wood a small light goes across, slow; beside him a lonely window in its frame stands in the moss: he takes one step away from it, with a wink."""
    today(1., 25, 170, 7., "dusk")
    z = A.ziad((.15, 1.6, 0), .0)
    fe = K.empty("we", (.95, 2.0, 1.35))
    for sx, sz, px, pz in ((.45, .045, 0, -.62), (.45, .045, 0, .62), (.045, .66, -.42, 0), (.045, .66, .42, 0), (.02, .60, 0, 0), (.42, .02, 0, .1)):
        K.prim("cube", "wf", A.CREAM(), fe, loc=(px, 0, pz), scale=(sx, .05 if sx > sz else .046, sz), size=2, bevel=.012)
    K.prim("cube", "wf", R.mat("gls", (.75, .9, .7), .02, coat=1., alpha=.12), fe, scale=(.40, .006, .60), size=2)
    for x in (-.35, .35):
        K.tube("wf", [(.95 + x, 2.0, .02), (.95 + x, 2.02, .4), (.95 + x, 2.0, .72)], .03, A.WOOD(), None)
    LT = K.prim("uv_sphere", "lt", K.pbr("lgt", (1, .9, .6), .5, emit=(1, .82, .46), es=5.), None, radius=.55, segments=40, ring_count=24)
    TL = W.Dots(500, (1, .62, .20), 1.8, "tl")
    d = np.random.default_rng(3).random((500, 4))
    l = K.light("SUN", (6, 20, 12), 0, (1, .78, .42), .03, (0, 2, 1))
    A.key(1.4, (0, 1.6, 1.45))

    def anim(t, lt, u):
        k = seg(u, .10, .95)
        f = lambda s: (-24 + 44 * s, 60, 17 + 5 * s - 8 * s * s)
        LT.location = f(k) if u > .1 else (0, -80, 0)
        s = k - .22 * d[:, 0] * min(1, k * 4)
        TL.set(np.column_stack([-24 + 44 * s, 60 + d[:, 1], 17 + 5 * s - 8 * s * s + (d[:, 2] - .5) * .8 * d[:, 0]]), (.04 + .14 * d[:, 3]) * (1 - d[:, 0]) * (k > 0) + 1e-5)
        l.data.energy = 2.0 * math.sin(PI * k)
        st = ease(seg(u, .62, .80))
        z.location.x = lerp(.15, -.28, st)
        q = math.sin(lt * 3)
        pt = ease(seg(u, .04, .16)) * (1 - ease(seg(u, .50, .62)))
        zi(T, t, z, (lerp(.36, .12, pt), lerp(-.20, -.50, pt), lerp(.98, 1.30, pt) + .02 * q, lerp(-.9, -1.6, pt), .15), (-.34, -.22, .98 + .30 * st, -.9 - .6 * st, .2), 1., brows=.6, yaw=.10 * math.sin(lt * .9) - .35 * math.sin(PI * seg(u, .60, .84)), pitch=.0, lean=.06 * pt, blink=lt - 2.0)
        cam((lerp(-.75, .45, ease(u)), lerp(-1.0, -.65, u), lerp(1.25, 1.5, u)), (lerp(.18, .12, u), 1.7, lerp(1.52, 1.50, u)), 25, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_files(S, T):
    """Write to us in the comments! Follow us, I have many files! He sits on a crooked tower of files as high as the trees and throws forms like sweets; each file has a small object peeping out: a cone, a bell, a fish tail; the tower sways."""
    today(1.05, 26, 210, 8.)
    q = random.Random(5)
    FS = []
    cs = ((.40, .16, .035), (.10, .24, .12), (.50, .33, .10), (.30, .08, .03), (.20, .22, .08))
    z_ = .05
    for i in range(24):
        h = q.uniform(.05, .10)
        e = K.empty("fs", (0, 0, 0))
        w, d = q.uniform(.36, .50), q.uniform(.28, .36)
        cm = R.mat("fc%d" % (i % 5), cs[i % 5], .85, bump=.3, bscale=40)
        for s in (0, 1):
            K.prim("cube", "fs", cm, e, loc=(0, 0, s * h), scale=(w, d, .008), size=2, bevel=.003)
        K.prim("cube", "fs", A.PAPER(), e, loc=(0, .01, h / 2), scale=(w - .02, d - .02, h / 2 - .008), size=2)
        if i % 4 == 1:
            K.prim("cone", "fs", A.LEAF(), e, loc=(w, -.05, h / 2), rot=(0, 1.4, 0), radius1=.05, radius2=.004, depth=.22, vertices=16)
        elif i % 4 == 3:
            K.tube("fs", [(-w + .02, -.1, h / 2), (-w - .10, -.12, h / 2 + .03), (-w - .20, -.16, h / 2 - .03)], .018, A.RUST(), e, [1, .8, .4])
        elif i % 4 == 2:
            K.prim("cube", "fs", A.CREAM(), e, loc=(.08, -d, h / 2), scale=(.10, .006, h / 3), size=2)
        FS.append((e, z_, q.uniform(-.3, .3), q.uniform(-.05, .05)))
        z_ += h + .014
    top = z_
    b = A.burghi()
    PG = [K.prim("cube", "pg", A.PAPER(), None, scale=(.12, .17, .002), size=2) for _ in range(46)]
    d = np.random.default_rng(3).random((46, 7))
    A.key(1.3, (0, 2.6, top + .7))
    K.light("AREA", (-1.5, -.6, 2.0), 90, (1, .76, .42), 1.2, (0, 2.6, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        sw = .22 * math.sin(lt * 1.7) * (.5 + u)
        f = lambda z: sw * (z / top) ** 1.8
        for e, z0, r, x in FS:
            e.location = (f(z0) + x, 2.6, z0)
            e.rotation_euler = (0, .9 * sw * (z0 / top) * .5, r + .03 * math.sin(lt * 2 + z0 * 4))
        s = math.sin(lt * 8)
        bu(T, t, lt, b, f(top), 2.6, .10 * math.sin(lt * 1.3), z=top + .02 + .03 * abs(s), look=(.3 * math.sin(lt * 1.4), -.25), wide=1.05, brow=.6, tilt=-.5 * sw + .05 * s, arms=(2.3 + .45 * s, 2.3 - .45 * s), blink=lt - 2.1)
        for i, p in enumerate(PG):
            g = (lt * .55 + d[i, 0]) % 1
            a = 6.283 * d[i, 1]
            p.location = (f(top) + (.3 + 1.7 * g * d[i, 2]) * math.cos(a), 2.4 + (.3 + 1.5 * g * d[i, 3]) * math.sin(a), top + .9 + 1.3 * g - 3.6 * g * g + .06 * math.sin(lt * 9 + i))
            p.rotation_euler = (g * 7 * (d[i, 4] - .5) + .6, g * 6 * (d[i, 5] - .5), g * 5 + i)
        cam((lerp(1.5, -1.2, ease(u)), lerp(-2.6, -1.7, u), lerp(.9, 2.6, u)), (lerp(.1, 0, u), 2.6, lerp(1.75, 2.75, u)), 21, roll=lerp(.09, -.09, u))
        return {}
    return anim


def sea(k=1., look="dusk", amp=.22):
    """A sea with real waves; tick(t); h(x, y, t)."""
    A.air(look, k)
    n = 190
    X, Y = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, n))
    X = X * (6 + 55 * Y ** 1.6)
    Y = -4 + 95 * Y ** 1.9
    SE = M.sheet("se", n, n, lambda a, b_: (0, 0, 0), K.pbr("sea18", (.015, .070, .055), .10, coat=1., bump=.35, bscale=2.5), None)

    def h(x, y, t):
        return amp * (np.sin(x * .9 + t * 1.3) * .5 + np.sin(y * 1.1 - t * 1.6 + .5 * np.sin(x * .5)) * .6 + .25 * np.sin(x * 2.3 + y * 1.7 + t * 2.3))

    def tick(t):
        A.put(SE, np.column_stack([X.ravel(), Y.ravel(), h(X, Y, t).ravel()]))
    return tick, h


def s_island(S, T):
    """In the next film: an island born from fire, entry forbidden! Out of the sea black columns of ash with feathers of steam, glowing blobs in arcs, red light on the water; a new black hill grows; before it a chain with a sign rises from the waves: entry forbidden."""
    tick, h = sea(1., "dusk", .20)
    C0 = Vector((1.2, 21, 0))
    IS = K.terrain("is", R.mat("lva", (.035, .028, .022), .95, bump=1., bscale=6, col2=(.09, .045, .02), cscale=2), (16, 16), 150, lambda x, y: 2.5 * math.exp(-(math.hypot(x, y) / 3.4) ** 2) - 1.5 * math.exp(-(math.hypot(x, y) / .9) ** 2) + .35 * K.fbm(x, y, 5, 4) * math.exp(-(math.hypot(x, y) / 5) ** 2) - .35, None)
    AS = W.Dots(11000, (.075, .055, .038), .0, "ash")
    ST = W.Dots(4200, (.62, .50, .32), .18, "stm")
    LV = W.Dots(900, (1, .26, .02), 2.2, "lvb")
    d = np.random.default_rng(3).random((11000, 6))
    l = K.light("POINT", C0 + Vector((0, -1.0, 3.0)), 1500, (1, .34, .06), .6)
    K.light("AREA", (-6, 8, 6), 900, (1, .62, .28), 4, C0 + Vector((0, 0, 4)))
    SG = K.empty("sg", (-.55, 4.2, .85))
    K.prim("cube", "sg", A.WOOD(), SG, scale=(.98, .03, .32), size=2, bevel=.02)
    D.picture("sp", "s18_stop.png", 1.8, .498, SG, .12, (0, -.036, 0))
    for x in (-.8, .8):
        K.prim("cylinder", "sg", A.WOOD(), SG, loc=(x, .02, -.7), radius=.045, depth=1.6, vertices=24)
    CH = [K.prim("torus", "chn", A.STEEL(), None, major_radius=.075, minor_radius=.020, major_segments=24) for _ in range(34)]

    def anim(t, lt, u):
        tick(t)
        gr = ease(seg(u, 0, .8))
        IS.location = C0 + Vector((0, 0, lerp(-1.5, -.1, gr)))
        g = (d[:, 0] + lt * .28) % 1
        a = 6.283 * d[:, 1]
        r = (.4 + 2.6 * g ** .8) * np.sqrt(d[:, 2])
        j = np.floor(d[:, 5] * 5) - 2
        P = np.column_stack([C0.x + r * np.cos(a) + j * .9 * g + 1.6 * g * g, C0.y + r * np.sin(a) * .8, 1.2 + (9.5 - .8 * np.abs(j)) * g ** .75 + .25 * np.sin(a * 3 + 9 * g)])
        AS.set(P, (.06 + .26 * g * (.4 + d[:, 3])) * np.minimum(1, (1 - g) * 5))
        g2 = (d[:4200, 0] + lt * .22) % 1
        a2 = 6.283 * d[:4200, 1]
        r2 = 3.6 + 1.8 * d[:4200, 2] + 1.4 * g2
        ST.set(np.column_stack([C0.x + r2 * np.cos(a2) + 1.5 * g2, C0.y + r2 * np.sin(a2), .1 + 1.9 * g2 * (.4 + d[:4200, 3])]), (.03 + .17 * g2) * (1 - g2) * (.5 + d[:4200, 4]) + 1e-5)
        q = d[:900]
        g3 = (q[:, 0] + lt * .42) % 1
        tt = g3 * 2.1
        a3 = 6.283 * q[:, 1]
        LV.set(np.column_stack([C0.x + (.2 + 2.0 * q[:, 2] * tt) * np.cos(a3), C0.y + (.2 + 1.6 * q[:, 2] * tt) * np.sin(a3), np.maximum(-1, 1.6 + (3.6 + 3.2 * q[:, 3]) * tt - 3.1 * tt * tt)]), (.02 + .085 * q[:, 4] ** 2) * (1 - .5 * g3))
        l.data.energy = 1500 * (1 + .35 * math.sin(lt * 9) * math.sin(lt * 5.3))
        up = ease(seg(u, .46, .66))
        SG.location = (-.55, 4.2, lerp(-.9, .98, up) + .5 * float(h(-.55, 4.2, t)))
        SG.rotation_euler = (.06 * math.sin(lt * 1.7), .07 * math.sin(lt * 1.3), .12)
        bpy.context.view_layer.update()
        for i, c in enumerate(CH):
            s = 1 if i % 2 else -1
            k = (i // 2) / 16
            p0 = SG.matrix_world @ Vector((s * .82, 0, -.12))
            c.location = p0 + Vector((s * 2.8 * k, .1, -.75 * math.sin(PI * min(1, k * 1.1)) + .10 * k))
            c.rotation_euler = (PI / 2 * ((i // 2) % 2), s * (.9 - 1.6 * k), 0)
        cam((lerp(-1.7, .9, ease(u)), lerp(-3.0, -1.9, u), lerp(1.6, 1.15, u)), (lerp(.45, .0, u), 9, lerp(3.0, 2.0, u)), 25, roll=lerp(-.08, .08, u))
        return {}
    return anim


def s_boat(S, T):
    """Forbidden? Then we go in! He sits in a washing tub as a boat, the bowler low over the eyes, a rolled form as telescope, paddles with a spoon past the sign, up a wave and down."""
    tick, h = sea(1.1, "glow", .26)
    b = A.burghi()
    BT = K.empty("bt", (0, 0, 0))
    V.lathe("bt", [(.0, .02), (.48, .02), (.62, .46), (.66, .47), (.65, .50), (.58, .48), (.46, .06), (0, .06)], A.WOOD(), BT, n=80)
    for z_, r in ((.14, .525), (.36, .600)):
        K.prim("torus", "bt", A.BRASS(), BT, loc=(0, 0, z_), major_radius=r, minor_radius=.014, major_segments=70)
    K.tube("bt", [(-.42, .15, .3), (-.44, .16, 1.1), (-.45, .16, 1.9)], .020, A.WOOD(), BT)
    FL = M.sheet("fl", 16, 10, lambda a, b_: (0, 0, 0), A.RUST(), BT)
    X, Z = np.meshgrid(np.linspace(0, 1, 16), np.linspace(0, 1, 10))
    SP = K.empty("sp", (0, 0, 0), bpy.data.objects["b_hand.-1"])
    K.tube("sp", [(0, 0, .45), (0, -.02, 0), (0, -.02, -.55)], .018, A.STEEL(), SP)
    K.prim("uv_sphere", "sp", A.STEEL(), SP, loc=(0, -.02, -.68), scale=(.09, .025, .14), segments=30, ring_count=18)
    IS = K.terrain("is", R.mat("lva", (.035, .028, .022), .95, bump=1., bscale=6, col2=(.09, .045, .02), cscale=2), (22, 14), 90, lambda x, y: 4.2 * math.exp(-(math.hypot(x, y) / 4.) ** 2) - 1.6 * math.exp(-(math.hypot(x, y) / 1.0) ** 2) + .4 * K.fbm(x, y, 5, 4) * math.exp(-(math.hypot(x, y) / 6) ** 2) - .3, None)
    IS.location = (7, 34, 0)
    SM = W.Dots(1500, (.10, .070, .045), .0, "ash")
    d = np.random.default_rng(3).random((1500, 5))
    A.key(1.3, (0, 2.4, 1.2))
    SY = W.Dots(300, (.72, .66, .44), .4, "spr")

    def anim(t, lt, u):
        tick(t)
        x, y = lerp(-.55, .45, u), 2.4
        hh = float(h(x, y, t))
        sx = float(h(x + .4, y, t) - h(x - .4, y, t)) / .8
        BT.location = (x, y, hh - .10)
        BT.rotation_euler = (.06 * math.sin(lt * 2), -math.atan(sx) + .04 * math.sin(lt * 3), .2)
        A.put(FL, np.column_stack([(-.45 - .42 * X * (1 - 0 * Z)).ravel(), (.16 + .07 * np.sin(X * 6 - lt * 10) * X).ravel(), (1.88 - .26 * Z + .03 * np.sin(X * 5 - lt * 9) * X).ravel()]))
        s = math.sin(lt * 5)
        bu(T, t, lt, b, x, y, lerp(.55, .1, ease(seg(u, .3, .6))), z=hh + .06, look=(lerp(.8, .0, ease(seg(u, .3, .6))), .0), wide=.9, brow=1., tilt=.08 * math.sin(lt * 2), nod=.04, arms=(1.7 + .1 * s, 1.5 + .45 * s), blink=lt - 1.6)
        g = (d[:, 0] + lt * .25) % 1
        a = 6.283 * d[:, 1]
        SM.set(np.column_stack([7 + (.5 + 2.2 * g) * d[:, 2] * np.cos(a) + 3 * g * g, 34 + (.5 + 2 * g) * d[:, 2] * np.sin(a), 2.4 + 8 * g ** .8]), .16 + .55 * g * (.4 + d[:, 3]) * (1 - g))
        e = d[:300]
        g2 = (e[:, 0] + lt * 1.3) % 1
        SY.set(np.column_stack([x + .75 + .5 * (e[:, 1] - .3) * g2, y - .45 + .3 * (e[:, 2] - .5), hh + .02 + 1.0 * e[:, 3] * g2 - 1.1 * g2 * g2]), (.004 + .011 * e[:, 4]) * (1 - g2))
        cam((lerp(-1.4, 1.1, ease(u)), lerp(-1.4, -1.1, u), lerp(.95, 1.45, u)), (lerp(-.35, .35, u), 2.6, lerp(1.0, 1.12, u)), 24, roll=lerp(.10, -.10, u))
        return {}
    return anim


def s_tomato(S, T):
    """Who enters finds something strange there: a tomato! A plain of black lava, thin steam, nothing else; the camera creeps over cracks... and there stands one single tomato plant, with one red shining tomato: it opens two eyes and looks at us."""
    A.air("glow", 1.5)
    m = R.mat("lva2", (.040, .032, .026), .9, bump=1., bscale=9, col2=(.11, .06, .03), cscale=1.5)
    h = lambda x, y: .16 * K.fbm(x * .8, y * .8, 6, 5) + .10 * abs(K.fbm(x * 2.2, y * 2.2, 8, 3))
    K.terrain("lv", m, (60, 60), 260, lambda x, y: h(x, y + 26), None).location = (0, 26, 0)
    q = random.Random(4)
    for i in range(90):
        x, y = q.uniform(-7, 7), q.uniform(-.5, 16)
        if math.hypot(x, y - 3) < .7 or (abs(x) < .8 and y < 3):
            continue
        s = q.uniform(.08, .38)
        M.chunk(None, s, i, m, .4, 3).location = (x, y, h(x, y) + s * .2)
    P0 = Vector((0, 3.0, h(0, 3.0)))
    G = R.mat("tgr", (.07, .22, .04), .7, bump=.4, bscale=30)
    ST = K.empty("tm", P0)
    K.tube("tm", [(0, 0, -.05), (.03, 0, .25), (-.02, 0, .52), (.05, 0, .78)], .018, G, ST, [1.4, 1.1, .9, .5])
    lf = []
    for i in range(9):
        a, z_ = i * 2.4, .16 + .07 * i
        e = K.empty("tl", (0, 0, z_), ST)
        e.rotation_euler.z = a
        r = .30 - .015 * i
        K.tube("tl", [(0, 0, 0), (r * .5, 0, .06), (r, 0, .0)], .007, G, e)
        for k in range(5):
            x = r * (.35 + .16 * k)
            for s in (-1, 1):
                K.prim("uv_sphere", "tl", G, e, loc=(x, s * .045, .05 - .10 * (x / r - .5) ** 2), rot=(0, 0, s * .7), scale=(.055, .026, .006), segments=16, ring_count=8)
        lf.append(e)
    TO = K.empty("to", (.10, -.16, .34), ST)
    o = K.prim("uv_sphere", "to", R.mat("tmr", (.70, .045, .012), .12, coat=1., sss=.15), TO, loc=(0, 0, 0), scale=(.150, .150, .125), segments=70, ring_count=44)
    for v in o.data.vertices:
        c = v.co
        a = math.atan2(c.y, c.x)
        k = 1 + .035 * math.cos(5 * a) * math.sqrt(max(0, 1 - min(1, (c.x ** 2 + c.y ** 2) / .0225))) - .0
        v.co = Vector((c.x * k, c.y * k, c.z - .035 * math.exp(-((c.x ** 2 + c.y ** 2) / .0016)) * (c.z > 0)))
    for i in range(6):
        a = i * PI / 3
        K.tube("to", [(0, 0, .105), (.05 * math.cos(a), .05 * math.sin(a), .125), (.10 * math.cos(a), .10 * math.sin(a), .105)], .010, G, TO, [1, 1, .1])
    K.tube("to", [(0, 0, .10), (-.02, .06, .20), (-.08, .15, .24)], .010, G, TO)
    EY = []
    for s in (-1, 1):
        e = K.empty("te", (s * .052, -.128, .030), TO)
        K.prim("uv_sphere", "te", A.CREAM(), e, scale=(.040, .026, .044), segments=30, ring_count=18)
        p = K.prim("uv_sphere", "te", A.BLACK(), e, loc=(0, -.021, 0), scale=(.017, .009, .021), segments=20, ring_count=12)
        EY.append((e, p))
    MO = K.prim("uv_sphere", "te", A.BLACK(), TO, loc=(0, -.146, -.040), scale=(.018, .008, .006), segments=20, ring_count=12)
    SM = W.Dots(2600, (.40, .29, .17), .05, "stm")
    d = np.random.default_rng(3).random((2600, 5))
    K.light("AREA", (-1.0, 1.6, 1.8), 34, (1, .80, .48), .7, P0 + Vector((0, 0, .4)))
    K.light("AREA", (1.4, 3.8, 1.2), 26, (.5, 1, .6), .6, P0 + Vector((0, 0, .4))).visible_glossy = False

    def anim(t, lt, u):
        s = math.sin(lt * 2.2)
        ST.rotation_euler = (0, .03 * s, 0)
        op = ease(seg(u, .58, .66))
        for e, p in EY:
            bl = .06 if (.80 < u < .82) else 1
            e.scale = (1, 1, max(.03, op * bl))
            e.location.y = -.128 + .03 * (1 - op)
            p.location.x = lerp(.012 * math.sin(lt * 5), 0, seg(u, .8, .9))
        MO.scale = (.018, .008, .006 + .016 * seg(u, .70, .76)) if op > .1 else (1e-4,) * 3
        TO.rotation_euler = (0, .06 * math.sin(lt * 3.1), .10 * math.sin(lt * 1.7))
        g = (d[:, 0] + lt * .22) % 1
        j = np.floor(d[:, 1] * 7)
        SM.set(np.column_stack([-5.2 + 1.7 * j + .5 * g * np.sin(lt + j) + (.2 + .6 * g) * (d[:, 2] - .5) + .5 * g, 6 + 3 * np.sin(j * 2.3) + .2 * d[:, 3], .1 + 2.0 * g]), (.010 + .040 * g) * (1 - g) * (.4 + d[:, 4]))
        k = ease(seg(u, 0, .72))
        cam((lerp(-1.5, .28, k) + .08 * u, lerp(-3.2, 1.72, k), lerp(1.5, .62, k)), (lerp(-.4, .06, k), 3.0, lerp(.25, .40, k)), lerp(24, 30, k), roll=lerp(-.12, .04, k))
        return {}
    return anim
