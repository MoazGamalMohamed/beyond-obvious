"""FILM 31, scene 15: whose is the fish? dawn.

Lines: 0 B and now, who takes the fish? | 1 Z those who laughed for two hundred years! | 2 B they are many! I shall cut it into small pieces | 3 Z and you? have you not got a lie? | 4 B I caught a whale... with a spoon! | 5 Z nobody will believe that one | 6 Z and you, did you see something real and nobody believed you? | 7 B do not forget to write to us! we shall not laugh. perhaps a little | 8 Z follow us. in the next film a whole planet, buried under our feet! | 9 B a planet? under the cafe? | 10 B Ziad... who is knocking from below?!"""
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
    import radio as D
    import rogue as U
    import taiga as A
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_dawn)), dict(t0=w(1) - .3, f=live(s_laughers)), dict(t0=w(2) - .3, f=live(s_cut)), dict(t0=w(3) - .3, f=live(s_you)),
            dict(t0=w(4) - .3, f=live(s_catch)), dict(t0=w(5) - .3, f=live(s_spoon)), dict(t0=w(6) - .3, f=live(s_ask)), dict(t0=w(7) - .3, f=live(s_write)),
            dict(t0=w(8) - .3, f=live(s_through)), dict(t0=g(8, .55), f=live(s_planet)), dict(t0=w(9) - .3, f=live(s_under)), dict(t0=e(9) + .15, f=live(s_knock)),
            dict(t0=w(10) - .3, f=live(s_who))]


def morning(k=1., sea=.35):
    """The pier in the first sun."""
    P.air("daw31", 1.15)
    o = U.Ocean(U.GLASSW(2), (-34, 34), (3.0, 90), (170, 150), -.40, 0, pw=1.6)
    U.planks(-3, 2.9, 6)
    K.light("AREA", (2.8, -1.7, 3.2), 140 * k, (1, .78, .46), 1.4, (0, 1.8, .9)).visible_glossy = False
    K.light("AREA", (-2.6, -1.4, 2.4), 46 * k, (.50, .92, .85), 1.4, (0, 1.8, .9)).visible_glossy = False
    return o


def s_dawn(S, T):
    """Morning on the pier: the Golden Fish on its barrel in the first sun; gulls stand in a queue before it; Burghi walks round it with folded arms."""
    o = morning()
    U.barrel((.35, 1.75, 0), 1.05)
    f = U.Fish(1.0, (.35, 1.72, .68))
    b = U.burghi()
    from f3103_glass import gulls
    g = gulls(8, 5)

    def anim(t, lt, u):
        o.set(t, .40)
        g(t, (.6, 9, 3.2), 3.2, .9)
        f.set(t, .4, (-.8 + 1.2 * u, .2), .15 * math.sin(t))
        bu(T, t, lt, b, lerp(-.95, -.45, ease(u)), lerp(2.2, 1.65, ease(u)), lerp(1.0, .45, u), look=(.7, 0), wide=.3, brow=-.3, tilt=.06 * math.sin(3 * t), arms=(1.6, 2.1), blink=lt - 1.1)
        dolly(u, (-.95, -1.55, 1.0), (.45, -1.25, 1.25), (-.05, 1.8, 1.0), (.05, 1.8, 1.05), 21, (.05, -.05))
        return {}
    return anim


