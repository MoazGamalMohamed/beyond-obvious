"""FILM 39, scene 12: corks.

Lines: 0 Z the water came back... after two or three days. | 1 B so nothing happened! come, let us forget the matter! | 2 Z watch that spot well... | 3 B bubbles... did the monster come? | 4 Z a barge! and another one! they jump like corks! | 5 B they came back?! after the lake had eaten them?! | 6 Z nine came back... out of eleven! | 7 B and where is the rest? | 8 Z it stayed there... under our feet... with the drill tower!"""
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
    from plug import Plug, whirl
    from punch import key
    from rogue import GOLD, IRON, RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "Amusing Planet"), (4, 4, "Damn Interesting"), (6, 6, "Wikipedia"), (8, 8, "Damn Interesting")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_back)), dict(t0=w(1) - .3, f=live(s_forget)), dict(t0=w(2) - .3, f=live(s_spot)), dict(t0=w(3) - .3, f=live(s_bubble)),
            dict(t0=w(4) - .3, f=live(s_cork)), dict(t0=w(5) - .3, f=live(s_burp)), dict(t0=w(6) - .3, f=live(s_nine)), dict(t0=w(7) - .3, f=live(s_rest)),
            dict(t0=w(8) - .3, f=live(s_under))]


def pond(w=30, y=(0, 26), n=(150, 150), m=None):
    """The lake as one skin. f(t, z, bumps=[(x, y, height, radius)]) ; f.h = height there."""
    X, Y = np.meshgrid(np.linspace(-w / 2, w / 2, n[0]), y[0] + (y[1] - y[0]) * np.linspace(0, 1, n[1]) ** 1.5)
    o = K.mesh("pnd", np.stack([X, Y, 0 * X], -1).reshape(-1, 3), OK.grid(n[0], n[1]), m or Q.LAKE(), None)
    st = {}

    def hgt(x, y_, t):
        z = .030 * np.sin(1.7 * x + 1.1 * t) + .026 * np.sin(2.3 * y_ - 1.4 * t + .8 * np.sin(x)) + .012 * np.sin(5 * x + 3 * y_ + 2 * t)
        for a, b, h, r in st.get("b", ()):
            d2 = ((x - a) ** 2 + (y_ - b) ** 2) / r ** 2
            z = z + h * np.exp(-d2) + .10 * abs(h) * np.cos(3.2 * np.sqrt(d2 + 1e-6) - 7 * t) * np.exp(-d2 / 7)
        return z

    def f(t, z=0., b=()):
        st["b"] = b
        A.put(o, np.stack([X, Y, z + hgt(X, Y, t)], -1).reshape(-1, 3))
    f.h = hgt
    return f


def s_back(S, T):
    """A yellow measuring staff in the lake bed, three small doors on it: day one, two, three; the water climbs past them, a duck rides up on it and salutes at every mark."""
    Q.shore("hol39", 1.15, y=18., house=True)
    L.key(1.1, (0, 3., .9))
    m = mat("g_mdf", (.235, .150, .062), .42, coat=.5, bump=.8, bscale=5, col2=(.145, .095, .040), cscale=1.4)
    K.terrain("mdf", m, (30, 26), 130, lambda x, y: -1.4 + .16 * K.fbm(x * .8, y * .8, 3, 5), None).location = (0, 11, 0)
    pd = pond()
    E = K.empty("stf", (.55, 3.7, -1.5))
    box(mat("g_stf", (.84, .56, .050), .5, coat=.4), E, (0, 0, 1.9), (.34, .10, 3.8), bevel=.01)
    ink = mat("g_ink", (.012, .040, .026), .5)
    for i in range(38):
        box(ink, E, (-.12 + .02 * (i % 5 == 0), -.052, .10 * i), (.10 if i % 5 else .15, .006, .012), bevel=0)
    for i in range(3):
        cyl(mat("g_dya", (.70, .22, .035), .5, coat=.5), E, (.03, -.06, 1.55 + .62 * i), .125, .03, (PI / 2, 0, 0), 60, .006)
        U.number(str(i + 1), .16, GOLD(), E, (.03, -.085, 1.55 + .62 * i))
    dk = O.duck(1.5)
    z = Q.ziad((-.75, 3.2, 0), .25)
    c = L.canoe(.95, 1, False)

    def anim(t, lt, u):
        zz = lerp(-1.2, .78, ease(seg(u, 0, .85)))
        pd(t, zz)
        zh = zz + float(pd.h(.05, 3.45, t))
        dk.location, dk.rotation_euler = (.12, 3.30, zh + .06), (0, .08 * math.sin(3 * t), -.7 + .15 * math.sin(2 * t))
        c.location, c.rotation_euler = (-.75, 3.2, zz + .02 + float(pd.h(-.75, 3.2, t))), (.03 * math.sin(2 * t), .03 * math.sin(1.7 * t), .15)
        z.location.z = zz + .10
        zi(T, t, z, (.42, -.42, 1.10 + .10 * math.sin(4 * t), .8, .2), (-.30, -.19, .98, 1.05, .35), ease(seg(lt, .1, .5)), yaw=.40, brows=.6, blink=lt - 1.8)
        dolly(u, (1.1, -1.5, zz + 1.35), (-.35, -1.2, zz + 1.25), (-.10, 3.4, zz + .85), (-.10, 3.4, zz + .85), 23, (.04, -.04))
        return {}
    return anim


