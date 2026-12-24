"""FILM 43, scene 4: the man with one hand.

Lines: 0 Z a man with one hand saw it... in the year 1869! | 1 B and how does he row with one hand?! | 2 Z he was the leader! with him nine men... and four boats! | 3 B I see three! where is the fourth?! | 4 Z the river smashed it at the start of the way! and its name: No Name! | 5 B a boat with no name! it knew what was waiting for it! | 6 Z then Powell saw... slanting rock under straight rock! | 7 B as if it were a torn book... with another book on top! | 8 Z exactly! and our question: who tore the book?"""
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
SOURCES = [(0, 0, "Wikipedia"), (2, 2, "Wikipedia"), (4, 4, "Wikipedia"), (6, 6, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_run)), dict(t0=w(1) - .3, f=live(s_oneoar)), dict(t0=w(2) - .3, f=live(s_ten)), dict(t0=w(3) - .3, f=live(s_three)),
            dict(t0=w(4) - .3, f=live(s_smash)), dict(t0=w(5) - .3, f=live(s_noname)), dict(t0=w(6) - .3, f=live(s_slant)), dict(t0=w(7) - .3, f=live(s_books)),
            dict(t0=w(8) - .3, f=live(s_eyes))]


WOODB = (.46, .25, .085)


def _gorge(k=1., w=5.2, h=13., look="riv43", foam=700, seed=3, y1=56):
    """The river between its walls. Returns the water."""
    P.air(look, k)
    r = np.random.default_rng(seed)
    for q in (-1, 1):
        path = [(q * (w + .9 * math.sin(.33 * y + q) + .5 * r.uniform(-1, 1)), y) for y in range(-6, y1, 3)]
        strata(path, -.6, h, 24, seed + q, .28, 2.2, rough=.5, step=.6, side=-q)
    strata([(-26, y1), (-8, y1 + 4), (0, y1 + 6), (9, y1 + 3), (26, y1)], -.6, h + 2, 18, seed + 9, .5, 3., rough=.8, step=1.)
    return U.Ocean(K.pbr("s_wtr", (.20, .115, .045), .08, coat=1., bump=.25, bscale=5, col2=(.13, .145, .060), cscale=1.6), x=(-7.5, 7.5), y=(-5, y1 + 2), n=(150, 190), foam=foam, dirs=((.25, 1, 1.5, 3.2), (.9, .6, 2.6, 3.6), (-.7, .9, 3.7, 4.4)))


def _hat(F, m=None):
    ha = m or mat("s_hat", (.16, .095, .045), .95, bump=.8, bscale=30)
    V.lathe("sht", [(.40, .335), (.39, .325), (.24, .350), (.255, .37), (.245, .54), (.18, .585), (.05, .555), (0, .55)], ha, F.H, n=60, sy=.92)
    V.lathe("sht", [(.258, .37), (.264, .37), (.262, .41), (.256, .41)], S0.LEATHER(), F.H, n=50, sy=.92)


def _powell(loc=(0, 0, 0), rot=0., s=1.):
    """The leader: a slouch hat, a big brown beard, a coat whose right sleeve is pinned up."""
    F = Z.folk("mason", loc, rot, s)
    _hat(F)
    be = mat("s_brd", (.15, .070, .028), .9, bump=1., bscale=30)
    r = random.Random(5)
    for i in range(30):
        a = lerp(-1.2, 1.2, (i % 15) / 14)
        ball(be, F.H, (.205 * math.sin(a), .01 - .225 * math.cos(a), (.075 if i < 15 else .0) + .06 * abs(a) + r.uniform(-.02, .02)), r.uniform(.050, .066))
    q, o, hd = F.A[0]
    for ob in (o, hd):
        ob.scale = (.0001,) * 3
        for c in ob.children_recursive if hasattr(ob, "children_recursive") else []:
            c.scale = (.0001,) * 3
    cl = o.data.materials[0] if getattr(o, "data", None) and o.data.materials else S0.LEATHER()
    K.tube("slv", [(q * .22, 0, .78), (q * .31, -.02, .66), (q * .30, -.10, .56), (q * .23, -.17, .60)], .075, cl, F.B, [1.1, 1.05, .95, .6])
    ball(O.BRASS(), F.B, (q * .24, -.215, .61), .016)
    return F


def _man(i, s=1.):
    F = Z.folk(("clerk2", "sailor", "clerk1", "diver", "mason")[i % 5], (0, 0, -9), 0, s)
    if i % 5 != 1:
        _hat(F, mat("s_ht%d" % (i % 3), ((.30, .20, .09), (.10, .075, .05), (.22, .070, .035))[i % 3], .95, bump=.8, bscale=30))
    return F


