"""FILM 33, scene 11: who stole the vapour?

Lines: 0 B so who put it out? I and the paper? | 1 Z no Burghi. it was the drought | 2 B he is the thief! and who sent him? | 3 Z the Pacific Ocean! its water got warmer than usual. the name of this: El Nino | 4 B a far-away ocean spoiled my work?! | 5 Z yes. the winds changed and the rain stayed away | 6 B and the pot had no vapour! | 7 Z well done! no vapour: no cloud, no lightning | 8 B so I am innocent! I am innocent! | 9 Z and some people feared it would never come back"""
import math
import random

try:
    import bpy
    import bronze as Z
    import cola as CO
    import godwit as P
    import kit as K
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Mental Floss"), (3, 3, "Mental Floss"), (9, 9, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_who)), dict(t0=w(1) - .3, f=live(s_dry)), dict(t0=w(2) - .3, f=live(s_thief)), dict(t0=w(3) - .3, f=live(s_pacific)),
            dict(t0=g(3, .55), f=live(s_nino)), dict(t0=w(4) - .3, f=live(s_far)), dict(t0=w(5) - .3, f=live(s_winds)), dict(t0=w(6) - .3, f=live(s_empty)),
            dict(t0=w(7) - .3, f=live(s_none)), dict(t0=w(8) - .3, f=live(s_innocent)), dict(t0=w(9) - .3, f=live(s_fear))]


from f3309_pot import tub, simmer


def sun(e=3.2, rot=(.85, -.6, 0), c=(1, .84, .56)):
    K.light("SUN", (0, 0, 20), e, c, .02, None).rotation_euler = rot


def shore(k=1., boats=True, houses=True, y0=.2):
    """The dried shore: plates of cracked mud with turned-up edges; a canoe lies on its side, houses stand on naked legs."""
    P.air("dry33", k)
    x, y = np.meshgrid(np.linspace(-9, 9, 260), np.linspace(y0, 17, 230))
    q = np.random.default_rng(4)
    c = np.stack([q.uniform(-10, 10, 620), q.uniform(-1, 18, 620)], -1)
    d1, d2 = np.full(x.shape, 9.), np.full(x.shape, 9.)
    for cx, cy in c:
        d = np.hypot(x - cx, y - cy)
        lo = d < d1
        d2 = np.where(lo, d1, np.minimum(d2, d))
        d1 = np.where(lo, d, d1)
    e = d2 - d1
    z = -.20 * np.exp(-(e / .080) ** 2) + .035 * np.exp(-((e - .13) / .07) ** 2) + .06 * CO.noise(.5 * x, .5 * y, 2)
    o = K.mesh("mud", np.stack([x, y, z], -1).reshape(-1, 3), OK.grid(260, 230), K.pbr("l_mud", (.30, .165, .065), .92, bump=.7, bscale=10, col2=(.46, .27, .11), cscale=1.2), None)
    if houses:
        L.house((-3.2, 9.5, .25), .95, .25, 0, lit=False)
        L.house((3.1, 8.6, .2), .95, -.3, 1, lit=False)
        L.house((.6, 14, .2), .95, 0, 2, lit=False)
    if boats:
        b = L.canoe(.9, 1, False)
        b.location, b.rotation_euler = (2.3, 5.4, .18), (.75, .05, .5)
    L.reeds(26, ((-6, 6), (6.5, 11)), z=0, seed=5, h=(.5, 1.1), gap=1.5)
    return o


class Dry:
    """The drought as a thief: tall and thin as a stick, striped sand suit, a mask, sponge hands, a bottle on his back that holds the vapour. set(t, ...)."""

    def __init__(self, loc=(0, 0, 0), s=1.):
        E = self.E = K.empty("dry", loc)
        E.scale = (s,) * 3
        m = self.m = K.pbr("l_dsu", (.60, .30, .085), .9, bump=.6, bscale=22)
        d = K.pbr("l_dsd", (.10, .045, .015), .9)
        self.B = B = K.empty("dbo", (0, 0, 0), E)
        for i in range(11):
            z = .66 + .075 * i
            r = .135 + .035 * math.sin(PI * i / 10)
            ring(d if i % 2 else m, B, (0, 0, z), r - .035, .048)
        cyl(m, B, (0, 0, 1.02), .115, .74)
        self.LG = [K.tube("dlg", [(q * .08, 0, .66), (q * .11, -.03, .34), (q * .10, 0, .04)], .040, d, E) for q in (-1, 1)]
        for q in (-1, 1):
            ball(O.INK(), E, (q * .11, -.07, .035), (.07, .15, .045))
        h = self.H = K.empty("dhe", (0, 0, 1.62), B)
        ball(K.pbr("l_dfa", (.68, .42, .16), .85, bump=1., bscale=9, col2=(.44, .24, .08), cscale=6), h, (0, 0, .06), (.17, .16, .235))
        ball(O.INK(), h, (0, -.045, .11), (.172, .135, .062))
        self.e = H.Eyes(h, .165, .30, gap=.13, z=.0, brow=mat("l_drw", (.08, .03, .01), .9))
        for y, *_ in self.e.e:
            y.location.z += .115
            y.location.y -= .02
        K.tube("dmo", [(-.07, -.150, -.05), (0, -.165, -.068), (.08, -.145, -.025)], .008, O.INK(), h)
        ca = K.empty("dcp", (0, 0, .24), h)
        ball(d, ca, (0, 0, .02), (.175, .175, .085))
        box(d, ca, (0, -.16, -.005), (.24, .16, .016))
        bo = K.empty("dbt", (0, .27, 1.05), B)
        gl = K.pbr("l_dgl", (.30, .60, .42), .05, coat=1., alpha=.30)
        V.lathe("dbt", [(0, -.34), (.17, -.34), (.20, -.30), (.20, .18), (.07, .32), (.07, .42), (.09, .43)], gl, bo, n=60)
        cyl(O.WOOD(1), bo, (0, 0, .45), .06, .10)
        self.V = [ball(K.pbr("l_dvp", (.92, .86, .66), .9, sss=.3), bo, (0, 0, 0), .07) for _ in range(9)]
        self.A = [K.tube("dar", [(0, 0, 0)] * 6, .036, m, B, [1.1, 1, .9, .9, .9, .9]) for _ in range(2)]
        self.S = [box(K.pbr("l_spg", (.88, .56, .08), .95, bump=2., bscale=16), B, (0, 0, 0), (.20, .11, .15), bevel=.03) for _ in range(2)]

    def set(self, t, hl=(-.42, -.18, .80), hr=(.42, -.18, .80), look=(0, 0), yaw=0., lean=0., blink=9., wide=.8, bob=0.):
        self.B.location.z, self.B.rotation_euler = .02 * math.sin(2 * t) + bob, (lean, 0, 0)
        self.H.rotation_euler = (0, .05 * math.sin(1.4 * t), yaw)
        self.e.set(look, wide, blink, -.6)
        for a, s, h, q in zip(self.A, self.S, (hl, hr), (-1, 1)):
            s0, h = np.array((q * .13, 0, 1.40)), np.array(h, float)
            A.pts(a, [tuple(s0 + (h - s0) * i / 5 + np.array((q * .10, .02, -.05)) * math.sin(PI * i / 5)) for i in range(6)])
            s.location = tuple(h - np.array((0, .02, .06)))
        for i, o in enumerate(self.V):
            a = 1.4 * t + i * 2.4
            o.location = (.09 * math.cos(a), .09 * math.sin(a), -.24 + .05 * i + .03 * math.sin(2 * t + i))


def s_who(S, T):
    """So who put it out? Burghi in the middle of cracked mud, magnifier in the claw, one last paper blows across; a fly circles; the pole lamp hangs dead."""
    shore(1.)
    sun()
    b = L.burghi()
    g = OK.glass_(None, 1.1)
    p = L.note("s33_hol.png", .46, .32)
    f = ball(O.INK(), None, (0, 0, 0), (.018, .026, .014))
    L.key(.8, (0, 2.8, 1.1))

    def anim(t, lt, u):
        bu(T, t, lt, b, -.15, 2.75, .10, z=.05, look=(.7 * math.sin(2.2 * t), .3), wide=1.1, brow=.8, tilt=.12 * math.sin(1.7 * t), arms=(1.3, 1.5), blink=lt - 1.)
        g.location, g.rotation_euler = (.42, 2.32, .92), (0, .35, .2)
        p.location = (lerp(1.7, -1.6, u), 3.7, .35 + .22 * abs(math.sin(4 * t)))
        p.rotation_euler = (1.3 + .6 * math.sin(3 * t), 1.2 * t, .5 * t)
        f.location = (-.15 + .42 * math.cos(5 * t), 2.6 + .35 * math.sin(5 * t), 1.72 + .10 * math.sin(7 * t))
        dolly(u, (.95, -1.1, .75), (.25, -.55, 1.05), (.05, 3.2, 1.05), (.0, 3.2, 1.12), 20, (.07, -.05))
        return {}
    return anim


def s_dry(S, T):
    """No Burghi. It was the drought: Ziad kneels... bends to a crack, lets dust run from the hand; the crack runs from there through the ground to the horizon."""
    shore(1.05)
    sun()
    z = L.ziad((-.42, 2.9, .04), .5)
    D = W.Dots(120, (.62, .38, .15), .05, "dst")
    q = np.random.default_rng(3).random((120, 4))
    cr = K.tube("crk", [(0, 0, 0)] * 40, .06, mat("l_crk", (.035, .014, .005), 1.), None, [1.2] + [1] * 38 + [.2])
    P0 = np.array([(.10 + .22 * math.sin(1.7 * i) + .02 * i, 2.5 + .30 * i, .012) for i in range(40)])
    L.key(.8, (0, 2.9, 1.2))

    def anim(t, lt, u):
        h = (.40, -.42, .92)
        zi(T, t, z, (*h, .3, .5), RR, 1, yaw=.15, pitch=.24, lean=.14, brows=-.2, blink=lt - .9)
        a = .5
        c = np.array((-.42 + h[0] * math.cos(a) - h[1] * math.sin(a), 2.9 + h[0] * math.sin(a) + h[1] * math.cos(a), .92))
        v = (q[:, 0] + 1.1 * t) % 1
        D.set(np.stack([c[0] + .05 * (q[:, 1] - .5) + .16 * v * v, c[1] + .05 * (q[:, 2] - .5), c[2] - .02 - .88 * v ** 1.6], -1), .010 * (.5 + q[:, 3]))
        n = 39 * ease(seg(u, .15, .9))
        A.pts(cr, [tuple(P0[min(i, int(n))] + (P0[min(39, min(i, int(n)) + 1)] - P0[min(i, int(n))]) * (n - int(n)) * (i > n)) for i in range(40)])
        dolly(u, (.55, -.3, 1.25), (.05, .1, 1.45), (.0, 3.4, .95), (.05, 4.2, 1.0), 21, (.05, -.05))
        return {}
    return anim


