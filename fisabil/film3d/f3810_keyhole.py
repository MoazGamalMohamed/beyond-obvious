"""FILM 38, scene 10: through the keyhole.

Lines: 0 B I see... I see two! he has a twin! | 1 Z no. only one, and his old suit | 2 B he took off his armour?! an hour before the fight?! | 3 Z he did not choose the time. when he grows, the suit gets tight | 4 B and where's the new suit? | 5 Z he's wearing it, but it's soft as dough! | 6 B and the gloves? | 7 Z the same! our champion tonight has no punch | 8 B and Volcano is standing before the door!"""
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
SOURCES = [(5, 5, "UC Berkeley"), (7, 7, "UC Berkeley")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_twin)), dict(t0=w(1) - .3, f=live(s_one)), dict(t0=w(2) - .3, f=live(s_off)), dict(t0=w(3) - .3, f=live(s_tight)),
            dict(t0=w(4) - .3, f=live(s_where)), dict(t0=w(5) - .3, f=live(s_dough)), dict(t0=w(6) - .3, f=live(s_gloves)), dict(t0=w(7) - .3, f=live(s_none)),
            dict(t0=w(8) - .3, f=live(s_atdoor))]


def hole(r=.115, y=.62):
    """A dark door plate just before the camera with a keyhole cut in it; comes with the camera. Returns the empty."""
    E = K.empty("khl", (0, 0, 0))
    n = 72
    P_ = []
    for i in range(n):
        a = -PI / 2 + 2 * PI * i / n
        x, z = math.cos(a), math.sin(a)
        if z < -.62:
            w = lerp(.42, .75, min(1, (-z - .62) / .38))
            P_.append((r * w * (1 if x > 0 else -1) * min(1, abs(x) * 3.4), r * (-2.6 if abs(x) < .60 else -1.0)))
        else:
            P_.append((r * x, r * z))
    P_ = []
    for i in range(41):                                                           # round head
        a = -PI * .28 + PI * 1.56 * i / 40
        P_.append((r * math.cos(a), r * math.sin(a)))
    P_ += [(-r * 1.05, -r * 2.5), (r * 1.05, -r * 2.5)]
    m = len(P_)
    v, f = [], []
    for k, dy in ((1., 0.), (1.10, -.02), (30., -.02)):
        for x, z in P_:
            v.append((x * k, dy, (z + .6 * r) * k - .6 * r))
    for j in range(2):
        for i in range(m):
            f.append((j * m + i, j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m, (j + 1) * m + i))
    o = K.mesh("khl", v, f, mat("p_khd", (.16, .060, .016), .5, coat=.3, bump=.4, bscale=30), E, smooth=False)
    o.visible_shadow = False
    return E


def ride(E, pos, tgt, d=.42, x=0., z=0.):
    """The plate keeps its place before the lens."""
    p, q = Vector(pos), Vector(tgt)
    a = (q - p).normalized()
    E.location = p + a * d + Vector((x, 0, z))
    E.rotation_euler = a.to_track_quat("Y", "Z").to_euler()


def s_twin(S, T):
    """I see two! Through the keyhole: a round honey room; two champions side by side: one stands stiff, one trembles on the bed; the hole sways as Burghi changes the eye."""
    f = R.den(1)
    h = Champ("husk", 1.05)
    c = Champ("soft", 1.10)
    kh = hole()

    def anim(t, lt, u):
        f(t)
        h.pose(.4, (-.62, 3.15, 0), .25, rear=.62, curl=.1, wide=1.)
        c.pose(t, (.72, 3.05, 0), -.30, rear=.50, curl=.05, wide=1.0, brow=-.9, jelly=.8, look=(-.5, 0), fists=((-.17, -.11, -.10), (.17, -.11, -.10)), blink=lt - 2.4)
        p = (l3((-.30, -.35, 1.0), (.18, -.10, .95), u))
        q = (l3((-.25, 3.0, .62), (.12, 3.0, .62), u))
        cam(p, q, 26)
        ride(kh, p, q, .42, .035 * math.sin(2.2 * t) * (1 - u), .015 * math.sin(3.1 * t) + .035)
        return {}
    return anim


