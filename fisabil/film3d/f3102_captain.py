"""FILM 31, scene 2: the first captain, 1826, on a paper stage.

Lines: 0 Z in 1826 a French captain came home with strange news | 1 B did the whale eat him? | 2 Z he said: I saw a wave higher than thirty metres! | 3 B thirty?! a house of ten floors! | 4 Z and he had three witnesses | 5 B four liars in one ship! | 6 Z that is what they told him; the most famous scholar of his country laughed at him | 7 B why did they not believe him? | 8 Z they said: there is no wave higher than nine metres! | 9 B did they ask the wave?"""
import math
import random

try:
    import bpy
    import bronze as Z
    import cola as CO
    import godwit as P
    import kit as K
    import lost as O
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import taiga as A
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "Wikipedia"), (2, 2, "Wikipedia"), (4, 4, "APS News"), (6, 6, "APS News"), (8, 8, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_open)), dict(t0=w(1) - .3, f=live(s_whale)), dict(t0=w(2) - .3, f=live(s_wave)), dict(t0=w(3) - .3, f=live(s_floors)),
            dict(t0=w(4) - .3, f=live(s_witness)), dict(t0=w(5) - .3, f=live(s_four)), dict(t0=w(6) - .3, f=live(s_scholar)), dict(t0=w(7) - .3, f=live(s_why)),
            dict(t0=w(8) - .3, f=live(s_nine)), dict(t0=w(9) - .3, f=live(s_asked))]


def s_open(S, T):
    """The paper theatre: small curtains open on a sea of cut paper; the paper ship of 1826 sails home, a paper sun goes over it."""
    c = U.Cafe("stage", .55)
    U.paperstage()
    p = U.Paper()
    h = U.papership(s=1.15)
    K.light("AREA", (0, .2, 2.6), 60, (1, .86, .58), .8, (0, 2.2, 1.2))
    back = box(K.pbr("r_psk", (.62, .40, .16), .95, bump=.3, bscale=50), None, (0, 2.72, 1.6), (3.8, .02, 2.2), bevel=0)
    s = cyl(U.glow("r_psn", (1, .62, .16), .9), None, (0, 2.62, 1.9), .26, .02, (PI / 2, 0, 0))
    L_ = [O.curtain(-1.9, 0, 1.84, 2.52, .42, (.44, .105, .022), 70, .16, "pc1"), O.curtain(1.9, 0, 1.84, 2.52, .42, (.44, .105, .022), 70, .16, "pc2")]
    z = U.ziad((-2.35, 1.35, 0), .55)

    def anim(t, lt, u):
        c.set(t)
        k = ease(seg(lt, .5, 1.9))
        for q in L_:
            q[1](k, t)
        p.set(t, 1.)
        x = lerp(1.3, -.75, ease(seg(u, .15, 1)))
        h.location, h.rotation_euler = (x, 2.0 + .16 * 2.5, .74 + .05 * math.sin(2.4 * t)), (0, .07 * math.sin(2.4 * t + 1), 0)
        s.location = (lerp(-1.2, 1.1, u), 2.62, 1.75 + .35 * math.sin(PI * u))
        zi(T, t, z, (.40, -.35, 1.25, .1, .3), RR, 1, yaw=.4, brows=.4, blink=lt - 2.)
        back.location.x = .0
        dolly(u, (-.65, -2.35, 1.5), (-.15, -.95, 1.42), (-.25, 1.9, 1.25), (-.05, 1.9, 1.25), 21, (.04, -.03))
        return {}
    return anim


def s_whale(S, T):
    """Did the whale eat him? Burghi pushes a flat paper whale on a stick through the paper waves; its mouth opens and shuts over the ship."""
    U.Cafe("stage", .7)
    p = U.Paper(1.75, 4, 3.6, .55, .18)
    h = U.papership(s=.8)
    b = U.burghi()
    m = K.pbr("r_pwh", (.030, .085, .13), .9, bump=.3, bscale=50)
    w = K.empty("pwl", (0, 0, 0))

    def cut(pts, par, m_, y=0.):
        o = K.mesh("pwl", [(a, y, c) for a, c in pts], [tuple(range(len(pts)))], m_, par, smooth=False)
        o.modifiers.new("t", "SOLIDIFY").thickness = .012
    q = np.linspace(0, PI, 22)
    cut([(.55 * math.cos(a), .34 * math.sin(a)) for a in q] + [(-.50, -.02), (-.72, .16), (-.86, .10), (-.74, -.02), (-.84, -.16), (-.66, -.10), (-.5, -.08)], w, m)
    J = K.empty("pwj", (-.05, 0, -.02), w)
    cut([(.58, .02), (.50, -.12), (.2, -.20), (-.2, -.16), (-.4, -.04)], J, K.pbr("r_pw2", (.62, .55, .42), .9), .014)
    ball(O.IVOR(), w, (.30, -.02, .12), (.045, .02, .045))
    ball(O.INK(), w, (.31, -.036, .12), (.02, .012, .02))
    K.tube("pwl", [(-.1, .03, -.1), (-.1, .03, -.7)], .014, O.WOOD(0), w)

    def anim(t, lt, u):
        p.set(t, 1.)
        k = ease(u)
        w.location, w.rotation_euler = (lerp(-.55, .15, k), 2.02, .95 + .05 * math.sin(4 * t)), (0, -.12 + .1 * math.sin(3 * t), 0)
        J.rotation_euler.y = .55 * abs(math.sin(5 * t))
        h.location, h.rotation_euler = (lerp(.65, .95, k), 2.02, .78 + .04 * math.sin(3 * t)), (0, .16 * math.sin(5 * t), 0)
        bu(T, t, lt, b, -.95, 2.38, .35, z=.18, look=(.9, -.3), wide=.4, brow=.8, tilt=.10 * math.sin(4 * t), arms=(1.2, 1.7), blink=lt - .8)
        dolly(u, (.75, -.65, 1.35), (.05, -.55, 1.20), (-.1, 2., 1.02), (-.0, 2., 1.02), 21, (-.05, .05))
        return {}
    return anim


def s_wave(S, T):
    """I saw a wave higher than thirty metres: out of the rows one huge paper wave grows behind the small ship, up to the row of lamps and past it."""
    U.Cafe("stage", .45)
    U.paperstage()
    p = U.Paper()
    h = U.papership(s=.75)
    K.light("AREA", (-.6, .1, 2.8), 65, (1, .86, .58), .8, (.2, 2.2, 1.2))
    box(K.pbr("r_ps3", (.10, .15, .15), .95, bump=.3, bscale=50), None, (0, 2.72, 1.6), (3.8, .02, 2.2), bevel=0)

    def anim(t, lt, u):
        k = ease(seg(u, .30, .88))
        p.set(t, 1. + k, (1, lerp(1.1, .35, u), lerp(.05, 1.72, k)))
        h.location, h.rotation_euler = (-.45, 2.0 + .16 * 2.5, .74 + .30 * k + .05 * math.sin(2.4 * t)), (0, .10 * math.sin(2.4 * t) - .35 * k, 0)
        dolly(u, (-.75, -.35, .90), (.30, -.90, .82), (-.25, 2.1, 1.0), (.05, 2.1, 1.42), 21, (-.06, .05))
        return {}
    return anim