def s_forget(S, T):
    """Burghi stamps a file shut, puts it into a drawer that floats on the lake, locks it, swallows the key, dusts his hands and wants to leave; the drawer opens again by itself."""
    Q.shore("hol39", 1.15, y=18., house=True)
    L.key(1.15, (0, 2.8, .9))
    pd = pond()
    b = Q.burghi()
    E = K.empty("cab", (.62, 2.95, .0))
    w_ = mat("g_cbn", (.30, .33, .115), .4, coat=.4)
    for i in range(3):
        if i != 1:
            box(w_, E, (0, -.02, .20 + .34 * i), (.62, .56, .31), bevel=.012)
            box(O.BRASS(), E, (0, -.31, .20 + .34 * i), (.18, .03, .035), bevel=.008)
    for sx in (-1, 1):
        box(w_, E, (sx * .325, 0, .54), (.03, .60, 1.06), bevel=.006)
    box(w_, E, (0, .29, .54), (.66, .03, 1.06), bevel=.006)
    box(w_, E, (0, 0, 1.08), (.70, .64, .04), bevel=.008)
    D = K.empty("drw", (0, 0, .54), E)
    box(w_, D, (0, -.28, 0), (.61, .035, .31), bevel=.01)
    box(w_, D, (0, .0, -.13), (.58, .54, .02), bevel=0)
    for sx in (-1, 1):
        box(w_, D, (sx * .28, 0, -.03), (.02, .54, .20), bevel=0)
    box(O.BRASS(), D, (0, -.31, 0), (.18, .03, .035), bevel=.008)
    F = K.empty("fil", (0, 0, 0))
    box(mat("g_fil", (.74, .42, .070), .8), F, (0, 0, 0), (.44, .34, .05), bevel=.01)
    for i in range(3):
        box(mat("g_cre", (.86, .78, .58), .7), F, (.03 * i - .02, -.02, .015 * (i - 1)), (.42, .34, .008), (0, 0, .06 * (i - 1)), 0)
    fl = K.empty("raf", (.3, 3.0, 0))
    for i in range(7):
        cyl(O.WOOD(i % 2), fl, (-1.2 + .40 * i, 0, -.02), .17, 1.9, (PI / 2, 0, 0), 40, .02)

    def anim(t, lt, u):
        pd(t, -.08)
        r = .03 * math.sin(1.7 * t)
        fl.location.z, fl.rotation_euler.y = r, .02 * math.sin(1.3 * t)
        E.location.z = .13 + r
        op = lerp(.42, 0, ease(seg(u, .30, .42))) + .34 * ease(seg(u, .80, .92))
        D.location.y = -op
        k = ease(seg(u, .08, .26))
        F.location = (lerp(-.05, .62, k), lerp(2.45, 2.95 - op + .02, k), lerp(1.05, .66, k) + .28 * math.sin(PI * k) + r)
        F.rotation_euler = (.2 * (1 - k), 0, .3 * (1 - k))
        ds = seg(u, .46, .52) * (1 - seg(u, .76, .8))
        cl = math.sin(15 * t) * ds
        tn = seg(u, .55, .75)
        bu(T, t, lt, b, -.42 - .35 * tn, 2.95, lerp(.35, -.5, ease(tn)) + 1.0 * seg(u, .88, .95), z=.17 + r, wide=.35 + .6 * seg(u, .88, .93), look=(lerp(.7, -.5, tn) + 1.3 * seg(u, .88, .93), -.1), brow=lerp(.9, -.6, seg(u, .88, .93)), nod=.08, arms=(lerp(1.5, .5, k) + .9 * ds + .35 * cl, lerp(1.4, .9, k) + .7 * ds - .35 * cl), blink=(lt - .7) % 1.6)
        dolly(u, (-1.0, -.9, 1.35), (.65, -.8, 1.30), (.05, 3.0, .85), (.02, 3.0, .85), 24, (-.04, .04))
        return {}
    return anim


