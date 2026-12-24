"""FILM 43, scene 6: a hundred telephones.

Lines: 0 B Ziad! all the telephones of the library are ringing! | 1 Z this is a librarian in China... he lost the same pages! | 2 B and this one is from northern Europe! he weeps in a language I don't understand! | 3 Z and in North America... from end to end! | 4 B one thief on three continents?! and where is his bag?! | 5 Z some scientists say: three kilometres were lost or more! | 6 B as if someone had peeled the earth like an orange! | 7 Z but... how does a page of rock get lost? | 8 B I know whom to ask! come on, to the barber!"""
import math
import random

try:
    import aqua as AQ
    import bpy
    import bronze as Z
    import cola as CO
    import frost
    import godwit as P
    import grove as GR
    import kit as K
    import lost as O
    import marac as L
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import plug as Q
    import punch as R
    import taiga as A
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import cam, live
    from milpa import glow
    import strata as S0
    from strata import ROCK, SCHIST, Bill, Book, Cliff, Eyes, Heat, Ice, Paper, River, crumbs, dirham, hb, keylight, strata
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Live Science"), (3, 3, "Live Science"), (5, 5, "PNAS 2019")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_ring)), dict(t0=w(1) - .3, f=live(s_crane)), dict(t0=w(2) - .3, f=live(s_puffin)), dict(t0=w(3) - .3, f=live(s_skates)),
            dict(t0=w(4) - .3, f=live(s_bag)), dict(t0=w(5) - .3, f=live(s_three)), dict(t0=w(6) - .3, f=live(s_peel)), dict(t0=w(7) - .3, f=live(s_slab)),
            dict(t0=w(8) - .3, f=live(s_door))]


def _tcol(i):
    return K.pbr("s_tl%d" % (i % 5), ((.035, .20, .11), (.52, .27, .045), (.36, .060, .028), (.62, .54, .34), (.030, .19, .17))[i % 5], .16, coat=1., bump=.05)


def _phone(i=0, s=1., par=None, loc=(0, 0, 0)):
    """An old telephone with a cradle, a brass dial and a handset. Returns (body, handset)."""
    m = _tcol(i)
    E = K.empty("tel", loc, par)
    E.scale = (s,) * 3
    V.lathe("tel", [(0, 0), (.20, 0), (.205, .03), (.15, .10), (.09, .17), (.075, .20), (0, .20)], m, E, n=40, sy=.82)
    ring(O.BRASS(), E, (0, -.128, .085), .070, .012, (1.05, 0, 0))
    cyl(S0.CREAM(), E, (0, -.120, .083), .062, .010, (1.05, 0, 0))
    for j in range(9):
        a = 2 * PI * j / 11
        ball(S0.INK(), E, (.045 * math.cos(a), -.127 - .022 * math.sin(a) * .5, .090 + .040 * math.sin(a)), .0085)
    for q in (-1, 1):
        K.tube("tel", [(q * .06, 0, .19), (q * .11, 0, .22), (q * .115, 0, .27)], .014, O.BRASS(), E)
    Hd = K.empty("hds", (0, 0, .275), E)
    K.tube("hds", [(-.20, 0, .0), (-.13, 0, .045), (0, 0, .055), (.13, 0, .045), (.20, 0, 0)], .026, m, Hd)
    for q in (-1, 1):
        V.lathe("hds", [(0, .02), (.040, .015), (.058, -.02), (.060, -.045), (0, -.045)], m, Hd, n=26).location = (q * .195, 0, 0)
    return E, Hd


def _cord(i=0, n=44):
    return K.tube("crl", [(0, 0, 0)] * n, .008, _tcol(i), None)


def _coil(o, a, b, n=44, r=.030, sag=.2):
    a, b = Vector(a), Vector(b)
    A.pts(o, [tuple(a.lerp(b, j / (n - 1)) + Vector((r * math.cos(1.6 * j), r * math.sin(1.6 * j), -sag * math.sin(PI * j / (n - 1))))) for j in range(n)])


class Keeper:
    """A librarian who is a bird. kind: crane (tall, a red cap of feathers), puffin (small, round), owl (wide, tufts). put(t, loc, yaw, ...)."""

    def __init__(self, kind="crane", s=1.):
        E = self.E = K.empty("kep", (0, 0, 0))
        E.scale = (s,) * 3
        self.k = kind
        iv = K.pbr("s_kiv", (.70, .64, .48), .75, bump=.8, bscale=26, sss=.15)
        dk = K.pbr("s_kdk", (.035, .050, .045), .75, bump=.8, bscale=26)
        br = K.pbr("s_kbr", (.30, .165, .065), .8, bump=.9, bscale=26, col2=(.42, .27, .12), cscale=5)
        og = K.pbr("s_kog", (.66, .24, .035), .35, coat=.6)
        self.B = B = K.empty("keb", (0, 0, 0), E)
        if kind == "crane":
            hh, self.top = .52, 1.46
            ball(iv, B, (0, 0, .82), (.21, .27, .30))
            ball(dk, B, (0, .22, .72), (.15, .17, .22))
            K.tube("ken", [(0, -.06, 1.02), (0, -.13, 1.18), (0, -.10, 1.34), (0, -.06, 1.46)], .062, dk, B, [1.5, 1., .9, 1.])
            self.H = K.empty("keh", (0, -.06, 1.50), B)
            ball(iv, self.H, (0, 0, .03), (.115, .125, .115))
            ball(K.pbr("s_cap2", (.46, .045, .022), .8, bump=1., bscale=30), self.H, (0, .00, .125), (.080, .090, .040))
            K.prim("cone", "bek", K.pbr("s_kbk", (.24, .27, .16), .4), self.H, loc=(0, -.25, .0), rot=(PI / 2 + .12, 0, 0), radius1=.034, radius2=.004, depth=.30, vertices=20)
            leg, lx = dk, .09
            ey, ez = .105, .055
        elif kind == "puffin":
            hh = .16
            ball(dk, B, (0, 0, .46), (.27, .25, .36))
            ball(iv, B, (0, -.055, .42), (.225, .215, .31))
            self.H = K.empty("keh", (0, -.02, .86), B)
            ball(dk, self.H, (0, .02, .02), (.20, .195, .19))
            ball(iv, self.H, (0, -.05, .0), (.182, .160, .150))
            for j, (y, r_, m_) in enumerate(((-.20, .095, S0.INK()), (-.235, .088, K.pbr("s_kye", (.62, .40, .07), .4, coat=.5)), (-.275, .076, og), (-.32, .052, og))):
                ball(m_, self.H, (0, y, -.03), (.036 - .004 * j, .045, r_))
            leg, lx = og, .10
            ey, ez = .175, .070
        else:
            hh = .16
            ball(br, B, (0, 0, .48), (.32, .27, .38))
            ball(K.pbr("s_kbl", (.52, .38, .20), .8, bump=1., bscale=18, col2=(.20, .11, .05), cscale=9), B, (0, -.075, .44), (.25, .215, .30))
            self.H = K.empty("keh", (0, -.02, .92), B)
            ball(br, self.H, (0, 0, .02), (.27, .22, .21))
            for q in (-1, 1):
                ball(K.pbr("s_kbl", (.52, .38, .20), .8, bump=1., bscale=18), self.H, (q * .105, -.130, .03), (.125, .085, .130))
                K.prim("cone", "tuf", br, self.H, loc=(q * .19, 0, .23), rot=(0, q * .45, 0), radius1=.062, radius2=.004, depth=.20, vertices=20)
            K.prim("cone", "bek", og, self.H, loc=(0, -.235, -.03), rot=(PI - .5, 0, 0), radius1=.036, radius2=.004, depth=.11, vertices=20)
            leg, lx = og, .12
            ey, ez = .205, .035
        self.hh = hh
        self.L = []
        for q in (-1, 1):
            g = K.empty("kel", (q * lx, 0, hh), E)
            cyl(leg, g, (0, 0, -hh / 2 + .02), .018, hh)
            for a in (-.5, 0, .5):
                K.tube("kel", [(0, 0, -hh + .02), (.10 * math.sin(a), -.11 * math.cos(a), -hh + .015)], .015, leg, g)
            self.L.append((q, g))
        self.Y = S0.Eyes(self.H, (0, -ey, ez), (.62 if kind == "crane" else .78 if kind == "puffin" else 1.05), gap=.105, brow=S0.INK())
        for q in (-1, 1):
            ring(O.BRASS(), self.H, (q * (.068 if kind == "crane" else .083 if kind == "puffin" else .112), -ey - .050, ez), (.056 if kind == "crane" else .072 if kind == "puffin" else .100), .006, (PI / 2, 0, 0))
        self.W = []
        wx, wz = {"crane": (.20, .98), "puffin": (.25, .62), "owl": (.30, .68)}[kind]
        for q in (-1, 1):
            g = K.empty("kew", (q * wx, 0, wz), B)
            for j in range(4):
                ball((iv, br, dk, dk)[j] if kind == "crane" else dk if kind == "puffin" else br, g, (q * (.03 + .010 * j), .02 * j, -.12 - .075 * j), (.045, .10 - .012 * j, .13))
            self.W.append((q, g))
        hb(S0.TOM() if kind != "owl" else S0.SHADE(), B, (0, {"crane": -.205, "puffin": -.255, "owl": -.29}[kind], {"crane": 1.0, "puffin": .69, "owl": .70}[kind]), (.055, .012, .026), bevel=.010)

    def put(self, t, loc, yaw=0., look=(0, 0), wide=.8, blink=9., brow=.3, wings=(.3, .3), nod=0., turn=0., tilt=0., step=0., lean=0.):
        self.E.location, self.E.rotation_euler = loc, (0, 0, yaw)
        self.B.location.z = .012 * math.sin(2.2 * t) + .03 * abs(math.sin(step))
        self.B.rotation_euler = (lean, tilt * .4, 0)
        self.H.rotation_euler = (nod, tilt, turn)
        self.Y.put(look, wide, blink, brow)
        for (q, g), w in zip(self.W, wings):
            g.rotation_euler = (0, -q * w, 0)
        for q, g in self.L:
            g.rotation_euler = (.6 * math.sin(step) * q, 0, 0)


