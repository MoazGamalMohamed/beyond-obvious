"""FILM 38, scene 8: the colour exam.

Lines: 0 B I've found his secret! his eyes are the strangest pair in the sea | 1 Z the human eye has three receivers for colours, and his has twelve! | 2 B wow! so he sees colours that have no name! | 3 Z so everybody thought, and they gave him an exam | 4 B very easy! this is yellow, and this is dark yellow! | 5 Z he failed! you tell them apart, he does not | 6 B failed?! then why does he carry all this gear? | 7 Z perhaps for speed! one look, and he knows the colour without thinking | 8 B a boxer who does not think! that I understand | 9 Z and each eye turns by itself, and measures distance by itself!"""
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
SOURCES = [(1, 1, "National Geographic"), (5, 5, "National Geographic"), (7, 7, "National Geographic"), (9, 9, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_eyes)), dict(t0=w(1) - .3, f=live(s_twelve)), dict(t0=w(2) - .3, f=live(s_noname)), dict(t0=w(3) - .3, f=live(s_exam)),
            dict(t0=w(4) - .3, f=live(s_easy)), dict(t0=w(5) - .3, f=live(s_failed)), dict(t0=w(6) - .3, f=live(s_gear)), dict(t0=w(7) - .3, f=live(s_speed)),
            dict(t0=w(8) - .3, f=live(s_boxer)), dict(t0=w(9) - .3, f=live(s_alone))]


def school(seed=1, look="day38", k=1., board=True, desks=True):
    """A class on the reef: a slate between two coral pillars, desks of driftwood, small fish as pupils."""
    bb = water(look, k, seed=seed)
    R.floor(seed=seed)
    R.reef(44, ((-7, 7), (5.6, 10), 0), seed, (.9, 2.))
    key(.95, (0, 2.6, .9))
    if board:
        box(mat("p_slt", (.040, .100, .055), .85, bump=.15, bscale=20), None, (0, 4.6, 1.42), (3.1, .06, 1.55), bevel=.01)
        for z in (.62, 2.22):
            box(O.WOOD(0), None, (0, 4.56, z), (3.3, .12, .10), bevel=.02)
        for x in (-1.6, 1.6):
            box(O.WOOD(0), None, (x, 4.56, 1.42), (.10, .12, 1.7), bevel=.02)
            cyl(O.WOOD(1), None, (x, 4.65, .4), .06, .9)
    cr = None
    if desks:
        for i in range(4):
            x = (-2.0, -1.25, 1.25, 2.0)[i]
            box(O.WOOD(1), None, (x, 3.45, .42), (.60, .34, .04), bevel=.01)
            for q in (-.24, .24):
                box(O.WOOD(1), None, (x + q, 3.45, .21), (.04, .28, .42), bevel=.006)
        cr = R.crowd(lambda i, r: (((-2.0, -1.25, 1.25, 2.0)[i], 3.85, .22), (.5, .35, -.35, -.5)[i]), 4, (.44, .50), seed)

    def f(t, joy=.2):
        bb(t)
        if cr:
            cr(t, joy)
    return f


YE = ((.86, .56, .012), (.52, .25, .006))


RO = ((.90, .52, .08), (.72, .24, .030), (.86, .70, .30))


class Eye:
    """One great eye of the champion: three parts, a belt of six rows, a hundred small windows. set(look, t)."""

    def __init__(self, loc, r=.8, par=None):
        E = self.E = K.empty("bye", loc, par)
        g = mat("p_bge", (.46, .42, .12), .12, coat=1., bump=.55, bscale=30, kind="voronoi", col2=(.24, .38, .10), cscale=1.4)
        for s in (-1, 1):
            ball(g, E, (0, 0, s * .20 * r), (r * .92, r * .86, r * .84))
        for i in range(6):
            z = (-.125 + .05 * i) * r
            o = K.prim("torus", "bye", mat("p_ro%d" % (i % 3), RO[i % 3], .2, coat=1., emit=RO[i % 3], es=.10), E, loc=(0, 0, z), major_radius=r * .925, minor_radius=r * .030, major_segments=90, minor_segments=12)
            o.scale = (1, .945, 1)
        self.p = [ball(mat("n_pup", (.004, .004, .004), .08, coat=1.), E, (0, 0, 0), (r * .15, r * .06, r * (.19 if i != 1 else .07))) for i in range(3)]
        self.g = ball(mat("n_glt", (1, .97, .88), .2, emit=(1, .97, .88), es=.7), E, (0, 0, 0), (r * .05, r * .02, r * .06))
        self.r = r

    def set(self, x=0., z=0., t=0.):
        r = self.r
        for i, o in enumerate(self.p):
            zz = (.50, 0, -.50)[i] * r + .12 * z * r
            rr = math.sqrt(max(.05, 1 - ((abs(zz) - .20 * r) / (.84 * r)) ** 2)) if i != 1 else 1.0
            a = .75 * x
            o.location = (r * .92 * rr * math.sin(a), -r * .875 * rr * math.cos(a), zz)
            o.rotation_euler = ((.45, 0, -.45)[i], 0, a)
        q = self.p[0].location
        self.g.location = (q.x + .05 * r, q.y - .045 * r, q.z + .06 * r)


def s_eyes(S, T):
    """The strangest eyes in the sea: Burghi climbs a ladder between two eyes as big as wagon wheels; each looks at him alone; he waves left, waves right."""
    bb = water("lag38", 1.05, seed=1)
    R.floor(seed=1)
    R.reef(44, ((-7, 7), (5.6, 10), 0), 1, (.9, 2.))
    key(1., (0, 2.6, 1.2))
    e = [Eye((x, 3.6, 1.55), .74) for x in (-1.22, 1.22)]
    for x in (-1.22, 1.22):
        K.tube("stk", [(x * .5, 4.2, -.2), (x * .85, 4.0, .4), (x, 3.7, 1.0)], .26, mat("p_dchamp", (.80, .27, .030), .32, coat=.6), None, [1.3, 1, 1.15])
    b = R.burghi()

    def anim(t, lt, u):
        bb(t)
        z = lerp(.02, .55, ease(seg(u, .0, .45)))
        bu(T, t, lt, b, 0, 2.75, .12 * math.sin(3 * t), z=z, look=(.8 * math.sin(2.4 * t), .3), wide=1.3, brow=.9, tilt=.08 * math.sin(3 * t), arms=(1.4 + .6 * math.sin(5 * t), 1.4 - .6 * math.sin(5 * t)), blink=lt - 1.6)
        e[0].set(.75 + .15 * math.sin(2 * t) - 1.3 * seg(u, .6, .7), -.2, t)
        e[1].set(-.75 - .15 * math.sin(2.3 * t) + .9 * seg(u, .75, .85), .1 + .7 * seg(u, .4, .5), t)
        dolly(u, (.35, -1.05, .95), (-.15, -1.15, 1.25), (0, 3.0, 1.25), (0, 3.0, 1.32), 21, (.05, -.05))
        return {}
    return anim


def s_twelve(S, T):
    """Three and twelve: two cupboards of little round lamps in the slate: on the left three wake for us, on the right one after the other twelve; the numbers over them."""
    f = school(2, "day38", 1., True, False)
    z = R.ziad((0, 3.5, 0), 0)
    a = [glow("p_ra%d" % i, (1, .62, .16), .04) for i in range(3)]
    b_ = [glow("p_rb%d" % i, (1, .62, .16), .04) for i in range(12)]
    for i in range(3):
        ball(a[i], None, (-1.28 + .24 * i, 4.53, 1.08), (.085, .03, .085))
        ring(R.GOLD(), None, (-1.28 + .24 * i, 4.53, 1.08), .092, .012, (PI / 2, 0, 0))
    for i in range(12):
        x, zz = .72 + .22 * (i % 4), 1.32 - .22 * (i // 4)
        ball(b_[i], None, (x, 4.53, zz), (.080, .03, .080))
        ring(R.GOLD(), None, (x, 4.53, zz), .086, .012, (PI / 2, 0, 0))
    N = [U.number("3", .52, glow("n_num", (1, .52, .08), 1.25), None, (-1.04, 4.50, 1.72)), U.number("12", .52, glow("n_num", (1, .52, .08), 1.25), None, (1.05, 4.50, 1.72))]
    c = Champ("champ", .85)
    R.rock((1.45, 3.4, .0), (.42, .4, .40), 4)

    def anim(t, lt, u):
        f(t)
        k = seg(u, .12, .30)
        for i, m in enumerate(a):
            OK.ES(m, .04 + 1.2 * ease(seg(k, i / 3, i / 3 + .2)))
        q = seg(u, .50, .85)
        for i, m in enumerate(b_):
            OK.ES(m, .04 + 1.2 * ease(seg(q, i / 12, i / 12 + .1)))
        for o, h in zip(N, (.22, .72)):
            v = seg(u, h, h + .05)
            o.scale = (.001 if v <= 0 else 1 + .3 * (1 - v),) * 3
        c.pose(t, (1.45, 3.35, .36), -.25, rear=.55, wide=.9, eyes=((.7 * math.sin(2 * t), .4), (.7 * math.cos(1.6 * t), .1)), curl=.1)
        w_ = ease(seg(u, .38, .50))
        zi(T, t, z, (.42 + .16 * w_, -.26, lerp(1.0, 1.42, w_), .4, .1), (-.42 - .16 * (1 - w_), -.26, lerp(1.42, 1.0, w_), .4, .1), ease(seg(u, .0, .12)), yaw=lerp(-.35, .35, w_), brows=.8, blink=lt - 2.2)
        dolly(u, (-.55, -.45, 1.35), (.45, -.35, 1.35), (-.15, 4.0, 1.22), (.20, 4.0, 1.22), 22, (.04, -.04))
        return {}
    return anim


def s_noname(S, T):
    """Colours that have no name: Burghi in a paint shop of shells: he stirs, dips his claw, holds up a drop to the light: it glimmers from moss to gold to rust... and names it: nothing comes."""
    bb = water("amb38", 1.3, seed=3, rays=False)
    R.floor((.30, .19, .080), .15, seed=3)
    R.reef(30, ((-7, 7), (5.4, 9), 0), 3, (.9, 2.))
    key(1.05, (0, 2.3, .8))
    CL = ((.90, .50, .04), (.62, .12, .02), (.24, .36, .05), (.07, .26, .10), (.84, .70, .30), (.46, .24, .04), (.92, .34, .03))
    for i, c in enumerate(CL):
        x, y = -1.65 + .55 * i, 2.95 + .30 * math.sin(i * 1.3)
        V.lathe("ptt", [(0, .02), (.17, .03), (.22, .16), (.20, .30), (.18, .30), (.19, .16), (0, .10)], mat("p_ptt", (.68, .50, .26), .5, coat=.3), None, n=50).location = (x, y, 0)
        cyl(mat("p_pa%d" % i, c, .08, coat=1.), None, (x, y, .265), .185, .02, bevel=.004)
    b = R.burghi()
    dr = ball(mat("p_drp", CL[0], .06, coat=1.), None, (0, 0, 0), (.11, .11, .13))
    nd = dr.active_material.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
    L = K.light("POINT", (0, 0, 0), 6, (1, .80, .4), .08)

    def anim(t, lt, u):
        bb(t)
        q = (.5 + .5 * math.sin(2.2 * t)) * 2
        A_, B_ = (CL[2], CL[0]) if q < 1 else (CL[0], CL[1])
        nd.default_value = (*[lerp(m, n, q % 1) for m, n in zip(A_, B_)], 1)
        k = ease(seg(u, .10, .35))
        bu(T, t, lt, b, -.15, 2.25, .08, z=.02, look=(.5, .1 + .5 * k), wide=1.4, brow=.9, tilt=.10 * math.sin(2.5 * t), arms=(.9, 1.3 + .95 * k), blink=lt - 1.9)
        dr.location = (.33, 1.93, lerp(.55, 1.38, k) + .02 * math.sin(4 * t))
        dr.scale = (.11 + .006 * math.sin(5 * t), .11, .13 - .006 * math.sin(5 * t))
        L.location = (.50, 1.60, 1.55)
        dolly(u, (.45, -.55, 1.05), (.05, -.45, 1.12), (.0, 2.4, .85), (.05, 2.4, .95), 23, (-.05, .05))
        return {}
    return anim


def s_exam(S, T):
    """They gave him an exam: the champion sits at a much too small desk, in his glove a pencil that breaks; on the slate the word exam; a bell; Ziad as the teacher with two boards."""
    f = school(4)
    sh = R_sheet("s38_exam.png", 1.5, .63)
    sh.location = (0, 4.50, 1.62)
    box(O.WOOD(1), None, (.62, 2.75, .42), (.80, .44, .05), bevel=.01)
    for q in (-.32, .32):
        box(O.WOOD(1), None, (.62 + q, 2.75, .21), (.05, .36, .42), bevel=.006)
    c = Champ("champ", 1.05)
    z = R.ziad((-.88, 2.95, 0), .35)
    pc = [K.empty("pc", (0, 0, 0)) for _ in (0, 1)]
    for i, e in enumerate(pc):
        cyl(mat("p_pnc", (.88, .52, .04), .4, coat=.6), e, (0, 0, 0), .018, .15, n=6)

    def anim(t, lt, u):
        f(t, .5)
        h = .62
        c.pose(t, (.62, 3.10, .22), 0, rear=.62, curl=.1, wide=.9, brow=-.6, look=(0, -.6) if u < h else (-.6, .2), fists=((-.13, -.22, -.10), (.13, -.24, -.10 + .015 * math.sin(9 * t) * (u < h))), blink=lt - 1.6)
        g = max(0, u - h) * 3
        for i, e in enumerate(pc):
            e.location = (.75, 2.62, .60 + .14 * i) if g <= 0 else (.75 + (.5 * i - .25) * g, 2.62 - .3 * g, max(.46, .60 + .14 * i + .9 * g - 2.5 * g * g))
            e.rotation_euler = (.2, .3 + (3 + 4 * i) * g, 0)
        zi(T, t, z, (.44, -.30, 1.25, .5, .1), (-.38, -.24, 1.10, .7, .1), ease(seg(u, .03, .2)), yaw=.35, pitch=.06, brows=.6, blink=lt - 1.9)
        dolly(u, (.25, -.75, 1.35), (-.05, -.55, 1.15), (0, 3.2, 1.05), (.02, 3.1, .98), 22, (-.05, .05))
        return {}
    return anim


def R_sheet(png, w, h):
    from band import sheet_
    return sheet_(png, w, h, None, (0, 0, 0), (0, 0, 0), False)


def s_easy(S, T):
    """Very easy: two round boards on sticks: yellow, dark yellow; Burghi in the front row, both claws up, jumps, answers for him."""
    f = school(5)
    b = R.burghi()
    P_ = []
    for i, c in enumerate(YE):
        e = K.empty("pdl", (0, 0, 0))
        cyl(mat("p_ye%d" % i, c, .55, coat=.3), e, (0, 0, .30), .25, .035, (PI / 2, 0, 0), bevel=.008, n=70)
        cyl(O.WOOD(1), e, (0, 0, -.08), .018, .28)
        P_.append(e)

    def anim(t, lt, u):
        f(t, .5)
        j = abs(math.sin(5.5 * t))
        a, b_ = ease(seg(u, .20, .32)), ease(seg(u, .50, .62))
        bu(T, t, lt, b, .0, 2.35, .06 * math.sin(3 * t), z=.02 + .10 * j, look=(-.7, .3) if u < .5 else (.7, .3), wide=1.3, brow=1., tilt=.10 * math.sin(5.5 * t), arms=(1.3 + 1. * a, 1.3 + 1. * b_), blink=lt - 1.3)
        for i, (e, k) in enumerate(zip(P_, (a, b_))):
            s = -1 if i == 0 else 1
            e.location = (s * .72, 2.10, lerp(.35, 1.10, k) + .05 * j)
            e.rotation_euler = (0, s * .12 * math.sin(4 * t), 0)
        dolly(u, (-.45, -.85, 1.1), (.25, -.65, 1.15), (0, 2.6, 1.02), (0, 2.6, 1.05), 22, (.05, -.05))
        return {}
    return anim


def s_failed(S, T):
    """He failed: the two yellow boards on a rail; the champion hits the wrong one; a stamp comes down on his paper: failed; he looks at it with one eye, with the other at us."""
    f = school(6, desks=False)
    for i, c in enumerate(YE):
        cyl(mat("p_ye%d" % i, c, .55, coat=.3), None, (.10 + .72 * i, 3.55, 1.05), .29, .04, (PI / 2, 0, 0), bevel=.008, n=70)
        cyl(O.WOOD(1), None, (.10 + .72 * i, 3.57, .40), .022, .80)
    c = Champ("champ", 1.0)
    z = R.ziad((-1.15, 2.95, 0), .40)
    n = R_sheet("s38_failed.png", .80, .46)
    pf = R.puff(24, 3)

    def anim(t, lt, u):
        f(t)
        p = math.sin(PI * seg(u, .10, .22))
        k = seg(u, .28, .36)
        c.pose(t, (.52, 2.75, 0), .15 + PI * (1 - ease(seg(u, .24, .34))) , rear=.6, curl=.1, wide=1.1, brow=-.8, eyes=((-.7, .5), (0, 0)) if u > .34 else None, fists=jab(p, 1, .4) if u < .24 else ((-.17, -.12, -.10), (.17, -.12, -.10)), blink=lt - 2.6)
        n.location = (.50, 2.28, lerp(2.6, 1.42, k * k)) if u > .28 else (0, 0, -9)
        n.rotation_euler = (.05, .10 + .25 * math.exp(-8 * max(0, u - .36)) * math.sin(50 * (u - .36)) * (u > .36), 0)
        pf((.5, 2.4, 1.2), seg(u, .36, .55), .5)
        zi(T, t, z, (.56, -.28, 1.22, .5, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .2)), yaw=.42, brows=-.2, blink=lt - 1.9)
        dolly(u, (.55, -.65, 1.1), (.10, -.55, 1.15), (-.05, 2.9, .95), (-.02, 2.8, 1.0), 23, (-.05, .05))
        return {}
    return anim


