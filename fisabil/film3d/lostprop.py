"""The kit of film 51 «الديناصور الذي ضاع مرتين!»: Spinosaurus at the counter of a lost property office; he is only a drawing, and every bone that is found redraws him.

Look: an office of dark honey wood with endless shelves; ink and parchment for the past; copper dunes; petrol-green rivers. The customer: paper with ink outline, big sad eyes.
"""
import math
import random

try:
    import bpy
    import bronze as Z
    import godwit as P
    import kit as K
    import lost as O
    import numpy as np
    import oklo as OK
    import rogue as U
    import strata as S0
    import taiga as A
    import taxi as T0
    import villa as V
    from iceship import Tash
    from milky import BRAS, IVOR, OLIV, STEEL
    from milpa import glow
    from post import CREAM, INK, LEATHER, hb
    from rogue import ball, cyl, folk, ring
    from strata import Eyes, _dye
    from taxi import MUST, PETR
    A.SKY.update({
        "offi51": ((.085, .068, .040), [(0, (.045, .032, .014)), (.4, (.30, .20, .085)), (1, (.075, .070, .040))], (-3, -4, 7), 2.0, (1, .84, .56)),
        "rain51": ((.060, .070, .056), [(0, (.030, .050, .040)), (.35, (.16, .26, .19)), (1, (.030, .070, .060))], (-4, -3, 6), 1.5, (1, .86, .60)),
        "sand51": ((.105, .078, .042), [(0, (.20, .10, .035)), (.27, (.98, .62, .22)), (.45, (.46, .46, .28)), (1, (.045, .22, .20))], (-5, -4, 5), 2.8, (1, .82, .52)),
        "rive51": ((.075, .092, .055), [(0, (.06, .10, .05)), (.27, (.80, .74, .32)), (.5, (.26, .44, .24)), (1, (.030, .20, .16))], (4, -4, 6), 2.6, (1, .88, .60)),
        "inkp51": ((.135, .110, .066), [(0, (.20, .14, .065)), (.3, (.86, .64, .34)), (1, (.40, .30, .15))], (-4, -4, 7), 2.6, (1, .88, .62)),
        "nite51": ((.030, .038, .034), [(0, (.030, .024, .014)), (.4, (.060, .068, .042)), (1, (.008, .022, .022))], (-3, -4, 7), 1.4, (1, .84, .56)),
        "dusk51": ((.070, .052, .032), [(0, (.12, .055, .020)), (.27, (.80, .32, .070)), (.5, (.24, .19, .090)), (1, (.018, .070, .065))], (5, -4, 5), 2.3, (1, .76, .44)),
        "wate51": ((.030, .058, .046), [(0, (.010, .032, .024)), (.4, (.022, .11, .080)), (1, (.10, .30, .20))], (1, -3, 8), 1.7, (.90, 1, .74))})
except ImportError:                                                 # finish.py reads scene files outside Blender
    pass
PI = math.pi


# ---------------------------------------------------------------- stuff
def PAPR():
    """The paper the customer is made of."""
    return K.pbr("b_pap", (.80, .67, .43), .88, bump=.35, bscale=26, col2=(.70, .56, .33), cscale=1.4)


def DUNE():
    return K.pbr("b_dun", (.62, .33, .105), .95, bump=.8, bscale=12, col2=(.50, .24, .070), cscale=1.2)


def PURP(n=0):
    """The stone of the hill: plum-brown sandstone with yellow veins."""
    return K.pbr("b_prp%d" % (n % 2), ((.20, .085, .095), (.25, .115, .105))[n % 2], .92, bump=1.2, bscale=9, col2=((.60, .40, .10), (.16, .070, .080))[n % 2], cscale=(2.6, 5.)[n % 2])


def BONE():
    return K.pbr("b_bon", (.66, .50, .26), .55, coat=.25, bump=.5, bscale=15, col2=(.46, .32, .14), cscale=3.)


def SKIN():
    return K.pbr("b_skn", (.115, .24, .115), .45, coat=.35, bump=.9, bscale=16, col2=(.20, .30, .085), cscale=2.4)


def BELL():
    return K.pbr("b_bly", (.62, .46, .20), .55, coat=.2, bump=.6, bscale=18)


def SAIL():
    return K.pbr("b_sai", (.58, .17, .035), .5, coat=.25, bump=.5, bscale=10, col2=(.70, .38, .075), cscale=1.6)


def dunes(z=0., seed=1, y=(.8, 26), x=(-15, 15), amp=.16, m=None):
    """Sand with ripples; returns h(x, y)."""
    n, k = 150, 100
    X, Y = np.meshgrid(np.linspace(*x, n), np.linspace(*y, k))

    def h(a, b):
        f = np.clip((b - 3.) / 9, .12, 1.6)
        return z + amp * f * (np.sin(.55 * a + .35 * b + seed) + .6 * np.sin(1.1 * a - .5 * b + 2 * seed)) + .010 * np.sin(9 * b + 2.2 * np.sin(1.3 * a) + seed)
    K.mesh("dun", np.stack([X, Y, h(X, Y)], -1).reshape(-1, 3), OK.grid(n, k), m or DUNE(), None)
    return h


