"""FILM 43, scene 14: the sea gets dressed.

Lines: 0 Z the rivers carried it to the sea... and part of it dissolved in the water! | 1 B dissolved?! we are lost, Ziad! we are lost! | 2 Z no, the sea became rich in minerals! calcium and iron! | 3 B iron?! that is my favourite soup! | 4 Z and there were soft creatures in it... without shells or bones! | 5 B Ziad! one of them is putting on something hard! | 6 Z the first shells! perhaps they made them from rocks that had dissolved! | 7 B clothes of rock! and armour! and teeth! | 8 Z teeth... say that word again, Burghi."""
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
SOURCES = [(0, 0, "University of Wisconsin"), (2, 2, "University of Wisconsin"), (4, 4, "University of Wisconsin"), (6, 6, "University of Wisconsin")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_mouth)), dict(t0=w(1) - .3, f=live(s_sugar)), dict(t0=w(2) - .3, f=live(s_rich)), dict(t0=w(3) - .3, f=live(s_straw)),
            dict(t0=w(4) - .3, f=live(s_soft)), dict(t0=w(5) - .3, f=live(s_puton)), dict(t0=w(6) - .3, f=live(s_tailor)), dict(t0=w(7) - .3, f=live(s_parade)),
            dict(t0=w(8) - .3, f=live(s_teeth))]


