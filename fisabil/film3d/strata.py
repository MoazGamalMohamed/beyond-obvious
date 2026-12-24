"""The kit of film 43 «الصفحات الضائعة»: a library cut into a canyon, whose books are layers of rock; Mr. Paper, the librarian, a condor in half-moon glasses; the heaviest book in the world; suspects made of water, ice, rock and heat.

Look: oxblood, ochre, ivory and sage in bands; brass rails; bottle-green lamp shades; a deep green night. No pink, no light blue.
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
    import taiga as A
    import villa as V
    from mathutils import Matrix, Vector                                                              # noqa: F401
    from milpa import glow
    from post import CREAM, INK, LEATHER, PAPER, TOM, hb, keylight                                    # noqa: F401
    from rogue import GOLD, IRON, RL, RR, ball, box, cyl, ease, lerp, mat, ring, seg                  # noqa: F401
    A.SKY.update({
        "lib43": ((.055, .050, .034), [(0, (.030, .016, .008)), (.4, (.11, .065, .028)), (.62, (.020, .055, .040)), (1, (.004, .022, .020))], (-4, -4, 6), .8, (1, .82, .54)),
        "day43": ((.120, .090, .055), [(0, (.24, .085, .035)), (.27, (.94, .62, .26)), (.45, (.52, .56, .34)), (1, (.05, .27, .23))], (5, -3, 7), 2.7, (1, .85, .60)),
        "riv43": ((.110, .080, .048), [(0, (.18, .070, .025)), (.3, (.92, .48, .15)), (.5, (.46, .40, .20)), (1, (.04, .20, .17))], (-5, -2, 7), 2.4, (1, .80, .50)),
        "barb43": ((.105, .095, .062), [(0, (.16, .070, .030)), (.4, (.50, .46, .26)), (1, (.16, .28, .20))], (3, -5, 6), 1.0, (1, .88, .64)),
        "sea43": ((.070, .078, .058), [(0, (.05, .085, .065)), (.27, (.50, .50, .30)), (.42, (.23, .32, .23)), (1, (.045, .12, .10))], (-5, -3, 6), 1.4, (1, .90, .68)),
        "ice43": ((.070, .085, .072), [(0, (.10, .16, .13)), (.28, (.56, .56, .38)), (.42, (.14, .25, .20)), (1, (.008, .035, .032))], (-5, -2, 5), 1.5, (1, .88, .62)),
        "bed43": ((.060, .048, .030), [(0, (.10, .040, .018)), (.4, (.22, .11, .045)), (1, (.030, .040, .024))], (-4, -4, 6), .9, (1, .80, .50)),
        "hot43": ((.050, .024, .010), [(0, (.16, .040, .010)), (.4, (.10, .032, .012)), (1, (.020, .010, .006))], (3, -4, 5), .5, (1, .62, .30)),
        "warm43": ((.050, .062, .042), [(0, (.020, .045, .030)), (.4, (.060, .17, .115)), (1, (.36, .40, .20))], (2, -3, 8), 1.4, (1, .90, .62)),
        "dawn43": ((.085, .070, .045), [(0, (.10, .045, .020)), (.35, (.92, .52, .19)), (.55, (.42, .38, .20)), (1, (.05, .16, .14))], (-5, -3, 5), 1.8, (1, .82, .52))})
except ImportError:                                                 # finish.py reads scene files outside Blender
    pass
PI = math.pi
BANDS = [((.34, .060, .028), (.44, .100, .045)), ((.56, .30, .095), (.66, .40, .15)), ((.62, .50, .30), (.72, .60, .38)), ((.40, .135, .050), (.50, .20, .075)),
         ((.20, .235, .135), (.27, .30, .18)), ((.70, .56, .32), (.60, .44, .22)), ((.24, .085, .045), (.32, .12, .060)), ((.50, .20, .070), (.60, .28, .11))]


def ROCK(n=0):
    c = BANDS[n % len(BANDS)]
    return K.pbr("s_rk%d" % (n % len(BANDS)), c[0], .95, bump=1., bscale=5, col2=c[1], cscale=2.2)


def WAL(n=0):
    return O.WOOD(n % 3)


def SHADE():
    return K.pbr("s_ena", (.018, .13, .065), .22, coat=1.)


def SCHIST(n=0):
    """The very old rock at the bottom: almost black, with glitter and veins."""
    return K.pbr("s_sch%d" % (n % 2), ((.045, .040, .034), (.065, .052, .040))[n % 2], .45, metal=.25, bump=1.2, bscale=7, col2=((.115, .080, .050), (.090, .075, .055))[n % 2], cscale=4.)


# ---------------------------------------------------------------- the two
def _dye(tab):
    for n, c, c2 in tab:
        for m in bpy.data.materials:
            if m.name.startswith(n):
                for nd in m.node_tree.nodes:
                    if nd.type == "VALTORGB":
                        nd.color_ramp.elements[0].color, nd.color_ramp.elements[-1].color = (*c, 1), (*c2, 1)
                i = m.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
                if not i.is_linked:
                    i.default_value = (*c, 1)


def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad the reader: a bottle-green jumper, an oxblood scarf, dark corduroy."""
    z = U.ziad(loc, rot)
    _dye((("z_c25", (.026, .125, .080), (.018, .090, .058)), ("z_o25", (.105, .070, .042), (.075, .050, .030)), ("v_scf", (.42, .055, .022), (.32, .040, .018))))
    return z


def burghi(lamp=True, card=True, k=1.):
    """Burghi the reader: a leather band with a miner's lamp, a library card on a string. Returns b; b_lamp is the glass of the lamp."""
    b = P.burghi(cap=False, pillow=False)
    H_, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    if lamp:
        h = K.empty("bnd", (0, .05, .305), H_)
        h.rotation_euler = (-.20, 0, 0)
        V.lathe("bnd", [(.282, -.028), (.296, -.028), (.296, .032), (.282, .032)], LEATHER(), h, n=60, sy=1.08)
        cyl(O.BRASS(), h, (0, -.335, .015), .070, .07, (PI / 2, 0, 0))
        ball(glow("s_mln", (1, .72, .32), 3.2 * k), h, (0, -.372, .015), (.054, .016, .054))
        ring(O.BRASS(), h, (0, -.374, .015), .058, .009, (PI / 2, 0, 0))
    if card:
        for s in (-1, 1):
            K.tube("crd", [(s * .10, -.09, .47), (s * .075, -.20, .37), (s * .02, -.255, .27)], .006, TOM(), B)
        c = K.empty("crd", (0, -.268, .215), B)
        c.rotation_euler = (-.12, .06, 0)
        hb(CREAM(), c, (0, 0, 0), (.075, .005, .050), bevel=.006)
        ball(U.TEAL(), c, (-.038, -.007, .008), (.018, .003, .022))
        for i in range(3):
            hb(INK(), c, (.022, -.007, .022 - .018 * i), (.032, .001, .004), bevel=0)
    return b


