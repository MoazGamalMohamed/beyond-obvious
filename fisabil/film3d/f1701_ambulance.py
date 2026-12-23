"""FILM 17, scene 1: an ambulance on the ice.

Lines: (wind; one red drop; a siren that sings out of tune) 0 B make way! Dr Burghi is here! | 1 Z this is the patient: a glacier at the end of the world | 2 B it bleeds! | 3 Z it has done so for more than a hundred years | 4 B a whole century?! and no doctor came? | 5 Z many came; most of them were wrong |
6 B how long is this wound? | 7 Z like a house of five floors | 8 B don't be afraid, my friend the ice; I have a sticking plaster! (it slides down; plop) | 9 B I shall need a bigger one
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
SOURCES = [(3, 3, "BBC Wildlife 2026"), (7, 7, "BBC Wildlife 2026")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_drop)), dict(t0=2.6, f=live(s_climb)), dict(t0=w(0) - .3, f=live(s_ride)), dict(t0=w(1) - .3, f=live(s_patient)), dict(t0=w(2) - .3, f=live(s_bleed)), dict(t0=w(3) - .3, f=live(s_along)), dict(t0=w(4) - .3, f=live(s_century)), dict(t0=w(5) - .3, f=live(s_many)),
            dict(t0=w(6) - .3, f=live(s_measure)), dict(t0=w(7) - .3, f=live(s_house)), dict(t0=w(8) - .3, f=live(s_plaster)), dict(t0=e(8) + .15, f=live(s_slide)), dict(t0=w(9) - .3, f=live(s_bigger))]


def s_drop(S, T):
    """White silence. One deep red drop hangs on an icicle, trembles, shows the whole white country upside down in itself, falls; it opens on the ice like a flower. A second one."""
    M.air("day")
    K.terrain("fl", M.SNOW(), (6, 6), 160, lambda x, y: .05 * K.fbm(x * 2, y * 2, 4, 4), None)
    for i, (x, y, h, r) in enumerate(((0, .0, 1.05, .10), (-.42, .25, .8, .08), (.40, .30, .7, .07), (-.85, .6, 1.0, .11), (.9, .7, 1.1, .12))):
        V.lathe("ic", [(0, 1.6 - h), (.012, 1.62 - h), (r * .45, 1.95 - h * .7), (r, 1.95), (r * 2.4, 2.25)], M.DEEP(), None, n=40).location = (x, y, 0)
    rd = M.RED()
    DR = [K.prim("uv_sphere", "dp", rd, None, radius=.055, segments=50, ring_count=30) for _ in range(2)]
    FL = [K.mesh("sp", [(0, 0, 0)] * 721, [(0, 1 + i, 1 + (i + 1) % 72) for i in range(72)] + [(1 + j * 72 + i, 1 + (j + 1) * 72 + i, 1 + (j + 1) * 72 + (i + 1) % 72, 1 + j * 72 + (i + 1) % 72) for j in range(9) for i in range(72)], rd, None) for _ in range(2)]
    CR = W.Dots(40, (.50, .02, .006), .1, "cr")
    q = np.random.default_rng(3).random((40, 3))

    def anim(t, lt, u):
        P, Rr = np.zeros((40, 3)), np.zeros(40)
        for k, (t0, x) in enumerate(((.75, 0.), (1.95, .02))):
            g = lt - t0
            zz = .50 - 4.2 * max(0, g) ** 2
            s = ease(seg(g, -.7, -.05))
            on = zz > .05
            DR[k].location = (x, 0, zz + .015 * math.sin(lt * 22) * (g < 0) * s)
            DR[k].scale = ((s, s, s * (1.35 if g < 0 else 1.2)) if on and s > .02 else (1e-4,) * 3)
            f = ease(seg(g, .32, .75))
            v = [(x, 0, .055 + .02 * f)]
            for j in range(10):
                for i in range(72):
                    a = 2 * PI * i / 72
                    r = f * (.17 + .15 * k) * (1 + .10 * math.sin(5 * a + k) + .10 * math.sin(11 * a + 2 * k) + .06 * math.sin(17 * a)) * (j + 1) / 10
                    v.append((x + r * math.cos(a), r * math.sin(a), (.075 - .055 * ((j + 1) / 10) ** 3) * (f > 0) - .2 * (f == 0)))
            FL[k].data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
            FL[k].data.update()
            if 0 < g - .33 < .6:
                h = g - .33
                an = 2 * PI * q[:, 0]
                P = np.column_stack([x + (.1 + .9 * q[:, 1]) * h * np.cos(an), (.1 + .9 * q[:, 1]) * h * np.sin(an), .06 + (1. + 1.4 * q[:, 2]) * h - 4.6 * h * h])
                Rr = .010 * (P[:, 2] > .03) * (.4 + q[:, 1])
        CR.set(P, Rr)
        cam((lerp(.45, -.15, ease(u)), lerp(-1.05, -1.30, u), lerp(.62, .50, u)), (0, 0, lerp(.42, .16, ease(u))), 36, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_climb(S, T):
    """From the drops on the ice the camera goes up, up along the red tongue, to the dark mouth high in a wall of jade; snow blows over the edge; far away a little yellow light comes."""
    M.air("day")
    G = M.Glacier()
    A_ = M.Ambulance((-15, -9, 0), -1.0, .8)
    SN = W.Dots(400, (1, .95, .74), .5, "sn")
    q = np.random.default_rng(5).random((400, 4))

    def anim(t, lt, u):
        G.flow(lt)
        A_.turn(lt)
        f = (lt * .35 + q[:, 0]) % 1
        SN.set(np.column_stack([-9 + 18 * f, 5.5 + 5 * q[:, 1], 2 + 6 * q[:, 2] + .5 * np.sin(f * 9 + 6 * q[:, 3])]), .008 + .016 * q[:, 3])
        cam((lerp(-1.2, 1.9, ease(u)), lerp(4.4, 1.5, u), lerp(.5, 4.0, ease(u))), (0, 10.4, lerp(.5, 4.9, ease(u))), 24, roll=lerp(-.09, .05, u))
        return {}
    return anim


def powder(n=420, seed=3):
    """Snow thrown up by skis. Returns set(origin, t, k)."""
    P = W.Dots(n, (1, .95, .76), .45, "pw")
    q = np.random.default_rng(seed).random((n, 4))

    def f(o, t, k=1., back=(0, 1), w=.8):
        a = (t * 1.5 + q[:, 0]) % 1
        s = np.where(q[:, 1] > .5, 1, -1)
        P.set(np.column_stack([o[0] + s * w * (.7 + 1.3 * a * q[:, 2]) * back[1] + back[0] * 2.4 * a, o[1] + back[1] * 2.6 * a + s * w * back[0], o[2] + 1.5 * a * (1 - a) * (1 + q[:, 3])]), k * (.018 + .05 * q[:, 3]) * (1 - a))
    return f


def s_ride(S, T):
    """Make way! Dr Burghi is here! A round yellow ambulance on two skis jumps over a hill of snow, lands, slides sideways up to the camera in a cloud of powder; Burghi stands in the roof hatch and blows the horn."""
    M.air("day")

    def h(x, y):
        return 1.7 * math.exp(-((y - 15) / 3.4) ** 2) * (1 + .1 * math.sin(x)) + .08 * K.fbm(x * .4, y * .4, 3, 4)
    K.terrain("sn", M.SNOW(), (70, 80), 190, h, None)
    A_ = M.Ambulance()
    b = M.burghi()
    PW = powder(700)
    K.light("AREA", (-3, -4, 3.4), 320, (1, .80, .48), 1.8, (0, 0, 1.6)).visible_glossy = False

    def anim(t, lt, u):
        k = seg(u, .0, .80)
        y = lerp(24, .9, 1 - (1 - k) ** 1.7)
        x = 1.2 * math.sin(k * 5) * (1 - k)
        g = h(x, y)
        a = seg(y, 14.6, 6)                                                    # the jump
        z = g if y > 14.6 else max(g, 1.75 + 1.7 * (14.6 - y) / 4 - .62 * ((14.6 - y) / 2.1) ** 2)
        air = z - g
        turn = -1.15 * ease(seg(u, .50, .80)) + .05 * math.sin(lt * 9) * (1 - u)
        A_.E.location = (x, y, z)
        A_.E.rotation_euler = (-.22 * (y < 15) * min(1, air) + .28 * (14.6 < y < 18), .07 * math.sin(lt * 5) * (1 - k), turn)
        A_.turn(lt)
        bu(T, t, lt, b, look=(-.2, .1), wide=.7, brow=.9, tilt=.10 * math.sin(lt * 8), arms=(2.5, 2.2 + .3 * math.sin(lt * 9)), blink=lt - 2.0)
        b.location = Vector((x, y, z + 1.42)) + Vector((-.55 * math.sin(turn) * -1, .55 * math.cos(turn), 0))
        b.rotation_euler = (0, 0, turn * .35)
        PW((x, y + .4, z), lt, (air < .15) * (1 - .8 * seg(u, .84, 1)), (math.sin(-turn), math.cos(turn)))
        cam((lerp(2.6, -.6, ease(u)), lerp(-4.6, -5.0, u), lerp(.7, 1.9, u)), (lerp(x, 0, u), lerp(9, .4, ease(seg(u, .2, .8))), lerp(1.3, 1.6, u)), 24, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_patient(S, T):
    """This is the patient: a glacier at the end of the world. The two, as small as ants, before the wall as wide as a town; the camera sinks from high above with the wind down to them."""
    M.air("day")
    G = M.Glacier(x=34, n=210)
    z = M.ziad((.5, 4.2, 0), PI - .35)
    b = M.burghi()
    A_ = M.Ambulance((-2.6, 3.0, 0), 2.6)
    M.key(.8, (0, 4, 1.2))

    def anim(t, lt, u):
        G.flow(lt)
        A_.turn(lt, .6)
        zi(T, t, z, (.44, -.40, lerp(1.2, 1.62, ease(seg(u, .15, .4))), -1.7, .3), None, 1., brows=.3, blink=9)
        bu(T, t, lt, b, -.55, 4.3, PI + .2 * math.sin(lt * 2), look=(0, .4), wide=.4, tilt=.05 * math.sin(lt * 3), arms=(1.0, 1.0), blink=9)
        cam((lerp(-9, -.4, ease(u)), lerp(-12, -.2, ease(u)), lerp(8.5, 1.9, ease(u))), (0, 10, lerp(1.6, 2.6, u)), 24, roll=lerp(.10, -.04, u))
        return {}
    return anim


def s_bleed(S, T):
    """It bleeds! Burghi runs to and fro at the foot of the red fall with a bucket, a towel and a cork as big as his head, and does not know what to do first."""
    M.air("day")
    G = M.Glacier()
    b = M.burghi()
    BK = K.empty("bk", (0, 0, 0))
    V.lathe("bk", [(0, 0), (.15, 0), (.20, .30), (.215, .31), (.19, .30), (.14, .02)], M.BRASS(), BK, n=50)
    K.prim("cylinder", "bk", M.RED(), BK, loc=(0, 0, .25), radius=.185, depth=.02, vertices=50)
    CK = K.prim("cylinder", "ck", R.mat("crk", (.42, .24, .10), .95, bump=.8, bscale=18), None, radius=.19, depth=.34, vertices=50, bevel=.03)
    M.key(1.2, (0, 8.0, 1.2))

    def anim(t, lt, u):
        G.flow(lt)
        s = math.sin(lt * 2.6)
        x = 1.7 * s
        d = math.cos(lt * 2.6)
        bu(T, t, lt, b, x, 8.0 - .3 * abs(s), .9 * d, z=.05 * abs(math.sin(lt * 13)), look=(.6 * d, .5), wide=1.2, brow=-.9, tilt=.12 * math.sin(lt * 13), arms=(1.8, 1.8 + .3 * math.sin(lt * 11)), blink=9)
        bpy.context.view_layer.update()
        BK.location = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((0, -.05, -.36))
        BK.rotation_euler = (.2 * math.sin(lt * 9), .3 * math.sin(lt * 8), 0)
        CK.location = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((.02, -.06, .10))
        CK.rotation_euler = (.3, .5 + .2 * math.sin(lt * 10), 0)
        cam((lerp(-1.6, 1.3, ease(u)), lerp(3.9, 4.7, u), lerp(1.7, 1.0, u)), (lerp(.2, -.1, u), 9, lerp(1.4, 1.7, u)), 24, roll=lerp(-.08, .08, u))
        return {}
    return anim


def s_along(S, T):
    """It has done so for more than a hundred years. Straight down from high above: suns run over the ice like the hands of a clock, and with every round the red tongue grows out over the pale lake, ring behind ring, like the rings of a tree."""
    M.air("day", .35)
    G = M.Glacier()
    SU = K.light("SUN", (0, 0, 9), 3.0, (1, .74, .36), .05, None)
    rm = [R.mat("rg%d" % i, ((.50, .030, .008), (.30, .010, .003), (.62, .085, .012))[i % 3], .3, bump=.4, bscale=6, coat=.6) for i in range(3)]
    n, y0 = 90, G.wall(0, 0) - .6
    RG = []
    for i in range(9):
        q = np.random.default_rng(i).random(4) * 6
        v = [(0, 0, 0)] + [((1.5 + .62 * i) * (1 + .10 * math.sin(3 * a + q[0]) + .07 * math.sin(7 * a + q[1])) * math.cos(a), (1.5 + .62 * i) * 1.15 * (1 + .10 * math.sin(4 * a + q[2])) * math.sin(a), 0) for a in np.linspace(PI, 2 * PI, n)]
        RG.append(K.mesh("rg", v, [(0, k, k + 1) for k in range(1, n)], rm[i % 3], None, loc=(.2, y0, .16 - .008 * i)))

    def anim(t, lt, u):
        G.flow(lt * 2.2, .55)
        a = lt * 7.
        SU.rotation_euler = (-.9, 1.15 * math.sin(a), 0)
        SU.data.energy = 1.2 + 2.6 * max(0, math.cos(a))
        for i, o in enumerate(RG):
            k = ease(seg(u, .05 + .085 * i, .19 + .085 * i))
            o.scale = (max(1e-3, k),) * 2 + (1,)
        cam((lerp(-1.5, .8, ease(u)), lerp(4.2, 3.0, u), lerp(9.5, 14.5, ease(u))), (.1, lerp(8.0, 6.6, u), 0), 26, roll=lerp(-.5, .35, u))
        return {}
    return anim


def s_century(S, T):
    """A whole century?! And no doctor came? Burghi waits with his arms crossed before the wall: the sun runs round the sky, snow grows on his cap, icicles hang off his nose; he shakes himself free."""
    M.air("day", .5)
    G = M.Glacier()
    SU = K.light("SUN", (0, 0, 9), 3.0, (1, .74, .36), .05, None)
    b = M.burghi()
    H = bpy.data.objects["b_head"]
    HP = M.chunk(H, .30, 4, R.mat("pwd", (.86, .84, .66), .9, bump=.4, bscale=20, sss=.2), .8)
    IC = [V.lathe("ii", [(0, -.34), (.012, -.30), (.040, -.04), (.05, 0), (0, .01)], M.DEEP(), H, n=20) for _ in range(5)]
    for i, o in enumerate(IC):
        o.location = (-.20 + .10 * i, -.285 + .05 * abs(i - 2) * .6, .10 - .01 * (i % 2))
    M.key(.9, (0, 5.5, 1.3))
    PW = W.Dots(200, (1, .95, .76), .4, "pw")
    q = np.random.default_rng(4).random((200, 3))

    def anim(t, lt, u):
        G.flow(lt * 2.4)
        g = ease(seg(u, .05, .66))
        sh = seg(u, .70, .76)
        a = lt * 5.2
        SU.rotation_euler = (-1.0, 1.1 * math.sin(a), 0)
        SU.data.energy = 3.4 * max(0, math.cos(a)) * (sh < 1) + 2.4 * sh
        HP.location, HP.scale = (0, .02, .56 + .10 * g), ((g + 1e-3,) * 3 if sh == 0 else (1e-4,) * 3)
        for o in IC:
            o.scale = (1, 1, g + 1e-3) if sh == 0 else (1e-4,) * 3
        r = math.sin(lt * 34) * (u > .70) * math.exp(-max(0, u - .70) * 14)
        bu(T, t, lt, b, 0, 5.5, .10 * r, look=(.7 * math.sin(lt * 1.6), .1), wide=.3 + .7 * (sh > 0), brow=.5, tilt=.16 * r, arms=(.9, .9), blink=lt - 1.1)
        k = max(0, lt - (.70 * lt / max(u, .01)))
        an = 2 * PI * q[:, 0]
        PW.set(np.column_stack([(.3 + 2.6 * k * q[:, 1]) * np.cos(an), 5.5 + (.3 + 2.6 * k * q[:, 1]) * np.sin(an), 1.55 + 1.6 * k * q[:, 2] - 2.6 * k * k]), .03 * q[:, 2] * (k > 0) * (k < 1))
        cam((lerp(.9, -.7, ease(u)), lerp(3.1, 3.5, u), lerp(1.2, 1.5, u)), (0, 6, 1.35), 28, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_many(S, T):
    """Many came; most of them were wrong. In the snow before the wall stand the things the doctors left: a ladder, an umbrella, a wooden leg of a chair, an old bag, a frozen top hat on a stick, a gramophone horn; Ziad walks between them and lifts a bag: snow runs out."""
    M.air("day")
    G = M.Glacier()
    for i in range(11):                                                        # a ladder against the ice
        K.tube("ld", [(-2.75, 9.7 + .05 * i, .3 + .34 * i), (-2.15, 9.7 + .05 * i, .3 + .34 * i)], .022, M.WOOD())
    for x in (-2.75, -2.15):
        K.tube("ld", [(x, 9.6, 0), (x, 10.2, 4.2)], .032, M.WOOD())
    R.many([(1.9, 6.1, .25, .2, .5, .4, 1.1)], cols=(1,))
    for x, y, r in ((-1.2, 6.6, .3), (1.0, 7.4, -.5), (2.8, 7.6, .8)):
        K.tube("st", [(x, y, -.1), (x + .1 * r, y, 1.25)], .022, M.WOOD())
        E = K.empty("hat", (x + .1 * r, y, 1.18))
        E.rotation_euler = (.1, .35 * r, 0)
        V.lathe("ht", [(.22, 0), (.23, .012), (.135, .02), (.13, .15), (.145, .30), (.14, .31), (0, .31)], M.BLACK(), E, n=50)
        M.chunk(E, .13, i, R.mat("pwd", (.86, .84, .66), .9, bump=.4, bscale=20), .5).location = (0, 0, .33)
    z = M.ziad((.10, 4.6, 0), .25)
    BG = K.empty("bg", (0, 0, 0))
    K.prim("cube", "bg", M.LEATH(), BG, scale=(.22, .11, .15), size=2, bevel=.05)
    K.tube("bg", [(-.10, 0, .14), (-.08, 0, .24), (.08, 0, .24), (.10, 0, .14)], .014, M.LEATH(), BG)
    K.prim("cube", "bg", M.BRASS(), BG, loc=(0, -.115, .08), scale=(.03, .01, .025), size=2)
    M.key(1., (0, 4.6, 1.3))
    PW = W.Dots(160, (1, .95, .76), .4, "pw")
    q = np.random.default_rng(4).random((160, 3))

    def anim(t, lt, u):
        G.flow(lt)
        k = ease(seg(u, .10, .32))
        zi(T, t, z, (.26, -.52, lerp(.85, 1.28, k), -1.4, .5), (-.22, -.52, lerp(.85, 1.28, k), -1.4, .5), 1., brows=.4 * (u > .5), pitch=.12 * k, tilt=.08 * (u > .55), blink=lt - 1.6)
        p = z.matrix_world @ Vector((.02, -.62, lerp(.70, 1.16, k)))
        BG.location, BG.rotation_euler = p, (.2, .55 * ease(seg(u, .4, .55)), .25)
        f = (lt * 1.4 + q[:, 0]) % 1
        PW.set(np.column_stack([p.x + .22 + .10 * q[:, 1], p.y + .1 * (q[:, 2] - .5), p.z - .05 - 1.1 * f * f]), .018 * (1 - .5 * f) * (u > .46))
        cam((lerp(-2.2, .9, ease(u)), lerp(1.7, 2.3, u), lerp(1.1, 1.7, u)), (.1, 6, 1.45), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_measure(S, T):
    """And how long is this wound? Burghi climbs a ladder along the red fall with a yellow tape; the ladder sways away from the wall with him, stands upright for one long moment, and comes back."""
    M.air("day")
    G = M.Glacier()
    b = M.burghi()
    E = K.empty("lad", (1.65, 8.9, 0))
    for x in (-.30, .30):
        K.tube("ld", [(x, 0, 0), (x, 0, 5.4)], .034, M.WOOD(), E)
    for i in range(16):
        K.tube("ld", [(-.30, 0, .2 + .33 * i), (.30, 0, .2 + .33 * i)], .022, M.WOOD(), E)
    b.parent = E
    TP = K.tube("tp", [(0, 0, 0)] * 4, .035, M.YEL())
    M.key(1.5, (1.4, 7.4, 3.4))

    def anim(t, lt, u):
        G.flow(lt)
        k = math.sin(PI * ease(seg(u, .25, .95)))
        E.rotation_euler = (-.30 + .52 * k, .05 * math.sin(lt * 5) * k, 0)
        bu(T, t, lt, b, 0, -.34, PI * 0 + .3 * math.sin(lt * 2), z=2.35 + .5 * seg(u, 0, .25), look=(.3, -.5 * k), wide=.4 + .9 * k, brow=lerp(.6, -.9, k), tilt=.10 * math.sin(lt * 7), arms=(1.7 + .8 * k, 1.7 + .8 * k + .3 * math.sin(lt * 14) * k), blink=9)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.-1"].matrix_world.translation
        for i, p in enumerate(TP.data.splines[0].bezier_points):
            q = i / 3
            p.co = Vector((h.x - .25 * q * (1 - q) * 2, h.y - .1, h.z)).lerp(Vector((h.x - .55, h.y + .3, .1)), q) + Vector((.2 * math.sin(lt * 4 + 5 * q) * q, 0, 0))
        cam((lerp(-1.6, .2, ease(u)), lerp(3.0, 2.2, u), lerp(1.0, 3.3, ease(u))), (1.3, 9, lerp(2.7, 3.4, u)), 25, roll=lerp(.05, -.10, k))
        return {}
    return anim


def s_house(S, T):
    """Like a house of five floors. Next to the red fall a whole town house grows out of the snow: floor on floor on floor, lamps in the windows, washing on the line, a cat; its roof reaches the dark mouth."""
    M.air("day")
    G = M.Glacier()
    FL = []
    wn, wm = AM(), R.mat("hsw", (.62, .40, .16), .85, bump=.3, bscale=9)
    for i in range(5):
        E = K.empty("fl", (3.3, 9.0, 0))
        K.prim("cube", "hs", wm, E, loc=(0, 0, .47), scale=(1.15, .75, .465), size=2, bevel=.02)
        K.prim("cube", "hs", M.CREAM(), E, loc=(0, 0, .94), scale=(1.22, .82, .035), size=2, bevel=.012)
        for x in (-.70, 0, .70):
            K.prim("cube", "hs", wn, E, loc=(x, -.76, .50), scale=(.17, .015, .25), size=2)
            for s in (-1, 1):
                K.prim("cube", "hs", R.mat("hsg", (.05, .26, .13), .6), E, loc=(x + s * .26, -.775, .50), scale=(.075, .015, .27), size=2, bevel=.006)
        if i in (1, 3):
            K.tube("hs", [(-1.1, -.80, .28), (-.2, -1.05, .20), (1.1, -.80, .28)], .008, M.BLACK(), E)
            for j in range(6):
                K.prim("cube", "hs", (M.REDB(), M.LINEN(), M.YEL())[j % 3], E, loc=(-.75 + .3 * j, -.99 + .08 * abs(j - 2.5), .08), scale=(.09, .008, .12), size=2)
        FL.append(E)
    RF = K.empty("rf", (3.3, 9.0, 0))
    K.mesh("rf", [(-1.3, -.9, 0), (1.3, -.9, 0), (1.3, .9, 0), (-1.3, .9, 0), (-1.0, 0, .75), (1.0, 0, .75)], [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5)], M.REDB(), RF, smooth=False)
    K.prim("cube", "rf", wm, RF, loc=(.6, 0, .75), scale=(.13, .13, .30), size=2, bevel=.01)
    z = M.ziad((-1.3, 6.0, 0), -.5)
    M.key(1.1, (0, 6, 1.4))

    def anim(t, lt, u):
        G.flow(lt)
        top = 0
        for i, E in enumerate(FL):
            f = seg(lt, .25 + .28 * i, .75 + .28 * i)
            q = 1 + .22 * math.sin(f * PI * 2.2) * (1 - f) if f > 0 else 1e-3
            k = min(1, f * 2.2) * q + 1e-3
            E.location.z, E.scale = top, (1.0 + .10 * (1 - q), 1.0, k * 1.0)
            top += .97 * k
        RF.location.z = top
        zi(T, t, z, (.42, -.36, 1.45, -1.7, .3), None, 1., brows=.4, yaw=.3, blink=lt - 1.9)
        cam((lerp(-3.2, -.2, ease(u)), lerp(-.8, -2.6, u), lerp(1.2, 3.0, ease(u))), (lerp(.4, 1.0, u), 9, lerp(1.7, 2.9, ease(u))), 24, roll=lerp(-.07, .04, u))
        return {}
    return anim


def AM():
    return M.AMBER(1.6)


def s_plaster(S, T):
    """Don't be afraid, my friend the ice; I have a sticking plaster! Burghi before the wall with his ear on the ice, pats it, and holds up between two claws a plaster as small as a stamp."""
    M.air("day")
    G = M.Glacier(red=False)
    b = M.burghi()
    PL = M.plaster(.16)
    yb = min(G.wall(-3.0 + .1 * i, 1.0) for i in range(12)) - .62
    M.key(1.2, (-2.4, yb, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .46, .62))
        s = math.sin(lt * 7) * (1 - k)
        bu(T, t, lt, b, -2.4, yb, lerp(.75, -.05, k), look=(lerp(-.4, .3, k), .15), wide=.2 + .5 * k, brow=lerp(.1, .9, k), tilt=lerp(.20, -.06, k), arms=(lerp(1.7, .6, k) + .12 * s, lerp(.8, 2.05, k)), blink=lt - 1.2)
        bpy.context.view_layer.update()
        PL.location = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((0, -.05, .14))
        PL.scale = ((.16 if k > .05 else 1e-4),) * 3
        PL.rotation_euler = (0, .35 * math.sin(lt * 5) + .3, 0)
        cam((lerp(-3.7, -2.0, ease(u)), yb + lerp(-2.0, -1.75, u), lerp(1.5, 1.25, u)), (-2.33, yb, 1.25), 29, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_slide(S, T):
    """(no words) The tiny plaster on the huge jade wall: for one breath it holds; then it slides down, slowly, leaves a wet line, stops, slides on, and falls into the snow: plop. Two pairs of eyes follow it from below."""
    M.air("day")
    G = M.Glacier(red=False)
    PL = M.plaster(.30)
    wt = K.tube("wt", [(0, 0, 0)] * 8, .020, M.DEEP())
    z = M.ziad((.75, 7.9, 0), PI - .25)
    b = M.burghi()
    M.key(1., (0, 8.2, 1.6))
    X = .05

    def anim(t, lt, u):
        q = lerp(0, .55, ease(seg(u, .20, .46))) + .45 * seg(u, .58, .82) ** 2
        zp = lerp(2.55, .12, q)
        y = G.wall(X, zp) - .10
        PL.location, PL.rotation_euler = (X, y - .02, zp), (-.05, .12 * math.sin(q * 9), 0)
        for i, p in enumerate(wt.data.splines[0].bezier_points):
            h = lerp(2.55, zp + .02, i / 7)
            p.co = (X + .02 * math.sin(h * 7), G.wall(X, h) - .02, h)
        zi(T, t, z, None, None, 1., brows=.2, pitch=lerp(-.35, .30, q), blink=9)
        bu(T, t, lt, b, -.75, 7.9, PI + .3, look=(0, 0), wide=.5, nod=lerp(-.35, .30, q), arms=(1.2, 1.2), blink=9)
        cam((lerp(-1.3, .8, ease(u)), lerp(4.6, 5.4, u), lerp(2.0, 1.5, u)), (.02, 10, lerp(1.9, 1.05, u)), 28, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_bigger(S, T):
    """I shall need a bigger one. Burghi, the tiny plaster now stuck on his own mirror, looks up, up, up; behind him the red fall; he already unrolls a plaster as long as a carpet out of the ambulance's back door."""
    M.air("day")
    G = M.Glacier()
    b = M.burghi()
    P1 = M.plaster(.17)
    A_ = M.Ambulance((2.5, 5.9, 0), .6)
    m = M.PLAST()
    n = 60
    RL = K.mesh("rl", [(0, 0, 0)] * (2 * n), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], m, None)
    RL.modifiers.new("t", "SOLIDIFY").thickness = .02
    M.key(1.2, (-.2, 4.6, 1.3))

    def anim(t, lt, u):
        G.flow(lt)
        A_.turn(lt, .5)
        k = ease(seg(u, .25, .9))
        bu(T, t, lt, b, -.3, 4.6, .15, look=(.2, .8 * (1 - k)), wide=.5, brow=lerp(-.3, .8, k), nod=-.14 * (1 - k), tilt=.06 * math.sin(lt * 4), arms=(1.55, 1.55), blink=lt - 1.3)
        bpy.context.view_layer.update()
        F = bpy.data.objects["cmir"].matrix_world
        P1.location, P1.rotation_euler = F @ Vector((0, 0, .05)), (.2, .5, .1)
        a = bpy.data.objects["b_hand.-1"].matrix_world.translation
        c = bpy.data.objects["b_hand.1"].matrix_world.translation
        v = []
        for i in range(n):
            q = i / (n - 1)
            L_ = 3.4 * k * q
            p = (a + c) / 2 + Vector((0, -.10, -.02))
            if L_ < .75:
                d = Vector((0, -.10 * L_ / .75, -L_))
            else:
                d = Vector((0, -.10 - (L_ - .75), -.78 - min(.0, 0) + .05 * math.sin(L_ * 7 + lt * 2)))
            zz = max(.05, p.z + d.z)
            v += [(p.x - .27, p.y + d.y, zz), (p.x + .27, p.y + d.y, zz)]
        RL.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        RL.data.update()
        cam((lerp(-1.7, .3, ease(u)), lerp(1.6, .4, u), lerp(1.0, 1.7, u)), (0, 5, lerp(1.4, 1.2, u)), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim
