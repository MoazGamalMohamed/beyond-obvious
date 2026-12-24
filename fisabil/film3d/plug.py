"""The kit of film 39 «من نزع سدادة البحيرة؟»: a holiday on a lake that runs away through a hole.

Look: a golden Louisiana morning, moss and ochre banks, a deep green lake; below it a city of honey-coloured salt; mud, brass, rust. No light blue, no pink.
"""
import math
import random

try:
    import bpy
    import godwit as P
    import kit as K
    import lost as O
    import marac as L
    import milpa as M
    import nerves as W
    import numpy as np
    import oklo as OK
    import punch as R
    import rogue as U
    import taiga as A
    import villa as V
    from mathutils import Vector
    from milpa import glow
    from rogue import GOLD, IRON, RL, RR, ball, box, cyl, ease, lerp, mat, ring, seg          # noqa: F401
    A.SKY.update({
        "hol39": ((.170, .140, .080), [(0, (.10, .085, .035)), (.27, (1., .80, .40)), (.36, (.80, .70, .38)), (.55, (.30, .48, .32)), (1, (.045, .23, .20))], (-5, -2, 6), 3.0, (1, .88, .60)),
        "daw39": ((.070, .066, .048), [(0, (.035, .028, .014)), (.27, (.95, .46, .12)), (.33, (.50, .34, .15)), (.48, (.085, .16, .12)), (1, (.010, .048, .050))], (6, 5, 2.4), 1.2, (1, .66, .34)),
        "gry39": ((.110, .108, .080), [(0, (.10, .085, .050)), (.27, (.66, .60, .38)), (.45, (.40, .42, .28)), (1, (.13, .20, .15))], (-3, -4, 7), 1.7, (1, .92, .72)),
        "sal39": ((.036, .026, .014), [(0, (.012, .008, .004)), (.5, (.030, .020, .010)), (1, (.012, .008, .004))], (-3, -6, 7), .10, (1, .80, .50))})
except ImportError:                                                 # finish.py reads scene files outside Blender
    pass
PI = math.pi


def LAKE():
    return mat("g_lke", (.032, .165, .100), .06, coat=1.)


def SALT(n=0):
    """Rock salt: honey, cream, a grey band."""
    c = ((.52, .28, .085), (.64, .40, .150), (.26, .155, .070))[n]
    return mat("g_sl%d" % n, c, .42, bump=.55, bscale=9, col2=tuple(.62 * q for q in c), cscale=2.4, coat=.45)


def MUD():
    return mat("g_mud", (.115, .068, .030), .32, bump=.6, bscale=7, col2=(.075, .046, .022), cscale=1.5, coat=.5)


def BRICK():
    return mat("g_brk", (.42, .115, .040), .9, bump=.7, bscale=18, col2=(.30, .075, .028), cscale=5)


def RUBBER():
    return mat("g_rub", (.030, .030, .024), .42, coat=.35)


# ---------------------------------------------------------------- the two on holiday
def ziad(loc=(0, 0, 0), rot=0., hat=True, helmet=False):
    """Ziad on the lake: a leaf-green jumper, sand trousers, a straw hat (or a miner's helmet)."""
    z = U.ziad(loc, rot)
    for n, c, c2 in (("z_c25", (.115, .230, .050), (.075, .160, .034)), ("z_o25", (.340, .230, .110), (.250, .165, .075))):
        for m in bpy.data.materials:
            if m.name.startswith(n):
                for nd in m.node_tree.nodes:
                    if nd.type == "VALTORGB":
                        nd.color_ramp.elements[0].color, nd.color_ramp.elements[-1].color = (*c, 1), (*c2, 1)
                i = m.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
                if not i.is_linked:
                    i.default_value = (*c, 1)
    e = next(o for o in reversed(bpy.data.objects) if o.name.startswith("zsc") and o.type == "EMPTY")
    if helmet:
        lid(e, (0, 0, .262), .80)
    elif hat:
        h = M.straw(e, .80, mat("g_bnd", (.46, .13, .030), .7))
        h.location, h.rotation_euler = (0, .02, .292), (-.10, .05, 0)
    return z


def lid(par, loc=(0, 0, 0), s=1., col=(.80, .42, .030)):
    """A miner's helmet with a lamp. Rim at z = 0; fits a head of radius .23."""
    E = K.empty("lid", loc, par)
    E.scale = (s,) * 3
    V.lathe("lid", [(.225, 0), (.285, -.006), (.290, .006), (.232, .022), (.222, .10), (.172, .170), (.085, .205), (0, .212)], mat("g_lid%.2f" % col[1], col, .35, coat=.8), E, n=70)
    cyl(O.BRASS(), E, (0, -.215, .085), .045, .06, (PI / 2 - .1, 0, 0), 36)
    ball(glow("g_ldl", (1, .80, .42), 3.4), E, (0, -.250, .088), (.036, .012, .036))
    return E