def s_thief(S, T):
    """He is the thief! From behind a stranded canoe the drought tiptoes: thin, masked, with sponge hands and a bottle of vapour on the back; caught in Burghi's lamp he freezes and grins."""
    shore(.9, boats=False)
    sun(2.2)
    d = Dry((0, 0, .04), 1.0)
    b = L.burghi()
    L.key(1.1, (0, 2.9, 1.2))
    sp = K.light("SPOT", (-.7, 2.1, 1.1), 0, (1, .82, .46), .06, (.7, 3.2, 1.2))
    sp.data.spot_size = .75
    sp.visible_glossy = False

    def anim(t, lt, u):
        c = lt > .95
        sp.data.energy = 160 * c
        x = lerp(1.75, .72, min(1, lt / .95))
        d.E.location.x = x
        w = 0 if c else 1
        d.set(t if not c else 0, (-.36, -.30, 1.05 + .10 * math.sin(7 * t) * w), (.36, -.30, 1.05 - .10 * math.sin(7 * t) * w), (-.6 if c else .5 * math.sin(4 * t), 0), -.35 * c, .12 * w, 9, 1.35 if c else .8, .05 * abs(math.sin(7 * t)) * w)
        bu(T, t, lt, b, -.80, 2.75, .60, z=.05, look=(.8, .2), wide=1.15, brow=-.9, tilt=.06, arms=(1.4, 1.95), blink=lt - 1.8)
        dolly(u, (-.35, -.9, 1.35), (.10, -.35, 1.35), (.05, 3, 1.05), (.05, 3, 1.15), 21, (-.05, .05))
        return {}
    return anim


def s_pacific(S, T):
    """The Pacific Ocean! The Earth, turned: the wide ocean; along the equator a tongue of water begins to glow orange: warmer than usual; far right the small lake, a pin."""
    P.air("nit33", .7)
    O.stars(260, big=1.4)(0)
    r = 2.3
    E = G.earth((0, 7.5, 1.6), r)
    M = []
    m = glow("l_nin", (1, .20, .015), .85)
    m2 = glow("l_pin", (1, .84, .30), 5.)
    w = []
    for i in range(46):
        lo = -82 - 1.55 * i
        for j in (-1, 0, 1):
            v = np.array(G.unit(lo + .7 * j, 2.9 * j * (1 - i / 60)))
            o = ball(m, E, tuple(v * 1.002), .001)
            w.append((o, i, j))
    pn = ball(m2, E, tuple(np.array(G.unit(-71.6, 9.8)) * 1.01), .018)
    K.light("AREA", (-5, -3, 6), 1500, (1, .90, .70), 3, (0, 7.5, 1.6)).visible_glossy = False

    def anim(t, lt, u):
        G.aim(E, lerp(-140, -108, ease(u)), 4)
        k = ease(seg(u, .12, .95)) * 50
        for o, i, j in w:
            s = .030 * ease(seg(k - i, 0, 5)) * (1 - .35 * (i / 46)) * (1 + .10 * math.sin(5 * t - .5 * i))
            o.scale = (max(s, 1e-4) * 1.5,) * 3
        pn.scale = (.018 * (1 + .4 * math.sin(8 * t)),) * 3
        dolly(u, (.7, -.6, 2.0), (-.3, .3, 1.7), (0, 7.5, 1.6), (.1, 7.5, 1.6), 21, (.06, -.05))
        return {}
    return anim


def s_nino(S, T):
    """The name of this: El Nino: the ocean as a big blue-green bath giant with a fever: thermometer in the mouth, forehead hot, waves of heat; Ziad in a small boat feels its brow."""
    oc = L.lake(1.1, "dsk33")
    E = K.empty("pac", (.55, 5.0, -.1))
    m = K.pbr("l_pac", (.012, .20, .16), .12, coat=1., bump=.2, bscale=4, col2=(.02, .32, .22), cscale=2)
    h = ball(m, E, (0, 0, .55), (1.25, .95, 1.10))
    hot = K.pbr("l_pht", (.62, .15, .025), .3, coat=.6, emit=(1, .22, .02), es=.25)
    for q in (-1, 1):
        ball(hot, E, (q * .72, -.66, .45), (.22, .10, .16))
    for i in range(9):
        a = lerp(.35, PI - .35, i / 8)
        K.tube("pfo", [(1.15 * math.cos(a), -.1, .75 + .9 * math.sin(a)), (1.35 * math.cos(a), -.2, .95 + 1.05 * math.sin(a)), (1.30 * math.cos(a) + .14, -.32, .98 + 1.0 * math.sin(a))], .11, m, E, [1.3, 1, .2])
    e = H.Eyes(E, .90, 1.0, gap=.42, z=.0, brow=mat("l_pab", (.02, .08, .06), .6))
    for y, *_ in e.e:
        y.location.z += .85
    th = K.empty("thm", (.22, -.95, .30), E)
    th.rotation_euler = (1.15, .35, 0)
    gl = K.pbr("l_thg", (.92, .88, .70), .1, coat=1.)
    cyl(gl, th, (0, 0, .30), .045, .75)
    ba = cyl(mat("l_thr", (.80, .12, .02), .3), th, (0, .036, .10), .020, .10)
    ball(mat("l_thr", (.80, .12, .02), .3), th, (0, 0, .70), .062)
    st = L.Wind(lambda v, j: (.55 + .32 * (j - 3) + .12 * math.sin(9 * v + j), 5.0, 1.75 + 1.2 * v), n=7, m=30, col=(1, .42, .08), es=1.4, r=.035, sp=.4, name="fev", trail=.35)
    z = L.ziad((-1.0, 3.7, .10), .75)
    c = L.canoe(.75, 1, False)
    c.location = (-1.0, 3.7, .02)
    L.key(1.3, (0, 4, 1.4))

    def anim(t, lt, u):
        oc.set(t, .05)
        E.location.z = -.1 + .06 * math.sin(1.4 * t)
        E.rotation_euler.y = .04 * math.sin(1.1 * t)
        e.set((-.5, -.1), .55, lt - 1.1, .9)
        st.set(t, 1.)
        ba.scale.z = 1 + 4.5 * ease(u)
        ba.location.z = .10 + .05 * 4.5 * ease(u)
        zi(T, t, z, (.42, -.42, 1.62, .1, .3), RR, 1, yaw=.25, pitch=.0, brows=.5, blink=lt - .9)
        c.rotation_euler = (.03 * math.sin(1.6 * t), .03 * math.sin(1.3 * t), .1)
        dolly(u, (.35, -.9, 1.35), (-.05, -.2, 1.45), (-.05, 4.4, 1.15), (.0, 4.4, 1.25), 20, (.05, -.05))
        return {}
    return anim


def s_far(S, T):
    """A far-away ocean spoiled MY work?! Burghi on the mud stretches: a telescope: longer, longer: it pulls out over the whole picture; he shakes his claw at the horizon."""
    shore(1.05, boats=False)
    sun()
    b = L.burghi()
    TU = [cyl(U.GOLD() if i % 2 else K.pbr("l_tlb", (.10, .035, .012), .6, bump=.6, bscale=30), None, (0, 0, 0), .115 - .012 * (4 - i), .52) for i in range(5)]
    L.key(.9, (0, 2.8, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .05, .55))
        sh = .05 * math.sin(22 * t) * (u > .62)
        bu(T, t, lt, b, -.85, 2.75, 1.05, z=.05 + abs(sh), look=(.9, .0), wide=1.1, brow=-.9, tilt=-.06 + sh, arms=(2.2 + 4 * sh, 1.95), blink=9)
        for i, o in enumerate(TU):
            o.location = (-.38 + (.14 + .36 * k) * i, 2.45 + .02 * i, 1.24 + .035 * i * k + .3 * sh)
            o.rotation_euler = (0, PI / 2 - .10 * k, .05)
        dolly(u, (-.65, .0, 1.35), (.15, -.95, 1.35), (-.4, 3, 1.15), (.15, 3, 1.18), 20, (-.05, .06))
        return {}
    return anim


