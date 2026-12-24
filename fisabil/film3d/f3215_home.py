"""FILM 32, scene 15: he never turns his face away.

Lines: 0 Z it is time for you to go home, Moon | 1 B he moves away from us every year. is he angry? | 2 Z he moves away by about four centimetres. but he never turns his back to us! | 3 B because his mother is here | 4 Z perhaps, Burghi... perhaps | 5 B I left a plate of soup for her, beside the hole | 6 Z and you, if you knocked on the door of the Earth... what would you ask her? | 7 B do not forget to write us your question! | 8 Z follow us. in the next film... a lightning that returns to the same place, night after night! | 9 B night after night? and when does it sleep? | 10 B Ziad... the plate is empty! who ate the soup?!"""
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
    import theia as H
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(2, 2, "NASA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_time)), dict(t0=w(1) - .3, f=live(s_away)), dict(t0=w(2) - .3, f=live(s_cm)), dict(t0=g(2, .48), f=live(s_face)),
            dict(t0=w(3) - .3, f=live(s_mother)), dict(t0=w(4) - .3, f=live(s_maybe)), dict(t0=w(5) - .3, f=live(s_soup)), dict(t0=w(6) - .3, f=live(s_you)),
            dict(t0=w(7) - .3, f=live(s_write)), dict(t0=w(8) - .3, f=live(s_next)), dict(t0=g(8, .60), f=live(s_night)), dict(t0=w(9) - .3, f=live(s_sleep)),
            dict(t0=w(10) - .3, f=live(s_empty))]


def shore(k=1.):
    """The beach behind the cafe at dawn: honey sky, teal sea, dunes."""
    P.air("har31", k)
    oc = U.Ocean(None, (-40, 40), (5.2, 80), (170, 150), -.16, 0)
    x, y = np.meshgrid(np.linspace(-14, 14, 150), np.linspace(-4, 7, 100))
    K.mesh("snd", np.stack([x, y, .10 * CO.noise(.9 * x, .9 * y, 4) * np.clip(np.hypot(x, y - 2) - .8, 0, 1) - .9 * np.clip((y - 4.6 + .3 * np.sin(.8 * x)) / 2, 0, 1)], -1).reshape(-1, 3), OK.grid(150, 100), K.pbr("t_shr2", (.44, .29, .11), .95, bump=.8, bscale=14, col2=(.31, .19, .07), cscale=1.5), None)
    K.light("AREA", (-2.2, -1.6, 2.8), 95 * k, (1, .82, .54), 1.3, (0, 2.2, 1)).visible_glossy = False
    K.light("AREA", (2.8, 5, 2.0), 160 * k, (1, .62, .24), 2., (0, 2.4, 1.)).visible_glossy = False
    return oc


def key(tgt=(0, 2, 1), k=1.):
    K.light("AREA", (-2.3, -1.7, 2.8), 75 * k, (1, .84, .58), 1.2, tgt).visible_glossy = False


def s_time(S, T):
    """Time to go home: on the beach at dawn; Ziad kneels... bends to the Moon, ties his yellow scarf... a paper lunch bag to it; the Moon hovers a hand's breadth over the sand."""
    oc = shore()
    z = H.ziad((-.48, 2.2, 0), .4)
    m = H.Moon(.28)
    bg = K.empty("bag", (0, 0, 0))
    box(mat("t_pap", (.62, .40, .17), .9, bump=.6, bscale=20), bg, (0, 0, -.14), (.17, .10, .22), bevel=.012)
    K.tube("bag", [(-.05, 0, -.03), (0, 0, .06), (.05, 0, -.03)], .007, U.CREAM(), bg)

    def anim(t, lt, u):
        oc.set(t, .06)
        k = ease(seg(u, .3, .8))
        X = (.42 + .10 * k, 1.95, .62 + .35 * k + .03 * math.sin(2.2 * t))
        m.set(t, X, (-.6, .4), 1.05, lt - 1.2, .45, .45, tear=-1, smile=1)
        bg.location, bg.rotation_euler = (X[0] + .26, X[1] - .10, X[2] - .14), (0, .15 * math.sin(3 * t), 0)
        zi(T, t, z, (.46, -.36, 1.02 + .12 * k, .1, .8), RR, 1, yaw=.55, pitch=.16 - .06 * k, brows=.4, blink=lt - 1.)
        dolly(u, (.75, -1.5, .95), (.20, -1.3, 1.10), (.0, 2.2, .90), (.05, 2.2, 1.0), 21, (.05, -.05))
        return {}
    return anim