# ---------------------------------------------------------------- eyes for things that have none
class Eyes:
    """Two big cartoon eyes with lids and brows on any thing: put(look, wide, blink, brow)."""

    def __init__(self, par, loc=(0, 0, 0), s=1., gap=.105, lid=None, brow=None, rot=(0, 0, 0)):
        self.E = E = K.empty("eye", loc, par)
        E.scale, E.rotation_euler = (s,) * 3, rot
        self.g = gap
        self.o = []
        for q in (-1, 1):
            w = ball(CREAM(), E, (q * gap, 0, 0), (.085, .055, .100))
            p = ball(INK(), E, (0, 0, 0), .03)
            h = ball(K.pbr("v_gl", (1, 1, .92), .1, emit=(1, 1, .9), es=1.), E, (0, 0, 0), .010)
            li = ball(lid or INK(), E, (0, 0, 0), .09) if lid is not None else None
            b = hb(brow or INK(), E, (0, 0, 0), (.070, .016, .016), bevel=.006)
            self.o.append((q, w, p, h, li, b))

    def put(self, look=(0, 0), wide=.8, blink=9., brow=0.):
        sq = .06 if blink % 3.3 < .12 else 1.
        k = .85 + .22 * wide
        for q, w, p, h, li, b in self.o:
            w.scale = (.085 * k, .055, .100 * k * max(.10, sq))
            p.location = (q * self.g + .034 * look[0], -.046, .036 * look[1])
            p.scale = (.034, .018, .044 * max(.10, sq))
            h.location, h.scale = (p.location.x - .012, -.062, p.location.z + .016), ((.010 if sq > .5 else .0001),) * 3
            if li:
                li.location, li.scale = (q * self.g, .012, .045 + .030 * wide), (.092 * k, .056, .080 * k)
            b.location, b.rotation_euler = (q * self.g, -.030, .125 + .030 * wide + .012 * max(0, brow)), (0, q * .42 * brow, 0)


# ---------------------------------------------------------------- Mr. Paper
def FEAT(n=0):
    return mat("s_ft%d" % (n % 3), ((.026, .024, .020), (.040, .034, .024), (.020, .034, .026))[n % 3], .55, bump=.5, bscale=26)


