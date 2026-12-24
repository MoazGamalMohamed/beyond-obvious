"""FILM 33, scene 3: the attendance register.

Lines: 0 B I am a serious manager! this is the register. when does the work begin? | 1 Z at seven in the evening | 2 B and when does it leave? | 3 Z near dawn. it works about nine hours a night! | 4 B how many nights does it come? | 5 Z about three hundred nights a year! | 6 B three hundred?! I am tired after one hour! | 7 Z and it asks for no pay | 8 B poor thing! this employee needs a holiday! | 9 Z Burghi... do not touch anything"""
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
SOURCES = [(1, 1, "Mental Floss"), (3, 3, "Wikipedia"), (5, 5, "NASA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_office)), dict(t0=g(0, .55), f=live(s_book)), dict(t0=w(1) - .3, f=live(s_seven)), dict(t0=w(2) - .3, f=live(s_leave)),
            dict(t0=w(3) - .3, f=live(s_shift)), dict(t0=w(4) - .3, f=live(s_howmany)), dict(t0=w(5) - .3, f=live(s_year)), dict(t0=w(6) - .3, f=live(s_tired)),
            dict(t0=w(7) - .3, f=live(s_pay)), dict(t0=w(8) - .3, f=live(s_poor)), dict(t0=w(9) - .3, f=live(s_dont))]


def office(k=1., st=True, **a):
    """The raft office on the night lake: desk, lamp, clock, a small flag pole with a lantern. Returns dict."""
    d = dict(oc=L.lake(.85))
    if st:
        d["st"] = L.Storm(**a)
    r = d["r"] = L.raft((0, 3.0, .30))
    e = d["d"] = L.desk(r, (.15, .05, 0))
    L.lamp(e, (-.44, .10, .74), 11 * k)
    d["R"] = L.Register(e, (.05, -.02, .742), .80, 0)
    d["c"] = L.Clock(r, (1.38, .55, 0), 1., -.30)
    cyl(O.WOOD(1), r, (-1.55, .95, .85), .025, 1.75)
    K.tube("pl", [(-1.55, .95, 1.70), (-1.38, .90, 1.76), (-1.28, .88, 1.70)], .010, U.IRON(), r)
    ball(glow("l_clp", (1, .62, .20), 4.), r, (-1.28, .88, 1.60), (.05, .05, .07))
    K.light("POINT", (-1.2, 3.7, 1.8), 20 * k, (1, .62, .22), .06).visible_glossy = False
    L.key(1.15 * k, (.1, 3.0, 1.1))
    return d


def sway(d, t):
    d["r"].location.z = .30 + .015 * math.sin(1.5 * t)
    d["r"].rotation_euler = (.010 * math.sin(1.1 * t), .012 * math.sin(1.35 * t), 0)


def s_office(S, T):
    """A serious manager: an office that floats: desk, green lamp, time clock on four barrels in the middle of the black lake; Burghi straightens papers, a fish looks over the edge."""
    d = office()
    b = L.burghi()
    F = U.Fish(.30, base=False)

    def anim(t, lt, u):
        d["oc"].set(t, .04)
        d["st"].set(t, 1., [(.9, 1), (2.0, 3)], lt)
        sway(d, t)
        d["R"].set(9)
        d["c"].set(6.9 + .02 * t)
        k = abs(math.sin(4 * t))
        bu(T, t, lt, b, .15, 3.62, 0, z=.31, look=(.4 * math.sin(1.4 * t), -.3), wide=.9, brow=-.35, tilt=.04 * math.sin(4 * t), arms=(1.45 + .2 * k, 1.45 + .2 * k), blink=lt - 1.)
        v = seg(u, .45, .60) - seg(u, .85, .97)
        F.E.location, F.E.rotation_euler = (-1.95, 2.7, -.45 + .62 * v), (0, -.25, -.4)
        F.set(t, .3, (.8, .3))
        dolly(u, (-2.6, -2.6, 2.1), (-.7, -1.0, 1.75), (.2, 4.6, 1.5), (.15, 3.4, 1.15), 20, (-.05, .03), f2=21)
        return {}
    return anim


def s_book(S, T):
    """The register, from above: the thick book turns its leaf by itself, Burghi's claw smooths the page, the pencil writes a small lightning into the first line."""
    d = office(.9, st=False)
    pc = K.empty("pc", (0, 0, 0))
    cyl(U.SAFF(), pc, (0, 0, .17), .016, .30, n=12)
    K.prim("cone", "pc", U.CREAM(), pc, loc=(0, 0, .0), rot=(PI, 0, 0), radius1=.016, radius2=.002, depth=.045, vertices=12)
    b = L.burghi()

    def anim(t, lt, u):
        d["oc"].set(t, .04)
        sway(d, t)
        d["R"].set(10 + seg(u, .45, .75), seg(u, .02, .38))
        d["c"].set(6.95)
        bu(T, t, lt, b, .15, 3.62, 0, z=.31, look=(-.1, -.7), wide=.9, brow=-.2, nod=.22, arms=(1.55, 1.75), blink=lt - .6)
        k = seg(u, .45, .75)
        pc.location, pc.rotation_euler = (.30 + .13 * k + .15, 2.98 + .17 + .012 * math.sin(38 * k), 1.115 + .02 * abs(math.sin(19 * k))), (-.5, .45, 0)
        dolly(u, (-.35, 1.65, 2.25), (.30, 2.05, 1.95), (.15, 3.02, 1.05), (.30, 3.06, 1.05), 23, (-.08, .05))
        return {}
    return anim


def s_seven(S, T):
    """At seven: the clock's big hand falls on twelve; the lever drops: ding; at the same moment the sky behind it goes on."""
    oc = L.lake(.85)
    st = L.Storm(c=(-5, 34))
    c = L.Clock(None, (.25, 2.6, .10), 1.05, .15)
    L.key(1.2, (.2, 2.6, 1.2))
    z = L.ziad((-.62, 2.75, .05), .35)

    def anim(t, lt, u):
        oc.set(t, .04)
        k = seg(u, .55, .60)
        st.set(t, 1.5 * k, [(lt - lt % 9 + 0, 0)] if 0 else [], None, rate=1.5, base=.012 + .5 * math.exp(-((u - .62) / .05) ** 2))
        c.set(lerp(6.80, 7., ease(seg(u, .05, .55))), math.sin(PI * seg(u, .52, .70)))
        zi(T, t, z, (.44, -.30, 1.30, .1, .9), RR, 1, yaw=.35, brows=.6, blink=lt - 1.)
        dolly(u, (.9, -.1, 1.5), (.35, -.35, 1.45), (.0, 2.7, 1.25), (-.15, 2.9, 1.40), 21, (.05, -.04))
        return {}
    return anim


def s_leave(S, T):
    """And when does it leave? Burghi yawns, one eye sinks, the chin falls on the book; he jumps up: he was awake!"""
    d = office()
    b = L.burghi()

    def anim(t, lt, u):
        d["oc"].set(t, .04)
        d["st"].set(t, 1.1, [(.8, 2)], lt)
        sway(d, t)
        d["R"].set(12)
        d["c"].set(9.4)
        k = ease(seg(u, .50, .78)) * (1 - seg(u, .84, .88))
        bu(T, t, lt, b, .15, 3.62, .0, z=.31 - .10 * k, look=(-.2, -.3 * k), wide=lerp(.95, .16, k) + .5 * seg(u, .86, .9), brow=.2 - .5 * k, nod=.42 * k, tilt=.14 * k, arms=(1.5, 1.5 + .7 * math.sin(PI * seg(u, .1, .45))), blink=9)
        dolly(u, (.75, 1.0, 1.75), (.35, 1.15, 1.60), (.10, 3.5, 1.30), (.12, 3.5, 1.28), 22, (.05, -.05))
        return {}
    return anim


def s_shift(S, T):
    """Near dawn: a whole shift in one shot: the camera glides past the houses while the night turns: stars run, one flash after the other, the clock hands race by; the horizon turns gold and the cloud falls asleep."""
    oc = L.lake(.8)
    st = L.Storm()
    L.village()
    ss = O.stars(420, big=2.)
    S_ = K.light("SUN", (0, 0, 20), 0, (1, .74, .34), .06, (6, -4, 16))
    S_.visible_glossy = False
    su = ball(glow("l_sun", (1, .56, .12), 3.), None, (16, 80, -8), (4.5, .5, 4.5))
    c = L.Clock(None, (0, 0, 0), .75, 0)

    def anim(t, lt, u):
        oc.set(1.6 * t, .04)
        ss(t)
        n = 1 - seg(u, .70, .92)
        st.set(2.2 * t, 1.5 * n, [(.2 + .28 * i, (3 * i) % 5) for i in range(9)] if u < .72 else [], lt, rate=1.7)
        S_.data.energy = 1.7 * seg(u, .74, 1.)
        su.location.z = -8 + 9.5 * ease(seg(u, .70, 1.))
        x = lerp(-1.1, .95, u)
        c.E.location = (x + .62, 1.7, lerp(.95, 1.0, u))
        c.E.rotation_euler.z = -.25
        c.set(7 + 9 * ease(u))
        dolly(u, (-1.1, -1.6, 1.7), (.95, -1.6, 1.8), (-.4, 9, 1.9), (.9, 9, 1.95), 20, (-.03, .03))
        return {}
    return anim


def s_howmany(S, T):
    """How many nights? Burghi on tiptoe... on the rim of his wheel, pushes a stack of registers on the desk: it grows out of the picture; he looks round it."""
    d = office(st=False)
    b = L.burghi()
    BK = []
    for i in range(11):
        e = K.empty("bk", (0, 0, 0))
        box((U.TERRA(), U.TEAL(), U.SAFF())[i % 3], e, (0, 0, 0), (.60, .44, .095), bevel=.012)
        box(U.CREAM(), e, (0, -.012, 0), (.575, .425, .074), bevel=0)
        BK.append((e, .05 * math.sin(7 * i), .25 * math.sin(3 * i)))
    d["R"].E.scale = (.001,) * 3

    def anim(t, lt, u):
        d["oc"].set(t, .04)
        sway(d, t)
        d["c"].set(8.1)
        for i, (e, x, r) in enumerate(BK):
            k = seg(u, .02 + .05 * i, .10 + .05 * i)
            e.location = (.22 + x + .012 * i * math.sin(2.2 * t), 3.02, 1.10 + .097 * i + .9 * (1 - k) ** 2)
            e.rotation_euler = (0, .010 * i * math.sin(2.2 * t), r)
            e.scale = (1 if k > 0 else .0001,) * 3
        q = ease(seg(u, .62, .80))
        bu(T, t, lt, b, lerp(.0, -.48, q), 3.58, .1, z=.31, look=(lerp(0, .7, q), lerp(.6, .1, q)), wide=1.1, brow=.8, tilt=-.20 * q, arms=(2.0, 2.0), blink=lt - .8)
        dolly(u, (-.9, .7, 1.35), (-.55, .3, 1.60), (.1, 3.3, 1.25), (.05, 3.3, 1.50), 21, (-.05, .05))
        return {}
    return anim


def s_year(S, T):
    """Three hundred nights: a wheel of a year: three hundred and more small paper lanterns in a spiral in the dark air over the lake go on one after the other with a small lightning in each; only a few stay dark; Ziad stands small in the middle."""
    oc = L.lake(.6)
    O.stars(300, big=1.6)(0)
    n = 365
    a = np.arange(n) * 2.399963
    r = .135 * np.sqrt(np.arange(n) + 6)
    X = np.stack([r * np.cos(a), 8 + 0 * r, 3.0 + r * np.sin(a)], -1)
    off = np.zeros(n, bool)
    off[np.random.default_rng(5).permutation(n)[:68]] = True
    Dn = W.Dots(n, (1, .66, .16), 2.6, "nt1")
    Dk = W.Dots(n, (.09, .12, .09), .1, "nt0")
    z = L.ziad((0, 5.0, .02), .1)
    L.key(.9, (0, 5, 1.2))
    K.light("AREA", (0, 6.6, 3.4), 60, (1, .66, .24), 3., (0, 4, .5)).visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .03)
        k = np.clip(u * 1.35 * n - np.arange(n), 0, 6) / 6
        w = .10 * t
        c, s = math.cos(w), math.sin(w)
        P_ = np.stack([c * (X[:, 0]) - s * (X[:, 2] - 3), X[:, 1], 3 + s * X[:, 0] + c * (X[:, 2] - 3)], -1)
        pop = 1 + .8 * np.sin(PI * np.minimum(1, k))
        tw = 1 + .18 * np.sin(9 * t + 1.7 * np.arange(n))
        Dn.set(P_, .056 * k * pop * tw * ~off)
        Dk.set(P_, .040 * (k > 0) * off + .018 * (k == 0))
        zi(T, t, z, (.46, -.24, 1.55, .1, .9), (-.46, -.24, 1.55, .1, .9), 1, yaw=.15 * math.sin(t), pitch=-.12, brows=.9, blink=lt - 1.2)
        dolly(u, (.6, -.4, 1.4), (-.1, -2.6, 1.2), (0, 7, 2.6), (0, 7, 2.75), 21, (.10, -.04))
        return {}
    return anim