# ---------------------------------------------------------------- the customer
class Spino:
    """The customer, side view, nose to +x, hips at (0, 0). real: a painted animal, not paper.
    head "croc" | "box" (the wrong head of 1936) | "none"; crest: the sword of the brother; legs "short" | "long"; tail "thin" | "oar"; m, sail: other colours.
    put(t, loc, rot, s, tilt = body angle (0 level, 1. kangaroo), hd = (x, z, angle) of the head, seen from the shoulder; jaw 0..1; look, wide, blink, brow; tail = how far it swings, tz = how high it is held;
    step = phase of the walk or None; hands = two points (x, z) from the shoulder; hop; roll)."""

    def __init__(self, head="croc", legs="short", tail="oar", crest=False, real=False, par=None, sail=None, m=None):
        self.real, self.leg = real, legs
        self.E = E = K.empty("spn", (0, 0, 0), par)
        self.parts = []
        sk = m or (SKIN() if real else PAPR())
        self.sk, self.inkm = sk, INK()
        self.flat = 1. if real else .10
        # body with sail in one joint
        self.B = B = K.empty("spB", (0, 0, 0), E)
        n = 11
        q = np.linspace(0, 1, n)
        body = [(1.12 * a - .02, 0, .10 * math.sin(PI * a)) for a in q]
        r = [.70, 1.0, 1.18, 1.26, 1.28, 1.24, 1.14, 1.0, .84, .70, .58]
        self._tub(body, .235, r, B)
        if real:
            o = K.tube("spb", [(a, -.02, c - .085) for a, _, c in body], .20, BELL(), B, [q_ * .92 for q_ in r])
            o.scale.y = 1.02
        k, j = 40, 9
        a, v = np.meshgrid(np.linspace(-.06, 1.06, k), np.linspace(0, 1, j))
        top = .92 * np.clip(np.sin(PI * np.clip((a + .06) / 1.12, 0, 1)), 0, 1) ** .62 * (1 + .05 * np.sin(6 * a))
        X, Z_ = 1.12 * a - .02 + .10 * v * (a - .5), .12 + .10 * np.sin(PI * np.clip(a, 0, 1)) + v * top
        sm = sail or (SAIL() if real else K.pbr("b_psl", (.72, .56, .32), .88, bump=.35, bscale=26))
        K.mesh("sps", np.stack([X, 0 * X + .012, Z_], -1).reshape(-1, 3), OK.grid(k, j), sm, B)
        K.tube("spe", [(X[-1, i], .012, Z_[-1, i]) for i in range(0, k, 2)] + [(X[-1, -1], .012, Z_[-1, -1])], .014 if not real else .022, INK() if not real else sk, B)
        for i in range(10):
            g = .04 + .92 * i / 9
            c = int(round((g + .06) / 1.12 * (k - 1)))
            for d in ((-1, 1) if real else (-1,)):
                K.tube("spr", [(X[p, c], .012 + d * .016, Z_[p, c]) for p in (0, j // 2, j - 1)], .009 if not real else .015, INK() if not real else sk, B, [1.3, 1, .5])
        # the neck and the tail are drawn anew in every picture
        self.N = self._tub([(0, 0, .1 * i) for i in range(8)], .150, [1.05, .95, .86, .80, .76, .74, .74, .76], E, layer=.004)
        self.nt = 15
        self.T = self._tub([(0, 0, .1 * i) for i in range(self.nt)], .185, [1.0 - .93 * (i / (self.nt - 1)) ** .85 for i in range(self.nt)], E, layer=.006)
        self.tail = tail
        if tail == "oar":
            self.F = K.mesh("spf", np.zeros((self.nt * 3, 3)), OK.grid(self.nt, 3), sm, E)
            self.Fe = [K.tube("spf", [(0, 0, .1 * i) for i in range(self.nt)], .011 if not real else .016, INK() if not real else sk, E) for _ in range(2)]
            self.Fr = [K.tube("spf", [(0, 0, 0), (0, 0, .1)], .007, INK() if not real else sk, E) for _ in range(9)]
        # legs, arms
        L = (.60 if legs == "short" else 1.05)
        self.L = L
        self.G = []
        for d in (1, -1):
            o = self._tub([(0, 0, .1 * i) for i in range(5)], .125, [1.35, 1.15, .72, .55, .5], E, layer=-.010 if d < 0 else .020, shade=d > 0)
            toe = [self._tub([(0, 0, 0), (.08, 0, 0), (.17, 0, 0)], .036, [1.1, 1, .45], E, layer=-.012 if d < 0 else .018, shade=d > 0) for _ in range(2)]
            self.G.append((d, o, toe))
        self.H_ = []
        for d in (1, -1):
            o = self._tub([(0, 0, .1 * i) for i in range(3)], .070, [1.2, .85, .7], E, layer=-.016 if d < 0 else .024, shade=d > 0)
            fg = [K.tube("spc", [(0, 0, 0), (.05, 0, -.03), (.10, 0, -.10)], .016, INK(), E, [1.2, .9, .2]) for _ in range(3)]
            self.H_.append((d, o, fg))
        # the head
        self.H = H = K.empty("spH", (0, 0, 0), E)
        self.J = J = K.empty("spJ", (.02, 0, -.06), H)
        th = K.pbr("b_tth", (.86, .74, .48), .3, coat=.6)
        if head == "croc":
            self._tub([(-.10, 0, .02), (.06, 0, .035), (.26, 0, .015), (.50, 0, .0), (.72, 0, -.02), (.86, 0, -.015), (.93, 0, -.05)], .115, [1.05, 1.18, .80, .52, .44, .56, .30], H, layer=-.006)
            self._tub([(-.06, 0, -.02), (.14, 0, -.045), (.40, 0, -.03), (.64, 0, -.02), (.80, 0, -.02), (.88, 0, .0)], .075, [1.1, 1.0, .72, .60, .72, .4], J, layer=.002)
            for i in range(11):
                x = .24 + .062 * i
                ln = .060 + .030 * math.sin(1.7 * i) ** 2 + (.02 if i > 7 else 0)
                for d in ((-1, 1) if real else (-1,)):
                    y = d * .040 if real else -.018
                    K.prim("cone", "tth", th, H, loc=(x, y, -.062), rot=(PI, 0, 0), radius1=.016, radius2=.002, depth=ln, vertices=10)
                    K.prim("cone", "tth", th, J, loc=(x + .01, y, .035), radius1=.014, radius2=.002, depth=.8 * ln, vertices=10)
            if not crest:
                self._tub([(.10, 0, .13), (.20, 0, .165), (.30, 0, .09)], .030, [.7, 1.1, .4], H, layer=-.002)
            ball(INK(), H, (.36, -.060 if real else -.020, .055), (.022, .008, .012))
        elif head == "box":
            self._tub([(-.12, 0, .06), (.05, 0, .10), (.25, 0, .09), (.44, 0, .05), (.56, 0, .0)], .20, [1.0, 1.2, 1.15, .95, .55], H, layer=-.006)
            self._tub([(-.08, 0, -.08), (.15, 0, -.13), (.38, 0, -.10), (.52, 0, -.06)], .095, [1.1, 1.05, .95, .5], J, layer=.002)
            for i in range(6):
                x = .16 + .066 * i
                K.prim("cone", "tth", th, H, loc=(x, -.02, -.12), rot=(PI, 0, 0), radius1=.022, radius2=.002, depth=.095, vertices=10)
            for g in ((-.02, .30), (.10, .33)):
                self._tub([(g[0], 0, g[1] - .04), (g[0] + .02, 0, g[1])], .035, [1, .6], H, layer=-.002)
        if crest:
            c = sail or K.pbr("b_crs", (.72, .20, .030), .4, coat=.5, col2=(.80, .46, .080), cscale=2.)
            w = np.linspace(0, 1, 22)
            mid = np.stack([.10 + .10 * w - .42 * w ** 2.2, .13 + .62 * w - .12 * w ** 3], -1)
            wd = .105 * (1 - w) ** .55 + .004
            n2 = np.stack([np.gradient(mid[:, 1]), -np.gradient(mid[:, 0])], -1)
            n2 /= np.linalg.norm(n2, axis=1)[:, None]
            aa, bb = mid + n2 * wd[:, None], mid - n2 * wd[:, None]
            for y, rev in ((-.022, 1), (.022, 0)):
                K.mesh("crs", np.concatenate([np.stack([aa[:, 0], 0 * w + y, aa[:, 1]], -1), np.stack([bb[:, 0], 0 * w + y, bb[:, 1]], -1)]), OK.grid(22, 2), c, H)
            K.tube("crs", [(*aa[i], 0) and (aa[i][0], 0, aa[i][1]) for i in range(0, 22, 3)] + [(mid[-1][0], 0, mid[-1][1])] + [(bb[i][0], 0, bb[i][1]) for i in range(21, -1, -3)], .026 if real else .013, c if real else INK(), H)
        self.eh = head
        self.ey = Eyes(H, (.055, -.135 if real else -.050, .165 if head != "box" else .25), 1.15, .092, lid=sk if real else None)
        self.ey.E.rotation_euler = (0, 0, .25)
        self.head = head
        if head == "none":
            H.scale = (.001,) * 3

    def _tub(self, pts, r, tp, par, layer=0., shade=False):
        """A limb: a tube, pressed flat with an ink copy behind it when he is of paper. Returns the objects that move together."""
        m = self.sk
        if shade and not self.real:
            m = K.pbr("b_pa2", (.62, .49, .28), .88, bump=.35, bscale=26)
        o = K.tube("spt", pts, r, m, par, tp)
        out = [o]
        o["ly"] = layer
        if not self.real:
            o.scale.y, o.location.y = self.flat, layer
            k = K.tube("spk", pts, r + .013, self.inkm, par, [(t * r + .013) / (r + .013) for t in tp])
            k.scale.y, k.location.y = .02, layer + .020
            out.append(k)
        return out

    @staticmethod
    def _set(os, pts):
        for o in os:
            A.pts(o, pts)

    def put(self, t, loc=(0, 0, 0), rot=0., s=1., tilt=0., hd=(.55, .42, 0.), jaw=0., look=(0, 0), wide=1., blink=9., brow=0., tail=.10, tz=.0, step=None, hands=((.30, -.42), (.38, -.36)), hop=0., roll=0., foot=(0., 0.)):
        R = self.real
        hz = self.L * (1 - .10 * abs(tilt)) + hop + (.03 * abs(math.sin(step)) if step is not None else .008 * math.sin(1.6 * t))
        # facing left he is mirrored, not turned: his painted side always looks at us
        fl = math.cos(rot) < 0
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (0, roll, rot - PI if fl else rot), (-s if fl else s, s, s)
        look = (-look[0], look[1]) if fl else look
        self.B.location, self.B.rotation_euler = (0, 0, hz), (0, -tilt, 0)
        c, si = math.cos(tilt), math.sin(tilt)
        sh = Vector_((1.08 * c - .02 * si, 0, hz + 1.08 * si + .02 * c))
        H = sh + Vector_((hd[0], 0, hd[1] + .012 * math.sin(1.3 * t)))
        self.H.location, self.H.rotation_euler = H, (0, -hd[2], 0)
        self.J.rotation_euler = (0, .55 * jaw, 0)
        b0, b3 = sh - Vector_((.12 * c, 0, .12 * si - .02)), H + Vector_((-.10 * math.cos(hd[2]), 0, -.10 * math.sin(hd[2])))
        d = (H - sh).length
        b1, b2 = b0 + Vector_((.55 * d * c, 0, .55 * d * si)), b3 - Vector_((.42 * d * math.cos(hd[2]), 0, .42 * d * math.sin(hd[2]) + .10 * d))
        self._set(self.N, [_bez(b0, b1, b2, b3, i / 7) for i in range(8)])
        # the tail
        ln = 1.75
        p, a = Vector_((.06 * c, 0, hz + .06 * si)), PI + tilt * .75 - .10 + tz * 0
        P_, D = [], []
        for i in range(self.nt):
            q = i / (self.nt - 1)
            P_.append(p.copy())
            w = a + (.20 - .30 * tz) * q * (1 - 1.2 * q) * 2.4 + tail * 1.7 * q * math.sin(2.6 * t - 4.2 * q)
            e = Vector_((math.cos(w), 0, math.sin(w)))
            if R:
                e = Vector_((math.cos(w) * math.cos(1.0 * tail * math.sin(2.6 * t - 4 * q)), .9 * tail * math.sin(2.6 * t - 4 * q), math.sin(w)))
            D.append(e)
            p = p + e * (ln / (self.nt - 1))
            lo = .06
            if self.leg == "long" and tilt > .5 and p.z < lo:
                p.z = lo
        self._set(self.T, P_)
        if self.tail == "oar":
            g = []
            for sg in (1, 0, -1):
                for i in range(self.nt):
                    q = i / (self.nt - 1)
                    u = Vector_((-D[i].z, 0, D[i].x))
                    if u.z < 0:
                        u = -u
                    hh = (.13 + .27 * math.sin(PI * min(1, q * 1.02)) ** .8) * (1 - .15 * q) * (.92 if sg > 0 else .66)
                    v = P_[i] + u * hh * sg
                    g.append((v.x, v.y + .014, v.z))
            A.put(self.F, np.array(g))
            n = self.nt
            A.pts(self.Fe[0], g[:n])
            A.pts(self.Fe[1], g[2 * n:])
            for j, o in enumerate(self.Fr):
                i = 2 + j
                A.pts(o, [(g[i][0], g[i][1] - .016, g[i][2]), (g[2 * n + i][0], g[2 * n + i][1] - .016, g[2 * n + i][2])])
        # the legs
        for i, (d, o, toe) in enumerate(self.G):
            y = -d * .20 * R
            ph = (step or 0) + PI * i
            fx = .02 + foot[i] + (.24 * self.L / .6 * math.cos(ph) if step is not None else (.10 if d > 0 else -.06))
            fz = .035 + hop + (.10 * max(0, math.sin(ph)) if step is not None else 0)
            hp, an = Vector_((.02, y, hz - .02)), Vector_((fx - .06, y, fz + .07))
            L = (hp - an).length
            kn = (hp + an) / 2 + Vector_((.34 * self.L * max(.3, 1.35 - L / self.L), 0, .06))
            ak = (kn + an * 2) / 3 + Vector_((-.10 * self.L, 0, .02))
            self._set(o, [hp, (hp + kn) / 2 + Vector_((.05, 0, .03)), kn, ak, an])
            for j, f in enumerate(toe):
                self._set(f, [an, an + Vector_((.09, (j - .5) * .10 * R, -.045)), Vector_((an.x + .20 + .03 * j, y + (j - .5) * .16 * R, fz - .004 + .045 * j * (not R)))])
        for i, (d, o, fg) in enumerate(self.H_):
            y = -d * .17 * R
            q = Vector_((sh.x - .10 * c, y, sh.z - .08))
            e = q + Vector_((hands[i][0], 0, hands[i][1]))
            m = (q + e) / 2 + Vector_((-.10, 0, -.10))
            self._set(o, [q, m, e])
            for f in o:
                f.location.y = (f["ly"] if "ly" in f else 0.) if not R else 0
            w = math.atan2(hands[i][1], hands[i][0])
            for j, f in enumerate(fg):
                v = w + .5 * (j - 1)
                A.pts(f, [(e.x, y - .03, e.z), (e.x + .06 * math.cos(v), y - .03, e.z + .06 * math.sin(v)), (e.x + .10 * math.cos(v - .7), y - .03, e.z + .10 * math.sin(v - .7))])
        self.ey.put(look, wide, blink, brow)
        return H


try:
    from mathutils import Vector as Vector_
except ImportError:
    pass


def _bez(a, b, c, d, u):
    v = 1 - u
    return a * v ** 3 + b * 3 * v * v * u + c * 3 * v * u * u + d * u ** 3


# ---------------------------------------------------------------- the bones
class Bones:
    """His skeleton, nose to +x, hips at (0, 0), the size of Spino (short legs). Groups: spine, ribs, sail, legs, arms, neck, skull, tail. put(t, show={group: 0..1}, off=how far lost bones float away)."""

    def __init__(self, par=None, s=1., m=None):
        self.E = E = K.empty("bns", (0, 0, 0), par)
        E.scale = (s,) * 3
        m = m or BONE()
        self.g = g = {k: [] for k in ("spine", "ribs", "sail", "legs", "arms", "neck", "skull", "tail")}
        hz = .60

        def add(k, o, c):
            g[k].append((o, Vector_(o.location), Vector_(c), len(g[k])))

        def bn(k, p, r, tp=None):
            c = Vector_(p[len(p) // 2])
            o = K.tube("bn", [tuple(Vector_(v) - c) for v in p], r, m, E, tp)
            o.location = c
            add(k, o, c)
        back = [(1.10 * i / 13, 0, hz + .12 + .10 * math.sin(PI * i / 13)) for i in range(14)]
        for i, p in enumerate(back):
            add("spine", ball(m, E, p, (.050, .055, .050)), p)
            h = .88 * math.sin(PI * (i + .6) / 14.2) ** .62
            bn("sail", [(p[0], 0, p[2] + .03), (p[0], 0, p[2] + .5 * h), (p[0] + .10 * (i / 13 - .5), 0, p[2] + h)], .021, [1.3, 1, .8])
            if 3 <= i <= 12:
                for d in (-1, 1):
                    bn("ribs", [(p[0], d * .03, p[2]), (p[0] - .05, d * .24, p[2] - .16), (p[0] - .06, d * .20, p[2] - .38), (p[0] + .02, d * .06, p[2] - .50 + .010 * abs(i - 8))], .017, [1.2, 1, .9, .5])
        for i in range(24):
            q = i / 23
            p = (-.07 - 1.68 * q, 0, hz + .11 - .16 * q)
            add("tail", ball(m, E, p, (.036, .046 - .034 * q, .046 - .032 * q)), p)
            h = .30 * math.sin(PI * min(1, .12 + q)) ** .8
            for sg in (1, -.7):
                bn("tail", [(p[0], 0, p[2] + .02 * sg), (p[0] - .03, 0, p[2] + sg * .5 * h), (p[0] - .07, 0, p[2] + sg * h)], .012, [1.2, 1, .5])
        for d in (-1, 1):
            bn("legs", [(.02, d * .14, hz + .04), (.14, d * .20, hz - .10), (.20, d * .20, hz - .24)], .040, [1.3, .85, 1.2])
            bn("legs", [(.20, d * .20, hz - .24), (.08, d * .20, .24), (-.04, d * .20, .12)], .032, [1.2, .8, 1.1])
            for j in range(3):
                bn("legs", [(-.04, d * .20, .12), (.08, d * (.15 + .05 * j), .05), (.20, d * (.12 + .08 * j), .02)], .017, [1.2, .9, .5])
            bn("arms", [(1.02, d * .16, hz + .02), (.98, d * .20, hz - .14), (1.10, d * .20, hz - .26)], .026, [1.2, .8, 1.1])
            for j in range(3):
                bn("arms", [(1.10, d * .20, hz - .26), (1.18, d * (.16 + .05 * j), hz - .30), (1.22, d * (.15 + .06 * j), hz - .38)], .013, [1.2, .9, .3])
            ball(m, E, (0, 0, -9), .01)
        nk = [_bez(Vector_(back[-1]), Vector_((1.45, 0, hz + .12)), Vector_((1.30, 0, hz + .52)), Vector_((1.55, 0, hz + .52)), i / 8) for i in range(1, 9)]
        for p in nk:
            add("neck", ball(m, E, tuple(p), (.044, .050, .044)), p)
        x0, z0 = 1.62, hz + .54
        bn("skull", [(x0 - .10, 0, z0), (x0 + .08, 0, z0 + .03), (x0 + .30, 0, z0 + .01), (x0 + .62, 0, z0 - .02), (x0 + .88, 0, z0 - .05)], .095, [.9, 1.1, .70, .45, .42])
        bn("skull", [(x0 - .06, 0, z0 - .12), (x0 + .2, 0, z0 - .15), (x0 + .55, 0, z0 - .13), (x0 + .82, 0, z0 - .12)], .045, [1.2, 1, .8, 1.0])
        for d in (-1, 1):
            o = ball(INK(), E, (x0 + .06, d * .085, z0 + .04), (.040, .025, .038))
            add("skull", o, o.location)
        for i in range(12):
            o = K.prim("cone", "btt", K.pbr("a_tth", (.62, .36, .10), .22, coat=.8, bump=.2, bscale=20, col2=(.30, .15, .04), cscale=4), E, loc=(x0 + .20 + .058 * i, -.03, z0 - .075), rot=(PI, 0, 0), radius1=.014, radius2=.002, depth=.075, vertices=10)
            add("skull", o, o.location)

    def put(self, t, show=None, off=.0, loc=(0, 0, 0), rot=0., s=1., src=None):
        """show: group -> 0..1; bones that are not there yet come flying from src (in his own frame) or rise from below."""
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (0, 0, rot), (s,) * 3
        for k, L in self.g.items():
            v = (show or {}).get(k, 0.)
            n = len(L)
            for o, p, c, i in L:
                q = max(0., min(1., v * (1 + .6) - .6 * i / max(1, n - 1)))
                q = q * q * (3 - 2 * q)
                a = Vector_(src) if src is not None else p + Vector_((0, 0, -.9))
                w = p.lerp(a, 1 - q) + Vector_((0, 0, .55 * math.sin(PI * q))) * (src is not None)
                o.location = w if q > .001 else (0, 0, -30)
                if off:
                    o.location = o.location + Vector_((.12 * math.sin(3 * i + t), .05 * math.sin(5 * i), .10 * math.sin(2.1 * i + 1.3 * t))) * off
                o.rotation_euler = (0, 5 * (1 - q) * (1 if i % 2 else -1), 0) if q < 1 else (0, 0, 0)


# ---------------------------------------------------------------- the office
def shelves(y=8., x0=-6., x1=6., rows=(.55, 1.25, 1.95, 2.65, 3.35), seed=1, back=True, par=None):
    """Shelves full of what people lose: umbrellas, hats, boots, keys, clocks, trumpets, one moon, socks, a tuba, a parrot's cage."""
    r = random.Random(seed)
    E = K.empty("shv", (0, 0, 0), par)
    if back:
        hb(K.pbr("b_wal", (.13, .080, .032), .85, bump=.3, bscale=6), E, (0, y + .30, 2.6), (9, .05, 2.9), bevel=0)
    for z in rows:
        hb(O.WOOD(1), E, ((x0 + x1) / 2, y, z), ((x1 - x0) / 2, .24, .025), bevel=.006)
    for i in range(int((x1 - x0) / 2.4) + 1):
        hb(O.WOOD(0), E, (x0 + 2.4 * i, y + .02, (rows[-1] + .55) / 2), (.035, .24, (rows[-1] + .55) / 2), bevel=.006)
    cs = (S0.TOM(), PETR(), MUST(), OLIV(), LEATHER(), IVOR(), K.pbr("b_cop", (.42, .16, .050), .4, metal=.6))
    for z in rows:
        x = x0 + .25
        while x < x1 - .2:
            k, m, m2 = r.randrange(9), r.choice(cs), r.choice(cs)
            f = K.empty("itm", (x, y - .05, z + .025), E)
            f.rotation_euler = (0, 0, r.uniform(-.5, .5))
            w = .34
            if k == 0:                                               # an umbrella, folded
                K.prim("cone", "umb", m, f, loc=(0, 0, .26), rot=(PI, 0, 0), radius1=.075, radius2=.012, depth=.42, vertices=16)
                K.tube("umb", [(0, 0, .46), (0, 0, .54), (.04, 0, .58), (.08, 0, .54)], .012, O.WOOD(2), f)
                w = .22
            elif k == 1:                                             # a hat
                V.lathe("hat", [(.19, .0), (.19, .012), (.115, .02), (.105, .14), (0, .15)], m, f, n=36)
                V.lathe("hat", [(.118, .02), (.112, .055)], m2, f, n=36)
                w = .44
            elif k == 2:                                             # one boot
                K.tube("boo", [(0, 0, .30), (0, 0, .10), (.03, 0, .05), (.14, 0, .045)], .060, m, f, [1.1, .9, 1., .8])
                w = .32
            elif k == 3:                                             # a clock
                cyl(m, f, (0, 0, .15), .14, .08, (PI / 2, 0, 0), n=40)
                cyl(IVOR(), f, (0, -.045, .15), .115, .01, (PI / 2, 0, 0), n=40)
                hb(INK(), f, (.02, -.055, .18), (.008, .003, .045), (0, .5, 0), bevel=0)
                hb(INK(), f, (-.03, -.055, .15), (.035, .003, .007), bevel=0)
                w = .38
            elif k == 4:                                             # a box with a label
                h = r.uniform(.10, .19)
                hb(LEATHER(), f, (0, 0, h), (.16, .13, h), bevel=.012)
                hb(IVOR(), f, (0, -.134, h), (.07, .004, .045), bevel=0)
                w = .42
            elif k == 5:                                             # a bunch of keys on a hook
                hb(O.WOOD(2), f, (0, 0, .20), (.10, .02, .16), bevel=.01)
                for j in range(3):
                    ring(BRAS(), f, (-.05 + .05 * j, -.04, .24), .022, .006, (PI / 2, 0, 0))
                    hb(BRAS(), f, (-.05 + .05 * j, -.04, .16), (.006, .004, .055), bevel=0)
                w = .30
            elif k == 6:                                             # a trumpet
                K.tube("trm", [(-.16, 0, .12), (.02, 0, .12), (.12, 0, .13), (.18, 0, .13)], .018, BRAS(), f, [1, 1, 1.8, 4.2])
                K.tube("trm", [(-.10, 0, .12), (-.12, 0, .05), (.0, 0, .04), (.06, 0, .08), (.0, 0, .12)], .012, BRAS(), f)
                w = .44
            elif k == 7:                                             # a ball
                o = ball(m, f, (0, 0, .11), .11)
                ring(m2, o, (0, 0, 0), 1.0, .08, (.5, .3, 0))
                w = .30
            else:                                                    # a sock that hangs down
                K.tube("sck", [(0, -.20, .02), (0, -.26, -.02), (0, -.265, -.22), (.05, -.265, -.32), (.11, -.265, -.33)], .038, m, f, [1, 1, .95, 1, .8])
                w = .24
            x += w * r.uniform(1.0, 1.25)
    return E


def counter(y=5.4, w=2.3, h=.78, x=0., bell=True):
    """The counter with a brass edge; returns the empty on its top."""
    hb(O.WOOD(1), None, (x, y, h / 2), (w, .32, h / 2), bevel=.02)
    n = int(w * 2.4)
    for i in range(n):
        hb(O.WOOD(0), None, (x - w + (i + .5) * 2 * w / n, y - .33, h / 2), (w / n - .05, .012, h / 2 - .10), bevel=.012)
    hb(O.WOOD(2), None, (x, y - .02, h + .02), (w + .08, .42, .028), bevel=.012)
    hb(BRAS(), None, (x, y - .445, h + .02), (w + .08, .010, .022), bevel=.004)
    E = K.empty("cnt", (x, y, h + .05))
    if bell:
        dbell(E, (w - .45, -.18, 0))
    return E


def dbell(par=None, loc=(0, 0, 0), s=1.):
    """A counter bell. Returns its knob."""
    E = K.empty("dbl", loc, par)
    E.scale = (s,) * 3
    cyl(INK(), E, (0, 0, .012), .10, .024, n=40)
    V.lathe("dbl", [(.095, .03), (.090, .07), (.055, .11), (0, .118)], BRAS(), E, n=50)
    return ball(BRAS(), E, (0, 0, .135), .016)


class Report:
    """The report form, .8 x 1.1, front to -y: lines that fill with ink (k), a little drawing of the customer, a stamp (st)."""

    def __init__(self, par=None, s=1.):
        self.E = E = K.empty("rep", (0, 0, 0), par)
        E.scale = (s,) * 3
        hb(IVOR(), E, (0, 0, 0), (.40, .007, .55), bevel=.004)
        hb(PETR(), E, (0, -.010, .45), (.34, .002, .040), bevel=0)
        self.L = []
        for i in range(8):
            z = .32 - .085 * i
            hb(K.pbr("b_grl", (.50, .42, .26), .9), E, (0, -.009, z - .022), (.33, .001, .003), bevel=0)
            w = .10 + .05 * ((i * 5) % 4)
            hb(INK(), E, (-.26, -.009, z), (.05, .001, .011), bevel=0)
            self.L.append((hb(S0.TOM() if i % 3 == 1 else INK(), E, (0, -.010, z), (w, .001, .010), bevel=0), w, z, i))
        self.S = K.empty("rst", (.16, -.014, -.40), E)
        self.S.rotation_euler = (0, -.25, 0)
        ring(S0.TOM(), self.S, (0, 0, 0), .105, .012, (PI / 2, 0, 0))
        hb(S0.TOM(), self.S, (0, 0, 0), (.075, .003, .016), bevel=0)
        for q in (-1, 1):
            hb(S0.TOM(), self.S, (0, 0, q * .045), (.045, .003, .010), bevel=0)

    def put(self, loc=(0, 0, 0), rot=(0, 0, 0), k=1., st=0.):
        self.E.location, self.E.rotation_euler = loc, rot
        for o, w, z, i in self.L:
            q = max(.001, min(1, 8 * k - i))
            o.scale.x = w * q
            o.location.x = -.18 + w * q
        self.S.scale = (max(.001, st),) * 3


def stamp(par=None, s=1.):
    """A rubber stamp, foot at z = 0."""
    E = K.empty("stm", (0, 0, 0), par)
    E.scale = (s,) * 3
    cyl(S0.TOM(), E, (0, 0, .012), .10, .024, n=40)
    V.lathe("stm", [(.10, .024), (.10, .06), (.035, .09), (.030, .17), (.055, .21), (.050, .26), (0, .28)], O.WOOD(2), E, n=40)
    return E


def clerk():
    """Burghi as the clerk: a green eye shade, a bow, sleeve garters."""
    b = P.burghi(cap=False, pillow=False)
    H_, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    gm = K.pbr("b_vis", (.030, .28, .13), .12, coat=1.)
    n, k = 40, 6
    a, q = np.meshgrid(np.linspace(PI + .15, 2 * PI - .15, n), np.linspace(0, 1, k))
    r = .292 + .20 * q * np.sin(-a) ** .6
    K.mesh("vis", np.stack([r * np.cos(a), r * np.sin(a) + .0, .275 - .07 * q * np.sin(-a) + .0 * q], -1).reshape(-1, 3), OK.grid(n, k), gm, H_)
    ring(LEATHER(), H_, (0, 0, .272), .296, .020)
    for q in (-1, 1):
        K.prim("cone", "bow", S0.TOM(), B, loc=(q * .055, -.17, .455), rot=(0, -q * PI / 2, 0), radius1=.055, radius2=.012, depth=.10, vertices=24)
    ball(MUST(), B, (0, -.175, .455), .022)
    return b


def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad of the lost property office: a petrol-green work coat colour, a copper scarf."""
    z = U.ziad(loc, rot)
    _dye((("z_c25", (.030, .165, .150), (.022, .120, .110)), ("z_o25", (.13, .085, .045), (.095, .060, .030)), ("v_scf", (.60, .26, .055), (.46, .18, .035))))
    return z


def rain(n=70, seed=1, box=((-5, 5), (7, 12), (0, 4.4)), m=None):
    """Rain drops: put(t)."""
    r = random.Random(seed)
    m = m or K.pbr("b_rai", (.55, .66, .50), .1, coat=1., alpha=.5)
    L = [(ball(m, None, (0, 0, -9), (.008, .008, .085)), r.uniform(*box[0]), r.uniform(*box[1]), r.random(), r.uniform(.9, 1.3)) for _ in range(n)]
    z0, z1 = box[2]

    def put(t, a=1.):
        for i, (o, x, y, p, v) in enumerate(L):
            e = (1.7 * v * t + p) % 1
            o.location = (x - .25 * e, y, z1 + (z0 - z1) * e) if i < a * n else (0, 0, -9)
    return put


# ---------------------------------------------------------------- the people
def _kinds():
    import cola
    cola.KINDS.update(
        nizar=dict(skin=(.60, .37, .22), cloth=(.56, .34, .075), pants=(.13, .10, .055), hair=(.045, .030, .018), w=.92, h=1.12),
        tashm=dict(skin=(.50, .29, .16), cloth=(.44, .28, .085), pants=(.44, .28, .085), hair=(.055, .035, .020), w=1.06, h=1.10),
        guide=dict(skin=(.30, .165, .085), cloth=(.045, .15, .125), pants=(.045, .15, .125), hair=(.030, .020, .012), w=.98, h=1.12))


def nizar(s=1., bag=True):
    """Nizar Ibrahim: mustard shirt, a short dark beard, a rucksack."""
    _kinds()
    f = folk("nizar", (0, 0, 0), 0, s)
    m = K.pbr("b_nbd", (.045, .030, .018), .8, bump=1., bscale=40)
    K.tube("nbd", [(-.205, -.02, .16), (-.165, -.13, .07), (0, -.215, .035), (.165, -.13, .07), (.205, -.02, .16)], .040, m, f.H, [.5, .9, 1.1, .9, .5])
    if bag:
        ball(OLIV(), f.B, (0, .30, .74), (.22, .15, .26))
        hb(LEATHER(), f.B, (0, .44, .66), (.12, .03, .09), bevel=.02)
        for q in (-1, 1):
            K.tube("nbg", [(q * .15, .20, .95), (q * .16, -.12, .92), (q * .17, -.20, .72), (q * .19, .10, .56)], .020, LEATHER(), f.B)
    return f


def tashman(s=1.):
    """The man with THE moustache: a long honey-coloured robe, a round mustard cap, a moustache that arrives before him."""
    _kinds()
    f = folk("tashm", (0, 0, 0), 0, s)
    rb = K.pbr("b_rob", (.44, .28, .085), .9, bump=.5, bscale=50)
    o = V.lathe("rob", [(.33, .05), (.335, .08), (.30, .34), (.285, .58), (.25, .74), (.20, .86), (.12, .93)], rb, f.B, n=70)
    o.scale.y = .92
    for i in range(3):
        K.tube("rob", [(-.03 + .03 * i, -.232 - .010 * i * 0, .88), (-.03 + .03 * i, -.285, .60), (-.03 + .03 * i, -.318, .10)], .006, LEATHER(), f.B)
    V.lathe("kap", [(.236, .36), (.232, .46), (.19, .52), (0, .53)], K.pbr("b_kap", (.60, .30, .055), .8, bump=.8, bscale=40), f.H, n=60)
    m = K.pbr("b_tas", (.040, .025, .014), .7, bump=1., bscale=40)
    f.mst = K.empty("tas", (0, -.262, .118), f.H)
    for q in (-1, 1):
        K.tube("tas", [(0, 0, .010), (q * .10, -.030, .020), (q * .22, -.010, -.020), (q * .33, .020, .010), (q * .36, .025, .075), (q * .31, .015, .10)], .046, m, f.mst, [1., 1.2, 1.05, .7, .45, .2])
    return f


def guide(s=1.):
    """The man on the motorbike: a petrol-green robe, a headcloth wound against the sand."""
    _kinds()
    f = folk("guide", (0, 0, 0), 0, s)
    m = K.pbr("b_tur", (.62, .33, .070), .9, bump=.9, bscale=30)
    for i in range(4):
        ring(m, f.H, (0, .02, .34 + .055 * i), .225 - .030 * i, .050, (.12 * (-1) ** i, .10 * (-1) ** (i // 2), 0))
    K.tube("tur", [(-.19, .02, .02), (-.12, -.15, -.02), (.08, -.17, -.03), (.20, .0, .02)], .060, m, f.H)
    K.tube("tur", [(.18, .10, .36), (.30, .22, .20), (.33, .28, -.05)], .055, m, f.H, [1, .9, .5])
    return f


def person(kind="student", tash=False, bag=False, s=1., cap=None):
    """Somebody of the story. tash: THE moustache; bag: a satchel; cap: material of a round cap."""
    f = folk(kind, (0, 0, 0), 0, s)
    f.tash = None
    if tash:
        f.tash = Tash(f.H)
        f.tash.E.scale = (1.65, 1.3, 1.65)
    if bag:
        K.tube("bag", [(-.20, -.02, 1.02), (0, -.24, .84), (.22, -.10, .62)], .016, LEATHER(), f.B)
        hb(LEATHER(), f.B, (.29, .02, .50), (.05, .14, .12), bevel=.02)
        hb(BRAS(), f.B, (.345, .02, .50), (.004, .03, .02), bevel=0)
    if cap:
        V.lathe("kap", [(.262, .10), (.268, .19), (.20, .27), (0, .285)], cap, f.H, n=50)
    return f


def stromer(s=1.):
    """The scholar: round brass spectacles."""
    f = folk("expert1", (0, 0, 0), 0, s)
    for q in (-1, 1):
        ring(BRAS(), f.H, (q * .105, -.325, .185), .095, .012, (PI / 2, 0, 0))
    K.tube("spx", [(-.02, -.33, .20), (0, -.335, .21), (.02, -.33, .20)], .010, BRAS(), f.H)
    return f


def carton(par=None, s=1.):
    """The cardboard box; returns (empty, [two lids]). Open to +z, .6 x .44 x .34."""
    E = K.empty("ctn", (0, 0, 0), par)
    E.scale = (s,) * 3
    m = K.pbr("b_ctn", (.46, .28, .11), .9, bump=.4, bscale=30, col2=(.38, .22, .080), cscale=3.)
    hb(m, E, (0, 0, .010), (.30, .22, .010), bevel=0)
    for q in (-1, 1):
        hb(m, E, (q * .295, 0, .17), (.006, .22, .17), bevel=0)
        hb(m, E, (0, q * .215, .17), (.30, .006, .17), bevel=0)
    L = []
    for q in (-1, 1):
        e = K.empty("ctl", (0, q * .215, .34), E)
        hb(m, e, (0, -q * .10, .004), (.30, .10, .004), bevel=0)
        L.append((e, q))
    hb(MUST(), E, (.0, -.223, .17), (.09, .002, .05), bevel=0)
    return E, L


def purple(par=None, loc=(0, 0, 0), s=.12, seed=1):
    """A lump of plum-coloured stone with yellow streaks."""
    r = np.random.default_rng(seed)
    o = K.prim("uv_sphere", "prp", PURP(seed), par, loc=loc, scale=(s, s * .8, s * .7), segments=16, ring_count=10, rot=tuple(r.uniform(-.5, .5, 3)))
    v = np.array([x.co[:] for x in o.data.vertices])
    d = v / np.maximum(1e-6, np.linalg.norm(v, axis=1))[:, None]
    k = r.normal(size=(7, 3))
    k /= np.linalg.norm(k, axis=1)[:, None]
    A.put(o, v * np.minimum(1, .86 / np.maximum(.86, (d @ k.T).max(1)))[:, None])
    for i in range(2):
        a = r.uniform(0, 6)
        K.tube("vei", [(1.0 * math.cos(q), 1.0 * math.sin(q), .5 * math.sin(2 * q + a)) for q in np.linspace(3.4 + .3 * i, 5.9, 8)], .055, MUST(), o, [.3, 1, 1, .7, 1, .8, .5, .2])
    return o


def slab(par=None, loc=(0, 0, 0), s=1., line=True):
    """The flat bone, broken through: a white line in its middle. .5 long, front to -y."""
    E = K.empty("slb", loc, par)
    E.scale = (s,) * 3
    n = 30
    a = np.linspace(0, 2 * PI, n, endpoint=False)
    p = np.stack([.25 * np.sign(np.cos(a)) * np.abs(np.cos(a)) ** .7, .070 * np.sign(np.sin(a)) * np.abs(np.sin(a)) ** .8 * (1 + .1 * np.sin(5 * a))], -1)
    K.mesh("slb", np.concatenate([np.stack([p[:, 0], 0 * a - .20, p[:, 1]], -1), np.stack([p[:, 0], 0 * a + .20, p[:, 1]], -1)]), [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], BONE(), E, smooth=False)
    if line:
        K.tube("slw", [(-.20 + .04 * i, -.202, .008 * math.sin(1.3 * i)) for i in range(11)], .013, glow("b_wln", (1, .93, .74), 1.5), E, [.4] + [1] * 9 + [.4])
    return E


def table(x=0, y=5.2, w=1.2, d=.5, h=.62, m=None):
    hb(m or O.WOOD(1), None, (x, y, h - .03), (w, d, .03), bevel=.012)
    for q in (-1, 1):
        for v in (-1, 1):
            hb(O.WOOD(0), None, (x + q * (w - .10), y + v * (d - .08), h / 2 - .03), (.035, .035, h / 2 - .03), bevel=.006)


class Sawfish:
    """The big sawfish of the old rivers, nose to -x, 2.6 long with the saw. put(t, loc, rot, s)."""

    def __init__(self, m=None):
        self.E = E = K.empty("saw", (0, 0, 0))
        m = m or K.pbr("b_saf", (.34, .27, .110), .45, coat=.4, bump=.4, bscale=14, col2=(.24, .20, .085), cscale=3)
        self.b = [K.tube("saw", [(-.35 + .2 * i, 0, 0) for i in range(9)], .20, m, E, [.9, 1.25, 1.2, 1., .8, .6, .42, .28, .12])]
        S = self.S = K.empty("sws", (-.42, 0, -.02), E)
        hb(MUST(), S, (-.46, 0, 0), (.50, .012, .055), bevel=.008)
        for i in range(12):
            for q in (-1, 1):
                K.prim("cone", "swt", IVOR(), S, loc=(-.10 - .073 * i, 0, q * (.055 + .045)), rot=(0 if q > 0 else PI, 0, 0), radius1=.020, radius2=.003, depth=.10, vertices=10)
        self.f = [ball(m, E, p, s, r) for p, s, r in (((.05, -.16, -.10), (.26, .16, .025), (.3, .2, .5)), ((.42, 0, .27), (.10, .02, .17), (0, .5, 0)), ((.85, 0, .19), (.08, .02, .13), (0, .5, 0)))]
        self.T = K.empty("swl", (1.22, 0, 0), E)
        for q in (-1, 1):
            ball(m, self.T, (.10, 0, .13 * q), (.20 if q > 0 else .13, .02, .065), (0, -.95 * q, 0))
        self.ey = Eyes(E, (-.40, -.235, .07), .75, .085, lid=m)

    def put(self, t, loc=(0, 0, 0), rot=(0, 0, 0), s=1., look=(-.3, .1), blink=9., wide=1.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, rot, (s,) * 3
        w = [.030 * i * math.sin(4.2 * t - .55 * i) for i in range(9)]
        A.pts(self.b[0], [(-.35 + .2 * i, .5 * w[i], .35 * w[i]) for i in range(9)])
        self.T.location = (1.22, .5 * w[8], .35 * w[8])
        self.T.rotation_euler = (0, 0, .5 * math.sin(4.2 * t - 4.8))
        self.S.rotation_euler = (0, .08 * math.sin(2.1 * t), 0)
        self.ey.put(look, wide, blink, .3)


def crate(par=None, s=1.):
    """A slatted travel crate, open to +z, 1.0 x .6 x .5, with a label."""
    E = K.empty("crt", (0, 0, 0), par)
    E.scale = (s,) * 3
    hb(O.WOOD(0), E, (0, 0, .02), (.50, .30, .02), bevel=.004)
    for i in range(4):
        for q in (-1, 1):
            hb(O.WOOD(1 + i % 2), E, (0, q * .30, .09 + .13 * i), (.50, .014, .055), bevel=.006)
            hb(O.WOOD(1 + i % 2), E, (q * .50, 0, .09 + .13 * i), (.014, .30, .055), bevel=.006)
    for q in (-1, 1):
        for v in (-1, 1):
            hb(O.WOOD(0), E, (q * .48, v * .315, .27), (.035, .018, .27), bevel=.005)
    hb(IVOR(), E, (0, -.318, .28), (.17, .003, .09), bevel=0)
    for i in range(3):
        hb(INK(), E, (-.03, -.323, .32 - .04 * i), (.11 - .02 * i, .001, .008), bevel=0)
    return E


def straw(par=None, loc=(0, 0, 0), size=(.46, .27, .08), n=70, seed=1):
    r = random.Random(seed)
    for i in range(n):
        x, y, a = r.uniform(-1, 1) * size[0], r.uniform(-1, 1) * size[1], r.uniform(0, 6)
        z = r.uniform(0, 1) * size[2]
        K.tube("stw", [(loc[0] + x, loc[1] + y, loc[2] + z), (loc[0] + x + .07 * math.cos(a), loc[1] + y + .07 * math.sin(a), loc[2] + z + .04), (loc[0] + x + .13 * math.cos(a + .5), loc[1] + y + .13 * math.sin(a + .5), loc[2] + z)], .006, MUST(), par)


def spine(par=None, loc=(0, 0, 0), h=1.7, rot=(0, 0, 0), m=None):
    """One of his spines: a vertebra with a long flat blade upwards."""
    E = K.empty("spn", loc, par)
    E.rotation_euler = rot
    m = m or BONE()
    ball(m, E, (0, 0, .06), (.12, .13, .10))
    for q in (-1, 1):
        ball(m, E, (q * .11, 0, .13), (.07, .05, .04), (0, -.4 * q, 0))
    o = K.tube("spn", [(0, 0, .08), (.01, 0, .3 * h), (-.01, 0, .7 * h), (.02, 0, h)], .055, m, E, [1.5, .95, .85, 1.0])
    o.scale.y = .55
    return E


def hammer(par=None, s=1.):
    """A geologist's hammer, root at the grip, head at +z."""
    E = K.empty("ham", (0, 0, 0), par)
    E.scale = (s,) * 3
    K.tube("ham", [(0, 0, -.10), (0, 0, .12), (0, 0, .34)], .020, O.WOOD(2), E, [1.2, .9, 1])
    hb(STEEL(), E, (-.045, 0, .35), (.055, .026, .026), bevel=.006)
    K.prim("cone", "ham", STEEL(), E, loc=(.085, 0, .345), rot=(0, PI / 2 + .12, 0), radius1=.026, radius2=.003, depth=.17, vertices=20)
    return E
