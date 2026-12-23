"""Kit of film 19: the forbidden island (Surtsey). A border post comedy on black lava.

Burghi is the officer of the border: a bottle green peaked cap with a vermilion band, gold shoulder boards, a whistle. Ziad: a mustard yellow oilskin and green rubber trousers.
Colours: black lava, emerald, vermilion, lemon sky, brass."""
import math
import random

import bpy
import cast as C
import clinic as M
import hotel as H_
import kit as K
import nerves as W
import numpy as np
import radio as D
import rain as R
import space3 as S3
import taiga as A
import villa as V
from mathutils import Matrix, Vector

PI = math.pi
seg, ease, lerp = K.seg, K.ease, K.lerp
mat = R.mat
CREAM, BRASS, BLACK, LEATH, WOOD, STEEL, PAPER, INK = A.CREAM, A.BRASS, A.BLACK, A.LEATH, A.WOOD, A.STEEL, A.PAPER, A.INK
LAVA = lambda: mat("i_la", (.017, .018, .017), .62, bump=1.6, bscale=11, col2=(.050, .046, .036), cscale=1.6)
TUFF = lambda: mat("i_tu", (.46, .25, .065), .92, bump=.9, bscale=7, col2=(.26, .13, .035), cscale=1.2)
GREEN = lambda: mat("i_gr", (.055, .26, .045), .72, bump=.4, bscale=26, col2=(.13, .34, .04), cscale=4)
OFFI = lambda: mat("i_of", (.018, .135, .070), .8, bump=.3, bscale=70)
VERM = lambda: mat("i_ve", (.70, .070, .012), .5, coat=.3)
YEL = lambda: mat("i_ye", (.90, .50, .020), .5, coat=.3)
GOLD = lambda: mat("i_go", (.95, .46, .085), .28, .85)
TOM = lambda: mat("i_to", (.52, .012, .004), .12, coat=1., sss=.15)
SURF = lambda: mat("i_su", (.74, .80, .62), .8, bump=.8, bscale=12)
HOT = lambda: K.pbr("i_ho", (1, .12, .004), .6, emit=(1, .075, .001), es=1.25)


# ---------------------------------------------------------------- the two
def burghi(cap=True):
    """The officer. The cap is the empty "ocap" (head space)."""
    b = C.robot()
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    if cap:
        E = officer(H)
        E.location, E.rotation_euler = (0, .02, .410), (-.08, .08, 0)
    for s in (-1, 1):
        o = K.prim("uv_sphere", "ep", GOLD(), B, loc=(s * .215, -.01, .405), scale=(.090, .080, .026), segments=34, ring_count=16)
        o.rotation_euler = (0, s * .45, 0)
        K.prim("cube", "ep", VERM(), B, loc=(s * .222, -.01, .430), rot=(0, s * .45, 0), scale=(.050, .018, .006), size=2, bevel=.004)
    K.tube("wh", [(-.12, -.18, .44), (-.07, -.285, .30), (0, -.318, .16), (.07, -.285, .30), (.12, -.18, .44)], .007, VERM(), B)
    K.prim("uv_sphere", "wh", GOLD(), B, loc=(0, -.335, .135), scale=(.030, .022, .026), segments=24, ring_count=14)
    K.prim("cube", "wh", GOLD(), B, loc=(.034, -.335, .150), scale=(.026, .010, .010), size=2, bevel=.004)
    return b


def officer(par=None, s=1.):
    """The peaked cap; origin = the rim, about .20 high, .27 radius."""
    E = K.empty("ocap", (0, 0, 0), par)
    E.scale = (s,) * 3
    V.lathe("oc", [(.250, .0), (.256, .02), (.256, .085), (.262, .09), (.345, .150), (.350, .172), (.31, .195), (.16, .212), (0, .215)], OFFI(), E, n=80, sy=.94)
    K.prim("cylinder", "oc", VERM(), E, loc=(0, 0, .046), scale=(1, .94, 1), radius=.262, depth=.056, vertices=80, bevel=.004)
    P = []
    for j in range(7):
        for i in range(31):
            a, q = PI * (1 + i / 30), j / 6
            P.append((.258 * math.cos(a) * (1 + .10 * q), .245 * math.sin(a) - .15 * q * abs(math.sin(a)) ** .8, .018 - .050 * q ** 1.5 * abs(math.sin(a))))
    K.mesh("oc", P, [(j * 31 + i, j * 31 + i + 1, (j + 1) * 31 + i + 1, (j + 1) * 31 + i) for j in range(6) for i in range(30)], BLACK(), E).modifiers.new("t", "SOLIDIFY").thickness = .012
    K.prim("cylinder", "oc", GOLD(), E, loc=(0, -.275, .120), rot=(PI / 2 - .5, 0, 0), radius=.044, depth=.016, vertices=8, bevel=.005)
    K.prim("uv_sphere", "oc", VERM(), E, loc=(0, -.284, .124), radius=.018, segments=20, ring_count=12)
    return E


def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad in a mustard oilskin with its hood down. S3.wear(z) after K.face() (club.zi does it)."""
    z = C.ziad(loc, rot)
    m, m2 = K.pbr("z_oil", (.72, .36, .015), .38, coat=.5, bump=.25, bscale=9, sss=.03), K.pbr("z_tr19", (.030, .115, .070), .5, coat=.3, bump=.2, bscale=20)
    for o in bpy.data.objects:
        if o.type != "MESH":
            continue
        n = o.name.lower()
        if "shirt" in n or any(k in n for k in ("pant", "trouser", "jean")):
            for sl in o.material_slots:
                sl.material = m if "shirt" in n else m2
        if "snow_body" in n:
            o.data.materials.append(m)
            k = len(o.data.materials) - 1
            for p in o.data.polygons:
                if .14 < abs(p.center.x) < .60 and p.center.z > .9:
                    p.material_index = k
    bpy.context.view_layer.update()
    E = K.empty("zho", (0, 0, 0))
    K.prim("torus", "zh", m, E, loc=(0, .020, .0), rot=(.30, 0, 0), scale=(1.10, 1.02, 1.), major_radius=.105, minor_radius=.034, major_segments=60)
    K.prim("uv_sphere", "zh", m, E, loc=(0, .125, -.03), rot=(-.4, 0, 0), scale=(.125, .055, .115), segments=40, ring_count=22)
    for s in (-1, 1):
        K.tube("zh", [(s * .035, -.100, -.01), (s * .040, -.135, -.09), (s * .034, -.150, -.17)], .006, CREAM(), E)
        K.prim("uv_sphere", "zh", VERM(), E, loc=(s * .034, -.152, -.18), radius=.012, segments=16, ring_count=10)
    S3.HATS[z.name] = (E, z.pose.bones["FK-Head"].matrix.inverted() @ Matrix.Translation((0, -.004, 1.478)))
    return z


# ---------------------------------------------------------------- skies
A.SKY.update({
    "mist": ((.085, .100, .070), [(0, (.14, .18, .10)), (.28, (.50, .55, .32)), (.40, (.44, .52, .32)), (.65, (.17, .33, .24)), (1, (.05, .19, .16))], (-8, -3, 8), 1.7, (1, .88, .60)),
    "lemon": ((.105, .115, .060), [(0, (.20, .20, .07)), (.29, (.95, .72, .24)), (.38, (.74, .70, .30)), (.55, (.25, .50, .33)), (1, (.02, .22, .20))], (-9, -4, 7), 3.0, (1, .84, .48)),
    "sea": ((.080, .105, .080), [(0, (.10, .18, .12)), (.29, (.62, .70, .42)), (.45, (.18, .50, .40)), (.75, (.03, .27, .27)), (1, (.01, .14, .17))], (8, -5, 9), 3.2, (1, .90, .66)),
    "storm": ((.040, .055, .045), [(0, (.03, .05, .04)), (.29, (.22, .28, .17)), (.42, (.09, .16, .12)), (.7, (.03, .075, .065)), (1, (.010, .030, .032))], (-6, 6, 7), 1.0, (.80, 1, .72)),
    "fire": ((.030, .016, .009), [(0, (.05, .010, .003)), (.29, (.36, .070, .010)), (.36, (.24, .055, .012)), (.55, (.055, .030, .016)), (1, (.006, .014, .012))], (-7, 9, 6), .5, (1, .44, .14)),
    "pre": ((.022, .034, .030), [(0, (.02, .03, .02)), (.28, (.34, .20, .06)), (.34, (.20, .20, .09)), (.5, (.05, .12, .09)), (1, (.004, .032, .034))], (-9, 12, 3), .7, (1, .64, .30)),
})
air, key = A.air, A.key


# ---------------------------------------------------------------- land and water
def cones(x, y, s=1.):
    """The two dead craters of the island and a ridge, far behind the stage."""
    return s * (7.5 * math.exp(-(((x + 15) / 7) ** 2 + ((y - 34) / 7) ** 2)) - 3.2 * math.exp(-(((x + 15) / 2.6) ** 2 + ((y - 33) / 2.6) ** 2)) + 5.6 * math.exp(-(((x - 11) / 6) ** 2 + ((y - 38) / 6) ** 2)) - 2.4 * math.exp(-(((x - 11) / 2.2) ** 2 + ((y - 37) / 2.2) ** 2))
                + 1.6 * max(0, K.fbm(x * .16, y * .16, 7, 4)) * min(1, max(0, (y - 12) / 10)))


def lava(size=(90, 70), y=30, amp=.16, seed=6, m=None, n=260, up=cones, look=None, k=1., stones=70, clear=1.2, box=(-8, 8, .5, 18)):
    """A plain of black lava; returns h(x, y). up(x, y): more height. Loose stones stay clear of the stage (|x| < clear, y < 4)."""
    if look:
        air(look, k)
    h = lambda x, y_: amp * K.fbm(x * .8, y_ * .8, seed, 5) + .6 * amp * abs(K.fbm(x * 2.2, y_ * 2.2, seed + 2, 3)) + (up(x, y_) if up else 0)
    K.terrain("lv", m or LAVA(), size, n, lambda a, b: h(a, b + y), None).location = (0, y, 0)
    q = random.Random(seed)
    for i in range(stones):
        a, b = q.uniform(box[0], box[1]), q.uniform(box[2], box[3])
        if abs(a) < clear and b < 4:
            continue
        s = q.uniform(.07, .34)
        M.chunk(None, s, i, m or LAVA(), .5, 3).location = (a, b, h(a, b) + s * .15)
    return h


def sea(amp=.22, col=(.012, .085, .062), n=190, y0=-4., look=None, k=1., w=6., rough=.10):
    """A sea with real waves; returns tick(t), h(x, y, t)."""
    if look:
        air(look, k)
    X, Y = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, n))
    X = X * (w + 55 * Y ** 1.6)
    Y = y0 + 95 * Y ** 1.9
    SE = M.sheet("se", n, n, lambda a, b_: (0, 0, 0), K.pbr("sea19%.2f" % col[1], col, rough, coat=1., bump=.35, bscale=2.5), None)

    def h(x, y, t):
        return amp * (np.sin(x * .9 + t * 1.3) * .5 + np.sin(y * 1.1 - t * 1.6 + .5 * np.sin(x * .5)) * .6 + .25 * np.sin(x * 2.3 + y * 1.7 + t * 2.3))

    def tick(t):
        A.put(SE, np.column_stack([X.ravel(), Y.ravel(), h(X, Y, t).ravel()]))
    tick.o = SE
    return tick, h


class Volcano:
    """The young island at c: a black cone in the sea with a crater; black fingers of ash, white steam at its feet, bombs in arcs. act(lt, grow 0..1, ash, bombs)."""

    def __init__(self, c=(0, 24, 0), s=1., n=17000, steam=6000, bombs=700, cone=True, seed=3, lit=1500, m=None):
        self.c, self.s = Vector(c), s
        self.K = None
        if cone:
            def f(x, y):
                r = math.hypot(x, y) / s
                return s * (2.7 * math.exp(-(r / 3.2) ** 2) - 1.7 * math.exp(-(r / .9) ** 2) + .38 * K.fbm(x / s, y / s, 5, 4) * math.exp(-(r / 5) ** 2) - .35)
            self.K = K.terrain("is", m or LAVA(), (17 * s, 17 * s), 160, f, None)
        self.A = W.Dots(n, (.075, .058, .042), .0, "ash")
        self.S = W.Dots(steam, (.62, .56, .38), .18, "stm") if steam else None
        self.B = W.Dots(bombs, (1, .16, .008), 1.5, "lvb") if bombs else None
        self.n, self.ns, self.nb = n, steam, bombs
        self.f = (9000 / max(n, 1)) ** .42
        self.d = np.random.default_rng(seed).random((max(n, steam, bombs), 6))
        self.L = K.light("POINT", self.c + Vector((0, -1.2 * s, 3.2 * s)), lit * s * s, (1, .34, .06), .6)
        self.e = lit * s * s

    def act(self, lt, grow=1., ash=1., bombs=1., steam=1., lean=1.6):
        c, s, d = self.c, self.s, self.d
        if self.K:
            self.K.location = c + Vector((0, 0, s * lerp(-2.7, -.1, grow)))
        q = d[:self.n]
        g = (q[:, 0] + lt * .28) % 1
        a = 6.283 * q[:, 1]
        r = (.35 + 2.4 * g ** .8) * np.sqrt(q[:, 2])
        j = np.floor(q[:, 5] * 5) - 2
        P = np.column_stack([r * np.cos(a) + j * .9 * g + lean * g * g, r * np.sin(a) * .8, 1.0 * grow + (9.5 - .8 * np.abs(j)) * ash * g ** .75 + .25 * np.sin(a * 3 + 9 * g)])
        self.A.set(np.array(c) + s * P, s * self.f * (.05 + .21 * g * (.4 + q[:, 3])) * np.minimum(1, (1 - g) * 5) * (ash > 0) + 1e-5)
        if self.S:
            q = d[:self.ns]
            g = (q[:, 0] + lt * .22) % 1
            a = 6.283 * q[:, 1]
            r = 3.4 + 1.8 * q[:, 2] + 1.4 * g
            self.S.set(np.array(c) + s * np.column_stack([r * np.cos(a) + 1.5 * g, r * np.sin(a), .1 + 1.9 * g * (.4 + q[:, 3])]), s * steam * (.012 + .075 * g) * (1 - g) * (.5 + q[:, 4]) + 1e-5)
        if self.B:
            q = d[:self.nb]
            g = (q[:, 0] + lt * .42) % 1
            tt = g * 2.1
            a = 6.283 * q[:, 1]
            z = 1.5 * grow + (3.6 + 3.2 * q[:, 3]) * tt - 3.1 * tt * tt
            self.B.set(np.array(c) + s * np.column_stack([(.2 + 2.0 * q[:, 2] * tt) * np.cos(a), (.2 + 1.6 * q[:, 2] * tt) * np.sin(a), np.maximum(-1, z)]), s * bombs * (.02 + .085 * q[:, 4] ** 2) * (1 - .5 * g) + 1e-5)
        self.L.data.energy = self.e * max(bombs, .15 * ash) * (1 + .35 * math.sin(lt * 9) * math.sin(lt * 5.3))


def steam(n=1800, vents=((-4, 9), (3, 12), (6, 7)), col=(.46, .42, .28), seed=5, h=2.6, w=.35):
    """Thin steam out of the ground; returns set(lt)."""
    O = W.Dots(n, col, .08, "stv")
    q = np.random.default_rng(seed).random((n, 5))
    v = np.array([(a[0], a[1], a[2] if len(a) > 2 else 0) for a in vents], float)[(q[:, 1] * len(vents)).astype(int)]

    def f(lt, k=1.):
        g = (q[:, 0] + lt * .20) % 1
        O.set(np.column_stack([v[:, 0] + (.15 + 1.4 * g) * w * (q[:, 2] - .5) * 2 + .5 * g * np.sin(lt * .8 + v[:, 0]), v[:, 1] + w * (q[:, 3] - .5), v[:, 2] + h * g]), k * (.006 + .026 * g) * (1 - g) * (.4 + q[:, 4]) + 1e-5)
    return f


# ---------------------------------------------------------------- the border
class Barrier:
    """The barrier: a post with a counterweight and a pole of L metres to +x, red and yellow. set(a): a = 0 closed, PI/2 open. .P = pole (empty at the hinge)."""

    def __init__(self, loc=(0, 0, 0), L=2.4, rot=0., par=None, post=True, h=1.0, broken=False):
        E = self.E = K.empty("bar", loc, par)
        E.rotation_euler.z = rot
        if post:
            K.prim("cube", "bp", OFFI(), E, loc=(0, .10, h / 2), scale=(.085, .075, h / 2 + .02), size=2, bevel=.02)
            K.prim("cube", "bp", GOLD(), E, loc=(0, .10, h + .04), scale=(.10, .09, .025), size=2, bevel=.01)
        P = self.P = K.empty("bpo", (0, 0, h - .08), E)
        n = max(1, round(L / .30))
        for i in range(n):
            K.prim("cylinder", "bs", (VERM if i % 2 == 0 else YEL)(), P, loc=((i + .5) * L / n, 0, 0), rot=(0, PI / 2, 0), radius=.046, depth=L / n - .002, vertices=36, bevel=.003)
        if post:
            K.prim("cylinder", "bs", BLACK(), P, loc=(0, 0, 0), rot=(PI / 2, 0, 0), radius=.070, depth=.13, vertices=36, bevel=.01)
            K.prim("cube", "bs", VERM(), P, loc=(-.16, 0, 0), scale=(.13, .04, .04), size=2)
            K.prim("cube", "bs", BLACK(), P, loc=(-.36, 0, -.02), scale=(.10, .07, .13), size=2, bevel=.02)
        if broken:
            for i in range(5):
                a = i * 1.26
                K.prim("cone", "bs", YEL(), P, loc=(L + .03, .026 * math.cos(a), .026 * math.sin(a)), rot=(0, PI / 2, 0), radius1=.018, radius2=.002, depth=.10 + .05 * (i % 3), vertices=8)
        else:
            K.prim("cylinder", "bs", GOLD(), P, loc=(L, 0, 0), rot=(0, PI / 2, 0), radius=.052, depth=.05, vertices=36, bevel=.008)
        self.L = L

    def set(self, a=0.):
        self.P.rotation_euler.y = -a


def post(loc=(0, 0, 0), rot=0., par=None, lamp=True, s=1.):
    """The desk of the officer: a crate desk, a brass lamp, a pile of passports, an ink pad. Top at z .74."""
    E = K.empty("dsk", loc, par)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    for x, y, z_, sx, sy, sz in ((0, 0, .72, .62, .32, .022), (-.54, 0, .35, .05, .28, .35), (.54, 0, .35, .05, .28, .35), (0, -.27, .44, .50, .015, .22)):
        K.prim("cube", "dk", WOOD(), E, loc=(x, y, z_), scale=(sx, sy, sz), size=2, bevel=.012)
    K.prim("cylinder", "dk", GOLD(), E, loc=(0, -.29, .46), rot=(PI / 2, 0, 0), radius=.11, depth=.02, vertices=8, bevel=.01)
    K.prim("uv_sphere", "dk", VERM(), E, loc=(0, -.305, .46), scale=(.045, .012, .045), segments=30, ring_count=16)
    q = random.Random(4)
    for i in range(5):
        K.prim("cube", "dk", (VERM, OFFI, LEATH)[i % 3](), E, loc=(-.40 + .01 * i, .06, .752 + .022 * i), rot=(0, 0, q.uniform(-.5, .5)), scale=(.075, .10, .010), size=2, bevel=.004)
    if lamp:
        K.prim("cylinder", "dk", BRASS(), E, loc=(.44, .10, .752), radius=.075, depth=.02, vertices=40, bevel=.006)
        K.tube("dk", [(.44, .10, .75), (.47, .12, .95), (.40, .06, 1.08)], .010, BRASS(), E)
        o = V.lathe("dk", [(.02, .10), (.05, .09), (.13, 0), (.12, .0), (.04, .08)], OFFI(), E, n=40)
        o.location, o.rotation_euler = (.38, .04, 1.02), (0, .35, 0)
        K.prim("uv_sphere", "dk", K.pbr("i_bu", (1, .8, .4), .4, emit=(1, .70, .28), es=5), E, loc=(.38, .04, 1.05), radius=.032, segments=20, ring_count=12)
    return E


def passport(par=None, s=1., col=None, loc=(0, 0, 0)):
    """An open passport, faces -y, .30 x .20: a gold round and lines."""
    E = K.empty("pas", loc, par)
    E.scale = (s,) * 3
    for k in (-1, 1):
        e = K.empty("ps", (0, 0, 0), E)
        e.rotation_euler.z = k * .22
        K.prim("cube", "ps", (col or VERM)(), e, loc=(k * .076, .004, 0), scale=(.077, .003, .102), size=2, bevel=.002)
        K.prim("cube", "ps", PAPER(), e, loc=(k * .073, -.002, 0), scale=(.070, .002, .094), size=2)
        for i in range(4):
            K.prim("cube", "ps", INK(), e, loc=(k * .073, -.006, -.05 + .022 * i - (.0 if k > 0 else .02)), scale=(.052 - .012 * (i % 2), .001, .0035), size=2)
        if k > 0:
            K.prim("cylinder", "ps", GOLD(), e, loc=(k * .073, -.006, .055), rot=(PI / 2, 0, 0), radius=.024, depth=.003, vertices=30)
    return E


# ---------------------------------------------------------------- who comes
class Tomato:
    """One red tomato on its plant. act(lt, look, open_, mouth). .T = the fruit (empty), .E = the plant."""

    def __init__(self, loc=(0, 0, 0), s=1., plant=True, par=None, h=.78):
        G = GREEN()
        E = self.E = K.empty("tm", loc, par)
        E.scale = (s,) * 3
        if plant:
            K.tube("tm", [(0, 0, -.05), (.03, 0, .32 * h), (-.02, 0, .66 * h), (.05, 0, h)], .018, G, E, [1.4, 1.1, .9, .5])
            for i in range(9):
                e = K.empty("tl", (0, 0, .16 + .07 * i), E)
                e.rotation_euler.z = i * 2.4
                r = .30 - .015 * i
                K.tube("tl", [(0, 0, 0), (r * .5, 0, .06), (r, 0, .0)], .007, G, e)
                for k in range(5):
                    x = r * (.35 + .16 * k)
                    for q in (-1, 1):
                        K.prim("uv_sphere", "tl", G, e, loc=(x, q * .045, .05 - .10 * (x / r - .5) ** 2), rot=(0, 0, q * .7), scale=(.055, .026, .006), segments=16, ring_count=8)
        T = self.T = K.empty("to", (.10, -.16, .34) if plant else (0, 0, .11), E)
        o = K.prim("uv_sphere", "to", TOM(), T, scale=(.150, .150, .125), segments=70, ring_count=44)
        for v in o.data.vertices:
            c = v.co
            k = 1 + .035 * math.cos(5 * math.atan2(c.y, c.x)) * math.sqrt(max(0, 1 - min(1, (c.x ** 2 + c.y ** 2) / .0225)))
            v.co = Vector((c.x * k, c.y * k, c.z - .035 * math.exp(-((c.x ** 2 + c.y ** 2) / .0016)) * (c.z > 0)))
        for i in range(6):
            a = i * PI / 3
            K.tube("to", [(0, 0, .105), (.05 * math.cos(a), .05 * math.sin(a), .125), (.10 * math.cos(a), .10 * math.sin(a), .105)], .010, G, T, [1, 1, .1])
        K.tube("to", [(0, 0, .10), (-.02, .06, .20), (-.08, .15, .24)] if plant else [(0, 0, .10), (.01, .01, .15), (.03, .02, .18)], .010, G, T)
        self.Y = []
        for q in (-1, 1):
            e = K.empty("te", (q * .052, -.128, .030), T)
            K.prim("uv_sphere", "te", CREAM(), e, scale=(.040, .026, .044), segments=30, ring_count=18)
            p = K.prim("uv_sphere", "te", BLACK(), e, loc=(0, -.021, 0), scale=(.017, .009, .021), segments=20, ring_count=12)
            self.Y.append((e, p))
        self.M = K.prim("uv_sphere", "te", BLACK(), T, loc=(0, -.146, -.040), scale=(.018, .008, .006), segments=20, ring_count=12)

    def act(self, lt, look=(0, 0), open_=1., mouth=0., wob=1.):
        for e, p in self.Y:
            e.scale = (1, 1, max(.03, open_ * (.06 if lt % 3.1 < .12 else 1)))
            e.location.y = -.128 + .03 * (1 - open_)
            p.location.x, p.location.z = .016 * look[0], .014 * look[1]
        self.M.scale = (.018, .008, .006 + .022 * mouth) if open_ > .1 else (1e-4,) * 3
        self.T.rotation_euler = (0, .06 * wob * math.sin(lt * 3.1), .10 * wob * math.sin(lt * 1.7))
        self.E.rotation_euler.y = .03 * wob * math.sin(lt * 2.2)


class Gulls:
    """n gulls in the air. pos(i, t) -> (x, y, z, yaw); one mesh for the body, two for the wings. act(t)."""

    def __init__(self, n, pos, s=1., seed=2):
        q = random.Random(seed)
        w, g = K.pbr("guw", (.92, .88, .72), .7), K.pbr("gug", (.17, .17, .14), .7)
        self.pos, self.G = pos, []
        bm = wl = wr = None
        for i in range(n):
            E = K.empty("fg", (0, 0, 0))
            E.scale = (s * q.uniform(.85, 1.15),) * 3
            if bm is None:
                v = []
                for j in range(15):
                    f = j / 14
                    r = .085 * math.sin(PI * min(1, f * 1.02 + .02)) ** .7 * (1 - .35 * (f < .3)) + .004
                    for a in range(16):
                        v.append((r * math.cos(a * PI / 8), -.30 + .62 * f, r * .9 * math.sin(a * PI / 8) + .03 * (f < .3)))
                b = K.mesh("fb", v, [(j * 16 + a, j * 16 + (a + 1) % 16, (j + 1) * 16 + (a + 1) % 16, (j + 1) * 16 + a) for j in range(14) for a in range(16)], w, E)
                bm = b.data
                W_ = []
                for sd in (-1, 1):
                    u = [(0, -.10, 0), (sd * .34, -.17, .03), (sd * .80, -.02, 0), (sd * .52, .06, .015), (sd * .30, .08, .01), (0, .10, 0)]
                    e = K.empty("fw", (sd * .05, -.02, .03), E)
                    o = K.mesh("fw", u, [(0, 1, 4, 5), (1, 3, 4), (1, 2, 3)][::1], g, e, smooth=False)
                    o.modifiers.new("t", "SOLIDIFY").thickness = .012
                    W_.append((e, sd))
                wl, wr = [e.children[0] for e, _ in W_]
                K.prim("cone", "fb", K.pbr("guo", (.95, .42, .03), .4), E, loc=(0, -.34, .025), rot=(PI / 2, 0, 0), radius1=.022, radius2=.004, depth=.09, vertices=12)
                bk = E.children[-1]
            else:
                for src in (bm,):
                    o = bpy.data.objects.new("fb", src)
                    K.link(o, E)
                o = bpy.data.objects.new("fb", bk.data)
                K.link(o, E)
                o.location, o.rotation_euler, o.scale = bk.location, bk.rotation_euler, bk.scale
                W_ = []
                for sd, src in ((-1, wl), (1, wr)):
                    e = K.empty("fw", (sd * .05, -.02, .03), E)
                    o = bpy.data.objects.new("fw", src.data)
                    K.link(o, e)
                    o.modifiers.new("t", "SOLIDIFY").thickness = .012
                    W_.append((e, sd))
            self.G.append((E, W_, q.uniform(0, 6.28), q.uniform(6., 8.5)))

    def act(self, t):
        for i, (E, W_, p, f) in enumerate(self.G):
            x, y, z, a = self.pos(i, t)
            gl = .35 + .65 * max(0, math.sin(t * .8 + p))
            E.location, E.rotation_euler = (x, y, z + .05 * math.sin(t * f + p + 1.5) * gl), (.06, .18 * math.sin(t * .9 + p), a)
            for e, sd in W_:
                e.rotation_euler.y = -sd * (.12 + .62 * gl * math.sin(t * f + p))


def circle(n, c=(0, 8, 4.5), r=(2, 7), h=2.2, v=.35, seed=4):
    """Flight round a middle: pos for Gulls."""
    q = random.Random(seed)
    A_ = [(q.uniform(*r), q.uniform(0, 6.28), q.uniform(-h, h), q.uniform(.7, 1.3)) for _ in range(n)]

    def pos(i, t):
        R_, a, z, k = A_[i]
        b = a + v * k * t * 3 / R_ * 2
        return c[0] + R_ * math.cos(b), c[1] + R_ * math.sin(b), c[2] + z + .3 * math.sin(t * .6 + a), b + PI
    return pos


class Seal:
    """A seal on the beach, faces -y, 1.5 m long: big wet eyes, whiskers. act(t, look, lift 0..1, mouth). pup = white-gold and round."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1., pup=False):
        E = self.E = K.empty("sel", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        c = (.62, .50, .28) if pup else (.17, .15, .10)
        m = mat("sl%d" % pup, c, .42 if not pup else .9, bump=.3, bscale=30, col2=tuple(.55 * x for x in c), cscale=6, coat=0 if pup else .5)
        fat = 1.25 if pup else 1.
        v = []
        for j in range(30):
            f = j / 29
            r = .25 * fat * math.sin(PI * min(1, .12 + .88 * f)) ** .8 * (1 - .30 * f) + .012
            for a in range(30):
                an = a * PI / 15
                z = r * .86 * math.sin(an)
                v.append((r * math.cos(an), -.35 + 1.35 * f, max(.015, r * .72 + z)))
        K.mesh("sl", v, [(j * 30 + a, j * 30 + (a + 1) % 30, (j + 1) * 30 + (a + 1) % 30, (j + 1) * 30 + a) for j in range(29) for a in range(30)], m, E)
        for q in (-1, 1):
            K.prim("uv_sphere", "sl", m, E, loc=(q * .09, 1.10, .07), rot=(0, 0, -q * .4), scale=(.055, .19, .022), segments=26, ring_count=14)
            K.prim("uv_sphere", "sl", m, E, loc=(q * .27 * fat, .02, .06), rot=(0, q * .3, q * .7), scale=(.060, .17, .028), segments=26, ring_count=14)
        H = self.H = K.empty("slh", (0, -.30, .30), E)
        K.prim("uv_sphere", "sl", m, H, loc=(0, .04, -.05), scale=(.185 * fat, .24, .20), segments=44, ring_count=26)
        K.prim("uv_sphere", "sl", m, H, loc=(0, -.12, .07), scale=(.155, .165, .145), segments=44, ring_count=26)
        for q in (-1, 1):
            K.prim("uv_sphere", "sl", m, H, loc=(q * .040, -.255, .035), scale=(.052, .050, .042), segments=26, ring_count=16)
            K.prim("uv_sphere", "sl", BLACK(), H, loc=(q * .078, -.225, .115), scale=(.036, .026, .040), segments=26, ring_count=16)
            K.prim("uv_sphere", "sl", CREAM(), H, loc=(q * .078 + .010, -.249, .130), radius=.009, segments=12, ring_count=8)
            for i in range(4):
                K.tube("sl", [(q * .055, -.295, .035 - .012 * i), (q * .13, -.315, .045 - .022 * i), (q * .19, -.29, .035 - .032 * i)], .0025, CREAM(), H)
        K.prim("uv_sphere", "sl", BLACK(), H, loc=(0, -.298, .068), scale=(.026, .016, .016), segments=20, ring_count=12)
        self.M = K.prim("uv_sphere", "sl", mat("slm", (.30, .035, .015), .5), H, loc=(0, -.262, -.008), scale=(.030, .024, .006), segments=20, ring_count=12)

    def act(self, t, look=(0, 0), lift=0., mouth=0.):
        self.H.rotation_euler = (-.55 * lift + .04 * math.sin(t * 1.3) - .3 * look[1], .08 * math.sin(t * .9), .8 * look[0])
        self.H.location = (0, -.30, .30 + .12 * lift)
        self.M.scale = (.030, .024, .006 + .035 * mouth)
        self.E.scale.z = self.E.scale.x * (1 + .02 * math.sin(t * 1.7))


class Puffin:
    """A puffin, faces -y, .55 tall: a black tail coat, cream shirt, a bill in orange and yellow. act(t, look, mouth, step)."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1.):
        E = self.E = K.empty("pfn", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        b, w, o = BLACK(), CREAM(), mat("pfo", (.85, .20, .012), .4, coat=.4)
        K.prim("uv_sphere", "pf", b, E, loc=(0, .02, .23), rot=(.22, 0, 0), scale=(.125, .115, .175), segments=40, ring_count=26)
        K.prim("uv_sphere", "pf", w, E, loc=(0, -.030, .215), rot=(.16, 0, 0), scale=(.105, .092, .158), segments=40, ring_count=26)
        self.Wg = []
        for q in (-1, 1):
            e = K.empty("pfw", (q * .115, .02, .32), E)
            K.prim("uv_sphere", "pf", b, e, loc=(q * .012, .01, -.10), rot=(.15, 0, 0), scale=(.022, .065, .125), segments=26, ring_count=16)
            self.Wg.append((e, q))
            f = K.prim("cone", "pf", o, E, loc=(q * .055, -.05, .012), scale=(1, 1.3, .25), radius1=.055, radius2=.02, depth=.05, vertices=3)
            K.tube("pf", [(q * .05, .0, .10), (q * .055, -.02, .02)], .012, o, E)
        H = self.H = K.empty("pfh", (0, -.01, .40), E)
        K.prim("uv_sphere", "pf", b, H, loc=(0, .012, .055), scale=(.088, .090, .092), segments=36, ring_count=24)
        for q in (-1, 1):
            K.prim("uv_sphere", "pf", w, H, loc=(q * .036, -.030, .050), scale=(.056, .058, .064), segments=30, ring_count=20)
            K.prim("uv_sphere", "pf", BLACK(), H, loc=(q * .058, -.076, .070), scale=(.012, .010, .015), segments=18, ring_count=12)
            K.tube("pf", [(q * .040, -.082, .085), (q * .058, -.080, .093), (q * .076, -.066, .084)], .004, INK(), H)
        self.U = K.empty("pfu", (0, -.080, .050), H)
        self.D = K.empty("pfd", (0, -.080, .046), H)
        for P, z0, z1 in ((self.U, 0, .050), (self.D, 0, -.032)):
            for i, m in enumerate((INK(), YEL(), o)):
                y0, y1 = -.030 * i, -.030 * (i + 1) - .022 * (i == 2)
                k0, k1 = 1 - .22 * i, 1 - .22 * (i + 1) - .30 * (i == 2)
                vs = [(sx * .024 * k, y, z) for y, k in ((y0, k0), (y1, max(.05, k1))) for sx, z in ((-1, z0), (1, z0), (.35, z1 * k), (-.35, z1 * k))]
                K.mesh("pf", vs, [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], m, P, smooth=False)

    def act(self, t, look=(0, 0), mouth=0., step=0., flap=0.):
        self.H.rotation_euler = (-.4 * look[1], .06 * math.sin(t * 1.9), .9 * look[0])
        self.U.rotation_euler.x, self.D.rotation_euler.x = -.25 * mouth, .45 * mouth
        self.E.rotation_euler.y = .10 * step * math.sin(t * 9)
        for e, q in self.Wg:
            e.rotation_euler.y = -q * (.06 + flap * (.7 + .6 * math.sin(t * 22)))


def nest(loc=(0, 0, 0), r=.26, seed=2, par=None, eggs=3):
    """A nest of dry stalks with olive speckled eggs."""
    E = K.empty("nst", loc, par)
    q = random.Random(seed)
    for i in range(120):
        a, k = q.uniform(0, 6.28), q.uniform(.75, 1.12)
        z = q.uniform(-.03, .09)
        da = q.uniform(.5, 1.1)
        P = [(r * k * math.cos(a + da * f), r * k * math.sin(a + da * f), z + q.uniform(-.02, .02) + .03 * math.sin(f * 3)) for f in (0, .5, 1)]
        K.tube("ns", P, q.uniform(.005, .010), (GREEN, LEATH, YEL)[0 if i % 7 == 0 else 1 if i % 3 else 1]() if i % 2 else mat("i_st", (.50, .33, .10), .9), E)
    K.prim("uv_sphere", "ns", LEATH(), E, loc=(0, 0, .0), scale=(r * .9, r * .9, .045), segments=36, ring_count=12)
    for i in range(eggs):
        a = i * 2.1
        K.prim("uv_sphere", "ne", mat("i_eg", (.36, .36, .17), .6, bump=.1, bscale=20, col2=(.10, .070, .030), cscale=22), E, loc=(.085 * math.cos(a), .085 * math.sin(a), .085), rot=(1.2, 0, a), scale=(.055, .055, .075), segments=30, ring_count=20)
    return E


class Meadow:
    """Grass blades on the black ground inside a radius that grows: set(r, t). h(x, y) = ground."""

    def __init__(self, n=5000, c=(0, 9), R=8., h=None, seed=5, hgt=(.10, .30)):
        q = np.random.default_rng(seed).random((n, 6))
        r, a = R * np.sqrt(q[:, 0]), 6.283 * q[:, 1]
        self.x, self.y = c[0] + r * np.cos(a), c[1] + r * np.sin(a)
        self.r, self.q, self.h0 = r, q, hgt
        self.z = np.array([h(x, y) if h else 0 for x, y in zip(self.x, self.y)])
        self.n = n
        self.o = K.mesh("mdw", np.zeros((n * 5, 3)), [f for i in range(n) for f in ((i * 5, i * 5 + 1, i * 5 + 3, i * 5 + 2), (i * 5 + 2, i * 5 + 3, i * 5 + 4))], GREEN(), None, smooth=False)

    def set(self, r, t):
        q = self.q
        k = np.clip((r - self.r) / 1.2, 0, 1)
        H = (self.h0[0] + (self.h0[1] - self.h0[0]) * q[:, 2]) * k
        an = 6.283 * q[:, 3]
        w = (.012 + .014 * q[:, 4]) * k
        lx, ly = (.35 * H) * np.cos(an + 1.57) + .10 * H * np.sin(t * 1.9 + self.x * .8), (.35 * H) * np.sin(an + 1.57)
        cx, cy = np.cos(an) * w, np.sin(an) * w
        P = np.stack([np.stack([self.x - cx, self.y - cy, self.z - .02 * (k <= 0) - .01], 1), np.stack([self.x + cx, self.y + cy, self.z - .02 * (k <= 0) - .01], 1),
                      np.stack([self.x - cx * .8 + lx * .4, self.y - cy * .8 + ly * .4, self.z + H * .6], 1), np.stack([self.x + cx * .8 + lx * .4, self.y + cy * .8 + ly * .4, self.z + H * .6], 1),
                      np.stack([self.x + lx, self.y + ly, self.z + H], 1)], 1)
        A.put(self.o, P.reshape(-1, 3))


def sprout(loc=(0, 0, 0), s=1., par=None, flower=False):
    """The sea rocket: fleshy lobed leaves, small pale-yellow flowers. Returns (E, leaves): scale the leaves to let it grow."""
    E = K.empty("spr", loc, par)
    E.scale = (s,) * 3
    K.tube("sp", [(0, 0, -.04), (.01, 0, .08), (0, .01, .20)], .014, GREEN(), E, [1.2, 1, .6])
    lv = []
    for i in range(8):
        e = K.empty("spl", (0, 0, .03 + .022 * i), E)
        e.rotation_euler.z = i * 2.4
        L_ = .20 - .012 * i
        for k in range(6):
            f = (k + .6) / 6
            K.prim("uv_sphere", "sp", GREEN(), e, loc=(L_ * f, .018 * (-1) ** k * (1 if k < 5 else 0), .10 * f - .08 * f * f), rot=(0, -.2, .5 * (-1) ** k), scale=(.034, .018, .010), segments=16, ring_count=10)
        lv.append(e)
    if flower:
        for i in range(4):
            a = i * 1.57
            K.prim("uv_sphere", "sp", mat("i_fl", (.90, .72, .22), .6), E, loc=(.025 * math.cos(a), .025 * math.sin(a), .225), rot=(0, 0, a), scale=(.024, .015, .007), segments=16, ring_count=8)
        K.prim("uv_sphere", "sp", YEL(), E, loc=(0, 0, .228), radius=.010, segments=12, ring_count=8)
    return E, lv


def potato(par=None, r=.09, seed=1, loc=(0, 0, 0)):
    return_ = M.chunk(par, r, seed, mat("i_po", (.52, .31, .10), .85, bump=.4, bscale=20, col2=(.34, .18, .055), cscale=5), .78, 4)
    return_.location = loc
    return return_


def trawler(loc=(0, 0, 0), s=1., rot=0.):
    """The fishing boat, along x (bow at +x), 7 long, deck at z .75; green hull with a cream line, a cream wheel house with round windows, two masts, lamps. act(lt) sways nothing: move the empty."""
    E = K.empty("trw", loc)
    E.scale, E.rotation_euler.z = (s,) * 3, rot
    hull, crm, wd = mat("tr_h", (.020, .15, .085), .55, bump=.3, bscale=8, coat=.2), CREAM(), WOOD()
    v, n, m = [], 44, 17
    for j in range(n):
        q = 2 * j / (n - 1) - 1
        w = 1.02 * max(.02, 1 - max(0, q) ** 2.6 - .35 * max(0, -q) ** 4) ** .75
        top = .82 + .55 * max(0, q) ** 2.2 + .16 * max(0, -q) ** 2
        for i in range(m):
            a = PI * i / (m - 1)
            v.append((3.5 * q * (1 - .07 * math.sin(a) * (q > 0)), -w * math.cos(a) * (1 - .25 * math.sin(a) ** 3), top - (top + .55) * math.sin(a) ** .55))
    K.mesh("trh", v, [(j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i) for j in range(n - 1) for i in range(m - 1)], hull, E).modifiers.new("t", "SOLIDIFY").thickness = .06
    for i in (0, m - 1):
        K.tube("trh", [v[j * m + i] for j in range(0, n, 3)] + [v[(n - 1) * m + i]], .055, crm, E)
    dk = [(3.35 * (2 * j / 23 - 1), sd * .96 * max(.02, 1 - max(0, 2 * j / 23 - 1) ** 2.6) ** .75, .62 + .35 * max(0, 2 * j / 23 - 1) ** 2.2) for j in range(24) for sd in (-1, 1)]
    K.mesh("trd", dk, [(2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1) for j in range(23)], wd, E, smooth=False)
    K.prim("cube", "trc", crm, E, loc=(-1.35, 0, 1.18), scale=(.85, .62, .58), size=2, bevel=.06)
    K.prim("cube", "trc", VERM(), E, loc=(-1.35, 0, 1.80), scale=(.95, .72, .045), size=2, bevel=.02)
    g = K.pbr("tr_g", (1, .62, .22), .2, emit=(1, .56, .16), es=1.8)
    for x, y, r in ((-.48, 0, 1), (-.48, .34, 1), (-.48, -.34, 1), (-1.0, -.63, 0), (-1.7, -.63, 0), (-1.0, .63, 0), (-1.7, .63, 0)):
        K.prim("cylinder", "trw", g, E, loc=(x, y, 1.32), rot=(0, PI / 2, 0) if r else (PI / 2, 0, 0), radius=.15, depth=.03, vertices=40)
        K.prim("torus", "trw", BRASS(), E, loc=(x, y, 1.32), rot=(0, PI / 2, 0) if r else (PI / 2, 0, 0), major_radius=.16, minor_radius=.022, major_segments=40)
    K.prim("cylinder", "trf", VERM(), E, loc=(-1.75, 0, 2.15), radius=.17, depth=.72, vertices=40, bevel=.02)
    K.prim("cylinder", "trf", BLACK(), E, loc=(-1.75, 0, 2.46), radius=.175, depth=.14, vertices=40, bevel=.02)
    for x, h in ((1.0, 3.3), (-2.6, 2.6)):
        K.tube("trm", [(x, 0, .6), (x, 0, h)], .045, wd, E, [1.2, .7])
        K.prim("uv_sphere", "trl", K.pbr("tr_l", (1, .8, .45), .3, emit=(1, .68, .26), es=6), E, loc=(x, 0, h + .05), radius=.07, segments=20, ring_count=12)
    for a, b in (((1.0, 0, 3.2), (3.4, 0, 1.4)), ((1.0, 0, 3.2), (-2.6, 0, 2.5)), ((-2.6, 0, 2.5), (-3.4, 0, .95)), ((1.0, 0, 2.2), (2.3, .1, 2.9))):
        K.tube("trr", [a, b], .012, BLACK(), E)
    K.tube("trr", [(1.0, 0, 1.5), (2.3, .1, 2.9)], .035, wd, E)
    q = random.Random(3)
    for i in range(16):                                                        # nets and floats
        K.prim("uv_sphere", "trn", (VERM, YEL, OFFI)[i % 3](), E, loc=(.15 + q.uniform(-.35, .5), q.uniform(-.5, .5), .74 + q.uniform(0, .16)), radius=.075, segments=18, ring_count=12)
    return E


class Baby:
    """The young island as a person: a black cone with two eyes, a crater that breathes. size = its height. act(lt, look, open_, mouth, hic); .top = the empty at the crater (for smoke)."""

    def __init__(self, loc=(0, 0, 0), s=1., par=None, m=None):
        E = self.E = K.empty("bby", loc, par)
        E.scale = (s,) * 3
        self.s = s
        K.terrain("by", m or LAVA(), (3.4, 3.0), 170, lambda x, y: 1.12 * math.exp(-(math.hypot(x, y) / .62) ** 2) - .42 * math.exp(-(math.hypot(x, y) / .19) ** 2) + .16 * K.fbm(x * 2.4, y * 2.4, 3, 5) * min(1, math.hypot(x, y) / .5) - .05, E)
        self.Y = []
        for q in (-1, 1):
            e = K.empty("bye", (q * .19, -.46, .56), E)
            K.prim("uv_sphere", "by", CREAM(), e, scale=(.150, .095, .165), segments=44, ring_count=28)
            p = K.prim("uv_sphere", "by", BLACK(), e, loc=(0, -.080, 0), scale=(.062, .030, .074), segments=30, ring_count=18)
            l = K.prim("uv_sphere", "by", LAVA(), e, loc=(0, .012, .10), scale=(.162, .108, .150), segments=40, ring_count=24)
            self.Y.append((e, p, l))
        self.M = K.prim("uv_sphere", "by", HOT(), E, loc=(0, -.66, .27), scale=(.10, .04, .02), segments=30, ring_count=16)
        self.top = K.empty("byt", (0, 0, .75), E)

    def act(self, lt, look=(0, 0), open_=1., mouth=0., hic=0.):
        b = .05 if lt % 3.3 < .13 else 1.
        for e, p, l in self.Y:
            p.location = (.045 * look[0], -.080, .045 * look[1])
            l.location.z = .10 + .17 * open_ * b - .02
        self.M.scale = (.10 - .02 * mouth, .04, .016 + .055 * mouth)
        self.E.scale = (self.s * (1 - .03 * hic), self.s * (1 - .03 * hic), self.s * (1 + .10 * hic + .015 * math.sin(lt * 3)))


def bell(par=None, loc=(0, 0, 0), s=1.):
    """The diving bell: brass, 1.9 high, a big round window to -y, floor open below. Origin = its lower rim."""
    E = K.empty("dvb", loc, par)
    E.scale = (s,) * 3
    prof = [(.92, 0), (.95, .02), (.90, .10), (.86, .9), (.74, 1.45), (.45, 1.78), (.12, 1.90), (0, 1.91)]
    n, m = 96, 44
    v = []
    for j in range(m):
        z = 1.905 * j / (m - 1)
        r = np.interp(z, [p[1] for p in prof], [p[0] for p in prof])
        for i in range(n):
            a = 2 * PI * i / n
            v.append((r * math.cos(a), r * math.sin(a), z))
    f = []
    for j in range(m - 1):
        for i in range(n):
            q = (j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i)
            c = [sum(v[k][d] for k in q) / 4 for d in range(3)]
            if c[1] < 0 and math.hypot(c[0], c[2] - .92) < .52:
                continue
            f.append(q)
    K.mesh("db", v, f, GOLD(), E).modifiers.new("t", "SOLIDIFY").thickness = .03
    K.prim("torus", "db", BRASS(), E, loc=(0, -.80, .92), rot=(PI / 2, 0, 0), major_radius=.54, minor_radius=.055, major_segments=80)
    for i in range(12):
        a = i * PI / 6
        K.prim("uv_sphere", "db", GOLD(), E, loc=(.54 * math.cos(a), -.865, .92 + .54 * math.sin(a)), radius=.026, segments=14, ring_count=10)
    for z, r in ((.06, .93), (1.46, .75)):
        K.prim("torus", "db", BRASS(), E, loc=(0, 0, z), major_radius=r, minor_radius=.03, major_segments=80)
    K.prim("torus", "db", STEEL(), E, loc=(0, 0, 2.02), rot=(PI / 2, 0, 0), major_radius=.12, minor_radius=.03, major_segments=40)
    K.prim("cylinder", "db", WOOD(), E, loc=(0, 0, .06), radius=.86, depth=.05, vertices=60)
    return E


class SeaGuy:
    """The sea in person: a green wave that stands up, curls over, has two sleepy eyes and foam for teeth. act(t, up 0..1, curl 0..1, open_ mouth 0..1, look). Faces -y; w = half width."""

    def __init__(self, loc=(0, 0, 0), s=1., w=3.2, foam=3600):
        E = self.E = K.empty("sgy", loc)
        E.scale = (s,) * 3
        self.w = w
        self.nx, self.nq = 90, 60
        self.X, self.Q = np.meshgrid(np.linspace(-1, 1, self.nx), np.linspace(0, 1, self.nq))
        m = K.pbr("sgm", (.010, .150, .090), .10, coat=1., bump=.45, bscale=3.2, sss=.05)
        self.S = M.sheet("sgy", self.nx, self.nq, lambda a, b: (0, 0, 0), m, E)
        self.F = W.Dots(foam, (.78, .82, .60), .22, "sgf", E)
        self.d = np.random.default_rng(6).random((foam, 5))
        self.Y = []
        for q in (-1, 1):
            e = K.empty("sge", (0, 0, 0), E)
            K.prim("uv_sphere", "sg", CREAM(), e, scale=(.30, .19, .33), segments=44, ring_count=28)
            p = K.prim("uv_sphere", "sg", BLACK(), e, loc=(0, -.16, 0), scale=(.115, .05, .14), segments=30, ring_count=18)
            l = K.prim("uv_sphere", "sg", m, e, loc=(0, .02, .2), scale=(.325, .215, .30), segments=40, ring_count=24)
            self.Y.append((e, p, l, q))
        self.M = K.prim("uv_sphere", "sg", K.pbr("sgo", (.004, .035, .024), .5), E, scale=(.8, .1, .1), segments=50, ring_count=30)
        self.T = [K.prim("cone", "sg", CREAM(), E, rot=(PI, 0, 0), radius1=.095, radius2=.012, depth=.26, vertices=24) for _ in range(9)]

    def prof(self, x, q, up, curl, t):
        """The wave at -1..1 across and 0..1 along its skin (0 = in front at the foot, .62 = crest, 1 = behind)."""
        env = np.exp(-(np.abs(x) / .72) ** 4)
        H = 3.4 * up * (.25 + .75 * env) * (1 + .06 * np.sin(x * 5 + t * 1.7)) + .04
        f = np.minimum(q / .62, 1)
        b = np.clip((q - .62) / .38, 0, 1)
        y = -.9 * (1 - f) ** 2 + .55 * np.sin(PI * f) * (.3 + curl) - 1.35 * curl * f ** 5 * env
        z = H * (np.sin(f * PI / 2) ** 1.25)
        z = z - .50 * curl * H * .3 * np.maximum(0, f - .86) / .14 * env
        y = y + b * (2.9 + 1.35 * curl * env) * b ** .5
        z = z * np.cos(b * PI / 2) ** 1.1
        return y + .04 * np.sin(x * 9 - t * 3 + q * 8), np.maximum(z, 0) + .03 * np.sin(x * 7 + t * 2.6 + q * 11)

    def act(self, t, up=1., curl=.4, open_=0., look=(0, 0), lids=.35):
        y, z = self.prof(self.X, self.Q, up, curl, t)
        A.put(self.S, np.column_stack([(self.X * self.w).ravel(), y.ravel(), z.ravel()]))
        d = self.d
        x = 2 * d[:, 0] - 1
        g = (d[:, 1] + t * .5) % 1
        q = .60 + .05 * (d[:, 2] - .5)
        fy, fz = self.prof(x, q, up, curl, t)
        self.F.set(np.column_stack([x * self.w, fy - .30 * g * d[:, 3], fz + .06 + (.35 * d[:, 3] - .5 * g) * g]), (.012 + .032 * d[:, 4] ** 2) * (1 - .7 * g) * min(1, .2 + up) + 1e-5)
        for e, p, l, s in self.Y:
            a = np.array([s * .125]), np.array([.42])
            ey, ez = self.prof(a[0], a[1], up, curl, t)
            e.location = (s * .125 * self.w, float(ey[0]) - .02, float(ez[0]))
            k = max(1e-3, min(1, up * 1.6))
            e.scale = (k,) * 3
            p.location = (.09 * look[0], -.16, .09 * look[1])
            l.location.z = .47 - .35 * lids
        my, mz = self.prof(np.array([0.]), np.array([.255]), up, curl, t)
        k = max(1e-3, min(1, up * 1.6))
        self.M.location, self.M.scale = (0, float(my[0]) + .05, float(mz[0])), (.95 * k, .16, (.05 + .46 * open_) * k)
        for i, c in enumerate(self.T):
            u = (i - 4) / 4.6
            c.location = (.95 * k * u, float(my[0]) - .10, float(mz[0]) + (.05 + .46 * open_) * k * math.sqrt(1 - u * u) - .10 * k)
            c.scale = (k, k, k * (.35 + .65 * open_))


def stool(loc=(0, 0, 0), s=1., par=None):
    """A folding chair of the border post: wood, a green cloth back. Seat at z .50; faces -y."""
    E = K.empty("stl", loc, par)
    E.scale = (s,) * 3
    K.prim("cube", "sl", OFFI(), E, loc=(0, 0, .50), scale=(.25, .23, .022), size=2, bevel=.012)
    K.prim("cube", "sl", OFFI(), E, loc=(0, .25, .92), rot=(-.12, 0, 0), scale=(.25, .018, .13), size=2, bevel=.012)
    for x in (-.24, .24):
        for a, b in (((x, .26, 0), (x, -.20, .50)), ((x, -.22, 0), (x, .22, .52)), ((x, .20, .48), (x, .27, 1.06))):
            K.tube("sl", [a, b], .020, WOOD(), E)
    return E


def flow(name="flw", scale=2.2, hot=1.25, crust=.52):
    """Slow lava: black plates of crust with glowing seams. Returns (material, run): run(offset, cool) moves the plates; cool 0 = all glowing, 1 = dead black."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    N, L_ = m.node_tree.nodes, m.node_tree.links
    N.clear()
    o, p = N.new("ShaderNodeOutputMaterial"), N.new("ShaderNodeBsdfPrincipled")
    tc, mp = N.new("ShaderNodeTexCoord"), N.new("ShaderNodeMapping")
    n1, v1 = N.new("ShaderNodeTexNoise"), N.new("ShaderNodeTexVoronoi")
    mx, rg, bp = N.new("ShaderNodeMixRGB"), N.new("ShaderNodeMapRange"), N.new("ShaderNodeBump")
    L_.new(tc.outputs["Object"], mp.inputs[0])
    n1.inputs["Scale"].default_value, n1.inputs["Detail"].default_value = scale * 1.3, 6
    L_.new(mp.outputs[0], n1.inputs["Vector"])
    mx.inputs[0].default_value = .22
    L_.new(mp.outputs[0], mx.inputs[1])
    L_.new(n1.outputs["Color"], mx.inputs[2])
    v1.feature = "DISTANCE_TO_EDGE"
    v1.inputs["Scale"].default_value = scale
    L_.new(mx.outputs[0], v1.inputs["Vector"])
    L_.new(v1.outputs["Distance"], rg.inputs["Value"])
    rg.inputs["From Min"].default_value, rg.inputs["From Max"].default_value = .0, .16
    rg.inputs["To Min"].default_value, rg.inputs["To Max"].default_value = hot, 0
    L_.new(rg.outputs[0], p.inputs["Emission Strength"])
    p.inputs["Emission Color"].default_value = (1, .070, .001, 1)
    p.inputs["Base Color"].default_value = (.020, .018, .016, 1)
    p.inputs["Roughness"].default_value = .55
    bp.inputs["Strength"].default_value = .9
    L_.new(v1.outputs["Distance"], bp.inputs["Height"])
    L_.new(bp.outputs[0], p.inputs["Normal"])
    L_.new(p.outputs[0], o.inputs[0])

    def run(d=(0, 0, 0), cool=0.):
        mp.inputs["Location"].default_value = d
        rg.inputs["From Max"].default_value = max(.004, lerp(.34, .02, cool))
        rg.inputs["To Min"].default_value = .72 * hot * max(0, 1 - max(0, cool - .75) * 4) * lerp(1.15, .9, cool)
    run()
    return m, run


def helmet(par=None, m=None):
    """A knight's helmet of black rock for the baby island (its space): dome, visor bar, a crest."""
    E = K.empty("hlm", (0, 0, 0), par)
    m = m or LAVA()
    v, f, n = [], [], 48
    for j in range(16):
        q = j / 15
        for i in range(n):
            a = 2 * PI * i / n
            r = .60 * math.cos(q * PI / 2 * .93) ** .55 + .03 * K.fbm(math.cos(a) * 3, math.sin(a) * 3 + q * 4, 3, 3)
            v.append((r * math.cos(a), r * math.sin(a) * .95, .66 + .56 * math.sin(q * PI / 2)))
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(15) for i in range(n)]
    K.mesh("hm", v, f, m, E).modifiers.new("t", "SOLIDIFY").thickness = .05
    K.prim("cube", "hm", m, E, loc=(0, -.62, .50), scale=(.038, .035, .22), size=2, bevel=.015)
    for i in range(9):
        a = -1.9 + .475 * i
        K.prim("uv_sphere", "hm", GOLD(), E, loc=(.63 * math.sin(a), -.60 * math.cos(a), .70), radius=.028, segments=18, ring_count=10)
    for i in range(7):
        K.prim("cone", "hm", VERM(), E, loc=(0, -.24 + .10 * i, 1.24 - .010 * (i - 2) ** 2), rot=(-.5 + .16 * i, 0, 0), scale=(.5, 1, 1), radius1=.085, radius2=.012, depth=.30, vertices=20)
    return E


