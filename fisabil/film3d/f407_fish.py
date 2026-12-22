"""FILM 4, scene 7: the first witness is a fish. Her bones kept a diary; its last page says: spring.

Lines: 0 Z I call the first witness! | 1 B this is a fish! | 2 Z she died on the day of the crime, less than an hour after the hit | 3 B but she does not talk | 4 Z her bones talk. every year the bone draws a ring, like a tree | 5 B she has a diary! |
6 Z read us the last page | 7 B it says... spring | 8 Z yes. death came in spring | 9 B in spring? the time of eggs and little ones? (silence) | 10 Z and in her gills there are balls. look! | 11 B this is glass! | 12 Z it came down from the sky, like rain | 13 B the sky rained glass?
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
    from f402_crowd import place
    from f403_accused import stand
    from f406_line import bones, fossil, warm
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_glassrain",)
SOURCES = [(2, 2, "Uppsala University (2022)"), (4, 4, "Uppsala University (2022)"), (8, 8, "Nature (2022)"), (10, 12, "Nature (2022)")]
SKY = dict(top=(.02, .16, .14), mid=(.30, .42, .12), low=(1., .74, .22), sun=(.35, 1, .16))


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_call)), dict(t0=w(1) - .3, f=live(s_witness)), dict(t0=w(2) - .3, f=live(s_river)), dict(t0=w(3) - .3, f=live(s_mic)), dict(t0=w(4) - .3, f=live(s_rings)),
            dict(t0=w(5) - .3, f=live(s_diary)), dict(t0=w(6) - .3, f=live(s_last)), dict(t0=w(7) - .3, f=live(s_bloom)), dict(t0=w(8) - .3, f=live(s_field)), dict(t0=w(9) - .3, f=live(s_nest)),
            dict(t0=T.we(9) + .15, f=live(s_popcorn)), dict(t0=w(10) - .3, f=live(s_gills)), dict(t0=w(11) - .3, f=live(s_glass)), dict(t0=w(12) - .3, f=live(s_glassrain)), dict(t0=w(13) - .3, f=live(s_umbrella))]


def paddle(mat, belly, s=1., par=None):
    """A paddlefish: a long flat spoon for a nose. Swims towards -x. Returns (root, wiggle(t, amp))."""
    E = K.empty("pdl", (0, 0, 0), par)
    E.scale = (s,) * 3
    n, m = 70, 28
    prof = [(0, .012, .085), (.10, .014, .10), (.24, .018, .075), (.30, .05, .07), (.36, .11, .115), (.46, .135, .155), (.60, .125, .150), (.75, .085, .105), (.88, .045, .058), (1., .012, .02)]
    P = np.array(prof)
    v, f = [], []
    for i in range(n + 1):
        q = i / n
        h, w = np.interp(q, P[:, 0], P[:, 1]), np.interp(q, P[:, 0], P[:, 2])
        for k in range(m):
            a = 2 * PI * k / m
            v.append((-1.05 + 2.0 * q, w * math.sin(a), h * math.cos(a) - .10 * max(0, .30 - q) * 0 + (.10 * max(0, q - .85))))
    f = [(i * m + k, i * m + (k + 1) % m, (i + 1) * m + (k + 1) % m, (i + 1) * m + k) for i in range(n) for k in range(m)]
    O = [K.mesh("pb", v, f, mat, E)]
    def fin(pts, r=.0):
        c = len(pts)
        return K.mesh("pf", pts + [(x, y + .012, z) for x, y, z in pts], [tuple(range(c)), tuple(range(2 * c - 1, c - 1, -1))] + [(i, c + i, c + (i + 1) % c, (i + 1) % c) for i in range(c)], belly, E, smooth=False)
    O.append(fin([(.78, 0, .02), (1.02, 0, .26), (1.30, 0, .50), (1.22, 0, .30), (1.06, 0, .06), (1.14, 0, -.16), (1.10, 0, -.26), (.96, 0, -.08)]))
    O.append(fin([(.36, 0, .09), (.50, 0, .27), (.60, 0, .24), (.66, 0, .06)]))
    for q in (-1, 1):
        O.append(fin([(-.12, q * .12, -.06), (.02, q * .30, -.18), (.12, q * .28, -.16), (.05, q * .10, -.07)]))
        wh, bk = K.pbr("pew", (1, 1, 1), .06, coat=1.), K.pbr("pek", (.01, .01, .02), .04, coat=1.)
        O.append(K.prim("uv_sphere", "pe", wh, E, loc=(-.40, q * .088, .075), scale=(.046, .030, .046), segments=28, ring_count=20))
        O.append(K.prim("uv_sphere", "pp", bk, E, loc=(-.408, q * .110, .078), scale=(.026, .016, .028), segments=24, ring_count=16))
    K.tube("pm", [(-.44, -.085, -.035), (-.38, -.115, -.055), (-.28, -.135, -.045)], .007, K.pbr("pmm", (.10, .03, .05), .6), E)
    B = []
    for o in O[:4]:
        c = np.empty(len(o.data.vertices) * 3, np.float32)
        o.data.vertices.foreach_get("co", c)
        B.append((o, c.reshape(-1, 3).copy()))

    def wig(t, amp=.10, sp=5.):
        for o, c in B:
            d = c.copy()
            x = c[:, 0]
            d[:, 1] += amp * np.clip((x + .5) / 1.6, 0, 1) ** 1.4 * np.sin(sp * t - 3.2 * x) * 1.5
            o.data.vertices.foreach_set("co", d.ravel())
            o.data.update()
    return E, wig


def slabfish(loc, s=1., rot=0.):
    """The fossil witness, standing in her stone, dressed for the court."""
    E = K.empty("sbf", loc)
    E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
    r = random.Random(4)
    st = K.pbr("sbs", (.56, .42, .28), .9, bump=.9, bscale=12, col2=(.40, .28, .18), cscale=2.5)
    n = 90
    pts = []
    for k in range(n):
        a = 2 * PI * k / n
        q = (abs(math.cos(a)) ** 5 + abs(math.sin(a)) ** 5) ** (-1 / 5)
        q *= 1 + .05 * K.fbm(math.cos(a) * 3, math.sin(a) * 3, 2, 4)
        pts.append((1.02 * q * math.cos(a), .43 * q * math.sin(a) + .43))
    v = [(x, y, z) for y in (-.05, .10) for x, z in pts] + [(x * .97, -.075, .43 + (z - .43) * .95) for x, z in pts]
    f = [(k, (k + 1) % n, n + (k + 1) % n, n + k) for k in range(n)] + [(2 * n + k, 2 * n + (k + 1) % n, (k + 1) % n, k) for k in range(n)] + [tuple(range(2 * n, 3 * n)), tuple(range(2 * n - 1, n - 1, -1))]
    K.mesh("sl", v, f, st, E, smooth=False)
    m = bones()
    F = K.empty("ff", (.12, -.085, .44), E)
    K.tube("s0", [(-.32 + .1 * i, 0, .025 * math.sin(i * .9)) for i in range(11)], .017, m, F, taper=(1, .4))
    for i in range(12):
        h = .20 * math.sin(PI * (i + 1.5) / 14)
        for q in (-1, 1):
            K.tube("s1", [(-.27 + .075 * i, 0, 0), (-.23 + .075 * i, -.012, q * h * .6), (-.20 + .075 * i, 0, q * h)], .009, m, F, taper=(1, .7, .3))
    K.prim("ico_sphere", "s2", m, F, loc=(-.42, 0, 0), scale=(.16, .045, .125), subdivisions=5)
    K.prim("uv_sphere", "s3", m, F, loc=(-.72, .004, .02), scale=(.24, .028, .058), segments=40, ring_count=20)
    K.prim("uv_sphere", "s4", K.pbr("sbe", (.05, .03, .03), .8), F, loc=(-.45, -.035, .03), scale=(.034, .016, .036), segments=24, ring_count=16)
    for z, x in ((.30, .95), (-.20, .86)):
        for k in range(5):
            K.tube("s5", [(.68, 0, 0), (x - .03 * k, 0, z - .045 * k * (1 if z > 0 else -1))], .008, m, F, taper=(1, .5))
    for k in range(5):
        K.tube("s6", [(-.33 + .012 * k, -.03, -.10), (-.29 + .012 * k, -.045, 0), (-.33 + .012 * k, -.03, .10)], .007, m, F)
    # the bow tie
    rd = K.pbr("sbt", (.80, .02, .05), .35, coat=.6)
    for q in (-1, 1):
        K.prim("cone", "bt", rd, F, loc=(-.18, -.05, q * .055 - .10), rot=(0 if q > 0 else PI, 0, 0), radius1=.055, radius2=.012, depth=.09, vertices=24, bevel=.006)
    K.prim("uv_sphere", "bk", rd, F, loc=(-.18, -.055, -.10), scale=(.020, .02, .020), segments=20, ring_count=14)
    return E


def swampy(seed=73, n=34, r0=6.):
    h, P = Q.jungle(seed, n=n, r0=r0, **SKY)
    return h, P


def s_call(S, T):
    """The voice of a circus announcer."""
    h, P = swampy(73, 40)
    z = Q.ziad((0, 0, .22), .10)
    st = K.pbr("stp", (.40, .34, .24), .9, bump=1., bscale=8, col2=(.24, .30, .12), cscale=3)
    K.prim("ico_sphere", "rk", st, None, loc=(0, .1, -.12), scale=(.8, .7, .36), subdivisions=5)
    B = [Q.baby((x, y, 0), a, 1.) for x, y, a in ((-1.25, .75, .5), (1.35, .85, -.5), (-1.9, .3, .6), (2.0, .35, -.6))]
    # a megaphone made of one leaf
    v, f = [], []
    n = 40
    for r_, y in ((.028, 0.), (.05, -.12), (.10, -.26), (.19, -.40)):
        v += [(r_ * math.cos(2 * PI * k / n), y, r_ * math.sin(2 * PI * k / n)) for k in range(n)]
    M = K.mesh("mg", v, [(j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k) for j in range(3) for k in range(n)], K.pbr("mgl", (.12, .52, .10), .4, coat=.5, col2=(.40, .70, .10), cscale=6))
    warm(1.05, (0, .2, 1.4))

    def anim(t, lt, u):
        Q.sway(P, t)
        k = ease(seg(lt, .45, .8))
        hands(z, HANG, ((.13, -.36, 1.36, -.3, .9), (-.62, -.30, 1.70, .7, .2)), k)
        K.face(z, brows=.7, lids=0, jaw=T.amp(t, "Z"), yaw=.0, pitch=-.12, blink=lt - .4)
        M.location, M.rotation_euler = (.0, -.17, lerp(1.25, 1.50, k)), (-.05 * k + .3 * (1 - k), 0, .10)
        M.scale = (k + 1e-3,) * 3
        for i, (R, e) in enumerate(B):
            R.location.z = .05 * abs(math.sin(lt * 6 + i)) * (lt > 1)
        cam((lerp(-1.2, .3, ease(u)), lerp(-3.1, -2.7, u), lerp(1.45, 1.70, u)), (.0, 0, 1.42), 27, roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_witness(S, T):
    """She has dressed for it."""
    h, P = swampy(74, 30)
    stand((0, .55, 0))
    F = slabfish((0, .50, 1.03), .95)
    b = Q.burghi(True)
    warm(1., (0, .2, 1.3))
    lm = K.light("SPOT", (-.8, -3.2, 5), 700, (1, .92, .75), .4, (0, .5, 1.4), angle=26)

    def anim(t, lt, u):
        Q.sway(P, t)
        place(b, -1.15, -.30, 0, .75)
        k = seg(lt, .1, .3)
        C.act(t, T.amp(t, "B"), look=(.5, .3), wide=.5 * k, brow=1, yaw=-.15, tilt=.12 * k, arms=(.5, 1.6 * k), blink=lt - 1.)
        F.rotation_euler = (0, .03 * math.sin(lt * 4), -.05)
        cam((lerp(1.5, -.1, ease(u)), lerp(-3.6, -3.4, u), lerp(1.2, 1.45, u)), (-.25, .2, 1.32), 28, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_river(S, T):
    """The same fish, alive, on that morning. First the river jumps. Then the first drops of glass."""
    K.world((.10, .34, .24), .8)
    m = K.pbr("rvw", (.18, .52, .34), .9, emit=(.10, .42, .26), es=.55, col2=(.05, .30, .22), cscale=.4)
    K.prim("uv_sphere", "wt", m, None, scale=(30, 30, 30), segments=40, ring_count=24)
    K.terrain("bd", K.pbr("bdm", (.42, .32, .12), .95, bump=.8, bscale=12, col2=(.18, .26, .08), cscale=2), (30, 20), 150, lambda x, y: -1.5 + .35 * K.fbm(x * .4, y * .4, 3, 4))
    su = K.pbr("srf", (.70, .95, .75), .05, coat=1., emit=(.55, .95, .55), es=.9, bump=1., bscale=2.5)
    sf = K.terrain("sf", su, (40, 30), 130, lambda x, y: .10 * K.fbm(x * .7, y * .7, 7, 4))
    sf.location.z = 1.75
    g = K.pbr("wdm", (.05, .40, .08), .5, sss=.2, col2=(.20, .55, .05), cscale=3)
    r = random.Random(2)
    WD = []
    for i in range(46):
        x, y = r.uniform(-6, 6), r.uniform(.8, 7)
        v, f = Q.leaf("wd", L=r.uniform(.9, 2.1), W=.07, n=16, bend=.3, fold=.1)
        o = K.mesh("w", v, f, g, None, loc=(x, y, -1.55))
        o.rotation_euler = (-PI / 2 + r.uniform(-.2, .2), 0, r.uniform(0, 6))
        WD.append((o, o.rotation_euler.x, r.uniform(0, 6)))
    sk = K.pbr("pds", (.16, .34, .52), .28, coat=.6, bump=.15, bscale=40, col2=(.30, .52, .60), cscale=2.5)
    bl = K.pbr("pdb", (.62, .74, .72), .35, coat=.5)
    F, wig = paddle(sk, bl, 1.25)
    F2, wig2 = paddle(sk, bl, .75)
    gl = K.pbr("gls", (1, .55, .12), .04, coat=1., emit=(1, .32, .03), es=.9)
    G = [(K.prim("uv_sphere", "gb", gl, None, scale=(q_ := r.uniform(.02, .045),) * 3, segments=18, ring_count=12), r.uniform(-2.6, 2.6), r.uniform(-.9, 1.6), r.uniform(0, 1.2)) for _ in range(46)]
    bb = K.pbr("gbb", (.9, 1, .95), .03, coat=1., emit=(.6, .9, .8), es=.25)
    BB = [(K.prim("uv_sphere", "bb", bb, None, scale=(r.uniform(.008, .02),) * 3, segments=12, ring_count=8), r.uniform(-2, 2), r.uniform(-1, 1.5), r.uniform(0, 1)) for _ in range(40)]
    K.light("SUN", (0, 0, 0), 3.0, (.95, 1, .65), .05, (.25, .30, -.9))
    K.light("AREA", (-2, -4, 1.2), 240, (.7, 1, .85), 2.5, (0, 0, 0))
    k1 = T.w(2, 4) - T.w(2) + .3 if len(T.lines[2]["words"]) > 4 else 1.6

    def anim(t, lt, u):
        a = max(0, lt - k1)
        sh = math.exp(-2.2 * a) * math.sin(26 * a) * (a > 0)
        F.location, F.rotation_euler = (lerp(1.6, -.35, ease(u)), .15, .10 + .08 * math.sin(lt * 1.3) + .06 * sh), (.05 * math.sin(lt), .06 * math.sin(lt * 1.3), .05)
        wig(t, .09 + .06 * (a > 0), 5 + 4 * (a > 0))
        F2.location, F2.rotation_euler = (lerp(3.2, 1.2, u), 1.5, .55 + .06 * math.sin(lt * 1.6)), (0, .05, .1)
        wig2(t + 1, .10, 6)
        sf.location.z = 1.75 + .16 * sh
        for o, x0, ph in WD:
            o.rotation_euler.x = x0 + .10 * math.sin(lt * 1.4 + ph) + .25 * sh
        for o, x, y, d in G:
            q = max(0, a - d)
            o.location = (x + .05 * math.sin(q * 6), y, 1.72 - .95 * q if a > d else 9)
        for o, x, y, d in BB:
            o.location = (x, y, -1.4 + 3.1 * ((lt * .35 + d) % 1))
        cam((lerp(-1.6, .2, ease(u)), lerp(-3.4, -3.0, u), lerp(-.35, .25, u) + .04 * sh), (lerp(.35, -.15, u), 0, .22 + .04 * sh), 27, roll=lerp(-.09, .06, u) + .03 * sh)
        return {}
    return anim


def s_mic(S, T):
    """An interview. She will not comment."""
    h, P = swampy(75, 26)
    F = slabfish((.42, .15, .82), 1.15, -.12)
    K.prim("cylinder", "sm", K.pbr("smp", (.34, .16, .07), .8, bump=1., bscale=9), None, loc=(.42, .2, .40), radius=.55, depth=.84, vertices=60)
    b = Q.burghi(True)
    M = K.empty("mic")
    bk = K.pbr("mcb", (.02, .02, .03), .35, coat=.6)
    K.prim("cone", "m0", bk, M, loc=(0, 0, -.15), rot=(PI, 0, 0), radius1=.032, radius2=.018, depth=.26, vertices=28)
    K.prim("uv_sphere", "m1", K.pbr("mcg", (.70, .72, .76), .3, 1., bump=1., bscale=90), M, loc=(0, 0, .03), scale=(.062,) * 3, segments=36, ring_count=24)
    K.prim("torus", "m2", K.pbr("mcr", (.9, .08, .05), .3, coat=.6), M, major_radius=.050, minor_radius=.010, major_segments=36)
    warm(1., (0, .2, 1.3))

    def anim(t, lt, u):
        Q.sway(P, t)
        place(b, -1.02, -.35, 0, .62)
        d = ease(seg(lt, .25, .6)) * (1 - ease(seg(lt, .95, 1.2)))
        C.act(t, T.amp(t, "B"), look=(.5, .2), wide=.1, brow=.4, yaw=-.1, tilt=.10 * (1 - d), arms=(.3, 1.75), blink=lt - .7)
        M.location, M.rotation_euler = (-.64, -.36, 1.28), (.2, .75, 0)
        F.rotation_euler = (0, 0, -.12)
        cam((lerp(.6, -.45, ease(u)), lerp(-2.3, -2.6, u), lerp(1.1, 1.4, u)), (-.24, 0, 1.24), 29, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_rings(S, T):
    """A slice of bone. Each year: one more ring. Behind it the tree does the same."""
    Q.dusk(top=(.02, .06, .09), mid=(.05, .20, .16), low=(.40, .42, .14), sun=None)
    K.prim("cube", "tb", K.pbr("tbm", (.16, .08, .04), .75, coat=0., bump=.4, bscale=7, col2=(.26, .13, .06), cscale=2), None, loc=(0, 0, -.12), scale=(6, 4, .10), size=2)
    def disc(loc, R, cols, bark, n, seed, name):
        E = K.empty(name, loc)
        O = []
        m = [K.pbr(name + str(i), c, .55, bump=.25, bscale=30, coat=.2) for i, c in enumerate(cols)]
        for i in range(n, 0, -1):
            for w, k in ((0, 1.), (1, .22)):                                          # a wide pale band, a thin dark winter line
                q = R * (i - w * 0 - (.0 if w == 0 else .80)) / n
                v = []
                c = 100
                for j in range(c):
                    a = 2 * PI * j / c
                    d = q * (1 + .06 * K.fbm(math.cos(a) * 1.4 + seed, math.sin(a) * 1.4, 0, 4))
                    v.append((d * math.cos(a), d * math.sin(a), .0))
                h = .10 + .0035 * (n - i) * 2 + .0016 * w
                v += [(x, y, h) for x, y, _ in v]
                o = K.mesh("d", v, [tuple(range(c, 2 * c))] + [(j, (j + 1) % c, c + (j + 1) % c, c + j) for j in range(c)], m[w], E, smooth=False)
                O.append((o, i, w))
        if bark:
            K.prim("torus", "bk", bark, E, loc=(0, 0, .05), scale=(1, 1, 1.0), major_radius=R * 1.02, minor_radius=.055, major_segments=90)
        return E, O
    A, OA = disc((-.52, -.15, 0), .62, ((.93, .84, .66), (.48, .30, .18)), None, 7, 2, "bn")
    B_, OB = disc((1.05, .75, 0), .80, ((.80, .52, .26), (.38, .18, .07)), K.pbr("brk", (.20, .10, .05), .9, bump=1., bscale=14), 11, 7, "tr")
    pen = K.empty("pn")
    K.prim("cylinder", "p0", K.pbr("pn0", (1, .62, .05), .4, coat=.5), pen, loc=(0, 0, .40), radius=.032, depth=.58, vertices=6)
    K.prim("cone", "p1", K.pbr("pn1", (.92, .74, .50), .7), pen, loc=(0, 0, .055), rot=(PI, 0, 0), radius1=.032, radius2=.004, depth=.11, vertices=24)
    K.prim("cylinder", "p2", K.pbr("pn2", (.95, .25, .30), .6), pen, loc=(0, 0, .72), radius=.033, depth=.07, vertices=28)
    K.light("AREA", (-2.4, 1.5, 3), 210, (1, .78, .48), .8, (0, 0, 0))
    K.light("AREA", (2, -3, 3), 110, (.6, .9, 1), 1.6, (0, 0, 0))
    ks = T.w(4, 2) - T.w(4)
    kt = T.w(4, len(T.lines[4]["words"]) - 1) - T.w(4) + .1

    def anim(t, lt, u):
        q = 1.6 + 5.4 * seg(lt, ks, kt - .15)                                          # years drawn so far
        for o, i, w in OA:
            s = min(1, max(0, q - i + 1))
            s = s if i > 1 else 1
            k = (i - 1 + s) / i if s > 0 else 0
            o.scale = (max(k, 1e-3) if s > 0 else 1e-3, max(k, 1e-3) if s > 0 else 1e-3, 1 if s > 0 else 1e-3)
        R_ = .62 * min(7, q) / 7
        a = lt * 7.5
        pen.location, pen.rotation_euler = (-.52 + R_ * math.cos(a), -.15 + R_ * math.sin(a), .125), (.55 * math.sin(a) * -.3 + .25, .45, 0)
        k = ease(seg(lt, kt - .5, kt + .2))
        B_.rotation_euler.z = .3 * lt * .3
        cam((lerp(-1.2, .35, ease(u)), lerp(-1.9, -2.5, k), lerp(1.55, 2.0, k)), (lerp(-.50, .28, k), lerp(-.12, .25, k), .06), 30, roll=lerp(-.12, .07, u))
        return {}
    return anim


def diary(par=None, s=1.):
    """A small book bound in bone, with one opening cover: returns (root, cover)."""
    E = K.empty("dry", (0, 0, 0), par)
    E.scale = (s,) * 3
    cv = K.pbr("drc", (.86, .72, .50), .5, bump=.5, bscale=26, col2=(.66, .48, .28), cscale=5)
    pg = K.pbr("drp", (.98, .95, .86), .8, bump=.1, bscale=60)
    K.prim("cube", "d0", cv, E, loc=(.21, .012, 0), scale=(.215, .010, .28), bevel=.008, size=2)
    for i in range(6):
        K.prim("cube", "d1", pg, E, loc=(.205, -.004 - .006 * i, 0), scale=(.198 - .001 * i, .0026, .262), size=2)
    H = K.empty("hng", (0, -.045, 0), E)
    K.prim("cube", "d2", cv, H, loc=(.215, -.008, 0), scale=(.215, .010, .28), bevel=.008, size=2)
    K.prim("cube", "d3", pg, H, loc=(.205, .004, 0), scale=(.198, .003, .262), size=2)
    bn = bones()
    G = K.empty("em", (.215, -.024, 0), H)                                             # the little fish on the cover
    K.prim("ico_sphere", "e0", bn, G, loc=(-.05, 0, 0), scale=(.045, .010, .034), subdivisions=3)
    K.tube("e1", [(-.02, 0, 0), (.08, 0, 0)], .008, bn, G)
    for x in (0, .03, .06):
        for q in (-1, 1):
            K.tube("e2", [(x, 0, 0), (x + .014, 0, q * .032)], .005, bn, G)
    for q in (-1, 1):
        K.tube("e3", [(.08, 0, 0), (.115, 0, q * .036)], .008, bn, G)
    return E, H


def s_diary(S, T):
    """It was behind her fin the whole time."""
    h, P = swampy(76, 24)
    b = Q.burghi(True)
    D, H = diary(None, 1.25)
    F = slabfish((1.35, 1.0, .55), 1.0, -.35)
    K.prim("cylinder", "sm", K.pbr("smp", (.34, .16, .07), .8, bump=1., bscale=9), None, loc=(1.35, 1.05, .28), radius=.5, depth=.56, vertices=60)
    warm(1., (0, 0, 1.3))
    sp = K.pbr("dsp", (1, .85, .35), .4, emit=(1, .62, .12), es=4.)
    r = random.Random(3)
    SP = [(K.prim("ico_sphere", "sp", sp, None, subdivisions=1, radius=.012), r.uniform(0, 6.28), r.uniform(.25, .6), r.uniform(0, 1)) for _ in range(22)]

    def anim(t, lt, u):
        Q.sway(P, t)
        k = ease(seg(lt, .05, .35))
        place(b, -.18, 0, .05 * abs(math.sin(lt * 8)), .10)
        C.act(t, T.amp(t, "B"), look=(.1, .5 * k), wide=.45, brow=1, tilt=.08 * math.sin(lt * 5), arms=(lerp(.6, 1.9, k), lerp(.6, 1.9, k)), blink=lt - .9)
        D.location, D.rotation_euler = (-.46, -.50, lerp(.6, .96, k) + .05 * abs(math.sin(lt * 8))), (-.10, .05 * math.sin(lt * 5), .08)
        H.rotation_euler.z = -.25 * ease(seg(lt, .8, 1.2)) * (1 + .3 * math.sin(lt * 7))
        for o, a, s, j in SP:
            q = (lt * .8 + j) % 1
            o.location = (-.18 + s * (.6 + q) * math.cos(a), -.54, .96 + s * (.6 + q) * math.sin(a))
            o.scale = (math.sin(PI * q) + 1e-3,) * 3
        cam((lerp(-.9, .25, ease(u)), lerp(-2.0, -2.3, u), lerp(1.2, 1.45, u)), (.03, 0, 1.28), 29, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_last(S, T):
    """Ziad leans on the witness box. The accused holds his breath."""
    h, P = swampy(77, 28)
    stand((-.05, -.40, .02))
    z = Q.ziad((-.10, .15, 0), .22)
    V = Q.Volcano(.85)
    V.R.location, V.R.rotation_euler.z = (1.35, 1.3, 0), -.2
    warm(1., (0, .2, 1.4))

    def anim(t, lt, u):
        Q.sway(P, t)
        hands(z, ((.24, -.42, 1.14, .1, .3), (-.24, -.40, 1.14, .1, .3)), ((.24, -.42, 1.14, .1, .3), (-.34, -.42, 1.42, .3, .5)), ease(seg(lt, .3, .6)))
        K.face(z, brows=-.15, lids=-.15, jaw=T.amp(t, "Z"), yaw=lerp(.15, -.10, ease(u)), pitch=.03, blink=lt - .6)
        V.pose(t, smile=-.3, brow=.6, wide=.4, look=(-.8, 0), sq=-.06, arms=(1.6, 1.6), blink=lt - .4)
        cam((lerp(1.0, .2, ease(u)), lerp(-2.1, -2.3, u), lerp(1.3, 1.5, u)), (.20, .1, 1.40), 29, roll=lerp(-.07, .06, u))
        return {}
    return anim


def flower(loc, col, s=1., par=None, seed=1):
    """An old magnolia-like flower: (root, petals, stem scale)."""
    E = K.empty("flw", loc, par)
    E.scale = (s,) * 3
    pm = K.pbr("fp%d" % seed, col, .5, sss=.25, coat=.2, col2=tuple(min(1, x * .85 + .12) for x in col), cscale=2)
    K.tube("st", [(0, 0, 0), (.015, 0, .20), (0, 0, .40)], .012, K.pbr("fst", (.10, .42, .10), .5), E, taper=(1.3, .9))
    H = K.empty("fh", (0, 0, .40), E)
    K.prim("ico_sphere", "fc", K.pbr("fce", (1, .72, .08), .6, bump=1., bscale=40), H, loc=(0, 0, .03), scale=(.035, .035, .045), subdivisions=4)
    L = []
    for ring, (n, R) in enumerate(((5, .15), (7, .20))):
        for k in range(n):
            A = K.empty("fa", (0, 0, 0), H)
            A.rotation_euler.z = 2 * PI * k / n + .4 * ring
            B = K.empty("fb", (0, 0, 0), A)
            v, f = Q.leaf("p", L=R, W=R * .36, n=10, bend=-.35, fold=.15)
            o = K.mesh("pt", v, f, pm, B)
            L.append((B, ring))
    return E, H, L


def bloom(L, k):
    for B, ring in L:
        B.rotation_euler.x = lerp(1.45, .55 - .35 * ring, k)


def s_bloom(S, T):
    """The last page: no words. A flower."""
    K.world((.10, .16, .10), .5)
    K.prim("cube", "tb", K.pbr("dkt", (.14, .07, .04), .5, coat=.6, bump=.4, bscale=7, col2=(.24, .12, .06), cscale=2), None, loc=(0, 0, -.10), scale=(5, 4, .10), size=2)
    cv = K.pbr("drc", (.86, .72, .50), .5, bump=.5, bscale=26, col2=(.66, .48, .28), cscale=5)
    pg = K.pbr("drp", (.98, .94, .84), .85, bump=.12, bscale=50)
    ln = K.pbr("dln", (.55, .32, .18), .9)
    K.prim("cube", "c", cv, None, loc=(0, 0, .015), scale=(1.12, .78, .015), bevel=.01, size=2)
    n = 40
    for q in (-1, 1):
        for j in range(5):
            v = []
            for i in range(n + 1):
                x = i / n
                z = .035 + .10 * math.sin(PI * min(1, x * 1.05)) ** .7 * (1 - .45 * x) + .004 * j
                v += [(q * (x * (1.06 - .004 * j)), -.72, z), (q * (x * (1.06 - .004 * j)), .72, z)]
            K.mesh("pg", v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2)[::q] for i in range(n)], pg)
    r = random.Random(3)
    for k in range(9):                                                                # rings drawn on the left page: her earlier years
        rr = .07 + .055 * k
        if rr > .5:
            break
        K.tube("rg", [(-.53 + rr * math.cos(a) * (1 + .03 * math.sin(3 * a)), rr * math.sin(a), .150 + .0 * k - .02 * abs(rr * math.cos(a))) for a in np.linspace(0, 2 * PI, 30)], .004, ln)
    FL = [flower((.52 + x, y, .10), c, s, seed=i) for i, (x, y, s, c) in enumerate(((0, 0, 1.25, (.92, .10, .28)), (-.22, .20, .85, (1, .60, .04)), (.25, .17, .95, (.38, .14, .88)), (-.20, -.26, .70, (1, .25, .05)), (.27, -.24, .75, (.98, .94, .90))))]
    b = Q.burghi(True)
    K.light("AREA", (-2.0, -1.5, 2.6), 120, (1, .84, .58), .8, (.2, 0, .1))
    K.light("AREA", (2.4, 1.6, 2.2), 80, (.6, 1, .75), 1.2, (0, 0, .1))
    k1 = T.w(7, 1) - T.w(7) + .22

    def anim(t, lt, u):
        for i, (E, H, L) in enumerate(FL):
            k = ease(seg(lt, k1 - .15 + .10 * i, k1 + .30 + .10 * i))
            s = (1.25, .85, .95, .70, .75)[i]
            E.scale = (s * (.3 + .7 * k) * (k > 0) + 1e-3, s * (.3 + .7 * k) * (k > 0) + 1e-3, s * k + 1e-3)
            bloom(L, ease(seg(lt, k1 + .10 * i, k1 + .75 + .10 * i)))
            H.rotation_euler = (.10 * math.sin(lt * 2 + i), .10 * math.cos(lt * 1.7 + i), 0)
        place(b, .15, 1.75, -.45, 0)
        C.act(t, T.amp(t, "B"), look=(0, -.6), wide=.35 * seg(lt, k1, k1 + .2), brow=.9, nod=.25, arms=(.4, .4), blink=lt - .4)
        cam((lerp(-1.0, .55, ease(u)), lerp(-2.0, -1.9, u), lerp(1.7, 1.05, ease(u))), (lerp(.0, .30, u), .35, lerp(.25, .52, u)), 28, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_field(S, T):
    """A field in flower. The shade of something round goes over it."""
    Q.dusk(top=(.04, .30, .55), mid=(.30, .60, .62), low=(1., .84, .50), sun=(-.5, 1, .30))
    f_ = lambda x, y: .35 * K.fbm(x * .18, y * .18, 5, 4) + .02 * y
    K.terrain("gr", K.pbr("grs", (.14, .42, .05), .9, bump=1., bscale=16, col2=(.30, .55, .08), cscale=1.5), (50, 50), 160, f_)
    r = random.Random(8)
    cols = ((.90, .06, .22), (1, .55, .02), (.34, .10, .85), (1, .22, .03), (.95, .80, .72))
    proto = []
    for i, c in enumerate(cols):
        E, H, L = flower((0, 0, -30), c, 1., seed=i)
        bloom(L, 1.)
        bpy.context.view_layer.update()
        ms = [o for o in E.children_recursive if o.type in ("MESH", "CURVE")]
        proto.append([(o.data, E.matrix_world.inverted() @ o.matrix_world) for o in ms])
    FL = []
    for i in range(230):
        y = -1.9 + 9 * r.random() ** 1.6
        x = r.uniform(-1.1, 1.1) * (1.6 + .75 * (y + 2.2))
        A = K.empty("fi", (x, y, f_(x, y) - .02))
        s = r.uniform(.8, 1.5)
        A.scale = (s,) * 3
        A.rotation_euler.z = r.uniform(0, 6)
        for d, m in proto[i % 5]:
            o = bpy.data.objects.new("fo", d)
            bpy.context.scene.collection.objects.link(o)
            o.parent, o.matrix_local = A, m
        FL.append((A, r.uniform(0, 6)))
    R, e = Q.trike((1.0, 1.7, f_(1.0, 1.7) - .05), -.5, .95)
    B, eb = Q.baby((-.7, .7, f_(-.7, .7)), .3, 1.1)
    su = K.light("SUN", (0, 0, 0), 2.5, (1, .90, .66), .015, (.45, .5, -.74))
    d = Vector((.45, .5, -.74)).normalized()
    ob = K.prim("ico_sphere", "shd", K.pbr("shm", (.02, .01, .02), 1.), None, subdivisions=5, radius=3.4)
    ob.visible_camera = False
    pt = K.pbr("ptl", (1, .62, .74), .6, sss=.2)
    v, f = Q.leaf("pp", L=.07, W=.03, n=6, bend=.4, fold=.1)
    PT = [(K.mesh("pt", v, f, pt), r.uniform(-3, 3), r.uniform(-1.5, 3), r.uniform(0, 1), r.uniform(-3, 3)) for _ in range(44)]

    def anim(t, lt, u):
        w = .05 * math.sin(lt * 1.7)
        for A, ph in FL:
            A.rotation_euler.x, A.rotation_euler.y = .10 * math.sin(lt * 1.8 + ph * .3 + A.location.x), w
        q = seg(u, .18, 1.)
        ob.location = Vector((lerp(9, 0, q), .5, .5)) - d * 16
        k = seg(u, .45, .9)
        R.rotation_euler = (-.20 * k, 0, -.5 + .1 * math.sin(lt))
        B.rotation_euler.x = -.35 * k
        for o, x, y, a, s in PT:
            p = (lt * .22 + a) % 1
            o.location = (x + 2.2 * p, y, 2.2 - 1.9 * p + .15 * math.sin(lt * 2 + s))
            o.rotation_euler = (lt * s, lt * 2 + s, s)
        cam((lerp(-1.4, .1, ease(u)), lerp(-3.8, -3.3, u), lerp(.75, 1.25, u)), (.15, .6, .80), 25, roll=lerp(.06, -.05, u))
        return {}
    return anim


def egg(par, loc, s=1., col=(.92, .84, .66)):
    o = K.prim("uv_sphere", "eg", K.pbr("eg%d" % int(col[0] * 100), col, .5, coat=.2, bump=.3, bscale=30, col2=tuple(x * .62 for x in col), cscale=11), par, loc=loc, scale=(.15 * s, .15 * s, .21 * s), segments=40, ring_count=28)
    return o


def s_nest(S, T):
    """One egg moves. Somebody very new looks out, wearing the shell as a hat."""
    h, P = swampy(78, 26, 5.)
    tw = K.pbr("twg", (.34, .20, .08), .9, bump=.6, bscale=14, col2=(.50, .34, .14), cscale=4)
    r = random.Random(5)
    for i in range(130):
        a = r.uniform(0, 2 * PI)
        d, z = r.uniform(.72, .98), r.uniform(.02, .34)
        c = Vector((d * math.cos(a), d * math.sin(a), z))
        tg = Vector((-math.sin(a), math.cos(a), r.uniform(-.25, .25))) * r.uniform(.25, .45)
        K.tube("tw", [c - tg - c * .12 * 0, c + Vector((.04 * math.cos(a), .04 * math.sin(a), .03)), c + tg], r.uniform(.012, .024), tw)
    K.prim("cylinder", "nb", K.pbr("nbm", (.22, .30, .08), .95, bump=1., bscale=20), None, loc=(0, 0, .06), radius=.80, depth=.12, vertices=50)
    N = K.empty("nst")
    cs = ((.92, .84, .66), (.62, .84, .80), (.95, .72, .62))
    EG = [egg(N, (x, y, .30), s, cs[i % 3]) for i, (x, y, s) in enumerate(((-.42, .05, 1.05), (.40, .18, 1.1), (-.12, .42, 1.), (.28, -.32, .95), (-.32, -.34, .9), (.10, .10, 0.01)))]
    for i, o in enumerate(EG):
        o.rotation_euler = (.15 * math.sin(i), .2 * math.cos(i * 2), 0)
    # the open egg and its new owner
    sh = K.pbr("shl", (.62, .84, .80), .5, coat=.2, bump=.3, bscale=30, col2=(.36, .54, .52), cscale=11)
    A = K.empty("oe", (.03, .02, .32))
    low = K.prim("uv_sphere", "e0", sh, A, scale=(.21, .21, .27), segments=60, ring_count=40)
    zz = lambda x, y: .02 + .06 * abs(((math.atan2(y, x) * 9 / PI) % 2) - 1)
    K.keep(low, lambda c: c.z < zz(c.x, c.y) + .05)
    cap = K.prim("uv_sphere", "e1", sh, A, scale=(.215, .215, .27), segments=60, ring_count=40)
    K.keep(cap, lambda c: c.z > zz(c.x, c.y) + .08)
    R, e = Q.baby((0, 0, 0), 0, .78)
    b = Q.burghi(True)
    warm(1.05, (0, 0, .7))
    k1 = T.w(9, 1) - T.w(9) + .2

    def anim(t, lt, u):
        Q.sway(P, t)
        w = .10 * math.sin(lt * 26) * (1 - seg(lt, k1 - .1, k1 + .1)) * (lt > .15)
        A.rotation_euler.y = w
        k = ease(seg(lt, k1, k1 + .35))
        R.location = (.03, .02, lerp(-.42, .0, k) + .02 * math.sin(lt * 5) * k)
        R.rotation_euler = (0, .08 * math.sin(lt * 3), .3 * math.sin(lt * 1.6))
        cap.location = (0, 0, lerp(0, .62, k) + .02 * math.sin(lt * 5) * k)
        cap.rotation_euler = (0, lerp(0, .22, k) + .08 * math.sin(lt * 3), 0)
        place(b, -1.02, .55, -.25, .75)
        C.act(t, T.amp(t, "B"), look=(.6, -.5), wide=.25, brow=lerp(.6, .9, k), nod=.18, yaw=0, arms=(.4, .5), blink=lt - .8)
        cam((lerp(1.0, .15, ease(u)), lerp(-2.3, -2.6, u), lerp(1.05, 1.2, u)), (-.20, .10, .72), 28, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_popcorn(S, T):
    """In the first row, a small one stops eating. No sound."""
    h, P = swampy(79, 30)
    R, e = Q.baby((0, 0, 0), 0, 1.15)
    R2, e2 = Q.trike((-1.7, 1.5, 0), .3, .85)
    r = random.Random(3)
    bx = K.pbr("pbx", (.92, .10, .08), .6), K.pbr("pbw", (.98, .95, .90), .6)
    B = K.empty("box", (.02, -.50, .42))
    for i in range(12):
        a0, a1 = 2 * PI * i / 12, 2 * PI * (i + 1) / 12
        K.mesh("bs", [(.10 * math.cos(a0), .10 * math.sin(a0), -.14), (.10 * math.cos(a1), .10 * math.sin(a1), -.14), (.15 * math.cos(a1), .15 * math.sin(a1), .14), (.15 * math.cos(a0), .15 * math.sin(a0), .14)], [(0, 1, 2, 3)], bx[i % 2], B, smooth=False)
    cm = K.pbr("pcn", (1, .90, .62), .8, sss=.3)
    def corn(par, loc, s=1.):
        E = K.empty("cr", loc, par)
        for _ in range(4):
            K.prim("ico_sphere", "c0", cm, E, loc=(r.uniform(-.022, .022) * s, r.uniform(-.022, .022) * s, r.uniform(-.018, .018) * s), subdivisions=2, radius=.026 * s)
        return E
    for i in range(34):
        a, d = r.uniform(0, 6.28), .13 * math.sqrt(r.random())
        corn(B, (d * math.cos(a), d * math.sin(a), .13 + .05 * (1 - d / .13) + r.uniform(-.01, .02)))
    F = corn(None, (0, 0, 0), 1.1)
    warm(.85, (0, 0, .9))

    def anim(t, lt, u):
        Q.sway(P, t, .3)
        for x, p in e:
            p.location.z = lerp(0, .03, ease(u))
            x.scale.z = 1 if not .55 < lt < .66 else .1
        R.rotation_euler.x = lerp(.05, -.10, ease(u))
        a = max(0, lt - .35)
        z = .72 - 3.2 * a * a
        if z < .03:
            z = .03 + .08 * abs(math.sin((a - .46) * 12)) * math.exp(-5 * (a - .46))
        F.location = (.17 + .10 * min(a, .7), -.58, z)
        F.rotation_euler = (a * 5, a * 3, 0)
        cam((lerp(.45, .10, ease(u)), lerp(-2.0, -1.55, ease(u)), lerp(.75, .85, u)), (0, -.1, .74), 30, roll=lerp(.05, -.02, u))
        return {}
    return anim


def glassm():
    return K.pbr("glb", (.85, .26, .02), .03, coat=1., emit=(1, .20, .01), es=.30)


def s_gills(S, T):
    """Between the combs of the gill: amber beads."""
    K.world((.05, .10, .10), .6)
    bk = K.pbr("gbk", (.30, .07, .08), .7, bump=.6, bscale=5, col2=(.48, .14, .12), cscale=2, sss=.2)
    K.terrain("bg", bk, (9, 7), 90, lambda x, y: -.55 + .30 * K.fbm(x * .8, y * .8, 3, 4))
    cm = K.pbr("gcm", (.95, .62, .48), .4, coat=.5, sss=.3, col2=(.85, .38, .34), cscale=3)
    r = random.Random(6)
    CB = []
    for j in range(3):
        for i in range(24):
            x = -2.7 + .235 * i
            E = K.empty("cb", (x, -.95 + 1.05 * j, -.35))
            K.tube("c0", [(0, 0, 0), (.02, .10, .32), (.05, .32, .60), (.10, .66, .72)], .052, cm, E, taper=(1.3, 1, .75, .25))
            CB.append((E, x + j))
        K.tube("arc", [(-3, -.97 + 1.05 * j, -.38), (0, -.92 + 1.05 * j, -.32), (3, -.97 + 1.05 * j, -.38)], .13, cm)
    g = glassm()
    GB = []
    for i in range(42):
        s = r.uniform(.05, .11)
        o = K.prim("uv_sphere", "gb", g, None, scale=(s,) * 3, segments=36, ring_count=24)
        x, j = -2.6 + .235 * r.randrange(23) + .118, r.randrange(3)
        q = r.uniform(.1, .8)
        o.location = (x, -.95 + 1.05 * j + .05 + .45 * q, -.35 + .22 + .46 * q)
        GB.append((o, o.location.copy(), r.uniform(0, 6), s))
    K.light("AREA", (-2.5, -2, 3), 160, (1, .85, .65), .7, (0, 0, 0))
    K.light("AREA", (2.5, 1.5, 2.4), 120, (.4, .9, 1), 1.0, (0, 0, 0))
    L = K.light("POINT", (0, -.6, .9), 26, (1, .6, .25), .1)
    k1 = T.w(10, len(T.lines[10]["words"]) - 1) - T.w(10) + .3

    def anim(t, lt, u):
        for E, p in CB:
            E.rotation_euler.x = .07 * math.sin(lt * 2.2 - p * 1.1)
        for o, p, a, s in GB:
            o.location = p + Vector((0, .012 * math.sin(lt * 2 + a), .012 * math.cos(lt * 2.2 + a)))
        x = lerp(-1.3, .55, ease(u))
        L.location.x = x + .2
        z = lerp(1.75, .95, ease(seg(lt, 0, k1 + .3)))
        cam((x - .25, -1.25 - .5 * z, z), (x + .12, .12, .05), 32, roll=lerp(-.22, .12, u))
        return {}
    return anim


def s_glass(S, T):
    """One bead between two claws. In it: the whole court, upside down."""
    h, P = swampy(80, 26)
    b = Q.burghi(True)
    m = bpy.data.materials.new("rg")
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"].inputs
    p["Base Color"].default_value, p["Roughness"].default_value, p["IOR"].default_value = (1, .70, .28, 1), 0., 1.45
    p["Transmission Weight"].default_value = 1.
    G = K.prim("uv_sphere", "gg", m, None, scale=(.15,) * 3, segments=80, ring_count=60)
    warm(1.1, (0, 0, 1.3))
    K.light("AREA", (.6, 1.6, 2.4), 90, (1, .75, .4), .6, (.2, -.4, 1.35))

    def anim(t, lt, u):
        Q.sway(P, t)
        place(b, -.12, 0, 0, .06)
        C.act(t, T.amp(t, "B"), look=(.35, .1), wide=.55, brow=1, yaw=-.08, tilt=-.08, arms=(.4, 1.95), blink=lt - .7)
        G.location = (.30, -.52, 1.38 + .01 * math.sin(lt * 4))
        cam((lerp(-.5, .35, ease(u)), lerp(-2.0, -1.7, u), lerp(1.25, 1.42, u)), (.08, -.05, 1.30), 31, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_glassrain(S, T):
    """Beautiful, for one second."""
    Q.dusk(top=(.03, .01, .08), mid=(.42, .10, .10), low=(1., .46, .12), sun=None)
    h, P = Q.jungle(81, n=40, r0=5.5, sky=False)
    W = K.terrain("wt", K.pbr("wtr", (.03, .10, .12), .04, coat=1., bump=.5, bscale=3.), (14, 7), 90, lambda x, y: .02 * K.fbm(x, y, 3, 3))
    W.location = (0, .4, .05)
    g = glassm()
    r = random.Random(7)
    sm = K.prim("uv_sphere", "g0", g, None, segments=20, ring_count=14)
    sm.hide_render = True
    st = K.pbr("gst", (1, .4, .1), .3, emit=(1, .22, .02), es=1.1)
    N = []
    for i in range(230):
        o = bpy.data.objects.new("gr", sm.data)
        bpy.context.scene.collection.objects.link(o)
        s = r.uniform(.02, .055)
        o.scale = (s,) * 3
        q = K.prim("cone", "tr", st, None, radius1=s * .55, radius2=.0008, depth=.55, vertices=8) if i % 3 == 0 else None
        N.append((o, q, r.uniform(-4, 4), r.uniform(-2.4, 5), r.uniform(0, 1), r.uniform(1.0, 1.5)))
    rg = K.pbr("rgg", (.9, .7, .45), .1, coat=1., emit=(1, .5, .15), es=.5)
    RG = [(K.prim("torus", "rg", rg, None, major_radius=1., minor_radius=.02, major_segments=48, minor_segments=6), i * 6) for i in range(26)]
    F = [Q.trike((2.1, 2.4, 0), -.5, .95)]
    K.light("AREA", (-4, 5, 6), 1300, (1, .48, .16), 3., (0, 0, .6))
    K.light("AREA", (3, -5, 4), 520, (.6, .5, 1), 3., (0, 0, .8))

    def anim(t, lt, u):
        Q.sway(P, t, 1.6)
        for o, q, x, y, a, s in N:
            p_ = (lt * .75 * s + a) % 1
            z = 5.2 * (1 - p_) + .06
            o.location = (x + .5 * p_, y, z)
            if q:
                q.location = (x + .5 * p_ - .03, y, z + .30)
                q.rotation_euler = (0, -.095, 0)
        for o, i in RG:
            _, _, x, y, a, s = N[i]
            p_ = (lt * .75 * s + a) % 1 + (1 if (lt * .75 * s + a) % 1 < .5 else 0) - 1
            on = p_ >= 0 and abs(y - .4) < 3.2
            o.location = (x + .5, y, .085)
            k = .12 + .9 * max(0, p_)
            o.scale = (k * .5, k * .5, max(.05, 1 - 2 * p_) * .5) if on else (1e-4,) * 3
        F[0][0].rotation_euler.x = -.25 * ease(seg(u, .2, .5))
        cam((lerp(-1.1, .4, ease(u)), lerp(-3.9, -3.4, u), lerp(.6, 1.0, u)), (.2, .8, lerp(1.7, 1.15, ease(u))), 25, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_umbrella(S, T):
    """He opened an umbrella. He is not sure it is enough."""
    h, P = swampy(82, 28)
    b = Q.burghi(True)
    z = Q.ziad((.62, .10, 0), -.15)
    U = K.empty("umb")
    cA, cB = K.pbr("ua", (.95, .20, .45), .4, coat=.5), K.pbr("ub", (1, .80, .10), .4, coat=.5)
    n = 10
    for i in range(n):
        a0, a1 = 2 * PI * i / n, 2 * PI * (i + 1) / n
        v = [(0, 0, .34)]
        for q in (.3, .6, .85, 1.):
            for a in (a0, (a0 + a1) / 2, a1):
                e = .90 * q * (1 if a != (a0 + a1) / 2 else .955)
                v.append((e * math.cos(a), e * math.sin(a), .34 - .36 * q ** 2.1))
        K.mesh("ug", v, [(0, 1, 2), (0, 2, 3)] + [(1 + 3 * j + k, 4 + 3 * j + k, 5 + 3 * j + k, 2 + 3 * j + k) for j in range(3) for k in range(2)], cA if i % 2 else cB, U)
    K.prim("cylinder", "uh", K.pbr("uhm", (.75, .77, .82), .2, 1.), U, loc=(0, 0, -.18), radius=.014, depth=1.05, vertices=16)
    g = glassm()
    r = random.Random(9)
    D = [(K.prim("uv_sphere", "gb", g, None, scale=(.045,) * 3, segments=24, ring_count=16), r.uniform(-1.5, 1.6), r.uniform(-.8, .8), r.uniform(0, 1), r.uniform(0, 6.28)) for _ in range(54)]
    warm(1.05, (0, 0, 1.4))

    def anim(t, lt, u):
        Q.sway(P, t)
        k = ease(seg(lt, 0, .3))
        c = Vector((-.10, -.18, 2.02))
        place(b, -.35, -.05, 0, .05)
        C.act(t, T.amp(t, "B"), look=(.1, .9), wide=.6, brow=.8, tilt=.10, arms=(.4, 2.1), blink=lt - .8)
        U.location, U.rotation_euler = c, (.0, .10 + .03 * math.sin(lt * 5), lt * .4)
        U.scale = (lerp(.2, 1, k), lerp(.2, 1, k), 1)
        for o, x, y, a, f in D:
            p = lt * 1.1 + a
            q = p % 1
            d = math.hypot(x - c.x, y - c.y)
            if d < .86:                                                               # hits the umbrella and jumps off outward
                top = c.z + .34 - .36 * (d / .9) ** 2.1 + .05
                if q < .4:
                    o.location = (x, y, lerp(4.4, top, (q / .4) ** 1.5))
                else:
                    s = (q - .4) / .6
                    dx, dy = (x - c.x) / (d + .05), (y - c.y) / (d + .05)
                    o.location = (x + dx * 1.15 * s, y + dy * 1.15 * s, top + 1.5 * s - 3.6 * s * s)
            else:
                o.location = (x, y, lerp(4.4, .05, q ** 1.4)) if abs(x - .62) > .32 or abs(y - .1) > .35 else (x + 9, y, 0)
        hands(z, ((.10, -.10, 1.90, .4, .4), (-.12, -.10, 1.90, .4, .4)))
        K.face(z, brows=.5, lids=-.1, jaw=0, yaw=-.20, pitch=.05, blink=lt - .6)
        cam((lerp(.9, -.1, ease(u)), lerp(-3.4, -3.7, u), lerp(1.2, 1.5, u)), (.10, 0, 1.45), 27, roll=lerp(.09, -.06, u))
        return {}
    return anim
