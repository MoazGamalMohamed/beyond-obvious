"""FILM 16, scene 7: the secret ears.

Lines: 0 B and how did they hear him in a sea of this size? | 1 Z with secret ears that sleep on the floor of the sea | 2 B and who put them there? | 3 Z the American navy, in order to hear the submarines | 4 B they are very much afraid of submarines! | 5 Z then they opened the door for the scientists |
6 B and instead of the spies... they heard a song! | 7 Z a scientist whose name was William Watkins followed it for twelve years | 8 B twelve years he listens to the same caller?! | 9 Z yes; and he died and did not know who he was | 10 B then we shall go on with the call
"""
import math
import random

try:
    import bpy
    import cast as C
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
SOURCES = [(1, 9, "Woods Hole 2005")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_horn)), dict(t0=w(1) - .3, f=live(s_ears)), dict(t0=w(2) - .3, f=live(s_clean)), dict(t0=w(3) - .3, f=live(s_turn)), dict(t0=w(4) - .3, f=live(s_caps)), dict(t0=w(5) - .3, f=live(s_door)), dict(t0=w(6) - .3, f=live(s_spy)),
            dict(t0=w(7) - .3, f=live(s_desk)), dict(t0=w(8) - .3, f=live(s_beard)), dict(t0=w(9) - .3, f=live(s_chair)), dict(t0=w(10) - .3, f=live(s_goon))]


class Ear:
    """An ear of steel, 1 high, on a stalk; opens to -y. E turns it (z), sleep(k) folds it down."""

    def __init__(self, loc=(0, 0, 0), s=1., rot=0.):
        B = self.B = K.empty("ear", loc)
        B.scale = (s,) * 3
        m = K.pbr("earm", (.42, .46, .36), .34, .75, coat=.5, bump=.35, bscale=9, col2=(.30, .20, .09), cscale=2.2)
        dk = R.mat("eard", (.040, .060, .040), .5, .4)
        V.lathe("ea", [(.30, 0), (.30, .05), (.12, .10), (.07, .20), (.07, .42)], m, B, n=50)
        J = self.J = K.empty("eaj", (0, 0, .42), B)
        E = self.E = K.empty("eae", (0, 0, 0), J)
        E.rotation_euler.z = rot
        P = []
        for i in range(60):
            a = lerp(-2.0, 3.5, i / 59)
            r = lerp(.40, .10, (i / 59) ** 2.2)
            P.append((.92 * r * math.cos(a), -.10 - .10 * (i / 59), .56 + 1.12 * r * math.sin(a)))
        K.tube("ea", P, .060, m, E, [1.1] * 40 + [lerp(1.1, .4, i / 19) for i in range(20)])
        V.lathe("ea", [(0, .16), (.10, .14), (.24, .06), (.36, -.04), (.40, -.10), (.38, -.10), (.23, .02), (.09, .10), (0, .12)], m, E, n=60, sx=.92, sy=1.12).rotation_euler = (PI / 2, 0, 0)
        E.children[-1].location = (0, .02, .56)
        K.prim("uv_sphere", "ea", m, E, loc=(-.02, -.10, .10), scale=(.13, .07, .14), segments=36, ring_count=20)
        K.prim("uv_sphere", "ea", dk, E, loc=(-.05, -.085, .50), scale=(.075, .03, .095), segments=30, ring_count=18)
        K.tube("ea", [(.16, -.14, .78), (.02, -.13, .74), (-.10, -.12, .62)], .035, m, E)
        self.lamp = K.pbr("eal", (.5, .3, .05), .3, emit=(1, .50, .06), es=.2)
        K.prim("uv_sphere", "ea", self.lamp, B, loc=(0, -.13, .16), radius=.035, segments=18, ring_count=12)
        self.le = self.lamp.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]

    def sleep(self, k):
        self.J.rotation_euler.x = -1.05 * k


def seabed(k=1., look="jade"):
    tk = D.deep(k, look, 240, ((-9, 9), (-4, 14), (0, 7)))
    K.terrain("bed", R.mat("bed", (.20, .20, .10), .95, bump=.5, bscale=3, col2=(.10, .14, .07), cscale=.6), (70, 60), 170, lambda x, y: .55 * K.fbm(x * .16, y * .16, 5, 5) * min(1, math.hypot(x, y - 1) * .14) + .02 * math.sin(y * 5 + x), None).location = (0, 14, 0)
    return tk


