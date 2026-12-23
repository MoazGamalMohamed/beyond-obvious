"""FILM 16, scene 4: the singer in the mud.

Lines: 0 B another caller! what is this hum? | 1 Z this hum robbed a whole neighbourhood of its sleep! | 2 B where did they live? | 3 Z in floating houses near San Francisco | 4 B perhaps it was an old engine | 5 Z they looked for it a long time, then they looked under the houses |
6 B and what did they find? | 7 Z a fat fish in the mud... that sings! | 8 B and for whom does this fat one sing all night long? | 9 Z it calls a bride! | 10 B all this noise in order to get married! | 11 Z but it is not our friend; our friend is in the open ocean
"""
import math
import random

try:
    import bpy
    import cast as C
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
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 5, "CS Monitor 1985"), (7, 9, "DOSITS")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_hum)), dict(t0=w(1) - .3, f=live(s_street)), dict(t0=w(2) - .3, f=live(s_tub)), dict(t0=w(3) - .3, f=live(s_bay)), dict(t0=w(4) - .3, f=live(s_engine)), dict(t0=w(5) - .3, f=live(s_dive)), dict(t0=w(6) - .3, f=live(s_hatch)),
            dict(t0=w(7) - .3, f=live(s_star)), dict(t0=w(8) - .3, f=live(s_shake)), dict(t0=w(9) - .3, f=live(s_bride)), dict(t0=w(10) - .3, f=live(s_pillow)), dict(t0=w(11) - .3, f=live(s_open))]


def evening(k=1., amp=.35):
    """The bay after sunset: olive water, a copper strip, dark hills. Returns the Sea."""
    K.world((.050, .042, .020), 1)
    H_.gradient((0, 60, -30), (240, 90), [(0, (.02, .03, .014)), (.33, (.12, .070, .014)), (.375, (.80, .34, .030)), (.45, (.40, .26, .040)), (.60, (.075, .17, .085)), (1, (.008, .050, .046))], 1. * k)
    K.light("SUN", (-7, 16, 4), 1.5 * k, (1, .54, .16), .06, (0, 0, 0))
    K.light("AREA", (3, -5, 5), 300 * k, (.42, 1, .72), 3, (0, 2, .5)).visible_glossy = False
    K.light("AREA", (-4, -4, 3), 170 * k, (1, .74, .40), 2, (0, 1, .8)).visible_glossy = False
    m = K.pbr("hil", (.018, .040, .020), 1.)
    q = random.Random(5)
    for i in range(9):
        K.prim("uv_sphere", "hil", m, None, loc=(-44 + 11 * i + q.uniform(-3, 3), 52, -1.4), scale=(q.uniform(8, 13), 3, q.uniform(2.5, 5.5)), segments=50, ring_count=24)
    return D.Sea(amp, (.030, .070, .040), x=46, y1=50)


COLS = [(.52, .13, .030), (.05, .25, .13), (.72, .42, .055), (.62, .52, .30), (.20, .11, .05)]


