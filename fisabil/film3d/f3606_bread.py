"""FILM 36, scene 6: bread or pancake?

Lines: 0 B come, let us try in this diner! this is a long bread | 1 Z turn it before the lamp. its side shines, its head nearly vanishes | 2 B Mumu is a bread! case closed! | 3 Z slowly. try this pancake | 4 B it shines and vanishes! like the bread! | 5 Z so they differed. and many say now: pancake! | 6 B a pancake travelled to us?! | 7 Z yes! and it is more than a hundred metres long | 8 B and its colour? | 9 Z nearer to red | 10 B who forgot it in the oven?!"""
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
SOURCES = [(5, 5, "Space.com"), (7, 7, "Space.com"), (9, 9, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_diner)), dict(t0=w(1) - .3, f=live(s_bread)), dict(t0=w(2) - .3, f=live(s_closed)), dict(t0=w(3) - .3, f=live(s_flip)),
            dict(t0=w(4) - .3, f=live(s_cake)), dict(t0=w(5) - .3, f=live(s_vote)), dict(t0=w(6) - .3, f=live(s_ride)), dict(t0=w(7) - .3, f=live(s_long)),
            dict(t0=w(8) - .3, f=live(s_colour)), dict(t0=w(9) - .3, f=live(s_red)), dict(t0=w(10) - .3, f=live(s_oven))]


def diner(k=1., wall=True):
    """A small roadside diner at night: a jade tiled wall, a brass rail, two hanging lamps, a wooden counter in front."""
    P.air("blk36", .7)
    box(K.pbr("q_dfl", (.16, .055, .018), .35, bump=.15, bscale=20, coat=.4), None, (0, 3, -.03), (10, 12, .06))
    if wall:
        a, b = K.pbr("q_tl1", (.035, .20, .145), .25, coat=.8), K.pbr("q_tl2", (.024, .135, .105), .25, coat=.8)
        for j in range(12):
            for i in range(30):
                box(a if (i * 7 + j * 3) % 5 else b, None, (-4.35 + .30 * i + .15 * (j % 2), 4.3, .10 + .155 * j), (.29, .05, .145), bevel=.012)
        box(K.pbr("q_dwu", (.36, .16, .05), .85, bump=.2, bscale=40), None, (0, 4.32, 3.0), (9.4, .06, 2.1))
        box(R.GOLD(), None, (0, 4.26, 1.94), (9.4, .06, .05))
    for x in (-1.25, 1.25):
        cyl(R.IRON(), None, (x, 3.1, 3.1), .010, 1.6)
        V.lathe("dlp", [(.03, .24), (.06, .20), (.22, .02), (.21, .0), (.05, .17)], R.GOLD(), None, n=50).location = (x, 3.1, 2.12)
        ball(glow("q_dlb", (1, .62, .22), 5), None, (x, 3.1, 2.15), (.06,) * 3)
        K.light("SPOT", (x, 3.1, 2.12), 95 * k, (1, .72, .36), .06, (x, 3.1, 0), angle=120, blend=.6).visible_glossy = False
    K.light("AREA", (-2.4, -1.2, 2.8), 85 * k, (1, .82, .52), 1., (0, 2.4, 1.)).visible_glossy = False
    K.light("AREA", (2.8, .8, 2.2), 35 * k, (.45, 1, .82), 1., (0, 2.6, 1.2)).visible_glossy = False


def counter(y=2.25, h=.78, w=4.4):
    box(O.WOOD(1), None, (0, y, h - .03), (w, .62, .06), bevel=.015)
    box(K.pbr("q_cnt", (.33, .10, .025), .6, coat=.4), None, (0, y + .06, h / 2 - .03), (w - .1, .46, h - .06))
    for i in range(int(w / .4)):
        box(R.GOLD(), None, (-w / 2 + .3 + .4 * i, y - .18, h / 2 - .02), (.02, .01, h - .2), bevel=0)