def s_one(S, T):
    """Only one, and his old suit: inside: Ziad's shadow... the camera goes round the empty suit: light shines through it, the eyes are two empty windows, a crack on the back; behind it the soft one peeps."""
    f = R.den(2)
    h = Champ("husk", 1.35)
    c = Champ("soft", 1.0)
    K.light("AREA", (-.4, 4.2, .9), 60, (1, .66, .24), .7, (-.05, 2.6, .5)).visible_glossy = False
    ck = K.tube("crk", [(-.03, .02, .115), (.02, .09, .118), (-.02, .16, .112)], .010, O.INK(), h.fr[3])
    assert ck

    def anim(t, lt, u):
        f(t)
        h.pose(.4, (.0, 2.65, 0), .1, rear=.62, curl=.1, wide=1.)
        k = ease(seg(u, .35, .6))
        c.pose(t, (lerp(.35, .88, k), 3.35, 0), -.25, rear=.55, curl=.05, wide=1.0, brow=-.8, jelly=.8, look=(-.6, -.1), fists=((-.17, -.11, -.10), (.17, -.11, -.10)), blink=lt - 2.)
        dolly(u, (-1.05, .20, .95), (.35, .10, .80), (.02, 2.7, .62), (.22, 2.7, .62), 23, (-.05, .05))
        return {}
    return anim


def s_off(S, T):
    """He took off his armour? Outside, Burghi turns round to us from the keyhole, shakes a pocket watch as big as a plate; its hand runs."""
    bb = water("nit38", 1.4, seed=3)
    R.floor(seed=3)
    d = R.burrow((.70, 3.4, 0), 1.35, 0)
    R.reef(26, ((-7, 7), (5.6, 9), 0), 3, (.9, 2.))
    key(1., (0, 2.4, .9))
    b = R.burghi()
    W_ = K.empty("wtc", (0, 0, 0))
    cyl(R.GOLD(), W_, (0, .02, 0), .24, .07, (PI / 2, 0, 0), bevel=.02, n=70)
    cyl(mat("p_dia", (.80, .66, .38), .5, bump=.1, bscale=10), W_, (0, -.018, 0), .205, .012, (PI / 2, 0, 0), n=70)
    for i in range(12):
        a = PI * i / 6
        box(O.INK(), W_, (.17 * math.sin(a), -.028, .17 * math.cos(a)), (.010, .004, .032), (0, a, 0), bevel=0)
    ring(R.GOLD(), W_, (0, 0, .28), .045, .012, (PI / 2, 0, 0))
    hs = [K.empty("hnd", (0, -.032, 0), W_) for _ in (0, 1)]
    box(O.INK(), hs[0], (0, 0, .07), (.014, .004, .16), bevel=0)
    box(mat("p_str", (.70, .10, .02), .8), hs[1], (0, -.004, .05), (.018, .004, .11), bevel=0)

    def anim(t, lt, u):
        bb(t)
        d(0, 0, .0)
        k = ease(seg(u, .02, .20))
        bu(T, t, lt, b, -.15, 2.30, lerp(-2.4, .0, k), z=.02, look=(.1, -.1), wide=1.5, brow=-.9, tilt=.08 * math.sin(5 * t), arms=(1.5, 1.65), shake=.5, blink=lt - 2.3)
        W_.location, W_.rotation_euler = (.34, 1.88, 1.02 + .01 * math.sin(30 * t) - .8 * (1 - k)), (.05, .12 * math.sin(9 * t), .1)
        hs[0].rotation_euler.y, hs[1].rotation_euler.y = 5 * t, .4 * t - .5
        dolly(u, (.35, -.35, 1.15), (.02, .05, 1.12), (.05, 2.5, 1.0), (.05, 2.5, 1.05), 24, (.05, -.06))
        return {}
    return anim


