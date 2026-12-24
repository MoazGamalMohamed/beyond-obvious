"""FILM 36, scene 3: the rope that slipped.

Lines: 0 B I will catch it! how fast is it? | 1 Z twenty-six kilometres... every second! | 2 B every second?! the tortoise overtakes my unicycle! | 3 Z and near the sun it got faster... more than eighty! | 4 B and why did the sun not hold it? | 5 Z imagine its gravity as a long rope that ties the planets | 6 B and has it tied me too? | 7 Z yes! but this stranger was very fast... and the rope slipped! | 8 B so it is not from here! | 9 Z that is the proof. nobody of our family walks like that"""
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
    import milpa as M
    import radar as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from radar import Mumu, Radar, Round, Siren, Ticket, Trail, key, road
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_chase)), dict(t0=w(1) - .3, f=live(s_second)), dict(t0=w(2) - .3, f=live(s_tortoise)), dict(t0=w(3) - .3, f=live(s_eighty)),
            dict(t0=w(4) - .3, f=live(s_why)), dict(t0=w(5) - .3, f=live(s_ropes)), dict(t0=w(6) - .3, f=live(s_me)), dict(t0=w(7) - .3, f=live(s_slip)),
            dict(t0=w(8) - .3, f=live(s_nothere)), dict(t0=w(9) - .3, f=live(s_proof))]


def tortoise(s=1.):
    """A tortoise with a honey shell. Returns (E, act(t))."""
    E = K.empty("trt", (0, 0, 0))
    E.scale = (s,) * 3
    sk = K.pbr("q_tsk", (.16, .20, .055), .7, bump=.5, bscale=30)
    n = 80
    a, r = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, 40))
    hx = .5 + .5 * np.cos(14 * r * np.cos(a)) * np.cos(12 * r * np.sin(a))
    K.mesh("trs", np.stack([.24 * r * np.cos(a), .18 * r * np.sin(a), .085 + .17 * np.sqrt(np.maximum(0, 1 - r ** 2.2)) + .016 * hx * (1 - r ** 4)], -1).reshape(-1, 3), OK.grid(n, 40), K.pbr("q_tsh", (.52, .25, .045), .45, bump=.5, bscale=14, col2=(.20, .085, .02), cscale=9, coat=.5), E)
    ball(sk, E, (0, 0, .075), (.22, .165, .045))
    LG = [ball(sk, E, (x, y, .04), (.05, .035, .05)) for x in (-.15, .15) for y in (-.13, .13)]
    N = K.empty("trn", (-.22, 0, .10), E)
    ball(sk, N, (-.06, 0, .035), (.085, .035, .038))
    ball(sk, N, (-.135, 0, .06), (.055, .044, .044))
    for y in (-.036, .036):
        ball(K.pbr("q_tey", (.01, .01, .008), .1, coat=1.), N, (-.155, y, .075), (.010,) * 3)

    def act(t, k=1.):
        for i, o in enumerate(LG):
            o.location.x = (-.15, -.15, .15, .15)[i] + .035 * math.sin(7 * k * t + PI * (i in (1, 2)))
        N.rotation_euler = (0, .12 * math.sin(3.5 * t), .15 * math.sin(1.6 * t))
    return E, act


def s_chase(S, T):
    """I will catch it! Burghi with the siren on his cap leans into the curve, the lanes run past under him, sparks from the wheel; the lamp stands still in the middle."""
    road()
    key(1.1, (0, 3, .9))
    Q = Round((0, 7.2, 0), 1.05, 460)
    b = R.burghi()
    s = Siren(bpy.data.objects["pcp"], (0, 0, .20), 1.1, 22)
    D = Trail(120, (1, .56, .10), 2.6, 4)

    def anim(t, lt, u):
        Q.set(t, 1., -2.2)
        s.set(t)
        a = lerp(-2.45, -.95, u)
        r = 4.75
        p = Vector((r * math.cos(a), 7.2 + r * math.sin(a), .03 + .02 * abs(math.sin(14 * t))))
        bu(T, t, lt, b, p.x, p.y, .55, z=p.z, look=(.8, .1), wide=1.2, brow=.9, tilt=-.24, nod=.12, yaw=.30, arms=(1.5, 1.3), blink=9)
        D.set((p.x, p.y, .05), (-math.sin(a), math.cos(a), -.25), .7, .06)
        dolly(u, (-2.4, .10, 1.05), (.5, -.55, .85), (-3.2, 4.4, .75), (2.4, 3.6, .85), 21, (.10, -.08))
        return {}
    return anim


