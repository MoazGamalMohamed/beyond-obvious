"""The kit of film 41 «سمكة بلا مهد»: an old lady eel from a village well who writes with her body, her glass baby, and the golden sea without a shore.

Look: honey moonlight on green nights, ochre mud and marble, terracotta kitchens, a sea of gold weed over bottle-green water. No light blue, no pink.
"""
import math
import random

try:
    import bpy
    import bronze as Z
    import godwit as P
    import kit as K
    import lost as O
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import taiga as A
    import villa as V
    from mathutils import Vector
    from milpa import glow
    from post import CREAM, INK, LEATHER, PAPER, TOM, WALN, cap, hb, keylight   # noqa: F401
    from rogue import GOLD, IRON, RL, RR, ball, box, cyl, ease, lerp, mat, ring, seg          # noqa: F401
    A.SKY.update({
        "nit41": ((.050, .056, .034), [(0, (.010, .018, .010)), (.27, (.20, .15, .045)), (.36, (.045, .085, .050)), (.55, (.012, .048, .042)), (1, (.004, .018, .020))], (-4, -4, 6), .8, (1, .84, .52)),
        "mud41": ((.110, .085, .050), [(0, (.16, .085, .030)), (.27, (1., .47, .11)), (.40, (.62, .42, .14)), (1, (.085, .24, .16))], (5, -3, 6), 2.4, (1, .82, .54)),
        "rom41": ((.105, .072, .040), [(0, (.12, .050, .020)), (.4, (.58, .30, .11)), (1, (.30, .22, .10))], (-3, -5, 6), 1.1, (1, .82, .54)),
        "tri41": ((.085, .080, .050), [(0, (.050, .040, .020)), (.4, (.30, .32, .17)), (1, (.12, .19, .12))], (3, -5, 6), .9, (1, .86, .60)),
        "sea41": ((.095, .090, .060), [(0, (.020, .075, .060)), (.27, (1., .72, .30)), (.36, (.62, .56, .28)), (.60, (.18, .32, .21)), (1, (.035, .13, .105))], (5, 4, 3.4), 2.6, (1, .80, .46)),
        "dep41": ((.020, .030, .022), [(0, (.002, .012, .010)), (.5, (.008, .050, .040)), (1, (.035, .16, .11))], (-2, -4, 7), .25, (1, .86, .60)),
        "rai41": ((.036, .042, .032), [(0, (.008, .012, .008)), (.27, (.075, .080, .045)), (.45, (.026, .046, .036)), (1, (.008, .018, .018))], (-4, -3, 6), .4, (.86, 1, .74))})
except ImportError:                                                 # finish.py reads scene files outside Blender
    pass
PI = math.pi