def s_tired(S, T):
    """Three hundred?! I am tired after one hour: Burghi lies across the desk like a wet cloth, a small fan blows on his face, the lamp shines on his soles... wheel, which still turns a little."""
    d = office()
    b = L.burghi()
    fn = K.empty("fan", (-.62, 2.95, 1.04))
    cyl(U.TERRA(), fn, (0, 0, .015), .09, .03)
    cyl(U.GOLD(), fn, (0, 0, .13), .010, .22)
    rt = K.empty("fnr", (.03, 0, .27), fn)
    ring(U.GOLD(), fn, (.03, 0, .27), .14, .008, (0, PI / 2, 0))
    for i in range(4):
        ball(U.TEAL(), rt, (0, .06 * math.cos(PI / 2 * i), .06 * math.sin(PI / 2 * i)), (.008, .06, .035), (PI / 2 * i, 0, 0))
    d["R"].E.scale = (.001,) * 3

    def anim(t, lt, u):
        d["oc"].set(t, .04)
        d["st"].set(t, 1.2, [(.7, 0), (1.8, 4)], lt)
        sway(d, t)
        d["c"].set(8.0)
        rt.rotation_euler.x = 22 * t
        bu(T, t, lt, b, 1.0, 3.0, 0, z=1.22, look=(-.3, .2), wide=lerp(1.3, .5, ease(u)), brow=.9, tilt=.03 * math.sin(3 * t), arms=(.6 + .1 * math.sin(2 * t), .5), blink=lt - 1.2)
        b.rotation_euler = (0, -1.42, 0)
        dolly(u, (.3, .2, 1.55), (-.2, .6, 1.70), (.15, 3.0, 1.22), (.0, 3.0, 1.24), 21, (.06, -.04))
        return {}
    return anim


