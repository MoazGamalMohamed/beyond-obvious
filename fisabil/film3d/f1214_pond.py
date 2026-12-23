"""FILM 12, scene 14: why upside down. The toad calls his wife; an umbrella upside down is a pond.

Lines: 0 B sir, why do you want it upside down? | (the toad bleats) | 1 B he talks like a sheep! | 2 Z he calls his wife. For the time is very short | 3 B and why all this hurry? | 4 Z his young grow up in a pond. And the pond dries out quickly | 5 B how many days do they need? |
6 Z about two weeks. And the fastest grow up in nine days | 7 B an umbrella upside down... means a pond! | 8 Z he does not fear any rain. He waits for it the whole year | 9 B and how many children has he? | 10 Z his wife may lay three thousand eggs! | 11 B then one umbrella is not enough! | 12 B we turn them all over! All the umbrellas for nothing!
"""
import math
import random

try:
    import bpy
    import cast as C
    import grove as G
    import kit as K
    import nerves as W
    import numpy as np
    import rain as R
    import sea5 as Z5
    import space3 as S3
    import tambora as TB
    import villa as V
    from f402_crowd import place
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_bleat", "s_free")
SOURCES = [(1, 1, "Arizona-Sonora Desert Museum"), (6, 6, "Arizona-Sonora Desert Museum"), (10, 10, "Arizona-Sonora Desert Museum")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_ask)), dict(t0=T.we(0) + .1, f=live(s_bleat)), dict(t0=w(1) - .3, f=live(s_sheep)), dict(t0=w(2) - .3, f=live(s_wife)), dict(t0=w(3) - .3, f=live(s_hurry)), dict(t0=w(4) - .3, f=live(s_dries)), dict(t0=w(5) - .3, f=live(s_howmany)),
            dict(t0=w(6) - .3, f=live(s_grow)), dict(t0=w(7) - .3, f=live(s_click)), dict(t0=w(8) - .3, f=live(s_waits)), dict(t0=w(9) - .3, f=live(s_children)), dict(t0=w(10) - .3, f=live(s_eggs)), dict(t0=w(11) - .3, f=live(s_notenough)), dict(t0=w(12) - .3, f=live(s_free))]


WET = (.30, .85, .78)


def rain(n=260, box=((-4, 4), (-1.2, 7), (0, 5)), seed=1):
    return R.Drops(n, box, WET, .35, (.010, .018), 7, seed, "wtr")


class Splash:
    """Little crowns on the ground where drops land. set(t, k)."""

    def __init__(self, n=34, box=((-3, 3), (-1.2, 4)), seed=1, z=.02):
        q = np.random.default_rng(seed)
        self.n, self.z = n, z
        self.p, self.f, self.box = q.uniform(0, 1, n), q.uniform(1.6, 2.6, n), box
        self.D = W.Dots(n * 6, (.55, .95, .88), .5, "spl")
        self.a = np.arange(6) * PI / 3

    def set(self, t, k=1.):
        X, Rr = [], []
        for i in range(self.n):
            c = t * self.f[i] + self.p[i]
            j, g = int(c), c % 1
            x = lerp(*self.box[0], (math.sin(j * 12.9898 + i * 78.233) * 43758.5453) % 1)
            y = lerp(*self.box[1], (math.sin(j * 39.425 + i * 11.135) * 24634.6345) % 1)
            for a in self.a:
                X.append((x + .13 * g * math.cos(a + i), y + .13 * g * math.sin(a + i), self.z + .36 * g - .42 * g * g))
                Rr.append(.0085 * (1 - g) * (1 if i / self.n < k else 0))
        self.D.set(np.array(X), np.array(Rr))
def wetland(seed, sunx=1., puddles=((-1.1, .6, .6), (1.3, .9, .7))):
    R.light("storm", sunx)
    R.sand("storm", seed)
    R.Storm(44, 8, 100, 3)
    for i, (x, y, r) in enumerate(puddles):
        R.puddle((x, y, .035), r, i + seed)


