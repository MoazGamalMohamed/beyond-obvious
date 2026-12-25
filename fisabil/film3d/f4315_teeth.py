"""FILM 43, scene 15: the missing page.

Lines: 0 B teeth?! what do they have to do with the fine? | 1 Z in my bones and teeth there is calcium... that was once in the rocks! | 2 B that means... the lost pages are in you?! | 3 Z and perhaps in everyone who is watching us now! | 4 B Mr Paper! I found them! Ziad... show him your teeth! | 5 Z nothing was lost, Burghi... it was only written in another place. | 6 B he is tearing up the fine! he who hates tearing! | 7 Z and you, Burghi... do not borrow a book heavier than you! | 8 Z follow us. in the next film, an island screamed... and they heard it from the other side of the ocean!"""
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
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_ask)), dict(t0=w(1) - .3, f=live(s_xray)), dict(t0=w(2) - .3, f=live(s_inside)), dict(t0=w(3) - .3, f=live(s_hall)),
            dict(t0=w(4) - .3, f=live(s_smile)), dict(t0=w(5) - .3, f=live(s_written)), dict(t0=w(6) - .3, f=live(s_tear)), dict(t0=w(7) - .3, f=live(s_heavy)),
            dict(t0=w(8) - .3, f=live(s_scream))]


def _tooth(par=None, s=1., es=.35):
    """A clean molar with two roots."""
    E = K.empty("tot", (0, 0, 0), par)
    E.scale = (s,) * 3
    m = K.pbr("s_tt%d" % int(es * 100), (.76, .68, .46), .12, coat=1., emit=(1, .80, .44), es=es)
    ball(m, E, (0, 0, .05), (.060, .050, .055))
    for q in (-1, 1):
        ball(m, E, (q * .028, 0, .085), (.034, .040, .026))
        K.prim("cone", "tot", m, E, loc=(q * .028, 0, -.035), rot=(PI, 0, 0), radius1=.028, radius2=.006, depth=.11, vertices=20)
    return E


def _bones(par=None, m=None):
    """A friendly skeleton chart: 1.7 high, flat, round ends. Returns the empty."""
    E = K.empty("bon", (0, 0, 0), par)
    m = m or K.pbr("s_bon", (.74, .64, .40), .4, coat=.4, emit=(1, .80, .44), es=.35)

    def bone(p, q, r):
        K.tube("bon", [p, ((p[0] + q[0]) / 2, 0, (p[2] + q[2]) / 2), q], r, m, E, [1., .8, 1.])
        for e in (p, q):
            ball(m, E, e, r * 1.55)
    ball(m, E, (0, 0, 1.58), (.105, .035, .125))
    ball(m, E, (0, 0, 1.47), (.065, .030, .055))
    for q in (-1, 1):
        ball(S0.INK(), E, (q * .042, -.034, 1.585), (.028, .010, .032))
    hb(S0.INK(), E, (0, -.034, 1.478), (.045, .006, .004), bevel=0)
    for i in range(9):
        ball(m, E, (0, 0, .92 + .055 * i), (.026, .022, .022))
    for i in range(5):
        w = .155 - .012 * abs(i - 1.5)
        for q in (-1, 1):
            K.tube("bon", [(0, 0, 1.33 - .062 * i), (q * w * .7, -.012, 1.335 - .062 * i), (q * w, 0, 1.29 - .062 * i), (q * w * .72, -.02, 1.245 - .062 * i)], .011, m, E)
    for q in (-1, 1):
        ball(m, E, (q * .070, 0, .89), (.075, .025, .062), (0, q * .5, 0))
        bone((q * .19, 0, 1.34), (q * .27, 0, 1.08), .018)
        bone((q * .27, 0, 1.08), (q * .31, 0, .84), .015)
        for k in range(4):
            ball(m, E, (q * (.292 + .013 * k), 0, .79 - .006 * abs(k - 1.5)), (.006, .006, .030))
        bone((q * .095, 0, .86), (q * .115, 0, .48), .022)
        bone((q * .115, 0, .48), (q * .115, 0, .09), .018)
        ball(m, E, (q * .15, 0, .045), (.060, .020, .022))
    return E


def _ghost(x, y, z=.0):
    """Curtain of the photo cabin."""
    n, m = 60, 24
    X, Z_ = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, m))
    o = K.mesh("cur", np.zeros((n * m, 3)), OK.grid(n, m), K.pbr("s_cur", (.33, .075, .030), .8, bump=.3, bscale=20), None)

    def put(t, w=.7, h=2.2):
        A.put(o, np.stack([x + w * X, y + .05 * np.sin(14 * X + .6 * np.sin(2 * t)), z + h * Z_], -1).reshape(-1, 3))
    return put


