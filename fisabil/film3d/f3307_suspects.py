"""FILM 33, scene 7: a stone, a barrel and a cow.

Lines: 0 B I brought all the suspects! | 1 Z a stone? | 2 B it has the face of a criminal! | (photo flash) | 3 Z one researcher said: uranium in the rocks of the lake is the cause | 4 B and this? black and sticky! | 5 Z that is oil. others said that it did it | 6 B and the cow gave me a strange look! | 7 Z but stone and oil are here night and day; the lightning has an hour and a season | 8 B right... a stone wears no watch | 9 Z we need something that wakes with the night | 10 B I know! the owl!"""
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
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "Wikipedia"), (5, 5, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_line)), dict(t0=w(1) - .3, f=live(s_stone)), dict(t0=w(2) - .3, f=live(s_crook)), dict(t0=e(2) + .05, f=live(s_photo)),
            dict(t0=w(3) - .3, f=live(s_uran)), dict(t0=w(4) - .3, f=live(s_sticky)), dict(t0=w(5) - .3, f=live(s_oil)), dict(t0=w(6) - .3, f=live(s_cow)),
            dict(t0=w(7) - .3, f=live(s_both)), dict(t0=g(7, .55), f=live(s_season)), dict(t0=w(8) - .3, f=live(s_watch)), dict(t0=w(9) - .3, f=live(s_wakes)),
            dict(t0=w(10) - .3, f=live(s_owl))]


def wall(k=1.):
    """The line-up: a wall of planks with height marks, on a jetty; one lamp in a row for each."""
    P.air("nit33", 1.)
    U.planks(-1.5, 4.4, 8, across=True)
    for i in range(21):
        box(O.WOOD(i % 3), None, (-4.2 + .42 * i, 4.2, 1.6), (.405, .06, 3.2), bevel=.006)
    for j in range(7):
        box(U.CREAM(), None, (0, 4.16, .45 + .40 * j), (8.4, .008, .022 if j % 2 else .040), bevel=0)
    for x in (-1.6, .0, 1.6):
        la = K.empty("wl", (x, 3.3, 3.0))
        V.lathe("wl", [(.24, 0), (.21, .06), (.08, .15), (.04, .17), (0, .18)], K.pbr("l_ish", (.020, .13, .07), .25, coat=1.), la, n=50)
        ball(glow("l_ibl", (1, .76, .36), 5.), la, (0, 0, .05), .05)
        K.tube("wl", [(0, 0, .17), (0, 0, 2)], .008, U.IRON(), la)
        l = K.light("SPOT", (0, 0, 0), 190 * k, (1, .80, .46), .08, None, la)
        l.data.spot_size, l.data.spot_blend = 1.3, .6
        l.visible_glossy = False
    K.light("AREA", (-2.4, -.9, 2.4), 95 * k, (1, .84, .58), 1.2, (0, 3, 1)).visible_glossy = False
    K.light("AREA", (2.8, .4, 1.8), 40 * k, (.60, 1, .70), 1.2, (0, 3, 1)).visible_glossy = False


def oildrum(loc=(0, 0, 0), s=1., rot=0.):
    """The barrel: rust red, dented, black syrup runs from its lid; two tired eyes."""
    E = K.empty("drm", loc)
    E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
    V.lathe("drm", [(0, 0), (.34, 0), (.36, .03), (.345, .06), (.345, .30), (.365, .33), (.345, .36), (.345, .64), (.365, .67), (.345, .70), (.345, .94), (.36, .97), (.34, 1.0), (.30, .985), (0, .985)], K.pbr("l_drm", (.33, .085, .018), .45, coat=.4, bump=.5, bscale=9, col2=(.20, .070, .020), cscale=4), E, n=80)
    m = K.pbr("l_oil", (.006, .006, .004), .03, coat=1.)
    V.lathe("dro", [(.33, .995), (.30, 1.02), (.10, 1.035), (0, 1.037)], m, E, n=60)
    q = random.Random(3)
    DR = []
    for i in range(11):
        a = -PI / 2 + q.uniform(-1.9, 1.9)
        l = q.uniform(.15, .55)
        r = .362
        K.tube("drp", [(.33 * math.cos(a), .33 * math.sin(a), 1.02), (r * math.cos(a), r * math.sin(a), .97), (r * math.cos(a), r * math.sin(a), 1 - .6 * l), (r * math.cos(a), r * math.sin(a), 1 - l)], .024, m, E, [1, 1, .8, 1.3])
        DR.append((a, l))
    e = H.Eyes(E, .345, .72, gap=.32, z=.0, brow=mat("l_drb", (.012, .010, .008), .4))
    for y, *_ in e.e:
        y.location.z += .52
    return E, e


def s_line(S, T):
    """I brought all the suspects! Lamps click on one after the other: a stone, a barrel of oil, a cow. Burghi with a clip board walks along like a general."""
    wall()
    s, se = L.stoneguy((-1.55, 3.3, 0), 1.05)
    o, oe = oildrum((0, 3.35, 0), 1.0)
    c, ch, cj, cp = L.cow((1.65, 3.45, 0), .15, .95)
    b = L.burghi()
    L_ = [x for x in bpy.data.objects if x.type == "LIGHT" and x.data.type == "SPOT"]
    L_.sort(key=lambda x: x.parent.location.x)

    def anim(t, lt, u):
        for i, l in enumerate(L_):
            l.data.energy = 190 * (lt > .30 + .38 * i)
        se.set((.5, .1), .55, lt - 1.4, -.8)
        oe.set((.2, 0), .5, lt - 1.8, .5)
        ch.rotation_euler.z = .10 * math.sin(1.4 * t)
        cj.location.x = .03 * math.sin(6 * t)
        k = ease(seg(u, .25, .95))
        bu(T, t, lt, b, lerp(-2.1, 1.0, k), 2.1, .5, z=0, look=(.3, -.1), wide=.95, brow=-.6, tilt=.05 * math.sin(5 * t), arms=(1.3, 2.1), blink=lt - 1.)
        dolly(u, (-1.9, -1.9, 1.6), (.7, -2.1, 1.55), (-.5, 3.2, 1.05), (.25, 3.2, 1.05), 21, (-.05, .04))
        return {}
    return anim


def s_stone(S, T):
    """A stone? Ziad bends down to it with both hands on the knees; the stone looks up, does not blink."""
    wall()
    s, se = L.stoneguy((.42, 2.9, 0), 1.)
    z = L.ziad((-.45, 3.0, 0), .75)

    def anim(t, lt, u):
        se.set((-.7, .7), .7, 9, -.6)
        zi(T, t, z, (.24, -.36, .72, .1, .1), (-.24, -.36, .72, .1, .1), 1, yaw=.10, pitch=.36, lean=.22, brows=1, blink=lt - .8)
        dolly(u, (.15, .35, .75), (.05, .60, .85), (.02, 2.9, .82), (.02, 2.9, .92), 21, (.05, -.05))
        return {}
    return anim


def s_crook(S, T):
    """It has the face of a criminal: very near: the stone's grim face; Burghi's magnifier wanders over scars and moss; one crumb falls off."""
    wall(1.2)
    s, se = L.stoneguy((0, 2.6, .55), 1.15)
    box(O.WOOD(1), None, (0, 2.6, .27), (.9, .8, .55))
    b = L.burghi()
    g = OK.glass_(None, 1.2)
    cr = ball(mat("l_crb", (.12, .11, .05), .9), None, (0, 0, -5), (.03, .025, .025))

    def anim(t, lt, u):
        se.set((.8 * math.sin(1.5 * t), .1), .6, 9, -1.)
        bu(T, t, lt, b, .95, 2.75, -.75, z=.1, look=(-.7, -.1), wide=1.15, brow=-.8, tilt=-.10, arms=(1.95, 1.3), blink=lt - 1.)
        g.location, g.rotation_euler = (lerp(.42, .10, ease(u)), 1.98, 1.05 + .10 * math.sin(2.4 * t)), (0, -.25, 0)
        v = seg(u, .55, .85)
        cr.location = (-.38, 2.2, 1.10 - 1.1 * v * v) if v > 0 else (0, 0, -5)
        dolly(u, (-.55, .15, 1.15), (.0, .55, 1.12), (.15, 2.6, 1.05), (.20, 2.6, 1.08), 22, (-.05, .06))
        return {}
    return anim


