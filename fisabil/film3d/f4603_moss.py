"""FILM 46, scene 3: home, a forest on top of an old roof.

Lines: 0 B Ziad! have we become small... or has the world grown? | 1 Z we are in a green forest... on top of an old roof! | 2 B and what does Dabdoub eat? honey? | 3 Z he pricks the plant with two needles... and drinks what is in it! | 4 B green juice without a glass! splendid! | 5 Z and when his skin gets tight... he takes all of it off! | 6 B and why did he leave it here? it is full of balls! | 7 Z this is a cradle! the mother puts her eggs into her old skin! | 8 B I throw my old socks away... and she makes a house of them!"""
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
    import iceship as D0
    import circus as C0
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "Wikipedia"), (5, 5, "Wikipedia"), (7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_small)), dict(t0=w(1) - .3, f=live(s_roof)), dict(t0=w(2) - .3, f=live(s_eat)), dict(t0=w(3) - .3, f=live(s_needles)),
            dict(t0=w(4) - .3, f=live(s_juice)), dict(t0=w(5) - .3, f=live(s_skin)), dict(t0=w(6) - .3, f=live(s_balls)), dict(t0=w(7) - .3, f=live(s_cradle)),
            dict(t0=w(8) - .3, f=live(s_socks))]


def _wood(seed=1, n=26, k=1.2, gap=1.25, dr=16, look="moss46"):
    P.air(look, k)
    ground()
    M_ = moss(n, seed, gap=gap)
    return M_, drops(dr, seed + 5)


def _sway(M_, D_, t):
    for i, E in enumerate(M_):
        E.rotation_euler.x = .05 * math.sin(1.1 * t + i)
        E.rotation_euler.y = .05 * math.sin(.9 * t + 2 * i)
    for i, (o, p, q, f) in enumerate(D_):
        o.location = p + Vector((.03 * math.sin(t + i), 0, .03 * math.sin(1.4 * t + 2 * i)))


def s_small(S, T):
    """A drop of water as large as a car hangs over Burghi, he sees himself in it upside down; it falls, swallows him whole; inside the drop he turns, hat over head."""
    M_, D_ = _wood(1)
    b = master()
    z = C0.ziad()
    BG = ball(DROP(), None, (0, 0, -9), 1.)
    keylight(1.2, (0, 2.9, 1.3))
    hit = .52

    def anim(t, lt, u):
        _sway(M_, D_, t)
        k = seg(u, .36, hit)
        d = max(0, u - hit) * lt / max(u, 1e-6)
        w = math.sin(11 * d) * math.exp(-2.2 * d)
        if u < hit:
            BG.location, BG.scale = (-.62, 3.45, lerp(3.35 + .04 * math.sin(3 * t), 1.05, k * k)), (.62, .62, .62 + .16 * math.sin(PI * min(1, k + .3)))
        else:
            BG.location, BG.scale = (-.62, 3.45, .92 + .05 * w), (.92 * (1 + .14 * w), .92 * (1 + .14 * w), .92 * (1 - .14 * w))
        q = ease(seg(u, hit, hit + .08))
        bu(T, t, lt, b, -.62 + .04 * math.sin(2 * t) * q, 3.45, .2 + .5 * math.sin(1.6 * t) * q, z=.12 * q + .05 * math.sin(2.2 * t) * q, look=(.3 * math.sin(4 * t), lerp(.9, .1, q)), wide=lerp(1.2, 1.55, q), brow=1., tilt=.16 * math.sin(1.8 * t) * q, arms=(lerp(1.3, 2.3, q) + .15 * math.sin(3 * t), lerp(1.3, 2.3, q) - .15 * math.sin(3 * t)), blink=lt - .8)
        z.location = (.95, 3.5, 0)
        s = seg(u, .38, .46)
        zi(T, t, z, (lerp(.26, .50, s), -.24, lerp(1.0, 1.30, s), .1, .8), (lerp(-.26, -.46, s), -.28, lerp(1.0, 1.35, s), -.1, .8), 1, yaw=-.45, brows=1., blink=lt - .9)
        dolly(u, (-.45, -.95, 1.05), (.15, -.95, 1.35), (.05, 4.2, 1.55), (.02, 4.0, 1.12), 28, (-.05, .03))
        return {}
    return anim


def s_roof(S, T):
    """The camera draws back and up out of the forest: it was one green cushion on a red roof tile, the house, chimney, village in the evening; two tiny dots wave from the cushion; a cat steps over the forest."""
    P.air("eve46", 1.2)
    tm = [K.pbr("o_tl%d" % i, c, .85, bump=.7, bscale=14) for i, c in enumerate(((.46, .15, .050), (.38, .115, .040), (.52, .20, .070)))]
    RF = K.empty("rof", (0, 4.0, .55))
    RF.rotation_euler = (.42, 0, 0)
    r = random.Random(3)
    n = 14
    a = np.linspace(-1.35, 1.35, n)
    base = [K.mesh("tle", np.concatenate([np.stack([.17 * np.sin(a), 0 * a + y, .10 * np.cos(a)], -1) for y in (-.26, .26)]), OK.grid(n, 2), m, RF) for m in tm]
    for o in base:
        o.modifiers.new("s", "SOLIDIFY").thickness = .025
        o.location = (0, 0, -9)
    for j in range(8):
        for i in range(21):
            o = base[r.randrange(3)].copy()
            bpy.context.scene.collection.objects.link(o)
            o.parent = RF
            o.location, o.rotation_euler = (-3.3 + .33 * i, -1.4 + .42 * j, .012 * j + .0), (-.06, 0, r.uniform(-.03, .03))
    CU = K.empty("cus", (.10, -.62, .13), RF)
    ball(GREEN(2), CU, (0, 0, 0), (.34, .30, .13))
    for i in range(420):
        x, y = r.gauss(0, .13), r.gauss(0, .11)
        if (x / .32) ** 2 + (y / .28) ** 2 > 1:
            continue
        zz = .13 * math.sqrt(max(0, 1 - (x / .34) ** 2 - (y / .30) ** 2))
        K.prim("cone", "tft", GREEN(i), CU, loc=(x, y, zz + .015), rot=(r.uniform(-.4, .4) - 1.2 * y, r.uniform(-.4, .4) + 1.6 * x, 0), radius1=.013, radius2=.001, depth=r.uniform(.05, .10), vertices=4)
    hb(BRICK(), None, (1.75, 5.9, 2.1), (.34, .30, .8), bevel=.02)
    hb(O.WOOD(0), None, (1.75, 5.9, 2.92), (.40, .36, .05), bevel=.02)
    PF = Puffs(12, (.78, .66, .42), .5)
    for i in range(9):
        house((-6.5 + 1.7 * i, 13 + 1.2 * (i % 3), -1.5 + .3 * (i % 2)), 1.2, i % 3)
    ball(glow("o_sun", (1, .70, .18), 1.1), None, (-3.0, 22, 3.6), 1.1)
    CA = K.empty("cat", (0, 0, 0))
    cm = K.pbr("o_cat", (.13, .075, .035), .9, bump=1.2, bscale=40)
    ball(cm, CA, (0, 0, .42), (.42, .16, .17))
    ball(cm, CA, (.46, -.03, .60), (.16, .14, .15))
    for q in (-1, 1):
        K.prim("cone", "cat", cm, CA, loc=(.48 + .0 * q, -.03 + q * .08, .76), radius1=.05, radius2=.005, depth=.12, vertices=10)
        ball(MUST(), CA, (.585, -.09 + .05 * q - .02, .63), (.02, .028, .03))
    LG = [K.empty("ctl", (x, y, .40), CA) for x in (-.28, .28) for y in (-.07, .07)]
    for o in LG:
        K.tube("ctl", [(0, 0, 0), (.01, 0, -.22), (0, 0, -.40)], .045, cm, o, [1.2, .9, 1.])
    TL = K.tube("ctt", [(-.40, 0, .48), (-.62, 0, .62), (-.66, 0, .86), (-.56, 0, 1.0)], .045, cm, CA, [1, 1, .9, .6])
    assert TL
    keylight(1.1, (0, 3.0, 1.1))

    def anim(t, lt, u):
        PF.put(.5 * t, (1.75, 5.9, 2.95), (.4, 0, .9), .22)
        k = ease(seg(u, .0, .75))
        q = seg(u, .45, 1.)
        CA.location = (lerp(-2.6, 1.2, q), 3.95, .52 + .03 * abs(math.sin(6 * t)))
        for i, o in enumerate(LG):
            s = math.sin(6 * t + PI * (i % 2) + (i > 1) * 1.2)
            o.rotation_euler = (0, .5 * s, 0)
            o.location.z = .40 + (.10 if .35 < q < .75 else .02) * max(0, s)
        dolly(k, (.12, 2.55, .72), (.25, -1.75, 2.05), (.10, 3.5, .52), (.05, 5.2, 1.15), lerp(30, 27, k), (0, -.04))
        return {}
    return anim


