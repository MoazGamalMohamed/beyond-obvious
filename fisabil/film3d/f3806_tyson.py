"""FILM 38, scene 6: Tyson.

Lines: 0 B what's this old news? the prisoner has escaped! | 1 Z this is Tyson, a relative; he lived in a glass tank | 2 B glass as thin as paper? | 3 Z no, more than half a centimetre | 4 B and how long was this Tyson? | 5 Z like a short pen! one punch, and the wall broke | 6 B I want one at home! | 7 Z you'll wake up, and your house will be a lake | 8 B and what do the fishermen call him? | 9 Z the finger breaker! so never touch him"""
import math
import random

try:
    import aqua as AQ
    import bpy
    import bronze as Z
    import cola as CO
    import godwit as P
    import grove as GR
    import kit as K
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import punch as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from punch import GUARD, SPREAD, Champ, jab, key, water
    from rogue import GOLD, IRON, RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "National Geographic"), (3, 3, "National Geographic"), (5, 5, "National Geographic"), (9, 9, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_news)), dict(t0=w(1) - .3, f=live(s_tyson)), dict(t0=w(2) - .3, f=live(s_paper)), dict(t0=w(3) - .3, f=live(s_half)),
            dict(t0=w(4) - .3, f=live(s_howlong)), dict(t0=w(5) - .3, f=live(s_crash)), dict(t0=w(6) - .3, f=live(s_want)), dict(t0=w(7) - .3, f=live(s_lake)),
            dict(t0=w(8) - .3, f=live(s_call)), dict(t0=w(9) - .3, f=live(s_never))]


def GLS(n=0, a=.16):
    return mat("p_gl%d" % n, (.66, .86, .55), .04, coat=1., alpha=a)


def parlour(seed=1, k=1., night_=.0, sofa=True):
    """A living room: moss walls, a honey lamp, an armchair, a carpet, a window."""
    P.air("amb38", 1.1)
    n = 1 - .55 * night_
    box(mat("p_wal6", (.19, .23, .075), .9, bump=.25, bscale=30), None, (0, 4.7, 1.8), (11, .1, 4.4))
    for i in range(-9, 10):
        box(mat("p_wst", (.26, .29, .10), .9), None, (.55 * i, 4.64, 1.8), (.10, .01, 4.4), bevel=0)
    box(O.WOOD(1), None, (0, 2.5, -.03), (11, 9, .06))
    box(O.WOOD(0), None, (0, 4.6, .10), (11, .06, .20), bevel=.01)
    cyl(mat("p_rug", (.50, .10, .025), .95, bump=.5, bscale=50), None, (0, 2.5, .008), 1.75, .016, bevel=0, n=80)
    cyl(mat("p_ru2", (.80, .46, .12), .95, bump=.5, bscale=50), None, (0, 2.5, .012), 1.45, .016, bevel=0, n=80)
    cyl(mat("p_rug", (.50, .10, .025), .95), None, (0, 2.5, .016), 1.25, .016, bevel=0, n=80)
    if sofa:
        V.armchair((-2.15, 3.5, 0), .55, (.60, .28, .040), 1.05)
    K.light("AREA", (-2.4, -2.4, 3.0), 150 * k * n, (1, .80, .50), 1.6, (0, 2.6, .9)).visible_glossy = False
    K.light("AREA", (2.8, -1.2, 2.4), 60 * k * n, (.70, 1, .60), 1.6, (0, 2.6, .9)).visible_glossy = False
    K.light("AREA", (1.0, 4.2, 3.2), 90 * k * n, (1, .76, .40), 1.2, (0, 2.4, .9)).visible_glossy = False
    # a standing lamp
    cyl(R.GOLD(), None, (2.35, 4.0, .02), .18, .04)
    cyl(R.GOLD(), None, (2.35, 4.0, .85), .018, 1.7)
    V.lathe("shd", [(.30, 1.55), (.17, 1.95), (.16, 1.95), (.29, 1.55)], mat("p_shd", (.95, .60, .22), .7, emit=(1, .56, .16), es=.55), None, n=50).location = (2.35, 4.0, 0)
    K.light("POINT", (2.35, 3.9, 1.65), 26 * k, (1, .70, .32), .15)


class Tank:
    """An aquarium on a table: sand, a stone house, green water; the front pane can crack and burst. set(t, level 0..1, crack 0..1)."""

    def __init__(self, loc=(0, 3.3, 0), w=1.7, h=.95, d=.75, table=.62):
        x, y, z = loc
        self.p = (x, y, z + table, w, h, d)
        box(O.WOOD(0), None, (x, y, z + table - .04), (w + .3, d + .25, .08), bevel=.015)
        for a in (-1, 1):
            for b in (-1, 1):
                box(O.WOOD(1), None, (x + a * (w / 2 + .05), y + b * (d / 2), z + table / 2 - .04), (.09, .09, table - .08), bevel=.012)
        g, st = GLS(), IRON()
        z0 = z + table
        for a in (-1, 1):
            box(g, None, (x + a * w / 2, y, z0 + h / 2), (.02, d, h), bevel=.002).visible_shadow = False
            for b in (-1, 1):
                box(st, None, (x + a * w / 2, y + b * d / 2, z0 + h / 2), (.035, .035, h), bevel=.005)
        box(mat("p_tbk", (.05, .22, .10), .7, emit=(.14, .46, .16), es=.32), None, (x, y + d / 2, z0 + h / 2), (w, .02, h), bevel=.002)
        for q in (0, h):
            for b in (-1, 1):
                box(st, None, (x, y + b * d / 2, z0 + q), (w + .04, .04, .04), bevel=.006)
        box(mat("p_snd", (.44, .34, .165), .95, bump=.5, bscale=16), None, (x, y, z0 + .05), (w - .04, d - .04, .10), bevel=.01)
        self.fr = box(GLS(1, .13), None, (x, y - d / 2, z0 + h / 2), (w, .02, h), bevel=.002)
        self.fr.visible_shadow = False
        self.wa = box(mat("p_twa", (.14, .42, .16), .03, coat=1., alpha=.20), None, (x, y, z0 + .45 * h), (w - .05, d - .05, h * .85), bevel=.004)
        self.wa.visible_shadow = False
        self.wz = self.wa.scale.z / (h * .85)
        R.rock((x - w * .28, y + .10, z0 + .16), (.24, .20, .17), 4)
        for i in range(5):
            o = R._proto(("branch", "tubes", "plume")[i % 3], R.CORAL[i], 30 + i)
            o.location, o.scale = (x + w * (.05 + .10 * i), y + .16 + .05 * (i % 2), z0 + .08), (.26 + .05 * (i % 3),) * 3
        K.light("AREA", (x, y - .1, z0 + h + .05), 16, (.90, 1, .60), .8, (x, y, z0))
        q = random.Random(2)
        self.cr = []
        for i in range(11):
            a = 2 * PI * i / 11 + q.uniform(-.2, .2)
            P_, r, c = [], 0, Vector((x + .20, y - d / 2 - .014, z0 + .42))
            for j in range(6):
                r = .075 * j * q.uniform(.8, 1.2)
                b = a + q.uniform(-.25, .25)
                P_.append(c + Vector((r * math.cos(b) * 1.5, 0, r * math.sin(b))))
            self.cr.append((K.tube("crk", P_, .0055, mat("p_crk", (.98, .95, .80), .3, emit=(1, .95, .75), es=.35), None, [1.4, 1, .5]), P_))
        m = GLS(2, .34)
        self.sh = []
        for i in range(8):
            for j in range(6):
                sx, sz = w / 8, h / 6
                v = [((a + q.uniform(-.2, .2)) * sx, 0, (b + q.uniform(-.2, .2)) * sz) for a, b in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5))]
                o = K.mesh("shd", v, [(0, 1, 2), (0, 2, 3)], m, None, smooth=False)
                o.modifiers.new("t", "SOLIDIFY").thickness = .014
                self.sh.append((o, Vector((x - w / 2 + sx * (i + .5), y - d / 2, z0 + sz * (j + .5))), Vector((q.uniform(-.6, .6), q.uniform(-2.0, -.7), q.uniform(-.1, .8))), [q.uniform(-6, 6) for _ in range(3)]))

    def set(self, t, crack=0., burst=0., level=1.):
        x, y, z0, w, h, d = self.p
        for o, P_ in self.cr:
            k = crack if burst <= 0 else 0
            c = P_[0]
            A.pts(o, [c + (p - c) * min(1, k) for p in P_] if k > 0 else [Vector((0, 0, -9))] * len(P_))
        self.fr.hide_render = burst > 0
        for o, p, v, a in self.sh:
            o.hide_render = burst <= 0
            o.location = p + v * burst * 1.3 + Vector((0, 0, -4.9 * (burst * .9) ** 2 * .6))
            o.location.z = max(.03, o.location.z)
            o.rotation_euler = [q * burst for q in a]
        L = max(.02, level)
        self.wa.scale.z = h * .85 * L * self.wz
        self.wa.location.z = z0 + .10 + h * .85 * L / 2


