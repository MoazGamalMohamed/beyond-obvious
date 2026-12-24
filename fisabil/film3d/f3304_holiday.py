"""FILM 33, scene 4: a happy holiday, and then nothing.

Lines: 0 B I sent it a note: happy holiday! | 1 Z you gave the lightning a holiday?! | 2 B one day, Ziad! what can happen? | (night falls; seven o'clock) | 3 B it is seven... where is it? | 4 Z a night without lightning. strange! | 5 B and today too, it did not come! | 6 Z a week went by, a month | 7 B I broke the strongest lighthouse in the world! | 8 Z this really happened! early in 2010 it stayed away for about three months"""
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
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(8, 8, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_kite)), dict(t0=w(1) - .3, f=live(s_you)), dict(t0=w(2) - .3, f=live(s_day)), dict(t0=e(2) + .1, f=live(s_seven)),
            dict(t0=w(3) - .3, f=live(s_whereis)), dict(t0=w(4) - .3, f=live(s_dark)), dict(t0=w(5) - .3, f=live(s_again)), dict(t0=w(6) - .3, f=live(s_leaves)),
            dict(t0=w(7) - .3, f=live(s_broke)), dict(t0=w(8) - .3, f=live(s_true))]


def s_kite(S, T):
    """Happy holiday: a saffron and rust kite with the note climbs from the raft over the lake up to the glowing cloud; a small soft flash takes it in."""
    oc = L.lake(.85)
    st = L.Storm(watt=1.2)
    k_, f = L.kite("s33_hol.png", 1.15)
    ln = K.tube("kln", [(0, 0, 0)] * 6, .006, U.CREAM())
    K.light("AREA", (-1.6, -.6, 2.2), 70, (1, .82, .54), 1., (0, 4, 2.4)).visible_glossy = False
    L.village(sp=((-6, 13, .4, 0, 1.), (6.2, 15, -.4, 1, 1.)))

    def anim(t, lt, u):
        oc.set(t, .04)
        st.set(t, 1., [(.4, 2), (2.6, 1)], lt)
        f(t)
        k = ease(seg(u, .0, .95))
        P_ = np.array((lerp(-.5, .5, k) + .22 * math.sin(1.7 * t), lerp(3.0, 9.0, k ** 1.5), lerp(1.55, 4.2, k) + .10 * math.sin(2.3 * t)))
        k_.location, k_.rotation_euler = tuple(P_), (-.18, .16 * math.sin(1.7 * t), .06 * math.sin(2 * t))
        a = np.array((-1.4, 1.0, .2))
        A.pts(ln, [tuple(a + (P_ - a) * i / 5 - np.array((0, 0, .5 * math.sin(PI * i / 5)))) for i in range(6)])
        dolly(u, (.2, -.6, 1.55), (-.4, -.2, 1.9), (-.35, 3.2, 1.6), (.35, 9, 3.6), 22, (-.05, .05), f2=20)
        return {}
    return anim


def s_you(S, T):
    """You gave the lightning a holiday?! Ziad drops his cup of tea: it falls in the lake; both hands to the head."""
    oc = L.lake(.85)
    st = L.Storm(c=(-3, 34))
    L.raft((0, 3.2, .30), 2.8, 2.2)
    z = L.ziad((0, 2.9, .30), 0)
    L.key(1.2, (0, 2.9, 1.5))
    cp = P.cup((0, 0, 0), 1.)

    def anim(t, lt, u):
        oc.set(t, .04)
        st.set(t, .9, [(.6, 1)], lt)
        k = seg(u, .22, .36)
        zi(T, t, z, (lerp(.24, .34, k), lerp(-.38, -.06, k), lerp(1.22, 1.72, k), .2, lerp(.2, .8, k)), (lerp(-.24, -.34, k), lerp(-.30, -.06, k), lerp(1.0, 1.72, k), .2, lerp(.2, .8, k)), 1, yaw=lerp(.5, .15, k), pitch=.05, brows=1, blink=lt - 1.4)
        v = max(0, u - .22) * 4.5
        cp.location = (.24 + .5 * v * (v > 0), 2.45, 1.52 + .5 * v - 2.0 * v * v)
        cp.rotation_euler = (2 * v, 3 * v, 0)
        dolly(u, (.55, .15, 1.75), (.08, .50, 1.85), (0, 2.9, 1.62), (0, 2.9, 1.72), 21, (-.05, .05))
        return {}
    return anim