def s_floors(S, T):
    """A house of ten floors! Burghi stacks toy floors, each with one lit window, ten of them, up through the picture; on top sits a cat of a weather vane: a tiny ship."""
    c = U.Cafe("window", .8)
    b = U.burghi()
    F_ = []
    for i in range(10):
        e = K.empty("flr", (.55, 1.75, 0))
        box((U.CREAM(), U.TERRA())[i % 2], e, (0, 0, .125), (.62, .42, .225), bevel=.012)
        for j in (-1, 1):
            box(U.glow("r_flw", (1, .62, .20), 1.8), e, (j * .15, -.213, .13), (.13, .012, .12), bevel=0)
        F_.append(e)
    s = U.papership(s=.45)

    def anim(t, lt, u):
        c.set(t)
        n = 11 * seg(u, .03, .80)
        for i, e in enumerate(F_):
            k = seg(n, i, i + 1)
            e.location.z = .24 * i + 1.6 * (1 - k) ** 2 + (6 if k <= 0 else 0)
            e.rotation_euler.z = .05 * math.sin(i * 2.1) + .02 * math.sin(3 * t + .3 * i)
            e.location.x = .55 + .010 * i * math.sin(1.7 * t)
        k = seg(n, 10, 11)
        s.location = (.55 + .1 * math.sin(1.7 * t), 1.75, 2.42 + .8 * (1 - k) + (6 if k <= 0 else 0))
        bu(T, t, lt, b, -.42, 1.70, .35, look=(.7, lerp(-.5, 1, ease(u))), wide=.7, brow=-.3, tilt=-.10, nod=-.25 * ease(u), arms=(1.4, 1.8 + .7 * abs(math.sin(8 * lt)) * (u < .8)), blink=lt - 1.5)
        dolly(u, (-.35, -1.10, .85), (.35, -1.85, 1.35), (.05, 1.75, .85), (.12, 1.75, 1.42), 20, (.05, -.05))
        return {}
    return anim


def s_witness(S, T):
    """And he had three witnesses: three men in a row on the deck of a rocking boat raise one hand each, one after the other."""
    P.air("day31", 1.)
    o = U.Ocean(U.GLASSW(2), foam=0)
    bt = Z.Boat(1.6, False)
    F_ = [folk(k, (0, 0, 0), 0, .74) for k in ("sailor", "clerk2", "mason", "captain")]
    for i, f in enumerate(F_):
        f.R.parent = bt.E
        f.R.location, f.R.scale = ((-.62, -.22, .74, 1.12)[i], -.02, .34), (.44,) * 3

    def anim(t, lt, u):
        o.set(t, .45)
        o.ride(bt.E, 0, 5., .10 * math.sin(.7 * t), .6, .02)
        for i, f in enumerate(F_):
            k = ease(seg(u, .12 + .20 * i, .22 + .20 * i)) if i < 3 else 0
            f.pose(t + i, look=(0, .1), brow=.2, a=(.34, -.20, .75), b=(-.34 + .02 * k, -.20 - .05 * k, lerp(.75, 1.62, k)), blink=lt - .6 - .5 * i)
        dolly(u, (-1.1, .8, 1.15), (.9, 1.0, 1.35), (0, 5., 1.0), (0, 5., 1.0), 23, (-.05, .05))
        return {}
    return anim


def s_four(S, T):
    """Four liars in one ship! Burghi counts them on his claws, then slides four beads on the counting frame of the bar; the beads have worried faces."""
    c = U.Cafe("stage", .8)
    b = U.burghi()
    E = K.empty("cfr", (.55, 1.5, .85))
    for q in (-1, 1):
        box(O.WOOD(0), E, (q * .52, 0, .25), (.05, .06, .62))
        box(O.WOOD(0), E, (0, 0, .25 + q * .30), (1.09, .06, .05))
    K.tube("cfr", [(-.5, 0, .25), (.5, 0, .25)], .012, O.BRASS(), E)
    U.barrel((.55, 1.55, 0), 1.22)
    B4 = []
    for i in range(4):
        e = K.empty("bed", (0, 0, .25), E)
        ball((U.TERRA(), U.SAFF(), U.TEAL(), U.NAVY())[i], e, s=.092)
        for q in (-1, 1):
            ball(O.IVOR(), e, (q * .032, -.080, .025), (.026, .016, .028))
            ball(O.INK(), e, (q * .032, -.095, .022), (.011, .008, .012))
        B4.append(e)

    def anim(t, lt, u):
        c.set(t)
        for i, e in enumerate(B4):
            k = ease(seg(u, .10 + .17 * i, .22 + .17 * i))
            e.location.x = lerp(.40 - .19 * (3 - i) * .98, -.40 + .19 * i, k)
            e.rotation_euler.y = 5 * k * (1 - k)
        bu(T, t, lt, b, -.40, 1.72, .30, look=(.9, -.1), wide=.3, brow=.9, tilt=.06 * math.sin(7 * lt), arms=(1.3, 1.75 + .25 * math.sin(9 * lt)), blink=lt - 1.1)
        dolly(u, (.85, -.55, 1.45), (.10, -.65, 1.25), (.12, 1.6, 1.08), (.12, 1.6, 1.08), 21, (.06, -.05))
        return {}
    return anim