def sheet9(png, w, h, rot=(0, 0, 0)):
    from band import sheet_
    return sheet_(png, w, h, None, (0, 0, 0), rot, False)


def s_news(S, T):
    """The prisoner has escaped: a yellowed newspaper drifts down through the water into Burghi's claws; he holds it upside down, turns it; the picture on it: a round glove and flying glass."""
    bb = water("lag38", 1., seed=1)
    R.floor(seed=1)
    R.reef(44, ((-7, 7), (4.8, 9), 0), 1, (.9, 1.9))
    key(1., (0, 2.2, .9))
    b, z = R.burghi(), R.ziad((-1.15, 2.9, 0), .35)
    n = sheet9("s38_news.png", .80, 1.02)

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .0, .28))
        q = ease(seg(u, .40, .55))
        n.location = (lerp(-.7, .22, k) + .25 * math.sin(5 * k) * (1 - k), 1.72, lerp(2.7, .66, k))
        n.rotation_euler = (-.12 + .5 * (1 - k), .12 * math.sin(3 * t) * (1 - k) + PI * (1 - q), .10)
        bu(T, t, lt, b, .30, 2.40, -.05, z=.12, look=(-.1, -.5 + .6 * (1 - k)), wide=1.2, brow=.8, tilt=.25 * math.sin(PI * q), nod=.12, arms=(1.35, 1.35), blink=lt - 2.)
        zi(T, t, z, None, None, .3, yaw=.45, brows=.4, blink=lt - 1.5)
        dolly(u, (-.35, -.55, 1.25), (.10, -.45, 1.12), (.02, 2.2, 1.05), (.10, 2.1, 1.02), 24, (-.05, .05))
        return {}
    return anim


def s_tyson(S, T):
    """He lived in a glass tank: we go into the picture: a quiet parlour, a tank with green light, and in it a small one with a bow stance, who looks at the flies on the wall."""
    parlour(2)
    k_ = Tank((.25, 3.3, 0))
    c = Champ("champ", .46)
    z = R.ziad((-1.45, 2.6, 0), .6)

    def anim(t, lt, u):
        k_.set(t)
        c.pose(t, (.25 + .30 * math.sin(.9 * t), 3.15, .73), .9 * math.cos(.9 * t), rear=.5, curl=.1, wide=.8, walk=.5, eyes=((.6 * math.sin(2 * t), .3), (.6 * math.cos(1.6 * t), .1)))
        zi(T, t, z, (.56, -.26, 1.18, .5, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .22)), yaw=.45, brows=.7, blink=lt - 1.3)
        dolly(u, (-.55, -1.15, 1.35), (.10, -.55, 1.20), (.0, 3.2, 1.0), (.10, 3.2, 1.08), 23, (-.05, .05))
        return {}
    return anim


def s_paper(S, T):
    """Glass as thin as paper? Burghi's nose flat on the pane; inside, the small one lays his glove exactly on the other side; Burghi knocks; he knocks back."""
    parlour(3)
    k_ = Tank((0, 3.0, 0), 2.0, 1.05, .8, .55)
    c = Champ("champ", .62)
    b = R.burghi()

    def anim(t, lt, u):
        k_.set(t)
        n = max(0, math.sin(14 * lt)) if .15 < u < .35 else 0
        m = max(0, math.sin(14 * lt)) if .55 < u < .75 else 0
        c.pose(t, (.12, 2.95, .66), .0, rear=.55, curl=.1, wide=1., look=(-.4, .2), fists=jab(.35 * m, 1, .36), blink=lt - 1.9)
        bu(T, t, lt, b, -.80, 2.28, PI - 1.0, z=.02, look=(-.5, .0), wide=1.3, brow=.8, tilt=.12 * math.sin(2 * t), arms=(1.3, 1.5 + .3 * n), blink=lt - 1.2)
        dolly(u, (.75, -.15, 1.20), (.45, .10, 1.10), (-.15, 2.9, .98), (-.10, 2.9, 1.0), 23, (.05, -.05))
        return {}
    return anim