def s_laughers(S, T):
    """Those who laughed for two hundred years: a queue winds along the whole pier and out of the picture: wigs, top hats, scholars; the first holds out both hands, very embarrassed."""
    o = morning()
    f = U.Fish(.8, (0, 0, 0), base=False)
    z = U.ziad((-1.05, 1.55, 0), .55)
    F_ = []
    ks = ("expert1", "curator", "clerk1", "officer", "mason", "clerk2", "expert1", "curator", "sailor", "clerk1")
    for i, k in enumerate(ks):
        x, y = -.02 + .50 * i, 1.62 + .20 * math.sin(1.1 * i) + .06 * i
        q = folk(k, (x, y, 0), -1.0 + .10 * i, .92)
        if i in (1, 2, 7):
            V.lathe("tph", [(.0, .34), (.17, .34), (.155, .02), (.25, .0), (.25, -.01), (.0, -.01)], (U.IRON(), U.TERRA(), U.TEAL())[i % 3], q.H, n=50).location = (0, .02, .42)
        F_.append(q)

    def anim(t, lt, u):
        o.set(t, .4)
        for i, q in enumerate(F_):
            s = math.sin(2.2 * t + 1.3 * i)
            q.pose(t + i, look=(-.5 + .3 * s, -.5), brow=.7, nod=.14 + .05 * s, tilt=.06 * s, a=(.14, -.38 if i == 0 else -.28, .85 if i == 0 else .62), b=(-.14, -.38 if i == 0 else -.28, .85 if i == 0 else .62), blink=(t + .7 * i) % 2.5)
        f.E.location = (-.62 + .02 * math.sin(3 * t), 1.12, 1.06)
        f.set(t, .5, (.8, .1), .10 * math.sin(2 * t))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (.02, -.46, .98, .0, .7), 1, yaw=.35, pitch=.05, brows=.5, blink=lt - .9)
        dolly(u, (-.95, -1.55, 1.25), (.95, -1.65, 1.35), (-.15, 1.7, .98), (1.15, 1.7, 1.0), 21, (.04, -.04))
        return {}
    return anim


