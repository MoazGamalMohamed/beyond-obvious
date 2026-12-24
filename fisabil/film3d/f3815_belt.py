"""FILM 38, scene 15: the belt.

Lines: 0 Z some days later his new suit had become hard | 1 B and the glove? | 2 Z try it yourself! | 3 B no! thank you! I'm an announcer, not a boxer! | 4 Z so... whose is the golden belt? | 5 B his who won without a punch... Pepper! | 6 Z the strong one is not he who always strikes | 7 B but he who does not blink! wait... what's this sound? | 8 Z that's the glass of the camera! follow us. in the next film, a whole lake vanishes into one hole! | 9 B a lake that vanishes?! and who pulled the plug?!"""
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
    import punch as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from punch import GUARD, SPREAD, Champ, jab, key, water
    from rogue import GOLD, IRON, RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_hard)), dict(t0=w(1) - .3, f=live(s_glove)), dict(t0=w(2) - .3, f=live(s_try)), dict(t0=w(3) - .3, f=live(s_no)),
            dict(t0=w(4) - .3, f=live(s_whose)), dict(t0=w(5) - .3, f=live(s_pepper)), dict(t0=w(6) - .3, f=live(s_strong)), dict(t0=w(7) - .3, f=live(s_sound)),
            dict(t0=w(8) - .3, f=live(s_next)), dict(t0=w(9) - .3, f=live(s_plug))]


def gala(seed=1, n=70, look="day38", k=1.05, lamps=True):
    """The colosseum in the morning sun."""
    bb = water(look, k, seed=seed)
    R.floor(seed=seed)
    ar = R.arena((0, 3.0, 0), 1.55, lamps, 14, seed)
    cr = R.stands(n, 4.6, seed)
    R.reef(26, ((-9, 9), (8.2, 12), .2), seed, (1.2, 2.6))
    key(.72, (0, 2.9, .8))

    def f(t, joy=.3):
        bb(t)
        ar(t)
        cr(t, joy)
    return f


def s_hard(S, T):
    """Some days later: sun wanders over the reef; on a stone the champion; from tail to head runs colour through him: pale turns green, orange edges light, the gloves go red."""
    bb = water("day38", 1.1, seed=1)
    R.floor(seed=1)
    R.rock((.42, 2.55, .02), (1.05, .8, .24), 6)
    R.reef(44, ((-7, 7), (4.6, 9), 0), 1, (.8, 2.))
    key(1.05, (.2, 2.4, .6))
    a, b_ = Champ("soft", 1.25), Champ("champ", 1.25)
    a.ph = b_.ph = 1.
    N = len(a.fr) + len(a.bk) + 2
    z = R.ziad((-1.35, 2.9, 0), .45)

    def parts(c):
        """From the tail to the fists."""
        L = [list(e.children_recursive) for e in reversed(c.bk)]
        L += [list(e.children_recursive) for e in c.fr]
        L.append([o for o, _, _ in c.lg])
        L.append([x for u_, f_, cl, _, sd in c.ar for x in (u_, f_, sd, *cl.children)])
        return L
    PA, PB = parts(a), parts(b_)
    D = R.W.Dots(60, (1, .84, .42), .9, "glm")
    q = np.random.default_rng(2).normal(size=(60, 3))

    def anim(t, lt, u):
        bb(t)
        k = seg(u, .22, .78) * (N + .5)
        for c in (a, b_):
            c.pose(t, (.42, 2.45, .24), -.95 + .4 * u, rear=.50, curl=.1, wide=lerp(.7, .85, u), look=(-.2, .1), fists=GUARD if u > .8 else ((-.17, -.13, -.06), (.17, -.13, -.06)), jelly=.35 * (u < .3), blink=lt - 2.6)
        for i, (p, r) in enumerate(zip(PA, PB)):
            for o in p:
                o.hide_render = k > i + .5
            for o in r:
                o.hide_render = k <= i + .5
        i = int(min(len(b_.bk) + len(b_.fr) - 1, max(0, k)))
        e = (list(reversed(b_.bk)) + b_.fr)[i]
        m = b_.E.matrix_basis @ e.location
        D.set(np.array(m) + q * .13, .008 * (0 < k < N) * np.abs(q[:, 0]))
        zi(T, t, z, (.56, -.26, 1.15, .5, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .2)), yaw=.42, brows=.8, blink=lt - 1.8)
        dolly(u, (-.35, -.45, 1.0), (.25, -.20, .92), (-.05, 2.6, .75), (.12, 2.6, .75), 23, (-.05, .05))
        return {}
    return anim


def s_glove(S, T):
    """And the glove? Burghi, who comes up from below into the picture, looks at the two red gloves left and right of his face; they click together: a spark."""
    f = gala(2, 40)
    b = R.burghi()
    c = Champ("champ", 1.7)
    fs = R.flash()

    def anim(t, lt, u):
        f(t, .3)
        k = ease(seg(u, .45, .60))
        q = abs(math.sin(9 * t)) if u > .60 else 0
        c.pose(t, (.48, 3.10, .06), -.12, rear=.70, curl=.1, wide=.6, brow=.7, look=(-.3, -.1), fists=((lerp(-.16, -.075 - .04 * q, k), -.20, .04), (lerp(.16, .075 + .04 * q, k), -.20, .04)), blink=lt - 1.1)
        fs((.40, 2.55, .95), seg(u, .60, .72), .4)
        bu(T, t, lt, b, -.55, 2.45, -.55, z=lerp(-.5, .08, ease(seg(u, 0, .25))), look=(.8, .2), wide=1.3, brow=.4, tilt=-.10, arms=(.9, 1.2), blink=lt - .6)
        dolly(u, (.25, -.25, 1.10), (.05, -.05, 1.08), (.05, 2.7, .95), (.05, 2.7, .95), 24, (.04, -.04))
        return {}
    return anim


def s_try(S, T):
    """Try it yourself! Ziad pushes a big gong of iron, a kettle and a melon towards the champion: bang, bang, splash: three times he hits; seeds in the air."""
    f = gala(3, 44)
    z = R.ziad((-1.05, 3.05, .08), .45)
    c = Champ("champ", 1.05)
    ml = ball(mat("p_mel", (.10, .30, .05), .3, coat=.6, col2=(.36, .48, .10), cscale=7.), None, (0, 0, 0), (.21, .19, .19))
    q = random.Random(4)
    PC = [(ball(mat("p_mlr", (.86, .20, .04), .5, sss=.2) if i % 3 else O.INK(), None, (0, 0, -9), (.055, .035, .045) if i % 3 else (.014, .010, .020)), Vector((q.uniform(-.8, 1.4), q.uniform(-.9, .3), q.uniform(.2, 1.4)))) for i in range(46)]
    cyl(O.WOOD(1), None, (.98, 2.65, .28), .16, .42, bevel=.02)

    def anim(t, lt, u):
        f(t, .5)
        h = .45
        g = max(0, u - h) * 2.2
        p = math.exp(-9 * (u - h)) if u > h else ease(seg(u, h - .03, h))
        c.pose(t, (.22, 2.60, .08), PI / 2, rear=.55, curl=.1, wide=.6, brow=.8, fists=jab(p, 1, .42), blink=lt - .6)
        ml.location = (.98, 2.62, .66) if u < h else (0, 0, -9)
        for o, v in PC:
            o.location = Vector((.98, 2.60, .68)) + v * g * 1.4 + Vector((0, 0, -2.2 * g * g)) if g > 0 else (0, 0, -9)
            if g > 0 and o.location.z < .09:
                o.location.z = .09
        zi(T, t, z, (.58, -.28, 1.10, .7, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .0, .15)), yaw=.42, brows=.9, blink=lt - 1.)
        dolly(u, (-.20, -.55, 1.10), (.20, -.45, 1.05), (-.02, 2.7, .82), (.08, 2.7, .82), 23, (-.05, .05))
        return {}
    return anim


def s_no(S, T):
    """No, thank you! Burghi in gloves and helmet; throws them off, helmet and all; he clutches the microphone, hides behind it: it is much thinner than he."""
    f = gala(4, 50)
    b = R.burghi()
    mc = U.mic((.12, 2.32, .08), .98, .95)
    gm = [ball(mat("p_glv", (.60, .035, .010), .32, coat=.9), None, (0, 0, 0), (.10, .11, .12)) for _ in (0, 1)]
    c = Champ("champ", .9)

    def anim(t, lt, u):
        f(t, .5)
        k = seg(u, .02, .30)
        for i, o in enumerate(gm):
            s = -1 if i == 0 else 1
            o.location = (-.10 + s * (.42 + 1.3 * k), 2.2 - .4 * k, max(.12, .95 + 1.9 * k - 3.4 * k * k))
            o.rotation_euler = (5 * k, 4 * k * s, 0)
        q = ease(seg(u, .32, .45))
        bu(T, t, lt, b, lerp(-.10, .10, q), lerp(2.55, 2.75, q), .06 * math.sin(3 * t), z=.08, look=(.7 * math.sin(2.5 * t), -.1), wide=1.4, brow=-.9, tilt=.16 * math.sin(3 * t), nod=.05, arms=(1.4 + .5 * (1 - q), 1.4 + .5 * (1 - q)), shake=.4 * q, blink=lt - 2.)
        assert mc
        c.pose(t, (1.15, 3.15, .08), -.45, rear=.65, curl=.1, wide=.7, look=(-.5, .2), nod=.06 * math.sin(7 * t), fists=GUARD, blink=lt - 1.3)
        dolly(u, (-.35, -.45, 1.10), (.10, -.35, 1.12), (.05, 2.8, .98), (.12, 2.8, 1.0), 23, (.05, -.05))
        return {}
    return anim


def buckle(E, s=1.):
    """The golden belt: a strap, a great plate with a fist, two small plates."""
    lt = mat("p_lea", (.16, .055, .018), .6, bump=.3, bscale=40)
    n = 41
    v = []
    for i in range(n):
        x = -.70 + 1.40 * i / (n - 1)
        for z in (-.075, .075):
            v.append((x * s, (.30 * (x / .7) ** 2) * s, z * s))
    K.mesh("blt", v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], lt, E).modifiers.new("t", "SOLIDIFY").thickness = .02 * s
    cyl(R.GOLD(), E, (0, -.03 * s, 0), .20 * s, .035 * s, (PI / 2, 0, 0), bevel=.010, n=70)
    ring(R.GOLD(), E, (0, -.05 * s, 0), .175 * s, .012 * s, (PI / 2, 0, 0))
    ball(mat("p_ggchamp", (.62, .050, .010), .22, coat=1., sss=.06), E, (0, -.06 * s, 0), (.095 * s, .05 * s, .095 * s))
    for i in range(12):
        a = PI * i / 6
        ball(mat("p_jwl", (.16, .44, .08), .08, coat=1., emit=(.2, .5, .08), es=.15), E, (.145 * s * math.cos(a), -.052 * s, .145 * s * math.sin(a)), (.013 * s,) * 3)
    for q in (-1, 1):
        cyl(R.GOLD(), E, (q * .37 * s, .055 * s, 0), .090 * s, .03 * s, (PI / 2, 0, q * .3), bevel=.008, n=50)


def s_whose(S, T):
    """Whose is the golden belt? Two small crabs carry a cushion through the ring; on it the belt; Ziad lifts it: gold light runs over all faces."""
    f = gala(5, 70, "lag38", 1.1)
    z = R.ziad((.0, 2.85, .08), 0)
    E = K.empty("blt", (0, 0, 0))
    buckle(E, .95)
    cu = box(mat("p_cus", (.60, .28, .040), .8, bump=.3, bscale=30), None, (0, 0, 0), (.80, .42, .12), bevel=.05)
    CB = [AQ.crab(None, (.86, .30, .035), 1.05) for _ in (0, 1)]
    L = K.light("POINT", (0, 1.8, 1.7), 8, (1, .78, .36), .15)

    def anim(t, lt, u):
        f(t, .3 + .6 * (u > .6))
        k = ease(seg(u, .0, .35))
        x = lerp(-1.9, 0, k)
        cu.location = (x, 2.25, .40)
        for i, (e, mv) in enumerate(CB):
            e.location = (x + (-.28, .28)[i], 2.25, .08 + .02 * abs(math.sin(10 * t + i)) * (k < 1))
            mv(t, .9, 2 if k < 1 else .3)
        g = ease(seg(u, .42, .70))
        E.location, E.rotation_euler = (lerp(x, 0, g), lerp(2.2, 2.18, g), lerp(.55, 1.62, g)), (-.10, .05 * math.sin(2 * t), 0)
        L.location.z, L.data.energy = 1.0 + .8 * g, 4 + 16 * g
        zi(T, t, z, (.44, -.40, lerp(1.0, 1.56, g), .4, .1), (-.44, -.40, lerp(1.0, 1.56, g), .4, .1), ease(seg(u, .30, .45)), yaw=.15 * math.sin(1.5 * t), brows=.9, blink=lt - 1.4)
        dolly(u, (.45, -.85, 1.0), (.0, -.95, 1.25), (0, 3.0, .92), (0, 3.0, 1.15), 22, (.06, -.05))
        return {}
    return anim


def s_pepper(S, T):
    """Pepper! He stands in the ring, belt round him, arms up; his wife with the eggs' empty cradle beside; Burghi shouts, all the glass babies whirl up like sparks; gold leaves."""
    f = gala(6, 90, "lag38", 1.15)
    c, w = Champ("champ", 1.45, belt=True), Champ("wife", 1.05)
    b = R.burghi()
    mc = U.mic((0, 0, 0), .98, .95)
    q = random.Random(4)
    CF = [box(mat("p_cf%d" % (i % 3), ((.92, .58, .10), (.82, .24, .03), (.36, .46, .07))[i % 3], .4, .3), None, (0, 0, -9), (.05, .004, .032), bevel=0) for i in range(120)]
    X = [(q.uniform(-3, 3), q.uniform(1.6, 4.6), q.random(), q.uniform(.7, 1.3)) for _ in CF]

    def anim(t, lt, u):
        h = seg(t, T.lines[5]["words"][-1]["t0"] - .1, T.lines[5]["words"][-1]["t0"] + .35)
        f(t, .3 + 1.1 * h)
        for i, (o, (x, y, r, v)) in enumerate(zip(CF, X)):
            o.location = (x + .15 * math.sin(2 * t + 9 * r), y, 3.6 - (3.6 * r + .8 * v * lt) % 3.6) if h > 0 else (0, 0, -9)
            o.rotation_euler = (3 * t * v + i, 2 * t + i, i)
        g = ease(h)
        c.pose(t, (.42, 2.95, .08), .15 * math.sin(2 * t), rear=.6 + .4 * g, curl=.1 + .4 * g, wide=.8, brow=.5, look=(-.2, .2), fists=tuple(tuple(lerp(a, d, g) for a, d in zip(p, r)) for p, r in zip(GUARD, SPREAD)), blink=lt - 1.3)
        w.pose(t, (1.32, 3.25, .08), -.35, rear=.6, curl=.1, wide=.8, look=(-.6, .3), fists=((-.05 - .1 * abs(math.sin(8 * t)), -.2, .1), (.05 + .1 * abs(math.sin(8 * t)), -.2, .1)), blink=lt - 2.)
        bu(T, t, lt, b, -.85, 2.65, -.25, z=.08 + .08 * abs(math.sin(5 * t)) * g, look=(.7, .2), wide=1.2, brow=1., tilt=.08 * math.sin(4 * t), arms=(1.3 + 1.2 * g, 1.6), blink=lt - 1.6)
        mc.location = (-.62, 2.25, .06)
        dolly(u, (.55, -.95, .75), (-.05, -1.25, 1.0), (-.05, 3.0, .95), (.02, 3.0, 1.0), 21, (-.06, .06))
        return {}
    return anim


def s_strong(S, T):
    """The strong one is not he who always strikes: evening; on the edge of the ring Ziad and Pepper side by side, seen a little from below; he lets a small fish swim over his open glove."""
    bb = water("lag38", 1.0, seed=7)
    R.floor(seed=7)
    R.reef(44, ((-7, 7), (4.8, 9), 0), 7, (.9, 2.))
    key(.95, (0, 2.4, .9))
    z = R.ziad((-.62, 2.60, 0), .20)
    R.rock((.62, 2.6, .0), (.75, .55, .55), 5)
    c = Champ("champ", 1.05, belt=True)
    fs, mv = AQ.fish(None, (.92, .60, .06), (.50, .16, .02), .55, 3)

    def anim(t, lt, u):
        bb(t)
        a = 1.3 * t
        fs.location = (.42 + .22 * math.cos(a), 2.02 + .10 * math.sin(a), 1.12 + .04 * math.sin(2 * t))
        fs.rotation_euler = (0, 0, 0 if math.sin(a) > 0 else PI)
        mv(t)
        c.pose(t, (.62, 2.50, .53), -.25, rear=.6, curl=.1, wide=.6, look=(-.4 + .3 * math.cos(a), .1), fists=((-.18, -.26, -.06), (.14, -.15, -.06)), blink=lt - 2.2)
        zi(T, t, z, (.42, -.30, 1.15 + .04 * math.sin(1.6 * t), .6, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .25)), yaw=.15, brows=.4, blink=lt - 1.7)
        dolly(u, (.15, -.45, .85), (-.02, -.15, .98), (.02, 2.5, .98), (.0, 2.5, 1.05), 24, (.04, -.04))
        return {}
    return anim


def s_sound(S, T):
    """But he who doesn't blink! ... what's this sound? Burghi and Pepper stare at each other: who blinks first; crick; both turn their eyes to us: in the lower corner of the picture a crack begins to grow."""
    f = gala(8, 40, "lag38", 1.05)
    b = R.burghi()
    c = Champ("champ", 1.35, belt=True)
    CK = [K.tube("crk", [(0, 0, 0)] * 5, .0011, mat("p_crk", (.98, .95, .80), .3, emit=(1, .95, .75), es=.35), None, [1.4, 1.2, 1, .7, .4]) for _ in range(5)]
    q = random.Random(3)
    AN = [(q.uniform(.1, 1.5), [q.uniform(-.25, .25) for _ in range(5)]) for _ in CK]

    def anim(t, lt, u):
        f(t, .2)
        g = ease(seg(u, .60, .70))
        c.pose(t, (.62, 2.75, .08), lerp(-1.0, -.10, g), rear=.65, curl=.1, wide=1.0, look=(0, .1), fists=GUARD, blink=9)
        bu(T, t, lt, b, -.52, 2.60, lerp(-.95, -.02, g), z=.08, look=(.7 * (1 - g), -.2 * g), wide=1.5, brow=.6 - 1.2 * g, tilt=.03 * math.sin(9 * t), arms=(.8, .8 + .8 * g), blink=9)
        p, tg = l3((.05, -.55, 1.08), (.02, -.35, 1.08), u), l3((.05, 2.7, .98), (.05, 2.7, .98), u)
        cam(p, tg, 24)
        k = ease(seg(u, .55, 1.0))
        o0 = Vector(p) + Vector((-.17, .30, -.105))
        for o, (a, w) in zip(CK, AN):
            r = [Vector((.155 * k * i / 4 * math.cos(a + w[i] * .6) + .0, 0, .115 * k * i / 4 * math.sin(a + w[i]))) for i in range(5)]
            A.pts(o, [o0 + x for x in r] if k > 0 else [Vector((0, 0, -9))] * 5)
        return {}
    return anim