def s_gear(S, T):
    """Why all this gear? Burghi carries out of the eye box after box: lenses, tubes, lamps, a tripod; the hill grows over him; the eye watches him."""
    bb = water("lag38", 1.05, seed=7)
    R.floor(seed=7)
    R.reef(40, ((-7, 7), (5.6, 10), 0), 7, (.9, 2.))
    key(1., (0, 2.4, .9))
    e = Eye((1.18, 3.5, 1.25), .86)
    b = R.burghi()
    q = random.Random(6)
    G_ = []
    for i in range(30):
        o = K.empty("ger", (0, 0, 0))
        k = i % 4
        if k == 0:
            ring(R.GOLD(), o, (0, 0, 0), .13, .025, (PI / 2, 0, 0))
            ball(mat("p_lns", (.80, .95, .62), .02, coat=1., alpha=.22), o, (0, 0, 0), (.125, .02, .125))
        elif k == 1:
            cyl(IRON(), o, (0, 0, 0), .06, .32, bevel=.01)
            cyl(R.GOLD(), o, (0, 0, .15), .075, .05, bevel=.008)
        elif k == 2:
            box(O.WOOD(i % 2), o, (0, 0, 0), (.26, .20, .18), bevel=.012)
            ball(R.GOLD(), o, (0, -.11, 0), (.02,) * 3)
        else:
            cyl(mat("p_ye0", YE[0], .55, coat=.3), o, (0, 0, 0), .07, .14)
            ball(glow("p_lmp", (1, .80, .40), 1.2), o, (0, 0, .11), (.06,) * 3)
        h = .10 + .052 * i
        r = .75 * (1 - i / 34)
        a = q.uniform(0, 2 * PI)
        G_.append((o, Vector((-.55 + r * math.cos(a), 2.55 + .55 * r * math.sin(a), h * .75)), [q.uniform(-1.4, 1.4) for _ in range(3)]))

    def anim(t, lt, u):
        bb(t)
        for i, (o, p, r) in enumerate(G_):
            k = seg(u, .02 + .026 * i, .10 + .026 * i)
            s = Vector((.95, 2.7, 1.25))
            o.location = s.lerp(p, k) + Vector((0, 0, .9 * math.sin(PI * k))) if k > 0 else (0, 0, -9)
            o.rotation_euler = [x + 6 * (1 - k) for x in r]
        bu(T, t, lt, b, -.50, 2.75, .10, z=.02 + .62 * ease(seg(u, .1, .85)), look=(.7, .1), wide=1.3, brow=-.8, tilt=.12 * math.sin(4 * t), arms=(1.9, 1.9 + .3 * math.sin(8 * t)), blink=lt - 1.4)
        e.set(-.7 + .1 * math.sin(3 * t), -.2 + .5 * u, t)
        dolly(u, (.05, -.85, .95), (.25, -1.05, 1.35), (.10, 2.9, .90), (.15, 2.9, 1.12), 22, (.05, -.05))
        return {}
    return anim


