"""FILM 44, scene 6: a cannon in the sea.

Lines: 0 B sea... then sea... then sea! when do we arrive, Ziad? | 1 Z after four hours... a small island appeared! | 2 B and on it a man shouts: a ship is firing its guns! | 3 Z they took him for a cannon... in a ship nearby! | 4 B nearby?! we've crossed a whole ocean! | 5 Z four thousand eight hundred kilometres! and a human ear heard him! | 6 B as if I shouted in Baghdad... and somebody heard me in London! | 7 Z we know of no sound before him... that was heard from so far! | 8 B Ziad! the passenger is shrinking! he's like a pillow now!"""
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
    from lake import rowboat
    from milpa import glow
    from post import CREAM, INK, LEATHER
    import strata as S0
    import taxi as T0
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "Wikipedia"), (5, 5, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_sea)), dict(t0=w(1) - .3, f=live(s_dot)), dict(t0=w(2) - .3, f=live(s_man)), dict(t0=w(3) - .3, f=live(s_gun)),
            dict(t0=w(4) - .3, f=live(s_ocean)), dict(t0=w(5) - .3, f=live(s_ear)), dict(t0=w(6) - .3, f=live(s_shout)), dict(t0=w(7) - .3, f=live(s_record)),
            dict(t0=w(8) - .3, f=live(s_pillow))]


def _palm(loc, h=1.3, s=1., seed=1, par=None):
    """A bent palm. Returns put(t, k): k = how hard the push bends it."""
    r = random.Random(seed)
    E = K.empty("plm", loc, par)
    lean = r.uniform(-.25, .25)
    P0 = [(lean * (i / 9) ** 2 * h, 0, h * i / 9) for i in range(10)]
    K.tube("plm", P0, .055 * s, O.WOOD(1), E, [1 - .05 * i for i in range(10)])
    TP = K.empty("plt", P0[-1], E)
    g = K.pbr("t_plm", (.10, .24, .045), .6)
    for i in range(9):
        a = i * 2 * PI / 9 + r.uniform(-.2, .2)
        n = 9
        V_, F = [], []
        for j in range(n):
            f = j / (n - 1)
            q = .72 * s * f
            zz = .20 * s * math.sin(PI * f * .9) - .34 * s * f ** 2
            w = .105 * s * math.sin(PI * min(.98, f + .08)) ** .7
            for sd in (-1, 1):
                V_.append((q * math.cos(a) - sd * w * math.sin(a), q * math.sin(a) + sd * w * math.cos(a), zz - .3 * w))
            V_.append((q * math.cos(a), q * math.sin(a), zz))
        for j in range(n - 1):
            F += [(3 * j, 3 * j + 2, 3 * j + 5, 3 * j + 3), (3 * j + 2, 3 * j + 1, 3 * j + 4, 3 * j + 5)]
        K.mesh("lef", V_, F, g, TP)
    for i in range(3):
        ball(O.WOOD(1), TP, (.09 * math.cos(2 * i), .09 * math.sin(2 * i), -.05), .06 * s)

    def put(t, k=0.):
        E.rotation_euler = (0, .02 * math.sin(1.3 * t + seed) + .22 * k, 0)
        TP.rotation_euler = (0, .05 * math.sin(1.7 * t + seed) + .5 * k, .05 * math.sin(t))
    return put


def s_sea(S, T):
    """Burghi at the wheel with a map as wide as his arms: there is only one blue-green field on it, he turns it round, over: sea too; a drop of sweat; the map flies into Ziad's face; the taxi stubbornly on over endless swell."""
    P.air("wide44", 1.25)
    sea, c = Sea(amp=1.3), clouds(8, 5)
    tr = Trip(T)
    n, m = 26, 18
    a, b_ = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, m))
    pp = K.pbr("t_mpp", (.80, .70, .46), .9)
    MP = K.mesh("map", np.zeros((n * m, 3)), OK.grid(n, m), pp, None)
    MP.modifiers.new("s", "SOLIDIFY").thickness = .006
    MB = K.mesh("map", np.zeros((n * m, 3)), OK.grid(n, m), K.pbr("t_mpb", (.10, .30, .21), .9), None)
    CB = K.empty("cmp", (0, 0, 0))
    ring(O.WOOD(1), CB, (0, 0, 0), .10, .012, (PI / 2, 0, 0))
    NE = hb(S0.TOM(), CB, (0, 0, 0), (.012, .004, .08), bevel=0)
    keylight(1.25, (0, 2.9, 1.4))

    def anim(t, lt, u):
        c(t)
        sea.put(t * 1.2, [])
        fl = ease(seg(u, .72, .80))
        tn = seg(u, .34, .46)
        tr.put(t, lt, (.05, 3.2, .45 + .12 * math.sin(1.6 * t)), .10, .05 * math.sin(1.6 * t + 1), .05 * math.sin(1.1 * t), .30, km=2400 + int(20 * lt), speed=2.8, bm=dict(loc=(0, 1.0, .5), s=1.0, look=(.4 * math.sin(1.2 * t), .2), wide=.9, brow=.4, jaw=.05, amp=.9),
               b=dict(look=(0, -.5 * (1 - fl)), wide=1.05 + .3 * fl, brow=.9, tilt=.12 * math.sin(2.2 * t), arms=(1.95 + .4 * fl, 1.95 + .4 * fl)), zl=(lerp(.30, .12, fl), -.36, lerp(1.10, 1.52, fl), .2, .8), zr=(lerp(-.24, -.10, fl), -.34, lerp(1.04, 1.52, fl), -.1, .8), zk=dict(yaw=.3 * (1 - fl), brows=.8, tilt=.08 * fl * math.sin(14 * t)))
        q = Vector((-.36, 2.55, 1.20 + .05 * math.sin(1.6 * t))).lerp(Vector((.44, 2.72, 1.98)), fl)
        w, h = .42 * lerp(1, .60, fl), .26 * lerp(1, .85, fl)
        an = PI * tn
        cu = .10 + .10 * math.sin(3 * t) + .3 * fl
        for o, dy in ((MP, 0), (MB, -.008)):
            X, Y = w * a * math.cos(an * 2) + 0 * b_, cu * w * (a ** 2 - .4) * (1 - 2 * fl) + .02 * np.sin(6 * a + 9 * t)
            X = w * (a * math.cos(an) - b_ * .6 * math.sin(an))
            Z__ = h * (b_ * math.cos(an) + a * 1.0 * math.sin(an))
            k = .93 if dy else 1.
            A.put(o, np.stack([q.x + X * k, q.y + dy + Y, q.z + Z__ * k], -1).reshape(-1, 3))
        CB.location = (q.x + .22, q.y - .08, q.z + .08)
        NE.rotation_euler = (0, 5 * t, 0)
        dolly(u, (-.75, -1.05, 1.65), (.25, -.95, 1.70), (0, 3.1, 1.38), (.04, 3.1, 1.45), 25, (-.06, .06))
        return {}
    return anim