def s_day(S, T):
    """One day, what can happen: Burghi in a deck chair on the raft, sunglasses, feet... wheel in a bucket, a paper umbrella in a glass; in the sky the last flash waves and goes."""
    d = office33(False)
    st = L.Storm()
    b = L.burghi()
    C_ = K.empty("dck", (.05, 3.2, .30))
    for s in (-.34, .34):
        K.tube("dck", [(s, .62, 1.10), (s, .10, .42), (s, -.50, .30)], .024, O.WOOD(0), C_)
        K.tube("dck", [(s, .10, .42), (s, .35, .0)], .022, O.WOOD(0), C_)
        K.tube("dck", [(s, -.42, .31), (s, -.42, .0)], .022, O.WOOD(0), C_)
    for i in range(9):
        v = i / 8
        box((U.SAFF(), U.TEAL())[i % 2], C_, (0, lerp(.60, -.46, v), lerp(1.08, .31, v ** .72)), (.66, .155, .014), (.0 + lerp(1.0, .12, v), 0, 0), bevel=0)
    gl = K.empty("sgl", (0, 0, 0), bpy.data.objects["b_head"])
    for s in (-1, 1):
        ball(mat("l_sun", (.008, .010, .008), .06, coat=1.), gl, (s * .135, -.355, .095), (.125, .030, .10))
    box(U.GOLD(), gl, (0, -.375, .12), (.08, .015, .014), bevel=0)
    j = P.cup((.62, 2.95, .92), 1.2)
    box(O.WOOD(1), None, (.62, 2.95, .60), (.30, .30, .60))

    def anim(t, lt, u):
        d["oc"].set(t, .04)
        st.set(t, 1. - seg(u, .5, .75), [(lt * 0 + .5, 3)], lt)
        bu(T, t, lt, b, .05, 3.30, 0, z=.62, look=(0, 0), wide=.9, brow=.5, tilt=.06 * math.sin(2 * t), arms=(1.0, 1.5 + .8 * seg(u, .4, .55)), blink=9)
        b.rotation_euler = (-.42, 0, .12)
        dolly(u, (-1.1, -.1, 1.55), (.25, -.35, 1.45), (.10, 3.4, 1.05), (.12, 3.6, 1.45), 21, (.05, -.05))
        return {}
    return anim


def office33(st=True, k=1.):
    d = dict(oc=L.lake(.85))
    d["r"] = L.raft((0, 3.0, .30), 4.0, 2.8)
    if st:
        d["st"] = L.Storm()
    L.key(1.15 * k, (.1, 3.0, 1.1))
    return d


def s_seven(S, T):
    """Seven: nothing. The clock: ding. The camera drives from the clock face over Burghi's hopeful profile into a sky that stays black; one frog stops."""
    oc = L.lake(.62)
    st = L.Storm(light=False)
    c = L.Clock(None, (-.55, 2.5, .05), 1., .22)
    b = L.burghi()
    L.key(.9, (0, 2.6, 1.2))

    def anim(t, lt, u):
        oc.set(t, .025)
        st.set(t, 0)
        c.set(7. + .004 * lt - .02 * (1 - seg(u, 0, .12)), math.sin(PI * seg(u, .06, .24)))
        bu(T, t, lt, b, .55, 3.0, PI - .35, z=.05, look=(.3, .8), wide=1.2, brow=.7, arms=(1.3, 1.3 + .7 * seg(u, .4, .6)), blink=lt - 1.)
        dolly(u, (-.95, .30, 1.10), (.35, -.55, 1.30), (-.50, 2.5, 1.0), (.3, 8, 2.6), 21, (.03, -.03))
        return {}
    return anim


