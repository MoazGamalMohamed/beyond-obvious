"""FILM 34, scene 8: what time was it? The eyes know.

Lines: 0 B when was the fight? I want the hour! | 1 Z we ask the eyes: in each eye a ring of bone | 2 B like the lens of a camera! | 3 Z the wider it was, the more light came in | 4 B and who of them sees at night? | 5 Z the scholars measured the rings: Velo hunts at night, Proto is awake at any time | 6 Z so maybe the date was at sunset | 7 B a date at sunset! how lovely! | 8 Z a dinner date, Burghi, and Proto is the dinner! | 9 B not lovely any more!"""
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
SOURCES = [(1, 1, "Mental Floss"), (5, 5, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_dial)), dict(t0=w(1) - .3, f=live(s_ring)), dict(t0=w(2) - .3, f=live(s_lens)), dict(t0=w(3) - .3, f=live(s_beam)),
            dict(t0=w(4) - .3, f=live(s_dark)), dict(t0=w(5) - .3, f=live(s_caliper)), dict(t0=g(5, .40), f=live(s_night)), dict(t0=g(5, .70), f=live(s_awake)),
            dict(t0=w(6) - .3, f=live(s_dusk)), dict(t0=w(7) - .3, f=live(s_date)), dict(t0=w(8) - .3, f=live(s_dinner)), dict(t0=w(9) - .3, f=live(s_wilt))]


def table(loc=(0, 0, 0), r=.46, h=.62):
    """A low table with a honey cloth that falls in folds."""
    E = K.empty("tbl", loc)
    a, q = np.meshgrid(np.linspace(0, 2 * PI, 160), np.linspace(0, 1, 30))
    d = np.clip((q - .5) * 2, 0, 1)
    rr = np.where(q < .5, r * q * 2, r + .10 * d * (1 + .55 * np.sin(11 * a)))
    K.mesh("tcl", np.stack([rr * np.cos(a), rr * np.sin(a), h - (h - .10) * d ** 1.2], -1).reshape(-1, 3), OK.grid(160, 30), K.pbr("w_tcl", (.60, .33, .07), .85, bump=.4, bscale=80), E)
    cyl(O.WOOD(0), E, (0, 0, h / 2), .05, h - .05)
    return E


def s_dial(S, T):
    """When? I want the hour! Burghi is the pin of a sun dial: a ring of twelve stones, the shadow of the thin body runs round like mad while the sun races over the sky; Burghi turns after it and gets dizzy."""
    Y.dunes("noon34", .28, 5, flat=8)
    b = Y.burghi()
    for i in range(12):
        a = 2 * PI * i / 12
        o = K.prim("ico_sphere", "dst", Y.SANDM(2), None, loc=(1.05 * math.cos(a), 2.3 + 1.05 * math.sin(a), .06), scale=((.13, .10, .13) if i % 3 == 0 else (.08, .07, .07)), subdivisions=3)
        o.rotation_euler = (i, 2 * i, i)
    sp = K.light("SPOT", (0, 0, 3), 2600, (1, .80, .46), .05, (0, 2.3, .3))
    sp.data.spot_size, sp.data.spot_blend = 2.4, .3

    def anim(t, lt, u):
        a = -1.2 + 8.5 * ease(u)
        sp.location = (3.6 * math.cos(a), 2.3 + 3.6 * math.sin(a), 2.3)
        sp.rotation_euler = (Vector((0, 2.3, .3)) - sp.location).to_track_quat("-Z", "Y").to_euler()
        bu(T, t, lt, b, .06 * math.sin(11 * t) * u, 2.3, .7 * math.sin(a), look=(.7 * math.cos(a), -.35), wide=1.2, brow=-.5 + u, tilt=.16 * math.sin(7 * t) * u, arms=(1.6 + .5 * u, 1.6 + .5 * u), blink=9)
        dolly(u, (.6, -1.3, 2.6), (-.35, -1.25, 1.9), (0, 2.3, .45), (0, 2.3, .55), 22, (-.08, .08))
        return {}
    return anim


def s_ring(S, T):
    """We ask the eyes: in each eye a ring of bone. A ring of bone plates, twice as high as Ziad, stands in the evening sand like a gate; he knocks on a plate: tock; behind it the honey iris wakes up."""
    Y.dunes("eve34", 1., 5)
    Y.key(1.3, (0, 2.5, 1))
    E, f = Y.eyering((.55, 3.0, 1.18), 1.25, rot=-.12)
    z = Y.ziad((-.72, 2.1, 0), .55)

    def anim(t, lt, u):
        k = seg(u, .45, .62)
        f(lerp(0, .75, ease(k)) + .04 * math.sin(3 * t) * k, t)
        E.rotation_euler.x = .012 * math.sin(30 * t) * math.exp(-9 * abs(u - .45)) * (u > .43)
        kn = .06 * max(0, math.sin(16 * t)) * (.25 < u < .48)
        zi(T, t, z, (.36, -.50 - kn, 1.36, .0, .2), RR, 1, yaw=.70, pitch=-.12, brows=.5, blink=lt - .9)
        dolly(u, (-.95, -1.7, .75), (-.1, -1.55, 1.15), (.10, 2.6, 1.10), (.25, 2.6, 1.15), 20, (.06, -.05))
        return {}
    return anim


def s_lens(S, T):
    """Like the lens of a camera! Burghi holds a small ring of bone before one eye, then turns it with the other hand: the iris opens and closes: click, click; the other eye is shut."""
    Y.dunes("eve34", 1., 5)
    Y.key(1.3, (0, 1.9, 1.1))
    b = Y.burghi()
    E, f = Y.eyering((0, 0, 0), .20)

    def anim(t, lt, u):
        s = .5 + .5 * math.sin(9 * t)
        f(.15 + .75 * s, t)
        bu(T, t, lt, b, 0, 2.0, .05, z=.04, look=(-.1, .0), wide=1.2, brow=.6, tilt=.10, arms=(2.75, 2.45), blink=9)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_head"].matrix_world.translation
        E.location, E.rotation_euler = (h.x - .125, h.y - .40, h.z + .155), (0, .5 * math.sin(4.5 * t), 0)
        dolly(u, (.65, -.45, 1.05), (-.15, -.35, 1.22), (.0, 1.9, 1.20), (-.04, 1.9, 1.22), 25, (-.08, .06))
        return {}
    return anim


def s_beam(S, T):
    """The wider, the more light comes in: a dark hall with two round windows made of eye rings: through the narrow one falls a thread of honey light, through the wide one a flood; dust dances; the two spots on the floor grow."""
    P.air("nit34", .10)
    wl = mat("w_hal", (.055, .075, .050), .9)
    box(wl, None, (0, 5.2, 2), (24, .1, 12), bevel=0)
    fl = K.pbr("w_hfl", (.10, .055, .022), .25, coat=.5, bump=.2, bscale=6)
    box(fl, None, (0, 2, -.05), (24, 9, .1), bevel=0)
    EE = [(Y.eyering((x, 5.0, 1.75), .82), x) for x in (-1.15, 1.15)]
    D = [W.Dots(420, (1, .60, .20), 1.4, "bm%d" % i) for i in (0, 1)]
    r = np.random.default_rng(6).random((420, 5))
    gl = [cyl(glow("w_sp%d" % i, (1, .60, .20), .1), None, (x, 2.0, .004), .5, .004, n=80) for i, x in enumerate((-1.15, 1.15))]
    sl = [K.light("SPOT", (x, 4.7, 1.75), 0, (1, .62, .24), .1, (x, 2.0, 0)) for x in (-1.15, 1.15)]
    z = Y.ziad((0, 2.9, 0), .0)
    K.light("AREA", (.9, .3, 2.2), 26, (1, .72, .36), .5, (0, 2.9, 1.1)).visible_glossy = False
    K.light("AREA", (-2.6, 1.2, 3.4), 40, (.45, 1, .74), 1.5, (0, 5.2, 1.6)).visible_glossy = False

    def anim(t, lt, u):
        for i, ((E, f), x) in enumerate(EE):
            op = lerp(.02, .06, u) if i == 0 else lerp(.06, .95, ease(seg(u, .2, .7)))
            f(op, t)
            r0 = lerp(.14, .52, op) * .82
            sl[i].data.energy = 3600 * r0 ** 2
            sl[i].data.spot_size, sl[i].data.spot_blend = 2.2 * math.atan(r0 / 2.6) + .02, .15
            gl[i].scale = (.001,) * 3
            q = (r[:, 0] + .05 * t) % 1
            a, rr = 2 * PI * r[:, 1] + .3 * t, r0 * (1 + .25 * q) * np.sqrt(r[:, 2])
            D[i].set(np.stack([x + rr * np.cos(a), 4.7 - 2.8 * q, 1.75 * (1 - q) + rr * np.sin(a) * (1 - .5 * q) + .02], -1), .0035 + .006 * r[:, 3])
        zi(T, t, z, (.44, -.25, 1.15 + .3 * seg(u, .2, .5), 1.2, .9), RR, 1, yaw=lerp(-.4, .45, ease(seg(u, .1, .35))), pitch=-.05, brows=.4, blink=lt - .9)
        dolly(u, (-1.0, -1.6, 1.55), (.2, -1.3, 1.25), (-.1, 3.6, 1.25), (.1, 3.6, 1.15), 22, (.04, -.04))
        return {}
    return anim


def s_dark(S, T):
    """And who sees at night? Pitch dark: two round eyes: Burghi's; then two honey eyes with thin pupils open right beside them, higher; Burghi's eyes go slowly to the side."""
    Y.dunes("nit34", .10, 6)
    b = Y.burghi(hat=False)
    R = Y.Raptor((-1.0, 2.3, .22), PI / 2 - 1.1, 1.25)
    K.light("AREA", (.8, .4, 2.3), 4, (.45, 1, .74), .8, (0, 2, 1)).visible_glossy = False
    ey = [ball(glow("w_ney", (1, .58, .06), 2.6), R.H, (q * .062, -.085, .046), (.017, .017, .017)) for q in (-1, 1)]
    pp = [ball(mat("w_pp", (.004, .003, .002), .05, coat=1.), R.H, (q * .070, -.098, .047), (.007, .009, .014)) for q in (-1, 1)]

    def anim(t, lt, u):
        k = seg(u, .45, .55)
        for o in ey:
            o.scale = (.017, .017, .017 * k + .0001)
        for o in pp:
            o.scale = (.007, .009, .014 * k + .0001)
        R.set(t, look=(-.5, -.05), jaw=.25 * seg(u, .7, .9), lid=1 - k, breathe=1.2)
        bu(T, t, lt, b, .42, 2.1, .1, z=.02, look=(lerp(.6 * math.sin(3 * t), -.75, seg(u, .6, .72)), .05), wide=lerp(1.1, 1.4, k), brow=lerp(0, .9, k), arms=(1.2 + .6 * k, 1.2 + .6 * k), blink=lt - .6)
        dolly(u, (.4, -.9, 1.15), (.0, -.75, 1.10), (.0, 2.2, 1.05), (.0, 2.2, 1.05), 22, (.03, -.03))
        return {}
    return anim


def s_caliper(S, T):
    """The scholars measured the rings: two little scholars with a huge brass caliper stand on ladders at a bone ring, the caliper closes: clack; they write it down in a hurry."""
    P.air("nit34", .5)
    box(O.WOOD(1), None, (0, 3, -.03), (9, 8, .06), bevel=0)
    box(mat("w_grw", (.045, .13, .085), .8), None, (0, 4.3, 2), (9, .1, 6), bevel=0)
    K.light("AREA", (-1.8, .2, 3.0), 110, (1, .74, .40), 1., (0, 3, 1)).visible_glossy = False
    E, f = Y.eyering((0, 3.2, 1.25), 1.05)
    f(.45)
    m1, m2 = folk("expert1", (-1.18, 2.55, .0), .75, .62), folk("clerk1", (1.18, 2.55, .0), -.75, .62)
    for x, m in ((-1.18, m1), (1.18, m2)):
        box(O.WOOD(0), None, (x, 2.55, .30), (.50, .42, .05))
        for q in (-1, 1):
            for y in (-1, 1):
                K.tube("ldr", [(x + q * .20, 2.55 + y * .17, .30), (x + q * .26, 2.55 + y * .24, 0)], .02, O.WOOD(0))
    g = U.GOLD()
    cb = box(g, None, (0, 2.62, 2.42), (2.6, .05, .07))                      # noqa: F841
    J_ = [K.empty("clj", (0, 2.62, 2.42)) for _ in (0, 1)]
    for q, e in zip((-1, 1), J_):
        box(g, e, (0, 0, -.02), (.20, .09, .16))
        K.tube("clj", [(0, 0, -.05), (q * .10, 0, -.5), (q * .02, 0, -1.0), (-q * .02, 0, -1.17)], .034, g, e, [1.3, 1.1, .9, .5])

    def anim(t, lt, u):
        k = ease(seg(u, .15, .55))
        x = lerp(1.38, 1.07, k) + .02 * math.sin(40 * t) * math.exp(-20 * max(0, u - .55)) * (u > .55)
        J_[0].location.x, J_[1].location.x = -x, x
        m1.pose(t, look=(.4, .2), wide=.4, brow=.4, a=(.36, -.38, 1.35), b=(-.1, -.3, .95), blink=lt - .7)
        m2.pose(t + 1, look=(-.4, .25 - .5 * (u > .6)), wide=.4, brow=.3, a=(.10, -.36, .98), b=(-.36, -.38, 1.35), blink=lt - 1.0)
        m1.R.location.z = m2.R.location.z = .33
        dolly(u, (-.9, -1.4, 1.0), (-.2, -1.6, 1.35), (0, 3, 1.35), (0, 3, 1.38), 20, (-.05, .04))
        return {}
    return anim


def s_night(S, T):
    """Velo hunts at night: a big moon behind a dune crest, Velo runs along it as a silhouette with shining rims, stops, turns the head to us: two honey sparks."""
    P.air("nit34", 1.)
    h = Y.dunes("nit34", 1., 6, flat=3, amp=1.2)
    O.stars(260, big=.35)(0)
    mo = ball(glow("w_moo", (1, .84, .52), 1.15), None, (.7, 30, 6.2), 4.2)     # noqa: F841
    n = 140
    a, q = np.meshgrid(np.linspace(-5, 5, n), np.linspace(-1, 1, 40))
    cr = lambda x: .42 + .10 * np.sin(1.1 * x + .5)                          # noqa: E731
    K.mesh("crs", np.stack([a, 3.2 + 1.6 * q + .15 * np.sin(a), cr(a) * np.exp(-(q / .55) ** 2) - .06], -1).reshape(-1, 3), OK.grid(n, 40), Y.SANDM(1))
    K.light("AREA", (1.5, 6.5, 3.2), 260, (1, .80, .46), 1.5, (0, 3, .8)).visible_glossy = False
    R = Y.Raptor((0, 3.2, 0), PI / 2, 1.1)

    def anim(t, lt, u):
        k = seg(u, .62, .74)
        x = lerp(-1.9, .55, min(1, u / .68))
        R.E.location = (x, 3.2 + .15 * math.sin(x), float(cr(x)) - .05 + .05 * abs(math.sin(5 * x)) * (1 - k))
        R.set(t, walk=1.6 * x if k < 1 else None, look=(-1.0 * ease(k), .05), arms=((-1.0, -.5, .4),) * 2, jaw=.05, lid=0)
        dolly(u, (-.9, -.9, .72), (.1, -.65, .72), (-.3, 3.2, .95), (.45, 3.2, 1.05), 23, (.03, -.03))
        return {}
    return anim


def s_awake(S, T):
    """Proto is awake at any time: Proto lies on a cushion with a bush; sun, moon, sun, moon pass over the sky; Proto chews all the time, one eye open."""
    Y.dunes("eve34", .8, 5)
    Q = Y.Proto((.05, 2.3, .06), .55, 1.05)
    V.lathe("cus", [(0, .11), (.55, .13), (.85, .08), (.88, .03), (.80, 0)], Y.ORANGE(), None, n=80).location = (.08, 2.45, -.02)
    su, mo = ball(glow("w_suu", (1, .42, .04), 1.6), None, (0, 30, 0), 2.0), ball(glow("w_moo", (1, .84, .52), 1.15), None, (0, 30, 0), 1.7)
    kl = K.light("AREA", (0, .2, 3), 100, (1, .8, .5), 1., (0, 2.2, .5))
    kl.visible_glossy = False
    for i in range(16):
        K.tube("bsh", [(-.62, 1.60, .0), (-.62 + .10 * math.cos(i), 1.60 + .10 * math.sin(i), .16), (-.62 + .22 * math.cos(i), 1.60 + .22 * math.sin(i), .26 + .06 * math.sin(3 * i))], .012, mat("l_rd%d" % (i % 2), ((.055, .150, .035), (.13, .20, .040))[i % 2], .7), None, [1.2, 1.6, .3])

    def anim(t, lt, u):
        a = 2 * PI * 2.2 * u + .4
        for o, q in ((su, a), (mo, a + PI)):
            o.location = (-11 * math.cos(q), 30, 1.5 + 9.5 * math.sin(q))
        d = .5 + .5 * math.sin(a)
        kl.data.energy, kl.data.color = 60 + 90 * d, (lerp(.5, 1, d), lerp(.95, .8, d), lerp(.72, .45, d))
        kl.location.x = -2.4 * math.cos(a)
        Q.set(t, look=(-.35, -.10), jaw=.10 + .12 * max(0, math.sin(9 * t)), chew=1., lid=.35 * (.5 + .5 * math.sin(2 * t)), crouch=.30, legs=(.6, .6, -.6, -.6))
        dolly(u, (-.95, -1.1, .65), (-.35, -1.0, .85), (0, 2.2, .75), (0, 2.2, .85), 20, (-.06, .05))
        return {}
    return anim


def s_dusk(S, T):
    """So maybe the date was at sunset: Ziad has the sun on a string like a balloon: he pulls it down slowly behind the dune: the light goes from honey to rust, long shadows run to us."""
    Y.dunes("eve34", 1., 5, flat=5)
    z = Y.ziad((-.35, 2.3, 0), .15)
    su = ball(glow("w_suu", (1, .42, .04), 1.6), None, (1.2, 14, 6), 1.1)
    st = K.tube("str", [(0, 0, 0)] * 3, .006, U.SAFF())
    kl = K.light("SPOT", (2.6, 7.5, 3), 1500, (1, .56, .20), .2, (0, 2.2, .8))
    kl.data.spot_size = 1.3
    Y.key(.7, (0, 2, 1))

    def anim(t, lt, u):
        k = ease(seg(u, .08, .92))
        su.location = (lerp(2.3, 2.0, k), 14, lerp(4.6, 1.5, k) + .05 * math.sin(4 * t))
        kl.location = (2.0, 7.5, lerp(3.4, 1.3, k))
        kl.rotation_euler = (Vector((0, 2.2, .7)) - kl.location).to_track_quat("-Z", "Y").to_euler()
        kl.data.color = (1, lerp(.62, .36, k), lerp(.26, .06, k))
        zq = lerp(1.70, 1.05, k)
        zi(T, t, z, (.26, -.30, zq + .05 * math.sin(6 * t), .1, .2), (.10, -.36, zq - .22, .1, .2), 1, yaw=.25, pitch=-.15 + .1 * k, lean=-.06, brows=.35, blink=lt - .8)
        c, s = math.cos(.15), math.sin(.15)
        hx, hy = -.35 + .26 * c + .30 * s, 2.3 + .26 * s - .30 * c
        A.pts(st, [(hx, hy, zq + .02), (lerp(hx, su.location.x, .5), 8, lerp(zq, su.location.z, .45)), tuple(np.array(su.location) + np.array((0, -.6, -.8)))])
        dolly(u, (-.6, -1.5, .95), (.1, -1.6, 1.15), (.3, 2.5, 1.35), (.35, 2.5, 1.15), 20, (.05, -.04))
        return {}
    return anim


