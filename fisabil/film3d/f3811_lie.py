"""FILM 38, scene 11: the great lie.

Lines: 0 Z two ways lie before him. he flees, and loses his house | 1 B or what? | 2 Z or he lies! | 3 B lie to Volcano?! this is madness! | 4 Z watch! he lifts his arms, as if he would strike | 5 B don't blink, Pepper! don't blink! | 6 Z all the neighbours remember his old punches | 7 B Volcano comes nearer! Volcano stops! Volcano... | 8 Z goes back home! | 9 B he won! he won without one punch!"""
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
SOURCES = [(0, 0, "UC Berkeley"), (4, 4, "UC Berkeley"), (6, 6, "UC Berkeley")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_ways)), dict(t0=w(1) - .3, f=live(s_or)), dict(t0=w(2) - .3, f=live(s_lie)), dict(t0=w(3) - .3, f=live(s_mad)),
            dict(t0=w(4) - .3, f=live(s_arms)), dict(t0=w(5) - .3, f=live(s_blink)), dict(t0=w(6) - .3, f=live(s_memory)), dict(t0=w(7) - .3, f=live(s_near)),
            dict(t0=w(8) - .3, f=live(s_goes)), dict(t0=w(9) - .3, f=live(s_won))]


def front(seed=1, look="nit38", k=1.5, n=40, at=(.2, 4.0, 0), s=1.25, lamps=True):
    """The square before the shell door at night; fish behind the rocks hold their breath; two amber lamps."""
    bb = water(look, k, seed=seed)
    R.floor(seed=seed)
    d = R.burrow(at, s, 0)
    R.reef(24, ((-7, 7), (6.2, 10), 0), seed, (.9, 2.))
    cr = R.crowd(lambda i, r: ((lambda g: (at[0] + 3.0 * math.sin(g), at[1] + 2.2 - 2.2 * abs(math.sin(g)), .12 + .55 * (i % 3) * (abs(g) > .5)))(r.choice((-1, 1)) * r.uniform(.55, 1.35)), 0.), n, (.34, .48), seed) if n else None
    J = [R.jelly((at[0] + q * 1.45, at[1] - .75, 1.95), .30, 34, seed=i) for i, q in enumerate((-1, 1))] if lamps else []
    key(.55, (0, 2.8, .7))

    def f(t, joy=.0, o=0., light=9.):
        bb(t)
        for j in J:
            j(t)
        if cr:
            cr(t, joy)
        d(o, light)
    return f


def s_ways(S, T):
    """Two ways: in the den Pepper between two doors: left a tunnel with a small bundle, dark sea behind; right the round door, a line of gold light under it; Ziad kneels by him."""
    f = R.den(1, bed=False)
    c = Champ("soft", 1.1)
    z = R.ziad((-.10, 3.45, 0), .05)
    for q, col in ((-1, (.010, .055, .040)), (1, (1, .50, .12))):
        ball(glow("p_wy%d" % q, col, .5), None, (q * 1.62, 4.22, .72), (.52, .05, .66), (0, 0, -q * .5))
        ring(mat("p_fr", (.62, .44, .19), .85, bump=.7, bscale=22), None, (q * 1.60, 4.16, .72), .60, .10, (PI / 2, 0, -q * .5))
    ball(mat("p_blk", (.86, .50, .08), .9, bump=.4, bscale=50), None, (-1.15, 3.35, .20), (.24, .20, .20))
    K.tube("bnd", [(-1.15, 3.35, .38), (-1.02, 3.30, .62), (-.86, 3.26, .95)], .018, O.WOOD(1), None)
    v = Champ("rival", .62, detail=0)

    def anim(t, lt, u):
        f(t)
        k = ease(seg(u, .10, .22)) - 2 * ease(seg(u, .48, .60))
        c.pose(t, (.05, 2.55, 0), .55 * k * -1, rear=.52, curl=.05, wide=1., brow=-1., jelly=.8, look=(-.6 * k, 0), fists=((-.17, -.11, -.10), (.17, -.11, -.10)), blink=lt - 3.1)
        v.pose(t, (1.55, 4.05, .35), -.5, rear=.8, wide=.2, brow=1.)
        g = seg(u, .45, .60)
        zi(T, t, z, (lerp(.30, .60, g), -.30, lerp(1.0, 1.25, g), .6, .1), (-lerp(.60, .30, g), -.30, lerp(1.25, 1.0, g), .6, .1), ease(seg(u, .02, .15)), yaw=lerp(-.35, .35, g), pitch=.12, brows=-.2, blink=lt - 2.3)
        dolly(u, (-.55, -.45, 1.10), (.35, -.55, 1.05), (0, 3.0, .82), (.05, 3.0, .82), 22, (-.05, .05))
        return {}
    return anim


