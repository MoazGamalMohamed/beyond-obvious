"""FILM 37, scene 13: one click.

Lines: 0 B Zuzu has been singing since the morning... and nobody answers | 1 Z listen well... right after the song | 2 B I don't hear anything... wait! what is this click? | 3 Z she moved her wings. and that means: yes! | 4 B yes?! she said yes?! | 5 Z and if the click is a little late... he will not know her | 6 B seventeen years in the dark... to hear one click | 7 Z are you crying, Burghi? | 8 B this is oil! I told you, oil!"""
import math
import random

try:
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
    import band as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from band import Zeez, home, key, lawn
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "UConn"), (5, 5, "UConn")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_alone)), dict(t0=w(1) - .3, f=live(s_listen)), dict(t0=w(2) - .3, f=live(s_click)), dict(t0=w(3) - .3, f=live(s_wings)),
            dict(t0=w(4) - .3, f=live(s_yes)), dict(t0=w(5) - .3, f=live(s_late)), dict(t0=w(6) - .3, f=live(s_dark)), dict(t0=w(7) - .3, f=live(s_crying)),
            dict(t0=w(8) - .3, f=live(s_oil))]


def tops(k=1., seed=1, look="gol37", sun=True, town=True):
    """High above the street in the crowns at sunset: a sea of tree tops, thin twigs, a low sun, roofs far below."""
    P.air(look, k)
    r = random.Random(seed)
    B_ = [(r.uniform(-9, 9), r.uniform(9, 26), r.uniform(-1.6, .2), r.uniform(1.4, 2.3)) for _ in range(26)]
    B_ += [(-7.5 + 1.15 * i + r.uniform(-.4, .4), r.uniform(6.5, 12), r.uniform(-3.6, -2.0), r.uniform(1.5, 2.2)) for i in range(14)]
    R.leaves(B_, 13000, .30, seed, (.075, .16, .030), (.42, .34, .050))
    if sun:
        ball(glow("n_snn", (1, .50, .12), 1.15), None, (-3.4, 42, 5.4), (3.0,) * 3)
        K.light("SUN", (-3, 14, 4), 2.6, (1, .66, .30), .05, (0, 2, 1.0))
    if town:
        for i, (x, y) in enumerate(((-6.8, 13.5), (5.2, 15.0))):
            R.home((x, y, -3.9), 1.15, -.04 * x, i, .8)
    K.light("AREA", (1.6, -1.6, 2.6), 60 * k, (1, .84, .58), 1.8, (0, 2.2, 1.)).visible_glossy = False


def twig(P_, r=.055, seed=1, n=10, s=.24):
    """A twig with single leaves on both sides."""
    K.tube("twg", P_, r, R.bark(), None, [1.3] + [1] * (len(P_) - 2) + [.4])
    q = random.Random(seed)
    B_ = []
    for i in range(n):
        f = (i + .5) / n * (len(P_) - 1)
        a, b = Vector(P_[int(f)]), Vector(P_[min(len(P_) - 1, int(f) + 1)])
        p = a.lerp(b, f % 1)
        B_.append((p.x + q.uniform(-.1, .1), p.y + q.uniform(.02, .16), p.z + q.choice((-1, 1)) * q.uniform(.08, .20), .04))
    return R.leaves(B_, n * 2, s, seed, (.085, .20, .030), (.44, .40, .055), 0, .2)


TW = [(-3.6, 3.0, .70), (-1.8, 2.7, .92), (0, 2.6, .95), (1.4, 2.65, 1.05), (2.6, 2.8, 1.25)]


