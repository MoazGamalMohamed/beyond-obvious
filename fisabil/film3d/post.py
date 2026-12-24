"""The kit of film 40 «ساعي بريد لم يصل بعد»: a night post office among the stars and the postman who has been on the road for fifty years.

Look: a bottle-green night with an amber edge, walnut and brass pigeonholes, a tomato-red letter box, mustard lamps. No light blue, no pink.
"""
import math
import random

try:
    import bpy
    import godwit as P
    import kit as K
    import lost as O
    import milpa as M
    import nerves as W
    import numpy as np
    import oklo as OK
    import plug as Q
    import punch as R
    import rogue as U
    import taiga as A
    import villa as V
    from mathutils import Vector
    from milpa import glow
    from rogue import GOLD, IRON, RL, RR, ball, box, cyl, ease, lerp, mat, ring, seg          # noqa: F401
    A.SKY.update({
        "nit40": ((.036, .042, .030), [(0, (.004, .014, .012)), (.27, (.010, .042, .036)), (.40, (.006, .030, .028)), (1, (.002, .010, .012))], (-4, -4, 6), .35, (1, .80, .50)),
        "amb40": ((.050, .036, .018), [(0, (.040, .020, .008)), (.24, (.42, .17, .035)), (.33, (.12, .075, .030)), (.48, (.012, .046, .038)), (1, (.003, .014, .015))], (5, -3, 4), .7, (1, .72, .40)),
        "daw40": ((.085, .070, .046), [(0, (.030, .022, .010)), (.27, (1., .50, .12)), (.34, (.70, .42, .16)), (.50, (.14, .22, .15)), (1, (.012, .070, .064))], (6, 5, 2.4), 1.5, (1, .68, .36)),
        "ktc40": ((.120, .095, .055), [(0, (.10, .070, .030)), (.4, (.62, .46, .22)), (1, (.26, .28, .16))], (-3, -5, 6), 1.1, (1, .86, .60)),
        "drk40": ((.012, .012, .008), [(0, (.003, .003, .002)), (1, (.002, .005, .005))], (-3, -5, 6), .12, (1, .84, .60)),
        "arc40": ((.034, .026, .014), [(0, (.014, .010, .005)), (.5, (.030, .021, .010)), (1, (.012, .010, .006))], (-3, -6, 7), .10, (1, .80, .50))})
except ImportError:                                                 # finish.py reads scene files outside Blender
    pass
PI = math.pi


def hb(m, par=None, loc=(0, 0, 0), half=(1, 1, 1), rot=(0, 0, 0), bevel=.01):
    """A box given by its half sizes."""
    return box(m, par, loc, tuple(2 * q for q in half), rot, bevel)


def WALN(n=0):
    return O.WOOD(n)


def CREAM():
    return mat("s_cre", (.80, .70, .46), .55, coat=.35)


def TOM():
    """The red of a letter box."""
    return mat("s_tom", (.52, .080, .022), .35, coat=.8, bump=.15, bscale=30)


def LEATHER():
    return mat("s_lea", (.40, .17, .045), .7, bump=.4, bscale=40)


def PAPER(n=0):
    return mat("s_pap%d" % n, ((.80, .70, .47), (.72, .52, .25), (.62, .66, .40))[n], .85, bump=.15, bscale=18)


def INK():
    return mat("s_ink", (.012, .040, .026), .5)


# ---------------------------------------------------------------- the two at the post office
def ziad(loc=(0, 0, 0), rot=0., hat=False):
    """Ziad on a cold night: a rust jumper with a mustard scarf, bottle-green trousers."""
    z = U.ziad(loc, rot)
    for n, c, c2 in (("z_c25", (.46, .130, .030), (.34, .085, .020)), ("z_o25", (.040, .105, .065), (.028, .075, .046))):
        for m in bpy.data.materials:
            if m.name.startswith(n):
                for nd in m.node_tree.nodes:
                    if nd.type == "VALTORGB":
                        nd.color_ramp.elements[0].color, nd.color_ramp.elements[-1].color = (*c, 1), (*c2, 1)
                i = m.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
                if not i.is_linked:
                    i.default_value = (*c, 1)
    return z


def cap(par, loc=(0, 0, 0), s=1., col=(.060, .150, .070)):
    """A postman's cap: a flat crown, a black peak, a brass horn as a badge."""
    E = K.empty("pcp", loc, par)
    E.scale = (s,) * 3
    c = mat("s_cap", col, .85, bump=.3, bscale=60)
    V.lathe("pcp", [(.232, .0), (.240, .015), (.244, .085), (.285, .130), (.300, .165), (.280, .185), (.12, .200), (0, .198)], c, E, n=80)
    V.lathe("pcp", [(.243, .012), (.250, .016), (.252, .060), (.245, .066)], TOM(), E, n=80)
    n = 25
    v = [(r * math.sin(a), -r * math.cos(a) * 1.06, z) for r, z in ((.225, .010), (.300, -.010), (.365, -.045), (.360, -.052), (.225, -.002)) for a in np.linspace(-.95, .95, n)]
    K.mesh("pcp", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(4) for i in range(n - 1)], mat("s_pek", (.020, .026, .020), .22, coat=1.), E)
    K.tube("pcp", [(.045 * math.cos(a), -.262 - .004 * math.sin(a), .105 + .035 * math.sin(a)) for a in np.linspace(.4, 2 * PI + .1, 20)] + [(.085, -.262, .095)], .010, O.BRASS(), E, [.6] * 19 + [1, 2.2])
    return E


def burghi(cap_=True, tie=True):
    """Burghi behind the counter: a postmaster's cap, a tomato bow tie, sleeve bands."""
    b = P.burghi(cap=False, pillow=False)
    H_, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    if cap_:
        h = cap(H_, (0, .035, .235), 1.02)
        h.rotation_euler = (-.12, .07, 0)
    if tie:
        for s in (-1, 1):
            ball(TOM(), B, (s * .062, -.200, .428), (.062, .022, .040), (0, s * .25, 0))
        ball(TOM(), B, (0, -.212, .428), (.022, .020, .024))
    return b


def _bez(a, b, c, q):
    return tuple((1 - q) ** 2 * a[i] + 2 * q * (1 - q) * b[i] + q * q * c[i] for i in range(3))