def s_eat(S, T):
    """A table cloth on a leaf, Burghi with a honey pot and a spoon holds it out to Dabdoub; he sniffs, looks away politely; the pot sticks to Burghi's claw."""
    M_, D_ = _wood(2, 24)
    b = master()
    d = Dab()
    HP = K.empty("hpt", (0, 0, 0))
    V.lathe("hpt", [(0, 0), (.13, .0), (.17, .08), (.16, .20), (.12, .25), (.135, .28), (.11, .27), (0, .24)], O.WOOD(1), HP, n=60)
    hb(CREAM(), HP, (0, -.165, .12), (.07, .012, .045), bevel=.006)
    hm = K.pbr("o_hny", (.90, .48, .06), .08, coat=1., sss=.4)
    ball(hm, HP, (0, 0, .26), (.11, .11, .03))
    SG = K.tube("hny", [(0, 0, 0)] * 8, .020, hm, None, [1.4, 1, .7, .6, .6, .7, 1, 1.4])
    RO = K.empty("lft", (.42, 3.6, .30))
    n = 30
    a, f = np.meshgrid(np.linspace(-1, 1, 14), np.linspace(0, 1, n))
    K.mesh("bgl", np.stack([1.25 * (f - .42) * 1.5, .46 * a * np.sin(PI * np.clip(f, .02, .98)) ** .6, .10 * np.sin(PI * f) + .06 * a ** 2], -1).reshape(-1, 3), OK.grid(14, n), GREEN(1), RO).modifiers.new("s", "SOLIDIFY").thickness = .035
    K.tube("bgl", [(.9, 0, .06), (1.3, .1, .3), (1.6, .3, 1.2)], .05, GREEN(2), RO)
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        _sway(M_, D_, t)
        k = ease(seg(u, .08, .28))
        n_ = seg(u, .55, .66)
        d.put(t, (.70, 3.55, .40), -.75, walk=.15, look=(lerp(-.8, .7, n_), lerp(-.1, .35, n_)), wide=1.05, brow=lerp(.7, -.1, n_), s=.78, blink=lt - 1.1, nod=.12 * math.sin(7 * t) * (.3 < u < .55), turn=.45 * ease(n_))
        c = Vector((lerp(-.55, -.12, k), 2.95, 1.02 + .02 * math.sin(3 * t)))
        sk = .05 * math.sin(14 * t) * seg(u, .72, .78)
        HP.location, HP.rotation_euler = c + Vector((sk, 0, abs(sk))), (.15, .2 * k + 3 * sk, 0)
        e = c + Vector((0, 0, .27))
        q = seg(u, .74, .95)
        g = Vector((-.62, 3.0, 1.35))
        A.pts(SG, [e.lerp(g, i / 7) + Vector((0, 0, -.16 * math.sin(PI * i / 7))) if q > 0 else (0, 0, -9 - .01 * i) for i in range(8)])
        bu(T, t, lt, b, -.95, 3.3, .50, look=(.8, -.1), wide=lerp(1.05, 1.4, n_), brow=lerp(.7, 1.1, n_), tilt=.08 * math.sin(2 * t), arms=(1.6, 1.75 + .3 * k), blink=lt - .8)
        dolly(u, (.25, -.65, 1.45), (-.25, -.85, 1.25), (.05, 3.6, 1.05), (.0, 3.6, 1.0), 28, (.04, -.04))
        return {}
    return anim