def s_half(S, T):
    """More than half a centimetre: Ziad holds a cut piece of the pane against the lamp: its edge as thick as a biscuit; he bites into a biscuit beside it: just as thick."""
    parlour(4)
    z = R.ziad((-.10, 2.45, 0), .05)
    E = K.empty("pce", (0, 0, 0))
    box(mat("p_gl9", (.62, .86, .50), .05, coat=1., alpha=.55), E, (0, 0, 0), (.36, .055, .28), bevel=.004)
    B_ = K.empty("bsc", (0, 0, 0))
    cyl(mat("p_bis", (.72, .42, .14), .9, bump=.5, bscale=40), B_, (0, 0, 0), .12, .052, (0, 0, 0), bevel=.012, n=50)
    for i in range(7):
        ball(mat("p_bi2", (.30, .13, .03), .8), B_, (.07 * math.cos(.9 * i), .07 * math.sin(.9 * i), .027), (.010,) * 3)

    def anim(t, lt, u):
        k = ease(seg(u, .05, .28))
        v = .02 * math.sin(2 * t)
        zi(T, t, z, (.36, -.46, 1.28 + v, .6, .1), (-.36, -.46, 1.26 - v, .6, .1), k, yaw=.25 * math.sin(1.5 * t), pitch=.04, brows=.8, blink=lt - 1.6)
        E.location, E.rotation_euler = (.28, 1.93, lerp(.8, 1.36, k) + v), (.10, .10, .9 + .3 * math.sin(1.2 * t))
        B_.location, B_.rotation_euler = (-.46, 1.93, lerp(.8, 1.36, k) - v), (1.35, .2, .3)
        dolly(u, (-.45, -.05, 1.35), (.25, .15, 1.38), (-.05, 2.3, 1.30), (-.02, 2.3, 1.32), 26, (.04, -.04))
        return {}
    return anim


def s_howlong(S, T):
    """How long was he? Night: Burghi in the dark parlour with a tape measure that is longer than the tank; the tape snaps back and winds him up."""
    parlour(5, .9, .5)
    k_ = Tank((.45, 3.3, 0))
    c = Champ("champ", .46)
    b = R.burghi()
    tp = K.tube("tap", [(0, 0, 0)] * 14, .004, mat("p_tap", (.92, .62, .08), .5), None)
    tp.data.extrude = .028

    def anim(t, lt, u):
        k_.set(t)
        c.pose(t, (.35, 3.12, .73), .2, rear=.5, wide=.9, look=(-.6, -.2), blink=lt - 1.4)
        k = ease(seg(u, .05, .45))
        s = seg(u, .55, .72)
        x0 = Vector((-.55, 2.12, .95))
        if s <= 0:
            P_ = [x0.lerp(Vector((1.35, 2.75, 1.05)), k * i / 13) + Vector((0, 0, -.06 * math.sin(PI * i / 13))) for i in range(14)]
        else:
            P_ = [Vector((-.62 + .34 * math.cos(2 * PI * i / 6.5 + 9 * t * (s < 1)), 2.35 + .32 * math.sin(2 * PI * i / 6.5 + 9 * t * (s < 1)), .55 + .045 * i)).lerp(x0.lerp(Vector((1.35, 2.75, 1.05)), i / 13), 1 - s) for i in range(14)]
        A.pts(tp, P_)
        bu(T, t, lt, b, -.62, 2.35, -.45 + 6 * s * (s < 1), z=.02, look=(.5, 0), wide=1.1 + .4 * (s > 0), brow=.8, tilt=.10 * math.sin(3 * t), arms=(1.0 - .8 * s, 1.5 - 1.3 * s), blink=lt - .9)
        dolly(u, (.35, -.75, 1.3), (-.15, -.65, 1.15), (0, 2.9, .95), (-.05, 2.8, .95), 23, (-.05, .05))
        return {}
    return anim