def s_second(S, T):
    """Twenty-six kilometres, every second: tock: from above a town of toy houses, a river, a second town: with each beat of a pendulum the glowing stone jumps from one to the next."""
    P.air("nit36", 1.3)
    r = random.Random(4)
    K.mesh("gnd", [(-30, -4, 0), (30, -4, 0), (30, 40, 0), (-30, 40, 0)], [(0, 1, 2, 3)], K.pbr("q_fld", (.040, .095, .050), .9, bump=.4, bscale=6, col2=(.095, .105, .040), cscale=.8))
    HS, LT = [K.pbr("q_hs%d" % i, c, .7) for i, c in enumerate(((.62, .48, .28), (.46, .16, .05), (.10, .30, .24)))], glow("q_win", (1, .62, .20), 3)
    for c in (-3.4, -.1, 3.2):
        for i in range(44):
            a, d = r.uniform(0, 2 * PI), .95 * math.sqrt(r.random())
            x, y, h = c + d * math.cos(a), 5.2 + 1.1 * d * math.sin(a), r.uniform(.08, .26)
            box(HS[i % 3], None, (x, y, h / 2), (.13, .13, h), (0, 0, r.random()), bevel=.004)
            box(LT, None, (x, y - .068, h * .6), (.03, .012, .04), (0, 0, 0), bevel=0)
    K.tube("riv", [(-1.9, 0, .006), (-1.6, 3.4, .006), (-2.0, 6, .006), (-1.5, 11, .006)], .16, K.pbr("q_riv", (.02, .20, .20), .08, coat=1.)).scale.z = .03
    K.light("AREA", (-3, 0, 6), 420, (.80, 1, .82), 3, (0, 5, 0)).visible_glossy = False
    m = Mumu("stone", .32, es=1.6)
    lp = K.light("POINT", (0, 0, 0), 60, (1, .55, .15), .2)
    lp.visible_glossy = False
    D = Trail(200, (1, .56, .10), 3.)

    def anim(t, lt, u):
        q = lt * 1.25
        n = int(q)
        k = ease(min(1, (q - n) * 3.2))
        x = lerp(-3.4 + 3.3 * (n % 3) - 3.3, -3.4 + 3.3 * (n % 3), k)
        z = 1.05 + .5 * math.sin(PI * k)
        m.set((x, 5.0, z), t, 2)
        lp.location = (x, 4.6, z)
        D.set((x, 5.0, z), (1, 0, .2), 2.2 * (1 - k) + .05, .12, k < 1)
        dolly(u, (-1.0, -1.6, 3.2), (1.0, -1.3, 2.9), (-.2, 5, .55), (.1, 5, .60), 24, (.05, -.05))
        return {}
    return anim


def s_tortoise(S, T):
    """The tortoise overtakes my unicycle! Burghi pedals like mad, the wheel smokes and does not move from the spot; beside him goes, calm, a tortoise, and passes."""
    road()
    key(1.15)
    Q = Round((-1.2, 9.5, 0), 1., 330)
    b = R.burghi()
    E, act = tortoise(1.35)
    E.rotation_euler.z = PI
    r = np.random.default_rng(2).random((60, 4))
    SM = [ball(K.pbr("q_smk", (.42, .44, .38), .95, sss=.3), None, (0, 0, -60), (.05,) * 3) for _ in range(24)]

    def anim(t, lt, u):
        Q.set(t)
        E.location = (lerp(-1.45, 1.15, .1 + .9 * u), 1.75, 0)
        act(t)
        for i, o in enumerate(SM):
            q = (r[i, 0] + 1.1 * t) % 1
            o.location = (-.12 - .55 * q + .1 * r[i, 1], 2.4 + .2 * (r[i, 2] - .5), .06 + .35 * q)
            o.scale = (.018 + .06 * q * (1 - q) * 4 * r[i, 3],) * 3
        x = E.location.x
        bu(T, t, lt, b, .05 + .01 * math.sin(40 * t), 2.35, .30, z=.02, look=(max(-1, min(1, 1.2 * (x - .05))), -.75), wide=1.2 * (x > -.5), brow=-.2, tilt=-.14 + .03 * math.sin(22 * t), nod=.10, arms=(1.3 + .2 * math.sin(20 * t), 1.3 - .2 * math.sin(20 * t)), blink=lt - 1.1)
        dolly(u, (-.35, -.70, .75), (.30, -.65, .85), (-.10, 2.3, .72), (.15, 2.3, .75), 23, (-.04, .04))
        return {}
    return anim