def s_winds(S, T):
    """The winds changed, the rain stayed away: the amber silk that came in over the lake bends and turns back; a lone rain cloud with a suitcase leaves over the hills."""
    oc = L.ridgeland("dry33", 1.05, .6, (0, 13), n=(210, 180))
    sun(3.0, (.6, -.7, 0))
    K_ = [0.]

    def path(v, j):
        y = lerp(1.0, 13., v)
        b = K_[0]
        tn = 4.5 + .35 * (j % 5)
        x = .22 * (j - 11)
        if y > tn:
            d = y - tn
            y = lerp(y, tn + 1.2 * math.sin(min(PI, d * .8)) - max(0, d - 2.2), b)
            x = x + b * (.9 + .5 * (j % 3)) * min(2.4, d) * (1 if j % 2 else -1)
        return (x, y, .45 + .12 * (j % 6) + .12 * math.sin(6 * v + j))
    wi = L.Wind(path, n=24, m=44, col=(1, .60, .14), es=1.1, r=.045, sp=.35, name="trn")
    c = K.empty("rcl", (0, 0, 0))
    m = K.pbr("l_rcl", (.30, .33, .25), .95, bump=.4, bscale=5, col2=(.42, .44, .32), cscale=2)
    q = random.Random(3)
    for i in range(22):
        ball(m, c, (q.uniform(-.55, .55), q.uniform(-.25, .25), q.uniform(-.08, .22)), q.uniform(.17, .30))
    e = H.Eyes(c, .46, .62, gap=.26, z=.10, brow=mat("l_rcb", (.10, .11, .07), .8))
    box(U.TERRA(), c, (.62, -.22, -.42), (.36, .14, .26), bevel=.03)
    K.tube("sut", [(.52, -.22, -.29), (.55, -.22, -.20), (.69, -.22, -.20), (.72, -.22, -.29)], .014, O.INK(), c)
    K.light("AREA", (-3, 1, 6), 420, (1, .84, .58), 2, (0, 7, 2)).visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .015)
        K_[0] = ease(seg(u, .12, .50))
        wi.set(t)
        c.location = (lerp(-.4, 2.7, ease(u)), 7.0, 2.6 + .10 * math.sin(2 * t) + .5 * u)
        c.rotation_euler.z = .25
        e.set((.6 if u > .3 else 0, -.1), .7, lt - 1.2, .8)
        dolly(u, (-.7, -1.9, 2.5), (.3, -1.2, 2.9), (0, 7, 1.6), (.35, 7, 1.9), 21, (-.06, .05))
        return {}
    return anim


def s_empty(S, T):
    """And the pot had no vapour! Burghi's copper pot stands on the mud; he looks in, holds it upside down: one single pebble and a dry fish bone fall out: clink."""
    shore(1.05, boats=False)
    sun()
    E, w = tub((0, 0, 0), .62, wat=False)
    b = L.burghi()
    pb = ball(mat("l_pbl", (.30, .24, .15), .7), None, (0, 0, -5), (.045, .04, .035))
    fb = K.empty("fbn", (0, 0, -5))
    K.tube("fbn", [(-.14, 0, 0), (.12, 0, 0)], .010, U.CREAM(), fb)
    for i in range(5):
        K.tube("fbn", [(-.09 + .042 * i, 0, -.05 + .004 * i), (-.08 + .042 * i, 0, 0), (-.09 + .042 * i, 0, .05 - .004 * i)], .006, U.CREAM(), fb)
    ball(U.CREAM(), fb, (.15, 0, 0), (.05, .015, .04))
    L.key(.9, (0, 2.8, 1.))

    def anim(t, lt, u):
        k = ease(seg(u, .28, .52))
        sh = .05 * math.sin(24 * t) * (.52 < u < .85)
        E.location = (.32, 2.75, lerp(.06, 1.42, k) + sh)
        E.rotation_euler = (0, 2.75 * k, 0)
        bu(T, t, lt, b, -.55, 2.8, .55, z=.05, look=(.8, lerp(-.5, .6, k)), wide=1.15, brow=.9, tilt=lerp(.14, -.05, k), nod=.25 * (1 - k), arms=(1.6 + .9 * k, 1.5 + 1.0 * k), blink=lt - .8)
        for o, x, d in ((pb, .42, .56), (fb, .56, .64)):
            v = max(0, u - d) * T_
            z = 1.05 - 4.9 * v * v
            o.location = (x, 2.45, max(.07, z)) if u > d else (0, 0, -5)
        fb.rotation_euler = (0, 3 * u, .6)
        dolly(u, (.55, -.7, 1.25), (.05, -.25, 1.05), (.0, 2.9, .85), (.05, 2.9, .92), 20, (.05, -.05))
        return {}
    T_ = max(1.5, T.we(6) - T.w(6) + .3)
    return anim


