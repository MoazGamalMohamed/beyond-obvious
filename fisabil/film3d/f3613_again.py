"""FILM 36, scene 13: the radar once more.

Lines: 0 B the radar has photographed another one! | 1 Z after two years came the second traveller. and this one has a tail! | 2 B welcome to the one with the tail! who saw it first? | 3 Z a man called Borisov, with a telescope that he made himself | 4 B himself?! I have made nothing but chaos! | 5 Z then came the third, and it is the fastest of all | 6 B my papers flew! my cap flew! | 7 Z three travellers in eight years. and before them no one! | 8 B because the policeman slept a lot? | 9 Z no, because our eyes were weak"""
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
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Wikipedia"), (5, 5, "Wikipedia"), (7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_flash2)), dict(t0=w(1) - .3, f=live(s_tail2)), dict(t0=w(2) - .3, f=live(s_hello)), dict(t0=w(3) - .3, f=live(s_maker)),
            dict(t0=w(4) - .3, f=live(s_mess)), dict(t0=w(5) - .3, f=live(s_third)), dict(t0=w(6) - .3, f=live(s_flew)), dict(t0=w(7) - .3, f=live(s_three)),
            dict(t0=w(8) - .3, f=live(s_slept)), dict(t0=w(9) - .3, f=live(s_eyes))]


def wet(s=1., par=None, seed=2):
    """The second one: a small comet of ice and dust."""
    E = K.empty("wet", (0, 0, 0), par)
    o = K.prim("ico_sphere", "wet", K.pbr("q_wet", (.30, .42, .33), .35, bump=.9, bscale=8, col2=(.40, .27, .13), cscale=2.5, coat=.8), E, subdivisions=5)
    v = np.array([p.co[:] for p in o.data.vertices])
    A.put(o, v * (s * (1 + .25 * CO.noise(v[:, 0] * 1.7 + v[:, 2], v[:, 1] * 1.7 - v[:, 2], seed)))[:, None])
    return E


class Tail:
    """Gas and dust that stream from a point along d."""

    def __init__(self, n=2200, col=(.66, 1, .66), es=1.5, seed=3, name="tl2"):
        self.r = np.random.default_rng(seed).random((n, 5))
        self.D = W.Dots(n, col, es, name)

    def set(self, p, d, ln, w, t, k=1., sz=1.):
        r = self.r
        d = np.array(d, float)
        d /= np.linalg.norm(d)
        a = np.cross(d, (0, .3, 1.))
        a /= np.linalg.norm(a)
        b = np.cross(a, d)
        q = (r[:, 0] + .35 * t) % 1
        an = 2 * PI * r[:, 1]
        rr = w * np.sqrt(r[:, 2]) * (.12 + .88 * q ** .7)
        self.D.set(np.array(p)[None] + d[None] * (q * ln)[:, None] + a[None] * (rr * np.cos(an))[:, None] + b[None] * (rr * np.sin(an))[:, None], k * sz * (.004 + .011 * r[:, 3]) * (1 - q) ** .6)


def s_flash2(S, T):
    """By day: honey morning over the roundabout, the radar flashes; Burghi, a cup in the hand, jumps."""
    road("day36", 1.)
    key(1.2)
    Q = Round((1.2, 9.5, 0), 1., 200)
    RD = R.Radar((.95, 3.1, 0), 1.7, -.5, 700)
    b = R.burghi()
    cup = K.empty("cup", (0, 0, 0))
    V.lathe("cup", [(0, 0), (.045, 0), (.055, .10), (.048, .10), (.04, .01)], R.TERRA(), cup, n=40)
    r = np.random.default_rng(3).random((60, 4))
    D = W.Dots(60, (.30, .13, .03), .2, "tea")

    def anim(t, lt, u):
        Q.set(t)
        f = max(0, 1 - abs(u - .30) * 40) + max(0, 1 - abs(u - .38) * 40)
        RD.flash(f)
        j = math.sin(PI * seg(u, .31, .52))
        cup.location = (-.60, 2.02, .98 + .55 * j)
        cup.rotation_euler = (0, -1.3 * j, 0)
        q = seg(u, .36, .62)
        D.set(np.stack([-.62 - .5 * q * r[:, 0] + .15 * (r[:, 1] - .5), 2.0 - .2 * r[:, 1] * q, 1.45 + .30 * q * r[:, 2] - 1.4 * q * q], -1), .013 * r[:, 3] * (0 < q < 1))
        bu(T, t, lt, b, -.20, 2.35, .15, z=.02 + .30 * j, look=(.8 * (u > .33), -.2 + .4 * j), wide=.6 + 1.0 * (u > .31), brow=.2 + .8 * (u > .31), tilt=-.08 * j, arms=(1.3 + 1.2 * j, .6 + 1.8 * j), blink=lt - .4)
        dolly(u, (-.45, -.85, 1.05), (.35, -.80, 1.20), (.08, 2.8, 1.05), (.15, 2.8, 1.10), 21, (.05, -.05))
        return {}
    return anim