def s_or(S, T):
    """Or what? Burghi pushes his head between two rocks, whispers, the light of a lamp on half of his face."""
    f = front(2, n=26)
    b = R.burghi()
    R.rock((-.72, 1.80, .30), (.42, .36, .55), 4)
    R.rock((.62, 1.75, .22), (.46, .36, .48), 6)

    def anim(t, lt, u):
        f(t)
        bu(T, t, lt, b, -.05, 2.20, .10, z=.02 + .10 * ease(seg(u, 0, .3)), look=(.5 * math.sin(3 * t), .1), wide=1.2, brow=-.7, tilt=.10, arms=(.6, 1.9), blink=lt - .7)
        dolly(u, (.45, -.05, .95), (.15, .10, 1.02), (.0, 2.4, .95), (.02, 2.4, .98), 24, (.05, -.05))
        return {}
    return anim


def s_lie(S, T):
    """Or he lies! In the dark den the soft one lifts his head: a strip of light over the eyes; he pulls the belt tight, puffs himself up."""
    f = R.den(3, .75, bed=False)
    c = Champ("soft", 1.55, belt=True)
    K.light("SPOT", (.10, .2, 1.5), 120, (1, .76, .36), .1, (.10, 2.55, .95), angle=24)

    def anim(t, lt, u):
        f(t)
        k = ease(seg(u, .20, .55))
        c.pose(t, (.10, 2.60, 0), .1, rear=lerp(.35, .85, k), curl=.1, wide=lerp(.9, .45, k), brow=lerp(-.8, 1., k), jelly=.8 * (1 - k), nod=lerp(.4, 0, k), look=(0, .1), fists=((-.17, -.11, lerp(-.10, .06, k)), (.17, -.11, lerp(-.10, .06, k))), blink=lt - .5)
        dolly(u, (-.45, .05, .55), (.10, .20, .80), (.08, 2.5, .75), (.10, 2.5, 1.0), 24, (-.07, .05))
        return {}
    return anim


def s_mad(S, T):
    """Lie to Volcano? This is madness! Burghi holds his own mouth shut; behind him, in the ring of lamps, Volcano cracks a stone in one fist like a nut."""
    f = front(4, n=20, at=(1.9, 5.2, 0))
    b = R.burghi()
    v = Champ("rival", 1.9, scar=True, belt=True)
    st = R.rock((0, 0, 0), (.17, .15, .15), 3, (.34, .24, .11), (.26, .14, .045), rough=.12)
    pf = R.puff(40, 5)

    def anim(t, lt, u):
        f(t)
        h = .55
        g = u > h
        v.pose(t, (.72, 3.55, 0), -.30, rear=.75, curl=.1, wide=.25, brow=1., look=(-.2, -.2), fists=((-.05 - .12 * (not g), -.22, .02), (.05 + .12 * (not g), -.22, .02)))
        a = v.ar
        m = v.E.matrix_basis @ ((a[0][2].location + a[1][2].location) / 2)
        st.location = m if not g else (0, 0, -9)
        pf(m, seg(u, h, h + .35), .7)
        bu(T, t, lt, b, -.52, 2.20, .10, z=.02, look=(.8, .2), wide=1.5, brow=-1., tilt=.10 * math.sin(5 * t), arms=(2.2, 2.2), shake=.7, blink=9)
        dolly(u, (-.35, -.35, 1.05), (.15, -.20, 1.10), (.02, 2.6, .98), (.08, 2.6, 1.0), 23, (.05, -.05))
        return {}
    return anim