def s_spot(S, T):
    """Ziad in the canoe with a long brass spyglass; we glide along it, through the lens: a quiet round spot of water with a ring of light; the ring trembles."""
    Q.shore("gol38", 1.15, y=22., house=True)
    L.key(1.1, (-.3, 2.2, 1.2))
    pd = pond()
    c = L.canoe(.95, 1, False)
    z = Q.ziad((-.62, 2.5, .10), PI - .45)
    G_ = K.empty("spy", (0, 0, 0))
    for i, (y, r, l) in enumerate(((0, .040, .24), (.22, .050, .24), (.44, .062, .24))):
        cyl(O.BRASS() if i % 2 == 0 else O.WOOD(1), G_, (0, y, 0), r, l, (PI / 2, 0, 0), 60, .004)
        ring(O.BRASS(), G_, (0, y + l / 2, 0), r + .003, .007, (PI / 2, 0, 0))
    ball(K.pbr("g_ln", (.16, .26, .10), .04, coat=1.), G_, (0, .56, 0), (.056, .02, .056))
    RG = [K.tube("rgl", [(math.cos(2 * PI * i / 60), math.sin(2 * PI * i / 60), 0) for i in range(61)], .018, glow("g_rgl", (1, .74, .28), 1.2), None) for _ in range(3)]

    def anim(t, lt, u):
        pd(t, 0, ((1.1, 9.5, .10 * math.sin(12 * t) * seg(u, .5, .9), .8),))
        c.location, c.rotation_euler = (-.62, 2.5, .02 + .02 * math.sin(1.7 * t)), (.02 * math.sin(2 * t), .02 * math.sin(1.5 * t), .25)
        z.location.z = .10 + .02 * math.sin(1.7 * t)
        zi(T, t, z, (.10, -.30, 1.50, .9, .3), (-.06, -.56, 1.46, .9, .2), 1, yaw=.0, pitch=.02, brows=.6 * math.sin(2 * t), blink=lt - .9)
        G_.location = (-.62 + .34 * math.sin(PI - .45), 2.5 - .34 * math.cos(PI - .45), 1.555)
        G_.rotation_euler = (-.05, 0, -.45)
        for i, o in enumerate(RG):
            f = (lt * .6 + i / 3) % 1
            r = .25 + 1.25 * f
            o.location, o.scale = (1.1, 9.5, .10), (r, r, 1.6 * (1 - f) + .02)
        k = ease(seg(u, .35, .85))
        cam((lerp(.75, .55, k), lerp(-.3, 3.6, k), lerp(1.50, 1.35, k)), (lerp(-.55, 1.05, k), lerp(2.4, 9.5, k), lerp(1.42, .15, k)), 24, roll=lerp(-.05, .03, u))
        return {}
    return anim