def s_cut(S, T):
    """I shall cut it into small pieces: Burghi measures the fish with a ruler, big saw in the other claw; the fish sees the saw; it hops off the barrel by itself and runs for it."""
    o = morning()
    U.barrel((.30, 1.70, 0), 1.05)
    f = U.Fish(.95, (.30, 1.66, 1.02), base=False)
    b = U.burghi()
    sw = K.empty("saw", (0, 0, 0))
    v = [(0, 0), (.62, .06)] + [(.62 - .031 * i, (-.02 if i % 2 else -.055)) for i in range(20)]
    K.mesh("saw", [(x, 0, z) for x, z in v], [tuple(range(len(v)))], U.IRON(), sw, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .012
    box(O.WOOD(0), sw, (-.07, 0, .01), (.16, .04, .13), bevel=.02)

    def anim(t, lt, u):
        o.set(t, .4)
        k = seg(u, .52, 1.)
        h = abs(math.sin(4 * PI * k)) if k > 0 else 0
        f.E.location = (.30 + 1.9 * k, 1.66 - .5 * k, lerp(1.02, .42, min(1, 3 * k)) + .30 * h)
        f.E.rotation_euler = (0, .25 * math.sin(8 * PI * k) + .06 * math.sin(30 * t) * seg(u, .30, .5) * (k == 0), 0)
        f.set(t, 1. if u > .3 else .3, (-.9 if k == 0 else .4, .2), PI * ease(seg(k, 0, .2)))
        a = math.sin(5 * t)
        sw.location, sw.rotation_euler = (-.26, 1.38, 1.30 + .03 * a), (0, -.55 + .20 * a - .4 * k, -.25)
        bu(T, t, lt, b, -.62 + .10 * k, 1.68, .50, look=(.8, -.1), wide=.3 + .6 * (k > 0), brow=-.5 + 1.1 * (k > 0), tilt=.05 * a, arms=(1.6, 2.0 + .1 * a), blink=lt - .6)
        dolly(u, (-.75, -1.45, 1.25), (.55, -1.35, 1.15), (-.05, 1.7, 1.05), (.35, 1.7, .95), 21, (.05, -.05))
        return {}
    return anim


def s_you(S, T):
    """And you, have you not got a lie? Ziad leans on the mic stand on the empty stage and turns it to Burghi; the lamps look at him; Burghi looks behind himself: nobody else there."""
    c = U.Cafe("stage", .85)
    b = U.burghi()
    z = U.ziad((-.62, 1.80, 0), .45)
    U.mic((.08, 1.30, 0), .88)
    K.light("SPOT", (1.0, -.8, 3.6), 360, (1, .84, .54), .1, (.62, 1.7, .8)).data.spot_size = .5

    def anim(t, lt, u):
        c.set(t)
        a = ease(seg(u, .35, .50)) * (1 - ease(seg(u, .66, .80)))
        zi(T, t, z, (.52, -.34, 1.16, .0, .4), RR, 1, yaw=.5, pitch=.02, brows=.7, blink=lt - 1.)
        bu(T, t, lt, b, .68, 1.72, -.35 + 2.4 * a, look=(-.6, .2), wide=.4 + .5 * seg(u, .7, .85), brow=.5, tilt=.05 * math.sin(3 * t), arms=(1.4, 1.4 + .8 * seg(u, .75, .9)), blink=lt - .5)
        dolly(u, (.65, -1.35, 1.35), (-.25, -1.15, 1.25), (0, 1.7, 1.12), (.12, 1.7, 1.12), 21, (-.05, .05))
        return {}
    return anim


def s_catch(S, T):
    """I caught a whale with a spoon: his picture book moment: a tiny boat, Burghi stands in it with a coffee spoon on a line; out of the sea rises a whale as big as a street, the spoon in its mouth, surprised."""
    P.air("har31", 1.35)
    o = U.Ocean(U.GLASSW(0), (-40, 40), (-6, 90), (200, 180), 0., 0, pw=1.6)
    w = D.Whale(.62, loc=(1.7, 12, 0), rot=0.)
    bt = Z.Boat(.75, False)
    b = U.burghi()
    K.light("AREA", (-5, 1, 6), 700, (1, .74, .42), 2.5, (0, 10, 2)).visible_glossy = False
    f = [U.spray(420, 31 + i) for i in range(2)]
    n = 40
    ln = K.mesh("lne", np.zeros((n * 2, 3)), OK.grid(n, 2), U.CREAM(), None)
    ln.modifiers.new("t", "SOLIDIFY").thickness = .012
    sp = K.empty("spn", (0, 0, 0))
    P.spoon((0, 0, 0), (0, 0, 0), None, 2.2).parent = sp

    def anim(t, lt, u):
        o.set(t, .45)
        k = ease(seg(u, .10, .62))
        w.E.rotation_euler = (0, lerp(1.0, 1.28, k), .35)
        w.E.location = (2.0, 12, lerp(-4.6, 1.15, k))
        w.bend(1.5 * t, .05)
        w.look(-.4, .2, 0, 1.)
        top = w.E.matrix_basis @ mathutils_v((-5.9, -.1, -.1))
        x, y = -1.9, 9.2
        o.ride(bt.E, x, y, .2, .5, .05)
        h = o.at(x, y)
        bu(T, t, lt, b, x - .1, y - .05, .75, z=h + .25, look=(.7, .5), wide=.4, brow=.2, tilt=-.18 + .05 * math.sin(5 * t), arms=(1.9, 2.3), blink=9)
        a = np.array([x + .42, y - .25, h + 1.05])
        c = np.array(top)
        v = np.linspace(0, 1, n)[:, None]
        p = a + (c - a) * v + np.array([0, 0, -.6]) * np.sin(PI * v) * (1 - .8 * k)
        A.put(ln, np.concatenate([p - [0, 0, .010], p + [0, 0, .010]]))
        sp.location, sp.rotation_euler = c + [-.05, -.10, .02], (.2, .6, 0)
        d = lt / max(u, 1e-3)
        for i, g in enumerate(f):
            g(lt - (.14 + .10 * i) * d, (1.7 + .5 * i, 11.4, .2), 6.5, 2.4, (0, -.5), .10)
        dolly(u, (-3.4, -.6, 1.8), (-1.8, -1.4, 2.6), (-.2, 11, 1.8), (.2, 11, 2.7), 21, (.06, -.05))
        return {}
    return anim


def mathutils_v(p):
    import mathutils
    return mathutils.Vector(p)


def s_spoon(S, T):
    """Nobody will believe that one: Ziad on the pier with folded arms; behind him, far out, unseen, the whale leaps by with the spoon in its mouth."""
    o = morning()
    z = U.ziad((-.85, 1.60, 0), .20)
    w = D.Whale(.36, loc=(0, 11, 0), rot=PI)
    f = [U.spray(260, 41 + i) for i in range(2)]

    def anim(t, lt, u):
        o.set(t, .4)
        k = seg(u, .18, .82)
        d = lt / max(u, 1e-3)
        w.E.location = (lerp(-1.0, 4.6, k), 11, -1.6 + 4.2 * math.sin(PI * k))
        w.E.rotation_euler = (0, lerp(-.85, .85, k), PI)
        w.bend(3 * t, .05)
        f[0](lt - .26 * d, (-.4, 10.5, -.2), 5., 1.5, (0, 0), .08)
        f[1](lt - .76 * d, (3.9, 10.5, -.2), 5.5, 1.8, (0, 0), .08)
        zi(T, t, z, (.16, -.38, 1.16, .5, .7), (-.14, -.42, 1.10, .5, .7), 1, yaw=.12 - .2 * seg(u, .3, .5), pitch=.02, brows=-.3 + .5 * u, blink=lt - .7)
        dolly(u, (-.95, -1.25, 1.25), (-.25, -1.45, 1.40), (.0, 1.8, 1.25), (.15, 1.8, 1.28), 21, (-.04, .04))
        return {}
    return anim


def s_ask(S, T):
    """And you, did you see something real? Ziad sits down on the edge of the pier next to the camera and looks straight at us; the sun comes up behind him."""
    o = morning(1.1)
    z = U.ziad((.05, 1.35, 0), .0)
    sn = ball(glow("r_sun", (1, .52, .12), 3.2), None, (2.6, 60, -.6), (3.4, .4, 3.4))

    def anim(t, lt, u):
        o.set(t, .35)
        sn.location.z = lerp(.2, 4.2, u)
        q = ease(seg(u, .08, .24)) * (1 - .6 * ease(seg(u, .55, .8)))
        zi(T, t, z, (lerp(.40, .16, q), lerp(-.22, -.52, q), lerp(1.0, 1.18, q), .2, .3), (-.36, -.22, lerp(.98, 1.10, 1 - q), .1, .4), 1, yaw=-.05, pitch=.03, brows=.6, blink=lt - 1.6)
        dolly(u, (.45, -.65, 1.42), (.12, -.20, 1.48), (.04, 1.4, 1.36), (.04, 1.4, 1.42), 24, (.03, -.03))
        return {}
    return anim


def s_write(S, T):
    """Do not forget to write to us! Burghi in a letterbox: his head looks out of the slot of a big red-brown post box on the pier, envelopes come in round him; he presses his lips together... a giggle shakes the box."""
    o = morning()
    b = U.burghi()
    m = U.TERRA()
    e = K.empty("pbx", (0, 1.70, 0))
    box(m, e, (0, .30, .62), (1.05, .10, 1.24), bevel=.03)
    for s in (-1, 1):
        box(m, e, (s * .50, 0, .62), (.08, .66, 1.24), bevel=.02)
    box(m, e, (0, -.32, .42), (1.05, .08, .84), bevel=.02)
    box(U.SAFF(), e, (0, -.37, .80), (1.08, .05, .07), bevel=.01)
    e2 = K.empty("ico", (0, -.375, .42), e)
    box(U.CREAM(), e2, size=(.42, .02, .28), bevel=.005)
    K.tube("ico", [(-.20, -.014, .13), (0, -.014, -.02), (.20, -.014, .13)], .010, O.WOOD(0), e2)
    EN = [box(U.CREAM(), None, (0, -30, 0), (.22, .006, .15), bevel=0) for _ in range(12)]
    q = np.random.default_rng(8).random((12, 3))

    def anim(t, lt, u):
        o.set(t, .4)
        g = seg(u, .72, .80)
        s = math.sin(27 * t) * g
        e.rotation_euler.y = .018 * s
        e.location.z = .012 * abs(s)
        for i, p in enumerate(EN):
            k = ((lt * .55 + i / 12) % 1)
            a = 2 * PI * q[i, 0]
            x0, z0 = 2.0 * math.cos(a), 1.8 + .9 * abs(math.sin(a))
            p.location = (lerp(x0, .30 * (q[i, 1] - .5), k), lerp(-.2 + 1.2 * q[i, 2], 1.62, k), lerp(z0, .90, k) + .5 * math.sin(PI * k)) if k < .96 else (0, -30, 0)
            p.rotation_euler = (2 * k + i, 3 * k * q[i, 1], 4 * k)
        bu(T, t, lt, b, 0, 1.72, .05, z=.24 + .03 * s, look=(0, .1), wide=.4 - .4 * g, brow=.6, tilt=.06 * math.sin(3 * t) + .04 * s, arms=(2.2, 2.2), blink=lt - 1.2, shake=.5 * g)
        dolly(u, (.65, -1.25, 1.35), (-.20, -.95, 1.45), (0, 1.6, 1.08), (0, 1.6, 1.15), 22, (.05, -.05))
        return {}
    return anim


def s_through(S, T):
    """In the next film: the camera dives: through the planks, through sand, through rock layers with bones and an anchor, faster and faster down to a red glow."""
    K.world((.018, .010, .005), 1)
    q = np.random.default_rng(7)
    ly = [((.40, .19, .06), .9), ((.40, .26, .11), 1.4), ((.24, .13, .055), 1.6), ((.30, .10, .035), 1.8), ((.17, .070, .030), 2.0), ((.36, .085, .018), 2.2), ((.50, .14, .015), 3.0), ((.66, .24, .02), 4.0)]
    z0 = 0.
    ZB = []
    n = 150
    for i, (c, h) in enumerate(ly):
        a, v = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, 12))
        r = 1.55 + .10 * np.sin(5 * a + i) + .07 * np.sin(11 * a + 3 * v + i) + .06 * np.sin(17 * a - 5 * v)
        m = K.pbr("r_ly%d" % i, c, .9, bump=1.2, bscale=7, col2=tuple(.65 * w for w in c), cscale=2.2) if i < 6 else glow("r_ly%d" % i, c, .5 + .5 * (i - 6))
        K.mesh("lyr", np.stack([r * np.cos(a), r * np.sin(a), z0 - h * v], -1).reshape(-1, 3), OK.grid(n, 12), m, None)
        ring(K.pbr("r_ly%d" % min(i, 5), ly[min(i, 5)][0], .9), None, (0, 0, z0), 1.60, .09)
        for j in range(5):
            b = q.random() * 6.28
            ball(K.pbr("r_stn%d" % (j % 2), ((.30, .22, .14), (.16, .11, .08))[j % 2], .9, bump=1., bscale=5), None, (1.5 * math.cos(b), 1.5 * math.sin(b), z0 - h * q.random()), (.12 + .15 * q.random(), .15, .12))
        ZB.append(z0)
        K.light("POINT", (.4, -.3, z0 - .3), 26 + 9 * i, (1, .70 - .05 * i, .40 - .04 * i), .2)
        z0 -= h
    for i in range(12):
        box(O.WOOD(i % 3), None, (-2 + .36 * i, 0, .04), (.35, 4, .07), bevel=.01) if abs(-2 + .36 * i) > .55 else None
    for i in range(4):
        b = 1.2 * i
        K.tube("bon", [(1.42 * math.cos(b), 1.42 * math.sin(b), -2.6 - .9 * i), (1.30 * math.cos(b + .35), 1.30 * math.sin(b + .35), -2.4 - .9 * i)], .045, U.CREAM())
        for s in (0, 1):
            ball(U.CREAM(), None, ((1.42 - .12 * s) * math.cos(b + .35 * s), (1.42 - .12 * s) * math.sin(b + .35 * s), -2.6 + .2 * s - .9 * i), .075)

    ball(glow("r_cor", (1, .60, .14), 2.), None, (0, 0, z0 + .4), (1.7, 1.7, 1.))

    def anim(t, lt, u):
        k = u ** 1.7
        z = lerp(2.4, -11.5, k)
        cam((.25 * math.cos(2 * u), .25 * math.sin(2 * u) - .1, z), (.05, .05, z - 5), 15, roll=1.6 * u)
        return {}
    return anim


def s_planet(S, T):
    """A whole planet, buried under our feet: the Earth cut open: green outside, glowing honey inside; round the core lie two huge dark lumps, the rest of the other planet; one of them opens an eye."""
    P.air("spc31", 1.)
    O.stars(500, big=2.6)(0)
    E = K.empty("cte", (0, 6, 1.2))
    e = G.earth((0, 0, 0), 2.0)
    e.parent = E
    G.aim(e, 20, 12)
    m = [K.pbr("r_mn%d" % i, c, .9, bump=.7, bscale=5, col2=c2, cscale=1.6, emit=c, es=s) for i, (c, c2, s) in enumerate((((.60, .20, .025), (.74, .30, .04), .30), ((.80, .36, .05), (.92, .50, .10), .7), ((.98, .66, .22), (1., .80, .40), 1.6)))]
    for i, r in enumerate((1.93, 1.08, .52)):
        cyl(m[i], E, (0, -2.04 - .012 * i, 0), r, .02, (PI / 2, 0, 0), 120, 0)
    ring(U.TEAL(), E, (0, -2.02, 0), 1.98, .075, (PI / 2, 0, 0))
    lm = K.pbr("r_thm", (.12, .040, .018), .85, bump=1.2, bscale=4, col2=(.20, .065, .025), cscale=1.5)
    LP = []
    for s in (-1, 1):
        a = np.linspace(0, 2 * PI, 70, endpoint=False)
        g = K.empty("lmp", (0, -2.09, 0), E)
        v = []
        for b in a:
            th = (.62 + .03 * math.sin(3 * b)) * math.cos(b)
            rr = 1.10 + (.40 + .07 * math.sin(4 * b + s) + .05 * math.sin(7 * b)) * max(0, math.sin(b)) - .02 * (math.sin(b) < 0)
            v.append((s * rr * math.cos(th), 0, rr * math.sin(th)))
        o = K.mesh("lmp", v, [tuple(range(70))], lm, g, smooth=False)
        o.modifiers.new("t", "SOLIDIFY").thickness = .06
        LP.append(g)
    y = K.empty("ley", (1.27, -2.16, .05), E)
    ball(O.IVOR(), y, s=(.13, .05, .13))
    pu = ball(O.INK(), y, (0, -.04, 0), (.05, .02, .055))
    K.light("SUN", (-6, -6, 5), 2.2, (1, .84, .60), .03, (0, 5, 1))
    l = K.light("AREA", (0, 2.4, 1.2), 60, (1, .60, .25), 1.5, (0, 5, 1.2))
    l.visible_glossy = False

    def anim(t, lt, u):
        s = 1 + .012 * math.sin(3 * t)
        for g in LP:
            g.scale = (s, 1, s)
        k = ease(seg(u, .55, .68))
        y.scale.z = max(.04, k)
        pu.location = (-.05 * seg(u, .75, .85), -.04, .03)
        dolly(u, (-1.6, -2.4, 2.0), (.55, -.9, 1.35), (0, 5, 1.2), (.35, 5, 1.2), 21, (-.08, .06))
        return {}
    return anim