class Paper:
    """Mr. Paper, the librarian: a condor 1.35 high, hunched in his feathers like a judge in a gown; a ruff of ivory down; a bald orange head; an ivory hook of a beak; half-moon glasses.
    put(t, loc, yaw, head, look, wide, blink, brow, jaw, wing, wing2, lift, turn, nod, tilt, step, fwd, puff): wing = his right (screen left), wing2 = the other; 0 folded .. 1 spread."""

    def __init__(self, s=1., name="mrp", specs=True):
        self.n = name
        E = self.E = K.empty(name, (0, 3, 0))
        E.scale = (s,) * 3
        B = self.B = K.empty(name + "b", (0, 0, 0), E)
        V.lathe(name + "b", [(0, .10), (.12, .12), (.20, .24), (.265, .46), (.285, .70), (.265, .90), (.20, 1.04), (.10, 1.10), (0, 1.11)], FEAT(0), B, n=50, sy=.92)
        r = random.Random(4)
        for j in range(9):
            z = .22 + .093 * j
            R_ = float(np.interp(z, [.12, .24, .46, .70, .90, 1.04], [.12, .20, .265, .285, .265, .20]))
            for i in range(15):
                a = 2 * PI * (i + .5 * (j % 2)) / 15 + r.uniform(-.05, .05)
                o = ball(FEAT(i + j), B, (R_ * math.cos(a), .92 * R_ * math.sin(a), z), (.066, .020, .092), (0, 0, a + PI / 2))
                o.rotation_mode = "ZXY"
                o.rotation_euler = (.24 if j < 5 else -.30, 0, a + PI / 2)
        self.N = K.tube(name + "n", [(0, 0, 0)] * 6, .080, mat("s_nk", (.58, .20, .055), .6, bump=.8, bscale=20, sss=.1), E, [1.3, 1.1, 1., .95, .95, 1.])
        self.R = K.empty(name + "r", (0, 0, 0), E)
        dn = mat("s_dwn", (.66, .58, .42), .95, bump=1., bscale=20)
        for q in range(2):
            for i in range(17):
                a = 2 * PI * (i + .5 * q) / 17
                o = ball(dn, self.R, ((.135 + .035 * q) * math.cos(a), (.120 + .035 * q) * math.sin(a), -.025 - .030 * q), (.032, .075, .026))
                o.rotation_mode = "ZXY"
                o.rotation_euler = (.55 + .3 * q, 0, a - PI / 2)
        H_ = self.H = K.empty(name + "h", (0, 0, 0), E)
        sk = mat("s_skn", (.62, .215, .060), .55, bump=.7, bscale=22, sss=.12)
        ball(sk, H_, (0, 0, .02), (.115, .150, .120))
        ball(sk, H_, (0, -.09, -.020), (.085, .11, .080))
        for i in range(5):
            ball(sk, H_, (0, -.02 + .045 * i, .140 - .012 * i * i * .5), (.020, .030, .030))
        for i in range(9):                                                               # three stubborn hairs, and their friends
            K.tube(name + "a", [(.05 * math.cos(i), .09 + .01 * (i % 3), .11), (.07 * math.cos(i), .13, .16), (.09 * math.cos(i), .19, .155)], .005, INK(), H_, [1, .8, .3])
        bk = K.pbr("s_bek", (.74, .60, .36), .35, coat=.7, bump=.2, bscale=20)
        K.tube(name + "k", [(0, -.14, .012), (0, -.225, .016), (0, -.300, -.012), (0, -.335, -.070), (0, -.318, -.115)], .052, bk, H_, [1.15, 1.05, .85, .5, .10])
        self.J = K.empty(name + "j", (0, -.13, -.055), H_)
        K.tube(name + "j", [(0, 0, 0), (0, -.09, -.004), (0, -.155, -.016)], .034, bk, self.J, [1.1, .9, .3])
        self.Y = Eyes(H_, (0, -.118, .062), .60, gap=.115, lid=sk, brow=INK())
        if specs:
            for q in (-1, 1):
                pts = [(q * .064 + .052 * math.cos(a), -.232 + .010 * abs(math.cos(a)), .022 + .048 * math.sin(a)) for a in np.linspace(PI, 2 * PI, 16)]
                K.tube(name + "g", pts + [pts[0]], .0065, O.BRASS(), H_)
                K.tube(name + "g", [(q * .116, -.222, .022), (q * .128, -.10, .050), (q * .110, .03, .060)], .005, O.BRASS(), H_)
            K.tube(name + "g", [(-.014, -.238, .022), (0, -.250, .034), (.014, -.238, .022)], .0065, O.BRASS(), H_)
        self.W = []
        for q in (-1, 1):
            w = K.empty(name + "w", (0, 0, 0), E)
            w.rotation_mode = "YXZ"
            K.tube(name + "w", [(0, 0, 0), (q * .28, -.02, .03), (q * .62, -.03, .0), (q * .86, -.03, -.03)], .060, FEAT(1), w, [1.3, 1.15, .9, .5])
            F = []
            for i in range(15):
                f = i / 14
                L_ = .24 + .20 * math.sin(PI * min(1, .25 + .55 * f)) + .10 * f
                an = -q * (.02 + 1.15 * f ** 1.7)
                fe = K.empty(name + "f", (q * (.06 + .80 * f), .015 - .008 * (i % 2), -.01), w)
                fe.rotation_euler = (0, an, 0)
                ball(FEAT(i), fe, (0, 0, -L_ * .52), (.055, .012, L_ * .60))
                if i > 1:
                    ball(dn, fe, (0, -.006, -L_ * .18), (.036, .010, .070))
                F.append(fe)
            self.W.append((q, w, F))
        self.L = []
        for q in (-1, 1):
            f = K.empty(name + "l", (q * .10, -.02, 0), E)
            cyl(sk, f, (0, .02, .09), .024, .16)
            for a in (-.5, 0, .5):
                K.tube(name + "l", [(0, 0, .035), (.09 * math.sin(a), -.08, .030), (.15 * math.sin(a), -.15, .008)], .020, sk, f, [1.1, 1., .4])
            self.L.append((q, f))

    def put(self, t, loc=(0, 3, 0), yaw=0., head=(0, 0, 0), look=(0, 0), wide=.3, blink=9., brow=-.4, jaw=0., wing=0., wing2=None, lift=0., turn=0., nod=0., tilt=0., step=None, fwd=0., puff=0., lean=0.):
        E = self.E
        E.location, E.rotation_euler = loc, (lean, .05 * math.sin(step) if step is not None else 0, yaw)
        br = .008 * math.sin(1.9 * t)
        self.B.scale = (1 + .07 * puff + br, 1 + .07 * puff + br, 1 + .02 * puff)
        hd = Vector((head[0], -.20 + head[1], 1.235 + head[2] + br))
        nb = Vector((0, .0, 1.02))
        A.pts(self.N, [tuple(nb.lerp(hd, j / 5) + Vector((0, .05 * math.sin(PI * j / 5), .03 * math.sin(PI * j / 5)))) for j in range(6)])
        self.R.location = nb.lerp(hd, .16) + Vector((0, .03, .03))
        self.R.scale = (1 + .25 * puff,) * 3
        self.R.rotation_euler = (.28, 0, .3 * turn)
        self.H.location, self.H.rotation_euler = hd, (nod, tilt, turn)
        self.J.rotation_euler.x = .5 * jaw
        self.Y.put(look, wide, blink, brow)
        for q, w, F in self.W:
            k = wing if (wing2 is None or q < 0) else wing2
            w.location = (q * lerp(.21, .20, k), lerp(-.03, .02, k), 1.0 + br)
            w.rotation_euler = (0, q * (lerp(1.34, .06, k) - .9 * lift * k), -q * (lerp(-.32, .06, k) + fwd * k))
            w.scale = (lerp(.86, 1., k), 1, lerp(.62, 1., k))
            for i, fe in enumerate(F):
                f = i / 14
                fe.rotation_euler.y = -q * lerp(.02 + .10 * f, .02 + 1.15 * f ** 1.7, k) + .02 * math.sin(3 * t + i) * k
        for q, f in self.L:
            p = (step + (PI if q > 0 else 0)) if step is not None else None
            f.location = (q * .10, -.02 + (.10 * math.cos(p) if step is not None else 0), .07 * max(0, math.sin(p)) if step is not None else 0)

    def tip(self, s=-1, r=.80):
        """The end of a wing in the world (s = -1: screen left)."""
        bpy.context.view_layer.update()
        return self.W[0 if s < 0 else 1][1].matrix_world @ Vector((s * r, -.03, -.03))