def s_none(S, T):
    """No vapour: no cloud, no lightning: a row of three big dominoes, each with a cut picture: puff, cloud, bolt: Ziad tips the first: clack, clack, clack."""
    shore(1.05, boats=False)
    sun()
    z = L.ziad((-1.05, 3.1, .04), .25)
    D_ = []
    m = K.pbr("l_dom", (.10, .040, .014), .35, coat=.8, bump=.2, bscale=20)
    pf = K.pbr("l_puf", (.90, .84, .66), .95, sss=.3)
    for i in range(3):
        e = K.empty("dmn", (-.35 + .52 * i, 2.85, .05))
        e.rotation_euler.z = .95
        k = K.empty("dmk", (.05, 0, 0), e)
        box(m, k, (-.05, 0, .50), (.10, .66, 1.0), bevel=.03)
        f = K.empty("dmf", (-.115, 0, .52), k)
        f.rotation_euler.z = -PI / 2
        if i == 0:
            for a in range(4):
                K.tube("dvp", [(-.15 + .10 * a + .035 * math.sin(3 * v), 0, -.22 + .44 * v) for v in np.linspace(0, 1, 9)], .020, pf, f)
        elif i == 1:
            for x, zz, r in ((-.15, -.05, .10), (0, .03, .15), (.15, -.04, .11), (.05, -.08, .10), (-.06, -.09, .10)):
                ball(pf, f, (x, 0, zz), (r, .03, r))
        else:
            o = K.mesh("dbl", [(x, y, zz) for y in (-.012, .012) for x, zz in ((.02, .28), (.15, .28), (.05, .06), (.14, .07), (-.10, -.30), (-.02, -.03), (-.12, -.04))], [tuple(range(7)), tuple(range(13, 6, -1))] + [(i_, (i_ + 1) % 7, 7 + (i_ + 1) % 7, 7 + i_) for i_ in range(7)], glow("l_dbo", (1, .70, .16), 2.5), f)
        D_.append(k)
    L.key(1., (0, 3, 1.1))

    def anim(t, lt, u):
        h = ease(seg(u, .12, .30))
        for i, k in enumerate(D_):
            a = seg(u, .30 + .16 * i, .48 + .16 * i) ** 2
            k.rotation_euler.y = (1.10 if i < 2 else 1.5) * a
        H.power(bpy.data.materials["l_dbo"], 2.5 * (1 - seg(u, .74, .80)))
        zi(T, t, z, (lerp(.35, .50, h), lerp(-.30, -.46, h), lerp(1.0, 1.02, h), .1, .7), RR, 1, yaw=.30, pitch=.12, brows=.6, blink=lt - 1.2)
        dolly(u, (-.35, -.65, 1.45), (.10, -.10, 1.35), (-.15, 3, .95), (.05, 3, .85), 21, (-.05, .05))
        return {}
    return anim