def s_whereis(S, T):
    """It is seven, where is it? Burghi knocks on the glass of the clock, holds it to his ear, looks up, looks at the clock again."""
    oc = L.lake(.65)
    c = L.Clock(None, (.42, 2.55, .05), 1., -.25)
    b = L.burghi()
    L.key(1.05, (0, 2.6, 1.2))

    def anim(t, lt, u):
        oc.set(t, .025)
        c.set(7.02)
        kn = abs(math.sin(9 * t)) * (u < .35)
        q = seg(u, .40, .5)
        bu(T, t, lt, b, -.28, 2.6, lerp(.45, .1, q), z=.05, look=(lerp(.8, .1, q), lerp(-.1, .9, q)), wide=1.2, brow=1, tilt=lerp(.18, -.06, q), arms=(1.3, 1.75 + .2 * kn), blink=lt - 1.5)
        c.E.rotation_euler.y = .02 * kn
        dolly(u, (-.75, .15, 1.35), (-.15, .45, 1.25), (.05, 2.6, 1.10), (-.05, 2.6, 1.25), 21, (-.04, .06))
        return {}
    return anim


def s_dark(S, T):
    """A night without lightning: high over the village: the windows are the only lights; the cloud's place is empty: only stars, reflected still in the water. Ziad small on a porch."""
    oc = L.lake(.55)
    O.stars(700, big=2.)(0)
    v = L.village(.9)
    z = L.ziad((3.05, 6.4, .84), -.2)
    K.light("AREA", (1.5, 2, 5), 90, (1, .80, .50), 1.5, (3, 6.4, 1.4)).visible_glossy = False
    K.light("AREA", (-4, 0, 7), 220, (.55, 1, .76), 4., (0, 9, 1)).visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .02)
        zi(T, t, z, (.20, -.30, 1.70, .9, .2), RR, 1, yaw=lerp(-.5, .5, u), pitch=-.12, brows=.4, blink=lt - 1.)
        dolly(u, (.6, 0, 3.0), (1.6, 1.6, 2.5), (.6, 11, 1.7), (2.2, 9, 1.7), 21, (.06, -.03))
        return {}
    return anim


def s_again(S, T):
    """And today too it did not come: Burghi writes a zero into the register... an empty line; page after page of empty lines; the pencil breaks."""
    d = office33(False, 1.)
    e = L.desk(d["r"], (.1, .05, 0))
    L.lamp(e, (-.44, .10, .74), 11)
    R = L.Register(e, (.05, -.02, .742), .80, 0)
    b = L.burghi()

    def anim(t, lt, u):
        d["oc"].set(t, .025)
        R.set(12, (2.6 * u) % 1 if u < .77 else 0)
        bu(T, t, lt, b, .1, 3.62, .0, z=.31, look=(.1 * math.sin(3 * t), -.5 + .9 * seg(u, .78, .85)), wide=1.0, brow=1, nod=.15 - .2 * seg(u, .78, .85), tilt=.05 * math.sin(3 * t), arms=(1.5, 1.6 + .3 * math.sin(2 * PI * 2.6 * u)), blink=lt - .9)
        dolly(u, (.75, .7, 2.05), (.25, .85, 1.75), (.10, 3.2, 1.15), (.10, 3.4, 1.30), 22, (.06, -.05))
        return {}
    return anim


def s_leaves(S, T):
    """A week... and a month: the leaves of a calendar with a sun or a dark cloud on them blow over the black lake, one, seven, thirty; Ziad's beard... scarf grows? no: his tea has a spider web: he sits at the edge of the raft, legs hanging."""
    oc = L.lake(.65)
    O.stars(300, big=1.6)(0)
    q = random.Random(4)
    LV = []
    for i in range(46):
        e = K.empty("lf", (0, 0, 0))
        box(U.CREAM(), e, (0, 0, 0), (.30, .008, .34), bevel=0)
        box((U.TERRA(), U.TEAL(), U.SAFF())[i % 3], e, (0, -.002, .145), (.30, .010, .055), bevel=0)
        ball(mat("l_mn", (.020, .034, .026), .7), e, (0, -.004, -.02), (.085, .004, .085))
        LV.append((e, q.uniform(0, 1), q.uniform(-1.6, 1.8), q.uniform(-1, 1.7), q.uniform(0, 6)))
    z = L.ziad((-.2, 4.2, .02), .25)
    r = L.raft((-.2, 4.4, .02), 2., 1.8)
    L.key(1.1, (-.2, 4.2, 1.2))

    def anim(t, lt, u):
        oc.set(t, .025)
        zi(T, t, z, (.44, -.30, 1.25, .2, .9), RR, 1, yaw=.4 * math.sin(.8 * t), pitch=.04, tilt=.06, brows=.2, blink=lt - 1.)
        for i, (e, p, y, zz, a) in enumerate(LV):
            s = .05 + .9 * p ** .5                                      # few at first, then many
            v = (u * 1.55 - s) / .55
            e.location = (lerp(-3.6, 3.8, v), 3.0 + y, 1.5 + zz + .25 * math.sin(5 * v + a)) if 0 < v < 1 else (0, 0, -9)
            e.rotation_euler = (2.2 * t + a, 1.6 * t, a)
        dolly(u, (.6, -.9, 1.35), (-.25, -.6, 1.45), (-.05, 4.2, 1.35), (-.1, 4.2, 1.35), 21, (-.05, .05))
        return {}
    return anim


def s_broke(S, T):
    """I broke the strongest lighthouse: Burghi on his knees... sunk down on the raft's edge, cap in both claws, howls to the empty sky; the spiral of lanterns behind him is out."""
    d = office33(False)
    O.stars(300, big=1.6)(0)
    b = L.burghi(cap=False)
    cp = L.capsule(None, .95)
    n = 40
    TE = W.Dots(n, (.55, .85, .70), .5, "tea")
    q = np.random.default_rng(2).random((n, 3))

    def anim(t, lt, u):
        d["oc"].set(t, .025)
        a = math.sin(3.4 * t)
        bu(T, t, lt, b, .05, 2.75, .05, z=.18, look=(0, .7), wide=.75, brow=1.2, tilt=.12 * a, nod=-.16, arms=(1.75, 1.75), blink=(lt * 1.3) % 1.1)
        cp.location, cp.rotation_euler = (.05, 2.28, .95 + .02 * a), (-.35, .1 * a, 0)
        v = (q[:, 0] + 1.3 * t) % 1
        s = np.where(q[:, 1] > .5, 1, -1)
        TE.set(np.stack([.05 + s * (.16 + .55 * v), 2.42 - .25 * v, 1.33 + .55 * v - 1.7 * v * v], -1), .020 * (1 - .5 * v))
        dolly(u, (-.35, .05, .95), (.15, -.35, 1.65), (.05, 2.7, 1.10), (.05, 2.9, 1.0), 21, (-.05, .05))
        return {}
    return anim


def s_true(S, T):
    """This really happened: Ziad among the hung up photographs of the village: the same sky ninety times on a line of pegs from here to the horizon, all of them dark, with a small year card; he walks along it."""
    oc = L.lake(.75)
    z = L.ziad((0, 0, 0), .3)
    L.key(1.1, (0, 3, 1.3))
    P_ = lambda i: (-2.4 + .52 * i, 3.1 + .30 * i, 1.62 - .10 * math.sin(PI * ((i / 3.) % 1)))
    PH = []
    for i in range(26):
        e = K.empty("pht", P_(i))
        box(U.CREAM(), e, (0, 0, -.22), (.36, .010, .40), bevel=0)
        box(mat("l_nig", (.006, .030, .028), .5), e, (0, -.006, -.195), (.31, .008, .29), bevel=0)
        ball(mat("l_cdk", (.030, .040, .030), .8), e, (.02, -.011, -.13), (.09, .003, .05))
        box(O.WOOD(0), e, (0, -.006, 0), (.03, .03, .08), bevel=0)
        PH.append(e)
    K.tube("pln", [P_(i) for i in range(26)], .006, U.CREAM())
    L.raft((-.4, 2.6, .05), 5., 1.4)
    K.light("AREA", (4, 2, 4), 160, (1, .80, .50), 2., (4, 6, 1.4)).visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .025)
        x = lerp(-1.1, .1, ease(u))
        z.location = (x, 2.45, .05 + .015 * abs(math.sin(5 * t)) * (u < .8))
        zi(T, t, z, (.50, -.10, 1.38, .1, .8), RR, 1, yaw=.25 - .3 * seg(u, .5, .7), brows=.6, blink=lt - 1.4)
        for i, e in enumerate(PH):
            e.rotation_euler = (.10 * math.sin(2 * t + i), .03 * math.sin(1.7 * t + 2 * i), .15)
        dolly(u, (-1.3, -.5, 1.55), (-.2, -.7, 1.60), (-.6, 3, 1.38), (.7, 3.6, 1.42), 21, (.04, -.04))
        return {}
    return anim
