"""FILM 34, scene 1: a hand in the mouth. Night in the Gobi; two skeletons that never stopped.

Lines: 0 B stop! stop this fight! | 1 Z nobody hears you | 2 B but one of them bites the other's hand! | 3 Z for seventy five million years | 4 B is his jaw not tired? | 5 Z two dinosaurs who died in the middle of the fight; a hand in the mouth, a claw at the throat | 6 B as if time stopped here! | 7 Z the question for fifty years: who won? | 8 B who cares! I shall make peace between them!"""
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
    import gobi as Y
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "Western Australian Museum"), (5, 5, "AMNH")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_whistle)), dict(t0=w(1) - .3, f=live(s_nobody)), dict(t0=w(2) - .3, f=live(s_bites)), dict(t0=w(3) - .3, f=live(s_years)),
            dict(t0=w(4) - .3, f=live(s_jaw)), dict(t0=w(5) - .3, f=live(s_two)), dict(t0=g(5, .52), f=live(s_claw)), dict(t0=w(6) - .3, f=live(s_stopped)),
            dict(t0=w(7) - .3, f=live(s_who)), dict(t0=w(8) - .3, f=live(s_peace))]


def pit(k=1., lamps=((-1.75, 1.15), (1.05, 2.55), (.95, 1.05)), look="nit34"):
    """The dig at night: pale dunes, the two in the sand, small lanterns. Returns (R, Q, setters)."""
    Y.dunes(look, 1., 1, 1, flat=5.)
    O.stars(420, big=1.6)(0)
    R, Q = Y.skel_pair((-.45, 1.9, -.03))
    on = [Y.lantern((x, y, 0), 1.25, 9 * k)[1] for x, y in lamps]
    K.light("AREA", (-2.2, -.6, 2.4), 46 * k, (1, .80, .52), .8, (0, 1.9, .3)).visible_glossy = False
    K.light("AREA", (2.6, 3.6, 2.2), 50 * k, (.45, 1, .82), .8, (0, 1.9, .5)).visible_glossy = False
    return R, Q, on


def s_whistle(S, T):
    """Night. Burghi storms over the crest of a dune on his wheel, whistle in his mouth, one claw up like a referee: a small lantern swings from his other claw, sand sprays; he brakes in front of... two skeletons."""
    R, Q, on = pit()
    b = Y.burghi()
    gr = Y.grains(260, 2)
    sp = W.Dots(120, (.80, .56, .26), .2, "spr")
    r = np.random.default_rng(4).random((120, 4))

    def anim(t, lt, u):
        for i, f in enumerate(on):
            f(1, t + i)
        gr(t, .8, 1.6)
        k = ease(seg(u, .0, .42))
        x, y = lerp(3.6, 1.25, k), lerp(8.0, 1.75, k)
        v = seg(u, .33, .55)
        bu(T, t, lt, b, x, y, -.75, z=.10 * abs(math.sin(9 * k)) * (k < 1), look=(-.5, -.35), wide=1.25, brow=-.9, tilt=.10 * math.sin(6 * t) * (1 - k), nod=-.10 + .22 * math.sin(PI * seg(u, .38, .50)), arms=(2.6 + .15 * math.sin(14 * t), 1.0), blink=lt - 2.)
        P_ = np.stack([1.25 - 1.3 * v * (.3 + r[:, 0]), 1.62 - .7 * v * (r[:, 1] - .2), .04 + 1.3 * v * (1 - v) * r[:, 2]], -1)
        sp.set(P_, .016 * r[:, 3] * (0 < v < 1))
        dolly(u, (-1.9, -1.5, 1.35), (-.75, -1.35, 1.05), (1.3, 5.0, .8), (.25, 1.9, .45), 23, (.05, -.03))
        return {}
    return anim