def s_bubble(S, T):
    """Bubbles as big as pumpkins rise one after the other beside the canoe and burst with a plop, in one of them sits a surprised frog; Burghi, plug as shield, paddle as sword."""
    Q.shore("gol38", 1.1, y=20., house=False)
    L.key(1.15, (0, 2.9, .9))
    pd = pond()
    c = L.canoe(1.1, 1, False)
    b = Q.burghi(True, "lid")
    p = Plug(1.15)
    pa = K.empty("pdd", (0, 0, 0))
    cyl(O.WOOD(1), pa, (0, 0, .35), .018, 1.0, n=24)
    ball(O.WOOD(1), pa, (0, 0, .95), (.085, .018, .19))
    BB = []
    for i in range(12):
        BB.append((ball(K.pbr("g_abb", (.86, .74, .42), .06, coat=1., alpha=.34), None, (0, 0, -9), 1), (1.05 * (-1) ** i * (.9 + .5 * ((i * .618) % 1)), 2.0 + 2.6 * ((i * .38) % 1), .17 + .13 * ((i * .77) % 1), (i * .31) % 1)))
    sp = [U.spray(30, 50 + i) for i in range(4)]

    def anim(t, lt, u):
        pd(t, 0)
        for i, (o, (x, y, r, f0)) in enumerate(BB):
            f = (lt * .55 + f0) % 1
            k = seg(f, 0, .3)
            s = r * (.35 + .65 * k) * (1 if f < .86 else 0) + 1e-4
            o.location = (x + .03 * math.sin(6 * t + i), y, -.2 + .95 * r * 1.6 * ease(k) + .10 * math.sin(3 * t + i) * k + .15 * f)
            o.scale = (s * (1 + .06 * math.sin(11 * t + i)), s, s * (1 - .06 * math.sin(11 * t + i)))
            if i < 4:
                sp[i](seg(f, .86, 1.), (x, y, .35), .5, .3, r=.014)
        c.location, c.rotation_euler = (0, 3.0, .03 + .03 * math.sin(3 * t)), (.05 * math.sin(3.3 * t), .04 * math.sin(2.7 * t), .3)
        bu(T, t, lt, b, 0, 3.0, .5 * math.sin(2.2 * t), z=.13 + .03 * math.sin(3 * t), wide=1., look=(.9 * math.sin(4.4 * t), -.3), brow=-.9, nod=.08, arms=(1.35, 2.1 + .25 * math.sin(9 * t)), shake=.6, blink=lt - 1.1)
        h = Q.hand(b, -1, (0, -.10, .02))
        p.E.location, p.E.rotation_euler = h, (PI / 2, 0, .1 * math.sin(3 * t))
        h = Q.hand(b, 1, (0, -.03, 0))
        pa.location, pa.rotation_euler = h, (.15, .35 + .25 * math.sin(9 * t), 0)
        dolly(u, (1.2, -.9, .75), (-.55, -.6, 1.15), (0, 3.0, .72), (0, 3.0, .82), 23, (.06, -.06))
        return {}
    return anim


def corks(n, seed, s=1.):
    """Barges that shoot out of the water. (B, times set by the shot): put(i, k 0..1, x, y, side, t, pd)."""
    BG = [Q.Barge(i % 3, s, load=i % 2 == 0) for i in range(n)]
    SP = [U.spray(150, seed + i) for i in range(n)]

    def put(i, lt, t0, x, y, r, t, pd, H=3.0, top=0.):
        """Under water before t0; leaps, falls back at +1.5 s, then rocks."""
        k = lt - t0
        e = BG[i].E
        if k < 0:
            e.location = (x, y, -7)
            SP[i](0, (0, 0, -9), 1, 1)
            return
        T_ = 1.45
        f = min(1, k / T_)
        zz = -1.2 + (H + 1.2) * (1 - (1 - 2 * min(f, .5)) ** 2) if f < .5 else H * (1 - (2 * f - 1) ** 2)
        d = max(0, k - T_)
        zz = zz + .03 + top if f < 1 else .06 + .22 * math.exp(-2.2 * d) * math.cos(6 * d) * (d > 0) * -1 + .02 * math.sin(2 * t + i)
        e.location = (x, y, zz)
        p = 1.15 * (1 - ease(f)) + (.18 * math.exp(-1.6 * d) * math.sin(5 * d) if d > 0 else 0)
        e.rotation_euler = (.25 * math.sin(4 * f * PI) * (1 - f), -p, r)
        SP[i](min(1, k / 1.2), (x, y, .05), 2.6 * s, 2.6, r=.050 * s)
        if d > 0 and k > T_:
            SP[i](min(1, d / 1.0), (x, y, .05), 2.8 * s, 1.5, r=.045 * s)
    return BG, put


