"""FILM 22, scene 3: the stone breaks.

Lines: (chains; an engine groans) 0 Z they cut the rock round it, so it weighed seven tonnes | 1 B lift it gently... gently... | 2 Z do not breathe (crack... crack... crash) | 3 B it was not me! | 4 Z the dragon broke! It was brittle inside, like cake | 5 B and what do we do now? I have got sticky tape! |
6 Z they have a better idea: they wrapped it in plaster, like a broken arm | 7 B a dragon in plaster! And where is the hospital? | 8 Z in a museum, more than six hundred kilometres away | 9 B off we go! And mind the bumps!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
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
SOURCES = [(0, 0, "National Geographic"), (4, 4, "National Geographic"), (6, 6, "National Geographic"), (8, 8, "National Geographic")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_lift)), dict(t0=w(0) - .3, f=live(s_seven)), dict(t0=w(1) - .3, f=live(s_gently)), dict(t0=w(2) - .3, f=live(s_breathe)), dict(t0=e(2) + .1, f=live(s_crash)), dict(t0=w(3) - .3, f=live(s_notme)), dict(t0=w(4) - .3, f=live(s_cake)),
            dict(t0=w(5) - .3, f=live(s_tape)), dict(t0=w(6) - .3, f=live(s_plaster)), dict(t0=w(7) - .3, f=live(s_ward)), dict(t0=w(8) - .3, f=live(s_road)), dict(t0=w(9) - .3, f=live(s_bump))]


def yard(k=1.):
    """The pit by day in thin snow; far steps of rock, a crane."""
    A.air("snowd", .85 * k)
    n, m = 150, 60
    v = []
    for i in range(n):
        x = -30 + 60 * i / (n - 1)
        for j in range(m):
            z = 9 * j / (m - 1)
            s = math.floor(z / 2.2)
            y = 13 + 2.6 * s + 2 * seg(z / 2.2 % 1, .82, 1) + .7 * K.fbm(x * .3, z * .5, 3, 5)
            v.append((x, y, z - .1))
    K.mesh("yw", v, [(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(n - 1) for j in range(m - 1)], mat("yw", (.13, .10, .065), .95, bump=1., bscale=4, col2=(.34, .33, .25), cscale=1.7), None)
    A.ground((80, 60), 12, .14, 4, mat("yg", (.66, .66, .54), .9, bump=.6, bscale=5, col2=(.24, .20, .13), cscale=.55))


def crane(x=1.6, y=5.5, H=9.):
    """A lattice crane; its jib ends over (0, 1.5)."""
    m = mat("d_yel", (.62, .30, .018), .45, coat=.35, bump=.25, bscale=10, col2=(.40, .17, .016), cscale=3)
    a, b = Vector((x, y, .8)), Vector((0, 1.5, H))
    d = (b - a).normalized()
    s = d.cross(Vector((0, 0, 1))).normalized()
    w = s.cross(d)
    C_ = [s * .28 + w * .22, -s * .28 + w * .22, -s * .28 - w * .22, s * .28 - w * .22]
    for c in C_:
        K.tube("cr", [a + c, a.lerp(b, .5) + c, b + c * .25], .045, m)
    for i in range(15):
        f, g = i / 15, (i + 1) / 15
        for q in range(4):
            K.tube("cr", [a.lerp(b, f) + C_[q] * (1 - .75 * f), a.lerp(b, g) + C_[(q + 1) % 4] * (1 - .75 * g)], .022, m)
    K.prim("cube", "cr", m, None, loc=(x + .3, y + .8, .95), scale=(1.0, 1.4, .65), size=2, bevel=.08)
    for q in (-1, 1):
        K.prim("cube", "cr", mat("d_drk", (.045, .040, .034), .6), None, loc=(x + .3 + q * .9, y + .8, .32), scale=(.26, 1.6, .32), size=2, bevel=.14)


def s_lift(S, T):
    """Chains tighten, an engine groans: a giant crane lifts the stone with the sleeper out of the hole; earth trickles; tiny men look up."""
    yard()
    crane()
    BL = Y.Block((0, 1.5, 3.2))
    for x, y, r in ((-2.2, 1.2, 1.4), (-1.5, 2.6, 2.6), (1.9, .5, -1.2)):
        Y.worker((x, y, 0), r, .9).look(0, .7)
    n = 200
    D_ = W.Dots(n, (.16, .11, .06), .0, "ea")
    q = np.random.default_rng(1)
    X = np.column_stack([q.uniform(-.8, .8, n), q.uniform(-1.6, .9, n)])
    ph = q.random(n)
    K.tube("rp", [(0, 1.5, 9.0), (0, 1.5, 6), (0, 1.5, 3.2)], .025, Y.STEEL())

    def anim(t, lt, u):
        z = lerp(3.0, 4.5, ease(u)) + .015 * math.sin(lt * 22)
        BL.E.location.z = z
        BL.E.rotation_euler = (0, .015 * math.sin(lt * 3), .25 * u)
        f = (ph + lt * .9) % 1
        D_.set(np.column_stack([X[:, 0], 1.5 + X[:, 1], (z - 3.4) * (1 - f * f)]), .016)
        cam((lerp(-3.6, -2.6, ease(u)), lerp(-4.4, -3.6, u), lerp(.5, .9, u)), (0, 1.6, lerp(1.5, 2.3, u)), 21, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_seven(S, T):
    """They cut the rock round it, so it weighed seven tonnes. The block hangs on the right like the pan of a scale; Ziad stands under it with a measuring rod; on a big dial the needle runs up to seven."""
    yard()
    BL = Y.Block((1.3, 2.2, 3.9), .9)
    z = Y.ziad((0, 0, 0), 0)
    DL = K.empty("dl", (1.3, 1.2, 3.55))
    DL.scale = (.85,) * 3
    K.prim("cylinder", "dl", Y.BRASS(), DL, rot=(PI / 2, 0, 0), radius=.52, depth=.14, vertices=80, bevel=.02)
    K.prim("cylinder", "dl", Y.CREAM(), DL, loc=(0, -.075, 0), rot=(PI / 2, 0, 0), radius=.46, depth=.01, vertices=80)
    for i in range(9):
        a = -2.2 + 4.4 * i / 8
        K.prim("cube", "dl", Y.INK(), DL, loc=(.39 * math.sin(a), -.085, .39 * math.cos(a)), rot=(0, a, 0), scale=(.010, .004, .045), size=2)
        if i % 2 or i == 0:
            o = V.digits(str(i), Y.INK(), .13, .01, .0, DL, (.29 * math.sin(a), -.09, .29 * math.cos(a) - .045))
    ND = K.empty("nd", (0, -.10, 0), DL)
    K.prim("cone", "dl", mat("y_ru", (.52, .085, .012), .35, coat=.7), ND, loc=(0, 0, .17), radius1=.030, radius2=.004, depth=.40, vertices=20)
    K.prim("uv_sphere", "dl", Y.BRASS(), ND, radius=.045, segments=20, ring_count=12)
    A.key(1.0, (0, .5, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .30, .78))
        a = lerp(-2.2, -2.2 + 4.4 * 7 / 8, k) + .06 * math.sin(lt * 16) * math.exp(-6 * max(0, u - .78)) * (u > .4)
        ND.rotation_euler.y = a
        BL.E.location.z = 3.9 + .02 * math.sin(lt * 2)
        g = math.sin(lt * 2.6)
        z.location, z.rotation_euler = (-.75, .70, 0), (0, 0, .5)
        zi(T, t, z, (.44, -.34, 1.52 + .04 * g, -.5, .2), (-.26, -.26, 1.05, .3, .3), 1, yaw=.35, pitch=-.16, brows=.8, blink=lt - 2.)
        cam((lerp(-1.4, .1, ease(u)), lerp(-3.4, -2.9, u), lerp(.9, 1.5, u)), (lerp(.35, .45, u), 1., lerp(1.75, 1.95, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_gently(S, T):
    """Lift it gently... gently... Burghi conducts the crane with two spoons like an orchestra, eyes closed; the block sways to his beat."""
    yard()
    BL = Y.Block((.2, 3.4, 4.1), .9)
    b = Y.burghi()
    SP, S2 = Y.spoon(), Y.spoon()
    A.key(1.2, (0, .3, 1.1))

    def anim(t, lt, u):
        a, c = math.sin(lt * 2.4), math.cos(lt * 2.4)
        BL.E.location = (.2 + .25 * a, 3.4, 4.15 + .06 * c)
        BL.E.rotation_euler = (0, .05 * a, .3 + .1 * c)
        bu(T, t, lt, b, -.15, .15, .12 * a, z=.03 * c + .03, look=(0, .2), wide=.0, brow=.4, tilt=.10 * a, arms=(1.9 + .5 * c, 1.9 - .5 * c), blink=.09 if u < .8 else 9)
        Y.arm(b, None, SP, tip=-.2 + .3 * c, sway=.3 * a)
        S2.location = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((0, -.03, -.03))
        S2.rotation_euler = (-.2 - .3 * c, .3 * a, 0)
        cam((lerp(.95, -.6, ease(u)), lerp(-2.2, -1.9, u), lerp(.6, .8, u)), (.05, 1.2, lerp(1.45, 1.55, u)), 22, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_breathe(S, T):
    """Do not breathe. Close: Ziad and two workers in one row with puffed cheeks and hands before their mouths; a snowflake sails down towards the stone."""
    yard()
    z = Y.ziad((0, 0, 0), 0)
    MN = [Y.worker((-.95, .75, 0), .2, 1.05), Y.worker((.95, .75, 0), -.2, 1.05, (.05, .16, .10), None)]
    FL = K.empty("fl", (0, 0, 0))
    for a in range(6):
        c, s = math.cos(a * PI / 3), math.sin(a * PI / 3)
        K.tube("fl", [(0, 0, 0), (.05 * c, 0, .05 * s)], .004, Y.CREAM(), FL)
        for f in (.45, .72):
            for q in (-.6, .6):
                K.tube("fl", [(.05 * f * c, 0, .05 * f * s), (.05 * f * c + .018 * math.cos(a * PI / 3 + q), 0, .05 * f * s + .018 * math.sin(a * PI / 3 + q))], .003, Y.CREAM(), FL)
    A.key(1.3, (0, .4, 1.3))

    def anim(t, lt, u):
        z.location, z.rotation_euler = (0, .35, 0), (0, 0, 0)
        k = ease(seg(u, .45, .60))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (lerp(-.24, -.05, k), lerp(-.26, -.26, k), lerp(1.06, 1.50, k), .5, .4), 1, yaw=.10 * math.sin(lt * 2), pitch=-.10, brows=1., blink=9)
        for m, q in zip(MN, (1, -1)):
            m.look(.3 * q, .5, 1.25, 0)
            m.arm(q, (.06 * q, -.24, lerp(.9, 1.46, k)))
        FL.location = (lerp(.5, .12, u) + .08 * math.sin(lt * 3), -.55, lerp(2.0, 1.52, u))
        FL.rotation_euler = (.3 * math.sin(lt * 2), .8 * lt, 0)
        cam((lerp(-.6, .4, ease(u)), lerp(-1.9, -1.55, u), lerp(1.3, 1.45, u)), (0, .5, lerp(1.35, 1.42, u)), 26, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_crash(S, T):
    """Crack... crack... crash: hair cracks run through the block, crumbs fall; it hangs on for one breath more, then it falls into four pieces, dust jumps up to the lens."""
    yard()
    BL = Y.Block((0, 2.2, 4.4))
    DU = Y.dust(900, (0, 1.9, .5), (2.4, 1.2, .7), 3, (.55, .46, .30))
    BR = Y.Burst((0, 1.8, .6), 50, 4, (1.2, 2.8), (.03, .15))
    n = 90
    D_ = W.Dots(n, (.20, .13, .07), 0., "cr")
    q = np.random.default_rng(5)
    X = np.column_stack([q.uniform(-.8, .8, n), q.uniform(-1.4, .8, n), q.random(n)])

    def anim(t, lt, u):
        c = .22 * seg(u, .10, .13) + .30 * seg(u, .36, .39) + .10 * seg(u, .39, .60)
        f = seg(u, .60, .80)
        BL.crack(c, f * 1.35, -4.0)
        for o in BL.C:
            o.hide_render = f > .15
        sh = math.exp(-8 * max(0, u - .36)) * (u > .36) + math.exp(-8 * max(0, u - .10)) * (u > .10) * .6
        BL.E.rotation_euler = (.02 * sh * math.sin(lt * 50), .03 * sh * math.sin(lt * 40), .2)
        s = (u - .74) * lt / max(u, .01)
        DU(s), BR.set(s)
        p = (X[:, 2] + lt * 1.3) % 1
        D_.set(np.column_stack([X[:, 0], 2.2 + X[:, 1], 1.4 - 1.4 * p * p]), .020 * (u > .12) + 1e-4)
        q_ = .06 * math.exp(-6 * max(0, u - .74)) * (u > .74) * math.sin(lt * 70)
        cam((lerp(-2.4, -1.5, ease(u)), lerp(-2.6, -1.9, u), lerp(.7, 1.1, u) + q_), (0, 1.9, lerp(1.6, 1.0, seg(u, .5, .85)) + q_), 22, roll=lerp(.07, -.05, u) + q_)
        return {}
    return anim


def s_notme(S, T):
    """It was not me! The dust clears: Burghi with both arms up, on his head a lump; everybody looks at him."""
    yard()
    b = Y.burghi()
    MN = [Y.worker((-1.25, .95, 0), .9, .95), Y.worker((1.3, .85, 0), -.9, .95, (.05, .16, .10), None)]
    LP = Y.stone((0, 0, 0), .13, 5)
    DU = Y.dust(500, (0, .2, .8), (2.0, .8, .8), 6, (.55, .46, .30))
    BR = Y.Burst((0, .6, .4), 26, 9, (.6, 1.6), (.03, .12), way=(0, .3, 1))
    BR.set(9)
    A.key(1.3, (0, .3, 1.1))

    def anim(t, lt, u):
        DU(1.1 + lt)
        s = math.sin(lt * 10)
        bu(T, t, lt, b, 0, .3, .3 * math.sin(lt * 3), z=.03 * abs(s), look=(.8 * math.sin(lt * 4), .2), wide=1., brow=1, tilt=.05 * s, arms=(2.6 + .15 * s, 2.6 - .15 * s), blink=9)
        bpy.context.view_layer.update()
        LP.location = bpy.data.objects["kpot"].matrix_world @ Vector((.05, -.05, .30))
        for m, q in zip(MN, (1, -1)):
            m.look(.4 * q, 0, .7, 0)
            m.arm(q, (.10 * q, -.42, 1.10)), m.arm(-q, (-.25 * q, -.10, .92))
        cam((lerp(.8, -.4, ease(u)), lerp(-2.1, -1.8, u), lerp(1.0, 1.25, u)), (0, .4, lerp(1.12, 1.18, u)), 24, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_cake(S, T):
    """The dragon broke! It was brittle inside, like cake. Ziad cuts a layer cake on a stool: its middle crumbles just like the piece of the block beside it."""
    yard()
    z = Y.ziad((0, 0, 0), 0)
    BL = Y.Block((1.55, 1.7, 3.35), 1.)
    BL.crack(0, 0)
    for p in BL.P[1:]:
        p.location.z = -60
    for o in BL.C:
        o.hide_render = True
    BL.P[0].rotation_euler = (0, 0, 2.1)
    BL.P[0].location = (-.2, .2, -2.72)
    CK = K.empty("ck", (.20, .10, .92))
    K.prim("cylinder", "ck", Y.WALN(), None, loc=(.20, .10, .45), radius=.34, depth=.90, vertices=60, bevel=.02)
    cr = mat("ck_c", (.30, .15, .06), 1., bump=1.2, bscale=40, col2=(.16, .075, .03), cscale=14)
    n = 60
    for lo, hi, m, r in ((0, .09, cr, .27), (.09, .115, Y.CREAM(), .275), (.115, .205, cr, .27), (.205, .235, Y.CREAM(), .28)):
        P = [(0, 0)] + [(r * math.sin(a), -r * math.cos(a)) for a in np.linspace(.42, 2 * PI - .42, n)]
        k = len(P)
        K.mesh("ck", [(x, y, lo) for x, y in P] + [(x, y, hi) for x, y in P], [tuple(range(k))[::-1], tuple(range(k, 2 * k))] + [(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)], m, CK, smooth=False)
    for i in range(5):
        a = .8 + i * 1.15
        K.prim("uv_sphere", "ck", mat("y_ru", (.52, .085, .012), .35, coat=.7), CK, loc=(.20 * math.sin(a), -.20 * math.cos(a), .262), radius=.034, segments=20, ring_count=14)
    SL = K.empty("sl", (0, 0, 0))
    for lo, hi, m in ((0, .09, cr), (.09, .115, Y.CREAM()), (.115, .205, cr), (.205, .235, Y.CREAM())):
        P = [(0, 0)] + [(.27 * math.sin(a), -.27 * math.cos(a)) for a in np.linspace(-.40, .40, 12)]
        k = len(P)
        K.mesh("ck", [(x, y, lo) for x, y in P] + [(x, y, hi) for x, y in P], [tuple(range(k))[::-1], tuple(range(k, 2 * k))] + [(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)], m, SL, smooth=False)
    m_ = 150
    D_ = W.Dots(m_, (.24, .12, .05), 0., "cb")
    q = np.random.default_rng(5)
    X = np.column_stack([q.normal(0, .07, m_), q.normal(0, .05, m_), q.random(m_)])
    A.key(1.2, (.2, .4, 1.2))

    def anim(t, lt, u):
        g = math.sin(lt * 2.2)
        k = ease(seg(u, .35, .60))
        z.location, z.rotation_euler = (-.42, .42, 0), (0, 0, .75)
        sl = Vector((.20, lerp(.10, -.16, k), lerp(.92, 1.12, k)))
        SL.location, SL.rotation_euler = sl, (.25 * k, 0, 0)
        zi(T, t, z, (.36, lerp(-.40, -.52, k), lerp(1.12, 1.14, k), -.4, .5), (-.02, lerp(-.36, -.52, k), lerp(1.24, 1.10, k), .7, .5), 1, yaw=.10, pitch=.18, brows=.8, blink=lt - 2.)
        f = (X[:, 2] + lt * .9) % 1
        D_.set(np.column_stack([sl.x + X[:, 0], sl.y - .10 + X[:, 1], sl.z - (sl.z - .02) * f ** 2]), .009 * seg(u, .5, .55) + 1e-4)
        cam((lerp(-.8, .75, ease(u)), lerp(-2.0, -1.65, u), lerp(1.55, 1.35, u)), (lerp(.05, .35, u), .5, lerp(1.10, 1.05, u)), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_tape(S, T):
    """And what do we do now? I have got sticky tape! Burghi has wound the tape round a stone, round himself and round a worker."""
    yard()
    b = Y.burghi()
    m = Y.worker((.62, .42, 0), -.15, .95)
    tp = K.pbr("d_tap", (.62, .42, .10), .12, coat=1., alpha=.62)
    q = random.Random(4)
    for i in range(7):
        h = .52 + .10 * i + q.uniform(-.03, .03)
        P = [(.30 + .72 * math.cos(a), .40 + .36 * math.sin(a), h + .10 * math.sin(a + i * 1.3)) for a in np.linspace(0, 2 * PI, 41)]
        o = K.mesh("tp", [(x, y, z_ + s * .035) for x, y, z_ in P for s in (-1, 1)], [(2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1) for j in range(40)], tp)
    RL = K.empty("rl", (0, 0, 0))
    K.prim("torus", "rl", tp, RL, rot=(PI / 2, 0, 0), major_radius=.075, minor_radius=.030, major_segments=50)
    A.key(1.3, (.2, .3, 1.1))

    def anim(t, lt, u):
        s = math.sin(lt * 5)
        bu(T, t, lt, b, 0, .38, .05 * s, look=(lerp(.0, .5, seg(u, .6, .7)), -.1), wide=.5, brow=lerp(.9, .2, u), tilt=.07 * s, arms=(2.0, .6), blink=lt - 1.2)
        m.look(-.6, .1, 1.1, .3)
        m.E.rotation_euler.y = -.04 + .03 * s
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.-1"].matrix_world.translation
        RL.location, RL.rotation_euler = h + Vector((0, -.03, -.06)), (0, 3 * lt, .2)
        cam((lerp(-1.0, .5, ease(u)), lerp(-1.9, -1.6, u), lerp(1.2, 1.35, u)), (.22, .35, lerp(1.02, 1.08, u)), 24, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_plaster(S, T):
    """They have a better idea: they wrapped it in plaster, like a broken arm. Workers run round the sleeper with long white bands; the white grows from tail to head."""
    yard()
    MU = Y.Mummy((.2, 2.2, -.15), -PI / 2 - .2, 1.)
    B_ = [o for o in MU.E.children]
    MN = [Y.worker((0, 0, 0), 0, .9, ((.46, .22, .05), (.05, .16, .10), (.40, .10, .03))[i], ((.10, .05, .02), None, (.40, .36, .28))[i]) for i in range(3)]
    z = Y.ziad((0, 0, 0), 0)
    gm = Y.GIPS()
    TB = [K.tube("bd", [(0, 0, 0)] * 5, .035, gm) for _ in range(3)]
    A.key(1.1, (0, .8, 1.1))
    bd = [o for o in B_ if o.type == "CURVE"]

    def anim(t, lt, u):
        for i, o in enumerate(bd):
            o.data.bevel_factor_end = max(.001, seg(u, .02 + .055 * i, .12 + .055 * i))
        for i, m in enumerate(MN):
            a = lt * 1.5 + i * 2.1
            p = Vector((.2 + 2.15 * math.cos(a), 2.2 + 1.35 * math.sin(a), 0))
            m.E.location, m.E.rotation_euler.z = p, a + PI
            m.walk(lt * 7 + i, .8)
            m.arm(-1, (-.38, -.20, 1.2)), m.arm(1, (.2, -.30, 1.0))
            h = m.E.matrix_basis @ Vector((-.38, -.24, 1.2))
            c = Vector((.2 + .9 * math.cos(a - .55), 2.2 + .7 * math.sin(a - .55), .95))
            A.pts(TB[i], [h.lerp(c, f) + Vector((0, 0, -.16 * math.sin(PI * f))) for f in np.linspace(0, 1, 5)])
        g = math.sin(lt * 2.4)
        z.location, z.rotation_euler = (-1.35, .10, 0), (0, 0, .55)
        zi(T, t, z, (.42, -.36, 1.30 + .04 * g, -.6, .1), (-.26, -.26, 1.05, .3, .3), 1, yaw=.25, pitch=.04, brows=.7, blink=lt - 1.8)
        cam((lerp(-2.2, .4, ease(u)), lerp(-2.7, -2.4, u), lerp(1.3, 1.9, u)), (lerp(-.4, -.1, u), 1.4, lerp(1.0, .95, u)), 22, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_ward(S, T):
    """A dragon in plaster! And where is the hospital? Burghi as a nurse: he holds a fever thermometer as long as a broom to the white lump and hangs a small bunch of grapes on the spike."""
    yard()
    MU = Y.Mummy((.55, 1.5, -.15), -PI / 2 + .35, .95)
    b = Y.burghi()
    K.tube("sp", [(-.38, .62, .72), (-.42, .32, .78), (-.36, .04, .80)], .10, Y.HORN(), None, [1.2, .8, .1])
    GR = K.empty("gr", (-.37, .18, .66))
    q = random.Random(2)
    for i in range(16):
        K.prim("uv_sphere", "gr", K.pbr("gr_g", (.16, .30, .04), .12, coat=1., sss=.2), GR, loc=(q.gauss(0, .032), q.gauss(0, .028), -.028 * (i // 3)), radius=.027, segments=18, ring_count=12)
    TH = K.empty("th", (0, 0, 0))
    K.tube("th", [(0, 0, -.62), (0, 0, 0), (0, 0, .62)], .038, K.pbr("th_g", (.80, .84, .70), .05, coat=1., alpha=.45), TH)
    ME = K.prim("cylinder", "th", mat("y_ru", (.52, .085, .012), .35, coat=.7), TH, loc=(0, 0, -.30), radius=.013, depth=.6, vertices=16)
    K.prim("uv_sphere", "th", mat("y_ru", (.52, .085, .012), .35, coat=.7), TH, loc=(0, 0, -.62), radius=.045, segments=20, ring_count=14)
    A.key(1.2, (-.2, .5, 1.1))

    def anim(t, lt, u):
        s = math.sin(lt * 4)
        bu(T, t, lt, b, -1.05, .45, .85, look=(.5, lerp(.2, -.1, u)), wide=.5, brow=.9, tilt=.07 * s, arms=(.8, 1.75), blink=lt - 1.1)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        TH.location, TH.rotation_euler = h + Vector((.16, .10, .16)), (.25, .75, 0)
        k = lerp(.2, 1.05, ease(seg(u, .2, .8)))
        ME.scale.z, ME.location.z = k, -.60 + .30 * k
        GR.rotation_euler = (.1 * s, .12 * s, 0)
        cam((lerp(-1.6, .1, ease(u)), lerp(-1.95, -1.7, u), lerp(1.4, 1.3, u)), (lerp(-.5, -.25, u), .8, lerp(.98, .95, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_road(S, T):
    """In a museum, more than six hundred kilometres away. From above: a red lorry with a white dragon, tiny on an endless road through snow, dark woods and a frozen river; milestones flash by."""
    A.air("snowd", 1.)
    g = mat("rg", (.70, .70, .58), .9, bump=.5, bscale=3, col2=(.56, .58, .47), cscale=.5)
    way = lambda y: 3.2 * math.sin(y * .075)
    h = lambda x, y: .9 * K.fbm(x * .10, y * .10, 5, 4) * seg(abs(x - way(y)), 1.5, 6) + 2.4 * seg(abs(x - way(y)), 8, 26) * (.5 + K.fbm(x * .05, y * .05, 8, 3))
    o = K.terrain("rg", g, (90, 150), 240, lambda x, y: h(x, y + 45), None)
    o.location = (0, 45, 0)
    Yv = np.linspace(-28, 118, 190)
    K.mesh("rd", [(way(y) + s * 1.35, y, .05) for y in Yv for s in (-1, 1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(189)], mat("rd_a", (.070, .066, .054), .8, bump=.4, bscale=12))
    Y.K.mesh("rl", [(way(y) + s * .05, y + d, .065) for y in np.arange(-26, 116, 2.6) for d in (0, 1.2) for s in (-1, 1)], [(4 * i, 4 * i + 1, 4 * i + 3, 4 * i + 2) for i in range(len(np.arange(-26, 116, 2.6)))], mat("rd_y", (.70, .40, .03), .7))
    A.Wood(330, seed=5, box=(-34, 34, -14, 112), kind="green", h=(2.2, 4.4), z=h, avoid=lambda x, y: abs(x - way(y)) < 3.0)
    E, WH = Y.truck(s=1.)
    MU = Y.Mummy(s=.98)
    MU.E.parent = E
    MU.E.location, MU.E.rotation_euler = (0, 2.4, .72), (0, 0, 0)

    def anim(t, lt, u):
        y = lerp(4, 42, u)
        E.location = (way(y), y, .06 + .02 * abs(math.sin(lt * 9)))
        E.rotation_euler = (0, .01 * math.sin(lt * 5), PI + math.atan2(-(way(y + 1) - way(y - 1)), 2))
        for w in WH:
            w.rotation_euler.x = -y / .44
        cam((way(y) + lerp(-9, 7, ease(u)), y - lerp(13, 11, u), lerp(9.5, 6.0, u)), (way(y) * .9, y + 4, .6), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_bump(S, T):
    """Off we go! And mind the bumps! On the bed of the lorry: Burghi holds the white giant with both arms, sits on it like on a horse; every bump lifts him; the road runs away behind them."""
    A.air("snowd", 1.)
    g = mat("rg", (.70, .70, .58), .9, bump=.5, bscale=3, col2=(.56, .58, .47), cscale=.5)
    G = K.terrain("rg", g, (90, 90), 150, lambda x, y: .25 * K.fbm(x * .2, y * .2, 5, 4) * seg(abs(x), 2, 5) - .02 + 1.8 * seg(abs(x), 7, 26), None)
    G.location = (0, 34, 0)
    K.mesh("rd", [(s * 1.5, y, .05) for y in (-6, 80) for s in (-1, 1)], [(0, 1, 3, 2)], mat("rd_a", (.070, .066, .054), .8, bump=.4, bscale=12))
    DS = [K.mesh("rl", [(-.06, 0, .07), (.06, 0, .07), (.06, 1.3, .07), (-.06, 1.3, .07)], [(0, 1, 2, 3)], mat("rd_y", (.70, .40, .03), .7)) for _ in range(24)]
    dg = random.Random(5)
    TR = []
    for i in range(3):
        E_ = K.empty("tw", (0, 0, 0))
        TR.append(E_)
    WD = [(dg.choice((-1, 1)) * dg.uniform(3.6, 15), dg.uniform(0, 60), dg.uniform(2.2, 4.2)) for _ in range(120)]
    W_ = A.Wood([(x, y) for x, y, _ in WD], seed=6, kind="green", h=(2.4, 4.4))
    E, WH = Y.truck((0, -3.6, .06), 0., 1.)
    MU = Y.Mummy(s=.95)
    MU.E.parent = E
    MU.E.location, MU.E.rotation_euler = (0, 2.6, .74), (0, 0, PI)
    b = Y.burghi()
    A.key(1.2, (0, -1., 2.4))
    PR = [o for o in bpy.data.objects if o.name.startswith("wt") or o.name.startswith("wood")]

    def anim(t, lt, u):
        v = 9 * lt
        for i, o in enumerate(DS):
            o.location.y = (i * 2.8 + v) % 67 - 5
        B1 = max(0, math.sin(lt * 5.2)) ** 6
        E.location.z = .06 + .10 * B1
        E.rotation_euler.x = .02 * math.sin(lt * 5.2)
        for w in WH:
            w.rotation_euler.x = v / .44
        hz = 1.95 + .10 * B1 + .34 * max(0, math.sin(lt * 5.2 - .5)) ** 3
        s = math.sin(lt * 5.2)
        bu(T, t, lt, b, .05, -.55, .10 * s, z=hz, look=(0, .1), wide=.7, brow=.7, tilt=.10 * s, arms=(2.4 if u < .4 else 1.1, 1.1), blink=lt - 1.6)
        cam((lerp(-1.6, .9, ease(u)), lerp(-4.6, -3.9, u), lerp(2.7, 3.1, u) + .04 * B1), (.02, .0, lerp(2.35, 2.45, u)), 23, roll=lerp(-.07, .06, u))
        return {}
    return anim