def whirl(at, r=1.5, seed=1):
    """A lake with a hole in it: the water turns, sinks into a funnel. f(t, open 0..1)."""
    n = 170
    q = np.linspace(-1, 1, n)
    X, Y = np.meshgrid(at[0] + 11 * np.sign(q) * np.abs(q) ** 1.6, at[1] + 11 * np.sign(q) * np.abs(q) ** 1.6)
    m = K.mesh("lke", np.stack([X, Y, 0 * X], -1).reshape(-1, 3), OK.grid(n, n), mat("p_lke", (.035, .20, .13), .06, coat=1.))
    fm = mat("p_foa", (.86, .84, .66), .7)
    FO = [K.tube("foa", [(0, 0, 0)] * 14, .020, fm, None, [.3, 1, 1.3, 1, .3]) for _ in range(9)]
    d, a = np.hypot(X - at[0], Y - at[1]), np.arctan2(Y - at[1], X - at[0])

    def hgt(d, a, t, k):
        return -k * 1.9 * np.exp(-(d / (.42 * r)) ** 1.1) + .035 * k * np.sin(3 * a + 5 * np.log(d + .15) + 5 * t) * np.exp(-d / (1.4 * r)) + .015 * np.sin(2.1 * d - 2 * t)

    def f(t, k=1.):
        A.put(m, np.stack([X, Y, at[2] + hgt(d, a, t, k)], -1).reshape(-1, 3))
        for i, o in enumerate(FO):
            p = []
            for j in range(14):
                e = r * (.16 + .085 * j + .02 * (i % 3))
                b = 2 * PI * i / 9 - 2.2 * math.log(e / r + .12) - 1.9 * t
                p.append((at[0] + e * math.cos(b), at[1] + e * math.sin(b), at[2] + float(hgt(np.float64(e), np.float64(b), t, k)) + .012 - 3 * (k < .05)))
            A.pts(o, p)
    f.h = lambda e, b, t, k: at[2] + float(hgt(np.float64(e), np.float64(b), t, k))
    return f


def shore(look, k=1., far=(.34, .17, .070)):
    P.air(look, k)
    for i in range(8):
        R.rock((-15 + 4.4 * i, 19 + 2 * (i % 2), -.3), (4.2, 2.2, 2.0 + .8 * (i % 3)), i, (.12, .13, .045), (.20, .22, .060), rough=.25)
    K.light("AREA", (-2.6, -2.6, 3.2), 170, (1, .84, .56), 1.6, (0, 2.6, .9)).visible_glossy = False


def s_next(S, T):
    """That's the glass of the camera! Ziad laughs, wipes the pane; behind him the sea is gone: he stands on a wooden pier by a still lake under a gold sky; far out the water begins to turn; a funnel opens; a red boat runs round and round, down."""
    shore("gol38")
    W_ = whirl((1.25, 6.3, .10), 1.9)
    for i in range(9):
        box(O.WOOD(i % 2), None, (-.75, 1.35 + .29 * i, .22), (1.9, .27, .06), bevel=.012)
    for x in (-1.6, .1):
        for y in (1.6, 3.6):
            cyl(O.WOOD(1), None, (x, y, .15), .07, .75, bevel=.02)
    bt = K.empty("bot", (0, 0, 0))
    K.keep(K.prim("uv_sphere", "hul", mat("p_hul", (.78, .13, .025), .3, coat=.8), bt, scale=(.44, .20, .20), segments=50, ring_count=30), lambda c: c.z < .05)
    box(mat("p_cab", (.90, .78, .50), .5), bt, (-.08, 0, .12), (.24, .20, .22), bevel=.03)
    cyl(mat("p_chm", (.92, .58, .08), .4), bt, (-.10, 0, .30), .045, .18, bevel=.01)
    z = R.ziad((-.80, 2.45, .25), .15)
    CK = [K.tube("crk", [(0, 0, 0)] * 4, .0011, mat("p_crk", (.98, .95, .80), .3, emit=(1, .95, .75), es=.35), None, [1.4, 1.2, .9, .4]) for _ in range(7)]

    def anim(t, lt, u):
        k = ease(seg(u, .38, .70))
        W_(t, max(.03, k))
        e, b = 1.9 * lerp(1.15, .50, seg(u, .45, 1.)), .6 - 1.9 * lt * (1 + .8 * u)
        z_ = W_.h(e, b, t, k)
        bt.location = (1.25 + e * math.cos(b), 6.3 + e * math.sin(b), z_ + .10)
        bt.rotation_euler = (-.30 * k * math.cos(0), .10 * math.sin(3 * t), b - PI / 2)
        zi(T, t, z, (.56, -.24, lerp(1.35, 1.15, u), .4, .1), (-.38, -.24, 1.05, .8, .1), ease(seg(u, .04, .16)), yaw=lerp(.0, .35, seg(u, .4, .5)), brows=.9, blink=lt - 2.4)
        p, tg = l3((.35, -.75, 1.45), (-.05, -.95, 1.75), u), l3((-.05, 3.0, 1.15), (.10, 3.0, 1.10), u)
        cam(p, tg, 22)
        w = 1 - ease(seg(u, .14, .30))
        o0 = Vector(p) + Vector((-.17, .30, -.105))
        for i, o in enumerate(CK):
            a = .05 + .25 * i
            A.pts(o, [o0 + Vector((.05 * j * math.cos(a + .2 * math.sin(3 * j + i)), 0, .038 * j * math.sin(a + .2 * math.sin(3 * j + i)))) for j in range(4)] if w > .01 else [Vector((0, 0, -9))] * 4)
        return {}
    return anim