def bread(par=None, s=1.):
    """A long loaf with slashes, along x."""
    E = K.empty("brd", (0, 0, 0))
    E.parent = par
    n, q = 60, 30
    a, b = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 2 * PI, q))
    r = .115 * np.sqrt(np.maximum(0, 1 - np.abs(a) ** 3.5)) * (1 + .10 * np.maximum(0, np.sin(a * 13 + np.cos(b))) * (np.sin(b) > .1))
    K.mesh("brd", np.stack([.60 * a, r * np.cos(b), .85 * r * np.sin(b)], -1).reshape(-1, 3), OK.grid(n, q), K.pbr("q_brd", (.50, .20, .045), .7, bump=.5, bscale=26, col2=(.70, .40, .13), cscale=5., coat=.15), E)
    for i in range(6):
        o = ball(K.pbr("q_brs", (.80, .60, .30), .9, bump=.6, bscale=50), E, (-.42 + .168 * i, 0, .088), (.062, .018, .016))
        o.rotation_euler = (0, 0, .75)
    E.scale = (s,) * 3
    return E


def cake(par=None, s=1.):
    """A pancake, lying flat."""
    E = K.empty("cke", (0, 0, 0))
    E.parent = par
    V.lathe("cke", [(0, -.022), (.30, -.022), (.335, -.008), (.335, .008), (.30, .022), (0, .024)], K.pbr("q_cke", (.52, .19, .040), .75, bump=.4, bscale=30, col2=(.74, .42, .13), cscale=6.), E, n=90)
    E.scale = (s,) * 3
    return E


def beam(src, tgt, watt=900, r=.05):
    """A headlamp on a stand and its beam."""
    E = K.empty("hdl", src)
    d = (Vector(tgt) - Vector(src)).normalized()
    E.rotation_euler = d.to_track_quat("Y", "Z").to_euler()
    V.lathe("hdl", [(0, -.18), (.10, -.14), (.16, 0), (.165, .03), (.15, .02), (.09, -.10), (0, -.12)], R.IRON(), E, n=60).rotation_euler = (-PI / 2, 0, 0)
    ball(glow("q_hdl", (1, .82, .46), 6), E, (0, -.01, 0), (.13, .02, .13))
    K.tube("hds", [(src[0], src[1], src[2] - .12), (src[0], src[1], .80)], .018, R.IRON(), None)
    L_ = K.light("SPOT", Vector(src) + d * .06, watt, (1, .84, .52), r, tgt, angle=32, blend=.35)
    L_.visible_glossy = False
    return L_


def s_diner(S, T):
    """In this diner: Burghi rolls in with a loaf longer than himself on his shoulder, lays it on the counter: knock."""
    diner()
    counter()
    b = R.burghi()
    B_ = bread(s=1.35)

    def anim(t, lt, u):
        k, d = ease(seg(u, .0, .40)), ease(seg(u, .55, .70))
        x = lerp(-2.4, -.15, k)
        B_.location = Vector((x + .10, 2.95, 1.86)).lerp(Vector((.10, 2.22, .93)), d) + Vector((0, 0, .18 * math.sin(PI * d) + .02 * math.sin(9 * t) * (1 - d)))
        B_.rotation_euler = (0, .10 * math.sin(6 * t) * (1 - d), .10)
        bu(T, t, lt, b, x, 2.95, .5 * (1 - k), z=.12 + .03 * abs(math.sin(8 * t)) * (1 - k), look=(.5 * (1 - k), .3 - .6 * d), wide=.9, brow=.9, tilt=.05 * math.sin(6 * t), arms=(2.5 - 1.1 * d, 2.5 - 1.1 * d), blink=lt - 1.6)
        dolly(u, (-.75, -.75, 1.25), (.45, -.50, 1.55), (-.35, 3, 1.15), (.05, 2.8, 1.10), 22, (.05, -.04))
        return {}
    return anim


def s_bread(S, T):
    """Turn it in the beam: the loaf turns on a nail over the counter; its side full of light, throws a long shadow; end on, only a small round spot is left."""
    diner(.45)
    counter()
    B_ = bread(s=1.0)
    K.tube("nl", [(.28, 2.25, .78), (.28, 2.25, 1.24)], .012, R.IRON(), None)
    beam((.28, .75, 1.10), (.28, 2.25, 1.32), 420)
    z = R.ziad((-1.05, 2.95, 0), .45)

    def anim(t, lt, u):
        B_.location, B_.rotation_euler = (.28, 2.25, 1.32), (0, .04, 2 * PI * lt / 4.4)
        zi(T, t, z, (.52, -.30, 1.32, .4, 0), (-.40, -.22, 1.05, .9, 0), ease(seg(u, .05, .2)), yaw=.42, pitch=.05, brows=.6, blink=lt - 1.4)
        dolly(u, (-.75, -.70, 1.70), (-.35, -.45, 1.62), (-.10, 2.6, 1.20), (.08, 2.5, 1.24), 23, (-.05, .04))
        return {}
    return anim


def s_closed(S, T):
    """Mumu is a bread! case closed! He claps the book shut, so hard that flour goes up from the counter and settles on his cap."""
    diner()
    counter()
    b = R.burghi()
    B_ = bread(s=.8)
    B_.location, B_.rotation_euler = (.55, 2.2, .88), (0, 0, .5)
    bk = [box(K.pbr("q_cov", (.33, .10, .025), .5, coat=.5), None, (0, 0, 0), (.30, .40, .03), bevel=.01) for _ in range(2)]
    r = np.random.default_rng(31).random((500, 5))
    D = W.Dots(500, (.80, .68, .46), .5, "flr")

    def anim(t, lt, u):
        k = seg(u, .50, .56)
        for s, o in zip((-1, 1), bk):
            a = 1.25 * (1 - k)
            o.location = (-.12 + s * .155 * math.cos(1.57 - 1.57 * (1 - k)) * (1 - k) + s * .02, 2.02, .86 + .10 * k)
            o.rotation_euler = (0, s * (1.45 * k + .06), 0)
        q = seg(u, .55, 1.)
        s_ = np.sqrt(q)
        an = 2 * PI * r[:, 0]
        D.set(np.stack([-.12 + s_ * r[:, 1] * .75 * np.cos(an), 2.05 + s_ * r[:, 1] * .5 * np.sin(an), .84 + s_ * r[:, 2] * .95 - .30 * q * q], -1), (.004 + .007 * r[:, 3]) * (q > 0) * (1 - .3 * q))
        _, sz = M.shock(t, .02 * k * (1 - seg(u, .56, .68)))
        bu(T, t, lt, b, -.10, 2.75, .0, z=.16, look=(0, -.3 + .5 * k), wide=.8 + .3 * k, brow=1. - 1.3 * k, tilt=.08 * k, nod=.10 * (1 - k), arms=(1.35 + .3 * (1 - k), 1.35 + .3 * (1 - k)), blink=lt - 2.4 * u)
        dolly(u, (.45, .15 + sz, 1.50), (-.25, -.05, 1.35), (0, 2.6, 1.14), (0, 2.6, 1.18), 23, (.05, -.05))
        return {}
    return anim


def s_flip(S, T):
    """Try this pancake: Ziad at the stove, a pan with flames below; the pancake goes up, turns twice, comes down."""
    diner(.9)
    counter()
    z = R.ziad((-.45, 2.85, 0), .10)
    p = K.empty("pan", (0, 0, 0))
    V.lathe("pan", [(0, 0), (.30, 0), (.36, .07), (.345, .07), (.29, .012), (0, .012)], R.IRON(), p, n=70)
    K.tube("pan", [(-.33, .06, .05), (-.52, .16, .10)], .022, O.WOOD(1), p)
    c = cake(s=.8)
    FL = [ball(glow("q_gas", (.10, .85, .52), 3), None, (.30 + .20 * math.cos(a), 2.2 + .20 * math.sin(a), .82), (.022, .022, .04)) for a in np.linspace(0, 2 * PI, 14)[:-1]]
    ring(R.IRON(), None, (.30, 2.2, .80), .21, .015)

    def anim(t, lt, u):
        k = seg(u, .30, .72)
        up = math.sin(PI * k)
        j = .10 * math.sin(PI * seg(u, .22, .34)) - .05 * math.sin(PI * seg(u, .70, .80))
        p.location = (.30, 2.2, .87 + j)
        p.rotation_euler = (0, -.12 * math.sin(PI * seg(u, .22, .36)), 0)
        c.location = (.30, 2.2, .91 + j * (k == 0) + 1.05 * up)
        c.rotation_euler = (4 * PI * k, .12 * up, 0)
        for i, o in enumerate(FL):
            o.scale.z = .035 + .02 * math.sin(17 * t + 2.4 * i)
        zi(T, t, z, (.44, -.42, 1.10, .6, 0), (.05, -.42, 1.02 + j, .5, .1), 1, yaw=.25, pitch=.10 - .30 * up, brows=.4 + .5 * up, blink=lt - .7)
        dolly(u, (.65, -.55, 1.35), (.05, -.70, 1.45), (.05, 2.5, 1.25), (.05, 2.5, 1.30), 22, (-.05, .05))
        return {}
    return anim