def s_photo(S, T):
    """Flash: the police photo: for a blink all three stand in white light, eyes wide: the stone tries to smile."""
    wall(.7)
    s, se = L.stoneguy((-1.0, 3.3, 0), 1.05)
    o, oe = oildrum((0, 3.35, 0), .95)
    c, ch, cj, cp = L.cow((1.15, 3.5, 0), .0, .85)
    F = K.light("AREA", (0, .2, 2.0), 0, (1, .93, .78), .3, (0, 3.3, .9))
    F.visible_glossy = False

    def anim(t, lt, u):
        f = math.exp(-((lt - .30) / .10) ** 2) + .8 * math.exp(-((lt - .52) / .05) ** 2)
        F.data.energy = 900 * f
        w_ = .6 + .9 * (lt > .28)
        se.set((0, 0), w_, 9, .4)
        oe.set((0, 0), w_, 9, .8)
        ch.rotation_euler.x = -.10 * (lt > .28)
        dolly(u, (0, -.45, 1.15), (0, .0, 1.1), (0, 3.3, .85), (0, 3.3, .85), 21, (.0, .03))
        return {}
    return anim


def s_uran(S, T):
    """Uranium in the rocks of the lake: an X-ray look into the stone: inside, small lemon green grains glow and send sparks; Ziad holds the lamp, not convinced."""
    wall(.55)
    s, se = L.stoneguy((.40, 2.8, .55), 1.1)
    box(O.WOOD(1), None, (.40, 2.8, .27), (1.0, .8, .55))
    ob = [x for x in bpy.data.objects if x.name.startswith("sgy") and x.type == "MESH"][0]
    ob.data.materials[0] = K.pbr("l_xry", (.10, .12, .055), .4, coat=.4, alpha=.42, bump=.6, bscale=3)
    q = np.random.default_rng(3)
    n = 60
    p = q.normal(size=(n, 3))
    p = p / np.linalg.norm(p, axis=1)[:, None] * (q.random(n) ** .5)[:, None] * .34 * np.array((1.1, .85, 1.0)) + np.array((.40, 2.8, 1.02))
    D = W.Dots(n, (.62, 1, .10), 2.4, "urn")
    M_ = 50
    R = W.Dots(M_, (.80, 1, .25), 4., "ury")
    d = q.normal(size=(M_, 3))
    d /= np.linalg.norm(d, axis=1)[:, None]
    f0 = q.random(M_)
    z = L.ziad((-.62, 2.95, 0), .5)
    lg = K.light("POINT", (.40, 2.2, 1.0), 14, (.70, 1, .22), .1)
    lg.visible_glossy = False

    def anim(t, lt, u):
        se.set((-.5, .2), .7, lt - 1.4, -.2)
        D.set(p, .016 + .010 * np.sin(5 * t + np.arange(n)))
        v = (f0 + .8 * t) % 1
        R.set(p[:M_] + d * (v * .7)[:, None], .010 * np.sin(PI * v))
        lg.data.energy = 12 + 4 * math.sin(6 * t)
        zi(T, t, z, (.50, -.32, 1.18, .1, .8), RR, 1, yaw=.30, pitch=.08, brows=.2, blink=lt - 1.1)
        dolly(u, (.75, .05, 1.35), (.15, .15, 1.40), (.02, 2.8, 1.16), (.0, 2.8, 1.18), 21, (-.05, .05))
        return {}
    return anim


def s_sticky(S, T):
    """Black and sticky! Burghi's claw touches the barrel: threads as from honey; he pulls, it pulls back; plop, his cap sits on the barrel."""
    wall(1.1)
    o, oe = oildrum((.45, 2.8, 0), 1.05)
    b = L.burghi()
    m = bpy.data.materials["l_oil"]
    TH = [K.tube("thr", [(0, 0, 0)] * 5, .013, m, None, [1.4, .7, .5, .7, 1.4]) for _ in range(4)]

    def anim(t, lt, u):
        oe.set((-.6, .1), 1.0, lt - 1.2, .3)
        k = .5 + .5 * math.sin(3.2 * t)
        x = lerp(-.42, -.62, k)
        bu(T, t, lt, b, x, 2.7, .55, z=0, look=(.8, -.1), wide=1.15, brow=.9, tilt=-.14 * k, arms=(1.4, 1.75), blink=lt - .9)
        o.rotation_euler.y = -.06 * k
        for i, h in enumerate(TH):
            a = np.array((x + .46, 2.38, 1.02 + .05 * (i - 1.5)))
            e = np.array((.12, 2.55, .86 + .10 * i))
            A.pts(h, [tuple(a + (e - a) * j / 4 - np.array((0, 0, (.05 + .10 * (1 - k)) * math.sin(PI * j / 4)))) for j in range(5)])
        dolly(u, (.55, -.1, 1.15), (.05, .25, 1.15), (.0, 2.7, .95), (-.05, 2.7, .98), 21, (.05, -.05))
        return {}
    return anim