class House:
    """A house on a boat: a flat hull, coloured boards, a roof, three windows, a chimney, a string of lanterns. The front faces -y; 2.4 wide, 2.3 high. lamp(k)."""

    def __init__(self, loc=(0, 0, 0), s=1., col=0, seed=1, rot=0., power=20):
        E = self.E = K.empty("hbo", loc)
        E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
        q = random.Random(seed)
        c = COLS[col % 5]
        a, r = R.mat("hb%d" % (col % 5), c, .75, bump=.4, bscale=12, col2=tuple(x * .75 for x in c), cscale=5), R.mat("hbr", (.10, .055, .030), .8, bump=.5, bscale=9)
        K.prim("cube", "hb", D.WOOD(), E, loc=(0, 0, .02), scale=(1.45, .85, .20), size=2, bevel=.08)
        K.prim("cube", "hb", R.mat("hbd", (.36, .20, .08), .7, bump=.3, bscale=8), E, loc=(0, 0, .24), scale=(1.50, .90, .025), size=2, bevel=.01)
        K.prim("cube", "hb", a, E, loc=(0, .12, .86), scale=(1.05, .58, .62), size=2, bevel=.02)
        for i in range(9):
            K.prim("cube", "hb", a, E, loc=(0, -.466, .32 + i * .135), scale=(1.055, .010, .058), size=2, bevel=.006)
        K.mesh("hb", [(-1.18, -.62, 1.44), (1.18, -.62, 1.44), (1.18, .84, 1.44), (-1.18, .84, 1.44), (-1.18, .11, 2.02), (1.18, .11, 2.02)], [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4)], r, E, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .05
        K.prim("cylinder", "hb", D.STEEL(), E, loc=(.62, .35, 2.05), radius=.07, depth=.55, vertices=24)
        self.W = []
        for i, x in enumerate((-.62, .0, .62)):
            m = K.pbr("hbw", (.9, .60, .22), .3, emit=(1, .52, .10), es=1.)
            door = i == q.randrange(3)
            h, zc = (.40, .68) if door else (.22, .92)
            K.prim("cube", "hb", m if not door else R.mat("hbdo", (.045, .13, .065), .5, coat=.3), E, loc=(x, -.480, zc), scale=(.17, .012, h), size=2)
            for sx in (-1, 1):
                K.prim("cube", "hb", D.CREAM(), E, loc=(x + sx * .185, -.488, zc), scale=(.018, .014, h + .02), size=2)
            for sz in (-1, 1):
                K.prim("cube", "hb", D.CREAM(), E, loc=(x, -.488, zc + sz * (h + .01)), scale=(.20, .014, .018), size=2)
            if not door:
                K.prim("cube", "hb", D.CREAM(), E, loc=(x, -.488, zc), scale=(.010, .012, h), size=2)
                self.W.append(m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"])
        self.L = K.light("POINT", (0, -1.0, .95), power * s * s, (1, .58, .18), .3, None, E)
        self.L.visible_glossy = False
        self.p = power * s * s
        lm = [R.mat("hln%d" % i, c, .4, emit=c, es=1.8) for i, c in enumerate(((1, .46, .05), (.35, .85, .20), (.95, .66, .12)))]
        for i in range(8):
            a_ = i / 7
            K.prim("uv_sphere", "hb", lm[i % 3], E, loc=(lerp(-1.15, 1.15, a_), -.70, 1.40 - .20 * math.sin(PI * a_)), scale=(.045, .045, .058), segments=18, ring_count=12)

    def lamp(self, k):
        for w in self.W:
            w.default_value = .03 + 1.7 * k
        self.L.data.energy = self.p * k

    def float(self, SE, t, dz=.04, jig=0.):
        x, y = self.E.location.x, self.E.location.y
        h = SE.h(x, y, t)
        self.E.location.z = h + dz + jig * .02 * math.sin(t * 70 + x)
        self.E.rotation_euler.x = .6 * math.atan(SE.h(x, y + .5, t) - SE.h(x, y - .5, t))
        self.E.rotation_euler.y = -.6 * math.atan(SE.h(x + .5, y, t) - SE.h(x - .5, y, t)) + jig * .012 * math.sin(t * 58 + x)


class Singer:
    """The plainfin midshipman: a fat head with a wide mouth, bulging eyes, a tapering body, rows of small gold lights like the buttons of a uniform. .9 long, head at -y. set(t, sing, look)."""

    def __init__(self, loc=(0, 0, 0), s=1., rot=0., col=(.30, .17, .055), lady=False):
        E = self.E = K.empty("mid", loc)
        E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
        self.s0 = s
        n, m = 44, 46
        v = []
        for j in range(m):
            q = j / (m - 1)
            w = np.interp(q, (0, .06, .18, .32, .5, .75, 1), (.05, .20, .27, .25, .16, .075, .02))
            h = np.interp(q, (0, .06, .18, .32, .5, .75, 1), (.03, .10, .155, .175, .13, .070, .02))
            for i in range(n):
                a = 2 * PI * i / n
                v.append((w * math.cos(a), -.42 + .92 * q, h * math.sin(a) * (1 if math.sin(a) > 0 else .8)))
        mt = K.pbr("mid%.2f" % col[1], col, .45, coat=.7, bump=.4, bscale=22, col2=tuple(c * .5 for c in col), cscale=9, sss=.05)
        self.V0 = np.array(v)
        self.o = K.mesh("mid", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(m - 1) for i in range(n)], mt, E)
        for sd in (-1, 1):
            f = [(0, 0, 0), (sd * .16, -.05, .10), (sd * .26, .03, .10), (sd * .28, .12, .04), (sd * .18, .15, -.02)]
            K.mesh("mfi", f, [(0, 1, 2, 3, 4)], mt, E, loc=(sd * .20, -.10, -.02)).modifiers.new("t", "SOLIDIFY").thickness = .012
        K.mesh("mfi", [(0, .10, .10), (0, .20, .24), (0, .35, .21), (0, .50, .10), (0, .56, .0), (0, .48, .0)], [(0, 1, 2, 3, 4, 5)], mt, E).modifiers.new("t", "SOLIDIFY").thickness = .010
        self.J = K.empty("mja", (0, -.36, -.015), E)
        K.prim("uv_sphere", "mm", R.mat("mmo", (.10, .012, .004), .5, coat=.8), self.J, scale=(.165, .045, .030), segments=40, ring_count=20)
        self.mo = self.J.children[-1]
        K.tube("mm", [(sd_ * .175 * math.sin(a), -.075 * math.cos(a) - .0, .0) for sd_ in (1,) for a in np.linspace(-1.5, 1.5, 14)], .016, mt, self.J)
        self.ey = []
        for sd in (-1, 1):
            e = K.empty("mey", (sd * .115, -.255, .145), E)
            K.prim("uv_sphere", "me", R.mat("r_ww", (.86, .80, .62), .15, coat=1.), e, radius=.062, segments=30, ring_count=18)
            p = K.prim("uv_sphere", "me", D.BLACK(), e, loc=(0, -.046, .010), scale=(.030, .022, .030), segments=24, ring_count=14)
            l = K.prim("uv_sphere", "me", mt, e, loc=(0, .010, .020), scale=(.068, .066, .055), segments=30, ring_count=18)
            self.ey.append((e, p, l))
            if lady:
                for k in range(3):
                    K.tube("mla", [(sd * (.02 + .02 * k), -.040, .052), (sd * (.045 + .03 * k), -.075, .085)], .005, D.BLACK(), e)
        B = []
        for sd in (-1, 1):
            for i in range(13):
                q = .10 + .062 * i
                a = -.62
                w = np.interp(q, (0, .06, .18, .32, .5, .75, 1), (.05, .20, .27, .25, .16, .075, .02))
                h = np.interp(q, (0, .06, .18, .32, .5, .75, 1), (.03, .10, .155, .175, .13, .070, .02))
                B.append((sd * w * math.cos(a) * 1.0, -.42 + .92 * q, h * math.sin(a) * .8))
        self.L = W.Dots(len(B), (1, .60, .12), 2.2, "btn", E)
        self.L.set(B, [.012] * len(B))
        self.B = B

    def set(self, t, sing=0., look=(0, 0), wide=0., blink=9., lid=.0):
        k = sing * (.75 + .25 * math.sin(t * 9))
        w = self.V0.copy()
        q = np.exp(-((w[:, 1] + .02) / .20) ** 2)
        w[:, 0] *= 1 + .16 * k * q + .012 * sing * np.sin(t * 90) * q
        w[:, 2] *= 1 + .26 * k * q + .02 * sing * np.sin(t * 90) * q
        w[:, 0] += .05 * np.sin(t * 2.2 - w[:, 1] * 5) * np.clip(w[:, 1], 0, 1) * 1.6
        self.o.data.vertices.foreach_set("co", w.astype(np.float32).ravel())
        self.o.data.update()
        self.mo.scale = (.165 * (1 - .10 * k), .040 + .008 * k, .022 + .060 * k)
        self.L.set(self.B, [.010 + .008 * sing * max(0, math.sin(t * 8 - i % 13 * .6)) for i in range(len(self.B))])
        bl = 1 if 0 <= blink < .14 else 0
        for (e, p, l) in self.ey:
            p.location = (.030 * look[0], -.046, .010 + .028 * look[1])
            c = max(bl, lid)
            l.location = (0, .010 - .040 * c, .020 + .014 * wide)
            l.scale = (.068, .066, .055 + .012 * c)


