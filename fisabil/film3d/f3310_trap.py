"""FILM 33, scene 10: the trap of mountains.

Lines: 0 B the mountains round us are like a horse's shoe! | 1 Z at night cold air comes down from the top of the mountains | 2 B and the warm air is still here! | 3 Z so it finds no way... but up! | 4 B and I?! I am going up with it! | 5 Z hold the balloon! the scientists sent balloons like it to measure the air | 6 B and did they scream like this?! | 7 Z and there the vapour becomes a very high cloud, and with it the lightning! | 8 B night after night, in the same place! | 9 Z this is who lights your lighthouse"""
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
SOURCES = [(1, 1, "NASA"), (5, 5, "IRI Columbia"), (7, 7, "IRI Columbia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_shoe)), dict(t0=w(1) - .3, f=live(s_cold)), dict(t0=g(1, .5), f=live(s_slide)), dict(t0=w(2) - .3, f=live(s_warm)),
            dict(t0=w(3) - .3, f=live(s_noway)), dict(t0=g(3, .5), f=live(s_uponly)), dict(t0=w(4) - .3, f=live(s_lift)), dict(t0=w(5) - .3, f=live(s_hold)),
            dict(t0=g(5, .5), f=live(s_sent)), dict(t0=w(6) - .3, f=live(s_scream)), dict(t0=w(7) - .3, f=live(s_cloud)), dict(t0=g(7, .55), f=live(s_fire)),
            dict(t0=w(8) - .3, f=live(s_nights)), dict(t0=w(9) - .3, f=live(s_who))]


C0 = (0, 15)


def land(k=1., look="nit33", s=.75):
    oc = L.ridgeland(look, k, s, C0, n=(230, 200))
    su = K.light("SUN", (0, 0, 20), .9 * k, (.72, 1, .66), .1, None)
    su.rotation_euler = (.5, -.8, 0)
    return oc


def cold(n=30, s=.75, name="cld", r=.050):
    """Cold air as pale green silk, runs down the inside of the ring to the lake."""
    q = np.random.default_rng(8).random((n, 2))

    def path(v, j):
        a = lerp(1.25, 2 * PI - 1.25, (j + .5) / n)
        R_ = lerp(11.2, 2.6, v) * s
        z = s * (6.0 * (1 - v) ** 1.6) + .25 + .10 * math.sin(9 * v + j)
        a = a + .12 * math.sin(5 * v + 2 * j)
        return (C0[0] + R_ * math.sin(a), C0[1] - R_ * math.cos(a), z)
    return L.Wind(path, n=n, m=60, col=(.55, .95, .70), es=.9, r=r, sp=.30, name=name, trail=.42)


def warm(n=26, s=.75, up=0., name="wrm", r=.055, h=11.):
    """Warm damp air as amber silk: turns over the lake; up = 1: twists up as one column."""
    def path(v, j):
        a = 2 * PI * (j / n) + (3 + 3 * up) * v
        R_ = s * lerp(4.6 + .5 * math.sin(3 * j), 4.6 * (1 - .75 * min(1, 2.2 * v)) + .5, up)
        return (C0[0] + R_ * math.sin(a), C0[1] - R_ * math.cos(a), .25 + .25 * (j % 4) * (1 - up) + up * h * v ** 1.3)
    return L.Wind(path, n=n, m=60, col=(1, .56, .10), es=1.6, r=r, sp=.26, name=name, trail=.45)


def shoe(par=None, s=1.):
    """A horse's shoe of worn iron with nails."""
    e = K.empty("hsh", (0, 0, 0), par)
    e.scale = (s,) * 3
    m = K.pbr("l_hsh", (.32, .20, .09), .35, metal=1., bump=.7, bscale=16)
    A_ = np.linspace(-2.55, 2.55, 40)
    P_ = [((.40 + .03 * math.cos(a)) * math.sin(a), .48 * math.cos(a), 0) for a in A_]
    v, F = [], []
    for (x, y, _), a in zip(P_, A_):
        n = np.array((math.sin(a), math.cos(a)))
        for w, z in ((-.075, -.03), (.075, -.03), (.075, .03), (-.075, .03)):
            v.append((x + w * n[0], y + w * n[1], z))
    for i in range(39):
        for j in range(4):
            F.append((4 * i + j, 4 * i + (j + 1) % 4, 4 * i + 4 + (j + 1) % 4, 4 * i + 4 + j))
    F += [(0, 1, 2, 3), (156, 159, 158, 157)]
    K.mesh("hsh", v, F, m, e)
    for a in (-1.9, -1.35, -.8, .8, 1.35, 1.9):
        cyl(O.INK(), e, (.42 * math.sin(a), .48 * math.cos(a), .032), .022, .012)
    return e


def s_shoe(S, T):
    """Like a horse's shoe! Burghi holds a real horse's shoe at arm's length before the evening mountains: it fits the ring exactly; one eye shut."""
    oc = land(1.15, "dsk33")
    U.planks(1.4, 3.6, 3., z=.0)
    b = L.burghi()
    h = shoe(None, .62)
    L.key(1.2, (0, 2.5, 1.2))

    def anim(t, lt, u):
        oc.set(t, .02)
        bu(T, t, lt, b, -.62, 2.35, 2.45, z=.0, look=(.3, .3), wide=1.1, brow=.7, tilt=.08 * math.sin(2 * t), arms=(1.4, 2.35), blink=lt - .8)
        k = ease(seg(u, .1, .5))
        h.location = (lerp(-.10, .16, k), 2.55, lerp(1.0, 1.42, k) + .01 * math.sin(4 * t))
        h.rotation_euler = (lerp(.3, 1.15, k), .06 * math.sin(3 * t), .05)
        dolly(u, (.35, -.9, 1.55), (.15, -.35, 1.62), (-.1, 4, 1.4), (.0, 4, 1.45), 20, (.06, -.05))
        return {}
    return anim


def s_cold(S, T):
    """At night cold air comes down: the snowy crest in the dark; pale silk starts at the peaks and pours over the slopes, like milk over a bowl's rim."""
    oc = land(1.2)
    co = cold(34, r=.060)

    def anim(t, lt, u):
        oc.set(t, .02)
        co.set(t, ease(seg(lt, .0, .8)))
        dolly(u, (-2.4, 4.5, 5.4), (1.0, 5.5, 4.6), (-3.2, 19, 3.6), (2.0, 20, 3.0), 24, (.08, -.05))
        return {}
    return anim


def s_slide(S, T):
    """From above: from all sides the cold silk slides down into the ring towards the dark lake; Ziad's canoe lamp is a tiny spark in the middle."""
    oc = land(1.2)
    co = cold(40, r=.065)
    c = L.canoe(.5, 1, True)
    c.location = (0, 13, .02)
    lm = ball(glow("l_dot", (1, .68, .22), 9.), None, (0, 13, .35), .07)

    def anim(t, lt, u):
        oc.set(t, .02)
        co.set(t)
        dolly(u, (.2, 2.0, 11.5), (-.5, 5.0, 9.0), (0, 14, .5), (0, 14, .8), 25, (-.10, .08))
        return {}
    return anim


def s_warm(S, T):
    """And the warm air is still here! Low over the lake: the amber silk turns round and round and cannot leave; Burghi in the canoe is turned with it, hat held."""
    oc = land(1.15)
    wa = warm(26, r=.060)
    b = L.burghi()
    c = L.canoe(.8, 1, True)
    L.key(1.3, (0, 4, 1.))

    def anim(t, lt, u):
        oc.set(t, .03)
        wa.set(1.3 * t)
        a = .9 * lt
        c.location, c.rotation_euler = (.3 * math.sin(a), 4.2, .02), (.04 * math.sin(2 * t), .04 * math.sin(1.6 * t), .35 * math.sin(a))
        bu(T, t, lt, b, .3 * math.sin(a), 4.2, .35 * math.sin(a), z=.10, look=(.7 * math.sin(3 * t), .1), wide=1.2, brow=.9, tilt=.12 * math.sin(3 * t), arms=(1.6, 2.6), blink=lt - .8)
        dolly(u, (.9, .3, 1.35), (-.3, 1.0, 1.35), (0, 5, 1.2), (0, 5, 1.15), 21, (.07, -.06))
        return {}
    return anim


def s_noway(S, T):
    """It finds no way: a cut through the trap like a cake: green silk creeps under the amber from left and right, the amber is pushed together, narrower and narrower."""
    P.air("nit33", 1.05)
    m = K.pbr("l_mtn", (.17, .070, .022), .9, bump=1.2, bscale=2.2, col2=(.30, .150, .045), cscale=.55)
    q = random.Random(4)
    for s in (-1, 1):
        for j, (dy, c_) in enumerate(((0, .75), (1.6, .5), (3.2, .3))):
            p = [(s * 1.75, -.3)] + [(s * (1.75 + .13 * i), .05 + 2.6 * (i / 22) ** 1.15 + .10 * CO.noise(np.array([.13 * i + 9 * j]), np.array([s * 3.]), 5)[0] * (i > 2)) for i in range(23)] + [(s * 5.2, -.3)]
            v = [(x, 6 + dy, z) for x, z in p] + [(x, 7.4 + dy, z + .2) for x, z in p]
            n = len(p)
            K.mesh("sec", v, [tuple(range(n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m, None)
    box(K.pbr("l_lwt", (.012, .16, .11), .08, coat=1.), None, (0, 8, -.35), (6, 4.2, .7), bevel=0)
    N = 900
    r = np.random.default_rng(3)
    a, b_ = r.random((N, 4)), r.random((N, 4))
    AM, GR = W.Dots(N, (1, .54, .09), 1.7, "amb"), W.Dots(N, (.50, .95, .68), 1., "grn")
    K.light("AREA", (-2.4, 1, 4), 260, (1, .82, .56), 1.6, (0, 7, 1)).visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .10, .95))
        w = lerp(1.75, .42, k)
        X = w * (2 * a[:, 0] - 1) * (1 + .5 * a[:, 2] * k) + .05 * np.sin(4 * t + 20 * a[:, 1])
        Z = .08 + a[:, 2] * lerp(.9, 1.9, k) + .05 * np.sin(5 * t + 17 * a[:, 3])
        AM.set(np.stack([X, 5.9 + .9 * a[:, 1], Z], -1), np.full(N, .034))
        s = np.where(b_[:, 0] < .5, -1, 1)
        v = (b_[:, 1] + .22 * t) % 1
        xs = lerp(5.0, w + .10, np.minimum(1, v * 1.25))
        zs = np.where(xs > 1.75, 2.6 * (np.maximum(xs - 1.75, 0) / 2.86) ** 1.15 + .12, .10) + .55 * b_[:, 2] * np.where(xs > 1.75, .35, np.minimum(1, k + .2) * (1.0 - .3 * v))
        GR.set(np.stack([s * xs, 5.9 + .9 * b_[:, 3], zs], -1), .034 * np.minimum(1, 6 * v) * np.minimum(1, 8 * (1 - v)))
        dolly(u, (.7, -1.0, 1.5), (-.3, .2, 1.25), (0, 7, 1.15), (0, 7, 1.05), 21, (-.04, .04))
        return {}
    return anim


def s_uponly(S, T):
    """...but up! The amber silk twists together in the middle of the ring and shoots up as one screw into the night: camera up with it."""
    oc = land(1.2)
    wa = warm(34, up=1., r=.075, h=13)
    co = cold(24, r=.045)
    gl = K.light("POINT", (0, 14, 1.5), 420, (1, .58, .16), .5)
    gl.visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .02)
        co.set(t)
        wa.sp = .55
        wa.set(t, ease(seg(lt, 0, .5)))
        dolly(u, (.6, 1.8, 1.6), (-.6, 1.6, 3.0), (0, 14, 1.6), (0, 14, 5.6), 21, (.05, -.05))
        return {}
    return anim


def curls(n=22, r=.040, x=0., y=3., w=.75, h=5.2, z0=-.6):
    """The warm stream round our two: a loose screw of amber threads."""
    return L.Wind(lambda v, j: (x + (w + .25 * math.sin(5 * j)) * math.cos(2 * PI * j / n + 5 * v), y + .3 + .7 * (w + .1 * (j % 3)) * math.sin(2 * PI * j / n + 5 * v), z0 + h * v), n=n, m=50, col=(1, .56, .10), es=1.5, r=r, sp=.5, name="crl", trail=.40)


def s_lift(S, T):
    """And I?! Burghi hangs on the balloon's string: the wheel leaves the jetty, spins in the air; cap off, on its cord... up out of the picture; his whistle stays behind."""
    oc = land(1.1)
    U.planks(1.6, 4., 3.4, z=.0)
    b = L.burghi()
    ba = L.balloon(1.25)
    cr = curls(22, .028, 0, 4.0, 1.25)
    L.key(1.3, (0, 2.8, 1.4))
    cp = bpy.data.objects["kcp"]

    def anim(t, lt, u):
        oc.set(t, .03)
        cr.set(t)
        k = seg(u, .22, 1.) ** 1.8
        z = .02 + 2.6 * k
        sw = .16 * math.sin(3.2 * t) * min(1, 3 * k)
        bu(T, t, lt, b, .0 + sw, 2.75, .25 * math.sin(2 * t), z=z, look=(0, lerp(.8, -.8, seg(u, .3, .45))), wide=1.4, brow=1., tilt=sw, arms=(2.75, 2.75), blink=9)
        cp.location.z = .345 + .05 * abs(math.sin(9 * t)) * min(1, 4 * k)
        ba.location = (.0 + 1.6 * sw, 2.62, z + 2.85)
        ba.rotation_euler = (0, .8 * sw, .4 * t)
        dolly(u, (.45, -1.3, 1.15), (.0, -1.2, 1.35), (0, 3, 1.55), (0, 3, 2.9), 20, (.05, -.08))
        return {}
    return anim


def s_hold(S, T):
    """Hold the balloon! Ziad too is up now, hanging by one hand from a second balloon, calm, hair and scarf upwards; the lake with its lamps small below."""
    oc = land(1.1)
    oc_ = bpy.data.objects
    z = L.ziad((0, 0, 0), .2)
    ba = L.balloon(1.3)
    cr = curls(20, .026, 0, 4.3, 1.5, 7., 1.6)
    L.key(1.0, (0, 3, 5.2))
    k1 = K.light("AREA", (-1.8, .4, 6.3), 120, (1, .82, .56), 1., (0, 3, 5.3))
    k1.visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .02)
        cr.set(t)
        sw = .10 * math.sin(1.9 * t)
        z.location, z.rotation_euler = (sw, 3.0, 4.0 + .08 * math.sin(2.3 * t)), (.05 * math.sin(1.7 * t), -sw, .2)
        zi(T, t, z, (.26, -.16, 1.86, .1, .3), (-.50, -.22, 1.20, .1, .8), 1, yaw=-.10, pitch=.10, brows=.6, blink=lt - .9)
        ba.location = (sw + .30, 2.86, 6.80)
        ba.rotation_euler.z = .3 * t
        dolly(u, (-.5, .3, 5.9), (.1, .55, 5.7), (.08, 3, 5.35), (.05, 3, 5.45), 20, (-.06, .05))
        return {}
    return anim