def golden(size=(60, 46), y=20, seed=8, look="lemon", k=1.35, stones=26):
    """Walls and floor of golden tuff rock in the evening: layered like cake. Returns h(x, y)."""
    if look:
        air(look, k)

    def h(x, y_):
        a = .10 * K.fbm(x * .7, y_ * .7, seed, 5) + 6.5 * max(0, math.tanh((y_ - 7.5 - 1.6 * math.sin(x * .45 + 1)) * .55)) + 4.2 * max(0, math.tanh((abs(x + .4) - 5.4 - .8 * math.sin(y_ * .7)) * .8))
        q = a % .42
        return a if a < .4 else a - q + .42 * min(1, max(0, (q / .42 - .25) / .5)) ** 1.6
    K.terrain("gt", TUFF(), size, 300, lambda a, b: h(a, b + y), None).location = (0, y, 0)
    q = random.Random(seed)
    for i in range(stones):
        a, b = q.uniform(-5, 5), q.uniform(3.5, 7)
        s = q.uniform(.08, .36)
        M.chunk(None, s, i, TUFF(), .6, 3).location = (a, b, h(a, b) + s * .1)
    return h


def sole(x, y, L_=.30):
    """Depth 0..1 of a boot print: toe at +y, centre at 0, length L_."""
    f = y / L_ + .5
    if not 0 < f < 1:
        return 0.
    w = L_ * (.155 + .055 * math.sin((f - .45) * PI * 1.7)) * (1 - max(0, (f - .82) / .18) ** 2.4) ** .5 * (1 - max(0, (.12 - f) / .12) ** 2.4) ** .5
    c = L_ * .03 * math.sin(f * 3)
    e = min(1, max(0, (w - abs(x - c)) / (.05 * L_)))
    if .36 < f < .44:
        return .35 * e
    return e * (.72 + .28 * (math.sin(f * 62) > 0))


def fuse(E, name="fz"):
    """All meshes under the empty E as one mesh (in the space of E); removes them. Returns the mesh data."""
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    inv = E.matrix_world.inverted()
    V_, F_, MI, SM, ms = [], [], [], [], []
    todo = [o for o in E.children_recursive if o.type in ("MESH", "CURVE")]
    for o in todo:
        e = o.evaluated_get(dg)
        me = e.to_mesh()
        mx, k = inv @ o.matrix_world, len(V_)
        V_ += [tuple(mx @ v.co) for v in me.vertices]
        mt = o.material_slots[0].material if o.material_slots else None
        if mt not in ms:
            ms.append(mt)
        for p in me.polygons:
            F_.append(tuple(k + i for i in p.vertices))
            MI.append(ms.index(mt))
            SM.append(p.use_smooth)
        e.to_mesh_clear()
    me = bpy.data.meshes.new(name)
    me.from_pydata(V_, [], F_)
    for m in ms:
        me.materials.append(m)
    me.polygons.foreach_set("material_index", MI)
    me.polygons.foreach_set("use_smooth", SM)
    me.update()
    for o in reversed(E.children_recursive):
        bpy.data.objects.remove(o)
    return me


def mite(kind=0, bag=True):
    """A tiny passenger (1 = its height): 0 a springtail in green with a fork tail, 1 a round red mite, 2 a striped beetle child. With a suitcase. Returns fused mesh data; faces -y."""
    E = K.empty("mt", (0, 0, 0))
    c = (mat("mt0", (.16, .42, .06), .35, coat=.6), mat("mt1", (.62, .075, .015), .35, coat=.6), mat("mt2", (.80, .42, .03), .35, coat=.6))[kind]
    b = (.24, .20, .30) if kind == 0 else (.32, .29, .29) if kind == 1 else (.25, .23, .32)
    K.prim("uv_sphere", "mt", c, E, loc=(0, 0, .42), scale=b, segments=24, ring_count=16)
    if kind == 2:
        for i in range(3):
            K.prim("torus", "mt", OFFI(), E, loc=(0, 0, .30 + .12 * i), scale=(1, .92, 1), major_radius=(.235, .25, .225)[i], minor_radius=.022, major_segments=24, minor_segments=8)
    for q in (-1, 1):
        K.prim("uv_sphere", "mt", CREAM(), E, loc=(q * .095, -b[1] * .80, .56), scale=(.085, .06, .10), segments=16, ring_count=10)
        K.prim("uv_sphere", "mt", BLACK(), E, loc=(q * .095, -b[1] * .80 - .05, .56), scale=(.038, .02, .048), segments=12, ring_count=8)
        K.tube("mt", [(q * .06, -.05, .68), (q * .13, -.12, .86), (q * .20, -.20, .93)], .014, c, E)
        for j in range(3):
            K.tube("mt", [(q * .16, -.10 + .11 * j, .30), (q * .30, -.13 + .13 * j, .20), (q * .29, -.15 + .15 * j, .0)], .022, INK(), E)
    if kind == 0:
        for q in (-1, 1):
            K.tube("mt", [(0, .16, .28), (q * .05, .34, .16), (q * .08, .44, .05)], .02, c, E)
    if bag:
        k = (VERM, LEATH, OFFI)[kind]()
        K.prim("cube", "mt", k, E, loc=(.40, -.10, .17), scale=(.055, .15, .105), size=2, bevel=.02)
        K.tube("mt", [(.40, -.16, .27), (.40, -.10, .34), (.40, -.04, .27)], .014, GOLD(), E)
        K.tube("mt", [(.24, -.05, .40), (.36, -.09, .40), (.40, -.10, .33)], .022, INK(), E)
    me = fuse(E, "mite%d%d" % (kind, bag))
    bpy.data.objects.remove(E)
    return me


class Mites:
    """n passengers. pos(i, t) -> (x, y, z, yaw, size); they hop as they walk. act(t)."""

    def __init__(self, n, pos, bag=True, seed=5):
        q = random.Random(seed)
        me = [mite(k, bag) for k in range(3)]
        self.pos, self.O = pos, []
        for i in range(n):
            o = bpy.data.objects.new("mto", me[q.choice((0, 0, 1, 2))])
            K.link(o, None)
            self.O.append((o, q.uniform(0, 6.28), q.uniform(6.5, 9.5)))

    def act(self, t):
        for i, (o, p, f) in enumerate(self.O):
            x, y, z, a, s = self.pos(i, t)
            j = abs(math.sin(t * f + p))
            o.location, o.rotation_euler, o.scale = (x, y, z + .14 * s * j), (0, .10 * math.sin(t * f + p), a), (s, s, s * (.92 + .12 * j))


def raft(loc=(0, 0, 0), s=1., n=900, seed=3):
    """A floe of turf, 2.6 x 1.8: brown earth below, long green grass, a few stalks. Returns (E, wave(t))."""
    E = K.empty("rft", loc)
    E.scale = (s,) * 3
    o = K.prim("ico_sphere", "rf", mat("rfe", (.13, .070, .025), .95, bump=1.4, bscale=14), E, scale=(1, 1, 1), subdivisions=5, radius=1)
    for v in o.data.vertices:
        d = v.co.normalized()
        k = 1 + .22 * K.fbm(d.x * 2.4 + seed, d.y * 2.4, d.z * 2, 4)
        v.co = Vector((d.x * 1.3 * k, d.y * .9 * k, .10 + d.z * (.42 if d.z < 0 else .16)))
    q = np.random.default_rng(seed).random((n, 6))
    r, a = np.sqrt(q[:, 0]) * .98, 6.283 * q[:, 1]
    x, y = 1.28 * r * np.cos(a), .88 * r * np.sin(a)
    z = .10 + .15 * np.sqrt(np.maximum(0, 1 - r * r))
    g = K.mesh("rfg", np.zeros((n * 5, 3)), [f for i in range(n) for f in ((i * 5, i * 5 + 1, i * 5 + 3, i * 5 + 2), (i * 5 + 2, i * 5 + 3, i * 5 + 4))], GREEN(), E, smooth=False)

    def wave(t):
        H = .22 + .34 * q[:, 2]
        an = 6.283 * q[:, 3]
        w = .012 + .012 * q[:, 4]
        lx, ly = .45 * H * np.cos(an + 1.57) + .20 * H * np.sin(t * 2 + x * 2), .45 * H * np.sin(an + 1.57)
        cx, cy = np.cos(an) * w, np.sin(an) * w
        P = np.stack([np.stack([x - cx, y - cy, z], 1), np.stack([x + cx, y + cy, z], 1), np.stack([x - cx * .8 + lx * .4, y - cy * .8 + ly * .4, z + .6 * H], 1), np.stack([x + cx * .8 + lx * .4, y + cy * .8 + ly * .4, z + .6 * H], 1), np.stack([x + lx, y + ly, z + H], 1)], 1)
        A.put(g, P.reshape(-1, 3))
    wave(0)
    return E, wave


def hut(loc=(0, 0, 0), rot=0., s=1.):
    """The small house of the scientists: wood in officer green, a tin roof, a lit window, a bench; 2.6 wide, faces -y."""
    E = K.empty("hut", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    K.prim("cube", "ht", OFFI(), E, loc=(0, .9, .95), scale=(1.3, .9, .95), size=2, bevel=.03)
    for i in range(12):
        K.prim("cube", "ht", mat("i_o2", (.024, .17, .09), .8, bump=.3, bscale=40), E, loc=(-1.21 + .22 * i, -.012, .95), scale=(.012, .02, .93), size=2)
    for q in (-1, 1):
        K.prim("cube", "ht", VERM(), E, loc=(q * .74, .9, 2.16), rot=(0, q * .56, 0), scale=(.90, 1.08, .035), size=2, bevel=.01)
    for y in (0.0, 1.8):
        K.mesh("ht", [(-1.3, y, 1.88), (1.3, y, 1.88), (0, y, 2.66)], [(0, 1, 2)], OFFI(), E, smooth=False)
    K.prim("cube", "ht", K.pbr("i_wi", (1, .7, .3), .3, emit=(1, .55, .16), es=1.5), E, loc=(.55, -.03, 1.15), scale=(.30, .02, .28), size=2)
    for a, b, c, d in ((.55, 1.15, .32, .022), (.55, 1.15, .022, .30), (.55, 1.45, .36, .035), (.55, .85, .40, .035), (.21, 1.15, .035, .33), (.89, 1.15, .035, .33)):
        K.prim("cube", "ht", CREAM(), E, loc=(a, -.055, b), scale=(c, .02, d), size=2, bevel=.005)
    K.prim("cube", "ht", WOOD(), E, loc=(-.55, -.03, .85), scale=(.34, .025, .80), size=2, bevel=.01)
    K.prim("uv_sphere", "ht", GOLD(), E, loc=(-.32, -.075, .85), radius=.035, segments=20, ring_count=12)
    K.tube("ht", [(.85, 1.3, 2.1), (.85, 1.3, 2.85)], .07, STEEL(), E)
    return E


def tuber(n=5, r=.09, seed=1, par=None, loc=(0, 0, 0)):
    """A potato plant pulled out: leaves above, potatoes on roots below (origin = ground line)."""
    E, lv = sprout(loc, 1.25, par)
    q = random.Random(seed)
    for i in range(n):
        a = i * 2.4
        x, y, z_ = .16 * math.cos(a), .14 * math.sin(a), -.16 - .07 * (i % 3)
        K.tube("tr", [(0, 0, 0), (x * .6, y * .6, z_ * .5), (x, y, z_)], .008, CREAM(), E, [1, .8, .5])
        potato(E, r * q.uniform(.8, 1.15) / 1.25, i + seed, (x, y, z_ - .03))
    return E, lv


def torch_(par=None):
    """A hand torch along -y with a warm lens; origin = grip."""
    E = K.empty("tor", (0, 0, 0), par)
    K.prim("cylinder", "to", OFFI(), E, rot=(PI / 2, 0, 0), radius=.034, depth=.24, vertices=30, bevel=.006)
    K.prim("cone", "to", GOLD(), E, loc=(0, -.16, 0), rot=(-PI / 2, 0, 0), radius1=.036, radius2=.072, depth=.10, vertices=40)
    K.prim("cylinder", "to", K.pbr("i_bu", (1, .8, .4), .4, emit=(1, .70, .28), es=5), E, loc=(0, -.212, 0), rot=(PI / 2, 0, 0), radius=.066, depth=.008, vertices=40)
    return E


def magnifier(par=None, s=1.):
    """A brass lens on a leather handle: centre = origin, faces -y, handle to -z."""
    E = K.empty("mgf", (0, 0, 0), par)
    E.scale = (s,) * 3
    K.prim("torus", "mf", GOLD(), E, rot=(PI / 2, 0, 0), major_radius=.15, minor_radius=.016, major_segments=70)
    K.prim("cylinder", "mf", K.pbr("mfg", (.82, .92, .72), .02, alpha=.10, coat=1.), E, rot=(PI / 2, 0, 0), radius=.148, depth=.010, vertices=60)
    K.prim("cylinder", "mf", LEATH(), E, loc=(0, 0, -.28), radius=.022, depth=.24, vertices=30, bevel=.006)
    return E


def bird(par=None, s=1.):
    """A tiny round yellow songbird, .2 tall, faces -y. Returns (E, head, beak)."""
    E = K.empty("brd", (0, 0, 0), par)
    E.scale = (s,) * 3
    y, o = mat("brb", (.86, .50, .035), .85, bump=.6, bscale=50), mat("brk", (.85, .20, .012), .4)
    K.prim("uv_sphere", "br", y, E, loc=(0, 0, .07), scale=(.075, .085, .072), segments=30, ring_count=20)
    K.prim("uv_sphere", "br", GREEN(), E, loc=(0, .10, .09), rot=(.4, 0, 0), scale=(.022, .07, .012), segments=20, ring_count=12)
    for q in (-1, 1):
        K.prim("uv_sphere", "br", GREEN(), E, loc=(q * .070, .015, .075), rot=(.3, 0, 0), scale=(.014, .058, .040), segments=20, ring_count=12)
    H = K.empty("brh", (0, -.02, .155), E)
    K.prim("uv_sphere", "br", y, H, scale=(.054, .054, .052), segments=30, ring_count=20)
    for q in (-1, 1):
        K.prim("uv_sphere", "br", CREAM(), H, loc=(q * .026, -.040, .012), scale=(.019, .013, .021), segments=18, ring_count=12)
        K.prim("uv_sphere", "br", BLACK(), H, loc=(q * .026, -.051, .012), scale=(.009, .006, .011), segments=14, ring_count=8)
    B = K.empty("brk", (0, -.050, -.004), H)
    U = K.prim("cone", "br", o, B, loc=(0, -.014, .004), rot=(PI / 2, 0, 0), radius1=.013, radius2=.001, depth=.036, vertices=10)
    D_ = K.prim("cone", "br", o, B, loc=(0, -.012, -.005), rot=(PI / 2, 0, 0), radius1=.010, radius2=.001, depth=.028, vertices=10)
    return E, H, (U, D_)
