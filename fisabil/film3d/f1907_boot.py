"""FILM 19, scene 7: the boot in the rock.

Lines: 0 B Ziad! The print of a shoe! Somebody entered without a passport! | 1 Z easy, Burghi. Put your hand on it | 2 B it is... rock! Is he a dinosaur? | 3 Z and does a dinosaur wear shoes? | 4 B then how did the shoe get into the rock? | 5 Z it was wet ash. A person walked on it, then new ash covered it |
6 Z and hot steam came from below, so all of it became rock! | 7 B like a cake in the oven! | 8 Z exactly. And the age of this rock is less than sixty years | 9 B and whose shoe is this? | 10 Z nobody knows. But they found a scientist who has the same size! | 11 B I will write them on the list of the wanted!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import island as I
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
SOURCES = [(5, 5, "Surtsey Research 2022"), (6, 6, "Surtsey Research 2022"), (8, 8, "Surtsey Research 2022"), (10, 10, "Surtsey Research 2022")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_tape)), dict(t0=w(1) - .3, f=live(s_easy)), dict(t0=w(2) - .3, f=live(s_knock)), dict(t0=w(3) - .3, f=live(s_dino)), dict(t0=w(4) - .3, f=live(s_drill)), dict(t0=w(5) - .3, f=live(s_step)),
            dict(t0=w(6) - .3, f=live(s_steam)), dict(t0=w(7) - .3, f=live(s_oven)), dict(t0=w(8) - .3, f=live(s_candle)), dict(t0=w(9) - .3, f=live(s_shoes)), dict(t0=w(10) - .3, f=live(s_fit)), dict(t0=w(11) - .3, f=live(s_wanted))]


def slab(L_=.62, size=(2.6, 2.6), n=330, deep=.055, loc=(0, 1.6, 0), rot=0., m=None, par=None):
    """A slab of golden rock with one boot print, big enough for the eye."""
    o = K.terrain("sb", m or I.TUFF(), size, n, lambda x, y: .035 * K.fbm(x * 1.4, y * 1.4, 4, 4) + .012 * K.fbm(x * 9, y * 9, 2, 3) + .018 * math.exp(-((max(0, math.hypot(x / .55, y) - .5 * L_)) / .05) ** 2) * (1 - I.sole(x, y, L_)) - deep * (L_ / .62) * I.sole(x, y, L_), par)
    o.location, o.rotation_euler.z = loc, rot
    dark(o, lambda c: I.sole(c.x, c.y, L_) > .5)
    return o


def dark(o, f, cut=None, m=None):
    """Faces with f(centre) get the colour of the old dark ash; faces with cut(centre) go."""
    import bmesh
    o.data.materials.append(m or R.mat("prd2", (.070, .034, .010), .9, bump=.6, bscale=30))
    for p in o.data.polygons:
        if f(p.center):
            p.material_index = len(o.data.materials) - 1
    if cut:
        bm = bmesh.new()
        bm.from_mesh(o.data)
        bmesh.ops.delete(bm, geom=[q for q in bm.faces if cut(q.calc_center_median())], context="FACES")
        bm.to_mesh(o.data)
        bm.free()


def lens():
    """A big magnifying glass; centre of the glass = origin, handle to -z."""
    E = K.empty("lns", (0, 0, 0))
    K.prim("torus", "ls", I.GOLD(), E, rot=(PI / 2, 0, 0), major_radius=.19, minor_radius=.020, major_segments=70)
    K.prim("cylinder", "ls", K.pbr("lsg", (.82, .92, .72), .02, alpha=.12, coat=1.), E, rot=(PI / 2, 0, 0), radius=.185, depth=.012, vertices=60)
    K.prim("cylinder", "ls", A.LEATH(), E, loc=(0, 0, -.35), radius=.026, depth=.30, vertices=30, bevel=.008)
    return E


def s_tape(S, T):
    """Somebody entered without a passport! Golden gorge in the evening. From low above the print: Burghi leans over it with a huge magnifying glass, his eye gigantic in it; tape on four little posts round the spot."""
    h = I.golden()
    slab(.62, (2.2, 2.2), loc=(0, 1.15, .13), rot=.25)
    b = I.burghi()
    LN = lens()
    EY = K.empty("ey", (0, 0, 0))
    K.prim("uv_sphere", "ey", A.CREAM(), EY, scale=(.165, .02, .165), segments=50, ring_count=30)
    PU = K.prim("uv_sphere", "ey", A.BLACK(), EY, loc=(0, -.015, 0), scale=(.075, .02, .085), segments=40, ring_count=24)
    q = [(-.85, .55), (.85, .55), (1.0, 1.9), (-1.0, 1.9)]
    for i, (x, y) in enumerate(q):
        K.tube("ps", [(x, y, 0), (x, y, .62)], .022, A.WOOD(), None)
        x2, y2 = q[(i + 1) % 4]
        if i:
            for j in range(8):
                f, g = j / 8, (j + 1) / 8
                z = lambda a: .52 - .10 * math.sin(PI * a)
                K.tube("tp", [(lerp(x, x2, f), lerp(y, y2, f), z(f)), (lerp(x, x2, g), lerp(y, y2, g), z(g))], .018, (I.YEL, I.VERM)[j % 2](), None)
    I.key(1.35, (0, 1.4, 1.0))

    def anim(t, lt, u):
        s = math.sin(lt * 3)
        bu(T, t, lt, b, .05 + .06 * s, 1.75, .04, z=.14, look=(0, -.7), wide=.9, brow=.7, nod=.42, tilt=.06 * s, arms=(1.75, 1.0), blink=9)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.-1"].matrix_world.translation
        LN.location = Vector((-.02 + .10 * s, 1.30, lerp(1.10, 1.02, u)))
        LN.rotation_euler = (-.55, 0, .0)
        EY.location, EY.rotation_euler = LN.location + Vector((0, .02, 0)), (-.55, 0, 0)
        PU.location = (.05 * math.sin(lt * 6), -.015, -.05)
        cam((lerp(-.75, .55, ease(u)), lerp(-.80, -.55, u), lerp(2.05, 1.70, u)), (0, 1.4, lerp(.60, .80, u)), 20, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_easy(S, T):
    """Easy, Burghi. Put your hand on it. Ziad squats down? He stands and lowers Burghi's drawn stop sign with one finger; golden walls round them, dust in the light."""
    h = I.golden(seed=9)
    slab(.62, (2.0, 2.0), loc=(.05, 1.0, .10), rot=-.3)
    z = I.ziad((-.62, 1.75, h(-.62, 1.75) + .02), .40)
    b = I.burghi()
    SG = K.empty("sg", (0, 0, 0))
    K.prim("cylinder", "sg", I.VERM(), SG, rot=(PI / 2, 0, 0), radius=.20, depth=.02, vertices=8, bevel=.005)
    K.prim("cube", "sg", A.CREAM(), SG, loc=(0, -.014, 0), scale=(.13, .006, .030), size=2, bevel=.004)
    K.tube("sg", [(0, .01, -.18), (0, .01, -.55)], .014, A.WOOD(), SG)
    I.key(1.4, (0, 1.5, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 2.5)
        k = ease(seg(u, .20, .45))
        bu(T, t, lt, b, .66, 1.60, -.75, z=h(.66, 1.6) + .03, look=(-.6, .35 - .8 * seg(u, .6, .75)), wide=.6, brow=.5 * (1 - k), nod=.25 * seg(u, .6, .75), arms=(lerp(2.2, 1.35, k), 1.2), tilt=.05 * s, blink=lt - 1.3)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.-1"].matrix_world.translation
        SG.location, SG.rotation_euler = p + Vector((-.02, -.05, .38)), (.12 * k, -.5 * k, 0)
        g = z.matrix_basis.inverted() @ (SG.location + Vector((-.12, -.03, .20)))
        zi(T, t, z, (g.x, g.y, g.z, -1.4, .5), (-.37, -.28, 1.10 + .03 * s, -1., .3), ease(seg(u, .05, .22)), yaw=.35, pitch=.10 + .15 * seg(u, .6, .75), brows=.2, blink=lt - .8)
        cam((lerp(-.8, .6, ease(u)), lerp(-1.45, -1.15, u), lerp(1.95, 1.65, u)), (.02, 1.6, lerp(.90, .86, u)), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_knock(S, T):
    """It is... rock! Is he a dinosaur? Burghi knocks on the print with a little hammer: sparks, the hammer head breaks off and flies past us; he holds the bare handle."""
    h = I.golden(seed=10)
    slab(.62, (2.2, 2.2), loc=(.05, .95, .13), rot=.2)
    b = I.burghi()
    HM = K.empty("hm", (0, 0, 0))
    K.tube("hm", [(0, 0, -.20), (0, 0, .13)], .014, A.WOOD(), HM)
    HH = K.prim("cube", "hm", A.STEEL(), None, scale=(.075, .032, .032), size=2, bevel=.008)
    SP = W.Dots(240, (1, .42, .05), 2., "sk")
    d = np.random.default_rng(3).random((240, 5))
    I.key(1.4, (0, 1.2, 1.0))

    def anim(t, lt, u):
        s = math.sin(lt * 9)
        fl = seg(u, .30, .55)
        k = (1 if u < .30 else 0) * max(0, s)
        bu(T, t, lt, b, -.05, 1.45, .10, z=.14, look=(0, lerp(-.6, .25, seg(u, .32, .42))), wide=.5 + .8 * (u > .3), brow=.2 + .7 * (u > .3), nod=.32 * (1 - seg(u, .32, .42)), tilt=.12 * seg(u, .6, .75), arms=(1.15 + .6 * k + .4 * seg(u, .32, .42), 1.05), blink=lt - 1.9)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.-1"].matrix_world.translation
        HM.location, HM.rotation_euler = p + Vector((0, -.04, .06)), (1.0 - .5 * k - .7 * seg(u, .32, .42), 0, .2)
        if fl <= 0:
            bpy.context.view_layer.update()
            HH.location, HH.rotation_euler = HM.matrix_world @ Vector((0, 0, .15)), HM.rotation_euler
            anim.p = HH.location.copy()
        else:
            p0 = Vector((-.32, 1.0, .75))
            HH.location, HH.rotation_euler = p0 + Vector((.75 * fl, -2.6 * fl, 1.9 * fl - 1.2 * fl * fl)), (9 * fl, 14 * fl, 0)
        g = np.clip((u - .29) * 5 - .2 * d[:, 0], 0, 1)
        a = 6.283 * d[:, 1]
        SP.set(np.column_stack([-.15 + .9 * g * np.cos(a) * d[:, 2], .95 + .8 * g * np.sin(a) * d[:, 2], .20 + 1.3 * g * d[:, 3] - 1.0 * g * g]), .008 * (g > 0) * (1 - g) + 1e-5)
        cam((lerp(.75, -.45, ease(u)), lerp(-1.10, -.95, u), lerp(1.90, 1.55, u)), (0, 1.3, lerp(.72, .92, u)), 20, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_dino(S, T):
    """And does a dinosaur wear shoes? In Ziad's thought: a green long neck sits on a rock and tries to pull a tiny red boot over his foot, tongue out; the boot springs off."""
    h = I.golden(seed=11)
    DN = K.empty("dn", (.35, 3.3, .12))
    g = R.mat("dng", (.10, .30, .06), .6, bump=.6, bscale=14, col2=(.05, .17, .05), cscale=4)
    K.prim("uv_sphere", "dn", g, DN, loc=(0, .25, .95), rot=(.5, 0, 0), scale=(.72, .85, .82), segments=60, ring_count=36)
    K.prim("uv_sphere", "dn", R.mat("dnb", (.62, .52, .20), .7, bump=.5, bscale=16), DN, loc=(0, -.10, .88), rot=(.4, 0, 0), scale=(.58, .66, .68), segments=60, ring_count=36)
    NK = K.tube("dn", [(0, .15, 1.5), (0, .1, 2.0), (0, -.1, 2.4)], .24, g, DN, [1.4, .9, .75])
    H = K.empty("dnh", (0, -.2, 2.5), DN)
    K.prim("uv_sphere", "dn", g, H, scale=(.30, .38, .27), segments=50, ring_count=30)
    K.prim("uv_sphere", "dn", g, H, loc=(0, -.30, -.06), scale=(.24, .26, .16), segments=50, ring_count=30)
    TG = K.prim("uv_sphere", "dn", R.mat("dnt", (.55, .07, .03), .5), H, loc=(.10, -.50, -.16), scale=(.06, .10, .03), segments=30, ring_count=16)
    PP = []
    for q in (-1, 1):
        K.prim("uv_sphere", "dn", A.CREAM(), H, loc=(q * .15, -.18, .20), scale=(.12, .09, .13), segments=36, ring_count=22)
        PP.append(K.prim("uv_sphere", "dn", A.BLACK(), H, loc=(q * .15, -.255, .18), scale=(.045, .03, .055), segments=24, ring_count=14))
        K.prim("cone", "dn", I.YEL(), H, loc=(q * .10, .10 + .02, .30), radius1=.05, radius2=.01, depth=.13, vertices=20)
    for i in range(6):
        K.prim("cone", "dn", I.YEL(), DN, loc=(0, .85 - .10 * i, 1.15 + .25 * i - .012 * i * i), rot=(-1.0 + .14 * i, 0, 0), scale=(.4, 1, 1), radius1=.13, radius2=.01, depth=.26, vertices=20)
    K.tube("dn", [(0, .9, .6), (.5, 1.4, .25), (1.3, 1.5, .15), (1.9, 1.2, .25)], .28, g, DN, [1.2, .9, .5, .15])
    LG = [K.tube("dnl", [(q * .45, -.1, .6), (q * .55, -.7, .7), (q * .45, -1.05, .5)], .24, g, DN, [1.2, .95, .8]) for q in (-1, 1)]
    FT = [K.prim("uv_sphere", "dnf", g, DN, loc=(q * .45, -1.1, .4), scale=(.24, .30, .20), segments=36, ring_count=22) for q in (-1, 1)]
    AR = [K.tube("dna", [(q * .55, -.1, 1.35), (q * .7, -.6, 1.1), (q * .3, -1.0, .9)], .11, g, DN, [1.2, 1, .9]) for q in (-1, 1)]
    BT = boot(.62)
    I.key(1.45, (0, 3, 1.4))

    def anim(t, lt, u):
        s = math.sin(lt * 6)
        off = seg(u, .62, .95)
        pl = (u < .62) * abs(s)
        f = Vector((-.45, -1.25 - .06 * pl, .62 + .05 * pl))
        FT[0].location, FT[1].location = f, (.55, -.95, .18)
        A.pts(LG[0], [Vector((-.45, -.1, .6)), Vector((-.62, -.7, .95)), f + Vector((0, .05, 0))])
        A.pts(LG[1], [Vector((.45, -.1, .5)), Vector((.62, -.6, .45)), Vector((.55, -.9, .2))])
        bt = f + Vector((0, -.25 - .05 * pl, .10))
        for i, q in enumerate((-1, 1)):
            e = bt + Vector((q * .20, .05, .02)) if off <= 0 else Vector((q * .75, -.6, 1.55))
            A.pts(AR[i], [Vector((q * .50, -.1, 1.35)), (Vector((q * .5, -.1, 1.35)) + e) / 2 + Vector((q * .22, 0, -.05)), e])
        w_ = DN.location + bt
        BT.location = w_ + Vector((-.5 * off, -1.0 * off, 2.6 * off - 2.6 * off * off))
        BT.rotation_euler = (-.6 + 8 * off, 5 * off, 0)
        hd = Vector((.05 * s * pl, -.38 + .03 * s, 2.32 + .15 * off))
        H.location, H.rotation_euler = hd, (.35 - .45 * off, .10 * s * (off <= 0), -.1)
        A.pts(NK, [Vector((0, .1, 1.5)), Vector((0, .12, 2.0)), hd + Vector((0, .12, -.1))])
        for q, o in zip((-1, 1), PP):
            o.location = (q * .15 - .02, -.255, .165 + .05 * off)
        TG.scale = (.06, .10, .03) if off <= 0 else (1e-4,) * 3
        cam((lerp(-1.6, .7, ease(u)), lerp(-1.6, -1.25, u), lerp(1.3, 1.65, u)), (.18, 3, lerp(1.32, 1.42, u)), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def boot(s=1., col=None):
    """A rubber boot, toe to -y, 1 long; origin = ankle middle. Empty."""
    E = K.empty("bot", (0, 0, 0))
    E.scale = (s,) * 3
    m = (col or I.VERM)()
    V.lathe("bo", [(.17, 0), (.165, .25), (.19, .55), (.195, .60), (.175, .60), (.15, .25), (.15, .02)], m, E, n=50).location = (0, .22, .0)
    K.prim("uv_sphere", "bo", m, E, loc=(0, -.05, -.05), scale=(.185, .44, .17), segments=50, ring_count=30)
    K.prim("uv_sphere", "bo", m, E, loc=(0, .24, .0), scale=(.18, .20, .20), segments=40, ring_count=24)
    o = K.prim("cylinder", "bo", A.CREAM(), E, loc=(0, -.02, -.20), scale=(.19, .47, .045), radius=1, depth=2, vertices=60, bevel=.02)
    K.prim("torus", "bo", A.CREAM(), E, loc=(0, .22, .60), major_radius=.183, minor_radius=.022, major_segments=50)
    return E


def s_drill(S, T):
    """Then how did the shoe get into the rock? Burghi with a boot on his fist stamps on the rock, again and again: nothing, not a scratch; the boot flattens; he looks into it."""
    h = I.golden(seed=12)
    b = I.burghi()
    BT = boot(.34)
    RK = M.chunk(None, .62, 4, I.TUFF(), .75, 5)
    RK.location = (-.40, .80, .12)
    I.key(1.4, (0, 1.2, 1.0))

    def anim(t, lt, u):
        c = lt * 2.0
        k = abs(math.sin(PI * c)) if u < .66 else 1
        up = ease(seg(u, .66, .78))
        bu(T, t, lt, b, .20, 1.25, .45, z=h(.2, 1.25) + .03, look=(-.6, -.4 + .4 * up), wide=.4 + .5 * up, brow=-.5 + 1.0 * up, nod=.22 * (1 - up), tilt=-.12 * k * (1 - up) + .1 * up, arms=(lerp(1.0 + .85 * k, 1.7, up), 1.1), blink=lt - 2.3)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.-1"].matrix_world.translation
        sq = 1 - .45 * math.exp(-(k / .16) ** 2) * (up <= 0)
        BT.location, BT.rotation_euler, BT.scale = p + Vector((-.02, -.07, -.10 + .1 * up)), (lerp(.0, 1.3, up), 0, .5), (.34 * (2 - sq), .34, .34 * sq)
        cam((lerp(-1.0, .55, ease(u)), lerp(-1.05, -.85, u), lerp(.80, 1.10, u)), (.0, 1.1, lerp(.85, .98, u)), 25, roll=lerp(-.07, .07, u))
        return {}
    return anim


def s_step(S, T):
    """It was wet ash. A person walked on it, then new ash covered it. Near the ground: big yellow boots come toward us through grey mud, each step a print that fills with shine; then grey flakes fall and fill the prints."""
    I.air("mist", 1.5)
    PR = [(-.22, 4.6), (.20, 3.75), (-.20, 2.85), (.22, 1.95), (-.18, 1.05)]
    N_, M_ = 260, 300
    X, Y = np.meshgrid(np.linspace(-2.4, 2.4, N_), np.linspace(.2, 6, M_))
    base = np.array([[.03 * K.fbm(x * 1.3, y * 1.3, 3, 3) for x in X[0]] for y in Y[:, 0]]) - .30 * np.maximum(0, (np.abs(X) - 1.7) / .7) ** 2
    D_ = [np.array([[I.sole(x - px, -(y - py), .78) if abs(x - px) < .3 and abs(y - py) < .45 else 0. for x in X[0]] for y in Y[:, 0]]) for px, py in PR]
    o = M.sheet("md", N_, M_, lambda a, c: (0, 0, 0), R.mat("mud", (.050, .047, .034), .38, coat=.25, bump=.25, bscale=20, col2=(.045, .045, .034), cscale=2), None)
    K.terrain("fr", I.LAVA(), (60, 40), 130, lambda a, c: .5 * K.fbm(a * .3, c * .3, 4, 4) * min(1, max(0, (c + 8) / 6)) + 3.0 * max(0, math.tanh((c + 7) * .12)) - .10, None).location = (0, 13.9, -.04)
    BS = [boot(.62, I.YEL) for _ in range(2)]
    LG = [K.tube("lg", [(0, 0, 0), (0, 0, 1), (0, 0, 2.6)], .15, I.OFFI(), None, [.9, 1, 1.25]) for _ in range(2)]
    AS = W.Dots(4200, (.13, .12, .09), .0, "asf")
    d = np.random.default_rng(3).random((4200, 5))
    I.key(1.45, (0, 2.5, 1.0))
    K.light("AREA", (0, 9, 4), 160, (1, .84, .55), 3, (0, 3, 0)).visible_glossy = True

    def anim(t, lt, u):
        c = seg(u, .0, .60) * 6
        fl = ease(seg(u, .62, 1.))
        Z = base.copy()
        for i in range(5):
            Z -= .13 * D_[i] * ease(min(1, max(0, (c - i) * 4))) * (1 - .85 * fl)
        Z += .05 * fl
        A.put(o, np.column_stack([X.ravel(), Y.ravel(), Z.ravel()]))
        for f in (0, 1):
            ks = [i for i in range(5) if i % 2 == f]
            prev = [k for k in ks if k <= c]
            i0 = prev[-1] if prev else None
            nx = i0 + 2 if i0 is not None else ks[0]
            p0 = Vector((*PR[i0], 0)) if i0 is not None else Vector((PR[ks[0]][0], PR[ks[0]][1] + 1.7, 0))
            p1 = Vector((*PR[nx], 0)) if nx < 5 else Vector((PR[i0][0], -1.4, 0))
            s0 = (i0 if i0 is not None else ks[0] - 2)
            g = seg(c, s0 + .9, s0 + 2.0)
            p = p0.lerp(p1, ease(g)) + Vector((0, 0, .06 + .42 * math.sin(PI * g)))
            BS[f].location = p + Vector((0, .02, .08))
            BS[f].rotation_euler = (-.5 * math.sin(PI * g) * (1 - g) + .35 * math.sin(PI * g) * g, 0, 0)
            a = p + Vector((0, .20, .5))
            A.pts(LG[f], [a, a + Vector((0, -.12 * math.sin(PI * g) + .05, .9)), a + Vector((0, .25, 2.4))])
        g = (d[:, 0] + lt * .45) % 1
        AS.set(np.column_stack([-2.6 + 5.2 * d[:, 1] + .15 * np.sin(lt * 2 + 9 * d[:, 2]), .5 + 5.5 * d[:, 2], 2.6 * (1 - g)]), (.007 + .012 * d[:, 3]) * (fl > 0) * min(1, 3 * fl) + 1e-5)
        cam((lerp(-2.1, -1.2, ease(u)), lerp(-1.2, -1.3, u), lerp(1.35, 1.85, u)), (lerp(.05, -.05, u), 2.7, lerp(.70, .02, ease(u))), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_steam(S, T):
    """Hot steam came from below, so all of it became rock! Cut through the ground: grey ash layers with the print inside; from the glowing deep white steam climbs through the grains; where it passes grey turns into gold and goes hard."""
    I.air("fire", 1.5)
    n, m_ = 240, 90
    x = np.linspace(-3.0, 3.0, n)
    TOP = np.array([1.62 + .05 * math.sin(a * 2.2) for a in x])
    mm = bpy.data.materials.new("cut")
    mm.use_nodes = True
    N, L_ = mm.node_tree.nodes, mm.node_tree.links
    p = N["Principled BSDF"]
    tc, sx, nz, ad, rp, mx, wv, m2, bp = (N.new("ShaderNode" + k) for k in ("TexCoord", "SeparateXYZ", "TexNoise", "Math", "MapRange", "MixRGB", "TexWave", "MixRGB", "Bump"))
    L_.new(tc.outputs["Object"], sx.inputs[0])
    L_.new(tc.outputs["Object"], nz.inputs["Vector"])
    nz.inputs["Scale"].default_value = 3.
    ad.operation = "MULTIPLY_ADD"
    ad.inputs[1].default_value = .55
    L_.new(nz.outputs["Fac"], ad.inputs[0])
    L_.new(sx.outputs["Z"], ad.inputs[2])
    L_.new(ad.outputs[0], rp.inputs["Value"])
    rp.inputs["To Min"].default_value, rp.inputs["To Max"].default_value = 1, 0
    wv.bands_direction = "Z"
    wv.inputs["Scale"].default_value, wv.inputs["Distortion"].default_value = 2.6, 3.
    L_.new(tc.outputs["Object"], wv.inputs["Vector"])
    mx.inputs[1].default_value, mx.inputs[2].default_value = (.075, .072, .056, 1), (.62, .32, .06, 1)
    L_.new(rp.outputs[0], mx.inputs[0])
    m2.blend_type = "MULTIPLY"
    m2.inputs[0].default_value = .5
    L_.new(mx.outputs[0], m2.inputs[1])
    L_.new(wv.outputs["Color"], m2.inputs[2])
    L_.new(m2.outputs[0], p.inputs["Base Color"])
    p.inputs["Roughness"].default_value = .85
    L_.new(nz.outputs["Fac"], bp.inputs["Height"])
    bp.inputs["Strength"].default_value = .5
    L_.new(bp.outputs[0], p.inputs["Normal"])
    CK = M.sheet("ck", n, m_, lambda a, b: (0, 0, 0), mm, None)
    q = np.linspace(0, 1, m_)
    A.put(CK, np.stack([np.tile(x, m_), np.full(n * m_, 2.6), (q[:, None] * TOP[None, :] - .2 * (1 - q[:, None])).ravel()], 1))
    TP = K.terrain("tp", mm, (6, 3), 150, lambda a, b: 1.62 + .05 * math.sin(a * 2.2) + .03 * K.fbm(a * 2, b * 2, 3, 3) - .16 * I.sole(a - .1, (b + .95), .95) * 0, None)
    TP.location = (0, 4.1, 0)
    # the print, cut lengthwise: heel and toe with the pattern of the sole, filled with darker ash
    P = [(-.85 + 1.7 * i / 60, 2.59, 1.02 + (.05 if .36 < i / 60 < .46 else 0) + .035 * (math.sin(i * .95) > 0)) for i in range(61)]
    K.mesh("pr", [(a, b, c) for a, b, c in P] + [(a, b, max(c + .03, 1.02 + .30 * (1 - abs((i - 30) / 30) ** 5))) for i, (a, b, c) in enumerate(P)], [(i, i + 1, 62 + i, 61 + i) for i in range(60)], R.mat("prd", (.030, .028, .022), .9, bump=.6, bscale=30), None)
    m, run = I.flow("fst", 2.0, 1.4)
    K.prim("cube", "ht", m, None, loc=(0, 2.7, -.55), scale=(3.2, .12, .36), size=2)
    ST = W.Dots(5200, (.72, .66, .44), .30, "sv")
    d = np.random.default_rng(3).random((5200, 5))
    K.light("AREA", (-.5, .2, .1), 60, (1, .36, .08), 2., (0, 2.6, .2)).visible_glossy = False
    I.key(1.45, (0, 2.6, 1.1))

    def anim(t, lt, u):
        run((.1 * lt, 0, .1 * lt), .30)
        z0 = lerp(-.3, 2.6, ease(seg(u, .05, .92)))
        rp.inputs["From Min"].default_value, rp.inputs["From Max"].default_value = z0 - .10, z0 + .16
        g = (d[:, 0] + lt * .30) % 1
        zz = -.2 + 2.9 * g
        k = np.clip((z0 - .1 - zz) * 4, 0, 1)
        ST.set(np.column_stack([-2.8 + 5.6 * np.floor(d[:, 1] * 46) / 46 + .07 * np.sin(zz * (4 + np.floor(d[:, 1] * 46) % 5) + 3.7 * np.floor(d[:, 1] * 46)) + .10 * (d[:, 4] - .5) + .06 * (d[:, 2] - .5) * (1 + 3 * np.maximum(0, zz - 1.6)), 2.56 - .05 * d[:, 3] + 1.4 * d[:, 3] * (zz > 1.65), zz]), k * (.004 + .006 * d[:, 4]) * (1 + 1.5 * np.maximum(0, zz - 1.6)) + 1e-5)
        cam((lerp(-1.1, .9, ease(u)), lerp(-1.4, -1.0, u), lerp(1.0, 1.65, u)), (lerp(-.1, .1, u), 2.8, lerp(.80, 1.05, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_oven(S, T):
    """Like a cake in the oven! Burghi in the officer's cap and oven gloves pulls a tray out of a glowing hole in the rock: a golden cake with a boot print on top; he smells it blissfully."""
    h = I.golden(seed=13, k=1.2)
    b = I.burghi()
    HO = K.prim("uv_sphere", "ho", I.flow("fov", 2.2, 1.3)[0], None, loc=(.95, 3.0, .85), scale=(.55, .25, .42), segments=40, ring_count=24)
    WL = K.terrain("wl", I.TUFF(), (5, 3.2), 200, lambda x, y: .30 * K.fbm(x * 1.1, y * 1.1, 5, 4) - 1.4 * math.exp(-(((x) / .62) ** 4 + ((y - .1) / .46) ** 4)), None)
    WL.location, WL.rotation_euler = (.95, 2.45, .75), (PI / 2, 0, 0)
    TR = K.empty("tr", (0, 0, 0))
    K.prim("cylinder", "tr", A.STEEL(), TR, radius=.40, depth=.03, vertices=70, bevel=.01)
    CK = K.terrain("ck", R.mat("cak", (.80, .42, .09), .7, bump=.7, bscale=22, col2=(.55, .23, .035), cscale=5, sss=.06), (.74, .74), 200, lambda x, y: (.20 * max(0, 1 - (math.hypot(x, y) / .355) ** 8) ** .4 - .075 * I.sole(x, y, .50) if math.hypot(x, y) < .355 else 0), TR)
    CK.location.z = .012
    dark(CK, lambda c: I.sole(c.x, c.y, .50) > .4, lambda c: math.hypot(c.x, c.y) > .36, R.mat("ckd", (.26, .085, .012), .8, bump=.6, bscale=30))
    ST = W.Dots(320, (.70, .62, .42), .2, "st", TR)
    d = np.random.default_rng(3).random((320, 4))
    GV = [K.prim("uv_sphere", "gv", I.VERM(), None, scale=(.085, .085, .10), segments=30, ring_count=18) for _ in range(2)]
    I.key(1.35, (0, 1.2, 1.1))
    K.light("POINT", (.95, 2.1, .9), 40, (1, .36, .07), .3)

    def anim(t, lt, u):
        s = math.sin(lt * 2.6)
        k = ease(seg(u, .0, .35))
        bu(T, t, lt, b, lerp(.35, -.02, k), lerp(1.65, 1.10, k), lerp(-.8, .05, k), z=h(0, 1.2) + .03, look=(0, -.6), wide=.05, brow=.3, nod=.26 + .06 * s, tilt=.07 * s, arms=(1.42, 1.42), blink=9)
        bpy.context.view_layer.update()
        a, c = (bpy.data.objects["b_hand.%d" % i].matrix_world.translation for i in (-1, 1))
        TR.location, TR.rotation_euler = (a + c) / 2 + Vector((0, -.12, .02)), (.38, 0, .1 * s)
        for o, q in zip(GV, (a, c)):
            o.location = q
        g = (d[:, 0] + lt * .5) % 1
        ST.set(np.column_stack([.45 * (d[:, 1] - .5) + .05 * np.sin(6 * g + 9 * d[:, 1]), .45 * (d[:, 2] - .5), .2 + .8 * g]), (.004 + .012 * g) * (1 - g) + 1e-5)
        cam((lerp(-.85, .45, ease(u)), lerp(-1.15, -.75, u), lerp(1.30, 1.62, u)), (.08, 1.05, lerp(.95, .92, u)), 24, roll=lerp(-.06, .07, u))
        return {}
    return anim


def s_candle(S, T):
    """And the age of this rock is less than sixty years. A cliff of golden layers wears a birthday crown and candles; next to it an old grey mountain with a long moss beard squints down at the child. Ziad between them as small as a thumb."""
    I.air("lemon", 1.4)
    K.terrain("gd", I.TUFF(), (60, 40), 170, lambda x, y: .16 * K.fbm(x * .8, y * .8, 4, 4), None).location = (0, 18, 0)

    def cake(x, y):
        r = math.hypot(x, y * 1.0)
        return 1.05 * (r < 1.35) * min(1, (1.35 - r) / .10) + .78 * (r < .95) * min(1, max(0, .95 - r) / .10) + .05 * K.fbm(x * 3, y * 3, 3, 4)
    Y_ = K.empty("yg", (1.15, 4.2, -.05))
    K.terrain("yg", I.TUFF(), (3.2, 3.2), 260, cake, Y_)
    PP = []
    for q in (-1, 1):
        K.prim("uv_sphere", "yg", A.CREAM(), Y_, loc=(q * .30, -.93, 1.36), scale=(.20, .12, .22), segments=40, ring_count=24)
        PP.append(K.prim("uv_sphere", "yg", A.BLACK(), Y_, loc=(q * .30, -1.035, 1.36), scale=(.085, .04, .10), segments=30, ring_count=18))
    MO = K.prim("uv_sphere", "yg", R.mat("mth", (.30, .05, .015), .6), Y_, loc=(0, -1.32, .62), scale=(.20, .05, .10), segments=30, ring_count=18)
    FL = []
    for i in range(7):
        a = i * 2 * PI / 7
        x, y = .68 * math.cos(a), .68 * math.sin(a)
        K.prim("cylinder", "cn", (I.VERM, I.OFFI, I.YEL)[i % 3](), Y_, loc=(x, y, 2.05), radius=.045, depth=.46, vertices=24)
        FL.append(K.prim("uv_sphere", "cn", K.pbr("cnf", (1, .6, .12), .4, emit=(1, .46, .06), es=3.), Y_, loc=(x, y, 2.38), scale=(.040, .040, .085), segments=20, ring_count=14))
    O_ = K.empty("ol", (-2.2, 7.2, -.1))
    K.terrain("ol", R.mat("olg", (.16, .16, .125), .85, bump=1.2, bscale=6, col2=(.08, .085, .065), cscale=1.4), (7.5, 6), 220, lambda x, y: 5.0 * math.exp(-(math.hypot(x, y) / 1.55) ** 2) + .55 * K.fbm(x * 1.2, y * 1.2, 5, 5) * min(1, math.exp(-(math.hypot(x, y) / 2.6) ** 2) * 2) - .1, O_)
    PO = []
    for q in (-1, 1):
        K.prim("uv_sphere", "ol", A.CREAM(), O_, loc=(q * .42, -1.32, 2.95), scale=(.27, .15, .25), segments=40, ring_count=24)
        PO.append(K.prim("uv_sphere", "ol", A.BLACK(), O_, loc=(q * .42 + .08, -1.45, 2.90), scale=(.09, .05, .10), segments=30, ring_count=18))
        K.prim("uv_sphere", "ol", bpy.data.materials["olg"], O_, loc=(q * .42, -1.30, 3.12), rot=(0, q * .2, 0), scale=(.32, .20, .16), segments=40, ring_count=24)
    qr = random.Random(5)
    for i in range(90):
        a = qr.uniform(-1, 1)
        L_ = qr.uniform(.7, 1.5) * (1 - .5 * a * a)
        x, y = .75 * a, -1.62 - .28 * (1 - a * a)
        K.tube("mo", [(x, y + .15, 2.35), (x * 1.05, y - .10, 2.35 - .5 * L_), (x * .8 + qr.uniform(-.08, .08), y - .18, 2.35 - L_)], .045, I.GREEN(), O_, [1, 1, .15])
    z = I.ziad((-.55, 2.6, .05), .25)
    I.key(1.45, (0, 3.6, 1.5))

    def anim(t, lt, u):
        s = math.sin(lt * 2.4)
        for i, o in enumerate(FL):
            o.scale = (.040, .040, .085 * (1 + .2 * math.sin(lt * 11 + i * 2)))
        for q, o in zip((-1, 1), PP):
            o.location = (q * .30 - .06, -1.035, 1.40)
        MO.scale = (.20, .05, .08 + .03 * abs(math.sin(lt * 4)))
        Y_.scale = (1 + .012 * s, 1 + .012 * s, 1 - .015 * s)
        O_.rotation_euler.y = .05 + .02 * math.sin(lt * 1.1)
        zi(T, t, z, (.44, -.28, 1.42 + .05 * s, -1.4, .7), (-.42, -.28, 1.18 - .04 * s, -1.2, .5), ease(seg(u, .05, .22)), yaw=.30 - .6 * seg(u, .5, .62), brows=.4, blink=lt - 1.4)
        cam((lerp(1.2, -.7, ease(u)), lerp(-1.6, -1.1, u), lerp(1.2, 1.6, u)), (lerp(-.1, .0, u), 4, lerp(1.45, 1.55, u)), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_shoes(S, T):
    """And whose shoe is this? A line of shoes on the golden ground: a slipper with a curled tip, a diver's flipper, a tiny baby boot, a clown's shoe; Burghi rolls along with the magnifying glass and shakes his head at each."""
    h = I.golden(seed=14)
    b = I.burghi()
    LN = lens()
    LN.scale = (.75,) * 3
    X_ = [-1.25, -.62, 0, .62, 1.25]
    Bs = [boot(.38, c) for c in (I.VERM, I.YEL, I.OFFI, A.LEATH, I.GOLD)]
    for i, o in enumerate(Bs):
        s = (1., 1.35, .55, 1.15, .9)[i]
        o.scale = (.38 * s * (1.5 if i == 1 else 1), .38 * s * (1.35 if i == 1 else 1), .38 * s * (.62 if i in (1, 4) else 1))
        o.location = (X_[i], .72 - .05 * abs(i - 2), h(X_[i], .7) + .09 * s)
        o.rotation_euler.z = .3 * math.sin(i * 2.2)
    K.tube("cu", [(X_[4] + .0, .40, .10), (X_[4] - .02, .24, .13), (X_[4] - .02, .18, .24), (X_[4] - .01, .25, .29)], .035, I.GOLD(), None, [1.4, 1, .7, .4])
    I.key(1.4, (0, 1.2, 1.0))

    def anim(t, lt, u):
        s = math.sin(lt * 5)
        x = lerp(-1.0, .75, ease(u))
        bu(T, t, lt, b, x, 1.35, .12, z=h(x, 1.35) + .03, look=(-.25, -.8), wide=.7, brow=.4, nod=.34, tilt=.10 * s, arms=(1.55, 1.0), blink=lt - 1.0)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.-1"].matrix_world.translation
        LN.location, LN.rotation_euler = p + Vector((0, -.06, .28)), (-.35, 0, 0)
        cam((lerp(-1.3, .4, ease(u)), lerp(-1.25, -1.0, u), lerp(.95, 1.15, u)), (lerp(-.70, .50, ease(u)), 1.1, lerp(.72, .78, u)), 22, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_fit(S, T):
    """Nobody knows. But they found a scientist who has the same size! Cinderella on the lava: on a velvet cushion the slab with the print; a bearded scientist in a wool hat puts the boot in: it fits; Ziad throws up his hands; the scientist blushes."""
    h = I.golden(seed=15, k=1.45)
    z = I.ziad((-.85, 1.85, h(-.85, 1.85) + .02), .45)
    sc = A.Man((.72, 2.25, h(.7, 2.2) + .02), -.30, (.10, .24, .15), hat="cap", beard=(.42, .20, .05), glasses=True, s=1.0, skin=(.46, .24, .13))
    CU = K.prim("uv_sphere", "cu", R.mat("cvl", (.42, .035, .012), .9, bump=.3, bscale=50), None, loc=(.40, 1.30, .22), scale=(.62, .42, .17), segments=60, ring_count=30)
    for sx in (-1, 1):
        for sy in (-1, 1):
            K.prim("uv_sphere", "cu", I.GOLD(), None, loc=(.40 + sx * .55, 1.30 + sy * .30, .22), radius=.045, segments=20, ring_count=12)
    sl_ = slab(.50, (.80, .60), 200, .05, (.40, 1.28, .43), .0)
    BT = boot(.50, A.LEATH)
    HR = W.Dots(500, (1, .70, .16), 1.1, "gl")
    d = np.random.default_rng(3).random((500, 5))
    I.key(1.4, (0, 1.6, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 2.6)
        k = ease(seg(u, .38, .58))
        sc.look(-.6 + .3 * s, -.7 + .9 * k, .08 if 1.2 < lt % 3.4 < 1.32 else 1, .5 * k)
        BT.location, BT.rotation_euler = (.40, 1.28, lerp(1.10, .55, k)), (.25 * (1 - k), 0, .15 * (1 - k))
        bpy.context.view_layer.update()
        for i in (-1, 1):
            sc.arm(i, sc.E.matrix_world.inverted() @ Vector((.40 + .12 * i, 1.50, lerp(1.30, .72, k))))
        up = ease(seg(u, .58, .68))
        g_ = 1.36 + .32 * up
        zi(T, t, z, (.42, -.30, g_ + .04 * s, -1.4, .7), (-.42, -.24, 1.12 + .52 * up - .03 * s, -1.3, .6), ease(seg(u, .05, .2)), yaw=.35 - .5 * seg(u, .2, .3) + .5 * seg(u, .4, .5), brows=.3 + .5 * up, blink=lt - 1.2)
        g = np.clip((u - .58) * 3.2 - .3 * d[:, 0], 0, 1)
        a = 6.283 * d[:, 1]
        HR.set(np.column_stack([.40 + 1.0 * g * np.cos(a) * (.4 + d[:, 2]), 1.28 + .5 * g * np.sin(a), .55 + 1.1 * g * (.3 + np.abs(np.sin(a)))]), (.005 + .009 * d[:, 3]) * (g > 0) * (1 - g) + 1e-5)
        cam((lerp(.95, -.40, ease(u)), lerp(-1.2, -.85, u), lerp(1.35, 1.2, u)), (.05, 1.7, lerp(1.05, 1.0, u)), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_wanted(S, T):
    """I will write them on the list of the wanted! A rock wall full of posters: a boot, a gull, a tomato, a potato; Burghi hammers a new one on, turns, salutes."""
    h = I.golden(seed=16)
    WB = K.prim("cube", "wb", A.WOOD(), None, loc=(.05, 2.35, 1.25), scale=(1.75, .05, .85), size=2, bevel=.02)
    qr = random.Random(3)
    PS = [(-1.15, 1.55), (-.45, 1.62), (.95, 1.60), (-1.10, .85), (1.05, .88), (.30, 1.58)]
    for i, (x, z_) in enumerate(PS):
        e = K.empty("po", (x, 2.27, z_))
        e.rotation_euler.y = qr.uniform(-.10, .10)
        K.prim("cube", "po", A.PAPER(), e, scale=(.27, .006, .33), size=2, bevel=.003)
        K.prim("cube", "po", I.VERM(), e, loc=(0, -.008, .25), scale=(.20, .003, .028), size=2)
        for j in range(2):
            K.prim("cube", "po", A.INK(), e, loc=(0, -.008, -.22 - .045 * j), scale=(.17 - .05 * j, .003, .008), size=2)
        K.prim("uv_sphere", "po", I.GOLD(), e, loc=(0, -.015, .30), radius=.016, segments=16, ring_count=10)
        if i in (0, 5):
            o = boot(.26, (I.OFFI, A.LEATH)[i > 0])
            o.parent = e
            o.location, o.rotation_euler, o.scale = (0, -.03, .0), (0, 0, PI / 2), (.05, .26, .26)
        elif i == 1:
            I.Tomato((0, -.03, -.10), .75, False, e).act(0, (.5, .3), .8, .3)
        elif i == 2:
            I.potato(e, .10, 3, (0, -.03, .02))
        elif i == 3:
            q = I.Puffin((0, -.05, -.16), .3, .62)
            q.E.parent = e
            q.act(0, (.3, 0))
        else:
            sp, _ = I.sprout((0, -.03, -.15), 1.2, e, True)
    NP = K.empty("np", (0, 0, 0))
    K.prim("cube", "np", A.PAPER(), NP, scale=(.24, .006, .30), size=2, bevel=.003)
    K.prim("cube", "np", I.VERM(), NP, loc=(0, -.008, .22), scale=(.18, .003, .026), size=2)
    o = boot(.24, I.YEL)
    o.parent = NP
    o.location, o.rotation_euler, o.scale = (0, -.03, .0), (0, 0, PI / 2), (.05, .24, .24)
    b = I.burghi()
    I.key(1.4, (0, 1.6, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .10, .34))
        s = math.sin(lt * 8) * (.34 < u < .56)
        tn = ease(seg(u, .58, .72))
        NP.location, NP.rotation_euler = Vector((lerp(-.55, -.28, k), lerp(1.2, 2.24, k), lerp(1.0, .84, k))), (0, .06, 0)
        bu(T, t, lt, b, .15, 1.45, lerp(2.4, .08, tn), z=h(.1, 1.45) + .03, look=(.0, .05), wide=.3 + .3 * tn, brow=-.3, tilt=.04 * math.sin(lt * 3), nod=0, arms=(lerp(1.6 + .3 * s, 1.0, tn), lerp(1.4, 2.62, tn)), blink=lt - 2.4)
        cam((lerp(-1.1, .6, ease(u)), lerp(-1.25, -.85, u), lerp(1.35, 1.15, u)), (.04, 2.0, lerp(1.15, 1.10, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim
