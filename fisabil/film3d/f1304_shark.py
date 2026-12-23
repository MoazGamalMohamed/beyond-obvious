"""FILM 13, scene 4: the one with the old eye.

Lines: 0 B Ziad, is this shark asleep? | 1 Z no. He is swimming. And this is his top speed... nearly | 2 B I will drink my tea, then I ask for his card | 3 Z his age is written in his eye | 4 B in his eye?! How? |
5 Z the heart of the lens is made before he is born, and then it does not change | 6 B so his eye remembers his birthday! | 7 Z they measured the biggest one. She was about four hundred years old | 8 B four hundred years?! She was born before the train, and before the light bulb! |
9 Z and she only becomes a mother after a hundred and fifty years | 10 B a hundred and fifty years... and her mother says: you are still little!
"""
import math

try:
    import bpy
    import cast as C
    import club as Q
    import hotel as H_
    import kit as K
    import nerves as W
    import numpy as np
    import rain as R
    import space3 as S3
    import tambora as TB
    import sea5 as Z5
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 9, "Nielsen et al., Science 2016")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_asleep)), dict(t0=w(1) - .3, f=live(s_speed)), dict(t0=w(2) - .3, f=live(s_tea)), dict(t0=w(3) - .3, f=live(s_eye)), dict(t0=w(4) - .3, f=live(s_how)), dict(t0=w(5) - .3, f=live(s_core)), dict(t0=w(6) - .3, f=live(s_birthday)),
            dict(t0=w(7) - .3, f=live(s_biggest)), dict(t0=w(8) - .3, f=live(s_before)), dict(t0=w(9) - .3, f=live(s_mother)), dict(t0=w(10) - .3, f=live(s_little))]


def ice(k=1.25, seed=3., floor=True):
    """The sea under the ice: olive green light, a white ceiling with cracks, a dark floor. Returns set(t)."""
    K.world((.040, .070, .030), 1)
    H_.gradient((0, 44, -30), (260, 95), [(0, (.006, .020, .012)), (.35, (.030, .085, .040)), (.62, (.14, .27, .11)), (1, (.62, .72, .34))], 1.)
    ic = K.terrain("ice", K.pbr("ice", (.80, .88, .62), .35, coat=.6, bump=.5, bscale=3, col2=(.42, .66, .46), cscale=.5, sss=.3, emit=(.62, .80, .42), es=.30), (70, 60), 150, lambda x, y: .55 * K.fbm(x * .30 + seed, y * .30, 0, 5) + .9 * max(0, K.ridge(x * .16, y * .16, seed, 3) - 1.35))
    ic.location, ic.rotation_euler = (0, 14, 5.6), (0, 0, 0)
    if floor:
        K.terrain("ifl", K.pbr("ifl", (.075, .085, .045), .95, bump=.6, bscale=10, col2=(.035, .045, .028), cscale=1.), (60, 44), 130, lambda x, y: .7 * min(1, max(0, (math.hypot(x, y + 12) - 2) / 6)) * K.fbm(x * .2, y * .2, seed, 4)).location = (0, 12, 0)
    q = np.random.default_rng(int(seed))
    for i in range(6):
        s = q.uniform(.5, 1.5)
        o = R.rock(None, 1., i, (.60, .72, .48), sub=4)
        o.data.materials[0] = bpy.data.materials["ice"]
        o.location, o.scale = (q.uniform(-9, 9), q.uniform(5, 16), 5.2), (s, s, s * q.uniform(1.0, 2.2))
    K.light("AREA", (0, 1.5, 5.0), 330 * k, (.86, 1, .56), 3.5, (0, .5, 0)).visible_glossy = False
    K.light("AREA", (-2.9, -3.8, 2.8), 210 * k, (1, .84, .56), 1.7, (0, 0, 1.1)).visible_glossy = False
    K.light("AREA", (3.0, 2.6, 1.6), 150 * k, (.35, 1, .62), 1.6, (0, 0, 1.2)).visible_glossy = False
    D = W.Dots(220, (.90, 1, .70), .35, "snw")
    X, r = q.uniform((-6, -1.5, 0), (6, 10, 5), (220, 3)), q.uniform(.005, .015, 220)

    def f(t):
        P = X.copy()
        P[:, 2] = (X[:, 2] - t * .12) % 5
        P[:, 0] += .10 * np.sin(t * .7 + X[:, 1])
        D.set(P, r)
    return f