def s_scholar(S, T):
    """The most famous scholar of his country laughed: a lecture room of dark wood; the scholar at the high desk shakes with laughter, papers fly; far below small stands the captain."""
    P.air("har31", 1.)
    U.planks(-3, 7, 9)
    K.light("AREA", (-2.4, -1.5, 4), 150, (1, .78, .46), 1.2, (0, 3, 1.4)).visible_glossy = False
    K.light("AREA", (3, 1, 3), 60, (.5, .85, .9), 1.2, (0, 3, 1.2)).visible_glossy = False
    for i in range(24):
        box(O.WOOD(i % 3), None, (-6.55 + .7 * i, 5.4, 2.), (.66, .10, 4.), bevel=.03)
    box(O.WOOD(0), None, (.5, 3.6, .75), (1.9, .9, 1.5), bevel=.04)
    box(O.WOOD(1), None, (.5, 3.45, 1.52), (2.1, 1.1, .07), bevel=.02)
    f = folk("expert1", (.5, 4.05, 1.25), 0, 1.15)
    cp = folk("captain", (-.95, 1.9, 0), PI + .75, .82)
    for s in (-1, 1):
        O.lamp((.5 + s * 1.5, 4.4, 3.1), 1.1, 20)
    n = 26
    q = np.random.default_rng(5).random((n, 5))
    pp = []
    for i in range(n):
        pp.append(box(K.pbr("r_ppg", (.80, .70, .50), .95), None, (0, 0, -5), (.20, .28, .003), bevel=0))

    def anim(t, lt, u):
        s = math.sin(10 * t)
        f.pose(t, look=(-.4, -.6), lean=.10 + .08 * s, nod=.10 * s, brow=.8, talk=.5 + .5 * abs(s), a=(.36, -.30, .92 + .10 * s), b=(-.36, -.30, .92 - .10 * s), bob=.04, blink=9)
        cp.pose(t, look=(0, .7), nod=-.2, a=(.22, -.32, .62), b=(-.22, -.32, .62), blink=9)
        for i, o in enumerate(pp):
            k = (q[i, 0] + .22 * t) % 1
            o.location = (.5 + 2.2 * (q[i, 1] - .5) * (1 + k), 3.0 - 1.4 * k * q[i, 2], 2.0 + 1.6 * math.sin(PI * min(1, 1.3 * k)) * q[i, 3] - 2.2 * k * k)
            o.rotation_euler = (3 * k + 6 * q[i, 4], 5 * k * q[i, 1], 4 * q[i, 3])
        dolly(u, (-2.1, -.75, .75), (-.55, -.95, 1.15), (-.1, 3.2, 1.35), (.15, 3.2, 1.55), 20, (-.07, .05))
        return {}
    return anim