# ---------------------------------------------------------------- the postman
class Postman:
    """The probe as a postman: a many-sided golden body with two eyes, the white... ivory dish as a cap, a letter bag, a boom with a small lamp, thin arms and legs; optional bicycle.

    pose(t, look, wide, brow, blink, hum 0..1, dish (rx, ry), hands ((x, y, z), (x, y, z)), feet, turn, lid 0..1). Its own place is E; about 2 high with the dish."""

    def __init__(self, bike=True, old=0., s=1., bag=True, foil=False):
        E = self.E = K.empty("vyg", (0, 0, 0))
        E.scale = (s,) * 3
        cr, br = mat("s_vcr", (.86, .78, .58), .5, coat=.4), O.BRASS()
        body = mat("s_foi", (.90, .87, .76), .30, metal=.80, bump=.8, bscale=11) if foil else mat("s_vbd", (.80, .55, .12), .35, coat=.7, bump=.5, bscale=22, col2=(.52, .30, .070) if old else None, cscale=5)
        cyl(body, E, (0, 0, 1.12), .30, .23, n=10, bevel=.012)
        for z in (1.0, 1.24):
            cyl(br, E, (0, 0, z), .315, .018, n=10, bevel=.006)
        D = self.D = K.empty("vds", (0, -.02, 1.52), E)
        V.lathe("vds", [(0, -.10), (.20, -.075), (.40, .0), (.54, .10), (.545, .115), (.40, .02), (.20, -.055), (0, -.08)], cr, D, n=110)
        for i in range(3):
            a = 2 * PI * i / 3 + .5
            K.tube("vds", [(.42 * math.cos(a), .42 * math.sin(a), .03), (.05 * math.cos(a), .05 * math.sin(a), .34)], .011, br, D)
        ball(br, D, (0, 0, .35), (.07, .07, .045))
        cyl(br, E, (0, 0, 1.34), .05, .22)
        import sea5 as Z5
        self.Z5, self.ey = Z5, Z5.eyes(E, .092, .115, -.30, 1.16)
        self.br = [K.tube("vbr", [(0, 0, 0)] * 4, .014, INK(), E, [.5, 1.2, 1.2, .5]) for _ in range(2)]
        self.m = [K.tube("vmt", [(0, 0, 0)] * 9, .012, INK(), E, [.4] + [1] * 7 + [.4]), None]
        K.tube("vbm", [(.30, 0, 1.12), (.66, .02, 1.16), (1.15, .02, 1.26)], .016, br, E)
        box(IRON(), E, (1.18, .02, 1.28), (.14, .12, .18), bevel=.015)
        self.lm = glow("s_vlm", (1, .70, .30), 2.4)
        ball(self.lm, E, (1.18, -.075, 1.28), .038)
        K.tube("vb2", [(-.30, 0, 1.12), (-.62, .02, 1.02)], .018, br, E)
        for i in range(3):
            cyl(IRON(), E, (-.66 - .13 * i, .02, 1.0 - .03 * i), .075, .11, (0, PI / 2 + .2, 0), 40, .01)
        self.WH = []
        self.bike = bike
        rb = Q.RUBBER()
        if bike:
            BK = K.empty("bik", (0, 0, 0), E)
            for x in (-.52, .52):
                e = K.empty("bwh", (x, .02, .30), BK)
                ring(rb, e, (0, 0, 0), .285, .028, (PI / 2, 0, 0))
                ring(br, e, (0, 0, 0), .255, .010, (PI / 2, 0, 0))
                for i in range(10):
                    a = PI * i / 10
                    K.tube("spk", [(-.25 * math.cos(a), 0, -.25 * math.sin(a)), (.25 * math.cos(a), 0, .25 * math.sin(a))], .0045, br, e)
                self.WH.append(e)
            for P2 in ([(-.52, .02, .30), (-.12, .02, .34), (.36, .02, .78), (-.18, .02, .74), (-.52, .02, .30)], [(-.12, .02, .34), (-.20, .02, .92)], [(.52, .02, .30), (.36, .02, .78), (.32, .02, .95)],
                       [(.32, -.22, .97), (.31, .02, .95), (.32, .26, .97)]):
                K.tube("bfr", P2, .022, TOM(), BK)
            self.CK = K.empty("bck", (-.12, .02, .34), BK)
            ring(br, self.CK, (0, -.03, 0), .085, .010, (PI / 2, 0, 0))
        self.LG = [K.tube("vlg", [(0, 0, 0)] * 8, .026, cr, E) for _ in range(2)]
        self.FT = [ball(rb, E, (0, 0, 0), (.075, .045, .035)) for _ in range(2)]
        self.AR = [K.tube("var", [(0, 0, 0)] * 8, .022, cr, E) for _ in range(2)]
        self.HN = [ball(U.SAFF(), E, (0, 0, 0), .048) for _ in range(2)]
        if bag:
            bg = self.bag = K.empty("bag", (-.36, -.24, .86), E)
            box(LEATHER(), bg, (0, 0, 0), (.36, .13, .28), bevel=.03)
            box(LEATHER(), bg, (0, -.05, .07), (.38, .06, .18), bevel=.03)
            box(br, bg, (0, -.085, .0), (.05, .02, .05), bevel=.006)
            K.tube("bst", [(-.16, .02, .12), (.02, -.09, .42), (.36, .02, .60)], .013, LEATHER(), bg)
        if old:                                                   # patches and a crooked aerial
            for i, (a, z) in enumerate(((-.9, 1.06), (-2.3, 1.18))):
                box(mat("s_pch", (.42, .14, .035), .8), E, (.292 * math.cos(a), .292 * math.sin(a), z), (.11, .012, .085), (0, 0, a + PI / 2), .004)

    def pose(self, t, go=0., look=(0, 0), wide=.6, brow=0., blink=9., hum=0., dish=(0, 0), hands=None, feet=None, lids=0., smile=1., k=1.):
        E = self.E
        self.D.rotation_euler = (dish[0], dish[1], 0)
        self.Z5.look(self.ey, look[0], look[1], .092, blink, wide)
        for i, (e, _) in enumerate(self.ey):
            e.scale.z *= max(.08, 1 - lids)
            sg = 1 if i else -1
            A.pts(self.br[i], [(sg * .115 + q * .085, -.335, 1.285 + .03 * wide + .030 * brow - .10 * lids - (.030 * brow * q * sg) - .012 * q * q) for q in (-1, -.4, .3, 1)])
        o = .010 + .020 * hum * (.6 + .4 * math.sin(23 * t))
        A.pts(self.m[0], [(.12 * c, -.325 - .02 * (1 - c * c), 1.022 - smile * .034 * (1 - c * c) + o * math.sin(9 * c + 14 * t) * hum) for c in np.linspace(-1, 1, 9)])
        if self.bike:
            for w_ in self.WH:
                w_.rotation_euler.y = go
            self.CK.rotation_euler.y = go * .6
        for i in range(2):
            s = 1 if i else -1
            if feet:
                f = feet[i]
            elif self.bike:
                a = go * .6 + PI * i
                f = (-.12 + .10 * math.cos(-a), -.10 if i == 0 else .12, .34 + .10 * math.sin(-a))
            else:
                f = (s * .13, -.02, .04)
            hp = (s * .10, .0, 1.0)
            kn = (.5 * (hp[0] + f[0]) + (.16 if self.bike else .03 * s), .5 * (hp[1] + f[1]) - (.02 if self.bike else .06), .5 * (hp[2] + f[2]) + .04)
            A.pts(self.LG[i], [_bez(hp, kn, f, j / 7) for j in range(8)])
            self.FT[i].location = (f[0] + .03, f[1], f[2] - .01)
            h = hands[i] if hands else ((.32, -.22 if i == 0 else .26, .99) if self.bike else (s * .46, -.10, .86))
            sh = (s * .27, -.10, 1.10)
            el = ((sh[0] + h[0]) / 2 + s * .10, (sh[1] + h[1]) / 2 - .06, (sh[2] + h[2]) / 2 - .10)
            A.pts(self.AR[i], [_bez(sh, el, h, j / 7) for j in range(8)])
            self.HN[i].location = h
        OK.ES(self.lm, 2.4 * k)


# ---------------------------------------------------------------- things of the post
def letter(par=None, loc=(0, 0, 0), s=1., c=0, rot=(0, 0, 0)):
    """An envelope standing in the x-z plane, face to -y; .34 wide."""
    E = K.empty("ltr", loc, par)
    E.scale, E.rotation_euler = (s,) * 3, rot
    hb(PAPER(c), E, (0, 0, 0), (.17, .004, .115), bevel=.003)
    K.tube("ltr", [(-.165, -.007, .108), (0, -.009, -.005), (.165, -.007, .108)], .0035, mat("s_ln", (.34, .20, .070), .8), E)
    cyl(TOM(), E, (0, -.010, -.004), .026, .010, (PI / 2, 0, 0), 30, .003)
    return E


class Letters:
    """A flock of envelopes that beat like birds: set(t, path function i, t -> (x, y, z), k)."""

    def __init__(self, n=24, seed=1, s=.8):
        r = np.random.default_rng(seed)
        self.r, self.L, self.s = r.random((n, 5)), [], s
        for i in range(n):
            e = K.empty("lfl", (0, 0, -9))
            w = [K.empty("lwg", (0, 0, 0), e) for _ in range(2)]
            for j, sg in enumerate((-1, 1)):
                hb(PAPER(i % 3), w[j], (sg * .085, 0, 0), (.085, .115, .003), bevel=0)
            ball(TOM(), e, (0, -.02, .006), (.022, .022, .008))
            self.L.append((e, w))

    def set(self, t, f, k=1.):
        for i, (e, w) in enumerate(self.L):
            p, q = Vector(f(i, t)), Vector(f(i, t + .05))
            d = q - p
            e.location = p
            e.scale = (self.s * (.7 + .5 * self.r[i, 0]) * k,) * 3
            e.rotation_euler = (math.atan2(d.z, math.hypot(d.x, d.y) + 1e-6), .25 * math.sin(3 * t + i), math.atan2(d.y, d.x) - PI / 2)
            b = .75 * math.sin((9 + 4 * self.r[i, 1]) * t + 6 * self.r[i, 2])
            w[0].rotation_euler.y, w[1].rotation_euler.y = b, -b


def parcel(par=None, loc=(0, 0, 0), s=1., lid=False):
    """Brown paper, string, a red seal; .5 wide, stands on z = 0. With lid=True returns (E, lid empty): the box is open under it."""
    E = K.empty("prc", loc, par)
    E.scale = (s,) * 3
    st = mat("s_str", (.62, .46, .20), .9)
    if not lid:
        hb(PAPER(1), E, (0, 0, .15), (.25, .19, .15), bevel=.014)
        for a in (0, 1):
            K.tube("prs", [(-.256, 0, 0), (-.256, 0, .305), (.256, 0, .305), (.256, 0, 0)] if a else [(0, -.196, 0), (0, -.196, .305), (0, .196, .305), (0, .196, 0)], .008, st, E)
        for sg in (-1, 1):
            K.tube("prs", [(0, 0, .31), (sg * .08, .03, .37), (sg * .13, 0, .33), (sg * .04, -.01, .31)], .008, st, E)
        cyl(TOM(), E, (.12, -.196, .20), .040, .014, (PI / 2, 0, 0), 40, .004)
        return E
    for x, y, w, d in ((0, -.185, .25, .008), (0, .185, .25, .008), (-.245, 0, .008, .19), (.245, 0, .008, .19)):
        hb(PAPER(1), E, (x, y, .14), (w, d, .14), bevel=.003)
    hb(PAPER(1), E, (0, 0, .006), (.25, .19, .006), bevel=0)
    L_ = K.empty("prl", (0, .19, .285), E)
    hb(PAPER(1), L_, (0, -.19, .012), (.258, .198, .012), bevel=.006)
    K.tube("prs", [(-.262, -.19, 0), (-.262, -.19, .028), (.262, -.19, .028), (.262, -.19, 0)], .008, st, L_)
    return E, L_


