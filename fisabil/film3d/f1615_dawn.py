"""FILM 16, scene 15: end of the night.

Lines: 0 B and so we come to the end of our programme | 1 Z Burghi, look at the water! quickly! |
(a back as long as a street, a breath like a tower; it sinks; it hums the jingle)
2 B was that he?! | 3 Z we will never know | 4 B he sang the song of my programme! | 5 Z I think he was complaining about it |
6 Z and you, if the whole sea heard you... what would you say to it? | 7 B write it in the comments! and follow us, for the line is open! |
8 Z and in the next film... a red waterfall comes out of the heart of the ice! | 9 B red?! and who wounded the ice? | 10 Z that is what everybody asked who saw it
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
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_bye)), dict(t0=w(1) - .3, f=live(s_window)), dict(t0=e(1) + .2, f=live(s_back)), dict(t0=w(2) - .3, f=live(s_wet)), dict(t0=w(3) - .3, f=live(s_never)), dict(t0=w(4) - .3, f=live(s_song)), dict(t0=w(5) - .3, f=live(s_complain)),
            dict(t0=w(6) - .3, f=live(s_you)), dict(t0=w(7) - .3, f=live(s_open)), dict(t0=w(8) - .3, f=live(s_falls)), dict(t0=w(9) - .3, f=live(s_red)), dict(t0=w(10) - .3, f=live(s_all))]


def dawn(amp=.25, col=(.030, .15, .105), x=60, y1=70):
    """Morning over the sea: gold at the edge, green above. Returns the Sea."""
    K.world((.10, .085, .042), 1)
    H_.gradient((0, 120, -52), (420, 170), [(0, (.03, .06, .035)), (.29, (.34, .20, .045)), (.325, (1.0, .60, .15)), (.42, (.74, .54, .20)), (.60, (.22, .38, .22)), (1, (.03, .19, .15))], 1.)
    K.light("SUN", (-12, 30, 7), 2.6, (1, .66, .26), .05, (0, 0, 0))
    K.light("AREA", (5, -7, 9), 900, (.46, 1, .74), 5, (0, 6, 1)).visible_glossy = False
    return D.Sea(amp, col, x=x, y1=y1)


def morning():
    """Before the studio's windows: no moon, no stars, a gold morning in front of the night sky."""
    for o in [o for o in bpy.data.objects if o.name.split(".")[0] in ("moo", "str")]:
        bpy.data.objects.remove(o)
    H_.gradient((0, 54, -26), (260, 90), [(0, (.03, .08, .05)), (.30, (.30, .20, .05)), (.345, (1., .58, .13)), (.46, (.62, .48, .18)), (.7, (.12, .28, .17)), (1, (.03, .15, .12))], .9)