def s_away(S, T):
    """He moves away every year: over the sea the Moon goes up a long stair of light, looks round, one step, looks round; Burghi in front, small, waves with a napkin, blows his nose... his grille in it."""
    oc = shore()
    b = H.burghi()
    m = H.Moon(.42)
    st = glow("t_stp", (1, .62, .16), 1.0)
    ST = [box(st, None, (.9 + .42 * i, 7 + 1.1 * i, .5 + .46 * i), (.85, .5, .035), bevel=.01) for i in range(9)]
    nk = K.mesh("nap", np.zeros((64, 3)), OK.grid(8, 8), U.CREAM(), None)

    def anim(t, lt, u):
        oc.set(t, .06)
        s = 1 + 5.2 * u
        i, f = int(s), ease((s % 1) / .7) if s % 1 < .7 else 1.
        v = i - 1 + f
        m.set(t, (.9 + .42 * v, 7 + 1.1 * v, .95 + .46 * v + .30 * math.sin(PI * min(1, f))), (-.5, -.5), 1.1, lt - 1., .5, .7, yaw=-.12)
        for j, o in enumerate(ST):
            o.scale = (.425 * (1 + .08 * (j == i)), .25, .018)
        w = math.sin(7 * t)
        bu(T, t, lt, b, -.62, 2.2, .5, look=(.7, .6), wide=.9, brow=-.5, tilt=.06 * w, nod=-.08, arms=(1.1, 2.4 + .3 * w), blink=lt - .8)
        a, c = np.meshgrid(np.linspace(0, 1, 8), np.linspace(0, 1, 8))
        A.put(nk, np.stack([-.24 + .10 * w + .26 * a * (1 - .15 * w), 1.95 + .04 * np.sin(5 * a - 8 * t), 1.42 + .05 * w - .22 * c - .05 * np.sin(4 * a - 7 * t)], -1).reshape(-1, 3))
        dolly(u, (-.35, -1.7, .95), (.10, -1.6, 1.10), (.2, 4, 1.35), (.45, 5, 1.75), 20, (-.04, .04))
        return {}
    return anim


def s_cm(S, T):
    """About four centimetres: Ziad's finger tips hold a small golden ruler up against the sky: between two marks the little Moon moves from one to the other exactly once; close."""
    oc = shore()
    z = H.ziad((-.42, 2.1, 0), .25)
    m = H.Moon(.085, None, False)
    R = K.empty("rul", (0, 0, 0))
    box(U.GOLD(), R, (0, 0, 0), (.62, .015, .10), bevel=.005)
    for i in range(13):
        box(O.INK(), R, (-.27 + .045 * i, -.010, .028 if i % 4 else .018), (.006, .004, .035 if i % 4 else .058), bevel=0)

    def anim(t, lt, u):
        oc.set(t, .06)
        R.location, R.rotation_euler = (.26, 1.50, 1.30 + .01 * math.sin(2 * t)), (0, .03 * math.sin(1.6 * t), 0)
        k = ease(seg(u, .30, .70))
        m.set(t, (.17 + .18 * k, 1.50, 1.44 + .05 * math.sin(PI * k)), (-.6, .1), 1.1, lt - 1.1, .1, .2, smile=1)
        zi(T, t, z, (.42, -.56, 1.22, .1, .3), RR, 1, yaw=.45, pitch=.02, brows=.8, blink=lt - 1.)
        dolly(u, (.55, -.70, 1.30), (.18, -.42, 1.40), (-.02, 2.0, 1.36), (.02, 2.0, 1.40), 23, (-.04, .04))
        return {}
    return anim