def phone(par=None, loc=(0, 0, 0), s=1.):
    """A brass desk telephone with a dial; returns (E, hand piece empty, dial empty). The hand piece lies along x at z = .235."""
    E = K.empty("tel", loc, par)
    E.scale = (s,) * 3
    k = mat("s_tel", (.045, .125, .075), .25, coat=1.)
    V.lathe("tel", [(0, 0), (.17, 0), (.175, .02), (.12, .06), (.075, .12), (.07, .16), (.095, .175), (0, .18)], k, E, n=70, sy=.9)
    for sg in (-1, 1):
        K.tube("tel", [(sg * .05, 0, .17), (sg * .10, 0, .20), (sg * .115, 0, .245)], .012, O.BRASS(), E)
    D = K.empty("tdl", (0, -.112, .075), E)
    D.rotation_euler = (PI / 2 - .62, 0, 0)
    V.lathe("tdl", [(0, .0), (.075, 0), (.078, .006), (.074, .012), (0, .013)], O.BRASS(), D, n=60)
    for i in range(10):
        a = .5 + 2 * PI * i / 12
        cyl(INK(), D, (.055 * math.cos(a), .055 * math.sin(a), .0135), .0095, .003, bevel=0, n=20)
    H = K.empty("trc", (0, 0, .245), E)
    K.tube("trc", [(-.16, 0, 0), (-.08, 0, .025), (.08, 0, .025), (.16, 0, 0)], .020, k, H)
    for sg in (-1, 1):
        V.lathe("trc", [(0, 0), (.046, 0), (.050, .012), (.035, .040), (0, .05)], O.BRASS(), H, n=40).location = (sg * .155, 0, -.036)
    return E, H, D


def pigeonholes(w=5., h=3.4, cell=.36, seed=1, par=None, full=.72, gone=()):
    """A wall of walnut boxes with brass frames; letters stick out. Front at y = 0, facing -y, from z = 0. Returns E."""
    E = K.empty("pgh", (0, 0, 0), par)
    n, m = int(w / cell), int(h / cell)
    w, h = n * cell, m * cell
    q = np.random.default_rng(seed)
    hb(mat("s_dkw", (.050, .026, .012), .8), E, (0, .30, h / 2), (w / 2, .02, h / 2), bevel=0)
    for i in range(n + 1):
        hb(WALN(1), E, (-w / 2 + i * cell, .15, h / 2), (.014, .16, h / 2 + .02), bevel=.004)
    for j in range(m + 1):
        hb(WALN(0), E, (0, .15, j * cell), (w / 2 + .02, .162, .014), bevel=.004)
    for i in range(n):
        for j in range(m):
            x, z = -w / 2 + (i + .5) * cell, (j + .5) * cell
            hb(O.BRASS(), E, (x, -.016, z - cell / 2 + .014), (.050, .004, .018), bevel=.003)
            if (i, j) in gone or q.random() > full:
                continue
            for k in range(1 + int(3 * q.random())):
                hb(PAPER(int(3 * q.random())), E, (x - .07 + .055 * k + .02 * q.random(), .10 + .05 * q.random(), z - .05), (.004, .10, .10 + .02 * q.random()), (0, .10 - .22 * q.random(), 0), 0)
    return E


def lamp(loc, watt=36, s=1., col=(1, .76, .42), drop=1.6):
    """A hanging lamp with a green shade."""
    x, y, z = loc
    K.tube("lmp", [(x, y, z), (x, y, z + drop)], .008, IRON(), None)
    V.lathe("lmp", [(.03, .10), (.10, .07), (.24, -.04), (.25, -.055), (.235, -.045), (.09, .055)], mat("s_shd", (.040, .16, .080), .3, coat=.9), None, n=70).location = (x, y, z)
    ball(glow("s_blb", (1, .78, .42), 6), None, (x, y, z - .015), .055)
    return K.light("POINT", (x, y, z - .12), watt, col, .10)


def office(k=1., y=3.2, w=7.6, h=3.3, seed=1, look="amb40", stars=True, lamps=((-1.5, 2.0, 2.55), (1.5, 2.0, 2.55)), floor=True, window=None, tgt=(0, .8, 1.2)):
    """The night post office: a deck of planks among the stars, a wall of pigeonholes, lamps, a red letter box. Returns (star function, list of lamps)."""
    P.air(look, k)
    st = O.stars(800, 6, 60., 1.) if stars else (lambda t: None)
    if floor:
        U.planks(-3, y + .4, 9., 0)
    if window is None:
        pigeonholes(w, h, seed=seed).location = (0, y, 0)
    else:                                                          # two halves and the night between them
        a, b = window
        for i, (x0, x1) in enumerate(((-w / 2, a), (b, w / 2))):
            pigeonholes(x1 - x0, h, seed=seed + i).location = ((x0 + x1) / 2, y, 0)
    LS = [lamp(p, 46 * k) for p in lamps]
    K.light("AREA", (-2.6, -2.6, 3.2), 95 * k, (1, .84, .58), 1.8, tgt).visible_glossy = False
    K.light("AREA", (2.9, -1.0, 2.2), 55 * k, (.62, 1, .72), 1.8, tgt).visible_glossy = False
    return st, LS


def mailbox(loc=(0, 0, 0), s=1., rot=0.):
    """A round red letter box with a brass mouth."""
    E = K.empty("mbx", loc)
    E.scale, E.rotation_euler.z = (s,) * 3, rot
    V.lathe("mbx", [(0, 0), (.25, 0), (.255, .06), (.22, .08), (.22, 1.02), (.27, 1.05), (.275, 1.12), (.20, 1.20), (0, 1.24)], TOM(), E, n=90)
    hb(O.BRASS(), E, (0, -.215, .90), (.13, .02, .032), bevel=.008)
    hb(INK(), E, (0, -.232, .90), (.105, .006, .012), bevel=.003)
    hb(CREAM(), E, (0, -.217, .62), (.10, .012, .13), bevel=.006)
    K.tube("mbx", [(.05 * math.cos(a), -.235, .62 + .035 * math.sin(a)) for a in np.linspace(.4, 2 * PI, 18)] + [(.09, -.235, .60)], .008, O.BRASS(), E)
    return E


def counter(loc=(0, 0, 0), w=2.4, h=.86):
    """The counter of the complaints desk with its bell. Returns (E, bell empty)."""
    E = K.empty("cou", loc)
    hb(WALN(1), E, (0, 0, h - .03), (w / 2, .32, .030), bevel=.014)
    hb(WALN(0), E, (0, .02, (h - .06) / 2), (w / 2 - .06, .24, (h - .06) / 2), bevel=.006)
    n = max(2, int(w / .42))
    for i in range(n):
        x = (i + .5) / n * (w - .2) - (w - .2) / 2
        hb(mat("s_pnl", (.050, .14, .080), .45, coat=.5), E, (x, -.228, h * .47), ((w - .2) / n / 2 - .035, .012, h * .34), bevel=.012)
        cyl(O.BRASS(), E, (x, -.245, h * .47), .030, .012, (PI / 2, 0, 0), 30, .003)
    hb(O.BRASS(), E, (0, -.322, h - .03), (w / 2, .006, .014), bevel=.003)
    b = K.empty("cbl", (-.34 * w, -.14, h), E)
    V.lathe("cbl", [(0, 0), (.075, 0), (.078, .012), (.02, .018)], IRON(), b, n=40)
    V.lathe("cbl", [(.068, .020), (.066, .045), (.045, .072), (.012, .082), (0, .083)], GOLD(), b, n=50)
    ball(O.BRASS(), b, (0, 0, .096), .014)
    return E, b


# ---------------------------------------------------------------- the sky
def _paint(o, m, c):
    a = o.data.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
    a.data.foreach_set("color", np.array(c, np.float32).ravel())
    nt = m.node_tree
    q = nt.nodes.new("ShaderNodeVertexColor")
    q.layer_name = "Col"
    i = nt.nodes["Principled BSDF"].inputs["Base Color"]
    for l in list(i.links):
        nt.links.remove(l)
    nt.links.new(q.outputs[0], i)


PAL = {"jup": [(.60, .34, .13), (.86, .66, .38), (.44, .17, .055), (.92, .78, .50), (.56, .24, .080), (.80, .54, .26)],
       "sat": [(.72, .46, .17), (.86, .64, .30), (.60, .34, .11), (.92, .74, .42), (.66, .42, .15)],
       "tit": [(.80, .40, .080), (.86, .46, .10), (.74, .34, .060)],
       "io": [(.84, .62, .14), (.90, .74, .30), (.58, .30, .060)]}


def planet(kind="jup", r=1., loc=(0, 0, 0), n=420, m=210, spot=True, seed=2):
    """A painted ball: "jup" with storms and the great spot, "sat" bands, "tit" orange haze, "io" sulphur with dark hearths."""
    pal = np.array(PAL[kind])
    a, b = np.meshgrid(np.linspace(0, PI, m), np.linspace(0, 2 * PI, n, endpoint=False), indexing="ij")
    x, y, z = np.sin(a) * np.cos(b), np.sin(a) * np.sin(b), np.cos(a)
    g = np.random.default_rng(seed)

    def wav(X, Y, Z, f, k=5):
        s = 0
        for i in range(k):
            d, p = g.normal(size=3), g.uniform(0, 6.28)
            s = s + np.sin(f * (1.6 ** i) * (d[0] * X + d[1] * Y + d[2] * Z) + p) / 1.5 ** i
        return s / 2.2
    if kind in ("jup", "sat"):
        w1 = wav(x, y, 3 * z, 3.)
        w2 = wav(x + .3 * w1, y - .2 * w1, 6 * z, 9., 4)
        q = (z * .5 + .5) * (15 if kind == "jup" else 11) + (.38 * w1 + .30 * w2) * (1. if kind == "jup" else .18) * np.sin(a)
        i = np.floor(q).astype(int)
        f = q - i
        f = np.clip((f - .5) * 2.2 + .5, 0, 1)
        f = f * f * (3 - 2 * f)
        c = pal[i % len(pal)] * (1 - f)[..., None] + pal[(i + 1) % len(pal)] * f[..., None]
        if kind == "jup":
            c *= (1 + .16 * w2)[..., None]
            if spot:
                db = (b - 1.5 * PI + PI) % (2 * PI) - PI
                e = np.sqrt((db / .34) ** 2 + ((a - 1.95) / .15) ** 2)
                k = np.clip((1.15 - e) / .25, 0, 1)[..., None]
                sw = .5 + .5 * np.sin(14 * e + 1.2 * np.arctan2((a - 1.95) / .15, db / .34))
                c = c * (1 - k) + k * (np.array((.62, .150, .036)) * (.75 + .45 * sw[..., None]))
    else:
        w1, w2 = wav(x, y, z, 2.4), wav(x, y, z, 7., 5)
        q = np.clip(.5 + .6 * w1 + .35 * w2, 0, 1.99)
        i = np.floor(q).astype(int)
        c = pal[i] * (1 - (q - i))[..., None] + pal[i + 1] * (q - i)[..., None]
        if kind == "io":
            for _ in range(46):
                d = g.normal(size=3)
                d /= np.linalg.norm(d)
                u = np.arccos(np.clip(x * d[0] + y * d[1] + z * d[2], -1, 1)) / g.uniform(.03, .10)
                c = np.where((u < 1)[..., None], (.10, .055, .022), np.where((u < 1.7)[..., None], c * .4 + np.array((.80, .30, .040)) * .6, c))
    mt = K.pbr("s_pl_" + kind, (1, 1, 1), .75, bump=.25 if kind == "io" else 0, bscale=9)
    E = K.empty("pln", loc)
    f_ = [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(m - 1) for i in range(n)]
    o = K.mesh("pln", (r * np.stack([x, y, z], -1)).reshape(-1, 3).tolist(), f_, mt, E)
    _paint(o, mt, np.concatenate([c, np.ones((*c.shape[:2], 1))], -1).reshape(-1, 4))
    return E


def rings_(par, r0=1.32, r1=2.35, n=260, m=64, seed=3):
    """Saturn's rings, flat in the x-y plane, a thousand grooves, two gaps."""
    g = np.random.default_rng(seed)
    q = np.linspace(0, 1, m)
    b = np.linspace(0, 2 * PI, n, endpoint=False)
    rr = r0 + (r1 - r0) * q
    v = [(p * math.cos(a), p * math.sin(a), 0) for p in rr for a in b]
    k = .35 + .65 * g.random(m)
    c = np.repeat((np.array((.86, .62, .30)) * k[:, None] ** 1.4)[:, None], n, 1)
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) if j not in (38, 39, 40, 56) for i in range(n)]
    mt = K.pbr("s_rng", (1, 1, 1), .7)
    o = K.mesh("srg", v, f, mt, par)
    _paint(o, mt, np.concatenate([c, np.ones((m, n, 1))], -1).reshape(-1, 4))
    return o


