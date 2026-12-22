"""FILM 4, scene 5: the defence. Burghi has waited all his life to say one word.

Lines: 0 B I object! | 1 Z to what | 2 B I don't know. I was dreaming of saying it | 3 Z do you have a question | 4 B yes! when did my client get angry | 5 Z most of his gas came out before the crime. long before | 6 B and did they die of that heat |
7 Z no. some moved towards the poles, then came back | 8 B so they were on holiday, not in a funeral | (laughter) 9 Z that is... correct | 10 B did I win | 11 Z not yet. if he is innocent, who killed them
"""
import math
import random

try:
    import bpy
    import numpy as np
    import cast as C
    import court as Q
    import kit as K
    import space3 as S3
    from f402_crowd import bench_set, place
    from f403_accused import Smoke, stand
    from f404_charge import globe
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_object",)
SOURCES = [(5, 7, "Yale (2020)")]
SKY = dict(top=(.01, .10, .20), mid=(.06, .36, .34), low=(1., .66, .20), sun=(.55, 1., .09))


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_object)), dict(t0=w(1) - .3, f=live(s_what)), dict(t0=w(2) - .3, f=live(s_mirror)), dict(t0=w(3) - .3, f=live(s_question)), dict(t0=w(4) - .3, f=live(s_when)),
            dict(t0=w(5) - .3, f=live(s_stones)), dict(t0=w(6) - .3, f=live(s_fan)), dict(t0=w(7) - .3, f=live(s_poles)), dict(t0=w(8) - .3, f=live(s_holiday)), dict(t0=T.we(8) + .15, f=live(s_laugh)),
            dict(t0=T.we(8) + 1.25, f=live(s_clap)), dict(t0=w(9) - .3, f=live(s_right)), dict(t0=w(10) - .3, f=live(s_win)), dict(t0=w(11) - .3, f=live(s_shadow))]


def court(seed=51, n=30):
    h, P = Q.jungle(seed, n=n, r0=6., **SKY)
    V = Q.Volcano(1.)
    Q.lamps(.95, (0, 0, 1.2))
    return h, P, V


def s_object(S, T):
    """The finger of justice. The jungle leans back."""
    h, P, V = court()
    V.R.location = (1.7, 2.3, 0)
    b = Q.burghi(True)
    st = K.pbr("stm", (.30, .20, .22), .8, bump=.8, bscale=6, col2=(.48, .34, .30), cscale=2)
    K.prim("ico_sphere", "rk", st, None, loc=(0, .1, .10), scale=(.9, .7, .48), subdivisions=5)
    sp = K.pbr("spd", (1, .75, .1), .5, emit=(1, .55, .05), es=2.2)
    r = random.Random(3)
    LN = []
    for i in range(46):                                                               # speed lines round the picture, one beat long
        a = 2 * PI * i / 46 + r.uniform(-.05, .05)
        o = K.prim("cone", "sl", sp, None, radius1=r.uniform(.012, .035), radius2=.0005, depth=1.7, vertices=8)
        LN.append((o, a, r.uniform(0, .3)))
    e = T.w(0)
    fl = K.light("AREA", (-2, -3, 3), 0, (1, .95, .8), 1.5, (0, 0, 1.2))

    def anim(t, lt, u):
        Q.sway(P, t, 1 + 3 * seg(lt, e, e + .1))
        k = ease(seg(lt, e - .22, e - .02))
        a = max(0, lt - e)
        d = math.exp(-6 * a) * math.sin(a * 34) * (lt > e)
        place(b, 0, .05, .52 + .55 * math.sin(PI * seg(lt, e - .25, e)) * .5, lerp(-.8, .10, k))
        C.act(t, 1.2 * T.amp(t, "B"), look=(0, .1), wide=.5 * k, brow=lerp(-.3, 1, k), yaw=.05, tilt=.05 * d, nod=-.10 * k, arms=(.3, lerp(.2, 1.75, k) + .10 * d), blink=9)
        V.pose(t, cry=.3 * (1 - k), look=(-.7, .1), wide=.8 * k, sq=-.05 * k, smile=-.4, blink=lt - .3)
        fl.data.energy = 500 * math.exp(-5 * a) * (lt > e)
        z = lerp(1.35, 1.45, k)
        c = Vector((lerp(-1.4, .30, k), lerp(-3.6, -1.95, k), lerp(1.7, 1.05, k)))
        g = Vector((.08, 0, z + .12))
        f = (g - c).normalized()
        rt = f.cross(Vector((0, 0, 1))).normalized()
        up = rt.cross(f)
        for o, q, j in LN:
            s = seg(lt, e - .04, e + .06) * (1 - seg(lt, e + .45 + j, e + .65 + j))
            rad = 1.02 + .10 * math.sin(q * 9 + math.floor(lt * 24) * 1.3)
            p = c + f * 1.35 + (rt * math.cos(q) + up * math.sin(q) * .62) * rad * .98
            v = (rt * math.cos(q) + up * math.sin(q) * .62).normalized()
            o.location = p
            o.rotation_euler = (-v).to_track_quat("Z", "Y").to_euler()
            o.scale = (s + 1e-4, s + 1e-4, .5 * s + 1e-4)
        cam(c, g, 28, roll=lerp(.02, .13, k) + .02 * d)
        return {}
    return anim