def s_cake(S, T):
    """The pancake turns in the beam: full on, a bright moon; edge on, a thread; Burghi's head goes with it, his eyes grow and shrink."""
    diner(.45)
    counter()
    c = cake(s=1.05)
    K.tube("nl", [(.42, 2.2, .78), (.42, 2.2, 1.06)], .012, R.IRON(), None)
    beam((.42, .80, 1.05), (.42, 2.2, 1.40), 260)
    b = R.burghi()

    def anim(t, lt, u):
        a = 2 * PI * lt / 4.0
        c.location, c.rotation_euler = (.42, 2.2, 1.40), (PI / 2, 0, a)
        f = abs(math.cos(a))
        bu(T, t, lt, b, -.50, 2.75, .25, z=.14, look=(.8, .1), wide=.5 + .8 * f, brow=.9 * (1 - f), tilt=.14 * math.sin(a), yaw=.2, arms=(.8, .9 + .6 * f), blink=lt - 2.9)
        dolly(u, (-.65, -.65, 1.60), (-.20, -.40, 1.50), (-.05, 2.6, 1.20), (.02, 2.5, 1.22), 23, (.05, -.05))
        return {}
    return anim


def s_vote(S, T):
    """They differed: a brass balance on the counter: loaf on one pan, pancake on the other; little marbles roll in, one after the other; most of them on the side of the pancake: it sinks."""
    diner(.9)
    counter()
    E = K.empty("bal", (0, 2.2, .78))
    V.lathe("bal", [(0, 0), (.20, 0), (.18, .03), (.03, .06), (.022, .80), (0, .84)], R.GOLD(), E, n=60)
    A_ = K.empty("arm", (0, 2.2, 1.58))
    K.tube("arm", [(-.62, 0, 0), (-.3, 0, .05), (0, 0, .02), (.3, 0, .05), (.62, 0, 0)], .018, R.GOLD(), A_)
    PN = []
    for s in (-1, 1):
        p = K.empty("bpn", (0, 0, 0))
        V.lathe("bpn", [(0, 0), (.22, .02), (.30, .07), (.29, .075), (.21, .03), (0, .012)], R.GOLD(), p, n=60)
        for a in (.5, 2.6, 4.7):
            K.tube("bpn", [(.29 * math.cos(a), .29 * math.sin(a), .07), (0, 0, .47)], .006, R.IRON(), p)
        PN.append(p)
    bread(PN[0], .42).location = (0, 0, .08)
    cake(PN[1], .62).location = (0, 0, .07)
    r = random.Random(12)
    MB = []
    m_ = [K.pbr("q_mb%d" % i, c, .12, coat=1.) for i, c in enumerate(((.62, .30, .04), (.03, .30, .20), (.50, .12, .03)))]
    side = [1, -1, 1, 1, -1, 1, 1, 1, -1, 1, 1, 1]
    for i, s in enumerate(side):
        MB.append((ball(m_[i % 3], None, (0, 0, -60), (.034,) * 3), s, r.uniform(-.13, .13), -.14 - .04 * (i % 2)))

    def anim(t, lt, u):
        on = [seg(u, .10 + .062 * i, .17 + .062 * i) for i in range(len(MB))]
        w = sum(s * (k >= 1) for (o, s, x, y), k in zip(MB, on))
        w = sum(s * ease(seg(u, .17 + .062 * i, .24 + .062 * i)) for i, (o, s, x, y) in enumerate(MB))
        a = .058 * w + .012 * math.sin(5 * t)
        A_.rotation_euler = (0, a, 0)
        for s, p in zip((-1, 1), PN):
            p.location = (s * .62 * math.cos(a), 2.2, 1.58 - s * .62 * math.sin(a) - .47)
        for (o, s, x, y), k in zip(MB, on):
            q = PN[0 if s < 0 else 1].location
            o.location = Vector((q.x + x, q.y + y, q.z + .075 + .9 * (1 - k ** 2))) if k > 0 else Vector((0, 0, -60))
        dolly(u, (-.55, -.05, 1.35), (.45, .05, 1.55), (-.05, 2.3, 1.28), (.08, 2.3, 1.24), 23, (.04, -.05))
        return {}
    return anim


def s_ride(S, T):
    """A pancake travelled to us?! he imagines it: a pancake flies between stars with a small suitcase on it, steam behind; it passes him very close, he ducks."""
    P.air("blk36", .8)
    ST = O.stars(900, 22, 60, 1.3)
    key(1.05)
    b = R.burghi()
    c = cake(s=1.5)
    box(K.pbr("q_cse", (.33, .10, .025), .5, coat=.5), c, (0, 0, .085), (.18, .10, .12), bevel=.02)
    ring(R.GOLD(), c, (0, 0, .155), .035, .008, (PI / 2, 0, 0))
    box(K.pbr("q_btr", (.80, .58, .16), .5, sss=.2), c, (.14, .05, .04), (.09, .09, .035), bevel=.012)
    TR = R.Trail(260, (1, .72, .36), 1.0, 8, "stm")

    def anim(t, lt, u):
        ST(t)
        k = ease(seg(u, .05, .95)) * .5 + .5 * u
        p = Vector((lerp(-2.6, 2.8, k), lerp(4.6, 1.5, k), lerp(2.0, 1.62, k) + .06 * math.sin(4 * t)))
        c.location, c.rotation_euler = p, (.35, .10 * math.sin(3 * t), 1.5 * lt)
        TR.set(p, (1, -.55, -.05), 1.3, .16, 1)
        d = seg(k, .42, .60) * (1 - seg(k, .80, .95))
        bu(T, t, lt, b, .0, 2.35, .0, z=.02 - .22 * d, look=(lerp(-.9, .9, k), .6), wide=1. + .5 * d, brow=.9 - 1.6 * d, yaw=lerp(-.25, .25, k), tilt=.06, arms=(.7 + 1.6 * d, .7 + 1.6 * d), blink=9)
        dolly(u, (.45, -1.0, 1.0), (-.35, -.9, 1.15), (0, 2.6, 1.22), (0, 2.6, 1.26), 22, (.06, -.06))
        return {}
    return anim