def s_crash(S, T):
    """One punch, and the wall broke: deep night, the clock ticks; tock: a star in the glass; it grows; the whole pane bursts out, a green wave rolls over the table."""
    parlour(6, 1., .4)
    k_ = Tank((.20, 3.3, 0))
    c = Champ("champ", .50)
    z = R.ziad((-1.60, 2.7, 0), .65)
    wv = mat("p_wav6", (.12, .36, .15), .05, coat=1., alpha=.62)
    n, m = 60, 40
    o = K.mesh("wav", np.zeros((n * m, 3)), OK.grid(n, m), wv)
    D = R.W.Dots(170, (.80, .95, .62), .25, "drp")
    q = np.random.default_rng(5)
    v = np.stack([q.uniform(-.9, .9, 170), q.uniform(-2.4, -.4, 170), q.uniform(.4, 2.6, 170)], -1)
    pn = K.empty("pn", (0, 0, 0))
    cyl(mat("p_pnc", (.88, .52, .04), .4, coat=.6), pn, (0, 0, 0), .020, .40, (0, PI / 2, 0), n=6)
    K.prim("cone", "pnc", mat("p_pn2", (.80, .60, .34), .7), pn, loc=(-.225, 0, 0), rot=(0, -PI / 2, 0), radius1=.020, radius2=.004, depth=.05, vertices=6)

    def anim(t, lt, u):
        h, h2 = .46, .62
        p = math.exp(-12 * (u - h)) if u > h else ease(seg(u, h - .02, h))
        b_ = max(0, u - h2) * 2.6
        k_.set(t, ease(seg(u, h, h2)), b_, 1 - ease(seg(u, h2, h2 + .22)))
        c.pose(t, (.30, 3.12, .73), 0, rear=.55, curl=.1, wide=.8, fists=jab(p, 1, .30), brow=.7)
        pn.location, pn.rotation_euler = (-1.10, 2.10, 1.28), (0, 0, .1)
        x = np.linspace(-1, 1, n)[None].repeat(m, 0)
        y = np.linspace(0, 1, m)[:, None].repeat(n, 1)
        L = min(1, b_ * 1.6)
        ed = 1 - .25 * np.abs(x) ** 2 + .08 * np.sin(7 * x)
        Y = 2.95 - 2.0 * L * y * ed
        zt = np.where(Y > 2.86, .72, np.maximum(.03, .72 - 5.5 * (2.86 - Y) ** 2)) + .05 * np.sin(9 * x + 8 * t) * np.sin(PI * y)
        A.put(o, np.stack([.20 + x * (.78 + .5 * y * L), Y, zt if L > 0 else zt * 0 - 9], -1).reshape(-1, 3))
        P_ = np.array([.2, 2.9, .95]) + v * b_ + np.array([0, 0, -4.9]) * b_ ** 2
        P_[:, 2] = np.maximum(P_[:, 2], -.05)
        D.set(P_ if b_ > 0 else P_ * 0 - 9, .012 + .014 * np.abs(v[:, 0]))
        zi(T, t, z, (.50, -.52, 1.22, .6, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .03, .15)), yaw=.45, brows=.9, blink=lt - 1.8)
        dolly(u, (.55, -.95, 1.25), (-.10, -1.25, 1.20), (-.10, 3.1, .98), (-.05, 3.0, .85), 22, (-.05, .06))
        return {}
    return anim


def s_want(S, T):
    """I want one at home! Burghi with a collar, a lead and a small food bowl kneels before a little one; who lifts one glove; the lead falls."""
    bb = water("lag38", 1.05, seed=7)
    R.floor(seed=7)
    R.reef(44, ((-7, 7), (4.8, 9), 0), 7, (.9, 1.9))
    key(1., (0, 2.2, .7))
    b = R.burghi()
    c = Champ("champ", .80)
    ld = K.tube("led", [(0, 0, 0)] * 6, .012, mat("p_hdl", (.80, .24, .035), .5), None)
    V.lathe("bwl", [(0, .02), (.12, .02), (.19, .11), (.22, .12), (.24, .0), (0, 0)], mat("p_pot", (.70, .17, .025), .25, coat=1.), None, n=50).location = (.12, 1.95, 0)

    def anim(t, lt, u):
        bb(t)
        g = ease(seg(u, .62, .72))
        c.pose(t, (.80, 2.35, 0), -.55, rear=.55 + .15 * g, curl=.1, wide=1. - .7 * g, brow=.9 * g, look=(-.5, .3), fists=GUARD if g < .1 else jab(g * .5, -1, .1), blink=lt - 1.)
        f = seg(u, .70, .82)
        A.pts(ld, [Vector((-.32, 2.0, .92)).lerp(Vector((-.2, 1.9, .02)), f) if i == 0 else Vector((lerp(-.32, .68, i / 5), 2.0 + .04 * i, lerp(lerp(.92, .50, i / 5) - .25 * math.sin(PI * i / 5), .02, f))) for i in range(6)])
        bu(T, t, lt, b, -.62, 2.30, -.50, z=.02 + .05 * abs(math.sin(6 * t)) * (g < .1), look=(.6, -.3), wide=1.2 + .3 * g, brow=.9 - 1.4 * g, tilt=.12 * math.sin(5 * t) * (1 - g), nod=.10, arms=(1.5, 1.5 + .4 * g), blink=lt - 1.5)
        dolly(u, (-.25, -.45, 1.05), (.15, -.55, .85), (.05, 2.3, .80), (.12, 2.3, .72), 23, (-.05, .05))
        return {}
    return anim


