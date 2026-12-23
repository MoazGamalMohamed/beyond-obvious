"""FILM 20, scene 8: the electricity department.

Lines: 0 B I smell something burning | 1 Z touch nothing! This is the electricity department | 2 B and where are the wires? | 3 Z no wires here: grains of ice bump into one another | 4 B like my socks on the carpet! | 5 Z yes, so in the cloud there is plus and minus... then... (a crack that splits the picture) |
6 B I saw my bones! And I have no bones! | 7 Z this thread is hotter than the face of the sun! | 8 B and what is this screaming? | 9 Z air that got hot all at once, so it burst: this is thunder! | 10 B I thought it was the manager!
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
SOURCES = [(3, 3, "NOAA NSSL"), (5, 5, "NOAA NSSL"), (7, 7, "National Weather Service"), (9, 9, "NOAA NSSL")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_smell)), dict(t0=w(1) - .3, f=live(s_touch)), dict(t0=w(2) - .3, f=live(s_wires)), dict(t0=w(3) - .3, f=live(s_bump)), dict(t0=w(4) - .3, f=live(s_socks)), dict(t0=w(5) - .3, f=live(s_plus)), dict(t0=e(5) + .1, f=live(s_crack)),
            dict(t0=w(6) - .3, f=live(s_bones)), dict(t0=w(7) - .3, f=live(s_hot)), dict(t0=w(8) - .3, f=live(s_scream)), dict(t0=w(9) - .3, f=live(s_burst)), dict(t0=w(10) - .3, f=live(s_manager))]


def power(seed=1, k=1.2, front=None, flat=2.6):
    """The power hall: dark clouds, two rows of brass spheres on glass legs with small blue light in them."""
    A.air("volt", k)
    I.floor("dark", 80 + seed, flat=flat)
    I.bank([(-4.6, 5.6, 1.6, 2.2), (4.8, 5.8, 1.6, 2.3), (0, 8, 2.6, 2.8), (-6.8, 3.6, 1., 1.8), (7., 3.4, 1., 1.8), (-3., 8.5, 4.4, 2.2), (3.2, 8.4, 4.6, 2.2)], "dark", seed)
    TB_ = []
    for s in (-1, 1):
        for i in range(2):
            E = K.empty("tes", (s * (2.5 + .8 * i), 3.0 + 1.9 * i, 0))
            V.lathe("te", [(.30, 0), (.31, .08), (.12, .14), (.10, 1.5), (.14, 1.6)], K.pbr("t_tg", (.10, .34, .26), .08, coat=1.), E, n=50)
            for j in range(5):
                K.prim("torus", "te", I.GOLD(), E, loc=(0, 0, .3 + .25 * j), major_radius=.125, minor_radius=.022, major_segments=40)
            K.prim("uv_sphere", "te", I.GOLD(), E, loc=(0, 0, 1.95), radius=.40, segments=60, ring_count=36)
            TB_.append(Vector((s * (2.5 + .8 * i), 3.0 + 1.9 * i, 1.95)))
    return TB_


def sparks(TB_, seed=1):
    """Small flashes between the spheres. f(t)."""
    B = [I.Bolt(TB_[0] + Vector((.4, 0, .1)), TB_[2] + Vector((-.4, 0, .1)), seed + 1, .012, .10, 11, 3, watt=120), I.Bolt(TB_[1] + Vector((.4, 0, .1)), TB_[3] + Vector((-.4, 0, .1)), seed + 2, .014, .10, 11, 3, watt=120)]

    def f(t, k=1.):
        for i, b in enumerate(B):
            b.on(k * V.zap((t + .6 * i) % 1.7, [.3, .55]))
    return f


def s_smell(S, T):
    """I smell something burning. The cage door opens a hand wide, warm lamp in the dark hall; Burghi's head comes in first, sniffing, a small smoke rises from the button of his own hat."""
    TB_ = power(1, 1.25)
    SP = sparks(TB_)
    b = I.burghi()
    SM = W.Dots(420, (.22, .24, .17), .08, "sm")
    q = np.random.default_rng(3).random((420, 4))
    GL = K.light("POINT", (0, 0, 0), 2., (1, .36, .05), .03)
    I.key(1.1, (0, .6, 1.1))

    def anim(t, lt, u):
        SP(lt)
        s = math.sin(lt * 6)
        x = lerp(-1.3, -.05, ease(seg(u, 0, .45)))
        bu(T, t, lt, b, x, .70, .45 - .5 * seg(u, .3, .6), z=.03, look=(.7 * math.sin(lt * 2.4), .1 + .6 * seg(u, .7, .8)), wide=.6 + .5 * seg(u, .7, .8), brow=-.4, nod=-.10 + .05 * s, tilt=.14 * math.sin(lt * 2), arms=(.7, .9 + .2 * s), blink=lt - 1.2)
        bpy.context.view_layer.update()
        p = bpy.data.objects["phat"].matrix_world @ Vector((0, 0, .21))
        GL.location = p + Vector((0, -.04, .02))
        g = (q[:, 0] + lt * .55) % 1
        SM.set(np.column_stack([p.x + .10 * np.sin(g * 7 + lt * 2) * g + (q[:, 1] - .5) * (.02 + .16 * g), p.y + (q[:, 2] - .5) * (.02 + .16 * g), p.z + .85 * g]), (.004 + .022 * g) * (1 - g) * (.4 + q[:, 3]) + 1e-5)
        cam((lerp(1.0, -.3, ease(u)), lerp(-1.95, -1.6, u), lerp(1.0, 1.25, u)), (lerp(-.4, -.02, ease(u)), .8, lerp(1.12, 1.25, u)), 24, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_touch(S, T):
    """Touch nothing! Ziad jumps in, holds Burghi's claw back a finger's breadth before a brass sphere; all his hair stands on end."""
    TB_ = power(2, 1.25)
    SP = sparks(TB_)
    b = I.burghi()
    z = I.ziad((-.10, .95, 0), .30)
    E = K.empty("sp", (1.02, .55, 0))
    V.lathe("te", [(.24, 0), (.25, .06), (.09, .12), (.08, .95), (.12, 1.02)], K.pbr("t_tg", (.10, .34, .26), .08, coat=1.), E, n=50)
    K.prim("uv_sphere", "te", I.GOLD(), E, loc=(0, 0, 1.28), radius=.32, segments=60, ring_count=36)
    SB = [I.Bolt((.72, .50, 1.30), (.40, .30, 1.10), 5 + i, .006, .16, 8, 2, watt=26) for i in range(2)]
    HR = [K.tube("hr", [(0, 0, 0)] * 3, .006, A.BLACK(), None, [1, .8, .2]) for _ in range(26)]
    I.key(1.2, (.1, .6, 1.3))

    def anim(t, lt, u):
        SP(lt)
        k = ease(seg(u, .04, .18))
        s = math.sin(lt * 2.6)
        bu(T, t, lt, b, .32, .12, .60, z=.03, look=(.7, .0 + .5 * seg(u, .4, .5)), wide=.9, brow=-.5, tilt=.05 * s, arms=(.8, 1.55), blink=lt - 1.0)
        bpy.context.view_layer.update()
        hd = bpy.data.objects["b_hand.1"].matrix_world.translation
        zi(T, t, z, A.grip(z, hd + Vector((-.06, .10, .05)), -.8, .9), (-.40, -.26, 1.42 + .05 * s, -1.3, .2), k, yaw=.45 - .55 * seg(u, .45, .55), pitch=.10, brows=.9, blink=lt - 1.8, lean=.06)
        for i, B in enumerate(SB):
            B.on(.8 * V.zap((lt + .37 * i) % .9, [.2]))
        m = z.matrix_world @ z.pose.bones["FK-Head"].matrix
        c = m.translation + Vector((0, .02, .17))
        up = seg(u, .05, .3)
        for i, o in enumerate(HR):
            a, el = i * 2.4, .35 + 1.1 * ((i * .618) % 1)
            d = Vector((math.cos(a) * math.cos(el), math.sin(a) * math.cos(el) * .9, math.sin(el)))
            p0 = c + d * .085
            L = .17 * up * (1 + .1 * math.sin(lt * 13 + i))
            A.pts(o, [p0, p0 + d * L * .5, p0 + d * L + Vector((.012 * math.sin(lt * 17 + i), 0, .01))])
        cam((lerp(-.9, .45, ease(u)), lerp(-1.9, -1.6, u), lerp(1.55, 1.40, u)), (.22, .6, lerp(1.25, 1.32, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_wires(S, T):
    """Where are the wires? Burghi lies on his back on a mechanic's board and pushes himself through under the floor of cloud with a torch; the beam finds only billows, and a pair of lost slippers."""
    A.air("volt", 1.1)
    I.bank([(-1.6 + .55 * i, 1.6 + .3 * (i % 2), 1.28 + .08 * (i % 3), .50) for i in range(8)] + [(-1.7 + .55 * i, .6 + .3 * (i % 2), 1.42 + .08 * (i % 3), .46) for i in range(8)], "dark", 3)
    I.floor("dark", 83, flat=2.4)
    b = I.burghi()
    BD = K.empty("bd", (0, 0, 0))
    K.prim("cube", "bd", A.WOOD(), BD, loc=(0, 0, .10), scale=(.75, .26, .02), size=2, bevel=.02)
    for x in (-.6, .6):
        for y in (-.2, .2):
            K.prim("cylinder", "bd", A.BLACK(), BD, loc=(x, y, .045), rot=(PI / 2, 0, 0), radius=.045, depth=.04, vertices=24)
    TO = K.empty("to", (0, 0, 0))
    V.lathe("to", [(0, 0), (.028, 0), (.028, .16), (.048, .20), (.048, .24), (0, .235)], I.GOLD(), TO, n=30)
    l = K.light("SPOT", (0, 0, .25), 220, (1, .84, .50), .05, None, TO, angle=34, blend=.4)
    l.rotation_euler = (PI, 0, 0)
    SL = []
    for i in range(2):
        s = K.empty("sl", (.55 + .16 * i, .70, 1.02))
        K.prim("uv_sphere", "sl", I.RED(), s, scale=(.055, .125, .022), segments=30, ring_count=16)
        K.prim("uv_sphere", "sl", I.SAFF(), s, loc=(0, -.05, .025), scale=(.052, .065, .035), segments=30, ring_count=16)
        s.rotation_euler = (PI, 0, .3 * i)
        SL.append(s)
    I.key(.8, (0, .3, .6))

    def anim(t, lt, u):
        x = lerp(-1.5, .10, ease(seg(u, 0, .45))) + .05 * math.sin(lt * 4)
        s = math.sin(lt * 2.4)
        BD.location = (x, .35, 0)
        b.location, b.rotation_euler = (x - .62, .35, .40), (0, PI / 2 - .12, 0)
        b.rotation_euler = (-.25, PI / 2 - .10, 0)
        C.act(t, T.amp(t, "B"), look=(-.5, .2 + .4 * s), wide=.8, brow=-.3, yaw=-.55, tilt=.1 * s, arms=(1.3 + .2 * s, 1.0), blink=lt - 1.3)
        bpy.context.view_layer.update()
        hd = bpy.data.objects["b_hand.-1"].matrix_world.translation
        TO.location = hd
        TO.rotation_euler = (.5 * math.sin(lt * 1.3) - .1, .55 * math.sin(lt * 1.9) + .1, 0)
        cam((lerp(1.1, .1, ease(u)), lerp(-2.0, -1.7, u), lerp(.42, .58, u)), (lerp(-.3, .12, u), .45, lerp(.62, .72, u)), 23, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_bump(S, T):
    """No wires here: grains of ice bump into one another. Around Ziad a swarm of glass and white grains; small ones go up, heavy ones come down, and at every knock a blue spark; he catches two and knocks them together before his face."""
    TB_ = power(4, 1.2)
    z = I.ziad((0, 1.0, 0), .0)
    q = random.Random(4)
    UP = [(I.stone((0, 0, 0), .030, i, None, I.ICE(), .3, 3), q.uniform(-1.7, 1.7), q.uniform(.0, 2.6), q.random()) for i in range(60)]
    DN = [(I.stone((0, 0, 0), .070, 70 + i, None, I.FROST(), .25, 3), q.uniform(-1.7, 1.7), q.uniform(.0, 2.6), q.random()) for i in range(30)]
    SK = W.Dots(70, (.35, .85, 1), 5., "sk")
    P_ = np.random.default_rng(5).uniform([-1.7, .0, .3], [1.7, 2.4, 2.8], (70, 3))
    pk = np.random.default_rng(6).random(70)
    A2 = [I.stone((0, 0, 0), .075, 90 + i, None, (I.ICE(), I.FROST())[i], .25, 4) for i in range(2)]
    BB = I.Bolt((-.07, 0, 0), (.07, 0, 0), 9, .008, .2, 7, 2, watt=20)
    HB = K.empty("hb", (0, 0, 0))
    for o in BB.O + [BB.l]:
        o.parent = HB
    I.key(1.25, (0, .9, 1.4))

    def anim(t, lt, u):
        for L, v in ((UP, 1.), (DN, -1.3)):
            for o, x, y, p in L:
                zz = (p * 3 + lt * v) % 3
                if abs(x) < .45 and y < 1.3:
                    x = math.copysign(.55, x)
                o.location = (x + .06 * math.sin(lt * 4 + p * 20), y, zz + .05)
                o.rotation_euler = (lt * 3 + p * 6, lt * 2, 0)
        c = (pk + lt * 1.3) % 1
        SK.set(P_, .030 * np.exp(-c * 14) + 1e-5)
        s = math.sin(lt * 2.4)
        hit = [.52, .68, .84]
        g = min(abs(u - h) for h in hit)
        on = ease(seg(u, .28, .42))
        d = lerp(.17, .075, math.exp(-(g / .022) ** 2))
        ct = Vector((0, .50, 1.42))
        for i, o in enumerate(A2):
            o.location = ct + Vector(((-1) ** i * -d, 0, 0))
            o.scale = (on + 1e-4,) * 3
        HB.location = ct + Vector((0, -.04, 0))
        BB.on(1.2 * math.exp(-(g / .016) ** 2) * on)
        zi(T, t, z, A.grip(z, ct + Vector((d + .07, .02, -.02)), -.8, .9), A.grip(z, ct + Vector((-d - .07, .02, -.02)), -.8, .9), ease(seg(u, .12, .30)), yaw=.25 * math.sin(lt * 1.4) * (1 - on), pitch=.10 * on, brows=.6, blink=lt - 1.1)
        cam((lerp(-1.0, .35, ease(u)), lerp(-1.8, -1.30, u), lerp(1.35, 1.48, u)), (0, .8, lerp(1.35, 1.42, u)), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_socks(S, T):
    """Like my socks on the carpet! Burghi skates in one long woollen sock on his wheel over a red carpet, back and forth, sparks fly, his hat stands off his head by a hand; he touches the bell: snap."""
    TB_ = power(5, 1.25)
    SP = sparks(TB_)
    K.prim("cube", "cp", I.CARP(), None, loc=(0, .9, .02), scale=(1.9, .62, .02), size=2, bevel=.015)
    for s in (-1, 1):
        for i in range(24):
            K.tube("fg", [(s * 1.9, .32 + .05 * i, .03), (s * 2.0, .32 + .05 * i, .01)], .010, I.GOLD())
    b = I.burghi()
    SO = V.lathe("so", [(0, -.02), (.20, .0), (.215, .10), (.20, .20), (.12, .30), (.10, .42)], mat("t_sk", (.80, .42, .03), .95, bump=.8, bscale=60), b, n=50, sx=.62)
    for z_ in (.08, .22, .36):
        K.prim("torus", "so", I.RED(), b, loc=(0, 0, z_), scale=(.62, 1, 1), major_radius={.08: .215, .22: .19, .36: .11}[z_], minor_radius=.016, major_segments=40)
    BL = I.bell(None, (1.02, .55, .80), 1.3)
    K.prim("cylinder", "bs", I.GOLD(), None, loc=(1.02, .55, .40), radius=.03, depth=.80, vertices=24)
    SK = W.Dots(60, (.35, .85, 1), 5., "sk")
    q = np.random.default_rng(4).random((60, 4))
    BB = I.Bolt((.62, .50, 1.05), (1.02, .55, 1.0), 9, .008, .2, 9, 3, watt=70)
    I.key(1.25, (0, .8, 1.))

    def anim(t, lt, u):
        SP(lt)
        x = .85 * math.sin(lt * 4.2) * (1 - seg(u, .62, .74)) + .22 * seg(u, .62, .74)
        v = math.cos(lt * 4.2) * (1 - seg(u, .62, .74))
        z_ = seg(u, .1, .6)
        sn = math.exp(-((u - .82) / .03) ** 2)
        bu(T, t, lt, b, x, .85, .25 * v, z=.05 + .10 * sn, look=(.6 * v, 0), wide=.7 + .7 * sn, brow=1. - 2 * (u > .82), tilt=-.20 * v, arms=(1.2 - .4 * v, 1.2 + .4 * v + .25 * seg(u, .7, .8)), blink=lt - 1.4)
        bpy.data.objects["phat"].location.z = .405 + .20 * z_ * (1 + .1 * math.sin(lt * 23))
        g = (q[:, 0] + lt * 2.2) % 1
        SK.set(np.column_stack([x + (q[:, 1] - .5) * (.3 + .8 * g), .75 + (q[:, 2] - .5) * .5, .05 + .7 * g * (1 - .7 * g)]), .012 * (1 - g) * abs(v) * (.3 + q[:, 3]) + 1e-5)
        BB.on(1.6 * sn)
        cam((lerp(-1.1, .55, ease(u)), lerp(-2.3, -2.0, u), lerp(.75, 1.05, u)), (lerp(0, .25, u), .8, lerp(.90, 1.0, u)), 23, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_plus(S, T):
    """So in the cloud there is plus and minus... then... The hall cut open: at the top amber plus lamps by the hundred, at the bottom green minus lamps; Ziad small between them lifts a finger, whispers; everything holds its breath, the lamps come closer."""
    A.air("volt", 1.1)
    SH = I.Shaft("dark", r=6.4, seed=86, front=-9, n=110, span=18)
    z = I.ziad((0, .8, 0), .0)
    I.puff((0, .85, -.58), (1.0, .85, .58), "dark", None, 2)
    PM = [K.pbr("t_pl", (.9, .30, .02), .5, emit=(1, .28, .01), es=.8), K.pbr("t_mi", (.05, .55, .22), .5, emit=(.05, .75, .24), es=.7)]
    q = random.Random(8)
    L = []
    for i in range(110):
        up = i % 2 == 0
        E = K.empty("pm", (0, 0, 0))
        K.prim("cube", "pm", PM[0 if up else 1], E, scale=(.085, .022, .022), size=2, bevel=.012)
        if up:
            K.prim("cube", "pm", PM[0], E, scale=(.022, .022, .085), size=2, bevel=.012)
        x, y = q.uniform(-3.2, 3.2), q.uniform(1.2, 4.2)
        L.append((E, x, y, q.uniform(2.9, 4.6) if up else q.uniform(-1.7, .25), up, q.random()))
    I.key(1.1, (0, .7, 1.4))

    def anim(t, lt, u):
        SH.set(0)
        k = seg(u, .35, 1)
        for E, x, y, zz, up, p in L:
            tr = .02 * k * math.sin(lt * 40 + p * 50)
            E.location = (x * (1 - .25 * k) + tr, y, zz + (-.55 if up else .45) * k + .05 * math.sin(lt * 2 + p * 9))
            E.rotation_euler = (0, .25 * math.sin(lt * 1.5 + p * 9), 0)
        for m, e0 in zip(PM, (.8, .7)):
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = e0 * (1 + .5 * k * math.sin(lt * 23))
        s = math.sin(lt * 2.2)
        w = ease(seg(u, .62, .72))
        zi(T, t, z, (lerp(.42, .10, w), lerp(-.24, -.36, w), lerp(1.62, 1.50, w) + .03 * s * (1 - w), -1.0, .5), (-.40, -.24, lerp(.95, 1.12, w) - .03 * s * (1 - w), -1.2, .3), ease(seg(u, .02, .14)), yaw=.10 * s, pitch=-.08 + .10 * w, brows=.7, blink=lt - 1.3)
        cam((lerp(-.8, .0, ease(u)), lerp(-4.0, -1.9, ease(u)), lerp(1.2, 1.45, u)), (0, .9, lerp(1.45, 1.42, u)), 23, roll=lerp(-.06, .0, u))
        return {}
    return anim


def s_crack(S, T):
    """A flash that splits the picture from the top to the bottom, branches like a tree of blue glass, all clouds are lit from inside; Ziad and Burghi are black cut-outs in the air, arms and wheel out."""
    A.air("volt", .8)
    SH = I.Shaft("storm", r=7., seed=87, front=-9, n=120, span=20)
    z = I.ziad((-.85, .4, 0), .2)
    b = I.burghi()
    B1 = I.Bolt((.6, 3.4, 5.6), (-.2, 3.0, -1.6), 11, .060, .13, 18, 9, watt=2600)
    B2 = I.Bolt((-3.4, 5., 5.0), (-1.4, 4., -1.4), 17, .035, .14, 15, 6, watt=900)
    B3 = I.Bolt((3.6, 5., 5.2), (1.6, 4., -1.2), 23, .035, .14, 15, 6, watt=900)
    I.key(.35, (0, .4, 1.3))

    def anim(t, lt, u):
        SH.set(0)
        B1.on(max(V.zap(lt, [.10, .34, .95]), .25 * (.10 < lt < .6)))
        B2.on(V.zap(lt, [.42, 1.2]))
        B3.on(V.zap(lt, [.62, 1.45]))
        j = seg(lt, .10, .28)
        h = 4 * j * (1 - j) * .35 + .30 * seg(lt, .28, .5) * math.exp(-max(0, lt - .5) * 2)
        s = math.sin(lt * 21)
        z.location.z = h
        zi(T, t, z, (.55, -.12, 1.62 + .03 * s, -1.4, .1), (-.55, -.12, 1.62 - .03 * s, -1.4, .1), ease(seg(lt, .08, .2)), 1., yaw=.1 * s, brows=1.)
        bu(T, t, lt, b, .85, .35, -.2, z=h * 1.2, look=(.2 * s, .2), wide=1.4, brow=-1, tilt=.12 * s, arms=(2.5 + .2 * s, 2.5 - .2 * s))
        bpy.data.objects["phat"].location.z = .405 + .5 * seg(lt, .1, .35) * math.exp(-max(0, lt - .5) * 1.5)
        q = math.exp(-lt * 3) * (lt > .1)
        cam((lerp(.3, -.1, u) + .06 * q * math.sin(lt * 70), lerp(-3.6, -3.9, u), 1.05 + .06 * q * math.sin(lt * 83)), (0, .8, 1.45), 22, roll=lerp(.04, -.04, u) + .02 * q * s)
        return {}
    return anim


def bones(b):
    """A little cartoon skeleton that Burghi does not have: bone shapes on his body, lit."""
    m = K.pbr("t_bo", (.86, .92, .78), .5, emit=(.55, .95, .80), es=.9)
    B, H = bpy.data.objects["b_body"], bpy.data.objects["b_head"]
    O = []
    for i in range(4):
        w = (.15, .19, .18, .12)[i]
        zz = .34 - .085 * i
        O.append(K.tube("bn", [(-w, -.285, zz - .02), (-w * .5, -.330, zz + .01), (0, -.345, zz + .015), (w * .5, -.330, zz + .01), (w, -.285, zz - .02)], .014, m, B))
    O.append(K.tube("bn", [(0, -.345, .38), (0, -.350, .2), (0, -.33, .02)], .017, m, B))
    for s in (-1, 1):
        A_ = bpy.data.objects["b_arm.%d" % s]
        O.append(K.tube("bn", [(s * .02, -.045, -.02), (s * .11, -.06, -.10), (s * .13, -.09, -.21)], .015, m, A_))
        for p in ((s * .02, -.045, -.0), (s * .13, -.09, -.22)):
            O.append(K.prim("uv_sphere", "bn", m, A_, loc=p, radius=.026, segments=16, ring_count=10))
    O.append(K.tube("bn", [(-.13, -.285, .060), (0, -.300, .035), (.13, -.285, .060)], .018, m, H))
    for i in range(5):
        O.append(K.prim("cube", "bn", m, H, loc=(-.08 + .04 * i, -.30, .075), scale=(.012, .008, .020), size=2, bevel=.004))
    for o in O:
        o.visible_shadow = False
    return O


def s_bones(S, T):
    """I saw my bones! And I have no bones! Burghi black with soot but for his eyes; every second he flickers like an X-ray: ribs, jaw and arm bones shine; he feels his belly in panic."""
    TB_ = power(8, 1.1)
    b = I.burghi()
    BN = bones(b)
    LT = K.light("AREA", (0, -1.0, 2.6), 0, (.55, .95, 1), 1.6, (0, .8, 1))
    LT.visible_glossy = False
    SM = W.Dots(300, (.22, .24, .17), .08, "sm")
    q = np.random.default_rng(3).random((300, 4))
    I.key(1.2, (0, .6, 1.))

    def anim(t, lt, u):
        fl = V.zap(lt % 1.15, [.20])
        on = fl > .10
        for o in BN:
            o.hide_render = not on
        LT.data.energy = 130 * fl
        s = math.sin(lt * 7)
        bu(T, t, lt, b, .02 * math.sin(lt * 43) * fl, .62, .12 * math.sin(lt * 2), z=.03, look=(.3 * s, -.6 * (not on)), wide=1.1 + .4 * on, brow=-1, nod=.10, tilt=.10 * s, arms=(1.35 + .35 * s, 1.35 - .35 * s) if not on else (2.2, 2.2), blink=lt - 1.55)
        bpy.data.objects["phat"].location.z = .405 + .12 * fl
        g = (q[:, 0] + lt * .6) % 1
        SM.set(np.column_stack([(q[:, 1] - .5) * (.5 + .2 * g) + .06 * np.sin(g * 8 + lt), .62 + (q[:, 2] - .5) * .4, 1.42 + .8 * g]), (.004 + .018 * g) * (1 - g) * (.4 + q[:, 3]) + 1e-5)
        cam((lerp(.85, -.4, ease(u)), lerp(-1.95, -1.55, u), lerp(1.25, 1.10, u)), (0, .6, lerp(1.02, 1.06, u)), 24, roll=lerp(.07, -.07, u))
        return {}
    return anim


def s_hot(S, T):
    """This thread is hotter than the face of the sun! Ziad with dark goggles holds with tongs a piece of blue flash like a glowing noodle; at his other side a small round sun with a scarf, shivering."""
    TB_ = power(9, 1.05)
    z = I.ziad((0, 1.0, 0), .0)
    B1 = I.Bolt((.46, .52, 1.05), (.56, .52, 2.05), 31, .020, .12, 13, 4, watt=46)
    TG = [K.tube("tg", [(0, 0, 0)] * 3, .012, A.STEEL()) for _ in range(2)]
    SN = K.empty("sn", (-.62, .55, 1.15))
    K.prim("uv_sphere", "sn", K.pbr("t_sf", (.80, .26, .010), .7, emit=(1, .24, .006), es=.32), SN, radius=.24, segments=60, ring_count=36)
    for i in range(12):
        a = i * PI / 6
        K.prim("cone", "sn", I.SAFF(), SN, loc=(.31 * math.cos(a), .02, .31 * math.sin(a)), rot=(0, PI / 2 - a, 0), radius1=.045, depth=.12, vertices=20)
    EY = Q.eyes(SN, .055, .085, -.20, .05)
    K.prim("uv_sphere", "sn", A.INK(), SN, loc=(0, -.235, -.08), scale=(.035, .012, .018), segments=20, ring_count=12)
    K.prim("torus", "sn", I.RED(), SN, loc=(0, 0, -.17), scale=(1, 1, 1), major_radius=.175, minor_radius=.045, major_segments=50)
    K.tube("sn", [(.10, -.17, -.18), (.13, -.21, -.30), (.11, -.20, -.42)], .038, I.RED(), SN)
    G = K.empty("gg", (0, 0, 0))
    for s in (-1, 1):
        K.prim("uv_sphere", "gg", K.pbr("t_gk", (.010, .030, .022), .04, coat=1.), G, loc=(s * .036, 0, 0), scale=(.034, .018, .028), segments=30, ring_count=18)
        K.prim("torus", "gg", I.GOLD(), G, loc=(s * .036, .002, 0), rot=(PI / 2, 0, 0), scale=(1, .84, 1), major_radius=.034, minor_radius=.005, major_segments=40)
        K.tube("gg", [(s * .070, .004, .0), (s * .086, .06, .004), (s * .080, .12, .006)], .006, A.LEATH(), G)
    I.key(1.1, (0, .8, 1.35))

    def anim(t, lt, u):
        s = math.sin(lt * 2.4)
        B1.on(.65 + .35 * math.sin(lt * 31) * math.sin(lt * 17))
        for i, o in enumerate(TG):
            d = .025 * (-1) ** i
            A.pts(o, [(.34, .72, 1.10 + d * .5), (.42, .58, 1.24 + d * 1.6), (.50, .50, 1.30 + d)])
        sh = .010 * math.sin(lt * 43)
        SN.location = (-.62 + sh, .55, 1.15 + .02 * s)
        SN.rotation_euler = (0, .06 * s, .15)
        k = ease(seg(u, .45, .58))
        for q_, p in EY:
            p.location.x = .022 * (1 - k) + .022 * k
        zi(T, t, z, A.grip(z, (.31, .70, 1.10), -.8, .9), A.grip(z, (-.48, .64, lerp(.90, .86, k)), -1.4, .3), ease(seg(u, .0, .10)), yaw=lerp(.40, -.35, k), pitch=.04, brows=.8, blink=9)
        bpy.context.view_layer.update()
        m = z.matrix_world @ z.pose.bones["FK-Head"].matrix
        r = z.matrix_world @ z.pose.bones["FK-Head"].matrix @ z.data.bones["FK-Head"].matrix_local.inverted()
        G.matrix_world = r @ Matrix.Translation((0, -.128, 1.655))
        cam((lerp(.95, -.25, ease(u)), lerp(-1.65, -1.35, u), lerp(1.52, 1.40, u)), (-.02, .8, lerp(1.35, 1.36, u)), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_scream(S, T):
    """And what is this screaming? A wind of sound: Burghi holds on to a sphere like a flag, flat in the air, cheeks flap; brass rings of sound roll past."""
    TB_ = power(10, 1.15)
    b = I.burghi()
    E = K.empty("sp", (-1.02, .55, 0))
    V.lathe("te", [(.24, 0), (.25, .06), (.09, .12), (.08, .95), (.12, 1.02)], K.pbr("t_tg", (.10, .34, .26), .08, coat=1.), E, n=50)
    K.prim("uv_sphere", "te", I.GOLD(), E, loc=(0, 0, 1.28), radius=.32, segments=60, ring_count=36)
    RG = [K.prim("torus", "rg", K.pbr("t_sr", (.90, .46, .06), .4, emit=(1, .30, .02), es=.35, alpha=1.), None, rot=(0, PI / 2, 0), major_radius=1., minor_radius=.014, major_segments=80) for _ in range(6)]
    WD = W.Dots(500, (.60, .86, .72), .3, "wd")
    q = np.random.default_rng(3).random((500, 4))
    I.key(1.2, (0, .6, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 17)
        k = ease(seg(u, .02, .14)) * (1 - ease(seg(u, .86, 1)))
        b.location = (lerp(-.35, -.62, k), .45, lerp(.03, 1.10, k) + .03 * s)
        b.rotation_euler = (.06 * s, lerp(0, -PI / 2 + .20, k) + .05 * s, 0)
        C.act(t, T.amp(t, "B"), look=(-.4, .4), wide=1.3, brow=-1, tilt=.10 * s, yaw=.2, arms=(2.6, 2.6))
        for i, r in enumerate(RG):
            g = (lt * 1.1 + i / 6) % 1
            r.location = (lerp(-2.6, 2.8, g), .9, 1.35)
            r.scale = (.25 + 1.25 * g,) * 3
        x = (q[:, 0] + lt * 1.6) % 1
        WD.set(np.column_stack([-2.8 + 5.8 * x, -.2 + 2.6 * q[:, 1], .1 + 2.6 * q[:, 2] + .05 * np.sin(x * 20)]), .004 + .008 * q[:, 3])
        cam((lerp(.5, -.3, ease(u)) + .02 * s, lerp(-2.3, -2.0, u), lerp(1.05, 1.30, u) + .015 * s), (.0, .6, 1.20), 23, roll=lerp(-.08, .08, u))
        return {}
    return anim


def s_burst(S, T):
    """Air that got hot all at once, so it burst: this is thunder! Ziad blows up a saffron balloon with a flash inside; faster, bigger; bang: rings of light, silk rags; he stands there with the empty neck, hair blown back."""
    TB_ = power(11, 1.15)
    z = I.ziad((0, 1.05, 0), .0)
    bm_ = K.pbr("t_ba", (.90, .34, .02), .25, coat=1., alpha=.62, sss=.2)
    BA = K.prim("uv_sphere", "ba", bm_, None, segments=80, ring_count=50)
    BA.visible_shadow = False
    NK = K.prim("cone", "ba", bm_, None, radius1=.032, depth=.06, vertices=30)
    BB = I.Bolt((-.10, 0, -.12), (.10, 0, .14), 9, .007, .2, 9, 4, watt=14)
    HB = K.empty("hb", (0, 0, 0))
    for o in BB.O + [BB.l]:
        o.parent = HB
    n = 260
    q = np.random.default_rng(5)
    d = q.normal(size=(n, 3))
    d /= np.linalg.norm(d, axis=1)[:, None]
    RGS = W.Dots(n, (.90, .34, .02), .3, "rs")
    v = q.uniform(.5, 1.6, n)
    RG = [K.prim("torus", "rg", K.pbr("t_r%d" % i, (.95, .60, .16), .4, emit=(1, .42, .06), es=.8), None, rot=(PI / 2, 0, 0), major_radius=1., minor_radius=.012, major_segments=90) for i in range(3)]
    I.key(1.25, (0, .9, 1.4))

    def anim(t, lt, u):
        tb = .52
        k = ease(seg(u, .04, tb)) ** 1.3
        r = lerp(.09, .50, k) * (1 + .03 * math.sin(lt * 27) * k)
        on = u < tb
        c = Vector((0, .52 - .12 * k, 1.36 + .10 * k))
        BA.location, BA.scale = c, (r if on else 1e-4, r * .96 if on else 1e-4, r * 1.06 if on else 1e-4)
        NK.location, NK.scale = c - Vector((0, 0, r * 1.06 + .02)), (1 if on else 1e-4,) * 3
        HB.location, HB.scale = c, (r / .22,) * 3
        BB.on((.5 + .5 * k) * (.6 + .4 * math.sin(lt * 37)) if on else 0)
        a = max(0, u - tb) * 5
        RGS.set(np.array([0, .4, 1.46])[None] + d * (.5 + 1.5 * (1 - math.exp(-a * 3)) * v)[:, None] - np.array([0, 0, 1.0 * a * a])[None], .018 * (not on) * v / (1 + 2 * a) + 1e-5)
        for i, o in enumerate(RG):
            g = seg(a, .12 * i, .7 + .12 * i)
            o.location, o.scale = (0, .7, 1.46), ((.4 + 2.6 * g) if 0 < g < 1 else 1e-4,) * 3
        s = math.sin(lt * 2.4)
        w = lerp(.12, .42, k) if on else lerp(.42, .50, min(1, a))
        zi(T, t, z, (w, -.42 if on else -.22, 1.20 + .03 * s, -1.2, .3), (-w, -.42 if on else -.22, 1.20 - .03 * s, -1.2, .3), ease(seg(u, .0, .08)), .8 * (0 < a < .8), pitch=-.05, brows=.9, blink=.08 if .0 < a < .30 else 9, lean=-.08 * (a > 0) * math.exp(-a))
        sh = .05 * math.sin(lt * 70) * math.exp(-a * 5) * (a > 0)
        cam((lerp(-.9, .3, ease(u)) + sh, lerp(-1.85, -1.75, u), lerp(1.30, 1.45, u) + sh), (0, .8, 1.42), 23, roll=lerp(-.06, .05, u) + sh * .5)
        return {}
    return anim


def s_manager(S, T):
    """I thought it was the manager! Burghi stands to attention before a door of cloud with a brass plate; out of it, thunder and light through every gap; he slowly pushes his resignation letter under the door."""
    A.air("volt", 1.2)
    I.floor("dark", 92, flat=2.6)
    I.bank([(-1.9, 2.4, .7, .95), (-1.8, 2.5, 2.0, .9), (1.9, 2.4, .7, .95), (1.8, 2.5, 2.0, .9), (-.9, 2.6, 2.9, .8), (.0, 2.7, 3.1, .8), (.9, 2.6, 2.9, .8), (-3.2, 3, 1.4, 1.4), (3.2, 3, 1.4, 1.4)], "dark", 4)
    K.prim("cube", "dr", A.WOOD(), None, loc=(0, 2.2, 1.15), scale=(.62, .05, 1.12), size=2, bevel=.02)
    for z_ in (.62, 1.62):
        for x in (-.28, .28):
            K.prim("cube", "dr", mat("t_dp", (.15, .055, .02), .7), None, loc=(x, 2.14, z_), scale=(.20, .02, .38), size=2, bevel=.03)
    K.prim("uv_sphere", "dr", I.GOLD(), None, loc=(.48, 2.08, 1.10), radius=.045, segments=26, ring_count=16)
    K.prim("cube", "dr", I.GOLD(), None, loc=(0, 2.10, 2.08), scale=(.22, .012, .085), size=2, bevel=.01)
    K.mesh("dr", [(x * .055, 2.082, 2.08 + z_ * .055) for x, z_ in ((-.3, 1), (.5, 1), (.1, .2), (.6, .2), (-.4, -1.2), (.0, -.1), (-.5, -.1))], [(0, 1, 2, 3, 4, 5, 6)], I.RED(), None, smooth=False)
    GP = K.pbr("t_gp", (.4, .8, 1), .5, emit=(.45, .92, 1), es=0.)
    for x in (-.68, .68):
        K.prim("cube", "gp", GP, None, loc=(x, 2.24, 1.15), scale=(.045, .02, 1.18), size=2)
    K.prim("cube", "gp", GP, None, loc=(0, 2.24, 2.33), scale=(.72, .02, .045), size=2)
    K.prim("cube", "gp", GP, None, loc=(0, 2.24, .02), scale=(.72, .02, .03), size=2)
    l = K.light("AREA", (0, 1.9, .3), 0, (.55, .95, 1), 1.0, (0, .6, .6))
    b = I.burghi()
    LT = K.empty("le", (0, 0, 0))
    K.prim("cube", "le", A.PAPER(), LT, scale=(.14, .10, .006), size=2, bevel=.003)
    K.prim("cylinder", "le", I.RED(), LT, loc=(0, 0, .009), radius=.026, depth=.01, vertices=24)
    ST = K.tube("st", [(0, 0, 0)] * 2, .010, A.WOOD())
    I.key(1.05, (0, .6, 1.1))

    def anim(t, lt, u):
        f = V.zap(lt, [.25, 1.0, 2.0, 2.9])
        GP.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .3 + 4.5 * f
        l.data.energy = 20 + 420 * f
        s = math.sin(lt * 5)
        k = ease(seg(u, .40, .85))
        bu(T, t, lt, b, .36, .75, lerp(-.55, PI - .5, 0) + .05 * s, z=.03 + .05 * f, look=(-.5 + 1.0 * seg(u, .6, .7), -.5 * k), wide=.9 + .4 * f, brow=-.9, nod=.08, tilt=.06 * s, arms=(1.1, lerp(2.7, 1.0, seg(u, .30, .42))), blink=lt - 1.3)
        LT.location = (lerp(.02, -.02, k), lerp(.72, 2.02, k), .035)
        LT.rotation_euler.z = .2 * s * (1 - k)
        bpy.context.view_layer.update()
        A.pts(ST, [bpy.data.objects["b_hand.-1"].matrix_world.translation, LT.location + Vector((0, -.08, .02))])
        sh = .02 * f * math.sin(lt * 60)
        cam((lerp(-1.1, -.4, ease(u)) + sh, lerp(-1.6, -1.25, u), lerp(1.35, 1.10, u) + sh), (.08, 1.2, lerp(1.10, 1.0, u)), 23, roll=lerp(-.05, .06, u))
        return {}
    return anim
