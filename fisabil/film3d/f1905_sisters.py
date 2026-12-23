"""FILM 19, scene 5: three sisters.

Lines: 0 B so she is my island now! And nobody will take her from me! | 1 Z there is one who eats islands; and he is behind you now | (a shadow; a wave) 2 B Ziad! The sea has bitten me! | 3 Z she had three sisters; one stayed under the water | 4 B poor thing! And the second? | 5 Z she appeared, then drowned, then appeared again, then drowned! |
6 B this one is stubborn like me! And the last? | 7 Z she grew as tall as a building of twenty floors... then the sea ate her within months | 8 B why did he eat them and leave my island? | 9 Z they are all of ash; and the sea dissolves ash like sugar | 10 B and my island... of what? | 11 Z of ash too; and she needed a shield, and quickly!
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
SOURCES = [(3, 3, "Wikipedia"), (5, 5, "Wikipedia"), (7, 7, "Wikipedia"), (9, 9, "Environment Agency of Iceland")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_mine)), dict(t0=w(1) - .3, f=live(s_shadow)), dict(t0=e(1) + .25, f=live(s_bite)), dict(t0=w(2) - .3, f=live(s_stump)), dict(t0=w(3) - .3, f=live(s_first)), dict(t0=w(4) - .3, f=live(s_tears)), dict(t0=w(5) - .3, f=live(s_bob)),
            dict(t0=w(6) - .3, f=live(s_stubborn)), dict(t0=w(7) - .3, f=live(s_tower)), dict(t0=w(8) - .3, f=live(s_lamp)), dict(t0=w(9) - .3, f=live(s_sugar)), dict(t0=w(10) - .3, f=live(s_knock)), dict(t0=w(11) - .3, f=live(s_shield))]


def s_mine(S, T):
    """So she is my island now! Burghi lies on the island like on a cushion, both arms round her crater, cheek to stone; she rolls her eyes up to him; storm light far behind."""
    tick, h = I.sea(.20, look="storm", k=2.0, w=14)
    BY = I.Baby((0, 4.6, -.25), 2.3)
    b = I.burghi()
    I.key(1.5, (0, 3.6, 1.5))

    def anim(t, lt, u):
        tick(t)
        s = math.sin(lt * 2.4)
        BY.act(lt, (.1, .9), .85, .1, .05 + .05 * s)
        bu(T, t, lt, b, .10, 4.05, .10, z=1.12, look=(-.2, -.3), wide=.3, brow=.3, nod=.22, tilt=.20 + .05 * s, arms=(1.0 + .2 * s, 1.0 - .2 * s), blink=lt - 1.3)
        cam((lerp(-1.6, .9, ease(u)), lerp(-.5, -.1, u), lerp(1.2, 1.65, u)), (.02, 4.3, lerp(1.45, 1.52, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_shadow(S, T):
    """There is one who eats islands, and he is behind you now. Ziad, in front, points over our shoulder with his thumb; behind Burghi the sea stands up slowly, green, with two sleepy eyes, higher and higher."""
    tick, h = I.sea(.24, look="storm", k=2.0, w=16)
    M.chunk(None, 1.9, 3, I.LAVA(), .34, 5).location = (.1, 2.0, -.35)
    z = I.ziad((-.85, 1.5, .26), .45)
    b = I.burghi()
    SG = I.SeaGuy((.9, 7.4, -.1), 1.05)
    I.key(1.45, (0, 2, 1.4))

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .10, .95))
        SG.act(t, k, .15 + .35 * k, .15 * seg(u, .7, 1), (-.4, -.7), .5 - .2 * k)
        s = math.sin(lt * 2.6)
        g = z.matrix_basis.inverted() @ Vector((-.20, 1.45, 1.62))
        zi(T, t, z, (g.x, g.y, g.z + .03 * s, -1.4, .7), None, ease(seg(u, .2, .4)), yaw=.30 - .4 * seg(u, .5, .65), brows=.6, blink=lt - 1.0)
        bu(T, t, lt, b, .72, 2.0, -.20, z=.27, look=(-.5, .2), wide=.2 + .9 * seg(u, .75, .85), brow=.1 + .9 * seg(u, .75, .85), tilt=.05 * s, arms=(1.2, 1.2), blink=lt - 2.1)
        cam((lerp(-.7, .45, ease(u)), lerp(-1.75, -1.35, u), lerp(1.25, 1.05, u)), (.08, 2.6, lerp(1.35, 1.72, u)), 22, roll=lerp(-.04, .06, u))
        return {}
    return anim


def s_bite(S, T):
    """The wave falls over them with an open mouth; foam teeth close on the red and yellow barrier: snap; splinters, spray, one hand of Burghi still looks out."""
    tick, h = I.sea(.30, look="storm", k=2.0, w=16)
    M.chunk(None, 2.2, 3, I.LAVA(), .30, 5).location = (.1, 3.0, -.40)
    SG = I.SeaGuy((0, 6.0, -.1), 1.15, 3.6, 5000)
    B = I.Barrier((-1.2, 3.0, .18), 2.6, h=1.0)
    b = I.burghi()
    SP = W.Dots(6000, (.74, .80, .58), .25, "sp")
    d = np.random.default_rng(3).random((6000, 6))
    I.key(1.45, (0, 3, 1.4))

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .10, .46))
        SG.E.location.y = lerp(6.4, 3.55, k)
        SG.act(t, lerp(1.0, .62, seg(u, .40, .60)), .5 + .5 * k, 1. - .9 * seg(u, .44, .50) + .0, (0, -.9), .15)
        B.set(-.12 * seg(u, .46, .5) + .05 * math.sin(lt * 30) * (u > .46))
        bu(T, t, lt, b, .75, 2.6, .30, z=.30, look=(-.6, .6), wide=1.3, brow=1., arms=(2.6, 2.6), tilt=-.12, blink=9)
        g = np.clip(seg(u, .46, 1.) * 1.7 - .4 * d[:, 0], 0, 1.5)
        a = 6.283 * d[:, 1]
        v = .8 + 3.4 * d[:, 2]
        SP.set(np.column_stack([v * g * np.cos(a) * 1.3, 2.6 + v * g * np.sin(a) * .8 - .8 * g, .6 + (2.6 + 3.4 * d[:, 3]) * g - 3.6 * g * g]), (.006 + .026 * d[:, 4] ** 3) * (g > 0) + 1e-5)
        sh = .05 * math.exp(-max(0, u - .46) * 7) * (u > .46)
        cam((lerp(-1.0, -.3, u) + sh * math.sin(lt * 60), lerp(-1.7, -2.0, u), lerp(1.2, 1.05, u) + sh * math.sin(lt * 47)), (0, 3.4, lerp(1.75, 1.35, u)), 21, roll=lerp(.04, -.08, u) + sh)
        return {}
    return anim


def s_stump(S, T):
    """Ziad! The sea has bitten me! Burghi, dripping, a small red starfish on the visor and weed for a moustache, holds out the stump of the barrier with clean tooth marks."""
    h = I.lava(look="storm", k=2.2, seed=41)
    b = I.burghi()
    B = I.Barrier((0, 0, 0), .95, post=False, broken=True)
    SF = K.empty("sf", (.12, -.285, .33), bpy.data.objects["b_head"])
    for i in range(5):
        a = i * 2 * PI / 5
        K.tube("sf", [(0, 0, 0), (.05 * math.cos(a), -.008, .05 * math.sin(a)), (.095 * math.cos(a), .004, .095 * math.sin(a))], .024, I.VERM(), SF, [1.2, .9, .3])
    q = random.Random(3)
    WD = []
    for i in range(9):
        x = -.24 + .06 * i
        L_ = q.uniform(.22, .42)
        WD.append(K.tube("wd", [(x, -.20 - .09 * (1 - (x / .3) ** 2), .44), (x * 1.05, -.26 - .06 * (1 - (x / .3) ** 2), .44 - L_ * .5), (x * 1.1, -.24, .44 - L_)], .014, I.GREEN(), bpy.data.objects["b_head"], [1, 1.1, .4]))
    DR = W.Dots(260, (.50, .74, .52), .15, "dr")
    d = np.random.default_rng(3).random((260, 4))
    I.key(1.4, (0, .8, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 5)
        bu(T, t, lt, b, .02, .85, .10 + .06 * s, z=h(0, .85) + .03, look=(.2, .1), wide=1.0, brow=.9, tilt=.09 * s, nod=-.03, arms=(1.75 + .08 * s, 1.75 - .08 * s), blink=lt - 1.2)
        bpy.context.view_layer.update()
        a, c = (bpy.data.objects["b_hand.%d" % i].matrix_world.translation for i in (-1, 1))
        B.E.location = a + Vector((-.20, -.09, -.90))
        B.E.rotation_euler = (0, -math.atan2(c.z - a.z, c.x - a.x), .1)
        g = (d[:, 0] + lt * .9) % 1
        DR.set(np.column_stack([.02 + .55 * (d[:, 1] - .5), .85 - .28 * d[:, 2], lerp(1.35, .45, d[:, 3]) - .6 * g * g]), (.006 + .006 * d[:, 2]) * (g < .95) + 1e-5)
        cam((lerp(-.75, .55, ease(u)), lerp(-1.45, -1.15, u), lerp(1.05, 1.25, u)), (.06, .85, lerp(1.02, 1.06, u)), 27, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_first(S, T):
    """She had three sisters; one of them stayed under the water. The camera sinks through the surface: there she sits, a dark cone in green light, eyes closed, dreaming, a crown of bubbles, small fish swim round her crater."""
    L.under((.012, .075, .048), 1.5, 40)
    BY = I.Baby((0, 5.0, -1.2), 2.6)
    SF = M.sheet("sf", 70, 50, lambda a, b: (0, 0, 0), K.pbr("sfu", (.10, .42, .26), .08, coat=1., emit=(.06, .26, .15), es=.55), None)
    X, Y = np.meshgrid(np.linspace(-16, 16, 70), np.linspace(-6, 32, 50))
    bb = Q.bubbles(150, ((-.5, .5), (4.6, 5.4), (.9, 4.6)), 3, .7)
    K.terrain("fl", I.LAVA(), (50, 40), 120, lambda x, y: -1.35 + .35 * K.fbm(x * .3, y * .3, 4, 4), None).location = (0, 14, 0)
    q = random.Random(4)
    FS = []
    fm = R.mat("fsh", (.72, .34, .04), .4, coat=.4)
    for i in range(16):
        e = K.empty("fs", (0, 0, 0))
        K.prim("uv_sphere", "fs", fm, e, scale=(.050, .15, .075), segments=22, ring_count=14)
        K.mesh("fs", [(0, .12, 0), (0, .24, .075), (0, .21, 0), (0, .24, -.075)], [(0, 1, 2, 3)], fm, e, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .012
        FS.append((e, q.uniform(1.5, 2.6), q.uniform(0, 6.28), q.uniform(.1, 1.7), q.uniform(.5, .9)))
    K.light("AREA", (-2, 1, 4), 420, (.70, 1, .72), 2, (0, 5, .4)).visible_glossy = False
    l = K.light("SPOT", (1.4, 5.5, 8), 1500, (.60, 1, .70), .3, (0, 5, 0), angle=40, blend=.8)

    def anim(t, lt, u):
        A.put(SF, np.column_stack([X.ravel(), Y.ravel(), (3.0 + .12 * np.sin(X * 1.1 + t * 1.6) + .10 * np.sin(Y * 1.3 - t * 1.9 + X * .4)).ravel()]))
        bb(lt)
        BY.act(lt * .6, (0, -.4), .10 + .16 * math.exp(-((u - .70) / .07) ** 2), .15 + .1 * math.sin(lt * 1.6))
        for e, r, p, z_, v in FS:
            a = p + lt * v
            e.location, e.rotation_euler = (r * math.cos(a), 5 + r * math.sin(a), z_ + .1 * math.sin(lt * 2 + p)), (0, 0, a + PI + .15 * math.sin(lt * 9 + p))
        k = ease(seg(u, 0, .35))
        cam((lerp(-1.6, 1.1, ease(u)), lerp(-.6, .2, u), lerp(3.6, 1.1, k)), (0, 5, lerp(2.2, .55, k)), 23, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_tears(S, T):
    """Poor thing! And the second? Burghi weeps in two arcs like a fountain, wrings the officer's cap like a dish cloth, dries his visor with it."""
    h = I.lava(look="storm", k=2.1, seed=43)
    b = I.burghi(False)
    CP = I.officer(None, .9)
    TR = W.Dots(1300, (.42, .72, .52), .2, "tr")
    PU = K.prim("uv_sphere", "pu", K.pbr("pud", (.03, .14, .10), .05, coat=1.), None, loc=(0, .45, h(0, .45) + .02), scale=(.7, .45, .03), segments=50, ring_count=14)
    d = np.random.default_rng(3).random((1300, 4))
    I.key(1.4, (0, .8, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 7)
        bu(T, t, lt, b, 0, .95, .05 * s, z=h(0, .95) + .03, look=(0, .3), wide=.7, brow=1., nod=-.12, tilt=.10 * math.sin(lt * 3), arms=(1.25 + .1 * s, 1.25 - .1 * s), blink=9)
        bpy.context.view_layer.update()
        a, c = (bpy.data.objects["b_hand.%d" % i].matrix_world.translation for i in (-1, 1))
        CP.location, CP.rotation_euler, CP.scale = (a + c) / 2 + Vector((0, -.12, .0)), (.6, .25 * s, .1), (1.0, .62 + .10 * s, .72)
        H = bpy.data.objects["b_head"].matrix_world
        sd = np.sign(d[:, 0] - .5)
        g = (d[:, 1] + lt * 1.15) % 1
        p0 = np.array([H @ Vector((q * .16, -.27, .20)) for q in (-1, 1)])[(sd > 0).astype(int)]
        TR.set(p0 + np.column_stack([sd * .75 * g + .05 * (d[:, 2] - .5) * g, -.35 * g, 1.05 * g - 2.35 * g * g]), (.010 + .012 * d[:, 3]) * (g > .02) + 1e-5)
        PU.scale = (lerp(.3, 1.2, u), lerp(.2, .7, u), .03)
        cam((lerp(.8, -.55, ease(u)), lerp(-1.55, -1.25, u), lerp(1.15, 1.28, u)), (.0, .9, lerp(1.0, 1.05, u)), 25, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_bob(S, T):
    """She appeared, drowned, appeared again, drowned! A small island pops up: here I am! The sea lays a wave on her like a hand: plop, away. Again, a little to the side, with a bow. Again: plop."""
    tick, h = I.sea(.14, look="storm", k=2.2, w=14)
    BY = I.Baby((0, 4.6, -3), 1.35)
    SG = I.SeaGuy((0, 7.4, -.1), 1.0, 3.6)
    SP = W.Dots(2400, (.74, .80, .58), .25, "sp")
    d = np.random.default_rng(3).random((2400, 6))
    I.key(1.5, (0, 4, 1.0))
    ws = T.lines[5]["words"]
    # up on "appeared", down on "drowned"
    t_ = [T.w(5, 0), T.w(5, 2), T.w(5, 4), T.w(5, len(ws) - 1)]

    def anim(t, lt, u):
        tick(t)
        up1, dn1 = ease(seg(t, t_[0] - .1, t_[0] + .3)), ease(seg(t, t_[1], t_[1] + .28))
        up2, dn2 = ease(seg(t, t_[2] - .1, t_[2] + .3)), ease(seg(t, t_[3], t_[3] + .28))
        k = up1 - dn1 + up2 - dn2
        x = -.75 if t < t_[2] - .15 else .85
        BY.E.location = (x, 4.4, lerp(-1.75, -.12, k) + .12 * math.sin(PI * min(1, max(up1 * (1 - dn1), up2 * (1 - dn2)) * 1)))
        BY.act(lt, (.2 * math.sin(lt * 5), .5), 1.15, .9)
        hit = max(math.sin(PI * seg(t, t_[1] - .25, t_[1] + .45)), math.sin(PI * seg(t, t_[3] - .25, t_[3] + .45)))
        SG.E.location = (lerp(0, x, hit) , 7.4 - 1.7 * hit, -.1)
        SG.act(t, .62 + .25 * hit, .3 + .7 * hit, .35 * hit, (.7 * x, -.6), .5 - .3 * hit)
        P, Z = [], []
        for j, (tt, xx) in enumerate(((t_[0], -.75), (t_[1] + .2, -.75), (t_[2], .85), (t_[3] + .2, .85))):
            q = d[j * 600:(j + 1) * 600]
            g = np.clip((t - tt) * 1.5 - .15 * q[:, 0], 0, 1.4)
            a = 6.283 * q[:, 1]
            v = .4 + 1.3 * q[:, 2]
            P.append(np.column_stack([xx + (.55 + v * g) * np.cos(a), 4.3 + (.55 + v * g) * np.sin(a), (1.4 + 1.7 * q[:, 3]) * g - 2.3 * g * g]))
            Z.append((.006 + .022 * q[:, 4] ** 2) * (g > 0) + 1e-5)
        SP.set(np.concatenate(P), np.concatenate(Z))
        cam((lerp(-.9, .8, ease(u)), lerp(-.5, -.1, u), lerp(1.25, 1.55, u)), (lerp(-.15, .15, u), 5, lerp(1.05, 1.1, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_stubborn(S, T):
    """This one is stubborn like me! Burghi rolls against the storm wind, is blown back, rolls again; bends his arm and shows a muscle: a screw nut slides along."""
    h = I.lava(look="storm", k=2.2, seed=45)
    b = I.burghi()
    RN = W.Dots(1500, (.55, .68, .50), .15, "rn")
    d = np.random.default_rng(3).random((1500, 4))
    SC = M.sheet("sc", 20, 6, lambda a, c: (0, 0, 0), I.VERM(), None)
    X, Y = np.meshgrid(np.linspace(0, 1, 20), np.linspace(-1, 1, 6))
    I.key(1.4, (0, 1, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 4.6)
        x = -.10 + .28 * s * (u < .55)
        fl = ease(seg(u, .55, .68))
        bu(T, t, lt, b, x, 1.0, lerp(.55, .10, fl), z=h(x, 1.0) + .03, look=(lerp(.6, -.6, fl), .1), wide=.2, brow=-.9, tilt=lerp(.22, .0, fl) + .04 * s, nod=.05, arms=(lerp(.8, .9, fl), lerp(.8, 2.55, fl)), blink=lt - 1.7)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_body"].matrix_world @ Vector((0, .05, .46))
        A.put(SC, np.column_stack([(p.x - .15 - .9 * X).ravel(), (p.y + .10 + .05 * np.sin(X * 9 - lt * 13)).ravel(), (p.z + .07 * Y * (1 - .3 * X) + .09 * X * np.sin(X * 6 - lt * 14)).ravel()]))
        g = (d[:, 0] + lt * 1.3) % 1
        RN.set(np.column_stack([3.4 - 7 * g, -.4 + 5 * d[:, 1], .1 + 2.6 * d[:, 2] - .5 * g]), .004 + .006 * d[:, 3])
        cam((lerp(-.7, .55, ease(u)), lerp(-1.6, -1.25, u), lerp(.80, 1.10, u)), (.0, 1.0, lerp(1.0, 1.05, u)), 25, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_tower(S, T):
    """She grew as tall as a building of twenty floors... then the sea ate her in a few months. The third sister beside a house of twenty rows of windows; proud; then the wave licks her like ice cream, lick by lick, until only two eyes float, then nothing; he belches."""
    tick, h = I.sea(.16, look="storm", k=2.2, w=18)
    BY = I.Baby((-1.4, 8.0, -.2), 3.6)
    HS = K.empty("hs", (2.35, 9.0, 0))
    K.prim("cube", "hs", A.CREAM(), HS, loc=(0, 0, 2.05), scale=(.72, .5, 2.05), size=2, bevel=.03)
    K.prim("cube", "hs", I.VERM(), HS, loc=(0, 0, 4.14), scale=(.78, .56, .06), size=2, bevel=.02)
    g_ = K.pbr("hsw", (1, .62, .22), .3, emit=(1, .52, .14), es=1.3)
    for f in range(20):
        for i in range(4):
            K.prim("cube", "hw", g_ if (f * 7 + i * 5) % 3 else A.OFFI() if hasattr(A, "OFFI") else I.OFFI(), HS, loc=(-.51 + .34 * i, -.51, .16 + .20 * f), scale=(.10, .012, .062), size=2)
    SG = I.SeaGuy((-4.6, 6.4, -.1), 1.15, 2.6)
    AS = W.Dots(3600, (.070, .060, .045), .0, "as")
    d = np.random.default_rng(3).random((3600, 5))
    I.key(1.6, (0, 5, 1.8))
    K.light("AREA", (-3, 1, 5), 700, (1, .86, .58), 2, (0, 8, 2)).visible_glossy = False

    def anim(t, lt, u):
        tick(t)
        gr = ease(seg(u, .0, .28))
        k = seg(u, .46, .90)
        lick = math.sin(k * PI * 6) if 0 < k < 1 else 0
        left = 1 - ease(k)
        BY.act(lt, (.7, .3) if u < .40 else (-.9, .3), 1.1 if u > .42 else .8, .3 + .5 * (u > .45), 0)
        BY.E.scale = (3.6 * (.55 + .45 * gr) * (.55 + .45 * left), 3.6 * (.55 + .45 * gr) * (.55 + .45 * left), 3.6 * gr * max(.03, left) + .02)
        BY.E.location.z = -.2 - .75 * (1 - left)
        a = ease(seg(u, .36, .50))
        SG.E.location = (lerp(-6.4, -1.9, a) + .45 * lick, 6.1, -.1)
        SG.E.rotation_euler.z = .25
        SG.act(t, .15 + .75 * a, .35 + .3 * abs(lick), .10 + .5 * max(0, lick) + .7 * math.exp(-((u - .95) / .02) ** 2), (.6, .2), .45)
        g = (d[:, 0] + lt * .8) % 1
        AS.set(np.column_stack([-1.4 + 2.4 * (d[:, 1] - .5) * left + (-1.2 * g), 7.0 - .8 * d[:, 2], .1 + 3.0 * left * d[:, 3] * (1 - g) + .1]), (.012 + .03 * d[:, 4]) * (0 < k < 1) * (1 - g) + 1e-5)
        cam((lerp(1.2, -1.0, ease(u)), lerp(-1.9, -1.4, u), lerp(1.4, 1.9, u)), (lerp(.5, .1, u), 8, lerp(1.95, 1.85, u)), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_lamp(S, T):
    """Why did he eat them and leave my island? Burghi interrogates the sea: he has put his desk on the beach, turns the lamp into its face; the sea squints and picks its foam teeth with a mast."""
    h = I.lava(look="storm", k=1.7, seed=47)
    SG = I.SeaGuy((.75, 4.6, -.15), .92, 2.6)
    D_ = I.post((-.35, 1.65, h(-.35, 1.6)), PI, lamp=False)
    b = I.burghi()
    LP = K.empty("lp", (0, 0, 0))
    o = V.lathe("lp", [(.03, .16), (.07, .14), (.17, 0), (.16, .0), (.06, .13)], I.OFFI(), LP, n=50)
    K.prim("uv_sphere", "lp", K.pbr("i_bu", (1, .8, .4), .4, emit=(1, .70, .28), es=5), LP, loc=(0, 0, .04), radius=.05, segments=20, ring_count=12)
    K.tube("lp", [(0, 0, .15), (.02, 0, .32)], .014, A.BRASS(), LP)
    l = K.light("SPOT", (0, 0, 0), 900, (1, .84, .50), .05, (1, 4, 1), angle=48, blend=.4)
    TP = K.tube("tp", [(0, 0, -.8), (0, 0, .8)], .035, A.WOOD(), None)
    I.key(1.2, (0, 1.6, 1.3))

    def anim(t, lt, u):
        s = math.sin(lt * 3)
        SG.act(t, .85 + .02 * s, .25, .20 + .06 * math.sin(lt * 9), (-.5, -.3), .72 - .2 * seg(u, .6, .7))
        bu(T, t, lt, b, -1.0, 1.35, PI - 1.1, z=h(-1, 1.3) + .04, look=(.5, .1), wide=.3, brow=-1., nod=.05, tilt=.05 * s, arms=(1.0 + .5 * abs(s), 1.9), blink=lt - 1.3)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((.10, .05, .14))
        LP.location = p
        v = Vector((.75, 3.9, 1.75)) - p
        LP.rotation_euler = (-v).to_track_quat("Z", "Y").to_euler()
        l.location = p + v.normalized() * .15
        l.rotation_euler = v.to_track_quat("-Z", "Y").to_euler()
        TP.location, TP.rotation_euler = (1.35, 3.35 + .02 * s, 1.05 + .05 * math.sin(lt * 9)), (.2, -.95, 0)
        cam((lerp(-1.7, .55, ease(u)), lerp(-1.75, -1.45, u), lerp(1.55, 1.75, u)), (.15, 2.4, lerp(1.35, 1.42, u)), 23, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_sugar(S, T):
    """They are all of ash; and the sea dissolves ash like sugar. Ziad at a table with a glass of green tea; he drops a small island of dark sugar in: it stands a moment, leans, trickles away to nothing."""
    h = I.lava(look="storm", k=1.9, seed=48)
    z = I.ziad((-.42, 1.55, h(-.42, 1.55)), .15)
    K.prim("cylinder", "tb", A.WOOD(), None, loc=(.25, .85, .80), radius=.52, depth=.05, vertices=70, bevel=.012)
    K.tube("tb", [(.25, .85, .8), (.25, .85, 0)], .05, A.WOOD(), None)
    G = K.empty("gl", (.25, .72, .825))
    V.lathe("gl", [(.17, 0), (.185, .40), (.192, .405), (.18, .40), (.165, .012), (0, .012)], K.pbr("glss", (.75, .90, .70), .04, alpha=.20, coat=1.), G, n=70)
    V.lathe("te", [(0, .015), (.162, .015), (.172, .31), (0, .312)], K.pbr("tea", (.06, .36, .16), .03, alpha=.40), G, n=70)
    IS = K.empty("is", (0, 0, .02), G)
    SI = K.terrain("si", R.mat("dsg", (.10, .065, .035), .9, bump=1., bscale=60), (.30, .30), 70, lambda x, y: max(0, .22 * math.exp(-(math.hypot(x, y) / .075) ** 2) - .10 * math.exp(-(math.hypot(x, y) / .026) ** 2) + .012 * K.fbm(x * 30, y * 30, 3, 3)), IS)
    DS = W.Dots(4200, (.12, .075, .035), .02, "ds", G)
    d = np.random.default_rng(3).random((4200, 5))
    I.key(1.45, (0, 1, 1.2))
    K.light("AREA", (.9, 2.0, 1.4), 40, (.8, 1, .6), .4, (.25, .72, 1.0)).visible_glossy = False

    def anim(t, lt, u):
        dr = seg(u, .16, .26)
        me = ease(seg(u, .42, .86))
        IS.location.z = lerp(.62, .018, dr * dr)
        IS.scale = (1 + .20 * me, 1 + .20 * me, max(.01, 1 - me))
        IS.rotation_euler.y = .35 * seg(u, .42, .6)
        s = math.sin(lt * 2.4)
        g = z.matrix_basis.inverted() @ Vector((.22, .68, 1.62))
        zi(T, t, z, (g.x, g.y, g.z - .06 * dr, -.9, .7) if u < .28 else (.36, -.28, 1.30 + .03 * s, -1.4, .2), (-.36, -.30, 1.06, -.6, .4), ease(seg(u, 0, .12)) if u < .28 else 1., yaw=.12 - .12 * seg(u, .5, .6), pitch=.20 * (u < .55), brows=.3, blink=lt - .9)
        gg = np.clip((lt * .55 - 1.6 * d[:, 0] - .8), 0, 1.0) * (u > .40)
        a = 6.283 * d[:, 1] + 2.2 * gg
        r = np.minimum(.155, .02 + .15 * d[:, 2] ** .5 * (.4 + gg))
        DS.set(np.column_stack([r * np.cos(a), r * np.sin(a), np.minimum(.30, .03 + .16 * d[:, 3] * (1 - .5 * gg) + .16 * gg * d[:, 4])]), .0035 * (gg > 0) + 1e-5)
        cam((lerp(.85, .15, ease(u)), lerp(-1.2, -.62, ease(u)), lerp(1.35, 1.25, u)), (lerp(-.02, .10, u), 1.0, lerp(1.20, 1.12, u)), 25, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_knock(S, T):
    """And my island... of what? Burghi knocks on her slope: a whole corner trickles away in his hand; she looks down at the hole; both look at each other."""
    tick, h = I.sea(.16, look="storm", k=2.1, w=14)
    BY = I.Baby((.85, 3.2, -.15), 1.9)
    M.chunk(None, 1.3, 3, I.LAVA(), .30, 5).location = (-.85, 2.3, -.25)
    b = I.burghi()
    AS = W.Dots(3600, (.060, .052, .040), .0, "as")
    d = np.random.default_rng(3).random((3600, 5))
    I.key(1.45, (0, 2.5, 1.1))

    def anim(t, lt, u):
        tick(t)
        kn = abs(math.sin(lt * 9)) * (.10 < u < .38)
        cr = seg(u, .38, .8)
        BY.act(lt, (-.9, -.7) if u < .72 else (-.7, .5), 1.15 if u > .4 else .8, .1 + .5 * (u > .4), 0)
        bu(T, t, lt, b, -.68, 2.25, .85, z=.10, look=(.8, -.2) if u < .72 else (.6, .5), wide=.4 + .9 * (u > .4), brow=.2 + .7 * (u > .4), nod=.05, arms=(1.5 + .25 * kn, 1.0), blink=lt - 1.2)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.1"].matrix_world.translation
        g = np.clip(cr * 2.2 - 1.2 * d[:, 0], 0, 1)
        AS.set(np.column_stack([p.x + .05 + .20 * (d[:, 1] - .5) * (1 + 1.6 * g), p.y - .02 + .18 * (d[:, 2] - .5) * (1 + g), np.maximum(.02 + .20 * d[:, 4], p.z + .10 * (d[:, 3] - .3) - 1.3 * g * g)]), (.008 + .016 * d[:, 4]) * (g > 0) + 1e-5)
        cam((lerp(-1.1, .65, ease(u)), lerp(-1.0, -.65, u), lerp(1.05, 1.25, u)), (.05, 2.6, lerp(.98, 1.04, u)), 24, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_shield(S, T):
    """Of ash too; and she needed a shield, and quickly! Night storm; the wave leans over the little island, which hides behind the lid of a pot; Ziad stands between them in the wind with spread arms."""
    tick, h = I.sea(.34, look="storm", k=1.7, w=16)
    BY = I.Baby((1.15, 4.6, -.15), 1.55)
    M.chunk(None, 1.5, 3, I.LAVA(), .30, 5).location = (-.35, 2.4, -.25)
    z = I.ziad((-.45, 2.3, .16), .10)
    SG = I.SeaGuy((.4, 8.2, -.1), 1.5, 3.6, 5200)
    LD = K.empty("ld", (0, 0, 0))
    V.lathe("ld", [(0, .10), (.30, .07), (.42, .0), (.44, .0), (.43, .03), (.31, .10), (0, .13)], A.STEEL(), LD, n=70)
    K.prim("uv_sphere", "ld", A.BLACK(), LD, loc=(0, 0, .16), scale=(.06, .06, .045), segments=24, ring_count=14)
    RN = W.Dots(2200, (.55, .70, .50), .15, "rn")
    d = np.random.default_rng(3).random((2200, 4))
    I.key(1.45, (0, 2.6, 1.4))
    zp = K.light("SUN", (-3, -2, 6), 0, (.8, 1, .75), .02, (0, 5, 0))

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, 0, .9))
        SG.act(t, .75 + .30 * k, .30 + .6 * k, .15 + .6 * seg(u, .5, .9), (.2, -.9), .3)
        BY.act(lt, (-.2, .9), 1.1, .3 + .2 * abs(math.sin(lt * 9)), .15 * math.sin(lt * 20))
        LD.location, LD.rotation_euler = (1.15 + .03 * math.sin(lt * 18), 4.55, 1.42), (-.25 + .05 * math.sin(lt * 23), .10, 0)
        s = math.sin(lt * 2.4)
        zi(T, t, z, (.60, -.10, 1.50 + .04 * s, -1.6, .1), (-.58, -.14, 1.44 - .04 * s, -1.6, .1), ease(seg(u, .05, .25)), yaw=-.12 + .5 * seg(u, .55, .68), brows=.8, blink=lt - 1.1, tilt=.04 * s)
        g = (d[:, 0] + lt * 1.4) % 1
        RN.set(np.column_stack([4 - 8 * g + 3 * (d[:, 3] - .5), .2 + 7 * d[:, 1], 3.6 * d[:, 2] - .8 * g + .4]), .004 + .006 * d[:, 3])
        f = max(math.exp(-((u - .34) / .012) ** 2), .7 * math.exp(-((u - .39) / .010) ** 2))
        zp.data.energy = 3.0 * f
        cam((lerp(-1.5, .55, ease(u)), lerp(-1.3, -1.0, u), lerp(1.15, .95, u)), (.18, 4, lerp(1.55, 1.85, u)), 22, roll=lerp(-.08, .09, u))
        return {}
    return anim
