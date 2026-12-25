"""FILM 45, scene 5: ice is hard, and a coward.

Lines: 0 Z and in the secret cold store the scientists tried ice! | 1 B it looks strong! I shall knock on it gently! | 2 Z stop Burghi! do not touch it! | 3 B I did not touch it! I swear I did not! | 4 Z ice is hard... but it is brittle! | 5 B and how can it be hard and brittle? | 6 Z a small crack begins... and runs through it without stopping! | 7 B like the crack in glass! | 8 Z so who rides in a ship of glass?"""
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
    from lake import rowboat
    from milpa import glow
    from post import CREAM, INK, LEATHER
    import strata as S0
    import taxi as T0
    import iceship as D0
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_store)), dict(t0=w(1) - .3, f=live(s_tap)), dict(t0=w(2) - .3, f=live(s_crack)), dict(t0=w(3) - .3, f=live(s_heap)),
            dict(t0=w(4) - .3, f=live(s_hard)), dict(t0=w(5) - .3, f=live(s_lifter)), dict(t0=w(6) - .3, f=live(s_run)), dict(t0=w(7) - .3, f=live(s_glass)),
            dict(t0=w(8) - .3, f=live(s_glassship))]


class Crack:
    """A crack that grows along a zig-zag with side twigs. put(k) 0..1. face: pts lie in that plane already."""

    def __init__(self, pts, m=None, r=.012, seed=1, par=None, twigs=5, axis=1):
        g = random.Random(seed)
        self.m = m or K.pbr("i_crk", (.93, .96, .82), .4)
        self.P = [Vector(p) for p in pts]
        self.L = [(self.P, 0., 1.)]
        n = len(self.P)
        for i in range(twigs):
            j = g.randrange(1, n - 1)
            d = (self.P[j + 1] - self.P[j - 1]).normalized()
            a = g.choice((-1, 1)) * g.uniform(.5, 1.1)
            q = Vector((0, 0, 0))
            ax = Vector([1. if h == axis else 0. for h in range(3)])
            q = Matrix.Rotation(a, 3, ax) @ d
            l = g.uniform(.25, .6) * (self.P[-1] - self.P[0]).length * .5
            tw = [self.P[j], self.P[j] + q * l * .5 + Matrix.Rotation(.5 * a, 3, ax) @ d * l * .12, self.P[j] + q * l]
            self.L.append((tw, j / (n - 1), min(1, j / (n - 1) + .4)))
        self.o = [K.tube("crk", [(0, 0, 0)] * 14, r * (1 if i == 0 else .65), self.m, par, [1.] * 10 + [.8, .6, .4, .1]) for i in range(len(self.L))]

    def put(self, k):
        for (P_, a, b), o in zip(self.L, self.o):
            q = max(0, min(1, (k - a) / max(1e-6, b - a)))
            pts = []
            for i in range(14):
                f = q * i / 13 * (len(P_) - 1)
                j = min(len(P_) - 2, int(f))
                pts.append(P_[j].lerp(P_[j + 1], f - j) if q > 0 else Vector((0, 0, -9)) + Vector((0, 0, .001 * i)))
            A.pts(o, pts)


def _zig(a, b, n=9, amp=.10, seed=1, axis=1):
    """A zig-zag from a to b in the plane normal to axis."""
    g = random.Random(seed)
    a, b = Vector(a), Vector(b)
    ax = Vector([1. if h == axis else 0. for h in range(3)])
    sd = (b - a).normalized().cross(ax)
    return [a.lerp(b, i / (n - 1)) + sd * (g.uniform(.4, 1) * amp * (-1) ** i if 0 < i < n - 1 else 0) for i in range(n)]


def _hammer(s=1.):
    E = K.empty("hmr", (0, 0, 0))
    E.scale = (s,) * 3
    cyl(O.WOOD(1), E, (0, 0, .20), .018, .44)
    cyl(K.pbr("i_irn", (.24, .25, .20), .3, metal=.9), E, (0, 0, .43), .050, .22, (0, PI / 2, 0), n=40)
    return E