def s_oil(S, T):
    """That is oil: the lake from above in the dusk: hundreds of small towers stand in it, nodding pumps; a black drop as big as a house hangs over it with a question."""
    oc = L.lake(1., "dsk33")
    q = random.Random(5)
    WK = []
    for i in range(34):
        x, y = q.uniform(-13, 13), q.uniform(5, 30)
        if abs(x - .5) < 1.4 and y < 12:
            continue
        e = K.empty("der", (x, y, 0))
        h = q.uniform(1.4, 2.4)
        for a, b_ in ((-1, -1), (-1, 1), (1, -1), (1, 1)):
            K.tube("der", [(.42 * a, .42 * b_, -.4), (.07 * a, .07 * b_, h)], .022, U.IRON(), e)
        for j in range(4):
            r = .42 - .35 * (j + .6) / 4.4
            zz = h * (j + .6) / 4.4
            for a, b_, c_, d_ in ((-1, -1, 1, -1), (1, -1, 1, 1), (1, 1, -1, 1), (-1, 1, -1, -1)):
                K.tube("der", [(r * a, r * b_, zz), (r * c_, r * d_, zz)], .010, U.IRON(), e)
        if i % 3 == 0:
            ball(glow("l_drl", (1, .52, .10), 5.), e, (0, 0, h + .05), .045)
        if i % 2 == 0:
            k = K.empty("nod", (.0, -.1, h * .55), e)
            K.tube("nod", [(-.55, 0, 0), (.55, 0, .05)], .040, U.TERRA(), k)
            ball(U.TERRA(), k, (-.60, 0, -.08), (.09, .06, .16))
            WK.append((k, q.uniform(0, 6)))

    def anim(t, lt, u):
        oc.set(t, .045)
        for k, a in WK:
            k.rotation_euler.y = .30 * math.sin(1.9 * t + a)
        dolly(u, (-2.2, -2.2, 2.5), (1.2, 1.5, 3.2), (.5, 12, .9), (.9, 16, .9), 21, (-.07, .05))
        return {}
    return anim


def s_cow(S, T):
    """The cow gave me a strange look: they stand face to face; she chews; stops; looks sideways, very slowly; chews on. Burghi writes that down."""
    wall(1.1)
    c, h, j, pu = L.cow((.62, 3.2, 0), -.55, 1.)
    b = L.burghi()
    X0 = [p.location.x for p in pu]

    def anim(t, lt, u):
        st = .45 < u < .78
        j.location.x = 0 if st else .045 * math.sin(6.5 * t)
        j.location.z = -.12 - (0 if st else .015 * abs(math.sin(6.5 * t)))
        for p, x in zip(pu, X0):
            p.location.x = x + lerp(.012, -.030, ease(seg(u, .45, .60)))
        h.rotation_euler = (.0, .05 * math.sin(t), .10 * seg(u, .45, .6))
        bu(T, t, lt, b, -.78, 2.75, .60, z=0, look=(.8, .1), wide=.8 + .4 * st, brow=-.9, tilt=.12, nod=.05, arms=(1.4, 1.5 + .2 * math.sin(14 * t) * (u > .6)), blink=lt - 1.4)
        dolly(u, (.15, -.65, 1.15), (.0, -.20, 1.20), (-.02, 3, 1.0), (.0, 3, 1.10), 21, (-.05, .05))
        return {}
    return anim