def mud(k=1.):
    """Under the houses: warm green dark water, a floor of soft mud with stones and shells, lantern light from above. Returns tick(t)."""
    tk = D.deep(.55 * k, "dusk", 260, ((-5, 5), (-2.5, 9), (0, 4)))
    K.terrain("mud", R.mat("mudm", (.17, .095, .035), .9, bump=.6, bscale=5, col2=(.10, .070, .030), cscale=2), (30, 30), 160, lambda x, y: .16 * K.fbm(x * .6, y * .6, 2, 4) * min(1, .2 + math.hypot(x, y) * .4) + .10 * max(0, y - 1), None)
    q = random.Random(8)
    m = R.mat("sto", (.13, .12, .075), .8, bump=.8, bscale=6, col2=(.20, .15, .07), cscale=2)
    for i in range(16):
        x, y = q.uniform(-5, 5), q.uniform(.9, 7)
        L.blob(None, (x, y, .1 * max(0, y - 1)), q.uniform(.15, .5), m, i, .6, .3, 3)
    K.light("AREA", (.6, .8, 4.2), 330 * k, (1, .66, .26), 1.4, (0, 0, .1)).visible_glossy = False
    K.light("AREA", (-2.4, -2.4, 1.8), 65 * k, (.50, 1, .66), 1.3, (0, 0, .2)).visible_glossy = False
    return tk


def s_hum(S, T):
    """Another caller! What is this hum? The telephone does not ring, it hums; the whole desk hums with it, the lamp, the tins, and Burghi so fast that one sees him twice."""
    tk = D.studio(seed=5, sign=False)
    b = D.burghi()
    P = D.Phone((.45, -.06, .83), 1.05, -.35)
    M = D.Mic((-.45, -.10, .82), .40)
    BN = [D.beans((-.78 + .13 * i, .02, .83), 1., None, i) for i in range(3)]

    def anim(t, lt, u):
        tk(t, .2, .8)
        k = ease(seg(u, .1, .3))
        s = math.sin(lt * 88) * k
        P.lift((-.02 * s, 0, .236))
        P.E.location.x = .45 + .006 * s - .10 * u
        M.P.location.x = .010 * s
        for i, o in enumerate(BN):
            o.location.x = -.78 + .13 * i + .005 * s * (-1) ** i
        host = dict(look=(.8, -.4), wide=.9, brow=-.3, tilt=.03 * s, nod=.08, arms=(1.2 + .06 * s, 1.55 - .06 * s), blink=lt - 1.)
        bu(T, t, lt, b, .02 + .014 * s, .56, .12, z=.02 + .004 * s, **host)
        cam((lerp(-.9, .4, ease(u)), lerp(-2.4, -1.9, u), lerp(1.55, 1.35, u)), (.10, .1, 1.08), 28, roll=lerp(.06, -.04, u) + .004 * s)
        return {}
    return anim


