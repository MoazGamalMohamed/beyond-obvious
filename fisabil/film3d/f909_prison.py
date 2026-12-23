"""FILM 9, scene 9: the smallest prison in the world. Seven iron stakes round one stone; in spring the cell is empty.

Lines: 0 Z the scientists thought: is it the ice? | 1 B ice?! in the valley of death?! | 2 Z they set seven stakes round the stone | 3 B if there is a plate of ice, the stakes hold it! | 4 Z winter came, and in spring... | 5 B the prisoner escaped! | 6 Z she went out between the stakes, eight metres! | 7 B so the ice is innocent too? | 8 Z so thought many, but they imagined thick ice | 9 B is there another kind? | 10 Z we ask the kitchen
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import nerves as W
    import numpy as np
    import race as R
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from f905_devil import hatted
    from mathutils import Matrix, Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(0, 0, "PLOS ONE 2014"), (2, 2, "Wikipedia: Sailing stones"), (6, 6, "Wikipedia: Sailing stones"), (8, 8, "PLOS ONE 2014")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_glass)), dict(t0=w(1) - .3, f=live(s_penguin)), dict(t0=w(2) - .3, f=live(s_seven)), dict(t0=w(3) - .3, f=live(s_plan)), dict(t0=w(4) - .3, f=live(s_guard)), dict(t0=w(5) - .3, f=live(s_alarm)),
            dict(t0=w(6) - .3, f=live(s_eight)), dict(t0=w(7) - .3, f=live(s_innocent)), dict(t0=w(8) - .3, f=live(s_thick)), dict(t0=w(9) - .3, f=live(s_other)), dict(t0=w(10) - .3, f=live(s_door))]


def icy(a=.55):
    return K.pbr("ice%.2f" % a, (.42, .86, .80), .06, coat=1., alpha=a, bump=.12, bscale=5)


def cube_ice(par, s=.1, loc=(0, 0, 0), rot=(0, 0, 0), a=.55):
    o = K.prim("cube", "ic", icy(a), par, loc=loc, rot=rot, scale=(s, s, s), size=2, bevel=.22 * s)
    return o


def stake(par, loc, h=.75):
    """An iron stake (ribbed steel). Its root moves."""
    E = K.empty("sk", loc, par)
    m = K.pbr("rbr", (.30, .11, .045), .55, .7, bump=.4, bscale=30)
    K.prim("cylinder", "sk", m, E, loc=(0, 0, h / 2), radius=.026, depth=h, vertices=20)
    for i in range(int(h / .055)):
        K.prim("torus", "sk", m, E, loc=(0, 0, .04 + .055 * i), major_radius=.026, minor_radius=.007, major_segments=20, minor_segments=8)
    return E


RING = [(math.cos(a) * .92, math.sin(a) * .68) for a in [.25 + 2 * math.pi * i / 7 for i in range(7)]]


def s_glass(S, T):
    """Is it the ice? A glass of juice as high as a tower; three cubes ring against the rim; behind them, bent by the glass, two scientists have the same thought."""
    R.lake("noon", seed=120, sunx=-6)
    TB = K.pbr("dwd", (.42, .17, .05), .45, coat=.4)
    K.prim("cube", "tb", TB, None, loc=(.45, -.50, .60), scale=(.62, .34, .03), size=2, bevel=.015)
    for x in (-.05, .95):
        for y in (-.75, -.25):
            K.tube("tb", [(x, y, 0), (x, y, .6)], .026, TB)
    G = K.empty("gl", (.55, -.55, .63))
    K.prim("cylinder", "gl", K.pbr("gls", (.75, .95, .85), .02, coat=1., alpha=.06), G, loc=(0, 0, .19), radius=.125, depth=.38, vertices=60, bevel=.012)
    K.prim("cylinder", "gl", K.pbr("jcl2", (1, .34, .01), .2, emit=(1, .26, .0), es=.35), G, loc=(0, 0, .14), radius=.112, depth=.26, vertices=60)
    IC = [cube_ice(G, .046, a=.75) for _ in range(3)]
    K.tube("gl", [(.02, .03, .02), (.08, .04, .34), (.18, .05, .43)], .011, K.pbr("wsc", R.RED, .6), G)
    DRP = [K.prim("uv_sphere", "dr", K.pbr("drp", (.75, .95, .88), .03, coat=1., alpha=.6), G, segments=12, ring_count=8, radius=1) for _ in range(26)]
    q = random.Random(3)
    for o in DRP:
        a, r = q.uniform(PI, 2 * PI), q.uniform(.004, .009)
        o.location, o.scale = (.127 * math.cos(a), .127 * math.sin(a), q.uniform(.03, .33)), (r, r, r * 1.3)
    G1, H1, A1 = hatted(None, (.62, .30, .06), (.74, .50, .22), (.62, .34, .18))
    G2, H2, A2 = hatted(None, (.08, .30, .24), (.34, .16, .06), (.40, .20, .10))
    G1.location, G1.rotation_euler.z = (-.42, .28, 0), .45
    G2.location, G2.rotation_euler.z = (1.35, .38, 0), -.50
    z = R.ziad((-1.55, .55, 0), .55)

    def anim(t, lt, u):
        for i, o in enumerate(IC):
            a = 2.1 * i + lt * .7
            o.location = (.050 * math.cos(a), .050 * math.sin(a), .275 + .012 * math.sin(lt * 5 + 2 * i))
            o.rotation_euler = (.5 * math.sin(lt * 1.3 + i), .4 * math.sin(lt * 1.7 + 2 * i), a)
        k = ease(seg(lt, .7, 1.2))
        for H, A, s in ((H1, A1, 1), (H2, A2, -1)):
            H.rotation_euler = (.26, 0, s * .10 + .05 * math.sin(lt * 3))
            A[0 if s > 0 else 1].rotation_euler.x = lerp(-.3, -2.2, k)
            A[1 if s > 0 else 0].rotation_euler.x = -.5
        hands(z, HANG, ((.40, -.42, 1.20, .0, .9), (-.30, -.36, 1.10, .1, .8)), ease(seg(lt, .2, .6)))
        K.face(z, brows=.5, lids=.12, jaw=T.amp(t, "Z"), yaw=.40, blink=lt - 1.4)
        S3.wear(z)
        cam((lerp(1.5, .15, ease(u)), lerp(-1.9, -2.9, ease(u)), lerp(.95, 1.25, u)), (lerp(.45, .12, u), -.1, lerp(.90, 1.02, u)), 27, roll=lerp(.05, -.05, u))
        return {}
    return anim


def penguin(par=None):
    """A gentleman with a suitcase who got off at the wrong station. Returns (root, head, wings)."""
    E = K.empty("pg", (0, 0, 0), par)
    bk, wh, og = K.pbr("pgb", (.018, .030, .035), .45, coat=.4), K.pbr("pgw", (1, .84, .60), .6), K.pbr("pgo", (1, .42, .02), .4, coat=.5)
    K.prim("uv_sphere", "pg", bk, E, loc=(0, 0, .36), scale=(.21, .19, .33), segments=48, ring_count=32)
    K.prim("uv_sphere", "pg", wh, E, loc=(0, -.055, .33), scale=(.165, .155, .27), segments=44, ring_count=30)
    for s in (-1, 1):
        K.prim("uv_sphere", "pg", og, E, loc=(s * .09, -.10, .02), scale=(.075, .12, .025), segments=24, ring_count=12)
    H = K.empty("ph", (0, 0, .70), E)
    K.prim("uv_sphere", "pg", bk, H, loc=(0, 0, .06), scale=(.145, .145, .140), segments=44, ring_count=28)
    for s in (-1, 1):
        K.prim("uv_sphere", "pg", wh, H, loc=(s * .055, -.075, .065), scale=(.062, .080, .075), segments=26, ring_count=18)
        K.prim("uv_sphere", "pg", K.pbr("5k", (.012, .012, .02), .3, coat=.6), H, loc=(s * .055, -.150, .080), radius=.020, segments=16, ring_count=10)
    K.prim("cone", "pg", og, H, loc=(0, -.19, .03), rot=(PI / 2, 0, 0), radius1=.042, radius2=.006, depth=.13, vertices=24)
    W_ = []
    for s in (-1, 1):
        a = K.empty("pw", (s * .19, 0, .53), E)
        K.prim("uv_sphere", "pg", bk, a, loc=(s * .035, 0, -.15), rot=(0, s * -.2, 0), scale=(.030, .080, .18), segments=24, ring_count=16)
        W_.append(a)
    for i in range(3):
        K.prim("uv_sphere", "pg", K.pbr("wsc", R.RED, .6), E, loc=((i - 1) * .045, -.185, .60), scale=((.045, .022, .045)[i], .022, (.035, .022, .035)[i]), segments=16, ring_count=10)
    return E, H, W_


def s_penguin(S, T):
    """Ice?! In the valley of death?! A penguin with bow tie and suitcase stands on the hot clay, looks at his ticket, looks at the sun, and turns round."""
    R.lake("noon", seed=121, sunx=6.5)
    E, H, W_ = penguin()
    sc = K.pbr("trk", (.42, .15, .04), .5, coat=.3)
    SC = K.empty("sc", (.055, 0, -.40), W_[1])
    K.prim("cube", "sc", sc, SC, loc=(0, 0, -.02), scale=(.045, .17, .115), size=2, bevel=.018)
    K.tube("sc", [(0, -.05, .095), (0, -.04, .135), (0, .04, .135), (0, .05, .095)], .010, K.pbr("5k", (.012, .012, .02), .3, coat=.6), SC)
    TK = K.empty("tk", (-.10, -.05, -.30), W_[0])
    K.prim("cube", "tk", K.pbr("ppr", (1, .88, .64), .7), TK, scale=(.075, .004, .045), size=2)
    b = R.burghi()
    d = T.w(2) - T.w(1)

    def anim(t, lt, u):
        k = ease(seg(lt, d * .58, d * .58 + .45))
        w = math.sin(lt * 13)
        x = .80 + 1.1 * seg(lt, d * .72, d + .3)
        E.location = (x, .05 + .5 * seg(lt, d * .72, d + .3), .012 * abs(w))
        E.rotation_euler = (0, .07 * w * (k > .9), lerp(-.25, 2.1, k))
        H.rotation_euler = (lerp(.30, -.30, ease(seg(lt, d * .30, d * .38))) * (1 - k), 0, .12 * math.sin(lt * 4))
        W_[0].rotation_euler = (lerp(-1.3, -.2, k), 0, .4 * (1 - k))
        W_[1].rotation_euler = (0, -.15, 0)
        place(b, -.70, .05, 0, .62)
        C.act(t, T.amp(t, "B"), look=(.7, -.1), wide=1., brow=.9, yaw=.25, tilt=-.10, arms=(1.8 + .15 * math.sin(lt * 9), 1.9 - .15 * math.sin(lt * 9)), blink=lt - 1.)
        cam((lerp(1.6, .0, ease(u)), lerp(-2.8, -3.3, u), lerp(.45, .95, u)), (lerp(.15, .1, u), .1, lerp(.72, .82, u)), 25, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_seven(S, T):
    """They set seven stakes round the stone. One after the other they fall out of the sky, and stand. The stone does not ask why."""
    R.lake("dusk", seed=122)
    ST = R.stone(.36, seed=14, name="mdl")
    ST.location, ST.rotation_euler.z = (.10, .0, 0), .2
    SK = [stake(None, (0, 0, -5)) for _ in range(7)]
    D = [K.prim("torus", "rg", K.pbr("dst", (.80, .50, .24), .9, alpha=.6), None, major_radius=1, minor_radius=.16, major_segments=30) for _ in range(7)]
    N = [V.digits(R.ar(i + 1), K.pbr("cnt", (1, .52, .02), .3, coat=.6, emit=(1, .35, .01), es=.4), .42, .03, .010, None, (0, 0, -9)) for i in range(7)]
    G1, H1, A1 = hatted(None, (.62, .30, .06), (.74, .50, .22), (.62, .34, .18))
    G1.location, G1.rotation_euler.z = (-1.75, .15, 0), .9
    d = T.we(2) - T.w(2)
    order = (4, 1, 6, 2, 5, 0, 3)

    def anim(t, lt, u):
        for n, i in enumerate(order):
            h = .35 + (d - .25) * n / 7 + .25
            f = seg(lt, h - .22, h)
            x, y = RING[i]
            v = max(0, lt - h)
            SK[i].location = (.10 + x, y, 3.2 * (1 - f * f) - .06)
            SK[i].rotation_euler = (0, .10 * math.exp(-7 * v) * math.sin(v * 50) * (v > 0), 0)
            s = .04 + .34 * min(1, v * 4)
            D[i].location = (.10 + x, y, .02)
            D[i].scale = (s, s, s * .5 * max(0, 1 - v * 3) + .0001) if 0 < v < .34 else (.0001,) * 3
            on = 0 < v < .55
            N[i].location = (.10 + x * 1.08, y - .05, .78 + .5 * v) if on else (0, 0, -9)
        A1[0].rotation_euler.x = A1[1].rotation_euler.x = -1.1 - .5 * abs(math.sin(lt * 7))
        H1.rotation_euler = (.2, 0, .1 * math.sin(lt * 3))
        cam((lerp(-1.5, .9, ease(u)), lerp(-3.0, -3.3, u), lerp(1.9, 1.1, ease(u))), (lerp(-.15, .0, u), .0, lerp(.42, .60, u)), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_plan(S, T):
    """If there is a plate of ice round her, the stakes hold it! The plan in motion: a turquoise plate grows round stone and stakes, a wind pushes, the stakes bend like fishing rods, nothing goes."""
    R.lake("night", seed=123, key=1.1)
    ST = R.stone(.36, seed=14, name="mdl")
    ST.location, ST.rotation_euler.z = (.35, .10, 0), .2
    SK = [stake(None, (.35 + x, .10 + y, -.06)) for x, y in RING]
    n = 90
    I = K.mesh("pl", [(0, 0, z_) for z_ in (0, .10)] + [(math.cos(a) * r, math.sin(a) * r, z_) for z_ in (0, .10) for a, r in [(2 * PI * i / n, 1 + .10 * math.sin(3 * 2 * PI * i / n + 1) + .05 * math.sin(8 * 2 * PI * i / n)) for i in range(n)]],
               [(1, 2 + n + i, 2 + n + (i + 1) % n) for i in range(n)] + [(2 + i, 2 + (i + 1) % n, 2 + n + (i + 1) % n, 2 + n + i) for i in range(n)], icy(.62), None, smooth=False)
    b = R.burghi()
    m = K.pbr("gst0", (1, .86, .62), .6, alpha=.45, emit=(1, .75, .42), es=.5)
    q = random.Random(7)
    L = [(K.tube("gs", [(.14 * j, 0, .05 * math.sin(j * .9)) for j in range(9)], .010, m, None, [.1, 1, 1, .1]), q.uniform(-.8, 1.1), q.uniform(.35, 1.1), q.random()) for _ in range(9)]

    def anim(t, lt, u):
        g = ease(seg(lt, .1, 1.0))
        p = ease(seg(lt, 1.2, 1.7)) * (.8 + .2 * math.sin(lt * 23))
        I.scale = (.4 + 1.05 * g, .3 + .80 * g, 1)
        I.location = (.35 + .05 * p, .10, .12)
        for o in SK:
            o.rotation_euler = (0, .13 * p, 0)
        ST.location.x = .35 + .01 * p
        for o, y, z_, h in L:
            s = (h + lt * 1.1) % 1
            o.location = (-2.6 + 4.4 * s, y, z_)
            o.hide_render = lt < 1.1
        place(b, -1.35, -.05, .02 * abs(math.sin(lt * 9)), .7)
        C.act(t, T.amp(t, "B"), look=(.7, -.3), wide=.8, brow=.8, yaw=.25, arms=(1.2, 1.7 + .2 * math.sin(lt * 8)), blink=lt - 1.1)
        cam((lerp(1.4, -.3, ease(u)), lerp(-3.0, -3.6, u), lerp(1.5, 1.2, u)), (lerp(-.1, -.12, u), .05, lerp(.62, .72, u)), 25, roll=lerp(.05, -.05, u))
        return {}
    return anim


def tower(par=None):
    """A little watch tower on four legs; the platform is at 1.35."""
    E = K.empty("tw", (0, 0, 0), par)
    wd, rf = K.pbr("dwd", (.42, .17, .05), .45, coat=.4), K.pbr("rof", (.02, .24, .18), .6, bump=.4, bscale=20)
    for x in (-1, 1):
        for y in (-1, 1):
            K.tube("tw", [(x * .52, y * .52, 0), (x * .40, y * .40, 1.35), (x * .40, y * .40, 2.75)], .040, wd, E)
    for s in (-1, 1):
        K.tube("tw", [(s * .50, -.50, .15), (s * -.42, -.42, 1.25)], .022, wd, E)
    K.prim("cube", "tw", wd, E, loc=(0, 0, 1.33), scale=(.54, .54, .035), size=2, bevel=.012)
    for z_ in (1.55, 1.75):
        K.tube("tw", [(-.42, -.42, z_), (.42, -.42, z_)], .022, wd, E)
    K.prim("cone", "tw", rf, E, loc=(0, 0, 2.98), rot=(0, 0, PI / 4), radius1=.86, radius2=.02, depth=.50, vertices=4)
    return E


def s_guard(S, T):
    """Winter came. And in spring... A watch tower, a search light that goes round, a guard who sleeps on his feet; the snow comes, the snow goes, and at the foot of the stake a small flower opens."""
    R.lake("night", seed=124, key=.8)
    tower().location = (-1.25, 1.0, 0)
    b = R.burghi()
    SL = K.empty("sl", (-.86, .52, 1.72))
    K.prim("cylinder", "sl", K.pbr("5s", (.75, .78, .80), .15, 1.), SL, rot=(PI / 2, 0, 0), radius=.13, depth=.20, vertices=40, bevel=.02)
    K.prim("cylinder", "sl", K.pbr("tcl", (1, .85, .5), .4, emit=(1, .74, .34), es=9.), SL, loc=(0, -.102, 0), rot=(PI / 2, 0, 0), radius=.110, depth=.01, vertices=40)
    L = K.light("SPOT", (-.86, .40, 1.72), 900, (1, .82, .5), .05, (.8, -.4, 0), angle=30, blend=.4)
    SK = [stake(None, (.95 + x * .8, -.15 + y * .8, -.06), .62) for x, y in RING]
    ST = R.stone(.30, seed=14, name="mdl")
    SN = W.Dots(420, (1, .92, .78), .5, "sn")
    q = random.Random(6)
    A0 = np.array([(q.uniform(-3, 3), q.uniform(-2.2, 4), q.random(), q.choice((.008, .012, .017)), q.uniform(0, 6)) for _ in range(420)])
    n = 80
    CV = K.mesh("cv", [(0, 0, .03)] + [(3.4 * math.cos(2 * PI * i / n), 2.4 * math.sin(2 * PI * i / n), .03) for i in range(n)], [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)], K.pbr("snw", (1, .90, .74), .8, bump=.3, bscale=12), None, smooth=False)
    F = K.empty("fw", (.62, -.98, 0))                                                     # the flower
    K.tube("fw", [(0, 0, 0), (.02, 0, .12), (0, 0, .24)], .010, K.pbr("lrl", (.06, .34, .05), .4, coat=.4), F)
    for s in (-1, 1):
        K.prim("uv_sphere", "fw", K.pbr("lrl", (.06, .34, .05), .4, coat=.4), F, loc=(s * .045, 0, .09), rot=(0, s * -.6, 0), scale=(.050, .010, .020), segments=16, ring_count=8)
    PT = []
    for i in range(8):
        a = K.empty("pt", (0, 0, .24), F)
        a.rotation_euler = (PI / 2, 0, 0)
        c = K.empty("pt", (0, 0, 0), a)
        c.rotation_euler.z = 2 * PI * i / 8
        d_ = K.empty("pt", (0, 0, 0), c)
        K.prim("uv_sphere", "fw", K.pbr("ptl", (1, .58, .03), .5), d_, loc=(.060, 0, 0), scale=(.052, .024, .009), segments=18, ring_count=10)
        PT.append(d_)
    K.prim("uv_sphere", "fw", K.pbr("fwc", (.50, .12, .02), .7), F, loc=(0, -.012, .24), radius=.026, segments=18, ring_count=12)
    d = T.we(4) - T.w(4) + .6

    def anim(t, lt, u):
        w_ = seg(lt, .1, .5) * (1 - seg(lt, d * .48, d * .62))
        a = A0
        z_ = (2.8 - 2.8 * ((a[:, 2] + lt * .45) % 1))
        SN.set(np.stack([a[:, 0] + .1 * np.sin(lt * 2 + a[:, 4]), a[:, 1], z_], 1), a[:, 3] * w_ + .0001)
        CV.scale = (max(.001, ease(w_)),) * 3
        CV.location = (.6, .2, -.02 + .03 * w_)
        ST.location = (.95, -.15, 0) if lt < d * .5 else (0, 0, -5)
        o = ease(seg(lt, d * .62, d * .92))
        F.scale = (max(.001, o) * 1.7,) * 3
        for i, c in enumerate(PT):
            c.rotation_euler.y = lerp(1.35, .1, ease(seg(lt, d * .74, d)))
        sw = .9 * math.sin(lt * 1.6)
        g = Vector((.75 + sw, -.35 + .5 * math.cos(lt * 1.6), 0))
        p = Vector((-.86, .40, 1.72))
        v = (g - p).normalized()
        SL.rotation_euler = v.to_track_quat("-Y", "Z").to_euler()
        L.rotation_euler = v.to_track_quat("-Z", "Y").to_euler()
        place(b, -1.40, .90, 1.36, .35)
        b.scale = (.88,) * 3
        C.act(t, 0, look=(0, -.5), wide=0, brow=-.2, yaw=.1 * math.sin(lt), nod=.26 + .07 * math.sin(lt * 2.2), tilt=.12, arms=(.3, .3), blink=.07)
        cam((lerp(-.6, .75, ease(u)), lerp(-4.2, -2.9, ease(u)), lerp(1.6, .55, ease(u))), (lerp(-.35, .28, ease(u)), .1, lerp(1.35, .60, ease(u))), 24, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_alarm(S, T):
    """And the prisoner escaped! A bell, an orange lamp that turns, an empty ring. Burghi hangs on the bell rope and is rung by it."""
    R.lake("night", seed=125, key=.55)
    SK = [stake(None, (.65 + x, .20 + y, -.06)) for x, y in RING]
    wd, go = K.pbr("dwd", (.42, .17, .05), .45, coat=.4), K.pbr("gol", (1, .66, .22), .22, 1.)
    K.tube("po", [(-1.45, .35, 0), (-1.45, .35, 1.3), (-1.45, .35, 2.45)], .05, wd)
    K.tube("po", [(-1.45, .35, 2.38), (-1.1, .30, 2.42), (-.72, .25, 2.38)], .04, wd)
    BL = K.empty("bl", (-.80, .25, 2.36))
    V.lathe("bl", [(.0, .0), (.07, -.01), (.11, -.08), (.13, -.22), (.21, -.34), (.215, -.36), (.19, -.35), (.10, -.2), (0, -.05)], go, BL, n=60)
    K.prim("uv_sphere", "bl", K.pbr("5k", (.012, .012, .02), .3, coat=.6), BL, loc=(0, 0, -.36), radius=.045, segments=20, ring_count=12)
    RP = K.tube("rp", [(0, 0, 0), (0, 0, -.35), (0, 0, -.70)], .014, K.pbr("rpe", (.80, .52, .22), .8), None)
    BC = K.empty("bc", (.65, 1.45, 0))
    K.tube("bc", [(0, 0, 0), (0, 0, 1.2)], .035, wd, BC)
    K.prim("uv_sphere", "bc", K.pbr("bcl", (1, .40, .01), .1, coat=1., emit=(1, .30, .005), es=3.), BC, loc=(0, 0, 1.30), scale=(.12, .12, .15), segments=36, ring_count=24).visible_shadow = False
    L1 = K.light("SPOT", (.65, 1.45, 1.30), 1500, (1, .42, .04), .05, (0, 0, 0), angle=55, blend=.6)
    L2 = K.light("SPOT", (.65, 1.45, 1.30), 1500, (1, .42, .04), .05, (0, 0, 0), angle=55, blend=.6)
    b = R.burghi()

    def anim(t, lt, u):
        w = math.sin(lt * 11)
        BL.rotation_euler = (0, .55 * w, 0)
        for L, o in ((L1, 0), (L2, PI)):
            a = lt * 6 + o
            L.rotation_euler = Vector((math.cos(a), math.sin(a), -.45)).to_track_quat("-Z", "Y").to_euler()
        h = .42 + .22 * abs(math.sin(lt * 5.5))
        place(b, -.80 + .10 * w, .20, h, .15 * w)
        b.rotation_euler.y = -.18 * w
        C.act(t, T.amp(t, "B"), look=(.6 * w, .3), wide=1., brow=.9, yaw=.2 * w, arms=(2.95, 2.95), blink=9, shake=.6)
        a_, b_ = Vector((-.80 - .16 * w, .20, 2.02)), Vector((-.80 + .06 * w, .06, h + 1.02))
        for c, p in zip(RP.data.splines[0].bezier_points, (a_, (a_ + b_) / 2, b_)):
            c.co = p
            c.handle_left_type = c.handle_right_type = "AUTO"
        cam((lerp(1.6, -.1, ease(u)), lerp(-3.4, -4.0, u), lerp(.6, 1.4, u)), (lerp(-.1, -.05, u), .2, lerp(1.10, 1.18, u)), 24, roll=lerp(.09, -.08, u))
        return {}
    return anim


def s_eight(S, T):
    """She went out between the stakes and walked eight metres. From above: the ring like a clock without hands, a gap, and the track that leaves through it; a small flag at every metre."""
    R.lake("noon", seed=126, sunx=-6, scale=4.6)
    ST = R.stone(.36, seed=14, name="mdl")
    SK = [stake(None, (-2.5 + x, -.2 + y, -.06), .60) for x, y in RING]

    def way(q):
        return -2.5 + 5.4 * q, -.2 + .75 * math.sin(q * 3.0) + 1.0 * q * q
    TR = R.Track(way, .26, 140)
    F = []
    for i in range(1, 9):
        x, y = way(i / 8)
        E = K.empty("fg", (x, y - .52, 0))
        K.tube("fg", [(0, 0, 0), (0, 0, .42)], .012, K.pbr("dwd", (.42, .17, .05), .45, coat=.4), E)
        K.prim("cube", "fg", K.pbr("ppr", (1, .88, .64), .7), E, loc=(.13, 0, .34), scale=(.13, .008, .10), size=2, bevel=.006)
        V.digits(R.ar(i), K.pbr("bbn", (.70, .03, .01), .4), .30, .004, .003, E, (.13, -.014, .285))
        F.append(E)
    d = T.we(6) - T.w(6)

    def anim(t, lt, u):
        k = .95 * ease(seg(lt, .5, d)) + .001
        TR.cut(k)
        x, y = way(k)
        ST.location, ST.rotation_euler.z = (x, y, .01 * abs(math.sin(lt * 14)) * (k < .95)), .2 + 1.1 * k
        for i, E in enumerate(F):
            v = lt - .5 - (d - .5) * ((i + 1) / 8) ** .9
            s = min(1, max(.001, v * 7)) * (1 + .3 * math.exp(-8 * max(0, v)) * math.sin(max(0, v) * 30))
            E.scale = (s,) * 3
        cam((lerp(-2.6, 1.0, ease(u)), lerp(-2.7, -4.1, u), lerp(2.5, 2.1, u)), (lerp(-2.0, .45, ease(u)), lerp(.0, .3, u), .15), 24, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_innocent(S, T):
    """So the ice is innocent too? A block of ice with two round eyes, a hat on, drops from his forehead; he picks up his little case and goes, whistling."""
    R.lake("dusk", seed=127)
    I = K.empty("ii", (.75, .0, 0))
    o = K.prim("cube", "ii", icy(.80), I, loc=(0, 0, .42), scale=(.30, .26, .38), size=2, bevel=.09)
    for s in (-1, 1):
        K.prim("uv_sphere", "ie", K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12), I, loc=(s * .11, -.265, .55), scale=(.075, .035, .085), segments=26, ring_count=18)
        K.tube("il", [(s * .13, 0, .08), (s * .14, -.02, 0)], .035, icy(.80), I)
    PU = [K.prim("uv_sphere", "ip", K.pbr("5k", (.012, .012, .02), .3, coat=.6), I, loc=(s * .11, -.298, .55), radius=.030, segments=16, ring_count=12) for s in (-1, 1)]
    K.tube("im", [(-.07, -.275, .36), (0, -.285, .325), (.07, -.275, .36)], .012, K.pbr("5k", (.012, .012, .02), .3, coat=.6), I)
    V.lathe("ih", [(.0, .16), (.10, .165), (.155, .12), (.165, .03), (.27, .0), (.275, .012), (.17, .05)], K.pbr("ihh", (.40, .04, .015), .6, bump=.2, bscale=50), I, n=60).location = (0, 0, .835)
    TE = [K.prim("uv_sphere", "it", K.pbr("drp", (.75, .95, .88), .03, coat=1., alpha=.6), I, segments=16, ring_count=12, radius=1) for _ in range(5)]
    HL = K.prim("torus", "hl", K.pbr("hlo", (1, .74, .20), .3, emit=(1, .62, .10), es=2.), I, loc=(0, 0, 1.14), major_radius=.20, minor_radius=.018, major_segments=60)
    PD = K.prim("cylinder", "pd", K.pbr("wtp", (.18, .10, .05), .03, coat=1.), None, loc=(.75, -.02, .003), scale=(1, .7, 1), radius=.42, depth=.006, vertices=60)
    b = R.burghi()
    d = T.w(8) - T.w(7)

    def anim(t, lt, u):
        w = math.sin(lt * 9)
        g = seg(lt, d * .78, d + .3)
        I.location = (.75 + .7 * g, 0, .02 * abs(w) * (g > 0))
        I.rotation_euler = (0, .05 * math.sin(lt * 3) + .06 * w * (g > 0), lerp(-.35, .9, ease(seg(lt, d * .74, d * .86))))
        for s, o in zip((-1, 1), PU):
            o.location = (s * .11 - .030, -.298, .555 + .010 * math.sin(lt * 5))
        for i, o in enumerate(TE):
            s = (lt * .8 + i / 5) % 1
            x = (-.24, .20, -.05, .26, .02)[i]
            o.location = (x, -.268, .74 - .66 * s * s)
            o.scale = (.014, .012, .020)
        HL.rotation_euler = (.12 * math.sin(lt * 4), .12 * math.cos(lt * 4), 0)
        PD.scale = (.6 + .4 * u, .42 + .28 * u, 1)
        place(b, -.72, .05, 0, .60)
        C.act(t, T.amp(t, "B"), look=(.7, -.1), wide=.6, brow=lerp(-.7, .5, ease(seg(lt, .8, 1.4))), yaw=.25, tilt=.16 * ease(seg(lt, .8, 1.4)), arms=(.6, 1.5), blink=lt - 1.2)
        cam((lerp(-1.4, .4, ease(u)), lerp(-2.8, -3.2, u), lerp(1.2, .85, u)), (lerp(.0, .08, u), .0, lerp(.78, .82, u)), 26, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_thick(S, T):
    """So thought many. But they imagined thick ice. An iceberg grows out of the clay, higher and higher, with the stone inside like a fly in amber; Ziad looks up and up."""
    R.lake("night", seed=128, key=1.0)
    n, m = 40, 24
    v = []
    for j in range(m + 1):
        h = j / m
        for i in range(n):
            a = 2 * PI * i / n
            r = (1.15 - .62 * h ** 1.4) * (1 + .20 * (abs(math.sin(a * 2.5 + 1)) - .5) + .30 * K.fbm(math.cos(a) * 1.6, math.sin(a) * 1.6, h * 2.4, 4))
            v.append((r * math.cos(a), .72 * r * math.sin(a), 2.35 * h * (1 + .22 * K.fbm(math.cos(a), math.sin(a), 7, 3) * h)))
    v.append((0, 0, 2.45))
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m) for i in range(n)] + [(m * n + i, m * n + (i + 1) % n, len(v) - 1) for i in range(n)]
    B = K.mesh("ib", v, f, icy(.50), None, smooth=False)
    ST = R.stone(.34, seed=14, name="mdl", num=None, band=R.RED)
    K.light("POINT", (.75, .9, .8), 130, (.30, 1, .80), .3)
    z = R.ziad((-1.25, .0, 0), .60)
    G1, H1, A1 = hatted(None, (.62, .30, .06), (.74, .50, .22), (.62, .34, .18))
    G1.location, G1.rotation_euler.z = (2.15, -.35, 0), -.8
    CR = [K.prim("ico_sphere", "cr", icy(.62), None, subdivisions=1, radius=1) for _ in range(16)]
    q = random.Random(4)
    A0 = [(q.uniform(0, 6.3), q.uniform(.7, 1.4), q.uniform(1.2, 2.6), q.uniform(.03, .08), q.uniform(-6, 6), q.uniform(.2, 1.2)) for _ in CR]

    def anim(t, lt, u):
        g = ease(seg(lt, .5, 2.0))
        B.scale = (lerp(.5, 1, g), lerp(.5, 1, g), max(.01, g * (1 + .02 * math.sin(lt * 30) * (g < 1))))
        B.location = (.70, .45, -.02)
        ST.location = (.70, .42, .95 * g)
        ST.rotation_euler = (.1, .25 * g, .2)
        for o, (a, r, vz, s, w, t0) in zip(CR, A0):
            k = lt - .5 - t0
            o.location = (.70 + math.cos(a) * r * (.9 + .6 * max(0, k)), .30 - abs(math.sin(a)) * r * (.7 + .4 * max(0, k)), max(s * .6, vz * k - 3.4 * k * k)) if k > 0 else (0, 0, -5)
            o.rotation_euler = (w * min(k, 1.2), w * min(k, 1.2), 0)
            o.scale = (s, s, s)
        A1[0].rotation_euler.x = A1[1].rotation_euler.x = lerp(-.4, -2.5, g)
        H1.rotation_euler.x = -.35 * g
        hands(z, HANG, ((.38, -.42, lerp(1.05, 1.50, g), -.4, .9), (-.36, -.36, lerp(1.05, 1.42, g), -.4, .9)), ease(seg(lt, .3, .8)))
        K.face(z, brows=.8, lids=.06, jaw=T.amp(t, "Z"), yaw=.35, pitch=-.28 * g, blink=lt - 2.3)
        S3.wear(z)
        cam((lerp(-1.2, .6, ease(u)), lerp(-3.7, -4.6, u), lerp(.45, .85, u)), (lerp(.0, .28, u), .3, lerp(.95, 1.30, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_other(S, T):
    """And is there another kind? A magnifying glass; behind it an eye, as big as a plate, comes nearer and nearer."""
    R.lake("night", seed=129, key=.9)
    b = R.burghi()
    MG = K.empty("mg", (0, 0, 0))
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("torus", "mg", go, MG, rot=(PI / 2, 0, 0), major_radius=.21, minor_radius=.018, major_segments=80)
    K.prim("cylinder", "mg", K.pbr("gls", (.75, .95, .85), .02, coat=1., alpha=.10), MG, rot=(PI / 2, 0, 0), radius=.205, depth=.012, vertices=80)
    K.tube("mg", [(.13, 0, -.17), (.20, 0, -.27), (.30, 0, -.41)], .024, K.pbr("dwd", (.42, .17, .05), .45, coat=.4), MG)
    EY = K.empty("ey", (0, .02, 0), MG)
    K.prim("cylinder", "ey", K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12), EY, rot=(PI / 2, 0, 0), radius=.203, depth=.008, vertices=80)
    PP = K.prim("cylinder", "ey", K.pbr("5k", (.012, .012, .02), .3, coat=.6), EY, loc=(0, -.008, 0), rot=(PI / 2, 0, 0), radius=.115, depth=.006, vertices=60)
    GL = K.prim("cylinder", "ey", K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12), EY, loc=(.04, -.013, .045), rot=(PI / 2, 0, 0), radius=.028, depth=.004, vertices=30)
    FL = W.Dots(60, (.70, 1, .90), 2.2, "fl")
    q = random.Random(5)
    A0 = np.array([(q.uniform(-1.4, 1.4), q.uniform(-.9, .8), q.random(), q.choice((.005, .008, .011)), q.uniform(0, 6)) for _ in range(60)])

    def anim(t, lt, u):
        k = ease(seg(lt, .25, .8))
        place(b, 0, 0, 0, .10)
        C.act(t, T.amp(t, "B"), look=(.2 * math.sin(lt * 3), .1), wide=.7, brow=lerp(-.5, .8, k), yaw=.10, nod=.05, arms=(1.0, 1.2), blink=lt - 1.0)
        bpy.context.view_layer.update()
        e = bpy.data.objects["b_head"].matrix_world @ Vector((.115, -.42, .27))
        MG.location = e + Vector((.5 * (1 - k), -.10, -.5 * (1 - k)))
        MG.rotation_euler = (0, .25 * (1 - k), .05 * math.sin(lt * 2))
        PP.location = (.035 * math.sin(lt * 4), -.008, .025 * math.sin(lt * 3))
        GL.location = (.04 + .035 * math.sin(lt * 4), -.013, .045 + .025 * math.sin(lt * 3))
        s = lerp(.85, 1.15, .5 + .5 * math.sin(lt * 5))
        PP.scale = (s, s, 1)
        a = A0
        FL.set(np.stack([a[:, 0] + .1 * np.sin(lt + a[:, 4]), a[:, 1], 2.0 - 1.9 * ((a[:, 2] + .14 * lt) % 1)], 1), a[:, 3])
        cam((lerp(-.9, .25, ease(u)), lerp(-2.1, -1.55, u), lerp(1.0, 1.16, u)), (lerp(.0, .05, u), -.05, lerp(1.06, 1.12, u)), 28, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_door(S, T):
    """We ask the kitchen. A door stands in the middle of the desert, without a house. It opens; warm light, steam, a smell of onions, and copper pans on the wall."""
    R.lake("dusk", seed=130)
    wd, gn, go = K.pbr("dwd", (.42, .17, .05), .45, coat=.4), K.pbr("dgr", (.02, .28, .22), .4, coat=.7), K.pbr("gol", (1, .66, .22), .22, 1.)
    D = K.empty("dr", (.65, .9, 0))
    for x in (-.60, .60):
        K.prim("cube", "dr", wd, D, loc=(x, 0, 1.05), scale=(.075, .11, 1.05), size=2, bevel=.02)
    K.prim("cube", "dr", wd, D, loc=(0, 0, 2.14), scale=(.70, .13, .08), size=2, bevel=.02)
    K.prim("cube", "dr", wd, D, loc=(0, -.05, .02), scale=(.62, .26, .025), size=2, bevel=.01)
    IN = K.prim("cube", "in", K.pbr("inw", (1, .42, .08), .8, emit=(1, .36, .05), es=.45), D, loc=(0, .34, 1.05), scale=(.62, .02, 1.05), size=2)
    cu = K.pbr("cop", (.95, .36, .12), .2, 1.)
    K.tube("pn", [(-.45, .24, 1.75), (0, .24, 1.75), (.45, .24, 1.75)], .010, K.pbr("5k", (.012, .012, .02), .3, coat=.6), D)
    PN = []
    for i, x in enumerate((-.32, -.02, .28)):
        P = K.empty("pn", (x, .22, 1.74), D)
        K.tube("pn", [(0, 0, 0), (0, 0, -.22)], .012, cu, P)
        K.prim("cylinder", "pn", cu, P, loc=(0, 0, -.32), rot=(PI / 2, 0, 0), radius=(.12, .15, .10)[i], depth=.05, vertices=44, bevel=.012)
        PN.append(P)
    HG = K.empty("hg", (-.52, -.03, 0), D)
    K.prim("cube", "lf", gn, HG, loc=(.52, 0, 1.05), scale=(.515, .035, 1.02), size=2, bevel=.012)
    for z_ in (.58, 1.52):
        K.prim("cube", "lf", K.pbr("dg2", (.03, .38, .28), .4, coat=.7), HG, loc=(.52, -.03, z_), scale=(.38, .02, .36), size=2, bevel=.02)
    K.prim("uv_sphere", "lf", go, HG, loc=(.94, -.08, 1.05), radius=.05, segments=24, ring_count=16)
    L = K.light("AREA", (.65, 1.1, 1.3), 10, (1, .66, .28), .9, (.4, -1.5, .3))
    PF = [K.prim("uv_sphere", "pf", K.pbr("stk", (1, .86, .66), 1., alpha=.10), None, segments=18, ring_count=12) for _ in range(12)]
    z = R.ziad((-.75, -.05, 0), .75)
    b = R.burghi()

    def anim(t, lt, u):
        k = ease(seg(lt, .35, 1.1))
        HG.rotation_euler.z = -1.75 * k
        L.data.energy = 5 + 260 * k
        for i, P in enumerate(PN):
            P.rotation_euler.y = .10 * math.sin(lt * 4 + i)
        for i, o in enumerate(PF):
            s = (lt * .45 + i / 12) % 1
            o.location = (.65 + .35 * math.sin(i * 2.4), .55 - 1.0 * s, .5 + (i % 4) * .4 + .6 * s)
            o.scale = ((.05 + .16 * s) * math.sin(PI * s) * k + .0001,) * 3
        hands(z, HANG, ((.46, -.40, 1.15, .0, 1.1), (-.32, -.36, 1.05, .1, .8)), ease(seg(lt, .1, .4)))
        K.face(z, brows=.6, lids=.15, jaw=T.amp(t, "Z"), yaw=lerp(-.1, .4, k), blink=lt - 1.5)
        S3.wear(z)
        place(b, 1.75, -.15, .03 * abs(math.sin(lt * 8)) * k, -.7)
        C.act(t, 0, look=(-.6, .1), wide=.4 + .5 * k, brow=.8 * k, yaw=-.2, arms=(.8 + .8 * k, .6), blink=lt - .9)
        cam((lerp(-1.6, .3, ease(u)), lerp(-3.7, -3.5, u), lerp(.7, 1.15, u)), (lerp(.25, .45, u), .3, lerp(1.0, 1.05, u)), 25, roll=lerp(-.06, .04, u))
        return {}
    return anim
