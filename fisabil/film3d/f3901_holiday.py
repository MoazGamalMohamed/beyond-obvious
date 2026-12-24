"""FILM 39, scene 1: a quiet holiday.

Lines: 0 B at last... a holiday! a quiet lake... and fish! | 1 Z good morning! did you catch something? | 2 B something heavy! help me, Ziad! | 3 Z this is no fish... this is a chain! | 4 B I shall pull it! one... two... three! | 5 Z Burghi... what's this sound? | 6 B Ziad? why is the lake turning?! | 7 Z and why does the water go down?! | 8 B woe is me... I have pulled the plug!"""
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
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_morning)), dict(t0=w(1) - .3, f=live(s_pier)), dict(t0=w(2) - .3, f=live(s_heavy)), dict(t0=w(3) - .3, f=live(s_chain)),
            dict(t0=w(4) - .3, f=live(s_pull)), dict(t0=w(5) - .3, f=live(s_below)), dict(t0=w(6) - .3, f=live(s_turn)), dict(t0=w(7) - .3, f=live(s_sink)),
            dict(t0=w(8) - .3, f=live(s_plug))]


def lake(look="hol39", k=1., at=(0, 7, 0), r=1.5, **kw):
    Q.shore(look, k, **kw)
    L.key(1.1)
    return whirl(at, r)


def afloat(c, b, T, t, lt, x, y, h, hd=0., bx=0., rot=0., **k):
    """The boat with Burghi alone."""
    s = h(x, y, t)
    c.location, c.rotation_euler = (x, y, .02 + s), (.035 * math.sin(1.2 * t), .03 * math.sin(1.05 * t), hd)
    bu(T, t, lt, b, x + bx * math.cos(hd), y + bx * math.sin(hd), rot, z=.09 + s, **k)
    return s


def s_morning(S, T):
    """A golden morning: mist over a still green lake, oaks with hanging moss; in a small boat sits Burghi in a bucket hat and a striped swim ring, the rod in his hand; a fish jumps behind him, he does not see it."""
    lk = lake()
    c = L.canoe(1.15, 1, False)
    b = Q.burghi()
    rd = Q.Rod()
    L.reeds(60, ((-6.5, -3.2), (3.2, 6.5)), -.1, 2)
    L.reeds(40, ((3.4, 6.2), (2.2, 4.5)), -.1, 3)
    fi = K.small_fish()
    for o in [fi] if hasattr(fi, "location") else []:
        o.scale = (.22,) * 3
    sp = U.spray(120, 3)

    def anim(t, lt, u):
        lk(t, 0)
        y = 3.5
        s = afloat(c, b, T, t, lt, .1, y, lk.h, .06, .25, -.25, wide=.35, look=(.3 - .5 * (lt > T.w(0, 2) - .1), .0), brow=.6, tilt=.10 * math.sin(1.1 * t), nod=-.06, arms=(.35, 1.05), blink=lt - 2.6)
        rd.set((.62, y - .22, .62 + s), (1.75, y - .5, 1.25 + s), .05, (2.15, y - .7, -.05), .04)
        k = seg(lt, 2.2, 3.3)
        if hasattr(fi, "location"):
            fi.location = (-2.3 + 1.2 * k, 5.4, -.4 + 1.25 * math.sin(PI * k))
            fi.rotation_euler = (0, -1.1 + 2.2 * k, 0)
        sp(lt - 3.25, (-1.1, 5.4, .02), 1.5, .5)
        dolly(u, (-2.4, -3.2, 1.9), (.4, -1.5, 1.05), (.2, 5.0, .9), (.25, 4.2, .72), 26, (-.03, .03))
        return {}
    return anim


