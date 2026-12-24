"""FILM 43, scene 3: a hand on nothing.

Lines: 0 B a cold line in the rock! and what is in it? | 1 Z your upper finger is on sand... about five hundred million years old! | 2 B and my lower finger? it is trembling! | 3 Z on rock that is a billion... and seven hundred million years old! | 4 B and what is between the two fingers? | 5 Z nothing! a billion and two hundred million years... under your palm! | 6 B my palm is bigger than the age of the dinosaurs! | 7 Z from the first dinosaur to today... five times over! | 8 B and not one single page?! and who saw this before us?"""
import math
import random

try:
    import aqua as AQ
    import bpy
    import bronze as Z
    import cola as CO
    import frost
    import godwit as P
    import grove as GR
    import kit as K
    import lost as O
    import marac as L
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import plug as Q
    import punch as R
    import taiga as A
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import cam, live
    from milpa import glow
    import strata as S0
    from strata import ROCK, SCHIST, Bill, Book, Cliff, Eyes, Heat, Ice, Paper, River, crumbs, dirham, hb, keylight, strata
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Live Science"), (3, 3, "Live Science"), (5, 5, "Live Science")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_cold)), dict(t0=w(1) - .3, f=live(s_upper)), dict(t0=w(2) - .3, f=live(s_lower)), dict(t0=w(3) - .3, f=live(s_forge)),
            dict(t0=w(4) - .3, f=live(s_between)), dict(t0=w(5) - .3, f=live(s_nothing)), dict(t0=w(6) - .3, f=live(s_palm)), dict(t0=w(7) - .3, f=live(s_five)),
            dict(t0=w(8) - .3, f=live(s_empty))]


def _contact(s=1., y=3.2, w=9., z0=1.2, glowline=True, mats=(1, 2, 5, 1, 7, 2), top=14, par=None, amp=1.):
    """The line itself: glittering dark rock below z0, bands of sand above it. s = how much it is enlarged."""
    n, k = 120, 44
    ln = lambda x: z0 + amp * s * (.05 * np.sin(1.1 * x / s) + .03 * np.sin(3.1 * x / s + 1))      # noqa: E731
    a, c = np.meshgrid(np.linspace(-w, w, n), np.linspace(0, 1, k))
    zz = ln(a) * c - 6 * (1 - c) * (s > 1.5)
    yy = y - .10 * s * (1 - c) + s * (.10 * np.sin(1.7 * a / s + 6 * c) * np.sin(5 * c + a / s) + .04 * np.sin(6 * a / s + 9 * c))
    K.mesh("blk", np.stack([a, yy, zz], -1).reshape(-1, 3), OK.grid(n, k), SCHIST(0), par)
    for i in range(top):
        h = .30 * s
        v = [np.stack([a[0], y - .08 + q + .03 * s * np.sin(3 * a[0] / s + i), ln(a[0]) + h * i + g * h], -1) for q, g in ((.7, .05), (.03, .05), (0, .13), (0, .90), (.03, .98), (.7, .98))]
        K.mesh("tap", np.concatenate(v), OK.grid(n, 6), ROCK(mats[i % len(mats)]), par)
    L = None
    if glowline:
        L = K.tube("lin", [(x, y - .09, float(ln(x)) + .004) for x in np.linspace(-w, w, 80)], .012 * s, glow("s_lin", (1, .50, .11), 3.), par)
    return L, ln


class Claw:
    """Burghi's hand, enlarged: a ball of ivory enamel, an orange cuff, two jaws of teal plates with brass hinges and rubber pads. put(loc, rot, op): op opens the two fingers."""

    def __init__(self, s=1., par=None):
        self.E = E = K.empty("clw", (0, 0, 0), par)
        E.scale = (s,) * 3
        cr, og = K.pbr("s_enm", (.72, .66, .50), .25, coat=1., bump=.06), K.pbr("s_ora", (.70, .17, .045), .35, coat=.7)
        ball(cr, E, (0, 0, 0), (.30, .26, .30))
        cyl(og, E, (.36, 0, 0), .20, .20, (0, PI / 2, 0))
        K.tube("clw", [(.42, 0, 0), (.9, .05, .02), (1.6, .25, -.05), (2.6, .7, -.25)], .13, K.pbr("s_tub", (.030, .060, .052), .5, metal=.4), E)
        ring(O.BRASS(), E, (0, -.10, 0), .245, .018, (PI / 2, 0, 0))
        self.F = []
        for q in (1, -1):
            f = K.empty("clf", (-.18, -.05, q * .10), E)
            tl = K.pbr("s_tea", (.020, .235, .200), .28, coat=1.)                                     # two flat plates with brass hinges: a robot's hand
            for (x0, x1, zz, ry, w) in ((.02, -.27, .035, -.22, .115), (-.27, -.53, .055, .20, .095)):
                hb(tl, f, ((x0 + x1) / 2, 0, q * zz), (abs(x1 - x0) / 2 + .01, w, .050), (0, q * ry, 0), bevel=.022)
            for x, zz in ((.0, .0), (-.265, .070)):
                cyl(O.BRASS(), f, (x, 0, q * zz), .058, .27, (PI / 2, 0, 0))
            hb(mat("s_rub", (.60, .53, .36), .9, bump=.6, bscale=40), f, (-.50, 0, -q * .004), (.075, .080, .022), bevel=.012)
            for i in range(3):
                hb(IRON(), f, (-.10 - .06 * i, 0, q * .096), (.010, .085, .006), bevel=.002)
            self.F.append((q, f))

    def put(self, loc, rot=(0, 0, 0), op=0., tr=0.):
        self.E.location, self.E.rotation_euler = loc, rot
        for q, f in self.F:
            f.rotation_euler.y = q * (.10 + op) + tr * (q < 0)


def s_cold(S, T):
    """Nose to the rock: Burghi puts one claw on the line and jumps back, his breath makes a small cloud; then he looks into the crack with his lamp."""
    P.air("lib43", 1.15)
    S0.flags((16, 9), 1.0, col=((.075, .060, .048), (.11, .085, .055)))
    _contact(1., 3.4)
    b, z = S0.burghi(), S0.ziad()
    PF = [ball(frost.PUFF(.22), None, (0, 0, -9), .1) for _ in range(5)]
    L_ = K.light("AREA", (0, 3.0, 1.22), 30, (1, .62, .24), .5, (0, 1.5, 1.2))
    L_.visible_glossy = False
    keylight(1.15, (0, 2.8, 1.1))

    def anim(t, lt, u):
        j = max(0, 1 - 6 * abs(u - .36))
        bk = seg(u, .33, .40) * (1 - ease(seg(u, .52, .72)))
        z.location = (-1.15, 2.75, 0)
        zi(T, t, z, (.20, -.34, 1.12, .2, .4), (-.24, -.26, 1.0, -.1, .1), 1, yaw=.65, brows=.5, blink=lt - .8)
        for i, o in enumerate(PF):
            g = seg(u, .42 + .03 * i, .80 + .03 * i)
            o.location = (.25 - .35 * g + .05 * i, 2.35 - .2 * g, 1.10 + .20 * g + .03 * i)
            o.scale = ((.03 + .12 * g) * math.sin(PI * g) ** .5 + .0001 if 0 < g < 1 else .0001,) * 3
        q = ease(seg(u, .70, .82))
        bu(T, t, lt, b, .55, lerp(2.72, 2.35, bk) + .1 * q, lerp(1.15, .45, bk) + .5 * q, z=.12 * j, look=(.5 * (1 - bk), .1), wide=.7 + .6 * bk, brow=.2 + .9 * bk, tilt=.15 * bk, arms=(1.75, 1.65 + .5 * bk + .15 * math.sin(25 * t) * bk), blink=lt - 1.)
        dolly(u, (1.35, -.75, 1.45), (.15, -.95, 1.25), (.25, 3.2, 1.10), (.10, 3.2, 1.10), 26, (-.05, .04))
        return {}
    return anim


