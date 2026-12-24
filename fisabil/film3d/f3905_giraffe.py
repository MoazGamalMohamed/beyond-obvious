"""FILM 39, scene 5: a giraffe in a tea cup.

Lines: 0 B Ziad! the tower is sinking! all of it! | 1 Z a whole tower... in three metres of water! | 2 B impossible! like a giraffe in a tea cup! | 3 Z they stood on the land and looked... and nobody understood! | 4 B I understand! the plug was under it! | 5 Z then the water began to turn... slowly... then faster and faster! | 6 B how wide is this whirl? | 7 Z four hundred metres! like four playing fields! | 8 B I'll put the plug back! where did I put it?!"""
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
    import plug as Q
    import punch as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from plug import Plug, whirl
    from punch import key
    from rogue import GOLD, IRON, RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Wikipedia"), (5, 5, "Damn Interesting"), (7, 7, "MSHA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_sink)), dict(t0=w(1) - .3, f=live(s_tip)), dict(t0=w(2) - .3, f=live(s_giraffe)), dict(t0=w(3) - .3, f=live(s_crew)),
            dict(t0=w(4) - .3, f=live(s_secret)), dict(t0=w(5) - .3, f=live(s_swirl)), dict(t0=w(6) - .3, f=live(s_tape)), dict(t0=w(7) - .3, f=live(s_fields)),
            dict(t0=w(8) - .3, f=live(s_search))]


def bank(x=(-6, 6), y=1.6, z=.0, seed=1, d=3.2):
    """A tongue of land in front, its edge at y + d/2."""
    K.terrain("bk2", mat("g_bnk", (.150, .165, .050), .95, bump=.7, bscale=8, col2=(.27, .20, .080), cscale=1.2), (x[1] - x[0], d), 90,
              lambda a, b: z - .45 * max(0, b - d / 2 + .5) ** 1.2 + .05 * K.fbm(a, b, seed, 3)).location = ((x[0] + x[1]) / 2, y, 0)


def s_sink(S, T):
    """The tower goes: deck, lamps, cabin, one storey after the other slides straight down into the red water, foam boils round it; in front Burghi hops up and down on the bank and points with both arms."""
    Q.shore("daw39", 1.2, y=24., x=(-24, 24), house=False)
    L.key(1.1, (-.8, 2.6, .8))
    lk = whirl((1.0, 11.5, 0), 2.6)
    tw = Q.Tower((1.0, 11.5, 0), 1.45)
    bank(y=1.7)
    b = Q.burghi()
    sp = [U.spray(170, 30 + i) for i in range(4)]

    def anim(t, lt, u):
        k = ease(seg(u, .05, 1.05))
        lk(t, .25 * k)
        tw.set(t, 0, 1. if u < .55 else (math.sin(40 * t) > 0) * (u < .8))
        tw.E.location.z = -7.4 * k
        tw.E.rotation_euler.y = .16 + .10 * math.sin(2.2 * t) * (1 - k)
        for i, f in enumerate(sp):
            q = (lt * .9 + .25 * i) % 1.
            a = 1.7 * i + int(lt * .9 + .25 * i) * 2.1
            f(q, (1.0 + 1.2 * math.cos(a), 11.3 + 1.0 * math.sin(a), 0), 3.4, 1.2, r=.05)
        h = abs(math.sin(7 * t))
        bu(T, t, lt, b, -.95, 2.35, -2.1 + 1.9 * seg(u, .50, .62), z=.02 + .10 * h, wide=1., look=(.4, .3), brow=-.8, tilt=.08 * math.sin(7 * t), arms=(1.7 + .4 * h, 2.0 - .4 * h), blink=lt - 2.6)
        dolly(u, (-1.4, -1.3, 1.30), (-.7, -.8, .95), (.25, 6.0, 1.9), (.15, 6.0, 1.15), 22, (-.05, .04))
        return {}
    return anim


