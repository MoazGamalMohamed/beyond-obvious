"""The kit of film 35 «مولود في الحقل»: a maize field in Mexico, February 1943, and the volcano that is born in it.

Look: green maize taller than a man, brown furrows, warm gold afternoons; then charcoal sand, ember orange, teal nights; a village of ochre walls and tiles. Everything faces -y; a figure's (0, 0, 0) is the ground under it."""
import math
import random

try:
    import bpy
    import bronze as Z
    import cola as CO
    import godwit as P
    import kit as K
    import lost as O
    import marac as L
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import taiga as A
    import theia as H
    import villa as V
    from club import bu, zi                                                                      # noqa: F401
    from f3415_peace import field, maize, smoke                                                  # noqa: F401
    from rogue import RL, RR, CREAM, GOLD, IRON, SAFF, TERRA, ball, box, cyl, ease, folk, lerp, mat, ring, seg     # noqa: F401
    A.SKY.update({
        "aft35": ((.150, .125, .065), [(0, (.08, .05, .02)), (.27, (1., .60, .14)), (.34, (.62, .56, .22)), (.48, (.10, .34, .27)), (1, (.012, .12, .14))], (-6, 1, 4.5), 3.4, (1, .78, .44)),
        "mrn35": ((.170, .150, .090), [(0, (.10, .07, .03)), (.27, (.96, .74, .34)), (.35, (.50, .62, .42)), (.50, (.09, .37, .36)), (1, (.012, .14, .19))], (6, -3, 6), 3.4, (1, .88, .62)),
        "ash35": ((.085, .075, .055), [(0, (.030, .024, .018)), (.27, (.34, .235, .10)), (.36, (.19, .155, .085)), (.6, (.075, .080, .055)), (1, (.020, .030, .026))], (-5, -4, 7), 1.7, (1, .82, .56)),
        "nit35": ((.045, .066, .060), [(0, (.012, .014, .010)), (.27, (.16, .13, .055)), (.34, (.040, .105, .085)), (.52, (.010, .048, .052)), (1, (.003, .012, .018))], (-5, -6, 8), .9, (.80, 1, .86)),
        "blk35": ((.030, .034, .028), [(0, (.004, .004, .003)), (.30, (.030, .038, .028)), (.6, (.010, .020, .018)), (1, (.002, .006, .008))], (-4, -6, 7), .5, (1, .90, .70))})
except ImportError:                                                 # finish.py reads scene files outside Blender
    pass
PI = math.pi


# ---------------------------------------------------------------- the people
def glow(name, c, es=1.):
    """Hot stone and fire: a dark body that shines by itself. Bright pure red goes pale in the picture, so reds stay deep and turn a little towards orange."""
    r, g, b = c
    if r > 1.4 * g:
        c, es = (r, max(g, .17 * r), 0), es * 1.25
    return K.pbr(name, tuple(.04 * q for q in c), .7, emit=c, es=es)


def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad in the village: a jumper of maize blue, earth trousers, the honey scarf."""
    z = U.ziad(loc, rot)
    for n, c, c2 in (("z_c25", (.030, .110, .190), (.020, .078, .140)), ("z_o25", (.20, .105, .045), (.14, .070, .030))):
        for m in bpy.data.materials:
            if m.name.startswith(n):
                for nd in m.node_tree.nodes:
                    if nd.type == "VALTORGB":
                        nd.color_ramp.elements[0].color, nd.color_ramp.elements[-1].color = (*c, 1), (*c2, 1)
                i = m.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
                if not i.is_linked:
                    i.default_value = (*c, 1)
    return z


def STRAW():
    return K.pbr("w_stw", (.80, .50, .13), .85, bump=.9, bscale=60, col2=(.58, .32, .07), cscale=9)


def straw(par=None, s=1., band=None, brim=.40):
    """A straw hat with a wide brim. Rim at z = 0; fits a head of radius .23."""
    E = K.empty("stw", (0, 0, 0), par)
    E.scale = (s,) * 3
    V.lathe("stw", [(0, .205), (.09, .20), (.155, .165), (.195, .08), (.225, .012), (brim * .85, -.022), (brim, .018), (brim + .004, .006), (brim * .85, -.036), (.215, -.004), (0, .0)], STRAW(), E, n=80)
    V.lathe("stb", [(.212, .032), (.221, .036), (.207, .072), (.199, .075)], band or U.TERRA(), E, n=80)
    return E


def burghi(hat=True, tie=True):
    """Burghi, scarecrow and father: a straw hat with a maize leaf (empty "stw"), a checked neckerchief, a patch."""
    import frost as X
    b = P.burghi(cap=False, pillow=False)
    H_, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    if hat:
        c = straw(H_, 1.22, K.pbr("w_bnd", (.020, .20, .10), .7))
        c.location, c.rotation_euler = (0, .045, .285), (-.14, .08, 0)
        K.tube("stl", [(.20, -.12, .05), (.27, -.16, .16), (.36, -.15, .20)], .014, mat("w_mz1", (.12, .27, .045), .6), c, [1.4, 1, .2])
    if tie:
        X.tie(B, (0, -.265, .40), 1.35, U.TERRA())
        q = K.empty("ptc", (.13, -.262, .17), B)
        q.rotation_euler = (.12, .1, .38)
        box(U.SAFF(), q, (0, 0, 0), (.13, .012, .12), bevel=.004)
        for i in range(8):
            a = PI * i / 4
            box(CREAM(), q, (.058 * math.cos(a), -.010, .054 * math.sin(a)), (.022, .006, .006), (0, -a, 0), bevel=0)
    return b


def people():
    CO.KINDS.update(
        diver=dict(skin=(.40, .205, .105), cloth=(.66, .57, .40), pants=(.34, .24, .13), hair=(.035, .025, .02), w=1.0, h=1.06),
        officer=dict(skin=(.44, .235, .125), cloth=(.055, .15, .12), pants=(.12, .075, .04), hair=(.05, .035, .025), w=1.04, h=1.08),
        curator=dict(skin=(.42, .22, .115), cloth=(.46, .13, .030), pants=(.24, .17, .09), hair=(.03, .022, .018), w=.94, h=1.02),
        lady=dict(skin=(.42, .22, .115), cloth=(.42, .115, .028), pants=(.1, .1, .1), hair=(.030, .022, .018), w=.92, h=1.02),
        expert1=dict(skin=(.72, .45, .31), cloth=(.44, .32, .16), pants=(.26, .19, .10), hair=(.30, .25, .19), w=.94, h=1.10))
    Z.KINDS.update({k: CO.KINDS[k] for k in ("diver", "officer", "curator")})


def farmer(loc=(0, 0, 0), rot=0., s=.98, hat=True):
    """Dionisio: a white shirt, a straw hat, a kind face. f.hat is the hat."""
    people()
    f = folk("diver", loc, rot, s)
    f.hat = None
    if hat:
        f.hat = straw(f.H, 1.05)
        f.hat.location = (0, .01, .335)
    return f


def paula(loc=(0, 0, 0), rot=0., s=.94):
    people()
    return folk("lady", loc, rot, s)


def boy(loc=(0, 0, 0), rot=0., s=.66):
    people()
    f = folk("curator", loc, rot, s)
    f.hat = straw(f.H, .98, U.SAFF())
    f.hat.location = (0, .01, .335)
    return f


def man(loc=(0, 0, 0), rot=0., s=1., hat=True):
    people()
    f = folk("officer", loc, rot, s)
    for o in [o for o in f.H.children if o.name.startswith("cph")]:           # no navy cap in the maize
        bpy.data.objects.remove(o)
    f.hat = K.empty("mht", (0, .01, .335), f.H)
    if hat:
        f.hat = straw(f.H, 1.0, K.pbr("w_bnd", (.020, .20, .10), .7), .34)
        f.hat.location = (0, .01, .335)
    return f


def hoe(par=None, s=1.):
    E = K.empty("hoe", (0, 0, 0), par)
    E.scale = (s,) * 3
    cyl(O.WOOD(0), E, (0, 0, .62), .017, 1.28)
    box(IRON(), E, (.075, 0, .02), (.17, .055, .012), (0, .5, 0))
    return E


def lamp(loc=(0, 0, 0), s=1., watt=10, par=None):
    """An oil lamp with a handle. Returns (empty, set(k, t))."""
    E = K.empty("olp", loc, par)
    E.scale = (s,) * 3
    V.lathe("olp", [(0, 0), (.075, 0), (.082, .015), (.060, .055), (.035, .070), (0, .07)], H.COPPER(), E, n=50)
    V.lathe("olg", [(.034, .07), (.058, .11), (.052, .16), (.034, .20), (.030, .20), (.048, .16), (.053, .11), (.030, .07)], K.pbr("w_ogl", (1, .80, .45), .08, coat=1., alpha=.25), E, n=50)
    V.lathe("olp", [(.040, .20), (.044, .215), (.020, .235), (0, .24)], H.COPPER(), E, n=50)
    K.tube("olp", [(-.07, 0, .06), (-.085, 0, .20), (0, 0, .32), (.085, 0, .20), (.07, 0, .06)], .006, H.COPPER(), E)
    fl = ball(glow("w_ofl", (1, .46, .06), 9), E, (0, 0, .115), (.014, .014, .030))
    l_ = K.light("POINT", (0, -.02, .13), watt, (1, .55, .18), .05, parent=E)
    l_.visible_glossy = False

    def f(k, t):
        q = k * (1 + .08 * math.sin(13 * t) + .05 * math.sin(29 * t))
        fl.scale = (.014 * q + 1e-5, .014 * q + 1e-5, .030 * q + 1e-5)
        l_.data.energy = watt * q
    return E, f


# ---------------------------------------------------------------- the ground
def ERDE():
    return K.pbr("w_erd", (.10, .045, .018), .95, bump=.8, bscale=26, col2=(.17, .080, .030), cscale=3)


def ASCHE():
    return K.pbr("w_ash", (.042, .036, .031), .96, bump=.9, bscale=30, col2=(.085, .070, .055), cscale=2.4)


def ground(look="aft35", k=1., m=None, amp=.0, flat=5., pits=(), furrow=.0, seed=3, hills=True, size=(80, 70), n=250):
    """Open ground (brown earth, or black sand with m=ASCHE()), level near us, hills far away. pits: (x, y, radius, depth). Returns h(x, y)."""
    P.air(look, k)
    xs = np.linspace(-1, 1, n)
    xs = np.sign(xs) * np.abs(xs) ** 1.8 * size[0] / 2
    ys = np.concatenate([np.linspace(-5, 8, n * 2 // 3), np.linspace(8.3, size[1], n // 3)])
    if pits:
        x0, y0, r0 = pits[0][:3]
        xs = np.sort(np.concatenate([xs, np.linspace(x0 - 1.4 * r0, x0 + 1.4 * r0, 70)]))
        ys = np.sort(np.concatenate([ys, np.linspace(y0 - 1.4 * r0, y0 + 1.4 * r0, 70)]))
    a, b = np.meshgrid(xs, ys)
    d = np.hypot(a, (b - 2) * .9)
    f = np.clip((d - flat) / 9, 0, 1) ** 2
    z = .035 * CO.noise(a, b, seed) + amp * f * CO.noise(a * .22 + seed, b * .22, seed) + (f * (1.5 * CO.noise(a * .09 + seed, b * .07 + 2, seed + 1) + .03 * np.maximum(0, b - 10)) if hills else 0)
    if furrow:
        z = z + furrow * np.sin(2 * PI * a / .62) * np.clip(1.4 - d / 9, 0, 1)
    for x0, y0, r0, dp in pits:
        q = np.hypot(a - x0, b - y0) / r0
        z = z - dp * (1 / (1 + np.exp((q - 1) * 16))) + .10 * r0 * np.exp(-((q - 1.22) / .16) ** 2)
    K.mesh("erd", np.stack([a, b, z], -1).reshape(-1, 3), OK.grid(len(xs), len(ys)), m or ERDE())
    return lambda x, y: float(z[min(len(ys) - 1, int(np.searchsorted(ys, y))), min(len(xs) - 1, int(np.searchsorted(xs, x)))])


def key(k=1., tgt=(0, 1.8, .9)):
    K.light("AREA", (-2.4, -1.8, 2.8), 90 * k, (1, .84, .58), 1., tgt).visible_glossy = False
    K.light("AREA", (2.8, .8, 1.8), 38 * k, (.45, 1, .78), 1., tgt).visible_glossy = False


class Crack:
    """The split in the ground: a dark ragged gap with ember light deep in it. set(k, w, es): k = how far it has run along its points."""

    def __init__(self, pts, w=.05, seed=2, es=.9):
        r = random.Random(seed)
        P_ = []
        for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
            for i in range(5):
                q = i / 5
                P_.append((lerp(x0, x1, q) + r.uniform(-.05, .05), lerp(y0, y1, q) + r.uniform(-.03, .03)))
        self.P, self.w, self.n = np.array(P_ + [pts[-1]]), w, len(P_) + 1
        self.j = np.array([[r.uniform(.6, 1.3), r.uniform(.6, 1.3)] for _ in range(self.n)])
        self.a = K.mesh("crk", np.zeros((3 * self.n, 3)), OK.grid(3, self.n), K.pbr("w_crb", (.012, .006, .004), .95))
        self.b = K.mesh("crg", np.zeros((3 * self.n, 3)), OK.grid(3, self.n), glow("w_crg", (1, .11, .004), .55 * es))
        lip = K.prim("ico_sphere", "crl", ERDE(), None, loc=(0, 0, -30), scale=(.05,) * 3, subdivisions=2)
        self.L = []
        for i in range(self.n):
            for s in (-1, 1):
                o = lip.copy()
                bpy.context.scene.collection.objects.link(o)
                o.rotation_euler = (r.random() * 6, r.random() * 6, r.random() * 6)
                self.L.append((o, i, s, r.uniform(.5, 1.2)))

    def set(self, k, w=1., z=.045, g=1.):
        s = np.arange(self.n) / (self.n - 1)
        q = np.clip((k * 1.12 - s) * 9, 0, 1) * np.clip(4 * (1.02 - s), 0, 1) * w * self.w
        d = np.gradient(self.P, axis=0)
        nrm = np.stack([d[:, 1], -d[:, 0]], -1) / (np.linalg.norm(d, axis=1)[:, None] + 1e-6)
        for o, f, dz in ((self.a, 1., 0), (self.b, .42 * g, .004)):
            l_, r_ = self.P - nrm * (q * f * self.j[:, 0])[:, None], self.P + nrm * (q * f * self.j[:, 1])[:, None]
            zz = np.where(q > 1e-4, z + dz, -.5)
            A.put(o, np.stack([np.c_[l_, zz], np.c_[self.P, zz], np.c_[r_, zz]], 1).reshape(-1, 3))
        for o, i, sd, sc in self.L:
            e = q[i]
            p = self.P[i] + nrm[i] * sd * e * (1.1 + .9 * (sc * 7 % 1)) + (.06 * (sc * 13 % 1 - .5), .10 * (sc * 29 % 1 - .5))
            o.location = (p[0], p[1], z - .02)
            o.scale = (1e-4 + .9 * sc ** 2 * min(e, .055), 1e-4 + .6 * sc * min(e, .055), 1e-4 + .5 * sc * min(e, .055))


# ---------------------------------------------------------------- the child
class Cone:
    """The volcano. set(t, h, r, br, es): h height, r foot radius, br breath 0..1 (puff, light), k bombs."""

    def __init__(self, c=(0, 5., 0), seed=3, n=150, m=60, bombs=420, puffs=60, es=5., watt=300, dark=(.030, .022, .018)):
        self.c, self.n, self.m = c, n, m
        self.a, self.q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
        self.nz = CO.noise(3 * np.cos(self.a) + 5 * self.q + seed, 3 * np.sin(self.a) + 5 * self.q, seed)
        self.o = K.mesh("con", np.zeros((n * m, 3)), OK.grid(n, m), K.pbr("w_con", dark, .95, bump=.9, bscale=18, col2=(.085, .052, .034), cscale=4))
        self.lv = cyl(glow("w_lav", (1, .22, .015), es), None, (c[0], c[1], -20), 1, 1)
        self.D = W.Dots(bombs, (1, .30, .025), 6., "bmb") if bombs else None
        self.r = np.random.default_rng(seed).random((max(bombs, 1), 5))
        self.S = smoke(puffs, 3, (.10, .078, .060)) if puffs else None
        self.lp = K.light("POINT", (c[0], c[1] - .2, 1), watt * .6, (1, .28, .02), .3)
        self.lp.visible_glossy = False
        self.watt = .6 * watt

    def set(self, t, h, r, br=0., bombs=1., smk=1., sh=4.6, ss=.62, sw=.8, sp=.22, fl=1., bs=1.):
        a, q, nz, (x, y, z0) = self.a, self.q, self.nz, self.c
        r0 = .14 * r + .02
        rr = lerp(r0, r, q)
        z = h * (1 - q) ** 1.05 * (1 + .06 * nz) - .12 * h * np.exp(-(q / .05) ** 2) - .03 * q
        A.put(self.o, np.stack([x + rr * np.cos(a) * (1 + .04 * nz), y + rr * np.sin(a) * (1 + .04 * nz), z0 + z], -1).reshape(-1, 3))
        self.lv.location, self.lv.scale = (x, y, z0 + h * .895 if fl > 0 else -60), (r0 * .98, r0 * .98, .004 * h + .002)
        self.lp.location, self.lp.data.energy = (x, y - r * .3, z0 + h * 1.12 + .1), self.watt * fl * (.35 + 1.0 * br) * max(.1, h) ** 1.2
        if self.D:
            f = (self.r[:, 0] + .75 * t) % 1
            an, v = 2 * PI * self.r[:, 1], (.25 + .75 * self.r[:, 2]) * r
            up = h * (1.5 + 1.2 * self.r[:, 3])
            on = (self.r[:, 4] < bombs)
            zz = z0 + np.maximum(h + up * f * (1. - f) * 1.9 - h * f ** 2, .02)
            self.D.set(np.stack([x + v * f * np.cos(an), y + v * f * np.sin(an), zz], -1), on * bs * h * (.005 + .013 * self.r[:, 4] * .9) * (1 - .6 * f))
        if self.S:
            self.S(t, (x, y, z0 + h * .9), smk * (.85 + .25 * br), sh, sw, sp, ss)


def cradle(par=None, s=1.):
    """A small wooden cradle on curved feet, a blanket of squares. .6 long, rocks round x-axis along y."""
    E = K.empty("crd", (0, 0, 0), par)
    E.scale = (s,) * 3
    w = O.WOOD(1)
    for q in (-1, 1):
        box(w, E, (0, q * .30, .22), (.36, .022, .26 if q < 0 else .40), bevel=.012)
        box(w, E, (q * .175, 0, .21), (.022, .60, .20), (0, q * .16, 0), bevel=.008)
        K.tube("crd", [(-.24, q * .30, .06), (-.12, q * .30, .018), (0, q * .30, .004), (.12, q * .30, .018), (.24, q * .30, .06)], .016, w, E)
    box(w, E, (0, 0, .12), (.32, .60, .02))
    for i in range(4):
        for j in range(5):
            ball((U.SAFF(), Y_G(), U.TERRA(), CREAM())[(i + 2 * j) % 4], E, (-.12 + .08 * i, -.24 + .10 * j, .235), (.044, .054, .030))
    ball(CREAM(), E, (0, .235, .275), (.12, .06, .035))
    return E


def Y_G():
    return K.pbr("w_egr", (.020, .20, .10), .7, bump=.3, bscale=50)


def cap(par=None, s=1.):
    """A knitted cap with a ball on top, for a head that is always too big. Rim radius 1 at z = 0."""
    E = K.empty("kcap", (0, 0, 0), par)
    E.scale = (s,) * 3
    pr = [(1.04, .0), (1.10, .10), (1.04, .22), (.98, .24), (.88, .62), (.60, 1.0), (.25, 1.2), (0, 1.25)]
    V.lathe("cp0", pr[:4], CREAM(), E, n=90)
    V.lathe("cp1", pr[3:], U.TERRA(), E, n=90)
    V.lathe("cp2", [(.965, .40), (.975, .42), (.905, .62), (.885, .62)], U.SAFF(), E, n=90)
    for i in range(26):
        ball(CREAM(), E, (.17 * math.cos(2.4 * i) * math.sin(i * .12), .17 * math.sin(2.4 * i) * math.sin(i * .12), 1.33 + .17 * math.cos(i * .12)), .11)
    return E


def stick(loc=(0, 0, 0), h=2.0, par=None):
    """The measuring stick: a painted post with marks. Returns its empty."""
    E = K.empty("stk", loc, par)
    box(CREAM(), E, (0, 0, h / 2), (.13, .03, h), bevel=.006)
    for i in range(int(h / .1)):
        box(U.TERRA() if i % 5 == 4 else K.pbr("w_mrk", (.05, .03, .02), .7), E, (-.030 if i % 5 != 4 else -.012, -.0175, .1 * (i + 1)), (.055 if i % 5 != 4 else .095, .004, .012), bevel=0)
    return E


def album(par=None, s=1., open_=0., png="s35_album.png", pic=None):
    """The photo album: rust linen, a painted label; open_ 0..1. It lies on its back, spine at x = -.17, faces +z. Returns (E, lid)."""
    E = K.empty("alb", (0, 0, 0), par)
    E.scale = (s,) * 3
    ln = K.pbr("w_lin", (.40, .095, .020), .85, bump=.6, bscale=90)
    box(ln, E, (0, 0, .006), (.36, .46, .012), bevel=.004)
    box(CREAM(), E, (.004, 0, .026), (.335, .435, .030), bevel=.004)
    Ld = K.empty("abl", (-.18, 0, .044), E)
    box(ln, Ld, (.18, 0, .006), (.36, .46, .012), bevel=.004)
    if png:
        OK.sign(png, .28, .20, Ld, (.18, .06, .0135), CREAM()).rotation_euler = (-PI / 2, 0, 0)
    Ld.rotation_euler = (0, -2.9 * open_, 0)
    if pic:
        OK.sign(pic, .27, .20, E, (.004, .05, .0425), CREAM()).rotation_euler = (-PI / 2, 0, 0)
    return E, Ld


# ---------------------------------------------------------------- the village
WALLS = ((.58, .27, .055), (.62, .42, .17), (.42, .13, .035), (.20, .32, .20))


def house(loc=(0, 0, 0), s=1., rot=0., c=0, lit=0., door=True):
    """A small house of clay: thick walls, a tiled roof, a green door, one window. 2.2 wide, faces -y. Returns (E, the door's hinge)."""
    E = K.empty("hse", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    box(K.pbr("w_wl%d" % c, WALLS[c], .92, bump=.5, bscale=9, col2=tuple(.7 * q for q in WALLS[c]), cscale=2), E, (0, .8, .72), (2.2, 1.6, 1.44), bevel=.05)
    tl = K.pbr("w_tl", (.42, .115, .030), .85, bump=.3, bscale=20, col2=(.27, .070, .022), cscale=5)
    for q in (-1, 1):
        for i in range(13):
            K.tube("tls", [(-1.26 + .21 * i, .8 + q * 1.02, 1.36), (-1.26 + .21 * i, .8, 1.98)], .085, tl, E)
    for x in (-1.08, 1.08):
        K.mesh("gbl", [(x, 0.02, 1.42), (x, 1.58, 1.42), (x, .8, 1.90)], [(0, 1, 2)], K.pbr("w_wl%d" % c, WALLS[c], .92), E, smooth=False)
    d = K.empty("hdr", (-.66, -.02, 0), E)
    if door:
        box(Y_G(), d, (.27, 0, .50), (.54, .05, 1.0), bevel=.01)
        for i in range(3):
            box(mat("w_dg2", (.014, .13, .065), .7), d, (.27, -.028, .22 + .28 * i), (.46, .014, .20), bevel=.01)
        ball(GOLD(), d, (.47, -.04, .50), .022)
    else:
        box(K.pbr("w_drk", (.010, .008, .006), .9), E, (-.39, -.004, .50), (.54, .02, 1.0), bevel=0)
    box(O.WOOD(1), E, (-.39, -.03, 1.04), (.70, .07, .08))
    w = box(glow("w_wn%d" % int(10 * lit), (1, .52, .13), .05 + 1.6 * lit), E, (.52, -.01, .82), (.46, .03, .42))      # noqa: F841
    for a, b_, x, z in ((.52, .05, .52, .60), (.52, .05, .52, 1.04), (.05, .48, .28, .82), (.05, .48, .76, .82), (.03, .42, .52, .82)):
        box(O.WOOD(1), E, (x, -.03, z), (a, .05, b_), bevel=.005)
    return E, d


def tower(loc=(0, 0, 0), s=1., rot=0.):
    """The old bell tower: rose brown stone, two floors of arches, a bell, a small dome of tiles. 4.6 tall. Returns (E, bell)."""
    E = K.empty("twr", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    st = K.pbr("w_stn", (.40, .235, .125), .92, bump=.9, bscale=7, col2=(.27, .155, .085), cscale=2.5)
    s2 = K.pbr("w_st2", (.52, .34, .19), .92, bump=.6, bscale=12)
    box(st, E, (0, 0, .85), (1.3, 1.3, 1.7), bevel=.04)
    box(s2, E, (0, 0, 1.74), (1.46, 1.46, .13), bevel=.03)
    for z, w, h in ((1.80, 1.16, 1.15), (3.10, .92, .85)):
        for x in (-1, 1):
            for y in (-1, 1):
                box(st, E, (x * w * .40, y * w * .40, z + h / 2), (w * .20, w * .20, h), bevel=.02)
        n = 16
        for sx, sy in ((0, -1), (0, 1), (1, 0), (-1, 0)):
            for i in range(n):
                a = PI * (i + .5) / n
                u, zz = w * .30 * math.cos(a), z + h * .62 + w * .30 * math.sin(a)
                box(s2, E, (u if sx == 0 else sx * w * .40, sy * w * .40 if sx == 0 else u, zz), (.085, .20, .10) if sx == 0 else (.20, .085, .10), (0, -a + PI / 2, 0) if sx == 0 else (a - PI / 2, 0, 0), bevel=.01)
        box(s2, E, (0, 0, z + h + .05), (w * 1.12, w * 1.12, .13), bevel=.03)
    V.lathe("dom", [(.44, 4.07), (.42, 4.25), (.32, 4.42), (.15, 4.54), (.05, 4.58), (.05, 4.70), (0, 4.74)], K.pbr("w_tl", (.42, .115, .030), .85, bump=.3, bscale=20), E, n=60)
    B = K.empty("tbl", (0, 0, 2.78), E)
    V.lathe("tbl", [(.0, 0), (.09, -.01), (.13, -.10), (.16, -.28), (.24, -.42), (.22, -.42), (.14, -.27), (.10, -.08), (0, -.03)], H.COPPER(), B, n=60)
    ball(IRON(), B, (0, 0, -.40), .045)
    return E, B


class Lava:
    """Slow lava: a front of dark blocks with fire in its joints, along x, that comes towards -y. set(t, y): y = where its toe is."""

    def __init__(self, w=7., d=5., h=.75, seed=4, n=760, es=.50, x=0.):
        r = np.random.default_rng(seed)
        self.x, self.w, self.d, self.h, self.n = x, w, d, h, n
        self.r = r.random((n, 6))
        a, b = np.meshgrid(np.linspace(-1, 1, 90), np.linspace(0, 1, 60))
        self.a, self.b, self.nz = a, b, CO.noise(a * w * .9, b * d * .9, seed)
        self.g = K.mesh("lvg", np.zeros((90 * 60, 3)), OK.grid(90, 60), glow("w_lvg", (1, .11, .004), es))
        bk = K.pbr("w_blk", (.022, .017, .014), .95, bump=1., bscale=7, col2=(.060, .042, .032), cscale=3)
        T = []
        for i in range(4):
            o = K.prim("ico_sphere", "blk", bk, None, loc=(0, 0, -30), scale=(1, 1, 1), subdivisions=3)
            v = np.array([p.co for p in o.data.vertices])
            A.put(o, v * (.85 + .42 * CO.noise(v[:, 0] * 1.9 + 7 * i, v[:, 1] * 1.9 + v[:, 2] * 2.3, i + 2))[:, None])
            for p in o.data.polygons:
                p.use_smooth = False
            T.append(o)
        self.B = []
        for i in range(n):
            o = T[i % 4].copy()
            bpy.context.scene.collection.objects.link(o)
            self.B.append(o)

    def top(self, b, x=0.):
        return self.h * np.clip(b * 6, 0, 1) ** .55 * (1 - .10 * np.cos(2.2 * x))

    def set(self, t, y, roll=1., sp=.10):
        f = np.minimum(1, (1 - np.abs(self.a)) * 6) ** .5
        yy = y + self.b * self.d + .30 * self.nz + .5 * self.a ** 2
        A.put(self.g, np.stack([self.x + self.a * self.w / 2, yy, (self.top(self.b) * f * (1 + .10 * self.nz)) - .06], -1).reshape(-1, 3))
        for i, o in enumerate(self.B):
            q = self.r[i]
            b = (q[1] - sp * t * (.3 + .3 * q[0]) * roll) % 1
            b2 = b ** 1.75
            a = 2 * q[0] - 1
            s = (.13 + .24 * q[2] ** 2) * (1.0 - .35 * (b2 < .05))
            e = float(np.minimum(1, (1 - abs(a)) * 6) ** .5)
            o.location = (self.x + a * self.w / 2, y + b2 * self.d + .5 * a * a + .06 * math.sin(9 * q[3]), float(self.top(b2)) * e + .55 * s * (q[4] - .1))
            o.rotation_euler = (6 * q[3] + (2.2 * t * roll * (1 - min(1, b2 * 8))), 6 * q[4], 6 * q[5])
            o.scale = (s, s * .9, s * .8)


def blocks(loc_fn, n=500, seed=6, s=(.10, .34), box_=((-9, 9), (1, 16)), skip=None):
    """A sea of stone: black blocks on ground height loc_fn(x, y)."""
    r = random.Random(seed)
    bk = K.pbr("w_blk", (.022, .017, .014), .95, bump=1., bscale=7, col2=(.060, .042, .032), cscale=3)
    T = []
    for i in range(5):
        o = K.prim("ico_sphere", "blk", bk, None, loc=(0, 0, -30), scale=(1, 1, 1), subdivisions=3)
        v = np.array([p.co for p in o.data.vertices])
        A.put(o, v * (.85 + .42 * CO.noise(v[:, 0] * 1.9 + 7 * i, v[:, 1] * 1.9 + v[:, 2] * 2.3, i + 2))[:, None])
        for p in o.data.polygons:
            p.use_smooth = False
        T.append(o)
    for i in range(n):
        x, y = r.uniform(*box_[0]), box_[1][0] + (box_[1][1] - box_[1][0]) * r.random() ** 1.4
        if skip and skip(x, y):
            continue
        o = T[i % 5].copy()
        bpy.context.scene.collection.objects.link(o)
        q = r.uniform(*s)
        o.location, o.scale, o.rotation_euler = (x, y, loc_fn(x, y) + .2 * q), (q, q * .9, q * .75), (6 * r.random(), 6 * r.random(), 6 * r.random())


def cart(loc=(0, 0, 0), s=1., rot=0., load=True):
    """A wooden cart with two wheels, loaded: a table, a sack, a chair, a door. Returns (E, wheels)."""
    E = K.empty("crt", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    w, w1 = O.WOOD(0), O.WOOD(1)
    box(w, E, (0, 0, .56), (1.5, .80, .06))
    for q in (-1, 1):
        box(w1, E, (0, q * .40, .72), (1.5, .04, .10))
        for i in range(5):
            box(w1, E, (-.70 + .35 * i, q * .40, .68), (.05, .05, .28))
        K.tube("crt", [(-.7, q * .34, .56), (-1.3, q * .30, .60), (-1.9, q * .22, .66)], .032, w1, E)
    R_ = []
    for q in (-1, 1):
        k = K.empty("whl", (.12, q * .50, .42), E)
        K.prim("torus", "whl", w1, k, rot=(PI / 2, 0, 0), major_radius=.38, minor_radius=.036, major_segments=60)
        cyl(IRON(), k, (0, 0, 0), .07, .12, (PI / 2, 0, 0))
        for i in range(8):
            a = PI * i / 8
            box(w, k, (0, 0, 0), (.74, .035, .035), (0, a, 0), bevel=.004)
        R_.append(k)
    if load:
        box(Y_G(), E, (.10, .10, .98), (.62, .05, 1.10), (.0, 1.25, 0), bevel=.01)
        ball(K.pbr("w_sck", (.56, .42, .22), .95, bump=.6, bscale=60), E, (.45, -.12, .74), (.20, .20, .22))
        ball(K.pbr("w_sck", (.56, .42, .22), .95, bump=.6, bscale=60), E, (.12, -.20, .70), (.18, .16, .16))
        V.lathe("jar", [(0, 0), (.09, 0), (.15, .12), (.13, .26), (.07, .32), (.09, .36), (.07, .36), (0, .30)], U.TERRA(), E, n=50).location = (-.35, -.14, .60)
        ball(U.SAFF(), E, (-.42, .20, .72), (.17, .20, .13))
    return E, R_


def dup(o, par=None):
    c = o.copy()
    bpy.context.scene.collection.objects.link(c)
    c.parent = par
    for ch in o.children:
        dup(ch, c)
    return c


def hush(o):
    """A figure's parts, all of them."""
    return [o] + [q for c in o.children for q in hush(c)]


def fire(loc=(0, 0, 0), s=1., n=9, watt=60, sticks=True):
    """A fire of branches. Returns set(t, k)."""
    E = K.empty("fir", loc)
    E.scale = (s,) * 3
    r = random.Random(4)
    if sticks:
        for i in range(12):
            a = 2.4 * i
            K.tube("stc", [(.34 * math.cos(a), .34 * math.sin(a), .02), (.10 * math.cos(a + .3), .10 * math.sin(a + .3), .14), (-.18 * math.cos(a), -.18 * math.sin(a), .26 + .05 * r.random())], .020, O.WOOD(i % 2), E, [1.2, 1, .5])
    F = []
    for i in range(n):
        o = V.lathe("flm", [(0, 0), (.06, .03), (.085, .10), (.06, .22), (.025, .34), (0, .44)], glow("w_fl%d" % (i % 2), ((1, .27, 0), (1, .55, .01))[i % 2], (.50, .90)[i % 2]), E, n=20)
        o.location = (.13 * math.cos(2.4 * i) * (i > 0), .13 * math.sin(2.4 * i) * (i > 0), .08)
        F.append((o, r.random()))
    l_ = K.light("POINT", (0, -.1, .45), watt, (1, .46, .12), .2, parent=E)
    l_.visible_glossy = False

    def f(t, k=1.):
        for i, (o, p) in enumerate(F):
            q = .55 + .45 * abs(math.sin((5 + 3 * p) * t + 9 * p))
            o.scale = ((.8 + .3 * p) * k + 1e-5, (.8 + .3 * p) * k + 1e-5, q * (1.2 - .06 * i) * k + 1e-5)
            o.rotation_euler = (.18 * math.sin(4 * t + 6 * p), .18 * math.cos(5 * t + 6 * p), 0)
        l_.data.energy = watt * k * (1 + .12 * math.sin(17 * t))
    return f


def crow(par=None, loc=(0, 0, 0), rot=0., s=1.):
    """A crow. Faces -y. Returns (E, head)."""
    E = K.empty("crw", loc, par)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    m = K.pbr("w_crw", (.012, .022, .020), .45, bump=.5, bscale=40, coat=.3)
    ball(m, E, (0, .02, .13), (.065, .11, .07), (.35, 0, 0))
    ball(m, E, (0, .15, .10), (.035, .10, .014), (-.2, 0, 0))
    for q in (-1, 1):
        ball(m, E, (q * .055, .04, .135), (.018, .10, .05), (.3, 0, 0))
        K.tube("crw", [(q * .025, 0, .08), (q * .028, -.01, .0)], .006, IRON(), E)
    h = K.empty("crh", (0, -.075, .205), E)
    ball(m, h, (0, 0, 0), .046)
    K.prim("cone", "crb", IRON(), h, loc=(0, -.066, -.006), rot=(PI / 2, 0, 0), radius1=.018, radius2=.001, depth=.065, vertices=20)
    for q in (-1, 1):
        ball(CREAM(), h, (q * .030, -.028, .012), .012)
        ball(O.INK(), h, (q * .035, -.037, .012), .006)
    return E, h


def table(loc=(0, 0, 0), w=1.5, d=.85, h=.62, cloth=True):
    E = K.empty("tab", loc)
    box(O.WOOD(1), E, (0, 0, h), (w, d, .05), bevel=.012)
    for x in (-1, 1):
        for y in (-1, 1):
            box(O.WOOD(1), E, (x * (w / 2 - .08), y * (d / 2 - .08), h / 2), (.07, .07, h))
    if cloth:
        box(U.TERRA(), E, (0, 0, h + .029), (w * .55, d + .01, .006), bevel=.002)
        for i in (-1, 1):
            box(U.SAFF(), E, (i * w * .22, 0, h + .031), (.04, d + .014, .006), bevel=.002)
    return E


def soup(loc=(0, 0, 0), s=1., par=None):
    """A plate of soup. Returns (E, surface mesh setter(t, k))."""
    E = K.empty("sup", loc, par)
    E.scale = (s,) * 3
    V.lathe("sup", [(0, 0), (.09, 0), (.11, .012), (.17, .055), (.225, .062), (.225, .070), (.165, .066), (.10, .022), (0, .018)], K.pbr("w_crk", (.62, .20, .045), .35, coat=.6), E, n=80)
    V.lathe("sup", [(.180, .0665), (.205, .070), (.205, .072), (.180, .069)], Y_G(), E, n=80)
    a, q = np.meshgrid(np.linspace(0, 2 * PI, 70), np.linspace(0, 1, 26))
    o = K.mesh("spw", np.zeros((70 * 26, 3)), OK.grid(70, 26), K.pbr("w_spw", (.72, .27, .035), .12, coat=1.))
    o.parent = E
    M_ = [ball((SAFF(), Y_G(), U.TERRA())[i % 3], E, (.10 * math.cos(2.4 * i) * (.3 + .1 * i), .10 * math.sin(2.4 * i) * (.3 + .1 * i), .058), .014) for i in range(8)]

    def f(t, k=0.):
        w = .010 * k * np.sin(34 * q - 26 * t) * (1 - q ** 3) + .004 * k * np.sin(5 * a + 31 * t) * q
        A.put(o, np.stack([.155 * q * np.cos(a), .155 * q * np.sin(a), .054 + w], -1).reshape(-1, 3))
        for i, m_ in enumerate(M_):
            m_.location.z = .060 + .05 * k * abs(math.sin(13 * t + 1.7 * i))
    return E, f


def room(k=1., day=True, w=5.2, back=3.4):
    """The kitchen of a clay house: ochre walls, a window with a view, a shelf with jars, pots on a beam, a floor of tiles. Returns the hanging pots."""
    P.air("mrn35" if day else "nit35", .55)
    box(K.pbr("w_flr", (.36, .135, .050), .7, bump=.3, bscale=8, col2=(.26, .095, .034), cscale=4), None, (0, 1, -.03), (9, 9, .06), bevel=0)
    wl = K.pbr("w_wl0", WALLS[0], .92, bump=.5, bscale=7, col2=tuple(.75 * q for q in WALLS[0]), cscale=2)
    x0, x1, z0, z1 = -1.95, -.95, 1.0, 1.95
    for c, s in (((x0 / 2 - w / 4, back, 1.4), (w / 2 + x0, .16, 2.8)), (((x1 + w / 2) / 2, back, 1.4), (w / 2 - x1, .16, 2.8)), (((x0 + x1) / 2, back, z0 / 2), (x1 - x0, .16, z0)), (((x0 + x1) / 2, back, (z1 + 2.8) / 2), (x1 - x0, .16, 2.8 - z1))):
        box(wl, None, c, s, bevel=0)
    for q in (-1, 1):
        box(wl, None, (q * w / 2, back - 2.5, 1.4), (.16, 5, 2.8), bevel=0)
    for a in ((x0 - .03, z0, .07, 1.0), (x1 + .03, z0, .07, 1.0)):
        box(Y_G(), None, (a[0], back - .08, a[1] + .475), (a[2], .07, a[3]))
    for z in (z0, z1):
        box(Y_G(), None, ((x0 + x1) / 2, back - .08, z), (1.14, .09, .07))
    box(O.WOOD(1), None, (1.35, back - .20, 1.55), (1.5, .26, .045))
    for i, m in enumerate((U.TERRA(), Y_G(), SAFF(), H.COPPER(), U.TERRA())):
        V.lathe("jar", [(0, 0), (.07, 0), (.11, .10), (.09, .20), (.055, .24), (.07, .27), (.05, .27), (0, .22)], m, None, n=50).location = (.75 + .29 * i, back - .20, 1.575)
    box(O.WOOD(0), None, (.35, 2.55, 2.38), (3.0, .09, .09))
    PT = []
    for i in range(6):
        e = K.empty("hpt", (-.85 + .47 * i, 2.55, 2.34))
        K.tube("hpt", [(0, 0, 0), (0, 0, -.16)], .008, IRON(), e)
        V.lathe("hpt", [(.0, -.36), (.09, -.355), (.13, -.30), (.13, -.20), (.14, -.19), (.12, -.19), (.12, -.29), (0, -.34)], (H.COPPER(), U.TERRA())[i % 2], e, n=50)
        K.tube("hpt", [(-.12, 0, -.20), (-.08, 0, -.13), (0, 0, -.11), (.08, 0, -.13), (.12, 0, -.20)], .007, IRON(), e)
        PT.append(e)
    K.light("AREA", (-1.4, back + 1.6, 2.4), 210 * k, (1, .84, .55), 1.2, (0, 1.2, .6)).visible_glossy = False
    K.light("AREA", (-1.2, -1.6, 2.3), 62 * k, (1, .74, .42), 1.1, (0, 1.8, .9)).visible_glossy = False
    K.light("AREA", (2.0, -.4, 2.0), 26 * k, (.5, 1, .78), .9, (0, 1.8, .9)).visible_glossy = False
    return PT


class Deep:
    """The ground cut open: brown layers down to dark rock, and one glowing finger that climbs through it. x -4..4, top at z = 0, down to -d. set(t, k): k = height of the finger 0..1."""

    def __init__(self, d=5., y=3., seed=2, x=.0, es=1.5):
        self.d, self.y, self.x = d, y, x
        n, m = 150, 110
        a, b = np.meshgrid(np.linspace(-6, 6, n), np.linspace(0, 1, m))
        nz = CO.noise(a * .8, b * 6, seed)
        ln = b * d + .16 * nz
        me = K.mesh("cut", np.stack([a, y + .10 * nz + .05 * np.sin(ln * 9), -b * d], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("w_lay", (.15, .068, .026), .95, bump=.9, bscale=10, col2=(.075, .040, .022), cscale=1.6))      # noqa: F841
        r = np.random.default_rng(seed)
        bk = K.pbr("w_dst", (.10, .060, .034), .95, bump=.8, bscale=9, col2=(.050, .032, .022), cscale=3)
        for i in range(150):
            q = r.random(6)
            o = K.prim("ico_sphere", "dst", bk, None, loc=(-5 + 10 * q[0], y - .03, -.35 - (d - .4) * q[1]), rot=(6 * q[2], 6 * q[3], 0), scale=((.05 + .17 * q[4] ** 2),) * 3, subdivisions=2)
            for p in o.data.polygons:
                p.use_smooth = False
        P_ = []
        rr = random.Random(seed)
        for i in range(26):
            z = -d - .3 + (d + .3) * i / 25
            P_.append((x + .32 * math.sin(1.3 * z + 1) * (1 - i / 25) + rr.uniform(-.07, .07), y - .05, z))
        self.P = np.array(P_)
        self.o = K.mesh("fng", np.zeros((26 * 12, 3)), OK.grid(12, 26), glow("w_fng", (1, .19, .010), es * .55))
        self.h = K.mesh("fnh", np.zeros((26 * 12, 3)), OK.grid(12, 26), glow("w_fnh", (1, .40, .01), es * .7))
        self.l = K.light("POINT", (x, y - .5, -d), 60, (1, .34, .06), .2)
        self.l.visible_glossy = False

    def tip(self, k):
        s = k * 25
        i = min(24, int(s))
        return self.P[i] + (self.P[i + 1] - self.P[i]) * (s - i)

    def set(self, t, k, w=.16):
        s = np.arange(26) / 25
        c = np.linspace(0, 2 * PI, 12)
        tp = self.tip(k)
        Q = np.where((s <= k)[:, None], self.P, tp)
        r = w * np.clip((k - s) * 6, 0, 1) ** .6 * (1 + .14 * np.sin(6 * t - 14 * s)) * (1.35 - .6 * s)
        for o, f, dy in ((self.o, 1., 0), (self.h, .42, -.09)):
            A.put(o, np.stack([Q[:, None, 0] + f * r[:, None] * np.cos(c), Q[:, None, 1] + dy + f * r[:, None] * .6 * np.sin(c), Q[:, None, 2] + 0 * c], -1).reshape(-1, 3))
        self.l.location = (tp[0], self.y - .55, tp[2])
        self.l.data.energy = 60 + 12 * math.sin(7 * t)
        return tp


def shock(t, a=1.):
    """A shaking hand of the earth: small quick offsets."""
    return a * (.6 * math.sin(41 * t) + .4 * math.sin(67 * t + 1)), a * (.6 * math.sin(53 * t + 2) + .4 * math.sin(37 * t))