def s_both(S, T):
    """Stone and oil are here night and day: the same place on the shore: the sun runs over it, the Moon runs over it, stone and barrel sit there and play... look straight ahead."""
    oc = L.lake(.9)
    s, se = L.stoneguy((-.55, 3.4, .0), 1.)
    o, oe = oildrum((.55, 3.45, .0), .92)
    U.planks(2.6, 4.4, 3.4, z=.0)
    S_ = K.light("SUN", (0, 0, 20), 0, (1, .84, .54), .05, (0, 0, 0))
    S_.visible_glossy = False
    su = ball(glow("l_su2", (1, .62, .14), 4.), None, (0, 40, -9), (2.2, .4, 2.2))
    mo = ball(glow("l_mo2", (.86, .92, .74), 1.6), None, (0, 40, -9), (1.5, .4, 1.5))
    L.key(.8, (0, 3.4, .7))

    def anim(t, lt, u):
        oc.set(1.5 * t, .04)
        a = 2 * PI * (1.6 * u + .02)
        su.location = (-15 * math.cos(a), 40, 11 * math.sin(a))
        mo.location = (15 * math.cos(a), 40, -11 * math.sin(a))
        d = max(0, math.sin(a))
        S_.data.energy = 2.6 * d
        S_.rotation_euler = (.75, -1.1 * math.cos(a), 0)
        se.set((0, 0), .7, (lt * .8) % 1.6, -.5)
        oe.set((0, 0), .6, (lt * .8 + .5) % 1.9, .5)
        dolly(u, (-.35, -.9, 1.0), (.35, -1.0, 1.0), (0, 4, .85), (0, 4, .90), 21, (-.03, .03))
        return {}
    return anim


def s_season(S, T):
    """But the lightning has an hour and a season: Ziad with the big clock in one arm and the storm behind him, which goes on exactly as he taps on seven."""
    oc = L.lake(.95)
    st = L.Storm(c=(3, 34), watt=1.2)
    U.planks(2.2, 4.2, 3.4, z=.0)
    z = L.ziad((-.42, 3.0, 0), .1)
    c = L.Clock(None, (.50, 3.1, 0), 1.0, -.15)
    L.key(1.25, (0, 3, 1.3))

    def anim(t, lt, u):
        oc.set(t, .04)
        k = u > .50
        st.set(t, 1.4 * k, [(.52 * D_, 0), (.70 * D_, 3)], lt, rate=1.5)
        c.set(lerp(6.6, 7, ease(seg(u, .05, .48))), math.sin(PI * seg(u, .46, .62)))
        zi(T, t, z, (.56, -.24, 1.12, .1, .2), RR, 1, yaw=lerp(.35, -.02, seg(u, .55, .7)), brows=.7, blink=lt - .8)
        dolly(u, (.55, -.35, 1.45), (.20, -.15, 1.50), (.10, 3.1, 1.28), (.12, 3.2, 1.36), 21, (.04, -.04))
        return {}
    D_ = max(1., T.we(7) - (T.w(7) + (T.we(7) - T.w(7)) * .55))
    return anim


def s_watch(S, T):
    """A stone wears no watch: Burghi lifts the stone's little... looks for a wrist on it; finds none; puts his own wrist watch on its head like a crown."""
    wall(1.2)
    s, se = L.stoneguy((.38, 2.7, .35), 1.05)
    box(O.WOOD(1), None, (.38, 2.7, .17), (.95, .8, .35))
    b = L.burghi()
    w_ = K.empty("wtc", (0, 0, 0))
    ring(U.TERRA(), w_, (0, 0, 0), .20, .020)
    cyl(U.GOLD(), w_, (0, -.205, 0), .065, .022, (PI / 2, 0, 0))
    cyl(U.CREAM(), w_, (0, -.218, 0), .052, .01, (PI / 2, 0, 0))
    box(O.INK(), w_, (0, -.226, .018), (.007, .004, .040), bevel=0)
    box(O.INK(), w_, (.012, -.226, 0), (.026, .004, .007), bevel=0)

    def anim(t, lt, u):
        k = ease(seg(u, .55, .80))
        se.set((-.3, lerp(-.1, .9, k)), .75, lt - 1.8, lerp(-.8, .6, k))
        bu(T, t, lt, b, -.60, 2.6, .55, z=0, look=(.8, lerp(-.6, .1, k)), wide=.95, brow=lerp(.9, .2, k), tilt=.14 * math.sin(2.4 * t) * (1 - k), nod=.10, arms=(1.3, 1.45 + .7 * k), blink=lt - 1.)
        w_.location = tuple(l3((-.20, 2.2, 1.02), (.38, 2.66, 1.235), k) + np.array((0, 0, .25 * math.sin(PI * k)))) if u > .5 else (-.20, 2.2, 1.02)
        w_.rotation_euler = (.10, .3 * (1 - k), .1)
        dolly(u, (.45, -.15, 1.15), (.10, .15, 1.15), (-.05, 2.7, .95), (-.02, 2.7, 1.0), 21, (-.05, .05))
        return {}
    return anim


def s_wakes(S, T):
    """Something that wakes with the night: Ziad thinks, finger at the chin; behind him the day goes out; in the dark over his head two round orange eyes open."""
    P.air("nit33", 1.)
    U.planks(-1, 4.4, 6)
    for i in range(15):
        box(O.WOOD(i % 3), None, (-2.95 + .42 * i, 4.2, 1.6), (.405, .06, 3.2), bevel=.006)
    K.tube("bra", [(-.6, 3.8, 2.02), (.4, 3.55, 2.06), (1.5, 3.5, 2.0)], .045, O.WOOD(2), None, [1.2, 1, .5])
    z = L.ziad((-.15, 2.9, 0), .15)
    ow, oh = L.owl(None, (.52, 3.50, 2.10), 1.05)
    k_ = K.light("AREA", (-2.2, -.4, 2.6), 120, (1, .82, .56), 1., (0, 3, 1.4))
    k_.visible_glossy = False

    def anim(t, lt, u):
        k = seg(u, .25, .7)
        k_.data.energy = lerp(130, 48, k)
        H.power(bpy.data.materials["l_owe"], 2.6 * seg(u, .55, .62))
        oh.rotation_euler.z = .5 * math.sin(1.2 * t) * (u > .7)
        zi(T, t, z, (.12, -.34, 1.40, .5, .15), (-.10, -.30, 1.12, .2, .1), 1, yaw=.15, pitch=-.06, tilt=.08, brows=.3, blink=lt - 1.1)
        dolly(u, (.40, -.05, 1.50), (.05, .10, 1.62), (.0, 2.9, 1.52), (.12, 3, 1.72), 21, (-.05, .04))
        return {}
    return anim


def s_owl(S, T):
    """I know, the owl! Burghi shines his lamp up: the owl turns her head right round, looks at the camera, and shuts one eye."""
    P.air("nit33", 1.)
    K.tube("bra", [(-1.6, 3.2, 1.55), (.3, 3.0, 1.62), (1.8, 3.1, 1.50)], .055, O.WOOD(2), None, [1.2, 1, .5])
    q = random.Random(2)
    for i in range(34):
        x = q.uniform(-1.6, 1.8)
        ball(mat("l_lea%d" % (i % 2), ((.040, .16, .035), (.09, .20, .030))[i % 2], .6), None, (x, 3.1 + q.uniform(-.1, .2), 1.55 + q.uniform(-.16, .20)), (.10, .012, .045), (q.uniform(-1, 1), q.uniform(-1, 1), q.uniform(-1, 1)))
    ow, oh = L.owl(None, (.42, 2.98, 1.66), 1.5)
    b = L.burghi()
    L.key(1.2, (0, 2.8, 1.3))
    sp = K.light("SPOT", (-.4, 2.0, 1.2), 0, (1, .84, .50), .05, (.42, 2.98, 2.2))
    sp.data.spot_size = .7
    sp.visible_glossy = False

    def anim(t, lt, u):
        on = u > .12
        sp.data.energy = 150 * on
        H.power(bpy.data.materials["l_owe"], .9 + .8 * on)
        a = ease(seg(u, .30, .62))
        oh.rotation_euler = (0, 0, PI * (1 - a) * 1. + .0)
        ow.scale = (1.5, 1.5, 1.5 * (1 + .02 * math.sin(3 * t)))
        bu(T, t, lt, b, -.55, 2.65, .45, z=.0, look=(.6, .8), wide=1.3, brow=.8, tilt=.06, arms=(1.4, 2.3), blink=lt - 1.)
        dolly(u, (-.35, -.35, 1.15), (.12, .10, 1.50), (-.05, 2.9, 1.55), (.12, 2.9, 1.85), 21, (.05, -.05))
        return {}
    return anim