def s_dot(S, T):
    """A clock face as big as the sun lies on the horizon: its hand runs four hours round, the shadow of the taxi runs with it; then a green dot rises out of the haze: an island like a cake with palms; Ziad points."""
    P.air("morn44", 1.25)
    sea = Sea()
    r = random.Random(3)
    CK = K.empty("clk", (-.4, 24, 4.2))
    cyl(glow("t_sun", (1, .52, .10), .95), CK, (0, 0, 0), 3.4, .10, (PI / 2, 0, 0), n=100)
    ring(MUST(), CK, (0, -.06, 0), 3.4, .16, (PI / 2, 0, 0))
    for i in range(12):
        s_ = .36 if i % 3 == 0 else .20
        hb(PETR(), CK, (2.85 * math.sin(i * PI / 6), -.09, 2.85 * math.cos(i * PI / 6)), (.07, .02, s_), (0, i * PI / 6, 0), 0)
    HH = [K.empty("hnd", (0, -.14 - .05 * i, 0), CK) for i in range(2)]
    hb(PETR(), HH[0], (0, 0, .75), (.12, .02, .95), bevel=0)
    hb(S0.TOM(), HH[1], (0, 0, 1.15), (.08, .02, 1.35), bevel=0)
    IS = K.empty("isd", (0, 0, 0))
    V.lathe("isd", [(1.7, 0), (1.55, .10), (1.25, .16), (1.10, .46), (.60, .62), (0, .66)], (K.pbr("t_ism", (.11, .24, .055), .9, bump=.8, bscale=6)), IS, n=80, wave=.08, k=5)
    V.lathe("isb", [(1.95, 0), (1.6, .09), (1.2, .12)], K.pbr("t_isb", (.72, .54, .27), .95), IS, n=80, wave=.07, k=5)
    PL = [_palm((r.uniform(-1., 1.), r.uniform(-.8, .3), .45), r.uniform(.8, 1.2), .9, i, IS) for i in range(7)]
    tr = Trip(T, boom=False)
    keylight(1.2, (0, 2.8, 1.4))

    def anim(t, lt, u):
        sea.put(t)
        k = ease(seg(u, .05, .55))
        HH[1].rotation_euler = (0, 8 * PI * k, 0)
        HH[0].rotation_euler = (0, 8 * PI * k / 12, 0)
        e = ease(seg(u, .42, .85))
        IS.location = (2.6, lerp(20, 11.5, e), lerp(-1.6, -.10, e))
        for p in PL:
            p(t, 0)
        pt = seg(u, .55, .66)
        tr.put(t, lt, (-.35, 3.1, .42 + .06 * math.sin(1.5 * t)), 2.75 - .2 * u, 0, .04 * math.sin(1.1 * t), .28, km=lerp(2500, 4800, k), speed=2.2, b=dict(look=(.2, .3), wide=1., brow=.7, arms=(1.3, 1.3)), bp=(-.35, -.16, -2.3), zp=(.37, -.10, -2.3), zl=(lerp(.30, .48, pt), -.30, lerp(1.10, 1.46, pt), .1, .1), zk=dict(yaw=.35, brows=1.))
        dolly(u, (.55, -1.3, 1.65), (-.35, -1.15, 1.85), (.05, 4.2, 1.45), (.30, 4.2, 1.55), 24, (-.05, .05))
        return {}
    return anim


def s_man(S, T):
    """On the beach stands a man in a striped night shirt, shaving foam on half his face, a spy glass at his eye, and shouts over his shoulder; the bell of the watch tower; four soldiers run in with a rowing boat over their heads, in the wrong direction."""
    P.air("morn44", 1.25)
    sea = Sea(y=(-6, 60))
    sd = K.pbr("t_sdn", (.62, .45, .22), .95, bump=.6, bscale=14)
    c, d = np.meshgrid(np.linspace(-8, 8, 70), np.linspace(1.2, 13, 40))
    K.mesh("bch", np.stack([c, d, -.25 + .32 * np.clip((d - 1.2) / 2, 0, 1) ** .7 + .03 * np.sin(1.5 * c) * np.sin(1.1 * d)], -1).reshape(-1, 3), OK.grid(70, 40), sd, None)
    PL = [_palm((x, y, .05), h, 1.2, i) for i, (x, y, h) in enumerate(((-2.9, 5.2, 2.2), (-1.6, 6.6, 2.7), (2.9, 5.6, 2.4), (1.9, 7.4, 2.8), (.2, 8.2, 2.6)))]
    for q in (-1, 1):
        for e in (-.35, .35):
            cyl(O.WOOD(1), None, (2.0 + q * .40, 4.9 + e, 1.0), .04, 2.0)
    hb(O.WOOD(2), None, (2.0, 4.9, 2.0), (.55, .48, .04), bevel=.01)
    BE = K.empty("bel", (2.0, 4.9, 2.95))
    V.lathe("bel", [(.24, -.40), (.21, -.36), (.15, -.12), (.0, 0)], O.BRASS(), BE, n=50)
    for q in (-1, 1):
        cyl(O.WOOD(1), None, (2.0 + q * .40, 4.9, 2.5), .035, 1.0)
    cyl(O.WOOD(1), None, (2.0, 4.9, 3.0), .035, .9, (0, PI / 2, 0))
    f = Z.folk("curator", (-.35, 3.0, .08), 0, 1.05)
    fo = K.pbr("t_foa", (.80, .76, .60), .95, bump=.7, bscale=40)
    r = random.Random(3)
    for i in range(12):
        a = r.uniform(-.1, 1.4)
        ball(fo, f.H, (.24 * math.sin(a), -.24 * math.cos(a), .0 + r.uniform(-.10, .02)), r.uniform(.045, .07))
    SG = K.empty("spy", (0, 0, 0))
    for i, (r_, y) in enumerate(((.038, 0), (.048, -.17), (.060, -.35))):
        cyl(O.BRASS() if i % 2 else S0.LEATHER(), SG, (0, y, 0), r_, .19, (PI / 2, 0, 0))
    SO = [Z.folk(k, (0, 0, 0), PI / 2, .85) for k in ("officer", "sailor", "officer", "sailor")]
    BO = rowboat((0, 0, 0), 0, .95, (.05, .17, .14))
    keylight(1.3, (0, 2.8, 1.4))

    def anim(t, lt, u):
        sea.put(t)
        for i, p in enumerate(PL):
            p(t, .15)
        BE.rotation_euler = (0, .55 * math.sin(7 * t), 0)
        x = lerp(-5.2, 3.8, u)
        for i, s_ in enumerate(SO):
            k = math.sin(11 * t + i)
            s_.R.location = (x - 1.15 + .75 * i, 4.15, .08 + .07 * abs(k))
            s_.R.rotation_euler = (0, 0, PI / 2)
            s_.pose(t + i, look=(.3 * k, .2), wide=1.1, brow=.8, yaw=0, nod=0, tilt=.10 * k, lean=.12, talk=.3, blink=9, a=(.24, -.05, 1.34), b=(-.24, -.05, 1.34), bob=0)
        BO.location = (x, 4.15, 1.55 + .05 * abs(math.sin(11 * t)))
        BO.rotation_euler = (PI + .05 * math.sin(11 * t), 0, 0)
        sh = seg(u, .30, .36) * (1 - seg(u, .66, .72)) + seg(u, .84, .88)
        f.R.rotation_euler = (0, 0, .25 + .5 * sh)
        f.pose(t, look=(.4 * sh, .1), wide=1.1 + .3 * sh, brow=.8, yaw=.35 * sh, nod=.0, tilt=.06 * math.sin(3 * t), lean=.04, talk=sh * abs(math.sin(13 * t)), blink=9, a=(lerp(.18, .52, sh), lerp(-.52, -.25, sh), lerp(1.26, 1.45, sh)), b=(-.20, -.30, lerp(1.2, .8, sh)), bob=.02)
        SG.location = Vector((-.24, 2.42, 1.42)).lerp(Vector((.22, 2.65, 1.66)), sh)
        SG.rotation_euler = (.06 + .9 * sh, 0, .25 + .9 * sh)
        SG.scale = (1.1,) * 3
        dolly(u, (.65, -1.4, 1.25), (-.35, -1.15, 1.45), (.10, 3.6, 1.25), (.10, 3.6, 1.32), 24, (.05, -.05))
        return {}
    return anim