def s_upper(S, T):
    """The hand, as high as a house: its upper finger lies on golden sandstone; grain by grain the stone comes alive under it: ripples of a beach, and a small sea with foam runs over the band."""
    P.air("riv43", 1.)
    s = 2.6
    _contact(s, 4.2, 14, .75)
    c = Claw(1.7)
    WV = K.mesh("bch", np.zeros((90 * 12, 3)), OK.grid(90, 12), K.pbr("s_wvv", (.045, .24, .155), .05, coat=1., bump=.2, col2=(.10, .32, .20)), None)
    FO = [ball(mat("s_foa", (.72, .74, .56), .9, bump=1., bscale=16), None, (0, 0, -9), .05) for _ in range(40)]
    z = S0.ziad()
    keylight(1.7, (0, 3.2, 1.2))
    cr = crumbs(110, 4, ((-2.5, 2.), (2.6, 3.8), (.7, 2.6)), (.008, .022))
    a, k_ = np.meshgrid(np.linspace(-5, 5, 90), np.linspace(0, 1, 12))

    def anim(t, lt, u):
        cr(t, (.05, -.05, -.10))
        on = ease(seg(u, .25, .55))
        run = .5 + .5 * math.sin(2.2 * lt)
        d = on * (.30 + .75 * run)
        A.put(WV, np.stack([a, 4.05 - d * k_ + .06 * np.sin(4 * a + 3 * t) * k_, 1.60 + .10 * np.sin(PI * k_) * on - .10 * k_ * on - 9 * (on <= 0)], -1).reshape(-1, 3))
        for i, o in enumerate(FO):
            x = -4.9 + 9.8 * i / 39
            o.location = (x, 4.03 - d + .06 * math.sin(4 * x + 3 * t), 1.52 if on > .02 else -9)
            o.scale = (.13, .06, .035)
        c.put((.95, 3.05, 1.18 + .02 * math.sin(2 * t)), (0, .06, .10), .16 + .05 * math.sin(3 * t) * 0)
        z.location = (-1.55, 2.85, -.15)
        zi(T, t, z, (.55, -.28, 1.42, .5, .3), (-.24, -.26, 1.0, -.1, .1), 1, yaw=.55, pitch=-.05, brows=.7, blink=lt - .8)
        dolly(u, (-.5, -1.15, .85), (.15, -.65, 1.45), (-.1, 3.4, 1.10), (-.25, 3.6, 1.45), 24, (.05, -.03))
        return {}
    return anim


def s_lower(S, T):
    """Down the hand to the lower finger: it shakes so hard that sparks of mica fall out of the black rock; Burghi holds his own arm with the other claw."""
    P.air("lib43", 1.2)
    S0.flags((16, 9), 1.0, col=((.075, .060, .048), (.11, .085, .055)))
    _contact(1., 3.4)
    b = S0.burghi()
    MI = [(hb(K.pbr("s_mic", (.80, .60, .24), .15, metal=.9, emit=(1, .62, .2), es=.4), None, (0, 0, -9), (.012, .002, .012), bevel=0), random.Random(i).random(), random.Random(i + 7).uniform(-1, 1), random.Random(i + 31).uniform(-1, 1)) for i in range(46)]
    c = Claw(.42)
    keylight(1.2, (0, 2.8, 1.0))

    def anim(t, lt, u):
        sh = .014 * math.sin(41 * t) * (.6 + .4 * math.sin(3 * t))
        for o, f, x, y in MI:
            g = (f + .8 * lt) % 1
            o.location = (-.52 + .22 * x * (1 + g), 2.92 + .10 * y - .15 * g, 1.02 - .95 * g * g)
            o.rotation_euler = (9 * t + 5 * f, 7 * t, 0)
        c.put((-.22, 2.92, 1.14 + sh), (0, -.12 + 2 * sh, .25), .25, 9 * sh)
        bu(T, t, lt, b, .62, 2.45, .75, look=(-.75 + 6 * sh, -.2), wide=1.35, brow=1.2, tilt=.08 + 4 * sh, arms=(1.55 + 8 * sh, 1.9), blink=lt - 1.)
        dolly(u, (-1.05, -.15, 1.05), (-.45, .15, 1.25), (0, 2.9, 1.10), (.10, 2.9, 1.10), 28, (.06, -.05))
        return {}
    return anim


