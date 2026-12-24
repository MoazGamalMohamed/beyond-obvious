"""FILM 38, scene 4: the castle of the snail.

Lines: 0 B and who was his first rival? | 1 Z a snail, in a castle of stone | 2 B I'll sit here and count! one... two... | 3 Z seven punches may be enough | 4 B and if they are not? | 5 Z it can go to four hundred, and more | 6 B four hundred?! grass will grow on my head! | 7 Z he does not hit just anywhere: he turns the shell and picks the weakest place | 8 B a boxer and an engineer! I want him on my team | 9 Z and at last the castle fell!"""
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
SOURCES = [(3, 3, "CBC"), (5, 5, "CBC"), (7, 7, "CBC")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_first)), dict(t0=w(1) - .3, f=live(s_castle)), dict(t0=w(2) - .3, f=live(s_count)), dict(t0=w(3) - .3, f=live(s_seven)),
            dict(t0=w(4) - .3, f=live(s_ifnot)), dict(t0=w(5) - .3, f=live(s_hundreds)), dict(t0=w(6) - .3, f=live(s_moss)), dict(t0=w(7) - .3, f=live(s_weak)),
            dict(t0=w(8) - .3, f=live(s_team)), dict(t0=w(9) - .3, f=live(s_fell))]


def land(seed=1, look="lag38", k=1., cast=True, s=2.3, loc=(.35, 4.6, 0), n=34):
    bb = water(look, k, seed=seed)
    R.floor(seed=seed)
    R.reef(n, ((-8, 8), (6.2, 11), 0), seed, (1., 2.2), lambda x, y: abs(x - loc[0]) < 2.0)
    R.reef(9, ((-4.6, 4.6), (2.2, 4.6), 0), seed + 7, (.45, .8), lambda x, y: abs(x) < 2.3)
    R.ridge(seed)
    key(.85, (0, 2.9, .9))
    return bb, (R.castle(loc, s, seed) if cast else None)


def s_first(S, T):
    """And his first rival? Burghi and Ziad ride on two sea turtles... no: on a carved whale rib along an avenue of shells, each bigger than the last; behind them a long shadow falls."""
    bb, _ = land(1, cast=False, n=46)
    b, z = R.burghi(), R.ziad((-.75, 2.7, 0), .2)
    SN = [R.snail(.26 + .13 * i, i % 2, (-2.9 + .78 * i + .05 * i * i, 3.9 + .1 * i, .0)) for i in range(7)]
    for i, o in enumerate(SN):
        o.rotation_euler = (.10 * (i % 2), .12 * (-1) ** i, i)

    def anim(t, lt, u):
        bb(t)
        k = lerp(-.55, .25, u)
        bu(T, t, lt, b, .35 + k, 2.45, -.55, z=.02 + .02 * abs(math.sin(7 * t)), look=(.6, .35 + .3 * u), wide=.8 + .5 * u, brow=.8, tilt=.05 * math.sin(4 * t), arms=(1.0, 1.4), blink=lt - 1.4)
        z.location.x = -.95 + k * .6
        zi(T, t, z, (.42, -.20, 1.0, .9, .1), (-.38, -.22, 1.05, .9, 0), .5, yaw=.45, pitch=-.05, brows=.7, blink=lt - .8)
        dolly(u, (-.95, -.75, 1.0), (.45, -.95, 1.15), (-.30, 3.0, .85), (.45, 3.1, .98), 22, (-.05, .05))
        return {}
    return anim


