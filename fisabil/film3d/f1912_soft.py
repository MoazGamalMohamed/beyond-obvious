"""FILM 19, scene 12: the soft secret.

Lines: 0 Z in the summer of nineteen sixty-nine they found a plant that nobody knew | 1 B and who came to solve the case? | 2 Z a botanist; he looked at it, then lifted two stones... | (stone on stone; silence; a drop) 3 B what is under the stone? Gold? A treasure? | 4 Z something... very soft | 5 B soft? Like what? |
6 Z somebody ate tomatoes, then needed the bathroom; and there is no bathroom here | 7 B no... no! I touched it with my hand! | 8 Z tomato seeds pass through the belly and come out unhurt; then they sprouted! | 9 B we inspected the pockets and forgot the bellies! | 10 Z and the scientist kept this secret for forty-five years!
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
SOURCES = [(0, 0, "Iceland Review"), (2, 2, "Iceland Review"), (6, 6, "Iceland Review"), (10, 10, "Iceland Review")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_found)), dict(t0=w(1) - .3, f=live(s_who)), dict(t0=w(2) - .3, f=live(s_stones)), dict(t0=e(2) + .25, f=live(s_hush)), dict(t0=w(3) - .3, f=live(s_gold)), dict(t0=w(4) - .3, f=live(s_soft)), dict(t0=w(5) - .3, f=live(s_like)),
            dict(t0=w(6) - .3, f=live(s_urgent)), dict(t0=w(7) - .3, f=live(s_hand)), dict(t0=w(8) - .3, f=live(s_slide)), dict(t0=w(9) - .3, f=live(s_belly)), dict(t0=w(10) - .3, f=live(s_safe))]


def fog(n=2200, seed=3):
    """Low mist that drifts between the rocks: set(lt)."""
    O = W.Dots(n, (.30, .34, .24), .06, "fg")
    d = np.random.default_rng(seed).random((n, 5))

    def f(lt):
        g = (d[:, 0] + lt * .05) % 1
        O.set(np.column_stack([-7 + 14 * g, 2.6 + 8 * d[:, 1], .04 + .30 * d[:, 2] ** 2 + .05 * np.sin(lt + 9 * d[:, 3])]), .003 + .006 * d[:, 4])
    return f


def crime(seed=91, k=2.2, x=.35, y=1.25, look="pre", s=1.):
    """The scene of the crime: the tomato plant, two flat stones beside it, tape on posts behind. Returns h, tomato, stones."""
    h = I.lava(look=look, k=k, seed=seed, amp=.06, clear=1.8)
    TM = I.Tomato((x, y, h(x, y) + .02), s)
    ST = []
    for i, (dx, dy) in enumerate(((-.30, -.20), (-.52, .02))):
        o = M.chunk(None, .19, 5 + i, I.LAVA(), .32, 5)
        o.location = (x + dx * s, y + dy * s, h(x + dx * s, y + dy * s) + .05)
        ST.append(o)
    P = [(x - 1.25, y + 1.0), (x - .3, y + 1.35), (x + .95, y + 1.0)]
    for a, b in P:
        K.tube("po", [(a, b, 0), (a, b, h(a, b) + .72)], .020, A.WOOD(), None)
    for (a, b), (c, d) in zip(P, P[1:]):
        for j in range(8):
            f, g = j / 8, (j + 1) / 8
            z = lambda q: h((a + c) / 2, b) + .62 - .10 * math.sin(PI * q)
            K.tube("tp", [(lerp(a, c, f), lerp(b, d, f), z(f)), (lerp(a, c, g), lerp(b, d, g), z(g))], .016, (I.YEL, I.VERM)[j % 2](), None)
    return h, TM, ST


def botanist(loc, rot=0., s=1.):
    """The botanist: olive coat, cap, red beard, round glasses, a green box on a strap."""
    m = A.Man(loc, rot, (.19, .21, .07), hat="cap", beard=(.42, .20, .05), glasses=True, s=s, skin=(.46, .24, .13))
    K.prim("cylinder", "vb", I.OFFI(), m.E, loc=(.30, .10, .82), rot=(PI / 2, 0, 0), scale=(.7, 1, 1), radius=.13, depth=.36, vertices=40, bevel=.02)
    K.tube("vb", [(.30, .0, .92), (.16, -.20, 1.12), (-.14, -.14, 1.30)], .014, A.LEATH(), m.E)
    return m


def s_found(S, T):
    """In the summer of 1969 they found a plant that nobody knew. Torch light finds the plant; the tomato blinks into the light, caught; Ziad with the torch bends in from the side."""
    h, TM, ST = crime()
    FG = fog()
    z = I.ziad((-.75, 2.05, h(-.75, 2.05) + .01), .55)
    TO = I.torch_()
    l = K.light("SPOT", (0, 0, 0), 160, (1, .88, .58), .03, (0, 1, 0), angle=30, blend=.25)
    I.key(1.15, (0, 1.6, .9))

    def anim(t, lt, u):
        FG(lt)
        k = ease(seg(u, .08, .34))
        s = math.sin(lt * 1.8)
        zi(T, t, z, (.32, -.46, 1.20 + .02 * s, -.2, .2), (-.40, -.26, 1.12 + .02 * s, -1., .3), 1., yaw=.40, pitch=.14, brows=.4, blink=lt - 1.6)
        p = z.matrix_basis @ Vector((.33, -.52, 1.21 + .02 * s))
        v = Vector((lerp(1.6, .42, k), lerp(2.2, 1.12, k), .35)) - p
        TO.location, TO.rotation_euler = p, v.to_track_quat("-Y", "Z").to_euler()
        l.location, l.rotation_euler = p + v.normalized() * .25, v.to_track_quat("-Z", "Y").to_euler()
        TM.act(lt, (-.8, .6), lerp(.0, 1.1, seg(u, .30, .36)), .7 * (u > .36))
        cam((lerp(1.25, -.10, ease(u)), lerp(-.75, -.50, u), lerp(.62, .85, u)), (lerp(.10, .02, u), 1.5, lerp(.72, .80, u)), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_who(S, T):
    """And who came to solve the case? Burghi with collar up and the cap low, in the fog, a lamp from behind like in an old crime film; he strikes a pose, the cap slips over his eyes."""
    h = I.lava(look="pre", k=1.9, seed=92, amp=.06, clear=2)
    FG = fog(2600, 4)
    b = I.burghi()
    B = bpy.data.objects["b_body"]
    CO = V.lathe("co", [(.31, .02), (.335, .20), (.30, .36), (.27, .44), (.315, .56), (.30, .565), (.25, .44)], R.mat("trc", (.42, .27, .10), .9, bump=.5, bscale=50), B, n=70, sy=.95)
    K.light("SPOT", (.9, 6.5, 3.2), 1500, (1, .84, .50), .1, (0, 1, .9), angle=34, blend=.5)
    I.key(1.0, (0, 1, 1.2))
    oc = bpy.data.objects["ocap"]
    z0, r0 = oc.location.z, oc.rotation_euler.x

    def anim(t, lt, u):
        FG(lt)
        k = ease(seg(u, .60, .70))
        s = math.sin(lt * 2.3)
        oc.location.z, oc.rotation_euler.x = z0 - .12 * k, r0 + .30 * k
        bu(T, t, lt, b, .05, 1.05, lerp(-.75, .10, ease(seg(u, .05, .35))), z=h(0, 1.) + .03, look=(-.3 + .6 * seg(u, .3, .4), .1), wide=.1, brow=-.9, tilt=.10 * s, nod=.04, arms=(lerp(1.0, 2.3, seg(u, .72, .84)), 1.2), blink=lt - 1.2)
        cam((lerp(-.80, .45, ease(u)), lerp(-1.0, -.78, u), lerp(.78, 1.12, u)), (.0, 1.0, lerp(1.02, 1.08, u)), 25, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_stones(S, T):
    """A botanist. He looked at it, then lifted two stones... He bends over the plant with a lens, takes the first stone, then the second; the tomato watches, ever more embarrassed."""
    h, TM, ST = crime(93, 2.4, .30, 1.15)
    FG = fog(2000, 5)
    m = botanist((-.72, 1.75, h(-.7, 1.75)), .75)
    l = K.light("SPOT", (-1.6, .3, 2.3), 170, (1, .88, .58), .06, (.05, 1.1, .3), angle=44, blend=.4)
    LN = I.magnifier(None, .8)
    I.key(1.15, (0, 1.5, .9))
    P0 = [o.location.copy() for o in ST]

    def anim(t, lt, u):
        FG(lt)
        k1, k2 = ease(seg(u, .46, .62)), ease(seg(u, .68, .84))
        s = math.sin(lt * 2.4)
        lean = .32 + .10 * k1
        m.E.rotation_euler = (lean, 0, .75)
        inv = None
        bpy.context.view_layer.update()
        inv = m.E.matrix_world.inverted()
        a = P0[0].lerp(Vector((-.32, 1.05, .78)), k1)
        c = P0[1].lerp(Vector((-.78, 1.18, .72)), k2)
        ST[0].location, ST[1].location = a, c
        ST[0].rotation_euler, ST[1].rotation_euler = (0, .4 * k1, 0), (0, -.4 * k2, .5)
        lp = Vector((-.05, 1.0, .62))
        m.arm(1, inv @ (a if u > .42 else lp + Vector((0, 0, -.22))))
        m.arm(-1, inv @ (c if u > .62 else Vector((-1.05, 1.2, .62))))
        LN.location, LN.rotation_euler = (lp if u < .42 else Vector((-2, 0, -3))) + Vector((.02 * s, 0, .02)), (-.4, 0, .4)
        m.look(.3, -.7, 1 if lt % 2.8 > .12 else .08, .15)
        TM.act(lt, (-.9, .5) if u < .5 else (.8, -.3), 1.1, .4 * (u > .5))
        TM.T.rotation_euler.z -= .5 * seg(u, .5, .65)
        cam((lerp(.95, -.20, ease(u)), lerp(-.75, -.50, u), lerp(.75, .95, u)), (lerp(.05, -.15, u), 1.4, lerp(.80, .82, u)), 19, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_hush(S, T):
    """A long silence. All four look down into the hole at us: Ziad left, Burghi, the botanist right, the tomato; nobody moves; one drop falls off Burghi's cap: plip."""
    I.air("pre", 2.4)
    z = I.ziad((-.62, .62, 0), PI - .55)
    b = I.burghi()
    m = botanist((.66, .62, 0), PI + .55)
    TM = I.Tomato((0, 0, 0), .8)
    DR = K.prim("uv_sphere", "dr", K.pbr("dww", (.70, .92, .72), .02, alpha=.45, coat=1.), None, radius=.02, segments=20, ring_count=14)
    n, m_ = 80, 16
    P = []
    for j in range(m_):
        q = j / (m_ - 1)
        for i in range(n):
            a = 2 * PI * i / n
            r = .34 + .10 * q + 2.5 * max(0, q - .7) ** 1.2 + .05 * K.fbm(math.cos(a) * 2.5, math.sin(a) * 2.5 + q * 3, 3, 4)
            P.append((r * math.cos(a), r * math.sin(a), .30 * min(1, q / .7)))
    K.terrain('rm', I.LAVA(), (26, 26), 120, lambda x, y: .30 + .10 * K.fbm(x, y, 4, 4) + .9 * max(0, math.hypot(x, y) - 5) / 6 if math.hypot(x, y) > 1.3 else -3, None)
    K.mesh("hl", P, [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(m_ - 1) for i in range(n)], I.LAVA(), None)
    K.light("SPOT", (.1, -.6, 2.6), 130, (1, .88, .58), .1, (0, .4, 0), angle=100, blend=.5)
    K.light("AREA", (0, 0, .28), 7, (1, .80, .40), .5, (0, .3, 1.6)).visible_glossy = False

    def anim(t, lt, u):
        s = math.sin(lt * 1.4)
        z.location, z.rotation_euler = (-1.06, .62, .05), (.42, .10, .75)
        zi(T, t, z, None, None, 1., yaw=.35, pitch=.30, brows=.5, lids=.3, blink=lt - 1.9)
        m.E.location, m.E.rotation_euler = (1.16, .78, .05), (.50, -.10, -.80)
        m.look(-.2, -.9, 1 if abs(lt - 1.3) > .07 else .08, .1)
        bu(T, t, lt, b, .02, 1.02, .0, z=.10, look=(0, -.9), wide=1.0, brow=.8, nod=.62, tilt=.03 * s, arms=(1.0, 1.0), blink=lt - 1.0)
        b.rotation_euler.x = .35
        TM.E.location = (-.60, -.42, .28)
        TM.act(lt, (.8, -.6), 1.1, .0, .3)
        g = seg(u, .55, .72)
        DR.location = (.05, .30, lerp(1.75, .0, g * g)) if 0 < g < 1 else (0, 0, -5)
        cam((lerp(-.05, .05, u), lerp(-.16, -.10, u), lerp(.05, .02, u)), (.02, .60, 1.25), 14, roll=lerp(-.10, .10, u))
        return {}
    return anim


def s_gold(S, T):
    """What is under the stone? Gold? A treasure? In Burghi's eyes: he sees a chest opening, gold light from below on his face, coins jumping; he rubs his claws."""
    h = I.lava(look="pre", k=1.9, seed=94, amp=.06, clear=2)
    b = I.burghi()
    CH = K.empty("ch", (0, .78, h(0, .78)))
    K.prim("cube", "ch", A.WOOD(), CH, loc=(0, 0, .17), scale=(.42, .25, .17), size=2, bevel=.02)
    LD = K.empty("ld", (0, .25, .34), CH)
    o = K.prim("cylinder", "ch", A.WOOD(), LD, loc=(0, -.25, 0), rot=(0, PI / 2, 0), radius=.25, depth=.84, vertices=50, bevel=.01)
    for x in (-.30, .30):
        K.prim("cube", "ch", I.GOLD(), CH, loc=(x, 0, .17), scale=(.03, .258, .175), size=2, bevel=.008)
        K.prim("cylinder", "ch", I.GOLD(), LD, loc=(x, -.25, 0), rot=(0, PI / 2, 0), radius=.257, depth=.06, vertices=50)
    q = random.Random(3)
    for i in range(70):
        K.prim("cylinder", "co", I.GOLD(), CH, loc=(q.uniform(-.36, .36), q.uniform(-.20, .20), .33 + q.uniform(0, .06)), rot=(q.uniform(-.5, .5), q.uniform(-.5, .5), 0), radius=.055, depth=.012, vertices=26)
    JP = [K.prim("cylinder", "cj", I.GOLD(), None, radius=.055, depth=.012, vertices=26) for _ in range(12)]
    l = K.light("AREA", (0, .78, h(0, .78) + .42), 0, (1, .66, .16), .5, (0, 1.1, 1.4))
    l.visible_glossy = False
    GL = W.Dots(400, (1, .72, .16), 1.2, "gl")
    d = np.random.default_rng(3).random((400, 5))
    I.key(1.0, (0, 1, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .12, .32))
        LD.rotation_euler.x = 1.55 * k
        l.data.energy = 55 * k
        s = math.sin(lt * 9)
        bu(T, t, lt, b, .02, 1.42, .04 * s, z=h(0, 1.4) + .06, look=(0, -.7), wide=1.2 * k, brow=.4, nod=.26, tilt=.08 * math.sin(lt * 3), arms=(1.45 + .08 * s, 1.45 - .08 * s), blink=lt - 2.0)
        for i, o in enumerate(JP):
            g = (lt * 1.1 + i / 12) % 1
            a = i * 2.4
            o.location = (.25 * math.cos(a) * (1 + g), .78 + .12 * math.sin(a) - .1 * g, h(0, .78) + .36 + (1.7 * g - 1.7 * g * g) * k)
            o.rotation_euler = (9 * g + i, 6 * g, 0)
        g = (d[:, 0] + lt * .5) % 1
        GL.set(np.column_stack([.8 * (d[:, 1] - .5) * (1 + g), .78 + .4 * (d[:, 2] - .5), h(0, .78) + .4 + 1.2 * g]), k * (.003 + .006 * d[:, 3]) * (1 - g) + 1e-5)
        cam((lerp(.75, -.50, ease(u)), lerp(-1.05, -.80, u), lerp(1.0, 1.25, u)), (.02, 1.0, lerp(.82, .90, u)), 23, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_soft(S, T):
    """Something... very soft. Ziad, one hand at his mouth, holds a silver dome over the spot and lifts it a finger's breadth: green-gold vapour creeps out and draws a wavy line; he lets it down again: clack."""
    h, TM, ST = crime(95, 2.2, .85, 1.45)
    z = I.ziad((-.42, 1.65, h(-.42, 1.65) + .01), .20)
    RK = M.chunk(None, .40, 4, I.LAVA(), .72, 5)
    RK.location = (.22, 1.02, .30)
    DO = K.empty("do", (.22, 1.0, .62))
    V.lathe("do", [(.27, 0), (.275, .02), (.26, .025), (.245, .12), (.17, .21), (.06, .245), (0, .25)], A.STEEL(), DO, n=70)
    K.prim("uv_sphere", "do", I.GOLD(), DO, loc=(0, 0, .275), radius=.032, segments=20, ring_count=14)
    PL = K.prim("cylinder", "pl", A.STEEL(), None, loc=(.22, 1.0, .61), radius=.33, depth=.015, vertices=70, bevel=.005)
    VP = W.Dots(3200, (.52, .56, .10), .35, "vp")
    d = np.random.default_rng(3).random((3200, 5))
    I.key(1.25, (0, 1.4, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .25, .42)) * (1 - ease(seg(u, .80, .88)))
        DO.location.z = .62 + .11 * k + .008 * math.sin(lt * 30) * k
        DO.rotation_euler = (-.10 * k, .05 * math.sin(lt * 6) * k, 0)
        g = z.matrix_basis.inverted() @ (DO.location + Vector((-.05, .06, .30)))
        s = math.sin(lt * 2)
        zi(T, t, z, (g.x, g.y, g.z, -.4, .4), (-.16, -.27, 1.40 + .005 * s, -1.2, .4), 1., yaw=.18 - .35 * k, pitch=.10 - .06 * k, brows=.7, lids=-.2, blink=lt - .9, tilt=-.08 * k)
        TM.act(lt, (-.8, -.2), 1.1, .5 * k)
        gg = (d[:, 0] + lt * .28) % 1
        a = 6.283 * d[:, 1]
        r = .30 + .10 * np.sin(3 * a + lt) + .26 * gg * d[:, 4]
        VP.set(np.column_stack([.22 + r * np.cos(a) + .10 * np.sin(7 * gg + 2 * a + 1.5 * lt), 1.0 + r * np.sin(a) * .8, .64 + (.25 + .75 * np.sin(a * 2.5 + 1) ** 2) * .95 * gg + .05 * np.sin(lt * 2 + 4 * a)]), k * (.003 + .012 * d[:, 3]) * np.sin(np.pi * np.minimum(1, gg * 1.02)) * (.35 + .65 * np.sin(a * 2.5 + 1) ** 2) + 1e-5)
        cam((lerp(-.85, .45, ease(u)), lerp(-.90, -.60, u), lerp(1.05, 1.25, u)), (.05, 1.3, lerp(1.0, 1.08, u)), 24, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_like(S, T):
    """Soft? Like what? Burghi pokes one thing after another laid out on a stone: a sponge, a cheese, jelly that wobbles green, a cake; he offers us the jelly on a spoon."""
    h = I.lava(look="pre", k=2.1, seed=96, amp=.05, clear=2)
    TB = K.prim("cube", "tb", I.LAVA(), None, loc=(0, 1.0, .40), scale=(1.05, .30, .40), size=2, bevel=.06)
    b = I.burghi()
    K.prim("cube", "sp", I.YEL(), None, loc=(-.72, .92, .88), scale=(.15, .10, .075), size=2, bevel=.03)
    JL = K.empty("jl", (-.20, .90, .80))
    v = [(r * (1 + .10 * math.cos(8 * a)) * math.cos(a), r * (1 + .10 * math.cos(8 * a)) * math.sin(a), z_) for r, z_ in ((.17, 0), (.165, .06), (.145, .14), (.115, .20), (.06, .225), (.001, .23)) for a in [2 * PI * i / 64 for i in range(64)]]
    K.mesh("jl", v, [(j * 64 + i, j * 64 + (i + 1) % 64, (j + 1) * 64 + (i + 1) % 64, (j + 1) * 64 + i) for j in range(5) for i in range(64)], K.pbr("jly", (.03, .42, .13), .05, alpha=.72, coat=1., sss=.3), JL)
    CK = K.terrain("ck", R.mat("cak2", (.62, .30, .07), .8, bump=1., bscale=22, sss=.05), (.36, .30), 60, lambda x, y: .16 if abs(x) < .16 and abs(y) < .13 else 0, None)
    CK.location = (.34, .92, .80)
    K.prim("uv_sphere", "ck", I.TOM(), None, loc=(.34, .90, 1.0), radius=.045, segments=26, ring_count=16)
    CH = K.mesh("ch", [(0, -.13, 0), (.24, 0, 0), (0, .13, 0), (0, -.13, .16), (.24, 0, .16), (0, .13, .16)], [(0, 1, 2), (3, 5, 4), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)], R.mat("chs", (.88, .52, .06), .5, sss=.2), None, smooth=False)
    CH.location, CH.rotation_euler.z = (.68, .95, .81), .5
    I.key(1.35, (0, 1, 1.1))

    def anim(t, lt, u):
        s = math.sin(lt * 6)
        i_ = int(min(2.99, u * 3))
        x = (-.50, -.05, .30)[i_]
        pk = abs(math.sin(lt * 5))
        bu(T, t, lt, b, lerp(-.40, .15, ease(u)), 1.62, 0, z=h(0, 1.6) + .06, look=(.2 * math.sin(lt * 4), -.8 if u < .62 else .1), wide=.7, brow=.6, nod=.26 * (u < .62), tilt=.10 * math.sin(lt * 2.4), arms=(1.2 + .3 * pk, 1.2 + .3 * (1 - pk)), blink=lt - 1.1)
        w_ = .16 * math.sin(lt * 17) * math.exp(-((lt * 1.6) % 1) * 2.2)
        JL.scale = (1 + .5 * w_, 1 + .5 * w_, 1 - .7 * w_)
        JL.rotation_euler = (0, .6 * w_, 0)
        cam((lerp(-.90, .45, ease(u)), lerp(-1.0, -.80, u), lerp(1.45, 1.25, u)), (lerp(-.12, .06, u), 1.2, lerp(1.0, 1.06, u)), 23, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_urgent(S, T):
    """Somebody ate tomatoes, then needed the bathroom; and there is no bathroom here. A long shot as in a silent film: a tiny man eats a tomato, freezes, holds his belly, runs left, right, up the hill, down; not one bush; at last he trots behind a much too small rock; only the hat looks out."""
    h = I.lava(look="lemon", k=1.45, seed=97, amp=.07, clear=2.6, stones=26)
    m = A.Man((0, 0, 0), 0, (.55, .30, .04), hat="bowler", beard=(.12, .06, .02), s=1.)
    TT = K.prim("uv_sphere", "tt", I.TOM(), None, radius=.075, segments=36, ring_count=22)
    RK = M.chunk(None, .50, 6, I.LAVA(), .95, 5)
    RK.location = (1.15, 3.6, h(1.15, 3.6) + .28)
    SG = K.empty("sg", (-1.55, 3.4, h(-1.55, 3.4)))
    K.tube("sg", [(0, 0, 0), (0, 0, 1.15)], .03, A.WOOD(), SG)
    K.prim("cube", "sg", A.CREAM(), SG, loc=(0, -.04, 1.15), scale=(.30, .02, .20), size=2, bevel=.01)
    for q in (-1, 1):
        K.tube("sg", [(q * .13, -.07, 1.27), (-q * .13, -.07, 1.03)], .022, I.VERM(), SG)
    DU = W.Dots(700, (.15, .12, .08), .0, "du")
    d = np.random.default_rng(3).random((700, 5))
    I.key(1.45, (0, 2.6, 1.2))
    WAY = [(.20, (-.55, 2.6)), (.32, (-1.3, 2.9)), (.44, (1.35, 2.5)), (.54, (-.9, 4.6)), (.66, (.6, 5.2)), (.80, (1.15, 4.15))]

    def at(u):
        if u <= WAY[0][0]:
            return WAY[0][1], 0
        for (a, p), (b, q) in zip(WAY, WAY[1:]):
            if u < b:
                f = ease((u - a) / (b - a))
                return (lerp(p[0], q[0], f), lerp(p[1], q[1], f)), 1
        return WAY[-1][1], 0

    def anim(t, lt, u):
        (x, y), run = at(u)
        (x2, y2), _ = at(min(1, u + .01))
        m.z0 = h(x, y)
        m.E.location = (x, y, m.z0)
        m.E.rotation_euler.z = math.atan2(x2 - x, -(y2 - y)) if run and abs(x2 - x) + abs(y2 - y) > 1e-4 else (.2 if u < .3 else 0)
        m.walk(lt * 17, 1.5 * run)
        bite = u < .12
        s = math.sin(lt * 12)
        if bite:
            m.arm(1, (.05, -.30, 1.42 + .02 * s))
            m.arm(-1, (-.26, -.16, .85))
            m.look(0, .0, 1, .5 + .5 * s)
        else:
            m.arm(1, (.13, -.30, .95 + .01 * s))
            m.arm(-1, (-.13, -.30, .92 - .01 * s))
            m.look(.6 * s * run, .1, 1.35, .7)
        m.E.scale = (1 + .03 * s * (not bite) * (not run), 1, 1)
        if u > .80:
            k = ease(seg(u, .82, .90))
            m.E.location.z = m.z0 - .62 * k
        bpy.context.view_layer.update()
        TT.location = m.E.matrix_world @ Vector((.05, -.36, 1.46 + .02 * s)) if bite else Vector((-.35, 2.35, h(-.35, 2.35) + .06))
        g = (d[:, 0] + lt * 2.2) % 1
        DU.set(np.column_stack([x + .5 * (d[:, 1] - .5) * (1 + 2 * g), y + .15 + .4 * (d[:, 2] - .5), h(x, y) + .03 + .35 * g * d[:, 3]]), run * (.006 + .018 * d[:, 4]) * (1 - g) + 1e-5)
        cam((lerp(-1.2, .85, ease(u)), lerp(-1.1, -.55, u), lerp(1.35, 1.7, u)), (lerp(-.35, .40, ease(u)), 3.0, lerp(.80, .85, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_hand(S, T):
    """No... no! I touched it with my hand! Burghi holds his claw as far from himself as he can, the arm stretches on a spring; the claw drips green-gold; he tries to run away from his own hand."""
    h = I.lava(look="pre", k=2.1, seed=98, amp=.05, clear=2)
    b = I.burghi()
    SP = K.tube("sr", [(0, 0, 0)] * 26, .016, A.STEEL(), None)
    HD = K.empty("hd", (0, 0, 0))
    cl = K.pbr("clw", (.80, .24, .05), .4, coat=.4)
    K.prim("uv_sphere", "hd", A.CREAM(), HD, radius=.085, segments=30, ring_count=18)
    for j in (-1, 1):
        K.tube("hd", [(0, j * .02, .04), (0, j * .12, .12), (0, j * .07, .24)], .034, cl, HD, [1, 1.1, .7])
    VP = W.Dots(900, (.52, .56, .10), .4, "vp")
    d = np.random.default_rng(3).random((900, 5))
    I.key(1.35, (0, 1, 1.1))
    for o in bpy.data.objects["b_hand.1"].children_recursive + [bpy.data.objects["b_hand.1"]]:
        o.hide_render = True

    def anim(t, lt, u):
        s = math.sin(lt * 13)
        k = ease(seg(u, .05, .30))
        x = -.40 + .16 * math.sin(lt * 5) * seg(u, .35, .45)
        bu(T, t, lt, b, x, 1.15, .20 + .04 * s, z=h(x, 1.15) + .03 + .04 * abs(s) * seg(u, .35, .45), look=(.9, .2), wide=1.35, brow=1., tilt=-.16 + .04 * s, arms=(2.5 + .3 * s, 1.75), blink=9)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.1"].matrix_world.translation.copy()
        e = p + Vector((lerp(.0, .95, k) + .05 * s, -.10 * k, .25 * k + .06 * math.sin(lt * 7)))
        v = e - p
        n = 26
        A.pts(SP, [p + v * (i / 25) + Vector((0, .05 * math.cos(i * 1.6), .05 * math.sin(i * 1.6))) for i in range(n)])
        HD.location, HD.rotation_euler = e, (0, .5 + .2 * s, 0)
        g = (d[:, 0] + lt * .8) % 1
        a = 6.283 * d[:, 1]
        VP.set(np.column_stack([e.x + .16 * np.cos(a) * d[:, 2] + .06 * np.sin(6 * g + a), e.y + .16 * np.sin(a) * d[:, 2], np.where(d[:, 3] > .6, e.z - 1.1 * g * g, e.z + .1 + .5 * g)]), (.004 + .012 * d[:, 4]) * (1 - g) + 1e-5)
        cam((lerp(.75, -.30, ease(u)), lerp(-1.05, -.85, u), lerp(1.05, 1.20, u)), (.05, 1.1, lerp(1.05, 1.08, u)), 24, roll=lerp(.09, -.08, u))
        return {}
    return anim


def s_slide(S, T):
    """Tomato seeds pass through the belly and come out unhurt; then they sprouted! A fun-fair water slide in warm orange coils: golden seeds with swimming goggles and little arms race down on red pulp, wave, shoot out at the end into black earth, plop, and a green shoot jumps up."""
    I.air("lemon", 1.35)
    I_ = K.terrain("gd", I.LAVA(), (60, 40), 140, lambda x, y: .10 * K.fbm(x * .8, y * .8, 4, 4), None)
    I_.location = (0, 18, -.08)
    n = 190
    q = np.linspace(0, 1, n)
    P = np.stack([np.where(q < .82, 1.05 * np.cos(q * 6.283 * 2.6 + 1.2), 0), np.where(q < .82, 4.0 + .85 * np.sin(q * 6.283 * 2.6 + 1.2), 0), 2.75 - 2.45 * q], 1)
    a0 = .82 * 6.283 * 2.6 + 1.2
    e0 = np.array([1.05 * math.cos(a0), 4.0 + .85 * math.sin(a0)])
    for i in range(n):
        if q[i] >= .82:
            f = (q[i] - .82) / .18
            e1 = np.array([-.35, 1.55])
            c = e0 + np.array([-math.sin(a0) * 1.05, math.cos(a0) * .85]) * .55
            P[i, :2] = (1 - f) ** 2 * e0 + 2 * f * (1 - f) * c + f * f * e1
            P[i, 2] = lerp(2.75 - 2.45 * .82, .34, 1 - (1 - f) ** 2)
    G = np.gradient(P, axis=0)
    G /= np.linalg.norm(G, axis=1)[:, None]
    Nn = np.stack([-G[:, 1], G[:, 0], 0 * q], 1)
    Nn /= np.linalg.norm(Nn, axis=1)[:, None]
    k = 14
    V_ = []
    for i in range(n):
        for j in range(k):
            b_ = PI * (j / (k - 1))
            V_.append(P[i] + Nn[i] * -math.cos(b_) * .27 + np.array([0, 0, 1]) * (.20 - .30 * math.sin(b_)))
    K.mesh("sl", [tuple(v) for v in V_], [(i * k + j, i * k + j + 1, (i + 1) * k + j + 1, (i + 1) * k + j) for i in range(n - 1) for j in range(k - 1)], R.mat("sld", (.82, .33, .035), .22, coat=1., bump=.15, bscale=6, sss=.2), None).modifiers.new("t", "SOLIDIFY").thickness = .035
    PU = M.sheet("pu", n, 6, lambda a, b: (0, 0, 0), I.TOM(), None)
    for i in range(0, n, 26):
        K.tube("pl", [tuple(P[i] + np.array([0, 0, -.1])), (P[i][0], P[i][1], -.1)], .035, A.WOOD(), None)
    SE = []
    for i in range(9):
        e = K.empty("sd", (0, 0, 0))
        K.prim("uv_sphere", "sd", R.mat("tsd", (.86, .58, .16), .45, coat=.4, sss=.1), e, loc=(0, 0, .16), scale=(.125, .075, .165), segments=34, ring_count=22)
        for s in (-1, 1):
            K.prim("torus", "sd", I.OFFI(), e, loc=(s * .045, -.075, .20), rot=(PI / 2, 0, 0), major_radius=.040, minor_radius=.009, major_segments=30)
            K.prim("uv_sphere", "sd", A.CREAM(), e, loc=(s * .045, -.066, .20), scale=(.036, .018, .036), segments=18, ring_count=12)
            K.prim("uv_sphere", "sd", A.BLACK(), e, loc=(s * .045, -.082, .20), scale=(.015, .008, .018), segments=14, ring_count=8)
            K.tube("sd", [(s * .11, 0, .16), (s * .19, -.02, .24), (s * .20, -.03, .35)], .014, R.mat("tsd", (.86, .58, .16)), e)
        K.prim("uv_sphere", "sd", A.BLACK(), e, loc=(0, -.078, .115), scale=(.020, .008, .018), segments=14, ring_count=8)
        SE.append(e)
    HI = M.chunk(None, .50, 4, R.mat("soi", (.075, .040, .015), .95, bump=1.2, bscale=14), .40, 5)
    HI.location = (-.42, 1.05, -.02)
    SH = [I.sprout((-.42 + dx, 1.02 + dy, .14), .9 + .3 * (i == 1)) for i, (dx, dy) in enumerate(((-.26, .04), (.0, -.08), (.25, .06)))]
    I.key(1.5, (0, 3, 1.4))

    def anim(t, lt, u):
        W_ = np.linspace(-.17, .17, 6)
        zz = .20 - .30 * np.sin(PI * (W_ + .27) / .54) + .035
        X = P[None] + Nn[None] * W_[:, None, None] + np.array([0, 0, 1])[None, None] * (zz[:, None] + .012 * np.sin(np.arange(n) * .5 - lt * 16)[None])[:, :, None]
        A.put(PU, X.reshape(-1, 3))
        for i, e in enumerate(SE):
            f = (lt * .30 + i / 9) % 1.12
            if f < 1:
                c = f ** 1.25 * (n - 1)
                j = min(n - 2, int(c))
                p = P[j] + (P[j + 1] - P[j]) * (c - j)
                e.location = Vector(p) + Vector((0, 0, -.06))
                g = G[j]
                e.rotation_euler = (.18 * math.sin(lt * 9 + i), .25 * math.sin(lt * 7 + i), math.atan2(g[0], -g[1]))
                e.scale = (1.15,) * 3
            else:
                r = (f - 1) / .12
                e.location = (lerp(-.35, -.42, r), lerp(1.55, 1.05, r), .34 + 1.0 * r - 1.2 * r * r)
                e.rotation_euler = (7 * r, 0, 0)
                e.scale = (1.15 * (1 - .6 * r),) * 3
        for i, (E, lv) in enumerate(SH):
            k_ = ease(seg(u, .55 + .10 * i, .72 + .10 * i))
            E.scale = ((.9 + .3 * (i == 1)) * max(.01, k_),) * 3
            E.rotation_euler = (0, .08 * math.sin(lt * 3 + i), i)
        cam((lerp(1.25, -.75, ease(u)), lerp(-.55, -.85, u), lerp(2.45, 1.25, ease(u))), (lerp(.05, -.10, u), 3.2, lerp(1.55, .95, ease(u))), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_belly(S, T):
    """We inspected the pockets and forgot the bellies! Burghi with a stethoscope listens to the round belly of the botanist: from it comes a glug; the botanist looks away and whistles."""
    h = I.lava(look="pre", k=2.3, seed=99, amp=.05, clear=2)
    m = botanist((.50, 1.62, h(.5, 1.6)), -.55, 1.12)
    K.prim("uv_sphere", "by", bpy.data.materials["mc0.190.21"], m.E, loc=(0, -.13, .93), scale=(.245, .19, .225), segments=50, ring_count=30)
    b = I.burghi()
    CH = K.prim("cylinder", "st", I.GOLD(), None, rot=(PI / 2, 0, 0), radius=.062, depth=.03, vertices=40, bevel=.008)
    TU = K.tube("st", [(0, 0, 0)] * 4, .013, A.BLACK(), None)
    I.key(1.35, (0, 1.4, 1.1))

    def anim(t, lt, u):
        s = math.sin(lt * 5)
        gl = math.exp(-((lt * .9) % 1) * 4) * math.sin(lt * 30)
        bu(T, t, lt, b, -.42, 1.20, .85, z=h(-.4, 1.2) + .03, look=(.8, .0 if u < .55 else .3), wide=.9, brow=.7, nod=.10, tilt=.12 + .03 * s, arms=(1.1, 1.62), blink=lt - 1.0)
        m.E.scale = (1.12 * (1 + .025 * gl), 1.12 * (1 + .025 * gl), 1.12)
        m.arm(1, (.33, -.10, .82))
        m.arm(-1, (-.36, -.16, 1.22 + .02 * s))
        m.look(.9, .7, 1 if lt % 2.4 > .12 else .08, .35)
        bpy.context.view_layer.update()
        p = m.E.matrix_world @ Vector((-.06, -.325, .95))
        CH.location, CH.rotation_euler = p, (PI / 2, 0, m.E.rotation_euler.z)
        H = bpy.data.objects["b_head"].matrix_world
        A.pts(TU, [p, p.lerp(H @ Vector((.0, -.38, -.18)), .5) + Vector((0, 0, -.22)), H @ Vector((.10, -.34, -.16)), H @ Vector((.33, -.04, .12))])
        cam((lerp(-.85, .40, ease(u)), lerp(-.95, -.72, u), lerp(1.25, 1.18, u)), (.02, 1.4, lerp(1.05, 1.08, u)), 24, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_safe(S, T):
    """The scientist kept this secret for forty-five years! A black steel safe in the lava; the botanist puts the dome inside, shuts, turns the wheel, finger to the lips; his beard grows down and turns silver, moss covers the safe; suns run by; then he bursts out laughing."""
    I.air("lemon", 1.4)
    h = I.lava(look=None, seed=100, amp=.05, clear=2.2)
    SF = K.empty("sf", (.72, 2.1, h(.7, 2.1)))
    K.prim("cube", "sf", K.pbr("stb", (.035, .060, .045), .35, .8, bump=.1, bscale=20), SF, loc=(0, 0, .62), scale=(.55, .45, .62), size=2, bevel=.05)
    HG_ = K.empty("hg", (-.46, -.46, .62), SF)
    K.prim("cube", "sf", K.pbr("stb2", (.045, .11, .075), .3, .8), HG_, loc=(.46, 0, 0), scale=(.45, .035, .50), size=2, bevel=.03)
    WH = K.empty("wh", (.46, -.075, .0), HG_)
    K.prim("torus", "sf", I.GOLD(), WH, rot=(PI / 2, 0, 0), major_radius=.15, minor_radius=.018, major_segments=50)
    for i in range(3):
        K.tube("sf", [(.15 * math.cos(i * PI / 3), 0, .15 * math.sin(i * PI / 3)), (-.15 * math.cos(i * PI / 3), 0, -.15 * math.sin(i * PI / 3))], .012, I.GOLD(), WH)
    K.prim("cube", "sf", A.BLACK(), SF, loc=(0, -.452, .62), scale=(.43, .004, .48), size=2)
    DO = K.empty("do", (.02, -.50, .25), SF)
    V.lathe("do", [(.20, 0), (.19, .09), (.13, .16), (.045, .185), (0, .19)], A.STEEL(), DO, n=60)
    K.prim("uv_sphere", "do", I.GOLD(), DO, loc=(0, 0, .205), radius=.025, segments=18, ring_count=12)
    m = botanist((-.35, 1.75, h(-.35, 1.75)), .15)
    BE = []
    qr = random.Random(5)
    ms = K.pbr("bsi", (.62, .60, .48), .8, bump=.6, bscale=40)
    for i in range(46):
        a = qr.uniform(-1, 1)
        BE.append((K.tube("be", [(0, 0, 0)] * 4, .026, ms, m.H, [1, 1, .8, .1]), a, qr.uniform(.7, 1.1), qr.uniform(-.04, .04)))
    MS_ = []
    for i in range(80):
        x, y = qr.uniform(-.55, .55), qr.uniform(-.45, .45)
        o = K.prim("ico_sphere", "mo", I.GREEN(), SF, loc=(x, y, 1.24 - .02 * qr.random()), scale=(1, 1, .5), radius=qr.uniform(.05, .11), subdivisions=2)
        MS_.append((o, qr.uniform(0, .6), o.scale.copy()))
    SU = K.prim("uv_sphere", "su", K.pbr("sun_", (1, .66, .16), .5, emit=(1, .52, .07), es=2.0), None, radius=1.3, segments=50, ring_count=30)
    I.key(1.4, (0, 1.8, 1.2))
    sun = next(o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "SUN")
    e0 = sun.data.energy

    def anim(t, lt, u):
        c = ease(seg(u, .04, .20))
        HG_.rotation_euler.z = -1.75 * (1 - c)
        DO.scale = (1, 1, 1) if c < .97 else (1e-4,) * 3
        WH.rotation_euler.y = 9 * ease(seg(u, .20, .36))
        g = ease(seg(u, .36, .86))
        a = (max(0, u - .36) * 11) % 1 if u < .86 else .5
        SU.location = (lerp(-14, 14, a), 36, 10 * math.sin(PI * a) - 2.0)
        sun.data.energy = e0 * (.35 + .9 * math.sin(PI * a)) if u > .36 else e0
        for o, d_, s0 in MS_:
            k = ease(seg(g, d_, d_ + .35))
            o.scale = tuple(max(1e-3, k) * q for q in s0)
        L_ = .10 + .72 * g
        for o, x, r, w in BE:
            y = -.10 - .07 * (1 - x * x)
            A.pts(o, [Vector((x * .11, y, .02)), Vector((x * .13, y - .05, .0 - .30 * L_ * r)), Vector((x * .12 + w, y - .05, -.65 * L_ * r)), Vector((x * .09 + w, y - .02, -L_ * r))])
        lf = u > .90
        s = math.sin(lt * 14)
        m.look(.0 if u > .2 else .6, .0 if not lf else .6, .25 if lf else (1 if lt % 2.3 > .12 else .08), .9 + .1 * s if lf else .05)
        m.H.rotation_euler = (-.25 * lf + .05 * s * lf, 0, .08 * math.sin(lt * 1.3))
        if u < .36:
            m.arm(1, (.45 - .1 * c, -.38, 1.0 + .06 * math.sin(lt * 12) * (u > .2)))
            m.arm(-1, (-.30, -.10, .82))
        else:
            m.arm(1, (.03, -.27, 1.46) if not lf else (.20, -.26, .95 + .02 * s))
            m.arm(-1, (-.30, -.10, .82) if not lf else (-.20, -.26, .95 - .02 * s))
        cam((lerp(-1.05, .55, ease(u)), lerp(-1.15, -.70, u), lerp(1.25, 1.30, u)), (lerp(.20, -.02, u), 1.8, lerp(.95, 1.10, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim
