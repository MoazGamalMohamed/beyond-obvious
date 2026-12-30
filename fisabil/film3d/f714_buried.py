"""FILM 7, scene 14: the buried forest. A river bank opens like a drawer; the largest storm we know has been asleep in it, and one day there will be a next line.

Lines: 0 Z and in France, a buried forest | 1 B and who buried it? | 2 Z a river. fourteen thousand years ago | 3 B and did it hide anything? | 4 Z it hid the biggest storm we know! | 5 B bigger than our night?! | 6 Z twice as big! | 7 B and how many times has this happened? |
8 Z nine times, in fifteen thousand years | 9 B so... not every Tuesday | 10 B and if it came today? | 11 Z satellites fail. and darkness, that may stay for months | 12 B and the trees? | 13 Z they will write the next line
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import space3 as S3
    import villa as V
    import wood as O
    from f402_crowd import place
    from f704_drillme import trunk
    from f705_chain import Eyes
    from f710_red import curtains
    from f712_stamp import ICE, storm
    from f713_jump import amber
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_river",)
SOURCES = [(0, 0, "University of Leeds (2023)"), (2, 2, "University of Leeds (2023)"), (4, 4, "University of Leeds (2023)"), (6, 6, "University of Leeds (2023)"), (8, 8, "University of Leeds (2023)"), (11, 11, "University of Leeds (2023)")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_drawer)), dict(t0=w(1) - .3, f=live(s_who)), dict(t0=w(2) - .3, f=live(s_river)), dict(t0=w(3) - .3, f=live(s_knock)), dict(t0=w(4) - .3, f=live(s_big)), dict(t0=w(5) - .3, f=live(s_bigger)),
            dict(t0=w(6) - .3, f=live(s_twice)), dict(t0=w(7) - .3, f=live(s_times)), dict(t0=w(8) - .3, f=live(s_nine)), dict(t0=w(9) - .3, f=live(s_tuesday)), dict(t0=w(10) - .3, f=live(s_today)),
            dict(t0=w(11) - .3, f=live(s_dark)), dict(t0=w(12) - .3, f=live(s_trees)), dict(t0=w(13) - .3, f=live(s_line))]


GOLD = (1, .40, .06)


def light(sky=(.34, .62, .78), key=(1, .84, .58), k=1.):
    K.world(sky, .95 * k)
    K.light("SUN", (-5, -4, 6), 2.4 * k, key, .05, (0, 0, 0))
    K.light("AREA", (-3.4, -3.6, 3.2), 80 * k, (1, .80, .54), 1.2, (0, 0, 1))
    K.light("AREA", (3.6, -2.8, 2.8), 65 * k, (.40, .70, 1), 1.5, (0, 0, 1))


def mud(name="mud", c=(.34, .20, .11)):
    return K.pbr(name, c, .55, bump=.7, bscale=7, coat=.35, col2=tuple(.6 * x for x in c), cscale=2.)


def pale(loc, h=.8, r=.13, seed=1, par=None):
    """A tree that has been in the mud for fourteen thousand years: white, broken off, still standing."""
    q = random.Random(seed)
    E = K.empty("pl", loc, par)
    m = K.pbr("plw", (.20, .185, .13), .8, bump=.6, bscale=14, col2=(.10, .075, .045), cscale=3.)
    n, k = 26, 14
    v = []
    for j in range(k + 1):
        for i in range(n):
            a = 6.2832 * i / n
            z = h * j / k
            rr = r * (1 + 1.1 * math.exp(-z * 9 / h * .6) + .10 * K.fbm(math.cos(a) * 2 + seed, math.sin(a) * 2, z * 3, 3))
            top = .16 * h * K.fbm(math.cos(a) * 3, math.sin(a) * 3 + seed, 2, 3) * (j == k)
            v.append((rr * math.cos(a) + .05 * h * math.sin(z * 2 + seed), rr * math.sin(a), z + top))
    K.mesh("p", v + [(.05 * h * math.sin(h * 2 + seed), 0, h * .94)], [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k) for i in range(n)] + [(k * n + i, k * n + (i + 1) % n, (k + 1) * n) for i in range(n)], m, E)
    for i in range(q.randrange(1, 4)):
        a, z = q.uniform(0, 6.28), h * q.uniform(.45, .85)
        K.tube("p", [(r * .6 * math.cos(a), r * .6 * math.sin(a), z), (r * 2.0 * math.cos(a), r * 2.0 * math.sin(a), z + .10), (r * 2.8 * math.cos(a), r * 2.8 * math.sin(a), z + .24)], r * .28, m, E, [1.2, .9, .3])
    return E


def bank(x0=-7, x1=7, y=1.2, h=2.2, seed=1, gap=None):
    """A river bank cut open: grass on top, then the ages, stripe by stripe."""
    cs = ((.16, .40, .08), (.24, .13, .06), (.52, .34, .18), (.36, .20, .10), (.62, .46, .28), (.30, .17, .09))
    zz = [h, h - .10, h - .45, h - .95, h - 1.35, h - 1.75, -.1]
    n = 90
    for i, c in enumerate(cs):
        m = K.pbr("bnk%d" % i, c, .95, bump=.8, bscale=9, col2=tuple(.72 * k for k in c), cscale=2.5)
        v = []
        for j in range(n + 1):
            x = lerp(x0, x1, j / n)
            if gap and gap[0] < x < gap[1]:
                pass
            f = lambda k: zz[k] + (.06 * math.sin(x * 1.3 + k * 2 + seed) if 0 < k < 6 else 0)   # noqa: E731
            yy = y + .10 * K.fbm(x * 1.2, i * 3 + seed, 1, 3)
            v += [(x, yy + .02 * i, f(i)), (x, yy + .02 * i + .05, f(i + 1))]
        K.mesh("bk", v, [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(n)], m)
    g = K.pbr("bkg", (.20, .46, .09), 1., bump=.9, bscale=18)
    K.mesh("bk", [(x0, y - .06, h), (x1, y - .06, h), (x1, y + 14, h + .6), (x0, y + 14, h + .6)], [(0, 1, 2, 3)], g)
    q = random.Random(seed)
    for i in range(170):
        x = q.uniform(x0, x1)
        K.prim("cone", "gs", g, None, loc=(x, y - .02 + q.uniform(-.06, .1), h + .04), rot=(q.uniform(-.1, .5), q.uniform(-.3, .3), 0), radius1=.022, radius2=.001, depth=q.uniform(.12, .26), vertices=6)


def s_drawer(S, T):
    """Ziad pulls. The whole hillside slides out, with a forest in it, folded in mud like silver in felt."""
    light()
    bank(-8, 8, 1.6, 2.6, 2)
    mm = mud()
    K.prim("cube", "gd", K.pbr("grv", (.50, .46, .40), .95, bump=1., bscale=16), None, loc=(0, 0, -.05), scale=(12, 8, .05), size=2)
    D = K.empty("dr", (.95, 0, 0))
    wd = K.pbr("bnc", (.42, .17, .06), .45, bump=.35, bscale=7, coat=.3)
    K.prim("cube", "d", wd, D, loc=(0, 0, .48), scale=(1.42, .07, .44), size=2, bevel=.04)
    for q in (-1, 1):
        K.prim("cube", "d", wd, D, loc=(q * 1.36, 1.3, .40), scale=(.05, 1.3, .34), size=2)
    K.prim("cube", "d", mm, D, loc=(0, 1.3, .42), scale=(1.32, 1.28, .20), size=2, bevel=.05)
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    for x in (-.6, .6):
        K.tube("d", [(x - .16, -.07, .52), (x - .16, -.17, .48), (x + .16, -.17, .48), (x + .16, -.07, .52)], .030, go, D)
    q = random.Random(4)
    for i in range(11):
        pale((q.uniform(-1.15, 1.15), .35 + .19 * i, .56), q.uniform(.45, 1.0), q.uniform(.07, .12), i + 1, D)
    K.prim("cube", "dk", K.pbr("5k", (.01, .01, .02), .04, coat=1.), None, loc=(.95, 1.50, .52), scale=(1.50, .10, .50), size=2)
    z, b = O.ziad((-1.30, -.60, 0), .5), O.burghi()

    def anim(t, lt, u):
        k = ease(seg(lt, .35, 1.7)) + .03 * math.sin(PI * seg(lt, 1.6, 2.1))
        D.location.y = lerp(1.52, -.35, k)
        q_ = ease(seg(lt, .0, .35))
        hands(z, HANG, ((lerp(.36, .56, q_), -.34, lerp(1.05, 1.18, q_), .1, .8), (-.36, -.32, 1.08, .1, .6)), q_)
        K.face(z, brows=.7, lids=.04, jaw=T.amp(t, "Z"), yaw=lerp(-.05, .4, .5 + .5 * math.sin(lt * 1.3)), blink=lt - 1.5)
        S3.wear(z)
        place(b, -.17, D.location.y - .27, .02 * math.sin(lt * 30) * (0 < k < .98), 1.5)     # he stands beside the handle and pulls it
        C.act(t, 0, look=(.5, -.1), wide=1, brow=.5, arms=(1.8, 1.8), blink=lt - 1.9)
        cam((lerp(1.9, .2, ease(u)), lerp(-4.0, -5.0, u), lerp(1.5, 2.2, u)), (.15, .2, lerp(1.15, 1.12, u)), 26, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_who(S, T):
    """Mud to the eyebrows. He has been digging for four seconds and wants names."""
    light((.52, .64, .60))
    bank(-8, 8, 2.0, 2.4, 5)
    K.prim("cube", "gd", mud("mud2", (.30, .17, .09)), None, loc=(0, 0, -.05), scale=(12, 8, .05), size=2)
    for i, (x, y, h) in enumerate(((.95, .35, .95), (1.75, .9, 1.3), (-1.7, .8, 1.1), (-2.4, 1.3, .8), (.3, 1.3, .9))):
        pale((x, y, -.02), h, .14, i + 3)
    b = O.burghi()
    mm = mud("mud3", (.26, .14, .07))
    hd, bd = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    for x, y, z, r in ((.16, -.14, .24, .09), (-.20, -.10, .18, .07), (.05, .05, .42, .11), (-.12, .02, .40, .08)):
        K.prim("ico_sphere", "m", mm, hd, loc=(x, y, z), scale=(1.2, 1, .6), subdivisions=4, radius=r)
    K.prim("ico_sphere", "m", mm, bd, loc=(.10, -.20, .12), scale=(1.1, .5, .9), subdivisions=4, radius=.09)
    SH = K.empty("sv", (0, 0, 0))
    K.tube("s", [(0, 0, -.1), (0, 0, .75)], .022, K.pbr("axw", (.62, .34, .12), .6), SH)
    K.mesh("s", [(-.12, 0, -.08), (.12, 0, -.08), (.13, .02, -.28), (0, .04, -.44), (-.13, .02, -.28)], [(0, 1, 2, 3, 4)], K.pbr("rls", (.75, .76, .80), .18, 1.), SH, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .02
    q = random.Random(2)
    CL = [(K.prim("ico_sphere", "cl", mm, None, subdivisions=2, radius=q.uniform(.02, .05)), [q.uniform(-1, 1) for _ in range(3)] + [q.random()]) for _ in range(26)]

    def anim(t, lt, u):
        s = seg(lt, .0, .55)
        for o, v in CL:
            g = lt - .1 - .25 * v[3]
            o.hide_render = g < 0 or g > 1.
            o.location = (-.1 + 1.3 * v[0] * max(0, g), -.5 - .8 * abs(v[1]) * max(0, g), max(.0, .1 + (2.8 + v[2]) * max(0, g) - 4.9 * max(0, g) ** 2))
        place(b, -.22, -.25, lerp(-.45, 0, ease(s)), lerp(-.5, .15, ease(s)))
        C.act(t, T.amp(t, "B"), look=(.4 * math.sin(lt * 4), .1), wide=.8, brow=-.8, tilt=.12 * math.sin(lt * 3), arms=(1.2, 1.75), blink=lt - .8)
        O.hold(SH, -.1, .12)
        cam((lerp(-1.1, .7, ease(u)), lerp(-3.0, -3.3, u), lerp(.6, 1.2, u)), (.12, 0, lerp(1.08, 1.12, u)), 28, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_river(S, T):
    """It comes round the corner with stones in its mouth, and tucks the forest in up to the chin."""
    light((.26, .56, .74), (1, .72, .40))
    K.prim("cube", "gd", K.pbr("ggr", (.24, .36, .12), 1., bump=.9, bscale=14), None, loc=(0, 4, -.30), scale=(14, 12, .05), size=2)
    q = random.Random(7)
    pc = [K.pbr("pnl%d" % i, c, .9, bump=.6, bscale=18) for i, c in enumerate(((.10, .30, .12), (.14, .38, .12), (.08, .24, .14)))]
    bk = O.bark("cdb", (.26, .085, .045), (.40, .15, .07), 3.)
    TR = []
    for i in range(24):
        x, y = q.uniform(-4.5, 4.5), q.uniform(.9, 6.5)
        E = K.empty("pn", (x, y, -.25))
        h = q.uniform(1.6, 2.5)
        K.tube("t", [(0, 0, 0), (.03, 0, h * .5), (0, 0, h)], .11, bk, E, [1.2, .9, .4])
        for j in range(4):
            K.prim("cone", "t", pc[(i + j) % 3], E, loc=(0, 0, h * (.55 + .16 * j)), radius1=.52 - .10 * j, radius2=.04, depth=.50, vertices=14)
        TR.append((E, i, x))
    n, m = 110, 60
    w = mud("rvm", (.42, .25, .12))
    RV = K.mesh("rv", [(0, 0, 0)] * ((n + 1) * (m + 1)), [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], w)
    fm = K.pbr("rfm", (.86, .74, .58), .7, sss=.3)
    FO = [(K.prim("ico_sphere", "fo", fm, None, subdivisions=3, radius=q.uniform(.07, .17)), [q.random() for _ in range(3)]) for _ in range(46)]
    RK = [(K.prim("ico_sphere", "rk", K.pbr("rkf", (.30, .28, .28), .9, bump=.8, bscale=8), None, subdivisions=3, radius=q.uniform(.07, .16)), [q.random() for _ in range(3)]) for _ in range(12)]
    DG = K.empty("dg", (.65, .30, 0))
    V.digits("14 000", amber(.5), 1.15, .10, .012, DG, (0, 0, 0))
    z = O.ziad((-1.75, -.75, 0), .45)
    K.prim("cylinder", "pd", K.pbr("rkf", (.30, .28, .28), .9, bump=.8, bscale=8), None, loc=(-1.75, -.75, -.25), radius=.55, depth=.50, vertices=40, bevel=.08)
    nw = len(T.lines[2]["words"])
    a = T.w(2, min(nw - 1, 1)) - T.w(2)

    def H(x, y, lt):
        fr = -6.5 + 7.6 * lt                                                             # the front of the flood
        k = ease(seg(fr - x, 0, 1.6))
        return -.45 + k * (.62 + .10 * math.sin(x * 2.1 - lt * 6 + y) + .06 * math.sin(y * 3 + lt * 5)) + .45 * math.exp(-((fr - x - .8) / .6) ** 2)

    def anim(t, lt, u):
        co = []
        for j in range(m + 1):
            for i in range(n + 1):
                x, y = lerp(-7, 7, i / n), lerp(-.2, 8.5, j / m)
                co += (x, y, H(x, y, lt) - .8 * (1 - ease(seg(y, -.2, .6))))
        RV.data.vertices.foreach_set("co", co)
        RV.data.update()
        fr = -6.5 + 7.6 * lt
        for o, r in FO:
            x = fr - 1.1 * r[0]
            y = lerp(.3, 6, r[1])
            o.location = (x, y, H(x, y, lt) + .06 + .15 * abs(math.sin(lt * 14 + r[2] * 9)))
            o.hide_render = x > 7.5
        for o, r in RK:
            x = fr - .5 - 1.6 * r[0]
            o.location = (x, lerp(.4, 3, r[1]), H(x, 1, lt) + .15 + .3 * abs(math.sin(lt * 7 + r[2] * 9)))
            o.rotation_euler = (lt * 5, lt * 7 * r[0], 0)
            o.hide_render = x > 7.5
        for E, i, x in TR:
            g = fr - x
            E.rotation_euler = (.03 * math.sin(lt * 5 + i), .30 * math.exp(-max(0, g) * 1.2) * (g > 0) + .06 * ease(seg(g, 0, 1)), 0)
        k = seg(lt, a, a + .35)
        DG.location.z = lerp(-1.6, .30, ease(k)) + .2 * math.sin(PI * k) + .04 * math.sin(lt * 3)
        DG.rotation_euler.y = .03 * math.sin(lt * 3.4)
        q_ = ease(seg(lt, .05, .4))
        hands(z, HANG, ((lerp(.36, .54, q_), -.34, lerp(1.05, 1.32, q_), .1, .8), (-.36, -.32, 1.08, .1, .6)), q_)
        K.face(z, brows=.8, lids=.02, jaw=T.amp(t, "Z"), yaw=.4, blink=lt - 1.4)
        S3.wear(z)
        cam((lerp(-2.4, .3, ease(u)), lerp(-4.6, -5.6, u), lerp(1.2, 2.2, u)), (-.10, .5, lerp(1.15, 1.10, u)), 25, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_knock(S, T):
    """A very old door in a very old stump. He knocks. Something inside turns over."""
    light((.52, .40, .60), (1, .70, .46))
    bank(-8, 8, 2.4, 2.4, 9)
    K.prim("cube", "gd", mud("mud2", (.30, .17, .09)), None, loc=(0, 0, -.05), scale=(12, 8, .05), size=2)
    E = pale((.80, .35, -.02), 1.75, .40, 21)
    dr = K.pbr("dor", (.12, .36, .34), .5, bump=.3, bscale=10, coat=.3)
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    D = K.empty("d", (.80, -.18, .10))
    v = [(-.21, 0, 0), (.21, 0, 0)] + [(.21 * math.cos(PI * i / 16), 0, .52 + .21 * math.sin(PI * i / 16)) for i in range(17)]
    K.mesh("d", v, [tuple(range(len(v)))], dr, D, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .05
    K.prim("torus", "d", go, D, loc=(0, -.06, .46), rot=(PI / 2, 0, 0), major_radius=.055, minor_radius=.012, major_segments=30)
    K.tube("d", [(-.24, -.01, 0), (-.24, -.01, .52)] + [(-.24 * math.cos(PI * i / 12), -.01, .52 + .24 * math.sin(PI * i / 12)) for i in range(1, 12)] + [(.24, -.01, .52), (.24, -.01, 0)], .030, K.pbr("trs", (.30, .14, .06), .3, coat=.7), D)
    GL = [K.light("AREA", (.80, -.40, .5), 0, GOLD, .4, (.80, -2, .6))]
    sl = K.prim("cube", "sl", K.pbr("slt", GOLD, .5, emit=GOLD, es=3.), D, loc=(0, -.055, .02), scale=(.18, .006, .010), size=2)
    for i, (x, y, h) in enumerate(((1.95, .9, 1.3), (-1.9, .9, 1.1), (-2.6, 1.4, .8))):
        pale((x, y, -.02), h, .14, i + 13)
    b = O.burghi()

    def anim(t, lt, u):
        kn = max(0, math.sin(lt * 16)) * (.15 < lt < 1.0)
        g = seg(lt, 1.0, 1.3)
        place(b, -.10, -.42, 0, .75)
        C.act(t, T.amp(t, "B"), look=(.6, -.3), wide=lerp(.5, 1, g), brow=lerp(.3, -.7, g), tilt=.16, arms=(1.5 + .30 * kn, 1.1), blink=lt - .7)
        D.rotation_euler.y = .02 * math.sin(lt * 50) * g
        E.rotation_euler.y = .015 * math.sin(lt * 40) * g
        GL[0].data.energy = 26 * g * (.8 + .2 * math.sin(lt * 11))
        sl.scale.z = .010 + .012 * g
        cam((lerp(1.0, -.4, ease(u)), lerp(-3.1, -3.3, u), lerp(1.5, 1.0, u)), (.25, 0, lerp(1.0, 1.02, u)), 27, roll=lerp(-.09, .05, u))
        return {}
    return anim


def crown(par, r=.2, z=.2):
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    E = K.empty("cr", (0, 0, z), par)
    n = 60
    v = []
    for i in range(n):
        a = 2 * PI * i / n
        h = .5 + .5 * abs(math.cos(a * 2.5)) ** 3
        v += [(r * math.cos(a), r * math.sin(a), 0), (r * 1.18 * math.cos(a), r * 1.18 * math.sin(a), r * h)]
    K.mesh("c", v, [(2 * i, 2 * ((i + 1) % n), 2 * ((i + 1) % n) + 1, 2 * i + 1) for i in range(n)], go, E).modifiers.new("t", "SOLIDIFY").thickness = .02
    for i in range(5):
        a = 2 * PI * i / 5
        K.prim("uv_sphere", "c", K.pbr("rby", (.90, .03, .08), .05, coat=1.), E, loc=(r * 1.06 * math.cos(a), r * 1.06 * math.sin(a), r * .28), scale=(r * .12,) * 3)
    return E


def s_big(S, T):
    """Out of the white wood: gold, crowned, and wider than the shot."""
    light((.30, .18, .42), (1, .60, .40), .8)
    bank(-8, 8, 2.8, 2.2, 12)
    K.prim("cube", "gd", mud("mud2", (.30, .17, .09)), None, loc=(0, 0, -.05), scale=(12, 8, .05), size=2)
    for i, (x, y, h) in enumerate(((.75, .75, .85), (2.3, 1.2, 1.1), (-2.2, 1.3, 1.0), (-3.0, 1.7, .8), (3.1, 1.8, .9))):
        pale((x, y, -.02), h, .26 if i == 0 else .14, i + 23)
    ST, spin, y = storm(GOLD, .60, 5)
    crown(ST, .20, .30).location = (0, -.10, .28)
    L = K.light("POINT", (.75, -.2, 2.), 60, GOLD, .3)
    z, b = O.ziad((-1.50, -.30, 0), .5), O.burghi()
    nw = len(T.lines[4]["words"])
    a = T.w(4, 1) - T.w(4)

    def anim(t, lt, u):
        spin(t, 2.0)
        k = ease(seg(lt, a - .1, a + .8))
        ST.scale = (max(.001, k * 1.05),) * 3
        ST.location = (.75 + .05 * math.sin(lt * 2), .70, lerp(.75, 2.05, k) + .06 * math.sin(lt * 2.6))
        ST.rotation_euler = (0, .10 * math.sin(lt * 1.7), 0)
        y.look(.4 * math.sin(lt * 1.6), -.4, .30)
        L.data.energy = 70 * k
        q = ease(seg(lt, .1, .5))
        hands(z, HANG, ((lerp(.36, .58, q), -.32, lerp(1.05, 1.54, q), .1, .8), (lerp(-.36, -.52, q), -.32, lerp(1.05, 1.36, q), .1, .8)), q)
        K.face(z, brows=.9, lids=.0, jaw=T.amp(t, "Z"), yaw=lerp(-.1, .4, .5 + .5 * math.sin(lt * 1.3)), blink=lt - 1.7)
        S3.wear(z)
        place(b, 2.0, -.45, 0, lerp(-.5, -.8, k))
        C.act(t, 0, look=(-.5, .8 * k), wide=1, brow=-.8, nod=-.12 * k, tilt=.03 * math.sin(lt * 30) * k, arms=(lerp(1.2, 2.2, k),) * 2, blink=9)
        cam((lerp(-1.4, .5, ease(u)), lerp(-3.9, -5.2, ease(u)), lerp(.8, 1.4, u)), (.10, .2, lerp(1.20, 1.42, u)), 25, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_bigger(S, T):
    """He holds his own storm a little closer. It is trembling. So is he."""
    light((.30, .18, .42), (1, .60, .40), .8)
    bank(-8, 8, 2.8, 2.4, 14)
    K.prim("cube", "gd", mud("mud2", (.30, .17, .09)), None, loc=(0, 0, -.05), scale=(12, 8, .05), size=2)
    ST, spin, y = storm(ICE, .20, 1)
    b = O.burghi()
    L = K.light("AREA", (1.6, -1.6, 2.6), 55, GOLD, .9, (0, 0, 1.1))
    P = K.light("POINT", (0, -.8, .9), 9, ICE, .1)

    def anim(t, lt, u):
        spin(t, 3.5)
        s = .012 * math.sin(lt * 46)
        place(b, -.05 + s, -.10, 0, .12)
        C.act(t, T.amp(t, "B"), look=(.6, .7), wide=1, brow=-1, tilt=.10 + s * 2, nod=-.04, arms=(1.42, 1.42), blink=9)
        ST.location = (.04 + s, -.56, .74 + s)
        ST.rotation_euler.y = .1 * math.sin(lt * 5)
        y.look(.6, .7, 0)
        L.data.energy = 45 + 20 * math.sin(lt * 5)
        cam((lerp(-1.0, .6, ease(u)), lerp(-2.9, -2.6, u), lerp(1.7, 1.2, u)), (.05, 0, lerp(1.06, 1.14, u)), 28, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_twice(S, T):
    """A pair of old scales. On one side, the gold one. On the other: ours, and then ours again."""
    K.world((.05, .19, .20), 1.0)
    K.light("AREA", (-3.4, -3.4, 3.2), 150, (1, .76, .46), 1.1, (0, 0, 1))
    K.light("AREA", (3.4, -2.4, 2.8), 90, (.35, .75, 1), 1.4, (0, 0, 1))
    K.light("AREA", (0, 4, 4), 190, (1, .50, .22), 2., (0, .5, 1))
    K.prim("cube", "fl", K.pbr("fl15", (.05, .20, .20), .25, coat=.5), None, loc=(0, 1, -.05), scale=(12, 8, .05), size=2)
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    V.lathe("ps", [(0, 0), (.42, 0), (.40, .06), (.12, .12), (.055, .30), (.05, 1.9), (.10, 1.98), (.05, 2.08), (0, 2.12)], go, None, n=60).location = (.70, .40, 0)
    BM = K.empty("bm", (.70, .40, 1.95))
    K.tube("b", [(-1.15, 0, .02), (0, 0, .06), (1.15, 0, .02)], .036, go, BM, [.7, 1.3, .7])
    PN = []
    for q in (-1, 1):
        E = K.empty("pn", (0, 0, 0))
        V.lathe("p", [(0, -.10), (.30, -.05), (.44, .03), (.46, .03), (.31, -.075), (0, -.125)], go, E, n=60)
        for i in range(3):
            a = 2 * PI * i / 3 + .5
            K.tube("p", [(.45 * math.cos(a), .45 * math.sin(a), .03), (0, 0, .80)], .008, go, E)
        PN.append((E, q))
    A, spA, yA = storm(GOLD, .28, 5)
    crown(A, .10, .15).location = (0, -.05, .14)
    B = [storm(ICE, .16, i + 1) for i in range(2)]
    z = O.ziad((-1.55, -.35, 0), .5)
    b = O.burghi()

    def anim(t, lt, u):
        spA(t, 2.)
        k1, k2 = seg(lt, .15, .45), seg(lt, .75, 1.05)
        th = .26 - .13 * ease(seg(lt, .42, .62)) - .13 * ease(seg(lt, 1.02, 1.25)) + .03 * math.sin(lt * 5) * math.exp(-max(0, lt - 1.2) * 1.2)
        BM.rotation_euler.y = -th
        for E, q in PN:
            E.location = (.70 + q * 1.15 * math.cos(th), .40, 1.95 + q * 1.15 * math.sin(th) - .80)
        A.location = PN[0][0].location + Vector((0, 0, .32))
        yA.look(.5, 0, .25)
        for i, (E, sp, y) in enumerate(B):
            sp(t + i, 2.6)
            k = (k1, k2)[i]
            E.location = PN[1][0].location + Vector((-.19 + .38 * i, -.04, .20 + 2.4 * (1 - k) ** 1))
            E.scale = (max(.001, min(1, k * 4)),) * 3
            y.look(-.5, 0, 0)
        kk = ease(seg(lt, .05, .4))
        hands(z, HANG, ((lerp(.36, .54, kk), -.36, lerp(1.05, 1.36, kk), .1, .9), (-.36, -.32, 1.08, .1, .6)), kk)
        K.face(z, brows=.7, lids=.03, jaw=T.amp(t, "Z"), yaw=.38, blink=9)
        S3.wear(z)
        place(b, 2.70, -.25, 0, -.7)
        C.act(t, 0, look=(-.5, .2), wide=1, brow=-.6, arms=(1.4, 1.4), blink=lt - 1.2)
        cam((lerp(1.7, -.2, ease(u)), lerp(-4.1, -4.8, u), lerp(1.0, 1.6, u)), (.45, .1, lerp(1.24, 1.28, u)), 25.5, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_times(S, T):
    """He tries to count on his claws. There are four of them, and that is a problem."""
    K.world((.72, .34, .26), .9)
    K.light("AREA", (-3.2, -3.2, 3.0), 130, (1, .80, .52), 1.1, (0, 0, 1))
    K.light("AREA", (3.2, -2.4, 2.6), 80, (.40, .75, 1), 1.4, (0, 0, 1))
    K.light("AREA", (0, 3, 3.6), 150, (1, .50, .25), 1.6, (0, 0, 1))
    K.prim("cube", "fl", K.pbr("dkt2", (.30, .10, .04), .35, bump=.3, bscale=4, coat=.4), None, loc=(0, 1, -.05), scale=(9, 6, .05), size=2)
    b = O.burghi()
    B = [storm(ICE if i % 2 else GOLD, .11, i + 11) for i in range(7)]

    def anim(t, lt, u):
        for i, (E, sp, y) in enumerate(B):
            sp(t + i, 3)
            a = 2 * PI * i / 7 + lt * 1.5
            E.location = (.98 * math.cos(a), -.02 + .42 * math.sin(a), 1.62 + .22 * math.sin(a * 2 + lt) + .15)
            E.scale = (ease(seg(lt, .08 * i, .08 * i + .25)) + .001,) * 3
            y.look(0, 0, 0)
        place(b, 0, -.05, 0, .10 * math.sin(lt * 2))
        C.act(t, T.amp(t, "B"), look=(.8 * math.cos(lt * 3 + .5), .4 + .3 * math.sin(lt * 3)), wide=1, brow=.4, tilt=.14 * math.sin(lt * 3), arms=(1.6 + .25 * math.sin(lt * 9), 1.6 - .25 * math.sin(lt * 9)), blink=lt - 1.2)
        cam((lerp(1.0, -.7, ease(u)), lerp(-3.0, -3.4, u), lerp(.8, 1.3, u)), (0, 0, lerp(1.12, 1.20, u)), 28, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_nine(S, T):
    """Fifteen thousand years as one long ribbon of wood; on it, nine flames."""
    K.world((.035, .055, .14), 1.05)
    K.light("AREA", (-3.4, -3.4, 3.2), 130, (1, .72, .42), 1.1, (0, 0, 1))
    K.light("AREA", (3.4, -2.4, 2.8), 85, (.35, .70, 1), 1.4, (0, 0, 1))
    K.light("AREA", (0, 6, 4), 160, (.60, .30, .85), 2., (0, 2, .5))
    K.prim("cube", "fl", K.pbr("fl16", (.04, .07, .18), .15, coat=.7), None, loc=(0, 3, -.05), scale=(14, 12, .05), size=2)
    n = 220

    def P(k):
        """The ribbon runs from the front and winds back into the dark."""
        y = lerp(-.35, 7.5, k ** 1.15)
        return Vector((.55 + 1.55 * math.sin(k * 9.5 + .3) * (1 - .15 * k), y, .22 + .55 * k + .16 * math.sin(k * 14)))
    li, dk = K.pbr("rdl", (.86, .54, .24), .5, bump=.5, bscale=9, coat=.3), K.pbr("rdd", (.36, .13, .04), .5, bump=.5, bscale=9, coat=.3)
    v = []
    for i in range(n + 1):
        p, d = P(i / n), (P(min(1, i / n + .004)) - P(max(0, i / n - .004)))
        s = Vector((-d.y, d.x, 0)).normalized() * .26
        v += [p - s, p + s]
    o = K.mesh("rb", v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)], li)
    o.data.materials.append(dk)
    for i, f in enumerate(o.data.polygons):
        f.material_index = i % 4 == 0
    o.modifiers.new("t", "SOLIDIFY").thickness = .09
    KS = [.03, .10, .19, .29, .40, .50, .62, .75, .90]
    F = []
    for i, k in enumerate(KS):
        E = K.empty("fl", P(k))
        K.prim("cylinder", "f", K.pbr("wax", (.95, .86, .66), .5, sss=.6), E, loc=(0, 0, .10), radius=.055, depth=.22, vertices=30, bevel=.01)
        f = K.prim("uv_sphere", "f", K.pbr("ffg", GOLD, .5, emit=GOLD, es=3.4), E, loc=(0, 0, .34), scale=(.055, .055, .13))
        F.append((E, f, K.light("POINT", P(k) + Vector((0, -.05, .42)), 0, (1, .55, .22), .08)))
    DG = K.empty("dg", (1.05, 1.1, 0))
    V.digits("9", amber(.5), 2.6, .20, .02, DG, (0, 0, 0))
    z, b = O.ziad((-1.55, -.35, 0), .5), O.burghi()
    e = max(1.4, T.we(8) - T.w(8) - .4)

    def anim(t, lt, u):
        for i, (E, f, L) in enumerate(F):
            s = .15 + e * .75 * i / 8
            k = ease(seg(lt, s, s + .22))
            f.scale = (.055 * k + .0001, .055 * k + .0001, (.13 + .02 * math.sin(t * 13 + i * 2)) * k + .0001)
            L.data.energy = 9 * k * (.9 + .1 * math.sin(t * 17 + i))
        k = seg(lt, .30, .65)
        DG.location.z = lerp(-2.6, .95, ease(k)) + .2 * math.sin(PI * k) + .04 * math.sin(lt * 2)
        DG.rotation_euler.z = .10 * math.sin(lt * 1.5)
        kk = ease(seg(lt, .1, .5))
        hands(z, HANG, ((lerp(.36, .54, kk), -.34, lerp(1.05, 1.24, kk), .1, .8), (-.36, -.32, 1.08, .1, .6)), kk)
        K.face(z, brows=.5, lids=.05, jaw=T.amp(t, "Z"), yaw=lerp(-.05, .42, .5 + .5 * math.sin(lt * 1.2)), blink=lt - 1.6)
        S3.wear(z)
        place(b, 2.45, -.30, 0, -.6)
        C.act(t, 0, look=(-.4, .3), wide=.9, brow=.4, arms=(1.2, 1.2), blink=lt - 2.)
        cam((lerp(-1.5, .5, ease(u)), lerp(-4.0, -4.9, u), lerp(2.6, 1.8, u)), (.35, .3, lerp(1.10, 1.24, u)), 26, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_tuesday(S, T):
    """Deck chair, dark glasses, a glass of machine oil with a straw. Behind him the storms queue politely and are sent home."""
    light((.24, .66, .80), (1, .86, .56))
    K.prim("cube", "gd", K.pbr("snd", (.86, .66, .36), .95, bump=.8, bscale=16), None, loc=(0, 0, -.05), scale=(12, 9, .05), size=2)
    cl = [K.pbr("dck%d" % i, c, .85, bump=.2, bscale=40) for i, c in enumerate(((.90, .20, .10), (.96, .90, .78)))]
    wd = K.pbr("bnc", (.42, .17, .06), .45, bump=.35, bscale=7, coat=.3)
    for i in range(6):
        x0 = -.30 + .10 * i
        v = []
        for j in range(17):
            k = j / 16
            v += [(x0, lerp(-.50, .62, k), .34 - .20 * math.sin(PI * min(1, k * 1.3)) + 1.05 * k ** 2.2), (x0 + .10, lerp(-.50, .62, k), .34 - .20 * math.sin(PI * min(1, k * 1.3)) + 1.05 * k ** 2.2)]
        K.mesh("dk", v, [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(16)], cl[i % 2])
    for q in (-1, 1):
        K.tube("dk", [(q * .33, .62, 1.21), (q * .33, -.40, .0)], .025, wd)
        K.tube("dk", [(q * .33, -.52, .35), (q * .33, .50, .0)], .025, wd)
    UM = K.empty("um", (.72, .45, 0))
    K.tube("u", [(0, 0, 0), (0, 0, 2.3)], .025, wd, UM)
    for i in range(12):
        a0, a1 = 2 * PI * i / 12, 2 * PI * (i + 1) / 12
        v = []
        for j in range(9):
            r = 1.05 * j / 8
            v += [(r * math.cos(a0), r * math.sin(a0), 2.35 - .34 * (j / 8) ** 2), (r * math.cos(a1), r * math.sin(a1), 2.35 - .34 * (j / 8) ** 2)]
        K.mesh("u", v, [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(8)], cl[i % 2], UM)
    b = O.burghi()
    hd = bpy.data.objects["b_head"]
    bk = K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    GG = K.empty("gg", (0, 0, 0), hd)
    for q in (-1, 1):
        K.prim("cylinder", "g", bk, GG, loc=(q * .125, -.335, .205), rot=(PI / 2, 0, 0), scale=(1, .85, 1), radius=.115, depth=.03, vertices=50, bevel=.01)
    K.tube("g", [(-.06, -.34, .23), (.06, -.34, .23)], .014, bk, GG)
    DR = K.empty("dr", (0, 0, 0))
    V.lathe("d", [(0, 0), (.07, 0), (.085, .20), (.075, .20), (.06, .015), (0, .015)], K.pbr("skg", (.70, .92, 1), .03, coat=1., alpha=.35), DR, n=40)
    K.prim("cylinder", "d", K.pbr("oil", (1, .50, .06), .08, coat=1., emit=(1, .4, .03), es=.25), DR, loc=(0, 0, .08), radius=.068, depth=.13, vertices=36)
    K.tube("d", [(.02, 0, .03), (.04, 0, .24), (.10, 0, .30)], .010, cl[0], DR)
    B = [storm((ICE, GOLD, (.72, .28, 1), (.2, .85, .45))[i], .22, 31 + i) for i in range(4)]

    def anim(t, lt, u):
        for i, (E, sp, y) in enumerate(B):
            sp(t + i, 1.6)
            x = -3.0 + 1.35 * i + .5 * lt * .6
            E.location = (x, 3.0, .75 + .10 * abs(math.sin(lt * 3 + i)))
            y.look(-.4, -.1, .45)
        place(b, .0, -.02, .28, .12 * math.sin(lt * 1.5))
        k = ease(seg(lt, .5, .8))                                                        # the glasses come down for one look over the top
        GG.location, GG.rotation_euler = (0, 0, -.10 * k), (-.12 * k, 0, 0)
        C.act(t, T.amp(t, "B"), look=(.2, .4 * k), wide=.4, brow=.8, tilt=.12, nod=-.05, arms=(1.65, 1.0), blink=9)
        O.hold(DR, .02, .1)
        cam((lerp(-1.2, .7, ease(u)), lerp(-3.4, -3.7, u), lerp(.9, 1.4, u)), (.12, .1, lerp(1.26, 1.30, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


def town(seed=1, y0=2.6):
    """A modern street of towers at night, with windows that can be put out one block at a time. Returns [(x, y, window material)]."""
    q = random.Random(seed)
    pal = [(.05, .07, .16), (.08, .06, .18), (.04, .10, .17), (.10, .07, .14)]
    out = []
    for r in range(3):
        for i in range(9):
            x, y = (i - 4) * 1.65 + q.uniform(-.2, .2), y0 + 2.6 * r
            w, h = q.uniform(.55, .74), q.uniform(1.6, 3.4) + .9 * r
            K.prim("cube", "tw", K.pbr("twr%d" % ((i + r) % 4), pal[(i + r) % 4], .4, coat=.3), None, loc=(x, y, h / 2 - .1), scale=(w, .55, h / 2), size=2, bevel=.03)
            c = q.choice(((1, .70, .32), (1, .82, .50), (.55, .85, 1), (1, .55, .25)))
            m = K.pbr("win%d_%d" % (r, i), c, .4, emit=c, es=1.7)
            v, f = [], []
            nx, nz = 4, int(h / .34)
            for a in range(nx):
                for b in range(nz):
                    if q.random() < .24:
                        continue
                    cx, cz = x - w + (a + .5) * 2 * w / nx, .22 + b * .34
                    if cz > h - .3:
                        continue
                    k = len(v)
                    v += [(cx - .085, y - .565, cz - .10), (cx + .085, y - .565, cz - .10), (cx + .085, y - .565, cz + .10), (cx - .085, y - .565, cz + .10)]
                    f.append((k, k + 1, k + 2, k + 3))
            if f:
                K.mesh("wi", v, f, m, None, smooth=False)
                out.append((x, y, m))
    return out


def put(m, es):
    n = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    n.inputs["Emission Strength"].default_value = es


def roof(k=1.):
    K.world((.030, .050, .13), 1.05)
    K.light("AREA", (-3.4, -3.4, 3.2), 110 * k, (1, .72, .44), 1.1, (0, 0, 1))
    K.light("AREA", (3.4, -2.4, 2.8), 85 * k, (.35, .65, 1), 1.4, (0, 0, 1))
    K.prim("cube", "rf", K.pbr("rft", (.16, .13, .17), .8, bump=.4, bscale=10), None, loc=(0, .1, -.05), scale=(7, 1.4, .05), size=2)
    K.prim("cube", "rf", K.pbr("rfw", (.40, .20, .13), .8, bump=.5, bscale=8), None, loc=(0, 1.45, .14), scale=(7, .10, .22), size=2, bevel=.02)


def dish(loc, s=1., rot=0.):
    E = K.empty("ds", loc)
    E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
    w = K.pbr("plt", (.96, .97, .98), .12, coat=1.)
    K.tube("d", [(0, 0, 0), (0, 0, .5)], .03, w, E)
    D = K.empty("dd", (0, 0, .58), E)
    D.rotation_euler = (.9, 0, 0)
    V.lathe("d", [(0, 0), (.16, .02), (.32, .10), (.34, .10), (.17, -.005), (0, -.02)], w, D, n=50)
    K.tube("d", [(0, 0, 0), (0, 0, .26)], .012, w, D)
    K.prim("uv_sphere", "d", K.pbr("rdk", (.90, .03, .03), .5, emit=(1, .05, .03), es=.5), D, loc=(0, 0, .27), scale=(.03, .03, .03))
    return E


def s_today(S, T):
    """A roof in our own time: a thousand lit windows, a telephone in his claw, no worries at all. Until he hears himself."""
    roof()
    town(3)
    dish((1.75, .85, 0), 1.2, .3)
    dish((-1.9, .95, 0), .9, -.4)
    b = O.burghi()
    PH = K.empty("ph", (0, 0, 0))
    K.prim("cube", "p", K.pbr("5k", (.01, .01, .02), .04, coat=1.), PH, scale=(.075, .010, .145), size=2, bevel=.012)
    K.prim("cube", "p", K.pbr("scr", (.35, .75, 1), .4, emit=(.35, .75, 1), es=1.6), PH, loc=(0, -.011, 0), scale=(.065, .002, .125), size=2)
    L = K.light("AREA", (0, -.8, 1.4), 6, (.4, .8, 1), .2, (0, 0, 1.3))

    def anim(t, lt, u):
        k = ease(seg(lt, .7, 1.0))
        place(b, -.10, -.20, 0, lerp(.25, -.05, k))
        C.act(t, T.amp(t, "B"), look=(lerp(.4, 0, k), lerp(-.1, .7, k)), wide=lerp(.4, 1, k), brow=lerp(.6, -.7, k), tilt=.10, nod=lerp(.04, -.10, k), arms=(1.75, 1.1), blink=lt - .5)
        O.hold(PH, .14, .12)
        cam((lerp(1.1, -.6, ease(u)), lerp(-3.1, -3.4, u), lerp(.8, 1.3, u)), (.05, .1, lerp(1.18, 1.26, u)), 26, roll=lerp(.09, -.05, u))
        return {}
    return anim


def satel(s=1.):
    E = K.empty("sa", (0, 0, 0))
    E.scale = (s,) * 3
    go, pn = K.pbr("sgo", (1, .62, .20), .3, 1., bump=.6, bscale=20), K.pbr("spn", (.04, .12, .42), .12, coat=1.)
    K.prim("cube", "s", go, E, scale=(.16, .16, .22), size=2, bevel=.02)
    for q in (-1, 1):
        K.tube("s", [(q * .16, 0, 0), (q * .30, 0, 0)], .014, go, E)
        for i in range(3):
            K.prim("cube", "s", pn, E, loc=(q * (.42 + .25 * i), 0, 0), scale=(.115, .008, .17), size=2, bevel=.006)
    y = Eyes(E, (0, -.17, .05), .065, 1.1, (.8, .5, .16))
    V.lathe("s", [(0, 0), (.08, .02), (.13, .08)], K.pbr("plt", (.96, .97, .98), .12, coat=1.), E, n=30).location = (0, 0, -.33)
    return E, y


def s_dark(S, T):
    """Up there, they close their eyes one by one. Down here, the street goes out, house after house, and Ziad lights a match."""
    roof(.75)
    W_ = town(5)
    ct = curtains(4, (1, .07, .03), .45, .26, "ct4")
    SA = [satel(s) for s in (.62, .48, .54)]
    z, b = O.ziad((-1.05, -.15, 0), .4), O.burghi()
    CN = K.prim("cylinder", "ln", K.pbr("wax", (.80, .50, .18), .5, sss=.3), None, radius=.030, depth=.26, vertices=36, bevel=.008)
    f = K.prim("uv_sphere", "fm", K.pbr("flm", (1, .62, .18), .5, emit=(1, .50, .12), es=5.), None, scale=(.022, .022, .06))
    L = K.light("POINT", (0, -.3, 1.4), 0, (1, .56, .22), .08)
    nw = len(T.lines[11]["words"])
    a = T.w(11, min(2, nw - 1)) - T.w(11)                                                # "darkness"
    KY = [l for l in bpy.data.objects if l.type == "LIGHT" and l is not L]
    E0 = [l.data.energy for l in KY]

    def anim(t, lt, u):
        ct(lt, ease(seg(lt, .0, .8)), (-9, 9, 9.5, .4, 4.2, 3.4))
        for i, (E, y) in enumerate(SA):
            g = max(0, lt - .35 - .30 * i)
            E.location = (-1.9 + 1.75 * i + .10 * lt, 2.0, 2.75 + .22 * (i % 2) - .16 * g * g)
            E.rotation_euler = (0, .15 * math.sin(lt + i) + .9 * g * (1 if i % 2 else -1) * .6, .2)
            y.look(0, -.2, ease(seg(g, 0, .25)))
        for x, y_, m in W_:
            s = a + .10 + .10 * (x + 6.6) / 1.65 + .10 * (y_ - 2.6) / 2.6
            put(m, 1.7 * (1 - seg(lt, s, s + .10)) * (1 if lt < s - .15 or math.sin(lt * 60) > -.2 else .2))
        d = ease(seg(lt, a, a + 1.1))
        for l, e in zip(KY, E0):
            l.data.energy = e * lerp(1, .34, d)
        c = ease(seg(lt, a + .6, a + .9))
        L.data.energy = 13 * c * (1 + .10 * math.sin(t * 17))
        k = ease(seg(lt, .1, .5))
        hands(z, HANG, ((lerp(.36, lerp(.52, .24, c), k), lerp(-.32, -.46, c), lerp(1.05, lerp(1.50, 1.22, c), k), .1, lerp(.8, .3, c)), (-.36, -.32, 1.08, .1, .6)), k)
        K.face(z, brows=lerp(.6, .2, c), lids=.06, jaw=T.amp(t, "Z"), yaw=lerp(.3, .1, c), pitch=lerp(-.08, .02, c), blink=lt - 1.7)
        S3.wear(z)
        CN.location = (-.74, -.60, 1.27)
        CN.scale = (max(.001, c),) * 3
        f.location = CN.location + Vector((0, 0, .185))
        f.scale = (.022 * c + .0001, .022 * c + .0001, (.06 + .012 * math.sin(t * 15)) * c + .0001)
        L.location = CN.location + Vector((0, -.16, .30))
        place(b, .72, -.20, 0, lerp(-.1, -.5, c))
        C.act(t, 0, look=(lerp(0, -.5, c), lerp(.9, 0, c)), wide=1, brow=-.8, nod=lerp(-.14, 0, c), arms=(lerp(1.2, 2.0, d),) * 2, tilt=.03 * math.sin(lt * 30) * d, blink=9)
        cam((lerp(-1.5, .4, ease(u)), lerp(-4.2, -4.6, u), lerp(.9, 1.5, u)), (.0, .2, lerp(1.62, 1.36, ease(u))), 25, roll=lerp(-.06, .04, u))
        return {}
    return anim


def grove(k=1., col=(.0, .85, .30), seed=31, n=16, r0=6.):
    """A park in the blackout, under a sky that is on fire in green and rose. Returns the move of the sky."""
    K.world((.020, .055, .095), 1.1 * k)
    K.light("AREA", (-3.4, -3.4, 3.0), 60 * k, (1, .66, .38), 1.1, (0, 0, 1))
    K.light("AREA", (3.4, -2.6, 2.8), 75 * k, (.30, .95, .75), 1.4, (0, 0, 1))
    K.light("AREA", (0, 6, 5), 220 * k, (.25, 1, .65), 2.4, (0, 0, 1))
    h = O.ground(seed, 4., col=(.04, .13, .07), col2=(.07, .20, .08), amp=.8)
    O.forest(n, seed, r0, 15, h, cols=[(.06, .24, .14), (.05, .20, .16), (.10, .28, .12)])
    A, B = curtains(4, col, .75, .30, "gr"), curtains(2, (.95, .05, .04), .50, .28, "gp")

    def move(lt):
        A(lt, 1, (-13, 13, 17, .8, 4.6, 6.))
        B(lt + 5, 1, (-10, 12, 16, .8, 8.0, 5.))
    return h, move


def s_trees(S, T):
    """He asks the nearest one. It has seen eight of these; it is not impressed."""
    h, sky = grove()
    E, ey, m = trunk((.80, .80, 0), .62, 6., 12., True)
    b = O.burghi()
    CN = K.empty("cn", (0, 0, 0))
    K.prim("cylinder", "c", K.pbr("wax", (.95, .86, .66), .5, sss=.6), CN, radius=.035, depth=.16, vertices=30)
    f = K.prim("uv_sphere", "c", K.pbr("flm", (1, .62, .18), .5, emit=(1, .50, .12), es=5.), CN, loc=(0, 0, .125), scale=(.020, .020, .055))
    L = K.light("POINT", (0, 0, 0), 20, (1, .56, .22), .08)

    def anim(t, lt, u):
        sky(lt)
        for p, l, q in ey:
            l.location.z = 1.725
            p.location.x, p.location.z = .20 * q - .05, 1.57
        m.scale = (.14, .05, .03)
        place(b, -.55, -.20, 0, lerp(.2, .85, ease(seg(lt, .1, .4))))
        C.act(t, T.amp(t, "B"), look=(.5, .5), wide=.9, brow=-.3, tilt=.12, nod=-.06, arms=(1.2, 1.9), blink=lt - .7)
        O.hold(CN, .08, 0)
        f.scale.z = .055 + .010 * math.sin(t * 15)
        L.location = CN.location + Vector((0, -.12, .16))
        cam((lerp(-1.2, .6, ease(u)), lerp(-3.4, -3.2, u), lerp(.8, 1.2, u)), (.10, 0, lerp(1.22, 1.26, u)), 27, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_line(S, T):
    """A slab as large as a table, a quill in a wooden hand, and a blue line that draws itself all the way round."""
    h, sky = grove(1.1, (.0, .80, .42), 33, 9, 9.)
    E, ey, m = trunk((.95, 1.35, 0), .62, 6., 12., True)
    SL, _ = O.slab(None, .80, .16, 15, 97., (.72, .20, .62), (.42, 0, 0), wob=.045)
    O.stump((.72, .30, 0), .42, .44, 9., 12.)
    RG = K.empty("rg", (0, 0, .175), SL)
    n = 90
    bl = K.pbr("blr3", ICE, .3, emit=ICE, es=.6)
    R = .70
    pts = [(R * math.cos(-PI / 2 + 2 * PI * i / n), R * math.sin(-PI / 2 + 2 * PI * i / n), 0) for i in range(n + 1)]
    SG = [K.prim("ico_sphere", "sg", bl, RG, loc=p, scale=(1.6, 1.6, .6), subdivisions=2, radius=.022) for p in pts]
    bk = O.bark("cdb", (.26, .085, .045), (.40, .15, .07), 3.)
    AR = K.tube("ar", [(0, 0, 0)] * 4, .075, bk, None, [1.4, 1., .7, .4])
    QL = K.empty("ql", (0, 0, 0))
    K.mesh("q", [(0, 0, 0), (.05, 0, .16), (.075, 0, .34), (.02, 0, .52), (-.035, 0, .36), (-.02, 0, .16)], [(0, 1, 2, 3, 4, 5)], K.pbr("qll", (.96, .95, .92), .7), QL, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .008
    PL = K.light("POINT", (0, 0, 0), 14, ICE, .1)
    z, b = O.ziad((-1.15, -.20, 0), .5), O.burghi()
    e = max(1.6, T.we(13) - T.w(13) + .1)

    def anim(t, lt, u):
        sky(lt)
        k = ease(seg(lt, .15, e))
        for i, o in enumerate(SG):
            o.hide_render = i / n > k
        bpy.context.view_layer.update()
        a = -PI / 2 + 2 * PI * k
        p = RG.matrix_world @ Vector((R * math.cos(a), R * math.sin(a), .01))
        QL.location, QL.rotation_euler = p, (.1, .5 + .1 * math.sin(lt * 9), 0)
        PL.location = p + Vector((0, -.1, .18))
        tip = p + Vector((.20, .06, .36))
        s0 = Vector((1.45, .95, 1.30))
        for i, bp in enumerate(AR.data.splines[0].bezier_points):
            q = i / 3
            bp.co = s0.lerp(tip, q) + Vector((.22, 0, .30)) * math.sin(PI * q)
            bp.handle_left_type = bp.handle_right_type = "AUTO"
        for pu, l, q in ey:
            l.location.z = 1.70
            pu.location.x, pu.location.z = .20 * q + .05 * math.cos(a), 1.545
        m.scale = (.10, .05, .025)
        q = ease(seg(lt, .1, .5))
        hands(z, HANG, ((lerp(.36, .46, q), -.38, lerp(1.05, 1.14, q), .1, .8), (-.36, -.32, 1.08, .1, .6)), q)
        K.face(z, brows=.4, lids=.08, jaw=T.amp(t, "Z"), yaw=lerp(.05, .4, .5 + .5 * math.sin(lt * 1.1)), blink=lt - 1.4)
        S3.wear(z)
        place(b, 2.10, -.05, 0, -.65)
        C.act(t, 0, look=(-.5, -.1), wide=.9, brow=.5, arms=(1.1, 1.1), blink=lt - 1.9)
        cam((lerp(1.5, -.3, ease(u)), lerp(-4.0, -4.5, u), lerp(1.3, 1.9, u)), (.35, .1, lerp(1.12, 1.18, u)), 26.5, roll=lerp(-.06, .04, u))
        return {}
    return anim