# ---------------------------------------------------------------- rock in bands
def strata(path, z0=0., z1=4., n=14, seed=1, depth=.16, talus=.0, par=None, first=0, m=None, side=1, rough=.10, step=.25, order=None, mats=None):
    """A wall of layers along a path of (x, y): every layer is a slab of its own, thick or thin, one a little out, one a little in. side = +1: the face looks to the right of the path's direction."""
    p = np.array(path, float)
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
    k = max(2, int(d[-1] / step))
    u = np.linspace(0, d[-1], k)
    x, y = np.interp(u, d, p[:, 0]), np.interp(u, d, p[:, 1])
    if len(p) > 2:                                                                  # soften the corners
        for _ in range(6):
            x[1:-1], y[1:-1] = (x[:-2] + 2 * x[1:-1] + x[2:]) / 4, (y[:-2] + 2 * y[1:-1] + y[2:]) / 4
    tx, ty = np.gradient(x), np.gradient(y)
    L_ = np.hypot(tx, ty) + 1e-9
    nx, ny = side * ty / L_, -side * tx / L_
    r = np.random.default_rng(seed)
    h = r.uniform(.5, 1.6, n)
    h = h / h.sum() * (z1 - z0)
    z = z0
    out = []
    for i in range(n):
        o = depth * r.uniform(-1, 1) + talus * (1 - (z + h[i] / 2 - z0) / (z1 - z0))
        w = rough * (np.sin(1.7 * u + r.uniform(0, 6)) * .5 + np.sin(4.1 * u + r.uniform(0, 6)) * .3 + np.sin(9.7 * u + r.uniform(0, 6)) * .2)
        b = min(.035, h[i] * .2)
        rows = [(-.9, z), (o - b, z), (o, z + b), (o + .012 * r.uniform(-1, 1), z + h[i] * .5), (o, z + h[i] - b), (o - b, z + h[i]), (-.9, z + h[i])]
        v = np.concatenate([np.stack([x + nx * (q + (w if 0 < j < 6 else 0)), y + ny * (q + (w if 0 < j < 6 else 0)), np.full(k, zz)], -1) for j, (q, zz) in enumerate(rows)])
        mt = mats[i % len(mats)] if mats else m or ROCK((order[i % len(order)] if order else first + int(r.integers(0, 8))))
        out.append(K.mesh("str", v, OK.grid(k, 7) + [tuple(j * k for j in range(7)), tuple(j * k + k - 1 for j in range(6, -1, -1))], mt, par))
        z += h[i]
    return out


def flags(size=(18, 14), y=4, seed=3, col=((.30, .155, .075), (.40, .23, .12)), z=0., rough=.38):
    """A floor of worn flagstones."""
    m = K.pbr("s_flg", col[0], rough, bump=.8, bscale=6, col2=col[1], cscale=1.6, coat=.25)
    m2 = K.pbr("s_flh", tuple(.82 * q for q in col[0]), rough, bump=.8, bscale=6, col2=tuple(.86 * q for q in col[1]), cscale=1.6, coat=.25)
    r = random.Random(seed)
    hb(mat("s_fug", (.060, .035, .020), .95), None, (0, y, z - .06), (size[0] / 2, size[1] / 2, .03), bevel=0)
    Y = y - size[1] / 2
    while Y < y + size[1] / 2:
        d, X = r.uniform(.55, .85), -size[0] / 2
        while X < size[0] / 2:
            w = r.uniform(.6, 1.3)
            hb(m if r.random() < .55 else m2, None, (X + w / 2, Y + d / 2, z - .04 + r.uniform(-.004, .004)), (w / 2 - .012, d / 2 - .012, .04), (r.uniform(-.004, .004), r.uniform(-.004, .004), 0), bevel=.012)
            X += w
        Y += d


def lamp(x, y, z, watt=40, s=1., cord=1.6):
    """A bottle-green shade on a brass chain."""
    if cord:
        cyl(O.BRASS(), None, (x, y, z + cord / 2 + .16 * s), .009, cord)
    E = K.empty("slm", (x, y, z))
    E.scale = (s,) * 3
    V.lathe("slm", [(.03, .20), (.08, .17), (.13, .11), (.25, .02), (.275, 0), (.245, .012), (.06, .13)], SHADE(), E, n=50)
    ring(O.BRASS(), E, (0, 0, .0), .272, .008)
    ball(O.BRASS(), E, (0, 0, .205), .030)
    ball(glow("s_blb", (1, .64, .24), 5.), E, (0, 0, .035), .055)
    if watt:
        K.light("SPOT", (x, y, z), watt * 6, (1, .76, .42), .15, (x, y + .01, 0), angle=130, blend=.8).visible_glossy = False
    return E


def stonebooks(x0, x1, y, z, seed=1, hmax=.42, d=.16, par=None, lean=True):
    """A row of books whose backs are slabs of rock."""
    r = random.Random(seed)
    x = x0
    while x < x1 - .05:
        w, h = r.uniform(.045, .105), r.uniform(.62, 1.) * hmax
        a = r.choice((0, 0, 0, 0, .10)) if lean else 0
        hb(ROCK(r.randrange(8)), par, (x + w, y, z + h / 2 + .004), (w * .94, d, h / 2), (0, a, 0), bevel=.012)
        if r.random() < .5:
            hb(O.BRASS(), par, (x + w, y - d - .002, z + h * .78), (w * .80, .003, .008), (0, a, 0), bevel=0)
        x += 2 * w + .006 + .06 * a


def library(k=1., y=6.4, look="lib43", lamps=True, shelves=True, stars_=True, top=4.6, seed=5):
    """The reading room at the bottom of the canyon: bands of rock on three sides, cut into shelves; brass rails with lamps; above it the night."""
    P.air(look, .8 * k)
    flags((17, 15), 4.2)
    strata([(-10, -2), (-6.3, 2.2), (-5.2, y - .6), (-3.6, y + .5), (0, y + .7), (3.6, y + .5), (5.2, y - .6), (6.3, 2.2), (10, -2)], 0, top, 15, seed, .14, .30, side=1, rough=.07)
    strata([(-14, 6), (-7, y + 5), (-2.2, y + 6.5), (1.6, y + 5.6), (7, y + 6), (14, 5)], 2., 10.5, 22, seed + 4, .5, 2.2, side=1, rough=.4, step=.5)
    if shelves:
        n = 0
        for sx in (-1, 1):                                                                 # niches with books
            for j in range(4):
                z = .55 + .72 * j
                for i in range(2):
                    x = sx * (1.95 + 1.72 * i)
                    yy = y + .02 - .16 * i * 1.2
                    hb(INK(), None, (x, yy + .10, z + .27), (.78, .24, .29), (0, 0, -sx * .10 * i), bevel=.03)
                    hb(O.BRASS(), None, (x, yy - .19, z - .012), (.80, .030, .014), (0, 0, -sx * .10 * i), bevel=.004)
                    g = K.empty("shl", (x, yy - .03, z), None)
                    g.rotation_euler = (0, 0, -sx * .10 * i)
                    stonebooks(-.74, .74, 0, 0, 11 * n + seed, .47, .15, g)
                    n += 1
        for z in (2.55,):
            K.tube("rai", [(-4.8, y - 1.15, z), (-3.2, y - .75, z), (0, y - .62, z), (3.2, y - .75, z), (4.8, y - 1.15, z)], .022, O.BRASS(), None)
    if lamps:
        for x, yy, q in ((-2.3, 3.0, 1.), (2.3, 3.0, 1.), (0, 5.0, .8)):
            lamp(x, yy, 2.75, 44 * k * q, 1., 4.)
    if stars_:
        r = random.Random(8)
        g = glow("s_str", (1, .86, .56), 3.)
        for i in range(70):
            ball(g, None, (r.uniform(-34, 34), 60, r.uniform(17, 46)), r.uniform(.05, .13))


