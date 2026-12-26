"""FILM 5, scene 2: snow in three colours.

Lines: 0 B I have a plan, we will sell ice cream | 1 Z in the snow? | 2 B I have white, and I have brown | 3 Z the brown one fell in Hungary | 4 B and I have red! | 5 Z and the red one fell in Italy | 6 B with strawberry taste? |
7 Z with the taste of ash | 8 B ash? and what burned? | 9 Z that is the question
"""
import math
import random

try:
    import bpy
    import cast as C
    import court as Q
    import kit as K
    import villa as V
    from f402_crowd import place
    from f406_line import houses
    from f409_hit import vapour
    from f415_snow import flakes, snowcap, snowfall
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_cart",)
SOURCES = [(3, 5, "AAAS")]
WHITE, BROWN, RED = (.95, .97, 1), (.17, .075, .025), (.62, .03, .025)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_cart)), dict(t0=w(1) - .3, f=live(s_insnow)), dict(t0=w(2) - .3, f=live(s_scoops)), dict(t0=w(3) - .3, f=live(s_hungary)), dict(t0=w(4) - .3, f=live(s_red)), dict(t0=w(5) - .3, f=live(s_italy)),
            dict(t0=w(6) - .3, f=live(s_lick)), dict(t0=w(7) - .3, f=live(s_ash)), dict(t0=w(8) - .3, f=live(s_flake)), dict(t0=w(9) - .3, f=live(s_question))]


def scoop(par, loc, r, col, name, seed=1):
    """A real scoop: rough skin and a skirt."""
    m = K.pbr("scp_" + name, col, .55, sss=.3, bump=.9, bscale=26)
    o = K.prim("ico_sphere", "sco", m, par, loc=loc, subdivisions=6, radius=r)
    for w in o.data.vertices:
        c = w.co / r
        a = math.atan2(c.y, c.x)
        k = 1 + .06 * K.fbm(c.x * 4 + seed, c.y * 4, c.z * 9, 4)
        if c.z < -.25:
            k *= 1 + (.16 + .07 * math.sin(a * 9 + seed)) * math.exp(-((c.z + .45) / .16) ** 2)
        w.co = c * r * k
        w.co.z = max(w.co.z, -.62 * r)
    return o


def cone(par=None, loc=(0, 0, 0), s=1.):
    E = K.empty("cne", loc, par)
    E.scale = (s,) * 3
    m = K.pbr("waf", (.80, .44, .14), .75, bump=1., bscale=30, kind="voronoi", col2=(.60, .28, .07), cscale=12)
    K.prim("cone", "cn0", m, E, loc=(0, 0, -.19), rot=(PI, 0, 0), radius1=.105, radius2=.006, depth=.38, vertices=48)
    K.prim("torus", "cn1", m, E, major_radius=.103, minor_radius=.014, major_segments=48)
    return E


def cart():
    """An ice-cream cart: stripes, two wheels, a bell, three glass-topped tubs, a parasol. Faces -y."""
    E = K.empty("crt")
    a, b_ = K.pbr("ka", (.90, .10, .01), .35, coat=.8), K.pbr("kb", (.97, .94, .88), .35, coat=.8)
    gd = K.pbr("gol", (1, .66, .22), .22, 1.)
    for i in range(12):
        K.prim("cube", "k0", a if i % 2 else b_, E, loc=(-.715 + .13 * i, 0, .62), scale=(.066, .36, .30), bevel=.012, size=2)
    K.prim("cube", "k1", b_, E, loc=(0, 0, .95), scale=(.84, .41, .035), bevel=.025, size=2)
    TB = []
    for i, c in enumerate((WHITE, BROWN, RED)):
        K.prim("cylinder", "k2", gd, E, loc=(-.50 + .50 * i, -.04, .985), radius=.205, depth=.05, vertices=60, bevel=.01)
        TB.append(scoop(E, (-.50 + .50 * i, -.04, 1.03), .175, c, "wbr"[i], i))
    W = []
    for q in (-1, 1):
        P = K.empty("kw", (q * .52, -.42, .30), E)
        K.prim("torus", "k3", K.pbr("krb", (.03, .03, .035), .6), P, rot=(PI / 2, 0, 0), major_radius=.27, minor_radius=.030, major_segments=60)
        for k in range(8):
            K.prim("cylinder", "k4", gd, P, rot=(0, PI / 8 * k, 0), radius=.010, depth=.52, vertices=10)
        K.prim("uv_sphere", "k5", a, P, loc=(0, -.02, 0), scale=(.06, .04, .06), segments=28, ring_count=18)
        W.append(P)
    K.prim("cylinder", "k6", b_, E, loc=(0, .30, 1.55), radius=.022, depth=1.25, vertices=20)
    U = K.empty("ku", (0, .30, 2.12), E)
    for i in range(12):
        a0, a1 = 2 * PI * i / 12, 2 * PI * (i + 1) / 12
        v = [(0, 0, .30)] + [(.98 * q * math.cos(x), .98 * q * math.sin(x), .30 - .30 * q * q) for q in (.35, .7, 1.) for x in (a0, (a0 + a1) / 2, a1)]
        K.mesh("k7", v, [(0, 1, 2), (0, 2, 3)] + [(1 + 3 * j + k, 4 + 3 * j + k, 5 + 3 * j + k, 2 + 3 * j + k) for j in range(2) for k in range(2)], a if i % 2 else b_, U)
    snowcap(None, (0, 0, .26), (.74, .74, .12), 6, U)
    B = K.empty("kbe", (.88, -.20, 1.32), E)
    K.tube("k8", [(-.10, .1, -.36), (-.06, .06, .06), (0, 0, .05), (0, 0, 0)], .014, gd, E).location = (.88, -.20, 1.32)
    V.lathe("k9", [(.088, -.17), (.075, -.15), (.055, -.08), (.045, -.02), (0, 0)], gd, B, n=40)
    K.prim("uv_sphere", "k10", gd, B, loc=(0, 0, -.17), scale=(.022,) * 3, segments=20, ring_count=12)
    return E, W, B, TB


def fall(n, col, name, box, s=(.014, .034), seed=3):
    """Snow in another colour."""
    F = flakes(n, seed, box, s)
    m = K.pbr("fk_" + name, col, .8, sss=.25)
    for o, *_ in F[0]:
        o.data = o.data if o.data.materials and o.data.materials[0] == m else o.data.copy() if False else o.data
    d = F[0][0][0].data.copy()
    d.materials.clear()
    d.materials.append(m)
    for o, *_ in F[0]:
        o.data = d
    return F


def s_cart(S, T):
    """Here he comes, downhill, with a bell and no brakes."""
    V.grey()
    V.snowfield(11)
    V.pines(26, 12, 6.)
    V.farm((-4.4, 7.4, .2), 1.4, .35)
    E, W, B, TB = cart()
    b = V.burghi()
    F = flakes(320, 21)
    V.snowlight(1.05, (0, 0, 1.1))
    r = random.Random(3)
    sn = K.pbr("scp", (.94, .97, 1), .75, sss=.35, bump=.3, bscale=14)
    SP = [(K.prim("ico_sphere", "spr", sn, None, subdivisions=3, radius=r.uniform(.02, .06)), r.uniform(-1, 1), r.uniform(.4, 1.6), r.uniform(-1, 1)) for _ in range(46)]

    def anim(t, lt, u):
        k = 1 - (1 - seg(lt, 0, .95)) ** 2.2
        x = lerp(-4.6, .22, k) + .25 * math.exp(-5 * max(0, lt - .95)) * math.sin(16 * max(0, lt - .95))
        E.location, E.rotation_euler = (x, 0, .05 * abs(math.sin(lt * 17)) * (1 - k)), (0, .16 * math.exp(-5 * max(0, lt - .85)) * math.sin(14 * (lt - .85)) if lt > .85 else -.08, 0)
        for P in W:
            P.rotation_euler.y = x / .3
        B.rotation_euler = (0, .7 * math.sin(lt * 19) * math.exp(-1.1 * max(0, lt - 1.)), 0)
        place(b, x - .36, .62, .30 + .04 * abs(math.sin(lt * 15)) * (1 - k), .10)
        C.act(t, T.amp(t, "B"), look=(0, 0), wide=.5, brow=-.5, tilt=.10 * math.sin(lt * 6), arms=(2.3, 2.3), blink=lt - 1.4)
        for o, a, v, w in SP:
            q = max(0, lt - .72)
            o.location = (.75 + (1.3 + a) * q, -.30 + w * q, .05 + v * 2.2 * q - 4.5 * q * q)
            o.hide_render = q <= 0 or o.location.z < -.05
        snowfall(F, t, .7, .17)
        cam((lerp(-1.3, .4, ease(u)), lerp(-3.4, -3.9, u), lerp(.8, 1.6, u)), (lerp(-.5, .12, ease(seg(lt, .1, .9))), 0, 1.30), 28, roll=lerp(-.09, .04, u))
        return {}
    return anim