def burghi(ring_=True, hat="bucket", vest=True):
    """Burghi on holiday: a bucket hat with a feather and two hooks, a striped swim ring round his middle. Empty "ghat"."""
    b = P.burghi(cap=False, pillow=False)
    H_, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    h = K.empty("ghat", (0, .035, .290), H_)
    h.rotation_euler = (-.12, .06, 0)
    if hat == "bucket":
        c = mat("g_bkt", (.215, .225, .075), .9, bump=.6, bscale=55)
        V.lathe("bkt", [(0, .235), (.17, .232), (.205, .215), (.232, .10), (.255, .045), (.345, -.055), (.352, -.050), (.262, .062), (.258, .066)], c, h, n=80)
        V.lathe("bkt", [(.240, .066), (.260, .060), (.246, .118), (.236, .120)], mat("g_bnd", (.46, .13, .030), .7), h, n=80)
        K.tube("fth", [(.22, -.10, .09), (.27, -.10, .19), (.36, -.08, .27)], .016, U.SAFF(), h, [.3, 1.4, .1])
        K.tube("hok", [(-.15, -.20, .10), (-.16, -.235, .06), (-.13, -.250, .045), (-.105, -.235, .075)], .005, O.BRASS(), h)
        ball(mat("g_flt", (.75, .20, .030), .4, coat=.6), h, (-.155, -.205, .115), (.020, .018, .030))
    elif hat == "lid":
        lid(h, (0, -.03, -.005), 1.18)
    if ring_:
        s = K.empty("grg", (0, -.005, .175), B)
        n = 10
        for i in range(n):
            q = [((.300) * math.cos(a), (.290) * math.sin(a), 0) for a in np.linspace(2 * PI * i / n, 2 * PI * (i + 1) / n, 9)]
            K.tube("grg", q, .078, U.SAFF() if i % 2 else mat("g_rng", (.050, .20, .075), .35, coat=.8), s)
    return b


# ---------------------------------------------------------------- the plug
class Plug:
    """The plug of the lake: a black rubber stopper with a brass plate, a ring and a chain of beads. Stands on z = 0 of E, .30 wide. chain(P) lays the beads."""

    def __init__(self, s=1., n=46, par=None):
        E = self.E = K.empty("plg", (0, 0, 0), par)
        E.scale = (s,) * 3
        self.s = s
        V.lathe("plg", [(0, 0), (.110, 0), (.120, .012), (.142, .125), (.165, .135), (.168, .160), (.155, .172), (0, .176)], RUBBER(), E, n=80)
        V.lathe("plg", [(0, .186), (.070, .184), (.082, .174)], O.BRASS(), E, n=60)
        ring(O.BRASS(), E, (0, 0, .228), .042, .009, (PI / 2, 0, 0))
        self.n = n
        self.B = [ball(O.BRASS(), None, (0, 0, -9), (.013 * s,) * 3, name="chb") for _ in range(n)]

    def top(self):
        return self.E.matrix_basis @ Vector((0, 0, .27))

    def chain(self, P_):
        """Beads evenly along the curve through P_ (world)."""
        p = np.array(P_, float)
        d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))])
        for i, o in enumerate(self.B):
            q = d[-1] * i / (self.n - 1)
            o.location = tuple(np.interp(q, d, p[:, k]) for k in range(3))

    def hang(self, a, b, sag=.1):
        """The chain hangs from a to b."""
        self.chain([(lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u) - sag * 4 * u * (1 - u)) for u in np.linspace(0, 1, 24)])


def hand(b, side=1, off=(0, -.03, -.10)):
    """World place of Burghi's hand (side 1 = +x)."""
    bpy.context.view_layer.update()
    return bpy.data.objects["b_hand.%d" % side].matrix_world @ Vector(off)


# ---------------------------------------------------------------- the lake and its banks
def whirl(at=(0, 6, 0), r=1.5, n=170, span=(16, 16), deep=1.9, foam=9, m=None):
    """The lake with a hole in it: the water turns and sinks into a funnel. f(t, open 0..1, level); f.h(x, y, t, k) = height."""
    q = np.linspace(-1, 1, n)
    X, Y = np.meshgrid(at[0] + span[0] * np.sign(q) * np.abs(q) ** 1.8, at[1] + span[1] * np.sign(q) * np.abs(q) ** 1.8)
    o = K.mesh("lke", np.stack([X, Y, 0 * X], -1).reshape(-1, 3), OK.grid(n, n), m or LAKE())
    fm = mat("g_foa", (.86, .82, .62), .7)
    FO = [K.tube("foa", [(0, 0, 0)] * 16, .007 * r + .009, fm, None, [.3, 1, 1.3, 1, .3]) for _ in range(foam)]

    def hgt(x, y, t, k):
        d, a = np.hypot(x - at[0], y - at[1]), np.arctan2(y - at[1], x - at[0])
        return (-k * deep * r / 1.5 * np.exp(-(d / (.42 * r)) ** 1.1) + .035 * k * r * np.sin(3 * a + 5 * np.log(d / r + .15) + 5 * t) * np.exp(-d / (1.4 * r))
                + .012 * np.sin(2.1 * x + 1.3 * y - 1.7 * t) + .008 * np.sin(-1.2 * x + 2.6 * y - 1.3 * t) + .005 * np.sin(5.2 * x - 3.1 * y + 2.2 * t))

    def f(t, k=1., z=0.):
        A.put(o, np.stack([X, Y, at[2] + z + hgt(X, Y, t, k)], -1).reshape(-1, 3))
        for i, c in enumerate(FO):
            p = []
            for j in range(16):
                e = r * (.16 + .085 * j + .02 * (i % 3))
                b = 2 * PI * i / foam - 2.2 * math.log(e / r + .12) - 1.9 * t
                x, y = at[0] + e * math.cos(b), at[1] + e * math.sin(b)
                p.append((x, y, at[2] + z + float(hgt(np.float64(x), np.float64(y), t, k)) + .012 - 3 * (k < .05)))
            A.pts(c, p)
    f.h = lambda x, y, t, k=0.: at[2] + float(hgt(np.float64(x), np.float64(y), t, k))
    f.o = o
    return f