class Ladder:
    """A ladder of brass and walnut on a rail; loc.x moves it, wheels turn."""

    def __init__(self, x=0., y=5.6, h=2.6):
        self.E = K.empty("lad", (x, y, 0))
        for s in (-1, 1):
            K.tube("lad", [(s * .24, -.55, .05), (s * .20, .05, h)], .028, WAL(1), self.E)
        for i in range(9):
            f = (i + .8) / 9.5
            cyl(O.BRASS(), self.E, (0, lerp(-.55, .05, f), lerp(.05, h, f)), .016, .46, (0, PI / 2, 0))
        self.w = [ring(O.BRASS(), self.E, (s * .24, -.56, .055), .045, .014, (0, PI / 2, 0)) for s in (-1, 1)]


def pulpit(loc=(0, 4.4, 0), s=1., rot=0.):
    """The high desk of the librarian: bands of rock, a walnut top, a green lamp, a bell. The top is at z = 1.0 * s."""
    E = K.empty("plp", loc)
    E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
    z = 0
    for i, (h, w) in enumerate(((.12, .98), (.16, .90), (.10, .93), (.22, .88), (.12, .92), (.20, .88))):
        hb(ROCK((6, 1, 4, 0, 2, 3)[i]), E, (0, 0, z + h / 2), (w, .40, h / 2), bevel=.02)
        z += h
    hb(WAL(0), E, (0, -.02, z + .03), (1.04, .48, .035), bevel=.012)
    V.lathe("bel", [(0, .070), (.035, .062), (.062, .025), (.070, 0)], O.BRASS(), E, n=30).location = (.78, -.18, z + .066)
    ball(O.BRASS(), E, (.78, -.18, z + .142), .012)
    return E


# ---------------------------------------------------------------- the book of the Earth
class Book:
    """The heaviest book in the world, open: covers of dark rock with brass corners, two blocks of pages in bands, a jagged gap where pages are missing. w = half width.
    set(op, gap, turn): op 0..1 opens the covers, gap 0..1 shows the torn edge, turn 0..1 one page on its way over."""

    def __init__(self, loc=(0, 3, 1.), s=1., rot=(0, 0, 0), par=None, n=9, seed=2):
        E = self.E = K.empty("bok", loc, par)
        E.scale, E.rotation_euler = (s,) * 3, rot
        self.n = n
        self.side = []
        r = random.Random(seed)
        for q in (-1, 1):
            S_ = K.empty("bks", (0, 0, .03), E)
            hb(SCHIST(0), S_, (q * .52, 0, -.022), (.53, .70, .028), bevel=.012)
            for cx, cy in ((1.0, -.64), (1.0, .64)):
                hb(O.BRASS(), S_, (q * cx, cy, -.020), (.060, .075, .036), bevel=.012)
            for i in range(n):
                w = .485 - .006 * i + r.uniform(-.008, .008)
                hb(ROCK((i * 3 + (2 if q > 0 else 0)) % 8), S_, (q * (w + .012), r.uniform(-.006, .006), .018 + .022 * i), (w, .645 + r.uniform(-.010, .010), .0105), bevel=.004)
            hb(PAPER(0), S_, (q * .49, 0, .018 + .022 * n), (.47, .63, .006), bevel=.003)
            for c in range(2):
                for j in range(13):
                    hb(INK(), S_, (q * (.27 + .43 * c), .52 - .085 * j, .0255 + .022 * n), (.175 if (j + c) % 5 else .11, .011, .0015), bevel=0)
            self.side.append((q, S_))
        self.tear = K.empty("tea", (0, 0, .235), E)
        for i in range(24):                                                               # the torn edge along the spine
            f = i / 23
            for q in (-1, 1):
                h = r.uniform(.03, .10)
                K.mesh("tea", [(q * .008, -.63 + 1.26 * f - .027, 0), (q * .008, -.63 + 1.26 * f + .027, 0), (q * (.020 + .5 * h), -.63 + 1.26 * f + r.uniform(-.02, .02), h)], [(0, 1, 2), (2, 1, 0)], CREAM(), self.tear)
        self.pg = K.mesh("pgt", np.zeros((14 * 2, 3)), OK.grid(14, 2), PAPER(0), E)

    def set(self, op=1., gap=0., turn=-1.):
        for q, S_ in self.side:
            S_.rotation_euler = (0, -q * (1 - op) * PI / 2 * .98, 0)
        self.tear.scale = (1, 1, max(.0001, gap))
        z0 = .25
        if 0 <= turn <= 1:
            a = np.linspace(0, 1, 14)
            th = PI * turn + .55 * np.sin(PI * turn) * (a - .5)
            x, z = .92 * np.cumsum(np.cos(th)) / 14, .92 * np.cumsum(np.sin(th)) / 14
            A.put(self.pg, np.stack([np.concatenate([x, x]), np.repeat([-.62, .62], 14), z0 + np.concatenate([z, z]).clip(0)], -1))
        else:
            A.put(self.pg, np.full((28, 3), (0, 0, -5.)))