def s_speed(S, T):
    """Perhaps for speed: coloured balls rush by; our head is a slow clerk with files; his: a row of twelve little gates: a ball flies through one, a bell rings at once."""
    bb = water("nit38", 1.4, seed=8)
    R.floor(seed=8)
    R.reef(36, ((-7, 7), (5.8, 10), 0), 8, (.9, 2.))
    key(.9, (0, 2.7, .9))
    CL = ((.90, .50, .04), (.62, .12, .02), (.24, .36, .05), (.84, .70, .30))
    GT = []
    for i in range(12):
        m = glow("p_gt%d" % i, (1, .62, .16), .06)
        x = -1.05 + .245 * i
        ring(m, None, (x, 3.1, .92 + .10 * math.sin(i * .5)), .112, .020, (PI / 2, 0, 0))
        cyl(IRON(), None, (x, 3.12, .40 + .05 * math.sin(i * .5)), .012, .80)
        GT.append((m, x, .92 + .10 * math.sin(i * .5)))
    BL = [ball(mat("p_bl%d" % (i % 4), CL[i % 4], .3, coat=.9), None, (0, 0, -9), (.075,) * 3) for i in range(16)]
    c = Champ("champ", .9)
    z = R.ziad((-1.55, 2.65, 0), .50)
    R.rock((1.35, 2.35, .0), (.40, .4, .22), 4)

    def anim(t, lt, u):
        bb(t)
        g = [0.] * 12
        for i, o in enumerate(BL):
            s = .10 + .052 * i
            k = seg(u, s, s + .11)
            j = (i * 5 + 2) % 12
            _, x, h = GT[j]
            o.location = (x + .6 * (1 - 2 * k) * math.sin(i), lerp(.4, 5.8, k), h + .5 * (.5 - k) * math.cos(i)) if 0 < k < 1 else (0, 0, -9)
            if k > .5:
                g[j] = max(g[j], math.exp(-14 * (u - s - .055)))
        for (m, _, _), q in zip(GT, g):
            OK.ES(m, .06 + 1.25 * q)
        c.pose(t, (1.35, 2.35, .20), -.35, rear=.55, curl=.1, wide=.9, eyes=((.8 * math.sin(7 * t), .3), (.8 * math.sin(6 * t + 1), .1)))
        zi(T, t, z, (.56, -.28, 1.20, .5, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .2)), yaw=.42, brows=.8, blink=lt - 2.1)
        dolly(u, (-.75, -.85, 1.25), (.35, -1.05, 1.15), (-.15, 3.0, .92), (.05, 3.0, .92), 22, (-.05, .05))
        return {}
    return anim


