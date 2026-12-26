"""FILM 7, scene 4: a tube thinner than a pen, a stick with all the years on it, and a volunteer made of metal.

Lines: 0 B and must we kill it, to read it? | 1 Z no! we have a tube, thinner than a pen | 2 Z it goes in, then comes out with a stick of wood. all the years are on it | 3 B like macaroni! | 4 B and does it hurt? | 5 Z this does not harm it | 6 Z then we close the hole. and it goes on with its life |
7 B try it on me! I want to know my age! | 8 Z you are metal | (3 s: he does it himself) | 9 Z paint... rust... popcorn?! | 10 B that film was wonderful
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import space3 as S3
    import villa as V
    import wood as O
    from f402_crowd import place
    from f702_drill import drill
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_self",)
SOURCES = [(1, 2, "UCAR"), (5, 6, "UCAR")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_must)), dict(t0=w(1) - .3, f=live(s_tube)), dict(t0=w(2) - .3, f=live(s_core)), dict(t0=w(3) - .3, f=live(s_mac)), dict(t0=w(4) - .3, f=live(s_hurt)), dict(t0=w(5) - .3, f=live(s_tickle)),
            dict(t0=w(6) - .3, f=live(s_close)), dict(t0=w(7) - .3, f=live(s_me)), dict(t0=w(8) - .3, f=live(s_metal)), dict(t0=T.we(8) + .15, f=live(s_self)), dict(t0=w(9) - .3, f=live(s_read)), dict(t0=w(10) - .3, f=live(s_film))]


def autumn(seed=1., n=24, r0=5., noon=1.):
    """A red forest at noon."""
    K.world((.42, .66, .80), .8 * noon)
    K.light("SUN", (-4, -5, 8), 3.0 * noon, (1, .86, .62), .04, (0, 0, 0))
    K.light("AREA", (3.6, -3.4, 2.4), 60 * noon, (.40, .80, .90), 1.6, (0, 0, 1))
    K.light("AREA", (1.6, 3.6, 3.6), 170 * noon, (1, .60, .24), 1.4, (0, 0, 1))
    h = O.ground(seed, 4., col=(.30, .15, .05), col2=(.44, .20, .05))
    O.forest(n, int(seed * 7), r0, 17, h)
    O.litter(1100, ((-6, 6), (-2.6, 6)), h, int(seed * 5))
    return h


def trunk(loc=(0, 0, 0), r=.62, H=5., seed=1., face=False):
    """One big old trunk, close by. Returns (E, eyes, mouth)."""
    E = K.empty("bt", loc)
    b, N_, M = O.bark("brkt", (.24, .10, .045), (.42, .20, .09), 3.), 110, 60
    v = []
    for j in range(M + 1):
        z = H * j / M
        rr = r * (1 + 1.1 * math.exp(-z * 3.2) - .05 * z / H)
        for i in range(N_):
            a = 2 * PI * i / N_
            q = rr * (1 + .35 * math.exp(-z * 3) * math.cos(5 * a + seed) + .07 * K.fbm(math.cos(a) * 4, math.sin(a) * 4 + seed, z * .5, 4) + .025 * math.sin(a * 22 + 2 * K.fbm(math.cos(a) * 2, z, seed, 3)))
            v.append((q * math.cos(a), q * math.sin(a), z - .15))
    K.mesh("bt", v, [(j * N_ + i, j * N_ + (i + 1) % N_, (j + 1) * N_ + (i + 1) % N_, (j + 1) * N_ + i) for j in range(M) for i in range(N_)], b, E)
    if not face:
        return E, None, None
    wh, bk, ld = K.pbr("eyw", (.95, .94, .90), .12, coat=1.), K.pbr("5k", (.01, .01, .02), .04, coat=1.), O.bark("brkl", (.34, .16, .07), (.42, .20, .09), 9.)
    ey, y = [], -r * 1.0
    for q in (-1, 1):
        K.prim("uv_sphere", "e", wh, E, loc=(.20 * q, y + .06, 1.62), scale=(.125, .09, .14))
        p = K.prim("uv_sphere", "e", bk, E, loc=(.20 * q, y - .025, 1.62), scale=(.050, .025, .060))
        l = K.prim("uv_sphere", "e", ld, E, loc=(.20 * q, y + .055, 1.70), scale=(.145, .115, .10))
        ey.append((p, l, q))
        K.tube("e", [(.20 * q - .15, y - .04, 1.84), (.20 * q, y - .07, 1.90), (.20 * q + .15, y - .04, 1.84)], .035, ld, E, [.5, 1, .5])
    K.prim("uv_sphere", "e", ld, E, loc=(0, y - .03, 1.42), scale=(.07, .10, .13))
    m = K.prim("uv_sphere", "e", K.pbr("mth", (.16, .03, .02), .6), E, loc=(0, y + .01, 1.12), scale=(.18, .05, .10))
    return E, ey, m


def striped(name, cols, L=1.6, r=.045, par=None, seed=3):
    """A stick with a band for every year, along +x from the origin."""
    E, q, x, i = K.empty("stp", (0, 0, 0), par), random.Random(seed), 0., 0
    while x < L:
        w = q.uniform(.035, .10) if i % 2 == 0 else .016
        w = min(w, L - x)
        K.prim("cylinder", "s", cols[i % len(cols)], E, loc=(x + w / 2, 0, 0), rot=(0, PI / 2, 0), radius=r, depth=w, vertices=36)
        x, i = x + w, i + 1
    return E


def woods():
    return [K.pbr("cyp9", (.90, .58, .26), .6, bump=.3, bscale=9, sss=.15), K.pbr("cyd9", (.30, .10, .03), .6, bump=.3, bscale=9)]


def s_must(S, T):
    """He has already hugged it. Nobody is cutting anything today."""
    autumn(1.)
    trunk((0, 1.02, 0), .50, 6., 1.)
    b = O.burghi()
    LV = O.Leaves(46, ((-3.4, 3.4), (-1.6, 3), (0, 4)), 2)
    for i, (x, y, r) in enumerate(((-.95, -.7, .5), (.95, -.55, 2.4))):                  # two axes that lost their job
        A = K.empty("ax", (x, y, .05))
        A.rotation_euler = (0, 0, r)
        K.tube("a", [(0, 0, 0), (.30, .02, .01), (.62, 0, 0)], .022, K.pbr("axw", (.62, .34, .12), .6), A)
        K.mesh("a", [(.56, 0, .01), (.70, 0, .01), (.76, .24, .0), (.50, .24, .0)], [(0, 1, 2, 3)], K.pbr("rls", (.55, .56, .60), .25, 1.), A, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .03

    def anim(t, lt, u):
        LV.move(t)
        s = math.sin(lt * 6)
        place(b, .06 * s, .12, 0, .10 * s)
        C.act(t, T.amp(t, "B"), look=(.6 * math.sin(lt * 2.2), .1), wide=.8, brow=-.9, tilt=.08 * s, arms=(1.75 + .08 * s, 1.75 - .08 * s), blink=lt - 1.4)
        cam((lerp(-1.7, 1.0, ease(u)), lerp(-3.9, -2.9, ease(u)), lerp(.7, 1.35, u)), (0, .2, lerp(1.15, 1.12, u)), 26, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_tube(S, T):
    """A pencil as tall as a man. Next to it, politely, a tube that is thinner."""
    autumn(2.)
    P = K.empty("pn", (-.78, -.15, -.02))
    ye = K.pbr("pny", (1, .56, .03), .4, coat=.6)
    K.prim("cylinder", "p", ye, P, loc=(0, 0, .95), radius=.155, depth=1.7, vertices=6, bevel=.012)
    K.prim("cone", "p", K.pbr("pnw", (.90, .64, .38), .7), P, loc=(0, 0, 1.96), radius1=.150, radius2=.045, depth=.32, vertices=40)
    K.prim("cone", "p", K.pbr("5k", (.01, .01, .02), .04, coat=1.), P, loc=(0, 0, 2.17), radius1=.045, radius2=.004, depth=.11, vertices=30)
    K.prim("cylinder", "p", K.pbr("gol", (1, .66, .22), .22, 1.), P, loc=(0, 0, .12), radius=.162, depth=.16, vertices=40)
    G, st = K.empty("tb", (.86, -.25, -.02)), K.pbr("rls", (.55, .56, .60), .25, 1.)
    V.lathe("t", [(.052, .30), (.075, .32), (.075, 1.9), (.060, 2.08), (.045, 2.08), (.055, 1.9), (.055, .30)], st, G, n=50)
    K.tube("t", [(.080 * math.cos(i * .5), .080 * math.sin(i * .5), 1.45 + .0085 * i) for i in range(70)], .014, st, G)
    K.prim("cylinder", "t", K.pbr("dbl", (.02, .22, .62), .35, coat=.6), G, loc=(0, 0, .16), rot=(0, PI / 2, .3), radius=.075, depth=.62, vertices=30, bevel=.02)
    z = O.ziad((.02, -.15, 0), 0)
    LV = O.Leaves(36, ((-3.4, 3.4), (-1.2, 3), (0, 4)), 4)

    def anim(t, lt, u):
        LV.move(t)
        k, g = ease(seg(lt, .15, .5)), ease(seg(lt, 1.0, 1.5))
        P.rotation_euler.y = -.20 * ease(seg(lt, 1.0, 1.6)) + .02 * math.sin(lt * 6)
        G.scale = (lerp(.02, 1, ease(seg(lt, .35, .8))),) * 3
        G.rotation_euler.z = lt * 1.6
        hands(z, HANG, ((lerp(.36, .60, k), -.30, lerp(1.05, 1.36, k), .1, .7), (lerp(-.36, -.56, g), -.28, lerp(1.05, 1.24, g), .1, .7)), k)
        K.face(z, brows=.7, lids=.03, jaw=T.amp(t, "Z"), yaw=lerp(.4, -.25, g), blink=lt - 1.7)
        S3.wear(z)
        cam((lerp(1.5, -.8, ease(u)), lerp(-4.0, -4.7, u), lerp(.65, 1.5, u)), (.04, .0, lerp(1.22, 1.18, u)), 27, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_core(S, T):
    """The trunk, cut open for us only: the tube turns its way to the first year, and comes back with a striped stick."""
    K.world((.16, .30, .32), .9)
    O.lights(1.25, (0, 0, 1.2))
    K.prim("cube", "fl", K.pbr("flt2", (.05, .15, .15), .25, coat=.5), None, loc=(0, 0, -.05), scale=(14, 8, .05), size=2)
    R = 1.55
    E, m = O.slab(None, R, .60, 15, 5., (-1.0, .55, 1.32), (PI / 2, 0, 0), wob=.05)
    st = K.pbr("rls", (.62, .63, .67), .22, 1.)
    z0, y0 = 1.32, .16
    D = K.empty("dr2", (0, y0, z0))                                                      # the tube lies along x, its mouth at x = 0
    K.prim("cylinder", "d", K.pbr("ste", (.62, .66, .70), .2, 1., alpha=.42), D, loc=(.95, 0, 0), rot=(0, PI / 2, 0), radius=.085, depth=1.9, vertices=50)
    SC = K.empty("sc", (0, 0, 0), D)
    K.tube("d", [(.02 + .008 * i, .092 * math.cos(i * .5), .092 * math.sin(i * .5)) for i in range(60)], .016, st, SC)
    K.prim("cylinder", "d", K.pbr("dbl", (.02, .22, .62), .35, coat=.6), SC, loc=(1.95, 0, 0), radius=.085, depth=1.0, vertices=36, bevel=.03)
    for s in (-1, 1):
        K.prim("uv_sphere", "d", K.pbr("dor", (1, .40, .04), .5), SC, loc=(1.95, 0, .50 * s), scale=(.12, .12, .13))
    CO = striped("co", woods(), 1.45, .062)
    CO.location = (-.95, y0, z0)
    b = O.burghi()
    n = len(T.lines[2]["words"])
    a, c = T.w(2, min(1, n - 1)) - T.w(2) + .1, T.w(2, min(5, n - 1)) - T.w(2)

    def anim(t, lt, u):
        i, o = ease(seg(lt, .15, a + .8)), ease(seg(lt, a + 1.0, a + 1.9))
        x = lerp(lerp(.62, -.98, i), .95, o)
        D.location.x = x
        SC.rotation_euler.x = 9 * i - 5 * o
        CO.location.x = max(-.95, x + .02) if o > 0 else -.95
        CO.location.y = lerp(y0, -.55, ease(seg(lt, c + .2, c + .8)))
        CO.location.z = lerp(z0, 1.05, ease(seg(lt, c + .2, c + .8)))
        CO.rotation_euler.x = lt
        for q in CO.children:
            q.hide_render = o <= 0 and i < 1 and False
        place(b, 2.35 if x > 1.5 else 2.35, -.15, 0, -.85)
        C.act(t, 0, look=(-.8, .3), wide=.9, brow=-.2, tilt=.12 * math.sin(lt * 3), arms=(1.2, 1.2 + .5 * i), blink=lt - 1.6)
        cam((lerp(-1.5, .9, ease(u)), lerp(-3.8, -4.6, u), lerp(1.7, 1.5, u)), (lerp(-.2, .40, ease(u)), .1, lerp(1.28, 1.12, u)), 26, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_mac(S, T):
    """A red checked cloth, a plate, a fork, and four hundred years al dente."""
    autumn(3.)
    TB = K.empty("tb", (0, -.62, 0))
    wh, rd = K.pbr("ckw", (.95, .92, .86), .8), K.pbr("ckr", (.80, .06, .04), .8)
    for i in range(12):
        for j in range(6):
            K.prim("cube", "c", rd if (i + j) % 2 else wh, TB, loc=(-.99 + .18 * i, -.45 + .18 * j, .60), scale=(.09, .09, .012), size=2)
        for k in range(3):
            K.prim("cube", "c", rd if (i + k + 1) % 2 else wh, TB, loc=(-.99 + .18 * i, -.545, .52 - .18 * k), scale=(.09, .012, .09), size=2)
    V.lathe("p", [(0, .0), (.22, .0), (.40, .05), (.41, .07), (.22, .03), (0, .03)], K.pbr("plt", (.96, .97, .98), .12, coat=1.), TB, n=70).location = (0, -.05, .615)
    q, w = random.Random(4), woods()
    for i in range(26):
        s = striped("m", w, q.uniform(.16, .26), .026, TB, i)
        a = q.uniform(0, 6.3)
        rr = q.uniform(0, .15)
        s.location, s.rotation_euler = (rr * math.cos(a) - .08, -.05 + rr * math.sin(a), .67 + .0075 * i), (0, q.uniform(-.35, .35), q.uniform(0, 6.3))
    F, st = K.empty("fk", (0, 0, 0)), K.pbr("rls", (.75, .76, .80), .18, 1.)
    K.tube("f", [(0, 0, -.22), (0, 0, .04)], .012, st, F)
    for i in range(4):
        K.tube("f", [(0, 0, .03), (-.036 + .024 * i, 0, .07), (-.036 + .024 * i, 0, .16)], .006, st, F)
    o = striped("fm", w, .24, .030, F, 77)
    o.location, o.rotation_euler = (-.12, 0, .14), (0, .15, 0)
    b = O.burghi()
    s = V.scarf(bpy.data.objects["b_body"], .29, .05, (.95, .93, .88), "nb", 1.0)
    LV = O.Leaves(36, ((-3.4, 3.4), (-1.2, 3), (0, 4)), 6)
    K.light("AREA", (-1.4, -2.6, 2.4), 45, (1, .85, .65), .8, (0, -.6, .8))

    def anim(t, lt, u):
        LV.move(t)
        k = ease(seg(lt, .05, .5))
        place(b, 0, .28, .0, .10 * math.sin(lt * 3))
        C.act(t, T.amp(t, "B"), look=(.5, lerp(-.5, .3, k)), wide=.9, brow=.5, tilt=.10 * math.sin(lt * 5), arms=(1.25, lerp(1.2, 1.95, k)), blink=lt - 1.0)
        O.hold(F, .20, -.25 * k)
        cam((lerp(-1.0, .5, ease(u)), lerp(-2.7, -3.3, u), lerp(1.75, 1.35, u)), (.05, -.2, lerp(.98, 1.06, u)), 28, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_hurt(S, T):
    """The doctor is listening. The doctor is very worried."""
    autumn(4.)
    trunk((.95, .55, 0), .46, 6., 4.)
    b = O.burghi()
    H, st, bk = bpy.data.objects["b_head"], K.pbr("rls", (.75, .76, .80), .18, 1.), K.pbr("stt", (.04, .30, .34), .4, coat=.5)
    DI = K.empty("di", (0, 0, 0))
    K.prim("cylinder", "d", st, DI, rot=(0, PI / 2, 0), radius=.085, depth=.04, vertices=40, bevel=.012)
    K.prim("cylinder", "d", bk, DI, loc=(-.03, 0, 0), rot=(0, PI / 2, 0), radius=.05, depth=.05, vertices=30, bevel=.01)
    TU = K.tube("tu", [(0, 0, 0)] * 4, .026, K.pbr("sto", (.95, .30, .03), .4, coat=.5))
    W = K.tube("wv", [(0, 0, 0)] * 40, .014, K.pbr("wvv", (.2, 1, .8), .4, emit=(.1, 1, .7), es=1.2))
    LV = O.Leaves(40, ((-3.4, 3.4), (-1.2, 3), (0, 4)), 8)

    def bez(o, P):
        for p, c in zip(o.data.splines[0].bezier_points, P):
            p.co = c
            p.handle_left_type = p.handle_right_type = "AUTO"

    def anim(t, lt, u):
        LV.move(t)
        k = ease(seg(lt, .05, .4))
        place(b, -.18, -.05, 0, .85)
        C.act(t, T.amp(t, "B"), look=(.6, .4), wide=.5, brow=-.9, tilt=.18, nod=.02, arms=(lerp(1.0, 1.55, k), .9), blink=lt - 1.0)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        g = bpy.data.objects["b_hand.-1"].matrix_world.translation
        p = h if h.x > g.x else g
        DI.location = (.36, p.y + .03, p.z + .02)
        e = H.matrix_world.translation
        bez(TU, [DI.location + Vector((-.05, 0, 0)), Vector((.12, p.y - .22, .56)), Vector((-.10, -.52, .85)), Vector((e.x + .10, e.y - .36, e.z - .10))])
        W.location = (.98, -.22, 1.9)
        bez(W, [(-.42 + .84 * i / 39, 0, (.16 * math.exp(-(((i / 39 * 3 - lt * 1.3) % 1) - .5) ** 2 * 160) - .07 * math.exp(-(((i / 39 * 3 - lt * 1.3) % 1) - .62) ** 2 * 200))) for i in range(40)])
        cam((lerp(-1.3, .5, ease(u)), lerp(-3.3, -2.7, u), lerp(1.6, 1.15, u)), (lerp(.25, .22, u), 0, lerp(1.15, 1.20, u)), 27, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_tickle(S, T):
    """It turns out that trees are ticklish."""
    autumn(5.)
    E, ey, m = trunk((.35, 1.0, 0), .62, 6., 2., True)
    D, R = drill()
    D.scale = (1.15,) * 3
    z = O.ziad((-.95, -.25, 0), .55)
    LV = O.Leaves(70, ((-3.4, 3.4), (-1.2, 3), (0, 4.4)), 10, fall=.8)

    def anim(t, lt, u):
        LV.move(t)
        j = math.sin(lt * 17)
        E.rotation_euler = (.006 * j, .012 * math.sin(lt * 8), 0)
        for p, l, q in ey:
            l.scale = (.145, .115, .16)                                                   # eyes squeezed with laughter
            l.location.z = 1.655
            p.location.x = .20 * q + .02 * math.sin(lt * 5)
        m.scale = (.24 + .015 * j, .05, .13 + .03 * abs(j))
        D.location, D.rotation_euler = (.02, .02, 1.02), (0, 0, PI - .35)
        R.rotation_euler.y = -lt * 4
        k = ease(seg(lt, .1, .4))
        hands(z, HANG, ((lerp(.34, .52, k), -.44, 1.05 + .10 * math.sin(lt * 4), .1, .3), (lerp(-.34, -.44, k), -.34, lerp(1.0, 1.36, k), .1, .8)), k)
        K.face(z, brows=.6, lids=.1, jaw=T.amp(t, "Z"), yaw=lerp(-.35, .1, ease(seg(u, .3, .9))), blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(1.5, -.4, ease(u)), lerp(-3.6, -4.1, u), lerp(1.0, 1.5, u)), (-.02, .2, lerp(1.35, 1.28, u)), 27, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_close(S, T):
    """A plaster on the bark. Then the sun starts to hurry, and the tree gets on with its hundred years."""
    K.world((.42, .66, .80), .85)
    L = K.light("SUN", (-4, -5, 8), 3.0, (1, .86, .62), .04, (0, 0, 0))
    K.light("AREA", (3.6, -3.4, 2.4), 60, (.40, .80, .90), 1.6, (0, 0, 1))
    h = O.ground(6., 4., col=(.20, .24, .07), col2=(.34, .28, .07))
    O.forest(18, 44, 7., 17, h)
    TR = [O.tree((0, .6, -.05), 1.0, 7 + i, c) for i, c in enumerate(((.30, .55, .10), (1, .42, .03), (.85, .12, .02)))]
    P = K.empty("pl", (0, 0, 0))
    pk, wh = K.pbr("plp", (.98, .56, .42), .7), K.pbr("cre", (.96, .88, .76), .9)
    for r in (.75, -.75):
        q = K.empty("pq", (0, 0, 0), P)
        q.rotation_euler.y = r
        K.prim("cube", "p", pk, q, scale=(.15, .012, .045), bevel=.02, size=2)
    K.prim("cube", "p", wh, P, loc=(0, -.014, 0), rot=(0, .75, 0), scale=(.05, .012, .045), bevel=.01, size=2)
    z = O.ziad((-1.0, -.2, 0), .55)
    n = len(T.lines[6]["words"])
    a = T.w(6, min(3, n - 1)) - T.w(6) + .2
    bd = K.pbr("brd", (.10, .22, .55), .6)
    BD = []
    for i in range(3):
        e = K.empty("bi", (0, 0, 0))
        K.prim("uv_sphere", "b", bd, e, scale=(.10, .045, .045))
        W = [K.mesh("b", [(-.04, 0, 0), (.05, 0, 0), (.0, s * .24, .02)], [(0, 1, 2)], bd, e, smooth=False) for s in (-1, 1)]
        BD.append((e, W))

    def anim(t, lt, u):
        g = seg(lt, a, max(a + .8, S["d"] if "d" in S else a + 1.8)) if isinstance(S, dict) else seg(u, .45, 1)
        g = ease(g)
        s = lerp(1.0, 1.55, g)
        i = 0 if g < .02 else int(g * 5.99) % 3
        for j, E in enumerate(TR):
            E.scale = (s, s, s * 1.05)
            E.location.z = -.05 if j == i else -60
        an = lerp(-.5, 9.5, g)
        L.rotation_euler = (.75, .5 * math.sin(an), an)
        k = ease(seg(lt, .05, .35)) * (1 - ease(seg(lt, a - .1, a + .3)))
        P.location = (-.02 * s, .6 - .235 * s - .03, 1.12 * s)
        P.scale = (lerp(1.8, 1.0, ease(seg(lt, .1, .4))) * s,) * 3
        P.location.y -= .6 * (1 - ease(seg(lt, .1, .4)))
        hands(z, HANG, ((lerp(.34, .56, k), lerp(-.32, -.56, k), lerp(1.05, 1.18, k), .1, .8), (-.38, -.30, 1.08, .1, .6)), ease(seg(lt, .02, .3)))
        K.face(z, brows=.5, lids=.05, jaw=T.amp(t, "Z"), yaw=lerp(-.05, .3, g), pitch=-.25 * g, blink=lt - 1.6)
        S3.wear(z)
        for j, (e, W) in enumerate(BD):
            e.location = (-3.5 + 8.0 * ((lt * .30 + j * .33) % 1), .1 + .6 * j, 2.9 + .35 * j + .1 * math.sin(lt * 5 + j))
            for q, w in zip((-1, 1), W):
                w.rotation_euler.x = q * .9 * math.sin(lt * 16 + j)
        q = ease(u)
        cam((lerp(.7, -1.6, q), lerp(-3.2, -6.0, q), lerp(1.2, 1.5, q)), (lerp(-.15, -.05, q), .3, lerp(1.30, 1.95, q)), lerp(27, 25, q), roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_me(S, T):
    """Chest out, chin up, handle first."""
    autumn(7.)
    b = O.burghi()
    D, R = drill()
    D.scale = (1.1,) * 3
    LV = O.Leaves(46, ((-3.4, 3.4), (-1.2, 3), (0, 4)), 12)

    def anim(t, lt, u):
        LV.move(t)
        h = abs(math.sin(lt * 5.5))
        place(b, 0, .05, .13 * h, .22 * math.sin(lt * 2.75))
        C.act(t, T.amp(t, "B"), look=(0, .1), wide=1, brow=.5, tilt=.10 * math.sin(lt * 5.5), nod=-.10, arms=(2.05 + .2 * h, 1.35), blink=lt - 1.5)
        O.hold(D, .10, .15)
        D.rotation_euler = (.5, .2, .6 + .2 * math.sin(lt * 4))
        R.rotation_euler.y = lt * 3
        cam((lerp(-.9, .7, ease(u)), lerp(-2.4, -3.1, u), lerp(.55, 1.0, u)), (0, 0, lerp(1.12, 1.20, u)), 27, roll=lerp(.12, -.07, u))
        return {}
    return anim


def s_metal(S, T):
    """Knock, knock. Nobody inside but a spring."""
    autumn(8.)
    z, b = O.ziad((-.52, -.05, 0), .85), O.burghi()
    LV = O.Leaves(36, ((-3.4, 3.4), (-1.2, 3), (0, 4)), 14)
    rg = K.pbr("rng", (1, .85, .4), .3, emit=(1, .7, .2), es=1.0)
    RG = [K.prim("torus", "rg", rg, None, rot=(PI / 2, 0, 0), major_radius=.16, minor_radius=.008, major_segments=50) for _ in range(2)]

    def anim(t, lt, u):
        LV.move(t)
        k = max(math.exp(-abs(lt - .35) * 16), math.exp(-abs(lt - .62) * 16))
        place(b, .55, -.10, 0, -.5 + .06 * k)
        C.act(t, 0, look=(-.6, -.3 + .6 * k), wide=.7, brow=-.5, tilt=.05 + .08 * k, arms=(.7, .7), blink=lt - 1.1)
        for o, s in zip(RG, (.35, .62)):
            q = seg(lt, s, s + .5)
            o.hide_render = not 0 < q < 1
            o.location, o.scale = (.36, -.42, .80), (.4 + 2.0 * q,) * 2 + (1 - q,)
        hands(z, HANG, ((lerp(.46, .52, k), lerp(-.52, -.58, k), 1.0 + .05 * k, .2, .1), (-.30, -.26, 1.0, .1, .5)), ease(seg(lt, .0, .22)))
        K.face(z, brows=-.1, lids=.28, jaw=T.amp(t, "Z"), yaw=-.45, blink=lt - .9)
        S3.wear(z)
        cam((lerp(1.0, -.3, ease(u)), lerp(-3.3, -2.9, u), lerp(1.0, 1.35, u)), (0, 0, lerp(1.15, 1.22, u)), 27, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_self(S, T):
    """He does it himself. The drill turns; so do his eyes. Then something very long and very striped comes out."""
    autumn(9.)
    b = O.burghi()
    B = bpy.data.objects["b_body"]
    D, R = drill(B)
    D.scale = (1.0,) * 3
    tl, ru, yl = K.pbr("tlp", (.02, .42, .42), .3, coat=.7), K.pbr("rst", (.50, .16, .03), .95, bump=.8, bscale=20), K.pbr("ylp", (1, .62, .08), .4, coat=.5)
    ST = striped("sm", [tl, yl, ru, yl], 1.7, .046, B, 6)
    q = random.Random(7)
    ch = [K.prim("ico_sphere", "ch", [tl, ru, yl][i % 3], None, scale=(1, .6, .4), subdivisions=2, radius=q.uniform(.015, .035)) for i in range(26)]
    R0 = [[q.random() for _ in range(3)] for _ in ch]
    LV = O.Leaves(40, ((-3.4, 3.4), (-1.2, 3), (0, 4)), 16)
    z = O.ziad((-1.25, .45, 0), .7)

    def anim(t, lt, u):
        LV.move(t)
        dr, pl = seg(u, .02, .55), ease(seg(u, .60, .92))
        w = 13 * lt
        sh = .025 * math.sin(lt * 60) * (dr < 1)
        place(b, .12 + sh, -.05, 0, -.10 + .03 * math.sin(lt * 47) * (dr < 1))
        C.act(t, 0, look=(math.cos(w), math.sin(w)) if dr < 1 else (.8, -.2), wide=1, brow=-.6 if dr < 1 else .8, tilt=.12 * math.sin(w * .5) * (dr < 1), arms=(1.45, 1.5), blink=9, shake=.8 * (dr < 1))
        D.location = (lerp(-1.18, -.80, dr), -.06, .04)
        D.rotation_euler = (0, 0, PI / 2)
        R.rotation_euler.y = lt * 14 * (dr < 1)
        D.scale = (lerp(1, .001, seg(u, .57, .62)),) * 3
        ST.location, ST.rotation_euler = (lerp(-1.45, .24, pl), -.05, .05), (lt * 2, 0, 0)
        ST.scale = (1, 1, 1) if pl > 0 else (.001,) * 3
        for c in ST.children:
            c.hide_render = ST.location.x + c.location.x < .20
        for o, r in zip(ch, R0):
            k = (lt * 1.8 + r[0]) % 1
            o.location = (-.18 - .9 * r[1] * k, -.12 - .5 * r[2] * k, .74 + .75 * k - 1.3 * k * k)
            o.rotation_euler = (9 * k, 7 * k, 0)
            o.hide_render = dr >= 1 or dr <= .1
        g = ease(seg(lt, .2, .7))
        hands(z, HANG, ((lerp(.32, .20, g), -.30, lerp(1.0, 1.50, g), .1, .5), (lerp(-.32, -.16, g), -.28, lerp(1.0, 1.52, g), .1, .5)), g)
        K.face(z, brows=.9, lids=0, jaw=.35 * g, yaw=.1, blink=9)
        S3.wear(z)
        q_ = ease(u)
        cam((lerp(-.6, 1.1, q_), lerp(-2.7, -4.0, q_), lerp(.95, 1.15, q_)), (lerp(.05, .55, q_), 0, lerp(.98, 1.10, q_)), 27, roll=.02 * math.sin(lt * 40) * (dr < 1) + lerp(-.05, .06, u))
        return {}
    return anim


def corn(par, loc, s=1., seed=1):
    q = random.Random(seed)
    m = [K.pbr("pop%d" % i, c, .8, sss=.3) for i, c in enumerate(((1, .95, .82), (1, .82, .42)))]
    E = K.empty("pc", loc, par)
    for i in range(6):
        a = i * 1.05
        r = .5 if i else 0
        K.prim("ico_sphere", "p", m[i % 3 == 1], E, loc=(s * .045 * r * math.cos(a) * 1.6, s * .045 * r * math.sin(a) * 1.6, s * .03 * (i == 0)), subdivisions=2, radius=s * q.uniform(.026, .040))
    return E


def s_read(S, T):
    """The laboratory report. Layer one: paint. Layer two: rust. Layer three needs a sit-down."""
    autumn(10.)
    z = O.ziad((0, .28, 0), 0)
    tl, ru, yl = K.pbr("tlp", (.02, .42, .42), .3, coat=.7), K.pbr("rst", (.50, .16, .03), .95, bump=.8, bscale=20), K.pbr("cre", (.96, .88, .76), .9)
    wd = K.pbr("lab", (.34, .17, .07), .55, coat=.25, bump=.4, bscale=10, col2=(.26, .12, .05), cscale=2.4)
    K.prim("cube", "tb", wd, None, loc=(0, -.42, .98), scale=(1.45, .40, .035), bevel=.02, size=2)      # a laboratory bench in front of him
    for k in range(9):
        K.prim("cube", "tb", wd, None, loc=(-1.24 + .31 * k, -.42, .47), scale=(.148, .34, .47), bevel=.012, size=2)
    tr = K.pbr("trw", (.62, .40, .18), .6, coat=.2, bump=.3, bscale=14)
    for x, y, a, b in ((-.47, -.60, .66, .015), (-.47, -.24, .66, .015), (.63, -.70, .44, .015), (.63, -.14, .44, .015), (-1.12, -.42, .015, .19), (1.06, -.42, .015, .29), (.20, -.65, .015, .06), (.20, -.19, .015, .06)):
        K.prim("cube", "tr", tr, None, loc=(x, y, 1.05), scale=(a, b, .045), bevel=.006, size=2)       # a tray: the stick on the left, a box of popcorn on the right
    E = K.empty("st", (0, -.42, 1.095))
    PC = K.empty("pc", (0, -.42, 1.05))
    q, X = random.Random(3), -1.05
    for i, (m, w) in enumerate(((tl, .28), (yl, .03), (tl, .30), (yl, .03), (ru, .26), (yl, .03), (ru, .32), (yl, .03))):
        K.prim("cylinder", "s", m, E, loc=(X + w / 2, 0, 0), rot=(0, PI / 2, 0), radius=.075, depth=w, vertices=44, bevel=.004)
        X += w
    for i in range(64):
        r, a = q.random() ** .5, q.uniform(0, 6.3)
        corn(PC, (.63 + .37 * r * math.cos(a), .22 * r * math.sin(a), .03 + .13 * (1 - r) * q.random()), 1.15, i)
    G = O.glass(None, .16)
    n = len(T.lines[9]["words"])
    W = [T.w(9, min(i, n - 1)) - T.w(9) + .3 for i in range(3)]
    LV = O.Leaves(36, ((-3.4, 3.4), (.6, 3), (0, 4)), 18)
    K.light("AREA", (-1.0, -3.2, 2.2), 45, (1, .88, .70), .8, (0, -.4, 1.1))

    def anim(t, lt, u):
        LV.move(t)
        x = lerp(lerp(-.72, -.10, ease(seg(lt, W[1] - .3, W[1]))), .62, ease(seg(lt, W[2] - .3, W[2])))
        E.rotation_euler.x = .25 * lt
        z.location.x = x - .28                                      # he walks along the bench with his glass
        G.location, G.rotation_euler = (x, -.50, 1.25), (2.21, 0, 0)
        g = ease(seg(lt, W[2] - .1, W[2] + .15))
        hands(z, HANG, ((.28, -.36, 1.28, .1, .4), (-.30, -.34, 1.08, .1, .3)), ease(seg(lt, 0, .15)))
        K.face(z, brows=lerp(.1, 1, g), lids=lerp(.18, 0, g), jaw=max(T.amp(t, "Z"), .25 * g), yaw=.30, pitch=lerp(.16, -.02, g), blink=lt - .9)
        S3.wear(z)
        cam((lerp(-1.1, .45, ease(seg(lt, .3, W[2]))), lerp(-2.7, -2.5, u), lerp(1.55, 1.40, u)), (lerp(-.25, .22, ease(seg(lt, .3, W[2]))), 0, lerp(1.25, 1.32, u)), 27, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_film(S, T):
    """A velvet seat in the middle of the forest, two-coloured glasses, and the light of a film only he can see."""
    K.world((.05, .08, .16), 1.)
    h = O.ground(11., 4., col=(.10, .06, .06), col2=(.18, .08, .05))
    O.forest(20, 77, 5., 15, h)
    O.litter(700, ((-5, 5), (-2, 5)), h, 9)
    FL = K.light("AREA", (.6, -3.4, 1.7), 120, (.5, .75, 1), 1.2, (0, 0, .9))
    K.light("AREA", (-3.4, 1.8, 3.0), 150, (1, .45, .20), 1.2, (0, 0, .9))
    K.light("AREA", (3.4, 1.6, 2.6), 90, (.25, .60, 1), 1.2, (0, 0, .9))
    ve, go = K.pbr("vlv", (.60, .02, .04), .8, sss=.1, bump=.2, bscale=60), K.pbr("gol", (1, .66, .22), .22, 1.)
    for x in (-1.25, 0, 1.25):
        K.prim("cube", "se", ve, None, loc=(x, .55, .85), scale=(.52, .12, .62), bevel=.11, size=2)
        K.prim("cube", "se", ve, None, loc=(x, .20, .18), scale=(.50, .34, .14), bevel=.08, size=2)
        for s in (-.60, .60):
            K.prim("cube", "se", go, None, loc=(x + s, .20, .42), scale=(.05, .36, .05), bevel=.03, size=2)
    b = O.burghi()
    H = bpy.data.objects["b_head"]
    fr = K.pbr("cre", (.96, .94, .90), .8)
    GL = K.empty("gl", (0, -.345, .165), H)
    K.prim("cube", "g", fr, GL, scale=(.30, .010, .105), bevel=.02, size=2)
    for s, c in ((-1, (.95, .04, .04)), (1, (.02, .25, .95))):
        K.prim("cube", "g", K.pbr("g3d%d" % s, c, .08, coat=1., emit=c, es=.25), GL, loc=(.145 * s, -.012, 0), scale=(.115, .008, .075), bevel=.015, size=2)
        K.prim("cube", "g", fr, GL, loc=(.30 * s, .14, .02), scale=(.008, .15, .02), size=2)
    BK = K.empty("bk", (0, 0, 0))
    wh, rd = K.pbr("bkw", (.96, .94, .90), .7), K.pbr("bkr", (.85, .05, .04), .7)
    for i in range(16):
        a, a2 = 2 * PI * i / 16, 2 * PI * (i + 1) / 16
        K.mesh("k", [(.12 * math.cos(a), .12 * math.sin(a), -.16), (.12 * math.cos(a2), .12 * math.sin(a2), -.16), (.17 * math.cos(a2), .17 * math.sin(a2), .14), (.17 * math.cos(a), .17 * math.sin(a), .14)], [(0, 1, 2, 3)], rd if i % 2 else wh, BK, smooth=False)
    q = random.Random(2)
    for i in range(40):
        a, r = q.uniform(0, 6.3), .14 * math.sqrt(q.random())
        corn(BK, (r * math.cos(a), r * math.sin(a), .15 + .07 * q.random()), 1.1, i)
    P = [(corn(None, (0, 0, 0), 1.2, 60 + i), i / 5) for i in range(5)]

    def anim(t, lt, u):
        FL.data.energy = 120 * (.72 + .28 * math.sin(lt * 9) * math.sin(lt * 5.3))
        FL.data.color = (.6 + .3 * math.sin(lt * 3), .75, 1 - .25 * math.sin(lt * 2.2))
        place(b, 0, .02, .20, .04 * math.sin(lt * 2))
        C.act(t, T.amp(t, "B"), look=(0, .3), wide=.3, brow=.9, tilt=.14, nod=-.05, arms=(1.25, 1.7), blink=9)
        O.hold(BK, .12, 0, 1)
        o = bpy.data.objects["b_hand.-1"].matrix_world.translation
        m = H.matrix_world.translation + Vector((0, -.34, -.16))
        for E, s in P:
            k = (lt * 1.1 + s) % 1
            E.location = o.lerp(m, k) + Vector((0, -.12 * math.sin(PI * k), .28 * math.sin(PI * k)))
            E.hide_viewport = E.hide_render = False
            E.scale = (1 if k < .95 else .01,) * 3
        cam((lerp(1.3, -.4, ease(u)), lerp(-2.9, -3.7, u), lerp(1.0, 1.4, u)), (0, .1, lerp(1.18, 1.10, u)), 27, roll=lerp(.09, -.04, u))
        return {}
    return anim