def s_tip(S, T):
    """Only the brass wheel at the very top still looks out, turns round once more and slips under with a small bubble; Ziad stands beside it in the lake up to his knees and measures with his hand."""
    Q.shore("daw39", 1.15, y=18.)
    L.key(1.1, (0, 3.2, 1.))
    lk = whirl((.85, 3.1, 0), .5)
    z = Q.ziad((-.40, 3.3, -.46), .30)
    tw = Q.Tower((1.10, 3.15, 0), 1.)
    sp = U.spray(90, 7)
    rg = [K.tube("rgg", [(math.cos(a), math.sin(a), 0) for a in np.linspace(0, 2 * PI, 60)], .012, mat("g_foa", (.86, .82, .62), .7), None) for _ in range(3)]

    def anim(t, lt, u):
        lk(t, 0)
        zz = lerp(-4.95, -6.25, ease(seg(u, .1, .85)))
        tw.set(t, 0, 1)
        tw.E.location.z = zz
        tw.E.rotation_euler.z = 1.2 * u
        sp(lt - .1 - u * 0, (.85, 3.1, 0), 1.0, .6, r=.014)
        zi(T, t, z, (.52, -.34, 1.02 + .04 * math.sin(4 * t), .7, .0), (-.36, -.24, 1.1, .4, .5), ease(seg(lt, .1, .5)), yaw=.50 - .75 * seg(u, .55, .75), pitch=.20 * (1 - seg(u, .55, .75)), brows=1., blink=lt - 1.4)
        for i, o in enumerate(rg):
            q = (.5 * t + i / 3) % 1
            r = .25 + 1.1 * q
            o.scale, o.location = (r, r, 1 - .9 * q), (.85, 3.12, .012 - .05 * (q > .95))
        dolly(u, (1.35, -.10, .55), (.75, .15, .85), (.25, 3.1, .62), (.10, 3.1, .85), 23, (.05, -.04))
        return {}
    return anim


def giraffe(s=1.):
    """A giraffe, head up +z, body at the bottom: patches, small horns, worried eyes. Returns (E, head)."""
    E = K.empty("grf", (0, 0, 0))
    E.scale = (s,) * 3
    c, d = mat("g_gf", (.78, .50, .16), .7, bump=.2, bscale=40), mat("g_gf2", (.34, .13, .035), .8)
    K.tube("grf", [(0, 0, 0), (.01, 0, .6), (0, 0, 1.25)], .13, c, E, [1.5, 1., .72])
    q = random.Random(4)
    for i in range(34):
        zz = .04 + 1.12 * (i / 34)
        a = 2.4 * i
        r = .13 * (1.5 - .5 * min(1, zz / .6) - .28 * max(0, zz - .6) / .65)
        ball(d, E, (r * .96 * math.cos(a), r * .96 * math.sin(a), zz), (.030 + .042 * q.random(), .016, .045 + .03 * q.random()), (0, 0, a + PI / 2))
    H_ = K.empty("grh", (0, -.02, 1.30), E)
    ball(c, H_, (0, -.02, .05), (.115, .13, .11))
    ball(mat("g_gf3", (.86, .66, .36), .7), H_, (0, -.17, -.01), (.080, .13, .070))
    for sd in (-1, 1):
        ball(d, H_, (sd * .030, -.285, .015), (.013, .010, .016))
        cyl(c, H_, (sd * .050, .03, .19), .016, .13, (.1, sd * .12, 0), 20)
        ball(d, H_, (sd * .058, .035, .265), .026)
        ball(c, H_, (sd * .165, .03, .10), (.075, .022, .036), (0, sd * -.35, 0))
    import sea5 as Z5
    ey = Z5.eyes(H_, .042, .070, -.105, .085)
    return E, H_, ey, Z5


def s_giraffe(S, T):
    """A tea glass on a table; into it, with a last worried look at us, sinks a giraffe: the neck goes down and down though the glass is only a hand high; one bubble."""
    P.air("hol39", .9)
    key(1.1, (0, 2.8, .8))
    box(O.WOOD(1), None, (0, 3.0, -.06), (7, 3.4, .12), bevel=.03)
    g, z0 = Q.glass((0, 2.9, 0), 1.0)
    E, H_, ey, Z5 = giraffe(1.05)
    bb = [ball(K.pbr("g_bub", (.80, .62, .30), .03, coat=1., alpha=.35), None, (0, 0, -9), (.03,) * 3) for _ in range(6)]
    b = Q.burghi()
    sp = U.spray(60, 5, (.62, .30, .06))

    def anim(t, lt, u):
        k = ease(seg(u, .08, .92))
        E.location = (0, 2.9, lerp(.30, -.80, k))
        E.rotation_euler.z = .20 * math.sin(1.5 * t)
        H_.rotation_euler = (-.25 * k, .10 * math.sin(3 * t), .3 * math.sin(1.1 * t))
        Z5.look(ey, .3 * math.sin(2 * t), .5 * k - .2, .042, (lt - 1.1) % 1.3, .8)
        for i, o in enumerate(bb):
            q = (1.1 * t + i / 6) % 1
            a = 2.1 * i
            o.location = (.2 * math.cos(a), 2.9 + .2 * math.sin(a), .80 + .012)
            o.scale = (.035 * math.sin(PI * q),) * 3
        sp((lt * 1.4) % 1, (0, 2.85, .80), .9, .5, r=.012)
        bu(T, t, lt, b, -1.25, 3.25, .45, z=-.02, wide=1., look=(.7, .3 - .5 * k), brow=-.7, tilt=.08 * math.sin(3 * t), arms=(1.2, 1.7), shake=.4, blink=lt - 1.6)
        dolly(u, (.55, -.20, 1.35), (.10, .15, 1.20), (-.22, 2.9, .95), (-.25, 2.9, .85), 24, (.05, -.05))
        return {}
    return anim


