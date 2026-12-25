"""FILM 43, scene 1: the heaviest book in the world.

Lines: 0 B I am returning the book, Mr. Paper! the book of the Earth... complete! | 1 Z Burghi... the librarian is counting the pages! | 2 B let him count! I touched nothing but the pictures! | 3 Z he says: there are pages missing here! more than a billion years! | 4 B a billion?! I thought it was a page or two! | 5 Z and the fine is one dirham... for every lost year! | 6 B I have five dirhams! and a shirt button! | 7 Z we have one night... to find out who took them! | 8 B Ziad! why has Mr. Paper stamped my forehead?!"""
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
SOURCES = [(3, 3, "Live Science")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_return)), dict(t0=w(1) - .3, f=live(s_count)), dict(t0=w(2) - .3, f=live(s_pictures)), dict(t0=w(3) - .3, f=live(s_missing)),
            dict(t0=w(4) - .3, f=live(s_two)), dict(t0=w(5) - .3, f=live(s_fine)), dict(t0=w(6) - .3, f=live(s_coins)), dict(t0=w(7) - .3, f=live(s_night)),
            dict(t0=w(8) - .3, f=live(s_stamp))]


def s_return(S, T):
    """Night in the reading room at the bottom of the canyon; under the weight of a book as big as a table Burghi rolls in, wobbles, and pushes it up on the high desk; the condor behind it opens one eye."""
    S0.library(1.15)
    S0.pulpit((.55, 4.3, 0))
    p = Paper()
    bk = S0.bookclosed(None, s=.92)
    b = S0.burghi()
    keylight(1.0, (0, 3.0, 1.1))
    cr = crumbs(70, 3, ((-3, 3), (1.5, 5.5), (0, 3)), (.006, .014))

    def anim(t, lt, u):
        k = ease(seg(u, 0, .52))
        up = ease(seg(u, .50, .66))
        dn = seg(u, .66, .72) ** 2
        wb = math.sin(5.2 * lt) * (1 - up)
        x, y = lerp(-2.3, -.05, k), lerp(1.9, 3.22, k)
        hit = max(0, 1 - 9 * abs(u - .74)) if u > .72 else 0
        bk.location = l3((x, y, 1.60 + .03 * abs(wb)), (.55, 4.22, lerp(1.95, 1.09, dn)), up)
        bk.rotation_euler = (.05 * wb, .11 * wb, .25 * (1 - up))
        p.put(t, (.55, 5.05, .50), look=(lerp(-.6, -.2, k), -.5), wide=lerp(.0, .75, seg(u, .68, .76)), brow=lerp(-.5, .8, seg(u, .70, .78)), blink=9 if u > .7 else 0, puff=hit * 1.4, head=(0, 0, .10 * hit))
        cr(t)
        bu(T, t, lt, b, x, y, lerp(.75, .25, k), z=-.02 + .03 * abs(math.sin(6 * lt)) * (1 - up), look=(.4, lerp(.9, .4, up)), wide=.95, brow=.4, tilt=.10 * wb, arms=(2.75 - .9 * dn, 2.75 - .9 * dn), blink=lt - 1.3)
        dolly(u, (-1.9, -1.05, 1.15), (.05, -.45, 1.45), (-.7, 3.2, 1.20), (.35, 4.2, 1.25), 24, (.06, -.03))
        return {}
    return anim