def s_boxer(S, T):
    """A boxer who does not think: Burghi knocks on his own helmet: hollow; the champion does the same on his; both nod, touch gloves."""
    f = school(9, board=False, desks=False)
    b = R.burghi(gloves=True, hat=True)
    c = Champ("champ", 1.25)
    R.rock((.82, 2.55, .0), (.55, .45, .30), 5)

    def anim(t, lt, u):
        f(t)
        k = ease(seg(u, .55, .72))
        bu(T, t, lt, b, -.52, 2.35, -.35 * k, z=.02, look=(.6 * k, .1), wide=1.0, brow=.9, tilt=.06 * math.sin(3 * t), nod=.10 * math.sin(5 * t) * (u > .3), arms=(lerp(2.3 + .2 * math.sin(12 * t), 1.0, k), 1.55 * k + .5), blink=lt - 1.2)
        c.pose(t, (.82, 2.55, .26), -.5, rear=.6, curl=.1, wide=.8, nod=.10 * math.sin(5 * t + .5), look=(-.4, .1), fists=((-.16 - .10 * k, -.20 - .10 * k, .06), (.12, -.10, .05 + .04 * (1 - k) * math.sin(12 * t))), blink=lt - 1.7)
        dolly(u, (.35, -.55, 1.05), (.05, -.35, 1.0), (.10, 2.4, .85), (.10, 2.4, .88), 24, (.04, -.05))
        return {}
    return anim