def s_needles(S, T):
    """A cut through one green cell as large as a room: chloroplasts float like cushions; from outside two glass needles come in, click, the level sinks; behind the wall the round face with full cheeks."""
    P.air("moss46", 1.1)
    hb(K.pbr("o_gbk", (.10, .20, .035), .9), None, (0, 9, 2), (9, .05, 5), bevel=0)
    wl = K.pbr("o_cwl", (.30, .46, .085), .4, coat=.5, sss=.3, bump=.4, bscale=6)
    for x0, x1, z0, z1 in ((-2.25, .55, 2.35, 2.35), (-2.25, .55, .12, .12)):
        K.tube("cwl", [(x0, 4.0, z0), ((x0 + x1) / 2, 4.0, z0 + .06), (x1, 4.0, z1)], .10, wl, None)
    for x in (-2.25, .55):
        K.tube("cwl", [(x, 4.0, .12), (x + .05, 4.0, 1.2), (x, 4.0, 2.35)], .10, wl, None)
    hb(K.pbr("o_cbk", (.22, .36, .070), .8, emit=(.22, .36, .07), es=.18), None, (-.85, 4.5, 1.23), (1.40, .02, 1.12), bevel=0)
    jm = K.pbr("o_juc", (.34, .58, .10), .05, coat=1., alpha=.45)
    n = 40
    JU = K.mesh("juc", np.zeros((n * 2, 3)), OK.grid(n, 2), jm, None)
    r = random.Random(5)
    CH = [(ball(GREEN(i % 2), None, (0, 0, -9), (r.uniform(.13, .20), .09, r.uniform(.09, .12))), r.uniform(-2.0, .25), r.uniform(.05, .95), r.uniform(0, 6)) for i in range(17)]
    ND = [K.empty("ndl", (0, 0, 0)) for _ in range(2)]
    for E in ND:
        V.lathe("ndl", [(0, -.72), (.018, -.60), (.045, 0), (.05, .35)], K.pbr("o_ndl", (.86, .84, .66), .05, coat=1.), E, n=30).rotation_euler = (0, PI / 2, 0)
    d = Dab()
    z = C0.ziad()
    PO = [ball(jm, None, (0, 0, -9), .03) for _ in range(12)]
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .30, .44)) - .15 * max(0, math.sin(9 * t)) * (u > .5)
        lv = lerp(2.15, .75, ease(seg(u, .50, .95)))
        x = np.linspace(-2.18, .48, n)
        A.put(JU, np.concatenate([np.stack([x, 0 * x + 3.92, 0 * x + .18], -1), np.stack([x, 0 * x + 3.92, lv + .03 * np.sin(5 * x + 4 * t)], -1)]))
        for i, (o, xx, f, p) in enumerate(CH):
            o.location = (xx + .06 * math.sin(.8 * t + p), 4.12, .30 + f * (lv - .45) + .04 * math.sin(1.2 * t + p))
            o.rotation_euler = (0, .4 * math.sin(.7 * t + p), 0)
        for q, E in zip((-1, 1), ND):
            E.location = (lerp(1.05, .72, k), 3.86, 1.22 + .10 * q)
            E.rotation_euler = (0, .10 * q, 0)
        d.put(t, (1.62, 3.95, .72), -PI / 2 + .35, look=(-.6, .1), wide=lerp(1.1, .7, seg(u, .55, .7)), brow=.5, s=1.15, blink=lt - 1.0, jaw=.6 * (u > .44) * abs(math.sin(9 * t)), tilt=.03 * math.sin(9 * t) * (u > .5))
        for i, o in enumerate(PO):
            f = (1.5 * t + i / 12) % 1
            o.location = (lerp(.45, 1.05, f), 3.85, 1.22 + .10 * (1 if i % 2 else -1)) if u > .5 else (0, 0, -9)
        z.location = (-1.45, 3.0, -.05)
        zi(T, t, z, (.44, -.20, 1.16, .1, .6), (-.28, -.28, 1.0 + .03 * math.sin(3 * t), -.1, .5), 1, yaw=.45, brows=.9, blink=lt - .9)
        dolly(u, (-.75, -1.05, 1.35), (.35, -1.05, 1.30), (-.35, 4.0, 1.20), (.20, 4.0, 1.18), 29, (-.03, .03))
        return {}
    return anim


def s_juice(S, T):
    """Burghi wants some too: he bites a stalk, green spurts out of his ears, both of them blow bubbles; a paper umbrella; Dabdoub raises a paw: cheers."""
    M_, D_ = _wood(3, 24)
    b = master()
    d = Dab()
    K.tube("stk", [(-1.9, 3.2, .55), (-.9, 2.95, .92), (-.1, 3.0, 1.06), (.7, 3.2, .80), (1.6, 3.5, .35)], .095, GREEN(1), None, [1.2, 1, .95, 1, 1.2])
    jm = K.pbr("o_jui", (.30, .56, .070), .05, coat=1.)
    r = random.Random(6)
    SP = [(ball(jm, None, (0, 0, -9), r.uniform(.012, .035)), (-1, 1)[i % 2], r.random(), r.uniform(.5, 1.3), r.uniform(.5, 1.5)) for i in range(70)]
    BB = [(ball(GLASS(.22), None, (0, 0, -9), .1), r.random(), r.uniform(-.3, .3)) for _ in range(10)]
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        _sway(M_, D_, t)
        k = ease(seg(u, .12, .24))
        on = u > .30
        s = math.sin(16 * t) * on
        bu(T, t, lt, b, -.45 + .01 * s, 3.25, .15, look=(lerp(.2, .8, seg(u, .6, .7)), lerp(-.7, 0, k)), wide=lerp(1., 1.6, seg(u, .28, .34)), brow=1., tilt=.05 * s, nod=.15 * k, arms=(1.9, 1.9), blink=lt - 1.9)
        d.put(t, (.88, 3.45, .12), -.35, up=ease(seg(u, .50, .62)), wave=1., look=(-.7, .1), wide=1.15, blink=lt - 1.2, s=.82, brow=.8, jaw=.5 * abs(math.sin(5 * t)))
        for o, q, p, v, w in SP:
            f = (1.6 * t + p) % 1
            o.location = (-.45 + q * (.40 + .75 * v * f), 3.2, 1.45 + w * f - 2.1 * f * f) if on else (0, 0, -9)
        for o, p, x in BB:
            f = (.45 * t + p) % 1
            o.location, o.scale = ((-.40 + x + .1 * math.sin(4 * f + 9 * p), 2.95, 1.45 + 1.0 * f) if u > .55 else (0, 0, -9)), (.03 + .10 * f,) * 3
        dolly(u, (.35, -.55, 1.15), (-.15, -.75, 1.45), (-.05, 3.6, 1.15), (.15, 3.6, 1.20), 28, (-.04, .04))
        return {}
    return anim


def s_skin(S, T):
    """Dabdoub in front of a mirror of water, breathes in, buttons would fly; the skin splits at the back and he climbs out of himself like out of pyjamas, shining, a size larger; the old one stays standing with eight empty feet."""
    M_, D_ = _wood(4, 24)
    d = Dab()
    sk = K.pbr("o_skn", (.80, .66, .36), .35, alpha=.42, coat=.5, bump=.5, bscale=18)
    o_ = Dab(bow=False, m=sk)
    for e in o_.ey.E.children:
        e.hide_render = True
    z = C0.ziad()
    ST = [K.prim("cone", "twk", glow("o_twk", (1, .86, .46), 2.), None, loc=(0, 0, -9), radius1=.02, radius2=.001, depth=.16, vertices=6) for _ in range(12)]
    keylight(1.2, (0, 2.9, 1.1))

    def anim(t, lt, u):
        _sway(M_, D_, t)
        br = .06 * math.sin(PI * seg(u, .06, .30)) + .015 * math.sin(30 * t) * (.22 < u < .34)
        k = ease(seg(u, .34, .62))
        o_.put(0, (.10, 3.6, .05), .55, look=(0, 0), wide=1., s=.86 * (1 + br), tun=.0)
        o_.B.scale = (1, 1 - .05 * k, 1 - .10 * k + .02 * math.sin(3 * t) * (1 - k))
        c = Vector((.10, 3.6, .05)) + Vector((lerp(0, 1.02, k), lerp(0, -.35, k), .85 * math.sin(PI * k)))
        d.put(t, c, .55 - .9 * k, walk=1. * (0 < k < 1) + .2, look=(-.3, .1), wide=1.2, blink=lt - .8 if u < .3 else lt - 2.6, s=lerp(.80, .92, k), brow=.9, jaw=.5 * (u > .6))
        for i, o in enumerate(ST):
            a = 2 * PI * i / 12
            f = (1.2 * t + i / 12) % 1
            o.location = c + Vector((.75 * math.cos(a), -.35, .45 + .55 * math.sin(a))) if u > .62 else (0, 0, -9)
            o.scale, o.rotation_euler = (math.sin(PI * f) + .001,) * 3, (0, PI / 2 - a, 0)
        z.location = (-1.02, 3.4, 0)
        q = ease(seg(u, .36, .5))
        zi(T, t, z, (lerp(.28, .52, q), -.26, lerp(1.0, 1.18, q), .1, .7), (-.26, -.28, lerp(1.0, 1.15, q), -.1, .6), 1, yaw=.45, brows=lerp(.6, 1., q), blink=lt - 1.1)
        dolly(u, (-.35, -.35, 1.25), (.35, -.75, 1.10), (-.15, 3.6, .82), (.15, 3.6, .78), 28, (.04, -.03))
        return {}
    return anim


