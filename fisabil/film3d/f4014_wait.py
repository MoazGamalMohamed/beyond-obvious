"""FILM 40, scene 14: a day to go, a day to come back.

Lines: 0 Z we have sent the command! a day to arrive... a day for the answer. | 1 B and now? has it arrived? | 2 Z one minute has passed! | 3 B and now? and now? and now?! | 4 Z sleep a little, Burghi... I will wake you. | 5 B I will never sleep! I am... not... asleep... | 6 Z Burghi! Burghi! his voice is back! | 7 B he speaks! the postman speaks! | 8 Z he says: I am still on the way!"""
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
    import post as S0
    from post import TOM, Letters, Postman, hb, keylight
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "NASA"), (6, 6, "NASA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_launch)), dict(t0=w(1) - .3, f=live(s_bench)), dict(t0=w(2) - .3, f=live(s_minute)), dict(t0=w(3) - .3, f=live(s_now)),
            dict(t0=w(4) - .3, f=live(s_cover)), dict(t0=w(5) - .3, f=live(s_nod)), dict(t0=w(6) - .3, f=live(s_back)), dict(t0=w(7) - .3, f=live(s_dance)),
            dict(t0=w(8) - .3, f=live(s_road))]


def clockface(par, loc, r, rot=(0, 0, 0)):
    """A station clock without figures: (root, hour hand empty, minute hand empty). Hands turn about y."""
    E = K.empty("clk", loc, par)
    E.rotation_euler = rot
    cyl(S0.INK(), E, (0, .03, 0), r * 1.08, .10, (PI / 2, 0, 0), 120, .02)
    ring(O.BRASS(), E, (0, -.02, 0), r * 1.03, r * .045, (PI / 2, 0, 0))
    cyl(mat("s_clf", (.86, .76, .52), .5), E, (0, -.022, 0), r, .01, (PI / 2, 0, 0), 120, .002)
    for i in range(12):
        a = 2 * PI * i / 12
        q = r * (.12 if i % 3 == 0 else .07)
        hb(S0.INK(), E, ((r * .88 - q / 2) * math.sin(a), -.030, (r * .88 - q / 2) * math.cos(a)), (r * (.022 if i % 3 == 0 else .012), .002, q / 2), (0, a, 0), 0)
    H_, M_ = K.empty("hhh", (0, -.036, 0), E), K.empty("hmm", (0, -.044, 0), E)
    hb(S0.INK(), H_, (0, 0, r * .22), (r * .030, .003, r * .28), bevel=.001)
    hb(S0.TOM(), M_, (0, 0, r * .34), (r * .020, .003, r * .44), bevel=.001)
    ball(GOLD(), E, (0, -.05, 0), r * .055)
    return E, H_, M_