def s_crew(S, T):
    """The crew in a row on the bank, coffee cups half way to their mouths; nobody moves; then one cup after the other falls out of the hands, plop, plop, plop, and nobody notices."""
    Q.shore("daw39", 1.2, y=20.)
    L.key(1.2, (0, 2.8, 1.))
    lk = whirl((0, 14, 0), 1.)
    bank(y=2.7, d=3.4)
    FF = [Q.miner(i, (-1.65 + .82 * i, 2.75 + .12 * (i % 2), .0), .05 * (2 - i)) for i in range(5)]
    cu = [K.empty("cup", (0, 0, 0)) for _ in FF]
    for c in cu:
        V.lathe("cup", [(0, 0), (.040, 0), (.055, .02), (.062, .095), (.056, .095), (.048, .024), (0, .014)], mat("g_cre", (.86, .78, .58), .7), c, n=40)
        ring(mat("g_cre", (.86, .78, .58), .7), c, (.075, 0, .05), .026, .008, (PI / 2, 0, 0))
    sp = [U.spray(40, 40 + i, (.24, .11, .035)) for i in range(5)]
    ZF = [1.1, 1.5, 1.9, 2.3, 9.]

    def anim(t, lt, u):
        lk(t, .3)
        for i, (f, c) in enumerate(zip(FF, cu)):
            q = max(0, lt - ZF[i])
            h = (.20, -.40, .86)
            f.pose(t, look=(.05 * (2 - i), .0), wide=.75, brow=1., nod=.02, tilt=.03 * math.sin(t + i), blink=(lt - .5 - .37 * i) % 2.7, a=h, b=None, talk=.0)
            r, y = -1.65 + .82 * i, 2.75 + .12 * (i % 2)
            zz = max(.02, .83 - 4.9 * q * q)
            c.location = (r + .20 * .96, y - .42, zz)
            c.rotation_euler = (0, min(1.5, 5 * q), 0)
            sp[i](q - .40, (r + .2, y - .42, .04), 1.0, .6, r=.014)
        zz = 0
        dolly(u, (-1.8, -.6, 1.05), (1.1, -.6, 1.05), (-1.0, 2.8, .92), (.55, 2.8, .90), 23, (-.03, .03))
        return {}
    return anim


def s_secret(S, T):
    """Burghi close to the camera, very quiet: he looks left, looks right, lifts his swim ring a little: under it he hides the black plug; the ring snaps shut again."""
    Q.shore("daw39", 1.1, y=16.)
    L.key(1.1, (0, 2.3, .8))
    lk = whirl((1, 9, 0), 1.6)
    bank(y=2.2, d=3.0)
    b = Q.burghi()
    rg = bpy.data.objects["grg"]
    pl = Plug(1.15, 24, bpy.data.objects["b_body"])

    def anim(t, lt, u):
        lk(t, .5)
        a = seg(lt, .05, .9)
        k = ease(seg(lt, .8, 1.1)) * (1 - ease(seg(lt, 2.0, 2.12)))
        bu(T, t, lt, b, .0, 2.4, 0, wide=.7, look=(math.sin(2 * PI * a) * (a < 1), -.1 - .3 * k), brow=.4, yaw=.45 * math.sin(2 * PI * a) * (a < 1), nod=.10, tilt=.05, arms=(.6 + .9 * k, .6 + .9 * k), blink=lt - 2.2)
        rg.location.z = .175 + .20 * k
        rg.rotation_euler.x = .25 * k
        pl.E.location, pl.E.rotation_euler = (0, -.30, .02), (PI / 2 - .35, 0, 0)
        tp = Vector((0, 2.06, .10))
        pl.chain([(-.16, 2.05, .30), (0, 1.98, .24 - .12 * k), (.16, 2.05, .30)])
        dolly(u, (-.25, .20, .72), (.12, .55, .66), (0, 2.3, .66), (0, 2.3, .62), 24, (.05, -.06))
        return {}
    return anim