def bookclosed(par=None, loc=(0, 0, 0), s=1., rot=(0, 0, 0), n=9):
    """The same book, shut, lying flat: 1.0 wide, 1.4 deep, .30 high; origin at the bottom."""
    E = K.empty("bkc", loc, par)
    E.scale, E.rotation_euler = (s,) * 3, rot
    hb(SCHIST(0), E, (0, 0, .020), (.52, .70, .020), bevel=.010)
    hb(SCHIST(0), E, (0, 0, .290), (.52, .70, .020), bevel=.010)
    hb(SCHIST(1), E, (-.505, 0, .155), (.022, .70, .150), bevel=.015)
    r = random.Random(3)
    for i in range(n):
        hb(ROCK((i * 3) % 8), E, (r.uniform(-.008, .008), r.uniform(-.01, .01), .054 + .0255 * i), (.475, .655, .0120), bevel=.004)
    for cx in (-1, 1):
        for cy in (-1, 1):
            hb(O.BRASS(), E, (cx * .47, cy * .655, .300), (.065, .060, .016), bevel=.010)
    ring(O.BRASS(), E, (0, 0, .312), .20, .014)
    ball(SHADE(), E, (0, 0, .306), (.17, .17, .022))
    return E


# ---------------------------------------------------------------- small things
def dirham(par=None, loc=(0, 0, 0), s=1., rot=(0, 0, 0)):
    """A gold coin, .10 in radius, faces -y."""
    E = K.empty("dir", loc, par)
    E.scale, E.rotation_euler = (s,) * 3, rot
    cyl(GOLD(), E, (0, 0, 0), .10, .016, (PI / 2, 0, 0))
    ring(GOLD(), E, (0, -.009, 0), .086, .006, (PI / 2, 0, 0))
    for i in range(3):
        hb(O.BRASS(), E, (0, -.010, .030 - .030 * i), (.050 - .012 * (i % 2), .003, .007), bevel=.002)
    return E


def stamper(par=None, s=1.):
    """A stamp with a walnut knob; origin at the rubber."""
    E = K.empty("stm", (0, 0, 0), par)
    E.scale = (s,) * 3
    hb(TOM(), E, (0, 0, .010), (.10, .065, .010), bevel=.004)
    hb(O.BRASS(), E, (0, 0, .045), (.105, .070, .026), bevel=.010)
    V.lathe("stm", [(.024, .07), (.020, .13), (.050, .19), (.056, .23), (.036, .27), (0, .28)], WAL(1), E, n=30)
    return E