def s_pier(S, T):
    """Ziad on the pier in a straw hat, a cup of tea in one hand, waves with the other; the boat rocks at the edge of the picture."""
    lk = lake()
    Q.pier((.35, 2.5, 0), 18, 1.5)
    z = Q.ziad((.35, 3.1, .42), -.12)
    K.light("AREA", (-1.3, .8, 1.6), 90, (1, .86, .60), 1., (.35, 3.1, 1.9)).visible_glossy = False
    cp = K.empty("cup", (0, 0, 0))
    V.lathe("cup", [(0, 0), (.035, 0), (.048, .02), (.055, .085), (.050, .085), (.043, .022), (0, .012)], mat("g_cre", (.86, .78, .58), .7), cp, n=50)
    st = [ball(mat("g_stm", (.9, .86, .72), 1., alpha=.10) if 0 else glow("g_stm", (.5, .44, .30), .25), None, (0, 0, -9), (.012,) * 3) for _ in range(5)]
    L.reeds(50, ((-4.5, -1.6), (4.2, 6.5)), -.1, 5)
    c = L.canoe(1.15, 1, False)

    def anim(t, lt, u):
        lk(t, 0)
        w = math.sin(7 * lt) * seg(lt, .3, .6) * (1 - seg(lt, 1.5, 1.9))
        zi(T, t, z, (.30, -.34, 1.18, .4, .2), (-.42 + .08 * w, -.24, 1.58, 1.35, -.2 + .3 * w), ease(seg(lt, .0, .35)), yaw=-.38, pitch=.05, brows=.7, blink=lt - 1.3)
        cp.location = (.35 + .37, 3.1 - .40, .42 + 1.09)
        for i, o in enumerate(st):
            o.location = (0, 0, -9)
        c.location = (-1.75, 2.6, lk.h(-1.75, 2.6, t) + .02)
        c.rotation_euler = (.03 * math.sin(1.3 * t), .02 * math.sin(t), 1.2)
        dolly(u, (-1.4, -.6, .95), (-.7, -.15, 1.15), (.30, 3.2, 1.45), (.25, 3.2, 1.55), 25, (.04, -.03))
        return {}
    return anim


def s_heavy(S, T):
    """Close and low at the water: the rod bends like a bow, Burghi leans back with both arms, his swim ring squeaks; the line sings and cuts the water in circles."""
    lk = lake(at=(1.6, 2.4, 0), r=.5)
    c = L.canoe(1.15, 1, False)
    b = Q.burghi()
    rd = Q.Rod()
    sp = [U.spray(60, 5 + i) for i in range(3)]

    def anim(t, lt, u):
        lk(t, 0)
        j = .5 + .5 * math.sin(6 * t)
        y = 3.4
        s = afloat(c, b, T, t, lt, -.25, y, lk.h, .05, -.05, .30, wide=.9, look=(.6, -.3), brow=-.5, tilt=-.16 + .05 * j, nod=-.12, arms=(1.25 + .12 * j, 1.35 + .12 * j), shake=.8, blink=lt - 1.0)
        hk = (1.55 + .12 * math.cos(3 * t), 2.35 + .12 * math.sin(3 * t), -.08)
        rd.set((.12, y - .42, .78 + s), (1.05 - .05 * j, y - .75, 1.60 + s), .50 + .10 * j, hk, 0, (0, 0, -9))
        for i, f in enumerate(sp):
            f((lt - .4 - .55 * i) % 1.65, (hk[0], hk[1], .02), .8, .5, r=.014)
        dolly(u, (1.9, -.25, .30), (1.35, -.10, .42), (.25, 3.2, .72), (.15, 3.2, .80), 25, (.05, -.05))
        return {}
    return anim