def s_store(S, T):
    """The cellar behind the meat: scientists in fur caps round one great block of ice under a brass press; one turns the wheel, one listens to the ice with a horn, one writes; breath in the lamp light; Ziad stamps his feet."""
    P.air("cold45", .75)
    cellar(5.4, 6.4, 3.4, lamps=((-1.3, 3.2), (1.3, 3.2)), power=75)
    h0 = [ham((x, y, 2.55), .8, i) for i, (x, y) in enumerate(((-2.2, 5.2), (2.25, 5.0), (-1.75, 5.9), (1.8, 5.9)))]
    hb(O.WOOD(1), None, (.1, 4.4, .35), (.95, .5, .06), bevel=.02)
    for q in (-1, 1):
        for y in (4.05, 4.75):
            cyl(O.WOOD(0), None, (.1 + q * .8, y, .15), .045, .32)
        cyl(O.BRASS(), None, (.1 + q * .72, 4.4, 1.25), .035, 1.75)
    hb(O.BRASS(), None, (.1, 4.4, 2.10), (.82, .13, .08), bevel=.03)
    block(None, (.1, 4.4, .82), (.48, .36, .40))
    SC = cyl(O.BRASS(), None, (.1, 4.4, 1.75), .05, .8)
    PT = cyl(O.BRASS(), None, (.1, 4.4, 1.27), .30, .07, n=50)
    WL = K.empty("whl", (.1, 4.4, 2.22))
    ring(S0.TOM(), WL, (0, 0, 0), .32, .03)
    for a in range(3):
        hb(O.BRASS(), WL, (0, 0, 0), (.31, .012, .012), (0, 0, a * PI / 3), 0)
    f1, f2, f3 = D0.sci("expert1", .84), D0.sci("clerk1", .80), D0.sci("lady", .80)
    HN = V.lathe("hrn", [(.03, 0), (.04, .12), (.07, .20), (.12, .25)], O.BRASS(), None, n=40)
    z = D0.ziad()
    BR = [Puffs(8, (.72, .80, .62), .10) for _ in range(3)]
    keylight(.8, (0, 3.2, 1.3))

    def anim(t, lt, u):
        for i, h in enumerate(h0):
            h(t, .04, i)
        WL.rotation_euler = (0, 0, 1.1 * lt)
        PT.location.z = 1.30 - .035 * u
        SC.location.z = 1.78 - .035 * u
        s = [shiver(t + i, 1) for i in range(3)]
        f1.R.location, f1.R.rotation_euler = (-1.12 + s[0], 4.25, 0), (0, 0, .8)
        f1.pose(t, look=(.5, .1), wide=1., brow=.4, yaw=.2, nod=.1, tilt=.05, lean=.1, talk=0, blink=lt - 1.1, a=(.30, -.35, 1.05), b=(-.30, -.30, .9), bob=.01)
        HN.location, HN.rotation_euler = (-.78, 4.12, 1.02), (0, PI / 2, 0)
        a = 1.1 * lt
        f2.R.location, f2.R.rotation_euler = (.62 + s[1], 4.95, .25), (0, 0, -.2)
        f2.pose(t, look=(-.4, -.2), wide=1., brow=.6, yaw=0, nod=0, tilt=0, lean=0, talk=0, blink=lt - 1.7, a=(-.45 + .2 * math.cos(a), -.45 + .2 * math.sin(a), 1.62), b=(-.45 - .2 * math.cos(a), -.45 - .2 * math.sin(a), 1.62), bob=.01)
        f3.R.location, f3.R.rotation_euler = (1.42 + s[2], 4.0, 0), (0, 0, -.7)
        f3.pose(t, look=(-.4, -.1), wide=1.1, brow=.5, yaw=-.1, nod=.12, tilt=0, lean=0, talk=0, blink=lt - .8, a=(.2, -.32, .95 + .02 * math.sin(14 * t)), b=(-.24, -.3, .92), bob=.01)
        z.location = (-.92 + .5 * shiver(t), 2.95, .02 * abs(math.sin(9 * t)))
        zi(T, t, z, (.42, -.26, 1.10, .2, .7), (-.18, -.30, .98, -.1, .1), 1, yaw=.45, brows=.8, blink=lt - .8)
        for i, (p, q) in enumerate((((-1.0, 3.85, 1.12), BR[0]), ((.62, 4.5, 1.40), BR[1]), ((1.25, 3.7, 1.10), BR[2]))):
            q.put(t + i, p, (.05, -.1, .25), .05)
        dolly(u, (-.35, -1.35, 1.35), (.35, -.95, 1.45), (.05, 4.2, 1.15), (.05, 4.2, 1.20), 25, (-.05, .05))
        return {}
    return anim


