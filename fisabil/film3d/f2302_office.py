"""FILM 23, scene 2: before the snow falls (the wedding office in a hollow trunk, autumn).

Lines: (time runs back) 0 B months ago an elegant frog came into my office | 1 Z the wood frog. Smaller than your palm, and on its face a black mask | 2 B I thought he was a thief! But he wanted a party | 3 Z and what did he ask for? | 4 B a small pond, on the first warm day; and he does not want to be late! |
5 Z he is right: who comes first wins the pond | 6 B I wrote everything in my list: a cake, lanterns, and a band | 7 Z and did you write how he spends the winter? | 8 B why? He will sleep in a warm house, like everybody | 9 Z he has no house
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import store as I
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
    mat = R.mat
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "National Park Service"), (5, 5, "National Park Service")]


def shots(T):
    w, e = T.w, T.we
    m1 = w(1) + (e(1) - w(1)) * .48
    m4 = w(4) + (e(4) - w(4)) * .60
    m6 = w(6) + (e(6) - w(6)) * .45
    return [dict(t0=0, f=live(s_back)), dict(t0=w(0) - .3, f=live(s_office)), dict(t0=w(1) - .3, f=live(s_palm)), dict(t0=m1, f=live(s_mask)), dict(t0=w(2) - .3, f=live(s_thief)), dict(t0=w(3) - .3, f=live(s_asked)), dict(t0=w(4) - .3, f=live(s_model)), dict(t0=m4, f=live(s_hurry)),
            dict(t0=w(5) - .3, f=live(s_first)), dict(t0=w(6) - .3, f=live(s_list)), dict(t0=m6, f=live(s_band)), dict(t0=w(7) - .3, f=live(s_winter)), dict(t0=w(8) - .3, f=live(s_house)), dict(t0=w(9) - .3, f=live(s_nohouse))]


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


class Desk:
    """The office of the wedding planner inside a hollow giant trunk: a round room of living wood, a crooked window to the gold wood, shelves with ribbons, bells, tiny cakes; a desk made of a slice of trunk."""

    def __init__(self, k=1., desk=True, seed=1):
        K.world((.10, .075, .035), .55 * k)
        A.air("gold", .30 * k)
        wd = mat("of_w", (.27, .145, .055), .8, bump=1.7, bscale=5, col2=(.15, .075, .028), cscale=2.2)
        n, m = 320, 96
        v = []
        for i in range(n):
            a = 2 * PI * i / n
            fr = 1 + .10 * math.sin(7 * a) + .06 * math.sin(13 * a + 1)
            for j in range(m):
                z = 4.2 * j / (m - 1) - .05
                r = 3.1 * fr * (1 - .10 * (z / 4) ** 2) + .10 * K.fbm(3 * math.cos(a), 3 * math.sin(a), z * .5, 4)
                v.append((r * math.sin(a), 1.2 + r * math.cos(a), z))
        f = []
        for i in range(n):
            a = 2 * PI * (i + .5) / n
            for j in range(m - 1):
                z = 4.2 * (j + .5) / (m - 1)
                x, yy = math.sin(a), math.cos(a)
                if yy > 0 and ((x * 3.1 - 1.15) / .80) ** 2 + ((z - 1.75) / .85) ** 2 < 1:
                    continue
                if yy < -.55:
                    continue
                f.append((i * m + j, ((i + 1) % n) * m + j, ((i + 1) % n) * m + j + 1, i * m + j + 1))
        K.mesh("of", v, f, wd, None).modifiers.new("s", "SOLIDIFY").thickness = -.14
        K.prim("cylinder", "of", mat("of_f", (.20, .11, .045), .55, coat=.4, bump=.6, bscale=7, col2=(.30, .18, .08), cscale=2), None, loc=(0, 1.2, -.05), radius=3.5, depth=.1, vertices=90)
        yy = 1.2 + 3.1 * math.sqrt(1 - (1.15 / 3.1) ** 2)
        fr = K.tube("of", [(1.15 + .84 * math.cos(a), yy - .16 + .10 * math.cos(a) * -1, 1.75 + .89 * math.sin(a)) for a in np.linspace(0, 2 * PI, 40)], .085, X.WALN(), None)
        K.tube("of", [(1.15, yy - .12, .90), (1.18, yy - .12, 2.6)], .025, X.WALN(), None)
        K.tube("of", [(.35, yy - .06, 1.80), (1.95, yy - .30, 1.72)], .025, X.WALN(), None)
        for i in range(6):
            X.birch((.2 + .9 * i - 1.1 * (i % 2), yy + 2.4 + .7 * (i % 3), -.6), 5., "gold", i + 3)
        K.light("SPOT", (3.4, yy + 3.2, 4.4), 1500 * k, (1, .74, .36), .25, (-.3, .3, .5)).data.spot_size = .9
        K.light("POINT", (-1.6, .9, 2.7), 70 * k, (1, .64, .28), .2)
        q = random.Random(seed)
        cs = [mat("of_c%d" % i, c, .6, coat=.4) for i, c in enumerate(((.42, .11, .018), (.66, .42, .06), (.05, .26, .15), (.72, .60, .36)))]
        for j, z in enumerate((1.05, 1.60, 2.15)):
            for i in range(9):
                a = -1.42 + .135 * i
                x, y = 2.78 * math.sin(a), 1.2 + 2.78 * math.cos(a)
                K.prim("cube", "of", X.WALN(), None, loc=(x, y, z - .02), rot=(0, 0, -a), scale=(.20, .15, .018), size=2)
                t_ = q.randint(0, 3)
                if t_ == 0:
                    K.prim("cylinder", "of", cs[q.randint(0, 3)], None, loc=(x, y - .05, z + .07), rot=(PI / 2, 0, -a), radius=.075, depth=.07, vertices=30, bevel=.01)
                elif t_ == 1:
                    V.lathe("of", [(.075, 0), (.07, .03), (.045, .09), (.02, .125), (0, .13)], X.BRASS(), None, n=30).location = (x, y - .05, z)
                elif t_ == 2:
                    X.cake((x, y - .05, z), .34)
                else:
                    X.tie(None, (x, y - .10, z + .08), 1.1, cs[q.randint(0, 3)], rot=(0, 0, -a))
        for i in range(5):
            X.leaf(None, (q.uniform(-1.6, 1.6), q.uniform(-.3, 1.5), .03), .09, (0, 1, 4)[i % 3], rot=(0, 0, q.uniform(0, 6)))
        self.T = None
        if desk:
            sl = mat("of_s", (.46, .29, .12), .45, coat=.5, bump=.3, bscale=8, col2=(.33, .19, .075), cscale=2)
            K.prim("cylinder", "dk", sl, None, loc=(0, .35, .80), scale=(1.15, .62, 1), radius=.80, depth=.08, vertices=80, bevel=.02)
            K.prim("cylinder", "dk", wd, None, loc=(0, .35, .38), radius=.30, depth=.78, vertices=30)
            for r in (.2, .38, .56, .72):
                K.tube("dk", [(1.15 * r * math.cos(a), .35 + .62 * r * math.sin(a), .842) for a in np.linspace(0, 2 * PI, 40)], .003, X.WALN(), None)
            BL = V.lathe("dk", [(.055, 0), (.05, .022), (.032, .055), (.014, .07), (0, .072)], X.BRASS(), None, n=40)
            BL.location = (-.58, .12, .84)
            CL, LL, fl = X.candlelamp((.62, .50, .84), watt=16, s=.9)


def s_back(S, T):
    """Time runs back: snow flies up from the ground, the leaves jump back up to the branches and turn gold, the sun runs from west to east; a white wood becomes a wood of copper and honey."""
    h = X.wood("gold", None, 1., 21, trees=16, clear=1.7, leaves=120)
    SW = K.prim("cube", "sw", X.SNOWM(), None, loc=(0, 6, -.12), scale=(14, 9, .01), size=2)
    n = 60
    LV = [X.leaf(None, (0, 0, 0), .10 + .03 * (i % 3), (0, 1, 4)[i % 3], seed=i, stalk=False) for i in range(n)]
    r_ = np.random.default_rng(5).random((n, 5))
    SN = X.Fall(420, ((-4, 4), (-1.2, 6), 4.), seed=3)
    SU = [o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "SUN"]
    HD = K.empty("ck", (0, 1.6, 2.0))
    K.prim("torus", "ck", X.BRASS(), HD, rot=(PI / 2, 0, 0), major_radius=.62, minor_radius=.03, major_segments=90)
    for i in range(12):
        a = i * PI / 6
        K.prim("uv_sphere", "ck", X.BRASS(), HD, loc=(.54 * math.sin(a), 0, .54 * math.cos(a)), radius=.024, segments=16, ring_count=10)
    H1, H2 = K.empty("h1", (0, 0, 0), HD), K.empty("h2", (0, -.02, 0), HD)
    X.leaf(H1, (0, 0, .24), .22, 1, rot=(PI / 2, -PI / 2, 0))
    X.leaf(H2, (0, 0, .17), .15, 0, rot=(PI / 2, -PI / 2, 0))

    def anim(t, lt, u):
        k = ease(seg(u, .02, .92))
        SN(-t * 6, 1 - seg(u, .15, .55), .5)
        SW.location.z = lerp(.13, -.35, seg(u, .05, .60))
        SW.hide_render = u > .62
        for i, o in enumerate(LV):
            f = ease(seg(u, .10 + .4 * r_[i, 0], .55 + .4 * r_[i, 0]))
            a = 6 * f * (r_[i, 3] - .5) + 6 * r_[i, 4]
            o.location = (lerp(-2.6 + 5.2 * r_[i, 1], -3.4 + 6.8 * r_[i, 1], f) + .35 * math.sin(a), .1 + 4 * r_[i, 2], .06 + 4.2 * f)
            o.rotation_euler = (5 * f * r_[i, 3], 7 * f * r_[i, 4], a)
        H1.rotation_euler.y = -26 * k
        H2.rotation_euler.y = -4.5 * k
        for o in SU:
            o.rotation_euler.z = lerp(1.2, .0, k)
        cam((lerp(.9, -.3, ease(u)), lerp(-3.3, -2.5, u), lerp(1.2, 1.7, u)), (0, 1.6, lerp(1.55, 1.85, u)), 21, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_office(S, T):
    """The office in the hollow trunk, honey light. Burghi, top hat, behind the desk polishes a bell; the door curtain of leaves parts; on the floor, small, upright, with a tiny suitcase, stands a frog."""
    Desk()
    b = X.burghi()
    F = X.Frog((0, 0, 0), PI - .5, .62)
    SC = K.empty("su", (0, 0, 0))
    K.prim("cube", "su", X.RUST(), SC, loc=(0, 0, .055), scale=(.075, .03, .052), size=2, bevel=.012)
    K.tube("su", [(-.03, 0, .105), (-.025, 0, .13), (.025, 0, .13), (.03, 0, .105)], .006, X.BRASS(), SC)
    A.key(.75, (0, .2, 1.))

    def anim(t, lt, u):
        s = math.sin(lt * 9)
        k = seg(u, .45, .55)
        hp = seg(u, .10, .72) * 3
        j = abs(math.sin(PI * (hp % 1))) if hp < 3 else 0
        F.E.location = (lerp(-1.5, -.62, hp / 3), lerp(-1.0, -.28, hp / 3), .02 + .20 * j)
        F.set(leap=.55 * j, breathe=lt * 6, look=(0, -.25))
        SC.location = F.E.location + Vector((-.20, -.02, 0))
        bu(T, t, lt, b, .08, 1.05, .05, look=(lerp(.0, -.5, k), lerp(-.3, -.5, k)), wide=lerp(.2, .8, k), brow=.7, tilt=.03 * s * (1 - k) - .08 * k, arms=(1.35 + .12 * s * (1 - k), 1.35), blink=lt - 1.0)
        cam((lerp(-1.9, -.7, ease(u)), lerp(-2.6, -2.25, u), lerp(.45, 1.25, u)), (lerp(-.5, -.05, u), .4, lerp(.70, .92, u)), 21, roll=lerp(-.07, .04, u))
        return {}
    return anim


def s_palm(S, T):
    """Smaller than your palm. Burghi holds his claw as a measure over the frog on the desk; Ziad lays a ruler of matches beside it; the frog breathes in to be larger."""
    Desk(seed=2)
    b = X.burghi()
    F = X.Frog((-.05, .02, .845), .15, .42)
    z = X.ziad((0, 0, 0), 0)
    A.key(.8, (0, .1, 1.1))

    def anim(t, lt, u):
        g = math.sin(lt * 1.7)
        puff = ease(seg(u, .55, .75))
        F.set(breathe=lt * 5, look=(.25 * math.sin(lt * 1.5), 0))
        F.B.scale = (1 + .02 * puff, 1 + .25 * puff, 1 + .12 * puff)
        z.location, z.rotation_euler = (-.85, .35, 0), (0, 0, .85)
        zi(T, t, z, (.46, -.44, 1.08 + .01 * g, .2, .2), (-.25, -.25, 1.02, .2, .3), 1, yaw=.15, pitch=.18, brows=.6, blink=lt - 1.1)
        bu(T, t, lt, b, .50, .95, -.40, look=(-.5, -.55), wide=.5, brow=.7, tilt=.08, arms=(1.30 + .04 * g, 1.1), blink=lt - 1.5)
        cam((lerp(.65, -.10, ease(u)), lerp(-1.55, -1.05, u), lerp(1.45, 1.20, u)), (lerp(-.1, -.05, u), .15, lerp(1.22, 1.08, u)), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_mask(S, T):
    """And on its face a black mask. Very near: the frog turns its head like a star in the light: from the nose over the gold eye runs the dark band; he winks."""
    Desk(.9, seed=3)
    F = X.Frog((0, .0, .845), .95, .62)
    A.key(.8, (0, 0, .95))

    def anim(t, lt, u):
        F.set(breathe=lt * 5, look=(lerp(-.45, .35, ease(u)), -.10), lid=max(0, 1 - abs(seg(u, .60, .80) - .5) * 4) if .6 < u < .8 else 0)
        F.L[1].hide_render = True
        cam((lerp(.52, .12, ease(u)), lerp(-.62, -.55, u), lerp(1.12, 1.0, u)), (.01, -.02, lerp(.955, .965, u)), 34, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_thief(S, T):
    """I thought he was a thief! But he wanted a party. Burghi, three cakes hidden in his arms, a colander... no: a hat box as shield; the frog bows and lays a small gold leaf on the desk: a deposit."""
    Desk(seed=4)
    b = X.burghi()
    F = X.Frog((-.28, .0, .845), .6, .55)
    CK = [X.cake(s=.62) for _ in range(3)]
    LF = X.leaf(None, (0, 0, 0), .10, 0)
    A.key(.9, (0, .1, 1.1))

    def anim(t, lt, u):
        k = ease(seg(u, .46, .62))
        s = math.sin(lt * 14) * .02 * (1 - k)
        bw = math.sin(PI * seg(u, .50, .72))
        F.set(breathe=lt * 5, look=(.2, .45 * bw))
        F.E.rotation_euler.y = .0
        bu(T, t, lt, b, .30 + s, .98, -.30, look=(-.5, -.45), wide=lerp(1, .3, k), brow=lerp(-.7, .8, k), tilt=s * 2 + .06 * k, arms=(lerp(1.75, 1.15, k), lerp(1.75, 1.15, k)), blink=lt - 2.2)
        bpy.context.view_layer.update()
        c = (claw(-1) + claw(1)) / 2
        for i, o in enumerate(CK):
            o.location = (c.x - .22 + .22 * i, c.y - .06 - .05 * (i == 1), lerp(c.z + .02 + .20 * (i == 1), .845, k)) if k < 1 else (.30 + .30 * (i - 1) + .1, .46, .845)
            o.rotation_euler = (s, s * 2, i)
        LF.location = (lerp(-.42, .02, ease(seg(u, .55, .78))), -.16, .875)
        LF.rotation_euler = (0, 0, .4)
        cam((lerp(-1.0, .15, ease(u)), lerp(-1.75, -1.45, u), lerp(1.15, 1.30, u)), (lerp(.05, .08, u), .3, lerp(1.12, 1.08, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_asked(S, T):
    """What did he ask for? Ziad bends to the frog and holds his ear; the frog hops up on his shoulder and whispers."""
    Desk(seed=5)
    z = X.ziad((0, 0, 0), 0)
    F = X.Frog((0, 0, 0), 0, .42)
    A.key(.9, (-.1, .0, 1.3))

    def anim(t, lt, u):
        g = math.sin(lt * 1.8)
        z.location, z.rotation_euler = (-.10, -.05, 0), (0, 0, .10)
        zi(T, t, z, (.26, -.26, 1.04 + .01 * g, .2, .3), (-.24, -.40, 1.18, .0, .6), 1, yaw=lerp(.05, .35, seg(u, .3, .5)), pitch=.02, brows=.9, blink=lt - .8)
        bpy.context.view_layer.update()
        f = seg(u, .10, .36)
        p1 = z.matrix_world @ Vector((.20, -.05, 1.43))
        p0 = Vector((.75, .15, .845))
        p = p0.lerp(p1, f) + Vector((0, 0, .30 * math.sin(PI * f)))
        F.E.location, F.E.rotation_euler.z = p, lerp(-PI / 2, -PI / 2 + .25, f)
        F.set(leap=.8 * math.sin(PI * f), breathe=lt * 6, look=(.0, -.1 + .08 * math.sin(lt * 9) * (f == 1)))
        cam((lerp(.75, .15, ease(u)), lerp(-1.45, -1.15, u), lerp(1.35, 1.50, u)), (lerp(.12, .08, u), .0, lerp(1.32, 1.42, u)), 27, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_model(S, T):
    """A small pond, on the first warm day. On the desk Burghi builds the wish: a mirror pond with moss, tiny lanterns, a paper sun that he lifts on a string; the frog sits at the edge and looks at its reflection."""
    Desk(seed=6)
    b = X.burghi()
    F = X.Frog((-.38, .10, .87), 1.2, .40)
    K.prim("cylinder", "mo", mat("mo_m", (.09, .20, .035), .95, bump=1.6, bscale=30), None, loc=(0, .20, .850), scale=(1.25, .8, 1), radius=.36, depth=.03, vertices=60, bevel=.012)
    K.prim("cylinder", "mo", K.pbr("mo_w", (.03, .20, .15), .03, coat=1.), None, loc=(0, .20, .868), scale=(1.25, .8, 1), radius=.27, depth=.01, vertices=60)
    for i in range(9):
        a = i * .698
        X.birch((.43 * math.cos(a), .20 + .28 * math.sin(a), .86), .42 + .08 * (i % 3), "green", i, 1.) if math.sin(a) > -.3 else None
    LN = X.Lanterns((-.42, .34, 1.30), (.42, .34, 1.32), 6, .07, .028, 2, 0)
    SN_ = K.empty("sn", (0, 0, 0))
    K.prim("cylinder", "sn", K.pbr("sn_m", (.86, .50, .05), .5, emit=(1, .55, .06), es=.55), SN_, rot=(PI / 2, 0, 0), radius=.10, depth=.02, vertices=60)
    for i in range(12):
        a = i * PI / 6
        K.prim("cone", "sn", K.pbr("sn_m", (.86, .50, .05), .5, emit=(1, .55, .06), es=.55), SN_, loc=(.135 * math.sin(a), 0, .135 * math.cos(a)), rot=(0, a, 0), scale=(1, .3, 1), radius1=.022, radius2=.002, depth=.05, vertices=16)
    K.tube("sn", [(0, 0, .15), (0, 0, .75)], .003, X.INK(), SN_)
    A.key(.8, (0, .1, 1.1))

    def anim(t, lt, u):
        LN.set(t, seg(u, .3, .8), .4)
        k = ease(seg(u, .10, .60))
        g = math.sin(lt * 2)
        F.set(breathe=lt * 5, look=(.3, -.35 * k))
        SN_.location, SN_.rotation_euler = (.12, .55, lerp(.95, 1.55, k)), (0, .08 * g, 0)
        bu(T, t, lt, b, .30, 1.30, -.12, look=(-.3, lerp(-.5, .1, k)), wide=.5, brow=.9, tilt=.05, arms=(1.0, lerp(1.4, 2.3, k)), blink=lt - 1.2)
        cam((lerp(-.75, .20, ease(u)), lerp(-1.25, -.95, u), lerp(1.30, 1.22, u)), (lerp(-.05, .05, u), .3, lerp(1.02, 1.14, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_hurry(S, T):
    """And he does not want to be late! The frog taps with one toe on the desk, a tiny pocket watch on a chain in front of it; it swings the watch before Burghi's nose; his eyes swing with it."""
    Desk(seed=7)
    b = X.burghi()
    F = X.Frog((-.20, -.02, .845), .9, .52)
    WT = K.empty("wt", (0, 0, 0))
    K.tube("wt", [(0, 0, 0), (0, 0, -.16)], .004, X.BRASS(), WT)
    K.prim("cylinder", "wt", X.BRASS(), WT, loc=(0, 0, -.215), rot=(PI / 2, 0, 0), radius=.058, depth=.022, vertices=50, bevel=.006)
    K.prim("cylinder", "wt", X.CREAM(), WT, loc=(0, -.0125, -.215), rot=(PI / 2, 0, 0), radius=.049, depth=.002, vertices=50)
    for a, l in ((.6, .040), (2.6, .028)):
        K.tube("wt", [(0, -.015, -.215), (l * math.sin(a), -.015, -.215 + l * math.cos(a))], .0026, X.INK(), WT)
    A.key(.9, (0, .1, 1.1))

    def anim(t, lt, u):
        s = math.sin(lt * 3.4)
        F.set(breathe=lt * 6, look=(.15 * s, -.25))
        WT.location, WT.rotation_euler = (.12, .16, 1.42), (0, .65 * s, 0)
        bu(T, t, lt, b, .20, .92, -.10, look=(-.75 * s, -.25), wide=.8, brow=.6, tilt=-.10 * s, arms=(1.0, 1.0), blink=lt - 2.4)
        cam((lerp(.70, -.10, ease(u)), lerp(-1.35, -1.0, u), lerp(1.10, 1.28, u)), (lerp(.0, .06, u), .3, lerp(1.13, 1.18, u)), 27, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_first(S, T):
    """He is right: who comes first wins the pond. Outside, gold wood: a race line of twigs; three frogs crouch in a row, a small one with a bow tie flies out first, the pond glitters behind."""
    h = X.wood("gold", None, 1., 22, trees=14, clear=2.3, near=3.4, leaves=130)
    X.pond((0, 3.3), 2.5, 1.35, .10, (.04, .20, .14), 22)
    F = X.Frog((0, 0, 0), PI, .8)
    G = [X.Frog((0, 0, 0), PI, .7, bow=False, dark=1), X.Frog((0, 0, 0), PI, .75, bow=False, dark=2)]
    K.tube("rl", [(-1.4, -.35, h(-1.4, -.3) + .02), (0, -.30, h(0, -.3) + .02), (1.4, -.35, h(1.4, -.3) + .02)], .018, X.WALN(), None)
    z = X.ziad((0, 0, 0), 0)
    A.key(.7, (0, .6, .8))

    def anim(t, lt, u):
        for i, (f_, x, d, n_) in enumerate(((F, 0, .28, 3), (G[0], -.75, .36, 2), (G[1], .70, .40, 2))):
            a = seg(u, d, .98) * n_
            j = a % 1 if a < n_ else 1
            y = lerp(-.55, (3.1, 1.7, 1.4)[i], (int(a) + ease(j)) / n_) if a > 0 else -.55
            zz = .55 * math.sin(PI * j) if 0 < a < n_ else 0
            f_.E.location = (x * (1 - .3 * a / n_), y, h(x, y) + zz + .01)
            f_.E.rotation_euler = (-.5 * math.cos(PI * j) * (0 < a < n_), 0, PI)
            f_.set(leap=math.sin(PI * j) ** .6 if 0 < a < n_ else 0, breathe=lt * 6, squash=1 - .15 * math.sin(PI * seg(u, d - .12, d)))
        g = math.sin(lt * 2)
        q = ease(seg(u, .12, .26))
        z.location, z.rotation_euler = (1.5, .9, h(1.5, .9)), (0, 0, -.65)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (lerp(-.28, -.36, q), lerp(-.26, -.30, q), lerp(1.05, 1.72 + .02 * g, q), .0, .2), 1, yaw=-.15, pitch=.05, brows=.7, blink=lt - 1.6)
        cam((lerp(-1.1, .2, ease(u)), lerp(-2.4, -1.9, u), lerp(.55, 1.05, u)), (lerp(.0, .15, u), 1.2, lerp(.45, .62, u)), 22, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_list(S, T):
    """I wrote everything in my list: a cake, lanterns. The scroll at the wall, big as a door; at every word a box ticks itself, and beside it the thing jumps out of the paper: a small cake, a lantern."""
    Desk(desk=False, seed=8)
    b = X.burghi()
    E, TK = X.scroll(None, 2.6, 7, 0, .60)
    E.location, E.rotation_euler = (-.55, 1.0, 1.95), (0, 0, .10)
    CK = X.cake(s=.62)
    LA = X.Lanterns((-.15, .55, 1.15), (.0, .55, 1.15), 1, .0, .12, 3, 8)
    A.key(.95, (0, .3, 1.2))

    def anim(t, lt, u):
        for i, o in enumerate(TK[:2]):
            o.data.bevel_factor_end = max(.001, seg(u, .18 + .36 * i, .32 + .36 * i))
        g = math.sin(lt * 5)
        a, c = seg(u, .22, .42), seg(u, .58, .78)
        CK.location = (lerp(-.35, -1.18, a), lerp(.9, .15, a), lerp(1.7, .75, a) + .5 * math.sin(PI * a))
        CK.scale = (.62 * max(.01, ease(a)),) * 3
        for (E2, m_, L_, w_, p_) in LA.P:
            E2.scale = (max(.01, ease(c)),) * 3
            E2.location = (lerp(-.35, -.62, c), lerp(.9, .05, c), lerp(1.4, 1.10, c) + .4 * math.sin(PI * c))
        LA.set(t, c)
        bu(T, t, lt, b, .55, .55, -.35, look=(-.6, .1), wide=.5, brow=.9, tilt=.05 * g, arms=(1.9 + .10 * g, 1.2), blink=lt - 1.)
        cam((lerp(.7, -.15, ease(u)), lerp(-2.1, -1.85, u), lerp(1.1, 1.25, u)), (lerp(-.05, -.10, u), .6, lerp(1.22, 1.15, u)), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_band(S, T):
    """And a band. A beetle with a horn of birch bark, a snail with a drum on its shell, a cricket with a leaf violin practise on the window sill, all off the beat; the frog holds its ears... it has none that one can see."""
    Desk(desk=True, seed=9)
    F = X.Frog((.42, .05, .845), -.5, .50)
    bt = K.pbr("bd_b", (.045, .15, .075), .2, coat=1., col2=(.12, .10, .03), cscale=2)
    # beetle
    E1 = K.empty("bd", (-.38, .12, .845))
    K.prim("uv_sphere", "bd", bt, E1, loc=(0, 0, .13), scale=(.075, .06, .11), segments=36, ring_count=24)
    K.tube("bd", [(0, -.062, .22), (0, -.061, .04)], .003, X.INK(), E1)
    H1 = K.empty("bh", (0, -.02, .245), E1)
    K.prim("uv_sphere", "bd", X.INK(), H1, scale=(.045, .04, .036), segments=26, ring_count=18)
    for q in (-1, 1):
        K.prim("uv_sphere", "bd", X.CREAM(), H1, loc=(q * .022, -.030, .012), radius=.013, segments=16, ring_count=10)
        K.prim("uv_sphere", "bd", X.INK(), H1, loc=(q * .022, -.041, .012), radius=.006, segments=12, ring_count=8)
        K.tube("bd", [(q * .06, -.02, .16), (q * .09, -.08, .15), (q * .02, -.12, .20)], .007, X.INK(), E1)
        K.tube("bd", [(q * .04, 0, .06), (q * .06, -.02, .0)], .009, X.INK(), E1)
    HN = K.empty("hn", (0, -.055, .235), E1)
    V.lathe("bd", [(.006, 0), (.010, .06), (.022, .12), (.055, .165), (.050, .163), (.018, .12)], K.pbr("bd_h", (.70, .60, .38), .7, bump=.6, bscale=20), HN, n=40).rotation_euler.x = PI / 2 + .25
    # snail
    E2 = K.empty("sn", (-.05, .20, .845))
    sb = mat("bd_s", (.40, .31, .14), .4, coat=.6)
    K.tube("sn", [(-.13, 0, .02), (-.03, 0, .025), (.07, 0, .025), (.11, 0, .07), (.12, 0, .12)], .024, sb, E2, [.3, 1, 1.1, .9, .8])
    for i in range(3):
        K.prim("torus", "sn", mat("bd_t", (.44, .17, .035), .3, coat=.8), E2, loc=(-.02, 0, .085), rot=(PI / 2, 0, 0), major_radius=.046 - .016 * i, minor_radius=.026 - .006 * i, major_segments=40)
    for q in (-1, 1):
        K.tube("sn", [(.12, q * .008, .13), (.135, q * .022, .175)], .004, sb, E2)
        K.prim("uv_sphere", "sn", X.INK(), E2, loc=(.135, q * .022, .180), radius=.008, segments=12, ring_count=8)
    V.lathe("sn", [(0, 0), (.055, 0), (.058, .05), (0, .05)], X.RUST(), E2, n=40).location = (-.02, 0, .150)
    ST = [K.tube("sn", [(0, 0, 0), (0, 0, .11)], .004, X.CREAM(), None) for _ in range(2)]
    # cricket
    E3 = K.empty("cr", (.17, .02, .845))
    cg = K.pbr("bd_c", (.22, .34, .05), .4, coat=.5)
    K.prim("uv_sphere", "cr", cg, E3, loc=(0, .02, .14), rot=(.5, 0, 0), scale=(.034, .034, .09), segments=30, ring_count=20)
    K.prim("uv_sphere", "cr", cg, E3, loc=(0, -.03, .235), scale=(.034, .032, .038), segments=30, ring_count=20)
    for q in (-1, 1):
        K.prim("uv_sphere", "cr", X.INK(), E3, loc=(q * .024, -.045, .245), radius=.012, segments=14, ring_count=10)
        K.tube("cr", [(q * .012, -.04, .265), (q * .05, -.05, .36), (q * .10, -.02, .39)], .0022, cg, E3)
        K.tube("cr", [(q * .02, .03, .10), (q * .07, .06, .19), (q * .06, .03, .0)], .008, cg, E3)
    X.leaf(E3, (.035, -.07, .17), .055, 1, rot=(.3, -.6, .3))
    BW = K.tube("cr", [(-.09, 0, 0), (.09, 0, 0)], .003, X.WALN(), None)
    A.key(.9, (0, 0, 1.))

    def anim(t, lt, u):
        s = lt * 9
        E1.rotation_euler.y = .10 * math.sin(s * .5)
        HN.scale = (1 + .10 * max(0, math.sin(s)),) * 3
        E1.location.z = .845 + .015 * max(0, math.sin(s))
        E2.location.x = -.05 + .01 * math.sin(lt)
        for i, o in enumerate(ST):
            o.location, o.rotation_euler = (-.05 + (-.06 if i else .03), .20 - .05, 1.075 + .035 * max(0, math.sin(s * 1.3 + PI * i))), (.8, (-.5, .5)[i], 0)
        BW.location, BW.rotation_euler = (.20 + .04 * math.sin(s * .8), -.085, 1.03), (0, .5, .2)
        E3.rotation_euler.y = .08 * math.sin(s * .4 + 1)
        F.set(breathe=lt * 8, look=(.25 * math.sin(s * .5), .1), lid=.0 if math.sin(lt * 4) > -.6 else 1)
        cam((lerp(-.62, .30, ease(u)), lerp(-.95, -.78, u), lerp(1.05, 1.20, u)), (lerp(-.12, .06, u), .1, lerp(1.0, 1.01, u)), 28, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_winter(S, T):
    """And did you write how he spends the winter? Through the round window a single white flake falls; Ziad catches it on a finger and holds it before Burghi: it does not melt."""
    Desk(.8, seed=10)
    z = X.ziad((0, 0, 0), 0)
    b = X.burghi()
    E = K.empty("fk", (0, 0, 0))
    ic = K.pbr("fk_m", (.72, .86, .74), .1, coat=1., emit=(.5, .8, .6), es=.35)
    for i in range(6):
        a = i * PI / 3
        d = Vector((math.cos(a), 0, math.sin(a)))
        n_ = Vector((-d.z, 0, d.x))
        K.tube("fk", [(0, 0, 0), d * .075], .0045, ic, E, [1.2, .6])
        for f in (.035, .055):
            for q in (-1, 1):
                K.tube("fk", [d * f, d * (f + .016) + n_ * q * .020], .003, ic, E, [1, .5])
    A.key(.9, (-.1, .1, 1.2), warm=(1, .82, .56))

    def anim(t, lt, u):
        k = seg(u, .0, .38)
        g = math.sin(lt * 1.8)
        q = ease(seg(u, .10, .34))
        z.location, z.rotation_euler = (-.72, -.02, 0), (0, 0, .60)
        zi(T, t, z, (lerp(.26, .24, q), lerp(-.25, -.50, q), lerp(1.04, 1.34 + .008 * g, q), .0, .1), (-.25, -.25, 1.03, .2, .3), 1, yaw=.1, pitch=.05, brows=.6, blink=lt - 1.5)
        bpy.context.view_layer.update()
        p1 = z.matrix_world @ Vector((.24, -.555, 1.47))
        E.location = Vector((1.0, 2.0, 2.4)).lerp(p1, ease(k)) + Vector((.10 * math.sin(6 * k) * (1 - k), 0, 0))
        E.rotation_euler = (0, .7 * lt * (k < 1) + .5, 1.5 * (1 - k))
        bu(T, t, lt, b, .55, .80, -.35, look=(-.6, .15), wide=.6, brow=.9, tilt=-.06, arms=(1.0, 1.0), blink=lt - 1.1)
        cam((lerp(.85, .05, ease(u)), lerp(-1.65, -1.40, u), lerp(1.40, 1.44, u)), (lerp(.05, -.06, u), .2, lerp(1.32, 1.34, u)), 25, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_house(S, T):
    """He will sleep in a warm house, like everybody. Burghi draws it with chalk in the air... no, builds it from cake boxes: chimney with cotton smoke, a door with a bell, a tiny bed with a tiny lamp; very proud."""
    Desk(seed=11)
    b = X.burghi()
    HS = K.empty("hs", (-.12, .18, .845))
    pp, rf = K.pbr("hs_p", (.68, .56, .34), .8, bump=.3, bscale=30), X.RUST()
    for x, sx, y, sy in ((-.20, .006, 0, .14), (.20, .006, 0, .14), (0, .20, .14, .006)):
        K.prim("cube", "hs", pp, HS, loc=(x, y, .14), scale=(sx, sy, .14), size=2)
    for q in (-1, 1):
        K.prim("cube", "hs", rf, HS, loc=(q * .115, 0, .355), rot=(0, q * .72, 0), scale=(.165, .17, .010), size=2, bevel=.006)
    K.prim("cube", "hs", pp, HS, loc=(.10, .05, .44), scale=(.026, .026, .075), size=2)
    SM = [K.prim("uv_sphere", "hs", K.pbr("hs_s", (.80, .78, .64), 1., bump=1., bscale=30), HS, segments=24, ring_count=16) for _ in range(4)]
    K.prim("cube", "hs", X.WALN(), HS, loc=(-.03, .02, .045), scale=(.12, .06, .022), size=2, bevel=.008)
    K.prim("cube", "hs", mat("hs_q", (.05, .26, .15), .9), HS, loc=(.0, .02, .078), scale=(.09, .058, .014), size=2, bevel=.012)
    K.prim("uv_sphere", "hs", X.CREAM(), HS, loc=(-.115, .02, .088), scale=(.030, .045, .018), segments=20, ring_count=12)
    K.prim("uv_sphere", "hs", X.AMB(1.4), HS, loc=(.135, .05, .17), radius=.022, segments=20, ring_count=12)
    K.light("POINT", (.02, .10, 1.06), 3.2, (1, .62, .24), .03)
    F = X.Frog((-.52, -.02, .845), 1.1, .42)
    A.key(.85, (0, .1, 1.1))

    def anim(t, lt, u):
        g = math.sin(lt * 3)
        for i, o in enumerate(SM):
            f = (lt * .35 + i / 4) % 1
            o.location, o.scale = (.10 + .05 * f, .05, .53 + .28 * f), (.022 + .035 * f,) * 3
        F.set(breathe=lt * 5, look=(.25, lerp(-.1, .15, seg(u, .5, .6))))
        bu(T, t, lt, b, .40, .98, -.30, look=(-.45, -.35), wide=.4, brow=.9, tilt=.07 * g, arms=(1.45 + .08 * g, 1.45 - .08 * g), blink=lt - 1.2)
        cam((lerp(-.95, .10, ease(u)), lerp(-1.35, -1.05, u), lerp(1.12, 1.25, u)), (lerp(-.05, .06, u), .25, lerp(1.08, 1.12, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_nohouse(S, T):
    """He has no house. The frog hops past the paper house without a look, out of the round door into the blue evening; the bell of the little house rings alone; Burghi's face; first wind blows out its lamp."""
    Desk(.55, seed=12)
    b = X.burghi()
    z = X.ziad((0, 0, 0), 0)
    F = X.Frog((0, 0, 0), .2, .62)
    A.key(.7, (0, .3, 1.), warm=(1, .84, .60), cool=(.35, 1, .8))
    LV = [X.leaf(None, (0, 0, 0), .08, (0, 1, 4)[i % 3], seed=i) for i in range(8)]

    def anim(t, lt, u):
        a = seg(u, .05, .85) * 3
        j = a % 1 if a < 3 else 1
        F.E.location = (lerp(-.10, .10, a / 3), lerp(-.15, -2.0, (int(a) + ease(j)) / 3), .02 + .30 * math.sin(PI * j) * (0 < a < 3))
        F.E.rotation_euler.z = 0
        F.set(leap=math.sin(PI * j) ** .6 if 0 < a < 3 else 0, breathe=lt * 5)
        g = math.sin(lt * 1.7)
        z.location, z.rotation_euler = (-.75, .15, 0), (0, 0, .35)
        zi(T, t, z, (.26, -.26, 1.04 + .01 * g, .2, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.05, pitch=.14, brows=.3, blink=lt - 1.3)
        bu(T, t, lt, b, .72, .95, -.25, look=(-.25, -.45), wide=.7, brow=1, tilt=.10, arms=(.8, .8), blink=lt - 1.)
        for i, o in enumerate(LV):
            f = (lt * .5 + i / 8) % 1
            o.location = (lerp(-2.2, 2.4, f), .1 + .3 * math.sin(i * 2.), .5 + .9 * abs(math.sin(i * 1.7)) + .15 * math.sin(9 * f + i))
            o.rotation_euler = (7 * f + i, 5 * f, i)
        cam((lerp(.5, -.12, ease(u)), lerp(-2.7, -3.1, u), lerp(.42, .30, u)), (lerp(.0, .02, u), .2, lerp(.80, .72, u)), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim
