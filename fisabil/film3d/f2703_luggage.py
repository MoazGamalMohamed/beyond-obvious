"""FILM 27, scene 3: forbidden luggage. Every gram has a price: before the journey his stomach, his guts, his liver and his kidneys grow small."""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import lost as O
    import neigh as G
    import godwit as P
    import island as N
    import store as I
    import taiga as A
    import club as Q
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import radio as D
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Quaternion, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
    mat = R.mat
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
PI = math.pi
SOURCES = [(3, 3, "USGS"), (5, 5, "USGS")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_belt)), dict(t0=w(0) - .3, f=live(s_why)), dict(t0=w(1) - .3, f=live(s_gram)), dict(t0=g(1, .55), f=live(s_look)), dict(t0=w(2) - .3, f=live(s_stomach)), dict(t0=w(3) - .3, f=live(s_screen)),
            dict(t0=w(4) - .3, f=live(s_liver)), dict(t0=w(5) - .3, f=live(s_kidneys)), dict(t0=g(5, .50), f=live(s_jars)), dict(t0=w(6) - .3, f=live(s_hungry)), dict(t0=w(7) - .3, f=live(s_nokitchen)), dict(t0=w(8) - .3, f=live(s_mine)),
            dict(t0=g(8, .62), f=live(s_duck))]


def officer(loc=(0, 0, 0), s=2.2, rot=0.):
    """The customs officer: a crab with a bottle green cap."""
    import aqua as AQ
    E, mv = AQ.crab(None, (.62, .155, .030), s)
    E.location, E.rotation_euler.z = loc, rot
    V.lathe("cap", [(.055, .225), (.058, .232), (.050, .250), (.070, .275), (.060, .290), (0, .292)], mat("g_gre", (.030, .20, .13), .35, coat=.8), E, n=50)
    K.prim("cylinder", "cap", G.INK(), E, loc=(0, -.055, .232), rot=(.25, 0, 0), radius=.045, depth=.006, vertices=40)
    K.prim("uv_sphere", "cap", O.GOLD(), E, loc=(0, -.062, .262), radius=.010, segments=14, ring_count=8)
    return E, mv


def nosign(par=None, r=.16):
    """The round sign: no."""
    E = K.empty("nsg", (0, 0, 0), par)
    m = mat("g_no", (.62, .080, .020), .4, coat=.6)
    K.prim("cylinder", "ns", O.IVOR(), E, rot=(PI / 2, 0, 0), radius=r, depth=.02, vertices=70, bevel=.004)
    K.prim("torus", "ns", m, E, loc=(0, -.012, 0), rot=(PI / 2, 0, 0), major_radius=r * .88, minor_radius=r * .13, major_segments=70)
    K.prim("cube", "ns", m, E, loc=(0, -.016, 0), rot=(0, .78, 0), scale=(r * .82, .008, r * .12), size=2)
    return E


def s_belt(S, T):
    """A baggage belt runs towards us; small cases jolt past; a great wooden stamp comes down: no, no, no."""
    P.hall()
    I.belt(-4, 4, 1.0, .62)
    CS = [O.case(s, c) for s, c in ((1.1, (.30, .11, .03)), (.9, (.46, .115, .022)), (1.2, (.10, .18, .08)), (.85, (.55, .30, .06)), (1.05, (.30, .11, .03)))]
    NG = [nosign(c, .095) for c in CS]
    H = K.empty("stm", (0, .95, 0))
    K.prim("cylinder", "st", O.BRASS(), H, loc=(0, 0, 1.55), radius=.045, depth=1.6, vertices=30)
    K.prim("cylinder", "st", O.WOOD(1), H, loc=(0, 0, .74), radius=.16, depth=.10, vertices=60, bevel=.015)
    E, mv = officer((-1.05, 1.75, .35), 2.6, .3)
    K.prim("cube", "pd", O.WOOD(1), None, loc=(-1.05, 1.75, .17), scale=(.55, .35, .17), size=2, bevel=.02)

    def anim(t, lt, u):
        v = 1.15
        p = (lt * v / 1.0) % 1
        hit = math.exp(-((p - .5) / .10) ** 2)
        H.location.z = .52 - .50 * hit
        for i, (c, n) in enumerate(zip(CS, NG)):
            x = -2.5 + (i * 1.0 + 1.15 * lt) % 5
            c.location, c.rotation_euler = (x, .98, .655 + .012 * abs(math.sin(20 * lt + i))), (.02 * math.sin(17 * lt + i), 0, .08 * math.sin(i))
            n.location, n.rotation_euler = (0, -.10, .15), (0, 0, 0)
            for o in O.under(n):
                o.hide_render = x < .02
        mv(t, .5 + .5 * math.sin(6 * lt), 1.4)
        cam((lerp(2.0, -.5, u), lerp(-1.0, -1.35, u), lerp(.95, 1.35, u)), (lerp(.2, -.1, u), 1.0, .92), 20, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_why(S, T):
    """Why do you take his bag away?! A tug of war over a small brown case: Burghi on one side, a crab with an officer's cap on the other; B6 watches, left, right."""
    P.hall(seed=2)
    I.belt(-4, 4, 1.45, .55)
    b = P.burghi()
    c = O.case(1.25, (.30, .11, .030))
    E, mv = officer((.80, .85, .45), 2.6, -.9)
    K.prim("cube", "pd", O.WOOD(1), None, loc=(.85, .95, .22), scale=(.42, .36, .22), size=2, bevel=.02)
    B = P.Bird(1., "stand", (.10, 1.45, .585), .0)

    def anim(t, lt, u):
        s = math.sin(5.2 * lt)
        bu(T, t, lt, b, -.62 + .05 * s, .78, .75, z=.04, look=(.5, .1), wide=.7, brow=-1, tilt=.10 * s, arms=(1.4, 1.75), blink=lt - .9)
        c.location, c.rotation_euler = (.08 + .07 * s, .62, .60), (0, .06 * s, .1)
        mv(t, .8, 1.5)
        E.location.x = .80 + .07 * s
        B.set(t, look=(-.9 * s, -.4), yaw=.3 * s, nod=.15, wide=.7, brow=-.6, blink=(lt - 1.) % 2.2, wind=.2)
        cam((lerp(-.6, .5, u), lerp(-1.75, -1.35, u), lerp(1.2, 1.35, u)), (.05, .9, .92), 20, roll=lerp(-.06, .05, u) + .015 * s)
        return {}
    return anim


def s_gram(S, T):
    """Because every gram has its price: a fine balance; in one pan one single feather, in the other gold coins drop, one, two, three, until they hang level."""
    P.hall(.9, seed=3)
    O.counter((0, 1.15, 0), 2.4, .72, bell=False)
    C_ = I.Scale((0, 1.05, .735))
    C_.E.scale = (.42,) * 3
    B, B1 = (K.empty("pn", (0, 0, 0), C_.P[i][0]) for i in (0, 1))
    B.scale = B1.scale = (2.5,) * 3
    f = K.mesh("ftr", P.leaves([(-.15, -.02, .05)], [(.97, .0, .24)], [(-.24, 0, .97)], .36, .055, .25), P.lfaces(1), P.FM["mid"](), B)
    f.modifiers.new("s", "SOLIDIFY").thickness = .004
    K.tube("ftr", [(-.19, -.02, .035), (.0, -.02, .10), (.17, -.02, .17)], .004, O.IVOR(), B)
    CO = [K.prim("cylinder", "coi", O.GOLD(), B1, radius=.055, depth=.014, vertices=50, bevel=.004) for _ in range(6)]
    K.light("AREA", (-.9, -.3, 2.1), 40, (1, .80, .5), .7, (0, 1.05, 1.2))

    def anim(t, lt, u):
        n = 0
        for i, c in enumerate(CO):
            a = .10 + .11 * i
            k = seg(u, a, a + .07)
            n += k >= 1
            c.location = (.05 * math.sin(2.1 * i), .05 * math.cos(2.1 * i), lerp(.75, .0 + .015 * (i // 2), k * k))
            c.rotation_euler = (4 * (1 - k), 0, 0)
        C_.set(lerp(-.62, .0, ease(n / 6)) + .06 * math.sin(6 * lt) * (1 - u))
        cam((lerp(.85, -.35, u), lerp(-.55, -.35, u), lerp(1.05, 1.45, u)), (0, 1.05, lerp(1.28, 1.26, u)), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_look(S, T):
    """Look what he leaves behind. Ziad lifts the lid of the case; a warm light comes out of it; B6 looks to the side, embarrassed."""
    P.hall(.9, seed=4)
    O.counter((0, 1.05, 0), 2.6, .70, bell=False)
    BG, f = P.openbag(1.0)
    BG.location = (.05, .95, .715)
    z = P.ziad((-.55, 1.62, 0), .30)
    B = P.Bird(1.05, "stand", (.92, 1.05, .715), -.35)
    l = K.light("POINT", (.05, .92, .95), 0, (1, .58, .18), .12)

    def anim(t, lt, u):
        k = ease(seg(u, .10, .55))
        f(k)
        l.data.energy = 7 * k
        bpy.context.view_layer.update()
        zi(T, t, z, A.grip(z, Vector((-.30, 1.02 + .20 * k, 1.02 + .30 * k)), .0, .8), None, 1, yaw=.25, pitch=.26, brows=.6, blink=lt - .8)
        B.set(t, look=(.8, .5), yaw=.55, nod=-.10, wide=.0, brow=-.7, blink=(lt - .6) % 1.6, wind=.2)
        cam((lerp(-.85, .30, u), lerp(-.95, -.65, u), lerp(1.30, 1.55, u)), (.08, 1.15, 1.10), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_stomach(S, T):
    """This... is his stomach?! In the red-gold lining of the case a plump stomach blinks up, yawns, waves with its thin end; Burghi's eyes stand right over it."""
    P.hall(.9, seed=5)
    O.counter((0, .95, 0), 2.6, .66, bell=False)
    BG, f = P.openbag(1.05)
    BG.location = (0, .80, .675)
    f(1)
    S_ = P.Organ("stomach", (-.03, .84, .72), 1.0)
    b = P.burghi()
    K.light("AREA", (.8, -.5, 1.8), 30, (1, .78, .46), .7, (0, .85, .9))

    def anim(t, lt, u):
        S_.set(t, look=(.2, .9), wide=.4, blink=(lt - .8) % 1.7, hop=.3 * (u > .5))
        S_.B.rotation_euler.y = .08 * math.sin(3 * t)
        k = ease(seg(u, .05, .35))
        bu(T, t, lt, b, lerp(1.05, .82, k), .92, -.75, z=.62, look=(-.6, -.8), wide=1, brow=-1, nod=.20 * k, tilt=lerp(0, -.10, k), arms=(2.3, 2.0), blink=lt - 1.2)
        cam((lerp(-.75, .15, u), lerp(-.55, -.35, u), lerp(1.55, 1.35, u)), (.28, 1.0, 1.32), 18, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_screen(S, T):
    """His stomach and his guts: the glass screen over the baggage belt: the bird as a green shadow; inside him glow a stomach and a coil of gut; they shrink, shrink, and honey yellow butter fills the place."""
    P.hall(.55, seed=6)
    I.belt(-4, 4, 1.5, .42)
    fr = mat("g_gre", (.030, .20, .13), .35, coat=.8)
    for x, z, a, h in ((-1.25, 1.35, .10, .95), (1.25, 1.35, .10, .95), (0, 2.28, 1.349, .11), (0, .46, 1.349, .09)):
        K.prim("cube", "scr", fr, None, loc=(x, 1.0, z), scale=(a, .16 if a > 1 else .148, h), size=2, bevel=.02)
    K.prim("cube", "scr", K.pbr("g_scr", (.010, .070, .048), .15, coat=1., emit=(.012, .11, .072), es=.7), None, loc=(0, 1.08, 1.36), scale=(1.18, .01, .86), size=2)
    for i in range(1, 10):
        for a, b in (((-1.18 + .236 * i, 1.06, .52), (.002, .002, .84)),):
            K.prim("cube", "scr", K.pbr("g_grd", (.02, .20, .13), .5, emit=(.02, .25, .16), es=.35), None, loc=(a[0], a[1], 1.36), scale=b, size=2)
    y = .98
    gh = K.pbr("g_gho", (.05, .38, .25), .4, emit=(.035, .36, .22), es=.55)
    q = np.linspace(0, 1, 60)
    c, r, hd = P.CL["stand"]
    x = np.linspace(0, 1, len(c))
    cy, cz, rr = np.interp(q, x, [p[0] for p in c]), np.interp(q, x, [p[1] for p in c]), np.interp(q, x, r)
    s = 2.0
    bird = K.empty("sbr", (.12, y, 1.30))

    def body(fat):
        ty, tz = np.gradient(cy), np.gradient(cz)
        l = np.hypot(ty, tz)
        w = 1 - np.clip((cz - .08) / .14, 0, 1)
        R_ = rr * (1 + (fat - 1) * w)
        a, b_ = np.column_stack([cy - tz / l * R_, cz + ty / l * R_]), np.column_stack([cy + tz / l * R_, cz - ty / l * R_])
        return np.stack([np.column_stack([a[:, 0] * s, 0 * a[:, 0], a[:, 1] * s]), np.column_stack([b_[:, 0] * s, 0 * a[:, 0], b_[:, 1] * s])], 1).reshape(-1, 3)
    bo = K.mesh("sb", body(1.), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(59)], gh, bird, smooth=False)
    K.prim("cylinder", "sb", gh, bird, loc=(hd[0] * s, 0, hd[1] * s), rot=(PI / 2, 0, 0), radius=.155, depth=.004, vertices=60)
    K.tube("sb", [(hd[0] * s - .12, 0, hd[1] * s), (hd[0] * s - .45, 0, hd[1] * s - .02), (hd[0] * s - .85, 0, hd[1] * s + .06)], .024, gh, bird, [1.2, .8, .3])
    for d in (-.06, .10):
        K.tube("sb", [(.05 + d, 0, -.20), (.12 + d, 0, -.45), (.04 + d, 0, -.74)], .016, gh, bird)
    ST, GT = P.Organ("stomach", (-.16, -.05, -.20), .72, 0, bird), P.Organ("gut", (.22, -.06, -.20), .74, 0, bird)
    GT.B.rotation_euler.x = 0
    bt = K.pbr("g_btg", (1, .60, .08), .4, emit=(1, .50, .04), es=.55)
    q_ = np.random.default_rng(4)
    n = 420
    a, b_ = q_.uniform(4, 40, n).astype(int), q_.uniform(-.88, .88, n)
    D_ = W.Dots(n, (1, .56, .06), .45, "g_bdt", bird)
    od = q_.random(n)
    K.light("AREA", (0, -1.2, 1.8), 14, (.7, 1, .8), 1., (0, 1, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .16, .82))
        fat = lerp(1.05, 1.55, k)
        A.put(bo, body(fat))
        ST.set(t, look=(0, -.5 * k), blink=(lt - .7) % 1.8, wide=.4, k=lerp(1.12, .42, k))
        GT.set(t, look=(0, .3), blink=(lt - 1.1) % 1.9, wide=.4, k=lerp(1.15, .40, k))
        w_ = 1 - np.clip((cz - .08) / .14, 0, 1)
        R_ = (rr * (1 + (fat - 1) * w_))[a] * s * b_
        Pq = np.column_stack([cy[a] * s, np.full(n, .006), cz[a] * s + R_])
        D_.set(Pq, .040 * np.clip((k * 1.25 - od) * 5, 0, 1))
        bird.location.x = lerp(.35, .05, u)
        cam((lerp(-.75, .35, u), lerp(-1.65, -1.05, u), lerp(1.05, 1.45, u)), (0, 1.0, 1.33), 21, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_liver(S, T):
    """And his liver too is in the bag? Burghi pulls out a second drawer: there sleeps a dark liver under a blanket, a green sleeping mask on; he lays a finger... a claw on his mouth."""
    P.hall(.9, seed=7)
    E = K.empty("dwr", (.12, .95, .86))
    for x, y, a, h in ((-.36, 0, .02, .26), (.36, 0, .02, .26), (0, .25, .36, .02)):
        K.prim("cube", "dr", O.WOOD(1), E, loc=(x, y, .09), scale=(a, h, .11), size=2, bevel=.006)
    K.prim("cube", "dr", O.WOOD(1), E, loc=(0, -.26, .10), scale=(.40, .02, .15), size=2, bevel=.01)
    K.prim("cube", "dr", O.WOOD(1), E, loc=(0, 0, -.01), scale=(.36, .26, .012), size=2)
    K.prim("uv_sphere", "dr", O.BRASS(), E, loc=(0, -.30, .10), radius=.030, segments=24, ring_count=16)
    K.prim("cube", "dr", O.WOOD(2), None, loc=(.12, 1.10, .42), scale=(.46, .42, .42), size=2, bevel=.02)
    L_ = P.Organ("liver", (.02, -.02, .03), 1.15, 0, E, mask=True)
    o = K.mesh("blk", [(0, 0, 0)] * (24 * 12), [(j * 24 + i, j * 24 + i + 1, (j + 1) * 24 + i + 1, (j + 1) * 24 + i) for j in range(11) for i in range(23)], P.SAFF(), E)
    o.modifiers.new("s", "SOLIDIFY").thickness = .012
    b = P.burghi()

    def anim(t, lt, u):
        L_.set(t, blink=.09)
        X_, V_ = np.meshgrid(np.linspace(-1, 1, 24), np.linspace(0, 1, 12))
        z = .16 * np.sqrt(np.maximum(0, 1 - (X_ * .95) ** 2)) * (1 + .06 * math.sin(3.1 * t)) + .06
        A.put(o, np.stack([.02 + X_ * .30, -.20 + .12 * (1 - V_) - .05 * np.sin(PI * V_), z * (1 - .55 * V_) + .010 * np.sin(9 * X_)], -1).reshape(-1, 3))
        E.location.y = lerp(1.15, .78, ease(seg(u, .0, .35)))
        k = ease(seg(u, .5, .65))
        bu(T, t, lt, b, -.62, 1.0, .55, z=.05, look=(.6, -.5), wide=.5, brow=lerp(-.6, .4, k), nod=.14, tilt=.06, arms=(1.2, lerp(1.6, 2.2, k)), blink=lt - 1.0)
        cam((lerp(.95, -.05, u), lerp(-.85, -.55, u), lerp(1.75, 2.05, u)), (-.12, .95, 1.02), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_kidneys(S, T):
    """And the two kidneys with it: two small red-brown twins with a suitcase hop hand in hand along the counter into their locker."""
    P.hall(.9, seed=8)
    O.counter((0, 1.0, 0), 3.2, .66, bell=True)
    K1, K2 = P.Organ("kidney", (0, .85, .68), 1.15), P.Organ("kidney", (0, .85, .68), 1.15)
    K2.B.scale.x = -1
    c = O.case(.55, (.55, .30, .06))

    def anim(t, lt, u):
        x = lerp(.62, -.42, u)
        for i, o in enumerate((K1, K2)):
            o.E.location = (x + (.15 if i else -.15), .82, .672)
            o.set(t + i, look=(-.7, .2), blink=(lt - .5 - .4 * i) % 1.7, wide=.3, hop=1.)
            o.B.location.z = .09 * abs(math.sin(6.5 * lt + i * PI / 2))
            o.B.rotation_euler.y = .16 * math.sin(6.5 * lt + i)
            if i:
                o.B.scale.x *= -1
        c.location, c.rotation_euler = (x + .42, .78, .672 + .05 * abs(math.sin(6.5 * lt + 1))), (0, .1 * math.sin(6.5 * lt), 0)
        cam((lerp(.65, -.55, u), lerp(-.75, -.55, u), lerp(.95, 1.15, u)), (lerp(.32, -.18, u), .95, .86), 22, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_jars(S, T):
    """They all get smaller. The four on a shelf from big to small, one after the other they shrink with a pop, and look at each other."""
    P.hall(.9, seed=9)
    K.prim("cube", "shf", O.WOOD(1), None, loc=(0, 1.35, .72), scale=(1.45, .28, .04), size=2, bevel=.015)
    for x in (-1.1, 1.1):
        K.tube("shf", [(x, 1.6, .30), (x, 1.40, .45), (x, 1.15, .69)], .025, O.BRASS(), None)
    OO = [P.Organ(k, (x, 1.32, .765), s) for k, x, s in (("stomach", -.98, 1.25), ("gut", -.28, 1.15), ("liver", .42, 1.25), ("kidney", 1.02, 1.45))]

    def anim(t, lt, u):
        for i, o in enumerate(OO):
            a = .12 + .17 * i
            k = seg(u, a, a + .13)
            q = 1 - math.exp(-5 * k) * math.cos(11 * k) if k else 0
            o.set(t + i, look=(math.sin(2 * t + i), -.3 * k), wide=.8 * (0 < k < 1), blink=(lt - .5 * i) % 2.1, k=lerp(1.12, .50, q))
        cam((lerp(-1.15, .75, u), lerp(-.75, -.95, u), lerp(1.25, 1.10, u)), (lerp(-.45, .35, u), 1.3, .95), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_hungry(S, T):
    """And if he gets hungry on the way? Burghi has packed a sandwich as high as himself for the bird; the crab stamps it: no."""
    P.hall(.95, seed=10)
    b = P.burghi()
    E = K.empty("snd", (0, 0, 0))
    q = random.Random(8)
    z = 0
    for i in range(9):
        c = [None, (.10, .30, .05), (.72, .16, .03), (.86, .60, .16)][i % 4]
        if c is None:
            K.prim("cube", "sn", K.pbr("g_to", (.62, .34, .10), .9, bump=.8, bscale=30, col2=(.78, .50, .20), cscale=5), E, loc=(q.uniform(-.02, .02), 0, z + .03), rot=(0, 0, q.uniform(-.2, .2)), scale=(.17, .15, .03), size=2, bevel=.025)
            z += .06
        else:
            K.prim("cylinder", "sn", mat("g_sn%d" % (i % 4), c, .5, coat=.4, bump=.4, bscale=14), E, loc=(q.uniform(-.02, .02), 0, z + .014), rot=(q.uniform(-.06, .06), q.uniform(-.06, .06), 0), radius=.175, depth=.028, vertices=50, bevel=.008)
            z += .030
    K.prim("cube", "sn", K.pbr("g_to", (.62, .34, .10), .9), E, loc=(0, 0, z + .03), scale=(.17, .15, .03), size=2, bevel=.025)
    OF, mv = officer((.95, .72, .42), 2.4, -.5)
    K.prim("cube", "pd", O.WOOD(1), None, loc=(.95, .85, .20), scale=(.42, .34, .21), size=2, bevel=.02)
    N_ = nosign(None, .17)

    def anim(t, lt, u):
        s = math.sin(4 * lt)
        bu(T, t, lt, b, -.16, .98, .05, z=.04, look=(.2 - .9 * (u > .4), .1), wide=.6, brow=.7, tilt=.08 * s, arms=(1.55, 1.55), blink=lt - .9)
        E.location, E.rotation_euler = (-.80 + .02 * s, .66, .70), (0, .06 * s, .1)
        k = ease(seg(u, .55, .70))
        mv(t, k, 1.)
        N_.location, N_.rotation_euler = (lerp(1.0, .80, k), .45, lerp(.70, 1.22, k)), (0, .12 * math.sin(9 * lt) * k, 0)
        cam((lerp(-1.1, .40, u), lerp(-1.4, -1.2, u), lerp(1.1, 1.3, u)), (.05, .85, .98), 19, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_nokitchen(S, T):
    """He who has no kitchen does not get hungry. In the open bill... no: in the case stands a doll's kitchen, stove, pots, a lamp; it folds itself up, wall by wall, and the lid falls shut."""
    P.hall(.85, seed=11)
    O.counter((0, .95, 0), 2.8, .62, bell=False)
    BG, f = P.openbag(1.25, (.46, .115, .022))
    BG.location = (0, .85, .635)
    R_ = K.empty("dol", (0, .85, .68))
    W1, W2, W3 = K.empty("w1", (0, .26, 0), R_), K.empty("w2", (-.44, 0, 0), R_), K.empty("w3", (.44, 0, 0), R_)
    tl = mat("g_kti", (.72, .60, .38), .18, coat=1.)
    K.prim("cube", "dw", tl, W1, loc=(0, 0, .28), scale=(.44, .012, .28), size=2)
    for e, s in ((W2, -1), (W3, 1)):
        K.prim("cube", "dw", mat("g_ktg", (.022, .150, .095), .16, coat=1.), e, loc=(0, 0, .22), scale=(.012, .25, .22), size=2)
    K.prim("cube", "dw", mat("g_gro2", (.10, .22, .12), .5), W1, loc=(0, -.016, .42), scale=(.13, .006, .09), size=2)
    IN = K.empty("inn", (0, 0, 0), R_)
    K.prim("cube", "dk", O.IVOR(), IN, loc=(-.20, .10, .12), scale=(.13, .10, .12), size=2, bevel=.012)
    for x in (-.26, -.14):
        K.prim("cylinder", "dk", G.INK(), IN, loc=(x, .10, .243), radius=.042, depth=.008, vertices=30)
    V.lathe("dk", [(0, 0), (.045, 0), (.05, .06), (.044, .06), (.04, .008), (0, .008)], P.COP(), IN, n=40).location = (-.26, .10, .25)
    K.prim("cube", "dk", O.WOOD(0), IN, loc=(.20, .06, .13), scale=(.14, .10, .012), size=2, bevel=.004)
    for a in (-1, 1):
        for b_ in (-1, 1):
            K.prim("cube", "dk", O.WOOD(0), IN, loc=(.20 + .12 * a, .06 + .08 * b_, .06), scale=(.010, .010, .06), size=2)
    P.cup((.20, .06, .142), .5, IN)
    l = K.light("POINT", (0, .80, 1.08), 9, (1, .70, .34), .04)
    B = P.Bird(1.2, "stand", (.98, 1.15, .635), -.5)

    def anim(t, lt, u):
        k1, k2, k3, k4 = (ease(seg(u, a, a + .14)) for a in (.18, .32, .44, .62))
        IN.scale = (1 - .75 * k1,) * 3
        IN.location.z = -.02 * k1
        W2.rotation_euler.y = 1.55 * k2
        W3.rotation_euler.y = -1.52 * k3
        W1.rotation_euler.x = 1.50 * ease(seg(u, .52, .64))
        R_.scale.z = lerp(1, .55, k4)
        l.data.energy = 9 * (1 - k1)
        f(1 - k4 ** 3)
        for o in O.under(R_):
            o.hide_render = k4 >= .97
        B.set(t, look=(-.7, -.4), nod=.12, yaw=.1, wide=.3, brow=-.3 + .8 * k4, blink=(lt - .9) % 2.3, wind=.2)
        cam((lerp(-.95, .25, u), lerp(-.75, -.55, u), lerp(1.45, 1.25, u)), (.15, .95, .95), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_mine(S, T):
    """And I, what do I leave? I have a screwdriver... Burghi turns his pockets... his belly flap out: one screwdriver clatters on the counter."""
    P.hall(.95, seed=12)
    O.counter((0, .62, 0), 2.6, .60, bell=True)
    b = P.burghi()
    E = K.empty("scd", (0, 0, 0))
    V.lathe("sd", [(0, 0), (.026, .004), (.030, .03), (.024, .06), (.030, .10), (.022, .125), (0, .13)], P.RUST(), E, n=36)
    K.prim("cylinder", "sd", O.BRASS(), E, loc=(0, 0, .21), radius=.009, depth=.18, vertices=20)
    K.prim("cube", "sd", O.BRASS(), E, loc=(0, 0, .305), scale=(.014, .003, .014), size=2)

    def anim(t, lt, u):
        k = ease(seg(u, .35, .55))
        bu(T, t, lt, b, .0, 1.15, .05 * math.sin(3 * lt), z=.07, look=(lerp(.1, .2, k), lerp(.2, -.7, k)), wide=.3, brow=-.5, nod=.10 * k, tilt=.10 * math.sin(2.2 * lt), arms=(1.3, lerp(2.2, 1.3, k)), blink=lt - .8)
        bpy.context.view_layer.update()
        p = O.claw(1) + Vector((0, -.04, .0))
        q = Vector((.16, .55, .632))
        j = seg(u, .52, .66)
        E.location = p.lerp(q, ease(j)) + Vector((0, 0, .10 * math.sin(PI * j)))
        E.rotation_euler = (lerp(-.2, PI / 2, ease(j)), 0, lerp(.2, 1.1 + .3 * math.exp(-8 * max(0, u - .66)) * math.sin(40 * u), j))
        cam((lerp(.75, -.25, u), lerp(-1.05, -.85, u), lerp(1.05, 1.25, u)), (.05, .9, 1.02), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_duck(S, T):
    """...and a duck. The yellow rubber duck rides along the belt, all alone, big and calm; the officer crab lifts his stamp, sees its face, and puts the stamp down again."""
    P.hall(.95, seed=13)
    I.belt(-4, 4, .85, .55, .30)
    d = O.duck(1.25)
    OF, mv = officer((.55, 1.45, .48), 2.8, -.2)
    K.prim("cube", "pd", O.WOOD(1), None, loc=(.55, 1.55, .24), scale=(.5, .32, .24), size=2, bevel=.02)
    N_ = nosign(None, .17)

    def anim(t, lt, u):
        d.location = (lerp(-.75, .10, u), .80, .59 + .012 * abs(math.sin(18 * lt)))
        d.rotation_euler = (.03 * math.sin(9 * lt), 0, -.55)
        k = ease(seg(u, .05, .25)) * (1 - ease(seg(u, .55, .8)))
        mv(t, k, .7)
        N_.location, N_.rotation_euler = (.88, 1.20, lerp(.75, 1.38, k)), (0, .1, -.2)
        cam((lerp(-.85, -.05, u), lerp(-.75, -.45, u), lerp(.75, .98, u)), (lerp(-.15, .12, u), 1.0, .88), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim
