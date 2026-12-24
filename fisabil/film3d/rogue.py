"""The kit of film 31 «ليلة الكذابين»: a liars' contest in a harbour cafe on stilts, the Golden Fish, a sea that can grow a wall of water, a lighthouse, a steel platform with a laser that cannot lie,
white ships, a radar moon, a round pool, a lonely buoy, a paper theatre.

Look: amber lanterns, rust and cream sailcloth, brass, deep teal water. Everything faces -y; a figure's (0, 0, 0) is the floor under it."""
import math
import random

try:
    import bpy
    import bronze as Z
    import cola as CO
    import godwit as P
    import kit as K
    import lost as O
    import nerves as W
    import numpy as np
    import oklo as OK
    import taiga as A
    import villa as V
    from bronze import AMB, CREAM, ES, NAVY, SKYL, TERRA, WD, folk, mat                            # noqa: F401
    from club import bu, zi                                         # noqa: F401
    A.SKY.update({
        "har31": ((.030, .046, .060), [(0, (.004, .016, .024)), (.27, (.42, .17, .030)), (.31, (.20, .13, .060)), (.40, (.020, .070, .095)), (.6, (.008, .032, .055)), (1, (.003, .012, .026))], (-5, -6, 9), .7, (.80, .88, 1)),
        "sto31": ((.070, .092, .090), [(0, (.02, .05, .055)), (.28, (.36, .42, .34)), (.34, (.20, .27, .25)), (.50, (.085, .125, .125)), (1, (.030, .050, .055))], (-6, 4, 8), 1.5, (.86, 1, .92)),
        "daw31": ((.110, .092, .066), [(0, (.10, .08, .05)), (.28, (1., .62, .20)), (.36, (.96, .74, .42)), (.52, (.40, .56, .56)), (.75, (.10, .30, .40)), (1, (.03, .14, .24))], (-7, 5, 4), 2.6, (1, .78, .46)),
        "day31": ((.110, .135, .140), [(0, (.05, .12, .16)), (.28, (.80, .82, .68)), (.36, (.46, .68, .70)), (.6, (.10, .33, .46)), (1, (.02, .12, .24))], (-6, -5, 8), 2.8, (1, .90, .70)),
        "spc31": ((.010, .014, .020), [(0, (.001, .002, .005)), (1, (.001, .002, .005))], (-7, -3, 6), 2.4, (1, .92, .78))})
except ImportError:                                                 # finish.py reads scene files outside Blender
    pass
PI = math.pi
seg, ease, lerp = (lambda t, a, b: max(0., min(1., (t - a) / (b - a) if b != a else float(t >= a)))), (lambda u: u * u * (3 - 2 * u)), (lambda a, b, u: a + (b - a) * u)
RL, RR = (.30, -.20, .95, -.2, .6), (-.30, -.20, .95, -.2, .6)      # Ziad's hands at rest


# ---------------------------------------------------------------- small helpers
def l3(a, b, u):
    return tuple(lerp(p, q, u) for p, q in zip(a, b))


def dolly(u, a, b, c, d, f=21, r=(.04, -.04), f2=None):
    """The camera goes from a to b while it looks from c to d."""
    from m001_knock import cam
    k = ease(u)
    cam(l3(a, b, k), l3(c, d, k), lerp(f, f2 or f, k), roll=lerp(r[0], r[1], u))


def box(m, par=None, loc=(0, 0, 0), size=(1, 1, 1), rot=(0, 0, 0), bevel=.01, name="rbx"):
    return K.prim("cube", name, m, par, loc=loc, rot=rot, scale=tuple(q / 2 for q in size), size=2, bevel=bevel)


def ball(m, par=None, loc=(0, 0, 0), s=(.1, .1, .1), rot=(0, 0, 0), name="rbl"):
    return K.prim("uv_sphere", name, m, par, loc=loc, rot=rot, scale=s if isinstance(s, tuple) else (s,) * 3, segments=44, ring_count=28)


def cyl(m, par=None, loc=(0, 0, 0), r=.1, h=.2, rot=(0, 0, 0), n=60, bevel=.004, name="rcy"):
    return K.prim("cylinder", name, m, par, loc=loc, rot=rot, radius=r, depth=h, vertices=n, bevel=bevel)


def ring(m, par=None, loc=(0, 0, 0), r=.1, w=.01, rot=(0, 0, 0), name="rrg"):
    return K.prim("torus", name, m, par, loc=loc, rot=rot, major_radius=r, minor_radius=w, major_segments=90)


def glow(name, c, k=2.):
    return K.pbr(name, c, .5, emit=c, es=k)


def STEEL():
    return K.pbr("r_stl", (.60, .165, .030), .55, bump=.5, bscale=14, col2=(.42, .10, .018), cscale=3, coat=.2)


def SAFF():
    return mat("r_saf", (.86, .50, .045), .42, coat=.5)


def GOLD():
    return mat("r_gld", (.86, .46, .06), .20, coat=1.)


def TEAL():
    return mat("r_tel", (.010, .15, .16), .45, coat=.5)


def IRON():
    return mat("r_irn", (.055, .065, .070), .45, coat=.3)


def WHITE():
    return mat("r_wht", (.78, .74, .64), .45, coat=.4)


def GLASSW(n=0):
    """Water: 0 night teal, 1 green storm glass, 2 clear dawn."""
    c, c2 = (((.006, .075, .105), (.012, .13, .15)), ((.012, .135, .110), (.030, .24, .18)), ((.012, .16, .20), (.05, .30, .30)))[n]
    return K.pbr("r_wat%d" % n, c, .07, coat=1., bump=.14, bscale=2.4, col2=c2, cscale=.4, sss=.04)


# ---------------------------------------------------------------- the two
def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad at the harbour: a rust red jumper, dark sea trousers, the honey scarf."""
    z = O.ziad(loc, rot)
    for n, c, c2 in (("z_c25", (.40, .105, .022), (.29, .070, .015)), ("z_o25", (.030, .070, .085), (.020, .048, .060))):
        for m in bpy.data.materials:
            if m.name.startswith(n):
                for nd in m.node_tree.nodes:
                    if nd.type == "VALTORGB":
                        nd.color_ramp.elements[0].color, nd.color_ramp.elements[-1].color = (*c, 1), (*c2, 1)
                i = m.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
                if not i.is_linked:
                    i.default_value = (*c, 1)
    return z


def burghi():
    """Burghi the host: a yellow fisherman's rain hat with a long brim behind, a rust bow tie."""
    import frost as X
    b = P.burghi(cap=False, pillow=False)
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    X.tie(B, (0, -.265, .40), 1.35, TERRA())
    m = mat("r_hat", (.90, .47, .030), .30, coat=.9)
    E = K.empty("swr", (0, .035, .300), H)
    E.rotation_euler.x = -.14
    n, k = 96, 16
    a, q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, k))
    r = np.where(q < .62, .325 * np.sin(np.minimum(1, q / .62) * PI / 2) ** .75, .325 + (q - .62) / .38 * (.085 + .15 * np.maximum(0, np.sin(a)) ** 1.5))
    z = np.where(q < .62, .27 * np.cos(np.minimum(1, q / .62) * PI / 2) ** .9, -(q - .62) / .38 * (.015 + .085 * np.maximum(0, np.sin(a)) ** 1.3) + .012 * np.sin(5 * a) * (q - .62))
    o = K.mesh("swr", np.stack([r * np.cos(a), r * np.sin(a), z], -1).reshape(-1, 3), OK.grid(n, k), m, E)
    o.modifiers.new("t", "SOLIDIFY").thickness = .014
    ring(mat("r_hbd", (.030, .10, .11), .5), E, (0, 0, .018), .327, .011)
    for i in range(6):
        t = 2 * PI * i / 6
        K.tube("swr", [(.33 * math.sin(j / 9 * PI / 2) ** .75 * math.cos(t), .33 * math.sin(j / 9 * PI / 2) ** .75 * math.sin(t), .272 * math.cos(j / 9 * PI / 2) ** .9 + .006) for j in range(10)], .0042, SAFF(), E)
    ball(m, E, (0, 0, .275), .024)
    return b


