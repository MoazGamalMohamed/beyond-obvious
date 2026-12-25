"""FILM 39, scene 4: before dawn.

Lines: 0 Z let's go back to the dawn. who was here before you? | 1 B a drill! a tall tower in the middle of the water! | 2 Z it was looking for oil... with a bit as wide as a plate! | 3 B a lunch plate or a dinner plate? | 4 Z after three hundred and seventy metres... the bit got stuck! | 5 B pull it hard! I always do that! | 6 Z they pulled... and heard a crack from below! | 7 B and the tower leans! is that natural? | 8 Z no! the men jumped into the boats... and fled to the land!"""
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
SOURCES = [(2, 2, "Wikipedia"), (4, 4, "Wikipedia"), (6, 6, "Damn Interesting"), (8, 8, "Damn Interesting")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_back)), dict(t0=w(1) - .3, f=live(s_tower)), dict(t0=w(2) - .3, f=live(s_bit)), dict(t0=w(3) - .3, f=live(s_plate)),
            dict(t0=w(4) - .3, f=live(s_deep)), dict(t0=w(5) - .3, f=live(s_pull)), dict(t0=w(6) - .3, f=live(s_crack)), dict(t0=w(7) - .3, f=live(s_lean)),
            dict(t0=w(8) - .3, f=live(s_flee))]


def dawn(k=1., at=(0, 13, 0), **kw):
    Q.shore("daw39", k, y=22., x=(-24, 24), **kw)
    return whirl(at, 1., 170, (26, 24))


def bit(par=None, loc=(0, 0, 0), s=1.):
    """The drill bit: three toothed cones under a steel body, .36 wide; points down (-z)."""
    E = K.empty("bit", loc, par)
    E.scale = (s,) * 3
    st = mat("g_ste", (.46, .43, .36), .32, metal=.9)
    V.lathe("bit", [(0, .50), (.07, .50), (.075, .30), (.165, .22), (.180, .05), (.12, -.02), (0, -.02)], st, E, n=70)
    for i in range(3):
        a = 2 * PI * i / 3
        e = K.empty("bic", (.095 * math.cos(a), .095 * math.sin(a), -.03), E)
        e.rotation_euler = (0, .55, a)
        c = K.empty("bie", (0, 0, 0), e)
        V.lathe("bit", [(0, -.115), (.04, -.105), (.092, -.03), (.092, .02), (0, .03)], O.BRASS(), c, n=50)
        for j in range(3):
            r, z = ((.088, -.035), (.066, -.070), (.036, -.100))[j]
            for k in range(12 - 3 * j):
                b = 2 * PI * k / (12 - 3 * j)
                ball(st, c, (r * math.cos(b), r * math.sin(b), z), (.013, .013, .017))
    return E


def deck(k=1., tilt=None):
    """On the platform in the dawn: planks of iron, a rail with lamps, the foot of the mast, the lake far below."""
    P.air("daw39", k)
    E = K.empty("dck", (0, 0, 0))
    m = mat("g_dck", (.165, .115, .060), .6, bump=.5, bscale=22, coat=.3)
    for i in range(16):
        box(m, E, (-3.0 + .40 * i, 2.6, -.05), (.385, 6.4, .10), bevel=.008)
    y = U.SAFF()
    for i in range(12):
        cyl(y, E, (-3.1 + .56 * i, 5.6, .5), .025, 1.0, n=20)
    for z in (.55, 1.0):
        K.tube("rai", [(-3.2, 5.6, z), (3.2, 5.6, z)], .028, y, E)
    for i in range(4):
        ball(glow("g_dkl", (1, .58, .18), 3.4), E, (-2.8 + 1.87 * i, 5.55, 1.12), .06)
    K.light("AREA", (-2.2, -1.2, 3.0), 130 * k, (1, .78, .48), 1.4, (0, 3, 1.)).visible_glossy = False
    K.light("AREA", (2.6, .4, 2.0), 40 * k, (.62, 1, .66), 1.4, (0, 3, 1.)).visible_glossy = False
    return E


def mast(par, x=0., y=3.9):
    """The foot of the lattice mast, seen from the deck, and the turning pipe in its middle."""
    o = mat("g_twr", (.62, .20, .035), .5, bump=.3, bscale=20, coat=.4)
    F = ((-1, -1), (1, -1), (1, 1), (-1, 1))
    c = lambda k, p: (x + p[0] * (.95 - .05 * k), y + p[1] * (.70 - .04 * k), .9 * k)                                 # noqa: E731
    for k in range(6):
        for j in range(4):
            p, q = F[j], F[(j + 1) % 4]
            K.tube("mst", [c(k, p), c(k + 1, p)], .050, o, par)
            if j:
                K.tube("mst", [c(k, p), c(k + 1, q)], .020, o, par)
            K.tube("mst", [c(k + 1, p), c(k + 1, q)], .022, o, par)
    e = K.empty("pip", (x, y, 0), par)
    cyl(mat("g_pip", (.40, .39, .34), .3, metal=.9), e, (0, 0, 3.), .085, 6.4, n=40)
    for i in range(6):
        ring(U.SAFF(), e, (0, 0, .5 + .9 * i), .09, .022)
    box(IRON(), e, (0, 0, .95), (.42, .42, .30), bevel=.03)
    for i in range(4):
        cyl(O.BRASS(), e, (.22 * math.cos(PI / 2 * i), .22 * math.sin(PI / 2 * i), 1.12), .022, .10, n=20)
    return e


