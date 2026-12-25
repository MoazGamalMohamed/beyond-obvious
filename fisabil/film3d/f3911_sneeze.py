"""FILM 39, scene 11: the earth sneezes.

Lines: 0 B the ground shivers! it is going to sneeze! | 1 Z the water filled the mine... so where does the air go? | 2 B to... to... up! | 3 Z a fountain of air and water... higher than a hundred metres! | 4 B my hat! I want my hat! | 5 Z and after about three hours... stillness. | 6 B where did the lake go? | 7 Z no lake! boats sitting in the mud... and fishermen without water! | 8 B and I hold the evidence! where do I hide this plug?!"""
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
SOURCES = [(3, 3, "Wikipedia"), (5, 5, "MSHA"), (7, 7, "Damn Interesting")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_nose)), dict(t0=w(1) - .3, f=live(s_ant)), dict(t0=w(2) - .3, f=live(s_up)), dict(t0=w(3) - .3, f=live(s_geyser)),
            dict(t0=w(4) - .3, f=live(s_hat)), dict(t0=w(5) - .3, f=live(s_still)), dict(t0=w(6) - .3, f=live(s_gone)), dict(t0=w(7) - .3, f=live(s_mud)),
            dict(t0=w(8) - .3, f=live(s_hide))]


class Jet:
    """A standing jet of water and air: a rough column that boils upwards, a crown that falls back. set(t, height, k)."""

    def __init__(self, r=.5, n=44, m=80, seed=1, drops=420, s=1.):
        self.r, self.n, self.m, self.s = r, n, m, s
        self.o = K.mesh("jet", [(0, 0, 0)] * (n * m), [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], mat("g_jet", (.62, .66, .42), .35, coat=.8), None)
        self.q = np.random.default_rng(seed).random((drops, 6))
        self.D = W.Dots(drops, (.80, .84, .58), .3, "g_jd%d" % seed)
        self.a, self.w = np.meshgrid(2 * PI * np.arange(n) / n, np.linspace(0, 1, m))

    def set(self, t, at, h, k=1.):
        a, w, r = self.a, self.w, self.r
        z = h * w
        q = r * (.72 + .5 * w ** 1.5 + .9 * np.maximum(0, w - .86) * 4) * np.sqrt(np.maximum(0, 1 - np.maximum(0, w - .93) ** 2 / .0049))
        u = z / r
        q = q * (1 + .16 * np.sin(3 * a + 1.3 * u - 13 * t) + .11 * np.sin(7 * a - 2.1 * u + 17 * t) + .08 * np.sin(11 * a + 3.7 * u - 23 * t)) * k + 1e-4
        A.put(self.o, np.stack([at[0] + q * np.cos(a) + .10 * r * np.sin(.9 * u - 5 * t), at[1] + q * np.sin(a), at[2] + z], -1).reshape(-1, 3))
        g = self.q
        v = (g[:, 0] + t * (.55 + .3 * g[:, 1])) % 1
        rr = r * (.6 + (1.2 + 3.6 * g[:, 2]) * v)
        zz = at[2] + h * (.80 + .22 * g[:, 3]) + h * (.32 * v - .95 * v * v) * (.5 + g[:, 3])
        an = 2 * PI * g[:, 4]
        self.D.set(np.column_stack([at[0] + rr * np.cos(an), at[1] + rr * np.sin(an), np.maximum(at[2] - .1, zz)]), .085 * self.s * (.25 + g[:, 5]) * (1 - .5 * v) * k)


def dirt(w=26, d=26, y=11, amp=.12, seed=2, dark=False, n=150):
    m = mat("g_mdf", (.235, .150, .062), .42, coat=.5, bump=.8, bscale=5, col2=(.145, .095, .040), cscale=1.4)
    K.terrain("mdf", m, (w, d), n, lambda x, y: amp * K.fbm(x * .8, y * .8, seed, 5) + .05 * math.sin(3.1 * x + 1.6 * math.sin(1.1 * y)), None).location = (0, y, 0)