def s_ask(S, T):
    """Sir, why do you want it upside down? He bows with the straw hat in his claw, rain drums on his bald head; the toad on a stool of sand looks up at him like a minister."""
    wetland(12)
    b = R.burghi()
    TD = R.Toad((.55, -.35, .04), 1.1)
    RN, SP = rain(240, ((-4, 4), (.6, 7), (0, 5)), 3), Splash(30, ((-2.5, 2.5), (.2, 4)), 3)
    HT = [o for o in bpy.data.objects if o.name.split(".")[0] == "boater" and (o.parent is None or o.parent.name.split(".")[0] != "boater")]

    def anim(t, lt, u):
        s = T.amp(t, "B")
        RN.set(t, 9., .3)
        SP.set(t)
        k = ease(seg(lt, .1, .5)) - .6 * ease(seg(lt, .9, 1.2))
        place(b, -.42, .0, 0, .55)
        C.act(t, s, look=(.5, -.6), wide=.4, brow=.5, nod=.26 * k + .06, tilt=.08, arms=(1.3, 1.6), blink=lt - .9)
        TD.pose(t, look=(-.8, .7), yaw=-.35, blink=lt - 1.3)
        cam((lerp(.9, .1, ease(u)), lerp(-3.2, -2.8, u), lerp(1.0, 1.1, u)), (.0, 0, lerp(.92, .95, u)), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_bleat(S, T):
    """The answer: the toad's throat swells as big as the toad, and out of the little beast comes the roar of a sheep; the rain bends aside in rings, Burghi leans back like in a storm, his eyes pressed flat."""
    wetland(13, -1)
    TD = R.Toad((.0, -.55, .04), 1.15)
    b = R.burghi()
    RN = rain(260, ((-3.5, 3.5), (-1., 6), (0, 4.5)), 4)
    RG = [K.prim("torus", "wv", K.pbr("wvm", (.70, 1, .92), .4, emit=(.5, .95, .85), es=.8, alpha=.35), None, major_radius=1, minor_radius=.012, major_segments=100, minor_segments=10) for _ in range(5)]
    for o in RG:
        o.rotation_euler.x = PI / 2
        o.visible_shadow = False
    d = T.w(1) - .3 - T.we(0) - .1

    def anim(t, lt, u):
        c = ease(seg(lt, .15, .45)) * (1 - ease(seg(lt, d * .80, d * .95)))
        tr = math.sin(lt * 46) * c
        RN.set(t, 8., .3 + 2.0 * c)
        TD.pose(t, look=(.0, .6), call=c * (1 + .06 * tr), talk=.9 * c, lids=.45 * c, squash=.04 * tr, blink=9)
        for i, o in enumerate(RG):
            g = (lt - .4 - .24 * i)
            on = g > 0 and c > .1
            o.location = (0, -.75 + .2 * i - .5 * g, .45)
            o.scale = ((.25 + 1.7 * g) if on else 1e-4,) * 3
        place(b, .55, .55, 0, -.25)
        b.rotation_euler.x = -.22 * c
        C.act(t, 0, look=(-.4, -.5), wide=.9 * (1 - c), brow=-.8, tilt=.05 * tr + .12 * c, nod=-.10 * c, arms=(1.2 + 1.2 * c, 1.2 + 1.0 * c), blink=lt - .22)
        cam((lerp(-.7, .25, ease(u)) + .008 * tr, lerp(-3.0, -2.6, u), lerp(.55, .70, u) + .008 * tr), (.12, 0, lerp(.70, .74, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_sheep(S, T):
    """He talks like a sheep! As Burghi sees it: the toad in a thick cream-white fleece with a little bell round its neck, chewing a flower."""
    wetland(14)
    TD = R.Toad((0, 0, .04), 1.2)
    q = random.Random(4)
    wl = K.pbr("wool", (.90, .80, .56), .95, sss=.35, bump=.8, bscale=26)
    p = K.prim("uv_sphere", "woo", wl, None, segments=24, ring_count=16)
    p.hide_render = True
    for i in range(150):
        a, h = i * 2.39996, 1 - 1.15 * (i + .5) / 150
        r = math.sqrt(max(0, 1 - h * h))
        x, y = r * math.cos(a), r * math.sin(a)
        if y < -.55 and h < .75:
            continue
        o = bpy.data.objects.new("woo", p.data)
        K.link(o, TD.B)
        s = q.uniform(.052, .078)
        o.location, o.scale = (x * .27, y * .27 + .04, .22 + h * .21), (s,) * 3
    BL = K.empty("bel", (0, -.33, .05), TD.B)
    V.lathe("bel", [(.050, 0), (.046, .02), (.034, .055), (.01, .07), (0, .07)], R.GOLD(), BL, n=40)
    FL = K.empty("fw", (.06, -.315, .20), TD.B)
    K.tube("fw", [(0, 0, 0), (.10, -.03, -.01), (.17, -.04, .02)], .006, K.pbr("cag", (.05, .24, .07), .7), FL)
    for i in range(6):
        a = i * PI / 3
        K.prim("uv_sphere", "fw", K.pbr("ptl", (.95, .30, .02), .6, sss=.2), FL, loc=(.19 + .026 * math.cos(a), -.045, .025 + .026 * math.sin(a)), scale=(.018, .007, .018), segments=16, ring_count=10)
    RN, SP = rain(240, ((-3, 3), (.4, 6), (0, 3.6)), 5), Splash(26, ((-2, 2), (.2, 3)), 5)

    def anim(t, lt, u):
        RN.set(t, 9., .3)
        SP.set(t)
        c = abs(math.sin(lt * 8))
        TD.pose(t, look=(.5 * math.sin(lt * 1.6), .1), blink=lt - .9, tilt=.08 * math.sin(lt * 4), yaw=lerp(.35, -.10, u), talk=.0)
        FL.rotation_euler = (0, .35 * math.sin(lt * 8), 0)
        BL.rotation_euler = (0, .5 * math.sin(lt * 9), 0)
        TD.R.location.z = .04 + .05 * c
        cam((lerp(-1.0, .5, ease(u)), lerp(-2.4, -2.0, u), lerp(.50, .62, u)), (0, 0, lerp(.34, .36, u)), 24, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_wife(S, T):
    """He calls his wife. For the time is very short. Far behind him, rain between them, a second bump in the wet sand; it opens; two eyes with lashes; and with three great leaps she comes."""
    wetland(15, -1, ((-1.6, 1.6, .8),))
    TD = R.Toad((-.55, -.55, .04), 1.0)
    L = R.Toad((.9, 3.2, 0), .95, "lady", True, (.34, .24, .06))
    RN, SP = rain(260, ((-3.5, 3.5), (-.4, 7), (0, 4)), 6), Splash(36, ((-2.4, 2.4), (-.4, 5)), 6)
    d = T.we(2) - T.w(2) + .6

    def anim(t, lt, u):
        RN.set(t, 9., .3)
        SP.set(t)
        c = .5 + .5 * math.sin(lt * 9)
        TD.pose(t, call=.85 * c * (u < .6), talk=.6 * c * (u < .6), look=(lerp(-.2, .8, ease(seg(u, .55, .65))), .3), yaw=lerp(2.3, .5, ease(seg(u, .50, .66))))
        k = seg(u, .30, .92)
        j = min(2.999, k * 3)
        f = j - int(j)
        a, e = Vector((.95, 3.2, .04)), Vector((.40, -.35, .04))
        q = (int(j) + ease(f)) / 3
        p = a.lerp(e, q)
        h = 4 * f * (1 - f) * .55 if 0 < k < 1 else 0
        L.R.location = (p.x, p.y, p.z + h - .34 * (1 - ease(seg(u, .08, .22))))
        L.pose(t, look=(-.5, .1), squash=.16 * (1 - min(1, h * 5)) * (0 < k < 1), arms=.5 * min(1, h * 3), blink=lt - d * .95, yaw=-.15)
        cam((lerp(-1.3, .1, ease(u)), lerp(-3.4, -2.9, u), lerp(.95, .75, u)), (.05, .3, lerp(.42, .36, u)), 23, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_hurry(S, T):
    """And why all this hurry? The two toads shoot past him, once from the left, once from the right, leaving fountains; his head turns after them twice round its spring."""
    wetland(16, 1, ((-1.5, -.35, .6), (1.5, -.3, .6)))
    b = R.burghi()
    A_, B_ = R.Toad((0, 0, 0), .9), R.Toad((0, 0, 0), .88, "lady", True, (.34, .24, .06))
    RN, SP = rain(240, ((-3.5, 3.5), (.4, 7), (0, 4.4)), 7), Splash(30, ((-2.5, 2.5), (-.5, 4)), 7)
    FO = W.Dots(90, (.55, .95, .88), .5, "fo")
    q = np.random.default_rng(4)
    a, v, w = q.uniform(0, 6.28, 90), q.uniform(.3, 1.2, 90), q.uniform(1.2, 2.8, 90)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        RN.set(t, 9., .3)
        SP.set(t)
        X, Rr = np.zeros((90, 3)), np.zeros(90)
        xs = []
        for i, (D, t0, sd) in enumerate(((A_, .15, 1), (B_, .55, 1), (A_, 1.35, -1))):
            g = lt - t0
            if i == 0 and lt > 1.3:
                continue
            if i == 2 and lt <= 1.3:
                continue
            x = sd * (-2.6 + 4.6 * g)
            f = (g * 2.4) % 1
            h = 1.5 * f * (1 - f)
            D.R.location = (x, -.75, .04 + h)
            D.pose(t, look=(.6 * sd, 0), yaw=sd * 1.35, squash=.12 * (1 - min(1, h * 6)), arms=.4)
            xs.append(x)
            gg = g - 1.1 / 4.6 - .05
            if gg > 0:
                m = slice(i * 30, i * 30 + 30)
                X[m] = np.stack([-1.4 * sd + v[m] * gg * np.cos(a[m]), -.5 + v[m] * gg * np.sin(a[m]), w[m] * gg - 4.6 * gg * gg], 1)
                Rr[m] = .018
        FO.set(X, Rr)
        x = min(xs, key=abs) if xs else 0
        place(b, 0, .12, .10 * abs(math.sin(lt * 9)), max(-.5, min(.5, .3 * x)))
        C.act(t, s, look=(max(-.9, min(.9, x * .7)), -.6), wide=.9, brow=-.5, yaw=max(-.5, min(.5, .3 * x)), tilt=.10 * math.sin(lt * 9), arms=(2.3, 2.3), blink=lt - 1.2)
        cam((lerp(.5, -.4, ease(u)), lerp(-3.6, -3.3, u), lerp(.8, 1.05, u)), (0, 0, lerp(.95, 1.0, u)), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_dries(S, T):
    """His young grow up in a pond. And the pond dries out quickly. The rain is over, the sun runs over the sky; the puddle with its black commas draws in, day by day, and leaves ring after ring of cracked mud."""
    R.light("noon", 1)
    R.sand("noon", 17)
    n = 60
    for i in range(6):                                                                     # rings of mud, darker towards the water
        c = TB.mix((.62, .36, .12), (.20, .11, .04), i / 5)
        K.prim("cylinder", "mud", K.pbr("mud%d" % i, c, .55 + .05 * (5 - i), bump=.8, bscale=7 + i, coat=.05 * i), None, loc=(0, 0, .022 + .004 * i), scale=(1.45 - .19 * i, 1.05 - .14 * i, 1), radius=1, depth=.004, vertices=80)
    PD = R.puddle((0, 0, .052), 1.40, 5)
    mv = R.tadpoles(44, 3, ((-.80, .80), (-.55, .55)), .062, .020)
    TP = [o for o in bpy.data.objects if o.name.split(".")[0] == "tp" and o.type == "EMPTY"]
    SU = K.light("SUN", (0, 0, 9), 2.2, (1, .80, .50), .03, None)
    z = R.ziad((-1.2, 1.35, 0), .6)
    ST = W.Dots(50, (.95, .95, .85), .2, "ste")
    q = np.random.default_rng(2)
    P, p = q.uniform(-1, 1, (50, 2)), q.uniform(0, 1, 50)

    def anim(t, lt, u):
        k = lerp(1., .36, ease(seg(u, .25, .95)))
        PD.scale = (k, k, 1)
        mv(t * 1.3)
        for o in TP:
            o.location.x *= k
            o.location.y *= k
        a = lerp(-1.2, 1.2, (lt * .75) % 1)
        SU.rotation_euler = (-.5, -a, 0)
        SU.data.energy = 3.2 * math.cos(a) ** .6
        ph = (p + lt * .6) % 1
        ST.set(np.stack([P[:, 0] * .8 * k, P[:, 1] * .5 * k, .1 + .9 * ph], 1), .011 * np.sin(PI * ph))
        hands(z, HANG, ((.46, -.40, 1.02, .4, .2), (-.38, -.12, 1.0, .2, .5)), 1.)
        K.face(z, brows=.1, jaw=T.amp(t, "Z"), yaw=.1, pitch=.20, blink=lt - 1.4)
        S3.wear(z)
        cam((lerp(1.6, -.5, ease(u)), lerp(-3.3, -2.4, u), lerp(2.7, 2.1, u)), (-.1, .3, lerp(.72, .62, u)), 21, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_howmany(S, T):
    """How many days do they need? He lies on his belly at the rim of an umbrella pond and counts with the tip of his claw what swims there; one of them looks at him."""
    wetland(18)
    b = R.burghi()
    P = R.Pond((.28, -.55, 0), 2, 1.0)
    mv = R.tadpoles(16, 5, ((-.25, .25), (-.2, .2)), .256, .017)
    RN, SP = rain(220, ((-3, 3), (.5, 6), (0, 4)), 8), Splash(26, ((-2, 2), (.2, 3)), 8)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        RN.set(t, 9., .3)
        SP.set(t)
        mv(t, (.28, -.55))
        place(b, -.40, .05, -.10, .55)
        C.act(t, s, look=(.6, -.9), wide=.7, brow=.3, nod=.20, tilt=.10, yaw=.10, arms=(1.2, 1.55 + .15 * math.sin(lt * 14)), blink=lt - .8)
        cam((lerp(1.0, .2, ease(u)), lerp(-2.9, -2.5, u), lerp(1.6, 1.35, u)), (.0, -.1, lerp(.80, .78, u)), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_grow(S, T):
    """About two weeks. And the fastest grow up in nine days. Under water, sun rays on top: a tadpole swims towards us, legs bud out, the tail melts, the eyes come up, and the little toad gives one kick and jumps through the shining ceiling."""
    K.world((.02, .09, .08), 1)
    G.H_.gradient((0, 9, -4), (26, 12), [(0, (.10, .07, .02)), (.35, (.06, .20, .15)), (.75, (.16, .48, .40)), (1, (.55, .82, .60))], 1.)
    K.light("AREA", (-1.6, -2.4, 2.6), 90, (1, .88, .60), 1.0, (0, 0, .2)).visible_glossy = False
    K.light("AREA", (2., 1.6, 1.8), 80, (.30, .95, .80), 1.0, (0, 0, .2)).visible_glossy = False
    m = K.beam_mat("ry", (.55, .80, .50), .12, 1.6)
    for i, (x, a) in enumerate(((-1.6, .2), (-.3, .1), (1.0, -.1), (2.2, -.2))):
        K.prim("cone", "ry", m, None, loc=(x, 3.5 + .4 * i, 1.2), rot=(0, a, 0), radius1=.8, radius2=.35, depth=6, vertices=36, end_fill_type="NOTHING").visible_shadow = False
    cl = R.cloth(R.TEAL)
    K.prim("cube", "bt", K.pbr("wsd", (.42, .25, .09), .8, bump=.7, bscale=14), None, loc=(0, 3, -.95), scale=(9, 5, .1), size=2)
    n = 60
    v = [(lerp(-6, 6, i / n), lerp(-2, 9, j / n), 1.35) for j in range(n + 1) for i in range(n + 1)]
    wa = K.mesh("wsf", v, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)], K.pbr("wsu", (.55, .90, .70), .06, coat=1., emit=(.55, .85, .55), es=.55, alpha=.75), None)
    V0 = np.array(v)
    TD = R.Toad((0, 0, 0), .001)
    E = K.empty("tpb", (0, 0, 0))
    bm = K.pbr("tdb", (.12, .11, .025), .35, coat=.8, sss=.2, bump=.2, bscale=18)
    K.prim("uv_sphere", "tb", bm, E, scale=(.20, .27, .19), segments=60, ring_count=40)
    HE = K.empty("he", (0, 0, 0), E)
    ey = Z5.eyes(HE, .055, .11, -.235, .055)
    K.tube("tb", [(-.04, -.268, -.03), (0, -.275, -.045), (.04, -.268, -.03)], .006, R.INK(), E)
    k_ = 24
    TL = K.mesh("tl", [(0, 0, 0)] * (2 * k_), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(k_ - 1)], K.pbr("tdt", (.20, .18, .05), .4, coat=.6, alpha=.85), E)
    TL.modifiers.new("t", "SOLIDIFY").thickness = .012
    LG = []
    for sd in (-1, 1):
        A = K.empty("lg", (sd * .13, .16, -.06), E)
        K.tube("tb", [(0, 0, 0), (sd * .14, .06, -.03), (sd * .10, .17, -.09), (sd * .16, .22, -.12)], .030, bm, A, [1.2, 1., .7, .5])
        LG.append(A)
    BU = W.Dots(60, (.90, 1, .85), .5, "bub")
    q = np.random.default_rng(3)
    P = np.stack([q.uniform(-2, 2, 60), q.uniform(-.5, 3, 60)], 1)
    p, r_ = q.uniform(0, 1, 60), q.uniform(.006, .02, 60)
    SM = R.tadpoles(24, 8, ((-1.8, 1.8), (1.0, 3.0)), .1, .035)
    SO = [o for o in bpy.data.objects if o.name.split(".")[0] == "tp" and o.type == "EMPTY"]
    hz = [random.Random(i).uniform(-.6, .9) for i in range(len(SO))]
    d = T.we(6) - T.w(6) + .5

    def anim(t, lt, u):
        c = V0.copy()
        c[:, 2] += .05 * np.sin(c[:, 0] * 3 + lt * 2) + .04 * np.sin(c[:, 1] * 4 - lt * 2.4)
        wa.data.vertices.foreach_set("co", c.astype(np.float32).ravel())
        wa.data.update()
        SM(t * .8)
        for o, h in zip(SO, hz):
            o.location.z = h
        ph = (p + lt * .22) % 1
        BU.set(np.stack([P[:, 0], P[:, 1], -.85 + 2.2 * ph], 1), r_)
        lg = ease(seg(u, .30, .50))
        tl = 1 - ease(seg(u, .48, .68))
        mo = ease(seg(u, .60, .70))
        ju = seg(u, .80, 1.)
        x, zz = lerp(.75, 0, ease(seg(u, 0, .30))), .12 + .04 * math.sin(lt * 3)
        yaw = lerp(1.0, .25, ease(seg(u, 0, .35)))
        E.location, E.rotation_euler = (x, 0, zz), (0, .08 * math.sin(lt * 5), yaw + .10 * math.sin(lt * 9) * tl)
        E.scale = (max(1e-4, 1 - mo),) * 3
        s = np.linspace(0, 1, k_)
        A = .16 * s * np.sin(lt * 15 - s * 5)
        hh = .13 * np.sin(PI * np.clip(s * .85 + .15, 0, 1)) * (.35 + .65 * tl)
        y = .20 + .62 * s * max(.02, tl)
        Q = np.empty((2 * k_, 3))
        Q[0::2] = np.stack([A, y, hh], 1)
        Q[1::2] = np.stack([A, y, -hh], 1)
        TL.data.vertices.foreach_set("co", Q.astype(np.float32).ravel())
        TL.data.update()
        for L_, sd in zip(LG, (-1, 1)):
            L_.scale = (max(1e-4, lg),) * 3
            L_.rotation_euler = (.35 * math.sin(lt * 8), 0, sd * .25 * math.sin(lt * 8))
        Z5.look(ey, .2, .1, .055, lt - .8, .4)
        TD.R.scale = (max(1e-4, .80 * mo),) * 3
        TD.R.location = (0, 0, zz - .17 + 2.6 * ju ** 1.6)
        TD.R.rotation_euler = (-.5 * ju, 0, .25)
        TD.pose(t, look=(0, .5 * ju), wide=.5, blink=lt - d * .72, squash=.14 * (seg(u, .74, .80) - seg(u, .80, .83)), arms=.8 * min(1, ju * 4))
        cam((lerp(-.5, .5, ease(u)), lerp(-2.7, -2.3, u), lerp(.10, -.05, u)), (lerp(.2, 0, ease(u)), 0, lerp(.18, .30, u) + .35 * ju), 25, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_click(S, T):
    """An umbrella upside down... means a pond! His own umbrella hangs over his arm, turned over, forgotten; the rain has filled it; he looks into it, a tiny tadpole looks back; his eyes grow as big as plates."""
    wetland(19, -1)
    b = R.burghi()
    P = R.Pond((.0, -.62, .42), 1, 1.05, 0, .05, .39)
    for o in P.E.children:
        if o.type == "CURVE":
            o.hide_render = True
    mv = R.tadpoles(5, 9, ((-.2, .2), (-.12, .12)), .69, .018)
    SP2 = Splash(12, ((-.3, .3), (-.85, -.40)), 3, .69)
    RN, SP = rain(240, ((-3, 3), (-.4, 6), (0, 4)), 9), Splash(26, ((-2, 2), (.2, 3)), 9)
    d = T.we(7) - T.w(7) + .5
    a_ = T.w(7, 2) - T.w(7) + .3

    def anim(t, lt, u):
        s = T.amp(t, "B")
        RN.set(t, 9., .3)
        SP.set(t)
        SP2.set(t)
        mv(t, (0, -.62))
        g = ease(seg(lt, a_ - .15, a_ + .10))
        P.w.scale = (lerp(.7, 1, ease(seg(u, 0, .4))),) * 2 + (1,)
        place(b, 0, .10, .10 * g * abs(math.sin(lt * 9)), 0)
        C.act(t, s, look=(0, lerp(-.95, .1, g)), wide=lerp(.3, 1., g), brow=lerp(.2, 1., g), nod=lerp(.18, 0, g), tilt=lerp(.12, 0, g), arms=(lerp(1.6, 2.9, g), lerp(1.6, 2.9, g)), blink=lt - a_ + .05)
        cam((lerp(-.8, .15, ease(u)), lerp(-3.4, -2.7, ease(u)), lerp(1.75, 1.45, u)), (0, 0, lerp(1.0, 1.12, u)), 23, roll=lerp(-.05, .03, u))
        return {}
    return anim


def s_waits(S, T):
    """He does not fear any rain. He waits for it the whole year. Ziad and the toad side by side on a dune crest, wet, faces up, eyes shut, both with the same smile."""
    wetland(20)
    z = R.ziad((-.42, .0, 0), .12)
    TD = R.Toad((.48, -.35, .50), 1.25)
    R.barrel((.48, -.32, -.08), None, 2, 0)
    RN, SP = rain(300, ((-3.5, 3.5), (-1.0, 6), (0, 4)), 10), Splash(30, ((-2, 2), (-.6, 3)), 10)

    def anim(t, lt, u):
        RN.set(t, 7., .2)
        SP.set(t)
        k = ease(seg(lt, .1, .6))
        o = ease(seg(u, .62, .72))
        hands(z, HANG, ((.44, -.24, 1.10, -1.1, .5), (-.44, -.24, 1.10, -1.1, .5)), k)
        K.face(z, brows=.4, lids=.9 * k * (1 - o), jaw=T.amp(t, "Z"), yaw=.35 * o, pitch=-.18 * k * (1 - o), blink=9)
        S3.wear(z)
        TD.pose(t * .7, lids=.95 * k * (1 - o), look=(-.8 * o, .4), tilt=0, yaw=-.10)
        TD.B.rotation_euler.x = -.22 * k * (1 - .5 * o)
        cam((lerp(1.1, -.4, ease(u)), lerp(-3.2, -2.8, u), lerp(.8, 1.3, u)), (0, 0, lerp(1.08, 1.15, u)), 23, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_children(S, T):
    """And how many children has he? Burghi has got out tiny knitted caps, one, two, three, and lines them up on his arm."""
    wetland(21, -1)
    b = R.burghi()
    q = random.Random(2)
    CP = []
    cs = [R.SAFF, R.VERM, R.TEAL, R.MUST, R.OLIVE]
    for i in range(7):
        E = K.empty("cap", (0, 0, 0))
        m = K.pbr("kn%d" % (i % 5), cs[i % 5], .95, bump=.9, bscale=50)
        V.lathe("cap", [(.055, 0), (.060, .012), (.055, .024), (.050, .045), (.030, .075), (0, .085)], m, E, n=36)
        K.prim("torus", "cap", K.pbr("kncr", R.CREAM, .95, bump=.9, bscale=50), E, loc=(0, 0, .010), major_radius=.054, minor_radius=.013, major_segments=36)
        K.prim("uv_sphere", "cap", K.pbr("kncr", R.CREAM, .95, bump=.9, bscale=50), E, loc=(0, 0, .095), scale=(.022,) * 3, segments=20, ring_count=14)
        CP.append(E)
    RN, SP = rain(220, ((-3, 3), (.5, 6), (0, 4)), 11), Splash(26, ((-2, 2), (.2, 3)), 11)
    K.prim("cube", "bd", R.mat("gwt", (.55, .28, .10), .45, coat=.4, bump=.3, bscale=6), None, loc=(0, -.62, .90), scale=(.62, .10, .02), size=2, bevel=.01)
    for x in (-.55, .55):
        K.prim("cylinder", "bd", R.WOOD(), None, loc=(x, -.62, .44), radius=.03, depth=.9, vertices=20)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        RN.set(t, 9., .3)
        SP.set(t)
        place(b, 0, .05, 0, .04 * math.sin(lt * 4))
        for i, E in enumerate(CP):
            g = seg(lt, .05 + .13 * i, .32 + .13 * i)
            x = -.50 + i * .165
            E.location = (x, -.62 + .25 * (1 - g), .92 + .55 * (1 - g) ** 2 * (g > 0) + .02 * abs(math.sin(lt * 9 + i)) * (g >= 1))
            E.scale = (1.25 * g + 1e-4,) * 3
            E.rotation_euler = (0, 0, 4 * (1 - g))
        C.act(t, s, look=(lerp(-.6, .6, u), -.6), wide=.5, brow=.9, nod=.10, tilt=.08 * math.sin(lt * 5), arms=(1.8 + .3 * math.sin(lt * 14), 1.8 - .3 * math.sin(lt * 14)), blink=lt - 1.0)
        cam((lerp(-.8, .5, ease(u)), lerp(-2.7, -2.4, u), lerp(1.35, 1.25, u)), (0, -.1, 1.14), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_eggs(S, T):
    """His wife may lay three thousand eggs! Into the umbrella: string after string of glass beads, each with a black dot, spirals into the water, layer over layer: three thousand of them, counted. She sits on the rim and is not even finished."""
    wetland(22)
    P = R.Pond((0, 0, .0), 4, 2.4, 0, .06, .39)
    for o in P.E.children:
        if o.type == "CURVE":
            o.hide_render = True
    N = 3000
    EG = W.Dots(N, (.80, .92, .70), .25, "egg")
    EG.o.data.materials[0] = K.pbr("egj", (.75, .95, .80), .05, coat=1., alpha=.42, emit=(.5, .8, .5), es=.12)
    ED = W.Dots(N, (.02, .02, .01), .0, "egd")
    i = np.arange(N)
    L_ = i % 5
    j = i // 5
    r = .06 + .88 * (j / 600) ** .5
    a = np.cumsum(.030 / np.maximum(.05, r)) + L_ * 2 * PI / 5
    X = np.stack([r * np.cos(a), r * np.sin(a) * 1., .575 + .012 * np.sin(j * .7 + L_) + 0 * r], 1)
    L = R.Toad((0, 0, 0), 1.35, "lady", True, (.34, .24, .06))
    RN = rain(160, ((-3, 3), (1.2, 6), (0, 4)), 12)

    def anim(t, lt, u):
        RN.set(t, 9., .3)
        k = ease(seg(u, .05, .92)) * N
        on = i < k
        w = np.stack([0 * a, 0 * a, .008 * np.sin(lt * 3 + r * 9)], 1)
        dr = np.clip((k - i) / 160, 0, 1)
        Y = X + w + np.stack([0 * a, 0 * a, .16 * (1 - dr) ** 2], 1)
        EG.set(Y, np.where(on, .0145, 0))
        ED.set(Y, np.where(on, .0062, 0))
        L.R.location = (.72, .74, .74)
        L.pose(t, look=(-.6, -.6), yaw=-.75, squash=.05 * math.sin(lt * 9), lids=.35, blink=lt - 1.4)
        cam((lerp(-1.5, .7, ease(u)), lerp(-3.3, -2.3, u), lerp(3.0, 2.3, u)), (.05, .10, lerp(.55, .62, u)), 25, roll=lerp(-.12, .08, u))
        return {}
    return anim


def s_notenough(S, T):
    """Then one umbrella is not enough! The pond boils over with little tails; he tries to hold them in with both arms; one sits on his hat."""
    wetland(23, -1)
    b = R.burghi()
    P = R.Pond((0, -.62, .42), 2, 1.05, 0, .05, .39)
    for o in P.E.children:
        if o.type == "CURVE":
            o.hide_render = True
    mv = R.tadpoles(60, 9, ((-.34, .34), (-.30, .30)), .70, .024)
    TP = [o for o in bpy.data.objects if o.name.split(".")[0] == "tp" and o.type == "EMPTY"]
    q = random.Random(5)
    H = [(q.random(), q.uniform(.15, .55)) for _ in TP]
    RN, SP = rain(220, ((-3, 3), (.5, 6), (0, 4)), 13), Splash(26, ((-2, 2), (.2, 3)), 13)
    FO = Splash(26, ((-.4, .4), (-.95, -.3)), 6, .70)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        RN.set(t, 9., .3)
        SP.set(t)
        FO.set(t * 1.4)
        mv(t * 1.6, (0, -.62))
        for o, (p, h) in zip(TP, H):
            f = (t * 1.1 + p) % 1
            if p > .45:
                o.location.z = .70 + 4 * h * f * (1 - f)
                o.rotation_euler.x = lerp(.9, -.9, f)
        place(b, 0, .08, .03 * abs(math.sin(lt * 11)), .08 * math.sin(lt * 7))
        C.act(t, s, look=(.7 * math.sin(lt * 6), -.8), wide=1., brow=-.6, nod=.14, tilt=.10 * math.sin(lt * 8), arms=(1.7 + .5 * math.sin(lt * 12), 1.7 - .5 * math.sin(lt * 12)), blink=lt - 1.3)
        cam((lerp(.9, -.3, ease(u)), lerp(-3.1, -2.7, u), lerp(1.7, 1.45, u)), (0, -.1, lerp(1.05, 1.10, u)), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_free(S, T):
    """We turn them all over! All the umbrellas for nothing! He kicks the counter; out of the shop shoots a fountain of umbrellas, they open in the air, turn over, and sail down upside down into the desert, a whole flock."""
    R.light("storm", 1)
    R.sand("storm", 24)
    R.Storm(44, 8, 100, 3)
    R.Stall((0, 1.3, 0), 0, 18)
    SG = K.empty("sgn", (0, 0, 0))
    p = R.tag_plane("fr", R.IMG + "/s12_free.png", .42, .17, SG)
    K.prim("cube", "sgn", R.WOOD(), SG, loc=(0, .03, 0), scale=(.47, .018, .21), size=2, bevel=.02)
    K.prim("cylinder", "sgn", R.WOOD(), SG, loc=(0, .05, -.50), radius=.022, depth=.7, vertices=18)
    b = R.burghi()
    q = random.Random(7)
    U = []
    for i in range(16):
        U.append((R.Um(i, .55, .80, name="fu%d" % i, o=0), q.uniform(-1, 1), q.uniform(-1, 1), .15 + .10 * i, q.uniform(2.6, 3.8)))
    RN, SP = rain(260, ((-4, 4), (-.6, 7), (0, 5)), 14), Splash(34, ((-3, 3), (-.8, 4)), 14)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        RN.set(t, 9., .4)
        SP.set(t)
        place(b, .10, -.35, .16 * abs(math.sin(lt * 7)), .10 * math.sin(lt * 5))
        C.act(t, s, look=(.1, .3), wide=.6, brow=1., tilt=.10 * math.sin(lt * 7), arms=(2.8 + .2 * math.sin(lt * 9), 2.35), blink=lt - 1.2)
        k = ease(seg(lt, T.w(12, 2) - T.w(12), T.w(12, 2) - T.w(12) + .4)) if len(T.lines[12]["words"]) > 3 else 1
        R.hold(b, SG, 1, (.12, -.02, lerp(-.3, .62, k)), (0, .06 * math.sin(lt * 6), 0))
        SG.scale = (max(1e-4, k),) * 3
        for x, a, c, t0, v in U:
            g = lt - t0
            if g <= 0:
                x.E.location = (0, 1.0, -3)
                continue
            f = ease(seg(g, .45, .7))
            x.set(f)
            up = 1.0 + v * g - 2.2 * g * g if g < .75 else 1.0 + v * .75 - 2.2 * .5625 - .55 * (g - .75)
            x.E.location = (a * 2.9 * min(g, 1.6), 1.0 + c * 1.3 * min(g, 1.4) - .3 * g, max(.62, up))
            x.E.rotation_euler = (PI * ease(seg(g, .6, 1.3)) + .2 * math.sin(g * 4), .25 * math.sin(g * 3 + a), g * 3)
        cam((lerp(-.9, .6, ease(u)), lerp(-4.0, -5.4, ease(u)), lerp(.9, 1.4, u)), (0, 0, lerp(1.4, 1.75, u)), 22, roll=lerp(-.06, .06, u))
        return {}
    return anim