def s_swirl(S, T):
    """From straight above: leaves, a plank and a lost helmet lie still on the water; they begin to walk, very slowly, in a circle; then in a spiral; then they race and shoot into the middle."""
    at = (0, 6, 0)
    P.air("daw39", 1.25)
    K.light("AREA", (-4, 1, 6), 420, (1, .80, .50), 3, at).visible_glossy = False
    lk = whirl(at, 2.6, 190, (18, 18), 1.7, 11)
    q = np.random.default_rng(5).random((46, 4))
    it = []
    for i in range(46):
        if i == 0:
            it.append(Q.lid(None, (0, 0, 0), 1.0))
        elif i < 5:
            e = K.empty("plk", (0, 0, 0))
            box(O.WOOD(i % 2), e, (0, 0, .01), (.95, .15, .05))
            it.append(e)
        else:
            e = K.empty("lef", (0, 0, 0))
            ball(mat("g_lv%d" % (i % 3), ((.62, .30, .030), (.40, .12, .030), (.22, .26, .050))[i % 3], .8), e, (0, 0, .012), (.10, .055, .010))
            it.append(e)
    D_ = 4.2
    kk = lambda x: .55 * x + 6.5 * x ** 3                                              # noqa: E731

    def anim(t, lt, u):
        k = ease(seg(u, .05, .9))
        lk(t * (.3 + k), k)
        for i, e in enumerate(it):
            r0 = .9 + 2.9 * q[i, 0]
            f = max(0., 1 - (u ** 2.6) * (1.6 - .9 * q[i, 0]))
            r = r0 * f + .15
            a = 2 * PI * q[i, 1] + kk(u) * (2.4 / (r + .5))
            x, y = at[0] + r * math.cos(a), at[1] + r * math.sin(a)
            e.location = (x, y, lk.h(x, y, t * (.3 + k), k) + .02 - 2 * (f <= 0))
            e.rotation_euler.z = a + 3 * q[i, 2]
        cam((.4 * math.sin(u), 5.0 - .4 * u, lerp(6.2, 4.6, ease(u))), (0, 6.0, 0), 22, roll=.9 * u ** 2)
        return {}
    return anim


def s_tape(S, T):
    """Burghi on the bank holds a measuring tape; its end has gone with the water: the yellow strip shoots out over the whirl, the case jumps in his hands and smokes."""
    Q.shore("hol39", 1.1, y=18.)
    L.key(1.1, (-.7, 2.5, .8))
    at = (1.0, 8.0, 0)
    lk = whirl(at, 2.8)
    bank(y=1.7)
    b = Q.burghi()
    cs = K.empty("cse", (0, 0, 0))
    cyl(O.BRASS(), cs, (0, 0, 0), .115, .075, (PI / 2, 0, 0), 60, .015)
    cyl(mat("g_dor", (.36, .10, .028), .6), cs, (0, -.04, 0), .07, .01, (PI / 2, 0, 0), 40)
    tp = K.mesh("tpe", [(0, 0, 0)] * 80, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(39)], mat("g_tpe", (.86, .55, .040), .5), None)
    pf = R.puff(24, 6, (.70, .62, .46))

    def anim(t, lt, u):
        lk(t, 1.)
        j = .015 * math.sin(60 * t)
        bu(T, t, lt, b, -.75, 2.35, .35, z=.02, wide=.9, look=(.8, .1), brow=-.4, tilt=.05 * math.sin(20 * t), nod=.0, arms=(1.45, 1.55), shake=1., blink=lt - .9)
        h = (Q.hand(b, 1) + Q.hand(b, -1)) / 2 + Vector((.06, -.06, .04 + j))
        cs.location = h
        a0 = 1.9 * t
        P_ = []
        for i in range(40):
            v = i / 39
            r = lerp(3.0, .5, v)
            a = -2.35 + 5.2 * v * (.4 + .6 * u) + .0 * a0
            x, y = at[0] + r * math.cos(a), at[1] + r * math.sin(a)
            zz = lk.h(x, y, t, 1.) + .05
            w = ease(min(1, v / .18))
            p = Vector(h).lerp(Vector((x, y, zz)), w) + Vector((0, 0, .02 * math.sin(30 * v - 20 * t)))
            for sd in (-1, 1):
                P_.append((p[0], p[1], p[2] + sd * .035 * (1 - .5 * w)))
        A.put(tp, np.array(P_))
        pf(tuple(h), (lt * 1.7) % 1, .25)
        dolly(u, (-1.7, -.5, 1.30), (-1.1, -.2, 1.55), (.15, 4.4, .55), (.25, 4.6, .50), 22, (.05, -.05))
        return {}
    return anim


