"""FILM 33, scene 12: come back to work.

Lines: 0 B I sent it a new paper: we are sorry. come back to work! | 1 Z sleep a little. the rain will come back | 2 B how many nights have we sat here? | 3 Z about ninety nights | 4 B wait! something cold fell on my nose! | 5 Z you have no nose. but this is a drop of rain! | 6 B look! the cloud is growing, and growing | 7 Z come on, come on | (silence) | 8 B it is back! it is back, Ziad! | 9 Z and every boat came home"""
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
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_sorry)), dict(t0=w(1) - .3, f=live(s_sleep)), dict(t0=w(2) - .3, f=live(s_howmany)), dict(t0=w(3) - .3, f=live(s_ninety)),
            dict(t0=w(4) - .3, f=live(s_nose)), dict(t0=w(5) - .3, f=live(s_drop)), dict(t0=w(6) - .3, f=live(s_grow)), dict(t0=w(7) - .3, f=live(s_comeon)),
            dict(t0=w(8) - .8, f=live(s_back)), dict(t0=g(8, .55), f=live(s_party)), dict(t0=w(9) - .3, f=live(s_home))]


def roof(y=3.3, z=0., w=3.8):
    """A ridge-less tin roof where the two sit: waves of tin, a chimney pot, a bent gutter."""
    x, v = np.meshgrid(np.linspace(-w / 2, w / 2, 190), np.linspace(0, 1, 24))
    tk = K.pbr("l_tnr", (.22, .085, .028), .45, metal=.55, bump=.6, bscale=11, col2=(.36, .16, .05), cscale=2)
    o = K.mesh("tin", np.stack([x, y - .95 + 2.2 * v, z - .10 + .42 * v + .030 * np.sin(38 * x)], -1).reshape(-1, 3), OK.grid(190, 24), tk, None)
    o.modifiers.new("s", "SOLIDIFY").thickness = .012
    for q in (-1, 1):
        box(O.WOOD(1), None, (q * w * .42, y + .1, z - .16), (.10, 2.2, .10), (.19, 0, 0))
    box(O.WOOD(0), None, (0, y + .4, z - 1.6), (w * .8, 1.6, 2.7))
    return o


def zz(y):
    """Height of the roof at depth y (roof at y = 3.3)."""
    return -.10 + .42 * (y - 2.35) / 2.2 + .03


def scene_(k=1., look="nit33", s=.35, stars=True, **kw):
    oc = L.lake(k, look)
    if stars:
        O.stars(240, big=1.5)(0)
    st = L.Storm(**kw) if kw else None
    return oc, st


def s_sorry(S, T):
    """A new paper: we are sorry, come back to work! Burghi on the tin roof lets the kite with the letter go; Ziad holds the reel."""
    oc = L.lake(1.05)
    O.stars(240, big=1.5)(0)
    roof()
    E, f = L.kite("s33_sorry.png", 1.1)
    b = L.burghi()
    z = L.ziad((.72, 3.5, zz(3.5)), -.2)
    li = K.tube("kln", [(0, 0, 0)] * 12, .005, U.CREAM(), None)
    L.key(1.3, (0, 3.2, 1.4))

    def anim(t, lt, u):
        oc.set(t, .03)
        f(t)
        k = ease(seg(u, .15, .9))
        p = np.array((lerp(-.05, -.35, k) + .06 * math.sin(2 * t), lerp(2.6, 5.4, k), lerp(1.65, 3.2, k) + .06 * math.sin(3 * t)))
        E.location, E.rotation_euler = tuple(p), (-.15, .12 * math.sin(2.3 * t), .1 * math.sin(1.7 * t))
        bu(T, t, lt, b, -.55, 3.1, .1, z=zz(3.1), look=(.4 * (1 - k), .4 + .5 * k), wide=1.1, brow=.9, tilt=.06, arms=(1.4, lerp(2.4, 1.9, k)), blink=lt - 1.1)
        zi(T, t, z, (.22, -.36, 1.12, .1, .2), (-.20, -.38, 1.16, .1, .2), 1, yaw=-.35, pitch=-.12 * k, brows=.5, blink=lt - 1.6)
        h = np.array((.55, 3.1, zz(3.5) + 1.14))
        e = p - np.array((0, 0, .35))
        A.pts(li, [tuple(h + (e - h) * i / 11 - np.array((0, 0, .22 * math.sin(PI * i / 11)))) for i in range(12)])
        dolly(u, (.45, -.6, 1.45), (.0, -1.2, 1.35), (0, 3.2, 1.45), (0, 3.6, 1.75), 20, (.05, -.05))
        return {}
    return anim


def s_sleep(S, T):
    """Sleep a little, the rain will come back: Ziad lays his scarf... a net blanket over Burghi, who sits with half shut eyes against the chimney pot."""
    oc = L.lake(.95)
    O.stars(240, big=1.5)(0)
    roof()
    b = L.burghi()
    z = L.ziad((.42, 3.35, zz(3.35)), -.45)
    V.lathe("chm", [(.17, 0), (.17, .75), (.21, .78), (.21, .86), (.15, .86)], K.pbr("l_chm", (.34, .12, .035), .8, bump=.6, bscale=12), None, n=50).location = (-1.02, 3.5, zz(3.5) - .03)
    bl = K.mesh("bkt", [(0, 0, 0)] * (40 * 24), OK.grid(40, 24), K.pbr("l_bkt", (.62, .27, .045), .95, bump=1.2, bscale=26, col2=(.10, .22, .10), cscale=1.5), None)
    bl.modifiers.new("s", "SOLIDIFY").thickness = .02
    a, v = np.meshgrid(np.linspace(-2.2, 2.2, 40), np.linspace(0, 1, 24))
    L.key(1.0, (0, 3.2, 1.0))

    def anim(t, lt, u):
        oc.set(t, .025)
        br = .012 * math.sin(1.8 * t)
        bu(T, t, lt, b, -.50, 3.1, .15, z=zz(3.1), look=(.3, -.5), wide=lerp(.55, .12, ease(seg(u, .3, .9))), brow=.5, tilt=-.14 - .05 * u, nod=.12 + .10 * u, arms=(.7, .7), blink=9)
        k = ease(seg(u, .0, .35))
        r = .30 + .16 * v + .02 * np.sin(9 * a) * v
        X = np.stack([-.50 + r * np.sin(a), 3.1 - r * np.cos(a), zz(3.1) + .74 - .56 * v + br + .35 * (1 - k) * (a > 0) * (1 - v)], -1)
        bl.data.vertices.foreach_set("co", X.reshape(-1).astype("f"))
        bl.data.update()
        zi(T, t, z, (.10, -.44, 1.06, .1, .7), (-.42, -.48, lerp(1.15, .98, k), .1, .7), 1, yaw=-.15, pitch=.24, lean=.10, brows=.3, blink=lt - .9)
        dolly(u, (.55, .1, 1.35), (.05, .45, 1.35), (-.08, 3.2, 1.05), (-.10, 3.2, 1.12), 20, (.04, -.04))
        return {}
    return anim


def s_howmany(S, T):
    """How many nights have we sat here? The roof beam full of chalk strokes in bundles; Burghi's claw adds one; between the strokes his own bored drawings: a cloud, a hen."""
    P.air("nit33", 1.)
    for i in range(16):
        box(O.WOOD(i % 3), None, (-3.0 + .40 * i, 3.6, 1.3), (.39, .06, 3.2), bevel=.006)
    b = L.burghi()
    m = mat("l_chk", (.86, .82, .66), .95)
    q = random.Random(6)
    N = []
    for g_ in range(18):
        x0, z0 = -1.35 + .46 * (g_ % 6), 2.05 - .42 * (g_ // 6)
        for i in range(5):
            if i < 4:
                p = [(x0 + .07 * i + q.uniform(-.008, .008), 3.565, z0 + .13), (x0 + .07 * i + q.uniform(-.012, .012), 3.565, z0 - .13)]
            else:
                p = [(x0 - .04, 3.562, z0 - .09), (x0 + .26, 3.562, z0 + .09)]
            N.append(K.tube("chk", p, .009, m, None, [1, .7]))
    K.tube("chh", [(1.62 + .13 * math.cos(a) * (1 + .22 * abs(math.sin(2.5 * a))), 3.565, 1.95 + .10 * math.sin(a) * (1 + .3 * abs(math.sin(2.5 * a)))) for a in np.linspace(0, 2 * PI, 60)], .008, m, None)
    ch = K.empty("cst", (0, 0, 0))
    cyl(m, ch, (0, 0, 0), .020, .13, (PI / 2, 0, 0))
    L.key(1.3, (0, 3, 1.5))

    def anim(t, lt, u):
        k = seg(u, .35, .55)
        for i, o in enumerate(N):
            o.hide_render = i > len(N) - 3
        a = N[-2]
        a.hide_render = k <= 0
        x0, z0 = -1.35 + .46 * 5 + .21, 2.05 - .84
        A.pts(a, [(x0, 3.565, z0 + .13), (x0, 3.565, z0 + .13 - .26 * max(.02, k))])
        ch.location = (x0, 3.47, z0 + .13 - .26 * k)
        bu(T, t, lt, b, .72, 2.95, PI - .75 if u < .60 else lerp(PI - .75, .15, ease(seg(u, .60, .75))), z=-.05, look=(.2, .1), wide=.55, brow=.7, tilt=.10, arms=(1.75, 1.2), blink=lt - 1.9)
        dolly(u, (-.75, .5, 1.75), (.35, .15, 1.45), (-.35, 3.6, 1.75), (.42, 3.4, 1.38), 21, (-.05, .05))
        return {}
    return anim


def s_ninety(S, T):
    """About ninety nights: the Moon as a counter: ninety small Moons, thin to full and back, in three long arcs, one for each month; Ziad's hand runs along it."""
    oc = L.lake(.95)
    U.planks(2.0, 4., 3., z=.0)
    z = L.ziad((-.3, 3.0, 0), .1)
    lit, dk = glow("l_mli", (1, .90, .58), 2.2), mat("l_mdk", (.012, .045, .038), .9)
    MM = []
    for i in range(90):
        r, c = i // 30, i % 30                                                  # one arc for each month
        a = PI * (.05 + .90 * c / 29)
        p = np.array((-(7.6 - 1.25 * r) * math.cos(a), 12, 1.0 + (5.2 - .95 * r) * math.sin(a)))
        ph = ((c + .5) / 30) % 1
        o = ball(lit, None, tuple(p), .185)
        s = 1 if ph < .5 else -1
        k = 1 - abs(2 * ph - 1)                                                 # 0 new .. 1 full
        d = ball(dk, None, tuple(p + np.array((-s * .39 * k, -.19, 0))), .205)
        MM.append((o, d, i))
    L.key(1.2, (0, 3, 1.4))

    def anim(t, lt, u):
        oc.set(t, .025)
        n = 92 * ease(seg(u, .0, .75))
        for o, d, i in MM:
            s = ease(seg(n - i, 0, 2))
            o.scale, d.scale = (max(.185 * s, 1e-4),) * 3, (max(.205 * s, 1e-4),) * 3
        a = PI * ((3 * seg(u, .0, .75)) % 1)
        zi(T, t, z, (lerp(.10, .56, u), -.24, 1.45 + .12 * math.sin(3 * t), .1, .9), RR, 1, yaw=lerp(-.35, .45, u), pitch=-.12, brows=.2, blink=lt - 1.)
        dolly(u, (-.45, -1.2, 1.2), (.25, -1.6, 1.3), (0, 5, 1.9), (0, 5, 2.1), 19, (-.04, .04))
        return {}
    return anim


def drop_():
    d = K.empty("drp", (0, 0, 0))
    V.lathe("drp", [(0, -.062), (.030, -.055), (.055, -.030), (.060, .0), (.046, .035), (.020, .075), (.006, .105), (0, .12)], K.pbr("l_drp", (.25, .62, .48), .02, coat=1., alpha=.55, emit=(.45, .95, .72), es=.35), d, n=40)
    return d


def s_nose(S, T):
    """Wait! Something cold fell on my nose! Very near: a drop falls slowly, tink, on his face: both eyes run to the middle; a ring runs through his whole body."""
    oc = L.lake(.9)
    b = L.burghi()
    d = drop_()
    H_ = bpy.data.objects["b_head"]
    sp = W.Dots(24, (.45, .95, .72), .8, "spl")
    q = np.random.default_rng(2).random((24, 3))
    L.key(1.3, (0, 2.6, 1.4))
    bpy.data.objects["kcp"].rotation_euler.x = -.55

    def anim(t, lt, u):
        oc.set(t, .02)
        h = .55
        a = lt - h
        sh = .05 * math.exp(-5 * a) * math.sin(30 * a) if a > 0 else 0
        bu(T, t, lt, b, 0, 2.6, .0, z=.0, look=(0, lerp(.9, -.15, seg(a, 0, .1))), wide=lerp(.35, 1.5, seg(a, 0, .12)), brow=.9, tilt=sh, arms=(1.2 + .9 * seg(a, .1, .3), 1.2 + .9 * seg(a, .1, .3)), blink=9)
        c = np.array((0, 2.26, 1.36))
        d.location = (0, 2.24, lerp(2.6, 1.40, min(1, lt / h) ** 2)) if a < 0 else (0, 0, -5)
        d.scale = (1.1,) * 3
        v = max(0, a)
        X = c + np.stack([(q[:, 0] - .5) * 1.8 * v, -.6 * q[:, 1] * v, 1.3 * q[:, 2] * v - 3.2 * v * v], -1)
        sp.set(X, .012 * (0 < a < .8) * (.5 + q[:, 0]))
        dolly(u, (.12, .55, 1.40), (-.10, 1.05, 1.38), (0, 2.6, 1.42), (0, 2.6, 1.34), 22, (.05, -.05))
        return {}
    return anim


def s_drop(S, T):
    """You have no nose. But this is a drop of rain! Ziad catches the next one in his palm; holds it up; then ten more on the tin roof: tink, tink; the roof dances."""
    oc = L.lake(.95)
    roof()
    z = L.ziad((-.15, 3.2, zz(3.2)), .15)
    DD = [drop_() for _ in range(26)]
    q = np.random.default_rng(5).random((26, 3))
    RG = [ring(K.pbr("l_rrg", (.45, .90, .70), .1, emit=(.45, .95, .72), es=.5), None, (0, 0, -5), .1, .006) for _ in range(26)]
    d0 = drop_()
    L.key(1.3, (0, 3.2, 1.5))

    def anim(t, lt, u):
        oc.set(t, .025)
        k = ease(seg(u, .32, .52))
        h = np.array((.32, -.46, lerp(1.12, 1.42, k)))
        zi(T, t, z, (*h, .2, .1), RR, 1, yaw=lerp(-.35, .12, k), pitch=lerp(.05, .06, k), brows=lerp(-.1, .9, k), blink=lt - .8)
        a = .15
        p = np.array((-.15 + h[0] * math.cos(a) - h[1] * math.sin(a), 3.2 + h[0] * math.sin(a) + h[1] * math.cos(a), zz(3.2) + h[2] + .09))
        f = seg(u, .22, .40)
        d0.location = tuple(p + np.array((0, 0, 1.6 * (1 - f ** 2)))) if u > .22 else (0, 0, -5)
        d0.scale = (1.2, 1.2, 1.2 if f < 1 else .75)
        for i, (d, r) in enumerate(zip(DD, RG)):
            s = .50 + .45 * q[i, 0]
            x, y = -1.6 + 3.2 * q[i, 1], 2.5 + 1.6 * q[i, 2]
            v = (u - s) * 5
            d.location = (x, y, zz(y) + 2.4 * (1 - (v + 1) ** 2)) if -1 < v < 0 else (0, 0, -5)
            g_ = v if 0 <= v < 1.2 else -1
            r.location = (x, y, zz(y) + .02) if g_ >= 0 else (0, 0, -5)
            r.scale = (.3 + 1.6 * max(0, g_),) * 2 + (max(.05, 1 - max(0, g_)),)
        dolly(u, (.45, .15, 1.55), (.10, -.35, 1.55), (.02, 3.1, 1.42), (.0, 3.2, 1.25), 21, (.05, -.05))
        return {}
    return anim


def s_grow(S, T):
    """Look, the cloud is growing and growing: over the far shore a small cloud swells: head after head; Burghi small on the roof grows with it, up on his wheel, arms up."""
    oc = L.lake(1.05)
    roof(3.6, .0, 2.6)
    b = L.burghi()
    b.scale = (.8,) * 3
    m = L.cloudmat(1, (.16, .18, .12), (.28, .28, .17))[0]
    q = random.Random(12)
    BB = []
    for i in range(130):
        h = q.random() ** .85
        w = (1.3 + 2.6 * h ** 1.3) if h < .84 else 6.0
        a, r = q.uniform(0, 2 * PI), w * math.sqrt(q.random())
        BB.append((ball(m, None, (0, 0, -9), 1), h, r * math.cos(a), .6 * r * math.sin(a), q.uniform(.8, 1.6) * (1 + .3 * h), q.uniform(0, 6)))
    K.light("AREA", (-9, 6, 9), 5200, (1, .84, .58), 5, (2.5, 26, 6)).visible_glossy = False
    L.key(1.1, (0, 3.4, 1.2))

    def anim(t, lt, u):
        oc.set(t, .03)
        top = lerp(.10, 1.05, ease(seg(u, .02, .95)))
        for o, h, x, y, r, a in BB:
            k = ease(seg(top - h, 0, .16))
            s = r * k * (1 + .035 * math.sin(2 * t + a))
            o.location = (2.6 + x * (.4 + .6 * k), 27 + y, 1.8 + 11.5 * h * top ** .3 - .9 * (1 - k)) if k > 0 else (0, 0, -30)
            o.scale = (max(s, .001),) * 3
        j = .10 * abs(math.sin(7 * t)) * u
        bu(T, t, lt, b, -.62, 3.3, PI + .5, z=zz(3.3) - .05 + j, look=(.2, .6), wide=1.3, brow=.9, tilt=.05 * math.sin(6 * t), arms=(lerp(1.3, 2.7, u), lerp(1.3, 2.7, u)), blink=9)
        dolly(u, (-.35, -.8, 1.05), (-.15, -.2, 1.0), (.1, 6, 1.55), (.25, 6, 2.15), 20, (-.05, .05))
        return {}
    return anim


def s_comeon(S, T):
    """Come on, come on: Ziad's face very near, fists together, breath held; light of the evening on it; the wind lifts the scarf; behind, dark and full, the cloud. Silence."""
    oc = L.lake(.9)
    st = L.Storm(c=(5, 32), s=1., light=False)
    z = L.ziad((-.10, 2.9, 0), .2)
    k_ = K.light("AREA", (-1.4, .6, 2.1), 58, (1, .82, .56), .7, (0, 2.9, 1.5))
    k_.visible_glossy = False
    K.light("AREA", (1.9, 1.8, 1.9), 30, (.55, 1, .7), .7, (0, 2.9, 1.5)).visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .03)
        st.set(t, .06, (), lt, rate=.2)
        q = .010 * math.sin(23 * t) * seg(u, .3, 1)
        zi(T, t, z, (.12 + q, -.34, 1.40, .5, .15), (-.10 + q, -.30, 1.12, .2, .1), 1, yaw=.28, pitch=-.12, brows=lerp(.3, .9, u), blink=lt - .6)
        dolly(u, (.35, .75, 1.55), (.18, 1.35, 1.52), (.04, 2.9, 1.52), (.02, 2.9, 1.54), 22, (.03, -.03))
        return {}
    return anim


def s_back(S, T):
    """IT IS BACK: a long dark second, then the whole sky: bolt after bolt over the lake, the water all gold; Burghi jumps straight up from the roof in front of it."""
    oc = L.lake(1.05)
    st = L.Storm(c=(0, 30), s=1.15, watt=1.7, w=1.8)
    S2 = L.Storm(c=(-11, 36), s=.8, seed=9, watt=.8, light=False, n=60)
    roof(3.6, -.1, 2.8)
    b = L.burghi()
    L.key(.9, (0, 3.4, 1.4))
    ks = [o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "AREA"]
    E0 = [o.data.energy for o in ks]

    def anim(t, lt, u):
        oc.set(t, .04)
        h = .60
        on = lt > h
        hits = [(h, 0), (h + .22, 2), (h + .60, 4), (h + .85, 1), (h + 1.3, 3), (h + 1.7, 0), (h + 2.0, 2), (h + 2.5, 4), (h + 2.9, 1)]
        st.set(t, 2.0 * on, hits, lt, rate=2.2 * on)
        S2.set(t, 1.6 * (lt > h + .3), [(h + .45, 1), (h + 1.1, 3), (h + 1.9, 0)], lt, rate=1.5 * on)
        for o, e in zip(ks, E0):
            o.data.energy = e * (1 if on else .22)
        a = max(0, lt - h - .15)
        j = abs(math.sin(4.2 * a)) * .75 * (a > 0)
        bu(T, t, lt, b, .0, 3.2, .1 + .25 * math.sin(3 * a), z=zz(3.2) - .1 + j, look=(0, .4), wide=1.5 if on else .8, brow=.9, tilt=.14 * math.sin(6 * a), arms=(2.75 if on else 1.2, 2.75 if on else 1.2), blink=9)
        dolly(u, (.15, -.1, .95), (-.25, -1.6, .95), (0, 4, 1.75), (0, 4, 1.85), 19, (.04, -.05))
        return {}
    return anim


def s_party(S, T):
    """The village beats pots and pans: from porches and roofs people wave lamps, hens fly, the bolts light all from behind; sparks in the water."""
    oc = L.lake(1.05)
    st = L.Storm(c=(2, 40), s=1.1, watt=1.5)
    L.village(1.)
    R_ = random.Random(3)
    pp = []
    for x, y, r, k, s in ((-2.35, 6.6, .5, "sailor", .72), (-1.55, 6.8, .3, "clerk2", .70), (2.2, 6.7, -.4, "mason", .74), (1.35, 6.9, -.2, "captain", .72)):
        c = L.canoe(.6, R_.randrange(3), True)
        c.location = (x, y - .9, .02)
        pp.append((folk(k, (x, y - .9, .08), r, s), c, x))
    HN = [L.hen((0, 0, 0), 0, .8) for _ in range(5)]
    L.key(1.5, (0, 5.5, 1.2))

    def anim(t, lt, u):
        oc.set(t, .045)
        st.set(t, 1.8, [(.1, 0), (.5, 3), (.9, 1), (1.4, 4), (1.8, 2), (2.3, 0)], lt, rate=2.)
        for i, (F, c, x) in enumerate(pp):
            j = .08 * abs(math.sin(7 * t + i))
            F.R.location.z = .08 + j
            F.R.rotation_euler.y = .10 * math.sin(7 * t + i)
            try:
                F.pose(OK.hd(1, .9 + .1 * math.sin(12 * t + i)), OK.hd(-1, .9 - .1 * math.sin(12 * t + i)))
            except Exception:
                pass
        for i, h in enumerate(HN):
            v = (lt * .8 + .23 * i) % 1.4
            o = h if hasattr(h, "location") else h[0]
            o.location = (-1.4 + .75 * i + .4 * v, 6.2 + .2 * (i % 2), .6 + 2.6 * v - 2.2 * v * v)
            o.rotation_euler = (0, .4 * math.sin(20 * t + i), 3 * v)
        dolly(u, (-1.2, -.9, 1.0), (.8, .0, 1.5), (0, 7, 1.3), (.0, 7, 1.5), 20, (-.07, .07))
        return {}
    return anim