def s_forge(S, T):
    """Under the finger the black rock glows red once more: the hall where it was made, deep inside the Earth; folds of stone as soft as dough turn round each other, crystals grow like candles; Ziad's silhouette with a lamp."""
    P.air("hot43", 1.3, (0, 4, 1))
    r = random.Random(4)
    HOT = K.pbr("s_hot", (.52, .105, .018), .5, bump=.8, bscale=4, col2=(.70, .24, .035), cscale=1.6, emit=(1, .27, .035), es=.42)
    FO = []
    for i in range(13):                                                                   # folds
        o = K.tube("fld", [(0, 0, 0)] * 26, .23, HOT if i % 3 == 1 else SCHIST(i), None, [1 + .25 * math.sin(1.3 * j + i) for j in range(26)])
        FO.append((o, i))
    CR = []
    for i in range(26):
        x, y = r.uniform(-2.9, 2.9), r.uniform(2.5, 5.4)
        E = K.empty("cry", (x, y, 0))
        E.rotation_euler = (r.uniform(-.4, .4), r.uniform(-.5, .5), 0)
        m = K.pbr("s_cry%d" % (i % 3), ((.70, .42, .12), (.10, .30, .16), (.60, .50, .30))[i % 3], .12, coat=1., emit=((1, .5, .12), (.10, .5, .2), (1, .7, .3))[i % 3], es=.18)
        h = r.uniform(.25, .85)
        K.prim("cylinder", "cry", m, E, loc=(0, 0, h / 2), radius=.075, depth=h, vertices=6)
        K.prim("cone", "cry", m, E, loc=(0, 0, h + .06), radius1=.075, radius2=.0, depth=.12, vertices=6)
        CR.append((E, r.uniform(.05, .5)))
    S0.flags((14, 12), 3, col=((.060, .045, .035), (.09, .06, .04)))
    z = S0.ziad()
    b = S0.burghi()
    K.light("AREA", (0, 5.6, 1.6), 240, (1, .42, .12), 3., (0, 2, 1)).visible_glossy = False
    keylight(1.2, (0, 3.0, 1.1))

    def anim(t, lt, u):
        for o, i in FO:
            zz = -.1 + .33 * i
            A.pts(o, [(-6.2 + .5 * j, 6.3 + .4 * math.sin(.7 * i), zz + .55 * math.sin(.62 * j + .25 * i + .7 * t) * math.exp(-((j - 13) / 9) ** 2) * 1.2 + .15 * math.sin(1.7 * j - t)) for j in range(26)])
        for E, d in CR:
            E.scale = (.6 + .4 * seg(u, d, d + .4), .6 + .4 * seg(u, d, d + .4), max(.001, ease(seg(u, d, d + .45))))
        z.location = (-.72, 3.1, 0)
        zi(T, t, z, (.42, -.30, 1.38, .4, .3), (-.40, -.30, 1.15, -.3, .2), 1, yaw=.10, brows=.7, blink=lt - .8)
        bu(T, t, lt, b, .85, 2.95, -.25, look=(-.2 + .4 * math.sin(2 * t), .5), wide=1.2, brow=.9, tilt=.05, arms=(1.4, 1.4), blink=lt - 1.)
        dolly(u, (1.3, -1.25, .75), (-.4, -.65, 1.30), (.1, 4., 1.35), (0, 4., 1.15), 23, (.06, -.05))
        return {}
    return anim


def s_between(S, T):
    """Between the two enormous fingers, as in a gateway, stands Burghi himself, small, and looks up at one, and down at the other, and shrugs."""
    P.air("lib43", 1.2)
    S0.flags((16, 12), 2.5, col=((.075, .060, .048), (.11, .085, .055)))
    _contact(2.2, 5.2, 14, 1.35)
    UP, DN = K.empty("jwu", (0, 0, 0)), K.empty("jwd", (0, 0, 0))
    tl = K.pbr("s_tea", (.020, .235, .200), .28, coat=1.)
    for E, q, z0 in ((UP, 1, 2.22), (DN, -1, .24)):                                          # the two jaws of the hand: teal plates, brass hinges, rubber pads
        for x0, x1, zz in ((3.6, 1.35, .10), (1.35, -1.05, -.02)):
            hb(tl, E, ((x0 + x1) / 2, 4.3, z0 + q * zz), (abs(x1 - x0) / 2 + .06, .50, .19), (0, -q * .05, 0), bevel=.07)
        for i in range(5):
            hb(IRON(), E, (1.0 - .42 * i, 3.79, z0 - q * .02), (.030, .02, .11), bevel=.008)
        for x in (1.38, 3.3):
            cyl(O.BRASS(), E, (x, 4.3, z0 + q * .04), .23, 1.10, (PI / 2, 0, 0))
            cyl(IRON(), E, (x, 3.74, z0 + q * .04), .07, .05, (PI / 2, 0, 0), n=6)
        hb(mat("s_rub", (.60, .53, .36), .9, bump=.6, bscale=40), E, (-.70, 4.3, z0 - q * .19), (.34, .40, .035), bevel=.02)
    b = S0.burghi()
    L_ = K.light("AREA", (.2, 4.7, 1.3), 70, (1, .62, .24), 1.2, (0, 1.5, 1.2))
    L_.visible_glossy = False
    keylight(1.2, (0, 3.0, 1.2))

    def anim(t, lt, u):
        for o, q in ((UP, 1), (DN, -1)):
            o.location.z = q * .02 * math.sin(2.1 * t)
        a = math.sin(2 * PI * seg(u, 0, .62))
        sg = seg(u, .66, .78)
        b.scale = (.86,) * 3
        bu(T, t, lt, b, -.15 + .10 * math.sin(1.2 * t), 3.0, .06, z=.10, look=(0, a), wide=.95, brow=.4 + .5 * abs(a), tilt=.05 - .12 * sg, arms=(.7 + 1.5 * sg, .7 + 1.5 * sg), blink=lt - 1.)
        dolly(u, (-1.5, -.85, 1.05), (.75, -1.05, 1.35), (.1, 4., 1.20), (0, 4., 1.20), 23, (.05, -.05))
        return {}
    return anim


def s_nothing(S, T):
    """The line opens, a finger wide, an arm wide, a gate: behind it nothing: a hall of dark without a floor, in which very far away one lamp hangs; the two stand on the lower lip and their scarf and card blow inwards."""
    P.air("ngt43" if "ngt43" in A.SKY else "lib43", .75)
    TP, BT = K.empty("top", (0, 0, 0)), K.empty("bot", (0, 0, 0))
    _contact(1.6, 3.9, 12, 0, False, par=TP, top=12)
    n = 90
    a, c = np.meshgrid(np.linspace(-9, 9, n), np.linspace(0, 1, 30))
    K.mesh("lip", np.stack([a, -1.5 + 6.0 * c, .02 * np.sin(5 * a + 7 * c) + .03 * np.sin(2 * a - 3 * c)], -1).reshape(-1, 3), OK.grid(n, 30), SCHIST(0), BT)
    for o in list(TP.children):                                                           # only the sandstone hangs above
        if o.name.startswith("blk"):
            o.location.z = -90
    hb(mat("s_voi", (.004, .006, .005), 1.), None, (0, 30, 3), (40, .02, 20), bevel=0)
    FR = []
    for i in range(9):                                                                    # frames of rock that get smaller: the depth of time
        d = 5.2 + 1.9 * i
        o = K.tube("frm", [(x, d, 1.3 + 1.7 * math.sin(x * .5 + i) * .15 + 1.9 * math.sin(aa)) for x, aa in ((4.6 * math.cos(w), w) for w in np.linspace(0, 2 * PI, 40))], .16, SCHIST(i), None)
        FR.append((o, i))
    lm = S0.lamp(0, 22, 1.4, 0, 2.2, 6)
    K.light("POINT", (0, 21.5, 1.2), 900, (1, .66, .28), .3).visible_glossy = False
    z, b = S0.ziad(), S0.burghi()
    keylight(1.05, (0, 2.8, 1.1))
    ds = crumbs(120, 8, ((-2.5, 2.5), (1, 9), (0, 2.6)), (.005, .014))

    def anim(t, lt, u):
        op = ease(seg(u, .02, .40))
        TP.location.z = lerp(.10, 2.55, op) + .02 * math.sin(1.4 * t)
        lm.rotation_euler = (0, .12 * math.sin(1.3 * t), 0)
        ds(t, (.0, 1.3, .03))
        for o, i in FR:
            o.rotation_euler = (0, .02 * math.sin(.6 * t + i), 0)
        z.location = (-.72, 2.65, 0)
        zi(T, t, z, (.46, -.30, 1.32, .4, .3), (-.44, -.30, 1.18, -.4, .3), 1, yaw=.20, lean=.04, brows=.95, blink=lt - .8)
        bu(T, t, lt, b, .78, 2.65, lerp(.0, 2.7, ease(seg(u, .30, .50))), look=(0, .2), wide=1.35, brow=1.1, tilt=.08 * math.sin(2 * t), arms=(1.8, 1.8), blink=lt - 1.)
        dolly(u, (.45, -.95, 1.15), (-.20, -1.55, 1.55), (.05, 3., 1.10), (0, 4., 1.35), 23, (-.05, .04))
        return {}
    return anim


