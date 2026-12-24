"""The kit of film 44 «الصوت الذي دار حول الأرض»: a small flying taxi with wings of canvas, its meter, its two crew; the Sound, who shrinks from a house to a cup; the dusty painter; the island; the needles; towns on a round Earth.

Look: petrol and olive, mustard, apricot, coral, cream: a hand-coloured postcard of 1883. No pink, no light blue.
"""
import math
import random

try:
    import bpy
    import godwit as P
    import kit as K
    import lost as O
    import numpy as np
    import oklo as OK
    import rogue as U
    import strata as S0
    import taiga as A
    import villa as V
    from mathutils import Matrix, Vector                                                              # noqa: F401
    from milpa import glow
    from post import CREAM, INK, LEATHER, hb, keylight                                                # noqa: F401
    from rogue import IRON, ball, cyl, ease, lerp, mat, ring, seg
    from strata import Eyes, _dye
    A.SKY.update({
        "morn44": ((.105, .100, .070), [(0, (.020, .085, .075)), (.27, (.98, .66, .28)), (.42, (.60, .62, .34)), (.7, (.10, .34, .27)), (1, (.03, .19, .17))], (5, -4, 6), 2.6, (1, .88, .62)),
        "ash44": ((.080, .062, .042), [(0, (.06, .045, .030)), (.27, (.62, .30, .10)), (.45, (.24, .15, .085)), (1, (.065, .050, .038))], (-5, -3, 5), 1.5, (1, .72, .42)),
        "nit44": ((.040, .050, .038), [(0, (.006, .030, .028)), (.27, (.10, .15, .095)), (.45, (.020, .070, .058)), (1, (.003, .018, .018))], (-4, -4, 7), .9, (.92, .95, .66)),
        "town44": ((.080, .072, .045), [(0, (.10, .060, .025)), (.27, (.80, .50, .18)), (.42, (.40, .36, .17)), (.7, (.07, .20, .15)), (1, (.02, .10, .085))], (-5, -3, 5), 1.6, (1, .80, .48)),
        "wide44": ((.115, .110, .074), [(0, (.030, .13, .11)), (.27, (.86, .78, .44)), (.40, (.34, .55, .37)), (.7, (.06, .30, .24)), (1, (.02, .17, .15))], (4, -4, 7), 2.6, (1, .92, .68)),
        "spc44": ((.040, .040, .030), [(0, (.002, .010, .010)), (.5, (.004, .022, .020)), (1, (.002, .010, .011))], (-6, -5, 4), 2.2, (1, .86, .56)),
        "sun44": ((.115, .070, .036), [(0, (.10, .035, .012)), (.27, (1.0, .42, .070)), (.36, (.86, .17, .040)), (.50, (.52, .33, .085)), (.72, (.11, .24, .11)), (1, (.02, .10, .085))], (3, 8, 2.2), 2.2, (1, .60, .26)),
        "grey44": ((.085, .080, .062), [(0, (.10, .090, .062)), (.27, (.50, .45, .30)), (.5, (.30, .29, .20)), (1, (.12, .13, .10))], (4, -4, 6), 1.6, (1, .90, .70))})
except ImportError:                                                 # finish.py reads scene files outside Blender
    pass
PI = math.pi


def MUST():
    return K.pbr("t_mus", (.72, .37, .030), .22, coat=1., bump=.06, bscale=20)


def CANV():
    return K.pbr("t_cnv", (.70, .58, .34), .85, bump=.5, bscale=60, sss=.25)


def PETR():
    return K.pbr("t_pet", (.018, .100, .092), .35, coat=.6)


def SEA44(n=0):
    return K.pbr("t_sea%d" % (n % 3), ((.018, .120, .105), (.010, .050, .048), (.12, .060, .022))[n % 3], .07, coat=1., bump=.25, bscale=5, col2=((.050, .22, .165), (.018, .080, .068), (.30, .13, .040))[n % 3], cscale=1.4)


def LAVA(n=0):
    return K.pbr("t_lav%d" % (n % 2), ((.060, .046, .034), (.100, .066, .040))[n % 2], .95, bump=1.2, bscale=5, col2=((.120, .078, .046), (.16, .105, .060))[n % 2], cscale=1.6)


# ---------------------------------------------------------------- the crew
def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad the navigator: a coral-red jumper, olive trousers, a cream scarf."""
    z = U.ziad(loc, rot)
    _dye((("z_c25", (.46, .095, .030), (.35, .065, .020)), ("z_o25", (.075, .080, .034), (.050, .055, .024)), ("v_scf", (.66, .54, .30), (.54, .42, .22))))
    return z


def burghi(cap=True, bow=True):
    """Burghi the driver: a petrol cap with a brass badge and a shiny peak, driving goggles above it, a mustard bow tie."""
    b = P.burghi(cap=False, pillow=False)
    H_, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    if cap:
        h = K.empty("tcp", (0, .06, .322), H_)
        h.rotation_euler = (-.24, .05, 0)
        V.lathe("tcp", [(.272, -.02), (.285, .0), (.285, .055), (.345, .115), (.335, .150), (.22, .180), (0, .186)], PETR(), h, n=70, sy=1.06)
        V.lathe("tcp", [(.288, .004), (.293, .008), (.293, .046), (.288, .050)], LEATHER(), h, n=70, sy=1.06)
        a, c = np.meshgrid(np.linspace(-1.15, 1.15, 30), np.linspace(0, 1, 8))
        r = .285 + .17 * c * np.cos(a * 1.1).clip(0, 1) ** .5
        K.mesh("tcp", np.stack([r * np.sin(a), -1.06 * r * np.cos(a), .010 - .055 * c], -1).reshape(-1, 3), OK.grid(30, 8), K.pbr("t_pk", (.020, .018, .014), .12, coat=1.), h).modifiers.new("s", "SOLIDIFY").thickness = .012
        cyl(O.BRASS(), h, (0, -.335, .088), .040, .014, (PI / 2 - .5, 0, 0))
        ball(CREAM(), h, (0, -.344, .090), (.020, .008, .020))
    if bow:
        for s in (-1, 1):
            ball(MUST(), B, (s * .075, -.185, .420), (.070, .030, .048), (0, s * .15, 0))
        ball(LEATHER(), B, (0, -.205, .420), (.024, .022, .028))
    return b


# ---------------------------------------------------------------- the taxi
class Taxi:
    """An open flying taxi, 2.7 long, nose at -y; floor .12 above its origin; two stand in front (x = -.33 Burghi, .33 Ziad, y = -.12), the passenger sits behind (0, .75).
    put(t, loc, yaw, pitch, roll, flap, spin, km, lamp): flap = how far the wings beat, km = what the meter shows."""

    def __init__(self, s=1., wings=True, meter=True, name="txi", bell_=True):
        E = self.E = K.empty(name, (0, 0, 0))
        E.scale = (s,) * 3
        m, br = MUST(), O.BRASS()
        ball(m, E, (0, -.88, .40), (.66, .62, .34))
        ball(m, E, (0, 1.12, .52), (.70, .46, .42))
        for q in (-1, 1):
            hb(m, E, (q * .66, .12, .44), (.065, 1.02, .30), bevel=.06)
            K.tube(name, [(q * .66, -.86, .765), (q * .67, .1, .775), (q * .66, 1.05, .80)], .030, br, E)
            for i in range(15):                                                           # the squares of a taxi
                hb(CREAM() if i % 2 else PETR(), E, (q * .729, -.80 + .128 * i, .52), (.004, .064, .042), bevel=0)
                hb(PETR() if i % 2 else CREAM(), E, (q * .729, -.80 + .128 * i, .436), (.004, .064, .042), bevel=0)
            ring(br, E, (q * .40, -1.36, .50), .125, .020, (PI / 2, 0, q * .12))
            ball(br, E, (q * .40, -1.30, .50), (.125, .09, .125))
            self.lm = glow("t_hl", (1, .80, .42), 2.4)
            ball(self.lm, E, (q * .40, -1.365, .50), (.108, .035, .108))
            for y in (-.72, .82):                                                         # small wheels
                ring(INK(), E, (q * .60, y, .10), .115, .040, (0, PI / 2, 0))
                cyl(br, E, (q * .60, y, .10), .05, .06, (0, PI / 2, 0))
        hb(LEATHER(), E, (0, .12, .14), (.62, 1.05, .025), bevel=.01)
        hb(LEATHER(), E, (0, .98, .50), (.58, .13, .20), bevel=.06)
        for i in range(7):                                                                # the grille, a small smile
            x = -.18 + .06 * i
            hb(br, E, (x, -1.47 + .55 * x * x, .36), (.010, .012, .085 - 1.2 * x * x), bevel=.004)
        K.tube(name, [(-.27, -1.43, .345), (0, -1.49, .245), (.27, -1.43, .345)], .016, br, E)
        self.W = []
        if wings:
            for q in (-1, 1):
                w = K.empty(name + "w", (q * .72, .10, .70), E)
                n, k = 26, 9
                a, c = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, k))
                x = q * 1.65 * a
                y = -.40 + .42 * a ** 2 + c * (.92 - .30 * a + .10 * np.abs(np.sin(PI * 4 * a)) * -1)
                zz = .10 * np.sin(PI * a) + .06 * np.sin(PI * c)
                K.mesh(name + "w", np.stack([x, y, zz], -1).reshape(-1, 3), OK.grid(n, k), CANV(), w).modifiers.new("s", "SOLIDIFY").thickness = .012
                K.tube(name + "w", [(q * 1.65 * f, -.40 + .42 * f * f, .10 * math.sin(PI * f) + .004) for f in np.linspace(0, 1, 12)], .030, br, w, None)
                for f in (.25, .5, .75, .99):
                    K.tube(name + "w", [(q * 1.65 * f, -.40 + .42 * f * f + g_ * (.92 - .30 * f), .10 * math.sin(PI * f) + .06 * math.sin(PI * g_) + .014) for g_ in (0, .33, .66, .97)], .013, br, w)
                self.W.append((q, w))
        self.PR = K.empty(name + "p", (0, 1.60, .56), E)
        cyl(br, self.PR, (0, 0, 0), .05, .10, (PI / 2, 0, 0))
        for i in range(3):
            o = ball(O.WOOD(1), self.PR, (.21 * math.cos(2.094 * i), .02, .21 * math.sin(2.094 * i)), (.21, .012, .050), (.0, -2.094 * i, 0))
            o.rotation_mode = "XYZ"
        self.M = None
        if meter:
            M = K.empty(name + "m", (0, -.98, .73), E)
            M.rotation_euler = (-.10, 0, 0)
            cyl(br, M, (0, 0, .02), .022, .18)
            hb(PETR(), M, (0, 0, .165), (.215, .070, .085), bevel=.025)
            hb(CREAM(), M, (0, -.067, .165), (.180, .006, .055), bevel=.006)
            hb(br, M, (.0, 0, .262), (.05, .02, .012), bevel=.004)
            self.F = K.empty(name + "f", (.232, 0, .20), M)                                # the little flag of the meter
            cyl(br, self.F, (0, 0, .05), .008, .11)
            hb(S0.TOM(), self.F, (.045, 0, .085), (.045, .004, .024), bevel=.002)
            self.M = U.number("0", .098, INK(), M, (0, -.076, .163), ext=.003)
        self.P = Puffs(16)

    def put(self, t, loc=(0, 3, 0), yaw=0., pitch=0., roll=0., flap=.25, spin=14., km=None, puff=True, speed=2.4):
        E = self.E
        E.location, E.rotation_euler = loc, (pitch, roll, yaw)
        for q, w in self.W:
            w.rotation_euler = (0, -q * (.10 + flap * math.sin(7 * t)), 0)
        self.PR.rotation_euler = (0, spin * t, 0)
        if self.M is not None:
            self.F.rotation_euler = (0, .15 * math.sin(5 * t), 0)
            if km is not None:
                s = str(int(km))
                if self.M.data.body != s:
                    self.M.data.body = s
        R_ = Matrix.Rotation(yaw, 3, "Z")
        self.P.put(t, Vector(loc) + R_ @ Vector((.45, 1.55, .45)), R_ @ Vector((0, speed, .15)), .20 if puff else 0)

    def ride(self, o, y=None):
        """Somebody stands in the taxi and goes wherever it goes: his own place is from now on measured in the taxi."""
        o.parent = self.E
        return o


class Puffs:
    """Round puffs that a machine leaves behind: put(t, from, way, size)."""

    def __init__(self, n=16, col=(.62, .54, .36), al=.75):
        m = K.pbr("t_pf%.2f" % col[0], col, 1., bump=.4, bscale=4, alpha=al, sss=.2)
        r = random.Random(3)
        self.o = [(ball(m, None, (0, 0, -9), .1), i / n, r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(.7, 1.3)) for i in range(n)]

    def put(self, t, p, v, s=.2):
        for o, q, a, b, k in self.o:
            f = (q + .8 * t) % 1
            if s <= 0:
                o.location = (0, 0, -9)
                continue
            o.location = Vector(p) + Vector(v) * f + Vector((.16 * a * f, .1 * b * f, .30 * f * f + .1 * b * f))
            o.scale = (max(.001, s * k * math.sin(PI * min(1, .12 + f * .9)) * (.4 + .9 * f)),) * 3


# ---------------------------------------------------------------- the passenger
class Boom:
    """The Sound: a huge soft bell of apricot jelly; rings of pressure run over it from the middle outwards; short arms, a small suitcase, honest eyes.
    put(t, loc, s, yaw, look, wide, blink, brow, jaw, amp, tilt, arms, clear): amp = how strong the rings are, jaw 0..1, clear = how much one can see through him 0..1."""

    def __init__(self, name="bom", case=True):
        E = self.E = K.empty(name, (0, 0, 0))
        n, m = 80, 46
        self.a, self.f = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
        self.mt = K.pbr("t_bom", (.84, .24, .045), .16, coat=1., sss=.28, col2=(.92, .40, .090), cscale=1.2, bump=.05)
        self.o = K.mesh(name, np.zeros((n * m, 3)), OK.grid(n, m), self.mt, E)
        self.Y = Eyes(E, (0, -.72, 1.06), 1.75, gap=.135, brow=K.pbr("t_bbr", (.30, .065, .020), .7))
        self.MO = ball(K.pbr("t_mth", (.11, .018, .010), .5), E, (0, -.80, .70), (.12, .05, .04))
        self.A = [K.tube(name + "a", [(0, 0, 0)] * 6, .070, self.mt, E, [1.2, 1., .9, .9, 1.1, .9]) for _ in range(2)]
        self.C = None
        if case:
            self.C = K.empty(name + "c", (0, 0, 0), E)
            hb(LEATHER(), self.C, (0, 0, -.17), (.20, .075, .135), bevel=.03)
            for x in (-.11, .11):
                hb(O.BRASS(), self.C, (x, 0, -.17), (.018, .079, .139), bevel=.006)
            K.tube(name + "c", [(-.07, 0, -.04), (-.05, 0, .02), (.05, 0, .02), (.07, 0, -.04)], .014, INK(), self.C)

    def put(self, t, loc=(0, 3, 0), s=1., yaw=0., look=(0, 0), wide=.9, blink=9., brow=.3, jaw=.1, amp=1., tilt=0., arms=(.3, .3), clear=0.):
        E, a, f = self.E, self.a, self.f
        E.location, E.scale, E.rotation_euler = loc, (max(.001, s),) * 3, (0, tilt, yaw)
        r = np.interp(f, [0, .02, .10, .30, .55, .78, .92, 1.], [0, .60, .80, .84, .74, .56, .32, 0.])
        dv = np.arccos(np.clip(-np.sin(a) * .9, -1, 1)) + 1.6 * np.abs(f - .5)              # rings that start on his belly
        w = .045 * amp * np.sin(9 * dv - 11 * t)
        w = w + .030 * amp * np.sin(23 * t) * np.cos(4 * a) * (1 - f)
        r = r * (1 + w)
        z = 1.62 * f * (1 + .03 * amp * math.sin(13 * t))
        A.put(self.o, np.stack([r * np.cos(a) * 1.05 + .05 * amp * np.sin(3 * f + 6 * t) * f, .92 * r * np.sin(a), z], -1).reshape(-1, 3))
        j = .012 * amp * math.sin(31 * t)
        self.Y.E.location = (.05 * amp * math.sin(3 * .66 + 6 * t) * .66 + j, -.655, 1.07)
        self.Y.put(look, wide, blink, brow)
        self.MO.location = (j, -.755 - .02 * jaw, .77)
        self.MO.scale = (.11 + .20 * jaw, .06, .022 + .24 * jaw)
        for q, o, u in zip((-1, 1), self.A, arms):
            p = []
            for k in range(6):
                g = k / 5
                p.append((q * (.72 + .42 * g), -.25 - .22 * g, .74 + (u - .35) * 1.1 * g + .05 * amp * math.sin(9 * t + 3 * g + q)))
            A.pts(o, p)
            if q == 1 and self.C is not None:
                self.C.location = p[-1]
                self.C.rotation_euler = (0, .12 * math.sin(5 * t), .2)
        self.mt.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 1 - .78 * clear


class Trip:
    """The usual company in the air: taxi, Burghi, Ziad, the Sound. put(t, lt, loc, yaw, ..., bm = dict for the Sound or None, bu = dict, zi = tuple) keeps everybody in place."""

    def __init__(self, T, boom=True, s=1., **k):
        self.T = T
        self.x = Taxi(s, **k)
        self.b, self.z = burghi(), ziad()
        self.m = Boom() if boom else None
        for o in (self.b, self.z) + ((self.m.E,) if boom else ()):
            o.parent = self.x.E

    def put(self, t, lt, loc=(0, 3.2, .35), yaw=.2, pitch=0., roll=0., flap=.25, km=None, puff=True, speed=2.4, bm=None, b=None, zl=(.30, -.36, 1.10, .2, .2), zr=(-.24, -.34, 1.04, -.1, .1), zk=None, bp=(-.35, -.16, 0), zp=(.37, -.10, 0), wob=1., spin=14.):
        from club import bu, zi
        roll, pitch = roll + .025 * wob * math.sin(1.7 * t), pitch + .020 * wob * math.sin(2.3 * t)
        self.x.put(t, Vector(loc) + Vector((0, 0, .03 * wob * math.sin(2.1 * t))), yaw, pitch, roll, flap, spin, km=km, puff=puff, speed=speed)
        q = dict(look=(0, 0), wide=1., brow=.4, arms=(1.25, 1.25), blink=lt - 1.)
        q.update(b or {})
        bu(self.T, t, lt, self.b, bp[0], bp[1], bp[2], z=.13, **q)
        self.z.location, self.z.rotation_euler = (zp[0], zp[1], .14), (0, 0, zp[2])
        q = dict(yaw=.0, brows=.7, blink=lt - .8)
        q.update(zk or {})
        zi(self.T, t, self.z, zl, zr, 1, **q)
        if self.m:
            q = dict(loc=(0, 1.0, .55), s=1.15, blink=lt - 1.4)
            if bm is None:
                q["loc"] = (0, 0, -30)
            else:
                q.update(bm)
            self.m.put(t, **q)


# ---------------------------------------------------------------- the second passenger
class Dusty:
    """The dust of the volcano: a walking cloud of olive-grey wool with slippers, a beret and a box of paints; .95 high.
    put(t, loc, yaw, look, wide, blink, brow, jaw, step, arm, s): arm = where his brush is (0 down .. 1 high)."""

    def __init__(self, name="dus", box_=True):
        E = self.E = K.empty(name, (0, 0, 0))
        m = [K.pbr("t_ds%d" % i, c, 1., bump=.9, bscale=6, sss=.15) for i, c in enumerate(((.34, .28, .19), (.42, .35, .23), (.27, .22, .15)))]
        r = random.Random(5)
        self.b = []
        for i in range(46):
            a, h = 2.4 * i, (i + .5) / 46
            R_ = .30 * math.sin(PI * (h * .86 + .10)) ** .7
            self.b.append((ball(m[i % 3], E, (0, 0, 0), .1), a, h, R_, r.uniform(.11, .17), r.random()))
        self.Y = Eyes(E, (0, -.40, .66), 1.0, gap=.105, lid=m[2], brow=K.pbr("t_dbr", (.12, .095, .060), .9))
        self.MO = ball(INK(), E, (0, -.42, .50), (.05, .03, .02))
        h = K.empty(name + "h", (.04, -.02, .955), E)
        h.rotation_euler = (-.10, .22, 0)
        ball(S0.TOM(), h, (0, 0, .035), (.24, .22, .060))
        cyl(S0.TOM(), h, (0, 0, .10), .012, .07)
        self.S = []
        for q in (-1, 1):
            f = K.empty(name + "s", (0, 0, 0), E)
            ball(U.TEAL(), f, (0, -.05, .04), (.085, .15, .045))
            ball(CREAM(), f, (0, -.13, .075), .030)
            self.S.append((q, f))
        self.AR = [K.tube(name + "a", [(0, 0, 0)] * 5, .050, m[1], E, [1.1, 1, 1, 1, 1.2]) for _ in range(2)]
        self.BR = K.empty(name + "b", (0, 0, 0), E)
        cyl(O.WOOD(1), self.BR, (0, 0, .10), .012, .34)
        cyl(O.BRASS(), self.BR, (0, 0, .28), .018, .05)
        ball(glow("t_tip", (1, .30, .05), .8), self.BR, (0, 0, .345), (.026, .026, .055))
        self.BX = None
        if box_:
            self.BX = K.empty(name + "x", (0, 0, 0), E)
            hb(O.WOOD(1), self.BX, (0, 0, -.12), (.15, .055, .10), bevel=.012)
            for i, c in enumerate(((.80, .13, .030), (.90, .42, .050), (.20, .34, .10), (.62, .52, .30))):
                ball(K.pbr("t_pt%d" % i, c, .3, coat=1.), self.BX, (-.09 + .06 * i, -.058, -.12), (.022, .010, .030))
            K.tube(name + "x", [(-.06, 0, -.02), (-.04, 0, .03), (.04, 0, .03), (.06, 0, -.02)], .010, LEATHER(), self.BX)

    def put(self, t, loc=(0, 3, 0), yaw=0., look=(0, 0), wide=.45, blink=9., brow=-.2, jaw=0., step=0., arm=.2, s=1.):
        E = self.E
        E.location, E.rotation_euler, E.scale = loc, (0, .04 * math.sin(2 * t), yaw), (s,) * 3
        for o, a, h, R_, q, p in self.b:
            k = 1 + .10 * math.sin(2.2 * t + 9 * p)
            o.location = ((R_ * k) * math.cos(a + .15 * t), .95 * R_ * k * math.sin(a + .15 * t), .14 + .74 * h)
            o.scale = (q * k,) * 3
        self.Y.put(look, wide, blink, brow)
        self.MO.scale = (.045 + .02 * jaw, .03, .012 + .055 * jaw)
        for q, f in self.S:
            g = math.sin(step * PI + (q > 0) * PI)
            f.location = (q * .13, -.03 + .12 * g * (step != 0), .05 * max(0, math.cos(step * PI + (q > 0) * PI)) * (step != 0))
        L_ = [(-.26 - .20 * f, -.14 - .22 * f, .56 + (.75 * arm - .22) * f) for f in np.linspace(0, 1, 5)]
        A.pts(self.AR[0], L_)
        self.BR.location, self.BR.rotation_euler = L_[-1], (.35, -.35 + .3 * math.sin(5 * t), 0)
        L_ = [(.26 + .16 * f, -.12 - .16 * f, .54 - .20 * f + .02 * math.sin(3 * t)) for f in np.linspace(0, 1, 5)]
        A.pts(self.AR[1], L_)
        if self.BX:
            self.BX.location, self.BX.rotation_euler = L_[-1], (0, .10 * math.sin(2.6 * t), .2)


# ---------------------------------------------------------------- the island
class Isle:
    """Krakatoa, about 3.2 high at s = 1: three peaks in a row on one green island; face = eyes on the big one. put(t, k): k = how much smoke."""

    def __init__(self, loc=(0, 16, 0), s=1., full=True, face=False, n=26, green=True):
        E = self.E = K.empty("isl", loc)
        E.scale = (s,) * 3
        gr = K.pbr("t_grn", (.065, .115, .040), .95, bump=1., bscale=7, col2=(.12, .17, .060), cscale=1.5)
        nx, ny = 120, 60
        x, y = np.meshgrid(np.linspace(-4.6, 4.6, nx), np.linspace(-2.6, 2.6, ny))
        self.top = [(-2.0, 0, 1.35), (-.35, .1, 1.75), (2.0, 0, 3.0)]
        h = np.zeros_like(x) - .4
        for i, (cx, cy, H_) in enumerate(self.top):
            if not full and i < 2:
                continue
            d = np.hypot(x - cx, (y - cy) * 1.15)
            q = H_ * np.exp(-(d / (.42 * H_ + .42)) ** 1.25) * 1.25
            q = np.where(d < .10 * H_ + .05, H_ * .80, np.minimum(q, H_))
            h = np.maximum(h, q - .12)
        h += .05 * np.sin(7 * x + 2 * y) * np.cos(5 * y) + .10 * np.sin(2.1 * x) * np.exp(-(y / 1.4) ** 2)
        if not full:                                                                      # the big one is cut in half: a cliff
            cut = np.clip((x - 1.72 - .10 * np.sin(5 * y)) / .10, 0, 1)
            h = np.where(cut < 1, -.4 + (h + .4) * cut, h)
        o = K.mesh("isl", np.stack([x, y, h], -1).reshape(-1, 3), OK.grid(nx, ny), LAVA(1), E)
        if green:
            o.data.materials.append(gr)
            hm = h[:-1, :-1].reshape(-1)
            sl = np.hypot(np.gradient(h, axis=1), np.gradient(h, axis=0))[:-1, :-1].reshape(-1)
            for i, p in enumerate(o.data.polygons):
                p.material_index = 1 if hm[i] < 1.0 and sl[i] < .13 else 0
        self.Y = Eyes(E, (2.0 if full else 2.52, -1.05, 1.45), 4.2, gap=.125, brow=LAVA(0)) if face else None
        r = random.Random(4)
        m = [K.pbr("t_smk%d" % i, c, 1., bump=.7, bscale=3, sss=.1) for i, c in enumerate(((.16, .115, .075), (.30, .20, .115), (.44, .27, .13)))]
        self.S = [(ball(m[(i // 3) % 3], E, (0, 0, -9), 1), (i % 3) if full else 2, (i // 3) / max(1, n // 3), 2.4 * i, r.uniform(.8, 1.25)) for i in range(n)]
        self.G = [ball(glow("t_vnt", (1, .28, .045), 2.6), E, (cx, cy, H_ * .80 - .04), (.10 * H_ + .02, .10 * H_ + .02, .03)) for i, (cx, cy, H_) in enumerate(self.top) if full or i == 2]

    def put(self, t, k=1., look=(0, 0), wide=.7, blink=9., brow=-.5, v=.16, big=None):
        for o, i, p, a, q in self.S:
            f = (p + v * t) % 1
            cx, cy, H_ = self.top[i]
            g = k * ((big or (1, 1, 1))[i])
            R_ = (.12 + .85 * f ** 1.3) * g * H_ / 2.4
            o.location = (cx + .55 * R_ * math.cos(a) + .5 * f * f * g, cy + .4 * R_ * math.sin(a), H_ * .82 + 3.4 * f * (.4 + .6 * g))
            s = (.16 + .62 * f) * q * g * H_ / 2.4 + .001
            o.scale = (s, s, .86 * s)
            o.rotation_euler = (a, .3 * t, 0)
        if self.Y:
            self.Y.put(look, wide, blink, brow)


# ---------------------------------------------------------------- the needles
class Needle:
    """A weather glass that writes: a brass drum with cream paper, a pen on a long arm; drum r .30, .62 high, faces -y.
    put(t, v, fn): v = how fast the drum turns; fn(s) = the height of the line (-1..1) written s seconds ago."""

    def __init__(self, loc=(0, 3, 0), s=1., rot=0., n=90, base=True):
        E = self.E = K.empty("ndl", loc)
        E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
        br = O.BRASS()
        if base:
            hb(O.WOOD(2), E, (.10, 0, .05), (.62, .40, .05), bevel=.02)
        cyl(CREAM(), E, (0, 0, .43), .30, .62, n=60)
        for zz in (.115, .745):
            cyl(br, E, (0, 0, zz), .315, .03, n=60)
        for i in range(5):
            ring(K.pbr("t_grd", (.50, .40, .22), .9), E, (0, 0, .23 + .10 * i), .3005, .0022)
        self.D = [hb(K.pbr("t_grd", (.50, .40, .22), .9), E, (0, 0, .43), (.0022, .0015, .29), bevel=0) for _ in range(12)]
        self.n = n
        self.L = K.tube("ndl", [(0, 0, 0)] * n, .0075, K.pbr("t_ink", (.40, .035, .012), .4), E)
        self.J = K.empty("ndj", (.56, -.10, .43), E)
        cyl(br, E, (.56, -.10, .30), .020, .46)
        self.T = K.tube("ndj", [(0, 0, 0)] * 3, .012, br, E, [1.2, 1, .5])
        cyl(br, self.J, (0, 0, 0), .05, .04, (PI / 2, 0, 0))
        for i in range(4):
            cyl(br, E, (.56, .16, .14 + .05 * i), .11 - .012 * (i % 2), .035)

    def put(self, t, fn, v=.55, pen=.55):
        """The pen stands at the angle pen (radians to the right of the front)."""
        P_ = []
        for i in range(self.n):
            a = 3.0 * i / (self.n - 1)
            P_.append((.306 * math.sin(pen - a), -.306 * math.cos(pen - a), .43 + .27 * max(-1, min(1, fn(a / v)))))
        A.pts(self.L, P_)
        q = P_[0]
        A.pts(self.T, [(.56, -.13, .43), ((q[0] + .56) / 2, (q[1] - .16) / 2 - .06, (q[2] + .43) / 2), q])
        for i, o in enumerate(self.D):
            a = (2 * PI * i / 12 - v * t) % (2 * PI)
            o.location = (.300 * math.sin(a), -.300 * math.cos(a), .43)
            o.rotation_euler = (0, 0, a)


# ---------------------------------------------------------------- towns, sea, Earth
def house(loc=(0, 0, 0), s=1., kind=0, rot=0., lit=1., par=None):
    """A narrow gabled house, about 2 high, front to -y."""
    E = K.empty("hse", loc, par)
    E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
    r = random.Random(kind)
    c = ((.62, .44, .20), (.46, .18, .075), (.70, .58, .36), (.24, .29, .17), (.56, .28, .10), (.36, .31, .20))[kind % 6]
    w, h = r.uniform(.42, .56), r.uniform(1.15, 1.75)
    m = K.pbr("t_hs%d" % (kind % 6), c, .9, bump=.5, bscale=10, col2=tuple(.82 * q for q in c), cscale=2.)
    rf = K.pbr("t_rf%d" % (kind % 3), ((.30, .080, .035), (.070, .085, .060), (.20, .10, .050))[kind % 3], .8, bump=1., bscale=16)
    hb(m, E, (0, 0, h / 2), (w, .45, h / 2), bevel=.015)
    g = r.uniform(.42, .60)
    K.mesh("hse", [(-w, -.45, h), (w, -.45, h), (0, -.45, h + g), (-w, .45, h), (w, .45, h), (0, .45, h + g)], [(0, 1, 2), (5, 4, 3)], m, E, smooth=False)
    for q in (-1, 1):
        K.mesh("hse", [(0, -.52, h + g + .04), (q * (w + .09), -.52, h - .06), (q * (w + .09), .52, h - .06), (0, .52, h + g + .04)], [(0, 1, 2, 3)], rf, E, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .05
    hb(rf, E, (w * .5, .1, h + g * .75), (.07, .07, .26), bevel=.01)
    wn = glow("t_win", (1, .66, .24), 1.7 * lit) if lit else K.pbr("t_wnd", (.045, .070, .055), .1, coat=1.)
    n = int(h / .48)
    for i in range(n):
        for q in (-1, 1):
            zz = .32 + .48 * i
            if i == 0 and q == 1:
                hb(O.WOOD(2), E, (.20, -.455, .24), (.10, .012, .24), bevel=.006)
                continue
            hb(CREAM(), E, (q * w * .45, -.455, zz), (.105, .012, .140), bevel=.004)
            hb(wn if r.random() < .75 else K.pbr("t_wnd", (.045, .070, .055), .1, coat=1.), E, (q * w * .45, -.466, zz), (.085, .006, .120), bevel=0)
            hb(CREAM(), E, (q * w * .45, -.474, zz), (.008, .004, .120), bevel=0)
    return E, h + g


def street(y=6., n=9, seed=1, x0=-5.2, s=1.15, lit=1., gap=.02, z=0.):
    """A row of houses."""
    r = random.Random(seed)
    x = x0
    H_ = []
    for i in range(n):
        k = r.randrange(60)
        w = random.Random(k).uniform(.42, .56)
        x += (w + gap) * s
        H_.append(house((x, y, z), s, k, 0, lit))
        x += (w + gap) * s
    return H_


def cobbles(size=(12, 9), y=3.5, col=(.20, .165, .105)):
    m = K.pbr("t_cob", col, .7, bump=2.2, bscale=7, col2=tuple(1.5 * q for q in col), cscale=5., kind="voronoi", coat=.2)
    return hb(m, None, (0, y, -.05), (size[0], size[1], .05), bevel=0)


class Sea:
    """The sea with a swell and with rings: put(t, rings) with rings = [(x, y, radius, height, width)]; at(x, y)."""

    def __init__(self, m=None, y=(-4, 46), x=(7, 34), n=(170, 190), amp=1., z=-.10):
        a, b = np.meshgrid(np.linspace(-1, 1, n[0]), np.linspace(0, 1, n[1]) ** 1.7)
        self.X, self.Y, self.a, self.z = a * (x[0] + x[1] * b), y[0] + (y[1] - y[0]) * b, amp, z
        self.o = K.mesh("tsea", np.zeros((n[0] * n[1], 3)), OK.grid(*n), m or SEA44(), None)
        self.t, self.R = 0., []

    def f(self, x, y):
        t = self.t
        w = self.a * (.050 * np.sin(1.3 * x + 1.7 * t) + .050 * np.sin(.9 * y - 1.4 * t + .5 * x) + .022 * np.sin(3.1 * x - 2.3 * y + 2.6 * t))
        for cx, cy, r, h, d in self.R:
            w = w + h * np.exp(-((np.hypot(x - cx, y - cy) - r) / d) ** 2)
        return self.z + w

    def put(self, t, rings=()):
        self.t, self.R = t, list(rings)
        A.put(self.o, np.stack([self.X, self.Y, self.f(self.X, self.Y)], -1).reshape(-1, 3))

    def at(self, x, y):
        return float(self.f(np.array(float(x)), np.array(float(y))))


LANDS = [(-1.75, .85, .55, .42), (-1.45, .55, .35, .30), (-1.05, -.25, .36, .55), (.25, .15, .45, .60), (.35, .95, .50, .30), (1.35, .85, .85, .45), (1.75, .45, .42, .30), (2.35, -.42, .36, .24), (.95, 1.10, .7, .25), (-.70, 1.25, .28, .18)]
HOME = (1.84, -.107)                                                                      # Krakatoa: 105.4 E, 6.1 S


class Earth:
    """A round Earth of radius r with golden lands; front = longitude 0 (faces -y). on(lo, la, h) = a point over it (in its own empty); ring(o, R, lo, la) lays a hoop round a point at the angle R."""

    def __init__(self, r=1., loc=(0, 0, 0), sea=None):
        E = self.E = K.empty("ert", loc)
        self.r = r
        ball(sea or K.pbr("t_glo", (.018, .115, .100), .16, coat=1., bump=.2, bscale=6, col2=(.035, .17, .13), cscale=1.4), E, (0, 0, 0), r * .985)
        n, k = 150, 74
        v = []
        for j in range(k):
            la = -PI / 2 + PI * j / (k - 1)
            for i in range(n):
                lo = -PI + 2 * PI * i / n
                h = max(1 - ((lo - a) / c) ** 2 - ((la - b) / d) ** 2 for a, b, c, d in LANDS) + .22 * math.sin(5 * lo + 3 * la) * math.sin(6 * la + 1)
                v.append(tuple(self.on(lo, la, .030 * max(0, min(1, 3.5 * h)) * r - .035 * r * (h <= 0))))
        F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k - 1) for i in range(n)]
        K.mesh("ert", v, F, K.pbr("t_lnd", (.50, .33, .100), .85, bump=.7, bscale=8, col2=(.24, .28, .10), cscale=1.6), E)

    def on(self, lo, la, h=0.):
        q = self.r + h
        return Vector((q * math.cos(la) * math.sin(lo), -q * math.cos(la) * math.cos(lo), q * math.sin(la)))

    def hoop(self, n=90, w=.02, m=None):
        return K.tube("hop", [(0, 0, 0)] * (n + 1), w * self.r, m or glow("t_hop", (1, .52, .12), 1.6), self.E), n

    def lay(self, hp, ang, lo=HOME[0], la=HOME[1], h=.04):
        """Puts a hoop round (lo, la) at the angular distance ang (0..pi)."""
        o, n = hp
        c = self.on(lo, la).normalized()
        u = c.cross(Vector((0, 0, 1))).normalized()
        w = c.cross(u)
        q = self.r * (1 + h)
        s = max(.004, math.sin(ang))
        A.pts(o, [q * (math.cos(ang) * c + s * (math.cos(2 * PI * i / n) * u + math.sin(2 * PI * i / n) * w)) for i in range(n + 1)])


def stars(n=260, seed=2, y=(18, 40)):
    r = random.Random(seed)
    m = glow("t_str", (1, .92, .66), 2.2)
    return [ball(m, None, (r.uniform(-26, 26), r.uniform(*y), r.uniform(-16, 20)), r.uniform(.015, .055)) for _ in range(n)]


def clouds(n=9, seed=1, box_=((-9, 9), (7, 22), (1.5, 6)), s=(.5, 1.3), col=(.78, .64, .38)):
    """Flat summer clouds of wool. Returns put(t, v)."""
    m = K.pbr("t_cl%.2f" % col[0], col, 1., bump=.5, bscale=3, sss=.5)
    r = random.Random(seed)
    C_ = []
    for _ in range(n):
        E = K.empty("cld", (0, 0, 0))
        k = r.uniform(*s)
        for i in range(8):
            ball(m, E, (k * r.uniform(-1.1, 1.1), k * r.uniform(-.3, .3), k * r.uniform(-.08, .25)), (k * r.uniform(.35, .7), k * r.uniform(.3, .5), k * r.uniform(.18, .36)))
        C_.append((E, r.uniform(*box_[0]), r.uniform(*box_[1]), r.uniform(*box_[2])))

    def put(t, v=(.3, 0)):
        w = box_[0][1] - box_[0][0]
        d = box_[1][1] - box_[1][0]
        for E, x, y, z in C_:
            E.location = (box_[0][0] + (x - box_[0][0] + v[0] * t) % w, box_[1][0] + (y - box_[1][0] + v[1] * t) % d, z)
    return put