def s_cork(S, T):
    """The lake swells to a hill, the hill bursts, and a whole iron barge stands upright in the air, water runs from it; behind it a second, a third, bang, bang; the canoe with the two bounces on the waves like a leaf."""
    Q.shore("gol38", 1.2, y=26., house=True)
    pd = pond(36, (0, 30), (170, 170))
    BG, put = corks(3, 60, 1.05)
    c = L.canoe(.95, 1, False)
    z, b = Q.ziad((0, 0, 0), .3), Q.burghi()

    def anim(t, lt, u):
        sw = (.95 * math.exp(-((lt - .35) / .28) ** 2), .9 * math.exp(-((lt - 1.35) / .25) ** 2), .9 * math.exp(-((lt - 2.15) / .25) ** 2))
        pd(t, 0, ((1.35, 8.2, sw[0], 1.4), (-2.3, 11.0, sw[1], 1.4), (3.6, 13.5, sw[2], 1.4)))
        put(0, lt, .45, 1.35, 8.2, .35, t, pd, 2.6)
        put(1, lt, 1.45, -2.3, 11.0, 2.7, t, pd, 3.0)
        put(2, lt, 2.25, 3.6, 13.5, .1, t, pd, 3.2)
        w = .16 * math.sin(5 * t) * seg(lt, .6, 1.)
        c.location, c.rotation_euler = (-1.15, 4.3, .06 + w), (.16 * math.sin(5 * t + 1) * seg(lt, .6, 1.), .12 * math.sin(4 * t), .25)
        z.location = (-.85, 4.25, .13 + w)
        z.rotation_euler.z = .45
        zi(T, t, z, (.46, -.38, 1.30, .9, .2), (-.40, -.30, 1.35, 1.0, .2), ease(seg(lt, .3, .6)), yaw=.35, pitch=-.12, brows=1., blink=lt - 2.4)
        bu(T, t, lt, b, -1.65, 4.35, .55, z=.13 + w, wide=1., look=(.7, .5), brow=-.4, nod=-.12, arms=(2.6, 2.6), shake=.4, blink=lt - 1.9)
        dolly(u, (-1.4, -1.7, 1.0), (.55, -1.5, 1.35), (.0, 7, 1.35), (.10, 7, 1.40), 27, (.05, -.05))
        return {}
    return anim


def s_burp(S, T):
    """The lake has a mouth: two waves are lips, two buoys the eyes; it hiccups and spits out a barge, politely covers its mouth with a wave, a fishbone... a chimney pot flies after it; Burghi holds out a napkin."""
    Q.shore("hol39", 1.15, y=20., house=False)
    L.key(1.15, (-.9, 2.8, .9))
    X, Y = np.meshgrid(np.linspace(-13, 13, 190), -3 + 27 * np.linspace(0, 1, 170) ** 1.25)
    o = K.mesh("lkm", np.stack([X, Y, 0 * X], -1).reshape(-1, 3), OK.grid(190, 170), Q.LAKE(), None)
    MO = (1.0, 7.2)
    ink = ball(mat("g_thr", (.24, .060, .020), .5, coat=.6), None, (MO[0], MO[1], -.62), (1.3, .75, .5))
    import sea5 as Z5
    e = K.empty("lky", (MO[0], MO[1] + 1.05, .45))
    EY = Z5.eyes(e, .33, .62, 0, .35)
    BG, put = corks(1, 70, .72)
    b = Q.burghi()
    nk = K.mesh("nap", [(0, 0, 0)] * 400, OK.grid(20, 20), mat("g_nap", (.86, .76, .52), .9), None)
    U_, V_ = np.meshgrid(np.linspace(0, 1, 20), np.linspace(0, 1, 20))
    c = L.canoe(.95, 1, False)

    def anim(t, lt, u):
        hk = math.exp(-((lt - .50) / .13) ** 2)
        op = .25 + .85 * math.exp(-((lt - .72) / .30) ** 2) + (.30 * abs(math.sin(9 * t)) if .55 < u < .8 else 0)
        x, y = (X - MO[0]) / 1.55, (Y - MO[1]) / (.25 + .62 * op)
        d = np.sqrt(x * x + y * y + 1e-6)
        z = .03 * np.sin(1.7 * X + t) + .025 * np.sin(2.3 * Y - 1.3 * t) + .36 * np.exp(-((d - 1.15) / .28) ** 2) - 1.1 * np.clip(1 - d, 0, 1) ** .5 * min(1, op * 1.3) + .30 * hk * np.exp(-d * d / 6)
        A.put(o, np.stack([X, Y, z], -1).reshape(-1, 3))
        ink.scale = (1.35, .30 + .75 * op, .5)
        e.location.z = .42 + .35 * hk + .03 * math.sin(2 * t)
        Z5.look(EY, -.45 * seg(u, .5, .6), -.35, .33, (lt - .42) % 9 if lt < 1 else (lt - 1.9), .9 - .6 * seg(u, .5, .7))
        put(0, lt, .62, MO[0] + .1 + .55 * min(1.5, max(0, lt - .62)), MO[1] - .1 - .9 * min(1.5, max(0, lt - .62)), .5, t, None, 2.4)
        c.location, c.rotation_euler = (-1.0, 3.5, .04 + .06 * math.sin(4 * t)), (.05 * math.sin(4 * t), .04 * math.sin(3 * t), .2)
        bu(T, t, lt, b, -1.0, 3.5, .55, z=.14 + .06 * math.sin(4 * t), wide=1. - .4 * seg(u, .6, .7), look=(.8, .1), brow=-.6 + .9 * seg(u, .6, .7), arms=(1.3, 1.3 + .7 * seg(u, .55, .7)), shake=.3 * (u < .5), blink=lt - 1.6)
        h = Q.hand(b, 1, (0, -.04, -.02))
        k = ease(seg(u, .5, .62)) + .002
        A.put(nk, np.stack([h[0] + .40 * k * (U_ - .3), h[1] - .04 * np.sin(6 * U_ + 4 * t) * V_, h[2] - .42 * k * V_], -1).reshape(-1, 3))
        dolly(u, (-1.8, -1.2, 1.5), (.35, -1.0, 1.35), (.05, 6, .75), (.15, 6, .85), 26, (-.04, .04))
        return {}
    return anim