def s_castle(S, T):
    """A snail in a castle of stone: the camera climbs: gate, towers, lit windows round the spiral, flags in the current; on a balcony the snail with a tiny crown looks down."""
    bb, (E, G_, fl, wn) = land(2)
    ej = [ball(mat("p_sna", (.62, .44, .16), .4, coat=.8, sss=.2), None, (.35 + q * .13, 3.42, 1.62), (.028, .028, .20), (0, q * .2, 0)) for q in (-1, 1)]
    hd = ball(mat("p_sna", (.62, .44, .16), .4, coat=.8, sss=.2), None, (.35, 3.55, 1.36), (.20, .24, .17))
    ey = [ball(mat("n_gew", (.94, .88, .72), .1, coat=1.), None, (.35 + q * .17, 3.40, 1.82), (.072,) * 3) for q in (-1, 1)]
    pu = [ball(mat("n_pup", (.004, .004, .004), .08, coat=1.), None, (.35 + q * .17, 3.335, 1.82), (.032, .02, .036)) for q in (-1, 1)]
    for i in range(5):
        K.prim("cone", "crw", R.GOLD(), None, loc=(.35 + .10 * math.cos(1.257 * i), 3.52 + .10 * math.sin(1.257 * i), 1.58), radius1=.035, radius2=0, depth=.13, vertices=10)
    c = Champ("champ", .75)
    b = R.burghi()

    def anim(t, lt, u):
        bb(t)
        fl(t)
        a = .4 * math.sin(1.5 * t)
        for i, p in enumerate(pu):
            p.location.x = .35 + (-1, 1)[i] * .17 + .03 * a
        assert ej and hd and ey
        c.pose(t, (lerp(-.9, -.42, ease(seg(u, 0, .5))), 2.45, 0), PI - .9, rear=.55, curl=.1, wide=.7, look=(0, .5), walk=1 - seg(u, .45, .5), blink=lt - 2.)
        bu(T, t, lt, b, -1.35, 2.75, PI + .9, z=.02, look=(0, .6), wide=1.2, arms=(.9, 1.3), blink=9)
        dolly(ease(u), (-.95, -.95, .45), (.65, -1.55, 1.65), (.10, 3.6, .75), (.25, 4.2, 1.75), 20, (.08, -.05))
        return {}
    return anim


def s_count(S, T):
    """I'll sit here and count: a folding chair, a parasol of coral, a lemonade; a wooden counter with number plates; the champion knocks at the gate: one... two..."""
    bb, (E, G_, fl, wn) = land(3)
    b = R.burghi()
    c = Champ("champ", .95)
    CR_chair((-.92, 2.35, 0))
    R.reef(1, ((-1.45, -1.40), (2.8, 2.85), 0), 4, (1.6, 1.61))
    N = [U.number(x, .40, glow("n_num", (1, .52, .08), 1.25), None, (0, 0, -9)) for x in ("1", "2")]
    fsh = R.flash()

    def anim(t, lt, u):
        bb(t)
        fl(t)
        W_ = T.lines[2]["words"]
        h = [W_[-2]["t0"], W_[-1]["t0"]]
        p = max((math.exp(-9 * (t - q)) if t > q else ease(seg(t, q - .05, q))) for q in h)
        c.pose(t, (.42, 3.02, 0), PI - .25, rear=.55, curl=.1, wide=.7, fists=jab(p, 1 if t < h[1] - .1 else -1, .40))
        G_.location.z = .012 * p * math.sin(70 * t)
        fsh((.40, 3.44, .62), max(seg(t, q, q + .22) if t < q + .22 else 0 for q in h), .5)
        for o, q in zip(N, h):
            v = seg(t, q, q + .9)
            o.location = (.95, 2.85, .95 + .45 * v) if 0 < v < 1 else (0, 0, -9)
            o.scale = (1.1 - .3 * v,) * 3
        bu(T, t, lt, b, -.92, 2.32, -.55, z=.16, look=(.7, .1), wide=.8, brow=.5, tilt=-.08, arms=(.9, 1.3 + .4 * p), blink=lt - 1.)
        dolly(u, (.15, -.55, 1.2), (-.25, -.85, 1.1), (-.05, 3.0, .85), (-.05, 3.0, .90), 22, (.05, -.05))
        return {}
    return anim


