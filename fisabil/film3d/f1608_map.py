"""FILM 16, scene 8: a map without an owner.

Lines: 0 Z this is his journey; we draw it from his voice only | 1 B he writes with light on the sea! | 2 Z his voice begins at the end of the summer and disappears in winter | 3 B and where does he walk? | 4 Z between California and the islands of Alaska | 5 B and does he get tired? |
6 Z every day he covers between thirty and seventy kilometres | 7 B and in the whole season? | 8 Z in one season... he covered eleven thousand kilometres! | 9 B that is a quarter of the way round the whole earth! | 10 Z and he calls all along the way | 11 B I do not like this map; it is sad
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
SOURCES = [(0, 8, "Woods Hole 2005")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_table)), dict(t0=w(1) - .3, f=live(s_write)), dict(t0=w(2) - .3, f=live(s_wheel)), dict(t0=w(3) - .3, f=live(s_boots)), dict(t0=w(4) - .3, f=live(s_ends)), dict(t0=w(5) - .3, f=live(s_towel)), dict(t0=w(6) - .3, f=live(s_race)),
            dict(t0=w(7) - .3, f=live(s_flat)), dict(t0=w(8) - .3, f=live(s_count)), dict(t0=w(9) - .3, f=live(s_globe)), dict(t0=w(10) - .3, f=live(s_calls)), dict(t0=w(11) - .3, f=live(s_cheek))]


COAST = [(-165, 54.4), (-161.5, 55), (-158, 56.2), (-154.5, 58), (-152, 59.3), (-149.5, 59.9), (-146.5, 60.7), (-143, 60), (-139.6, 59.6), (-137, 58.4), (-134.5, 56.5), (-131.5, 55), (-130, 54), (-128, 51.6), (-125.6, 50), (-124.6, 48.4), (-124, 46.2), (-124.5, 43), (-124.3, 40.3),
         (-122.6, 37.8), (-121.8, 36.4), (-120.6, 34.5), (-117.3, 32.6), (-115.6, 30), (-114, 28), (-112.2, 25), (-109.6, 23), (-108, 25), (-104, 20), (-92, 20), (-92, 70), (-167, 70), (-166, 68), (-162.5, 66.4), (-168, 65.6), (-161.5, 64.2), (-165.4, 61.6), (-162, 59.4), (-157.8, 58.5), (-160.5, 56), (-163.5, 55)]
AK = .042


def XY(lon, lat):
    return (lon + 140) * .68 * AK, (lat - 45) * AK


class Map:
    """The north-east Pacific as a relief of dark brass and green on a table 2.6 wide: land with a coast line, the Aleutians as beads. trail(k) draws his way up to k 0..1; tip(k) = the place of its end."""

    def __init__(self, z=.86, table=True):
        E = self.E = K.empty("map", (0, .3, z))
        if table:
            K.prim("cylinder", "mpt", D.WOOD(), E, loc=(0, 0, -.06), radius=1.42, depth=.08, vertices=110, bevel=.02)
            K.prim("torus", "mpt", D.BRASS(), E, loc=(0, 0, -.02), major_radius=1.40, minor_radius=.028, major_segments=140)
            K.prim("cylinder", "mpt", D.WOOD(), E, loc=(0, 0, -.48), radius=.12, depth=.76, vertices=40)
        K.prim("cylinder", "mpw", K.pbr("mpw", (.008, .085, .070), .16, coat=1., bump=.25, bscale=26), E, loc=(0, 0, -.022), radius=1.385, depth=.02, vertices=110)
        q = random.Random(4)
        P = []
        for i in range(len(COAST) - 1):
            a, b = Vector(COAST[i]), Vector(COAST[i + 1])
            m = max(1, int((b - a).length / .8)) if i < 26 or i > 31 else 1
            for j in range(m):
                c = a.lerp(b, j / m)
                P.append((c.x + q.uniform(-.25, .25), c.y + q.uniform(-.25, .25)))
        R_ = []
        for p in P:
            x, y = XY(*p)
            r = math.hypot(x, y)
            R_.append((x, y) if r < 1.375 else (x * 1.375 / r, y * 1.375 / r))
        lm = K.pbr("mpl", (.07, .17, .055), .8, bump=1., bscale=16, col2=(.24, .19, .06), cscale=5)
        n = len(R_)
        K.mesh("mpl", [(x, y, 0) for x, y in R_] + [(x, y, -.03) for x, y in R_], [tuple(range(n))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], lm, E, smooth=False).location = (0, 0, .022)
        e_ = next(i for i, p in enumerate(P) if p[0] > -108.5)
        cl = [(x, y, .024) for x, y in R_[:e_] if math.hypot(x, y) < 1.37]
        K.tube("mpc", cl, .0045, D.BRASS(), E)
        for i in range(12):
            x, y = XY(-166.5 - 1.6 * i, 53.8 - .9 * math.sin(i / 11 * PI) - .02 * i)
            if math.hypot(x, y) < 1.36:
                K.prim("uv_sphere", "mpi", lm, E, loc=(x, y, 0), scale=(.018 + .008 * (i % 3), .010, .016), segments=16, ring_count=10)
        for i in range(15):
            a, h = q.uniform(0, 1), q.uniform(.03, .07)
            lon, lat = lerp(-117, -140, a), lerp(37, 61.5, a)
            x, y = XY(lon + q.uniform(0, 4), lat + q.uniform(-1, 1))
            K.prim("cone", "mpm", lm, E, loc=(x, y, .02 + h / 2), radius1=h * .9, radius2=.002, depth=h, vertices=7)
        W_ = [(-127, 33.5), (-131, 36), (-128.5, 38.5), (-134, 40), (-131, 43), (-137, 45), (-133.5, 47.5), (-139, 49.5), (-137, 52), (-143, 53.5), (-147, 51.5), (-151, 53.2), (-156, 51.4), (-160, 52.2), (-157, 49), (-151, 48), (-154, 45), (-147, 44), (-149, 41), (-142, 40.5), (-144, 37), (-138, 36), (-137, 32.5), (-131, 31)]
        S_ = np.array([(*XY(*p), .012) for p in W_])
        d = np.linspace(0, len(S_) - 1, 700)
        T_ = np.column_stack([np.interp(d, range(len(S_)), S_[:, c]) for c in range(3)])
        for _ in range(60):
            T_[1:-1] = (T_[:-2] + 2 * T_[1:-1] + T_[2:]) / 4
        T_[:, 0] += .010 * np.sin(np.linspace(0, 90, 700))
        T_[:, 1] += .010 * np.sin(np.linspace(0, 71, 700) + 1)
        self.T = T_
        self.n = 700
        g = K.pbr("mpg", (.9, .5, .06), .4, emit=(1, .47, .045), es=1.6)
        v = np.zeros((1400, 3))
        self.L = K.mesh("mpg", v.tolist(), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(699)], g, E)
        t = np.gradient(T_, axis=0)
        t /= np.linalg.norm(t, axis=1)[:, None] + 1e-9
        self.N = np.column_stack([-t[:, 1], t[:, 0], 0 * t[:, 0]])
        self.H = K.prim("uv_sphere", "mph", D.AMBER(3.), E, radius=.017, segments=20, ring_count=12)
        self.l = K.light("POINT", (0, 0, .10), 2.2, (1, .56, .14), .02, None, E)
        self.l.visible_glossy = False

    def trail(self, k, w=.0065):
        i = np.minimum(np.arange(self.n), max(1, int(k * (self.n - 1))))
        v = np.zeros((2 * self.n, 3))
        v[0::2], v[1::2] = self.T[i] - self.N[i] * w, self.T[i] + self.N[i] * w
        self.L.data.vertices.foreach_set("co", v.astype(np.float32).ravel())
        self.L.data.update()
        p = self.T[i[-1]]
        self.H.location = p + (0, 0, .01)
        self.l.location = p + (0, 0, .10)

    def tip(self, k):
        return self.E.matrix_world @ Vector(self.T[max(1, int(k * (self.n - 1)))])


def dark():
    """The studio at night with the lamps turned down round the map."""
    tk = D.studio(seed=9, sign=False, bench=False)
    for o in bpy.data.objects:
        if o.type == "LIGHT" and o.data.type in ("AREA", "POINT"):
            o.data.energy *= .38
    K.light("SPOT", (0, .1, 3.0), 190, (1, .80, .48), .15, (0, .3, .86)).visible_glossy = False
    return tk


def big():
    """Night round the map: nobody but the map and the stars."""
    D.nightsky()
    K.light("AREA", (-4, -3, 7), 900, (1, .78, .44), 2.5, (0, 1.5, 0)).visible_glossy = False
    K.light("AREA", (5, 4, 5), 520, (.42, 1, .70), 3, (0, 1.5, 0)).visible_glossy = False
    return lambda t: None


def s_table(S, T):
    """This is his journey; we draw it from his voice only. A dark round table with a brass coast; Ziad's hand holds nothing; a point of light runs over the water by itself and leaves a line, loops, corners, goes on."""
    tk = dark()
    M = Map()
    z = D.ziad((-.55, 1.62, 0), .35)

    def anim(t, lt, u):
        tk(t)
        k = lerp(.03, .40, u)
        M.trail(k)
        bpy.context.view_layer.update()
        p = z.matrix_world.inverted() @ (M.tip(k) + Vector((-.05, .16, .10)))
        zi(T, t, z, None, (p.x * .8, max(-.62, p.y), p.z, -1.3, .4), 1., brows=.2, lean=.10, pitch=.34, blink=lt - 1.4)
        cam((lerp(1.2, .15, ease(u)), lerp(-1.6, -1.05, u), lerp(2.35, 1.95, u)), (lerp(-.05, .05, u), .55, .98), 27, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_write(S, T):
    """He writes with light on the sea! From the air: the black sea at night; under its skin a dark long shadow, and behind it a line of gold like handwriting; Burghi hangs over it from a small balloon, upside down, to read."""
    D.nightsky()
    SE = D.Sea(.30, x=70, y1=70)
    VO = D.Voice(420)
    H = D.Whale(.50, D.BLUE, 1, (0, 0, -.35), 0, False)
    b = D.burghi()
    BL = K.empty("bal", (0, 0, 0))
    V.lathe("ba", [(0, 2.1), (.45, 2.0), (.80, 1.62), (.85, 1.25), (.62, .78), (.22, .40), (.20, .34)], R.mat("baf", (.62, .33, .04), .6, bump=.2, bscale=10, col2=(.06, .28, .13), cscale=1.2), BL, n=70)
    for s in (-1, 1):
        for y in (-1, 1):
            K.tube("ba", [(s * .16, y * .16, .36), (s * .24, y * .20, -.15)], .009, D.LEATH(), BL)
    D.key(2.4, (0, 1, 3.0))
    s_ = np.linspace(0, 1, 260)

    def P(s):
        return np.column_stack([6.5 - s * 11, 6.0 + 1.6 * np.sin(s * 9) + .9 * np.sin(s * 21 + 1), 0 * s])

    def anim(t, lt, u):
        SE.tick(t)
        k = lerp(.22, .92, u)
        p = P(s_ * k)
        p[:, 2] = [SE.h(x, y, t) + .05 for x, y in p[:, :2]]
        VO.set(p, t, .02, .050, 1., 3, 2)
        q = P(np.array([k + .10, k + .16]))
        d = q[1] - q[0]
        H.E.location = (q[0][0], q[0][1], -.30)
        H.E.rotation_euler = (0, 0, math.atan2(d[1], d[0]) + PI)
        H.bend(lt * 3, .4)
        C.act(t, T.amp(t, "B"), look=(-.2, .6), wide=1., brow=.8, tilt=.05 * math.sin(lt * 3), arms=(2.6, 2.4), blink=lt - 1.)
        x = lerp(2.4, -.8, u)
        z = 3.95 + .08 * math.sin(lt * 1.5)
        b.rotation_euler, b.location = (PI, 0, PI + .3 * math.sin(lt)), (x, 1.9, z)
        BL.location = (x, 1.9, z + .22)
        cam((lerp(3.8, 1.2, ease(u)), lerp(-3.4, -3.0, u), lerp(4.4, 5.4, u)), (lerp(1.0, -.6, u), 3.6, lerp(2.5, 2.2, u)), 22, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_wheel(S, T):
    """His voice begins at the end of the summer and disappears in winter. A great brass wheel turns, on it four small landscapes with one tree each; at the orange tree the gold thread wakes up, it runs past the bare one and goes out in the snow."""
    tk = D.studio(seed=9, sign=False, bench=False)
    WH = K.empty("sea", (0, .7, .82))
    K.prim("cylinder", "se", D.BRASS(), WH, radius=1.12, depth=.10, vertices=120, bevel=.02)
    K.prim("cylinder", "se", D.WOOD(), None, loc=(0, .7, .38), radius=.14, depth=.78, vertices=40)
    gr = [R.mat("sg%d" % i, c, .95, bump=.6, bscale=18) for i, c in enumerate(((.08, .26, .04), (.34, .17, .03), (.70, .74, .58), (.18, .32, .05)))]
    lf = [R.mat("sl%d" % i, c, .85, bump=.6, bscale=9) for i, c in enumerate(((.04, .24, .04), (.60, .20, .020), (.74, .78, .62), (.30, .42, .06)))]
    for i in range(4):
        a0 = i * PI / 2
        v = [(0, 0, .055)] + [(1.04 * math.cos(a0 + PI / 2 * j / 20), 1.04 * math.sin(a0 + PI / 2 * j / 20), .055) for j in range(21)]
        v += [(x * .98, y * .98, .085) for x, y, _ in v]
        K.mesh("sg", v, [(22, 23 + j, 24 + j) for j in range(20)] + [(1 + j, 2 + j, 24 + j, 23 + j) for j in range(20)] + [(0, 1, 23, 22), (21, 0, 22, 43)], gr[i], WH)
        a = a0 + PI / 4
        TR = K.empty("tr", (.60 * math.cos(a), .60 * math.sin(a), .08), WH)
        K.tube("tr", [(0, 0, 0), (.01, 0, .22), (0, 0, .44)], .028, D.WOOD(), TR)
        for k in range(5):
            b = k * 1.26
            K.tube("tr", [(0, 0, .26 + .03 * k), (.14 * math.cos(b), .14 * math.sin(b), .44 + .02 * k)], .011, D.WOOD(), TR)
            if i != 2:
                L.blob(TR, (.12 * math.cos(b), .12 * math.sin(b), .50 + .03 * (k % 2)), .13, lf[i], k + 7 * i, .8, .4, 3)
            else:
                K.prim("uv_sphere", "tr", lf[2], TR, loc=(.13 * math.cos(b), .13 * math.sin(b), .455 + .02 * k), scale=(.05, .05, .022), segments=20, ring_count=12)
        K.prim("uv_sphere", "sh", gr[i], WH, loc=(.82 * math.cos(a + .35), .82 * math.sin(a + .35), .05), scale=(.20, .16, .10), segments=30, ring_count=16)
    q = np.random.default_rng(3)
    A = q.random((120, 3))
    SN = W.Dots(120, (.95, 1, .85), .5, "sno", WH)
    VO = D.Voice(200)
    a = np.linspace(0, 1, 120)
    z = D.ziad((-1.15, 1.55, 0), .75)

    def anim(t, lt, u):
        tk(t)
        r = lerp(-PI / 2 + .9, -PI * 1.5 + .55, u)
        WH.rotation_euler.z = r + PI * 0
        ph = 2 * PI * A[:, 0] * .25 + PI
        f = (lt * .4 + A[:, 2]) % 1
        rr = .15 + .85 * np.sqrt(A[:, 1])
        SN.set(np.column_stack([rr * np.cos(ph), rr * np.sin(ph), 1.0 - .92 * f]), .007)
        k = ease(seg(u, .14, .26)) * (1 - ease(seg(u, .72, .88)))
        an = lerp(-2.6, -.45, 0) + a * 2.2
        VO.set(np.column_stack([1.22 * np.cos(an), .7 + 1.22 * np.sin(an), 1.02 + .03 * np.sin(a * 9 + lt)]), t, .05, .015, lambda s: k * (1 if s < seg(u, .14, .45) * 1.1 else 0), 18, 8)
        zi(T, t, z, None, (.55, -.42, 1.02 + .03 * math.sin(lt * 2), -1.4, .4), 1., brows=.2, lean=.06, pitch=.28, yaw=.15, blink=lt - 2.)
        cam((lerp(.9, -.4, ease(u)), lerp(-2.1, -1.8, u), lerp(1.55, 1.9, u)), (0, .62, 1.05), 27, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_boots(S, T):
    """And where does he walk? Burghi, small as a chess piece, stands with a suitcase and a compass on the map itself, in the middle of the brass sea, and turns on the spot; the gold line ends under his wheel."""
    tk = big()
    M = Map()
    M.E.scale = (4.2,) * 3
    M.E.location = (0, 1.0, .0)
    b = D.burghi()
    SC = K.empty("sui", (0, 0, 0))
    K.prim("cube", "su", D.LEATH(), SC, loc=(0, 0, -.22), scale=(.20, .07, .14), size=2, bevel=.03)
    for x in (-.10, .10):
        K.prim("cube", "su", D.BRASS(), SC, loc=(x, 0, -.22), scale=(.014, .074, .143), size=2, bevel=.005)
    K.tube("su", [(-.06, 0, -.07), (-.04, 0, 0), (.04, 0, 0), (.06, 0, -.07)], .014, D.LEATH(), SC)
    CO = K.empty("com", (0, 0, 0))
    K.prim("cylinder", "co", D.BRASS(), CO, radius=.10, depth=.03, vertices=50, bevel=.008)
    K.prim("cylinder", "co", D.CREAM(), CO, loc=(0, 0, .016), radius=.085, depth=.004, vertices=50)
    NE = K.empty("ne", (0, 0, .022), CO)
    K.mesh("co", [(0, .075, 0), (.014, 0, 0), (-.014, 0, 0)], [(0, 1, 2)], D.REDB(), NE)
    K.mesh("co", [(0, -.075, 0), (.014, 0, 0), (-.014, 0, 0)], [(0, 2, 1)], D.BLACK(), NE)
    D.key(1.0, (0, .2, .9))

    def anim(t, lt, u):
        tk(t)
        k = lerp(.40, .47, u)
        M.trail(k, .0045)
        bpy.context.view_layer.update()
        p = M.tip(k)
        bu(T, t, lt, b, p.x + .1, p.y - .25, lerp(-.9, .9, ease(u)), z=.10, look=(.5 * math.sin(lt * 2.3), -.2), wide=.5, brow=.4, tilt=.05 * math.sin(lt * 3), arms=(.8, 1.6), blink=lt - .9)
        R.hold(b, SC, -1, (0, 0, -.02), (0, .1 * math.sin(lt * 4), 0))
        R.hold(b, CO, 1, (0, 0, .06), (.35, 0, 0))
        NE.rotation_euler.z = lt * 4 + math.sin(lt * 7)
        cam((p.x + lerp(-1.2, .9, ease(u)), p.y - lerp(3.0, 2.6, u), lerp(1.7, 1.25, u)), (p.x + .1, p.y, .82), 27, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_ends(S, T):
    """Between California and the islands of Alaska. The camera flies low over the map from a warm gold coast with small palm trees up to a string of islands, where a tiny volcano smokes in the cold; the line of light lies under us all the way."""
    tk = big()
    M = Map()
    M.E.scale = (4.2,) * 3
    M.E.location = (0, 1.0, .0)
    q = random.Random(3)
    pm = R.mat("plm", (.06, .28, .05), .7)
    for i in range(9):
        lat = 33 + .9 * i
        x, y = XY(np.interp(lat, (32, 34.5, 36.4, 37.8, 41), (-116.6, -119.6, -121.2, -121.9, -123.4)), lat)
        E = K.empty("pal", (x * 4.2, 1 + y * 4.2, .10))
        E.scale = (q.uniform(.75, 1.1),) * 3
        K.tube("pa", [(0, 0, 0), (.02, 0, .16), (.05, 0, .32)], .016, D.WOOD(), E)
        for k in range(7):
            a = k * .9
            K.tube("pa", [(.05, 0, .32), (.05 + .09 * math.cos(a), .09 * math.sin(a), .36), (.05 + .17 * math.cos(a), .17 * math.sin(a), .29)], .012, pm, E, [.8, 1.2, .2])
    x, y = XY(-168.0, 53.6)
    VC = K.empty("vol", (x * 4.2, 1 + y * 4.2, .02))
    V.lathe("vo", [(.30, 0), (.18, .10), (.08, .30), (.055, .30), (.03, .26), (0, .26)], R.mat("vlc", (.12, .10, .06), .9, bump=.8, bscale=14), VC, n=50)
    V.lathe("vo", [(.125, .195), (.082, .305), (.055, .305)], R.mat("vls", (.78, .82, .66), .8), VC, n=50)
    K.prim("uv_sphere", "vo", D.AMBER(3.), VC, loc=(0, 0, .27), scale=(.045, .045, .02), segments=20, ring_count=12)
    sm = K.pbr("vsm", (.60, .56, .40), 1., alpha=.40, sss=.3)
    PF = [L.blob(VC, (0, 0, 0), .07, sm, i, .8, .3, 3) for i in range(8)]
    x2, y2 = XY(-124.5, 34.5)

    def anim(t, lt, u):
        tk(t)
        M.trail(.62, .0045)
        for i, o in enumerate(PF):
            f = (lt * .30 + i / 8) % 1
            o.location = (.20 * f ** 1.3, 0, .32 + .75 * f)
            o.scale = (.5 + 2.0 * f,) * 3
        k = ease(seg(u, .06, .94))
        a, b = Vector((x2 * 4.2, 1 + y2 * 4.2, .15)), VC.location + Vector((.2, 0, .25))
        g = a.lerp(b, k) + Vector((0, 0, .1 + .3 * math.sin(PI * k)))
        cam((g.x + lerp(-1.6, 1.7, k), g.y - lerp(1.5, 2.3, k), g.z + lerp(.75, .95, k) + .5 * math.sin(PI * k)), (g.x, g.y, g.z), 25, roll=lerp(-.12, .08, u))
        return {}
    return anim


def s_towel(S, T):
    """And does he get tired? Under water, beside the eye of the whale, Burghi like a boxer's second: a towel over his arm, he fans with it, pats the forehead of the giant; the eye goes slowly to him."""
    tk = D.deep(1.05, "jade", 200, ((-6, 6), (-3, 8), (-3, 4)))
    H = D.Whale(1., D.FIN, 1, (3.9, 2.6, .1), 0)
    b = D.burghi()
    D.key(3.0, (0, 1.5, .6))
    n, m = 14, 18
    TW = K.mesh("twl", [(0, 0, 0)] * (n * m), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], R.mat("twm", (.80, .72, .48), 1., bump=.7, bscale=50, col2=(.10, .34, .16), cscale=.9), None)
    TW.modifiers.new("t", "SOLIDIFY").thickness = .02
    I_, J_ = np.meshgrid(np.linspace(-.5, .5, n), np.linspace(0, 1, m))

    def anim(t, lt, u):
        tk(t)
        H.bend(lt * 1.3, .10)
        H.E.location.z = .1 + .06 * math.sin(lt)
        H.look(-.7 * ease(seg(u, .3, .6)), .2, lerp(.45, .05, seg(u, .3, .6)))
        s = math.sin(lt * 9)
        bu(T, t, lt, b, -1.25, .75, .85, z=-.55 + .06 * math.sin(lt * 2), look=(.5, .3), wide=.6, brow=-.2, tilt=.07 * s, arms=(1.5, 1.6 + .5 * s), blink=lt - .8)
        bpy.context.view_layer.update()
        p = b.matrix_world @ Vector((.62, -.35, 1.08 + .10 * s))
        w = .8 * s
        X = p.x + .05 + J_ * .62 * math.cos(w * .6)
        Y = p.y + .25 * J_ + I_ * .10
        Z = p.z + I_ * .42 + .20 * J_ * np.sin(lt * 9 - 2.4 * J_) + .04 * np.sin(J_ * 8 + I_ * 4 + lt * 6)
        TW.data.vertices.foreach_set("co", np.column_stack([X.ravel(), Y.ravel(), Z.ravel()]).astype(np.float32).ravel())
        TW.data.update()
        cam((lerp(-1.9, .1, ease(u)), lerp(-3.1, -2.6, u), lerp(.8, .5, u)), (-.55, 1.2, .35), 28, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_race(S, T):
    """Every day he covers between thirty and seventy kilometres. On the sea floor runs a road with a white line and milestones; above it, calm, the whale; below Burghi at full speed on his wheel, tongue of a tie flying, dust behind him, falls back further and further."""
    tk = D.deep(1.15, "green", 260, ((-10, 10), (-3, 16), (0, 8)), 100)
    K.terrain("rdt", R.mat("bed", (.20, .20, .10), .95, bump=.5, bscale=3, col2=(.10, .14, .07), cscale=.6), (80, 40), 150, lambda x, y: -.05 + .5 * K.fbm(x * .2, y * .2, 3, 4) * min(1, abs(y) * .3), None)
    K.prim("cube", "rd", R.mat("roa", (.060, .070, .050), .9, bump=.3, bscale=20), None, loc=(0, 0, .0), scale=(40, .75, .03), size=2)
    dm, ms = [], []
    for i in range(24):
        dm.append(K.prim("cube", "rd", D.CREAM(), None, loc=(0, 0, .034), scale=(.34, .035, .004), size=2))
    for i in range(6):
        e = K.empty("mil", (0, 1.15, 0))
        K.prim("cylinder", "ml", D.CREAM(), e, loc=(0, 0, .16), radius=.17, depth=.40, vertices=40, bevel=.05)
        K.prim("cylinder", "ml", D.REDB(), e, loc=(0, 0, .34), radius=.173, depth=.10, vertices=40)
        ms.append(e)
    H = D.Whale(.80, D.BLUE, 1, (0, 5.4, 3.6), 0)
    b = D.burghi()
    K.light("AREA", (-5, -5, 7), 1300, (1, .82, .48), 3, (0, 2, 1.5)).visible_glossy = False
    K.light("AREA", (6, -2, 6), 900, (.42, 1, .70), 3, (0, 3, 1.5)).visible_glossy = False
    DU = W.Dots(140, (.60, .56, .34), .06, "dus")
    A = np.random.default_rng(3).random((140, 4))

    def anim(t, lt, u):
        tk(t)
        v = 3.4
        for i, o in enumerate(dm):
            o.location.x = (i * 1.3 + lt * v) % 31.2 - 15.6
        for i, e in enumerate(ms):
            e.location.x = (i * 5.2 + lt * v) % 31.2 - 15.6
        H.E.location = (lerp(1.8, -.6, u), 5.4, 3.5 + .15 * math.sin(lt))
        H.bend(lt * 2.0, .5)
        H.look(0, -.5)
        x = lerp(-.6, 1.6, ease(u))
        s = math.sin(lt * 15)
        bu(T, t, lt, b, x, 0, -1.15, z=.05 + .03 * abs(s), look=(.2, .6), wide=.7, brow=-.5, tilt=.08 * s, nod=.10, arms=(1.4 + .5 * s, 1.4 - .5 * s), blink=lt - 1.)
        f = (lt * 1.5 + A[:, 0]) % 1
        DU.set(np.column_stack([x + .3 + 2.6 * f, .3 * (A[:, 1] - .5) * (1 + 2 * f), .05 + .5 * f * A[:, 2]]), (.012 + .05 * f) * (1 - f))
        cam((lerp(-2.6, .6, ease(u)), lerp(-4.8, -4.4, u), lerp(.8, 1.8, u)), (.2, 2, lerp(1.6, 1.9, u)), 23, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_flat(S, T):
    """And in the whole season? Burghi lies flat on the road under water, his wheel still turning in the air; one claw comes up with the question; a starfish walks over him."""
    tk = D.deep(1.05, "green", 220, ((-6, 6), (-3, 12), (0, 6)))
    K.terrain("rdt", R.mat("bed", (.20, .20, .10), .95, bump=.5, bscale=3, col2=(.10, .14, .07), cscale=.6), (60, 40), 130, lambda x, y: -.05 + .5 * K.fbm(x * .2, y * .2, 3, 4) * min(1, abs(y) * .3), None)
    K.prim("cube", "rd", R.mat("roa", (.060, .070, .050), .9, bump=.3, bscale=20), None, loc=(0, 0, .0), scale=(40, .95, .03), size=2)
    for i in range(12):
        K.prim("cube", "rd", D.CREAM(), None, loc=(-7 + 1.3 * i, 0, .034), scale=(.34, .035, .004), size=2)
    b = D.burghi()
    w = bpy.data.objects.get("b_wheel")
    st = R.mat("stf", (.56, .22, .025), .7, bump=.8, bscale=22)
    SF = K.empty("sta", (0, 0, 0))
    for i in range(5):
        a = i * 2 * PI / 5
        K.tube("st", [(0, 0, 0), (.10 * math.cos(a), .10 * math.sin(a), 0), (.20 * math.cos(a), .20 * math.sin(a), -.03)], .042, st, SF, [1.2, 1., .35])
    D.key(2.6, (0, 0, .4))

    def anim(t, lt, u):
        tk(t)
        k = ease(seg(u, .15, .35))
        C.act(t, T.amp(t, "B"), look=(-.2, .5), wide=.2, brow=-.6, tilt=.05 * math.sin(lt * 2), arms=(.4, .4 + 1.9 * k), blink=lt - .4)
        b.rotation_euler, b.location = (-1.45, 0, 1.05), (.55, -.05, .24)
        if w:
            w.rotation_euler.x = 14 * (1 - math.exp(-lt * .9))
        bpy.context.view_layer.update()
        p = b.matrix_world @ Vector((0, -.40, lerp(.35, .95, u)))
        SF.location, SF.rotation_euler = p + Vector((0, 0, .02)), (.1 * math.sin(lt * 6), 0, lt * .6)
        cam((lerp(-1.7, .4, ease(u)), lerp(-2.7, -2.3, u), lerp(.7, 1.6, u)), (-.10, .1, .45), 28, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_count(S, T):
    """In one season... he covered eleven thousand kilometres! On the map the line of light runs and runs; in front a counter of brass with five wheels rattles, too fast to read; it stops with a jump: 11000."""
    tk = dark()
    M = Map()
    CT = K.empty("cnt", (0, -.80, 1.10))
    CT.rotation_euler.x = -.25
    K.prim("cube", "ct", D.BRASS(), CT, loc=(0, .10, 0), scale=(.74, .12, .22), size=2, bevel=.04)
    K.prim("cube", "ct", D.BLACK(), CT, loc=(0, -.03, 0), scale=(.66, .01, .155), size=2, bevel=.005)
    DG = []
    cm = D.CREAM()
    for i in range(5):
        e = K.empty("dg", ((i - 2) * .255, .13, 0), CT)
        K.prim("cylinder", "ct", cm, e, rot=(0, PI / 2, 0), radius=.205, depth=.225, vertices=80)
        for d in range(10):
            cu = bpy.data.curves.new("dgt", "FONT")
            cu.body, cu.size, cu.extrude, cu.align_x, cu.align_y = str(d), .19, .003, "CENTER", "CENTER"
            cu.materials.append(D.BLACK())
            o = bpy.data.objects.new("dgt", cu)
            bpy.context.scene.collection.objects.link(o)
            a = d * 2 * PI / 10
            o.parent, o.location, o.rotation_euler = e, (0, -.207 * math.cos(a), .207 * math.sin(a)), (PI / 2 - a, 0, 0)
        DG.append(e)
    K.light("AREA", (.4, -2.4, 2.0), 16, (1, .84, .54), .5, (0, -.8, 1.1)).visible_glossy = False

    def anim(t, lt, u):
        tk(t)
        k = ease(seg(u, .0, .66))
        M.trail(max(.03, k))
        n = 11000 * k
        for i, e in enumerate(DG):
            q = 10 ** (4 - i)
            v = n / q if i == 4 else math.floor(n / q) + max(0, (n / q % 1) - .9) * 10
            if k >= 1:
                v = (1, 1, 0, 0, 0)[i]
            e.rotation_euler.x = v % 10 * 2 * PI / 10
        j = seg(u, .66, .72)
        CT.location.z = 1.10 + .05 * math.sin(PI * j) + .004 * math.sin(lt * 70) * (k < 1)
        CT.scale = (1 + .08 * math.sin(PI * j),) * 3
        cam((lerp(-.9, .25, ease(u)), lerp(-2.6, -2.15, u), lerp(2.2, 1.65, u)), (0, lerp(.0, -.4, u), lerp(.98, 1.07, u)), 27, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_globe(S, T):
    """That is a quarter of the way round the whole earth! Burghi runs with a tape of gold over a globe as big as a house, from the north down to the belly of the ball: exactly a quarter; there the tape ends and he hangs on it."""
    D.nightsky()
    G_ = K.empty("glo", (0, 3.4, 0))
    K.prim("uv_sphere", "gl", K.pbr("glw", (.012, .13, .095), .14, coat=1., bump=.3, bscale=2), G_, radius=2., segments=120, ring_count=80)
    lm = K.pbr("gll", (.10, .22, .06), .8, bump=1., bscale=5, col2=(.30, .22, .07), cscale=2)
    from mathutils import noise as NO
    na, nb, V_ = 260, 150, []
    for j in range(nb):
        for i in range(na):
            a, p = 2 * PI * i / na, PI * (j + .5) / nb
            d = Vector((math.sin(p) * math.cos(a), math.sin(p) * math.sin(a), math.cos(p)))
            f = NO.fractal(d * 1.25 + Vector((3.1, 1.7, 5.2)), 1., 2.1, 5)
            V_.append(d * (1.955 + .085 * ease(seg(f, .10, .20)) + .05 * max(0, f - .25)))
    K.mesh("gll", V_, [(j * na + i, (j + 1) * na + i, (j + 1) * na + (i + 1) % na, j * na + (i + 1) % na) for j in range(nb - 1) for i in range(na)], lm, G_)
    for a in range(4):
        K.prim("torus", "gl", D.BRASS(), G_, rot=(PI / 2, 0, a * PI / 4), major_radius=2.03, minor_radius=.005, major_segments=140)
    K.prim("torus", "gl", D.BRASS(), G_, major_radius=2.04, minor_radius=.012, major_segments=140)
    n = 80
    g = K.pbr("tpe", (.9, .5, .06), .4, emit=(1, .47, .045), es=1.1)
    TP = K.mesh("tpe", [(0, 0, 0)] * (2 * n), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], g, None)
    b = D.burghi()
    D.key(4.0, (0, 2.5, .5))

    def pt(a, r):
        return Vector((r * math.sin(a), 3.4 - r * .52 * math.sin(a) - r * .30 * math.cos(a), r * .86 * math.cos(a)))

    def anim(t, lt, u):
        k = ease(seg(u, .05, .72))
        th = PI / 2 * k
        v = []
        for i in range(n):
            a = th * i / (n - 1)
            c = Vector((0, 3.4, 0))
            d = (pt(a, 1.) - c).normalized()
            w = d.cross((pt(a + .01, 1.) - c).normalized()).normalized() * .055
            v += [c + d * 2.10 - w, c + d * 2.10 + w]
        TP.data.vertices.foreach_set("co", np.array([tuple(x) for x in v], np.float32).ravel())
        TP.data.update()
        c = Vector((0, 3.4, 0))
        d = (pt(th, 1.) - c).normalized()
        s = math.sin(lt * 16) * (k < 1)
        bu(T, t, lt, b, 0, 0, 0, look=(.3, -.3), wide=.8, brow=.8, tilt=.08 * s, arms=(1.6 + .4 * s, 1.6 - .4 * s), blink=lt - 1.3)
        b.scale = (.95,) * 3
        f = (Vector((0, -1, .15)) - d * Vector((0, -1, .15)).dot(d)).normalized()
        x = f.cross(-d).normalized() * -1
        x = (-f).cross(d).normalized()
        b.rotation_euler = Matrix((x, -f, d)).transposed().to_euler()
        b.location = c + d * 2.10
        G_.rotation_euler.z = .1 * lt
        cam((lerp(-1.4, 1.5, ease(u)), lerp(-4.6, -4.2, u), lerp(1.9, .9, u)), (lerp(0, .4, u), 3.0, lerp(.75, .30, u)), 27, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_calls(S, T):
    """And he calls all along the way. The whale from the front, alone in water as dark as a night without a moon; from him go out great rings of gold, one after the other, wider and thinner, over us, past us; none of them comes back."""
    tk = D.deep(.55, "green", 260, ((-9, 9), (-6, 16), (-5, 6)))
    H = D.Whale(.8, D.MIXED, 1, (0, 9, 0), PI / 2 + .35)
    K.light("AREA", (-3, 1, 6), 520, (.62, 1, .74), 2.4, (0, 6, 0)).visible_glossy = False
    K.light("AREA", (4, 1, -2), 160, (1, .66, .26), 2, (0, 6, 0)).visible_glossy = False
    RG = [K.prim("torus", "rg", K.pbr("rc%d" % i, (1, .48, .05), .4, emit=(1, .46, .05), es=1.), None, rot=(PI / 2, 0, 0), major_radius=1, minor_radius=.007, major_segments=140) for i in range(7)]
    es = [r.data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"] for r in RG]

    def anim(t, lt, u):
        tk(t)
        H.bend(lt * 1.3, .5)
        H.look(0, 0, .25)
        H.E.location = (.3 * math.sin(lt * .6), 9 - .5 * lt, .1 * math.sin(lt))
        y0 = H.E.location.y - 4.4
        for i, r in enumerate(RG):
            f = (lt * .30 + i / 7) % 1
            r.location = (H.E.location.x + 1.4, y0 + 1.0 - 7.5 * f, -.1)
            s = .15 + 5.2 * f ** 1.2
            r.scale = (s, s, 1)
            es[i].default_value = 1.7 * (1 - f) ** 1.4
        cam((lerp(-2.4, .9, ease(u)), lerp(-1.6, -3.6, ease(u)), lerp(-.7, .9, u)), (lerp(.6, .9, u), 6, 0), 25, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_cheek(S, T):
    """I do not like this map; it is sad. Burghi has laid his head on the table beside the line of light; the point of light stops at his face and pulses; one drop falls from his eye into the brass sea and makes rings."""
    tk = dark()
    M = Map()
    b = D.burghi()
    DR = K.prim("uv_sphere", "dro", K.pbr("drp", (.6, 1, .8), .02, coat=1., alpha=.5), None, radius=.022, segments=24, ring_count=16)
    RG = [K.prim("torus", "rg", K.pbr("rw", (.5, .8, .5), .2, emit=(.6, 1, .6), es=.25), None, major_radius=1, minor_radius=.02, major_segments=80) for _ in range(2)]

    def anim(t, lt, u):
        tk(t)
        M.trail(.80 + .0 * u)
        M.H.scale = (1 + .5 * max(0, math.sin(lt * 4)),) * 3
        M.l.data.energy = 2.4 + 3 * max(0, math.sin(lt * 4))
        bpy.context.view_layer.update()
        p = M.tip(.80)
        C.act(t, T.amp(t, "B"), look=(-.6, -.7), wide=0, brow=-1.1, tilt=0, arms=(.9, .9), blink=lt - 1.)
        b.rotation_euler = (-.10, -1.12 - .02 * math.sin(lt * 1.5), .15)
        b.location = (p.x + 1.62, p.y + .30, .74)
        f = seg(u, .50, .62)
        q = p + Vector((.14, -.10, 0))
        DR.location = q + Vector((0, 0, .30 - .30 * f * f))
        DR.scale = (1e-3 if f in (0, 1) else 1,) * 3
        for i, r in enumerate(RG):
            g = seg(u, .62 + .06 * i, .90 + .06 * i)
            r.location = q + Vector((0, 0, .006))
            r.scale = (.02 + .16 * g, .02 + .16 * g, .15 * (1 - g)) if 0 < g < 1 else (1e-4,) * 3
        cam((p.x + lerp(-.9, -.2, ease(u)), p.y - lerp(1.7, 1.3, u), lerp(1.75, 1.32, u)), (p.x + .28, p.y + .05, 1.0), 28, roll=lerp(-.05, .05, u))
        return {}
    return anim