def s_street(S, T):
    """This hum robbed a whole neighbourhood of its sleep! Evening on the water: a street of houses that float; all dark; the hum comes, and one window after the other lights up; the houses shiver on their boats."""
    SE = evening()
    HO = [House((x, y, 0), s, i, i + 1, r) for i, (x, y, s, r) in enumerate(((-2.7, 2.4, 1.1, .35), (.2, 3.4, 1.1, .05), (3.0, 2.6, 1.05, -.35), (-5.4, 5.4, 1.2, .3), (-1.9, 6.6, 1.2, .1), (1.8, 7.0, 1.2, -.1), (5.4, 6.2, 1.2, -.3), (-.2, 10.5, 1.2, 0), (4.2, 11, 1.2, 0), (-4.6, 11, 1.2, 0)))]

    def anim(t, lt, u):
        SE.tick(t)
        for i, h in enumerate(HO):
            k = seg(u, .16 + .07 * i, .19 + .07 * i)
            h.lamp(k)
            h.float(SE, t, .04, 1.)
        cam((lerp(-1.6, 1.3, ease(u)), lerp(-4.6, -3.4, u), lerp(1.3, 2.7, u)), (0, 4, lerp(1.2, .8, u)), 25, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_tub(S, T):
    """Where did they live? Burghi floats by in a bathtub, rows with two wooden spoons, looks left and right at the houses that pass."""
    SE = evening()
    HO = [House((x, 4.0 + (i % 2) * 1.6, 0), 1.15, i + 1, i + 3, .1 * (-1) ** i) for i, x in enumerate((-6.2, -2.6, 1.0, 4.6, 8.2))]
    b = D.burghi()
    TB = K.empty("tub", (0, 0, 0))
    V.lathe("tu", [(0, .06), (.40, .06), (.50, .14), (.56, .50), (.60, .56), (.63, .53), (.60, .48), (.55, .10), (.42, 0), (0, 0)], R.mat("tubm", (.80, .72, .52), .15, coat=1.), TB, n=80, sx=1.35, sy=.92)
    SP = []
    for s in (-1, 1):
        e = K.empty("spo", (0, 0, 0))
        K.tube("so", [(0, 0, .30), (0, 0, -.42)], .016, D.WOOD(), e)
        K.prim("uv_sphere", "so", D.WOOD(), e, loc=(0, 0, -.50), scale=(.065, .018, .10), segments=24, ring_count=14)
        SP.append((e, s))
    D.key(.5, (0, 0, 1.0))

    def anim(t, lt, u):
        SE.tick(t)
        for h in HO:
            h.float(SE, t)
        x = lerp(-1.0, .8, u)
        h = SE.h(x, .2, t)
        TB.location, TB.rotation_euler = (x, .2, h - .20), (.04 * math.sin(lt * 2), .05 * math.sin(lt * 3.6), .1)
        r = math.sin(lt * 3.6)
        bu(T, t, lt, b, x, .2, .25 + .5 * math.sin(lt * 1.7), z=h - .10, look=(.8 * math.sin(lt * 1.7), .3), wide=.7, brow=.5, tilt=.05 * r, arms=(1.0 + .35 * r, 1.0 - .35 * r), blink=lt - 1.1)
        for e, s in SP:
            R.hold(b, e, s, (0, 0, 0), (.3 * r * s, s * .75, 0))
        cam((lerp(.8, -.3, ease(u)), lerp(-3.8, -3.4, u), lerp(1.0, 1.5, u)), (lerp(-.4, .3, u), .5, .95), 27, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_bay(S, T):
    """In floating houses near San Francisco. High over the bay: the great rust-red bridge in the evening haze, the lights of the floating village like a handful of embers, long mirror strips on the water."""
    SE = evening(1., .22)
    q = random.Random(3)
    HO = [House((q.uniform(-7, 7), 4 + 1.15 * i, 0), .62, i, i, q.uniform(-.4, .4), 12) for i in range(13)]
    rd = R.mat("brg", (.50, .090, .020), .6, emit=(.5, .08, .01), es=.12)
    y = 40
    for x in (-13, 9):
        for d in (-.8, .8):
            K.prim("cube", "brg", rd, None, loc=(x + d, y, 5.2), scale=(.24, .3, 5.6), size=2)
        for z in (3.2, 5.4, 7.6, 9.8):
            K.prim("cube", "brg", rd, None, loc=(x, y, z), scale=(1.0, .25, .22), size=2)
    K.prim("cube", "brg", rd, None, loc=(-2, y, 2.6), scale=(44, .3, .16), size=2)
    for a, b in ((-13, 9), (-35, -13), (9, 31)):
        P = []
        for i in range(25):
            f = i / 24
            z = 10.6 - 7.6 * 4 * f * (1 - f) if (a, b) == (-13, 9) else (10.6 * f + 2.8 * (1 - f) - 2.6 * math.sin(PI * f) if a < -20 else 10.6 * (1 - f) + 2.8 * f - 2.6 * math.sin(PI * f))
            P.append((lerp(a, b, f), y - .3, z))
            K.tube("brg", [(lerp(a, b, f), y - .3, z), (lerp(a, b, f), y - .3, 2.6)], .030, rd)
        K.tube("brg", P, .10, rd)

    def anim(t, lt, u):
        SE.tick(t)
        for h in HO:
            h.float(SE, t, .02, .3)
        cam((lerp(-4.5, 2.0, ease(u)), lerp(-8, -5.5, u), lerp(6.5, 4.2, u)), (lerp(-1.5, 0, u), 14, lerp(1.0, 1.8, u)), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_engine(S, T):
    """Perhaps it was an old engine. Burghi lies with his headphones against a rusty ship's engine as big as a wardrobe and listens; the engine coughs out one single ring of smoke, and is dead."""
    K.world((.075, .062, .028), 1)
    H_.gradient((0, 6, -4), (26, 14), [(0, (.02, .012, .006)), (.40, (.30, .15, .03)), (.62, (.10, .16, .07)), (1, (.02, .09, .055))], 1.)
    K.prim("cube", "flo", D.WOOD(), None, loc=(0, 1, -.05), scale=(6, 5, .05), size=2)
    E = K.empty("eng", (.75, .55, 0))
    ru = R.mat("rus", (.24, .095, .030), .85, .3, bump=.7, bscale=14, col2=(.10, .11, .070), cscale=4)
    K.prim("cube", "en", ru, E, loc=(0, 0, .55), scale=(.55, .38, .55), size=2, bevel=.05)
    for i in range(3):
        K.prim("cylinder", "en", ru, E, loc=(-.34 + .34 * i, 0, 1.28), radius=.13, depth=.42, vertices=40, bevel=.02)
        for z in (1.14, 1.22, 1.30, 1.38):
            K.prim("torus", "en", D.STEEL(), E, loc=(-.34 + .34 * i, 0, z), major_radius=.140, minor_radius=.012, major_segments=40)
    W_ = K.empty("whe", (0, -.44, .52), E)
    K.prim("torus", "en", D.REDB(), W_, rot=(PI / 2, 0, 0), major_radius=.32, minor_radius=.040, major_segments=60)
    for i in range(5):
        a = i * 2 * PI / 5
        K.tube("en", [(0, 0, 0), (.32 * math.cos(a), 0, .32 * math.sin(a))], .022, D.REDB(), W_)
    PI_ = K.tube("en", [(.55, 0, .8), (.85, 0, .85), (.92, 0, 1.1), (.92, 0, 1.75)], .065, D.STEEL(), E)
    b = D.burghi()
    RG = K.prim("torus", "smk", K.pbr("smk", (.62, .55, .38), 1., alpha=.55, sss=.3), None, major_radius=1, minor_radius=.24, major_segments=60, minor_segments=20)
    K.light("AREA", (-2.2, -2.8, 2.6), 170, (1, .74, .40), 1.3, (0, .3, .9)).visible_glossy = False
    K.light("AREA", (2.8, -1.2, 1.6), 70, (.45, 1, .66), 1.1, (.4, .3, .9)).visible_glossy = False
    K.light("AREA", (.5, 3, 2.6), 110, (1, .60, .22), 1.2, (.4, .3, 1.)).visible_glossy = False

    def anim(t, lt, u):
        k = 1 - ease(seg(u, .45, .62))
        s = math.sin(lt * 40) * .010 * k
        E.location.x = .75 + s
        W_.rotation_euler.y = lt * 6 if k > .99 else 6 * (.45 * T.dur if False else 0) + lt * 6 * 1.
        bu(T, t, lt, b, -.26 + s, .12, .95, z=0, look=(.7, -.1), wide=.3 + .7 * (1 - k), brow=.2, tilt=.22, nod=.05, arms=(1.2, 1.55), blink=lt - .8)
        q = seg(u, .58, 1.)
        RG.location = (1.67, .55, 1.85 + .75 * q)
        r = (.06 + .24 * q) * (q > 0) + 1e-4
        RG.scale = (r, r, r * .8)
        RG.rotation_euler = (.15, .1, 0)
        cam((lerp(-1.2, .3, ease(u)), lerp(-2.9, -2.6, u), lerp(1.2, 1.5, u)), (.32, .3, 1.05), 28, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_dive(S, T):
    """They looked for it a long time, then they looked under the houses. The camera sinks past boards and lanterns through the skin of the water; the keels hang from above like whales asleep; down on the mud something hums."""
    tk = mud(1.9)
    for x, y in ((-2.2, .2), (1.6, -.2)):
        K.light('AREA', (x, y, .5), 150, (1, .62, .22), 1.2, (x, 2.6, 3.2)).visible_glossy = False
    HO = [House((x, y, 3.1), 1.15, i, i + 2, .15 * (-1) ** i, 8) for i, (x, y) in enumerate(((-2.1, 2.6), (1.4, 2.2), (4.6, 4.2), (-5.2, 5)))]
    n = 80
    X, Y = np.meshgrid(np.linspace(-16, 16, n), np.linspace(-5, 26, n))
    CE = K.mesh("cei", np.column_stack([X.ravel(), Y.ravel(), 0 * X.ravel()]).tolist(), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], K.pbr("ceil", (.10, .10, .035), .08, emit=(1, .56, .14), es=.22, coat=1., bump=.5, bscale=1.8), None)
    F = Singer((.05, .75, .16), 1.2, .2)

    def anim(t, lt, u):
        tk(t)
        z = 3.0 + .06 * np.sin(1.3 * X + 1.1 * t) + .05 * np.sin(1.9 * Y - .8 * X + 1.6 * t)
        CE.data.vertices.foreach_set("co", np.column_stack([X.ravel(), Y.ravel(), z.ravel()]).astype(np.float32).ravel())
        CE.data.update()
        for i, h in enumerate(HO):
            h.E.location.z = 3.08 + .04 * math.sin(t * 1.1 + i)
        F.set(t, 1., (0, .4), .3)
        k = ease(seg(u, .05, .95))
        cam((lerp(-.9, .3, k), lerp(-4.2, -2.4, k), lerp(4.6, .75, k)), (lerp(-.3, .05, k), lerp(2, .8, k), lerp(3.9, .35, k)), lerp(24, 29, k), roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_hatch(S, T):
    """And what did they find? Seen from the mud: over us a square of warm light opens in the bottom of a house, Burghi's head comes through it upside down, a lantern in his claw; his eyes search in the dark."""
    tk = mud(.7)
    wd = D.WOOD()
    for x, y, sx, sy in ((-2.9, 1.2, 2.2, 3), (2.9, 1.2, 2.2, 3), (0, -1.9, .75, 2.4), (0, 4.3, .75, 2.4)):
        K.prim("cube", "bot", wd, None, loc=(x, y, 2.55), scale=(sx, sy, .10), size=2, bevel=.02)
    HI = K.empty("hin", (-.72, 1.2, 2.45))
    K.prim("cube", "bot", wd, HI, loc=(.70, 0, 0), scale=(.70, .70, .04), size=2, bevel=.01)
    K.prim("cube", "ligh", K.pbr("up", (1, .6, .2), .5, emit=(1, .50, .10), es=.9), None, loc=(0, 1.2, 4.6), scale=(1.5, 1.5, .02), size=2)
    K.light("AREA", (0, 1.2, 4.0), 240, (1, .62, .22), 1.2, (0, 1.2, 0)).visible_glossy = False
    b = D.burghi()
    LN = K.empty("lan", (0, 0, 0))
    V.lathe("la", [(.05, .0), (.075, .02), (.075, .05), (.05, .06)], D.BRASS(), LN, n=30)
    K.prim("uv_sphere", "la", D.AMBER(3.), LN, loc=(0, 0, -.05), scale=(.05, .05, .07), segments=24, ring_count=14)
    l = K.light("POINT", (0, -.10, -.08), 40, (1, .62, .22), .06, None, LN)
    l.visible_glossy = False
    BB = W.Dots(30, (1, .86, .55), .6, "bub")

    def anim(t, lt, u):
        tk(t)
        HI.rotation_euler.y = 1.75 * ease(seg(u, .0, .16)) * 1.
        k = ease(seg(u, .12, .38))
        C.act(t, T.amp(t, "B"), look=(.8 * math.sin(lt * 2.4), .5), wide=1., brow=.4, yaw=.35 * math.sin(lt * 1.5), arms=(2.0, 2.7), blink=lt - 1.6)
        b.rotation_euler = (PI, 0, PI + .15 * math.sin(lt * 1.3))
        b.location = (0, 1.2, lerp(4.7, 3.12, k))
        bpy.context.view_layer.update()
        p = b.matrix_world @ Vector((.42, -.35, 1.15))
        LN.location, LN.rotation_euler = p, (0, .1 * math.sin(lt * 3), 0)
        BB.set([(.25 * math.sin(i * 2.3), 1.1 + .2 * math.cos(i * 1.9), 1.75 + 1.1 * ((lt * .5 + i / 30) % 1)) for i in range(30)], .010 * k)
        cam((lerp(-1.0, .7, ease(u)), lerp(-1.9, -1.5, u), lerp(.45, .70, u)), (0, 1.1, lerp(2.0, 1.75, u)), 27, roll=lerp(-.10, .06, u))
        return {}
    return anim


def curtain_stage(k=1.):
    """A den under a stone, like a small theatre: seaweed curtains left and right, shells as footlights."""
    q = random.Random(4)
    m = [R.mat("alg%d" % i, c, .6, sss=.1, coat=.4) for i, c in enumerate(((.09, .20, .030), (.045, .14, .045), (.20, .20, .030)))]
    WE = []
    for i in range(34):
        s = 1 if i % 2 else -1
        x = s * (.62 + q.random() * .75)
        e = K.empty("wee", (x, .15 + q.random() * .9, 0))
        h = q.uniform(1.0, 1.9)
        K.tube("we", [(0, 0, 0), (.04, 0, h * .3), (-.05, .03, h * .65), (.03, 0, h)], .030, m[i % 3], e, [1.2, 1.3, 1., .2])
        WE.append((e, q.random() * 6))
    L.blob(None, (0, 1.35, .55), 1.05, R.mat("sto", (.13, .12, .075), .8, bump=.8, bscale=6, col2=(.20, .15, .07), cscale=2), 77, .75, .3, 4)
    for i in range(7):
        a = lerp(-.95, .95, i / 6)
        Q.shell(None, (.80 * math.sin(a), -.42 + .22 * (1 - math.cos(a)) * 2, .05), .075, D.CREAM(), rot=(-.6, 0, a))
        K.prim("uv_sphere", "ftl", D.AMBER(3.), None, loc=(.80 * math.sin(a), -.36 + .22 * (1 - math.cos(a)) * 2, .07), radius=.022, segments=18, ring_count=12)
    K.light("AREA", (0, -.9, .12), 34 * k, (1, .62, .22), .8, (0, .3, .5)).visible_glossy = False

    def sway(t):
        for e, p in WE:
            e.rotation_euler = (.05 * math.sin(t * 1.1 + p), .10 * math.sin(t * .9 + p), 0)
    return sway


def s_star(S, T):
    """A fat fish in the mud... that sings! A little theatre under a stone: curtains of weed, shells for footlights; in the middle, round, brown, wide mouthed, a fish with two rows of gold buttons, eyes shut, singing with its whole belly."""
    tk = mud(.8)
    sw = curtain_stage()
    F = Singer((0, .28, .20), 1.35, 0)
    ST = K.empty("mst", (.02, -.42, 0))
    M = D.Mic((.36, -.30, .02), .44, .8)

    def anim(t, lt, u):
        tk(t)
        sw(t)
        k = ease(seg(u, .40, .52))
        F.set(t, k, (0, 0), 0, 9, .95 * k)
        F.E.rotation_euler = (-.22 * k, .10 * math.sin(lt * 2.6), .08 * math.sin(lt * 1.7))
        F.E.location.z = .20 + .02 * math.sin(lt * 5.2) * k
        cam((lerp(-1.0, .3, ease(u)), lerp(-2.8, -1.9, ease(u)), lerp(.9, .55, u)), (0, .25, .34), 29, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_shake(S, T):
    """And for whom does this fat one sing all night long? The house cut in half like a doll's house: down in the mud the singer; every wave of its song lifts the floor, the bed, and Burghi in his night cap in the bed, a hand high."""
    K.world((.034, .026, .012), 1)
    H_.gradient((0, 14, -8), (60, 24), [(0, (.018, .022, .010)), (.36, (.045, .060, .022)), (.37, (.40, .19, .025)), (.50, (.20, .16, .035)), (1, (.012, .060, .050))], .9)
    K.terrain("mud", R.mat("mudm", (.17, .095, .035), .9, bump=.6, bscale=5, col2=(.10, .070, .030), cscale=2), (16, 16), 100, lambda x, y: -1.15 + .10 * K.fbm(x, y, 2, 4) + .15 * max(0, y - .6), None)
    n = 60
    WA = K.mesh("wat", [(lerp(-8, 8, i / (n - 1)), y, 0) for y in (-.32, 10) for i in range(n)] + [(lerp(-8, 8, i / (n - 1)), -.32, -1.3) for i in range(n)], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)] + [(2 * n + i, 2 * n + i + 1, i + 1, i) for i in range(n - 1)], K.pbr("wtm", (.10, .30, .15), .05, coat=1., alpha=.30, emit=(.10, .5, .22), es=.05), None)
    WA.visible_shadow = False
    E = K.empty("dol", (0, .5, .15))
    wd, wl = D.WOOD(), R.mat("dow", (.55, .33, .10), .8, bump=.3, bscale=14)
    K.prim("cube", "do", wd, E, loc=(0, 0, 0), scale=(1.5, .75, .09), size=2, bevel=.02)
    K.prim("cube", "do", wl, E, loc=(0, .72, .85), scale=(1.4, .04, .80), size=2)
    for s in (-1, 1):
        K.prim("cube", "do", wl, E, loc=(s * 1.42, .02, .85), scale=(.04, .72, .80), size=2)
        K.prim("cube", "do", R.mat("hbr", (.10, .055, .030), .8, bump=.5, bscale=9), E, loc=(s * .80, 0, 1.98), rot=(0, s * .55, 0), scale=(.98, .82, .035), size=2, bevel=.01)
    BD = K.empty("bed", (-.25, .15, .10), E)
    K.prim("cube", "be", wd, BD, loc=(0, 0, .18), scale=(.72, .34, .07), size=2, bevel=.02)
    K.prim("cube", "be", wd, BD, loc=(-.72, 0, .32), scale=(.035, .36, .32), size=2, bevel=.02)
    K.prim("cube", "be", D.CREAM(), BD, loc=(0, 0, .30), scale=(.70, .32, .07), size=2, bevel=.05)
    K.prim("cube", "be", R.mat("qui", (.07, .24, .11), .9, bump=.6, bscale=30, col2=(.55, .30, .04), cscale=3), BD, loc=(.30, 0, .40), scale=(.44, .36, .06), size=2, bevel=.05)
    LP = K.empty("lmp", (.85, .2, 1.70), E)
    K.tube("lm", [(0, 0, 0), (0, 0, -.35)], .006, D.BLACK(), LP)
    K.prim("uv_sphere", "lm", D.AMBER(3.), LP, loc=(0, 0, -.40), radius=.06, segments=24, ring_count=14)
    l = K.light("POINT", (0, -.15, -.42), 38, (1, .62, .22), .08, None, LP)
    l.visible_glossy = False
    b = D.burghi(False, False)
    H = bpy.data.objects["b_head"]
    V.lathe("cap", [(.33, .0), (.35, .03), (.30, .16), (.16, .34), (.05, .50), (0, .52)], R.mat("ncp", (.62, .36, .05), .9, bump=.7, bscale=40), H, n=50, sy=.9).location = (0, .02, .33)
    K.prim("uv_sphere", "cap", D.CREAM(), H, loc=(.05, .02, .87), radius=.06, segments=24, ring_count=14)
    F = Singer((.35, -.25, -.86), 1.5, .25)
    RG = [K.prim("torus", "rg", K.pbr("rgm%d" % i, (1, .5, .06), .4, emit=(1, .48, .06), es=1.1), None, major_radius=1, minor_radius=.020, major_segments=70) for i in range(5)]
    K.light("AREA", (-2.4, -3.6, 2.4), 210, (1, .76, .42), 1.6, (0, .4, .4)).visible_glossy = False
    K.light("AREA", (2.6, -3.0, .4), 85, (.45, 1, .64), 1.4, (0, .2, -.3)).visible_glossy = False

    def anim(t, lt, u):
        r = 2.1
        j = [max(0, math.sin((lt * r - .30 * i) * 2 * PI)) for i in range(4)]
        E.location.z, E.rotation_euler.y = .15 + .05 * j[0], .018 * math.sin(lt * r * 2 * PI)
        BD.location.z = .10 + .10 * j[1]
        LP.rotation_euler.y = .35 * math.sin(lt * r * PI)
        F.set(t, 1., (0, 0), 0, 9, .95)
        for i, o in enumerate(RG):
            f = (lt * r / 2 + i / 5) % 1
            o.location = (.35, .1, -.75 + .85 * f)
            s = .15 + 1.05 * f
            o.scale = (s, s * .5, 1 - .8 * f)
        C.act(t, T.amp(t, "B"), look=(.2, -.4), wide=.9, brow=-1., tilt=.08 * math.sin(lt * r * 2 * PI), arms=(2.6, 1.2), blink=lt - 1.2)
        b.location = (-.55, .60, .45 + .05 * j[0] + .16 * j[1])
        b.rotation_euler = (0, .35, .25)
        cam((lerp(-1.3, 1.0, ease(u)), lerp(-4.8, -4.3, u), lerp(.8, 1.0, u)), (0, .3, .45), 27, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_bride(S, T):
    """It calls a bride! Over a hill of mud she comes, step by step on her fins, a veil of fine white weed, long lashes; the singer sees her and forgets the next note."""
    tk = mud(.9)
    sw = curtain_stage(.8)
    F = Singer((-.45, .30, .20), 1.15, .9)
    G_ = Singer((1.3, .0, .16), 1.0, -1.0, (.36, .26, .10), True)
    vm = K.pbr("vei", (.86, .82, .62), .8, alpha=.55, sss=.3)
    n = 12
    K.mesh("vei", [((i / (n - 1) - .5) * (.34 + .35 * j / 9), -.18 + .085 * j, .24 - .010 * j * j * .6 + .02 * math.sin(i * 2.2 + j)) for j in range(10) for i in range(n)], [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(9) for i in range(n - 1)], vm, G_.E)
    for i in range(7):
        a = lerp(-1, 1, i / 6)
        K.prim("uv_sphere", "crw", D.AMBER(.9) if i % 2 else D.CREAM(), G_.E, loc=(.15 * a, -.18, .245 - .03 * a * a), radius=.022, segments=18, ring_count=12)
    BB = W.Dots(24, (1, .66, .20), 1.6, "bub")

    def anim(t, lt, u):
        tk(t)
        sw(t)
        k = ease(seg(u, .0, .7))
        st = abs(math.sin(lt * 5))
        G_.E.location = (lerp(1.9, .62, k), lerp(-.25, .10, k), .17 + .035 * st * (k < .99))
        G_.E.rotation_euler = (0, .08 * math.sin(lt * 5) * (k < .99), -1.05)
        G_.set(t, 0, (0, .2), .4, lt - 1.4, .35)
        s = 1 - ease(seg(u, .35, .45))
        F.set(t, s, (.2, .2), 1.4 * (1 - s), 9, .95 * s)
        F.E.location.z = .20 + .05 * ease(seg(u, .45, .5)) * abs(math.sin(lt * 9)) * (1 - seg(u, .6, .7))
        BB.set([(-.10 + .15 * math.sin(i * 2.4), .0 + .1 * math.cos(i), .4 + 1.2 * ((lt * .5 + i / 24) % 1)) for i in range(24)], .010 * (1 - s))
        cam((lerp(-.6, .6, ease(u)), lerp(-2.7, -2.3, u), lerp(.6, .8, u)), (.12, .1, .33), 28, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_pillow(S, T):
    """All this noise in order to get married! In the studio: Burghi has tied two pillows over his headphones with a scarf; he writes something on a card, looks at it and wipes a tear: he would like to go to the wedding."""
    tk = D.studio(seed=5, sign=False)
    b = D.burghi()
    H = bpy.data.objects["b_head"]
    pm = R.mat("pil", (.80, .70, .46), .9, bump=.4, bscale=16, sss=.1)
    for s in (-1, 1):
        o = K.prim("uv_sphere", "pil", pm, H, loc=(s * .50, 0, .22), scale=(.15, .24, .28), segments=40, ring_count=26)
    K.tube("sca", [(.56 * math.cos(a), -.02, .24 + .44 * math.sin(a)) for a in np.linspace(-.35, PI + .35, 40)], .030, R.mat("scr", (.05, .25, .12), .9, bump=.6, bscale=50), H)
    for s in (-1, 1):
        K.prim("uv_sphere", "sca", R.mat("scr", (.05, .25, .12), .9, bump=.6, bscale=50), H, loc=(s * .08, -.02, .71), rot=(0, s * .5, 0), scale=(.09, .03, .05), segments=24, ring_count=14)
    P = D.Phone((.50, -.02, .83), 1., -.4)

    def anim(t, lt, u):
        tk(t, .2, .3)
        P.ring(t, .3)
        s = math.sin(lt * 5)
        bu(T, t, lt, b, -.08, .56, -.10, z=.02, look=(.2, -.1), wide=.4, brow=-.6, tilt=.07 * s, nod=.04, arms=(1.9 + .3 * s, 1.9 - .3 * s), blink=lt - 1.1)
        cam((lerp(.7, -.5, ease(u)), lerp(-2.6, -2.1, u), lerp(1.3, 1.5, u)), (0, .3, 1.2), 28, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_open(S, T):
    """But it is not our friend; our friend is in the open ocean. Ziad opens one of the tall windows: outside, over the black water, the thin gold thread passes by, dips under, comes up again further away."""
    tk = D.studio(seed=5, sign=False, bench=False)
    z = D.ziad((-.45, 1.25, 0), 2.55)
    VO = D.Voice(300)

    def anim(t, lt, u):
        tk(t)
        zi(T, t, z, (.30, -.34, 1.30, -1.5, .3), None, 1., brows=-.1, yaw=lerp(.0, -.85, ease(seg(u, .05, .30))), blink=lt - 1.7)
        a = np.linspace(0, 1, 160)
        c = lerp(-.1, 1.0, u)
        VO.set(np.column_stack([lerp(-9, 11, a), 9 + 5 * a, 1.55 + .75 * np.sin(a * 9 - .5)]), t, .16, .035, lambda q: math.exp(-((q - c) / .22) ** 2), 26, 7)
        cam((lerp(.9, .1, ease(u)), lerp(-1.6, -1.1, u), lerp(1.5, 1.65, u)), (lerp(-.35, .1, u), 2.2, lerp(1.55, 1.70, u)), 27, roll=lerp(.05, -.04, u))
        return {}
    return anim
