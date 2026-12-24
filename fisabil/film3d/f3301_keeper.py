"""FILM 33, scene 1: a keeper is wanted.

Lines: 0 B they took me! I am the lighthouse keeper! | 1 Z and where is this lighthouse? I see only water | 2 B the advert says: the strongest in the world, works every night | 3 Z who lights it? | 4 B strange... it says: nobody! | (the sky lights) | 5 B who switched the night off?! | 6 Z this is your lighthouse | 7 B lightning?! | 8 Z yes. and it needs no matches"""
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
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_open)), dict(t0=w(0) - .3, f=live(s_job)), dict(t0=w(1) - .3, f=live(s_where)), dict(t0=w(2) - .3, f=live(s_ad)),
            dict(t0=w(3) - .3, f=live(s_who)), dict(t0=w(4) - .3, f=live(s_nobody)), dict(t0=e(4) + .15, f=live(s_flash)), dict(t0=w(5) - .1, f=live(s_night)),
            dict(t0=w(6) - .3, f=live(s_yours)), dict(t0=w(7) - .3, f=live(s_me)), dict(t0=w(8) - .3, f=live(s_match))]


def s_open(S, T):
    """First picture: far over the black lake one small lamp in a canoe under a mountain of cloud; the oar draws rings; deep in the cloud something winks, once."""
    oc = L.lake(.8)
    st = L.Storm()
    c, z, b = L.canoe(), L.ziad(), L.burghi()
    L.village(.6, sp=((-9, 17, .4, 0, 1.), (9.5, 19, -.4, 1, 1.), (-12, 24, .3, 2, 1.)))
    L.key(.8, (0, 7, .8))
    K.light("POINT", (1.7, 6.6, 1.0), 26, (1, .62, .22), .06).visible_glossy = False
    o = L.oar()

    def anim(t, lt, u):
        oc.set(t, .035)
        st.set(t, .55, rate=.9)
        x = lerp(-1.5, .1, u)
        a = 3.0 * t
        L.pair(c, z, b, T, t, lt, x, 7.2, 0, (.28, -.40, 1.05 + .10 * math.sin(a), .3, .2), (-.10, -.46, 1.10 + .10 * math.cos(a), .2, .1), dict(yaw=.6, blink=9), look=(.6, .3), arms=(1.3, 1.5), blink=lt - 1.)
        o.location, o.rotation_euler = (x - .42, 6.72, .62 + .05 * math.sin(a)), (.45 + .15 * math.sin(a), .35 * math.cos(a), 0)
        dolly(u, (-3.4, -2.6, .55), (-.9, -1.4, .95), (.4, 12, 3.7), (.3, 12, 3.1), 23, (-.05, .03), f2=21)
        return {}
    return anim


def s_job(S, T):
    """They took me! Burghi shoots up in the canoe, polishes the badge on the new cap, blows the whistle; the boat rocks, Ziad holds on with both hands."""
    oc = L.lake(.8)
    st = L.Storm()
    c, z, b = L.canoe(), L.ziad(), L.burghi()
    L.key(1.1)

    def anim(t, lt, u):
        oc.set(t, .05)
        st.set(t, 0)
        j = abs(math.sin(5.2 * t)) * (1 - seg(u, .6, .9))
        L.pair(c, z, b, T, t, lt, 0, 3.4, .06, (.36, -.34, .92, .1, .1), (-.34, -.34, .92, .1, .1), dict(yaw=.55, pitch=.06, brows=1, blink=lt - .8), look=(-.4 + .4 * u, .2), wide=1.1, brow=.8, tilt=.08 * math.sin(6 * t), arms=(1.9 + .5 * j, 2.5 - .3 * j), blink=lt - 1.1)
        b.location.z += .10 * j
        c.rotation_euler.x += .06 * math.sin(5.2 * t)
        dolly(u, (1.4, -.9, 1.05), (.75, -.35, 1.35), (.25, 3.4, 1.05), (.32, 3.4, 1.18), 21, (.06, -.04))
        return {}
    return anim


