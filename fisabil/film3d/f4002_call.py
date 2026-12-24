"""FILM 40, scene 2: the slowest call in the world.

Lines: 0 Z this is Voyager! the farthest thing man ever made! | 1 B I told him: hello! why doesn't he answer? | 2 Z hello travels to him a full day! | 3 B a full day?! and the answer? | 4 Z another day! and our words fly as fast as light! | 5 B so I ask how are you... and he answers the day after tomorrow?! | 6 Z yes! and if you went by car... you'd arrive after about thirty thousand years! | 7 B I'll need a very big sandwich! | 8 Z here's the answer! after two days... a hum!"""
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
    import post as S0
    from post import Letters, Postman, hb, keylight
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "NASA"), (2, 2, "NASA"), (4, 4, "NASA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_wire)), dict(t0=w(1) - .3, f=live(s_wait)), dict(t0=w(2) - .3, f=live(s_word)), dict(t0=w(3) - .3, f=live(s_leaf)),
            dict(t0=w(4) - .3, f=live(s_race)), dict(t0=w(5) - .3, f=live(s_web)), dict(t0=w(6) - .3, f=live(s_car)), dict(t0=w(7) - .3, f=live(s_sandwich)),
            dict(t0=w(8) - .3, f=live(s_answer))]


def poles(n=12, seed=4):
    """Telephone poles on small rocks, away from us in a curve; the wire hangs between them. Returns the wire's points."""
    r = random.Random(seed)
    W_ = []
    for i in range(n):
        x, y, z = -1.6 + .10 * i * i - .3 * i, 2.2 + 2.6 * i, -.5 + .10 * i + .25 * math.sin(1.7 * i)
        R.rock((x, y, z - .30), (.75 + .3 * r.random(), .6, .34), 20 + i, (.17, .11, .052), (.10, .115, .050))
        cyl(S0.WALN(1), None, (x, y, z + .85), .035, 1.9)
        hb(S0.WALN(0), None, (x, y, z + 1.66), (.26, .025, .025), bevel=.005)
        for s in (-1, 1):
            V.lathe("ins", [(0, 0), (.028, 0), (.030, .02), (.018, .035), (.026, .05), (0, .065)], S0.CREAM(), None, n=24).location = (x + s * .20, y, z + 1.68)
        W_.append((x + .20, y, z + 1.74))
    P_ = []
    for a, b in zip(W_, W_[1:]):
        for q in np.linspace(0, 1, 12, endpoint=False):
            P_.append(tuple(lerp(a[k], b[k], q) - (.34 * 4 * q * (1 - q) if k == 2 else 0) for k in range(3)))
    P_.append(W_[-1])
    K.tube("wir", P_, .009, O.BRASS(), None)
    return np.array(P_)


def s_wire(S, T):
    """From the hand piece on: the camera runs along the brass wire, from pole to pole, each pole on a rock of its own among the stars, until far out a golden point with a tiny dish waves back."""
    P.air("amb40", .9)
    st = O.stars(1200, 31, 70., 1.1)
    W_ = poles()
    keylight(1.6, (-.6, 4.0, .8))
    K.light("AREA", (3, 12, 6), 700, (1, .80, .5), 4, (-1, 16, 0)).visible_glossy = False
    v = Postman(True, s=1.5)
    v.E.location, v.E.rotation_euler = (4.2, 30, 3.2), (0, 0, -.2)
    ld = ball(glow("s_vld", (1, .72, .34), 6), None, (0, 0, -9), .035)

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .0, 1.))
        i = int(min(len(W_) - 1, k * .55 * len(W_)))
        ld.location = tuple(W_[min(len(W_) - 1, int((lt * 34) % len(W_)))])
        v.pose(t, go=6 * t, look=(-.5, -.3), hands=((.32, -.22, .99), (-.75, -.2, 1.75 + .15 * math.sin(7 * t))))
        c = l3((-2.4, .3, 1.30), (.1, 9.5, 2.3), k)
        cam(c, l3((-1.8, 5, 1.0), (3.4, 28, 4.2), ease(seg(u, .1, .9))), lerp(22, 34, k), roll=lerp(-.10, .03, k))
        return {}
    return anim


def s_wait(S, T):
    """Hello said... and nothing. Burghi, hand piece at his ear, drums on the red letter box with his claw, hums, looks into the ear piece from below, blows into it: dust."""
    st, LS = S0.office(1., seed=21, window=(-.35, 2.5))
    S0.mailbox((-.62, 2.0, 0), 1.0, .15)
    b = S0.burghi()
    ph, H, D = S0.phone(None, (3, 3.3, .86), 1.)
    H.parent = None
    pf = R.puff(26, 3, (.70, .56, .30))

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .45, .60))
        bu(T, t, lt, b, .22, 2.15, .0, z=.30, look=(lerp(.5 * math.sin(1.8 * t), .55, k), lerp(.4, -.2, k)), wide=.4 + .6 * k, brow=lerp(-.4, .6, k), tilt=.16 * math.sin(1.6 * t) * (1 - k), arms=(.85 + .16 * max(0, math.sin(15 * t)) * (1 - k), lerp(1.8, 1.45, k)), blink=lt - .8)
        H.location = Vector((.62, 1.88, 1.30)).lerp(Vector((.70, 1.72, 1.12)), k)
        H.rotation_euler, H.scale = (0, lerp(-1.25, -.35, k), -.2), (1.3,) * 3
        pf((.86, 1.60, 1.15), seg(u, .68, .98), .35)
        dolly(u, (-.35, -.75, 1.05), (.55, -.45, 1.30), (.05, 2.0, 1.12), (.25, 2.0, 1.20), 23, (.05, -.05))
        return {}
    return anim


def s_word(S, T):
    """The word itself on its way: a single paper bird of light in the enormous night; under it the wire goes from pole to pole; behind it the sun comes up over a small dark ball and goes down again: a whole day."""
    P.air("nit40", 1.)
    st = O.stars(1300, 33, 70., 1.2)
    keylight(1.1, (0, 3, 1.2))
    BD = K.empty("wbd", (0, 0, 0))
    BD.scale = (1.7,) * 3
    lm = glow("s_wbd", (1, .74, .36), 1.6)
    wg = [K.empty("wbw", (0, 0, 0), BD) for _ in range(2)]
    for w_, s in zip(wg, (-1, 1)):
        K.mesh("wbw", [(0, -.26, 0), (0, .20, 0), (s * .52, .10, .02), (s * .30, .24, 0)], [(0, 1, 3, 2)], S0.PAPER(0), w_, smooth=False)
    K.mesh("wbb", [(-.03, .22, 0), (.03, .22, 0), (0, -.42, .02), (0, .24, -.10)], [(0, 1, 2), (0, 2, 3), (1, 3, 2)], S0.TOM(), BD, smooth=False)
    TR = [ball(lm, None, (0, 0, -9), .02) for _ in range(26)]
    B_ = ball(mat("s_bal", (.050, .11, .070), .8, bump=.6, bscale=5, col2=(.15, .10, .05), cscale=2), None, (-3.4, 15, -.6), 2.6)
    sn = ball(glow("s_sun", (1, .66, .24), 5), None, (0, 0, -9), .55)

    def at(t):
        return Vector((.25 * math.sin(1.3 * t), 3.0 + .2 * math.sin(.9 * t), 1.15 + .12 * math.sin(2.1 * t)))

    def anim(t, lt, u):
        st(t)
        BD.location = at(t)
        BD.rotation_euler = (.10 * math.cos(2.1 * t), .16 * math.cos(1.3 * t), 2.5)
        f = .6 * math.sin(9 * t)
        wg[0].rotation_euler.y, wg[1].rotation_euler.y = f, -f
        for i, o in enumerate(TR):
            p = at(t - .03 * i)
            o.location = (p.x - .10 * i, p.y + .14 * i, p.z + .02 * math.sin(9 * t + i))
            o.scale = (.020 * (1 - i / 26),) * 3
        a = lerp(PI * .98, -.15, u)
        sn.location = (-3.4 + 3.6 * math.cos(a), 18.5, -.6 + 3.5 * math.sin(a))
        dolly(u, (1.35, .15, .75), (-.95, .10, 1.45), (-.05, 3.0, 1.15), (.05, 3.0, 1.2), 24, (.09, -.09))
        return {}
    return anim