def tree(loc=(0, 0, 0), h=2.6, seed=1, par=None, moss=True):
    """A wide live oak with hanging moss. Returns its empty."""
    q = random.Random(seed)
    E = K.empty("oak", loc, par)
    bk = mat("g_bark", (.115, .070, .036), .95, bump=.9, bscale=14)
    gs = [mat("g_lf%d" % i, c, .85, bump=1., bscale=16, col2=tuple(.55 * x for x in c), cscale=6) for i, c in enumerate(((.075, .150, .032), (.115, .190, .040), (.050, .110, .034)))]
    ms = mat("g_mos", (.24, .27, .13), .95)
    K.tube("oak", [(0, 0, -.2), (.03 * h, 0, .20 * h), (-.02 * h, .01, .42 * h)], .062 * h, bk, E, [1.35, .85, .75])
    for i in range(6):
        a = 2 * PI * i / 6 + q.uniform(-.3, .3)
        e = (q.uniform(.30, .46) * h * math.cos(a), q.uniform(.24, .36) * h * math.sin(a), q.uniform(.56, .74) * h)
        K.tube("oak", [(-.02 * h, .01, .38 * h), (.5 * e[0], .5 * e[1], .56 * h), e], .030 * h, bk, E, [1, .7, .3])
        for j in range(4):
            c = (e[0] * q.uniform(.55, 1.15), e[1] * q.uniform(.55, 1.15), e[2] + q.uniform(-.02, .15) * h)
            s = q.uniform(.12, .19) * h
            o = K.prim("ico_sphere", "oak", gs[(i + j) % 3], E, loc=c, scale=(s * 1.25, s * 1.1, s * .78), rot=(q.random(), q.random(), q.random()), subdivisions=4)
            t_ = bpy.data.textures.get("g_ltx") or bpy.data.textures.new("g_ltx", "CLOUDS")
            t_.noise_scale = .32
            d = o.modifiers.new("d", "DISPLACE")
            d.texture, d.strength = t_, .55
            if moss and j < 2:
                K.tube("oak", [(c[0], c[1], c[2] - .5 * s), (c[0] + .01, c[1], c[2] - .5 * s - .10 * h), (c[0] - .01, c[1], c[2] - .5 * s - .2 * h)], .010 * h, ms, E, [1, .8, .1])
    return E


def shore(look="hol39", k=1., n=7, seed=2, y=15., x=(-17, 17), house=True, z=0., trees=True):
    """The far bank: low hills, oaks, a small white-and-ochre house with a brick chimney. Returns (house empty)."""
    P.air(look, k)
    for i in range(9):
        R.rock((x[0] + (x[1] - x[0]) * i / 8, y + 5 + 2 * (i % 2), z - .35), (4.4, 2.6, 1.3 + .5 * (i % 3)), i, (.120, .135, .045), (.21, .225, .060), rough=.20)
    K.terrain("bnk", mat("g_bnk", (.150, .165, .050), .95, bump=.7, bscale=8, col2=(.27, .20, .080), cscale=1.2), (44, 7), 90,
              lambda a, b: z + .32 - .5 * math.exp(-max(0, b + 3.2) / .5) + .10 * K.fbm(a * .5, b * .5, seed, 3)).location = (0, y + 1.8, 0)
    q = random.Random(seed)
    if trees:
        for i in range(n):
            a = x[0] * .62 + (x[1] - x[0]) * .62 * i / max(1, n - 1)
            if house and abs(a - 2.6) < 1.2:
                continue
            tree((a + q.uniform(-.6, .6), y + q.uniform(-.2, 2.), z + .28), q.uniform(2.3, 3.5), seed + i)
    return villa((2.6, y + .5, z + .30), 1.) if house else None


def lawn(look="hol39", k=1., y=17., **kw):
    """The meadow on our side of the lake with the far bank behind it."""
    shore(look, k, y=y, **kw)
    K.terrain("yrd", mat("g_bnk", (.150, .165, .050), .95, bump=.7, bscale=8, col2=(.27, .20, .080), cscale=1.2), (34, 15), 90, lambda x, y: .05 * K.fbm(x, y, 1, 3)).location = (0, 6.5, 0)


