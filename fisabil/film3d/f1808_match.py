"""FILM 18, scene 8: a wood of matches.

Lines: 0 Z to know how it struck we build a small wood, of match sticks! | 1 B you mean... the evidence you forbade me to touch? | 2 Z that is what scientists really did; standing sticks, and a small charge that comes down on a wire | 3 B shall I light it? please! | 4 Z all right; one... two... |
(bang; a ring runs through the matches; Burghi grey with ash) | 5 B the wood is asleep! and I nearly fell asleep too! | 6 Z look at the shape; what do you see? | 7 B two wings... it is a butterfly! | 8 Z yes! and the trees in Siberia fell in the shape of a butterfly!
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
SOURCES = [(0, 0, "Wikipedia"), (2, 2, "Wikipedia"), (8, 8, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_plant)), dict(t0=w(1) - .3, f=live(s_evidence)), dict(t0=w(2) - .3, f=live(s_lab)), dict(t0=w(2) + .5 * (e(2) - w(2)), f=live(s_wire)), dict(t0=w(3) - .3, f=live(s_please)), dict(t0=w(4) - .3, f=live(s_count)),
            dict(t0=e(4) + .05, f=live(s_bang)), dict(t0=w(5) - .3, f=live(s_soot)), dict(t0=w(6) - .3, f=live(s_look)), dict(t0=w(7) - .3, f=live(s_wings)), dict(t0=w(8) - .3, f=live(s_same))]


Z0 = .80                                                  # the table top


def lab(k=1., r=1.15, table=True):
    """The dark laboratory: a round table with a green cloth, shelves with glass, one big lamp."""
    K.world((.014, .020, .012), 1)
    K.prim("cube", "wl", R.mat("lbw", (.055, .115, .060), .85, bump=.3, bscale=26, col2=(.035, .080, .042), cscale=1.5), None, loc=(0, 4.2, 2.2), scale=(9, .05, 2.8), size=2)
    K.prim("cube", "fl", R.mat("lbf", (.16, .080, .030), .5, bump=.4, bscale=12, coat=.3), None, loc=(0, 1, -.03), scale=(9, 5, .02), size=2)
    q = random.Random(5)
    for j in range(3):
        K.prim("cube", "sh", A.WOOD(), None, loc=(0, 4.0, 1.05 + .75 * j), scale=(4.2, .16, .03), size=2, bevel=.01)
        for i in range(15):
            x = -3.9 + .56 * i + q.uniform(-.1, .1)
            c = ((.62, .26, .03), (.10, .30, .12), (.46, .10, .02), (.55, .46, .16))[q.randrange(4)]
            h = q.uniform(.20, .46)
            V.lathe("fk", [(0, 0), (.11, 0), (.12, .03), (.10, h * .6), (.035, h * .8), (.035, h), (.045, h + .015), (0, h + .015)], R.mat("fk%d" % int(c[0] * 100), c, .08, coat=1., emit=c, es=.22), None, n=26).location = (x, 3.95, 1.08 + .75 * j)
    if table:
        K.prim("cylinder", "tb", A.WOOD(), None, loc=(0, 1.7, Z0 - .05), radius=r + .05, depth=.09, vertices=100, bevel=.03)
        K.prim("cylinder", "tb", R.mat("lbc", (.050, .20, .085), .95, bump=.4, bscale=60), None, loc=(0, 1.7, Z0 - .003), radius=r, depth=.008, vertices=100)
        V.lathe("tb", [(.45, 0), (.10, .12), (.09, .6), (.3, .72)], A.WOOD(), None, n=50).location = (0, 1.7, 0)
    V.lathe("lp", [(.42, 0), (.30, .18), (.07, .28), (.05, 1.6), (0, 1.6)], R.mat("lms", (.03, .20, .08), .4, coat=.6), None, n=60).location = (0, 1.9, 2.75)
    K.prim("uv_sphere", "lp", A.AMBER(4.), None, loc=(0, 1.9, 2.78), radius=.12, segments=30, ring_count=18)
    K.light("SPOT", (0, 1.8, 2.7), 210 * k, (1, .80, .44), .14, (0, 1.7, .8), None, 105, .6)
    A.key(.75 * k, (0, 1.6, 1.2))


def wood_pts(n=520, r=1.04, seed=3, gap=.052):
    q = random.Random(seed)
    P = []
    t = 0
    while len(P) < n and t < 60000:
        t += 1
        a, d = q.uniform(0, 6.283), r * math.sqrt(q.random())
        x, y = d * math.cos(a), d * math.sin(a)
        if all((x - u) ** 2 + (y - v) ** 2 > gap * gap for u, v in P[-400:]):
            P.append((x, y))
    return P


def table_wood(n=520, burnt=False):
    P = [(x, y + 1.7) for x, y in wood_pts(n)]
    return A.Matches(P, .125, Z0, burnt)


C0 = (0., 1.55)


def wires():
    """A slanting wire to the middle of the table: from the front, high, to just over the matches."""
    a, b_ = Vector((0, .55, 1.95)), Vector((0, 2.95, .55))
    K.tube("wi", [a, b_], .004, A.STEEL(), None)
    K.tube("wi", [a, a + Vector((0, -.05, 1.8))], .004, A.STEEL(), None)
    return a, a.lerp(b_, .42)


def charge():
    E = K.empty("cg", (0, 0, 0))
    K.prim("cylinder", "cg", A.REDB(), E, rot=(PI / 2, 0, 0), radius=.030, depth=.12, vertices=30, bevel=.006)
    for y in (-.045, .045):
        K.prim("torus", "cg", A.BRASS(), E, loc=(0, y, 0), rot=(PI / 2, 0, 0), major_radius=.031, minor_radius=.005, major_segments=30)
    K.tube("cg", [(0, .0, .03), (0, 0, .06)], .005, A.STEEL(), E)
    FU = K.tube("cg", [(0, -.06, 0), (.01, -.10, .02), (-.01, -.14, .01)], .005, A.CREAM(), E)
    return E


def s_plant(S, T):
    """To know how it struck we build a small wood. Of match sticks! Ziad sticks match after match in the green cloth; the camera flies low between the trunks as in a real wood and rises: it is a table."""
    lab()
    MT = table_wood(520)
    z = A.ziad((.35, 2.98, 0), 0)
    M1 = A.match(None, (0, 0, 0), .13)
    od = sorted(range(len(MT.P)), key=lambda i: MT.P[i][1] + .3 * math.sin(i))

    def anim(t, lt, u):
        MT.fall(lambda x, y: (0, 1, 0))
        k = ease(seg(u, .18, .95))
        n = int(len(od) * (.80 + .20 * u))
        for j, i in enumerate(od):
            MT.T[i].location.z = Z0 if j < n else -5
        s = (lt * 1.6) % 1
        g = Vector((.42 - .20 * math.floor(lt * 1.6) * .3, 2.28, Z0 + .13 + .16 * math.sin(PI * s)))
        M1.location = g - Vector((0, 0, .13))
        zi(T, t, z, A.grip(z, g + Vector((0, .05, .03)), -1.3, .9), A.grip(z, (-.15, 2.50, Z0 + .22), -1.2, .3), 1., brows=.3, yaw=.05, pitch=.35, lean=.20, blink=lt - 2.0)
        cam((lerp(-.10, .75, k), lerp(.72, -.55, k), lerp(Z0 + .055, 1.95, k)), (lerp(.05, .05, k), lerp(2.2, 2.0, k), lerp(Z0 + .09, 1.12, k)), lerp(18, 24, k), roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_evidence(S, T):
    """You mean the evidence you forbade me to touch? Burghi: under the bowler a match box, in the tie a match box, in the tummy a match box; the last he shakes at his ear."""
    lab()
    b = A.burghi()
    BX = [A.matchbox(None, (0, 0, 0), .60) for _ in range(6)]
    K.prim("cylinder", "tb", A.WOOD(), None, loc=(0, .85, Z0 - .05), radius=.62, depth=.06, vertices=80, bevel=.02)
    HA = bpy.data.objects["bow"]
    z0 = HA.location.z

    def anim(t, lt, u):
        s = math.sin(lt * 5)
        li = math.sin(PI * seg(u, .02, .30))
        bu(T, t, lt, b, 0, 1.45, .08 * s, z=.10, look=(.5 * s, -.4 * (u < .6)), wide=.8, brow=.2 - .7 * (u > .6), tilt=.07 * s + .15 * (u > .72), arms=(2.0 + .5 * s, lerp(1.7, 2.5, seg(u, .68, .76))), blink=lt - 1.9)
        HA.location.z = z0 + .30 * li
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world.translation
        for i, o in enumerate(BX[:5]):
            f = seg(u, .06 + .10 * i, .20 + .10 * i)
            a = H + Vector((0, 0, .5)) if i < 2 else Vector((.1 * (i - 3), 1.15, .75))
            d = Vector((-.40 + .20 * i, .72 + .06 * (i % 2), Z0 - .02))
            p = a.lerp(d, ease(f)) + Vector((0, -.2 * math.sin(PI * f), .35 * math.sin(PI * f)))
            o.location = p if f > 0 else (0, -50, 0)
            o.rotation_euler = (4 * f * (f < 1), 6.28 * f, .4 * (i - 2))
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        BX[5].location = h + Vector((-.04, -.05, .02 + .03 * math.sin(lt * 26))) if u > .66 else (0, -50, 0)
        BX[5].rotation_euler = (.3, 1.2, .2)
        cam((lerp(.95, -.45, ease(u)), lerp(-.95, -.80, u), lerp(1.5, 1.35, u)), (.02, 1.2, 1.15), 25, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_lab(S, T):
    """That is what scientists really did. In an old picture frame that comes alive: three scholars in smocks round a table with sticks, one with a pipette, one measures with a string, one writes; they all bend down together."""
    lab(1.)
    MT = table_wood(420)
    MN = [A.Man((-1.42, 1.95, .02), 1.30, coat=(.44, .38, .20), hat=None, beard=(.40, .36, .26), glasses=True, s=1.05), A.Man((.05, 3.15, .02), 0, coat=(.38, .34, .20), hat=None, beard=None, s=1.08), A.Man((1.42, 1.85, .02), -1.35, coat=(.46, .36, .16), hat=None, beard=(.12, .05, .02), s=1.02)]
    ST = K.tube("st", [(0, 0, 0)] * 5, .006, A.REDB(), None)
    a, b_ = wires()
    CH = charge()
    CH.location = a.lerp(b_, .1)
    CH.rotation_euler = (-math.atan2(1.4, 2.4), 0, 0)

    def anim(t, lt, u):
        MT.fall(lambda x, y: (0, 1, 0))
        bd = ease(seg(u, .20, .50))
        for i, P in enumerate(MN):
            P.H.rotation_euler = (.12 + .22 * bd, 0, .1 * math.sin(lt * 1.6 + i))
            P.E.rotation_euler.x = .16 * bd
            P.look(.3 * math.sin(lt * 2 + i), -.7, 1.1, .2)
        s = .05 * math.sin(lt * 4)
        MN[0].arm(1, (.26, -.52, 1.02 + s))
        MN[0].arm(-1, (-.20, -.46, 1.0))
        MN[1].arm(-1, (-.36, -.60, 1.02))
        MN[1].arm(1, (.36, -.60, 1.02))
        MN[2].arm(-1, (-.22, -.52, 1.02 - s))
        MN[2].arm(1, (.20, -.46, 1.05))
        bpy.context.view_layer.update()
        p, q = MN[1].E.matrix_world @ Vector((-.36, -.64, 1.02)), MN[1].E.matrix_world @ Vector((.36, -.64, 1.02))
        A.pts(ST, [p.lerp(q, i / 4) - Vector((0, 0, .05 * math.sin(PI * i / 4))) for i in range(5)])
        cam((lerp(-1.9, 1.2, ease(u)), lerp(-.95, -.75, u), lerp(1.35, 2.15, u)), (lerp(-.15, .05, u), 2.0, lerp(1.15, 1.02, u)), 22, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_wire(S, T):
    """A small charge that comes down on a wire. Macro: it hangs on its hook and slides, light on brass, over the red heads of the matches."""
    lab(1.1)
    MT = table_wood(520)
    a, b_ = wires()
    CH = charge()
    CH.rotation_euler = (-math.atan2(1.4, 2.4), 0, 0)

    def anim(t, lt, u):
        MT.fall(lambda x, y: (0, 1, 0))
        k = ease(seg(u, .05, .95))
        p = a.lerp(b_, .25 + .60 * k)
        CH.location = p - Vector((0, 0, .055))
        CH.rotation_euler.y = .25 * math.sin(lt * 7) * (1 - .5 * k)
        cam((lerp(.55, -.32, ease(u)), p.y - lerp(.55, .62, u), p.z + lerp(-.05, .10, u)), (0, p.y + .06, p.z - .08), 32, roll=lerp(.14, -.08, u))
        return {}
    return anim


def s_please(S, T):
    """Shall I light it? Please! Burghi on his wheel hops round the table with giant pupils, claws folded; the giant match burns already."""
    lab()
    MT = table_wood(300)
    b = A.burghi()
    LT = A.match(None, (0, 0, 0), .55)
    FL = W.Dots(120, (1, .40, .04), 1.8, "fl")
    q = np.random.default_rng(3).random((120, 4))
    l = K.light("POINT", (0, 0, 0), 7, (1, .55, .15), .04)

    def anim(t, lt, u):
        MT.fall(lambda x, y: (0, 1, 0))
        h = abs(math.sin(lt * 7))
        x = lerp(-.55, .30, ease(u))
        s = math.sin(lt * 7)
        bu(T, t, lt, b, x, .72, .22 * s, z=.05 + .16 * h, look=(.2, .15), wide=1.25, brow=-.7, tilt=.12 * s, arms=(1.75 + .2 * s, 2.2), blink=lt - 1.0)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((0, -.02, -.10))
        LT.location, LT.rotation_euler = p, (0, .15, 0)
        tp = LT.matrix_basis @ Vector((0, 0, .56))
        f = (lt * 1.8 + q[:, 0]) % 1
        FL.set(np.column_stack([tp.x + .06 * (q[:, 1] - .5) * (1 - f), tp.y + .06 * (q[:, 2] - .5) * (1 - f), tp.z + .17 * f]), .020 * (1 - f) + 1e-5)
        l.location = tp + Vector((0, -.06, .08))
        cam((lerp(.75, -.45, ease(u)), lerp(-1.15, -.95, u), lerp(.95, 1.35, u)), (.02, .85, 1.20), 22, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_count(S, T):
    """One... two... Both duck behind an upturned chair; Ziad counts on his fingers; Burghi has long lit it: the spark runs past them over the floor."""
    lab(.9)
    MT = table_wood(300)
    b = A.burghi()
    z = A.ziad((-.42, .95, -.38), .1)
    K.prim("cube", "sd", A.WOOD(), None, loc=(0, .42, .36), rot=(-.12, 0, 0), scale=(.95, .03, .36), size=2, bevel=.015)
    for x in (-.8, -.27, .27, .8):
        K.prim("cube", "sd", A.LEATH(), None, loc=(x, .37, .36), rot=(-.12, 0, 0), scale=(.03, .02, .36), size=2, bevel=.008)
    FU = [Vector(p) for p in ((1.5, -.2, .02), (.9, -.35, .02), (.2, -.10, .02), (-.5, -.3, .02), (-1.15, .0, .02), (-1.5, .8, .02))]
    K.tube("fu", FU, .010, A.CREAM(), None)
    SP = W.Dots(160, (1, .60, .14), 3., "sp")
    q = np.random.default_rng(3).random((160, 4))
    l = K.light("POINT", (0, 0, .1), 9, (1, .62, .20), .03)

    def anim(t, lt, u):
        MT.fall(lambda x, y: (0, 1, 0))
        k = u * .999 * (len(FU) - 1)
        i = int(k)
        p = FU[i].lerp(FU[i + 1], k - i)
        f = (lt * 3 + q[:, 0]) % 1
        a = 6.283 * q[:, 1]
        SP.set(np.column_stack([p.x + .20 * f * np.cos(a), p.y + .20 * f * np.sin(a), .03 + .30 * f * q[:, 2] * (1.3 - f)]), .009 * (1 - f) + 1e-5)
        l.location = p + Vector((0, 0, .12))
        l.data.energy = 9 * (1 + .4 * math.sin(lt * 40))
        s = math.sin(lt * 4)
        c1 = ease(seg(u, .30, .40))
        zi(T, t, z, None, (.05, -.34, 1.42 + .05 * c1, -2.3, .75 - .3 * c1), 1., brows=.5, yaw=.35 * (u > .6), pitch=.12, blink=lt - 1.5)
        bu(T, t, lt, b, .42, .95, .05, z=-.18 - .06 * seg(u, .7, 1), look=(.8 * math.sin(lt * 2 + 2), -.4), wide=1., brow=-.7, tilt=.06 * s, arms=(2.7, 2.7), blink=9)
        cam((lerp(1.0, -.7, ease(u)), lerp(-1.6, -1.5, u), lerp(.45, .95, u)), (.0, .8, lerp(.82, .90, u)), 23, roll=lerp(.08, -.07, u))
        return {}
    return anim


def s_bang(S, T):
    """Bang. From above: a white gold flash over the middle; the ring runs through the matches, row after row lies down; what stands still stands: a black eye in the middle, and at the edges; smoke."""
    lab(1.)
    MT = table_wood(560)
    a, b_ = wires()
    CH = charge()
    CH.location, CH.rotation_euler = b_ - Vector((0, 0, .055)), (-math.atan2(1.4, 2.4), 0, 0)
    FB = K.prim("ico_sphere", "fb", K.pbr("fbm", (1, .7, .3), .5, emit=(1, .66, .22), es=5.), None, radius=1, subdivisions=4)
    l = K.light("POINT", b_, 0, (1, .74, .34), .1)
    SM = W.Dots(9000, (.40, .33, .19), .22, "sm")
    q = np.random.default_rng(3).random((9000, 4))

    def anim(t, lt, u):
        r = 1.35 * seg(u, .12, .50) ** .8
        MT.fall(A.butterfly(C0, .98, r, .22, .10))
        f = seg(u, .10, .30)
        FB.location, FB.scale = b_, (max(1e-3, .20 * f ** .5 * (1 - f)),) * 3
        CH.scale = (float(u < .10) + 1e-4,) * 3
        l.data.energy = 420 * math.exp(-((u - .12) / .05) ** 2)
        g = np.clip((u - .12) * 1.5 * (.5 + q[:, 0]), 0, 1)
        an = 6.283 * q[:, 1]
        SM.set(np.column_stack([C0[0] + (.05 + .55 * g ** .6 * q[:, 2]) * np.cos(an), C0[1] + (.05 + .55 * g ** .6 * q[:, 2]) * np.sin(an), b_.z + .75 * g]), (.002 + .0055 * q[:, 3]) * (g > 0) * (1 - g) + 1e-5)
        sh = .035 * math.exp(-max(0, u - .12) * 9) * (u > .12)
        cam((lerp(.75, -.15, ease(u)) + sh * math.sin(lt * 70), lerp(.0, .95, ease(u)), lerp(1.75, 3.05, ease(u)) + sh * math.sin(lt * 57)), (0, 1.68, Z0), 26, roll=lerp(.12, -.10, u))
        return {}
    return anim


def s_soot(S, T):
    """The wood is asleep! And I nearly fell asleep too! Grey with ash from hat to wheel; the bowler smokes and has a hole through which the lamp shines; he coughs one ring of smoke."""
    lab()
    MT = table_wood(420)
    MT.fall(A.butterfly(C0, .98, 9, .22, .10))
    b = A.burghi()
    so = R.mat("soot", (.27, .24, .17), .95, bump=.6, bscale=20)
    for o in list(bpy.data.objects["b_head"].children_recursive) + list(bpy.data.objects["b_body"].children_recursive):
        if o.type == "MESH" and max(o.dimensions) > .34 and "bw" not in o.name:
            for sl in o.material_slots:
                sl.material = so
    SM = W.Dots(1800, (.40, .36, .24), .25, "sm")
    q = np.random.default_rng(3).random((1800, 4))
    RG = K.prim("torus", "rg", R.mat("rgs", (.46, .42, .30), .9), None, major_radius=1, minor_radius=.16, major_segments=60)

    def anim(t, lt, u):
        s = math.sin(lt * 3)
        cg = math.sin(PI * seg(u, .52, .62))
        bu(T, t, lt, b, -.05, .22, .10 * s, z=.05, look=(.2 * s, .1), wide=1.1, brow=-.5, nod=-.05 + .16 * cg, tilt=.14 * s, arms=(1.3, 1.4 + .2 * s), blink=lt - .7)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        p = H @ Vector((.1, 0, .62))
        f = (lt * .45 + q[:, 0]) % 1
        SM.set(np.column_stack([p.x + .10 * (q[:, 1] - .5) * (1 + 3 * f) + .06 * np.sin(f * 8 + lt), p.y + .10 * (q[:, 2] - .5) * (1 + 3 * f), p.z + .85 * f]), (.004 + .009 * q[:, 3]) * (1 - f) + 1e-5)
        g = seg(u, .56, .95)
        m = H @ Vector((0, -.34, .08))
        RG.location = m + Vector((.10 * g, -.55 * g, .25 * g)) if 0 < g < 1 else (0, -50, 0)
        RG.scale = (.035 + .15 * g, .035 + .15 * g, .10 * (1 - g))
        RG.rotation_euler = (PI / 2 - .4, 0, 0)
        cam((lerp(-.75, .40, ease(u)), lerp(-1.65, -1.40, u), lerp(1.55, 1.30, u)), (0, .4, 1.16), 25, roll=lerp(-.08, .08, u))
        return {}
    return anim


def s_look(S, T):
    """Look at the shape; what do you see? Ziad blows the smoke away with the hat; both lean over the table edge from two sides, heads tilted; we look at them from between the fallen matches."""
    lab()
    MT = table_wood(520)
    MT.fall(A.butterfly(C0, .98, 9, .22, .10))
    z = A.ziad((-.62, 2.98, 0), .15)
    b = A.burghi()
    HA = bpy.data.objects["bow"]
    HA.parent = None
    SM = W.Dots(700, (.46, .38, .22), .22, "sm")
    q = np.random.default_rng(3).random((700, 4))

    def anim(t, lt, u):
        s = math.sin(lt * 6)
        g = Vector((-.38 + .22 * s, 2.45, 1.10))
        HA.location, HA.rotation_euler = g + Vector((.05, -.10, .0)), (-1.1, .3 * s, 0)
        bw = ease(seg(u, .08, .6))
        X = -.9 + 1.8 * q[:, 0] + 2.4 * bw * (.4 + q[:, 3])
        SM.set(np.column_stack([X, .9 + 1.6 * q[:, 1], Z0 + .10 + .22 * q[:, 2] + .5 * bw * q[:, 3]]), (.012 + .026 * q[:, 3]) * (1 - bw) + 1e-5)
        zi(T, t, z, A.grip(z, g, -1.3, .9), None, 1., brows=.4, yaw=-.1, pitch=.32, lean=.18, blink=lt - 2.0)
        bu(T, t, lt, b, .62, 2.92, -.10, z=.10, look=(-.3, -.8), wide=.8, brow=-.2, nod=.22, tilt=.22 * ease(seg(u, .45, .7)), arms=(1.2, 1.2), blink=lt - 1.2)
        cam((lerp(.35, -.22, ease(u)), lerp(.72, .60, u), lerp(Z0 + .10, Z0 + .34, u)), (.0, 2.8, lerp(1.35, 1.30, u)), 20, roll=lerp(.10, -.08, u))
        return {}
    return anim


def s_wings(S, T):
    """Two wings... it is a butterfly! From above: the red match heads draw it; the pattern lifts its wings for one moment, slowly, and lets them down again."""
    lab(1.15)
    MT = table_wood(620)
    fn = A.butterfly(C0, .98, 9, .22, .10)
    MT.fall(fn)
    IN = [(A.wing(x - C0[0], y - C0[1], .98) < 1 and math.hypot(x - C0[0], y - C0[1]) > .1) for x, y in MT.P]
    n = 90
    e = []
    for i in range(n + 1):
        a = 2 * PI * i / n
        lo, hi = .05, 1.5
        for _ in range(22):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if A.wing(m * math.sin(a), m * math.cos(a), .98) < 1 else (lo, m)
        e.append((lo * math.sin(a), lo * math.cos(a)))
    LN = K.tube("ln", [(C0[0] + x, C0[1] + y, Z0 + .02) for x, y in e], .008, K.pbr("lng2", (1, .6, .1), .5, emit=(1, .52, .08), es=1.8), None)

    def anim(t, lt, u):
        fl = .95 * math.sin(PI * seg(u, .48, .72)) + .55 * math.sin(PI * seg(u, .74, .94))
        for o, (x, y), k in zip(MT.T, MT.P, IN):
            if k:
                X = x - C0[0]
                o.location = (C0[0] + X * math.cos(fl), y, Z0 + abs(X) * math.sin(fl) + .01)
        A.pts(LN, [(C0[0] + x * math.cos(fl), C0[1] + y, Z0 + .02 + abs(x) * math.sin(fl)) for x, y in e])
        LN.data.bevel_factor_end = ease(seg(u, .04, .40))
        cam((lerp(-.55, .45, ease(u)), lerp(.55, .10, u), lerp(3.15, 2.55, u)), (0, 1.62, Z0 + .05), 27, roll=lerp(-.10, .10, u))
        return {}
    return anim


def s_same(S, T):
    """Yes! And the trees in Siberia fell in the shape of a butterfly! The matches grow bark: we fall towards the table, and the table is the land; the same wings, in real fallen trees, to the horizon; mist, a river, evening sun."""
    A.air("dawn", 1.7)
    A.ground((260, 260), 20, .5, 6)
    q = random.Random(3)
    c = (0., 24.)
    P = [(c[0] + q.uniform(-36, 36), c[1] + q.uniform(-28, 32)) for _ in range(1500)]
    ins = [p for p in P if A.wing(p[0] - c[0], p[1] - c[1], 30) < 1]
    out = [p for p in P if A.wing(p[0] - c[0], p[1] - c[1], 30) >= 1.02]
    WF = A.Wood(ins, 4, kind="bare", h=(2.8, 4.2), slim=2.0)
    WO = A.Wood(out, 5, h=(2.6, 4.2))
    MI = W.Dots(700, (.75, .60, .34), .10, "mi")
    d = np.random.default_rng(3).random((700, 4))

    def anim(t, lt, u):
        r = 42 * ease(seg(u, .04, .55))
        WF.fall(A.butterfly(c, 30, r, 5., .08), lt)
        WO.fall(None, lt, .03)
        a = 6.283 * d[:, 0]
        g = np.clip(r / 42 * 1.2, 0, 1)
        MI.set(np.column_stack([c[0] + r * np.cos(a), c[1] + r * np.sin(a), .3 + 2.0 * d[:, 1]]), (.05 + .14 * d[:, 3]) * (0 < g < .99) * (1 - g) + 1e-5)
        k = ease(u)
        cam((lerp(3, -4, k), lerp(6, -7, k), lerp(38, 26, k)), (0, lerp(23.5, 21, k), 0), 23, roll=lerp(.16, -.05, k))
        return {}
    return anim