def s_long(S, T):
    """More than a hundred metres: over a small town at night hangs the stone, flat, dark red, longer than the street; a football pitch below it with floodlights is about its measure."""
    P.air("nit36", 1.1)
    box(K.pbr("q_tgr", (.018, .042, .026), .95, bump=.4, bscale=6), None, (0, 12, -.05), (60, 60, .1))
    m = [K.pbr("q_h%d" % i, c, .8) for i, c in enumerate(((.42, .20, .07), (.10, .22, .15), (.52, .36, .18), (.30, .10, .035)))]
    wi = glow("q_wn6", (1, .62, .20), 3)
    r = random.Random(4)
    for i in range(170):
        x, y = r.uniform(-9, 9), r.uniform(3.4, 20)
        if abs(x) < 1.5 and 4.4 < y < 7.4:
            continue
        h, w = r.uniform(.18, .55), r.uniform(.22, .38)
        box(m[i % 4], None, (x, y, h / 2), (w, w, h), bevel=.01)
        for j in range(r.randrange(1, 4)):
            box(wi, None, (x + r.uniform(-.3, .3) * w, y - w / 2 - .004, h * r.uniform(.3, .85)), (.035, .006, .045), bevel=0)
    box(K.pbr("q_pit", (.05, .20, .045), .9), None, (0, 5.9, .012), (2.2, 1.45, .02), bevel=0)
    ln = K.pbr("q_pln", (.72, .66, .48), .8)
    for x, y, a, b_ in ((0, 5.24, 2.0, .02), (0, 6.56, 2.0, .02), (-1, 5.9, .02, 1.32), (1, 5.9, .02, 1.32), (0, 5.9, .02, 1.32)):
        box(ln, None, (x, y, .026), (a, b_, .004), bevel=0)
    ring(ln, None, (0, 5.9, .026), .22, .008)
    for x in (-1.2, 1.2):
        for y in (5.1, 6.7):
            cyl(R.IRON(), None, (x, y, .42), .012, .84)
            box(glow("q_fld", (1, .82, .5), 7), None, (x, y, .86), (.13, .04, .07), bevel=0)
            K.light("SPOT", (x, y - .02, .85), 16, (1, .84, .55), .03, (0, 5.9, 0), angle=80).visible_glossy = False
    mu = Mumu("cake", 1.25)
    K.light("AREA", (-3, 1.5, 1.0), 260, (1, .66, .34), 1.2, (0, 5.9, 2.0)).visible_glossy = False
    K.light("AREA", (4, 3, 5), 120, (.45, 1, .80), 1.2, (0, 5.9, 2.0)).visible_glossy = False

    def anim(t, lt, u):
        mu.E.location = (lerp(-.55, .25, u), 5.9, 1.75 + .05 * math.sin(1.3 * t))
        mu.E.rotation_euler = (.35 + .10 * math.sin(.9 * t), .08, .25 * t)
        dolly(u, (-1.4, .6, .75), (.9, .2, 1.65), (-.1, 6, 1.10), (.05, 6, .95), 23, (.05, -.05))
        return {}
    return anim


def s_colour(S, T):
    """What is its colour? Burghi holds a fan of paint cards, spreads them; behind it one eye."""
    diner()
    b = R.burghi()
    C_ = [(.13, .07, .035), (.26, .10, .035), (.42, .10, .025), (.52, .20, .04), (.60, .34, .08), (.66, .50, .22), (.34, .27, .12)]
    E = K.empty("fan", (0, 0, 0))
    CD = []
    for i, c in enumerate(C_):
        p = K.empty("cd", (0, .004 * i, 0))
        p.parent = E
        box(K.pbr("q_cd%d" % i, c, .6, coat=.3), p, (0, 0, .30), (.13, .003, .40), bevel=0)
        box(R.CREAM(), p, (0, .001, .06), (.13, .003, .09), bevel=0)
        CD.append(p)

    def anim(t, lt, u):
        k = ease(seg(u, .08, .45))
        E.location = (.22, 1.88, .78 + .02 * math.sin(3 * t))
        for i, p in enumerate(CD):
            p.rotation_euler = (0, (i - 3) * (.03 + .22 * k), 0)
        bu(T, t, lt, b, -.08, 2.3, .05, z=.02, look=(.8 * math.sin(2.4 * t), -.1), wide=.9, brow=.9 * math.sin(2.4 * t), tilt=.10, arms=(.8, 1.5), blink=lt - .7)
        dolly(u, (.25, -.35, 1.05), (-.25, -.15, 1.15), (.05, 2.2, 1.05), (.06, 2.2, 1.07), 23, (.05, -.05))
        return {}
    return anim