def s_what(S, T):
    """To what? All of the Cretaceous would like to know."""
    h, P = Q.jungle(52, n=38, r0=7., **SKY)
    A = [Q.trike((-2.2, 1.9, 0), .35, .9), Q.trike((2.5, 2.1, 0), -.4, .9), Q.longneck((-.7, 4.6, -.4), 0, .75), Q.longneck((1.1, 5.2, -.4), 0, .82)]
    B = [Q.baby((x, y, 0), a, 1.1) for x, y, a in ((-1.1, .9, .2), (1.2, .9, -.3), (1.9, .5, -.3))]
    z = Q.ziad((.10, .2, 0), .05)
    Q.lamps(1.1, (0, .5, 1.2))

    def anim(t, lt, u):
        Q.sway(P, t)
        hands(z, HANG, ((.44, -.30, 1.16, .3, .2), (-.44, -.30, 1.16, .3, .2)), ease(seg(lt, .15, .45)))
        K.face(z, brows=.9, lids=.1, jaw=T.amp(t, "Z"), yaw=-.05, pitch=0, blink=lt - .7)
        z.pose.bones["FK-Head"].rotation_euler.z = .12
        q = ease(seg(lt, .5, .75))
        for i, (R, e) in enumerate(A + B):
            R.rotation_euler.y = (.10 if i % 2 else -.10) * q
            for x, p in e:
                x.scale.z = .1 if .9 < lt - .05 * i < 1.02 else 1
        cam((lerp(.8, .0, ease(u)), lerp(-3.4, -4.0, u), lerp(1.3, 1.6, u)), (0, .5, 1.45), 27, roll=lerp(.07, -.03, u))
        return {}
    return anim


def s_mirror(S, T):
    """At home, at night, in front of the mirror, with a wig of toilet paper."""
    K.world((.03, .04, .12), .7)
    wl = K.pbr("wlm", (.42, .10, .22), .8, bump=.2, bscale=10)
    K.prim("cube", "w0", wl, None, loc=(0, 1.3, 1.4), scale=(4, .05, 2.4), size=2)
    for i in range(15):
        K.prim("cube", "w1", K.pbr("wls", (.55, .16, .28), .8), None, loc=(-2.8 + .40 * i, 1.245, 1.4), scale=(.07, .01, 2.4), size=2)
    K.prim("cube", "fl", K.pbr("flw", (.25, .11, .05), .3, coat=.6, bump=.3, bscale=8), None, loc=(0, 0, -.05), scale=(4, 4, .05), size=2)
    M = K.empty("mir", (-.60, 1.16, 1.12))
    K.prim("cube", "m0", K.pbr("mrr", (.92, .95, .98), .01, 1.), M, scale=(.60, .01, .95), size=2)
    gd = K.pbr("mrg", (1, .60, .16), .25, 1.)
    for x, z_, a, b_ in ((0, .97, .66, .05), (0, -.97, .66, .05), (-.62, 0, .05, 1.0), (.62, 0, .05, 1.0)):
        K.prim("cube", "m1", gd, M, loc=(x, -.02, z_), scale=(a, .05, b_), bevel=.03, size=2)
    b = C.robot()
    H = bpy.data.objects["b_head"]
    tp = K.pbr("tpp", (.96, .95, .92), .9, bump=.2, bscale=40)
    for i, (x, y) in enumerate(((-.16, -.02), (0, -.05), (.16, -.02), (-.10, .12), (.10, .12))):
        K.prim("cylinder", "tp", tp, H, loc=(x, y, .50 - .8 * x * x), rot=(PI / 2, 0, 0), radius=.075, depth=.14, vertices=36, bevel=.01)
        K.prim("cylinder", "tq", K.pbr("tpq", (.55, .36, .20), .9), H, loc=(x, y, .50 - .8 * x * x), rot=(PI / 2, 0, 0), radius=.028, depth=.145, vertices=24)
    n = 30
    v = []
    for i in range(n + 1):                                                            # the end of the roll hangs down
        q = i / n
        for s in (-1, 1):
            v.append((.24 + .05 * math.sin(q * 5), .10 + s * .065, .42 - .95 * q))
    K.mesh("tail", v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)], tp, H)
    lp = K.light("POINT", (.45, .65, 1.75), 48, (1, .72, .42), .10)
    K.prim("uv_sphere", "lb", K.pbr("lbm", (1, .8, .5), .3, emit=(1, .62, .25), es=4.), None, loc=(.55, 1.0, 1.85), scale=(.12,) * 3, segments=32, ring_count=20)
    K.light("AREA", (1.8, -2.4, 2.4), 60, (.45, .55, 1), 1.4, (0, 0, 1))
    wd = T.w(2, 1) - T.w(2) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, wd, wd + .3))
        place(b, -.35, -.10, 0, lerp(2.4, 2.75, k))
        C.act(t, T.amp(t, "B"), look=(-.2, .2), wide=.25, brow=1, yaw=-.15, tilt=.10 * math.sin(lt * 2.5), arms=(lerp(.3, 1.7, k), .9), nod=-.08 * k, blink=lt - .6)
        cam((lerp(-1.9, -1.3, ease(u)), lerp(-2.0, -2.3, u), lerp(1.5, 1.3, u)), (lerp(-.40, -.35, u), .3, 1.15), 29, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_question(S, T):
    """The patience of a prosecutor has a size. It is this small."""
    h, P, V = court(53, 26)
    V.R.location = (-1.7, 1.9, 0)
    z = Q.ziad((.1, 0, 0), -.10)

    def anim(t, lt, u):
        Q.sway(P, t)
        V.pose(t, cry=0, look=(.8, 0), smile=.1, brow=-.3, blink=lt - .8)
        hands(z, HANG, ((.16, -.36, 1.22, .1, 1.1), (-.16, -.40, 1.16, .1, 1.1)), ease(seg(lt, .0, .3)))
        K.face(z, brows=-.1, lids=-.35, jaw=T.amp(t, "Z"), yaw=-.12, pitch=.04, blink=lt - .5)
        cam((lerp(-.6, .2, ease(u)), lerp(-1.7, -1.5, u), lerp(1.45, 1.58, u)), (.08, 0, 1.55), 31, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_when(S, T):
    """A detective's walk with one wheel. In the glass: one enormous eye."""
    h, P, V = court(54, 30)
    V.R.location, V.R.rotation_euler.z = (.95, 1.25, 0), -.2
    b = Q.burghi(True)
    L = K.empty("mg")
    br = K.pbr("mgb", (.95, .58, .16), .2, 1.)
    K.prim("torus", "l0", br, L, rot=(PI / 2, 0, 0), major_radius=.19, minor_radius=.020, major_segments=80)
    K.prim("cylinder", "l1", K.pbr("mgh", (.35, .03, .04), .35, coat=.8), L, loc=(0, 0, -.36), radius=.027, depth=.32, vertices=32, bevel=.01)
    wh, bk = K.pbr("mgw", (1, 1, 1), .06, coat=1.), K.pbr("mgk", (.01, .01, .02), .04, coat=1.)
    K.prim("uv_sphere", "l2", wh, L, scale=(.178, .02, .178), segments=60, ring_count=40)
    pu = K.prim("uv_sphere", "l3", bk, L, scale=(.080, .012, .092), segments=40, ring_count=24)
    gl = K.prim("uv_sphere", "l4", wh, L, scale=(.022, .006, .022), segments=20, ring_count=14)

    def anim(t, lt, u):
        Q.sway(P, t)
        x = lerp(-1.5, -.30, ease(seg(u, 0, .7)))
        place(b, x, -.35, 0, lerp(1.0, .35, ease(seg(u, .45, .8))))
        bpy.data.objects["wheel"].rotation_euler.x = -x * 6
        C.act(t, T.amp(t, "B"), look=(.6, .2), wide=.1, brow=.9, yaw=.05, tilt=.06 * math.sin(lt * 4), arms=(.2, 1.9), blink=lt - .4)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_head"].matrix_world @ Vector((.13, -.44, .24))
        L.location = p
        L.rotation_euler = (0, .15, bpy.data.objects["b_head"].matrix_world.to_euler().z)
        q = .05 * math.sin(lt * 2.4)
        pu.location, gl.location = (q, -.018, .02), (q + .03, -.030, .055)
        V.pose(t, cry=0, look=(-.8, -.1), smile=lerp(-.2, .3, u), brow=-.4, blink=lt - .9)
        cam((lerp(-1.4, -.2, ease(u)), lerp(-3.1, -2.7, u), lerp(1.25, 1.35, u)), (lerp(-.7, .10, ease(u)), 0, 1.16), 29, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_stones(S, T):
    """A row of stone days that runs to the horizon. The first ones smoke. The red one comes much, much later."""
    Q.dusk(**SKY)
    K.terrain("gr", K.pbr("grm", (.62, .42, .18), .9, bump=.6, bscale=8, col2=(.44, .26, .12), cscale=1.2), (80, 80), 140, lambda x, y: .10 * K.fbm(x * .4, y * .4, 3, 4))
    st = K.pbr("stn", (.46, .40, .42), .85, bump=.7, bscale=8, col2=(.62, .56, .54), cscale=2)
    rd = K.pbr("stx", (.85, .02, .03), .35, coat=.6, emit=(1, .02, .02), es=.6)
    N = 34
    f = lambda i: Vector((-1.2 + .95 * i, 2.0 + 1.6 * math.sin(i * .16), 0))
    r = random.Random(4)
    O = []
    sm = K.pbr("smy", (.80, .55, .12), .95, bump=.5, bscale=4, col2=(.60, .35, .10), cscale=2)
    for i in range(N):
        E = K.empty("dy", f(i))
        E.rotation_euler = (0, r.uniform(-.04, .04), -.35 + r.uniform(-.06, .06))
        o = K.prim("cube", "d0", st if i != N - 3 else K.pbr("std", (.16, .05, .07), .8, bump=.7, bscale=8), E, loc=(0, 0, .62), scale=(.34, .09, .62 + (.35 if i == N - 3 else 0)), bevel=.10, size=2)
        for q in (-1, 1):
            K.prim("uv_sphere", "d1", K.pbr("stk", (.2, .14, .16), .8), E, loc=(q * .15, -.02, 1.27 + (.35 if i == N - 3 else 0)), scale=(.05, .05, .07), segments=20, ring_count=14)
        # how much gas came out that day: small balls piled on the stone
        a = max(0, 1 - abs(i - 5) / 6.5)
        for k in range(int(9 * a)):
            g = K.prim("ico_sphere", "d2", sm, E, subdivisions=3, radius=1.)
            O.append((g, r.uniform(0, 1), r.uniform(-.3, .3), r.uniform(.7, 1.3)))
        if i == N - 3:
            for s in (-1, 1):
                K.prim("cube", "x", rd, E, loc=(0, -.12, .75), rot=(0, s * PI / 4, 0), scale=(.36, .03, .065), bevel=.02, size=2)
    K.light("SUN", (0, 0, 0), 2.4, (1, .78, .50), .06, (.45, .5, -.55))
    K.light("AREA", (4, -6, 7), 1500, (1, .85, .7), 5, (8, 2, 0))
    XL = f(N - 3)
    k1 = T.w(5, len(T.lines[5]["words"]) - 2) - T.w(5) + .2

    def anim(t, lt, u):
        for g, a, x, s in O:
            p = (lt * .45 + a) % 1
            g.location = (x * (.5 + p), -.05, 1.25 + 1.25 * p)
            g.scale = (.13 * s * (.4 + p) * min(1, 5 * (1 - p)),) * 3
        k = ease(seg(lt, k1 - 1.0, k1 + .9))
        x = lerp(lerp(-1.0, 4.2, seg(lt, 0, k1 - .6)), XL.x - .9, k)
        cam((x + lerp(-.5, -.8, k), lerp(-2.7, XL.y - 3.4, k), lerp(1.4, 1.25, k)), (x + lerp(1.6, .8, k), lerp(2.4, XL.y, k), lerp(1.05, .95, k)), 27, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_fan(S, T):
    """The witnesses for the heat: one fan, one very hot triceratops."""
    h, P = Q.jungle(55, n=30, r0=6., **SKY)
    R, e = Q.trike((.75, .8, 0), -.35, .95)
    b = Q.burghi(True)
    gm = K.pbr("fnl", (.06, .42, .10), .4, coat=.4, col2=(.2, .6, .1), cscale=3)
    F = K.empty("fan")
    for i in range(7):
        a = (i - 3) * .30
        v, f = Q.leaf("f", L=.52, W=.085, n=8, bend=.05, fold=.12)
        o = K.mesh("fl", v, f, gm, F)
        o.rotation_euler = (-PI / 2, 0, 0)
        o.rotation_euler = (Matrix.Rotation(a, 3, "Y") @ Matrix.Rotation(-PI / 2, 3, "X")).to_euler()
    K.tube("fh", [(0, 0, 0), (0, 0, -.30)], .020, K.pbr("fnh", (.4, .2, .08), .6), F)
    sw = K.pbr("swt", (.45, .85, 1), .05, coat=1., emit=(.1, .4, .6), es=.3)
    r = random.Random(3)
    SW = [(K.prim("uv_sphere", "sw", sw, None, segments=18, ring_count=12), r.uniform(0, 1), r.uniform(-.34, .34)) for _ in range(9)]
    Q.lamps(1.1, (0, .2, 1.2))

    def anim(t, lt, u):
        Q.sway(P, t)
        w = math.sin(lt * 9)
        place(b, -.72, -.25, 0, .8)
        C.act(t, T.amp(t, "B"), look=(.6, .4), wide=.2, brow=.4, yaw=-.25, arms=(.3, 2.0 + .35 * w), blink=lt - .5)
        F.location, F.rotation_euler = (-.28, -.62, 1.38 + .05 * w), (.25 * w, .7 * w, .2)
        R.rotation_euler = (.03 * math.sin(lt * 2), .03 * math.sin(lt * 1.5), -.35)
        for x, p in e:
            x.scale.z = .45 + .1 * math.sin(lt * 1.5)
            p.location.x = -.02
        for o, a, x in SW:
            p = (lt * .7 + a) % 1
            o.location = (.55 + x, -.18 - .22 * p, 1.55 - .75 * p)
            s = min(1, 6 * p) * (1 - seg(p, .85, 1))
            o.scale = (.025 * s + 1e-4, .02 * s + 1e-4, .042 * s + 1e-4)
        cam((lerp(.9, -.2, ease(u)), lerp(-3.1, -3.4, u), lerp(1.55, 1.3, u)), (.12, .1, 1.18), 28, roll=lerp(.07, -.05, u))
        return {}
    return anim


def suitcase(par, loc, col, s=1.):
    E = K.empty("sc", loc, par)
    E.scale = (s,) * 3
    K.prim("cube", "s0", K.pbr("sc%d" % (int(col[0] * 99)), col, .4, coat=.5), E, loc=(0, 0, .13), scale=(.17, .07, .12), bevel=.03, size=2)
    K.tube("s1", [(-.05, 0, .25), (-.04, 0, .30), (.04, 0, .30), (.05, 0, .25)], .012, K.pbr("sch", (.12, .05, .03), .5), E)
    for x in (-.09, .09):
        K.prim("cube", "s2", K.pbr("scb", (.95, .70, .30), .3, .8), E, loc=(x, 0, .13), scale=(.012, .074, .123), bevel=.004, size=2)
    return E


def s_poles(S, T):
    """Up the round world they go with their suitcases, to the top, where it is cool. Then down again."""
    Q.dusk(top=(.01, .02, .10), mid=(.02, .16, .30), low=(.10, .45, .45), sun=None)
    G = globe(None, 1.5)
    ic = K.prim("uv_sphere", "ic", K.pbr("icm", (.88, .95, 1), .3, coat=.6, bump=.3, bscale=6), G, scale=(1.565,) * 3, segments=80, ring_count=50)
    K.keep(ic, lambda c: abs(c.z) > .93)
    r = random.Random(2)
    tr, tm = K.pbr("trt", (.02, .32, .12), .6), K.pbr("trb", (.25, .10, .04), .8)
    for i in range(46):                                                               # forests near the poles: it was warm there then
        a, z = r.uniform(0, 2 * PI), r.choice((-1, 1)) * r.uniform(.62, .90)
        q = math.sqrt(1 - z * z)
        d = Vector((q * math.cos(a), q * math.sin(a), z))
        E = K.empty("tr", d * 1.53, G)
        E.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        K.prim("cone", "t0", tr, E, loc=(0, 0, .13), radius1=.055, radius2=.004, depth=.17, vertices=14)
        K.prim("cylinder", "t1", tm, E, loc=(0, 0, .03), radius=.012, depth=.07, vertices=8)
    W = []
    kinds = (("b", 1.0), ("t", .20), ("b", .9), ("s", .20), ("b", 1.1), ("t", .18))
    for i, (k, s) in enumerate(kinds):
        A = K.empty("wk", (0, 0, 0))
        if k == "b":
            R, e = Q.baby((0, 0, 0), 0, .42 * s)
        elif k == "t":
            R, e = Q.trike((0, 0, 0), 0, s)
        else:
            R, e = Q.trike((0, 0, 0), 0, s)
        R.parent = A
        c = suitcase(A, (.17, -.02, .0), ((.85, .10, .06), (.05, .35, .65), (.95, .55, .05), (.30, .10, .50), (.02, .50, .35), (.8, .2, .4))[i], .55)
        W.append((A, c, i))
    K.light("AREA", (-4, -5, 4), 700, (1, .86, .70), 2.5, (0, 0, .3))
    K.light("AREA", (5, -1, 1), 380, (1, .45, .25), 2.5, (0, 0, 0))
    K.light("AREA", (0, 5, 4), 480, (.3, .7, 1), 2.5, (0, 0, 0))
    bk = T.w(7, len(T.lines[7]["words"]) - 2) - T.w(7) + .3

    def anim(t, lt, u):
        G.rotation_euler.z = lt * .12
        go = ease(seg(lt, .1, bk - .1))
        ba = ease(seg(lt, bk + .15, bk + 1.4))
        turn = ease(seg(lt, bk - .1, bk + .15))
        for A, c, i in W:
            up = 1 if i % 3 != 2 else -1
            la = up * (lerp(.12, 1.02, go) - .80 * ba) + .16 * ((i // 2) - 1) * (1 if up > 0 else 0)
            lo = -PI / 2 + (-.52, .10, .42, .50, -.20, -.62)[i]
            d = Vector((math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)))
            n = Vector((-math.sin(la) * math.cos(lo), -math.sin(la) * math.sin(lo), math.cos(la))) * up   # towards its pole
            hd = lerp(0, PI, turn)
            f = (Matrix.Rotation(hd, 3, d) @ n).normalized()
            x = d.cross(-f).normalized() * -1
            hop = .05 * abs(math.sin(lt * 8 + i))
            A.matrix_world = Matrix(((x.x, -f.x, d.x, d.x * (1.56 + hop)), (x.y, -f.y, d.y, d.y * (1.56 + hop)), (x.z, -f.z, d.z, d.z * (1.56 + hop)), (0, 0, 0, 1)))
            c.rotation_euler.y = .25 * math.sin(lt * 8 + i)
        cam((lerp(-1.3, .5, ease(u)), lerp(-4.6, -5.0, u), lerp(1.0, 2.0, u)), (0, 0, lerp(.30, .55, u)), 30, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_holiday(S, T):
    """A deck chair, a parasol, a triceratops who has not felt this good in a million years."""
    Q.dusk(top=(.02, .22, .50), mid=(.10, .50, .70), low=(1., .80, .52), sun=(-.4, 1, .30))
    K.terrain("sd", K.pbr("sdm", (.95, .72, .42), .9, bump=.4, bscale=14, col2=(.88, .60, .32), cscale=2), (40, 14), 120, lambda x, y: .06 * K.fbm(x * .7, y * .7, 2, 4) - .05 * max(0, y - 2.4)).location.y = .5
    W = K.terrain("se", K.pbr("sem", (.0, .42, .55), .05, coat=1., bump=.6, bscale=2.2, col2=(.0, .55, .60), cscale=.6), (70, 50), 140, lambda x, y: .05 * math.sin(y * 1.5 + x * .2))
    W.location = (0, 28.2, -.12)
    st = K.empty("prs", (1.55, .9, 0))
    cA, cB = K.pbr("pa", (.95, .10, .10), .6, coat=.2), K.pbr("pb", (.98, .95, .88), .6, coat=.2)
    n = 12
    for i in range(n):
        a0, a1 = 2 * PI * i / n, 2 * PI * (i + 1) / n
        v = [(0, 0, .45)] + [(1.25 * q * math.cos(a), 1.25 * q * math.sin(a), .45 - .45 * q * q) for q in (.35, .7, 1.) for a in (a0, (a0 + a1) / 2, a1)]
        K.mesh("pq", v, [(0, 1, 2), (0, 2, 3)] + [(1 + 3 * j + k, 4 + 3 * j + k, 5 + 3 * j + k, 2 + 3 * j + k) for j in range(2) for k in range(2)], cA if i % 2 else cB, st, loc=(0, 0, 2.2))
    K.prim("cylinder", "pp", cB, st, loc=(0, 0, 1.3), radius=.035, depth=2.7, vertices=20)
    st.rotation_euler = (.10, -.16, 0)
    # deck chair and guest
    wd, cl = K.pbr("dcw", (.60, .32, .12), .45, coat=.5), K.pbr("dcc", (.05, .55, .62), .8, col2=(.98, .85, .30), cscale=5)
    D = K.empty("dck", (.25, .45, 0))
    for q in (-1, 1):
        K.tube("d0", [(q * .80, -1.25, .30), (q * .80, .2, .40), (q * .80, 1.0, 1.30)], .05, wd, D)
        for y in (-1.0, .35):
            K.tube("d1", [(q * .80, y, .38), (q * .84, y + .06, -.05)], .045, wd, D)
    m_ = 24
    v = [(x, -1.25 + 2.3 * j / m_, .30 + .10 * j / m_ * 1.4 + (1.05 * max(0, j / m_ - .6) / .4)) for j in range(m_ + 1) for x in (-.80, .80)]
    K.mesh("d2", v, [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(m_)], cl, D)
    R, e = Q.trike((.25, .55, .50), .15, .90)
    dk = K.pbr("shd", (.01, .01, .02), .05, coat=1.)
    for q in (-1, 1):
        K.prim("cylinder", "g0", dk, R, loc=(q * .36, -.89, 1.25), rot=(PI / 2, 0, q * .5), radius=.14, depth=.03, vertices=40, bevel=.01)
    K.tube("g1", [(-.30, -.98, 1.28), (0, -1.02, 1.30), (.30, -.98, 1.28)], .018, dk, R)
    # a coconut with a straw
    N = K.empty("coc", (-.78, -.55, .22))
    K.prim("ico_sphere", "c0", K.pbr("ccm", (.28, .12, .05), .9, bump=1., bscale=30), N, subdivisions=4, radius=.17)
    K.tube("c1", [(.02, 0, .05), (.05, -.03, .30), (.14, -.06, .36)], .014, cA, N)
    suitcase(None, (-1.35, .15, 0), (.85, .30, .05), 1.9)
    P = Q.plants([(-3.0, 1.9, 0, 1.0, "t"), (3.8, 2.2, 0, 1.1, "t"), (-4.6, 2.6, 0, 1.1, "t")], 6)
    b = Q.burghi(True)
    K.light("SUN", (0, 0, 0), 2.8, (1, .88, .70), .04, (.5, .6, -.75))
    K.light("AREA", (-3, -4, 4), 220, (1, .9, .8), 2, (0, .4, .8))

    def anim(t, lt, u):
        Q.sway(P, t, 1.5)
        R.rotation_euler = (-.30 + .02 * math.sin(lt * 2), .03 * math.sin(lt * 1.4), .25)
        place(b, -1.85, -.55, 0, .65)
        k = seg(t, T.w(8, len(T.lines[8]["words"]) - 2) - .1, T.w(8, len(T.lines[8]["words"]) - 2) + .15)
        C.act(t, T.amp(t, "B"), look=(lerp(.6, 0, k), .1), wide=.2, brow=lerp(.6, 1, k), yaw=lerp(.1, -.35, k), tilt=.10 * k, arms=(lerp(.3, 1.4, k), lerp(1.5, .8, k)), blink=lt - .5)
        cam((lerp(1.4, -.6, ease(u)), lerp(-4.6, -4.2, u), lerp(1.2, 1.5, u)), (-.25, .3, 1.08), 27, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_laugh(S, T):
    """The judge is a fair man: he laughs with everybody. Coo, coo, coo."""
    h, P = Q.jungle(56, n=40, **SKY)
    Q.bench()
    J = Q.Rex()
    J.R.location = (0, 1.02, 2.85)
    B = [Q.baby((x, -.55 - .1 * abs(x), 0), a, 1.05) for x, a in ((-1.5, .3), (-.5, .1), (.6, -.1), (1.55, -.3))]
    Q.lamps(1.1, (0, .3, 1.9))

    def anim(t, lt, u):
        Q.sway(P, t)
        q = abs(math.sin(lt * 8.5))
        J.pose(t, coo=.35 + .45 * q, look=(0, .2), lids=.80, pitch=-.12 + .10 * q, roll=.10 * math.sin(lt * 4), jaw=.08 * q, arms=(1.1 + .4 * q, 1.1 + .4 * q))
        J.R.location.z = 2.85 + .05 * q
        for i, (R, e) in enumerate(B):
            R.rotation_euler.x = -.35 * seg(lt, .1, .3) + .12 * math.sin(lt * 14 + i)
            R.location.z = .07 * abs(math.sin(lt * 9 + i * .8))
            for x, p in e:
                x.scale.z = .25
        cam((lerp(-1.5, .4, ease(u)), lerp(-4.0, -4.3, u), lerp(1.5, 2.0, u)), (0, .2, lerp(1.75, 1.85, u)), 28, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_clap(S, T):
    """He would like to clap. He only has rocks."""
    h, P, V = court(57, 28)
    V.R.location = (0, .3, 0)
    sp = K.pbr("spk", (1, .6, .1), .4, emit=(1, .45, .05), es=5.)
    r = random.Random(6)
    SP = [(K.prim("ico_sphere", "sp", sp, None, subdivisions=1, radius=.016), r.uniform(0, 2 * PI), r.uniform(.4, 1.), r.uniform(0, 1)) for _ in range(26)]
    SM = Smoke(20, 5, (.65, .60, .66), .13)

    def anim(t, lt, u):
        Q.sway(P, t)
        p = lt * 3.2
        q = abs(math.cos(PI * p))
        V.pose(t, smile=1., brow=.5, look=(0, .1), arms=(.95, .95), hop=.07 * abs(math.sin(PI * p)), sq=.03 * math.cos(2 * PI * p), blink=lt - .7)
        for A, s in zip(V.arms, (-1, 1)):
            A.rotation_euler = (-.95, 0, s * lerp(.95, .15, q))
        a = (p + .5) % 1
        for o, b_, s, j in SP:
            o.location = (.9 * s * a * math.cos(b_), -1.05 - .2 * a, 1.05 + .7 * s * a * math.sin(b_) - .5 * a * a)
            o.scale = (max(1e-3, 1 - a * 1.5),) * 3
        SM.move(t, (0, .3, 2.4), 1.4, .6)
        cam((lerp(.9, -.2, ease(u)), lerp(-3.0, -3.3, u), lerp(1.0, 1.3, u)), (0, 0, 1.18), 28, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_right(S, T):
    """Ziad's notes become a ball."""
    h, P, V = court(58, 26)
    V.R.location = (1.8, 2.0, 0)
    stand((0, -.42, -.12))
    z = Q.ziad((0, .15, 0), .05)
    pp = K.prim("ico_sphere", "pp", K.pbr("ppr", (.12, .50, .14), .7, bump=1., bscale=14, col2=(.35, .65, .15), cscale=5), None, subdivisions=4, radius=.09)
    for v in pp.data.vertices:
        v.co *= 1 + .5 * K.fbm(v.co.x * 22, v.co.y * 22, v.co.z * 22, 3)

    def anim(t, lt, u):
        Q.sway(P, t)
        w = math.sin(lt * 16) * (lt < 1.2)
        hands(z, ((.10, -.44, 1.30 + .01 * w, .1, 1.0), (-.10, -.44, 1.30 - .01 * w, .1, 1.0)))
        K.face(z, brows=.2, lids=-.2, jaw=T.amp(t, "Z"), yaw=lerp(-.25, .10, ease(seg(u, .35, .6))), pitch=.05, blink=lt - .6)
        s = lerp(1.7, .9, ease(seg(lt, 0, .8)))
        pp.scale = (s * (1 + .08 * w), s, s * (1 - .08 * w))
        pp.location = (0, -.48, 1.33)
        pp.rotation_euler = (lt * 2, lt * 3, 0)
        V.pose(t, smile=.3, brow=-.1, look=(-.8, 0), blink=lt - .8)
        cam((lerp(-.8, .15, ease(u)), lerp(-1.8, -2.0, u), lerp(1.35, 1.5, u)), (.05, 0, 1.50), 30, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_win(S, T):
    """He has already ordered the cup."""
    h, P, V = court(59, 26)
    V.R.location = (1.35, 1.35, 0)
    b = Q.burghi(True)
    gd = K.pbr("cug", (1, .60, .10), .16, 1.)
    U = K.empty("cup")
    n = 48
    pr = ((.0, -.22), (.11, -.22), (.11, -.18), (.03, -.14), (.03, -.04), (.10, .02), (.16, .14), (.175, .26), (.160, .26), (.14, .14), (.0, .05))
    v = [(r_ * math.cos(2 * PI * k / n), r_ * math.sin(2 * PI * k / n), z) for r_, z in pr for k in range(n)]
    K.mesh("cu", v, [(j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k) for j in range(len(pr) - 1) for k in range(n)], gd, U)
    for s in (-1, 1):
        K.tube("ch", [(s * .15, 0, .22), (s * .25, 0, .20), (s * .24, 0, .09), (s * .12, 0, .05)], .016, gd, U)
    r = random.Random(8)
    cf = [K.pbr("cf%d" % i, c, .5) for i, c in enumerate(((1, .12, .12), (1, .75, .08), (.08, .65, .85), (.35, .85, .20)))]
    CF = [(K.prim("cube", "cn", cf[i % 4], None, scale=(.022, .002, .034), size=2), r.uniform(-1.3, 1.3), r.uniform(-.8, .8), r.uniform(0, 1), r.uniform(-4, 4)) for i in range(70)]

    def anim(t, lt, u):
        Q.sway(P, t)
        k = ease(seg(lt, .05, .35))
        place(b, -.25, 0, .10 * abs(math.sin(lt * 7)) * k, .1)
        C.act(t, T.amp(t, "B"), look=(.2, .3), wide=.5, brow=1, yaw=.1 * math.sin(lt * 3), tilt=.10 * math.sin(lt * 5), arms=(2.75 * k, 2.75 * k), blink=lt - .6)
        U.location = (-.27, -.24, 1.86 + .10 * abs(math.sin(lt * 7)) * k - .5 * (1 - k))
        U.rotation_euler = (0, .12 * math.sin(lt * 5), lt * 1.5)
        for o, x, y, a, s in CF:
            p = (lt * .5 + a) % 1
            o.location = (x + .1 * math.sin(lt * 3 + s), y, 2.6 - 2.5 * p)
            o.rotation_euler = (s + lt * s, lt * 3, s)
        V.pose(t, smile=.8, brow=.3, look=(-.8, 0), arms=(2.2, 2.2), hop=.05 * abs(math.sin(lt * 7)), blink=lt - .5)
        cam((lerp(-.7, .2, ease(u)), lerp(-2.6, -3.0, u), lerp(1.0, 1.35, u)), (.10, 0, 1.38), 29, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_shadow(S, T):
    """If he is innocent... The evening goes out for a moment. Something round crosses the sun."""
    h, P = Q.jungle(60, n=42, **SKY)
    Q.bench()
    J = Q.Rex()
    J.R.location = (0, 1.02, 2.85)
    z, b = Q.ziad((.78, -1.35, 0), -.35), Q.burghi(True)
    V = Q.Volcano(.95)
    V.R.location, V.R.rotation_euler.z = (-2.55, .1, 0), .45
    L = Q.lamps(1.1, (0, .3, 1.8))
    su = K.light("SUN", (0, 0, 0), 2.2, (1, .82, .55), .01, (.25, .55, -.62))
    d = Vector((.25, .55, -.62)).normalized()
    ob = K.prim("ico_sphere", "shd", K.pbr("shm", (.02, .01, .02), 1.), None, subdivisions=5, radius=2.6)
    ob.visible_camera = False
    e0 = [l.data.energy for l in L]
    m1 = T.w(11, 2) - T.w(11) + .3
    en = T.we(11) - T.w(11) + .3

    def anim(t, lt, u):
        q = seg(lt, m1, en + 1.2)
        k = math.sin(PI * q)
        Q.sway(P, t, 1 + 2 * k)
        c = Vector((lerp(-7.5, 7.5, q), .2, 1.6)) - d * 13
        ob.location = c
        for l, e in zip(L, e0):
            l.data.energy = e * (1 - .55 * k)
        su.data.energy = 2.2
        J.pose(t, look=(lerp(-.6, .6, q), lerp(-.3, .9, k)), lids=lerp(.25, .02, k), pitch=lerp(.12, -.18, k), yaw=lerp(-.2, .25, q), blink=lt - .9, arms=(.5, .5))
        two = ease(seg(lt, m1 - .1, m1 + .3))
        hands(z, HANG, ((.30, -.36, 1.30, -.2, .5), HANG[1]), two)
        K.face(z, brows=lerp(.1, .5, two), lids=0, jaw=T.amp(t, "Z"), yaw=lerp(-.35, -.15, two), pitch=0, blink=lt - .7)
        place(b, -.35, -1.45, 0, .1)
        C.act(t, 0, look=(lerp(.7, 0, k), lerp(.2, 1, k)), wide=.3 + .6 * k, brow=lerp(.6, -1, two), yaw=lerp(.5, 0, k), nod=-.22 * k, arms=(.3, .3), blink=lt - 1.1)
        V.pose(t, smile=-.2, look=(.6, lerp(-.2, .9, k)), wide=.5 * k, blink=lt - 1.3)
        cam((lerp(1.0, -.1, ease(u)), lerp(-4.7, -5.3, u), lerp(1.2, 1.7, u)), (-.10, 0, 1.72), 27, roll=lerp(.06, -.04, u))
        return {}
    return anim