def s_pay(S, T):
    """It asks for no pay: Ziad holds out a coin to the sky on his flat hand; a flash glitters on it; nobody takes it; he shrugs and puts it on Burghi's cap."""
    oc = L.lake(.85)
    st = L.Storm(c=(4, 34))
    z = L.ziad((-.3, 3.0, .30), .3)
    L.raft((-.2, 3.2, .30), 2.6, 2.)
    L.key(1.1, (-.2, 3, 1.4))
    c = cyl(U.GOLD(), None, (0, 0, 0), .045, .012)

    def anim(t, lt, u):
        oc.set(t, .04)
        st.set(t, 1.1, [(.8, 3), (1.7, 1)], lt)
        k = ease(seg(u, .60, .82))
        zi(T, t, z, (lerp(.46, .52, k), lerp(-.34, -.10, k), lerp(1.32, 1.42, k), .1, .95), (lerp(-.22, -.50, k), lerp(-.2, -.12, k), lerp(.9, 1.40, k), .1, .9), 1, yaw=lerp(.35, .02, k), pitch=-.05 * (1 - k), tilt=.10 * k, brows=.7, blink=lt - .8)
        ca, sa = math.cos(.3), math.sin(.3)
        hx, hy = lerp(.46, .52, k), lerp(-.38, -.14, k)
        f = seg(u, .20, .42)
        c.location = (-.3 + hx * ca - hy * sa, 3.0 + hx * sa + hy * ca, .30 + lerp(1.42, 1.52, k) + 1.3 * f * (1 - f))
        c.rotation_euler = (14 * f, .3, 0)
        dolly(u, (.75, .35, 1.65), (.30, .60, 1.75), (.05, 3.1, 1.66), (.0, 3.1, 1.68), 21, (.05, -.05))
        return {}
    return anim


