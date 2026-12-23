"""FILM 17, scene 11: the restaurant without windows.

Lines: 0 B I am hungry; what do people eat here? | 1 Z old left overs, shut in with them since the beginning | 2 B food a million years old?! and I threw away yesterday's cheese! | 3 Z and more wonderful than the food is the breathing | 4 B how do they breathe without air? |
5 Z they use the iron that is in the rock! | 6 B they breathe... iron?! | 7 Z yes; and sulphur helps them with it | 8 B do not come near me! I am all iron! | (seventeen neighbours turn round and take a deep breath towards him) | 9 Z and so the iron dissolves out of the rock into the water |
10 B then this red is not blood... | 11 Z it is the trace of their breath!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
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
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Harvard 2009"), (5, 5, "Harvard 2009"), (7, 7, "Harvard 2009"), (9, 9, "Harvard 2009")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_cafe)), dict(t0=w(1) - .3, f=live(s_dish)), dict(t0=w(2) - .3, f=live(s_cheese)), dict(t0=w(3) - .3, f=live(s_breath)), dict(t0=w(4) - .3, f=live(s_hold)), dict(t0=w(5) - .3, f=live(s_straws)), dict(t0=w(6) - .3, f=live(s_stare)),
            dict(t0=w(7) - .3, f=live(s_waiter)), dict(t0=w(8) - .3, f=live(s_hungry)), dict(t0=w(9) - .3, f=live(s_melt)), dict(t0=w(10) - .3, f=live(s_notblood)), dict(t0=w(11) - .3, f=live(s_sigh))]


def cafe(k=1.):
    """A small restaurant dug into the rock: a round vault of red brown stone, brass lamps on chains, round tables with green cloths, a bar with jars. Returns tick(t)."""
    K.world((.085, .066, .034), 1)
    rk = R.mat("cfr", (.46, .20, .065), .85, bump=.9, bscale=3, col2=(.28, .12, .045), cscale=1.)
    n, m = 90, 40
    v = []
    for j in range(m):
        a = PI * j / (m - 1)
        for i in range(n):
            y = -4 + 9 * i / (n - 1)
            r = 3.1 * (1 + .07 * K.fbm(y * .7, a * 2, 3, 5))
            v.append((r * 1.15 * math.cos(a), y, r * .95 * math.sin(a) - .05))
    K.mesh("cv", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], rk, None)
    K.prim("cube", "cw", rk, None, loc=(0, 5.0, 1.5), scale=(4, .1, 2), size=2)
    K.terrain("cf", R.mat("cff", (.11, .075, .035), .7, bump=.7, bscale=5, col2=(.16, .12, .06), cscale=2), (8, 10), 40, lambda x, y: 0, None)
    K.prim("cube", "ba", M.WOOD(), None, loc=(0, 3.9, .55), scale=(2.2, .28, .55), size=2, bevel=.03)
    K.prim("cube", "ba", M.BRASS(), None, loc=(0, 3.9, 1.12), scale=(2.26, .34, .03), size=2, bevel=.01)
    for i in range(9):
        q = random.Random(i)
        x = -1.9 + .47 * i
        c = ((.55, .30, .03), (.42, .06, .012), (.05, .30, .12), (.60, .48, .20))[i % 4]
        V.lathe("ja", [(0, 0), (.11, 0), (.13, .06), (.13, .24), (.08, .30), (.08, .34), (0, .34)], K.pbr("ja%d" % (i % 4), c, .10, coat=1., emit=c, es=.25), None, n=30).location = (x, 4.72, 1.75)
        K.prim("uv_sphere", "ja", M.WOOD(), None, loc=(x, 4.72, 2.11), radius=.06, segments=18, ring_count=12)
    K.prim("cube", "ba", M.WOOD(), None, loc=(0, 4.75, 1.72), scale=(2.3, .22, .03), size=2, bevel=.01)
    LP = []
    for i, (x, y) in enumerate(((-1.25, 1.6), (1.3, 1.9), (.0, 3.1), (.1, .2))):
        e = K.empty("lp", (x, y, 2.75))
        K.tube("lp", [(0, 0, .2), (0, 0, -.52)], .008, M.BRASS(), e)
        V.lathe("lp", [(.03, -.50), (.07, -.54), (.24, -.68), (.25, -.70), (.05, -.57)], M.BRASS(), e, n=40)
        K.prim("uv_sphere", "lp", M.AMBER(6.), e, loc=(0, 0, -.66), radius=.055, segments=20, ring_count=12)
        l = K.light("SPOT", (0, 0, -.62), 190 * k, (1, .66, .28), .06, (0, 0, -4), e, 150, .9)
        LP.append((e, i))
    for x, y in ((-1.7, 2.6), (1.75, 2.9)):
        table(x, y)
    K.light("AREA", (0, 2.6, 1.4), 90 * k, (1, .64, .28), 2.5, (0, 3.4, 3)).visible_glossy = False
    K.light("AREA", (-2., -2.6, 2.3), 170 * k, (1, .74, .40), 1.2, (0, .8, .9)).visible_glossy = False
    K.light("AREA", (2.2, -2.2, 1.6), 90 * k, (.42, 1, .68), 1.2, (0, .8, .9)).visible_glossy = False

    def tick(t):
        for e, i in LP:
            e.rotation_euler.y = .05 * math.sin(t * 1.5 + i * 2)
    return tick


def table(x, y, r=.52, z=.66):
    """A round table with a green cloth that falls in folds."""
    E = K.empty("ta", (x, y, 0))
    n, m = 90, 12
    v = []
    for j in range(m):
        q = j / (m - 1)
        for i in range(n):
            a = 2 * PI * i / n
            if q < .4:
                rr, zz = r * q / .4, z
            else:
                f = (q - .4) / .6
                rr, zz = r + (.05 + .05 * math.sin(a * 11)) * f, z - .30 * f
            v.append((rr * math.cos(a), rr * math.sin(a), zz))
    K.mesh("tc", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], R.mat("tcl", (.045, .26, .12), .9, bump=.4, bscale=40), E)
    V.lathe("tl", [(.24, 0), (.22, .03), (.045, .08), (.04, z - .02)], M.BRASS(), E, n=40)
    return E


def s_cafe(S, T):
    """I am hungry. What do people eat here? The door bell; a small restaurant dug in the rock, brass lamps swing, neighbours in slippers at round tables; Burghi with a napkin round his neck, knife and fork in his claws, drums on the table."""
    tk = cafe()
    table(0, .75, .62)
    b = M.burghi(steth=False)
    HD = bpy.data.objects["b_body"]
    K.mesh("na", [(-.20, -.27, .16), (.20, -.27, .16), (.17, -.33, -.06), (0, -.35, -.17), (-.17, -.33, -.06)], [(0, 1, 2, 3, 4)], M.CREAM(), HD, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .012
    FK, KN = K.empty("fk", (0, 0, 0)), K.empty("kn", (0, 0, 0))
    st = M.STEEL()
    K.tube("fk", [(0, 0, -.10), (0, 0, .16)], .011, st, FK)
    for x in (-.032, 0, .032):
        K.tube("fk", [(x * .7, 0, .16), (x, 0, .20), (x, 0, .28)], .007, st, FK)
    K.tube("kn", [(0, 0, -.10), (0, 0, .10)], .013, st, KN)
    K.prim("cube", "kn", st, KN, loc=(.01, 0, .20), scale=(.022, .004, .11), size=2, bevel=.003)
    NB = [M.Neighbour(i, p, r, 1.15) for i, p, r in ((0, (-1.95, 1.95, .12), .9), (3, (-1.1, 2.2, .12), -.5), (2, (1.35, 2.3, .12), .6), (4, (2.15, 2.3, .12), -.8))]

    def anim(t, lt, u):
        tk(lt)
        d = [max(0, math.sin(lt * 9 + p)) for p in (0, PI)]
        bu(T, t, lt, b, 0, 1.45, 0, z=.12, look=(.6 * math.sin(lt * 1.9), 0), wide=.6, brow=.5, tilt=.05 * math.sin(lt * 9), arms=(1.35 + .22 * d[0], 1.35 + .22 * d[1]), blink=lt - 1.1)
        bpy.context.view_layer.update()
        FK.location = bpy.data.objects["b_hand.-1"].matrix_world.translation
        KN.location = bpy.data.objects["b_hand.1"].matrix_world.translation
        for n in NB:
            n.act(t, (-.5 * n.E.location.x / 2, 0), .6 * abs(math.sin(lt * 5 + n.i)), 0)
        cam((lerp(-1.5, .5, ease(u)), lerp(-2.6, -1.4, ease(u)), lerp(1.9, 1.35, u)), (0, 1.6, lerp(1.2, 1.02, u)), 23, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_dish(S, T):
    """Old left overs, shut in with them since the beginning. The waiter, a green rod with a bow tie, sets down a silver dome and lifts it: on the plate a brown jelly cube with a tiny shell, a fin and a leaf inside; dust; it wobbles."""
    tk = cafe()
    table(0, .55, .70)
    n = M.Neighbour(1, (-.62, .95, .20), .35, 1.6)
    for s in (-1, 1):
        K.mesh("bt", [(0, -.17, .02), (s * .10, -.19, .06), (s * .10, -.19, -.02)], [(0, 1, 2)], M.REDB(), n.B, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .03
    V.lathe("pl", [(0, .0), (.16, .0), (.27, .03), (.28, .035), (.16, .012), (0, .012)], M.CREAM(), None, n=70).location = (.12, .42, .665)
    DM = K.empty("dm", (.12, .42, .69))
    V.lathe("dm", [(.24, 0), (.245, .02), (.22, .12), (.14, .20), (0, .235)], M.STEEL(), DM, n=70)
    K.prim("uv_sphere", "dm", M.BRASS(), DM, loc=(0, 0, .26), radius=.030, segments=24, ring_count=14)
    JE = K.empty("je", (.12, .42, .68))
    K.prim("cube", "je", K.pbr("jel", (.40, .16, .025), .05, coat=1., alpha=.62, sss=.2), JE, loc=(0, 0, .085), scale=(.105, .105, .085), size=2, bevel=.025)
    sp = [(.03 * q * math.cos(q * 7) - .02, -.03, .09 + .03 * q * math.sin(q * 7)) for q in np.linspace(.1, 1, 22)]
    K.tube("je", sp, .010, M.CREAM(), JE, [.4, 1, 1.4])
    K.mesh("je", [(.045, .01, .05), (.085, .01, .12), (.03, .02, .14)], [(0, 1, 2)], M.DEEP(), JE, smooth=False)
    K.tube("je", [(-.07, .03, .04), (-.05, .03, .10), (-.06, .03, .15)], .006, R.mat("lef", (.10, .30, .04), .7), JE)
    AM = K.tube("am", [(0, 0, 0)] * 3, .022, bpy.data.materials["c_nb%d" % ((1 * 5 + 0) % 6)])
    DU = W.Dots(110, (.60, .50, .30), .1, "du")
    A = np.random.default_rng(3).random((110, 4))
    K.light("SPOT", (.6, -1.0, 2.3), 130, (1, .78, .42), .05, (.12, .42, .75), None, 26, .6)

    def anim(t, lt, u):
        tk(lt)
        k = ease(seg(u, .30, .48))
        n.act(t, (.6, -.5), .7 * abs(math.sin(lt * 6)))
        DM.location = (.12 - .20 * k, .42 + .1 * k, .69 + .42 * k)
        DM.rotation_euler = (0, -.5 * k, 0)
        a, h = n.E.matrix_world @ Vector((.13, -.04, .30)), DM.location + Vector((0, 0, .27))
        for p, v in zip(AM.data.splines[0].bezier_points, (a, (a + h) / 2 + Vector((0, -.03, .10)), h)):
            p.co = v
        w = math.sin(lt * 17) * math.exp(-max(0, u - .40) * 7) * (u > .40)
        JE.scale = (1 + .08 * w, 1 + .08 * w, 1 - .10 * w)
        f = np.clip((u - .34) * (1.2 + A[:, 0]), 0, 1)
        DU.set(np.column_stack([.12 + (A[:, 1] - .5) * (.2 + 1.2 * f), .42 + (A[:, 2] - .5) * (.2 + 1.0 * f), .72 + .5 * f * A[:, 3]]), .012 * (f > 0) * (1 - f) + 1e-5)
        cam((lerp(.95, -.10, ease(u)), lerp(-1.5, -.75, ease(u)), lerp(1.35, 1.12, u)), (lerp(-.12, .06, u), .5, lerp(.90, .82, u)), 27, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_cheese(S, T):
    """Food a million years old?! And I threw away yesterday's cheese! A thought in a ring of smoke: a piece of cheese with holes, a little suitcase and a sad face sits on a dust bin in the snow; Burghi beats his brow."""
    tk = cafe(.8)
    b = M.burghi(steth=False)
    TH = K.empty("th", (.62, 1.0, 1.42))
    sm = R.mat("smk", (.68, .66, .52), .9, bump=.3, bscale=6, sss=.3)
    for i in range(24):
        a = 2 * PI * i / 24
        K.prim("uv_sphere", "sm", sm, TH, loc=(.60 * math.cos(a), 0, .47 * math.sin(a)), radius=.10 + .03 * math.sin(i * 2.4), segments=24, ring_count=14)
    K.prim("cylinder", "sm", K.pbr("thb", (.03, .16, .12), .9, emit=(.04, .30, .20), es=.35), TH, loc=(0, .10, 0), rot=(PI / 2, 0, 0), scale=(1, .80, 1), radius=.62, depth=.02, vertices=60)
    for q_, r in (((-.62, 0, -.42), .06), ((-.72, 0, -.50), .035)):
        K.prim("uv_sphere", "sm", sm, TH, loc=q_, radius=r, segments=20, ring_count=12)
    V.lathe("dn", [(.13, -.42), (.16, -.12), (.18, -.115), (.18, -.09), (0, -.085)], M.STEEL(), TH, n=40).location.y = -.02
    CH = K.empty("ch", (0, -.04, -.08), TH)
    cm = R.mat("chs", (.78, .46, .05), .45, bump=.2, bscale=6, sss=.3)
    o = K.mesh("ch", [(-.19, -.09, 0), (.19, -.09, 0), (.19, .09, 0), (-.19, .09, 0), (-.19, -.09, .24), (-.19, .09, .24), (.19, -.09, .06), (.19, .09, .06)], [(0, 1, 6, 4), (1, 2, 7, 6), (2, 3, 5, 7), (3, 0, 4, 5), (4, 6, 7, 5), (3, 2, 1, 0)], cm, CH, smooth=False)
    o.modifiers.new("b", "BEVEL").width = .015
    for x, zz, r in ((-.10, .035, .030), (.11, .030, .022), (.02, .115, .018), (-.15, .19, .020)):
        K.prim("uv_sphere", "ch", R.mat("chh", (.42, .20, .015), .7), CH, loc=(x, -.092, zz), scale=(r, .006, r), segments=24, ring_count=12)
    for s in (-1, 1):
        K.prim("uv_sphere", "ch", M.CREAM(), CH, loc=(-.055 + s * .040, -.098, .115 + .0 * s), scale=(.032, .018, .036), segments=24, ring_count=14)
        K.prim("uv_sphere", "ch", M.BLACK(), CH, loc=(-.055 + s * .038, -.115, .105), radius=.013, segments=16, ring_count=10)
    K.tube("ch", [(-.085, -.10, .055), (-.055, -.10, .068), (-.025, -.10, .055)], .005, M.BLACK(), CH)
    K.prim("cube", "ch", M.REDB(), TH, loc=(.27, -.04, -.32), scale=(.075, .03, .055), size=2, bevel=.012)
    SN = W.Dots(60, (.82, .90, .72), .3, "sn")
    A = np.random.default_rng(3).random((60, 4))
    K.light("AREA", (.4, -.8, 2.0), 26, (1, .84, .52), .5, (.62, 1, 1.4)).visible_glossy = False

    def anim(t, lt, u):
        tk(lt)
        h = max(0, math.sin(lt * 6)) * (u > .35)
        g = ease(seg(u, .20, .36))
        bu(T, t, lt, b, -.55, .75, .25, look=(.5 * (u > .3), .4 * (u > .3)), wide=1. - .6 * (u > .35), brow=-1., nod=.12 * h, tilt=-.08, arms=(1.1, 1.6 + 1.0 * h), blink=(lt % .5) + .1 if u > .7 else lt - .8)
        for s in (-1,):
            bpy.data.objects["b_arm.%d" % s].rotation_euler.y = .55 * (u > .35)
        TH.scale = (g * (1 + .015 * math.sin(lt * 3)) + 1e-3,) * 3
        CH.rotation_euler = (0, .06 * math.sin(lt * 2.4), 0)
        f = (lt * .3 + A[:, 0]) % 1
        SN.set(np.column_stack([.62 + .9 * (A[:, 1] - .5), .90 + .08 * A[:, 2], 1.42 + .42 - .8 * f]), .007 * (g > .9) * (np.abs(A[:, 1] - .5) < .42))
        cam((lerp(-.9, .45, ease(u)), lerp(-2.0, -1.5, u), lerp(1.1, 1.35, u)), (.06, .8, 1.18), 26, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_breath(S, T):
    """And more wonderful than the food is the breathing. All guests at once, eyes shut: they swell up like balloons, the lamps lean towards them, the table cloths move; they breathe out, golden dust drifts away; a sleeping, breathing room."""
    tk = cafe()
    table(0, 1.1, .60)
    NB = [M.Neighbour(i, p, r, s) for i, p, r, s in ((0, (-.80, .75, .1), .6, 1.4), (3, (.82, .80, .1), -.6, 1.35), (5, (.05, 1.95, .15), 0, 1.4), (1, (-1.95, 2.0, .1), .6, 1.2), (2, (-1.25, 2.9, .1), .2, 1.2), (4, (1.35, 2.35, .1), -.2, 1.25), (6, (2.1, 2.5, .1), -.6, 1.2))]
    DU = W.Dots(260, (1, .50, .08), 1.2, "du")
    A = np.random.default_rng(3).random((260, 4))

    def anim(t, lt, u):
        tk(lt)
        ph = .5 - .5 * math.cos(lt * 2.0)
        for n in NB:
            n.act(t, (0, 0), 0, 0, .9 * ph)
            for e, p in n.L:
                e.scale.z = .10
            n.M.scale = (.020, .012, .010 + .03 * (1 - ph))
        f = (lt * .32 + A[:, 0]) % 1
        k = (A[:, 1] * len(NB)).astype(int)
        P = np.array([NB[i].E.location for i in k])
        P[:, 0] += .5 * (A[:, 2] - .5) * (1 + 2 * f)
        P[:, 1] -= .30 + .9 * f
        P[:, 2] += .45 + .9 * f + .1 * np.sin(f * 9 + A[:, 3] * 9)
        DU.set(P, .010 * np.sin(PI * f) * A[:, 3])
        cam((lerp(1.5, -.9, ease(u)), lerp(-2.0, -1.3, u), lerp(1.7, 1.05, u)), (0, 1.3, lerp(.75, .72, u)), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_hold(S, T):
    """How do they breathe without air? Burghi with a snorkel, a nose clip and water wings holds his breath, his body swells rounder and rounder, his ears whistle; pop."""
    tk = cafe()
    b = M.burghi(steth=False)
    HD = bpy.data.objects["b_head"]
    K.tube("sn", [(-.06, -.34, -.06), (-.30, -.34, -.08), (-.43, -.10, .05), (-.44, -.02, .75)], .030, M.REDB(), HD)
    K.prim("cylinder", "sn", M.YEL(), HD, loc=(-.44, -.02, .74), radius=.036, depth=.10, vertices=30)
    WG = [K.prim("torus", "wg", M.YEL(), bpy.data.objects["b_arm.%d" % s], loc=(s * .0, -.02, -.13), major_radius=.075, minor_radius=.050, major_segments=40) for s in (-1, 1)]
    BB = W.Dots(70, (.74, 1, .82), .3, "bb")
    A = np.random.default_rng(3).random((70, 4))
    n = M.Neighbour(4, (.95, 1.2, .1), -.5, 1.3)

    def anim(t, lt, u):
        tk(lt)
        g = ease(seg(u, .10, .72))
        p = seg(u, .74, .80)
        q = g * (1 - ease(p))
        s = math.sin(lt * (8 + 26 * g)) * .012 * g * (p <= 0)
        bu(T, t, lt, b, -.12 + s, .75, .12, z=.0, look=(.4 * math.sin(lt * 3), .2), wide=.3 + 1.0 * q, brow=-.9, tilt=.10 * math.sin(lt * 30) * (0 < p < 1), arms=(1.2 + .5 * q, 1.2 + .5 * q), blink=9)
        bpy.data.objects["b_body"].scale = (1 + .42 * q, 1 + .42 * q, 1 + .26 * q)
        n.act(t, (-.8, .4), .5, .05 * abs(math.sin(lt * 5)))
        f = np.clip((u - .74) * 4 * (.6 + .6 * A[:, 0]), 0, 1)
        an = 2 * PI * A[:, 1]
        BB.set(np.column_stack([-.45 + .5 * f * np.cos(an), .70 + .3 * f * np.sin(an), 1.95 + .9 * f * A[:, 2]]), .035 * A[:, 3] * (f > 0) * (1 - f) + 1e-5)
        cam((lerp(-1.0, .55, ease(u)), lerp(-1.9, -1.55, u), lerp(1.0, 1.3, u)), (.08, .8, 1.02), 25, roll=lerp(-.07, .07, u))
        return {}
    return anim


def rockwall(y=2.2):
    """A wall of red brown rock full of dark iron veins. Returns the wall function."""
    K.world((.07, .07, .038), 1)
    H_.gradient((0, 14, -2), (44, 20), [(0, (.02, .06, .035)), (.5, (.04, .16, .09)), (1, (.02, .06, .04))], .9)
    wl = lambda x, z: y + .45 * K.fbm(x * .7, z * .7, 3, 5) - .10 * abs(math.sin(x * 2.1 + z)) + .10 * z
    n, m = 150, 80
    v = [(x, wl(x, z), z) for z in np.linspace(-.4, 4.4, m) for x in np.linspace(-5.5, 5.5, n)]
    K.mesh("rw", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], R.mat("rwm", (.46, .19, .055), .85, bump=.8, bscale=5, col2=(.20, .08, .030), cscale=1.4), None)
    K.terrain("fl", R.mat("rfl", (.10, .07, .035), .8, bump=.7, bscale=6), (12, 10), 60, lambda a, b_: .05 * K.fbm(a, b_, 2, 4), None).location = (0, -1, -.02)
    K.light("AREA", (-2.6, -2.6, 3.0), 430, (1, .74, .38), 1.4, (0, 1.8, 1.)).visible_glossy = False
    K.light("AREA", (2.8, -2.2, 2.0), 210, (.42, 1, .68), 1.4, (0, 1.8, 1.)).visible_glossy = False
    return wl


def s_straws(S, T):
    """They use the iron that is in the rock! Five neighbours in front of a rock wall, each with a straw in the stone; golden grains run through the straws, they get rosy cheeks; where they suck the rock turns pale."""
    wl = rockwall()
    NB, ST = [], []
    gs = K.pbr("stg", (.86, 1, .80), .04, coat=1., alpha=.30)
    PA = []
    for i, x in enumerate((-1.75, -.90, 0, .88, 1.72)):
        n = M.Neighbour(i, (x, 1.18 - .1 * (i % 2), 0), PI + .55 * (1 if i % 2 else -1), 1.5)
        a = n.E.location + Vector((.10 * (1 if i % 2 else -1), .22, .42))
        zz = .75 + .22 * (i % 2)
        c = Vector((x, wl(x, zz) + .05, zz))
        pt = [a, a + Vector((0, .20, .16)), c.lerp(a, .3) + Vector((0, 0, .06)), c]
        K.tube("sw", pt, .032, gs, None)
        ST.append(pt)
        NB.append(n)
        o = K.prim("uv_sphere", "pa", R.mat("pal", (.52, .42, .26), .95, bump=.8, bscale=8), None, loc=(x, wl(x, zz) + .05, zz), radius=1, segments=40, ring_count=24)
        PA.append(o)
    GR = W.Dots(260, (1, .42, .03), 1.6, "gr")
    A = np.random.default_rng(3).random((260, 4))
    b = M.burghi()

    def anim(t, lt, u):
        for i, (n, o) in enumerate(zip(NB, PA)):
            p = .5 - .5 * math.cos(lt * 4 + i)
            n.act(t, (0, .3), 0, .02 * p, .28 * p + .35 * u)
            g = .10 + .28 * u + .02 * p
            o.scale = (g, .06 + .10 * u, g * .85)
        f = (lt * .7 + A[:, 0]) % 1
        k = (A[:, 1] * 5).astype(int)
        P = np.zeros((260, 3))
        for j in range(260):
            pt = ST[k[j]]
            q = (1 - f[j]) * 3
            i = min(2, int(q))
            P[j] = pt[i].lerp(pt[i + 1], q - i)
        P += .022 * (A[:, 1:4] - .5)
        GR.set(P, .010 + .010 * A[:, 3])
        bu(T, t, lt, b, lerp(-3.4, -2.55, ease(seg(u, .2, .5))), .75, 1.35, look=(.7, -.2), wide=1.1, brow=-.6, nod=.06, arms=(1.2, 1.2), blink=lt - 1.2)
        cam((lerp(2.0, -.7, ease(u)), lerp(-2.0, -1.8, u), lerp(1.0, 1.4, u)), (lerp(.5, -.35, ease(u)), 1.6, .72), 25, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_stare(S, T):
    """They breathe... iron?! Burghi looks at his own arm, knocks on it: ding; a small neighbour with a straw appears at his elbow and smells at it."""
    tk = cafe()
    b = M.burghi(steth=False)
    n = M.Neighbour(2, (.98, .55, .1), -1.15, 1.5)
    ST = K.tube("sw", [(0, 0, 0)] * 3, .020, K.pbr("stg", (.86, 1, .80), .04, coat=1., alpha=.45))
    RG = [K.prim("torus", "rg", K.pbr("rgm", (.8, .4, .04), .4, emit=(1, .36, .03), es=.9), None, major_radius=1, minor_radius=.02, major_segments=60, minor_segments=8) for _ in range(3)]

    def anim(t, lt, u):
        tk(lt)
        h = max(0, math.sin(lt * 7)) ** 2 * (u < .55)
        k = ease(seg(u, .45, .62))
        bu(T, t, lt, b, -.12, .60, 0, look=(lerp(.8, .9, k), lerp(-.6, -.3, k)), wide=.5 + .8 * k, brow=-.6, yaw=.45, nod=.08, arms=(1.35, 1.45 + .25 * h), blink=lt - .8)
        bpy.context.view_layer.update()
        e = bpy.data.objects["b_arm.1"].matrix_world @ Vector((.10, -.03, -.13))
        n.E.location = (lerp(1.6, .86, k), .50, .1)
        n.act(t, (-.8, .3), .4, .03 * abs(math.sin(lt * 6)), .12 * math.sin(lt * 9) * k)
        a = n.E.matrix_world @ Vector((.02, -.15, .42))
        for p, v in zip(ST.data.splines[0].bezier_points, (a, (a + e) / 2 + Vector((0, -.08, .10)), a.lerp(e, .25 + .70 * k))):
            p.co = v
        for i, o in enumerate(RG):
            f = (lt * 7 / (2 * PI) + i / 3) % 1
            o.location, o.rotation_euler = e, (PI / 2, 0, 0)
            o.scale = ((.05 + .22 * f) * (u < .55) + 1e-4,) * 3
        cam((lerp(-.8, .6, ease(u)), lerp(-1.75, -1.35, u), lerp(1.35, 1.10, u)), (.18, .5, .98), 27, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_waiter(S, T):
    """Yes. And sulphur helps them with it. Yellow little waiters with an S on their belly run in a chain between the rock and the table: each brings a tray with a golden grain, hands it on, and runs back empty; the machine turns like a merry-go-round."""
    wl = rockwall(3.0)
    table(-1.75, .7, .55)
    g = M.Neighbour(0, (-2.35, 1.1, .1), .5, 1.5)
    ym = R.mat("sul", (.72, .50, .02), .5, bump=.3, bscale=14, coat=.4)
    WT = []
    n = 9
    for i in range(n):
        E = K.empty("w", (0, 0, 0))
        K.prim("uv_sphere", "w", ym, E, loc=(0, 0, .26), scale=(.15, .13, .17), segments=36, ring_count=22)
        LG = []
        for s in (-1, 1):
            K.prim("uv_sphere", "w", M.CREAM(), E, loc=(s * .052, -.105, .33), scale=(.042, .026, .048), segments=22, ring_count=14)
            K.prim("uv_sphere", "w", M.BLACK(), E, loc=(s * .050, -.128, .33), radius=.017, segments=16, ring_count=10)
            LG.append((K.tube("w", [(s * .06, 0, .12), (s * .06, 0, .02)], .020, M.BLACK(), E), s))
            K.tube("w", [(s * .13, 0, .28), (s * .20, -.03, .38), (s * .12, -.05, .50)], .018, ym, E)
        cu = bpy.data.curves.new("ss", "FONT")
        cu.body, cu.size, cu.extrude, cu.align_x, cu.align_y = "S", .15, .006, "CENTER", "CENTER"
        o = bpy.data.objects.new("ss", cu)
        K.link(o, E)
        cu.materials.append(M.BLACK())
        o.location, o.rotation_euler = (0, -.134, .215), (PI / 2, 0, 0)
        V.lathe("tr", [(0, .515), (.17, .515), (.18, .53), (0, .525)], M.STEEL(), E, n=40)
        gr = M.chunk(E, .075, i, K.pbr("grn", (.62, .22, .015), .4, .4, emit=(1, .28, .01), es=.55), .8, 3)
        gr.location = (0, 0, .59)
        WT.append((E, gr, LG))
    M.Neighbour(5, (2.55, 2.2, 0), -.5, 1.2)

    def pt(q):
        a = 2 * PI * q
        return Vector((.15 - 1.55 * math.cos(a), 1.35 + .62 * math.sin(a), .0))

    def anim(t, lt, u):
        g.act(t, (.6, 0), .8 * abs(math.sin(lt * 4)), 0, .15 + .15 * math.sin(lt * 4))
        for i, (E, gr, LG) in enumerate(WT):
            q = (lt * .20 + i / n) % 1
            p, p2 = pt(q), pt(q + .01)
            E.location = p + Vector((0, 0, .05 * abs(math.sin(lt * 14 + i))))
            d = p2 - p
            E.rotation_euler = (.12, .08 * math.sin(lt * 14 + i), math.atan2(d.x, -d.y))
            full = q > .5
            gr.scale = ((1. if full else 0) + 1e-4,) * 3
            for c, s in LG:
                f = math.sin(lt * 14 + i + (s > 0) * PI)
                c.data.splines[0].bezier_points[-1].co = (s * .06, -.09 * f, .02 + .05 * max(0, -f))
        cam((lerp(1.5, -.9, ease(u)), lerp(-2.5, -2.0, u), lerp(2.0, 1.2, ease(u))), (lerp(.2, -.15, u), 1.2, .42), 24, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_hungry(S, T):
    """Do not come near me! I am all iron! / (seventeen neighbours turn round and take a deep breath towards him.) Burghi on a chair, a pan lid as a shield; all guests round him with straws; they breathe in: his cap, the spoons and his wheel are drawn towards them; he holds on to the lamp."""
    tk = cafe()
    b = M.burghi(cap=False, steth=False)
    CP = V.lathe("cp", [(.27, .0), (.28, .04), (.27, .13), (.31, .17), (.27, .28), (0, .31)], M.CREAM(), None, n=50)
    SH = K.empty("sh", (0, 0, 0))
    V.lathe("sh", [(0, 0), (.20, .01), (.30, .05), (.31, .04), (.20, -.01), (0, -.02)], M.STEEL(), SH, n=60)
    K.prim("uv_sphere", "sh", M.BLACK(), SH, loc=(0, 0, -.06), radius=.035, segments=20, ring_count=12)
    V.lathe("ch", [(.30, .42), (.31, .46), (0, .47)], M.WOOD(), None, n=40).location = (0, 1.7, 0)
    for i in range(4):
        a = PI / 4 + i * PI / 2
        K.tube("ch", [(.22 * math.cos(a), 1.7 + .22 * math.sin(a), .44), (.27 * math.cos(a), 1.7 + .27 * math.sin(a), 0)], .024, M.WOOD())
    NB = []
    for i in range(17):
        a = -2.15 + 4.3 * (i % 9) / 8 if i < 9 else -1.75 + 3.5 * (i - 9) / 7
        r = 1.35 if i < 9 else 1.85
        x, y = r * 1.1 * math.sin(a), 1.7 - r * .92 * math.cos(a)
        n = M.Neighbour(i, (x, y, .02), 0, 1.1)
        n.f = math.atan2(-(0 - x), (1.7 - y)) + PI                              # the way to him
        n.o = n.f + (PI if i % 2 else 2.2)
        K.tube("sw", [(.02, -.17, .34), (.05, -.30, .38), (.05, -.36, .48)], .016, M.YEL(), n.B)
        NB.append(n)
    IT = []
    for i in range(8):
        e = K.empty("sp", (0, 0, 0))
        K.tube("sp", [(0, 0, 0), (0, 0, .17)], .010, M.STEEL(), e)
        K.prim("uv_sphere", "sp", M.STEEL(), e, loc=(0, 0, .21), scale=(.035, .014, .05), segments=22, ring_count=12)
        IT.append((e, i))
    AI = W.Dots(260, (1, .50, .08), .8, "ai")
    A = np.random.default_rng(3).random((260, 4))
    te = T.we(8)

    def anim(t, lt, u):
        tk(lt)
        g = ease(seg(t, te + .15, te + .55))
        h = seg(t, te + .7, te + 2.1)
        s = math.sin(lt * 21)
        bu(T, t, lt, b, .03 * s * (h > 0), 1.7, .15 * math.sin(lt * 2.4) * (h <= 0), z=.47, look=(.8 * math.sin(lt * 2.6), -.5), wide=1.2, brow=-1., nod=.10, tilt=.05 * s, arms=(1.6, 1.35 + .1 * s), shake=.6 + .8 * (h > 0), blink=9)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        q = ease(seg(h, .25, .9))
        CP.location = (H @ Vector((0, 0, .20))).lerp(Vector((.95, .75, 1.15)), q)
        CP.rotation_euler = (1.0 * q, .9 * q, 0)
        SH.location, SH.rotation_euler = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((0, -.09, 0)), (PI / 2, 0, .1 * s)
        for i, n in enumerate(NB):
            n.E.rotation_euler.z = lerp(n.o, n.f, ease(seg(t, te + .10 + .012 * i, te + .45 + .012 * i)))
            n.act(t, (0, .7 * g), 1. * (0 < h < 1), 0, 1.0 * ease(h))
        for e, i in IT:
            f = ease(seg(h, .10 + .05 * i, .8 + .02 * i))
            a = -1.4 + 2.8 * i / 7
            e.location = Vector((.5 * math.sin(a), 1.75, .62)).lerp(Vector((1.35 * math.sin(a), 1.7 - 1.0 * math.cos(a), .85)), f) + Vector((0, 0, .5 * math.sin(PI * f)))
            e.rotation_euler = (4 * f, 3 * f, a)
            e.scale = (float(h > 0) + 1e-4,) * 3
        f = (lt * 1.2 + A[:, 0]) % 1
        an = -2.0 + 4.0 * A[:, 1]
        r = .25 + 1.15 * f
        AI.set(np.column_stack([r * 1.1 * np.sin(an), 1.7 - r * np.cos(an), 1.15 - .55 * f + .5 * (A[:, 2] - .5) * (1 - f)]), .010 * (h > 0) * np.sin(PI * f))
        cam((lerp(-1.3, .95, ease(u)), lerp(-2.2, -1.7, u), lerp(2.3, 1.7, u)), (0, 1.55, lerp(.90, .92, u)), 22, roll=lerp(.08, -.08, u))
        return {}
    return anim


def s_melt(S, T):
    """And so the iron dissolves out of the rock into the water. The rock wall stands in clear water; golden brown clouds come out of its veins, curl down and spread like tea in a glass; the clear green water turns amber from the wall to us."""
    wl = rockwall(2.6)
    K.prim("cube", "wt", K.pbr("cw", (.05, .28, .18), .03, coat=1., alpha=.35, bump=.12, bscale=2.5), None, loc=(0, 0, .55), scale=(5.5, 2.62, .012), size=2)
    n = 900
    CL = W.Dots(n, (.70, .17, .008), .55, "cl")
    A = np.random.default_rng(3).random((n, 5))
    N2 = 300
    GR = W.Dots(N2, (1, .45, .04), 1.6, "gr")
    B_ = np.random.default_rng(4).random((N2, 4))
    vm = K.pbr("fev", (.5, .13, .008), .4, .5, emit=(1, .24, .01), es=.45)
    q = random.Random(2)
    SR = []
    for i in range(9):
        x, zz = -3.2 + .8 * i + q.uniform(-.2, .2), 2.2
        p = []
        while zz > -.1:
            p.append((x, wl(x, zz) - .015, zz))
            x += q.uniform(-.18, .18)
            zz -= .22
        K.tube("ve", p, .030, vm, None, [.5, 1, 1.2, 1])
        SR += [a for a in p if a[2] < .5]
    SR = np.array(SR)
    TK = K.prim("cube", "am", K.pbr("amb", (.62, .20, .012), 1., alpha=.02), None, loc=(0, 0, .27), scale=(5.4, 2.55, .26), size=2)
    al = TK.active_material.node_tree.nodes["Principled BSDF"].inputs["Alpha"]
    NB = [M.Neighbour(i, (x, wl(x, .2) - .55, .38), .5 * (-1) ** i, 1.1) for i, x in ((0, -1.7), (3, -.4), (4, 1.0), (1, 2.1))]

    def anim(t, lt, u):
        for i, n_ in enumerate(NB):
            n_.act(t, (.3, .2), 0, 0, .25 + .25 * math.sin(lt * 3 + i))
        f = (lt * .16 + A[:, 0]) % 1
        S0 = SR[(A[:, 1] * len(SR)).astype(int)]
        r = .06 + .55 * f
        an = 2 * PI * A[:, 2] + f * 5
        P = S0 + np.column_stack([r * np.cos(an) * .6, -.1 - 2.6 * f * (.4 + .6 * A[:, 3]) + .3 * r * np.sin(an), -.10 * f + .10 * r * np.sin(an * 1.3)])
        P[:, 2] = np.clip(P[:, 2], .03, .52)
        CL.set(P, (.012 + .055 * f * (1 - f) * 2.2 * A[:, 4]) * (f < 2.2 * u + .12))
        g = (lt * .4 + B_[:, 0]) % 1
        S1 = SR[(B_[:, 1] * len(SR)).astype(int)]
        GR.set(S1 + np.column_stack([.25 * (B_[:, 2] - .5) * g, -.05 - .8 * g * B_[:, 3], -.08 * g]), .011 * (1 - g))
        al.default_value = .02 + .40 * ease(u)
        cam((lerp(-1.8, 1.2, ease(u)), lerp(-1.6, -2.2, u), lerp(.95, 1.5, u)), (lerp(-.5, .2, u), 1.9, lerp(.45, .50, u)), 24, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_notblood(S, T):
    """Then this red is not blood... Burghi alone at the foot of the red tongue, he lays his cap on his breast and looks up to the mouth; the plaster in his claw sinks."""
    M.air("eve", 1.1)
    G = M.Glacier()
    b = M.burghi(cap=False)
    CP = V.lathe("cp", [(.27, .0), (.28, .04), (.27, .13), (.31, .17), (.27, .28), (0, .31)], M.CREAM(), None, n=50)
    PL = M.plaster(.5)
    M.key(1.2, (-1.2, 7.6, 1.2))

    def anim(t, lt, u):
        G.flow(t)
        k = ease(seg(u, .25, .5))
        s = math.sin(lt * 1.6)
        bu(T, t, lt, b, -1.25, 7.3, lerp(.2, .75, ease(seg(u, .05, .35))), look=(.5, lerp(.2, .9, k)), wide=.7, brow=-.7, nod=-.14 * k, tilt=.06 * s, arms=(1.35, lerp(1.6, .95, k)), blink=lt - 1.4)
        bpy.context.view_layer.update()
        h, h2 = (bpy.data.objects["b_hand.%d" % q].matrix_world.translation for q in (1, -1))
        CP.location, CP.rotation_euler = h + Vector((.02, -.06, .02)), (.35, .3, .4)
        PL.location, PL.rotation_euler = h2 + Vector((-.22, -.02, -.22)), (0, .7 + .6 * k, .3)
        cam((lerp(-2.9, -1.0, ease(u)), lerp(4.6, 3.9, u), lerp(.55, .85, u)), (lerp(-1.1, -.35, ease(u)), 8.6, lerp(1.2, 2.1, ease(u))), 23, roll=lerp(-.07, .04, u))
        return {}
    return anim


def s_sigh(S, T):
    """It is the trace of their breath! The glacier in section: at the bottom the dark sea with the seventeen little lights of the village; they breathe out together: gold rises, gathers in the vein, climbs through the ice to the mouth, and turns red there in the air; the wave comes again and again."""
    K.world((.030, .045, .030), 1)
    H_.gradient((0, 24, 3), (80, 34), [(0, (.01, .035, .02)), (.40, (.03, .14, .08)), (.62, (.36, .30, .10)), (1, (.08, .20, .12))], .9)
    top = lambda x: 4.3 + .6 * math.sin(x * .4 + 1) + .3 * K.fbm(x * .5, 1, 2, 4) if x < 3.4 else max(.55, 4.3 + .6 * math.sin(3.4 * .4 + 1) - 2.6 * (x - 3.4) ** .8)
    n, m = 200, 70
    v = []
    for j in range(m):
        q = j / (m - 1)
        for i in range(n):
            x = -14 + 20 * i / (n - 1)
            v.append((x, 6 + .10 * K.fbm(x, q * 5, 2, 4), .35 + (top(x) - .35) * q))
    K.mesh("ice", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], K.pbr("ic2", (.05, .34, .22), .15, coat=.8, bump=.4, bscale=2, col2=(.16, .54, .36), cscale=.6, sss=.2), None)
    K.prim("cube", "sea", K.pbr("se2", (.008, .022, .016), .3), None, loc=(-4.6, 5.94, .15), scale=(7.2, .05, 1.05), size=2, bevel=.04)
    K.prim("cube", "bed", R.mat("bed", (.15, .07, .028), .9, bump=1., bscale=4), None, loc=(0, 5.9, -1.85), scale=(12, .3, 1.0), size=2)
    K.prim("cube", "lak", M.SNOW(), None, loc=(12.2, 6, -.2), scale=(9.7, 3, .75), size=2, bevel=.1)
    vl = lambda q: Vector((-2.0 + 6.05 * q, 5.82, .9 + 1.75 * q ** 1.2 + .28 * math.sin(q * 9)))
    pv = [vl(q) for q in np.linspace(0, 1, 40)]
    K.tube("vn", pv, .10, K.pbr("vn2", (.42, .12, .008), .2, coat=1., emit=(1, .24, .008), es=.35))
    rd = M.RED()
    RT = K.tube("rt", [pv[-1], pv[-1] + Vector((.22, 0, -.35)), pv[-1] + Vector((.55, 0, -1.2)), pv[-1] + Vector((1.05, -.05, -2.02))], .20, rd, None, [.6, 1, 1.4, 2.0])
    NB = []
    for i in range(17):
        a = M.Neighbour(i, (-6.9 + .52 * i, 5.72 - .1 * (i % 2), -.86 + .02 * (i % 3)), .1 * (-1) ** i, .82)
        K.prim("uv_sphere", "la", M.AMBER(4.), a.E, loc=(.26, -.1, .50), radius=.05, segments=18, ring_count=12)
        NB.append(a)
    for i in range(4):
        K.light("POINT", (-6.2 + 2.4 * i, 5.1, .1), 34, (1, .60, .24), .3).visible_glossy = False
    K.light("AREA", (-3, -1, 7), 700, (1, .80, .44), 3, (0, 6, 1.5)).visible_glossy = False
    K.light("AREA", (6, 0, 4), 420, (.46, 1, .68), 3, (0, 6, 1.5)).visible_glossy = False
    N3 = 900
    BR = W.Dots(N3, (1, .36, .02), 1.3, "br")
    RE = W.Dots(300, (.62, .035, .006), .2, "re")
    A = np.random.default_rng(3).random((N3, 5))

    def anim(t, lt, u):
        ph = .5 - .5 * math.cos(lt * 2.2)
        for i, a in enumerate(NB):
            a.act(t, (.2, .7), .9 * (1 - ph), 0, .8 * ph)
        f = (lt * .22 + A[:, 0]) % 1
        i = (A[:, 1] * 17).astype(int)
        P0 = np.array([NB[k].E.location for k in i]) + np.array([0, -.15, .45])
        g1, g2 = np.clip(f / .38, 0, 1), np.clip((f - .38) / .62, 0, 1)
        P = P0 + (np.array(pv[0]) - P0) * (g1 ** 1.3)[:, None]
        P[:, 2] += .45 * np.sin(PI * g1) * A[:, 2]
        k2 = np.minimum(38, (g2 * 39).astype(int))
        V2 = np.array([pv[a] for a in k2])
        P = np.where((f > .38)[:, None], V2 + .13 * (A[:, 2:5] - .5), P)
        P[:, 1] -= .12
        w = .55 + .45 * np.sin(f * 26 - lt * 2)
        BR.set(P, (.012 + .018 * A[:, 4]) * w)
        h = (lt * .6 + A[:300, 0]) % 1
        RE.set(np.column_stack([pv[-1].x + .2 + 1.0 * h ** 1.3 + .3 * (A[:300, 1] - .5), 5.6 + .2 * (A[:300, 2] - .5), pv[-1].z - 2.0 * h ** 1.5]), .03 * A[:300, 3])
        cam((lerp(-3.2, 1.2, ease(u)), lerp(.6, -2.0, ease(u)), lerp(.4, 1.7, ease(u))), (lerp(-3.4, .55, ease(u)), 6, lerp(-.15, 1.25, ease(u))), 22, roll=lerp(-.06, .04, u))
        return {}
    return anim