def s_where(S, T):
    """Where? Ziad shades his eyes and turns slowly round: the camera turns with him over an empty black mirror full of stars; a fish jumps, that is all."""
    oc = L.lake(.9)
    O.stars(420, big=2.)(0)
    c, z, b = L.canoe(), L.ziad(), L.burghi()
    L.key(1.)
    F = U.Fish(.34, base=False)
    D = W.Dots(24, (.80, .92, .80), 1.2, "spl")
    q = np.random.default_rng(2).normal(size=(24, 3))

    def anim(t, lt, u):
        oc.set(t, .04)
        L.pair(c, z, b, T, t, lt, 0, 3.4, 0, (.20, -.30, 1.72, .9, .2), RR, dict(yaw=lerp(-.7, .8, ease(u)), pitch=-.03, brows=.3, blink=lt - 1.3), look=(lerp(-.6, .6, ease(u)), 0), brow=.2, arms=(1.3, 1.3), blink=lt - .8)
        v = (u - .55) / .30
        F.E.location = (2.1 + 1.0 * v, 6.2, -.35 + 5.2 * v * (1 - v) * .9) if 0 < v < 1 else (0, 0, -5)
        F.E.rotation_euler = (0, -.9 + 1.8 * v, 0)
        F.set(t, .5)
        k = max(0, u - .84) * 5
        D.set(np.array((3.0, 6.1, .0)) + k * np.stack([.8 * q[:, 0], .3 * q[:, 1], 1.4 * np.abs(q[:, 2])], -1) - np.array((0, 0, 2.6 * k * k)), .022 * (k > 0) * max(0, 1 - k))
        dolly(u, (-1.9, .2, 1.25), (1.5, .0, 1.30), (-.35, 3.6, 1.20), (-.1, 3.6, 1.15), 21, (-.05, .05))
        return {}
    return anim


def s_ad(S, T):
    """The advert: a crumpled sheet close to the lamp: a drawn lighthouse with rays and the word WANTED; Burghi's claw runs along the lines, his eye behind the paper grows."""
    oc = L.lake(.8)
    b = L.burghi()
    n = L.note("s33_ad.png", .56, .74)
    L.key(1.2, (0, 2.6, 1.2))
    l = K.light("POINT", (.62, 1.5, 1.55), 9, (1, .66, .26), .05)
    l.visible_glossy = False
    la = ball(glow("l_clp", (1, .62, .20), 4.), None, (.74, 1.75, 1.62), (.05, .05, .07))

    def anim(t, lt, u):
        oc.set(t, .04)
        s = .02 * math.sin(1.7 * t)
        bu(T, t, lt, b, -.18, 2.7, .10, z=.12 + s, look=(.5, -.2 + .1 * math.sin(3 * t)), wide=lerp(.8, 1.3, u), brow=.6, arms=(1.5, 2.0), blink=lt - 1.2)
        n.location, n.rotation_euler = (.34, 1.95, 1.06 + s + .01 * math.sin(5 * t)), (-.05, .05 * math.sin(2 * t), -.10)
        la.location.x = .84 + .03 * math.sin(2 * t)
        l.data.energy = 8 + 1.5 * math.sin(11 * t)
        dolly(u, (.15, -.45, 1.35), (.24, .05, 1.18), (.12, 2.2, 1.16), (.22, 2.2, 1.12), 22, (.04, -.05))
        return {}
    return anim


def s_who(S, T):
    """And who lights it? Ziad leans over the lamp of the bow, his face lit from below, one eyebrow up; behind him the cloud stands like a wall."""
    oc = L.lake(.7)
    st = L.Storm()
    c, z = L.canoe(), L.ziad()
    L.key(.7, (-.1, 3.0, 1.3))
    l = K.light("POINT", (.55, 2.55, 1.02), 7, (1, .62, .22), .06)
    l.visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .04)
        st.set(t, 0)
        s = .03 * math.sin(1.6 * t)
        c.location, c.rotation_euler = (-.75, 3.2, .02 + s), (.03 * math.sin(1.2 * t), .02 * math.sin(t), -.15)
        z.location = (-.12, 3.1, .07 + s)
        zi(T, t, z, (.36, -.38, 1.16, .2, .8), RR, 1, yaw=lerp(.35, .05, u), pitch=.04, tilt=.10 * ease(u), brows=1, blink=lt - .7)
        dolly(u, (.70, .55, 1.40), (.25, .75, 1.50), (-.10, 3.1, 1.48), (-.12, 3.1, 1.50), 22, (-.05, .04))
        return {}
    return anim


def s_nobody(S, T):
    """It says: nobody! Burghi turns the sheet over: empty; holds it against the lamp; the cap sinks slowly over his eyes; it gets very quiet and the lamp goes out."""
    oc = L.lake(.6)
    st = L.Storm()
    c, b = L.canoe(), L.burghi()
    n = L.note("s33_ad.png", .34, .45)
    L.key(.7, (.1, 3., 1.2))
    l = K.light("POINT", (1.15, 2.5, 1.0), 16, (1, .62, .22), .06)
    l.visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .035)
        st.set(t, 0)
        s = .03 * math.sin(1.6 * t)
        c.location = (-.25, 3.3, .02 + s)
        k = ease(seg(u, .15, .40))
        bu(T, t, lt, b, .05, 3.2, .05, z=.09 + s, look=(lerp(.3, 0, k), lerp(-.2, .5, seg(u, .6, .8))), wide=lerp(.8, 1.25, seg(u, .5, .7)), brow=.9, tilt=-.10 * k, arms=(1.6, 2.1), blink=lt - .9)
        n.location, n.rotation_euler = (.46, 2.72, 1.14 + s), (-.1, .1, PI * k - .1)
        l.data.energy = 16 * (1 if u < .72 else max(0, math.sin(40 * u)) * (u < .82))
        bpy.data.objects["kcp"].rotation_euler.x = lerp(-.20, -.02, seg(u, .55, .75))
        dolly(u, (-.45, .1, 1.30), (-.1, .45, 1.25), (.15, 3.1, 1.15), (.12, 3.1, 1.18), 22, (.04, -.03))
        return {}
    return anim


def s_flash(S, T):
    """The sky lights without a sound: the whole cloud from foot to crown glows from inside in lemon and amber, five forks stand in the lake; the two in the canoe are tiny black cut-outs."""
    oc = L.lake(.7)
    st = L.Storm(bolts=5, watt=1.6)
    c, z, b = L.canoe(lamp=False), L.ziad(), L.burghi()
    L.village(sp=((-7, 15, .4, 0, 1.), (7.5, 17, -.4, 1, 1.)), lit=False)

    def anim(t, lt, u):
        oc.set(t, .035)
        st.set(t, 1.6, [(.12, 0), (.34, 2), (.50, 4), (.55, 1), (.86, 3)], lt, rate=1.6, base=.25 * seg(u, .05, .3))
        L.pair(c, z, b, T, t, lt, 0, 5.4, 0, (.52, -.10, 1.35, .1, .9), (-.52, -.10, 1.30, .1, .9), dict(yaw=PI * 0 + .1, pitch=-.15, brows=1, blink=9), look=(0, .9), wide=1.4, rot=PI, arms=(2.5, 2.5), blink=9)
        z.rotation_euler.z = PI
        dolly(u, (.2, -2.6, .62), (.0, -3.6, .75), (0, 12, 4.4), (0, 12, 4.0), 19, (.0, .0), f2=17)
        return {}
    return anim


def s_night(S, T):
    """Who switched off the night?! Burghi lies on his back in the canoe, cap over his nose, legs... wheel up; every flash paints him gold."""
    oc = L.lake(.8)
    st = L.Storm()
    c, b = L.canoe(lamp=False), L.burghi()
    L.key(.8, (.1, 3., .9))
    F = K.light("AREA", (1.5, 1.4, 4.), 0, (1, .84, .46), 2., (0, 3.2, .8))
    F.visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .06)
        f = st.set(t, 1.3, [(.3, 1), (1.1, 3)], lt)
        F.data.energy = 420 * f
        s = .04 * math.sin(2.4 * t)
        c.location, c.rotation_euler = (0, 3.3, .02 + s), (.08 * math.sin(3 * t), .05 * math.sin(2.2 * t), .12)
        k = ease(seg(u, .30, .62))
        bu(T, t, lt, b, lerp(.55, .12, k), 3.25, lerp(-.3, -.1, k), z=.12 + s, look=(.0, .7), wide=1.45, brow=1, arms=(2.6 - .4 * k, 2.6 - .4 * k), blink=9)
        b.rotation_euler = (0, lerp(1.15, .08, k), lerp(-.3, -.1, k))
        dolly(u, (-.9, .1, 1.7), (-.4, .4, 1.35), (.1, 3.3, .75), (.08, 3.3, 1.10), 20, (-.10, .05))
        return {}
    return anim


def s_yours(S, T):
    """This is your lighthouse: Ziad calm, hand open towards the cloud, between two flashes; Burghi's cap falls into the frame's corner."""
    oc = L.lake(.8)
    st = L.Storm(c=(5, 34))
    c, z = L.canoe(lamp=False), L.ziad()
    L.key(1., (-.2, 3.1, 1.2))

    def anim(t, lt, u):
        oc.set(t, .04)
        st.set(t, 1.1, [(.5, 2), (1.6, 0)], lt)
        s = .03 * math.sin(1.6 * t)
        c.location = (-.1, 3.3, .02 + s)
        z.location = (-.35, 3.2, .07 + s)
        k = ease(seg(u, .10, .35))
        zi(T, t, z, (lerp(.30, .62, k), lerp(-.3, -.16, k), lerp(.9, 1.30, k), .1, .9), RR, 1, yaw=lerp(.6, .12, k), pitch=-.02, brows=.7, blink=lt - 1.1)
        dolly(u, (-.75, .15, 1.45), (-.40, .30, 1.45), (.10, 3.4, 1.42), (.20, 3.4, 1.50), 21, (.04, -.04))
        return {}
    return anim


def s_me(S, T):
    """Lightning?! Burghi's face very near: in each of his eyes a small cloud flashes; he points to the badge, to the sky, to himself."""
    oc = L.lake(.8)
    st = L.Storm(c=(-4, 34))
    b = L.burghi()
    L.key(1.1, (0, 2.6, 1.3))
    F = K.light("AREA", (-1.0, .6, 3.2), 0, (1, .84, .46), 1.2, (0, 2.6, 1.3))

    def anim(t, lt, u):
        oc.set(t, .04)
        f = st.set(t, 1.2, [(.2, 1), (1.2, 4)], lt)
        F.data.energy = 170 * f
        s = .03 * math.sin(1.6 * t)
        a = seg(u, .45, .55)
        bu(T, t, lt, b, 0, 2.6, lerp(.25, -.05, u), z=.10 + s, look=(lerp(-.5, 0, a), lerp(.6, 0, a)), wide=1.35, brow=1, tilt=.10 * math.sin(3 * t), arms=(2.4 - .8 * a, 2.0 + .3 * math.sin(9 * t) * a), blink=lt - 1.4)
        dolly(u, (.55, .1, 1.55), (.10, .62, 1.42), (0, 2.6, 1.28), (0, 2.6, 1.36), 23, (.08, -.06))
        return {}
    return anim


def s_match(S, T):
    """Yes, and it needs no matches: wide: the canoe small and cosy on the glowing lake; Ziad throws a box of matches over his shoulder: plop; the cloud answers."""
    oc = L.lake(.85)
    st = L.Storm()
    L.village()
    c, z, b = L.canoe(), L.ziad(), L.burghi()
    L.key(.9)
    mb = K.empty("mbx", (0, 0, 0))
    box(U.TERRA(), mb, (0, 0, 0), (.16, .10, .05))
    box(U.SAFF(), mb, (0, -.052, 0), (.12, .004, .03), bevel=0)
    D = W.Dots(18, (.80, .92, .80), 1., "spl")
    q = np.random.default_rng(3).normal(size=(18, 3))

    def anim(t, lt, u):
        oc.set(t, .04)
        st.set(t, 1.1, [(.9, 3), (1.9, 1)], lt)
        k = seg(u, .18, .30)
        L.pair(c, z, b, T, t, lt, 0, 3.6, 0, RL, (lerp(-.20, -.46, k), lerp(-.44, .05, k), lerp(1.15, 1.72, k), .2, .3), dict(yaw=.35, brows=.8, tilt=.06, blink=lt - .9), look=(.2, .6), wide=1.1, arms=(1.5, 1.9), blink=lt - 1.2)
        v = seg(u, .28, .62)
        mb.location = (-1.0 - 1.5 * v, 3.2 + .6 * v, 1.75 + 2.4 * v - 4.3 * v * v) if u > .28 else (-.78, 3.2, 1.22 + .5 * k)
        mb.rotation_euler = (7 * v, 4 * v, 0)
        g = max(0, u - .62) * 4
        D.set(np.array((-2.5, 3.8, .0)) + g * np.stack([.6 * q[:, 0], .3 * q[:, 1], 1.2 * np.abs(q[:, 2])], -1) - np.array((0, 0, 2.6 * g * g)), .020 * (g > 0) * max(0, 1 - g))
        dolly(u, (.6, -2.0, 1.2), (.2, -2.8, 1.5), (-.1, 6, 1.7), (.05, 6, 2.2), 20, (-.03, .03))
        return {}
    return anim