# ---------------------------------------------------------------- the Golden Fish
class Fish:
    """The prize: a fat golden fish on a small dark base, surprised eyes. E = the whole thing, foot at 0, .62 high at s = 1. set(t, wag, look)."""

    def __init__(self, s=1., loc=(0, 0, 0), base=True, par=None):
        E = self.E = K.empty("gfs", loc, par)
        E.scale = (s,) * 3
        g, d = GOLD(), mat("r_gl2", (.70, .33, .04), .28, coat=1.)
        if base:
            V.lathe("gfs", [(0, 0), (.17, 0), (.17, .03), (.13, .05), (.11, .10), (.12, .115), (0, .115)], WD(2), E, n=60)
            K.tube("gfs", [(0, 0, .11), (.02, 0, .17), (-.01, 0, .23)], .022, g, E)
        B = self.B = K.empty("gfb", (0, 0, .38 if base else 0), E)
        n, k = 70, 40
        u, v = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 2 * PI, k))
        h = .165 * np.sin(PI * u ** .72) ** .8 + .028 * u
        w = .105 * np.sin(PI * u ** .66) ** .9 + .010
        sc = 1 + .022 * np.abs(np.sin(26 * u + 0 * v)) * np.abs(np.sin(9 * v + PI / 2 * np.floor(26 * u / PI))) * (u > .3) * (u < .92)
        K.mesh("gfb", np.stack([-.26 + .50 * u, w * np.sin(v) * sc, h * np.cos(v) * sc], -1).reshape(-1, 3), OK.grid(n, k), g, B)
        self.T = K.empty("gft", (.235, 0, 0), B)
        for q in (-1, 1):
            f = np.array([(0, 0, 0), (.08, 0, q * .07), (.17, 0, q * .17), (.21, 0, q * .15), (.15, 0, q * .06), (.13, 0, 0)])
            K.mesh("gft", f, [tuple(range(6))], d, self.T, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .016
            f = np.array([(-.02, q * .095, -.02), (.09, q * .19, -.09), (.13, q * .17, -.05), (.06, q * .10, .02)])
            K.mesh("gfn", f, [(0, 1, 2, 3)], d, B, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .012
        f = [(-.10 + .03 * i, 0, .155 + .075 * math.sin(PI * (i + .5) / 9) * (1 + .18 * (i % 2))) for i in range(9)] + [(.14, 0, .09), (-.10, 0, .13)]
        K.mesh("gfd", f, [tuple(range(11))], d, B, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .014
        self.eye = []
        for q in (-1, 1):
            e = K.empty("gfe", (-.165, q * .072, .045), B)
            ball(O.IVOR(), e, s=(.045, .030, .045))
            p = ball(G_INK(), e, (0, q * .022, 0), (.020, .014, .022))
            self.eye.append((p, q))
        ring(d, B, (-.262, 0, -.02), .034, .012, (0, PI / 2, 0))

    def set(self, t, wag=.0, look=(0, 0), turn=0.):
        self.T.rotation_euler.z = .5 * wag * math.sin(11 * t)
        self.B.rotation_euler = (.05 * wag * math.sin(7 * t), .10 * wag * math.sin(5 * t), .16 * wag * math.sin(11 * t + 1))
        for p, q in self.eye:
            p.location = (-.020 * look[0], q * .022, .018 * look[1])
        self.E.rotation_euler.z = turn


def G_INK():
    return O.INK()


# ---------------------------------------------------------------- the sea that can grow a wall
class Ocean:
    """A sea of swells. set(t, a, wall): a = height of the swell in units; wall = (h, y, front, back) a wall of water h high whose crest stands at y (more = a list of them).
    at(x, y) = height of the water there now, slope(x, y) = tilt for a boat."""

    def __init__(self, m=None, x=(-26, 26), y=(-6, 60), n=(230, 210), z=0., foam=800, dirs=((.15, 1, 1.05, 1.15), (.75, .75, 1.7, 1.6), (-.55, .85, 2.6, 2.0)), pw=1.5):
        self.z, self.dirs = z, dirs
        a, b = np.meshgrid(np.linspace(-1, 1, n[0]), np.linspace(0, 1, n[1]) ** pw)
        self.X = (x[0] + x[1]) / 2 + (x[1] - x[0]) / 2 * np.sign(a) * np.abs(a) ** 1.25
        self.Y = y[0] + (y[1] - y[0]) * b
        self.o = K.mesh("ocn", np.zeros((n[0] * n[1], 3)), OK.grid(*n), m or GLASSW(1), None)
        self.D = W.Dots(foam, (.84, .92, .88), .22, "ofm") if foam else None
        self.q = np.random.default_rng(3).random((max(foam, 1), 6))
        self.t, self.a, self.w = 0., 0., []

    def f(self, x, y):
        t, a = self.t, self.a
        h = 0 * np.asarray(x, float)
        for i, (dx, dy, k, w) in enumerate(self.dirs):
            p = k * (dx * x + dy * y) + w * t + 1.7 * i + .5 * np.sin(.31 * x + i)
            h = h + a * (.55, .28, .13)[i] * (np.sin(p) + .22 * np.cos(2 * p))
        for wl in self.w:
            H, c, f_, b_ = wl[:4]
            c = c + .010 * np.asarray(x, float) ** 2 * (wl[4] if len(wl) > 4 else 1)
            d = y - c
            h = h + H * np.exp(-np.where(d < 0, (np.abs(d) / f_) ** 1.8, (np.abs(d) / b_) ** 2)) * (.86 + .14 * np.cos(.17 * np.asarray(x, float) + .4)) - .20 * H * np.exp(-((d + 2.4 * f_) / (1.2 * f_)) ** 2)
        return h

    def set(self, t, a=1., wall=(), curl=.35, foam=1., only=None):
        self.t, self.a = t, a
        self.w = [wall] if wall and not isinstance(wall[0], (tuple, list)) else list(wall)
        z = self.f(self.X, self.Y)
        y = self.Y
        for wl in self.w:
            y = y - curl * np.clip(z - .72 * wl[0], 0, 99) * np.exp(-((self.Y - wl[1]) / (2.2 * wl[2] + .1)) ** 2)
        A.put(self.o, np.stack([self.X, y, z + self.z], -1).reshape(-1, 3))
        if self.D and self.w:
            q = self.q
            i = (q[:, 5] * len(self.w)).astype(int) % len(self.w)
            H = np.array([w[0] for w in self.w])[i]
            c = np.array([w[1] for w in self.w])[i]
            bd = np.array([(w[4] if len(w) > 4 else 1) for w in self.w])[i]
            fr = np.array([w[2] for w in self.w])[i]
            x = (self.X.max() - self.X.min()) * .5 * (q[:, 0] - .5)
            j = (q[:, 1] + .45 * t) % 1
            top = H * (.86 + .14 * np.cos(.17 * x + .4))
            yy = c + .010 * x ** 2 * bd - curl * .28 * H - fr * (.15 + .9 * j) * q[:, 2] * .8
            self.D.set(np.column_stack([x, yy, self.z + top + .04 * H + .10 * H * q[:, 3] * (1 - j) - .42 * H * j * j]), foam * .012 * np.maximum(1., H) * (.25 + q[:, 4]) * (1 - j))
        elif self.D:
            self.D.set(np.zeros((len(self.q), 3)) - 50, 0.)

    def at(self, x, y):
        return float(self.f(np.array(float(x)), np.array(float(y)))) + self.z

    def slope(self, x, y, d=.6):
        return math.atan2(self.at(x, y + d) - self.at(x, y - d), 2 * d), -math.atan2(self.at(x + d, y) - self.at(x - d, y), 2 * d)

    def ride(self, E, x, y, yaw=0., k=.7, dz=0.):
        """Put a floating thing on the water."""
        p, r = self.slope(x, y)
        c, s = math.cos(yaw), math.sin(yaw)
        E.location = (x, y, self.at(x, y) + dz)
        E.rotation_euler = (k * (p * c + r * s), k * (r * c - p * s), yaw)


def rain(n=500, box_=((-6, 6), (-1, 14), (0, 8)), seed=1, slant=.35):
    """Streaks of rain. Returns set(t, k)."""
    q = np.random.default_rng(seed).random((n, 4))
    o = K.mesh("rrn", np.zeros((n * 4, 3)), [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(n)], K.pbr("r_rn", (.62, .74, .72), .3, emit=(.62, .74, .72), es=.28), None, smooth=False)
    (x0, x1), (y0, y1), (z0, z1) = box_

    def f(t, k=1.):
        z = z1 - ((q[:, 2] + t * (1.5 + .7 * q[:, 3])) % 1) * (z1 - z0)
        x, y = x0 + (x1 - x0) * ((q[:, 0] - slant * t * .4) % 1), y0 + (y1 - y0) * q[:, 1]
        w, L_ = .0035 + .0011 * y * k, .30 * k
        P_ = np.stack([np.column_stack([x - w, y, z]), np.column_stack([x + w, y, z]), np.column_stack([x + w - slant * L_, y, z - L_]), np.column_stack([x - w - slant * L_, y, z - L_])], 1)
        A.put(o, P_.reshape(-1, 3))
    return f


def lightning(loc=(6, 40, 14), k=1.):
    l = K.light("POINT", loc, 0, (.80, 1, .92), 4.)

    def f(e):
        l.data.energy = 60000 * k * e
    return f


# ---------------------------------------------------------------- the harbour cafe
class Lantern:
    def __init__(self, loc, s=1., watt=14, par=None, hang=.4):
        E = self.E = K.empty("lan", loc, par)
        E.scale = (s,) * 3
        b = O.BRASS()
        K.tube("lan", [(0, 0, 0), (0, 0, -hang)], .006, IRON(), E)
        for z, r in ((-hang - .02, .055), (-hang - .30, .085)):
            cyl(b, E, (0, 0, z), r, .03)
        V.lathe("lan", [(.05, -hang - .03), (.088, -hang - .12), (.092, -hang - .20), (.075, -hang - .29)], K.pbr("r_lgl", (1, .62, .22), .2, emit=(1, .50, .12), es=1.5), E, n=50)
        for i in range(4):
            a = PI / 4 + PI / 2 * i
            K.tube("lan", [(.055 * math.cos(a), .055 * math.sin(a), -hang - .03), (.103 * math.cos(a), .103 * math.sin(a), -hang - .16), (.08 * math.cos(a), .08 * math.sin(a), -hang - .29)], .006, b, E)
        if watt:
            K.light("POINT", (0, 0, -hang - .42), watt, AMB, .12, parent=E)


def planks(y0=-3, y1=3., w=4., m=0, z=0., gap=.012, d=.19, across=False):
    v = [[], [], []]
    q = random.Random(4)
    n = int((2 * w if not across else y1 - y0) / d)
    for i in range(n):
        a = i * d
        L_ = v[q.randrange(3)]
        c = q.uniform(-.004, .004)
        if across:
            L_ += [(-w, y0 + a, z + c), (w, y0 + a, z + c), (w, y0 + a + d - gap, z + c), (-w, y0 + a + d - gap, z + c)]
        else:
            L_ += [(-w + a, y0, z + c), (-w + a + d - gap, y0, z + c), (-w + a + d - gap, y1, z + c), (-w + a, y1, z + c)]
    for k in range(3):
        if v[k]:
            K.mesh("plk", v[k], [tuple(range(4 * i, 4 * i + 4)) for i in range(len(v[k]) // 4)], O.WOOD(k), None, smooth=False)
    box(IRON(), None, (0, (y0 + y1) / 2, z - .06), (2 * w, y1 - y0, .06), bevel=0)


class Cafe:
    """The harbour cafe at night: a small stage with sailcloth curtains (rust and cream), plank floor, a wall with a wide open window to the sea, lanterns, a net with glass floats.
    view = "stage" (curtains behind) | "window" (the open sea behind) | "hall" (looking from the stage at the guests)."""

    def __init__(self, view="stage", k=1., look="har31", y=2.9, crowd=0, sea=True, tgt=(0, 1.6, 1.2)):
        P.air(look, 1.)
        planks(-4, y + (1.8 if view == "hall" else .3), 6)
        K.light("AREA", (-2.4, -1.9, 3.1), 105 * k, (1, .74, .40), 1.2, tgt).visible_glossy = False
        K.light("AREA", (2.7, -.6, 2.4), 48 * k, (.48, .86, .92), 1.2, tgt).visible_glossy = False
        self.L = [Lantern((x, y_, 3.1), 1.15, 11 * k, hang=h) for x, y_, h in ((-1.75, y - .5, .55), (1.85, y - .7, .75), (.25, y - .2, .38), (-3.1, 1.3, .7), (3.2, 1.0, .5))]
        K.tube("rop", [(-4.5 + .5 * i, y - .62, 2.92 - .10 * math.sin(PI * ((i * .5) % 1.75) / 1.75)) for i in range(19)], .012, SAFF())
        self.c, self.sea = None, None
        if view == "stage":
            self.c = []
            for i in range(16):
                x = -6.4 + .8 * i
                self.c.append(O.curtain(x, x + .82, y, 3.2, 0, ((.44, .105, .022), (.72, .56, .34))[i % 2], 60, .27, "sal"))
            box(O.WOOD(1), None, (0, y - .05, 3.2), (14, .16, .30))
        elif view == "window":
            for x, w in ((-3.55, 2.7), (3.55, 2.7)):
                for j in range(8):
                    box(O.WOOD(j % 3), None, (x, y, .22 + .42 * j), (w, .07, .41), bevel=.012)
            for j in range(2):
                box(O.WOOD(j), None, (0, y, .22 + .42 * j), (4.4, .07, .41), bevel=.012)
            box(O.WOOD(2), None, (0, y, 3.05), (4.4, .07, .7), bevel=.012)
            box(O.WOOD(1), None, (0, y - .06, .87), (4.6, .24, .06))
            for x in (-2.2, 2.2, 0):
                box(O.WOOD(1), None, (x, y, 1.80), (.09, .10, 1.86))
            box(O.WOOD(1), None, (0, y, 1.95), (4.4, .05, .05))
            if sea:
                self.sea = Ocean(GLASSW(0), (-24, 24), (y + 1.2, 70), (120, 120), -1.0, 0)
        else:
            for j in range(9):
                box(O.WOOD(j % 3), None, (0, y + 1.6, .22 + .42 * j), (11, .07, .41), bevel=.012)
            for x in (-2.6, 0, 2.6):
                O.lamp((x, y + 1.4, 2.6), 1., 8)
        self.net()
        self.g = []
        for i in range(crowd):
            q = random.Random(i + 3)
            f = folk(("sailor", "mason", "clerk2", "captain", "expert1", "diver", "clerk1")[i % 7], (0, 0, 0), 0, .80)
            f.R.location = (-1.95 + 3.9 * (i + .5) / crowd + q.uniform(-.1, .1), (.0 if view != "hall" else 2.6) + .5 * (i % 2), 0)
            f.R.rotation_euler.z = PI + q.uniform(-.2, .2) if view != "hall" else q.uniform(-.25, .25)
            self.g.append(f)

    def net(self):
        q = random.Random(9)
        for s in (-1, 1):
            n = 9
            p = lambda i, j: (s * (2.5 + .19 * i), 2.62 + .03 * math.sin(i + j), 3.0 - .19 * j - .10 * math.sin(PI * i / n))
            for i in range(n):
                K.tube("net", [p(i, j) for j in range(6)], .005, mat("r_net", (.50, .36, .17), .9))
            for j in range(6):
                K.tube("net", [p(i, j) for i in range(n)], .005, mat("r_net", (.50, .36, .17), .9))
            for i in range(3):
                ball((TEAL(), SAFF(), TERRA())[i], None, (s * (2.7 + .45 * i), 2.52, 1.92 + q.uniform(0, .3)), .10)

    def set(self, t, laugh=0., look=(0, 0), wind=.0):
        for i, l in enumerate(self.L):
            l.E.rotation_euler = (.05 * math.sin(1.3 * t + i), (.07 + wind) * math.sin(1.1 * t + 2 * i), 0)
        for c in self.c or ():
            c[1](0, t * (1 + 2 * wind))
        if self.sea:
            self.sea.set(t, .35 + wind)
        for i, f in enumerate(self.g):
            s = math.sin(9 * t + 2 * i)
            f.pose(t + .37 * i, look=(look[0], look[1]), lean=.05 + .13 * laugh * s, nod=-.10 * laugh, wide=.0, brow=.3 * laugh, talk=laugh * abs(s), a=(.34, -.20 - .1 * laugh, .74 + .14 * laugh * s), b=(-.34, -.20 - .1 * laugh, .74 - .14 * laugh * s), bob=.03 * laugh, blink=(t + i * .7) % 3.1)


def mic(loc=(0, 0, 0), h=1.05, s=1.):
    """An old brass microphone on a stand."""
    E = K.empty("mic", loc)
    E.scale = (s,) * 3
    cyl(IRON(), E, (0, 0, .015), .15, .03)
    K.tube("mic", [(0, 0, .02), (0, 0, h)], .012, O.BRASS(), E)
    e = K.empty("mih", (0, 0, h + .09), E)
    ball(IRON(), e, s=(.062, .050, .092))
    for i in range(5):
        ring(O.BRASS(), e, (0, 0, -.06 + .03 * i), .064 * math.sqrt(1 - ((i - 2) / 3.2) ** 2), .005)
    ring(O.BRASS(), e, (0, 0, 0), .092, .008, (PI / 2, 0, 0))
    return E


def barrel(loc=(0, 0, 0), s=1., par=None):
    E = K.empty("brl", loc, par)
    E.scale = (s,) * 3
    V.lathe("brl", [(0, 0), (.24, 0), (.285, .18), (.30, .32), (.285, .46), (.24, .64), (.22, .64), (.22, .61), (0, .61)], O.WOOD(1), E, n=70)
    for z, r in ((.10, .268), (.22, .294), (.42, .294), (.55, .268)):
        ring(IRON(), E, (0, 0, z), r, .012)
    return E


def number(txt, size=.3, m=None, par=None, loc=(0, 0, 0), rot=(PI / 2, 0, 0), ext=.02):
    """Solid digits that face -y."""
    c = bpy.data.curves.new("rnu", "FONT")
    c.body, c.size, c.align_x, c.align_y, c.extrude, c.bevel_depth = txt, size, "CENTER", "CENTER", ext, .004
    c.materials.append(m or GOLD())
    o = bpy.data.objects.new("rnu", c)
    K.link(o, par)
    o.location, o.rotation_euler = loc, rot
    return o


# ---------------------------------------------------------------- things of the sea
def lighthouse(par=None, loc=(0, 0, 0), s=1., glass=True):
    """A cream tower with rust bands, 6 high; lamp room with panes round z = 5.1. Returns (E, lamp room, panes, beams)."""
    E = K.empty("lth", loc, par)
    E.scale = (s,) * 3
    V.lathe("lth", [(0, 0), (.98, 0), (.95, .20), (.80, 1.6), (.70, 3.2), (.64, 4.4), (.82, 4.52), (.86, 4.62), (.86, 4.68), (0, 4.68)], K.pbr("r_lth", (.76, .68, .52), .75, bump=.5, bscale=16, col2=(.62, .53, .38), cscale=2), E, n=90)
    for z0, z1 in ((.95, 1.65), (2.55, 3.25)):
        r = lambda z: lerp(.95, .64, (z - .2) / 4.2) + .012 - .025 * math.sin(PI * (z - .2) / 4.2)
        V.lathe("ltb", [(r(z0), z0), (r((z0 + z1) / 2), (z0 + z1) / 2), (r(z1), z1)], TERRA(), E, n=90)
    for z, a in ((1.9, -.3), (3.6, .35)):
        w = box(NAVY(), E, (lerp(.95, .64, (z - .2) / 4.2) * math.sin(a), -lerp(.95, .64, (z - .2) / 4.2) * math.cos(a), z), (.20, .06, .32), (0, 0, a))
    box(O.WOOD(0), E, (0, -.93, .45), (.44, .10, .90), (-.08, 0, 0))
    ring(IRON(), E, (0, 0, 4.95), .84, .014)
    for i in range(18):
        a = 2 * PI * i / 18
        K.tube("ltr", [(.84 * math.cos(a), .84 * math.sin(a), 4.66), (.84 * math.cos(a), .84 * math.sin(a), 4.95)], .010, IRON(), E)
    R_ = K.empty("ltl", (0, 0, 4.68), E)
    G_ = K.pbr("r_pan", (.75, .90, .86), .04, alpha=.16, coat=1.)
    pn = []
    for i in range(12):
        a = 2 * PI * (i + .5) / 12
        e = K.empty("ltp", (.52 * math.cos(a), .52 * math.sin(a), .42), R_)
        e.rotation_euler.z = a + PI / 2
        pn.append((e, box(G_, e, size=(.262, .010, .74), bevel=0), a) if glass else (e, None, a))
        K.tube("ltf", [(.535 * math.cos(a + PI / 12), .535 * math.sin(a + PI / 12), 0), (.535 * math.cos(a + PI / 12), .535 * math.sin(a + PI / 12), .84)], .014, IRON(), R_)
    V.lathe("ltc", [(.62, .84), (.60, .90), (.36, 1.16), (.10, 1.30), (.05, 1.42), (0, 1.43)], TERRA(), R_, n=80)
    ball(O.BRASS(), R_, (0, 0, 1.45), .055)
    lam = ball(glow("r_lmp", (1, .72, .30), 7.), R_, (0, 0, .42), (.13, .13, .20))
    BM = K.empty("ltw", (0, 0, .42), R_)
    mb = K.pbr("r_bem", (1, .80, .42), 1., emit=(1, .72, .32), es=.42, alpha=.13)
    for s_ in (0, PI):
        K.mesh("ltw", [(0, 0, 0)] + [(9., 1.15 * math.cos(q), .95 * math.sin(q)) for q in np.linspace(0, 2 * PI, 41)], [(0, i, i + 1) for i in range(1, 41)], mb, BM).rotation_euler.z = s_
    return E, R_, pn, BM


def skerry(loc=(0, 0, 0), r=3., h=2., seed=2, par=None):
    """A bare rock in the sea."""
    n, k = 120, 50
    a, q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, k))
    R_ = r * (1.25 - .55 * (1 - q) ** 1.5) * (1 + .16 * CO.noise(2.2 * np.cos(a) + 3, 2.2 * np.sin(a) + 2 * q, seed))
    R_ = np.where(q < .30, R_ * q / .30 * 1., R_)
    z = h * (1 - np.clip((q - .30) / .70, 0, 1) ** 1.3 * 1.5) + .16 * h * CO.noise(3 * np.cos(a) * q, 3 * np.sin(a) * q, seed + 4) * (q > .28)
    o = K.mesh("skr", np.stack([R_ * np.cos(a), R_ * np.sin(a), z], -1).reshape(-1, 3), OK.grid(n, k), K.pbr("r_skr", (.12, .105, .080), .85, bump=1.5, bscale=5, col2=(.26, .21, .13), cscale=1.4), par)
    o.location = loc
    return o


class Rig:
    """The platform: four steel legs, cross beams, a deck box with cabins, a crane, lamps, a small laser with one eye under the deck. Deck underside at z = 5; the laser at (0, -1.2, 4.75)."""

    def __init__(self, loc=(0, 0, 0), s=1., low=-6., face=True):
        E = self.E = K.empty("rig", loc)
        E.scale = (s,) * 3
        m, i_ = STEEL(), IRON()
        for x in (-2.4, 2.4):
            for y in (-1.6, 1.6):
                cyl(m, E, (x, y, (5 + low) / 2), .24, 5 - low, n=40)
                ring(SAFF(), E, (x, y, 3.2), .25, .05)
        for z0, z1 in ((low + 1, .4), (.4, 4.9)):
            for y in (-1.6, 1.6):
                K.tube("rgb", [(-2.4, y, z0), (2.4, y, z1)], .085, m, E)
                K.tube("rgb", [(2.4, y, z0), (-2.4, y, z1)], .085, m, E)
            for x in (-2.4, 2.4):
                K.tube("rgb", [(x, -1.6, z0), (x, 1.6, z1)], .07, m, E)
        box(i_, E, (0, 0, 5.2), (6.4, 4.6, .40), bevel=.03)
        box(SAFF(), E, (0, -2.32, 5.2), (6.4, .03, .14), bevel=0)
        for x, y, w, h, c in ((-1.8, .2, 1.9, 1.1, WHITE()), (.2, .5, 1.5, 1.7, m), (2.1, .0, 1.4, .9, TEAL())):
            box(c, E, (x, y, 5.4 + h / 2), (w, 2.4, h), bevel=.03)
            for j in range(int(w / .4)):
                box(glow("r_win", (1, .62, .20), 1.6), E, (x - w / 2 + .3 + .4 * j, y - 1.21, 5.4 + h * .62), (.20, .02, .22), bevel=0)
        K.tube("rgc", [(2.7, -1.2, 5.4), (2.7, -1.2, 7.4), (4.9, -1.9, 8.3)], .07, SAFF(), E)
        K.tube("rgc", [(4.9, -1.9, 8.3), (4.9, -1.9, 6.3)], .012, i_, E)
        K.tube("rgc", [(-2.2, .8, 6.5), (-2.2, .8, 9.2)], .035, m, E, [1, .4])
        for j in range(9):
            ball(glow("r_rlp", (1, .55, .15), 4.), E, (-3.1 + .775 * j, -2.32, 5.45), .035)
        self.L = laser(E, (0, -1.2, 4.98), 1.) if face else None


class laser:
    """The guest who cannot lie: a brass and steel lamp head with one round lens eye that looks down (hangs from its place). set(t, look, lid, on, length): the beam goes straight down."""

    def __init__(self, par=None, loc=(0, 0, 0), s=1., beam=True):
        E = self.E = K.empty("lsr", loc, par)
        E.scale = (s,) * 3
        cyl(IRON(), E, (0, 0, -.04), .10, .08)
        K.tube("lsr", [(0, 0, -.08), (0, 0, -.16)], .035, O.BRASS(), E)
        H = self.H = K.empty("lsh", (0, 0, -.18), E)
        V.lathe("lsr", [(0, .02), (.09, .01), (.15, -.05), (.165, -.16), (.165, -.27), (.18, -.29), (.18, -.33), (.145, -.335)], STEEL(), H, n=70)
        ring(O.BRASS(), H, (0, 0, -.20), .168, .012)
        self.iris = K.empty("lsi", (0, 0, -.325), H)
        ball(O.IVOR(), self.iris, s=(.142, .142, .060))
        self.p = K.empty("lsp", (0, 0, -.050), self.iris)
        ball(glow("r_lz1", (1, .30, .04), 1.2), self.p, s=(.070, .070, .020))
        ball(O.INK(), self.p, (0, 0, -.010), (.034, .034, .016))
        self.lid = V.lathe("lsd", [(.150 * math.sin(q), -.066 * math.cos(q)) for q in np.linspace(0, PI / 2, 12)], STEEL(), self.iris, n=50)
        self.b = cyl(K.pbr("r_lzb", (1, .28, .04), .5, emit=(1, .26, .03), es=5.), E, (0, 0, -5), .012, 1., n=12, bevel=0) if beam else None

    def set(self, t, look=(0, 0), lid=0., on=1., length=5., yaw=0., tilt=0.):
        self.p.location = (.055 * look[0], .055 * look[1], -.050 + .012 * (look[0] ** 2 + look[1] ** 2))
        self.lid.scale = (1, 1, 1) if lid > .5 else (.001, .001, .001)
        self.H.rotation_euler = (tilt, 0, yaw)
        if self.b:
            f = on * (1 if math.sin(40 * t) > -.4 else .75)
            self.b.scale = (max(.001, f), max(.001, f), max(.01, length))
            self.b.location.z = -.55 - length / 2


def liner(loc=(0, 0, 0), s=1., rot=0., c=0):
    """A white passenger ship, bow at +x, 9 long: rust or navy band, three decks of lit windows, a bridge with a broad window front (x = 2.6), funnel."""
    E = K.empty("lin", loc)
    E.scale, E.rotation_euler.z = (s,) * 3, rot
    n, k = 90, 26
    u, v = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, k))
    w = .78 * np.clip(1 - np.maximum(0, u - .15) ** 2 / .7225, 0, 1) ** .8 * np.clip(1 - np.maximum(0, -u - .80) ** 2 * 14, 0, 1) ** .5
    top = .95 + .45 * np.maximum(0, u) ** 2.4
    z = top - (top + .75) * (1 - np.abs(v) ** 3.2)
    X_ = 4.5 * u + .55 * np.maximum(0, u) ** 3 * (z > 0) * np.clip(z / 1.4, 0, 1)
    o = K.mesh("lnh", np.stack([X_, w * np.sign(v) * np.abs(v) ** .55, z], -1).reshape(-1, 3), OK.grid(n, k), (WHITE(), WHITE())[c], E)
    o.modifiers.new("t", "SOLIDIFY").thickness = .03
    for q in (-1, 1):
        K.tube("lnb", [(X_[0 if q < 0 else -1][i] , q * (w[0][i] + .015), .55 + .22 * max(0, u[0][i]) ** 2.4) for i in range(2, n - 1, 2)], .06, (TERRA(), NAVY())[c], E)
    box(O.WOOD(0), E, (-.4, 0, .93), (7.4, 1.30, .05), bevel=0)
    g, gw = glow("r_lwn", (1, .66, .26), 1.3), WHITE()
    for j, (x0, x1, d) in enumerate(((-3.6, 2.9, 1.20), (-3.1, 2.7, 1.10), (-2.5, 2.5, .98))):
        box(gw, E, ((x0 + x1) / 2, 0, 1.18 + .44 * j), (x1 - x0, d, .42), bevel=.05)
        for q in (-1, 1):
            for i in range(int((x1 - x0 - .5) / .30)):
                box(g, E, (x0 + .35 + .30 * i, q * (d / 2 + .003), 1.20 + .44 * j), (.15, .012, .17), bevel=0)
    box(gw, E, (2.15, 0, 2.55), (.9, 1.35, .40), bevel=.05)
    for i in range(7):
        box(g, E, (2.61, -.54 + .18 * i, 2.58), (.012, .14, .20), bevel=0)
    f = K.empty("lnf", (-1.2, 0, 2.4), E)
    f.rotation_euler.y = -.16
    cyl((TERRA(), TEAL())[c], f, (0, 0, .45), .34, .95)
    cyl(IRON(), f, (0, 0, .95), .345, .16)
    K.tube("lnm", [(1.6, 0, 2.7), (1.5, 0, 4.0)], .03, SAFF(), E, [1, .5])
    return E


class Buoy:
    """The lonely buoy: yellow, two eyes, a lamp and a bell on top; 1.5 high, water line at 0. set(t, look, wide, lit, blink)."""

    def __init__(self, s=1., par=None, loc=(0, 0, 0), col=None):
        E = self.E = K.empty("boy", loc, par)
        E.scale = (s,) * 3
        m = col or SAFF()
        V.lathe("boy", [(0, -.42), (.34, -.40), (.52, -.22), (.56, 0), (.54, .12), (.40, .26), (.28, .32), (0, .33)], m, E, n=80)
        ring(TERRA(), E, (0, 0, .02), .565, .035)
        for i in range(4):
            a = PI / 4 + PI / 2 * i
            K.tube("boy", [(.26 * math.cos(a), .26 * math.sin(a), .30), (.11 * math.cos(a), .11 * math.sin(a), 1.02)], .020, IRON(), E)
        ring(IRON(), E, (0, 0, .70), .185, .013)
        cyl(IRON(), E, (0, 0, 1.03), .15, .035)
        self.lm = glow("r_byl%d" % (abs(hash(loc)) % 99), (1, .52, .08), 2.)
        ball(self.lm, E, (0, 0, 1.13), (.085, .085, .10))
        self.B = K.empty("byb", (0, 0, .92), E)
        V.lathe("byb", [(.02, 0), (.06, -.03), (.075, -.11), (.10, -.15)], O.BRASS(), self.B, n=40)
        self.e = []
        for q in (-1, 1):
            e = K.empty("bye", (q * .16, -.475, .10), E)
            ball(O.IVOR(), e, s=(.115, .070, .125))
            self.e.append((e, ball(O.INK(), e, (0, -.055, 0), (.045, .025, .052))))

    def set(self, t, look=(0, 0), wide=0., lit=1., blink=9.):
        c = 1. if not 0 <= blink < .18 else max(.06, abs(1 - blink / .09))
        for e, p in self.e:
            e.scale = (1 + .12 * wide, 1, (1 + .22 * wide) * c)
            p.location = (.050 * look[0], -.055, .050 * look[1])
        ES(self.lm, 1. + 9 * lit * max(0, math.sin(2.6 * t)) ** 6)
        self.B.rotation_euler.y = .5 * math.sin(4.3 * t)


def satellite(loc=(0, 0, 0), s=1.):
    """The radar moon: a gold foil body, one long panel wing, a long flat radar plate, a dish."""
    E = K.empty("sat", loc)
    E.scale = (s,) * 3
    f = K.pbr("r_foi", (.88, .50, .10), .22, bump=1.6, bscale=11, coat=1., col2=(.66, .33, .05), cscale=6)
    box(f, E, size=(.62, .52, 1.2), bevel=.03)
    box(WHITE(), E, (0, 0, .72), (.50, .42, .26), bevel=.03)
    box(IRON(), E, (0, -.40, -.35), (2.6, .05, .34), bevel=.01)
    for i in range(20):
        box(O.BRASS(), E, (-1.23 + .13 * i, -.43, -.35), (.085, .02, .26), bevel=0)
    W_ = K.empty("saw", (.31, 0, .45), E)
    pn = K.pbr("r_sol", (.015, .050, .11), .15, coat=1.)
    for i in range(5):
        box(pn, W_, (.62 + .62 * i, 0, 0), (.58, .02, 1.05), bevel=.005)
        for j in range(3):
            box(O.BRASS(), W_, (.62 + .62 * i, -.012, -.26 + .26 * j), (.58, .004, .008), bevel=0)
    K.tube("sat", [(.3, 0, .45), (3.5, 0, .45)], .02, IRON(), E)
    V.lathe("sad", [(0, 0), (.13, .015), (.24, .055), (.30, .10)], WHITE(), E, n=60).location = (0, 0, -.95)
    return E, W_


class Pool:
    """The round pool: a ring of paddles, water in the middle (radius r). set(t, f): f(x, y) = height of the water."""

    def __init__(self, r=2.6, loc=(0, 3.2, .35), n=56):
        E = self.E = K.empty("pol", loc)
        self.r = r
        a, q = np.meshgrid(np.linspace(0, 2 * PI, 181), np.linspace(0, 1, 90))
        self.X, self.Y = r * q * np.cos(a), r * q * np.sin(a)
        self.o = K.mesh("pol", np.zeros((181 * 90, 3)), OK.grid(181, 90), GLASSW(2), E)
        V.lathe("pol", [(r + .30, -.60), (r + .30, .16), (r + .24, .20), (r + .12, .20), (r + .10, .16), (r + .10, -.6)], WHITE(), E, n=160)
        ring(SAFF(), E, (0, 0, .06), r + .305, .028)
        self.pd = []
        for i in range(n):
            b = 2 * PI * i / n
            e = K.empty("pdl", ((r + .05) * math.cos(b), (r + .05) * math.sin(b), -.25), E)
            e.rotation_euler.z = b + PI / 2
            p = box(((TERRA(), SAFF())[i % 2]), e, (0, 0, .30), (2 * PI * r / n * .86, .035, .62), bevel=.01)
            self.pd.append((e, p, b))
        self.D = W.Dots(420, (.84, .93, .90), .25, "pfm")
        self.q = np.random.default_rng(6).random((420, 5))

    def set(self, t, f, push=lambda b, t: 0.):
        z = f(self.X, self.Y)
        A.put(self.o, np.stack([self.X, self.Y, z], -1).reshape(-1, 3))
        for e, p, b in self.pd:
            e.rotation_euler = (push(b, t), 0, b + PI / 2)

    def jet(self, k, v=1., x=0., y=0.):
        """A spout in the middle: k = 0..1 through its flight."""
        q = self.q
        a, h = 2 * PI * q[:, 0], v * (.35 + .65 * q[:, 1])
        r_ = .10 + .75 * k * q[:, 2] * (1.2 - .7 * q[:, 1])
        z = 4.4 * h * k - 4.6 * k * k * (.8 + .4 * q[:, 3])
        self.D.set(np.column_stack([x + self.E.location.x + r_ * np.cos(a), y + self.E.location.y + r_ * np.sin(a), self.E.location.z + z]), .034 * (.3 + q[:, 4]) * (0 < k < 1) * (z > -.1))


class Paper:
    """A paper theatre sea: rows of cut paper waves on rollers that slide against each other. set(t, k, big): k = height, big = (row, x, h) one huge paper wave."""

    def __init__(self, y=2.0, rows=6, w=3.4, z=.55, dy=.16):
        self.R, self.w, self.y, self.z, self.dy = [], w, y, z, dy
        c = ((.012, .13, .16), (.028, .22, .22), (.10, .33, .29))
        self.n = 240
        for i in range(rows):
            o = K.mesh("ppr", np.zeros((self.n * 2, 3)), OK.grid(self.n, 2), K.pbr("r_pp%d" % (i % 3), c[i % 3], .9, bump=.35, bscale=60, sss=.1), None, smooth=False)
            o.modifiers.new("t", "SOLIDIFY").thickness = .012
            self.R.append(o)

    def h(self, i, x, t, k=1.):
        v = (1 if i % 2 else -1) * .22 * t
        q = ((x + v + .31 * i) / .46) % 1
        return k * .13 * (np.abs(np.sin(PI * q)) ** .7 + .20 * (q > .55) * np.sin(PI * np.clip((q - .55) / .45, 0, 1)))

    def set(self, t, k=1., big=None):
        x = np.linspace(-self.w / 2, self.w / 2, self.n)
        for i, o in enumerate(self.R):
            y = self.y + self.dy * (len(self.R) - 1 - i)
            z = self.z + .055 * (len(self.R) - 1 - i) + self.h(i, x, t, k)
            if big and big[0] == i:
                d = (x - big[1]) / (.30 + .26 * big[2])
                z = z + big[2] * np.exp(-np.where(d < 0, (np.abs(d) * 1.0) ** 2.0, (np.abs(d) * 2.1) ** 1.6))
            A.put(o, np.concatenate([np.stack([x, 0 * x + y, 0 * x + self.z - .55], -1), np.stack([x, 0 * x + y, z], -1)]))


def paperstage(w=3.7, h=2.5, y=1.75, z=.0):
    """The frame of the paper theatre: a box of painted wood, a gold edge, two small curtains, a crank at the side."""
    m, g = K.pbr("r_pst", (.30, .060, .014), .6, bump=.3, bscale=20, coat=.3), GOLD()
    for s in (-1, 1):
        box(m, None, (s * (w / 2 + .16), y, z + h / 2), (.32, .20, h - .02), bevel=.02)
        K.tube("pst", [(s * w / 2, y - .11, z + .45), (s * w / 2, y - .11, z + h)], .022, g)
    box(m, None, (0, y, z + h + .16), (w + .70, .22, .34), bevel=.02)
    box(m, None, (0, y - .02, z + .22), (w + .70, .28, .46), bevel=.02)
    for i in range(15):
        ball(glow("r_bul", (1, .60, .20), 3.), None, (-w / 2 + w * i / 14, y - .13, z + h + .02), .030)
    K.tube("pst", [(-w / 2, y - .11, z + h), (w / 2, y - .11, z + h)], .022, g)
    c = K.empty("pcr", (w / 2 + .36, y, z + .75))
    K.tube("pcr", [(0, 0, 0), (.12, 0, 0), (.12, 0, .24), (.26, 0, .24)], .02, O.BRASS(), c)
    ball(O.WOOD(0), c, (.28, 0, .24), .045)
    return c


def papership(par=None, s=1., col=None):
    """A flat paper sailing ship, bow at -x."""
    E = K.empty("psh", (0, 0, 0), par)
    E.scale = (s,) * 3

    def cut(p, m, y=0.):
        o = K.mesh("psh", [(a, y, b) for a, b in p], [tuple(range(len(p)))], m, E, smooth=False)
        o.modifiers.new("t", "SOLIDIFY").thickness = .010
    cut([(-.42, .16), (-.34, 0), (.30, 0), (.38, .20), (.18, .20), (.16, .13), (-.22, .13)], col or K.pbr("r_ps1", (.34, .14, .04), .9))
    c = K.pbr("r_ps2", (.80, .68, .46), .9, sss=.15)
    for x in (-.17, .08, .28):
        K.tube("psh", [(x, .006, .12), (x, .006, .78 - .12 * abs(x - .05) * 3)], .007, O.WOOD(0), E)
        for j in range(2 if x == .28 else 3):
            w = .115 - .020 * j
            cut([(x - w - .03, .20 + .17 * j), (x + w - .02, .20 + .17 * j), (x + w * .85, .34 + .17 * j), (x - w * .85, .34 + .17 * j)], c, -.012)
    return E


def board(loc=(0, 0, 0), w=1.7, h=1.05, rot=0.):
    """A blackboard on two legs; returns E (writing goes on y = -.03, centre at z = 1.35)."""
    E = K.empty("bbd", loc)
    E.rotation_euler.z = rot
    box(K.pbr("r_bbd", (.018, .055, .050), .8, bump=.2, bscale=30, col2=(.030, .075, .068), cscale=2), E, (0, 0, 1.35), (w, .03, h), bevel=0)
    for q in (-1, 1):
        box(O.WOOD(0), E, (q * (w / 2 + .03), 0, 1.35), (.07, .06, h + .13))
        box(O.WOOD(0), E, (0, .002, 1.35 + q * (h / 2 + .03)), (w + .122, .052, .063))
        K.tube("bbd", [(q * w * .42, .02, 1.0), (q * w * .50, .22, 0)], .024, O.WOOD(1), E)
    return E


def CHALK():
    return K.pbr("r_chk", (.86, .82, .70), .9, emit=(.86, .82, .70), es=.18)


class Chalk:
    """A chalk line that is drawn: pts (x, z) on the board; set(k) shows the first part."""

    def __init__(self, pts, par, w=.009, y=-.022):
        p = np.asarray(pts, float)
        d = np.gradient(p, axis=0)
        d /= np.linalg.norm(d, axis=1)[:, None] + 1e-9
        s = np.stack([-d[:, 1], d[:, 0]], -1) * w
        self.a = np.concatenate([np.column_stack([p[:, 0] + s[:, 0], np.full(len(p), y), p[:, 1] + s[:, 1]]), np.column_stack([p[:, 0] - s[:, 0], np.full(len(p), y), p[:, 1] - s[:, 1]])])
        self.n = len(p)
        self.o = K.mesh("chk", self.a, OK.grid(self.n, 2), CHALK(), par, smooth=False)

    def set(self, k):
        i = np.minimum(np.arange(self.n), max(0, k * (self.n - 1)))
        j = i.astype(int)
        A.put(self.o, np.concatenate([self.a[:self.n][j], self.a[self.n:][j]]))


def spray(n=300, seed=1, col=(.84, .92, .88)):
    """A burst of drops: set(k, (x, y, z), v, spread) with k = seconds since the burst."""
    D = W.Dots(n, col, .2, "spy%d" % seed)
    q = np.random.default_rng(seed).random((n, 5))

    def f(k, p, v=3., w=1., d=(0, 0), r=.03):
        if k <= 0:
            return D.set(np.zeros((n, 3)) - 40, 0.)
        a = 2 * PI * q[:, 0]
        x = np.column_stack([p[0] + (w * np.cos(a) * q[:, 1] + d[0]) * k, p[1] + (w * np.sin(a) * q[:, 1] + d[1]) * k, p[2] + v * (.3 + .7 * q[:, 2]) * k - 4.9 * k * k])
        D.set(x, r * (.25 + q[:, 3]) * max(0, 1 - k / 2.2))
    return f


class Waveling:
    """A small wave with two eyes: a curl of teal glass with a white edge. set(t, look, k size, blink)."""

    def __init__(self, s=1., c=0, par=None):
        E = self.E = K.empty("wvl", (0, 0, 0), par)
        self.s = s
        m = K.pbr("r_wl%d" % (c % 3), ((.010, .21, .20), (.020, .30, .25), (.012, .15, .19))[c % 3], .10, coat=1., sss=.15)
        n, k = 60, 30
        a = np.linspace(0, 1, n)
        px = np.interp(a, (0, .25, .5, .68, .80, .90, 1), (-1.0, -.62, -.25, .05, .30, .42, .34))
        pz = np.interp(a, (0, .25, .5, .68, .80, .90, 1), (0, .10, .50, .84, .86, .70, .56))
        px, pz = (np.convolve(np.pad(v, 4, "edge"), np.ones(9) / 9, "valid") for v in (px, pz))
        bx = np.interp(a, (0, .35, .7, 1), (-1.0, -.2, .30, .34))
        bz = np.interp(a, (0, .5, .8, 1), (0, .0, .28, .55))
        bx, bz = (np.convolve(np.pad(v, 4, "edge"), np.ones(9) / 9, "valid") for v in (bx, bz))
        w = .34 * np.sin(PI * np.clip(a * .92 + .06, 0, 1)) ** .5
        V_ = []
        for j in range(k):
            f = 2 * PI * j / k
            c_, s_ = math.cos(f), math.sin(f)
            cx, cz, hx, hz = (px + bx) / 2, (pz + bz) / 2, (px - bx) / 2, (pz - bz) / 2
            V_.append(np.stack([cx + hx * s_, w * c_, cz + hz * s_ - .02], -1))
        V_ = np.concatenate(V_)
        F_ = [(j * n + i, j * n + i + 1, ((j + 1) % k) * n + i + 1, ((j + 1) % k) * n + i) for j in range(k) for i in range(n - 1)]
        K.mesh("wvl", V_, F_, m, E)
        for i in range(9):
            f = i / 8
            ball(WHITE(), E, (.36 + .05 * math.sin(3 * i), -.26 + .52 * f, .66 + .05 * math.cos(2 * i)), .085)
        E.rotation_euler.z = -PI / 2
        self.Y = []
        for q in (-1, 1):
            y = K.empty("wly", (.33, q * .135, .37), E)
            y.rotation_euler.z = PI / 2
            ball(O.IVOR(), y, s=(.115, .085, .135))
            self.Y.append((y, ball(O.INK(), y, (0, -.07, 0), (.045, .028, .055))))

    def set(self, t, look=(0, 0), k=1., blink=9., sq=0.):
        self.E.scale = (self.s * k + .001, self.s * k + .001, self.s * k * (1 + sq) + .001)
        for y, p in self.Y:
            y.scale.z = .08 if 0 < blink < .13 else 1
            p.location = (.045 * look[0], -.07, .05 * look[1])

    def side(self, sd=-1):
        """Eyes on the flank (sd = -1: the side that looks at the camera when the wave runs to the right). Returns self."""
        for (y, _), x in zip(self.Y, (-.03, .22)):
            y.location, y.rotation_euler.z = (x, sd * .285, .40), (.30 if sd < 0 else PI - .30)
        return self