def s_bye(S, T):
    """And so we come to the end of our programme. The first gold comes through the windows; Burghi puts a small knitted hat over the microphone, like a child that goes to bed, and lays his papers together."""
    tk = D.studio(seed=2, sign=True, look=False)
    morning()
    K.light("AREA", (-2.6, 4.6, 2.6), 170, (1, .64, .22), 1.6, (0, .4, 1.0)).visible_glossy = False
    b = D.burghi()
    MC = D.Mic((.42, .02, .80))
    HT = K.empty("hat", (0, 0, 0))
    wl = R.mat("wol", (.06, .36, .17), .95, bump=.9, bscale=30, col2=(.72, .50, .10), cscale=.5)
    V.lathe("ht", [(.105, 0), (.112, .02), (.108, .06), (.09, .13), (.05, .19), (0, .21)], wl, HT, n=60)
    K.prim("torus", "ht", D.CREAM(), HT, loc=(0, 0, .012), major_radius=.106, minor_radius=.020, major_segments=50)
    K.prim("ico_sphere", "ht", D.CREAM(), HT, loc=(0, 0, .225), radius=.038, subdivisions=3)
    D.key(1.6, (.1, .3, 1.2))

    def anim(t, lt, u):
        tk(t, on=1.)
        k = ease(seg(u, .10, .55))
        bu(T, t, lt, b, .02, .85, -.05, look=(.5, -.35 * k), wide=.05, brow=.4, nod=.06, tilt=.06 * math.sin(lt * 1.4), arms=(1.2, lerp(2.2, 1.45, k)), blink=lt - 1.5)
        bpy.context.view_layer.update()
        HT.location = Vector((.42, .30, 1.72)).lerp(Vector((.42, .02, 1.24)), k)
        HT.rotation_euler = (.25 * (1 - k), .15 * math.sin(lt * 4) * (1 - k), 0)
        cam((lerp(-.8, .55, ease(u)), lerp(-1.95, -1.65, u), lerp(1.5, 1.35, u)), (.12, .4, 1.22), 29, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_window(S, T):
    """Burghi, look at the water! Quickly! Ziad tears the window open, half out of it already, one arm behind him waves and waves; the papers fly up."""
    tk = D.studio(seed=2, sign=False, look=False, bench=False)
    morning()
    K.light("AREA", (-2.0, 4.8, 2.8), 230, (1, .64, .22), 1.6, (0, 1.4, 1.2)).visible_glossy = False
    z = D.ziad((.25, 1.75, 0), PI - .5)
    b = D.burghi()
    PA = [K.prim("cube", "pa", D.CREAM(), None, scale=(.09, .002, .12), size=2) for _ in range(26)]
    A = np.random.default_rng(3).random((26, 4))
    D.key(1.6, (.1, 1.2, 1.2))

    def anim(t, lt, u):
        tk(t)
        s = math.sin(lt * 11)
        z.rotation_euler.z = lerp(PI, PI - 1.9, ease(seg(u, .25, .45)))
        zi(T, t, z, (.38, -.46, 1.36, -1.3, .5), (-.46, .02 - .10 * s, 1.50 + .10 * s, -1.5, .3), 1., brows=.9, lean=.10, yaw=-.35, blink=9)
        bu(T, t, lt, b, lerp(-1.6, -.65, ease(seg(u, .3, .8))), 1.0, .4, z=.05 * abs(math.sin(lt * 9)), look=(.7, .4), wide=1., brow=.7, arms=(1.6, 2.2), blink=9)
        for e, (a, q, c, d) in zip(PA, A):
            f = min(1, max(0, u * 1.35 - .3 * d))
            e.location = (.9 * (a - .5) * (1 + 1.6 * f), 1.3 - 1.7 * f * q, .85 + 1.7 * c * f + .2 * math.sin(lt * 5 + 9 * a))
            e.rotation_euler = (lt * 4 * a + 6 * q, lt * 3 * c, 6 * d)
            e.scale = (.09, .002, .12) if f > 0 else (1e-4,) * 3
        cam((lerp(-1.0, .9, ease(u)), lerp(-1.6, -1.0, u), lerp(1.3, 1.6, u)), (0, 1.5, 1.34), 26, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_back(S, T):
    """(no words) Beside the lighthouse rises a back; it comes and comes and does not stop, as long as a street; at the front a breath goes up like a tower and stands gold in the first sun; far behind at last a small fin; it sinks; the water closes."""
    SE = dawn()
    LH, bm = D.lighthouse()
    LH.location, LH.scale = (-5.6, 15, 0), (.9,) * 3
    n, m = 150, 40
    BK = K.mesh("bk", [(0, 0, 0)] * (n * m), [(j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i) for j in range(n - 1) for i in range(m - 1)], R.mat("bkm", (.050, .125, .105), .18, bump=.22, bscale=3, col2=(.13, .24, .19), cscale=1.4, coat=1.), None)
    FN = K.empty("fn", (0, 0, 0))
    K.mesh("fn", [(-.55, -.05, 0), (.45, -.03, 0), (.50, 0, .52), (.30, 0, .50), (-.55, .05, 0), (.45, .03, 0)], [(0, 1, 2, 3), (4, 3, 2, 5), (0, 3, 4), (1, 5, 2)], R.mat("bkm2", (.050, .125, .105), .2, coat=1.), FN)
    SP = W.Dots(900, (1, .80, .46), 1.1, "sp")
    FO = W.Dots(500, (1, .92, .74), .5, "fo")
    A = np.random.default_rng(3).random((900, 4))
    X = np.linspace(-13, 13, n)
    TH = np.linspace(-.15, PI + .15, m)

    def anim(t, lt, u):
        SE.tick(t)
        up = ease(seg(u, .02, .30)) * (1 - ease(seg(u, .74, .98)))
        sl = lerp(5.5, -4.5, u)
        V_ = np.zeros((n, m, 3))
        q = (X + 13) / 26
        p = np.sin(PI * np.clip(q, 0, 1)) ** .55
        for i, a in enumerate(TH):
            V_[:, i, 0] = X + sl
            V_[:, i, 1] = 7.2 + 1.9 * p * math.cos(a)
            V_[:, i, 2] = -1.75 + 1.05 * up + 1.45 * p * math.sin(a) + .10 * math.sin(a * 1.) * np.sin(X * .5 - lt)
        BK.data.vertices.foreach_set("co", V_.astype(np.float32).ravel())
        BK.data.update()
        FN.location, FN.scale = (8.3 + sl, 7.2, -1.75 + 1.05 * up + 1.45 * .80 - .05), (1.1,) * 3
        o = np.array((-7.2 + sl * 1.0, 7.1, .55))
        k = lt - 1.1
        f = np.clip((k - 1.0 * A[:, 0]) / 1.9, 0, 1)
        r = .06 + .85 * f * A[:, 1]
        an = 2 * PI * A[:, 2]
        SP.set(np.column_stack([o[0] + r * np.cos(an) + .5 * f, o[1] + r * np.sin(an), o[2] + (3.4 + 1.4 * A[:, 3]) * (1.9 * f - 1.05 * f * f)]), (.014 + .035 * A[:, 1]) * (f > 0) * (1 - f) ** .5)
        fx = lerp(-12, 12, A[:500, 0])
        FO.set(np.column_stack([fx + sl, 5.25 + .35 * A[:500, 1] - .3 * A[:500, 2] + .8 * (np.abs(fx) / 13) ** 3, .06 + .10 * A[:500, 2] * abs(math.sin(lt * 3))]), (.02 + .05 * A[:500, 3]) * up)
        cam((lerp(-2.6, 1.6, ease(u)), lerp(-4.6, -5.6, u), lerp(1.5, 3.0, u)), (lerp(-1.8, .6, u), 8, lerp(1.9, 1.5, u)), 22, roll=lerp(-.05, .04, u))
        return {}
    return anim


def two_out(S):
    """The two on the gallery of the lighthouse, seen from outside: a rail, warm windows behind them, morning on their faces."""
    K.world((.10, .085, .042), 1)
    H_.gradient((0, 40, -16), (170, 60), [(0, (.10, .16, .08)), (.30, (.40, .30, .09)), (.45, (.34, .42, .20)), (1, (.04, .22, .17))], .9)
    K.prim("cylinder", "gw", R.mat("gwl", (.70, .58, .34), .8, bump=.3, bscale=6), None, loc=(0, 3.2, 1.0), radius=1.9, depth=2.4, vertices=90)
    wn = K.pbr("gwn", (.9, .55, .15), .3, emit=(1, .52, .10), es=.9)
    for a in (-.62, 0, .62):
        x, y = 1.90 * math.sin(a), 3.2 - 1.90 * math.cos(a)
        K.prim("cube", "gw", wn, None, loc=(x, y, 1.45), rot=(0, 0, a), scale=(.38, .02, .52), size=2)
        for d in (-.41, .41):
            K.prim("cube", "gw", D.WOOD(), None, loc=(x + d * math.cos(a), y + d * math.sin(a) - .02, 1.45), rot=(0, 0, a), scale=(.045, .045, .60), size=2, bevel=.01)
        for d in (-.56, .56):
            K.prim("cube", "gw", D.WOOD(), None, loc=(x, y - .02, 1.45 + d), rot=(0, 0, a), scale=(.45, .05, .045), size=2, bevel=.01)
    K.prim("cylinder", "gw", D.WOOD(), None, loc=(0, 3.2, -.04), radius=3.7, depth=.08, vertices=120)
    for z in (.42, .82):
        K.tube("rl", [(3.55 * math.sin(a), 3.2 - 3.55 * math.cos(a), z) for a in np.linspace(-1.1, 1.1, 50)], .028 if z > .5 else .016, D.BRASS())
    for a in np.linspace(-1.1, 1.1, 15):
        K.tube("rl", [(3.55 * math.sin(a), 3.2 - 3.55 * math.cos(a), 0), (3.55 * math.sin(a), 3.2 - 3.55 * math.cos(a), .82)], .016, D.BRASS())
    K.light("AREA", (-3.2, -4.2, 2.4), 420, (1, .72, .34), 1.8, (0, .6, 1.2)).visible_glossy = False
    K.light("AREA", (3.6, -3.0, 3.4), 210, (.46, 1, .74), 1.8, (0, .6, 1.2)).visible_glossy = False


def s_wet(S, T):
    """Was that he?! The two on the gallery, wet from top to toe, water still runs down them; a herring sits in Burghi's headphones."""
    two_out(S)
    z, b = D.ziad((-.48, .55, 0), .15), D.burghi()
    F_ = D.Herring(.62)
    DR = W.Dots(260, (.72, 1, .86), .7, "dr")
    A = np.random.default_rng(2).random((260, 4))

    def anim(t, lt, u):
        zi(T, t, z, (.26, -.38, .92, -1.2, .6), (-.26, -.38, .92, -1.2, .6), 1., brows=1., yaw=-.35, blink=lt - .5)
        bu(T, t, lt, b, .48, .55, -.15, look=(-.5, .2), wide=1.3, brow=1., tilt=.05 * math.sin(lt * 5), arms=(1.6, 1.6), blink=lt - 1.0)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        F_.E.location = H @ Vector((.05, .0, .70))
        F_.E.rotation_euler = (0, .15 + .1 * math.sin(lt * 11), .4)
        F_.bend(lt * 16, .5)
        f = (lt * 1.5 + A[:, 0]) % 1
        i = np.arange(260) % 2
        an = 2 * PI * A[:, 1]
        P = np.column_stack([np.where(i, .48, -.48) + (.18 + .30 * i) * np.cos(an), .55 + .32 * np.sin(an) - .1, (1.0 + .75 * A[:, 2]) - 1.4 * f * f])
        DR.set(P, (.007 + .010 * A[:, 3]) * (P[:, 2] > 0) * (1 - .5 * u))
        cam((lerp(-.9, .6, ease(u)), lerp(-2.9, -2.4, u), lerp(1.2, 1.5, u)), (0, .5, 1.24), 27, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_never(S, T):
    """We will never know. From behind the two: before them the empty morning sea, gold; only one great smooth round spot on the water, the footprint of a whale, slowly goes away."""
    SE = dawn(.16)
    z, b = D.ziad((-.45, .9, .6), PI), D.burghi()
    for h in (1.02, 1.42):
        K.tube("rl", [(x, 1.45, h) for x in (-6, 0, 6)], .028 if h > 1.2 else .016, D.BRASS())
    for i in range(23):
        K.tube("rl", [(-5.5 + .5 * i, 1.45, .55), (-5.5 + .5 * i, 1.45, 1.42)], .016, D.BRASS())
    K.prim("cube", "dk", D.WOOD(), None, loc=(0, 0, .54), scale=(7, 1.55, .05), size=2)
    SE.o.location.z = -1.4
    FP = K.prim("cylinder", "fp", K.pbr("fpm", (.10, .30, .20), .03, coat=1., alpha=.75), None, loc=(.5, 12, -1.15), radius=2.0, depth=.02, vertices=90)
    RG = [K.prim("torus", "fr", K.pbr("frm", (1, .8, .45), .3, emit=(1, .72, .30), es=.5), None, loc=(.5, 12, -1.14), major_radius=1, minor_radius=.010, major_segments=120) for _ in range(4)]
    K.light("AREA", (-3, -3, 4.2), 160, (1, .74, .38), 2, (0, .9, 1.7)).visible_glossy = False

    def anim(t, lt, u):
        SE.tick(t * .7)
        zi(T, t, z, None, None, 1., brows=0, yaw=-.25, tilt=.05 * math.sin(lt * .8), blink=9)
        bu(T, t, lt, b, .45, .9, PI + .1, z=.6, look=(0, 0), wide=.3, tilt=-.10 * ease(seg(u, .3, .7)), arms=(1.0, 1.0), blink=9)
        s = 1 + .35 * u
        FP.scale = (s, s, 1)
        for i, r in enumerate(RG):
            f = (lt * .18 + i / 4) % 1
            r.scale = (2.0 * s + 3 * f, 2.0 * s + 3 * f, 1 - f + .01)
        cam((lerp(-1.6, .7, ease(u)), lerp(-3.2, -2.5, u), lerp(2.5, 2.2, u)), (0, 6, lerp(1.0, 1.15, u)), 26, roll=lerp(.04, -.03, u))
        return {}
    return anim


def s_song(S, T):
    """He sang the song of my programme! Burghi, wet and proud, one claw on his bow tie, conducts the sea with the other; a tail beats out there in time."""
    two_out(S)
    b, z = D.burghi(), D.ziad((-.85, 1.0, 0), .5)
    gd = K.pbr("nt", (.95, .55, .08), .3, .4, emit=(1, .46, .04), es=.9)
    NT = []
    for i in range(9):
        e = K.empty("nt", (0, 0, 0))
        K.prim("uv_sphere", "nt", gd, e, rot=(0, -.4, 0), scale=(.050, .025, .036), segments=24, ring_count=14)
        K.tube("nt", [(.045, 0, .01), (.045, 0, .20)], .008, gd, e)
        K.tube("nt", [(.045, 0, .20), (.09, 0, .16), (.10, 0, .10)], .010, gd, e, [1.4, 1., .3])
        NT.append(e)

    def anim(t, lt, u):
        s = math.sin(lt * 6)
        zi(T, t, z, None, (-.30, -.30, 1.10, -1.2, .5), 1., brows=-.1, yaw=-.4, blink=lt - 1.2)
        bu(T, t, lt, b, .10, .45, .1 * s, z=.04 * abs(s), look=(.2, .5), wide=.5, brow=.9, tilt=.12 * s, arms=(1.35, 2.25 + .45 * s), blink=lt - 1.7)
        for i, e in enumerate(NT):
            f = (lt * .45 + i / 9) % 1
            e.location = (.75 + .7 * f + .10 * math.sin(lt * 3 + i), .2, .9 + 1.2 * f)
            e.rotation_euler.y = .3 * math.sin(lt * 4 + i)
            k = min(1, f * 6) * min(1, (1 - f) * 5) + 1e-4
            e.scale = (k,) * 3
        cam((lerp(.9, -.4, ease(u)), lerp(-2.5, -2.1, u), lerp(1.05, 1.4, u)), (.12, .5, 1.2), 28, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_complain(S, T):
    """I think he was complaining about it. In Ziad's head: the whale under water with a sour face, a pillow tied round its head with a belt over the ears, one lid down."""
    tk = D.deep(1.3, "gold", 160, ((-6, 6), (-3, 9), (-3, 5)))
    H = D.Whale(1.0, D.MIXED, 1, (2.9, 3.2, .0), .28)
    D.key(4.2, (-.4, 2, .1))
    pm = R.mat("pil", (.80, .72, .46), .95, bump=.35, bscale=10)
    for s in (-1, 1):
        p = Vector(H.eye(s)) + Vector((.78, .16 * s, .20))
        o = K.prim("cube", "pi", pm, H.E, loc=p, rot=(0, .15, -.12 * s), scale=(.52, .16, .40), size=2, bevel=.15)
        for dx in (-1, 1):
            for dz in (-1, 1):
                K.prim("uv_sphere", "pi", pm, H.E, loc=p + Vector((dx * .50, 0, dz * .38)), radius=.07, segments=16, ring_count=10)
    c = Vector(H.eye(1)) + Vector((.78, 0, 0))
    ry = c.y + .36
    K.tube("pi", [(c.x, ry * math.cos(a), c.z + .10 + 1.02 * math.sin(a)) for a in np.linspace(0, 2 * PI, 50)], .055, D.REDB(), H.E)
    BB = W.Dots(24, (1, .9, .62), .6, "bub")

    def anim(t, lt, u):
        tk(t)
        H.bend(lt * 1.3, .12)
        s = math.sin(lt * 7) * math.exp(-((u - .5) / .18) ** 2)
        H.E.rotation_euler = (0, 0, .28 + .05 * s)
        H.look(-.3 + .6 * seg(u, .4, .6), .5, .48, 0)
        BB.set([(-2.4 + .2 * math.sin(i * 2.3), 1.9 + .2 * math.cos(i), -.4 + 2.2 * ((lt * .5 + i / 24) % 1)) for i in range(24)], .035)
        cam((lerp(-2.9, -.7, ease(u)), lerp(-3.0, -2.7, u), lerp(.6, .1, u)), (lerp(-1.1, -.9, u), 2.2, .08), 27, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_you(S, T):
    """And you, if the whole sea heard you... what would you say to it? Ziad holds the old microphone, still with its woollen hat on, over the rail and out to us; behind it, deep, gold green, waits the whole sea."""
    two_out(S)
    z, b = D.ziad((-.10, .55, 0), .0), D.burghi()
    MC = D.Mic((0, 0, 0))
    HT = K.empty("hat", (0, 0, 0))
    wl = R.mat("wol", (.06, .36, .17), .95, bump=.9, bscale=30, col2=(.72, .50, .10), cscale=.5)
    V.lathe("ht", [(.105, 0), (.112, .02), (.108, .06), (.09, .13), (.05, .19), (0, .21)], wl, HT, n=60)
    K.prim("torus", "ht", D.CREAM(), HT, loc=(0, 0, .012), major_radius=.106, minor_radius=.020, major_segments=50)
    K.prim("ico_sphere", "ht", D.CREAM(), HT, loc=(0, 0, .225), radius=.038, subdivisions=3)
    ME = MC.E

    def anim(t, lt, u):
        k = ease(seg(u, .30, .55))
        zi(T, t, z, (.20, lerp(-.36, -.60, k), lerp(1.02, 1.14, k), -1.3, .5), None, 1., brows=.5, lean=.05 + .07 * k, blink=lt - 2.1)
        bpy.context.view_layer.update()
        p = z.matrix_world @ Vector((.18, lerp(-.42, -.68, k), lerp(.72, .84, k)))
        ME.location, ME.rotation_euler = p, (.35 * k, 0, 0)
        ME.scale = (.95,) * 3
        bpy.context.view_layer.update()
        HT.matrix_world = ME.matrix_world @ Matrix.Translation((0, 0, .44))
        bu(T, t, lt, b, .85, .95, -.35, look=(-.4, -.1), wide=.4, brow=.6, tilt=-.10, arms=(1.2, 1.2), blink=lt - 1.3)
        cam((lerp(-.75, .20, ease(u)), lerp(-2.5, -2.1, u), lerp(1.25, 1.5, u)), (.05, .3, 1.28), 29, roll=lerp(-.05, .03, u))
        return {}
    return anim


def s_open(S, T):
    """Write it in the comments! And follow us, for the line is open! Burghi lifts both red telephones over his head, the receivers dangle and swing; the lamp sign glows; bottles with letters come riding on the waves behind him."""
    SE = dawn(.30)
    K.prim("cube", "dk", D.WOOD(), None, loc=(0, .3, -.06), scale=(3.2, 1.3, .06), size=2, bevel=.02)
    for i in range(14):
        K.prim("cube", "dk", R.mat("dkl", (.12, .055, .018), .9), None, loc=(-3.0 + .46 * i, .3, .002), scale=(.012, 1.3, .003), size=2)
    b = D.burghi()
    P1, P2 = D.Phone((0, 0, 0), 1.1), D.Phone((0, 0, 0), 1.1)
    gl = K.pbr("gls", (.30, .85, .50), .04, coat=1., alpha=.45)
    BO = []
    q = random.Random(3)
    for i in range(12):
        e = K.empty("bo", (0, 0, 0))
        V.lathe("bo", [(0, -.30), (.10, -.29), (.115, -.22), (.115, .06), (.05, .18), (.045, .30), (.0, .31)], gl, e, n=40)
        K.prim("cylinder", "bo", D.CREAM(), e, loc=(0, 0, -.08), radius=.045, depth=.28, vertices=24)
        K.prim("cylinder", "bo", D.WOOD(), e, loc=(0, 0, .33), radius=.045, depth=.09, vertices=20)
        BO.append((e, q.uniform(-4.5, 4.5), q.uniform(2.6, 9), q.uniform(0, 6)))
    K.light("AREA", (-2.6, -3.4, 3.2), 260, (1, .76, .40), 1.6, (0, .3, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        SE.tick(t)
        s = math.sin(lt * 8)
        bu(T, t, lt, b, 0, .3, .15 * math.sin(lt * 3), z=.06 * abs(s), look=(0, .1), wide=.7, brow=.9, tilt=.10 * s, arms=(2.45 + .15 * s, 2.45 - .15 * s), blink=lt - 2.2)
        bpy.context.view_layer.update()
        for P, sd in ((P1, -1), (P2, 1)):
            P.E.location = b.matrix_world @ Vector((sd * .72, -.12, 1.66 + .04 * sd * s))
            P.E.rotation_euler = (0, .15 * s, -.3 * sd)
            P.lift((sd * (.24 + .08 * math.sin(lt * 5 + sd)), -.06, -.38), (0, 1.35 * sd + .2 * math.sin(lt * 5), 0))
        for e, x, y, p in BO:
            yy = y - .5 * lt
            e.location = (x, yy, SE.h(x, yy, t) + .10)
            e.rotation_euler = (.8 + .25 * math.sin(lt * 2 + p), .3 * math.sin(lt * 1.7 + p), p)
        cam((lerp(-1.1, .8, ease(u)), lerp(-3.4, -2.9, u), lerp(1.0, 1.5, u)), (0, .5, 1.32), 26, roll=lerp(-.07, .06, u))
        return {}
    return anim


def ice(S, near=False):
    """The front of a glacier: a wall of pale green ice, cracks, and in its middle a red fall that comes out of the ice and fans over the frozen lake. Returns flow(t)."""
    K.world((.10, .12, .080), 1)
    H_.gradient((0, 90, -30), (340, 130), [(0, (.30, .34, .22)), (.30, (.80, .66, .34)), (.45, (.34, .46, .28)), (1, (.03, .20, .16))], 1.)
    K.light("SUN", (-9, -5, 7), 2.7, (1, .82, .50), .05, (0, 6, 0))
    K.light("AREA", (6, -4, 7), 900, (.46, 1, .76), 4, (0, 8, 2)).visible_glossy = False
    ic = R.mat("ice", (.56, .74, .60), .30, bump=.55, bscale=2.2, col2=(.22, .50, .38), cscale=.45, coat=.6)

    def wall(x, z):
        return 11 + 1.6 * K.fbm(x * .22, z * .35, 3, 5) + .5 * abs(math.sin(x * .9 + 2 * K.fbm(x * .2, z * .1, 7, 3))) + .10 * z
    nx, nz = 150, 60
    V_ = []
    for j in range(nz):
        for i in range(nx):
            x, q = -22 + 44 * i / (nx - 1), j / (nz - 1)
            top = 6.4 + 1.7 * K.fbm(x * .3, 0, 9, 4) - .06 * abs(x)
            z = -.4 + (top + .4) * min(1, q / .8)
            y = wall(x, z) + (14 * (q - .8) / .2 if q > .8 else 0)
            V_.append((x, y, z + (1.2 * (q - .8) / .2 if q > .8 else 0)))
    K.mesh("ic", V_, [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(nz - 1) for i in range(nx - 1)], ic, None)
    K.terrain("lk", R.mat("lk", (.60, .72, .56), .35, bump=.4, bscale=3, col2=(.34, .56, .42), cscale=.5, coat=.5), (60, 40), 130, lambda x, y: .10 * K.fbm(x * .3, y * .3, 4, 4), None).location = (0, 0, -.1)
    rm = R.mat("red", (.46, .020, .004), .16, bump=.6, bscale=5, col2=(.26, .010, .002), cscale=1.6, coat=1.)
    N, M = 26, 70
    FA = K.mesh("fal", [(0, 0, 0)] * (N * M), [(j * N + i, j * N + i + 1, (j + 1) * N + i + 1, (j + 1) * N + i) for j in range(M - 1) for i in range(N - 1)], rm, None)
    B0 = []
    for j in range(M):
        q = j / (M - 1)
        if q < .55:
            f = q / .55
            z, wd, off = lerp(4.6, .10, f), .35 + 1.0 * f ** 1.6, .16 + .10 * f
        else:
            f = (q - .55) / .45
            z, wd, off = .06 - .02 * f, (1.35 + 2.6 * math.sin(PI * min(1, f * .72)) ** 1.2) * math.sqrt(max(0, 1 - f ** 5)) + .02, .26 + 5.2 * f
        for i in range(N):
            a = -1 + 2 * i / (N - 1)
            x = a * wd * (1 + .18 * math.sin(q * 13 + (a > 0) * 2)) + .35 * math.sin(q * 5)
            B0.append((x, min(wall(x, z), wall(0, z)) - off - .18 * (1 - a * a), z + .05 * (1 - a * a) - (0 if q < .55 else .22 * abs(a) ** 5 + .20 * f ** 6), q, a))
    B0 = np.array(B0)
    DR = W.Dots(300, (.62, .035, .006), .15, "dr")
    A = np.random.default_rng(2).random((300, 4))

    def flow(t):
        q, a = B0[:, 3], B0[:, 4]
        w = .055 * np.sin(q * 46 - t * 9 + a * 5) + .035 * np.sin(q * 27 - t * 6 - a * 9)
        w = w * (1 - np.abs(a) ** 4)
        d = np.where(q < .55, 1., 0.)
        P = np.column_stack([B0[:, 0], B0[:, 1] - w * d, B0[:, 2] + w * (1 - d) * .7])
        FA.data.vertices.foreach_set("co", P.astype(np.float32).ravel())
        FA.data.update()
        f = (t * .9 + A[:, 0]) % 1
        yb = wall(0, .1) - .55
        an = PI + PI * A[:, 1]
        DR.set(np.column_stack([.2 + (1.2 * A[:, 2] + 1.2 * f) * np.cos(an), yb + (.2 + 1.0 * f) * np.sin(an), .05 + (1.6 + 1.6 * A[:, 3]) * f * (1 - f)]), (.018 + .035 * A[:, 3]) * (1 - f))
    flow.wall = wall
    return flow


def s_falls(S, T):
    """And in the next film... a red waterfall comes out of the heart of the ice! We fly over a frozen white green lake to a wall of ice as high as a house, and out of its middle pours red."""
    fl = ice(S)

    def anim(t, lt, u):
        fl(lt)
        cam((lerp(-7.5, 1.6, ease(u)), lerp(-13, -1.5, ease(u)), lerp(4.6, 1.7, u)), (lerp(1.2, 0, u), 10, lerp(2.6, 2.3, u)), 24, roll=lerp(-.12, .04, u))
        return {}
    return anim


def s_red(S, T):
    """Red?! And who wounded the ice? Burghi in a fur cap before the wall, a sticking plaster as big as a door in his claws, looks for the place."""
    fl = ice(S)
    b = D.burghi()
    H = bpy.data.objects["b_head"]
    fu = R.mat("fur", (.34, .19, .07), 1., bump=1., bscale=40)
    K.prim("uv_sphere", "fc", fu, H, loc=(0, .06, .52), scale=(.46, .42, .26), segments=50, ring_count=24)
    K.prim("torus", "fc", R.mat("fur2", (.70, .56, .30), 1., bump=1., bscale=40), H, loc=(0, .02, .46), major_radius=.42, minor_radius=.11, major_segments=60)
    PL = K.empty("pla", (0, 0, 0))
    V_ = []
    for sd in (-1, 1):
        for k in range(17):
            a = -PI / 2 + PI * k / 16
            V_.append((sd * (.62 + .24 * math.cos(a)), 0, sd * .24 * math.sin(a)))
    K.mesh("pl", V_, [tuple(range(34))], R.mat("plm", (.74, .42, .13), .8, bump=.3, bscale=30), PL, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .02
    K.prim("cube", "pl", D.CREAM(), PL, loc=(0, -.018, 0), scale=(.26, .012, .20), size=2, bevel=.01)
    for i in range(16):
        for s in (-1, 1):
            K.prim("uv_sphere", "pl", D.LEATH(), PL, loc=(s * (.38 + .09 * (i % 4)), -.014, -.12 + .08 * (i // 4)), scale=(.012, .006, .012), segments=10, ring_count=8)
    K.light("AREA", (-2.4, -4.6, 3.0), 300, (1, .80, .48), 1.6, (0, -.5, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        fl(lt)
        s = math.sin(lt * 3)
        k = ease(seg(u, .5, .7))
        bu(T, t, lt, b, .15 * s, -.8, lerp(.2, .0, k), look=(.6 * s, .3), wide=.9, brow=lerp(.9, -.2, k), tilt=.08 * s, arms=(1.6, 1.6), blink=lt - 1.4)
        bpy.context.view_layer.update()
        PL.location = b.matrix_world @ Vector((0, -.62, .78 + .03 * math.sin(lt * 6)))
        PL.rotation_euler = (-.12, .12 * math.sin(lt * 4), b.rotation_euler.z)
        cam((lerp(1.5, -.9, ease(u)), lerp(-4.6, -3.9, u), lerp(.9, 1.4, u)), (.05, 0, lerp(1.35, 1.4, u)), 24, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_all(S, T):
    """That is what everybody asked who saw it. Before the red fall stand one behind the other in the snow: a sailing ship's lantern, a sledge, a tent, a flag stick, and penguins, who look up; the camera goes past them into the dark hole the red comes from."""
    fl = ice(S)
    bk, wh, or_ = D.BLACK(), D.CREAM(), R.mat("pbk", (.85, .36, .03), .5)
    PG = []
    for i, (x, y) in enumerate(((-2.6, 4.6), (-1.7, 5.4), (-3.3, 5.9), (2.9, 5.0), (3.8, 5.8), (2.1, 6.2))):
        e = K.empty("pg", (x, y, 0))
        K.prim("uv_sphere", "pg", bk, e, loc=(0, 0, .42), scale=(.22, .20, .40), segments=36, ring_count=22)
        K.prim("uv_sphere", "pg", wh, e, loc=(0, -.055, .40), scale=(.17, .17, .33), segments=36, ring_count=22)
        h = K.empty("ph", (0, 0, .80), e)
        K.prim("uv_sphere", "pg", bk, h, loc=(0, 0, .06), scale=(.14, .14, .14), segments=30, ring_count=18)
        K.prim("cone", "pg", or_, h, loc=(0, -.17, .05), rot=(PI / 2, 0, 0), radius1=.035, radius2=.005, depth=.12, vertices=20)
        W_ = []
        for s in (-1, 1):
            K.prim("uv_sphere", "pg", wh, h, loc=(s * .065, -.115, .09), scale=(.030, .018, .030), segments=18, ring_count=12)
            K.prim("uv_sphere", "pg", bk, h, loc=(s * .065, -.132, .09), scale=(.014, .008, .014), segments=14, ring_count=10)
            W_.append((K.prim("uv_sphere", "pg", bk, e, loc=(s * .23, 0, .45), scale=(.035, .09, .24), segments=24, ring_count=14), s))
            K.prim("uv_sphere", "pg", or_, e, loc=(s * .09, -.08, .02), scale=(.07, .11, .025), segments=18, ring_count=10)
        e.scale = (1.15,) * 3
        e.rotation_euler.z = PI + (-.35 if x > 0 else .35)
        PG.append((e, h, W_, i))
    HL = K.prim("uv_sphere", "hl", K.pbr("hol", (.002, .001, .001), 1.), None, loc=(.05, fl.wall(.05, 4.8) - .06, 4.80), scale=(.78, .30, .40), segments=40, ring_count=20)

    def anim(t, lt, u):
        fl(lt)
        for e, h, W_, i in PG:
            k = ease(seg(u, .06 * i, .06 * i + .15))
            h.rotation_euler = (.55 * k, 0, .15 * math.sin(lt * 2 + i))
            e.rotation_euler.y = .06 * math.sin(lt * 4 + i * 1.7)
            for o, s in W_:
                o.rotation_euler.y = -s * (.15 + .35 * abs(math.sin(lt * 7 + i)) * (1 - k))
        cam((lerp(-1.7, .2, ease(u)), lerp(.2, 6.6, u ** 1.5), lerp(1.0, 4.2, ease(u))), (lerp(.2, .05, u), 11, lerp(2.0, 4.6, ease(u))), 24, roll=lerp(-.05, .04, u))
        return {}
    return anim