def s_innocent(S, T):
    """I am innocent, I am innocent! Burghi rides circles and figures of eight in the dust, arms high, dust behind the wheel, cap thrown up and caught."""
    shore(1.1, boats=False)
    sun()
    b = L.burghi()
    D = W.Dots(150, (.62, .40, .17), .04, "dsw")
    q = np.random.default_rng(3).random((150, 4))
    cp = bpy.data.objects["kcp"]
    z0 = cp.location.z
    L.key(.8, (0, 3.2, 1.2))

    def pos(t):
        return 1.0 * math.sin(2.1 * t), 3.6 + .55 * math.sin(4.2 * t)

    def anim(t, lt, u):
        x, y = pos(lt)
        x1, y1 = pos(lt + .05)
        r = math.atan2(x1 - x, -(y1 - y))
        bu(T, t, lt, b, x, y, .55 * math.sin(r), z=.05 + .06 * abs(math.sin(8 * t)), look=(0, .3), wide=1.3, brow=.9, tilt=.18 * math.cos(2.1 * lt), arms=(2.5 + .2 * math.sin(11 * t), 2.5 - .2 * math.sin(11 * t)), blink=lt - 1.3)
        cp.location.z = z0 + max(0, .95 * math.sin(PI * ((lt / 1.1) % 1)))
        cp.rotation_euler.z = 2 * PI * ((lt / 1.1) % 1)
        v = q[:, 0]
        X = np.array([(*pos(lt - .9 * a), 0) for a in v])
        X = X + np.stack([.12 * (q[:, 1] - .5) * (1 + 3 * v), .12 * (q[:, 2] - .5) * (1 + 3 * v), .06 + .30 * v * q[:, 3]], -1)
        D.set(X, (.02 + .05 * v) * (1 - v) * (lt > .9 * v))
        dolly(u, (-.75, -1.1, 1.05), (.55, -.8, 1.25), (0, 3.5, 1.1), (0, 3.5, 1.2), 20, (-.07, .07))
        return {}
    return anim


def s_fear(S, T):
    """Some people feared it would never come back: evening on the dry shore: the people of the stilt village sit on a long stranded trunk, seen from the side, all look at the same empty sky; Ziad stands behind them."""
    P.air("dsk33", .95)
    x, y = np.meshgrid(np.linspace(-9, 9, 160), np.linspace(.2, 16, 140))
    K.mesh("mu2", np.stack([x, y, .06 * CO.noise(.6 * x, .6 * y, 2) + .02 * CO.noise(3 * x, 3 * y, 5)], -1).reshape(-1, 3), OK.grid(160, 140), K.pbr("l_mu2", (.20, .105, .040), .95, bump=1.2, bscale=7, col2=(.32, .18, .07), cscale=1.5), None)
    K.tube("trk", [(-1.9, 3.6, .28), (-.6, 3.5, .32), (.7, 3.55, .30), (1.9, 3.7, .24)], .20, O.WOOD(1), None, [1.2, 1, .95, .7])
    pp = [folk(k, (x_, 3.42, .10), .55, s) for k, x_, s in (("sailor", -1.45, .84), ("clerk2", -.75, .80), ("mason", -.05, .86), ("captain", .62, .84))]
    hn = L.hen((1.25, 3.6, .46), .5, 1.)
    z = L.ziad((1.35, 4.35, .05), .35)
    L.reeds(30, ((-6, 6), (7, 10)), z=0, seed=5, h=(.5, 1.2), gap=1.)
    L.key(1.0, (0, 3.5, 1.1))

    def anim(t, lt, u):
        for i, F in enumerate(pp):
            F.B.rotation_euler = (-.05, .03 * math.sin(1.1 * t + i), 0)
            F.H.rotation_euler = (-.28 - .05 * math.sin(.8 * t + 2 * i), 0, .1 * math.sin(.6 * t + i))
        zi(T, t, z, (.20, -.24, .92, .1, .2), (-.20, -.24, .92, .1, .2), 1, yaw=.25, pitch=-.16, brows=.5, blink=lt - 1.)
        dolly(u, (-1.5, -.6, 1.0), (.6, -.9, 1.4), (-.3, 3.6, 1.0), (.25, 4, 1.35), 21, (-.05, .05))
        return {}
    return anim