def s_insnow(S, T):
    """The customers: nobody, nobody, and a man with an icicle."""
    V.grey()
    V.snowfield(12)
    for i, (x, y, s, a) in enumerate(((-3.4, 5.6, 1.3, .35), (.2, 7.6, 1.4, 0), (3.6, 5.8, 1.3, -.4))):
        V.farm((x, y, .1), s, a, lit=i == 1)
    z, sc, A = V.ziad((0, 0, 0), .05)
    ic = K.pbr("ice", (.70, .88, 1), .05, coat=1., sss=.4, col2=(.88, .96, 1), cscale=3)
    hb = z.pose.bones["FK-Head"]
    IC = K.empty("icl")
    K.tube("i0", [(0, 0, 0), (0, 0, -.05), (.002, 0, -.11)], .013, ic, IC, taper=(1.1, .8, .05))
    HT = snowcap(None, (0, 0, 0), (.14, .14, .10), 3)
    F = flakes(340, 22)
    V.snowlight(1., (0, 0, 1.3))

    def anim(t, lt, u):
        hands(z, HANG, ((.20, -.38, 1.12, .1, .8), (-.20, -.38, 1.12, .1, .8)), ease(seg(lt, .2, .5)))
        K.face(z, brows=-.10, lids=-.35, jaw=T.amp(t, "Z"), yaw=lerp(-.35, .02, ease(seg(lt, .3, .6))), pitch=.04, blink=lt - .9)
        bpy.context.view_layer.update()
        m = z.matrix_world @ hb.matrix
        IC.location = m @ Vector((0, .072, .185))
        HT.location = m @ Vector((0, .285, .02))
        sc.rotation_euler = (-.2 + .1 * math.sin(lt * 5), .2, 0)
        snowfall(F, t, .7, .17)
        cam((lerp(.6, -.15, ease(u)), lerp(-1.9, -1.5, u), lerp(1.35, 1.50, u)), (0, 0, 1.52), 30, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_scoops(S, T):
    """The menu, from very close. White. Brown."""
    V.grey()
    V.snowfield(13)
    V.pines(20, 13, 6.)
    E, W, B, TB = cart()
    b = V.burghi()
    K.light("AREA", (-1.2, -2.0, 2.0), 90, (1, .93, .85), .8, (-.2, 0, 1.0))
    F = flakes(260, 23)
    V.snowlight(.8, (0, 0, 1.1))
    k1 = T.w(2, max(1, len(T.lines[2]["words"]) - 2)) - T.w(2) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, k1 - .25, k1 + .15))
        place(b, .34, .70, .32, .0)
        C.act(t, T.amp(t, "B"), look=(lerp(-.7, .1, k), -.7), wide=.3, brow=-.3, nod=.18, arms=(.5, .5), blink=lt - .9)
        for i, o in enumerate(TB):
            q = math.exp(-5 * max(0, lt - (.35 if i == 0 else k1))) if i < 2 and lt > (.35 if i == 0 else k1) else 0
            o.scale = (1 + .10 * q * math.sin(lt * 26), 1 + .10 * q * math.sin(lt * 26), 1 + .35 * q)
        B.rotation_euler = (0, .2 * math.sin(lt * 9), 0)
        snowfall(F, t, .5, .16)
        x = lerp(-.62, .02, k)
        cam((x + lerp(.35, -.1, u), lerp(-1.65, -1.9, u), lerp(1.42, 1.62, u)), (x * .8, 0, 1.17), 30, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_hungary(S, T):
    """Four white geese go out in white snow. It starts to snow chocolate. Now there are four brown geese."""
    V.grey(.1)
    g, h = V.snowfield(14, flat=5)
    bw = K.pbr("bsn", (.30, .15, .065), .8, bump=.4, bscale=12, sss=.15)
    g.data.materials.clear()
    g.data.materials.append(bw)
    for x, y, s, a in ((-3.6, 6.0, 1.4, .4), (.6, 8.4, 1.5, -.1), (4.2, 6.4, 1.4, -.4)):
        V.farm((x, y, .15), s, a)
    for n in ("scp",):
        m = bpy.data.materials.get(n)
    G = []
    for i, (x, y, s) in enumerate(((-1.05, .1, 1.), (-.35, -.35, .92), (.40, .05, 1.05), (1.10, -.30, .85))):
        E = K.empty("goo", (x, y, 0))
        E.scale, E.rotation_euler.z = (s,) * 3, -.35
        m = K.pbr("goo%d" % i, (.94, .93, .90), .7, sss=.2, bump=.4, bscale=30)
        o = K.prim("ico_sphere", "g0", m, E, loc=(0, .05, .42), scale=(.21, .34, .22), subdivisions=5)
        for w in o.data.vertices:
            if w.co.y > .3:
                w.co.z += .45 * (w.co.y - .3)
        K.tube("g1", [(0, -.18, .50), (0, -.30, .70), (0, -.27, .92), (0, -.33, 1.02)], .062, m, E, taper=(1.6, 1., .85, 1.2))
        K.prim("ico_sphere", "g2", m, E, loc=(0, -.35, 1.05), scale=(.085, .11, .085), subdivisions=4)
        be = K.pbr("gbe", (1, .32, .02), .4, coat=.4)
        K.prim("cone", "g3", be, E, loc=(0, -.50, 1.03), rot=(PI / 2, 0, 0), scale=(1, .6, 1), radius1=.045, radius2=.014, depth=.14, vertices=24)
        L = []
        for q in (-1, 1):
            P = K.empty("gl", (q * .08, .03, .24), E)
            K.tube("g4", [(0, 0, 0), (0, 0, -.22)], .016, be, P)
            K.prim("cube", "g5", be, P, loc=(0, -.045, -.225), scale=(.055, .075, .010), bevel=.008, size=2)
            L.append(P)
        import sea5 as Z5
        G.append((E, m.node_tree.nodes.get("Principled BSDF"), L, Z5.eyes(E, .030, .058, -.405, 1.085), i))
    F = fall(520, BROWN, "b", ((-5, 5), (-3, 6), 4.5), (.016, .040), 24)
    V.snowlight(1.05, (0, 0, .8))
    cols = [(n, [l for l in n.inputs["Base Color"].links]) for _, n, _, _, _ in G]

    def anim(t, lt, u):
        import sea5 as Z5
        k = ease(seg(u, .10, .80))
        for E, n, L, e, i in G:
            c = [lerp(a, b, k) for a, b in zip((.94, .93, .90), (.22, .10, .04))]
            for l in list(n.inputs["Base Color"].links):
                n.id_data.links.remove(l)
            n.inputs["Base Color"].default_value = (*c, 1)
            s = lt * 8 + i
            E.rotation_euler = (0, .08 * math.sin(s), -.35)
            for q, P in zip((0, PI), L):
                P.rotation_euler.x = .5 * math.sin(s + q)
            E.location.z = .02 * abs(math.sin(s))
            Z5.look(e, (.5 * math.sin(lt * 3 + i)), .8 * (u > .4), .030, lt - .6 - .1 * i)
        snowfall(F, t, .5, .20)
        cam((lerp(-1.7, .5, ease(u)), lerp(-3.5, -3.8, u), lerp(.45, 1.3, u)), (0, 0, .70), 28, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_red(S, T):
    """The special of the day."""
    V.grey()
    V.snowfield(15)
    V.pines(24, 15, 6.)
    b = V.burghi()
    N = cone()
    scoop(N, (0, 0, .085), .125, RED, "r", 2)
    F = flakes(260, 25)
    V.snowlight(.95, (0, 0, 1.3))
    K.light("AREA", (.2, -1.8, 1.0), 40, (1, .30, .25), .6, (.4, 0, 1.3))
    r = random.Random(2)
    st = K.pbr("spk", (1, .85, .4), .3, emit=(1, .55, .12), es=2.5)
    SP = [(K.prim("ico_sphere", "sp", st, None, subdivisions=2, radius=r.uniform(.006, .014)), r.uniform(0, 6.3), r.uniform(.25, .75)) for _ in range(40)]

    def anim(t, lt, u):
        k = ease(seg(lt, .05, .45))
        place(b, -.25, .10, .04 * abs(math.sin(lt * 8)), .10)
        C.act(t, 1.1 * T.amp(t, "B"), look=(.6, -.2), wide=.6, brow=-.4, arms=(.6, 2.6 * k), tilt=.08 * math.sin(lt * 5), blink=lt - 1.1)
        p = Vector((.20, -.14, lerp(.7, 1.14, k)))
        N.location, N.rotation_euler = p, (.05, .12 * math.sin(lt * 5), lt)
        for o, a, d in SP:
            q = seg(lt, .4, 1.1)
            o.location = p + Vector((math.cos(a) * d * q, -.1, .1 + math.sin(a) * d * q - .25 * q * q))
            o.scale = ((1 - q) * (q > 0) + 1e-4,) * 3
        snowfall(F, t, .5, .16)
        cam((lerp(-.6, .55, ease(u)), lerp(-2.7, -2.3, u), lerp(1.0, 1.25, u)), (.12, 0, 1.38), 29, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_italy(S, T):
    """A tower that was already not feeling very well."""
    V.grey(.05)
    g, h = V.snowfield(16, flat=6)
    rd = K.pbr("rsn", (.70, .16, .12), .8, bump=.4, bscale=12, sss=.25, col2=(.80, .30, .24), cscale=1.4)
    g.data.materials.clear()
    g.data.materials.append(rd)
    ma = K.pbr("mar", (.88, .84, .76), .5, coat=.15, bump=.25, bscale=10, col2=(.78, .72, .62), cscale=2)
    dk = K.pbr("mdk", (.10, .08, .09), .9)
    P = K.empty("pis", (-.45, 2.2, -.1))
    P.rotation_euler = (0, .09, 0)
    P.scale = (.62,) * 3
    K.prim("cylinder", "p0", ma, P, loc=(0, 0, .45), radius=1.0, depth=.9, vertices=60)
    for j in range(6):
        z = 1.0 + .74 * j
        K.prim("cylinder", "p1", dk, P, loc=(0, 0, z + .32), radius=.80, depth=.66, vertices=60)
        K.prim("cylinder", "p2", ma, P, loc=(0, 0, z + .68), radius=1.02, depth=.09, vertices=60, bevel=.01)
        for i in range(22):
            a = 2 * PI * i / 22
            K.prim("cylinder", "p3", ma, P, loc=(.94 * math.cos(a), .94 * math.sin(a), z + .32), radius=.040, depth=.62, vertices=14)
        K.prim("torus", "p4", rd, P, loc=(0, 0, z + .735), scale=(1, 1, .7), major_radius=.97, minor_radius=.06, major_segments=60)
    K.prim("cylinder", "p5", ma, P, loc=(0, 0, 5.75), radius=.72, depth=.75, vertices=60)
    o = K.prim("ico_sphere", "p6", rd, P, loc=(0, 0, 6.12), scale=(.80, .80, .15), subdivisions=5)
    for w in o.data.vertices:
        w.co *= 1 + .18 * K.fbm(w.co.x * 3, w.co.y * 3, w.co.z * 3, 2)
    bk = K.pbr("bark", (.30, .15, .08), .9, bump=.8, bscale=16)
    cy = K.pbr("umb", (.04, .20, .09), .8, bump=1., bscale=14)
    for i, (x, y, s) in enumerate(((-3.3, 4.2, 1.0), (-2.3, 7.0, 1.25), (2.5, 5.2, 1.1), (4.0, 7.2, 1.3), (-5.6, 7.4, 1.3))):   # umbrella pines: wide, flat crowns
        K.prim("cylinder", "tk", bk, None, loc=(x, y, .95 * s), radius=.085 * s, depth=2.1 * s, vertices=20).rotation_euler = (0, .06 * (-1) ** i, 0)
        for j in range(7):
            a = 2 * PI * j / 7 + i
            r = (.62 if j else 0) * s
            for nm, m, dz, k in (("cr", cy, 0, 1.), ("cs", rd, .16, .90)):
                o = K.prim("ico_sphere", nm, m, None, loc=(x + r * math.cos(a), y + r * math.sin(a), (2.05 + dz + (0 if j else .10)) * s), scale=(.52 * s * k, .52 * s * k, .20 * s), subdivisions=4)
                for w in o.data.vertices:
                    w.co *= 1 + .22 * K.fbm(w.co.x * 4 + j, w.co.y * 4 + i, w.co.z * 4, 2)
    z, sc, A = V.ziad((.80, -.35, 0), -.25)
    F = fall(560, (.70, .05, .04), "r2", ((-5, 5), (-3, 7), 5.2), (.014, .036), 26)
    V.snowlight(1.05, (0, 1, 1.6))

    def anim(t, lt, u):
        P.rotation_euler.y = .09 + .035 * ease(seg(lt, .7, 1.2)) + .012 * math.sin(lt * 9) * math.exp(-2 * max(0, lt - 1.2)) * (lt > 1.2)
        k = ease(seg(lt, .3, .6))
        hands(z, HANG, ((.24, -.36, 1.00, .1, .4), (-.55, -.18, 1.50, .5, .1)), k)
        K.face(z, brows=.35, lids=0, jaw=T.amp(t, "Z"), yaw=lerp(.05, -.30, seg(lt, .7, .9)), pitch=-.03, blink=lt - .8)
        sc.rotation_euler = (-.3 + .1 * math.sin(lt * 5), .3, 0)
        snowfall(F, t, .5, .18)
        cam((lerp(1.9, .1, ease(u)), lerp(-3.4, -4.6, u), lerp(.6, 1.3, u)), (.08, .4, lerp(1.55, 1.70, u)), 27, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_lick(S, T):
    """A robot without a tongue has bought one for this."""
    V.grey()
    V.snowfield(17)
    V.farm((-3.0, 6.2, .1), 1.3, .3)
    V.pines(16, 17, 6.)
    b = V.burghi()
    N = cone(s=1.15)
    scoop(N, (0, 0, .085), .125, RED, "r", 2)
    tg = K.pbr("tng", (.95, .20, .28), .3, coat=.6, sss=.3)
    H = bpy.data.objects["b_head"]
    TG = K.empty("tg", (0, -.315, -.115), H)
    o = K.prim("uv_sphere", "t0", tg, TG, loc=(0, -.055, -.012), scale=(.055, .095, .016), segments=40, ring_count=24)
    F = flakes(260, 27)
    V.snowlight(1., (0, 0, 1.3))

    def anim(t, lt, u):
        place(b, -.12, 0, 0, .30)
        k = ease(seg(lt, .7, 1.0))
        C.act(t, T.amp(t, "B"), look=(.4, -.5), wide=.2, brow=-.3, tilt=lerp(.10, -.05, k), yaw=.1, arms=(.4, 1.95), blink=lt - .4)
        TG.scale = (1, k + 1e-3, 1)
        TG.rotation_euler.x = -.35 * math.sin(lt * 9) * k
        N.location, N.rotation_euler = (.27, -.58, .93), (-.25, -.12, .5)
        snowfall(F, t, .5, .16)
        cam((lerp(.9, .35, ease(u)), lerp(-2.0, -1.75, u), lerp(1.2, 1.35, u)), (.04, 0, 1.28), 29, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_ash(S, T):
    """The taste arrives."""
    V.grey(.15)
    V.snowfield(18)
    V.pines(26, 18, 5.)
    z, sc, A = V.ziad((.55, .05, 0), -.35)
    b = V.burghi()
    PF = [(K.prim("ico_sphere", "pf", vapour("as%d" % (i % 2), ((.10, .09, .09), (.20, .18, .17))[i % 2], .75), None, subdivisions=4, radius=1.), i / 26, random.Random(i).uniform(-1, 1), random.Random(i + 50).uniform(-1, 1)) for i in range(26)]
    F = flakes(280, 28)
    V.snowlight(1., (0, 0, 1.3))
    k1 = T.w(7, len(T.lines[7]["words"]) - 1) - T.w(7) + .3

    def anim(t, lt, u):
        hands(z, HANG, ((.42, -.24, 1.20, .4, .4), (-.30, -.34, 1.14, .1, .5)), ease(seg(lt, .2, .5)))
        K.face(z, brows=.1, lids=-.18, jaw=T.amp(t, "Z"), yaw=.32, pitch=.06, blink=lt - .7)
        sc.rotation_euler = (-.3, .3 + .1 * math.sin(lt * 6), 0)
        c = lt - k1
        s = .015 * math.sin(lt * 50) * (0 < c + .3)
        place(b, -.45 + s, -.10, 0, .25)
        C.act(t, 1.2 * (0 < c < .45), look=(.1, .1), wide=.9 * (c > -.3), brow=-.8, nod=.25 * math.exp(-6 * max(0, c)) * (c > 0), arms=(1.4, 1.4), blink=9 if c < .5 else c - .5)
        for o, p, a, w in PF:
            q = c * 1.1 - p * .55
            o.hide_render = q <= 0
            q = max(0, q)
            o.location = (-.40 + .5 * a * q ** .6, -.50 - .9 * q ** .7, 1.22 + .45 * w * q + .45 * q * q)
            o.scale = (.05 + .24 * q ** .7,) * 3
        snowfall(F, t, .5, .16)
        cam((lerp(.8, -.2, ease(u)), lerp(-3.0, -2.6, u), lerp(1.2, 1.45, u)), (-.02, 0, 1.30), 28, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_flake(S, T):
    """Inside a red snowflake: six arms, and in the heart one black grain that still glows a little."""
    K.world((.05, .012, .020), 1)
    ic = K.pbr("rfl", (.95, .30, .28), .08, coat=1., sss=.5, col2=(1, .55, .50), cscale=4, bump=.2, bscale=6)
    R = K.empty("flk", (0, 0, 1.2))
    for i in range(6):
        A = K.empty("fa", (0, 0, 0), R)
        A.rotation_euler.y = PI / 3 * i
        K.tube("f0", [(0, 0, .16), (0, 0, .6), (0, 0, 1.12)], .050, ic, A, taper=(1.2, 1, .35))
        for z, L in ((.38, .34), (.60, .30), (.82, .20), (.97, .11)):
            for q in (-1, 1):
                K.tube("f1", [(0, 0, z), (q * L * .55, 0, z + L * .32), (q * L, 0, z + L * .58)], .030, ic, A, taper=(1.1, .9, .3))
    V.lathe("f2", [(0, -.03), (.24, -.03), (.26, 0), (.24, .03), (0, .03)], ic, R, n=6).rotation_euler = (PI / 2, 0, 0)
    gr = K.prim("ico_sphere", "f3", K.pbr("grn", (.02, .015, .015), .9, bump=1., bscale=9, emit=(1, .07, .004), es=.10), R, loc=(0, -.10, 0), subdivisions=6, radius=.135)
    for w in gr.data.vertices:
        w.co *= 1 + .5 * K.fbm(w.co.x * 9, w.co.y * 9, w.co.z * 9, 4)
    GL = K.light("POINT", (0, -.42, 1.2), 0, (1, .20, .03), .15)
    r = random.Random(6)
    sm = K.pbr("rsm", (.70, .10, .09), .5, sss=.4)
    BK = [(K.prim("ico_sphere", "bk", sm, None, subdivisions=3, radius=r.uniform(.02, .07)), r.uniform(-4, 4), r.uniform(1.5, 6), r.uniform(0, 1)) for _ in range(130)]
    b = V.burghi()
    b.scale = (.34,) * 3
    K.light("AREA", (-2.6, -3, 3.2), 190, (1, .80, .76), 1.2, (0, 0, 1.2))
    K.light("AREA", (2.4, 2.6, 2.4), 340, (1, .35, .45), 1.6, (0, 0, 1.2))

    def anim(t, lt, u):
        R.rotation_euler = (.10 * math.sin(lt), lt * .25, .30 * math.sin(lt * .8))
        GL.data.energy = 9 + 6 * math.sin(lt * 5)
        for o, x, y, p in BK:
            q = (p + lt * .10) % 1
            o.location = (x + .2 * math.sin(lt + p * 20), y, 4.4 - 6 * q)
        s = b.scale[0]
        b.location = (-.86, -.75, .62 + .02 * math.sin(lt * 3))
        b.rotation_euler = (0, 0, .75)
        C.act(t, T.amp(t, "B"), look=(.9, .5), wide=.7, brow=-.6, tilt=.08 * math.sin(lt * 4), arms=(.5, 1.9), blink=lt - .8)
        k = ease(u)
        cam((lerp(-.9, .25, k), lerp(-3.9, -2.9, k), lerp(1.5, 1.25, k)), (lerp(-.15, -.18, k), 0, 1.16), 29, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_question(S, T):
    """From above: the sledge has written what everybody thinks. Ziad is the dot."""
    V.grey()
    m = K.pbr("snf", (.86, .91, .98), .75, sss=.3, bump=.35, bscale=10, col2=(.78, .85, .96), cscale=1.2)
    P = []                                                                                # an Arabic question mark: the bow opens to the right
    for i in range(141):
        q = i / 140
        if q < .70:
            a = lerp(-.12 * PI, 1.32 * PI, q / .70)
            P.append((-.15 + 1.35 * math.cos(a), 1.75 + 1.30 * math.sin(a)))
        else:
            k = (q - .70) / .30
            x0, y0 = -.15 + 1.35 * math.cos(1.32 * PI), 1.75 + 1.30 * math.sin(1.32 * PI)
            P.append((lerp(x0, .0, math.sin(k * PI / 2)), lerp(y0, -1.15, k)))
    P = [(x, y + .35) for x, y in P]

    def h(x, y):
        d = min((x - p[0]) ** 2 + (y - p[1]) ** 2 for p in P) ** .5
        return .08 * K.fbm(x * .5, y * .5, 2, 4) - .22 * math.exp(-(d / .23) ** 4) + .07 * math.exp(-((d - .40) / .11) ** 2)
    K.terrain("qst", m, (13, 9), 200, h)
    z, sc, A = V.ziad((0, -1.75, 0), 0)
    SL = K.empty("sld")
    rd = K.pbr("sre", (.88, .06, .08), .4, coat=.5)
    wd = K.pbr("bxw", (.50, .26, .10), .65, bump=.5, bscale=7)
    for q in (-1, 1):
        K.tube("s0", [(q * .17, .45, .05), (q * .17, -.30, .05), (q * .17, -.50, .14), (q * .17, -.48, .26)], .020, rd, SL)
    for k in range(4):
        K.prim("cube", "s1", wd, SL, loc=(-.135 + .09 * k, .05, .17), scale=(.038, .40, .012), bevel=.005, size=2)
    b = V.burghi()
    r = random.Random(4)
    pts = [(x, y) for x, y in ((r.uniform(-6, 6), r.uniform(-4, 4.4)) for _ in range(60)) if abs(x) > 2.4][:26]
    pn, sn = K.pbr("pin", (.02, .13, .09), .75, bump=.8, bscale=12), K.pbr("scp", (.94, .97, 1), .75, sss=.35, bump=.3, bscale=14)
    for x, y in pts:
        s = r.uniform(.5, .9)
        for j in range(3):
            K.prim("cone", "pn", pn, None, loc=(x, y, s * (.3 + .32 * j)), radius1=s * (.42 - .10 * j), radius2=.02, depth=s * .5, vertices=24)
            K.prim("cone", "ps", sn, None, loc=(x, y, s * (.38 + .32 * j)), radius1=s * (.33 - .09 * j), radius2=.015, depth=s * .38, vertices=24)
    K.light("SUN", (0, 0, 0), 2.6, (1, .90, .78), .05, (.7, .35, -.50))
    K.light("AREA", (-4, -4, 7), 420, (.70, .82, 1), 4, (0, 0, 0))
    F = flakes(220, 29, ((-5, 5), (-4, 4.5), 7.), (.014, .032))

    def anim(t, lt, u):
        i = min(139, int(lerp(30, 139, ease(seg(u, 0, .75)))))
        p, q = P[i], P[i + 1]
        SL.location = (p[0], p[1], -.10)
        SL.rotation_euler.z = math.atan2(q[0] - p[0], -(q[1] - p[1]))
        place(b, p[0], p[1], .02, SL.rotation_euler.z)
        b.scale = (.62,) * 3
        C.act(t, 0, look=(0, .3), wide=.8, brow=-.5, arms=(2.4, 2.4), blink=9)
        hands(z, HANG, ((.42, -.30, 1.30, .5, .2), (-.42, -.30, 1.30, .5, .2)), ease(seg(lt, .2, .5)))
        K.face(z, brows=.4, lids=.05, jaw=T.amp(t, "Z"), yaw=0, pitch=-.35, blink=lt - 1.)
        sc.rotation_euler = (-.3, .3, 0)
        snowfall(F, t, .5, .15)
        k = ease(seg(u, 0, .8))
        cam((lerp(.8, 0, k), lerp(-4.4, -3.2, k), lerp(2.4, 9.8, k)), (0, lerp(-1.2, .35, k), lerp(1.1, 0, k)), 31, roll=lerp(-.08, 0, k))
        return {}
    return anim