def s_eighty(S, T):
    """Near the sun it got faster: close above the inner lanes: the stone falls towards the great honey ball, glows copper, whips round it so close that the light bends the picture, and shoots out over our heads."""
    P.air("blk36", .7)
    ST = O.stars(600, 5, 60, 1.3)
    ST(0)
    Q = Round((0, 6.2, -.4), 1.35, 560, es=.9)
    m = Mumu("stone", .17, es=.35)
    D = Trail(340, (1, .52, .09), 3.2)

    def anim(t, lt, u):
        Q.set(t)
        k = seg(u, .04, .92)
        k = k ** 1.5 if k < .5 else 1 - .64 * (1 - k) ** .9 if False else k
        q = 2 * k - 1
        v = np.sign(q) * abs(q) ** 1.9
        f = lambda v_: np.array((.95 - 2.1 * v_ * v_ * (1 if v_ < 0 else -.55), 6.2 - .95 + 7.5 * v_ * v_ if v_ < 0 else 6.2 - .95 - 6.6 * v_, .55 + 2.2 * abs(v_)))      # noqa: E731
        g = lambda v_: np.array((-1.0 * math.cos(1.9 * v_) + .3 * v_, 6.2 - 1.0 * math.sin(1.9 * v_ + .2), .42 + .3 * v_)) * 1.                                    # noqa: E731
        w = max(0, 1 - abs(v) / .6)
        p, p0 = f(v), f(v - .03)
        p, p0 = p * (1 - .0 * w), p0
        if False:
            g(0)
        m.set(p, t, 4)
        D.set(p, p - p0, 1.6 + 1.2 * k, .08)
        sx, sz = M.shock(t, .02 * max(0, 1 - abs(k - .85) / .12))
        dolly(u, (1.9 + sx, .9, 1.9 + sz), (-1.2 + sx, .7, 1.35 + sz), (.3, 6.2, .35), (.1, 6.2, .45), 22, (.12, -.12))
        return {}
    return anim


def s_why(S, T):
    """Why did the sun not hold it? Burghi stands before the lamp, claws on the hips, and scolds it; the lamp dims a little, ashamed."""
    road()
    key(.7)
    Q = Round((.95, 4.6, -.10), .95, 330)
    b = R.burghi()

    def anim(t, lt, u):
        k = 1 - .35 * ease(seg(u, .55, .75))
        Q.set(t, k)
        Q.sun.location.z = (.62 - .05 * (1 - k) / .35) * .95
        bu(T, t, lt, b, -.42, 2.35, .55, z=.02, look=(.8, -.05), wide=.9, brow=1., tilt=.04 * math.sin(6 * t), nod=.08, yaw=.18, arms=(.9, 1.45 + .3 * math.sin(9 * t)), blink=lt - .9)
        dolly(u, (-.95, -.45, 1.15), (.15, -.70, 1.20), (.05, 3, .85), (.25, 3, .80), 23, (.04, -.05))
        return {}
    return anim


def ropes(Q, n=8):
    return [K.tube("rpe", [(0, 0, 0)] * 6, .016, K.pbr("q_rop", (.66, .46, .17), .9, bump=.9, bscale=120), None) for _ in range(n)]


def hang(Q, C_, t, i, sag=.12):
    c = Vector(Q.E.location)
    p = c + Q.spot(i, t)
    a = c + Vector((0, 0, .24 * Q.s))
    A.pts(C_[i], [a.lerp(p, q) - Vector((0, 0, sag * math.sin(PI * q) * (1 - .4 * i / 8))) + Vector((0, 0, .02 * math.sin(6 * t + 5 * q + i))) for q in np.linspace(0, 1, 6)])


def s_ropes(S, T):
    """A long rope that ties the planets: from the foot of the lamp eight ropes run out, each to a planet, taut, they sing as they go round; Ziad plucks one like a string."""
    road()
    key(1.)
    Q = Round((.5, 6.6, 0), 1.0, 460)
    C_ = ropes(Q)
    z = R.ziad((-1.05, 2.35, 0), .40)

    def anim(t, lt, u):
        Q.set(t, 1., .8)
        for i in range(8):
            hang(Q, C_, t, i, .10)
        zi(T, t, z, (.62, -.10, 1.12 + .05 * math.sin(7 * t), .3, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .25)), yaw=.40, pitch=.05, brows=.6, blink=lt - 1.)
        dolly(u, (.1, -1.0, 1.7), (.65, -1.2, 2.5), (-.05, 4, .85), (.25, 5, .60), 22, (.04, -.03))
        return {}
    return anim


def s_me(S, T):
    """Has it tied me too? Burghi finds a rope round his own belly; he pulls, it pulls back: he slides on his wheel towards the lamp, heels... claws in the air."""
    road()
    key(1.1)
    Q = Round((1.9, 8.6, 0), 1.0, 420)
    b = R.burghi()
    rp = K.tube("rpe", [(0, 0, 0)] * 6, .020, K.pbr("q_rop", (.66, .46, .17), .9, bump=.9, bscale=120), None)
    lo = ring(K.pbr("q_rop", (.66, .46, .17), .9, bump=.9, bscale=120), None, (0, 0, 0), .285, .022)

    def anim(t, lt, u):
        Q.set(t)
        k = seg(u, .45, .60)
        x = -.35 + .05 * math.sin(8 * t) * (1 - k) + 1.0 * ease(seg(u, .55, .95))
        y = 2.2 + 1.6 * ease(seg(u, .55, .95))
        bu(T, t, lt, b, x, y, .25, z=.02, look=(.6 * k, -.8 + .9 * k), wide=1.4 * k + .3, brow=-.8 * k, tilt=-.18 * k, arms=(1.4 + 1.0 * k, 1.4 + 1.0 * k), blink=9)
        c = Vector((x, y, .36))
        lo.location, lo.rotation_euler = c, (.1, 0, 0)
        e = Vector((1.9, 8.6, .24))
        s = c + Vector((.22, .20, 0))
        A.pts(rp, [s.lerp(e, q) - Vector((0, 0, (.45 * (1 - k) + .02) * math.sin(PI * q) * .6)) for q in np.linspace(0, 1, 6)])
        dolly(u, (.35, -.35, 1.25), (-.35, .15, 1.25), (-.2, 2.4, .85), (.55, 4, .75), 23, (.04, -.06))
        return {}
    return anim


def s_slip(S, T):
    """But this one was so fast that the rope slipped: a loop flies at the glowing stone, catches it, goes tight, sings... and slides off its rough end: whip!; the stone is out, the loop falls down on the road."""
    road("blk36", 1.2)
    key(.8, (0, 3, 1))
    Q = Round((-2.6, 7.2, 0), 1., 420)
    m = Mumu("cigar", .55, es=.25)
    rp = K.tube("rpe", [(0, 0, 0)] * 9, .020, K.pbr("q_rop", (.66, .46, .17), .9, bump=.9, bscale=120), None)
    lo = ring(K.pbr("q_rop", (.66, .46, .17), .9, bump=.9, bscale=120), None, (0, 0, 0), .17, .020, (0, PI / 2, 0))
    D = Trail(160, (1, .52, .09), 2.4)

    def anim(t, lt, u):
        Q.set(t)
        c = seg(u, .22, .36)                      # caught
        k = seg(u, .60, .92)                      # free
        x = lerp(-1.9, .20, c) + .25 * seg(u, .36, .60) + 5.5 * k ** 1.4
        z = 1.15 + .12 * math.sin(3 * t) * (1 - k) + 1.2 * k
        m.E.location, m.E.rotation_euler = (x, 3.0, z), (1.5 * t, -.12 - .2 * k, .06 * math.sin(20 * t) * c * (1 - k))
        D.set((x - .4, 3.0, z), (1, 0, .15), 1.0 + 2 * k, .10, 1.)
        q = ease(seg(u, .08, .24))
        lx = lerp(-1.6, x - .10 + .55 * 0, q) if u < .60 else lerp(x - .10, .15, min(1, k * 3)) if k < .34 else .15
        lx = x - .10 - .42 * seg(u, .46, .60) if .24 <= u < .60 else lx
        lz = lerp(.8, z, q) if u < .60 else max(.03, z - 2.2 * k * 1.4)
        lo.location = (lx, 3.0, lz)
        lo.rotation_euler = (0, PI / 2 * (1 - seg(k, .1, .4)), 0)
        a, b = Vector((-2.6, 7.2, .24)), Vector((lx - .02, 3.0, lz - .1 * (k == 0)))
        tg = (1 - c) * .5 + .02 + 1.3 * seg(k, 0, .3) * (1 - seg(k, .5, 1))
        A.pts(rp, [a.lerp(b, s) + Vector((0, .35 * tg * math.sin(3 * PI * s + 14 * t) * (k > 0), max(-.15, -tg * math.sin(PI * s) * .5 if k == 0 else tg * .7 * math.sin(2 * PI * s + 9 * t) * (1 - s * .3)) + .02 * math.sin(40 * t + 9 * s) * c * (k == 0))) for s in np.linspace(0, 1, 9)])
        dolly(u, (-.6, -.9, 1.15), (.55, -1.15, 1.45), (-.35, 3, 1.0), (.55, 3.2, 1.35), 21, (.04, -.05))
        return {}
    return anim


def s_nothere(S, T):
    """So it is not from here! Burghi lifts the empty loop with two claws, looks through it: his big face in a ring of rope."""
    road()
    key(1.2)
    Q = Round((1.2, 8.6, 0), 1., 330)
    b = R.burghi()
    lo = ring(K.pbr("q_rop", (.66, .46, .17), .9, bump=.9, bscale=120), None, (0, 0, 0), .30, .024, (PI / 2, 0, 0))

    def anim(t, lt, u):
        Q.set(t)
        k = ease(seg(u, .02, .25))
        lo.location = (.02 * math.sin(3 * t), 1.66, lerp(.35, 1.02, k))
        lo.scale = (1 + .06 * math.sin(6 * t), 1, 1 - .06 * math.sin(6 * t)) if False else (1 + .05 * math.sin(6 * t), 1 - .05 * math.sin(6 * t), 1)
        bu(T, t, lt, b, 0, 2.1, 0, z=.02, look=(0, .05), wide=1.4, brow=.9, tilt=.10 * math.sin(2 * t), arms=(1.2 + .75 * k, 1.2 + .75 * k), blink=lt - .8)
        dolly(u, (-.25, .05, 1.15), (.10, .30, 1.02), (0, 2, .98), (0, 2, 1.0), 25, (-.06, .06))
        return {}
    return anim


def s_proof(S, T):
    """That is the proof: from high above: eight lanes, eight planets that keep their circles; one road of sparks that comes from the edge, bends once and leaves: the only open line in the picture; Ziad draws it with a finger."""
    P.air("blk36", .8)
    Q = Round((0, 6.5, -.9), 1.12, 620)
    z = R.ziad((-1.75, 2.9, -.55), .55)
    key(.9, (-1.7, 2.8, .9))
    s = np.linspace(-1, 1, 240)
    X = np.stack([2.9 * s + 1.0 * np.exp(-(s / .35) ** 2) * 0, 6.5 - .85 + 5.4 * np.where(s < 0, s * s, -.0 * s) + np.where(s > 0, 4.6 * s ** 1.6, 0), -.65 + .9 * np.abs(s)], -1)
    D = W.Dots(240, (1, .56, .10), 3.2, "opn")

    def anim(t, lt, u):
        Q.set(t)
        k = ease(seg(u, .08, .75)) * 2.05 - 1
        D.set(X, .034 * (s < k) * (1 + .25 * np.sin(9 * t - 30 * s)))
        p = X[int(np.clip((k + 1) / 2 * 239, 0, 239))]
        zi(T, t, z, (.55, -.12 - .02 * p[1], 1.20 + .14 * p[0] / 3, .3, .1), (-.38, -.20, 1.05, .9, 0), 1, yaw=.45, pitch=.12, brows=.5, blink=lt - 1.2)
        dolly(u, (-.35, -1.0, 3.0), (.05, -.75, 4.1), (-.30, 4.6, 0), (-.1, 5.6, -.6), 22, (.05, -.04))
        return {}
    return anim