def CR_chair(loc):
    """A folding beach chair."""
    x, y, z = loc
    w, cl = O.WOOD(1), mat("p_chr", (.86, .40, .05), .8, bump=.3, bscale=50)
    for q in (-1, 1):
        K.tube("chr", [(x + q * .33, y - .36, 0), (x + q * .33, y + .28, .62)], .022, w, None)
        K.tube("chr", [(x + q * .33, y + .34, 0), (x + q * .33, y - .26, .34)], .022, w, None)
        K.tube("chr", [(x + q * .33, y + .12, .28), (x + q * .33, y + .46, 1.08)], .022, w, None)
    box(cl, None, (x, y + .02, .25), (.62, .52, .02), (.10, 0, 0), bevel=.008)
    box(cl, None, (x, y + .36, .74), (.62, .02, .72), (-.38, 0, 0), bevel=.008)


def s_seven(S, T):
    """Seven may be enough: a small thin shell on a stone; seven short knocks, seven little lamps light in a row; the shell falls open like a nut."""
    bb, _ = land(4, "day38", cast=False, n=46)
    R.rock((.35, 2.5, .10), (.80, .55, .34), 3)
    c = Champ("champ", .85)
    z = R.ziad((-1.05, 2.45, 0), .45)
    sn = R.snail(.34, 1, (.92, 2.42, .40))
    hv = [ball(mat("p_sn1", (.42, .24, .075), .45), None, (0, 0, -9), (.15, .10, .05), name="hlf") for _ in (0, 1)]
    Q = [glow("p_l7%d" % i, (1, .68, .22), .05) for i in range(7)]
    for i in range(7):
        ball(Q[i], None, (-.35 + .24 * i, 3.2, 1.62 + .03 * math.sin(i)), (.075,) * 3)
    K.tube("wir", [(-.6 + .32 * i, 3.2, 1.72 + .02 * math.sin(i)) for i in range(7)], .008, IRON(), None)

    def anim(t, lt, u):
        bb(t)
        n = seg(u, .12, .70) * 7
        i = int(min(6.999, n))
        p = (n - i) if 0 < n < 7 else 0
        p = math.exp(-5 * p) if n < 7 and n > 0 else 0
        c.pose(t, (.20, 2.42, .40), PI / 2, rear=.5, curl=.1, wide=.7, fists=jab(p, 1 if i % 2 else -1, .36))
        for j, m in enumerate(Q):
            OK.ES(m, 1.25 if n > j + .05 else .05)
        g = seg(u, .72, .80)
        sn.location = (.92, 2.42, .40) if g <= 0 else (0, 0, -9)
        sn.rotation_euler = (0, .12 * p, .3)
        for q, o in zip((-1, 1), hv):
            o.location = (.92 + q * .22 * g, 2.42 - .05 * q, .46 + .14 * math.sin(PI * g)) if g > 0 else (0, 0, -9)
            o.rotation_euler = (0, q * 1.2 * g, .4 * q)
        zi(T, t, z, (.56, -.26, 1.20, .5, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .22)), yaw=.40, brows=.7, blink=lt - 1.2)
        dolly(u, (.55, -.75, 1.15), (.05, -.60, 1.05), (.0, 2.7, .95), (.10, 2.7, .95), 23, (-.05, .05))
        return {}
    return anim


def s_ifnot(S, T):
    """And if they are not? Burghi's face beside the gate; blow after blow behind him: the gate does not care; the counter turns; a flag falls on his head."""
    bb, (E, G_, fl, wn) = land(5, loc=(.95, 4.5, 0))
    b = R.burghi()
    c = Champ("champ", .95)
    fg = K.mesh("fg2", [(0, 0, 0), (.34, 0, .02), (.36, 0, -.22), (0, 0, -.20)], [(0, 1, 2, 3)], mat("p_flg0", (.88, .32, .03), .7), None, smooth=False)
    fg.modifiers.new("t", "SOLIDIFY").thickness = .01

    def anim(t, lt, u):
        bb(t)
        fl(t)
        q = (t * 3) % 1
        p = math.exp(-6 * q)
        c.pose(t, (.95, 3.02, 0), PI, rear=.55, curl=.1, wide=.7, fists=jab(p, 1 if int(t * 3) % 2 else -1, .40))
        G_.location.x = .008 * p * math.sin(80 * t)
        k = ease(seg(u, .45, .75))
        bu(T, t, lt, b, -.45, 2.15, .05, z=.02, look=(.6 - .7 * k, .1 + .8 * seg(u, .5, .7)), wide=1.0 + .3 * k, brow=-.3, tilt=.06 * math.sin(2 * t), arms=(1.2, .8), blink=lt - .9)
        fg.location = (-.60 + .2 * math.sin(5 * k) * (1 - k), 2.0, lerp(2.6, 1.60, k))
        fg.rotation_euler = (.4 * k, .35 * math.sin(6 * k) * (1 - k) + .15, .2)
        dolly(u, (.05, .05, 1.15), (-.20, .25, 1.12), (.12, 2.8, .98), (.05, 2.7, 1.02), 23, (.05, -.05))
        return {}
    return anim