def _dino(par, s=1., c=0):
    """A long-necked dinosaur, a toy of one palm: walks towards -x."""
    E = K.empty("dno", (0, 0, 0), par)
    E.scale = (s,) * 3
    m = K.pbr("s_din%d" % c, ((.10, .22, .09), (.44, .22, .06), (.30, .30, .12))[c], .85, bump=.8, bscale=18, col2=((.16, .30, .11), (.56, .32, .10), (.40, .40, .18))[c], cscale=2.)
    ball(m, E, (0, 0, .42), (.36, .19, .21))
    K.tube("dno", [(-.24, 0, .48), (-.44, 0, .68), (-.52, 0, .95), (-.62, 0, 1.10)], .085, m, E, [1.4, 1., .8, .8])
    ball(m, E, (-.70, 0, 1.11), (.125, .080, .075))
    for q in (-1, 1):
        ball(S0.CREAM(), E, (-.72, q * .062, 1.145), (.030, .018, .034))
        ball(S0.INK(), E, (-.735, q * .076, 1.146), (.014, .008, .018))
    K.tube("dno", [(.28, 0, .44), (.55, 0, .36), (.85, 0, .30), (1.10, 0, .38)], .10, m, E, [1.4, .9, .5, .15])
    L = []
    for x in (-.20, .20):
        for q in (-1, 1):
            e = K.empty("dnl", (x, q * .11, .36), E)
            K.tube("dnl", [(0, 0, 0), (0, 0, -.18), (0, 0, -.345)], .065, m, e, [1.2, .95, 1.05])
            L.append((e, x * 20 + q * 1.57))

    def walk(t, v=1.):
        for e, a in L:
            e.rotation_euler.y = .38 * math.sin(5 * t * v + a)
        E.rotation_euler.x = .04 * math.sin(5 * t * v)
    return E, walk


def s_palm(S, T):
    """Over his open hand, as big as a stage, marches a whole parade of dinosaurs, one behind the other, and there is still plenty of palm left; Burghi's face behind it swells with pride."""
    S0.library(1.0)
    cr = K.pbr("s_enm", (.72, .66, .50), .25, coat=1., bump=.06)
    og = K.pbr("s_ora", (.70, .17, .045), .35, coat=.7)
    G_ = K.empty("plm", (0, 2.15, .92))
    V.lathe("plm", [(0, .0), (.72, .02), (.88, .0), (.96, -.07), (.88, -.18), (.45, -.32), (0, -.36)], cr, G_, n=70, sy=.55)
    for i, a in enumerate((2.6, 2.05, .55)):
        K.tube("plm", [(.86 * math.cos(a), .48 * math.sin(a), -.08), (1.15 * math.cos(a), .62 * math.sin(a), .04), (1.36 * math.cos(a), .70 * math.sin(a), .24)], .12, og, G_, [1.1, 1., .7])
    ring(O.BRASS(), G_, (0, 0, -.115), .62, .02)
    D = [(*_dino(G_, .40 - .06 * (i % 3), i % 3), i) for i in range(6)]
    b, z = S0.burghi(), S0.ziad()
    keylight(1.2, (0, 2.6, 1.2))

    def anim(t, lt, u):
        for E, wk, i in D:
            f = (i / 6 + .11 * lt) % 1
            E.location = (.72 - 1.44 * f, .10 * math.sin(3 * i), .015)
            k = min(1, 12 * f, 12 * (1 - f))
            E.scale = ((.40 - .06 * (i % 3)) * max(.001, k),) * 3
            wk(t)
        G_.location.z = .92 + .012 * math.sin(2 * t)
        z.location = (-1.55, 3.45, 0)
        zi(T, t, z, (.24, -.30, 1.05, .1, .1), (-.24, -.26, 1.0, -.1, .1), 1, yaw=.45, pitch=.15, brows=.6, blink=lt - .8)
        pr = ease(seg(u, .3, .6))
        bu(T, t, lt, b, .10, 3.05, .02, z=.12, look=(.5 * math.sin(1.3 * t), -.65 + .8 * pr), wide=.95, brow=.5, tilt=.10 * math.sin(1.8 * t), arms=(1.55, 1.55), blink=lt - 1.)
        dolly(u, (-1.05, .15, 1.25), (.70, .05, 1.42), (0, 2.6, 1.15), (.05, 2.7, 1.25), 25, (-.05, .05))
        return {}
    return anim