def s_nine(S, T):
    """A school photo: nine barges in three rows, each with a brass number, wet hair of water weed, two chairs in front stay empty; Ziad points at them, one after the other, and stops at the empty ones."""
    Q.lawn("gol38", 1.05)
    key(1.15, (0, 3.6, 1.1))
    BG = []
    for i in range(3):
        box(O.WOOD(i % 2), None, (0, 4.6 + .85 * i, .14 + .42 * i), (4.4, .85, .28 + .84 * i), bevel=.02)
    import sea5 as Z5
    EY = []
    for i in range(9):
        r, c_ = i // 3, i % 3
        g = Q.Barge(i % 3, .40, load=i % 2 == 0)
        x, y, z_ = -1.35 + 1.35 * c_, 4.55 + .85 * r, .36 + .84 * r
        E = K.empty("bgh", (x, y, z_))
        g.E.parent = E
        U.number(str(i + 1), .20, GOLD(), E, (.30, -.33, .02))
        EY.append((E, Z5.eyes(E, .085, .10, -.26, .28)))
        for j in range(5):
            K.tube("wed", [(-.35 + .17 * j, -.02, .42), (-.36 + .18 * j, -.16, .34), (-.36 + .18 * j, -.20, .16)], .018, mat("g_wee", (.075, .15, .030), .7, coat=.4), E, [1, .9, .3])
    CH = []
    for i in range(2):
        e = K.empty("chr", (.50 + .85 * i, 3.55, 0))
        wd = mat("g_chr", (.70, .22, .035), .5, coat=.5)
        box(wd, e, (0, 0, .42), (.46, .42, .05), bevel=.01)
        box(wd, e, (0, .20, .78), (.46, .04, .40), bevel=.01)
        for a in (-1, 1):
            for b_ in (-1, 1):
                cyl(wd, e, (.19 * a, .17 * b_, .21), .020, .42, n=20)
            cyl(wd, e, (.19 * a, .20, .55), .018, .30, n=20)
        U.number(str(10 + i), .17, GOLD(), e, (0, .17, .76))
        CH.append(e)
    z = Q.ziad((-1.75, 3.2, 0), .5)

    def anim(t, lt, u):
        n = min(9, int(u / .62 * 9.5))
        for i, (E, ey) in enumerate(EY):
            up = math.exp(-((u - .62 * (i + .8) / 9.5) / .030) ** 2)
            E.location.z = .36 + .84 * (i // 3) + .14 * up
            E.rotation_euler = (0, .05 * math.sin(3 * t + i), 0)
            Z5.look(ey, -.4 + .9 * seg(u, .62, .7), -.6 * seg(u, .62, .7), .085, (lt - .3 * i) % 2.6, .4 + .6 * up)
        s = seg(u, .66, .74)
        a = .5 + .35 * math.sin(9 * lt) * (1 - s)
        zi(T, t, z, (.55, -.44, lerp(1.35, .98, s) + .12 * math.sin(14 * lt) * (1 - s), .8 + .2 * a, .2), (-.30, -.19, .98, 1.05, .35), ease(seg(lt, .05, .4)), yaw=.5, pitch=.14 * s, brows=.8 - 1.0 * s, blink=lt - 1.9)
        for i, e in enumerate(CH):
            e.rotation_euler = (0, .02 * math.sin(20 * t) * s, 0)
        dolly(u, (-1.1, -1.6, 1.9), (.65, -1.0, 1.35), (-.15, 4.4, 1.15), (.0, 4.2, .98), 25, (-.04, .04))
        return {}
    return anim


def s_rest(S, T):
    """Under the surface: Burghi's head hangs upside down into the green water, cheeks full of air, a lamp in his hand, and looks around: far below only darkness and two dots that twinkle."""
    P.air("hol39", .8)
    K.Fog(5, 26, (.040, .13, .060), .9)
    sf_ = pond(26, (-2, 24), (140, 140), K.pbr("g_und", (.16, .30, .10), .10, coat=1., alpha=.55))
    K.light("AREA", (0, 3.5, 3.4), 420, (.80, 1.0, .50), 4)
    K.light("AREA", (.9, 1.2, .9), 60, (1, .86, .55), 1.2)
    b = Q.burghi(True, "none")
    PV = K.empty("ups", (0, 3.0, 1.62))
    lm = K.empty("lmp", (0, 0, 0))
    cyl(O.BRASS(), lm, (0, 0, 0), .055, .16, n=40, bevel=.008)
    ball(glow("g_lmp", (1, .78, .34), 4.), lm, (0, 0, -.10), .05)
    ll = K.light("POINT", (0, 0, 0), 34, (1, .80, .42), .06)
    BB = [ball(K.pbr("g_abb", (.86, .74, .42), .06, coat=1., alpha=.34), None, (0, 0, -9), 1) for _ in range(16)]
    q = np.random.default_rng(3).random((16, 3))
    DT = [ball(glow("g_tdt", (1, .70, .24), 2.2), None, (.55 + .5 * i, 11, -4.2 + .1 * i), .07) for i in range(2)]
    bd = [K.tube("kpl", [(x, y, -7), (x + .2, y, -4.5), (x - .15, y, -2.4), (x + .1, y, -.8)], .07, mat("g_wee", (.075, .15, .030), .7, coat=.4), None, [1, .9, .6, .2]) for x, y in ((-2.4, 7), (2.7, 8), (-3.4, 10), (3.9, 11))]
    M_ = Vector

    def anim(t, lt, u):
        sf_(t, 1.62)
        lk = math.sin(1.9 * lt)
        bu(T, t, lt, b, 0, 0, .55 * lk, z=0, wide=1., look=(.6 * lk, .5), brow=-.5, nod=-.22, arms=(2.2, 2.3 + .2 * math.sin(3 * t)), blink=(lt - .9) % 1.5)
        dn = lerp(.35, .0, ease(seg(lt, 0, .5)))
        b.rotation_euler = (PI, 0, PI + .45 * lk)
        b.location = (0, 3.0, 1.62 + .30 + dn)
        ll.location = (.55, 2.5, .55)
        lm.location = (.55, 2.6, .62)
        for i, o in enumerate(BB):
            f = (q[i, 0] + .5 * t) % 1
            o.location = (.10 + .35 * (q[i, 1] - .5) + .05 * math.sin(7 * t + i), 2.55, .85 + .75 * f)
            o.scale = (.035 * (.3 + q[i, 2]) * (.5 + f),) * 3
        for i, o in enumerate(DT):
            k = .5 + .5 * math.sin(5 * t + 2 * i)
            o.scale = (.05 + .04 * k,) * 3
        dolly(u, (.55, -.8, .55), (-.40, -.4, .95), (.05, 3.0, .92), (.10, 3.0, .70), 25, (.08, -.08))
        return {}
    return anim


def s_under(S, T):
    """Deep, deep down in the drowned mine: between pillars of salt the leaning drill tower with one lamp that still blinks, beside it two barges at a table like old men, playing cards; a crab deals."""
    P.air("gol38", .45)
    K.Fog(7, 30, (.045, .11, .055), .9)
    for i, (x, y) in enumerate(((-4.6, 8.5), (4.9, 8.8), (-3.4, 14.5), (3.6, 15), (-7.5, 12), (7.8, 13))):
        Q.pillar((x, y, 0), 1.7, 6.5, i)
    m = Q.SALT(0)
    K.terrain("flr", m, (30, 30), 120, lambda x, y: .12 * K.fbm(x, y, 3, 5)).location = (0, 11, 0)
    tw = Q.Tower((.4, 11.5, -.4), 1.05, 5.)
    tw.E.rotation_euler = (.05, .26, .3)
    import sea5 as Z5
    EY, BG = [], []
    for i, x in enumerate((-1.25, 1.25)):
        g = Q.Barge(i, .62, load=False)
        E = K.empty("old", (x, 5.6, .62))
        g.E.parent = E
        g.E.rotation_euler = (0, 0, 0 if i else PI)
        BG.append(E)
        EY.append(Z5.eyes(E, .13, .16, -.42, .30))
        for j in range(5):
            K.tube("wed", [(-.22 + .11 * j, -.44, .14), (-.22 + .11 * j, -.50, -.02), (-.20 + .10 * j, -.48, -.24 - .06 * (2 - abs(j - 2)))], .026, mat("g_wbd", (.62, .56, .30), .8), E, [1, .9, .3])
    cyl(O.WOOD(1), None, (0, 5.0, .62), .55, .05, n=80, bevel=.01)
    cyl(O.WOOD(0), None, (0, 5.0, .30), .07, .6, n=30)
    CD = []
    for i in range(8):
        e = K.empty("crd", (0, 0, 0))
        box(mat("g_cre", (.86, .78, .58), .6), e, (0, 0, 0), (.13, .19, .006), bevel=.001)
        ball(mat("g_crr" if i % 2 else "g_crg", (.62, .14, .030) if i % 2 else (.10, .24, .060), .6), e, (0, 0, .004), (.030, .040, .002))
        CD.append(e)
    cr = K.empty("crb", (0, 5.32, .70))
    ball(mat("g_crb", (.72, .24, .040), .35, coat=.8, bump=.4, bscale=30), cr, (0, 0, .02), (.15, .11, .075))
    CL = [ball(mat("g_crb", (.72, .24, .040), .35, coat=.8, bump=.4, bscale=30), cr, (s * .20, -.12, .04), (.060, .075, .045)) for s in (-1, 1)]
    ce = Z5.eyes(cr, .032, .055, -.07, .12)
    K.light("AREA", (-1.5, 2.6, 3.2), 300, (1, .82, .46), 2.5, (0, 5.3, .7)).visible_glossy = False
    K.light("AREA", (2.5, 9.0, 4.5), 260, (.70, 1.0, .45), 3, (0, 11.5, 2))
    BB = [ball(K.pbr("g_abb", (.86, .74, .42), .06, coat=1., alpha=.34), None, (0, 0, -9), 1) for _ in range(14)]
    q = np.random.default_rng(6).random((14, 4))

    def anim(t, lt, u):
        tw.set(t, 0., 1. if math.sin(5 * t) > -.2 else .1)
        for i, E in enumerate(BG):
            E.location.z = .62 + .03 * math.sin(1.6 * t + 2 * i)
            E.rotation_euler = (0, .05 * math.sin(1.2 * t + i), (.35, -.35)[i])
            Z5.look(EY[i], (.6, -.6)[i] * (1 if math.sin(2 * t + 3 * i) > -.4 else -.4), -.45, .13, (lt - .8 * i) % 2.3, .25)
        n = lt * 3
        for i, e in enumerate(CD):
            k = ease(min(1, max(0, n - i)))
            s = 1 if i % 2 else -1
            e.location = (lerp(0, s * (.24 + .03 * i), k), lerp(5.15, 4.82 + .03 * i, k), .655 + .004 * i + .16 * math.sin(PI * k))
            e.rotation_euler = (0, 2 * PI * k * .5 * 0, s * (.5 + 2.5 * k))
        for i, o in enumerate(CL):
            o.location.z = .04 + .08 * max(0, math.sin(9.4 * lt + PI * i))
        Z5.look(ce, .6 * math.sin(9.4 * lt), -.4, .032, (lt - .6) % 1.8, .5)
        for i, o in enumerate(BB):
            f = (q[i, 0] + .16 * t) % 1
            o.location = (-3 + 6 * q[i, 1], 4.8 + 5 * q[i, 2], 5 * f)
            o.scale = (.04 + .06 * q[i, 3],) * 3
        k = ease(u)
        cam((lerp(1.9, -.35, k), lerp(-1.6, .9, k), lerp(4.0, 1.35, k)), (lerp(.5, .0, k), lerp(10, 5.2, k), lerp(2.6, .80, k)), 25, roll=lerp(.07, -.03, u))
        return {}
    return anim