def s_count(S, T):
    """Nose to beak with the condor: his wing makes the pages fly from one side to the other like cards, his eyes run after them; at his ear stands Ziad and whispers."""
    S0.library(1.0)
    S0.pulpit((0, 4.3, 0))
    p, z = Paper(1.1), S0.ziad()
    bk = Book((0, 4.15, 1.07), .86)
    b = S0.burghi()
    PG = []
    for q in range(5):
        PG.append(K.mesh("pgf", np.zeros((28, 3)), OK.grid(14, 2), PAPER_(), bk.E))
    keylight(1.05, (0, 3.6, 1.4))

    def anim(t, lt, u):
        bk.set(1, 0, -1)
        a = np.linspace(0, 1, 14)
        for i, o in enumerate(PG):
            f = (2.3 * lt + i / 5) % 1
            th = PI * f + .8 * np.sin(PI * f) * (a - .3)
            x, zz = .92 * np.cumsum(np.cos(th)) / 14, .92 * np.cumsum(np.sin(th)) / 14
            A.put(o, np.stack([np.concatenate([x, x]), np.repeat([-.62, .62], 14), .25 + np.concatenate([zz, zz]).clip(0)], -1))
        c = math.sin(2 * PI * 2.3 * lt)
        p.put(t, (0, 4.95, .46), look=(.9 * c, -.7), wide=.55, blink=lt - 1.6, brow=-.5, wing=.30 + .05 * c, wing2=.30 - .05 * c, fwd=.9, lift=.05, turn=.10 * c, nod=.38, head=(.02 * c, -.05, -.02))
        z.location = (-1.12, 4.05, 0)
        zi(T, t, z, (.05, -.38, 1.52, .2, .9), (-.24, -.26, 1.0, -.1, .1), 1, yaw=.65, pitch=.05, lean=.10, brows=.7, blink=lt - .8)
        bu(T, t, lt, b, 1.30, 3.35, -.75, look=(-.6, .3), wide=.7, brow=.3, tilt=.05, arms=(.6, .6), blink=lt - 1.)
        dolly(u, (.75, 1.10, 1.95), (-.55, 1.35, 1.80), (-.10, 4.3, 1.42), (-.25, 4.4, 1.48), 26, (.05, -.04))
        return {}
    return anim


def PAPER_():
    return S0.PAPER(0)


def s_pictures(S, T):
    """Burghi inside the open book, as small as a bookmark: he strolls over a page with a painted fish; behind him runs a trail of jam-red claw prints that he tries to wipe away."""
    P.air("lib43", 1.1)
    a, c = np.meshgrid(np.linspace(-7, 7, 80), np.linspace(-1, 12, 60))
    K.mesh("pgw", np.stack([a, c, .05 * np.sin(.6 * a + .4 * c) + 2.4 * np.clip((c - 6.5) / 5, 0, 1) ** 2], -1).reshape(-1, 3), OK.grid(80, 60), PAPER_(), None)
    r = random.Random(4)
    for j in range(16):                                                                   # lines of print, as high as his wheel
        x = -5.2
        while x < 5:
            w = r.uniform(.16, .5)
            if not (-2.6 < x + w < 2.9 and 2.6 < .8 + .52 * j < 6.4):
                y = .8 + .52 * j
                hb(INK_(), None, (x + w, y, .012 + .05 * math.sin(.6 * (x + w) + .4 * y) + 2.4 * max(0, (y - 6.5) / 5) ** 2 + .01), (w * .9, .07, .008), bevel=0)
            x += 2 * w + .14
    m, m2 = mat("s_pf1", (.46, .135, .040), .9, bump=.4), mat("s_pf2", (.60, .40, .12), .9, bump=.4)
    f = lambda mm, x, y, a_, b_, an=0.: ball(mm, None, (x, y, .035), (a_, b_, .030), (0, 0, an))      # noqa: E731
    f(U.TEAL(), .15, 4.5, 2.5, 1.65)
    f(m, .1, 4.5, 1.35, .72)
    f(m, 1.65, 4.95, .55, .26, .7)
    f(m, 1.65, 4.05, .55, .26, -.7)
    for i in range(5):
        ball(m2, None, (-.35 + .36 * i, 4.5, .066), (.07, .60 - .07 * i, .012))
    ball(S0.CREAM(), None, (-.80, 4.72, .07), (.17, .17, .03))
    ball(INK_(), None, (-.84, 4.70, .10), (.08, .08, .02))
    J = [ball(TOM_(), None, (0, 0, -9), (.05, .07, .008)) for _ in range(3 * 11)]
    b = S0.burghi()
    keylight(1.35, (0, 3.0, 1.1))

    def anim(t, lt, u):
        k = seg(u, 0, .62)
        x = lerp(-1.9, .55, ease(k))
        y = 2.35 + .12 * math.sin(3 * k * PI)
        for i in range(11):
            g = i / 11 * .95
            xx, yy = lerp(-1.9, .55, ease(g)), 2.35 + .12 * math.sin(3 * g * PI) - .05
            on = k > g + .05 and not (u > .72 and i == 10)
            for q in range(3):
                J[3 * i + q].location = (xx + .055 * (q - 1), yy + .05 * (q == 1), .045 if on else -9)
        tr = seg(u, .62, .72)
        bu(T, t, lt, b, x, y, lerp(.9, -.10, ease(tr)), z=.05, look=(lerp(.5, -.7, tr) if u < .85 else 0, lerp(.2, -.6, tr) if u < .85 else .1), wide=lerp(.6, 1.2, tr), brow=lerp(-.1, .9, tr), tilt=.06 * math.sin(4 * t), arms=(lerp(1.4 + .4 * math.sin(3 * t), .5 + .4 * math.sin(12 * t), tr), 1.4), blink=lt - 1.2)
        dolly(u, (-1.3, -1.35, 1.95), (.45, -1.05, 1.55), (-.5, 3.1, .75), (.30, 3.0, .80), 23, (-.04, .04))
        return {}
    return anim