def villa(loc=(0, 0, 0), s=1., par=None):
    """The house on the bank: ochre boards, a porch, a green roof, a tall brick chimney (its own empty "chm"). Returns (E, chimney)."""
    E = K.empty("vla", loc, par)
    E.scale = (s,) * 3
    wl, rf, cr = mat("g_wal", (.74, .56, .28), .8, bump=.3, bscale=30), mat("g_rof", (.050, .125, .062), .7, bump=.6, bscale=22), mat("g_cre", (.86, .78, .58), .7)
    box(wl, E, (0, 0, .62), (2.2, 1.4, 1.1), bevel=.02)
    for sd in (-1, 1):
        box(rf, E, (0, sd * .42, 1.42), (2.6, 1.05, .07), (sd * -.62, 0, 0), .01)
    K.mesh("vla", [(-1.1, -.7, 1.17), (-1.1, .7, 1.17), (-1.1, 0, 1.66), (1.1, -.7, 1.17), (1.1, .7, 1.17), (1.1, 0, 1.66)], [(0, 1, 2), (3, 5, 4)], wl, E, smooth=False)
    box(cr, E, (0, -1.0, .10), (2.5, .75, .08))
    for i in range(5):
        cyl(cr, E, (-1.15 + .575 * i, -1.3, .62), .035, 1.0, n=24)
    box(rf, E, (0, -1.02, 1.16), (2.6, .85, .05), (.12, 0, 0))
    w = glow("g_win", (1, .64, .22), 1.2)
    for a in (-.72, .72):
        box(cr, E, (a, -.71, .70), (.40, .03, .56))
        box(w, E, (a, -.73, .70), (.32, .02, .48))
    box(mat("g_dor", (.36, .10, .028), .6), E, (0, -.72, .55), (.42, .03, .86))
    return E, chimney(E, (.75, .1, 0), 1.)


def chimney(par=None, loc=(0, 0, 0), s=1., h=2.35):
    """A brick chimney with a cap and a pot."""
    E = K.empty("chm", loc, par)
    E.scale = (s,) * 3
    box(BRICK(), E, (0, 0, h / 2), (.34, .30, h), bevel=.01)
    jn = mat("g_jnt", (.60, .50, .34), .95)
    for i in range(int(h / .12)):
        box(jn, E, (0, 0, .06 + .12 * i), (.346, .306, .012), bevel=0)
    box(BRICK(), E, (0, 0, h + .04), (.44, .40, .10), bevel=.012)
    cyl(mat("g_pot", (.60, .24, .080), .8), E, (0, 0, h + .20), .09, .24, n=40)
    return E


def pier(loc=(0, 0, 0), n=16, w=1.3, z=.42, low=1.6):
    """A small wooden pier along y, its near end at y = 0; deck at z. The posts wear a dark wet band and green moss up to the old water line (z = 0)."""
    E = K.empty("pir", loc)
    for i in range(n):
        box(O.WOOD(i % 2), E, (.012 * math.sin(5 * i), .19 * i, z - .03), (w, .172, .05), (0, 0, .012 * math.sin(3 * i)), .008)
    for i in range(0, n, 5):
        for sd in (-1, 1):
            cyl(O.WOOD(0), E, (sd * (w / 2 - .04), .19 * i, (z + .16 - low) / 2), .07, z + .16 + low, n=30)
            cyl(mat("g_wet", (.030, .034, .014), .25, coat=.8), E, (sd * (w / 2 - .04), .19 * i, -low / 2), .073, low, n=30)
    return E


class Rod:
    """A fishing rod and its line. set(hand, tip, bend, hook): world points; the line hangs to the hook."""

    def __init__(self):
        self.r = K.tube("rod", [(0, 0, 0)] * 12, .013, O.WOOD(1), None, [1.5, 1.2, 1, .8, .6, .35])
        self.g = K.tube("rdg", [(0, 0, 0)] * 3, .022, RUBBER(), None)
        self.l = K.tube("rdl", [(0, 0, 0)] * 12, .0035, mat("g_lin", (.86, .80, .58), .5), None)
        self.f = ball(mat("g_flt", (.75, .20, .030), .4, coat=.6), None, (0, 0, -9), (.045, .045, .06))

    def set(self, a, b, bend, hook, sag=.0, flt=None):
        a, b, h = Vector(a), Vector(b), Vector(hook)
        d = b - a
        P_ = []
        for i in range(12):
            u = i / 11
            p = a + d * u + (h - b).normalized() * bend * u ** 2.4
            P_.append(tuple(p))
        A.pts(self.r, P_)
        A.pts(self.g, [tuple(a - d * .10), tuple(a), tuple(a + d * .10)])
        t = Vector(P_[-1])
        A.pts(self.l, [tuple(t.lerp(h, u) - Vector((0, 0, sag * 4 * u * (1 - u)))) for u in np.linspace(0, 1, 12)])
        self.f.location = flt or tuple(t.lerp(h, .82))
        return t