def s_home(S, T):
    """And every boat came home: from high above: the storm throws light over the lake; a dozen canoes with small lamps draw lines from the dark to the village."""
    oc = L.lake(1.05)
    st = L.Storm(c=(4, 46), s=1.1, watt=1.6)
    L.village(1.)
    q = random.Random(11)
    CC = []
    for i in range(13):
        c = L.canoe(.75, i % 3, True)
        a = q.uniform(-1.15, 1.15)
        d = q.uniform(11, 25)
        CC.append((c, d * math.sin(a), 7 + d * math.cos(a) * .9, q.uniform(-2, 2), q.uniform(6.5, 9), q.uniform(0, 6)))

    def anim(t, lt, u):
        oc.set(t, .035)
        st.set(t, 1.6, [(.3, 0), (1.0, 3), (1.7, 1), (2.4, 4), (3.1, 2)], lt, rate=1.6)
        for c, x, y, x1, y1, a in CC:
            k = lerp(.0, .55, u)
            c.location = (lerp(x, x1, k), lerp(y, y1, k), .02 + .03 * math.sin(1.5 * t + a))
            c.rotation_euler = (.03 * math.sin(1.4 * t + a), 0, math.atan2(y1 - y, x1 - x))
        dolly(u, (-1.6, -3.0, 5.6), (.5, -1.6, 4.6), (0, 12, .8), (0, 13, 1.6), 22, (-.06, .05))
        return {}
    return anim