def s_nose(S, T):
    """A hill at the shore is a face asleep: two caves are its nostrils, bushes the brows, a grass lip; the nostrils widen, the brows climb... Ah... ah...; Burghi on the bridge of the nose holds a handkerchief as big as a bedsheet."""
    Q.lawn("hol39", 1.05, y=16., house=False)
    L.key(1.1, (0, 3., 1.))
    g = mat("g_bnk", (.150, .165, .050), .95, bump=.7, bscale=8, col2=(.27, .20, .080), cscale=1.2)
    sk = mat("g_nse", (.40, .235, .085), .9, bump=.8, bscale=6, col2=(.26, .17, .060), cscale=1.4)
    E = K.empty("nse", (0, 5.0, 0))
    n, m = 90, 70
    X, Z_ = np.meshgrid(np.linspace(-2.6, 2.6, n), np.linspace(0, 1, m))
    o = K.mesh("nse", [(0, 0, 0)] * (n * m), OK.grid(n, m), sk, E)
    N0 = np.array([[K.fbm(x * 1.4, z * 4, 5, 4) for x in X[0]] for z in Z_[:, 0]])
    ink = mat("g_hol", (.030, .018, .010), .95)
    NS = [ball(ink, E, (0, 0, 0), (.30, .2, .22)) for _ in range(2)]
    BR = [[ball(mat("g_bsh%d" % (i % 2), ((.070, .130, .030), (.11, .17, .040))[i % 2], .9, bump=1., bscale=16), E, (0, 0, 0), (.24, .20, .17)) for i in range(7)] for _ in range(2)]
    import sea5 as Z5
    EY = [Z5.eyes(E, .20, .62, -.72, 1.42)]
    b = Q.burghi()
    hk = K.mesh("hkc", [(0, 0, 0)] * (40 * 30), OK.grid(40, 30), mat("g_hkc", (.86, .74, .46), .9, bump=.4, bscale=70), None)
    U_, V__ = np.meshgrid(np.linspace(0, 1, 40), np.linspace(0, 1, 30))
    fl = R.puff(14, 6, (.62, .54, .36))

    def anim(t, lt, u):
        k = ease(seg(u, .15, .95))
        sh = .012 * math.sin(41 * t) * (.3 + k)
        h = 1.75 + .28 * k
        b1 = np.exp(-(X / .62) ** 2)
        y = -.55 * np.exp(-(X / 1.9) ** 2) * (1 - Z_ ** 3) - (.55 + .10 * k) * b1 * np.sin(PI * np.clip(Z_ * 1.15, 0, 1)) ** .8 * (1.25 - Z_)
        z = h * Z_ * np.exp(-(X / 2.0) ** 4) + .12 * N0
        y = y + 1.3 * Z_ ** 5 + .10 * N0
        A.put(o, np.stack([X + sh, y, z], -1).reshape(-1, 3))
        for i, q_ in enumerate(NS):
            s = 1 if i else -1
            q_.location = (s * (.24 + .06 * k) + sh, -1.05 - .10 * k, .36 + .06 * k)
            q_.scale = (.135 * (1 + .75 * k), .13, .11 * (1 + .75 * k))
        for i, r_ in enumerate(BR):
            s = 1 if i else -1
            for j, q_ in enumerate(r_):
                q_.location = (s * (.30 + .13 * j) + sh, -.70 - .02 * j, 1.80 + .32 * k + (.12 * j - .035 * j * j) - .10 * k * j * .3)
        for i, e in enumerate(EY):
            Z5.look(e, 0, -.2, .20, 9., .15)
        bu(T, t, lt, b, 0, 4.7, .0 + .25 * math.sin(2 * t), z=h - .06 + sh, wide=.7 + .3 * k, look=(0, -.6), brow=-1., nod=.22, arms=(1.75, 1.75), shake=1.2 * k + .3, blink=lt - 1.3)
        c = Vector((0, 4.05, h + .02))
        A.put(hk, np.stack([c.x + 1.5 * (U_ - .5), c.y + .10 * np.sin(9 * U_ + 3 * t) * V__ - .12 * V__, c.z + .34 - .46 * V__ + .05 * np.sin(11 * U_ - 4 * t) * V__], -1).reshape(-1, 3))
        fl((0, 3.4, .2), (lt * .5) % 1, .9 * k + .01)
        dolly(u, (1.7, -2.4, .8), (-.45, -1.0, .75), (0, 4.4, 1.30), (0, 4.4, 1.22), 24, (.05, -.05))
        return {}
    return anim