def s_plug(S, T):
    """A lake that vanishes? Who pulled the plug? Dusk; Burghi on the pier holds a chain; at its end a bath plug as big as a table; he looks at the plug, at the whirl behind him, at us; and hides it behind his back."""
    shore("dus38", 1.1)
    K.light("AREA", (3.0, 4.6, 2.8), 90, (1, .62, .26), 1.4, (0, 2.6, .9)).visible_glossy = False
    W_ = whirl((.95, 5.6, .10), 1.8, 2)
    for i in range(9):
        box(O.WOOD(i % 2), None, (-.2, 1.35 + .29 * i, .22), (3.0, .27, .06), bevel=.012)
    b = R.burghi()
    E = K.empty("plg", (0, 0, 0))
    V.lathe("plg", [(0, -.10), (.26, -.10), (.33, .04), (.40, .05), (.40, .11), (.10, .13), (0, .13)], mat("p_plg", (.10, .11, .08), .45, coat=.5), E, n=70)
    ring(R.GOLD(), E, (0, 0, .19), .07, .018, (PI / 2, 0, 0))
    CH = [ring(R.GOLD(), None, (0, 0, -9), .040, .012, (0, 0, 0)) for _ in range(15)]

    def anim(t, lt, u):
        W_(t, 1.)
        g = ease(seg(u, .66, .88))
        q = Vector((lerp(.50, -.30, g), lerp(1.92, 2.75, g), lerp(.62, .72, g) + .02 * math.sin(2 * t)))
        E.location, E.rotation_euler = q, (1.15 - .2 * g, .12 * math.sin(2.2 * t) * (1 - g), .1)
        h = Vector((lerp(.05, -.02, g), 2.10, lerp(1.28, .92, g)))
        for i, o in enumerate(CH):
            k = (i + .5) / 15
            o.location = (q + Vector((0, -.05, .16))).lerp(h, k) - Vector((0, 0, .10 * math.sin(PI * k)))
            o.rotation_euler = (PI / 2 * (i % 2), .3, .8 * i)
        a = seg(u, .0, .3)
        bu(T, t, lt, b, -.30, 2.35, lerp(-.35, 0, g) + .7 * math.sin(PI * seg(u, .30, .62)), z=.27, look=(.7 * (1 - g), -.5 * (1 - a) + .1), wide=1.1 + .5 * (u > .3), brow=lerp(.6, -.9, a), tilt=.06 * math.sin(9 * t) * g, arms=(.8 + .2 * g, 1.75 - .8 * g), blink=lt - 2.2)
        dolly(u, (.30, -.85, 1.30), (.02, -.65, 1.35), (.05, 2.8, 1.02), (.05, 2.8, 1.05), 22, (.05, -.04))
        return {}
    return anim