def s_nobody(S, T):
    """Nobody hears you: Ziad kneels... stands at the edge with a lantern in his hand and looks down; Burghi's whistle still quivers; the skulls do not turn."""
    R, Q, on = pit()
    z, b = Y.ziad((-1.55, 2.75, 0), .45), Y.burghi()
    ln, lo = Y.lantern((0, 0, 0), 1.1, 6)

    def anim(t, lt, u):
        for i, f in enumerate(on):
            f(1, t + i)
        zi(T, t, z, (.42, -.30, 1.12, -.2, .5), RR, 1, yaw=.35, pitch=.12, brows=.45, blink=lt - .8)
        c, s = math.cos(.45), math.sin(.45)
        ln.location = (-1.55 + .42 * c + .34 * s, 2.75 + .42 * s - .34 * c, .84 + .012 * math.sin(2.5 * t))
        lo(1, t)
        bu(T, t, lt, b, 1.35, 2.25, -.5, look=(-.7, .2), wide=1.0, brow=.5, tilt=.10, arms=(1.1, 1.0), blink=lt - .5)
        dolly(u, (1.25, -.9, 1.0), (.55, -1.15, 1.25), (-.5, 2.4, .85), (-.35, 2.4, .85), 21, (-.05, .03))
        return {}
    return anim


def s_bites(S, T):
    """He bites the other's hand! The camera shoots down to the beak: a small arm of bone between two jaws; Burghi's big eye comes in from the side and goes along it."""
    R, Q, on = pit()
    b = Y.burghi()

    def anim(t, lt, u):
        for i, f in enumerate(on):
            f(1, t + i)
        k = ease(seg(u, .1, .5))
        bu(T, t, lt, b, lerp(1.7, 1.30, k), lerp(1.9, 1.62, k), -1.0, z=-.42, look=(-.6 + .3 * math.sin(4 * t), -.1), wide=1.3, brow=.9, tilt=.12, arms=(1.7, .9 + .3 * math.sin(7 * t)), blink=9)
        dolly(u, (1.3, -.7, 1.15), (.72, .55, .74), (.45, 1.85, .45), (.62, 1.72, .42), 26, (.06, -.05))
        return {}
    return anim


def s_years(S, T):
    """For seventy five million years: the camera flies round the pair while the sky races: stars run, moon follows moon, sand comes over them like water and goes away again; only the two do not move."""
    Y.dunes("nit34", 1., 1, 1, flat=5.)
    st = O.stars(600, big=1.8)
    R, Q = Y.skel_pair((-.45, 1.9, -.03))
    mo = [ball(glow("w_moo", (.96, .90, .70), 2.2), None, (0, 60, -9), (1.7, .4, 1.7)) for _ in range(4)]
    K.light("AREA", (-2.2, -.6, 2.4), 60, (1, .84, .58), .8, (0, 1.9, .3)).visible_glossy = False
    K.light("AREA", (2.6, 3.6, 2.2), 60, (.45, 1, .82), .8, (0, 1.9, .5)).visible_glossy = False
    n = 90
    a, q = np.meshgrid(np.linspace(-4, 4, n), np.linspace(-.5, 5, n))
    o = K.mesh("tid", np.stack([a, q, 0 * a - 1], -1).reshape(-1, 3), OK.grid(n, n), Y.SANDM(1))
    gr = Y.grains(420, 5)

    def anim(t, lt, u):
        st(14 * t)
        gr(3 * t, 1.2, 3.4)
        for i, m in enumerate(mo):
            v = (1.4 * u + i / 4) % 1
            m.location = (lerp(-34, 34, v), 58, 6 + 19 * math.sin(PI * v))
        h = -.10 + .30 * math.sin(2 * PI * 1.5 * u - .8)
        z = h * np.exp(-((a + .1) / 2.4) ** 2 - ((q - 1.9) / 1.4) ** 2) + .05 * np.sin(2.6 * a - 9 * t + q) * (.4 + .6 * (h > 0)) - .05
        A.put(o, np.stack([a, q, z], -1).reshape(-1, 3))
        w = lerp(-.95, .75, ease(u))
        cam((3.3 * math.sin(w), 1.9 - 3.3 * math.cos(w), lerp(1.7, 1.0, u)), (0, 1.95, .42), 23, roll=.06 * math.sin(2 * u))
        return {}
    return anim


