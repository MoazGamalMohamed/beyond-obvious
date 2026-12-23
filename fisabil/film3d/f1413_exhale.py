"""FILM 14, scene 13: a long breath out.

Lines: 0 Z and she went on breathing, year after year | 1 B and is one straw enough? | 2 Z no; so they set another one, and then another | 3 B a lake with all these straws! As if she were at a party! |
4 Z and in the year two thousand and nineteen most of her gas had gone out | 5 B we have defused the bomb! | 6 Z yes; but the straw must stay open, because the earth is still blowing |
7 B and at their other lake there is a device that smells the gas and screams!
"""
import math
import random

try:
    import bpy
    import cast as C
    import club as Q
    import grove as G
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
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
SOURCES = [(2, 2, "EARTH Magazine"), (4, 4, "Nature 2021"), (6, 6, "J. African Earth Sci. 2020"), (7, 7, "Smithsonian Magazine")]
BLU = (.006, .19, .17)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_years)), dict(t0=w(1) - .3, f=live(s_enough)), dict(t0=w(2) - .3, f=live(s_three)), dict(t0=w(3) - .3, f=live(s_party)), dict(t0=w(4) - .3, f=live(s_empty)), dict(t0=w(5) - .3, f=live(s_done)),
            dict(t0=w(6) - .3, f=live(s_earth)), dict(t0=w(7) - .3, f=live(s_siren))]