def s_alone(S, T):
    """Each eye turns by itself and measures by itself: the champion's face fills the picture; one eye follows a small gold fish, the other a jellyfish; two thin rays of light from each."""
    bb = water("lag38", 1.1, seed=10)
    R.floor(seed=10)
    R.reef(44, ((-7, 7), (5.2, 10), 0), 10, (.9, 2.))
    key(1.05, (0, 2.3, 1.))
    c = Champ("champ", 2.7)
    fs, mv = AQ.fish(None, (.92, .60, .06), (.50, .16, .02), 1.0, 3)
    j = R.jelly((0, 0, 0), .24, 14, seed=2)
    z = R.ziad((-1.65, 3.1, 0), .45)

    def anim(t, lt, u):
        bb(t)
        a = 1.5 * t
        F = Vector((-.62 + .52 * math.cos(a), 1.35, 1.55 + .30 * math.sin(a)))
        J_ = Vector((1.05 + .35 * math.sin(.9 * t), 1.60, 1.35 + .45 * math.cos(.9 * t)))
        fs.location, fs.rotation_euler = F, (0, 0, 0 if math.sin(a) > 0 else PI)
        mv(t)
        j(t, J_)
        c.pose(t, (.20, 2.75, -.15), .0, rear=.55, curl=.1, wide=1., eyes=((max(-1, min(1, (F.x - .06) * 1.4)), max(-1, min(1, (F.z - 1.45) * 1.8))), (max(-1, min(1, (J_.x - .34) * 1.1)), max(-1, min(1, (J_.z - 1.45) * 1.6)))), blink=lt - 3.2)
        zi(T, t, z, (.56, -.26, 1.30, .4, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .2)), yaw=.45, brows=.8, blink=lt - 1.8)
        dolly(u, (.45, -.95, 1.25), (-.10, -.75, 1.35), (.0, 2.7, 1.18), (.05, 2.7, 1.22), 22, (-.05, .05))
        return {}
    return anim
