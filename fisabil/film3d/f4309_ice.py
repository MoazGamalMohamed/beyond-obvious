"""FILM 43, scene 9: the ice.

Lines: 0 B cold! very cold! where has the sea gone?! | 1 Z seven hundred million years ago... almost our whole earth froze! | 2 B the biggest snowball! who will throw it?! | 3 Z and ice, when it creeps... scrapes the rock like a file! | 4 B these are the traces of his fingernails! we've caught the thief! | 5 Z wait! he left us pages from his time... in the east of the canyon! | 6 B a thief who forgets pages?! perhaps his fingers were frozen! | 7 Z some scientists say: he has a share... but he was not alone! | 8 B so he has an accomplice! give me a coat... then we search!"""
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
    import marac as L
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import plug as Q
    import punch as R
    import taiga as A
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import cam, live
    from milpa import glow
    import strata as S0
    from strata import ROCK, SCHIST, Bill, Book, Cliff, Eyes, Heat, Ice, Paper, River, crumbs, dirham, hb, keylight, strata
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "PNAS 2019"), (3, 3, "PNAS 2019"), (5, 5, "Nature World News"), (7, 7, "Live Science")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_freeze)), dict(t0=w(1) - .3, f=live(s_rink)), dict(t0=w(2) - .3, f=live(s_throw)), dict(t0=w(3) - .3, f=live(s_file)),
            dict(t0=w(4) - .3, f=live(s_nails)), dict(t0=w(5) - .3, f=live(s_east)), dict(t0=w(6) - .3, f=live(s_fingers)), dict(t0=w(7) - .3, f=live(s_share)),
            dict(t0=w(8) - .3, f=live(s_coat))]


def ICEM(n=0):
    return (K.pbr("s_ic1", (.34, .52, .42), .07, coat=1., bump=.18, bscale=3, col2=(.50, .63, .47), cscale=.8, sss=.2), mat("s_snw", (.78, .78, .64), .9, bump=.8, bscale=12, sss=.2), K.pbr("s_ic3", (.12, .27, .22), .05, coat=1., bump=.2, bscale=3, col2=(.20, .38, .29), cscale=1.))[n % 3]


def _field(w=40, d=70, y0=-4, seed=2, flat=2.5):
    """A field of ice, smooth in the middle, with drifts of snow at the sides."""
    r = np.random.default_rng(seed)
    p = r.uniform(0, 6, 6)
    n, m = 130, 110
    x, y = np.meshgrid(np.linspace(-w / 2, w / 2, n), y0 + d * np.linspace(0, 1, m) ** 1.5)
    k = np.clip((np.abs(x) - flat) / 4, 0, 1)
    z = k * (.9 + .5 * np.sin(.5 * x + p[0]) * np.cos(.35 * y + p[1]) + .3 * np.sin(1.1 * y + p[2])) * .8
    K.mesh("fld", np.stack([x, y, z - .02], -1).reshape(-1, 3), OK.grid(n, m), ICEM(1), None)
    hb(ICEM(0), None, (0, y0 + d / 2, -.055), (flat + .6, d / 2, .05), bevel=0)


def _flakes(n=160, box_=((-3.5, 3.5), (.6, 8), (0, 4)), seed=3):
    r = np.random.default_rng(seed)
    q = r.random((n, 5))
    S_ = [ball(ICEM(1), None, (0, 0, -9), .008 + .014 * q[i, 3]) for i in range(n)]
    (x0, x1), (y0, y1), (z0, z1) = box_

    def f(t, wind=.4, fall=.16):
        for i, o in enumerate(S_):
            a = q[i]
            o.location = (x0 + (x1 - x0) * ((a[0] + wind * t * .15 + .02 * math.sin(3 * t + 9 * a[4])) % 1), y0 + (y1 - y0) * a[1], z1 - (z1 - z0) * ((a[2] + fall * t * (.6 + a[4])) % 1))
    return f


def _bergs(n=16, seed=4, y=(16, 40), h=(2, 7)):
    r = random.Random(seed)
    for i in range(n):
        q = -1 if i % 2 else 1
        hh, w = r.uniform(*h), r.uniform(1.6, 3.6)
        k = 7
        v = [(w * r.uniform(.8, 1.2) * math.cos(2 * PI * j / k) * s, w * r.uniform(.8, 1.2) * math.sin(2 * PI * j / k) * s, z * hh + r.uniform(-.1, .1) * hh) for z, s in ((-.1, 1.15), (.45, .85), (.85, .42)) for j in range(k)] + [(r.uniform(-.2, .2) * w, 0, hh)]
        F = [f for a in range(2) for j in range(k) for f in ((a * k + j, a * k + (j + 1) % k, (a + 1) * k + j), (a * k + (j + 1) % k, (a + 1) * k + (j + 1) % k, (a + 1) * k + j))] + [(2 * k + j, 2 * k + (j + 1) % k, 3 * k) for j in range(k)]
        o = K.mesh("brg", v, F, ICEM(0 if i % 3 else 1), None, smooth=False)
        o.location = (q * r.uniform(4, 22), r.uniform(*y), 0)


def _scarf(o):
    return ring(K.pbr("s_yel", (.62, .36, .045), .8), o, (0, 0, .72), .17, .045)