def s_launch(S, T):
    """A slingshot as tall as a door on the edge of the deck; Ziad pulls the rubber back with a paper plane in it, lets go: it draws a thread of light past three planets into the depth."""
    st = S0.night(1500, 151)
    S0.sunlight((-.5, .66, -.42), 2.2)
    keylight(1.25, (-.8, 2.7, 1.2))
    U.planks(1.5, 3.7, 2.4, 0)
    SG = K.empty("slg", (.35, 3.0, 0))
    K.tube("slg", [(0, 0, 0), (0, 0, .85)], .055, S0.WALN(1), SG)
    for s in (-1, 1):
        K.tube("slg", [(0, 0, .82), (0, s * .20, 1.0), (0, s * .30, 1.30), (0, s * .30, 1.62)], .045, S0.WALN(1), SG)
        ring(S0.TOM(), SG, (0, s * .30, 1.52), .05, .012)
    RB = [K.tube("rbb", [(0, 0, 0)] * 3, .016, S0.TOM(), None) for _ in range(2)]
    PL = K.empty("ppl", (0, 0, 0))
    v_ = [(.26, 0, 0), (-.18, -.17, .03), (-.18, -.02, 0), (-.18, 0, -.08), (-.18, .02, 0), (-.18, .17, .03)]
    K.mesh("ppl", v_, [(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 5)], S0.PAPER(1), PL, smooth=False)
    z = S0.ziad((-1.05, 3.0, 0), 1.0)
    PS = []
    for i, (p, r_, k) in enumerate((((2.5, 8.5, 1.35), .42, "sat"), ((3.4, 13, 4.2), .75, "jup"), ((8.2, 19, 4.6), .9, "tit"))):
        e = S0.planet(k, r_, p, 160, 80)
        if k == "sat":
            S0.rings_(e, 1.32 * r_, 2.2 * r_)
            e.rotation_euler = (.4, .3, 0)
        PS.append(e)
    TL_ = K.tube("trl", [(0, 0, 0)] * 40, .018, glow("s_trl", (1, .70, .26), 1.8), None, [.1] + [1] * 39)
    a0 = Vector((.35, 3.0, 1.55))

    def path(f):
        return a0 + Vector((3.5 * f, 15 * f ** 1.5 + .4 * f, 2.6 * f))

    def anim(t, lt, u):
        st(t)
        pu = ease(seg(u, .04, .34))
        go = seg(u, .38, .40)
        f = seg(u, .38, .95)
        h = Vector((lerp(.20, -.55, pu), 2.92, lerp(1.45, 1.30, pu)))
        p = h if u < .38 else path(f ** 1.1)
        PL.location = p
        PL.rotation_euler = (0, -.20, .12 + .9 * min(1, 2 * f))
        PL.scale = (1, 1, 1)
        for s, o in zip((-1, 1), RB):
            m_ = h if u < .38 else Vector((.35 + .22 * math.exp(-9 * f) * math.cos(70 * f), 3.0, 1.50))
            A.pts(o, [(.35, 3.0 + s * .30, 1.52), tuple(m_ + Vector((.06, s * .03, 0))), tuple(m_)])
        TL_.hide_render = f <= .005
        A.pts(TL_, [tuple(path((f ** 1.1) * i / 39)) for i in range(40)])
        for i, e in enumerate(PS):
            e.rotation_euler.z = .2 * t
        zi(T, t, z, (.30, -.42 + .0 * pu, 1.05, .8, .6), (-.10 - .2 * (1 - pu), -.52 + .20 * pu, 1.28, .9, .3 if u < .38 else .9), 1, yaw=-.25, pitch=-.05, lean=-.10 * pu, brows=.6, blink=lt - 1.1)
        dolly(u, (-1.65, -1.35, 1.15), (-.35, -1.55, 1.65), (.10, 4, 1.35), (.65, 4.4, 1.55), 21, (-.07, .06))
        return {}
    return anim


def bench(loc=(0, 0, 0), w=1.05):
    E = K.empty("bnc", loc)
    for i in range(4):
        hb(S0.WALN(1), E, (0, -.16 + .11 * i, .46), (w, .045, .018), bevel=.006)
    for i in range(3):
        hb(S0.WALN(1), E, (0, .24 + .02 * i, .62 + .13 * i), (w, .016, .050), (-.12, 0, 0), .006)
    for s in (-1, 1):
        K.tube("bnl", [(s * (w - .12), -.20, 0), (s * (w - .12), -.18, .44), (s * (w - .12), .20, .44), (s * (w - .12), .30, .98)], .022, S0.INK(), E)
        K.tube("bnl", [(s * (w - .12), .22, .44), (s * (w - .12), .28, 0)], .022, S0.INK(), E)
    return E