def s_tight(S, T):
    """He did not choose the time: a tailor's room in the den: a row of suits, each bigger; between them the champion swells: a seam bursts, a button flies: he steps out backwards."""
    f = R.den(4, bed=False)
    z = R.ziad((-1.45, 2.85, 0), .55)
    H_ = [Champ("husk", s, detail=0) for s in (.42, .58, .76)]
    old = Champ("husk", 1.0)
    c = Champ("soft", 1.0)
    K.light("AREA", (.4, 4.2, 1.2), 50, (1, .66, .24), .9, (.3, 2.6, .5)).visible_glossy = False
    pf = R.puff(26, 2, (.86, .52, .16))

    def anim(t, lt, u):
        f(t)
        for i, h in enumerate(H_):
            h.pose(.4, (-.70 + .47 * i + .10 * i * i, 3.75, 0), .1, rear=.6, curl=.1, wide=1.)
        g = .5 - .5 * math.cos(9 * t)
        k = ease(seg(u, .42, .72))
        s_ = 1 + .05 * g * (u < .42) + .06 * k
        c.s = 1.04 * s_
        old.pose(t if u < .42 else .4, (.95, 2.55, 0), -.15, rear=.55, curl=.1, wide=1.)
        c.pose(t, (.95 + .10 * k, 2.55 + .85 * k, .30 * math.sin(PI * k)), -.15, rear=.55, curl=.1, wide=.9 if k < .5 else 1., brow=-.6, jelly=.7 * k, nod=.3 * math.sin(PI * k), look=(-.2, 0), blink=lt - 2.8)
        pf((.95, 2.7, .55), seg(u, .42, .62), .7)
        zi(T, t, z, (.56, -.28, 1.15, .5, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .2)), yaw=.42, brows=.6, blink=lt - 1.9)
        dolly(u, (-.35, -.55, 1.15), (.20, -.75, 1.10), (-.05, 3.0, .82), (.12, 3.0, .85), 22, (.05, -.05))
        return {}
    return anim


def s_where(S, T):
    """And where's the new suit? Burghi's eye fills the keyhole from inside, rolls about: under the bed, on the shelf; the soft one pulls the blanket up."""
    f = R.den(5)
    c = Champ("soft", 1.0)
    # the inner side of the door with the hole
    cyl(mat("p_dor", (.62, .20, .040), .38, coat=.8, bump=.4, bscale=14), None, (-.55, 4.25, 1.05), .92, .10, (PI / 2, 0, 0), n=90)
    ring(mat("p_fr", (.62, .44, .19), .85, bump=.7, bscale=22), None, (-.55, 4.2, 1.05), .98, .11, (PI / 2, 0, 0))
    cyl(O.INK(), None, (-.55, 4.19, 1.15), .25, .02, (PI / 2, 0, 0), n=60)
    e = ball(K.pbr("b_wh2", (.95, .90, .74), .08, coat=1., emit=(1, .90, .62), es=.22), None, (-.55, 4.17, 1.15), (.235, .035, .235))
    p = ball(mat("n_pup", (.004, .004, .004), .08, coat=1.), None, (0, 0, 0), (.095, .02, .105))
    g = ball(mat("n_glt", (1, .97, .88), .2, emit=(1, .97, .88), es=.7), None, (0, 0, 0), (.025, .008, .028))
    bk = ball(mat("p_blk", (.86, .50, .08), .9, bump=.4, bscale=50), None, (1.35, 3.10, .22), (.62, .34, .30))
    assert e

    def anim(t, lt, u):
        f(t)
        a = 5.2 * lt
        q = min(1, lt * 1.5)
        x, zz = -.55 + .115 * q * math.cos(a) * (u < .7) + .11 * (u >= .7), 1.15 + .10 * q * math.sin(1.4 * a) * (u < .7) - .05 * (u >= .7)
        p.location, g.location = (x, 4.135, zz), (x + .03, 4.115, zz + .035)
        c.pose(t, (1.30, 3.25, .22 - .10 * seg(u, .72, .85)), -.45, rear=.55, curl=.0, wide=1., brow=-1., jelly=1., look=(-.7, .3), fists=((-.16, -.12, -.08), (.16, -.12, -.08)), blink=lt - 1.1)
        bk.location.z = .22 + .14 * seg(u, .72, .85)
        dolly(u, (-.15, .55, 1.0), (.18, .35, 1.05), (-.10, 3.6, .92), (.25, 3.6, .85), 23, (-.05, .06))
        return {}
    return anim


def s_dough(S, T):
    """Soft as dough! A baker's board: Ziad presses a lump of dough with a finger: the dent stays; beside it the champion presses his own belly: the dent stays."""
    f = R.den(6, bed=False)
    z = R.ziad((-.85, 2.75, 0), .35)
    box(O.WOOD(0), None, (-.05, 2.12, .84), (1.05, .52, .05), bevel=.012)
    for x in (-.5, .4):
        cyl(O.WOOD(1), None, (x, 2.15, .41), .035, .82)
    d = K.prim("ico_sphere", "dgh", mat("p_dgh", (.88, .70, .42), .75, sss=.35, bump=.1, bscale=12), None, loc=(-.10, 2.08, .96), subdivisions=5, radius=1.)
    n = len(d.data.vertices)
    v = np.zeros(n * 3, np.float32)
    d.data.vertices.foreach_get("co", v)
    v = v.reshape(-1, 3) * np.array([.24, .19, .12])
    c = Champ("soft", 1.25)
    R.rock((1.0, 2.75, 0), (.55, .45, .30), 4, (.34, .24, .11), (.26, .14, .045), rough=.12)

    def anim(t, lt, u):
        f(t)
        k = ease(seg(u, .30, .45))
        up = ease(seg(u, .52, .62))
        q = np.exp(-((v[:, 0] - .02) ** 2 + (v[:, 1] + .03) ** 2) / .0035) * (v[:, 2] > 0)
        w = v.copy()
        w[:, 2] -= .085 * k * q
        w[:, 0] *= 1 + .03 * math.sin(3 * t)
        A.put(d, w)
        zi(T, t, z, (.62, -.50, lerp(1.24, 1.05, k) + .20 * up, .7, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .25)), yaw=.28, pitch=.14, brows=.7, blink=lt - 1.6)
        p = ease(seg(u, .66, .78))
        c.pose(t, (1.0, 2.70, .27), -.40, rear=.72, curl=.1, wide=.9, brow=-.8, jelly=.5 + p, look=(-.2, -.8 * p), fists=((-.16, -.12, -.08), (.03, -.13 + .05 * p, -.20 * p - .02)), nod=.2 * p, blink=lt - 2.4)
        dolly(u, (-.25, -.25, 1.45), (.30, -.15, 1.30), (.0, 2.4, 1.0), (.18, 2.5, .95), 24, (-.05, .05))
        return {}
    return anim


def s_gloves(S, T):
    """And the gloves? Burghi through the open crack of the door holds out a finger: the champion hits it: his glove folds like a pillow: pfff."""
    f = R.den(7)
    b = R.burghi()
    c = Champ("soft", 1.25)
    pf = R.puff(20, 4, (.90, .72, .42))

    def anim(t, lt, u):
        f(t)
        h = .50
        p = math.exp(-4 * (u - h)) if u > h else ease(seg(u, h - .06, h))
        c.pose(t, (.72, 2.55, 0), -1.0, rear=.6, curl=.1, wide=.9, brow=-.6, jelly=1., look=(-.2, 0), fists=jab(p, -1, .42), blink=lt - .8)
        g = c.ar[0][2]
        g.scale = (1 + .55 * p, 1 - .62 * p, 1 + .55 * p)
        bu(T, t, lt, b, -.62, 2.35, -.75, z=.02, look=(.8, -.2), wide=1.1 + .4 * (u > h), brow=.8 - 1.5 * (u > h + .05), tilt=.08 * math.sin(3 * t), arms=(.7, 1.55), blink=lt - 1.3)
        pf((-.05, 2.1, .75), seg(u, h, h + .3), .4)
        dolly(u, (.05, -.05, 1.05), (.15, .10, .98), (.05, 2.4, .85), (.05, 2.4, .85), 25, (.05, -.05))
        return {}
    return anim