def INK_():
    return S0.INK()


def TOM_():
    return S0.TOM()


def s_missing(S, T):
    """The wing stops. The condor lifts the book on its spine: between two bands of pages stands a ragged gap, and through it the light of a lamp falls on their faces like a blade."""
    S0.library(.62)
    S0.pulpit((0, 4.55, 0))
    p, z = Paper(1.1), S0.ziad()
    E = K.empty("bku", (0, 4.15, 1.10))
    r = random.Random(6)
    for q in (-1, 1):
        for i in range(8):
            hb(ROCK((i * 3 + q) % 8), E, (q * (.155 + .066 * i), 0, .62), (.031, .40, .60 + r.uniform(-.012, .012)), bevel=.006)
        hb(SCHIST(0), E, (q * .69, .02, .64), (.035, .44, .66), bevel=.015)
        for j in range(26):                                                               # stubs of torn pages
            h = r.uniform(.03, .115)
            K.mesh("stu", [(q * .122, -.40, .03 + .046 * j), (q * .122, -.40, .076 + .046 * j), (q * (.122 - h), -.395, .053 + .046 * j)], [(0, 1, 2), (2, 1, 0)], S0.CREAM(), E)
    hb(SCHIST(1), E, (0, .43, .64), (.72, .03, .66), bevel=.01)
    gl = hb(glow("s_gap", (1, .62, .20), 1.9), E, (0, .38, .62), (.115, .01, .60), bevel=0)
    L_ = K.light("AREA", (0, 3.95, 1.75), 60, (1, .70, .30), .35, (0, 1.5, 1.1))
    L_.visible_glossy = False
    b = S0.burghi()
    keylight(.75, (0, 3.2, 1.2))
    ds = crumbs(60, 5, ((-.5, .5), (2.2, 4.1), (.6, 2.4)), (.004, .010))

    def anim(t, lt, u):
        up = ease(seg(u, .0, .22))
        E.rotation_euler = (-.10 * up, 0, .05 * math.sin(1.3 * t))
        E.location.z = lerp(.55, 1.12, up)
        gl.scale.x = lerp(.004, .115, ease(seg(u, .22, .42)))
        L_.data.energy = 90 * ease(seg(u, .25, .45))
        ds(t, (.02, -.12, .02))
        p.put(t, (0, 5.0, 1.28), look=(0, -.9), wide=.95, blink=lt - .8, brow=.9, wing=.42, fwd=1.1, lift=.10, nod=.42, jaw=.4 * seg(u, .3, .4), puff=1.2 * seg(u, .28, .36))
        z.location = (-1.25, 3.45, 0)
        zi(T, t, z, (.26, -.42, 1.28, .3, .6), (-.30, -.19, .98, 1.05, .35), 1, yaw=.55, pitch=.02, brows=.9, blink=lt - .8)
        bu(T, t, lt, b, 1.22, 3.35, -.65, look=(-.7, .5), wide=lerp(.7, 1.35, seg(u, .25, .4)), brow=1., tilt=-.05, arms=(.9, .9), blink=lt - 1.)
        dolly(u, (.25, -.55, 1.35), (-.10, .10, 1.50), (0, 4.1, 1.50), (0, 4.1, 1.72), 23, (.03, -.03))
        return {}
    return anim