def s_tap(S, T):
    """Close: Burghi, a tiny hammer like a sweet, tongue out... knocks: tick. Listens. tick tick. The scientists behind him lean over, eyes growing."""
    P.air("cold45", .85)
    hb(BRICK(), None, (0, 6.2, 1.6), (5, .05, 2.2), bevel=0)
    hb(O.WOOD(1), None, (0, 3.2, .45), (2, .75, .05), bevel=.02)
    block(None, (.52, 3.1, .98), (.42, .32, .48))
    ff = [D0.sci(k, .84) for k in ("expert1", "clerk1", "lady")]
    b, ts = agent()
    HM = _hammer(.55)
    lamp = K.light("POINT", (.1, 4.2, 2.3), 70, (1, .74, .38), .15)
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        c = 0
        for q in (.30, .50, .66):
            c = max(c, 1 - abs(u - q) / .06)
        c = max(0, c)
        for i, f in enumerate(ff):
            f.R.location, f.R.rotation_euler = ((-1.05, .15, 1.45)[i] + shiver(t + i), 4.7, .05), (0, 0, (.35, 0, -.35)[i])
            f.pose(t, look=((.3, .1, -.3)[i], -.3), wide=1.0 + .5 * u, brow=.3 + .8 * u, yaw=0, nod=.12, tilt=0, lean=.05 + .16 * u, talk=0, blink=lt - .7 - .5 * i, a=(.2, -.3, .92), b=(-.2, -.3, .92), bob=.005)
        li = seg(u, .74, .84)
        bu(T, t, lt, b, lerp(-.42, -.24, li), 2.65, .55, look=(.6, -.1), wide=lerp(.9, 1.2, li), brow=.5, tilt=lerp(.05, -.25, li), nod=.08, arms=(1.65 - .35 * c, 1.2), blink=lt - 1.9)
        ts.put(t, 0)
        HM.location, HM.rotation_euler = (.03 - .02 * c, 2.52, 1.12), (0, lerp(-.25, .95, c), .2)
        dolly(u, (.25, -.75, 1.35), (.05, -.45, 1.32), (.05, 3.1, 1.12), (.12, 3.1, 1.12), 27, (.04, -.04))
        return {}
    return anim


def s_crack(S, T):
    """Slow time: from the place of the knock a white crack walks over the ice face, branches like a tree, crackling; Ziad flies in from the side with both hands stretched, too late."""
    P.air("cold45", .9)
    hb(BRICK(), None, (0, 6.6, 1.6), (6, .05, 2.4), bevel=0)
    hb(O.WOOD(1), None, (0, 3.9, .25), (3, .9, .05), bevel=.02)
    dm = K.pbr("i_dice", (.20, .52, .42), .18, bump=.7, bscale=3, coat=.7)
    hb(dm, None, (.55, 4.3, 1.15), (.95, .5, .86), bevel=.06)
    C1 = Crack(_zig((-.36, 3.79, .72), (1.40, 3.79, 1.80), 11, .10, 4), None, .016, 5, None, 9)
    C2 = Crack(_zig((-.36, 3.79, .72), (1.35, 3.79, .55), 9, .08, 7), None, .012, 8, None, 6)
    b, ts = agent()
    HM = _hammer(.55)
    z = D0.ziad()
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        C1.put(ease(seg(u, .08, .92)))
        C2.put(ease(seg(u, .30, 1)))
        bu(T, t, lt, b, -.95, 3.35, .75, look=(.6, .2), wide=lerp(1., 1.6, u), brow=lerp(.3, 1.2, u), tilt=0, arms=(1.4, 1.0), blink=9)
        ts.put(t, .8 * u)
        HM.location, HM.rotation_euler = (-.55, 3.12, .92), (0, .55 - .5 * u, .3)
        k = ease(seg(u, .0, .9))
        z.location, z.rotation_euler = (lerp(1.95, 1.05, k), 2.85, .05 + .22 * math.sin(PI * k)), (0, -.35 * math.sin(PI * min(1, .15 + k)), 0)
        zi(T, t, z, (lerp(.1, -.02, k), -.42, 1.32, .1, 1.), (-.55, -.32, 1.20, -.2, 1.), 1, yaw=-.55, lean=.1, brows=1., blink=9)
        dolly(u, (.05, -1.05, 1.40), (.25, -.55, 1.30), (.18, 4.0, 1.10), (.32, 4.0, 1.12), 27, (.03, -.06))
        return {}
    return anim