def s_why(S, T):
    """Why did they not believe him? Burghi peeks out between the two small theatre curtains, only his head and claws."""
    c = U.Cafe("stage", .55)
    U.paperstage()
    L_ = [O.curtain(-1.9, 0, 1.84, 2.52, .42, (.44, .105, .022), 70, .16, "pc1"), O.curtain(1.9, 0, 1.84, 2.52, .42, (.44, .105, .022), 70, .16, "pc2")]
    b = U.burghi()
    K.light("SPOT", (-.4, -.6, 2.9), 120, (1, .86, .58), .1, (0, 1.8, 1.4), angle=30, blend=.6)

    def anim(t, lt, u):
        c.set(t)
        for i, q in enumerate(L_):
            q[1](.20 * ease(seg(lt, .1, .7)), t)
        bu(T, t, lt, b, 0, 2.02, 0, z=.42 + .03 * math.sin(2 * t), look=(.6 * math.sin(2 * lt), 0), wide=.6, brow=-.7, tilt=.16 * math.sin(1.4 * lt), arms=(1.8, 1.8), blink=lt - .9)
        dolly(u, (.55, -.85, 1.25), (-.15, -.35, 1.45), (0, 1.9, 1.38), (0, 1.9, 1.42), 22, (.04, -.05))
        return {}
    return anim


def s_nine(S, T):
    """There is no wave higher than nine metres! A scholar's hand hangs a wooden lid over the paper sea; the wave bumps against it from below again and again, the lid jumps."""
    U.Cafe("stage", .5)
    U.paperstage()
    p = U.Paper()
    K.light("AREA", (.6, .1, 2.8), 65, (1, .86, .58), .8, (.0, 2.2, 1.2))
    box(K.pbr("r_ps4", (.42, .26, .10), .95, bump=.3, bscale=50), None, (0, 2.72, 1.6), (3.8, .02, 2.2), bevel=0)
    d = K.empty("lid", (0, 2.4, 1.32))
    box(O.WOOD(0), d, (0, 0, 0), (3.3, 1.1, .09), bevel=.02)
    for x in (-1.3, 1.3):
        K.tube("lid", [(x, 0, .04), (x, 0, 2.)], .014, U.SAFF(), d)
    for i in range(12):
        ball(O.BRASS(), d, (-1.5 + .273 * i, -.56, 0), .022)

    def anim(t, lt, u):
        s = max(0, math.sin(4.2 * lt)) ** 2
        p.set(t, 1.3, (1, .45 * math.sin(.7 * lt), .26 + .20 * s))
        d.location.z = lerp(2.5, 1.32, ease(seg(lt, .1, .7))) + .10 * max(0, s - .35)
        d.rotation_euler.y = .05 * s * math.sin(1.7 * lt)
        dolly(u, (.85, -.60, 1.75), (-.25, -.75, 1.05), (0, 2.2, 1.12), (0, 2.2, 1.12), 21, (-.05, .05))
        return {}
    return anim


def s_asked(S, T):
    """Did they ask the wave? Burghi bends down to the paper wave with the brass microphone; the wave (one row, a small curl with two eyes) looks at him and shrugs."""
    c = U.Cafe("stage", .8)
    p = U.Paper(1.62, 3, 3.6, .42, .16)
    b = U.burghi()
    m = U.mic((0, 50, 0), .25, 1.1)
    e = K.empty("pey", (0, 0, 0))
    for q in (-1, 1):
        ball(O.IVOR(), e, (q * .065, 0, 0), (.055, .022, .065))
        ball(O.INK(), e, (q * .065 - .015, -.018, .005), (.022, .014, .026))

    def anim(t, lt, u):
        c.set(t)
        h = .42 + .06 * math.sin(3 * t) + .10 * math.sin(PI * seg(u, .6, .85))
        p.set(t, .7, (2, .42, h))
        e.location, e.rotation_euler.y = (.42, 1.585, .42 + h * .72), .12 * math.sin(3 * t)
        bu(T, t, lt, b, -.42, 1.95, .45, look=(.9, -.3), wide=.4, brow=.5, tilt=.16, nod=.12, arms=(1.2, 1.55), blink=lt - .7)
        m.location, m.rotation_euler = (-.02, 1.52, .62), (0, .9, 0)
        dolly(u, (.75, -.55, 1.15), (.15, -.45, 1.05), (.02, 1.75, .95), (.05, 1.75, .95), 22, (.05, -.05))
        return {}
    return anim