def s_tail2(S, T):
    """The second traveller, with a tail: it splashes through the lanes like a truck through puddles: jade water light sprays, a long shining tail over half the sky."""
    ST = O.stars(800, 91, 70, 1.4, up=True)
    road()
    key(.9, (-1, 2.6, 1.))
    Q = Round((.4, 7.4, 0), 1., 330)
    c = wet(.24)
    TL = Tail()
    T2 = Tail(900, (1, .74, .38), 1.0, 5, "tl3")
    z = R.ziad((-1.25, 2.6, 0), .55)
    lp = K.light("POINT", (0, 0, 0), 90, (.66, 1, .66), .3)
    lp.visible_glossy = False

    def anim(t, lt, u):
        ST(t)
        Q.set(t)
        p = np.array((lerp(3.4, -.6, u), lerp(9.0, 4.6, u), lerp(1.7, 1.35, u)))
        c.location, c.rotation_euler = p, (.8 * t, .5 * t, 0)
        lp.location = p + np.array((0, -.5, .1))
        TL.set(p, (1, .55, .36), 4.6, .80, lt)
        T2.set(p, (1, .75, .14), 3.4, .55, lt)
        zi(T, t, z, (.52, -.20, 1.42, .3, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .2)), yaw=.42, pitch=-.06, brows=.8, blink=lt - 1.6)
        dolly(u, (.25, -.85, 1.05), (-.35, -.80, 1.30), (.05, 4, 1.22), (-.05, 4, 1.25), 21, (.05, -.05))
        return {}
    return anim


def s_hello(S, T):
    """Welcome to the one with the tail! it drives past Burghi's nose; dust falls over him like flour; he writes with a paint brush of mist... wipes his eyes with a windscreen wiper."""
    ST = O.stars(600, 92, 70, 1.3, up=True)
    road()
    key(1.1)
    b = R.burghi()
    c = wet(.30, None, 7)
    TL = Tail(2600, (.66, 1, .66), 1.2, 8)
    WP = []
    for s in (-1, 1):
        p = K.empty("wpr", (0, 0, 0))
        K.tube("wpr", [(0, 0, 0), (0, -.02, .13)], .007, R.IRON(), p)
        box(R.IRON(), p, (0, -.02, .12), (.018, .012, .16), bevel=0)
        WP.append((p, s))

    def anim(t, lt, u):
        ST(t)
        k = seg(u, .0, .62)
        p = np.array((lerp(-2.6, 4.2, k), lerp(1.6, 3.2, k), 1.05 + .05 * math.sin(4 * t)))
        c.location, c.rotation_euler = p, (0, 3 * lt, 0)
        TL.set(p, (-1, -.18, .10), 2.7, .45, lt, 1.)
        w = seg(u, .55, .62)
        bu(T, t, lt, b, .05, 2.5, .0, z=.02 + .03 * math.sin(20 * t) * (.2 < u < .5), look=(lerp(-.9, .9, k), .1), wide=1.2, brow=.9 - 1.2 * (.25 < u < .55), tilt=.06, arms=(1.7, 1.7 + .5 * math.sin(10 * t)), blink=9)
        for q, s in WP:
            q.location = (.05 + s * .115, 2.16, 1.18) if w > 0 else (0, 0, -60)
            q.rotation_euler = (0, .8 * math.sin(9 * t), 0)
        dolly(u, (.40, -.75, 1.0), (-.25, -.50, 1.15), (.05, 2.5, 1.05), (.05, 2.5, 1.10), 22, (-.05, .05))
        return {}
    return anim