def s_heap(S, T):
    """Everything falls: a rain of glassy splinters; when it is quiet the scientists stand white to the shoulders, one still writes; Burghi hides the hammer behind him, moustache hanging, and looks at the ceiling."""
    P.air("cold45", .85)
    hb(BRICK(), None, (0, 6.2, 1.6), (5, .05, 2.2), bevel=0)
    hb(STONE(), None, (0, 3.6, -.05), (5, 3, .05), bevel=0)
    D_ = Shards(150, WICE(), (.02, .09), 3)
    r = random.Random(8)
    HP = [(K.prim("ico_sphere", "shd", WICE(), None, loc=(0, 0, -9), radius=1, subdivisions=1, scale=[r.uniform(.07, .17) for _ in range(3)], rot=(r.random() * 3, r.random() * 3, 0)), r.gauss(.62, .42), 4.0 + r.uniform(-.4, .5), r.random()) for _ in range(70)]
    ff = [D0.sci(k, .84) for k in ("expert1", "clerk1", "lady")]
    SN = [[ball(WICE(), f.H, (r.uniform(-.2, .2), r.uniform(-.1, .1), .50), (r.uniform(.05, .10), .07, .04)) for _ in range(5)] for f in ff]
    b, ts = agent()
    HM = _hammer(.55)
    K.light("POINT", (.1, 4.2, 2.6), 70, (1, .74, .38), .15)
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        d = lt + .12
        D_.put(d, (.62, 4.0, 1.1), .9)
        for o, x, y, q in HP:
            zz = max(.06 + .32 * max(0, 1 - abs(x - .62) / .7) * q, 1.3 * q + .3 - 4.9 * d * d)
            o.location = (x, y, zz)
        for i, f in enumerate(ff):
            f.R.location, f.R.rotation_euler = ((-.35, .75, 1.65)[i] + shiver(t + i, .7), 4.95, 0), (0, 0, (.2, 0, -.3)[i])
            wr = i == 1
            f.pose(t, look=(-.4, -.2) if not wr else (0, -.4), wide=1.4 if not wr else .8, brow=1.0 if not wr else 0, yaw=-.3 if not wr else 0, nod=.0, tilt=0, lean=0, talk=0, blink=lt - .9 - .5 * i, a=(.24, -.3, .95 + (.02 * math.sin(13 * t) if wr else 0)), b=(-.24, -.3, .92), bob=0)
        w = math.sin(3 * t)
        bu(T, t, lt, b, -.72, 2.85, -.15, look=(.4 * w, .8), wide=1.1, brow=.9, tilt=.10 * w, arms=(.5, .5), blink=lt - 1.6)
        ts.put(t, .85)
        HM.location, HM.rotation_euler = (-.36, 3.18, .55), (0, 2.4 + .2 * math.sin(5 * t), .4)
        dolly(u, (.05, -1.15, 1.40), (-.25, -.65, 1.38), (.18, 4.0, .98), (-.05, 3.8, 1.05), 27, (.05, -.04))
        return {}
    return anim


def s_hard(S, T):
    """Hard: over two stools lies a board of ice, on it stand, one on the other: an anvil, a ham, a safe, a scientist with a cup of tea: it holds. Brittle: Ziad flicks it with one finger nail: tik... crack."""
    P.air("warm45", 1.1)
    hb(TOBA(), None, (0, 5.8, 1.7), (5, .05, 2.2), bevel=0)
    hb(O.WOOD(1), None, (0, 3.6, -.05), (5, 2.4, .05), bevel=0)
    for q in (-1, 1):
        cyl(O.WOOD(1), None, (.3 + q * .78, 4.0, .60), .24, .06, n=40)
        for a in range(3):
            K.tube("stl", [(.3 + q * .78 + .15 * math.cos(2.1 * a), 4 + .15 * math.sin(2.1 * a), .58), (.3 + q * .78 + .24 * math.cos(2.1 * a), 4 + .24 * math.sin(2.1 * a), 0)], .028, O.WOOD(1), None)
    dm = K.pbr("i_dice", (.20, .52, .42), .18, bump=.7, bscale=3, coat=.7)
    hb(dm, None, (.3, 4.0, .70), (1.05, .26, .075), bevel=.02)
    ir = K.pbr("i_irn", (.24, .25, .20), .3, metal=.9)
    ST = K.empty("sta", (.3, 4.0, .775))
    hb(ir, ST, (0, 0, .05), (.20, .13, .05), bevel=.02)
    hb(ir, ST, (0, 0, .15), (.11, .09, .07), bevel=.03)
    hb(ir, ST, (.03, 0, .25), (.26, .12, .05), bevel=.02)
    K.prim("cone", "anv", ir, ST, loc=(-.32, 0, .25), rot=(0, -PI / 2, 0), radius1=.055, radius2=.01, depth=.24, vertices=30)
    hb(PETR(), ST, (0, 0, .56), (.27, .21, .26), bevel=.03)
    ring(O.BRASS(), ST, (0, -.225, .58), .08, .015, (PI / 2, 0, 0))
    cyl(O.BRASS(), ST, (0, -.215, .58), .03, .03, (PI / 2, 0, 0))
    f = D0.sci("expert1", .66)
    CP = K.empty("cup", (0, 0, 0))
    V.lathe("cup", [(0, .01), (.05, .01), (.075, .10), (.07, .10), (.045, .02)], CREAM(), CP, n=36)
    C1 = Crack(_zig((-.72, 3.735, .72), (1.32, 3.735, .69), 12, .045, 4), None, .010, 5, None, 7)
    z = D0.ziad()
    keylight(1.2, (0, 3., 1.3))

    def anim(t, lt, u):
        k = seg(u, .66, .78)
        C1.put(seg(u, .72, 1))
        s = .02 * math.sin(3 * t) + .05 * math.sin(26 * t) * seg(u, .75, 1)
        ST.rotation_euler = (0, .4 * s, 0)
        f.R.location, f.R.rotation_euler = (.3 + .3 * s, 4.0, 1.60), (0, s, 0)
        f.pose(t, look=(-.3 * k, -.5 * k), wide=1. + .5 * k, brow=.3 + .8 * k, yaw=0, nod=.1 * k, tilt=s, lean=0, talk=0, blink=lt - 1.3, a=(.20, -.28, 1.10), b=(-.30, -.2, .85), bob=0)
        CP.location = (.40 + .3 * s, 3.80, 2.36)
        z.location = (-1.05, 3.35, 0)
        zi(T, t, z, (lerp(.34, .36, k), lerp(-.22, .24, k), lerp(1.45, .82, k), .1, lerp(.8, .1, k)), (-.30, -.19, .98, 1.05, .35), 1, yaw=.5, pitch=lerp(-.15, .12, k), lean=.14 * k, brows=.9, blink=lt - .8)
        dolly(u, (.35, -1.65, 1.55), (-.25, -1.05, 1.25), (.05, 4.0, 1.28), (.0, 4.0, 1.12), 26, (.05, -.05))
        return {}
    return anim


