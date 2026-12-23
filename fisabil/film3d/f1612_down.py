"""FILM 16, scene 12: the song that goes down.

(silence; stars in the water; then, very far away, the call)
Lines: 0 B this is he! but his voice has changed! | 1 Z well done! it has become a little deeper with the years | 2 B did he grow old? | 3 Z perhaps; but hear this secret | 4 Z the voices of all blue whales go down, year after year! | 5 B all of them? and who ordered them to? |
6 Z nobody knows; there is no convincing explanation until now | 7 B a moment... they go down, and he goes down with them? | 8 Z yes! | 9 B then... perhaps he was hearing them!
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
SOURCES = [(1, 1, "Watkins 2004"), (4, 6, "Phys.org 2009")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_mirror)), dict(t0=w(0) - .3, f=live(s_he)), dict(t0=w(1) - .3, f=live(s_strings)), dict(t0=w(2) - .3, f=live(s_old)), dict(t0=w(3) - .3, f=live(s_reel)), dict(t0=w(4) - .3, f=live(s_stairs)), dict(t0=w(5) - .3, f=live(s_order)),
            dict(t0=w(6) - .3, f=live(s_paper)), dict(t0=w(7) - .3, f=live(s_slides)), dict(t0=w(8) - .3, f=live(s_yes)), dict(t0=w(9) - .3, f=live(s_braid))]


def mirror(k=1., moon=(-7, 15)):
    """The sea without a ship: a black mirror with the stars in it. Returns the Sea."""
    import f1601_phone as F1
    return F1.night(.05, moon, k)


def s_mirror(S, T):
    """Silence. The boat hangs between two skies; for a while nothing; then, from the seam where the two skies meet, a hair of gold comes, in the sky and in the water at once."""
    import f1601_phone as F1
    SE = mirror()
    E, b, z, mv = F1.crew(SE, 0, .4, 0)
    VO = D.Voice(300)
    a = np.linspace(0, 1, 240)
    D.key(.8, (0, .3, .9))

    def anim(t, lt, u):
        SE.tick(t * .4)
        M = mv(t * .4)
        F1.sit(M, z, (-.55, .1, .05), .3)
        zi(T, t, z, None, None, 1., brows=.1, yaw=.3, blink=lt - 1.2)
        k = seg(u, .55, .75)
        bu(T, t, lt, b, 0, 0, 0, z=0, look=(.3 + .5 * k, .2), wide=.2 + .7 * k, brow=.2 + .5 * k, tilt=-.03, arms=(1.0, 1.0 + .7 * k), blink=lt - .9)
        F1.sit(M, b, (.50, 0, .12), -.2)
        h = seg(u, .38, 1.) * 1.15
        VO.set(np.column_stack([lerp(13, 1.6, a), lerp(38, 3.0, a ** .75), .45 + .6 * a + .25 * np.sin(a * 7)]), t, .10, .030, lambda q: 1 / (1 + math.exp((q - h) / .02)), 34, 8)
        cam((lerp(-2.4, -.6, ease(u)), lerp(-5.2, -4.2, u), lerp(1.0, 1.5, u)), (lerp(.2, .9, u), 2, lerp(.8, 1.0, u)), 25, roll=lerp(.03, -.02, u))
        return {}
    return anim


def s_he(S, T):
    """This is he! But his voice has changed! The thread runs over the edge of the boat into Burghi's headphones, his whole face goes gold; he throws both arms up, then he stops and turns his head like somebody who hears an old friend with a cold."""
    import f1601_phone as F1
    SE = mirror()
    E, b, z, mv = F1.crew(SE, 0, .4, 0)
    VO = D.Voice(260)
    a = np.linspace(0, 1, 200)
    D.key(1.5, (0, .3, 1.1))
    l = K.light("POINT", (0, 0, 0), 14, (1, .58, .14), .08)
    l.visible_glossy = False

    def anim(t, lt, u):
        SE.tick(t * .4)
        M = mv(t * .4)
        F1.sit(M, z, (-.62, .16, .05), .3)
        zi(T, t, z, (.30, -.34, 1.25, -1.4, .4), None, 1., brows=.5, yaw=-.2, blink=lt - 1.4)
        k = 1 - ease(seg(u, .45, .60))
        bu(T, t, lt, b, 0, 0, 0, z=.05 * abs(math.sin(lt * 8)) * k, look=(.3 - .8 * (1 - k), .3), wide=1.1 * k + .3, brow=lerp(-.2, 1, k), tilt=.18 * (1 - k), arms=(1.1 + 1.3 * k, 1.9 + .5 * k), blink=lt - 2.1)
        F1.sit(M, b, (.36, 0, .12), .0)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world @ Vector((.50, -.02, .22))
        P = np.column_stack([lerp(4.5, H.x, a), lerp(6, H.y, a), lerp(1.0, H.z, a) + .5 * np.sin(a * PI) * a])
        VO.set(P, t, .075, .022, 1., 20, 8)
        l.location = H + Vector((.10, -.45, .1))
        l.data.energy = 12 + 6 * math.sin(lt * 8)
        cam((lerp(-.9, .75, ease(u)), lerp(-2.5, -2.1, u), lerp(1.2, 1.5, u)), (.18, .3, 1.24), 28, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_strings(S, T):
    """It has become a little deeper with the years. Ziad turns the great peg of a harp made of light and brass that stands on the sea floor of stars: twelve gold strings, one for a year; he plucks from the first to the last; each one is a little longer, each one swings a little slower."""
    D.nightsky()
    SE = D.Sea(.05, x=40, y1=40)
    FR = K.empty("har", (0, .6, 0))
    br = D.BRASS()
    n = 12
    xs = [-1.35 + .235 * i for i in range(n)]
    ln = [1.15 + .115 * i for i in range(n)]
    K.tube("ha", [(-1.75, 0, 2.55), (-.6, 0, 2.62), (.5, 0, 2.62), (1.55, 0, 2.60), (1.80, 0, 2.35)], .070, br, FR)
    K.tube("ha", [(-1.70, 0, 2.55 - ln[0] - .02), (-.4, 0, 2.55 - ln[4] - .06), (.6, 0, 2.55 - ln[8] - .08), (1.45, 0, 2.55 - ln[-1] - .06)], .055, D.WOOD(), FR)
    K.tube("ha", [(-1.75, 0, 2.55), (-1.84, 0, 1.9), (-1.70, 0, 1.32)], .070, br, FR)
    K.tube("ha", [(1.80, 0, 2.35), (1.72, 0, 1.2), (1.45, 0, .0)], .085, br, FR)
    gs = K.pbr("gst", (.95, .50, .06), .3, .5, emit=(1, .46, .04), es=1.0)
    ST = [K.tube("st", [(x, 0, 2.58 - l * j / 14) for j in range(15)], .011, gs, FR) for x, l in zip(xs, ln)]
    z = D.ziad((-1.2, .1, .02), .25)
    D.key(2.0, (0, .5, 1.4))
    RG = [K.prim("torus", "wr", K.pbr("wrm", (.4, .6, .4), .2, emit=(1, .7, .3), es=.3), None, major_radius=1, minor_radius=.008, major_segments=100) for _ in range(3)]

    def anim(t, lt, u):
        SE.tick(t * .4)
        w = lerp(-.6, n + .2, seg(u, .12, .85))
        for i, (o, x, l) in enumerate(zip(ST, xs, ln)):
            d = max(0, (w - i)) * .16
            am = .060 * math.exp(-d * 1.6) if w > i else 0
            fr = 26 - 1.3 * i
            for j, bp in enumerate(o.data.splines[0].bezier_points):
                bp.co = (x + am * math.sin(PI * j / 14) * math.sin(lt * fr), 0, 2.58 - l * j / 14)
        hx = lerp(xs[0], xs[-1], max(0, min(1, w / n)))
        z.location.x = hx - .42
        zi(T, t, z, None, (.40, -.10, 1.50 - .25 * u, -1.4, .3), 1., brows=.4, yaw=-.25, lean=.03, blink=lt - 1.7)
        for i, r in enumerate(RG):
            f = (lt * .4 + i / 3) % 1
            r.location, r.scale = (1.40, .6, .02), (.1 + 1.4 * f, .1 + 1.4 * f, 1 - f)
        cam((lerp(-1.8, 1.2, ease(u)), lerp(-4.3, -3.9, u), lerp(1.2, 1.7, u)), (0, .5, 1.36), 27, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_old(S, T):
    """Did he grow old? In Burghi's head: the whale with a long white beard of weed, half-moon spectacles, a flat cap and a walking stick under the fin; he looks over the rims of his glasses at us."""
    tk = D.deep(1.2, "jade", 200, ((-6, 6), (-3, 9), (-3, 4)))
    H = D.Whale(.95, D.MIXED, 1, (2.7, 3.2, .1), .35)
    D.key(4.2, (-.5, 2, .2))
    bm = R.mat("brd", (.70, .66, .48), .9, bump=.6, bscale=30)
    BE = [K.tube("be", [(0, 0, 0)] * 7, .075, bm, H.E, [1, 1.1, 1, .9, .7, .45, .1]) for _ in range(22)]
    GL = K.empty("gl", (-5.25, 0, .34), H.E)
    for s in (-1, 1):
        a = np.linspace(-.1, -PI + .1, 18)
        K.tube("gl", [(-.10 * abs(math.sin(q)), s * .36 + .27 * math.cos(q), .27 * math.sin(q)) for q in a] + [(0, s * .36 + .27, 0)], .024, D.BRASS(), GL)
        K.tube("gl", [(0, s * .36 - .27, 0), (0, s * .36 + .27, 0)], .024, D.BRASS(), GL)
        K.tube("gl", [(0, s * .62, 0), (.6, s * .80, .02), (1.2, s * .86, -.25)], .022, D.BRASS(), GL)
    K.tube("gl", [(0, -.10, 0), (-.03, 0, .05), (0, .10, 0)], .024, D.BRASS(), GL)
    CA = K.empty("cap", (-4.3, 0, .56), H.E)
    tw = R.mat("twd", (.22, .24, .09), .95, bump=.6, bscale=20, col2=(.40, .28, .09), cscale=10)
    K.prim("uv_sphere", "cp", tw, CA, loc=(.10, 0, .10), rot=(0, -.10, 0), scale=(.72, .64, .22), segments=50, ring_count=24)
    K.prim("uv_sphere", "cp", tw, CA, loc=(-.55, 0, .02), rot=(0, -.25, 0), scale=(.34, .46, .05), segments=40, ring_count=16)
    WS = K.empty("ws", (0, 0, 0))
    K.tube("ws", [(0, 0, -1.3), (0, 0, .4), (-.02, 0, .62), (-.16, 0, .72), (-.29, 0, .60)], .045, D.WOOD(), WS)

    def anim(t, lt, u):
        tk(t)
        H.bend(lt * 1.0, .10)
        H.E.location.z = .1 + .06 * math.sin(lt * 1.2)
        H.look(-.4, .3, .35, 0)
        for i, o in enumerate(BE):
            a = lerp(-1, 1, i / 21)
            for j, bp in enumerate(o.data.splines[0].bezier_points):
                q = j / 6
                bp.co = (-5.15 + .55 * a * a + .35 * q + .10 * math.sin(q * 6 + i + lt * 1.4) * q, .62 * a * (1 - .25 * q), -.42 - (1.25 - .45 * a * a) * q + .04 * math.sin(i * 2.2))
        s = math.sin(lt * 1.8)
        WS.location, WS.rotation_euler = (-.55, 1.15, -.55 + .06 * s), (0, .12 * s, .3)
        cam((lerp(-3.6, -1.4, ease(u)), lerp(-3.4, -3.1, u), lerp(.8, .2, u)), (-1.2, 2.2, -.05), 27, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_reel(S, T):
    """Perhaps; but hear this secret. In the cellar of the lighthouse turns a reel of tape as big as a mill wheel; Ziad, small before it, lays a finger on his lips and leans on a lever; behind him in a row more wheels in the dark, one for each ten years."""
    K.world((.036, .032, .018), 1)
    K.prim("cube", "fl", D.WOOD(), None, loc=(0, 4, -.05), scale=(8, 9, .05), size=2)
    K.prim("cube", "wl", R.mat("cwl", (.10, .17, .09), .9, bump=.6, bscale=3), None, loc=(0, 9.5, 3), scale=(9, .1, 3.5), size=2)
    RE = []
    for i, (x, y, s) in enumerate(((1.0, 2.0, 1.), (-2.7, 4.4, 1.), (4.0, 4.8, 1.), (.4, 6.8, 1.), (-5.2, 7.2, 1.), (6.6, 7.6, 1.))):
        E = K.empty("re", (x, y, 1.78))
        for d in (-.14, .14):
            K.prim("torus", "re", D.BRASS(), E, loc=(0, d, 0), rot=(PI / 2, 0, 0), major_radius=1.58, minor_radius=.055, major_segments=110)
            for k in range(5):
                a = k * 2 * PI / 5
                K.tube("re", [(.30 * math.cos(a), d, .30 * math.sin(a)), (1.56 * math.cos(a), d, 1.56 * math.sin(a))], .075, D.BRASS(), E)
        K.prim("cylinder", "re", R.mat("tap", (.16, .075, .030), .28, .1, coat=.6), E, rot=(PI / 2, 0, 0), radius=1.18, depth=.22, vertices=110)
        K.prim("cylinder", "re", D.REDB(), E, rot=(PI / 2, 0, 0), radius=.30, depth=.36, vertices=50, bevel=.02)
        for sd in (-1, 1):
            K.tube("rs", [(x + sd * .95, y + .3, 0), (x, y + .3, 1.78)], .07, D.WOOD())
        RE.append(E)
        K.light("POINT", (x - .6, y - 1.6, 2.9), 60 if i == 0 else 26, (1, .68, .28), .15).visible_glossy = False
    z = D.ziad((-.75, .5, 0), .25)
    LV = K.empty("lv", (.05, .75, 0))
    K.tube("lv", [(0, 0, 0), (0, 0, 1.12)], .030, D.STEEL(), LV)
    K.prim("uv_sphere", "lv", D.REDB(), LV, loc=(0, 0, 1.16), radius=.06, segments=24, ring_count=14)
    VO = D.Voice(300)
    a = np.linspace(0, 1, 240)
    K.light("AREA", (-2.0, -1.8, 2.4), 60, (1, .80, .46), 1.0, (-.6, .5, 1.3)).visible_glossy = False
    K.light("AREA", (-2.6, -2.2, 2.6), 150, (.45, 1, .70), 1.4, (-.5, .6, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        for i, e in enumerate(RE):
            e.rotation_euler.y = lt * (.9 + .1 * i) * (1 if i % 2 else -1)
        LV.rotation_euler.y = -.25 + .5 * ease(seg(u, .3, .6))
        zi(T, t, z, (.055, -.225, 1.555, -1.9, .5), (.55, -.10, 1.05, -1.2, .3), 1., brows=.5, lean=.03, yaw=-.1, blink=lt - 1.2)
        an = PI * .5 - a * 5.2 - lt * 0
        r = 1.18 + .9 * np.clip((a - .55) / .45, 0, 1) ** 1.5
        VO.set(np.column_stack([1.0 + r * np.cos(an), 1.80 - .5 * np.clip((a - .5) * 2, 0, 1), 1.78 + r * np.sin(an)]), t, .05, .022, 1., 40, 7)
        cam((lerp(-1.6, .1, ease(u)), lerp(-3.2, -2.4, u), lerp(1.2, 1.6, u)), (lerp(.2, .1, u), 1.6, 1.55), 26, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_stairs(S, T):
    """The voices of all blue whales go down, year after year! Under the sea a staircase of stone, broad as a square, goes down into the green deep; on every step hangs a whale and sings a green ring; and all together, in time, they sink one step: and one more."""
    tk = D.deep(1.2, "jade", 260, ((-10, 10), (-4, 22), (-8, 6)))
    m = [R.mat("stp%d" % i, c, .9, bump=.5, bscale=4) for i, c in enumerate(((.24, .27, .16), (.17, .23, .14)))]
    dx, dz = 2.1, .82
    for i in range(14):
        K.prim("cube", "st", m[i % 2], None, loc=(-8 + dx * i, 9.0, 4.2 - dz * i - 5), scale=(dx / 2, 5.0, 5), size=2, bevel=.05)
    P0 = [D.Whale(.26, D.BLUE, i + 1, (0, 0, 0), PI) for i in range(9)]
    gm = K.pbr("grg", (.2, .9, .4), .4, emit=(.15, .95, .38), es=.8)
    RG = [K.prim("torus", "rg", gm, None, rot=(0, PI / 2, 0), major_radius=1, minor_radius=.030, major_segments=60) for _ in range(18)]
    K.light("AREA", (-6, -4, 9), 2600, (1, .84, .50), 4, (0, 6, 0)).visible_glossy = False
    K.light("AREA", (8, 0, 4), 900, (.45, 1, .70), 4, (0, 6, -1)).visible_glossy = False

    def anim(t, lt, u):
        tk(t)
        g = lt * .72
        st = math.floor(g) + ease(min(1, (g % 1) * 2.2))
        for i, H in enumerate(P0):
            q = -1.0 + i + st
            q = (q + 1) % 11 - 1
            f = q - math.floor(q)
            x = -8 + dx * (q + .0)
            y = 5.6 + 1.5 * (i % 3)
            z_ = 4.2 - dz * q + .62 + .30 * math.sin(PI * f)
            H.E.location = (x, y, z_)
            H.E.rotation_euler = (0, .35 * math.sin(PI * f), PI + .1 * math.sin(i))
            H.bend(lt * 3 + i, .3)
            H.look(.3, -.4)
            for k in range(2):
                w = (g + k * .5) % 1
                r = RG[2 * i + k]
                r.location = (x + 1.45 + .7 * w, y, z_)
                s = .10 + .34 * w
                r.scale = (s, s, s)
        cam((lerp(-5.5, 2.5, ease(u)), lerp(-6.8, -6.2, u), lerp(4.6, 1.2, u)), (lerp(-2.6, 3.2, ease(u)), 7, lerp(1.9, -.3, ease(u))), 24, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_order(S, T):
    """All of them? And who ordered them to? Burghi in a conductor's tail coat of weed on a pile of tins, baton in his claw, in front of a choir of whales in three rows; he presses the air down with both hands: lower! lower! They only look at him."""
    tk = D.deep(1.15, "green", 200, ((-7, 7), (-3, 12), (-2, 6)))
    K.terrain("bed", R.mat("bed", (.20, .22, .11), .95, bump=.5, bscale=3, col2=(.10, .15, .07), cscale=.6), (50, 40), 110, lambda x, y: -1.3 + .3 * K.fbm(x * .2, y * .2, 5, 4), None).location = (0, 8, 0)
    WH = []
    for r in range(3):
        for i in range(4 + r % 2):
            x = (i - (3 + r % 2) / 2) * 1.75
            WH.append((D.Whale(.30, (D.BLUE, D.FIN, D.BLUE)[(i + r) % 3], i + 5 * r, (0, 0, 0), PI / 2 - x * .09), x, 4.6 + 1.5 * r, .1 + 1.05 * r))
    b = D.burghi()
    for i, (x, y, z) in enumerate(((-.17, 0, 0), (.17, 0, 0), (0, .20, 0), (0, -.20, 0), (-.08, 0, .27), (.10, .02, .27))):
        D.beans((x, .3 + y, -1.28 + z), 2.0, None, i)
    BA = K.empty("bat", (0, 0, 0))
    K.tube("ba", [(0, 0, 0), (0, 0, .52)], .012, D.CREAM(), BA, [1.6, .5])
    K.light("AREA", (-4, -1, 4), 1500, (1, .84, .50), 2.5, (0, 5, .8)).visible_glossy = False
    K.light("AREA", (4, 0, 4), 900, (.45, 1, .70), 2.5, (0, 3, .5)).visible_glossy = False

    def anim(t, lt, u):
        tk(t)
        s = math.sin(lt * 5.5)
        for i, (H, x, y, z) in enumerate(WH):
            H.E.location = (x, y, z + .06 * math.sin(lt * 1.6 + i) - .25 * u)
            H.bend(lt * 2 + i, .12)
            H.look(.2, -.2, 1 if 0 < lt - .6 - .23 * i < .14 else .1, .3)
        bu(T, t, lt, b, 0, .3, PI - .5 + .75 * ease(seg(u, .55, .8)) * 2.6, z=-.74, look=(.2, .2), wide=.6, brow=-.4, tilt=.05 * s, arms=(1.6 + .55 * s, 1.6 + .55 * s), blink=9)
        R.hold(b, BA, 1, (0, 0, .02), (-.7, 0, .2 * s))
        cam((lerp(1.6, -1.1, ease(u)), lerp(-3.7, -3.1, u), lerp(.9, .5, u)), (0, 3, lerp(.75, .70, u)), 26, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_paper(S, T):
    """Nobody knows; there is no convincing explanation until now. A blackboard as high as a house, full of chalk sums, whales, arrows, all crossed out; paper balls up to the knee; Ziad on a ladder crosses out the last one, looks at us and lets the chalk fall."""
    tk = D.studio(seed=11, sign=False, bench=False)
    BD = K.empty("bbd", (.25, 1.15, 1.55))
    K.prim("cube", "bb", R.mat("bbm", (.018, .080, .048), .7, bump=.1, bscale=20), BD, scale=(1.45, .03, 1.0), size=2)
    for x, z, sx, sz in ((0, 1.03, 1.54, .05), (0, -1.03, 1.54, .05), (-1.49, 0, .05, .98), (1.49, 0, .05, .98)):
        K.prim("cube", "bb", D.WOOD(), BD, loc=(x, -.02 - .004 * (sx > 1), z), scale=(sx, .06, sz), size=2, bevel=.012)
    ck, rd = K.pbr("chk", (.80, .80, .62), 1., emit=(.8, .8, .6), es=.12), K.pbr("chr", (.80, .26, .05), 1., emit=(1, .30, .04), es=.35)
    q = random.Random(8)

    def ln(P, m=ck, r=.007):
        return K.tube("cl", [(x, -.040, z) for x, z in P], r, m, BD)
    for i, (x, z) in enumerate(((-1.05, .62), (-.35, .62), (.40, .62), (1.08, .62), (-1.0, .05), (-.25, .05), (.95, .05), (-1.05, -.55), (-.35, -.55), (.45, -.55), (1.1, -.55))):
        k = i % 4
        if k == 0:
            ln([(x + .22 * a, z + .22 * b) for a, b in OUT_()] + [(x - .22, z)])
        elif k == 1:
            ln([(x - .25, z + .15), (x - .25, z - .15), (x + .25, z - .15)])
            ln([(x - .25, z + .12), (x, z + .02), (x + .25, z - .10)])
        elif k == 2:
            for j in range(3):
                ln([(x - .22 + .05 * n, z + .13 - .13 * j + .022 * math.sin(n * 2.3 + j)) for n in range(q.randrange(6, 10))])
        else:
            ln([(x + .15 * math.cos(a), z + .15 * math.sin(a)) for a in np.linspace(0, 6.2, 24)])
            ln([(x - .25, z - .12), (x + .22, z + .14), (x + .12, z + .14)])
        if i != 5:
            ln([(x - .28, z - .17), (x, z + .01), (x + .27, z + .18)], rd, .012)
            ln([(x - .27, z + .17), (x + .02, z), (x + .28, z - .18)], rd, .012)
    X1, X2 = ln([(0, 0)] * 6, rd, .012), ln([(0, 0)] * 6, rd, .012)
    pm = R.mat("pbl", (.78, .72, .50), .9, bump=.6, bscale=8)
    for i in range(70):
        a, r = q.uniform(0, 2 * PI), q.uniform(.2, 1.5)
        x, y = r * math.cos(a) + .1, .25 + .7 * r * math.sin(a)
        L.blob(None, (x, min(y, 1.0), .07 + .22 * max(0, 1 - r) * q.random()), q.uniform(.07, .12), pm, i, 1., .5, 3)
    z = D.ziad((-.35, .55, .42), 2.4)
    for x in (-.62, -.10):
        K.tube("lad", [(x, .45, 0), (x, .85, 1.6)], .025, D.WOOD())
    for i in range(6):
        K.tube("lad", [(-.62, .48 + .065 * i, .16 + .25 * i), (-.10, .48 + .065 * i, .16 + .25 * i)], .018, D.WOOD())
    CH = K.prim("cylinder", "ch", ck, None, radius=.012, depth=.07, vertices=12)
    K.light("AREA", (-1.4, -1.8, 3.0), 70, (1, .80, .48), 1.0, (.2, 1.1, 1.5)).visible_glossy = False

    def anim(t, lt, u):
        tk(t)
        a, b = seg(u, .06, .20), seg(u, .24, .38)
        x, zc = -.25, .05
        for o, f, s in ((X1, a, 1), (X2, b, -1)):
            for i, bp in enumerate(o.data.splines[0].bezier_points):
                g = min(f, i / 5)
                bp.co = (x - .28 + .56 * g, -.040, zc + s * (-.18 + .36 * g)) if f > 0 else (0, .1, 0)
        k = ease(seg(u, .44, .60))
        z.rotation_euler.z = lerp(2.4, .25, k)
        zz = zc + (-.18 + .36 * a if b == 0 else .18 - .36 * b)
        tip = BD.matrix_world @ Vector((x - .28 + .56 * (a if b == 0 else b), -.07, zz))
        bpy.context.view_layer.update()
        p = z.matrix_world.inverted() @ tip
        if k < .3:
            zi(T, t, z, (max(-.1, min(.5, p.x)), max(-.62, p.y), p.z, -1.3, .3), None, 1., brows=-.1, blink=lt - 2.)
        else:
            sh = ease(seg(u, .60, .72))
            zi(T, t, z, (.42, -.25, .95 + .18 * sh, .2, .9), (-.42, -.25, .95 + .18 * sh, .2, .9), 1., brows=.7 * sh, tilt=.10 * sh, blink=lt - 2.6)
        f = seg(u, .50, .66)
        CH.location = tip if f <= 0 else tip + Vector((.1 * f, -.3 * f, -1.7 * f * f))
        CH.rotation_euler = (1.2 + 9 * f, .3, 0)
        cam((lerp(1.5, -.1, ease(u)), lerp(-2.5, -2.1, u), lerp(1.3, 1.8, u)), (.05, .8, lerp(1.38, 1.48, u)), 28, roll=lerp(-.05, .05, u))
        return {}
    return anim


def OUT_():
    import f1610_who as F
    return F.OUT


def s_slides(S, T):
    """A moment... they go down, and he goes down with them? A playground on the sea floor with a row of long slides side by side: green ones for the green voices, one gold; green balls of light slide, on the gold one Burghi, exactly beside them, the same slope; he looks left, he looks right, and his mouth stays open."""
    tk = D.deep(1.25, "jade", 240, ((-9, 9), (-4, 14), (-3, 7)))
    K.terrain("bed", R.mat("bed", (.24, .24, .12), .95, bump=.5, bscale=3, col2=(.12, .17, .08), cscale=.6), (60, 50), 120, lambda x, y: -1.6 + .3 * K.fbm(x * .2, y * .2, 5, 4), None).location = (0, 8, 0)
    gm, om = K.pbr("slg", (.06, .42, .19), .22, coat=1., emit=(.08, .7, .28), es=.10), K.pbr("slo", (.90, .46, .05), .22, .3, coat=1., emit=(1, .46, .04), es=.25)
    ys = [3.9, 3.1, 2.3, 1.5, .7, -.1]

    def pz(x):
        return 2.9 - .62 * (x + 4) + .10 * math.sin((x + 4) * 1.5)
    for i, y in enumerate(ys):
        m = om if i == 4 else gm
        X = np.linspace(-4, 3.4, 40)
        V_ = []
        for x in X:
            for yy, dz in ((-.30, .16), (-.27, .0), (-.1, -.03), (.1, -.03), (.27, .0), (.30, .16)):
                V_.append((x, y + yy, pz(x) + dz))
        K.mesh("sl", V_, [(6 * j + k, 6 * j + 6 + k, 6 * j + 7 + k, 6 * j + 1 + k) for j in range(39) for k in range(5)], m, None).modifiers.new("t", "SOLIDIFY").thickness = .04
        for x in (-3.6, -1.2, 1.2):
            K.tube("sp", [(x, y, pz(x) - .04), (x, y, -1.7)], .035, D.STEEL())
    BL = [K.prim("uv_sphere", "bl", K.pbr("blg", (.3, 1, .5), .3, emit=(.15, 1, .40), es=1.3), None, radius=.15, segments=30, ring_count=18) for _ in range(15)]
    b = D.burghi()
    K.light("AREA", (-4, -5, 6), 1300, (1, .84, .50), 3, (0, 1, .6)).visible_glossy = False
    K.light("AREA", (5, -1, 6), 700, (.45, 1, .70), 3, (0, 1, .6)).visible_glossy = False

    def anim(t, lt, u):
        tk(t)
        x0 = lerp(-3.4, 1.6, u)
        for i, o in enumerate(BL):
            y = ys[(0, 1, 2, 3, 5)[i % 5]]
            x = x0 + .25 * math.sin(i * 2.1) + (i // 5 - 1) * 2.3
            x = (x + 4) % 7.2 - 4
            o.location = (x, y, pz(x) + .13)
        s = (pz(x0 + .1) - pz(x0 - .1)) / .2
        g = math.sin(lt * 1.7)
        C.act(t, T.amp(t, "B"), look=(.9 * g, .1), wide=.5 + .7 * u, brow=.5, yaw=.6 * g, arms=(1.8, 1.8), blink=lt - 1.5)
        b.location = (x0, .7, pz(x0) + .02)
        b.rotation_euler = (Matrix.Rotation(-math.atan(s) * .6, 3, "Y") @ Matrix.Rotation(.45, 3, "Z")).to_euler()
        cam((x0 + lerp(-1.4, 1.7, ease(u)), lerp(-5.2, -4.3, u), pz(x0) + lerp(1.5, 1.2, u)), (x0 + .15, 1.4, pz(x0) + .62), 26, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_yes(S, T):
    """Yes! Very near: Ziad's face lit from below by the gold thread; he nods, and he begins to smile."""
    import f1601_phone as F1
    SE = mirror()
    z = D.ziad((0, .3, -.15), .05)
    VO = D.Voice(200)
    a = np.linspace(-1, 1, 140)
    D.key(1.6, (0, .2, 1.45))
    l = K.light("POINT", (.05, -.35, 1.05), 7, (1, .58, .14), .06)
    l.visible_glossy = False

    def anim(t, lt, u):
        SE.tick(t * .4)
        zi(T, t, z, (.20, -.36, 1.30, -1.7, .5), None, 1., brows=.7, pitch=.14 * math.sin(lt * 7) * (1 - u), blink=lt - .7)
        VO.set(np.column_stack([1.3 * a, -.22 + .15 * a, 1.05 + .05 * a]), t, .055, .013, 1., 14, 7)
        l.data.energy = 6 + 2.5 * math.sin(lt * 8)
        cam((lerp(.45, -.15, ease(u)), lerp(-1.45, -1.05, u), lerp(1.36, 1.46, u)), (.0, .2, 1.43), 31, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_braid(S, T):
    """Then... perhaps he was hearing them! In the dark water many green voices go side by side and sink slowly; from above comes the gold one, looks for a place, lays itself between them, and goes down in the same bow; behind it, out of the dark, his eye opens wide."""
    tk = D.deep(.85, "green", 240, ((-9, 9), (-4, 14), (-5, 5)))
    H = D.Whale(.95, D.MIXED, 1, (0, 0, 0), .15)
    GV = [D.Voice(240, (.12, .72, .30), .75, "gv%d" % i) for i in range(7)]
    VO = D.Voice(300)
    a = np.linspace(0, 1, 220)
    K.light("AREA", (-3, -2, 4), 420, (1, .74, .34), 2, (0, 5, 0)).visible_glossy = False
    K.light("AREA", (5, 0, 3), 260, (.45, 1, .70), 2, (0, 5, 0)).visible_glossy = False

    def anim(t, lt, u):
        tk(t)
        x = lerp(-5.5, 5.5, a)
        base = 1.15 - .20 * (x + 5.5) + .25 * np.sin(x * .8)
        h = seg(u, 0, .75) * 1.3
        for i, v in enumerate(GV):
            j = i - 3
            v.set(np.column_stack([x, 2.6 + .25 * math.sin(i * 2) + 0 * a, base + j * .30 + .05 * np.sin(x * 1.5 + i)]), t, .035, .016, 1., 26 + 2 * i, 5)
        w = 1 / (1 + np.exp(-(x + 1.2) * 1.9))
        gz = base * w + (1 - w) * (base + 1.6 + .4 * np.sin(x * 1.3))
        VO.set(np.column_stack([x, 2.35 + 0 * a, gz + .13 * w]), t, .06, .034, lambda q: 1 / (1 + math.exp((q - h) / .02)), 26, 6)
        H.E.location = (4.3 - .3 * u, 6.2, -.1 + .05 * math.sin(lt))
        H.bend(lt * 1.1, .12)
        k = ease(seg(u, .45, .7))
        H.look(-.2, .1, lerp(.95, .0, k), .7 * k)
        cam((lerp(-2.2, .5, ease(u)), lerp(-3.6, -2.7, u), lerp(1.2, .2, u)), (lerp(-.8, .3, u), 4, lerp(.35, .05, u)), 26, roll=lerp(-.07, .05, u))
        return {}
    return anim