def s_under(S, T):
    """A planet? Under the cafe? Burghi lies flat on the planks and looks through a knot hole; warm light comes out of it onto his eye."""
    c = U.Cafe("stage", .7)
    b = U.burghi()
    for x in (.16,):
        cyl(glow("r_hol", (1, .50, .10), 3.), None, (x, 1.32, .004), .055, .01)
    l = K.light("SPOT", (.16, 1.32, .02), 60, (1, .56, .16), .04, (.13, 1.42, 1.0))
    l.data.spot_size = .8

    def anim(t, lt, u):
        c.set(t)
        k = ease(seg(u, .0, .28))
        l.data.energy = 60 * (1 + .25 * math.sin(5 * t))
        bu(T, t, lt, b, .14, 1.85, .0, z=.04 * k, look=(.0, -.9), wide=.3 + .6 * seg(u, .5, .6), brow=-.4, tilt=.08 * math.sin(2 * t), nod=.10, arms=(1.2 + .8 * k, 1.2 + .8 * k), blink=lt - .8)
        b.rotation_euler.x = .62 * k
        dolly(u, (-.85, -.85, .55), (.35, -.65, .75), (.05, 1.5, .62), (.10, 1.5, .62), 21, (.07, -.06))
        return {}
    return anim


def s_knock(S, T):
    """No word: the empty floor close; knock... a plank jumps; knock... dust and lamps jump; knock... the Golden Fish falls over."""
    c = U.Cafe("stage", .8)
    f = U.Fish(.62, (.55, 1.75, .02), base=False)
    pk = [box(O.WOOD(i % 3), None, (-.42 + .20 * i, 1.5, .03), (.192, 1.7, .05), bevel=.006) for i in range(5)]
    cu = P.cup((-.72, 1.55, .0), .9)
    D3 = W.Dots(160, (.80, .62, .38), .1, "dst")
    q = np.random.default_rng(1).random((160, 4))

    def anim(t, lt, u):
        c.set(t)
        d = lt / max(u, 1e-3)
        s, last = 0, 9
        for i in range(3):
            h = lt - (.08 + .30 * i) * d
            if h > 0:
                s = (1 + .35 * i) * math.exp(-7 * h) * abs(math.sin(14 * h + .5))
                last = h
        for i, p in enumerate(pk):
            w = math.exp(-((i - 2) / 1.1) ** 2)
            p.location.z = .03 + .16 * s * w
            p.rotation_euler.x = .07 * s * w
        cu.location.z, cu.rotation_euler.y = .10 * s, .3 * s
        fl = ease(seg(u, .72, .84))
        f.E.location.z = .34 - .12 * fl + .10 * s
        f.E.rotation_euler.y = 1.35 * fl
        f.set(t, .3 + .7 * s, (-.5, -.7), 0)
        a = 2 * PI * q[:, 0]
        r = (.15 + .7 * q[:, 1]) * (1 - np.exp(-4 * last)) if last < 9 else 0 * q[:, 1]
        D3.set(np.column_stack([0 + r * np.cos(a), 1.5 + .8 * r * np.sin(a), .10 + .35 * q[:, 2] * math.exp(-1.6 * last) * min(1, 6 * last)]), .012 * (.4 + q[:, 3]) * (last < 9) * math.exp(-1.7 * last))
        cam((lerp(-.75, -.35, u), lerp(-.75, -.45, u), .62 + .02 * s), (.06, 1.55, .22 + .02 * s), 22, roll=.05 - .10 * u + .02 * s)
        return {}
    return anim