def s_leaf(S, T):
    """A full day: the calendar beside the counter lets a leaf go; Burghi watches it sail down, longer than he likes; it lands on his nose."""
    st, LS = S0.office(1., seed=25, window=(.9, 2.6))
    b = S0.burghi()
    CL = K.empty("cal", (-.72, 2.55, 1.38))
    hb(S0.TOM(), CL, (0, .02, .36), (.30, .022, .07), bevel=.01)
    hb(S0.CREAM(), CL, (0, .02, 0), (.28, .016, .30), bevel=.004)
    for s in (-1, 1):
        ring(O.BRASS(), CL, (s * .14, .0, .43), .035, .007, (PI / 2, 0, 0))
    U.number("7", .40, S0.INK(), CL, (0, -.004, -.02))
    LF = K.empty("lef", (0, 0, 0))
    n = 12
    sh = K.mesh("lef", [(0, 0, 0)] * (n * n), OK.grid(n, n), S0.PAPER(0), LF)
    nm = U.number("6", .40, S0.INK(), LF, (0, -.012, 0))
    g = np.linspace(-1, 1, n)

    def anim(t, lt, u):
        st(t)
        k = seg(u, .12, .78)
        c = .10 * math.sin(6 * t) * (k > 0) * (k < 1)
        A.put(sh, [(.27 * a, c * (a * a + b_ * b_), .29 * b_) for b_ in g for a in g])
        p0, p1 = Vector((-.72, 2.51, 1.38)), Vector((.30, 1.98, 1.40))
        q = p0.lerp(p1, k)
        LF.location = (q.x + .16 * math.sin(7 * k) * (k < 1), q.y - .25 * math.sin(PI * k), q.z + .35 * math.sin(PI * min(1, k * 1.2)) - .25 * k * (1 - k))
        LF.rotation_euler = (.5 * math.sin(5 * k) * (1 - k), .7 * math.sin(6 * k) * (1 - k) + .12 * k, .4 * k)
        nm.scale = (1, 1, 1)
        dx = (LF.location.x - .32) * .9
        bu(T, t, lt, b, .32, 2.35, -.1, z=.36, look=(max(-1, min(1, dx)), .3 - .5 * k), wide=.9, brow=.5 - .9 * (k >= 1), tilt=-.08 * (1 - k), arms=(.5 + .3 * k, .5 + .5 * k), blink=lt - 2.0)
        dolly(u, (-.85, -.65, 1.55), (.10, -.25, 1.42), (-.25, 2.3, 1.38), (.08, 2.3, 1.38), 24, (-.04, .05))
        return {}
    return anim


