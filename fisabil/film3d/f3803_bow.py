"""FILM 38, scene 3: the bow and the lock.

Lines: 0 B his arm is thin as a pen! where are the muscles? | 1 Z good question. this speed is greater than muscles can do | 2 B so he cheats! | 3 Z no, an engineer: in his arm a spring and a lock | 4 B like my cupboard door? | 5 Z like bow and arrow! he pulls slowly, then locks | 6 B and then? and then?! | 7 Z then he opens the lock, all at once | 8 B help! where is my head? | 9 Z ten metres away. you were the arrow!"""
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
SOURCES = [(1, 1, "Duke University"), (3, 3, "Duke University"), (7, 7, "Duke University")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_thin)), dict(t0=w(1) - .3, f=live(s_muscle)), dict(t0=w(2) - .3, f=live(s_cheat)), dict(t0=w(3) - .3, f=live(s_inside)),
            dict(t0=w(4) - .3, f=live(s_cupboard)), dict(t0=w(5) - .3, f=live(s_bow)), dict(t0=w(6) - .3, f=live(s_then)), dict(t0=w(7) - .3, f=live(s_open)),
            dict(t0=w(8) - .3, f=live(s_head)), dict(t0=w(9) - .3, f=live(s_arrow))]


def shop(seed=1, k=1.):
    """Inside the arm: a workshop with walls of shell; ribs of amber, brass wheels, tight ropes."""
    bb = water("amb38", 1.2, start=9, far=30, seed=seed, rays=False, bub=20)
    m = mat("p_wal", (.40, .17, .040), .55, coat=.4, bump=.5, bscale=9, col2=(.56, .30, .080), cscale=2.2, sss=.1)
    n, h = 90, 60
    v = [((3.1 + .10 * math.sin(14 * j / h * PI)) * math.cos(PI * i / n * 1.06 - .10), -3 + 10 * j / h, .2 + (3.0 + .10 * math.sin(14 * j / h * PI)) * math.sin(PI * i / n * 1.06 - .10)) for j in range(h) for i in range(n)]
    K.mesh("wal", v, OK.grid(n, h), m)
    K.mesh("bck", [(-4, 7, -1), (4, 7, -1), (4, 7, 4), (-4, 7, 4)], [(0, 1, 2, 3)], m)
    box(O.WOOD(1), None, (0, 2.5, -.03), (7, 11, .06))
    for i in range(5):
        y = -.5 + 1.6 * i
        K.tube("rib", [(3.02 * math.cos(a), y, .2 + 2.9 * math.sin(a)) for a in np.linspace(-.05, PI + .05, 13)], .085, mat("p_amr", (.86, .46, .10), .3, coat=.9, sss=.2), None)
    G_ = [R_gear((-2.35, 5.2, 1.5), .62, 1), R_gear((-1.62, 5.35, .72), .40, -1.5), R_gear((2.35, 5.2, 1.7), .55, 1.2)]
    J = [R.jelly((s * 1.75, 3.8, 2.35), .26, 24, seed=i, n=7) for i, s in enumerate((-1, 1))]
    key(.75 * k, (0, 2.6, .9))
    for x, e, c in ((-1.15, 95, (1, .84, .58)), (1.5, 45, (.95, 1, .74))):     # inside the arch: faces in full light
        K.light("AREA", (x, -.75, 1.75), e * k, c, .9, (0, 2.6, .85)).visible_glossy = False

    def f(t, sp=1.):
        bb(t)
        for j in J:
            j(t)
        for g, q in G_:
            g.rotation_euler.y = .5 * q * t * sp
    return f


def R_gear(loc, r, sp):
    E = K.empty("grr", loc)
    Z.gear(r, 26, E, (0, 0, 0), None, .09, 5, rot=(PI / 2, 0, 0))
    return E, sp


class Bow:
    """The bow of the arm: a saddle of amber that bends, a rope, a big brass latch. set(pull 0..1, latch 0 open..1 shut)."""

    def __init__(self, loc=(0, 3.2, 0), s=1.):
        E = self.E = K.empty("bow", loc)
        E.scale = (s,) * 3
        self.m = mat("p_sad", (.92, .42, .055), .22, coat=1., sss=.25, emit=(1, .36, .03), es=.08)
        self.n, self.w = 60, 12
        self.o = K.mesh("sad", np.zeros((self.n * self.w, 3)), OK.grid(self.w, self.n), self.m, E)
        self.o.modifiers.new("t", "SOLIDIFY").thickness = .09
        self.r = K.tube("rop", [(0, 0, 0)] * 3, .022, mat("p_rop", (.66, .30, .055), .8, bump=.8, bscale=60), E)
        box(O.WOOD(0), E, (0, .12, .18), (.30, .30, .36), bevel=.03)
        self.L = K.empty("lat", (.42, -.02, .30), E)
        box(R.GOLD(), self.L, (0, 0, .24), (.13, .16, .52), bevel=.03)
        box(R.GOLD(), self.L, (-.11, 0, .45), (.26, .16, .12), bevel=.03)
        ball(IRON(), self.L, (0, -.09, 0), (.07, .04, .07))

    def tips(self, p):
        return .98 - .22 * p, .30 + .62 * p

    def set(self, p, latch=0., t=0., shake=0.):
        X, dz = self.tips(p)
        v = []
        for i in range(self.n):
            q = -1 + 2 * i / (self.n - 1)
            z = .62 + (1 - q * q) * -.10 + abs(q) ** 2 * (.62 - .75 * p) * 1.0 + shake * .03 * math.sin(60 * t + 5 * q)
            for j in range(self.w):
                a = -1 + 2 * j / (self.w - 1)
                v.append((q * X, a * .16 * (1 - .45 * q * q), z - .10 * a * a))
        A.put(self.o, v)
        zt = .62 + (.62 - .75 * p)
        A.pts(self.r, [(-X, 0, zt), (0, 0, lerp(zt, .30 + .0 * p, p)), (X, 0, zt)])
        self.L.rotation_euler = (0, .95 * (1 - latch), 0)
        OK.ES(self.m, .06 + .55 * p)
        return Vector((0, 0, lerp(zt, .30, p))) * self.E.scale.x + self.E.location


def s_thin(S, T):
    """Thin as a pen: Burghi measures the champion's arm with a pencil: it is thinner; the champion's picture as a wooden model on a table; a magnifying glass."""
    bb = water("lag38", 1., seed=1)
    R.floor(seed=1)
    R.reef(34, ((-7, 7), (5, 9), 0), 1, (.9, 1.9))
    key(.95, (0, 2.3, .8))
    R.rock((.42, 2.35, .05), (.95, .62, .46), 4)
    c = Champ("champ", 1.05)
    b = R.burghi()
    pc = K.empty("pnc", (0, 0, 0))
    cyl(mat("p_pnc", (.88, .52, .04), .4, coat=.6), pc, (0, 0, 0), .026, .46, n=6)
    K.prim("cone", "pnc", mat("p_pn2", (.80, .60, .34), .7), pc, loc=(0, 0, .26), radius1=.026, radius2=.006, depth=.07, vertices=6)
    cyl(mat("p_pn3", (.52, .06, .02), .6), pc, (0, 0, -.25), .027, .05)

    def anim(t, lt, u):
        bb(t)
        c.pose(t, (.42, 2.30, .40), -.35, rear=.55, curl=.1, wide=.8, look=(-.8, -.1), eyes=((-.8, -.2), (.4 * math.sin(2 * t), .4)), fists=((-.34, -.12, .06), (.12, -.17, .02)), blink=lt - 1.)
        k = ease(seg(u, .08, .35))
        bu(T, t, lt, b, lerp(-1.2, -.68, k), 2.35, -.65, z=.02, look=(.8, .1), wide=1.2, brow=-.4, tilt=.14 * math.sin(2 * t), nod=.05, arms=(.8, 1.75), blink=lt - 2.4)
        pc.location, pc.rotation_euler = (lerp(-.62, -.02, k), 1.78, 1.03), (.1, .35 + .08 * math.sin(3 * t), 0)
        dolly(u, (.55, -.55, 1.1), (-.05, -.35, 1.05), (-.10, 2.2, .85), (.0, 2.2, .90), 24, (-.05, .05))
        return {}
    return anim