def s_bench(S, T):
    """A bench under a station clock on a platform among the stars; Burghi sits still... for one second; stands up on the bench, a telescope of rolled paper, sits down, stands up."""
    st = S0.night(1300, 152)
    S0.sunlight((-.5, .66, -.42), 1.8)
    keylight(1.2, (0, 2.8, 1.0))
    U.planks(1.6, 3.9, 2.6, 0)
    bench((0, 3.0, 0))
    K.tube("clp", [(1.35, 3.2, 0), (1.35, 3.2, 2.0)], .045, S0.INK(), None)
    CK, H_, M_ = clockface(None, (1.35, 3.12, 2.05), .34)
    S0.lamp((-1.3, 3.2, 2.4), 70, 1.1)
    b = S0.burghi()
    TB_ = cyl(S0.PAPER(1), None, (0, 0, 0), .055, .55, (0, 0, 0), 40, .002)

    def anim(t, lt, u):
        st(t)
        H_.rotation_euler.y, M_.rotation_euler.y = 1.9, .35
        k = seg(u, .22, .30) * (1 - seg(u, .52, .58)) + seg(u, .72, .80)
        z_ = .30 + .22 * k + .12 * math.sin(PI * (seg(u, .22, .30) + seg(u, .52, .58) + seg(u, .72, .80)) % PI)
        ft = .03 * math.sin(15 * t) * (1 - k)
        bu(T, t, lt, b, -.15, 2.92, .12 + .5 * k, z=z_ + abs(ft), look=(.8 * math.sin(3 * t) * (1 - k) + .5 * k, .5 * k), wide=.8, brow=.6, tilt=ft, arms=(1.2 + ft * 4, 1.25 + 1.15 * k), blink=lt - .8)
        TB_.location = (.24, 2.55, z_ + 1.33)
        TB_.rotation_euler = (1.25, 0, .5)
        TB_.hide_render = k < .7
        dolly(u, (.95, -1.1, 1.05), (-.45, -1.35, 1.45), (.25, 3, 1.18), (.30, 3, 1.28), 22, (.07, -.05))
        return {}
    return anim


def s_minute(S, T):
    """The clock fills the picture; its long hand creaks, gathers itself and jumps: one minute. Dust falls. Ziad's head comes up below the edge of the dial, a finger... an eyebrow raised."""
    st = S0.night(900, 153)
    keylight(1.3, (0, 2.8, 1.5))
    S0.sunlight((-.5, .66, -.42), 1.8)
    CK, H_, M_ = clockface(None, (.22, 3.0, 1.62), .92)
    for s in (-1, 1):
        ball(GOLD(), CK, (s * .70, -.02, .92), .10)
    ball(GOLD(), CK, (0, -.02, 1.10), .14)
    z = S0.ziad((-.62, 2.15, -.42), .15)
    DS = W.Dots(140, (.66, .54, .32), .15, "s_cdu")
    g = np.random.default_rng(4).random((140, 4))

    def anim(t, lt, u):
        st(t)
        a0 = .35
        sh = .012 * math.sin(50 * t) * seg(u, .10, .40) * (u < .42)
        j = seg(u, .42, .44)
        ov = .05 * math.exp(-9 * max(0, u - .44) * 3) * math.sin(60 * (u - .44)) * (u > .44)
        M_.rotation_euler.y = a0 - .03 * seg(u, .2, .4) + sh + (2 * PI / 60 + .03) * j + ov
        H_.rotation_euler.y = 1.9
        CK.rotation_euler.y = .02 * ov * 10
        f = np.clip(seg(u, .43, .95) * (1.3 - .4 * g[:, 0]), 0, 1)
        DS.set(np.stack([.22 + 1.7 * (g[:, 1] - .5), 2.85 - .2 * g[:, 2], 1.62 + .95 * np.sqrt(np.maximum(0, 1 - ((g[:, 1] - .5) * 1.8) ** 2)) * (1 - 2 * (g[:, 3] > .5)) - 1.6 * f * f - .2 * f], 1), .009 * (f > 0) * (1 - f))
        k = ease(seg(u, .50, .64))
        z.location.z = lerp(-1.5, -.18, k)
        zi(T, t, z, (.34, -.30, 1.0, .5, .5), (-.36, -.30, 1.0, .5, .5), 1, yaw=.45 - .45 * seg(u, .72, .82), pitch=-.22 * (1 - seg(u, .72, .82)), brows=.9 * seg(u, .72, .80), blink=lt - 9 if u < .82 else (u - .86) * 5)
        dolly(u, (.70, -.55, 1.45), (-.25, -.35, 1.62), (.15, 3, 1.55), (.02, 3, 1.58), 26, (.05, -.04))
        return {}
    return anim


def s_now(S, T):
    """And now? His head shoots out of a letter slot on the left; and now? out of the counter drawer on the right; and now?! upside down from the lamp."""
    st, LS = S0.office(1.15, seed=154)
    keylight(1.2, (0, 2.5, 1.3))
    C_, bl = S0.counter((.75, 2.35, 0), 1.3)
    mb = S0.mailbox((-1.0, 2.55, 0), 1.0, .2)
    b = S0.burghi()
    z = S0.ziad((-.05, 2.75, 0), 0)

    def anim(t, lt, u):
        st(t)
        a, c = .36, .66
        if u < a:
            q = ease(seg(u, .0, .07)) * (1 - ease(seg(u, .29, .35)))
            bu(T, t, lt, b, -1.0, 2.62, .5, z=lerp(-.9, .42, q), look=(.8, .1), wide=1.1, brow=.9, tilt=.06 * math.sin(12 * t), arms=(2.3, 2.3), blink=9)
            b.rotation_euler.x = 0
            yw = -.75
        elif u < c:
            q = ease(seg(u, a, a + .07)) * (1 - ease(seg(u, .59, .65)))
            bu(T, t, lt, b, .85, 2.45, -.5, z=lerp(-1.1, .12, q), look=(-.8, .1), wide=1.25, brow=.95, tilt=-.06 * math.sin(13 * t), arms=(2.4, 2.4), blink=9)
            b.rotation_euler.x = 0
            yw = .75
        else:
            q = ease(seg(u, c, c + .09))
            bu(T, t, lt, b, -.05 + .06 * math.sin(5 * t), 2.05, 0, z=0, look=(0, .2), wide=1.45, brow=1., tilt=0, arms=(.5, .5), blink=9)
            b.rotation_euler.x = 0
            b.rotation_euler.y = PI + .10 * math.sin(5 * t)
            b.location.z = lerp(5.0, 3.02, q) + .04 * math.sin(9 * t)
            yw = 0
        zi(T, t, z, (.34, -.34, 1.06, .5, .4), (-.34, -.36, 1.08, .5, .4), 1, yaw=yw * (1 if u < c else 0), pitch=-.20 * (u > c), brows=.2 + .3 * (u > c), blink=lt - .7)
        dolly(u, (.45, -1.25, 1.25), (-.30, -1.45, 1.55), (-.05, 2.6, 1.25), (-.02, 2.6, 1.45), 22, (.05, -.05))
        return {}
    return anim


def s_cover(S, T):
    """Night; the lamps low; Burghi on the bench, eyes held open by two clothes pegs; Ziad lays the patchwork blanket over him, pats the cap; one letter bird flies in and sits down on the arm rest, head under its wing."""
    st = S0.night(1400, 155)
    keylight(.85, (0, 2.8, 1.0))
    U.planks(1.6, 3.9, 2.6, 0)
    bench((-.35, 3.0, 0))
    S0.lamp((-1.45, 3.1, 2.3), 62, 1.1)
    b = S0.burghi()
    z = S0.ziad((.62, 2.95, 0), -.75)
    n = 30
    PC = [mat("s_pw%d" % i, c, .95, bump=.7, bscale=30) for i, c in enumerate(((.62, .16, .040), (.74, .46, .08), (.10, .28, .11), (.70, .58, .34), (.055, .25, .22), (.40, .22, .08)))]
    BK = K.mesh("blk", [(0, 0, 0)] * (n * n), OK.grid(n, n), PC[0], None)
    for m in PC[1:]:
        BK.data.materials.append(m)
    for i, p in enumerate(BK.data.polygons):
        p.material_index = ((i % (n - 1)) * 5 // (n - 1) * 2 + (i // (n - 1)) * 5 // (n - 1) * 3) % 6
    L_ = Letters(1, 3, .85)

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .12, .46))
        ny = .05 * math.sin(1.6 * t)
        bu(T, t, lt, b, -.40, 2.92, .30, z=.36, look=(.4 * (1 - k), .1 - .4 * k), wide=.55 - .55 * k, brow=.3, tilt=.06 * k + .02 * math.sin(1.6 * t), nod=.05 * k, arms=(.7, .7), blink=lt - 1.0)
        P_ = []
        for j in range(n):
            for i in range(n):
                p, q = i / (n - 1), j / (n - 1)
                x = -.40 + (p - .5) * 1.05
                fr = max(0, 1 - ((p - .5) / .5) ** 2)
                y1 = 2.92 - .42 * fr ** .5 - .05 * q - .05 * math.sin(9 * p) * q
                z1 = 1.14 - 1.0 * q
                y0, z0 = 2.35 - .10 * math.sin(4 * p + 3 * t), 1.55 - .75 * q
                P_.append((lerp(x + .55, x, k), lerp(y0, y1, k), lerp(z0, z1, k) + .25 * math.sin(PI * k) * (1 - q)))
        A.put(BK, P_)
        pt = .05 * abs(math.sin(5 * t)) * (u > .62) * (u < .84)
        zi(T, t, z, (.30, -.25, .95, .4, .4), (-.10 - .05 * (u > .6), lerp(-.52, -.60, k), lerp(1.22, 1.45 if u > .55 else 1.12, seg(u, .5, .62)) + pt, 1.0, .7), 1, yaw=.35, pitch=.14, lean=.08, brows=.1, blink=lt - 1.6)
        f = ease(seg(u, .55, .90))
        L_.set(t if f < 1 else .3, lambda i, tt: Vector((2.6, 3.4, 2.6)).lerp(Vector((-1.28, 2.95, 1.03)), ease(seg(u + (tt - t) * .2, .55, .90))) + Vector((0, 0, .35 * math.sin(PI * f))), 1.)
        dolly(u, (.75, -.95, 1.25), (-.25, -.85, 1.42), (.02, 2.9, 1.05), (-.05, 2.9, 1.12), 24, (.05, -.04))
        return {}
    return anim


def s_nod(S, T):
    """Close: Burghi fights against sleep: his lids fall, he tears them up, they fall; his neck spring sinks coil by coil, his head lies down on Ziad's shoulder; a bubble grows and shrinks at his tooth."""
    st = S0.night(1400, 156)
    keylight(.95, (0, 2.7, 1.3))
    K.light("POINT", (-1.4, 2.4, 2.2), 26, (1, .74, .40), .15)
    U.planks(1.6, 3.9, 2.6, 0)
    bench((.05, 3.0, 0))
    b = S0.burghi()
    z = S0.ziad((.62, 3.0, -.36), -.12)
    LDS = [ball(mat("s_blid", (.045, .34, .32), .35, coat=.6), None, (0, 0, 0), (.112, .085, .112)) for _ in range(2)]
    BB = ball(mat("s_bub", (.72, .86, .62), .05, coat=1.), None, (0, 0, 0), 1.)
    frost.thin(BB) if hasattr(frost, "thin") else None

    def anim(t, lt, u):
        st(t)
        a = [0, .55, .1, .75, .15, 1.]
        q = seg(u, .05, .70) * 5
        i = min(4, int(q))
        sl = lerp(a[i], a[i + 1], ease(q - i))
        k = ease(seg(u, .66, .84))
        br = .5 + .5 * math.sin(2.2 * t)
        bu(T, t, lt, b, -.12 + .10 * k, 2.92, .10, z=.40 - .02 * k, look=(0, -.3 * sl), wide=.7 - 1.1 * sl, brow=.8 * (1 - sl), tilt=-.32 * k - .06 * sl, nod=.14 * sl * (1 - k), arms=(.8, .8), blink=0. if u > .72 else 9)
        for o in LDS:
            o.hide_render = True
        s = .018 + .075 * br
        BB.location, BB.scale = (.10 + .10 * k, 2.60, 1.36 + .01 * br), (s,) * 3
        BB.hide_render = u < .84
        zi(T, t, z, (.26, -.36, .86, .3, .2), (-.24, -.36, .86, .3, .2), 1, yaw=.30 * seg(u, .74, .86), pitch=.12 * seg(u, .74, .86), tilt=0, brows=.1, blink=lt - 1.8)
        dolly(u, (.45, -.35, 1.32), (-.15, -.10, 1.38), (.12, 2.8, 1.22), (.20, 2.8, 1.26), 27, (.04, -.04))
        return {}
    return anim


