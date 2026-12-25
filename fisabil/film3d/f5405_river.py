"""FILM 54, scene 5: a hunter with closed eyes

Lines: 0 Z come down with him into the river, and you will see! | 1 B a moment, he has shut his eyes! | 2 Z and shut his ears and his nose as well! | 3 B he does not see, hear or smell?! he will bump into a stone! | 4 Z no! every animal that moves sends out weak electricity! | 5 B and the bill hears it, like the radio! | 6 Z well done! he moves his bill in the mud and finds lunch! | 7 B I cannot find my socks, with my eyes open! | 8 Z come! he has found something delicious!"""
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
    import club as CB
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import cam, live
    from lake import rowboat
    from milpa import glow
    from post import CREAM, INK, LEATHER
    import strata as S0
    import taxi as T0
    import iceship as D0
    import circus as C0
    from strata import Eyes, hb, keylight
    from taxi import CANV, LAVA, MUST, PETR, clouds, stars
    from iceship import parcel
    import atlas as M0
    import lostprop as L0
    import firehole as B0
    from firehole import RED
    import skymeat as M3
    import tailor as M4
    from skymeat import Puff, cloud, doctor, meadow, postman, prof, tree
    from tailor import FC, FELT, FUR, PAPER, THR, Beaver, Duck, Hen, Mach, Moth, Otter, Plat, Sciss, Viper, baby, bench, burghi, button, cushion, egg, flow, moon, needle, patch, pin, ribbon, shop, shrimp, spool, stitches, thimble, threadriver, ziad
    import milky as Y0
    from atlas import coast, palm
    from lostprop import carton, crate, dbell, hammer, person
    from milky import room, BRAS, IVOR, OLIV, STEEL
    from circus import DROP, GLASS, tophat
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi


def hnd(q, a, y=-.16):
    """Where a person's hand is when the arm is lifted by a (0 hangs down, PI / 2 straight out, PI up); q = +1 screen right, -1 left."""
    return (q * (.26 + .32 * math.sin(a)), y, .80 - .38 * math.cos(a))
SOURCES = [(2, 2, "Wikipedia"), (4, 4, "Wikipedia"), (6, 6, "The Nature Conservancy")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_dive)), dict(t0=w(1) - .3, f=live(s_shut)), dict(t0=w(2) - .3, f=live(s_doors)), dict(t0=w(3) - .3, f=live(s_stones)),
            dict(t0=w(4) - .3, f=live(s_sparks)), dict(t0=w(5) - .3, f=live(s_radio)), dict(t0=w(6) - .3, f=live(s_sweep)), dict(t0=w(7) - .3, f=live(s_socks)),
            dict(t0=w(8) - .3, f=live(s_found))]


def _bed(seed=1, k=1.6, weed=True, amp=.35):
    """The bottom of the river, all of cloth: soft olive hills, water plants of ribbon, pebbles like buttons, a roof of light far above."""
    P.air("rivr54", k)
    h = patch(-.05, seed, amp=amp, flat=9, cols=(3, 5, 6, 3, 2, 5), cell=2.6)
    r = random.Random(seed)
    WD = []
    if weed:
        for i in range(16):
            x, y = r.uniform(-6, 6), r.uniform(7.2, 12)
            if abs(x) < 1.6 and y < 8.5:
                x += 3
            L_ = r.uniform(1.4, 3.4)
            WD.append((ribbon("wed", [(x, y, h(x, y) + L_ * j / 9) for j in range(10)], .20, THR((6, 3, 2)[i % 3]), None, (0, 1, 0), False), x, y, h(x, y), L_, r.uniform(0, 6)))
    for i in range(26):
        x, y = r.uniform(-4.5, 4.5), r.uniform(2.6, 9)
        button(None, (x, y, h(x, y) + .02), r.uniform(.05, .13), r.randrange(8), (r.uniform(-.2, .2), r.uniform(-.2, .2), 0))
    SH = []
    m = K.pbr("h_ray", (.62, .74, .42), .9, alpha=.055)
    for i in range(6):
        x = -4.6 + 1.9 * i
        SH.append((K.mesh("ray", [(x, 11, 6), (x + .7, 11, 6), (x + 2.2, 10, 0), (x + .6, 10, 0)], [(0, 1, 2, 3)], m, None), i))
    return h, WD, SH


def _sway(WD, SH, t):
    for o, x, y, z, L_, p in WD:
        q = []
        for j in range(10):
            s = j / 9
            c = Vector((x + .30 * s * math.sin(1.1 * t + p + 2.2 * s), y, z + L_ * s))
            q += [tuple(c - Vector((.09 * (1.2 - s), 0, 0))), tuple(c + Vector((.09 * (1.2 - s), 0, 0)))]
        A.put(o, np.array(q))
    for o, i in SH:
        o.location.x = .25 * math.sin(.5 * t + i)


def _bub(n=18):
    return [ball(K.pbr("h_bub", (.80, .88, .66), .04, coat=1., alpha=.35), None, (0, 0, -30), .03) for _ in range(n)]


def _rise(B_, t, src, on=1., h=2.6, sp=.5):
    for i, o in enumerate(B_):
        q = (sp * t + i / len(B_)) % 1
        c = src[i % len(src)]
        o.location = Vector(c) + Vector((.10 * math.sin(7 * q + 2 * i), .05 * math.cos(5 * q + i), h * q)) if on > 0 else (0, 0, -30)
        o.scale = ((.016 + .026 * ((i * 7) % 5) / 4) * (1 + .5 * q),) * 3


def _helm(par, z=.10, s=1.):
    """A diver's helmet of glass with a brass collar."""
    ball(K.pbr("h_gla", (.80, .88, .72), .03, coat=1., alpha=.10), par, (0, 0, z), (.42 * s, .42 * s, .42 * s))
    ring(BRAS(), par, (0, 0, z - .33 * s), .27 * s, .030 * s)


def s_dive(S, T):
    """From below: the roof of the river, threads of light; three holes open one after the other: the animal shoots in like a spool of silver bubbles, Ziad with a glass helmet head first, Burghi like an anchor, with his arms wide."""
    h, WD, SH = _bed(51)
    n, m = 60, 40
    X, Y = np.meshgrid(np.linspace(-9, 9, n), np.linspace(2, 16, m))
    TP = K.mesh("top", np.stack([X, Y, 0 * X + 4.4], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("h_top", (.40, .66, .38), .12, coat=1.), None)
    p = Plat()
    z, (b, TH) = ziad(hat=False), burghi()
    HZ = K.empty("hlm", (0, 0, 0))
    _helm(HZ, 0, .72)
    B1, B2, B3 = _bub(16), _bub(16), _bub(16)
    keylight(1.3, (0, 5.5, 2.4))

    def fall(lt, t0, v=3.4):
        q = max(0, lt - t0)
        return 4.4 - 2.6 * (1 - math.exp(-1.5 * q)) - .25 * q if q > 0 else None

    def anim(t, lt, u):
        _sway(WD, SH, t)
        z0 = 4.4 + .10 * np.sin(1.3 * X + 2 * t) * np.cos(1.1 * Y - 1.4 * t)
        for x, y, t0 in ((-1.2, 6.2, .25), (.45, 6.4, .95), (1.75, 6.0, 1.7)):
            q = lt - t0
            if q > 0:
                d = np.hypot(X - x, Y - y)
                z0 = z0 + .30 * np.exp(-1.2 * q) * np.cos(6 * d - 9 * q) * np.exp(-.7 * d)
        A.put(TP, np.stack([X, Y, z0], -1).reshape(-1, 3))
        a = fall(lt, .25)
        q = max(0, lt - .25)
        p.put(t, (-1.2 + .55 * q, 6.2 - .25 * q, a) if a else (0, 0, -30), 1.0 - .2 * q, 1.35, (.2, .2), .9, lt - 3.0, .5, swim=1.6, pitch=.75 * math.exp(-.9 * q), tail=.4, open=.3)
        c = fall(lt, .95)
        q = max(0, lt - .95)
        z.location = (.45, 6.4, c - .95) if c else (0, 0, -30)
        z.rotation_euler = (.25 * math.sin(1.7 * t), .22 * math.sin(1.3 * t), .2)
        s = math.sin(4 * t)
        zi(T, t, z, (.52, -.20, 1.35 + .12 * s, -.2, .4), (-.52, -.20, 1.35 - .12 * s, -.2, .4), 1, yaw=-.25, pitch=.10, brows=.9, blink=lt - 2.8)
        hd = z.matrix_basis @ Vector((0, -.02, 1.62))
        HZ.location, HZ.rotation_euler = hd, z.rotation_euler
        e = fall(lt, 1.7)
        q2 = max(0, lt - 1.7)
        bu(T, t, lt, b, 1.75, 6.0, -.25 + .3 * math.sin(1.5 * t), z=e - 1.1 if e else -30, look=(-.3, -.5), wide=1.5, brow=1.0, tilt=.20 * math.sin(2.2 * t), arms=(2.4 + .3 * s, 2.4 - .3 * s), blink=lt - 3.6)
        _rise(B1, t, [(-1.2 + .3 * q, 6.1, (a or 0) + .1)], 1 if a else 0, 1.6, .7)
        _rise(B2, t, [tuple(hd + Vector((.2, 0, .3))) if c else (0, 0, 0)], 1 if c else 0, 1.4, .7)
        _rise(B3, t, [(1.75, 5.9, (e or 0) + .8)], 1 if e else 0, 1.6, .8)
        dolly(ease(u), (-.65, .85, .75), (.45, .95, 1.55), (.05, 6, 2.95), (.25, 6, 2.15), lerp(20, 22, u), (.06, -.06))
        return {}
    return anim


def s_shut(S, T):
    """The animal hangs before us in the water, eyes as big as buttons; then the lids come down like two shutters, click, click; Burghi knocks on them, holds up three fingers, pulls a face, turns upside down: no answer, only a smile."""
    h, WD, SH = _bed(52)
    p = Plat()
    b, TH = burghi()
    B1 = _bub(14)
    keylight(1.4, (0, 5.4, 1.6))

    def anim(t, lt, u):
        _sway(WD, SH, t)
        sh = u > .16
        bo = .05 * math.sin(1.8 * t)
        p.put(t, (.45, 5.35, 1.15 + bo), -.30, 1.7, (.0, .0), 1.3 if u < .13 else .5, lt - .55 if u < .16 else 9, .5, swim=.8, tail=.25, nod=.02 + .04 * math.sin(2 * t), shut=sh, open=.25 * (u > .75))
        k = seg(u, .24, .30) * (1 - seg(u, .42, .48))
        fl = ease(seg(u, .62, .78))
        kn = abs(math.sin(13 * t)) * k
        cz = .60 + .06 * math.sin(2.1 * t)
        bu(T, t, lt, b, -1.05, 5.35, .55, z=cz, look=(.8, .1), wide=1.4, brow=.5 + .5 * math.sin(3 * t), tilt=0, nod=.05, arms=(1.5, 1.75 + .20 * kn + .5 * (.5 < u < .62)), blink=lt - 3.5)
        if fl > 0:
            a = PI * fl
            b.rotation_euler.y = a
            b.location.x = -1.05 + 0
            b.location.z = cz + 1.0 * (1 - math.cos(a)) + 0
        _rise(B1, t, [(.30, 4.6, 1.35 + bo), (-1.0, 5.2, 2.2)], 1, 1.8, .45)
        dolly(ease(u), (-.45, 1.35, 1.25), (.20, 1.55, 1.55), (-.25, 6, 1.38), (-.15, 6, 1.45), lerp(26, 25, u), (-.05, .05))
        return {}
    return anim


def s_doors(S, T):
    """Inside the head, as a small house: a hall of quilt with two round windows, two ear doors, one nose tap; a tiny caretaker of felt runs from one to the other: shutters down, doors bolted, tap closed; it is dark; a single red lamp marked with a flash goes on."""
    P.air("rivr54", 1.9)
    n, m = 60, 26
    a, q = np.meshgrid(np.linspace(-.15 * PI, 1.15 * PI, n), np.linspace(0, 1, m))
    K.mesh("hal", np.stack([4.2 * np.cos(a), 3.2 + 6.0 * q, .2 + 3.6 * np.sin(a) + .06 * np.abs(np.sin(9 * a)) * np.abs(np.sin(7 * PI * q))], -1).reshape(-1, 3), OK.grid(n, m), FELT(5), None)
    hb(FELT(0), None, (0, 6, -.05), (4.6, 4, .05), bevel=0)
    stitches([[(-4 + .1 * i, 2.5 + 1. * j, .004) for i in range(80)] for j in range(7)], THR(1), .14, .10, .014, .010)
    hb(FELT(7), None, (0, 9.0, 2.0), (4.6, .06, 2.4), bevel=0)
    gl = [glow("h_wi%d" % i, (.72, .92, .46), 1.1) for i in range(2)]
    SHT = []
    for i, q_ in enumerate((-1, 1)):
        cyl(gl[i], None, (q_ * 1.15, 8.90, 2.35), .62, .05, (PI / 2, 0, 0), n=70)
        ring(BRAS(), None, (q_ * 1.15, 8.86, 2.35), .66, .07, (PI / 2, 0, 0))
        e = K.empty("sht", (q_ * 1.15, 8.78, 0))
        for k in range(9):
            hb(FELT(1), e, (0, 0, 2.94 - .148 * k), (.70, .025, .070), bevel=.02)
        SHT.append(e)
    DO = []
    for q_ in (-1, 1):
        hb(INK(), None, (q_ * 3.05, 8.92, 1.05), (.50, .02, 1.0), bevel=0)
        e = K.empty("ead", (q_ * 3.55, 8.86, 0))
        hb(O.WOOD(1), e, (-q_ * .50, 0, 1.05), (.50, .04, 1.0), bevel=.02)
        ring(FELT(4), e, (-q_ * .50, -.05, 1.45), .20, .045, (PI / 2, 0, 0))
        ring(FELT(4), e, (-q_ * .47, -.05, 1.42), .10, .030, (PI / 2, 0, 0))
        DO.append((q_, e))
    K.tube("pip", [(0, 8.9, 1.15), (0, 8.4, 1.15), (0, 8.2, 1.05), (0, 8.2, .85)], .10, BRAS(), None)
    TW = K.empty("tap", (0, 8.45, 1.32))
    ring(RED(), TW, (0, 0, 0), .19, .030)
    for k in range(2):
        hb(RED(), TW, (0, 0, 0), (.18, .018, .018), (0, 0, k * PI / 2), bevel=0)
    DP = [ball(DROP(), None, (0, 0, -30), .04) for _ in range(6)]
    f = M3.grandson(.9)
    LM = K.empty("lmp", (0, 8.85, 3.45))
    lm = glow("h_red", (1, .52, .10), .05)
    ball(lm, LM, (0, 0, 0), (.22, .12, .22))
    K.mesh("flh", [(.03, -.135, .14), (-.08, -.135, -.02), (-.01, -.135, -.02), (-.04, -.135, -.15), (.08, -.135, .03), (.01, -.135, .03)], [(0, 1, 2, 3, 4, 5)], INK(), LM, smooth=False)
    LI = K.light("POINT", (0, 7.8, 3.3), 0, (1, .52, .16), .2)
    LW = K.light("AREA", (0, 7.4, 2.6), 120, (.80, 1, .62), 1.6)
    keylight(.8, (0, 6, 1.6))
    ST = [(-1.15, .08), (1.15, .24), (-2.75, .42), (2.75, .60), (.55, .76)]

    def anim(t, lt, u):
        k = max(i for i, (_, s) in enumerate(ST) if u >= s) if u >= ST[0][1] else 0
        x0 = ST[k - 1][0] if k else -3.0
        g = seg(u, ST[k][1] - .0, ST[k][1] + .09) if k else seg(u, 0, .08)
        x = lerp(x0, ST[k][0], g)
        run = 0 < g < 1
        c = [ease(seg(u, s + .08, s + .15)) for _, s in ST]
        for i, e in enumerate(SHT):
            for j, o in enumerate(e.children):
                o.location.z = 2.94 - .148 * j * c[i]
        for i, (q_, e) in enumerate(DO):
            e.rotation_euler = (0, 0, -q_ * -1.7 * (1 - c[2 + i]))
        TW.rotation_euler = (0, 0, 7 * c[4])
        for i, o in enumerate(DP):
            q = (1.3 * t + i / 6) % 1
            o.location = (0, 8.2, .80 - .78 * q * q) if c[4] < .9 else (0, 0, -30)
        lit = (1 - .5 * c[0] - .5 * c[1])
        LW.data.energy = 6 + 150 * lit
        for i in range(2):
            for nd in gl[i].node_tree.nodes:
                for s in nd.inputs:
                    if s.name in ("Emission Strength", "Strength"):
                        s.default_value = 1.1 * (1 - c[i]) + .02
        on = seg(u, .92, .94)
        for nd in lm.node_tree.nodes:
            for s in nd.inputs:
                if s.name in ("Emission Strength", "Strength"):
                    s.default_value = .05 + 1.2 * on
        LI.data.energy = 90 * on
        f.R.location = (x, 7.9, .05 * abs(math.sin(15 * t)) * run)
        d = 1 if ST[k][0] > x0 else -1
        f.R.rotation_euler = (0, .07 * math.sin(15 * t) * run, (.9 * d if run else PI * .85) if u < .9 else 0)
        up = .5 + .5 * math.sin(20 * t)
        f.pose(t, look=(0, .4), wide=1.0, brow=.5, nod=-.1, blink=lt - 2.2, a=(.24, -.34, 1.10 + .25 * up * (not run)), b=(-.24, -.34, 1.30 - .25 * up * (not run)))
        dolly(ease(u), (-.75, 1.25, 1.15), (.45, 2.15, 1.75), (-.35, 8, 1.55), (.10, 8, 1.95), lerp(21, 22, u), (.05, -.04))
        return {}
    return anim


def s_stones(S, T):
    """He swims with shut lids straight at a wall of round stones; Burghi rides before him, throws away stones left and right, holds a pillow in front, shuts his own eyes; the animal curves through the one narrow gap like a thread through a needle; Burghi bumps."""
    h, WD, SH = _bed(54, weed=False)
    r = random.Random(3)
    sm = [K.pbr("h_stn%d" % i, c, .85, bump=.5, bscale=8) for i, c in enumerate(((.16, .17, .10), (.24, .20, .11), (.11, .15, .12)))]
    for i in range(34):
        x, zz = 1.15 + r.uniform(-.55, 2.6), r.uniform(.1, 2.9)
        y = 6.3 + r.uniform(-.6, 1.4)
        if (x - 1.75) ** 2 + (zz - 1.35) ** 2 < .62:
            continue
        s = r.uniform(.30, .60)
        ball(sm[i % 3], None, (x, y, zz * .9), (s * 1.15, s, s * .8), (0, r.uniform(-.4, .4), 0))
    ring(sm[1], None, (1.75, 6.1, 1.35), .78, .22, (PI / 2, 0, 0))
    p = Plat()
    b, TH = burghi()
    PL = hb(FELT(1), None, (0, 0, 0), (.34, .10, .26), bevel=.09)
    B1 = _bub(16)
    FS = [(ball(sm[i % 3], None, (0, 0, -30), .1), i) for i in range(6)]
    keylight(1.4, (0, 5.4, 1.7))

    def anim(t, lt, u):
        g = seg(u, .0, 1.0)
        x = lerp(-2.5, 1.75, ease(seg(g, 0, .80)))
        zz = 1.15 + .25 * math.sin(2.2 * t) * (1 - g) + .20 * g
        th = ease(seg(u, .72, .98))
        p.put(t, (x + .25 * th, lerp(5.1, 7.6, th), zz), lerp(PI / 2, PI * .98, ease(seg(u, .60, .82))), 1.5, shut=True, brow=.4, swim=1.5, tail=.5, wide=.5, blink=9, open=.2)
        bx = lerp(-1.35, 1.15, ease(seg(g, 0, .62)))
        hit = max(0, u - .62)
        w = math.exp(-10 * hit) * (hit > 0)
        bu(T, t, lt, b, bx - .12 * w, 5.25, .15, z=.55 + .07 * math.sin(2.3 * t), look=(-.7, .1) if u < .5 else (0, 0), wide=1.5, brow=1.0, blink=.05 if .46 < u < .66 else lt - 2.0, tilt=.10 * math.sin(5 * t) - .30 * w, arms=(1.9 + .5 * math.sin(9 * t) * (u < .45), 1.9 - .5 * math.sin(9 * t) * (u < .45)))
        PL.location, PL.rotation_euler = (bx + .52 - .1 * w, 5.05, 1.45), (0, .2, .3)
        PL.scale = (.34 - .10 * w, .10, .26 + .05 * w)
        for o, i in FS:
            q = (1.1 * t + i / 6) % 1
            sd = 1 if i % 2 else -1
            o.location = (bx + sd * (.4 + 1.5 * q), 4.9 - .4 * q, 1.4 + .9 * q - 1.4 * q * q) if u < .46 else (0, 0, -30)
            o.scale = (.12, .10, .09)
            o.rotation_euler = (5 * q, 4 * q, 0)
        _rise(B1, t, [(x, 5.0, zz + .2), (bx, 5.1, 2.2)], 1, 1.7, .55)
        dolly(ease(u), (-1.05, .75, 1.15), (.95, 1.05, 1.55), (-.75, 6, 1.35), (.95, 6, 1.45), lerp(21, 24, u), (-.05, .06))
        return {}
    return anim


def s_sparks(S, T):
    """In the dark water every creature that moves is written in thin gold lines: a shrimp flicks and a net of rings runs out from it, a worm rolls, a frog kicks, a snail glides; Ziad conducts them with one finger, and each answers with its own spark."""
    h, WD, SH = _bed(55, .75, amp=.2)
    g1 = glow("h_gl1", (1, .70, .24), 1.15)
    CRs = []
    e = shrimp()
    CRs.append((e, (-1.95, 6.0, 1.25), 1.5))
    wm = K.tube("wrm", [(0, 0, .1 * i) for i in range(9)], .075, K.pbr("h_wrm", (.52, .25, .10), .6), None, [.5, .9, 1, 1, 1, 1, 1, .9, .5])
    fr, fe, sac, mo = M3.frog(None, 1.25, 0)
    sn = K.empty("snl", (0, 0, 0))
    K.tube("snl", [(-.30, 0, .04), (0, 0, .06), (.26, 0, .07), (.40, 0, .20)], .060, K.pbr("h_snb", (.50, .40, .16), .5, coat=.5), sn, [.3, 1, 1, .8])
    sp = [(-.05 + (.20 - .028 * i) * math.cos(.55 * i), -.04 * 0, .26 + (.20 - .028 * i * .9) * math.sin(.55 * i)) for i in range(7)]
    ball(FELT(0), sn, (-.05, 0, .26), (.22, .13, .22))
    K.tube("sns", [(-.05 + (.19 - .0078 * i) * math.cos(.5 * i), -.125, .26 + (.19 - .0078 * i) * math.sin(.5 * i)) for i in range(24)], .012, IVOR(), sn)
    for q in (-1, 1):
        K.tube("sne", [(.40, q * .03, .22), (.46, q * .06, .36)], .010, K.pbr("h_snb", (.50, .40, .16), .5), sn)
        ball(INK(), sn, (.46, q * .06, .37), .02)
    RG = [[ring(g1, None, (0, 0, -30), 1., .012, (PI / 2, 0, 0)) for _ in range(4)] for _ in range(4)]
    ZG = [K.tube("zig", [(0, 0, .1 * k) for k in range(8)], .011, g1, None) for _ in range(8)]
    z = ziad(hat=False)
    HZ = K.empty("hlm", (0, 0, 0))
    _helm(HZ, 0, .72)
    keylight(1.25, (0, 5.4, 1.5))
    K.light("AREA", (0, 5, 5), 60, (.7, 1, .7), 3)
    C_ = [(-1.95, 5.9, 1.35), (1.95, 5.7, 1.85), (-1.05, 5.0, .30), (1.35, 4.9, .45)]

    def anim(t, lt, u):
        _sway(WD, SH, t)
        k = [math.exp(-5 * ((1.15 * lt + .25 * i) % 1)) for i in range(4)]
        sx = C_[0]
        CRs[0][0].location, CRs[0][0].scale = (sx[0] + .12 * k[0], sx[1], sx[2] + .1 * math.sin(2 * t)), (1.35,) * 3
        CRs[0][0].rotation_euler = (0, -.5 * k[0] + .1 * math.sin(3 * t), .2)
        c = Vector(C_[1])
        A.pts(wm, [c + Vector((-.42 + .105 * i, 0, .13 * math.sin(.9 * i + 6 * t) * (.5 + k[1]))) for i in range(9)])
        fr.location, fr.rotation_euler = (C_[2][0], C_[2][1], .03 + .30 * k[2]), (-.2 * k[2], 0, .3)
        fe.put((.5, .4), .9, lt - 2.0, .3)
        sn.location, sn.scale = (C_[3][0] - .12 * lt, C_[3][1], .02), (1.4,) * 3
        cs = [Vector(CRs[0][0].location) + Vector((0, 0, .15)), c, Vector(fr.location) + Vector((0, 0, .3)), Vector(sn.location) + Vector((0, 0, .32))]
        for i in range(4):
            for j, o in enumerate(RG[i]):
                q = (1.15 * lt + .25 * i + .0) % 1 - .16 * j
                o.location = cs[i] + Vector((0, .22, 0)) if q > 0 else (0, 0, -30)
                s = .30 + 1.05 * q
                o.scale = (s, s, max(.15, 1 - q))
            for m_ in range(2):
                a = 2.2 * i + PI * m_ + int(1.15 * lt + .25 * i) * 1.7
                q = (1.15 * lt + .25 * i) % 1
                d = Vector((math.cos(a), 0, math.sin(a)))
                n_ = Vector((-d.z, 0, d.x))
                P2 = [cs[i] + Vector((0, -.18, 0)) + d * (.30 + .09 * w * (.5 + q)) + n_ * (.05 * (-1) ** w) for w in range(8)]
                A.pts(ZG[2 * i + m_], P2 if q < .35 else [Vector((0, 0, -30 - .1 * w)) for w in range(8)])
        z.location = (.05, 6.1, .35 + .06 * math.sin(1.8 * t))
        cx = math.sin(2 * PI * 1.15 * lt / 2)
        zi(T, t, z, (.34 + .22 * cx, -.36, 1.42 + .12 * abs(cx), -.9, .2), (-.42, -.26, 1.18 - .06 * cx, -.3, .4), 1, yaw=.35 * cx, pitch=.0, brows=.9, blink=lt - 2.6)
        HZ.location = Vector(z.location) + Vector((0, -.02, 1.62))
        dolly(ease(u), (.55, .75, 1.75), (-.45, 1.05, 1.25), (.05, 6, 1.38), (.05, 6, 1.30), lerp(21, 23, u), (-.05, .05))
        return {}
    return anim


def s_radio(S, T):
    """Burghi sees it so: the bill is a radio, wooden box, brass knobs, a dial; the animal turns the knob with his foot: croak, plop, tick, tick; at the tick the needle stops, the loudspeaker glows and the whole apparatus tugs him to the left like a dog."""
    h, WD, SH = _bed(56)
    p = Plat()
    RD = K.empty("rad", (0, 0, 0))
    hb(O.WOOD(1), RD, (0, 0, .30), (.50, .22, .30), bevel=.06)
    hb(FELT(4), RD, (-.20, -.222, .30), (.22, .01, .22), bevel=.02)
    for i in range(6):
        hb(O.WOOD(2), RD, (-.20, -.235, .14 + .064 * i), (.21, .006, .008), bevel=0)
    dl = glow("h_dia", (1, .76, .34), .5)
    cyl(dl, RD, (.24, -.222, .40), .135, .02, (PI / 2, 0, 0), n=50)
    ring(BRAS(), RD, (.24, -.235, .40), .14, .014, (PI / 2, 0, 0))
    ND = K.empty("ndl", (.24, -.24, .40), RD)
    hb(INK(), ND, (0, 0, .055), (.006, .004, .055), bevel=0)
    KN = [K.empty("knb", (x, -.25, .13), RD) for x in (.14, .34)]
    for e in KN:
        cyl(BRAS(), e, (0, 0, 0), .050, .05, (PI / 2, 0, 0), n=24)
        hb(INK(), e, (0, -.028, .03), (.006, .004, .018), bevel=0)
    AN = [K.tube("ant", [(q * .1, .05, .58), (q * .35, .05, 1.05)], .010, BRAS(), RD) for q in (-1, 1)]
    for q in (-1, 1):
        ball(BRAS(), RD, (q * .35, .05, 1.06), .025)
    b, _ = burghi()
    NT = [K.empty("not", (0, 0, 0)) for _ in range(5)]
    for i, e in enumerate(NT):
        m = FELT((1, 0, 6, 1, 7)[i])
        ball(m, e, (0, 0, 0), (.065, .03, .050), (0, -.4, 0))
        K.tube("not", [(.055, 0, .01), (.055, 0, .28), (.15, 0, .20)], .011, m, e)
    B1 = _bub(12)
    keylight(1.4, (0, 5.4, 1.5))

    def anim(t, lt, u):
        _sway(WD, SH, t)
        fd = u > .60
        tg = ease(seg(u, .72, 1.0)) * .75
        a = 1.1 * math.sin(3.0 * t) if not fd else .55 + .06 * math.sin(30 * t)
        ND.rotation_euler = (0, a, 0)
        KN[0].rotation_euler, KN[1].rotation_euler = (0, 2 * a, 0), (0, 1.0, 0)
        RD.location = (-.25 - tg, 5.05, .62 + .05 * math.sin(2 * t))
        RD.rotation_euler = (0, .04 * math.sin(26 * t) * fd - .16 * seg(u, .72, .78), .15)
        RD.scale = (1.25 * (1 + .02 * math.sin(26 * t) * fd),) * 3
        for nd in dl.node_tree.nodes:
            for s in nd.inputs:
                if s.name in ("Emission Strength", "Strength"):
                    s.default_value = .5 + .7 * fd
        p.put(t, (.05 - tg, 5.72, .95 + .05 * math.sin(2 * t)), .0, 1.45, shut=True, wide=.5, swim=.9, tail=.3 + .4 * fd, nod=.10, yaw=.10 * math.sin(3 * t) * (not fd))
        for i, e in enumerate(NT):
            q = (.42 * t + i / 5) % 1
            e.location = (-.55 - tg + .35 * math.sin(3 * q + i) - .3 * q, 4.72, 1.15 + 1.25 * q)
            e.rotation_euler = (0, .3 * math.sin(3 * t + i), 0)
            s = 1.1 * math.sin(PI * min(1, q * 1.1 + .02)) + .01
            e.scale = (s, s, s)
        bu(T, t, lt, b, 1.55 - .3 * tg, 5.45, -.42, z=.40 + .05 * math.sin(2.4 * t), look=(-.7, -.2), wide=1.2, brow=.8, tilt=.14 * math.sin(5 * t), arms=(1.5 + .5 * math.sin(5 * t), 1.5 - .5 * math.sin(5 * t)), blink=lt - 2.3)
        _rise(B1, t, [(1.5, 5.3, 1.9)], 1, 1.5, .5)
        dolly(ease(u), (.75, 1.15, 1.35), (-.45, 1.05, 1.45), (.35, 6, 1.22), (-.05, 6, 1.28), lerp(25, 23, u), (-.04, .05))
        return {}
    return anim


def s_sweep(S, T):
    """Down at the mud: the head swings left and right like a scythe, a cloud of brown wool rises; a gold spark in the mud, the bill turns back, pecks: a shrimp flies up and is caught; Ziad swims beside, a hand on his hat, and holds up his thumb."""
    h, WD, SH = _bed(57)
    mud = K.pbr("h_mud", (.17, .105, .042), .95, bump=1.2, bscale=14)
    n, m = 80, 30
    X, Y = np.meshgrid(np.linspace(-6, 6, n), np.linspace(3.0, 6.4, m))
    MD = K.mesh("mud", np.stack([X, Y, 0 * X], -1).reshape(-1, 3), OK.grid(n, m), mud, None)
    p = Plat()
    PF = [Puff(12, (.25, .165, .075), .6, 57 + i) for i in range(3)]
    e = shrimp()
    SK = [ring(glow("h_gl1", (1, .70, .24), 1.15), None, (0, 0, -30), 1., .014) for _ in range(3)]
    z = ziad(hat=False)
    HZ = K.empty("hlm", (0, 0, 0))
    _helm(HZ, 0, .72)
    B1 = _bub(14)
    keylight(1.4, (0, 5.2, 1.3))

    def anim(t, lt, u):
        _sway(WD, SH, t)
        fd = seg(u, .62, .66)
        x = lerp(-1.75, .15, seg(u, 0, .62))
        sw = math.sin(5.2 * t) * (1 - fd)
        z0 = .10 + .06 * np.sin(2.2 * X) * np.cos(2.7 * Y) + .05
        z0 = z0 - .14 * np.exp(-((Y - 4.55) / .28) ** 2) * (X < x + .5) * (.6 + .4 * np.cos(5 * X))
        z0 = np.where((Y < 3.15) | (Y > 6.25), -.2, z0)
        A.put(MD, np.stack([X, Y, z0], -1).reshape(-1, 3))
        cat = ease(seg(u, .72, .80))
        p.put(t, (x, 5.15, .42 + .16 * cat), .85 - .5 * fd, 1.55, shut=True, wide=.5, swim=1.2, tail=.4, yaw=.55 * sw, nod=.32 - .85 * math.sin(PI * seg(u, .68, .86)), open=1.0 * (.70 < u < .80), cheek=.9 * (u > .82))
        for i, f in enumerate(PF):
            q = (.55 * t + i / 3) % 1
            f.put(q, (x + .50 + .2 * math.sin(5 * (t - q)), 4.5, .22), .42)
        src = Vector((.62, 4.42, .20))
        up = seg(u, .66, .78)
        e.location = src + Vector((-.10 * up, 0, 1.6 * up - 1.15 * up * up)) if .66 < u < .79 else (0, 0, -30)
        e.rotation_euler, e.scale = (0, 9 * up, .2), (.75,) * 3
        for i, o in enumerate(SK):
            q = (1.7 * t + i / 3) % 1
            o.location = src + Vector((0, 0, .02 + .05 * i)) if .48 < u < .68 else (0, 0, -30)
            o.scale = (.10 + .45 * q, .10 + .45 * q, 1 - .8 * q)
        z.location = (1.45, 6.3, .25 + .07 * math.sin(1.9 * t))
        zi(T, t, z, (.42, -.24, 1.05 + .06 * math.sin(3 * t), -.2, .4), (-.36, -.34, 1.36, -1.1, .2) if u > .74 else (-.52, -.30, 1.02, -.4, .3), 1, yaw=-.40, pitch=.20 * (u < .74), brows=.8, blink=lt - 2.9)
        HZ.location = Vector(z.location) + Vector((0, -.02, 1.62))
        _rise(B1, t, [(x + .5, 4.6, .7), (1.5, 6.1, 2.2)], 1, 1.8, .5)
        dolly(ease(u), (-.85, 1.05, .75), (.35, .95, 1.15), (-.35, 6, .98), (.30, 6, 1.10), lerp(23, 25, u), (.05, -.05))
        return {}
    return anim


def s_socks(S, T):
    """Burghi's bedroom of patchwork: he throws clothes out of a chest in high curves: hats, a tie, trousers, a teapot; on the lampshade behind him, on the bed post, on his own thimble hang striped socks; he turns round: his eyes go everywhere but there."""
    P.air("shop54", 1.8)
    shop(5, 8.6, 58)
    CH = K.empty("chs", (.15, 5.9, 0))
    hb(O.WOOD(1), CH, (0, 0, .32), (.75, .40, .32), bevel=.04)
    for x in (-.5, .5):
        hb(BRAS(), CH, (x, -.41, .32), (.035, .01, .31), bevel=0)
    LD = K.empty("lid", (0, .40, .64), CH)
    hb(O.WOOD(2), LD, (0, -.38, .05), (.77, .41, .06), bevel=.05)
    LD.rotation_euler = (-1.75, 0, 0)

    def sock(par, loc, i, rot=(0, 0, 0), s=1.):
        E = K.empty("sck", loc, par)
        E.rotation_euler, E.scale = rot, (s,) * 3
        P2 = [(0, 0, 0), (0, 0, -.11), (0, 0, -.22), (.0, 0, -.33), (.06, 0, -.42), (.18, 0, -.45), (.27, 0, -.44)]
        for k in range(6):
            K.tube("sck", [P2[k], tuple(Vector(P2[k]).lerp(Vector(P2[k + 1]), .5)), P2[k + 1]], .075, FELT((i, 4)[k % 2]), E)
        return E
    cyl(BRAS(), None, (2.25, 6.6, .85), .03, 1.7)
    V.lathe("lsh", [(.42, 1.55), (.22, 2.15), (.21, 2.15), (.41, 1.55)], FELT(1), None, n=60).location = (2.25, 6.6, 0)
    ball(glow("h_win", (.98, .82, .42), .85), None, (2.25, 6.6, 1.75), .10)
    SKs = [sock(None, (2.12, 6.12, 1.98), 0, (0, .1, 0)), sock(None, (-2.55, 6.05, 1.68), 6, (0, -.1, 0))]
    hb(O.WOOD(1), None, (-2.55, 6.4, .85), (.07, .07, .85), bevel=.02)
    ball(O.WOOD(1), None, (-2.55, 6.4, 1.75), .10)
    hb(O.WOOD(1), None, (-3.3, 6.4, .62), (.8, .05, .40), bevel=.03)
    b, TH = burghi()
    s3 = sock(TH, (.17, -.20, .22), 0, (0, .15, 0), .62)
    IT = []
    for i in range(8):
        e = K.empty("itm", (0, 0, 0))
        if i % 4 == 0:
            V.lathe("hat", [(.24, 0), (.13, .02), (.12, .16), (0, .18)], FELT(i + 2), e, n=40)
        elif i % 4 == 1:
            K.mesh("tie", [(-.03, 0, .3), (.03, 0, .3), (.07, 0, -.2), (0, 0, -.3), (-.07, 0, -.2)], [(0, 1, 2, 3, 4)], FELT(i), e, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .02
        elif i % 4 == 2:
            for q in (-1, 1):
                hb(FELT(i), e, (q * .09, 0, -.10), (.075, .03, .26), (0, q * -.12, 0), bevel=.02)
        else:
            ball(BRAS(), e, (0, 0, 0), (.15, .13, .12))
            K.tube("spt", [(.12, 0, 0), (.22, 0, .05), (.26, 0, .12)], .025, BRAS(), e)
            ring(BRAS(), e, (-.17, 0, 0), .07, .016, (PI / 2, 0, 0))
        IT.append((e, i))
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        th = u < .66
        j = abs(math.sin(6.5 * t)) * th
        tu = ease(seg(u, .66, .74))
        lk = (math.sin(5 * t), .5 * math.cos(3.7 * t)) if tu > .5 else (.2, -.8)
        bu(T, t, lt, b, .15 - .05 * tu, 5.15 - .0 * tu, .35 * math.sin(6.5 * t) * th, z=.02 + .04 * j, look=lk, wide=1.35, brow=.6, nod=.20 * (1 - tu), tilt=.08 * math.sin(3 * t), arms=(1.4 + 1.4 * j, 2.8 - 1.4 * j) if th else (2.1, 2.1), blink=lt - 3.7)
        s3.rotation_euler = (0, .15 + .10 * math.sin(6 * t), 0)
        for e, i in IT:
            q = (.62 * lt + i / 8) % 1
            sd = 1 if i % 2 else -1
            v = Vector((.15 + sd * 2.1 * q, 5.8 - 1.0 * q, .6 + 4.4 * q - 4.7 * q * q))
            t0 = lt - q / .62
            if t0 < 0 or t0 > .60 * 5:
                v = Vector((0, 0, -30))
            e.location = v
            e.rotation_euler = (3 * q, 7 * sd * q, i)
        SKs[0].rotation_euler = (0, .1 + .08 * math.sin(2 * t), 0)
        dolly(ease(u), (-.85, .85, 1.45), (.45, 1.25, 1.65), (-.10, 6, 1.32), (.15, 6, 1.42), lerp(22, 25, u), (.05, -.05))
        return {}
    return anim


def s_found(S, T):
    """A cave of quilts under a root: the animal shoots out of a cloud of wool with cheeks like balloons and swims up in a spiral towards the light; Ziad waves, takes Burghi, who is just reading a map upside down, by the arm, and all three rise in a rope of bubbles."""
    h, WD, SH = _bed(59, amp=.5)
    for k, (a, b_) in enumerate((((-4, 8.5, 0), (-1.2, 7.4, 1.9)), ((-1.2, 7.4, 1.9), (1.6, 7.8, 1.5)), ((1.6, 7.8, 1.5), (3.6, 8.6, 0)))):
        K.tube("rot", [a, tuple(Vector(a).lerp(Vector(b_), .5) + Vector((0, 0, .25))), b_], .26 - .02 * k, O.WOOD(2), None)
    for i in range(7):
        x = -2.6 + .85 * i
        K.tube("rt2", [(x, 7.5, 1.75), (x + .1, 7.4, 1.0), (x - .05, 7.45, .35)], .05, O.WOOD(2), None, [1.2, .8, .4])
    p = Plat()
    z, (b, _) = ziad(hat=False), burghi()
    HZ = K.empty("hlm", (0, 0, 0))
    _helm(HZ, 0, .72)
    MP = hb(PAPER(), None, (0, 0, 0), (.30, .008, .22), bevel=0)
    PF = Puff(20, (.25, .165, .075), .8, 59)
    B1, B2 = _bub(20), _bub(16)
    keylight(1.4, (0, 5.4, 1.8))

    def anim(t, lt, u):
        _sway(WD, SH, t)
        g = seg(u, .04, .95)
        a = 2.2 * PI * g - .5 * PI
        r_ = lerp(.2, 1.15, min(1, g * 3))
        c = Vector((.05 + r_ * math.cos(a), 5.9 + .6 * r_ * math.sin(a), lerp(.55, 3.0, g ** 1.3)))
        d = Vector((-math.sin(a), .6 * math.cos(a), 0))
        p.put(t, c, math.atan2(d.x, -d.y), 1.45, (0, .5), .9, lt - 1.9, .6, swim=1.6, tail=.5, pitch=-.35, cheek=1.0)
        PF.put(seg(u, .0, .45), (.1, 6.6, .5), .8)
        up = ease(seg(u, .46, 1.0))
        s = math.sin(5 * t)
        z.location = (1.25 - .25 * up, 5.6, .20 + 1.15 * up)
        zi(T, t, z, (.44, -.24, 1.42 + .10 * s, -1.0, .2) if u < .5 else (.52, -.2, 1.2 + .15 * s, -.2, .4), (-.52, -.30, 1.16, -.3, .3), 1, yaw=-.40 + .3 * (u > .5), pitch=-.05, brows=.9, blink=lt - 2.7)
        HZ.location = Vector(z.location) + Vector((0, -.02, 1.62))
        gr = seg(u, .44, .50)
        bu(T, t, lt, b, lerp(-1.45, -.25, ease(gr) * .55) + .0, 5.35, .15, z=.25 + 1.05 * up, look=(0, -.5) if gr < .5 else (.6, .6), wide=1.1 + .4 * gr, brow=-.2 + 1.1 * gr, nod=.12 * (1 - gr), tilt=.12 * math.sin(3 * t) * gr, arms=(1.75, 1.75) if gr < .5 else (2.3, 1.6), blink=lt - 2.2)
        q = max(0, u - .47) * 4
        MP.location = Vector((-1.45, 4.92, 1.32)) if gr < .5 else Vector((-1.6 - .3 * q, 4.8, 1.2 - .30 * q))
        MP.rotation_euler = (-.4, .1 * math.sin(3 * t) + .8 * q, .1)
        _rise(B1, t, [tuple(c)], 1, 1.2, .8)
        _rise(B2, t, [(b.location.x, 5.2, 1.6 + 1.05 * up), tuple(Vector(z.location) + Vector((.2, -.1, 1.9)))], 1, 1.7, .55)
        dolly(ease(u), (-.75, .75, .95), (.55, .85, 1.35), (.0, 6, 1.35), (.05, 6, 2.05), lerp(21, 20, u), (.06, -.06))
        return {}
    return anim