def s_sent(S, T):
    """The scientists sent balloons like it: a flock of balloons with small boxes rises out of the ring at night, each with its lamp; Burghi drifts past among them like one more instrument."""
    oc = land(1.15)
    q = random.Random(8)
    BB = [(L.balloon(q.uniform(.55, .8)), q.uniform(-3.4, 3.4), q.uniform(5.5, 12), q.uniform(0, 5.5), q.uniform(0, 6)) for _ in range(13)]
    b = L.burghi()
    bb = L.balloon(1.0)
    b.scale = (.75,) * 3
    K.light("AREA", (-3, .6, 5.6), 420, (1, .82, .56), 1.6, (0, 7, 3.4)).visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .02)
        for e, x, y, z, a in BB:
            e.location = (x + .15 * math.sin(.9 * t + a), y, z + .55 * lt)
            e.rotation_euler = (0, .08 * math.sin(1.3 * t + a), .5 * t + a)
        zb = lerp(1.3, 3.1, u)
        sw = .14 * math.sin(2.2 * t)
        bu(T, t, lt, b, .75 + sw, 4.8, 1.1 * t, z=zb, look=(0, .3), wide=1.3, brow=.9, tilt=sw, arms=(2.75, 2.75), blink=9)
        bb.location = (.75 + 1.6 * sw, 4.75, zb + 2.3)
        dolly(u, (-.6, -1.8, 2.6), (.3, -1.0, 3.3), (0, 7, 2.9), (.2, 7, 3.9), 22, (.07, -.06))
        return {}
    return anim


