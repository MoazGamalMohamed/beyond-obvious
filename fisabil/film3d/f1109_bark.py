"""FILM 11, scene 9: winter. No leaf anywhere, but under the thin white bark burns a green lamp: the trunk eats light.

Lines: 0 B cold... cold... and not one single leaf! | 1 Z all the trees of autumn have fallen asleep | 2 B and Mister Pando? | 3 Z take away a little of his bark, gently. What do you see? | 4 B green! under the white coat a green shirt! | 5 Z his bark eats the light, even in the snow |
6 B he eats standing in the snow?! | 7 Z and that is why the deer love his bark, when they are hungry | 8 B deer? and where are they? | 9 Z you will see them soon. Remember this
"""
import math
import random

try:
    import bpy
    import cast as C
    import grove as G
    import kit as K
    import nerves as W
    import numpy as np
    import sea5 as Z5
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from f1107_seed import snowfall
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(5, 5, "NPS")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_cold)), dict(t0=w(1) - .3, f=live(s_sleep)), dict(t0=w(2) - .3, f=live(s_and)), dict(t0=w(3) - .3, f=live(s_peel)), dict(t0=w(4) - .3, f=live(s_green)), dict(t0=w(5) - .3, f=live(s_light)),
            dict(t0=w(6) - .3, f=live(s_eat)), dict(t0=w(7) - .3, f=live(s_love)), dict(t0=w(8) - .3, f=live(s_where)), dict(t0=w(9) - .3, f=live(s_recall))]


def bare(seed=1, xs=(-3.4, -2.2, -1.05, .15, 1.3, 2.5, 3.6), y=1.0, n=150, y1=34):
    """The wood in winter: bare trunks with fine twigs and a cap of snow on each branch."""
    q = random.Random(seed)
    P = [(x + q.uniform(-.12, .12), y + q.uniform(-.12, .22), 0, q.uniform(5.4, 6.8)) for x in xs]
    far = []
    while len(far) < n:
        a, b = q.uniform(-17, 17), lerp(y + 2.2, y1, q.random() ** 1.3)
        if all((a - c) ** 2 + (b - d) ** 2 > .5 for c, d, *_ in far):
            far.append((a, b, 0, q.uniform(5, 8)))
    G.aspens(P + far, False, seed, 1.2)
    tw, sn = K.pbr("twg", (.42, .36, .27), .9), K.pbr("snwp", (.94, .95, .91), .8, sss=.2)
    for i, (x, yy, _, h) in enumerate(P + far[:70]):
        for k in range(9 if i < len(P) else 5):
            g, a, L = q.uniform(.42, .95), q.uniform(0, 6.3), q.uniform(.5, 1.1)
            p = Vector((x, yy, h * g))
            d = Vector((math.cos(a), math.sin(a), q.uniform(.25, .7)))
            K.tube("tw", [p, p + d * L * .5 + Vector((0, 0, -.04)), p + d * L], .024, tw, None, [1.2, .8, .2])
            if i < len(P):
                K.tube("ts", [p + d * L * .12 + Vector((0, 0, .025)), p + d * L * .5 + Vector((0, 0, -.012)), p + d * L * .85 + Vector((0, 0, .02))], .020, sn, None, [.8, 1.2, .3])
    for x, yy, _, h in P:
        K.prim("ico_sphere", "sf", sn, None, loc=(x + .05, yy - .05, .03), scale=(.42, .36, .14), subdivisions=4)
    return P


def s_cold(S, T):
    """Cold... cold... and not one single leaf! Low red sun, blue snow, long shadows of bare trunks; Burghi has icicles on the visor, wrapped to the eyes in forms; at each word a cloud of breath; he shakes so much that a branch empties its snow on him."""
    G.light("winter", 1)
    G.ground("winter")
    P = bare(3)
    b = G.burghi()
    B, H = bpy.data.objects["b_body"], bpy.data.objects["b_head"]
    ic = K.pbr("ice9", (.75, .96, .98), .04, coat=1., alpha=.55)
    for i in range(11):
        a = -PI + .35 + i * (PI - .7) / 10
        K.prim("cone", "ic", ic, H, loc=(.36 * math.cos(a), .38 * math.sin(a) + .02, .29 - .05 * (i % 3)), rot=(PI, 0, 0), radius1=.016, radius2=.001, depth=.10 + .04 * (i % 3), vertices=10)
    for k in range(4):
        o = K.tube("sw", [(.335 * math.cos(a), .335 * math.sin(a), .17 - .10 * k + .012 * math.sin(3 * a + k)) for a in np.linspace(0, 2 * PI, 40)], .062, G.PAPER(), B)
    sn = snowfall(120, 3)
    PF = S3.puff(50, 5, .10)
    CL = [K.prim("ico_sphere", "br", K.pbr("brt", (1, .98, .94), 1., alpha=.22), None, subdivisions=3) for _ in range(12)]
    d = T.we(0) - T.w(0) + .4

    def anim(t, lt, u):
        sn(t)
        s = T.amp(t, "B")
        sh = .018 * math.sin(lt * 55)
        place(b, .02 + sh, -.05, 0, .12 * math.sin(lt * 2))
        C.act(t, s, look=(.3 * math.sin(lt * 2), lerp(-.1, .8, seg(lt, d * .5, d * .6))), wide=.4, brow=-.8, nod=lerp(.08, -.15, seg(lt, d * .5, d * .6)), arms=(1.0 + .1 * math.sin(lt * 40), 1.0 - .1 * math.sin(lt * 41)), blink=lt - 1.2, shake=1.)
        for i, o in enumerate(CL):
            g = (lt * .8 + i / 12) % 1
            o.location = (sh + .10 * math.sin(i * 2) * g, -.42 - .55 * g, 1.36 + .28 * g)
            o.scale = (.02 + .13 * g * (1 - g) * 2.4,) * 3
        q = seg(lt, d * .78, d * .78 + .9)
        PF((.02, -.1, 1.72), q, .8)
        cam((lerp(-1.4, .8, ease(u)), lerp(-3.4, -2.6, u), lerp(1.7, 1.3, u)), (0, .2, lerp(1.35, 1.28, u)), 22, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_sleep(S, T):
    """All the trees of autumn have fallen asleep. A row of bare trunks with closed eyes, each with a knitted night cap, its tassel goes up and down with the breath; Ziad on tiptoe between them, finger at the lips."""
    G.light("winter", -1)
    G.ground("winter")
    P = bare(7, (-2.9, -1.95, -1.0, 1.0, 1.95, 2.9), 1.05)
    cs = ((.70, .12, .03), (.02, .34, .26), (.88, .46, .03))
    CP = []
    for i, (x, y, _, h) in enumerate(P):
        E = K.empty("cp", (x, y - .02, 1.98))
        m = K.pbr("cap%d" % (i % 3), cs[i % 3], .95, bump=1.2, bscale=50)
        V.lathe("cp", [(.265, 0), (.255, .10), (.20, .30), (.13, .48)], m, E, n=40)
        K.prim("torus", "cp", K.pbr("cre", G.CREAM, .6), E, major_radius=.255, minor_radius=.052, major_segments=50)
        T_ = K.empty("ct", (0, 0, .46), E)
        K.tube("cp", [(0, 0, 0), (.10, -.10, .14), (.26, -.18, .06), (.34, -.20, -.16)], .125, m, T_, [1.05, .8, .5, .25])
        K.prim("ico_sphere", "cp", K.pbr("cre", G.CREAM, .6, bump=1.2, bscale=30), T_, loc=(.34, -.20, -.21), radius=.075, subdivisions=4)
        L = K.empty("ey", (x, y - .20, 1.70))
        for s in (-1, 1):
            K.tube("ey", [(s * .13, .02, .01), (s * .085, -.012, -.022), (s * .04, 0, .01)], .011, G.INK(), L)
        CP.append((E, T_, i * .7))
    z = G.ziad((0, .15, 0), 0)
    sn = snowfall(110, 5)

    def anim(t, lt, u):
        sn(t)
        for E, T_, p in CP:
            w = math.sin(lt * 2.4 + p)
            T_.rotation_euler = (0, .22 * w, .1 * w)
            E.scale = (1 + .02 * w, 1 + .02 * w, 1 + .05 * w)
        z.location = (lerp(-.22, .10, u), lerp(.35, -.05, u), .02 * abs(math.sin(lt * 5)))
        hands(z, HANG, ((.05, -.24, 1.44, .5, .1), (-.42, -.16, 1.06, .5, .6)), ease(seg(lt, .0, .35)))
        K.face(z, brows=.6, jaw=.7 * T.amp(t, "Z"), yaw=.45 * math.sin(lt * 2.0), pitch=.04, blink=lt - 1.1)
        S3.wear(z)
        cam((lerp(1.3, -.8, ease(u)), lerp(-3.4, -3.0, u), lerp(1.3, 1.6, u)), (0, .4, lerp(1.45, 1.52, u)), 21, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_and(S, T):
    """And Mister Pando? Burghi with a paper cocoon round him holds a glass at the bark of a trunk without cap, listens; a light passes behind the bark like behind a curtain."""
    G.light("winter", 1)
    G.ground("winter")
    bare(11, (-3.2, -2.1, 2.2, 3.3), 1.6)
    G.aspens([(.55, .60, 0, 11.5)], False, 3, 1.4)
    b = G.burghi()
    for k in range(4):
        K.tube("sw", [(.335 * math.cos(a), .335 * math.sin(a), .17 - .10 * k + .012 * math.sin(3 * a + k)) for a in np.linspace(0, 2 * PI, 40)], .062, G.PAPER(), bpy.data.objects["b_body"])
    GL = K.empty("gl", (.33, .26, 1.42))
    V.lathe("gl", [(0, 0), (.05, 0), (.075, .20), (.068, .20), (.045, .012), (0, .012)], K.pbr("gla", (.80, .97, .95), .04, coat=1., alpha=.30), GL, n=36)
    GL.rotation_euler = (0, 1.35, -.8)
    sn = snowfall(100, 7)
    PU = W.Dots(24, (.55, 1., .20), 3., "gpu")

    def anim(t, lt, u):
        sn(t)
        s = T.amp(t, "B")
        place(b, -.22, .02, 0, .95)
        C.act(t, s, look=(.1, .2), wide=.7, brow=.6, yaw=-.45, tilt=.18, nod=.02, arms=(2.2, 1.0), blink=lt - .7, shake=.3)
        g = seg(lt, .7, 1.8)
        PU.set([(.55 + .30 * math.cos(-1.6 + .5 * math.sin(i)), .60 + .30 * math.sin(-1.6 + .5 * math.sin(i)), .2 + 3 * g - .07 * i) for i in range(24)], .016 * math.sin(PI * g) + .0001)
        cam((lerp(-1.3, .5, ease(u)), lerp(-2.5, -2.3, u), lerp(1.2, 1.5, u)), (lerp(.05, .12, u), .1, lerp(1.30, 1.34, u)), 24, roll=lerp(.08, -.05, u))
        return {}
    return anim


def trunkwall(r=.95, y=1.05, w0=.0):
    """A trunk so near that it fills the picture: radius r; the bark is a thin sheet with a window at angle -pi/2; below it the green layer. Returns (sheet object, set(k)) that peels the window."""
    n, m = 160, 110
    z0, z1 = .0, 3.1
    bk = K.empty("bkw", (0, y, 0))
    gm = K.pbr("grl", (.18, .66, .05), .35, bump=.5, bscale=16, coat=.4, sss=.2, emit=(.12, .85, .04), es=.42, col2=(.34, .80, .10), cscale=4.)
    K.prim("cylinder", "gr", gm, bk, loc=(0, 0, 1.55), radius=r * .97, depth=3.2, vertices=120)

    def col(c, nn):
        a = math.atan2(c.y, c.x)
        e = 0
        for q, (ea, ez, ew, eh) in enumerate(((-2.35, .75, .20, .05), (-.95, 1.1, .26, .06), (-2.1, 2.1, .22, .05), (-1.15, 2.35, .24, .055), (-2.75, 1.5, .24, .05), (-.55, 1.75, .22, .05))):
            e = max(e, 1 - math.hypot((a - ea) / ew, (c.z - ez) / eh) ** 4)
        f = .5 + .5 * K.fbm(a * 3, c.z * 9, 4, 4)
        base = G.TB.mix((.90, .87, .74), (.66, .62, .46), max(0, f * 1.3 - .45))
        return G.TB.mix(base, (.05, .04, .03), min(1, max(0, e) * 3))
    v, f = [], []
    A = np.linspace(-PI - .3, .3, n)
    for j in range(m):
        for i in range(n):
            v.append((r * math.cos(A[i]), r * math.sin(A[i]), lerp(z0, z1, j / (m - 1))))
    ins = lambda i, j: abs(A[i] + PI / 2) < .27 * (1 + .10 * math.sin(j * 1.1)) and 1.02 + .05 * math.sin(i * .9) < lerp(z0, z1, j / (m - 1)) < 1.86 + .05 * math.sin(i * .7)
    f = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1) if not ins(i, j)]
    o = K.mesh("bw", v, f, G.TB.painted("bwm", .85, .7, 24.), bk)
    G.TB.paint(o, col)
    ff = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1) if ins(i, j)]
    us = sorted({k for t in ff for k in t})
    ix = {k: i for i, k in enumerate(us)}
    FL = K.mesh("fl", [v[k] for k in us], [tuple(ix[k] for k in t) for t in ff], G.TB.painted("bwm2", .85, .7, 24.), bk)
    G.TB.paint(FL, col)
    FL.modifiers.new("t", "SOLIDIFY").thickness = .012
    b0 = np.array([v[k] for k in us])

    def peel(k):
        """k 0 closed .. 1 rolled up to the top."""
        z = b0[:, 2]
        cut = lerp(.98, 1.92, k)
        R = .085
        over = np.maximum(0, cut - z)
        th = over / R
        rad = np.where(over > 0, R * (1 + .10 * th / PI), 0)
        dz = np.where(over > 0, -np.sin(th) * rad, z - cut)
        dr = np.where(over > 0, (1 - np.cos(th)) * rad, 0)
        d = np.stack([b0[:, 0], b0[:, 1]], 1) / r
        X = np.stack([d[:, 0] * (r + dr), d[:, 1] * (r + dr), cut + dz], 1)
        FL.data.vertices.foreach_set("co", X.astype(np.float32).ravel())
        FL.data.update()
    return bk, peel


def s_peel(S, T):
    """Take away a little of his bark, gently. What do you see? So near that the trunk is a white wall with black eyes: Ziad's hand comes, a thin sheet of bark lets go and rolls upward by itself like a blind; under it, it begins to shine."""
    G.light("winter", -1)
    G.ground("winter")
    bk, peel = trunkwall()
    z = G.ziad((-.72, -.35, 0), .85)
    PL = K.light("POINT", (0, -.25, 1.4), 0, (.5, 1., .3), .2)
    sn = snowfall(70, 9, ((-4, 4), (-1.6, 0), (0, 4)))
    d = T.we(3) - T.w(3) + .3

    def anim(t, lt, u):
        sn(t)
        k = ease(seg(lt, d * .30, d * .82))
        peel(lerp(.03, .92, k))
        PL.data.energy = 14 * k
        hands(z, HANG, ((lerp(.18, .20, k), lerp(-.42, -.52, seg(lt, 0, .4)), lerp(1.05, 1.62, k), .3, .1), (-.34, -.16, 1.0, .1, .6)), ease(seg(lt, .0, .4)))
        K.face(z, brows=lerp(.2, .8, k), jaw=T.amp(t, "Z"), yaw=lerp(-.1, .35, seg(lt, .3, .6)) - .55 * ease(seg(lt, d * .72, d * .85)), blink=lt - 1.4)
        S3.wear(z)
        cam((lerp(1.0, .05, ease(u)), lerp(-2.9, -2.35, u), lerp(1.2, 1.5, u)), (lerp(-.22, -.18, u), 0, lerp(1.36, 1.42, u)), 24, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_green(S, T):
    """Green! Under the white coat a green shirt! His face lit green from the window in the bark, eyes like lamps; he runs round, shows with his claws coat, shirt; peeps in again."""
    G.light("dusk", 1)
    G.ground("winter")
    bk, peel = trunkwall(.95, 1.35)
    b = G.burghi()
    PL = K.light("POINT", (.0, .15, 1.45), 26, (.5, 1., .3), .15)
    K.light("AREA", (-1.6, -2.4, 2.0), 60, (1, .88, .66), 1., (-.5, 0, 1.2)).visible_glossy = False
    sn = snowfall(60, 11, ((-4, 4), (-1.6, 0), (0, 4)))

    def anim(t, lt, u):
        sn(t)
        s = T.amp(t, "B")
        peel(.92 + .02 * math.sin(lt * 3))
        PL.data.energy = 26 * (1 + .2 * math.sin(lt * 7))
        k = ease(seg(lt, .75, 1.05))
        place(b, lerp(-.52, -.62, k), lerp(.02, -.25, k), .05 * abs(math.sin(lt * 9)) * k, lerp(1.6, .35, k))
        C.act(t, s, look=(lerp(.2, .3, k), .1), wide=1., brow=.9, yaw=.1, tilt=.08 * math.sin(lt * 5), arms=(lerp(1.5, 2.2 + .4 * math.sin(lt * 8), k), lerp(1.2, 1.9 - .4 * math.sin(lt * 8), k)), blink=lt - 1.6)
        cam((lerp(-1.2, .8, ease(u)), lerp(-2.4, -2.8, u), lerp(1.55, 1.25, u)), (lerp(-.25, -.18, u), .2, lerp(1.34, 1.28, u)), 23, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_light(S, T):
    """His bark eats the light, even in the snow. The low sun sends golden grains through the bare wood; where they meet the trunk they sink into the bark, and each lights a small green lamp; the whole trunk begins to glow from inside, then the next, and the next."""
    G.light("dusk", 1)
    G.ground("winter")
    P = bare(17, (-3.0, -1.55, -.10, 1.35, 2.8), .9, 120)
    n = 150
    GR = W.Dots(n, (1, .50, .05), 2.4, "grn")
    LM = W.Dots(5 * 44, (.35, 1., .12), 2.6, "glm")
    q = random.Random(3)
    J = [(q.randrange(5), q.uniform(.4, 3.0), q.random(), q.uniform(-.7, .7), q.uniform(-1.4, -.2)) for _ in range(n)]
    LQ = [(i, q.uniform(.3, 3.2), q.uniform(-2.7, -.4)) for i in range(5) for _ in range(44)]
    LT = [K.light("POINT", (p[0], p[1] - .45, 1.3), 0, (.5, 1., .3), .2) for p in P]
    z = G.ziad((-.85, -.15, 0), .35)
    d = T.we(5) - T.w(5) + .3

    def anim(t, lt, u):
        pts, rr = [], []
        for i, zz, a, dy, dx in J:
            g = (a + lt * .55) % 1
            p1 = Vector((P[i][0] - .05, P[i][1] - .19, zz))
            p0 = p1 + Vector((-3.6, -1.9 + dy, 1.5))
            pts.append(p0.lerp(p1, g))
            rr.append(.016 * min(1, g * 5) * min(1, (1 - g) * 14))
        GR.set(pts, rr)
        lp, lr = [], []
        for i, zz, a in LQ:
            r = .055 * P[i][3] ** .7 * (1.1 - .10 * zz)
            k = ease(seg(lt, d * (.12 + .13 * i), d * (.12 + .13 * i) + .8))
            lp.append((P[i][0] + r * math.cos(a), P[i][1] + r * math.sin(a), zz))
            lr.append(.026 * k * (.7 + .3 * math.sin(lt * 5 + a * 9)) + .0001)
        LM.set(lp, lr)
        for i, L in enumerate(LT):
            L.data.energy = 13 * ease(seg(lt, d * (.12 + .13 * i), d * (.12 + .13 * i) + .8))
        hands(z, HANG, ((.50, -.20, 1.22, .6, .4), (-.32, -.12, 1.0, .1, .6)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.6, jaw=T.amp(t, "Z"), yaw=lerp(-.1, .40, seg(u, .3, .55)), blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(-1.6, 1.0, ease(u)), lerp(-3.0, -3.5, u), lerp(1.5, 1.35, u)), (lerp(-.35, .15, u), .5, lerp(1.38, 1.42, u)), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_eat(S, T):
    """He eats standing in the snow?! Burghi with a napkin, plate and fork before the trunk, tries to catch a ray of sun with the fork; it slips off; he bites into the empty fork."""
    G.light("winter", -1)
    G.ground("winter")
    bare(21, (-3.2, -2.0, .85, 2.1, 3.3), 1.1)
    b = G.burghi()
    PT = K.empty("pl", (0, 0, 0))
    V.lathe("pl", [(0, 0), (.10, 0), (.19, .025), (.185, .032), (.10, .012), (0, .012)], K.pbr("cre", G.CREAM, .3), PT, n=50)
    GL = K.prim("ico_sphere", "gl", K.pbr("ryb", (1, .78, .28), .4, emit=(1, .66, .14), es=4.), None, radius=.055, subdivisions=4)
    FK = K.empty("fk", (0, 0, 0))
    K.tube("fk", [(0, 0, 0), (0, 0, .20)], .010, G.GOLD(), FK)
    for x in (-.03, 0, .03):
        K.tube("fk", [(0, 0, .19), (x, 0, .23), (x, 0, .31)], .0055, G.GOLD(), FK)
    NP = K.mesh("np", [(-.17, 0, 0), (.17, 0, 0), (.20, -.03, -.18), (0, -.05, -.34), (-.20, -.03, -.18)], [(0, 1, 2, 3, 4)], K.pbr("nap", (.86, .30, .05), .9), bpy.data.objects["b_body"], smooth=False, loc=(0, -.315, .24))
    sn = snowfall(100, 13)
    d = T.we(6) - T.w(6) + .4

    def anim(t, lt, u):
        sn(t)
        s = T.amp(t, "B")
        c = abs(math.sin(lt * 5.5)) * (lt < d * .75)
        e = ease(seg(lt, d * .76, d * .88))
        place(b, -.18, -.10, 0, .25)
        C.act(t, s, look=(lerp(.35, 0, e), -.35), wide=.8, brow=lerp(.6, -.6, e), nod=.10, tilt=.08 * math.sin(lt * 4), arms=(lerp(1.9 - .5 * c, 2.5, e), 1.45), blink=lt - 1.1)
        G.hold(b, PT, -1, (.03, -.10, .06), (.10, 0, 0))
        G.hold(b, FK, 1, (-.04, -.06, .02), (lerp(.2, 1.1, e), lerp(-.9, -1.1, e), 0))
        p = PT.location
        GL.location = p + Vector((.10 * math.sin(lt * 5.5) * (1 - e), -.02, .06 + .16 * c + .5 * e))
        GL.scale = (1 - .3 * c, 1 - .3 * c, 1 + .4 * c)
        cam((lerp(1.1, -.6, ease(u)), lerp(-2.6, -2.4, u), lerp(1.55, 1.3, u)), (lerp(-.05, -.12, u), 0, lerp(1.22, 1.26, u)), 23, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_love(S, T):
    """And that is why the deer love his bark, when they are hungry. A trunk with rows of tooth marks, green shines in each; the shadow of two huge antlers glides over the snow and up the trunk, stops; a crunch; one more mark."""
    G.light("dusk", -1)
    G.ground("winter")
    bk, peel = trunkwall(.80, 1.25)
    peel(.0)
    gm = K.pbr("grl", (.18, .66, .05), .35, bump=.5, bscale=16, emit=(.12, .85, .04), es=.42)
    q = random.Random(4)
    BT = []
    for i in range(13):
        a, zz = q.uniform(-2.35, -.75), q.uniform(.55, 1.75)
        E = K.empty("bt", (.81 * math.cos(a), 1.25 + .81 * math.sin(a), zz))
        E.rotation_euler.z = a + PI / 2
        for k in range(4):
            K.prim("ico_sphere", "bt", gm, E, loc=((k - 1.5) * .045, 0, .02 * math.sin(k)), scale=(.019, .022, .085 * q.uniform(.7, 1.2)), subdivisions=3)
        BT.append(E)
    z = G.ziad((-1.05, .0, 0), .55)
    dk = K.pbr("shd", (.085, .080, .065), 1.)
    AN = K.empty("an", (0, 0, 0))
    out = []
    for s in (-1, 1):
        for P_ in ([(0, 0), (.16, .22), (.42, .42), (.52, .85)], [(.16, .22), (.10, .50), (.18, .78)], [(.42, .42), (.72, .55), (.80, .86)]):
            K.tube("an", [(s * x, -.01, zz) for x, zz in P_], .050, dk, AN, [1.2] + [1.] * (len(P_) - 2) + [.3])
    K.prim("ico_sphere", "an", dk, AN, loc=(0, 0, -.20), scale=(.17, .02, .24), subdivisions=4)
    for s in (-1, 1):
        K.prim("ico_sphere", "an", dk, AN, loc=(s * .26, 0, -.02), rot=(0, s * 1.0, 0), scale=(.07, .02, .19), subdivisions=4)
    SH = []                                     # the shadow lies on the round bark: every point is laid on the trunk
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    for c in list(AN.children):
        o = bpy.data.objects.new("sha", bpy.data.meshes.new_from_object(c.evaluated_get(dg)))
        bpy.context.scene.collection.objects.link(o)
        o.data.materials.clear()
        o.data.materials.append(dk)
        o.visible_shadow, c.hide_render = False, True
        M = np.array(c.matrix_local)
        v = np.array([c.co for c in o.data.vertices]) @ M[:3, :3].T + M[:3, 3]
        SH.append((o, v))

    def lay(cx, cz, s, roll):
        for i, (o, v) in enumerate(SH):
            x = cx + s * (v[:, 0] * math.cos(roll) + v[:, 2] * math.sin(roll))
            zz = cz + s * (v[:, 2] * math.cos(roll) - v[:, 0] * math.sin(roll))
            x = np.clip(x, -.797, .797)
            y = 1.25 - np.sqrt(.8 ** 2 - x ** 2) - .012 - .0006 * i + .05 * v[:, 1]
            o.data.vertices.foreach_set("co", np.stack([x, y, zz], 1).astype(np.float32).ravel())
            o.data.update()
    sn = snowfall(70, 15, ((-4, 4), (-1.6, 0), (0, 4)))
    d = T.we(7) - T.w(7) + .4

    def anim(t, lt, u):
        sn(t)
        k = ease(seg(lt, d * .25, d * .75))
        lay(lerp(1.5, .16, k), lerp(1.15, 1.32, k), .72, .10 * math.sin(lt * 2.4))
        for i, E in enumerate(BT):
            E.scale = (1, 1, 1) if i < 10 or lt > d * (.80 + .05 * (i - 10)) else (.001,) * 3
        hands(z, HANG, ((.48, -.26, 1.18, .5, .3), (-.32, -.12, 1.0, .1, .6)), ease(seg(lt, .05, .4)))
        K.face(z, brows=lerp(.3, .8, k), jaw=T.amp(t, "Z"), yaw=lerp(-.15, .45, ease(seg(lt, d * .3, d * .5))), blink=lt - 1.5)
        S3.wear(z)
        cam((lerp(-1.1, .75, ease(u)), lerp(-2.7, -3.0, u), lerp(1.25, 1.5, u)), (lerp(-.35, -.15, u), .3, lerp(1.30, 1.28, u)), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_where(S, T):
    """Deer? And where are they? Burghi turns once round himself; exactly when he looks left, three pairs of antlers sink behind the snowdrift on the right; when he looks right, they are up on the left."""
    G.light("winter", 1)
    G.ground("winter")
    bare(27, (-3.6, -2.6, 2.6, 3.6), 2.8)
    b = G.burghi()
    sn_ = K.pbr("snwp", (.94, .95, .91), .8, sss=.2)
    for x, w in ((-1.75, 1.15), (1.75, 1.15)):
        K.prim("ico_sphere", "dr", sn_, None, loc=(x, 1.0, -.10), scale=(w, .55, .72), subdivisions=5)
    D = [G.Deer((x, y, 0), a, .92, True) for x, y, a in ((-1.95, 1.75, .25), (-1.25, 1.95, .1), (1.45, 1.75, -.1), (2.15, 1.95, -.25))]
    sn = snowfall(100, 17)

    def anim(t, lt, u):
        sn(t)
        s = T.amp(t, "B")
        c = -math.cos(lt * 2.7)
        place(b, 0, -.15, 0, .8 * c)
        C.act(t, s, look=(.7 * c, .1), wide=.8, brow=-.3, yaw=.35 * c, nod=.02, arms=(1.4, 2.3), blink=lt - 1.2)
        for i, o in enumerate(D):
            sd = -1 if i < 2 else 1
            up = ease(seg(-c * sd, -.1, .55))
            o.E.location.z = lerp(-1.35, -.10, up)
            o.pose(t + i, look=(-.5 * sd, -.1), wide=.4, ears=.3, blink=lt - .5 - i * .4)
        cam((lerp(-.8, .6, ease(u)), lerp(-3.6, -3.2, u), lerp(1.7, 1.45, u)), (0, .5, lerp(1.18, 1.22, u)), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_recall(S, T):
    """You will see them soon. Remember this. Ziad ties a knot in the end of Burghi's paper; his look goes past us into the wood; the camera sinks to the snow: a line of split hoof prints leads to a small bush of shoots, and there it ends in stumps bitten off."""
    G.light("dusk", 1)
    G.ground("winter")
    bare(31, (-3.4, -2.3, 1.6, 2.8), 1.7)
    z = G.ziad((-.45, .25, 0), .15)
    hf = K.pbr("hpr", (.30, .42, .42), .9)
    for i in range(18):
        y = 1.6 - .27 * i
        x = .95 + .35 * math.sin(y * 1.1) + .10 * (1 if i % 2 else -1)
        for s in (-1, 1):
            K.prim("ico_sphere", "hp", hf, None, loc=(x + s * .032, y, .012), scale=(.026, .068, .012), subdivisions=3)
    q = random.Random(5)
    st = K.pbr("shs", (.42, .50, .10), .6, sss=.2)
    for i in range(12):
        x, y, h = .72 + q.uniform(-.34, .34), -1.05 + q.uniform(-.28, .28), q.uniform(.09, .20)
        K.prim("cylinder", "st", st, None, loc=(x, y, h / 2), rot=(q.uniform(-.1, .1), q.uniform(-.1, .1), 0), radius=.016, depth=h, vertices=14)
        K.prim("cylinder", "st", K.pbr("stt", (.72, .86, .36), .6, emit=(.4, .7, .1), es=.3), None, loc=(x, y, h), rot=(.3, .2, 0), radius=.0165, depth=.012, vertices=14)
    sn = snowfall(90, 19)
    d = T.we(9) - T.w(9) + .7

    def anim(t, lt, u):
        sn(t)
        k = ease(seg(lt, d * .45, d * .95))
        hands(z, HANG, ((.32, -.34, 1.28, .3, .1), (-.34, -.12, 1.0, .1, .6)), ease(seg(lt, .0, .3)))
        K.face(z, brows=lerp(.4, .0, k), lids=.05, jaw=T.amp(t, "Z"), yaw=lerp(.0, .42, ease(seg(lt, d * .35, d * .5))), pitch=.05 + .15 * k, blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(-.6, .35, k), lerp(-2.4, -2.9, k), lerp(1.55, .55, k)), (lerp(-.32, .62, k), lerp(.1, -.6, k), lerp(1.42, .18, k)), lerp(24, 21, k), roll=lerp(.05, -.06, u))
        return {}
    return anim