def s_lake(S, T):
    """You will wake up, and your house will be a lake: morning; the parlour under water up to the chair; Burghi in a night cap floats by on a sofa cushion; slippers, a lamp shade, a duck of rubber."""
    parlour(8, 1.1, 0, False)
    b = R.burghi(bow=False)
    H_ = bpy.data.objects["b_head"]
    cp = mat("p_ncp", (.84, .46, .06), .8, bump=.3, bscale=60)
    K.tube("ncp", [(0, 0, .40), (.05, .02, .62), (.20, .04, .74), (.36, .02, .62)], .20, cp, H_, [1.25, .85, .45, .12])
    ball(mat("p_ivr", (.92, .84, .62), .8), H_, (.38, .02, .56), (.055,) * 3)
    wm = mat("p_wav6", (.12, .36, .15), .05, coat=1., alpha=.62)
    n = 90
    X, Y = np.meshgrid(np.linspace(-5.5, 5.5, n), np.linspace(-1.5, 4.65, n))
    o = K.mesh("wtr", np.zeros((n * n, 3)), OK.grid(n, n), wm)
    cu = box(mat("p_cus", (.60, .28, .040), .8, bump=.3, bscale=30), None, (0, 0, 0), (1.05, .80, .20), bevel=.08)
    dk = K.empty("dck", (0, 0, 0))
    ym = mat("p_dck", (.95, .62, .04), .3, coat=.8)
    ball(ym, dk, (0, 0, .07), (.15, .11, .09))
    ball(ym, dk, (-.10, 0, .20), (.08, .075, .075))
    ball(mat("p_bek", (.88, .26, .02), .4), dk, (-.185, 0, .19), (.04, .035, .014))
    for q in (-1, 1):
        ball(O.INK(), dk, (-.150, q * .045, .22), (.012,) * 3)
    SL = []
    for i in range(4):
        e = K.empty("slp", (0, 0, 0))
        ball(mat("p_sl%d" % (i // 2), ((.55, .08, .02), (.10, .26, .10))[i // 2], .9, bump=.4, bscale=60), e, (0, 0, .03), (.15, .065, .055))
        ball(O.INK(), e, (.055, 0, .062), (.055, .045, .03))
        SL.append(e)
    c = Champ("champ", .50)
    z = R.ziad((1.65, 3.3, -.10), -.5)
    f = lambda x, y, t: .42 + .035 * np.sin(1.9 * x + 2 * t) + .03 * np.sin(2.3 * y - 1.6 * t + x)

    def anim(t, lt, u):
        A.put(o, np.stack([X, Y, f(X, Y, t)], -1).reshape(-1, 3))
        x = lerp(-1.1, -.15, u)
        h = float(f(x, 2.4, t))
        cu.location, cu.rotation_euler = (x, 2.4, h + .05), (.04 * math.sin(2 * t), .05 * math.sin(1.7 * t), .1)
        bu(T, t, lt, b, x, 2.4, .10, z=h + .13, look=(.5 * math.sin(3 * t), -.5), wide=1.4, brow=-.8, tilt=.08 * math.sin(2 * t), arms=(1.2, 1.2), blink=lt - .5)
        for i, e in enumerate(SL):
            px, py = (.75, 1.05, -1.7, -1.5)[i] - .15 * u, (1.75, 1.95, 3.2, 3.4)[i]
            e.location, e.rotation_euler = (px, py, float(f(px, py, t))), (0, .1 * math.sin(2 * t + i), i + .2 * t)
        dk.location, dk.rotation_euler = (.55, 2.75, float(f(.55, 2.75, t))), (0, .1 * math.sin(2.4 * t), .3 * math.sin(t))
        c.pose(t, (.55, 2.78, float(f(.55, 2.75, t)) + .20), .2, rear=.55, wide=.7, look=(-.3, 0), brow=.4)
        zi(T, t, z, (.42, -.20, 1.15, .6, .1), (-.56, -.26, 1.30, .4, .1), ease(seg(u, .05, .2)), yaw=-.45, brows=.8, blink=lt - 2.)
        dolly(u, (-.65, -.75, 1.15), (.30, -.95, 1.35), (-.10, 2.7, .90), (.12, 2.7, .95), 22, (-.06, .06))
        return {}
    return anim


def s_call(S, T):
    """What do the fishermen call him? A wooden quay seen from under water: over it, feet in boots; a hook comes down with a small board on it that turns: finger breaker."""
    bb = water("day38", 1., seed=9)
    R.floor(seed=9)
    R.reef(40, ((-7, 7), (5.2, 9), 0), 9, (.9, 1.9))
    key(.9, (0, 2.4, 1.))
    b = R.burghi()
    for x in (-2.1, -.7, .9, 2.4):
        cyl(O.WOOD(1), None, (x, 4.3, 1.5), .11, 3.4)
    E = K.empty("hk", (0, 0, 0))
    K.tube("lin", [(0, 0, .30), (0, 0, 3.5)], .005, IRON(), E)
    ring(IRON(), E, (0, 0, .27), .035, .008, (PI / 2, 0, 0))
    n = sheet9("s38_breaker.png", 1.15, .44)
    nb = sheet9("s38_breaker.png", 1.15, .44)

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .05, .55))
        a = 3.6 * (1 - k) + .10 * math.sin(2 * t)
        p = Vector((.42, 2.55, lerp(3.2, 1.35, k)))
        E.location = p
        n.location, n.rotation_euler = p, (0, 0, a)
        nb.location, nb.rotation_euler = p + Vector((0, .04, 0)), (0, 0, a + PI)
        bu(T, t, lt, b, -.72, 2.30, -.35, z=.02, look=(.6, .5 * (1 - k) + .2), wide=1.1 + .3 * k, brow=.8, tilt=-.12, nod=-.10 * (1 - k), arms=(.9, 1.6), blink=lt - 1.9)
        dolly(u, (.35, -.65, 1.0), (-.10, -.75, 1.10), (.05, 2.6, 1.15), (.05, 2.6, 1.08), 22, (.05, -.05))
        return {}
    return anim


def s_never(S, T):
    """The finger breaker: never touch him! Burghi's claw stretches slowly to the red glove... nearer... Ziad's hand on his arm: no; the claw goes behind his back."""
    bb = water("lag38", 1.05, seed=10)
    R.floor(seed=10)
    R.reef(44, ((-7, 7), (4.8, 9), 0), 10, (.9, 1.9))
    key(1., (0, 2.2, .8))
    R.rock((.98, 2.35, .05), (.55, .5, .52), 4)
    c = Champ("champ", .95)
    b, z = R.burghi(), R.ziad((-1.10, 2.65, 0), .55)

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .05, .45)) * (1 - ease(seg(u, .55, .65)))
        c.pose(t, (.98, 2.35, .50), -.75, rear=.6, curl=.1, wide=lerp(.8, .3, k), brow=k, look=(-.5, 0), fists=((-.13, -.17 - .03 * k, .05), (.13, -.17, .02)), blink=lt - 2.6)
        bu(T, t, lt, b, .0 + .12 * k, 2.25, -.55, z=.02, look=(.8, .1) if u < .6 else (-.6, .2), wide=1.1 + .3 * k, brow=.8 - 1.5 * (u > .6), tilt=.08 * k, arms=(.7, .5 + 1.15 * k), shake=.3 * k, blink=lt - 3.)
        zi(T, t, z, (.58, -.34, .98, .8, .1), (-.38, -.24, 1.32, .4, .1), ease(seg(u, .40, .55)), yaw=.40, brows=-.2, blink=lt - 1.5)
        dolly(u, (.45, -.55, 1.15), (.10, -.45, 1.10), (.05, 2.4, .92), (.05, 2.4, .95), 24, (-.05, .05))
        return {}
    return anim