def s_ant(S, T):
    """The mine in section, like an ant farm behind glass: brown water rises from street to street; the air before it are fat bubbles with frightened eyes, they crowd in the last corner under the shaft and push."""
    Q.lawn("hol39", 1.0)
    key(1.15, (0, 2.7, 1.0))
    E = K.empty("fam", (0, 2.9, 1.10))
    slt = Q.SALT(0)
    W_, H_ = 1.55, .92
    box(mat("g_bck", (.20, .115, .045), .9, bump=.8, bscale=9), E, (0, .22, 0), (2 * W_, .10, 2 * H_), bevel=0)
    wd = O.WOOD(1)
    for sx in (-1, 1):
        box(wd, E, (sx * (W_ + .05), .05, 0), (.12, .46, 2 * H_ + .22), bevel=.02)
        box(wd, E, (0, .05, sx * (H_ + .05)), (2 * W_ + .22, .46, .12), bevel=.02) if sx < 0 else None
    for sx in (-1, 1):
        box(wd, E, (sx * (.30 + W_) / 2 + sx * .07, .05, H_ + .05), (W_ - .30, .46, .12), bevel=.02)
    LV = (-.62, -.12, .38)
    for z in (-.37, .13, .66):
        for sx in (-1, 1):
            R.rock((sx * (.86), .02, z), (.70, .20, .105), int(9 + 10 * z + sx), (.62, .42, .17), (.44, .28, .10), E)
    for i in range(9):
        z = LV[i % 3]
        R.rock((-1.2 + .30 * i + .1 * (i % 2), .10, z), (.085, .10, .25), i + 40, (.70, .50, .21), (.50, .33, .12), E)
    wa = K.mesh("wtr", [(0, 0, 0)] * 240, OK.grid(120, 2), K.pbr("g_wtr", (.10, .22, .11), .08, coat=1., alpha=.80), E)
    X = np.linspace(-W_, W_, 120)
    import sea5 as Z5
    AB = []
    q = random.Random(4)
    for i in range(15):
        e = K.empty("abb", (0, 0, 0), E)
        r = .085 + .055 * q.random()
        ball(K.pbr("g_abb", (.86, .74, .42), .06, coat=1., alpha=.34), e, (0, 0, 0), r)
        AB.append((e, r, Z5.eyes(e, r * .33, r * .36, -r * .78, .01), q.random(), q.random()))
    z = Q.ziad((-2.35, 2.75, 0), .5)

    def anim(t, lt, u):
        zz = lerp(-.80, .52, ease(seg(u, 0, .92)))
        top = zz + .018 * np.sin(9 * X + 5 * t) + .012 * np.sin(17 * X - 7 * t)
        A.put(wa, np.concatenate([np.stack([X, 0 * X - .17, top], -1), np.stack([X, 0 * X - .17, 0 * X - H_], -1)]))
        for i, (e, r, ey, a, c) in enumerate(AB):
            lv = LV[i % 3]
            f = ease(seg(zz, lv - .28 + .1 * a, lv + .16))
            x = lerp(-1.3 + 2.6 * a, .16 * math.sin(2.4 * i), f)
            y = lerp(lv - .06 + .10 * c, .62 + .16 * (i % 4) * .8, f)
            e.location = (x + .015 * math.sin(6 * t + i), -.10 - .02 * (i % 3), y + .015 * math.sin(7 * t + 2 * i))
            e.scale = (1 + .08 * math.sin(9 * t + i), 1, 1 - .08 * math.sin(9 * t + i))
            Z5.look(ey, .2 * math.sin(3 * t + i), -.7 + .1 * math.sin(2 * t), r * .33, (t + i * .4) % 2.6, 1.)
        zi(T, t, z, (.56, -.42, 1.10 + .45 * seg(u, .4, .8), .8, .2), (-.30, -.19, .98, 1.05, .35), ease(seg(lt, .1, .5)), yaw=.45, pitch=-.05, brows=.7, blink=lt - 2.1)
        dolly(u, (.9, -1.4, 1.2), (-.6, -.75, 1.42), (-.30, 2.9, 1.05), (-.28, 2.9, 1.28), 23, (-.04, .04))
        return {}
    return anim