def s_arms(S, T):
    """Watch: the shell door swings open, gold light pours out; in it, small, the pale one; and he throws up his arms, tail spread, in the great threat; his shadow runs over the sand: huge."""
    f = front(5, n=24)
    c = Champ("soft", 1.15, belt=True)
    z = R.ziad((-1.75, 3.0, 0), .5)
    K.light("SPOT", (.20, 4.6, .75), 900, (1, .70, .30), .05, (.15, 0, .1), angle=75)

    def anim(t, lt, u):
        k = ease(seg(u, .05, .35))
        f(t, 0, k, 14)
        g = ease(seg(u, .46, .58))
        c.pose(t, (.20, lerp(4.4, 3.25, ease(seg(u, .20, .46))), .02), 0, rear=lerp(.35, 1.0, g), curl=lerp(.05, .55, g), wide=lerp(.8, .55, g), brow=lerp(-.5, 1., g), jelly=.25, walk=.25 < u < .45, look=(0, .3), fists=tuple(tuple(lerp(a, b_, g) for a, b_ in zip(p, q)) for p, q in zip(((-.17, -.11, -.10), (.17, -.11, -.10)), SPREAD)), blink=9)
        zi(T, t, z, (.56, -.26, 1.20, .5, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .2)), yaw=.45, brows=.8, blink=lt - 2.)
        dolly(u, (.55, -1.05, 1.15), (.10, -.55, .75), (.05, 3.2, .85), (.10, 3.2, .80), 22, (-.05, .05))
        return {}
    return anim


def s_blink(S, T):
    """Don't blink! Face to face: left the great dark eye with scars, right the small pale one; between them a pearl of air rises... the small lid trembles."""
    bb = water("blk38", 2.2, seed=6, bub=20)
    R.floor((.30, .22, .11), .1, seed=6)
    v = Champ("rival", 3.6, scar=True)
    c = Champ("soft", 1.9)
    K.light("AREA", (-2.4, .6, 2.4), 90, (1, .72, .38), 1.0, (-.6, 2.6, 1.3)).visible_glossy = False
    K.light("AREA", (2.4, .4, 1.6), 70, (.80, 1, .55), 1.0, (.8, 2.6, .9)).visible_glossy = False
    b = R.burghi()

    def anim(t, lt, u):
        bb(t)
        v.pose(t, (-1.75, 2.75, -.60), PI / 2 - .45, rear=.72, curl=.1, wide=.2, brow=1., look=(.2, -.3), nod=.08 * math.sin(1.4 * t), blink=lt - 1.4)
        q = .10 * math.sin(26 * t) * (.4 < u < .8)
        c.pose(t, (1.15, 2.60, .0), -PI / 2 + .55, rear=.90, curl=.3, wide=.55 + q, brow=1., look=(-.2, .5), fists=SPREAD, jelly=.15, blink=9)
        bu(T, t, lt, b, .22, 4.6, 0, z=.10, look=(.3 * math.sin(4 * t), 0), wide=1.5, brow=-1., arms=(2.1, 2.1), shake=.8, blink=9)
        dolly(u, (.15, -.65, 1.05), (.05, -.25, 1.08), (.05, 2.7, 1.12), (.02, 2.7, 1.12), 24, (.03, -.03))
        return {}
    return anim


def s_memory(S, T):
    """All the neighbours remember: from every hole and rock look eyes; over their heads their thoughts in round pearls: a broken shell, a bent helmet, a red glove."""
    f = front(7, n=0, lamps=False)
    cr = R.crowd(lambda i, r: ((-2.0 + 1.02 * (i % 5) + r.uniform(-.1, .1), 2.75 + 1.0 * (i // 5), .10 + .42 * (i // 5)), 0), 10, (.50, .62), 7)
    for i in range(5):
        R.rock((-2.0 + 1.02 * i, 2.55, .02), (.50, .24, .24 + .05 * (i % 2)), 10 + i)
    bm = mat("p_thk", (.92, .94, .66), .04, coat=1., alpha=.17, emit=(1, .88, .5), es=.12)
    TH = []
    for i, (x, z) in enumerate(((-1.45, 1.62), (.05, 1.82), (1.50, 1.60))):
        E = K.empty("tht", (x, 2.75, z))
        ball(bm, E, (0, 0, 0), (.37,) * 3).visible_shadow = False
        for a in (1, 2):
            ball(bm, E, (.05 * a, 0, -.37 - .10 * a), (.075 - .02 * a,) * 3)
        TH.append((E, z))
    sn = R.snail(.24, 0, (0, 0, -.20))
    sn.parent = TH[0][0]
    K.tube("crk", [(-.05, -.22, .10), (.02, -.24, .02), (-.04, -.24, -.04), (.03, -.22, -.12)], .012, O.INK(), TH[0][0])
    ball(mat("p_ggchamp", (.62, .050, .010), .22, coat=1.), TH[1][0], (0, 0, 0), (.17,) * 3)
    fs = R.flash()
    o = K.prim("uv_sphere", "hl", IRON(), TH[2][0], scale=(.20, .20, .19), segments=60, ring_count=40)
    K.keep(o, lambda q: q.z > -.15)
    ball(O.INK(), TH[2][0], (.06, -.185, .05), (.055, .02, .05))
    z = R.ziad((-2.35, 3.35, 0), .55)
    K.light("AREA", (0, .4, 2.6), 60, (1, .82, .5), 1.4, (0, 2.8, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        f(t)
        cr(t, .1)
        for i, (E, h) in enumerate(TH):
            k = ease(seg(u, .10 + .16 * i, .28 + .16 * i))
            E.scale = (max(.001, k),) * 3
            E.location.z = h + .03 * math.sin(1.7 * t + 2 * i)
            E.rotation_euler.z = .15 * math.sin(1.2 * t + i)
        fs((.05, 2.68, TH[1][0].location.z), (t * .8) % 1, .36 if u > .45 else .001)
        zi(T, t, z, (.56, -.26, 1.35, .4, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .2)), yaw=.45, brows=.7, blink=lt - 2.2)
        dolly(u, (-.65, -.95, 1.15), (.35, -.85, 1.20), (-.15, 2.9, 1.02), (.02, 2.9, 1.08), 21, (-.05, .05))
        return {}
    return anim


def s_near(S, T):
    """Volcano comes nearer, stops: from the height of the sand: three heavy steps, every one lifts the sand; the small one in the door does not move; the drum stops; Burghi's microphone shakes."""
    f = front(8, n=22, at=(1.05, 4.2, 0), s=1.15)
    v = Champ("rival", 2.5, scar=True, belt=True)
    c = Champ("soft", 1.05, belt=True)
    b = R.burghi()
    mc = U.mic((-1.62, 2.55, 0), .98, .9)
    pf = [R.puff(36, i) for i in range(3)]

    def anim(t, lt, u):
        f(t, 0, 1, 12)
        L = T.lines[7]["words"]
        ts = [L[1]["t0"] - .2, L[1]["t1"] - .15, L[3]["t0"] - .25] if len(L) > 3 else [T.w(7), T.w(7) + .6, T.w(7) + 1.2]
        k = sum(ease(seg(t, q, q + .40)) for q in ts) / 3
        x, y = lerp(-1.15, -.02, k), lerp(4.0, 3.05, k)
        h = sum(math.sin(PI * seg(t, q, q + .40)) for q in ts)
        v.pose(t, (x, y, .14 * h), .95, rear=.72, curl=.1, wide=.2, brow=1., walk=h, look=(.4, -.3), fists=GUARD)
        for f_, q in zip(pf, ts):
            f_((x, y - .3, .02), seg(t, q + .36, q + 1.0), .9)
        c.pose(t, (1.05, 3.45, .02), -.35, rear=.98, curl=.5, wide=.5, brow=1., look=(-.5, .4), fists=SPREAD, jelly=.12, blink=9)
        bu(T, t, lt, b, -1.60, 3.05, .55, z=.02, look=(.7, .2), wide=1.5, brow=-.8, arms=(1.4, 1.6), shake=.6 * (k > .9), blink=9)
        mc.rotation_euler = (0, .02 * math.sin(40 * t) * (k > .9), 0)
        dolly(u, (.35, -.75, .45), (.55, -.45, .60), (-.05, 3.2, .80), (.25, 3.2, .80), 21, (-.05, .04))
        return {}
    return anim


def s_goes(S, T):
    """Goes back home! The big one lowers his fists, looks at his claws as if he had forgotten something in the oven, turns, tiptoes away; his belt drags in the sand."""
    f = front(9, n=30)
    v = Champ("rival", 2.2, scar=True, belt=True)
    c = Champ("soft", 1.05, belt=True)
    z = R.ziad((-1.75, 3.2, 0), .5)

    def anim(t, lt, u):
        f(t, .05, 1, 12)
        g = ease(seg(u, .10, .28))
        k = ease(seg(u, .30, .95))
        v.pose(t, (lerp(.15, 2.7, k), lerp(2.55, 2.15, k), .05 * abs(math.sin(7 * t)) * (u > .3)), lerp(PI - .3, PI / 2, ease(seg(u, .22, .38))), rear=lerp(.7, .30, g), curl=.05, wide=.9, brow=-.8, walk=u > .3, look=(-.8 * (u < .3), .1), fists=((-.17, -.11, -.10), (.17, -.11, -.10)))
        c.pose(t, (.20, 3.55, .02), 0, rear=.95, curl=.5, wide=.55, brow=1., look=(.5 * k, .3), fists=SPREAD, jelly=.12 + .8 * (u > .75), blink=(lt - 2.6))
        zi(T, t, z, (.56, -.26, 1.15, .5, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .2)), yaw=.45, brows=.9, blink=lt - 1.2)
        dolly(u, (-.65, -.95, 1.05), (.05, -1.05, 1.0), (-.15, 3.0, .85), (.25, 3.0, .82), 21, (.05, -.05))
        return {}
    return anim


def s_won(S, T):
    """He won without a punch! The square explodes: all fish leap, lamps swing, gold leaves rain; Burghi lifts the small one up high on both claws; he swoons."""
    f = front(10, k=1.8, n=50)
    c = Champ("soft", .95, belt=True)
    b = R.burghi()
    q = random.Random(4)
    CF = [box(mat("p_cf%d" % (i % 3), ((.92, .58, .10), (.82, .24, .03), (.36, .46, .07))[i % 3], .4, .3), None, (0, 0, -9), (.05, .004, .032), bevel=0) for i in range(130)]
    X = [(q.uniform(-3, 3), q.uniform(1.4, 4.4), q.random(), q.uniform(.7, 1.3)) for _ in CF]

    def anim(t, lt, u):
        f(t, 1.4, 1, 12)
        for i, (o, (x, y, r, v)) in enumerate(zip(CF, X)):
            o.location = (x + .15 * math.sin(2 * t + 9 * r), y, 3.4 - (3.4 * r + .8 * v * lt) % 3.4)
            o.rotation_euler = (3 * t * v + i, 2 * t + i, i)
        j = abs(math.sin(5 * t))
        k = ease(seg(u, .05, .25))
        bu(T, t, lt, b, .0, 2.45, .5 * math.sin(2.4 * t), z=.02 + .10 * j, look=(.2, .8), wide=1.3, brow=1., tilt=.10 * math.sin(5 * t), arms=(2.75 * k + .3, 2.75 * k + .3), blink=lt - 1.7)
        sw = ease(seg(u, .68, .80))
        c.pose(t, (.0, 2.45, lerp(.9, 1.62, k) + .10 * j), .5 * math.sin(2.4 * t), rear=lerp(.7, .1, sw), curl=lerp(.3, -.3, sw), wide=lerp(1.0, 0, sw), brow=lerp(.5, -.6, sw), jelly=1., fists=SPREAD if sw < .2 else ((-.18, -.08, -.14), (.18, -.08, -.14)))
        dolly(u, (.65, -1.25, .75), (-.35, -1.45, 1.05), (0, 2.9, 1.15), (0, 2.9, 1.18), 21, (-.07, .07))
        return {}
    return anim
