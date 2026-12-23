"""FILM 20, scene 10: the sleeping customer.

Lines: 0 B Ziad! There is another customer, and she is asleep! | 1 Z this is Ewa, and her story is in Australia in the year 2007 | 2 B did she jump too? | 3 Z no, she was flying under her glider and the lift sucked her in! | 4 B to which floor? | 5 Z to ten kilometres! | 6 B and is there enough air for her there? |
7 Z no, so she lost consciousness for about an hour! (ice grows) | 8 B there is ice on her! As if she came out of my fridge! | 9 Z then she came down, opened her eyes and landed safely! | 10 B this is a heroine! Give her a blanket! | 11 Z but others did not come back. So never go near these clouds
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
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
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Wikipedia"), (5, 5, "Wikipedia"), (7, 7, "ABC News"), (9, 9, "ABC News"), (11, 11, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_glass)), dict(t0=w(1) - .3, f=live(s_ewa)), dict(t0=w(2) - .3, f=live(s_jump)), dict(t0=w(3) - .3, f=live(s_sucked)), dict(t0=w(4) - .3, f=live(s_which)), dict(t0=w(5) - .3, f=live(s_ten)), dict(t0=w(6) - .3, f=live(s_enough)),
            dict(t0=w(7) - .3, f=live(s_out)), dict(t0=w(8) - .3, f=live(s_fridge)), dict(t0=w(9) - .3, f=live(s_wakes)), dict(t0=w(10) - .3, f=live(s_blanket)), dict(t0=w(11) - .3, f=live(s_never))]


def lines(e, g, t, lt, x, y, z, sw=.10, rot=0., asleep=True, s=1.):
    """Ewa in her harness under the wing."""
    a = sw * math.sin(lt * 1.6)
    e.E.location, e.E.rotation_euler = (x, y, z), (0, a, rot)
    e.sit(.42, lt * 1.2)
    e.arm(-1, (-.30, -.16, .86 + .02 * math.sin(lt * 1.6)))
    e.arm(1, (.30, -.16, .86 - .02 * math.sin(lt * 1.6)))
    e.asleep(1. if asleep else 0.)
    e.H.rotation_euler = (.26, .16, .05) if asleep else (0, 0, 0)
    g.E.location, g.E.rotation_euler = (x + 1.0 * s * math.sin(a), y + .05, z + .95 * s), (0, a, rot * .6)


def icicles(e, n=16):
    """Ice on helmet, arms and harness; grow(k)."""
    q = random.Random(4)
    O = []
    for i in range(n):
        x = -.24 + .48 * i / (n - 1)
        zz = q.choice((.80, .86, 1.02))
        o = K.prim("cone", "icc", I.ICE(), e.E, loc=(x, -.24, zz - .07), rot=(PI, 0, 0), radius1=.022, depth=.14 + .08 * q.random(), vertices=14)
        O.append((o, q.random()))
    for i in range(9):
        a = PI + PI * i / 8
        o = K.prim("cone", "icc", I.ICE(), e.H, loc=(.172 * math.cos(a), .02 + .165 * math.sin(a), .16), rot=(PI, 0, 0), radius1=.016, depth=.09, vertices=12)
        O.append((o, q.random()))
    F = [I.stone((.13 * math.cos(i * 2.4) * math.sqrt(i / 14), .02 + .13 * math.sin(i * 2.4) * math.sqrt(i / 14), .335 - .05 * i / 14), .042, i, e.H, I.FROST(), .5, 3) for i in range(14)]
    O += [(o, q.random()) for o in F]

    def f(k):
        for o, p in O:
            o.scale = (max(1e-4, seg(k, .5 * p, .5 * p + .5)),) * 3
    return f


def hall10(seed=1, k="storm", look="cell", kk=1.15, k2="ice", r=6.4):
    A.air(look, kk)
    return I.Shaft(k, r=r, seed=seed, front=-9, n=115, span=20, k2=k2)


def s_glass(S, T):
    """The cage stops with a jolt before a showcase of frosted glass with a brass frame; Burghi wipes a round hole with his arm; in it a sleeping face with a green helmet."""
    SH = hall10(121)
    e, g = I.ewa((.15, 1.2, .1)), None
    e.sit(.42)
    e.asleep(1)
    IC = icicles(e)
    IC(.7)
    m = K.pbr("t_fg", (.72, .86, .74), .55, alpha=.62, sss=.1)
    N, M_ = 97, 12
    an = np.linspace(0, 2 * PI, N)
    cs, sn = np.cos(an), np.sin(an)
    ed_ = 1 / np.maximum(np.maximum(cs / .76, -cs / .76), np.maximum(sn / .62, -sn / .88))        # from the hole to the frame
    GL = M.sheet("fg", N, M_, lambda a, c: (0, 0, 0), m, None)
    GL.visible_shadow = False
    for x in (-.78, .92):
        K.prim("cube", "fr", I.GOLD(), None, loc=(x + .08, .62, 1.25), scale=(.05, .05, .85), size=2, bevel=.015)
    for zz in (.45, 2.12):
        K.prim("cube", "fr", I.GOLD(), None, loc=(.15, .62, zz), scale=(.90, .05, .06), size=2, bevel=.015)
    b = I.burghi()
    I.puff((-.3, .6, -.60), (1.7, 1.1, .60), "storm", None, 1)
    I.key(1.2, (0, .7, 1.3))
    K.light("AREA", (.4, .75, 2.6), 40, (.70, 1, .80), .8, (.15, 1.2, 1.4)).visible_glossy = False

    def anim(t, lt, u):
        SH.set(.6 * math.exp(-lt * 3))
        s = math.sin(lt * 8)
        k = ease(seg(u, .16, .55))
        r = .30 * k + 1e-4
        w_ = r * (1 + .06 * np.sin(an * 5) + .04 * np.sin(an * 11))
        Q_ = np.array([w_ + (ed_ - w_) * j / (M_ - 1) for j in range(M_)])
        A.put(GL, np.column_stack([(Q_ * cs + .15).ravel(), np.full(N * M_, .60), (Q_ * sn + 1.46).ravel()]))
        e.H.rotation_euler = (.12, .16, .05)
        w = 1 - seg(u, .52, .60)
        bu(T, t, lt, b, lerp(-1.3, -.62, ease(seg(u, 0, .14))), .28, .85 - .75 * seg(u, .60, .70), z=.03, look=(.5, .3), wide=.7 + .5 * (1 - w), brow=-.4, nod=-.05, tilt=.05 * s, arms=(.8 + 1.2 * (1 - w), 2.3 + .20 * s * w), blink=lt - 2.)
        cam((lerp(-.6, .45, ease(u)), lerp(-2.1, -1.45, ease(u)), lerp(1.45, 1.38, u)), (lerp(-.35, -.02, u), .6, lerp(1.22, 1.30, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_ewa(S, T):
    """This is Ewa; her story is in Australia in 2007. Ziad with a picture frame: in it her glider over a red plain with round bushes and a kangaroo that looks up."""
    A.air("wash", 1.1)
    gm = mat("t_rd", (.50, .16, .035), .95, bump=.6, bscale=5, col2=(.62, .27, .06), cscale=.8)
    h = A.ground((90, 70), 28, .22, 5, gm, 170)
    q = random.Random(5)
    for i in range(60):
        x, y = q.uniform(-16, 16), q.uniform(5, 34)
        I.puff((x, y, h(x, y) + .1), q.uniform(.25, .6), "storm", None, i)
    lf = mat("t_bu", (.10, .20, .045), .95, bump=1., bscale=14)
    for o in bpy.data.objects:
        if o.name.startswith("puf"):
            o.material_slots[0].link = "OBJECT"
            o.material_slots[0].material = lf
    z = I.ziad((-.62, 1.0, h(-.62, 1.0)), .25)
    g, e = I.Glider((0, 0, 0), None, .62), I.ewa((0, 0, 0), 0, .62)
    # the kangaroo
    KG = K.empty("kg", (1.35, 3.2, h(1.35, 3.2)))
    KG.rotation_euler.z = .5
    f = mat("t_kg", (.42, .21, .085), .95, bump=.6, bscale=40)
    K.tube("kg", [(0, .12, .42), (0, .02, .66), (0, -.08, .92), (0, -.12, 1.10)], .17, f, KG, [1.25, 1.15, .72, .5])
    K.prim("uv_sphere", "kg", f, KG, loc=(0, -.20, 1.20), rot=(.35, 0, 0), scale=(.085, .155, .085), segments=34, ring_count=20)
    K.tube("kg", [(0, .16, .36), (0, .50, .14), (0, .95, .05)], .10, f, KG, [1.2, .8, .3])
    for s in (-1, 1):
        K.prim("uv_sphere", "kg", f, KG, loc=(s * .055, -.12, 1.36), rot=(.1, s * .18, 0), scale=(.032, .022, .105), segments=22, ring_count=14)
        K.tube("kg", [(s * .15, .10, .42), (s * .17, -.12, .30), (s * .15, .14, .10), (s * .15, -.24, .04)], .065, f, KG, [1.5, 1.2, .7, .7])
        K.tube("kg", [(s * .10, -.08, .92), (s * .10, -.22, .78), (s * .06, -.32, .82)], .028, f, KG)
        K.prim("uv_sphere", "kg", A.BLACK(), KG, loc=(s * .066, -.255, 1.235), radius=.017, segments=16, ring_count=10)
    K.prim("uv_sphere", "kg", A.BLACK(), KG, loc=(0, -.345, 1.175), radius=.024, segments=16, ring_count=10)
    I.key(1.3, (0, .9, 1.3))

    def anim(t, lt, u):
        x, zz = lerp(3.4, .25, ease(u)), 2.35 + .12 * math.sin(lt * 1.4)
        a = .12 * math.sin(lt * 1.6)
        lines(e, g, t, lt, x, 4.2, zz, .10, -.7, False, .62)
        e.look(-.4, .1, 1, .2)
        KG.rotation_euler.x = -.10 * seg(u, .4, .6)
        KG.location.z = h(1.35, 3.2) + .35 * abs(math.sin(lt * 4)) * (u < .3)
        s = math.sin(lt * 2.4)
        k = ease(seg(u, .06, .28))
        zi(T, t, z, (.44, -.14, lerp(1.05, 1.66, k) + .03 * s, -1.4, .15), (-.36, -.24, 1.12 - .02 * s, -1.1, .3), ease(seg(u, .02, .14)), yaw=.45 - .45 * seg(u, .45, .6), pitch=-.12 * k, brows=.6, blink=lt - 1.7)
        cam((lerp(.8, -.35, ease(u)), lerp(-1.9, -2.3, u), lerp(1.25, 1.10, u)), (.10, 1.4, lerp(1.35, 1.58, u)), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_jump(S, T):
    """Did she jump too? Burghi on the edge of the cage bounces on tiptoe with a tea towel tied to his neck like a parachute, looks down, thinks better of it."""
    SH = hall10(123, k2="dark")
    L_ = I.Lift(lamp=70)
    b = I.burghi()
    TW = M.sheet("tw", 14, 14, lambda a, c: (0, 0, 0), I.SAFF(), None)
    X, Y = np.meshgrid(np.linspace(-1, 1, 14), np.linspace(0, 1, 14))
    I.key(1.15, (0, -.5, 1.2))

    def anim(t, lt, u):
        SH.set(lt * 2)
        bn = abs(math.sin(lt * 5.5)) * (1 - seg(u, .55, .65))
        k = ease(seg(u, .58, .72))
        y = lerp(-.90, -.45, k)
        s = math.sin(lt * 5)
        bu(T, t, lt, b, -.05, y, .15, z=.02 + .22 * bn, look=(.1, lerp(.2, -.9, seg(u, .38, .5)) + .9 * k), wide=.6 + .7 * seg(u, .4, .5), brow=lerp(.8, -1, seg(u, .4, .5)), nod=.18 * seg(u, .38, .5) * (1 - k), tilt=.08 * s, arms=(1.6 + .7 * bn, 1.6 + .7 * bn), blink=lt - 1.1)
        zz = .02 + .22 * bn + 1.0
        A.put(TW, np.column_stack([(-.05 + X * (.10 + .32 * Y)).ravel(), (y + .16 + .34 * Y).ravel(), (zz + (.55 * bn - .10) * Y - .05 * X ** 2 * Y + .03 * np.sin(Y * 6 - lt * 9) * Y).ravel()]))
        cam((lerp(1.0, -.4, ease(u)), lerp(-3.0, -2.6, u), lerp(.95, 1.25, u)), (0, -.5, lerp(1.05, 1.10, u)), 23, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_sucked(S, T):
    """No: she was flying under her glider, and the lift sucked her in! A meadow in the sun, a merry little glider; over it the black foot of the tower opens like a vacuum cleaner; she goes up backwards, legs first; Ziad holds on to his own collar."""
    A.air("wash", 1.)
    I.clouds(-7, 1., 7, 40, m="lemon")
    q = random.Random(4)
    FT = []
    for i in range(64):
        a, d = i * 2.4, math.sqrt((i + .5) / 64)
        rr = 1.25 + 3.6 * d
        FT.append((I.puff((0, 0, 0), .75 + .55 * d, "dark" if d < .75 else "storm", None, i), a, rr, 4.3 + .9 * d - .9 * math.exp(-((d - .1) / .2) ** 2)))
    g, e = I.Glider((0, 0, 0), None, .66), I.ewa((0, 0, 0), 0, .66)
    z = I.ziad((-.85, .85, 0), .32)
    I.puff((-.85, .9, -.60), (.95, .85, .62), "lemon", None, 1)
    WM = I.warm(1200, ((-.9, 2.6), (2.0, 5.2), (-2.5, 5.0)), 5, r=(.010, .024))
    I.key(1.3, (-.2, .8, 1.4))

    def anim(t, lt, u):
        for i, (o, a, rr, zz) in enumerate(FT):
            b_ = a + lt * .5
            o.location = (.9 + rr * math.cos(b_), 3.8 + .7 * rr * math.sin(b_), zz)
        WM(lt, 4., .1)
        k = seg(u, .34, .95)
        x, zz = lerp(3.0, .95, ease(seg(u, 0, .4))), .95 + 3.6 * k ** 2 + .06 * math.sin(lt * 3)
        lines(e, g, t, lt, x, 3.4, zz, .12 + .25 * k, -.35, False, .66)
        e.look(0, .6 if u > .35 else .1, 1, .2 + .7 * (u > .4))
        e.E.rotation_euler.x = -.5 * k
        if u > .4:
            for s_ in (-1, 1):
                e.arm(s_, (s_ * .42, -.20, 1.45 + .10 * math.sin(lt * 14 + s_)))
        s = math.sin(lt * 2.4)
        zi(T, t, z, (.44, -.16, lerp(1.10, 1.75, k) + .03 * s, -1.4, .2), (lerp(-.36, -.12, k), -.24, lerp(1.10, 1.36, k), -.6, .8), ease(seg(u, .02, .14)), .5 * k, yaw=.45 - .2 * k, pitch=-.30 * k, brows=.6 + .3 * k, blink=lt - 1.2)
        cam((lerp(-1.1, .30, ease(u)), lerp(-2.4, -3.0, u), lerp(1.45, .85, u)), (.15, 1.5, lerp(1.35, 2.15, ease(u))), 21, roll=lerp(-.05, .08, u))
        return {}
    return anim


def s_which(S, T):
    """To which floor? Burghi and the giant half dial: he hangs on the needle with both claws and is carried round by it like on a fairground ride."""
    SH = hall10(125, k2="dark")
    F = K.empty("dia", (0, .9, .25))
    K.mesh("df", [(0, 0, 0)] + [(1.55 * math.cos(a), 0, 1.55 * math.sin(a)) for a in np.linspace(0, PI, 61)], [(0, i + 2, i + 1) for i in range(60)], A.CREAM(), F, smooth=False)
    K.tube("df", [(1.55 * math.cos(a), -.01, 1.55 * math.sin(a)) for a in np.linspace(0, PI, 31)], .07, I.GOLD(), F)
    K.tube("df", [(-1.6, -.01, 0), (0, -.01, 0), (1.6, -.01, 0)], .07, I.GOLD(), F)
    for i in range(16):
        a = PI * (.05 + .90 * i / 15)
        K.tube("df", [(1.22 * math.cos(a), -.03, 1.22 * math.sin(a)), (1.42 * math.cos(a), -.03, 1.42 * math.sin(a))], .026, I.RED() if i < 5 else A.INK(), F)
    N = K.empty("ne", (0, -.10, 0), F)
    K.tube("df", [(0, 0, -.08), (0, 0, .6), (0, 0, 1.18)], .045, I.RED(), N, [1.2, 1, .3])
    K.prim("uv_sphere", "df", I.GOLD(), F, loc=(0, -.10, 0), radius=.12, segments=36, ring_count=22)
    b = I.burghi()
    b.scale = (.62,) * 3
    I.key(1.25, (0, .4, 1.2))

    def anim(t, lt, u):
        SH.set(lt * 5)
        a = lerp(-1.25, .95, ease(seg(u, .05, .95))) + .06 * math.sin(lt * 11)
        N.rotation_euler.y = a
        r = .95
        px, pz = r * math.sin(a), .25 + r * math.cos(a)
        sw = .35 * math.sin(lt * 5)
        b.location = (px - .02, .55, pz - .92)
        b.rotation_euler = (0, sw * .6, .10)
        C.act(t, T.amp(t, "B"), look=(.6, .5), wide=1., brow=-.5, tilt=.12 * math.sin(lt * 6), arms=(2.85, 2.85), blink=lt - .8)
        cam((lerp(-.8, .6, ease(u)), lerp(-2.6, -2.3, u), lerp(.85, 1.15, u)), (lerp(-.25, .25, u), .6, 1.0), 23, roll=lerp(-.08, .08, u))
        return {}
    return anim


def s_ten(S, T):
    """To ten kilometres! She breaks through the top of the mist into the thin dark blue-green light; under her the curved earth, the cloud top; so high that one star shines by day."""
    A.air("stars", 1.3)
    I.clouds(-4.2, 1., 9, 46, m="lemon")
    I.bank([(3.8 * math.cos(i * .72), 4.0 + 3.0 * math.sin(i * .72), -1.9 + .3 * (i % 3), 1.5) for i in range(9)], "storm", 3)
    D1 = W.Dots(70, (1, .90, .66), 2.4, "sta")
    q = np.random.default_rng(7).random((70, 3))
    D1.set(np.column_stack([-42 + 84 * q[:, 0], 80 + 0 * q[:, 0], 14 + 36 * q[:, 1]]), .05 + .09 * q[:, 2])
    g, e = I.Glider((0, 0, 0), None, .8), I.ewa((0, 0, 0), 0, .8)
    IC = icicles(e)
    SN = I.snowdots(300, ((-3, 3), (.5, 5), (-2, 4)), 4)
    K.light("AREA", (-3.4, .2, 2.6), 330, (1, .68, .32), 1.6, (0, 2.6, 1.4)).visible_glossy = False
    I.key(.9, (0, 2, 1.4))

    def anim(t, lt, u):
        k = ease(seg(u, 0, .55))
        zz = lerp(-2.6, .35, k) + .06 * math.sin(lt * 1.8)
        SN(lt, 2.0 * (1 - k) + .15, .4)
        lines(e, g, t, lt, 0, 2.6, zz, .12, .25, u > .45, .8)
        e.look(0, .4, lerp(1, .3, seg(u, .3, .45)), .4)
        IC(.6 * seg(u, .4, 1))
        g.ice(.7 * seg(u, .3, 1))
        cam((lerp(1.8, -.9, ease(u)), lerp(-2.6, -3.2, u), lerp(2.6, 1.0, u)), (0, 2.6, lerp(.6, 1.85, k)), 22, roll=lerp(.12, -.10, u))
        return {}
    return anim


def s_enough(S, T):
    """Is there enough air for her there? Burghi with a glass jar with a brass lid labelled with a cloud, opens it for a sniff: three lonely amber beads fall out; he counts them, pale."""
    SH = hall10(127, k2="dark", look="volt", kk=1.4)
    b = I.burghi()
    V.lathe("gf", [(0, -.03), (1.25, -.03), (1.3, 0), (1.25, .01), (0, .01)], I.CARP(), None, n=90).location = (0, .5, 0)
    JR = K.empty("jr", (0, 0, 0))
    o = V.lathe("jr", [(.02, 0), (.15, 0), (.165, .03), (.165, .28), (.12, .34), (.12, .38)], K.pbr("t_jr", (.60, .85, .68), .03, coat=1., alpha=.22), JR, n=60)
    o.visible_shadow = False
    LD = K.prim("cylinder", "jr", I.GOLD(), None, radius=.135, depth=.05, vertices=50, bevel=.01)
    AB = [K.prim("uv_sphere", "ab", K.pbr("t_ab", (1, .20, .006), .4, emit=(1, .17, .004), es=.8), None, radius=.030, segments=24, ring_count=14) for _ in range(3)]
    I.key(1.2, (0, .4, 1.1))

    def anim(t, lt, u):
        SH.set(lt * 1.5)
        s = math.sin(lt * 4)
        op = ease(seg(u, .26, .38))
        bu(T, t, lt, b, 0, .50, .08 * s, z=.03, look=(.25 * s, lerp(-.1, -.6, op)), wide=.7 + .5 * op, brow=lerp(.4, -1, op), nod=.12, tilt=.06 * s, arms=(1.55, lerp(1.6, 2.2, op)), blink=lt - 1.2)
        bpy.context.view_layer.update()
        h1, h2 = bpy.data.objects["b_hand.-1"].matrix_world.translation, bpy.data.objects["b_hand.1"].matrix_world.translation
        c = Vector((-.02, h1.y - .10, h1.z - .12))
        JR.location = c
        LD.location = (c + Vector((0, 0, .40))).lerp(h2 + Vector((0, -.05, .05)), op)
        LD.rotation_euler = (.6 * op, .3 * op, 0)
        for i, a in enumerate(AB):
            g_ = seg(u, .42 + .10 * i, .60 + .10 * i)
            p0 = c + Vector((.05 * math.cos(i * 2.1 + lt), .05 * math.sin(i * 2.1 + lt), .12 + .05 * i + .015 * math.sin(lt * 5 + i)))
            p1 = c + Vector((-.16 + .16 * i, -.08, .42 + .30 * math.sin(PI * min(1, g_ * 1.0)) + .06 * math.sin(lt * 3 + i)))
            a.location = p0.lerp(p1, ease(g_))
        cam((lerp(.8, -.25, ease(u)), lerp(-1.75, -1.35, u), lerp(1.45, 1.25, u)), (0, .4, lerp(1.0, 1.08, u)), 24, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_out(S, T):
    """No: so she lost consciousness for about an hour! Close on her: the lids sink, the head falls to the side, the hands let go; ice needles creep from the straps over helmet and lashes; behind her clouds run through a whole hour in seconds."""
    SH = hall10(128, "ice", "volt", 1.35, "dark")
    g, e = I.Glider((0, 0, 0), None, 1.), I.ewa((0, 0, 0), 0, 1.)
    IC = icicles(e, 20)
    SN = I.snowdots(420, ((-2.4, 2.4), (-1.2, 3), (-.5, 3.2)), 4, (.004, .011))
    z = I.ziad((-1.12, .10, 0), .50)
    I.puff((-1.1, .15, -.58), (.85, .8, .56), "ice", None, 2)
    I.key(1.1, (0, .3, 1.4), (1, .78, .46), (.42, 1, .74))

    def anim(t, lt, u):
        SH.set(lt * lerp(1, 9, u))
        SN(lt, 1.6, 1.2)
        k = ease(seg(u, .10, .32))
        lines(e, g, t, lt, .35, .55, .10 + .04 * math.sin(lt * 1.4), .06, -.15, k > .75, 1.)
        e.look(0, -.3 * k, max(.08, 1 - k), .15)
        e.H.rotation_euler = (.30 * k, .30 * k, .05)
        IC(seg(u, .30, .95))
        g.ice(.8 * u)
        s = math.sin(lt * 2.0)
        zi(T, t, z, (.42, -.22, 1.20 + .02 * s, -1.4, .2), (-.34, -.22, 1.02, -.9, .4), ease(seg(u, .02, .18)), yaw=.40 - .35 * seg(u, .5, .65), pitch=.05, brows=.2, blink=lt - 1.9, lids=.1)
        cam((lerp(-.9, .30, ease(u)), lerp(-2.4, -1.65, ease(u)), lerp(1.55, 1.42, u)), (lerp(-.25, -.05, u), .4, lerp(1.35, 1.40, u)), 23, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_fridge(S, T):
    """There is ice on her! As if she came out of my fridge! Burghi opens a round brass fridge: in it, between a milk bottle and an egg, sits a frozen chicken in a green helmet with the same icicles."""
    SH = hall10(129, k2="dark")
    V.lathe("gf", [(0, -.03), (1.45, -.03), (1.5, 0), (1.45, .01), (0, .01)], I.CARP(), None, n=90).location = (0, .6, 0)
    b = I.burghi()
    FG = K.empty("fg", (.50, .80, 0))
    FG.rotation_euler.z = -.25
    cr = mat("t_fc", (.70, .56, .28), .3, coat=.8)
    for x in (-.42, .42):
        K.prim("cube", "fg", cr, FG, loc=(x, 0, .82), scale=(.04, .32, .78), size=2, bevel=.03)
    for zz in (.06, 1.58):
        K.prim("cube", "fg", cr, FG, loc=(0, 0, zz), scale=(.46, .32, .05), size=2, bevel=.035)
    K.prim("cube", "fg", mat("t_fi2", (.55, .72, .56), .4, coat=.5), FG, loc=(0, .30, .82), scale=(.42, .02, .76), size=2)
    for zz in (.55, 1.05):
        K.prim("cube", "fg", A.STEEL(), FG, loc=(0, 0, zz), scale=(.40, .28, .010), size=2)
    DR = K.empty("dr", (.44, -.32, .82), FG)
    K.prim("cube", "fg", cr, DR, loc=(-.44, -.03, 0), scale=(.46, .035, .80), size=2, bevel=.035)
    K.prim("cube", "fg", I.GOLD(), DR, loc=(-.80, -.09, .1), scale=(.02, .02, .16), size=2, bevel=.012)
    CK = K.empty("ck", (.02, -.06, 1.08), FG)
    K.prim("uv_sphere", "ck", I.FROST(), CK, loc=(0, 0, .15), scale=(.15, .13, .16), segments=40, ring_count=24)
    for s in (-1, 1):
        K.prim("uv_sphere", "ck", I.FROST(), CK, loc=(s * .15, -.02, .14), rot=(0, s * .5, 0), scale=(.04, .07, .10), segments=24, ring_count=14)
        K.prim("uv_sphere", "ck", I.SAFF(), CK, loc=(s * .06, -.12, .02), scale=(.035, .06, .025), segments=20, ring_count=12)
    K.prim("uv_sphere", "ck", K.pbr("t_eh", (.10, .34, .20), .3, coat=.8), CK, loc=(0, .01, .30), scale=(.115, .11, .10), segments=34, ring_count=20)
    K.prim("cone", "ck", I.SAFF(), CK, loc=(0, -.15, .23), rot=(PI / 2 + .1, 0, 0), radius1=.030, depth=.07, vertices=20)
    EY = Q.eyes(CK, .030, .042, -.105, .265)
    for i in range(9):
        K.prim("cone", "ck", I.ICE(), CK, loc=(-.14 + .035 * i, -.12, .07), rot=(PI, 0, 0), radius1=.012, depth=.08 + .03 * (i % 2), vertices=12)
    V.lathe("mb", [(0, 0), (.055, 0), (.058, .16), (.030, .23), (.030, .27), (0, .275)], A.CREAM(), FG, n=40).location = (-.27, -.05, 1.06)
    K.prim("uv_sphere", "eg", A.CREAM(), FG, loc=(.28, -.08, 1.115), scale=(.045, .045, .058), segments=26, ring_count=16)
    l = K.light("POINT", (0, -.15, 1.48), 0, (.75, 1, .85), .1, None, FG)
    SN = I.snowdots(200, ((.1, 1.1), (.1, .9), (.0, 1.6)), 4)
    I.key(1.15, (0, .5, 1.1))

    def anim(t, lt, u):
        SH.set(lt * 1.5)
        k = ease(seg(u, .12, .34))
        DR.rotation_euler.z = 1.9 * k
        l.data.energy = 22 * k
        SN(lt, -.6, .3, k)
        sh = .006 * math.sin(lt * 41)
        CK.location.x = .02 + sh * (k > .5)
        s = math.sin(lt * 5)
        bu(T, t, lt, b, lerp(-.30, -.52, k), .45, .55 - .3 * seg(u, .5, .6), z=.03, look=(.7, .0), wide=.6 + .6 * k, brow=lerp(.4, -.6, k), nod=.02, tilt=.08 * s, arms=(.9 + .8 * seg(u, .5, .6), lerp(1.7, 1.3, k)), blink=lt - 1.6)
        for e_, p in EY:
            e_.scale.z = .1 if .6 < u < .64 else 1
            p.location.x = -.012 * (u > .5)
        cam((lerp(-.9, .25, ease(u)), lerp(-2.0, -1.55, u), lerp(1.45, 1.32, u)), (.05, .6, lerp(1.02, 1.12, u)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_wakes(S, T):
    """Then she came down, opened her eyes, landed safely! The ice falls off like glass; her eyes fly open; green grass comes nearer; she runs out three steps, the wing sinks behind her like a tired bird; a sheep chews."""
    A.air("wash", 1.15)
    gm = mat("t_gn", (.085, .24, .030), .95, bump=.8, bscale=9, col2=(.16, .32, .045), cscale=1.)
    h = A.ground((90, 70), 28, .16, 9, gm, 170)
    q = random.Random(5)
    A.Wood([(q.uniform(-13, 13), q.uniform(12, 30)) for _ in range(26)], 3, z=h)
    I.bank([(-7, 26, 5.4, 1.6), (-5.4, 26, 5.7, 1.9), (-3.8, 26, 5.4, 1.5), (5, 28, 6.6, 1.4), (6.4, 28, 6.8, 1.7)], "lemon", 3)
    g, e = I.Glider((0, 0, 0), None, .85), I.ewa((0, 0, 0), 0, .95)
    IC = icicles(e)
    n = 120
    qq = np.random.default_rng(3)
    v = qq.normal(size=(n, 3)) * (.5, .4, .4)
    p0 = np.column_stack([qq.uniform(-.25, .25, n), qq.uniform(-.3, .1, n), qq.uniform(.6, 1.75, n)])
    IS = W.Dots(n, (.62, .88, .76), .3, "ish")
    # the sheep
    SP = K.empty("shp", (1.45, 1.6, h(1.45, 1.6)))
    SP.rotation_euler.z = -.9
    I.puff((0, .1, .48), (.36, .46, .32), "lemon", SP, 1)
    I.puff((0, -.34, .74), (.15, .15, .13), "lemon", SP, 2)
    bk = mat("t_shb", (.060, .042, .026), .8)
    HD = K.prim("uv_sphere", "sh", bk, SP, loc=(0, -.48, .66), rot=(.5, 0, 0), scale=(.095, .155, .10), segments=30, ring_count=18)
    for s in (-1, 1):
        K.prim("uv_sphere", "sh", A.CREAM(), SP, loc=(s * .055, -.545, .735), radius=.030, segments=20, ring_count=12)
        K.prim("uv_sphere", "sh", A.BLACK(), SP, loc=(s * .055, -.572, .738), radius=.013, segments=14, ring_count=8)
        K.prim("uv_sphere", "sh", bk, SP, loc=(s * .14, -.40, .70), rot=(0, s * .5, 0), scale=(.075, .03, .03), segments=20, ring_count=12)
        for y in (-.14, .34):
            K.prim("cylinder", "sh", bk, SP, loc=(s * .16, y, .14), radius=.035, depth=.30, vertices=20)
    I.key(1.3, (0, .8, 1.3))

    def anim(t, lt, u):
        dn = seg(u, .0, .55)
        zz = lerp(3.4, h(0, 1.2) - .02, dn ** .9)
        y = lerp(4.2, 1.2, ease(seg(u, .0, .75)))
        a = .10 * math.sin(lt * 1.6) * (1 - dn)
        land = seg(u, .55, .75)
        e.E.location, e.E.rotation_euler = (0, y, zz), (0, a, 0)
        ey = seg(u, .16, .20)
        if land > 0:
            e.z0 = zz
            e.walk(lt * 9, 1 - seg(u, .72, .78))
        else:
            e.sit(.42 - .0, lt * 3)
        up = ease(seg(u, .74, .84))
        for s_ in (-1, 1):
            e.arm(s_, (s_ * lerp(.26, .40, up), -.10, lerp(1.70, 1.85, up) if u > .2 else .9))
        e.asleep(1 - ey)
        e.look(0, -.3, 1, .4 + .5 * up)
        e.H.rotation_euler = (.25 * (1 - ey), .16 * (1 - ey), 0)
        IC(.8 * (u < .18))
        gi = seg(u, .18, .45)
        IS.set(p0 + v * (gi * 2.2) + np.array([0, y, zz]) - np.array([0, 0, 2.6 * gi * gi]), .022 * (0 < gi < 1) * (1 - .5 * gi) + 1e-5)
        fl = ease(seg(u, .60, .95))
        g.E.location = (a, y + .05 + 1.7 * fl, zz + .90 - 2.4 * fl)
        g.E.rotation_euler = (.9 * fl, a, 0)
        g.ice(.7 * (1 - seg(u, .1, .3)))
        HD.rotation_euler.y = .12 * math.sin(lt * 8)
        cam((lerp(1.6, -.4, ease(u)), lerp(-2.2, -2.6, u), lerp(1.7, 1.0, u)), (lerp(0, .30, u), 1.6, lerp(3.2, 1.05, ease(seg(u, 0, .62)))), 23, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_blanket(S, T):
    """This is a heroine! Give her a blanket! Burghi runs in with a mountain of blankets, throws one after the other on her; at last only her helmet and one thumb look out; he puts a medal on the heap."""
    A.air("wash", 1.2)
    gm = mat("t_gn", (.085, .24, .030), .95, bump=.8, bscale=9, col2=(.16, .32, .045), cscale=1.)
    h = A.ground((90, 70), 28, .14, 11, gm, 170)
    I.bank([(-6, 24, 5., 1.6), (-4.4, 24, 5.3, 1.9), (5, 26, 6.2, 1.6)], "lemon", 3)
    e = I.ewa((.42, .95, h(.42, .95)), -.15, .95)
    e.asleep(0)
    b = I.burghi()
    MB = [I.RED(), I.SAFF(), mat("t_b3", (.05, .22, .13), .9, bump=.6, bscale=40), I.SILK()]
    BL = []
    N = 26
    X, Y = np.meshgrid(np.linspace(0, 1, N), np.linspace(0, 1, 12))
    for i in range(4):
        BL.append(M.sheet("bk", N, 12, lambda a, c: (0, 0, 0), MB[i], None))
    MD = K.empty("md", (.42, .50, 1.05))
    K.prim("cylinder", "md", I.GOLD(), MD, rot=(PI / 2, 0, 0), radius=.085, depth=.02, vertices=10, bevel=.006)
    K.prim("cube", "md", I.RED(), MD, loc=(0, .004, .11), scale=(.034, .005, .07), size=2)
    I.key(1.3, (0, .8, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 6)
        n = seg(u, .10, .78) * 4
        i0 = min(3, int(n))
        f = n - int(n)
        e.look(-.5, .1, .1 if .4 < u < .43 else 1, .3)
        e.walk(0, 0)
        for i, o in enumerate(BL):
            k = ease(min(1, max(0, n - i) / .6))
            r = .36 + .05 * i + .10 * Y
            th = X * 2 * PI
            fold = .025 * np.sin(th * (6 + i)) * Y
            c = Vector((-.55, .55, 1.7)).lerp(Vector((.42, .95, h(.42, .95))), k)
            zc = (1.30 + .015 * i) - (.62 + .13 * i) * Y
            flat = 1 - k
            P = np.column_stack([(c.x + (r + fold) * np.cos(th) * (1 + .4 * flat)).ravel(), (c.y + (r + fold) * np.sin(th) * (1 - .6 * flat)).ravel(), (c.z + zc * (1 - .5 * flat)).ravel()])
            A.put(o, P if n > i else P * 0 + (0, 0, -9))
        e.arm(1, (.46, -.30, 1.25))
        hp = math.sin(PI * f)
        bu(T, t, lt, b, lerp(-1.4, -.52, ease(seg(u, 0, .12))), .55, .55, z=.03 + .04 * abs(s), look=(.7, .1), wide=.7, brow=.9, tilt=.08 * s, arms=(lerp(1.0, 2.4, hp), lerp(1.2, 2.3, hp)), blink=lt - 1.3)
        q = ease(seg(u, .84, .92))
        MD.location = (.36, .42 - .02, lerp(1.6, 1.02, q))
        MD.scale = (seg(u, .82, .86) + 1e-4,) * 3
        cam((lerp(-1.1, .55, ease(u)), lerp(-2.3, -1.85, u), lerp(1.35, 1.25, u)), (.05, .75, lerp(1.02, 1.08, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_never(S, T):
    """But others did not come back. So never go near these clouds. Quiet: evening; far off the tower with silent light in it; before it on a cloud an empty helmet and a small candle lamp; Ziad looks at it, then at us, holds up a flat hand."""
    A.air("edge", 1.0)
    I.clouds(-7.5, 1., 7, 46)
    TW = I.tower((4.2, 30, -12), 1.0, "storm", seed=5)
    l = K.light("POINT", (4.2, 25.5, -2.), 0, (.55, .95, 1), 1.5)
    z = I.ziad((-.42, .95, 0), .18)
    I.bank([(-.4, 1.0, -.62, .92), (.5, 1.1, -.66, .85), (1.2, 1.3, -.60, .8), (-1.3, 1.2, -.62, .8)], "lemon", 5)
    HN = K.empty("hn", (.66, .92, .31))
    HN.rotation_euler = (-.12, .10, .35)
    I.helm(HN)
    K.tube("hn", [(-.17, 0, .06), (-.10, -.16, -.02), (.12, -.20, .0), (.17, 0, .06)], .012, A.LEATH(), HN)
    LA = K.empty("la", (.42, .72, .16))
    V.lathe("la", [(.07, 0), (.075, .02), (.05, .03)], I.GOLD(), LA, n=40)
    K.prim("cylinder", "la", K.pbr("t_lg", (.9, .7, .35), .05, coat=1., alpha=.25), LA, loc=(0, 0, .12), radius=.050, depth=.18, vertices=40)
    V.lathe("la", [(.055, .21), (.03, .25), (.01, .27)], I.GOLD(), LA, n=40)
    K.prim("uv_sphere", "la", K.pbr("t_fl", (1, .30, .02), .5, emit=(1, .30, .02), es=1.6), LA, loc=(0, 0, .11), scale=(.014, .014, .034), segments=16, ring_count=12)
    fl = K.light("POINT", (.42, .66, .32), 5, (1, .55, .16), .05)
    I.key(1.1, (0, .9, 1.4))

    def anim(t, lt, u):
        l.data.energy = 16000 * V.zap(lt % 2.3, [.4, .7])
        fl.data.energy = 5 + .8 * math.sin(lt * 13)
        k = ease(seg(u, .46, .60))
        s = math.sin(lt * 1.8)
        zi(T, t, z, (lerp(.34, .20, k), lerp(-.22, -.44, k), lerp(.98, 1.34, k) + .015 * s, lerp(-.8, .2, k), lerp(.4, 1.0, k)), (-.32, -.16, .96, -.5, .5), ease(seg(u, .04, .2)), yaw=lerp(.45, .0, ease(seg(u, .34, .46))), pitch=lerp(.18, .0, seg(u, .34, .46)), brows=.12, lids=.08, blink=lt - 1.6)
        cam((lerp(.55, -.10, ease(u)), lerp(-2.3, -1.55, ease(u)), lerp(1.55, 1.42, u)), (.08, 1.0, lerp(1.22, 1.38, u)), 24, roll=lerp(.03, -.03, u))
        return {}
    return anim