def s_up(S, T):
    """Straight down over the hole: Burghi leans over the edge with a paper cup on his ear; ah... ah...; the hole glows, grows; he looks up at us: UP; and the column shoots past into the lens."""
    P.air("hol39", 1.05)
    L.key(1.2, (0, 2.5, 1.6))
    n, m = 110, 60
    v = []
    for j in range(m):
        f = j / (m - 1)
        for i in range(n):
            a = 2 * PI * i / n
            r = .62 + 6.4 * f ** 1.5
            rr = r * (1 + .10 * K.fbm(math.cos(a) * 1.6, math.sin(a) * 1.6, 3, 4) * (1 - f))
            zz = -.9 * math.exp(-(r - .62) * 3.2) + .10 * K.fbm(rr * math.cos(a) * 1.2, rr * math.sin(a) * 1.2, 4, 5)
            v.append((rr * math.cos(a), 3 + rr * math.sin(a), zz))
    K.mesh("hol", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], mat("g_mdf", (.235, .150, .062), .42, coat=.5, bump=.8, bscale=5, col2=(.145, .095, .040), cscale=1.4), None)
    cyl(mat("g_hol", (.030, .018, .010), .95), None, (0, 3, -1.6), 1.2, .02, n=60)
    gl = [ball(glow("g_gho", (1, .60, .18), 1.1), None, (0, 3, -1.5), (.001, .001, .001))]
    for i in range(8):
        a = .5 + i * .8
        c = K.tube("crk", [(0, 3, 0)] * 3, .001, mat("g_hol", (.030, .018, .010), .95), None)
        pts = [((.75 + .35 * j) * math.cos(a + .10 * math.sin(2.3 * j + i)), 3 + (.75 + .35 * j) * math.sin(a + .10 * math.sin(2.3 * j + i)), .045) for j in range(7)]
        K.tube("crk", pts, .035, mat("g_hol", (.030, .018, .010), .95), None, [1, .9, .8, .7, .5, .3, .1])
    b = Q.burghi()
    J = Jet(.62, seed=3, drops=260)
    bt = R.puff(26, 5, (.70, .62, .40))

    def anim(t, lt, u):
        k = seg(u, 0, .62)
        gl[0].scale = (.9 * k + .01, .9 * k + .01, .05)
        go = seg(u, .74, .98)
        kick = seg(u, .74, .80)
        bu(T, t, lt, b, -1.15 - 1.4 * kick, 2.55 - .5 * kick, .75, z=.02 + 1.0 * math.sin(PI * seg(u, .74, 1.)), wide=.6 + .4 * k, look=(0, lerp(-.6, .9, seg(u, .55, .65))), brow=-.8, nod=lerp(.25, -.55, ease(seg(u, .52, .66))), tilt=.05 * math.sin(30 * t) * k, arms=(1.0 + 1.6 * seg(u, .55, .68), 1.0 + 1.6 * seg(u, .55, .68)), shake=.8 * k, blink=lt - .6)
        J.set(t, (0, 3, -1.2), .02 + 7.6 * go, .001 + 1.0 * min(1, go * 6))
        bt((0, 3, .1), min(1, go * 1.2), 1.4)
        kk = ease(u)
        cam((lerp(-.9, -.35, kk), lerp(-.2, .5, kk), lerp(4.6, 3.9, kk) + .03 * math.sin(37 * t) * k), (lerp(-.4, -.45, kk), 2.85, .1), 21, roll=lerp(.12, -.10, u))
        return {}
    return anim