def s_muscle(S, T):
    """Greater than any muscle: a strong man's bench: a huge red-brown fish with big arms pulls a rope with a stone; the champion with a thin arm beside him: snap: his stone is gone over the reef."""
    bb = water("day38", 1., seed=2)
    R.floor(seed=2)
    R.reef(40, ((-7, 7), (5, 9), 0), 2, (.9, 1.9))
    key(.95, (0, 2.6, .8))
    f_ = R.fan((.60, .20, .040), 0)
    f_.location, f_.scale = (.10, 3.2, .20), (1.25,) * 3
    am = [K.tube("mus", [(0, 0, 0)] * 3, .15, mat("p_fn0", (.60, .20, .04), .4), None, [.7, 1.3, .6]) for _ in (0, 1)]
    st = R.rock((0, 0, 0), (.42, .30, .32), 3)
    s2 = R.rock((0, 0, 0), (.42, .30, .32), 5)
    c = Champ("champ", .95)
    z = R.ziad((-1.35, 2.35, 0), .55)
    pf = R.puff()

    def anim(t, lt, u):
        bb(t)
        q = .5 + .5 * math.sin(3 * t)
        f_.rotation_euler = (0, .03 * math.sin(20 * t) * q, 0)
        st.location = (.10, 2.55, .25 + .16 * q)
        for i, o in enumerate(am):
            s = 1 if i else -1
            A.pts(o, [(.10 + s * .42, 3.15, .82), (.10 + s * .72, 2.80, .60 + .10 * q), (.10 + s * .34, 2.55, .28 + .16 * q)])
        h = .55
        k = seg(u, h, h + .22)
        s2.location = (1.60 + 3.5 * k, 2.35 + 2.0 * k, .28 + 5.2 * k * (1.25 - k))
        s2.rotation_euler = (4 * k, 7 * k, 0)
        p = 1 - seg(u, h, h + .12) if u > h else 0
        c.pose(t, (1.10, 2.35, 0), PI / 2 - .25, rear=.5, wide=.7, look=(0, .3 * (u > h)), fists=jab(p, 1, .35), blink=lt - 1.3)
        pf((1.5, 2.35, .02), seg(u, h, h + .3), .8)
        zi(T, t, z, (.56, -.26, 1.15, .6, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .22)), yaw=.40, brows=.7, blink=lt - 1.8)
        dolly(u, (-.75, -1.05, 1.0), (.35, -1.15, 1.05), (-.05, 2.8, .80), (.18, 2.8, .92), 21, (.05, -.05))
        return {}
    return anim


def s_cheat(S, T):
    """So he cheats! Burghi as a referee with a whistle, a big orange card high in his claw, dances round the champion; who looks left with one eye and right with the other."""
    f = arena_(3, 50)
    c = Champ("champ", 1.1)
    b = R.burghi()
    cd = box(mat("p_crd", (.92, .34, .025), .6), None, (0, 0, 0), (.17, .012, .25), bevel=.006)

    def anim(t, lt, u):
        f(t, .6)
        a = lerp(2.7, 3.9, ease(u))
        x, y = .25 + 1.05 * math.cos(a), 2.75 + .7 * math.sin(a)
        bu(T, t, lt, b, x, y, .45, z=.08 + .05 * abs(math.sin(7 * t)), look=(.8, 0), wide=1.1, brow=-1., tilt=.08 * math.sin(7 * t), arms=(1.0, 2.6), blink=lt - .9)
        cd.location, cd.rotation_euler = (x + .30, y - .25, 1.52 + .03 * math.sin(7 * t)), (0, .1 * math.sin(7 * t), .2)
        c.pose(t, (.62, 2.95, .08), -.15, rear=.6, curl=.1, wide=1., eyes=((-.9, .1), (.9, .2)), fists=((-.20, -.13, -.10), (.20, -.13, -.10)), brow=-.4, blink=lt - 1.2)
        dolly(u, (.35, -.55, .85), (-.05, -.75, .95), (.05, 2.8, .85), (.10, 2.8, .92), 23, (-.06, .06))
        return {}
    return anim


def arena_(seed, n):
    bb = water("lag38", 1., seed=seed)
    R.floor(seed=seed)
    ar, cr = R.arena((0, 3.0, 0), 1.55, True, seed=seed), R.stands(n, 4.6, seed)
    key(.62, (0, 2.9, .8))

    def f(t, joy=.3):
        bb(t)
        ar(t)
        cr(t, joy)
    return f