def keylight(k=1., tgt=(0, 2.6, 1.1), warm=(1, .82, .54), cool=(.60, 1, .72)):
    """A warm lamp from the left, a green one from the right, a rim."""
    for p, w, c, s in (((-2.6, -1.4, 3.2), 210, warm, 1.9), ((2.9, .2, 2.0), 95, cool, 2.0), ((1.4, 5.4, 3.2), 150, (1, .74, .40), 1.5)):
        K.light("AREA", p, w * k, c, s, tgt).visible_glossy = False


# ---------------------------------------------------------------- the rocket
class Flame:
    """A flame that hangs down from its place: set(t, k)."""

    def __init__(self, par, loc=(0, 0, 0), r=.2, h=1.6, n=4):
        self.E = K.empty("flm", loc, par)
        self.F = []
        for i in range(n):
            q = 1 - i / n
            m = glow("s_fl%d" % i, ((.95, .26, .030), (1, .46, .070), (1, .70, .20), (1, .90, .56))[min(3, i)], 2.2 + 1.3 * i)
            self.F.append(V.lathe("flm", [(0, .02), (r * q * .8, .0), (r * q * 1.25, -.16 * h * q), (r * q, -.42 * h * q), (r * q * .45, -.75 * h * q), (0, -h * q)], m, self.E, n=36))

    def set(self, t, k=1.):
        for i, o in enumerate(self.F):
            s = k * (1 + .10 * math.sin(31 * t + 2 * i) + .06 * math.sin(53 * t + i))
            o.scale = (max(.001, k ** .4), max(.001, k ** .4), max(.001, s))
            o.hide_render = k < .02


class Rocket:
    """The launcher, 5.4 high at s = 1: two solid boosters, the long core, the upper stage in cream, a bulb of a nose. Parts: core, up (upper stage with the nose). Flames: fb (boosters), fc, fu."""

    def __init__(self, s=1.):
        E = self.E = K.empty("rkt", (0, 0, 0))
        E.scale = (s,) * 3
        cr, dk, rd, br = CREAM(), mat("s_rdk", (.040, .105, .060), .45, coat=.6), TOM(), O.BRASS()
        co = self.core = K.empty("rco", (0, 0, 0), E)
        V.lathe("rkt", [(0, .15), (.24, .15), (.25, .18), (.25, 2.9), (0, 2.9)], cr, co, n=70)
        for z in (.55, 1.55, 2.6):
            V.lathe("rkt", [(.250, z), (.256, z + .01), (.256, z + .15), (.250, z + .16)], dk, co, n=70)
        for s_ in (-1, 1):
            V.lathe("rkt", [(0, .02), (.19, .02), (.20, .05), (.20, 2.25), (.15, 2.45), (.02, 2.70), (0, 2.70)], mat("s_bst", (.72, .62, .40), .6, coat=.2), co, n=60).location = (s_ * .44, 0, 0)
            V.lathe("rkt", [(.202, 1.9), (.208, 1.91), (.208, 2.05), (.202, 2.06)], rd, co, n=60).location = (s_ * .44, 0, 0)
            V.lathe("noz", [(.08, .06), (.16, -.14), (.15, -.14), (.07, .06)], IRON(), co, n=40).location = (s_ * .44, 0, 0)
            V.lathe("noz", [(.05, .18), (.10, .02), (.09, .02), (.04, .18)], IRON(), co, n=40).location = (s_ * .11, 0, 0)
        up = self.up = K.empty("rup", (0, 0, 2.9), E)
        V.lathe("rkt", [(0, 0), (.24, 0), (.25, .03), (.25, .85), (0, .85)], dk, up, n=70)
        V.lathe("rkt", [(.250, .85), (.33, 1.0), (.335, 1.75), (.28, 2.10), (.15, 2.36), (.04, 2.48), (0, 2.49)], cr, up, n=80)
        V.lathe("rkt", [(.336, 1.10), (.342, 1.11), (.342, 1.26), (.336, 1.27)], rd, up, n=80)
        K.tube("rkt", [(.055 * math.cos(a), -.342, 1.52 + .055 * math.sin(a)) for a in np.linspace(.4, 2 * PI, 18)] + [(.10, -.336, 1.50)], .012, br, up)
        V.lathe("noz", [(.06, .02), (.13, -.20), (.12, -.20), (.05, .02)], IRON(), up, n=40)
        self.fb = [Flame(co, (s_ * .44, 0, -.10), .17, 2.2) for s_ in (-1, 1)]
        self.fc = Flame(co, (0, 0, .05), .16, 1.5)
        self.fu = Flame(up, (0, 0, -.16), .13, 1.7)

    def fire(self, t, b=0., c=0., u=0.):
        for f in self.fb:
            f.set(t, b)
        self.fc.set(t, c)
        self.fu.set(t, u)


class Smoke:
    """Round clouds: set(points n x 3, radii n)."""

    def __init__(self, n=70, col=(.80, .66, .44), seed=1, name="s_smk"):
        self.n = n
        m = mat(name, col, 1., bump=.6, bscale=3)
        self.O = [K.prim("ico_sphere", "smk", m, None, loc=(0, 0, -99), subdivisions=3, radius=1) for _ in range(n)]
        self.r = np.random.default_rng(seed).random((n, 5))
        for o, q in zip(self.O, self.r):
            o.rotation_euler = tuple(6 * q[:3])

    def set(self, P_, r):
        for o, p, a in zip(self.O, P_, np.broadcast_to(r, (self.n,))):
            o.location, o.scale = tuple(p), (max(.001, float(a)),) * 3
            o.hide_render = a < .004


# ---------------------------------------------------------------- the kitchen and the shop
def FOIL():
    return mat("s_foil", (.90, .87, .76), .30, metal=.80, bump=.8, bscale=13)


def roll(par=None, loc=(0, 0, 0), s=1., rot=(0, 0, 0)):
    """A roll of kitchen foil, .60 long along x."""
    E = K.empty("rol", loc, par)
    E.scale, E.rotation_euler = (s,) * 3, rot
    cyl(FOIL(), E, (0, 0, 0), .085, .58, (0, PI / 2, 0), 50, .004)
    cyl(mat("s_crd", (.46, .30, .14), .9), E, (0, 0, 0), .040, .62, (0, PI / 2, 0), 30, .004)
    return E


