"""FILM 36, scene 1: the radar flashes.

Lines: 0 B the radar took something... and nobody is here! | 1 Z did you sleep again? | 2 B never! I watched the road with one eye | 3 Z something went by, at a mad speed! | 4 B and from what planet? | 5 Z none of ours. from another star! | 6 B from another star?! and without a licence?! | 7 Z it passed near our sun and nobody saw it! | 8 B and where is it now? | 9 Z it left a moment ago, and it will never come back"""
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
SOURCES = [(5, 5, "Wikipedia"), (7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_night)), dict(t0=w(0) - .2, f=live(s_wake)), dict(t0=w(1) - .3, f=live(s_again)), dict(t0=w(2) - .3, f=live(s_oneeye)),
            dict(t0=w(3) - .3, f=live(s_dust)), dict(t0=w(4) - .3, f=live(s_planets)), dict(t0=w(5) - .3, f=live(s_star)), dict(t0=w(6) - .3, f=live(s_licence)),
            dict(t0=w(7) - .3, f=live(s_sun)), dict(t0=w(8) - .3, f=live(s_where)), dict(t0=w(9) - .3, f=live(s_gone))]


def s_night(S, T):
    """Night. Eight lanes of glass go round a honey lamp, each with a planet that keeps to its lane. In his glass box the policeman sleeps. A streak comes from above, goes round the lamp, away: flash!"""
    road()
    key(.45, (1.4, 2.6, .9))
    Q = Round((-.6, 8.2, 0), 1.05)
    R.kiosk((1.62, 3.0, 0), -.34)
    N = Radar((-2.35, 3.7, 0), 2.0, -.55, 1500)
    b = R.burghi()
    D = Trail(320, (1, .56, .10), 3.2)
    m = Mumu("stone", .16)
    ST = O.stars(500, 4, 70, 1.2, up=True)
    ST(0)

    def anim(t, lt, u):
        ST(t)
        Q.set(t, 1.)
        k = seg(u, .50, .80)
        f = lambda q: np.array((lerp(9., -.6, q / .5), lerp(20., 7.0, q / .5), lerp(7., .75, (q / .5) ** .7))) if q < .5 else np.array((lerp(-.6, -10., (q - .5) * 2), lerp(7.0, 3.2, (q - .5) * 2), lerp(.75, 2.4, (q - .5) * 2)))      # noqa: E731
        p, p0 = f(k), f(max(0, k - .02))
        on = 0 < k < 1
        m.set(p if on else (0, 0, -60), t, 5)
        D.set(p, p - p0 + (1e-6, 0, 0), 3.4, .10, on)
        N.flash(max(0, 1 - abs(k - .74) / .06) if on else 0)
        s = .02 * math.sin(1.7 * t)
        w = ease(seg(u, .82, .90))
        bu(T, t, lt, b, 1.55, 2.75, -.34, z=.10 + s, look=(-.4, .1), wide=1.3 * w, brow=-.4 + 1.2 * w, tilt=.26 * (1 - w), nod=.24 * (1 - w), arms=(.1 + 1.4 * w, .1 + 1.4 * w), blink=.09 if u < .82 else 9)
        dolly(u, (-.5, -2.6, 2.3), (.45, -1.0, 1.35), (-.3, 6, .5), (.35, 4.4, .95), 21, (.04, -.03))
        return {}
    return anim


def s_wake(S, T):
    """The radar took something! out of a slot under the camera comes a photo: an empty road with a streak; Burghi runs in circles with the whistle, one shoe... no, wheel, on the kerb."""
    road()
    key(1.)
    Q = Round((0, 9, 0), 1.0, 300)
    N = Radar((.95, 2.5, 0), 1.5, -.25)
    b = R.burghi()
    F_ = K.empty("pht", (.90, 2.25, 1.28))
    F_.rotation_euler.z = -.25
    box(R.CREAM(), F_, (0, 0, 0), (.34, .008, .26), bevel=.002)
    box(K.pbr("q_nig", (.012, .055, .055), .6), F_, (0, -.006, .015), (.30, .004, .19), bevel=0)
    box(glow("q_stk", (1, .56, .10), 1.2), F_, (.02, -.010, .02), (.22, .003, .012), (0, -.35, 0), bevel=0)

    def anim(t, lt, u):
        Q.set(t)
        N.flash(0)
        F_.location.z = 1.30 - .26 * ease(seg(u, 0, .16))
        a = 7.5 * u + .4
        x, y = -.35 + .42 * math.cos(a), 2.35 + .26 * math.sin(a)
        bu(T, t, lt, b, x, y, .22 * math.sin(a), z=.02 + .03 * abs(math.sin(9 * t)), look=(.8 * math.cos(1.1 * a), .1), wide=1.3, brow=.9, tilt=.10 * math.sin(a), arms=(1.7 + .4 * math.sin(11 * t), 1.7 - .4 * math.sin(11 * t)), blink=9)
        dolly(u, (.5, -.55, 1.05), (-.1, -.75, 1.25), (.15, 2.4, .95), (.15, 2.4, 1.0), 22, (-.05, .05))
        return {}
    return anim


def s_again(S, T):
    """Did you sleep again? Ziad in the light of a street lamp, arms folded, one brow up; the mark of the window frame is still on... beside the lamp, the pillow with a police star."""
    road()
    key(1.)
    R.post((1.35, 3.6, 0), 2.5, PI, 90)
    Q = Round((-4, 11, 0), 1.0, 300)
    z = R.ziad((.02, 2.35, 0), .05)
    E = K.empty("plw", (.72, 2.3, .98))
    o = K.prim("uv_sphere", "plw", R.CREAM(), E, scale=(.21, .085, .15), segments=40, ring_count=24)
    o.rotation_euler = (.1, 0, 0)
    R.star(E, .06, R.GOLD(), (0, -.088, 0))

    def anim(t, lt, u):
        Q.set(t)
        k = ease(seg(u, .10, .30))
        E.location = (.45 + .02 * math.sin(3 * t), 1.98, .86 + .36 * k)
        E.rotation_euler = (0, .12 * math.sin(4 * t), 0)
        zi(T, t, z, (.40, -.33, lerp(.9, 1.14, k), .5, .3), (-.30, -.20, 1.0, 1.2, 0), 1, yaw=.10 * math.sin(2 * t), pitch=.02, tilt=.09, brows=.8, blink=lt - .9)
        dolly(u, (-.35, -.10, 1.40), (.15, -.25, 1.34), (.08, 2.3, 1.30), (.14, 2.3, 1.28), 26, (.03, -.05))
        return {}
    return anim


def s_oneeye(S, T):
    """Never! with one eye: very close: one eye wide open, the other falls shut; he lifts the lid with a claw, it falls again."""
    road()
    key(1.1)
    Q = Round((1.5, 8, 0), .9, 260)
    b = R.burghi()

    def anim(t, lt, u):
        Q.set(t)
        up = ease(seg(u, .50, .60)) * (1 - ease(seg(u, .74, .80)))
        bu(T, t, lt, b, 0, 2.0, .10, z=.02, look=(-.1, .1), wide=1.1, brow=.6, tilt=-.10 + .05 * math.sin(3 * t), arms=(.4, .4 + 1.9 * up), blink=9)
        e = bpy.data.objects["b_eye.1"]
        e.scale.z = .08 + 1.0 * up
        dolly(u, (.35, .25, 1.10), (-.10, .42, 1.12), (0, 2.0, 1.02), (0, 2.0, 1.04), 27, (.10, -.02))
        return {}
    return anim


def s_dust(S, T):
    """At a mad speed! low over the road: all cones of the row still turn on their feet, papers dance, a line of glowing dust hangs over the lanes; Ziad's scarf stands out sideways."""
    road()
    key(1.)
    Q = Round((.6, 7.4, 0), .95, 330)
    z = R.ziad((-.85, 2.7, 0), .30)
    CN = [R.cone((-.1 + .42 * i, 2.5 + .28 * i, 0), .8) for i in range(6)]
    r = np.random.default_rng(3).random((420, 4))
    D = W.Dots(420, (1, .56, .10), 2.4, "dst")
    PP = [box(R.CREAM(), None, (0, 0, 0), (.13, .003, .17), bevel=0) for _ in range(12)]

    def anim(t, lt, u):
        Q.set(t)
        d = math.exp(-1.0 * lt)
        for i, e in enumerate(CN):
            a = 14 * (1 - math.exp(-.5 * lt)) + i
            e.rotation_euler = (.34 * d * math.cos(3 * a), .34 * d * math.sin(3 * a), 2 * a)
        x = -5 + 11 * r[:, 0]
        D.set(np.stack([x + .3 * lt, 3.6 + .5 * x + .5 * (r[:, 1] - .5) * (1 + .5 * lt), 1.05 + .10 * x + .34 * (r[:, 2] - .5) * (1 + .6 * lt) + .05 * np.sin(4 * t + 9 * r[:, 3])], -1), .005 + .011 * r[:, 3])
        for i, o in enumerate(PP):
            q = t * (.5 + .05 * i) + i
            o.location = (-1.9 + .42 * i + .25 * math.sin(q), 3.1 + .3 * math.cos(1.3 * i), .5 + .16 * (i % 5) + .22 * math.sin(1.4 * q))
            o.rotation_euler = (1.4 * q, .8 * q, i)
        zi(T, t, z, (.55, -.34, 1.36, .4, .1), (-.40, -.24, 1.05, .8, .1), ease(seg(u, .05, .25)), yaw=.42, brows=.8, blink=lt - .7)
        dolly(u, (-.2, -.55, .75), (.55, -.45, 1.15), (.1, 3.2, .95), (.25, 3.2, 1.0), 21, (-.05, .05))
        return {}
    return anim


def s_planets(S, T):
    """And from what planet? Burghi stands in the middle of the lanes and holds up his palm: eight planets stop in a row, one behind the other, too close; he looks at them one by one with a lamp."""
    road()
    key(1.1)
    b = R.burghi()
    PL = []
    for i, c in enumerate(R.BALLS):
        e = K.empty("ppl", (0, 0, 0))
        q = .12 + .55 * R.SIZE[i]
        ball(K.pbr("q_pl%d" % i, c, .45, bump=.4, bscale=7, col2=tuple(.55 * p for p in c), cscale=2.5, coat=.5), e, (0, 0, 0), (q,) * 3)
        if i == 5:
            ring(K.pbr("q_rg", (.62, .48, .22), .5), e, (0, 0, 0), q * 1.7, q * .2, (.42, .1, 0)).scale.z = .12
        PL.append((e, q))
    for x in (-4.5, 4.5):
        ring(glow("q_ln1", R.LANES[1], .6), None, (0, 9 + abs(x), 0), 7.5, .05)

    def anim(t, lt, u):
        x = .35
        for i, (e, q) in enumerate(PL):
            x -= q if i else 0
            hop = .05 * abs(math.sin(5 * t + i)) * math.exp(-1.2 * lt)
            e.location = (x - 1.6 * math.exp(-3.2 * max(0, lt - .10 * i)), 3.05 + .10 * i, q + .02 + hop)
            e.rotation_euler.z = -.5 * math.exp(-2 * lt) + .08 * math.sin(2 * t + i)
            x -= q + .05
        bu(T, t, lt, b, .92, 2.45, .45, z=.02, look=(-.9, -.35 + .2 * math.sin(3 * t)), wide=.7, brow=.7 * math.sin(2 * t), tilt=.05, arms=(1.55, .5), blink=lt - 1.)
        dolly(u, (.65, -.60, 1.15), (-.75, -.45, 1.0), (.35, 2.9, .62), (-.45, 3.0, .50), 23, (.03, -.03))
        return {}
    return anim


def s_star(S, T):
    """None of ours! Ziad turns the lamp up to the sky: between a thousand small ones a single star swells, honey white; from it a thin dotted road runs down to us."""
    road("blk36")
    key(.9)
    ST = O.stars(900, 6, 60, 1.5, up=True)
    z = R.ziad((-.70, 2.3, 0), .35)
    s = ball(glow("q_far", (1, .80, .40), 5), None, (3.0, 16, 7.4), (.12,) * 3)
    D = W.Dots(90, (1, .60, .16), 2.4, "rdd")

    def anim(t, lt, u):
        ST(t)
        k = ease(seg(u, .20, .65))
        s.scale = ((.6 + 1.5 * k + .10 * math.sin(6 * t)) * .12,) * 3
        q = np.linspace(0, 1, 90)
        D.set(np.stack([lerp(3.0, .55, q) + .5 * np.sin(PI * q), lerp(16, 3.4, q), lerp(7.4, .10, q ** .8)], -1), .030 * (q < k * 1.05) * (1 - .55 * q) * (1 + .3 * np.sin(8 * t - 30 * q)))
        zi(T, t, z, (.60, -.30, 1.62, .3, .1), (-.40, -.22, 1.05, 1., .1), ease(seg(u, .06, .28)), yaw=.40, pitch=-.20 * k, brows=.7, blink=lt - 1.1)
        dolly(u, (-.25, -.60, 1.05), (-.05, -.85, .95), (.05, 3.0, 1.45), (.55, 4.5, 1.95), 22, (.04, -.04))
        return {}
    return anim


def s_licence(S, T):
    """Without a licence?! Burghi blows his whistle so hard that the cap flies up; the first fine rolls out of the book down to the floor."""
    road()
    key(1.15)
    Q = Round((-1.2, 8.4, 0), .95, 280)
    b = R.burghi()
    TK = Ticket()

    def anim(t, lt, u):
        Q.set(t)
        k = ease(seg(u, .45, .85))
        j = max(0, math.sin(PI * seg(u, .25, .55)))
        c = bpy.data.objects["pcp"]
        c.location.z = .305 + .42 * j
        c.rotation_euler.z = 5 * j
        TK.set(.25 + 1.15 * k, (.62, 1.86, .84), .82)
        bu(T, t, lt, b, .05, 2.15, -.06, z=.02 + .06 * j, look=(.1, .2 + .3 * j), wide=1.4, brow=1., nod=-.10 * j, arms=(1.2 + .5 * j, 1.35), shake=1.2 * j, blink=9)
        dolly(u, (-.35, -.20, .95), (.25, -.30, 1.15), (.12, 2.1, .95), (.18, 2.1, .90), 23, (-.05, .05))
        return {}
    return anim


def s_sun(S, T):
    """It passed near our sun and nobody saw it: over the lamp: the small dark stone goes round behind the great honey ball, its rim lights up copper; all planets look the other way... roll on."""
    P.air("blk36", .7)
    Q = Round((0, 4.6, 0), 1.0, 520, es=.8)
    m = Mumu("stone", .13)
    D = Trail(160, (1, .50, .10), 1.6)
    O.stars(500, 8, 60, 1.2)(0)

    def anim(t, lt, u):
        Q.set(t)
        a = lerp(-.4, 4.1, ease(u) * .45 + .55 * u)
        r = .78 + .9 * abs(u - .5) ** 1.5
        f = lambda q: np.array((r * math.cos(q), 4.6 + r * math.sin(q), .66 + .16 * math.sin(q + 1)))      # noqa: E731
        m.set(f(a), t, 3)
        D.set(f(a), f(a) - f(a - .05), .5, .05)
        dolly(u, (1.5, 1.3, 1.65), (-1.3, 1.6, 1.15), (.1, 4.6, .55), (-.1, 4.6, .60), 24, (.10, -.08))
        return {}
    return anim


def s_where(S, T):
    """And where is it now? Burghi looks under a cone, into a cone, wears it on the head like a second cap."""
    road()
    key(1.15)
    Q = Round((1.4, 8.6, 0), .95, 280)
    b = R.burghi()
    CN = [R.cone((-.85, 2.5, 0), .95), R.cone((.95, 2.9, 0), .95), R.cone((1.45, 2.6, 0), .95)]

    def anim(t, lt, u):
        Q.set(t)
        k = ease(seg(u, .05, .30))
        q = ease(seg(u, .45, .70))
        CN[0].location = (lerp(-.62, .02, q), lerp(2.02, 2.12, q), lerp(0, .55, k) + .92 * q)
        CN[0].rotation_euler = (0, lerp(-.5 * k, .06 * math.sin(6 * t), q), 0)
        bu(T, t, lt, b, -.02, 2.2, .10, z=.02, look=(-.8 + 1.1 * q, -.4 + .9 * q), wide=1.1, brow=-.3, tilt=-.18 * (1 - q), nod=.10 * (1 - q), arms=(1.5 + 1.0 * q, 1.0 * q + .3), blink=lt - .8)
        dolly(u, (-.5, -.35, .95), (.20, -.50, 1.20), (-.10, 2.2, .85), (.05, 2.2, 1.10), 23, (.05, -.05))
        return {}
    return anim


def s_gone(S, T):
    """It left a moment ago and it will never come back: both seen from behind, small, the road leads out of all lanes into the dark; a last spark goes out between the stars."""
    road("blk36", 1.2)
    key(.8, (0, 3, 1))
    ST = O.stars(900, 9, 60, 1.4, up=True)
    z = R.ziad((-.55, 3.0, 0), PI - .10)
    b = R.burghi()
    for x in (-1.5, 1.5):
        box(glow("q_ln3", R.LANES[3], .8), None, (x, 24, .02), (.07, 46, .02), bevel=0)
    D = W.Dots(1, (1, .60, .16), 7., "lsp")

    def anim(t, lt, u):
        ST(t)
        k = seg(u, .02, .92)
        D.set([(lerp(0, 1.4, k), lerp(9, 50, k), lerp(1.3, 11.5, k))], [.10 * (1 - k) ** .4 * (1 + .25 * math.sin(15 * t))])
        zi(T, t, z, (.36, -.12, 1.02, 1.3, 0), (-.40, -.16, 1.05, 1.2, 0), 1, yaw=.12, pitch=-.10, blink=9)
        bu(T, t, lt, b, .50, 3.0, PI + .12, z=.02, look=(0, .3), nod=-.10, tilt=.05 * math.sin(2 * t), arms=(.2, .2 + 1.2 * ease(seg(u, .5, .7))), blink=9)
        dolly(u, (.15, -.55, 1.30), (0, -1.6, 2.0), (0, 4.5, 1.25), (.15, 7, 1.65), 23, (-.02, .03))
        return {}
    return anim