def s_geyser(S, T):
    """The whole landscape: out of the middle of the empty lake stands a jet taller than anything; beside it, on a ruler of clouds, a tower of 30 floors, only a dwarf; on the shore, small, Ziad under his umbrella and Burghi without one."""
    Q.shore("hol39", 1.15, y=15., house=True)
    dirt(40, 24, 9, .16)
    J = Jet(.62, n=60, m=130, seed=5, drops=700, s=1.3)
    H_ = K.empty("bld", (2.35, 11.6, 0))
    w1, cr, gl = mat("g_hs0", (.62, .24, .060), .75, bump=.2, bscale=30), mat("g_cre", (.86, .78, .58), .7), glow("g_win", (1, .64, .22), 1.2)
    q = random.Random(5)
    for i in range(28):
        box(w1, H_, (0, 0, .10 + .20 * i), (1.1, .9, .19), bevel=0)
        box(cr, H_, (0, 0, .20 * (i + 1)), (1.14, .94, .018), bevel=0)
        for j in range(5):
            box(gl if q.random() < .6 else mat("g_wdk", (.05, .09, .05), .2, coat=.8), H_, (-.42 + .21 * j, -.455, .10 + .20 * i), (.12, .012, .11), bevel=0)
    z, b = Q.ziad((-1.55, 5.4, 0), .3), Q.burghi()
    P_ = K.empty("umb", (0, 0, 0))
    n, m = 60, 14
    v, f = [], []
    for j in range(m):
        for i in range(n):
            a, r = 2 * PI * i / n, .72 * j / (m - 1)
            v.append((r * math.cos(a), r * math.sin(a), .30 * (1 - (r / .72) ** 2) - .045 * abs(math.sin(4 * a)) * (j / (m - 1)) ** 2))
    A_ = K.mesh("umb", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], mat("g_umb", (.78, .34, .030), .6), P_)
    A_.modifiers.new("s", "SOLIDIFY").thickness = .01
    cyl(O.WOOD(0), P_, (0, 0, -.25), .014, 1.1, n=20)
    rn = W.Dots(260, (.74, .82, .56), .3, "g_rn")
    r = np.random.default_rng(8).random((260, 4))

    def anim(t, lt, u):
        h = 7.6 * ease(seg(lt, 0, 1.0)) + .25 * math.sin(5 * t)
        J.set(t, (.15, 12.0, .0), h, 1)
        zi(T, t, z, (.20, -.30, 1.32, .4, .3), (-.42, -.30, 1.45, 1.0, .2), ease(seg(lt, .1, .4)), yaw=.35, pitch=-.32, brows=.9, blink=lt - 1.9)
        P_.location = (-1.32, 5.1, 1.98)
        P_.rotation_euler = (.12 * math.sin(3 * t), .10 + .05 * math.sin(4 * t), .3 * t)
        bu(T, t, lt, b, -.55, 5.3, .15, z=.02, wide=1., look=(.2, .9), brow=-.6, nod=-.38, arms=(2.5, 2.5), shake=.3, blink=lt - 1.)
        v = (r[:, 0] + 1.3 * t) % 1
        rn.set(np.column_stack([-4 + 7.5 * r[:, 1], 4.2 + 4 * r[:, 2], 4.4 * (1 - v)]), .020 * (.4 + r[:, 3]) * seg(lt, .7, 1.2))
        k = ease(seg(u, .05, .9))
        cam((lerp(-1.6, .9, k), lerp(-1.0, -5.2, k), lerp(1.0, 1.25, k)), (lerp(-.7, .4, k), 9, lerp(1.6, 3.55, k)), lerp(26, 24, k), roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_hat(S, T):
    """High in the air on top of the jet: the bucket hat dances on the crown like a ball on a seal's nose; Burghi, thrown up after it, grabs... it hops away; grabs again; a surprised heron flies past with a frog umbrella... no, wearing it."""
    P.air("hol39", 1.15)
    L.key(1.2, (0, 3.2, 1.6))
    J = Jet(.85, n=60, m=70, seed=6, drops=420, s=.8)
    b = Q.burghi(True, "none")
    m = mat("g_bkt", (.215, .225, .075), .9, bump=.6, bscale=55)
    HT = K.empty("hhh", (0, 0, 0))
    V.lathe("hbk", [(0, .26), (.13, .26), (.17, .23), (.215, .04), (.225, .02), (.36, -.06), (.355, -.075), (.21, 0), (.16, .22), (0, .245)], m, HT, n=80)
    CL = []
    for i in range(7):
        e = K.empty("cld", (-7 + 2.4 * i, 13 + 2 * (i % 3), -1.2 + 1.5 * (i % 2)))
        for j in range(6):
            ball(mat("g_cld", (.84, .74, .52), .95, es=.10), e, (.62 * (j - 2.5), .2 * math.sin(3 * j), .2 * math.sin(2.1 * j + i)), (.75, .55, .42 + .12 * (j % 2)))
        CL.append(e)

    def anim(t, lt, u):
        J.set(t, (0, 4.2, -4.4), 4.6 + .15 * math.sin(7 * t), 1)
        hp = abs(math.sin(4.2 * lt))
        a = .55 * math.sin(2.1 * lt + .4)
        HT.location = (.35 + a, 3.55, 1.05 + .42 * hp)
        HT.rotation_euler = (.35 * math.sin(6 * t), .4 * math.sin(5 * t), 2.4 * t)
        gr = max(0, math.sin(4.2 * lt)) ** .5
        bu(T, t, lt, b, -.42 + .55 * a, 3.45, -.15 + .15 * math.sin(3 * t), z=-.10 + .16 * math.sin(4.2 * lt + .8), wide=.8, look=(.8 * (1 if a > 0 else .3), .6), brow=-.8, nod=-.15, tilt=.18 * math.sin(4 * t), arms=(1.4 + .8 * gr, 1.7 + 1.15 * gr), shake=.3, blink=(lt - .7) % 1.5)
        for i, e in enumerate(CL):
            e.location.x = -7 + 2.4 * i + .25 * t
        dolly(u, (-1.1, -1.3, .1), (.8, -1.0, .9), (.02, 3.6, .72), (.05, 3.6, .80), 24, (-.09, .09))
        return {}
    return anim


def s_still(S, T):
    """The jet grows smaller, a fountain in a park, a tap, one drop; the drop falls on a stopwatch in the mud: three hours; plop."""
    P.air("gol38", 1.1)
    key(1.15, (0, 2.6, .5))
    dirt(16, 16, 6, .07, 4)
    J = Jet(.30, n=50, m=70, seed=7, drops=240, s=.5)
    c = K.empty("clk", (-.42, 2.05, .26))
    c.rotation_euler = (-.35, .10, .25)
    cyl(O.BRASS(), c, (0, 0, 0), .27, .09, (PI / 2, 0, 0), 90, .012)
    cyl(mat("g_dil", (.86, .78, .56), .5), c, (0, -.048, 0), .235, .01, (PI / 2, 0, 0), 80, 0)
    cyl(O.BRASS(), c, (0, 0, .32), .035, .08, n=40, bevel=.006)
    ring(O.BRASS(), c, (0, 0, .40), .055, .012, (PI / 2, 0, 0))
    for i in range(12):
        a = 2 * PI * i / 12
        box(mat("g_ink", (.012, .040, .026), .5), c, (.195 * math.sin(a), -.056, .195 * math.cos(a)), (.012, .006, .045 if i % 3 == 0 else .025), (0, a, 0), 0)
    pi_ = mat("g_pie", (.76, .30, .030), .6)
    n = 70
    pie = K.mesh("pie", [(0, 0, 0)] * (n + 1), [(0, i + 1, i + 2) for i in range(n - 1)], pi_, c)
    hd = K.empty("hnd", (0, -.064, 0), c)
    box(mat("g_ink", (.012, .040, .026), .5), hd, (0, 0, .085), (.016, .006, .19), bevel=0)
    dp = ball(K.pbr("g_dpp", (.50, .66, .34), .04, coat=1.), None, (0, 0, 0), .001)
    sp = U.spray(40, 9)
    z = Q.ziad((.55, 3.9, 0), -.2)

    def anim(t, lt, u):
        h = 3.6 * (1 - ease(seg(u, 0, .52))) ** 1.4
        J.set(t, (-.30, 5.2, -.02), h + .01, .25 + .75 * seg(h, 0, 2.2) if h > .06 else .001)
        a = 2 * PI * .25 * ease(seg(u, .02, .55))
        A.put(pie, [(0, -.0555, 0)] + [(.18 * math.sin(a * i / (n - 1)), -.0555, .18 * math.cos(a * i / (n - 1))) for i in range(n)])
        hd.rotation_euler.y = a
        k = seg(u, .62, .76)
        dp.location = (-.42, 1.78, lerp(1.35, .50, k * k))
        r = .030 if 0 < k < 1 else .0005
        dp.scale = (r, r, r * 1.25)
        sp(seg(u, .76, .95), (-.42, 1.86, .50), .30, .25, r=.012)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.22, -.33, 1.42 - .4 * seg(u, .4, .6), 1.1, .2), 1, yaw=-.35, pitch=.10, brows=.35, blink=lt - 1.6)
        dolly(u, (.85, -.7, 1.15), (-.25, -.15, .75), (.05, 3.0, .85), (-.10, 3.0, .62), 25, (.05, -.04))
        return {}
    return anim


def s_gone(S, T):
    """Burghi, at the end of his jetty, unfolds his bathing towel, walks up to the ladder and dips a toe: nothing; below him three metres of air and cracked mud; he looks right, left, and under the towel."""
    Q.shore("gol38", 1.1, y=19., house=True)
    L.key(1.15, (0, 3.2, 1.8))
    dirt(40, 30, 10, .16, 6)
    Q.pier((0, 3.4, 0), 8, 1.5, 1.35, 1.6)
    b = Q.burghi()
    tw = K.mesh("twl", [(0, 0, 0)] * (40 * 40), OK.grid(40, 40), mat("g_twl", (.82, .50, .060), .95, bump=.8, bscale=90), None)
    ts = K.mesh("tws", [(0, 0, 0)] * (40 * 4), OK.grid(40, 4), mat("g_tws", (.16, .27, .060), .95, bump=.8, bscale=90), None)
    U_, V_ = np.meshgrid(np.linspace(0, 1, 40), np.linspace(0, 1, 40))

    def cloth(U_, V_, c, t, k, e=0):
        return np.stack([c[0] + .95 * (U_ - .5), c[1] - .07 * np.sin(7 * U_ + 2 * t) * V_ - e, c[2] - .85 * V_ + .55 * k * V_ * (1 - .2 * U_) + .02 * np.sin(9 * U_ - 3 * t)], -1).reshape(-1, 3)

    def anim(t, lt, u):
        lk = seg(u, .25, .35) - 2 * seg(u, .48, .58) + seg(u, .70, .78)
        pk = ease(seg(u, .72, .86))
        bu(T, t, lt, b, 0, 3.55, .10 + .35 * lk, z=1.38, wide=.4 + .6 * seg(u, .15, .3), look=(.6 * lk, -.5), brow=-.5, nod=.10 + .18 * pk, tilt=.06, yaw=.35 * lk, arms=(1.55 + .5 * pk, 1.55 + .5 * pk), blink=(lt - .9) % 1.7)
        a, c = Q.hand(b, -1, (0, -.03, -.06)), Q.hand(b, 1, (0, -.03, -.06))
        m = (a + c) / 2 + Vector((0, -.05, 0))
        A.put(tw, cloth(U_, V_, m, t, pk))
        A.put(ts, cloth(np.linspace(0, 1, 40)[None, :].repeat(4, 0), np.linspace(.62, .78, 4)[:, None].repeat(40, 1), m, t, pk, .006))
        dolly(u, (1.4, -2.1, 2.3), (-1.0, -2.3, 1.5), (.0, 5, 1.55), (.0, 5, 1.38), 25, (-.04, .05))
        return {}
    return anim