def s_maker(S, T):
    """A man called Borisov made his telescope himself: a workshop table: tube, mirror, screws fly together out of the air, turn, close; the dome slit opens; the finished telescope looks up."""
    P.air("nit36", .9)
    ST = O.stars(800, 93, 70, 1.4, up=True)
    box(O.WOOD(0), None, (0, 3, -.03), (9, 8, .06))
    key(1.1, (.1, 2.8, .9))
    man = M.man((-1.0, 3.1, 0), .55, hat=False)
    G_ = K.empty("tsm", (.62, 2.9, 1.0))
    sk = K.pbr("q_ts0", (.03, .24, .18), .3, coat=.8)
    PT = []

    def part(o, frm, at, t0):
        PT.append((o, Vector(frm), Vector(at), t0, o.rotation_euler.copy()))
    part(cyl(sk, G_, (0, 0, 0), .27, .95), (-1.6, -.5, 1.4), (0, 0, .0), .04)
    part(ring(R.GOLD(), G_, (0, 0, 0), .275, .03), (1.6, .3, 1.5), (0, 0, .48), .16)
    part(ring(R.GOLD(), G_, (0, 0, 0), .275, .03), (1.2, -.8, -.6), (0, 0, -.48), .22)
    part(cyl(K.pbr("q_mir", (.80, .72, .50), .04, metal=1.), G_, (0, 0, 0), .245, .03), (-.8, -1.2, 1.6), (0, 0, .485), .30)
    part(cyl(R.GOLD(), G_, (0, 0, 0), .05, .20, (PI / 2, 0, 0)), (.6, -1.4, .9), (0, -.36, -.30), .38)
    for i in range(8):
        a = 2 * PI * i / 8
        part(cyl(R.IRON(), G_, (0, 0, 0), .020, .05, (PI / 2, 0, a)), (2 * math.cos(3 * i), -1.2, 1.6 * math.sin(2 * i)), (.275 * math.sin(a), -.275 * math.cos(a), .30 * (-1) ** i), .42 + .025 * i)
    for x in (-.36, .36):
        K.tube("yok", [(.62 + x, 2.9, 1.0), (.62 + x * .9, 2.9, .5), (.62, 2.9, .2)], .035, R.IRON(), None)
    V.lathe("yob", [(0, 0), (.34, 0), (.32, .06), (.07, .12), (.06, .24)], R.IRON(), None, n=50).location = (.62, 2.9, 0)
    h = hands_of(man)

    def anim(t, lt, u):
        ST(t)
        for o, f, a, t0, e in PT:
            k = ease(seg(u, t0, t0 + .22))
            o.location = f.lerp(a, k)
            q = (1 - k) * 5
            o.rotation_euler = (e.x + q, e.y + .6 * q, e.z)
        G_.rotation_euler = (.55 * ease(seg(u, .70, .95)), 0, -.35)
        h(t, lt, u)
        dolly(u, (-.45, -.75, 1.10), (.45, -.65, 1.25), (-.10, 3, 1.05), (.05, 3, 1.10), 22, (.05, -.05))
        return {}
    return anim


def hands_of(man):
    """The maker conducts his parts like an orchestra."""
    def f(t, lt, u):
        s = math.sin(4.2 * t)
        man.pose(t, look=(.8, .1), wide=.4, brow=.4, yaw=.30, nod=.02 - .08 * seg(u, .75, .95), a=(.42 + .06 * s, -.34, 1.18 + .14 * s), b=(-.28, -.34, 1.10 - .12 * s), talk=0, blink=lt - 1.4)
    return f


def s_mess(S, T):
    """I have made nothing but chaos! Burghi beside a machine he has built: pots, springs, a bell, an umbrella; it shakes, claps, falls to pieces; a wheel rolls to our feet."""
    road("day36", 1.)
    key(1.2)
    b = R.burghi()
    r = random.Random(14)
    G_ = [R.GOLD(), R.TERRA(), R.IRON(), O.WOOD(1), K.pbr("q_sh2", (.03, .24, .18), .4, coat=.7), R.SAFF()]
    TH = []
    for i in range(26):
        E = K.empty("jnk", (0, 0, 0))
        m = G_[i % 6]
        q = i % 5
        if q == 0:
            V.lathe("jnk", [(0, 0), (.11, 0), (.13, .16), (.12, .16), (.10, .01)], m, E, n=40)
        elif q == 1:
            box(m, E, (0, 0, 0), (.20, .16, .14), bevel=.015)
        elif q == 2:
            K.tube("jnk", [(.05 * math.cos(a), .05 * math.sin(a), .011 * a) for a in np.linspace(0, 18, 60)], .010, m, E)
        elif q == 3:
            ring(m, E, (0, 0, 0), .10, .018, (PI / 2, 0, 0))
        else:
            cyl(m, E, (0, 0, 0), .035, .34, (0, 1.2, 0))
        a = Vector((.62 + r.uniform(-.24, .24), 2.65 + r.uniform(-.18, .18), .12 + .060 * i))
        v = Vector((r.uniform(-1.0, 1.0), r.uniform(-1.1, .5), r.uniform(.6, 2.2)))
        TH.append((E, a, v, [r.uniform(-7, 7) for _ in range(3)], r.uniform(.03, .12)))

    def anim(t, lt, u):
        sh = seg(u, .10, .50) * (u < .52)
        q = max(0, u - .52) * 2.4
        for E, a, v, w, fl in TH:
            p = a + Vector((.03 * sh * math.sin(31 * t + a.z * 9), 0, .02 * sh * math.sin(37 * t + a.z * 7)))
            z = p.z + v.z * q - 4.9 * q * q
            tt = q
            if q > 0 and z < fl:
                tt = (v.z + math.sqrt(v.z ** 2 + 19.6 * (p.z - fl))) / 9.8
                z = fl
            E.location = (p.x + v.x * tt, p.y + v.y * tt, z)
            E.rotation_euler = [c * tt for c in w]
        k = seg(u, .52, .60)
        bu(T, t, lt, b, -.42, 2.45, .30 * (1 - k), z=.02 + .02 * sh * math.sin(31 * t), look=(.8 * (1 - k), .0), wide=.9 + .5 * k, brow=.9 - 1.6 * k, tilt=.08, arms=(.6 + .9 * k, 1.8 - .3 * k), blink=lt - 1.1)
        dolly(u, (-.30, -.85, 1.15), (.35, -.90, 1.20), (.08, 2.6, .92), (.08, 2.6, .90), 21, (.05, -.05))
        return {}
    return anim


def s_third(S, T):
    """The third, the fastest of all: a streak of honey fire shoots straight through the roundabout, hardly bends; lanes ring like glass and swing behind it."""
    ST = O.stars(900, 94, 70, 1.4, up=True)
    road()
    Q = Round((0, 6.4, 0), 1.05, 420)
    key(.6, (0, 3, .8))
    c = wet(.17, None, 4)
    TR = R.Trail(700, (1, .62, .20), 2.6, 4, "trd")
    TL = Tail(1200, (.66, 1, .66), 1.4, 12)
    lp = K.light("POINT", (0, 0, 0), 0, (1, .66, .30), .2)
    lp.visible_glossy = False

    def anim(t, lt, u):
        ST(t)
        Q.set(t)
        k = seg(u, .16, .70)
        s = lerp(0, 1, k)
        p = np.array((lerp(-7.5, 3.6, s), lerp(11.5, .4, s) - .5 * math.sin(PI * s), lerp(2.2, 1.0, s)))
        d = np.array((11.1, -11.1 - .5 * PI * math.cos(PI * s), -1.2))
        on = 0 < k < 1
        c.location = p if on else (0, 0, -60)
        TR.set(p, d, 5.5, .16, 1.2 * on)
        TL.set(p, -d, 3.8, .5, lt, 1. * on)
        lp.location, lp.data.energy = p + np.array((0, 0, .4)), 260 * on
        g = max(0, u - .42)
        Q.E.location.z = .20 * math.exp(-5 * g) * (g > 0)
        Q.E.rotation_euler = (.030 * math.sin(24 * g) * math.exp(-5 * g) * (g > 0), .035 * math.sin(20 * g) * math.exp(-5 * g) * (g > 0), 0)
        _, sz = M.shock(t, .035 * seg(u, .5, .62) * (1 - seg(u, .7, .85)))
        dolly(u, (-.35, -.45, 1.55), (.25, -.65, 1.35), (-.10, 5, .85 + sz), (.10, 5, .88 + sz), 21, (.06, -.06))
        return {}
    return anim


def s_flew(S, T):
    """My papers flew! my cap flew! in the wind of the passage: sheets round him like a storm, cap spinning high; he holds on to a lamp post horizontally like a flag."""
    ST = O.stars(600, 95, 70, 1.3, up=True)
    road()
    key(1.15)
    R.post((-.62, 2.6, 0), 2.35, 0, 90)
    b = R.burghi(hat=False)
    cp = K.empty("cp1", (0, 0, 0))
    R.cap(cp)
    r = np.random.default_rng(44).random((46, 6))
    SH = [box(R.CREAM(), None, (0, 0, -60), (.17, .004, .24), bevel=0) for _ in range(46)]

    def anim(t, lt, u):
        ST(t)
        w = 1 - .8 * ease(seg(u, .66, .95))
        for i, o in enumerate(SH):
            q = (r[i, 0] + .85 * lt * (.6 + .6 * r[i, 1])) % 1
            o.location = (lerp(-2.8, 3.0, q), 1.7 + 2.2 * r[i, 2], .35 + 1.7 * r[i, 3] + .18 * math.sin(9 * q + 6 * r[i, 4]))
            o.rotation_euler = (8 * lt * r[i, 4] + i, 6 * lt * r[i, 5], 5 * lt * r[i, 1])
        k = ease(seg(u, .0, .8))
        cp.location = (.35 + 1.15 * math.sin(3.2 * k * PI) * .8, 2.4 - .3 * math.cos(3 * k * PI), 1.55 + .55 * math.sin(PI * k))
        cp.rotation_euler = (.5 * math.sin(5 * t), .4, 9 * lt)
        f = 1.15 * w + .10 * math.sin(13 * t) * w
        bu(T, t, lt, b, -.05 + .0 * f, 2.35, .10, z=.14 + .30 * w, look=(.3, .8), wide=1.4, brow=-.7, tilt=.30 * w + .05 * math.sin(13 * t), arms=(1.75, 2.4 + .3 * math.sin(15 * t)), blink=9)
        b.rotation_euler = (0, f * .75, .10)
        dolly(u, (.45, -.75, .95), (-.25, -.95, 1.15), (.05, 2.5, 1.10), (.08, 2.5, 1.18), 21, (-.08, .08))
        return {}
    return anim


def s_three(S, T):
    """Three travellers in eight years, before them no one: three pedestals in the police museum: the stone, the wet one, the fire one; behind, a long row of empty pedestals goes back into the dark."""
    P.air("blk36", .65)
    box(K.pbr("q_msf", (.055, .13, .10), .15, bump=.05, bscale=4, coat=.7), None, (0, 8, -.03), (16, 24, .06))
    z = R.ziad((-1.25, 3.0, 0), .5)
    key(.7, (-.8, 2.8, 1.1))

    def ped(x, y, on):
        V.lathe("pd3", [(0, 0), (.27, 0), (.27, .05), (.19, .10), (.17, .62), (.24, .70), (.24, .76), (0, .76)], R.CREAM() if on else K.pbr("q_pd0", (.10, .12, .09), .8), None, n=50).location = (x, y, 0)
    XS = (-.25, .55, 1.35)
    for i, x in enumerate(XS):
        ped(x, 3.2 + .1 * i, 1)
        K.light("SPOT", (x, 2.7, 3.1), 90, (1, .82, .50), .05, (x, 3.2, .9), angle=26, blend=.5).visible_glossy = False
    for j in range(9):
        for x in (-2.4, -1.2, 0, 1.2, 2.4):
            ped(x + .6 * (j % 2), 5.2 + 1.15 * j, 0)
    m = Mumu("cigar", .24)
    c, f = wet(.13), wet(.12, None, 4)
    TL, T2 = Tail(700, (.66, 1, .66), 1.3, 13), Tail(700, (1, .62, .20), 1.9, 14, "tl4")

    def anim(t, lt, u):
        k = [ease(seg(u, .05 + .13 * i, .20 + .13 * i)) for i in range(3)]
        for i, o in enumerate((m.E, c, f)):
            o.location = (XS[i], 3.2 + .1 * i, 1.08 + 1.3 * (1 - k[i]) + .02 * math.sin(2 * t + i))
            o.rotation_euler = (.6 * t, .2, .7 * t)
        TL.set(c.location, (.35, .3, 1), .55, .16, lt, k[1], .55)
        T2.set(f.location, (.35, .3, 1), .55, .08, 2 * lt, k[2], .55)
        zi(T, t, z, (.52, -.24, 1.30, .3, .1), (-.38, -.22, 1.05, .9, 0), 1, yaw=.45, brows=.5, blink=lt - 2.)
        dolly(u, (-.55, -.75, 1.15), (.45, -.70, 1.55), (.05, 3.4, .98), (.15, 3.8, .95), 22, (.05, -.05))
        return {}
    return anim