def s_scream(S, T):
    """And did they scream like this?! Right at his face from above: mouth open, eyes full, behind him the lake spins far below."""
    oc = land(1.2)
    b = L.burghi()
    K.light("AREA", (-1.2, 1.6, 9.6), 85, (1, .84, .58), .8, (0, 3, 7.8)).visible_glossy = False
    K.light("AREA", (1.6, 3.4, 8.4), 40, (.55, 1, .7), .8, (0, 3, 7.8)).visible_glossy = False
    cr = curls(16, .020, 0, 3.4, 2.0, 5., 3.2)

    def anim(t, lt, u):
        oc.set(t, .02)
        cr.set(t)
        bu(T, t, lt, b, .06 * math.sin(9 * t), 3.0, .10 * math.sin(3 * t), z=6.7, look=(.15 * math.sin(19 * t), .75), wide=1.5, brow=1., tilt=.10 * math.sin(7 * t), nod=-.55, arms=(2.75 + .1 * math.sin(13 * t), 2.75 - .1 * math.sin(13 * t)), blink=9)
        dolly(u, (.25, 2.0, 9.6), (-.05, 2.15, 9.1), (.0, 3.35, 7.7), (.0, 3.3, 7.75), 20, (-.12, .14))
        return {}
    return anim


def s_cloud(S, T):
    """The vapour becomes a very high cloud: the amber screw goes up and swells into white-gold heads, one bursting out of the other, higher than the mountains: seen from the sea side, in fast time."""
    oc = land(1.2)
    wa = warm(26, up=1., r=.060, h=5.)
    m = L.cloudmat(2, (.12, .13, .085), (.24, .23, .13))[0]
    q = random.Random(9)
    BB = []
    for i in range(120):
        h = q.random() ** .8
        w = (.9 + 1.9 * h ** 1.4) if h < .82 else 3.6
        a, r = q.uniform(0, 2 * PI), w * math.sqrt(q.random())
        BB.append((ball(m, None, (0, 0, -9), 1), h, r * math.cos(a), .7 * r * math.sin(a), q.uniform(.45, .95) * (1 + .3 * h), q.uniform(0, 6)))
    g = K.light("POINT", (0, 14, 2.4), 700, (1, .60, .18), .8)
    g.visible_glossy = False
    K.light("AREA", (-7, 1, 9), 2600, (1, .84, .58), 4, (0, 14, 6)).visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .02)
        wa.sp = .5
        wa.set(t)
        top = lerp(.05, 1.0, ease(seg(u, .0, .95)))
        for o, h, x, y, r, a in BB:
            k = ease(seg(top - h, 0, .16))
            s = r * k * (1 + .04 * math.sin(2 * t + a))
            o.location = (x * (.45 + .55 * k), 15 + y, 3.0 + 6.6 * h - .8 * (1 - k)) if k > 0 else (0, 0, -20)
            o.scale = (max(s, .001),) * 3
        dolly(u, (1.4, -2.2, 1.6), (-.8, -4.6, 2.2), (0, 14, 3.0), (0, 14, 5.3), 21, (.06, -.05))
        return {}
    return anim