def s_freeze(S, T):
    """The last wave of the abyss freezes in mid-air, crack, crack, with foam and all; Burghi hangs in it up to the waist, an icicle at the nose, and his lamp flickers; behind it the white silence begins."""
    P.air("ice43", 1.1)
    _field(flat=3.2, seed=5)
    _bergs(14, 5)
    n, m = 90, 50
    wm = ICEM(2)
    a, f = np.meshgrid(np.linspace(-2.6, 2.6, n), np.linspace(0, 1, m))
    cr = 1.75 - .16 * a ** 2 * .5 + .10 * np.sin(3 * a)
    th = 4.2 * f ** 1.1
    R_ = .55 * cr
    y = 4.5 - np.where(th < PI / 2, .9 * (1 - np.sin(th)) * -1.3, 0) - np.maximum(0, th - PI / 2) * .02 - R_ * (1 - np.cos(np.maximum(0, th - .6))) * .72
    z = np.where(th < .6, cr * .35 * th / .6, cr * .35 + R_ * 1.15 * np.sin(np.clip(th - .6, 0, PI)) + 0)
    WV = np.stack([a, y, z + .03 * np.sin(9 * a + 5 * f)], -1).reshape(-1, 3)
    o = K.mesh("wvf", WV, OK.grid(n, m), wm, None)
    o.modifiers.new("s", "SOLIDIFY").thickness = .10
    r = random.Random(4)
    top = [i for i in range(len(WV)) if .60 < (i // n) / m < .99]
    for i in range(150):
        p = WV[r.choice(top)]
        ball(ICEM(1), None, tuple(p + np.array([r.uniform(-.03, .03), r.uniform(-.05, .02), r.uniform(-.05, .05)])), r.uniform(.02, .06))
    for i in range(34):
        x = -2.4 + 4.8 * i / 33
        j = int((x + 2.6) / 5.2 * (n - 1))
        p = WV[(m - 1) * n + j]
        h = r.uniform(.12, .45)
        K.prim("cone", "icl", ICEM(0), None, loc=(p[0], p[1], p[2] - h / 2 + .03), rot=(PI, 0, 0), radius1=.035, radius2=.002, depth=h, vertices=9)
    CB = [hb(ICEM(0), None, (.10 + .22 * math.cos(i * 1.05), 2.62 + .20 * math.sin(i * 1.05), .20 + .07 * (i % 3)), (.17, .15, .22 + .05 * (i % 2)), (.2 * math.sin(i), .2 * math.cos(i), i), bevel=.04) for i in range(6)]
    b, zd = S0.burghi(), S0.ziad()
    IN = K.prim("cone", "icl", ICEM(0), None, radius1=.022, radius2=.001, depth=.16, vertices=9)
    fl = _flakes(170)
    keylight(1.35, (0, 3, 1.1))

    def anim(t, lt, u):
        fl(t, .7)
        sh = .012 * math.sin(38 * t)
        for i, c in enumerate(CB):
            c.scale = tuple(q * ease(seg(u, .02 + .04 * i, .16 + .04 * i)) + .0001 for q in (.17, .15, .22 + .05 * (i % 2)))
        bu(T, t, lt, b, .10 + sh, 2.60, .10 * math.sin(1.4 * t), z=.10, look=(.6 * math.sin(1.4 * t), .1), wide=1.3, brow=1., tilt=.02 * math.sin(33 * t), arms=(1.0 + .06 * math.sin(35 * t), 1.0 + .06 * math.sin(36 * t)), blink=lt - 1.)
        IN.location, IN.rotation_euler = (.10 + sh, 2.27, 1.03), (PI, 0, 0)
        IN.scale = (1, 1, max(.01, seg(u, .2, .5)))
        zd.location = (-1.25, 3.0, 0)
        zi(T, t, zd, (.12, -.24, 1.12 + .01 * math.sin(30 * t), -.2, .3), (-.12, -.24, 1.10 + .01 * math.sin(31 * t), .2, .3), 1, yaw=.35 * math.sin(1.1 * t), brows=.7, lean=.06, blink=lt - .8)
        dolly(u, (1.2, -.75, 1.05), (-.65, -1.05, 1.45), (0, 3.6, 1.05), (-.05, 3.6, 1.10), 23, (.08, -.06))
        return {}
    return anim


def s_rink(S, T):
    """We rise: the ice goes on and on; and the whole earth hangs there, a white ball with a green shimmer; on it one skater, tiny, draws a line right round it, and comes back from the other side."""
    P.air("lib43", .75)
    rr = random.Random(4)
    for _ in range(170):
        ball(glow("s_str", (1, .86, .56), 3.), None, (rr.uniform(-40, 40), 60, rr.uniform(-22, 40)), rr.uniform(.05, .15))
    R_ = 2.3
    C_ = Vector((0, 7.5, 1.3))
    n, k = 320, 160
    v = []
    r = np.random.default_rng(2)
    pp = r.uniform(0, 6, 5)
    for j in range(k):
        la = -PI / 2 + PI * j / (k - 1)
        for i in range(n):
            lo = 2 * PI * i / n
            h = .5 * math.sin(3 * lo + pp[0] + 2 * math.sin(2 * la)) * math.sin(4 * la + pp[1]) + .3 * math.sin(7 * lo + pp[2]) * math.cos(6 * la)
            q = R_ * (1 + .016 * h)
            v.append((q * math.cos(la) * math.sin(lo), -q * math.cos(la) * math.cos(lo), q * math.sin(la)))
    G_ = K.empty("glb", tuple(C_))
    F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k - 1) for i in range(n)]
    o = K.mesh("glb", v, F, ICEM(1), G_)
    o.data.materials.append(ICEM(2))
    for j in range(k - 1):
        for i in range(n):
            la, lo = PI * (j + .5) / (k - 1) - PI / 2, 2 * PI * i / n
            if abs(la + .10 * math.sin(3 * lo + 1)) < .055 and math.sin(2 * lo + .6) > .1:            # a last belt of open water at the equator
                o.data.polygons[j * n + i].material_index = 1
    LN = K.tube("skl", [(0, 0, 0)] * 120, .012, glow("s_skl", (1, .60, .18), 2.5), None)
    b = S0.burghi()
    zd = S0.ziad()
    BD = [_scarf(b)]
    del BD
    keylight(1.3, (0, 4.5, 1.4))
    SU = K.light("AREA", (-7, 1.5, 6), 900, (1, .82, .58), 3., tuple(C_))
    SU.visible_glossy = False

    def pt(a, q=1.02):
        # a tilted great circle, seen from the front
        p = Vector((math.sin(a), -math.cos(a) * math.cos(.38), math.cos(a) * math.sin(.38) + 0)) * R_ * q
        return C_ + p

    def anim(t, lt, u):
        G_.rotation_euler = (.2, 0, .12 * t)
        a = lerp(-2.0, 4.6, u)
        L_ = [pt(lerp(-2.0, a, i / 119), 1.018) for i in range(120)]
        A.pts(LN, [tuple(q) for q in L_])
        p = pt(a, 1.02)
        up = (p - C_).normalized()
        b.scale = (.30,) * 3
        bu(T, t, lt, b, p.x, p.y, 1.1, z=p.z, look=(.6, 0), wide=1.1, brow=.8, tilt=0, arms=(1.5 + .5 * math.sin(6 * t), 1.5 - .5 * math.sin(6 * t)), blink=lt - 1.)
        b.rotation_euler = (0, math.atan2(up.x, up.z) + .12 * math.sin(6 * t), .9)
        zd.scale = (.62,) * 3
        zd.location = (-1.62, 3.1, .25 + .03 * math.sin(1.5 * t))
        zi(T, t, zd, (.48, -.24, 1.35, .5, .4), (-.24, -.28, 1.05, -.1, .1), 1, yaw=.55, brows=.7, blink=lt - .8)
        dolly(u, (.6, -.4, 1.5), (-.25, -1.5, 1.35), (0, 7, 1.35), (-.05, 7, 1.35), 25, (.10, -.08))
        return {}
    return anim


def s_throw(S, T):
    """Burghi rolls a snowball, bigger and bigger, until it is the earth; he lifts it over his head, his wheel bends; the ball looks down at him; he sinks into the snow, and only the earth is left on top, content."""
    P.air("ice43", 1.15)
    _field(flat=2.2, seed=7)
    _bergs(12, 9)
    fl = _flakes(150, seed=5)
    B_ = K.empty("sbl", (0, 0, 0))
    n, k = 60, 30
    r = np.random.default_rng(5)
    v = [(math.cos(la) * math.sin(lo) * q, -math.cos(la) * math.cos(lo) * q, math.sin(la) * q) for la in np.linspace(-PI / 2, PI / 2, k) for lo in np.linspace(0, 2 * PI, n, endpoint=False) for q in (1 + .03 * math.sin(5 * lo + 3 * la) + .02 * math.sin(11 * lo - 5 * la),)]
    K.mesh("sbl", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k - 1) for i in range(n)], ICEM(1), B_)
    Y = S0.Eyes(B_, (0, -.99, .10), 2.4, gap=.12, brow=ICEM(2))
    b = S0.burghi()
    TR = K.mesh("trk", np.zeros((40 * 6, 3)), OK.grid(40, 6), ICEM(0), None)
    PF = [ball(frost.PUFF(.35), None, (0, 0, -9), .1) for _ in range(14)]
    keylight(1.35, (0, 3, 1.1))

    def anim(t, lt, u):
        fl(t, .4)
        g = seg(u, 0, .42)
        x = lerp(-2.3, .15, ease(g))
        R_ = lerp(.12, .62, g)
        up = ease(seg(u, .46, .60))
        dn = seg(u, .74, .80) ** 2
        bx = x - .1 - (R_ + .30) * (1 - up)
        zb = -1.28 * dn
        B_.location = (lerp(x, bx + .02 + .05 * math.sin(7 * t) * (1 - dn), up), lerp(2.85, 2.95, up), lerp(R_, 1.42 + R_ * .96, up) + zb)
        B_.rotation_euler = (0, (x + 2.3) / max(.2, R_) * (1 - up) * (u < .46) + .08 * math.sin(4 * t) * up, 0)
        B_.scale = (R_,) * 3
        Y.E.scale = (2.4,) * 3 if u > .60 else (.0001,) * 3
        Y.put((.1, -.9 + 1.1 * seg(u, .84, .9)), .9, lt - 1.5, .5)
        xs, c = np.meshgrid(np.linspace(-2.6, x, 40), np.linspace(-1, 1, 6))
        A.put(TR, np.stack([xs, 2.85 + c * (.05 + .20 * np.clip((xs + 2.3) / 2.45, 0, 1)), np.full_like(xs, .012)], -1).reshape(-1, 3))
        sh = .02 * math.sin(30 * t) * up * (1 - dn)
        bu(T, t, lt, b, bx + sh, 2.95, lerp(.9, 0, up), z=zb, look=(lerp(.6, .0, up), .7 * up), wide=lerp(.7, 1.4, up), brow=lerp(-.4, 1.1, up), tilt=.10 * (1 - up) + 2 * sh, arms=(lerp(1.4, 2.95, up), lerp(1.4, 2.95, up)), blink=lt - 1.)
        for i, o in enumerate(PF):
            q = seg(u, .77, .95)
            a = 2 * PI * i / 14
            o.location = (bx + (.3 + .8 * q) * math.cos(a), 2.9 + (.3 + .5 * q) * math.sin(a), .08 + .22 * q) if 0 < q < 1 else (0, 0, -9)
            o.scale = (.20 * math.sin(PI * q) + .001,) * 3
        dolly(u, (.75, -.85, .95), (-.25, -1.15, 1.35), (-.35, 3.2, 1.05), (0, 3.2, 1.20), 24, (.06, -.05))
        return {}
    return anim


