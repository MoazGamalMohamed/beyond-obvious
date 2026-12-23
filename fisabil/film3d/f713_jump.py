"""FILM 7, scene 13: twenty-eight rings. They jump from year to year as over stepping stones, and run into the wall at the end of a tree's life.

Lines: 0 B one! two! three! | 1 Z every jump, a year | (they run through winter and summer to the last ring) | 2 B eight... and twenty! and here... a wall | 3 Z this is the bark of the tree. here it fell | 4 B so... wait. calculating. calculating |
5 Z the year one thousand and twenty-one! | 6 B more or less? | 7 Z no. that very year! | 8 B and when did we learn this? | 9 Z the year two thousand and twenty-one | 10 B after a thousand years... exactly!
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import norse as N
    import space3 as S3
    import villa as V
    import wood as O
    from f402_crowd import place
    from f712_stamp import axe, freezer, space_, swing, table
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_one", "s_run", "s_exact")
SOURCES = [(2, 3, "National Geographic (2021)"), (5, 5, "National Geographic (2021)"), (9, 9, "National Geographic (2021)")]


def shots(T):
    w = T.w
    g = T.we(1) + .15
    return [dict(t0=0, f=live(s_one)), dict(t0=w(1) - .3, f=live(s_year)), dict(t0=g, f=live(s_run)), dict(t0=w(2) - .3, f=live(s_wall)), dict(t0=w(3) - .3, f=live(s_fell)), dict(t0=w(4) - .3, f=live(s_calc)),
            dict(t0=w(5) - .3, f=live(s_1021)), dict(t0=w(6) - .3, f=live(s_about)), dict(t0=w(7) - .3, f=live(s_exact)), dict(t0=w(8) - .3, f=live(s_when)), dict(t0=w(9) - .3, f=live(s_2021)), dict(t0=w(10) - .3, f=live(s_thousand))]


def amber(es=.55):
    return K.pbr("amb%.2f" % es, (1, .56, .10), .3, coat=.8, emit=(1, .42, .05), es=es)


PITCH = 1.25


class Road:
    """Years as stepping stones along +x: a pale summer half and a dark winter edge, with a small season growing on each."""

    def __init__(self, a=0, b=8, seed=1, num=True):
        q = random.Random(seed)
        li, dk = K.pbr("rdl", (.86, .54, .24), .5, bump=.5, bscale=9, coat=.3), K.pbr("rdd", (.36, .13, .04), .5, bump=.5, bscale=9, coat=.3)
        sn, gr = K.pbr("snc", (.92, .96, 1), .7, sss=.4), K.pbr("rdg", (.22, .50, .10), .95, bump=.7, bscale=22)
        self.M, self.D, self.a, self.b = [], {}, a, b
        for k in range(a, b):
            E = K.empty("st", (k * PITCH, 0, 0))
            wd = q.uniform(.84, 1.0)
            for x0, x1, m, z in ((-.52, .20, li, 0.), (.20, .52, dk, .015)):
                K.prim("cube", "s", m, E, loc=((x0 + x1) / 2 * wd, .55, -.55 + z), scale=((x1 - x0) / 2 * wd, 1.75, .55), size=2, bevel=.07)
            if k % 2:                                                                    # a winter: snow and a small bare tree
                o = K.prim("ico_sphere", "s", sn, E, loc=(0, 1.35, -.02), scale=(1.0, 1.5, .28), subdivisions=5, radius=.48)
                t = O.tree((0, 0, 0), .17, k, (.80, .90, 1))
            else:
                o = K.prim("ico_sphere", "s", gr, E, loc=(0, 1.35, -.02), scale=(1.0, 1.5, .22), subdivisions=5, radius=.48)
                t = O.tree((0, 0, 0), .19, k, q.choice(((.24, .52, .08), (.40, .58, .06), (.92, .46, .10), (.95, .62, .70))))
                for i in range(6):
                    K.prim("ico_sphere", "s", K.pbr("flw%.2f" % (.3 + .1 * (i % 4)), ((1, .85, .2), (.95, .92, .88), (.90, .40, .75), (1, .5, .2))[i % 4], .8), E, loc=(q.uniform(-.35, .35), q.uniform(.75, 1.2), .11), subdivisions=2, radius=.035)
            t.parent, t.location = E, (q.uniform(-.1, .1), 1.55, .08)
            self.M.append((E, k))
        sp = K.pbr("rsap", (.95, .44, .05), .05, coat=1., sss=.2, bump=.25, bscale=2.5)   # a river of sap below
        K.prim("cube", "sp", sp, None, loc=((a + b) / 2 * PITCH, 3, -1.0), scale=((b - a) * PITCH + 14, 16, .05), size=2)

    def press(self, x, t):
        """The stone under a foot gives a little."""
        for E, k in self.M:
            d = abs(x - k * PITCH)
            E.location.z = .02 * math.sin(t * 1.7 + k * 1.3) - .07 * max(0, 1 - d / .6)


def hop(k, h=.55):
    """A hop from stone to stone: returns (x, z) for a phase counted in stones."""
    n, f = math.floor(k), k - math.floor(k)
    g = ease(seg(f, .18, .92))
    return (n + g) * PITCH, h * math.sin(PI * g)


def day(k=1., sky=(.26, .56, .74), key=(1, .80, .50), x=0.):
    W_ = K.world(sky, .95 * k)
    K.light("SUN", (-5, -4, 6), 2.4 * k, key, .05, (0, 0, 0))
    A = K.light("AREA", (x - 3.4, -3.6, 3.2), 90 * k, (1, .80, .54), 1.2, (x, 0, 1))
    B = K.light("AREA", (x + 3.6, -2.8, 2.8), 70 * k, (.40, .70, 1), 1.5, (x, 0, 1))
    return A, B


def hills(x0, x1, seed=1, cols=((.16, .36, .30), (.12, .28, .30))):
    """Old rings in the distance, like hills."""
    for r in range(2):
        n = 160
        m = K.pbr("hil%d%.2f" % (r, cols[r][0]), cols[r], .95, bump=.5, bscale=3)
        v = []
        for i in range(n + 1):
            x = lerp(x0, x1, i / n)
            v += [(x, 11 + 5 * r, -1.2), (x, 11.6 + 5 * r, 1.5 + 1.0 * r + .7 * math.sin(x * .55 + r * 2 + seed) + .3 * math.sin(x * 1.7 + r))]
        K.mesh("hl", v, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], m)


def s_one(S, T):
    """One. Two. Three. The numbers jump out of the wood the moment he lands."""
    day()
    hills(-16, 20)
    R = Road(-4, 9, 2)
    b = O.burghi()
    D = []
    for i in range(3):
        e = K.empty("d", (0, 0, 0))
        V.digits(str(i + 1), amber(), 1.15, .09, .012, e, (0, 0, 0))
        D.append(e)
    n = len(T.lines[0]["words"])
    tt = [T.w(0, min(n - 1, i)) + .12 for i in range(3)]

    def anim(t, lt, u):
        k = 0.
        for i, s in enumerate(tt):                                                       # lands on stone i+1 as the number is said
            k = i + seg(lt, s - .42, s + .02) * .9999 if lt > s - .42 else k
        k = max(0, k) if lt < tt[2] + .02 else 3.
        x, zz = hop(k if k < 3 else 3.0)
        R.press(x if zz < .05 else -99, t)
        place(b, x, -.45, zz + .0, .55 - .25 * math.sin(lt * 2))
        air = zz / .55
        C.act(t, T.amp(t, "B"), look=(.4, .1), wide=.8, brow=.7, tilt=.12 * air, arms=(1.3 + 1.1 * air, 1.3 + 1.1 * air), blink=lt - 1.3)
        for i, e in enumerate(D):
            g = lt - tt[i]
            q = seg(g, 0, .22)
            e.location = ((i + 1) * PITCH, .55, lerp(-1., .06, ease(q)) + .28 * math.sin(PI * seg(g, 0, .35)))
            e.rotation_euler.z = .12 * math.sin(lt * 2 + i)
        c = lerp(.3, 2.6, ease(u))
        cam((c + lerp(-1.6, .6, ease(u)), lerp(-3.9, -4.5, u), lerp(1.0, 1.7, u)), (c + .25, 0, lerp(1.0, 1.08, u)), 27, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_year(S, T):
    """Ziad goes too. Summer under one shoe, winter under the other."""
    day(sky=(.86, .56, .36), key=(1, .70, .36))
    hills(-14, 24, 3, ((.50, .24, .16), (.36, .17, .20)))
    R = Road(-3, 10, 5)
    z, b = O.ziad((0, 0, 0), .8), O.burghi()

    def anim(t, lt, u):
        k = lt * .95
        x, zz = hop(k, .42)
        R.press(x if zz < .05 else -99, t)
        z.location = (x, -.35, zz)
        a = zz / .42
        hands(z, HANG, ((lerp(.40, .60, a), lerp(-.30, -.20, a), lerp(1.10, 1.44, a), .1, .7), (lerp(-.40, -.60, a), lerp(-.30, -.20, a), lerp(1.10, 1.36, a), .1, .7)), 1)
        K.face(z, brows=.5, lids=.05, jaw=T.amp(t, "Z"), yaw=lerp(-.35, .05, .5 + .5 * math.sin(lt * 1.3)), blink=lt - 1.2)
        S3.wear(z)
        x2, z2 = hop(k + 1.45, .5)
        place(b, x2, -.40, z2, .9)
        C.act(t, 0, look=(.3, .1), wide=.7, brow=.8, arms=(1.3 + 1.8 * z2, 1.3 + 1.8 * z2), blink=lt - .7)
        c = (k + .75) * PITCH
        cam((c + lerp(1.8, -.4, ease(u)), lerp(-4.0, -4.4, u), lerp(.8, 1.5, u)), (c, 0, lerp(1.06, 1.12, u)), 27, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_run(S, T):
    """Four seconds, twenty-four years. The sky cannot decide what to wear."""
    A, B = day()
    bg = bpy.context.scene.world.node_tree.nodes
    bg = next(n for n in bg if n.type == "BACKGROUND")
    hills(-10, 60, 5)
    R = Road(-3, 34, 8)
    z, b = O.ziad((0, 0, 0), 1.0), O.burghi()
    D = {}
    for i in range(4, 29):
        e = K.empty("d", (0, 0, 0))
        V.digits(str(i), amber(), 1.0, .07, .010, e, (0, 0, 0))
        D[i] = e
    q = random.Random(5)
    fl = [K.pbr("rfl%d" % i, c, .7) for i, c in enumerate(((.95, .97, 1), (1, .62, .14), (.96, .60, .72)))]
    FL = [(K.prim("ico_sphere", "f", fl[i % 3], None, subdivisions=2, radius=.030), [q.random() for _ in range(4)], i % 3) for i in range(90)]
    dur = max(2.5, T.w(2) - .3 - T.we(1) - .15)
    SM, WI = (.95, .62, .30), (.26, .52, .82)

    def anim(t, lt, u):
        k = 3 + 24.6 * (seg(lt, 0, dur) ** 1.25)
        v = 24.6 / dur * (.4 + .6 * u)
        s = .5 + .5 * math.sin(k * PI / 3)                                               # three years a flash, so the eye can follow
        bg.inputs[0].default_value = (*[lerp(a, c, s) for a, c in zip(WI, SM)], 1)
        x = k * PITCH
        h = lambda p: abs(math.sin(lt * 9.5 + p))                                        # noqa: E731  (short quick bounds)
        z.location = (x - .75, -.30, .04 + .26 * h(0))
        sw = math.sin(lt * 9.5)
        hands(z, HANG, ((.34, -.30 - .20 * sw, 1.16 + .12 * sw, .1, .4), (-.34, -.30 + .20 * sw, 1.16 - .12 * sw, .1, .4)), 1)
        K.face(z, brows=.8, lids=.02, jaw=.35, yaw=-.55, blink=9)
        S3.wear(z)
        place(b, x + .55, -.45, .04 + .30 * h(1.2), .95)
        C.act(t, .4 * h(0), look=(.4, .1), wide=.9, brow=.8, tilt=-.10, arms=(2.0 + .5 * sw, 2.0 - .5 * sw), blink=9)
        for i, e in D.items():
            d = i - k
            e.hide_render = not -4 < d < 5
            e.location = (i * PITCH, .75, .10 + .30 * math.exp(-max(0, k - i) * 1.5) * (d < .8) + .02 * math.sin(lt * 3 + i))
            e.rotation_euler.z = .2 * math.sin(i * 1.3)
        for o, r, c in FL:
            y = (r[1] - lt * (.35 + .3 * r[0])) % 1
            o.location = (x + lerp(-4, 5, (r[2] - lt * .5) % 1), lerp(-1.4, 3, r[3]), 3.4 * y)
            o.hide_render = (c == 0 and s > .6) or (c > 0 and s < .4)
        R.press(-99, t)
        cam((x + lerp(-2.2, 1.6, ease(u)), lerp(-4.6, -4.0, u), lerp(1.0, 1.8, u)), (x + .15, .1, 1.08), 25, roll=lerp(.05, -.06, u) + .01 * math.sin(lt * 9))
        return {}
    return anim


def barkwall(x=0., tone=1.):
    """The end of the wood: bark as high as a house. Returns the empty."""
    E = K.empty("bw", (x, 0, 0))
    m = O.bark("bwl", (.20 * tone, .075 * tone, .035 * tone), (.44 * tone, .20 * tone, .09 * tone), 1.3)
    n, h = 130, 70
    v = []
    for j in range(h + 1):
        for i in range(n + 1):
            y, z = lerp(-5, 9, i / n), lerp(-1.4, 7, j / h)
            r = abs(((y * 1.6 + .5 * K.fbm(y, z * .6, 1, 3)) % 1) - .5)
            v.append((-.18 * r + .10 * K.fbm(y * 3, z * 2, 4, 3) + .10 * (y - .5) ** 2 * .3, y, z))
    K.mesh("b", v, [(j * (n + 1) + i, (j + 1) * (n + 1) + i, (j + 1) * (n + 1) + i + 1, j * (n + 1) + i + 1) for j in range(h) for i in range(n)], m, E)
    return E


def s_wall(S, T):
    """Twenty-eight. He announces it with his face against the wall."""
    day(sky=(.22, .46, .62), x=0)
    R = Road(-7, 1, 11)
    barkwall(.98)
    b = O.burghi()
    D = K.empty("d", (-1.30, .55, 0))
    V.digits("28", amber(), 1.7, .12, .014, D, (0, 0, 0))
    q = random.Random(3)
    CH = [(K.prim("cube", "c", K.pbr("bwc", (.30, .13, .06), .9), None, scale=(.03, .02, .012), size=2), [q.uniform(-1, 1) for _ in range(3)]) for _ in range(20)]
    n = len(T.lines[2]["words"])
    h1 = T.w(2, n - 1) - T.w(2) + .25                                                    # "a wall": bonk

    def anim(t, lt, u):
        k = -1 + seg(lt, .05, .45)
        x, zz = hop(k if k < 0 else -.0001, .5)
        x = x if lt < .45 else 0
        zz = zz if lt < .45 else 0
        g = lt - h1
        p = ease(seg(lt, h1 - .30, h1)) * (1 - .35 * ease(seg(g, 0, .3)))
        R.press(x if zz < .05 else -99, t)
        place(b, x + .30 * p, -.40, zz, lerp(-.1, 1.35, ease(seg(lt, h1 - .6, h1 - .3))) - .9 * ease(seg(g, .3, .7)))
        C.act(t, T.amp(t, "B"), look=(.3 * math.sin(lt * 4) if g < 0 else .5 * math.cos(lt * 11), .1 + .4 * math.sin(lt * 11) * (g > 0)), wide=1 if g > 0 else .5, brow=.8 if g < 0 else -.6, tilt=.10 + .16 * math.exp(-max(0, g) * 3) * math.sin(lt * 25) * (g > 0), arms=(2.3, 2.3) if g < -.6 else (1.2, 1.2), blink=lt - .9)
        r = seg(lt, .40, .65)
        D.location.z = lerp(-1.4, .05, ease(r)) + .25 * math.sin(PI * r)
        D.rotation_euler.z = .10 * math.sin(lt * 1.8)
        for o, v in CH:
            o.hide_render = g < 0 or g > .9
            o.location = (.78 - .9 * abs(v[0]) * max(0, g), -.4 + 1.0 * v[1] * max(0, g), max(.02, 1.45 + 1.2 * v[2] * max(0, g) - 4.9 * max(0, g) ** 2))
        cam((lerp(-2.0, -.6, ease(u)), lerp(-4.0, -4.3, u), lerp(.9, 1.5, u)), (-.35, 0, lerp(1.10, 1.16, u)), 27, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_fell(S, T):
    """Outside, a thousand years ago: one last blow, a creak, and the shore shakes."""
    N.north(1.0, sky=(.92, .54, .34), warm=(1, .58, .26))
    h = N.shore(12.)
    SE = N.Sea(y0=4.5, y1=26, k=.6)
    SE.o.location.z = -.75
    FG = N.Fog(8, 24, (9, 18), al=.12, z=.4)
    O.stump((.95, .75, 0), .34, .50, 7., 14.)
    TR = K.empty("tr", (.95, .75, .48))
    bk = O.bark("cdb", (.26, .085, .045), (.40, .15, .07), 3.)
    K.tube("t", [(0, 0, 0), (.02, 0, 1.6), (0, 0, 3.6), (0, 0, 5.4)], .30, bk, TR, [1., .85, .6, .15])
    gr = [K.pbr("fir%d" % i, c, .9, bump=.6, bscale=16) for i, c in enumerate(((.06, .26, .12), (.09, .32, .13)))]
    for j in range(7):
        K.prim("cone", "t", gr[j % 2], TR, loc=(0, 0, 1.9 + .55 * j), radius1=1.10 - .13 * j, radius2=.10, depth=.95, vertices=22)
    F = O.person("viking1", (2.12, .92, 0), -1.30, 1.05)
    AX = axe(False, 1.15)
    z = O.ziad((-1.15, -.30, 0), .5)
    b = O.burghi()
    q = random.Random(4)
    DU = [(K.prim("ico_sphere", "du", K.pbr("dus", (.92, .80, .62), 1., alpha=.4, sss=.3), None, subdivisions=3, radius=.16), [q.uniform(-1, 1) for _ in range(3)]) for _ in range(26)]
    n = len(T.lines[3]["words"])
    a = max(.5, T.w(3, n - 1) - T.w(3) - .35)

    def anim(t, lt, u):
        SE.move(t)
        FG.move(t)
        g = lt - a
        f = seg(g, 0, .85) ** 2.4
        bo = .05 * math.exp(-max(0, g - .85) * 5) * abs(math.sin(max(0, g - .85) * 14))
        TR.rotation_euler = (-(PI / 2 - .10) * (f - bo), .02 * math.sin(lt * 9) * (g < 0), 0)     # it falls away from us, towards the sea
        for o, v in DU:
            p = max(0, g - .85)
            o.hide_render = p <= 0
            o.location = (.95 + 1.9 * v[0] * (1 - math.exp(-p * 3)), 3.6 + 1.5 * v[1], .1 + .7 * abs(v[2]) * (1 - math.exp(-p * 3)))
            o.scale = (1 + 2.0 * p,) * 3
        c = ease(seg(g, -.35, -.05))
        F.pose(t, look=(0, lerp(0, .5, f)), wide=.5 + .5 * f, brow=-.6 + 1.2 * f, lean=.10 * c, a=(.10 - .1 * c, -.46, lerp(1.25, .72, c)), b=(-.08, -.48, lerp(1.15, .66, c)), blink=lt - .9)
        bpy.context.view_layer.update()
        swing(AX, F.R.matrix_world @ Vector((.0, -.50, lerp(1.20, .69, c))), lerp(-.5, 1.50, c), -1.30, 1.15)
        k = ease(seg(lt, .1, .45))
        hands(z, HANG, ((lerp(.36, .54, k), -.34, lerp(1.05, 1.24, k), .1, .8), (-.36, -.32, 1.08, .1, .6)), k)
        K.face(z, brows=.5, lids=.05, jaw=T.amp(t, "Z"), yaw=lerp(-.1, .4, ease(seg(lt, .8, 1.3))), blink=lt - 1.2)
        S3.wear(z)
        sh = .04 * math.exp(-max(0, g - .85) * 6) * math.sin(lt * 60) * (g > .85)
        place(b, -.25, -.45, abs(sh), lerp(-.5, .6, ease(seg(g, 0, .3))))
        C.act(t, 0, look=(.3, .3), wide=1, brow=-.6, arms=(lerp(1.1, 2.3, seg(g, .1, .5)),) * 2, blink=9)
        cam((lerp(-1.6, .4, ease(u)), lerp(-4.2, -5.2, u), lerp(.8, 1.6, u) + sh), (.45, .2, lerp(1.35, 1.10, u) + sh), 26, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_calc(S, T):
    """The sum is 993 + 28. The head is a pressure cooker."""
    space_(1.05)
    K.prim("cube", "fl", K.pbr("spf", (.10, .06, .16), .2, coat=.6), None, loc=(0, 1, -.05), scale=(9, 6, .05), size=2)
    b = O.burghi()
    A = []
    for i, (c, col) in enumerate((("993", None), ("+", 1), ("28", None))):
        e = K.empty("d", (0, 0, 0))
        V.digits(c, amber(.5) if col is None else K.pbr("tea9", (.10, .75, .70), .3, coat=.8, emit=(.05, .65, .60), es=.6), .95, .07, .010, e, (0, 0, -.30))
        A.append(e)
    q = random.Random(6)
    BE = []
    fr = K.pbr("bnc", (.42, .17, .06), .45, bump=.35, bscale=7, coat=.3)
    AB = K.empty("ab", (.0, -.62, .70))                                                  # an abacus, held in front
    for z in (-.20, .20):
        K.prim("cube", "a", fr, AB, loc=(0, 0, z), scale=(.40, .025, .022), size=2, bevel=.008)
    for x in (-.40, .40):
        K.prim("cube", "a", fr, AB, loc=(x, 0, 0), scale=(.022, .025, .22), size=2, bevel=.008)
    cs = ((.90, .16, .08), (.98, .66, .12), (.08, .52, .50))
    for r in range(3):
        z = -.115 + .115 * r
        K.tube("a", [(-.40, 0, z), (.40, 0, z)], .007, K.pbr("rls", (.75, .76, .80), .18, 1.), AB)
        for i in range(6):
            BE.append((K.prim("uv_sphere", "a", K.pbr("abb%d" % r, cs[r], .25, coat=.8), AB, scale=(.034, .048, .048)), r, i, z))
    SM = [(K.prim("ico_sphere", "sm", K.pbr("smk", (.90, .90, .92), 1., alpha=.30, sss=.4), None, subdivisions=3, radius=.05), i % 2, i / 20) for i in range(20)]

    def anim(t, lt, u):
        j = math.sin(lt * 34) * .012 * (.3 + u)
        place(b, j, -.05, 0, .10 * math.sin(lt * 2))
        C.act(t, T.amp(t, "B"), look=(.8 * math.cos(lt * 7), .5 * math.sin(lt * 7)), wide=.9, brow=-.8, tilt=.08 * math.sin(lt * 12), arms=(1.30 + .12 * math.sin(lt * 16), 1.30 - .12 * math.sin(lt * 16)), blink=9)
        for o, r, i, z in BE:
            s = seg((lt * (1.1 + .3 * r) + .3 * r) % 1.4, .1 * i, .1 * i + .18)
            s = s if int((lt * (1.1 + .3 * r) + .3 * r) / 1.4) % 2 == 0 else 1 - s
            o.location = (-.34 + .070 * i + .30 * ease(s), 0, z)
        for i, e in enumerate(A):
            a = lt * 1.15 + i * 2 * PI / 3 + 2.4
            e.location = (1.32 * math.cos(a), .15 + .85 * math.sin(a), 1.62 + .12 * math.sin(lt * 2 + i))
            e.rotation_euler.z = .2 * math.sin(a)
        for o, s, p in SM:
            k = (lt * 1.6 + p * 2) % 1
            o.location = ((-1 if s else 1) * (.36 + .55 * k), -.02, 1.38 + .25 * k * k)
            o.scale = (.4 + 2.2 * k,) * 3
            o.hide_render = k > .85
        cam((lerp(-1.1, .7, ease(u)), lerp(-3.7, -3.3, u), lerp(.9, 1.4, u)), (0, 0, lerp(1.10, 1.18, u)), 28, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_1021(S, T):
    """Four digits as high as a house, and Ziad has to step aside for the last one."""
    K.world((.06, .20, .24), 1.0)
    K.light("AREA", (-3.6, -3.6, 3.6), 170, (1, .72, .40), 1.1, (0, 0, 1))
    K.light("AREA", (3.6, -2.6, 3.0), 90, (.35, .80, .95), 1.5, (0, 0, 1))
    K.light("AREA", (0, 5, 4.5), 260, (1, .55, .20), 2., (0, 1, 1))
    O.slab(None, 9., .5, 24, 88., (0, 5.6, -.50), (0, 0, 0), wob=.03)
    D = []
    for i, c in enumerate("1021"):
        e = K.empty("d", (0, 0, 0))
        V.digits(c, amber(.45), 2.7, .20, .020, e, (0, 0, 0))
        D.append(e)
    q = random.Random(7)
    cf = [K.pbr("cnf%d" % i, c, .5) for i, c in enumerate(((.95, .20, .10), (1, .72, .14), (.08, .62, .60), (.96, .92, .84), (.60, .30, .85)))]
    CF = [(K.prim("cube", "c", cf[i % 5], None, scale=(.045, .028, .003), size=2), [q.random() for _ in range(5)]) for i in range(120)]
    z, b = O.ziad((-1.95, -.50, 0), .45), O.burghi()
    n = len(T.lines[5]["words"])
    tt = [lerp(.10, max(.9, T.we(5) - T.w(5) - .1), i / 3) for i in range(4)]

    def anim(t, lt, u):
        sh = 0
        for i, e in enumerate(D):
            g = lt - tt[i]
            k = seg(g, -.18, 0) ** 2
            e.location = (-.95 + 1.12 * i + (.05 if i == 1 else 0), 1.0, lerp(5.2, .0, k) + .10 * abs(math.sin(g * 11)) * math.exp(-max(0, g) * 7) * (g > 0))
            e.hide_render = g < -.18
            sh += .035 * math.exp(-max(0, g) * 9) * math.sin(lt * 60) * (g > 0)
        for o, r in CF:
            g = lt - tt[3]
            o.hide_render = g < 0
            o.location = (lerp(-3.4, 3.4, r[0]) + .2 * math.sin(lt * 3 + r[1] * 9), lerp(-1.2, 2, r[2]), 3.6 - max(0, g) * (.7 + .8 * r[3]) + .8 * r[4])
            o.rotation_euler = (lt * 5 * r[0], lt * 6 * r[1], lt * 3 * r[2])
        k = ease(seg(lt, .1, .4))
        hands(z, HANG, ((lerp(.36, .58, k), -.30, lerp(1.05, 1.56, k), .1, .8), (lerp(-.36, -.58, k), -.30, lerp(1.05, 1.50, k), .1, .8)), k)
        K.face(z, brows=.9, lids=.02, jaw=T.amp(t, "Z"), yaw=.25 * math.sin(lt * 1.6), blink=lt - 1.5)
        S3.wear(z)
        place(b, 3.25, -.10, .16 * abs(math.sin(lt * 7)) * (lt > tt[3]), -.3)
        C.act(t, 0, look=(-.3, .7), wide=1, brow=.8, nod=-.08, arms=(lerp(1.2, 2.5, seg(lt, tt[3], tt[3] + .2)),) * 2, blink=9)
        cam((lerp(-1.6, .5, ease(u)), lerp(-4.4, -5.6, u), lerp(.6, 1.4, u) + sh), (.55, .2, lerp(1.25, 1.34, u) + sh), 22.5, roll=lerp(-.07, .04, u))
        return {}
    return anim


def s_about(S, T):
    """A claw that says: so-so. One eye closed, like a man buying a carpet."""
    K.world((.62, .30, .20), .9)
    K.light("AREA", (-3.2, -3.2, 3.0), 130, (1, .78, .50), 1.1, (0, 0, 1))
    K.light("AREA", (3.2, -2.4, 2.6), 80, (.40, .75, 1), 1.4, (0, 0, 1))
    K.light("AREA", (0, 3, 3.6), 150, (1, .50, .25), 1.6, (0, 0, 1))
    e = K.empty("d", (.92, .55, .02))
    e.rotation_euler = (0, 0, -.25)
    V.digits("21", amber(.45), 2.2, .18, .018, e, (0, 0, 0))
    K.prim("cube", "fl", K.pbr("dkt2", (.30, .10, .04), .35, bump=.3, bscale=4, coat=.4), None, loc=(0, 1, -.05), scale=(9, 6, .05), size=2)
    b = O.burghi()

    def anim(t, lt, u):
        place(b, -.35, -.35, 0, lerp(.45, .10, ease(u)))
        C.act(t, T.amp(t, "B"), look=(.35, .1), wide=.22, brow=-.5, tilt=.18 + .05 * math.sin(lt * 5), nod=.04, arms=(1.55 + .16 * math.sin(lt * 13), 1.0), blink=9)
        cam((lerp(1.0, -.2, ease(u)), lerp(-2.7, -2.4, u), lerp(1.0, 1.3, u)), (.08, 0, lerp(1.18, 1.22, u)), 29, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_exact(S, T):
    """THUNK. In the middle. In the very middle of the middle."""
    N.north(1.0, sky=(.30, .66, .56), warm=(1, .78, .42))
    N.shore(15., (.20, .40, .10), 3.)
    E, m = O.slab(None, .82, .20, 6, 91., (.75, .55, 1.12), (PI / 2, 0, 0), wob=.02, light=(.95, .80, .52), dark=(.80, .10, .05))
    wd = K.pbr("bnc", (.42, .17, .06), .45, bump=.35, bscale=7, coat=.3)
    for q in (-1, 1):
        K.tube("lg", [(.75 + q * .35, .75, 1.3), (.75 + q * .75, 1.0, 0)], .05, wd)
    AX = axe(False, 1.05)
    z, b = O.ziad((-.95, -.30, 0), .45), O.burghi()
    n = len(T.lines[7]["words"])
    a = T.w(7, 1) - T.w(7) + .35
    q = random.Random(2)
    CH = [(K.prim("cube", "c", K.pbr("chp", (.86, .56, .26), .8), None, scale=(.03, .02, .008), size=2), [q.uniform(-1, 1) for _ in range(3)]) for _ in range(18)]

    def anim(t, lt, u):
        g = lt - a
        k = seg(g, -.35, 0)
        if g < 0:
            AX.location = (lerp(3.4, .75, k), lerp(-1.6, .12, k), lerp(1.5, .78, k) + .5 * math.sin(PI * k))
            AX.rotation_euler = (-.25 - (1 - k) * 4 * PI, 0, PI / 2)
            AX.scale = (1.05 if k > 0 else .0001,) * 3
        else:
            AX.location = (.75, .12, .78)
            AX.rotation_euler = (-.25 + .12 * math.exp(-g * 6) * math.sin(g * 50), 0, PI / 2)
            AX.scale = (1.05,) * 3
        E.location.x = .75 + .02 * math.exp(-max(0, g) * 6) * math.sin(lt * 50) * (g > 0)
        for o, v in CH:
            o.hide_render = g < 0 or g > .8
            p = max(0, g)
            o.location = (.75 + 1.3 * v[0] * p, .3 - 1.4 * abs(v[1]) * p, max(.02, 1.12 + 1.6 * v[2] * p - 4.9 * p * p))
        kk = ease(seg(lt, .05, .4))
        hands(z, HANG, ((lerp(.36, .56, kk), -.32, lerp(1.05, 1.30, kk), .1, .7), (-.36, -.32, 1.08, .1, .6)), kk)
        K.face(z, brows=.6, lids=.04, jaw=T.amp(t, "Z"), yaw=lerp(.0, .4, ease(seg(g, -.2, .2))), blink=9)
        S3.wear(z)
        place(b, 2.05, -.05, .10 * math.exp(-max(0, g) * 5) * (g > 0), -.6)
        C.act(t, 0, look=(-.5, .1), wide=1, brow=-.7, arms=(2.3, 2.3) if g > 0 else (1.2, 1.2), blink=9)
        cam((lerp(-1.3, .5, ease(u)), lerp(-3.6, -4.2, u), lerp(1.5, 1.4, u)), (.40, .1, lerp(1.14, 1.16, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_when(S, T):
    """A calendar taller than he is loses its pages in the wind."""
    day(1., (.95, .66, .42), (1, .72, .40))
    K.prim("cube", "fl", K.pbr("fl13", (.08, .30, .32), .35, coat=.5), None, loc=(0, 1, -.05), scale=(12, 8, .05), size=2)
    CA = K.empty("ca", (.85, .45, 0))
    CA.rotation_euler.z = -.25
    pp, rd = K.pbr("ppw", (.96, .95, .92), .7), K.pbr("cred", (.86, .12, .06), .5, coat=.3)
    K.prim("cube", "c", pp, CA, loc=(0, 0, .92), scale=(.68, .06, .86), size=2, bevel=.02)
    K.prim("cube", "c", rd, CA, loc=(0, -.01, 1.64), scale=(.70, .07, .16), size=2, bevel=.02)
    for i in range(7):
        K.prim("torus", "c", K.pbr("rls", (.75, .76, .80), .18, 1.), CA, loc=(-.54 + .18 * i, -.02, 1.80), rot=(0, PI / 2, 0), major_radius=.07, minor_radius=.012, major_segments=30)
    gy = K.pbr("cgr", (.60, .64, .68), .7)
    for r in range(4):
        for c in range(6):
            K.prim("cube", "c", rd if (r, c) == (1, 2) else gy, CA, loc=(-.50 + .20 * c, -.065, 1.28 - .28 * r), scale=(.070, .006, .095), size=2, bevel=.01)
    q = random.Random(9)
    PG = []
    for i in range(30):
        e = K.empty("pg", (0, 0, 0))
        K.prim("cube", "p", pp, e, scale=(.26, .006, .32), size=2, bevel=.01)
        K.prim("cube", "p", rd, e, loc=(0, -.004, .27), scale=(.262, .008, .055), size=2)
        PG.append((e, [q.random() for _ in range(4)], i))
    b = O.burghi()

    def anim(t, lt, u):
        CA.rotation_euler.x = .02 * math.sin(lt * 9)
        for e, r, i in PG:
            k = (lt * (.45 + .25 * r[0]) + i / 30) % 1
            e.location = (.85 - 4.2 * k + .2 * math.sin(k * 9), .30 - 1.3 * k * (r[1] - .3), 1.0 + 1.5 * r[2] * k + .35 * math.sin(k * 7 + i))
            e.rotation_euler = (2.2 * k * (r[1] + .3) * 3, 1.5 * k * r[2] * 3, -.25 + 2 * k)
            e.scale = (min(1, k * 6) * (1 - .3 * k) + .001,) * 3
        w = .06 * math.sin(lt * 11)
        place(b, -.45, -.30, 0, .65)
        C.act(t, T.amp(t, "B"), look=(.5, .2), wide=.8, brow=.3, tilt=-.14 + w * .5, arms=(1.7 + w, 1.9 - w), blink=lt - .9)
        cam((lerp(1.0, -.6, ease(u)), lerp(-3.6, -3.9, u), lerp(1.0, 1.5, u)), (.10, 0, lerp(1.10, 1.14, u)), 27, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_2021(S, T):
    """The lab, the freezer, the microscope, and four grown-up people jumping."""
    freezer(.95)
    table(.95, .75, .70)
    E, m = O.slab(None, .24, .10, 10, 93., (.95, .70, .82), (0, 0, 0), wob=.05, glow=(.15, .018, (.10, .75, 1)), es=1.6)
    X = [O.person("cedar", (.25, .95, 0), .2, 1.), O.person("expert2", (1.72, .95, 0), -.25, 1.)]
    D = K.empty("d", (1.0, 1.30, 1.62))
    V.digits("2021", amber(.5), 1.25, .10, .012, D, (0, 0, 0))
    z, b = O.ziad((-1.50, -.20, 0), .5), O.burghi()
    q = random.Random(7)
    cf = [K.pbr("cnf%d" % i, c, .5) for i, c in enumerate(((.95, .20, .10), (1, .72, .14), (.08, .62, .60), (.96, .92, .84), (.60, .30, .85)))]
    CF = [(K.prim("cube", "c", cf[i % 5], None, scale=(.035, .022, .003), size=2), [q.random() for _ in range(5)]) for i in range(80)]

    def anim(t, lt, u):
        O.ring_glow(m, 1.4 + .4 * math.sin(lt * 6))
        k = seg(lt, .5, .85)
        D.scale = (max(.001, ease(k) + .2 * math.sin(PI * k)),) * 3
        D.rotation_euler.z = .06 * math.sin(lt * 2)
        for i, F in enumerate(X):
            j = abs(math.sin(lt * 6.5 + i * 1.1))
            F.R.location.z = .15 * j
            F.pose(t, look=((.3, -.3)[i], -.2), wide=.8, brow=.8, tilt=.08 * math.sin(lt * 6 + i), a=(.40, -.20, 1.20 + .16 * j), b=(-.40, -.20, 1.20 + .16 * j), blink=lt - .8 - .5 * i)
            F.mouth.scale = (.06, .02, .035)
        for o, r in CF:
            o.location = (lerp(-1.6, 3.0, r[0]) + .15 * math.sin(lt * 3 + r[1] * 9), lerp(-.6, 1.6, r[2]), (3.2 * r[4] - lt * (.4 + .5 * r[3])) % 3.2)
            o.rotation_euler = (lt * 5 * r[0], lt * 6 * r[1], lt * 3 * r[2])
        k = ease(seg(lt, .1, .5))
        hands(z, HANG, ((lerp(.36, .54, k), -.34, lerp(1.05, 1.34, k), .1, .8), (-.36, -.32, 1.08, .1, .6)), k)
        K.face(z, brows=.6, lids=.05, jaw=T.amp(t, "Z"), yaw=lerp(-.1, .4, .5 + .5 * math.sin(lt * 1.2)), blink=lt - 1.5)
        S3.wear(z)
        place(b, -.62, -.45, .12 * abs(math.sin(lt * 6)), .4)
        C.act(t, 0, look=(.4, .4), wide=.8, brow=.8, arms=(2.2, 2.2), blink=lt - 2.2)
        cam((lerp(1.7, -.3, ease(u)), lerp(-4.0, -4.8, u), lerp(1.0, 1.6, u)), (.25, .1, lerp(1.22, 1.26, u)), 26.5, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_thousand(S, T):
    """One plank, a thousand years long. A Viking waves at one end, a scientist at the other, and he slides down the middle."""
    K.world((.34, .16, .36), .95)
    K.light("AREA", (-3.6, -3.6, 3.4), 170, (1, .72, .42), 1.2, (0, 0, 1))
    K.light("AREA", (3.6, -2.6, 3.0), 100, (.35, .75, 1), 1.5, (0, 0, 1))
    K.light("AREA", (0, 4, 4), 220, (1, .42, .40), 2., (0, .5, 1))
    K.prim("cube", "fl", K.pbr("fl14", (.20, .08, .20), .25, coat=.5), None, loc=(0, 1, -.05), scale=(12, 8, .05), size=2)
    from f705_chain import plank, years
    PK = K.empty("pk", (0, .35, .55))
    E_, L_, _ = plank(years(60, 9, 60), .16, .34, PK)
    E_.location.x = -L_ / 2
    PK.scale.x = 3.4 / L_
    wd = K.pbr("bnc", (.42, .17, .06), .45, bump=.35, bscale=7, coat=.3)
    for x in (-2.1, 2.1):
        K.prim("cylinder", "bx", wd, None, loc=(x, .45, .27), radius=.55, depth=.54, vertices=70, bevel=.03)
    A = O.person("viking1", (-2.1, .50, .54), .35, .82)
    B = O.person("cedar", (2.1, .50, .54), -.35, .86)
    for x, c in ((-2.1, "1021"), (2.1, "2021")):
        V.digits(c, amber(.5), .46, .04, .008, None, (x, -.16, .13))
    D = K.empty("d", (0, .75, 1.95))
    V.digits("1000", amber(.5), 1.05, .08, .012, D, (0, 0, 0))
    b = O.burghi()
    n = len(T.lines[10]["words"])
    e = T.w(10, n - 1) - T.w(10)

    def anim(t, lt, u):
        x = lerp(-1.25, .35, ease(seg(lt, .0, e)))
        s = seg(lt, e, e + .2)
        place(b, x, -.05, .72 + .14 * math.sin(PI * s), lerp(.8, 0, ease(seg(lt, e - .3, e))))
        C.act(t, T.amp(t, "B"), look=(.3 * math.sin(lt * 3), 0), wide=.7 + .3 * s, brow=lerp(.4, 1, s), tilt=.12 * math.sin(lt * 5) * (1 - s), arms=(lerp(1.75, 2.5, s) + .1 * math.sin(lt * 7), lerp(1.75, 2.5, s) - .1 * math.sin(lt * 7)), blink=lt - 1.3)
        w = .12 * math.sin(lt * 10)
        A.pose(t, look=(.5, .2), wide=.5, brow=.7, tilt=.06 * math.sin(lt * 5), a=(.46 + w, -.18, 1.38), b=(-.34, -.30, .62), blink=lt - 1.)
        B.pose(t, look=(-.5, .2), wide=.6, brow=.7, tilt=-.06 * math.sin(lt * 5), a=(.34, -.30, .62), b=(-.46 - w, -.18, 1.38), blink=lt - 1.6)
        k = seg(lt, .35, .7)
        D.scale = (max(.001, ease(k) + .2 * math.sin(PI * k)),) * 3
        D.location.z = 2.78 + .04 * math.sin(lt * 2)
        cam((lerp(-2.0, .4, ease(u)), lerp(-4.4, -5.6, u), lerp(1.0, 1.7, u)), (lerp(-.4, 0, u), .2, lerp(1.55, 1.66, u)), 24, roll=lerp(-.07, .04, u))
        return {}
    return anim