def s_ring(S, T):
    """Everywhere in the library telephones jump on the shelves, hand sets hop like frogs, brass bells tremble; Burghi has five of them in his arms and one on his head, and is wound up in their cords."""
    S0.library(1.1, shelves=False)
    PH = []
    r = random.Random(4)
    for j in range(3):
        for sx in (-1, 1):
            hb(S0.WAL(0), None, (sx * 2.75, 5.95, .72 + .78 * j), (1.75, .30, .025), (0, 0, -sx * .12), bevel=.01)
            for i in range(4):
                x = sx * (1.35 + .86 * i)
                PH.append((*_phone(r.randrange(5), 1.25, None, (x, 5.95 - .12 * (i - 1.5), .745 + .78 * j)), r.uniform(0, 6)))
    PD = [(*_phone(i, 1.15), i) for i in range(4)]
    for i, (x, y) in enumerate(((-1.75, 2.3), (1.75, 2.15), (-1.15, 3.7), (1.35, 3.7))):
        cyl(S0.WAL(1), None, (x, y, .24), .20, .48, n=30)
        PD[i][0].location = (x, y, .48)
    b, z = S0.burghi(), S0.ziad()
    HD = [_phone(i + 1, 1.)[1] for i in range(3)]
    for h in HD:
        h.parent.location = (0, 0, -9)
        h.parent = None
    CR = [_cord(i + 1) for i in range(3)]
    keylight(1.2, (0, 2.8, 1.1))

    def anim(t, lt, u):
        for E, h, p in PH + PD:
            on = (1.1 * lt + p * .7) % 1.6 < 1.0
            E.rotation_euler = (0, .035 * math.sin(60 * lt + p) * on, .15 * math.sin(p))
            h.location.z = .275 + (.055 + .05 * abs(math.sin(9 * lt + p))) * on
            h.rotation_euler = (0, .16 * math.sin(21 * lt + p) * on, 0)
        x = .15 + .22 * math.sin(1.6 * t)
        rt = .45 * math.sin(1.6 * t + .6)
        for i, h in enumerate(HD):
            a = (-.55, .55, 0)[i]
            h.location = (x + a, 2.35, (1.10, 1.02, 1.62)[i] + .03 * math.sin(17 * t + i))
            h.rotation_euler = ((PI / 2, 0, 0)[i] * 0 + .2 * math.sin(9 * t + i), (1.2, -1.2, 0)[i], .2)
            q = [Vector((-1.75, 2.3, .55)), Vector((1.75, 2.15, .55)), Vector((-1.15, 3.7, .55))][i]
            _coil(CR[i], h.location + Vector((0, 0, -.05)), q, sag=.25)
        z.location = (-1.0, 3.15, 0)
        zi(T, t, z, (.32, -.28, 1.45, .3, .3), (-.32, -.28, 1.45, -.3, .3), 1, yaw=.35 * math.sin(2 * t), brows=.8, blink=lt - .8)
        bu(T, t, lt, b, x, 2.65, rt, look=(math.sin(3 * t), .2), wide=1.3, brow=1., tilt=.08 * math.sin(4 * t), arms=(1.9, 1.8), blink=lt - 1.)
        dolly(u, (1.3, -1.05, 1.0), (-.45, -1.35, 1.75), (0, 3.4, 1.15), (0, 3.4, 1.2), 23, (.08, -.06))
        return {}
    return anim


def _torn(x=0., y=4.6, w=3., z0=0., z1=1.3, z2=2.0, z3=3.4, seed=3):
    """A shelf wall of rock with a dark place from which pages were torn."""
    strata([(x - w, y), (x + w, y)], z0, z1, 7, seed, .04, .05, mats=[SCHIST(0), SCHIST(2), SCHIST(1)], rough=.05)
    strata([(x - w, y), (x + w, y)], z2, z3, 9, seed + 1, .05, 0, rough=.05)
    hb(mat("s_voi", (.004, .006, .005), 1.), None, (x, y + .75, (z1 + z2) / 2), (w, .05, (z2 - z1) / 2 + .1), bevel=0)
    r = random.Random(seed)
    for i in range(46):
        a = x - w + 2 * w * i / 45
        K.mesh("tor", [(a - .05, y - .02, z1), (a + .05, y - .02, z1), (a + r.uniform(-.03, .03), y - .05, z1 + r.uniform(.06, .20))], [(0, 1, 2)], glow("s_torn", (.80, .66, .40), .55), None)


def s_crane(S, T):
    """China: a tower of a library among steep green mountains in morning haze; the librarian is a crane with a red cap; he holds the hand set with one wing, points with the other to the gap between his shelves, and folds his neck into a question mark."""
    P.air("day43", .95)
    S0.flags((12, 9), 3.4)
    _torn(0, 5.0, 2.2)
    gm = K.pbr("s_kar", (.055, .115, .050), .9, bump=1., bscale=5, col2=(.20, .22, .12), cscale=2.4)
    r = random.Random(12)
    for i in range(16):
        q = -1 if i % 2 else 1
        x, y, h, w = q * r.uniform(5.5, 24), r.uniform(12, 32), r.uniform(6, 15), r.uniform(1.6, 3.2)
        V.lathe("kar", [(0, h), (.35 * w, .97 * h), (.7 * w, .82 * h), (.9 * w, .45 * h), (1.1 * w, .12 * h), (1.6 * w, -3)], gm, None, n=26).location = (x, y, -2)
    for i in range(22):
        ball(frost.PUFF(.10), None, (r.uniform(-20, 20), r.uniform(10, 22), r.uniform(-1, 1.4)), (r.uniform(2, 4), 1.4, r.uniform(.5, .9)))
    for x in (-2.35, 2.35):
        cyl(K.pbr("s_lac", (.32, .050, .022), .25, coat=1.), None, (x, 4.7, 1.8), .13, 3.6)
        S0.lamp(x * .82, 3.6, 2.45, 26, .9, 3.)
    k = Keeper("crane", 1.12)
    E, h = _phone(3, 1.3, None, (.95, 2.9, .62))
    cyl(S0.WAL(1), None, (.95, 2.9, .31), .30, .62)
    C = _cord(3)
    keylight(1.2, (0, 2.8, 1.2))

    def anim(t, lt, u):
        p = ease(seg(u, .28, .42))
        s = ease(seg(u, .66, .80))
        k.put(t, (-.10, 2.95, 0), lerp(.25, -.30, p) + .2 * s, look=(lerp(.6, -.7, p) + .7 * s, .15), wide=1., blink=lt - 1., brow=1., wings=(lerp(.4, 1.9, p), 1.5), nod=.25 * s, turn=lerp(.2, -.5, p) + .5 * s, tilt=.25 * s)
        bpy.context.view_layer.update()
        w = k.H.matrix_world @ Vector((.16, -.02, .0))
        h.parent = None
        h.location, h.rotation_euler, h.scale = w, (0, 1.35, .3), (1.05,) * 3
        _coil(C, w + Vector((0, 0, -.2)), (.95, 2.9, .85), sag=.35)
        dolly(u, (-1.6, -.5, 1.15), (.75, -.75, 1.65), (.05, 3.6, 1.35), (.0, 3.6, 1.35), 24, (-.06, .05))
        return {}
    return anim


def s_puffin(S, T):
    """The north: a stone library on a cliff in the rain, green curtains of light over the sea; a small fat puffin weeps into the hand set; the tears have made a lake on the floor in which his books float; at the other end Burghi's ear gets a jet of water."""
    P.air("sea43", .75)
    S0.flags((12, 9), 3.4, col=((.10, .115, .085), (.16, .17, .12)))
    _torn(-.4, 5.0, 1.7, z1=.9, z2=1.6, z3=2.9, seed=8)
    wt = K.pbr("s_tea2", (.045, .12, .085), .04, coat=1., bump=.15, bscale=4)
    PO = K.mesh("tpl", [(1.7 * math.cos(a) * q * (1 + .15 * math.sin(3 * a)), .95 * math.sin(a) * q, .02 * (1 - q)) for q in np.linspace(0, 1, 8) for a in np.linspace(0, 2 * PI, 50)], OK.grid(50, 8), wt, None)
    PO.location = (-.35, 2.8, .015)
    BO = [S0.bookclosed(None, (0, 0, 0), .30, (0, 0, i)) for i in range(3)]
    k = Keeper("puffin", 1.35)
    dr = K.pbr("s_drp", (.55, .75, .60), .05, coat=1.)
    TR = [(ball(dr, None, (0, 0, -9), .02), i / 16, (-1) ** i) for i in range(16)]
    E, h = _phone(0, 1.1)
    E.location = (0, 0, -9)
    h.parent = None
    b = S0.burghi()
    hb(S0.ROCK(1), None, (1.05, 3.2, 1.6), (.05, 1.3, 2.4), bevel=.02)                        # the wall between two places
    hb(O.BRASS(), None, (1.05, 1.88, 1.6), (.065, .02, 2.4), bevel=.004)
    S0.lamp(-.4, 3.2, 2.2, 28, .9, 3.)
    S0.lamp(2.0, 3.2, 2.2, 28, .9, 3.)
    hb(S0.WAL(0), None, (2.6, 5.0, 1.6), (1.5, .05, 2.4), bevel=0)
    S0.stonebooks(1.2, 3.6, 4.85, .9, 5, .5)
    S0.stonebooks(1.2, 3.6, 4.85, 1.6, 6, .5)
    h2 = _phone(0, 1.1)[1]
    h2.parent.location = (0, 0, -9)
    h2.parent = None
    keylight(1.1, (0, 2.8, 1.2))

    def anim(t, lt, u):
        sb = abs(math.sin(3.1 * lt))
        k.put(t, (-.40, 2.9, .0), .25, look=(.2, .5), wide=.55, blink=lt - .9, brow=1.2, wings=(.6 + .5 * sb, 1.3), nod=-.25 - .12 * sb, turn=.1, tilt=.12 * math.sin(2 * t))
        bpy.context.view_layer.update()
        h.location, h.rotation_euler, h.scale = k.H.matrix_world @ Vector((.25, -.05, -.02)), (0, 1.35, .4), (1.05,) * 3
        for o, p, q in TR:
            f = (p + 1.5 * lt) % 1
            a = k.H.matrix_world @ Vector((q * .15, -.24, .08))
            o.location = a + Vector((q * .30 * f, -.18 * f, .35 * f - 1.7 * f * f))
            o.location.z = max(.02, o.location.z)
            o.scale = (.018, .018, .026)
        g = lerp(.55, 1., u)
        PO.scale = (g, g, 1)
        for i, o in enumerate(BO):
            o.location = (-1.25 + .75 * i, 2.35 + .12 * (i % 2), .02 + .015 * math.sin(2 * t + i))
            o.rotation_euler = (.05 * math.sin(2 * t + i), .06 * math.sin(1.7 * t + i), i + .2 * math.sin(.6 * t))
        bu(T, t, lt, b, 1.90, 2.75, -.30, look=(-.5, .2), wide=1.1, brow=.9, tilt=-.10 - .05 * sb, arms=(2.0, 1.2), blink=lt - 1.)
        h2.location, h2.rotation_euler, h2.scale = (1.52, 2.50, 1.22), (0, -1.35, .2), (.95,) * 3
        dolly(u, (-1.1, -1.05, 1.15), (.95, -1.25, 1.45), (.0, 3.2, .95), (.55, 3.2, 1.0), 23, (-.05, .05))
        return {}
    return anim