def s_red(S, T):
    """Nearer to red: one great swing of a paint brush in rust red goes across the whole night like a hill; the stone comes out of it in the same colour; Ziad looks up."""
    P.air("blk36", .8)
    ST = O.stars(600, 23, 60, 1.2)
    key(1.05, (-.5, 2.6, 1.1))
    z = R.ziad((-1.0, 2.7, -.1), .5)
    n, h = 120, 14
    BR = K.mesh("brsh", np.zeros((n * h, 3)), OK.grid(n, h), K.pbr("q_brsh", (.44, .10, .028), .45, bump=.6, bscale=60, coat=.5), None)
    mu = Mumu("cake", .62)
    r = np.random.default_rng(2).random(h)

    def anim(t, lt, u):
        ST(t)
        k = ease(seg(u, .04, .55))
        q = np.linspace(0, 1, n)[None, :] * (np.clip(k * (1.10 + .10 * r[:, None]) - .10 * r[:, None], 0, 1))
        v = np.linspace(-1, 1, h)[:, None]
        w = .42 * (1 - .45 * q)
        x = lerp(-3.4, 1.5, q)
        z_ = 1.0 + .95 * np.sin(1.5 * q + .1) + w * v + .015 * np.sin(40 * v)
        A.put(BR, np.stack([x, np.full_like(x, 5.2) + .05 * v * v, z_], -1).reshape(-1, 3))
        g = ease(seg(u, .45, .85))
        mu.E.location = (lerp(1.35, .75, g), lerp(5.0, 3.1, g), lerp(1.85, 1.45, g))
        mu.E.rotation_euler = (.6 + .3 * math.sin(t), .2, .6 * t)
        mu.E.scale = (max(.001, .62 * seg(u, .45, .62)),) * 3
        zi(T, t, z, (.52, -.22, 1.42, .3, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .3, .5)), yaw=.42, pitch=-.10, brows=.7, blink=lt - 1.1)
        dolly(u, (.25, -.75, 1.05), (-.25, -.85, 1.20), (-.05, 3, 1.22), (.0, 3, 1.25), 22, (.04, -.05))
        return {}
    return anim


def s_oven(S, T):
    """Who forgot it in the oven?! he pulls the door of an oven open: smoke, embers; on the tray the same red stone; his whistle droops."""
    diner(.8)
    E = K.empty("ovn", (.60, 2.95, 0))
    ir = R.IRON()
    for x, z, a, c in ((0, 1.32, 1.1, .14), (0, .20, 1.1, .40), (-.48, .8, .14, .92), (.48, .8, .14, .92)):
        box(ir, E, (x, 0, z), (a, .8, c), bevel=.02)
    box(K.pbr("q_ovb", (.05, .018, .008), .9, emit=(1, .22, .02), es=.35), E, (0, .36, .8), (.86, .04, .82), bevel=0)
    dr = K.empty("odr", (0, -.41, .40))
    dr.parent = E
    box(ir, dr, (0, 0, .40), (.86, .05, .80), bevel=.02)
    cyl(R.GOLD(), dr, (0, -.06, .70), .018, .6, (0, PI / 2, 0))
    box(R.GOLD(), E, (0, -.05, .62), (.80, .62, .02))
    lp = K.light("POINT", (.60, 2.95, 1.12), 0, (1, .36, .08), .15)
    lp.visible_glossy = False
    mu = Mumu("cake", .30)
    b = R.burghi()
    r = np.random.default_rng(3).random((420, 5))
    D = W.Dots(420, (1, .46, .12), 1.8, "ovs")

    def anim(t, lt, u):
        k = ease(seg(u, .10, .32))
        dr.rotation_euler = (1.50 * k, 0, 0)
        lp.data.energy = 130 * k * (1 + .12 * math.sin(13 * t))
        mu.E.location, mu.E.rotation_euler = (.60, 2.84, .75), (.15, 0, .5 * t)
        q = (r[:, 0] + .30 * lt) % 1
        D.set(np.stack([.60 + .75 * (r[:, 1] - .5) * (1 + q) + .1 * np.sin(5 * t + 9 * r[:, 2]), 2.5 - .7 * q * r[:, 3], .85 + 1.6 * q * (.4 + r[:, 2])], -1), .009 * r[:, 4] * (1 - q) * k)
        bu(T, t, lt, b, -.42, 2.35, .30, z=.02 + .03 * abs(math.sin(9 * t)) * k, look=(.8, -.35), wide=1. + .5 * k, brow=.9 - 1.5 * k, tilt=-.06 * k, yaw=.2, arms=(.9, 1.2 + 1.2 * k), blink=lt - 2.4)
        dolly(u, (.05, -.75, 1.25), (-.35, -.55, 1.35), (.05, 2.6, 1.02), (.12, 2.6, 1.02), 22, (.05, -.05))
        return {}
    return anim