def s_face(S, T):
    """He never turns his back: space: the green Earth turns; the Moon goes round it on a gold ring once, and its face looks always at her; an arrow of light from its nose to the Earth."""
    P.air("spc32", .9)
    O.stars(600, big=2.4)(0)
    e = G.earth((0, 7, 1.1), 1.05)
    m = H.Moon(.42)
    c0 = np.array((0, 7, 1.1))
    a_ = .50
    K.tube("orb", [tuple(c0 + 2.7 * np.array((math.cos(q), math.sin(q) * math.cos(a_), math.sin(q) * math.sin(a_)))) for q in np.linspace(0, 2 * PI, 90)], .012, U.GOLD())
    D = W.Dots(40, (1, .78, .30), 2.5, "see")
    K.light("AREA", (-3, -1, 5), 280, (1, .84, .60), 2., (0, 7, 1)).visible_glossy = False

    def anim(t, lt, u):
        G.aim(e, 30 + 60 * t, 15)
        q = -2.2 + 5.6 * ease(u)
        p = c0 + 2.7 * np.array((math.cos(q), math.sin(q) * math.cos(a_), math.sin(q) * math.sin(a_)))
        d = c0 - p
        d /= np.linalg.norm(d)
        yw = math.atan2(d[1], d[0]) + PI / 2
        m.set(t, tuple(p), (0, 0), 1., lt - 1.4, 0, .35, yaw=yw, nod=-math.asin(d[2]), smile=1)
        s = (np.arange(40) / 40 + .5 * t) % 1
        D.set(p + d * (.5 + 1.1 * s)[:, None], .014 * np.sin(PI * s))
        dolly(u, (-1.3, -1.7, 3.0), (1.0, -1.7, 2.2), (0, 7, 1.1), (0, 7, 1.1), 22, (-.06, .06))
        return {}
    return anim


def s_mother(S, T):
    """Because his mother is here: Burghi quietly, looks at the ground, pats the sand with his claw; under the sand for a moment a honey light."""
    oc = shore(.95)
    b = H.burghi()
    l = K.light("POINT", (.45, 1.75, .10), 0, (1, .60, .16), .25)
    l.visible_glossy = l.visible_camera = False
    g = ball(glow("t_und", (1, .34, .0), .0), None, (.45, 1.75, -.02), (.5, .4, .045))

    def anim(t, lt, u):
        oc.set(t, .06)
        k = math.sin(PI * seg(u, .35, 1.0))
        pat = abs(math.sin(5 * t)) * (1 - seg(u, .35, .45))
        bu(T, t, lt, b, -.22, 2.05, .35, look=(.5, -.8), wide=.75, brow=-.3, tilt=.12, nod=.20, arms=(.9, .7 + .3 * pat), blink=lt - 1.)
        l.data.energy = 26 * k
        H.power(g.data.materials[0], .28 * k)
        g.scale = (.5 * k + .001, .4 * k + .001, .045)
        dolly(u, (.55, -1.15, 1.15), (.15, -1.0, .95), (.05, 2.0, .78), (.08, 2.0, .72), 21, (.04, -.04))
        return {}
    return anim


def s_maybe(S, T):
    """Perhaps: Ziad and Burghi side by side from behind on the shore, the Moon small and bright over the sea lays its path of light to their feet."""
    oc = shore()
    z = H.ziad((-.45, 3.2, 0), PI + .1)
    b = H.burghi()
    m = H.Moon(1.1)
    K.light("AREA", (0, 26, 6), 1500, (1, .80, .46), 3., (0, 6, 0)).visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .07)
        zi(T, t, z, RL, RR, 1, yaw=-.35 * ease(seg(u, .35, .6)), pitch=-.05, blink=9)
        bu(T, t, lt, b, .38, 3.25, PI - .1, z=.0, look=(0, .3), wide=.8, tilt=.06 * math.sin(1.5 * t), nod=-.06, arms=(1.0, 1.0), blink=9)
        m.set(t, (.2, 24, lerp(4.6, 5.6, u)), (0, -.4), 1, lt - 1.2, 0, .9, smile=1)
        dolly(u, (.25, -1.2, 1.15), (-.10, -.7, 1.35), (.0, 6, 1.5), (.0, 6, 1.75), 21, (.03, -.03))
        return {}
    return anim


def s_soup(S, T):
    """A plate of soup beside the hole: in the cafe with the broken roof: dawn beams fall through; Burghi puts a steaming plate, a spoon, a folded napkin at the rim of the honey hole, moves the spoon by a millimetre."""
    c = U.Cafe("stage", .75)
    H.hole((.45, 1.9, 0), 1.0, .9)
    b = H.burghi()
    OK.plate(None, (-.22, 1.35, .02), 1.1)
    cyl(K.pbr("t_sup", (.62, .20, .020), .1, coat=1., bump=.3, bscale=6, col2=(.80, .36, .05), cscale=2), None, (-.22, 1.35, .055), .165, .012)
    ball(K.pbr("t_mbl", (.26, .095, .030), .7, bump=1.4, bscale=14, col2=(.13, .045, .018), cscale=4, coat=.4), None, (-.20, 1.34, .075), .05)
    sp = P.spoon((.10, 1.35, .03), (0, 0, 0), None, .5)
    ST = W.Dots(50, (.92, .78, .54), .25, "stm")
    q = np.random.default_rng(7).random((50, 3))
    l = K.light("SPOT", (1.2, 3.4, 5.0), 420, (1, .74, .36), .1, (-.1, 1.6, 0), None, 30)
    l.visible_glossy = False
    key((0, 1.9, .6), .9)

    def anim(t, lt, u):
        c.set(t)
        a = (q[:, 0] + .4 * t) % 1
        ST.set(np.stack([-.22 + .2 * (q[:, 1] - .5) + .05 * np.sin(5 * a + 3 * t), 1.35 + .1 * (q[:, 2] - .5), .08 + .6 * a], -1), .012 * a * (1 - a) * 4)
        k = ease(seg(u, .45, .6))
        sp.location = (.10 - .03 * k, 1.35, .03)
        sp.rotation_euler = (PI / 2, 0, .12 * (1 - k))
        bu(T, t, lt, b, -.62, 1.95, .55, look=(.5, -1), wide=.9, brow=.5, tilt=.12, nod=.24, arms=(.9, .55 + .25 * k), blink=lt - 1.)
        dolly(u, (.35, -1.0, 1.35), (.05, -.75, .95), (-.12, 1.75, .55), (-.15, 1.7, .48), 21, (-.05, .05))
        return {}
    return anim


def s_you(S, T):
    """And you, if you knocked: Ziad near, straight to us: he knocks on the picture glass: three small rings of light; leans in, waits for an answer with a hand at his ear."""
    c = U.Cafe("window", .85)
    z = H.ziad((0, 1.9, 0), 0)
    g = glow("t_rgk", (1, .66, .20), 1.4)
    R = [ring(g, None, (0, 0, -5), .1, .006, (PI / 2, 0, 0)) for _ in range(3)]
    key((0, 1.9, 1.3), 1.1)

    def anim(t, lt, u):
        c.set(t)
        N = [.10, .17, .24]
        kn = sum(math.exp(-((u - a) / .022) ** 2) for a in N)
        h = ease(seg(u, .62, .75))
        zi(T, t, z, (lerp(.28, .30, h), lerp(-.44 - .16 * kn, -.10, h), lerp(1.38, 1.46, h), .3, .2), RR, 1, yaw=lerp(0, -.30, h), pitch=.02, tilt=.12 * h, brows=.7 + .3 * h, blink=lt - 1.4)
        for o, a in zip(R, N):
            v = (u - a) * 5
            o.location = (.28, 1.26, 1.40) if 0 < v < 1 else (0, 0, -5)
            o.scale = (.4 + 3.2 * max(0, min(1, v)),) * 3
        dolly(u, (.18, -.35, 1.42), (-.04, -.15, 1.44), (.03, 1.9, 1.40), (.02, 1.9, 1.42), 24, (-.03, .03))
        return {}
    return anim


