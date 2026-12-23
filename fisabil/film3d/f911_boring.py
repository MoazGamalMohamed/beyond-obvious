"""FILM 9, scene 11: the most boring experiment in history. Fifteen stones with a tracking box, two cousins, one weather station; and Burghi must not blink.

Lines: 0 Z 2011: Richard Norris and his cousin Jim | 1 Z a tracking device in fifteen stones | 2 B stones with telephones! and I have none! | 3 Z not the lake's own stones; they brought some from outside | 4 B foreign players! | 5 Z then they waited: the most boring experiment in history? | 6 B a day has gone by, Lightning leads, nobody behind her | 7 B a year has gone by, she is still warming up | 8 Z a stone moves one moment in every million | 9 B my eye has dried out | 10 Z don't close it, the weather changes tonight
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import nerves as W
    import numpy as np
    import race as R
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from f905_devil import hatted
    from mathutils import Matrix, Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(0, 0, "Scripps, UC San Diego"), (1, 1, "Scripps, UC San Diego"), (3, 3, "Scripps, UC San Diego"), (5, 5, "Scripps, UC San Diego"), (8, 8, "Scripps, UC San Diego")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_cousins)), dict(t0=w(1) - .3, f=live(s_gps)), dict(t0=w(2) - .3, f=live(s_phones)), dict(t0=w(3) - .3, f=live(s_bus)), dict(t0=w(4) - .3, f=live(s_foreign)), dict(t0=w(5) - .3, f=live(s_boring)),
            dict(t0=w(6) - .3, f=live(s_day)), dict(t0=w(7) - .3, f=live(s_year)), dict(t0=w(8) - .3, f=live(s_million)), dict(t0=w(9) - .3, f=live(s_dry)), dict(t0=w(10) - .3, f=live(s_weather))]


def cousin(col, hat, skin, beard=False):
    """A man of 2011: shirt, shorts, sun hat, no tie. beard: a grey one."""
    G, H, A = hatted(None, col, hat, skin)
    for o in list(G.children):
        if o.type != "EMPTY" and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith("wsc"):
            bpy.data.objects.remove(o)
    K.prim("cube", "vs", K.pbr("vst%.2f" % col[0], tuple(.45 * c for c in col), .8, bump=.3, bscale=50), G, loc=(0, -.115, .98), scale=(.055, .045, .20), size=2, bevel=.03)
    if beard:
        K.prim("uv_sphere", "bd", K.pbr("grb", (.55, .42, .30), .9, bump=.8, bscale=30), H, loc=(0, -.075, .0), scale=(.105, .085, .085), segments=30, ring_count=20)
    return G, H, A


def station(loc=(0, 0, 0), s=1.):
    """The little weather station: a mast, three spinning cups, a vane, a solar panel, a box. Returns (root, cups, vane)."""
    E = K.empty("ws", loc)
    E.scale = (s,) * 3
    st, bk = K.pbr("5s", (.75, .78, .80), .15, 1.), K.pbr("5k", (.012, .012, .02), .3, coat=.6)
    K.tube("ws", [(0, 0, 0), (0, 0, 1), (0, 0, 2.0)], .028, st, E)
    for a in (.5, 2.6, 4.7):
        K.tube("ws", [(0, 0, .75), (.42 * math.cos(a), .42 * math.sin(a), 0)], .018, st, E)
    K.tube("ws", [(-.36, 0, 1.88), (0, 0, 1.88), (.36, 0, 1.88)], .016, st, E)
    CU = K.empty("cu", (-.36, 0, 2.02), E)
    K.tube("ws", [(-.36, 0, 1.88), (-.36, 0, 2.02)], .010, st, E)
    for i in range(3):
        a = 2 * PI * i / 3
        K.tube("cu", [(0, 0, 0), (.15 * math.cos(a), .15 * math.sin(a), 0)], .007, st, CU)
        K.prim("uv_sphere", "cu", K.pbr("cup", R.RED, .3, coat=.8), CU, loc=(.17 * math.cos(a), .17 * math.sin(a), 0), radius=.050, segments=24, ring_count=16)
    VA = K.empty("va", (.36, 0, 2.02), E)
    K.tube("ws", [(.36, 0, 1.88), (.36, 0, 2.02)], .010, st, E)
    K.tube("va", [(-.16, 0, 0), (.14, 0, 0)], .008, st, VA)
    K.prim("cone", "va", K.pbr("cup", R.RED, .3, coat=.8), VA, loc=(.17, 0, 0), rot=(0, PI / 2, 0), radius1=.032, radius2=0, depth=.08, vertices=20)
    K.prim("cube", "va", K.pbr("cup", R.RED, .3, coat=.8), VA, loc=(-.17, 0, 0), scale=(.06, .004, .05), size=2)
    K.prim("cube", "ws", K.pbr("sol", (.01, .06, .12), .1, coat=1.), E, loc=(0, -.10, 1.28), rot=(.7, 0, 0), scale=(.24, .012, .17), size=2, bevel=.006)
    for x in (-.12, 0, .12):
        K.prim("cube", "ws", st, E, loc=(x, -.112, 1.27), rot=(.7, 0, 0), scale=(.003, .013, .165), size=2)
    K.prim("cube", "ws", K.pbr("wbx", (.92, .56, .10), .4, coat=.5), E, loc=(0, -.06, .82), scale=(.14, .09, .17), size=2, bevel=.02)
    return E, CU, VA


def gps(par, loc, s=1.):
    """The box with the green eye that goes into the stone."""
    E = K.empty("gp", loc, par)
    E.scale = (s,) * 3
    K.prim("cube", "gp", K.pbr("gpb", (.02, .06, .05), .3, coat=.7), E, scale=(.11, .075, .05), size=2, bevel=.015)
    K.prim("cube", "gp", K.pbr("gps", (.10, .80, .42), .3, emit=(.04, .80, .30), es=1.1), E, loc=(-.02, -.076, .005), scale=(.065, .004, .030), size=2)
    K.tube("gp", [(.08, 0, .04), (.08, 0, .16)], .008, K.pbr("5s", (.75, .78, .80), .15, 1.), E)
    K.prim("uv_sphere", "gp", K.pbr("cup", R.RED, .3, coat=.8), E, loc=(.08, 0, .17), radius=.016, segments=14, ring_count=10)
    return E


def rings(n=4, col=(.10, .80, .42)):
    return [K.prim("torus", "rg", K.pbr("rgr", col, .6, alpha=.6, emit=col, es=.8), None, major_radius=1., minor_radius=.035, major_segments=50) for _ in range(n)]


def s_cousins(S, T):
    """The year 2011. Richard Norris and his cousin Jim. A dusty car climbs out of the horizon and drops two men, a mast and far too much luggage; the mast stands up by itself, its cups begin to turn."""
    R.lake("noon", seed=150, sunx=-6)
    a, b_ = cousin((.10, .34, .28), (.74, .50, .22), (.72, .44, .26), True), cousin((.78, .34, .05), (.30, .30, .12), (.66, .38, .22))
    a[0].location, b_[0].location = (-.75, -.25, 0), (.85, -.10, 0)
    E, CU, VA = station((.10, .75, 0), 1.05)
    CR = K.empty("cr", (2.6, 3.4, 0))
    CR.rotation_euler.z = -.5
    cb, bk = K.pbr("crb", (.92, .50, .04), .25, coat=1.), K.pbr("5k", (.012, .012, .02), .3, coat=.6)
    K.prim("cube", "cr", cb, CR, loc=(0, 0, .72), scale=(1.05, .52, .26), size=2, bevel=.10)
    K.prim("cube", "cr", cb, CR, loc=(.18, 0, 1.16), scale=(.72, .47, .24), size=2, bevel=.13)
    K.prim("cube", "cr", K.pbr("jpw", (.03, .10, .10), .05, coat=1.), CR, loc=(.18, 0, 1.18), scale=(.62, .485, .15), size=2, bevel=.06)
    for x in (-.65, .65):
        for y in (-.50, .50):
            K.prim("torus", "cr", bk, CR, loc=(x, y, .30), rot=(PI / 2, 0, 0), major_radius=.21, minor_radius=.09, major_segments=40)
    q = random.Random(3)
    for i in range(6):
        K.prim("cube", "lg", K.pbr("lg%d" % (i % 3), ((.42, .15, .04), (.02, .30, .22), (.60, .10, .03))[i % 3], .6), CR, loc=(-.25 + .28 * (i % 4), q.uniform(-.2, .2), 1.50 + .22 * (i // 4)), rot=(0, 0, q.uniform(-.2, .2)), scale=(.15, .26, .11), size=2, bevel=.03)
    z = R.ziad((-2.0, .35, 0), .70)
    d = T.w(1) - T.w(0)

    def anim(t, lt, u):
        k = ease(seg(lt, .5, 1.3))
        E.rotation_euler.x = lerp(1.45, 0, k) + .05 * math.exp(-4 * max(0, lt - 1.3)) * math.sin(max(0, lt - 1.3) * 18)
        CU.rotation_euler.z, VA.rotation_euler.z = lt * 7 * k, .4 * math.sin(lt * 1.3)
        w1, w2 = seg(lt, d * .45, d * .5) * (1 - seg(lt, d * .74, d * .8)), seg(lt, d * .74, d * .80)
        for (G, H, A), w, s in ((a, w1, 1), (b_, w2, -1)):
            G.rotation_euler.z = s * .30
            H.rotation_euler = (.05 * math.sin(lt * 3), 0, .10 * math.sin(lt * 1.7 + s))
            A[0 if s > 0 else 1].rotation_euler = (lerp(-.15, -2.7, ease(w)) + .25 * math.sin(lt * 10) * w, 0, 0)
            A[1 if s > 0 else 0].rotation_euler.x = -.2
            G.location.z = .05 * abs(math.sin(lt * 7)) * w
        hands(z, HANG, ((.42, -.40, 1.18, .0, 1.), (-.32, -.36, 1.05, .1, .8)), ease(seg(lt, .3, .7)))
        K.face(z, brows=.5, lids=.15, jaw=T.amp(t, "Z"), yaw=.35, blink=lt - 1.8)
        S3.wear(z)
        cam((lerp(1.7, -.1, ease(u)), lerp(-3.7, -4.3, u), lerp(.5, 1.25, u)), (lerp(.15, .05, u), .3, lerp(1.0, 1.08, u)), 24, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_gps(S, T):
    """They put a tracking device into fifteen stones. A drill opens a round lid on the head of the stone, out comes a core like from an apple, in goes a box with a green eye, the lid closes; ping."""
    R.lake("dusk", seed=151)
    ST = R.stone(.50, seed=18, name="mdl", num=5)
    ST.location = (.45, .0, 0)
    HO = K.prim("cylinder", "ho", K.pbr("hol2", (.03, .012, .006), 1.), None, loc=(.45, .02, .618), radius=.15, depth=.012, vertices=44)
    LD = K.prim("cylinder", "ld", K.pbr("core", (.52, .36, .24), .8, bump=.6, bscale=12), None, radius=.145, depth=.12, vertices=44, bevel=.01)
    DR = K.empty("dr", (0, 0, 0))
    K.prim("cylinder", "dr", K.pbr("wbx", (.92, .56, .10), .4, coat=.5), DR, loc=(0, 0, .62), radius=.13, depth=.36, vertices=40, bevel=.03)
    K.tube("dr", [(-.30, 0, .70), (0, 0, .70), (.30, 0, .70)], .028, K.pbr("5k", (.012, .012, .02), .3, coat=.6), DR)
    BI = K.empty("bi", (0, 0, 0), DR)
    K.tube("bi", [(.05 * math.cos(9 * s), .05 * math.sin(9 * s), .46 * s) for s in np.linspace(0, 1, 30)], .022, K.pbr("5s", (.75, .78, .80), .15, 1.), BI)
    K.tube("bi", [(0, 0, 0), (0, 0, .46)], .028, K.pbr("5s", (.75, .78, .80), .15, 1.), BI)
    GP = gps(None, (0, 0, -5), 1.1)
    RG = rings()
    D = R.Dust(18, col=(.60, .42, .28), seed=5, size=.09)
    z = R.ziad((-1.05, .10, 0), .65)
    q = random.Random(3)
    BK = []
    for i in range(14):                                                                  # the others wait in the queue
        s = R.stone(.22 + .05 * q.random(), seed=40 + i % 5, name="q%d" % (i % 5))
        s.location, s.rotation_euler.z = (-2.9 + .62 * (i % 7) * 1.6, 2.4 + 1.1 * (i // 7) + q.uniform(-.1, .1), 0), q.uniform(-.5, .5)
        BK.append(s)

    def anim(t, lt, u):
        dn = ease(seg(lt, .1, .4)) * (1 - ease(seg(lt, 1.1, 1.35)))
        DR.location = (.45 + .006 * math.sin(lt * 70) * (dn > .9), .02, lerp(1.6, .52, dn) + 1.6 * seg(lt, 1.3, 1.6))
        BI.rotation_euler.z = -lt * 40
        HO.hide_render = lt < 1.05 or lt > 2.55
        c = ease(seg(lt, 1.1, 1.45))
        back = ease(seg(lt, 2.2, 2.5))
        p0, p1 = Vector((.45, .02, .575)), Vector((1.10, -.15, 1.05))
        LD.location = p0.lerp(p1, c * (1 - back)) + Vector((0, 0, .25 * math.sin(PI * (c if back == 0 else back))))
        LD.rotation_euler = (.6 * c * (1 - back), .4 * c * (1 - back), 0)
        LD.hide_render = lt < 1.05
        g = ease(seg(lt, 1.55, 2.1))
        GP.location = (.45, .02, lerp(1.35, .66 - .16 * g, g)) if 1.45 < lt < 2.5 else (0, 0, -5)
        GP.rotation_euler.z = 2.5 * (1 - g)
        D.move(t, (.45, -.05), (.1, -.2), dn * .5, 1.4)
        v = lt - 2.5
        for i, o in enumerate(RG):
            s = (v * .9 - i * .25)
            o.location = (.45, .02, .75 + .5 * max(0, s))
            r = .15 + .9 * max(0, s % 1) if v > 0 and s > 0 else .0001
            o.scale = (r, r, r * (1 - (s % 1)) if r > .001 else .0001)
        hands(z, HANG, ((.44, -.42, 1.16, .0, 1.), (-.30, -.36, 1.08, .1, .8)), ease(seg(lt, .2, .6)))
        K.face(z, brows=.5, lids=.12, jaw=T.amp(t, "Z"), yaw=.42, pitch=.12, blink=lt - 1.6)
        S3.wear(z)
        cam((lerp(-1.3, .5, ease(u)), lerp(-2.9, -3.1, u), lerp(.9, 1.45, u)), (lerp(.0, .15, u), .1, lerp(.85, .80, u)), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_phones(S, T):
    """Stones with telephones! And I have none! All round him it rings and blinks: green lights on every stone; he holds a banana to his ear."""
    R.lake("night", seed=152, key=.9)
    q = random.Random(5)
    GS, RG = [], rings(8)
    for i in range(8):
        x, y = ((-1.7, .3), (-1.05, 1.5), (-.1, 2.2), (.95, 1.5), (1.75, .5), (1.15, -.55), (-1.15, -.75), (2.4, 1.9))[i]
        s = R.stone(.24 + .06 * q.random(), seed=50 + i % 4, name="p%d" % (i % 4))
        s.location, s.rotation_euler.z = (x, y, 0), q.uniform(-.4, .4)
        GS.append((s, gps(s, (0, -.02, .40), 1.1), q.random()))
    b = R.burghi()
    BN = K.empty("bn", (0, 0, 0))
    n = 11
    K.tube("bn", [(.17 * math.cos(a) - .10, 0, .17 * math.sin(a)) for a in np.linspace(-1.15, 1.15, n)], .036, K.pbr("ban", (1, .66, .03), .4, coat=.5), BN, [.35, .8, 1, 1.05, 1.1, 1.1, 1.1, 1.05, 1, .8, .3])

    def anim(t, lt, u):
        for i, (s, g, p) in enumerate(GS):
            f = (lt * 1.4 + p) % 1
            s.rotation_euler.y = .05 * math.sin(lt * 60) * (f < .45)
            RG[i].location = s.location + Vector((0, 0, .62 + .3 * f))
            r = .08 + .30 * f
            RG[i].scale = (r, r, r * (1 - f))
        place(b, 0, .1, .02 * abs(math.sin(lt * 9)), .35 * math.sin(lt * 2.2))
        C.act(t, T.amp(t, "B"), look=(.7 * math.sin(lt * 3.5), -.2), wide=.7, brow=lerp(.9, -.8, seg(lt, 1.6, 2.)), yaw=.35 * math.sin(lt * 2.6), tilt=.12, arms=(.7, 2.1), blink=lt - 1.2)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        BN.location, BN.rotation_euler = h + Vector((.03, -.03, .10)), (0, -.2, 0)
        cam((lerp(1.6, -.2, ease(u)), lerp(-3.2, -3.7, u), lerp(.6, 1.35, u)), (0, .3, lerp(.92, .86, u)), 24, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_bus(S, T):
    """They were not allowed to use the stones of the lake. So they brought stones from outside. A small bus, stones at every window; they jump out one after the other with little suitcases."""
    R.lake("noon", seed=153, sunx=6.5)
    B = K.empty("bs", (.9, 1.1, 0))
    yl, gn, bk = K.pbr("bsy", (.95, .52, .03), .25, coat=1.), K.pbr("bsg", (.02, .30, .22), .25, coat=1.), K.pbr("5k", (.012, .012, .02), .3, coat=.6)
    K.prim("cube", "bs", yl, B, loc=(0, 0, .98), scale=(1.85, .62, .66), size=2, bevel=.16)
    K.prim("cube", "bs", gn, B, loc=(0, 0, .55), scale=(1.87, .64, .26), size=2, bevel=.10)
    K.prim("cube", "bs", K.pbr("chr", (1, .82, .50), .3, coat=.6), B, loc=(0, 0, .81), scale=(1.88, .645, .025), size=2, bevel=.01)
    for x in (-1.15, 1.15):
        for y in (-.60, .60):
            K.prim("torus", "bs", bk, B, loc=(x, y, .30), rot=(PI / 2, 0, 0), major_radius=.21, minor_radius=.09, major_segments=44)
            K.prim("cylinder", "bs", K.pbr("ckw", (1, .82, .50), .8), B, loc=(x, y, .30), rot=(PI / 2, 0, 0), radius=.13, depth=.12, vertices=36)
    WS = []
    for i in range(4):
        x = -.45 + .55 * i
        K.prim("cube", "bs", K.pbr("wdk", (.02, .06, .06), .1, coat=1.), B, loc=(x, -.60, 1.18), scale=(.22, .04, .22), size=2, bevel=.05)
        s = R.stone(.155, seed=60 + i, name="w%d" % i)
        s.parent = B
        for g in (-1, 1):
            K.prim("uv_sphere", "we", K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12), s, loc=(g * .045, -.125, .10), radius=.032, segments=16, ring_count=10)
            K.prim("uv_sphere", "we", K.pbr("5k", (.012, .012, .02), .3, coat=.6), s, loc=(g * .045, -.152, .10), radius=.014, segments=12, ring_count=8)
        WS.append((s, x))
    K.prim("cube", "bs", K.pbr("wdk", (.02, .06, .06), .1, coat=1.), B, loc=(-1.20, -.605, .88), scale=(.27, .04, .56), size=2, bevel=.04)
    J = []
    for i in range(5):
        s = R.stone(.20 + .02 * (i % 3), seed=60 + i % 4, name="w%d" % (i % 4))
        c = K.empty("sc", (.30, -.02, .02), s)
        K.prim("cube", "sc", K.pbr("lg%d" % (i % 3), ((.42, .15, .04), (.02, .30, .22), (.60, .10, .03))[i % 3], .6), c, loc=(0, 0, .09), scale=(.09, .04, .08), size=2, bevel=.015)
        K.tube("sc", [(-.04, 0, .17), (0, 0, .21), (.04, 0, .17)], .008, bk, c)
        J.append(s)
    z = R.ziad((-1.95, .05, 0), .75)
    d = T.we(3) - T.w(3)

    def anim(t, lt, u):
        a = ease(seg(lt, 0, .8))
        B.location = (lerp(4.5, .9, a), 1.1, .025 * abs(math.sin(lt * 16)) * (1 if a < 1 else .5))
        B.rotation_euler.y = .03 * math.exp(-4 * max(0, lt - .8)) * math.sin(max(0, lt - .8) * 14)
        for i, (s, x) in enumerate(WS):
            s.location = (x, -.55, 1.02 + .035 * abs(math.sin(lt * 6 + i)))
            s.rotation_euler.y = .12 * math.sin(lt * 5 + i)
        for i, s in enumerate(J):
            v = lt - .95 - i * (d - 1.0) / 5
            p = min(1, max(0, v / .45))
            x1, y1 = -1.05 + .62 * i, -.62 - .12 * (i % 2)
            s.location = (lerp(B.location.x - 1.2, x1, p), lerp(.35, y1, p), lerp(.35, 0, p) + 1.6 * p * (1 - p)) if v > 0 else (0, 0, -5)
            s.rotation_euler = (0, .10 * math.sin(max(0, v - .45) * 20) * math.exp(-5 * max(0, v - .45)), .2 * (i - 2))
        hands(z, HANG, ((.42, -.40, 1.22, .0, 1.), (-.32, -.36, 1.05, .1, .8)), ease(seg(lt, .6, 1.)))
        K.face(z, brows=.6, lids=.12, jaw=T.amp(t, "Z"), yaw=.40, blink=lt - 1.7)
        S3.wear(z)
        cam((lerp(-1.4, .4, ease(u)), lerp(-3.9, -4.4, u), lerp(.6, 1.25, u)), (lerp(.1, .05, u), .2, lerp(.88, .90, u)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_foreign(S, T):
    """Foreign players! One in a sombrero, one in a fur hat, one with a beret and a moustache; Burghi stamps the passports."""
    R.lake("dusk", seed=154)
    DK = K.empty("dk", (-.95, -.30, 0))
    wd = K.pbr("dwd", (.42, .17, .05), .45, coat=.4)
    K.prim("cube", "dk", wd, DK, loc=(0, 0, .52), scale=(.46, .26, .03), size=2, bevel=.012)
    for x in (-.40, .40):
        K.prim("cube", "dk", wd, DK, loc=(x, 0, .25), scale=(.03, .22, .25), size=2, bevel=.01)
    PB = K.empty("pb", (.05, -.05, .565), DK)
    K.prim("cube", "pb", K.pbr("psp", (.02, .22, .16), .5), PB, scale=(.13, .16, .012), size=2, bevel=.005)
    K.prim("cube", "pb", K.pbr("ppr", (1, .88, .64), .7), PB, loc=(0, 0, .013), scale=(.12, .15, .006), size=2)
    SM = K.prim("cylinder", "sm", K.pbr("bbn", (.70, .03, .01), .4), PB, loc=(0, 0, .021), radius=.055, depth=.003, vertices=8)
    ST = K.empty("st", (0, 0, 0))
    V.lathe("st", [(0, 0), (.075, 0), (.075, .05), (.03, .07), (.025, .14), (.05, .18), (.04, .22), (0, .23)], K.pbr("wsc", R.RED, .6), ST, n=40)
    P = []
    for i in range(3):
        s = R.stone((.30, .34, .28)[i], seed=60 + i, name="w%d" % i)
        for g in (-1, 1):
            r = (.30, .34, .28)[i]
            K.prim("uv_sphere", "we", K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12), s, loc=(g * .26 * r, -.80 * r, .72 * r), radius=.17 * r, segments=20, ring_count=14)
            K.prim("uv_sphere", "we", K.pbr("5k", (.012, .012, .02), .3, coat=.6), s, loc=((g * .26 - .05) * r, -.95 * r, .72 * r), radius=.07 * r, segments=14, ring_count=10)
        P.append(s)
    st = K.pbr("str", (.92, .60, .18), .8, bump=.8, bscale=30)
    H0 = K.empty("h0", (0, 0, .35), P[0])
    V.lathe("h0", [(0, .26), (.10, .24), (.16, .06), (.17, .0), (.44, .03), (.50, .10), (.49, .115), (.43, .05), (.18, .03)], st, H0, n=64)
    K.prim("torus", "h0", K.pbr("wsc", R.RED, .6), H0, loc=(0, 0, .04), major_radius=.172, minor_radius=.018, major_segments=50)
    H1 = K.empty("h1", (0, 0, .42), P[1])
    fu = K.pbr("fur", (.34, .15, .05), .95, bump=1., bscale=40)
    K.prim("uv_sphere", "h1", fu, H1, loc=(0, 0, .06), scale=(.25, .23, .17), segments=44, ring_count=26)
    K.prim("torus", "h1", K.pbr("fur2", (.62, .36, .15), .95, bump=1., bscale=40), H1, loc=(0, 0, .0), scale=(1, .95, 1.1), major_radius=.23, minor_radius=.075, major_segments=50)
    H2 = K.empty("h2", (.02, 0, .34), P[2])
    H2.rotation_euler.y = .25
    K.prim("uv_sphere", "h2", K.pbr("brt", (.55, .04, .015), .8, bump=.2, bscale=40), H2, loc=(.03, 0, .02), scale=(.24, .22, .065), segments=44, ring_count=20)
    K.tube("h2", [(.03, 0, .07), (.035, 0, .12)], .012, K.pbr("brt", (.55, .04, .015), .8, bump=.2, bscale=40), H2)
    for g in (-1, 1):
        K.tube("mu", [(0, -.262, .125), (g * .06, -.265, .110), (g * .12, -.245, .145)], .018, K.pbr("mst", (.12, .05, .02), .8, bump=.6, bscale=40), P[2], [1, 1, .3])
    b = R.burghi()

    def anim(t, lt, u):
        f = (lt * 1.55) % 1
        dn = ease(seg(f, .35, .5)) * (1 - ease(seg(f, .6, .8)))
        place(b, -1.0, .32, 0, .25)
        C.act(t, T.amp(t, "B"), look=(.6, -.2 - .5 * dn), wide=.7, brow=.7, yaw=.25, nod=.14 * dn, arms=(.6, 1.7 - .6 * dn), blink=lt - 1.)
        ST.location = (-.82, -.40, .59 + .30 * (1 - dn))
        ST.rotation_euler = (.2 * (1 - dn), .15 * (1 - dn), 0)
        for i, s in enumerate(P):
            s.location = (.25 + .72 * i, -.10 + .12 * i, .06 * abs(math.sin(lt * 6 + 1.3 * i)))
            s.rotation_euler = (0, .10 * math.sin(lt * 6 + 1.3 * i), -.2)
        SM.scale = (1, 1, 1)
        cam((lerp(1.5, .0, ease(u)), lerp(-2.7, -3.2, u), lerp(.5, 1.0, u)), (lerp(.2, .05, u), .0, lerp(.68, .75, u)), 26, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_boring(S, T):
    """Then they waited. The most boring experiment in history! Two camp chairs, a thermos, a chess game that has cobwebs; even the sun yawns: behind them the days go up and down like a window blind."""
    R.lake("noon", seed=155, sunx=-90)
    su = K.prim("uv_sphere", "su", K.pbr("sn2", (1, .84, .5), .6, emit=(1, .72, .30), es=5.), None, radius=.62, segments=40, ring_count=24)
    a, b_ = cousin((.10, .34, .28), (.74, .50, .22), (.72, .44, .26), True), cousin((.78, .34, .05), (.30, .30, .12), (.66, .38, .22))
    cv, wd = K.pbr("cvs", (.02, .30, .22), .8, bump=.4, bscale=60), K.pbr("dwd", (.42, .17, .05), .45, coat=.4)
    for (G, H, A), x, r in ((a, -.35, .55), (b_, 1.05, -.55)):
        G.location, G.rotation_euler.z = (x, .25, -.14), r
        CH = K.empty("ch", (x, .25, 0))
        CH.rotation_euler.z = r
        K.prim("cube", "ch", cv, CH, loc=(0, .02, .42), scale=(.30, .24, .02), size=2, bevel=.01)
        K.prim("cube", "ch", cv, CH, loc=(0, .27, .80), rot=(-.15, 0, 0), scale=(.30, .015, .20), size=2, bevel=.01)
        for s in (-.29, .29):
            K.tube("ch", [(s, -.22, 0), (s, .24, .46), (s, .30, 1.0)], .020, wd, CH)
            K.tube("ch", [(s, .26, 0), (s, -.22, .46)], .020, wd, CH)
    TB = K.empty("tb", (.35, -.15, 0))
    K.prim("cylinder", "tb", wd, TB, loc=(0, 0, .44), radius=.27, depth=.025, vertices=50, bevel=.008)
    K.tube("tb", [(0, 0, 0), (0, 0, .44)], .022, wd, TB)
    for i in range(8):
        for j in range(8):
            K.prim("cube", "cb", K.pbr("cb%d" % ((i + j) % 2), ((1, .80, .48), (.22, .07, .02))[(i + j) % 2], .4, coat=.4), TB, loc=(-.133 + .038 * i, -.133 + .038 * j, .458), scale=(.019, .019, .005), size=2)
    for x, y, h, c in ((-.10, .05, .07, 0), (.06, -.02, .09, 1), (.02, .10, .06, 0), (-.06, -.10, .08, 1), (.10, .09, .10, 0)):
        K.prim("cone", "ch", K.pbr("cb%d" % c, ((1, .80, .48), (.22, .07, .02))[c], .4, coat=.4), TB, loc=(x, y, .46 + h / 2), radius1=.017, radius2=.006, depth=h, vertices=20)
        K.prim("uv_sphere", "ch", K.pbr("cb%d" % c, ((1, .80, .48), (.22, .07, .02))[c], .4, coat=.4), TB, loc=(x, y, .465 + h), radius=.013, segments=14, ring_count=10)
    ST = R.bolt(.30)
    ST.location, ST.rotation_euler.z = (2.05, -.35, 0), -.2
    z = R.ziad((-1.55, .10, 0), .65)

    def anim(t, lt, u):
        h = PI * ((lt * .62 + .25) % 1)
        su.location = (-6.0 * math.cos(h), 9., .6 + 4.6 * math.sin(h))
        for (G, H, A), p in ((a, 0), (b_, 1.5)):
            n = max(0, math.sin(lt * 1.6 + p))
            H.rotation_euler = (.35 * n, 0, .15 * math.sin(lt * .8 + p))
            A[0].rotation_euler.x = A[1].rotation_euler.x = -.55
        hands(z, HANG, ((.36, -.40, 1.22, .3, .6), (-.32, -.36, 1.05, .1, .8)), ease(seg(lt, .8, 1.3)))
        K.face(z, brows=.5, lids=.25, jaw=T.amp(t, "Z"), yaw=lerp(.42, .1, seg(lt, 2.2, 2.6)), blink=lt - 1.9)
        S3.wear(z)
        cam((lerp(1.6, -.1, ease(u)), lerp(-3.4, -4.1, u), lerp(.55, 1.2, u)), (lerp(.2, .15, u), .1, lerp(.80, .92, u)), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_day(S, T):
    """A day has gone by. Lightning in the lead; and nobody behind her. The commentator's desk, microphone, a very small monitor; on the track one single stone."""
    R.lake("dusk", seed=156)
    DK = K.empty("dk", (-1.0, -.55, 0))
    K.prim("cube", "dk", K.pbr("dkg", (.02, .28, .20), .35, coat=.8), DK, loc=(0, 0, .33), scale=(.58, .24, .33), size=2, bevel=.04)
    K.prim("cube", "dk", K.pbr("plc", (1, .74, .36), .4, coat=.4), DK, loc=(0, -.01, .68), scale=(.64, .29, .025), size=2, bevel=.01)
    K.tube("dk", [(.20, -.05, .70), (.18, -.08, .84), (.10, -.10, .92)], .010, K.pbr("5s", (.75, .78, .80), .15, 1.), DK)
    K.prim("uv_sphere", "dk", K.pbr("cup", R.RED, .3, coat=.8), DK, loc=(.09, -.10, .94), scale=(.045, .045, .055), segments=24, ring_count=16)
    ST = R.bolt(.34)
    ST.location, ST.rotation_euler.z = (.95, .15, 0), -.2
    b = R.burghi()
    for y in (-.75, .95):
        K.prim("cube", "ln", K.pbr("lnw", (1, .80, .46), .8), None, loc=(1.2, y, .004), scale=(2.6, .035, .003), size=2)
    CW = R.Crowd(9, 2, (.9, 4.2, 0))

    def anim(t, lt, u):
        CW.move(t, .05, -.1)
        place(b, -1.0, -.05, 0, .35)
        C.act(t, T.amp(t, "B"), look=(.7, -.2), wide=.4, brow=lerp(.6, -.3, u), yaw=.25, arms=(.6, lerp(1.9, 1.2, u)), blink=lt - 1.3)
        cam((lerp(-1.7, .5, ease(u)), lerp(-3.2, -3.9, u), lerp(.7, 1.15, u)), (lerp(-.3, .05, u), .2, lerp(.82, .84, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_year(S, T):
    """A year has gone by. She is still warming up. Burghi has a beard of dust, on his cap a bird has built a nest, on the desk grows a cactus; the stone wears a sweat band and does nothing, with great care."""
    R.lake("dusk", seed=157)
    b = R.burghi()
    HD = bpy.data.objects["b_head"]
    m = K.pbr("bdg", (.62, .50, .36), .95, bump=1., bscale=30)
    q = random.Random(3)
    for i in range(18):
        s = i / 17
        K.prim("uv_sphere", "bd", m, HD, loc=(.13 * math.sin(i * 2.4) * (1 - s), -.26 - .02 * math.cos(i * 2.4), .02 - .55 * s), scale=(.085 * (1 - .75 * s), .05 * (1 - .6 * s), .10), segments=18, ring_count=12)
    NS = K.empty("ns", (0, .02, .47), HD)
    for i in range(20):
        a = q.uniform(0, 6.3)
        K.tube("ns", [(.15 * math.cos(a + d_), .15 * math.sin(a + d_), q.uniform(-.03, .05)) for d_ in (0, .7, 1.4)], .010, K.pbr("twg2", (.50, .26, .08), .9), NS)
    BI = K.empty("bi", (0, 0, .09), NS)
    K.prim("uv_sphere", "bi", K.pbr("brd2", (.85, .30, .03), .6), BI, scale=(.085, .10, .075), segments=28, ring_count=18)
    K.prim("uv_sphere", "bi", K.pbr("brd2", (.85, .30, .03), .6), BI, loc=(0, -.07, .08), radius=.055, segments=24, ring_count=16)
    K.prim("cone", "bi", K.pbr("gol", (1, .66, .22), .22, 1.), BI, loc=(0, -.14, .08), rot=(PI / 2, 0, 0), radius1=.018, radius2=0, depth=.05, vertices=14)
    for g in (-1, 1):
        K.prim("uv_sphere", "bi", K.pbr("5k", (.012, .012, .02), .3, coat=.6), BI, loc=(g * .035, -.108, .095), radius=.011, segments=10, ring_count=8)
    ST = R.bolt(.36)
    ST.location, ST.rotation_euler.z = (.75, -.05, 0), -.15
    DB = [K.empty("db", (.75 + x, -.62, 0)) for x in (-.55, .55)]                          # two tiny dumb-bells
    for E in DB:
        K.tube("db", [(-.10, 0, .07), (.10, 0, .07)], .016, K.pbr("5s", (.75, .78, .80), .15, 1.), E)
        for g in (-1, 1):
            K.prim("cylinder", "db", K.pbr("5k", (.012, .012, .02), .3, coat=.6), E, loc=(g * .11, 0, .07), rot=(0, PI / 2, 0), radius=.07, depth=.05, vertices=30, bevel=.012)
    CA = K.empty("ca", (-1.55, -.15, 0))                                                 # the cactus
    cg = K.pbr("cac", (.06, .32, .08), .6, bump=.8, bscale=16)
    K.tube("ca", [(0, 0, 0), (0, 0, .45), (0, 0, .85)], .12, cg, CA, [1, 1.1, .8])
    K.tube("ca", [(.08, 0, .40), (.27, 0, .42), (.28, 0, .66)], .065, cg, CA)
    K.prim("uv_sphere", "ca", K.pbr("ptl", (1, .58, .03), .5), CA, loc=(0, 0, .94), scale=(.07, .07, .045), segments=18, ring_count=12)

    def anim(t, lt, u):
        place(b, -.70, .05, 0, .55)
        C.act(t, T.amp(t, "B"), look=(.7, -.2), wide=.1, brow=-.3, yaw=.25 + .02 * math.sin(lt), tilt=.05, arms=(.4, lerp(.4, 1.3, ease(seg(lt, .8, 1.3)))), blink=9)
        BI.rotation_euler = (.25 * max(0, math.sin(lt * 7)), 0, .7 * math.sin(lt * 2))
        cam((lerp(1.5, -.1, ease(u)), lerp(-2.7, -3.3, u), lerp(.5, 1.05, u)), (lerp(.0, -.08, u), .0, lerp(.84, .90, u)), 26, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_million(S, T):
    """Because a stone moves for one moment out of every million moments. An hour-glass as high as a house; among a million grey grains one golden one; it falls, and everything else holds its breath."""
    R.lake("night", seed=158, key=.95)
    E = K.empty("hg", (.65, .75, 0))
    wd = K.pbr("dwd", (.42, .17, .05), .45, coat=.4)
    for z_ in (.08, 2.62):
        K.prim("cylinder", "hg", wd, E, loc=(0, 0, z_), radius=.86, depth=.14, vertices=70, bevel=.04)
    for a in (.6, 2.17, 3.74, 5.3):
        K.tube("hg", [(.74 * math.cos(a), .74 * math.sin(a), .1), (.70 * math.cos(a), .70 * math.sin(a), 1.35), (.74 * math.cos(a), .74 * math.sin(a), 2.6)], .035, K.pbr("gol", (1, .66, .22), .22, 1.), E)
    prof = [(.60, .16), (.66, .35), (.62, .65), (.40, .98), (.14, 1.24), (.075, 1.35), (.14, 1.46), (.40, 1.72), (.62, 2.05), (.66, 2.35), (.60, 2.54)]
    V.lathe("hg", prof, K.pbr("gls", (.75, .95, .85), .02, coat=1., alpha=.12), E, n=70)
    sd = K.pbr("hsd", (.46, .33, .22), .95, bump=1., bscale=50)
    UP = V.lathe("hg", [(0, 1.42), (.12, 1.46), (.38, 1.72), (.58, 2.02), (.57, 2.10), (.30, 2.06), (0, 2.0)], sd, E, n=60)
    V.lathe("hg", [(.60, .16), (.63, .38), (.40, .55), (.15, .74), (0, .80)], sd, E, n=60)
    GR = W.Dots(500, (.50, .36, .24), .1, "gr")
    q = random.Random(3)
    A0 = np.array([(q.gauss(0, .022), q.gauss(0, .022), q.random(), q.choice((.010, .014, .018))) for _ in range(500)])
    GO_ = K.prim("ico_sphere", "go", K.pbr("ggo", (1, .60, .06), .15, 1., emit=(1, .45, .02), es=1.6), None, subdivisions=2, radius=1)
    L = K.light("POINT", (0, 0, 0), 14, (1, .62, .14), .05)
    z = R.ziad((-1.35, .05, 0), .65)
    d = T.we(8) - T.w(8) + .3

    def anim(t, lt, u):
        h = d * .42                                                                      # the golden one passes the neck
        a = A0
        s = (a[:, 2] + lt * 1.3) % 1
        stop = 1. if lt < h - .1 or lt > h + .75 else 0.
        s = s if stop else (a[:, 2] + (h - .1) * 1.3) % 1
        GR.set(np.stack([.65 + a[:, 0], .75 + a[:, 1], 1.36 - .62 * s ** 1.6], 1), a[:, 3])
        v = lt - h
        zz = 1.60 - .24 * seg(lt, h - .5, h) if v < 0 else max(.84, 1.36 - .9 * max(0, v) ** 2 * 1.6)
        GO_.location = (.65, .75 - .11 * (v > 0) - .16 * seg(lt, h, h + .2), zz)
        r = .035 + .035 * seg(lt, h - .3, h)
        GO_.scale = (r, r, r)
        GO_.rotation_euler = (lt * 4, lt * 3, 0)
        L.location = GO_.location + Vector((0, -.2, 0))
        hands(z, HANG, ((.42, -.42, 1.30, .3, .5), (-.32, -.36, 1.05, .1, .8)), ease(seg(lt, .2, .7)))
        K.face(z, brows=lerp(.3, .9, seg(lt, h - .2, h + .1)), lids=.12, jaw=T.amp(t, "Z"), yaw=.42, blink=lt - 3.2)
        S3.wear(z)
        cam((lerp(-1.3, .5, ease(u)), lerp(-3.7, -3.4, u), lerp(.7, 1.45, u)), (lerp(.0, .20, u), .3, lerp(1.22, 1.30, u)), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_dry(S, T):
    """My eye... my eye has dried out. Very close: two eyeballs with cracks like the lake; a tiny lizard walks over one of them with a watering can."""
    R.lake("dusk", seed=159)
    b = R.burghi()
    HD = bpy.data.objects["b_head"]
    q = random.Random(8)
    E, H, AR = R.lizard((.90, .42, .05), s=.34)
    CN = K.empty("cn", (0, 0, 0))
    K.prim("cylinder", "cn", K.pbr("cng", (.02, .32, .24), .3, coat=.8), CN, radius=.030, depth=.055, vertices=24, bevel=.004)
    K.tube("cn", [(-.028, 0, -.01), (-.075, 0, .03)], .007, K.pbr("cng", (.02, .32, .24), .3, coat=.8), CN)
    DR = W.Dots(30, (.55, .92, .86), .6, "dr")
    A0 = np.array([(q.gauss(0, .006), q.random(), q.choice((.0035, .005))) for _ in range(30)])

    def anim(t, lt, u):
        place(b, 0, 0, 0, .05)
        C.act(t, T.amp(t, "B"), look=(.2 * math.sin(lt * 9), .05 * math.sin(lt * 13)), wide=1., brow=-.9, yaw=.05, nod=.02, tilt=.04 * math.sin(lt * 3), arms=(1.1, 1.1), blink=9, shake=.15)
        bpy.context.view_layer.update()
        M = HD.matrix_world
        x = lerp(.30, .13, ease(seg(lt, .2, 1.0)))
        top = M @ Vector((x, -.20, .40))
        E.location = top + Vector((0, 0, .004 * abs(math.sin(lt * 16)) * (lt < 1.)))
        E.rotation_euler = (0, 0, -1.2)
        tip = seg(lt, 1.0, 1.3)
        CN.location = top + Vector((-.035, -.03, .085))
        CN.rotation_euler = (0, -.9 * tip, 0)
        s = (A0[:, 1] + lt * 2.2) % 1
        DR.set(np.stack([top.x - .115 - .02 * s + A0[:, 0], np.full(30, top.y - .055) + A0[:, 0], top.z + .085 - .13 * s * s], 1), A0[:, 2] * (tip > .8) + .0001)
        cam((lerp(.75, .20, ease(u)), lerp(-1.75, -1.45, ease(u)), lerp(1.42, 1.50, u)), (lerp(.0, .08, u), 0, lerp(1.22, 1.32, u)), 28, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_weather(S, T):
    """Don't close it. The weather changes tonight. Behind the two, over the mountains, a wall of cloud with lightning in its belly rolls over the stars; the cups of the station spin faster and faster."""
    R.lake("night", seed=160, key=.7)
    E, CU, VA = station((1.35, .55, 0), 1.)
    q = random.Random(9)
    cl = K.pbr("cld", (.10, .15, .16), .95, bump=.4, bscale=3)
    CL = []
    for i in range(46):
        o = K.prim("uv_sphere", "cd", cl, None, loc=(q.uniform(-22, 22), q.uniform(25, 29), q.uniform(9, 17)), scale=(q.uniform(1.8, 3.8), 1.6, q.uniform(1.1, 2.2)), segments=24, ring_count=16)
        CL.append((o, o.location.copy(), q.uniform(0, 6)))
    LG = [K.light("POINT", (x, 23.5, z_), 0, (1, .84, .50), .8) for x, z_ in ((-9, 10), (4, 12), (12, 10))]
    z = R.ziad((-.55, .0, 0), .15)
    b = R.burghi()
    ST = R.bolt(.28)
    ST.location, ST.rotation_euler.z = (.62, -.60, 0), -.2

    def anim(t, lt, u):
        CU.rotation_euler.z = 2 * lt + 3.2 * lt * lt
        VA.rotation_euler.z = 1.6 + .5 * math.sin(lt * 5)
        for o, p, a in CL:
            o.location = (p.x + .5 * lt, p.y, p.z + 6 * (1 - ease(seg(lt, 0, 3.5))) + .3 * math.sin(lt + a))
        for i, L in enumerate(LG):
            f = sum(math.exp(-9 * (lt - x)) for x in (.7 + .5 * i, 2.1 + .37 * i) if lt > x)
            L.data.energy = 26000 * f
        k = ease(seg(lt, .1, .5))
        hands(z, HANG, ((.26, -.44, 1.12, .2, .8), (-.32, -.36, 1.05, .1, .8)), k)
        K.face(z, brows=.3, lids=.18, jaw=T.amp(t, "Z"), yaw=lerp(-.25, .15, u), blink=lt - 1.5)
        S3.wear(z)
        place(b, -1.45, -.15, 0, .45)
        C.act(t, 0, look=(.6, .3), wide=1., brow=.2, yaw=.2, nod=-.05, arms=(.6, .7), blink=9)
        cam((lerp(1.1, -.2, ease(u)), lerp(-3.3, -4.0, u), lerp(1.2, .75, u)), (lerp(-.05, -.02, u), .3, lerp(1.0, 1.30, u)), 23, roll=lerp(.04, -.05, u))
        return {}
    return anim