def s_poor(S, T):
    """Poor thing, it needs a holiday! Burghi rises slowly behind the desk, a tear of oil in his eye, his claw goes to the drawer; a wicked good idea shines on his face."""
    d = office()
    b = L.burghi()
    te = ball(K.pbr("l_oil", (.10, .055, .012), .05, coat=1.), None, (0, 0, -5), (.022, .02, .032))

    def anim(t, lt, u):
        d["oc"].set(t, .04)
        d["st"].set(t, 1.0, [(1.2, 1)], lt)
        sway(d, t)
        d["R"].set(14)
        d["c"].set(10.3)
        k = ease(seg(u, .0, .35))
        q = seg(u, .55, .7)
        bu(T, t, lt, b, .15, 3.60, 0, z=lerp(-.25, .31, k), look=(lerp(-.5, .3, q), lerp(.4, -.1, q)), wide=lerp(.85, 1.35, q), brow=lerp(1, -.4, q) if q < 1 else -.4, tilt=.10 * (1 - q), arms=(1.6 + .8 * q, 1.5 + .9 * q), blink=lt - .9)
        v = seg(u, .25, .55)
        te.location = (.02, 3.21, .31 + 1.02 - .22 * v) if 0 < v < 1 else (0, 0, -5)
        dolly(u, (.55, .5, 1.45), (.12, 1.15, 1.45), (.15, 3.5, 1.20), (.15, 3.5, 1.36), 22, (-.04, .04))
        return {}
    return anim


