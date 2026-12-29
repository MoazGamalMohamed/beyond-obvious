"""FILM 7, scene 9: a kitchen above the clouds. The Sun cooks, the air is the pan, and the tree eats without telling anybody.

Lines: 0 B and who cooked it? | 1 Z our Sun. a storm, many times stronger than the storm of the telegrams | 2 Z it threw particles. they hit the air. and heavy carbon was made | 3 B so those are the spices! | 4 Z and a tree builds its wood out of air | 5 B out of air?! I thought it ate soil! |
6 Z so the storm went into the ring of that year | 7 B it hid the storm... in its belly! | 8 Z for more than a thousand years. and it told nobody | 9 B because nobody asked it!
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
    from f702_drill import alp
    from f703_rings import Snow
    from f704_drillme import autumn, trunk
    from f705_chain import Eyes
    from f708_strange import ICE, atom, cedars, drift, sway
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    ICE = (.5, .8, 1)
PI = math.pi
FULL = ("s_hit",)
SOURCES = [(1, 2, "University of Leeds"), (4, 4, "UCAR")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_smell)), dict(t0=w(1) - .3, f=live(s_sun)), dict(t0=w(2) - .3, f=live(s_hit)), dict(t0=w(3) - .3, f=live(s_spice)), dict(t0=w(4) - .3, f=live(s_build)), dict(t0=w(5) - .3, f=live(s_soil)),
            dict(t0=w(6) - .3, f=live(s_slide)), dict(t0=w(7) - .3, f=live(s_belly)), dict(t0=w(8) - .3, f=live(s_quiet)), dict(t0=w(9) - .3, f=live(s_ask))]


def cloudsea(seed=1, k=1., y=(1.2, 15), warm=1.):
    """Above the clouds at sunset: pink cushions to the horizon, a violet ceiling. Returns the clouds."""
    K.world((.07, .30, .38), .9 * k)
    K.light("SUN", (-6, 7, 2.6), 3.2 * k * warm, (1, .52, .26), .05, (0, 0, 0))
    K.light("AREA", (-3.4, -3.6, 3.2), 150 * k, (1, .74, .50), 1.2, (0, 0, 1))
    K.light("AREA", (3.6, -2.6, 2.6), 90 * k, (.40, .60, 1), 1.5, (0, 0, 1))
    q = random.Random(seed)
    m = [K.pbr("cls%d" % i, c, 1., sss=.5, emit=c, es=.10) for i, c in enumerate(((1, .84, .55), (.98, .70, .36), (1, .92, .74)))]
    CL = []
    for i in range(64):
        yy = lerp(y[0], y[1], (i / 64) ** 1.3)
        x = q.uniform(-1, 1) * (3.5 + yy * .9)
        E = K.empty("cl", (x, yy, -.35 - .02 * yy))
        for j in range(4):
            K.prim("ico_sphere", "cb", m[(i + j) % 3], E, loc=(.62 * (j - 1.5), q.uniform(-.3, .3), .16 * math.sin(j * 1.4)), scale=(1.1, .9, .62), subdivisions=4, radius=q.uniform(.55, .85) * (1 + .04 * yy))
        CL.append((E, x, q.uniform(0, 6)))
    for i in range(18):                                                                  # the floor in front, softer
        K.prim("ico_sphere", "cb", m[i % 3], None, loc=(-4.2 + .5 * i, q.uniform(-1.2, .9), -.60), scale=(1.4, 1.2, .62), subdivisions=5, radius=q.uniform(.75, .95))
    return CL


def bob(CL, t):
    for E, x, p in CL:
        E.location.x = x + .10 * math.sin(t * .4 + p)


def toque(par, z=.30, s=1.):
    """A chef's hat that has risen like a cake."""
    E = K.empty("tq", (0, .02, z), par)
    E.scale = (s,) * 3
    m = K.pbr("tqm", (.97, .96, .93), .85, sss=.2)
    V.lathe("t", [(.250, 0), (.255, .15), (.245, .16)], m, E, n=60)
    V.lathe("t", [(.24, .14), (.33, .22), (.345, .32), (.28, .40), (.14, .42), (0, .41)], m, E, n=72, wave=.06, k=11)
    return E


def pot(loc=(0, 0, 0), s=1.):
    """A copper cauldron big enough for a storm. Returns (E, soup)."""
    E = K.empty("pt", loc)
    E.scale = (s,) * 3
    co, go = K.pbr("cop", (.95, .42, .20), .20, 1., bump=.12, bscale=14), K.pbr("gol", (1, .66, .22), .22, 1.)
    V.lathe("p", [(0, .02), (.34, .03), (.52, .18), (.60, .44), (.56, .72), (.60, .78), (.63, .78), (.59, .72), (.63, .44), (.55, .15), (.36, -.01), (0, -.02)], co, E, n=90)
    K.prim("torus", "p", go, E, loc=(0, 0, .78), major_radius=.615, minor_radius=.028, major_segments=90)
    for q in (-1, 1):
        K.prim("torus", "p", go, E, loc=(.68 * q, 0, .58), rot=(0, PI / 2, 0), major_radius=.10, minor_radius=.020, major_segments=36)
    sp = K.pbr("sup2", ICE, .1, coat=1., emit=ICE, es=.9)
    n = 40
    S_ = K.mesh("sp", [(0, 0, .64)] * (n * 12 + 1), [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(11) for j in range(n)], sp, E)
    return E, S_


def boil(S_, t, z=.64, r=.56, n=40):
    for i in range(12):
        for j in range(n):
            a, rr = 2 * PI * j / n, r * (i / 11) + .001
            x, y = rr * math.cos(a), rr * math.sin(a)
            S_.data.vertices[i * n + j].co = (x, y, z + (.035 * math.sin(x * 14 + t * 6) * math.cos(y * 12 - t * 5) + .03 * math.sin(rr * 18 - t * 8)) * (1 - (i / 11) ** 4))
    S_.data.vertices[12 * n].co = (0, 0, z)
    S_.data.update()


def bubbles(n=26, col=ICE, es=.6, seed=2, r=(.02, .06)):
    q = random.Random(seed)
    m = K.pbr("bb%.2f" % col[0], col, .1, coat=1., alpha=.6, emit=col, es=es)
    return [(K.prim("ico_sphere", "bb", m, None, subdivisions=4, radius=q.uniform(*r)), [q.random() for _ in range(4)]) for _ in range(n)]


def s_smell(S, T):
    """Something has been cooked up here. He follows it with the only nose he has: none."""
    CL = cloudsea(1)
    E, SP = pot((.62, .05, .02), 1.0)
    b = O.burghi()
    B_ = bubbles(26, seed=3)
    L = K.light("AREA", (.62, -.05, .95), 26, ICE, .5, (.62, 0, 3))

    def anim(t, lt, u):
        bob(CL, t)
        boil(SP, t)
        for o, r in B_:
            k = (lt * (.45 + .3 * r[0]) + r[1]) % 1
            a = r[2] * 6.3 + 2 * k
            o.location = (.62 + (.40 * r[3] + .15 * k) * math.cos(a), .05 + .40 * r[3] * math.sin(a), .72 + 1.35 * k)
            o.scale = (math.sin(PI * min(1, k * 1.05)) + .02,) * 3
        k = ease(seg(lt, .1, .6))
        place(b, lerp(-1.25, -.55, k), -.15, .05, .75)
        C.act(t, T.amp(t, "B"), look=(.6, .0), wide=.3, brow=.6, tilt=.16 * math.sin(lt * 3), nod=lerp(-.05, .12, k), arms=(1.2, 1.2), blink=lt - .9)
        cam((lerp(-1.9, .5, ease(u)), lerp(-3.3, -4.0, u), lerp(.9, 1.6, u)), (.05, 0, lerp(1.05, 1.10, u)), 27, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_sun(S, T):
    """The chef: three metres across, a hat like a cake, and a temper."""
    CL = cloudsea(2, .9)
    SN = K.empty("sn", (.75, 2.2, 1.75))
    a, c = K.pbr("sna", (1, .50, .05), .7, bump=.7, bscale=5, emit=(1, .36, .03), es=.85), K.pbr("snb", (1, .74, .16), .6, emit=(1, .56, .08), es=1.0)
    o = K.prim("ico_sphere", "s", a, SN, subdivisions=6, radius=1.25)
    for v in o.data.vertices:
        v.co *= 1 + .05 * K.fbm(v.co.x * 2.2, v.co.y * 2.2, v.co.z * 2.2, 4)
    FL = []
    for i in range(18):
        e = K.empty("fl", (0, 0, 0), SN)
        e.rotation_euler.y = 2 * PI * i / 18
        K.tube("f", [(0, .1, 1.12), (.10, .1, 1.42), (-.04, .1, 1.70), (.10, .1, 1.98)], .17, c, e, [1.3, .9, .5, .06])
        FL.append((e, i))
    y = Eyes(SN, (0, -1.16, .22), .27, 1.12, (.95, .42, .04))
    M = K.prim("uv_sphere", "s", K.pbr("mth", (.16, .03, .02), .6), SN, loc=(0, -1.18, -.42), scale=(.30, .10, .16))
    for q in (-1, 1):
        K.tube("s", [(q * .06, -1.27, -.17), (q * .26, -1.26, -.13), (q * .46, -1.18, -.25)], .075, K.pbr("mst7", (.50, .13, .02), .8, bump=.6, bscale=20), SN, [.9, 1, .2])
    toque(SN, .98, 3.0)
    q = random.Random(4)
    pm = K.pbr("ppr", (1, .85, .35), .3, emit=(1, .70, .18), es=1.6)
    PP = [(K.prim("ico_sphere", "pp", pm, None, subdivisions=2, radius=q.uniform(.02, .045)), [q.random() for _ in range(4)]) for _ in range(90)]
    ML = K.empty("ml", (0, 0, 0))                                                        # a squat tin shaker: green tin, steel lid full of holes
    wd, st = K.pbr("trs", (.05, .30, .16), .35, coat=.6), K.pbr("mls", (.75, .72, .62), .25, metal=1)
    V.lathe("m", [(0, -.24), (.20, -.24), (.21, -.22), (.21, .10), (.20, .12), (0, .12)], wd, ML, n=50)
    V.lathe("m", [(.225, .06), (.225, .17), (.19, .22), (.10, .245), (0, .25)], st, ML, n=50)
    for h in range(7):
        r_, a_ = (0, 0) if h == 0 else (.10, h * PI / 3)
        K.prim("uv_sphere", "m", K.pbr("mlh", (.02, .02, .02), .9), ML, loc=(r_ * math.cos(a_), r_ * math.sin(a_), .247), scale=(.022, .022, .008))
    ML.scale = (1.7,) * 3
    z = O.ziad((-1.30, -.40, .05), .5)
    a0 = T.w(1, min(2, len(T.lines[1]["words"]) - 1)) - T.w(1)

    def anim(t, lt, u):
        bob(CL, t)
        for e, i in FL:
            s = 1 + .16 * math.sin(lt * 5 + i * 2.1)
            e.scale = (1, 1, s)
            e.rotation_euler.y = 2 * PI * i / 18 + .10 * lt
        sh = .05 * math.sin(lt * 21) * seg(lt, a0, a0 + .5)
        SN.location = (.95 + sh, 2.2, 1.75 + .05 * math.sin(lt * 2))
        SN.rotation_euler.y = .06 * math.sin(lt * 2.4)
        y.look(-.4, -.4, .15)
        M.scale = (.30, .10, .10 + .10 * abs(math.sin(lt * 5)))
        ML.location, ML.rotation_euler = (-.62 + sh * 2, .95, 2.75 + sh), (PI - .5, .55, lt * 5)
        for p, r in PP:
            k = (lt * (.7 + .5 * r[0]) + r[1]) % 1
            p.location = (-.35 + 1.6 * (r[2] - .5) * k + sh, .65 - .5 * r[3] * k, 2.30 - 2.5 * k * k)
            p.hide_render = lt < a0
        k = ease(seg(lt, .1, .5))
        hands(z, HANG, ((lerp(.36, .52, k), -.32, lerp(1.05, 1.44, k), .1, .8), (-.36, -.32, 1.08, .1, .6)), k)
        K.face(z, brows=.7, lids=.03, jaw=T.amp(t, "Z"), yaw=lerp(-.1, .45, .5 + .5 * math.sin(lt * 1.2)), pitch=-.08, blink=lt - 1.6)
        S3.wear(z)
        cam((lerp(-1.9, .3, ease(u)), lerp(-4.0, -5.4, u), lerp(.8, 1.5, u)), (lerp(-.1, .15, u), .4, lerp(1.55, 1.70, u)), 25, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_hit(S, T):
    """Peppercorns at half the speed of light, a floor of blue balls, and one in twenty of them wakes up heavy."""
    K.world((.05, .06, .20), 1.)
    K.light("AREA", (-4, -4, 5), 320, (1, .66, .34), 1.5, (0, 0, .5))
    K.light("AREA", (4, -2, 3), 150, (.40, .60, 1), 1.6, (0, 0, .5))
    K.light("AREA", (0, 5, 3), 260, (.85, .30, .75), 2., (0, 0, .5))
    q = random.Random(6)
    am = [K.pbr("air%d" % i, c, .25, coat=.8, sss=.2) for i, c in enumerate(((.16, .24, .70), (.22, .32, .82), (.12, .18, .56)))]
    N_ = []
    for i in range(15):
        for j in range(9):
            x, y = (i - 7) * .46 + .23 * (j % 2), -.75 + .42 * j
            o = K.prim("ico_sphere", "ai", am[(i * 3 + j) % 3], None, loc=(x, y, .20), subdivisions=4, radius=.20)
            N_.append((o, x, y, q.random()))
    HV = [atom(.27, ICE, .55, True, None, 20 + i, 14) for i in range(4)]
    P0 = [(-1.05, -.33, 1.0), (.95, .09, 1.55), (-.15, .51, 2.05), (1.60, -.33, 2.5)]
    pm = K.pbr("ppr", (1, .85, .35), .3, emit=(1, .70, .18), es=1.6)
    BO = []
    for i in range(34):
        r = [q.random() for _ in range(4)]
        e = K.empty("bo", (0, 0, 0))
        K.prim("ico_sphere", "b", pm, e, subdivisions=3, radius=.050)
        K.prim("cone", "b", pm, e, loc=(0, 0, .30), radius1=.040, radius2=.001, depth=.55, vertices=12)
        BO.append((e, r))
    e2 = T.we(2) - T.w(2)
    tt = [lerp(.8, max(1.5, e2 - .5), i / 3) for i in range(4)]
    z = O.ziad((-.10, 1.0, .02), 0)

    def anim(t, lt, u):
        for o, x, y, r in N_:
            d = 0
            for (hx, hy, _), s in zip(P0, tt):
                if lt > s:
                    R = math.hypot(x - hx, y - hy)
                    d += .16 * math.exp(-(lt - s) * 3) * math.sin(R * 6 - (lt - s) * 14) * math.exp(-R * .7) * (R < (lt - s) * 4)
            o.location.z = .20 + .02 * math.sin(lt * 3 + r * 9) + d
        for (E, y), (x, yy, _), s in zip(HV, P0, tt):
            g = lt - s
            k = ease(seg(g, 0, .22))
            E.scale = (max(.001, k),) * 3
            E.location = (x, yy, .30 + (1.5 * g - 2.4 * g * g if 0 < g < .62 else 0) + .1 * k)
            y.look(0, .2, 0 if g < .8 else .1)
        for i, (e, r) in enumerate(BO):
            if i < 4:
                x, y, _ = P0[i]
                s = tt[i]
                k = seg(lt, s - .35, s)
                e.location = (x + 1.4 * (1 - k), y, .45 + 3.6 * (1 - k))
                e.hide_render = lt > s or k <= 0
                e.rotation_euler = (0, .37, 0)
            else:
                k = (lt * (1.1 + .5 * r[0]) + r[1]) % 1
                e.location = (lerp(-3.2, 3.2, r[2]) + 1.4 * (1 - k), lerp(-.4, 2.4, r[3]), .42 + 3.8 * (1 - k))
                e.rotation_euler = (0, .37, 0)
                e.hide_render = lt < .15
        k = ease(seg(lt, .1, .4))
        hands(z, HANG, ((lerp(.36, .60, k), -.30, lerp(1.05, 1.36, k), .1, .8), (lerp(-.36, -.60, k), -.30, lerp(1.05, 1.36, k), .1, .8)), k)
        K.face(z, brows=.6, lids=.04, jaw=T.amp(t, "Z"), yaw=.3 * math.sin(lt * 1.6), pitch=.05, blink=lt - 2.)
        S3.wear(z)
        cam((lerp(1.9, -.7, ease(u)), lerp(-3.8, -4.4, u), lerp(1.1, 2.3, u)), (0, .3, lerp(1.05, .92, u)), 27, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_spice(S, T):
    """Two shakers, one apron of cloud, and the wrist of a professional."""
    CL = cloudsea(4)
    b = O.burghi()
    for o in bpy.data.objects["stk"].children_recursive:
        o.hide_render = True
    toque(bpy.data.objects["b_head"], .30, 1.0)
    st = K.pbr("rls", (.75, .76, .80), .18, 1.)
    SH = []
    for q in (-1, 1):
        E = K.empty("sk", (0, 0, 0))
        V.lathe("s", [(0, -.14), (.075, -.14), (.085, .06), (.07, .10)], K.pbr("skg", (.70, .92, 1), .03, coat=1., alpha=.35), E, n=40)
        K.prim("cylinder", "s", K.pbr("sup2", ICE, .1, coat=1., emit=ICE, es=.9), E, loc=(0, 0, -.05), radius=.066, depth=.15, vertices=36)
        V.lathe("s", [(.088, .06), (.088, .13), (.05, .17), (0, .18)], st, E, n=40)
        SH.append((E, q))
    q = random.Random(4)
    m = K.pbr("spk", ICE, .3, emit=ICE, es=1.6)
    PP = [(K.prim("ico_sphere", "pp", m, None, subdivisions=2, radius=q.uniform(.010, .026)), [q.random() for _ in range(4)], i % 2) for i in range(120)]

    def anim(t, lt, u):
        bob(CL, t)
        w = math.sin(lt * 15)
        place(b, .04 * w, -.10, .05 + .06 * abs(math.sin(lt * 7.5)), .25 * math.sin(lt * 3.7))
        C.act(t, T.amp(t, "B"), look=(.5 * math.sin(lt * 3.7), .1), wide=.4, brow=.8, tilt=.12 * w * .6, arms=(1.95 + .22 * w, 1.95 - .22 * w), blink=lt - 1.0)
        bpy.context.view_layer.update()
        P = {s: bpy.data.objects["b_hand.%d" % s].matrix_world.translation.copy() for s in (1, -1)}
        for E, s in SH:
            E.location, E.rotation_euler = P[s] + Vector((0, -.05, .02)), (0, PI - .5 * s + .25 * w, 0)
        for o, r, i in PP:
            k = (lt * (.9 + .4 * r[0]) + r[1]) % 1
            p = P[1 if i else -1]
            o.location = (p.x + (r[2] - .5) * .9 * k, p.y - .05 - .3 * r[3] * k, p.z - .16 - 1.5 * k * k)
        cam((lerp(1.1, -.6, ease(u)), lerp(-2.7, -3.1, u), lerp(.65, 1.15, u)), (0, 0, lerp(1.12, 1.18, u)), 27, roll=lerp(-.11, .07, u))
        return {}
    return anim


def s_build(S, T):
    """He opens an empty hand. Out of nothing, out of breath, bubble after bubble, a tree puts itself together."""
    alp(5.)
    q = random.Random(7)
    bw = [K.pbr("bwd%d" % i, c, .6, sss=.1, bump=.3, bscale=9) for i, c in enumerate(((.62, .30, .10), (.48, .20, .07), (.74, .40, .15)))]
    gn = [K.pbr("bgn%d" % i, c, .7, sss=.2, bump=.4, bscale=12) for i, c in enumerate(((.14, .46, .10), (.22, .56, .12), (.10, .36, .10)))]
    ai = K.pbr("bba", (.80, .95, 1), .03, coat=1., alpha=.22)
    BL = []
    H = 2.6
    for i in range(150):                                                                 # the trunk
        z = H * i / 150
        a = i * 2.399963
        r = lerp(.30, .15, z / H) * (1 + .7 * math.exp(-z * 5))
        BL.append((K.prim("ico_sphere", "w", bw[i % 3], None, subdivisions=3, radius=.105), Vector((r * math.cos(a), r * math.sin(a), z)), z / H * .55, 0))
    for i in range(130):                                                                 # the crown
        w = 1 - 2 * (i + .5) / 130
        a = i * 2.399963
        c = math.sqrt(1 - w * w)
        R = 1.02 * (1 + .14 * math.sin(3 * a + 5 * w))
        BL.append((K.prim("ico_sphere", "w", gn[i % 3], None, subdivisions=3, radius=.20), Vector((R * c * math.cos(a), R * c * math.sin(a), 3.0 + .78 * w)), .50 + .42 * (w + 1) / 2, 1))
    AB = [K.prim("ico_sphere", "a", ai, None, subdivisions=3, radius=.12) for _ in range(len(BL))]
    D_ = [Vector((q.uniform(-3.4, 3.4), q.uniform(-1.4, 2.2), q.uniform(.4, 4.2))) for _ in BL]
    z = O.ziad((-1.55, -.10, 0), .5)
    b = O.burghi()
    c0 = Vector((.55, .55, 0))
    e = max(1.6, T.we(4) - T.w(4) + .2)

    def anim(t, lt, u):
        for (o, p, s, g), a, d in zip(BL, AB, D_):
            t1 = lerp(.35, e, s)
            k = ease(seg(lt, t1 - .75, t1))
            pos = d.lerp(c0 + p, k) + Vector((.25 * math.sin(lt * 1.6 + d.x * 5) * (1 - k), 0, .15 * math.sin(lt * 2 + d.y * 4) * (1 - k)))
            a.location, a.hide_render = pos, k >= 1
            v = seg(lt, t1 - .06, t1 + .16)
            o.location = c0 + p
            o.scale = (max(.001, ease(v) * (1 + .5 * math.sin(PI * v))),) * 3
            o.hide_render = v <= 0
        k = ease(seg(lt, .05, .4))
        hands(z, HANG, ((lerp(.36, .54, k), -.42, lerp(1.05, 1.22, k), .1, .95), (-.36, -.32, 1.08, .1, .6)), k)
        K.face(z, brows=.7, lids=.04, jaw=T.amp(t, "Z"), yaw=.35, pitch=lerp(.05, -.22, ease(u)), blink=lt - 1.5)
        S3.wear(z)
        place(b, 1.95, -.35, 0, -.6)
        C.act(t, 0, look=(-.5, lerp(-.2, .9, ease(u))), wide=1, brow=.3, nod=lerp(.05, -.18, ease(u)), arms=(1.4, 1.4), blink=lt - 1.2)
        cam((lerp(-1.2, .7, ease(u)), lerp(-3.8, -5.6, ease(u)), lerp(.7, 1.6, u)), (.15, .1, lerp(1.10, 1.75, ease(u))), 26, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_soil(S, T):
    """A pot of soil with a spoon in it, and a sprout for garnish. The guest has already pushed it away twice."""
    autumn(12.)
    E, ey, m = trunk((.80, .85, 0), .56, 6., 8., True)
    b = O.burghi()
    PL = K.empty("pl", (0, 0, 0))
    V.lathe("p", [(0, 0), (.13, 0), (.185, .20), (.215, .20), (.225, .27), (.195, .27), (.18, .22), (0, .22)], K.pbr("pot", (.85, .30, .11), .7, bump=.2, bscale=14), PL, n=60)
    so = K.pbr("soi", (.16, .085, .045), 1., bump=1., bscale=30)
    o = K.prim("cylinder", "p", so, PL, loc=(0, 0, .235), radius=.185, depth=.03, vertices=48)
    q = random.Random(4)
    for i in range(46):                                                                  # crumbs
        r, a = .17 * math.sqrt(q.random()), q.uniform(0, 2 * PI)
        K.prim("ico_sphere", "p", so, PL, loc=(r * math.cos(a), r * math.sin(a), .25), rot=(i, i * 2, i), scale=(1, .8, .7), subdivisions=2, radius=q.uniform(.012, .026))
    gr = K.pbr("spr", (.16, .62, .12), .5, sss=.2, coat=.3)
    SP = K.empty("sp", (-.05, 0, .25), PL)
    K.tube("p", [(0, 0, 0), (.01, 0, .07), (0, 0, .15)], .011, gr, SP, [1.2, 1, .8])
    for q_ in (-1, 1):
        K.prim("uv_sphere", "p", gr, SP, loc=(.065 * q_, 0, .18), rot=(0, -.5 * q_, 0), scale=(.075, .038, .012), segments=30, ring_count=16, radius=1)
    ml = K.pbr("spo", (.80, .82, .85), .2, metal=1)
    K.tube("p", [(.10, -.03, .24), (.15, -.04, .40), (.21, -.05, .54)], .012, ml, PL, [1, .9, 1.6])
    LV = O.Leaves(40, ((-3.4, 3.4), (-1.2, 3), (0, 4)), 22)

    def anim(t, lt, u):
        LV.move(t)
        s = math.sin(lt * 6)
        E.rotation_euler = (0, .03 * s, 0)
        for p, l, q in ey:
            l.location.z = 1.735
            p.location.x, p.location.z = .20 * q - .055, 1.55
        m.scale = (.15, .05, .035)
        k = ease(seg(lt, .1, .5))
        place(b, -.62, -.25, .05 * abs(math.sin(lt * 5)), lerp(.9, .15, ease(seg(lt, .9, 1.3))))
        C.act(t, T.amp(t, "B"), look=(lerp(.6, 0, ease(seg(lt, .9, 1.3))), .1), wide=.9, brow=-.5, tilt=.12 * math.sin(lt * 5), arms=(lerp(1.1, 1.7, k), 1.0), blink=lt - .8)
        O.hold(PL, .03, .10 * math.sin(lt * 5), 1)
        SP.rotation_euler = (0, .16 * math.sin(lt * 5 + .6), 0)
        cam((lerp(-1.4, .5, ease(u)), lerp(-3.0, -3.3, u), lerp(1.6, 1.25, u)), (.05, 0, lerp(1.10, 1.20, u)), 27, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_slide(S, T):
    """The heavy one takes the slide: round the trunk, round again, and into the ring of 774."""
    alp(6.)
    E, m = O.stump((.35, .75, 0), 1.05, .70, 8., 26.)
    gm = K.pbr("blr2", ICE, .3, emit=ICE, es=1.3)
    RG = K.prim("torus", "rg", gm, None, loc=(.35, .75, .715), major_radius=.70, minor_radius=.022, major_segments=120)
    ye, rd = K.pbr("sly", (1, .72, .05), .25, coat=.8), K.pbr("slr", (.90, .12, .05), .3, coat=.7)
    c, N_, R = Vector((.35, .75, 0)), 150, .70

    def pt(k):
        a = -PI * .5 - 2 * PI * 2.0 * (1 - k)
        r = R + .0 * k
        z = lerp(3.3, .82, k ** .92)
        return Vector((c.x + r * math.cos(a), c.y + r * math.sin(a), z)), a
    v = []
    for i in range(N_ + 1):
        p, a = pt(i / N_)
        d = Vector((math.cos(a), math.sin(a), 0))
        for x, zz in ((-.24, .15), (-.21, .02), (0, -.03), (.21, .02), (.24, .15)):
            v.append(p + d * x + Vector((0, 0, zz)))
    K.mesh("sl", v, [(i * 5 + j, i * 5 + j + 1, (i + 1) * 5 + j + 1, (i + 1) * 5 + j) for i in range(N_) for j in range(4)], ye).modifiers.new("t", "SOLIDIFY").thickness = .025
    for i in range(0, N_ + 1, 25):
        p, a = pt(i / N_)
        d = Vector((math.cos(a), math.sin(a), 0))
        K.tube("sp", [p - Vector((0, 0, .04)), Vector((p.x, p.y, .70))], .022, rd)
    K.prim("cylinder", "ax", rd, None, loc=(c.x, c.y, 2.0), radius=.05, depth=3.2, vertices=24)
    H, hy = atom(.22, ICE, .55, True, None, 9, 14)
    O_ = [atom(.12, (1, .62, .16), .10, True, None, i, 12) for i in range(3)]
    z, b = O.ziad((-1.60, -.15, 0), .5), O.burghi()
    e = max(1.4, T.we(6) - T.w(6) - .1)

    def anim(t, lt, u):
        for j, ((A, y), s) in enumerate([((H, hy), 0.)] + [(x, .28 + .22 * i) for i, x in enumerate(O_)]):
            k = seg(lt - s, .1, e) ** 1.25
            p, a = pt(min(1, k))
            r = .22 if j == 0 else .12
            A.location = p + Vector((0, 0, r * .9))
            A.rotation_euler.z = (a + PI) if False else .4 * math.sin(lt * 6 + j)
            if k >= 1 and j == 0:
                g = lt - e
                A.location += Vector((0, 0, max(0, .9 * g - 3.2 * g * g)))
            y.look(.2 * math.sin(lt * 7), .3, 0)
        RG.scale = (1, 1, 1 + .4 * math.sin(lt * 6))
        RG.hide_render = lt < e
        k = ease(seg(lt, .1, .4))
        hands(z, HANG, ((lerp(.36, .54, k), -.36, lerp(1.05, 1.24, k), .1, .8), (-.36, -.32, 1.08, .1, .6)), k)
        K.face(z, brows=.6, lids=.04, jaw=T.amp(t, "Z"), yaw=.35, pitch=lerp(-.15, .08, ease(u)), blink=lt - 1.4)
        S3.wear(z)
        place(b, 1.90, -.30, .14 * abs(math.sin(lt * 6)), -.5)
        C.act(t, 0, look=(-.4, lerp(.8, -.2, ease(u))), wide=1, brow=.8, arms=(2.3, 2.3), blink=9)
        cam((lerp(1.4, -.5, ease(u)), lerp(-5.4, -4.4, ease(u)), lerp(3.0, 2.2, u)), (.12, .1, lerp(1.75, 1.05, ease(u))), 26, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_belly(S, T):
    """A round window in the bark. Behind it, very small and very blue, a storm turns in its sleep."""
    h, LN, M = cedars(11.)
    E, ey, m = trunk((.70, .75, 0), .66, 6., 9., True)
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    W = K.empty("wn", (.70, -.06, .80))
    K.prim("torus", "w", go, W, rot=(PI / 2, 0, 0), major_radius=.34, minor_radius=.040, major_segments=70)
    K.prim("cylinder", "w", K.pbr("wnk", (.005, .02, .06), .6), W, loc=(0, .04, 0), rot=(PI / 2, 0, 0), radius=.33, depth=.02, vertices=70)
    for i in range(8):
        a = 2 * PI * i / 8
        K.prim("uv_sphere", "w", K.pbr("trs", (.30, .14, .06), .4), W, loc=(.34 * math.cos(a), -.035, .34 * math.sin(a)), scale=(.018, .012, .018))
    bl = K.pbr("stm", ICE, .4, emit=ICE, es=1.3)
    q = random.Random(4)
    ST = []
    for i in range(110):
        k = i / 110
        ST.append((K.prim("ico_sphere", "s", bl, W, subdivisions=2, radius=lerp(.030, .010, k)), .30 * k ** .7, 2 * PI * (i % 3) / 3 + 4.2 * k ** .6))
    K.light("AREA", (.62, -.35, .62), 9, ICE, .4, (-.3, -1, .9))
    b = O.burghi()
    L = K.empty("lm", (0, 0, 0))
    G = O.glass(L, .12)

    def anim(t, lt, u):
        sway(LN, t)
        drift(M, t)
        for o, r, a in ST:
            aa = a - lt * (2.4 - 3.5 * r)
            o.location = (r * math.cos(aa), -.01 - .02 * (r < .1), r * math.sin(aa))
        for p, l, s in ey:
            l.location.z = 1.72
            p.location.x, p.location.z = .20 * s - .04, 1.57
        m.scale = (.13, .05, .03)
        E.scale = (1 + .012 * math.sin(lt * 3),) * 2 + (1,)
        k = ease(seg(lt, .1, .5))
        place(b, lerp(-1.0, -.48, k), -.42, -.0, .80)
        C.act(t, T.amp(t, "B"), look=(.6, -.6), wide=1, brow=.4, tilt=.14, nod=.10, arms=(1.3, 1.65), blink=lt - 1.2)
        cam((lerp(-1.3, .5, ease(u)), lerp(-3.5, -3.0, u), lerp(1.5, 1.05, u)), (.18, 0, lerp(1.10, 1.08, u)), 27, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_quiet(S, T):
    """A thousand winters in four seconds. The tree keeps its lips together."""
    W0 = K.world((.42, .66, .80), .8)
    L = K.light("SUN", (-4, -5, 8), 3.0, (1, .86, .62), .04, (0, 0, 0))
    K.light("AREA", (-3.2, -3.4, 2.6), 70, (1, .74, .48), 1.0, (0, 0, 1))
    K.light("AREA", (3.4, -2.8, 2.6), 60, (.4, .8, .95), 1.4, (0, 0, 1))
    h = O.ground(13., 4., col=(.18, .22, .08), col2=(.32, .24, .08))
    O.forest(18, 91, 6., 16, h, cols=[(.14, .34, .08), (.62, .32, .05), (.70, .14, .03)])
    E, ey, m = trunk((.55, .85, 0), .62, 6., 12., True)
    lp = K.tube("lp", [(-.16, -.67, 1.10), (0, -.70, 1.085), (.16, -.67, 1.10)], .028, K.pbr("5k", (.01, .01, .02), .04, coat=1.), E)
    SN = Snow(150, ((-3.2, 3.2), (-1.8, 3), (0, 3.6)), 7)
    LV = O.Leaves(70, ((-3.2, 3.2), (-1.8, 3), (0, 3.8)), 23, .06, 1.2)
    sw = K.prim("cylinder", "sg", K.pbr("snc", (.92, .96, 1), .7, sss=.4), None, loc=(0, 1, -.2), radius=7., depth=.05, vertices=80)
    z = O.ziad((-1.05, -.25, 0), .35)

    def anim(t, lt, u):
        c = (lt * .9) % 1.                                                               # one lap = one year
        win = max(0, 1 - abs(((c + .5) % 1) - .5) * 5)
        aut = max(0, 1 - abs(c - .72) * 5)
        SN.move(t * 1.6)
        for o, _ in SN.O:
            o.hide_render = win < .15
        LV.move(t, .6)
        for o, _ in LV.O:
            o.hide_render = aut < .1
        sw.location.z = lerp(-.12, .035, ease(min(1, win * 1.6)))
        a = lt * 5.2
        L.rotation_euler = (.75, .8 * math.sin(a), a)
        L.data.energy = 2.2 + 1.2 * math.cos(a)
        for p, l, q in ey:
            l.location.z = 1.62 if abs(math.sin(lt * 2.2)) < .12 else 1.755
            p.location.x, p.location.z = .20 * q + .05 * math.sin(lt * 1.6), 1.60
        m.hide_render = True
        k = ease(seg(lt, .1, .4))
        hands(z, HANG, ((lerp(.34, .20, k), lerp(-.30, -.38, k), lerp(1.05, 1.30, k), .1, .4), (-.36, -.32, 1.08, .1, .7)), k)
        K.face(z, brows=.3, lids=.10, jaw=.9 * T.amp(t, "Z"), yaw=lerp(.0, .4, .5 + .5 * math.sin(lt * 1.3)), blink=lt - 1.7)
        S3.wear(z)
        cam((lerp(1.4, -.4, ease(u)), lerp(-3.7, -4.5, u), lerp(1.0, 1.6, u)), (-.05, .1, lerp(1.28, 1.30, u)), 27, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_ask(S, T):
    """A stool, a microphone, a polite cough. The tree leans in."""
    h, LN, M = cedars(14.)
    E, ey, m = trunk((.75, .85, 0), .62, 6., 12., True)
    b = O.burghi()
    MC = K.empty("mc", (0, 0, 0))
    K.prim("cylinder", "m", K.pbr("5k", (.01, .01, .02), .04, coat=1.), MC, loc=(0, 0, -.10), radius=.025, depth=.20, vertices=24)
    K.prim("uv_sphere", "m", K.pbr("mcm", (.60, .62, .66), .35, 1., bump=.8, bscale=60), MC, loc=(0, 0, .04), scale=(.062, .062, .075))
    K.prim("torus", "m", K.pbr("gol", (1, .66, .22), .22, 1.), MC, loc=(0, 0, .02), major_radius=.060, minor_radius=.008, major_segments=36)

    def anim(t, lt, u):
        sway(LN, t)
        drift(M, t)
        k = ease(seg(lt, .7, 1.2))
        E.rotation_euler = (.07 * k, -.06 * k, 0)
        for p, l, q in ey:
            l.location.z = lerp(1.70, 1.80, k)
            p.location.x, p.location.z = .20 * q - .05, lerp(1.56, 1.60, k)
        m.scale = (.10, .05, .02 + .05 * k)
        place(b, -.62, -.15, 0, lerp(.25, .95, ease(seg(lt, .5, .9))))
        C.act(t, T.amp(t, "B"), look=(lerp(0, .6, k), lerp(0, .5, k)), wide=.3, brow=.7, tilt=.12, nod=lerp(.04, -.08, k), arms=(lerp(1.6, 2.1, k), .8), blink=lt - .6)
        O.hold(MC, .13, .5 * k, 1)
        cam((lerp(.8, -.5, ease(u)), lerp(-3.3, -3.6, u), lerp(.8, 1.3, u)), (.08, 0, lerp(1.22, 1.30, u)), 27, roll=lerp(.08, -.05, u))
        return {}
    return anim