def s_inside(S, T):
    """An engineer: we fly into the arm: a hall of amber ribs, brass wheels; in the middle the bent saddle, beside it the latch, tall as a door; Ziad lays his hand on it."""
    f = shop(4)
    w = Bow((.38, 3.3, 0), 1.25)
    z = R.ziad((-1.0, 2.75, 0), .55)

    def anim(t, lt, u):
        f(t)
        w.set(.15 + .06 * math.sin(2 * t), .0 + ease(seg(u, .62, .72)), t)
        zi(T, t, z, (.56, -.22, 1.15 + .10 * math.sin(1.5 * t), .5, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .12, .32)), yaw=.42, brows=.8, blink=lt - 2.)
        dolly(ease(u), (.25, -3.4, 1.6), (.12, -.75, 1.1), (0, 3.4, 1.2), (-.05, 3.2, .98), 21, (.18, -.03))
        return {}
    return anim


def s_cupboard(S, T):
    """Like my cupboard door? Burghi beside his own crooked cupboard: he locks it, the door falls off, out rolls a mountain of screws."""
    bb = water("amb38", 1.3, seed=5, rays=False, bub=16)
    box(O.WOOD(1), None, (0, 3, -.03), (12, 10, .06))
    box(mat("p_wl2", (.16, .20, .080), .9, bump=.3, bscale=20), None, (0, 4.6, 2), (12, .1, 5))
    key(1., (0, 2.6, .8))
    w = O.WOOD(0)
    box(w, None, (.62, 3.9, .80), (1.02, .06, 1.60))
    for x in (.12, 1.12):
        box(w, None, (x, 3.65, .80), (.05, .52, 1.60), bevel=.01)
    for z in (.03, .55, 1.06, 1.60):
        box(w, None, (.62, 3.65, z), (1.02, .52, .04), bevel=.008)
    D = K.empty("cpd", (1.12, 3.38, .02))
    box(mat("p_cpd", (.62, .26, .05), .5, coat=.4, bump=.3, bscale=12), D, (-.50, 0, .79), (.98, .045, 1.56), bevel=.012)
    ring(R.GOLD(), D, (-.86, -.05, .80), .045, .010, (PI / 2, 0, 0))
    b = R.burghi()
    q = random.Random(4)
    SC = [(V_screw(.55), Vector((.62 + q.uniform(-.42, .42), 3.55, q.choice((.62, 1.12)) + .05)), Vector((q.uniform(-1.3, .9), q.uniform(-1.7, -.5), 0)), q.random()) for _ in range(46)]

    def anim(t, lt, u):
        bb(t)
        h = .50
        k = seg(u, h, h + .13)
        D.rotation_euler = (1.45 * k * k, 0, .55 * (1 - ease(seg(u, .10, .30))))
        for o, p, v, r in SC:
            g = max(0, (u - h - .06 - .10 * r) * 2.6)
            e = min(1, g * 2)
            o.location = (p.x + v.x * e, p.y + v.y * e, max(.05 + .05 * r, p.z - 5 * g * g))
            o.rotation_euler = (r * 6 + 5 * e, 1.2, 9 * r + 4 * e)
        bu(T, t, lt, b, -.45 - .25 * k, 2.95, -.45 - .3 * k, z=.02, look=(.7, .0 - .5 * k), wide=.9 + .6 * k, brow=.7, tilt=.05, arms=(.8, 1.5 + .5 * k), blink=lt - .8)
        dolly(u, (-.45, -.35, 1.15), (.15, -.65, 1.1), (.12, 3.2, .85), (.12, 3.1, .75), 23, (.04, -.05))
        return {}
    return anim


def V_screw(s=1.):
    """A screw: head with a slot, a turning thread."""
    E = K.empty("scw", (0, 0, 0))
    E.scale = (s,) * 3
    m = mat("p_scw", (.90, .58, .20), .28, .95)
    cyl(m, E, (0, 0, .10), .055, .030, bevel=.006, n=28)
    cyl(m, E, (0, 0, .0), .022, .19, n=20)
    box(O.INK(), E, (0, 0, .116), (.085, .014, .006), bevel=0)
    K.tube("scw", [(.026 * math.cos(a), .026 * math.sin(a), .075 - .0085 * a) for a in np.linspace(0, 19, 50)], .006, m, E)
    o, _ = K.fuse(E)
    o.parent = None
    return o