def s_fire(S, T):
    """And with it the lightning! The full storm over the ring: bolt after bolt; the mountains flash red-brown, the snow gold."""
    oc = land(1.05)
    st = L.Storm(c=(0, 20), s=.62, h=13, base=3.2, watt=1.4, w=1.9)

    def anim(t, lt, u):
        oc.set(t, .03)
        st.set(t, 1.6, [(.12, 0), (.55, 2), (1.0, 4), (1.4, 1), (1.9, 3), (2.4, 0), (2.9, 2)], lt, rate=2.)
        dolly(u, (-1.8, -1.0, 1.2), (.4, .8, 1.0), (0, 14, 3.4), (0, 14, 3.8), 22, (-.07, .06))
        return {}
    return anim


def s_nights(S, T):
    """Night after night, in the same place: the ring as a toy box that turns: day in, night in, storm on, storm off; the Sun and Moon pass; always the same spot flashes; Burghi and his balloon small in front, amazed."""
    oc = land(1.05)
    st = L.Storm(c=(0, 20), s=.5, h=12, base=3.0, watt=1.2, w=1.6)
    su = K.light("SUN", (0, 0, 20), 0, (1, .80, .48), .05, None)
    mo = ball(glow("l_mo2", (.92, .92, .70), 1.8), None, (0, 45, -9), (1.6, .3, 1.6))
    b = L.burghi()
    ba = L.balloon(.8)
    L.key(1.2, (.0, 3, 1.3))

    def anim(t, lt, u):
        oc.set(2 * t, .02)
        n = 3.
        p = (n * u) % 1
        d = max(0, math.sin(2 * PI * p))
        su.data.energy = 3.2 * d
        su.rotation_euler = (.6, 1.2 * math.cos(2 * PI * p), 0)
        nt = max(0, -math.sin(2 * PI * p))
        a = PI * seg(p, .5, 1)
        mo.location = (-15 * math.cos(a), 45, 13 * math.sin(a) + 1) if p > .5 else (0, 45, -9)
        st.set(t, 1.7 * min(1, 2 * nt), [(D_ * (i + .70) / n, (2 * i) % 5) for i in range(3)] + [(D_ * (i + .82) / n, (2 * i + 1) % 5) for i in range(3)], lt, rate=2. * nt)
        bu(T, t, lt, b, -.85, 2.9, 2.6, z=.15 + .06 * math.sin(2 * t), look=(0, .4), wide=1.2, brow=.8, arms=(1.2, 2.75), blink=lt - 1.)
        ba.location = (-.45, 2.9, 2.45 + .06 * math.sin(2 * t))
        dolly(u, (.3, -.9, 1.6), (-.1, -.6, 1.65), (.1, 5, 2.0), (.15, 5, 2.1), 20, (.05, -.05))
        return {}
    D_ = max(1.5, T.we(8) - T.w(8) + .3)
    return anim