def s_race(S, T):
    """As fast as light: beam and paper bird, neck and neck, race past a banded giant and through the gap between its rings; the bird sweats, the beam does too."""
    P.air("nit40", 1.)
    st = O.stars(1300, 37, 70., 1.2)
    J = S0.planet("sat", 3.0, (4.6, 13, 1.6), 300, 150)
    J.rotation_euler = (.45, .25, 0)
    S0.rings_(J, 4.0, 6.6)
    K.light("SUN", (0, 0, 0), 3.0, (1, .84, .60), .01, (.55, .75, -.30))
    keylight(1.0, (0, 3, 1.2))
    bm = K.tube("bem", [(0, 0, 0)] * 2, .035, glow("s_bem", (1, .70, .28), 5), None)
    hd = ball(glow("s_bhd", (1, .82, .50), 5), None, (0, 0, 0), .11)
    import sea5 as Z5
    HE = K.empty("bhe", (0, 0, 0))
    ey = Z5.eyes(HE, .05, .05, -.09, .06)
    L_ = K.empty("rlt", (0, 0, 0))
    S0.letter(L_, (0, 0, 0), 1.3, 0)
    ey2 = Z5.eyes(L_, .05, .065, -.03, .06)
    ST = [K.tube("stk", [(-.5, 0, 0), (.5, 0, 0)], .006, S0.CREAM(), None, [.1, 1]) for _ in range(16)]
    q = np.random.default_rng(6).random((16, 4))

    def anim(t, lt, u):
        st(t)
        J.rotation_euler.z = .1 * t
        a, b = .30 + .32 * math.sin(2.6 * t), .30 - .32 * math.sin(2.6 * t)
        z1, z2 = 1.52 + .03 * math.sin(9 * t), .95 + .04 * math.sin(8 * t + 1)
        A.pts(bm, [(-6, 3.4, z1), (a, 3.0, z1)])
        hd.location = HE.location = (a, 3.0, z1)
        L_.location, L_.rotation_euler = (b, 2.9, z2), (.10 * math.sin(11 * t), -.18 + .06 * math.sin(13 * t), .25)
        Z5.look(ey, -.2 if a > b else .5, -.8, .05, lt - 1.0, .8)
        Z5.look(ey2, .5, .8 if a > b else .2, .05, lt - 1.5, .8)
        for i, o in enumerate(ST):
            x = 4 - (9 * t * (.7 + .6 * q[i, 0]) + 9 * q[i, 1]) % 9
            o.location = (x, 2 + 3 * q[i, 2], .1 + 2.4 * q[i, 3])
        J.location.x = 5.6 - 4.4 * u
        dolly(u, (.9, -.2, 1.0), (-.6, .05, 1.35), (.25, 3.0, 1.22), (.25, 3.0, 1.22), 25, (-.10, .06))
        return {}
    return anim