def s_balls(S, T):
    """Burghi lifts the hat to the empty skin: good day; no answer; knocks: hollow; looks in at the back: golden balls with knobs, they glow a little; one rolls out, he catches it on his claw."""
    M_, D_ = _wood(5, 24)
    b = master()
    sk = K.pbr("o_skn", (.80, .66, .36), .35, alpha=.40, coat=.5, bump=.5, bscale=18)
    o_ = Dab(bow=False, m=sk)
    for e in o_.ey.E.children:
        e.hide_render = True
    em = K.pbr("o_egg", (.86, .54, .14), .35, sss=.5, emit=(.9, .5, .12), es=.12)
    EG = []
    for i in range(9):
        E = K.empty("egg", (0, 0, 0))
        ball(em, E, (0, 0, 0), .098)
        for j in range(26):
            zz = 1 - 2 * (j + .5) / 26
            a = 2.4 * j
            q = math.sqrt(1 - zz * zz)
            ball(em, E, (.10 * q * math.cos(a), .10 * q * math.sin(a), .10 * zz), .017)
        EG.append(E)
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        _sway(M_, D_, t)
        kn = .02 * math.sin(40 * t) * (.24 < u < .34)
        o_.put(0, (.62 + kn, 3.6, .05), -1.15, look=(0, 0), wide=1., s=1.05)
        for i, E in enumerate(EG):
            x = Vector((.62, 3.62, .43)) + Vector((-.36 + .24 * (i % 4), .06 * (-1) ** i, -.06 + .15 * (i // 4)))
            if i == 8:
                k = seg(u, .60, .76)
                x = x.lerp(Vector((-.16, 2.86, 1.16 + .03 * math.sin(4 * t))), ease(k)) + Vector((0, 0, .5 * math.sin(PI * k)))
            E.location, E.rotation_euler = x, (.4 * math.sin(t + i), .3 * math.sin(1.2 * t + i), 0)
        q = ease(seg(u, .40, .54))
        bu(T, t, lt, b, lerp(-.75, -.60, q), 3.2, .55, look=(.8, lerp(0, -.5, q)), wide=lerp(1., 1.5, q), brow=lerp(.4, 1.1, q), tilt=.10 * q, nod=.10 * q, arms=(1.4, 1.9 + .2 * math.sin(20 * t) * (.24 < u < .34)), blink=lt - .8)
        dolly(u, (-.35, -.65, 1.45), (.15, -.45, 1.25), (.05, 3.6, .95), (.05, 3.6, .95), 27, (-.03, .05))
        return {}
    return anim


def s_cradle(S, T):
    """The old skin hung between two stalks like a hammock, the golden eggs in it; the mother (a flower hat) rocks it with one of her eight paws; Ziad hums and holds a lamp; one egg yawns."""
    M_, D_ = _wood(6, 22, k=.85)
    d = Dab(bow=True)
    FW = K.empty("flw", (.10, -.02, .24), d.H)
    for i in range(6):
        ball(MUST(), FW, (.07 * math.cos(i * PI / 3), 0, .07 * math.sin(i * PI / 3)), (.042, .02, .042))
    ball(S0.TOM(), FW, (0, -.015, 0), .035)
    HM = K.empty("hmk", (-.02, 3.7, 1.62))
    n, m = 40, 14
    x, a = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1.35, 1.35, m))
    rr = .30 * (1 - .75 * x ** 4)
    K.mesh("hmk", np.stack([.80 * x, rr * np.sin(a), -.72 + .30 * x ** 2 - rr * np.cos(a)], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("o_skn", (.80, .66, .36), .35, alpha=.55, coat=.5, bump=.5, bscale=18), HM).modifiers.new("s", "SOLIDIFY").thickness = .012
    for q in (-1, 1):
        K.tube("hmk", [(q * .80, 0, -.50), (q * 1.05, 0, -.20), (q * 1.3, .1, .3)], .018, LEATHER(), HM)
        K.tube("hst", [(q * 1.38, 3.9, -.1), (q * 1.33, 3.85, 1.2), (q * 1.20, 3.8, 2.5), (q * .8, 3.8, 3.6)], .07, GREEN(q + 1), None, [1.2, 1, .9, .6])
    em = K.pbr("o_egg", (.86, .54, .14), .35, sss=.5, emit=(.9, .5, .12), es=.12)
    for i in range(7):
        E = K.empty("egg", (-.45 + .15 * i, .04 * (-1) ** i, -.80 + .14 * (.45 * abs(i - 3)) ** 2 * .6), HM)
        ball(em, E, (0, 0, 0), .098)
        for j in range(26):
            zz = 1 - 2 * (j + .5) / 26
            q = math.sqrt(1 - zz * zz)
            ball(em, E, (.10 * q * math.cos(2.4 * j), .10 * q * math.sin(2.4 * j), .10 * zz), .017)
        if i == 3:
            ey = Eyes(E, (0, -.105, .035), .42)
            MO = ball(K.pbr("o_mth", (.10, .025, .012), .5), E, (0, -.108, -.035), .02)
    z = C0.ziad()
    LA = K.empty("lan", (0, 0, 0))
    ball(glow("o_lan", (1, .72, .30), 1.6), LA, (0, 0, 0), (.07, .07, .09))
    for zz in (-.10, .10):
        cyl(O.BRASS(), LA, (0, 0, zz), .085, .02)
    l = K.light("POINT", (0, 0, 0), 14, (1, .72, .36), .1)
    l.visible_glossy = False
    keylight(.85, (0, 2.9, 1.3))

    def anim(t, lt, u):
        _sway(M_, D_, t)
        s = math.sin(1.7 * t)
        HM.rotation_euler = (.16 * s, .03 * s, 0)
        ey.put(look=(0, 0), wide=.7, blink=0. if u < .6 else lt - 9, brow=.4)
        MO.scale = (.022, .010, .008 + .034 * math.sin(PI * seg(u, .66, .86)))
        d.put(t, (.86, 3.05, .02), -.95, up=.75, wave=.0, look=(-.6, .0), wide=.75, brow=.3, blink=lt - 1.2, s=.80, tilt=.06 * s)
        z.location = (-1.12, 3.25, 0)
        c = Vector(z.location) + Vector((.42, -.26, 1.12))
        LA.location = c + Vector((0, -.02, .02))
        l.location = c + Vector((.1, -.2, .1))
        zi(T, t, z, (.42, -.24, 1.24, .1, .3), (-.24, -.28, 1.0, -.1, .3), 1, yaw=.45, tilt=.05 * s, pitch=.06, brows=.4, blink=lt - .8)
        dolly(u, (.45, -.75, 1.35), (.0, -.35, 1.15), (.0, 3.7, 1.02), (.02, 3.7, .98), 28, (.03, -.03))
        return {}
    return anim


def s_socks(S, T):
    """Burghi pulls sock after sock out of his coat, striped, holed, sniffs, swoons; hangs one up between two stalks, looks at it, pats it: home; a beetle moves in at once and puts up a curtain."""
    M_, D_ = _wood(7, 24)
    b = master()

    def sock(m1, m2):
        E = K.empty("sck", (0, 0, 0))
        n, k = 24, 26
        a = np.linspace(0, 2 * PI, n)
        for g in range(2):
            P_ = []
            for j in range(k):
                f = j / (k - 1)
                if f < .6:
                    c, ax = np.array([0, 0, -.34 * f / .6]), 0.
                else:
                    th = (f - .6) / .4
                    c, ax = np.array([.22 * th, 0, -.34 - .05 * math.sin(PI / 2 * th)]), 1.25 * min(1, 2.4 * th)
                q = .075 * (1 if f < .95 else .6)
                P_.append(np.stack([c[0] + q * np.cos(a) * math.cos(ax), c[1] + q * np.sin(a) * .8, c[2] - q * np.cos(a) * math.sin(ax) * -1], -1))
            F = [fc for i, fc in enumerate(OK.grid(n, k)) if ((i // (n - 1)) // 4) % 2 == g]
            K.mesh("sck", np.concatenate(P_), F, (m1, m2)[g], E).modifiers.new("s", "SOLIDIFY").thickness = .012
        return E
    SK = [sock(*c) for c in ((S0.TOM(), CREAM()), (MUST(), PETR()), (PETR(), CREAM()), (LEATHER(), MUST()))]
    for q in (-1, 1):
        K.tube("hst", [(.80 + q * .62, 3.7, -.1), (.80 + q * .58, 3.7, 1.0), (.80 + q * .66, 3.7, 2.2), (.8 + q * .4, 3.7, 3.4)], .06, GREEN(q + 1), None, [1.2, 1, .9, .6])
    K.tube("lin", [(.22, 3.62, 1.52), (.80, 3.6, 1.46), (1.38, 3.62, 1.52)], .010, LEATHER(), None)
    BT = K.empty("btl", (0, 0, 0))
    ball(PETR(), BT, (0, 0, .05), (.075, .06, .055))
    ball(INK(), BT, (-.08, 0, .055), .038)
    be = Eyes(BT, (-.085, -.036, .07), .20)
    CR = K.mesh("cur", np.zeros((40, 3)), OK.grid(20, 2), S0.TOM(), None)
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        _sway(M_, D_, t)
        h = ease(seg(u, .46, .60))
        for i, E in enumerate(SK):
            f = seg(u, .04 + .10 * i, .26 + .10 * i)
            a = Vector((-.55, 3.0, .85))
            if i == 0:
                p = a.lerp(Vector((-.25, 2.8, 1.45)), ease(seg(u, .04, .16))).lerp(Vector((.80, 3.55, 1.46)), h)
                E.location, E.rotation_euler, E.scale = p + Vector((0, 0, .12 * math.sin(PI * h))), (0, .10 * math.sin(3 * t) * (1 - .6 * h), 0), (lerp(1, 1.9, h),) * 3
            else:
                p = a + Vector((-1.6 * f, .3 * f, 2.4 * f - 3.0 * f * f))
                E.location, E.rotation_euler = (p if 0 < f < 1 else (0, 0, -9)), (4 * f, 5 * f + i, 0)
        q = seg(u, .66, .84)
        BT.location, BT.rotation_euler = (lerp(1.75, 1.04, ease(q)), 3.36, lerp(.62, .72, q)), (0, 0, 0)
        BT.scale = (1.15,) * 3
        be.put(look=(-.5, 0), wide=1., brow=.5)
        c = ease(seg(u, .84, .94))
        x = np.linspace(0, .20 * c + .001, 20)
        A.put(CR, np.concatenate([np.stack([1.10 - x, 3.27 + .012 * np.sin(70 * x), 0 * x + zz], -1) for zz in (.72, .90)]))
        bu(T, t, lt, b, lerp(-.65, -.25, h), 3.2, lerp(.0, .5, h), look=(lerp(.1, .7, h), lerp(-.1, -.1, h)), wide=lerp(1.2, .95, h), brow=lerp(1., .4, h), tilt=.10 * math.sin(3 * t) * (1 - h) + .06, arms=(1.9 + .3 * math.sin(6 * t) * (1 - h), lerp(2.1, 1.75, h)), blink=lt - 1.)
        dolly(u, (-.45, -.55, 1.40), (.25, -.55, 1.25), (-.10, 3.6, 1.15), (.32, 3.6, 1.02), 28, (.04, -.04))
        return {}
    return anim