def s_write(S, T):
    """Write us your question: Burghi with a giant pencil writes a big drawn question mark on a paper boat... on a sheet, folds nothing: holds it up; many sheets fly round him in the wind of the open roof."""
    c = U.Cafe("window", .85)
    b = H.burghi()
    SH = K.empty("sht", (0, 0, 0))
    box(U.CREAM(), SH, (0, 0, 0), (.50, .012, .64), bevel=.004)
    qm = [(.10, 0, .10), (.09, 0, .20), (0, 0, .245), (-.09, 0, .19), (-.09, 0, .10), (-.02, 0, .03), (0, 0, -.06)]
    K.tube("qmk", [(x, -.016, z) for x, _, z in qm], .022, U.TERRA(), SH)                                                      # the Arabic question mark: open to the right
    ball(U.TERRA(), SH, (0, -.016, -.16), (.030, .012, .030))
    pc = K.empty("pnc", (0, 0, 0))
    cyl(U.SAFF(), pc, (0, 0, .30), .035, .56, n=6)
    K.prim("cone", "pnc", mat("t_pwd", (.72, .50, .25), .8), pc, loc=(0, 0, -.03), rot=(PI, 0, 0), radius1=.035, radius2=.006, depth=.10, vertices=6)
    cyl(U.TERRA(), pc, (0, 0, .61), .036, .06)
    q = random.Random(3)
    FL = [(box(U.CREAM(), None, (0, 0, 0), (.24, .006, .32), bevel=0), q.random(), q.uniform(.7, 1.5), q.uniform(0, 6)) for _ in range(12)]
    key((0, 2, 1), 1.1)

    def anim(t, lt, u):
        c.set(t)
        w = math.sin(9 * t) * (1 - seg(u, .5, .55))
        for o, p, r, a in FL:
            v = (p + .30 * t) % 1
            g = a + 3 * v
            o.location = (1.5 * r * math.cos(g), 2.7 + .7 * math.sin(g), .2 + 2.4 * v)
            o.rotation_euler = (3 * t * r, 2 * t + a, a)
        bu(T, t, lt, b, -.22, 2.1, .15, look=(.3, -.2 + .4 * seg(u, .5, .6)), wide=.9, brow=.7, tilt=.06 * w, arms=(1.3 + .12 * w, 1.75), blink=lt - .9)
        SH.location, SH.rotation_euler = (.36, 1.62, 1.12 + .02 * math.sin(3 * t)), (-.08, .05 * math.sin(2 * t), .08)
        pc.location, pc.rotation_euler = (lerp(.30, -.42, seg(u, .5, .62)) + .05 * w, 1.52, 1.10 + .06 * w), (-.35, .55, 0)
        dolly(u, (-.35, -1.0, 1.25), (.15, -.80, 1.18), (.05, 2.0, 1.08), (.08, 2.0, 1.10), 22, (-.05, .05))
        return {}
    return anim


def bolt(par, a, b, seed, r=.03, m=None, n=11, amp=.4):
    q = random.Random(seed)
    a, b = np.array(a, float), np.array(b, float)
    P_ = [a + (b - a) * i / (n - 1) + (np.array((q.uniform(-1, 1), .2 * q.uniform(-1, 1), .25 * q.uniform(-1, 1))) * amp if 0 < i < n - 1 else 0) for i in range(n)]
    P0 = P_
    P_ = [P0[0]] + [q_ for i in range(1, n - 1) for q_ in (P0[i] * .93 + P0[i - 1] * .07, P0[i], P0[i] * .93 + P0[i + 1] * .07)] + [P0[-1]]                  # sharp corners
    o = [K.tube("blt", [tuple(p) for p in P_], r, m, par, [1.4, 1, .6])]
    for j in (3, 6):
        c = P0[j]
        d = c + np.array((q.choice((-1, 1)) * q.uniform(.6, 1.2), 0, -q.uniform(.5, 1.1)))
        k = [c + (d - c) * i / 5 + np.array((q.uniform(-1, 1), 0, q.uniform(-1, 1))) * .12 for i in range(6)]
        o.append(K.tube("blt", [tuple(p) for p in k], r * .55, m, par, [1, .3]))
    return o


def lake(k=1.):
    """A wide lake at night with stilt houses under a towering cloud (Catatumbo): teal night, honey lamps."""
    P.air("har31", .55 * k)
    oc = U.Ocean(None, (-50, 50), (1.0, 90), (190, 170), -.05, 0, pw=1.8)
    q = random.Random(8)
    for i, (x, y) in enumerate(((-3.4, 9), (-1.7, 11.5), (2.7, 9.5), (4.6, 13), (-5.8, 14))):
        e = K.empty("stl", (x, y, 0))
        for a in (-.45, .45):
            for b in (-.35, .35):
                K.tube("stl", [(a, b, -.6), (a * .95, b * .95, .75)], .035, O.WOOD(1), e)
        box(O.WOOD(i % 3), e, (0, 0, .80), (1.25, 1.0, .07))
        box(O.WOOD((i + 1) % 3), e, (0, .05, 1.18), (.95, .7, .70))
        box(glow("t_win", (1, .50, .12), 1.1), e, (.12, -.31, 1.20), (.24, .02, .26), bevel=0)
        for s in (-1, 1):
            box((U.TERRA(), U.SAFF())[i % 2], e, (s * .32, .05, 1.68), (.78, .95, .05), (0, s * .55, 0))
    cm = mat("t_cld2", (.095, .110, .090), .95)
    CL = []
    for i in range(46):
        a = q.uniform(-9, 9)
        r = q.uniform(1.0, 2.3)
        CL.append(ball(cm, None, (a, 27 + q.uniform(-2, 2), 9.4 + q.uniform(-.8, 5.5) * (1 - abs(a) / 12)), (r * 1.3, r, r)))
    return oc


def s_next(S, T):
    """Next film: a lightning that returns to the same place: the lake at night; first bolt: everything bright for a moment; Ziad and Burghi in a small boat turn round."""
    oc = lake()
    m = glow("t_blt", (1, .82, .40), 0)
    B = [bolt(None, (.8 + .3 * i, 24, 9.0), (.5 - .5 * i, 24, .1), 5 + i, .055, m, amp=.65) for i in range(3)]
    L = K.light("AREA", (.5, 19, 7), 0, (1, .84, .52), 4., (0, 4, .5))
    L2 = K.light("POINT", (.6, 25, 9.5), 0, (1, .80, .46), 1.5)
    L.visible_glossy = False
    E = K.empty("bot", (0, 0, 0))
    V_ = []
    for i in range(24):
        s = -1 + 2 * i / 23
        w = .36 * (1 - abs(s) ** 2.4)
        for y_, zz in ((-w, .30 + .12 * s * s), (-w * .7, .05 + .05 * s * s), (0, -.05 + .10 * s * s), (w * .7, .05 + .05 * s * s), (w, .30 + .12 * s * s)):
            V_.append((1.05 * s, y_, zz))
    o = K.mesh("bot", V_, [(5 * i + j, 5 * i + 5 + j, 5 * i + 6 + j, 5 * i + 1 + j) for i in range(23) for j in range(4)], O.WOOD(1), E)
    o.modifiers.new("s", "SOLIDIFY").thickness = .03
    z = H.ziad((0, 0, 0), .5)
    b = H.burghi()
    K.light("AREA", (-2.0, -.6, 2.2), 60, (1, .80, .50), 1., (0, 3, 1)).visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .05)
        N = [.30, .52, .74]
        f = 0
        for i, a in enumerate(N):
            on = a < u < a + .10
            v = (u - a) / .10
            k = (1 if (int(v * 7) % 2 == 0) else .35) * (1 - .6 * v) if on else 0
            f = max(f, k)
            for o_ in B[i]:
                o_.hide_render = not on
        H.power(m, 9 * f)
        L.data.energy, L2.data.energy = 2600 * f, 3800 * f
        s = .03 * math.sin(1.7 * t)
        E.location, E.rotation_euler = (0, 3.4, .05 + s), (.04 * math.sin(1.3 * t), .03 * math.sin(1.1 * t), .1)
        z.location = (-.38, 3.4, .06 + s)
        zi(T, t, z, (.44, -.30, 1.25, .1, .8), RR, 1, yaw=lerp(.1, .5, seg(u, .30, .38)), pitch=-.05, brows=1, blink=lt - .9)
        bu(T, t, lt, b, .48, 3.4, -.3, z=.10 + s, look=(.2, .6), wide=.8 + .6 * f, brow=1, arms=(1.4 + .8 * f, 1.4 + .8 * f), blink=lt - 1.1)
        dolly(u, (-.7, -1.9, 1.15), (.35, -1.6, 1.35), (.05, 6, 1.8), (.1, 6, 2.0), 20, (-.03, .04))
        return {}
    return anim