def s_alone(S, T):
    """Singing since the morning: Zuzu small and alone on the highest twig in front of an enormous sun, notes drift away over the trees; Burghi on a leaf stool holds a cup of sap for him, looks at the empty tree tops."""
    tops(1., 1)
    twig(TW, .06, 1, 12)
    q = Zeez("adult", .72)
    b = R.burghi()
    twig([(-3.4, 2.4, -.35), (-1.4, 2.2, -.12), (.2, 2.3, -.20)], .10, 3, 4)
    N = R.notes(14, 5)

    def anim(t, lt, u):
        q.pose(t, (.55, 2.55, 1.02), -.10, stand=1., wide=.5, sing=1. - .8 * seg(u, .7, .85), look=(.5, .4), brow=.3 * seg(u, .7, .85), arms=((.06, 0, .10), (-.06, 0, .10)), blink=lt - 2.2)
        N(t, (.55, 2.9, 1.5), 1. - seg(u, .65, .9), 1.4, 1.8, .22)
        bu(T, t, lt, b, -1.05, 2.05, .35 - .6 * ease(seg(u, .5, .7)), z=-.04, look=(.7 - 1.4 * ease(seg(u, .5, .7)), .4), wide=1.0, brow=.6, tilt=.07, arms=(1.0, 1.35), blink=lt - 1.4)
        dolly(u, (.60, -1.65, 1.15), (.05, -1.15, 1.35), (0, 2.6, 1.22), (-.05, 2.6, 1.22), 22, (.03, -.03))
        return {}
    return anim


def s_listen(S, T):
    """Listen: Ziad's hand at his ear, everything stands still: the leaves, the notes hang in the air; the camera creeps into the silence."""
    tops(.95, 2)
    L_ = twig(TW, .06, 5, 12)
    twig([(-3.4, 2.5, -.32), (-1.2, 2.25, -.10), (.4, 2.4, -.16)], .10, 6, 4)
    q = Zeez("adult", .62)
    z = R.ziad((-.72, 2.15, -.02), .20)
    N = R.notes(10, 7)

    def anim(t, lt, u):
        s = 1 - seg(u, .20, .35)
        T_ = min(t, t - lt + (T.w(2) - T.w(1)) * .32)                                  # the notes stop in the air
        N(T_, (.95, 2.8, 1.5), 1., 1.2, 1.5, .22)
        q.pose(t, (1.0, 2.6, 1.10), -.30, stand=1., wide=.9, sing=s, look=(-.4 + .8 * seg(u, .5, .6), .2), arms=((.06, 0, .10), (-.06, 0, .10)), blink=lt - 2.6)
        zi(T, t, z, (.26, -.18, 1.66, .2, .9), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .06, .28)), yaw=-.12, tilt=.12 * ease(seg(u, .1, .3)), brows=.5, blink=lt - 1.1)
        dolly(u, (.40, -1.20, 1.45), (.10, -.55, 1.50), (.0, 2.4, 1.32), (.0, 2.4, 1.42), 23, (.02, -.02))
        return {}
    return anim


def s_click(S, T):
    """What is this click? Burghi's headphones slip off one ear; far off among the leaves a tiny golden ring opens like a drop in water, once."""
    tops(.95, 3)
    twig([(-3.4, 2.6, -.15), (-1.0, 2.35, .0), (1.2, 2.5, -.05), (3.0, 2.8, .1)], .09, 8, 7)
    R.leaves([(1.9, 4.6, 1.3, .55), (1.3, 5.0, .75, .5), (2.5, 4.9, .8, .5)], 420, .28, 9, (.085, .20, .030), (.44, .40, .055))
    b = R.burghi()
    rg = [ring(glow("n_rgs", (1, .60, .16), 1.8), None, (0, 0, -9), 1, .035, (PI / 2, 0, 0)) for _ in range(3)]

    def anim(t, lt, u):
        c = T.w(2) + (T.w(3) - T.w(2)) * .52
        for i, o in enumerate(rg):
            f = seg(t, c + .16 * i, c + .9 + .16 * i)
            o.location = (1.75, 4.05, 1.32) if 0 < f < 1 else (0, 0, -9)
            o.scale = ((.05 + .75 * ease(f)) * 1.,) * 3 if f < 1 else (.0001,) * 3
        k = ease(seg(t, c, c + .25))
        bu(T, t, lt, b, -.45, 2.15, -.05 + .55 * k, z=.02 + .08 * math.sin(PI * seg(t, c, c + .3)), look=(-.4 + 1.3 * k, .1), wide=.7 + .8 * k, brow=-.2 + 1.1 * k, tilt=-.16 + .22 * k, arms=(.9 + .3 * k, 1.9 - .4 * k), blink=.08 if t < c - .5 and lt > .5 else 9)
        dolly(u, (-.25, -1.05, 1.15), (.15, -.70, 1.18), (.10, 2.6, 1.02), (.25, 2.6, 1.05), 23, (-.03, .03))
        return {}
    return anim


def s_wings(S, T):
    """She moved her wings: under a leaf like a pavilion sits she: honey-gold with a flower... a small leaf bow; the wings open and close once: flick; Ziad smiles; the light goes through the veins."""
    tops(1., 4)
    twig([(-1.6, 2.9, .72), (.0, 2.6, .80), (1.6, 2.6, .86), (3.0, 2.9, 1.1)], .06, 10, 9)
    q = Zeez("adult", .98, eye=(.62, .20, .012))
    bw = mat("n_bow2", (.86, .42, .035), .5, coat=.5)
    for s in (-1, 1):
        ball(bw, q.H, (.10 + s * .055, -.03, .155), (.058, .022, .040), (0, s * .4, 0))
    ball(bw, q.H, (.10, -.04, .155), (.022,) * 3)
    z = R.ziad((-1.15, 2.35, -.12), .55)
    twig([(-3.4, 2.7, -.40), (-1.2, 2.45, -.22), (0, 2.6, -.3)], .10, 11, 3)
    K.light("AREA", (.8, 3.9, 2.4), 60, (1, .72, .34), .8, (.6, 2.5, 1.1)).visible_glossy = False

    def anim(t, lt, u):
        f = sum(math.sin(PI * seg(t % 1.7, .0 + .0, .16)) for _ in (0,)) * (lt > .3)
        q.pose(t, (.62, 2.52, .87), -.20, stand=1., wide=.75, look=(-.5, .2), wing=.16 + .75 * f, tilt=.10, arms=((.05, 0, .10), (-.05, 0, .10)), blink=lt - 1.3)
        zi(T, t, z, (.55, -.22, 1.30, .4, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .25)), yaw=.38, tilt=.05, brows=.8, blink=lt - 1.7)
        dolly(u, (-.35, -.95, 1.25), (.25, -.75, 1.35), (-.05, 2.4, 1.22), (.12, 2.4, 1.25), 24, (-.04, .04))
        return {}
    return anim


def s_yes(S, T):
    """She said yes! Burghi throws tickets, jumps from twig to twig, hugs Zuzu, who has turned to stone with joy, eyes huge."""
    tops(1.05, 5)
    twig([(-3.4, 2.6, -.10), (-1.0, 2.35, .0), (1.2, 2.5, -.02), (3.0, 2.8, .15)], .09, 12, 7)
    b = R.burghi()
    q = Zeez("adult", .80)
    r = np.random.default_rng(5).random((46, 5))
    TK = [box(mat("n_tkt", (.92, .62, .16), .7) if i % 2 else mat("n_tk2", (.10, .34, .20), .7), None, (0, 0, -9), (.10, .004, .055), bevel=0) for i in range(46)]

    def anim(t, lt, u):
        for i, o in enumerate(TK):
            f = max(0, lt - .15 - .2 * r[i, 3])
            o.location = (-.55 + (r[i, 0] - .5) * 2.8 * min(1, f * 1.6), 2.0 + (r[i, 1] - .3) * 1.5, 1.0 + 2.1 * f * (.7 + .5 * r[i, 2]) - 1.05 * f * f) if f > 0 else (0, 0, -9)
            o.rotation_euler = (7 * t * r[i, 3], 5 * t * r[i, 4], 3 * t)
        j = abs(math.sin(6 * t))
        bu(T, t, lt, b, -.52, 2.15, .30 * math.sin(3 * t), z=.05 + .28 * j, look=(.4, .2), wide=1.45, brow=1., tilt=.12 * math.sin(6 * t), arms=(2.1, 2.1), blink=9)
        q.pose(t, (.68, 2.45, .06 + .02 * j), -.25, stand=1., wide=1.6, look=(0, .1), arms=((.10, 0, .30), (-.10, 0, .30)), blink=9, tilt=.03 * math.sin(20 * t), wing=.20 + .1 * math.sin(20 * t))
        dolly(u, (.35, -1.15, 1.0), (-.10, -1.0, 1.15), (.05, 2.4, 1.02), (.05, 2.4, 1.05), 22, (.06, -.06))
        return {}
    return anim


def s_late(S, T):
    """If the click is a little late: a line of brass lamps like a path from him to her: his song runs along it, there is one small window of light: the click must fall into it; one falls beside: the lamp goes out; the next: exactly."""
    tops(.62, 6, "nit37", sun=False, town=False)
    twig([(-3.2, 2.9, .55), (-1.5, 2.65, .72), (0, 2.6, .74), (1.6, 2.65, .74), (3.2, 2.9, .9)], .07, 14, 6)
    key(1., (0, 2.3, 1.))
    q, q2 = Zeez("adult", .72), Zeez("adult", .70, eye=(.62, .20, .012))
    bw = mat("n_bow2", (.86, .42, .035), .5, coat=.5)
    for s in (-1, 1):
        ball(bw, q2.H, (.10 + s * .055, -.03, .155), (.058, .022, .040), (0, s * .4, 0))
    z = R.ziad((.0, 3.05, -.10), 0)
    n = 13
    LM = [(glow("n_lm%d" % i, (1, .62, .20), .1), i) for i in range(n)]
    for m, i in LM:
        ball(m, None, (-.84 + .14 * i, 2.35, .92 - .18 * math.sin(PI * i / 12)), (.045,) * 3)
    wn = K.empty("wnd", (-.84 + .14 * 9, 2.33, .92 - .18 * math.sin(PI * 9 / 12)))
    ring(glow("n_wnd", (.40, 1, .30), 1.2), wn, (0, 0, 0), .095, .012, (PI / 2, 0, 0))
    bl = ball(glow("n_clk", (1, .86, .56), 2.6), None, (0, 0, -9), (.055,) * 3)

    def anim(t, lt, u):
        c = [seg(u, .08, .50), seg(u, .52, .94)]
        i_ = 0 if u < .51 else 1
        p = c[i_]
        for m, i in LM:
            OK.ES(m, .08 + 3.0 * math.exp(-((i - 14 * min(1, p / .62)) / 1.3) ** 2) * (p < .7))
        tc = .86 if i_ == 0 else .64                                              # the first click comes late, the second in time
        g = seg(p, tc, tc + .12)
        x = 12 if i_ == 0 else 9
        bl.location = (-.84 + .14 * x, 2.30, .92 - .18 * math.sin(PI * x / 12) + .25 * (1 - g)) if g > 0 else (0, 0, -9)
        ok = i_ == 1 and p > .76
        wn.scale = (1 + .5 * ok * abs(math.sin(9 * t)),) * 3
        q.pose(t, (-1.45, 2.50, .78), .35, stand=1., wide=.7 + .7 * ok, sing=1. * (p < .55), look=(.7, 0), brow=.7 * (i_ == 0 and p > .85), arms=((.08, 0, .10 + .30 * ok), (-.08, 0, .10 + .30 * ok)), blink=lt - 2.)
        q2.pose(t, (1.45, 2.50, .80), -.35, stand=1., wide=.8, look=(-.7, 0), wing=.14 + .7 * math.sin(PI * seg(p, tc - .06, tc + .06)), blink=lt - 1.4)
        zi(T, t, z, (.52, -.42, 1.12 + .03 * math.sin(3 * t), .3, .1), (-.46, -.42, 1.12, .3, .1), ease(seg(u, .05, .2)), yaw=.22 * math.sin(1.2 * t), brows=.4, blink=lt - 1.8)
        dolly(u, (-.40, -1.20, 1.30), (.25, -1.05, 1.30), (0, 2.6, 1.12), (.05, 2.6, 1.12), 22, (-.04, .04))
        return {}
    return anim