def s_ask(S, T):
    """Back in the library; on the lending desk, on a velvet cushion, lies the single tooth under a glass bell; Burghi goes round it, measures it with the long bill, holds the bill against it: numbers here, a tooth there; he scratches his head with the wrong claw."""
    S0.library(1.05)
    hb(S0.WAL(0), None, (0, 3.0, .45), (1.25, .45, .45), bevel=.04)
    hb(ROCK(3), None, (0, 2.98, .92), (1.32, .50, .035), bevel=.012)
    cu = K.pbr("s_vel", (.035, .16, .090), .85, bump=.4, bscale=20, sss=.1)
    ball(cu, None, (0, 2.75, 1.02), (.26, .22, .075))
    for q in (-1, 1):
        for p in (-1, 1):
            ball(O.BRASS(), None, (q * .23, 2.75 + p * .15, 1.0), .022)
    TH = _tooth(None, 1.5, .4)
    BE = K.empty("bel", (0, 2.75, .96))
    g = V.lathe("bel", [(.30, 0), (.30, .28), (.24, .42), (.10, .50), (0, .51)], K.pbr("s_gls", (.75, .80, .66), .03, coat=1., alpha=.16), BE, n=60)
    g.visible_shadow = False
    ring(O.BRASS(), BE, (0, 0, .01), .30, .012)
    ball(O.BRASS(), BE, (0, 0, .54), .030)
    BL = S0.Bill(.12, 90, "bil")
    b = S0.burghi()
    p = Paper(.95)
    S0.pulpit((2.3, 4.7, 0), .9, -.3)
    keylight(1.2, (0, 2.8, 1.2))

    def anim(t, lt, u):
        TH.location = (0, 2.73, 1.22 + .012 * math.sin(2 * t))
        TH.rotation_euler = (0, .05 * math.sin(2 * t), .9 * t)
        a = lerp(-.95, .95, ease(seg(u, .05, .62)))
        x = 1.0 * a
        bu(T, t, lt, b, x, 2.15 + .25 * a * a, -.55 * a, z=0, look=(-.8 * a, .15), wide=lerp(.6, 1.2, seg(u, .62, .7)), brow=lerp(-.4, .8, seg(u, .62, .7)), tilt=.10 * math.sin(2.2 * t), arms=(1.55, lerp(1.55, 2.7 + .12 * math.sin(16 * t), seg(u, .62, .70))), blink=lt - 1.)
        w = .02 * math.sin(4 * t)
        BL.put([(x - .42, 2.00, 1.02), (x - .20, 1.92, 1.0 + w), (x + .10, 1.92, .98 - w), (x + .40, 2.0, 1.02), (x + .62, 2.1, .70), (x + .75, 2.0, .20), (x + 1.1, 1.8, .03), (x + 1.7, 1.7, .02)], side=(0, 0, 1), front=(0, -1, 0))
        p.put(t, (2.2, 4.9, .92), -.45, look=(-.6, -.3), wide=.5, brow=-.4, blink=lt - 1.2, tilt=.12 * math.sin(1.2 * t))
        dolly(u, (.85, -.50, 1.35), (-.65, -.35, 1.55), (.05, 2.7, 1.10), (-.02, 2.7, 1.18), 26, (.05, -.05))
        return {}
    return anim


def s_xray(S, T):
    """Ziad steps behind a glass plate in a brass frame: on it his bones glow, warm as ivory, and copy every movement; he waves, the bones wave; from the striped stone under his feet small lights climb up into the bones, one after the other."""
    S0.library(.72)
    FR = K.empty("frm", (.62, 2.75, 0))
    hb(S0.INK(), FR, (0, .03, 1.02), (.52, .015, .92), bevel=.01)
    hb(K.pbr("s_plt", (.030, .085, .062), .12, coat=1., emit=(.10, .30, .20), es=.25), FR, (0, 0, 1.02), (.50, .012, .90), bevel=.01)
    for q in (-1, 1):
        cyl(O.BRASS(), FR, (q * .56, 0, 1.0), .035, 2.0)
        ball(O.BRASS(), FR, (q * .56, 0, 2.03), .055)
    for zz in (.09, 1.96):
        cyl(O.BRASS(), FR, (0, 0, zz), .030, 1.12, (0, PI / 2, 0))
    BO = _bones(FR)
    BO.location, BO.scale = (0, -.045, .13), (1.02,) * 3
    for i in range(4):
        hb(ROCK((3, 1, 0, 5)[i]), None, (-.05, 2.9, -.12 + .035 * i), (1.75, .75, .018), bevel=.006)
    r = random.Random(4)
    gm = glow("s_ca", (1, .72, .26), 2.2)
    LT = [(ball(gm, None, (0, 0, -9), r.uniform(.008, .018)), r.random(), r.uniform(-.38, .38), r.uniform(0, 6)) for _ in range(90)]
    z = S0.ziad()
    b = S0.burghi()
    keylight(1.05, (0, 2.7, 1.2))

    def anim(t, lt, u):
        wv = ease(seg(u, .10, .20))
        sw = .05 * math.sin(2.2 * t)
        BO.rotation_euler = (0, sw, 0)
        z.location = (-.55, 2.65, .03)
        zi(T, t, z, (.50, -.30, 1.02, .4, .5), (-.44 * wv - .24 * (1 - wv), -.20, 1.05 + (.45 + .06 * math.sin(9 * t)) * wv, -.2 * wv, .8 * wv), 1, yaw=.40, tilt=sw, brows=.8, blink=lt - .8)
        for o, p, x, a in LT:
            f = (p + .42 * lt) % 1
            k = seg(u, .05, .25)
            tx = .62 + x * (.35 + .4 * abs(math.sin(5 * f + a)))
            o.location = (lerp(x * 3.4, tx, min(1, 2.2 * f)), 2.66 - .02, .04 + 1.75 * max(0, f - .15)) if p < k else (0, 0, -9)
        bu(T, t, lt, b, 1.85, 3.0, -.55, look=(-.8, .2), wide=1.2, brow=.9, tilt=.05 * math.sin(3 * t), arms=(1.2, 1.7), blink=lt - 1.3)
        dolly(u, (-.75, -.80, 1.30), (.55, -.60, 1.45), (.20, 2.7, 1.08), (.22, 2.7, 1.15), 26, (-.06, .05))
        return {}
    return anim


def s_inside(S, T):
    """Burghi puts a stethoscope on Ziad's arm and leafs with the other claw through the old book: where the pages are missing, a gap in the shape of Ziad; he pushes Ziad into the gap: fits exactly."""
    S0.library(1.1)
    # the giant book stands open: left page printed, right page with a gap like a person
    PG = K.empty("gbk", (.25, 3.9, 0))
    hb(S0.LEATHER(), PG, (0, .10, 1.10), (2.05, .05, 1.12), bevel=.03)
    for q in (-1, 1):
        for j in range(5):
            hb(ROCK((3, 1, 0, 5, 2)[j]), PG, (q * 1.0, .045 - .016 * j, 1.10), (.96 - .012 * j, .008, 1.05 - .010 * j), bevel=.004)
    pm = S0.CREAM()
    hb(pm, PG, (-1.0, -.030, 1.10), (.90, .006, .99), bevel=.004)
    r = random.Random(4)
    for i in range(13):
        zz = 1.90 - .125 * i
        for x0, w in ((-1.42, r.uniform(.28, .35)), (-.60, r.uniform(.24, .33))):
            hb(S0.INK(), PG, (x0, -.040, zz), (w, .003, .012), bevel=0)
    # right page: outline of Ziad cut out (dark hole)
    dk = mat("s_hol", (.030, .016, .008), .9)
    hb(pm, PG, (1.0, -.030, 1.10), (.90, .006, .99), bevel=.004)
    SH = K.empty("hol", (1.0, -.040, .16), PG)
    for loc, sc in (((0, 0, 1.52), (.135, .003, .165)), ((0, 0, 1.12), (.20, .003, .27)), ((0, 0, .92), (.155, .003, .16))):
        ball(dk, SH, loc, sc)
    for q in (-1, 1):
        K.tube("hol", [(q * .13, .008, 1.27), (q * .34, .008, 1.12), (q * .52, .008, .98)], .060, dk, SH, [1.1, .9, .7]).scale = (1, .05, 1)
        K.tube("hol", [(q * .075, .008, .90), (q * .095, .008, .45), (q * .10, .008, .02)], .080, dk, SH, [1.1, .9, .8]).scale = (1, .05, 1)
    b, z = S0.burghi(), S0.ziad()
    TB = K.tube("ste", [(0, 0, 0)] * 10, .013, S0.INK(), None)
    CP = cyl(O.BRASS(), None, (0, 0, -9), .045, .022, (PI / 2, 0, 0))
    keylight(1.25, (0, 2.8, 1.2))

    def anim(t, lt, u):
        go = ease(seg(u, .46, .72))
        x, y = lerp(-.62, 1.25, go), lerp(2.75, 3.62, go)
        z.location = (x, y, lerp(0, .12, go) + .03 * abs(math.sin(9 * go * PI)) * (go < 1))
        o_ = ease(seg(u, .66, .78))
        zi(T, t, z, (lerp(.42, .50, o_), lerp(-.30, -.10, o_), lerp(1.05, .98, o_), .4, .1), (lerp(-.24, -.50, o_), lerp(-.28, -.10, o_), lerp(1.05, .98, o_), -.1, .1), 1, yaw=lerp(.4, 0, o_), brows=.9, lean=-.10 * math.sin(PI * go), blink=lt - .9)
        bx = lerp(.28, .30, go)
        bu(T, t, lt, b, bx, lerp(2.55, 2.70, go), lerp(-1.0, -2.2, go) if go < 1 else lerp(-2.2, -.25, ease(seg(u, .74, .82))), look=(-.6 * (1 - go) + .5 * go, .2), wide=lerp(.8, 1.4, seg(u, .74, .80)), brow=lerp(-.3, 1.1, seg(u, .74, .80)), tilt=.05 * math.sin(6 * t), arms=(1.6, 1.5 + .6 * go), blink=lt - 1.)
        if go < .02:
            q0, q1 = Vector((bx - .10, 2.35, 1.12)), Vector((-.24, 2.46, 1.05))
            A.pts(TB, [tuple(q0.lerp(q1, f) + Vector((0, 0, -.35 * math.sin(PI * f)))) for f in np.linspace(0, 1, 10)])
            CP.location = q1
        else:
            A.pts(TB, [(0, 0, -9)] * 10)
            CP.location = (0, 0, -9)
        dolly(u, (.95, -.95, 1.35), (-.20, -.65, 1.45), (-.05, 3.2, 1.15), (.45, 3.4, 1.12), 24, (.06, -.05))
        return {}
    return anim


def s_hall(S, T):
    """Ziad leans out of the picture, as if out of a window: before him sits a whole cinema of people seen from behind... no, from the front: they grin, and in every grin a small golden light; the beam of the projector is full of glittering chalk."""
    P.air("hot43", .9)
    r = random.Random(8)
    st = K.pbr("s_sea", (.30, .070, .030), .7, bump=.3, bscale=14)
    FK = []
    KD = ("captain", "lady", "clerk1", "expert1", "mason", "curator", "clerk2", "sailor", "lady", "officer", "expert1")
    k = 0
    for row in range(3):
        y, zz, n = 4.1 + 1.05 * row, .0 + .42 * row, (3, 4, 4)[row]
        hb(S0.WAL(0), None, (0, y + .1, zz / 2 - .05), (4.6, .52, zz / 2 + .05), bevel=.01)
        for i in range(n):
            x = (i - (n - 1) / 2) * (1.05 if n == 4 else 1.12) + .35
            hb(st, None, (x, y + .28, zz + .55), (.40, .09, .52), bevel=.08)
            f = Z.folk(KD[k % len(KD)], (x, y, zz - .06), 0, .92)
            FK.append((f, k))
            for q in (-1, 1):
                hb(st, None, (x + q * .46, y - .05, zz + .45), (.055, .30, .07), bevel=.03)
            k += 1
    LG = [[ball(glow("s_gt", (1, .80, .40), 3.2), f.H, (.026 * (j - 1), -.36, -.10), (.012, .008, .014)) for j in range(3)] for f, i in FK]
    bm = K.mesh("bem", [(-.05, 9.4, 3.6), (.05, 9.4, 3.6), (2.6, -1.0, 2.9), (-2.6, -1.0, 2.9), (0, 9.4, 3.52), (0, -1.0, 1.6)], [(0, 1, 2, 3), (0, 4, 5, 3), (1, 4, 5, 2)], K.pbr("s_bem", (.85, .75, .45), 1., alpha=.045, emit=(1, .86, .52), es=.5), None, smooth=False)
    bm.visible_shadow = False
    cyl(S0.INK(), None, (0, 9.6, 3.6), .20, .5, (PI / 2, 0, 0))
    ball(glow("s_prj", (1, .82, .50), 9.), None, (0, 9.3, 3.58), .10)
    DU = [(ball(glow("s_ca", (1, .72, .26), 1.6), None, (0, 0, -9), r.uniform(.005, .012)), r.uniform(-1, 1), r.uniform(1.6, 8.5), r.random()) for _ in range(120)]
    z = S0.ziad()
    keylight(1.1, (0, 3.2, 1.2))

    def anim(t, lt, u):
        for (f, i), L in zip(FK, LG):
            on = seg(u, .25 + .045 * i, .32 + .045 * i)
            f.pose(t + i, look=(-.2 + .3 * math.sin(t + i), .0), wide=.8 + .3 * on, brow=.3 + .5 * on, yaw=.12 * math.sin(.9 * t + i), nod=.05 * math.sin(3 * t + i), tilt=.06 * math.sin(1.3 * t + 2 * i), lean=0, talk=.9 * on, blink=(t + .8 * i) % 3.2 - 1, a=(.30, -.30, .62), b=(-.30, -.30, .62), bob=.01)
            for o in L:
                o.scale = tuple(q * max(.001, on) for q in (.012, .008, .014))
        for o, x, y, p in DU:
            w = (9.4 - y) / 10.4
            o.location = (2.4 * x * w + .06 * math.sin(t + 9 * p), y, 3.5 - (.7 + 1.1 * p) * w + .05 * math.sin(1.2 * t + 7 * p))
        z.location = (-.98, 2.35, 0)
        zi(T, t, z, (.44, -.56, 1.36 + .02 * math.sin(3 * t), .2, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.12, lean=.06, brows=.9, blink=lt - .8)
        dolly(u, (.55, -.75, 1.35), (-.35, -.45, 1.55), (.05, 3.2, 1.22), (.10, 3.2, 1.30), 25, (.05, -.05))
        return {}
    return anim


def s_smile(S, T):
    """Burghi drags Ziad by the sleeve before the pulpit; the condor bends down with his magnifying monocle, closer, closer; Ziad smiles as wide as he can; a flash of light: the page number is found; the condor's feathers stand up."""
    S0.library(1.05)
    S0.pulpit((.75, 4.1, 0), 1.0, -.10)
    p = Paper(1.1)
    MG = K.empty("mag", (0, 0, 0))
    ring(O.BRASS(), MG, (0, 0, 0), .20, .020, (PI / 2, 0, 0))
    GL_ = cyl(K.pbr("s_gls", (.75, .80, .66), .02, coat=1., alpha=.035), MG, (0, 0, 0), .195, .010, (PI / 2, 0, 0))
    GL_.visible_shadow = False
    cyl(S0.WAL(0), MG, (.20, 0, .20), .020, .24, (0, PI / 4, 0))
    b, z = S0.burghi(), S0.ziad()
    TW = K.empty("twk", (0, 0, 0))
    gm = glow("s_twk", (1, .86, .50), 5.)
    for i in range(4):
        K.prim("cone", "twk", gm, TW, loc=(.09 * math.sin(i * PI / 2), 0, .09 * math.cos(i * PI / 2)), rot=(0, i * PI / 2, 0), radius1=.018, radius2=.001, depth=.18, vertices=8)
    FE = [(K.mesh("fth", [(0, 0, -.10), (.028, 0, 0), (0, 0, .12), (-.028, 0, 0)], [(0, 1, 2, 3)], S0.FEAT(), None), i / 14, 2.4 * i) for i in range(14)]
    LL = K.light("POINT", (-.15, 2.2, 1.55), .1, (1, .84, .50), .10)
    LL.visible_glossy = False
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        dr = ease(seg(u, .02, .30))
        x = lerp(-1.75, -.30, dr)
        z.location = (x, 2.85, .03 * abs(math.sin(8 * PI * dr)) * (dr < 1))
        sm = seg(u, .56, .62)
        zi(T, t, z, (lerp(.46, .30, sm), -.30, lerp(1.10, 1.02, sm), .3, .2), (-.24, -.28, 1.05, -.1, .1), 1, yaw=lerp(.5, .15, sm), pitch=-.12 * sm, lean=lerp(-.10, -.05, dr), brows=.9, blink=lt - .8)
        bu(T, t, lt, b, x + .78, 2.55, lerp(1.2, -.35, seg(u, .30, .40)), z=.0, look=(-.4, .5), wide=1.3, brow=1., tilt=.08 * math.sin(6 * t), arms=(1.55, 2.4 + .15 * math.sin(11 * t)), blink=lt - 1.)
        bd = ease(seg(u, .30, .56))
        fl = seg(u, .62, .64) * (1 - seg(u, .68, .80))
        p.put(t, (.55, 4.45, 1.02 + .06 * fl), -.15, head=(-.50 * bd, -.62 * bd, -.30 * bd), look=(-.4, -.6), wide=lerp(.6, 1.5, seg(u, .62, .66)), brow=lerp(-.5, 1.1, seg(u, .62, .66)), blink=lt - 1.1, puff=seg(u, .62, .68), jaw=.6 * seg(u, .62, .68))
        MG.location = Vector((1.6, 3.2, 1.9)).lerp(Vector((x + .06, 2.40, 1.52)), bd)
        MG.rotation_euler = (0, .06 * math.sin(3 * t), 0)
        k = seg(u, .60, .64) * (1 - .55 * seg(u, .70, 1))
        TW.location, TW.scale = (x + .04, 2.32, 1.50), (max(.001, 1.2 * k),) * 3
        TW.rotation_euler = (0, 1.5 * t, 0)
        LL.data.energy = .1 + 26 * k
        for o, q, a in FE:
            f = seg(u, .62 + .06 * q, 1.02 + .1 * q)
            o.location = (.55 + .9 * f * math.cos(a), 3.7 + .3 * math.sin(a), 1.9 + .5 * f - 1.3 * f * f + .1 * math.sin(6 * f + a)) if f > 0 else (0, 0, -9)
            o.rotation_euler = (.4 * math.sin(5 * f + a), 1.2 * math.sin(6 * f + a), a)
        dolly(u, (-.95, -.55, 1.30), (.10, -.10, 1.55), (-.10, 3.1, 1.22), (.0, 3.1, 1.45), 25, (-.06, .05))
        return {}
    return anim


def s_written(S, T):
    """One slow flight: over a shell, over a white cliff, over a feather, over an egg, over a mountain top, over a child's drawing of a smile: over all of them runs the same line of golden writing without a break; at its end Ziad with the pen."""
    P.air("dawn43", 1.2)
    n, m = 150, 90
    x, y = np.meshgrid(np.linspace(-9, 9, n), np.linspace(-3, 24, m))
    K.mesh("fld", np.stack([x, y, -.08 + .05 * np.sin(1.1 * x + .5 * y) + np.clip((y - 7) / 8, 0, 1) * (.5 + .8 * np.sin(.6 * x + 1) * np.cos(.35 * y))], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("s_wfd", (.40, .27, .085), .95, bump=.8, bscale=12, col2=(.20, .24, .075), cscale=.8), None)
    # stations left to right
    nac = K.pbr("s_nac2", (.55, .25, .10), .12, coat=1., col2=(.70, .42, .19), cscale=3., sss=.2)
    aa = np.linspace(0, 15, 90)
    K.tube("shl", [(-2.45 + .42 * math.exp(-.12 * a) * math.cos(a), 3.5 + .1 * a / 15, .52 + .42 * math.exp(-.12 * a) * math.sin(a)) for a in aa], .22, nac, None, [math.exp(-.12 * a) for a in aa])
    for i in range(5):                                                                    # the chalk cliff
        hb(K.pbr("s_chk", (.70, .64, .46), .9, bump=.6, bscale=6), None, (-1.35 + .06 * math.sin(3 * i), 4.0, .14 + .26 * i), (.46 - .03 * i, .42, .135), bevel=.05)
    ball(K.pbr("s_egg", (.72, .58, .34), .35, coat=.4, bump=.2, bscale=30, col2=(.60, .42, .20), cscale=5.), None, (-.28, 3.4, .42), (.32, .32, .44))
    K.prim("cone", "mtn", ROCK(3), None, loc=(.80, 4.6, .80), radius1=.95, radius2=.06, depth=1.75, vertices=9)
    K.prim("cone", "mtn", S0.CREAM(), None, loc=(.80, 4.6, 1.52), radius1=.23, radius2=.05, depth=.36, vertices=9)
    PT = [(-3.6, 3.0, .35), (-2.85, 3.1, .95), (-2.35, 3.15, .62), (-1.95, 3.3, .95), (-1.65, 3.5, 1.30), (-1.15, 3.5, 1.18), (-.75, 3.15, .72), (-.35, 3.02, .55), (.05, 3.02, .62), (.35, 3.5, 1.05), (.78, 3.80, 1.42), (1.15, 3.4, 1.10), (1.45, 2.75, 1.05), (1.62, 2.45, 1.12)]
    PT = [Vector(p) for p in PT]

    def cr(f):
        f = max(0, min(.9999, f)) * (len(PT) - 3) + 1
        i = min(int(f), len(PT) - 3)
        g = f - i
        a, b_, c, d = PT[i - 1], PT[i], PT[i + 1], PT[i + 2]
        return .5 * (2 * b_ + (c - a) * g + (2 * a - 5 * b_ + 4 * c - d) * g * g + (3 * b_ - a - 3 * c + d) * g ** 3)
    N = 420
    FU = []
    for i in range(N):                                                                    # a line of loops like handwriting
        f = i / (N - 1)
        c = cr(f)
        w = 2 * PI * 34 * f
        h = .055 * (1 + .6 * math.sin(11 * f * PI) * math.sin(5 * f * PI + 1))
        FU.append((c.x + .035 * math.sin(w) * 1.2, c.y - .02, c.z + h * math.cos(w)))
    LN = K.tube("wri", [FU[0]] * N, .0095, glow("s_wri", (1, .66, .18), 1.8), None)
    PN = K.empty("pen", (0, 0, 0))
    cyl(S0.WAL(0), PN, (0, 0, .20), .016, .26)
    K.prim("cone", "pen", O.BRASS(), PN, loc=(0, 0, .035), rot=(PI, 0, 0), radius1=.016, radius2=.002, depth=.07, vertices=16)
    z = S0.ziad()
    keylight(1.3, (0, 3, 1.1))

    def anim(t, lt, u):
        g = .06 + .94 * seg(u, .0, .86)
        k = max(2, int(g * (N - 1)))
        A.pts(LN, FU[:k] + [FU[k - 1]] * (N - k))
        PN.location = FU[k - 1]
        PN.rotation_euler = (.35, .55 + .1 * math.sin(30 * t) * (g < 1), 0)
        z.location = (2.08, 2.85, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.42, -.46, 1.20 + .02 * math.sin(5 * t), -.2, .3), 1, yaw=-.35, brows=.7, blink=lt - .8)
        dolly(u, (-2.3, -.30, 1.05), (1.15, -.55, 1.45), (-1.9, 3.5, .78), (.95, 3.4, 1.08), 27, (-.06, .05))
        return {}
    return anim


def s_tear(S, T):
    """The condor takes the long bill in his beak and tears it with relish: ratsch, ratsch; he throws the pieces into the air like confetti, dances from one foot to the other on his pulpit; all the suspects dance behind the shelves; Burghi stands in the paper snow with his mouth open."""
    S0.library(1.15)
    S0.pulpit((.55, 3.9, 0), 1.05, -.10)
    p = Paper(1.1)
    r = random.Random(4)
    CF = [(K.mesh("cnf", [(-w, 0, -h), (w, 0, -h), (w * .7, 0, h), (-w, 0, h * .8)], [(0, 1, 2, 3)], S0.CREAM() if i % 3 else ROCK((0, 3, 1)[i // 3 % 3]), None, smooth=False), r.random(), r.uniform(-2.8, 2.8), r.uniform(1.6, 4.6), r.uniform(0, 6)) for i in range(120) for w, h in ((r.uniform(.03, .06), r.uniform(.03, .05)),)]
    B1, B2 = S0.Bill(.12, 50, "bi1"), S0.Bill(.12, 50, "bi2")
    rv, ic, cl, ho = River(.17), S0.Ice((0, 0, 0), .85), S0.Cliff((0, 0, 0), .85), S0.Heat((0, 0, 0), .95)
    b = S0.burghi()
    keylight(1.25, (0, 2.9, 1.3))

    def anim(t, lt, u):
        hop = abs(math.sin(5 * lt))
        sd = math.sin(5 * lt)
        p.put(t, (.45, 4.2, 1.07 + .10 * hop), -.15 + .3 * sd, look=(.3 * sd, .2), wide=.9, brow=1., jaw=.5 * hop, wing=.7 + .5 * sd, wing2=.7 - .5 * sd, lift=.4 * hop, tilt=.20 * sd, blink=lt - 1.1)
        tr = seg(u, .10, .16) + seg(u, .24, .30)
        for q, B in ((-1, B1), (1, B2)):
            x0 = .45 + q * (.04 + .22 * tr)
            zt = 2.45 - .1 * tr
            if u < .34:
                B.put([(x0, 3.55, zt), (x0 + q * .14, 3.45, zt - .1), (x0 + q * .30, 3.45, zt - .45), (x0 + q * .42, 3.4, zt - .85 + .05 * math.sin(6 * t)), (x0 + q * .60, 3.4, zt - 1.2)], side=(0, 0, 1), front=(0, -1, 0))
            else:
                B.put([(0, 0, -9), (.1, 0, -9), (.2, 0, -9)], side=(0, 0, 1), front=(0, -1, 0))
        on = seg(u, .12, .34)
        for o, q, x, y, a in CF:
            f = (q + .32 * lt) % 1
            o.location = (x + .25 * math.sin(3 * t + a), y, 3.4 * (1 - f)) if q < on else (0, 0, -9)
            o.rotation_euler = (4 * t + a, 3 * t + 2 * a, a)
        al = lambda i: .16 * abs(math.sin(5 * lt + .9 * i))
        ic.put(t, (-1.70, 4.7, al(1)), .25, look=(.5, .2), wide=.9, brow=.9, blink=lt - .8, tilt=.18 * math.sin(5 * lt + 1))
        cl.put(t, (-2.75, 4.4, al(2)), .35, look=(.5, .2), wide=.9, brow=.7, blink=lt - 1.2, jaw=.6 * hop, tilt=.10 * math.sin(5 * lt + 2))
        ho.put(t, (2.25, 4.6, al(3)), -.35, look=(-.5, .2), wide=.9, brow=.9, blink=lt - .7, jaw=.6, h=1.1 + .15 * sd, w=1 - .08 * sd)
        w = .14 * sd
        rv.put(t, [(2.6, 3.6, .05), (2.45, 3.4, .10), (2.2, 3.3, .4), (2.15 + w, 3.3, .8), (2.10 - w, 3.25, 1.1), (2.10 + .5 * w, 3.15, 1.42)], look=(-.5, .2), wide=.9, brow=.9, yaw=-.3, blink=lt - 1.)
        bu(T, t, lt, b, -.95, 2.55, .45, look=(.6, .6), wide=1.45, brow=1.1, tilt=.06 * math.sin(3 * t), arms=(1.9, 1.9), blink=lt - 1.)
        dolly(u, (-.95, -.95, 1.45), (.60, -1.05, 1.65), (0, 3.5, 1.35), (.05, 3.5, 1.40), 22, (-.07, .06))
        return {}
    return anim


def s_heavy(S, T):
    """The big book goes home: the condor alone, with one wing, pushes it on to the shelf: like nothing; Burghi wants to borrow the next one, even bigger; Ziad pulls out from behind his back a tiny one, as big as a stamp; Burghi takes it with both claws, sinks to the ground under it."""
    S0.library(1.1)
    E = K.empty("bbk", (0, 0, 0))
    hb(S0.LEATHER(), E, (0, 0, .95), (.62, .30, .95), bevel=.05)
    for j in range(7):
        hb(ROCK((3, 1, 0, 5, 2, 4, 6)[j]), E, (.045, -.24 + .080 * j, .95), (.60, .036, .90), bevel=.01)
    for zz in (.35, 1.55):
        hb(O.BRASS(), E, (-.03, 0, zz), (.615, .315, .05), bevel=.01)
    KB = K.empty("kbk", (0, 0, 0))
    hb(S0.TOM(), KB, (0, 0, 0), (.055, .020, .070), bevel=.006)
    hb(S0.CREAM(), KB, (.006, 0, 0), (.052, .014, .064), bevel=.002)
    ball(O.BRASS(), KB, (0, -.021, .01), (.016, .004, .016))
    p = Paper(1.05)
    b, z = S0.burghi(), S0.ziad()
    r = random.Random(4)
    PF = [(ball(frost.PUFF(.22), None, (0, 0, -9), .1), 2 * PI * i / 14) for i in range(14)]
    keylight(1.25, (0, 2.7, 1.2))

    def anim(t, lt, u):
        go = ease(seg(u, .0, .30))
        E.location = (lerp(1.05, 2.15, go), 4.3, .02 * abs(math.sin(20 * go)))
        E.rotation_euler = (0, .04 * math.sin(PI * go), -.10)
        p.put(t, (lerp(.25, 1.25, go), 4.05, 0), .9 - .9 * seg(u, .32, .42), look=(.3, -.2), wide=.6, brow=.6, blink=lt - 1.1, wing2=1.1 * (1 - seg(u, .30, .36)), step=6 * go)
        gv = ease(seg(u, .34, .50))
        hd = Vector((-.95 + .44, 2.42, 1.18))
        sk = ease(seg(u, .60, .72)) ** 2
        bu(T, t, lt, b, .42, 2.55, lerp(.7, -.55, seg(u, .28, .38)), look=(-.5, lerp(.4, -.7, sk)), wide=lerp(.9, 1.4, sk), brow=lerp(.7, 1.2, sk), tilt=.04 * math.sin(4 * t) + .05 * sk * math.sin(26 * t), nod=.55 * sk, arms=(lerp(1.6, .55, sk), lerp(1.6, .55, sk)), blink=lt - 1.)
        z.location = (-.95, 2.75, 0)
        rt = seg(u, .58, .66)
        zi(T, t, z, (lerp(.22, .44, gv) * (1 - rt) + .34 * rt, lerp(.10, -.36, gv) * (1 - rt) - .26 * rt, lerp(1.0, 1.18, gv), .3, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.35, brows=.9, tilt=.05 * rt, blink=lt - .8)
        k = ease(seg(u, .54, .60))
        q = hd if k < .01 else hd.lerp(Vector((.38, 2.14, 1.02)), k)
        q = Vector(q)
        q.z = lerp(q.z, .30, sk)
        KB.location = q if u > .36 else (0, 0, -9)
        KB.rotation_euler = (0, .15 * math.sin(3 * t) * (1 - sk), .2)
        for o, a in PF:
            f = seg(u, .70, .88)
            o.location = (.40 + (.2 + .8 * f) * math.cos(a), 2.4 + (.2 + .7 * f) * math.sin(a), .08 + .15 * f) if 0 < f < 1 else (0, 0, -9)
            o.scale = (.17 * math.sin(PI * f) + .001,) * 3
        dolly(u, (-.65, -.80, 1.40), (.35, -.55, 1.35), (.10, 3., 1.12), (-.12, 2.9, 1.02), 25, (-.05, .05))
        return {}
    return anim


def s_scream(S, T):
    """Night sea, orange sky; far out a small island; it draws breath, swells... and screams: rings run over the water, lift Ziad and Burghi's boat, run past the camera; Burghi holds his ears; on the horizon the glow grows."""
    P.air("dawn43", .85)
    n, m = 150, 170
    x, y = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, m) ** 1.7)
    Y_ = -3 + 43 * y
    X_ = x * (6 + 26 * y)
    wa = K.mesh("wat", np.zeros((n * m, 3)), OK.grid(n, m), K.pbr("s_nsea", (.030, .115, .115), .07, coat=1., bump=.25, bscale=5, col2=(.055, .19, .165), cscale=1.4), None)
    IS = K.empty("isl", (6.2, 17., -.2))
    V.lathe("isl", [(3.6, 0), (2.9, .35), (2.0, .95), (1.2, 2.0), (.72, 2.9), (.55, 3.15), (.35, 2.8), (0, 2.6)], K.pbr("s_isl", (.050, .034, .022), .9, bump=1.2, bscale=5, col2=(.13, .062, .028), cscale=1.4), IS, n=90, wave=.06, k=9)
    lv = glow("s_lav", (1, .30, .05), 2.2)
    ball(lv, IS, (0, 0, 2.85), (.50, .50, .10))
    for i in range(6):
        a = -PI / 2 + (i - 2.5) * .42
        K.tube("lav", [(.55 * math.cos(a), .55 * math.sin(a), 3.12), (.95 * math.cos(a + .1), .95 * math.sin(a + .1), 2.45), (1.45 * math.cos(a), 1.45 * math.sin(a), 1.75), (2.2 * math.cos(a + .08), 2.2 * math.sin(a + .08), .95 - .1 * (i % 2))], .055, lv, IS, [1.2, 1, .8, .3])
    EY = S0.Eyes(IS, (0, -1.75, 1.75), 9.5, gap=.115, brow=K.pbr("s_ibr", (.030, .020, .014), .9))
    MO = ball(glow("s_mou", (1, .32, .06), 1.1), IS, (0, -2.25, .85), (.3, .1, .1))
    r = random.Random(4)
    SM = [(ball(K.pbr("s_smk%d" % (i % 2), ((.19, .11, .062), (.30, .16, .080))[i % 2], 1., bump=.6, bscale=3), None, (0, 0, -9), 1), i / 26, 2.4 * i) for i in range(26)]
    RG = [ring(K.pbr("s_wav", (1, .80, .45), .5, alpha=.35, emit=(1, .66, .28), es=.7), None, (0, 0, -9), 1., .022) for _ in range(6)]
    LL = K.light("POINT", (5.9, 14.0, 4.2), 100, (1, .42, .12), .8)
    LL.visible_glossy = False
    import lake
    BT = lake.rowboat((0, 0, 0), 0, 1.0, (.30, .14, .05))
    b, z = S0.burghi(), S0.ziad()
    keylight(1.15, (0, 2.8, 1.2))

    def anim(t, lt, u):
        c = .30
        br = ease(seg(u, .08, c - .03)) * (1 - ease(seg(u, c, c + .05)))
        sc = seg(u, c, c + .05)
        d = max(0, (u - c)) * lt / max(u, 1e-6)
        rr_ = [7.5 * max(0, d - .55 * i) for i in range(6)]

        def h(xx, yy):
            R_ = np.hypot(xx - 6.2, yy - 17.)
            w = .05 * np.sin(1.3 * xx + 1.7 * t) + .05 * np.sin(.9 * yy - 1.4 * t + .5 * xx)
            for q in rr_:
                if q > 0:
                    w = w + .20 * np.exp(-((R_ - 3 - q) / .55) ** 2)
            return w
        A.put(wa, np.stack([X_, Y_, -.10 + h(X_, Y_)], -1).reshape(-1, 3))
        IS.scale = (1 + .05 * br - .02 * sc, 1 + .05 * br, 1 + .13 * br + .02 * sc * math.sin(40 * t))
        EY.put((-.1, -.1), lerp(.7, 1.3, br) if sc < .5 else .25, lt - .6 if sc < .5 else 9, lerp(.5, 1.1, br) if sc < .5 else -1.1)
        MO.scale = (.30 + .55 * sc - .12 * br, .12, .07 + .62 * sc * (1 + .08 * math.sin(38 * t)))
        for o, q in zip(RG, rr_):
            o.location = (6.2, 15.5, 1.6) if q > .1 else (0, 0, -9)
            o.scale = (max(.01, q * .9),) * 3
            o.rotation_euler = (PI / 2, 0, 0)
        for o, p, a in SM:
            f = (p + .16 * lt) % 1
            k = .35 + .65 * sc
            q = (.30 + 2.6 * f ** 1.4) * k
            o.location = (6.2 + .8 * q * math.cos(a), 17.3 + .5 * q * math.sin(a), 3.0 + 6.5 * f * k)
            s = (.35 + 1.15 * f) * k + .05
            o.scale = (s, s, s * .85)
            o.rotation_euler = (a, .3 * t, 0)
        LL.data.energy = 120 + 900 * sc * (.8 + .2 * math.sin(23 * t))
        hb_ = float(h(np.array(-.25), np.array(3.0)))
        h2 = float(h(np.array(-.25), np.array(3.9)))
        BT.location, BT.rotation_euler = (-.30, 3.0, -.02 + hb_), (.8 * (h2 - hb_), .05 * math.sin(1.5 * t), .10)
        z.location = (-.85, 3.05, .06 + hb_)
        zi(T, t, z, (.42, -.34, 1.20, .3, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.10, brows=.8, tilt=.03 * math.sin(1.5 * t), blink=lt - .8)
        bu(T, t, lt, b, .25, 3.05, lerp(PI - .5, .25, ease(seg(u, .36, .48))), z=.08 + hb_, look=(.2, .2), wide=lerp(.8, 1.45, sc), brow=lerp(.4, 1.2, sc), tilt=.05 * math.sin(30 * t) * sc, arms=(lerp(1., 2.75, ease(seg(u, .36, .46))),) * 2, blink=lt - 1.)
        ho_ = .02 * math.sin(44 * t) * sc * (1 - seg(u, .5, .8))
        dolly(u, (-.95, -1.10 , 1.25 + ho_), (.25, -1.35, 1.55 + ho_), (.10, 4., 1.35), (.35, 4., 1.55), 25, (-.05, .05))
        return {}
    return anim