def s_file(S, T):
    """The ice as a joiner: he pushes a plane as long as a lorry, with stones frozen into its sole, over a striped floor of rock; long curls of stone roll up at the front, sparks spray; Ziad walks beside with a goggle on."""
    P.air("ice43", 1.05)
    _field(flat=4.5, seed=9)
    _bergs(10, 3)
    for i in range(9):
        hb(ROCK((3, 6, 0, 1, 5, 2, 4, 7, 3)[i]), None, (0, 1.4 + .50 * i, .03), (7, .25, .05), bevel=.01)
    PL = K.empty("pln", (0, 0, 0))
    hb(ICEM(0), PL, (0, 0, .30), (1.0, .42, .20), bevel=.05)
    hb(ICEM(1), PL, (0, 0, .52), (.98, .40, .03), bevel=.03)
    r = random.Random(4)
    for i in range(26):
        ball(ROCK(r.randrange(8)), PL, (r.uniform(-.9, .9), r.uniform(-.40, .40), .10), r.uniform(.03, .075))
    hb(K.pbr("s_stl", (.55, .56, .46), .15, metal=.9), PL, (.25, 0, .55), (.02, .30, .35), (0, -.65, 0), bevel=.005)
    ic = S0.Ice((0, 0, 0), .95)
    n, m = 90, 6
    CU = [K.mesh("crl", np.zeros((n * m, 3)), OK.grid(n, m), ROCK((3, 6, 0)[i]), None) for i in range(3)]
    for o in CU:
        o.modifiers.new("s", "SOLIDIFY").thickness = .012
    GV = [(hb(ROCK(7) if i % 2 else SCHIST(1), None, (0, 0, -9), (1, .012, .006), bevel=0), 2.55 + .10 * i) for i in range(9)]
    SP = [(ball(glow("s_spk", (1, .62, .20), 6.), None, (0, 0, -9), .010), r.random(), r.uniform(-.4, .4), r.uniform(.5, 1.4), r.uniform(.6, 1.6)) for _ in range(60)]
    z = S0.ziad()
    fl = _flakes(120, seed=8)
    keylight(1.3, (0, 3, 1.1))

    def anim(t, lt, u):
        fl(t, .9)
        st = lt * 1.15 + .12 * math.sin(2 * PI * 1.1 * lt) / 1.5
        x = -1.9 + 2.9 * u + .10 * math.sin(7 * lt)
        PL.location = (x, 2.95, .02 + .008 * math.sin(40 * t))
        push = math.sin(7 * lt)
        ic.put(t, (x - .95 - .06 * push, 3.0, .10), .75, look=(.5, -.3), wide=.5, brow=-.8, blink=lt - .9, tilt=.16 + .06 * push)
        for i, o in enumerate(CU):
            s, c = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, m))
            L_ = lerp(.3, 1., u) * 2.6
            a = 9 * s * lerp(.35, 1, u) - 3 * st
            R_ = .10 + .17 * (1 - s)
            a0 = 9 * s * lerp(.35, 1, u)
            px = x + 1.05 + R_ * np.sin(a0) + .04 * i
            pz = .12 + .22 + R_ * (1 - np.cos(a0)) - .22 * (1 - s) ** 3
            A.put(CU[i], np.stack([px, 2.72 + .24 * i + .10 * c, np.maximum(.09, pz)], -1).reshape(-1, 3))
        for o, y in GV:
            L2 = max(.01, (x - .9 + 6) / 2)
            o.location, o.scale = (-6 + L2, y, .083), (L2, .012, .006)
        for o, p, y, vx, vz in SP:
            f = (p + 2.2 * lt) % 1
            o.location = (x + 1. + vx * f, 2.95 + y, .10 + vz * f - 1.9 * f * f)
        z.location = (x + .35, 4.25, .08)
        zi(T, t, z, (.24, -.30, 1.05, .1, .1), (-.42, -.30, 1.15, -.3, .1), 1, yaw=-.35, pitch=.20, brows=.6, blink=lt - .8)
        dolly(u, (.75, -.65, .95), (.95, -.85, 1.35), (-.35, 3.2, .75), (.25, 3.2, .70), 23, (.06, -.06))
        return {}
    return anim