def s_back(S, T):
    """The telephone leaps, the bell of the counter rings by itself, every box of the wall spits its letters out; Ziad with the blanket still round his neck shakes the sleeping Burghi like a rug."""
    st, LS = S0.office(1.25, seed=157)
    keylight(1.2, (0, 2.5, 1.2))
    C_, bl = S0.counter((-.95, 2.6, 0), 1.3)
    TE, TH, TD = S0.phone(None, (-1.05, 2.45, .87), 1.25)
    b = S0.burghi()
    z = S0.ziad((.72, 2.7, 0), -.6)
    L_ = Letters(40, 7, .85)
    RG = [ring(glow("s_tlr%d" % i, (1, .62, .18), .9), None, (-1.05, 2.4, 1.2), 1, .008, (PI / 2, 0, 0)) for i in range(4)]

    def anim(t, lt, u):
        st(t)
        r_ = abs(math.sin(21 * t))
        TE.location = (-1.05 + .02 * math.sin(37 * t), 2.45, .87 + .07 * r_)
        TE.rotation_euler.y = .08 * math.sin(33 * t)
        TH.location.z = .245 + .09 * r_
        TH.rotation_euler.y = .25 * math.sin(29 * t)
        for i, o in enumerate(RG):
            f = (i / 4 + 1.4 * t) % 1
            o.scale = (.18 + .75 * f,) * 3
            OK.ES(o.data.materials[0], .9 * (1 - f) ** 1.5)
        k = 1 - ease(seg(u, .60, .72))
        a = .16 * math.sin(16 * t) * k
        z.location.x = .72 + .3 * a
        zi(T, t, z, (.14 + a, -.44, 1.05 - a, .4, .4), (-.30 + a, -.42, 1.05 + a, .4, .4), 1, yaw=.30, lean=.05, brows=.9, blink=lt - 1.2)
        wk = u > .62
        bu(T, t, lt, b, .12 + .5 * a, 2.35, .25, z=.16 + .10 * abs(math.sin(8 * t)) * k + .25 * math.sin(PI * seg(u, .62, .74)), look=(-.8 * wk, 0), wide=-.2 if not wk else 1.4, brow=.9 * wk, tilt=1.4 * a, nod=.10 * k, arms=(.7 + 1.6 * wk, .7 + 1.6 * wk), blink=0. if not wk else 9)
        r = L_.r

        def path(i, tt):
            f = ((tt * .42 + r[i, 0]) % 1)
            x0, z0 = -3.2 + 6.4 * r[i, 1], .3 + 2.8 * r[i, 3]
            return (x0 + .6 * math.sin(4 * f + i) * f, 3.15 - 3.4 * f, z0 + .5 * f * math.sin(3 * i))
        L_.set(t, path, 1.)
        dolly(u, (-.65, -1.15, 1.10), (.45, -1.25, 1.50), (-.12, 2.7, 1.12), (-.08, 2.7, 1.25), 22, (-.07, .06))
        return {}
    return anim


def s_dance(S, T):
    """Burghi on the counter with the hand piece as a microphone, the cable round his neck like a scarf, dances on his wheel; round him the pigeonhole lamps blink in time, the red letter box claps with its flap."""
    st, LS = S0.office(1.1, seed=158)
    keylight(1.3, (0, 2.3, 1.5))
    C_, bl = S0.counter((0, 2.5, 0), 2.6)
    b = S0.burghi()
    HP_ = K.empty("hpc", (0, 0, 0))
    k_ = mat("s_tel", (.045, .125, .075), .25, coat=1.)
    K.tube("hpc", [(0, 0, -.16), (.03, 0, -.08), (.03, 0, .08), (0, 0, .16)], .022, k_, HP_)
    for s in (-1, 1):
        ball(O.BRASS(), HP_, (-.02, 0, s * .16), (.05, .045, .03))
    CB = K.tube("cbl", [(0, 0, 0)] * 90, .010, S0.TOM(), None)
    mbs = [S0.mailbox((s * 1.75, 2.35, 0), 1.05, -s * .25) for s in (-1, 1)]
    BL_ = []
    for i in range(22):
        g_ = glow("s_pb%d" % (i % 4), ((1, .62, .16), (.60, 1, .42), (1, .36, .05), (1, .82, .40))[i % 4], 2.)
        BL_.append((ball(g_, None, (-3.3 + 6.6 * i / 21, 3.05, 2.95 - .30 * math.sin(PI * ((i * 1.0) % 5.5) / 5.5)), .050), i))
    K.tube("lin", [(-3.3 + 6.6 * i / 87, 3.06, 3.0 - .30 * math.sin(PI * ((i / 87 * 21) % 5.5) / 5.5)) for i in range(88)], .006, S0.INK(), None)
    CF = [hb((S0.PAPER(0), S0.TOM(), U.SAFF(), mat("s_cfg", (.09, .30, .12), .6))[i % 4], None, (0, 0, 0), (.026, .003, .017), bevel=0) for i in range(70)]
    g = np.random.default_rng(3).random((70, 5))

    def anim(t, lt, u):
        st(t)
        bt = 6.6 * t
        x = .62 * math.sin(.5 * bt)
        h_ = .14 * abs(math.sin(bt))
        ro = .35 * math.sin(.5 * bt + .6) + 2 * PI * ease(seg(u, .52, .70))
        bu(T, t, lt, b, x, 2.45, ro, z=.86 + h_, look=(.3 * math.sin(bt), .2), wide=.9, brow=.8, tilt=.17 * math.sin(.5 * bt), arms=(2.3 + .5 * math.sin(bt), 1.95), blink=lt - 1.2)
        c, s = math.cos(ro), math.sin(ro)
        p = Vector((x + .33 * c + .28 * s, 2.45 + .33 * s - .28 * c, .86 + h_ + 1.10))
        HP_.location, HP_.rotation_euler = p, (.3, -.5, ro)
        A.pts(CB, [tuple(p + Vector((.0, 0, -.16))) if i == 0 else (p.x + (1.75 - p.x) * 0 + .35 * math.sin(i * .035) * (1 + .5 * math.sin(t)) + .022 * math.cos(i * 1.3), p.y - .05 + .4 * i / 90, lerp(p.z - .16, .88, min(1, (i / 70) ** .8)) + .022 * math.sin(i * 1.3)) for i in range(90)])
        for m_, s in zip(mbs, (-1, 1)):
            m_.scale = (1.05 * (1 - .05 * abs(math.sin(bt + s))), 1.05 * (1 - .05 * abs(math.sin(bt + s))), 1.05 * (1 + .09 * abs(math.sin(bt + s))))
            m_.rotation_euler.y = .10 * math.sin(.5 * bt + s)
        for o, i in BL_:
            o.scale = (.050 * (1.25 if (int(bt / PI) + i) % 2 else .75),) * 3
        for i, o in enumerate(CF):
            f = (g[i, 0] + .33 * t) % 1
            o.location = (-2.4 + 4.8 * g[i, 1], 1.8 + 1.1 * g[i, 2], 3.1 - 3.1 * f)
            o.rotation_euler = (6 * t * (.5 + g[i, 3]) + i, 5 * t * g[i, 4], i)
        dolly(u, (.85, -1.05, 1.15), (-.60, -1.15, 1.75), (0, 2.5, 1.45), (0, 2.5, 1.58), 22, (.09, -.07))
        return {}
    return anim


def s_road(S, T):
    """Far out he rides on his road of light, the hand piece at his dish, waves; behind him, from the horizon to us, a stream of letters like birds; he gets smaller and greener stars rise before him."""
    st = S0.night(1700, 159)
    S0.sunlight((.55, .62, -.40), 2.6)
    keylight(1.1, (-.2, 3.6, 1.2))
    n = 90
    RD = K.mesh("rod", [(0, 0, 0)] * (2 * n), OK.grid(2, n), mat("s_rod", (.70, .48, .22), .8, bump=.6, bscale=9), None)
    RE = [K.tube("roe", [(0, 0, 0)] * n, .014, glow("s_roe", (1, .66, .22), .9), None) for _ in range(2)]

    def road(q):
        return Vector((-2.6 + 5.2 * q + 5.0 * q ** 3, 2.5 + 2.4 * q + 16 * q ** 2.4, -.30 + .28 * math.sin(4 * q) + 2.6 * q ** 2.6))
    L_1, R1 = [], []
    for i in range(n):
        q = i / (n - 1)
        d = (road(q + .01) - road(q)).normalized()
        s = Vector((-d.y, d.x, 0)).normalized() * .42
        p = road(q)
        L_1.append(tuple(p - s))
        R1.append(tuple(p + s))
    A.put(RD, [x for ab in zip(L_1, R1) for x in ab])
    A.pts(RE[0], L_1)
    A.pts(RE[1], R1)
    v = Postman(True)
    L_ = Letters(18, 11, .7)
    HP_ = K.empty("hpc", (0, 0, 0))
    k_ = mat("s_tel", (.045, .125, .075), .25, coat=1.)
    K.tube("hpc", [(0, 0, -.16), (.03, 0, -.08), (.03, 0, .08), (0, 0, .16)], .022, k_, HP_)
    for s in (-1, 1):
        ball(O.BRASS(), HP_, (-.02, 0, s * .16), (.05, .045, .03))

    def anim(t, lt, u):
        st(t)
        q = lerp(.36, .60, ease(seg(u, 0, 1)))
        p, d = road(q), (road(q + .01) - road(q)).normalized()
        v.E.location, v.E.rotation_euler = p + Vector((0, 0, .01)), (0, -math.asin(d.z) * .8, math.atan2(d.y, d.x) * .8)
        wv = .14 * math.sin(9 * t)
        v.pose(t, go=22 * q + 2 * t, look=(-.3, .1), wide=.7, brow=.8, blink=lt - 1.2, smile=1.8, hum=.8, hands=((-.44, -.16, 1.60 + wv), (.40, -.24, 1.14)))
        m = v.E.matrix_basis
        HP_.location = m @ Vector((.36, -.30, 1.18))
        HP_.rotation_euler = (0, .35, v.E.rotation_euler.z)
        r = L_.r

        def path(i, tt):
            f = ((tt * .30 + r[i, 0]) % 1)
            a = m @ Vector((-.55, -.1, 1.1))
            e = Vector((-2.6 + 1.3 * r[i, 1], .6, .3 + 2.2 * r[i, 3]))
            c = a.lerp(e, f)
            c.z += .35 * math.sin(PI * f) + .06 * math.sin(6 * tt + i)
            return c
        L_.set(t, path, 1.)
        dolly(u, (-1.05, -1.25, .95), (-.35, -1.75, 1.65), tuple(road(.42) + Vector((0, 0, .95))), tuple(road(.57) + Vector((.1, 0, 1.0))), 31, (-.07, .05))
        return {}
    return anim