def s_two(S, T):
    """Out of the gap in the book, past torn edges like teeth: Burghi's face comes near, enormous, his lamp shines in, he counts on two claws."""
    S0.library(1.1)
    S0.lamp(-.75, 4.6, 2.1, 0, .9, 1.5)
    b = S0.burghi()
    r = random.Random(2)
    TH = []
    for q in (-1, 1):
        for i in range(4):
            hb(ROCK((2 * i + (q > 0)) % 8), None, (q * (.60 + .15 * i), .95 - .05 * i, 1.2), (.075, .5, 1.6), (0, 0, q * .10), bevel=.01)
        for j in range(19):
            h = r.uniform(.05, .26)
            o = K.mesh("tth", [(0, 0, 0), (0, 0, .15), (-q * h, -.02, .075 + r.uniform(-.03, .03))], [(0, 1, 2), (2, 1, 0)], S0.CREAM(), None)
            o.location = (q * .535, .48 + .22 * (j % 3), -.2 + .15 * j)
            TH.append((o, q, r.uniform(0, 6)))
    keylight(1.15, (0, 2.6, 1.2), )

    def anim(t, lt, u):
        for o, q, a in TH:
            o.rotation_euler.z = q * .16 * math.sin(2.2 * t + a)
        k = ease(seg(u, 0, .35))
        bu(T, t, lt, b, .05 * math.sin(1.4 * t), lerp(3.4, 2.05, k), .04 * math.sin(1.1 * t), z=lerp(0, .04, k), look=(.35 * math.sin(2.3 * t) * (1 - seg(u, .5, .6)), .05), wide=1.3, brow=1.1, tilt=.14 * math.sin(1.7 * t), arms=(1.6 + .5 * seg(u, .55, .65), 1.6 + .5 * seg(u, .7, .8)), blink=lt - 1.)
        dolly(u, (.10, -.30, 1.15), (-.05, .02, 1.12), (0, 3., 1.05), (0, 3., 1.02), 24, (.05, -.06))
        return {}
    return anim


