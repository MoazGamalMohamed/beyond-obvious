"""FILM 18, scene 11: the force of the blow.

Lines: 0 B and how strong was it? I want a number, for this paper! | 1 Z the scholars differ; but it is stronger than the bomb of Hiroshima, more than a hundred times! | 2 B this number does not go into the paper! | 3 Z and if it had come over a big city... nothing would have stayed | 4 B and it fell over empty land; what luck! |
5 Z almost empty; there were people there; they told what they saw, and nobody listened to them | 6 B and what did they say? | 7 Z a woman said: the wind lifted our tent and threw my husband far away | 8 B these are the real witnesses! | 9 Z and their words were true from the beginning
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import taiga as A
    import club as Q
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import radio as D
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Quaternion, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "APS News 2018"), (3, 3, "Royal Museums Greenwich"), (5, 5, "arXiv 2024"), (7, 7, "arXiv 2024")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_fair)), dict(t0=w(1) - .3, f=live(s_scholars)), dict(t0=w(1) + .45 * (e(1) - w(1)), f=live(s_bell)), dict(t0=w(2) - .3, f=live(s_zeros)), dict(t0=w(3) - .3, f=live(s_city)), dict(t0=w(4) - .3, f=live(s_luck)),
            dict(t0=w(5) - .3, f=live(s_lights)), dict(t0=w(6) - .3, f=live(s_near)), dict(t0=w(7) - .3, f=live(s_tale)), dict(t0=w(7) + .5 * (e(7) - w(7)), f=live(s_flight)), dict(t0=w(8) - .3, f=live(s_witness)), dict(t0=w(9) - .3, f=live(s_true))]


BX, BY = 1.35, 3.0                                        # the tower of strength


def fair(k=1.):
    """A fair at dusk: tents, strings of lamps, a wheel; in the middle the tower of strength."""
    A.air("dusk", .75 * k)
    A.ground((120, 120), 40, .05, 4)
    for i, (x, y, r) in enumerate(((-4.6, 8, 1.7), (-1.4, 11, 2.0), (4.8, 8.5, 1.8), (8.6, 12, 2.2), (-8.6, 12, 2.1))):
        n = 16
        for j in range(n):
            a, b_ = 2 * PI * j / n, 2 * PI * (j + 1) / n
            m = (R.mat("tta", (.52, .11, .02), .8), R.mat("ttb", (.62, .48, .22), .8), R.mat("ttc", (.06, .24, .11), .8))[(j % 2) * (1 + i % 2)]
            K.mesh("tt", [(x + r * math.cos(a), y + r * math.sin(a), 1.7), (x + r * math.cos(b_), y + r * math.sin(b_), 1.7), (x, y, 3.3)], [(0, 1, 2)], m, None, smooth=False)
            K.mesh("tt", [(x + r * math.cos(a), y + r * math.sin(a), 0), (x + r * math.cos(b_), y + r * math.sin(b_), 0), (x + r * math.cos(b_), y + r * math.sin(b_), 1.7), (x + r * math.cos(a), y + r * math.sin(a), 1.7)], [(0, 1, 2, 3)], m, None, smooth=False)
        K.tube("tt", [(x, y, 3.2), (x, y, 3.8)], .03, A.BRASS(), None)
        K.mesh("tt", [(x, y, 3.8), (x + .5, y, 3.68), (x, y, 3.55)], [(0, 1, 2)], A.AMBER(1.), None, smooth=False)
    # strings of lamps
    LP = []
    for (a, b_) in (((-6, 5.4, 3.1), (1.35, 4.4, 3.6)), ((1.35, 4.4, 3.6), (7.5, 5.6, 3.0)), ((-7, 7.6, 4.0), (6.5, 8.4, 4.2))):
        a, b_ = Vector(a), Vector(b_)
        P = [a.lerp(b_, i / 16) - Vector((0, 0, .9 * math.sin(PI * i / 16))) for i in range(17)]
        K.tube("sl", P, .010, A.BLACK(), None)
        LP += P
    D_ = W.Dots(len(LP), (1, .62, .20), 3.2, "lmp")
    D_.set(np.array([tuple(p - Vector((0, 0, .07))) for p in LP]), np.full(len(LP), .052))


def striker(top=30.):
    """The tower of strength: a scale as high as a house, a red weight on a rail, a bell. Returns the weight and the pad."""
    K.prim("cube", "sk", R.mat("skb", (.60, .46, .20), .6), None, loc=(BX, BY, top / 2), scale=(.17, .05, top / 2), size=2)
    for s in (-1, 1):
        K.prim("cube", "sk", A.RUST(), None, loc=(BX + s * .20, BY, top / 2), scale=(.035, .08, top / 2), size=2, bevel=.008)
    for i in range(int(top / .30)):
        K.prim("cube", "sm", A.INK(), None, loc=(BX - (.05 if i % 5 else 0), BY - .053, .5 + .30 * i), scale=(.06 if i % 5 else .13, .004, .012), size=2)
    K.prim("cube", "sk", A.WOOD(), None, loc=(BX, BY - .25, .10), scale=(.55, .55, .10), size=2, bevel=.03)
    PD = K.prim("cylinder", "pd", A.LEATH(), None, loc=(BX, BY - .50, .25), radius=.20, depth=.10, vertices=50, bevel=.02)
    WT = K.prim("cube", "wt", A.REDB(), None, loc=(BX, BY - .10, .42), scale=(.12, .05, .08), size=2, bevel=.02)
    return WT, PD


def mallet():
    E = K.empty("ml", (0, 0, 0))
    K.tube("ml", [(0, 0, 0), (0, 0, .95)], .024, A.WOOD(), E)
    K.prim("cylinder", "ml", A.WOOD(), E, loc=(0, 0, .98), rot=(0, PI / 2, 0), radius=.13, depth=.36, vertices=50, bevel=.02)
    for s in (-1, 1):
        K.prim("torus", "ml", A.BRASS(), E, loc=(s * .14, 0, .98), rot=(0, PI / 2, 0), major_radius=.132, minor_radius=.012, major_segments=50)
    return E


def s_fair(S, T):
    """And how strong was it? I want a number, for this paper! A fair at dusk; Burghi before the tower of strength, his form in one claw, rolls up his sleeves, hits: the weight rises a hand's breadth and falls on his wheel."""
    fair()
    WT, PD = striker(9)
    b = A.burghi()
    ML = mallet()
    F = A.Form(.26, 40, 7)
    A.key(1.1, (.9, 2.1, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 4)
        a = ease(seg(u, .30, .46)) - 1.55 * ease(seg(u, .50, .545)) + .55 * ease(seg(u, .70, .82))
        g = max(0, u - .54)
        WT.location.z = .42 + (max(0, 5.2 * g - 17 * g * g) if g < .31 else 0)
        bu(T, t, lt, b, .52, 2.05, .75, z=.03 + .05 * max(0, a), look=(.3, .1 + .5 * (.54 < u < .8)), wide=.8 + .3 * (u > .75), brow=.7 - 1.2 * (u > .75), tilt=.06 * s, arms=(1.4, 1.9 + .8 * a), blink=lt - 1.4)
        bpy.context.view_layer.update()
        h, h0 = [bpy.data.objects[n].matrix_world.translation.copy() for n in ("b_hand.1", "b_hand.-1")]
        ML.location = h
        ML.rotation_euler = (lerp(1.45, -.35, min(1, max(0, .5 + .5 * a + .15))), 0, .75)
        PD.scale.z = 1 - .5 * (.54 < u < .58)
        F.set(lambda q: (h0 + Vector((-.02, -.04, .06 - .62 * q)) + Vector((.03 * math.sin(q * 6 + lt * 3), 0, 0)), Vector((.9, -.4, 0))), Vector((-.002, -.005, 0)))
        cam((lerp(-1.3, .9, ease(u)), lerp(-.9, -1.3, u), lerp(1.1, 1.6, u)), (lerp(.6, .85, u), 2.4, lerp(1.3, 1.42, u)), 21, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_scholars(S, T):
    """The scholars differ. Three scholars hang on one rope which holds the weight, one pulls up, one down, one measures; Ziad with a shrug in the middle."""
    fair(1.1)
    WT, PD = striker(9)
    z = A.ziad((.15, 1.45, 0), .15)
    MN = [A.Man((BX - 1.0, 2.55, .2), .5, coat=(.44, .38, .20), hat=None, beard=(.40, .36, .26), glasses=True, s=.92), A.Man((BX + 1.0, 2.6, .2), -.6, coat=(.08, .20, .12), hat=None, beard=(.12, .05, .02), s=.92), A.Man((BX - .02, 2.35, 1.6), 0, coat=(.44, .16, .03), hat=None, beard=None, s=.80)]
    RP = [K.tube("rp", [(0, 0, 0)] * 4, .016, A.CREAM(), None) for _ in range(3)]
    A.key(1.1, (.6, 1.9, 1.4))

    def anim(t, lt, u):
        s = math.sin(lt * 3.4)
        WT.location.z = 2.55 + .38 * s
        for i, P in enumerate(MN):
            sg = (1, -1, 0)[i]
            P.E.rotation_euler = (0, -.16 * sg * (1 + .4 * s * sg) * (i < 2), (.5, -.6, 0)[i])
            P.look(.5 * sg, .5, 1.2, .5 + .4 * math.sin(lt * 5 + i * 2))
            if i < 2:
                for q in (-1, 1):
                    P.arm(q, (q * .12 + .05, -.36, 1.25 + .06 * q))
            else:
                P.E.location.z = 1.0 + .38 * s
                P.sit(.35, lt * 6)
                P.arm(-1, (-.08, -.12, 1.92))
                P.arm(1, (.08, -.12, 1.86))
        bpy.context.view_layer.update()
        for i, c in enumerate(RP):
            a = MN[i].E.matrix_world @ Vector((.05 if i < 2 else 0, -.38 if i < 2 else -.12, 1.25 if i < 2 else 1.9))
            b_ = WT.location + Vector(((-.10, .10, 0)[i], -.05, 0))
            A.pts(c, [a, a.lerp(b_, .33), a.lerp(b_, .66), b_])
        zi(T, t, z, (.40, -.34, 1.18 + .04 * s, -1.1, .05), (-.40, -.34, 1.18 + .04 * s, -1.1, .05), 1., brows=.6, yaw=.25 * math.sin(lt * 1.3), pitch=.02, blink=lt - 1.8)
        cam((lerp(-1.4, 1.0, ease(u)), lerp(-1.5, -1.2, u), lerp(1.2, 1.7, u)), (.72, 2.0, lerp(1.42, 1.50, u)), 21, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_bell(S, T):
    """More than a hundred times! The stone with the hat falls on the pad; the weight shoots up; we go with it past the tents, the birds, the clouds, past a hundred marks, out into the evening stars: the bell rings up there, as large as a house."""
    A.air("dusk", 1.)
    top = 62.
    WT, PD = striker(top)
    m = K.pbr("cldp", (.80, .68, .46), 1., bump=.2, bscale=5, sss=.35, emit=(.75, .50, .24), es=.16)
    q = random.Random(4)
    for i in range(34):
        z_ = q.uniform(9, 46)
        x = BX + q.choice((-1, 1)) * q.uniform(1.6, 8)
        y_, w = BY + q.uniform(-1, 9), q.uniform(.6, 1.3)
        for k in range(9):
            r = w * q.uniform(.45, .8) * (1 - .055 * abs(k - 4) ** 1.3)
            K.prim("uv_sphere", "cld", m, None, loc=(x + w * .42 * (k - 4), y_ + q.uniform(-.3, .3) * w, z_ + q.uniform(-.05, .55) * w * (1 - abs(k - 4) / 5)), scale=(r, r, r * .85), segments=30, ring_count=18)
    BE = K.empty("be", (BX, BY - .1, top + .9))
    V.lathe("be", [(1.30, -.9), (1.22, -.85), (1.0, -.3), (.80, .35), (.45, .75), (0, .85)], A.BRASS(), BE, n=90)
    K.prim("uv_sphere", "be", A.BLACK(), BE, loc=(0, 0, -.95), radius=.22, segments=30, ring_count=18)
    RG = [K.prim("torus", "rg", K.pbr("swm", (1, .8, .5), .4, emit=(1, .70, .34), es=1.4), None, loc=BE.location, rot=(PI / 2, 0, 0), major_radius=1, minor_radius=.018, major_segments=100) for _ in range(4)]
    d = np.random.default_rng(3).random((700, 4))
    SR = W.Dots(700, (1, .86, .60), 1.4, "sr")
    SR.set(np.column_stack([BX - 50 + 100 * d[:, 0], np.full(700, 80.), 60 + 70 * d[:, 1]]), .05 + .14 * d[:, 2] ** 3)
    TR = W.Dots(300, (1, .46, .07), 1.6, "tl")
    A.Wood(90, 4, (-20, 24, 7, 34), h=(3, 5))
    A.ground((120, 120), 40, .05, 4)
    RK = A.Rock((BX, BY - .5, 0), .42, 3, hat=True)
    l = K.light("AREA", (0, 0, 0), 420, (1, .78, .44), 1.6)
    l.visible_glossy = False

    def anim(t, lt, u):
        f = seg(u, 0, .16)
        RK.E.location.z = lerp(5.5, .62, f * f)
        RK.act(lt, (0, -.6), .2, .3)
        PD.scale.z = 1 - .7 * (u > .16)
        k = seg(u, .16, .80)
        z_ = lerp(.42, top - .35, k ** 1.25)
        hit = u > .80
        WT.location.z = z_
        e = d[:300, 0]
        TR.set(np.column_stack([BX + .22 * (d[:300, 1] - .5), np.full(300, BY - .15), z_ - 3.4 * e * (k > 0)]), (.010 + .035 * d[:300, 2]) * (1 - e) * (0 < k < 1) + 1e-5)
        BE.rotation_euler = (0, .35 * math.sin((u - .8) * 60) * math.exp(-(u - .8) * 6) * hit, 0)
        for i, o in enumerate(RG):
            r = 9 * seg(u, .80 + .03 * i, .98 + .03 * i)
            o.scale = (1.2 + r, 1.2 + r, 1)
            o.hide_render = r <= 0
        cz = lerp(1.0, top - .6, ease(seg(u, .15, .86)))
        sh = .10 * math.sin(lt * 60) * math.exp(-max(0, u - .8) * 14) * hit
        c = (BX + lerp(-1.6, 1.4, u) + sh, BY - lerp(3.4, 6.0, ease(seg(u, .6, .95))), cz + .2 + sh)
        l.location = (c[0] - 1.5, c[1], c[2] + 1.6)
        l.rotation_euler = (Vector((BX, BY, cz + .5)) - l.location).to_track_quat("-Z", "Y").to_euler()
        cam(c, (BX, BY, cz + lerp(.5, 1.2, u)), 21, roll=lerp(-.12, .12, u))
        return {}
    return anim


def s_zeros(S, T):
    """This number does not go into the paper! He writes nought after nought in the box; they run over the edge like beads, over the table, along his arm, over his bowler; he tries to push them back."""
    fair(1.)
    b = A.burghi()
    K.prim("cube", "tb", A.WOOD(), None, loc=(0, .95, .66), scale=(.95, .36, .035), size=2, bevel=.012)
    for x in (-.8, .8):
        K.prim("cube", "tb", A.WOOD(), None, loc=(x, .95, .32), scale=(.04, .28, .32), size=2, bevel=.01)
    K.prim("cube", "pp", A.PAPER(), None, loc=(0, .88, .70), scale=(.42, .22, .003), size=2)
    A.frame([(-.36, .80, .706), (.10, .80, .706), (.10, .92, .706), (-.36, .92, .706), (-.36, .80, .706)], .004, A.INK(), None)
    ZR = [K.prim("torus", "zr", A.INK(), None, scale=(.75, 1, 1), major_radius=.040, minor_radius=.011, major_segments=36) for _ in range(46)]
    PN = K.tube("pn", [(0, 0, 0), (.03, .04, .12), (.10, .14, .34)], .013, A.REDB(), None, [.25, 1, .9])
    PTH = [Vector(p) for p in ((-.32, .86, .715), (.05, .86, .715), (.40, .86, .715), (.80, .84, .72), (.98, .86, .74), (.98, 1.05, .85), (.72, 1.18, .95), (.42, 1.20, 1.10), (.32, 1.18, 1.32), (.30, 1.10, 1.52), (.10, 1.02, 1.58), (-.16, 1.03, 1.57), (-.40, 1.10, 1.48), (-.58, 1.05, 1.15), (-.70, .92, .76), (-.90, .84, .715), (-1.15, .75, .40), (-1.30, .70, .06))]
    SL = [0.]
    for a, b_ in zip(PTH, PTH[1:]):
        SL.append(SL[-1] + (b_ - a).length)
    A.key(1.2, (0, 1.1, 1.1))

    def at(s):
        s = min(max(s, 0), SL[-1] - 1e-4)
        for i in range(len(PTH) - 1):
            if s <= SL[i + 1]:
                f = (s - SL[i]) / (SL[i + 1] - SL[i])
                return PTH[i].lerp(PTH[i + 1], f), PTH[i + 1] - PTH[i]
        return PTH[-1], PTH[-1] - PTH[-2]

    def anim(t, lt, u):
        L_ = (SL[-1] + .2) * ease(seg(u, .0, .92)) ** 1.2 + .10
        for i, o in enumerate(ZR):
            s = L_ - .105 * i
            if s < 0:
                o.location = (0, -50, 0)
                continue
            p, d = at(s)
            o.location = p + Vector((0, 0, .010 * math.sin(lt * 9 + i)))
            up = Vector((0, 0, 1)) if abs(d.normalized().z) < .5 else Vector((0, -1, 0))
            o.rotation_euler = (up if p.z < .8 else Vector((0, -.8, .4))).to_track_quat("Z", "Y").to_euler()
        s = math.sin(lt * 10)
        bu(T, t, lt, b, 0, 1.45, .05 * s, z=.08, look=(.8 * math.sin(lt * 2.6), -.4 + .9 * (u > .55)), wide=1.1, brow=-.6, nod=.10 * (u < .4), tilt=.08 * s, arms=(1.5 + .5 * s * (u > .4), 1.5 - .4 * s), blink=lt - 2.0)
        PN.location = (-.32 + .05 * math.sin(lt * 12), .84 + .02 * math.cos(lt * 12), .71)
        cam((lerp(.75, -.50, ease(u)), lerp(-.85, -.95, u), lerp(1.55, 1.40, u)), (.02, 1.1, lerp(1.0, 1.10, u)), 23, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_city(S, T):
    """And if it had come over a big city... nothing would have stayed. Ziad stands over a city of sugar on a table: towers, bridge, tiny lamps; he does not blow, he only puts his hand over it and takes it away; the lamps go out one after the other. Quiet."""
    K.world((.012, .018, .014), 1)
    H_.gradient((0, 120, -40), (460, 400), [(0, (.01, .02, .015)), (.2, (.03, .07, .05)), (.5, (.02, .05, .045)), (1, (.01, .03, .03))], 1.)
    K.prim("cylinder", "tb", R.mat("ctb", (.05, .11, .07), .5, coat=.4), None, loc=(0, 1.5, .70), radius=1.35, depth=.06, vertices=100, bevel=.02)
    q = random.Random(6)
    sg = R.mat("sgr", (.62, .54, .36), .7, bump=.7, bscale=60, sss=.3)
    WN = []
    for i in range(-7, 8):
        for j in range(-6, 7):
            x, y = .155 * i + q.uniform(-.02, .02), 1.5 + .155 * j + q.uniform(-.02, .02)
            r = math.hypot(x, y - 1.5)
            if r > 1.15 or abs(y - 1.42 - .15 * math.sin(x * 3)) < .07:
                continue
            h = .07 + .10 * q.random() + .42 * math.exp(-(r / .42) ** 2) * q.random()
            w = q.uniform(.035, .055)
            K.prim("cube", "cb", sg, None, loc=(x, y, .73 + h / 2), scale=(w, w, h / 2), size=2, bevel=.005)
            for k in range(int(h / .045)):
                if q.random() < .6:
                    WN.append((x + q.uniform(-.6, .6) * w, y - w - .002, .75 + .045 * k, r))
    WD = W.Dots(len(WN), (1, .62, .18), 3., "wd")
    WP = np.array([v[:3] for v in WN])
    wr = np.array([v[3] for v in WN])
    M.sheet("rv", 60, 3, lambda a, b_: (-1.25 + 2.5 * a, 1.38 + .08 * b_ + .15 * math.sin((-1.25 + 2.5 * a) * 3), .735), A.WATER(), None)
    z = A.ziad((.15, 2.95, 0), 0)
    l = K.light("POINT", (0, 1.4, 1.5), 12, (1, .66, .28), .3)
    K.light("AREA", (-2.2, 0, 3), 150, (1, .76, .44), 1.4, (0, 2.6, 1.3)).visible_glossy = False
    K.light("AREA", (2.4, 1.0, 2.4), 80, (.45, 1, .75), 1.4, (0, 2.6, 1.3)).visible_glossy = False

    def anim(t, lt, u):
        k = seg(u, .42, .86)
        off = np.clip((k * 1.45 - wr) * 9, 0, 1)
        WD.set(WP, .0085 * (1 - off) * (.85 + .15 * np.sin(lt * 5 + wr * 40)) + 1e-5)
        l.data.energy = 12 * (1 - .93 * ease(k))
        h = ease(seg(u, .12, .40))
        s = math.sin(lt * 1.5)
        zi(T, t, z, A.grip(z, (lerp(.6, .12, h), lerp(2.45, 1.95, h), lerp(1.05, 1.52, h) + .01 * s), -.1, .05), A.grip(z, (-.30, 2.45, .98), -1.0, .2), 1., brows=-.35, yaw=.05, pitch=.34, lean=.16, blink=lt - 2.4)
        cam((lerp(-.95, .45, ease(u)), lerp(-.55, -.25, u), lerp(1.05, 1.85, u)), (.04, 1.9, lerp(1.10, 1.14, u)), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_luck(S, T):
    """And it fell over empty land; what luck! Burghi turns a globe with one finger, closes his eyes, throws a small stone: sea, sea, desert, ice... it lands in the green; he blows on his finger."""
    A.air("dawn", .9)
    A.ground((120, 120), 40, .08, 79)
    A.Wood(140, 79, (-18, 18, 5, 34), h=(3, 5))
    G = K.empty("gb", (.52, 1.35, 1.12))
    G.rotation_euler = (0, .35, 0)
    GI = K.empty("gi", (0, 0, 0), G)
    R0 = .46
    cn = lambda c: K.fbm(c.x * 1.5 + 3.1, c.y * 1.5, c.z * 1.5 + 1.7, 4) + .35 * max(0, c.z) - .06
    K.prim("ico_sphere", "gb", R.mat("gsea", (.030, .17, .13), .3, coat=.8, bump=.15, bscale=6), GI, radius=R0, subdivisions=5)
    o = K.prim("ico_sphere", "gb", R.mat("glnd", (.22, .22, .045), .7, bump=.5, bscale=7), GI, radius=R0, subdivisions=6)
    for v in o.data.vertices:
        c = v.co.normalized()
        v.co = c * (R0 + max(-.014, min(.022, .13 * cn(c))))
    K.prim("torus", "gb", A.BRASS(), G, rot=(PI / 2, 0, 0), major_radius=R0 + .04, minor_radius=.014, major_segments=90)
    V.lathe("gs", [(.26, 0), (.24, .05), (.05, .10), (.04, .50), (.07, .58), (0, .58)], A.WOOD(), None, n=50).location = (.52, 1.35, .02)
    b = A.burghi()
    ST = A.Rock((0, 0, 0), .045, 3, face=False)
    d = np.random.default_rng(3).random((120, 4))
    TL = W.Dots(120, (1, .46, .07), 1.6, "tl")
    A.key(1.2, (.1, 1.2, 1.2))

    def anim(t, lt, u):
        GI.rotation_euler.z = 26 * (u - .5 * u * u) if u < .72 else 26 * (.72 - .5 * .72 ** 2)
        s = math.sin(lt * 4)
        th = seg(u, .44, .58)
        cl = .20 < u < .56
        bu(T, t, lt, b, -.52, 1.35, .45, z=.06, look=(.6, .0), wide=.05 if cl else .9, brow=-.2, tilt=.06 * s, arms=(1.3, 2.0 + .9 * math.sin(PI * seg(u, .36, .50)) - .3 * (u > .8)), blink=.05 if cl else 9)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        tg = Vector((.52, 1.35, 1.12)) + Vector((-.22, -.36, .22)).normalized() * (R0 + .02)
        p = h.lerp(tg, th) + Vector((0, -.1, .55)) * math.sin(PI * th)
        ST.E.location = p if u > .2 else h
        v = Vector((-.8, -.15, .2 - .8 * (1 - 2 * th))).normalized()
        f = d[:, 0]
        TL.set(np.column_stack([p[j] + v[j] * .35 * f + .05 * (d[:, j + 1] - .5) * (1 + f) for j in range(3)]), (.003 + .008 * d[:, 3]) * (1 - f) * (0 < th < 1) + 1e-5)
        cam((lerp(-.95, .65, ease(u)), lerp(-1.05, -.85, u), lerp(1.35, 1.6, u)), (lerp(-.05, .12, u), 1.3, 1.22), 23, roll=lerp(.07, -.06, u))
        return {}
    return anim


def camp(k=1., look="dawn"):
    """Three birch tents on a river bank, a fire, reindeer skins."""
    A.air(look, k)
    A.ground((160, 160), 45, .08, 81)
    A.Wood(230, 81, (-22, 22, 7, 40), h=(3, 5.4))
    M.sheet("rv", 60, 3, lambda a, b_: (-24 + 48 * a, 5.2 + 1.2 * b_ + .5 * math.sin(a * 9), .12), A.WATER(), None)
    bk = R.mat("bir", (.62, .50, .30), .85, bump=.7, bscale=7, col2=(.28, .17, .08), cscale=5)
    TN = []
    for i, (x, y, s) in enumerate(((-1.75, 3.3, 1.35), (1.9, 3.7, 1.5), (4.6, 4.3, 1.4))):
        E = K.empty("tn", (x, y, 0))
        E.scale = (s,) * 3
        V.lathe("tn", [(.86, 0), (.80, .10), (.10, 1.55), (.06, 1.60)], bk, E, n=16)
        for j in range(8):
            a = j * PI / 4
            K.tube("tn", [(.80 * math.cos(a), .80 * math.sin(a), .02), (0, 0, 1.55), (-.14 * math.cos(a), -.14 * math.sin(a), 1.86)], .018, A.BARK(), E)
        for r in (.45, .95):
            K.prim("torus", "tn", A.RUST(), E, loc=(0, 0, r), major_radius=.80 - .48 * r + .03, minor_radius=.022, major_segments=60)
        K.mesh("tn", [(-.24, -.80, .02), (.24, -.80, .02), (.02, -.44, .98)], [(0, 1, 2)], R.mat("dkk", (.03, .018, .01), 1.), E, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .02
        TN.append(E)
    return TN


def fire(x, y, n=2200, w=.36, hh=.8):
    for i in range(5):
        a = i * 1.26
        K.tube("fw", [(x + .3 * math.cos(a), y + .3 * math.sin(a), .05), (x, y, .28)], .05, A.BARK(), None)
    FI = W.Dots(n, (1, .22, .01), .5, "fi")
    l = K.light("POINT", (x, y - .3, .8), 80, (1, .50, .13), .15)
    q = np.random.default_rng(3).random((n, 4))

    def act(lt):
        f = (lt * 1.1 + q[:, 0]) % 1
        FI.set(np.column_stack([x + w * (q[:, 1] - .5) * (1 - f) + .04 * np.sin(lt * 9 + f * 8), y + w * (q[:, 2] - .5) * (1 - f), .15 + hh * f * (.5 + q[:, 3])]), .013 * (1 - f) ** 1.2 * (.4 + q[:, 3]) + 1e-5)
        l.data.energy = 80 * (1 + .2 * math.sin(lt * 12) * math.sin(lt * 7))
    return act


def woman(loc, rot=0., s=.98):
    P = A.Man(loc, rot, coat=(.44, .15, .03), skin=(.50, .27, .12), hat="scarf", beard=None, skirt=True, s=s)
    for r, m in ((.52, A.CREAM()), (.60, A.LEAF())):
        K.prim("torus", "wm", m, P.E, loc=(0, 0, r - .05), scale=(1, .82, 1), major_radius=.292, minor_radius=.013, major_segments=60)
    for i in range(9):
        a = -.9 + .225 * i
        K.prim("uv_sphere", "wm", A.BRASS() if i % 2 else R.mat("bdg2", (.06, .30, .14), .2, coat=1.), P.E, loc=(.155 * math.sin(a), -.150 * math.cos(a) - .03, 1.285 - .06 * math.cos(a)), radius=.019, segments=16, ring_count=10)
    return P


def s_lights(S, T):
    """Almost empty. There were people there. Night over the wood that looked empty; then one fire, a second, a tenth; at each fire tents and small people, who all look up and talk; nobody up there listens."""
    A.air("night", 1.5)
    A.ground((200, 200), 60, .3, 5)
    q = random.Random(8)
    FP = [(-2.2, 9), (3.4, 12), (-7, 15), (8.5, 17), (1.0, 20), (-11, 23), (13, 25), (-3, 28), (6, 32), (-15, 34), (17, 37)]
    A.Wood(620, 5, (-34, 34, 5, 60), h=(2.2, 3.8), avoid=lambda x, y: any(math.hypot(x - a, y - b) < 1.9 for a, b in FP))
    bk = R.mat("bir", (.62, .50, .30), .85, bump=.7, bscale=7, col2=(.28, .17, .08), cscale=5)
    LT, FD = [], []
    for i, (x, y) in enumerate(FP):
        for j in range(2 + (i % 2)):
            a = 1.0 + j * 1.1
            V.lathe("tn", [(.62, 0), (.08, 1.25), (0, 1.32)], bk, None, n=14).location = (x + 1.15 * math.cos(a), y + 1.0 * math.sin(a), 0)
        for j in range(3):
            a = 3.6 + j * .85
            P = (x + .75 * math.cos(a), y + .75 * math.sin(a))
            V.lathe("pp", [(.17, 0), (.13, .42), (.06, .50), (0, .52)], (A.RUST, A.MOSS, A.WOOD)[j](), None, n=20).location = (*P, 0)
            K.prim("uv_sphere", "pp", R.mat("pps", (.46, .24, .11), .6), None, loc=(*P, .60), radius=.105, segments=20, ring_count=14)
        LT.append(K.light("POINT", (x, y, .7), 0, (1, .50, .14), .2))
        FD.append(K.prim("uv_sphere", "ff", K.pbr("ffm", (1, .5, .1), .5, emit=(1, .40, .05), es=3.), None, loc=(x, y, .22), scale=(.14, .14, .30), segments=20, ring_count=14))

    def anim(t, lt, u):
        for i, (l, f) in enumerate(zip(LT, FD)):
            k = ease(seg(u, .04 + .055 * i, .10 + .055 * i))
            fl = 1 + .2 * math.sin(lt * 11 + i * 3)
            l.data.energy = 130 * k * fl
            f.scale = (.14 * k + 1e-4, .14 * k + 1e-4, .30 * k * fl + 1e-4)
        k = ease(u)
        cam((lerp(-3.5, 2.5, k), lerp(-1.5, -9, k), lerp(4.4, 11.5, k)), (lerp(-1, 0, k), lerp(11, 16, k), lerp(.4, -1, k)), 22, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_near(S, T):
    """And what did they say? In the camp in the morning Burghi sits down quite small and polite in the round, takes off his bowler, puts the form away and for the first time takes out an ear trumpet."""
    TN = camp()
    act = fire(.05, 2.25)
    W1 = woman((1.05, 2.25, -.2), -.85)
    W1.sit(.45)
    M1 = A.Man((-.05, 3.05, -.2), 0, coat=(.28, .15, .045), hat="ear", beard=None, skin=(.50, .27, .12))
    M1.sit(.45)
    K.tube("lg", [(.8, 2.75, .2), (1.6, 2.1, .2)], .17, A.BARK(), None)
    K.tube("lg", [(-.6, 3.25, .2), (.5, 3.3, .2)], .17, A.BARK(), None)
    b = A.burghi()
    HA = bpy.data.objects["bow"]
    HA.parent = None
    TP = K.empty("tp", (0, 0, 0))
    V.lathe("tp", [(.015, 0), (.02, .12), (.045, .24), (.13, .34), (.14, .35), (.12, .33), (.035, .23), (.0, .1)], A.BRASS(), TP, n=40)
    A.key(1.1, (0, 1.9, 1.1))

    def anim(t, lt, u):
        act(lt)
        s = math.sin(lt * 2.2)
        k = ease(seg(u, .10, .32))
        bu(T, t, lt, b, -.95, 1.85, .95, z=lerp(.10, -.12, k), look=(.6, .1), wide=.8, brow=-.4, nod=.10 * k, tilt=.06 * s - .10 * ease(seg(u, .5, .62)), arms=(1.3, lerp(1.3, 2.35, ease(seg(u, .42, .56)))), blink=lt - 1.2)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        up = H @ Vector((0, .02, .415))
        dn = Vector((-.62, 1.25, .04))
        HA.location = up.lerp(dn, k) + Vector((.15, -.1, .25)) * math.sin(PI * k)
        HA.rotation_euler = (0, 0, .95 * (1 - k))
        e = ease(seg(u, .45, .58))
        TP.location = H @ Vector((.29, -.04, .22)) if e > .02 else (0, -50, 0)
        TP.scale = (max(1e-3, e),) * 3
        d = (Vector((1.05, 2.1, 1.25)) - TP.location).normalized()
        TP.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        W1.look(-.6, .1, .1 if .7 < u < .74 else 1, .2)
        W1.H.rotation_euler = (0, .05 * s, -.2)
        for P in (W1, M1):
            P.arm(-1, (-.16, -.38, .92))
            P.arm(1, (.16, -.38, .94))
        M1.look(-.5, -.1, 1)
        cam((lerp(.9, -.45, ease(u)), lerp(-1.0, -.85, u), lerp(1.5, 1.25, u)), (lerp(-.10, .02, u), 2.2, lerp(1.02, 1.06, u)), 22, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_tale(S, T):
    """A woman said... Close: her face with the rust red scarf in the light of the fire; her hands draw the wind; the bead necklace trembles."""
    camp(.9)
    act = fire(-.55, 1.35, 1600, .3, .6)
    W1 = woman((.10, 2.0, -.2), .05, 1.05)
    W1.sit(.45)
    A.key(1.2, (.1, 1.8, 1.35))

    def anim(t, lt, u):
        act(lt)
        s, c = math.sin(lt * 2.4), math.cos(lt * 2.4)
        up = ease(seg(u, .35, .75))
        W1.arm(-1, (-.36 + .08 * s, -.40, 1.12 + .10 * c + .34 * up))
        W1.arm(1, (.36 + .08 * s, -.40, 1.16 - .10 * c + .36 * up))
        W1.look(.4 * s, .1 + .7 * up, .12 if .30 < u < .335 else 1.1, .35 + .35 * abs(math.sin(lt * 7)))
        W1.H.rotation_euler = (-.16 * up, .08 * s, .10 * s)
        cam((lerp(-.75, .45, ease(u)), lerp(.10, .30, u), lerp(1.25, 1.42, u)), (.08, 1.9, lerp(1.28, 1.36, u)), 26, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_flight(S, T):
    """...the wind lifted our tent and threw my husband far away. As she tells it, we see it as a picture of felt and cloth: the tent jumps like an umbrella, poles spread, the husband rolls through the air with a tea bowl, lands softly in a bush far behind; the bowl is still full."""
    TN = camp(1.)
    TN[0].location = (0, -60, 0)
    TN[1].location = (.10, 2.6, 0)
    E = TN[1]
    HU = A.Man((0, 0, 0), 0, coat=(.28, .15, .045), hat="ear", beard=None, skin=(.50, .27, .12))
    W1 = woman((-1.15, 2.15, 0), .9)
    BO = V.lathe("bo", [(0, .01), (.05, .01), (.09, .07), (.095, .07), (.055, 0), (0, 0)], A.WOOD(), None, n=40)
    BU_ = [M.chunk(None, .42, i, A.LEAF(), .8, 3) for i in range(5)]
    for i, o in enumerate(BU_):
        o.location = (2.3 + .38 * (i % 3), 4.3 + .25 * (i // 3), .25 + .16 * (i % 2))
    LV = W.Dots(900, (.55, .34, .08), .25, "lv")
    d = np.random.default_rng(3).random((900, 4))
    A.key(1.1, (0, 2.0, 1.4))

    def anim(t, lt, u):
        g = seg(u, .12, .62)
        k = ease(g)
        E.location = (.10 + 2.8 * k, 2.6 + 1.6 * k, 2.6 * math.sin(PI * min(1, g * .72)))
        E.rotation_euler = (.4 * k, .9 * k + .2 * math.sin(lt * 8) * (0 < g < 1), 2.5 * k)
        h = seg(u, .18, .72)
        x, y = lerp(.10, 2.55, h), lerp(2.55, 4.15, h)
        P = Vector((x, y, -.2 + 2.9 * h * (1 - h) * 1.5 + .35 * h))
        HU.E.location = P
        HU.E.rotation_euler = (0, 6.0 * h if h < 1 else 6.28 - .25, 0)
        HU.sit(.4, lt * 9 * (h < 1))
        HU.arm(1, (.34, -.36, 1.12))
        HU.arm(-1, (-.42, -.1, 1.35 if h < 1 else .95))
        HU.look(.2, .1, 1.3, .8 * (h < 1))
        bpy.context.view_layer.update()
        BO.location = HU.E.matrix_world @ Vector((.34, -.40, 1.16))
        W1.arm(1, (.40, -.40, 1.35))
        W1.arm(-1, (-.34, -.30, 1.30))
        W1.look(.4, .3, 1.3, .7)
        f = (lt * 1.1 + d[:, 0]) % 1
        LV.set(np.column_stack([-5 + 11 * f, .6 + 5 * d[:, 1], .2 + 2.8 * d[:, 2] + .3 * np.sin(f * 11 + 6 * d[:, 3])]), (.006 + .020 * d[:, 3]) * min(1, seg(u, .04, .16) * (1 - .8 * seg(u, .7, .9))) + 1e-5)
        cam((lerp(-1.6, .9, ease(u)), lerp(-1.9, -1.6, u), lerp(1.0, 1.6, u)), (lerp(-.2, 1.0, ease(u)), 2.6, lerp(1.3, 1.45, u)), 20, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_witness(S, T):
    """These are the real witnesses! Burghi takes the badge from his own chest and pins it to the woman; the husband in the bush gets the bowler; both do not know what to do with it, and laugh."""
    camp(1.)
    b = A.burghi()
    W1 = woman((.55, 2.0, 0), -.45)
    HU = A.Man((1.28, 2.45, 0), -.4, coat=(.28, .15, .045), hat=None, beard=None, skin=(.50, .27, .12))
    HA = bpy.data.objects["bow"]
    HA.parent = None
    HA.scale = (.80,) * 3
    BG = K.prim("cylinder", "bdg3", A.BRASS(), None, rot=(PI / 2, 0, 0), radius=.050, depth=.016, vertices=30, bevel=.005)
    for o in bpy.data.objects:
        if o.name.startswith("bdg") and o is not BG:
            o.hide_render = True
    A.key(1.2, (.3, 1.8, 1.25))

    def anim(t, lt, u):
        s = math.sin(lt * 6)
        k = ease(seg(u, .10, .34))
        j = ease(seg(u, .42, .66))
        bu(T, t, lt, b, lerp(-.75, -.30, k), 1.62, .75, z=.06 + .04 * abs(s), look=(.7, .1), wide=1., brow=-.3, tilt=.07 * s, arms=(1.4 + .3 * s, lerp(1.6, 2.2, k)), blink=lt - 1.9)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        c = W1.E.matrix_world @ Vector((-.10, -.235, 1.10))
        BG.location = h.lerp(c, ease(seg(u, .28, .38)))
        BG.rotation_euler = (PI / 2, 0, -.45)
        H = bpy.data.objects["b_head"].matrix_world
        a, e = H @ Vector((0, .02, .415)), HU.E.matrix_world @ Vector((0, .0, 1.68))
        HA.location = a.lerp(e, j) + Vector((0, 0, .75 * math.sin(PI * j)))
        HA.rotation_euler = (.1, 6.28 * j, 0)
        la = .5 + .5 * abs(math.sin(lt * 7))
        for P, m in ((W1, u > .40), (HU, u > .66)):
            P.look(-.5, .1, .55 if m else 1.1, la if m else .1)
            P.H.rotation_euler = (-.12 * m, .05 * s * m, 0)
            for q in (-1, 1):
                P.arm(q, (q * .26, -.30, .98 + (.12 * m)))
        cam((lerp(-1.1, .8, ease(u)), lerp(-.95, -1.15, u), lerp(1.15, 1.5, u)), (lerp(.10, .40, u), 1.9, 1.25), 22, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_true(S, T):
    """And their words were true from the beginning. Ziad lays the woman's cloth next to the picture of the butterfly: stitched figures: tent, wind, a star; line on line they lie on each other, the red thread runs through both."""
    K.world((.030, .034, .018), 1)
    K.prim("cube", "tb", A.WOOD(), None, loc=(0, 1.6, .62), scale=(1.8, .9, .05), size=2, bevel=.02)
    H_.gradient((0, 120, -40), (460, 400), [(0, (.05, .05, .03)), (.13, (.42, .14, .025)), (.2, (.24, .20, .09)), (.4, (.01, .05, .045)), (1, (.01, .05, .045))], 1.)
    PP = K.empty("pp", (-.02, 1.45, .69))
    K.prim("cube", "pp", A.PAPER(), PP, scale=(.70, .50, .003), size=2)
    e = []
    for i in range(91):
        a = 2 * PI * i / 90
        lo, hi = .02, 1.
        for _ in range(20):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if A.wing(m * math.sin(a), m * math.cos(a), .46) < 1 else (lo, m)
        e.append((lo * math.sin(a), lo * math.cos(a)))
    q = random.Random(3)
    for i in range(170):
        x, y = q.uniform(-.55, .55), q.uniform(-.42, .42)
        w = A.wing(x, y, .46)
        r = math.hypot(x, y)
        if w < .95 and r > .05:
            K.prim("cube", "ar", A.INK(), PP, loc=(x, y, .005), rot=(0, 0, math.atan2(y, x)), scale=(.026, .003, .001), size=2)
    CL = K.empty("cl", (0, 0, 0))
    cm = R.mat("clo2", (.40, .16, .035), 1., bump=1., bscale=70)
    M.sheet("cl", 50, 36, lambda a, b_: (-.70 + 1.4 * a, -.50 + 1.0 * b_, .010 * math.sin(a * 13) * math.sin(b_ * 9)), cm, CL)
    for x in np.linspace(-.68, .68, 40):
        for y in (-.51, .51):
            K.tube("cf", [(x, y, 0), (x, y * 1.07, -.002)], .006, A.CREAM(), CL)
    st = R.mat("stw", (.70, .56, .28), .9)
    for i in range(0, 90, 2):
        K.tube("cs", [(e[i][0], e[i][1], .016), (e[i + 1][0], e[i + 1][1], .016)], .007, st, CL)
    for x, y in ((-.20, .10), (.20, .10), (0, -.22)):
        K.mesh("cs", [(x - .06, y - .05, .016), (x + .06, y - .05, .016), (x, y + .07, .016)], [(0, 1, 2)], A.CREAM(), CL, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .008
    for i in range(8):
        a = i * PI / 4
        K.tube("cs", [(.02 * math.cos(a), .02 * math.sin(a), .018), (.075 * math.cos(a), .075 * math.sin(a), .018)], .006, A.AMBER(1.2), CL)
    TH = K.tube("th", [(0, 0, 0)] * 9, .008, K.pbr("thr", (.80, .06, .015), .5, emit=(1, .10, .02), es=.8), None)
    z = A.ziad((.0, 2.72, 0), 0)
    A.key(1.2, (0, 1.9, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .08, .50))
        CL.location = (lerp(1.25, -.02, k), 1.45, .70 + .30 * math.sin(PI * k) * (1 - k) + .012)
        CL.rotation_euler = (0, -.5 * math.sin(PI * k), lerp(-.5, 0, k))
        sl = ease(seg(u, .62, .95))
        g = Vector((CL.location.x + .50, 2.02, .76 + .25 * math.sin(PI * k) * (1 - k)))
        zi(T, t, z, A.grip(z, g, -.8, .7), A.grip(z, Vector((CL.location.x - .45 if k > .7 else -.45, 2.05, .78)), -.7, .3), 1., brows=.3, yaw=-.15 * (1 - k), pitch=.36, lean=.18, blink=lt - 2.6)
        A.pts(TH, [Vector((-.62 + .155 * i * sl, 1.45 + .12 * math.sin(i * 1.6), .735 + .05 * abs(math.sin(i * 1.57)))) for i in range(9)])
        cam((lerp(.85, -.15, ease(u)), lerp(.05, .75, ease(u)), lerp(1.65, 2.15, ease(u))), (.02, lerp(1.95, 1.62, u), lerp(1.0, .72, ease(u))), 25, roll=lerp(-.08, .07, u))
        return {}
    return anim