def s_night(S, T):
    """Night after night: high over the lake: day and night race past; at every night the same spot of the shore glares again; a calendar of bolts: five in a row in the same place."""
    oc = lake(.9)
    m = glow("t_blt", (1, .82, .40), 0)
    B = [bolt(None, (.6, 24, 9.0), (.4, 24, .1), 20 + i, .07, m, amp=.75) for i in range(5)]
    L = K.light("AREA", (.5, 19, 7), 0, (1, .84, .52), 4., (0, 6, .5))
    L2 = K.light("POINT", (.6, 25, 9.5), 0, (1, .80, .46), 1.5)
    L.visible_glossy = False
    S_ = K.light("SUN", (0, 0, 20), 0, (1, .80, .48), .1, (4, 30, 2))
    S_.visible_glossy = False
    mo = H.Moon(.9)

    def anim(t, lt, u):
        oc.set(1.8 * t, .05)
        c = u * 5
        i, v = min(4, int(c)), c % 1
        for j, g in enumerate(B):
            for o in g:
                o.hide_render = not (j == i and .35 < v < .80)
        f = (1 if int(v * 24) % 2 == 0 else .4) if .35 < v < .80 else 0
        H.power(m, 9 * f)
        L.data.energy, L2.data.energy = 2600 * f, 4200 * f
        day = max(0, math.cos(2 * PI * v))
        S_.data.energy = 2.4 * day
        S_.rotation_euler = (.9, .9 * math.sin(2 * PI * v), 0)
        a = 2 * PI * (v - .55)
        mo.set(t, (-9 * math.sin(a) - 1, 30, 1 + 14 * max(-.4, math.cos(a))), (.2, -.6), 1., 9, 0, .7, smile=1)
        dolly(u, (-1.4, -2.0, 3.4), (.9, -1.0, 2.6), (0, 14, 2.8), (.1, 14, 3.2), 21, (-.06, .05))
        return {}
    return anim


def s_sleep(S, T):
    """And when does it sleep? Burghi in the cafe, night cap on his helmet, blows a candle out: behind the window it flashes again: he lights... pulls the cap over his eyes."""
    c = U.Cafe("window", .55)
    b = H.burghi()
    cp = K.empty("cap", (0, 0, 0))
    K.prim("cone", "cap", U.SAFF(), cp, loc=(.0, 0, .20), radius1=.27, radius2=.03, depth=.42, vertices=40)
    ring(U.CREAM(), cp, (0, 0, 0), .27, .045)
    ball(U.CREAM(), cp, (.0, 0, .44), .06)
    P.table(.55, 1.65, .55, .34)
    cyl(U.CREAM(), None, (.55, 1.60, .66), .045, .22)
    fl = ball(glow("t_flm", (1, .58, .12), 4.), None, (.55, 1.60, .81), (.022, .022, .045))
    l = K.light("POINT", (.55, 1.52, .90), 14, (1, .66, .26), .05)
    l.visible_glossy = False
    F = K.light("AREA", (.6, 4.4, 2.2), 0, (1, .86, .58), 2.2, (0, 1.6, .9))
    F.visible_glossy = F.visible_camera = False
    F2 = K.light("AREA", (-2.2, -1.2, 2.6), 24, (1, .80, .50), 1., (0, 2, 1))
    F2.visible_glossy = False

    def anim(t, lt, u):
        c.set(t)
        out = u > .34
        fl.scale = (.022, .022, .045 * (1 + .2 * math.sin(17 * t)) * (1 - seg(u, .30, .34)) + .0001)
        l.data.energy = 14 * (1 - seg(u, .30, .34))
        f = 0
        for a in (.46, .66, .86):
            v = (u - a) / .07
            if 0 < v < 1:
                f = 1 if int(v * 6) % 2 == 0 else .3
        F.data.energy, F2.data.energy = 900 * f, 24 + 70 * f
        pull = ease(seg(u, .72, .84))
        bu(T, t, lt, b, -.25, 1.9, .3, look=(.6, -.2 + .5 * out), wide=.55 if not out else .7 + .5 * f, brow=-.7, tilt=.08, nod=.10 * math.exp(-((u - .30) / .05) ** 2), arms=(1.3 + .8 * pull, 1.3 + .8 * pull), blink=lt - .8)
        cp.location, cp.rotation_euler = (-.25, 1.86, 1.62 - .20 * pull), (.10, .22, 0)
        dolly(u, (.40, -1.15, 1.15), (.05, -1.0, 1.25), (.05, 1.9, 1.05), (.02, 1.9, 1.12), 22, (.04, -.05))
        return {}
    return anim


def s_empty(S, T):
    """The plate is empty: Burghi at the hole lifts the clean plate, turns it over, looks at us, at the hole; the honey light goes on and off once like a wink; from below a tiny satisfied hiccup shakes the spoon; black."""
    c = U.Cafe("stage", .7)
    ho, gm = H.hole((.45, 1.9, 0), 1.0, .9)
    b = H.burghi()
    pl = OK.plate(None, (0, 0, 0), 1.1)
    sp = P.spoon((.10, 1.30, .03), (PI / 2, 0, .1), None, .5)
    key((0, 1.9, .8), .9)
    e0, m0 = ho.data.energy, .30

    def anim(t, lt, u):
        c.set(t)
        k = ease(seg(u, .08, .30))
        tr = ease(seg(u, .34, .46))
        hc = math.exp(-((u - .80) / .025) ** 2)
        wk = 1 - .92 * math.exp(-((u - .70) / .03) ** 2)
        ho.data.energy = e0 * wk * (1 + 1.2 * hc)
        H.power(gm, m0 * wk * (1 + .8 * hc))
        pl.location, pl.rotation_euler = (lerp(-.22, .06, k), lerp(1.35, 1.55, k), lerp(.02, 1.02, k) + .02 * hc), (lerp(0, .9, k) + PI * tr, 0, 0)
        sp.location = (.10, 1.30, .03 + .12 * hc)
        sp.rotation_euler = (PI / 2, 0, .1 + .3 * hc)
        lk = seg(u, .50, .56)
        bu(T, t, lt, b, -.40, 1.95 + .03 * hc, .35, z=.05 * hc, look=(lerp(.5, .9, lk), lerp(-.1, -.8, lk)), wide=lerp(1., 1.4, k), brow=1, tilt=.06 * math.sin(3 * t), nod=.06 * lk, arms=(1.1, .8 + .75 * k), blink=lt - 1.)
        dolly(u, (.45, -1.15, 1.25), (.05, -1.45, 1.05), (.0, 1.9, .85), (.02, 1.9, .72), 21, (.05, -.04))
        return {}
    return anim