def s_horn(S, T):
    """And how did they hear him in a sea of this size? On the balcony of the lighthouse Burghi has a horn of brass as big as a boat at his ear and points it at the whole night sea, left, right."""
    D.nightsky()
    SE = D.Sea(.4, x=70, y1=80)
    b = D.burghi()
    HO = K.empty("hor", (0, 0, 0))
    V.lathe("ho", [(.035, 0), (.05, .30), (.09, .70), (.18, 1.15), (.36, 1.55), (.62, 1.80), (.64, 1.79), (.36, 1.51), (.16, 1.12), (.07, .70), (.03, .30)], D.BRASS(), HO, n=80)
    K.prim("cylinder", "bal", D.WOOD(), None, loc=(0, 0, 5.94), radius=1.5, depth=.12, vertices=90)
    for i in range(22):
        a = 2 * PI * i / 22
        K.tube("bal", [(1.42 * math.cos(a), 1.42 * math.sin(a), 6.0), (1.42 * math.cos(a), 1.42 * math.sin(a), 6.55)], .018, D.BRASS())
    K.prim("torus", "bal", D.BRASS(), None, loc=(0, 0, 6.56), major_radius=1.42, minor_radius=.030, major_segments=120)
    D.key(1.6, (0, 0, 7.0))

    def anim(t, lt, u):
        SE.tick(t)
        r = .55 * math.sin(lt * 1.5)
        bu(T, t, lt, b, .35, -.10, -.55 + .3 * r, z=6.0, look=(-.8, .1), wide=.6, brow=.4, tilt=.08, arms=(1.8, 1.4), blink=lt - 1.2)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_head"].matrix_world @ Vector((-.42, -.05, .22))
        HO.location = p
        HO.rotation_euler = Vector((-1.0, .75 + r, .10 + .06 * math.sin(lt * 2))).to_track_quat("Z", "Y").to_euler()
        cam((lerp(2.7, 1.8, ease(u)), lerp(-3.3, -4.2, u), lerp(7.2, 8.3, u)), (lerp(-.4, -.8, u), .9, lerp(6.95, 6.7, u)), lerp(27, 24, u), roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_ears(S, T):
    """With secret ears that sleep on the floor of the sea. Down on the ground stand ears of steel as tall as a man, folded forward, asleep, small bubbles rise from them; the last one lifts its head and turns."""
    tk = seabed(1.05)
    q = random.Random(3)
    EA = [Ear((x, y, .02), s, r) for x, y, s, r in ((-.2, .8, 1.5, .1), (-3.0, 2.6, 1.5, .4), (2.7, 2.8, 1.5, -.3), (-1.2, 5.4, 1.5, .1), (4.8, 6.2, 1.5, -.4), (-5.2, 6.8, 1.5, .3), (1.6, 8.8, 1.5, 0))]
    cb = D.BLACK()
    for e in EA:
        x, y = e.B.location.x, e.B.location.y
        K.tube("cab", [(x, y, .05), (x + .8, y + 1.2, .06), (x * .5 + .4, y + 3.4, .05), (.6, 14, .1), (0, 24, .3)], .045, cb)
    K.light("AREA", (-3.4, -3.8, 4), 330, (1, .82, .48), 1.8, (0, 1, .8)).visible_glossy = False
    K.light("AREA", (5, 1, 6), 700, (.42, 1, .70), 3, (0, 3, .8)).visible_glossy = False
    BB = W.Dots(60, (1, .86, .55), .5, "bub")

    def anim(t, lt, u):
        tk(t)
        w = ease(seg(u, .48, .70))
        for i, e in enumerate(EA):
            e.sleep(.92 + .06 * math.sin(lt * 1.8 + i * 1.3) if i else (1 - w) * .92 + (1 - w) * .06 * math.sin(lt * 1.8))
        e = EA[0]
        e.E.rotation_euler.z = .1 + .7 * math.sin(max(0, u - .66) * 9)
        e.le.default_value = .2 + 2.2 * w
        ps, rs = [], []
        for i in range(60):
            b = EA[i % 7].B.location
            f = (lt * .32 + i * .173) % 1
            ps.append((b.x + .06 * math.sin(f * 14 + i), b.y - 1.05 * (1 - (w if i % 7 == 0 else 0)), .75 + 2.2 * f))
            rs.append((.014 + .03 * f) * (1 - f ** 4) * (1 - (w if i % 7 == 0 else 0)))
        BB.set(ps, rs)
        cam((lerp(-2.6, .9, ease(u)), lerp(-4.4, -3.2, u), lerp(2.6, 1.0, u)), (lerp(.4, -.1, u), 1.6, lerp(.7, 1.0, u)), 26, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_clean(S, T):
    """And who put them there? Burghi in a diver's glass helmet stands on a ladder and cleans one of the steel ears with a cotton bud as long as an oar."""
    tk = seabed(1.05, "green")
    e = Ear((.55, .7, .02), 2.0, -.35)
    b = D.burghi()
    GH = K.prim("uv_sphere", "hel", K.pbr("hel", (.7, 1, .85), .03, coat=1., alpha=.09), None, radius=.62, segments=70, ring_count=40)
    GH.visible_shadow = False
    CO = K.prim("torus", "hel", D.BRASS(), None, major_radius=.36, minor_radius=.05, major_segments=70)
    SW = K.empty("swa", (0, 0, 0))
    K.tube("sw", [(0, 0, -.75), (0, 0, .75)], .020, D.CREAM(), SW)
    for s in (-1, 1):
        K.prim("uv_sphere", "sw", R.mat("cot", (.86, .80, .62), 1., bump=.6, bscale=20, sss=.2), SW, loc=(0, 0, s * .80), scale=(.085, .085, .15), segments=30, ring_count=20)
    for x in (-.24, .24):
        K.tube("lad", [(-.62 + x, .15, 0), (-.62 + x, .25, 1.0)], .026, D.WOOD())
    for i in range(4):
        K.tube("lad", [(-.86, .17 + .03 * i, .2 + .24 * i), (-.38, .17 + .03 * i, .2 + .24 * i)], .020, D.WOOD())
    D.key(2.0, (0, .4, 1.3))
    BB = W.Dots(30, (1, .9, .62), .5, "bub")

    def anim(t, lt, u):
        tk(t)
        s = math.sin(lt * 7)
        bu(T, t, lt, b, -.62, .22, .55, z=.98, look=(.5, -.1), wide=.6, brow=.2, tilt=.05 * s, arms=(1.55 + .15 * s, 1.75 + .15 * s), blink=lt - 1.)
        bpy.context.view_layer.update()
        GH.location = bpy.data.objects["b_head"].matrix_world @ Vector((0, 0, .20))
        CO.location = GH.location - Vector((0, 0, .50))
        e.E.rotation_euler.z = -.35 + .03 * s
        SW.location, SW.rotation_euler = (.06 + .07 * s, -.12, 1.78 + .03 * math.cos(lt * 7)), Vector((.9, .55, .12)).to_track_quat("Z", "Y").to_euler()
        BB.set([(-.55 + .2 * math.sin(i * 2.2), .2, 2.55 + 1.6 * ((lt * .5 + i / 30) % 1)) for i in range(30)], .016)
        cam((lerp(-1.6, .6, ease(u)), lerp(-3.7, -3.2, u), lerp(1.4, 2.0, u)), (-.05, .4, 1.62), 27, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_turn(S, T):
    """The American navy, in order to hear the submarines. Over the field of ears glides the long dark body of a submarine; one after the other all the steel ears wake, turn, and follow it like flowers the sun."""
    import f1603_hunt as F3
    tk = seabed(.95, "green")
    EA = [Ear((-6 + 2.4 * (i % 6) + .6 * (i // 6), 2.2 + 2.9 * (i // 6), .02), 1.25, 0) for i in range(18)]
    E, P = F3.sub(None, 5.2, False)
    K.light("AREA", (0, 3, 13), 2600, (.62, 1, .72), 5, (0, 6, 0)).visible_glossy = False
    K.light("AREA", (-6, -4, 4), 520, (1, .78, .42), 2.4, (0, 4, 1)).visible_glossy = False

    def anim(t, lt, u):
        tk(t)
        x = lerp(7.5, -4.5, u)
        E.location, E.rotation_euler = (x, 6.6, 4.3 + .1 * math.sin(lt)), (0, .02, .10)
        for i, e in enumerate(EA):
            b = e.B.location
            k = ease(seg(u, .02 + .05 * (5 - i % 6), .16 + .05 * (5 - i % 6)))
            e.sleep((1 - k) * .92 - .25 * k)
            a = math.atan2(6.6 - b.y, x - b.x) + PI / 2
            a = (a + PI) % (2 * PI) - PI
            e.E.rotation_euler.z = a * k
            e.le.default_value = .1 + 2.2 * k
        cam((lerp(3.4, -2.2, ease(u)), lerp(-3.8, -3.0, u), lerp(1.3, 2.4, u)), (lerp(1.2, -.6, u), 5.4, lerp(2.0, 2.2, u)), 23, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_caps(S, T):
    """They are very much afraid of submarines! A long table; behind its edge a row of officers' caps, under each a pair of eyes, all trembling; over the table top rattles a wind-up submarine a hand long; the eyes go with it; in the middle Burghi, cap on, not afraid."""
    import f1603_hunt as F3
    tk = D.studio(seed=8, sign=False, bench=False)
    K.prim("cube", "tb", D.WOOD(), None, loc=(0, .10, .86), scale=(1.5, .36, .04), size=2, bevel=.015)
    K.prim("cube", "tb", D.WOOD(), None, loc=(0, .38, .42), scale=(1.45, .03, .42), size=2)
    cp, wh = R.mat("cpg", (.045, .13, .075), .7, bump=.2, bscale=40), R.mat("cpw", (.72, .62, .38), .7)

    def cap(par, s=1.):
        E = K.empty("cap", (0, 0, 0), par)
        E.scale = (s,) * 3
        V.lathe("cp", [(.17, 0), (.175, .07), (.25, .13), (.26, .15), (.20, .18), (0, .19)], cp, E, n=60)
        K.prim("torus", "cp", D.BRASS(), E, loc=(0, 0, .055), major_radius=.176, minor_radius=.010, major_segments=60)
        K.prim("uv_sphere", "cp", D.BLACK(), E, loc=(0, -.16, .005), rot=(.35, 0, 0), scale=(.15, .10, .012), segments=40, ring_count=12)
        K.prim("uv_sphere", "cp", D.BRASS(), E, loc=(0, -.235, .11), scale=(.030, .012, .036), segments=20, ring_count=12)
        return E
    CP = []
    for i, x in enumerate((-1.22, -.82, -.44, .44, .82, 1.22)):
        g = K.empty("off", (x, .62, 1.02))
        cap(g).location = (0, 0, .09)
        ey = []
        for s in (-1, 1):
            K.prim("uv_sphere", "oe", R.mat("r_ww", (.86, .80, .62), .15, coat=1.), g, loc=(s * .066, -.12, .03), radius=.060, segments=30, ring_count=18)
            ey.append(K.prim("uv_sphere", "oe", D.BLACK(), g, loc=(s * .066, -.17, .03), radius=.022, segments=20, ring_count=12))
        CP.append((g, x, ey))
    b = D.burghi()
    cap(bpy.data.objects["b_head"], 1.55).location = (0, -.02, .40)
    for o in bpy.data.objects["rhp"].children_recursive:
        o.hide_render = o.name.startswith("hpb")
    E, P = F3.sub(None, .34, False)
    KY = K.empty("ky", (.20, 0, .20), E)
    K.prim("cylinder", "ky", D.BRASS(), KY, loc=(0, 0, .06), radius=.02, depth=.16, vertices=16)
    for y in (-1, 1):
        K.prim("torus", "ky", D.BRASS(), KY, loc=(0, y * .08, .20), rot=(0, PI / 2, 0), major_radius=.075, minor_radius=.022, major_segments=30)

    def anim(t, lt, u):
        tk(t)
        x = lerp(1.25, -1.15, u)
        E.location, E.rotation_euler = (x, -.02 + .04 * math.sin(lt * 5), .97 + .006 * math.sin(lt * 50)), (0, 0, .10 * math.sin(lt * 5))
        KY.rotation_euler.z = lt * 12
        for i, (g, gx, ey) in enumerate(CP):
            d = math.exp(-abs(x - gx) * 1.6)
            g.location = (gx + .010 * math.sin(lt * 52 + i), .62, 1.02 - .10 * d + .006 * math.sin(lt * 61 + i * 2))
            for k, p in enumerate(ey):
                p.location.x = (-1 if k == 0 else 1) * .066 + .028 * max(-1, min(1, (x - gx) * 1.5))
        bu(T, t, lt, b, 0, .72, 0, z=.02, look=(max(-1, min(1, x * 1.2)), -.6), wide=.3, brow=.2, nod=.08, arms=(1.0, 1.0), blink=lt - 1.)
        cam((lerp(.8, -.7, ease(u)), lerp(-2.5, -2.1, u), lerp(1.45, 1.25, u)), (0, .3, 1.16), 27, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_door(S, T):
    """Then they opened the door for the scientists. Dark; a round steel door as high as a house, its wheel turns, the bolts jump back; it swings open, gold light falls out over the floor, and in it, small, a figure with a notebook: Ziad."""
    K.world((.012, .022, .015), 1)
    K.prim("cube", "fl", R.mat("dfl", (.10, .13, .08), .35, .2, coat=.5), None, loc=(0, 0, -.05), scale=(9, 9, .05), size=2)
    wl = R.mat("dwl", (.10, .16, .10), .8, bump=.3, bscale=3)
    n = 80
    v, f = [], []
    for r, y in ((1.62, 2.0), (9, 2.0)):
        v += [(r * math.cos(2 * PI * i / n), y, 1.75 + r * math.sin(2 * PI * i / n)) for i in range(n)]
    K.mesh("dw", v, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], wl, None)
    K.prim("torus", "dw", D.STEEL(), None, loc=(0, 1.98, 1.75), rot=(PI / 2, 0, 0), major_radius=1.66, minor_radius=.13, major_segments=100)
    H_.gradient((0, 7, 1.7), (12, 8), [(0, (.40, .20, .03)), (.5, (.95, .56, .10)), (1, (.55, .30, .05))], 1.2)
    K.light("AREA", (0, 5.0, 2.6), 900, (1, .66, .22), 2.0, (0, 0, .2)).visible_glossy = False
    K.light("AREA", (-3, -3.5, 4), 230, (.42, 1, .70), 2, (0, 1.6, 1.6)).visible_glossy = False
    K.light("AREA", (3.6, -3, 2.6), 120, (1, .76, .44), 1.4, (0, 1.6, 1.6)).visible_glossy = False
    HI = K.empty("hng", (-1.62, 1.90, 1.75))
    DO = K.empty("doo", (1.62, 0, 0), HI)
    K.prim("cylinder", "do", D.STEEL(), DO, rot=(PI / 2, 0, 0), radius=1.58, depth=.34, vertices=120, bevel=.05)
    K.prim("torus", "do", D.BRASS(), DO, loc=(0, -.18, 0), rot=(PI / 2, 0, 0), major_radius=1.25, minor_radius=.05, major_segments=100)
    WH = K.empty("whl", (0, -.32, 0), DO)
    K.prim("torus", "do", D.BRASS(), WH, rot=(PI / 2, 0, 0), major_radius=.50, minor_radius=.050, major_segments=80)
    for i in range(5):
        a = i * 2 * PI / 5
        K.tube("do", [(0, 0, 0), (.68 * math.cos(a), 0, .68 * math.sin(a))], .036, D.BRASS(), WH)
        K.prim("uv_sphere", "do", D.REDB(), WH, loc=(.70 * math.cos(a), 0, .70 * math.sin(a)), radius=.065, segments=24, ring_count=14)
    BO = []
    for i in range(10):
        a = 2 * PI * i / 10 + .3
        o = K.prim("cylinder", "do", D.BRASS(), DO, loc=(1.4 * math.cos(a), -.22, 1.4 * math.sin(a)), rot=(0, PI / 2 - a, 0), radius=.07, depth=.34, vertices=24, bevel=.01)
        BO.append((o, a))
    z = D.ziad((.35, 3.3, .02), .2)

    def anim(t, lt, u):
        WH.rotation_euler.y = 5 * ease(seg(u, 0, .32))
        k = ease(seg(u, .30, .38))
        for o, a in BO:
            r = 1.48 - .30 * k
            o.location = (r * math.cos(a), -.22, r * math.sin(a))
        HI.rotation_euler.z = -1.95 * ease(seg(u, .36, .88))
        zi(T, t, z, None, None, 1., brows=.4, blink=lt - 2.4)
        z.location.y = lerp(3.6, 2.5, ease(seg(u, .5, 1)))
        cam((lerp(1.9, .6, ease(u)), lerp(-4.8, -4.0, u), lerp(1.0, 1.5, u)), (lerp(0, .15, u), 1.8, lerp(1.7, 1.45, u)), 24, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_spy(S, T):
    """And instead of the spies... they heard a song! Burghi as a spy in hat and high collar listens at a tape machine as big as an oven; out of the reels, instead of a secret, comes the gold ribbon, takes him by the claw and dances once round him."""
    tk = D.studio(seed=8, sign=False, bench=False)
    M = K.empty("tap", (.85, .75, 1.05))
    K.prim("cube", "tm", D.WOOD(), M, scale=(.62, .26, .78), size=2, bevel=.04)
    K.prim("cube", "tm", D.STEEL(), M, loc=(0, -.26, .05), scale=(.55, .02, .68), size=2, bevel=.01)
    RE = []
    for s in (-1, 1):
        e = K.empty("ree", (s * .28, -.32, .34), M)
        for y in (-.03, .03):
            K.prim("torus", "re", D.BRASS(), e, loc=(0, y, 0), rot=(PI / 2, 0, 0), major_radius=.225, minor_radius=.014, major_segments=60)
        K.prim("cylinder", "re", D.LEATH(), e, rot=(PI / 2, 0, 0), radius=.17, depth=.04, vertices=60)
        for i in range(3):
            a = i * 2 * PI / 3
            K.tube("re", [(.05 * math.cos(a), -.03, .05 * math.sin(a)), (.225 * math.cos(a), -.03, .225 * math.sin(a))], .020, D.BRASS(), e)
        RE.append(e)
    for i in range(3):
        D.Dial((.85 - .30 + .30 * i, .45, .72), .10)
    b = D.burghi()
    H = bpy.data.objects["b_head"]
    fe = R.mat("fel", (.28, .20, .09), .9, bump=.3, bscale=40)
    V.lathe("ht", [(.52, .0), (.53, .02), (.30, .05), (.29, .24), (.20, .32), (.05, .28), (0, .29)], fe, H, n=60, sy=.92).location = (0, 0, .40)
    K.prim("torus", "ht", D.BLACK(), H, loc=(0, 0, .48), major_radius=.295, minor_radius=.030, major_segments=60).scale.y = .92
    VO = D.Voice(300)
    a = np.linspace(0, 1, 200)

    def anim(t, lt, u):
        tk(t, .2, .5)
        for s, e in zip((1, .8), RE):
            e.rotation_euler.y = lt * 4 * s
        k = ease(seg(u, .18, .8))
        sp = lt * 2.6
        bu(T, t, lt, b, -.35, .35, .25 + .5 * math.sin(lt * 1.8) * k, z=.02 + .05 * abs(math.sin(lt * 5)) * k, look=(lerp(.8, .2, k), .3 * k), wide=lerp(.1, 1., k), brow=lerp(-.6, .9, k), tilt=.14 * math.sin(lt * 3) * k, arms=(1.1 + 1.3 * k, 1.3 + 1.0 * k), blink=lt - .7)
        h = a * 1.12 * k
        an = -.3 - h * 7.2 + sp * .2
        r = np.interp(h, (0, .12, .3, 1.12), (1.15, .85, .68, .62))
        P = np.column_stack([-.35 + r * np.cos(an) * 1.0, .35 + r * np.sin(an) * .85, np.interp(h, (0, .2, 1.12), (1.38, 1.25, 1.85)) + .10 * np.sin(h * 9 + lt * 3)])
        s0 = np.array([.85, .42, 1.38])
        w = np.clip(1 - h / .16, 0, 1)[:, None]
        P = P * (1 - w) + s0 * w
        VO.set(P, t, .035, .020, 1. if k > .01 else 0., 30, 8)
        cam((lerp(.9, -.6, ease(u)), lerp(-2.9, -2.6, u), lerp(1.3, 1.6, u)), (.12, .3, 1.24), 27, roll=lerp(.05, -.06, u))
        return {}
    return anim


def office(k=1.):
    """A quiet office by a window: desk, lamp, headphones on a stand, a chair, reels. Returns dict of parts."""
    K.world((.040, .034, .018), 1)
    wl = R.mat("owl", (.14, .22, .11), .9, bump=.15, bscale=4)
    K.prim("cube", "ow", D.WOOD(), None, loc=(0, 1, -.05), scale=(4, 4, .05), size=2)
    for x, z, sx, sz in ((-2.4, 1.6, 1.55, 1.7), (2.55, 1.6, 1.4, 1.7), (.15, .48, 1.1, .58), (.15, 3.0, 1.1, .42)):
        K.prim("cube", "ow", wl, None, loc=(x, 2.2, z), scale=(sx, .06, sz), size=2)
    for x, z, sx, sz in ((-.85, 1.82, .05, .80), (1.15, 1.82, .05, .80), (.15, 1.05, 1.05, .05), (.15, 2.60, 1.05, .05), (.15, 1.82, .025, .78), (.15, 1.82, 1.0, .022)):
        K.prim("cube", "ow", D.CREAM(), None, loc=(x, 2.12, z), scale=(sx, .05, sz), size=2, bevel=.01)
    K.prim("cube", "od", D.WOOD(), None, loc=(.1, .95, .78), scale=(1.15, .45, .035), size=2, bevel=.015)
    for x in (-.95, 1.15):
        K.prim("cube", "od", D.WOOD(), None, loc=(x, .95, .38), scale=(.05, .40, .38), size=2, bevel=.01)
    LA = K.empty("ola", (-.72, 1.05, .815))
    V.lathe("ol", [(.11, 0), (.11, .02), (.02, .04), (.016, .38)], D.BRASS(), LA, n=40)
    V.lathe("ol", [(.05, .50), (.17, .34), (.175, .33), (.05, .48)], R.mat("osh", (.05, .30, .14), .35, coat=.8), LA, n=50)
    bm = K.pbr("obu", (.9, .6, .25), .4, emit=(1, .58, .16), es=2.)
    K.prim("uv_sphere", "ol", bm, LA, loc=(0, 0, .36), radius=.045, segments=20, ring_count=12)
    l = K.light("POINT", (-.72, 1.0, 1.10), 26 * k, (1, .64, .26), .06)
    l.visible_glossy = False
    CH = K.empty("och", (.25, .20, 0))
    K.prim("cube", "oc", D.LEATH(), CH, loc=(0, 0, .48), scale=(.24, .22, .045), size=2, bevel=.03)
    K.prim("cube", "oc", D.LEATH(), CH, loc=(0, -.22, .85), rot=(.12, 0, 0), scale=(.23, .035, .26), size=2, bevel=.03)
    for x in (-.2, .2):
        for y in (-.18, .18):
            K.tube("oc", [(x * .9, y * .9, .46), (x * 1.1, y * 1.1, 0)], .020, D.WOOD(), CH)
    HP = K.empty("ohp", (.30, .80, .815))
    K.tube("oh", [(.12 * math.cos(a), 0, .12 + .13 * math.sin(a)) for a in np.linspace(-.25, PI + .25, 24)], .011, D.BLACK(), HP)
    hg = K.pbr("ohg", (.25, .12, .03), .5, emit=(1, .46, .05), es=0.)
    for s in (-1, 1):
        K.prim("cylinder", "oh", D.LEATH(), HP, loc=(s * .115, 0, .085), rot=(0, PI / 2, 0), radius=.060, depth=.045, vertices=40, bevel=.012)
        K.prim("cylinder", "oh", hg, HP, loc=(s * .088, 0, .085), rot=(0, PI / 2, 0), radius=.038, depth=.012, vertices=30)
    K.light("AREA", (2.2, -2.2, 2.4), 34 * k, (.45, 1, .68), 1.5, (0, .8, .9)).visible_glossy = False
    return dict(l=l, bulb=bm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], hp=HP, hg=hg.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], ch=CH, la=LA)


def reel(par, loc, r=.15, col=None):
    e = K.empty("rl", loc, par)
    K.prim("cylinder", "rl", col or D.LEATH(), e, radius=r * .92, depth=.022, vertices=40)
    for z in (-.014, .014):
        K.prim("torus", "rl", D.BRASS(), e, loc=(0, 0, z), major_radius=r, minor_radius=.007, major_segments=40)
    K.prim("cylinder", "rl", D.BRASS(), e, radius=r * .25, depth=.034, vertices=30)
    return e


def s_desk(S, T):
    """William Watkins followed it for twelve years. A desk at a window, a lamp, headphones that glow gold when the call comes; outside twelve winters go by, snow and sun and snow; on the desk the pile of tapes grows, one for each year. We see no man, only his work."""
    O = office()
    RL = [reel(None, (.78, .88, .83 + .036 * i), .16, R.mat("rt%d" % (i % 3), ((.20, .10, .04), (.07, .20, .09), (.45, .26, .05))[i % 3], .6)) for i in range(12)]
    sm = K.pbr("osk", (0, 0, 0), 1., emit=(1, 1, 1), es=1.)
    se = sm.node_tree.nodes["Principled BSDF"].inputs["Emission Color"]
    K.prim("cube", "osk", sm, None, loc=(.15, 9, 3), scale=(9, .05, 6), size=2)
    hl = K.pbr("ohl", (.1, .2, .06), 1.)
    hc = hl.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
    K.prim("uv_sphere", "ohl", hl, None, loc=(2.0, 7.4, -.9), scale=(5, 1, 2.4), segments=60, ring_count=30)
    TR = K.empty("otr", (-.35, 5.2, .2))
    K.tube("ot", [(0, 0, 0), (0, 0, 1.0), (.05, 0, 1.6)], .07, D.WOOD(), TR)
    lf = [L.blob(TR, (x, 0, z), r, hl, i, .8, .4, 3) for i, (x, z, r) in enumerate(((0, 1.9, .5), (-.4, 1.55, .38), (.42, 1.5, .36)))]
    SN = W.Dots(160, (.95, 1, .85), .7, "sno")
    q = np.random.default_rng(2)
    A = q.random((160, 3))
    K.light("AREA", (.15, 3.4, 2.4), 60, (.9, 1, .75), 1.3, (.1, .6, .8)).visible_glossy = False
    SK = [np.array(c) for c in ((.25, .42, .32), (.75, .48, .14), (.30, .50, .30))]
    HC = [np.array(c) for c in ((.72, .78, .62), (.10, .30, .06), (.46, .22, .03))]
    VO = D.Voice(120)
    a = np.linspace(0, 1, 80)

    def anim(t, lt, u):
        y = 12 * min(.999, u * 1.04)
        f = y % 1
        i = int(f * 3)
        g = ease(min(1, (f * 3 % 1) * 1.6))
        c = SK[i - 1] * (1 - g) + SK[i] * g
        se.default_value = (*c, 1)
        c = HC[i - 1] * (1 - g) + HC[i] * g
        hc.default_value = (*c, 1)
        ft = (lt * .5 + A[:, 2]) % 1
        sn = 1 if i == 0 else max(0, 1 - g * 2) if i == 1 else g ** 3
        SN.set(np.column_stack([lerp(-2.6, 2.6, A[:, 0]), 3 + 2 * A[:, 1], 3.4 - 3.4 * ft]), .018 * sn)
        for k, r in enumerate(RL):
            d = y - k - .25
            r.location.z = .83 + .036 * k + (0 if d > .35 else 1.4 * (1 - max(0, d) / .35) ** 2) + (0 if d > 0 else 20)
        w = max(0, math.sin(lt * 5))
        O["hg"].default_value = .3 + 2.2 * w
        VO.set(np.column_stack([.30 + .02 * np.sin(a * 5 + lt), .80 + 0 * a, .90 + .55 * a]), t, .025, .010, lambda q_: w * (1 - q_), 16, 9)
        O["la"].rotation_euler.z = 0
        cam((lerp(-1.3, .45, ease(u)), lerp(-1.7, -1.1, u), lerp(1.75, 1.35, u)), (.12, 1.1, lerp(1.10, 1.14, u)), 27, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_beard(S, T):
    """Twelve years he listens to the same caller?! Burghi with the receiver at his ear; while he speaks a grey beard grows out of him, over the desk, over the edge, down to the floor; a spider's thread runs from the receiver to the lamp."""
    tk = D.studio(seed=8)
    b = D.burghi()
    H = bpy.data.objects["b_head"]
    P = D.Phone((.62, -.05, .83), 1., -.4)
    P.lift((0, 0, 4))
    HS = K.empty("hs", (0, 0, 0))
    m = D.REDB()
    K.tube("hs", [(0, 0, -.13), (.045, 0, -.08), (.05, 0, 0), (.045, 0, .08), (0, 0, .13)], .026, m, HS)
    for s in (-1, 1):
        K.prim("uv_sphere", "hs", m, HS, loc=(-.02, 0, s * .135), scale=(.050, .055, .045), segments=24, ring_count=14)
    bm = R.mat("brd", (.62, .58, .42), .9, bump=.6, bscale=40)
    BE = [K.tube("be", [(0, 0, 0)] * 9, .032, bm, None, [1, 1.1, 1.1, 1.05, 1, .9, .8, .6, .15]) for _ in range(17)]

    def anim(t, lt, u):
        tk(t, .1, .2)
        k = ease(seg(u, .05, .85))
        bu(T, t, lt, b, -.05, .50, .05, z=.02, look=(lerp(.3, 0, k), lerp(.2, -.5, k)), wide=.6 + .4 * k, brow=.3 - .8 * k, tilt=.04 * math.sin(lt * 2), arms=(1.0, 1.95), blink=lt - 1.1)
        R.hold(b, HS, 1, (.0, 0, .02), (0, 0, 0))
        bpy.context.view_layer.update()
        HS.location = H.matrix_world @ Vector((.50, -.10, .16))
        HS.rotation_euler = (0, .15, .2)
        o = H.matrix_world @ Vector((0, -.38, -.06))
        for i, c in enumerate(BE):
            a = lerp(-1, 1, i / 16)
            L_ = (.10 + 1.55 * k) * (1 - .25 * a * a)
            for j, bp in enumerate(c.data.splines[0].bezier_points):
                s = L_ * j / 8
                x = o.x + a * (.17 + .10 * min(1, s)) + .02 * math.sin(s * 9 + i * 2 + lt)
                y0, z0 = o.y + .05 * abs(a), o.z + .03 * abs(a)
                h = z0 - .875
                if s < h:
                    p = (x, y0 - .10 * s, z0 - s)
                else:
                    e = s - h
                    d = max(.01, y0 - .10 * h + .47)
                    p = (x * (1 + .35 * min(1, e)), y0 - .10 * h - min(e, d), .875 + .010 * math.sin(i * 3)) if e < d else (x * 1.35, -.50, .875 - (e - d))
                bp.co = p
        cam((lerp(.7, -.5, ease(u)), lerp(-1.9, -2.8, u), lerp(1.45, 1.25, u)), (.02, .1, lerp(1.32, 1.06, u)), 28, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_chair(S, T):
    """Yes; and he died and did not know who he was. The same office; the chair is empty and stands a little turned to the window; the lamp goes out by itself; in the blue green evening the headphones on the desk glow once, and again: the call goes on."""
    O = office(.8)
    H_.gradient((.15, 9, 3), (18, 12), [(0, (.03, .07, .045)), (.30, (.42, .24, .05)), (.42, (.14, .24, .13)), (1, (.02, .10, .09))], 1.)
    for i in range(12):
        reel(None, (.78, .88, .83 + .036 * i), .16, R.mat("rt%d" % (i % 3), ((.20, .10, .04), (.07, .20, .09), (.45, .26, .05))[i % 3], .6))
    K.light("AREA", (.15, 2.9, 2.4), 60, (.50, 1, .72), 1.3, (.1, .4, .6)).visible_glossy = False
    hl = K.light("POINT", (.30, .72, .92), 0, (1, .52, .10), .05)
    hl.visible_glossy = False
    O["ch"].rotation_euler.z = -.55
    VO = D.Voice(120)
    a = np.linspace(0, 1, 80)

    def anim(t, lt, u):
        k = 1 - ease(seg(u, .34, .42))
        O["l"].data.energy = 21 * k
        O["bulb"].default_value = 2. * k + .01
        w = max(0, math.sin((lt - .3) * 2.4)) * seg(u, .42, .5)
        O["hg"].default_value = 2.6 * w
        hl.data.energy = 5 * w
        VO.set(np.column_stack([.30 + .03 * np.sin(a * 5 + lt), .82 + 1.0 * a, .92 + .75 * a]), t, .035, .010, lambda q: w * (1 - q), 18, 8)
        cam((lerp(-1.1, -.2, ease(u)), lerp(-1.6, -.95, ease(u)), lerp(1.45, 1.22, u)), (lerp(.1, .28, u), 1.0, lerp(1.02, .98, u)), 27, roll=lerp(-.03, .02, u))
        return {}
    return anim


def s_goon(S, T):
    """Then we shall go on with the call. The lamp comes on again; Burghi has climbed on the empty chair, he lays the old headphones round his neck, straightens his bow tie and leans to the microphone: on the air."""
    O = office(1.)
    H_.gradient((.15, 9, 3), (18, 12), [(0, (.03, .07, .045)), (.30, (.42, .24, .05)), (.42, (.14, .24, .13)), (1, (.02, .10, .09))], 1.)
    for i in range(12):
        reel(None, (.86, .95, .83 + .036 * i), .16, R.mat("rt%d" % (i % 3), ((.20, .10, .04), (.07, .20, .09), (.45, .26, .05))[i % 3], .6))
    O["ch"].location = (.20, 1.65, 0)
    O["ch"].rotation_euler.z = PI
    b = D.burghi()
    M = D.Mic((-.28, .72, .815), .42, .7)
    K.light("AREA", (-1.6, -1.8, 2.2), 60, (1, .76, .42), 1.1, (.1, 1.0, 1.1)).visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .06, .14))
        O["l"].data.energy = 26 * k
        O["bulb"].default_value = 2. * k + .01
        O["hg"].default_value = 1.2 + 1.2 * math.sin(lt * 5)
        h = ease(seg(u, .25, .55))
        O["hp"].location = Vector((.30, .80, .815)).lerp(Vector((.12, 1.18, 1.00)), h)
        O["hp"].scale = (lerp(1, 1.5, h),) * 3
        bu(T, t, lt, b, .12, 1.42, -.05, z=.12, look=(-.2, -.1), wide=.4, brow=-.35, nod=.05, arms=(1.35, 1.35 + .5 * h * (1 - h) * 4), blink=lt - .6)
        cam((lerp(.75, -.35, ease(u)), lerp(-1.4, -.85, u), lerp(1.55, 1.36, u)), (.10, 1.2, 1.26), 28, roll=lerp(.05, -.04, u))
        return {}
    return anim
