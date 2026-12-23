"""FILM 8, scene 5: a city of nerves. Five hundred million cells, most of them not in the head; and Burghi gets eight arms with eight opinions.

Lines: 0 B I forget my second hand. how does he steer eight arms? | 1 Z 500 million nerve cells, like a dog | 2 B all in his head? | 3 Z no. more than two thirds are in the arms and the body | 4 B his arms think?! | 5 Z and smell and taste. more than 200 suckers on each | 6 B I want the same! | (1.8 s: plop) |
7 B this one wants candy, and this one wants to sleep | 8 B and this one... applauds itself! | 9 Z and that one steals my watch! | 10 B it is not my arm, I swear | 11 Z one mind and eight very smart arms | 12 B and I have eight arms... and no mind
The arm of Inky: steals Ziad's watch.
"""
import math
import random

try:
    import aqua as A
    import bpy
    import cast as C
    import kit as K
    import nerves as W
    import numpy as np
    import octo as Q
    import sea5 as Z5
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from mathutils import Matrix, Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_plop", "s_clap")
SOURCES = [(1, 1, "OIST"), (3, 3, "OIST"), (5, 5, "OIST"), (11, 11, "OIST")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_forget)), dict(t0=w(1) - .3, f=live(s_scale)), dict(t0=w(2) - .3, f=live(s_knock)), dict(t0=w(3) - .3, f=live(s_lights)), dict(t0=w(4) - .3, f=live(s_think)), dict(t0=w(5) - .3, f=live(s_taste)),
            dict(t0=w(6) - .3, f=live(s_want)), dict(t0=T.we(6) + .15, f=live(s_plop)), dict(t0=w(7) - .3, f=live(s_candy)), dict(t0=w(8) - .3, f=live(s_clap)), dict(t0=w(9) - .3, f=live(s_watch)),
            dict(t0=w(10) - .3, f=live(s_swear)), dict(t0=w(11) - .3, f=live(s_busy)), dict(t0=w(12) - .3, f=live(s_nomind))]


def s_forget(S, T):
    """Burghi waters a plant with one claw. The other claw waters the first one, the floor and his own wheel, and he has no idea."""
    mv = W.city(seed=2, n=12)
    b = A.burghi(hat=False)
    tin = K.pbr("tin", (.95, .55, .06), .3, .3, coat=.6)

    def can():
        E = K.empty("can", (0, 0, 0))
        V.lathe("cn", [(0, 0), (.10, 0), (.105, .02), (.095, .17), (.06, .19)], tin, E, n=44)
        K.tube("cn", [(-.08, 0, .04), (-.18, 0, .12), (-.27, 0, .22)], .020, tin, E, [1.3, 1, .8])
        K.prim("cone", "cn", tin, E, loc=(-.285, 0, .24), rot=(0, 2.3, 0), radius1=.045, radius2=.02, depth=.05, vertices=30)
        K.tube("cn", [(.08, 0, .16), (.18, 0, .16), (.17, 0, .05), (.09, 0, .04)], .014, tin, E)
        return E
    CN = [can(), can()]
    V.lathe("pt", [(0, 0), (.13, 0), (.18, .22), (.20, .24), (.17, .24), (.15, .20), (0, .20)], K.pbr("potm", (.85, .26, .08), .6), None, n=50).location = (-.78, -.32, 0)
    for i in range(7):
        a = 2 * PI * i / 7
        K.tube("pl", [(-.78, -.32, .2), (-.78 + .08 * math.cos(a), -.32 + .08 * math.sin(a), .42), (-.78 + .24 * math.cos(a), -.32 + .2 * math.sin(a), .50 + .05 * math.sin(i * 3))], .026, K.pbr("plg", (.12, .55, .10), .5, sss=.2), None, [1, 1.3, .2])
    D = [W.Dots(16, (.45, .90, 1), .6, "dr%d" % i) for i in (0, 1)]
    nw = len(T.lines[0]["words"])

    def anim(t, lt, u):
        mv(t)
        place(b, .0, -.2, 0, .12)
        k = ease(seg(lt, 1.5, 1.8))
        C.act(t, T.amp(t, "B"), look=(lerp(-.7, .8, k), lerp(-.3, -.5, k)), wide=.9 * k, brow=lerp(.3, -.8, k), yaw=lerp(-.35, .40, k), arms=(1.45, 1.60 + .1 * math.sin(lt * 6)), blink=lt - .7)
        bpy.context.view_layer.update()
        O_ = bpy.data.objects
        for s, (E, d) in zip((-1, 1), zip(CN, D)):
            h = O_["b_hand.%d" % s].matrix_world.translation
            E.location = h + Vector((s * -.0 - .12, -.06, -.12))
            E.rotation_euler = (0, -.55 - .06 * math.sin(lt * 5 + s), 0)
            tip = E.location + Matrix.Rotation(E.rotation_euler.y, 3, "Y") @ Vector((-.29, 0, .23))
            f = (np.arange(16) / 16 + lt * 1.6) % 1
            d.set(np.stack([tip.x - .10 * f + .02 * np.sin(np.arange(16) * 5), np.full(16, tip.y) + .02 * np.cos(np.arange(16) * 7), np.maximum(tip.z - 1.0 * f * f, .02)], 1), .013)
        cam((lerp(-1.7, .4, ease(u)), lerp(-2.8, -3.3, u), lerp(.7, 1.3, u)), (lerp(-.35, -.08, u), 0, lerp(.72, .86, u)), 28, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_scale(S, T):
    """A golden balance: a dog on one side, an octopus on the other. The beam swings, and stops exactly level. They both look at the needle."""
    mv = W.city(seed=3, n=12)
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    V.lathe("sc", [(0, 0), (.40, 0), (.40, .05), (.12, .12), (.05, .22), (.045, 1.9), (.09, 1.96), (.03, 2.06), (0, 2.1)], go, None, n=60).location = (0, .4, 0)
    BM = K.empty("bm", (0, .4, 1.95))
    K.tube("sc", [(-1.15, 0, 0), (-.5, 0, .09), (0, 0, .12), (.5, 0, .09), (1.15, 0, 0)], .038, go, BM, [.6, 1, 1.4, 1, .6])
    ND = K.prim("cone", "sc", K.pbr("ndl", (.85, .07, .03), .4), BM, loc=(0, -.05, .26), radius1=.03, radius2=.002, depth=.34, vertices=20)
    PN = []
    for q in (-1, 1):
        E = K.empty("pn", (0, 0, 0))
        V.lathe("sc", [(0, 0), (.38, .02), (.50, .09), (.52, .10), (.50, .11), (.36, .045), (0, .03)], go, E, n=70)
        for i in range(3):
            a = 2 * PI * i / 3 + .5
            K.tube("sc", [(.50 * math.cos(a), .50 * math.sin(a), .10), (0, 0, 1.45)], .009, go, E)
        PN.append((E, q))
    dg, da = W.dog(PN[0][0], 1.02)
    dg.location = (0, 0, .04)
    dg.rotation_euler.z = .30
    O = Q.Octo(.62, par=PN[1][0], name="i5")
    O.R.location = (0, 0, .05)
    O.R.rotation_euler.z = -.30
    z = A.ziad((0, 1.0, 0), 0)
    z.location = (.0, -.55, 0)
    z.location.x = -1.95
    z.rotation_euler.z += .5
    nw = len(T.lines[1]["words"])
    a = T.w(1, nw - 1) - T.w(1) + .3

    def anim(t, lt, u):
        mv(t)
        g = .30 * math.exp(-lt * .9) * math.cos(lt * 3.0) * (1 - ease(seg(lt, a - .3, a + .2)))
        BM.rotation_euler.y = g
        for E, q in PN:
            E.location = (q * 1.15 * math.cos(g), .4, 1.95 - q * 1.15 * math.sin(g) - 1.47)
            E.rotation_euler.y = -.3 * g
        da(t, look=(.6, .3), yaw=.25, tilt=.16 * math.sin(lt * 2), talk=.5 + .5 * math.sin(lt * 11), wide=.4)
        O.pose(t, look=(-.6, .3), lid=.2, tilt=.35, spread=.62, side=.05 * math.sin(lt * 2), blink=lt - 1.4,
               arms={5: dict(up=1.0, first=.5, curl=.3, floor=False, wave=.9, len=.8), 2: dict(up=.9, first=.4, curl=.3, floor=False, wave=.9, len=.8)})
        hands(z, HANG, ((.46, -.40, 1.32, .1, .8), (-.36, -.34, 1.06, .1, .6)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.5, lids=.05, jaw=T.amp(t, "Z"), yaw=.25, blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(2.0, -.5, ease(u)), lerp(-3.8, -4.6, u), lerp(1.0, 1.55, u)), (lerp(.1, -.30, u), .2, lerp(1.10, 1.16, u)), 27, roll=lerp(.08, -.04, u))
        return {}
    return anim


def glass(O, a=.30, col=(.03, .30, .34), glow=.10):
    """The skin becomes a dark jelly that one can look into."""
    O.skin(col, tuple(.5 * c for c in col), .3, glow=glow)
    for m in (O.m, O.cupm):
        m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = a


def s_knock(S, T):
    """Burghi knocks politely on the bag of a dark jelly octopus. Inside it, a few lights look out of the window."""
    mv = W.city(seed=4, n=12)
    O = Q.Octo(1.05, name="jl", eye=(1, .78, .25))
    glass(O)
    O.R.location = (.45, .1, 0)
    q = random.Random(1)
    P = np.array([(q.gauss(0, .085), .10 + q.gauss(0, .06), .56 + q.gauss(0, .07)) for _ in range(60)])
    D = W.Dots(60, W.AMBER, 4., "hd", O.B)
    ph = np.array([q.random() * 6 for _ in range(60)])
    b = A.burghi(hat=False)

    def anim(t, lt, u):
        mv(t)
        kn = max(0, math.sin(lt * 15)) * (.3 < lt < 1.3)
        O.pose(t, look=(-.9, .5), lid=.42, tilt=.42, side=.05 * kn)
        D.set(P + (0, .02 * kn, 0), .010 + .012 * (np.sin(ph + t * 6) > .2))
        place(b, -.55, -.10, .22 + .03 * math.sin(lt * 4), 1.0)
        C.act(t, T.amp(t, "B"), look=(.5, .3), wide=.6, brow=.2, nod=.10, tilt=.12, arms=(1.6, 2.35 + .35 * kn), blink=lt - .9)
        cam((lerp(-1.6, .6, ease(u)), lerp(-2.6, -3.1, u), lerp(1.7, 1.3, u)), (.02, 0, lerp(1.04, 1.0, u)), 28, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_lights(S, T):
    """The lights are switched on, one after another: a few in the head. And then the arms: street after street after street."""
    K.world((.004, .012, .030), 1)
    mv = W.city(seed=5, n=9, box=((-8, 8), (5, 12), (-.5, 5)), k=.45)
    O = Q.Octo(1.55, name="jl", eye=(1, .78, .25))
    glass(O, .38, (.05, .42, .48), .22)
    O.R.location = (.35, .3, .55)
    q = random.Random(2)
    H = np.array([(q.gauss(0, .080), .06 + q.gauss(0, .06), .56 + q.gauss(0, .07)) for _ in range(54)])
    D1 = W.Dots(54, W.AMBER, 3.0, "hd", O.B)
    n = 30
    D2 = W.Dots(8 * n, W.LIME, 1.5, "ad", O.R)
    ph = np.array([q.random() * 6 for _ in range(8 * n)])
    s = np.linspace(.02, .95, n)
    nw = len(T.lines[3]["words"])
    a = T.w(3, min(1, nw - 1)) - T.w(3) + .3
    d = T.w(4) - T.w(3)

    def anim(t, lt, u):
        mv(t)
        O.pose(t, look=(0, -.4), lid=.1, tilt=.45, arms={i: dict(up=.55 + .15 * math.sin(i * 2.2), first=-.2, curl=.16, wave=.5, floor=False, len=1.05) for i in range(8)})
        k1 = seg(lt, .1, .7)
        D1.set(H, np.where(np.arange(54) / 54 < k1, .010 + .010 * (np.sin(ph[:54] + t * 7) > 0), .0005))
        k2 = 1.25 * seg(lt, a, a + 1.3)
        P = np.concatenate([W.line(W.centre(x), s) for x in O.arms])
        w = np.tile(s, 8)
        rr = np.repeat(np.array([x.r for x in O.arms]), n) * (1 - w) ** .8 * .20 + .006
        D2.set(P, np.where(w < k2, rr * (1 + .5 * np.sin(t * 9 - w * 22)), .0005))
        cam((lerp(-1.0, .9, ease(u)), lerp(-2.6, -4.6, ease(u)), lerp(2.0, 1.7, u)), (lerp(.25, .30, u), .2, lerp(1.45, 1.10, ease(u))), 27, roll=lerp(-.10, .06, u))
        return {}
    return anim


def bubble(par=None, r=.24):
    """A thought: a pale balloon with two small ones under it."""
    E = K.empty("thb", (0, 0, 0), par)
    m = K.pbr("thm", (.98, .93, .78), .55, sss=.3, emit=(1, .92, .75), es=.10)
    for x, z, k in ((0, 0, 1), (-.75, -.12, .66), (.75, -.10, .68), (-.35, .38, .70), (.38, .36, .72)):
        K.prim("uv_sphere", "tb", m, E, loc=(x * r, .05, z * r), scale=(r * k, r * k * .42, r * k), segments=40, ring_count=26)
    for x, z, k in ((.1, -1.25, .22), (.2, -1.65, .13)):
        K.prim("uv_sphere", "tb", m, E, loc=(x * r, 0, z * r), radius=r * k, segments=24, ring_count=16)
    return E


def s_think(S, T):
    """Eight tips stand up like eight people in a meeting, and every one has a thought of its own: a crab, a ball, a moon, a fish, a star..."""
    mv = W.city(seed=6, n=11)
    O = Q.Octo(1.0, name="i5")
    O.R.location = (.35, .2, 0)
    b = A.burghi(hat=False)
    TB = []
    for j, i in enumerate((4, 5, 3, 6, 2, 1)):
        E = bubble(None, .17)
        P = K.empty("ic", (0, -.09, .02), E)
        if j == 0:
            c, m = A.crab(P, s=.62)
            c.location.z = -.06
        elif j == 1:
            K.prim("uv_sphere", "ic", K.pbr("icb", (.95, .30, .03), .35, coat=.5), P, radius=.075, segments=36, ring_count=24)
            K.prim("torus", "ic", K.pbr("icw", (.98, .95, .85), .4), P, rot=(.5, .4, 0), major_radius=.075, minor_radius=.012, major_segments=40)
        elif j == 2:
            f, m = A.fish(P, (.05, .55, .45), (1, .75, .15), .62, 3)
        elif j == 3:
            K.mesh("ic", [(0, -.03, 0)] + [((.10 if k % 2 == 0 else .045) * math.sin(PI * k / 5), 0, (.10 if k % 2 == 0 else .045) * math.cos(PI * k / 5)) for k in range(10)], [(0, k + 1, (k + 1) % 10 + 1) for k in range(10)], K.pbr("gol", (1, .66, .22), .22, 1.), P, smooth=False)
        elif j == 4:
            V.lathe("ic", [(.0, -.09), (.05, -.09), (.05, -.02), (.02, .02), (.02, .07), (.028, .075), (0, .08)], K.pbr("icg", (.10, .55, .20), .1, coat=1., alpha=.85), P, n=30)
        else:
            K.prim("cube", "ic", K.pbr("ick", (.85, .10, .05), .4, coat=.5), P, rot=(.5, .3, .6), scale=(.055,) * 3, size=2, bevel=.008)
        TB.append((E, i, j))

    def anim(t, lt, u):
        mv(t)
        ar = {i: dict(first=.9 - .1 * j, up=.55, curl=-.02 + .05 * math.sin(lt * 3 + i), wave=.35, floor=False, len=.95, side=0) for j, i in enumerate((4, 5, 3, 6, 2, 1))}
        ar[6]["first"] = ar[1]["first"] = .75
        O.pose(t, look=(.5 * math.sin(lt * 2.5), .7), lid=.1, wide=.4, tilt=.35, arms=ar)
        for E, i, j in TB:
            k = ease(seg(lt, .1 + .13 * j, .35 + .13 * j))
            tip = Vector(W.centre(O.arms[i])[-1]) * 1.0 + O.R.location
            E.location = tip + Vector((0, -.05, .32 + .02 * math.sin(lt * 4 + j)))
            E.scale = (max(.001, k * (1 + .25 * math.sin(PI * k))),) * 3
        place(b, -1.35, -.45, 0, .55)
        C.act(t, T.amp(t, "B"), look=(.6, .6), wide=1, brow=-.4, nod=-.10, arms=(1.1, 2.4), blink=lt - .8)
        cam((lerp(1.5, -.5, ease(u)), lerp(-3.4, -4.0, u), lerp(.8, 1.5, u)), (lerp(.1, -.05, u), 0, lerp(1.02, 1.08, u)), 27, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_taste(S, T):
    """Very close: an arm walks along a table with its suckers and tastes everything: a lemon (oh no), a strawberry, a boot (oh NO)."""
    K.world((.02, .055, .05), 1)
    K.prim("cube", "tb", K.pbr("tbl", (.03, .22, .21), .28, coat=.8, bump=.04, bscale=6), None, loc=(0, .4, -.05), scale=(4, 2.2, .05), size=2)
    for i in range(9):                                                                    # lanterns far behind
        c = (W.AMBER, W.TEAL, W.LIME)[i % 3]
        K.prim("uv_sphere", "ln", K.pbr("ln%d" % (i % 3), c, .4, emit=c, es=1.6), None, loc=(-3.4 + i * .85, 2.3 + .2 * math.sin(i * 2), 1.0 + .35 * math.sin(i * 1.7)), radius=.13, segments=30, ring_count=20)
    le = K.prim("uv_sphere", "lem", K.pbr("lem", (1, .78, .03), .4, bump=.35, bscale=40, coat=.4, sss=.2), None, loc=(-.62, .05, .15), scale=(.20, .15, .15), segments=50, ring_count=34)
    for v in le.data.vertices:
        v.co.x *= 1 + .25 * abs(v.co.x) ** 6
    sb = V.lathe("str", [(0, 0), (.05, .02), (.13, .14), (.15, .24), (.11, .31), (0, .33)], K.pbr("str", (.95, .04, .03), .3, bump=.5, bscale=26, coat=.7, sss=.2, col2=(1, .30, .05), cscale=30), None, n=50)
    sb.location = (.10, .05, .0)
    for i in range(6):
        a = 2 * PI * i / 6
        K.tube("stl", [(.10, .05, .32), (.10 + .08 * math.cos(a), .05 + .08 * math.sin(a), .35), (.10 + .15 * math.cos(a), .05 + .15 * math.sin(a), .30)], .022, K.pbr("plg", (.12, .55, .10), .5, sss=.2), None, [1, 1.2, .2])
    bt = K.pbr("btm", (.10, .16, .05), .55, bump=.3, bscale=20, coat=.3)
    V.lathe("bt", [(.0, .10), (.125, .10), (.12, .30), (.14, .52), (.15, .54), (.13, .54), (.11, .32), (0, .30)], bt, None, n=50).location = (.92, .10, 0)
    K.prim("uv_sphere", "bt", bt, None, loc=(.80, .08, .10), scale=(.25, .125, .11), segments=44, ring_count=28)
    K.prim("cube", "bt", K.pbr("bts", (.03, .03, .03), .8), None, loc=(.84, .08, .022), scale=(.25, .125, .022), size=2, bevel=.015)
    L = Q.loose(None, r=.115, length=2.2)
    K.light("AREA", (-1.4, -2.2, 2.0), 62, (1, .88, .66), 1.0, (0, 0, .2))
    K.light("AREA", (1.9, -1.2, 1.2), 26, (.45, 1, .85), .9, (0, 0, .2))
    K.light("AREA", (.2, 1.9, 1.8), 60, (1, .62, .26), 1.0, (0, 0, .2))
    d = T.w(6) - T.w(5)

    def anim(t, lt, u):
        k = lt / d
        st = ((-.55, .34), (.12, .42), (.92, .62))
        i = 0 if k < .34 else 1 if k < .67 else 2
        a = ease(seg(k, .30, .38)) if i < 2 and k < .5 else ease(seg(k, .63, .71)) + 1 if k >= .5 else 1
        a = ease(seg(k, .28, .38)) + ease(seg(k, .61, .71))
        j = min(1, int(a))
        x, z_ = lerp(st[j][0], st[j + 1][0], a - j), lerp(st[j][1], st[j + 1][1], a - j)
        rec = sum(math.exp(-((k - c) / .025) ** 2) for c in (.24, .90))
        hop = .22 * math.sin(PI * (a % 1)) + .22 * rec
        tip = Vector((x - .14, .02 + .02 * math.sin(lt * 5), z_ + hop + .03))
        L.set(*Q.reach((-1.9, .9, 1.35), (1, -.3, .1), tip, via=(x - .60, .25, z_ + .55 + hop), hook=.30 - .5 * rec, under=(.2, -.45, -1)))
        L.skin(dots=(.42, .03, .03) if rec < .3 else (.95, .70, .05), amount=.55 + .4 * min(1, rec))
        cam((lerp(-.95, .75, ease(u)), lerp(-1.75, -1.95, u), lerp(.42, .62, u)), (lerp(-.52, .55, ease(u)), .05, lerp(.40, .42, u)), 32, roll=lerp(-.07, .07, u))
        return {}
    return anim


def s_want(S, T):
    """He wants them. All of them. He is already standing in the machine."""
    mv = W.city(seed=8, n=12)
    b = A.burghi(hat=False)
    cp, mt = K.pbr("hcp", (1, .50, .16), .25, 1.), K.pbr("lmt", (.16, .62, .50), .32, coat=.6)
    V.lathe("mc", [(0, 0), (.62, 0), (.62, .07), (.50, .10), (0, .10)], mt, None, n=70)
    LP = []
    for q in (-1, 1):
        K.tube("mc", [(q * .56, .1, .08), (q * .72, .1, 1.0), (q * .42, .1, 1.95), (0, .1, 2.10)], .055, cp)
    V.lathe("mc", [(.36, 0), (.34, .05), (.10, .24), (.05, .30), (0, .30)], mt, None, n=60).location = (0, 0, 1.84)
    for i in range(8):
        a = 2 * PI * i / 8 + .2
        LP.append(K.prim("uv_sphere", "ml", K.pbr("mlb%d" % (i % 2), (1, .7, .2) if i % 2 else (.4, 1, .3), .3, emit=(1, .6, .1) if i % 2 else (.3, 1, .15), es=2.2), None, loc=(.60 * math.cos(a), .60 * math.sin(a), .10), radius=.045, segments=20, ring_count=14))

    def anim(t, lt, u):
        mv(t)
        place(b, .02 * math.sin(lt * 20), 0, .10 + .06 * abs(math.sin(lt * 10)), .1 * math.sin(lt * 3))
        C.act(t, T.amp(t, "B"), look=(.1, .4), wide=.9, brow=.7, tilt=.10 * math.sin(lt * 7), arms=(2.5 + .3 * math.sin(lt * 14), 2.5 - .3 * math.sin(lt * 14)), blink=lt - .8)
        for i, o in enumerate(LP):
            o.scale = (1.3 if int(lt * 8) % 8 == i else .85,) * 3
        cam((lerp(-1.2, .5, ease(u)), lerp(-3.4, -2.8, u), lerp(.5, 1.2, u)), (0, 0, lerp(1.06, 1.10, u)), 27, roll=lerp(-.10, .05, u))
        return {}
    return anim


def middle(b):
    bpy.context.view_layer.update()
    return bpy.data.objects["b_body"].matrix_world @ Vector((0, 0, .14))


def s_plop(S, T):
    """Plop. Plop, plop, plop. Eight arms come out of him like party blowers, and all of them look at him."""
    mv = W.city(seed=9, n=12)
    b = A.burghi(hat=False, cuffs=False)
    E = W.Eight(b=b)
    d = T.w(7) - .3 - T.we(6) - .15

    def anim(t, lt, u):
        mv(t)
        k = lt / d
        up = ease(seg(k, .55, .85))
        place(b, 0, 0, .16 + .10 * abs(math.sin(lt * 13)) * (1 - up), .05 * math.sin(lt * 25) * (1 - up))
        C.act(t, 0, look=(.8 * math.sin(lt * 7), .1 - .3 * up), wide=1, brow=-.6 * up, tilt=.12 * math.sin(lt * 17) * (1 - up), blink=lt - d * .8)
        c = middle(b)
        ar = {}
        for i in range(8):
            g = seg(k, .06 + .055 * i, .16 + .055 * i)
            g = g * (1 + .35 * math.sin(PI * g))
            up_ = i in (2, 3, 4, 5)
            ar[i] = dict(len=max(.03, g), up=lerp(.1, .75, up), curl=lerp(.75, -.05, g) - .15 * up * math.sin(lt * 5 + i), wave=.5, floor=False, first=lerp(0, .75 if up_ else .3, up))
        E.pose(t, c, 0, ar)
        for i, a in enumerate(E.A):
            a.show(k > .06 + .055 * i)
        cam((lerp(.9, -.5, ease(u)), lerp(-2.5, -3.6, ease(u)), lerp(1.4, 1.1, u)), (0, 0, lerp(.92, 1.0, u)), 27, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_candy(S, T):
    """One arm unwraps a candy. Another one is asleep on a small pillow, in a nightcap, with a bubble."""
    mv = W.city(seed=10, n=12)
    b = A.burghi(hat=False, cuffs=False)
    E = W.Eight(b=b)
    CA = K.empty("cnd", (0, 0, 0))
    rd, cr = K.pbr("cdr", (.92, .06, .03), .15, coat=1.), K.pbr("cdc", (1, .86, .60), .2, coat=1.)
    for i in range(10):
        a0, a1 = 2 * PI * i / 10, 2 * PI * (i + 1) / 10
        K.tube("cd", [(.018 * math.cos(a0), 0, .018 * math.sin(a0)), (.10 * math.cos(a0 + .5), 0, .10 * math.sin(a0 + .5)), (.165 * math.cos(a0 + 1.0), 0, .165 * math.sin(a0 + 1.0))], .028, rd if i % 2 else cr, CA, [.5, 1, 1.05])
    K.tube("cd", [(0, .01, -.16), (0, .01, -.50)], .012, cr, CA)
    PW = K.empty("plw", (.98, -.42, 0))
    o = K.prim("uv_sphere", "pw", K.pbr("pwm", (.98, .82, .50), .85, sss=.3), PW, loc=(0, 0, .085), scale=(.29, .22, .085), segments=60, ring_count=40)
    for v in o.data.vertices:                                                             # a cushion with four corners
        r = math.hypot(v.co.x, v.co.y) + 1e-6
        k = r / max(abs(v.co.x), abs(v.co.y), 1e-6)
        v.co.x, v.co.y = v.co.x * (1 + .85 * (k - 1)) , v.co.y * (1 + .85 * (k - 1))
    CP = K.empty("ncp", (0, 0, 0))
    V.lathe("nc", [(.075, 0), (.08, .02), (.065, .10), (.035, .20), (.0, .29)], K.pbr("ncm", (.05, .28, .60), .8, sss=.2), CP, n=36)
    K.prim("torus", "nc", K.pbr("ncw", (.97, .93, .84), .9, bump=.6, bscale=40), CP, loc=(0, 0, .01), major_radius=.075, minor_radius=.022, major_segments=36)
    K.prim("ico_sphere", "nc", K.pbr("ncw", (.97, .93, .84), .9), CP, loc=(0, 0, .30), subdivisions=3, radius=.036)
    BB = K.prim("uv_sphere", "zb", K.pbr("bbt", (.85, .98, 1), .03, coat=1., alpha=.5), None, segments=36, ring_count=24)
    nw = len(T.lines[7]["words"])
    a = T.w(7, nw // 2) - T.w(7) + .3

    def anim(t, lt, u):
        mv(t)
        place(b, 0, 0, .14, lerp(-.3, .35, ease(seg(lt, a - .3, a + .1))))
        k = ease(seg(lt, a - .3, a + .1))
        C.act(t, T.amp(t, "B"), look=(lerp(-.8, .8, k), lerp(.5, -.6, k)), wide=.6, brow=lerp(.6, -.4, k), nod=lerp(-.05, .12, k), blink=lt - 1.2)
        c = middle(b)
        CA.location = (-.72 + .05 * math.sin(lt * 5), -.45, 1.42 + .05 * math.sin(lt * 8))
        CA.rotation_euler = (0, .25 * math.sin(lt * 8), 0)
        h = CA.location + Vector((0, 0, -.40))
        E.pose(t, c, 0, {7: dict(to=h, via=(-.75, -.30, .62), hook=.9, under=(1, 0, 0)), 0: dict(to=(1.08, -.44, .19), via=(.70, -.35, .22), hook=0),
                         3: dict(first=.8, up=.6, floor=False, wave=.7), 4: dict(first=.8, up=.6, floor=False, wave=.7), 1: dict(first=.2, up=.4, curl=.4, floor=False), 6: dict(first=.4, up=.5, curl=.35, floor=False)})
        CP.location = (1.09, -.44, .20 + .01 * math.sin(lt * 3))
        CP.rotation_euler = (.0, 1.15, -.2)
        g = .5 + .5 * math.sin(lt * 3)
        BB.location, BB.scale = (1.02, -.66, .19 + .05 * g), (.025 + .045 * g,) * 3
        cam((lerp(-1.5, .8, ease(u)), lerp(-3.0, -3.2, u), lerp(1.7, 1.2, u)), (lerp(-.22, .30, ease(seg(lt, a - .5, a + .4))), -.1, lerp(1.0, .74, ease(u))), 28, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_clap(S, T):
    """A spotlight falls on two arms. They applaud themselves, bow, and applaud the bow. A third throws flowers."""
    mv = W.city(seed=11, n=12, k=.45)
    b = A.burghi(hat=False, cuffs=False)
    E = W.Eight(b=b)
    K.light("SPOT", (.7, -2.2, 4.4), 700, (1, .90, .64), .15, (0, 0, .9), angle=30, blend=.3)
    V.lathe("st", [(0, 0), (.62, 0), (.62, .10), (.58, .12), (0, .12)], K.pbr("stg", (.80, .10, .04), .4, coat=.5), None, n=70).location = (0, 0, 0)
    K.prim("torus", "st", K.pbr("gol", (1, .66, .22), .22, 1.), None, loc=(0, 0, .115), major_radius=.60, minor_radius=.018, major_segments=80)
    q = random.Random(3)
    FL = []
    for i in range(9):
        e = K.empty("flw", (0, 0, 0))
        cl = K.pbr("flw%d" % (i % 3), ((1, .30, .04), (1, .78, .10), (.90, .06, .03))[i % 3], .6, sss=.3)
        for j in range(6):
            a = 2 * PI * j / 6
            K.prim("uv_sphere", "fw", cl, e, loc=(.035 * math.cos(a), 0, .035 * math.sin(a)), scale=(.024, .012, .024), segments=16, ring_count=10)
        K.prim("uv_sphere", "fw", K.pbr("fwc", (.45, .22, .03), .7), e, loc=(0, -.008, 0), radius=.018, segments=16, ring_count=10)
        FL.append((e, q.uniform(-.45, .45), q.uniform(-.3, .2), q.uniform(0, .8), q.uniform(-4, 4)))
    d = T.w(9) - T.w(8)

    def anim(t, lt, u):
        mv(t)
        place(b, 0, 0, .12, .05 * math.sin(lt * 5))
        bow = math.exp(-((lt - d * .62) / .20) ** 2)
        C.act(t, T.amp(t, "B"), look=(.12 * math.sin(lt * 9), .9 - .9 * bow), wide=.7, brow=-.6, nod=-.14, blink=lt - .9)
        g = .5 + .5 * math.sin(lt * 21)
        c = middle(b)
        sp = lerp(.02, .24, g) * (1 - bow) + .30 * bow
        z_ = 1.98 - .30 * bow
        ar = {i: dict(to=(q * sp, -.34 - .2 * bow, z_), via=(q * (.62 + sp), -.30, 1.42), hook=0, out=(q, -.3, .0), under=(-q, 0, .1)) for i, q in ((0, 1), (7, -1))}
        ar.update({1: dict(first=.2, up=.5, curl=.4, floor=False), 6: dict(first=.3, up=.5, curl=.4, floor=False), 2: dict(first=.1, up=.3, curl=.4, floor=False), 5: dict(first=.1, up=.3, curl=.4, floor=False),
                   3: dict(first=-.3, up=0, len=.8), 4: dict(first=-.3, up=0, len=.8)})
        E.pose(t, c, 0, ar)
        for e, fx, fy, p, r in FL:
            k = seg(lt, p + .5, p + 1.3)
            e.location = (fx * (1.1 + .5 * k), -.45 + fy, lerp(2.6, .15, k * k)) if k > 0 else (0, 0, -9)
            e.rotation_euler = (r * k, 0, r * k * 2)
        cam((lerp(1.3, -.4, ease(u)), lerp(-3.2, -3.6, u), lerp(.6, 1.2, u)), (0, -.1, lerp(1.14, 1.10, u)), 27, roll=lerp(.09, -.05, u))
        return {}
    return anim


def watch(par=None, s=1.):
    """Ziad's diving watch."""
    E = K.empty("wtc", (0, 0, 0), par)
    E.scale = (s,) * 3
    K.prim("torus", "wt", K.pbr("wts", (.05, .05, .06), .6), E, scale=(1, 1, 2.0), major_radius=.052, minor_radius=.011, major_segments=44)
    K.prim("cylinder", "wt", K.pbr("gol", (1, .66, .22), .22, 1.), E, loc=(0, -.060, 0), rot=(PI / 2, 0, 0), radius=.046, depth=.022, vertices=40, bevel=.004)
    K.prim("cylinder", "wt", K.pbr("wtf", (.70, 1, .45), .3, emit=(.45, 1, .2), es=1.2), E, loc=(0, -.072, 0), rot=(PI / 2, 0, 0), radius=.037, depth=.004, vertices=40)
    for a, l in ((.5, .026), (2.2, .018)):
        K.prim("cube", "wt", K.pbr("5k", (.01, .01, .02), .04, coat=1.), E, loc=(l / 2 * math.sin(a), -.076, l / 2 * math.cos(a)), rot=(0, a, 0), scale=(.004, .002, l / 2), size=2)
    return E


def s_watch(S, T):
    """Ziad counts on his fingers. An arm comes from the wrong side of the picture, opens the strap with great care, and goes. It is orange."""
    mv = W.city(seed=12, n=12)
    b = A.burghi(hat=False, cuffs=False)
    E = W.Eight(b=b)
    z = A.ziad((.35, -.10, 0), -.10)
    WT = watch(s=1.35)
    L = Q.loose(None, r=.075, length=1.6)
    nw = len(T.lines[9]["words"])
    a = T.w(9, nw - 1) - T.w(9) + .3
    d = T.w(10) - T.w(9)

    def anim(t, lt, u):
        mv(t)
        place(b, -1.0, .1, 0, .3)
        C.act(t, 0, look=(.7, .2), wide=.4 + .5 * seg(lt, a - .3, a), brow=-.3, blink=lt - 1.0)
        E.pose(t, middle(b), .3, {3: dict(first=.6, up=.8, floor=False, wave=.6), 4: dict(first=.6, up=.7, floor=False, wave=.6), 7: dict(first=.2, up=.4, curl=.4, floor=False)})
        hands(z, HANG, ((.33, -.40, 1.24, .2, .7), (-.24, -.42, 1.24, .1, .9)), ease(seg(lt, .0, .35)))
        k = seg(lt, a - .2, a)
        K.face(z, brows=lerp(.2, 1, k), lids=.02, jaw=T.amp(t, "Z"), yaw=lerp(-.25, .45, ease(k)), blink=lt - .6)
        S3.wear(z)
        bpy.context.view_layer.update()
        w_ = z.matrix_world @ wrist(z)
        g = ease(seg(lt, .10, a - .35))
        o_ = ease(seg(lt, a - .15, d + .15))
        out = Vector((2.3, .2, 1.7))
        tip = Vector((1.9, -.1, 1.9)).lerp(w_ + Vector((.05, -.03, .05)), g).lerp(out, o_)
        L.set(*Q.reach((2.6, .5, 1.5), (-1, -.2, .3), tip, via=(tip.x + .45, -.10, tip.z + .30), hook=.55, under=(0, -.3, -1)))
        WT.location = w_ if o_ <= 0 else tip + Vector((-.05, 0, -.06))
        WT.rotation_euler = (.5, .9, 0) if o_ <= 0 else (.2, .9 + lt * 2, 0)
        cam((lerp(-.6, .9, ease(u)), lerp(-3.3, -2.7, u), lerp(1.2, 1.5, u)), (lerp(.05, .55, ease(u)), 0, lerp(1.18, 1.26, u)), 32, roll=lerp(-.06, .06, u))
        return {}
    return anim


def wrist(z, side="L"):
    """The wrist in the frame of the rig."""
    return z.pose.bones["IK-MSTR-Wrist." + side].matrix.translation.copy()


def s_swear(S, T):
    """He swears with all eight. Behind his head an orange ninth waves with a watch."""
    mv = W.city(seed=13, n=12)
    b = A.burghi(hat=False, cuffs=False)
    E = W.Eight(b=b)
    WT = watch(s=2.2)
    L = Q.loose(None, r=.080, length=1.7)

    def anim(t, lt, u):
        mv(t)
        place(b, 0, 0, .06, .08 * math.sin(lt * 9))
        C.act(t, T.amp(t, "B"), look=(.0, .1), wide=.8, brow=-1, tilt=.07 * math.sin(lt * 11), blink=lt - .7)
        k = ease(seg(lt, .0, .35))
        c = middle(b)
        ar = {}
        for i in range(8):
            f = (Q.Octo.AZ[i] + PI / 2) / (2 * PI) % 1                                    # a fan, seen from the front
            a = lerp(PI * -.02, PI * 1.02, (i + .5) / 8)
            e = c + Vector((math.cos(a) * .95, -.10 + .1 * (i % 2), math.sin(a) * .85 + .10))
            ar[i] = dict(to=tuple(c.lerp(e, max(.4, k))), via=tuple(c.lerp(e, .55) + Vector((.10 * math.sin(lt * 6 + i), 0, -.05))), hook=.0, under=(0, -1, 0), out=(math.cos(a), 0, math.sin(a) + .1))
        E.pose(t, c, 0, ar)
        g = ease(seg(lt, .5, .9)) * (1 - ease(seg(lt, 1.7, 2.1)))
        tip = Vector((lerp(2.3, 1.05, g), .55, lerp(2.2, 1.95 + .06 * math.sin(lt * 12), g)))
        L.set(*Q.reach((2.6, 1.0, .9), (-.4, 0, 1), tip, via=(1.7, .6, 2.0), hook=.6, under=(0, 0, -1)))
        WT.location, WT.rotation_euler = tip + Vector((-.08, -.10, -.02)), (0, .5 * math.sin(lt * 12), 0)
        cam((lerp(-1.1, .6, ease(u)), lerp(-3.1, -3.6, u), lerp(.8, 1.3, u)), (lerp(.0, .22, u), 0, lerp(1.10, 1.16, u)), 28, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_busy(S, T):
    """One octopus, one tired look, and eight arms at work: one paints, one plays chess, one pours tea, one knits, one fixes the lamp..."""
    mv = W.city(seed=14, n=12)
    O = Q.Octo(1.0, name="i5")
    O.R.location = (0, .55, .62)
    wd = K.pbr("dwd", (.42, .17, .05), .45, bump=.3, bscale=12, coat=.4)
    V.lathe("tb", [(0, .56), (1.28, .56), (1.32, .59), (1.28, .62), (0, .62)], wd, None, n=90).location = (0, .3, 0)
    V.lathe("tb", [(.30, 0), (.16, .1), (.12, .56)], wd, None, n=40).location = (0, .3, 0)
    go, cr = K.pbr("gol", (1, .66, .22), .22, 1.), K.pbr("cdc", (1, .86, .60), .2, coat=1.)
    PC = K.empty("pc", (-1.02, .05, .62))                                                 # the easel: a portrait of itself
    K.prim("cube", "ea", cr, PC, loc=(0, 0, .30), rot=(-.12, 0, .35), scale=(.21, .012, .26), size=2)
    K.prim("uv_sphere", "ea", K.pbr("eao", (.95, .28, .05), .5), PC, loc=(0, -.02, .36), rot=(0, 0, .35), scale=(.085, .008, .11), segments=30, ring_count=20)
    for i in range(5):
        K.tube("ea", [((i - 2) * .02, -.022, .28), ((i - 2) * .05, -.024, .20), ((i - 2) * .07, -.022, .16)], .014, K.pbr("eao", (.95, .28, .05), .5), PC, [1, 1, .4])
    BR = K.tube("br", [(0, 0, 0), (0, 0, .20)], .010, wd, K.empty("bre", (0, 0, 0))).parent
    CB = K.empty("cb", (.42, -.62, .625))                                                 # a small chess board
    for i in range(6):
        for j in range(6):
            K.prim("cube", "ch", cr if (i + j) % 2 else K.pbr("chd", (.22, .05, .02), .4, coat=.5), CB, loc=((i - 2.5) * .068, (j - 2.5) * .068, .008), scale=(.034, .034, .008), size=2)
    for i, (x, y) in enumerate(((0, 0), (2, 1), (4, 0), (1, 4), (3, 5), (5, 3))):
        V.lathe("cp", [(0, 0), (.022, 0), (.010, .03), (.014, .055), (0, .075)], cr if i < 3 else K.pbr("chd", (.22, .05, .02), .4, coat=.5), CB, n=20).location = ((x - 2.5) * .068, (y - 2.5) * .068, .016)
    PN = V.lathe("cp", [(0, 0), (.026, 0), (.012, .04), (.018, .075), (0, .10)], go, None, n=20)
    TP = K.empty("tp", (0, 0, 0))
    V.lathe("tp", [(0, 0), (.08, 0), (.115, .06), (.09, .13), (.03, .15), (.02, .17), (0, .175)], K.pbr("tpm", (.03, .42, .38), .2, coat=.9), TP, n=44)
    K.tube("tp", [(.10, 0, .05), (.17, 0, .08), (.20, 0, .13)], .018, K.pbr("tpm", (.03, .42, .38), .2, coat=.9), TP, [1.2, 1, .7])
    V.lathe("cu", [(0, 0), (.04, 0), (.06, .07), (.055, .07), (.036, .01), (0, .01)], cr, None, n=36).location = (-.30, -.70, .62)
    BK = K.empty("bk", (0, 0, 0))                                                         # a book
    for q in (-1, 1):
        K.prim("cube", "bk", K.pbr("bkc", (.75, .08, .03), .5), BK, loc=(q * .085, 0, .012), rot=(0, -q * .25, 0), scale=(.085, .11, .006), size=2)
        K.prim("cube", "bk", cr, BK, loc=(q * .080, -.0, .024), rot=(0, -q * .25, 0), scale=(.076, .10, .008), size=2)
    cu = [K.prim("cube", "cu", K.pbr("cb%d" % i, c, .3, coat=.6), None, scale=(.034,) * 3, size=2, bevel=.006) for i, c in enumerate(((.92, .10, .04), (1, .72, .08), (.06, .50, .30)))]

    def anim(t, lt, u):
        mv(t)
        L = lambda p: tuple(Vector(p) - O.R.location)
        br = Vector((-.93 + .05 * math.sin(lt * 7), -.02, 1.0 + .04 * math.sin(lt * 9)))
        BR.location, BR.rotation_euler = br, (.9, .5, 0)
        h = .5 + .5 * math.sin(lt * 2.2)
        PN.location = (.36, -.62, .66 + .16 * h)
        tp = Vector((-.55, -.70, .92))
        TP.location, TP.rotation_euler = tp, (0, .45, 0)
        BK.location, BK.rotation_euler = (.98, -.02, .98), (1.0, .1, -.5)
        cs = [Vector((.16 * math.cos(lt * 5 + i * 2.1) + .55, .55, 1.95 + .16 * math.sin(lt * 5 + i * 2.1))) for i in range(3)]
        for o, c in zip(cu, cs):
            o.location, o.rotation_euler = c, (lt * 4, lt * 3, 0)
        O.pose(t, look=(.75 * math.sin(lt * 1.6), -.3), lid=.40, tilt=.35, blink=lt - 1.5, arms={
            6: dict(to=L(br + Vector((0, -.02, .17))), via=L((-.75, .1, 1.35)), hook=.5), 0: dict(to=L(PN.location + Vector((0, 0, .10))), via=L((.30, -.40, 1.05)), hook=.35),
            7: dict(to=L(tp + Vector((-.10, 0, .15))), via=L((-.42, -.35, 1.25)), hook=.5), 1: dict(to=L((.98, .0, .92)), via=L((.75, .20, .80)), hook=.4),
            2: dict(to=L((.80, .55, 1.72)), via=L((1.05, .7, 1.3)), hook=.3), 3: dict(to=L((.28, .75, 1.95)), via=L((.55, 1.0, 1.4)), hook=.2), 5: dict(to=L((-.62, .6, 1.95 + .1 * math.sin(lt * 6))), via=L((-.9, .8, 1.3)), hook=.7),
            4: dict(first=1.0, up=.6, floor=False, wave=.8)})
        cam((lerp(-1.6, 1.0, ease(u)), lerp(-3.4, -3.0, u), lerp(1.2, 1.9, u)), (lerp(-.1, .08, u), .1, lerp(1.10, 1.08, u)), 28, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_nomind(S, T):
    """He lifts the lid of his own head, to check. Inside: a spring, a moth, and an echo. His arms have tied themselves into a bow."""
    mv = W.city(seed=15, n=12)
    b = A.burghi(hat=False, cuffs=False)
    E = W.Eight(b=b)
    H = bpy.data.objects["b_head"]
    LD = K.empty("lid", (0, .10, .40), H)
    for o in list(H.children):
        if o.name.split(".")[0] in ("screw", "shaft", "slot"):
            o.location.z -= .40
            o.location.y -= .10
            o.parent = LD
    K.prim("uv_sphere", "ldp", K.pbr("b_teal", (.0, .36, .40), .25, coat=.8), LD, loc=(0, -.10, -.02), scale=(.21, .175, .09), segments=48, ring_count=30)
    K.prim("cylinder", "hol", K.pbr("5k", (.01, .01, .02), .04, coat=1.), H, loc=(0, 0, .435), scale=(1, .84, 1), radius=.185, depth=.03, vertices=50)
    sp = K.tube("spr", [(.05 * math.cos(i * .8), .05 * math.sin(i * .8), i * .008) for i in range(34)], .009, K.pbr("b_st", (.5, .53, .56), .28, 1.), K.empty("sprE", (0, 0, .44), H))
    M = K.empty("mth", (0, 0, 0))                                                         # the moth
    wg = K.pbr("mtw", (.95, .68, .30), .8, sss=.3)
    K.prim("uv_sphere", "mt", K.pbr("mtb", (.30, .14, .05), .8), M, scale=(.014, .035, .014), segments=16, ring_count=10)
    WG = []
    for q in (-1, 1):
        e = K.empty("mw", (0, 0, 0), M)
        K.mesh("mt", [(0, -.02, 0), (q * .09, -.05, 0), (q * .10, .02, 0), (q * .06, .06, 0), (0, .025, 0)], [(0, 1, 2, 3, 4)], wg, e, smooth=False)
        WG.append((e, q))
    L = Q.loose(None, r=.075, length=1.5)
    nw = len(T.lines[12]["words"])
    a = T.w(12, max(0, nw - 2)) - T.w(12) + .2
    d = T.dur - T.w(12) + .3 if hasattr(T, "dur") else 4.

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, a - .35, a + .1))
        place(b, 0, 0, .04, .06 * math.sin(lt * 3))
        C.act(t, T.amp(t, "B"), look=(.0, lerp(-.5, .95, k)), wide=.3 + .5 * k, brow=-.7, nod=lerp(.10, .16, k), blink=lt - 1.0)
        LD.rotation_euler.x = -1.25 * k
        sp.parent.scale = (1, 1, max(.05, k * (1 + .4 * math.sin(lt * 18) * math.exp(-3 * max(0, lt - a)))))
        c = middle(b)
        h = H.matrix_world @ Vector((.0, .12, .52 + .16 * k))
        ar = {}
        for i in (0, 1, 2, 5, 6, 7):                                                      # the bow
            q = 1 if i < 4 else -1
            ar[i] = dict(to=(q * .05, -.42, .52 + .05 * (i % 3)), via=(q * (.75 + .1 * (i % 3)), -.35, .35 + .42 * (i % 3)), hook=.5, hside=q, under=(0, -1, 0))
        ar[3] = dict(to=tuple(h + Vector((.10, .05, .0))), via=(.75, .35, 1.4), hook=.3)
        ar[4] = dict(first=1.0, up=.6, floor=False, wave=.9)
        E.pose(t, c, 0, ar)
        g = max(0, lt - a - .1)
        M.location = H.matrix_world @ Vector((.10 * math.sin(g * 5), -.05 * g, .46 + .25 * min(g, 1.6))) if g > 0 else (0, 0, -9)
        M.rotation_euler = (.5, .3 * math.sin(g * 6), g * 2)
        for e, q in WG:
            e.rotation_euler.y = q * .9 * math.sin(lt * 40)
        L.show(False)
        cam((lerp(1.2, -.4, ease(u)), lerp(-3.2, -2.7, u), lerp(1.2, 1.75, u)), (0, 0, lerp(1.00, 1.14, u)), 28, roll=lerp(.07, -.04, u))
        return {}
    return anim