def s_who(S, T):
    """This is who lights your lighthouse: the two hang side by side on their balloons before the burning cloud, seen from behind, legs dangling, the Sun-coloured flashes on them."""
    oc = land(1.05)
    st = L.Storm(c=(0, 21), s=.72, h=14, base=2.8, watt=1.5, w=1.9)
    z = L.ziad((0, 0, 0), 0)
    b = L.burghi()
    B1, B2 = L.balloon(1.1), L.balloon(1.1)
    K.light("AREA", (-1.6, .6, 4.6), 70, (1, .82, .56), 1., (0, 3.6, 3.4)).visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .02)
        br = st.set(t, 1.4, [(.4, 0), (1.1, 3), (1.8, 1), (2.6, 4)], lt, rate=1.5)
        s1, s2 = .08 * math.sin(1.5 * t), .08 * math.sin(1.3 * t + 1)
        z.location, z.rotation_euler = (-.72 + s1, 3.6, 2.2 + .06 * math.sin(1.9 * t)), (0, s1, PI - .35)
        zi(T, t, z, (.30, -.10, 1.10, .1, .2), (-.24, -.14, 1.86, .1, .3), 1, yaw=.75, brows=.4, blink=lt - 1.2)
        B1.location = (-.48 + s1, 3.72, 4.95)
        bu(T, t, lt, b, .72 + s2, 3.6, PI + .3, z=2.55 + .06 * math.sin(2.2 * t), look=(.2, .2), wide=1.1, brow=.6, tilt=s2, arms=(2.75, 2.75), blink=lt - 1.5)
        B2.location = (.72 + 1.6 * s2, 3.66, 5.35)
        B1.rotation_euler.z, B2.rotation_euler.z = .2 * t, -.2 * t
        dolly(u, (.25, -.7, 3.4), (-.1, -1.5, 3.7), (0, 5, 3.6), (0, 5, 4.0), 20, (.05, -.05))
        return {}
    return anim
