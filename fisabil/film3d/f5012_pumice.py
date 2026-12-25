"""FILM 50, scene 12: a stone that floats.

Lines: 0 B no liar... and no whale... and no mirage! who is left? | 1 Z what is left is the accused that you are sitting on! | 2 B this is a stone, Ziad! ouch... it floats! | 3 Z pumice! born in a volcano under the sea! | 4 B and why does it not sink like me? | 5 Z the lava cools quickly... so the gas stays inside it! | 6 B a stone full of bubbles! like my juice! | 7 Z and when millions of stones gather... they make a carpet on the sea! | 8 B a carpet of stone?! I want to see it!"""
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
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    import atlas as M0
    import milky as Y0
    import roost as N0
    from atlas import CHRT, PAP, PUM, SND, WAT, Chair, Chart, Crab, Hull, Land, Raft, Sea, Whale, deed, isle, mapsky, owner, palm, pum, rose, seller, swell, town, ziad
    from milky import room, BRAS, IVOR, OLIV, STEEL
    from roost import COPP, BARK, STONE9
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi


def hnd(q, a, y=-.16):
    """Where a person's hand is when the arm is lifted by a (0 hangs down, PI / 2 straight out, PI up); q = +1 screen right, -1 left."""
    return (q * (.26 + .32 * math.sin(a)), y, .80 - .38 * math.cos(a))
SOURCES = [(3, 3, "Live Science"), (5, 5, "Live Science")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_board)), dict(t0=w(1) - .3, f=live(s_seat)), dict(t0=w(2) - .3, f=live(s_floats)), dict(t0=w(3) - .3, f=live(s_volcano)),
            dict(t0=w(4) - .3, f=live(s_sink)), dict(t0=w(5) - .3, f=live(s_inside)), dict(t0=w(6) - .3, f=live(s_juice)), dict(t0=w(7) - .3, f=live(s_gather)),
            dict(t0=w(8) - .3, f=live(s_ride))]


def LAV(k=1.):
    """Hot lava."""
    return glow("a_lav%d" % int(10 * k), (1, .22, .030), 1.2 * k)


def s_board(S, T):
    """A detective's board in the middle of the sea on a raft: three pictures with threads, a nib, a tail, golden mountains; Burghi, on a grey lump, throws a wet sponge at each: gone, gone, gone; the last frame is empty; he looks at us."""
    P.air("sea50", 1.25)
    SK = mapsky(23., 227)
    Se = Sea(.6, (1.3, 22), (-13, 13))
    BD = K.empty("brd", (.75, 6.4, 0))
    hb(O.WOOD(0), BD, (0, 0, 0), (1.9, .9, .06), bevel=.02)
    for q in (-1, 1):
        cyl(O.WOOD(1), BD, (q * 1.5, .1, 1.2), .045, 2.4)
    hb(K.pbr("a_crk", (.55, .36, .17), .95, bump=1.5, bscale=20), BD, (0, .05, 1.55), (1.55, .03, .82), bevel=.01)
    FM = []
    for i in range(4):
        E = K.empty("pic", (-1.12 + .75 * i, -.02, 1.60 + .10 * (-1) ** i), BD)
        hb(IVOR(), E, (0, 0, 0), (.31, .012, .40), bevel=.005)
        cyl(S0.TOM(), E, (0, -.03, .34), .035, .04, (PI / 2, 0, 0), n=20)
        F = K.empty("pif", (0, -.018, .02), E)
        if i == 0:
            K.mesh("nib", np.array([(0, 0, -.22), (.09, 0, .02), (.05, 0, .20), (-.05, 0, .20), (-.09, 0, .02)]), [(0, 1, 2, 3, 4)], INK(), F, smooth=False)
            hb(IVOR(), F, (0, -.004, -.08), (.006, .001, .10), bevel=0)
        elif i == 1:
            for q in (-1, 1):
                K.mesh("tai", np.array([(0, 0, -.02), (q * .20, 0, .14), (q * .17, 0, .20), (q * .03, 0, .09)]), [(0, 1, 2, 3)], PETR(), F, smooth=False)
            hb(PETR(), F, (0, 0, -.10), (.028, .002, .10), bevel=0)
        elif i == 2:
            for k in range(3):
                K.mesh("mou", np.array([(-.22 + .13 * k, -.001 * k, -.16), (.0 + .13 * k, -.001 * k, -.16), (-.11 + .13 * k, -.001 * k, (.06, .18, .02)[k])]), [(0, 1, 2)], (MUST(), COPP(1), MUST())[k], F, smooth=False)
        FM.append((E, F, i))
    for i in range(3):
        a_, b_ = FM[i][0].location, FM[i + 1][0].location
        K.tube("thr", [(a_.x, -.07, a_.z + .34), ((a_.x + b_.x) / 2, -.07, (a_.z + b_.z) / 2 + .24), (b_.x, -.07, b_.z + .34)], .009, S0.TOM(), BD)
    SP_ = [ball(MUST(), None, (0, 0, -9), (.13, .09, .10)) for _ in range(3)]
    WT = [[cyl(K.pbr("a_wet", (.30, .19, .085), .15, coat=1.), FM[i][0], (0, -.020, .02), .02, .003, (PI / 2, 0, 0), n=30)] for i in range(3)]
    ST = pum(None, (0, 0, 0), .52, 5, 16)
    b = owner()
    CH = Chair()
    keylight(1.2, (0, 2.6, 1.6))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        BD.location.z = .10 + .03 * math.sin(1.4 * t)
        BD.rotation_euler = (0, .02 * math.sin(1.2 * t), 0)
        h = float(Se.h(-1.35, 4.9, t))
        ST.location, ST.rotation_euler = (-1.35, 4.9, h + .10), (.04 * math.sin(1.7 * t), .06 * math.sin(1.4 * t), 0)
        th = 0
        for i, o in enumerate(SP_):
            t0 = .12 + .20 * i
            q = seg(u, t0, t0 + .07)
            th += math.sin(PI * seg(u, t0 - .06, t0 + .05))
            E, F, _ = FM[i]
            e = BD.matrix_basis @ Vector(E.location)
            s = Vector((-1.0, 4.6, h + 1.35))
            if q <= 0 or u > t0 + .20:
                o.location = (0, 0, -9)
            elif q < 1:
                o.location = s.lerp(e, q) + Vector((0, -.05, .5 * math.sin(PI * q)))
            else:
                o.location = e + Vector((0, -.10, -1.9 * seg(u, t0 + .08, t0 + .20) ** 2))
            o.rotation_euler = (9 * q, 5 * q, 0)
            F.scale = (1,) * 3 if q < 1 else (.001,) * 3
            WT[i][0].scale = (15 * ease(seg(u, t0 + .06, t0 + .10)) + .01,) * 2 + (1,)
        lk = seg(u, .74, .80)
        bu(T, t, lt, b, -1.35, 4.88, lerp(.55, .0, lk), z=h + .47, look=(lerp(.7, 0, lk), lerp(.3, .1, lk)), wide=1.1 + .2 * lk, brow=lerp(-.5, 1.1, lk), tilt=.05 * math.sin(3 * t), arms=(1.4 + 1.2 * th, 1.4 + .9 * lk), blink=lt - 1.6)
        CH.put((-2.0, 5.6, float(Se.h(-2, 5.6, t)) + .02), .3, 1.05, 0)
        dolly(u, (.85, .15, 1.15), (-.55, .45, 1.45), (-.05, 5.7, 1.22), (-.15, 5.6, 1.18), lerp(22, 25, u), (.05, -.05))
        return {}
    return anim


def s_seat(S, T):
    """Ziad's spot light finger points: the camera sinks from Burghi's face down his body, to his wheel, to what is under his wheel: a straw-coloured lump full of holes, with two sleepy eyes that now open and blink guiltily."""
    P.air("sea50", 1.25)
    SK = mapsky(23., 229)
    Se = Sea(.45, (1.1, 18), (-11, 11))
    ST = pum(None, (0, 0, 0), .62, 5, 14)
    EY = Eyes(ST, (0, -.98, .12), 1.55, .17)
    b = owner()
    z = ziad((0, 0, 0))
    B_ = Y0.Boat(False, False)
    keylight(1.2, (0, 2.4, 1.0))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        h = float(Se.h(.35, 4.7, t))
        ST.location, ST.rotation_euler = (.35, 4.75, h + .14), (.03 * math.sin(1.7 * t), .05 * math.sin(1.4 * t), 0)
        op = seg(u, .56, .66)
        EY.put((lerp(0, .8 * math.sin(2.4 * t), op), lerp(-.8, .5, op)), .25 + .9 * op, lt - 1.2 if op > .5 else .05, 1.1 * op)
        dn = ease(seg(u, .30, .60))
        bu(T, t, lt, b, .35, 4.80, -.15, z=h + .60, look=(-.5 * (1 - dn), lerp(.2, -.95, dn)), wide=1.1 + .25 * dn, brow=.8, tilt=-.12 * dn, nod=.12 * dn, arms=(1.5, 1.5), blink=lt - 1.)
        h2 = float(Se.h(-1.6, 5.2, t))
        B_.put(t, (-1.75, 5.35, h2 + .02), .06, 1, 0, .05)
        z.location = (-1.20, 5.25, h2 + .13)
        zi(T, t, z, (.55, -.36, lerp(1.30, .72, ease(seg(u, .2, .4))), .1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.60, pitch=.12, lean=.12, brows=.9, blink=lt - 1.4)
        cam((lerp(-.35, .55, u), lerp(1.15, 1.9, ease(u)), lerp(1.95, .75, ease(u))), (lerp(.0, .30, u), 4.8, lerp(1.70, .42, ease(seg(u, .15, .75)))), lerp(30, 27, u), roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_floats(S, T):
    """Burghi knocks on the stone with a claw: hollow; jumps off in fright, it hops up behind him like a cork, hits him from below: ouch; he pushes it under with both arms, it shoots out like a ball and lands on his hat."""
    P.air("sea50", 1.25)
    SK = mapsky(23., 233)
    Se = Sea(.45, (1.1, 20), (-12, 12))
    ST = pum(None, (0, 0, 0), .34, 7, 12)
    b = owner()
    B_ = Y0.Boat(False, False)
    CH = Chair()
    SP_ = [(ball(K.pbr("a_drp", (.50, .72, .56), .08, coat=1.), None, (0, 0, -9), .03), i) for i in range(40)]
    RI = [ring(IVOR(), None, (0, 0, -9), 1., .016) for _ in range(3)]
    keylight(1.2, (0, 2.6, 1.6))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        h = float(Se.h(0, 5, t))
        B_.put(t, (-.85, 5.35, h + .02), .06, 1, 0, .05)
        x0 = .80
        kn = seg(u, .02, .10) * (1 - seg(u, .22, .26))
        pu = ease(seg(u, .40, .52)) * (u < .58)
        sh = seg(u, .58, .84)
        sz = h + .10 + .06 * math.sin(3 * t) - .55 * pu
        p = Vector((x0, 4.7, sz))
        if sh > 0:
            tp = Vector((-.12, 4.72, h + 1.90))
            p = Vector((x0, 4.7, h - .4)).lerp(tp, sh) + Vector((0, 0, 1.75 * math.sin(PI * sh)))
        ST.location = p
        ST.rotation_euler = (3 * sh, 7 * sh, .2 * math.sin(2 * t))
        la = seg(u, .84, .90)
        bx = lerp(-.12, .12, pu)
        bu(T, t, lt, b, bx, 4.75, .55 * (1 - sh), z=h + .15 - .07 * math.sin(PI * la), look=(lerp(.8, .0, sh), lerp(-.6, .95, sh) - 1.0 * (la > .9)), wide=1.15 + .3 * sh, brow=1.0, tilt=.16 * pu + .05 * math.sin(4 * t), nod=.18 * pu, arms=(1.4 + .8 * sh, lerp(1.7 + .22 * math.sin(18 * t) * kn, 1.05, pu) + 1.1 * sh), blink=lt - 1.5 if not .84 < u < .88 else .05)
        CH.put((-1.35, 5.6, h + .70), PI / 2, .95, .85, (0, -PI / 2 - .15))
        e = seg(u, .58, .74)
        for o, i in SP_:
            r = random.Random(i)
            a, q = r.uniform(0, 2 * PI), r.uniform(.4, 1.)
            o.location = (x0 + .9 * q * e * math.cos(a), 4.7 + .5 * q * e * math.sin(a), h + 2.6 * q * e - 2.7 * e * e) if 0 < e < 1 else (0, 0, -9)
            o.scale = (.02 + .03 * r.random(),) * 3
        for i, o in enumerate(RI):
            q = (.8 * t + i / 3) % 1
            o.location = (x0, 4.7, h + .025)
            o.scale = (.35 + .9 * q, .35 + .9 * q, 1 - q)
        dolly(u, (.75, .55, 1.0), (-.45, .35, 1.55), (.20, 5.0, .95), (.05, 5.0, 1.30), lerp(27, 23, u), (-.05, .05))
        return {}
    return anim


def s_volcano(S, T):
    """The bottom of the sea, dark green: out of a paper mountain with a glowing mouth boils tomato lava; clouds roll up like cauliflower; and out of the cloud, one after another, straw-coloured babies climb up in the water on strings of bubbles, towards the light; Ziad in the brass bell watches."""
    P.air("deep50", 1.3)
    n, k = 90, 36
    a, q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, k))
    r_ = .42 + 2.9 * q ** 1.25
    z_ = 1.35 * (1 - q) ** 1.5 + .10 * np.sin(6 * a + 3 * q) * q + .05 * np.sin(13 * a - 5 * q)
    K.mesh("vol", np.stack([.55 + r_ * np.cos(a), 7.2 + .8 * r_ * np.sin(a), z_ - .3], -1).reshape(-1, 3), OK.grid(n, k), K.pbr("a_vol", (.075, .080, .045), .95, bump=1.6, bscale=6), None)
    hb(K.pbr("a_flr", (.045, .10, .070), .95, bump=1.2, bscale=4), None, (0, 12, -.40), (14, 11, .16), bevel=0)
    cyl(LAV(1.), None, (.55, 7.2, .88), .43, .10, n=60)
    for i in range(7):
        w = PI + PI * (i + .5) / 7
        p = []
        for j in range(12):
            e = j / 11
            rr = .42 + 1.7 * e
            p.append((.55 + rr * math.cos(w + .10 * math.sin(4 * e + i)), 7.2 + .8 * rr * math.sin(w + .10 * math.sin(4 * e + i)) - .03, 1.35 * (1 - (rr - .42) / 2.9) ** 1.7 - .22))
        K.tube("lvs", p, .045, LAV(.8), None, [1.4, 1.3, 1.2, 1.1, 1, 1, .9, .8, .7, .6, .4, .2])
    CL = [(ball(K.pbr("a_cld", (.34, .36, .24), .95, bump=.6, bscale=5), None, (0, 0, -9), .3), i / 26, random.Random(i)) for i in range(26)]
    CL = [(o, p, r.uniform(-1, 1), r.uniform(-1, 1)) for o, p, r in CL]
    BB = [(pum(None, (0, 0, -9), .11, i + 1, 6), i / 14, random.Random(i + 5).uniform(-1, 1)) for i in range(14)]
    BU = [(ball(K.pbr("a_bub", (.62, .80, .62), .08, coat=1., alpha=.35), None, (0, 0, -9), .05), random.Random(i).random(), random.Random(i + 20).uniform(-1.1, 1.1)) for i in range(50)]
    L_ = K.light("POINT", (.55, 6.6, 1.5), 150, (1, .36, .10), .3)
    BL = K.empty("bel", (-1.65, 5.2, .75))
    ball(K.pbr("a_bgl", (.80, .92, .74), .03, alpha=.06, coat=1.), BL, (0, 0, .62), .62)
    ring(BRAS(), BL, (0, 0, .30), .56, .045)
    ring(BRAS(), BL, (0, 0, 1.06), .43, .035)
    V.lathe("blb", [(.56, .30), (.60, .10), (.40, -.10), (0, -.14)], BRAS(), BL, n=50)
    K.tube("blr", [(0, 0, 1.2), (0, .05, 2.5), (.1, .1, 5)], .025, LEATHER(), BL)
    z = ziad((0, 0, 0))
    keylight(.9, (0, 2.6, 1.8))

    def anim(t, lt, u):
        for o, p, x, y in CL:
            e = (.16 * t + p) % 1
            s = .12 + .85 * e * (1.1 - .6 * e)
            o.location = (.55 + (.25 + .95 * e) * x, 7.2 + .5 * y, .95 + 2.3 * e)
            o.scale = (s, s * .9, s * .85) if e < .93 else (s * (1 - e) / .07,) * 3
        for o, p, x in BB:
            e = (.17 * t + p) % 1
            o.location = (.55 + .30 * x + 1.4 * x * e + .10 * math.sin(4 * t + 9 * p), 6.3 - .7 * e, 1.0 + 2.7 * e)
            o.rotation_euler = (2 * t * x, t, 0)
            o.scale = (.05 + .11 * min(1, 2 * e),) * 3
        for o, p, x in BU:
            e = (.30 * t + p) % 1
            o.location = (.55 + .5 * x + .9 * x * e + .05 * math.sin(9 * t + 20 * p), 6.0 - .5 * p, .9 + 2.9 * e)
            o.scale = (.012 + .030 * p * (.5 + e),) * 3
        L_.data.energy = 150 * (1 + .35 * math.sin(9 * t) * math.sin(5.3 * t))
        BL.location = (-1.65, 5.2, .70 + .07 * math.sin(1.2 * t))
        z.scale = (.74,) * 3
        z.location = (-1.65, 5.22, .72 + .07 * math.sin(1.2 * t))
        zi(T, t, z, (.30, -.26, .84 + .04 * math.sin(3 * t), .1, .3), (-.22, -.22, .72, -.1, .3), 1, yaw=.65, pitch=-.08, lean=.02, brows=1.0, blink=lt - 1.2)
        dolly(u, (-.95, .35, .95), (.35, .15, 1.85), (-.30, 6.0, 1.05), (.05, 6.0, 1.65), lerp(23, 21, u), (.05, -.05))
        return {}
    return anim