def s_nails(S, T):
    """Long scratches in the rock, as if from a hand as big as a hill; Burghi measures one with a folding rule, lies in it full length, dusts it with a brush for finger prints; then whips out handcuffs of ice."""
    P.air("ice43", 1.15)
    _field(flat=4.5, seed=11)
    _bergs(12, 13)
    n, m = 170, 90
    x, y = np.meshgrid(np.linspace(-3.6, 3.6, n), np.linspace(1.4, 6.6, m))
    z = .10 + .10 * (y - 1.4)
    for i in range(5):
        yc = 2.55 + .62 * i + .10 * x + .05 * np.sin(x + i)
        e = np.clip((x + 3.0 - .3 * i) / .6, 0, 1) * np.clip((3.1 - .25 * i - x) / 1.6, 0, 1)
        z = z - .30 * e * np.exp(-((y - yc) / .10) ** 2) + .035 * e * np.exp(-((np.abs(y - yc) - .20) / .06) ** 2)
    K.mesh("scr", np.stack([x, y, z], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("s_slb", (.30, .135, .055), .55, bump=.7, bscale=9, col2=(.44, .25, .10), cscale=2., coat=.3), None)
    hb(ROCK(0), None, (0, 1.44, -.02), (3.6, .04, .105), bevel=.01)
    ic = S0.Ice((0, 0, 0), .85)
    b, zd = S0.burghi(), S0.ziad()
    BR = K.empty("bru", (0, 0, 0))
    cyl(S0.WAL(1), BR, (0, 0, .13), .014, .20)
    K.prim("cone", "bru", S0.CREAM(), BR, loc=(0, 0, .0), rot=(PI, 0, 0), radius1=.022, radius2=.060, depth=.10, vertices=24)
    HC = K.empty("hcf", (0, 0, 0))
    for q in (-1, 1):
        ring(ICEM(0), HC, (q * .13, 0, 0), .10, .022, (PI / 2, 0, 0))
    for i in range(3):
        ring(ICEM(0), HC, (-.035 + .035 * i, 0, 0), .022, .008, (PI / 2 * (i % 2), 0, 0))
    PF = [ball(frost.PUFF(.22), None, (0, 0, -9), .1) for _ in range(8)]
    fl = _flakes(120, seed=2)
    keylight(1.35, (0, 3, 1.1))

    def anim(t, lt, u):
        fl(t, .4)
        k = ease(seg(u, .56, .68))
        bx = lerp(-.95, .30, ease(seg(u, .05, .5)))
        bu(T, t, lt, b, bx, 3.05, lerp(.25, .35, k), z=.24, look=(lerp(.1, .7, k), lerp(-.8, .1, k)), wide=lerp(.8, 1.1, k), brow=lerp(-.3, -.8, k), tilt=lerp(.24, .0, k), nod=.12 * (1 - k), arms=(1.0, lerp(1.0, 2.3, k)), blink=lt - 1.)
        BR.location = (bx + .42 + .05 * math.sin(16 * lt), 2.62, .34) if k < .3 else (0, 0, -9)
        BR.rotation_euler = (.25, .35 * math.sin(16 * lt), 0)
        for i, o in enumerate(PF):
            g = (i / 8 + 1.6 * lt) % 1
            o.location = (bx + .42 + .22 * math.sin(5 * i) * g, 2.6, .30 + .22 * g) if k < .3 else (0, 0, -9)
            o.scale = (.055 * math.sin(PI * g) + .001,) * 3
        HC.location = (bx + .50, 2.70, 1.42 + .02 * math.sin(9 * t)) if k > .25 else (0, 0, -9)
        HC.rotation_euler = (0, .25 * math.sin(7 * t), .2)
        ic.put(t, (1.62, 3.75, .30), -.40, look=(-.6, .1 - .3 * k), wide=lerp(.5, 1.2, k), brow=lerp(-.2, .9, k), blink=lt - .9, tilt=.03 * math.sin(20 * t) * k)
        zd.location = (-1.55, 3.45, .25)
        zi(T, t, zd, (.24, -.30, 1.05, .1, .1), (-.24, -.26, 1.0, -.1, .1), 1, yaw=.45, pitch=.10, brows=.5, blink=lt - .8)
        dolly(u, (-.95, -.30, 1.70), (.55, -.45, 1.45), (-.05, 3.3, .75), (.15, 3.3, .98), 24, (-.06, .05))
        return {}
    return anim


def s_east(S, T):
    """The curtain of a corner of the canyon: Ziad draws it aside: behind the great scratch are pages that hold ice within them: green and rust red, with little stones in the text; the Ice wants to push them behind his back."""
    P.air("riv43", 1.05)
    S0.flags((15, 10), 3.)
    strata([(-8, 5.6), (-2, 5.2), (3, 5.2), (8, 5.8)], 0, .9, 5, 61, .05, .1, mats=[SCHIST(0), SCHIST(2)], rough=.06)
    strata([(-8, 5.4), (-2, 5.0), (3, 5.0), (8, 5.6)], 2.3, 6.5, 12, 62, .10, 0, rough=.07)
    r = random.Random(5)
    z = .9
    gm = [K.pbr("s_ea%d" % i, c, .7, bump=.8, bscale=8, col2=tuple(1.4 * q for q in c), cscale=2.) for i, c in enumerate(((.075, .16, .085), (.36, .13, .040), (.20, .24, .12), (.42, .20, .06)))]
    for j in range(11):
        h = 1.4 / 11
        x0 = -.55 + .10 * j + r.uniform(-.06, .06)
        hb(gm[j % 4], None, ((x0 + 4.4) / 2, 5.05 + r.uniform(-.03, .03), z + h / 2), ((4.4 - x0) / 2, .55, h / 2), bevel=.015)
        for i in range(12):
            ball(ROCK(r.randrange(8)), None, (r.uniform(x0 + .1, 4.2), 4.50, z + h * r.uniform(.3, .7)), r.uniform(.015, .038))
        z += h
    hb(mat("s_voi", (.004, .006, .005), 1.), None, (-3.6, 5.9, 1.6), (3.6, .05, .75), bevel=0)
    CT = K.mesh("cur", np.zeros((90 * 14, 3)), OK.grid(90, 14), K.pbr("s_cur", (.30, .050, .024), .8, bump=.5, bscale=30), None)
    cyl(O.BRASS(), None, (.8, 4.05, 2.62), .025, 4.6, (0, PI / 2, 0))
    RG = [ring(O.BRASS(), None, (0, 0, -9), .045, .008, (0, PI / 2, 0)) for _ in range(12)]
    ic = S0.Ice((0, 0, 0), .85)
    zd = S0.ziad()
    L_ = K.light("AREA", (1.4, 3.4, 2.5), 80, (1, .78, .46), 1., (1.6, 5, 1.5))
    L_.visible_glossy = False
    keylight(1.2, (0, 3, 1.1))

    def anim(t, lt, u):
        k = ease(seg(u, .14, .44))
        x1 = lerp(3.0, .05, k)
        a, f = np.meshgrid(np.linspace(0, 1, 90), np.linspace(0, 1, 14))
        am = lerp(.05, .15, k)
        A.put(CT, np.stack([-1.0 + (x1 + 1.0) * a, 4.05 + am * np.sin(2 * PI * 11 * a) + .05 * f * np.sin(4 * a - 3 * t) * (1 + 2 * (0 < k < 1)), 2.60 - 2.45 * f], -1).reshape(-1, 3))
        for i, o in enumerate(RG):
            o.location = (-1.0 + (x1 + 1.0) * i / 11, 4.05, 2.62)
        zd.location = (lerp(1.7, -.55, k), 3.35, 0)
        zi(T, t, zd, (.40, -.10, 1.35, .3, .3), (-.24, -.28, 1.05, -.1, .1), 1, yaw=.35, brows=.8, blink=lt - .8)
        s = ease(seg(u, .50, .66))
        ic.put(t, (lerp(3.9, 1.65, s), 3.45 + .05 * math.sin(9 * lt) * (s < 1), .05 * abs(math.sin(9 * lt)) * (s < 1)), lerp(-.8, -.15, s), look=(.8 * math.sin(3 * t), .1), wide=1.1, brow=.9, blink=lt - .9, tilt=.04 * math.sin(6 * t))
        dolly(u, (-1.35, -.35, 1.35), (.65, -.45, 1.60), (.15, 4., 1.20), (.45, 4.2, 1.35), 24, (-.06, .05))
        return {}
    return anim


def s_fingers(S, T):
    """The Ice tries to pick up a sheet with fingers that are icicles: they clink, stick together, one snaps off; the sheet sails away; Burghi blows warm air on them with a tiny fan heater; they get shorter and shorter."""
    P.air("ice43", 1.1)
    _field(flat=2.8, seed=13)
    _bergs(12, 21)
    ic = S0.Ice((0, 0, 0), 1.0)
    AR = []
    im = ICEM(0)
    for q in (-1, 1):
        o = K.tube("iar", [(0, 0, 0)] * 4, .085, im, None, [1.2, 1., .9, .8])
        FG = [K.prim("cone", "ifg", im, None, radius1=.034, radius2=.004, depth=.30, vertices=9) for _ in range(4)]
        AR.append((q, o, FG))
    PG = K.mesh("pag", np.zeros((14 * 8, 3)), OK.grid(14, 8), S0.CREAM(), None)
    PG.modifiers.new("s", "SOLIDIFY").thickness = .006
    b = S0.burghi()
    HT = K.empty("htr", (0, 0, 0))
    hb(S0.TOM(), HT, (0, 0, 0), (.11, .13, .10), bevel=.03)
    for i in range(5):
        hb(glow("s_htr", (1, .36, .06), 3.), HT, (-.112, 0, -.065 + .032 * i), (.004, .10, .006), bevel=0)
    PF = [ball(frost.PUFF(.12), None, (0, 0, -9), .1) for _ in range(12)]
    dr = K.pbr("s_drp", (.55, .75, .60), .05, coat=1.)
    DR = [(ball(dr, None, (0, 0, -9), (.014, .014, .022)), i / 14, i % 4) for i in range(14)]
    fl = _flakes(120, seed=6)
    keylight(1.3, (0, 2.8, 1.1))

    def anim(t, lt, u):
        fl(t, .4)
        X, Y0 = -.45, 3.0
        sb = u < .50
        ic.put(t, (X, Y0, 0), .15, look=(.2 if sb else .7, -.5 if sb else -.1), wide=.8 if sb else 1.2, brow=-.3 if sb else .9, blink=lt - .9, tilt=.03 * math.sin(3 * t))
        ml = lerp(1., .28, seg(u, .62, .98))
        cl = .5 + .5 * math.sin(9 * lt)
        for q, o, FG in AR:
            sh = Vector((X + q * .36, Y0 - .02, .92))
            hd = Vector((X + q * lerp(.24 + .08 * cl, .22, not sb), Y0 - .62, lerp(.78, 1.02, not sb) + .03 * math.sin(6 * t + q)))
            if q > 0 and not sb:
                hd = Vector((X + .62, Y0 - .55, 1.02))
            m = (sh + hd) / 2 + Vector((q * .14, 0, -.10))
            A.pts(o, [tuple(sh), tuple(sh.lerp(m, .7)), tuple(m.lerp(hd, .4)), tuple(hd)])
            for i, f in enumerate(FG):
                a = -.55 + .37 * i
                d = Vector((-q * .35 + .55 * a * (.6 + .4 * cl if sb else 1), -.85, -.10 if not sb else -.35)).normalized()
                ln = .30 * (ml if q > 0 else 1)
                f.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
                f.scale = (1, 1, ln / .30)
                f.location = hd + d * (ln / 2 + .04)
                if q < 0 and i == 1 and u > .30:                                          # this one snaps off
                    g = seg(u, .30, .40)
                    f.location = hd + d * .19 + Vector((-.10 * g, -.15 * g, -max(0, (hd.z - .05)) * g * g))
                    f.rotation_euler.x += 4 * g
        g = seg(u, .34, .62)
        a, c = np.meshgrid(np.linspace(-.5, .5, 14), np.linspace(-.5, .5, 8))
        px, py, pz = X - 1.6 * g, Y0 - .85 - .3 * g, .72 + .9 * math.sin(PI * g * .8) * g + .015 * math.sin(20 * t)
        th = 1.2 * math.sin(5 * g)
        w = .04 * np.sin(6 * a + 8 * t) * (1 + 2 * g)
        A.put(PG, np.stack([px + .44 * a * math.cos(th), py + .30 * c, pz + .44 * a * math.sin(th) + w], -1).reshape(-1, 3))
        k = ease(seg(u, .48, .60))
        bu(T, t, lt, b, lerp(2.4, 1.02, k), 2.85, -.45, look=(-.6, 0), wide=1., brow=.7, tilt=.06 * math.sin(4 * t), arms=(1.45, .8), blink=lt - 1.)
        HT.location = (lerp(2.4, 1.02, k) - .42, 2.42, .98)
        HT.rotation_euler = (0, .05 * math.sin(7 * t), .2)
        for i, o in enumerate(PF):
            q = (i / 12 + 1.4 * lt) % 1
            o.location = (.52 - .40 * q, 2.42 + .05 * math.sin(4 * i), 1.0 + .10 * q + .04 * math.sin(9 * q + i)) if u > .58 else (0, 0, -9)
            o.scale = (.03 + .05 * q,) * 3
        for o, p, i in DR:
            q = (p + 1.4 * lt) % 1
            o.location = (X + .55 + .06 * i, 2.25, 1.0 - .98 * q * q) if u > .64 else (0, 0, -9)
        dolly(u, (-1.1, -.55, 1.35), (.55, -.65, 1.25), (-.1, 3., .92), (.15, 3., .95), 26, (-.05, .05))
        return {}
    return anim


def s_share(S, T):
    """The missing pages as a cake of stone on a plate of ice: Ziad cuts a slice and pushes it to the Ice; the rest of the cake stays, big and dark; behind it, on the snow, stand the shadows of others, and one of them has a flat head."""
    P.air("ice43", .8)
    _field(flat=3.4, seed=15)
    _bergs(8, 25)
    hb(ICEM(0), None, (.1, 2.75, .34), (1.05, .55, .34), bevel=.05)
    cyl(K.pbr("s_plt", (.62, .56, .40), .15, coat=1.), None, (.1, 2.75, .70), .62, .03, n=70)
    MS = [ROCK((3, 1, 0, 5, 2)[j]) for j in range(5)]

    def wedge(a0, a1, par):
        for j in range(5):
            z0, z1 = .075 * j, .075 * j + .072
            n = max(3, int(abs(a1 - a0) / .06))
            A_ = np.linspace(a0, a1, n)
            q = .50 - .008 * (j % 2)
            v = [(0, 0, z0), (0, 0, z1)] + [(q * math.cos(a), q * math.sin(a), zz) for a in A_ for zz in (z0, z1)]
            F = [(2 + 2 * i, 4 + 2 * i, 5 + 2 * i, 3 + 2 * i) for i in range(n - 1)] + [(1, 3 + 2 * i, 5 + 2 * i) for i in range(n - 1)] + [(0, 4 + 2 * i, 2 + 2 * i) for i in range(n - 1)] + [(0, 2, 3, 1), (0, 1, 2 * n + 1, 2 * n)]
            K.mesh("wdg", v, F, MS[j], par, smooth=False)
    CK, SL = K.empty("cke", (.1, 2.75, .72)), K.empty("slc", (.1, 2.75, .72))
    a0 = -PI / 2 + .1
    wedge(a0 + .85, a0 + 2 * PI, CK)
    wedge(a0, a0 + .85, SL)
    KN = K.empty("knf", (0, 0, 0))
    hb(K.pbr("s_stl", (.55, .56, .46), .15, metal=.9), KN, (.22, 0, 0), (.24, .006, .035), bevel=.003)
    cyl(S0.WAL(0), KN, (-.10, 0, 0), .020, .18, (0, PI / 2, 0))
    ic = S0.Ice((0, 0, 0), .95)
    z = S0.ziad()
    # shadows that stand on a drift of snow behind them
    sm = mat("s_shd", (.055, .085, .070), 1.)
    SH = []
    for i, kind in enumerate(("cliff", "drop", "stream")):
        E = K.empty("shd", (-.9 + 1.55 * i, 7.0, 0))
        if kind == "cliff":
            hb(sm, E, (0, 0, 1.45), (.72, .02, 1.45), bevel=.10)
            for j in range(5):
                ball(sm, E, (-.55 + .27 * j, 0, 2.92), (.16, .02, .10))
        elif kind == "drop":
            K.mesh("shd", [(q * .80 * math.sin(PI * f) ** .7 * (1.25 - .75 * f), 0, 2.4 * f) for f in np.linspace(0, 1, 30) for q in (-1, 1)], OK.grid(2, 30), sm, E)
            hb(sm, E, (0, 0, 2.35), (.30, .02, .12), bevel=.05)
        else:
            K.tube("shd", [(.7, 0, .1), (.3, 0, .3), (-.2, 0, .8), (.1, 0, 1.5), (.0, 0, 2.1), (-.15, 0, 2.5)], .24, sm, E, [.4, .8, 1., 1., 1.1, 1.2])
        SH.append((E, i))
    hb(ICEM(1), None, (.6, 7.25, 1.9), (4.2, .10, 2.0), bevel=.10)
    LS = K.light("AREA", (.6, 4.6, 3.6), 160, (1, .82, .55), 1.6, (.6, 7.2, 1.5))
    LS.visible_glossy = False
    keylight(1.2, (0, 2.8, 1.1))

    def anim(t, lt, u):
        c = seg(u, .06, .22)
        s = ease(seg(u, .28, .46))
        am = a0 + .425
        SL.location = (.1 + (.12 * math.cos(am) + .72) * s, 2.75 + .22 * math.sin(am) * s, .72 + .08 * math.sin(PI * s))
        SL.rotation_euler = (0, 0, .5 * s)
        KN.location = (.02, 2.42, lerp(1.45, .95, c) + .02 * math.sin(20 * lt) * (0 < c < 1)) if u < .30 else (-.55, 2.35, 1.12)
        KN.rotation_euler = (0, .35 * (1 - c), lerp(-.6, -.9, c))
        z.location = (-.98, 3.05, 0)
        zi(T, t, z, (.56, -.42, 1.10, .3, .2), (-.24, -.28, 1.05, -.1, .1), 1, yaw=.45, pitch=.10, brows=.6, blink=lt - .8)
        ic.put(t, (1.85, 3.25, 0), -.40, look=(-.4, -.7 + .9 * seg(u, .6, .68)), wide=.9, brow=.4, blink=lt - .9, tilt=.03 * math.sin(3 * t))
        for E, i in SH:
            k = ease(seg(u, .52 + .10 * i, .66 + .10 * i))
            E.scale = (1, 1, max(.001, k))
            E.rotation_euler = (0, .04 * math.sin(1.7 * t + i), 0)
        dolly(u, (.55, -.35, 1.60), (-.10, -.95, 1.45), (.15, 3.2, 1.0), (.2, 4., 1.20), 25, (.06, -.05))
        return {}
    return anim


def s_coat(S, T):
    """Ziad throws him a fur coat that is three sizes too big; Burghi disappears in it; two eyes and a lamp shine in the collar; he rolls off, the coat behind him like a train; the ice under him begins to crack along a straight line."""
    P.air("ice43", 1.15)
    _field(flat=3.2, seed=17)
    _bergs(14, 31)
    b, z = S0.burghi(), S0.ziad()
    n, m = 60, 26
    fu = K.pbr("s_fur", (.22, .115, .050), .95, bump=1.2, bscale=34, col2=(.33, .19, .085), cscale=6.)
    CO_ = K.mesh("coa", np.zeros((n * m, 3)), OK.grid(n, m), fu, None)
    CO_.modifiers.new("s", "SOLIDIFY").thickness = .035
    r = random.Random(3)
    FB = [(ball(K.pbr("s_fu2", (.62, .54, .38), .95, bump=1.2, bscale=30), None, (0, 0, -9), r.uniform(.075, .11)), 2 * PI * i / 22) for i in range(22)]
    SV = [(K.tube("slv", [(0, 0, 0)] * 4, .115, fu, None, [1.2, 1.1, 1.05, 1.1]), q) for q in (-1, 1)]
    CK = K.tube("crk", [(0, 0, 0)] * 40, .020, mat("s_voi", (.004, .006, .005), 1.), None)
    CG = K.tube("crg", [(0, 0, 0)] * 40, .009, glow("s_lin2", (1, .52, .14), 3.), None)
    fl = _flakes(150, seed=9)
    keylight(1.35, (0, 3, 1.1))

    def anim(t, lt, u):
        fl(t, .5)
        d = ease(seg(u, .16, .32))
        mv = ease(seg(u, .60, .98))
        bx, by = .55 + 1.0 * mv, 2.75 + 1.6 * mv
        yw = lerp(-.25, .55, mv)
        bu(T, t, lt, b, bx, by, yw, look=(-.4 + .5 * mv, .1), wide=1.2, brow=.9, tilt=.05 * math.sin(5 * t), arms=(.9, .9), blink=lt - 1.)
        a, f = np.meshgrid(np.linspace(.30, 2 * PI - .30, n), np.linspace(0, 1, m))
        zt = lerp(2.5 + .4 * (1 - d), 1.10, d)
        cx, cy = lerp(-.6, bx, ease(seg(u, .04, .30))), lerp(3.1, by, ease(seg(u, .04, .30)))
        R_ = .235 + .30 * f + .02 * np.sin(9 * a) * f
        back = np.clip(-np.cos(a), 0, 1) * 0 + np.clip(np.cos(a - PI), 0, 1)
        tr = 1.05 * mv * back * f ** 3
        x, y = R_ * np.sin(a), -R_ * np.cos(a) + tr
        zz = np.maximum(.03, zt - lerp(.70, 1.12, d) * f + .02 * np.sin(5 * a + 6 * t) * (1 - d))
        c, s = math.cos(yw), math.sin(yw)
        A.put(CO_, np.stack([cx + c * x - s * y, cy + s * x + c * y, zz], -1).reshape(-1, 3))
        for o, q in FB:
            xx, yy = .255 * math.sin(q), -.255 * math.cos(q)
            o.location = (cx + c * xx - s * yy, cy + s * xx + c * yy, zt + .02)
        for o, q in SV:
            p0 = Vector((q * .27, -.05, zt - .22))
            sw = .06 * math.sin(6 * t + q)
            P_ = [p0, p0 + Vector((q * .16, -.05, -.10)), p0 + Vector((q * .22, -.12, -.34 + sw)), p0 + Vector((q * .20, -.18, -.62 + sw))]
            A.pts(o, [(cx + c * p.x - s * p.y, cy + s * p.x + c * p.y, max(.10, p.z)) for p in P_])
        th = seg(u, .02, .14)
        z.location = (-.98, 3.05, 0)
        zi(T, t, z, (lerp(.30, .52, th), -.30, lerp(1.2, 1.55, th) - .4 * seg(u, .3, .4), .4, .4), (lerp(-.10, .15, th), -.36, lerp(1.2, 1.50, th) - .4 * seg(u, .3, .4), .1, .4), 1, yaw=.45, brows=.7, blink=lt - .8)
        k = seg(u, .62, 1.)
        L_ = [(lerp(-2.6, 2.9, k * i / 39), 2.15 + .06 * math.sin(5 * i) + .05 * math.sin(2.3 * i), .010) for i in range(40)]
        A.pts(CK, L_ if k > 0 else [(0, 0, -9)] * 40)
        A.pts(CG, [(x_, y_, .024) for x_, y_, _ in L_] if k > 0 else [(0, 0, -9)] * 40)
        dolly(u, (-1.1, -.65, 1.30), (.55, -.95, 1.65), (-.1, 3.1, 1.0), (.25, 3.2, .85), 25, (-.06, .05))
        return {}
    return anim