def _bt(s=1., c=0):
    return L_rowboat(s, c)


def L_rowboat(s=1., c=0):
    import lake
    E = lake.rowboat((0, 0, 0), 0., s, (WOODB, (.36, .17, .055), (.30, .33, .13), (.30, .15, .06))[c % 4])
    return E


def s_run(S, T):
    """1869, broad daylight: a brown river throws itself between burning walls, and down it comes a boat; in it stands, legs apart, a man with a slouch hat, one hand on a rope, the other sleeve pinned up; behind him the other boats jump."""
    oc = _gorge(1.1)
    B = [L_rowboat(1.25 if i == 0 else 1.15, i) for i in range(4)]
    F = _powell(s=.92)
    M_ = [_man(i, .78) for i in range(5)]
    RP = K.tube("rop", [(0, 0, 0)] * 5, .014, mat("s_rop", (.52, .38, .18), .95), None)
    b = S0.burghi()
    keylight(1.3, (0, 4, 1.0))

    def anim(t, lt, u):
        oc.set(t, .42, foam=1.)
        X = [(.45 + .25 * math.sin(1.2 * t), lerp(6.5, 2.75, ease(u))), (-1.5, 11.5 - 3.4 * u), (1.4, 15. - 3.6 * u), (-.6, 19. - 3.8 * u)]
        for i, E in enumerate(B):
            x, y = X[i]
            oc.ride(E, x, y, PI / 2 + .20 * math.sin(1.1 * t + i), 1., -.02)
        bpy.context.view_layer.update()
        E = B[0]
        F.R.location = E.matrix_world @ Vector((.12, 0, .12))
        F.R.rotation_euler = (E.rotation_euler.y * .3, .10 * math.sin(2.2 * t), .12)
        F.pose(t, look=(.2, .15), wide=.55, brow=-.35, yaw=.10 * math.sin(t), nod=.02, tilt=.03, lean=-.05, talk=0, blink=lt - 1.4, a=(.34, -.30, 1.02 + .05 * math.sin(4 * t)), b=None, bob=.02)
        bpy.context.view_layer.update()
        h = F.R.matrix_world @ Vector((.31, -.28, .94))
        q = E.matrix_world @ Vector((-1.1, 0, .46))
        A.pts(RP, [tuple(q.lerp(h, j / 4) + Vector((0, 0, -.10 * math.sin(PI * j / 4)))) for j in range(5)])
        for i, m in enumerate(M_):
            E2 = B[1 + i % 3]
            m.R.location = E2.matrix_world @ Vector((.45 if i < 3 else -.45, 0, .02))
            m.R.rotation_euler = (.06 * math.sin(3 * t + i), .08 * math.sin(2.6 * t + i), 0)
            a = 5 * t + i
            m.pose(t + i, look=(0, 0), wide=.8, brow=.6, yaw=0, nod=.05, tilt=0, lean=.10 * math.sin(a), talk=0, blink=9, a=(.30, -.45 + .12 * math.cos(a), .72 + .08 * math.sin(a)), b=(-.30, -.45 + .12 * math.cos(a), .72 + .08 * math.sin(a)), bob=0)
        b.location = (0, 0, -20)
        dolly(u, (-2.3, -1.35, 1.5), (1.0, -1.15, .95), (0, 5, 1.2), (.35, 3.9, 1.15), 23, (.09, -.08))
        return {}
    return anim


