"""FILM 18, scene 2: the man and the chair.

Lines: 0 Z we ask the witnesses first; this is a man called Semenov, he was sitting at breakfast | 1 B and how far was he from the place? | 2 Z more than sixty kilometres | 3 B then he is a witness who saw nothing! | 4 Z he saw the sky split in two, and fire over the wood! (hot wind; a deep blow; the chair flies) |
5 B where has the man gone? | 6 Z he flew several metres from his chair! | 7 B and the tea? did the tea fall? | 8 Z Burghi! there were tents that flew with the people in them | 9 B oh dear; this culprit is very strong
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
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
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "APS News 2018"), (2, 2, "Scientific American"), (4, 4, "Scientific American"), (6, 6, "APS News 2018"), (8, 8, "arXiv 2024")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_porch)), dict(t0=w(0) + .5 * (e(0) - w(0)), f=live(s_table)), dict(t0=w(1) - .3, f=live(s_tape)), dict(t0=w(2) - .3, f=live(s_road)), dict(t0=w(3) - .3, f=live(s_doubt)), dict(t0=w(4) - .3, f=live(s_split)), dict(t0=e(4) + .1, f=live(s_blow)),
            dict(t0=w(5) - .3, f=live(s_where)), dict(t0=w(6) - .3, f=live(s_flies)), dict(t0=w(7) - .3, f=live(s_tea)), dict(t0=w(8) - .3, f=live(s_tents)), dict(t0=w(9) - .3, f=live(s_strong))]


def house(x=0., y=0.):
    """The trading post: log walls, a porch with carved posts, windows with ochre shutters. The porch floor is at z = .35, from y to y + 2."""
    lg, tr = R.mat("log", (.30, .15, .055), .9, bump=.9, bscale=9, col2=(.18, .085, .032), cscale=2), R.mat("trm", (.62, .30, .04), .6, bump=.3, bscale=30)
    E = K.empty("hs", (x, y, 0))
    for i in range(13):
        K.tube("lw", [(-3.6, 2.1, .45 + .235 * i), (3.6, 2.1, .45 + .235 * i)], .125, lg, E)
    for s in (-1, 1):
        for i in range(13):
            K.tube("lw", [(s * 3.35, 1.7, .56 + .235 * i), (s * 3.35, 2.6, .56 + .235 * i)], .12, lg, E)
    for i in range(14):
        K.prim("cube", "pf", R.mat("pfl", (.36, .20, .080), .8, bump=.6, bscale=12), E, loc=(-3.35 + .515 * i, 1., .30), scale=(.245, 1.05, .04), size=2, bevel=.01)
    for px in (-3.4, -1.25, 1.25, 3.4):
        V.lathe("po", [(.10, 0), (.10, .3), (.06, .36), (.10, .55), (.055, .75), (.055, 1.7), (.10, 1.85), (.06, 1.95), (.11, 2.2)], tr, E, n=30).location = (px, .05, .34)
    K.prim("cube", "rf", R.mat("rof", (.13, .10, .055), .95, bump=1., bscale=12), E, loc=(0, .95, 2.86), rot=(-.30, 0, 0), scale=(3.9, 1.45, .06), size=2, bevel=.03)
    for i in range(30):
        K.prim("cone", "lc", tr, E, loc=(-3.75 + .259 * i, -.42, 2.35), rot=(PI, 0, 0), radius1=.085, radius2=.0, depth=.19, vertices=4)
    for wx in (-2.1, 2.1):
        K.prim("cube", "wi", R.mat("wng", (.9, .55, .16), .15, emit=(1, .58, .18), es=.5, coat=1.), E, loc=(wx, 1.97, 1.55), scale=(.36, .02, .42), size=2)
        for q in (-1, 1):
            K.prim("cube", "sh", tr, E, loc=(wx + q * .56, 1.95, 1.55), scale=(.18, .03, .44), size=2, bevel=.01)
        A.frame([(wx - .37, 1.93, 1.12), (wx + .37, 1.93, 1.12), (wx + .37, 1.93, 1.98), (wx - .37, 1.93, 1.98), (wx - .37, 1.93, 1.12)], .03, tr, E)
        A.frame([(wx, 1.94, 1.12), (wx, 1.94, 1.98)], .018, tr, E)
    K.prim("cube", "dr", R.mat("dor", (.05, .22, .09), .6, bump=.5, bscale=14), E, loc=(0, 1.98, 1.25), scale=(.44, .04, .92), size=2, bevel=.02)
    return E


def samovar(par=None, loc=(0, 0, 0), s=1.):
    E = K.empty("sm", loc, par)
    E.scale = (s,) * 3
    V.lathe("sm", [(.12, 0), (.13, .03), (.06, .06), (.06, .10), (.13, .16), (.165, .30), (.15, .42), (.10, .47), (.11, .50), (.06, .55), (.055, .60), (.085, .64), (.085, .66), (0, .66)], A.BRASS(), E, n=60)
    for q in (-1, 1):
        K.tube("sm", [(q * .15, 0, .38), (q * .22, 0, .40), (q * .22, 0, .30), (q * .16, 0, .27)], .012, A.BLACK(), E)
    K.tube("sm", [(0, -.14, .17), (0, -.21, .17), (0, -.225, .13)], .014, A.BRASS(), E)
    V.lathe("sm", [(.03, 0), (.075, .02), (.085, .08), (.05, .12), (.02, .13), (0, .14)], R.mat("tpt", (.55, .16, .02), .25, coat=1.), E, n=40).location = (0, 0, .665)
    return E


def breakfast(par=None, loc=(0, 0, 0)):
    """A round table with a cloth, samovar, tea glass, bread. Top at z = .72."""
    E = K.empty("bt", loc, par)
    V.lathe("bt", [(.20, 0), (.05, .06), (.05, .60), (.12, .69)], A.WOOD(), E, n=40)
    V.lathe("cl", [(0, .725), (.42, .725), (.46, .69), (.49, .50), (.50, .46)], R.mat("clo", (.68, .54, .28), .9, bump=.3, bscale=60), E, n=120, wave=.03, k=14)
    samovar(E, (-.14, .08, .725), .85)
    K.prim("uv_sphere", "br", R.mat("brd", (.46, .20, .05), .8, bump=.6, bscale=16), E, loc=(.20, .16, .76), scale=(.15, .10, .06), segments=40, ring_count=20)
    return E


def glass(par=None, loc=(0, 0, 0)):
    E = K.empty("tg", loc, par)
    V.lathe("tg", [(0, .01), (.030, .01), (.035, .12), (.037, .12), (.033, 0), (0, 0)], K.pbr("tgg", (.95, 1, .85), .02, coat=.4, alpha=.10), E, n=36)
    K.prim("cylinder", "tg", R.mat("tea", (.42, .10, .008), .05, coat=1., emit=(.62, .16, .01), es=.55), E, loc=(0, 0, .05), radius=.030, depth=.08, vertices=36)
    K.prim("torus", "tg", A.BRASS(), E, loc=(0, 0, .035), major_radius=.036, minor_radius=.006, major_segments=36)
    return E


def chair(par=None, loc=(0, 0, 0)):
    E = K.empty("chr", loc, par)
    K.prim("cube", "ch", A.WOOD(), E, loc=(0, 0, .44), scale=(.22, .21, .022), size=2, bevel=.012)
    for a in (-1, 1):
        for b_ in (-1, 1):
            K.tube("ch", [(a * .19, b_ * .18, .44), (a * .21, b_ * .20, 0)], .022, A.WOOD(), E)
        K.tube("ch", [(a * .19, .19, .44), (a * .19, .24, .98)], .022, A.WOOD(), E)
    for z_ in (.62, .78, .94):
        K.tube("ch", [(-.19, .215 + .05 * (z_ - .6), z_), (0, .235 + .05 * (z_ - .6), z_ + .015), (.19, .215 + .05 * (z_ - .6), z_)], .020, A.WOOD(), E)
    return E


def semenov(loc=(0, 0, 0), rot=0.):
    return A.Man(loc, rot, coat=(.50, .15, .025), hat=None, beard=(.42, .20, .05))


def wood_behind(look="dawn", seed=3):
    A.air(look)
    h = A.ground((160, 160), 40, .10, seed)
    A.Wood(170, seed, (-26, 26, 5, 34), h=(3.2, 5.2))
    return h


def s_porch(S, T):
    """We ask the witnesses first. A log house with a carved porch in the morning sun, steam from the samovar; Ziad comes with a note book, the camera goes with him to a red bearded man at a table."""
    wood_behind()
    house(0, 1.2)
    breakfast(None, (.15, 2.0, .34))
    glass(None, (.02, 1.72, 1.065))
    chair(None, (.95, 2.1, .34))
    P = semenov((.95, 2.05, .06), -1.1)
    P.sit(.42)
    z = A.ziad((-1.7, .3, 0), 0)
    ST = W.Dots(60, (.9, .8, .6), .3, "stm")
    q = np.random.default_rng(3).random((60, 4))
    A.key(1.2, (0, 1.6, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, 0, .7))
        z.location = (lerp(-2.6, -.95, k), lerp(-.8, .55, k), 0)
        z.rotation_euler.z = lerp(PI + .6, PI - .75, k)
        s = math.sin(lt * 7) * (1 - k)
        zi(T, t, z, (.30, -.30 - .10 * s, 1.02, -1.4, .7), (-.34, -.10 + .14 * s, .90, -.5, .4), 1., brows=.35, blink=9)
        z.location.z = .02 * abs(s)
        P.look(-.4, 0, .1 if 1.0 < lt < 1.1 else 1)
        P.arm(-1, (-.18, -.34, 1.02 + .10 * max(0, math.sin(lt * 1.6))))
        P.arm(1, (.22, -.36, .86))
        f = (lt * .5 + q[:, 0]) % 1
        ST.set(np.column_stack([.03 + .10 * np.sin(f * 7 + q[:, 1] * 6) * f, 2.07 + .06 * q[:, 2], 1.75 + .8 * f]), .016 * (1 - f) * q[:, 3] + 1e-5)
        cam((lerp(-3.4, -.35, ease(u)), lerp(-3.2, -1.5, ease(u)), lerp(1.0, 1.55, u)), (lerp(-.4, .35, u), 1.7, lerp(1.3, 1.15, u)), 24, roll=lerp(-.07, .04, u))
        return {}
    return anim


def s_table(S, T):
    """He was sitting at breakfast. Over the edge of the table: the tea glass glows like amber, he drops in one, two, three lumps of sugar, stirs, very content."""
    wood_behind()
    house(0, 1.2)
    breakfast(None, (.0, 2.0, .34))
    G = glass(None, (-.02, 1.70, 1.065))
    chair(None, (.10, 2.75, .34))
    P = semenov((.10, 2.70, .06), 0)
    P.sit(.42)
    SG = [K.prim("cube", "sg", A.CREAM(), None, scale=(.016, .016, .013), size=2, bevel=.003) for _ in range(3)]
    A.key(1.2, (0, 2.0, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 8)
        k = 0
        for i, o in enumerate(SG):
            f = seg(u, .10 + .18 * i, .20 + .18 * i)
            o.location = (.0 + .10 * (1 - f), 1.72, 1.42 - .30 * f * f) if 0 < f < 1 else (0, 0, -9)
            k = max(k, math.sin(PI * seg(u, .04 + .18 * i, .20 + .18 * i)))
        P.arm(-1, (-.18 + .02 * s, -.62, 1.10 + .10 * k))
        P.arm(1, (.30, -.44, .98))
        P.H.rotation_euler = (.16, .05 * math.sin(lt * 2), 0)
        P.look(-.2, -.6 * (u < .7), 1, .25 * (u > .7))
        cam((lerp(.75, -.35, ease(u)), lerp(.95, 1.15, u), lerp(1.28, 1.42, u)), (.02, 2.1, lerp(1.24, 1.32, u)), 27, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_tape(S, T):
    """And how far was he from the place? Burghi runs with the end of a tape measure from the porch out into the wood, trips, runs on; the reel on the table spins so fast that it smokes."""
    wood_behind()
    house(1.4, 3.2)
    b = A.burghi()
    RL = K.empty("rl", (.95, .15, .86))
    K.prim("cylinder", "rl", R.mat("ylw", (.68, .30, .02), .4, coat=.6), RL, rot=(PI / 2, 0, 0), radius=.20, depth=.10, vertices=60, bevel=.02)
    SP = K.empty("spk", (0, -.055, 0), RL)
    K.prim("cylinder", "rl", A.BRASS(), SP, rot=(PI / 2, 0, 0), radius=.06, depth=.02, vertices=40)
    K.tube("rl", [(0, -.01, 0), (.12, -.01, 0), (.12, -.05, 0)], .014, A.BRASS(), SP)
    V.lathe("st", [(.24, 0), (.20, .05), (.05, .10), (.05, .62), (.12, .66), (0, .66)], A.WOOD(), None, n=40).location = (.95, .15, 0)
    n = 40
    TP = M.sheet("tp", n, 2, lambda a, b_: (0, 0, 0), R.mat("ylt", (.74, .46, .08), .6), None)
    PW = W.Dots(180, (.7, .6, .4), .2, "pw")
    q = np.random.default_rng(3).random((180, 4))
    A.key(1.2, (0, .6, 1.1))

    def anim(t, lt, u):
        k = seg(u, .0, .95)
        x, y = lerp(.45, -2.9, k), lerp(.6, 3.2, k ** 1.3)
        s = math.sin(lt * 13)
        tr = math.sin(PI * seg(u, .42, .55))
        bu(T, t, lt, b, x, y, lerp(-1.1, -2.2, k) + .9 * (u > .8), z=.05 * abs(s) + .25 * tr, look=(.4, 0), wide=.7, brow=.4, tilt=.10 * s, arms=(1.3 + .4 * s, 1.9), blink=9)
        b.rotation_euler.x = .15 + .5 * tr
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        a = Vector((.95, .15, 1.05))
        v = []
        for d in (-.028, .028):
            for i in range(n):
                f = i / (n - 1)
                p = a.lerp(h, f)
                p.z -= .5 * math.sin(PI * f) * (.3 + .7 * k) - .03 * math.sin(f * 30 + lt * 30) * math.sin(PI * f)
                v.append(p + Vector((0, 0, d)))
        A.put(TP, v)
        SP.rotation_euler.y = -lt * 22
        RL.rotation_euler.y = .05 * s
        f = (lt * 1.2 + q[:, 0]) % 1
        PW.set(np.column_stack([.95 + .3 * (q[:, 1] - .5) + .3 * f, .15 + .1 * q[:, 2], 1.0 + .8 * f]), .03 * q[:, 3] * (1 - f) * seg(u, .3, .7) + 1e-5)
        cam((lerp(1.9, .9, ease(u)), lerp(-1.6, -1.9, u), lerp(1.0, 1.5, u)), (lerp(.5, -.5, u), lerp(.6, 1.6, u), lerp(1.0, .95, u)), 23, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_road(S, T):
    """More than sixty kilometres. The camera flies the way back: from the small house over wood, river, hills, wood, on and on, until far away one white column of smoke stands at the horizon."""
    A.air("dawn")
    h = A.ground((420, 420), 170, .9, 8, n=220)
    zf = lambda x, y: h(x, y - 170)
    riv = lambda y: 7 * math.sin(y * .045) + 3
    A.Wood(1700, 9, (-46, 46, 6, 175), h=(2.4, 4.2), z=zf, avoid=lambda x, y: abs(x - riv(y)) < 3.2)
    v = []
    for i in range(170):
        y = -10 + 200 * i / 169
        for s in (-1, 1):
            v.append((riv(y) + s * 2.7, y, .35))
    K.mesh("rv", v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(169)], A.WATER(), None)
    SM = W.Dots(900, (.62, .44, .24), .25, "sm")
    q = np.random.default_rng(3).random((900, 4))
    l = K.light("POINT", (-6, 190, 14), 260000, (1, .52, .14), 5)

    def anim(t, lt, u):
        f = (lt * .10 + q[:, 0]) % 1
        an = 2 * PI * q[:, 1]
        r = (1.6 + 9 * f ** 2.4) * np.sqrt(q[:, 2])
        SM.set(np.column_stack([-6 + r * np.cos(an), 192 + r * np.sin(an), 3 + 42 * f]), .5 + 1.3 * q[:, 3] * (.4 + f))
        y = lerp(-6, 118, ease(u) ** 1.1)
        cam((riv(y) * .8 + 1, y, lerp(3.2, 7.5, math.sin(PI * min(1, u * 1.1)) * .8 + .1)), (riv(y + 34) * .7 - 1.5, y + 40, lerp(2.5, 7, u)), 23, roll=.16 * math.cos(y * .045) * -1)
        return {}
    return anim


def s_doubt(S, T):
    """Then he is a witness who saw nothing! Burghi sits down opposite him, leans forward till bowler and beard touch, and shines a lamp in his face; the man goes on stirring."""
    wood_behind()
    house(0, 1.2)
    breakfast(None, (.0, 2.0, .34))
    glass(None, (.10, 1.78, 1.065))
    chair(None, (.78, 2.05, .34))
    P = semenov((.78, 2.0, .06), -1.35)
    P.sit(.42)
    b = A.burghi()
    LM = K.empty("lm", (0, 0, 0))
    V.lathe("lm", [(.09, 0), (.07, .08), (.03, .14), (.03, .24), (0, .24)], A.BRASS(), LM, n=40)
    K.prim("cylinder", "lm", A.AMBER(3.), LM, loc=(0, 0, .0), radius=.08, depth=.01, vertices=40)
    l = K.light("SPOT", (0, 0, 0), 60, (1, .82, .46), .04, (0, 0, 0), None, 50, .5)
    A.key(1.1, (0, 1.8, 1.4))

    def anim(t, lt, u):
        k = ease(seg(u, .05, .35))
        s = math.sin(lt * 3)
        bu(T, t, lt, b, lerp(-.85, -.42, k), 1.75, .95, z=.34 + .12 * k, look=(.5, .1), wide=.4, brow=.9, tilt=.10 * k + .05 * s, nod=.04, arms=(1.2, 2.0), blink=9)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        t_ = P.E.matrix_world @ Vector((0, -.1, 1.52))
        LM.location = h + Vector((0, 0, .06))
        d = (t_ - LM.location).normalized()
        LM.rotation_euler = (-d).to_track_quat("Z", "Y").to_euler()
        l.location = LM.location + d * .05
        l.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
        P.arm(-1, (-.10 + .02 * math.sin(lt * 9), -.42, 1.06))
        P.arm(1, (.20, -.36, .88))
        P.look(-.2, .1, .35, 0)
        P.H.rotation_euler = (0, .04 * s, .25)
        cam((lerp(-.6, .5, ease(u)), lerp(-.35, .0, u), lerp(1.3, 1.6, u)), (.16, 1.9, lerp(1.45, 1.50, u)), 25, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_split(S, T):
    """He saw the sky split in two, and fire over the wood! From behind the man's head: a line of light runs down the sky like a crack in a plate; it opens; orange pours over the tips of the trees."""
    A.air("dawn", .5)
    A.ground((200, 200), 60, .3, 5)
    A.Wood(520, 5, (-34, 34, 7, 56), h=(3.0, 5.0))
    P = semenov((-.75, 1.0, -.35), PI)
    n = 60
    ga = K.pbr("gap", (1, .55, .12), .5, emit=(1, .50, .08), es=3.2)
    GP = M.sheet("gp", n, 9, lambda a, b_: (0, 0, 0), ga, None)
    FR = W.Dots(900, (1, .38, .04), 2.4, "fr")
    q = np.random.default_rng(3).random((900, 4))
    l = K.light("AREA", (4, 60, 26), 0, (1, .46, .10), 26, (0, 0, 1))
    A.key(.6, (-.7, .8, 1.2))

    def anim(t, lt, u):
        L_ = ease(seg(u, .06, .34))
        op = ease(seg(u, .30, .85))
        v = []
        for j in range(9):
            for i in range(n):
                f = i / (n - 1)
                g = min(f, L_)
                cx = 10 + 8 * (1 - g) + 1.3 * math.sin(g * 17) + .6 * math.sin(g * 41)
                w = (.12 + 8.5 * op * (.35 + g) * (1 - .4 * math.sin(g * 23) ** 2 * .4)) * (g < L_ or f <= L_)
                v.append((cx + w * (j / 8 - .5) + .5 * op * math.sin(g * 31) * (j in (0, 8)), 108, lerp(66, 4, g)))
        A.put(GP, v)
        ga.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 2.4 + 1.2 * op + .3 * math.sin(lt * 20)
        f = (lt * .7 + q[:, 0]) % 1
        x = -26 + 52 * q[:, 1]
        FR.set(np.column_stack([x, 40 + 14 * q[:, 2], 3.8 + 6.5 * f * (.4 + .6 * np.sin(x * .4 + lt) ** 2)]), (.10 + .55 * q[:, 3]) * (1 - f) * op * (np.abs(x) < 30 * op) + 1e-5)
        l.data.energy = 90000 * op
        P.look(0, 0)
        up = ease(seg(u, .32, .46))
        P.arm(1, (.32, lerp(-.1, -.30, up), lerp(.8, 1.70, up)))
        P.arm(-1, (-.32, lerp(-.1, -.26, up), lerp(.8, 1.62, up)))
        P.H.rotation_euler = (-.22 * up, 0, 0)
        cam((lerp(-1.7, .2, ease(u)), lerp(-1.6, -2.0, u), lerp(1.05, 1.35, u)), (lerp(1.2, 1.5, u), 20, lerp(6.4, 7.2, u)), 21, roll=lerp(-.05, .07, u))
        return {}
    return anim


def s_blow(S, T):
    """A hot wind. First the table cloth stands up, the spoon, the beard; then nothing; then the deep blow: the picture jumps, man and chair leave to the left, one by one; the table with the samovar stays, quite still."""
    wood_behind()
    house(0, 1.2)
    breakfast(None, (.35, 2.0, .34))
    G = glass(None, (.12, 1.74, 1.065))
    CH = chair(None, (-.62, 2.05, .34))
    P = semenov((-.62, 2.0, .06), 1.2)
    P.sit(.42)
    LV = W.Dots(500, (.55, .26, .05), .3, "lv")
    q = np.random.default_rng(3).random((500, 4))
    l = K.light("AREA", (6, 0, 3), 0, (1, .55, .18), 2, (0, 2, 1.2))
    A.key(1., (0, 1.8, 1.2))

    def anim(t, lt, u):
        w = ease(seg(u, .05, .25)) * (1 - .6 * seg(u, .36, .44))
        f = seg(u, .48, .74)
        g = seg(u, .52, .84)
        P.E.location = (-.62 - 4.6 * f, 2.0 - .3 * f, .06 + 1.9 * math.sin(PI * min(1, f * .8)))
        P.E.rotation_euler = (0, -2.6 * f, 1.2)
        CH.location = (-.62 - 4.8 * g, 2.05, .34 + 1.4 * math.sin(PI * min(1, g * .9)))
        CH.rotation_euler = (0, -4.2 * g, 0)
        P.arm(-1, (-.30, -.30, 1.0 + .7 * (f > 0)))
        P.arm(1, (.30, -.30, .95 + .7 * (f > 0)))
        P.look(.6, .1, 1.3 if u > .3 else 1, .8 * (u > .46))
        P.H.rotation_euler = (0, 0, -.7 * ease(seg(u, .1, .25)))
        G.location.x = .12
        G.rotation_euler = (0, -.10 * w * math.sin(lt * 20), 0)
        a = (lt * (.6 + 1.6 * w) + q[:, 0]) % 1
        k = max(w * .5, float(u > .47))
        LV.set(np.column_stack([5 - 11 * a, .3 + 3.4 * q[:, 1], .3 + 2.2 * q[:, 2] + .3 * np.sin(a * 14 + 6 * q[:, 3])]), .008 + .026 * q[:, 3] * k)
        l.data.energy = 700 * w
        sh = math.exp(-max(0, u - .48) * 12) * (u > .48)
        cam((lerp(.5, -.1, ease(u)) + .10 * sh * math.sin(lt * 70), lerp(-1.9, -2.3, u), lerp(1.3, 1.45, u) + .10 * sh * math.sin(lt * 53)), (-.12, 1.9, 1.20), 23, roll=lerp(.03, -.03, u) + .08 * sh * math.sin(lt * 61))
        return {}
    return anim


def s_where(S, T):
    """Where has the man gone? Burghi, his tie blown up over his face, looks under the table cloth, into the samovar, into the sugar bowl."""
    wood_behind()
    house(0, 1.2)
    TB = breakfast(None, (.0, 2.0, .34))
    glass(None, (.24, 1.76, 1.065))
    b = A.burghi()

    A.key(1.1, (0, 1.8, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .40, .55))
        s = math.sin(lt * 6)
        bu(T, t, lt, b, lerp(.62, -.10, k), lerp(1.55, 2.50, k) if k < 1 else 2.50, lerp(.35, .0, k), z=.34 + lerp(-.12, .28, k), look=(-.3 * (1 - k) + .5 * math.sin(lt * 5) * k, -.7), wide=1., brow=-.4, nod=.16, tilt=.14 * s, arms=(1.5, 1.5), blink=lt - .8)
        cam((lerp(1.2, -.6, ease(u)), lerp(.0, -.2, u), lerp(.95, 1.75, u)), (.05, 2.0, lerp(1.10, 1.45, u)), 25, roll=lerp(.10, -.07, u))
        return {}
    return anim


def s_flies(S, T):
    """He flew several metres from his chair! In slow motion, over the garden fence: the man with a spoon in his hand turns in the air, over a hen, a bucket, a cabbage bed; Ziad walks along below and measures with his steps."""
    wood_behind()
    house(3.6, 4.2)
    P = semenov((0, 0, 0), 0)
    P.walk(0, 0)
    K.tube("sp", [(0, 0, 0), (0, -.05, .16)], .010, A.BRASS(), P.E).location = (.36, -.38, 1.10)
    for i in range(16):
        K.prim("cube", "fe", R.mat("fnc", (.44, .27, .11), .9, bump=.6, bscale=20), None, loc=(-3.2 + .42 * i, 2.9, .38), scale=(.07, .018, .38 + .05 * (i % 2)), size=2, bevel=.01)
    for z_ in (.25, .55):
        K.tube("fe", [(-3.4, 2.93, z_), (3.4, 2.93, z_)], .025, R.mat("fnc", (.44, .27, .11), .9, bump=.6, bscale=20), None)
    CB = R.mat("cab", (.13, .30, .07), .7, bump=.6, bscale=8)
    for i in range(12):
        x, y = -2.6 + .95 * (i % 6), 1.6 + .75 * (i // 6)
        for j in range(3):
            K.prim("uv_sphere", "ca", CB, None, loc=(x + .05 * math.cos(j * 2.1), y + .05 * math.sin(j * 2.1), .10 + .03 * j), rot=(j, j * 1.3, 0), scale=(.18 - .03 * j, .16 - .03 * j, .13), segments=24, ring_count=14)
    z = A.ziad((-1.8, .75, 0), 0)
    A.key(1.2, (0, 1.3, 1.3))

    def anim(t, lt, u):
        x = lerp(2.4, -2.0, u)
        P.E.location = (x, 1.75, .55 + 1.25 * math.sin(PI * (.12 + .66 * u)))
        P.E.rotation_euler = (0, -PI / 2 - 1.4 * u, .25)
        P.arm(1, (.38, -.34, 1.12 + .05 * math.sin(lt * 6)))
        P.arm(-1, (-.42, -.2, 1.25 + .10 * math.sin(lt * 5)))
        P.look(0, .3, 1.25, .7)
        zx = lerp(2.0, .55, u)
        z.location = (zx, .60, 0)
        z.rotation_euler.z = -PI / 2 + .35
        s = math.sin(lt * 5)
        zi(T, t, z, (.32, -.30 + .1 * s, .95, -1.0, .5), (-.30, -.42, 1.25 + .04 * s, -1.8, .3), 1., brows=.5, yaw=.45, pitch=-.16, blink=9)
        cam((lerp(1.3, -.6, u), lerp(-2.7, -2.4, u), lerp(1.0, 1.35, u)), (lerp(1.0, -.6, u), 1.4, lerp(1.30, 1.35, u)), 24, roll=lerp(-.07, .07, u))
        return {}
    return anim


def s_tea(S, T):
    """And the tea? Did the tea fall? Extreme close up: the tea glass trembles, rings run in the amber; Burghi's eye behind it as large as a plate; not one drop."""
    wood_behind()
    house(0, 1.2)
    breakfast(None, (.0, 2.0, .34))
    G = glass(None, (.0, 1.64, 1.065))
    RG = [K.prim("torus", "rg", R.mat("trg", (.75, .28, .04), .05, coat=1., emit=(.8, .30, .04), es=.3), G, loc=(0, 0, .0905), major_radius=1, minor_radius=.0012, major_segments=40) for _ in range(3)]
    b = A.burghi()
    A.key(1.2, (0, 1.8, 1.3))

    def anim(t, lt, u):
        bu(T, t, lt, b, .02, 2.42, 0, z=.02, look=(0, -.2), wide=1.1, brow=-.5, tilt=.07 * math.sin(lt * 3), arms=(.9, .9), blink=lt - 1.0)
        for i, o in enumerate(RG):
            f = (lt * 1.1 + i / 3) % 1
            o.scale = (.004 + .024 * f, .004 + .024 * f, 1)
        G.rotation_euler = (.02 * math.sin(lt * 31), .02 * math.sin(lt * 27), 0)
        cam((lerp(.30, -.14, ease(u)), lerp(.98, 1.12, u), lerp(1.12, 1.24, u)), (.005, 1.8, lerp(1.17, 1.21, u)), 30, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_tents(S, T):
    """There were tents that flew with the people in them. Over the wood sail three pointed tents of birch bark like bells; under each a pair of boots kicks; a kettle, a coat, a dog on a sledge fly after them."""
    A.air("dawn")
    A.ground((200, 200), 60, .3, 5)
    A.Wood(420, 12, (-30, 30, 4, 52), h=(2.4, 4.0))
    bk = R.mat("bir", (.62, .50, .30), .85, bump=.7, bscale=7, col2=(.28, .17, .08), cscale=5)
    TN = []
    for i in range(3):
        E = K.empty("tn", (0, 0, 0))
        V.lathe("tn", [(.86, 0), (.80, .10), (.10, 1.55), (.06, 1.60)], bk, E, n=16)
        for j in range(8):
            a = j * PI / 4
            K.tube("tn", [(.80 * math.cos(a), .80 * math.sin(a), .02), (0, 0, 1.55), (-.14 * math.cos(a), -.14 * math.sin(a), 1.86)], .018, A.BARK(), E)
        for r in (.45, .95):
            K.prim("torus", "tn", A.RUST(), E, loc=(0, 0, r), major_radius=.80 - .48 * r + .03, minor_radius=.022, major_segments=60)
        P = A.Man((0, 0, -.80), 0, coat=((.16, .10, .045), (.05, .18, .10), (.46, .20, .03))[i], hat="scarf" if i == 1 else "ear", s=.80)
        P.E.parent = E
        TN.append((E, P))
    KT = K.empty("kt", (0, 0, 0))
    V.lathe("kt", [(0, 0), (.14, 0), (.17, .10), (.13, .22), (.05, .25), (0, .27)], A.BLACK(), KT, n=40)
    K.tube("kt", [(-.15, 0, .16), (0, 0, .42), (.15, 0, .16)], .012, A.STEEL(), KT)
    LV = W.Dots(420, (.50, .30, .08), .25, "lv")
    q = np.random.default_rng(3).random((420, 4))
    K.light("AREA", (-3, -4, 5), 620, (1, .78, .44), 2, (0, 2.5, 2.6)).visible_glossy = False

    def anim(t, lt, u):
        for i, (E, P) in enumerate(TN):
            x = lerp(3.4, -3.2, u) + (0, 2.1, -1.9)[i]
            E.location = (x, (2.6, 4.2, 5.4)[i], (2.2, 3.0, 3.4)[i] + .25 * math.sin(lt * 2 + i * 2))
            E.rotation_euler = (.12 * math.sin(lt * 1.7 + i), -.30 + .16 * math.sin(lt * 2.1 + i), lt * .6 + i)
            P.walk(lt * 11 + i, 1.)
            P.E.location.z -= .80
        KT.location, KT.rotation_euler = (lerp(4.6, -2.2, u), 1.7, 1.75 + .4 * math.sin(lt * 1.6)), (lt * 2, lt * 1.3, 0)
        a = (lt * .8 + q[:, 0]) % 1
        LV.set(np.column_stack([8 - 16 * a, .5 + 7 * q[:, 1], .6 + 4.4 * q[:, 2] + .4 * np.sin(a * 11 + q[:, 3] * 6)]), .010 + .024 * q[:, 3])
        cam((lerp(-.8, .6, ease(u)), lerp(-3.4, -3.0, u), lerp(1.2, 1.8, u)), (.05, 3, lerp(2.5, 2.6, u)), 22, roll=lerp(.10, -.09, u))
        return {}
    return anim


def s_strong(S, T):
    """Oh dear. This culprit is very strong. The table is alone on the porch; Burghi carefully ties himself to the porch post with his own form, three times round, and makes a bow."""
    wood_behind()
    house(0, 1.2)
    b = A.burghi()
    n = 120
    RB = M.sheet("rb", n, 4, lambda a, b_: (0, 0, 0), A.PAPER(), None)
    BW = [K.tube("bw", [(0, 0, 0)] * 5, .020, A.PAPER(), None) for _ in (0, 1)]
    A.key(1.2, (1.25, 1.0, 1.2))
    px, py = 1.25, 1.08

    def anim(t, lt, u):
        s = math.sin(lt * 9)
        bu(T, t, lt, b, px - .02, py, .1 + .06 * s * (u < .7), z=.34, look=(.4 * math.sin(lt * 3), 0), wide=1., brow=-.8, tilt=.05 * s, arms=(.5, .5), blink=lt - 1.3)
        k = ease(seg(u, .04, .66))
        v = []
        for j in range(4):
            for i in range(n):
                f = k * i / (n - 1)
                a = 2 * PI * 3.2 * f - 1.2
                r = .345 + .004 * math.sin(i)
                v.append((px + r * math.cos(a), py + r * .96 * math.sin(a), .34 + .52 + .36 * f + .10 * (j / 3 - .5)))
        A.put(RB, v)
        g = ease(seg(u, .66, .82))
        for sd, c in zip((-1, 1), BW):
            A.pts(c, [Vector((px, py - .36, 1.12)) + Vector((sd * g * a, -.02, g * b_)) for a, b_ in ((0, 0), (.13, .10), (.22, .02), (.13, -.07), (0, 0))])
        cam((lerp(.2, 1.7, ease(u)), lerp(-1.5, -1.1, u), lerp(1.2, 1.55, u)), (px - .05, 1.1, 1.32), 25, roll=lerp(-.08, .07, u))
        return {}
    return anim