def s_dark(S, T):
    """Seventeen years in the dark, to hear one click: the picture sinks: from the twig in the sun down past the trunk into the earth, where a small one lies with his finger... claw on a root, counting; there, one tiny lamp."""
    P.air("gol37", 1.)
    R.lawn("gol37", 1., (), 81, 16000, x=(-6, 6), y=(2.9, 9), mud=False)
    R.home((-4.6, 9.4, 0), 1.0, .2, 0, .8)
    R.home((4.8, 9.6, 0), 1.0, -.2, 1, .8)
    R.oak((.1, 4.2, 0), 5.2, .42, 33, 1.1, 2600, (.085, .18, .030), (.44, .38, .05))
    # the cut through the soil: a wall of earth from z = 0 down
    n, m = 150, 70
    x, z = np.meshgrid(np.linspace(-6, 6, n), np.linspace(-4.6, .02, m))
    y = 2.9 + .10 * CO.noise(x * 3 + 9, z * 3 + 9, 5) + .05 * CO.noise(x * 9 + 3, z * 9 + 5, 6)
    K.mesh("cut", np.stack([x, y, z], -1).reshape(-1, 3), OK.grid(n, m), mat("n_ct", (.12, .058, .024), .95, bump=1., bscale=10, col2=(.21, .11, .046), cscale=3))
    for i, P_ in enumerate(([(-.2, 2.85, .0), (-.9, 2.78, -.9), (-2.2, 2.8, -1.5)], [(.2, 2.85, .0), (.45, 2.75, -1.1), (.32, 2.70, -2.2), (.62, 2.72, -3.1)], [(.4, 2.85, .0), (1.4, 2.78, -.8), (2.9, 2.8, -1.2)])):
        R.root(P_, .10, 40 + i)
    ce = ball(mat("n_cel", (.055, .026, .010), .95, bump=.8, bscale=8), None, (0, 3.02, -2.55), (.72, .42, .55))
    o = Zeez("nymph", .78)
    lp = K.light("POINT", (-.25, 2.35, -2.25), 11, (1, .66, .30), .08)
    K.light("AREA", (0, .4, -2.0), 26, (1, .80, .54), 1.0, (0, 2.8, -2.5)).visible_glossy = False
    b = R.burghi()

    def anim(t, lt, u):
        o.pose(t, (-.05, 2.52, -2.93), .10, stand=.9, wide=.45, look=(.3, .5), arms=((.10, 0, .10 + .04 * max(0, math.sin(4 * t))), (-.06, 0, .06)), blink=lt - 3.0, tilt=.06)
        lp.data.energy = 11 * (.85 + .15 * math.sin(2 * t))
        bu(T, t, lt, b, -.95, 2.35, .35, z=.0, look=(.3, -.7), wide=.9, brow=.7, nod=.18, tilt=.06, arms=(.8, .8), blink=lt - 1.0)
        k = ease(seg(u, .18, .72))
        cam((lerp(.35, .02, k), lerp(-1.35, -.55, k), lerp(1.05, -2.35, k)), (lerp(-.15, 0, k), 2.7, lerp(.95, -2.52, k)), lerp(22, 25, k), roll=lerp(.03, -.03, u))
        return {}
    return anim