def s_five(S, T):
    """A chain of five carpets, each with the whole parade from the first dinosaur to a man with a phone, rolls out through the gap one after another; five wide, it just fills it; Ziad counts on his fingers."""
    P.air("lib43", 1.1)
    S0.flags((18, 14), 4, col=((.075, .060, .048), (.11, .085, .055)))
    strata([(-10, 9.5), (-4, 9.0), (0, 9.0), (4, 9.0), (10, 9.5)], 2.6, 9, 20, 51, .10, .3, rough=.06)
    strata([(-10, 9.4), (0, 8.9), (10, 9.4)], 0, .16, 1, 52, .02, 0, m=SCHIST(0))
    C = []
    for i in range(5):
        E = K.empty("cpt", (-2.55 + 1.02 * i, 0, 0))
        o = K.mesh("cpt", np.zeros((3 * 40, 3)), OK.grid(3, 40), mat("s_cp%d" % (i % 2), ((.36, .060, .028), (.035, .16, .090))[i % 2], .95, bump=.6, bscale=30), None)
        o.modifiers.new("s", "SOLIDIFY").thickness = .02
        rl = cyl(mat("s_cp%d" % (i % 2), ((.36, .060, .028), (.035, .16, .090))[i % 2], .95, bump=.6, bscale=30), None, (0, 0, 0), .16, .92, (0, PI / 2, 0))
        D = [(*_dino(None, .42, (i + k) % 3), k) for k in range(3)]
        N_ = S0.K and U.number(str(i + 1), .34, GOLD(), None, (0, 0, -9), (.35, 0, 0))
        C.append((E, o, rl, D, N_, i))
    z, b = S0.ziad(), S0.burghi()
    keylight(1.5, (0, 3.4, 1.1))

    def anim(t, lt, u):
        for E, o, rl, D, N_, i in C:
            f = ease(seg(u, .02 + .13 * i, .24 + .13 * i))
            x, y0, y1 = -2.55 + 1.02 * i + .51, 8.6, lerp(8.55, 3.55, f)
            yy = np.linspace(y0, y1, 40)
            A.put(o, np.stack([np.stack([np.full(40, x + q), yy, .018 + .006 * np.sin(6 * yy + i)], -1) for q in (-.46, 0, .46)], 1).reshape(-1, 3))
            rl.location, rl.rotation_euler = (x, y1, .16 * (1 - .75 * f) + .02), ((y1) * 5, 0, 0)
            rl.rotation_mode = "ZYX"
            rl.rotation_euler = (0, PI / 2, 0)
            rl.scale = (max(.05, 1 - .85 * f),) * 2 + (1,)
            for E2, wk, k in D:
                yk = 7.6 - 1.45 * k
                on = y1 < yk - .2
                E2.location = (x, yk - .10 * math.sin(lt), .03)
                E2.rotation_euler = (0, 0, PI / 2)
                E2.scale = (.42 * (1 if on else .0001),) * 3
                wk(t)
            N_.location = (x - .09, 3.75, .05 if f > .85 else -9)
        z.location = (-1.0, 2.75, 0)
        n = int(5 * seg(u, .15, .85))
        zi(T, t, z, (.26, -.36, 1.42 + .03 * (n % 2), .2, .7), (-.10, -.38, 1.32, 0, .6), 1, yaw=.30, brows=.7, tilt=.04 * (-1) ** n, blink=lt - .8)
        bu(T, t, lt, b, 1.05, 2.70, lerp(-.4, 2.5, ease(seg(u, .1, .3))), look=(0, .2), wide=1.2, brow=.9, tilt=.05, arms=(1.2, 1.2), blink=lt - 1.)
        dolly(u, (.4, -1.35, 1.55), (-.3, -1.25, 2.55), (0, 4.0, 1.0), (0, 4.8, .75), 22, (.04, -.05))
        return {}
    return anim