def s_oneoar(S, T):
    """Burghi has a wash tub, one oar and one claw; he rows with all his might and turns round and round like a top, his eyes one turn behind; Ziad drifts past on a plank and watches."""
    oc = _gorge(1.05, seed=6)
    TB = K.empty("tub", (0, 0, 0))
    V.lathe("tub", [(0, .02), (.46, .02), (.52, .10), (.58, .46), (.62, .47), (.62, .43), (.56, .10), (0, .08)], S0.WAL(1), TB, n=60)
    for zz, rr in ((.14, .545), (.36, .585)):
        ring(IRON(), TB, (0, 0, zz), rr, .016)
    OR = K.empty("oar", (0, 0, 0))
    K.tube("oar", [(0, 0, 0), (1.35, 0, 0)], .028, S0.WAL(2), OR)
    ball(S0.WAL(2), OR, (1.55, 0, 0), (.26, .085, .020))
    b, z = S0.burghi(), S0.ziad()
    PL = hb(S0.WAL(0), None, (0, 0, 0), (1.0, .32, .05), bevel=.02)
    SP = [(ball(mat("s_foa", (.72, .74, .56), .9, bump=1., bscale=16), None, (0, 0, -9), .03), i / 26) for i in range(26)]
    keylight(1.3, (0, 3, 1.0))

    def anim(t, lt, u):
        oc.set(t, .20, foam=1.)
        an = 5.2 * lt * (1 - .55 * seg(u, .55, 1))
        x, y = .45 + .18 * math.sin(1.1 * t), 3.1
        oc.ride(TB, x, y, 0, .7, .0)
        zz = TB.location.z
        rw = math.sin(7 * lt)
        OR.location = (x + .36 * math.sin(an), y - .36 * math.cos(an), zz + .72)
        OR.rotation_euler = (0, .40 + .12 * rw, an - PI / 2 + .35 * rw)
        for o, f in SP:
            g = (f + 1.2 * lt) % 1
            a2 = an - 1.1 * g
            o.location = (x + (1.5 + .3 * g) * math.sin(a2), y - (1.5 + .3 * g) * math.cos(a2), zz + .1 + .55 * math.sin(PI * g) * (.5 + .5 * math.sin(40 * f)))
        z.location = (lerp(-2.2, -1.25, u), 3.9, oc.at(-1.6, 3.9) + .02)
        PL.location = (z.location.x, 3.9, z.location.z - .03)
        zi(T, t, z, (.52, -.24, 1.15, .4, .2), (-.52, -.24, 1.15, -.4, .2), 1, yaw=.40, brows=.7, tilt=.04 * math.sin(2 * t), blink=lt - .8)
        bu(T, t, lt, b, x, y, an, z=zz + .06, look=(-.8, .1), wide=1.2, brow=.7, tilt=.10, arms=(1.55 + .25 * rw, .4), blink=lt - 1.)
        dolly(u, (.9, -1.0, 1.9), (-.35, -1.15, 1.35), (.1, 3.2, .75), (.1, 3.2, .85), 25, (.05, -.06))
        return {}
    return anim


def s_ten(S, T):
    """From the eye of a bird: four boats in a row on the brown water like peas in a pod, ten hats, big and small; when Ziad counts, each hat is lifted; the shadow of the condor glides over them."""
    oc = _gorge(1.2, 4.2, 5, foam=500, seed=8, y1=30)
    B = [L_rowboat(1.3, i) for i in range(4)]
    F = _powell(s=.74)
    M_ = [_man(i, .70) for i in range(9)]
    HT = []
    for i in range(10):
        E = K.empty("lht", (0, 0, 0))
        m = mat("s_ht%d" % (i % 3), ((.30, .20, .09), (.10, .075, .05), (.22, .070, .035))[i % 3], .95, bump=.8, bscale=30)
        V.lathe("lht", [(.30, .0), (.29, -.01), (.18, .01), (.165, .13), (.12, .16), (0, .15)], m, E, n=40)
        HT.append(E)
    p = Paper(2.2)
    keylight(1.2, (0, 3, 1.0))

    def anim(t, lt, u):
        oc.set(t, .10, foam=.7)
        bpy.context.view_layer.update()
        n = 0
        for i, E in enumerate(B):
            x, y = (-2.25 + 1.42 * i) + .12 * math.sin(1.2 * t + i), 5.6 - .5 * i + .5 * u
            oc.ride(E, x, y, PI / 2 + .12 * math.sin(.9 * t + i), .7, 0)
        bpy.context.view_layer.update()
        pl = [(0, .40), (0, -.55), (1, .75), (1, 0.), (1, -.75), (2, .60), (2, -.50), (3, .75), (3, 0.), (3, -.75)]
        for n, (i, x) in enumerate(pl):
            f = F if n == 0 else M_[n - 1]
            q = B[i].matrix_world @ Vector((-x, 0, .06))
            f.R.location = q
            f.R.rotation_euler = (0, .05 * math.sin(2 * t + n), 0)
            k = math.sin(PI * seg(u, .06 + .075 * n, .24 + .075 * n))
            f.pose(t + n, look=(0, .9), wide=.8, brow=.6, yaw=0, nod=-.55, tilt=0, lean=0, talk=0, blink=9, a=(.22, -.22, lerp(.80, 1.42, k)), b=None if n == 0 else (-.26, -.35, .72), bob=0)
            s = f.R.scale.z
            HT[n].location = q + Vector((.10 * k * s, -.05, (1.42 + .34 * k) * s))
            HT[n].rotation_euler = (.30 - .2 * k, .30 * k, 0)
            HT[n].scale = (.0001,) * 3
        p.put(t, (lerp(-5, 5, u), 5.5, 6.6), -PI / 2, wing=1.05, lift=.1 * math.sin(3 * t), lean=.2)
        dolly(u, (-.8, 1.35, 4.6), (.5, 1.15, 4.2), (0, 5.4, .35), (0, 5.6, .40), 24, (-.08, .08))
        return {}
    return anim