def s_back(S, T):
    """A pocket watch as big as a boat floats over the lake; its hands run backwards, and with every turn the whirl unwinds, the water smooths itself and the sky sinks back into the red of dawn."""
    Q.shore("daw39", 1.1, y=20., x=(-22, 22))
    L.key(1.)
    lk = whirl((0, 9, 0), 2.6)
    z, b, c = Q.ziad(), Q.burghi(), L.canoe(1.3, 1, False)
    E = K.empty("wtc", (1.55, 5.2, 1.65))
    cyl(O.BRASS(), E, (0, .06, 0), 1.10, .20, (PI / 2, 0, 0), 120, .05)
    cyl(mat("g_dia", (.86, .76, .52), .6), E, (0, -.05, 0), 1.0, .02, (PI / 2, 0, 0), 120)
    ring(GOLD(), E, (0, -.06, 0), 1.03, .045, (PI / 2, 0, 0))
    ring(GOLD(), E, (0, 0, 1.36), .17, .035, (PI / 2, 0, 0))
    cyl(GOLD(), E, (0, 0, 1.17), .08, .14, n=40)
    ik = mat("g_ink", (.012, .040, .026), .5)
    for i in range(12):
        a = PI / 6 * i
        box(ik, E, (.86 * math.sin(a), -.07, .86 * math.cos(a)), (.035, .012, .15 if i % 3 == 0 else .08), (0, a, 0), bevel=0)
    H_ = [K.empty("hnd", (0, -.085 - .012 * i, 0), E) for i in range(2)]
    for h, l_, w in zip(H_, (.74, .50), (.030, .045)):
        K.mesh("hnd", [(-w, 0, -.12), (w, 0, -.12), (w * .7, 0, l_ * .8), (0, 0, l_), (-w * .7, 0, l_ * .8)], [(0, 1, 2, 3, 4)], ik, h, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .012
    ball(GOLD(), E, (0, -.11, 0), .05)

    def anim(t, lt, u):
        k = ease(seg(u, .0, .8))
        lk(-2.2 * t, 1 - k)
        H_[0].rotation_euler.y, H_[1].rotation_euler.y = -2 * PI * 5 * k, 1.2 - 2 * PI * 5 / 12 * k
        E.location.z = 1.62 + .05 * math.sin(1.4 * t)
        E.rotation_euler = (.0, .04 * math.sin(1.1 * t), -.22)
        L.pair(c, z, b, T, t, lt, -.75, 3.5, .05, (.42, -.34, 1.22 + .05 * math.sin(3 * t), .7, .2), (-.32, -.2, .98, .1, .5), dict(yaw=.32 - .35 * seg(u, .5, .7), brows=.7, blink=lt - 2.2), wide=.8, look=(.8, .4), brow=.3, rot=.25, tilt=.05 * math.sin(2 * t), arms=(.3, .5), blink=lt - 1.4)
        dolly(u, (.6, -2.0, 1.0), (.2, -1.3, 1.35), (.35, 4.2, 1.30), (.25, 4.2, 1.35), 22, (-.05, .04))
        return {}
    return anim


def s_tower(S, T):
    """Dawn. In the red mist of the lake stands a tower of iron with lamps to the top and doubles itself in the water; in the reeds in front Burghi's eyes look through a pair of brass field glasses."""
    lk = dawn(1.15, house=False)
    tw = Q.Tower((3.0, 13.5, 0), 1.35)
    L.reeds(90, ((-3.6, 3.4), (3.1, 4.6)), -.1, 4, (.7, 1.6))
    K.light("AREA", (-1.6, .2, 1.6), 60, (1, .80, .50), .8, (-.6, 2.6, .8)).visible_glossy = False
    b = Q.burghi()
    G_ = K.empty("fgl", (0, 0, 0))
    for sd in (-1, 1):
        V.lathe("fgl", [(.045, 0), (.062, 0), (.066, .10), (.085, .13), (.088, .24), (.078, .24), (.070, .14), (.050, .10)], O.BRASS(), G_, n=50).location = (sd * .10, 0, 0)
        ball(K.pbr("g_ln", (.16, .26, .10), .04, coat=1.), G_, (sd * .10, 0, .225), (.074, .074, .016))
    box(RUB if 0 else IRON(), G_, (0, 0, .06), (.12, .04, .05))

    def anim(t, lt, u):
        lk(t, 0)
        tw.set(t, 2 * t)
        up = ease(seg(lt, 1.2, 1.6))
        bu(T, t, lt, b, -.75, 2.45, .55, z=-.18 + .16 * up, wide=.7 + .3 * up, look=(.6 * up, .5 * up), brow=.6, tilt=.06 * math.sin(2 * t), arms=(1.9 - 1.0 * up, 1.9 - .9 * up), blink=lt - 1.9)
        G_.location, G_.rotation_euler = (-.75 + .20 + .10 * up, 2.45 - .36, .55 - .28 * up), (PI / 2 + .9 * up, 0, .55)
        dolly(u, (-.95, .20, .42), (-1.25, -.15, .75), (.15, 6.0, 1.45), (.10, 6.5, 1.75), 22, (-.04, .03))
        return {}
    return anim


def s_bit(S, T):
    """On deck: the drill bit hangs from the pipe, three toothed cones that turn into each other; Ziad holds a dinner plate under it: the same width; behind him the sun comes up."""
    E = deck(1.1)
    e = mast(E, .55, 4.3)
    z = Q.ziad((-.55, 3.1, 0), .15)
    B = bit(None, (.42, 2.55, 1.55), 1.35)
    cyl(mat("g_pip", (.40, .39, .34), .3, metal=.9), B, (0, 0, 1.0), .075, 1.1, n=40)
    pl = K.empty("plt", (0, 0, 0))
    V.lathe("plt", [(0, 0), (.14, 0), (.24, .030), (.25, .034), (.24, .040), (.14, .012), (0, .012)], mat("g_cre", (.86, .78, .58), .3, coat=.9), pl, n=100)
    ring(mat("g_dor", (.36, .10, .028), .6), pl, (0, 0, .030), .205, .005)
    CN = [o for o in B.children if o.name.startswith("bic")]

    def anim(t, lt, u):
        e.rotation_euler.z = 1.5 * t
        B.rotation_euler.z = 1.6 * t
        for c in CN:
            c.children[0].rotation_euler.z = -5 * t
        k = ease(seg(lt, 1.1, 1.8))
        h = (lerp(.45, .80, k), -.55, lerp(1.10, 1.16, k))
        zi(T, t, z, (h[0], h[1] + .02, h[2] - .02, .9, 1.2), (-.30, -.19, .98, 1.05, .35), ease(seg(lt, .2, .8)), yaw=.30 - .35 * seg(u, .55, .75), brows=.7, blink=lt - 2.)
        pl.location, pl.rotation_euler = (-.55 + h[0] + .18, 3.1 + h[1], h[2] + .03), (.25 * (1 - k), 0, 0)
        dolly(u, (-.5, .10, 1.25), (.10, .45, 1.30), (.0, 2.9, 1.38), (.12, 2.8, 1.42), 22, (.04, -.04))
        return {}
    return anim


def s_plate(S, T):
    """Burghi, a napkin round his neck, holds up a small plate and a big one, weighs them against each other; the whole table is laid on the drill deck among valves and chains."""
    E = deck(1.1)
    e = mast(E, -1.5, 4.8)
    b = Q.burghi(True)
    M.table((.10, 1.95, 0), 1.5, .6, .46)
    PL = []
    for i, s in enumerate((.72, 1.25)):
        p = K.empty("plt", (0, 0, 0))
        p.scale = (s,) * 3
        V.lathe("plt", [(0, 0), (.14, 0), (.24, .030), (.25, .034), (.24, .040), (.14, .012), (0, .012)], mat("g_pl%d" % i, ((.70, .28, .060), (.86, .78, .58))[i], .3, coat=.9), p, n=90)
        ring(GOLD(), p, (0, 0, .034), .238, .005)
        PL.append(p)
    st = [Q.K.empty("spn", (.45, 1.85, .47))]
    ball(O.BRASS(), st[0], (0, 0, .01), (.040, .06, .012))
    K.tube("spn", [(0, .05, .012), (0, .25, .010)], .008, O.BRASS(), st[0])

    def anim(t, lt, u):
        e.rotation_euler.z = 1.5 * t
        a = math.sin(2 * PI * seg(u, .15, .95) * 1.5)
        bu(T, t, lt, b, .05, 2.75, 0, wide=.6, look=(.8 * (1 if a > 0 else -1) * min(1, abs(2 * a)), .1), brow=.7, tilt=.13 * a, arms=(1.55 - .35 * a, 1.55 + .35 * a), blink=lt - 1.1)
        for sd, p in ((-1, PL[0]), (1, PL[1])):
            h = Q.hand(b, sd, (0, -.03, -.13))
            p.location, p.rotation_euler = (h[0] + sd * .05, h[1] - .06, h[2]), (PI / 2 - .25, .0, .2 * sd + 2 * t * 0)
        dolly(u, (.55, .05, .95), (-.35, .15, 1.0), (.03, 2.5, .82), (.03, 2.5, .86), 24, (-.04, .04))
        return {}
    return anim


def s_deep(S, T):
    """The earth cut open: from the little tower above, a thin bright pipe bores down through brown, ochre and grey layers, faster and faster; far below the roof of a lit hall comes nearer and nearer... and the bit stops, stuck."""
    P.air("daw39", .9)
    lay = ((.30, .19, .075), (.42, .28, .11), (.22, .13, .055), (.50, .36, .17), (.28, .20, .10), (.38, .20, .070))
    for i in range(12):
        n = 70
        v = []
        for j in range(n):
            x = -9 + 18 * j / (n - 1)
            for q in (0, 1):
                v.append((x, 6, -1.0 - 1.55 * (i + q) + .30 * K.fbm(x * .3, (i + q) * 3., 0, 3)))
        K.mesh("lyr", v, [(2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1) for j in range(n - 1)], mat("g_ly%d" % (i % 6), lay[i % 6], .95, bump=.8, bscale=6, col2=tuple(.68 * c for c in lay[i % 6]), cscale=1.2), None)
    box(Q.LAKE(), None, (0, 6.8, -.5), (18, 1.7, 1.0), bevel=0)
    tw = Q.Tower((0, 6.4, .02), .62)
    pi = mat("g_pip2", (.72, .60, .34), .25, metal=.9)
    p = cyl(pi, None, (0, 5.85, 0), .06, 1., n=30)
    B = bit(None, (0, 5.80, 0), 1.25)
    hz = -14.2
    box(mat("g_hal", (.030, .020, .010), .9), None, (4.3, 5.9, hz - 2.2), (6.4, .10, 3.6), bevel=.0)
    for i in range(4):
        q = Q.pillar((2.3 + 1.6 * i, 5.75, hz - 4.0), .55, 3.6, 3 + i)
        q.scale.y = .3
        ball(glow("g_clp", (1, .74, .34), 3.6), None, (3.1 + 1.6 * i, 5.55, hz - .75), .08)
        K.light("POINT", (3.1 + 1.6 * i, 5.2, hz - .8), 36, (1, .74, .40), .2)
    lo, wh = Q.lorry(.42)
    G_ = W.Dots(90, (.60, .42, .20), .1, "g_cp")
    qn = np.random.default_rng(2).random((90, 4))
    L1 = K.light("AREA", (-2, 1, 0), 300, (1, .82, .52), 3, (0, 6, -4))
    L1.visible_glossy = False

    def anim(t, lt, u):
        st = seg(u, .0, .72)
        z = lerp(-1.4, hz - .0, ease(st))
        j = .03 * math.sin(47 * t) * (u > .72)
        tw.set(t, 3 * t)
        p.location, p.scale = (j, 5.85, (z + .3) / 2), (1, 1, max(.1, -z + .3))
        B.location, B.rotation_euler = (j, 5.80, z), (0, 0, 9 * t if u < .72 else 9 * t * 0 + .1 * math.sin(40 * t))
        v = (2.2 * t + qn[:, 0]) % 1
        G_.set(np.column_stack([j + (.10 + .5 * v) * np.sign(qn[:, 1] - .5) * (.4 + qn[:, 2]), 5.65 - .3 * qn[:, 3], z - .05 + .6 * v - 1.4 * v * v]), .026 * (1 - v) * (.4 + qn[:, 3]))
        lo.location, lo.rotation_euler = (6.2 - .7 * lt, 5.45, hz - 4.0), (0, 0, 0)
        c = lerp(.4, hz + .4, ease(seg(u, .06, .80)))
        L1.location.z = c + 1.5
        cam((lerp(-1.4, .4, u), -1.6, c + .8), (lerp(0, .9, u), 6, c - .5), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_pull(S, T):
    """Burghi has slung a rope round the pipe, plants both feet against it and pulls, horizontal in the air like a man who opens a bottle; the rope stretches, he does not move."""
    E = deck(1.1)
    e = mast(E, .95, 3.4)
    b = Q.burghi()
    rp = K.tube("rop", [(0, 0, 0)] * 12, .020, mat("g_rop", (.52, .36, .16), .95, bump=1., bscale=60), None)
    ring(mat("g_rop", (.52, .36, .16), .95), e, (0, 0, .92), .115, .024)
    pf = R.puff(30, 4, (.50, .36, .20))

    def anim(t, lt, u):
        j = .5 + .5 * math.sin(7 * t)
        bu(T, t, lt, b, -.15 - .05 * j, 2.95, PI / 2 - .55, z=.10 + .02 * j, wide=.9, look=(.3, .0), brow=-.6, tilt=.12 * math.sin(7 * t), arms=(1.5, 1.5), shake=1., blink=(lt - .8) % 1.1)
        b.rotation_euler.y = -.30 - .10 * j
        h = [Q.hand(b, s, (0, -.02, -.08)) for s in (-1, 1)]
        m = (h[0] + h[1]) / 2
        a = Vector((.95 - .10, 3.30, .92))
        A.pts(rp, [tuple(m.lerp(a, x) + Vector((0, 0, .012 * math.sin(30 * t + 9 * x) * math.sin(PI * x)))) for x in np.linspace(-.06, 1, 12)])
        e.location.x = .95 - .012 * j
        pf((-.10, 2.7, .02), (lt * 1.1) % 1, .35)
        dolly(u, (-1.1, .10, .55), (-.40, -.05, .70), (.20, 3.1, .72), (.28, 3.1, .80), 23, (-.07, .07))
        return {}
    return anim


def s_crack(S, T):
    """Three men at the great wheel of the winch heave together, once, twice; at the third a crack like a shot from below: the deck jumps, helmets and cups hang in the air for a moment, all look down."""
    E = deck(1.05)
    e = mast(E, 1.7, 4.4)
    w_ = K.empty("whe", (-.1, 3.55, 1.0), E)
    ring(U.SAFF(), w_, (0, 0, 0), .62, .045, (PI / 2, 0, 0))
    for i in range(6):
        a = PI / 3 * i
        K.tube("whe", [(0, 0, 0), (.62 * math.cos(a), 0, .62 * math.sin(a))], .024, U.SAFF(), w_)
    cyl(IRON(), E, (-.1, 3.8, .5), .16, 1.0, n=40)
    FS_ = [Q.miner(0, (-1.0, 3.05, 0), .55), Q.miner(3, (.78, 3.05, 0), -.55), Q.miner(5, (-.1, 4.3, 0), 0)]
    cu = [K.empty("cup", (0, 0, 0)) for _ in range(3)]
    for c in cu:
        V.lathe("cup", [(0, 0), (.035, 0), (.048, .02), (.055, .085), (.050, .085), (.043, .022), (0, .012)], mat("g_cre", (.86, .78, .58), .7), c, n=40)
    box(O.WOOD(1), E, (.95, 1.75, .22), (.7, .5, .44), bevel=.02)
    k0 = T.w(6, 2)                                             # "and heard a crack"
    t0 = T.w(6) - .3

    def anim(t, lt, u):
        a = t0 + lt - k0
        hv = abs(math.sin(3.4 * lt)) * (a < 0)
        w_.rotation_euler.y = -.25 * math.sin(3.4 * lt) * (a < 0) - .8 * ease(seg(a, 0, .2))
        q = max(0, a)
        jp = max(0, 1.5 * q - 4.9 * q * q)
        E.location.z = .10 * math.exp(-5 * q) * math.sin(38 * q) * (a > 0)
        for i, f in enumerate(FS_):
            f.R.location.z = jp * (.8 + .2 * i)
            s = -1 if i == 1 else 1
            f.pose(t, look=(.2 * s, -.9 if a > .35 else 0), wide=.2 + .8 * (a > 0), brow=.8 * (a > 0) - .2, yaw=.3 * s * (a < 0), nod=.22 * seg(a, .3, .5), lean=.16 * hv, blink=lt - .9 - .2 * i, a=(.30, -.38, .80 + .10 * hv) if a < .2 else (.42, -.2, .95), b=(-.30, -.38, .80 + .10 * hv) if a < .2 else (-.42, -.2, .95))
            f.hat.location.z = .35 + .8 * max(0, 1.9 * q - 4.2 * q * q) * (a > 0)
        for i, c in enumerate(cu):
            c.location = (.78 + .17 * i, 1.72 + .05 * i, .44 + max(0, (2.0 + .3 * i) * q - 4.9 * q * q))
            c.rotation_euler = (3 * q * (i - 1) * (c.location.z > .441), 2 * q * (c.location.z > .441), 0)
        e.rotation_euler.y = .02 * math.sin(50 * q) * math.exp(-3 * q)
        dolly(u, (.9, -.8, 1.05), (.45, -.35, .85), (-.05, 3.4, .95), (.0, 3.4, .95), 22, (.05, -.05))
        return {}
    return anim


def s_lean(S, T):
    """The whole picture tilts: lamp, chain and Burghi stay upright, the deck and the mast do not; his cup slides past him along the table, over the edge, and is gone; he follows it with his eyes."""
    E = deck(1.05)
    e = mast(E, .9, 4.6)
    b = Q.burghi()
    tb = K.empty("tbl", (0, 2.1, 0), E)
    box(O.WOOD(1), tb, (0, 0, .44), (2.6, .55, .05), bevel=.01)
    for x in (-1.2, 1.2):
        for y in (-.2, .2):
            box(O.WOOD(0), tb, (x, y, .21), (.05, .05, .42))
    cu = K.empty("cup", (0, 0, 0), tb)
    V.lathe("cup", [(0, 0), (.050, 0), (.068, .03), (.078, .12), (.071, .12), (.060, .03), (0, .017)], mat("g_cre", (.86, .78, .58), .7), cu, n=50)
    ls = K.empty("lsw", (-1.0, 3.3, 2.05))
    K.tube("lsw", [(0, 0, 1.6), (0, 0, 0)], .008, IRON(), ls)
    V.lathe("lsw", [(.03, .10), (.10, .06), (.17, -.05), (.18, -.06)], mat("g_shd", (.050, .15, .080), .4, coat=.5), ls, n=40)
    ball(glow("g_dkl", (1, .58, .18), 3.4), ls, (0, 0, -.06), .06)

    def anim(t, lt, u):
        a = .20 * ease(seg(lt, .2, 1.6)) + .012 * math.sin(5 * t)
        E.rotation_euler.y = a
        e.rotation_euler.z = .4 * t
        x = -.75 + 2.6 * seg(lt, .7, 1.9) ** 2
        off = max(0, x - 1.3)
        cu.location, cu.rotation_euler = (x, -.05, .465 - 3 * off * off - .8 * off), (0, 2.2 * off, 0)
        bu(T, t, lt, b, -.05, 2.75, 0, z=.02 + .05 * a, wide=.7 + .3 * u, look=(max(-1, min(1, 1.1 * x)), -.6), brow=-.6, tilt=-.5 * a, nod=.06, arms=(.5 + 2.5 * a, .3), blink=lt - 2.1)
        dolly(u, (.15, -.5, 1.0), (.35, -.25, .92), (.05, 2.7, .90), (.10, 2.7, .86), 21, (0, .02))
        return {}
    return anim


def s_flee(S, T):
    """The men jump from the leaning tower into two boats and row for their lives towards us; behind them the lamps of the tower tilt over the red water; Ziad stands on the bank and throws them a line."""
    lk = dawn(1.15, house=False)
    tw = Q.Tower((1.3, 12.0, 0), 1.35)
    BO, FF = [], []
    for i in range(2):
        c = L.canoe(1.25, i, False)
        BO.append(c)
        FF.append([Q.miner(2 * i + j, (0, 0, 0), 0, .9) for j in range(2)])
    f3 = Q.miner(5, (0, 0, 0), 0, .9)
    z = Q.ziad((-1.55, 2.9, .10), -.35)
    K.light("AREA", (-2.6, .3, 1.8), 110, (1, .80, .52), 1.2, (-1.4, 2.9, 1.4)).visible_glossy = False
    K.terrain("bk2", mat("g_bnk", (.150, .165, .050), .95), (7, 3.4), 60, lambda x, y: .10 - .5 * max(0, y - .3) ** 1.3 + .04 * K.fbm(x, y, 1, 3)).location = (-2.2, 2.4, 0)
    rp = K.tube("rop", [(0, 0, 0)] * 14, .016, mat("g_rop", (.52, .36, .16), .95), None)
    sp = [U.spray(80, 20 + i) for i in range(3)]

    def anim(t, lt, u):
        lk(t, 0)
        tw.set(t, .3 * t)
        tw.E.rotation_euler.y = .10 + .13 * ease(u)
        tw.E.location.z = -.35 * ease(u)
        for i, c in enumerate(BO):
            x, y = lerp((1.6, .3)[i], (1.25, -.25)[i], u), lerp((9.4, 8.0)[i], (6.2, 4.7)[i], u)
            s = lk.h(x, y, t, 0)
            c.location, c.rotation_euler = (x, y, s + .02 + .03 * math.sin(9 * t + i)), (.05 * math.sin(4 * t + i), .05 * math.sin(9 * t + i), -PI / 2 + .15 - .3 * i)
            for j, f in enumerate(FF[i]):
                q = 9 * t + i + .3 * j
                f.R.location = (x - .02, y - .30 + .80 * j, s + .05)
                f.pose(t, look=(0, .1), wide=.9, brow=.8, lean=.16 * math.sin(q), blink=lt - .9 - .3 * j, a=(.42, -.36 - .12 * math.cos(q), .72 + .10 * math.sin(q)), b=(-.42, -.36 - .12 * math.cos(q), .72 + .10 * math.sin(q)))
            sp[i]((lt * 1.6 + .4 * i) % 1, (x + .5 * (-1) ** i, y - .3, s), 1.2, .8, r=.02)
        k = seg(lt, .3, 1.15)
        f3.R.location = (lerp(1.0, .75, k), lerp(11.0, 9.2, k), lerp(1.0, -1.2 * (k >= 1), k) + 1.1 * math.sin(PI * k))
        f3.pose(t, wide=1., brow=.9, a=(.5, -.1, 1.45), b=(-.5, -.1, 1.45), lean=.2)
        sp[2](lt - 1.15, (.75, 9.2, 0), 3.2, 1.2, r=.035)
        w = ease(seg(lt, .8, 1.3))
        zi(T, t, z, (.46, -.10 - .3 * w, 1.75 - .30 * w, 1.3, .2), (-.32, -.24, 1.1, .3, .5), ease(seg(lt, .1, .5)), yaw=.55 - .75 * seg(u, .1, .3) * (1 - seg(u, .5, .7)), brows=.8, blink=lt - 1.7)
        a, e_ = Vector((-1.10, 2.65, 1.55)), Vector((lerp(-1.0, .10, w), lerp(2.4, 4.3, w), lerp(1.6, .45, w)))
        A.pts(rp, [tuple(a.lerp(e_, x) + Vector((0, 0, .45 * math.sin(PI * x) * (1 - .6 * u) * w))) for x in np.linspace(0, 1, 14)])
        dolly(u, (-.6, -1.5, 1.35), (-.2, -.9, 1.15), (.05, 5.0, 1.30), (.0, 5.0, 1.15), 22, (-.04, .05))
        return {}
    return anim
