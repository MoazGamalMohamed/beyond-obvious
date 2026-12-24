"""FILM 43, scene 10: the wall that walks.

Lines: 0 Z eight hundred million years ago... and all the continents were stuck together! | 1 B a family in one bed! then they quarrelled over the blanket! | 2 Z then it split... and a wall rose that reaches two kilometres! | 3 B a wall without a door! and how long did it stay standing? | 4 Z about two hundred million years! and it crumbles... and steps back! | 5 B and it eats the pages! and how much has this glutton eaten? | 6 Z near the edge... about eight kilometres! | 7 B he is the culprit! case closed! good night! | 8 Z don't close it! a question is left: who raised the land in the first place?"""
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
SOURCES = [(0, 0, "Earth.com"), (2, 2, "Earth.com"), (4, 4, "Earth.com"), (6, 6, "Earth.com")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_bed)), dict(t0=w(1) - .3, f=live(s_blanket)), dict(t0=w(2) - .3, f=live(s_split)), dict(t0=w(3) - .3, f=live(s_door)),
            dict(t0=w(4) - .3, f=live(s_walk)), dict(t0=w(5) - .3, f=live(s_eats)), dict(t0=w(6) - .3, f=live(s_scale)), dict(t0=w(7) - .3, f=live(s_closed)),
            dict(t0=w(8) - .3, f=live(s_under))]


def _land(i, s=1., par=None):
    """A continent as a sleeper: a thick cushion of land with a coast of its own, trees, eyes. Returns (E, Eyes)."""
    r = np.random.default_rng(i + 20)
    p = r.uniform(0, 6, 4)
    n = 90
    a = np.linspace(0, 2 * PI, n, endpoint=False)
    q = .42 * (1 + .16 * np.sin(2 * a + p[0]) + .11 * np.sin(3 * a + p[1]) + .06 * np.sin(5 * a + p[2]) + .035 * np.sin(9 * a + p[3]))
    E = K.empty("lnd", (0, 0, 0), par)
    E.scale = (s,) * 3
    prof = [(.0, 0), (.96, 0), (1.0, .02), (1.0, .055)], [(1.01, .055), (1.02, .075), (1.0, .11)], [(1.0, .11), (.99, .13), (.93, .165), (.6, .19), (.0, .20)]
    top = K.pbr("s_ld%d" % (i % 5), ((.10, .19, .055), (.44, .30, .10), (.20, .23, .075), (.38, .17, .060), (.07, .17, .080))[i % 5], .9, bump=1., bscale=14, col2=((.17, .25, .07), (.56, .40, .16), (.28, .29, .10), (.46, .25, .10), (.12, .22, .10))[i % 5], cscale=5.)
    for pr, m in zip(prof, (SCHIST(i), ROCK(i + 1), top)):
        v = [(rr * q[j] * math.cos(a[j]), rr * q[j] * math.sin(a[j]) * .82, zz) for rr, zz in pr for j in range(n)]
        F = [(k * n + j, k * n + (j + 1) % n, (k + 1) * n + (j + 1) % n, (k + 1) * n + j) for k in range(len(pr) - 1) for j in range(n)]
        K.mesh("lnd", v, F, m, E)
    gr = mat("s_grs", (.13, .20, .060), .9, bump=1., bscale=20)
    for j in range(9):
        w, d = r.uniform(0, 2 * PI), r.uniform(.12, .30)
        K.prim("cone", "pin", gr if j % 3 else ROCK(j), E, loc=(d * math.cos(w), abs(d * math.sin(w)) * .8 + .02, .23), radius1=.030, radius2=.002, depth=.10, vertices=9)
    Y = S0.Eyes(E, (0, -.17, .235), .75, gap=.085, brow=S0.INK(), rot=(-.55, 0, 0))
    return E, Y


def _room(k=1.):
    P.air("bed43", k)
    S0.flags((15, 12), 3.8, col=((.10, .115, .085), (.16, .17, .12)))
    strata([(-9, -1), (-4.8, 3), (-3.9, 5.8), (0, 6.3), (3.9, 5.8), (4.8, 3), (9, -1)], 0, 5.0, 15, 65, .12, .20, rough=.06)


def _bed(w=1.9, d=1.15, y=3.4):
    """An enormous bed: walnut, brass knobs, a mattress of dark rock."""
    hb(S0.WAL(0), None, (0, y, .28), (w, d, .10), bevel=.03)
    hb(SCHIST(1), None, (0, y, .42), (w - .05, d - .05, .07), bevel=.05)
    hb(S0.WAL(0), None, (0, y + d + .02, .75), (w + .05, .05, .62), bevel=.03)
    for x in (-w, w):
        for yy in (y - d, y + d):
            cyl(S0.WAL(0), None, (x, yy, .45 if yy < y else .75), .06, .90 if yy < y else 1.50)
            ball(O.BRASS(), None, (x, yy, .97 if yy < y else 1.57), .085)


def _blanket(n=80, m=50):
    """A blanket in green and gold squares."""
    o = K.mesh("blk", np.zeros((n * m, 3)), OK.grid(n, m), K.pbr("s_bl1", (.035, .16, .090), .9, bump=.7, bscale=26), None)
    o.data.materials.append(K.pbr("s_bl2", (.50, .30, .070), .9, bump=.7, bscale=26))
    for i, p in enumerate(o.data.polygons):
        p.material_index = ((i % (n - 1)) // 8 + (i // (n - 1)) // 7) % 2
    o.modifiers.new("s", "SOLIDIFY").thickness = .03
    return o


XY = [(-1.18, .22), (-.52, -.18), (-.38, .52), (.22, .20), (.62, -.30), (.95, .42), (1.35, -.05)]


def s_bed(S, T):
    """An enormous bed; in it, cheek by cheek under one blanket, sleep seven continents, snoring in turns; the blanket goes up and down like a sea; Ziad tiptoes round with a candle."""
    _room(.85)
    _bed()
    L_ = [_land(i, .98) for i in range(7)]
    BK = _blanket()
    z = S0.ziad()
    CN = K.empty("cdl", (0, 0, 0))
    cyl(S0.CREAM(), CN, (0, 0, .06), .022, .12)
    cyl(O.BRASS(), CN, (0, 0, -.005), .07, .014)
    ball(glow("s_flm", (1, .55, .14), 7.), CN, (0, 0, .155), (.015, .015, .036))
    LL = K.light("POINT", (0, 0, 0), 26, (1, .64, .28), .10)
    LL.visible_glossy = False
    ZZ = [(K.tube("zzz", [(-.06, 0, .07), (.06, 0, .07), (-.06, 0, -.07), (.06, 0, -.07)], .012, S0.CREAM(), None), i / 6, i) for i in range(6)]
    keylight(1.0, (0, 3, 1.1))

    def anim(t, lt, u):
        for i, (E, Y) in enumerate(L_):
            x, y = XY[i]
            b = .5 + .5 * math.sin(1.9 * t + .9 * i)
            E.location = (x, 3.42 + y, .50 + .012 * b)
            E.scale = (.98, .98, .98 * (1 + .22 * b))
            E.rotation_euler = (0, .03 * math.sin(1.9 * t + i), .2 * math.sin(2.3 * i))
            Y.put((0, -.3), .2, 0., .2)
        s, c = np.meshgrid(np.linspace(-1, 1, 80), np.linspace(0, 1, 50))
        y = 2.08 + 1.02 * c
        hump = sum(.14 * np.exp(-((1.85 * s - q[0]) / .34) ** 2 - ((y - 3.42 - q[1]) / .42) ** 2) * (1 + .35 * math.sin(1.9 * t + .9 * i)) for i, q in enumerate(XY))
        zz = .60 + hump + .012 * np.sin(14 * s + 3 * c)
        zz = np.where(c < .16, zz - .42 * (1 - c / .16) ** 1.3, zz)
        A.put(BK, np.stack([1.98 * s, y + .10 * np.clip(.16 - c, 0, 1), np.where(np.abs(s) > .95, zz - .25 * (np.abs(s) - .95) / .05, zz)], -1).reshape(-1, 3))
        for o, p, i in ZZ:
            f = (p + .28 * lt) % 1
            x, y = XY[i]
            o.location = (x + .30 * f, 3.3 + y, .85 + .95 * f)
            o.scale = (.6 + 1.1 * f,) * 3 if f < .92 else (.0001,) * 3
        xz = lerp(-2.65, -2.1, u)
        z.location = (xz, 2.35 - .25 * u, .015 * abs(math.sin(4 * t)))
        zi(T, t, z, (.42, -.36, 1.28, .2, .2), (-.20, -.38, 1.42, .1, .6), 1, yaw=.55, pitch=.12, brows=.6, lean=.06, blink=lt - .8)
        CN.location = (xz + .55, 1.86 - .25 * u, 1.34)
        LL.location = (xz + .55, 1.80 - .25 * u, 1.62)
        LL.data.energy = 26 + 3 * math.sin(17 * t)
        dolly(u, (.6, -.75, 2.30), (-.35, -.65, 1.75), (-.2, 3.2, .85), (-.35, 3.2, .85), 23, (.07, -.06))
        return {}
    return anim


def s_blanket(S, T):
    """One turns over, one pulls; the blanket flies to the left, to the right, back; feet of peninsulas stick out; Burghi, who has lain down between them, is rolled up in it and thrown out like a carpet."""
    _room(1.1)
    _bed()
    L_ = [_land(i, .98) for i in range(7)]
    BK = _blanket()
    b = S0.burghi()
    r = random.Random(4)
    fm = K.pbr("s_kiv", (.70, .64, .48), .75)
    FE = [(ball(fm, None, (0, 0, -9), (.05, .014, .022)), r.random(), r.uniform(-1.6, 1.6), r.uniform(-1, 1)) for _ in range(40)]
    keylight(1.2, (0, 3, 1.1))

    def anim(t, lt, u):
        pull = math.sin(5.2 * lt) * (1 - .3 * u)
        for i, (E, Y) in enumerate(L_):
            x, y = XY[i]
            sd = -1 if x < 0 else 1
            j = abs(math.sin(5.2 * lt + .8 * i))
            E.location = (x + .10 * sd * (1 + pull * sd), 3.42 + y, .50 + .05 * j)
            E.rotation_euler = (0, -.10 * sd + .10 * math.sin(5.2 * lt + i), .2 * math.sin(2.3 * i) + .15 * math.sin(4 * lt + i))
            Y.put((-.8 * sd, .2), .9, lt - .4 * i, -1.1)
        s, c = np.meshgrid(np.linspace(-1, 1, 80), np.linspace(0, 1, 50))
        sh = .75 * pull
        wv = .16 * np.sin(9 * s - 11 * lt) * (1 - s ** 2) + .07 * np.sin(5 * c + 9 * s + 6 * lt)
        zz = .86 + wv + .22 * np.exp(-((s - pull * .8) / .3) ** 2)
        y = 2.25 + .95 * c
        A.put(BK, np.stack([1.75 * s + sh, y + .06 * np.sin(6 * s + 7 * lt), np.maximum(.62, zz) - .30 * np.clip(.14 - c, 0, 1) / .14], -1).reshape(-1, 3))
        for o, p, x, w in FE:
            f = (p + .5 * lt) % 1
            o.location = (x + .5 * w * f, 3.0 + .5 * w, 1.0 + 1.3 * f - 1.1 * f * f + .1 * math.sin(6 * f + p))
            o.rotation_euler = (4 * f, 3 * f + p, 6 * p)
        f = seg(u, .52, .86)
        bx = lerp(.02 + .45 * pull, 1.55, f)
        by = lerp(2.85, 1.70, f)
        bz = lerp(.55, .0, f ** 2) + 1.1 * math.sin(PI * f)
        bu(T, t, lt, b, bx, by, lerp(.0, .2, f), z=bz, look=(-.5 * pull, .3), wide=1.35, brow=1., tilt=lerp(.25 * pull, 2 * PI, ease(f)), arms=(2.2 + .3 * pull, 2.2 - .3 * pull), blink=lt - 1.)
        dolly(u, (-.95, -.75, 1.75), (.55, -1.05, 1.55), (0, 3.1, .95), (.2, 3., .90), 23, (-.07, .06))
        return {}
    return anim


def s_split(S, T):
    """The land tears like bread: a crack runs towards us through trees and layers, opens; the far half rises, up and up, till it is a wall that swallows the sky; clouds hang on its middle; Ziad stands on the lower half and is a dot."""
    P.air("bed43", 1.25)
    r = random.Random(3)
    W_ = K.empty("wal", (0, 0, 0))
    strata([(-24, 11.4), (-14, 9.6), (-7, 9.9), (-2, 9.2), (3, 9.7), (9, 9.1), (16, 10.2), (26, 11.6)], -9, 0, 20, 71, .16, .5, par=W_, rough=.35, step=.5)
    gm = K.pbr("s_lwn", (.095, .17, .050), .95, bump=1., bscale=30, col2=(.17, .23, .07), cscale=1.)
    K.mesh("wtp", [(x, y, .02 + .10 * math.sin(.7 * x) * math.cos(.5 * y)) for y in np.linspace(9.0, 40, 20) for x in np.linspace(-30, 30, 50)], OK.grid(50, 20), gm, W_)
    K.mesh("fld", [(x, y, .10 * math.sin(.7 * x) * math.cos(.5 * y) - .02) for y in np.linspace(-3, 9.35, 40) for x in np.linspace(-26, 26, 60)], OK.grid(60, 40), gm, None)
    gr = mat("s_grs", (.13, .20, .060), .9, bump=1., bscale=20)
    TR = []
    for i in range(150):
        x, y = r.uniform(-15, 15), r.uniform(5.6, 8.6) if i % 2 else r.uniform(9.9, 16)
        if i % 2 and abs(x) < 1.5:
            x += 3
        o = K.prim("cone", "pin", gr, W_ if i % 2 == 0 else None, loc=(x, y, .30), radius1=.17, radius2=.006, depth=.62, vertices=10)
        TR.append((o, x))
    CR = [(ball(ROCK(i), None, (0, 0, -9), r.uniform(.03, .13)), r.random(), r.uniform(-8, 8), r.uniform(-.3, .3)) for i in range(90)]
    CL = [(ball(frost.PUFF(.4), None, (0, 0, -9), (r.uniform(.7, 1.6), .5, r.uniform(.22, .4))), r.uniform(-9, 9), r.uniform(.40, .62), r.uniform(.1, .4)) for _ in range(20)]
    PF = [(ball(frost.PUFF(.3), None, (0, 0, -9), .4), r.uniform(-8, 8), r.random()) for _ in range(26)]
    z = S0.ziad()
    keylight(1.2, (0, 3, 1.1))

    def anim(t, lt, u):
        k = ease(seg(u, .16, .92))
        h = 8.2 * k
        q = .05 * math.sin(40 * t) * (0 < k < 1)
        W_.location = (q, .5 * seg(u, .10, .2), h)
        for o, p, x, d in CR:
            f = (p + .55 * lt) % 1
            zz = h * (.35 + .65 * p) * (1 - f * f)
            o.location = (x + d * f, 9.0 - .9 * f, zz + .05) if u > .16 else (0, 0, -9)
        for o, x, f, v in CL:
            o.location = (x + v * t, 8.3, h * f + .5) if k > .35 else (0, 0, -9)
        for o, x, p in PF:
            f = (p + .5 * lt) % 1
            o.location = (x, 8.7 - .6 * f, .2 + .8 * f) if .12 < u else (0, 0, -9)
            o.scale = (.75 * math.sin(PI * f) + .01, .5, .35 * math.sin(PI * f) + .01)
        z.location = (lerp(-.35, -.55, u), 3.3, .02)
        zi(T, t, z, (.42, -.20, 1.05 + .7 * k, .4, .5 + .3 * k), (-.42, -.24, 1.05, -.3, .2), 1, yaw=.35, pitch=-.28 * k, brows=.9, lean=-.05 * k, blink=lt - .8)
        dolly(u, (.55, -.35, 1.25), (.35, -1.0, .80), (0, 6, 1.15), (.15, 6, 2.35), 20, (.05, -.06))
        return {}
    return anim


def s_door(S, T):
    """Burghi rolls along the foot of the wall: he knocks: no door; he rings a bell that he has brought along himself: no door; he looks up, and the wall has a face, and looks down."""
    P.air("bed43", 1.25)
    S0.flags((18, 9), 2.4, col=((.10, .115, .085), (.16, .17, .12)))
    strata([(-13, 6.6), (-6, 5.7), (-2, 5.35), (2, 5.35), (6, 5.7), (13, 6.6)], -.2, 11, 30, 75, .13, .45, rough=.14)
    Y = S0.Eyes(None, (.35, 4.98, 3.05), 4.0, gap=.125, brow=mat("s_grs", (.13, .20, .060), .9, bump=1., bscale=20))
    MO = hb(S0.INK(), None, (.35, 5.0, 2.12), (.40, .05, .05), bevel=.04)
    b = S0.burghi()
    BL = K.empty("bel", (0, 0, 0))
    hb(S0.WAL(0), BL, (0, .02, 0), (.10, .02, .13), bevel=.008)
    V.lathe("bel", [(0, .070), (.035, .062), (.062, .025), (.070, 0)], O.BRASS(), BL, n=30).rotation_euler = (PI / 2, 0, 0)
    r = random.Random(4)
    CR = [(ball(ROCK(i), None, (0, 0, -9), r.uniform(.012, .045)), r.random(), r.uniform(-1.8, 2.4)) for i in range(50)]
    keylight(1.3, (0, 3, 1.1))

    def anim(t, lt, u):
        ey = seg(u, .60, .66)
        Y.E.scale = (4, 4, 4 * max(.0003, ey))
        lk = seg(u, .72, .80)
        Y.put((-.1, -.9 * lk + .2), lerp(.4, .8, lk), lt - 1.7, -.5)
        MO.scale = (.40, .05, .05 * ey + .0001)
        s1, s2 = ease(seg(u, .0, .22)), ease(seg(u, .30, .48))
        x = lerp(-2.0, -.85, s1) + 1.05 * s2
        kn = abs(math.sin(13 * lt)) * (.10 < u < .32)
        up = ease(seg(u, .66, .76))
        bu(T, t, lt, b, x, lerp(4.35, 3.55, up), PI * .78 if u < .60 else lerp(PI * .78, PI * .60, up), look=(-.2, .1 + .8 * up), wide=lerp(.8, 1.4, up), brow=lerp(.3, 1.2, up), tilt=.05, nod=-.20 * up, arms=(1.6, 1.45 + .35 * kn + .5 * up), blink=lt - 1.)
        BL.location = (.55, 4.72, 1.05) if u > .34 else (0, 0, -9)
        BL.rotation_euler = (0, .30 * math.sin(45 * lt) * (.40 < u < .58), 0)
        for o, p, xx in CR:
            f = (p + .6 * lt) % 1
            o.location = (xx, 4.85 - .5 * f, 3.2 * (1 - f * f) + .02)
        dolly(u, (-1.5, -.65, 1.15), (.65, -1.25, .90), (-.3, 4.5, 1.35), (.15, 4.5, 1.85), 22, (-.06, .06))
        return {}
    return anim


def s_walk(S, T):
    """The wall gets up on small feet and goes backwards, step by step, a hundred calendars fall off his shoulder; at every step a slab breaks from his front and becomes sand; behind him a flat, bare plain is left."""
    P.air("bed43", 1.25)
    K.mesh("pln", [(x, y, -.03 + .02 * math.sin(3 * x + y)) for y in np.linspace(-3, 50, 50) for x in np.linspace(-26, 26, 60)], OK.grid(60, 50), K.pbr("s_slb", (.30, .135, .055), .55, bump=.7, bscale=9, col2=(.44, .25, .10), cscale=2., coat=.3), None)
    r = random.Random(4)
    CF = [S0.Cliff((0, 0, 0), s, seed=i + 2, w=w) for i, (s, w) in enumerate(((1.75, .52), (1.45, .55), (1.5, .50)))]
    SL = [(hb(ROCK(i), None, (0, 0, -9), (r.uniform(.2, .55), r.uniform(.10, .2), r.uniform(.06, .13)), bevel=.03), i / 12, r.uniform(-1.9, 1.9), tuple(o for o in (r.uniform(.2, .55), r.uniform(.10, .2), r.uniform(.06, .13)))) for i in range(12)]
    SD = K.mesh("snd", np.zeros((90 * 30, 3)), OK.grid(90, 30), K.pbr("s_dun", (.62, .39, .145), .95, bump=.5, bscale=20, col2=(.72, .50, .21), cscale=.7), None)
    CR = [(ball(ROCK(i), None, (0, 0, -9), r.uniform(.012, .05)), r.random(), r.uniform(-2.2, 2.2), r.uniform(-1, 1)) for i in range(110)]
    z = S0.ziad()
    keylight(1.3, (0, 3, 1.1))

    def anim(t, lt, u):
        st = 2.6 * lt
        d = lerp(3.5, 7.0, u) + .07 * math.sin(2 * PI * st)
        for i, c in enumerate(CF):
            h = abs(math.sin(PI * st + 1.1 * i))
            c.put(t + i, ((-1.55, .15, 1.75)[i], d + (.25, 0, .3)[i], .02), (.12, 0, -.12)[i], look=(.3 * math.sin(t + i), -.4), wide=.6, brow=-.5, blink=lt - .8 - .5 * i, jaw=.5 * h, tilt=.07 * math.sin(PI * st + i), hop=.09 * h)
        for o, p, x, sz in SL:
            f = (p + .42 * lt) % 1
            o.location = (x, d - .55 - .7 * f, max(.03, 2.0 * (1 - 2.2 * f * f))) if f < .85 else (0, 0, -9)
            o.rotation_euler = (3.5 * min(f, .67), .6 * f, 0)
            s = 1 - .85 * seg(f, .66, .85)
            o.scale = tuple(q * s for q in sz)
        a, c = np.meshgrid(np.linspace(-3.4, 3.6, 90), np.linspace(0, 1, 30))
        y0, y1 = 2.1, d - .55
        y = y0 + (y1 - y0) * c
        zz = (.05 + .32 * c ** 2.2) * (1 + .3 * np.sin(2.1 * a) + .1 * np.sin(6 * a + 4 * c)) * np.clip((3.5 - np.abs(a)) / .8, 0, 1) - .02
        A.put(SD, np.stack([a, y, np.where(c < .04, -.04, zz)], -1).reshape(-1, 3))
        for o, p, x, w in CR:
            f = (p + .8 * lt) % 1
            o.location = (x + .3 * w * f, d - .5 - .9 * f, max(.12, 1.9 * (.3 + .7 * p) * (1 - f * f)))
        z.location = (-1.35, 2.55, .06)
        zi(T, t, z, (.42, -.28, 1.30, .4, .3), (-.24, -.28, 1.05, -.1, .1), 1, yaw=.40, brows=.7, blink=lt - .8)
        dolly(u, (1.45, -.55, 1.55), (.35, -.35, 1.75), (.1, 4, 1.15), (.1, 5, 1.05), 23, (.05, -.05))
        return {}
    return anim


def s_eats(S, T):
    """At table: the wall has a napkin round his neck and in front of him a pile of stone pages; he shovels them in, crunch, crunch; Burghi, a waiter with a tray, brings more and more and cannot keep up; a burp of sand."""
    _room(1.15)
    hb(S0.WAL(0), None, (.35, 2.75, .70), (1.30, .55, .05), bevel=.02)
    for x in (-.8, 1.5):
        for y in (2.35, 3.15):
            cyl(S0.WAL(0), None, (x, y, .33), .055, .66)
    c = S0.Cliff((.45, 3.70, 0), 1.18)
    nk = hb(S0.CREAM(), c.B, (0, -.37, .42), (.34, .012, .22), bevel=.02)
    del nk
    r = random.Random(4)
    PL = cyl(K.pbr("s_plt", (.62, .56, .40), .15, coat=1.), None, (.40, 2.62, .765), .30, .025, n=60)
    del PL
    PG = [(hb(ROCK(i), None, (0, 0, -9), (.17, .12, .014), bevel=.005), i) for i in range(9)]
    ST = [hb(ROCK(i + 2), None, (1.28, 2.75, .77 + .035 * i), (.18 + .01 * (i % 2), .14, .016), (0, 0, .1 * math.sin(3 * i)), bevel=.005) for i in range(12)]
    b = S0.burghi()
    TY = K.empty("try", (0, 0, 0))
    cyl(O.BRASS(), TY, (0, 0, 0), .24, .014, n=60)
    TP = [hb(ROCK(i), TY, (0, 0, .025 + .036 * i), (.15, .11, .016), (0, 0, .2 * math.sin(2 * i)), bevel=.005) for i in range(7)]
    CR = [(ball(ROCK(i), None, (0, 0, -9), r.uniform(.008, .022)), r.random(), r.uniform(-1, 1), r.uniform(.3, 1.)) for i in range(50)]
    PF = [ball(K.pbr("s_pfd", (.62, .39, .145), .95, alpha=.5), None, (0, 0, -9), .1) for _ in range(14)]
    keylight(1.25, (0, 2.8, 1.2))

    def anim(t, lt, u):
        bp = seg(u, .80, .95)
        ch = abs(math.sin(8 * lt)) if u < .78 else 1.4 * math.sin(PI * bp)
        c.put(t, None, 0, look=(-.5 * math.sin(1.5 * t), -.6 if u < .78 else .3), wide=.8, brow=-.3 + .8 * bp, blink=lt - 1., jaw=ch, tilt=.03 * math.sin(8 * lt), hop=.02 * ch)
        m = Vector((.45, 3.30, 1.02))
        for o, i in PG:
            f = (i / 9 + 1.05 * lt) % 1
            p0 = Vector((lerp(-.1, .40, seg(f, 0, .35)), 2.62, .80 + .12 * math.sin(PI * seg(f, 0, .35))))
            q = p0.lerp(m, ease(seg(f, .45, .95))) + Vector((0, 0, .22 * math.sin(PI * seg(f, .45, .95))))
            o.location = q if u < .78 else (0, 0, -9)
            o.rotation_euler = (-.9 * seg(f, .5, .9), 0, .2 * i)
            o.scale = tuple(w * (1 - .55 * seg(f, .80, 1)) for w in (.17, .12, .014))
        for i, o in enumerate(ST):
            o.location.z = .77 + .035 * i if i < 12 * (1 - .9 * u) else -9
        rn = lt * 1.5
        x = -1.25 + .30 * math.sin(rn * 2)
        bu(T, t, lt, b, x, 2.45, .55, z=.02 * abs(math.sin(9 * lt)), look=(.6, .2), wide=1.25, brow=1., tilt=.12 * math.sin(rn * 2 + 1), arms=(1.0, 1.75), blink=lt - 1.)
        TY.location = (x + .46, 2.22, 1.05 + .03 * math.sin(9 * lt))
        TY.rotation_euler = (0, .12 * math.sin(4 * lt), 0)
        for i, o in enumerate(TP):
            o.scale = (.15, .11, .016) if i < 2 + int(5 * abs(math.cos(rn))) else (.0001,) * 3
        for o, p, w, v in CR:
            f = (p + 1.6 * lt) % 1
            o.location = (m.x + .45 * w * f, 3.22 - .5 * f, 1.02 + .5 * v * f - 1.2 * f * f) if u < .78 else (0, 0, -9)
        for i, o in enumerate(PF):
            a = 2 * PI * i / 14
            o.location = (m.x + .5 * bp * math.cos(a), 3.2 - 1.2 * bp, 1.05 + .3 * bp + .35 * bp * math.sin(a)) if 0 < bp < 1 else (0, 0, -9)
            o.scale = (.05 + .16 * bp * (1 - bp) * 4,) * 3
        dolly(u, (-1.0, -.65, 1.30), (.65, -.55, 1.55), (.0, 3., 1.02), (.10, 3., 1.05), 25, (-.06, .05))
        return {}
    return anim


def s_scale(S, T):
    """A pair of scales as high as a tower: in one pan the highest mountain of the world with snow and flag pole; in the other a pile of the lost pages; the pages go down with a bang; on the pile stands Ziad."""
    P.air("bed43", 1.3)
    K.mesh("pln", [(x, y, -.03 + .02 * math.sin(3 * x + y)) for y in np.linspace(-3, 50, 50) for x in np.linspace(-26, 26, 60)], OK.grid(60, 50), K.pbr("s_dun", (.62, .39, .145), .95, bump=.5, bscale=20, col2=(.72, .50, .21), cscale=.7), None)
    r = random.Random(5)
    for i in range(12):
        q = -1 if i % 2 else 1
        strata([(q * 7 + 3 * i - 18, 17 + i % 3), (q * 7 + 3 * i - 15, 16.5 + i % 3), (q * 7 + 3 * i - 12, 17.4 + i % 3)], -.1, r.uniform(1., 2.6), 7, 200 + i, .15, .5, rough=.2, step=.6)
    X0, Y0 = .15, 4.2
    V.lathe("scl", [(0, 0), (.62, 0), (.62, .05), (.22, .13), (.10, .24), (.07, .5), (.06, 2.55), (0, 2.6)], O.BRASS(), None, n=60).location = (X0, Y0, 0)
    ball(O.BRASS(), None, (X0, Y0, 2.66), .10)
    BM = K.empty("bmm", (X0, Y0, 2.55))
    K.tube("bmm", [(-1.45, 0, -.06), (-.7, 0, .05), (0, 0, .02), (.7, 0, .05), (1.45, 0, -.06)], .038, O.BRASS(), BM, [.6, 1., 1.3, 1., .6])
    PN = []
    for q in (-1, 1):
        E = K.empty("pan", (0, 0, 0))
        V.lathe("pan", [(0, 0), (.42, .03), (.66, .11), (.68, .125), (.66, .125), (.42, .05), (0, .02)], O.BRASS(), E, n=70)
        for i in range(3):
            a = 2 * PI * i / 3 + .5
            cyl_ = K.tube("pch", [(.66 * math.cos(a), .66 * math.sin(a), .12), (0, 0, 1.50)], .008, O.BRASS(), E)
            del cyl_
        PN.append(E)
    # the mountain
    n, m = 80, 30
    rg = np.random.default_rng(3)
    p = rg.uniform(0, 6, 5)
    a, f = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    rr = .52 * (1 - f) ** .9 * (1 + .16 * np.sin(3 * a + p[0] + 2 * f) + .10 * np.sin(7 * a + p[1]) + .05 * np.sin(13 * a + p[2] + 5 * f))
    M_ = K.mesh("evr", np.stack([rr * np.cos(a), rr * np.sin(a), .08 + .98 * f], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("s_evr", (.12, .115, .080), .9, bump=1., bscale=8, col2=(.22, .19, .12), cscale=3.), PN[0], smooth=False)
    M_.data.materials.append(mat("s_snw", (.78, .78, .64), .9, bump=.8, bscale=12, sss=.2))
    for i, po in enumerate(M_.data.polygons):
        j, q = i // (n - 1), i % (n - 1)
        if j / m > .56 + .12 * math.sin(9 * q / n * 2 * PI * .6 + 1):
            po.material_index = 1
    ST = []
    zz = .09
    for i in range(20):
        h = r.uniform(.028, .055)
        o = hb(ROCK(r.randrange(8)), PN[1], (r.uniform(-.02, .02), r.uniform(-.02, .02), zz + h / 2), (r.uniform(.34, .42), r.uniform(.28, .34), h / 2), (0, 0, r.uniform(-.12, .12)), bevel=.012)
        ST.append((o, zz + h / 2, i))
        zz += h
    zt = zz
    zd = S0.ziad()
    PF = [ball(K.pbr("s_pfd", (.62, .39, .145), .95, alpha=.5), None, (0, 0, -9), .1) for _ in range(16)]
    keylight(1.35, (0, 3.6, 1.4))

    def anim(t, lt, u):
        w = seg(u, .02, .42)
        g = seg(u, .44, .56)
        dn = g * g if g < 1 else 1 + .10 * math.exp(-5 * (u - .56) * 4) * math.sin(50 * (u - .56))
        an = lerp(-.30, .36, dn)
        BM.rotation_euler = (0, an, 0)
        bpy.context.view_layer.update()
        for q, E in zip((-1, 1), PN):
            e = BM.matrix_world @ Vector((q * 1.45, 0, -.06))
            E.location = (e.x, e.y, e.z - 1.50)
            E.rotation_euler = (0, .05 * math.sin(2.4 * t + q), 0)
        for o, z0, i in ST:
            f = seg(w, i / 21, (i + 1.2) / 21)
            o.location.z = z0 + 1.6 * (1 - f) ** 2 if f > 0 else -30
        bpy.context.view_layer.update()
        tp = PN[1].matrix_world @ Vector((0, -.05, zt))
        zd.scale = (.62,) * 3
        j = seg(u, .46, .60)
        zd.location = (tp.x, tp.y, tp.z + .20 * math.sin(PI * j)) if u > .42 else (tp.x, tp.y, tp.z + 3.5 * (1 - seg(u, .36, .42)) ** 2 + .02)
        zi(T, t, zd, (.52, -.24, 1.35, .5, .4), (-.52, -.24, 1.35, -.5, .4), 1, yaw=-.15, brows=.9, tilt=.06 * math.sin(4 * t), blink=lt - .8)
        for i, o in enumerate(PF):
            q = seg(u, .55, .80)
            a_ = 2 * PI * i / 16
            o.location = (1.5 + (.5 + .9 * q) * math.cos(a_), Y0 + (.5 + .6 * q) * math.sin(a_), .10 + .25 * q) if 0 < q < 1 else (0, 0, -9)
            o.scale = (.22 * math.sin(PI * q) + .001,) * 3
        dolly(u, (-1.45, -1.25, 1.05), (.55, -1.0, 1.55), (.1, 4., 1.55), (.2, 4., 1.45), 24, (-.06, .06))
        return {}
    return anim


def s_closed(S, T):
    """Burghi bangs the file shut, stamps it, throws the key over his shoulder, puts on a nightcap, lies down in the bed among the continents and pulls the blanket over his head; the lamp goes out by itself."""
    _room(1.0)
    _bed()
    L_ = [_land(i, .98) for i in (0, 1, 5, 6)]
    PS = [XY[i] for i in (0, 1, 5, 6)]
    BK = _blanket()
    b = S0.burghi()
    FL = K.empty("fil", (0, 0, 0))
    hb(K.pbr("s_fil", (.44, .27, .085), .8, bump=.4), FL, (0, 0, 0), (.24, .015, .17), bevel=.006)
    LD = K.empty("fld", (-.24, 0, 0), FL)
    hb(K.pbr("s_fil", (.44, .27, .085), .8, bump=.4), LD, (.24, -.034, 0), (.24, .006, .17), bevel=.004)
    for i in range(3):
        hb(S0.CREAM(), FL, (.01, -.018 - .004 * i, .01), (.21, .002, .15), bevel=0)
    KY = K.empty("key", (0, 0, -9))
    ring(O.BRASS(), KY, (0, 0, .07), .035, .010, (PI / 2, 0, 0))
    cyl(O.BRASS(), KY, (0, 0, -.03), .010, .14)
    CP = K.empty("ncp", (0, 0, 0))
    c = K.pbr("s_yel", (.62, .36, .045), .6)
    K.tube("ncp", [(0, 0, -.03), (0, 0, .10), (.06, 0, .24), (.20, 0, .28), (.31, 0, .16)], .24, c, CP, [1.05, .95, .62, .34, .10])
    LP = S0.lamp(1.35, 2.9, 2.6, 0, 1., 3.)
    del LP
    LL = K.light("SPOT", (1.35, 2.9, 2.6), 380, (1, .76, .42), .15, (.6, 2.9, 0), angle=130, blend=.8)
    LL.visible_glossy = False
    keylight(.9, (0, 3, 1.1))

    def anim(t, lt, u):
        for i, (E, Y) in enumerate(L_):
            x, y = PS[i]
            br = .5 + .5 * math.sin(1.9 * t + .9 * i)
            E.location = (x, 3.42 + y, .50)
            E.scale = (.98, .98, .98 * (1 + .2 * br))
            Y.put((.6 * (1 if x < 0 else -1), .2), .5, 0. if u < .5 or u > .8 else lt - 1.3, .6)
        sh = seg(u, .04, .10)
        FL.location = (.36, 2.02, 1.02) if u < .24 else (.36, 2.02, lerp(1.02, .06, seg(u, .24, .32) ** 2))
        FL.rotation_euler = (0, 0, .10) if u < .24 else (1.4 * seg(u, .24, .32), .3 * seg(u, .24, .32), .1)
        LD.rotation_euler = (0, 0, -2.4 * (1 - sh))
        k = seg(u, .12, .30)
        KY.location = (.0 - 1.9 * k, 2.2 + 1.0 * k, 1.35 + 1.6 * k - 2.6 * k * k) if 0 < k < 1 else (0, 0, -9)
        KY.rotation_euler = (0, 14 * k, 0)
        ly = ease(seg(u, .40, .60))
        bx, by = lerp(.10, .15, ly), lerp(2.35, 3.0, ly)
        an = -1.25 * ly
        bu(T, t, lt, b, bx, by, 0, z=lerp(0, .62, ly) + .5 * math.sin(PI * ly), look=(0, .1 - .4 * ly), wide=lerp(.7, .3, ly), brow=lerp(-.6, .4, ly), tilt=.04, arms=(1.4 - .5 * ly, 1.4 - .5 * ly), blink=lt - 1. if u < .74 else 0.)
        b.rotation_euler = (an, 0, 0)
        c_, s_ = math.cos(an), math.sin(an)
        hz = 1.36
        CP.location = (bx, by - hz * s_, lerp(0, .62, ly) + .5 * math.sin(PI * ly) + hz * c_) if u > .32 else (0, 0, -9)
        CP.rotation_euler = (an, 0, 0)
        up = ease(seg(u, .62, .84))
        s, q = np.meshgrid(np.linspace(-1, 1, 80), np.linspace(0, 1, 50))
        y1 = lerp(2.75, 3.95, up)
        y = 2.10 + (y1 - 2.10) * q
        body = .30 * np.exp(-((1.98 * s - .15) / .30) ** 2) * np.clip((y - 2.6) / .3, 0, 1) * ly
        hump = sum(.12 * np.exp(-((1.98 * s - w[0]) / .34) ** 2 - ((y - 3.42 - w[1]) / .42) ** 2) for w in PS)
        zz = .62 + np.maximum(body, hump) + .012 * np.sin(14 * s + 3 * q) + .10 * np.sin(PI * up) * q
        zz = np.where(q < .12, zz - .42 * (1 - q / .12) ** 1.3, zz)
        A.put(BK, np.stack([1.98 * s, y, zz], -1).reshape(-1, 3))
        off = seg(u, .90, .93)
        LL.data.energy = 380 * (1 - .97 * off)
        dolly(u, (.95, -.55, 1.55), (-.25, -.75, 2.05), (.1, 2.9, 1.0), (.1, 3.1, .80), 25, (.06, -.05))
        return {}
    return anim


def s_under(S, T):
    """Ziad pulls the blanket off again, and points: under the bed there is a red glow; the whole bed with everybody in it is being lifted slowly by something soft and hot; Burghi's nightcap stands up."""
    _room(.8)
    HB = K.empty("hbd", (0, 0, 0))
    before = set(bpy.data.objects)
    _bed()
    for o in set(bpy.data.objects) - before:
        if o.parent is None:
            o.parent = HB
    L_ = [_land(i, .98, HB) for i in range(7)]
    H_ = S0.Heat((0, 3.2, 0), 1.0, cap=False)
    n, m = 60, 24
    HM = K.mesh("hot", np.zeros((n * m, 3)), OK.grid(n, m), K.pbr("s_hot", (.52, .105, .018), .5, bump=.8, bscale=4, col2=(.70, .24, .035), cscale=1.6, emit=(1, .27, .035), es=.50), None)
    H_.E.location = (0, 0, -20)
    Y = S0.Eyes(None, (.45, 1.95, .20), 1.1, gap=.11, brow=S0.INK())
    b, z = S0.burghi(), S0.ziad()
    CP = K.empty("ncp", (0, 0, 0))
    c = K.pbr("s_yel", (.62, .36, .045), .6)
    TP = K.tube("ncp", [(0, 0, -.03), (0, 0, .10), (.06, 0, .24), (.20, 0, .28), (.31, 0, .16)], .24, c, CP, [1.05, .95, .62, .34, .10])
    GL = K.light("AREA", (0, 2.2, .15), 60, (1, .34, .08), 2.2, (0, .5, .9))
    GL.visible_glossy = False
    r = random.Random(4)
    EM = [(ball(glow("s_emb", (1, .45, .10), 5.), None, (0, 0, -9), r.uniform(.006, .014)), r.random(), r.uniform(-2, 2), r.uniform(1.6, 2.4)) for _ in range(50)]
    keylight(.95, (0, 3, 1.1))

    def anim(t, lt, u):
        k = ease(seg(u, .25, .95))
        up = .62 * k + .03 * math.sin(2 * t) * k
        HB.location = (0, 0, up)
        HB.rotation_euler = (0, .04 * math.sin(1.4 * t) * k, 0)
        for i, (E, Y2) in enumerate(L_):
            x, y = XY[i]
            E.location = (x, 3.42 + y, .50 + .02 * abs(math.sin(5 * t + i)) * k)
            Y2.put((.3 * math.sin(2 * t + i), -.6), 1.2 * seg(u, .3, .4) + .2, lt - .4 - .3 * i if u > .3 else 0., .9)
        a, f = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, m))
        h = (.24 + up * .95) * (1 - np.abs(a) ** 4) ** .5
        yy = 2.10 + 2.5 * f - .25 * np.sin(PI * np.minimum(1, f * 4)) * 0
        zz = h * np.minimum(1, (f * 5)) ** .5 * (1 + .06 * np.sin(5 * a + 2 * t) + .05 * np.sin(9 * a - 1.4 * t))
        A.put(HM, np.stack([1.82 * a, yy - .20 * np.sin(PI * np.minimum(1, f * 5)), np.maximum(.005, zz)], -1).reshape(-1, 3))
        Y.E.location = (.45, 2.02, .13 + .42 * up)
        Y.put((-.4, .4), .5 + .3 * k, lt - 1.4, .5)
        GL.data.energy = 60 * (.35 + .65 * k) + 4 * math.sin(7 * t)
        z.location = (-2.05, 2.05, 0)
        zi(T, t, z, (.50, -.26, 1.02 - .1 * k, .4, .1), (-.24, -.30, 1.12, -.1, .3), 1, yaw=.50, pitch=.20, brows=.8, blink=lt - .8)
        g = seg(u, .30, .42)
        bu(T, t, lt, b, .15, 3.0, 0, z=.58 + up, look=(0, -.8 * g), wide=lerp(.4, 1.4, g), brow=1.1 * g, tilt=.03 * math.sin(20 * t) * g, arms=(1.0 + 1.0 * g, 1.0 + 1.0 * g), blink=lt - 1.)
        CP.location = (.15, 3.0, .58 + up + 1.36)
        s = 1 + .5 * g
        A.pts(TP, [(0, 0, -.03), (0, 0, .10), (lerp(.06, .02, g), 0, .24 * s), (lerp(.20, .0, g), 0, lerp(.28, .52, g)), (lerp(.31, .03 * math.sin(20 * t), g), 0, lerp(.16, .70, g))])
        for o, p, x, y in EM:
            f = (p + .5 * lt) % 1
            o.location = (x + .1 * math.sin(6 * f + 9 * p), y, .1 + 1.6 * f) if f < .5 + k * .5 else (0, 0, -9)
        dolly(u, (.95, -.95, 1.35), (-.35, -1.15, 1.10), (-.1, 2.9, .95), (-.15, 2.9, 1.15), 23, (.06, -.06))
        return {}
    return anim