def s_gun(S, T):
    """The dream of the islanders in a thought cloud over their heads: a toy ship with cannons that shoots smoke rings; the real reason glides past underneath, the Sound with his suitcase, and lifts his hat; nobody looks."""
    P.air("morn44", 1.25)
    sea = Sea()
    hb(MUST(), None, (0, 3.6, -.02), (3.4, .85, .06), bevel=.04)
    FK = [Z.folk(k, (x, 3.75, .04), 0, .92) for k, x in (("curator", -1.7), ("officer", -.95), ("lady", -.2))]
    m = K.pbr("t_thg", (.80, .72, .50), .95, bump=.4, bscale=8)
    for x, zz, s_ in ((-.75, 1.80, .06), (-.55, 1.98, .09), (-.30, 2.18, .13)):
        ball(m, None, (x, 3.7, zz), s_)
    r = random.Random(5)
    for i in range(20):
        a = i * 2 * PI / 20
        ball(m, None, (.75 + 1.25 * math.cos(a), 4.15, 3.02 + .62 * math.sin(a)), (.30, .16, .24))
    hb(K.pbr("t_thb", (.05, .22, .165), .9), None, (.75, 4.2, 3.02), (1.25, .02, .60), bevel=.0)
    SH = K.empty("tsh", (0, 0, 0))
    hl = [(-.75, 0, .22), (.80, 0, .22), (.60, 0, -.05), (-.60, 0, -.05)]
    K.mesh("thl", [(x, q, zz) for q in (-.05, .05) for x, _, zz in hl], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], O.WOOD(1), SH)
    for x in (-.35, .15, .50):
        cyl(O.WOOD(1), SH, (x, 0, .55), .014, .75)
        hb(CREAM(), SH, (x, -.02, .62), (.15, .006, .20), bevel=.003)
    MZ = []
    for x in (-.42, 0, .42):
        cyl(INK(), SH, (x, -.08, .10), .035, .14, (PI / 2, 0, 0))
        MZ.append(x)
    RG = [ring(m, None, (0, 0, -9), 1., .22) for _ in range(3)]
    bm = T0.Boom()
    del r
    keylight(1.3, (0, 3.0, 1.6))

    def anim(t, lt, u):
        sea.put(t)
        sx = .75 + .25 * math.sin(.8 * t)
        SH.location = (sx, 4.08, 2.72 + .04 * math.sin(3 * t))
        SH.rotation_euler = (0, .08 * math.sin(2.2 * t), 0)
        for i, o in enumerate(RG):
            f = (1.1 * lt + i / 3) % 1
            o.location = (sx + MZ[i], 3.95 - .9 * f, 2.85 + .10 * f)
            o.scale = (.05 + .16 * f,) * 3
            o.rotation_euler = (PI / 2, 0, 0)
        for i, f in enumerate(FK):
            f.pose(t + i, look=(.5, .8), wide=1.05, brow=.8, yaw=.35, nod=-.22, tilt=.06 * math.sin(2 * t + i), lean=0, talk=.6 * max(0, math.sin(6 * t + 2 * i)), blink=(t + .8 * i) % 3 - 1, a=(.42, -.30, 1.25 + .05 * math.sin(3 * t + i)) if i != 1 else (.24, -.24, 1.42), b=(-.30, -.28, .72), bob=.01)
        x = lerp(2.9, .95, ease(u))
        bm.put(t, (x, 2.55, .02 + .05 * abs(math.sin(4 * t))), .62, -.35, look=(-.5 + .4 * math.sin(2 * t), .1), wide=.95, brow=.5 + .5 * math.sin(2 * t), jaw=.12, amp=.7, tilt=.06 * math.sin(4 * t), arms=(1.6 + .3 * math.sin(6 * t), .2), blink=lt - 1.2)
        dolly(u, (.35, -1.7, 1.45), (-.25, -1.55, 1.65), (.10, 3.6, 1.72), (.10, 3.6, 1.76), 24, (.05, -.05))
        return {}
    return anim


def s_ocean(S, T):
    """Burghi stands on the round Earth like on a ball: under his wheel the ocean rolls through, he measures with a tape from Krakatoa to the island: the tape rolls and rolls, runs out, whips back and knocks his cap over his eyes."""
    P.air("spc44", 1.25)
    stars(240, 4)
    ea = Earth(1.55, (.05, 3.9, -.15))
    b = T0.burghi()
    TA = K.tube("tap", [(0, 0, 0)] * 60, .020, glow("t_tap", (1, .70, .20), .9), None)
    BX = K.empty("tbx", (0, 0, 0))
    hb(S0.TOM(), BX, (0, 0, 0), (.10, .06, .10), bevel=.03)
    cyl(O.BRASS(), BX, (0, -.065, 0), .06, .01, (PI / 2, 0, 0))
    keylight(1.3, (0, 3., 1.2))

    def anim(t, lt, u):
        q = .70
        sp = lerp(-.55, .60, ease(seg(u, .02, q)))
        ea.E.rotation_euler = (.35, .10, .9 + sp)
        bx, by, bz = .05, 3.55, 1.42
        bk = seg(u, q, q + .06)
        d = max(0, u - q) * lt / max(u, 1e-6)
        k = math.exp(-2 * d) * (d > 0)
        n = 60
        w = seg(u, .04, q) * (1 - bk)
        PT = []
        for i in range(n):
            f = i / (n - 1)
            a = .12 + 1.75 * w * f
            PT.append((.05 + 1.60 * math.sin(a), 3.9 - .85 * math.cos(a * .5), -.15 + 1.60 * math.cos(a) * .86 + .05 * math.sin(20 * f + 9 * t) * f * w))
        A.pts(TA, PT)
        bu(T, t, lt, b, bx, by, .35, z=bz + .02 * abs(math.sin(8 * t)), look=(.5 * (1 - bk), -.3 * (1 - bk)), wide=1.1 + .4 * bk, brow=.8, tilt=.10 * math.sin(3 * t) + .3 * k * math.sin(22 * d), arms=(2.2 + .2 * math.sin(5 * t), 1.4), blink=lt - 1.)
        BX.location = (.33, 3.28, 1.72)
        BX.rotation_euler = (0, 9 * t * (w > 0) * (d == 0), 0)
        dolly(u, (.65, -1.7, 2.1), (-.45, -1.55, 1.9), (.08, 3.7, 1.62), (.08, 3.7, 1.66), 25, (.07, -.07))
        return {}
    return anim


def s_ear(S, T):
    """An ear as tall as a gate stands on the beach, a wooden stair leads in; the tired Sound climbs the last step, wipes his forehead, rings the little bell at the edge of the ear; inside light goes on; Ziad stands next to it and claps."""
    P.air("morn44", 1.25)
    sea = Sea()
    sd = K.pbr("t_sdn", (.62, .45, .22), .95, bump=.6, bscale=14)
    hb(sd, None, (0, 4.0, -.10), (4.2, 1.6, .14), bevel=.08)
    fl = K.pbr("t_ear", (.62, .33, .16), .55, sub=.25) if "sub" in K.pbr.__code__.co_varnames else K.pbr("t_ear", (.62, .33, .16), .55)
    ER = K.empty("ear", (.75, 4.6, .05))
    HX = [(.42, .30), (.72, .85), (.98, 1.45), (.92, 2.10), (.52, 2.52), (-.05, 2.55), (-.42, 2.20), (-.42, 1.70), (-.20, 1.42)]
    sm = lambda P_, n: [Vector((np.interp(q, range(len(P_)), [p[0] for p in P_]), 0, np.interp(q, range(len(P_)), [p[1] for p in P_]))) for q in np.linspace(0, len(P_) - 1, n)]  # noqa: E731
    V.lathe("erb", [(0, 0), (.6, .02), (.95, .08), (1.0, .16), (0, .20)], fl, ER, n=60).rotation_euler = (PI / 2, 0, 0)
    bk = ER.children[0]
    bk.location, bk.scale = (.18, .12, 1.45), (.80, 1.20, 1)

    def smooth(P_, n=60):
        P_ = [Vector((x, 0, z_)) for x, z_ in P_]
        R_ = []
        for i in range(n):
            f = i / (n - 1) * (len(P_) - 1)
            j = min(int(f), len(P_) - 2)
            a_, b_, c_, d_ = P_[max(0, j - 1)], P_[j], P_[j + 1], P_[min(len(P_) - 1, j + 2)]
            q = f - j
            R_.append(.5 * ((2 * b_) + (c_ - a_) * q + (2 * a_ - 5 * b_ + 4 * c_ - d_) * q * q + (3 * b_ - a_ - 3 * c_ + d_) * q ** 3))
        return R_
    del sm
    K.tube("erh", smooth(HX), .17, fl, ER)
    K.tube("era", smooth([(.36, .62), (.56, 1.05), (.62, 1.55), (.40, 1.98), (.08, 2.05)]), .12, fl, ER)
    K.tube("ert", smooth([(-.30, 1.25), (-.22, .98), (-.02, .80)]), .13, fl, ER)
    ball(fl, ER, (.10, -.02, .26), (.36, .20, .30))
    HO = ball(K.pbr("t_erd", (.05, .022, .012), .9), ER, (.10, -.02, 1.22), (.27, .10, .36))
    LG = ball(glow("t_erl", (1, .66, .24), 1.7), ER, (.10, -.06, 1.22), (.23, .08, .31))
    for i in range(7):
        hb(O.WOOD(2), None, (-1.15 + .27 * i, 4.05, .10 + .14 * i), (.17, .34, .03), bevel=.01)
        for q in (-.28, .28):
            hb(O.WOOD(1), None, (-1.15 + .27 * i, 4.05 + q, .05 + .07 * i), (.03, .03, .06 + .07 * i), bevel=.0)
    BL = K.empty("dbl", (.42, 4.15, 1.95))
    V.lathe("dbl", [(.10, -.13), (.085, -.11), (.05, -.02), (0, 0)], O.BRASS(), BL, n=40)
    bm = T0.Boom()
    z = T0.ziad()
    del HO
    keylight(1.3, (0, 2.9, 1.4))

    def anim(t, lt, u):
        sea.put(t)
        f = min(6, 6.6 * ease(seg(u, 0, .52)))
        hp = abs(math.sin(PI * f)) * .12
        bm.put(t, (-1.15 + .27 * f, 4.0, .13 + .14 * f + hp), .38, -.6 + .3 * (f >= 6), look=(.6, .3), wide=.85, brow=.9, jaw=.18 + .1 * math.sin(6 * t), amp=.5, tilt=.10 * math.sin(6 * t), arms=(1.3 if f >= 6 else .3, .1), blink=lt - 1.2)
        rg = seg(u, .56, .60)
        BL.rotation_euler = (0, .7 * rg * math.sin(16 * t) * math.exp(-2 * max(0, u - .6)), 0)
        on = seg(u, .66, .70)
        LG.scale = (.23 * on + .0001, .08, .31 * on + .0001)
        ER.rotation_euler = (0, .03 * on * math.sin(18 * t) * math.exp(-6 * max(0, u - .7)), 0)
        cl = seg(u, .70, .74)
        s_ = .10 * abs(math.sin(9 * t)) * cl
        z.location = (-1.95, 3.1, .04)
        zi(T, t, z, (lerp(.42, .06 + s_, cl), -.36, lerp(1.35, 1.22, cl), .2, .6), (lerp(-.24, -.06 - s_, cl), -.36, lerp(1.04, 1.22, cl), .2, .6), 1, yaw=.60, brows=.9, blink=lt - .8)
        dolly(u, (-.85, -1.35, 1.45), (.45, -1.2, 1.65), (-.25, 4.0, 1.22), (-.10, 4.0, 1.30), 25, (-.05, .05))
        return {}
    return anim


def s_shout(S, T):
    """Two small towns on a long seesaw of land: on the left golden domes and palms, on the right a clock tower with fog; Burghi shouts on the left through a horn; the shout, a cream ring, runs over hills, rivers, and lifts the hat off a gentleman on the right, who looks at his tea cup."""
    P.air("wide44", 1.25)
    c = clouds(12, 8, box_=((-9, 9), (8, 22), (1.0, 4.6)))
    n = 90
    a, d = np.meshgrid(np.linspace(-3.6, 3.6, n), np.linspace(2.6, 6.5, 24))
    H_ = lambda x: .22 + .17 * math.exp(-((x + .3) / .35) ** 2) + .24 * math.exp(-((x - .55) / .30) ** 2) + .10 * math.sin(3 * x)  # noqa: E731
    hz = np.vectorize(H_)(a) + .10 * np.sin(1.4 * d) - .30 * np.clip((2.95 - d) / .35, 0, 1)
    K.mesh("lnd", np.stack([a, d, hz], -1).reshape(-1, 3), OK.grid(n, 24), K.pbr("t_lnd", (.22, .30, .075), .95, bump=.8, bscale=8), None)
    sea = Sea(SEA44(1))
    gd = K.pbr("t_gld", (.62, .36, .055), .25, metal=1.) if "metal" in K.pbr.__code__.co_varnames else MUST()
    for x, y, s_ in ((-2.55, 4.7, .50), (-1.95, 5.3, .38), (-3.1, 5.4, .42)):
        cyl(CANV(), None, (x, y, .55), s_ * .82, .95)
        V.lathe("dom", [(s_ * .82, 0), (s_ * .95, .22 * s_ * 2), (s_ * .7, .55 * s_ * 2), (s_ * .18, .82 * s_ * 2), (0, .95 * s_ * 2)], gd, None, n=60).location = (x, y, 1.02)
    for x, y in ((-1.45, 4.6), (-3.35, 4.3)):
        _palm((x, y, .25), 1.35, 1., int(10 * x))(0, 0)
    hb(CANV(), None, (2.35, 5.0, 1.15), (.24, .24, 1.15), bevel=.02)
    hb(O.WOOD(1), None, (2.35, 5.0, 2.35), (.29, .29, .04), bevel=.01)
    K.prim("cone", "spi", PETR(), None, loc=(2.35, 5.0, 2.75), radius1=.36, radius2=.01, depth=.75, vertices=4, rot=(0, 0, PI / 4))
    cyl(CREAM(), None, (2.35, 4.75, 1.95), .17, .02, (PI / 2, 0, 0))
    ring(O.BRASS(), None, (2.35, 4.74, 1.95), .17, .02, (PI / 2, 0, 0))
    hb(INK(), None, (2.35, 4.73, 2.01), (.008, .004, .06), bevel=0)
    for i in range(3):
        house((1.45 + .02 * i + (i > 0) * (1.2 + .62 * (i - 1)), 5.4, .25), .72, i)
    b = T0.burghi()
    HN = V.lathe("hrn", [(.03, 0), (.05, .12), (.10, .30), (.22, .46), (.21, .46), (.09, .30), (.04, .12)], O.BRASS(), None, n=50)
    g = Z.folk("expert1", (2.05, 3.55, .30), -.15, .78)
    HT = K.empty("tht", (0, 0, 0))
    V.lathe("tht", [(0, .26), (.155, .26), (.145, .03), (.24, .015), (.24, 0), (0, 0)], INK(), HT, n=50)
    CU = V.lathe("cup", [(0, 0), (.05, 0), (.08, .09), (.072, .09), (.045, .012), (0, .012)], CREAM(), None, n=30)
    WM = K.pbr("t_wav", (1, .84, .52), .5, alpha=.45, emit=(1, .72, .34), es=.9)
    RG = [ring(WM, None, (0, 0, -9), 1., .045) for _ in range(4)]
    keylight(1.3, (0, 3.0, 1.4))

    def anim(t, lt, u):
        c(t)
        sea.put(t)
        q = .26
        for i, o in enumerate(RG):
            f = (u - q - .035 * i) / .42
            x = lerp(-1.55, 2.0, f)
            o.location = (x, 3.45, .30 + H_(x) + .38 + .35 * math.sin(PI * min(1, max(0, f)))) if 0 < f < 1 else (0, 0, -9)
            o.scale = (lerp(.24, .36, f) * (1 - .12 * i),) * 3
            o.rotation_euler = (0, PI / 2, .75)
        sh = seg(u, q - .08, q) * (1 - seg(u, q + .25, q + .32))
        bu(T, t, lt, b, -2.15, 3.05, 1.05, z=.18, look=(.6, .1), wide=lerp(1.1, .6, sh), brow=lerp(.6, -.5, sh), tilt=.08 * math.sin(3 * t) - .06 * sh, arms=(2.0, 1.9), blink=lt - 1.)
        HN.location = (-1.78, 2.90, 1.30)
        HN.rotation_euler = (0, 1.35 + .03 * math.sin(40 * t) * sh, 0)
        ar = (u - q - .42) * lt / max(u, 1e-6)
        k = seg(ar, 0, .15)
        g.pose(t, look=(-.4 * k, lerp(-.3, .7, k)), wide=.8 + .5 * k, brow=.2 + .8 * k, yaw=-.3 * k, nod=.08 * (1 - k), tilt=.10 * k, lean=0, talk=.6 * k, blink=lt - 1.5, a=(.24, -.34, .98), b=(-.30, -.24, .72), bob=.01)
        zh = 1.32 + (2.6 * ar - 2.4 * ar * ar if ar > 0 else 0)
        HT.location = (2.05 + .10 * max(0, ar), 3.55, .30 + .78 * 1.72 if ar <= 0 else max(.30 + .78 * 1.72, zh + .30))
        HT.rotation_euler = (0, 7 * ar if 0 < ar < .9 else 0, 0)
        CU.location = (2.24, 3.27, 1.08)
        dolly(u, (-.95, -1.55, 1.75), (.75, -1.6, 1.65), (-.55, 3.8, 1.12), (.45, 3.8, 1.15), 24, (-.05, .05))
        return {}
    return anim


def s_record(S, T):
    """A hall of fame on the water: on pedestals a cannon, a thunder cloud, a whale, an opera singer, each with its reach as a strip of cloth on the floor before it; the strip of the Sound rolls out: over the others, off the stage, out over the sea to the horizon; Ziad has to hop aside."""
    P.air("wide44", 1.25)
    sea = Sea()
    hb(MUST(), None, (0, 4.4, -.02), (3.6, 1.6, .06), bevel=.04)
    X_ = (-1.95, -.95, .05, 1.05)
    for i, x in enumerate(X_):
        cyl((PETR(), S0.TOM())[i % 2], None, (x, 5.1, .26), .40, .50)
        ring(O.BRASS(), None, (x, 5.1, .51), .40, .022)
        hb((S0.TOM(), CREAM(), PETR(), O.WOOD(1))[i], None, (x, 4.55 - .10 * i, .045), (.16, .20 + .10 * i, .004), bevel=0)
    cyl(INK(), None, (X_[0], 4.95, .80), .10, .70, (PI / 2 - .3, 0, 0))
    for q in (-1, 1):
        ring(O.WOOD(1), None, (X_[0] + q * .15, 5.1, .70), .17, .03, (0, PI / 2, 0))
    m = K.pbr("t_thc2", (.30, .31, .22), .95, bump=.4, bscale=8)
    for i in range(7):
        ball(m, None, (X_[1] + .34 * math.sin(i * 1.3), 5.1 + .1 * math.cos(2 * i), 1.10 + .10 * math.cos(1.7 * i)), .19)
    K.mesh("blt", [(X_[1], 4.88, .98), (X_[1] - .10, 4.88, .74), (X_[1] - .02, 4.88, .75), (X_[1] - .10, 4.88, .52), (X_[1] + .09, 4.88, .80), (X_[1] + .02, 4.88, .80), (X_[1] + .08, 4.88, .98)], [(0, 1, 2), (2, 3, 4, 5), (0, 2, 5, 6)], glow("t_blt2", (1, .74, .20), 1.4), None)
    WH = K.empty("whl", (X_[2], 5.1, .85))
    wm = K.pbr("t_whm", (.045, .13, .115), .3, coat=.6)
    ball(wm, WH, (0, 0, 0), (.36, .20, .24))
    K.tube("whl", [(.28, 0, .02), (.44, 0, .12), (.50, 0, .30)], .07, wm, WH, [1, .7, .3])
    for q in (-1, 1):
        ball(wm, WH, (.52, q * .10, .33), (.09, .11, .03))
        ball(CREAM(), WH, (-.24, q * .16 - .02, .06), .035)
    SI = Z.folk("lady", (X_[3], 5.1, .51), 0, .62)
    CL = K.mesh("clt", np.zeros((400, 3)), OK.grid(4, 100), K.pbr("t_clt", (.78, .25, .050), .85, bump=.4, bscale=30), None)
    CL.modifiers.new("s", "SOLIDIFY").thickness = .012
    RO = cyl(K.pbr("t_clt", (.78, .25, .050), .85), None, (0, 0, -9), .12, .62, (0, PI / 2, 0))
    bm = T0.Boom()
    z = T0.ziad()
    keylight(1.3, (0, 3.2, 1.4))

    def anim(t, lt, u):
        sea.put(t)
        q = .34
        f = seg(u, q, .95) ** 1.3
        y1 = lerp(4.6, -1.8, seg(f, 0, .55))
        sx = 1.95
        P_ = []
        for i in range(100):
            e = i / 99
            y = lerp(4.6, y1, e)
            zz = .055 if y > 2.8 else .055 + .06 * math.sin(3 * y + 4 * t) * min(1, 2.8 - y) + .12 * min(1, 2.8 - y)
            for j in range(4):
                P_.append((sx + (-.31 + .62 * j / 3) - .35 * max(0, 2.8 - y), y, zz))
        A.put(CL, np.array(P_))
        r_ = lerp(.17, .07, f)
        RO.location = (sx - .35 * max(0, 2.8 - y1), y1 - r_, .06 + r_ + .14 * (y1 < 2.8))
        RO.rotation_euler = (0, PI / 2, 0)
        SI.pose(t, look=(.4, -.3), wide=1., brow=.9, yaw=.3, nod=-.1, tilt=.08 * math.sin(3 * t), lean=0, talk=.5 + .5 * math.sin(7 * t), blink=9, a=(.40, -.25, 1.1), b=(-.40, -.25, 1.1), bob=.01)
        WH.rotation_euler = (0, .06 * math.sin(2 * t), .1)
        bm.put(t, (sx, 5.15, .04), .75, 0, look=(-.3, -.4 * f), wide=1., brow=.6, jaw=.25, amp=.9, arms=(.9 + .2 * math.sin(4 * t), .4), blink=lt - 1.3)
        hop = seg(u, q + .10, q + .18)
        z.location = (lerp(1.65, .72, hop), 3.35, .04 + .22 * math.sin(PI * hop))
        zi(T, t, z, (.42 - .1 * hop, -.24, 1.1 + .35 * math.sin(PI * hop) + .15 * (hop >= 1), .2, .7), (-.36, -.24, 1.1 + .35 * math.sin(PI * hop), .2, .7), 1, yaw=lerp(-.2, .5, hop), brows=1., blink=lt - .8)
        dolly(u, (-.75, -1.3, 1.95), (.45, -1.65, 2.25), (.0, 4.2, .90), (.15, 4.0, .82), 26, (-.06, .05))
        return {}
    return anim


def s_pillow(S, T):
    """In the taxi: with a deflating sigh the Sound becomes smaller and smaller, his suitcase drops with a thump, he sinks into the seat, plump as a pillow; Burghi, turned round, holds a claw out to measure; Ziad picks him up and holds him in his arms."""
    P.air("sun44", 1.1)
    sea, c = Sea(), clouds(8, 15, col=(.70, .46, .20))
    tr = Trip(T)
    PF = Puffs(14, (.90, .62, .36), .6)
    keylight(1.2, (0, 2.9, 1.5))

    def anim(t, lt, u):
        c(t)
        sea.put(t)
        k = ease(seg(u, .10, .52))
        w = 1 + .12 * math.sin(26 * t) * seg(u, .10, .14) * (1 - seg(u, .50, .54))
        s_ = lerp(1.05, .24, k)
        up = ease(seg(u, .60, .78))
        lo = Vector((.0, .62, lerp(.62, 1.05, k))).lerp(Vector((.40, -.46, .98)), up)
        tr.put(t, lt, (.0, 3.2, .45 + .10 * math.sin(1.4 * t)), .18, .03 * math.sin(1.4 * t), .05 * math.sin(1.1 * t), .28, km=4800, speed=2.2, bm=dict(loc=tuple(lo), s=s_ * w, look=(-.2, .4), wide=1.1, brow=1., jaw=.35 * (1 - seg(u, .5, .55)), amp=.5, tilt=.12 * math.sin(9 * t) * (1 - up), arms=(.5, .5)),
               bp=(-.42, -.10, 2.5 * ease(seg(u, .04, .16)) * (1 - ease(seg(u, .58, .72)))), b=dict(look=(.3, -.3 + .2 * up), wide=1.35, brow=1.05, tilt=.12 * math.sin(3 * t), arms=(2.2, 1.9)), zl=(lerp(.30, .16, up), lerp(-.10, -.40, up), lerp(1.1, .98, up), .3, .4), zr=(lerp(-.24, -.14, up), lerp(-.10, -.40, up), lerp(1.04, .98, up), .3, .4), zk=dict(yaw=-.7 * (1 - up), pitch=.20 * up, brows=.9))
        PF.put(t, (.0, 4.1, 1.7) if .10 < u < .52 else (0, 0, -9), (.9 * math.sin(7 * t), .2, .9), .14)
        dolly(u, (.75, -1.15, 1.75), (-.10, -.65, 1.70), (.05, 3.3, 1.35), (.14, 3.0, 1.45), 26, (.06, -.05))
        return {}
    return anim