def s_none(S, T):
    """Our champion tonight has no punch: he sits before the mirror; in the mirror the old champion: hard, green, red gloves up; he lifts a pale soft hand; Ziad in the door's light."""
    f = R.den(8, bed=False)
    c = Champ("soft", 1.05)
    m = Champ("champ", .92)
    ring(R.GOLD(), None, (.65, 3.78, .92), .80, .08, (PI / 2, 0, 0))
    ball(mat("p_mrb", (.10, .20, .085), .25, coat=1.), None, (.65, 3.95, .92), (.80, .03, .80))
    K.light("AREA", (.65, 3.2, 1.9), 22, (1, .86, .52), .5, (.65, 3.8, .6)).visible_glossy = False
    z = R.ziad((-1.20, 3.0, 0), .50)

    def anim(t, lt, u):
        f(t)
        k = .5 + .5 * math.sin(1.6 * t)
        a = ((-.17 - .03 * k, -.12, -.09 + .16 * k), (.17, -.12, -.10))
        c.pose(t, (.60, 2.50, 0), PI - .55, rear=.62, curl=.1, wide=.6, brow=-1., jelly=.6, look=(.2, .1), fists=a, nod=.12, blink=lt - 2.)
        m.pose(t, (.65, 3.86, .26), .0, rear=.62, curl=.6, wide=.5, brow=.9, fists=((-.13, -.15, .08), (.13, -.15, .08)), look=(-.1, -.1))
        zi(T, t, z, (.42, -.22, 1.02, .9, .1), (-.38, -.22, 1.05, .9, 0), .5, yaw=.45, pitch=.08, tilt=.08, brows=-.6, blink=lt - 1.7)
        dolly(u, (-.55, -.35, 1.05), (.05, -.10, .98), (.0, 3.1, .85), (.15, 3.1, .82), 23, (-.04, .04))
        return {}
    return anim


def s_atdoor(S, T):
    """And Volcano stands before the door! Outside: over the round door falls a huge shadow; two red-brown fists come down left and right; Burghi between his feet looks slowly up."""
    bb = water("nit38", 1.5, seed=9)
    R.floor(seed=9)
    d = R.burrow((.20, 4.2, 0), 1.2, 0)
    R.reef(26, ((-7, 7), (6.2, 10), 0), 9, (.9, 2.))
    key(.8, (0, 2.6, .8))
    v = Champ("rival", 2.9, scar=True, belt=True)
    b = R.burghi()
    pf = R.puff(60)
    K.light("AREA", (.2, -.6, .5), 26, (1, .60, .26), .8, (.2, 2.8, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        bb(t)
        d(0, 0)
        k = ease(seg(u, .05, .32))
        v.pose(t, (.62, 3.05, .55 * math.sin(PI * k)), -.25, rear=.80, curl=.1, wide=.15, brow=1., look=(-.4, -.6), fists=((-.16, -.16, .03), (.16, -.16, .03)), talk=.5 * abs(math.sin(5 * t)), walk=1 - k)
        pf((.6, 2.6, .02), seg(u, .30, .7), 1.4)
        q = ease(seg(u, .40, .65))
        bu(T, t, lt, b, -.72, 2.10, -.30 - .3 * q, z=.02, look=(.6 * q, .9 * q - .1), wide=1.0 + .5 * q, brow=-.9 * q, tilt=-.12 * q, nod=-.22 * q, arms=(1.0, 1.0), shake=.8 * q, blink=lt - 1.)
        dolly(ease(u), (-.25, -.95, .85), (.10, -1.25, .55), (.0, 2.8, 1.0), (.12, 2.8, 1.25), 20, (.07, -.05))
        return {}
    return anim
