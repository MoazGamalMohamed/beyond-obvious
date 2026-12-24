"""FILM 44, scene 8: a passenger meets himself.

Lines: 0 Z he didn't take one road, Burghi... he took all roads! | 1 B how do I drive on all roads at once?! | 2 Z like a circle on the water... it grows and grows! | 3 B but the Earth is a ball! where does the circle end? | 4 Z it comes back and shrinks... until it meets in one point! | 5 B where is it? I want to see it! | 6 Z near Colombia... at the end of the world! | 7 B I come from the east... and I come from the west! who is this?! | 8 Z this is you! the Sound has met himself!"""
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
SOURCES = [(6, 6, "Acoustics Today")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_roads)), dict(t0=w(1) - .3, f=live(s_all)), dict(t0=w(2) - .3, f=live(s_circle)), dict(t0=w(3) - .3, f=live(s_ball)),
            dict(t0=w(4) - .3, f=live(s_close)), dict(t0=w(5) - .3, f=live(s_dive)), dict(t0=w(6) - .3, f=live(s_andes)), dict(t0=w(7) - .3, f=live(s_two)),
            dict(t0=w(8) - .3, f=live(s_meet))]


def s_roads(S, T):
    """A signpost in the clouds with thirty arrows in all directions, each with a tiny volcano on it; the small Sound hops up it, comes out of every arrow at once: a wreath of thirty Sounds that run off in all directions; Ziad turns in the middle."""
    P.air("wide44", 1.25)
    c = clouds(16, 31, box_=((-9, 9), (6, 20), (-1.2, 1.4)), s=(.8, 1.6))
    cyl(PETR(), None, (0, 3.6, -.10), 1.55, .16, n=90)
    ring(O.BRASS(), None, (0, 3.6, -.02), 1.55, .035)
    cyl(O.WOOD(1), None, (0, 3.9, 1.2), .06, 2.6)
    r = random.Random(5)
    AW = []
    for i in range(18):
        E = K.empty("arw", (0, 3.9, .75 + .095 * i))
        a = i * 2.4
        E.rotation_euler = (0, 0, a)
        m = (S0.TOM(), CREAM(), MUST())[i % 3]
        K.mesh("arw", [(.06, -.012, -.05), (.52, -.012, -.05), (.64, -.012, 0), (.52, -.012, .05), (.06, -.012, .05), (.06, .012, -.05), (.52, .012, -.05), (.64, .012, 0), (.52, .012, .05), (.06, .012, .05)], [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5), (0, 5, 6, 1), (1, 6, 7, 2), (2, 7, 8, 3), (3, 8, 9, 4), (4, 9, 5, 0)], m, E)
        AW.append((E, a))
    m = K.pbr("t_bmm", (.86, .40, .15), .35, coat=.8)
    MB = []
    for i in range(16):
        E = K.empty("mbo", (0, 0, -9))
        V.lathe("mbo", [(.15, 0), (.17, .05), (.15, .16), (.09, .27), (0, .31)], m, E, n=36)
        ey = Eyes(E, (0, -.15, .19), .50)
        hb(O.BRASS(), E, (.19, -.02, .06), (.045, .025, .035), bevel=.008)
        MB.append((E, ey, i * 2 * PI / 16))
    z = T0.ziad()
    del r
    keylight(1.3, (0, 3.0, 1.4))

    def anim(t, lt, u):
        c(t)
        for E, a in AW:
            E.rotation_euler = (0, .05 * math.sin(3 * t + a), a + .25 * math.sin(.8 * t + a))
        d = max(0, u - .30) * lt / max(u, 1e-6)
        for i, (E, ey, a) in enumerate(MB):
            R_ = .45 + 1.10 * d
            hp = abs(math.sin(6 * t + i)) * .10
            zz = .0 + hp if R_ < 1.5 else hp - .10 * (R_ - 1.5)
            E.location = (R_ * math.cos(a), 3.6 + R_ * math.sin(a) * .95, zz) if d > 0 else (0, 0, -9)
            E.rotation_euler = (0, 0, a + PI / 2)
            E.scale = (1.25,) * 3
            ey.put(look=(.2 * math.sin(3 * t + i), .2), wide=1.05, blink=(t + .3 * i) % 3 - 1, brow=.7)
        z.location = (0, 3.15, 0)
        z.rotation_euler = (0, 0, .5 * math.sin(.9 * lt))
        zi(T, t, z, (.52, -.16, 1.36, .1, .7), (-.52, -.16, 1.36, .1, .7), 1, yaw=.5 * math.sin(1.2 * t), brows=.9, blink=lt - .8)
        dolly(u, (-.75, -1.45, 2.2), (.55, -1.15, 2.65), (0, 3.5, .95), (0, 3.5, .85), 25, (-.06, .06))
        return {}
    return anim


def s_all(S, T):
    """Burghi with eight steering wheels at once, one in each claw, on the head, between the knees; the taxi has eight noses like a star and shudders to and fro; a wheel springs off; Burghi's eyes go round in opposite directions."""
    P.air("morn44", 1.25)
    sea, c = Sea(), clouds(8, 33)
    b = T0.burghi()
    BD = K.empty("oct", (0, 0, 0))
    m = K.pbr("t_yel", (.78, .50, .080), .25, coat=.9)
    V.lathe("oct", [(0, -.18), (.55, -.16), (.75, 0), (.72, .16), (.60, .22), (.58, .05), (0, .05)], m, BD, n=80)
    for i in range(8):
        a = i * PI / 4 + PI / 8
        N_ = ball(m, BD, (1.05 * math.cos(a), 1.05 * math.sin(a), 0), (.42, .20, .20), (0, 0, a))
        for q in (-1, 1):
            ball(CREAM(), BD, (1.32 * math.cos(a) - q * .10 * math.sin(a), 1.32 * math.sin(a) + q * .10 * math.cos(a), .07), .065)
        del N_
    WS = []
    for i in range(8):
        E = K.empty("whe", (0, 0, 0))
        ring(O.WOOD(1), E, (0, 0, 0), .17, .020, (PI / 2, 0, 0))
        for k in range(3):
            cyl(O.BRASS(), E, (0, 0, 0), .010, .33, (0, k * PI / 3, 0))
        ball(S0.TOM(), E, (0, 0, 0), .035)
        WS.append(E)
    keylight(1.3, (0, 2.8, 1.4))

    def anim(t, lt, u):
        c(t)
        sea.put(t, [(0, 3.1, 1.6 + .15 * math.sin(9 * t), .06, .35)])
        jx, jy = .22 * math.sin(7.1 * t) * math.sin(2.3 * t), .18 * math.sin(6.3 * t + 1)
        BD.location = (jx, 3.1 + jy, .28 + .04 * math.sin(9 * t))
        BD.rotation_euler = (.08 * math.sin(6 * t), .08 * math.sin(7 * t), .35 * math.sin(2.7 * t))
        bu(T, t, lt, b, jx, 3.05 + jy, .2 * math.sin(2.7 * t), z=.30, look=(.7 * math.cos(9 * t), .7 * math.sin(9 * t)), wide=1.35, brow=1., tilt=.16 * math.sin(5 * t), arms=(2.0 + .5 * math.sin(8 * t), 2.0 - .5 * math.sin(8 * t)), blink=9)
        q = .62
        d = max(0, u - q) * lt / max(u, 1e-6)
        PS = [(-.62, 1.15), (.62, 1.15), (-.42, 1.60), (.42, 1.60), (-.30, .72), (.30, .72), (0, 2.22), (0, .98)]
        for i, (E, (x, zz)) in enumerate(zip(WS, PS)):
            E.location = (jx + x + .05 * math.sin(8 * t + i), 2.55 + jy, zz + .05 * math.cos(7 * t + 2 * i))
            E.rotation_euler = (.2, (5 + i) * math.sin(1.4 * t + i) * (1 if i % 2 else -1) * .6, 0)
            if i == 1 and d > 0:
                E.location = (.62 + 1.2 * d, 2.5 - 1.5 * d, 1.15 + 1.6 * d - 2.2 * d * d)
                E.rotation_euler = (4 * d, 9 * d, 0)
        dolly(u, (.65, -1.15, 1.75), (-.35, -.95, 1.65), (0, 3.0, 1.12), (0, 3.0, 1.18), 25, (.08, -.08))
        return {}
    return anim