def s_three(S, T):
    """Burghi on a rock in the stream counts boats with a spyglass longer than himself: one, two, three... and behind them only a hat that floats; he turns the glass round and looks through the other end."""
    oc = _gorge(1.05, seed=9)
    B = [L_rowboat(1.1, i) for i in range(3)]
    M_ = [_man(i, .74) for i in range(6)]
    RK = strata([(-1.35, 3.2), (-.35, 2.35), (.55, 2.3), (1.45, 3.1)], -.8, .16, 5, 61, .06, .4, rough=.06)
    del RK
    hb(ROCK(3), None, (.05, 3.1, .06), (1.15, .72, .07), bevel=.04)
    TL = K.empty("tel", (0, 0, 0))
    for i in range(4):
        cyl(O.BRASS() if i % 2 == 0 else S0.LEATHER(), TL, (.18 + .36 * i, 0, 0), .050 + .016 * i, .40, (0, PI / 2, 0))
        ring(O.BRASS(), TL, (.36 + .36 * i, 0, 0), .056 + .016 * i, .010, (0, PI / 2, 0))
    HT = K.empty("fht", (0, 0, 0))
    V.lathe("fht", [(.30, .0), (.29, -.01), (.18, .01), (.165, .13), (.12, .16), (0, .15)], mat("s_ht2", (.22, .070, .035), .95), HT, n=40)
    b = S0.burghi()
    keylight(1.3, (0, 3, 1.0))

    def anim(t, lt, u):
        oc.set(t, .26, foam=1.)
        for i, E in enumerate(B):
            oc.ride(E, 2.6 - 1.75 * i - 1.0 * u, 6.2 + .7 * i, PI + .1 * math.sin(t + i), .9, 0)
        oc.ride(HT, 3.3 - 1.6 * u, 4.9, 2 * t, .9, .02)
        bpy.context.view_layer.update()
        for n, f in enumerate(M_):
            f.R.location = B[n // 2].matrix_world @ Vector((.45 - .9 * (n % 2), 0, .04))
            f.R.rotation_euler = (0, .06 * math.sin(2 * t + n), 0)
            a = 4 * t + n
            f.pose(t + n, look=(0, 0), wide=.7, brow=.5, yaw=0, nod=.05, tilt=0, lean=.08 * math.sin(a), talk=0, blink=9, a=(.30, -.42 + .1 * math.cos(a), .72), b=(-.30, -.42 + .1 * math.cos(a), .72), bob=0)
        sw = ease(seg(u, .58, .72))
        rt = lerp(2.2, 1.25, seg(u, 0, .5)) - .25 * sw
        d = Vector((math.sin(rt), -math.cos(rt), 0))
        TL.location = Vector((.05, 3.0, 1.21)) + d * lerp(.28, 1.85, sw)
        TL.rotation_euler = (0, .02, rt - PI / 2 + PI * sw)
        bu(T, t, lt, b, .05, 3.0, rt, z=.14, look=(.0, .1), wide=lerp(.7, 1.35, sw), brow=lerp(-.3, 1., sw), tilt=.04, arms=(1.75, 1.75), blink=lt - 1.)
        dolly(u, (-1.7, -.95, 1.35), (-.7, -1.35, 1.55), (.5, 3.6, 1.0), (.4, 3.6, 1.0), 23, (-.05, .05))
        return {}
    return anim


def s_smash(S, T):
    """The fourth boat meets a rock: crack! it opens like a nut, planks, barrels and tins fly; three men land on a sandbank, wet as cats, one of them has saved the coffee pot."""
    oc = _gorge(1.1, seed=11)
    HB = [K.empty("hbt", (0, 0, 0)) for _ in range(2)]
    for q, H2 in zip((-1, 1), HB):                                                          # two halves of a hull
        n, m = 22, 13
        v = []
        for j in range(n):
            f = q * j / (n - 1)
            w = .55 * (1 - abs(f) ** 2.6) ** .7 + .012
            tp = .45 + .18 * abs(f) ** 2.4
            jag = .10 * (j == 0)
            for i in range(m):
                a = PI * i / (m - 1)
                v.append((1.5 * f - q * jag * (i % 2) * 1.6, -w * math.cos(a), tp - (tp + .16) * math.sin(a) ** .62))
        K.mesh("hbt", v, OK.grid(m, n), mat("s_nnm", (.30, .15, .06), .7, bump=.5, bscale=9), H2).modifiers.new("t", "SOLIDIFY").thickness = .04
    r = random.Random(4)
    PC = []
    for i in range(26):
        k = i % 4
        if k == 0:
            o = K.empty("pc", (0, 0, 0))
            V.lathe("pc", [(0, -.17), (.11, -.17), (.145, 0), (.11, .17), (0, .17)], S0.WAL(1), o, n=24)
        elif k == 1:
            o = cyl(IRON(), None, (0, 0, 0), .07, .15, n=24)
        else:
            o = hb(S0.WAL(i % 3), None, (0, 0, 0), (r.uniform(.15, .42), .05, .015), bevel=.004)
        PC.append((o, r.uniform(-2.2, 2.2), r.uniform(-1.4, .6), r.uniform(2.2, 4.2), r.uniform(-8, 8)))
    strata([(-1.0, 6.2), (-.3, 5.0), (.45, 4.9), (1.1, 6.0)], -.8, 1.15, 7, 71, .10, .5, rough=.10)
    K.mesh("snb", [(x, y, .10 * math.exp(-((x + 2.0) / 1.1) ** 2 - ((y - 3.9) / .9) ** 2) * 3 - .14) for y in np.linspace(2.4, 5.4, 20) for x in np.linspace(-3.8, -.2, 24)], OK.grid(24, 20), K.pbr("s_dun", (.62, .39, .145), .95, bump=.5, bscale=20, col2=(.72, .50, .21), cscale=.7), None)
    M_ = [_man(i, .82) for i in (0, 2, 4)]
    PT = K.empty("pot", (0, 0, -9))
    V.lathe("pot", [(0, 0), (.10, 0), (.095, .10), (.060, .19), (.05, .20), (0, .22)], K.pbr("s_ptm", (.045, .16, .10), .25, coat=1.), PT, n=30)
    K.tube("pot", [(-.09, 0, .08), (-.15, 0, .13), (-.18, 0, .18)], .018, K.pbr("s_ptm", (.045, .16, .10), .25, coat=1.), PT)
    SP = [(ball(mat("s_foa", (.72, .74, .56), .9, bump=1., bscale=16), None, (0, 0, -9), .04), r.uniform(-1.5, 1.5), r.uniform(-.8, .4), r.uniform(2, 4.4)) for _ in range(50)]
    keylight(1.3, (0, 4, 1.0))

    def anim(t, lt, u):
        oc.set(t, .34, foam=1.)
        h = .20
        for q, H2 in zip((-1, 1), HB):
            if u < h:
                f = u / h
                H2.location, H2.rotation_euler = (.15, lerp(9.5, 5.2, f ** 1.4), oc.at(.15, 6) * .5 + .05), (0, 0, PI / 2)
            else:
                g = seg(u, h, .75)
                H2.location = (.15 + q * 1.5 * ease(g) + q * .15, 5.0 - .9 * g, .10 + .5 * math.sin(PI * min(1, g * 1.6)) * (g < .62) + .05 * math.sin(3 * t))
                H2.rotation_euler = (.5 * g * q, -.5 * g, PI / 2 - q * 1.1 * ease(g))
        d = max(0, (u - h)) * (lt / max(u, 1e-6))
        for o, vx, vy, vz, w in PC:
            z_ = .4 + vz * d - 2.9 * d * d
            o.location = (.15 + vx * min(d, 1.5), 4.8 + vy * d, max(oc.at(vx, 4.5) * .4, z_)) if u > h else (0, 0, -9)
            o.rotation_euler = (w * min(d, 1.4), .7 * w * min(d, 1.4), w)
        for o, vx, vy, vz in SP:
            z_ = .3 + vz * d - 4 * d * d
            o.location = (.15 + vx * d, 4.7 + vy * d, z_) if u > h and z_ > 0 else (0, 0, -9)
        for i, m in enumerate(M_):
            f = seg(u, h + .02 + .03 * i, .52 + .04 * i)
            on = u > h
            p0, p1 = Vector((.1, 5.0, .6)), Vector((-2.65 + .72 * i, 3.75 + .25 * (i % 2), .10))
            m.R.location = p0.lerp(p1, f) + Vector((0, 0, 1.5 * math.sin(PI * f))) if on else Vector((.1, lerp(9.5, 5.2, (u / h) ** 1.4), .15 + .02 * i))
            m.R.rotation_euler = (0, 2 * PI * f * (-1) ** i if 0 < f < 1 else .04 * math.sin(12 * t) * (f >= 1), 0)
            m.pose(t + i, look=(.6, -.1), wide=1.2, brow=1., yaw=.3, nod=.05, tilt=.05, lean=0, talk=0, blink=lt - .3 * i, a=(.26, -.36, 1.05 if i == 1 and f >= 1 else .8), b=(-.26, -.36, .8), bob=0)
        PT.location = M_[1].R.location + Vector((.20, -.34, .90)) if u > .55 else Vector((0, 0, -9))
        dolly(u, (1.4, -1.0, 1.55), (-.85, -.75, 1.45), (.1, 5, .8), (-.75, 4.6, .80), 22, (.08, -.07))
        return {}
    return anim


def s_noname(S, T):
    """A board comes swimming, the board with the name of the boat; Burghi fishes it out, wipes it: empty; he turns it: empty; he holds it up to his ear; he takes off his lamp band in respect."""
    oc = _gorge(1., seed=13)
    hb(ROCK(3), None, (.05, 3.1, .02), (1.6, .8, .10), bevel=.05)
    strata([(-1.7, 3.0), (-.6, 2.3), (.7, 2.3), (1.8, 3.0)], -.9, .06, 5, 81, .06, .3, rough=.06)
    BD = K.empty("brd", (0, 0, 0))
    hb(mat("s_bdw", (.42, .235, .085), .8, bump=.8, bscale=12), BD, (0, 0, 0), (.62, .028, .17), bevel=.02)
    for a in ((0, .15, .60, .012), (0, -.15, .60, .012), (.59, 0, .012, .15), (-.59, 0, .012, .15)):
        for q in (-1, 1):
            hb(GOLD(), BD, (a[0], q * .030, a[1]), (a[2], .006, a[3]), bevel=.002)
    for q in (-1, 1):
        ball(IRON(), BD, (q * .54, -.034, 0), .018)
    b, z = S0.burghi(), S0.ziad()
    keylight(1.35, (0, 3, 1.0))

    def anim(t, lt, u):
        oc.set(t, .24, foam=1.)
        k = ease(seg(u, .10, .26))
        tn = ease(seg(u, .40, .58))
        ear = ease(seg(u, .72, .84))
        BD.location = l3((-1.6 + 1.1 * seg(u, 0, .1), 1.75, .06), (.18, 2.42, .98), k)
        BD.location.z += .25 * ear
        BD.location.x += .40 * ear
        BD.rotation_euler = (lerp(PI / 2, -.10, k), .9 * ear, .25 * math.sin(2 * t) * (1 - k) + PI * tn)
        z.location = (-1.15, 3.2, .10)
        zi(T, t, z, (.24, -.30, 1.05, .1, .1), (-.24, -.26, 1.0, -.1, .1), 1, yaw=.45, pitch=.10, brows=.4, blink=lt - .8)
        bu(T, t, lt, b, .18, 2.95, .0, z=.12, look=(.5 * ear, lerp(-.7, .2, ear)), wide=1., brow=lerp(.3, 1., seg(u, .5, .6)), tilt=.22 * ear, arms=(lerp(.9, 1.85, k), lerp(.9, 1.85, k)), blink=lt - 1.)
        dolly(u, (-.9, -.75, 1.45), (.45, -.55, 1.30), (0, 3., .95), (.08, 3., 1.05), 26, (-.05, .05))
        return {}
    return anim


def _slant(y=9., x0=-9, x1=9, z0=0., zc=3.4, top=8.5, ang=.30, seed=5, d=.0):
    """The wall that he saw: thick slanting layers, cut off flat; on the cut lie straight layers."""
    r = random.Random(seed)
    n = 34
    w = (x1 - x0 + 10) / n
    for i in range(n):                                                                    # slanting slabs, sheared
        a = x0 - 7 + w * i
        s = 1 / math.tan(ang)
        o = r.uniform(-.10, .10)
        q = [(a, z0), (a + w * .985, z0), (a + w * .985 + s * (zc - z0), zc), (a + s * (zc - z0), zc)]
        v = [(x, y + o, zz) for x, zz in q] + [(x, y + 1.2, zz) for x, zz in q]
        K.mesh("sln", v, [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], (SCHIST(i) if i % 3 == 0 else ROCK((6, 3, 0, 4)[i % 4])), None, smooth=False).modifiers.new("b", "BEVEL").width = .03
    strata([(x0, y + .1), (0, y), (x1, y + .1)], zc, top, 12, seed + 3, .10, .25, rough=.08, mats=[ROCK(q) for q in (2, 1, 5, 2, 7, 1)])


def s_slant(S, T):
    """The water grows calm. Powell on a chair that is strapped to the deck; he lifts his head, and the hat slides back: over the river stands the wall: below, layers like fallen books; a clean cut; on it, layers as level as a table."""
    oc = _gorge(1.1, 8.5, 13, seed=15, foam=0, y1=40)
    _slant(11.5, -9, 9, -.5, 3.1, 9., .42)
    B = L_rowboat(1.7, 1)
    CH = K.empty("chr", (0, 0, 0))
    hb(S0.WAL(1), CH, (0, 0, .42), (.26, .25, .025), bevel=.01)
    for x in (-.23, .23):
        for y in (-.21, .21):
            cyl(S0.WAL(1), CH, (x, y, .21), .022, .42)
        cyl(S0.WAL(1), CH, (x, .22, .72), .022, .62)
    for j in range(3):
        hb(S0.WAL(2), CH, (0, .22, .62 + .16 * j), (.23, .012, .045), bevel=.01)
    F = _powell(s=.95)
    CN = glow("s_cut", (1, .56, .15), 2.2)
    LN = K.tube("cut", [(x, 11.28, 3.1 + .02 * math.sin(3 * x)) for x in np.linspace(-9, 9, 60)], .028, CN, None)
    b = S0.burghi()
    keylight(1.1, (0, 4, 1.0))

    def anim(t, lt, u):
        oc.set(t, .07, foam=0)
        oc.ride(B, -.9, lerp(4.0, 4.9, u), PI / 2 + .1, .7, .02)
        bpy.context.view_layer.update()
        CH.location = B.matrix_world @ Vector((-.1, 0, .10))
        CH.rotation_euler = (0, 0, PI - .30)
        F.R.location = B.matrix_world @ Vector((-.1, 0, .13))
        F.R.rotation_euler = (0, 0, PI - .30)
        up = ease(seg(u, .10, .38))
        F.pose(t, look=(0, .3), wide=1.1, brow=.8, yaw=.0, nod=lerp(.25, -.40, up), tilt=.04, lean=0, talk=0, blink=9, a=(.32, -.30, lerp(.75, 1.10, up)), b=None, bob=0)
        LN.data.bevel_factor_end = seg(u, .45, .80)
        b.location = (0, 0, -20)
        dolly(u, (.25, 1.35, 1.35), (.65, 1.05, 1.65), (-.35, 7, 1.75), (-.1, 9, 2.75), 21, (-.03, .04))
        return {}
    return anim


def s_books(S, T):
    """On the walnut desk Burghi builds it: a thick old book that stands aslant, its upper half torn off along a ragged line; and on the torn edge he lays, very carefully, a second book, flat; it does not wobble."""
    S0.library(1.0)
    hb(S0.WAL(0), None, (0, 2.35, .70), (1.9, .72, .05), bevel=.02)
    hb(ROCK(3), None, (0, 2.5, .36), (1.75, .58, .30), bevel=.03)
    r = random.Random(7)
    E = K.empty("tbk", (-.10, 2.25, .755))
    n = 15
    for i in range(n):                                                                    # slanting pages, cut off
        x = -.62 + .072 * i
        h = .40 + r.uniform(-.018, .018)
        s = .55
        v = [(x, -.36, 0), (x + .062, -.36, 0), (x + .062 + s * h, -.36, h), (x + s * h, -.36, h + r.uniform(-.01, .03))]
        v += [(a, .36, c) for a, _, c in v]
        K.mesh("tbk", v, [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], SCHIST(i) if i in (0, n - 1) else ROCK((6, 3, 0, 4, 1)[i % 5]), E, smooth=False)
    for i in range(24):
        x = -.42 + .043 * i
        K.mesh("tbs", [(x, -.365, .39), (x + .04, -.365, .39), (x + .02 + r.uniform(-.01, .01), -.365, .43 + r.uniform(0, .035))], [(0, 1, 2)], glow("s_torn", (.80, .66, .40), .55), E)
    F_ = K.empty("fbk", (0, 0, 0))
    for i in range(7):
        hb(SCHIST(0) if i in (0, 6) else ROCK((2, 1, 5, 2, 7)[i - 1]), F_, (0, 0, .02 + .042 * i), (.66 if i in (0, 6) else .63, .40, .019), bevel=.006)
    b, z = S0.burghi(), S0.ziad()
    keylight(1.2, (0, 2.4, 1.0))

    def anim(t, lt, u):
        dn = ease(seg(u, .30, .60))
        rl = seg(u, .66, .74)
        F_.location = (.03, 2.25, lerp(1.72, 1.185, dn))
        F_.rotation_euler = (0, .10 * (1 - dn) * math.sin(4 * t), 0)
        z.location = (-1.55, 3.35, 0)
        zi(T, t, z, (.24, -.30, 1.05, .1, .1), (-.24, -.26, 1.0, -.1, .1), 1, yaw=.45, pitch=.10, brows=.7, blink=lt - .8)
        bu(T, t, lt, b, .10, 3.10, 0, z=.66, look=(0, lerp(-.2, -.75, dn) + .8 * rl), wide=lerp(.7, 1.15, rl), brow=lerp(-.2, .8, rl), tilt=.04 * math.sin(3 * t), arms=(lerp(2.4, 1.65, dn) + .5 * rl, lerp(2.4, 1.65, dn) + .5 * rl), blink=lt - 1.)
        dolly(u, (.95, -.05, 1.75), (-.55, -.15, 1.60), (0, 2.5, 1.36), (0, 2.5, 1.30), 25, (.05, -.05))
        return {}
    return anim


def s_eyes(S, T):
    """The lamps go out one by one; in the dark niches between the shelves eyes open: a wet pair, a cold pair, a stony pair, and a pair that glows; Burghi moves closer to Ziad."""
    P.air("lib43", .42)
    S0.flags((17, 15), 4.2)
    strata([(-10, -2), (-6.3, 2.2), (-5.2, 5.8), (-3.6, 6.9), (0, 7.1), (3.6, 6.9), (5.2, 5.8), (6.3, 2.2), (10, -2)], 0, 4.8, 15, 5, .14, .30, rough=.07)
    N_ = []
    for i, (x, y, zz) in enumerate(((-2.75, 5.9, 1.45), (-1.05, 6.25, 2.30), (1.15, 6.25, 2.15), (2.85, 5.9, 1.35))):
        ball(mat("s_voi", (.004, .006, .005), 1.), None, (x, y + .22, zz), (.64, .32, .60))
        lid = (S0.WATER(), K.pbr("s_ice", (.42, .60, .48), .12, coat=1.), ROCK(3), K.pbr("s_hot2", (.52, .105, .018), .5, emit=(1, .27, .035), es=.5))[i]
        N_.append((S0.Eyes(K.empty("nch", (x, y - .16, zz)), (0, 0, 0), 1.7, gap=.11, lid=None, brow=lid), i))
    LP = [S0.lamp(x, y, 2.9, 0, 1., 4.) for x, y in ((-2.2, 3.2), (0, 3.6), (2.2, 3.2))]
    LL = [K.light("SPOT", (x, y, 2.9), 0, (1, .76, .42), .15, (x, y + .01, 0), angle=125, blend=.8) for x, y in ((-2.2, 3.2), (0, 3.6), (2.2, 3.2))]
    FL = K.light("AREA", (0, 3.2, 2.2), 22, (1, .80, .5), 1.4, (0, 6.2, 1.8))
    FL.visible_glossy = False
    z, b = S0.ziad(), S0.burghi()
    keylight(.75, (0, 2.8, 1.2))

    def anim(t, lt, u):
        for i, q in enumerate(LL):
            on = 1 - seg(u, .10 + .10 * i, .13 + .10 * i)
            q.data.energy = 300 * on
        for i, q in enumerate(LP):
            q.rotation_euler.y = .06 * math.sin(1.7 * t + i)
        for E, i in N_:
            k = seg(u, .38 + .11 * i, .44 + .11 * i)
            E.E.scale = (1.7, 1.7, 1.7 * max(.001, k))
            E.put((.7 * math.sin(.9 * t + i) * (1 if i % 2 else -1), -.35), (.6, .4, .5, 1.)[i], lt - (.7 + .37 * i), (.3, -.6, -1., .5)[i])
        z.location = (-.42, 3.0, 0)
        zi(T, t, z, (.34, -.32, 1.22, .3, .3), (-.24, -.26, 1.0, -.1, .1), 1, yaw=.25 * math.sin(1.1 * t), brows=.8, blink=lt - .8)
        bu(T, t, lt, b, lerp(.95, .38, ease(seg(u, .5, .75))), 2.9, -.20, look=(.6 * math.sin(2.1 * t), .3), wide=1.35, brow=1.1, tilt=-.10 * seg(u, .5, .7) + .02 * math.sin(20 * t), arms=(1.5, 1.2), blink=lt - 1.)
        dolly(u, (.5, -1.0, 1.35), (-.2, -1.65, 1.45), (0, 3.6, 1.35), (0, 4., 1.55), 23, (.03, -.04))
        return {}
    return anim