# ---------------------------------------------------------------- the two
def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad on the road: a moss-green jumper, a mustard scarf, tobacco trousers."""
    z = U.ziad(loc, rot)
    for n, c, c2 in (("z_c25", (.085, .155, .050), (.060, .115, .038)), ("z_o25", (.17, .090, .035), (.125, .066, .026))):
        for m in bpy.data.materials:
            if m.name.startswith(n):
                for nd in m.node_tree.nodes:
                    if nd.type == "VALTORGB":
                        nd.color_ramp.elements[0].color, nd.color_ramp.elements[-1].color = (*c, 1), (*c2, 1)
                i = m.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
                if not i.is_linked:
                    i.default_value = (*c, 1)
    return z


def burghi(hat=True, band=True):
    """Burghi the anglerman: a tobacco flat cap with a cork float on a string, a tomato neckerchief."""
    b = P.burghi(cap=False, pillow=False)
    H_, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    if hat:
        h = K.empty("ang", (0, .045, .335), H_)
        h.rotation_euler = (-.12, .06, 0)
        m = mat("e_cap", (.36, .17, .045), .95, bump=.6, bscale=34, col2=(.24, .13, .040), cscale=9)
        V.lathe("ang", [(.236, -.03), (.250, .0), (.300, .045), (.325, .085), (.300, .125), (.18, .155), (0, .160)], m, h, n=60, sy=1.08)
        ball(m, h, (0, -.29, .030), (.190, .140, .020), (.10, 0, 0))
        ball(m, h, (0, 0, .160), .024)
        K.tube("ang", [(.28, -.12, .09), (.31, -.15, .05), (.315, -.16, -.02)], .004, CREAM(), h)
        ball(TOM(), h, (.315, -.16, -.045), (.024, .024, .034))
        ball(CREAM(), h, (.315, -.16, -.030), (.0245, .0245, .012))
    if band:
        for i in range(12):
            a = 2 * PI * i / 12
            ball(TOM(), B, (.155 * math.cos(a), .150 * math.sin(a), .432), (.050, .040, .026), (0, 0, a))
        for s in (-1, 1):
            ball(TOM(), B, (s * .045, -.205, .385), (.022, .012, .052), (0, -s * .5, 0))
    return b


# ---------------------------------------------------------------- lines to lie on
def even(C, n=90):
    """n points at equal steps on a smooth line through the control points C (2 or 3 numbers each)."""
    C = [np.array(c, float) for c in C]
    C = [2 * C[0] - C[1]] + C + [2 * C[-1] - C[-2]]
    q = []
    for a, b, c, d in zip(C, C[1:], C[2:], C[3:]):
        for u in np.linspace(0, 1, 24, endpoint=False):
            q.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    q = np.array(q + [C[-2]])
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]
    w = np.linspace(0, s[-1], n)
    return np.stack([np.interp(w, s, q[:, k]) for k in range(q.shape[1])], 1)


SIGN = dict(                                                         # from the head to the tail, x and z; about 1.3 high
    ask=[(.36, .86), (.30, 1.10), (.06, 1.24), (-.22, 1.17), (-.36, .92), (-.28, .68), (-.08, .54), (.0, .40), (.0, .22)],
    heart=[(.03, .98), (.12, 1.17), (.36, 1.26), (.58, 1.10), (.58, .82), (.34, .46), (.0, .12), (-.34, .46), (-.58, .82), (-.58, 1.10), (-.36, 1.26), (-.12, 1.17), (-.04, .99)],
    house=[(-.46, .05), (-.47, .40), (-.47, .72), (-.24, .98), (.0, 1.22), (.24, .98), (.47, .72), (.47, .40), (.46, .05), (.16, .04), (.15, .26), (.0, .40), (-.15, .26), (-.16, .04)],
    arrow=[(.36, 1.02), (.56, .84), (.78, .66), (.56, .48), (.36, .30), (.56, .50), (.68, .66), (.36, .665), (-.10, .66), (-.70, .66)],
    no=[(.46, 1.26), (.30, .92), (.10, .55), (-.12, .24), (-.20, .08), (.0, .02), (.24, .06), (.26, .22), (.06, .46), (-.16, .80), (-.42, 1.24)],
    spiral=[(.03 + .042 * a * math.cos(a), .66 + .042 * a * math.sin(a)) for a in np.arange(1.2, 15., .55)],
    cradle=[(.62, .98), (.60, .66), (.44, .38), (.16, .26), (-.16, .26), (-.44, .38), (-.60, .66), (-.62, .98)],
    bang=[(.0, 1.30), (.01, 1.05), (-.01, .80), (.0, .55), (.0, .36)],
    ring=[(.46 * math.sin(a), .66 + .46 * math.cos(a)) for a in np.linspace(.1, 6.0, 16)],
    bed=[(-.86, .30), (-.62, .30), (-.30, .26), (.10, .27), (.52, .25), (1.0, .26)])


def sign(name, at=(0, 3, 0), s=1., n=90, wob=0., t=0.):
    """The body lies in the figure of a sign, facing us. `no` is the Arabic word لا."""
    q = even(SIGN[name], n)
    i = np.arange(n)
    return np.stack([at[0] + s * q[:, 0] + wob * np.sin(.11 * i - 3 * t), at[1] + .05 * np.sin(.35 * i), at[2] + s * q[:, 1] + wob * np.sin(.16 * i - 2.4 * t + 1)], 1)


def mix(a, b, k):
    return np.asarray(a) * (1 - k) + np.asarray(b) * k


def swim(t, at=(0, 3, 1), L=2., n=90, amp=.10, yaw=0., rise=0., f=4.2, k=2.2):
    """A body that swims: the head at `at`, the tail behind it; yaw 0 = to the right, PI = to the left; waves run down the body (up and down in the picture)."""
    s = np.linspace(0, 1, n)
    w = amp * (.25 + .95 * s) * np.sin(2 * PI * k * s * .62 - f * t)
    d = np.array((math.cos(yaw), math.sin(yaw), 0))
    return np.stack([at[0] - L * s * d[0], at[1] - L * s * d[1] + .3 * w, at[2] + w - L * s * rise], 1)


def crawl(t, at, L=2., n=90, amp=.13, yaw=0., f=3.4, z=.06):
    """The same on the ground: side to side."""
    s = np.linspace(0, 1, n)
    w = amp * (.2 + 1. * s) * np.sin(7.6 * s - f * t)
    c, q = math.cos(yaw), math.sin(yaw)
    return np.stack([at[0] - L * s * c - w * q, at[1] - L * s * q + w * c, np.maximum(z, at[2] + (z - at[2]) * np.minimum(1, s / .28) ** .8)], 1)


class Eel:
    """Lady Lawlab: a rope with a face. put(points, look, wide, blink, yaw, tilt, brow, open, tie): everything each frame. silver(0..1), eyes(0..1) for the wedding of colours; hat: a small straw bonnet with a bow."""

    def __init__(self, r=.075, n=90, hat=True, silver=0., big=0., name="lul", shawl=True):
        import sea5 as Z5
        self.Z5, self.n, self.r = Z5, n, r
        self.m = K.pbr("e_sk" + name, (.12, .135, .030), .26, coat=1., bump=.12, bscale=18, col2=(.36, .30, .065), cscale=2.4)
        self.B = K.tube(name, [(0, 0, 0)] * n, r, self.m, None, [.70, .90, 1.] + [1.] * int(n * .45) + list(np.linspace(1, .10, n - 3 - int(n * .45))))
        self.fm = K.pbr("e_fn" + name, (.55, .38, .060), .5, sss=.2)
        self.F = K.mesh(name + "f", [(0, 0, 0)] * (2 * n), OK.grid(2, n), self.fm, None)
        H = self.H = K.empty(name + "h", (0, 0, 0))
        k = self.k = r / .075
        H.scale = (k,) * 3
        ball(self.m, H, (0, -.012, .0), (.098, .112, .086))
        ball(self.m, H, (0, -.085, -.022), (.070, .066, .044))
        self.ey = Z5.eyes(H, .044, .050, -.078, .052)
        self.EL = [K.empty("eel_e", (0, 0, 0), H) for _ in range(2)]
        self.br = [K.tube("e_br", [(0, 0, 0)] * 4, .0075, INK(), H, [.5, 1.2, 1.2, .5]) for _ in range(2)]
        self.mo = K.tube("e_mo", [(0, 0, 0)] * 9, .0062, INK(), H, [.4] + [1] * 7 + [.4])
        self.mh = ball(mat("e_mh", (.10, .020, .010), .5), H, (0, -.142, -.040), (.024, .012, .020))
        for s in (-1, 1):
            ball(mat("e_ck", (.62, .24, .050), .7), H, (s * .070, -.098, .006), (.017, .008, .012))
        self.S = None
        if hat:
            h = self.S = K.empty("e_ht", (0, .012, .082), H)
            h.rotation_euler = (-.20, .10, 0)
            st = mat("e_st", (.72, .48, .13), .85, bump=.7, bscale=60)
            V.lathe("e_ht", [(0, .075), (.045, .070), (.068, .045), (.072, .006), (.130, -.004), (.132, .002), (.076, .014)], st, h, n=60)
            ring(TOM(), h, (0, 0, .016), .072, .008)
            for s in (-1, 1):
                ball(TOM(), h, (.070, s * .018 - .02, .020), (.010, .022, .014))
        self.sil, self.big = None, big
        self.silver(silver)

    def silver(self, k):
        if k == self.sil:
            return
        self.sil = k
        a, b = ((.12, .135, .030), (.44, .46, .37)), ((.36, .30, .065), (.76, .74, .58))
        for nd in self.m.node_tree.nodes:
            if nd.type == "VALTORGB":
                nd.color_ramp.elements[0].color = (*[lerp(x, y, k) for x, y in zip(*a)], 1)
                nd.color_ramp.elements[-1].color = (*[lerp(x, y, k) for x, y in zip(*b)], 1)
        self.m.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = .65 * k
        q = self.fm.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
        q.default_value = (lerp(.55, .30, k), lerp(.38, .31, k), lerp(.060, .24, k), 1)

    def show(self, on=True):
        for o in [self.B, self.F] + [c for c in self.H.children_recursive]:
            o.hide_render = not on

    def put(self, Q_, t=0., look=(0, 0), wide=.5, blink=9., yaw=0., tilt=0., nod=0., brow=0., smile=1., open_=0., fin=1., lids=0.):
        Q_ = np.asarray(Q_, float)
        A.pts(self.B, [tuple(p) for p in Q_])
        D = np.gradient(Q_, axis=0)
        D /= np.linalg.norm(D, axis=1)[:, None] + 1e-9
        up = np.array((0, 0, 1.)) - D * D[:, 2:3]                      # the fin stands up, or lies to the left where the body stands
        ln = np.linalg.norm(up, axis=1)[:, None]
        up = np.where(ln > .25, up / (ln + 1e-9), np.array((-1., 0, 0)))
        i, n, r = np.arange(self.n), self.n, self.r
        th = np.where(i < .45 * n, 1., np.clip(1 - (i - .45 * n) / (.55 * n) * .9, .1, 1))
        h = fin * r * 1.15 * np.clip((i - .16 * n) / (.12 * n), 0, 1) * (1 + .15 * np.sin(.9 * i - 8 * t)) * (.55 + .45 * th)
        self.F.data.vertices.foreach_set("co", np.stack([Q_ + up * (r * .6 * th)[:, None], Q_ + up * (r * .92 * th + h)[:, None]], 1).astype(np.float32).ravel())
        self.F.data.update()
        self.H.location = Q_[0]
        self.H.rotation_euler = (nod, tilt, yaw)
        b = self.big
        if self.S:                                                      # the bonnet sits above the large eyes
            self.S.location.z, self.S.scale = .082 + .042 * b, (1 + .32 * b,) * 3
        self.Z5.look(self.ey, look[0], look[1], .044, blink, wide)
        for i, (e, _) in enumerate(self.ey):
            sg = 1 if i else -1
            e.scale = [q * (1 + .75 * b) for q in e.scale]
            e.scale.z *= max(.08, 1 - lids)
            e.location = (sg * (.050 + .028 * b), -.078, .052 + .020 * b)
            z = .118 + .050 * b + .012 * wide + .012 * brow - .035 * lids
            A.pts(self.br[i], [(sg * (.052 + .026 * b) + q * .036, -.098, z - .012 * brow * q * sg - .004 * q * q) for q in (-1, -.4, .3, 1)])
        A.pts(self.mo, [(.046 * c, -.148 + .030 * c * c, -.036 - smile * .016 * (1 - c * c)) for c in np.linspace(-1, 1, 9)])
        self.mh.scale = (.024, .012, .020 * max(.02, open_))
        self.mh.hide_render = open_ < .05


class Leaf:
    """The glass leaf: a clear willow leaf with two eyes. set(loc, t, k, rot, s): k = 0 leaf ... 1 a thin round glass eel. Swims to the right."""

    def __init__(self, s=1., eyes=True, L=1., name="lpt"):
        import sea5 as Z5
        self.Z5, self.s, self.L = Z5, s, L
        E = self.E = K.empty(name, (0, 0, 0))
        g = K.pbr("e_gl", (.80, .92, .62), .08, coat=1., alpha=.30, emit=(.60, .86, .42), es=.10)
        n, m = self.n, self.m = 54, 12
        self.B = K.mesh(name, np.zeros((n * m, 3)), [(j * m + i, j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m, (j + 1) * m + i) for j in range(n - 1) for i in range(m)], g, E)
        self.R = [K.tube(name + "r", [(0, 0, 0)] * 3, .0035, mat("e_lr", (.72, .74, .34), .5), E) for _ in range(15)]
        self.G = K.tube(name + "g", [(0, 0, 0)] * 14, .010, mat("e_lg", (.78, .50, .10), .4, coat=.6), E, [.4, 1, 1, 1, .3])
        self.ey = Z5.eyes(E, .030, .030, 0, 0) if eyes else []
        for e, _ in self.ey:
            e.parent = E

    def set(self, loc, t=0., k=0., rot=(0, 0, 0), s=None, look=(.3, 0), blink=9., wide=.4, amp=1., on=True):
        E, n, m = self.E, self.n, self.m
        E.location, E.rotation_euler, E.scale = loc, rot, (self.s * (s or 1),) * 3
        u = np.linspace(0, 1, n)
        x = self.L * (.5 - u) * lerp(1., 1.16, k)
        h = np.sin(PI * np.clip(u, .0, 1) ** .82) ** .75 * lerp(.17, .034, k) + .020
        h *= np.clip((1 - u) / .05, .05, 1)
        d = lerp(.010, .034, k) * np.clip((1 - u) / .10, .1, 1)
        wv = amp * lerp(.035, .055, k) * np.sin(7.5 * u - 5 * t) * (.2 + u)
        a = np.linspace(0, 2 * PI, m, endpoint=False)
        Q_ = np.stack([np.repeat(x[:, None], m, 1), wv[:, None] + d[:, None] * np.cos(a), .35 * wv[:, None] + h[:, None] * np.sin(a)], -1)
        A.put(self.B, Q_.reshape(-1, 3))
        for i, r in enumerate(self.R):
            q = .10 + .84 * i / len(self.R)
            j = int(q * (n - 1))
            A.pts(r, [(x[j] - .030, wv[j] - d[j], .35 * wv[j] + .82 * h[j]), (x[j] + .020, wv[j] - d[j], .35 * wv[j]), (x[j] - .030, wv[j] - d[j], .35 * wv[j] - .82 * h[j])])
        J = np.linspace(2, n - 6, 14).astype(int)
        A.pts(self.G, [(x[j], wv[j], .35 * wv[j] - .30 * h[j]) for j in J])
        self.Z5.look(self.ey, look[0], look[1], .030, blink, wide)
        for i, (e, _) in enumerate(self.ey):
            e.location = (x[1] - .020 + .050 * i, -.034, .035 - .010 * i)
        for o in E.children_recursive:
            o.hide_render = not on


def eelstick(par=None, loc=(0, 0, 0), L=.8, rot=0., s=1., seed=0, m=None):
    """A sleeping eel on a table: a quiet curved rope with two small eyes."""
    E = K.empty("estk", loc, par)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    r = random.Random(seed)
    a, f = r.uniform(.01, .045), r.uniform(5, 8)
    m = m or mat("e_stk%d" % (seed % 3), ((.12, .13, .035), (.17, .15, .040), (.085, .11, .040))[seed % 3], .3, coat=1., bump=.1, bscale=18)
    K.tube("estk", [(L * (.5 - i / 11), a * math.sin(f * i / 11 + seed), .03) for i in range(12)], .032, m, E, [.8, 1.1, 1, 1, .8, .5, .15])
    for q in (-1, 1):
        ball(CREAM(), E, (L * .485, a * math.sin(seed) + q * .024, .056), .012)
        ball(INK(), E, (L * .490, a * math.sin(seed) + q * .027, .063), .007)
    return E


# ---------------------------------------------------------------- the village
def STONE(n=0):
    return mat("e_stn%d" % n, ((.36, .30, .19), (.27, .23, .15), (.44, .37, .24))[n % 3], .95, bump=.8, bscale=9)


def MARBLE():
    return mat("e_mrb", (.76, .68, .50), .30, coat=.5, bump=.05, bscale=5, col2=(.58, .47, .30), cscale=1.4)


class Well:
    """A round stone well with a shingle roof and a windlass; its rim at z = .72. set(turns, z of the bucket's bottom)."""

    def __init__(self, loc=(0, 3, 0), s=1., seed=1, rope=True, roof=True):
        E = self.E = K.empty("wel", loc)
        E.scale = (s,) * 3
        q = random.Random(seed)
        for j in range(4):
            for i in range(13):
                a = 2 * PI * (i + .5 * (j % 2)) / 13
                hb(STONE(q.randrange(3)), E, (.62 * math.cos(a), .62 * math.sin(a), .09 + .165 * j), (.092, .145, .077), (q.uniform(-.05, .05), 0, a), .025)
        V.lathe("wel", [(.52, .0), (.52, .66)], mat("e_wki", (.040, .038, .022), .95), E, n=50)
        for i in range(15):
            a = 2 * PI * i / 15
            hb(STONE(2), E, (.62 * math.cos(a), .62 * math.sin(a), .715), (.125, .124, .035), (0, 0, a), .02)
        w = WALN(1)
        for x in (-.72, .72):
            hb(w, E, (x, 0, .98), (.045, .055, .98), bevel=.012)
        self.D = K.empty("wdr", (0, 0, 1.42), E)
        cyl(WALN(0), self.D, (0, 0, 0), .085, 1.30, (0, PI / 2, 0), 40)
        K.tube("wcr", [(.70, 0, 0), (.92, 0, 0), (.92, 0, -.24), (1.10, 0, -.24)], .020, IRON(), self.D)
        for i in range(7):
            ring(mat("e_rop", (.46, .32, .13), .95, bump=.8, bscale=50), self.D, (-.09 + .03 * i, 0, 0), .096, .015, (0, PI / 2, 0))
        if roof:
            for sg in (-1, 1):
                for j in range(4):
                    for i in range(9):
                        hb(mat("e_shg%d" % ((i * 3 + j) % 3), ((.40, .125, .035), (.32, .105, .032), (.46, .17, .050))[(i * 3 + j) % 3], .85, bump=.5, bscale=14), E,
                           (-.92 + .23 * i, sg * (.62 - .16 * j), 1.88 + .135 * j), (.108, .120, .014), (-sg * .66, 0, q.uniform(-.03, .03)), .008)
            cyl(w, E, (0, 0, 2.44), .035, 2.05, (0, PI / 2, 0), 24)
        self.K_ = bucket(E)
        self.rp = K.tube("wrp", [(0, 0, 0)] * 2, .015, mat("e_rop", (.46, .32, .13), .95, bump=.8, bscale=50), E) if rope else None

    def set(self, turn=0., z=.9, sway=0., tip=0.):
        self.D.rotation_euler.x = turn
        x, y = .12 * sway, -.09
        self.K_.location, self.K_.rotation_euler = (x, y, z), (0, -.25 * sway + tip, 0)
        if self.rp:
            A.pts(self.rp, [(0, -.09, 1.42), (x, y, z + .46)])


def bucket(par=None, loc=(0, 0, 0), s=1., water=True):
    """Staves, two hoops, a handle; .30 high, the bottom at its origin."""
    E = K.empty("bkt", loc, par)
    E.scale = (s,) * 3
    for i in range(16):
        a = 2 * PI * i / 16
        hb(WALN(i % 2), E, (.158 * math.cos(a), .158 * math.sin(a), .15), (.014, .032, .15), (0, .16 * math.cos(a) * 0, a), .006)
    for z in (.06, .235):
        ring(IRON(), E, (0, 0, z), .176, .011)
    cyl(WALN(0), E, (0, 0, .02), .15, .03)
    K.tube("bkh", [(-.165, 0, .26), (-.12, 0, .40), (0, 0, .465), (.12, 0, .40), (.165, 0, .26)], .010, IRON(), E)
    if water:
        cyl(mat("e_wtr", (.030, .12, .085), .05, coat=1.), E, (0, 0, .235), .150, .010)
    return E


def cottage(loc=(0, 0, 0), s=1., rot=0., c=0, lit=True, moss=True):
    """A low village house: plaster, timber, a steep roof, lit windows. Its door faces -y."""
    E = K.empty("ctg", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    pl = mat("e_pls%d" % (c % 3), ((.66, .50, .26), (.58, .34, .13), (.50, .48, .28))[c % 3], .95, bump=.5, bscale=9)
    rf = mat("e_rof%d" % (c % 2), ((.34, .11, .035), (.17, .15, .060))[c % 2], .95, bump=.9, bscale=14)
    hb(pl, E, (0, 0, .55), (1.0, .70, .55), bevel=.03)
    K.mesh("ctg", [(-1.0, -.70, 1.08), (1., -.70, 1.08), (1., .70, 1.08), (-1., .70, 1.08), (-1., 0, 1.92), (1., 0, 1.92)], [(0, 4, 3), (1, 2, 5)], pl, E, smooth=False)
    for sg in (-1, 1):
        hb(rf, E, (0, sg * .43, 1.50), (1.14, .60, .045), (-sg * .885, 0, 0), .02)
    for x in (-.98, 0, .98):
        hb(WALN(1), E, (x, -.705, .55), (.035, .02, .55))
    hb(WALN(1), E, (0, -.705, 1.07), (1.0, .02, .035))
    w = glow("e_win", (1, .62, .20), 2.0) if lit else mat("e_wnd", (.05, .06, .035), .2, coat=.8)
    for x in (-.52, .60):
        hb(w, E, (x, -.712, .66), (.16, .012, .17), bevel=.004)
        for a in ((.012, .02, .18), (.17, .02, .010)):
            hb(CREAM(), E, (x, -.722, .66), a, bevel=.002)
    hb(TOM() if c % 2 else mat("e_dor", (.055, .15, .080), .6), E, (.08, -.712, .40), (.15, .015, .38), bevel=.01)
    hb(STONE(1), E, (.55, .25, 1.92), (.11, .11, .36), bevel=.02)
    return E


def grass(n=2600, box_=((-7, 7), (1, 16)), h=.22, seed=1, col=(.13, .24, .045), z=0., far=.5):
    """One mesh of blades. Returns the object (its points can be bent)."""
    r = np.random.default_rng(seed)
    x, y = r.uniform(*box_[0], n), box_[0][0] * 0 + box_[1][0] + (box_[1][1] - box_[1][0]) * r.random(n) ** 1.5
    a, H, b, w = r.uniform(0, 6.28, n), h * r.uniform(.5, 1.3, n), r.uniform(-.5, .5, n), .010 + .004 * (y - box_[1][0]) * far
    q = np.stack([np.stack([x - w * np.cos(a), y - w * np.sin(a), 0 * x + z], 1), np.stack([x + w * np.cos(a), y + w * np.sin(a), 0 * x + z], 1), np.stack([x + b * H, y + .2 * H, z + H], 1)], 1)
    m = K.pbr("e_grs%d" % seed, col, .8, sss=.1, col2=tuple(1.7 * c for c in col), cscale=2.)
    return K.mesh("grs", q.reshape(-1, 3), [(3 * i, 3 * i + 1, 3 * i + 2) for i in range(n)], m, None, smooth=False)


def green(k=1., look="nit41", col=(.060, .105, .030), amp=.0, blades=2600, tgt=(0, 3, 1.), h=.22, y0=1.):
    """A village green: sky, turf, blades."""
    P.air(look, k, tgt)
    a, b = np.meshgrid(np.linspace(-34, 34, 90), np.linspace(-5, 60, 90))
    z = amp * np.sin(.30 * a + 1) * np.sin(.23 * b) + 1.6 * np.clip((b - 22) / 30, 0, 1) * (1 + .6 * np.sin(.21 * a))
    K.mesh("trf", np.stack([a, b, z], -1).reshape(-1, 3), OK.grid(90, 90), K.pbr("e_trf", col, .95, bump=.8, bscale=16, col2=tuple(1.8 * c for c in col), cscale=.7), None)
    return grass(blades, ((-7, 7), (y0, 15)), h, 1, tuple(1.7 * c for c in col))


def moon(loc=(-6, 40, 14), r=2.2, es=.95):
    """A honey moon, low and large."""
    return ball(glow("e_mon", (1, .60, .20), es), None, loc, r)


# ---------------------------------------------------------------- the sea
class Weed:
    """Golden sargassum that hangs from the surface: set(t). part(k): opens like a curtain round x = 0."""

    def __init__(self, n=34, box_=((-4.2, 4.2), (3.6, 8.)), top=2.75, L=(.5, 1.5), seed=19, r=.022, s=1.):
        g = np.random.default_rng(seed)
        self.top, self.T = top, []
        WD = [mat("e_wd%d" % i, c, .6, coat=.4, sss=.1) for i, c in enumerate(((.66, .42, .050), (.50, .34, .040), (.78, .54, .09)))]
        for i in range(n):
            x, y, l_ = g.uniform(*box_[0]), g.uniform(*box_[1]), g.uniform(*L)
            o = K.tube("wdw", [(0, 0, 0)] * 9, r, WD[i % 3], None, [1, 1, .9, .9, .8, .7, .6, .5, .3])
            B_ = []
            for j in range(9):
                q = ball(WD[(i + j) % 3], None, (0, 0, 0), tuple(s * c for c in ((.040, .040, .050) if j % 2 else (.14, .012, .045))))
                B_.append((q, (j + 1) / 10, g.uniform(-.10, .10) * s))
            self.T.append((o, B_, x, y, l_, g.uniform(0, 6)))

    def set(self, t, part=0., lift=0.):
        for o, B_, x, y, l_, ph in self.T:
            sw = .12 * math.sin(1.3 * t + ph)
            x = x + part * (1 if x > 0 else -1) * max(0, 1.7 - .55 * abs(x))
            P_ = [Vector((x + sw * (j / 8) ** 1.5 + .05 * math.sin(4 * j / 8 + ph), y, self.top + lift - l_ * j / 8)) for j in range(9)]
            A.pts(o, P_)
            for q, f, dx in B_:
                q.location = P_[min(8, int(f * 8))] + Vector((dx, -.03, 0))
                q.rotation_euler = (0, .5 * math.sin(9 * f + ph) + sw, 0)


def under(k=1., look="dep41", col=(.030, .20, .13), es=.55, y=16., tgt=(0, 3.5, 1.2)):
    """Under water: a glowing depth behind, lamps from above."""
    P.air(look, .4 * k)
    K.mesh("bck", [(-22, y, -12), (22, y, -12), (22, y, 15), (-22, y, 15)], [(0, 1, 2, 3)], glow("e_dp", col, es * k), None)
    K.light("AREA", (0, 2.6, 6), 520 * k, (1, .86, .50), 4., tgt).visible_glossy = False
    K.light("AREA", (-3, .2, .4), 95 * k, (.62, 1, .70), 2., tgt).visible_glossy = False


class Motes:
    """Small lights that rise."""

    def __init__(self, n=110, seed=4, col=(.62, .90, .60), es=.45, box_=((-4, 4), (2.6, 8)), r=.010):
        self.D, self.q, self.b, self.r = W.Dots(n, col, es, "e_mt%d" % seed), np.random.default_rng(seed).random((n, 4)), box_, r

    def set(self, t, v=.10, z=(-1.4, 3.2)):
        q, b = self.q, self.b
        f = (q[:, 0] + v * t) % 1
        self.D.set(np.stack([b[0][0] + (b[0][1] - b[0][0]) * q[:, 1] + .08 * np.sin(4 * t + 9 * q[:, 2]), b[1][0] + (b[1][1] - b[1][0]) * q[:, 2], z[0] + (z[1] - z[0]) * f], 1), self.r * (.5 + 1.2 * q[:, 3]))


def ruler(par=None, loc=(0, 0, 0), L=1.6, w=.10, rot=(0, 0, 0), n=16, m=None):
    """A wooden ruler along +x with marks; face to -y."""
    E = K.empty("rul", loc, par)
    E.rotation_euler = rot
    hb(m or mat("e_rul", (.80, .54, .16), .5, coat=.6, bump=.15, bscale=22), E, (L / 2, 0, 0), (L / 2, .012, w / 2), bevel=.006)
    for i in range(1, n):
        q = w * (.42 if i % 4 == 0 else .22)
        hb(INK(), E, (L * i / n, -.014, w / 2 - q / 2), (.0045, .002, q / 2), bevel=0)
    return E


def ship(par=None, s=1.):
    """The research ship: a tubby wooden steamer with a ruler for a bowsprit, one mast, a mustard funnel. Looks to +x, 4 long, water line at z = 0. Returns (E, mast, funnel mouth)."""
    E = K.empty("shp", (0, 0, 0), par)
    E.scale = (s,) * 3
    n, m = 34, 13
    v = []
    for i in range(n):
        u = i / (n - 1)
        x = -2. + 4. * u
        b = .62 * max(.02, 1 - abs(2 * u - .92) ** 3.2) ** .7
        top = .62 + .34 * (2 * u - 1) ** 2 + .10 * u
        for j in range(m):
            a = PI * j / (m - 1)
            zz = (1 - math.sin(a) ** .8)
            v.append((x + .16 * (1 if u > .9 else 0) * zz, b * math.copysign(abs(math.cos(a)) ** .55, math.cos(a)), -.42 + (top + .42) * zz))
    hull = mat("e_hul", (.045, .13, .085), .45, coat=.7, bump=.12, bscale=12)
    K.mesh("hul", v, OK.grid(m, n), hull, E)
    for sg in (0, m - 1):
        K.tube("rai", [tuple(np.array(v[i * m + sg]) + np.array((0, 0, .02))) for i in range(n)], .040, mat("e_rai", (.74, .46, .12), .5, coat=.6), E)
    hb(WALN(0), E, (0, 0, .52), (1.75, .50, .02))
    hb(CREAM(), E, (-.55, 0, .82), (.55, .34, .30), bevel=.03)
    hb(WALN(1), E, (-.55, 0, 1.14), (.64, .42, .035), bevel=.01)
    for x in (-.85, -.55, -.25):
        ring(GOLD(), E, (x, -.345, .86), .085, .016, (PI / 2, 0, 0))
        cyl(glow("e_prt", (1, .66, .24), 1.6), E, (x, -.342, .86), .078, .008, (PI / 2, 0, 0))
    V.lathe("fun", [(.19, 0), (.17, .62), (.20, .64), (.20, .70), (.14, .70), (.14, .2)], U.SAFF(), E, n=50).location = (-.78, 0, 1.16)
    ring(TOM(), E, (-.78, 0, 1.58), .176, .030)
    M_ = K.empty("mst", (.55, 0, .5), E)
    cyl(WALN(1), M_, (0, 0, 1.2), .040, 2.4)
    for p in ((1.5, .30), (-1.1, .72)):
        K.tube("rig", [(0, 0, 2.35), (p[0], 0, p[1])], .007, INK(), M_)
    ruler(E, (1.86, 0, 1.00), 1.35, .13, (0, -.16, 0))
    return E, M_, (-.78, 0, 1.9)


def jar(par=None, loc=(0, 0, 0), r=.13, h=.34, water=.8, lid=True, label=True):
    """A clear jar with water and a brass lid."""
    E = K.empty("jar", loc, par)
    V.lathe("jar", [(0, .004), (r * .92, .004), (r, .03), (r, h * .86), (r * .84, h * .95), (r * .84, h)], K.pbr("e_jar", (.78, .86, .62), .04, coat=1., alpha=.16), E, n=60)
    if water:
        cyl(K.pbr("e_jwt", (.30, .52, .34), .05, alpha=.26, coat=1.), E, (0, 0, .012 + h * water * .43), r * .94, h * water * .86)
    if lid:
        cyl(O.BRASS(), E, (0, 0, h + .012), r * .90, .035)
        ball(O.BRASS(), E, (0, 0, h + .045), .022)
    if label:
        hb(PAPER(0), E, (0, -r - .002, h * .22), (r * .50, .003, h * .10), bevel=.001)
    return E


# ---------------------------------------------------------------- the learned
def column(loc=(0, 0, 0), h=3.4, r=.22, broken=0.):
    """A fluted column of marble; broken = 0..1 cuts its top off."""
    E = K.empty("clm", loc)
    n, m = 96, 24
    H_ = h * (1 - .55 * broken)
    v = [((r * (1 - .16 * j / (m - 1)) * (1 - .055 * abs(math.sin(10 * a)))) * math.cos(a), (r * (1 - .16 * j / (m - 1)) * (1 - .055 * abs(math.sin(10 * a)))) * math.sin(a), .16 + (H_ - .32) * j / (m - 1) + (broken > 0) * (j == m - 1) * .16 * math.sin(3 * a))
         for j in range(m) for a in np.linspace(0, 2 * PI, n, endpoint=False)]
    K.mesh("clm", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], MARBLE(), E)
    for z, a in ((.04, 1.42), (.12, 1.22)):
        cyl(MARBLE(), E, (0, 0, z), r * a, .08, bevel=.02)
    if not broken:
        V.lathe("clm", [(r * .84, h - .18), (r * 1.25, h - .08), (0, h - .08)], MARBLE(), E, n=60)
        hb(MARBLE(), E, (0, 0, h - .03), (r * 1.4, r * 1.4, .05))
    return E


def robe(f, col=(.78, .68, .46), sash=None, wreath=False, beard=None):
    """Turns one of the folk into an ancient: a long pleated robe, a sash over the shoulder, a wreath, a beard of curls."""
    m = mat("e_rob%d" % int(1000 * col[0]), col, .9, bump=.25, bscale=30)
    for o in f.H.children:                                               # no caps, no eyeshades in the ancient world
        if o.name.startswith(("fc", "vs")):
            o.hide_render = True
    V.lathe("rob", [(.42, .02), (.40, .08), (.335, .34), (.30, .54), (.265, .74), (.215, .90), (.12, .98), (0, 1.0)], m, f.B, n=96, sy=.88, wave=.055, k=15)
    K.tube("ssh", [(-.25, -.10, .86), (-.10, -.265, .76), (.12, -.30, .60), (.30, -.20, .46), (.33, .05, .42)], .055, sash or TOM(), f.B, [.7, 1.1, 1.1, 1, .8])
    if wreath:
        for i in range(17):
            a = -2.5 + 5. * i / 16
            ball(mat("e_lrl", (.10, .13, .025), .8), f.H, (.205 * math.sin(a), .045 - .190 * math.cos(a), .420 + .02 * (i % 2)), (.045, .012, .020), (0, .5 * (-1) ** i, -a))
    if beard:
        r = random.Random(2)
        bm = mat("e_brd%d" % int(1000 * beard[0]), beard, .9, bump=.8, bscale=30)
        for i in range(46):
            a, b = lerp(-1.2, 1.2, (i % 11) / 10), i // 11
            x = .20 * math.sin(a) * (1 - .17 * b)
            ball(bm, f.H, (x, -.195 * math.cos(a) - .012 + .01 * b, .115 - .078 * b - .055 * math.cos(a)), r.uniform(.042, .058))
        f.mouth.location = (0, -.268, .080)


def specs(f, m=None):
    """Round spectacles for one of the folk."""
    for q in (-1, 1):
        ring(m or GOLD(), f.H, (q * .080, -.262, .262), .066, .006, (PI / 2, 0, 0))
    K.tube("spc", [(-.018, -.268, .268), (0, -.276, .276), (.018, -.268, .268)], .005, m or GOLD(), f.H)


def coat(f, col=(.70, .64, .46)):
    """A long work coat."""
    m = mat("e_cot%d" % int(1000 * col[0]), col, .9, bump=.2, bscale=40)
    V.lathe("cot", [(.33, .22), (.31, .40), (.29, .56), (.262, .74), (.215, .88), (.12, .96)], m, f.B, n=70, sy=.90)
    for i in range(3):
        ball(WALN(1), f.B, (.02, -.272 + .016 * i, .50 + .12 * i), .014)


def bed_(loc=(0, 0, 0), s=1., rot=0.):
    """The famous sofa: a rug thrown over it, a rolled end. The seat at z = .46."""
    E = K.empty("sof", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    a, b = mat("e_sof", (.36, .060, .022), .95, bump=.6, bscale=40), mat("e_rug", (.55, .27, .055), .95, bump=.7, bscale=34, col2=(.15, .20, .060), cscale=5)
    hb(a, E, (0, 0, .30), (1.12, .40, .15), bevel=.06)
    hb(b, E, (.10, -.01, .33), (.92, .42, .145), bevel=.06)
    K.tube("sof", [(-1.04, -.40, .62), (-1.04, .40, .62)], .17, a, E)
    hb(a, E, (-1.02, 0, .42), (.10, .39, .20), bevel=.05)
    ball(U.SAFF(), E, (-.70, 0, .58), (.24, .30, .12), (0, .35, 0))
    for x in (-1., 1.):
        for y in (-.32, .32):
            ball(WALN(1), E, (x, y, .08), .07)
    return E


def number(txt, size=.3, par=None, loc=(0, 0, 0), m=None):
    return U.number(txt, size, m or U.SAFF(), par, loc)


class TubCart:
    """The lady's coach: a copper hip bath on two cart wheels and a small one in front, a parasol, a lantern, a bicycle bell. Rolls to +x (yaw). Water at z = .86. set(loc, roll, t, yaw)."""

    def __init__(self, s=1., water=True):
        E = self.E = K.empty("tbc", (0, 0, 0))
        E.scale = (s,) * 3
        cu = K.pbr("e_cop", (.62, .24, .070), .24, 1., bump=.10, bscale=9, col2=(.44, .20, .070), cscale=2.)
        V.lathe("tub", [(0, .40), (.34, .41), (.44, .50), (.50, .74), (.545, .93), (.575, .95), (.560, .97), (.52, .945), (.47, .74), (.41, .53), (0, .46)], cu, E, n=90, sx=1.30, sy=.80)
        if water:
            cyl(mat("e_wtr", (.030, .12, .085), .05, coat=1.), E, (0, 0, .85), .50, .012).scale = (1.27, .78, 1)
        w = WALN(1)
        for y in (-.36, .36):
            K.tube("shf", [(.45, y, .44), (-.2, y, .40), (-.95, y, .72), (-1.28, y, .80)], .030, w, E)
        self.WH = []
        for x, y, r in ((-.12, -.52, .36), (-.12, .52, .36), (.62, 0, .22)):
            e = K.empty("cwh", (x, y, r), E)
            ring(w, e, (0, 0, 0), r - .03, .030, (PI / 2, 0, 0))
            ring(IRON(), e, (0, 0, 0), r - .002, .010, (PI / 2, 0, 0))
            cyl(IRON(), e, (0, 0, 0), .045, .09, (PI / 2, 0, 0), 30)
            for i in range(8):
                a = PI * i / 4
                K.tube("spk", [(0, 0, 0), ((r - .04) * math.cos(a), 0, (r - .04) * math.sin(a))], .013, U.SAFF(), e)
            self.WH.append((e, r))
        cyl(IRON(), E, (-.12, 0, .36), .020, 1.0, (PI / 2, 0, 0), 20)
        K.tube("prl", [(-.30, .30, .80), (-.30, .30, 1.90)], .014, w, E)
        n = 12
        v = [(-.30, .30, 1.98)] + [(-.30 + .62 * f * math.cos(2 * PI * i / 48), .30 + .62 * f * math.sin(2 * PI * i / 48), 1.98 - .30 * f ** 1.8 - (.035 * abs(math.sin(PI * i / 48 * n)) if f == 1 else 0)) for f in (.33, .66, 1.) for i in range(48)]
        for c, o in ((0, U.SAFF()), (1, mat("e_prg", (.055, .20, .110), .8))):
            f_ = [(0, 1 + i, 1 + (i + 1) % 48) for i in range(48) if (i // 4) % 2 == c] + [(1 + j * 48 + i, 1 + j * 48 + 48 + i, 1 + j * 48 + 48 + (i + 1) % 48, 1 + j * 48 + (i + 1) % 48) for j in range(2) for i in range(48) if (i // 4) % 2 == c]
            K.mesh("prs", v, f_, o, E)
        K.tube("lnh", [(.60, 0, .92), (.76, 0, 1.12), (.86, 0, 1.06)], .010, IRON(), E)
        cyl(glow("e_lnt", (1, .66, .24), 5.), E, (.86, 0, .96), .045, .11)
        for z in (.895, 1.025):
            cyl(O.BRASS(), E, (.86, 0, z), .058, .018)

    def set(self, loc, roll=0., t=0., yaw=0., tip=0.):
        self.E.location, self.E.rotation_euler = loc, (0, tip, yaw)
        for e, r in self.WH:
            e.rotation_euler.y = roll / r

    def at(self, p):
        """A place on the cart in the world."""
        bpy.context.view_layer.update()
        return self.E.matrix_world @ Vector(p)


def ride(C_, e, t, x=.30, h=.42, **k):
    """The lady sits in her bath: body in the water, neck and head up over the front."""
    P_ = [C_.at(p) for p in ((x + .06, -.05, .86 + h + .015 * math.sin(3 * t)), (x, -.02, .86 + h * .5), (x - .06, .0, .80), (x - .30, .12, .83), (x - .62, .05, .86), (x - .70, -.16, .84), (x - .40, -.24, .87), (x - .10, -.22, .84))]
    e.put(even([tuple(p) for p in P_], e.n), t, **k)


def MUD():
    return K.pbr("e_mud", (.30, .165, .060), .22, coat=.8, bump=.35, bscale=7, col2=(.20, .105, .038), cscale=1.6)


class MudPool:
    """A bath of ochre mud in a marble rim: set(t, k, hits [(x, y, t0)]); bubbles grow and burst by themselves. Surface at z."""

    def __init__(self, c=(0, 3.4), r=(2.0, 1.3), z=.16, rim=True, n=130, seed=2):
        self.c, self.r, self.z = c, r, z
        a, b = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n))
        q = np.hypot(a, b)
        k = np.where(q > 1, 1 / np.maximum(q, 1e-6), 1)
        self.X, self.Y = c[0] + r[0] * a * k, c[1] + r[1] * b * k
        self.o = K.mesh("mud", np.zeros((n * n, 3)), OK.grid(n, n), MUD(), None)
        g = np.random.default_rng(seed)
        self.q = [(c[0] + r[0] * .8 * g.uniform(-1, 1) * .8, c[1] + r[1] * .8 * g.uniform(-1, 1) * .8, g.uniform(.08, .17), g.uniform(1.1, 2.3), g.random()) for _ in range(12)]
        if rim:
            for i in range(26):
                a = 2 * PI * i / 26
                x, y = (r[0] + .12) * math.cos(a), (r[1] + .12) * math.sin(a)
                hb(MARBLE(), None, (c[0] + x, c[1] + y, z * .5 + .06), (.235 * (.62 + .38 * abs(math.sin(a)) * r[0] / 2 + .2), .15, z * .5 + .06), (0, 0, math.atan2(y / (r[1] + .12) ** 2, x / (r[0] + .12) ** 2) + PI / 2), .03)

    def set(self, t, hits=()):
        X, Y = self.X, self.Y
        Z_ = self.z + .018 * np.sin(3.1 * X + .8 * t) * np.cos(2.7 * Y - .6 * t)
        for x, y, r, p, ph in self.q:
            f = (t / p + ph) % 1
            d = np.hypot(X - x, Y - y)
            if f < .82:
                Z_ = Z_ + .95 * r * (f / .82) ** .6 * np.sqrt(np.clip(1 - (d / (r * (.4 + .6 * f / .82))) ** 2, 0, 1))
            else:
                g = (f - .82) / .18
                Z_ = Z_ - .05 * (1 - g) * np.exp(-(d / (r * .8)) ** 2) + .05 * (1 - g) * np.exp(-((d - r * (1 + g)) / .035) ** 2)
        for x, y, t0 in hits:
            q = t - t0
            if q > 0:
                d = np.hypot(X - x, Y - y)
                Z_ = Z_ + .16 * math.exp(-1.6 * q) * np.sin(9 * (d - 1.1 * q)) * np.exp(-((d - 1.1 * q) / .45) ** 2)
        A.put(self.o, np.stack([X, Y, Z_], -1).reshape(-1, 3))


class Splash:
    """Drops thrown up from a point: set(t, t0, (x, y, z), k)."""

    def __init__(self, n=130, col=(.30, .165, .060), es=.05, seed=6, r=.030):
        self.D, self.r = W.Dots(n, col, es, "e_spl%d" % seed), r
        g = np.random.default_rng(seed)
        a, v = g.uniform(0, 6.28, n), g.uniform(.4, 1.5, n)
        self.v = np.stack([v * np.cos(a), v * np.sin(a), g.uniform(1.6, 4.4, n)], 1)
        self.s = g.uniform(.3, 1., n)

    def set(self, t, t0, p, k=1.):
        q = t - t0
        X = np.array(p) + self.v * k * max(q, 0) + np.array((0, 0, -4.4)) * max(q, 0) ** 2
        on = (q > 0) & (X[:, 2] > p[2] - .05)
        self.D.set(X, self.r * self.s * on + 1e-5)


def trunk(par=None, loc=(0, 0, 0), s=1.):
    """A small travelling trunk with brass corners; returns (E, lid) - the lid opens by rotation x."""
    E = K.empty("trk", loc, par)
    E.scale = (s,) * 3
    m = mat("e_trk", (.34, .13, .040), .6, coat=.5, bump=.4, bscale=20)
    for a in ((.40, .02, .17, 0, -.24), (.40, .02, .17, 0, .24)):
        hb(m, E, (0, a[4], .17), a[:3], bevel=.012)
    for x in (-.39, .39):
        hb(m, E, (x, 0, .17), (.02, .24, .17), bevel=.012)
    hb(m, E, (0, 0, .02), (.40, .24, .02), bevel=.005)
    L_ = K.empty("tkl", (0, .25, .34), E)
    hb(m, L_, (0, -.25, .05), (.41, .26, .05), bevel=.04)
    for x in (-.22, .22):
        hb(O.BRASS(), L_, (x, -.25, .052), (.03, .265, .055), bevel=.01)
        hb(O.BRASS(), E, (x, -.262, .17), (.03, .006, .17), bevel=.002)
    ring(O.BRASS(), L_, (0, -.52, .0), .05, .012, (PI / 2, 0, 0))
    return E, L_