def s_hundreds(S, T):
    """Four hundred and more: day and night run over the castle: gold, dark, gold; strokes like a prisoner's tally cover the rock; a big 400 rises."""
    bb, (E, G_, fl, wn) = land(6, loc=(.75, 4.7, 0))
    c = Champ("champ", .95)
    z = R.ziad((-1.25, 2.55, 0), .45)
    R.rock((-.30, 3.25, .55), (.62, .22, .95), 6, (.20, .16, .085), (.16, .20, .075), rough=.12)
    TL = [box(mat("p_chk", (.92, .80, .50), .9), None, (-.66 + .115 * (i % 7) + (.02 if i % 5 else 0), 2.99, 1.32 - .19 * (i // 7)), (.018, .012, .13), (0, .06 * math.sin(i), 0), bevel=0) for i in range(49)]
    n = U.number("400", .50, glow("n_num", (1, .52, .08), 1.25), None, (.95, 2.75, 1.45))
    sun = K.light("AREA", (0, .5, 4), 10, (1, .84, .50), 2., (0, 3, .8))
    sun.visible_glossy = False

    def anim(t, lt, u):
        bb(t * 2)
        fl(t * 2)
        sun.location.x = 4 * math.sin(4.2 * t)
        sun.data.energy = 220 * max(0, math.cos(4.2 * t)) ** 1.5
        q = (t * 5) % 1
        c.pose(t, (.72, 3.05, 0), PI - .1, rear=.55, curl=.1, wide=.6, fists=jab(math.exp(-4 * q), 1 if int(t * 5) % 2 else -1, .40))
        for i, o in enumerate(TL):
            o.hide_render = seg(u, .05, .75) * 49 < i
        k = seg(u, .50, .58)
        n.scale = (.001 if k <= 0 else 1 + .3 * (1 - k),) * 3
        zi(T, t, z, (.56, -.24, 1.32, .4, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .22)), yaw=.40, brows=.9, blink=lt - 1.9)
        dolly(u, (-.55, -.95, 1.15), (.15, -1.15, 1.2), (-.15, 3.0, .98), (.10, 3.0, 1.05), 22, (-.04, .05))
        return {}
    return anim


def s_moss(S, T):
    """Grass will grow on my head! In the chair Burghi, green to the ears: sea grass waves on his head, two little fish live in it, a snail sleeps on his belly."""
    bb, _ = land(7, cast=False, n=44)
    CR_chair((0, 2.35, 0))
    b = R.burghi()
    H_ = bpy.data.objects["b_head"]
    q = random.Random(2)
    BL = []
    for i in range(70):
        a, r = q.uniform(0, 2 * PI), .24 * q.random() ** .5
        z0 = .22 + .25 * math.sqrt(max(0, 1 - (r / .33) ** 2)) - .012
        L = q.uniform(.10, .30)
        o = K.tube("grs", [(0, 0, 0), (0, 0, L * .5), (.02, 0, L)], .010, mat("p_gr%d" % (i % 3), ((.10, .34, .045), (.20, .42, .06), (.06, .24, .05))[i % 3], .6, sss=.2), H_, [1.2, 1, .3])
        o.location = (r * math.cos(a), r * math.sin(a), z0)
        BL.append((o, q.uniform(-.3, .3), q.random() * 6))
    FF = [AQ.fish(None, col, (.30, .10, .02), .42, i) for i, col in enumerate(((.92, .40, .03), (.90, .66, .10)))]
    sn = R.snail(.16, 1)
    c = Champ("champ", .6)

    def anim(t, lt, u):
        bb(t)
        bu(T, t, lt, b, 0, 2.30, .10, z=.16, look=(.4 * math.sin(2 * t), .6), wide=1.2, brow=-.8, tilt=.07 * math.sin(3 * t), arms=(1.0, 1.0), blink=lt - 1.8)
        for o, x, f in BL:
            o.rotation_euler = (x, .35 * math.sin(2.2 * t + f * .3), 0)
        for i, (E, mv) in enumerate(FF):
            a = 2.2 * t + PI * i
            E.location = (.34 * math.cos(a), 2.25 + .22 * math.sin(a), 1.62 + .05 * math.sin(3 * t + i))
            E.rotation_euler = (0, 0, a - PI / 2 + PI)
            mv(t)
        sn.location, sn.rotation_euler = (.10, 2.02, .68), (.4, .2, 1)
        c.pose(t, (1.35, 3.3, 0), 2.2, rear=.5, fists=jab(math.exp(-4 * ((3 * t) % 1)), 1, .3))
        dolly(u, (-.50, .05, 1.25), (.30, -.05, 1.35), (.05, 2.3, 1.05), (.05, 2.3, 1.12), 23, (.06, -.06))
        return {}
    return anim


def s_weak(S, T):
    """He turns the shell and picks the weakest place: big on a stone: the shell rolls in his arms, he taps, listens, taps; a warm ring lights on the edge of the mouth; there he hits."""
    bb, _ = land(8, "lag38", 1.1, cast=False, n=46)
    c = Champ("champ", 1.55)
    sn = R.snail(.78, 0)
    PV = K.empty("piv", (0, 0, 0))
    sn.parent, sn.location = PV, (0, 0, -.45)
    rg = ring(glow("p_wek", (1, .42, .06), 1.2), None, (0, 0, -9), .15, .014, (0, PI / 2, 0))
    z = R.ziad((1.55, 3.0, 0), -.5)
    fsh = R.flash()

    def anim(t, lt, u):
        bb(t)
        a = 2 * PI * ease(seg(u, .08, .62))
        PV.location, PV.rotation_euler = (.50, 2.25, .58), (.5 * math.sin(a), 1.2 + a, .2)
        tp = .5 + .5 * math.sin(13 * t) if .2 < u < .62 else 0
        h = .82
        p = math.exp(-9 * (u - h)) if u > h else ease(seg(u, h - .03, h))
        c.pose(t, (-.72, 2.30, 0), PI / 2 - .05, rear=.52, curl=.1, wide=.6, tilt=.12 * math.sin(2 * t), look=(0, .1), fists=jab(max(p, .5 + .25 * tp), 1, .30), blink=lt - 2.)
        rg.location = (.20, 2.10, .78) if .64 < u < h else (0, 0, -9)
        rg.scale = (1 + .15 * math.sin(12 * t),) * 3
        fsh((.18, 2.05, .78), seg(u, h, h + .10), .6)
        zi(T, t, z, (.42, -.20, 1.0, .9, .1), (-.56, -.24, 1.25, .4, .1), ease(seg(u, .05, .2)), yaw=-.40, brows=.7, blink=lt - 1.4)
        dolly(u, (.45, -.35, 1.05), (-.25, -.15, .95), (.15, 2.4, .72), (.12, 2.4, .78), 23, (-.06, .06))
        return {}
    return anim


def s_team(S, T):
    """I want him on my team! Burghi unrolls a contract longer than himself; the champion wets a feeler and signs... with a red round print of his fist."""
    f = K.empty("tm", (0, 0, 0))
    bb = water("day38", 1., seed=9)
    R.floor(seed=9)
    R.reef(46, ((-7, 7), (4.6, 9), 0), 9, (.9, 1.9))
    key(.95, (0, 2.4, .8))
    b = R.burghi()
    c = Champ("champ", 1.05)
    R.rock((.72, 2.5, .0), (.62, .5, .42), 5)
    pp = K.empty("ppr", (0, 2.05, .85))
    box(mat("p_ppr", (.90, .78, .50), .85), pp, (0, 0, 0), (.46, .012, 1.05), bevel=.003)
    for i in range(8):
        box(O.INK(), pp, (-.02 + .03 * math.sin(i), -.008, .42 - .085 * i), (.32 - .05 * (i % 3), .004, .012), bevel=0)
    pr = ball(mat("p_prt", (.70, .07, .012), .7), pp, (.05, -.004, -.34), (.001,) * 3)
    assert f

    def anim(t, lt, u):
        bb(t)
        h = .62
        p = math.exp(-7 * (u - h)) if u > h else ease(seg(u, h - .03, h))
        pp.location = (-.04 + .02 * p, 2.02 + .05 * p, .90)
        pp.scale = (1, 1, .05 + .95 * ease(seg(u, .05, .3)))
        pr.scale = (.075, .005, .075) if u > h else (.001,) * 3
        c.pose(t, (.72, 2.42, .37), -.95, rear=.55, curl=.1, wide=.8, look=(-.2, -.2), fists=jab(p, -1, .42), brow=.3, blink=lt - 1.)
        bu(T, t, lt, b, -.66, 2.30, -.30, z=.02, look=(.6, -.1), wide=1.2, brow=.9, tilt=.10 * math.sin(4 * t), arms=(1.0, 1.65), blink=lt - 1.7)
        dolly(u, (-.35, -.45, 1.15), (.15, -.55, 1.05), (.05, 2.3, .85), (.0, 2.3, .85), 24, (.05, -.05))
        return {}
    return anim


def s_fell(S, T):
    """And at last the castle fell: one last knock; the gate drops like a drawbridge, a crack climbs up the spiral, towers lean, sand rises; out creeps the snail with a white... no: with a small suitcase."""
    bb, (E, G_, fl, wn) = land(10)
    c = Champ("champ", .95)
    pf = [R.puff(50, i) for i in range(3)]
    z = R.ziad((-1.55, 2.55, 0), .6)
    H_ = R.fan((.62, .44, .16), 7)
    sc = box(mat("p_cse", (.46, .20, .045), .6, coat=.3), None, (0, 0, -9), (.24, .10, .17), bevel=.02)

    def anim(t, lt, u):
        bb(t)
        h = .22
        g = max(0, u - h)
        fl(t)
        p = math.exp(-9 * g) if u > h else ease(seg(u, h - .02, h))
        c.pose(t, (lerp(.35, -.62, ease(seg(u, .32, .5))), 2.95, 0), PI, rear=.55, curl=.1, wide=.8, fists=jab(p, 1, .42))
        k = seg(u, h, h + .16)
        G_.rotation_euler.x = 1.5 * k * k
        E.rotation_euler = (.03 * math.sin(30 * t) * (g > 0) * math.exp(-5 * g), .16 * ease(seg(u, .35, .95)), 0)
        E.location.z = -.55 * ease(seg(u, .35, 1.))
        for i, f in enumerate(pf):
            f(((-.8, .35, 1.4)[i], 3.5, .05), seg(u, h + .08 * i + .08, h + .08 * i + .62), 1.5)
        x = ease(seg(u, .5, .95))
        H_.location, H_.scale = (.35 + .30 * x, 3.55 - 1.05 * x, .02 + .02 * abs(math.sin(9 * t))) if u > .45 else (0, 0, -9), (.62,) * 3
        H_.rotation_euler = (0, .05 * math.sin(9 * t), .1)
        sc.location = (.95 + .30 * x, 3.40 - 1.05 * x, .14) if u > .45 else (0, 0, -9)
        zi(T, t, z, (.56, -.24, 1.35, .3, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .2, .35)), yaw=.45, brows=.9, blink=lt - 1.6)
        dolly(u, (-.35, -.95, 1.0), (.10, -1.45, 1.25), (.05, 3.6, 1.0), (.10, 3.6, 1.15), 21, (-.06, .06))
        return {}
    return anim