def s_chain(S, T):
    """The chain fills the picture: wet brass beads run up out of the green water past the camera into Ziad's hands; he looks along it, eyebrows up; Burghi peeps from behind."""
    lk = lake(at=(3, 9, 0))
    c = L.canoe(1.3, 1, False)
    z, b = Q.ziad((-.35, 3.2, .07), .10), Q.burghi()
    pl = Plug(1.9, 74)
    pl.E.location = (0, 0, -20)

    def anim(t, lt, u):
        lk(t, 0)
        L.pair(c, z, b, T, t, lt, .0, 3.2, 0., (.10, -.40, 1.20, .7, .4), (-.14, -.38, 1.06, .7, -.4), dict(yaw=.18, pitch=.30, brows=1., blink=lt - 1.5), wide=.8, look=(-.6, -.2), brow=.4, rot=-.45, tilt=-.14, arms=(.2, .2), blink=lt - .8)
        h = (-.52 + .02, 3.2 - .42, 1.20)
        p = [(.62, 1.05, -.25), (.42, 1.15, .22), (.12, 1.55, .72), (-.25, 2.2, 1.02), h, (h[0] - .10, h[1] + .02, .85), (h[0] - .12, h[1] + .04, .45)]
        q = np.array(p)
        e = np.linspace(0, len(p) - 1, 40)
        k = (.12 * lt) % .026
        pl.chain([tuple(np.interp(x, range(len(p)), q[:, i]) + (0 if i < 2 else k * .3) for i in range(3)) for x in e])
        dolly(u, (.45, -.35, .62), (.10, -.25, .92), (-.05, 2.6, .92), (-.25, 3.0, 1.16), 24, (-.06, .02))
        return {}
    return anim


def s_pull(S, T):
    """One... two... three! Burghi stands in the bow and pulls with his whole weight, at every number the boat dips and a ring of waves runs out; at three he falls on his back, legs... wheels up."""
    lk = lake(at=(.2, 2.0, 0))
    c = L.canoe(1.15, 1, False)
    b = Q.burghi()
    pl = Plug(1.6, 60)
    pl.E.location = (0, 0, -20)
    sp = U.spray(160, 4)
    W_ = [T.w(4, i) for i in (1, 2, 3)]
    t0 = T.w(4) - .3

    def anim(t, lt, u):
        lk(t, 0)
        a = t0 + lt
        k = sum(ease(seg(a, x - .12, x + .10)) * (1 - ease(seg(a, x + .22, x + .5)) * (i < 2)) for i, x in enumerate(W_[:2]))
        f = ease(seg(a, W_[2] - .05, W_[2] + .35))
        y = 3.3
        s = lk.h(.2, y, t)
        c.location, c.rotation_euler = (.2, y, .02 + s - .05 * k), (.10 * k + .12 * f * math.sin(9 * a), .05 * k, .03)
        bu(T, t, lt, b, .2, y + .10 * k + .20 * f, 0, z=.09 + s - .04 * k + .10 * math.sin(PI * f), wide=.6 + .4 * f, look=(0, -.5 + 1.2 * f), brow=-.4, tilt=.06 * math.sin(8 * t) * k, nod=.12 - .30 * k, arms=(1.2 + .25 * k + .7 * f, 1.2 + .25 * k + .7 * f), shake=k, blink=lt - .5)
        bpy.data.objects["b_body"].rotation_euler.x = -.22 * k - .75 * f
        h = Q.hand(b, 1)
        pl.chain([(.12, 1.95, -.4), (.14, 2.0, .05), (.16 + .02 * math.sin(20 * t), 2.45, .35), (h[0] - .12, h[1] - .02, h[2]), (h[0] - .15, h[1] - .20, h[2] - .30)])
        sp(a - W_[2] - .05, (.12, 2.0, .02), 2.6, .9)
        dolly(u, (-1.5, -.55, .55), (-.9, -.35, .72), (.15, 3.1, .62), (.18, 3.2, .75), 25, (.05, -.04))
        return {}
    return anim


def s_below(S, T):
    """Below the boat, on the bottom of the lake: a black rubber plug as wide as a table sits in the mud; the chain goes tight... plop: it jumps out, the hole gulps, mud and bubbles rush down into it."""
    bb = R.water("lag38", 1.1, seed=3)
    R.key(1.1, (0, 2.6, .5))
    K.terrain("btm", mat("p_snd2", (.34, .25, .115), .95, bump=.6, bscale=12, col2=(.22, .17, .075), cscale=1.4), (30, 26), 200,
              lambda x, y: .22 * K.fbm(x * .4, y * .4, 3, 4) * min(1, math.hypot(x, y + 4.4) / 2) - (.0 if math.hypot(x, y + 4.4) > .52 else 1.6)).location = (0, 7, 0)
    ring(O.BRASS(), None, (0, 2.6, .03), .56, .05)
    cyl(mat("g_blk", (.004, .005, .004), .9), None, (0, 2.6, .012), .54, .02)
    pl = Plug(3.6, 60)
    q = np.random.default_rng(4).random((150, 5))
    D = W.Dots(150, (.62, .78, .42), .5, "g_bd")
    G_ = W.Dots(150, (.30, .20, .085), .02, "g_bm")
    L.reeds(26, ((-4, 4), (4.6, 7.5)), .0, 8, (.8, 1.9))
    hu = L.canoe(1.5, 1, False)
    sf = K.mesh("srf", [(-60, -10, 3.7), (60, -10, 3.7), (60, 120, 3.7), (-60, 120, 3.7)], [(3, 2, 1, 0)], glow("g_srf", (.42, .62, .24), .55))
    sf.visible_shadow = False
    e0 = T.w(5, 1)
    t0 = T.w(5) - .3

    def anim(t, lt, u):
        bb(t)
        hu.location, hu.rotation_euler = (.3, 2.8, 3.62), (.04 * math.sin(2 * t), .03 * math.sin(3 * t), .3)
        a = t0 + lt - e0
        k = seg(a, .0, .35)
        z = -.38 + .05 * abs(math.sin(16 * t)) * (a < 0) + 2.1 * ease(k) + .25 * max(0, a - .35)
        pl.E.location, pl.E.rotation_euler = (.06 * math.sin(3 * a) * k, 2.6, z), (.5 * k * math.sin(2.4 * a), .35 * k, .8 * a * k)
        tp = pl.top()
        pl.chain([tuple(tp), (.05, 2.6, max(tp[2] + .1, 2.4)), (.0, 2.55, 3.8)])
        v = np.clip((a - .1 - .8 * q[:, 0]) / .9, 0, 1) if a > 0 else 0 * q[:, 0]
        r = 2.4 * (1 - v) * (.25 + q[:, 1]) + .10
        an = 2 * PI * q[:, 2] + 7 * v ** 2
        P_ = np.column_stack([r * np.cos(an), 2.6 + r * np.sin(an), .75 * (1 - v) * q[:, 3] * 1.6 + .05 - 1.2 * v ** 5])
        D.set(P_, .014 * (.4 + q[:, 4]) * (v > 0) * (v < 1))
        G_.set(P_[::-1] * np.array([1.2, 1, .5]) + np.array([0, 0, .02]), .030 * (.4 + q[:, 4]) * (v[::-1] > 0) * (v[::-1] < 1))
        j = .03 * math.sin(40 * t) * (0 < a < .5)
        dolly(u, (-1.4, -1.6 + j, .62), (-.5, -.9 + j, 1.25), (0, 2.6, .55), (0, 2.7, .85), 25, (.05, -.06))
        return {}
    return anim


def s_turn(S, T):
    """From above: the boat describes a slow circle that nobody ordered, foam lines wind themselves up round the middle of the lake; Burghi turns with it and looks for Ziad."""
    lk = lake(at=(0, 5.2, 0), r=1.7, y=17.)
    c = L.canoe(1.15, 1, False)
    b = Q.burghi()
    pl = Plug(1.3, 30)
    L.reeds(50, ((-6, 6), (11, 13.5)), -.1, 6)

    def anim(t, lt, u):
        k = ease(seg(lt, 0, 1.6)) * .55
        lk(t, k)
        a = -1.9 + .50 * lt + .12 * lt * lt
        x, y = 1.9 * math.cos(a), 5.2 + 1.9 * math.sin(a)
        afloat(c, b, T, t, lt, x, y, lambda *q: lk.h(*q, k), a + PI / 2, 0, .5 * math.sin(2 * t), wide=1., look=(.7 * math.sin(3 * t), .1), brow=-.7, yaw=.6 * math.sin(2.4 * t), arms=(.9, .9), blink=lt - 1.2)
        pl.E.location = (x + .30, y - .36, .55 + lk.h(x, y, t, k))
        pl.chain([(x + .3, y - .36, .8)] * 24)
        dolly(u, (-1.2, -2.6, 4.6), (1.0, -1.6, 3.4), (0, 5.0, 0), (.1, 4.9, .3), 25, (-.10, .10))
        return {}
    return anim


def s_sink(S, T):
    """Ziad on the pier looks down between his feet: the water walks down the posts and leaves a dark wet band; a fish on the last bit of mud looks up, offended."""
    lk = lake(at=(-1.2, 8, 0), r=1.5)
    Q.pier((0.1, 2.2, 0), 20, 1.5, .62, 2.2)
    K.terrain("mdb", Q.MUD(), (12, 8), 120, lambda x, y: -.62 + .10 * K.fbm(x, y, 2, 4) - .10 * max(0, -y)).location = (0, 3.2, 0)
    z = Q.ziad((.1, 2.95, .62), 0)
    K.light("AREA", (-1.6, .6, 1.2), 120, (1, .86, .60), 1.2, (.1, 2.9, 2.1)).visible_glossy = False
    e = K.empty("ofs", (-.95, 1.75, -.42))
    fi = K.small_fish()
    if hasattr(fi, "scale"):
        fi.parent, fi.scale = e, (.24,) * 3

    def anim(t, lt, u):
        lk(t, .5, -.95 * ease(seg(u, .05, .95)))
        zi(T, t, z, (.42, -.22, 1.02, .5, .1), (-.42, -.22, 1.02, .5, .1), ease(seg(lt, .1, .5)), yaw=-.15, pitch=.48, brows=1., blink=lt - .9)
        e.rotation_euler = (.0, .10 * math.sin(14 * t) * (math.sin(2.2 * t) > .2), -.6)
        dolly(u, (-1.7, -.9, .10), (-1.15, -.75, .35), (.05, 2.8, 1.05), (.05, 2.9, 1.25), 21, (.05, -.05))
        return {}
    return anim


def s_plug(S, T):
    """Close: Burghi holds the dripping black plug before his face; behind him the lake turns faster and faster; his eyes go from the plug to the camera, very slowly."""
    lk = lake(at=(.9, 7.2, 0), r=2.2)
    c = L.canoe(1.15, 1, False)
    b = Q.burghi()
    pl = Plug(1.45, 40)
    dr = W.Dots(14, (.70, .80, .50), .3, "g_dr")
    q = np.random.default_rng(2).random((14, 3))

    def anim(t, lt, u):
        lk(t, .6 + .4 * u)
        y = 2.7
        s = afloat(c, b, T, t, lt, 0, y, lambda x, y, t: .4 * lk.h(x, y, t, 0), .0, 0, .0, wide=lerp(.6, 1., u), look=(.35 * (1 - seg(u, .35, .55)), -.6 * (1 - seg(u, .35, .55))), brow=-.9, nod=.06, arms=(1.45, 1.45), shake=.6 * (u > .5), blink=lt - 1.1)
        p = (.02, y - .46, .56 + s + .02 * math.sin(17 * t) * (u > .5))
        pl.E.location, pl.E.rotation_euler = p, (.25, .12 * math.sin(2 * t), .3 * math.sin(1.1 * t))
        tp = pl.top()
        pl.chain([tuple(tp), (tp[0] + .16, tp[1] - .06, tp[2] - .05), (tp[0] + .30, tp[1] - .02, tp[2] - .42), (tp[0] + .34, tp[1], .12)])
        k = (1.4 * t + q[:, 0]) % 1
        dr.set(np.column_stack([p[0] + .32 * (q[:, 1] - .5), p[1] - .10 * q[:, 2], p[2] - .9 * k * k]), .009 * (k < .95))
        dolly(u, (.25, -.6, .72), (.05, .35, .82), (0, 2.6, .72), (0, 2.6, .82), 25, (-.03, .03))
        return {}
    return anim