def s_lifter(S, T):
    """A cube of ice as a strong man in the ring: chest out, lifts a barbell over his head, applause; then a pea falls on him: tink: he runs with cracks, faints; Burghi as the referee counts."""
    P.air("sun44", 1.05)
    cyl(S0.TOM(), None, (0, 4.2, -.02), 3.2, .10, n=90)
    cyl(CREAM(), None, (0, 4.2, .005), 1.7, .06, n=90)
    r = random.Random(5)
    for i in range(24):
        a = PI * .05 + PI * .9 * i / 23
        ball((MUST(), PETR(), CREAM(), LEATHER())[i % 4], None, (4.6 * math.cos(a), 4.6 + 3.4 * math.sin(a), .55 + .2 * r.random()), (.30, .25, .55))
    CU = K.empty("lft", (0, 0, 0))
    BL = block(CU, (0, 0, .75), (.36, .30, .36))
    ey = Eyes(BL, (0, -.325, .10), 1.2)
    MO = K.tube("bmo", [(0, 0, 0)] * 7, .016, INK(), BL)
    hb(S0.TOM(), CU, (0, 0, .44), (.375, .315, .07), bevel=.02)
    ic = WICE()
    LG = [K.tube("lgi", [(q * .18, 0, .42), (q * .22, -.02, .2), (q * .22, 0, .03)], .06, ic, CU) for q in (-1, 1)]
    AM = [K.tube("ami", [(0, 0, 0)] * 4, .055, ic, CU, [1.2, 1.5, 1., .9]) for _ in (0, 1)]
    BR = K.empty("bar", (0, 0, 0), CU)
    cyl(O.BRASS(), BR, (0, 0, 0), .022, 1.7, (0, PI / 2, 0))
    for q in (-1, 1):
        cyl(INK(), BR, (q * .72, 0, 0), .27, .10, (0, PI / 2, 0), n=50)
        cyl(MUST(), BR, (q * .62, 0, 0), .18, .08, (0, PI / 2, 0), n=50)
    C_ = [Crack(_zig((.02, -.315, .36), (.28 * q, -.315, -.33), 7, .05, 3 + i), None, .010, 5 + i, BL, 5) for i, q in enumerate((-1, 1))]
    PEA = ball(K.pbr("i_pea", (.12, .36, .03), .3, coat=.6), None, (0, 0, -9), .045)
    b, ts = agent()
    keylight(1.2, (0, 3., 1.3))

    def anim(t, lt, u):
        up = ease(seg(u, .05, .26))
        hit = u > .56
        d = max(0, u - .56) * lt / max(u, 1e-6)
        fl = ease(seg(u, .72, .86))
        sh = .015 * math.sin(30 * t) * (.05 < u < .72)
        CU.location, CU.rotation_euler = (.42 + sh, 4.0, .02), (0, 0, 0)
        CU.rotation_euler = (1.35 * fl, 0, -.08)
        h = lerp(.55, 1.45, up)
        BR.location = (0, -.12 - .25 * (1 - up), h)
        if hit:
            BR.location = (0, -.12 + .3 * fl, max(.30, 1.45 - 3 * d * d))
        for q, o in zip((-1, 1), AM):
            hz = BR.location.z
            o_ = (q * .52, BR.location.y, hz) if not hit or d < .35 else (q * .62, -.1, .55)
            A.pts(o, [(q * .34, 0, .88), (q * .56, -.05, lerp(.70, 1.05, up)), (q * .57, -.10, .5 * (.95 + o_[2])), o_])
        p = seg(u, .44, .56)
        PEA.location = (.44, 3.92, lerp(3.4, 1.17, p * p)) if u < .56 else (.44 + .9 * d, 3.8, max(.09, 1.17 + 1.6 * d - 4.9 * d * d))
        for c in C_:
            c.put(seg(u, .56, .74))
        ey.put(look=(0, .7 if .44 < u < .58 else 0), wide=lerp(.9, 1.5, seg(u, .5, .6)), blink=9 if fl < .9 else 0, brow=.9)
        A.pts(MO, [(.13 * q, -.315, -.12 + (.05 if not hit else -.05) * (q * q - 1)) for q in np.linspace(-1, 1, 7)])
        w = math.sin(6 * t)
        bu(T, t, lt, b, -.85, 3.3, .45, look=(.6, .2 - .6 * fl), wide=1.2 + .2 * hit, brow=.9, tilt=.05 * w, arms=(lerp(1.2, 1.9 + .3 * w, fl), 1.0), blink=lt - 1.)
        ts.put(t, 0)
        dolly(u, (.25, -1.35, 1.25), (-.15, -.95, 1.35), (.05, 3.9, 1.12), (.0, 3.9, .98), 26, (.05, -.05))
        return {}
    return anim


def s_run(S, T):
    """A frozen lake in the evening: from a small hole a crack sets off, looks for Burghi, and runs after him in zigzag across the lake, he on his wheel in front of it, coat flying."""
    P.air("lake45", 1.15)
    dm = K.pbr("i_lak", (.10, .30, .25), .10, bump=.5, bscale=2, coat=1.)
    hb(dm, None, (0, 9, -.05), (12, 12, .05), bevel=0)
    alps(5, (18, 26), 5.)
    for i in range(26):
        r = random.Random(i)
        fir((r.choice((-1, 1)) * r.uniform(3.4, 9), r.uniform(9, 16), 0), r.uniform(.7, 1.5))
    n = 60
    path = [Vector((.55 * math.sin(1.35 * i / 4) * min(1, i / 8) + .13 * (-1) ** i, 9.4 - 7.3 * i / (n - 1), .012)) for i in range(n)]
    wm = K.pbr("i_crk", (.93, .96, .82), .4)
    C_ = K.tube("crk", [(0, 0, 0)] * n, .035, wm, None, [.6] + [1.] * (n - 5) + [.8, .6, .4, .2])
    TW = []
    for i in range(3, n - 3, 2):
        r = random.Random(i)
        q = r.choice((-1, 1))
        l = r.uniform(.3, 1.1)
        o = K.tube("crk", [(0, 0, 0)] * 4, .018, wm, None, [1, .8, .6, .1])
        TW.append((o, i / (n - 1), [path[i], path[i] + Vector((q * .3 * l, -.12, 0)), path[i] + Vector((q * .5 * l, .05, 0)), path[i] + Vector((q * l, -.25, 0))]))
    SP = [(K.prim("ico_sphere", "shd", WICE(), None, loc=(0, 0, -9), radius=1, subdivisions=1, scale=(.05, .03, .04)), random.Random(i).uniform(-1, 1), random.Random(i + 50).random()) for i in range(24)]
    b, ts = agent()
    keylight(1.1, (0, 3., 1.2))

    def at(k):
        f = max(0, min(1, k)) * (n - 1)
        j = min(n - 2, int(f))
        return path[j].lerp(path[j + 1], f - j)

    def anim(t, lt, u):
        k = .10 + .74 * u
        A.pts(C_, [at(k * i / (n - 1)) for i in range(n)])
        for o, k0, P_ in TW:
            q = max(0, min(1, (k - k0) / .08))
            A.pts(o, [P_[0].lerp(p, q) for p in P_] if q > 0 else [(0, 0, -9), (0, 0, -9.01), (0, 0, -9.02), (0, 0, -9.03)])
        h = at(k)
        for o, x, p in SP:
            f = (2.2 * t + p) % 1
            o.location = (h.x + .35 * x * f, h.y + .1 * f, .9 * f * (1 - f) * 1.4)
            o.rotation_euler = (9 * t * x, 5 * t, 0)
        x = .60 * math.sin(1.35 * (k + .11) * (n - 1) / 4)
        bu(T, t, lt, b, x, h.y - 1.05, .35 * math.cos(1.35 * (k + .11) * (n - 1) / 4), look=(0, .2), wide=1.5, brow=1.1, tilt=-.30 * math.cos(1.35 * (k + .1) * (n - 1) / 4), arms=(2.4 + .4 * math.sin(16 * t), 2.4 - .4 * math.sin(16 * t)), blink=9)
        ts.put(t, .9)
        dolly(u, (.55, -.45, 2.35), (-.25, -1.75, 1.75), (0, 6.6, .45), (0, 3.2, .62), 25, (.08, -.08))
        return {}
    return anim


def s_glass(S, T):
    """A shelf full of glass: a goblet gets a crack, passes it on to the bottle, the bottle to the lamp chimney, that one to Burghi's magnifier: tik tik tik tik; his big eye behind it blinks in pieces."""
    P.air("warm45", 1.15)
    hb(TOBA(), None, (0, 5.0, 1.7), (5, .05, 2.2), bevel=0)
    hb(O.WOOD(1), None, (0, 3.75, .82), (2.4, .30, .035), bevel=.01)
    gm = K.pbr("i_gl2", (.62, .74, .52), .04, coat=1., alpha=.30)
    sh = [[(.11, 0), (.12, .01), (.02, .03), (.018, .20), (.11, .30), (.14, .48)], [(.12, 0), (.13, .02), (.13, .34), (.05, .50), (.05, .64), (.06, .65)], [(.08, 0), (.12, .12), (.13, .2), (.07, .34), (.07, .62)],
          [(.14, 0), (.17, .16), (.15, .32), (.10, .36)], [(.11, 0), (.12, .01), (.02, .03), (.018, .20), (.11, .30), (.14, .48)]]
    CK = []
    for i, p in enumerate(sh):
        x = -1.55 + .42 * i
        o = V.lathe("gls", p, gm, None, n=50)
        o.location, o.visible_shadow = (x, 3.75, .857), False
        R_ = p[-2][0]
        h = p[-1][1]
        CK.append((Crack(_zig((x - .05, 3.75 - R_ - .03, .857 + h * .95), (x + .07, 3.75 - R_ - .03, .857 + h * .45), 6, .045, i), None, .009, i + 3, None, 5), i))
    b, ts = agent()
    MG = K.empty("mag", (0, 0, 0))
    ring(O.BRASS(), MG, (0, 0, 0), .26, .028, (PI / 2, 0, 0))
    g = cyl(gm, MG, (0, 0, 0), .25, .012, (PI / 2, 0, 0), n=60)
    g.visible_shadow = False
    cyl(O.WOOD(1), MG, (0, 0, -.42), .028, .32)
    C_ = [Crack(_zig((-.23 * q, -.02, .08 * q), (.21 * q, -.02, -.10 * q), 8, .05, 3 + i), None, .009, 5 + i, MG, 6) for i, q in enumerate((-1, 1))]
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        for c, i in CK:
            c.put(seg(u, .08 + .10 * i, .18 + .10 * i))
        k = seg(u, .60, .72)
        for c in C_:
            c.put(k)
        bu(T, t, lt, b, .72, 3.05, -.25, look=(lerp(-.7, 0, seg(u, .5, .6)), 0), wide=lerp(1.0, 1.55, k), brow=lerp(.4, 1.1, k), tilt=.04 * math.sin(2 * t), arms=(1.2, 1.75), blink=lt - 1. if u < .6 else (u - .84) * 6)
        ts.put(t, 0)
        MG.location, MG.rotation_euler = (.60 + .01 * math.sin(3 * t), 2.55, 1.28), (0, .06 * math.sin(2 * t), -.1)
        dolly(u, (-.75, -.35, 1.35), (.45, -.45, 1.38), (-.75, 3.6, 1.10), (.42, 3.0, 1.18), 28, (-.04, .04))
        return {}
    return anim