def s_circle(S, T):
    """Ziad lets a pebble fall into a round basin: a circle, it grows, it carries paper boats outwards, up and down; at the rim it does not stop but runs on over the floor, lifts the tiles, runs under Ziad's shoes and out into the land."""
    P.air("wide44", 1.25)
    n = 24
    TL = []
    ms = [CANV(), K.pbr("t_tl1", (.30, .38, .16), .5, coat=.3), K.pbr("t_tl2", (.62, .38, .10), .5, coat=.3)]
    for i in range(n):
        for j in range(17):
            x, y = -5.52 + .48 * i, 1.0 + .48 * j
            if math.hypot(x - .45, y - 3.9) < 1.32:
                continue
            TL.append((hb(ms[(i * 2 + j * 3) % 3 if (i + j) % 2 else 0], None, (x, y, -.06), (.228, .228, .05), bevel=.012), x, y))
    ring(O.BRASS(), None, (.45, 3.9, .06), 1.22, .09)
    k_, m_ = 90, 40
    a, q_ = np.meshgrid(np.linspace(0, 2 * PI, k_), np.linspace(0, 1, m_))
    WT = K.mesh("bsn", np.zeros((k_ * m_, 3)), OK.grid(k_, m_), SEA44(), None)
    X, Y = .45 + 1.20 * q_ * np.cos(a), 3.9 + 1.20 * q_ * np.sin(a)
    BT = []
    pp = K.pbr("t_ppr", (.80, .72, .50), .9)
    for i in range(7):
        E = K.empty("pbt", (0, 0, 0))
        K.mesh("pbt", [(-.17, 0, .08), (-.10, -.05, 0), (.10, -.05, 0), (.17, 0, .08), (.10, .05, 0), (-.10, .05, 0), (0, 0, .18), (-.075, 0, .05), (.075, 0, .05)], [(0, 1, 2, 3), (3, 4, 5, 0), (1, 5, 4, 2), (6, 7, 8)], (pp, S0.TOM(), MUST())[i % 3], E)
        BT.append((E, i * 2 * PI / 7 + .3))
    PB = ball(S0.ROCK(1), None, (0, 0, 0), (.06, .05, .045))
    z = T0.ziad()
    keylight(1.3, (0, 2.9, 1.3))

    def anim(t, lt, u):
        q = .26
        d = max(0, u - q) * lt / max(u, 1e-6)

        def H_(r_):
            w = 0. * r_
            for i in range(5):
                e = d - .55 * i
                if e > 0:
                    w = w + (.10 - .012 * i) * np.exp(-((r_ - 1.05 * e) / .13) ** 2)
            return w
        A.put(WT, np.stack([X, Y, .03 + H_(1.2 * q_) + .006 * np.sin(6 * X + 2 * t)], -1).reshape(-1, 3))
        for o, x, y in TL:
            r_ = math.hypot(x - .45, y - 3.9)
            h = float(H_(np.array(r_)))
            o.location.z = -.06 + 1.5 * h
            o.rotation_euler = (1.2 * h * (y - 3.9) / r_, -1.2 * h * (x - .45) / r_, 0)
        for E, w in BT:
            R_ = min(1.02, .42 + .10 * max(0, d - .3))
            E.location = (.45 + R_ * math.cos(w + .05 * t), 3.9 + R_ * math.sin(w + .05 * t), .035 + float(H_(np.array(R_))))
            E.rotation_euler = (.1 * math.sin(3 * t + w), .1 * math.sin(4 * t + w), w)
        PB.location = (.45, 3.9, 1.35 - 1.35 * seg(u, q - .08, q) ** 2) if d <= 0 else (0, 0, -9)
        zr = 1.5 * float(H_(np.array(math.hypot(-1.55, .75))))
        z.location = (-1.10, 3.15, zr - .01)
        hd = seg(u, q - .10, q - .06)
        g = ease(seg(u, q + .1, .8))
        zi(T, t, z, (lerp(1.05, .50 + .1 * g, hd) if hd < 1 else .50 + .12 * g, lerp(.30, -.20, hd), lerp(1.42, 1.18 + .2 * g, hd), .2, .8), (-.30 - .2 * g, -.24, 1.05 + .28 * g, .1, .8), 1, yaw=.65, pitch=.18, brows=.8, lean=.05, blink=lt - .8)
        dolly(u, (-.95, -.95, 2.35), (.45, -.75, 2.85), (-.10, 3.5, .62), (.05, 3.6, .45), 26, (-.06, .06))
        return {}
    return anim


def s_ball(S, T):
    """Burghi has a melon from the fruit boat: with a red ribbon he lays a circle round it: he pushes the ribbon down: it grows until the thick middle, slips beyond it, and there it suddenly shrinks; he looks into the camera: aha! and the melon rolls off."""
    P.air("morn44", 1.25)
    sea, c = Sea(), clouds(9, 35)
    hb(O.WOOD(1), None, (.35, 3.0, .55), (1.45, .55, .06), bevel=.03)
    for x in (-.85, 1.55):
        hb(O.WOOD(1), None, (x, 3.0, .24), (.07, .40, .28), bevel=.02)
    hb(MUST(), None, (0, 3.2, -.05), (2.8, 1.1, .06), bevel=.04)
    ME = K.empty("mel", (0, 0, 0))
    gm = [K.pbr("t_ml%d" % i, cc, .35, coat=.6) for i, cc in enumerate(((.045, .15, .035), (.20, .34, .085)))]
    n, k = 72, 36
    v = [(.52 * math.cos(la) * math.sin(lo), -.52 * math.cos(la) * math.cos(lo), .52 * math.sin(la)) for la in np.linspace(-PI / 2, PI / 2, k) for lo in np.linspace(0, 2 * PI, n, endpoint=False)]
    for w in (0, 1):
        F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k - 1) for i in range(n) if (i // 6) % 2 == w]
        K.mesh("mel", v, F, gm[w], ME)
    cyl(O.WOOD(1), ME, (.02, 0, .56), .02, .10, (0, .3, 0))
    RB = ring(S0.TOM(), None, (0, 0, 0), 1., .030)
    LI = K.tube("lin", [(0, 0, 0)] * 2, .012, S0.TOM(), None)
    b = T0.burghi()
    keylight(1.3, (0, 2.8, 1.4))

    def anim(t, lt, u):
        c(t)
        sea.put(t)
        q = .80
        d = max(0, u - q) * lt / max(u, 1e-6)
        a = lerp(.12, PI - .22, ease(seg(u, .10, q - .06)))
        x0 = .55
        rl = 1.1 * d * d
        ME.location = (x0 + rl, 2.9, 1.13)
        ME.rotation_euler = (0, .06 * math.sin(2 * t) + rl / .52, .3 * t)
        r_ = max(.05, .545 * math.sin(a))
        zz = 1.13 + .545 * math.cos(a)
        if d <= 0:
            RB.location, RB.scale = (x0, 2.9, zz), (r_, r_, max(.35, r_))
            RB.rotation_euler = (0, 0, 0)
        else:
            RB.location, RB.scale = (x0, 2.8, .635), (.14, .14, .4)
        h = Vector((x0 - r_, 2.86, zz)) if d <= 0 else Vector((x0 - .14, 2.8, .635))
        A.pts(LI, [Vector((-.28, 2.55, 1.05 + .2 * math.cos(a))), h])
        ah = seg(u, q - .06, q)
        bu(T, t, lt, b, -.72, 2.72, lerp(.62, .05, ah), z=.0, look=(lerp(.6, 0, ah), lerp(-.5 * (a / PI), .1, ah)), wide=1.05 + .35 * ah, brow=.4 + .6 * ah, tilt=.10 * math.sin(2.2 * t), arms=(lerp(1.75, 2.6, ah), lerp(2.1 - .8 * a / PI, 2.0, ah)), blink=lt - 1.)
        dolly(u, (-.75, -1.05, 1.55), (.40, -.95, 1.45), (.0, 2.9, 1.10), (.05, 2.9, 1.12), 26, (-.05, .06))
        return {}
    return anim


def s_close(S, T):
    """The whole Earth, glowing ring round her fattest part; she turns; on her other side the ring draws together like the neck of a purse, tighter, brighter, a point, a flash; stars tremble."""
    P.air("spc44", 1.25)
    ST = stars(260, 36)
    ea = Earth(1.55, (.25, 5.2, 1.35))
    hp = [ea.hoop(w=w) for w in (.020, .012, .008)]
    an_ = ea.on(T0.HOME[0] - PI, -T0.HOME[1], .05)
    FL = [ring(glow("t_fls", (1, .70, .28), 1.6), ea.E, tuple(an_), 1., .06) for _ in range(3)]
    for o in FL:
        o.rotation_euler = an_.to_track_quat("Z", "Y").to_euler()
    z = T0.ziad()
    cyl(MUST(), None, (-1.75, 3.6, .12), .55, .10, n=70)
    HM = T0.HOME[0]
    del ST
    keylight(1.3, (0, 3.6, 1.6))

    def anim(t, lt, u):
        g = lerp(.42, 1., ease(seg(u, .04, .74)))
        ea.E.rotation_euler = (.10, 0, lerp(-HM + 1.2, -HM + PI - .35, ease(seg(u, .0, .80))))
        for i, h in enumerate(hp):
            ea.lay(h, min(PI - .02, max(.03, PI * g - .06 * i * (g < .995))))
        d = max(0, u - .74) * lt / max(u, 1e-6)
        for i, o in enumerate(FL):
            e = d - .28 * i
            o.scale = (max(.0001, .55 * e) if 0 < e < 1.1 else .0001,) * 3
        k = seg(u, .74, .78)
        z.location = (-1.75, 3.6, .18 + .03 * math.sin(1.5 * t))
        w = 1 - g
        zi(T, t, z, (.20 + .45 * w, -.40, 1.28 + .10 * k, .5, .6), (-.20 - .15 * w, -.40, 1.28 + .10 * k, .5, .6), 1, yaw=.45, brows=.7 + .3 * k, blink=lt - .8)
        dolly(u, (-.85, -1.6, 1.75), (.35, -1.4, 1.85), (-.15, 4.8, 1.32), (-.10, 4.8, 1.38), 25, (-.05, .06))
        return {}
    return anim


def s_dive(S, T):
    """Burghi's impatience: he turns the propeller by hand, the taxi goes into a nose dive through three layers of clouds; below them a mountain range opens like a paper fan."""
    P.air("wide44", 1.25)
    tr = Trip(T)
    r = random.Random(6)
    m = K.pbr("t_cl1", (.78, .68, .44), .95, bump=.4, bscale=8)
    LY = []
    for k in range(3):
        for _ in range(16):
            LY.append((ball(m, None, (0, 0, -9), (r.uniform(.5, 1.1), r.uniform(.4, .8), r.uniform(.18, .34))), r.uniform(-4.5, 4.5), r.uniform(1.6, 8.5), k, r.uniform(-.25, .25)))
    n, q_ = 80, 30
    a, d_ = np.meshgrid(np.linspace(-9, 9, n), np.linspace(4, 26, q_))
    h = 2.4 * np.abs(np.sin(1.1 * a + .4 * np.sin(.5 * d_))) ** 1.5 * (.5 + .5 * np.sin(.55 * d_ + .8 * a)) + .2 * np.sin(3 * a) * np.sin(2 * d_)
    MO = K.mesh("and", np.stack([a, d_, h], -1).reshape(-1, 3), OK.grid(n, q_), K.pbr("t_and", (.14, .26, .075), .9, bump=.9, bscale=3, col2=(.38, .25, .10), cscale=.8), None)
    keylight(1.25, (0, 2.9, 1.5))

    def anim(t, lt, u):
        dv = ease(seg(u, .14, .30))
        fall = 9.0 * max(0, u - .18)
        tr.put(t, lt, (.05 * math.sin(6 * t) * dv, 3.1, .45 + .1 * math.sin(3 * t)), .15 + .1 * math.sin(2 * t), .42 * dv * (1 - .6 * seg(u, .85, 1)), .10 * math.sin(3 * t), .20 + .25 * (1 - dv), km=20000, spin=20 + 20 * dv, puff=False, bm=dict(loc=(.02, -.50, .95), s=.25, look=(0, -.4), wide=1.35, brow=1., jaw=.6 * dv, amp=.4, arms=(2.0, 2.0)),
               b=dict(look=(0, -.4), wide=1.1, brow=-.5 + .9 * dv, tilt=.06 * math.sin(9 * t), arms=(2.5, 2.4)), zl=(.36, -.16, 1.45 + .05 * math.sin(9 * t), .2, .9), zr=(-.40, -.16, 1.45, .2, .9), zk=dict(yaw=.1, pitch=.15, brows=1.1))
        for o, x, y, k, dz in LY:
            zz = -1.4 - 2.6 * k + dz + 1.25 * fall
            o.location = (x * (1 + .05 * zz), y, zz) if zz < 6 else (0, 0, -9)
        MO.location = (0, 0, lerp(-9.0, -1.9, seg(u, .30, 1.)))
        dolly(u, (-.65, -1.25, 1.95), (.35, -1.05, 2.25), (0, 3.2, 1.25), (0, 3.2, 1.15), 23, (-.14, .14))
        return {}
    return anim


def s_andes(S, T):
    """High in the mountains: coffee terraces, a llama with a flower chews and looks up; a wooden sign with the cross hairs of a target; the circle comes in from all sides: over every ridge at the same time a shimmering band; Ziad's finger points at the spot."""
    P.air("wide44", 1.25)
    n, q_ = 110, 60
    a, d_ = np.meshgrid(np.linspace(-9, 9, n), np.linspace(1.6, 24, q_))
    base = .05 + 3.4 * np.clip((np.hypot(a, d_ - 5) - 2.6) / 6, 0, 1) ** 1.2 * (.65 + .35 * np.sin(1.6 * np.arctan2(d_ - 5, a) * 3)) + .25 * np.sin(1.1 * a) * np.sin(.9 * d_) * np.clip((np.hypot(a, d_ - 5) - 2.) / 2, 0, 1)
    K.mesh("val", np.stack([a, d_, np.round(base / .22) * .22 * .75 + base * .25], -1).reshape(-1, 3), OK.grid(n, q_), K.pbr("t_and", (.14, .26, .075), .9, bump=.9, bscale=3, col2=(.30, .30, .085), cscale=1.2), None)
    ci = cyl(CREAM(), None, (.55, 4.4, .07), .85, .05, n=90)
    for r_, w in ((.80, .045), (.50, .035), (.20, .03)):
        ring(S0.TOM(), None, (.55, 4.4, .10), r_, w).scale = (1, 1, .3)
    for q in (0, PI / 2):
        hb(S0.TOM(), None, (.55, 4.4, .105), (.95, .02, .006), (0, 0, q), 0)
    del ci
    wl = K.pbr("t_lla", (.72, .56, .32), .98, bump=1.4, bscale=26)
    LL = K.empty("lla", (1.95, 3.3, .08))
    LL.rotation_euler = (0, 0, .5)
    ball(wl, LL, (0, 0, .62), (.40, .23, .25))
    for x in (-.24, .24):
        for q in (-.11, .11):
            cyl(wl, LL, (x, q, .22), .05, .46)
    NK = K.empty("lnk", (-.30, 0, .70), LL)
    K.tube("lnk", [(0, 0, 0), (-.10, 0, .24), (-.12, 0, .50)], .10, wl, NK, [1.1, .9, .85])
    HD = K.empty("lhd", (-.13, 0, .56), NK)
    ball(wl, HD, (0, 0, 0), (.15, .11, .11))
    ball(CREAM(), HD, (-.13, 0, -.03), (.08, .07, .06))
    JW = ball(CREAM(), HD, (-.12, 0, -.08), (.07, .06, .03))
    for q in (-1, 1):
        ball(wl, HD, (.05, q * .07, .15), (.03, .02, .09))
        ball(INK(), HD, (-.08, q * .095, .035), .024)
    for i in range(5):
        ball(MUST(), HD, (.02 + .04 * math.cos(i * 1.257), -.10, .10 + .04 * math.sin(i * 1.257)), .025)
    ball(S0.TOM(), HD, (.02, -.125, .10), .022)
    r = random.Random(4)
    for i in range(46):
        x, y = r.uniform(-4, 4), r.uniform(5.5, 9)
        if math.hypot(x - .5, y - 4.4) < 2.4:
            continue
        zz = float(np.interp(math.hypot(x, y - 5), [0, 2.6, 8.6], [.05, .05, 2.6]))
        ball(K.pbr("t_cof", (.045, .15, .035), .5, coat=.3), None, (x, y, zz + .12), (.17, .17, .20))
        ball(S0.TOM(), None, (x + .10, y - .13, zz + .20), .03)
    WM = K.pbr("t_wav", (1, .84, .52), .5, alpha=.45, emit=(1, .72, .34), es=.9)
    k_ = 120
    RG = [K.tube("rgv", [(0, 0, -9)] * (k_ + 1), .016, WM, None) for _ in range(3)]

    def gz(x, y):
        return float(np.interp(math.hypot(x, y - 5), [0, 2.6, 8.6], [.05, .05, 2.4]))
    z = T0.ziad()
    keylight(1.3, (0, 2.9, 1.3))

    def anim(t, lt, u):
        for i, o in enumerate(RG):
            R_ = lerp(9.5, .05, seg(u, .22 + .05 * i, .86 + .05 * i) ** .8)
            A.pts(o, [(.55 + R_ * math.cos(2 * PI * j / k_), 4.4 + R_ * math.sin(2 * PI * j / k_), max(.16, gz(.55 + R_ * math.cos(2 * PI * j / k_), 4.4 + R_ * math.sin(2 * PI * j / k_)) + .25) + .04 * math.sin(9 * j * 2 * PI / k_ + 6 * t)) for j in range(k_ + 1)] if R_ < 9.4 else [(0, 0, -9)] * (k_ + 1))
        up = seg(u, .50, .60)
        NK.rotation_euler = (0, .25 * up + .05 * math.sin(2 * t), .1 * math.sin(1.1 * t))
        HD.rotation_euler = (0, .3 * up, 0)
        JW.location = (-.12, .03 * math.sin(7 * t) * (1 - up), -.08 - .03 * up)
        z.location = (-1.15, 3.2, .05)
        zi(T, t, z, (.52, -.22, .98 + .02 * math.sin(3 * t), .1, .0), (-.24, -.30, 1.04, -.1, .1), 1, yaw=.55, pitch=.14, lean=.08, brows=.8, blink=lt - .8)
        dolly(u, (-.65, -1.35, 1.85), (.45, -1.15, 2.15), (.15, 4.2, .92), (.15, 4.2, .85), 24, (-.05, .05))
        return {}
    return anim


def s_two(S, T):
    """Two taxis fly towards each other, one from the left, one from the right, noses, lamps, wings like in a mirror; they brake: the bumpers kiss with a small bonk; both Burghis lift the cap at the same time, then the left claw, then the right."""
    P.air("wide44", 1.25)
    sea, c = Sea(), clouds(9, 38)
    b1 = T0.burghi()
    t1, t2 = Taxi(1.), Taxi(1., name="tx2")
    P0 = K.empty("mir", (0, 0, 0))
    CP = {}
    src = [b1] + list(b1.children_recursive)
    for o in src:
        n_ = o.copy()
        bpy.context.scene.collection.objects.link(n_)
        CP[o] = n_
    for o in src:
        CP[o].parent = CP.get(o.parent, P0)
        CP[o].matrix_parent_inverse = o.matrix_parent_inverse.copy()
    bm = [T0.Boom("b%d" % i) for i in (1, 2)]
    keylight(1.3, (0, 3.0, 1.5))

    def anim(t, lt, u):
        c(t)
        sea.put(t)
        q = .40
        d = max(0, u - q) * lt / max(u, 1e-6)
        k = math.exp(-3 * d) * (d > 0)
        x = lerp(3.6, 1.52, ease(seg(u, .02, q))) + .10 * k * abs(math.sin(9 * d))
        cap = seg(u, .54, .58) * (1 - seg(u, .68, .72))
        w = math.sin(8 * t) * seg(u, .74, .78)
        zz = .55 + .04 * math.sin(2 * t)
        for q_, tx in ((-1, t1), (1, t2)):
            tx.put(t, (q_ * x, 3.3, zz), -q_ * (PI / 2 - .12), .06 * k, 0, .10, km=20000, puff=False, speed=1.)
        bu(T, t, lt, b1, -x - .20, 3.05, .95, z=zz + .12, look=(.5, .1), wide=1.1 + .3 * seg(u, q, q + .04), brow=.5 + .5 * seg(u, q, q + .04), tilt=.10 * math.sin(3 * t) * (1 - k) + .15 * k, nod=.10 * cap, arms=(1.3 + 1.2 * cap, 1.4 + 1.1 * max(0, w)), blink=lt - 1.)
        for o, n_ in CP.items():
            n_.location, n_.scale = o.location, o.scale
            n_.rotation_mode = o.rotation_mode
            n_.rotation_euler = o.rotation_euler
            if o.rotation_mode == "QUATERNION":
                n_.rotation_quaternion = o.rotation_quaternion
            if o.type == "MESH":
                n_.data = o.data
        P0.scale = (-1, 1, 1)
        for q_, m in zip((-1, 1), bm):
            m.put(t, (q_ * (x + .85), 3.25, zz + .22), .34, -q_ * .9, look=(q_ * -.4, .1), wide=1.15, brow=.9, jaw=.12 + .2 * seg(u, q, q + .05), amp=.4, arms=(.4, .4), blink=lt - 1.3)
        dolly(u, (-.35, -1.75, 1.45), (.30, -1.55, 1.60), (0, 3.2, 1.22), (0, 3.2, 1.28), 23, (-.05, .05))
        return {}
    return anim


def s_meet(S, T):
    """The two Sounds climb onto the noses, look at each other, one lifts a hand, the other the same; they touch with the finger tips: glow, both melt into each other to one, a little bigger, that now goes through himself and comes out the other way; confetti from the ring; Ziad applauds."""
    P.air("wide44", 1.3)
    sea, c = Sea(), clouds(9, 39)
    cyl(MUST(), None, (0, 3.5, .10), 1.9, .12, n=90)
    ring(O.BRASS(), None, (0, 3.5, .16), 1.9, .03)
    bm = [T0.Boom("b%d" % i) for i in (1, 2)]
    WM = K.pbr("t_wav", (1, .84, .52), .5, alpha=.45, emit=(1, .72, .34), es=.9)
    RG = [ring(WM, None, (0, 0, -9), 1., .020) for _ in range(5)]
    LI = K.light("POINT", (0, 2.6, 1.3), 0, (1, .72, .36), .3)
    LI.visible_glossy = False
    r = random.Random(3)
    ms = [S0.TOM(), CREAM(), MUST(), PETR()]
    CF = [(hb(ms[i % 4], None, (0, 0, -9), (.035, .003, .022), bevel=0), r.uniform(-1, 1), r.uniform(-1, .2), r.uniform(1.2, 2.6), r.uniform(0, 6)) for i in range(110)]
    z = T0.ziad()
    keylight(1.25, (0, 3.0, 1.5))

    def anim(t, lt, u):
        c(t)
        sea.put(t)
        q = .46
        d = max(0, u - q) * lt / max(u, 1e-6)
        x = lerp(1.15, .56, ease(seg(u, .04, .24)))
        one = q <= u < .74                                                                     # for a while they are one, and a bit bigger
        x = 0 if one else -lerp(.42, 1.0, ease(seg(u, .74, .84))) if u >= .74 else x
        up = seg(u, .24, .34) * (1 - seg(u, q, q + .06))
        near = 1. if one else 0.
        for q_, m in zip((-1, 1), bm):
            m.put(t, (0, 0, -9) if one and q_ > 0 else (q_ * x, 3.4 + .02 * q_, .16 + .05 * abs(math.sin(5 * t)) * (x > .7 or one)), .46 * (1 + .35 * near), -q_ * .85 * (0 if one else 1 if x > 0 else .4), look=(0 if one else -q_ * .5 * (1 if x > 0 else -1), .1), wide=1.1 + .2 * up, brow=.9, jaw=.10 + .35 * near, amp=.5 + 1.2 * near, clear=.45 * near + .1, arms=((.3, .3 + 1.2 * up) if q_ < 0 else (.3 + 1.2 * up, .3)), blink=lt - 1.3)
        LI.data.energy = 60 * near * seg(u, q - .02, q + .02)
        for i, o in enumerate(RG):
            e = d - .25 * i - .25
            o.location = (0, 3.4, .75) if 0 < e < 2.2 else (0, 0, -9)
            o.scale = (.3 + 1.7 * max(0, e),) * 3
            o.rotation_euler = (PI / 2, 0, 0)
        for o, vx, vy, vz, w in CF:
            e = d - .35
            zz = .9 + vz * e - 1.15 * e * e
            o.location = (1.5 * vx * min(1.6, e), 3.3 + vy * e, zz) if e > 0 and zz > .2 else (0, 0, -9)
            o.rotation_euler = (5 * t + w, 4 * t, w)
        cl = seg(u, .62, .66)
        s_ = .10 * abs(math.sin(9 * t)) * cl
        z.location = (-1.42, 2.95, .16)
        zi(T, t, z, (lerp(.40, .06 + s_, cl), -.34, lerp(1.30, 1.22, cl), .2, .6), (lerp(-.24, -.06 - s_, cl), -.34, lerp(1.04, 1.22, cl), .2, .6), 1, yaw=.75, brows=1., blink=lt - .8)
        dolly(u, (-.75, -1.45, 1.35), (.25, -1.15, 1.50), (-.35, 3.3, 1.0), (-.25, 3.3, 1.05), 25, (-.05, .05))
        return {}
    return anim