def s_web(S, T):
    """Two days for a how-are-you: Burghi has not moved; from the hand piece to his cap, from the cap to the lamp, a spider has built its net; it sits in the middle and knits."""
    st, LS = S0.office(1., seed=27, window=(-2.3, -.05))
    b = S0.burghi()
    ph, H, D = S0.phone(None, (3, 3.3, .86), 1.)
    H.parent = None
    H.location, H.rotation_euler, H.scale = (-.33, 2.02, 1.38), (0, 1.2, .2), (1.3,) * 3
    wb = mat("s_web", (.80, .76, .60), .6, emit=(.8, .76, .6), es=.10)
    c = Vector((-.92, 1.96, 1.62))
    SP = [K.tube("spw", [tuple(c), tuple(c + Vector((r_ * math.cos(a), 0, r_ * math.sin(a))))], .0028, wb, None) for a, r_ in ((.2, .72), (1.05, .62), (1.9, .60), (2.8, .66), (3.7, .60), (4.6, .55), (5.45, .60))]
    AG, RR_ = (.2, 1.05, 1.9, 2.8, 3.7, 4.6, 5.45, .2 + 2 * PI), []
    for k in range(9):
        p = []
        for a0, a1 in zip(AG, AG[1:]):
            r_ = .08 + .055 * k
            for q in (0, .5):
                a = lerp(a0, a1, q)
                rr = r_ * (1 - .10 * math.sin(PI * q))
                p.append(tuple(c + Vector((rr * math.cos(a), 0, rr * math.sin(a)))))
        RR_.append(K.tube("spw", p + [p[0]], .0024, wb, None))
    sd = K.empty("spd", tuple(c + Vector((0, -.04, 0))))
    fu = mat("s_spf", (.16, .075, .030), .9, bump=.7, bscale=60)
    ball(fu, sd, (0, 0, -.05), (.085, .07, .095))
    ball(fu, sd, (0, -.02, .06), .055)
    import sea5 as Z5
    ey = Z5.eyes(sd, .026, .026, -.070, .075)
    LG = [K.tube("spl", [(0, 0, 0)] * 4, .0075, fu, sd) for _ in range(8)]
    for s in (-1, 1):
        K.tube("ndl", [(s * .03, -.10, -.02), (-s * .10, -.13, .08)], .005, O.BRASS(), sd)
    sc = [hb(S0.TOM() if i % 2 else U.SAFF(), sd, (0, -.115, -.05 - .05 * i), (.045, .008, .025), bevel=.004) for i in range(5)]

    def anim(t, lt, u):
        st(t)
        bu(T, t, lt, b, .08, 2.35, .10, z=.40, look=(-.9 * seg(u, .5, .6), .1 + .4 * seg(u, .5, .6)), wide=.2 + .8 * seg(u, .5, .6), brow=-.5 + 1.1 * seg(u, .5, .6), tilt=.12, arms=(1.8, .3), blink=lt - .5)
        for i, l in enumerate(LG):
            s = 1 if i % 2 else -1
            a = -.7 + .5 * (i // 2)
            w_ = .02 * math.sin(16 * t + i) * (i < 2)
            A.pts(l, [(s * .03, 0, .01), (s * .10, -.02, .09 + .10 * a + w_), (s * .16, -.02, .02 + .16 * a + w_), (s * .19, -.01, -.07 + .16 * a)])
        sd.rotation_euler.y = .05 * math.sin(3 * t)
        Z5.look(ey, .2 * math.sin(t), -.5, .026, lt - 1.2, .4)
        for i, o in enumerate(sc):
            o.scale.x = o.scale.x
        dolly(u, (-1.55, -.10, 1.62), (-.45, -.45, 1.45), (-.75, 2.0, 1.55), (-.32, 2.1, 1.45), 25, (-.05, .05))
        return {}
    return anim


def s_car(S, T):
    """By car: a road of planks with a dashed line through the stars to a point; Ziad at the wheel of a small rust car, a suitcase mountain on its roof; a sign tells how far; beside them a snail on the same road gets a look."""
    P.air("nit40", 1.05)
    st = O.stars(1200, 41, 70., 1.2)
    n = 60
    K.mesh("rod", [(x, 1.5 * j - 4, .5 * math.sin(.09 * j) - .5 * math.sin(0) - .0025 * j * j * .1) for j in range(n) for x in (-1.25, 1.25)], OK.grid(2, n), mat("s_rod", (.075, .062, .040), .8, bump=.4, bscale=12), None)
    DS = [hb(S0.CREAM(), None, (0, 0, -9), (.05, .34, .004), bevel=0) for _ in range(26)]
    keylight(1.4, (0, 3.2, .8))
    C_ = K.empty("car", (0, 0, 0))
    rd = mat("s_car", (.48, .15, .035), .3, coat=1.)
    hb(rd, C_, (0, 0, .34), (.52, .86, .17), bevel=.10)
    hb(rd, C_, (0, .12, .62), (.44, .06, .15), (.35, 0, 0), .03)
    hb(S0.CREAM(), C_, (0, -.90, .30), (.40, .03, .05), bevel=.02)
    ll = glow("s_hdl", (1, .80, .48), 4)
    W_ = []
    for s in (-1, 1):
        ball(ll, C_, (s * .34, -.86, .42), (.085, .05, .085))
        ring(O.BRASS(), C_, (s * .34, -.89, .42), .088, .014, (PI / 2, 0, 0))
        for y in (-.55, .55):
            W_.append(ring(Q.RUBBER(), C_, (s * .50, y, .20), .15, .058, (0, PI / 2, 0)))
            cyl(S0.CREAM(), C_, (s * .53, y, .20), .09, .05, (0, PI / 2, 0), 40)
    z = S0.ziad((0, 3.0, 0), 0)
    wh = K.empty("swh", (0, -.02, .80), C_)
    ring(S0.INK(), wh, (0, 0, 0), .15, .014, (1.2, 0, 0))
    r = random.Random(5)
    for i in range(9):
        m = (S0.LEATHER(), S0.TOM(), mat("s_c3", (.090, .20, .10), .6), S0.PAPER(1))[i % 4]
        hb(m, C_, (.10 * r.uniform(-1, 1), .72 + .05 * r.uniform(-1, 1), .56 + .17 * i), (r.uniform(.20, .38), .20, .080), (0, .05 * r.uniform(-1, 1), .2 * r.uniform(-1, 1)), .03)
    sg = K.empty("sgn", (1.55, 3.9, 0))
    cyl(S0.WALN(0), sg, (0, 0, .55), .035, 1.5)
    hb(S0.PAPER(1), sg, (0, -.03, 1.20), (.52, .02, .21), bevel=.02)
    U.number("30 000", .24, S0.INK(), sg, (0, -.055, 1.19))
    sn = R.snail(.42, 1, (-1.0, 2.5, 0))

    def anim(t, lt, u):
        st(t)
        bp = .02 * abs(math.sin(8 * t))
        C_.location, C_.rotation_euler = (.0, 3.0, bp), (.012 * math.sin(9 * t), .015 * math.sin(7 * t), 0)
        for w_ in W_:
            w_.rotation_euler.x = -9 * t
        zi(T, t, z, (.15, -.40, 1.10 + bp, .5, .3), (-.15, -.40, 1.10 + bp, .5, .3), 1, yaw=-.35 * seg(u, .55, .7), pitch=.02, brows=.4, blink=lt - 1.2)
        z.location = (0, 3.12, -.34 + bp)
        for i, o in enumerate(DS):
            y = 34 - (4.5 * t + 1.5 * i) % 39
            j = (y + 4) / 1.5
            o.location = (0, y, .5 * math.sin(.09 * j) - .00025 * j * j + .006)
        sg.location = (1.62, 9 - 6.5 * ease(seg(u, .05, .9)), 0)
        dolly(u, (1.05, -1.3, .75), (-1.15, -.9, 1.15), (0, 3.0, .85), (0, 3.0, 1.10), 23, (.05, -.06))
        return {}
    return anim


def s_sandwich(S, T):
    """Provisions: a sandwich as tall as the pigeonholes, floor by floor; Burghi on a ladder puts the last olive on top, the tower leans, he holds it with his nose."""
    st, LS = S0.office(1.05, seed=29)
    b = S0.burghi()
    E = K.empty("swc", (.55, 2.45, 0))
    r = random.Random(8)
    cols = [("brd", (.62, .36, .12), .10), ("let", (.17, .34, .055), .03), ("tmt", (.60, .10, .022), .045), ("chs", (.86, .56, .060), .03), ("brd", (.62, .36, .12), .06), ("cuc", (.36, .46, .14), .035), ("mt", (.42, .16, .070), .05), ("chs", (.86, .56, .060), .03)]
    z, LV = 0, []
    for i in range(27):
        nm, c, h = cols[i % 8]
        m = mat("s_f" + nm, c, .7, bump=.5, bscale=26 if nm == "brd" else 12)
        R_ = .40 + .03 * r.random() + (.05 if nm in ("let", "chs") else 0)
        o = V.lathe("swc", [(0, 0), (R_ * .96, 0), (R_, h * .3), (R_, h * .7), (R_ * .95, h), (0, h * 1.04)], m, E, n=60, wave=.05 if nm == "let" else 0., k=11)
        LV.append((o, z))
        z += h
    tp = K.empty("tpk", (0, 0, z), E)
    cyl(S0.WALN(2), tp, (0, 0, .22), .010, .50)
    ball(mat("s_olv", (.20, .25, .050), .3, coat=.8), tp, (0, 0, .10), (.075, .075, .095))
    hb(S0.TOM(), tp, (.10, 0, .40), (.09, .004, .055), bevel=0)
    O.ladder((-.35, 2.5, 0), 2.5, .12)

    def anim(t, lt, u):
        st(t)
        le = .10 * math.sin(2.1 * t) + .16 * seg(u, .6, .9)
        for i, (o, zz) in enumerate(LV):
            k = zz / z
            o.location = (-le * k * k * 1.2, .02 * math.sin(3 * t + i) * k, zz)
            o.rotation_euler = (0, -le * k * .8, .3 * i)
        tp.location, tp.rotation_euler = (-le * 1.2, 0, z), (0, -le * .8, 0)
        bu(T, t, lt, b, -.42, 2.30, -.35, z=.78, look=(.6, .35), wide=1., brow=.6, tilt=-.05 - .3 * le, arms=(.7, 1.7 + .12 * math.sin(8 * t)), blink=lt - 1.0)
        dolly(u, (-1.2, -1.3, .35), (.75, -.95, 1.55), (.15, 2.4, 1.0), (.02, 2.4, 1.45), 22, (-.08, .05))
        return {}
    return anim


def s_answer(S, T):
    """It rings! The telephone jumps on the desk, hammer on both bells; Ziad catches it in the air, listens, holds the hand piece out to us: hmmmm."""
    st, LS = S0.office(1.05, seed=33)
    C_, bl = S0.counter((0, 1.75, 0), 2.6)
    z = S0.ziad((.18, 2.35, 0), 0)
    ph, H, D = S0.phone(None, (-.35, 1.65, .86), 1.35)
    H.parent = None
    RG = [K.tube("hrg", [(math.cos(a), math.sin(a), 0) for a in np.linspace(0, 2 * PI, 50)], .012, glow("s_hq%d" % i, (1, .66, .26), 1.2), None) for i in range(5)]

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .20, .30))
        o = ease(seg(u, .62, .74))
        j = (1 - k) * (lt > .05)
        ph.location.z = .86 + .05 * abs(math.sin(17 * t)) * j
        ph.rotation_euler = (0, .10 * math.sin(34 * t) * j, .06 * math.sin(23 * t) * j)
        p = Vector((-.35, 1.65, .86 + .33 + .10 * abs(math.sin(17 * t)) * j)).lerp(Vector((-.02, 2.05, 1.62)), k).lerp(Vector((-.10, 1.30, 1.42)), o)
        H.location, H.scale = p, (1.35,) * 3
        H.rotation_euler = (1.0 * o, .25 * math.sin(30 * t) * j - 1.3 * k * (1 - o), .2 * o)
        zi(T, t, z, (.42, -.34, 1.12 + .08 * math.sin(4 * t), .8, .2), (lerp(-.26, -.20, o), lerp(-.34, -.86, o), lerp(1.10, 1.36, o) + .3 * k * (1 - o), .4, .2), ease(seg(lt, .1, .35)), yaw=-.12 * k, pitch=.05, tilt=.10 * k * (1 - o), brows=.8, blink=lt - 1.5)
        for i, q in enumerate(RG):
            f = (1.3 * t + i / 5) % 1
            r_ = .05 + .30 * f
            q.location, q.scale, q.rotation_euler = (p.x - .10 - .3 * f, p.y - .20 - .55 * f, p.z + .02), (r_,) * 3, (PI / 2, 0, -.4)
            OK.ES(q.data.materials[0], 1.5 * o * math.sin(PI * f) + .01)
            q.hide_render = o < .5
        dolly(u, (-.85, -.55, 1.25), (.35, -.70, 1.45), (-.15, 1.8, 1.15), (.05, 2.0, 1.40), 24, (-.06, .05))
        return {}
    return anim