def carton(par=None, loc=(0, 0, 0), c=0, s=1.):
    """The paper box of a roll of foil, end to us or side."""
    E = K.empty("ctn", loc, par)
    E.scale = (s,) * 3
    m = (TOM(), mat("s_c1", (.090, .24, .11), .6), U.SAFF(), WALN(2))[c % 4]
    hb(m, E, (0, 0, 0), (.32, .10, .10), bevel=.008)
    hb(CREAM(), E, (0, -.102, 0), (.20, .003, .060), bevel=0)
    cyl(FOIL(), E, (.10, -.108, 0), .038, .010, (PI / 2, 0, 0), 30, .003)
    return E


def kitchen(k=1., y=2.9, look="ktc40", window=True, seed=2):
    """A warm kitchen: mustard tiles, a walnut shelf with jars, ladles on a rail, a small round window on the night."""
    P.air(look, k)
    U.planks(-3, y + .3, 5., 1)
    r = random.Random(seed)
    W_ = [mat("s_til%d" % i, c, .28, coat=.7) for i, c in enumerate(((.60, .40, .13), (.66, .46, .17), (.52, .33, .10)))]
    for i in range(-14, 15):
        for j in range(9):
            hb(r.choice(W_), None, (.34 * i + (.17 if j % 2 else 0), y, 1.05 + .24 * j), (.162, .02, .112), bevel=.010)
    hb(mat("s_wns", (.10, .20, .10), .6, coat=.3), None, (0, y, .45), (5, .025, .48), bevel=0)
    hb(WALN(1), None, (0, y - .16, 1.98), (2.6, .17, .025), bevel=.008)
    cs = ((.50, .12, .030), (.11, .22, .10), (.72, .46, .070), (.34, .16, .050), (.74, .62, .36))
    x = -2.4
    i = 0
    while x < 2.4:
        w = r.uniform(.07, .13)
        h = r.uniform(.18, .36)
        V.lathe("jar", [(0, 0), (w, 0), (w * 1.05, h * .5), (w * .85, h * .85), (w * .55, h * .9), (w * .6, h), (0, h)], mat("s_jr%d" % (i % 5), cs[i % 5], .3, coat=.8), None, n=44).location = (x, y - .17, 2.005)
        x += 2 * w + r.uniform(.05, .16)
        i += 1
    cyl(O.BRASS(), None, (0, y - .10, 1.72), .012, 3.2, (0, PI / 2, 0), 20)
    for i, x in enumerate((-1.4, -1.15, -.85, .95, 1.2, 1.45)):
        K.tube("ldl", [(x, y - .12, 1.72), (x, y - .12, 1.30)], .010, O.BRASS(), None)
        ball(O.BRASS(), None, (x, y - .13, 1.26), (.075, .035, .06))
    K.light("AREA", (-2.4, -1.8, 3.4), 170 * k, (1, .84, .58), 1.8, (0, 2.0, 1.1)).visible_glossy = False
    K.light("AREA", (2.7, -.6, 2.2), 80 * k, (.72, 1, .74), 1.8, (0, 2.0, 1.1)).visible_glossy = False


def bolt(n=10, col=(1, .84, .46), es=2.2, r=.008, name="s_blt"):
    """A crackling arc: set(a, b, seed, wild, on)."""
    m = glow(name, col, es)
    o = K.tube("blt", [(0, 0, 0)] * n, r, m, None, [.6] + [1] * (n - 2) + [.6])

    def f(a, b, seed=0, wild=.12, on=True):
        o.hide_render = not on
        if not on:
            return
        g = np.random.default_rng(int(seed) % 100000)
        d = Vector(b) - Vector(a)
        A.pts(o, [tuple(Vector(a) + d * (i / (n - 1)) + (Vector(g.uniform(-1, 1, 3)) * wild * d.length * math.sin(PI * i / (n - 1)))) for i in range(n)])
    return f


# ---------------------------------------------------------------- out there
def night(n=900, seed=61, k=1.1, look="nit40", s=1., tilt=(0, 0, 0)):
    """Stars all round; returns the twinkle function."""
    P.air(look, k)
    return O.stars(n, seed, 70., s)


def sunlight(d, k=3.4, col=(1, .82, .56)):
    return K.light("SUN", (0, 0, 0), k, col, .01, d)


def heap(r=3., y0=2., y1=6., x=3.5, seed=3, col=(.62, .38, .09), n=500, name="s_gr"):
    """A floor of small coloured grains."""
    g = np.random.default_rng(seed)
    d = W.Dots(n, col, .05, name)
    d.set(np.stack([g.uniform(-x, x, n), g.uniform(y0, y1, n), g.uniform(0, .04, n)], 1), g.uniform(.01, .03, n))
    return d


def signpost40(par=None, loc=(0, 0, 0), h=2.1):
    """A walnut post with two arms on turning collars, a brass knob: (root, left arm, right arm)."""
    E = K.empty("sgn", loc, par)
    V.lathe("sgn", [(0, 0), (.20, 0), (.21, .05), (.10, .10), (.055, .16), (.045, h), (.075, h + .02), (.075, h + .06), (.03, h + .09), (0, h + .10)], WALN(1), E, n=60)
    ball(GOLD(), E, (0, 0, h + .15), .07)
    AR_ = []
    for i, (z, s) in enumerate(((h - .28, -1), (h - .62, 1))):
        a = K.empty("arm", (0, 0, z), E)
        V.lathe("clr", [(.05, -.13), (.085, -.12), (.085, .12), (.05, .13)], O.BRASS(), a, n=50)
        n = 5
        v_ = [(.07, -.11), (.80, -.11), (.98, 0), (.80, .11), (.07, .11)]
        vs = [(s * x, y, z_) for y in (-.022, .022) for x, z_ in v_]
        fs = [tuple(range(n)) if s > 0 else tuple(range(n))[::-1], tuple(range(n, 2 * n))[::-1] if s > 0 else tuple(range(n, 2 * n))] + [(i_, (i_ + 1) % n, (i_ + 1) % n + n, i_ + n) for i_ in range(n)]
        K.mesh("brd", vs, fs, CREAM() if i == 0 else TOM(), a, smooth=False)
        AR_.append(a)
    return E, AR_[0], AR_[1]