def s_dont(S, T):
    """Do not touch anything: Ziad's face comes in from the right, very earnest, finger up; behind him, small and out of his sight, Burghi slowly pulls the drawer open."""
    d = office()
    z, b = L.ziad((-.85, 2.1, .30), .15), L.burghi()
    dr = box(O.WOOD(0), d["d"], (.40, -.30, .56), (.26, .10, .17))

    def anim(t, lt, u):
        d["oc"].set(t, .04)
        d["st"].set(t, 1.0, [(.9, 0)], lt)
        sway(d, t)
        d["R"].set(14)
        d["c"].set(10.4)
        zi(T, t, z, (.30, -.34, 1.42 + .03 * math.sin(8 * t), .7, .2), RR, 1, yaw=.12, pitch=.06, brows=-.7, blink=lt - 1.)
        k = ease(seg(u, .35, .9))
        dr.location.y = -.30 - .22 * k
        bu(T, t, lt, b, .62, 3.62, .25, z=.31, look=(-.6 + 1.0 * (u > .55) * (u < .7), -.2), wide=1.0, brow=.5, tilt=-.08, arms=(1.2, 1.2 + .5 * k), blink=lt - .6)
        dolly(u, (-.35, -.35, 1.60), (-.10, .05, 1.62), (-.15, 3.0, 1.48), (.05, 3.0, 1.42), 21, (.05, -.05))
        return {}
    return anim
