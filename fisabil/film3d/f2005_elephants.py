"""FILM 20, scene 5: a hundred elephants.

Lines: 0 B these walls are cotton! They weigh nothing! | 1 Z come, let us weigh a cloud: a small white one | 2 B it will be lighter than my hat! (a small cloud floats onto the scale; it crashes) | 3 Z five hundred tons of water drops! | 4 B how many elephants is that? | 5 Z about a hundred elephants! |
6 B all these elephants above my head?! And why does it not fall? | 7 Z because they are very small drops, in a very wide place | 8 B so it is ground elephants! | 9 Z and this store is much, much heavier! | 10 B I do not want to know the number!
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
SOURCES = [(3, 3, "USGS"), (7, 7, "USGS")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_cotton)), dict(t0=w(1) - .3, f=live(s_leash)), dict(t0=w(2) - .3, f=live(s_hat)), dict(t0=e(2) + .15, f=live(s_crash)), dict(t0=w(3) - .3, f=live(s_tons)), dict(t0=w(4) - .3, f=live(s_howmany)), dict(t0=w(5) - .3, f=live(s_hundred)),
            dict(t0=w(6) - .3, f=live(s_above)), dict(t0=w(7) - .3, f=live(s_drops)), dict(t0=w(8) - .3, f=live(s_mill)), dict(t0=w(9) - .3, f=live(s_store)), dict(t0=w(10) - .3, f=live(s_no))]


def pet(loc=(0, 0, 0), s=1., par=None, eyes=True):
    """The little white cloud with a face; about 1 wide."""
    E = K.empty("pet", loc, par)
    E.scale = (s,) * 3
    for i, (x, y, z, r) in enumerate(((0, 0, .02, .30), (-.28, .02, -.05, .21), (.28, .02, -.04, .22), (-.12, .0, .20, .20), (.14, .02, .17, .18), (-.46, .02, -.10, .12), (.46, .02, -.09, .13))):
        I.puff((x, y, z), r, "lemon", E, i)
    if eyes:
        for q in (-1, 1):
            K.prim("uv_sphere", "pe", A.CREAM(), E, loc=(q * .095, -.285, .10), scale=(.070, .045, .080), segments=30, ring_count=18)
            K.prim("uv_sphere", "pe", A.BLACK(), E, loc=(q * .090, -.325, .10), scale=(.030, .018, .040), segments=22, ring_count=14)
        K.prim("uv_sphere", "pe", I.RED(), E, loc=(0, -.330, -.02), scale=(.035, .015, .016), segments=20, ring_count=12)
    return E


def herd(P, umb=False, rot=None):
    """Elephants copied from three posed ones; P = [(x, y, z, rot, s, k)]. Returns the empties."""
    MD = []
    for k, c in enumerate(((.36, .30, .21), (.42, .32, .20), (.30, .29, .22))):
        e = H_.Elephant((0, 0, 0), 0, 1., c, towel=False)
        e.pose(1. + k, 1.2 * k + .3, (.2 * (k - 1), 0))
        bpy.context.view_layer.update()
        MD.append(e)
    PR = []
    for e in MD:
        L = [o for o in e.E.children_recursive if o.type in ("MESH", "CURVE") and o.data]
        PR.append([(o.data, o.matrix_world.copy()) for o in L])
        for o in L:
            o.hide_render = True
    out = []
    for i, (x, y, z, r, s, k) in enumerate(P):
        E = K.empty("hr", (x, y, z))
        E.rotation_euler.z, E.scale = r, (s,) * 3
        for d, m in PR[k % 3]:
            o = bpy.data.objects.new("hr", d)
            K.link(o, E)
            o.matrix_local = m
        out.append(E)
    return out


def s_cotton(S, T):
    """These walls are cotton! They weigh nothing! Burghi at the wall of cloud pulls out tufts, makes himself a beard and a pillow, throws one up: it hangs in the air."""
    A.air("milk", 1.05)
    I.floor("lemon", 21, flat=1.7)
    I.bank([(-2.6 + .72 * i, 2.1 + .25 * (i % 2), .5 + 1.05 * j + .2 * (i % 3), .85) for i in range(8) for j in range(4)], "lemon", 2)
    b = I.burghi()
    BD = K.empty("bd", (0, -.24, -.16), bpy.data.objects["b_head"])
    for i, (x, z, r) in enumerate(((0, -.03, .13), (-.13, .02, .11), (.13, .02, .11), (-.06, -.14, .10), (.07, -.13, .09), (0, -.23, .07))):
        I.puff((x, 0, z), r, "lemon", BD, i)
    TF = [I.puff((0, 0, 0), .10 + .02 * (i % 3), "lemon", None, i) for i in range(6)]
    I.key(1.3, (0, .8, 1.))

    def anim(t, lt, u):
        s = math.sin(lt * 5)
        k = ease(seg(u, .18, .34))
        BD.scale = (max(1e-4, k),) * 3
        bu(T, t, lt, b, 0, .95, .10 * s, z=.03, look=(.4 * s, .3 * seg(u, .5, .7)), wide=.5, brow=1., nod=-.05 - .12 * seg(u, .5, .7), tilt=.10 * s, arms=(1.4 + .3 * s, 1.6 + .9 * seg(u, .48, .58)), blink=lt - 1.4)
        for i, o in enumerate(TF):
            a = i * 1.05 + lt * .5
            r = .55 + .25 * (i % 2)
            q = ease(seg(u, .40 + .05 * i, .60 + .05 * i))
            o.location = (r * math.cos(a) * q + .1, .65 + .35 * r * math.sin(a), lerp(.9, 1.55 + .18 * math.sin(i * 2.3 + lt), q))
            o.scale = ((.10 + .02 * (i % 3)) * q + 1e-4,) * 3
        cam((lerp(-1.2, .55, ease(u)), lerp(-1.75, -1.5, u), lerp(1.35, 1.10, u)), (0, .9, lerp(1.05, 1.15, u)), 24, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_leash(S, T):
    """Come, let us weigh a cloud, a small white one. Ziad leads a small smiling cloud on a red string like a dog across the brass hall; the giant scale waits behind."""
    A.air("milk", 1.1)
    h = I.floor("lemon", 22, flat=4.)
    SC = I.Scale((1.2, 3.4, 0), 2.7, 1.5, .85)
    z = I.ziad((0, 0, 0), .55)
    P = pet((0, 0, 0), .85)
    ST = K.tube("st", [(0, 0, 0)] * 5, .010, I.RED())
    I.key(1.25, (0, .8, 1.3))

    def anim(t, lt, u):
        SC.set(.12 * math.sin(lt * 1.6))
        x = lerp(-1.0, -.30, u)
        z.location = (x, .75, .025 * abs(math.sin(lt * 4)))
        s = math.sin(lt * 2.4)
        zi(T, t, z, (.44, -.28, 1.22 + .03 * s, -1.3, .3), (-.36, -.10, 1.05 + .02 * s, -.6, .9), ease(seg(u, .0, .10)), yaw=-.55 + .5 * seg(u, .45, .6), pitch=.08, brows=.6, blink=lt - .8)
        bpy.context.view_layer.update()
        hd = z.matrix_basis @ Vector((-.36, -.13, 1.05 + .02 * s))
        p = Vector((x - .92 + .35 * seg(u, .5, 1) * 0 + 1.55 * ease(seg(u, .35, .75)), .10 - .1 * math.sin(PI * seg(u, .35, .75)), .82 + .07 * math.sin(lt * 4.2)))
        P.location = p
        P.rotation_euler = (0, .12 * math.sin(lt * 4.2 + 1), .30)
        P.scale = (.85 * (1 + .05 * math.sin(lt * 8.4)), .85, .85 * (1 - .05 * math.sin(lt * 8.4)))
        q = p + Vector((0, .02, .10))
        A.pts(ST, [hd, hd.lerp(q, .3) - Vector((0, 0, .10)), hd.lerp(q, .55) - Vector((0, 0, .14)), hd.lerp(q, .8) - Vector((0, 0, .06)), q])
        cam((lerp(-1.4, .3, ease(u)), lerp(-2.5, -2.2, u), lerp(1.0, 1.35, u)), (lerp(-.7, .05, u), .8, lerp(1.10, 1.20, u)), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_hat(S, T):
    """It will be lighter than my hat! Burghi lays his pill box hat on the left pan with two fingers; the right pan is empty; he bows to the cloud: after you."""
    A.air("milk", 1.1)
    I.floor("lemon", 23, flat=4.)
    SC = I.Scale((.10, 1.1, 0), 2.35, .95, .50)
    b = I.burghi(hat=False)
    HT = I.pillbox()
    P = pet((0, 0, 0), .62)
    I.key(1.3, (0, .7, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .22, .38))
        SC.set(-.35 * ease(seg(u, .38, .50)) + .10 * math.sin(lt * 7) * math.exp(-max(0, u - .38) * 8) * (u > .38))
        pan = SC.P[0][0].matrix_basis.translation + Vector((.10, 1.1, 0))
        s = math.sin(lt * 5)
        bow = math.sin(PI * seg(u, .62, .92))
        bu(T, t, lt, b, -1.12, .25, .70, z=.03, look=(.6, .2 - .4 * bow), wide=.5, brow=1., nod=.45 * bow, tilt=.08 * s, arms=(.9 + .1 * s, lerp(2.0, 1.4, k) + .3 * bow), blink=lt - 1.1)
        bpy.context.view_layer.update()
        hd = bpy.data.objects["b_hand.1"].matrix_world.translation
        HT.location = hd.lerp(pan + Vector((0, 0, .03)), k)
        HT.rotation_euler = (.2 * (1 - k), .3 * (1 - k), 0)
        P.location = (lerp(2.2, 1.42, ease(seg(u, .3, 1))), .55, 1.75 + .06 * math.sin(lt * 4))
        P.rotation_euler = (0, .10 * math.sin(lt * 4 + 1), -.5)
        cam((lerp(-1.3, .5, ease(u)), lerp(-2.7, -2.5, u), lerp(1.35, 1.15, u)), (-.02, .7, lerp(1.20, 1.30, u)), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_crash(S, T):
    """The small cloud comes floating like a feather, sits down on the pan: the beam slams, the pan goes through the floor, the hat is shot out of the picture; the cloud looks up out of the hole, embarrassed."""
    A.air("milk", 1.1)
    I.floor("lemon", 24, flat=4.)
    SC = I.Scale((0, 1.3, 0), 2.5, 1.25, .62)
    P = pet((0, 0, 0), .72)
    HT = I.pillbox()
    n = 420
    q = np.random.default_rng(3)
    d = q.normal(size=(n, 3))
    d[:, 2] = np.abs(d[:, 2]) * 1.3
    DU = W.Dots(n, (.88, .80, .54), .12, "du")
    v, r_ = q.uniform(.4, 1.7, n), q.uniform(.015, .06, n)
    HO = K.prim("cylinder", "ho", A.BLACK(), None, loc=(1.12, 1.3, .035), radius=.80, depth=.02, vertices=70)
    BK = I.bank([(1.12 + .92 * math.cos(i * PI / 7), 1.3 + .92 * math.sin(i * PI / 7), .02, .22) for i in range(14)], "lemon", 5)
    I.key(1.3, (0, 1, 1.2))

    def anim(t, lt, u):
        t1 = .42
        dn = seg(u, t1, t1 + .06)
        SC.set(lerp(-.30, 1.55, dn ** 2) + .16 * math.sin(lt * 26) * math.exp(-max(0, u - t1 - .06) * 14) * (dn >= 1))
        pr = SC.P[1][0].location + Vector((0, 1.3, 0))
        pl = SC.P[0][0].location + Vector((0, 1.3, 0))
        a = ease(seg(u, 0, t1))
        up = Vector((lerp(2.2, 1.18, a), lerp(.5, 1.3, a), lerp(2.9, pr.z + .32, a) if dn == 0 else 0)) + Vector((.10 * math.sin(lt * 4) * (1 - a), 0, .06 * math.sin(lt * 5) * (1 - a)))
        pk = ease(seg(u, .72, .86))
        P.location = up if dn == 0 else Vector((1.12, 1.25, lerp(max(-.55, pr.z + .3), .24, pk)))
        P.rotation_euler = (0, .10 * math.sin(lt * 4), -.35)
        for o in [HO] + BK:
            o.hide_render = dn < 1
        f = max(0, u - t1 - .05) * 6
        HT.location = pl + Vector((0, 0, .03)) + Vector((-.25 * f, -.2 * f, 5.5 * f - 1.0 * f * f)) if f > 0 else pl + Vector((0, 0, .03))
        HT.rotation_euler = (f * 5, f * 3, 0)
        g = seg(u, t1 + .04, 1)
        DU.set(np.array([1.12, 1.25, .05])[None] + d * (1.1 * (1 - math.exp(-g * 5)) * v)[:, None], r_ * (0 < g < 1) * (1 - g) + 1e-5)
        sh = .05 * math.sin(lt * 70) * math.exp(-max(0, u - t1 - .05) * 22) * (dn >= 1)
        cam((lerp(-.6, .85, ease(u)) + sh, lerp(-3.3, -2.5, ease(u)), lerp(1.8, 1.25, u) + sh), (lerp(.1, .55, ease(u)), 1.2, lerp(1.45, .78, ease(seg(u, .3, 1)))), 24, roll=lerp(-.04, .06, u) + sh)
        return {}
    return anim


def s_tons(S, T):
    """Five hundred tons of water drops! Ziad lifts the cloud's white coat like a stage curtain: behind it hang drops by the hundred thousand in straight shining rows into the depth."""
    A.air("cell", 1.15)
    z = I.ziad((-.72, .85, 0), .30)
    V.lathe("gf", [(0, -.03), (1.9, -.03), (1.95, 0), (1.9, .01), (0, .01)], I.CARP(), None, n=90).location = (0, .9, 0)
    CT = [[I.puff((0, 0, 0), .46, "lemon", None, i * 7 + j) for j in range(6)] for i in range(4)]
    n = 2600
    G = np.array([(x, y, k) for y in range(13) for k in range(10) for x in range(20)], float)
    DR = W.Dots(n, (.45, .86, .72), .2, "dr")
    DR.o.data.materials[0] = K.pbr("t_dr", (.36, .78, .64), .04, coat=1., emit=(.26, .80, .58), es=.22)
    I.key(1.25, (0, .8, 1.3))
    K.light("POINT", (.8, 3.4, 1.9), 120, (1, .78, .40), .4)

    def anim(t, lt, u):
        k = ease(seg(u, .10, .48))
        for i, col in enumerate(CT):
            for j, o in enumerate(col):
                x = -.05 + .62 * i
                o.location = (lerp(x, 1.95 + .16 * i, k) if i > 0 else lerp(x, 1.75, k), 1.75 + .12 * (j % 2), .25 + .46 * j + .05 * math.sin(lt * 3 + i + j))
        P = np.column_stack([-1.75 + .30 * G[:, 0] + .03 * np.sin(lt * 2 + G[:, 1]), 2.3 + .52 * G[:, 1], .22 + .30 * G[:, 2] + .04 * np.sin(lt * 2.6 + G[:, 0] * .8 + G[:, 1])])
        DR.set(P, .050 + .008 * np.sin(G[:, 0] * 3.3 + G[:, 2] * 5.1))
        s = math.sin(lt * 2.4)
        zi(T, t, z, (.44, -.18, lerp(1.0, 1.50, k) + .03 * s, -1.4, .15), (-.36, -.24, 1.14 - .03 * s, -1.2, .2), ease(seg(u, .02, .14)), yaw=.45 - .45 * seg(u, .55, .7), brows=.8, blink=lt - 1.5)
        cam((lerp(-1.2, .35, ease(u)), lerp(-2.0, -1.45, u), lerp(1.20, 1.45, u)), (.05, 1.4, lerp(1.25, 1.35, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_howmany(S, T):
    """How many elephants is that? Burghi rides on an elephant's back at a ticket desk of brass, a counting frame in his claws; the elephant looks at the beads and counts along with its trunk."""
    A.air("milk", 1.1)
    I.floor("lemon", 26, flat=4.)
    e = H_.Elephant((.25, 1.7, 0), .35, .82, (.36, .30, .21), towel=False)
    b = I.burghi()
    b.scale = (.72,) * 3
    FR = K.empty("ab", (0, 0, 0))
    for x in (-.34, .34):
        K.prim("cube", "ab", A.WOOD(), FR, loc=(x, 0, 0), scale=(.018, .018, .24), size=2, bevel=.006)
    BE = []
    for i in range(4):
        zz = -.16 + .11 * i
        K.prim("cylinder", "ab", I.GOLD(), FR, loc=(0, 0, zz), rot=(0, PI / 2, 0), radius=.007, depth=.68, vertices=12)
        for j in range(7):
            BE.append((K.prim("uv_sphere", "ab", (I.RED, I.SAFF, A.CREAM, I.RED)[i](), FR, scale=(.028, .042, .042), segments=22, ring_count=14), i, j))
    for zz in (-.25, .25):
        K.prim("cube", "ab", A.WOOD(), FR, loc=(0, 0, zz), scale=(.36, .018, .018), size=2, bevel=.006)
    I.key(1.3, (0, 1, 1.6))

    def anim(t, lt, u):
        s = math.sin(lt * 3)
        c = lt * 2.2
        e.pose(t, 0, (-.2, .6), .4, lt - 1.2, ((0, -.36, -.08), (-.10, -.80, -.25), (-.25 + .08 * math.sin(c * PI), -1.05, .25), (-.30 + .12 * math.sin(c * PI), -.80, .62 + .05 * s)), -.05, .05 * s, .4)
        b.location, b.rotation_euler = (.33, 1.30, 1.92), (0, 0, .30)
        C.act(t, T.amp(t, "B"), look=(-.2, -.6), wide=.7, brow=-.3, nod=.14, tilt=.08 * s, arms=(1.45, 1.45 + .12 * math.sin(c * PI)), blink=lt - .7)
        FR.location, FR.rotation_euler = (.16, .78, 2.18), (-.2, .04 * s, .25)
        for o, i, j in BE:
            m = seg(c - (i * 7 + j) * .34, 0, 1)
            o.location = (lerp(-.29 + .058 * j, .29 - .058 * (6 - j), ease(m)), 0, -.16 + .11 * i)
        cam((lerp(-1.6, .1, ease(u)), lerp(-2.4, -2.0, u), lerp(1.35, 2.0, u)), (.12, 1.1, lerp(1.62, 1.95, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_hundred(S, T):
    """About a hundred elephants! The camera pulls back from one trunk: ten rows of ten elephants on the white floor of the store, all in step, and all lift their trunk to say yes."""
    A.air("milk", 1.05)
    I.floor("lemon", 27, flat=30., z=0.)
    P = [(-9.9 + 2.2 * i, 2.0 + 3.0 * j, 0, .0, .72, i * 3 + j) for j in range(10) for i in range(10)]
    HR = herd(P)
    I.key(1.3, (0, 2, 1.4))

    def anim(t, lt, u):
        for i, (E, p) in enumerate(zip(HR, P)):
            ph = lt * 6 + (i % 10) * .12 + (i // 10) * .25
            E.location.z = .16 * abs(math.sin(ph))
            E.rotation_euler = (-.05 * abs(math.sin(ph)), .035 * math.sin(ph), p[3] + .05 * math.sin(ph * .5))
        k = ease(seg(u, .02, .9))
        cam((lerp(-.9, 2.5, k), lerp(-1.0, -13.5, k), lerp(1.0, 9.0, k)), (lerp(-1.0, 0, k), lerp(2.0, 12.0, k), lerp(1.0, -.5, k)), lerp(26, 24, k), roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_above(S, T):
    """All these elephants above my head?! And why does it not fall? From below: Burghi holds a tiny umbrella; above him on a thin shelf of cloud stand elephants, bottoms and feet, the shelf bends."""
    A.air("milk", 1.1)
    I.floor("lemon", 28, flat=2.0)
    b = I.burghi()
    SH = K.empty("shf", (0, 1.6, 3.0))
    for i in range(40):
        a, d = i * 2.4, math.sqrt((i + .5) / 40)
        I.puff((2.9 * d * math.cos(a), 1.6 * d * math.sin(a), -.05), (.55, .5, .17), "lemon", SH, i)
    HR = herd([(-1.9, 1.3, 3.1, .5, .70, 0), (-.7, 1.7, 3.1, -.2, .72, 1), (.55, 1.4, 3.1, .3, .70, 2), (1.8, 1.7, 3.1, -.5, .72, 0), (-1.3, 2.7, 3.1, .1, .7, 1), (1.2, 2.7, 3.1, .1, .7, 2)])
    UM = I.Chute(None, .34, .10, 8, (0, 0, 0), 5)
    K.tube("us", [(0, 0, -.30), (0, 0, .0), (0, 0, .34)], .012, A.WOOD(), UM.E)
    DU = I.snowdots(200, ((-1.5, 1.5), (.2, 2.2), (.1, 2.9)), 3, (.006, .016), (.88, .80, .54), .12, "du2")
    I.key(1.3, (0, .7, 1.1))

    def anim(t, lt, u):
        j = abs(math.sin(lt * 5.2))
        SH.location.z = 3.0 - .06 * j
        for i, E in enumerate(HR):
            E.location.z = 3.08 - .06 * j + .10 * abs(math.sin(lt * 5.2 + i * .2 + PI / 2))
        DU(lt, -.9, .2)
        s = math.sin(lt * 7)
        k = ease(seg(u, .45, .58))
        bu(T, t, lt, b, .0 + .02 * s, .72, .05 * s, z=.03 - .03 * j, look=(.3 * math.sin(lt * 2), 1.), wide=1.1, brow=-1, nod=-.28, tilt=.05 * s, arms=(1.0 + .8 * k + .1 * s, 2.35), blink=lt - 1.9)
        bpy.context.view_layer.update()
        hd = bpy.data.objects["b_hand.1"].matrix_world.translation
        UM.E.location, UM.E.rotation_euler = hd + Vector((-.02, -.02, .22)), (0, -.15, 0)
        UM.set(1, lt, .3)
        cam((lerp(1.0, -.7, ease(u)), lerp(-2.4, -2.1, u), lerp(.50, .34, u)), (0, .8, lerp(1.35, 1.72, u)), 21, roll=lerp(.06, -.07, u))
        return {}
    return anim


def s_drops(S, T):
    """Because they are very small drops in a very wide place. One elephant on a table; Ziad blows: the elephant falls apart into mist that spreads all over the giant hall and stays hanging in amber light, floating."""
    A.air("cell", 1.15)
    I.floor("storm", 29, flat=3.2)
    I.bank([(-4.5, 6, 1.2, 2.), (4.6, 6.4, 1.4, 2.2), (.5, 8.5, 2.4, 2.6), (-6.5, 4.2, .6, 1.6), (6.6, 4., .6, 1.6)], "storm", 5)
    z = I.ziad((-.85, .95, 0), .35)
    V.lathe("tb", [(0, .60), (.46, .60), (.47, .56), (.10, .52), (.07, .1), (.30, 0)], A.WOOD(), None, n=70).location = (.45, .95, 0)
    e = H_.Elephant((.45, .98, .60), .5, .30, towel=False)
    e.pose(1., 0, (.4, .3))
    bpy.context.view_layer.update()
    PT = []
    dg = bpy.context.evaluated_depsgraph_get()
    for o in e.E.children_recursive:
        if o.type == "MESH":
            PT += [tuple(o.matrix_world @ v.co) for v in list(o.data.vertices)[::max(1, len(o.data.vertices) // 260)]]
    q = np.random.default_rng(3)
    PT = np.array(PT)
    n = 2600
    P0 = PT[q.integers(0, len(PT), n)]
    P1 = np.column_stack([q.uniform(-4.2, 4.2, n), q.uniform(.6, 7.5, n), q.uniform(.25, 3.9, n)])
    r = q.uniform(.6, 1.2, n)
    dl = q.random(n)
    MI = W.Dots(n, (.66, .92, .74), .35, "mi")
    I.key(1.2, (0, .9, 1.3))
    K.light("POINT", (.4, 3.2, 2.4), 110, (1, .70, .32), .5)

    def anim(t, lt, u):
        t1 = .24
        e.E.scale = (.30 if u < t1 + .02 else 1e-4,) * 3
        g = np.clip((u - t1 - .10 * dl) / .55, 0, 1)
        g = 1 - (1 - g) ** 3
        P = P0 * (1 - g[:, None]) + P1 * g[:, None]
        P += .05 * g[:, None] * np.column_stack([np.sin(lt * 1.2 + dl * 40), np.cos(lt * 1.1 + dl * 30), np.sin(lt * .9 + dl * 50)])
        MI.set(P, (.017 * r if u >= t1 else 0 * r) + 1e-5)
        s = math.sin(lt * 2.4)
        bl = seg(u, .14, .20) * (1 - seg(u, .32, .38))
        k = ease(seg(u, .36, .56))
        zi(T, t, z, (lerp(.30, .46, k), -.26, lerp(1.35, 1.40, k) + .03 * s, -1.4, .15), (-.40, -.24, lerp(1.05, 1.36, k) - .03 * s, -1.4, .15), ease(seg(u, .02, .12)), yaw=.45 - .45 * k, pitch=.12 - .22 * k, brows=.7, blink=lt - 1.9, lean=.10 * bl)
        cam((lerp(.6, -.15, ease(u)), lerp(-1.7, -3.2, ease(u)), lerp(1.25, 1.50, u)), (-.10, 1.2, lerp(1.12, 1.45, u)), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_mill(S, T):
    """So it is ground elephants! Burghi at a brass coffee mill as tall as himself: out of the top looks a tiny elephant, he turns the crank, out of the drawer comes a small white cloud; he sniffs."""
    A.air("milk", 1.1)
    I.floor("lemon", 30, flat=2.6)
    b = I.burghi()
    MI = K.empty("mi", (.46, .55, 0))
    K.prim("cube", "mi", A.WOOD(), MI, loc=(0, 0, .30), scale=(.30, .26, .28), size=2, bevel=.03)
    K.prim("cube", "mi", I.GOLD(), MI, loc=(0, -.265, .22), scale=(.19, .012, .12), size=2, bevel=.01)
    V.lathe("mi", [(.10, .58), (.13, .66), (.30, .86), (.33, .92), (.31, .93), (.26, .86), (.05, .70)], I.GOLD(), MI, n=70)
    CK = K.empty("ck", (0, 0, .98), MI)
    K.tube("ck", [(0, 0, -.12), (0, 0, .02), (-.10, 0, .05), (-.34, 0, .05)], .018, A.STEEL(), CK)
    K.prim("uv_sphere", "ck", I.RED(), CK, loc=(-.36, 0, .11), scale=(.036, .036, .055), segments=24, ring_count=14)
    e = H_.Elephant((.50, .60, .76), .35, .16, (.42, .32, .20), towel=False)
    PF = [I.puff((0, 0, 0), .08, "lemon", None, i) for i in range(16)]
    I.key(1.3, (0, .5, 1.))

    def anim(t, lt, u):
        a = -lt * 5
        CK.rotation_euler.z = a
        e.E.location.z = .76 - .03 * abs(math.sin(lt * 5)) - .06 * u
        e.E.rotation_euler.z = .35 - .25 * lt
        e.pose(t, 0, (0, .4), .8, 9, None, 0, 0, .9)
        s = math.sin(lt * 5)
        bu(T, t, lt, b, -.34, .72, .55, z=.03, look=(.7, -.3), wide=.8, brow=1., nod=.06 + .05 * s, tilt=.06 * s, arms=(1.0, 1.55 + .22 * math.sin(a)), blink=lt - 1.0)
        for i, o in enumerate(PF):
            g = (lt * .42 + i / 16) % 1
            o.location = (.46 + .10 * math.sin(i * 2.4) * (1 + 2 * g), .24 - .55 * g, .20 + .18 * g + .10 * math.sin(i * 1.7) * g)
            o.scale = ((.035 + .13 * g) * min(1, (1 - g) * 4) * seg(u, .12, .3) + 1e-4,) * 3
        cam((lerp(-1.0, .55, ease(u)), lerp(-1.9, -1.65, u), lerp(1.35, 1.05, u)), (.10, .5, lerp(.84, .88, u)), 24, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_store(S, T):
    """And this store is much heavier! Ziad tiny on the flat roof edge, behind him the whole tower of the thunder cloud against the evening; at its foot the little white cloud looks up; elephants like ants on every ledge."""
    A.air("edge", 1.25)
    I.clouds(-9.5, 1., 6, 50, (180, 140))
    TW = I.tower((3.6, 24, -9.0), 1.0, "storm", seed=7)
    P = []
    q = random.Random(4)
    for i in range(90):
        a = PI + PI * q.random()
        zz = q.uniform(-5, 6.0)
        r = 5.3 - .10 * (zz + 9)
        P.append((3.6 + r * math.cos(a), 24 + .75 * r * math.sin(a), zz, q.uniform(-.6, .6), .42, i))
    HR = herd(P)
    z = I.ziad((-.42, 1.0, 0), .30)
    I.puff((-.42, 1.05, -.60), (.95, .85, .62), "lemon", None, 1)
    PT = pet((.62, 1.0, .75), .55)
    I.key(1.35, (0, 1, 1.3))

    def anim(t, lt, u):
        for i, E in enumerate(HR):
            E.location.z = P[i][2] + .05 * abs(math.sin(lt * 5 + i))
        s = math.sin(lt * 2.4)
        PT.location = (.66, 1.0, .80 + .05 * s)
        PT.rotation_euler = (-.25, .08 * s, .75)
        k = ease(seg(u, .10, .35))
        zi(T, t, z, (.46, -.10, lerp(1.1, 1.66, k) + .03 * s, -1.4, .15), (-.34, -.24, 1.12, -1.1, .3), ease(seg(u, .02, .14)), yaw=.50 - .40 * seg(u, .55, .7), pitch=-.16 * k, brows=.8, blink=lt - .9)
        cam((lerp(-1.0, .45, ease(u)), lerp(-2.0, -2.6, u), lerp(1.35, 1.10, u)), (.12, 1.4, lerp(1.35, 1.62, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_no(S, T):
    """I do not want to know the number! Burghi's claws over his ears, head pulled into his collar, sings; one elephant from behind stops his ears for him with its trunk."""
    A.air("milk", 1.1)
    I.floor("lemon", 32, flat=3.)
    b = I.burghi()
    e = H_.Elephant((.15, 2.15, 0), .0, .85, (.36, .30, .21), towel=False)
    I.key(1.35, (0, .8, 1.))

    def anim(t, lt, u):
        s = math.sin(lt * 6)
        k = ease(seg(u, .42, .60))
        bu(T, t, lt, b, 0, .80, .06 * s, z=.03, look=(.3 * (u > .6), .8 * (u > .6)), wide=.2 + .9 * (u > .6), brow=-1, nod=.12, tilt=.12 * s * (1 - k), arms=(2.75, 2.75), blink=9 if u > .6 else .085)
        bpy.data.objects["b_head"].location.z -= .06
        e.pose(t, 0, (0, -.9), .5, lt - 1.7, ((0, -.36, -.08), (0, -.95, .05), (lerp(.1, .55, k), -1.35, lerp(-.7, -.15, k)), (lerp(0, .32, k), lerp(-1.1, -1.28, k), lerp(-1.1, -.52, k))), .12, .06 * math.sin(lt * 2), .5)
        cam((lerp(.9, -.35, ease(u)), lerp(-2.0, -1.55, u), lerp(1.05, 1.25, u)), (.02, .9, lerp(1.15, 1.22, u)), 23, roll=lerp(.07, -.06, u))
        return {}
    return anim