def s_years(S, T):
    """And she went on breathing, year after year. The camera circles the white fountain; with every round it is another time: morning gold, noon, evening, stars; on the shore a small tree becomes a big one."""
    W_ = L.Country("day", BLU, c=(0, 11), r=(9.4, 8.2), seed=19., grass=700, k=1., clear=((-3, 3.6), (-9, 2.4)), trees=36)
    RF, WH, tp = L.raft((0, 11, 0), 1.3)
    FO = L.Fountain((0, 11.33, 1.3), 2600, .050, .16, 3)
    TR = L.flattree((2.1, 1.5, W_.h(2.1, 1.5) - .05), 1., 5)
    AR = [o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "AREA"]
    e0 = [o.data.energy for o in AR]
    SU = K.prim("uv_sphere", "suu", K.pbr("suu", (1, .7, .2), .5, emit=(1, .62, .14), es=4.), None, radius=2.0, segments=40, ring_count=26)
    sk = [m for m in bpy.data.materials if m.use_nodes and any(n.type == "VALTORGB" for n in m.node_tree.nodes) and any(n.type == "EMISSION" for n in m.node_tree.nodes)]
    q = np.random.default_rng(3)
    ST = W.Dots(160, (.9, 1, .8), 2., "sta")
    X = np.stack([q.uniform(-50, 50, 160), np.full(160, 55.), q.uniform(8, 40, 160)], 1)

    def anim(t, lt, u):
        W_.wave(lambda X, Y: .03 * np.sin(4 * np.hypot(X, Y - 11) - lt * 9) * np.exp(-.25 * np.hypot(X, Y - 11)))
        W_.grass.set(t * 1.5)
        FO.set(t, 6.4 + .3 * math.sin(lt * 2), .10 * math.sin(lt * .9))
        a = lt * 2.3 + .6
        s = math.sin(a)
        d = seg(s, -.35, .45)
        W_.sun.data.energy = lerp(.45, 3.0, d)
        W_.sun.data.color = (1, lerp(.62, .90, seg(s, .1, .9)), lerp(.25, .66, seg(s, .1, .9)))
        W_.sun.rotation_euler = (.9 * math.cos(a) * .6 + .5, -1.0 * math.cos(a), 0)
        SU.location = (-26 * math.cos(a), 52, -2 + 24 * s)
        for o, e in zip(AR, e0):
            o.data.energy = e * lerp(.55, 1, d)
        for m in sk:
            for nd in m.node_tree.nodes:
                if nd.type == "EMISSION":
                    nd.inputs["Strength"].default_value = lerp(.10, 1., d)
        ST.set(X, .09 * (1 - d) * np.ones(160) + 1e-5)
        TR.scale = (lerp(.22, 1.05, u),) * 3
        cam((lerp(-2.8, 2.6, u), lerp(-3.6, -3.0, u), lerp(1.7, 2.2, u)), (lerp(.7, .0, u), 11, lerp(3.2, 3.6, u)), 29, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_enough(S, T):
    """And is one straw enough? He looks through a real juice straw like through a telescope, first at the big lake, then at us; one huge eye in the little ring; he does the sums on his claws."""
    W_ = L.Country("day", BLU, c=(.6, 11), r=(10, 8.6), seed=19., grass=900, clear=((-3, 3), (-9, 2.4)), k=1.05)
    FO = L.Fountain((1.9, 10, .2), 1200, .045, .16, 3)
    b = L.burghi()
    h0 = W_.h(0, 0)
    SW = K.empty("stw", (0, 0, 0))
    a_, b_ = L.mat("st1", (.90, .28, .015), .3, coat=.6), L.mat("st2", (.95, .88, .68), .3, coat=.6)
    for i in range(12):
        V.lathe("sw", [(.028, 0), (.036, 0), (.036, .0505), (.028, .0505)], a_ if i % 2 else b_, K.empty("s", (0, 0, .05 * i), SW), n=30)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        FO.set(t, 4.2, .05)
        k = ease(seg(u, .38, .56))
        r = lerp(.95, .0, k)
        bu(T, t, lt, b, -.12, 0, r, z=h0, look=(0, 0), wide=.8, brow=.4, tilt=.06 * math.sin(lt * 2), arms=(lerp(1.0, 1.9 + .2 * math.sin(lt * 10), seg(u, .6, .7)), 2.05), blink=9)
        L.visor(0)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        SW.matrix_world = H @ Matrix.Translation((.150, -.36, .21)) @ Matrix.Rotation(PI / 2 + .04 * math.sin(lt * 3), 4, "X")
        cam((lerp(-1.3, .55, ease(u)), lerp(-3.0, -2.5, u), h0 + lerp(1.2, 1.4, u)), (.05, 0, h0 + 1.15), 30, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_three(S, T):
    """No; so they set another one, and then another. From the air: one white tree in the dark blue lake; with the second word a second shoots up, then a third; their rings meet and cross on the water."""
    W_ = L.Country("day", BLU, c=(0, 13), r=(11, 9.6), seed=19., grass=0, k=1.1, trees=60, bush=50, amp=1.5)
    P = [(-.4, 12.0), (-4.2, 14.6), (3.9, 15.0)]
    FO, RF = [], []
    for i, (x, y) in enumerate(P):
        RF.append(L.raft((x, y, 0), .9)[0])
        FO.append(L.Fountain((x, y + .22, .9), 1700, .050, .17, 3 + i))

    def anim(t, lt, u):
        t1, t2 = T.we(2) - T.w(2), 0
        k = [1, ease(seg(u, .34, .50)), ease(seg(u, .66, .82))]
        W_.wave(lambda X, Y: sum(.028 * kk * np.sin(3.6 * np.hypot(X - x, Y - y) - lt * 8) * np.exp(-.22 * np.hypot(X - x, Y - y)) for kk, (x, y) in zip(k, P)))
        for i in range(3):
            RF[i].scale = (max(1e-3, .9 * (1 if i == 0 else seg(u, .24 + .32 * (i - 1), .32 + .32 * (i - 1)))),) * 3
            FO[i].set(t, max(.001, 5.4 * k[i]), .05 * math.sin(lt + i))
        cam((lerp(-3.8, 3.0, ease(u)), lerp(-3.5, -4.6, u), lerp(5.4, 7.8, u)), (0, 13, lerp(1.9, 1.4, u)), 28, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_party(S, T):
    """A lake with all these straws! As if she were at a party! In his eyes it becomes one: on the rim of the crater sits a slice of orange as big as a house, a paper umbrella stands in the water, striped straws everywhere; he blows a paper horn that rolls out."""
    W_ = L.Country("day", (.02, .34, .24), c=(.3, 9.5), r=(9.4, 7.6), seed=19., grass=700, k=1.1, clear=((-3, 3), (-9, 2)))
    q = random.Random(5)
    SW = []
    for i, (x, y, a, s) in enumerate(((-3.6, 8.6, -.22, 1.), (-1.5, 11.5, .10, 1.1), (1.0, 8.0, .20, .9), (3.8, 10.6, -.12, 1.15), (5.6, 8.6, .26, .9), (-5.8, 11.6, .16, 1.05))):
        E = K.empty("pst", (x, y, -1))
        m2 = (L.mat("st1", (.90, .28, .015), .3, coat=.6), L.mat("st3", (.03, .40, .24), .3, coat=.6), L.mat("st4", (.92, .58, .04), .3, coat=.6))[i % 3]
        for j in range(14):
            K.prim("cylinder", "sw", m2 if j % 2 else L.mat("st2", (.95, .88, .68), .3, coat=.6), E, loc=(0, 0, .17 + .34 * j), radius=.20, depth=.342, vertices=40)
        SW.append((E, a, s))
    OS = K.empty("ora", (-5.0, 13.6, 2.6))
    pe, wh, fl = L.mat("ope", (.92, .34, .01), .5, bump=.4, bscale=30), L.mat("owh", (.96, .82, .52), .7), L.mat("ofl", (.98, .46, .02), .25, coat=.6, emit=(1, .42, .02), es=.12, bump=.4, bscale=6)
    K.prim("cylinder", "or", pe, OS, rot=(PI / 2, 0, 0), radius=2.6, depth=.5, vertices=90, bevel=.06)
    K.prim("cylinder", "or", wh, OS, loc=(0, -.04, 0), rot=(PI / 2, 0, 0), radius=2.40, depth=.50, vertices=90)
    for i in range(9):
        a0, a1 = 2 * PI * i / 9 + .06, 2 * PI * (i + 1) / 9 - .06
        am = (a0 + a1) / 2
        v = [(.22 * math.cos(am), .22 * math.sin(am))] + [(2.16 * math.cos(lerp(a0, a1, j / 10)), 2.16 * math.sin(lerp(a0, a1, j / 10))) for j in range(11)]
        K.mesh("ofl", [(x, -.34, z) for x, z in v] + [(x, -.2, z) for x, z in v], [tuple(range(12))] + [(j, (j + 1) % 12, 12 + (j + 1) % 12, 12 + j) for j in range(12)], fl, OS, False)
    UM = K.empty("umb", (2.4, 11.6, -.4))
    UM.rotation_euler = (.10, .30, 0)
    K.prim("cylinder", "um", L.WOOD(), UM, loc=(0, 0, 2.2), radius=.06, depth=4.8, vertices=20)
    n = 10
    for i in range(n):
        a, b_ = 2 * PI * i / n, 2 * PI * (i + 1) / n
        K.mesh("um", [(0, 0, 4.6), (2.1 * math.cos(a), 2.1 * math.sin(a), 3.7), (2.1 * math.cos(b_), 2.1 * math.sin(b_), 3.7), (2.0 * math.cos((a + b_) / 2), 2.0 * math.sin((a + b_) / 2), 3.62)], [(0, 1, 3), (0, 3, 2)], L.ORNG() if i % 2 else L.CREAM(), UM, False)
    b = L.burghi()
    h0 = W_.h(-.35, 0)
    HN = K.empty("hrn", (0, 0, 0))
    cc = L.mat("hrc", (.92, .58, .04), .6)
    K.prim("cone", "hn", L.ORNG(), HN, loc=(0, -.06, 0), rot=(PI / 2, 0, 0), radius1=.045, radius2=.018, depth=.14, vertices=30)
    PP = K.mesh("hnp", [(0, 0, 0)] * 120, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(59)], cc, HN)
    PP.modifiers.new("t", "SOLIDIFY").thickness = .008

    def anim(t, lt, u):
        W_.wave(lambda X, Y: .012 * np.sin(X * 2.4 + lt * 3) * np.sin(Y * 2 - lt * 2))
        W_.grass.set(t)
        for i, (E, a, s) in enumerate(SW):
            k = seg(u, .02 + .05 * i, .16 + .05 * i)
            e = 1 + 2.2 * (k - 1) ** 3 + 1.2 * (k - 1) ** 2
            E.scale, E.rotation_euler = (s, s, max(1e-3, s * e)), (.05 * math.sin(lt * 2 + i), a + .04 * math.sin(lt * 3 + i), 0)
        UM.rotation_euler.z = lt * .6
        OS.rotation_euler.y = .06 * math.sin(lt * 2)
        g = max(0, math.sin((u - .52) * 13)) * (u > .52)
        bu(T, t, lt, b, -.35, 0, .35 + .10 * math.sin(lt * 4), z=h0 + .05 * abs(math.sin(lt * 6)), look=(.4, .2), wide=.4, brow=.6, tilt=.10 * math.sin(lt * 6), arms=(2.3 + .3 * math.sin(lt * 6), 2.2 - .3 * math.sin(lt * 6)), blink=lt - 1.3)
        L.visor(0)
        bpy.context.view_layer.update()
        HN.matrix_world = bpy.data.objects["b_head"].matrix_world @ Matrix.Translation((0, -.36, .07))
        V_ = []
        ln = .75 * g + .02
        for i in range(60):
            s = i / 59 * .75
            if s < ln:
                y, z = -.13 - s, .015 * math.sin(s * 9)
            else:
                f = (s - ln) * 13
                r = .055 * (1 - .06 * f)
                y, z = -.13 - ln - r * math.sin(f), .055 - r * math.cos(f)
            V_ += [(-.028, y, z), (.028, y, z)]
        for v, c in zip(PP.data.vertices, V_):
            v.co = c
        PP.data.update()
        HN.hide_render = PP.hide_render = u < .48
        for c in HN.children:
            c.hide_render = u < .48
        cam((lerp(1.6, -.5, u), lerp(-3.9, -4.3, u), h0 + lerp(1.3, 1.7, u)), (lerp(-.1, .15, u), 1, h0 + lerp(1.25, 1.55, u)), 26, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_empty(S, T):
    """In the year two thousand and nineteen most of her gas had gone out. Her bed at sunrise: she lets a long breath out, gold dust flies from her mouth up into the light; the blanket hill sinks and sinks, her cheeks grow flat; she smiles in her sleep."""
    from f1407_breath import Lady
    W_ = L.Country("dawn", None, h=lambda x, y: .05 * K.fbm(x * .5, y * .5, 1., 3) + 1.9 * seg(math.hypot(x / 1.25, y - 3), 4.5, 15) ** 1.2 * (1.2 + K.fbm(x * .2, y * .2, 3., 3)) * (y > -1), clear=((-3.6, 3.6), (-9, 5)), grass=900, trees=34, k=1.1)
    LD = Lady(7)
    dk = L.mat("ldk", (.003, .05, .05), .4)
    SM = K.tube("ldk", [(-.10, -.465, -.15), (-.04, -.488, -.19), (.04, -.488, -.19), (.10, -.465, -.15)], .013, dk, LD.Hd)
    n = 700
    D = W.Dots(n, (1, .66, .14), 2.6, "gld")
    q = np.random.default_rng(3)
    p, a, r, v = q.uniform(0, 1, n), q.uniform(0, 6.3, n), q.uniform(0, 1, n), q.uniform(.7, 1.3, n)

    def anim(t, lt, u):
        W_.grass.set(t)
        k = ease(seg(u, .08, .84))
        LD.set(t, .2 * math.sin(lt * 2) * k, 1.15 * (1 - k))
        LD.M.scale = (.05 * (1 - k) + .002, .03, .055 * seg(u, .06, .12) * (1 - seg(u, .80, .88)) + .001)
        SM.hide_render = u < .84
        f = (p + lt * .22 * v) % 1
        m = Vector((-.92, -.40, .95))
        sp = .08 + 1.6 * f ** 1.2
        x = m.x + .9 * f + sp * r * np.cos(a + f * 3) * .6
        y = m.y - .5 * f + sp * r * np.sin(a + f * 3) * .35
        z = m.z + 2.6 * f ** 1.4 + .15 * np.sin(f * 9 + a)
        on = np.clip((seg(u, .06, .16) * (1 - .9 * seg(u, .62, .95))) * 1.3 - p * .3, 0, 1)
        D.set(np.stack([x, y, z], 1), .020 * on * (1 - f) ** .5 * np.minimum(1, f * 14) + 1e-5)
        cam((lerp(1.6, -.9, ease(u)), lerp(-4.9, -4.0, u), lerp(1.7, 1.5, u)), (lerp(.15, -.25, u), 0, lerp(1.35, 1.20, u)), 28, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_done(S, T):
    """We have defused the bomb! He rolls along the shore and winds up the whole line of warning flags round himself like a scarf; at the end he stands there as a flag post and throws his claws up."""
    W_ = L.Country("day", BLU, c=(.4, 11), r=(10, 8.8), seed=19., grass=900, clear=((-3, 3), (-9, 2.2)), k=1.05)
    FO = L.Fountain((-2.6, 10, .2), 1300, .045, .16, 3)
    FO2 = L.Fountain((3.2, 11.5, .2), 1300, .045, .16, 4)
    b = L.burghi()
    n = 26
    PN, rn = [], 34
    TB_ = K.tube("frp", [(0, 0, 0)] * rn, .010, L.ROPE(), bpy.data.objects["b_body"])
    B = bpy.data.objects["b_body"]
    path = lambda s: Vector(((.36 + .015 * math.sin(s * 3)) * math.cos(s), (.33 + .015 * math.sin(s * 3)) * math.sin(s), .40 - .022 * s))
    for i in range(n):
        d = .05
        PN.append(K.mesh("fl", [(-d, 0, 0), (d, 0, 0), (0, -.01, -.12)], [(0, 1, 2)], L.ORNG() if i % 2 else L.CREAM(), B, False))

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        FO.set(t, 3.6, .05)
        FO2.set(t, 3.4, -.05)
        k = ease(seg(u, .02, .55))
        x = lerp(-1.9, .25, k)
        h = W_.h(x, .1)
        up = ease(seg(u, .56, .68))
        sm = 15.5 * k + .01
        P = [path(sm * i / (rn - 1)) for i in range(rn)]
        for p, c in zip(TB_.data.splines[0].bezier_points, P):
            p.co = c
        for i, o in enumerate(PN):
            s = 15.5 * (i + .5) / n
            o.hide_render = s > sm
            c = path(s)
            o.location, o.rotation_euler = c, (.0, 0, s + PI / 2)
            o.rotation_euler.x = .25 * math.sin(t * 5 + i)
        bu(T, t, lt, b, x, .10, lerp(4 * PI, .05, k), z=h + .16 * math.sin(PI * seg(u, .58, .74)), look=(.2, .2 + .3 * up), wide=.5, brow=.5, tilt=.08 * math.sin(lt * 5), arms=(lerp(1.2, 2.75, up), lerp(1.2, 2.75, up)), blink=lt - 1.5)
        L.visor(0)
        cam((lerp(-1.2, .9, u), lerp(-3.8, -3.2, u), h + lerp(1.0, 1.35, u)), (lerp(-.9, .15, k), 0, h + 1.05), 29, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_earth(S, T):
    """Yes; but the straw must stay open, because the earth is still blowing. One picture from the magma to the sky: the golden chest below swells, beads climb the cracks, the striped straw drinks them, the fountain on top beats in the same rhythm."""
    from f1407_breath import CR, section, water
    from f1411_straw import straw
    h, fl = section("deep")
    water(fl, [(.03, .42, .34), (.015, .30, .26), (.010, .20, .19), (.006, .14, .14)])
    gl = K.pbr("mgm", (.62, .07, .003), .5, emit=(1, .16, .003), es=.5, bump=1., bscale=1.6, col2=(.80, .22, .008), cscale=1.)
    MG = K.prim("ico_sphere", "mgm", gl, None, loc=(0, .1, -14.6), subdivisions=6)
    v0 = np.array([v.co[:] for v in MG.data.vertices])
    v0 *= (1 + .22 * np.array([K.fbm(*(v * 1.3), 4) for v in v0]))[:, None]
    MG.data.vertices.foreach_set("co", v0.astype(np.float32).ravel())
    cm = K.pbr("crg", (.5, .10, .006), .6, emit=(1, .20, .004), es=.5)
    for c in CR:
        K.tube("crg", [(x, -.03, z) for x, z in c], .10, cm, None, [1.6, 1.1, .9, 1., .8, .6])
    RG = straw(.10, 36, .108)
    RG.rotation_euler, RG.location = (PI, 0, 0), (0, -.14, .28)
    RF = L.raft((0, .35, -.02), .7)[0]
    FO = L.Fountain((0, .45, .70), 1700, .055, .20, 3)
    n = 460
    D = W.Dots(n, (1, .72, .22), 3., "gas")
    q = np.random.default_rng(3)
    c, p, e = q.integers(0, 3, n), q.uniform(0, 1, n), q.normal(0, .055, (n, 2))
    A = np.array([[*map(list, k), [0, -3.6], [0, .5]] for k in CR])
    for i in range(8):
        x = (-1 if i % 2 else 1) * (5.6 + 1.5 * (i // 2))
        L.flattree((x, .9 + .5 * (i % 3), h(x) - .1), 1.0, i)

    def anim(t, lt, u):
        b = .5 + .5 * math.sin(lt * 1.9 - 1.2)
        MG.scale = (4.6 * (1 + .06 * b), 1.0, 1.9 * (1 + .16 * b))
        gl.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .28 + .42 * b
        cm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .3 + .45 * b
        FO.set(t, 3.2 + .9 * b, .05)
        k = (p + lt * .14) % 1
        s = np.clip(k, 0, .9999) * 7
        i = s.astype(int)
        f = (s - i)[:, None]
        Pp = A[c, i] * (1 - f) + A[c, i + 1] * f
        w = np.where(k > .8, .5, 1)
        D.set(np.stack([Pp[:, 0] + e[:, 0] * w, np.full(n, -.30), Pp[:, 1] + e[:, 1] * w], 1), .055 * np.minimum(1, k * 12))
        r = ease(seg(u, .05, .85))
        zc = lerp(-13.4, -4.6, r)
        cam((lerp(-2.2, 1.6, u), lerp(-11, -24, r), zc + 1), (0, 0, zc), 28, roll=.05 * math.sin(PI * 2 * u))
        return {}
    return anim


def s_siren(S, T):
    """At their other lake there is a device that smells the gas and screams! On a pole: a sun panel for a hat, a brass horn for a mouth, and a big nose. It sniffs left, sniffs right, sniffs at Burghi... and screams so that he flies out of the picture."""
    W_ = L.Country("day", (.004, .24, .20), c=(-.5, 11), r=(10, 8.6), seed=20., grass=900, clear=((-3, 3), (-9, 2.4)), k=1.05)
    x0 = .50
    h0 = W_.h(x0, .1)
    b = L.burghi()
    K.prim("cylinder", "po", L.STEEL(), None, loc=(x0, .1, h0 + .70), radius=.045, depth=1.5, vertices=30)
    HD = K.empty("shd", (x0, .1, h0 + 1.45))
    c = L.mat("srn", (.88, .50, .04), .35, coat=.6)
    Q.box((0, 0, .02), (.20, .16, .19), c, HD, bev=.05)
    Y = Q.eyes(HD, .070, .095, -.165, .09)
    ns = L.mat("sno", (.80, .28, .02), .4, coat=.5, sss=.2)
    NO = K.empty("nos", (0, -.17, -.03), HD)
    K.tube("no", [(0, 0, .07), (0, -.09, .02), (0, -.13, -.05)], .055, ns, NO, [.8, 1.1, 1.35])
    for s in (-1, 1):
        K.prim("uv_sphere", "no", ns, NO, loc=(s * .055, -.105, -.055), radius=.045, segments=24, ring_count=16)
        K.prim("uv_sphere", "no", Q.BLACK(), NO, loc=(s * .035, -.135, -.092), scale=(.018, .020, .012), segments=16, ring_count=10)
    HR = K.empty("hor", (0, -.13, -.20), HD)
    br = L.mat("ltb", (.62, .36, .07), .3, .9, bump=.2, bscale=20)
    o = V.lathe("hr", [(.03, 0), (.04, .06), (.07, .13), (.14, .20), (.15, .205), (.13, .19), (.05, .10)], br, HR, n=50)
    o.rotation_euler.x = PI / 2 + .1
    PA = K.empty("pan", (0, .02, .30), HD)
    Q.box((0, 0, 0), (.34, .22, .015), L.mat("ste", (.03, .10, .08), .4), PA, (.35, 0, 0), .006)
    for i in range(4):
        for j in range(2):
            Q.box((-.24 + .16 * i, -.10 + .20 * j - .006, .018 + (-.034 + .068 * j)), (.072, .090, .004), L.mat("cel", (.01, .16, .20), .12, coat=1.), PA, (.35, 0, 0), .002)
    LM = K.pbr("alr", (.8, .10, .01), .3, coat=.6, emit=(1, .12, .01), es=.1)
    K.prim("uv_sphere", "al", LM, HD, loc=(.16, 0, .24), radius=.05, segments=24, ring_count=16)
    RG = G.Rings(7, (1, .62, .10), .8)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        k = seg(u, .54, .58)
        sn = abs(math.sin(lt * 11)) * (1 - k)
        yw = lerp(.6, -.6, ease(seg(u, .05, .25))) if u < .32 else lerp(-.6, -.95, ease(seg(u, .32, .42)))
        HD.rotation_euler = (-.10 * k + .03 * math.sin(lt * 50) * k, .04 * math.sin(lt * 47) * k, yw)
        NO.scale = (1 + .12 * sn, 1 + .20 * sn, 1 - .06 * sn)
        for q, p in Y:
            q.scale = (1 + .35 * k, 1, 1 + .35 * k)
            q.rotation_euler = (.35 * (1 - k), 0, 0)
        HR.scale = (1 + .55 * k + .12 * k * math.sin(lt * 43),) * 3
        LM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .05 + 1.6 * k * (math.sin(lt * 18) > 0)
        d = Vector((math.sin(yw), -math.cos(yw), 0))
        A = []
        for i in range(7):
            e = (lt * 1.7 + i / 7) % 1
            if k > 0:
                A.append((HD.location + d * (.30 + 1.1 * e) + Vector((0, 0, -.2)), (.08 + .36 * e), .016 * (1 - e), PI / 2))
        RG.set(A)
        for o_ in RG.O:
            o_.rotation_euler = (PI / 2, 0, yw)
        f = seg(u, .57, .80)
        bu(T, t, lt, b, -.45 - 2.7 * f, -.12 - .4 * f, lerp(.75, .4, k), z=W_.h(-.45, -.1) + 1.3 * math.sin(PI * f * .7), look=(.6, .15), wide=.3 + .7 * k, brow=.4 + .5 * k, arms=(lerp(1.1, 2.6, k), lerp(1.7, 2.6, k)), blink=lt - 1.1)
        b.rotation_euler.y = -3.2 * f
        L.visor(0)
        cam((lerp(-1.1, .5, u), lerp(-3.4, -3.1, u), h0 + lerp(1.1, 1.4, u)), (.04, 0, h0 + 1.20), 29, roll=lerp(.05, -.05, u) + .015 * k * math.sin(lt * 53))
        return {}
    return anim