def s_empty(S, T):
    """Burghi turns an empty shelf inside out: rows and rows of brass rails without one book; he pulls out a drawer: a moth; then he sees, far away on the last rail, an old photograph of a boat."""
    P.air("lib43", 1.1)
    S0.flags((18, 15), 4.2)
    for j in range(6):
        for x in (-3.3, -1.1, 1.1, 3.3):
            hb(S0.INK(), None, (x, 5.75, .62 + .72 * j), (1.02, .24, .33), bevel=.02)
            hb(O.BRASS(), None, (x, 5.44, .28 + .72 * j), (1.06, .03, .016), bevel=.004)
    for x in (-4.4, -2.2, 0, 2.2, 4.4):
        hb(S0.WAL(0), None, (x, 5.55, 2.3), (.06, .28, 2.35), bevel=.01)
    r = random.Random(3)
    for i in range(9):                                                                    # cobwebs in the corners
        x, zz = r.choice((-2.1, .1, 2.3, -4.3)), .30 + .72 * r.randrange(5) + .58
        for k in range(4):
            K.tube("web", [(x, 5.42, zz), (x + .10 + .07 * k, 5.42, zz - .02 - .02 * k), (x + .04 + .05 * k, 5.42, zz - .14 - .05 * k)], .002, S0.CREAM(), None)
    ld = S0.Ladder(.9, 4.9, 2.9)
    PH = K.empty("pho", (-.62, 5.36, 1.90))
    PH.rotation_euler = (-.12, .05, 0)
    hb(S0.CREAM(), PH, (0, 0, 0), (.24, .008, .18), bevel=.004)
    hb(mat("s_sep", (.36, .20, .080), .8), PH, (0, -.010, 0), (.21, .003, .15), bevel=0)
    m = mat("s_sp2", (.10, .050, .022), .9)
    ball(m, PH, (0, -.014, -.035), (.13, .004, .030))
    ball(mat("s_sep", (.36, .20, .080), .8), PH, (0, -.015, -.010), (.13, .004, .022))
    for q in (-.06, .02, .07):
        ball(m, PH, (q, -.016, .015), (.014, .004, .030))
        ball(m, PH, (q, -.016, .052), (.012, .004, .013))
    for q in (-1, 1):
        hb(mat("s_sp3", (.22, .115, .045), .9), PH, (q * .165, -.013, .03), (.045, .002, .115), (0, q * .15, 0), bevel=0)
    GLW = K.light("SPOT", (-.62, 3.4, 2.5), 0, (1, .78, .45), .1, (-.62, 5.4, 1.9), angle=22, blend=.5)
    MO = K.empty("mot", (0, 0, 0))
    W_ = []
    for q in (-1, 1):
        w = K.empty("mow", (0, 0, 0), MO)
        ball(mat("s_mot", (.58, .46, .28), .9), w, (q * .055, 0, 0), (.055, .040, .004))
        W_.append((q, w))
    ball(S0.INK(), MO, (0, 0, 0), (.010, .035, .010))
    b, z = S0.burghi(), S0.ziad()
    keylight(1.15, (0, 3.4, 1.4))

    def anim(t, lt, u):
        sr = ease(seg(u, .05, .45))
        x = lerp(1.25, .35, sr)
        ld.E.location.x = .9
        fl = seg(u, .12, .75)
        MO.location = (x - .3 - 1.2 * fl + .15 * math.sin(7 * t), 4.2 - .5 * fl, 1.5 + .8 * fl + .12 * math.sin(9 * t))
        for q, w in W_:
            w.rotation_euler.y = q * .9 * math.sin(26 * t)
        fo = ease(seg(u, .62, .75))
        GLW.data.energy = 260 * fo
        z.location = (-1.45, 3.45, 0)
        zi(T, t, z, l3((.24, -.30, 1.05), (.46, -.10, 1.55), fo) + (.3, .3), (-.24, -.26, 1.0, -.1, .1), 1, yaw=lerp(.45, .30, fo), pitch=-.10 * fo, brows=.7, blink=lt - .8)
        bu(T, t, lt, b, x, 3.55, lerp(.6 * math.sin(5 * lt), .35, fo), look=(lerp(.8 * math.sin(6 * lt), -.6, fo), .6 * fo), wide=1.15, brow=.8, tilt=.08 * math.sin(5 * t) * (1 - fo), arms=(2.0 + .5 * math.sin(8 * t) * (1 - fo), 2.0 - .5 * math.sin(8 * t) * (1 - fo)), blink=lt - 1.)
        dolly(u, (.9, -1.0, 1.25), (-.35, .15, 1.65), (.25, 4., 1.45), (-.35, 4.6, 1.70), 23, (-.05, .04), 27)
        return {}
    return anim
