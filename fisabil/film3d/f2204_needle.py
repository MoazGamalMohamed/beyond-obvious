"""FILM 22, scene 4: the man and the needle.

Lines: 0 B who is this? A dentist? | 1 Z Mark Mitchell. He removes the rock... grain by grain | 2 B and I clean my room with a digger! | 3 B I will wait until he finishes (days, nights, leaves, snow past the window) | 4 B has he finished? | 5 Z not yet (seasons again) | 6 B and now? |
7 Z seven thousand hours, in five and a half years! | 8 B I have got rust in my knee! | 9 Z that is why the dragon bears his name: markmitchelli | 10 B and I waited. Do I not deserve the name of one toe?
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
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
SOURCES = [(1, 1, "Royal Tyrrell Museum"), (7, 7, "Royal Tyrrell Museum"), (9, 9, "Current Biology 2017")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_needle)), dict(t0=w(0) - .3, f=live(s_who)), dict(t0=w(1) - .3, f=live(s_grain)), dict(t0=w(2) - .3, f=live(s_digger)), dict(t0=w(3) - .3, f=live(s_wait)), dict(t0=e(3) + .1, f=live(s_seasons)), dict(t0=w(4) - .3, f=live(s_done)),
            dict(t0=w(5) - .3, f=live(s_notyet)), dict(t0=e(5) + .1, f=live(s_again)), dict(t0=w(6) - .3, f=live(s_now)), dict(t0=w(7) - .3, f=live(s_hours)), dict(t0=w(8) - .3, f=live(s_rust)), dict(t0=w(9) - .3, f=live(s_name)), dict(t0=w(10) - .3, f=live(s_toe))]


SEAS = [((.10, .24, .05), (.70, .80, .50)), ((.55, .22, .02), (.85, .62, .30)), ((.72, .74, .62), (.62, .74, .70)), ((.20, .34, .06), (.80, .82, .55))]


def lab(k=1.):
    """The workshop: warm wood and bottle green, one great round-topped window with a tree behind it, shelves with jars, the block on its bed. Returns (tree leaves, view, sun)."""
    A.sky((.20, .24, .19), .45 * k, (.10, .09, .06))
    A.air("honey", .30 * k)
    fl = mat("lb_f", (.22, .115, .045), .4, coat=.5, bump=.3, bscale=8, col2=(.15, .075, .028), cscale=3)
    wl = mat("lb_w", (.085, .16, .10), .8, bump=.2, bscale=20)
    K.prim("cube", "lb", fl, None, loc=(0, 0, -.05), scale=(6, 6, .05), size=2)
    for x in np.arange(-5.6, 6, .55):
        K.prim("cube", "lb", mat("lb_g", (.06, .030, .012), .8), None, loc=(x, 0, .001), scale=(.008, 6, .004), size=2)
    WX, WZ, WR = .9, 1.9, 1.15                                                   # window: centre, sill .9, arc top
    n, m = 120, 60
    v = []
    f = []
    for i in range(n):
        for j in range(m):
            v.append((-5 + 10 * i / (n - 1), 3.4, 4.2 * j / (m - 1)))
    inside = lambda x, z: abs(x - WX) < WR and .95 < z < WZ or math.hypot(x - WX, z - WZ) < WR and z >= WZ
    for i in range(n - 1):
        for j in range(m - 1):
            c = v[i * m + j]
            if not inside(c[0] + .042, c[2] + .035):
                f.append((i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1))
    K.mesh("lb", v, f, wl, None)
    P = [(WX - WR, 3.36, .95)] + [(WX - WR * math.cos(a), 3.36, WZ + WR * math.sin(a)) for a in np.linspace(0, PI, 40)] + [(WX + WR, 3.36, .95), (WX - WR, 3.36, .95)]
    K.tube("lb", P, .075, Y.WALN())
    for x in (-.4, .4):
        K.tube("lb", [(WX + x, 3.38, .95), (WX + x, 3.38, WZ + math.sqrt(WR ** 2 - x * x))], .025, Y.WALN())
    K.tube("lb", [(WX - WR, 3.38, 1.75), (WX + WR, 3.38, 1.75)], .025, Y.WALN())
    K.prim("cube", "lb", Y.WALN(), None, loc=(WX, 3.25, .90), scale=(1.35, .20, .04), size=2, bevel=.02)
    vw = K.pbr("lb_v", (.70, .80, .50), .8, emit=(.70, .80, .50), es=.8)
    K.prim("cube", "lb", vw, None, loc=(WX, 9, 2), scale=(7, .02, 5), size=2)
    gr = K.pbr("lb_gr", (.10, .24, .05), .95)
    K.terrain("lb", gr, (14, 6), 60, lambda x, y: .55 + .3 * K.fbm(x * .4, y * .4, 3, 4), None).location = (WX, 6.6, 0)
    tk = mat("lb_t", (.075, .042, .018), .9, bump=1., bscale=30)
    q = random.Random(4)
    TI = []
    for i in range(16):
        a, h = q.uniform(.2, PI - .2), q.uniform(.7, 1.15)
        e = Vector((WX + .35 + 1.15 * h * math.cos(a), 5 + q.uniform(-.4, .4), 1.75 + 1.05 * h * math.sin(a)))
        K.tube("lb", [(WX + .35, 5, 1.1 + .04 * i), ((WX + .35 + e.x) / 2, (5 + e.y) / 2, (1.5 + e.z) / 2 + .1), e], .05, tk, None, [1, .6, .2])
        TI.append(e)
    K.tube("lb", [(WX + .35, 5, .2), (WX + .32, 5, 1.0), (WX + .36, 5, 1.8)], .13, tk, None, [1.2, .9, .6])
    N = 900
    r_ = np.random.default_rng(4)
    LV = np.array([tuple(TI[r_.integers(16)] + Vector(tuple(r_.normal(0, .17, 3)))) for _ in range(N)])
    D_ = W.Dots(N, (.1, .24, .05), 0., "lf")
    lm = D_.o.data.materials[0]
    for y, z in ((2.9, 1.15), (2.9, 1.75), (2.9, 2.35)):                          # shelves
        K.prim("cube", "lb", Y.WALN(), None, loc=(-2.6, 3.15, z), scale=(1.45, .20, .025), size=2, bevel=.01)
        for i in range(9):
            x = -3.85 + .31 * i + q.uniform(-.05, .05)
            h = q.uniform(.12, .22)
            K.prim("cylinder", "lb", mat("lb_j%d" % (i % 4), ((.36, .17, .03), (.10, .22, .12), (.42, .33, .18), (.30, .10, .03))[i % 4], .15, coat=1.), None, loc=(x, 3.12, z + .03 + h / 2), radius=q.uniform(.06, .10), depth=h, vertices=36, bevel=.02)
    sun = K.light("AREA", (WX + .4, 3.9, 2.4), 260 * k, (1, .84, .52), 1.8, (-.3, .6, .7))
    sun.visible_glossy = False
    K.light("AREA", (-2.6, -2.6, 3.4), 60 * k, (1, .68, .34), 2., (0, .8, .8)).visible_glossy = False
    return dict(lv=LV, dots=D_, lm=lm, gr=gr, vw=vw, sun=sun, e0=sun.data.energy, n=N, rng=np.random.default_rng(8).random((N, 3)))


def _put(m, c, em=None):
    b = next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (*c, 1)
    if em is not None:
        b.inputs["Emission Color"].default_value = (*c, 1)
        b.inputs["Emission Strength"].default_value = em


def year(L_, y, lt, night=1.):
    """Set the window to the year position y (0 summer, 1 autumn, 2 winter, 3 spring, 4 = 0 again); day and night flicker with 'night'."""
    a = int(math.floor(y)) % 4
    f = ease(seg(y % 1, .65, 1.))
    mix = lambda p, q: tuple(lerp(c, d, f) for c, d in zip(p, q))
    g = mix(SEAS[a][0], SEAS[(a + 1) % 4][0])
    s = mix(SEAS[a][1], SEAS[(a + 1) % 4][1])
    d = lerp(1, .10, night)
    _put(L_["gr"], g)
    _put(L_["vw"], s, .85 * d)
    bald = (0, .15, 1, .35)
    b = lerp(bald[a], bald[(a + 1) % 4], f)
    P = L_["lv"].copy()
    R = L_["rng"]
    fall = (a == 1) * seg(y % 1, .2, 1.)
    dn = np.clip(fall * 2.2 - R[:, 0] * 1.2, 0, 1)
    P[:, 2] -= dn * (P[:, 2] - .75)
    P[:, 0] += .5 * np.sin(dn * 5 + 6 * R[:, 1]) * dn
    size = .045 * (.7 + .6 * R[:, 2]) * np.where(R[:, 1] < b, .05, 1.)
    if a == 2 or a == 1 and f > .3:                                            # snow in the air: use the hidden leaves
        h = R[:, 1] < b
        P[h, 0] = -.7 + 3.4 * R[h, 0]
        P[h, 1] = 4.2 + 1.2 * R[h, 2]
        P[h, 2] = .7 + (2.8 * ((R[h, 1] / max(b, .01) - lt * .9) % 1))
        size = np.where(h, .017, size)
    L_["dots"].set(P, size)
    c = (((.13, .28, .05), (.66, .22, .02), (.80, .82, .70), (.30, .42, .08))[a])
    c2 = (((.13, .28, .05), (.66, .22, .02), (.80, .82, .70), (.30, .42, .08))[(a + 1) % 4])
    _put(L_["lm"], tuple(lerp(p, q, f) for p, q in zip(c, c2)))
    L_["sun"].data.energy = L_["e0"] * lerp(1, .10, night)
    L_["sun"].data.color = (1, lerp(.84, .55, night), lerp(.52, .22, night)) if night < .6 else (.45, .80, .62)


def bed(k=0., y=.6, plaster=True):
    """The sleeper on its low wooden bed; k = how much of the rock is gone: lumps of rock cover the back part."""
    N = Y.Nodo((-.35, y, .10), -PI / 2, 1., kind="stone", front=True)
    N.set(0, lid=1.)
    K.prim("cube", "bd", Y.WALN(), None, loc=(-.35, y, .06), scale=(2.05, 1.05, .06), size=2, bevel=.02)
    for x in (-2.2, 1.5):
        for q in (-1, 1):
            K.prim("cylinder", "bd", Y.WALN(), None, loc=(x, y + q * .9, .03), radius=.05, depth=.1)
    ST = []
    q = random.Random(6)
    for i in range(26):
        a = q.uniform(0, 1)
        x = lerp(-1.6, 1.0, a)
        ang = q.uniform(-1.5, 1.5)
        r = q.uniform(.16, .30)
        o = Y.stone((x, y + .74 * math.sin(ang), .50 + .52 * math.cos(ang) - .25 * (a < .25)), r, i)
        o.hide_render = a < k
        ST.append((a, o))
    return N, ST


def mark(loc, rot, s=1.):
    """The patient man: green apron-coat, magnifier glasses, grey-brown beard."""
    m = Y.worker(loc, rot, s, (.10, .20, .12), (.22, .11, .04), beam=False)
    for q in (-1, 1):
        K.prim("torus", "gl", Y.BRASS(), m.H, loc=(q * .062, -.165, .02), rot=(PI / 2, 0, 0), major_radius=.050, minor_radius=.010, major_segments=40)
        K.prim("cylinder", "gl", K.pbr("mk_l", (.90, .74, .36), .04, coat=1., alpha=.35), m.H, loc=(q * .062, -.165, .02), rot=(PI / 2, 0, 0), radius=.046, depth=.008, vertices=40)
    return m


def pin():
    """A small steel needle in a cork grip, tip at the origin, pointing down -z."""
    E = K.empty("pin", (0, 0, 0))
    K.prim("cone", "pn", Y.STEEL(), E, loc=(0, 0, .055), rot=(PI, 0, 0), radius1=.0045, radius2=.0008, depth=.11, vertices=16)
    K.prim("cylinder", "pn", mat("pn_k", (.42, .24, .10), .8, bump=.6, bscale=60), E, loc=(0, 0, .155), radius=.015, depth=.10, vertices=24, bevel=.004)
    return E


def s_needle(S, T):
    """Tock... tock... tock: huge, the tip of a needle on dark stone; with every knock one single grain jumps off; under it a plate shines like polished horn."""
    lab(.8)
    N, _ = bed(1.)
    ps = PI / 2
    PN = pin()
    PN.scale = (1.3,) * 3
    L_ = K.light("SPOT", (-1.5, -.55, 1.7), 46, (1, .80, .48), .03, (-1.10, .35, .82))
    L_.data.spot_size = .6
    n = 240
    D_ = W.Dots(n, (.20, .13, .07), 0., "gr")
    q = np.random.default_rng(3)
    a, v, b = q.uniform(0, 6.28, n), q.uniform(.15, .6, n), q.integers(0, 9, n)

    def anim(t, lt, u):
        p = lt * 1.7
        k = p % 1
        hit = math.exp(-14 * k)
        c = Vector((-1.02 + .012 * math.floor(p), .02, .845))
        PN.location, PN.rotation_euler = c + Vector((0, 0, .035 * (1 - hit) * seg(k, 0, .6))), (.75, .35, 0)
        s = np.clip((p - b) / 1.7, 0, None)
        X = np.column_stack([c.x + v * s * np.cos(a), c.y - .01 + v * s * np.sin(a) * .7 - .1 * s, c.z + 1.0 * v * s * 1.4 - 2.6 * s * s])
        D_.set(X, .0036 * ((s > 0) & (X[:, 2] > .2)) + 1e-5)
        cam((lerp(-1.35, -1.12, ease(u)), lerp(-.62, -.52, u), lerp(1.02, .98, u)), (lerp(-1.02, -1.0, u), .05, .85), 42, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_who(S, T):
    """Who is this? A dentist? The man bends over the open beak with lamp and needle, just as over a patient; Burghi's head comes in beside him, he opens his own mouth wide too."""
    lab()
    bed(.62)
    m = mark((-1.35, -.52, 0), PI - .15, 1.02)
    b = Y.burghi(False)
    PN = pin()
    A.key(1.2, (-1.2, -.2, 1.2))

    def anim(t, lt, u):
        g = math.sin(lt * 7)
        m.look(.1, -.30, .55, 0)
        m.arm(1, (.24, -.52, 1.02 + .008 * g)), m.arm(-1, (-.22, -.50, .98))
        PN.location = m.E.matrix_basis @ Vector((.22, -.60, .92 + .008 * g))
        k = ease(seg(u, .10, .35))
        bu(T, t, lt, b, lerp(-.10, -.52, k), lerp(-.75, -.62, k), 1.05 - .5 * seg(u, .5, .6), look=(-.6, -.2), wide=.8, brow=.8, tilt=.12, nod=.08, arms=(.8, 1.0), blink=lt - 1.)
        cam((lerp(.75, -.35, ease(u)), lerp(-2.2, -2.35, u), lerp(1.35, 1.25, u)), (lerp(-.75, -.90, u), .1, lerp(1.02, 1.05, u)), 24, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_grain(S, T):
    """Mark Mitchell. He removes the rock... grain by grain. Ziad, in a whisper, beside a jar with an hour-glass neck, into which grain after grain falls: the jar is nearly empty, a row of full ones stands behind."""
    lab()
    bed(.55, .9)
    m = mark((.75, -.28, 0), PI - .5, .98)
    z = Y.ziad((0, 0, 0), 0)
    PN = pin()
    gl = K.pbr("jr", (.70, .86, .62), .03, coat=1., alpha=.22)
    K.prim("cube", "tb", Y.WALN(), None, loc=(.10, -.75, .42), scale=(.62, .20, .42), size=2, bevel=.02)
    sd = mat("jr_s", (.26, .16, .075), 1., bump=1., bscale=80)
    for i, f in enumerate((.08, .92, .90, .94)):
        x = -.32 + .28 * i
        V.lathe("jr", [(0, 0), (.10, 0), (.115, .03), (.115, .22), (.08, .27), (.08, .31), (.09, .32)], gl, None, loc=(x, -.75, .845), n=60)
        K.prim("cylinder", "jr", sd, None, loc=(x, -.75, .85 + .115 * f), radius=.108, depth=.22 * f + .005, vertices=50)
    n = 14
    D_ = W.Dots(n, (.26, .16, .075), 0., "gr")
    A.key(1.2, (-.2, -.2, 1.2))

    def anim(t, lt, u):
        g = math.sin(lt * 2.2)
        z.location, z.rotation_euler = (-.72, -.28, 0), (0, 0, .5)
        h = Vector((.33, -.42, 1.33))
        zi(T, t, z, (h.x, h.y, h.z, -.2, .8), (-.25, -.28, 1.06 + .02 * g, .3, .3), 1, yaw=.25, pitch=.06, brows=.7, blink=lt - 2.2)
        m.look(.1, -.3, .55, 0)
        m.arm(1, (.24, -.50, 1.04 + .01 * math.sin(lt * 8))), m.arm(-1, (-.2, -.46, 1.0))
        PN.location = m.E.matrix_basis @ Vector((.22, -.58, .95))
        f = (np.arange(n) / n + lt * .35) % 1
        D_.set(np.column_stack([np.full(n, -.32), np.full(n, -.75), 1.27 - .40 * f ** 2]), np.where(np.arange(n) % 4 == 0, .008, 1e-5))
        cam((lerp(-1.3, .15, ease(u)), lerp(-2.35, -2.1, u), lerp(1.45, 1.35, u)), (lerp(-.25, .0, u), -.1, lerp(1.10, 1.14, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_digger(S, T):
    """And I clean my room with a digger! His room: a bed, a lamp; a toy-yellow digger with Burghi at the levers pushes a mountain of socks, gears and tins through the wall."""
    A.sky((.20, .22, .16), .45, (.10, .08, .05))
    A.air("honey", .35)
    K.prim("cube", "rm", mat("lb_f", (.22, .115, .045), .4, coat=.5, bump=.3, bscale=8, col2=(.15, .075, .028), cscale=3), None, loc=(0, 0, -.05), scale=(5, 4, .05), size=2)
    K.prim("cube", "rm", mat("rm_w", (.52, .33, .10), .85), None, loc=(0, 2.2, 1.6), scale=(5, .05, 1.7), size=2)
    for i in range(14):
        K.prim("cube", "rm", mat("rm_s", (.44, .24, .055), .85), None, loc=(-4.6 + .7 * i, 2.13, 1.6), scale=(.12, .01, 1.7), size=2)
    K.prim("cube", "rm", Y.WALN(), None, loc=(1.9, 1.5, .28), scale=(.95, .5, .10), size=2, bevel=.03)
    K.prim("cube", "rm", mat("rm_b", (.06, .22, .13), .9), None, loc=(1.9, 1.5, .44), scale=(.92, .48, .10), size=2, bevel=.08)
    K.prim("cube", "rm", Y.CREAM(), None, loc=(2.55, 1.5, .60), scale=(.22, .36, .08), size=2, bevel=.07)
    H = K.empty("dig", (0, 0, 0))
    ye, dk = mat("d_yel", (.62, .30, .018), .45, coat=.35, bump=.25, bscale=10, col2=(.40, .17, .016), cscale=3), mat("d_drk", (.045, .040, .034), .6)
    K.prim("cube", "dg", ye, H, loc=(0, 0, .42), scale=(.42, .55, .16), size=2, bevel=.05)
    for q in (-1, 1):
        K.prim("cube", "dg", dk, H, loc=(q * .42, 0, .17), scale=(.10, .62, .17), size=2, bevel=.12)
        K.tube("dg", [(q * .34, -.3, .60), (q * .34, -.85, .62), (q * .34, -1.05, .30)], .045, ye, H)
    SC = [(x * .52, -1.08 - .22 * math.sin(a) + .10, .34 - .26 * math.cos(a) + .02) for x in (-1, 1) for a in np.linspace(-.3, 1.9, 12)]
    K.mesh("dg", SC, [(i, i + 1, 13 + i, 12 + i) for i in range(11)], Y.STEEL(), H).modifiers.new("s", "SOLIDIFY").thickness = .025
    K.prim("cylinder", "dg", dk, H, loc=(.25, .40, .85), radius=.035, depth=.55, vertices=20)
    b = Y.burghi(False)
    q = random.Random(3)
    ST = []
    for i in range(34):
        c = ((.48, .10, .02), (.08, .24, .12), (.62, .42, .10), (.70, .62, .42))[i % 4]
        e = K.empty("so", (0, 0, 0))
        if i % 3 == 0:
            K.prim("torus", "so", Y.BRASS(), e, major_radius=.09, minor_radius=.03)
        elif i % 3 == 1:
            K.tube("so", [(0, 0, .16), (0, 0, .02), (.02, -.04, -.03), (.03, -.14, -.04)], .05, mat("so%d" % (i % 4), c, .95), e)
        else:
            K.prim("cylinder", "so", mat("ti%d" % (i % 4), c, .25, .6), e, radius=.07, depth=.15, vertices=36, bevel=.01)
        ST.append((e, q.uniform(-.55, .55), q.uniform(-.75, .1), q.uniform(.05, .55), [q.uniform(0, 6) for _ in range(3)]))
    A.key(1.3, (0, 0, .9))

    def anim(t, lt, u):
        x = lerp(1.7, -.7, ease(u))
        s = math.sin(lt * 20)
        H.location, H.rotation_euler = (x, .25, .006 * s), (0, 0, -PI / 2 + .12)
        for i, (e, a, c, h, r) in enumerate(ST):
            hh = h * (1 - .8 * abs(a)) * seg(u, 0, .5)
            e.location = (x - 1.25 + c * .7, .25 + a, .07 + hh + .02 * math.sin(lt * 12 + i))
            e.rotation_euler = (r[0] + lt * .7, r[1] + lt * .5, r[2])
        bu(T, t, lt, b, x + .12, .25, -.65, z=.44 + .012 * s, look=(-.3, .0), wide=.5, brow=-.3, tilt=.02 * s + .05, arms=(1.2 + .3 * math.sin(lt * 5), 1.2 - .3 * math.sin(lt * 5)), blink=lt - 1.2)
        cam((lerp(-1.5, -.8, ease(u)), lerp(-3.4, -2.9, u), lerp(1.1, 1.5, u)), (lerp(.3, -.5, u), .3, lerp(.80, .85, u)), 23, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_wait(S, T):
    """I will wait until he finishes. Burghi puts down a small folding stool, sits, crosses his claws; behind him the window with the summer tree, beside him the man at work."""
    L_ = lab()
    N, ST = bed(.55, 1.0)
    m = mark((.95, -.15, 0), PI - .3, .98)
    b = Y.burghi(False)
    PN = pin()
    for q in (-1, 1):
        K.tube("st", [(-.9 - .16, -.65 + q * .10, 0), (-.9 + .16, -.65 + q * .10, .30)], .016, Y.WALN())
        K.tube("st", [(-.9 + .16, -.65 + q * .10, 0), (-.9 - .16, -.65 + q * .10, .30)], .016, Y.WALN())
    K.prim("cube", "st", mat("st_c", (.50, .16, .02), .9), None, loc=(-.9, -.65, .31), scale=(.20, .14, .012), size=2, bevel=.01)
    A.key(1.2, (-.5, -.3, 1.1))

    def anim(t, lt, u):
        year(L_, 0, lt, 0)
        k = ease(seg(u, .05, .30))
        bu(T, t, lt, b, lerp(-1.6, -.9, k), -.65, lerp(.9, .30, k), z=.28 * ease(seg(u, .30, .42)), look=(.5, .1), wide=.1, brow=.1, tilt=.04 * math.sin(lt * 2), arms=(lerp(1.2, .55, seg(u, .5, .6)), lerp(1.2, .55, seg(u, .5, .6))), blink=lt - 1.4)
        m.look(.1, -.3, .55, 0)
        m.arm(1, (.24, -.50, 1.04 + .01 * math.sin(lt * 8))), m.arm(-1, (-.2, -.46, 1.0))
        PN.location = m.E.matrix_basis @ Vector((.22, -.58, .95))
        cam((lerp(-1.5, -.2, ease(u)), lerp(-3.0, -2.7, u), lerp(1.2, 1.4, u)), (lerp(-.35, .0, u), .2, lerp(1.10, 1.15, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def _years(y0, y1, cx, seed):
    """The years run: camera fixed on one long glide; window races, stones vanish one by one, a cobweb grows on Burghi, the man alone never moves from his place."""
    def f(S, T):
        L_ = lab()
        N, ST = bed(.5, 1.0)
        m = mark((.95, -.15, 0), PI - .3, .98)
        b = Y.burghi(False)
        PN = pin()
        wb = K.pbr("web", (.86, .86, .70), .6, emit=(.8, .8, .6), es=.15)
        WB = []
        for a in np.linspace(.0, 1.5, 6):
            WB.append(K.tube("wb", [(-1.18, -.62, .62), (-1.18 - .62 * math.cos(a), -.62 + .02, .02 + .62 * (1 - math.sin(a)))], .0035, wb))
        for r in (.18, .32, .46):
            WB.append(K.tube("wb", [(-1.18 - r * math.cos(a), -.62, .62 - r * math.sin(a) + .02 * math.sin((a * 4.2) % PI)) for a in np.linspace(0, 1.5, 20)], .003, wb))
        A.key(1.1, (-.4, -.3, 1.1))

        def anim(t, lt, u):
            y = lerp(y0, y1, u)
            nt = max(0, math.sin(lt * 9)) ** 1.5
            year(L_, y, lt, .75 * nt)
            fr = lerp(.5 + .25 * (y0 / 11), .5 + .25 * (y1 / 11) + .1, u)
            for a, o in ST:
                o.hide_render = a < fr
            s = math.sin(lt * 1.6)
            nod = .30 * max(0, math.sin(lt * 1.3 + cx))
            bu(T, t, lt, b, -.9, -.65, .30 + .15 * s, z=.28, look=(.5 * s, -.2), wide=0, brow=.0, tilt=.10 * s, nod=nod, arms=(.55, .55 + .6 * max(0, s)), blink=.09 if nod > .22 else 9)
            for i, o in enumerate(WB):
                o.data.bevel_factor_end = max(.001, seg(y / 11, .08 * i, .08 * i + .2))
            m.look(.1 + .1 * math.sin(lt * 5), -.3, .55, 0)
            m.arm(1, (.24 + .05 * math.sin(lt * 4), -.50, 1.04 + .015 * math.sin(lt * 26))), m.arm(-1, (-.2, -.46, 1.0))
            PN.location = m.E.matrix_basis @ Vector((.22, -.58, .95))
            cam((lerp(-.6 * cx, .8 * cx, ease(u)), lerp(-3.1, -2.6, u), lerp(1.5, 1.25, u)), (lerp(-.1, .15, u), .4, lerp(1.20, 1.22, u)), 23, roll=.05 * cx * (1 - 2 * u))
            return {}
        return anim
    return f


s_seasons = _years(0, 5, 1, 1)


def s_done(S, T):
    """Has he finished? Burghi wakes with a jerk: a dry leaf on his head, a web from ear to stool, a very small spider on his nose."""
    L_ = lab()
    b = Y.burghi(False)
    SPD = K.empty("spd", (0, 0, 0))
    K.prim("uv_sphere", "sd", Y.INK(), SPD, scale=(.020, .024, .018), segments=20, ring_count=12)
    LG = [K.tube("sd", [(q * .012, 0, 0), (q * .035, -.006 + .010 * i, .022), (q * .052, -.012 + .014 * i, -.012)], .0025, Y.INK(), SPD) for q in (-1, 1) for i in range(4)]
    for q in (-1, 1):
        K.prim("uv_sphere", "sd", Y.CREAM(), SPD, loc=(q * .008, -.020, .008), radius=.0075, segments=12, ring_count=8)
    wb = K.pbr("web", (.86, .86, .70), .6, emit=(.8, .8, .6), es=.15)
    for a in np.linspace(.1, 1.4, 6):
        K.tube("wb", [(.30, .22, 1.62), (.30 + .62 * math.cos(a), .22, 1.62 - .62 * math.sin(a))], .003, wb)
    for r in (.16, .28, .40, .52):
        K.tube("wb", [(.30 + r * math.cos(a), .22, 1.62 - r * math.sin(a) + .015 * math.sin(a * 12)) for a in np.linspace(.1, 1.4, 24)], .0026, wb)
    LF = K.empty("lf", (0, 0, 0))
    P = [(.10 * f * 2 - .10, .045 * math.sin(PI * f) * s, .02 * math.sin(PI * f)) for s in (1, -1) for f in np.linspace(0, 1, 10)[::s]]
    K.mesh("lf", P, [tuple(range(20))], mat("lf_o", (.56, .19, .02), .7), LF, smooth=False)
    A.key(1.4, (0, .1, 1.2))

    def anim(t, lt, u):
        year(L_, 1.3, lt, 0)
        k = 1 - (1 - seg(u, .12, .22)) ** 3
        s = math.sin(lt * 5)
        bu(T, t, lt, b, 0, .1, .10 * k, look=(lerp(0, .5 * s, k), -.1), wide=lerp(0, .7, k), brow=lerp(0, .8, k), tilt=lerp(.18, .02 * s, k), nod=lerp(.25, .0, k), arms=(.7, .7), blink=.09 if k < .3 else 9)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_head"].matrix_world
        SPD.location = h @ Vector((.02, -.325, -.01))
        LF.location = (0, .05, lerp(1.50, 1.56, k))
        LF.rotation_euler = (.1, .1 * s, .5)
        cam((lerp(.7, -.35, ease(u)), lerp(-1.6, -1.25, u), lerp(1.35, 1.25, u)), (.03, .1, lerp(1.10, 1.14, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_notyet(S, T):
    """Not yet. Ziad looks up from behind a huge magnifying glass, one eye large as a plate; between two fingers he shows how much is done: a tiny bit."""
    lab()
    bed(.7, 1.1)
    z = Y.ziad((0, 0, 0), 0)
    MG = K.empty("mg", (0, 0, 0))
    K.prim("torus", "mg", Y.BRASS(), MG, rot=(PI / 2, 0, 0), major_radius=.125, minor_radius=.013, major_segments=70)
    K.prim("cylinder", "mg", K.pbr("mg_g", (.92, .90, .70), .02, coat=1., alpha=.10), MG, rot=(PI / 2, 0, 0), radius=.12, depth=.008, vertices=70)
    K.tube("mg", [(0, 0, -.13), (0, 0, -.31)], .018, Y.WALN(), MG)
    A.key(1.3, (0, .2, 1.3))

    def anim(t, lt, u):
        z.location, z.rotation_euler = (0, .25, 0), (0, 0, .10)
        k = ease(seg(u, .25, .42))
        g = math.sin(lt * 3)
        h = Vector((.17, -.40, lerp(1.28, 1.06, k)))
        zi(T, t, z, (h.x, h.y, h.z, .3, .8), (-.16, -.46, lerp(1.0, 1.42 + .01 * g, k), .2, .8), 1, yaw=-.08 * k, pitch=lerp(.08, -.02, k), brows=.8, blink=9)
        MG.location, MG.rotation_euler = z.matrix_basis @ (h + Vector((-.05, -.03, .30))), (0, .10, 0)
        cam((lerp(-.55, .35, ease(u)), lerp(-1.55, -1.25, u), lerp(1.5, 1.45, u)), (0, .1, lerp(1.36, 1.38, u)), 28, roll=lerp(.05, -.05, u))
        return {}
    return anim


s_again = _years(6, 11, -1, 2)


def s_now(S, T):
    """And now? Burghi, grey with dust; a bird's nest with three eggs on his head; only his eyes move."""
    L_ = lab()
    b = Y.burghi(False)
    NS = K.empty("ns", (0, 0, 0))
    q = random.Random(1)
    tw = mat("ns_t", (.24, .13, .05), .95)
    for i in range(70):
        a = q.uniform(0, 6.28)
        r = q.uniform(.11, .17)
        h = q.uniform(-.03, .06)
        K.tube("ns", [(r * math.cos(a), r * math.sin(a), h), ((r + .015) * math.cos(a + .7), (r + .015) * math.sin(a + .7), h + q.uniform(-.02, .03)), (r * math.cos(a + 1.4), r * math.sin(a + 1.4), h + q.uniform(-.02, .02))], .006, tw, NS)
    for i in range(3):
        a = i * 2.1
        K.prim("uv_sphere", "ns", mat("ns_e", (.50, .66, .44), .4), NS, loc=(.055 * math.cos(a), .055 * math.sin(a), .045), scale=(.040, .040, .055), segments=30, ring_count=20)
    BD = K.empty("bi", (0, 0, 0))
    K.prim("uv_sphere", "bi", mat("bi_b", (.62, .22, .02), .8), BD, scale=(.055, .075, .055), segments=30, ring_count=20)
    K.prim("uv_sphere", "bi", mat("bi_h", (.30, .15, .05), .8), BD, loc=(0, -.055, .055), radius=.040, segments=30, ring_count=20)
    K.prim("cone", "bi", Y.HORN(), BD, loc=(0, -.105, .052), rot=(PI / 2, 0, 0), radius1=.012, radius2=.001, depth=.035, vertices=12)
    K.prim("cone", "bi", mat("bi_h", (.30, .15, .05), .8), BD, loc=(0, .11, .015), rot=(-PI / 2 - .2, 0, 0), radius1=.030, radius2=.012, depth=.10, vertices=12)
    for s in (-1, 1):
        K.prim("uv_sphere", "bi", Y.INK(), BD, loc=(s * .028, -.080, .064), radius=.0075, segments=12, ring_count=8)
    DU = Y.dust(300, (0, -.1, 1.0), (.5, .3, .6), 6, (.60, .50, .34))
    A.key(1.4, (0, .1, 1.2))

    def anim(t, lt, u):
        year(L_, 3.2, lt, 0)
        DU(.3 + lt * .2, .4)
        s = math.sin(lt * 5)
        bu(T, t, lt, b, 0, .1, -.05, look=(.9 * math.sin(lt * 2.5), .0), wide=.4, brow=.0, tilt=0, arms=(.55, .55), blink=lt - 1.)
        NS.location, NS.rotation_euler = (0, .10, 1.545), (0, 0, 0)
        BD.location, BD.rotation_euler = (lerp(-.22, .16, seg(u, .3, .4)), .06, 1.62 + .12 * math.sin(PI * seg(u, .3, .4))), (.3 * max(0, s), 0, lerp(.6, -.7, seg(u, .3, .4)))
        cam((lerp(-.75, .30, ease(u)), lerp(-1.7, -1.45, u), lerp(1.2, 1.4, u)), (.0, .1, lerp(1.18, 1.24, u)), 26, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_hours(S, T):
    """Seven thousand hours, in five and a half years! The wall is full of clocks, all run together; Ziad before them; the big number rolls up on a brass counter."""
    lab(.9)
    z = Y.ziad((0, 0, 0), 0)
    K.prim("cube", "cw", mat("lb_w", (.085, .16, .10), .8, bump=.2, bscale=20), None, loc=(0, 1.25, 2), scale=(5, .03, 2.2), size=2)
    q = random.Random(9)
    HD = []
    pts = []
    for i in range(400):
        r = q.uniform(.13, .30)
        x, zz = q.uniform(-2.6, 2.6), q.uniform(.4, 3.0)
        if any(math.hypot(x - a, zz - c) < r + d + .03 for a, c, d in pts) or (abs(x - .55) < .75 + r and 1.05 - r < zz < 1.55 + r):
            continue
        pts.append((x, zz, r))
    for i, (x, zz, r) in enumerate(pts):
        E = K.empty("ck", (x, 1.14, zz))
        K.prim("cylinder", "ck", (Y.BRASS(), Y.WALN(), Y.COPPER(), mat("ck_g", (.05, .16, .09), .4, coat=.5))[i % 4], E, rot=(PI / 2, 0, 0), radius=r, depth=.10, vertices=70, bevel=.015)
        K.prim("cylinder", "ck", Y.CREAM(), E, loc=(0, -.055, 0), rot=(PI / 2, 0, 0), radius=r * .84, depth=.008, vertices=70)
        for a in range(12):
            K.prim("cube", "ck", Y.INK(), E, loc=(r * .70 * math.sin(a * PI / 6), -.062, r * .70 * math.cos(a * PI / 6)), rot=(0, a * PI / 6, 0), scale=(.006, .003, r * .07), size=2)
        for ln, w in ((.42, .012), (.62, .008)):
            h = K.empty("hd", (0, -.068, 0), E)
            K.prim("cube", "ck", Y.INK(), h, loc=(0, 0, r * ln / 2), scale=(w, .003, r * ln / 2), size=2)
            HD.append((h, ln, q.uniform(0, 6)))
    BX = K.empty("bx", (.55, .98, 1.30))
    K.prim("cube", "bx", Y.BRASS(), BX, scale=(.68, .08, .23), size=2, bevel=.04)
    RO = []
    for j in range(4):
        K.prim("cube", "bx", Y.INK(), BX, loc=(-.45 + .30 * j, -.075, 0), scale=(.128, .012, .175), size=2, bevel=.01)
        ds = []
        for d in range(10):
            before = set(bpy.data.objects)
            V.digits(str(d), Y.CREAM(), .27, .01, .0, BX, (-.45 + .30 * j, -.095, -.095))
            ds.append([o for o in bpy.data.objects if o not in before])
        RO.append(ds)
    A.key(1.2, (0, .2, 1.3))

    def anim(t, lt, u):
        k = 1 - (1 - seg(u, .08, .46)) ** 2.2
        n = int(round(7000 * k)) if k < 1 else 7000
        s = "%04d" % n
        for j, ds in enumerate(RO):
            for d, os_ in enumerate(ds):
                for o in os_:
                    o.hide_render = str(d) != s[j]
        for h, ln, a in HD:
            h.rotation_euler.y = a + lt * (7. if ln > .5 else .6)
        g = math.sin(lt * 2.4)
        z.location, z.rotation_euler = (-.62, .10, 0), (0, 0, .35)
        zi(T, t, z, (.42, -.30, 1.34 + .03 * g, -.7, .1), (-.26, -.28, 1.05 - .02 * g, .3, .3), 1, yaw=lerp(.45, .1, seg(u, .4, .5)), pitch=.0, brows=.8, blink=lt - 2.4)
        cam((lerp(-.8, .5, ease(u)), lerp(-2.0, -1.7, u), lerp(1.2, 1.5, u)), (lerp(.0, .12, u), .5, lerp(1.32, 1.36, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_rust(S, T):
    """I have got rust in my knee! He tries to roll: his wheel screams; orange crumbs fall; he oils himself with a can, but on the wrong side."""
    lab()
    b = Y.burghi(False)
    OC = K.empty("oc", (0, 0, 0))
    V.lathe("oc", [(0, 0), (.075, 0), (.08, .02), (.07, .09), (.022, .15), (.016, .17)], Y.COPPER(), OC, n=50)
    K.tube("oc", [(0, 0, .16), (0, -.05, .22), (0, -.16, .25)], .010, Y.COPPER(), OC, [1.2, .9, .5])
    ru = mat("rst", (.46, .14, .018), 1., bump=1.5, bscale=40, col2=(.24, .07, .012), cscale=20)
    q = random.Random(8)
    for i in range(26):
        a = q.uniform(0, 6.28)
        K.prim("uv_sphere", "rs", ru, None, loc=(.075 * q.choice((-1, 1)) * .9, .1 + .17 * math.cos(a), .20 + .17 * math.sin(a)), radius=q.uniform(.012, .030), segments=12, ring_count=8)
    n = 120
    D_ = W.Dots(n, (.50, .15, .02), 0., "ru")
    r_ = np.random.default_rng(2)
    X = np.column_stack([r_.normal(0, .06, n), r_.normal(0, .08, n), r_.random(n)])
    A.key(1.5, (0, .1, .8))

    def anim(t, lt, u):
        j = math.sin(lt * 30) * (.5 + .5 * math.sin(lt * 5))
        bu(T, t, lt, b, .012 * j, .1, .25 + .02 * j, look=(-.3, -.6), wide=.5, brow=.9, tilt=.10 + .02 * j, nod=.16, arms=(.65, 1.0), blink=lt - 1.3)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.-1"].matrix_world.translation
        OC.location, OC.rotation_euler = h + Vector((0, -.04, -.03)), (.5 + .1 * math.sin(lt * 9), .3, 1.2)
        f = (X[:, 2] + lt * .9) % 1
        D_.set(np.column_stack([X[:, 0] + .1 * X[:, 0] * f, .1 + X[:, 1] - .05, .22 * (1 - f * f)]), .0065 + 0 * f)
        cam((lerp(-.9, .30, ease(u)), lerp(-1.8, -1.6, u), lerp(.35, .75, u)), (0, .1, lerp(.62, .82, u)), 24, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_name(S, T):
    """That is why the dragon bears his name: markmitchelli. The man, embarrassed, turns his cap in his hands; Ziad screws a brass plate on the bed; on it a needle, crossed with a spike, engraved like a coat of arms."""
    lab(1.1)
    N, _ = bed(1.0, .9)
    m = mark((.95, -.55, 0), -.35, 1.02)
    z = Y.ziad((0, 0, 0), 0)
    PL = K.empty("pl", (-.10, -.24, .72))
    K.prim("cube", "pl", Y.WALN(), PL, loc=(0, .03, 0), scale=(.36, .03, .27), size=2, bevel=.02)
    K.prim("cube", "pl", Y.BRASS(), PL, loc=(0, -.01, 0), scale=(.32, .018, .23), size=2, bevel=.015)
    K.prim("cube", "pl", Y.WALN(), None, loc=(-.10, -.16, .28), scale=(.03, .03, .28), size=2)
    K.tube("pl", [(-.20, -.035, -.15), (.16, -.035, .15)], .010, Y.INK(), PL, [.3, 1.2])
    K.tube("pl", [(.22, -.035, -.15), (.05, -.035, -.02), (-.16, -.035, .16)], .034, Y.INK(), PL, [1.1, .8, .05])
    A.key(1.3, (0, .0, 1.2))

    def anim(t, lt, u):
        g = math.sin(lt * 2.2)
        z.location, z.rotation_euler = (-.72, -.35, 0), (0, 0, .55)
        zi(T, t, z, (.40, -.28, 1.18 + .03 * g, -.5, .2), (-.25, -.28, 1.05, .3, .3), 1, yaw=.25, pitch=.04, brows=.7, blink=lt - 2.3)
        m.look(-.35 + .1 * g, -.08, 1.0, .5)
        m.arm(1, (.10, -.34, 1.02 + .02 * g)), m.arm(-1, (-.10, -.34, 1.02 - .02 * g))
        cam((lerp(.8, -.35, ease(u)), lerp(-2.5, -2.1, u), lerp(1.2, 1.35, u)), (lerp(.05, .1, u), -.1, lerp(1.0, 1.04, u)), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_toe(S, T):
    """And I waited. Do I not deserve the name of one toe? He lies on the floor beside the dragon's foot and hugs the smallest claw."""
    lab()
    N, _ = bed(1.0, 1.1)
    F = K.empty("ft", (-.15, .10, .0))
    F.scale = (1.7,) * 3
    sk = mat("ft_s", (.30, .19, .10), .75, bump=1., bscale=26, col2=(.20, .12, .06), cscale=10)
    K.prim("uv_sphere", "ft", sk, F, loc=(0, .10, .26), scale=(.24, .24, .30), segments=60, ring_count=40)
    for i in range(5):
        a = -1.1 + .55 * i
        c = Vector((.27 * math.sin(a), .06 - .27 * math.cos(a), .075))
        K.prim("uv_sphere", "ft", sk, F, loc=c, scale=(.075, .095, .075), segments=30, ring_count=20)
        K.prim("cone", "ft", Y.HORN(), F, loc=c + Vector((.085 * math.sin(a), -.085 * math.cos(a), -.018)), rot=(PI / 2 + .15, 0, a), radius1=.040, radius2=.008, depth=.10, vertices=26)
    b = Y.burghi(False)
    A.key(1.4, (.2, -.3, .7))

    def anim(t, lt, u):
        s = math.sin(lt * 3)
        bu(T, t, lt, b, .62, -.52, -.65 + .05 * s, look=(-.6, lerp(-.5, .5, seg(u, .5, .62))), wide=.7, brow=1., tilt=-.22 + .03 * s, nod=.18 - .15 * seg(u, .5, .62), arms=(1.45, .9), blink=lt - 1.5)
        cam((lerp(-.5, .55, ease(u)), lerp(-2.4, -2.0, u), lerp(.5, .85, u)), (lerp(.15, .28, u), -.2, lerp(.70, .80, u)), 24, roll=lerp(-.07, .05, u))
        return {}
    return anim