def s_who(S, T):
    """Who is knocking from below?! Burghi has jumped into Ziad's arms; both stare at the plank from which light comes through every gap; it lifts a finger's breadth... black."""
    c = U.Cafe("stage", .7)
    z = U.ziad((-.28, 1.85, 0), .10)
    b = U.burghi()
    gl = [box(glow("r_hol", (1, .50, .10), 3.), None, (.62 + .20 * i, 1.35, .008), (.022, 1.1, .010), bevel=0) for i in range(4)]
    pk = [box(O.WOOD(i % 3), None, (.72 + .20 * i, 1.35, .03), (.170, 1.15, .05), bevel=.006) for i in range(3)]
    l = K.light("AREA", (.92, 1.35, .06), 0, (1, .54, .15), .5, (.70, 1.45, 2.))

    def anim(t, lt, u):
        c.set(t)
        k = ease(seg(u, .55, .95))
        l.data.energy = 10 + 70 * k * (1 + .2 * math.sin(9 * t))
        for i, p in enumerate(pk):
            p.location.z = .03 + .13 * k * (i == 1) + .01 * abs(math.sin(16 * t)) * (1 - k)
        s = .010 * math.sin(37 * t)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (.06, -.44, .86, .0, .7), 1, yaw=.45, pitch=.10, brows=1., blink=9)
        bu(T, t, lt, b, .02 + s, 1.46, .35, z=.36 + s, look=(.8, -.8), wide=1., brow=1., tilt=-.16 + s, arms=(2.3, 1.5), blink=9, shake=1.)
        dolly(u, (.75, -1.55, 1.35), (.15, -1.25, 1.15), (.15, 1.7, 1.15), (.30, 1.7, .98), 21, (-.05, .07))
        return {}
    return anim