def s_mud(S, T):
    """The lake floor, wide and brown: five boats sit in the mud, tilted, each with an angler who goes on fishing as if nothing had happened, the float lies on the ground; a duck walks past on foot, offended; Ziad on boards between them."""
    Q.shore("gol38", 1.1, y=22., house=True)
    dirt(44, 34, 10, .20, 8)
    M.people()
    q = random.Random(2)
    BT, FK = [], []
    for i, (x, y, r, s) in enumerate(((1.75, 5.2, .5, 1.), (-2.6, 7.4, -.4, 1.), (2.9, 9.8, 2.6, 1.05), (-.9, 11.6, .15, 1.05), (-4.8, 12.5, .8, 1.1))):
        c = L.canoe(1.05 * s, i % 3, False)
        c.location, c.rotation_euler = (x, y, .10), (.16 * (-1) ** i, .05, r)
        BT.append((c, x, y, r))
        if i < 4:
            f = folk(("sailor", "mason", "clerk2", "expert1")[i], (x, y, .02), (-.3, .25, .3, 0)[i])
            FK.append((f, x, y, i))
            a = Vector((x + .28, y - .35, 1.05))
            e = a + Vector((.75 * (-1) ** i, -.55, .75))
            K.tube("rod", [tuple(a), tuple((a + e) / 2 + Vector((0, 0, .06))), tuple(e)], .014, O.WOOD(0), None, [1.4, 1, .5])
            K.tube("lne", [tuple(e), (e.x, e.y - .05, .20)], .003, mat("g_cre", (.86, .78, .58), .7), None)
            ball(mat("g_flt", (.78, .24, .030), .4, coat=.8), None, (e.x, e.y - .05, .17), (.055, .055, .08))
    for i in range(18):
        s = .35 + .3 * q.random()
        ball(mat("g_pdl", (.24, .29, .13), .05, coat=1.), None, (-6 + 12 * q.random(), 4 + 12 * q.random(), .055), (s, s * .6, .035))
    for i in range(6):
        box(O.WOOD(i % 2), None, (-1.75 + .42 * i, 3.75, .14), (.38, .60, .04), (0, .03 * (-1) ** i, .05 * (-1) ** i), .008)
    z = Q.ziad((-.95, 3.8, .15), .15)
    dk = O.duck(1.2)

    def anim(t, lt, u):
        for f, x, y, i in FK:
            f.pose(t, look=(.5 * math.sin(.8 * t + i), -.2), wide=.2, blink=(lt - .5 * i) % 2.4, a=(.24, -.36, 1.05), b=(-.06, -.36, .98), tilt=.05 * math.sin(t + i))
        dk.location = (1.6 - .75 * lt, 3.0, .26 + .03 * abs(math.sin(9 * t)))
        dk.rotation_euler = (.12 * math.sin(9 * t), 0, PI)
        zi(T, t, z, (.55, -.30, 1.12, .5, .2), (-.55, -.30, 1.12, .5, .2), ease(seg(lt, .15, .6)), yaw=.35 * math.sin(1.3 * lt), brows=.9, blink=lt - 1.7)
        dolly(u, (-1.9, -1.6, 1.4), (1.3, -1.2, 1.75), (.05, 6, .85), (.15, 6, .85), 27, (.04, -.04))
        return {}
    return anim