def s_bow(S, T):
    """Like a bow: slowly he pulls: the wheels turn, the rope comes down, the saddle glows; Burghi has sat down on the rope; the latch falls: clack."""
    f = shop(6)
    w = Bow((.25, 3.3, 0), 1.35)
    b = R.burghi()
    z = R.ziad((-1.32, 2.85, 0), .60)

    def anim(t, lt, u):
        p = ease(seg(u, .10, .72))
        c = ease(seg(u, .80, .86))
        f(t, 1 + 2 * (u < .75))
        s = w.set(p, c, t)
        bu(T, t, lt, b, s.x, s.y - .06, .05, z=s.z + .05, look=(.5 * math.sin(2 * t), -.4), wide=1.1, brow=.5, tilt=.05 * math.sin(3 * t), arms=(1.2, 1.2), blink=lt - 2.1)
        zi(T, t, z, (.50, -.28, 1.30 - .35 * p, .4, .1), (-.36, -.28, 1.30 - .35 * p, .4, .1), ease(seg(u, .03, .2)), yaw=.42, brows=.6, blink=lt - 1.6)
        dolly(u, (.65, -.95, 1.35), (.10, -1.15, 1.10), (0, 3.2, 1.15), (-.05, 3.2, 1.0), 21, (-.05, .05))
        return {}
    return anim


def s_then(S, T):
    """And then? and then?! Burghi's face over the tight rope: it hums, everything trembles; his eyes go from the latch to us."""
    f = shop(7)
    w = Bow((.0, 3.3, 0), 1.35)
    b = R.burghi()

    def anim(t, lt, u):
        f(t, .1)
        s = w.set(1 + .01 * math.sin(50 * t), 1, t, .6)
        bu(T, t, lt, b, s.x, s.y - .10, .05, z=s.z + .05 + .006 * math.sin(43 * t), look=(.9 if u < .45 else -.1, -.1), wide=1.5, brow=1., arms=(1.6, 1.6), shake=1., blink=9)
        dolly(ease(u), (.55, .55, 1.65), (.10, .95, 1.42), (.10, 3.2, 1.22), (.0, 3.2, 1.36), 23, (.08, -.08))
        return {}
    return anim


def s_open(S, T):
    """He opens the lock, all at once: Ziad's finger touches the latch: click; the saddle snaps, the rope whips up, a hole in the roof of light: Burghi is gone; only his bow tie turns in the water."""
    f = shop(8)
    w = Bow((.30, 3.3, 0), 1.35)
    b = R.burghi(bow=False)
    z = R.ziad((-.88, 2.95, 0), .60)
    D = R.W.Dots(160, (.98, .84, .50), .6, "tr")
    q = np.random.default_rng(4).normal(size=(160, 3))
    E = K.empty("bwt", (0, 0, 0))
    m = mat("p_bow", (.95, .46, .035), .4, coat=.7)
    for s in (-1, 1):
        ball(m, E, (s * .072, 0, 0), (.072, .024, .048), (0, s * .18, 0))
    ball(m, E, (0, -.01, 0), (.024, .022, .026))

    def anim(t, lt, u):
        h = .58
        g = max(0, u - h)
        o = seg(u, h, h + .015)
        f(t, .2 + 8 * (g > 0))
        s = w.set((1 - o) + (.10 * math.exp(-14 * g) * math.sin(160 * g) if g else 0), 1 - o, t, .5 * math.exp(-9 * g))
        zz = s.z + .05 if g <= 0 else .55 + 30 * g
        bu(T, t, lt, b, .30, 3.22, .05, z=zz if zz < 9 else 50, look=(-.5, 0), wide=1.5, brow=1., arms=(1.6 + (.9 if g else 0),) * 2, blink=9)
        a = np.linspace(0, 1, 160)
        k = min(1, g * 9)
        D.set(np.stack([.30 + .16 * q[:, 0], 3.2 + .10 * q[:, 1], .5 + 3.4 * a * k + .1 * q[:, 2]], -1), (.008 + .016 * np.abs(q[:, 2])) * k * math.exp(-5 * g))
        E.location = (.30 + .15 * math.sin(3 * g * 6), 2.95, 1.15 - .8 * g) if g > .01 else (0, 0, -9)
        E.rotation_euler = (3 * g * 6, 9 * g * 3, 0)
        zi(T, t, z, (.60, -.22, 1.02, .8, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .30, .52)), yaw=.45, pitch=-.25 * seg(u, h + .05, h + .15), brows=.9, blink=lt - 1.2)
        dolly(u, (.55, -.85, 1.05), (.10, -1.25, 1.10), (0, 3.2, 1.05), (.05, 3.2, 1.25), 21, (-.04, .05))
        return {}
    return anim


def s_head(S, T):
    """Help, where is my head? Far away Burghi sticks head first in the sand, his wheel turns in the air; small fish look."""
    bb = water("day38", 1., seed=9)
    R.floor(seed=9, amp=.3)
    R.reef(44, ((-7, 7), (4.4, 9), 0), 9, (.9, 1.9))
    key(1., (0, 2.6, .8))
    b = R.burghi()
    pf = R.puff(60)
    R.rock((.10, 2.60, -.05), (.62, .5, .13), 3, (.40, .31, .15), (.44, .34, .165), rough=.12)
    cr = R.crowd(lambda i, r: (((-1.25, -.95, 1.05, 1.45, 1.2)[i], (2.7, 3.3, 2.9, 3.4, 2.2)[i], .12), (.6, .3, -.6, -.4, -.9)[i]), 5, (.36, .46), 4)

    def anim(t, lt, u):
        bb(t)
        cr(t, .25)
        k = seg(u, .0, .07)
        bu(T, t, lt, b, .10, 2.6, .4, z=0, look=(0, 0), wide=1.5, arms=(.4 + .5 * math.sin(9 * t), .4 - .5 * math.sin(9 * t)), blink=9)
        b.location = (.10, 2.6, lerp(3.4, 1.22, k) + .02 * math.sin(8 * t))
        b.rotation_euler = (PI + .10 * math.sin(6 * t), .12 * math.sin(5 * t), .4)
        pf((.10, 2.55, .05), seg(u, .05, .55), 1.2)
        dolly(u, (-.65, -.45, .65), (.25, -.35, .95), (.05, 2.6, .80), (.05, 2.6, .72), 23, (.07, -.06))
        return {}
    return anim


def s_arrow(S, T):
    """You were the arrow! Ziad comes swimming up along a row of ten little flags in the sand; at the end the wheel in the air; he laughs, gives him his bow tie back."""
    bb = water("lag38", 1.1, seed=10)
    R.floor(seed=10, amp=.3)
    R.reef(40, ((-7, 7), (5.6, 10), 0), 10, (.9, 1.9))
    key(.9, (0, 2.6, .8))
    for i in range(10):
        x, y = -2.5 + .33 * i, 4.1 - .13 * i
        cyl(O.WOOD(1), None, (x, y, .22), .010, .46)
        K.mesh("flg", [(x, y, .44), (x + .17, y, .38), (x, y, .31)], [(0, 1, 2)], mat("p_flg%d" % (i % 2), ((.88, .32, .03), (.90, .62, .10))[i % 2], .7), None, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .008
    b = R.burghi(bow=False)
    R.rock((1.0, 2.75, -.05), (.55, .45, .13), 3, (.40, .31, .15), (.44, .34, .165), rough=.12)
    z = R.ziad((0, 2.85, 0), .25)

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .0, .35))
        z.location.x = lerp(-1.5, -.10, k)
        z.location.z = .10 * abs(math.sin(5 * t)) * (k < 1)
        zi(T, t, z, (.52, -.26, .98, .6, .1), (-.38, -.24, 1.20, .5, .1), ease(seg(u, .25, .45)), yaw=.30, tilt=.05 * math.sin(5 * t), brows=.9, blink=lt - 1.7)
        bu(T, t, lt, b, 1.0, 2.75, .3, z=0, wide=1.4, arms=(.5 + .3 * math.sin(6 * t), .5 - .3 * math.sin(6 * t)), blink=9)
        b.location = (1.0, 2.75, 1.22)
        b.rotation_euler = (PI + .06 * math.sin(4 * t), .08 * math.sin(3 * t), .3)
        dolly(u, (-.95, -.75, 1.05), (.35, -.95, 1.0), (-.25, 3.0, .85), (.30, 2.9, .88), 21, (-.05, .05))
        return {}
    return anim