def s_skates(S, T):
    """North America: one library shelf without an end; and all along it, at the same height, the same dark gap; an owl on roller skates rushes along it, a torch in the wing, faster and faster, and the gap does not stop."""
    P.air("lib43", 1.)
    S0.flags((13, 90), 40, col=((.20, .115, .055), (.28, .17, .085)))
    y = [(2.3, a) for a in np.arange(-4, 86, 3.)]
    strata(y, 0, 1.05, 6, 3, .04, .05, side=-1, mats=[SCHIST(0), SCHIST(2), SCHIST(1)], rough=.05, step=.6)
    strata(y, 1.75, 5., 12, 4, .05, 0, side=-1, rough=.05, step=.6)
    hb(mat("s_voi", (.004, .006, .005), 1.), None, (3.05, 40, 1.4), (.05, 45, .5), bevel=0)
    r = random.Random(3)
    v, f = [], []
    for i in range(500):
        a = -3 + .17 * i
        q = len(v)
        v += [(2.27, a - .08, 1.05), (2.27, a + .08, 1.05), (2.22, a + r.uniform(-.04, .04), 1.05 + r.uniform(.05, .22))]
        f.append((q, q + 1, q + 2))
    K.mesh("tor", v, f, glow("s_torn", (.80, .66, .40), .55), None)
    for i in range(22):
        S0.lamp(-.6, 1.5 + 4 * i, 3.1, 60 if i < 8 else 0, 1.1, 3.)
        cyl(S0.WAL(0), None, (-2.9, 1.5 + 4 * i, 2.5), .16, 5.)
    for i in range(42):
        S0.stonebooks(-.9, .9, 0, .5 + .85 * (i % 3), i, .6, .16, _side(-3.6, 2. + 2. * (i // 3)))
    k = Keeper("owl", 1.25)
    WH = [(cyl(K.pbr("s_yel", (.62, .36, .045), .4, coat=1.), g, (0, .05 - .11 * j, -k.hh - .02), .035, .05, (0, PI / 2, 0))) for _, g in k.L for j in range(2)]
    SP = K.light("SPOT", (0, 0, 0), 260, (1, .80, .45), .05, (0, 0, -1), angle=36, blend=.6)
    SP.visible_glossy = False
    keylight(1.0, (0, 3.5, 1.2))

    def anim(t, lt, u):
        yy = 12.5 - 9.6 * u ** .8
        st = 5.5 * lt
        k.put(t, (.75 + .16 * math.sin(st), yy, .075), -.05 + .15 * math.sin(st), look=(.8 * math.sin(2 * t), .1), wide=1.3, blink=lt - 1., brow=1., wings=(1.3 + .4 * math.sin(st), 1.5), turn=.35, tilt=.06 * math.sin(st), step=st, lean=-.12)
        for o in WH:
            o.rotation_euler = (9 * t, PI / 2, 0)
        SP.location = (1.0, yy + .2, 1.3)
        SP.rotation_euler = (Vector((2.6, yy - 1.2, 1.4)) - SP.location).to_track_quat("-Z", "Y").to_euler()
        dolly(u, (-1.5, -.6 , 1.25), (-.95, -.6, 1.75), (.8, 4.4, 1.2), (.9, 8, 1.25), 22, (-.05, .05))
        return {}
    return anim


def _side(x, y):
    E = K.empty("sid", (x, y, 0))
    E.rotation_euler = (0, 0, -PI / 2)
    return E


def _globe(R_=1., par=None, loc=(0, 0, 0)):
    """A globe of rock: sea dark green, lands of golden rock."""
    E = K.empty("glb", loc, par)
    ball(K.pbr("s_sea", (.020, .10, .080), .18, coat=1., bump=.2, bscale=6), E, (0, 0, 0), R_ * .985)
    n, k = 120, 60
    v, land = [], []
    B_ = [(-1.75, .85, .55, .42), (-1.45, .55, .35, .30), (-1.05, -.25, .36, .55), (.25, .15, .45, .60), (.35, .95, .50, .30), (1.35, .85, .85, .45), (1.75, .45, .42, .30), (2.35, -.42, .36, .24), (.95, 1.10, .7, .25), (-.70, 1.25, .28, .18)]
    for j in range(k):
        la = -PI / 2 + PI * j / (k - 1)
        for i in range(n):
            lo = -PI + 2 * PI * i / n
            h = max(1 - ((lo - a) / c) ** 2 - ((la - b) / d) ** 2 for a, b, c, d in B_) + .22 * math.sin(5 * lo + 3 * la) * math.sin(6 * la + 1)
            q = R_ * (1.0 + .030 * max(0, min(1, 3.5 * h)) - .035 * (h <= 0))
            v.append((q * math.cos(la) * math.sin(lo), -q * math.cos(la) * math.cos(lo), q * math.sin(la)))
    F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k - 1) for i in range(n)]
    K.mesh("glb", v, F, ROCK(3), E)
    return E


def _on(lo, la, R_):
    return Vector((R_ * math.cos(la) * math.sin(lo), -R_ * math.cos(la) * math.cos(lo), R_ * math.sin(la)))


def s_bag(S, T):
    """The big globe of the reading room: in three lands glows a hole; Burghi pulls a yellow thread from pin to pin, then measures the thief: he drags in a suitcase as big as a house, looks inside: too small; it shuts and swallows him."""
    S0.library(1.0)
    G_ = _globe(.78, None, (-.42, 3.1, 1.22))
    ring(O.BRASS(), None, (-.42, 3.1, 1.22), .92, .022, (PI / 2, 0, .3))
    cyl(S0.WAL(0), None, (-.42, 3.1, .15), .34, .30, n=40)
    PN = []
    for lo, la in ((-1.70, .80), (.20, .98), (1.55, .70)):
        p = _on(lo, la, .80)
        n_ = p.normalized()
        for a in range(3):
            o = ball(glow("s_hol", (1, .50, .11), 3.), G_, tuple(p + n_ * .012), (.075 - .015 * a, .05, .02))
            o.rotation_euler = n_.to_track_quat("Z", "Y").to_euler()
        pi_ = K.tube("pin", [tuple(p), tuple(p * 1.16)], .008, O.BRASS(), G_)
        del pi_
        ball(S0.TOM(), G_, tuple(p * 1.18), .032)
        PN.append(p * 1.14)
    TH = K.tube("thr", [(0, 0, 0)] * 40, .009, K.pbr("s_yel", (.62, .36, .045), .4), G_)
    pts = []
    for a, c in ((PN[0], PN[1]), (PN[1], PN[2])):
        for j in range(20):
            q = a.lerp(c, j / 19)
            pts.append(tuple(q.normalized() * .92))
    A.pts(TH, pts)
    SC = K.empty("sut", (0, 0, 0))
    lm = K.pbr("s_lea", (.26, .115, .040), .45, bump=.6, bscale=20, coat=.4)
    hb(lm, SC, (0, 0, .42), (.55, .34, .36), bevel=.05)
    LD = K.empty("sul", (0, .34, .78), SC)
    hb(lm, LD, (0, -.34, .10), (.56, .35, .10), bevel=.05)
    for x in (-.36, .36):
        hb(O.BRASS(), LD, (x, -.70, .05), (.05, .015, .08), bevel=.008)
        hb(S0.LEATHER(), SC, (x, -.35, .42), (.035, .008, .36), bevel=.004)
    K.tube("sul", [(-.14, -.70, .10), (-.13, -.78, .12), (.13, -.78, .12), (.14, -.70, .10)], .018, S0.LEATHER(), LD)
    b = S0.burghi()
    keylight(1.3, (0, 2.7, 1.2))

    def anim(t, lt, u):
        G_.rotation_euler = (.28, 0, .85 * math.sin(.9 * t) * .8 - .1)
        TH.data.bevel_factor_end = seg(u, .05, .45)
        x = lerp(2.6, .95, ease(seg(u, .15, .50)))
        op = seg(u, .50, .60) * (1 - seg(u, .86, .89))
        SC.location = (x, 2.35, .02 * abs(math.sin(9 * lt)) * (u < .5))
        SC.rotation_euler = (0, 0, -.25)
        LD.rotation_euler = (-1.9 * op, 0, 0)
        inn = ease(seg(u, .62, .76))
        bu(T, t, lt, b, x + .04, lerp(3.15, 2.45, inn), lerp(0, .0, inn), z=lerp(.0, .42, inn) - .75 * seg(u, .84, .89) + .05 * math.sin(9 * lt) * (u < .5), look=(-.5 + .5 * inn, -.6 * inn + .1), wide=1., brow=lerp(-.4, .9, inn), tilt=.05, arms=(1.4, 1.4), blink=lt - 1.)
        dolly(u, (-1.45, -.45, 1.60), (.55, -.55, 1.55), (-.1, 3., 1.10), (.30, 2.9, 1.05), 24, (-.06, .05))
        return {}
    return anim


def s_three(S, T):
    """How thick were the pages? A column of layers is pulled out of the ground like a drawer: higher and higher; beside it four of the highest towers of the world stand on each other's heads, and only then are they as high; clouds go round it like a scarf."""
    P.air("day43", 1.2)
    r = random.Random(5)
    K.mesh("gnd", [(x, y, .12 * math.sin(.7 * x) * math.cos(.5 * y) - .1) for y in np.linspace(-4, 60, 40) for x in np.linspace(-34, 34, 50)], OK.grid(50, 40), K.pbr("s_dun", (.62, .39, .145), .95, bump=.5, bscale=20, col2=(.72, .50, .21), cscale=.7), None)
    CO_ = K.empty("col", (0, 0, 0))
    z = 0
    n = 26
    for i in range(n):
        h = r.uniform(.15, .32)
        hb(ROCK(r.randrange(8)), CO_, (0, 0, z + h / 2), (1.15 * r.uniform(.97, 1.03), .9, h / 2), bevel=.03)
        z += h
    top = z
    hb(mat("s_voi", (.004, .006, .005), 1.), None, (1.35, 9.0, .02), (1.30, 1.05, .03), bevel=.02)
    tw = K.pbr("s_tow", (.34, .40, .30), .2, metal=.4, bump=.1, coat=.6)
    TW = []
    hT = top / 4
    for j in range(4):
        E = K.empty("tow", (0, 0, 0))
        for i, (w, a, c) in enumerate(((.42, 0, .30), (.33, .30, .55), (.24, .55, .75), (.13, .75, .88), (.03, .88, 1.))):
            hb(tw, E, (0, 0, hT * (a + c) / 2), (w * .62, w * .62, hT * (c - a) / 2), (0, 0, .4 * i), bevel=.01)
        for i in range(12):
            ring(GOLD(), E, (0, 0, hT * (.04 + .055 * i)), .33 - .014 * i, .006)
        TW.append(E)
    CL = [(ball(frost.PUFF(.45), None, (0, 0, 0), (r.uniform(.4, .8), .35, .22)), 2 * PI * i / 12, r.uniform(3.6, 4.6)) for i in range(12)]
    z_ = S0.ziad()
    keylight(1.3, (0, 3, 1.1))

    def anim(t, lt, u):
        CO_.location = (1.35, 9.0, lerp(-top + .2, 0, ease(seg(u, .02, .50))))
        for j, E in enumerate(TW):
            f = seg(u, .46 + .09 * j, .56 + .09 * j)
            E.location = (-1.3, 9.0, hT * j + 5.0 * (1 - ease(f)) + (0 if f > 0 else 40))
            E.rotation_euler = (0, .10 * (1 - f), .3 * j)
        for o, a, h in CL:
            g = a + .35 * t
            o.location = (1.35 + 2.0 * math.cos(g), 9 + 1.7 * math.sin(g), h)
        z_.location = (-.62, 2.9, 0)
        zi(T, t, z_, (.36, -.26, 1.60 - .3 * (1 - u), .4, .5), (-.24, -.28, 1.05, -.1, .1), 1, yaw=.5, pitch=-.25 * u, brows=.8, blink=lt - .8)
        dolly(u, (-1.2, -.25, .85), (.55, -.65, .75), (.1, 7, 1.7), (.05, 7, 2.35), 21, (-.05, .05))
        return {}
    return anim


def s_peel(S, T):
    """Two enormous claws turn the earth over a plate: its skin comes off in one long spiral, layered at the edge; underneath the bare dark rock steams; Burghi, tiny, holds the end of the peel."""
    P.air("lib43", .7)
    rr = random.Random(4)
    for _ in range(140):
        ball(glow("s_str", (1, .86, .56), 3.), None, (rr.uniform(-34, 34), 60, rr.uniform(-22, 40)), rr.uniform(.05, .14))
    G_ = _globe(1.0, None, (0, 4.2, 1.55))
    CR = ball(K.pbr("s_cru", (.10, .062, .042), .75, bump=1., bscale=4, col2=(.22, .10, .045), cscale=2.), None, (0, 4.2, 1.55), .955)
    del CR
    n, k = 260, 9
    N_t = 5.0
    M0 = [ROCK(3), ROCK(0), ROCK(5)]
    PE = [K.mesh("pel", np.zeros((n * k, 3)), OK.grid(k, n), M0[j], None) for j in range(3)]
    for o in PE:
        o.modifiers.new("s", "SOLIDIFY").thickness = .022
    b = S0.burghi()
    pl = cyl(K.pbr("s_plt", (.62, .56, .40), .15, coat=1.), None, (0, 4.2, .05), 1.7, .05, n=80)
    del pl
    ring(GOLD(), None, (0, 4.2, .08), 1.62, .02)
    keylight(1.4, (0, 3.6, 1.6))
    f_ = np.linspace(0, 1, n)

    def strip(sh, cut):
        """The skin as one band; the part below `cut` still sits on the ball, the rest hangs in a spiral."""
        w = np.linspace(-.5, .5, k)
        la0 = PI / 2 * .97 - PI * .97 * f_
        th = 2 * PI * N_t * f_
        dl = PI * .97 / N_t / 2 * .96
        P0 = []
        on = f_ >= cut
        c = min(n - 1, int(cut * (n - 1)))
        lc, tc = la0[c], th[c]
        for a in w:
            la = np.clip(la0 + a * 2 * dl, -PI / 2, PI / 2)
            R_ = 1.032 + sh
            x, y, z = R_ * np.cos(la) * np.sin(th - tc), -R_ * np.cos(la) * np.cos(th - tc), R_ * np.sin(la)
            d = np.maximum(0, (cut - f_)) * 2 * PI * N_t
            r2 = .52 + .10 * np.sin(.5 * d)
            q = 1 - np.exp(-1.2 * d)
            bx = (math.cos(lc) * 1.05 + .42) * q + 0 * d
            hx = .35 + bx + r2 * np.cos(d) * np.minimum(1, d)
            hy = -math.cos(lc) * 1.05 * (1 - q) - .35 * q + r2 * np.sin(d) * np.minimum(1, d)
            hz = R_ * math.sin(lc) - .115 * d + a * 2 * dl * .9
            bl = np.exp(-(d / .8) ** 2)
            xx = np.where(on, x, bl * x + (1 - bl) * (hx + sh * np.cos(d)))
            yy = np.where(on, y, bl * y + (1 - bl) * (hy + sh * np.sin(d)))
            zz = np.where(on, z, bl * z + (1 - bl) * np.maximum(hz, -1.42 + .02 * d))
            P0.append(np.stack([xx, yy + 4.2, zz + 1.55], -1))
        return np.stack(P0, 1).reshape(-1, 3)

    def anim(t, lt, u):
        c = lerp(.04, .72, ease(u))
        for j, o in enumerate(PE):
            A.put(o, strip(-.024 * j, c))
        G_.scale = (.0001,) * 3
        b.scale = (.55,) * 3
        bu(T, t, lt, b, 1.55, 3.0, -.5, z=.08, look=(-.6, .7), wide=1.3, brow=1., tilt=.08 * math.sin(3 * t), arms=(2.0, 1.8), blink=lt - 1.)
        dolly(u, (-1.7, -.6, 2.3), (.85, -.55, 1.7), (.1, 4.2, 1.35), (.35, 4.2, 1.20), 25, (-.08, .07))
        return {}
    return anim


def s_slab(S, T):
    """Ziad lays a page on the desk: it is a slab of rock and the desk groans; Burghi tries to tear it, to bend it, to turn it, hangs upside down from its corner; not a crumb comes off."""
    S0.library(1.1)
    hb(S0.WAL(0), None, (0, 2.6, .70), (1.35, .60, .05), bevel=.02)
    for x in (-1.1, 1.1):
        for y in (2.2, 3.0):
            cyl(S0.WAL(0), None, (x, y, .33), .055, .66)
    SL = K.empty("slb", (0, 0, 0))
    for i in range(3):
        hb(ROCK((1, 3, 1)[i]), SL, (0, 0, .03 + .05 * i), (.62, .42, .026), bevel=.012)
    b, z = S0.burghi(), S0.ziad()
    PF = [ball(frost.PUFF(.18), None, (0, 0, -9), .1) for _ in range(10)]
    keylight(1.25, (0, 2.6, 1.1))

    def anim(t, lt, u):
        f = seg(u, .04, .13)
        dz = .02 * math.exp(-10 * max(0, u - .13)) * math.sin(90 * u)
        SL.location = (.10, 2.45, lerp(1.25, .75, f * f) + dz)
        SL.rotation_euler = (0, 0, .06)
        for i, o in enumerate(PF):
            g = seg(u, .13, .34)
            a = 2 * PI * i / 10
            o.location = (.10 + (.6 + .5 * g) * math.cos(a), 2.45 + (.4 + .3 * g) * math.sin(a), .80 + .10 * g) if 0 < g < 1 else (0, 0, -9)
            o.scale = (.12 * math.sin(PI * g) + .001,) * 3
        z.location = (-1.25, 3.0, 0)
        zi(T, t, z, (.34, -.36, lerp(1.35, 1.05, f), .2, .2), (-.20, -.36, lerp(1.35, 1.05, f) - .1, -.1, .2), 1, yaw=.45, pitch=.12, brows=.7, blink=lt - .8)
        pl = math.sin(12 * lt)
        up = ease(seg(u, .55, .72))
        bu(T, t, lt, b, .80 + .02 * pl, lerp(3.15, 2.95, up), lerp(-.35, -.2, up), z=lerp(.05, .55, up), look=(-.5, -.6), wide=lerp(.6, 1.2, up), brow=lerp(-1., .8, up), tilt=.10 * pl * (1 - up) + .35 * up, arms=(1.6 + .1 * pl, 1.6 + .1 * pl), blink=lt - 1.)
        dolly(u, (1.35, -.35, 1.75), (-.45, -.40, 1.35), (.0, 2.8, 1.0), (.10, 2.8, 1.05), 26, (.06, -.06))
        return {}
    return anim


def s_door(S, T):
    """Behind the last shelf there is a door that Ziad has never seen; next to it turns a barber's pole, gold and green and ivory; Burghi pulls Ziad by the scarf; the door springs open and a warm wind full of sand and pebbles blows out."""
    S0.library(.8, shelves=False)
    dm = K.pbr("s_dor", (.035, .16, .090), .3, coat=.8, bump=.3)
    hb(glow("s_dlt", (1, .74, .36), 1.6), None, (.95, 5.05, 1.05), (.55, .02, 1.05), bevel=0)
    for x in (.32, 1.58):
        hb(S0.WAL(0), None, (x, 4.95, 1.10), (.07, .12, 1.12), bevel=.02)
    hb(S0.WAL(0), None, (.95, 4.95, 2.22), (.76, .13, .09), bevel=.02)
    DR = K.empty("dor", (.40, 4.92, 0))
    hb(dm, DR, (.55, 0, 1.05), (.54, .035, 1.03), bevel=.02)
    for zz in (.55, 1.5):
        hb(O.BRASS(), DR, (.55, -.04, zz), (.38, .008, .33), bevel=.006)
        hb(dm, DR, (.55, -.045, zz), (.365, .010, .315), bevel=.006)
    ball(O.BRASS(), DR, (1.0, -.08, 1.02), .045)
    PX, PY = 1.98, 4.55
    n = 140
    POL = []
    for j, m_ in enumerate((GOLD(), K.pbr("s_grc", (.035, .20, .11), .3, coat=1.), S0.CREAM())):
        POL.append(K.mesh("pol", np.zeros((n * 2, 3)), OK.grid(2, n), m_, None))
    for zz in (.92, 2.05):
        V.lathe("poc", [(0, .10), (.10, .06), (.15, 0), (.15, -.05), (0, -.05)], O.BRASS(), None, n=40).location = (PX, PY, zz)
    b, z = S0.burghi(), S0.ziad()
    rr = random.Random(5)
    PB = [(ball(ROCK(i), None, (0, 0, -9), rr.uniform(.010, .034)), rr.random(), rr.uniform(-.4, .4), rr.uniform(.2, 2.), rr.uniform(-1, 1)) for i in range(80)]
    L_ = K.light("AREA", (.95, 4.8, 1.2), 1, (1, .72, .36), .9, (.4, 1.5, .9))
    L_.visible_glossy = False
    keylight(1.0, (0, 2.8, 1.1))

    def anim(t, lt, u):
        op = ease(seg(u, .52, .64))
        DR.rotation_euler = (0, 0, -1.75 * op)
        L_.data.energy = 130 * op + .01
        zz = np.linspace(.92, 2.05, n)
        for j, o in enumerate(POL):
            a = 9 * zz + 2 * PI * j / 3 + 4 * t
            # a ribbon of a third of the round, wound up
            A.put(o, np.stack([np.stack([PX + .095 * np.cos(a + q), PY + .095 * np.sin(a + q), zz], -1) for q in (-1.06, 1.06)], 1).reshape(-1, 3))
        for o, p, x, h, c in PB:
            g = (p + .9 * lt) % 1
            o.location = (.95 + x - 1.4 * g + .5 * c * g, 4.7 - 3.6 * g, h * (1 - .5 * g) + .2 * math.sin(6 * g + p)) if op > .3 else (0, 0, -9)
        s = seg(u, .04, .50)
        x, y = lerp(-1.4, .55, ease(s)), lerp(2.6, 3.7, ease(s))
        z.location = (x - .75, y - .35 + .1 * op, 0)
        zi(T, t, z, (.44, -.32, 1.20, .4, .2), (-.42, -.10, 1.15, -.4, .1), 1, yaw=.55, brows=.8, lean=.10 * (1 - op), tilt=-.06, blink=lt - .8)
        bu(T, t, lt, b, x, y, lerp(.9, .35, op), look=(.4, .1), wide=1.1, brow=.8, tilt=.16 * (1 - op), arms=(1.3, 1.9), blink=lt - 1.)
        dolly(u, (-1.3, -.55, 1.35), (.15, -.35, 1.55), (-.2, 3.6, 1.05), (.65, 4.4, 1.15), 25, (-.06, .05))
        return {}
    return anim