def s_jaw(S, T):
    """Is his jaw not tired? Burghi opens and shuts his own mouth with both claws, tries how long he can bite on the whistle: two seconds; a small spring jumps out of his cheek."""
    R, Q, on = pit()
    b = Y.burghi()
    sp = K.empty("spg", (0, 0, -5))
    K.tube("spg", [(.022 * math.cos(1.2 * i), .022 * math.sin(1.2 * i), .012 * i) for i in range(16)], .005, U.STEEL(), sp)

    def anim(t, lt, u):
        for i, f in enumerate(on):
            f(1, t + i)
        k = abs(math.sin(3.2 * t)) * (u < .7)
        v = seg(u, .72, .95)
        bu(T, t, lt, b, .62, 1.05, -.12, z=.02, look=(-.5 + .5 * k, -.1), wide=1.0 + .35 * (v > 0), brow=lerp(.2, .9, k), tilt=.14 * math.sin(2 * t), nod=-.10 * k, arms=(2.2 + .25 * k, 2.2 + .25 * k), blink=lt - 1.5)
        sp.location = (.40 - .55 * v, .72 - .1 * v, 1.05 + 1.5 * v * (.8 - v)) if v > 0 else (0, 0, -5)
        sp.rotation_euler = (9 * v, 5 * v, 0)
        dolly(u, (.15, -1.05, 1.10), (.42, -.75, 1.12), (.50, 1.3, .82), (.55, 1.3, .92), 24, (.05, -.04))
        return {}
    return anim


def s_two(S, T):
    """Two dinosaurs who died in the middle of the fight: for one breath they put on their flesh: the bones become the living two, warm and loud in the cold night, then they are bones again."""
    Y.dunes("nit34", 1., 1, 1, flat=5.)
    O.stars(420, big=1.6)(0)
    R, Q = Y.skel_pair((-.45, 1.9, -.03))
    R2, Q2 = Y.Raptor(), Y.Proto((-.45, 1.9, -.03), 1.35)
    q = K.light("AREA", (-1.6, -.6, 2.4), 60, (1, .80, .50), .8, (0, 1.9, .3))
    q.visible_glossy = False
    K.light("AREA", (2.6, 3.6, 2.2), 60, (.45, 1, .82), .8, (0, 1.9, .5)).visible_glossy = False

    def anim(t, lt, u):
        k = .22 < u < .78
        Y.locked(R2, Q2, t, 1, 1.6)
        for o in (R.E, Q.E):
            o.scale = (.0001 if k else 1,) * 3
        for o in (R2.E, Q2.E):
            o.scale = (1 if k else .0001,) * 3
        if not k:
            Y.locked(R, Q, t)
        q.data.energy = 60 + 260 * (math.exp(-((u - .22) / .03) ** 2) + math.exp(-((u - .78) / .03) ** 2)) + 60 * k
        dolly(u, (-1.1, -1.5, 1.25), (.9, -1.25, 1.05), (-.15, 1.9, .40), (.10, 1.9, .38), 23, (-.05, .05))
        return {}
    return anim


def s_claw(S, T):
    """A hand in the mouth... and a claw at the throat: the light of one lantern wanders over the beak with the arm in it, down to the dark sickle under the neck, and stays there."""
    R, Q, on = pit(.55, ((-1.75, 1.15), (1.25, 2.6)))
    l_, lo = Y.lantern((0, 0, 0), .9, 10)

    def anim(t, lt, u):
        for i, f in enumerate(on):
            f(.7, t + i)
        k = ease(u)
        l_.location = (lerp(1.10, .30, k), lerp(1.05, 1.0, k), lerp(.10, .02, k))
        lo(1, t)
        dolly(u, (1.05, .35, .72), (.12, .45, .50), (.62, 1.75, .45), (.22, 1.85, .38), 27, (.05, -.05))
        return {}
    return anim


def s_stopped(S, T):
    """As if time stopped here! Burghi holds his own arms in the same pose as the two, does not breathe; sand trickles from his raised claw; even the flying moth hangs still in the lantern light."""
    R, Q, on = pit()
    b = Y.burghi()
    mt = K.empty("mth", (1.35, .95, .95))
    ball(mat("w_mth", (.30, .19, .08), .9), mt, (0, 0, 0), (.012, .034, .012))
    wg = [K.empty("mwg", (0, 0, 0), mt) for _ in (0, 1)]
    for q, w_ in zip((-1, 1), wg):
        ball(mat("w_mt2", (.62, .44, .20), .9), w_, (q * .045, 0, 0), (.045, .030, .003))

    def anim(t, lt, u):
        for i, f in enumerate(on):
            f(1, t + i)
        fr = seg(u, .0, .12) * (1 - seg(u, .88, .92))                        # frozen
        bu(T, t, lt, b, 1.10, 2.55, -.35, look=(-.55 * fr, -.25), wide=1.25, brow=.8, tilt=.16 * fr, arms=(2.35, 1.4), blink=9 if u < .9 else lt - T.dur if 0 else 9)
        w = .5 * math.sin(28 * t) * (1 - fr)
        for q, w_ in zip((-1, 1), wg):
            w_.rotation_euler.y = -q * (.5 + w)
        mt.location = (.98 + .10 * math.sin(3 * t) * (1 - fr), 1.0, .80 + .06 * math.sin(5 * t) * (1 - fr))
        dolly(u, (1.35, -1.0, .95), (.35, -1.30, 1.10), (.6, 2.1, .65), (.35, 2.1, .60), 22, (.05, -.04))
        return {}
    return anim


def s_who(S, T):
    """The question for fifty years: who won? From high above: the two lie like a word that nobody can read; Ziad stands beside them, small, and his long shadow is a question mark... of sand that the wind draws."""
    R, Q, on = pit(1., ((-1.75, 1.15), (1.05, 2.75)))
    z = Y.ziad((1.55, 1.35, 0), -.9)
    n = 260
    a = np.linspace(-.05 * PI, 1.5 * PI, 160)
    P_ = np.concatenate([np.stack([.42 * np.cos(a), .42 * np.sin(a) + .25], 1), np.stack([np.linspace(.0, .0, 60), np.linspace(-.17, -.50, 60)], 1), .05 * np.random.default_rng(1).normal(size=(40, 2)) + (0, -.78)])
    D = W.Dots(n, (.98, .72, .34), .9, "qst")
    r = np.random.default_rng(2).random((n, 3))

    def anim(t, lt, u):
        for i, f in enumerate(on):
            f(1, t + i)
        zi(T, t, z, (.40, -.34, 1.30, .1, .9), RR, 1, yaw=-.30, pitch=.20, brows=.6, blink=lt - 1.2)
        k = np.clip(u * 1.9 - np.arange(n) / n, 0, .25) / .25
        X = np.stack([P_[:, 0] * 1.1 - .1 + (1 - k) * 2.4 * (r[:, 0] - .2), .35 + 1.1 * P_[:, 1] - .35, .03 + (1 - k) * .7 * r[:, 1]], -1)
        D.set(X + r * .03, .016 * (.6 + .6 * r[:, 2]) * (k > 0))
        dolly(u, (.6, -1.0, 2.5), (.1, .1, 4.3), (.1, 1.9, .3), (.05, 1.25, .0), 20, (.05, -.05))
        return {}
    return anim


def s_peace(S, T):
    """Who cares who won! Burghi puts the olive twig of his hat straight, spreads his arms over the two like a bishop... like a referee and beams; behind him the first light of the morning comes over the dunes."""
    R, Q, on = pit(1., look="dwn34")
    b, z = Y.burghi(), Y.ziad((-1.75, 3.1, 0), .5)

    def anim(t, lt, u):
        for i, f in enumerate(on):
            f(1 - .7 * u, t + i)
        k = ease(seg(u, .15, .5))
        bu(T, t, lt, b, .55, 3.0, -.05, look=(-.2 + .4 * math.sin(2 * t), -.15), wide=1.1, brow=.3, tilt=.06 * math.sin(3 * t), nod=-.10 * k, arms=(lerp(2.6, 2.0, k), lerp(.9, 2.0, k)), blink=lt - 1.)
        zi(T, t, z, RL, RR, 1, yaw=.55, pitch=.0, tilt=.10, brows=-.2, blink=lt - 1.4)
        dolly(u, (.65, -.6, .72), (.25, -1.45, 1.35), (.45, 2.8, .95), (.15, 2.5, .75), 21, (-.05, .04))
        return {}
    return anim