def s_slept(S, T):
    """Because the policeman slept a lot? the glass box: Burghi inside, night cap over the police cap; night, day, night, day go past outside like pages; small things flit by behind his back."""
    road("nit36", .9)
    ST = O.stars(500, 96, 70, 1.3, up=True)
    key(1.0)
    R.kiosk((0, 3.0, 0), .1, 1., 30)
    b = R.burghi()
    su = ball(glow("q_ssn", (1, .64, .22), 3), None, (0, 0, 0), (.42,) * 3)
    mo = ball(glow("q_smn", (.74, .82, .60), 1.2), None, (0, 0, 0), (.30,) * 3)
    dl = K.light("AREA", (-1.5, .2, 4.5), 0, (1, .82, .52), 2., (0, 3, 1))
    dl.visible_glossy = False
    TT = [(Mumu("stone", .10, seed=i), R.Trail(90, (1, .70, .34), 1.4, 60 + i, "sl%d" % i)) for i in range(3)]

    def anim(t, lt, u):
        ST(t)
        a = 2.6 * lt
        su.location = (5.2 * math.cos(a), 11, 1.0 + 4.0 * math.sin(a))
        mo.location = (-5.2 * math.cos(a), 11, 1.0 - 4.0 * math.sin(a))
        dl.data.energy = 230 * max(0, math.sin(a))
        for i, (m, TR) in enumerate(TT):
            q = (lt * .62 + i / 3) % 1
            p = (lerp(-3.4, 3.4, q), 5.0, 1.1 + .45 * i)
            m.set(p, 2 * t)
            TR.set(p, (1, 0, 0), .8, .04)
        s = math.sin(2 * PI * lt / 2.6)
        bu(T, t, lt, b, .0, 3.0, .1, z=.05 + .015 * s, look=(0, -.6), wide=.3, brow=-.1, tilt=.16 + .04 * s, nod=.16, arms=(.2, .2), blink=.09)
        dolly(u, (-.45, -.75, 1.15), (.35, -.65, 1.25), (0, 3, 1.15), (0, 3, 1.18), 22, (.05, -.05))
        return {}
    return anim


def s_eyes(S, T):
    """No, because our eyes were weak: a row of telescopes, each larger than the last: one as big as a cup, as a barrel, as a house; in front of the biggest Ziad is a dwarf; its eye opens."""
    ST = O.stars(1000, 97, 70, 1.5, up=True)
    road()
    key(1.0, (-.4, 3, 1.))
    X = [(-2.05, 3.0, .30), (-1.45, 3.4, .55), (-.60, 4.1, 1.0), (1.05, 5.6, 2.1)]
    HD = []
    for i, (x, y, s) in enumerate(X):
        E = K.empty("big", (x, y, 0))
        E.scale = (s,) * 3
        V.lathe("bgb", [(0, 0), (.42, 0), (.40, .08), (.30, .12), (.28, .30)], R.IRON(), E, n=60)
        H_ = K.empty("bgh", (0, 0, .62))
        H_.parent = E
        sk = K.pbr("q_bg%d" % (i % 2), ((.03, .24, .18), (.52, .14, .03))[i % 2], .35, coat=.7)
        cyl(sk, H_, (0, 0, 0), .36, .62)
        for z_ in (-.31, .0, .31):
            ring(R.GOLD(), H_, (0, 0, z_), .365, .025)
        cyl(K.pbr("q_hol", (.004, .006, .006), 1.), H_, (0, 0, .305), .335, .02)
        cyl(K.pbr("q_mir", (.80, .72, .50), .04, metal=1.), H_, (0, 0, .30), .26, .04)
        PZ = []
        for k in range(6):
            p = K.empty("ptl", (.35 * math.cos(PI * k / 3), .35 * math.sin(PI * k / 3), .33))
            p.parent = H_
            p.rotation_euler.z = PI * k / 3
            q = K.mesh("ptl", [(0, -.20, 0), (0, .20, 0), (-.35, 0, 0)], [(0, 1, 2)], R.GOLD(), p)
            q.modifiers.new("t", "SOLIDIFY").thickness = .012
            PZ.append(q)
        HD.append((H_, PZ))
    z = R.ziad((-.02, 3.1, 0), .15)

    def anim(t, lt, u):
        ST(t)
        for i, (H_, PZ) in enumerate(HD):
            H_.rotation_euler = (.75 - .05 * math.sin(t + i), 0, -.35)
            k = ease(seg(u, .08 + .18 * i, .24 + .20 * i))
            for q in PZ:
                q.rotation_euler = (0, 2.0 * k, 0)
        zi(T, t, z, (.52, -.20, 1.30, .3, .1), (-.38, -.22, 1.05, .9, 0), seg(u, .3, .5), yaw=.40, pitch=-.12, brows=.8, blink=lt - 1.3)
        dolly(u, (-1.0, -.35, .85), (.30, -.95, 1.45), (-.8, 3.2, .75), (.15, 3.8, 1.38), 21, (.04, -.05))
        return {}
    return anim
