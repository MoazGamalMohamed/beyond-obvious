"""FILM 4, scene 15: the court rises. And it snows, in June.

Lines: (the hen pecks the gavel: bang) 0 Z the verdict: the volcano is free. and the king has grandchildren! | 1 B and you, my friend, did you see a dinosaur today | 2 Z let us go home | (the wipers push snow) 3 B Ziad, what month of the year is it |
4 Z it is June. it is summer | 5 B then why is it snowing | 6 Z follow us. because in this year... summer did not come!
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
    from f301_drop import drive
    from f402_crowd import place
    from f406_line import houses, tower
    from f409_hit import vapour
    from f414_heir import dawn, henpose, soft
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_gavel",)
SOURCES = []


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_gavel)), dict(t0=w(0) - .15, f=live(s_free)), dict(t0=w(0, 3) - .1, f=live(s_kids)), dict(t0=w(1) - .3, f=live(s_you)), dict(t0=w(2) - .3, f=live(s_home)), dict(t0=T.we(2) + .12, f=live(s_wipers)),
            dict(t0=w(3) - .3, f=live(s_month)), dict(t0=w(4) - .3, f=live(s_june)), dict(t0=w(5) - .3, f=live(s_picnic)), dict(t0=w(6) - .3, f=live(s_year))]


def s_gavel(S, T):
    """The judge could never reach it. She can."""
    h, P = dawn(161, 30, k=1.)
    G = Q.bench()
    J = Q.Rex()
    J.R.location = (0, 1.02, 2.85)
    H = Q.hen((.16, -.16, 1.60), -1.35, 1.05)
    soft(1.1, (0, .1, 1.8))
    hit = .62

    def anim(t, lt, u):
        Q.sway(P, t)
        a = lt - hit
        n = ease(seg(lt, .15, .45)) * (1 - ease(seg(a, .10, .35)))
        henpose(H, t, nod=.62 * n, tall=.6 * seg(a, .3, .5), look=(0, 0), blink=a)
        up = ease(seg(lt, .30, .50))
        G.rotation_euler = (0, lerp(0, .55, up) * (1 if a < -.06 else max(0, -a / .06)) + .05 * math.exp(-9 * max(a, 0)) * math.sin(50 * max(a, 0)), .1)
        G.location.z = 1.66 + .02 * abs(math.sin(30 * max(a, 0))) * math.exp(-9 * max(a, 0))
        J.pose(t, look=(-.2, -.8), lids=0 if 0 < a < .3 else .2, wide=.5 * (a > 0), pitch=.32, arms=(.3, .3), blink=9)
        s = .03 * math.exp(-8 * max(a, 0)) * math.sin(60 * a) * (a > 0)
        cam((lerp(-1.5, -.7, u), lerp(-2.4, -2.1, u), 1.95 + s), (-.38, 0, 2.02 + s), 30, roll=lerp(-.06, .03, u) + s)
        return {}
    return anim


def birds(n=12, seed=3, s=1.):
    """Far birds with beating wings, seen as they should be: as small dinosaurs."""
    r = random.Random(seed)
    m = K.pbr("bdk", (.05, .06, .12), .8)
    O = []
    for i in range(n):
        E = K.empty("bd")
        E.scale = (s * r.uniform(.8, 1.2),) * 3
        K.prim("uv_sphere", "b0", m, E, scale=(.05, .17, .05), segments=16, ring_count=10)
        W = []
        for q in (-1, 1):
            A = K.empty("bw", (q * .03, 0, .02), E)
            K.mesh("b1", [(0, -.07, 0), (q * .22, -.12, .01), (q * .44, .04, 0), (q * .20, .06, 0), (0, .08, 0)], [(0, 1, 2, 3, 4) if q > 0 else (4, 3, 2, 1, 0)], m, A, smooth=False)
            W.append((A, q))
        O.append((E, W, r.uniform(0, 6.28), Vector((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-.5, .5)))))
    return O


def fly(O, t, c, d, spread, face):
    for i, (E, W, p, v) in enumerate(O):
        k = (i + 1) // 2 * (1 if i % 2 else -1)
        E.location = Vector(c) + Vector((k * spread, abs(k) * spread * .8, .10 * math.sin(t * 1.7 + p))) + v * spread * .3
        E.rotation_euler = (0, .10 * math.sin(t + p), face)
        for A, q in W:
            A.rotation_euler.y = -q * (.15 + .65 * math.sin(t * 9 + p))


def s_free(S, T):
    """The accused goes home to India with a suitcase and a bow."""
    from f405_object import suitcase
    h, P = dawn(162, 38, k=1.)
    V = Q.Volcano(1., chains=False)
    V.R.location, V.R.rotation_euler.z = (.55, .4, 0), -.1
    z = Q.ziad((-1.05, -.35, 0), .30)
    c = suitcase(None, (1.75, -.35, 0), (.85, .22, .06), 1.9)
    B = birds(9, 2, 1.2)
    soft(1.1, (0, 0, 1.4))
    wh = K.pbr("rib", (.98, .96, .90), .5, sss=.2)
    rd = K.pbr("rib2", (.92, .06, .10), .4, coat=.4)
    K.tube("sash", [(-.66, -.30, 1.42), (-.25, -.78, 1.08), (.20, -.95, .72), (.62, -.92, .42)], .055, rd, V.B)

    def anim(t, lt, u):
        Q.sway(P, t)
        V.pose(t, smile=1, brow=.3, look=(-.4, .1), arms=(.4, 2.5 + .3 * math.sin(lt * 9)), hop=.05 * abs(math.sin(lt * 5)), blink=lt - .7)
        hands(z, HANG, ((.52, -.24, 1.42, .6, .2), (-.24, -.34, 1.10, .1, .6)), ease(seg(lt, .0, .3)))
        K.face(z, brows=.35, lids=0, jaw=T.amp(t, "Z"), yaw=.05, pitch=0, blink=lt - .5)
        fly(B, t, (lerp(-5, 3, u), 11, 5.2), None, .75, PI / 2 + PI)
        cam((lerp(-1.4, .2, ease(u)), lerp(-3.6, -4.2, u), lerp(1.0, 1.5, u)), (-.05, 0, 1.45), 27, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_kids(S, T):
    """Grandfather, with everybody on him."""
    h, P = dawn(163, 40, k=1.)
    J = Q.Rex()
    J.R.location = (0, 1.0, 3.3)
    soft(1.15, (0, .4, 2.4))
    H = [(Q.hen((0, 0, 0), .2, .9), (.0, .10, 1.02)), (Q.hen((0, 0, 0), -.3, .55), (.0, -.95, .36))]
    for g, p in H:
        g["root"].parent, g["root"].location = J.head, p
    D = [Q.dove((x, y, 0), a, 1.6) for x, y, a in ((-1.15, -.5, .4), (1.2, -.6, -.4), (.65, -1.0, -.1), (-.6, -1.05, .2))]
    B = birds(14, 5, 1.1)

    def anim(t, lt, u):
        Q.sway(P, t)
        J.pose(t, look=(0, .7), lids=.25, pitch=-.06 + .03 * math.sin(lt * 3), roll=.05 * math.sin(lt * 2.2), coo=.35 * abs(math.sin(lt * 3)), jaw=.12, arms=(1.4 + .2 * math.sin(lt * 6), 1.4 - .2 * math.sin(lt * 6)), blink=lt - .9)
        for i, (g, p) in enumerate(H):
            henpose(g, t, tall=.5 + .3 * math.sin(lt * 5 + i), look=(.3, 0), tilt=.08 * math.sin(lt * 4 + i), blink=lt - .4 * i)
        for i, (R, G, e) in enumerate(D):
            R.location.z = .10 * abs(math.sin(lt * 6 + i))
        fly(B, t, (lerp(4, -3, u), 13, lerp(6.4, 7.0, u)), None, .8, PI / 2)
        cam((lerp(1.6, .1, ease(u)), lerp(-4.4, -5.6, ease(u)), lerp(2.6, 2.0, u)), (0, .3, lerp(3.4, 2.55, ease(u))), 27, roll=lerp(.09, -.04, u))
        return {}
    return anim


def s_you(S, T):
    """Through the lens, at you. A dinosaur sits down on his head."""
    h, P = dawn(164, 30, k=1.)
    b = Q.burghi(True)
    D, G, e = Q.dove((0, 0, 0), .1, 1.45)
    wm = K.pbr("wng", (.62, .60, .66), .7, sss=.1, col2=(.40, .40, .50), cscale=6)
    WG = []
    for q in (-1, 1):
        W = K.empty("wg", (q * .075, .02, .27), D)
        for k in range(6):
            v, f = Q.leaf("wf", L=.34 - .02 * k, W=.050, n=8, bend=.2, fold=.05)
            o = K.mesh("wf", v, f, wm, W)
            o.rotation_euler = (0, 0, -q * (PI / 2 - .10) - q * (.18 * k - .15))
        WG.append((W, q))
    soft(1.05, (0, 0, 1.3))
    B = birds(8, 7, 1.)
    k1 = T.w(1, 3) - T.w(1) + .3

    def anim(t, lt, u):
        Q.sway(P, t)
        k = ease(seg(lt, k1 - .5, k1 + .25))
        place(b, 0, 0, 0, 0)
        C.act(t, T.amp(t, "B"), look=(0, lerp(0, .8, seg(lt, k1 + .3, k1 + .5)) * (lt < k1 + 1.1)), wide=.25, brow=-.35, tilt=.08 * math.sin(lt * 2.5), yaw=0, arms=(.4, lerp(.4, 1.95, ease(seg(lt, .3, .6)))), blink=lt - .8)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_head"].matrix_world @ Vector((0, .0, .52))
        D.location = Vector((1.9, 1.2, 2.9)).lerp(p, k)
        D.rotation_euler = (0, 0, lerp(-.9, .1, k))
        fl = 1 - seg(k, .92, 1)
        for W, q in WG:
            W.rotation_euler = (0, q * (.10 + .75 * math.sin(lt * 34)), 0)
            W.scale = (max(1e-4, fl),) * 3
        for x, _ in e:
            x.scale.z = .1 if k1 + .7 < lt < k1 + .8 else 1
        fly(B, t, (lerp(-3, 2, u), 12, 4.6), None, .7, PI / 2 + PI)
        cam((lerp(-.7, .05, ease(u)), lerp(-2.5, -1.95, ease(u)), lerp(1.2, 1.38, u)), (0, 0, lerp(1.24, 1.42, u)), 29, roll=lerp(-.08, .03, u))
        return {}
    return anim


def s_home(S, T):
    """The van goes into the sun. On the hill, a very short arm says goodbye."""
    h, P = dawn(165, 26, 8., k=1.)
    W = S3.van()
    J = Q.Rex()
    J.R.location, J.R.rotation_euler.z = (-2.0, 1.6, 3.3), PI - .55
    V = Q.Volcano(.85, chains=False)
    V.R.location, V.R.rotation_euler.z = (2.5, 1.7, 0), PI + .5
    B = birds(15, 9, 1.1)
    soft(1.1, (0, 1, 1.4))
    K.light("AREA", (0, -4, 4), 260, (1, .85, .70), 2., (0, 1, 1.2))
    r = random.Random(4)
    du = K.pbr("dst", (.42, .30, .20), .95)
    D = [(K.prim("ico_sphere", "du", du, None, subdivisions=3, radius=1.), i / 24, r.uniform(-1, 1), r.uniform(.6, 1.2)) for i in range(24)]
    H = Q.hen((-.75, -.5, 0), PI, 1.15)

    def anim(t, lt, u):
        Q.sway(P, t)
        y = lerp(1.6, 9.5, u ** 1.5)
        W["root"].location = (.45 + .02 * math.sin(lt * 20), y, .02 * abs(math.sin(lt * 14)))
        W["root"].rotation_euler.z = PI
        S3.van_move(W, t, spin=y * 3, thrust=.5)
        for o, a, x, s in D:
            q = (lt * 1.4 + a) % 1
            o.location = (.45 + x * .8, y - 2.2 - 1.2 * q, .15 + .45 * q)
            o.scale = (.20 * s * (.4 + q) * min(1, 4 * (1 - q)),) * 3
        J.pose(t, look=(0, 0), lids=.3, pitch=.05, arms=(.3, 1.5 + .7 * math.sin(lt * 9)), blink=9)
        V.pose(t, smile=1, look=(0, 0), arms=(2.4 + .3 * math.sin(lt * 8), .4))
        henpose(H, t, tall=.6)
        fly(B, t, (lerp(3, -2, u), 16, 6.8), None, .8, PI)
        cam((lerp(-.6, .2, ease(u)), lerp(-4.0, -5.0, u), lerp(1.0, 1.8, u)), (.05, 2, lerp(1.5, 1.95, u)), 25, roll=lerp(.06, -.03, u))
        return {}
    return anim


def flakes(n=260, seed=3, box=((-4, 4), (-2.5, 6), 4.), s=(.012, .035)):
    r = random.Random(seed)
    m = K.pbr("snw", (.96, .98, 1), .8, sss=.3, emit=(.8, .9, 1), es=.15)
    p = K.prim("ico_sphere", "fl0", m, None, subdivisions=2, radius=1.)
    p.hide_render = True
    O = []
    for i in range(n):
        o = bpy.data.objects.new("fk", p.data)
        bpy.context.scene.collection.objects.link(o)
        q = r.uniform(*s)
        o.scale = (q, q, q * .8)
        O.append((o, r.uniform(*box[0]), r.uniform(*box[1]), r.uniform(0, 1), r.uniform(.7, 1.3)))
    return O, box[2]


def snowfall(F, t, wind=.5, sp=.20, dy=0.):
    for o, x, y, a, v in F[0]:
        q = (t * sp * v + a) % 1
        o.location = (x + wind * (q - .5) + .12 * math.sin(t * 1.6 + a * 20), y + dy * (q - .5), F[1] * (1 - q))


def snowcap(o_or_none, loc, sc, seed=1, par=None):
    m = K.pbr("scp", (.94, .97, 1), .75, sss=.35, bump=.3, bscale=14)
    o = K.prim("ico_sphere", "sc", m, par, loc=loc, scale=sc, subdivisions=5)
    for w in o.data.vertices:
        n = K.fbm(w.co.x * 2 + seed, w.co.y * 2, 1, 3)
        w.co.z = max(-.15, w.co.z) * (1 + .5 * n)
        w.co.xy *= 1 + .18 * n
    return o


def s_wipers(S, T):
    """Swish. Swish. White."""
    Q.dusk(top=(.12, .18, .28), mid=(.34, .42, .52), low=(.66, .68, .68), sun=None, k=.9)
    g = K.terrain("gr", K.pbr("grs", (.80, .86, .94), .8, bump=.5, bscale=12, sss=.2), (40, 40), 120, lambda x, y: .12 * K.fbm(x * .4, y * .4, 3, 4))
    W = S3.van()
    b = S3.burghi()
    b.location, b.rotation_euler = (-.36, -1.05, .42), (0, 0, 0)
    z = S3.ziad((.38, -1.0, .10), 0)
    B = W["body"]
    sn = K.pbr("scp", (.94, .97, 1), .75, sss=.35, bump=.3, bscale=14)
    r = random.Random(3)
    GL = []
    for i in range(420):                                                              # snow on the glass
        x, zz = r.uniform(-.68, .68), r.uniform(1.26, 1.74)
        o = K.prim("ico_sphere", "gs", sn, B, loc=(x, -1.625, zz), subdivisions=2, radius=1.)
        s = r.uniform(.020, .050)
        o.scale = (s, s * .35, s)
        GL.append((o, x, zz, s, r.uniform(0, .5)))
    bk = K.pbr("wpk", (.02, .02, .025), .4)
    WP = []
    for x in (-.36, .36):
        A = K.empty("wp", (x, -1.68, 1.24), B)
        K.prim("cube", "w0", bk, A, loc=(0, 0, .20), scale=(.012, .010, .21), size=2)
        K.prim("cube", "w1", bk, A, loc=(0, -.005, .30), scale=(.018, .016, .17), size=2)
        WP.append((A, x))
    snowcap(None, (0, -1.35, 1.93), (.80, .45, .12), 2, B)
    snowcap(None, (0, -1.70, 1.10), (.80, .16, .07), 5, B)
    F = flakes(300, 4, ((-4, 4), (-5.5, 3), 4.))
    K.light("AREA", (-3, -5, 4), 420, (.85, .92, 1), 2.5, (0, -1.5, 1.4))
    K.light("AREA", (3, -4, 2), 160, (1, .80, .60), 1.5, (0, -1.5, 1.4))
    K.light("AREA", (0, -.7, 1.95), 16, (1, .70, .40), .5, (0, -1.1, 1.2))

    def ang(t):
        return 1.15 * math.sin(t * 4.6 - 1.3)

    def anim(t, lt, u):
        a = ang(lt)
        for A, x in WP:
            A.rotation_euler.y = a
        for o, x, zz, s, d in GL:
            on = 1.
            for A, x0 in WP:
                dx, dz = x - x0, zz - 1.24
                rr, th = math.hypot(dx, dz), math.atan2(dx, dz)
                if .10 < rr < .48 and abs(th) < 1.15:                                 # swept; it grows again slowly
                    c = [q for q in np.arange(0, lt, .02) if (ang(q) - th) * (ang(q + .02) - th) <= 0]
                    on = min(on, .30 * seg(lt - c[-1], .15, .6) if c else 1.)
            o.scale = (s * on + 1e-4, s * .35 * on + 1e-4, s * on + 1e-4)
        S3.van_move(W, t, spin=lt * 5, thrust=.3)
        W["body"].location.z = .015 * math.sin(lt * 17)
        C.act(t, 0, look=(.2, .3), wide=.9, brow=1, arms=(1.2, 1.2), blink=lt - .8)
        hands(z, ((.24, -.36, 1.02, .1, .6), (-.24, -.36, 1.02, .1, .6)))
        K.face(z, brows=.5, lids=.1, jaw=0, yaw=-.2 * math.sin(lt * 3), pitch=0, blink=lt - .5)
        snowfall(F, t, wind=.9, sp=.34, dy=3.)
        cam((lerp(-.9, .25, ease(u)), lerp(-4.7, -4.0, u), lerp(1.3, 1.62, u)), (0, -1.5, lerp(1.38, 1.46, u)), 29, roll=lerp(-.08, .05, u))
        return {}
    return anim


def cabin(zy=.1, by=-.2):
    K.world((.10, .14, .20), 1)
    c, z, b = drive(zy, by)
    for o in S3.HATS.get(z.name, [None])[0].children_recursive if S3.HATS.get(z.name) else []:
        o.hide_render = True
    K.light("AREA", (-1.45, .15, 1.5), 40, (.72, .88, 1), .6, (.3, 0, 1.2))
    F = flakes(90, 6, ((-1.5, 1.5), (-.4, 1.2), 2.4), (.006, .013))
    return c, z, b, F


def s_month(S, T):
    """Snow has got in. It is on his cap."""
    c, z, b, F = cabin(.10, .05)
    cap = snowcap(None, (0, .02, .40), (.24, .22, .11), 3, bpy.data.objects["b_head"])
    CL = K.empty("cal", (-1.18, 1.45, 1.35))
    K.prim("cube", "c0", K.pbr("clw", (.97, .95, .90), .7), CL, scale=(.26, .012, .34), bevel=.008, size=2)
    K.prim("cube", "c1", K.pbr("clr", (.90, .08, .10), .4, coat=.4), CL, loc=(0, -.012, .27), scale=(.26, .012, .07), bevel=.008, size=2)
    sm = K.pbr("cls", (1, .62, .05), .4, coat=.4)
    K.prim("cylinder", "c2", sm, CL, loc=(0, -.02, -.02), rot=(PI / 2, 0, 0), radius=.085, depth=.02, vertices=40)
    for k in range(10):
        a = 2 * PI * k / 10
        K.prim("cone", "c3", sm, CL, loc=(.13 * math.sin(a), -.02, -.02 + .13 * math.cos(a)), rot=(0, a, 0), radius1=.020, radius2=.002, depth=.055, vertices=10)

    def anim(t, lt, u):
        C.act(t, T.amp(t, "B"), look=(lerp(-.7, .5, ease(seg(lt, .7, 1.1))), .2), wide=.3, brow=.6, yaw=lerp(-.35, .30, ease(seg(lt, .7, 1.1))), tilt=.06 * math.sin(lt * 3), arms=(1.4, .8), blink=lt - .6)
        hands(z, ((.20, -.42, 1.24, .1, .9), (-.20, -.42, 1.24, .1, .9)))
        K.face(z, brows=.2, lids=0, jaw=0, yaw=-.10, pitch=.05, blink=lt - .9)
        c["steer"].rotation_euler.z = .10 * math.sin(lt * 2)
        snowfall(F, t, .3, .14)
        cam((lerp(.5, -.45, ease(u)), lerp(-2.6, -2.2, u), lerp(1.7, 1.45, u)), (lerp(-.1, -.38, u), .3, 1.28), 28, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_june(S, T):
    """Sunglasses, a shirt for the beach, and a cloud from his mouth at every word."""
    c, z, b, F = cabin(.05, .3)
    bm = vapour("brt", k=.30)
    BR = [(K.prim("ico_sphere", "br", bm, None, subdivisions=3, radius=1.), i / 9) for i in range(9)]
    dk = K.pbr("sgl", (.01, .01, .02), .05, coat=1.)
    G = K.empty("sg")
    for q in (-1, 1):
        K.prim("cylinder", "g0", dk, G, loc=(q * .062, 0, 0), rot=(PI / 2, 0, 0), radius=.050, depth=.012, vertices=40, bevel=.004)
        K.tube("g1", [(q * .11, 0, .01), (q * .125, .08, .015), (q * .115, .17, .01)], .007, dk, G)
    K.tube("g2", [(-.02, -.004, .008), (0, -.008, .016), (.02, -.004, .008)], .007, dk, G)
    hb = z.pose.bones["FK-Head"]
    r = random.Random(2)

    def anim(t, lt, u):
        hands(z, ((.20, -.42, 1.24, .1, .9), (-.20, -.42, 1.24, .1, .9)), ((.20, -.42, 1.24, .1, .9), (-.36, -.34, 1.36, .4, .4)), ease(seg(lt, .8, 1.1)))
        sh = .010 * math.sin(lt * 44) * seg(lt, .5, .8)
        K.face(z, brows=.1, lids=-.1, jaw=T.amp(t, "Z"), yaw=-.10 + sh * 3, pitch=0, blink=lt - .6)
        bpy.context.view_layer.update()
        m = z.matrix_world @ hb.matrix
        G.location = m @ Vector((0, .118, .165))
        G.rotation_euler = (z.matrix_world.to_3x3() @ hb.matrix.to_3x3() @ Matrix.Rotation(-PI / 2, 3, "X")).to_euler()
        p0 = m @ Vector((0, .035, .17))
        for o, a in BR:
            q = (lt * .8 + a) % 1
            o.location = p0 + Vector((-.22 * q, -.16 - .30 * q, -.07 + .05 * q))
            k = (.012 + .075 * q) * (.35 + .65 * min(1, 3 * T.amp(t - q * .2, "Z"))) * min(1, 6 * (1 - q))
            o.scale = (k + 1e-4,) * 3
        C.act(t, 0, look=(.7, .2), wide=.3, brow=.3, yaw=.3, arms=(1.2, 1.2), blink=lt - .9)
        snowfall(F, t, .3, .14)
        cam((lerp(.1, .6, ease(u)), lerp(-1.7, -1.35, u), lerp(1.55, 1.50, u)), (lerp(.40, .52, u), .3, 1.40), 29, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_picnic(S, T):
    """A summer picnic under twenty centimetres of snow. Burghi out of the window."""
    Q.dusk(top=(.14, .20, .30), mid=(.40, .48, .56), low=(.76, .74, .70), sun=None, k=.95)
    K.terrain("gr", K.pbr("grs", (.84, .90, .97), .8, bump=.5, bscale=12, sss=.25), (40, 40), 140, lambda x, y: .16 * K.fbm(x * .4, y * .4, 6, 4))
    r = random.Random(7)
    # an apple tree in full summer leaf, white
    tk = K.pbr("trk", (.24, .13, .07), .9, bump=1., bscale=12)
    K.tube("tr", [(1.6, 2.2, -.1), (1.5, 2.2, .9), (1.7, 2.1, 1.8)], .16, tk, taper=(1.4, .9, .7))
    gm = K.pbr("lfg", (.06, .34, .05), .5, col2=(.16, .50, .08), cscale=3, sss=.2)
    for i in range(16):
        p = (1.6 + r.uniform(-1.1, 1.1), 2.2 + r.uniform(-.7, .7), 2.4 + r.uniform(-.55, .7))
        s = r.uniform(.40, .62)
        o = K.prim("ico_sphere", "lf", gm, None, loc=p, scale=(s, s, s * .85), subdivisions=4)
        for w in o.data.vertices:
            w.co *= 1 + .5 * K.fbm(w.co.x * 3 + i, w.co.y * 3, w.co.z * 3, 4)
        snowcap(None, (p[0], p[1], p[2] + s * .52), (s * .85, s * .85, s * .42), i)
    ap = K.pbr("apl", (.86, .03, .04), .2, coat=1.)
    for i in range(12):
        K.prim("uv_sphere", "ap", ap, None, loc=(1.6 + r.uniform(-1.1, 1.1), 1.45 + r.uniform(-.1, .2), 2.1 + r.uniform(-.3, .8)), scale=(.075,) * 3, segments=24, ring_count=16)
    # the cloth, the melon, the ice cream, two chairs
    a, b_ = K.pbr("cta", (.90, .06, .08), .8), K.pbr("ctb", (.97, .95, .92), .8)
    for i in range(8):
        for j in range(6):
            K.prim("cube", "ct", a if (i + j) % 2 else b_, None, loc=(-.70 + .20 * i, -.50 + .20 * j, .12), scale=(.10, .10, .006), size=2)
    M = K.empty("mel", (-.35, -.05, .20))
    K.prim("uv_sphere", "m0", K.pbr("mlg", (.02, .30, .06), .3, coat=.8, col2=(.20, .55, .12), cscale=7), M, scale=(.24, .24, .24), segments=48, ring_count=30)
    snowcap(None, (-.35, -.05, .39), (.19, .19, .10), 3)
    I = K.empty("ice", (.35, -.15, .13))
    K.prim("cone", "i0", K.pbr("icc", (.86, .55, .22), .8, bump=1., bscale=40), I, loc=(0, 0, .14), rot=(PI, 0, 0), radius1=.075, radius2=.008, depth=.26, vertices=28)
    for k, c in enumerate(((1, .45, .60), (.55, .92, .70), (1, .92, .62))):
        K.prim("ico_sphere", "i1", K.pbr("ic%d" % k, c, .5, sss=.3, bump=.4, bscale=30), I, loc=((-.04, .04, 0)[k], 0, (.30, .31, .41)[k]), subdivisions=4, radius=.078)
    snowcap(None, (.35, -.15, .60), (.07, .07, .06), 4)
    U = K.empty("um", (-1.35, .9, 0))
    U.rotation_euler = (0, -.16, 0)
    n = 12
    cA, cB = K.pbr("pa", (.02, .45, .75), .6, coat=.2), K.pbr("pb", (.98, .95, .88), .6, coat=.2)
    for i in range(n):
        a0, a1 = 2 * PI * i / n, 2 * PI * (i + 1) / n
        v = [(0, 0, .40)] + [(1.05 * q * math.cos(x), 1.05 * q * math.sin(x), .40 - .40 * q * q) for q in (.35, .7, 1.) for x in (a0, (a0 + a1) / 2, a1)]
        K.mesh("pq", v, [(0, 1, 2), (0, 2, 3)] + [(1 + 3 * j + k, 4 + 3 * j + k, 5 + 3 * j + k, 2 + 3 * j + k) for j in range(2) for k in range(2)], cA if i % 2 else cB, U, loc=(0, 0, 1.75))
    K.prim("cylinder", "pp", cB, U, loc=(0, 0, 1.0), radius=.03, depth=2.2, vertices=20)
    snowcap(None, (0, 0, 2.10), (.80, .80, .13), 6, U)
    b = Q.burghi(False)
    snowcap(None, (0, .02, .40), (.24, .22, .11), 3, bpy.data.objects["b_head"])
    F = flakes(380, 8, ((-4, 4), (-2.6, 5), 4.2), (.012, .030))
    K.light("AREA", (-3, -4, 5), 520, (.88, .94, 1), 3., (0, 0, .8))
    K.light("AREA", (3, -3, 2), 160, (1, .82, .64), 2., (0, 0, .8))

    def anim(t, lt, u):
        place(b, .98, -.30, .05, -.45)
        s = .010 * math.sin(lt * 50)
        b.location.x += s
        C.act(t, T.amp(t, "B"), look=(-.3, lerp(-.3, .8, ease(seg(lt, .6, .9)))), wide=.6, brow=1, arms=(1.5, 1.5), tilt=.06 * math.sin(lt * 3), blink=lt - .7)
        snowfall(F, t, .7, .20)
        cam((lerp(-1.5, .3, ease(u)), lerp(-3.5, -4.0, u), lerp(.9, 1.5, u)), (.15, .3, lerp(.95, 1.15, u)), 27, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_year(S, T):
    """A town in the middle of summer: white. The Sun is a small red coin; you can look straight at it."""
    Q.dusk(top=(.07, .07, .12), mid=(.24, .18, .24), low=(.62, .36, .28), sun=None, k=.9)
    SU = K.prim("uv_sphere", "su", K.pbr("sun", (1, .2, .1), .5, emit=(1, .10, .03), es=1.6), None, loc=(-6., 52, 17), scale=(1.7,) * 3, segments=50, ring_count=30)
    K.terrain("gr", K.pbr("grs", (.70, .76, .88), .8, bump=.5, bscale=12, sss=.2), (70, 60), 160, lambda x, y: .22 * K.fbm(x * .25, y * .25, 6, 4) + .02 * max(0, y))
    r = random.Random(3)
    for x, y, s, a in ((-3.6, 4.5, 2.3, .35), (.2, 6.8, 2.5, .0), (4.2, 5.0, 2.3, -.35), (-7.5, 9, 2.6, .3), (8.0, 9.5, 2.6, -.3)):
        E = houses((x, y, .05), s)
        E.rotation_euler.z = a
        for i, h_ in enumerate((.62, .76, .56, .70, .60)):
            for q in (-1, 1):
                o = K.prim("cube", "rs", K.pbr("scp", (.94, .97, 1), .75, sss=.35, bump=.3, bscale=14), E, loc=(-.60 + .30 * i + q * .080, 0, h_ + .115), rot=(0, q * .911, 0), scale=(.125, .19, .022), bevel=.018, size=2)
            if i % 2:
                K.prim("cube", "ch", K.pbr("chm", (.35, .14, .10), .9), E, loc=(-.60 + .30 * i + .07, .05, h_ + .22), scale=(.030, .030, .09), size=2)
    # the fountain stopped in the middle of a word
    ic = K.pbr("ice", (.70, .88, 1), .05, coat=1., sss=.4, col2=(.88, .96, 1), cscale=3)
    st = K.pbr("fst", (.50, .50, .54), .85, bump=.6, bscale=12)
    K.prim("cylinder", "f0", st, None, loc=(0, 1.6, .22), radius=1.05, depth=.44, vertices=60, bevel=.05)
    K.prim("cylinder", "f1", ic, None, loc=(0, 1.6, .45), radius=.92, depth=.04, vertices=60)
    K.prim("cylinder", "f2", st, None, loc=(0, 1.6, .85), radius=.11, depth=.9, vertices=32)
    K.prim("uv_sphere", "f3", st, None, loc=(0, 1.6, 1.30), scale=(.42, .42, .10), segments=48, ring_count=20)
    for k in range(18):
        a = 2 * PI * k / 18
        c, s = math.cos(a), math.sin(a)
        K.tube("f4", [(.08 * c, 1.6 + .08 * s, 1.40), (.30 * c, 1.6 + .30 * s, 1.95 + .1 * (k % 2)), (.58 * c, 1.6 + .58 * s, 1.50), (.70 * c, 1.6 + .70 * s, .70 + .15 * (k % 3))], .030, ic, None, taper=(1.2, 1, .9, .15))
    snowcap(None, (0, 1.6, 1.42), (.34, .34, .10), 5)
    z, b = Q.ziad((-.95, -.35, 0), .45), Q.burghi(False)
    snowcap(None, (0, .02, .40), (.24, .22, .11), 3, bpy.data.objects["b_head"])
    F = flakes(520, 9, ((-6, 6), (-3.5, 9), 5.5), (.014, .034))
    K.light("AREA", (-4, 7, 7), 700, (1, .42, .30), 3., (0, 1, 1))
    K.light("AREA", (3, -5, 5), 520, (.70, .82, 1), 3., (0, 1, 1))
    K.light("AREA", (-3, -3.5, 2.5), 150, (1, .78, .58), 1.5, (-.8, 0, 1.3))
    k1 = T.w(6, max(1, len(T.lines[6]["words"]) - 3)) - T.w(6) + .2

    def anim(t, lt, u):
        hands(z, HANG, ((.20, -.38, 1.12, .1, .8), (-.42, -.28, 1.34, .5, .2)), ease(seg(lt, .2, .5)))
        K.face(z, brows=lerp(.2, .5, seg(lt, k1, k1 + .2)), lids=0, jaw=T.amp(t, "Z"), yaw=-.35, pitch=0, blink=lt - .8)
        place(b, .85, -.30, .03, -.35)
        C.act(t, 0, look=(-.2, .5), wide=.6, brow=.8, tilt=.03 * math.sin(lt * 30), arms=(1.3, 1.3), blink=lt - 1.2)
        snowfall(F, t, 1.0, .16)
        k = ease(seg(lt, k1 - .5, k1 + 1.8))
        cam((lerp(-.6, .1, ease(u)), lerp(-3.3, -6.6, k), lerp(1.35, 3.3, k)), (lerp(-.35, 0, k), 2, lerp(1.42, 2.1, k)), 26, roll=lerp(-.05, .02, u))
        return {}
    return anim