def s_glassship(S, T):
    """A ship of glass on a small swell: you see the spoons in her kitchen; Ziad stands on her on tiptoe in socks; a gull lands on the mast: tink... all of them hold their breath."""
    P.air("sea45", 1.2)
    sea = Sea()
    gm = K.pbr("i_gl3", (.60, .78, .60), .05, coat=1., alpha=.62)
    SH = Ship(True, 0, True, "shg", gm)
    r = random.Random(6)
    E = K.empty("gsh", (0, 0, 0))
    G = K.empty("gul", (0, 0, 0))
    ball(CREAM(), G, (0, 0, 0), (.09, .16, .085))
    ball(CREAM(), G, (0, -.14, .09), .062)
    K.prim("cone", "glb", MUST(), G, loc=(0, -.225, .085), rot=(PI / 2, 0, 0), radius1=.020, radius2=.004, depth=.08, vertices=14)
    WG = [K.empty("gwg", (q * .06, 0, .03), G) for q in (-1, 1)]
    for q, o in zip((-1, 1), WG):
        ball(K.pbr("i_gwg", (.35, .37, .30), .7), o, (q * .17, .02, 0), (.19, .07, .012))
    for q in (-1, 1):
        ball(INK(), G, (q * .035, -.185, .11), .010)
    K.tube("mst", [(-.55, 3.9, .3), (-.55, 3.9, 2.42)], .028, gm, None)
    cyl(gm, None, (-.55, 3.9, 2.43), .09, .02)
    hb(gm, None, (0, 3.6, .13), (1.05, .62, .15), bevel=.06)                                        # her foredeck, near us
    K.tube("rim", [(-1.05, 4.2, .30), (-1.05, 2.98, .30), (1.05, 2.98, .30), (1.05, 4.2, .30)], .030, CREAM(), None)
    for x in (-1.05, -.35, .35, 1.05):
        cyl(MUST(), None, (x, 2.98, .16), .022, .28)
    C1 = Crack(_zig((-.55, 3.86, 2.40), (-.52, 3.86, 1.55), 9, .035, 4), None, .009, 5, None, 7)
    z = D0.ziad()
    keylight(1.15, (0, 3., 1.3))

    def anim(t, lt, u):
        sea.put(t)
        w = .03 * math.sin(1.4 * t)
        SH.put(t, (.10, 5.0, -.02 + w), .95, .62, look=(-.3, .5 * seg(u, .4, .5)), wide=1.2, blink=lt - 1.4, brow=1., jaw=.15, roll=.02 * math.sin(1.2 * t))
        k = ease(seg(u, .08, .50))
        G.location = Vector((1.9, 3.7, 3.0)).lerp(Vector((-.55, 3.88, 2.52)), k) + Vector((0, 0, .15 * math.sin(PI * k)))
        G.rotation_euler = (0, 0, lerp(-1.1, .2, k))
        for q, o in zip((-1, 1), WG):
            o.rotation_euler = (0, -q * (.7 * math.sin(15 * t) if k < 1 else -1.25), 0 if k < 1 else q * 1.2)
        C1.put(seg(u, .56, .92))
        z.location = (.42, 3.35, .30 + w + .02)
        q = ease(seg(u, .5, .6))
        zi(T, t, z, (lerp(.52, .30, q), -.22, lerp(1.18, 1.30, q), .2, .8), (lerp(-.52, -.30, q), -.22, lerp(1.18, 1.30, q), -.2, .8), 1, yaw=-.35 * q, pitch=-.18 * q, tilt=.04 * math.sin(2.1 * t), brows=1., blink=lt - .8)
        dolly(u, (-.35, -1.45, 1.35), (.05, -.95, 1.60), (.0, 4.2, 1.18), (-.02, 4.0, 1.48), 27, (.05, -.05))
        return {}
    return anim