def s_crying(S, T):
    """Are you crying, Burghi? Ziad bends to him with a big checked handkerchief; Burghi has turned away, his shoulders shake, a drop on the bow tie."""
    tops(1., 8)
    twig([(-3.4, 2.7, -.20), (-1.0, 2.45, -.04), (1.2, 2.5, -.06), (3.0, 2.8, .10)], .11, 16, 6)
    b = R.burghi()
    z = R.ziad((-.70, 2.35, .0), .55)
    hk = [box(mat("n_hk%d" % ((i + j) % 2), ((.88, .78, .54), (.080, .26, .14))[(i + j) % 2], .9), None, (0, 0, 0), (.075, .008, .075), bevel=0) for i in range(5) for j in range(5)]
    H_ = K.empty("hnk", (0, 0, 0))
    for n_, o in enumerate(hk):
        o.parent = H_
        o.location = ((n_ // 5 - 2) * .075, .015 * math.sin(n_), (n_ % 5 - 2) * .075)
    dr = [ball(mat("n_oil", (.95, .52, .08), .08, coat=1., emit=(1, .5, .08), es=.15), None, (0, 0, -9), (.026, .026, .036)) for _ in range(3)]

    def anim(t, lt, u):
        s = math.sin(13 * t) * .5
        bu(T, t, lt, b, .68, 2.20, -.75 + .55 * seg(u, .6, .8), z=.02 + .012 * s, look=(-.6 + .3 * seg(u, .6, .8), -.3), wide=.6, brow=.9, nod=.14, tilt=.10, arms=(1.0, 1.0), blink=lt - .9)
        for i, o in enumerate(dr):
            f = (.6 * t + i / 3) % 1
            o.location = (.50 + .03 * i, 1.78, 1.05 - .95 * f * f)
        k = ease(seg(u, .10, .35))
        zi(T, t, z, (.56, -.24, 1.10 + .10 * k, .5, .1), (-.38, -.22, 1.05, .9, 0), k, yaw=.40, pitch=.14, lean=.08, tilt=.08, brows=.3, blink=lt - 1.3)
        H_.location, H_.rotation_euler = (.02, 1.72, .98 + .10 * k + .01 * math.sin(3 * t)), (.1, .08 * math.sin(3 * t), .3)
        dolly(u, (.45, -.85, 1.15), (.05, -.55, 1.20), (.05, 2.3, 1.12), (.08, 2.3, 1.12), 24, (.04, -.04))
        return {}
    return anim


def s_oil(S, T):
    """It's oil! He holds up an oil can, squeezes: a big drop hangs from his eye; the can is empty and dusty; behind him Zuzu and she sit wing to wing before the sun."""
    tops(1.05, 9)
    twig([(-3.4, 3.1, .62), (-1.0, 2.95, .72), (.8, 2.9, .74), (3.0, 3.1, .95)], .07, 17, 8)
    twig([(-3.4, 2.4, -.20), (-1.0, 2.2, -.05), (1.2, 2.3, -.08), (3.0, 2.6, .10)], .10, 18, 3)
    q, q2 = Zeez("adult", .62), Zeez("adult", .60, eye=(.62, .20, .012))
    bw = mat("n_bow2", (.86, .42, .035), .5, coat=.5)
    for s in (-1, 1):
        ball(bw, q2.H, (.10 + s * .055, -.03, .155), (.058, .022, .040), (0, s * .4, 0))
    b = R.burghi()
    cn = K.empty("can", (0, 0, 0))
    V.lathe("can", [(0, 0), (.10, 0), (.105, .02), (.095, .10), (.03, .17), (.014, .30), (.008, .36)], mat("n_can", (.080, .26, .14), .4, coat=.7), cn, n=40)
    ring(R.GOLD(), cn, (0, 0, .10), .096, .008)
    dr = ball(mat("n_oil", (.95, .52, .08), .08, coat=1., emit=(1, .5, .08), es=.15), None, (0, 0, -9), (.03, .03, .045))

    def anim(t, lt, u):
        j = math.sin(14 * t)
        bu(T, t, lt, b, -.55, 2.0, .10, z=.02, look=(.3 - .6 * seg(u, .5, .6), .0), wide=1.2, brow=-.6 + 1.2 * seg(u, .6, .7), tilt=.05 * j * (1 - seg(u, .6, .7)), arms=(1.1, 1.75 + .08 * j), blink=.08 if .70 < u < .76 else 9)
        cn.location, cn.rotation_euler = (.02, 1.60, .92 + .02 * j), (.3, .5 + .08 * j, 0)
        f = seg(u, .30, .62)
        dr.location = (-.38, 1.56, 1.08 - .10 * f) if f < 1 else (-.38, 1.56, .98 - 1.2 * seg(u, .62, .72) ** 2)
        dr.scale = (.030 * (.4 + .6 * f), .030 * (.4 + .6 * f), .045 * (.4 + .6 * f))
        q.pose(t, (.62, 2.80, .82), .18, stand=1., wide=.7, look=(.7, 0), tilt=.12, arms=((.12, 0, .12), (-.04, 0, .08)), blink=lt - 1.2)
        q2.pose(t, (1.18, 2.80, .84), -.18, stand=1., wide=.7, look=(-.7, 0), tilt=-.12, arms=((.04, 0, .08), (-.12, 0, .12)), blink=lt - 1.6)
        dolly(u, (.0, -.75, 1.10), (.20, -1.15, 1.18), (-.10, 2.3, 1.10), (.05, 2.4, 1.10), 23, (-.03, .03))
        return {}
    return anim