# ---------------------------------------------------------------- iron
class Tower:
    """The drill in the lake: a deck on legs, a lattice mast 5 high, a cabin, lamps, a turning pipe. Water line at z = 0 of E. set(t, turn, lit)."""

    def __init__(self, loc=(0, 0, 0), s=1., h=5.):
        E = self.E = K.empty("twr", loc)
        E.scale = (s,) * 3
        i_, o, y = IRON(), mat("g_twr", (.62, .20, .035), .5, bump=.3, bscale=20, coat=.4), U.SAFF()
        for x in (-.95, .95):
            for a in (-.65, .65):
                cyl(i_, E, (x, a, -.35), .065, 1.9, n=30)
        box(i_, E, (0, 0, .60), (2.4, 1.75, .12), bevel=.02)
        box(y, E, (0, -.89, .60), (2.4, .02, .10), bevel=0)
        for k in range(9):
            cyl(y, E, (-1.16 + .29 * k, -.86, .82), .012, .34, n=12)
        K.tube("twr", [(-1.18, -.86, .99), (1.18, -.86, .99)], .014, y, E)
        box(mat("g_cab", (.055, .165, .090), .6, coat=.3), E, (.82, .20, 1.0), (.62, .90, .68), bevel=.03)
        self.wn = glow("g_cwn", (1, .68, .26), 1.6)
        for k in (-.14, .14):
            box(self.wn, E, (.82 + k, -.255, 1.06), (.20, .02, .26), bevel=0)
        n = 8
        w = lambda z: .56 * (1 - .74 * z)                                                        # noqa: E731
        c = lambda z, sx, sy: (-.25 + sx * w(z), sy * w(z), .66 + h * z)                         # noqa: E731
        for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            K.tube("twr", [c(0, sx, sy), c(.5, sx, sy), c(1, sx, sy)], .032, o, E)
        F = ((-1, -1), (1, -1), (1, 1), (-1, 1))
        for k in range(n):
            z0, z1 = k / n, (k + 1) / n
            for j in range(4):
                p, q = F[j], F[(j + 1) % 4]
                K.tube("twr", [c(z0, *p), c(z1, *q)], .014, o, E)
                K.tube("twr", [c(z0, *q), c(z1, *p)], .014, o, E)
                K.tube("twr", [c(z1, *p), c(z1, *q)], .016, o, E)
        box(y, E, (-.25, 0, .70 + h), (.42, .42, .10), bevel=.01)
        cyl(O.BRASS(), E, (-.25, 0, .84 + h), .14, .06, (PI / 2, 0, 0))
        K.tube("twr", [(-.25, 0, .70 + h), (-.25, 0, 1.9)], .012, i_, E)
        p = self.p = K.empty("twp", (-.25, 0, 0), E)
        cyl(mat("g_pip", (.40, .39, .34), .3, metal=.9), p, (0, 0, .3), .045, 3.2, n=30)
        for k in range(5):
            ring(y, p, (0, 0, -.8 + .55 * k), .048, .012)
        box(i_, p, (0, 0, 1.75), (.20, .20, .24), bevel=.02)
        self.lp = [glow("g_tlp%d" % k, (1, .52, .14), 4.) for k in range(4)]
        for k in range(4):
            ball(self.lp[k], E, (-.25, -.60 + .11 * k * 1.2, .75 + h * (.12 + .29 * k)), .055)
        self.top = (-.25, 0, .9 + h)

    def set(self, t, turn=0., lit=1.):
        self.p.rotation_euler.z = turn
        for k, m in enumerate(self.lp):
            OK.ES(m, 4. * lit * (.75 + .25 * math.sin(3 * t + k)))
        OK.ES(self.wn, 1.6 * lit)


class Barge:
    """A flat iron barge with a cargo, bow at +x, 3 long, water line at 0."""

    def __init__(self, c=0, s=1., loc=(0, 0, 0), rot=0., load=True):
        E = self.E = K.empty("brg", loc)
        E.scale, E.rotation_euler.z = (s,) * 3, rot
        m = mat("g_bg%d" % c, ((.42, .110, .032), (.070, .165, .085), (.56, .33, .060))[c], .6, bump=.4, bscale=14, col2=((.26, .070, .024), (.045, .110, .058), (.36, .20, .036))[c], cscale=2.)
        V_ = [(-1.5, .30), (-1.32, -.22), (1.22, -.22), (1.5, .30)]
        v = [(x, sd * .52, z) for sd in (-1, 1) for x, z in V_]
        o = K.mesh("brg", v, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], m, E, smooth=False)
        o.modifiers.new("b", "BEVEL").width = .02
        for sd in (-1, 1):
            K.tube("brg", [(-1.5, sd * .53, .27), (1.5, sd * .53, .27)], .030, IRON(), E)
            for i in range(6):
                ring(RUBBER(), E, (-1.15 + .46 * i, sd * .56, .10), .080, .034, (PI / 2, 0, 0))
        if load:
            q = random.Random(c)
            for i in range(5):
                box(mat("g_crt%d" % (i % 3), ((.36, .20, .075), (.50, .31, .11), (.24, .25, .085))[i % 3], .85, bump=.5, bscale=16), E,
                    (-1.0 + .5 * i, q.uniform(-.1, .1), .44 + .04 * (i % 2)), (.42, .70, .30 + .08 * (i % 2)), (0, 0, q.uniform(-.1, .1)), .015)


class Tug:
    """The small brave ship: a round hull, a cabin, a funnel; its lamps are eyes. Bow at +x. set(t, look, wide)."""

    def __init__(self, s=1.):
        E = self.E = K.empty("tug", (0, 0, 0))
        E.scale = (s,) * 3
        n = 26
        v = []
        for i in range(n):
            a = -1 + 2 * i / (n - 1)
            w = .36 * (1 - max(0, a) ** 2.4) * (1 - .25 * max(0, -a) ** 4) + .012
            up = .16 * max(0, a) ** 2
            for y_, zz in ((-w, .30), (-w * .92, .05), (-w * .5, -.20), (w * .5, -.20), (w * .92, .05), (w, .30)):
                v.append((a, y_, zz + up))
        hl = mat("g_tgh", (.46, .080, .022), .4, coat=.7)
        o = K.mesh("tug", v, [(6 * i + j, 6 * i + 6 + j, 6 * i + 7 + j, 6 * i + 1 + j) for i in range(n - 1) for j in range(5)] + [(0, 1, 2, 3, 4, 5)], hl, E)
        o.modifiers.new("s", "SOLIDIFY").thickness = .03
        K.mesh("tug", [(v[6 * i + k][0], v[6 * i + k][1] * .97, .24 + .16 * max(0, v[6 * i][0]) ** 2) for i in range(n) for k in (0, 5)], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n - 1)], O.WOOD(1), E)
        cr = mat("g_cre", (.86, .78, .58), .7)
        box(cr, E, (-.05, 0, .52), (.72, .46, .52), bevel=.03)
        box(mat("g_dor", (.36, .10, .028), .6), E, (-.05, 0, .80), (.86, .58, .06), bevel=.02)
        box(cr, E, (.05, 0, 1.0), (.42, .40, .34), bevel=.03)
        box(mat("g_dor", (.36, .10, .028), .6), E, (.05, 0, 1.19), (.54, .52, .05), bevel=.02)
        cyl(mat("g_twr", (.62, .20, .035), .5), E, (-.42, 0, 1.02), .085, .52, n=40)
        cyl(RUBBER(), E, (-.42, 0, 1.26), .092, .10, n=40)
        for i in range(5):
            ring(RUBBER(), E, (-.62 + .30 * i, -.40 + .025 * max(0, i - 2) ** 2, .16), .080, .034, (PI / 2, 0, 0))
        import sea5 as Z5
        f = self.F = K.empty("tgf", (.28, 0, 1.0), E)
        f.rotation_euler.z = PI / 2
        try:
            self.eyes = Z5.eyes(f, .070, .085, -.010, .02)
            self.Z5 = Z5
        except Exception:
            self.eyes = None

    def set(self, t, look=(0, 0), wide=.3, blink=9.):
        if self.eyes:
            self.Z5.look(self.eyes, look[0], look[1], .070, blink, wide)


def lorry(s=1., load=True, c=0):
    """The salt lorry: a round cab, a tub of salt, lamps. Faces -x. Returns (E, wheels)."""
    E = K.empty("lor", (0, 0, 0))
    E.scale = (s,) * 3
    oc = mat("g_lr%d" % c, ((.60, .26, .030), (.060, .20, .095))[c], .3, coat=.9)
    box(oc, E, (-1.12, 0, .95), (.86, 1.10, .96), bevel=.12)
    box(mat("g_wsc", (.06, .13, .08), .05, coat=1.), E, (-1.50, 0, 1.12), (.18, .92, .38), bevel=.04)
    box(IRON(), E, (.1, 0, .45), (3.0, .84, .16))
    for q in (-1, 1):
        box(oc, E, (.45, q * .58, .95), (2.1, .07, .70), (q * -.16, 0, 0), .02)
        ball(glow("g_hl", (1, .80, .40), 4.), E, (-1.57, q * .36, .72), .085)
    box(oc, E, (-.58, 0, 1.0), (.07, 1.2, .82))
    box(oc, E, (1.46, 0, .95), (.07, 1.2, .66))
    if load:
        o = K.prim("ico_sphere", "lor", SALT(1), E, loc=(.48, 0, 1.12), scale=(.95, .52, .36), subdivisions=5)
        o.name = "lor"
    WH = []
    for x in (-1.1, .25, 1.0):
        for q in (-1, 1):
            w = K.empty("whl", (x, q * .52, .34), E)
            cyl(RUBBER(), w, (0, 0, 0), .34, .24, (PI / 2, 0, 0), 60, .05)
            cyl(O.BRASS(), w, (0, q * .12, 0), .15, .03, (PI / 2, 0, 0), 30)
            for j in range(5):
                ball(IRON(), w, (.09 * math.cos(1.2566 * j), q * .14, .09 * math.sin(1.2566 * j)), .018)
            WH.append(w)
    return E, WH


# ---------------------------------------------------------------- the city of salt
def pillar(loc, w=1.6, h=6., seed=0, par=None, thin=1.):
    """A pillar of banded salt. Returns its empty (scale x and y to make it thin)."""
    E = K.empty("plr", loc, par)
    q = np.random.default_rng(seed)
    n, m = 60, 48
    v, col = [], []
    for j in range(m):
        z = h * j / (m - 1)
        fl = 1 + .30 * (abs(2 * j / (m - 1) - 1)) ** 5
        for i in range(n):
            a = 2 * PI * i / n
            c = max(abs(math.cos(a)), abs(math.sin(a)))
            r = w / 2 / (c ** .72) * fl * (1 + .05 * K.fbm(math.cos(a) * 2 + seed, math.sin(a) * 2, z * .9, 4) + .03 * q.random() * 0)
            v.append((r * math.cos(a), r * math.sin(a), z))
    o = K.mesh("plr", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], SALT(seed % 2), E)
    o.name = "plr"
    for k in range(5):                                              # grey bands
        z = h * (.12 + .18 * k + .04 * q.random())
        p = [((w / 2 / max(abs(math.cos(a)), abs(math.sin(a))) ** .72 * 1.006) * math.cos(a), (w / 2 / max(abs(math.cos(a)), abs(math.sin(a))) ** .72 * 1.006) * math.sin(a), z + .10 * math.sin(2 * a + k)) for a in np.linspace(0, 2 * PI, 40)]
        K.tube("plb", p, .035 + .02 * q.random(), SALT(2), E)
    return E


def city(k=1., xs=(-4.2, 4.2), ys=(3.5, 9, 14.5, 20, 25.5), h=6., seed=1, lamps=True, w=2.4, road=True):
    """The mine: a street between pillars of salt, a flat salt roof, lamps that get smaller far away. Returns (pillars, lamp material)."""
    P.air("sal39", 1.)
    K.Fog(12, 60, (.070, .040, .016), .85)
    K.terrain("flr", SALT(0), (60, 60), 120, lambda x, y: .05 * K.fbm(x * .7, y * .7, seed, 3)).location = (0, 20, 0)
    K.terrain("cei", SALT(1), (60, 60), 140, lambda x, y: h + .28 * K.fbm(x * .35, y * .35, seed + 4, 4)).location = (0, 20, 0)
    PL = [pillar((x + .3 * math.sin(3 * i + x), y, 0), w, h, seed + 7 * i + int(x > 0)) for i, y in enumerate(ys) for x in (*xs, xs[0] - 6.5, xs[1] + 6.5)]
    if road:
        for i in range(12):
            box(mat("g_rdm", (.80, .60, .26), .8), None, (0, 1.2 + 2.4 * i, .035), (.10, 1.1, .01), bevel=0)
    m = glow("g_clp", (1, .74, .34), 3.6)
    LS = []
    if lamps:
        for i in range(7):
            y = 1.6 + 3.9 * i
            for x in (-1.7, 1.7):
                K.tube("clp", [(x, y, h), (x, y, h - .9)], .012, IRON(), None)
                V.lathe("clp", [(.03, .10), (.10, .06), (.24, -.05), (.25, -.06)], mat("g_shd", (.050, .15, .080), .4, coat=.5), None, n=40).location = (x, y, h - .95)
                ball(m, None, (x, y, h - 1.0), .085)
            if i < 5:
                l_ = K.light("POINT", (0, y, h - 1.3), 95 * k, (1, .74, .40), .5)
                LS.append(l_)
    K.light("AREA", (-2.8, -2.4, 3.2), 85 * k, (1, .82, .52), 1.8, (0, 2.6, 1.)).visible_glossy = False
    K.light("AREA", (2.8, -1.2, 2.0), 40 * k, (.66, 1, .66), 1.8, (0, 2.6, 1.)).visible_glossy = False
    return PL, m, LS


def miner(i=0, loc=(0, 0, 0), rot=0., s=.96):
    """A man of the mine: helmet with a lamp. Kinds differ by i."""
    M.people()
    k = ("mason", "diver", "clerk1", "sailor", "expert1", "clerk2", "curator")[i % 7]
    from bronze import folk
    f = folk(k, loc, rot, s)
    for o in [o for o in f.H.children if o.name.startswith("cph")]:
        bpy.data.objects.remove(o)
    f.hat = lid(f.H, (0, .0, .350), 1.0, ((.80, .42, .030), (.62, .16, .030), (.16, .26, .060))[i % 3])
    return f


def drum(loc=(0, 0, 0), s=1., c=0, par=None):
    """An oil drum, .88 high, centre at its middle."""
    E = K.empty("drm", loc, par)
    E.scale = (s,) * 3
    m = mat("g_dr%d" % c, ((.66, .24, .030), (.060, .19, .085), (.56, .40, .070), (.36, .085, .026))[c % 4], .4, bump=.25, bscale=12, coat=.6)
    cyl(m, E, (0, 0, 0), .29, .88, n=70, bevel=.012)
    for z in (-.43, -.15, .15, .43):
        ring(m, E, (0, 0, z), .292, .016)
    cyl(IRON(), E, (.14, 0, .445), .035, .02, n=24)
    return E


class Mudflow:
    """A river of mud in the street: a rolling brown surface y0..y1, x -w..w. set(t, z); h(x, y, t)."""

    def __init__(self, w=4., y=(-2, 26), n=(90, 150), m=None):
        self.X, self.Y = np.meshgrid(np.linspace(-w, w, n[0]), np.linspace(*y, n[1]))
        self.o = K.mesh("mdf", np.stack([self.X, self.Y, 0 * self.X], -1).reshape(-1, 3), OK.grid(*n), m or MUD())

    @staticmethod
    def f(x, y, t):
        return .11 * np.sin(1.7 * y + 3.4 * t + .6 * np.sin(1.1 * x)) + .06 * np.sin(2.6 * x + 1.2 * y + 2.6 * t) + .035 * np.sin(5.2 * y - 2.2 * x + 5 * t)

    def set(self, t, z=0.):
        A.put(self.o, np.stack([self.X, self.Y, z + self.f(self.X, self.Y, t)], -1).reshape(-1, 3))

    def h(self, x, y, t, z=0.):
        return z + float(self.f(np.float64(x), np.float64(y), t))