def s_fine(S, T):
    """One dirham falls and rings, then two, then a rain; round Ziad and Burghi grow towers of gold, up out of the canyon, to the stars."""
    P.air("lib43", 1.0)
    S0.flags((16, 14), 4)
    strata([(-9, 0), (-5.2, 4.5), (-3, 8.5), (0, 9.4), (3, 8.5), (5.2, 4.5), (9, 0)], 0, 13, 34, 7, .3, 1.4, rough=.25, step=.4)
    r = random.Random(9)
    TW = []
    for i in range(17):                                                                   # towers of coins
        a = PI * (.02 + .96 * i / 16)
        R_ = 2.15 + .55 * (i % 3)
        E = K.empty("tow", (R_ * math.cos(a) * 1.05, 3.4 + 1.5 * R_ * math.sin(a) * .75, 0))
        n = 34
        for j in range(n):
            cyl(GOLD(), E, (r.uniform(-.02, .02), r.uniform(-.02, .02), .035 + .07 * j), .20, .058, (0, 0, 0), 32)
        TW.append((E, r.uniform(0, .3), r.uniform(1.0, 2.6)))
    C = [(dirham(None, (0, 0, 0), .9), r.uniform(-2.2, 2.2), r.uniform(1.9, 4.8), r.random(), r.uniform(.7, 1.2)) for _ in range(36)]
    D1 = dirham(None, (0, 0, 0), 1.1)
    z, b = S0.ziad(), S0.burghi()
    keylight(1.25, (0, 3.0, 1.2))

    def anim(t, lt, u):
        for E, d, h in TW:
            f = ease(seg(u, .28 + d, .95))
            E.location.z = -2.42 + 2.42 * h * f * .95
        fl = seg(u, .02, .16)
        D1.location = (.05, 2.35, lerp(2.6, .11, fl ** 2) if fl < 1 else .11)
        D1.rotation_euler = (0, 0, 9 * lt * (1 - seg(u, .5, .8)))
        for o, x, y, f, v in C:
            on = seg(u, .24, .42)
            g = (f + v * lt) % 1
            o.location = (x, y, 3.6 - 3.6 * g ** 1.6 if f < on else -9)
            o.rotation_euler = (7 * t * v + f * 6, 3 * f, 5 * t)
        z.location = (-.72, 3.2, 0)
        k = seg(u, .1, .25)
        zi(T, t, z, (.40, -.36, lerp(1.0, 1.42, k), .3, .4), (-.38, -.32, lerp(1.0, 1.30, k), -.3, .3), 1, yaw=.15, pitch=lerp(.25, -.22, seg(u, .35, .6)), brows=.8, blink=lt - .8)
        bu(T, t, lt, b, .72, 3.05, -.10, look=(.5 * math.sin(3 * t), lerp(-.5, .8, seg(u, .3, .5))), wide=1.25, brow=1.1, tilt=.08 * math.sin(5 * t), arms=(2.5, 2.5) if u > .4 else (.6, .6), blink=lt - 1.)
        dolly(u, (.15, -.10, .55), (-.15, -1.95, 1.35), (.05, 3.0, .55), (0, 3.6, 1.55), 24, (-.05, .04))
        return {}
    return anim


def s_coins(S, T):
    """On the walnut of the high desk, five small coins and a pearl button in a neat row; behind them, chin on the edge, Burghi smiles; over them the condor's glasses come down, slowly, very near."""
    S0.library(1.0)
    hb(S0.WAL(0), None, (0, 2.1, .70), (1.9, .62, .05), bevel=.02)
    hb(ROCK(3), None, (0, 2.25, .36), (1.75, .50, .30), bevel=.03)
    CO_ = [dirham(None, (-.42 + .17 * i, 1.82, .762), .72, (PI / 2, 0, .3 * i)) for i in range(5)]
    B_ = K.empty("btn", (.48, 1.82, .760))
    V.lathe("btn", [(0, .006), (.050, .008), (.062, .018), (.072, .012), (.074, 0)], S0.CREAM(), B_, n=30)
    for q in range(4):
        ball(S0.INK(), B_, (.018 * (1 if q % 2 else -1), .018 * (1 if q < 2 else -1), .010), (.007, .007, .004))
    p = Paper(1.1)
    z = S0.ziad()
    b = S0.burghi()
    keylight(1.1, (0, 2.2, 1.0))

    def anim(t, lt, u):
        n = u * 9
        for i, o in enumerate(CO_ + [B_]):
            f = ease(seg(n, .3 + .75 * i, .75 + .75 * i))
            o.location.y, o.location.z = lerp(2.3, 1.82, f), (.762 if i < 5 else .760) + .25 * math.sin(PI * f)
            o.scale = ((.72 if i < 5 else 1.) * (1 if f > 0 else .0001),) * 3
        dn = ease(seg(u, .55, .82))
        p.put(t, (1.05, 3.15, lerp(.30, .16, dn)), -.42, look=(-.5, -.95), wide=.75, blink=lt - 2., brow=-.8, head=(-.10 * dn, -.36 * dn, -.24 * dn), nod=.35 * dn, turn=-.15)
        z.location = (-1.55, 3.3, 0)
        zi(T, t, z, (.10, -.30, 1.50, .1, .9), (-.24, -.26, 1.0, -.1, .1), 1, yaw=.40, pitch=.15, brows=-.3, blink=lt - .8)
        bu(T, t, lt, b, -.12, 2.95, .02, z=-.20, look=(lerp(0, .7, dn), lerp(-.5, .5, dn)), wide=.95, brow=.7, tilt=.10 * math.sin(2.1 * t), arms=(1.7, 1.7 - .3 * math.sin(6 * lt) * (n < 5)), blink=lt - 1.)
        dolly(u, (-.75, .55, 1.02), (.22, .50, 1.18), (-.10, 2.6, .92), (.22, 2.7, 1.05), 24, (-.05, .05))
        return {}
    return anim


def s_night(S, T):
    """An hourglass as high as Ziad, its sand in the bands of the canyon; Ziad turns it over, the first grains fall; through the glass the condor's eye looks at them, huge."""
    S0.library(1.0)
    G_ = K.empty("hgl", (0, 2.85, 1.02))
    pr = [(.0, -.86), (.42, -.84), (.47, -.62), (.36, -.30), (.05, -.03), (.05, .03), (.36, .30), (.47, .62), (.42, .84), (0, .86)]
    V.lathe("hgl", pr, K.pbr("s_gls", (.80, .84, .66), .03, coat=1., alpha=.16), G_, n=60)
    for q in (-1, 1):
        cyl(S0.WAL(1), G_, (0, 0, q * .92), .58, .09)
        ring(O.BRASS(), G_, (0, 0, q * .87), .56, .018)
    for i in range(4):
        a = PI / 4 + PI / 2 * i
        cyl(O.BRASS(), G_, (.52 * math.cos(a), .52 * math.sin(a), 0), .022, 1.76)
    TOP, BOT = [], []
    for i in range(7):                                                                    # bands of sand
        TOP.append(K.mesh("snd", np.zeros((40 * 3, 3)), OK.grid(40, 3), ROCK(i), None))
        BOT.append(K.mesh("snd", np.zeros((40 * 3, 3)), OK.grid(40, 3), ROCK(6 - i), None))
    ST = cyl(ROCK(2), None, (0, 2.85, .8), .012, .8)
    p, z, b = Paper(2.0), S0.ziad(), S0.burghi()
    keylight(1.05, (0, 2.6, 1.1))
    a = np.linspace(0, 2 * PI, 40)
    rad = lambda h: float(np.interp(h, [0, .03, .30, .62, .80], [.04, .045, .35, .455, .43]))          # noqa: E731

    def bowl(o, h0, h1, zf, on=True):
        h1 = max(h1, h0 + 1e-4)
        v = [np.stack([rad(h) * (0 if j == 2 else 1) * np.cos(a), 2.85 + rad(h) * (0 if j == 2 else 1) * np.sin(a), np.full(40, zf(h))], -1) for j, h in enumerate((h0, h1, h1))]
        A.put(o, np.concatenate(v) if on else np.zeros((120, 3)) - 9)

    def anim(t, lt, u):
        tn = ease(seg(u, .04, .26))
        G_.rotation_euler = (0, PI * tn, 0)
        run = .16 * seg(u, .28, 1)
        for i in range(7):
            q0, q1 = .04 + .66 * i / 7, .04 + .66 * (i + 1) / 7
            lim = .70 - run
            if tn < .5:
                sgn, base = -1, None
                bowl(TOP[i], .80 - .66 * (i + 1) / 7 * 1., .80 - .66 * i / 7, lambda h: 1.02 - h, u < .10)
                del sgn, base
            else:
                bowl(TOP[i], min(q0, lim), min(q1, lim), lambda h: 1.02 + h, u > .20 and q0 < lim)
            hh = run * 1.1
            bowl(BOT[i], .80 - hh * (i + 1) / 7, .80 - hh * i / 7, lambda h: 1.02 - h, u > .30)
        ST.location.z = .62 if u > .28 else -9
        p.put(t, (2.15, 4.9, -.25), -.3, look=(-.7 + .3 * math.sin(.8 * t), -.5), wide=.85, blink=lt - 1.7, brow=-.7, turn=-.10, nod=.12)
        z.location = (-1.02, 2.95, 0)
        gr = 1 - seg(u, .26, .36)
        zi(T, t, z, (lerp(.30, .46, gr), -.34, lerp(1.20, 1.55 + .3 * math.sin(PI * tn), gr), .3, .5), (-.20, -.34, lerp(1.0, .9, gr), -.1, .2), 1, yaw=lerp(.15, .55, gr), brows=.6, blink=lt - .8)
        bu(T, t, lt, b, 1.10, 2.65, -.55, look=(-.8, .1), wide=1.1, brow=.9, tilt=.05, arms=(1.8, 1.8), blink=lt - 1.)
        dolly(u, (-.65, -1.15, 1.35), (.35, -.85, 1.05), (0, 3., 1.12), (0, 3., 1.12), 24, (.05, -.05))
        return {}
    return anim


def s_stamp(S, T):
    """A stamp comes straight at us; dark; then Burghi, with a red mark in the middle of his forehead, squints up at it; the condor blows on the rubber and puts it away under his wing."""
    S0.library(1.1)
    p, z, b = Paper(1.1), S0.ziad(), S0.burghi(lamp=False)
    st = S0.stamper(None, 1.)
    H_ = bpy.data.objects["b_head"]
    M_ = K.empty("mrk", (0, -.232, .305), H_)
    M_.rotation_euler = (-.80, 0, 0)
    ring(S0.TOM(), M_, (0, 0, 0), .072, .008, (PI / 2, 0, 0))
    for i in range(3):
        hb(S0.TOM(), M_, (0, 0, .028 - .028 * i), (.040, .008, .007), bevel=.002)
    keylight(1.2, (0, 2.8, 1.2))

    def anim(t, lt, u):
        hit = seg(u, .02, .12)
        off = seg(u, .16, .30)
        if off <= 0:
            st.location, st.rotation_euler, st.scale = l3((.10, 2.0, 1.5), (0, -.52, 1.265), hit ** 2), (PI / 2, 0, .1), (1.5,) * 3
        else:
            st.location, st.rotation_euler, st.scale = l3((0, -.52, 1.265), (.50, 2.70, 1.18), ease(off)), (lerp(PI / 2, .5, off), .3 * off, 0), (lerp(1.5, .95, off),) * 3
        M_.scale = ((1.12,) * 3 if u > .13 else (.0001,) * 3)
        bl = seg(u, .55, .65) * (1 - seg(u, .80, .88))
        p.put(t, (.82, 3.35, 0), -.25, look=(-.7, -.1 - .5 * bl), wide=.45, blink=lt - 1.9, brow=-.6, wing=.35 * ease(off), fwd=1.2, lift=.25, jaw=.35 * bl, nod=.25 * bl, turn=-.2, step=None)
        z.location = (-1.15, 3.4, 0)
        zi(T, t, z, (.08, -.30, 1.50, .1, .9), (-.24, -.26, 1.0, -.1, .1), 1, yaw=.45, brows=.9, blink=lt - .8)
        bu(T, t, lt, b, -.12, 2.35, .08, look=(.15 * math.sin(3 * t), .95), wide=1.25, brow=1., tilt=.10 * math.sin(2.4 * t), arms=(1.7, 2.3 + .15 * math.sin(7 * t)), blink=lt - 1.3)
        dolly(seg(u, .12, 1), (0, -.65, 1.28), (-.10, .25, 1.30), (0, 3., 1.25), (.05, 3., 1.18), 25, (0, -.05))
        return {}
    return anim