def s_sink(S, T):
    """Test in a glass tank: Burghi and the stone stand side by side on a plank over the water, both with a number of a swimming match; whistle; both jump: the stone bobs up and lies there like a lady in a bath; Burghi goes down to the bottom like an anvil; bubbles; his eyes through the glass, enlarged."""
    P.air("room50", 1.3)
    room(4, 8.2, 239)
    TK = K.empty("tnk", (.1, 5.9, 0))
    hb(O.WOOD(1), TK, (0, 0, .12), (1.75, .85, .12), bevel=.02)
    wt = K.pbr("a_tkw", (.12, .42, .32), .05, alpha=.16, coat=1.)
    hb(wt, TK, (0, 0, .98), (1.62, .72, .72), bevel=.01)
    for q in (-1, 1):
        for w in (-1, 1):
            hb(BRAS(), TK, (q * 1.66, w * .76, 1.10), (.04, .04, .90), bevel=.008)
    for w in (-1, 1):
        for zz in (.24, 1.98):
            hb(BRAS(), TK, (0, w * .76, zz), (1.70, .035, .035), bevel=.008)
    WV = K.tube("wvl", [(0, 0, .1 * k) for k in range(30)], .016, IVOR(), None)
    hb(O.WOOD(0), TK, (-.1, .10, 2.08), (1.0, .30, .03), bevel=.01)
    SA = ball(SND(), TK, (0, 0, .24), (1.5, .62, .10))
    ST = pum(None, (0, 0, 0), .24, 7, 12)
    EY = Eyes(ST, (0, -.96, .15), 1.9, .20)
    b = owner(hat=False)
    BB = [(ball(K.pbr("a_bub", (.62, .80, .62), .08, coat=1., alpha=.35), None, (0, 0, -9), .05), i / 16, random.Random(i).uniform(-1, 1)) for i in range(16)]
    z = ziad((-2.35, 5.2, 0))
    keylight(1.2, (0, 2.6, 1.7))
    assert SA

    def anim(t, lt, u):
        j = seg(u, .20, .32)
        A.pts(WV, [(.1 - 1.6 + 3.2 * k / 29, 5.18, 1.70 + .025 * math.sin(1.1 * k + 4 * t) * (1 + 2 * (j > .5) * math.exp(-6 * max(0, u - .32)))) for k in range(30)])
        sx = lerp(.45, .95, j)
        ST.location = (sx, 5.75, lerp(2.36, 1.72, j) + .5 * math.sin(PI * j) + (.05 * math.sin(3 * t) - .28 * math.exp(-9 * max(0, u - .32)) * math.cos(40 * (u - .32))) * (j >= 1))
        ST.rotation_euler = (0, .10 * math.sin(2 * t), 0)
        EY.put((-.3, -.7 * (j >= 1)), .8, lt - 1.1, .6)
        si = ease(seg(u, .31, .52))
        bz = lerp(lerp(2.12, 1.6, j) + .5 * math.sin(PI * j), .36, si)
        dn = seg(u, .50, .56)
        bu(T, t, lt, b, lerp(-.45, -.40, j), 5.65, .15 * math.sin(2 * t), z=bz, look=(lerp(.6, .5, dn), lerp(-.2, .85, dn)), wide=1.1 + .35 * dn, brow=lerp(.9, .3, dn), tilt=.10 * math.sin(2.3 * t), arms=(lerp(1.4, 2.6, math.sin(PI * si)) + .2 * math.sin(3 * t), lerp(1.4, 2.6, math.sin(PI * si)) - .2 * math.sin(3 * t)), blink=lt - 2.2)
        for o, p, x in BB:
            e = (.55 * t + p) % 1
            o.location = (-.40 + .20 * x + .04 * math.sin(9 * t + 9 * p), 5.35, min(1.66, bz + .9 + 1.0 * e)) if si > .1 else (0, 0, -9)
            o.scale = (.018 + .03 * abs(x),) * 3
        wh = seg(u, .12, .16) * (1 - seg(u, .22, .26))
        zi(T, t, z, (.46, -.30, 1.10 + .55 * wh, .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.65, pitch=.02, lean=.03, brows=.9, blink=lt - 1.3)
        dolly(u, (.85, .75, 2.05), (-.45, 1.25, 1.35), (-.15, 5.7, 1.45), (-.15, 5.7, 1.12), lerp(23, 25, u), (.05, -.04))
        return {}
    return anim


def s_inside(S, T):
    """A journey into the stone: a ball of tomato lava foams with golden bubbles that run for the exit; a blue-green cold wave runs round it from outside: the skin turns to straw colour and hard: shut! the bubbles bump against the wall from inside, look at each other, sit down."""
    P.air("deep50", 1.35)
    n, k = 120, 2
    a = np.linspace(0, 2 * PI, n)
    R0 = 1.42
    rr = R0 * (1 + .04 * np.sin(5 * a) + .03 * np.sin(9 * a + 1))
    C_ = (.35, 6.2, 1.38)
    BK = K.mesh("bod", np.zeros((n, 3)), [tuple(range(n - 1))], K.pbr("a_bdy", (.86, .16, .025), .6, emit=(1, .20, .025), es=.55), None, smooth=False)
    RM = K.tube("rim", [(0, 0, .1 * i) for i in range(n)], .13, PUM(0), None)
    RH = K.tube("rih", [(0, 0, .1 * i) for i in range(n)], .115, LAV(1.), None)
    BB = []
    r = random.Random(3)
    while len(BB) < 22:
        x, y = r.uniform(-1.1, 1.1), r.uniform(-1.05, 1.05)
        s = r.uniform(.11, .20)
        if math.hypot(x, y) + s > 1.22 or any(math.hypot(x - q[1], y - q[2]) < s + q[3] + .02 for q in BB):
            continue
        E = K.empty("bbl", (0, 0, 0))
        ball(K.pbr("a_gas", (.96, .74, .32), .12, coat=1., emit=(1, .72, .26), es=.35), E, (0, 0, 0), (s, .06, s))
        e = Eyes(E, (0, -.08, .02), .42 + 1.0 * s, .075)
        BB.append((E, x, y, s, e, r.random() * 6))
    WV = [K.tube("wav", [(0, 0, .1 * i) for i in range(60)], .035, (PETR(), CHRT(), IVOR())[j], None) for j in range(3)]
    z = ziad((-2.05, 5.0, 0))
    z.scale = (.8,) * 3
    keylight(1.0, (0, 2.6, 1.8))
    assert k

    def anim(t, lt, u):
        co = seg(u, .30, .52)
        w = 1 + .03 * np.sin(6 * a + 5 * t) * (1 - co)
        x, zz = C_[0] + rr * w * np.cos(a), C_[2] + rr * w * np.sin(a)
        A.put(BK, np.stack([x, 0 * a + C_[1], zz], -1))
        g = (a / (2 * PI)) < co
        A.pts(RM, [(q, C_[1] - .06, s_) if f else (x[0], C_[1] + .3, zz[0]) for q, s_, f in zip(x, zz, g)])
        A.pts(RH, [(q, C_[1] - .02, s_) for q, s_ in zip(x, zz)])
        b_ = BK.data.materials[0].node_tree.nodes["Principled BSDF"].inputs
        b_["Emission Strength"].default_value = lerp(.55, .06, seg(u, .40, .66))
        cc = seg(u, .44, .68)
        b_["Base Color"].default_value = (lerp(.86, .30, cc), lerp(.16, .19, cc), lerp(.025, .085, cc), 1)
        for E, bx, by, s, e, p in BB:
            q = (1 - seg(u, .52, .60))
            d = 1 + .14 * math.sin(3 * t + p) * q
            hop = .10 * abs(math.sin(7 * t + p)) * q
            bm = .06 * max(0, math.sin(9 * t + p)) * seg(u, .50, .56) * (1 - seg(u, .66, .74))
            f = 1 + bm
            E.location = (C_[0] + bx * d * f, C_[1] - .10, C_[2] + by * d * f + hop * .5)
            E.rotation_euler = (0, .15 * math.sin(3 * t + p) * q, 0)
            e.put((bx * .7 * q + .7 * math.sin(2 * t + p) * (1 - q), by * .7), .9, t + p, 1.0 - .9 * seg(u, .74, .82))
        for j, o in enumerate(WV):
            v = seg(u, .24 + .03 * j, .50 + .03 * j)
            R_ = lerp(3.2, 1.75 + .12 * j, ease(v))
            th = np.linspace(-.3, 2 * PI - .6, 60) + 1.2 * t
            A.pts(o, [(C_[0] + (R_ + .05 * math.sin(9 * q)) * math.cos(q), C_[1] - .05, C_[2] + (R_ + .05 * math.sin(9 * q)) * math.sin(q)) for q in th] if v > 0 and u < .72 else [(0, 0, -9 - .01 * i) for i in range(60)])
        zi(T, t, z, (.44, -.26, 1.10 + .05 * math.sin(3 * t), .1, .3), (-.26, -.22, .82, -.1, .3), 1, yaw=.60, pitch=-.03, lean=.02, brows=.8, blink=lt - 1.5)
        dolly(u, (-.75, .85, 1.75), (.55, 1.35, 1.35), (.0, 6.0, 1.36), (.15, 6.0, 1.36), lerp(24, 28, u), (-.05, .05))
        return {}
    return anim


def s_juice(S, T):
    """A tall glass of orange juice next to the stone; both fizz; Burghi puts a straw into the stone and sucks: it whistles through all the holes like an organ; he offers his glass to the stone; it takes a sip."""
    P.air("map50", 1.25)
    SK = mapsky(24., 241)
    hb(O.WOOD(0), None, (0, 5.2, .60), (1.9, .65, .04), bevel=.02)
    for q in (-1, 1):
        hb(O.WOOD(1), None, (q * 1.6, 5.2, .28), (.06, .5, .28), bevel=.01)
    ground((.36, .27, .13), (.25, .18, .08), amp=.015, seed=55)
    ST = pum(None, (.05, 5.0, .98), .42, 11, 20)
    EY = Eyes(ST, (0, -.98, .10), 1.45, .18)
    GL_ = K.empty("gls", (0, 0, 0))
    cyl(K.pbr("a_ora", (.92, .42, .05), .12, coat=1., emit=(1, .40, .04), es=.10), GL_, (0, 0, .24), .135, .44)
    cyl(K.pbr("a_gl2", (.85, .85, .62), .05, alpha=.10, coat=1.), GL_, (0, 0, .28), .150, .56)
    ring(IVOR(), GL_, (0, 0, .56), .150, .008)
    cyl(MUST(), GL_, (.14, 0, .56), .10, .016, (PI / 2, 0, 0), n=40)
    FZ = [(ball(IVOR(), GL_, (0, 0, 0), .01), i / 18, i) for i in range(18)]
    SW = K.tube("str", [(0, 0, .1 * k) for k in range(5)], .020, S0.TOM(), None)
    AR = [(ball(IVOR(), None, (0, 0, -9), .02), i / 20, i) for i in range(20)]
    b = owner()
    CH = Chair()
    keylight(1.2, (0, 2.6, 1.6))

    def anim(t, lt, u):
        SK(t)
        for o, p, i in FZ:
            e = (.9 * t + p) % 1
            o.location = (.115 * math.cos(2.4 * i), -.115 * abs(math.sin(2.4 * i)) - .02, .05 + .42 * e)
            o.scale = (.010 + .006 * (i % 3),) * 3
        su = seg(u, .22, .30) * (1 - seg(u, .54, .60))
        gi = ease(seg(u, .66, .80))
        bx = 1.05
        bu(T, t, lt, b, bx, 5.65, lerp(-.30, -.45, su), z=.24, look=(-.7, -.2), wide=1.1 + .3 * su, brow=.7 + .4 * su, tilt=-.16 * su + .05 * math.sin(3 * t), nod=.12 * su, arms=(1.5, lerp(1.5, 1.95, gi)), blink=lt - 1.2)
        GL_.location = (lerp(1.15, .62, gi), 4.88, .64 + .42 * math.sin(PI * .5 * gi))
        GL_.rotation_euler = (0, -.75 * gi, 0)
        st = [Vector((.92, 5.22, 1.48)), Vector((.66, 5.0, 1.52)), Vector((.30, 4.92, 1.22))]
        A.pts(SW, [tuple(st[0].lerp(st[1], 2 * k / 4) if k < 2 else st[1].lerp(st[2], (k - 2) / 2)) for k in range(5)] if .12 < u < .62 else [(0, 0, -9 - .1 * k) for k in range(5)])
        ST.scale = tuple(.42 * q for q in (1 - .08 * su * abs(math.sin(9 * t)) + .06 * gi, 1, 1 + .06 * su * abs(math.sin(9 * t))))
        EY.put((lerp(.6, .8, gi), .3), .8 + .5 * su, lt - 1.8 if gi < .9 else .05, 1.0)
        for o, p, i in AR:
            e = (1.6 * t + p) % 1
            w = PI * .15 + PI * .8 * ((i * 7) % 20) / 20
            o.location = (.05 + (.42 + .6 * e) * math.cos(w), 4.7, .98 + (.34 + .6 * e) * math.sin(w)) if su > .5 else (0, 0, -9)
            o.scale = (.012 + .03 * e,) * 3
        CH.put((-1.35, 5.9, .0), .3, 1.1, 0)
        dolly(u, (-.65, .95, 1.35), (.55, 1.25, 1.45), (.30, 5.0, 1.15), (.35, 5.0, 1.15), lerp(26, 30, u), (.05, -.05))
        return {}
    return anim


def s_gather(S, T):
    """From above: one stone, ten, a thousand: they come from all sides over the green sea, bump shoulders, close ranks; the outline of a gigantic island forms, with bays and capes; a small boat in the middle must turn round and round for lack of space."""
    P.air("map50", 1.2)
    Se = Sea(.4, (-1, 17), (-10, 10), (100, 70), K.pbr("a_wtc", (.045, .20, .165), .35, bump=.4, bscale=9, coat=.3))
    a, r = M0.coast(4, 200)
    ra = random.Random(9)
    L_ = []
    ms = [PUM(i) for i in range(3)]
    while len(L_) < 1150:
        x, y = ra.uniform(-1, 1), ra.uniform(-1, 1)
        w = math.atan2(y, x) % (2 * PI)
        if math.hypot(x, y) > .92 * float(np.interp(w, a, r)) / .46 or math.hypot(x, y) < .17:
            continue
        s = ra.uniform(.07, .17)
        o = K.prim("uv_sphere", "pmb", ms[len(L_) % 3], None, loc=(0, 0, -9), scale=(s, s * ra.uniform(.7, 1), s * .7), segments=14, ring_count=9, rot=(0, 0, ra.uniform(0, 6)))
        L_.append((o, 4.3 * x + .1, 6.6 + 3.3 * y, ra.random(), w))
    B_ = Y0.Boat(False, False, .55)
    b = owner()
    b.scale = (.55,) * 3
    keylight(1.2, (0, 2.8, 5.))

    def anim(t, lt, u):
        Se.put(t)
        k = seg(u, .02, .72)
        for o, x, y, p, w in L_:
            g = ease(seg(k, .75 * p * p ** .3, .75 * p * p ** .3 + .25))
            d = 7.5 * (1 - g)
            X, Y = x + d * math.cos(w), y + .8 * d * math.sin(w)
            o.location = (X, Y, float(Se.h(X, Y, t)) + .02 + .02 * math.sin(3 * t + 20 * p))
        h = float(Se.h(.1, 6.6, t))
        ro = 1.1 * t * (1 - .5 * u)
        B_.put(t, (.1, 6.6, h + .02), ro, 1, 0, .05)
        bu(T, t, lt, b, .1, 6.6, .8 * math.sin(1.6 * t), z=h + .10, look=(math.sin(3 * t), .2), wide=1.35, brow=1.2, tilt=.10 * math.sin(3 * t), arms=(2.2 + .3 * math.sin(7 * t), 2.2 - .3 * math.sin(7 * t)), blink=lt - 2.)
        dolly(ease(u), (.5, 3.1, 3.2), (-.3, .2, 9.4), (.1, 6.5, .6), (.1, 6.4, .2), lerp(25, 23, u), (.03, .20))
        return {}
    return anim


def s_ride(S, T):
    """Off they go: Burghi has tied the chair to the stone as a throne, a parasol as a sail, and rides over the waves on it like a sultan of cork; Ziad in the boat can hardly row after; the sun sets behind a long straw-coloured line on the horizon."""
    P.air("eve50", 1.4)
    SK = mapsky(24., 251, warm=True)
    Se = Sea(1.1, (1.2, 22), (-13, 13))
    hb(K.pbr("a_rfl", (.62, .46, .22), .95, bump=1., bscale=20), None, (3.0, 18.5, .22), (7, .8, .16), bevel=.05)
    ST = pum(None, (0, 0, 0), .80, 13, 18)
    CH = Chair()
    PS = K.empty("prs", (0, 0, 0))
    cyl(O.WOOD(1), PS, (0, 0, .7), .022, 1.7)
    for k in range(10):
        a0, a1 = 2 * PI * k / 10, 2 * PI * (k + 1) / 10
        K.mesh("prs", np.array([(0, 0, 1.58), (.52 * math.cos(a0), .52 * math.sin(a0), 1.42), (.52 * math.cos(a1), .52 * math.sin(a1), 1.42), (.86 * math.cos(a0), .86 * math.sin(a0), 1.14), (.86 * math.cos(a1), .86 * math.sin(a1), 1.14)]), [(0, 1, 2), (1, 3, 4, 2)], (S0.TOM(), MUST())[k % 2], PS, smooth=False)
    b = owner()
    B_ = Y0.Boat(False, False)
    z = ziad((0, 0, 0))
    FO = [(ball(K.pbr("a_fom", (.92, .84, .60), .7), None, (0, 0, -9), .05), random.Random(i).random(), i) for i in range(36)]
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        SK(t)
        Se.put(1.5 * t)
        x = lerp(-1.6, 1.15, ease(u) * .5 + u * .5)
        h, rx, ry = swell(Se, 1.5 * t, x, 5.4, .7)
        ST.location, ST.rotation_euler = (x, 5.4, h + .12), (rx, ry - .06, 0)
        top = h + .72
        CH.put((x - .05, 5.45, top - .06), .15, 1.25, 0, (rx, ry))
        bu(T, t, lt, b, x - .05, 5.35, .50 - .3 * u, z=top + .20, look=(.8, .3), wide=1.25, brow=1.0, tilt=-.08 + .06 * math.sin(3 * t), arms=(2.5 + .15 * math.sin(6 * t), 1.5), blink=lt - 1.7)
        PS.location, PS.rotation_euler = (x - .62, 5.6, top - .1), (0, .24 + .08 * math.sin(2.4 * t), .3 * t)
        bx = x - 2.6
        h2 = float(Se.h(bx, 6.4, 1.5 * t))
        B_.put(t, (bx, 6.4, h2 + .02), .06, 1, 0, .07)
        ro = math.sin(6 * t)
        z.location = (bx - .05, 6.35, h2 + .13)
        zi(T, t, z, (.44 + .10 * ro, -.34, 1.0 + .08 * math.cos(6 * t), .1, .1), (.05 + .10 * ro, -.38, 1.02 + .08 * math.cos(6 * t), .1, .1), 1, yaw=.6, pitch=.0, lean=.10 + .06 * ro, brows=1.0, blink=lt - 1.3)
        for o, p, i in FO:
            e = (1.2 * t + p) % 1
            o.location = (x + .75 - 1.9 * e, 5.0 - .4 * e * random.Random(i).random(), h + .08 + .45 * math.sin(PI * e) * (.3 + p))
            o.scale = (.03 + .06 * e * (1 - e) * 4 * p,) * 3
        dolly(u, (.85, .15, .95), (-.35, -.05, 1.45), (-.35, 5.9, 1.22), (.25, 6.0, 1.22), lerp(22, 20, u), (-.06, .06))
        return {}
    return anim