def s_asleep(S, T):
    """Is this shark asleep? Olive light under a ceiling of ice. A heavy grey body hangs there and does not move; Burghi waves a claw in front of the half shut eye."""
    sn = ice()
    H = Q.Shark((.75, .6, 1.55), 1., -1.15)
    b = Q.burghi()

    def anim(t, lt, u):
        sn(t)
        H.set(t * .35, .15, .85)
        bu(T, t, lt, b, lerp(-2.2, -1.15, ease(seg(u, 0, .4))), -.35, .9, look=(.7, .5), wide=.6, brow=-.4, arms=(.5, 2.2 + .5 * math.sin(lt * 9) * seg(u, .4, .5)), nod=-.05, blink=lt - .9)
        cam((lerp(1.6, -.6, ease(u)), lerp(-5.4, -4.4, u), lerp(1.0, 1.6, u)), (lerp(.4, -.1, u), 0, 1.4), 25, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_speed(S, T):
    """No, he is swimming. And this is his top speed... nearly. A race track for snails: a snail with a number on its back overtakes the shark, then an old crab with a stick; a small brass dial at the bottom does not leave the zero."""
    sn = ice(1.25, 5.)
    H = Q.Shark((-.6, 1.6, 1.35), 1.05, 1.62)
    for y in (-.25, 2.9):
        for i in range(9):
            Q.box((-4 + i, y, .03), (.28, .035, .015), Q.IVORY(), bev=0)
    N = Z5.snail()
    n_ = N["root"] if isinstance(N, dict) else N
    z = Q.ziad((-2.35, .2, 0), .9)

    def anim(t, lt, u):
        sn(t)
        H.set(t * .7, 0, .55)
        H.E.location.x = lerp(-.75, -.30, u)
        Z5.snail_move(N, t, 1., (.4, 0), wide=.4, proud=1.)
        n_.location, n_.rotation_euler = (lerp(-1.7, 2.4, u), .15, .02), (0, 0, PI / 2 - .3)
        zi(T, t, z, (.44, -.30, 1.25, -.5, .3), None, ease(seg(lt, .1, .5)), brows=.6, yaw=.2, blink=lt - .8)
        cam((lerp(-1.2, .5, u), lerp(-5.0, -4.6, u), lerp(1.7, 1.3, u)), (lerp(-.8, .1, u), 0, 1.15), 25, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_tea(S, T):
    """I will drink my tea first. A little table, a pot; he pours, drinks, stirs, nods off; the shark's nose comes into the picture as slowly as a minute hand."""
    sn = ice(1.25, 8.)
    b = Q.burghi()
    Q.table((.42, -.25, 0), .34, .82)
    PT = K.empty("pt", (.52, -.22, .83))
    m = Q.GOLD()
    V.lathe("pt", [(.05, 0), (.105, .03), (.125, .09), (.10, .15), (.04, .17), (.03, .18), (.035, .20), (0, .22)], m, PT, n=50)
    K.tube("pt", [(-.10, 0, .06), (-.17, 0, .10), (-.21, 0, .17)], .018, m, PT, [1.2, .9, .6])
    K.tube("pt", [(.10, 0, .13), (.18, 0, .13), (.18, 0, .05), (.11, 0, .04)], .012, m, PT)
    CP = K.empty("cp", (0, 0, 0))
    V.lathe("cp", [(.028, 0), (.05, .03), (.058, .075), (.054, .075), (.045, .03), (0, .015)], Q.IVORY(), CP, n=40)
    ST = W.Dots(30, (.95, 1, .8), .4, "stm")
    H = Q.Shark((2.9, .7, 1.45), 1., -1.35)

    def anim(t, lt, u):
        sn(t)
        H.set(t * .4, 0, .5)
        H.E.location.x = lerp(3.3, 2.75, u)
        k = ease(seg(u, .25, .45)) * (1 - ease(seg(u, .60, .72)))
        z_ = seg(u, .74, .82)
        bu(T, t, lt, b, -.28, -.1, .35, look=(.5 * (1 - k), -.4 * (1 - k)), wide=.1, brow=.5, nod=lerp(.02, -.18, k) + .30 * z_, arms=(.5, lerp(1.15, 1.95, k)), tilt=.12 * z_, blink=lt - .4 if u < .74 else .09)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_arm.1"].matrix_world @ Vector((0, 0, -.36))
        CP.location = (lerp(.20, -.06, k), lerp(-.42, -.52, k), lerp(.83, 1.10, k))
        CP.rotation_euler = (.75 * k, 0, 0)
        q = (lt * .5 + np.arange(30) / 30) % 1
        ST.set(np.stack([CP.location.x + .05 * np.sin(q * 9 + np.arange(30)), np.full(30, CP.location.y), CP.location.z + .08 + .4 * q], 1), .012 * np.sin(PI * q) + 1e-4)
        cam((lerp(-.5, .5, u), lerp(-3.0, -3.8, u), lerp(1.2, 1.4, u)), (lerp(.05, .75, ease(u)), 0, 1.15), 26, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_eye(S, T):
    """His age is written in his eye. Very near: the grey skin like sandpaper, one milky green eye; in its depth a clock with one hand swings."""
    sn = ice(1.1, 4., False)
    H = Q.Shark((0, 0, 0), 3.4, 1.18)
    GL = K.light("SPOT", (1.0, -3.2, 2.4), 260, (1, .88, .60), .1, (.1, -1.2, 1.4), None, 40)
    GL.visible_glossy = True
    CK = K.empty("ckk", (0, 0, 0))
    K.prim("torus", "ckk", Q.LAMP(1.6), CK, rot=(PI / 2, 0, 0), major_radius=.10, minor_radius=.006, major_segments=60)
    for i in range(12):
        a = 2 * PI * i / 12
        Q.box((.082 * math.sin(a), 0, .082 * math.cos(a)), (.0025, .002, .009), Q.LAMP(1.6), CK, (0, a, 0), 0)
    HD = K.empty("chd", (0, 0, 0), CK)
    Q.box((0, 0, .032), (.0035, .002, .036), Q.LAMP(1.6), HD, bev=0)

    def anim(t, lt, u):
        sn(t)
        H.set(t * .3, 0, lerp(.75, .10, ease(seg(u, .1, .5))))
        H.E.location = (-.2, 1.5, 1.1)
        bpy.context.view_layer.update()
        p = H.eye[0][0].matrix_world.translation
        if (H.eye[1][0].matrix_world.translation - bpy.context.scene.camera.location).length < (p - bpy.context.scene.camera.location).length:
            p = H.eye[1][0].matrix_world.translation
        c = Vector((p.x + lerp(.9, .35, u), p.y - lerp(3.0, 1.55, ease(u)), p.z + lerp(.35, .12, u)))
        d = (c - p).normalized()
        g = ease(seg(u, .45, .75))
        CK.location = p + d * .24
        CK.rotation_euler = ((-d).to_track_quat("Y", "Z")).to_euler()
        CK.scale = (max(1e-3, .85 * g),) * 3
        HD.rotation_euler.y = -lt * 2.6
        cam(tuple(c), tuple(p), 30, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_how(S, T):
    """In his eye?! How? He pulls his own eye out to the front like a telescope and looks into it from outside."""
    sn = ice(1.25, 9.)
    b = Q.burghi()
    M = K.empty("mir", (.48, -.62, 1.12))
    K.prim("torus", "mir", Q.GOLD(), M, rot=(PI / 2, 0, 0), scale=(.8, 1, 1), major_radius=.20, minor_radius=.018, major_segments=60)
    K.prim("cylinder", "mir", Q.mat("mrr", (.85, .9, .8), .02, 1.), M, rot=(PI / 2, 0, 0), scale=(.8, 1, 1), radius=.195, depth=.01, vertices=60)
    K.prim("cylinder", "mir", Q.GOLD(), M, loc=(0, 0, -.32), radius=.015, depth=.25, vertices=20)
    E = bpy.data.objects["b_eye.1"]
    y0 = E.location.y

    def anim(t, lt, u):
        sn(t)
        k = ease(seg(u, .18, .42)) * (1 - ease(seg(u, .86, .98)))
        bu(T, t, lt, b, -.12, .1, .25, look=(lerp(.1, .9, k), -.1), wide=1., brow=-.5, arms=(.6, 1.9), yaw=.15 * math.sin(lt * 2), blink=lt - .3)
        E.location.y = y0 - .30 * k
        M.rotation_euler = (.1, 0, 2.6 + .08 * math.sin(lt * 4))
        cam((lerp(-1.5, -.6, u), lerp(-2.4, -2.2, u), lerp(1.4, 1.25, u)), (.06, -.1, 1.17), 26, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_core(S, T):
    """The heart of the lens is made before he is born, and never changes. The eye opens in the dark like a lamp of many glass bowls, one in the other; the bowls fly apart; in the middle remains a small golden pearl, and in it, curled up, an unborn shark."""
    K.world((.010, .030, .016), 1)
    H_.gradient((0, 30, -20), (180, 60), [(0, (.003, .012, .007)), (.5, (.012, .055, .028)), (1, (.03, .12, .06))], 1.)
    Q.lights(.9, (0, 0, 1.3))
    SH = []
    n, m = 70, 30
    for i in range(6):
        r = .30 + .15 * i
        for s in (-1, 1):
            v = []
            for j in range(m):
                p = lerp(.03, PI / 2, j / (m - 1))
                for q in range(n):
                    a = 2 * PI * q / n
                    v.append((s * r * math.cos(p) * .8, r * math.sin(p) * math.cos(a), r * math.sin(p) * math.sin(a)))
            o = K.mesh("bw", v, [(j * n + q, j * n + (q + 1) % n, (j + 1) * n + (q + 1) % n, (j + 1) * n + q) for j in range(m - 1) for q in range(n)], Q.mat("bwl%d" % i, (.30, .80, .50), .06, coat=1., alpha=.16, emit=(.10, .60, .30), es=.12), None, True, (0, 0, 1.3))
            SH.append((o, s, i))
    PR = K.prim("uv_sphere", "prl", Q.mat("prl", (1, .66, .20), .2, coat=1., alpha=.45, emit=(1, .50, .08), es=.7), None, loc=(0, 0, 1.3), radius=.20, segments=60, ring_count=40)
    BY = Q.Shark((0, 0, 1.3), .075, 1.3)
    K.light("POINT", (0, -.6, 1.6), 9, (1, .72, .3), .1).visible_glossy = False

    def anim(t, lt, u):
        for o, s, i in SH:
            k = ease(seg(u, .10 + .07 * (5 - i), .40 + .07 * (5 - i)))
            o.location.x = s * k * (.45 + .30 * i)
            o.rotation_euler = (lt * .3, 0, s * .25 * k)
        BY.set(t * 1.5, .9 + .1 * math.sin(lt * 2), .9)
        BY.E.location = (0, .02, 1.3 + .01 * math.sin(lt * 2))
        PR.scale = (1 + .02 * math.sin(lt * 3),) * 3
        cam((lerp(1.6, -.5, ease(u)), lerp(-3.8, -1.9, ease(seg(u, .1, .95))), lerp(1.8, 1.35, u)), (0, 0, 1.3), 26, roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_birthday(S, T):
    """So his eye remembers his birthday! Burghi puts a paper hat on the shark's nose; the old one squints at it, goes on."""
    sn = ice(1.05, 6.)
    H = Q.Shark((.95, .55, 1.25), 1.05, -.55)
    b = Q.burghi()
    P = K.empty("pth", (0, 0, 0))
    K.prim("cone", "pth", Q.mat("ph1", (.90, .42, .03), .6), P, loc=(0, 0, .16), radius1=.12, radius2=.004, depth=.32, vertices=50)
    for i in range(5):
        K.prim("uv_sphere", "pth", Q.mat("ph2", (.02, .34, .22), .5), P, loc=(.085 * (1 - i / 6) * math.cos(i * 2.2), .085 * (1 - i / 6) * math.sin(i * 2.2), .05 + .05 * i), radius=.02, segments=14, ring_count=10)
    K.prim("uv_sphere", "pth", Q.mat("ph3", (.95, .80, .3), .8), P, loc=(0, 0, .33), radius=.035, segments=20, ring_count=14)
    CF = W.Dots(90, (1, .62, .10), .4, "cft")
    X = np.random.default_rng(4).uniform((-1.8, -.8, 0), (2.2, 1.2, 3.2), (90, 3))

    def anim(t, lt, u):
        sn(t)
        H.set(t * .5, .1, lerp(.2, .8, seg(u, .75, .8)), look=.4)
        bpy.context.view_layer.update()
        k = ease(seg(u, .2, .5))
        tip = H.E.matrix_world @ Vector((0, -1.28, .24))
        P.location = Vector((-.55, -.55, 1.75)).lerp(tip, k)
        P.rotation_euler = (.35 * k, .1 * math.sin(lt * 4), 0)
        bu(T, t, lt, b, -.85, -.35, .7, look=(.7, .2), wide=.6, brow=.9, arms=(1.8 + .3 * math.sin(lt * 8), lerp(2.4, 1.7, k)), tilt=.07 * math.sin(lt * 8), blink=lt - .9)
        Y = X.copy()
        Y[:, 2] = (X[:, 2] - lt * .8) % 3.2
        CF.set(Y, .014 * seg(u, .35, .5) + 1e-4)
        cam((lerp(-1.3, .2, u), lerp(-4.0, -3.7, u), lerp(1.7, 1.45, u)), (.15, 0, 1.28), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_biggest(S, T):
    """They measured the biggest one: about four hundred years old. Ziad beside a shark of five metres; under her a golden ruler, century by century a lamp goes on: one, two, three, four."""
    sn = ice(.8, 2.)
    H = Q.Shark((.2, 2.1, 1.75), 1.55, -PI / 2)
    z = Q.ziad((-1.9, -.1, 0), .7)
    Q.box((.55, .35, .30), (2.1, .05, .035), Q.GOLD())
    LP = []
    for i in range(5):
        x = -1.5 + 1.02 * i
        Q.box((x, .32, .38), (.012, .03, .08), Q.GOLD())
        if i:
            LP.append((K.prim("uv_sphere", "lp", K.pbr("lp%d" % i, (1, .8, .4), .3, emit=(1, .56, .14), es=0), None, loc=(x, .30, .56), radius=.10, segments=36, ring_count=24), K.light("POINT", (x, 0, .62), 0, (1, .6, .2), .1)))
    n = V.digits("400", Q.NUM(), .55, .06, .01, None, (2.35, .1, .85))

    def anim(t, lt, u):
        sn(t)
        H.set(t * .6, 0, .5)
        for i, (o, l) in enumerate(LP):
            k = ease(seg(u, .30 + .11 * i, .36 + .11 * i))
            o.active_material.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 3.2 * k
            l.data.energy = 26 * k
        n.scale = (max(1e-3, ease(seg(u, .70, .80))),) * 3
        zi(T, t, z, (.46, -.30, 1.34, -.7, .3), None, ease(seg(lt, .1, .5)), brows=.6, yaw=.3, pitch=-.03, blink=lt - .9)
        cam((lerp(-1.6, .5, ease(u)), lerp(-4.8, -5.8, u), lerp(1.2, 1.7, u)), (lerp(-.7, .35, ease(u)), .5, 1.25), 25, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_before(S, T):
    """Born before the train, before the light bulb! A brass steam engine and a glowing lamp hang above him from strings like toys; both sink down, small, beside a cradle in which something grey with fins lies. Burghi rocks it."""
    sn = ice(1.25, 7.)
    b = Q.burghi()
    CR = K.empty("crd", (.55, -.15, .32))
    wd = Q.mat("crw", (.30, .12, .035), .6, bump=.4, bscale=10)
    n = 26
    v = [(x, .30 * math.sin(a) * (1 - .1 * abs(x)), -.30 * math.cos(a)) for x in (-.52, .52) for a in np.linspace(-1.5, 1.5, n)]
    K.mesh("crd", v, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], wd, CR).modifiers.new("t", "SOLIDIFY").thickness = .03
    for x in (-.52, .52):
        K.prim("cylinder", "crd", wd, CR, loc=(x, 0, .0), rot=(0, PI / 2, 0), radius=.315, depth=.03, vertices=50)
    SB = Q.Shark((.55, -.15, .40), .20, 1.35)
    TR = K.empty("trn", (0, 0, 0))
    bk, rd = Q.mat("trb", (.03, .10, .07), .4, coat=.5), Q.mat("trr", (.55, .10, .02), .5)
    K.prim("cylinder", "trn", bk, TR, loc=(-.08, 0, .13), rot=(0, PI / 2, 0), radius=.085, depth=.34, vertices=40, bevel=.01)
    Q.box((.16, 0, .16), (.075, .095, .12), rd, TR)
    K.prim("cylinder", "trn", Q.GOLD(), TR, loc=(-.18, 0, .25), radius=.028, depth=.12, vertices=24)
    K.prim("uv_sphere", "trn", Q.GOLD(), TR, loc=(-.03, 0, .22), radius=.035, segments=20, ring_count=14)
    for x in (-.18, -.03, .15):
        for y in (-.10, .10):
            K.prim("torus", "trn", Q.GOLD(), TR, loc=(x, y, .035), rot=(PI / 2, 0, 0), major_radius=.05, minor_radius=.013, major_segments=30)
    BL = K.empty("blb", (0, 0, 0))
    V.lathe("blb", [(.0, -.16), (.07, -.145), (.105, -.08), (.10, -.02), (.055, .06), (.045, .10)], K.pbr("blg", (1, .9, .6), .05, coat=1., alpha=.35, emit=(1, .60, .18), es=1.2), BL, n=50)
    K.prim("cylinder", "blb", Q.GOLD(), BL, loc=(0, 0, .13), radius=.046, depth=.09, vertices=30)
    K.tube("blb", [(-.03, 0, .08), (-.03, 0, -.03), (0, 0, .0), (.03, 0, -.03), (.03, 0, .08)], .004, Q.LAMP(9.), BL)
    BLL = K.light("POINT", (0, -.1, -.05), 14, (1, .66, .28), .08, None, BL)
    ST = [K.prim("cylinder", "str", Q.GOLD(), None, radius=.004, depth=3., vertices=8) for _ in range(2)]

    def anim(t, lt, u):
        sn(t)
        r = .22 * math.sin(lt * 3.2)
        CR.rotation_euler = (r, 0, 0)
        SB.set(t, .2, .8)
        SB.E.rotation_euler = (0, r, 1.35)
        z1, z2 = lerp(3.4, 1.75, ease(seg(u, .25, .5))), lerp(3.4, 1.95, ease(seg(u, .55, .8)))
        TR.location, TR.rotation_euler = (.45, .25, z1), (0, .1 * math.sin(lt * 2), .3)
        BL.location, BL.rotation_euler = (1.15, .15, z2), (0, .14 * math.sin(lt * 2.3), 0)
        ST[0].location, ST[1].location = (.45, .25, z1 + 1.7), (1.15, .15, z2 + 1.6)
        bu(T, t, lt, b, -.45, -.1, .5, look=(.6, lerp(-.7, .7, seg(u, .3, .45))), wide=.8, brow=-.3, nod=lerp(.15, -.05, seg(u, .3, .45)), arms=(.6, 1.0 + .25 * math.sin(lt * 3.2)), blink=lt - .8)
        cam((lerp(-.9, .6, u), lerp(-3.4, -3.9, u), lerp(1.0, 1.4, u)), (.32, 0, lerp(.95, 1.2, u)), 26, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_mother(S, T):
    """And she only becomes a mother after a hundred and fifty years. A door frame with pencil marks for each birthday; Ziad draws another line: the young lady shark measures herself, on tiptoe of her tail, still below the line."""
    sn = ice(1.25, 11.)
    z = Q.ziad((-.85, .1, 0), .55)
    Q.box((.95, .5, 1.5), (.10, .06, 1.5), Q.mat("dfr", (.42, .19, .06), .6, bump=.3, bscale=10))
    for i in range(16):
        Q.box((.95, .43, .25 + i * .155), (.09 if i % 5 == 0 else .05, .004, .006), Q.IVORY(), bev=0)
    H = Q.Shark((.42, .35, 1.0), .48, 0)
    LN = Q.box((.60, .36, 2.36), (.42, .02, .02), Q.GOLD())
    P = K.prim("cylinder", "pn", Q.mat("pnc", (.90, .42, .03), .5), None, radius=.012, depth=.22, vertices=12)

    def anim(t, lt, u):
        sn(t)
        k = ease(seg(u, .35, .8))
        H.set(t * 1.6, 0, .2)
        H.E.location = (.42, .25, lerp(.95, 1.18, k) + .03 * math.sin(lt * 5) * k)
        H.E.rotation_euler = (-PI / 2 + .02, 0, .15 * math.sin(lt * 1.4))
        LN.scale.x = lerp(.02, .42, ease(seg(u, .15, .4)))
        zi(T, t, z, (.46, -.32, 1.62, -1.1, .5), None, ease(seg(lt, .0, .5)), brows=.5, yaw=.35, pitch=-.05, blink=lt - 1.)
        P.location, P.rotation_euler = (-.12 + .03 * math.sin(lt * 5), -.10, 1.72), (.3, -.6, 0)
        cam((lerp(.9, -.3, u), lerp(-3.9, -3.5, u), lerp(1.1, 1.5, u)), (.10, 0, 1.36), 26, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_little(S, T):
    """And her mother says: you are still little! Burghi as the mother, a headscarf over the tall hat, wags a claw up at a shark as long as a bus, who lowers her eyes and is ashamed."""
    sn = ice(1.25, 12.)
    H = Q.Shark((1.25, 1.2, 1.75), 1.55, -.62)
    b = Q.burghi()
    sc = Q.mat("hsc", (.90, .45, .04), .85, bump=.4, bscale=40)
    HD = bpy.data.objects["b_head"]
    for o in [o for o in bpy.data.objects if o.parent and o.parent.name.startswith("dhat")]:
        o.hide_render = True
    n, m = 70, 34
    v = []
    for j in range(m):
        p = lerp(.02, 2.35, j / (m - 1))
        for i in range(n):
            a = lerp(-2.25, 2.25, i / (n - 1))                          # open in front
            r = .405 + .012 * math.sin(a * 11) * seg(p, .8, 1.6)
            v.append((r * math.sin(p) * math.sin(a), r * .98 * math.sin(p) * math.cos(a) + .01, .13 + r * .94 * math.cos(p)))
    K.mesh("hsc", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], sc, HD).modifiers.new("t", "SOLIDIFY").thickness = .014
    for s_ in (-1, 1):
        K.tube("hsc", [(0, -.30, -.17), (s_ * .10, -.36, -.18), (s_ * .16, -.36, -.27)], .035, sc, HD, [.8, 1.3, .4])

    def anim(t, lt, u):
        sn(t)
        k = seg(u, .45, .6)
        H.set(t * .6, .1, lerp(.2, .8, k), look=-.3 * k, jaw=k)
        H.E.location.z = lerp(1.80, 1.62, k)
        bu(T, t, lt, b, -.95, -.55, .6, look=(.7, .6), wide=.3, brow=-.9, nod=-.10, arms=(1.2, 2.3 + .35 * math.sin(lt * 10) * k), tilt=.06 * math.sin(lt * 10) * k, blink=lt - .8)
        cam((lerp(-1.8, -.4, u), lerp(-4.4, -4.9, u), lerp(1.0, 1.5, u)), (lerp(-.3, .15, u), 0, 1.40), 25, roll=lerp(.05, -.05, u))
        return {}
    return anim
