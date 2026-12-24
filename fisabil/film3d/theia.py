"""The kit of film 32 «أم القمر»: the shy little Moon, young planets with faces, a soup pot that drills, green crystal caves, runners with lamps inside the Earth, a sea of iron and gold,
the giant at the bottom of the mantle.

Look: honey light out of a hole, copper, peridot green, molten gold, garnet brown. Everything faces -y; a figure's (0, 0, 0) is the floor under it."""
import math
import random

try:
    import bpy
    import bronze as Z
    import cellar as CE
    import cola as CO
    import godwit as P
    import kit as K
    import lost as O
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import taiga as A
    import villa as V
    from rogue import GOLD, IRON, PI, RL, RR, SAFF, TEAL, WHITE, ball, box, cyl, dolly, ease, folk, glow, l3, lerp, mat, number, ring, seg      # noqa: F401
    A.SKY.update({
        "gld32": ((.050, .028, .010), [(0, (.06, .022, .004)), (.27, (.62, .22, .025)), (.34, (.30, .090, .012)), (.50, (.070, .022, .006)), (1, (.014, .006, .003))], (-5, -5, 8), 1.6, (1, .80, .48)),
        "spc32": ((.012, .014, .018), [(0, (.001, .002, .004)), (1, (.001, .002, .004))], (-6, -5, 6), 2.6, (1, .88, .66))})
except ImportError:                                                 # finish.py reads scene files outside Blender
    pass
PI = math.pi


# ---------------------------------------------------------------- materials
def COPPER():
    return mat("t_cop", (.50, .155, .032), .26, coat=1.)


def GARNET():
    return K.pbr("t_gar", (.115, .034, .014), .80, bump=1.3, bscale=2.6, col2=(.24, .082, .026), cscale=.9, coat=.25)


def CLAYM():
    return K.pbr("t_moo", (.33, .275, .19), .85, bump=.6, bscale=7, col2=(.56, .49, .36), cscale=2.6, sss=.05)


def PERI(n=0):
    """Green crystal, three tones."""
    c, c2 = (((.045, .215, .030), (.110, .360, .050)), ((.020, .150, .060), (.050, .260, .100)), ((.160, .300, .035), (.290, .430, .070)))[n % 3]
    return K.pbr("t_per%d" % (n % 3), c, .10, coat=1., col2=c2, cscale=1.4, emit=c2, es=.10, sss=.08)


def GREENROCK():
    return K.pbr("t_grk", (.030, .085, .030), .75, bump=1.4, bscale=3.4, col2=(.075, .150, .045), cscale=1.2, coat=.25)


def power(m, es):
    """Change how strongly a material shines."""
    m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = es


# ---------------------------------------------------------------- the two
def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad for the journey: a bottle green jumper, ochre trousers, the honey scarf."""
    z = U.ziad(loc, rot)
    for n, c, c2 in (("z_c25", (.030, .150, .070), (.016, .100, .046)), ("z_o25", (.17, .080, .026), (.12, .055, .018))):
        for m in bpy.data.materials:
            if m.name.startswith(n):
                for nd in m.node_tree.nodes:
                    if nd.type == "VALTORGB":
                        nd.color_ramp.elements[0].color, nd.color_ramp.elements[-1].color = (*c, 1), (*c2, 1)
                i = m.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
                if not i.is_linked:
                    i.default_value = (*c, 1)
    return z


def burghi(lamp=0.):
    """Burghi the miner cook: a copper colander for a helmet, a candle lamp on it, a green neckerchief."""
    import frost as X
    b = P.burghi(cap=False, pillow=False)
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    X.tie(B, (0, -.265, .40), 1.35, mat("t_nec", (.030, .190, .085), .6))
    E = K.empty("col", (0, .03, .30), H)
    E.rotation_euler = (-.10, .05, 0)
    m = COPPER()
    V.lathe("col", [(.375, -.012), (.375, .010), (.335, .014), (.330, .05), (.30, .14), (.22, .225), (.10, .265), (0, .27)], m, E, n=90)
    dk = mat("t_dk", (.030, .014, .008), .8)
    for j, (r, z, n) in enumerate(((.325, .075, 22), (.302, .130, 20), (.262, .180, 16), (.19, .225, 11))):
        for i in range(n):
            a = 2 * PI * (i + .5 * (j % 2)) / n
            ball(dk, E, (r * math.cos(a) * 1.012, r * math.sin(a) * 1.012, z), .0125)
    for s in (-1, 1):
        K.tube("col", [(s * .37, -.05, .0), (s * .45, -.04, .012), (s * .45, .04, .012), (s * .37, .05, .0)], .012, m, E)
    cyl(GOLD(), E, (0, -.335, .115), .062, .07, (PI / 2 - .15, 0, 0))
    ball(glow("t_hlp", (1, .74, .32), 3.2), E, (0, -.375, .108), (.048, .020, .048))
    if lamp:
        l = K.light("SPOT", (0, -.42, .10), lamp, (1, .80, .48), .05, None, E)
        l.data.spot_size, l.rotation_euler = 1.0, (PI / 2 - .12, 0, 0)
        l.visible_glossy = False
    return b


# ---------------------------------------------------------------- faces
class Eyes:
    """Two big eyes on a round head. set(look, wide, blink, sad)."""

    def __init__(self, par, r, s=1., gap=.36, z=.16, brow=None):
        self.r, self.s, self.e = r, s, []
        for q in (-1, 1):
            a = q * gap
            p = (r * math.sin(a) * math.cos(z), -r * math.cos(a) * math.cos(z), r * math.sin(z))
            y = K.empty("eyt", p, par)
            y.rotation_euler = (-z * .5, 0, a * .8)
            ball(O.IVOR(), y, s=(.165 * s, .075 * s, .205 * s))
            i = ball(O.INK(), y, (0, -.058 * s, 0), (.082 * s, .030 * s, .105 * s))
            h = ball(WHITE(), i, (-.35, -.80, .38), .24)
            b = None
            if brow:
                b = K.empty("ebr", (0, -.05 * s, .27 * s), y)
                K.tube("ebr", [(-.13 * s, .02 * s, -.012 * s), (0, -.012 * s, .018 * s), (.13 * s, .02 * s, -.012 * s)], .024 * s, brow, b, [.6, 1, .6])
            self.e.append((y, i, h, b, q))

    def set(self, look=(0, 0), wide=1., blink=9., sad=0.):
        k = .06 if 0 < blink < .14 else max(.06, wide)
        for y, i, h, b, q in self.e:
            y.scale = (1, 1, k)
            i.location = (.070 * self.s * look[0], -.058 * self.s, .085 * self.s * look[1])
            if b:
                b.location.z = (.27 + .05 * (wide - 1)) * self.s / max(.3, k)
                b.rotation_euler.y = q * .45 * sad


class Moon:
    """The little Moon, a round shy thing with craters. lit = how strongly it shines from inside. set(t, (x, y, z), look, wide, blink, sad, lit, roll, yaw, sq, tear)."""

    def __init__(self, r=.30, par=None, light=True):
        self.r = r
        E = self.E = K.empty("moo", (0, 0, 0), par)
        S = self.S = K.empty("mos", (0, 0, 0), E)
        n, k = 150, 100
        a, b = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, PI, k))
        D = np.stack([np.sin(b) * np.cos(a), np.sin(b) * np.sin(a), np.cos(b)], -1)
        h = .010 * np.sin(5 * D[..., 0] + 2) * np.sin(4 * D[..., 2] + 1)
        q = np.random.default_rng(5)
        for i in range(34):
            c = q.normal(size=3)
            c /= np.linalg.norm(c)
            if c[1] < -.80 and abs(c[2]) < .55:
                continue
            w = q.uniform(.10, .30) if i < 14 else q.uniform(.05, .11)
            d = np.arccos(np.clip(D @ c, -1, 1)) / w
            h = h - .42 * w * np.exp(-(d / .72) ** 4) + .17 * w * np.exp(-((d - 1) / .22) ** 2)
        m = self.m = CLAYM()
        m.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (1, .78, .42, 1)
        K.mesh("moo", (r * D * (1 + h)[..., None]).reshape(-1, 3), OK.grid(n, k), m, S)
        self.y = Eyes(S, r * .985, r * 1.12, .36, .10, mat("t_brw", (.20, .13, .07), .8))
        self.mo = K.tube("mmo", [(-.10 * r, -.985 * r, -.36 * r), (0, -1.0 * r, -.40 * r), (.10 * r, -.985 * r, -.36 * r)], .020 * r, O.INK(), S, [.7, 1, .7])
        self.tr = ball(mat("t_tea", (.10, .42, .44), .05, coat=1.), S, (0, 0, 0), (.045 * r, .035 * r, .062 * r))
        self.l = K.light("POINT", (0, -.2 * r, 1.45 * r), 0, (1, .80, .48), .8 * r, None, E) if light else None
        if self.l:
            self.l.visible_glossy = False
        self.set(0)

    def set(self, t, p=(0, 0, .3), look=(0, 0), wide=1., blink=9., sad=0., lit=.25, roll=0., yaw=0., sq=0., tear=-1., nod=0., smile=None):
        self.E.location = p
        self.S.rotation_euler = (nod, roll, yaw)
        self.E.scale = (1 + .5 * sq, 1 + .5 * sq, 1 - sq)
        self.y.set(look, wide, blink, sad)
        f = (1 - sad) if smile is None else smile
        self.mo.scale.z = 1
        self.mo.rotation_euler.y = 0 if f > .5 else PI
        self.mo.location.z = 0 if f > .5 else -.76 * self.r
        power(self.m, .02 + .42 * lit)
        if self.l:
            self.l.data.energy = 90 * lit * self.r
        if 0 <= tear < 1:
            self.tr.location = (.40 * self.r * (1 + .15 * tear), -.93 * self.r, lerp(-.10, -.62, tear) * self.r)
            self.tr.scale = (.045 * self.r * min(1, 5 * tear + .1), .035 * self.r, .062 * self.r * min(1, 5 * tear + .1))
        else:
            self.tr.scale = (.0001,) * 3


def codes(t, n, on=.22, gap=.22, start=0.):
    """How bright the Moon is when it answers with n flashes."""
    k = 0
    for i in range(n):
        u = t - start - i * (on + gap)
        if 0 < u < on:
            k = max(k, math.sin(PI * u / on) ** .6)
    return k


class Planet:
    """A young planet with a face. kind: theia (garnet and ochre bands), earth (dark crust, glowing cracks), sun, teal, jade, sand. set(t, (x, y, z), spin, look, wide, blink, sad, tilt)."""

    def __init__(self, r=1., kind="theia", par=None, eyes=True, face=1.):
        self.r = r
        E = self.E = K.empty("pln", (0, 0, 0), par)
        self.G = K.empty("plg", (0, 0, 0), E)
        n, k = 160, 100
        a, b = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, PI, k))
        D = np.stack([np.sin(b) * np.cos(a), np.sin(b) * np.sin(a), np.cos(b)], -1)
        x, y, z = D[..., 0], D[..., 1], D[..., 2]
        f = sum(np.sin(c * (x * p + y * q + z * s) + o) / c ** .6 for c, p, q, s, o in ((3, 1, .4, .3, 0), (4.3, -.5, 1, .2, 1), (6.1, .3, .5, 1, 2), (9.7, .8, -.6, .5, 3), (14, .2, .9, -.6, 4), (21, -.7, .3, .8, 5)))
        f = f / np.abs(f).max()
        if kind == "earth":
            c1, c2, c3 = np.array((.050, .026, .016)), np.array((.105, .055, .030)), np.array((1., .36, .035))
            cr = np.exp(-(np.abs(np.sin(5.5 * f + 2 * z)) / .16) ** 1.4)
            col = c1 + (c2 - c1) * (.5 + .5 * f)[..., None]
            col = col * (1 - cr[..., None]) + c3 * cr[..., None]
            h = -.018 * cr + .02 * f
        elif kind == "theia":
            w = .5 + .5 * np.sin(6.5 * z + 1.6 * f)
            c1, c2, c3 = np.array((.300, .085, .028)), np.array((.640, .310, .085)), np.array((.150, .042, .018))
            col = c1 + (c2 - c1) * (w ** 1.6)[..., None]
            col = col + (c3 - col) * (np.clip(f * 1.7, 0, 1) * .7)[..., None]
            h = .022 * f
        else:
            c1, c2 = dict(sun=((1, .55, .08), (1, .78, .24)), teal=((.015, .17, .17), (.04, .33, .29)), jade=((.07, .22, .07), (.22, .40, .12)), sand=((.55, .36, .15), (.76, .58, .30)))[kind]
            c1, c2 = np.array(c1), np.array(c2)
            col = c1 + (c2 - c1) * (.5 + .5 * np.sin(5 * z + 2 * f))[..., None]
            h = .012 * f
        m = CE.vcol("t_pl" + kind, .7, .5, 5)
        o = self.o = K.mesh("pln", (r * D * (1 + h)[..., None]).reshape(-1, 3), OK.grid(n, k), m, self.G)
        CE.paint(o, np.clip(col, 0, 1).reshape(-1, 3))
        if kind in ("earth", "sun"):                                  # the light parts shine
            nt = m.node_tree
            if "t_em" not in m:
                m["t_em"] = 1
                at = nt.nodes.new("ShaderNodeVertexColor")
                at.layer_name = "Col"
                nt.links.new(at.outputs[0], nt.nodes["Principled BSDF"].inputs["Emission Color"])
                power(m, 1.1 if kind == "earth" else 1.6)
        self.y = Eyes(E, r * 1.0, r * .92 * face, .33, .14, {"theia": mat("t_brt", (.12, .035, .012), .8), "earth": glow("t_bre", (1, .42, .06), 1.2)}.get(kind, O.INK())) if eyes else None

    def set(self, t, p=(0, 3, 1), spin=0., look=(0, 0), wide=1., blink=9., sad=0., tilt=0., yaw=0., sq=0.):
        self.E.location, self.E.rotation_euler = p, (0, tilt, yaw)
        self.E.scale = (1 + .5 * sq, 1 + .5 * sq, 1 - sq)
        self.G.rotation_euler.z = spin
        if self.y:
            self.y.set(look, wide, blink, sad)


# ---------------------------------------------------------------- many small things in one mesh
class Bits:
    """n copies of one little shape: "gem" (octahedron), "rock", "chip". set(P (n,3), S (n,), A (n,) turn)."""

    def __init__(self, n, m, kind="gem", par=None, seed=1):
        q = np.random.default_rng(seed)
        if kind == "gem":
            a = 2 * PI * np.arange(8) / 8
            v = np.concatenate([np.stack([.62 * np.cos(a), .62 * np.sin(a), 0 * a + .42], -1), np.stack([np.cos(a), np.sin(a), 0 * a + .12], -1), [(0, 0, -1.)]])
            f = [tuple(range(8))] + [(i, (i + 1) % 8, 8 + (i + 1) % 8, 8 + i)[::-1] for i in range(8)] + [(8 + i, 8 + (i + 1) % 8, 16)[::-1] for i in range(8)]
        elif kind == "chip":
            v, f = np.array([(-1, 0, -.6), (.8, .1, -.8), (1, 0, .5), (-.5, -.1, .9)]) * 1., [(0, 1, 2, 3)]
        else:
            g = (1 + 5 ** .5) / 2
            v = np.array([(-1, g, 0), (1, g, 0), (-1, -g, 0), (1, -g, 0), (0, -1, g), (0, 1, g), (0, -1, -g), (0, 1, -g), (g, 0, -1), (g, 0, 1), (-g, 0, -1), (-g, 0, 1)]) / 1.9
            f = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
        self.n, k = n, len(v)
        self.V = np.asarray(v, float)[None] * (1 + (.30 * (q.random((n, k, 1)) - .5) if kind == "rock" else 0))
        if kind == "rock":
            self.V = self.V * (1 + .5 * (q.random((n, 1, 3)) - .5))
        self.V = np.broadcast_to(self.V, (n, k, 3))
        self.ax = q.normal(size=(n, 3))
        self.ax /= np.linalg.norm(self.ax, axis=1)[:, None]
        self.o = K.mesh("bit", np.zeros((n * k, 3)), [tuple(x + k * i for x in w) for i in range(n) for w in f], m, par, smooth=False)

    def set(self, P_, S, A_=0.):
        P_, S, A_ = np.asarray(P_, float), np.broadcast_to(np.asarray(S, float), (self.n,)), np.broadcast_to(np.asarray(A_, float), (self.n,))
        u, c, s = self.ax[:, None], np.cos(A_)[:, None, None], np.sin(A_)[:, None, None]
        v = self.V * c + np.cross(np.broadcast_to(u, self.V.shape), self.V) * s + u * (u * self.V).sum(-1, keepdims=True) * (1 - c)
        self.o.data.vertices.foreach_set("co", (P_[:, None] + S[:, None, None] * v).astype(np.float32).ravel())
        self.o.data.update()


def belt(n=140, seed=2, box_=((-9, 9), (5, 26), (-4, 6)), s=(.10, .5), m=None, clear=1.6):
    """Rocks that drift in space. Returns set(t, dx)."""
    q = np.random.default_rng(seed)
    P_ = np.stack([q.uniform(*b, n) for b in box_], -1)
    r = s[0] + (s[1] - s[0]) * q.random(n) ** 3
    B = Bits(n, m or K.pbr("t_ast", (.25, .17, .10), .9, bump=1.2, bscale=6, col2=(.12, .085, .055), cscale=2.4), "rock", seed=seed)
    w = q.uniform(-.7, .7, n)
    a, b = box_[0]

    def set_(t, dx=.18):
        X = P_.copy()
        X[:, 0] = a + (P_[:, 0] - a + dx * t) % (b - a)
        X[:, 2] += .08 * np.sin(.7 * t + 9 * w)
        B.set(X, r, w * t + 9 * w)
    return set_


# ---------------------------------------------------------------- the machine
class Pod:
    """The soup pot that drills: Ziad and Burghi stand in it (floor at z = .12), a lid on four spoons is the roof, below a cone of whisks turns. set(t, (x, y, z), spin, tilt, shake)."""

    def __init__(self, s=1., lid=True, fog=0.):
        E = self.E = K.empty("pod", (0, 0, 0))
        E.scale = (s,) * 3
        m, br = COPPER(), GOLD()
        V.lathe("pod", [(0, 0), (.80, .0), (.92, .06), (.98, .20), (1.0, .55), (.985, .82), (1.04, .845), (1.04, .875), (.965, .88), (.96, .55), (.93, .20), (.86, .10), (0, .10)], m, E, n=120)
        for z in (.24, .70):
            ring(br, E, (0, 0, z), 1.0, .018)
        for i in range(22):
            a = 2 * PI * i / 22
            ball(br, E, (1.005 * math.cos(a), 1.005 * math.sin(a), .47), .020)
        for q in (-1, 1):                                             # handles
            K.tube("pdh", [(q * .98, -.16, .66), (q * 1.20, -.15, .70), (q * 1.20, .15, .70), (q * .98, .16, .66)], .035, br, E)
        self.pw = K.pbr("t_win", (1, .62, .20), .2, emit=(1, .60, .18), es=1.4, coat=1.)
        for a in (-.62, 0, .62):                                      # three portholes, light behind them
            e = K.empty("pdw", (1.0 * math.sin(a), -1.0 * math.cos(a), .47), E)
            e.rotation_euler.z = a
            cyl(self.pw, e, (0, -.004, 0), .105, .02, (PI / 2, 0, 0))
            ring(br, e, (0, -.012, 0), .115, .022, (PI / 2, 0, 0))
        self.L = None
        if lid:
            for a in (.72, PI - .72, PI + .95, -.95):                 # four wooden spoons
                x, y = .90 * math.cos(a), .90 * math.sin(a)
                K.tube("pds", [(x, y, .80), (x, y, 2.18)], .026, O.WOOD(2), E)
                ball(O.WOOD(2), E, (x, y, .92), (.075, .055, .12))
            L = self.L = K.empty("pdl", (0, 0, 2.18), E)
            V.lathe("pdl", [(1.05, 0), (1.06, .03), (1.0, .06), (.80, .16), (.45, .27), (.12, .31), (0, .312)], m, L, n=120)
            V.lathe("pdk", [(.03, .30), (.035, .36), (.09, .40), (.10, .45), (.06, .50), (0, .51)], br, L, n=60)
            ball(glow("t_ltn", (1, .66, .26), 3.), L, (0, -.02, -.10), .06)
            self.l = K.light("POINT", (0, -.45, 1.86), 26 * s * s, (1, .74, .40), .10, None, E)
        D = self.D = K.empty("pdd", (0, 0, -.02), E)                  # the drill: a cone with a spiral, whisk wires round it
        V.lathe("pdc", [(.62, 0), (.62, -.05), (.50, -.12), (.34, -.45), (.14, -.86), (.02, -1.10), (0, -1.12)], IRON(), D, n=80)
        for q in (0, PI):
            K.tube("pdz", [(lerp(.60, .03, u) * math.cos(9 * u + q), lerp(.60, .03, u) * math.sin(9 * u + q), -.08 - 1.0 * u) for u in np.linspace(0, 1, 34)], .040, br, D, [1.2, .5])
        for i in range(8):
            a = 2 * PI * i / 8
            K.tube("pdw", [(r * math.cos(a), r * math.sin(a), z) for r, z in ((.60, -.02), (.80, -.22), (.72, -.55), (.40, -.92), (.04, -1.16))], .013, WHITE(), D)
        H = K.empty("pdf", (0, -1.0, .02), E)                         # a front lamp that looks down
        cyl(br, H, (0, -.06, 0), .10, .14, (PI / 2 + .6, 0, 0))
        ball(glow("t_flp", (1, .80, .44), 5.), H, (0, -.12, -.05), (.08, .05, .08))

    def set(self, t, p=(0, 3, 1.4), spin=6., tilt=(0, 0), shake=0., yaw=0., hop=0.):
        self.E.location = (p[0] + .010 * shake * math.sin(41 * t), p[1], p[2] + .014 * shake * math.sin(53 * t))
        self.E.rotation_euler = (tilt[0], tilt[1] + .008 * shake * math.sin(37 * t), yaw)
        self.D.rotation_euler.z = spin * t
        if self.L:
            self.L.location.z = 2.18 + .02 * shake * abs(math.sin(23 * t)) + hop
            self.L.rotation_euler = (.03 * shake * math.sin(29 * t), .03 * shake * math.sin(31 * t), 0)

    def at(self, x, y, z=.12):
        """A place inside the pot in the world."""
        s = self.E.scale[0]
        a, b = self.E.rotation_euler[1], self.E.rotation_euler[0]
        return (self.E.location[0] + s * (x + a * z), self.E.location[1] + s * (y - b * z), self.E.location[2] + s * (z - a * x + b * y))


# ---------------------------------------------------------------- underground
def under(w=(.014, .012, .008), k=1.):
    K.world(w, k)


def tube(r=3.2, h=16., m=None, seed=1, amp=.34, n=170, k=150, c=(0, 4), top=None, gap=0.):
    """A round shaft of rock that repeats every h: set(z) moves it, so that we seem to sink. top = cut off there (do not move it then). gap = half the angle that is left open towards the camera."""
    a, b = np.meshgrid(np.linspace(-PI / 2 + gap, 1.5 * PI - gap, n), np.linspace(0, 3, 3 * k))
    q = np.random.default_rng(seed)
    f = 0 * a
    for i in range(16):
        ka, kb = q.integers(1, 11), q.integers(1, 9)
        f = f + np.sin(ka * a + 2 * PI * kb * b + q.uniform(0, 6.28)) / (1 + .22 * (ka + kb))
    f = f / np.abs(f).max()
    R_ = r * (1 + amp * f - .10 * np.abs(np.sin(3 * f)))
    o = K.mesh("tub", np.stack([c[0] + R_ * np.cos(a), c[1] + R_ * np.sin(a), np.minimum(h * (b - 1.5), 99 if top is None else top)], -1).reshape(-1, 3), OK.grid(n, 3 * k), m or GREENROCK(), None)

    def set_(z):
        o.location.z = (z % h)
    return set_


def crystal(par, loc, s=1., rot=(0, 0, 0), n=0, seed=0):
    """One six-sided crystal with a point."""
    q = random.Random(seed)
    w = q.uniform(.75, 1.15)
    pr = [(.17 * w, 0), (.20 * w, .5), (.19 * w, 1.0), (.02, 1.32)]
    v = [(r * math.cos(PI / 3 * i + .2), r * math.sin(PI / 3 * i + .2), z) for r, z in pr for i in range(6)]
    f = [(j * 6 + i, j * 6 + (i + 1) % 6, (j + 1) * 6 + (i + 1) % 6, (j + 1) * 6 + i) for j in range(3) for i in range(6)] + [tuple(range(18, 24))]
    o = K.mesh("cry", v, f, PERI(n), par, smooth=False, loc=loc)
    o.rotation_euler, o.scale = rot, (s,) * 3
    bv = o.modifiers.new("b", "BEVEL")
    bv.width, bv.segments = .012, 2
    return o


def cluster(loc, s=1., rot=(0, 0, 0), n=9, seed=0, par=None):
    """A bush of green crystals."""
    E = K.empty("clu", loc, par)
    E.rotation_euler, E.scale = rot, (s,) * 3
    q = random.Random(seed)
    for i in range(n):
        a, b = q.uniform(0, 2 * PI), q.uniform(0, .95) * (i > 0)
        crystal(E, (.12 * b * math.cos(a), .12 * b * math.sin(a), -.1), q.uniform(.55, 1.25) * (1.25 if not i else 1), (b * math.sin(a) * -1, b * math.cos(a), 0), i + seed, 31 * seed + i)
    return E


def cave(k=1., seed=1, tgt=(0, 2, 1.2), n=16, clear=1.7):
    """A hall of green crystals: rock behind, bushes all round, light out of the stones."""
    under((.012, .022, .012))
    q = random.Random(seed)
    s = 150
    a, z = np.meshgrid(np.linspace(-1.75, 1.75, s), np.linspace(-1.2, 6.2, 90))
    f = CO.noise(2.6 * a + seed, .8 * z, seed) + .4 * CO.noise(7 * a, 2.2 * z, seed + 3)
    r = 6.2 + 1.1 * f - .10 * (z - 2) ** 2
    K.mesh("cvw", np.stack([r * np.sin(a), 1.0 + r * np.cos(a), z], -1).reshape(-1, 3), OK.grid(s, 90), GREENROCK(), None)
    x, y = np.meshgrid(np.linspace(-9, 9, 120), np.linspace(-5, 9, 110))
    h = .22 * CO.noise(.8 * x, .8 * y, seed + 7) * np.clip(np.hypot(x, y - 1.2) - 1.2, 0, 1)
    K.mesh("cvf", np.stack([x, y, h - .02], -1).reshape(-1, 3), OK.grid(120, 110), GREENROCK(), None)
    for i in range(n):
        b = q.uniform(-1.45, 1.45)
        d = q.uniform(clear + 1.2, 5.6)
        cluster((d * math.sin(b), 1.0 + d * math.cos(b), .0), q.uniform(.55, 1.5) * (.5 + .13 * d), (q.uniform(-.2, .2), q.uniform(-.2, .2), 0), 9, i + 10 * seed)
    for i in range(6):
        b = q.uniform(-1.2, 1.2)
        cluster((5.0 * math.sin(b), 1.0 + 4.6 * math.cos(b), q.uniform(3.6, 5.)), q.uniform(.9, 1.5), (PI + q.uniform(-.4, .4), q.uniform(-.4, .4), 0), 8, i + 70 + seed)
    K.light("AREA", (-2.6, -1.9, 3.2), 120 * k, (1, .84, .54), 1.2, tgt).visible_glossy = False
    K.light("AREA", (2.8, -.8, 2.2), 60 * k, (.50, 1, .56), 1.2, tgt).visible_glossy = False
    for p in ((-3.2, 4.6, 1.0), (3.0, 5.0, 2.2), (.3, 5.6, .5)):
        K.light("POINT", p, 90 * k, (.62, 1, .40), .5).visible_glossy = False


def goldsea(y=(1.5, 60), z=-.3, k=1., look="gld32"):
    """The sea of liquid iron with gold in it, thick and slow. Returns the Ocean."""
    P.air(look, k)
    m = K.pbr("t_mol", (.46, .075, .006), .14, coat=1., bump=.22, bscale=1.5, col2=(.95, .42, .035), cscale=.55, emit=(1, .24, .012), es=.14)
    o = U.Ocean(m, (-30, 30), y, (170, 150), z, 0, pw=1.6, dirs=((.10, .8, .7, .55), (.65, .6, 1.2, .8), (-.5, .7, 1.9, 1.0)))
    K.light("AREA", (0, 5, -.05), 130 * k, (1, .50, .10), 4., (0, 2, 3)).visible_glossy = False
    return o


class Giant:
    """The giant: a wall of garnet brown rock with a sleeping face; eyes 4.4 apart. set(t, breath, open, look, knock)."""

    def __init__(self, y=12., s=1., par=None, ground=True):
        E = self.E = K.empty("gia", (0, y, 0), par)
        E.scale = (s,) * 3
        n, k = 230, 150
        x, v = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, k))
        X = 15. * np.sign(x) * np.abs(x) ** 1.15
        top = 8.8 * np.exp(-(X / 10.5) ** 4) + .9 * CO.noise(.35 * X + 4, 0 * X, 3) + 1.2
        a = v * 1.75
        Zc = top * np.sin(np.minimum(a, PI / 2)) ** .9
        Yc = -4.2 * np.cos(np.minimum(a, PI / 2)) * np.exp(-(X / 12) ** 4) + 6 * np.clip(a - PI / 2, 0, 1) + .028 * X ** 2
        f = CO.noise(.42 * X, .5 * Zc, 5) + .35 * CO.noise(1.3 * X, 1.4 * Zc, 8)
        face = np.exp(-((X / 4.2) ** 4 + ((Zc - 4.6) / 3.0) ** 4))
        Yc = Yc + (.95 * f) * (1 - .72 * face)
        Yc = Yc - .95 * np.exp(-((X / .62) ** 2 + ((Zc - 3.4) / 1.05) ** 2))                                          # a nose
        Yc = Yc + .42 * np.exp(-(((np.abs(X) - 2.2) / 1.35) ** 2 + ((Zc - 4.75) / .85) ** 2))                         # eye hollows
        Yc = Yc + .55 * np.exp(-((X / 1.9) ** 4 + ((Zc - 1.75 - .12 * (X / 1.2) ** 2) / .20) ** 2))                   # the mouth
        self.V0 = np.stack([X, Yc, Zc], -1).reshape(-1, 3)
        self.o = K.mesh("gia", self.V0, OK.grid(n, k), GARNET(), E)
        self.ph = np.exp(-(self.V0[:, 0] / 9.) ** 2)[:, None] * np.array([[0, -1., .25]])
        yf = lambda x_, z_: float(self.V0[np.argmin((self.V0[:, 0] - x_) ** 2 + (self.V0[:, 2] - z_) ** 2 + 9 * (self.V0[:, 1] > 1)), 1])
        self.e = []
        lid = K.pbr("t_lid", (.20, .066, .024), .8, bump=1., bscale=4, col2=(.28, .100, .034), cscale=1.4)
        for q in (-1, 1):
            c = K.empty("gie", (q * 2.2, yf(q * 2.2, 4.75) + .20, 4.75), E)
            c.scale = (1.45,) * 3
            ball(K.pbr("t_giv", (.82, .62, .34), .25, coat=1., emit=(1, .66, .28), es=.18), c, s=(.80, .42, .60))
            pu = K.empty("gip", (0, 0, 0), c)
            ball(K.pbr("t_gir", (.50, .22, .035), .3, coat=1., emit=(1, .42, .06), es=.35), pu, (0, -.36, 0), (.34, .12, .36))
            ball(O.INK(), pu, (0, -.44, 0), (.18, .07, .21))
            ball(WHITE(), pu, (-.10, -.50, .12), .05)
            up, lo = K.empty("glu", (0, 0, 0), c), K.empty("gll", (0, 0, 0), c)
            for e, z0, z1 in ((up, -.06, PI / 2), (lo, -PI / 2, -.02)):
                b, d = np.meshgrid(np.linspace(-PI / 2 - .5, PI / 2 + .5, 60), np.linspace(z0, z1, 26))
                K.mesh("gld", np.stack([.90 * np.cos(d) * np.sin(b), -.54 * np.cos(d) * np.cos(b), .70 * np.sin(d)], -1).reshape(-1, 3), OK.grid(60, 26), lid, e)
            K.tube("gls", [(.90 * math.sin(b), -.555 * math.cos(b), -.05) for b in np.linspace(-1.2, 1.2, 9)], .045, mat("t_las", (.055, .018, .010), .9), up, [.4, 1, 1, 1, .4])
            br = K.tube("gbr", [(q * -.75, -.50, .98), (q * .05, -.62, 1.16), (q * .85, -.34, .96)], .13, lid, c, [.6, 1, .5])
            self.e.append((c, pu, up, lo, br))
        if ground:
            gx, gy = np.meshgrid(np.linspace(-20, 20, 130), np.linspace(-16, 6, 100))
            gh = -.02 + .30 * CO.noise(.6 * gx, .6 * gy, 12) * np.clip(np.hypot(gx, gy + 10) / 4 - .7, 0, 1)
            K.mesh("gfl", np.stack([gx, gy, gh], -1).reshape(-1, 3), OK.grid(130, 100), K.pbr("t_gfl", (.085, .032, .014), .7, bump=1.2, bscale=3, col2=(.17, .070, .022), cscale=1.1), E)

    def light(self, k=1.):
        under((.016, .010, .006))
        y, s = self.E.location.y, self.E.scale[0]
        K.light("AREA", (-6 * s, y - 11 * s, 7 * s), 1500 * k * s * s, (1, .76, .44), 3., (0, y - 3, 4 * s)).visible_glossy = False
        K.light("AREA", (7 * s, y - 8 * s, 3 * s), 620 * k * s * s, (.52, .92, .74), 3., (0, y - 3, 4 * s)).visible_glossy = False
        if y - 5 * s > 3.3:                                           # never under the feet of somebody
            K.light("AREA", (0, y - 5 * s, .3), 380 * k * s * s, (1, .46, .10), 5., (0, y - 2, 6 * s)).visible_glossy = False

    def set(self, t, breath=1., open_=0., look=(0, 0), knock=0., blink=9.):
        b = breath * (.5 - .5 * math.cos(1.05 * t))
        A.put(self.o, self.V0 + self.ph * (.34 * b + knock))
        o = open_ * (.05 if 0 < blink < .16 else 1)
        for c, pu, up, lo, br in self.e:
            c.location.y = c.location.y if "y0" in c else c.location.y
            if "y0" not in c:
                c["y0"] = c.location.y
            w = math.exp(-(2.2 / 9.) ** 2)
            c.location.y, c.location.z = c["y0"] - (.34 * b + knock) * w, 4.75 + .25 * (.34 * b + knock) * w
            up.rotation_euler.x = -1.15 * o
            lo.rotation_euler.x = .42 * o
            pu.rotation_euler = (-.42 * look[1], 0, .42 * look[0])
            br.location.z = .22 * o


# ---------------------------------------------------------------- the inside of the Earth, cut open
def cutaway(loc=(0, 6, 1.2), r=2., lumps=True, eye=False):
    """The Earth cut open towards us: green outside, honey mantle, glowing core; two dark lumps on the core. Returns (E, lumps)."""
    import neigh as G
    E = K.empty("cta", loc)
    E.scale = (r / 2,) * 3
    e = G.earth((0, 0, 0), 2.0)
    e.parent = E
    G.aim(e, 20, 12)
    for i, (c, c2, s, q) in enumerate((((.40, .135, .020), (.56, .215, .032), .20, 1.93), ((.80, .36, .05), (.92, .50, .10), .7, 1.08), ((.98, .66, .22), (1., .80, .40), 1.6, .52))):
        cyl(K.pbr("t_mn%d" % i, c, .9, bump=.7, bscale=5, col2=c2, cscale=1.6, emit=c, es=s), E, (0, -2.04 - .012 * i, 0), q, .02, (PI / 2, 0, 0), 140, 0)
    ring(TEAL(), E, (0, -2.02, 0), 1.98, .075, (PI / 2, 0, 0))
    LP = []
    if lumps:
        lm = K.pbr("t_thm", (.12, .040, .018), .85, bump=1.2, bscale=4, col2=(.20, .065, .025), cscale=1.5)
        for s in (-1, 1):
            g = K.empty("clp", (0, -2.09, 0), E)
            v = []
            for b in np.linspace(0, 2 * PI, 80, endpoint=False):
                th = (.62 + .03 * math.sin(3 * b)) * math.cos(b)
                rr = 1.10 + ((.44 if s > 0 else .27) + .06 * math.sin(4 * b + s) + .04 * math.sin(7 * b)) * max(0, math.sin(b)) - .02 * (math.sin(b) < 0)
                v.append((s * rr * math.cos(th), 0, rr * math.sin(th)))
            o = K.mesh("clp", v, [tuple(range(80))], lm, g, smooth=False)
            o.modifiers.new("t", "SOLIDIFY").thickness = .06
            LP.append(g)
    return E, LP


class Runner:
    """An earthquake wave as a letter carrier: a round body, two quick feet, a cap, a lamp. set(t, (x, y, z), run 0..1, tired, look, yaw)."""

    def __init__(self, s=1., c=0, par=None):
        E = self.E = K.empty("rnn", (0, 0, 0), par)
        E.scale = (s,) * 3
        m = mat("t_rn%d" % (c % 3), ((.86, .42, .040), (.030, .27, .23), (.52, .115, .025))[c % 3], .4, coat=.7)
        B = self.B = K.empty("rnb", (0, 0, .42), E)
        ball(m, B, s=(.25, .22, .29))
        self.y = Eyes(B, .215, .52, .36, .22, O.INK())
        cyl(U.IRON(), B, (0, -.01, .27), .165, .075, (-.10, .05, 0))
        ball(U.IRON(), B, (0, -.17, .238), (.13, .08, .014), (-.2, 0, 0))
        cyl(GOLD(), B, (0, -.178, .278), .030, .02, (PI / 2, 0, 0))
        box(O.WOOD(1), B, (.20, .02, -.06), (.10, .17, .15), (0, .2, 0))                                              # the letter bag
        K.tube("rns", [(.20, .02, .02), (.02, -.215, .10), (-.21, -.02, .10)], .012, O.WOOD(0), B)
        self.F = [ball(U.IRON(), E, (0, 0, 0), (.075, .115, .045)) for _ in (0, 1)]
        self.l = K.empty("rnl", (-.30, -.10, .02), B)
        ball(glow("t_rlp", (1, .74, .30), 4.), self.l, s=.050)
        ring(GOLD(), self.l, (0, 0, .055), .026, .006)

    def set(self, t, p=(0, 2, 0), run=1., tired=0., look=(0, 0), yaw=0., blink=9., wide=1.):
        w = 13 * t * (1 - .55 * tired)
        self.E.location, self.E.rotation_euler.z = p, yaw
        self.B.location.z = .42 + (.05 * abs(math.sin(w)) * run - .07 * tired)
        self.B.rotation_euler = (.16 * run + .22 * tired, .08 * math.sin(w) * run, 0)
        self.B.scale = (1 + .06 * tired * math.sin(6 * t), 1, 1 - .05 * tired * math.sin(6 * t))
        for i, f in enumerate(self.F):
            a = w + PI * i
            f.location = ((-.09, .09)[i], -.03 - .17 * math.cos(a) * run, .045 + .11 * max(0, math.sin(a)) * run)
        self.y.set(look, wide - .45 * tired, blink, .9 * tired)


def everest(par=None, loc=(0, 0, 0), s=1., seed=1):
    """A mountain with a cream cap, 1 high, base 1 wide."""
    n = 60
    x, y = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n))
    r = np.maximum(np.abs(x) ** 1.4 + np.abs(y) ** 1.4, 0) ** (1 / 1.4)
    f = CO.noise(3.2 * x + 5 * seed, 3.2 * y, seed)
    h = np.clip(1 - r, 0, 1) ** 1.05 * (1 + .30 * f) + .10 * f * np.clip(1 - r, 0, 1)
    h = h / h.max()
    o = K.mesh("evr", np.stack([.62 * x, .62 * y, h], -1).reshape(-1, 3), OK.grid(n, n), CE.vcol("t_evr", .85, 1., 6), par, loc=loc)
    q = np.clip((h - .60 + .12 * f) / .06, 0, 1)[..., None]
    c = np.array((.20, .15, .10)) * (1 + .5 * f[..., None])
    CE.paint(o, np.clip(c * (1 - q) + np.array((.80, .76, .64)) * q, .01, 1).reshape(-1, 3))
    o.scale = (s,) * 3
    return o


def hole(loc=(0, 1.4, 0), w=1.05, d=.95, k=1.):
    """A hole in the cafe floor with honey light and dark planks round it. Returns (light, glow material)."""
    x, y, z = loc
    m = glow("t_hol", (1, .36, .0), .30 * k)
    box(m, None, (x, y, z + .004), (w, d, .004), bevel=0)
    for i in range(5):
        a = i / 4
        box(O.WOOD(i % 3), None, (x - w / 2 - .02, y - d / 2 + d * a, z + .02), (.14 + .05 * (i % 2), d / 4.4, .035), (0, 0, .06 * (i % 3 - 1)))
        box(O.WOOD((i + 1) % 3), None, (x + w / 2 + .02, y - d / 2 + d * a, z + .02), (.13 + .05 * ((i + 1) % 2), d / 4.4, .035), (0, 0, .06 * ((i + 1) % 3 - 1)))
    for s in (-1, 1):
        box(O.WOOD(1), None, (x, y + s * (d / 2 + .05), z + .022), (w + .2, .10, .04))
    l = K.light("AREA", (x, y, z + .05), 60 * k, (1, .56, .16), .7, (x, y + .1, z + 3))
    l.visible_glossy = l.visible_camera = False
    return l, m