def _deep(k=1., seed=3, plants=True):
    """The warm old sea: a floor of golden sand with mats, shafts of light, no fish: nobody has invented them yet."""
    P.air("warm43", k)
    n, m = 110, 90
    x, y = np.meshgrid(np.linspace(-15, 15, n), np.linspace(-3, 30, m))
    r = np.random.default_rng(seed)
    p = r.uniform(0, 6, 6)
    far = np.clip((y - 5) / 7, 0, 1) + np.clip((np.abs(x) - 3) / 5, 0, 1)
    z = -.03 + .016 * np.sin(6 * y + 1.5 * np.sin(2 * x)) + far * (.35 + .4 * np.sin(.55 * x + p[0]) * np.cos(.5 * y + p[1]))
    K.mesh("sfl", np.stack([x, y, z], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("s_sfl", (.50, .37, .16), .95, bump=.6, bscale=14, col2=(.36, .33, .14), cscale=.9), None)
    sh = K.pbr("s_shf", (.85, .82, .50), 1., alpha=.045, emit=(1, .92, .55), es=.35)
    rr = random.Random(seed)
    for i in range(7):                                                                    # shafts of light
        xx, yy = -6 + 2.1 * i + rr.uniform(-.6, .6), rr.uniform(6, 12)
        w = rr.uniform(.3, .8)
        o = K.mesh("shf", [(xx - w, yy, 9), (xx + w, yy, 9), (xx + 2.2 * w + 1.6, yy, 0), (xx - 1.2 * w + 1.6, yy, 0)], [(0, 1, 2, 3)], sh, None)
        o.visible_shadow = False
    if plants:
        for i in range(34):                                                                # soft fronds and mats
            q = -1 if i % 2 else 1
            xx, yy = q * rr.uniform(1.9, 7), rr.uniform(3.6, 11)
            _frond(None, (xx, yy, -.02), rr.uniform(.6, 1.5), i)


def _frond(par, loc, s, i=0):
    """A soft leaf-like creature on a stalk (Charnia)."""
    E = K.empty("frd", loc, par)
    E.scale, E.rotation_euler = (s,) * 3, (0, .12 * math.sin(3 * i), .5 * math.sin(5 * i))
    m = K.pbr("s_fr%d" % (i % 4), ((.36, .20, .055), (.10, .26, .15), (.46, .33, .11), (.34, .105, .040))[i % 4], .6, bump=.4, bscale=9, sss=.35, coat=.3)
    K.tube("frd", [(0, 0, 0), (.01, 0, .35), (0, 0, .95)], .020, m, E, [1.3, 1., .4])
    for j in range(9):
        zz, L_ = .16 + .085 * j, .20 * math.sin(PI * (j + 1.4) / 11.) + .03
        for q in (-1, 1):
            ball(m, E, (q * L_ * .5, 0, zz + .05), (L_ * .62, .022, .038), (0, -q * .55, 0))
    return E


def _bub(r=1.):
    """A bubble of air that carries people."""
    o = ball(K.pbr("s_bub", (.70, .86, .66), .02, coat=1., alpha=.035), None, (0, 0, 0), r)
    o.visible_shadow = False
    hi = K.tube("bbh", [(-.62 * r * math.cos(a), -.72 * r, .62 * r * math.sin(a) + .10 * r) for a in np.linspace(.35, 1.15, 12)], .014 * r, glow("s_bbh", (1, 1, .85), 1.2), o, None)
    hi.scale = (1 / r,) * 3
    return o


def _grain(par=None, s=.2):
    """The grain of sand with a face. Returns (E, eyes, mouth)."""
    E = K.empty("grn", (0, 0, 0), par)
    r = np.random.default_rng(4)
    v = []
    for la in np.linspace(-PI / 2, PI / 2, 14):
        for lo in np.linspace(0, 2 * PI, 20, endpoint=False):
            q = 1 + .10 * math.sin(3 * lo + 2 * la) + .07 * math.sin(5 * la + lo) + r.uniform(-.03, .03)
            v.append((q * math.cos(la) * math.sin(lo), -q * math.cos(la) * math.cos(lo), .88 * q * math.sin(la)))
    K.mesh("grn", v, [(j * 20 + i, j * 20 + (i + 1) % 20, (j + 1) * 20 + (i + 1) % 20, (j + 1) * 20 + i) for j in range(13) for i in range(20)], K.pbr("s_grn", (.66, .38, .080), .12, coat=1., bump=.5, bscale=3, col2=(.80, .56, .22), cscale=1.2, sss=.3), E, smooth=False).modifiers.new("b", "BEVEL").width = .03
    Y = S0.Eyes(E, (0, -1.02, .16), 2.7, gap=.115, brow=K.pbr("s_wbr", (.09, .075, .045), .8))
    MO = ball(S0.INK(), E, (0, -1.0, -.28), (.14, .04, .05))
    E.scale = (s,) * 3
    return E, Y, MO


def s_mouth(S, T):
    """From above: a river, brown and golden, pours through its delta into a dark green sea and paints a fan in it; on the river, as if on a slide, rushes the grain, screaming with joy, among thousands of others; Ziad and Burghi behind it in half a nutshell."""
    P.air("day43", 1.25)
    n, m = 190, 170
    x, y = np.meshgrid(np.linspace(-11, 11, n), np.linspace(-3.5, 26, m))
    ys = 9.0
    cx = 1.1 * np.sin(.55 * y) * np.clip((ys - y) / 4, 0, 1)
    w = .95 + .55 * np.clip((y - 5.5) / 3.5, 0, 1)
    d = np.abs(x - cx) / w
    for q, k in ((-1, .5), (1, .6), (-1, 1.15), (1, 1.25)):                                 # arms of the delta
        ca = q * k * np.maximum(0, y - 5.6) * .85 + cx * .3
        d = np.where(y > 5.6, np.minimum(d, np.abs(x - ca) / .42), d)
    land = np.clip((d - .85) / .5, 0, 1) * np.clip((ys + .5 * np.sin(1.3 * x) - y) / .6, 0, 1)
    K.mesh("lnd", np.stack([x, y, -.35 + .62 * land * (1 + .25 * np.sin(1.7 * x + y) * np.cos(1.3 * y)) + .03 * land * np.sin(9 * x) * np.sin(8 * y)], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("s_dl", (.42, .21, .075), .9, bump=1., bscale=9, col2=(.20, .23, .075), cscale=.9), None)
    wa = K.mesh("wat", np.zeros((n * m, 3)), OK.grid(n, m), K.pbr("s_nsea", (.030, .115, .115), .07, coat=1., bump=.25, bscale=5, col2=(.055, .19, .165), cscale=1.4), None)
    wa.data.materials.append(K.pbr("s_rvb", (.085, .085, .040), .05, coat=1., bump=.30, bscale=5, col2=(.22, .150, .055), cscale=1.3))
    fan = (y < ys) | (np.hypot((x - 0) / 1.6, y - ys) < 2.6 + .5 * np.sin(5 * np.arctan2(y - ys, x)))
    fc = (fan[:-1, :-1]).reshape(-1)
    for i, po in enumerate(wa.data.polygons):
        po.material_index = 1 if fc[i] else 0
    G_, Y, MO = _grain(None, .33)
    r = random.Random(4)
    SD = [(ball(ROCK((0, 3, 6, 1)[i % 4]), None, (0, 0, -9), r.uniform(.020, .065)), r.random(), r.uniform(-.75, .75), r.uniform(.75, 1.25), r.uniform(-1, 1)) for i in range(230)]
    NT = K.empty("nut", (0, 0, 0))
    V.lathe("nut", [(0, 0), (.30, .04), (.50, .20), (.58, .42), (.55, .43), (.46, .22), (.26, .08), (0, .05)], K.pbr("s_nut", (.30, .15, .055), .6, bump=1., bscale=7, col2=(.42, .24, .09), cscale=2.), NT, n=50)
    z, b = S0.ziad(), S0.burghi()
    keylight(1.3, (0, 3, 1.1))

    def ce(yy):
        return 1.1 * math.sin(.55 * yy) * max(0, min(1, (ys - yy) / 4))

    def anim(t, lt, u):
        zz = -.10 + .035 * np.sin(2.6 * y - 6 * t + np.sin(3 * x)) + .03 * np.sin(4 * x + 3 * t) * np.sin(2.1 * y - 4 * t)
        A.put(wa, np.stack([x, y, zz], -1).reshape(-1, 3))
        gy = lerp(2.3, 8.6, u ** 1.1)
        gx = ce(gy) + .30 * math.sin(2.4 * t)
        hop = abs(math.sin(4.2 * lt))
        G_.location = (gx, gy, .18 + .30 * hop)
        G_.rotation_euler = (.2 * math.sin(4 * t), .3 * math.sin(3 * t), .2)
        Y.put((.2, .2), 1.2, lt - 1.3, .9)
        MO.scale = (.20, .04, .09 + .06 * hop)
        for o, p, xx, v, q in SD:
            f = (p + .13 * v * lt * 1.4) % 1
            yy = -2 + 15 * f
            sp = max(0, yy - 6.5)
            o.location = (ce(yy) + xx * (1 + .55 * sp) + .06 * math.sin(3 * t + 9 * p), yy, -.03 + .06 * math.sin(2.6 * yy - 6 * t) + .03 * q)
        ny = gy - 1.15
        nx = ce(ny)
        NT.location, NT.rotation_euler = (nx, ny, -.08 + .05 * math.sin(5 * t)), (.08 * math.sin(4 * t), .10 * math.sin(3.4 * t), .2 * math.sin(t))
        for o, q, s in ((z, -1, .50), (b, 1, .55)):
            o.scale = (s,) * 3
        z.location = (nx - .20, ny + .05, .10 + .05 * math.sin(5 * t))
        zi(T, t, z, (.46, -.30, 1.45, .4, .4), (-.46, -.30, 1.35, -.4, .3), 1, yaw=.2, brows=.8, tilt=.06 * math.sin(4 * t), blink=lt - .8)
        bu(T, t, lt, b, nx + .24, ny - .05, .1, z=.06 + .05 * math.sin(5 * t), look=(-.2, .1), wide=1.3, brow=1., tilt=.10 * math.sin(4 * t), arms=(2.3, 2.3), blink=lt - 1.)
        dolly(u, (.6, -1.6, 2.35), (-.4, 3.1, 3.4), (.15, 3.4, .35), (.1, 9.0, -.1), 21, (.06, -.06))
        return {}
    return anim


def s_sugar(S, T):
    """Under water the grain sinks, smiles, and gets smaller: like a sugar lump it dissolves into golden threads; only the smile is left for a while; Burghi in the air bubble snatches at it with both claws, and his claws close on nothing."""
    _deep(1.15)
    BB = _bub(.98)
    b, z = S0.burghi(), S0.ziad()
    G_, Y, MO = _grain(None, .30)
    r = random.Random(4)
    gm = glow("s_ca", (1, .72, .26), 1.6)
    TH = [(K.tube("thr", [(0, 0, 0)] * 14, .010, gm, None, [.3, .8, 1, 1.2, 1.3, 1.3, 1.2, 1.1, 1, .9, .7, .5, .3, .1]), 2 * PI * i / 14, r.random(), r.uniform(.6, 1.2)) for i in range(14)]
    DT = [(ball(gm, None, (0, 0, -9), r.uniform(.006, .014)), r.random(), r.uniform(0, 2 * PI), r.uniform(.3, 1.3)) for _ in range(80)]
    keylight(1.2, (0, 2.8, 1.1))

    def anim(t, lt, u):
        k = seg(u, .14, .86)
        c = Vector((-.55 + .05 * math.sin(2 * t), 2.35, lerp(1.75, 1.02, ease(seg(u, 0, .4))) + .02 * math.sin(3 * t)))
        s = .30 * (1 - k) ** .7
        G_.location, G_.scale = c, (max(.0005, s),) * 3
        G_.rotation_euler = (0, .12 * math.sin(2 * t), .15 * math.sin(1.4 * t))
        Y.put((.3, .1), .8, lt - 1.2, .7)
        MO.scale = (.20 * (1 + 1.2 * k), .04, .035)
        for o, a, p, v in TH:
            g = seg(k, .05 + .4 * p, .55 + .4 * p)
            Q = []
            for j in range(14):
                f = j / 13
                q = s * .9 + .75 * v * g * f
                aa = a + 1.6 * f * math.sin(.8 * t + 5 * p) + .5 * t * .3
                Q.append((c.x + q * math.cos(aa), c.y + .25 * q * math.sin(3 * a), c.z + q * math.sin(aa) * .9 + .10 * g * f))
            A.pts(o, Q if g > 0 else [(0, 0, -9)] * 14)
        for o, p, a, v in DT:
            f = (p + .35 * lt) % 1
            q = s + 1.1 * v * f
            o.location = (c.x + q * math.cos(a + f), c.y + .2 * math.sin(5 * a), c.z + q * math.sin(a + f)) if k > .1 else (0, 0, -9)
        x = .72 + .04 * math.sin(1.7 * t)
        zz = .32 + .04 * math.sin(1.3 * t)
        BB.location = (x, 2.85, zz + .74)
        BB.scale = tuple(q * (1 + .02 * math.sin(4 * t + i)) for i, q in enumerate((.98, .98, .98)))
        gr = abs(math.sin(5 * lt))
        bu(T, t, lt, b, x, 2.85, -.55, z=zz, look=(-.6, -.1), wide=1.4, brow=1.2, tilt=.06 * math.sin(7 * t), arms=(1.3 + .5 * gr, 1.3 + .5 * gr), blink=lt - 1.)
        z.location = (0, 0, -30)
        dolly(u, (.75, -.55, 1.10), (-.30, -.35, 1.40), (.05, 2.7, 1.12), (.05, 2.7, 1.12), 27, (.06, -.05))
        return {}
    return anim


def s_rich(S, T):
    """Ziad in the bubble holds a glass tube into the sea: the water in it is full of glittering things, ivory and rust red, two processions that dance round each other in a double spiral and fill the whole sea up to the light."""
    _deep(1.1, 5)
    BB = _bub(1.06)
    z = S0.ziad()
    r = random.Random(4)
    ca, fe = glow("s_cal", (1, .90, .62), 1.1), K.pbr("s_iro", (.44, .12, .035), .3, metal=.5, coat=1., emit=(1, .30, .06), es=.25)
    D_ = [(ball(ca if i % 2 else fe, None, (0, 0, -9), r.uniform(.022, .050)), i / 260, i % 2, r.uniform(-.10, .10)) for i in range(260)]
    BG = [(ball(ca if i % 2 else fe, None, (0, 0, -9), r.uniform(.012, .03)), r.uniform(-5, 5), r.uniform(4, 9), r.random()) for i in range(130)]
    TB = K.empty("tst", (0, 0, 0))
    gl = V.lathe("tst", [(0, 0), (.07, .02), (.09, .08), (.09, .52), (.105, .53)], K.pbr("s_gls", (.75, .80, .66), .03, coat=1., alpha=.25), TB, n=40)
    gl.visible_shadow = False
    TD = [(ball(ca if i % 2 else fe, TB, (0, 0, 0), .013), i / 40, 2.4 * i) for i in range(40)]
    keylight(1.2, (0, 2.8, 1.1))

    def anim(t, lt, u):
        g = seg(u, .08, .75)
        for o, f, q, w in D_:
            a = 7.5 * f - 1.3 * t + PI * q
            R_ = .45 + .75 * f
            on = f < g
            o.location = (.95 + (R_ + w) * math.cos(a), 3.9 + (R_ + w) * math.sin(a) * .8, .05 + 3.6 * f + .05 * math.sin(3 * t + 40 * f)) if on else (0, 0, -9)
        for o, x, y, p in BG:
            o.location = (x + .3 * math.sin(.5 * t + 9 * p), y, (3.8 * p + .18 * t) % 3.8) if p < g * 1.1 else (0, 0, -9)
        x, zz = -.88 + .03 * math.sin(1.5 * t), .16 + .04 * math.sin(1.2 * t)
        BB.location = (x, 2.85, zz + .98)
        BB.scale = (1.0, 1.0, 1.12)
        z.location = (x - .05, 2.9, zz)
        zi(T, t, z, (.52, -.42, 1.20, .3, .3), (-.24, -.28, 1.10, -.1, .2), 1, yaw=.45, brows=.8, blink=lt - .8)
        TB.location, TB.rotation_euler = (x + .52, 2.40, zz + 1.08 + .01 * math.sin(5 * t)), (0, .10 * math.sin(2 * t), 0)
        for o, f, a in TD:
            h = .05 + .44 * ((f + .1 * t) % 1)
            o.location = (.055 * math.cos(a + 2 * t), .055 * math.sin(a + 2 * t), h)
        dolly(u, (.95, -.75, .95), (-.35, -1.05, 1.45), (.0, 3.2, 1.15), (.10, 3.3, 1.45), 23, (.06, -.06))
        return {}
    return anim


def s_straw(S, T):
    """Burghi sticks a straw as long as himself through the bubble and drinks the sea; his cheeks grow round, his rust spots begin to gleam, the lamp on his head flares up; he hiccups: a small magnet flies out, and two spoons stick to him."""
    _deep(1.15, 7)
    BB = _bub(1.0)
    b = S0.burghi()
    ST = K.tube("str", [(0, 0, 0)] * 8, .024, K.pbr("s_yel", (.62, .36, .045), .4, coat=1.), None)
    SR = [ring(K.pbr("s_grc", (.035, .20, .11), .4), None, (0, 0, -9), .026, .007) for _ in range(9)]
    r = random.Random(4)
    fe = K.pbr("s_iro", (.44, .12, .035), .3, metal=.5, coat=1., emit=(1, .30, .06), es=.35)
    FE = [(ball(fe, None, (0, 0, -9), r.uniform(.012, .032)), r.random(), r.uniform(0, 2 * PI), r.uniform(.5, 1.6)) for _ in range(110)]
    LL = K.light("POINT", (0, 0, 0), 1, (1, .78, .40), .06)
    LL.visible_glossy = False
    SP = []
    for i in range(3):
        E = K.empty("spn", (0, 0, -9))
        sm = K.pbr("s_stl", (.55, .56, .46), .15, metal=.9)
        ball(sm, E, (0, 0, .13), (.040, .010, .055))
        K.tube("spn", [(0, 0, .08), (0, .01, 0), (0, 0, -.12)], .009, sm, E, [1., .7, 1.3])
        SP.append(E)
    HI = [(ball(K.pbr("s_bub", (.70, .86, .66), .02, coat=1., alpha=.3), None, (0, 0, -9), .05), i / 9) for i in range(9)]
    keylight(1.2, (0, 2.8, 1.1))

    def anim(t, lt, u):
        dr = seg(u, .16, .22) * (1 - seg(u, .66, .69))
        x, zz = .38 + .03 * math.sin(1.6 * t), .22 + .04 * math.sin(1.2 * t)
        full = ease(seg(u, .20, .66))
        hic = [math.exp(-9 * abs(u - c) * 4) * (u >= c) for c in (.74, .86)]
        hp = sum(hic)
        BB.location = (x, 2.8, zz + .78)
        BB.scale = (1.0 + .06 * hp, 1.0 + .06 * hp, 1.0 + .04 * math.sin(5 * t) * dr)
        b.scale = (1 + .12 * full + .06 * hp, 1 + .12 * full + .06 * hp, 1 + .04 * full)
        bu(T, t, lt, b, x, 2.8, -.25, z=zz + .10 * hp, look=(-.5 * dr, -.3 * dr), wide=lerp(.7, 1.3, max(full * .6, min(1, hp))), brow=.6 + .5 * hp, tilt=.05 * math.sin(6 * t) * dr, arms=(1.2, 1.9), blink=lt - 1.)
        P_ = [Vector((x - .08, 2.40, zz + .98)), Vector((x - .32, 2.20, zz + 1.10)), Vector((x - .62, 2.10, zz + 1.02)), Vector((x - .90, 2.10, zz + .72)), Vector((x - 1.10, 2.15, zz + .48))]
        q = [P_[0].lerp(P_[1], .0)] + P_[1:2] + [P_[1].lerp(P_[2], .5)] + P_[2:3] + [P_[2].lerp(P_[3], .5)] + P_[3:4] + [P_[3].lerp(P_[4], .5)] + P_[4:]
        if u > .69:
            q = [p + Vector((-.5 * seg(u, .69, .80), 0, -.5 * seg(u, .69, .80))) for p in q]
        A.pts(ST, [tuple(p) for p in q])
        for i, o in enumerate(SR):
            f = (i + .5) / 9 * 7
            j = int(f)
            p = q[j].lerp(q[j + 1], f - j)
            o.location = p
            o.rotation_euler = (q[j + 1] - q[j]).to_track_quat("Z", "Y").to_euler()
        tip = P_[4]
        for o, p, a, v in FE:
            f = (p + .55 * lt) % 1
            if dr > .5:
                k = 1 - f
                o.location = (tip.x + (.95 * v * k) * math.cos(a + 3 * f), tip.y + .5 * k * math.sin(2 * a), max(.05, tip.z + (.75 * v * k) * math.sin(a + 3 * f)))
            else:
                o.location = (tip.x + 1.1 * v * math.cos(a) + .1 * math.sin(t + a), tip.y + .8 + .5 * math.sin(2 * a), .3 + abs(1.3 * v * math.sin(a)))
        LL.location = (x, 2.45, zz + 1.42)
        LL.data.energy = .5 + 26 * full * (.7 + .3 * math.sin(11 * t)) + 30 * min(1, hp)
        for i, E in enumerate(SP):
            k = seg(u, .78 + .05 * i, .84 + .05 * i) ** 2
            p0 = Vector(((-2.4, 2.6, -2.2)[i], 2.2, (.6, 1.5, 1.9)[i]))
            p1 = Vector((x + (-.30, .33, .10)[i], (2.50, 2.50, 2.44)[i], zz + (.62, .80, .45)[i]))
            E.location = p0.lerp(p1, k) if u > .76 else (0, 0, -9)
            E.rotation_euler = (0, lerp(5, (.7, -.6, 1.4)[i], k), 0)
        for o, p in HI:
            f = seg(u, .74 + .02 * p * 9, .95)
            o.location = (x - .05 + .08 * math.sin(9 * p + 5 * f), 2.38, zz + 1.05 + 1.0 * f) if 0 < f < 1 else (0, 0, -9)
        dolly(u, (-.95, -.50, 1.05), (.45, -.55, 1.40), (.02, 2.7, .98), (.12, 2.7, 1.02), 27, (-.06, .05))
        return {}
    return anim


def _quilt(i=0, s=1., par=None):
    """Dickinsonia: a soft flat oval with ribs. Returns (E, mesh, put(t))."""
    E = K.empty("qui", (0, 0, 0), par)
    E.scale = (s,) * 3
    n, m = 90, 14
    a, f = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    o = K.mesh("qui", np.zeros((n * m, 3)), OK.grid(n, m), K.pbr("s_qu%d" % (i % 4), ((.46, .20, .055), (.13, .30, .16), (.55, .40, .13), (.36, .095, .040))[i % 4], .45, bump=.3, bscale=12, sss=.45, coat=.5, col2=((.58, .32, .10), (.22, .38, .19), (.64, .50, .22), (.48, .18, .07))[i % 4], cscale=2.), E)

    def put(t, amp=1.):
        r_ = 1 + .10 * np.cos(2 * a)
        x, y = .42 * r_ * f * np.cos(a), .32 * r_ * f * np.sin(a)
        rib = .018 * np.abs(np.sin(13 * a)) * np.clip(4 * f, 0, 1)
        z = .10 * (1 - f ** 3) + rib * (1 - f ** 6) + .035 * amp * np.sin(5 * x - 3 * t + i) * f
        A.put(o, np.stack([x, y, z + .01], -1).reshape(-1, 3))
    return E, put


def _slug(i=0, s=1., par=None):
    """A soft worm-like creature with big shy eyes. Returns put(t, loc, yaw, look, wide, blink, brow, up)."""
    E = K.empty("slg", (0, 0, 0), par)
    E.scale = (s,) * 3
    n, m = 40, 24
    a, f = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    o = K.mesh("slg", np.zeros((n * m, 3)), OK.grid(n, m), K.pbr("s_sl%d" % (i % 3), ((.52, .33, .10), (.16, .32, .17), (.50, .17, .060))[i % 3], .35, bump=.25, bscale=10, sss=.5, coat=.6, col2=((.64, .46, .18), (.26, .42, .21), (.60, .27, .10))[i % 3], cscale=2.), E)
    Y = S0.Eyes(E, (0, 0, 0), .95, gap=.095, brow=K.pbr("s_wbr", (.09, .075, .045), .8))
    FT = [(ball(o.data.materials[0], E, (0, 0, 0), (.045, .035, .055)), q, j) for q in (-1, 1) for j in range(4)]

    def put(t, loc, yaw=0., look=(0, 0), wide=.9, blink=9., brow=.6, up=0.):
        E.location, E.rotation_euler = loc, (0, 0, yaw)
        # an egg-like, upright soft body, wide below, with a wobble
        r = np.interp(f, [0, .05, .3, .7, .92, 1], [.0, .22, .25, .21, .13, 0]) * (1 + .05 * np.sin(6 * f * 3 - 4 * t))
        z = .56 * f * (1 + .05 * math.sin(3 * t + i) + .25 * up)
        A.put(o, np.stack([r * np.cos(a) + .03 * np.sin(3 * f + 2 * t), 1.05 * r * np.sin(a) + .22 * (1 - f) ** 3 * np.sin(a).clip(0), z + .05], -1).reshape(-1, 3))
        Y.E.location = (.03 * math.sin(3 * .65 + 2 * t), -.235, .05 + .56 * .66 * (1 + .25 * up))
        Y.put(look, wide, blink, brow)
        for q_, q, j in FT:
            q_.location = (q * (.17 + .02 * (j % 2)), -.12 + .10 * j, .045 + .025 * max(0, math.sin(7 * t + 1.5 * j + q)))
    return E, put


def s_soft(S, T):
    """A garden of soft beings: quilts that creep like flat cushions, leaves that wave, jelly bells; Ziad pokes one with a finger through the wall of the bubble: it wobbles, giggles, and the wobble goes on from one to the next through the whole garden."""
    _deep(1.2, 9)
    r = random.Random(5)
    QL = [(_quilt(i, r.uniform(.8, 1.5)), r.uniform(-2.9, 2.9), r.uniform(3.2, 7.5), r.uniform(0, 6)) for i in range(9)]
    SL = [(_slug(i, (1., .8, .9)[i]), (.62, 1.45, 2.05)[i], (2.65, 3.3, 2.75)[i]) for i in range(3)]
    JL = []
    for i in range(6):
        E = K.empty("jel", (0, 0, 0))
        m = K.pbr("s_je%d" % (i % 3), ((.62, .50, .22), (.22, .42, .26), (.58, .26, .10))[i % 3], .15, coat=1., alpha=.55, sss=.3)
        V.lathe("jel", [(0, .22), (.10, .21), (.20, .14), (.24, .02), (.22, .0), (.15, .08), (0, .13)], m, E, n=40, wave=.05, k=8)
        TN = [K.tube("jet", [(0, 0, 0)] * 6, .008, m, E, [1, .9, .8, .6, .4, .2]) for _ in range(7)]
        JL.append((E, TN, r.uniform(-3, 3.2), r.uniform(3.8, 7), r.uniform(1.4, 2.6), i))
    BB = _bub(1.06)
    z = S0.ziad()
    keylight(1.2, (0, 2.8, 1.0))

    def anim(t, lt, u):
        wv = lambda x: math.exp(-((lt - .32 * lt / max(u, 1e-6) - .45 * (x + .1)) / .45) ** 2) if u > .30 else 0
        for ((E, put), x, y, p) in QL:
            E.location = (x + .12 * math.sin(.4 * t + p), y, .02)
            E.rotation_euler = (0, 0, p + .1 * math.sin(.3 * t))
            put(t + p, 1 + 3 * wv(x))
        for i, ((E, put), x, y) in enumerate(SL):
            w = wv(x)
            put(t + i, (x, y, 0), -.35 - .1 * i, look=(-.6, .2), wide=.9 + .5 * w, brow=.7, blink=lt - .8 - .5 * i, up=.8 * w * math.sin(16 * t))
        for E, TN, x, y, zz, i in JL:
            pl = .5 + .5 * math.sin(2.2 * t + i)
            E.location = (x + .2 * math.sin(.4 * t + i), y, zz + .12 * pl)
            E.scale = (1.3 - .15 * pl, 1.3 - .15 * pl, 1.2 + .25 * pl)
            for j, o in enumerate(TN):
                a = 2 * PI * j / 7
                A.pts(o, [(.15 * math.cos(a) + .03 * math.sin(2 * t + 1.2 * k + j), .15 * math.sin(a), .05 - .09 * k) for k in range(6)])
        x, zz = -.88 + .03 * math.sin(1.5 * t), .10 + .03 * math.sin(1.2 * t)
        BB.location, BB.scale = (x, 2.8, zz + .98), (1, 1, 1.12)
        z.location = (x, 2.85, zz)
        pk = ease(seg(u, .20, .30)) * (1 - ease(seg(u, .40, .55)))
        zi(T, t, z, (lerp(.34, 1.02, pk), -.34, lerp(1.0, .72, pk), .4, 0), (-.24, -.28, 1.08, -.1, .2), 1, yaw=.50, pitch=.22, lean=.14 * pk, brows=.8, blink=lt - .8)
        dolly(u, (1.15, -.85, 1.15), (.05, -1.05, 1.45), (.10, 3.1, .95), (.30, 3.2, .90), 24, (.06, -.05))
        return {}
    return anim


def _shell(kind=0, par=None, s=1.):
    """First hard things: 0 a pointed cap, 1 a stack of cones (Cloudina), 2 a coiled shell, 3 plates."""
    E = K.empty("shl", (0, 0, 0), par)
    E.scale = (s,) * 3
    m = K.pbr("s_nac%d" % (kind % 4), ((.70, .56, .30), (.62, .47, .26), (.55, .25, .10), (.40, .44, .24))[kind % 4], .12, coat=1., bump=.4, bscale=9, col2=((.80, .70, .46), (.74, .62, .38), (.70, .42, .19), (.54, .56, .34))[kind % 4], cscale=3., sss=.2)
    if kind == 0:
        V.lathe("shl", [(.29, 0), (.31, .03), (.305, .09), (.32, .105), (.29, .17), (.295, .185), (.24, .245), (.24, .258), (.16, .305), (.155, .315), (.06, .345), (0, .35)], m, E, n=90, wave=.05, k=11)
    elif kind == 1:
        for j in range(6):
            V.lathe("shl", [(.075 + .012 * j, .0), (.12 + .014 * j, .14), (.105 + .014 * j, .14), (.05, .02)], m, E, n=40).location = (.012 * math.sin(2 * j), 0, .095 * j)
    elif kind == 2:
        aa = np.linspace(0, 15, 90)
        K.tube("shl", [(.26 * math.exp(-.12 * a) * math.cos(a), .05 * a / 15, .24 + .26 * math.exp(-.12 * a) * math.sin(a)) for a in aa], .13, m, E, [math.exp(-.12 * a) for a in aa])
    else:
        for j in range(5):
            V.lathe("shl", [(0, .20), (.13, .18), (.24, .07), (.25, 0), (.235, 0), (.12, .15), (0, .17)], m, E, n=40, sy=.6).location = (0, -.16 + .10 * j, .03 * math.sin(PI * j / 4))
    return E


def s_puton(S, T):
    """The smallest of them looks to the left, looks to the right, pulls something white from the sand, tries it on as a hat: click; it knocks on it: tock, tock; hard!; it straightens up, twice as tall; Burghi presses his nose flat against the bubble."""
    _deep(1.2, 11)
    E, put = _slug(0, 1.35)
    H_ = _shell(0, None, 1.15)
    BB = _bub(.96)
    b = S0.burghi()
    r = random.Random(3)
    gm = glow("s_ca", (1, .72, .26), 1.6)
    DT = [(ball(gm, None, (0, 0, -9), r.uniform(.006, .014)), r.random(), r.uniform(0, 2 * PI), r.uniform(.3, 1.)) for _ in range(60)]
    SP = K.light("SPOT", (-.8, 1.6, 4.2), 420, (1, .90, .62), .15, (-.55, 2.55, .4), angle=26, blend=.7)
    SP.visible_glossy = False
    QL = [(_quilt(i, 1.1), x, y) for i, x, y in ((1, -2.4, 4.4), (2, 2.6, 4.8), (3, .4, 5.6))]
    keylight(1.05, (0, 2.8, 1.0))

    def anim(t, lt, u):
        for (q, pq), x, y in QL:
            q.location = (x, y, .02)
            pq(t + x)
        lk = -.9 if u < .12 else .9 if u < .24 else 0
        up = ease(seg(u, .62, .72))
        dn = ease(seg(u, .24, .32)) * (1 - ease(seg(u, .36, .46)))
        put(t, (-.55, 2.55, .0), .12, look=(lk, .1 - .8 * dn), wide=1. + .3 * up, brow=.8 - 1. * (u < .24), blink=lt - 1.9, up=-.35 * dn + .9 * up)
        top = .05 + .56 * (1 + .25 * (-.35 * dn + .9 * up)) + .012
        zc = 1.35 * top - .10
        k = ease(seg(u, .34, .50))
        cl = seg(u, .50, .54)
        tk = sum(math.exp(-((u - c) / .008) ** 2) for c in (.76, .80, .86, .89))
        H_.location = Vector((-.10, 2.25, -.05)).lerp(Vector((-.53, 2.50, zc + .32)), k) + Vector((0, 0, -.32 * cl * cl - .02 * tk))
        H_.rotation_euler = (0, lerp(1.4, .10, k), 2 * (1 - k))
        for o, p, a, v in DT:
            f = (p + .6 * lt) % 1
            q = .9 * v * (1 - f)
            o.location = (-.53 + q * math.cos(a), 2.45 + .3 * q * math.sin(2 * a), zc + .12 + q * math.sin(a)) if .50 < u < .75 else (0, 0, -9)
        x, zz = .98 - .10 * ease(seg(u, .5, .7)), .18 + .04 * math.sin(1.3 * t)
        sq = ease(seg(u, .52, .66))
        BB.location, BB.scale = (x, 2.85, zz + .76), (.98 + .04 * sq, .98, .96)
        bu(T, t, lt, b, x - .22 * sq, 2.72, -.75, z=zz, look=(-.7, -.3), wide=lerp(.9, 1.45, sq), brow=lerp(.3, 1.2, sq), tilt=-.12 * sq, arms=(1.5 + .5 * sq, 1.5 + .5 * sq), blink=lt - 1.)
        dolly(u, (.45, -.35, .85), (-.35, -.05, 1.15), (.05, 2.7, .78), (.0, 2.7, .82), 28, (.05, -.05))
        return {}
    return anim


def s_tailor(S, T):
    """A tailor's shop on the sea floor: from above golden threads of dissolved rock come down, run over a spindle, and out come shells: caps, cones, coils, plates; on the rails they hang in rows; a queue of soft customers with a number in the hand; Ziad measures one round the belly."""
    _deep(1.15, 13, False)
    r = random.Random(4)
    for zz in (1.15, 1.95):                                                              # rails with finished shells
        K.tube("ral", [(-2.7, 5.1, zz), (0, 5.3, zz), (2.7, 5.1, zz)], .022, O.BRASS(), None)
        for i in range(11):
            x = -2.5 + .5 * i
            E = _shell((i + int(zz * 3)) % 4, None, .72)
            E.location, E.rotation_euler = (x, 5.18, zz - .32), (0, .1 * math.sin(3 * i), .3 * math.sin(5 * i))
            K.tube("hok", [(x, 5.18, zz), (x, 5.18, zz - .08)], .007, O.BRASS(), None)
    for x in (-2.75, 2.75):
        cyl(O.BRASS(), None, (x, 5.1, 1.0), .03, 2.0)
    hb(ROCK(3), None, (.95, 3.5, .28), (.75, .38, .28), bevel=.05)
    hb(S0.WAL(0), None, (.95, 3.45, .58), (.82, .44, .03), bevel=.01)
    SPD = K.empty("spd", (.95, 3.40, .62))
    cyl(O.BRASS(), SPD, (0, 0, .20), .016, .42)
    cyl(O.BRASS(), SPD, (0, 0, .02), .16, .03)
    CN = K.empty("cn", (0, 0, .06), SPD)
    V.lathe("cn", [(.29, 0), (.31, .03), (.305, .09), (.32, .105), (.29, .17), (.295, .185), (.24, .245), (.24, .258), (.16, .305), (.155, .315), (.06, .345), (0, .35)], K.pbr("s_nac0", (.70, .56, .30), .12, coat=1., col2=(.80, .70, .46), sss=.2), CN, n=90, wave=.05, k=11)
    gm = glow("s_ca", (1, .72, .26), 1.6)
    TH = [(K.tube("thr", [(0, 0, 0)] * 30, .007, gm, None), 2 * PI * i / 7) for i in range(7)]
    SL = [(_slug(i % 3, (1.15, .95, 1.05, .9)[i]), i) for i in range(4)]
    BB = _bub(1.06)
    z = S0.ziad()
    TP = K.tube("tap", [(0, 0, 0)] * 24, .010, K.pbr("s_yel", (.62, .36, .045), .5), None)
    keylight(1.15, (0, 2.8, 1.0))

    def anim(t, lt, u):
        w = (lt * .55) % 1
        CN.scale = (1, 1, max(.02, min(1, 1.25 * w)))
        CN.rotation_euler = (0, 0, 14 * t)
        SPD.rotation_euler = (0, 0, 0)
        zt = .68 + .37 * min(1, 1.25 * w)
        for o, a in TH:
            Q = []
            for j in range(30):
                f = j / 29
                R_ = .10 + .9 * f ** 1.6
                aa = a + 5 * (1 - f) + 2.2 * t
                Q.append((.95 + R_ * math.cos(aa), 3.4 + R_ * math.sin(aa) * .7, zt + 3.2 * f ** 1.2))
            A.pts(o, Q)
        for i, ((E, put), k) in enumerate(SL):
            x, y = ((-.10, 2.55), (.15, 4.35), (-.45, 4.45), (2.15, 3.0))[i]
            put(t + 1.3 * i, (x, y, .05 * abs(math.sin(3 * t + i)) * (i > 0)), (-.3, .5, .4, -.6)[i], look=((-.6, .3), (.6, .2), (.5, .2), (-.6, .1))[i], wide=1., brow=.8, blink=lt - .7 - .5 * i)
        x, zz = -1.18 + .02 * math.sin(1.5 * t), .06 + .03 * math.sin(1.2 * t)
        BB.location, BB.scale = (x, 2.85, zz + .98), (1, 1, 1.12)
        z.location = (x, 2.85, zz)
        zi(T, t, z, (1.02, -.46, .60 + .02 * math.sin(3 * t), .3, 0), (.60, -.50, .72, .2, 0), 1, yaw=.45, pitch=.26, lean=.16, brows=.7, blink=lt - .8)
        g = seg(u, .10, .40)
        A.pts(TP, [(-.10 + .305 * math.cos(-2.4 + 2 * PI * g * j / 23), 2.55 + .32 * math.sin(-2.4 + 2 * PI * g * j / 23), .33 + .01 * math.sin(3 * t)) for j in range(24)])
        dolly(u, (.95, -.90, 1.25), (-.35, -1.10, 1.50), (.10, 3.3, 1.02), (.15, 3.4, 1.05), 24, (.06, -.05))
        return {}
    return anim


def _trilo(i=0, s=1., par=None):
    """A trilobite, proud of its plates. Returns (E, put(t))."""
    E = K.empty("tri", (0, 0, 0), par)
    E.scale = (s,) * 3
    c = ((.50, .20, .060), (.16, .28, .13), (.55, .40, .14))[i % 3]
    m, m2 = K.pbr("s_tr%d" % (i % 3), c, .25, coat=1., bump=.3, bscale=12, col2=tuple(1.35 * q for q in c), cscale=3.), K.pbr("s_tk%d" % (i % 3), tuple(.55 * q for q in c), .3, coat=.8)
    ball(m, E, (0, -.30, .10), (.27, .20, .10))
    ball(m2, E, (0, -.30, .155), (.105, .15, .075))
    SG = []
    for j in range(9):
        g = K.empty("trs", (0, -.12 + .075 * j, .07), E)
        w = .25 - .018 * j
        for q in (-1, 1):
            ball(m, g, (q * w * .55, 0, .012), (w * .58, .042, .050), (0, q * .30, 0))
        ball(m2, g, (0, 0, .045), (.085 - .005 * j, .040, .050))
        SG.append((g, j))
    ball(m, E, (0, .60, .06), (.11, .10, .05))
    Y = S0.Eyes(E, (0, -.40, .22), .72, gap=.13, brow=m2)
    LG = [(K.tube("trl", [(q * .15, 0, 0), (q * .26, -.01, .015), (q * .33, -.03, -.06)], .010, m2, SG[j][0], [1.2, 1, .5]), q, j) for q in (-1, 1) for j in range(8)]
    for q in (-1, 1):
        K.tube("tra", [(q * .06, -.46, .08), (q * .16, -.62, .16), (q * .26, -.72, .12)], .009, m2, E, [1.2, .8, .3])

    def put(t, look=(0, 0), wide=.8, blink=9., brow=.3):
        for g, j in SG:
            g.location.z = .07 + .012 * math.sin(6 * t - .8 * j)
        for o, q, j in LG:
            o.rotation_euler = (.35 * math.sin(9 * t - .9 * j + q), 0, .25 * math.cos(9 * t - .9 * j + q))
        Y.put(look, wide, blink, brow)
    return E, put


def s_parade(S, T):
    """A fashion show: over a cat walk of stone struts the new collection: the cap, the coil, a trilobite in full armour, and last, from the dark, a mouth: a ring of teeth, spiky and round like a lamp shade; Burghi claps, and stops clapping."""
    _deep(1.0, 15, False)
    for i in range(12):
        hb(ROCK((3, 1, 0, 5)[i % 4]), None, (.25, 2.0 + .8 * i, .10), (.72, .39, .10), bevel=.03)
    for q in (-1, 1):
        for i in range(9):
            ball(glow("s_blb2", (1, .70, .32), 4.), None, (.25 + q * .80, 1.9 + .95 * i, .12), .04)
    MD = []
    for i, kd in enumerate((0, 2, 3)):
        E, put = _slug(i, 1.0)
        sh = _shell(kd, None, 1.0)
        MD.append((E, put, sh, kd, i))
    TR = _trilo(0, 1.3)
    # the mouth: a ring of plates with teeth
    MT = K.empty("mth", (0, 0, 0))
    dm = K.pbr("s_mtd", (.11, .040, .022), .4, coat=.7, bump=.6, bscale=5, col2=(.22, .075, .035), cscale=2.)
    ball(dm, MT, (0, .75, .0), (1.05, 1.0, .85))
    ball(mat("s_voi", (.004, .006, .005), 1.), MT, (0, -.08, 0), (.50, .22, .50))
    TT = []
    iv = K.pbr("s_ivt", (.70, .58, .32), .15, coat=1.)
    for i in range(20):
        a = 2 * PI * i / 20
        ball(dm, MT, (.60 * math.cos(a), -.16, .60 * math.sin(a)), (.13, .10, .13))
        g = K.empty("tth", (.56 * math.cos(a), -.24, .56 * math.sin(a)), MT)
        g.rotation_euler = (0, -a - PI / 2, 0)
        K.prim("cone", "tth", iv, g, loc=(0, 0, .13), radius1=.060, radius2=.004, depth=.28 if i % 5 else .40, vertices=16)
        TT.append((g, a))
    EY = S0.Eyes(MT, (0, -.18, .92), 2.6, gap=.17, brow=dm)
    BB = _bub(.95)
    b = S0.burghi()
    keylight(1.05, (0, 2.8, 1.0))

    def anim(t, lt, u):
        for E, put, sh, kd, i in MD:
            y = 9.0 - 9.5 * seg(u, -.10 + .13 * i, .62 + .13 * i)
            x = .25 + .12 * math.sin(5 * t + i) + 1.5 * max(0, 3.4 - y)
            z_ = .20 + .05 * abs(math.sin(5 * t + i))
            put(t + i, (x, y, z_), .25 * math.sin(5 * t + i), look=(-.4, .2), wide=.6, brow=.9, blink=lt - .8 - .4 * i)
            sh.location = (x, y + (.05 if kd != 0 else .02), z_ + (.42 if kd else .52))
            sh.rotation_euler = (0, .10 * math.sin(5 * t + i), .25 * math.sin(5 * t + i))
        y = 9.6 - 6.6 * seg(u, .26, .80)
        TR[0].location, TR[0].rotation_euler = (.25 + .10 * math.sin(3 * t), y, .22), (0, 0, .15 * math.sin(3 * t))
        TR[1](t, look=(-.3, .2), wide=.7, brow=-.2, blink=lt - 1.1)
        k = ease(seg(u, .66, .90))
        MT.location = (.45, lerp(12.5, 5.0, k), lerp(1.4, 1.55, k) + .05 * math.sin(2 * t))
        op = .5 + .5 * math.sin(7 * t)
        for g, a in TT:
            q = .56 - .10 * op
            g.location = (q * math.cos(a), -.24, q * math.sin(a))
        EY.put((-.3, -.5), .5, lt - 2., -1.)
        x, zz = -1.10 - .15 * k, .16 + .04 * math.sin(1.3 * t)
        BB.location, BB.scale = (x, 2.75, zz + .74), (.95,) * 3
        cl = abs(math.sin(9 * lt)) * (1 - seg(u, .76, .80))
        bu(T, t, lt, b, x, 2.75, .35, z=zz, look=(.6, .2), wide=lerp(.9, 1.45, seg(u, .78, .84)), brow=lerp(.6, 1.2, seg(u, .78, .84)), tilt=.04 + .02 * math.sin(40 * t) * k, arms=(1.35 + .35 * cl, 1.35 + .35 * cl), blink=lt - 1.)
        dolly(u, (-.95, -.95, .85), (.35, -1.05, 1.25), (.0, 3.6, .75), (.05, 3.8, .95), 23, (-.07, .06))
        return {}
    return anim


def s_teeth(S, T):
    """Ziad freezes; behind him in the dark water one tooth after the other lights up, like lamps in a street; one breaks off, drifts down like a feather into his open hand; he looks at it, touches his own cheek, and a lamp seems to go on in his face."""
    _deep(.62, 17)
    r = random.Random(4)
    iv = K.pbr("s_ivg", (.72, .62, .38), .15, coat=1., emit=(1, .78, .40), es=.0)
    TT = []
    for i in range(16):                                                                   # a gate of teeth, up and down
        a = -1.25 + 2.5 * (i // 2) / 7
        up = i % 2
        m = K.pbr("s_iv%d" % i, (.72, .62, .38), .15, coat=1., emit=(1, .78, .40), es=0.)
        x = .10 + 2.35 * math.sin(a) + .12 * up
        y = 6.6 - 1.1 * math.cos(a)
        h = .95 - .25 * abs(math.sin(a))
        o = K.prim("cone", "tth", m, None, loc=(x, y, 2.75 - h / 2 if up else .15 + h / 2), rot=(PI if up else 0, 0, 0), radius1=.24, radius2=.012, depth=h, vertices=30)
        TT.append((o, m, i))
    for zz in (2.95, .08):
        K.tube("gum", [(.10 + 2.45 * math.sin(a), 6.7 - 1.1 * math.cos(a), zz) for a in np.linspace(-1.35, 1.35, 30)], .24, K.pbr("s_gum", (.26, .055, .030), .4, coat=.8, bump=.4, bscale=6), None)
    tm = K.pbr("s_ivh", (.76, .68, .46), .12, coat=1., emit=(1, .80, .44), es=.5)
    TH = K.empty("tot", (0, 0, 0))
    ball(tm, TH, (0, 0, .05), (.060, .050, .055))
    for q in (-1, 1):
        ball(tm, TH, (q * .028, 0, .085), (.034, .040, .026))
        K.prim("cone", "tot", tm, TH, loc=(q * .028, 0, -.035), rot=(PI, 0, 0), radius1=.028, radius2=.006, depth=.11, vertices=20)
    LL = K.light("POINT", (0, 0, 0), 3, (1, .80, .44), .06)
    LL.visible_glossy = False
    BB = _bub(1.10)
    z = S0.ziad()
    keylight(.95, (0, 2.7, 1.3))

    def anim(t, lt, u):
        for o, m, i in TT:
            k = seg(u, .10 + .028 * i, .15 + .028 * i)
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .75 * k * (1 + .15 * math.sin(9 * t + i))
        x, zz = -.10, .05 + .02 * math.sin(1.2 * t)
        BB.location, BB.scale = (x, 2.75, zz + 1.0), (1, 1, 1.12)
        z.location = (x, 2.80, zz)
        f = seg(u, .28, .66)
        hd = Vector((x + .34, 2.40, zz + 1.12))
        TH.location = Vector((hd.x + .30 * math.sin(7 * f) * (1 - f), hd.y - .02, lerp(2.7, hd.z + .13, f))) if u > .28 else Vector((0, 0, -9))
        TH.rotation_euler = (0, .7 * math.sin(7 * f + 1) * (1 - f), 1.5 * f + .5 * t * (f >= 1))
        LL.location = TH.location + Vector((0, -.15, .05))
        LL.data.energy = 3 + 5 * seg(u, .66, .80)
        c = ease(seg(u, .74, .86))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (lerp(-.24, -.09, c), lerp(-.28, -.24, c), lerp(1.05, 1.50, c), lerp(-.1, .1, c), lerp(.1, .8, c)), 1, yaw=.15 * math.sin(.8 * t) * (1 - f) + .12, pitch=.10 * f, brows=lerp(.2, 1., seg(u, .70, .82)), blink=lt - 1.1)
        dolly(u, (-.55, -.05, 1.50), (.18, .55, 1.62), (-.05, 2.9, 1.32), (-.02, 2.85, 1.42), 28, (-.04, .03))
        return {}
    return anim