def setting():
    """The table on the dunes at sunset, a candle, two seats. Returns (E, flame light holder)."""
    Y.dunes("eve34", .8, 5)
    Y.key(.9, (0, 2, .8))
    E = table((0, 2.0, 0))
    c = V.candle((.02, .10, .62), .20, E, 7)
    return E, c


def s_date(S, T):
    """A date at sunset! how lovely! A table for two on the dune, a candle; Velo with a bow tie, Proto with a flower on the frill; between them Burghi as a waiter who sighs with the tray."""
    setting()
    R, Q = Y.Raptor((-1.35, 2.15, .015), PI / 2 - .25, 1.0), Y.Proto((1.25, 2.25, 0), -PI / 2 + .25, .95)
    b = Y.burghi()
    for q in (-1, 1):
        ball(Y.ORANGE(), R.H, (q * .055, .06, -.085), (.055, .022, .038))
    ball(U.SAFF(), R.H, (0, .045, -.085), .020)
    e = K.empty("flq", (.20, -.02, .30), Q.H)
    for i in range(7):
        ball(U.SAFF(), e, (.05 * math.cos(.9 * i), -.01, .05 * math.sin(.9 * i)), (.034, .014, .034))
    ball(Y.ORANGE(), e, (0, -.02, 0), .028)

    def anim(t, lt, u):
        R.set(t, look=(-.10, .05 + .06 * math.sin(4 * t)), jaw=.08, lid=.35, arms=((-.8, -.7, .1),) * 2)
        Q.set(t, look=(.08, .10 + .04 * math.sin(3 * t)), jaw=.05, lid=.35 + .3 * (math.sin(5 * t) > .9), chew=.0)
        bu(T, t, lt, b, .02 + .05 * math.sin(2.4 * t), 3.05, 0, z=.05, look=(.5 * math.sin(2 * t), .1), wide=1.0, brow=.95, tilt=.18 * math.sin(2.4 * t), arms=(2.15, 2.15), blink=lt - 1.)
        dolly(u, (.55, -1.75, 1.0), (-.15, -.95, .92), (.0, 2.2, .72), (.0, 2.2, .76), 22, (.05, -.05))
        return {}
    return anim


def s_dinner(S, T):
    """A dinner date, and Proto is the dinner! On the table a copper lid; Velo has a napkin on; the lid lifts: a small Proto on a dish with leaves looks up: gulp; Ziad's hand holds the lid."""
    setting()
    R = Y.Raptor((-1.30, 2.15, .015), PI / 2 - .25, 1.0)
    ds = V.lathe("dsh", [(0, 0), (.24, .004), (.33, .030), (.335, .036), (.24, .014), (0, .012)], U.GOLD(), None, n=80)
    ds.location = (.05, 1.85, .625)
    q = Y.Proto((.06, 1.86, .640), .5, .27)
    for i in range(12):
        a = .52 * i
        K.tube("lef", [(.05 + .17 * math.cos(a), 1.85 + .17 * math.sin(a), .645), (.05 + .27 * math.cos(a), 1.85 + .27 * math.sin(a), .68), (.05 + .33 * math.cos(a + .2), 1.85 + .33 * math.sin(a + .2), .665)], .022, mat("l_rd%d" % (i % 2), ((.055, .150, .035), (.13, .20, .040))[i % 2], .7), None, [.6, 1.5, .2])
    lid = K.empty("cld", (.05, 1.85, .64))
    V.lathe("cld", [(0, .36), (.10, .35), (.22, .28), (.285, .15), (.30, .0), (.29, .0), (.27, .15), (.20, .27), (0, .345)], H.COPPER(), lid, n=90)
    ball(U.GOLD(), lid, (0, 0, .39), .032)
    z = Y.ziad((.80, 2.25, 0), -.35)
    nk = K.prim("ico_sphere", "npk", K.pbr("w_npk", (.80, .62, .34), .9), R.H, loc=(0, .035, -.12), scale=(.085, .035, .10), subdivisions=3)     # noqa: F841

    def anim(t, lt, u):
        k = ease(seg(u, .34, .52))
        lid.location = (.05 + .24 * k, 1.85, .64 + .62 * k)
        lid.rotation_euler = (0, .55 * k, 0)
        R.set(t, look=(-.15, .10 + .15 * k), jaw=.12 + .30 * k * max(0, math.sin(7 * t)), lid=0, arms=((-1.1, -.9, .2),) * 2, crouch=.03)
        q.set(t, look=(.65 * k, -.25 * k + .06 * math.sin(16 * t) * k), jaw=.25 * seg(u, .6, .7), lid=0, crouch=.10 + .10 * seg(u, .7, .85))
        zi(T, t, z, RL, (-.38, -.42, 1.02 + .60 * k, .0, -.5), 1, yaw=-.25, pitch=.25, brows=.6, blink=lt - 1.5)
        dolly(u, (.45, -1.25, 1.25), (.05, -.75, 1.05), (.0, 2.0, .85), (.0, 1.95, .86), 22, (-.05, .05))
        return {}
    return anim


def s_wilt(S, T):
    """Not lovely any more! Burghi with a flower in the hand: the flower drops its head, the candle goes out: pff."""
    E, c = setting()
    b = Y.burghi()
    fw = K.empty("flw", (0, 0, 0))
    st = K.tube("flw", [(0, 0, -.30), (0, 0, -.12), (0, 0, 0)], .010, mat("l_rd0", (.055, .150, .035), .7), fw)
    hd = K.empty("flh", (0, 0, 0), fw)
    for i in range(9):
        ball(U.SAFF(), hd, (.055 * math.cos(.7 * i), -.01, .055 * math.sin(.7 * i)), (.036, .014, .036))
    ball(Y.ORANGE(), hd, (0, -.025, 0), .032)

    def anim(t, lt, u):
        k = ease(seg(u, .15, .55))
        bu(T, t, lt, b, .55, 2.35, -.18, z=.03, look=(-.35, -.35 * k), wide=lerp(1.1, .8, k), brow=lerp(.5, .95, k), tilt=-.12 * k, nod=.12 * k, arms=(1.9, .9), blink=lt - .8)
        fw.location, fw.scale = (.14, 1.98, 1.02), (1.5,) * 3
        p = (-.10 * k, -.02, -.02 - .15 * k ** 2)
        A.pts(st, [(0, 0, -.30), (-.01 * k, 0, -.08 + .03 * k), p])
        hd.location, hd.rotation_euler = p, (.2 * k, -2.0 * k, 0)
        c[1].scale = (max(.001, 1 - seg(u, .55, .62)),) * 3
        c[2].data.energy = 7 * (1 - seg(u, .55, .62))
        dolly(u, (-.55, -1.0, 1.0), (-.15, -.85, 1.05), (.15, 2.1, .95), (.22, 2.1, .98), 23, (-.05, .04))
        return {}
    return anim