# ---------------------------------------------------------------- the golden disc, the big ear
def disc(par=None, loc=(0, 0, 0), r=.30, rot=(0, 0, 0)):
    """A gold record in the x-y plane: grooves, a label, a hole. Returns its empty."""
    E = K.empty("dsk", loc, par)
    E.rotation_euler = rot
    m = mat("s_dsg", (.86, .54, .11), .20, metal=.85, coat=.6)
    p = [(0, -.004), (r, -.004), (r, .004)]
    n = 46
    for i in range(n):
        q = r * (.97 - .64 * i / n)
        p += [(q, .004 + .0014 * (i % 2))]
    p += [(r * .30, .003), (r * .29, .006), (r * .05, .006), (0, .0065)]
    V.lathe("dsk", p, m, E, n=150)
    V.lathe("dsk", [(r * .06, .0068), (r * .27, .0072), (r * .265, .0085), (r * .06, .0085)], TOM(), E, n=90)
    for i in range(5):
        hb(CREAM(), E, (r * .16 * math.cos(1.2566 * i), r * .16 * math.sin(1.2566 * i), .0088), (r * .045, r * .010, .0008), (0, 0, 1.2566 * i), 0)
    return E


def bigdish(loc=(0, 0, 0), s=1., look=(0, -.7, .7)):
    """A dish as wide as a football pitch on its turning tower, .5*2 wide per s: (root, tilting head)."""
    E = K.empty("bds", loc)
    E.scale = (s,) * 3
    st_, cr = mat("s_bst", (.50, .40, .24), .6, coat=.2), CREAM()
    cyl(mat("s_bbs", (.44, .33, .20), .9), E, (0, 0, .05), .36, .10, bevel=.01)
    for i in range(8):
        a = 2 * PI * i / 8
        b = a + 2 * PI / 8
        for r0, z0, r1, z1 in ((.32, .1, .20, .50),):
            K.tube("bdf", [(r0 * math.cos(a), r0 * math.sin(a), z0), (r1 * math.cos(b), r1 * math.sin(b), z1)], .010, st_, E)
            K.tube("bdf", [(r0 * math.cos(b), r0 * math.sin(b), z0), (r1 * math.cos(a), r1 * math.sin(a), z1)], .010, st_, E)
    ring(st_, E, (0, 0, .50), .20, .014)
    H_ = K.empty("bdh", (0, 0, .62), E)
    V.lathe("bdd", [(0, 0), (.20, .025), (.42, .10), (.62, .22), (.72, .305), (.725, .315), (.71, .315), (.60, .235), (.42, .12), (.20, .045), (0, .02)], cr, H_, n=170)
    for i in range(20):
        a = 2 * PI * i / 20
        K.tube("bdr", [(q * math.cos(a), q * math.sin(a), z) for q, z in ((.10, -.10), (.30, -.045), (.50, .115), (.70, .285))], .008, st_, H_)
    for q, z in ((.30, -.045), (.50, .115)):
        ring(st_, H_, (0, 0, z), q, .008)
    for i in range(4):
        a = PI / 4 + PI * i / 2
        K.tube("bdq", [(.46 * math.cos(a), .46 * math.sin(a), .14), (.03 * math.cos(a), .03 * math.sin(a), .52)], .009, TOM(), H_)
    ball(TOM(), H_, (0, 0, .53), (.06, .06, .035))
    V.lathe("bdc", [(0, .02), (.05, .04), (.035, .16), (0, .17)], O.BRASS(), H_, n=40)
    return E, H_


def ant(par=None, loc=(0, 0, 0), s=1.):
    """An ant with a face, looks to -y, 1 long: (root, head empty, eye pairs, six legs)."""
    E = K.empty("ant", loc, par)
    E.scale = (s,) * 3
    m = mat("s_ant", (.30, .090, .020), .28, coat=.9)
    ball(m, E, (0, .44, .36), (.20, .28, .19))
    ball(m, E, (0, .10, .34), (.11, .17, .11))
    H_ = K.empty("anh", (0, -.14, .42), E)
    ball(m, H_, (0, 0, 0), (.21, .19, .19))
    import sea5 as Z5
    ey = Z5.eyes(H_, .075, .10, -.135, .06)
    for sg in (-1, 1):
        K.tube("ann", [(sg * .07, -.04, .16), (sg * .14, -.10, .34), (sg * .22, -.24, .36)], .014, m, H_, [1, 1, .8])
        for i, y in enumerate((-.02, .10, .22)):
            K.tube("anl", [(sg * .08, y, .32), (sg * .28, y + .10 * (i - 1), .40), (sg * .38, y + .22 * (i - 1), .0)], .018, m, E, [1, 1, .6])
    return E, H_, ey


def fridge40(loc=(0, 0, 0), rot=0., s=1., side=1, shelves=True):
    """A hollow bottle green fridge, 1.4 high, cream inside. The door hangs on +x (side 1) or -x. Returns (E, door): open = side * angle about z."""
    E = K.empty("ofr", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    g, c = mat("o_frg", (.045, .30, .19), .16, coat=1.), mat("s_fin", (.72, .62, .40), .45, coat=.5)
    for p, h in (((0, .30, .72), (.38, .04, .68)), ((-.35, 0, .72), (.04, .30, .68)), ((.35, 0, .72), (.04, .30, .68)), ((0, 0, 1.38), (.39, .33, .05)), ((0, 0, .08), (.39, .33, .05))):
        hb(g, E, p, h, bevel=.03)
    hb(c, E, (0, .25, .73), (.31, .006, .60), bevel=0)
    for x in (-.306, .306):
        hb(c, E, (x, 0, .73), (.004, .26, .60), bevel=0)
    hb(c, E, (0, 0, .134), (.31, .26, .004), bevel=0)
    if shelves:
        for z_ in (.48, .86):
            for i in range(9):
                cyl(O.BRASS(), E, (-.28 + .07 * i, .0, z_), .006, .50, (PI / 2, 0, 0), 12)
            for y in (-.24, .24):
                cyl(O.BRASS(), E, (0, y, z_), .008, .61, (0, PI / 2, 0), 12)
    for x in (-.28, .28):
        cyl(IRON(), E, (x, -.2, .015), .03, .03)
    D = K.empty("ofd", (side * .38, -.30, 0), E)
    hb(g, D, (-side * .38, -.045, .73), (.38, .042, .66), bevel=.035)
    hb(c, D, (-side * .38, .000, .73), (.31, .010, .58), bevel=.01)
    K.tube("ofh", [(-side * .66, -.085, .62), (-side * .66, -.15, .68), (-side * .66, -.15, .92), (-side * .66, -.085, .98)], .018, O.BRASS(), D)
    return E, D