def s_hide(S, T):
    """Burghi and the giant rubber plug: behind his back (it sticks out on both sides), under the hat (the hat floats a metre above him), then he sits on it with crossed legs, whistles, and puts a flower on top."""
    Q.shore("gol38", 1.1, y=16., house=True)
    L.key(1.2, (0, 2.9, .9))
    dirt(30, 24, 9, .08, 9)
    p = Plug(1.45)
    b = Q.burghi(True, "none")
    HT = K.empty("hhh", (0, 0, 0))
    V.lathe("hbk", [(0, .26), (.13, .26), (.17, .23), (.215, .04), (.225, .02), (.36, -.06), (.355, -.075), (.21, 0), (.16, .22), (0, .245)], mat("g_bkt", (.215, .225, .075), .9, bump=.6, bscale=55), HT, n=80)
    fw = K.empty("flw", (0, 0, 0))
    K.tube("fst", [(0, 0, 0), (.02, 0, .13), (0, 0, .24)], .010, mat("g_stm", (.12, .24, .040), .8), fw)
    for i in range(7):
        a = 2 * PI * i / 7
        ball(mat("g_ptl", (.86, .52, .030), .7), fw, (.055 * math.cos(a), -.01, .25 + .055 * math.sin(a)), (.036, .012, .036))
    ball(mat("g_pcn", (.32, .13, .030), .8), fw, (0, -.02, .25), .032)

    def anim(t, lt, u):
        i = min(2, int(u * 3))
        f = u * 3 - i
        k = ease(min(1, f * 4))
        hop = .22 * math.sin(PI * min(1, f * 4))
        if i == 0:
            p.E.location, p.E.rotation_euler = (0, 3.75, .62 + hop), (PI / 2, 0, 0)
            bz, hz, x = .02 + hop, 0, .06 * math.sin(3 * t)
        elif i == 1:
            p.E.location, p.E.rotation_euler = (0, 3.02, lerp(.4, 1.52, k)), (0, 0, .5 * math.sin(2 * t))
            bz, hz, x = .02, .32 * k, .05 * math.sin(9 * t)
        else:
            p.E.location, p.E.rotation_euler = (0, 3.05, lerp(.9, .13, k)), (0, 0, .4)
            bz, hz, x = .02 + .42 * k + hop, 0, 0
        bu(T, t, lt, b, x, 3.0, .12 * math.sin(2 * t), z=bz, wide=.6, look=(.8 * math.sin(5 * t), .3 if i == 2 else 0), brow=.3 if i == 2 else -.7, nod=-.08, tilt=.08 * math.sin(4 * t), arms=((.9, .9), (2.2, 2.2), (.8, 2.0))[i], blink=(lt - .6) % 1.2)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_head"].matrix_world @ Vector((0, .035, .290))
        HT.location = (h[0], h[1], h[2] + hz)
        HT.rotation_euler = (0, .10 * math.sin(6 * t) * (i == 1), .2 * t * (i == 1))
        fw.location = Q.hand(b, 1, (0, -.03, -.02)) if i == 2 else (0, 0, -5)
        dolly(u, (-.8, -.9, 1.0), (.55, -.75, 1.15), (0, 3.0, .90), (0, 3.0, .92), 23, (.05, -.05))
        return {}
    return anim