class Cage:
    """The lift: an iron cage on one rope, 1.7 wide, open in front; floor at z = 0. Goes up with E.location."""

    def __init__(self, loc=(0, 0, 0), s=1., top=9.):
        E = self.E = K.empty("cge", loc)
        E.scale = (s,) * 3
        y, i_ = U.SAFF(), IRON()
        box(i_, E, (0, 0, -.05), (2.3, 1.5, .10))
        box(i_, E, (0, 0, 2.25), (2.3, 1.5, .10))
        for x in (-1.12, 1.12):
            for a in (-.72, .72):
                box(y, E, (x, a, 1.1), (.07, .07, 2.3))
            for k in range(6):
                K.tube("cge", [(x, -.72, .25 + .34 * k), (x, .72, .25 + .34 * k)], .013, y, E)
        for k in range(12):
            K.tube("cge", [(-1.1 + .2 * k, .72, 0), (-1.1 + .2 * k, .72, 2.2)], .012, y, E)
        K.tube("cge", [(-.8, 0, 2.3), (0, 0, 2.9), (.8, 0, 2.3)], .035, i_, E)
        K.tube("cge", [(0, 0, 2.9), (0, 0, 2.9 + top)], .026, i_, E)
        ball(glow("g_cgl", (1, .76, .36), 3.4), E, (0, 0, 2.12), .07)
        l_ = K.light("POINT", (0, -.3, 1.95), 46, (1, .78, .45), .2)
        l_.parent = E


# ---------------------------------------------------------------- the table
def glass(loc=(0, 0, 0), s=1., tea=True, fill=.80):
    """A tea glass with a waist, on a saucer; 1 high. Returns (E, tea surface z)."""
    E = K.empty("tgl", loc)
    E.scale = (s,) * 3
    g = K.pbr("g_gls", (.90, .92, .80), .04, coat=1., alpha=.035)
    gl = V.lathe("tgl", [(0, .03), (.24, .03), (.29, .08), (.30, .20), (.245, .46), (.27, .72), (.335, .98), (.350, 1.0), (.325, .98), (.258, .72)], g, E, n=110)
    import frost as X
    X.thin(gl)
    if tea:
        V.lathe("tea", [(0, .05), (.23, .05), (.278, .10), (.285, .20), (.232, .46), (.254, .70), (.290, fill), (0, fill)], mat("g_tea", (.42, .115, .004), .10, coat=1.), E, n=110)
    V.lathe("tgl", [(0, 0), (.30, 0), (.46, .03), (.56, .075), (.565, .085), (.45, .05), (.30, .025), (0, .025)], mat("g_sau", (.84, .74, .52), .25, coat=.9), E, n=110)
    ring(GOLD(), E, (0, 0, .083), .560, .006)
    return E, fill * s


def sugar(par=None, loc=(0, 0, 0), s=.2):
    """A sugar cube that can shrink: E.scale."""
    E = K.empty("sug", loc, par)
    E.scale = (s,) * 3
    box(mat("g_sug", (.92, .84, .66), .7, bump=1., bscale=70), E, (0, 0, 0), (1, 1, 1), bevel=.07)
    return E


def map_(par=None, loc=(0, 0, 0), w=1.9, h=1.15, rot=(0, 0, 0)):
    """The map: ivory paper; the lake in green, a grid, the mine as brown streets, two small rings: here, or here?"""
    E = K.empty("map", loc, par)
    E.rotation_euler = rot
    n = 60
    K.mesh("map", [(w * (i / (n - 1) - .5), h * (j / 19 - .5), .006 * math.sin(7 * i / n)) for j in range(20) for i in range(n)], [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(19) for i in range(n - 1)], mat("g_map", (.80, .68, .44), .85, bump=.3, bscale=20, col2=(.70, .56, .33), cscale=1.5), E)
    lk = [(.62 * w * (.5 + .09 * math.sin(3 * a) + .05 * math.sin(5 * a + 1)) * math.cos(a) * .9 - .10 * w, .74 * h * (.5 + .08 * math.sin(2 * a + 1)) * math.sin(a), .012) for a in np.linspace(0, 2 * PI, 60)]
    K.mesh("map", lk[:-1], [tuple(range(59))], mat("g_mlk", (.10, .26, .13), .8), E, smooth=False)
    K.tube("map", lk, .006, mat("g_mln", (.045, .11, .060), .8), E)
    ln = mat("g_mbr", (.34, .13, .035), .8)
    for i in range(6):
        K.tube("map", [(-.10 * w + .075 * w * i, -.30 * h, .022), (-.10 * w + .075 * w * i, .22 * h, .022)], .006, ln, E)
    for j in range(5):
        K.tube("map", [(-.14 * w, -.28 * h + .115 * h * j, .022), (.31 * w, -.28 * h + .115 * h * j, .022)], .006, ln, E)
    return E


def flash(k):
    """0..1..0 over k 0..1."""
    return math.sin(PI * min(1, max(0, k)))