def s_fields(S, T):
    """High over the lake: across the whirl from edge to edge lie four playing fields with white... ivory lines and small goals, end to end; they begin to bend towards the hole; a ball rolls."""
    at = (0, 9, 0)
    Q.shore("hol39", 1.1, n=11, y=24., x=(-26, 26))
    lk = whirl(at, 5.2, 190, (24, 22), 1.6, 12)
    g = [mat("g_fd%d" % i, c, .9, bump=.4, bscale=30) for i, c in enumerate(((.10, .235, .045), (.155, .29, .060)))]
    iv = mat("g_cre", (.86, .78, .58), .7)
    n = 24
    FD, LN = [], []
    for k in range(4):
        for s in range(6):
            FD.append((k, s, K.mesh("fld", [(0, 0, 0)] * (2 * 9), [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(8)], g[s % 2], None)))
        LN.append((k, [K.tube("fln", [(0, 0, 0)] * n, .022, iv, None) for _ in range(5)]))
    GO = []
    for k in range(4):
        for s in (-1, 1):
            e = K.empty("gol", (0, 0, 0))
            K.tube("gol", [(0, -.22, 0), (0, -.22, .22), (0, .22, .22), (0, .22, 0)], .018, iv, e)
            GO.append((k, s, e))
    bl = ball(iv, None, (0, 0, 0), .10)
    W0, H0 = 2.35, 1.35

    def anim(t, lt, u):
        lk(t, 1.)
        m = .55 * ease(seg(u, .35, 1.))

        def P_(x, y):
            x = x + at[0]
            y = y + at[1]
            h = lk.h(x, y, t, 1.)
            return (x, y, .34 * (1 - m) + (h + .06) * m + .10 * math.sin(1.5 * t + x) * (1 - m))
        app = [ease(seg(lt, .15 + .32 * k, .50 + .32 * k)) for k in range(4)]
        for k, s, o in FD:
            x0 = -2 * W0 + W0 * k + .05
            a, b_ = x0 + (W0 - .10) * s / 6, x0 + (W0 - .10) * (s + 1) / 6
            v = []
            for i in range(9):
                y = H0 * (i / 4 - 1)
                v += [P_(a, y), P_(b_, y)]
            v = np.array(v)
            v[:, 2] += 3.0 * (1 - app[k])
            A.put(o, v)
            o.hide_render = app[k] <= 0
        for k, L_ in LN:
            x0 = -2 * W0 + W0 * k + .05
            x1 = x0 + W0 - .10
            xm = (x0 + x1) / 2
            R4 = [[(x0, -H0 + 2 * H0 * i / 23) for i in range(24)], [(x1, -H0 + 2 * H0 * i / 23) for i in range(24)], [(x0 + (x1 - x0) * i / 23, -H0) for i in range(24)], [(x0 + (x1 - x0) * i / 23, H0) for i in range(24)], [(xm + .35 * math.cos(2 * PI * i / 23), .35 * math.sin(2 * PI * i / 23)) for i in range(24)]]
            for o, pp in zip(L_, R4):
                A.pts(o, [tuple(Vector(P_(*q)) + Vector((0, 0, .03 + 3.0 * (1 - app[k])))) for q in pp])
                o.hide_render = app[k] <= 0
        for k, s, e in GO:
            x0 = -2 * W0 + W0 * k + .05
            x = x0 + .06 if s < 0 else x0 + W0 - .16
            e.location = tuple(Vector(P_(x, 0)) + Vector((0, 0, 3.0 * (1 - app[k]))))
            e.hide_render = app[k] <= 0
            for c in e.children:
                c.hide_render = app[k] <= 0
        x = lerp(-3.8, -.4, ease(seg(u, .4, 1.)))
        bl.location = tuple(Vector(P_(x, .3 * math.sin(3 * x))) + Vector((0, 0, .12 if app[0] >= 1 else -9)))
        dolly(u, (-4.6, -4.0, 6.2), (2.6, -3.2, 5.0), (0, 8.2, 0), (0, 8.6, -.1), 24, (-.08, .08))
        return {}
    return anim


def s_search(S, T):
    """Burghi throws everything out of his fishing box: hooks, a boot, a fish tin, a lemon; he does not see that he is sitting on the plug; its chain hangs down behind him and rattles."""
    Q.shore("hol39", 1.1, y=18.)
    L.key(1.1, (0, 2.6, .7))
    lk = whirl((-1.4, 9.0, 0), 2.6)
    bank(y=2.3, d=3.2)
    b = Q.burghi()
    pl = Plug(1.9, 40)
    pl.E.location = (.10, 2.72, .0)
    bx = K.empty("fbx", (-.55, 2.15, .02))
    for x, y, sx, sy in ((0, -.19, .56, .03), (0, .19, .56, .03), (-.27, 0, .03, .40), (.27, 0, .03, .40)):
        box(mat("g_fbx", (.42, .110, .032), .5, coat=.5), bx, (x, y, .13), (sx, sy, .26))
    lp = K.empty("lbl", (0, .20, .26), bx)
    box(mat("g_fbx", (.42, .110, .032), .5, coat=.5), lp, (0, 0, .19), (.56, .03, .38))
    lp.rotation_euler.x = -.35
    TH = []
    for i in range(9):
        e = K.empty("thg", (0, 0, 0))
        if i % 4 == 0:
            box(mat("g_bt", (.20, .10, .040), .6, coat=.3), e, (0, 0, .06), (.13, .30, .11), bevel=.04)
            cyl(mat("g_bt", (.20, .10, .040), .6, coat=.3), e, (0, .08, .20), .07, .26, n=30)
        elif i % 4 == 1:
            cyl(O.BRASS(), e, (0, 0, 0), .10, .07, n=50)
            ring(GOLD(), e, (.05, 0, .04), .025, .006)
        elif i % 4 == 2:
            ball(mat("g_lem", (.88, .58, .040), .5), e, (0, 0, 0), (.095, .070, .070))
        else:
            K.tube("hok", [(0, 0, .16), (0, 0, 0), (.05, 0, -.07), (.10, 0, 0), (.09, 0, .04)], .012, GOLD(), e)
        TH.append(e)

    def anim(t, lt, u):
        lk(t, 1.)
        q = 2.8 * lt
        bu(T, t, lt, b, .10, 2.65, -.45, z=.27, wide=.95, look=(-.7, -.6 + .8 * (math.sin(q) > .6)), brow=-.7, nod=.22, tilt=-.12 + .06 * math.sin(q * 2), arms=(1.2 + .8 * abs(math.sin(q)), 1.2 + .8 * abs(math.cos(q))), blink=lt - 1.3)
        for i, e in enumerate(TH):
            v = lt - .05 - .30 * i
            sd = (-1) ** i
            if v < 0:
                e.location = (-.55, 2.15, -5)
                continue
            vx, vy = sd * (.55 + .13 * (i % 3)), -.35 + .5 * ((i * 7) % 5) / 4
            zz = .30 + 3.0 * v - 4.9 * v * v
            v2 = min(v, .70)
            e.location = (-.55 + vx * v2 * 1.8, 2.15 + vy * v2, max(.10, zz) if v < .70 else .10)
            e.rotation_euler = (5 * v2 * sd, 4 * v2, 3 * i)
        tp = pl.top()
        pl.chain([(.10, 2.98, .30), (.46, 2.72, .26), (.60, 2.45, .10 + .02 * math.sin(25 * t)), (.95, 2.25, .04)])
        dolly(u, (.70, -.15, 1.05), (.15, .05, .85), (-.05, 2.4, .62), (-.02, 2.5, .62), 23, (.04, -.05))
        return {}
    return anim