class Bill:
    """The fine: a ribbon of paper that grows. put(pts, up): the centre line; w wide; rows of ink and red zeros on it."""

    def __init__(self, w=.16, n=50, name="bil"):
        self.w, self.n = w, n
        self.o = K.mesh(name, np.zeros((2 * n, 3)), OK.grid(2, n), PAPER(0), None)
        self.o.modifiers.new("s", "SOLIDIFY").thickness = .003
        self.k = [hb(INK() if i % 3 else TOM(), None, (0, 0, -9), (w * (.62 if i % 2 else .42), .0015, .006), bevel=0) for i in range(n // 2 - 2)]

    def put(self, P_, side=(1, 0, 0), front=(0, -1, 0)):
        """P_ = points; side = the direction across the ribbon."""
        p = np.array(P_, float)
        d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
        u = np.linspace(0, d[-1], self.n)
        q = np.stack([np.interp(u, d, p[:, j]) for j in range(3)], -1)
        s = np.array(side, float) * self.w
        A.put(self.o, np.stack([q - s, q + s], 1).reshape(-1, 3))
        X = Vector(side).normalized()
        for i, o in enumerate(self.k):
            j = 2 * i + 2
            tg = Vector(q[min(j + 1, self.n - 1)] - q[j - 1])
            if tg.length < 1e-6:
                tg = Vector((0, 0, -1e-3))
            tg.normalize()
            N = X.cross(tg)
            if N.dot(Vector(front)) < 0:
                N = -N
            m = Matrix((X, -N, X.cross(-N))).transposed()
            o.location = Vector(q[j]) + N * .004
            o.rotation_mode = "QUATERNION"
            o.rotation_quaternion = m.to_quaternion()


# ---------------------------------------------------------------- the suspects
def WATER():
    """Water that one can see is water: deep blue-green, clear, with ripples."""
    m = K.pbr("s_wtc", (.030, .20, .27), .04, coat=1., bump=.35, bscale=5, col2=(.10, .36, .34), cscale=1.4)
    I = m.node_tree.nodes["Principled BSDF"].inputs
    I["Transmission Weight"].default_value, I["IOR"].default_value = .62, 1.30
    return m


class River:
    """The river as a person: a thick column of brown-green water that pours round and round and stands up; two eyes, a foam moustache. put(t, pts, look...): pts = 5 to 8 points from tail to head."""

    def __init__(self, r=.24, name="riv", n=60, tache=True):
        self.n, self.r = n, r
        self.m = WATER()
        self.o = K.mesh(name, np.zeros((n * 28, 3)), [(j * 28 + i, j * 28 + (i + 1) % 28, (j + 1) * 28 + (i + 1) % 28, (j + 1) * 28 + i) for j in range(n - 1) for i in range(28)], self.m, None)
        self.H = K.empty(name + "h", (0, 0, 0))
        self.Y = Eyes(self.H, (0, -r * .92, .05), 1.15, gap=.10, brow=mat("s_foa", (.72, .74, .56), .9, bump=1., bscale=16))
        fo = mat("s_foa", (.72, .74, .56), .9, bump=1., bscale=16)
        if tache:
            for q in (-1, 1):
                for i in range(5):
                    ball(fo, self.H, (q * (.03 + .052 * i), -r * (1.02 - .03 * i * i * .5), -.115 - .010 * i + .016 * i * i * .4), .046 - .005 * i)
        rr = random.Random(5)
        self.F = [(ball(fo, None, (0, 0, -9), .03), rr.uniform(.35, 1.), rr.random(), rr.uniform(0, 2 * PI), rr.uniform(.05, .14)) for _ in range(64)]
        self.C = [(ball(fo, self.H, (0, 0, 0), .04), i, rr.uniform(0, 6)) for i in range(17)]                   # the crest: a wave that breaks forward
        self.P = [(ball(self.m, None, (0, 0, -9), rr.uniform(.012, .030)), rr.random(), rr.uniform(0, 2 * PI)) for _ in range(18)]

    def put(self, t, pts, look=(0, 0), wide=.8, blink=9., brow=0., yaw=0., head=1.15, tail=.42, nod=0.):
        p = np.array(pts, float)
        d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
        u = np.linspace(0, d[-1], self.n)
        q = np.stack([np.interp(u, d, p[:, j]) for j in range(3)], -1)
        for _ in range(16):
            q[1:-1] = (q[:-2] + 2 * q[1:-1] + q[2:]) / 4
        T_ = np.gradient(q, axis=0)
        T_ /= np.linalg.norm(T_, axis=1)[:, None] + 1e-9
        s = np.cross(T_, (.02, -1., .01))
        s /= np.linalg.norm(s, axis=1)[:, None] + 1e-9
        b = np.cross(s, T_)
        f = np.linspace(0, 1, self.n)
        a = np.linspace(0, 2 * PI, 28, endpoint=False)
        R_ = self.r * np.interp(f, [0, .05, .5, .85, .95, 1], [.15, tail, .85, head, head * .85, .05])
        rr = R_[:, None] * (1 + .13 * np.sin(3 * a[None] + 16 * f[:, None] - 6 * t) + .06 * np.sin(5 * a[None] - 26 * f[:, None] + 8 * t) + .05 * np.sin(30 * f[:, None] - 9 * t))
        A.put(self.o, (q[:, None] + rr[..., None] * (np.cos(a)[None, :, None] * s[:, None] + np.sin(a)[None, :, None] * b[:, None])).reshape(-1, 3))
        i = int(.92 * self.n)
        self.H.location, self.H.rotation_euler = q[i], (nod, 0, yaw)
        self.Y.put(look, wide, blink, brow)
        for o, c, g, w, v in self.F:                                                     # foam: flat streaks that lie on the water and run with it
            g = (g + v * t) % 1
            j = min(self.n - 1, int(g * .86 * self.n))
            an = w + 14 * v * t
            nn = Vector(math.cos(an) * s[j] + math.sin(an) * b[j])
            tg = Vector(T_[j])
            o.location = Vector(q[j]) + nn * float(R_[j]) * 1.03
            o.rotation_mode = "QUATERNION"
            o.rotation_quaternion = Matrix((tg, nn.cross(tg), nn)).transposed().to_quaternion()
            z_ = c * (.35 + .65 * float(R_[j]) / self.r) * self.r / .2
            o.scale = (.085 * z_, .020 * z_, .007)
        r = self.r * head
        for o, k, p_ in self.C:
            x = (k % 9 - 4) / 4.4 if k < 9 else (k - 9 - 3.5) / 4.4
            back = 0 if k < 9 else 1
            h = (1 - .55 * x * x)
            o.location = (x * r * .98, (-.62 + .75 * back) * r * h + .02 * math.sin(3 * t + p_), r * (.62 + .50 * h + .10 * back) + .018 * math.sin(5 * t + p_))
            o.scale = ((.26 + .05 * math.sin(4 * t + p_)) * r * (.6 + .4 * h),) * 3
        for o, g, w in self.P:                                                              # drops that leave the crest
            g = (g + 1.1 * t) % 1
            o.location = q[i] + np.array([r * math.cos(w) * (1 + 1.1 * g), r * math.sin(w) * (1 + 1.1 * g), r * 1.1 + .35 * g - 1.5 * g * g])


class Ice:
    """The ice as a person: a glacier in a waistcoat of snow, facets, eyes, a drip at the nose. Origin at the floor, 1.5 high."""

    def __init__(self, loc=(0, 3, 0), s=1., par=None, seed=3):
        E = self.E = K.empty("ice", loc, par)
        E.scale = (s,) * 3
        r = np.random.default_rng(seed)
        m = K.pbr("s_ice", (.42, .60, .48), .12, coat=1., bump=.35, bscale=5, col2=(.60, .70, .52), cscale=1.6, sss=.25)
        n, k = 9, 8
        v = []
        for j in range(k):
            f = j / (k - 1)
            R_ = np.interp(f, [0, .15, .6, .85, 1], [.42, .46, .36, .26, .10])
            for i in range(n):
                a = 2 * PI * (i + .5 * (j % 2)) / n
                q = R_ * r.uniform(.86, 1.14)
                v.append((q * math.cos(a), .75 * q * math.sin(a), 1.5 * f + r.uniform(-.04, .04) * (0 < j < k - 1)))
        v.append((.03, 0, 1.62))
        F = []
        for j in range(k - 1):
            for i in range(n):
                a, b, c, d = j * n + i, j * n + (i + 1) % n, (j + 1) * n + i, (j + 1) * n + (i + 1) % n
                F += [(a, b, c), (b, d, c)] if j % 2 == 0 else [(a, d, c), (a, b, d)]
        F += [((k - 1) * n + i, (k - 1) * n + (i + 1) % n, k * n) for i in range(n)]
        K.mesh("ice", v, F, m, E, smooth=False).modifiers.new("b", "BEVEL").width = .018
        sn = mat("s_snw", (.78, .78, .64), .9, bump=.8, bscale=12, sss=.2)
        for i in range(9):
            a = 2 * PI * i / 9
            ball(sn, E, (.10 * math.cos(a), .08 * math.sin(a), 1.52 + .02 * (i % 2)), (.10, .09, .07))
        ball(sn, E, (0, 0, 1.60), (.13, .11, .09))
        for q in (-1, 1):
            for i in range(4):
                K.prim("cone", "icl", m, E, loc=(q * (.06 + .045 * i), -.27 + .010 * i, .93 - .012 * i), rot=(PI, 0, 0), radius1=.022, radius2=.001, depth=.12 - .018 * i, vertices=8)
        self.Y = Eyes(E, (0, -.300, 1.16), 1.05, gap=.10, brow=sn)
        self.D = ball(K.pbr("s_drp", (.55, .75, .60), .05, coat=1.), E, (0, -.36, 1.0), .02)

    def put(self, t, loc=None, yaw=0., look=(0, 0), wide=.6, blink=9., brow=-.3, tilt=0.):
        if loc:
            self.E.location = loc
        self.E.rotation_euler = (0, tilt, yaw)
        self.Y.put(look, wide, blink, brow)
        f = (t * .7) % 1
        self.D.location, self.D.scale = (0, -.345, 1.02 - .95 * max(0, f - .5) ** 2 * 4), ((.024 * min(1, 2 * f)),) * 3


class Cliff:
    """The wall as a person: a tower of bands with a flat top, thick brows of grass, small feet; crumbs fall off him. Origin at the floor, 1.7 high."""

    def __init__(self, loc=(0, 3, 0), s=1., par=None, w=.44, h=1.55, seed=2):
        E = self.E = K.empty("clf", loc, par)
        E.scale = (s,) * 3
        self.B = K.empty("clb", (0, 0, .12), E)
        r = random.Random(seed)
        z = 0
        i = 0
        while z < h:
            q = r.uniform(.07, .17)
            hb(ROCK((3, 0, 1, 5, 7, 2, 6, 4)[i % 8]), self.B, (r.uniform(-.03, .03), 0, z + q / 2), (w * r.uniform(.90, 1.08), .30 * r.uniform(.92, 1.06), q / 2), (0, 0, r.uniform(-.05, .05)), bevel=.022)
            z += q
            i += 1
        gr = mat("s_grs", (.13, .20, .060), .9, bump=1., bscale=20)
        for j in range(16):
            ball(gr, self.B, (r.uniform(-w, w) * .9, r.uniform(-.22, .22), z + .01), (.09, .08, .045))
        self.Y = Eyes(self.B, (0, -.345, h * .74), 1.2, gap=.11, brow=gr)
        self.mo = hb(INK(), self.B, (0, -.330, h * .48), (.13, .012, .030), bevel=.012)
        for q in (-1, 1):
            ball(ROCK(6), E, (q * .20, -.10, .06), (.14, .20, .07))
        self.C = [(ball(ROCK(q), E, (0, 0, -9), r.uniform(.018, .042)), r.random(), r.choice((-1, 1)) * r.uniform(.8, 1.1), r.uniform(-.2, .1)) for q in range(16)]
        self.w, self.h = w, h

    def put(self, t, loc=None, yaw=0., look=(0, 0), wide=.6, blink=9., brow=-.5, jaw=0., tilt=0., hop=0.):
        if loc:
            self.E.location = loc
        self.E.rotation_euler = (0, 0, yaw)
        self.B.location.z, self.B.rotation_euler = .12 + hop, (0, tilt, 0)
        self.Y.put(look, wide, blink, brow)
        self.mo.scale.z = .010 + .050 * jaw
        for o, f, x, y in self.C:
            g = (f + .45 * t) % 1
            o.location = (x * self.w * (1 + .35 * g), y - .12, (self.h * (.35 + .5 * f)) * (1 - g * g) + .03)


class Heat:
    """The hot rock from below as a person: a big soft drop of glowing dough with a boiler man's cap. Origin at the floor, 1.3 high."""

    def __init__(self, loc=(0, 3, 0), s=1., par=None, cap=True):
        E = self.E = K.empty("hea", loc, par)
        E.scale = (s,) * 3
        m = K.pbr("s_hot", (.52, .105, .018), .5, bump=.8, bscale=4, col2=(.70, .24, .035), cscale=1.6, emit=(1, .27, .035), es=.50)
        self.n, self.k = 40, 26
        self.o = K.mesh("hea", np.zeros((40 * 26, 3)), OK.grid(40, 26), m, E)
        self.Y = Eyes(E, (0, -.42, .78), 1.15, gap=.11, brow=INK())
        self.mo = ball(INK(), E, (0, -.47, .56), (.07, .02, .03))
        self.cap = K.empty("hcp", (0, 0, 1.22), E)
        if cap:
            V.lathe("hcp", [(.20, 0), (.25, .05), (.27, .12), (.20, .16), (0, .17)], mat("s_cap", (.035, .060, .045), .9, bump=.5, bscale=30), self.cap, n=40)
            a, c = np.meshgrid(np.linspace(-1.1, 1.1, 16), np.linspace(0, 1, 5))
            K.mesh("hcp", np.stack([(.20 + .13 * c) * np.sin(a), -(.20 + .13 * c) * np.cos(a), -.03 * c + .012], -1).reshape(-1, 3), OK.grid(16, 5), LEATHER(), self.cap).modifiers.new("s", "SOLIDIFY").thickness = .012
            ball(O.BRASS(), self.cap, (0, -.255, .075), (.045, .015, .045))

    def put(self, t, loc=None, yaw=0., look=(0, 0), wide=.7, blink=9., brow=.2, jaw=0., h=1.25, w=1.):
        if loc:
            self.E.location = loc
        self.E.rotation_euler = (0, 0, yaw)
        a, f = np.meshgrid(np.linspace(0, 2 * PI, 40), np.linspace(0, 1, 26))
        r = w * np.interp(f, [0, .04, .25, .55, .8, .93, 1], [.0, .50, .47, .40, .30, .20, .0]) * (1 + .035 * np.sin(3 * a + 2 * t) + .03 * np.sin(9 * f - 2.6 * t))
        A.put(self.o, np.stack([r * np.cos(a), r * np.sin(a), h * f ** .92 + .0 * a], -1).reshape(-1, 3))
        k = h / 1.25
        self.Y.E.location = (0, -.40 * w - .01, .80 * k)
        self.Y.put(look, wide, blink, brow)
        self.mo.location, self.mo.scale = (0, -.455 * w, .56 * k), (.06 + .02 * jaw, .02, .014 + .05 * jaw)
        self.cap.location, self.cap.rotation_euler = (0, 0, 1.12 * k + .008 * math.sin(3 * t)), (0, .06 * math.sin(1.7 * t), 0)


def crumbs(n=60, seed=1, box_=((-3, 3), (1, 6), (0, 3)), r=(.012, .04)):
    """Grains of rock in the air; f(t, v) moves them round and round in the box."""
    R = random.Random(seed)
    L = [(ball(ROCK(R.randrange(8)), None, (0, 0, -9), R.uniform(*r)), [R.uniform(*b) for b in box_], R.uniform(.6, 1.4)) for _ in range(n)]

    def f(t, v=(0, 0, -.3)):
        for o, p, k in L:
            o.location = tuple(b[0] + (p[j] - b[0] + v[j] * k * t) % (b[1] - b[0]) for j, b in enumerate(box_))
    return f
