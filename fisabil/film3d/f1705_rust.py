"""FILM 17, scene 5: the blood group.

Lines: 0 Z because it is rust! iron touched the air and rusted | 1 B I am bleeding too! save me! | 2 Z you need a little oil | 3 B and the ice too? | 4 Z no; its water is full of dissolved iron; you do not see it until the air reaches it | 5 B so... this mountain is my relative! |
6 Z in human blood there is iron as well, and it is one of the secrets of its red | 7 B iron in you, iron in me, iron in it: we are a family! | 8 Z we know what comes out of it; but where does it come from? | 9 B easy! we open it and look! | 10 Z we do not open the patient before we take a picture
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
SOURCES = [(0, 0, "Harvard 2009"), (4, 4, "Harvard 2009"), (6, 6, "NIH")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_rust)), dict(t0=w(1) - .3, f=live(s_panic)), dict(t0=w(2) - .3, f=live(s_bath)), dict(t0=w(3) - .3, f=live(s_oilice)), dict(t0=w(4) - .3, f=live(s_glasses)), dict(t0=w(5) - .3, f=live(s_photo)), dict(t0=w(6) - .3, f=live(s_blood)),
            dict(t0=w(7) - .3, f=live(s_family)), dict(t0=w(8) - .3, f=live(s_mouth)), dict(t0=w(9) - .3, f=live(s_opener)), dict(t0=w(10) - .3, f=live(s_xray))]


RUST = lambda: R.mat("rus", (.34, .075, .012), 1., bump=1., bscale=26, col2=(.50, .16, .02), cscale=6)


def s_rust(S, T):
    """Because it is rust! A bright new screw as tall as a tower on a wet plate; from the thread red brown flowers break out, one after the other, they climb round and round up to the head till the whole screw is a rusty tree in autumn; Ziad, tiny, leans on it."""
    K.world((.040, .036, .018), 1)
    H_.gradient((0, 9, -3), (34, 14), [(0, (.05, .05, .02)), (.4, (.32, .20, .05)), (.7, (.12, .20, .10)), (1, (.02, .10, .06))], .9)
    K.terrain("pl", R.mat("wet", (.05, .16, .10), .06, coat=1., bump=.15, bscale=3), (16, 12), 60, lambda x, y: .02 * K.fbm(x, y, 1, 3), None)
    st = K.pbr("sts", (.62, .60, .46), .18, .9)
    H_t = 4.2
    n, m = 900, 9
    v = []
    for j in range(n):
        a, z = j * .10, .25 + (H_t - .85) * j / n
        for i in range(m):
            q = i / (m - 1)
            r = .46 + .17 * (1 - abs(2 * q - 1))
            v.append((r * math.cos(a), r * math.sin(a), z + .036 * (2 * q - 1) * 1.3))
    K.mesh("th", v, [(j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i) for j in range(n - 1) for i in range(m - 1)], st, None)
    K.prim("cylinder", "th", st, None, loc=(0, 0, H_t / 2 - .1), radius=.47, depth=H_t - .3, vertices=70)
    K.prim("cylinder", "th", st, None, loc=(0, 0, H_t - .22), radius=.95, depth=.34, vertices=6, bevel=.05)
    FLW = []
    for i in range(190):
        q = random.Random(i)
        z = .2 + (H_t - .5) * (i / 190) ** .9
        a = i * 2.4 + q.uniform(-.3, .3)
        r = .60 if z < H_t - .5 else .92
        o = M.chunk(None, q.uniform(.10, .24), i % 9, RUST(), .55, 3)
        o.location, o.rotation_euler = (r * math.cos(a), r * math.sin(a), z), (q.uniform(-.6, .6), q.uniform(-.6, .6), a)
        FLW.append((o, i / 190))
    z = M.ziad((1.15, -.85, 0), -.15)
    K.light("AREA", (-4, -5, 5), 900, (1, .78, .42), 2, (0, 0, 2)).visible_glossy = False
    K.light("AREA", (4, -3, 3), 330, (.42, 1, .66), 2, (0, 0, 2)).visible_glossy = False
    K.light("AREA", (1, 4, 6), 700, (1, .70, .32), 2, (0, 0, 2))
    LF = W.Dots(120, (.55, .15, .02), .1, "lf")
    A = np.random.default_rng(2).random((120, 4))

    def anim(t, lt, u):
        for o, q in FLW:
            g = seg(u, .10 + .62 * q, .20 + .62 * q)
            s = ease(g) * (1 + .25 * math.sin(PI * g))
            o.scale = (s + 1e-4,) * 3
        zi(T, t, z, (.30, -.38, 1.10, -1.3, .4), (-.44, .10, 1.30, -1.2, .3), 1., brows=.4, yaw=-.2, pitch=-.12, blink=lt - 2.1)
        f = (lt * .28 + A[:, 0]) % 1
        an = 2 * PI * A[:, 1] + f * 3
        LF.set(np.column_stack([(.8 + .9 * A[:, 2]) * np.cos(an), (.8 + .9 * A[:, 2]) * np.sin(an), 4.0 * (1 - f)]), .022 * A[:, 3] * (u > .5) * (1 - f))
        a = lerp(-.55, .35, ease(u))
        cam((6.2 * math.sin(a), -6.2 * math.cos(a), lerp(.9, 2.6, u)), (0, 0, lerp(1.3, 2.2, ease(u))), 25, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_panic(S, T):
    """I am bleeding too! Save me! Burghi has jumped on the operating table himself, wheel in the air; he sticks plasters on every part of him that he can reach, one over his mouth."""
    tk = M.tent()
    M.bed()
    b = M.burghi()
    PL = []
    q = random.Random(4)
    B, H = bpy.data.objects["b_body"], bpy.data.objects["b_head"]
    for i in range(13):
        a, z = q.uniform(-1.3, 1.3), q.uniform(-.7, .8)
        c = math.sqrt(1 - z * z)
        par, r, o = (B, (.275, .24, .275), .20) if i % 2 else (H, (.335, .275, .255), .22)
        p = M.plaster(.115, par, (r[0] * c * math.sin(a), -r[1] * c * math.cos(a), o + r[2] * z))
        p.rotation_euler = (0, q.uniform(-1.2, 1.2), a)
        PL.append(p)

    def anim(t, lt, u):
        tk(t, .8)
        s = math.sin(lt * 9)
        bu(T, t, lt, b, look=(.8 * math.sin(lt * 5), .3), wide=1.2, brow=-1., tilt=.16 * s, arms=(2.0 + .5 * s, 2.0 - .5 * s), shake=1., blink=9)
        b.location, b.rotation_euler = (.55 + .05 * s, .40, .98), (-.15, -1.25 + .08 * s, .25)
        for i, p in enumerate(PL):
            k = ease(seg(u, .04 + .058 * i, .10 + .058 * i))
            p.scale = (.115 * (k * (1 + .5 * math.sin(PI * k))) + 1e-4,) * 3
        cam((lerp(-1.3, .5, ease(u)), lerp(-2.8, -2.3, u), lerp(2.2, 1.6, u)), (-.08, .3, 1.22), 27, roll=lerp(.10, -.08, u))
        return {}
    return anim


def s_bath(S, T):
    """You need a little oil. Burghi up to his neck in a bath tub of golden oil, a duck, foam, a brush; Ziad pours from an oil can with a neck as long as a swan's; Burghi slowly goes under with delight."""
    tk = M.tent()
    b = M.burghi(steth=False)
    TB = K.empty("tb", (-.15, .20, 0))
    V.lathe("tb", [(0, .16), (.40, .17), (.56, .30), (.64, .70), (.69, .74), (.70, .71), (.62, .66), (.54, .32), (.38, .21), (0, .20)], M.CREAM(), TB, n=80, sx=1.35)
    for x in (-.5, .5):
        for y in (-.3, .3):
            K.prim("uv_sphere", "tb", M.BRASS(), TB, loc=(x, y, .08), scale=(.07, .07, .09), segments=24, ring_count=14)
    ol = K.pbr("oil", (.70, .30, .01), .04, coat=1., bump=.10, bscale=5)
    K.prim("cylinder", "ol", ol, TB, loc=(0, 0, .60), scale=(1.35, 1, 1), radius=.60, depth=.02, vertices=80)
    for i in range(34):
        q = random.Random(i)
        a, r = q.uniform(0, 6.3), q.uniform(.35, .56)
        K.prim("uv_sphere", "fm", K.pbr("fom", (.88, .80, .56), .1, coat=1., alpha=.8) if i == 0 else bpy.data.materials["fom"], TB, loc=(1.35 * r * math.cos(a), r * math.sin(a), .62), radius=q.uniform(.03, .085), segments=24, ring_count=14)
    DK = K.empty("dk", (0, 0, 0))
    K.prim("uv_sphere", "dk", M.YEL(), DK, scale=(.085, .11, .07), segments=30, ring_count=18)
    K.prim("uv_sphere", "dk", M.YEL(), DK, loc=(0, -.07, .09), radius=.058, segments=30, ring_count=18)
    K.prim("cone", "dk", M.REDB(), DK, loc=(0, -.14, .085), rot=(PI / 2, 0, 0), radius1=.026, radius2=.008, depth=.05, vertices=20)
    for s in (-1, 1):
        K.prim("uv_sphere", "dk", M.BLACK(), DK, loc=(s * .025, -.118, .11), radius=.010, segments=12, ring_count=8)
    z = M.ziad((1.05, -.10, 0), -1.0)
    CN = K.empty("cn", (0, 0, 0))
    V.lathe("cn", [(0, 0), (.10, 0), (.105, .03), (.03, .16), (.018, .20)], M.REDB(), CN, n=40)
    K.tube("cn", [(0, 0, .19), (-.02, 0, .34), (-.18, 0, .46), (-.40, 0, .42)], .014, M.BRASS(), CN, [1.3, 1, .8, .5])
    ST = K.tube("so", [(0, 0, 0)] * 4, .012, ol)

    def anim(t, lt, u):
        tk(t)
        k = ease(seg(u, .5, .95))
        bu(T, t, lt, b, -.25, .20, .15, z=lerp(.0, -.22, k), look=(.2, .3), wide=.0, brow=.6, tilt=.08 * math.sin(lt * 2), arms=(.6, .6), blink=(lt % .18) if u > .55 else lt - .6)
        DK.location, DK.rotation_euler = (.42, -.12, .645 + .012 * math.sin(lt * 3)), (0, .10 * math.sin(lt * 2.4), .5 + .4 * math.sin(lt * .8))
        zi(T, t, z, None, (-.22, -.52, 1.34, -1.6, .4), 1., brows=.4, pitch=.12, blink=lt - 1.2)
        p = z.matrix_world @ Vector((-.20, -.60, 1.28))
        CN.location, CN.rotation_euler = p, (0, -.42, 0)
        tip = CN.matrix_basis @ Vector((-.40, 0, .42))
        top = Vector((-.15, .12, lerp(1.38, 1.16, k)))
        for i, q in enumerate(ST.data.splines[0].bezier_points):
            f = i / 3
            q.co = tip.lerp(top, f) + Vector((-.10 * math.sin(PI * f), 0, .06 * math.sin(PI * f)))
        cam((lerp(-1.2, .4, ease(u)), lerp(-2.7, -2.4, u), lerp(1.7, 1.4, u)), (.18, .1, 1.0), 27, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_oilice(S, T):
    """And the ice too? Burghi, shining like new, gives the patient on the table a drop of oil from the can: the lump of ice shoots like a bar of soap over the table, out of his claws, round the tent, and back."""
    tk = M.tent()
    M.bed()
    b = M.burghi()
    E = K.empty("ic", (0, 0, 0))
    M.chunk(E, .30, 6, M.ICE(), .7)
    V.bobble(E, (-.05, 0, .16), .10, (.02, .20, .15), "np", .9, -.2)
    for s in (-1, 1):
        K.prim("uv_sphere", "ey", M.CREAM(), E, loc=(s * .08, -.24, .07), radius=.05, segments=26, ring_count=16)
        K.prim("uv_sphere", "ey", M.BLACK(), E, loc=(s * .08, -.285, .07), radius=.020, segments=20, ring_count=12)
    SP = W.Dots(60, (.80, .38, .02), .3, "sp")
    A = np.random.default_rng(2).random((60, 3))

    def anim(t, lt, u):
        tk(t)
        g = seg(u, .28, 1.)
        a = -PI / 2 + 2 * PI * g * 1.25
        x = 1.35 * math.cos(a) if g > 0 else 0
        y = -.25 + .95 * math.sin(a) * 1. if g > 0 else -.0
        x, y = (1.75 * math.sin(2 * PI * g * 1.2), .15 - .95 * abs(math.sin(PI * g * 1.2))) if g > 0 else (0, .15)
        zz = .98 + (.75 * abs(math.sin(PI * g * 2.4)) if g > 0 else 0)
        E.location, E.rotation_euler = (x, y, zz), (0, lt * 3 * (g > 0), lt * 7 * (g > 0))
        bu(T, t, lt, b, lerp(-.35, -.1, u), .95, 0, z=.10, look=(max(-1, min(1, x)), .3 * (g > 0) - .3), wide=.4 + .8 * (g > 0), brow=.3 - (g > 0), yaw=.25 * max(-1, min(1, x)), arms=(1.6 + .6 * (g > 0), 1.6 + .6 * (g > 0)), blink=lt - .7)
        f = np.clip((lt - .28 * lt / max(.01, u)) * 1.6, 0, 1)
        an = 2 * PI * A[:, 0]
        SP.set(np.column_stack([.8 * f * A[:, 1] * np.cos(an), .15 + .6 * f * A[:, 1] * np.sin(an), .92 + 1.1 * f * A[:, 2] - 1.2 * f * f]), .013 * A[:, 1] * (0 < f < 1))
        cam((lerp(1.2, -.6, ease(u)), lerp(-3.4, -2.9, u), lerp(1.5, 1.8, u)), (0, .3, 1.15), 26, roll=lerp(.07, -.07, u))
        return {}
    return anim


def s_glasses(S, T):
    """No; its water is full of dissolved iron. You do not see it until the air reaches it. Twenty tall glasses of clear water in a curve on a long table; Ziad squeezes a brass bellows at the first one: bubbles, and one after the other they turn straw, amber, red, like a row of lamps."""
    tk = M.tent()
    K.prim("cube", "tb", M.WOOD(), None, loc=(0, .15, .74), scale=(2.6, .42, .035), size=2, bevel=.012)
    GG = []
    gm = K.pbr("gls", (.86, 1, .80), .02, coat=1., alpha=.09)
    for i in range(16):
        x = -1.35 + .24 * i
        y = .10 + .16 * math.sin(i * .45)
        V.lathe("gl", [(0, 0), (.055, 0), (.075, .30), (.071, .30), (.052, .012), (0, .01)], gm, None, n=40).location = (x, y, .776)
        m = K.pbr("w%d" % i, (.80, 1, .82), .03, coat=1., alpha=.45)
        V.lathe("gw", [(0, .014), (.052, .014), (.068, .24), (0, .242)], m, None, n=40).location = (x, y, .776)
        GG.append((m.node_tree.nodes["Principled BSDF"].inputs, x, y))
    K.tube("pp", [(-1.62, -.16, 1.05), (-1.45, .02, 1.18), (-1.35, .10, 1.10), (-1.35, .10, .84)], .010, M.BRASS())
    z = M.ziad((-2.0, .30, 0), .75)
    BL = K.empty("bl", (0, 0, 0))
    PAD = [K.prim("cube", "bl", M.WOOD(), BL, scale=(.13, .02, .10), size=2, bevel=.02) for _ in range(2)]
    LT = K.prim("cube", "bl", M.LEATH(), BL, scale=(.115, 1, .085), size=2, bevel=.012)
    BB = W.Dots(160, (.95, 1, .80), .3, "bb")
    A = np.random.default_rng(3).random((160, 3))

    def anim(t, lt, u):
        tk(t)
        s = .5 + .5 * math.sin(lt * 7)
        zi(T, t, z, (.20 + .04 * s, -.46, 1.10, -1.3, .5), (-.20 - .04 * s, -.46, 1.10, -1.3, .5), 1., brows=.4, yaw=.2, pitch=.10, blink=lt - 2.2)
        BL.location, BL.rotation_euler = z.matrix_world @ Vector((0, -.58, 1.08)), (0, 0, z.rotation_euler.z + PI / 2)
        for p, sd in zip(PAD, (-1, 1)):
            p.location = (0, sd * (.05 + .07 * s), 0)
        LT.scale.y = .05 + .07 * s
        P = []
        for i, (I, x, y) in enumerate(GG):
            k = seg(u, .22 + .040 * i, .34 + .040 * i)
            a, b_, c = (.80, 1, .82), (.82, .36, .05), (.42, .014, .004)
            col = [lerp(p, q, k * 2) for p, q in zip(a, b_)] if k < .5 else [lerp(p, q, k * 2 - 1) for p, q in zip(b_, c)]
            I["Base Color"].default_value, I["Alpha"].default_value = (*col, 1), lerp(.45, .96, k)
            for j in range(10):
                q = A[i * 10 + j]
                f = (lt * 1.3 + q[0]) % 1
                P.append((x + .04 * (q[1] - .5) * 2, y + .04 * (q[2] - .5) * 2, .80 + .22 * f, .008 * (.05 < k < .98)))
        P = np.array(P)
        BB.set(P[:, :3], P[:, 3])
        cam((lerp(-1.9, 1.2, ease(u)), lerp(-1.9, -2.2, u), lerp(1.3, 1.45, u)), (lerp(-1.4, .55, ease(u)), .15, lerp(1.10, .98, u)), 27, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_photo(S, T):
    """So... this mountain is my relative! A family photo in an old frame: a kettle with glasses, an iron with a hat, a toaster, a key, a spoon as a baby, Burghi in the middle, and behind all of them, huge, with a bow tie, the glacier; the flash goes."""
    K.world((.040, .034, .018), 1)
    K.prim("cube", "wl", R.mat("wlg", (.05, .19, .10), .9, bump=.2, bscale=7), None, loc=(0, 2.6, 2), scale=(6, .05, 4), size=2)
    for s, a in (((1.97, .10, .105), (0, -.12)), ((1.97, .10, .105), (0, 2.42))):
        K.prim("cube", "fr", M.BRASS(), None, loc=(0, -.35, a[1]), scale=s, size=2, bevel=.03)
    for x in (-1.86, 1.86):
        K.prim("cube", "fr", M.BRASS(), None, loc=(x, -.35, 1.15), scale=(.10, .09, 1.36), size=2, bevel=.03)
    IC = K.empty("ic", (0, 1.5, 1.12))
    M.chunk(IC, 1.05, 11, M.ICE(), 1.0, 5).scale = (1.25, .55, 1.)
    EY = []
    for s in (-1, 1):
        K.prim("uv_sphere", "ey", M.CREAM(), IC, loc=(s * .30, -.60, .80), scale=(.17, .12, .19), segments=36, ring_count=20)
        EY.append(K.prim("uv_sphere", "ey", M.BLACK(), IC, loc=(s * .30, -.71, .78), scale=(.06, .03, .07), segments=26, ring_count=16))
        K.mesh("bt", [(0, -.66, .20), (s * .24, -.70, .32), (s * .24, -.70, .08)], [(0, 1, 2)], M.REDB(), IC, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .05
    b = M.burghi()
    st = M.STEEL()
    KE = K.empty("ke", (-1.10, .35, 0))
    V.lathe("ke", [(0, .30), (.26, .30), (.30, .42), (.24, .66), (.12, .74), (.03, .76), (.04, .82), (0, .84)], M.BRASS(), KE, n=60)
    K.tube("ke", [(-.26, 0, .44), (-.42, 0, .58), (-.46, 0, .72)], .045, M.BRASS(), KE, [1.3, 1, .7])
    K.tube("ke", [(-.16, 0, .72), (-.12, 0, .96), (.12, 0, .96), (.16, 0, .72)], .022, M.BLACK(), KE)
    K.prim("cube", "ke", M.WOOD(), KE, loc=(0, 0, .15), scale=(.26, .22, .15), size=2, bevel=.02)
    IR = K.empty("ir", (1.12, .30, 0))
    K.prim("cube", "ir", M.WOOD(), IR, loc=(0, 0, .20), scale=(.28, .22, .20), size=2, bevel=.02)
    K.mesh("ir", [(-.24, .13, .40), (.10, .13, .40), (.30, 0, .40), (.10, -.13, .40), (-.24, -.13, .40), (-.20, .09, .62), (.05, .09, .60), (.18, 0, .56), (.05, -.09, .60), (-.20, -.09, .62)], [(0, 1, 2, 3, 4), (5, 9, 8, 7, 6), (0, 5, 6, 1), (1, 6, 7, 2), (2, 7, 8, 3), (3, 8, 9, 4), (4, 9, 5, 0)], st, IR, smooth=False)
    K.tube("ir", [(-.14, 0, .61), (-.14, 0, .76), (.06, 0, .76), (.06, 0, .60)], .026, M.BLACK(), IR)
    TO = K.empty("to", (.66, -.05, 0))
    K.prim("cube", "to", M.REDB(), TO, loc=(0, 0, .22), scale=(.21, .14, .16), size=2, bevel=.06)
    TS = [K.prim("cube", "to", R.mat("tst", (.46, .20, .04), .95, bump=.6, bscale=30), TO, loc=(0, y, .36), scale=(.13, .02, .10), size=2, bevel=.02) for y in (-.05, .05)]
    SP = K.empty("sp", (-.58, -.08, 0))
    K.tube("sp", [(0, 0, .02), (0, 0, .30)], .016, st, SP)
    K.prim("uv_sphere", "sp", st, SP, loc=(0, 0, .38), scale=(.075, .030, .10), segments=36, ring_count=20)
    for E, p, r in ((KE, (0, -.27, .52), .055), (IR, (.02, -.14, .50), .045), (TO, (0, -.155, .26), .045), (SP, (0, -.03, .39), .026)):
        for s in (-1, 1):
            K.prim("uv_sphere", "ey", M.CREAM(), E, loc=(p[0] + s * r * 1.15, p[1], p[2]), radius=r, segments=24, ring_count=14)
            K.prim("uv_sphere", "ey", M.BLACK(), E, loc=(p[0] + s * r * 1.15, p[1] - r * .82, p[2]), radius=r * .42, segments=18, ring_count=10)
    fl = K.light("AREA", (-.5, -4.2, 2.4), 1, (1, .95, .75), .5, (0, 0, 1))
    fl.visible_glossy = False
    M.key(1.2, (0, 0, 1.1))

    def anim(t, lt, u):
        bu(T, t, lt, b, 0, .15, 0, look=(0, 0), wide=.3, brow=.9, tilt=.05 * math.sin(lt * 3), arms=(1.0, 2.2), blink=lt - .72 * lt / max(.01, u))
        j = abs(math.sin(lt * 5))
        KE.location.z, IR.rotation_euler.y, SP.location.z = .02 * j, .04 * math.sin(lt * 4), .05 * j
        for i, o in enumerate(TS):
            o.location.z = .36 + .45 * max(0, math.sin(PI * seg(u, .35, .60)))
        IC.rotation_euler.y = .02 * math.sin(lt * 2)
        for o, s in zip(EY, (-1, 1)):
            o.location.x = s * .30 + .04 * math.sin(lt * 1.7)
        fl.data.energy = 1 + 1500 * math.exp(-((u - .74) / .02) ** 2)
        cam((lerp(.7, -.15, ease(u)), lerp(-3.6, -5.0, ease(u)), lerp(1.2, 1.25, u)), (0, .2, 1.13), 28, roll=lerp(.05, -.01, u))
        return {}
    return anim


def s_blood(S, T):
    """In human blood there is iron as well, and it is one of the secrets of its red. We rush through a blood vessel: a soft red tunnel full of round, dented discs; every disc carries four little gold lamps: the iron."""
    K.world((.05, .012, .006), 1)
    n, m = 110, 70
    wm = R.mat("wv", (.46, .045, .018), .45, bump=.5, bscale=3, col2=(.30, .018, .008), cscale=1.2, coat=.7, sss=.2)

    def cx(y):
        return np.array([.9 * math.sin(y * .13), .6 * math.sin(y * .17 + 1)])
    v = []
    for j in range(n):
        y = -3 + 45 * j / n
        c = cx(y)
        for i in range(m):
            a = 2 * PI * i / m
            r = 2.5 * (1 + .07 * math.sin(3 * a + y * .5) + .05 * math.sin(y * 1.3))
            v.append((c[0] + r * math.cos(a), y, c[1] + r * math.sin(a)))
    K.mesh("ves", v, [(j * m + i, (j + 1) * m + i, (j + 1) * m + (i + 1) % m, j * m + (i + 1) % m) for j in range(n - 1) for i in range(m)], wm, None)
    pr = [(0, .035), (.10, .045), (.24, .10), (.33, .10), (.40, .04), (.41, 0), (.40, -.04), (.33, -.10), (.24, -.10), (.10, -.045), (0, -.035)]
    rm = R.mat("rbc", (.56, .022, .006), .28, coat=.8, sss=.15, bump=.08, bscale=8)
    gm = K.pbr("fe", (1, .60, .08), .25, .4, emit=(1, .52, .05), es=2.2)
    base = V.lathe("rb", pr, rm, None, n=50)
    lam = K.prim("uv_sphere", "fe", gm, None, radius=.045, segments=16, ring_count=10)
    CE, q = [], random.Random(6)
    for i in range(64):
        E = K.empty("ce", (0, 0, 0))
        o = bpy.data.objects.new("rb", base.data)
        K.link(o, E)
        md = o.modifiers.new("s", "SUBSURF")
        md.levels = md.render_levels = 1
        for k in range(4):
            l = bpy.data.objects.new("fe", lam.data)
            K.link(l, E)
            l.location = (.17 * math.cos(k * PI / 2 + .7), .17 * math.sin(k * PI / 2 + .7), .10)
        a, r = q.uniform(0, 6.3), 2.0 * math.sqrt(q.random()) + .1
        CE.append((E, a, r, q.random(), [q.uniform(-1, 1) for _ in range(3)], q.uniform(.8, 1.2)))
    base.location = lam.location = (0, -60, 0)
    K.light("POINT", (0, -1.6, .8), 150, (1, .72, .40), .5)
    bl = K.light("POINT", (.6, 9, .5), 420, (1, .50, .16), .8)
    K.light("POINT", (-.6, 20, 0), 900, (1, .42, .14), 1.)

    def anim(t, lt, u):
        p = 1 + .5 * max(0, math.sin(lt * 5.5)) ** 3
        for E, a, r, f, s, v_ in CE:
            y = 32 - ((lt * 5.5 * v_ + .25 * math.sin(lt * 5.5) + f * 34) % 34)
            c = cx(y)
            E.location = (c[0] + r * math.cos(a + .15 * lt), y, c[1] + r * math.sin(a + .15 * lt))
            E.rotation_euler = (s[0] * lt + f * 6, s[1] * lt * 1.4 + f * 9, s[2] * lt)
        bl.data.energy = 420 * p
        cam((lerp(-.5, .5, u), -2.4, lerp(.2, .7, u)), (.9 * math.sin(1.0), 8, .5), 19, roll=lerp(-.35, .35, u))
        return {}
    return anim


def s_family(S, T):
    """Iron in you, iron in me, iron in it: we are a family! Burghi throws one arm round Ziad and one round a lump of the glacier with a night cap and squeezes; Ziad's hat jumps; the ice melts a little with emotion."""
    M.air("day")
    M.Glacier()
    b = M.burghi()
    z = M.ziad((.62, 2.55, 0), -.12)
    E = K.empty("ic", (-.80, 2.6, 0))
    M.chunk(E, .55, 6, M.ICE(), 1.15).location = (0, 0, .60)
    V.bobble(E, (0, 0, 1.12), .20, (.02, .20, .15), "np", .9, .15)
    EY = []
    for s in (-1, 1):
        e = K.empty("ey", (s * .14, -.50, .80), E)
        K.prim("uv_sphere", "ey", M.CREAM(), e, scale=(.10, .06, .11), segments=30, ring_count=18)
        K.prim("uv_sphere", "ey", M.BLACK(), e, loc=(-s * .015, -.05, 0), scale=(.042, .020, .048), segments=24, ring_count=14)
        EY.append(e)
    TR = [K.prim("uv_sphere", "tr", K.pbr("ter", (.70, 1, .80), .02, coat=1., alpha=.7), E, radius=.035, segments=20, ring_count=12) for _ in range(2)]
    M.key(1.2, (0, 2.5, 1.2))

    def anim(t, lt, u):
        h = ease(seg(u, .30, .5)) * (1 + .12 * math.sin(lt * 9) * (u > .5))
        bu(T, t, lt, b, -.08, 2.45, 0, look=(.7 * math.sin(lt * 2.2), .1), wide=.4, brow=.9, tilt=.10 * math.sin(lt * 4), arms=(1.55 + .2 * h, 1.55 + .2 * h), blink=lt - 1.9)
        for s in (-1, 1):
            o = bpy.data.objects["b_arm.%d" % s]
            o.rotation_euler = (-1.0, s * .0 - s * .75 * h, s * .35)
        z.location.x = .62 - .10 * h
        z.rotation_euler = (0, -.07 * h, -.12)
        zi(T, t, z, None, (-.30, -.30, 1.05, -1.0, .5), 1., brows=.9 * h, yaw=.25, tilt=-.10 * h, blink=lt - 1.2)
        E.location.x, E.scale = -.80 + .09 * h, (1 - .10 * h, 1, 1 + .06 * h)
        for i, (o, s) in enumerate(zip(TR, (-1, 1))):
            f = (lt * .7 + i * .5) % 1
            o.location, o.scale = (s * .16, -.56 - .02 * f, .74 - .55 * f), ((u > .5) * (1 - .4 * f) + 1e-4,) * 3
        cam((lerp(-1.0, .7, ease(u)), lerp(-.7, -.2, u), lerp(1.0, 1.4, u)), (-.05, 2.6, 1.05), 26, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_mouth(S, T):
    """We know what comes out of it. But where does it come from? Evening; Ziad has climbed to the dark mouth, icicles round it like teeth; he holds a lantern in: red light on wet ice walls, far back it bends round a corner; a breath from inside blows his hat."""
    M.air("eve", .8)
    n, m = 90, 60
    dm = M.DEEP()
    v = []
    for j in range(n):
        q = j / (n - 1)
        y = -.6 + 11 * q
        c = (1.9 * max(0, q - .35) ** 1.5 * 3, .30 * math.sin(q * 5))
        for i in range(m):
            a = 2 * PI * i / m
            r = lerp(1.35, .85, min(1, q * 2.4)) * (1 + .22 * K.fbm(math.cos(a) * 1.3, math.sin(a) * 1.3, y * .6, 4)) + .8 * max(0, .06 - q) * 12
            v.append((c[0] + 1.25 * r * math.cos(a), y, 1.25 + c[1] + r * math.sin(a)))
    K.mesh("tun", v, [(j * m + i, (j + 1) * m + i, (j + 1) * m + (i + 1) % m, j * m + (i + 1) % m) for j in range(n - 1) for i in range(m)], dm, None)
    for i in range(15):
        a = lerp(.25, PI - .25, i / 14)
        L_ = random.Random(i).uniform(.25, .70)
        V.lathe("ti", [(0, -L_), (.012, -L_ + .03), (.05, -.10), (.09, .05), (0, .12)], dm, None, n=20).location = (1.62 * math.cos(a), -.35, 1.25 + 1.25 * math.sin(a))
    N = 100
    RV = K.mesh("rv", [(0, 0, 0)] * (N * 9), [(j * 9 + i, j * 9 + i + 1, (j + 1) * 9 + i + 1, (j + 1) * 9 + i) for j in range(N - 1) for i in range(8)], M.RED(), None)
    z = M.ziad((-.62, .5, .22), PI - .5)
    l = K.light("POINT", (0, 0, 0), 60, (1, .58, .20), .06)
    LN = K.empty("ln", (0, 0, 0))
    V.lathe("ln", [(0, 0), (.06, 0), (.07, .02), (.05, .04), (.055, .16), (.02, .20), (0, .21)], M.AMBER(4.), LN, n=30)
    rl = K.light("POINT", (1.6, 7.5, 1.2), 160, (1, .12, .03), .3)
    SN = W.Dots(150, (1, .8, .5), .4, "sn")
    A = np.random.default_rng(3).random((150, 3))

    def anim(t, lt, u):
        k = ease(seg(u, .08, .35))
        zi(T, t, z, None, (-.30, lerp(-.36, -.62, k), lerp(1.1, 1.42, k), -1.6, .4), 1., brows=.3, yaw=.10, lean=.10 * k, blink=9)
        p = z.matrix_world @ Vector((-.30, lerp(-.42, -.68, k), lerp(.88, 1.20, k)))
        LN.location, LN.rotation_euler = p, (0, .12 * math.sin(lt * 3), 0)
        l.location = p + Vector((0, .02, .1))
        l.data.energy = 60 * (.9 + .1 * math.sin(lt * 15))
        q = np.linspace(0, 1, N)
        y = -.6 + 11 * q
        cx_ = 5.7 * np.maximum(0, q - .35) ** 1.5
        P = []
        for i in range(9):
            c = -1 + i / 4
            w = .34 + .06 * np.sin(y * 2)
            P.append(np.column_stack([cx_ + .25 + c * w, y, .28 + .30 * np.sin(q * 5) + .10 * c * c + .02 * np.sin(y * 6 + lt * 8 + c * 3)]))
        RV.data.vertices.foreach_set("co", np.stack(P, 1).astype(np.float32).ravel())
        RV.data.update()
        f = (lt * .6 + A[:, 0]) % 1
        SN.set(np.column_stack([1.2 * (A[:, 1] - .5) * 2 + 1.2 * (1 - f), 7 - 8.5 * f, .4 + 1.8 * A[:, 2]]), .010 * A[:, 1] * (u > .5))
        cam((lerp(1.4, .55, ease(u)), lerp(-4.2, -2.4, u), lerp(1.2, 1.7, u)), (lerp(-.1, .1, u), 3, lerp(1.4, 1.35, u)), 24, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_opener(S, T):
    """Easy! We open it and look! Burghi rides on a tin opener as big as a motor bike along the foot of the glacier; the wheel turns, chips of ice fly, a curl of ice stands up like the lid of a tin."""
    M.air("day")
    G = M.Glacier(red=False)
    b = M.burghi()
    OP = K.empty("op", (0, 0, 0))
    st = M.STEEL()
    WH = K.empty("wh", (0, .25, .95), OP)
    K.prim("cylinder", "op", st, WH, rot=(PI / 2, 0, 0), radius=.36, depth=.05, vertices=70, bevel=.01)
    for i in range(18):
        a = 2 * PI * i / 18
        K.prim("cone", "op", st, WH, loc=(.38 * math.cos(a), 0, .38 * math.sin(a)), rot=(0, PI / 2 - a, 0), radius1=.055, radius2=.004, depth=.11, vertices=12)
    K.prim("cylinder", "op", M.BRASS(), WH, loc=(0, -.05, 0), rot=(PI / 2, 0, 0), radius=.09, depth=.08, vertices=40, bevel=.01)
    for s in (-1, 1):
        K.tube("op", [(0, .12, .95 + s * .06), (.5, .05, .82 + s * .12), (1.7, 0, .62 + s * .24)], .055, M.REDB(), OP)
    KY = K.empty("ky", (0, -.02, .95), OP)
    K.prim("cube", "op", M.BRASS(), KY, scale=(.34, .035, .06), size=2, bevel=.03)
    n, m = 70, 8
    LD = K.mesh("ld", [(0, 0, 0)] * (n * m), [(j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i) for j in range(n - 1) for i in range(m - 1)], M.ICE(), None)
    LD.modifiers.new("t", "SOLIDIFY").thickness = .06
    CH = [(M.chunk(None, random.Random(i).uniform(.03, .10), i, M.DEEP(), .8, 1), random.Random(i + 99)) for i in range(46)]
    CP = [(o, q.random(), q.uniform(-1, 1), q.uniform(.4, 1.3), q.uniform(.6, 1.6)) for o, q in CH]
    SL = K.mesh("sl", [(0, 0, 0)] * 120, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(59)], K.pbr("slt", (.006, .03, .02), 1.), None)
    M.key(1.3, (0, 8.6, 1.3))

    def anim(t, lt, u):
        x = lerp(2.6, -2.0, ease(u))
        yw = min(G.wall(x + d, .95) for d in (-.3, 0, .3))
        s = math.sin(lt * 30) * .012
        OP.location, OP.rotation_euler = (x, yw - .42, s), (0, 0, 0)
        WH.rotation_euler.y = lt * 6
        KY.rotation_euler.y = lt * 3
        bu(T, t, lt, b, x + .95, yw - .52, -.55, z=.72 + s, look=(-.6, .1), wide=.7, brow=.9, tilt=.10 * math.sin(lt * 9), arms=(1.6, 2.5), blink=lt - 1.0)
        v = []
        for j in range(n):
            q = j / (n - 1)
            xx = x + (3.4 - x) * q
            c = 3.6 * ease(min(1, (xx - x) * 1.1))
            for i in range(m):
                h = i / (m - 1) * .62
                a = c * (h / .62) if c > 0 else 0
                y = G.wall(xx, .98) - .07 - (.62 / max(c, .05)) * (1 - math.cos(a))
                z = .98 + (.62 / max(c, .05)) * math.sin(a)
                v.append((xx, y, z))
        LD.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        LD.data.update()
        w = []
        for i in range(60):
            xx = x + (3.6 - x) * i / 59
            y = G.wall(xx, .95) - .05
            w += [(xx, y, .90), (xx, y, .99)]
        SL.data.vertices.foreach_set("co", np.array(w, np.float32).ravel())
        SL.data.update()
        for o, p, d, h, v_ in CP:
            f = (lt * 1.5 + p) % 1
            o.location = (x + .3 * d + .9 * f * v_, yw - .4 - 1.1 * f * v_, .95 + 1.9 * h * f - 2.6 * f * f)
            o.rotation_euler = (lt * 9 * d, lt * 7, p * 6)
        cam((x + lerp(1.7, -.2, ease(u)), lerp(6.5, 6.9, u), lerp(1.2, 1.9, u)), (x + .62, 9.4, 1.42), 25, roll=lerp(-.07, .07, u))
        return {}
    return anim


def s_xray(S, T):
    """We do not open the patient before we take a picture. Ziad pulls a string: a light box goes on with an X-ray of Burghi: gears, a spring, a tin of beans, a rubber duck and a sock; Burghi covers himself with both claws."""
    tk = M.tent(.45)
    b = M.burghi()
    z = M.ziad((-1.05, .20, 0), .45)
    BX = K.empty("bx", (.25, 1.0, 1.45))
    K.prim("cube", "bx", M.BRASS(), BX, scale=(.66, .05, .86), size=2, bevel=.03)
    lm = K.pbr("lbx", (.45, .85, .55), .5, emit=(.34, .95, .52), es=1.)
    es = lm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    K.prim("cube", "bx", lm, BX, loc=(0, -.052, 0), scale=(.60, .01, .80), size=2)
    dk, md = K.pbr("xd", (.006, .05, .03), .9), K.pbr("xm", (.05, .30, .16), .9)
    f = lambda k, l, s, m=dk, r=(0, 0, 0), **q: K.prim(k, "xr", m, BX, loc=(l[0], -.068 - (m is dk) * .006, l[1]), rot=r, scale=s, **q)
    f("uv_sphere", (0, .34), (.27, .004, .21), md, segments=50, ring_count=24)
    f("uv_sphere", (0, -.20), (.23, .004, .24), md, segments=50, ring_count=24)
    for i in range(4):
        f("cube", (0, .03 + .033 * i), (.055, .003, .008), size=2)
    f("cylinder", (0, .60), (1, 1, 1), dk, (PI / 2, 0, 0), radius=.06, depth=.004, vertices=6)
    for x, zz, r, n in ((-.10, .36, .075, 9), (.05, .43, .05, 7), (.12, .30, .062, 8)):
        f("cylinder", (x, zz), (1, 1, 1), dk, (PI / 2, 0, 0), radius=r * .78, depth=.004, vertices=40)
        for i in range(n):
            a = 2 * PI * i / n
            f("cube", (x + r * .9 * math.cos(a), zz + r * .9 * math.sin(a)), (.014, .003, .014), dk, (0, -a, 0), size=2)
    f("cube", (-.09, -.17), (.055, .003, .08), size=2)
    f("uv_sphere", (.09, -.25), (.06, .003, .045), segments=30, ring_count=16)
    f("uv_sphere", (.055, -.19), (.033, .003, .033), segments=30, ring_count=16)
    f("cone", (.015, -.19), (1, .2, 1), dk, (0, -PI / 2, 0), radius1=.014, radius2=.002, depth=.03, vertices=12)
    K.tube("xs", [(.10, -.072, -.06), (.10, -.072, -.12), (.15, -.072, -.14)], .018, dk, BX)
    f("torus", (0, -.52), (1, 1, 1), dk, (PI / 2, 0, 0), major_radius=.10, minor_radius=.018, major_segments=40)
    CO = K.tube("co", [(-.55, .9, 2.2), (-.55, .85, 1.55)], .006, M.CREAM())
    gl = K.light("AREA", (.25, .85, 1.45), 1, (.42, 1, .60), 1., (.2, -1, 1.1))
    gl.visible_glossy = False

    def anim(t, lt, u):
        tk(t)
        k = ease(seg(u, .15, .28))
        on = float(u > .28) * (1 if not .30 < u < .33 else .2)
        es.default_value = .02 + .95 * on
        gl.data.energy = 1 + 34 * on
        zi(T, t, z, (.42, -.30 + .52 * 0, lerp(1.30, 1.12, k), -1.4, .3), None, 1., brows=.5, yaw=.30, blink=lt - 2.0)
        g = ease(seg(u, .42, .58))
        bu(T, t, lt, b, .95, -.10, lerp(.4, -.25, g), look=(lerp(-.6, .1, g), .1), wide=.3 + .9 * g, brow=lerp(.4, -.9, g), tilt=.06 * math.sin(lt * 7) * g, arms=(lerp(.7, 1.15, g), lerp(.7, 1.15, g)), blink=lt - 1.0)
        for s in (-1, 1):
            bpy.data.objects["b_arm.%d" % s].rotation_euler.y = -s * .85 * g
        cam((lerp(-.9, .75, ease(u)), lerp(-2.9, -2.4, u), lerp(1.3, 1.5, u)), (.10, .5, 1.30), 27, roll=lerp(-.05, .05, u))
        return {}
    return anim
