"""FILM 25, scene 13: the old file. Another star that went without a word; how many drawers are empty?"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import lost as O
    import island as N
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
SOURCES = [(1, 1, "NASA"), (3, 3, "NASA"), (5, 5, "NASA"), (7, 7, "NASA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_rust)), dict(t0=w(0) - .3, f=live(s_file)), dict(t0=w(1) - .3, f=live(s_twenty)), dict(t0=g(1, .52), f=live(s_flare)), dict(t0=w(2) - .3, f=live(s_ask)), dict(t0=w(3) - .3, f=live(s_hubble)), dict(t0=g(3, .58), f=live(s_eye)),
            dict(t0=e(3) + .15, f=live(s_wall)), dict(t0=w(4) - .3, f=live(s_bed)), dict(t0=w(5) - .3, f=live(s_leave)), dict(t0=w(6) - .3, f=live(s_popcorn)), dict(t0=w(7) - .3, f=live(s_domes)), dict(t0=w(8) - .3, f=live(s_class))]


def rust():
    return mat("o_ru", (.34, .13, .04), .9, bump=1.2, bscale=9, col2=(.12, .16, .10), cscale=3)


def s_rust(S, T):
    """The oldest cabinet, iron, in the last corner. Two claws on the handle; it gives way with a jerk; dust and one moth."""
    O.back(2.8, seed=161, k=.6, w=30, h=6)
    r = rust()
    K.prim("cube", "cb", r, None, loc=(.35, 1.55, .95), scale=(.46, .42, .95), size=2, bevel=.025)
    B = []
    for i in range(4):
        E = K.empty("cbd", (.35, 1.12, .30 + .45 * i))
        K.prim("cube", "cb", r, E, scale=(.40, .02, .20), size=2, bevel=.015)
        K.prim("cube", "cb", O.IVOR(), E, loc=(0, -.025, .07), scale=(.12, .004, .04), size=2)
        K.tube("cb", [(-.10, -.02, -.05), (-.09, -.07, -.06), (.09, -.07, -.06), (.10, -.02, -.05)], .012, O.BRASS(), E)
        for s in (-1, 1):
            K.prim("cube", "cb", r, E, loc=(s * .38, .33, -.02), scale=(.012, .33, .16), size=2)
        B.append(E)
    b = O.burghi()
    D_ = W.Dots(420, (.70, .56, .34), .06, "o_ds")
    q = np.random.default_rng(3).random((420, 4))

    def anim(t, lt, u):
        k = ease(seg(u, .48, .60))
        j = .012 * math.sin(48 * lt) * (u < .48)
        B[2].location.y = 1.12 - .52 * k + j
        bu(T, t, lt, b, -.12 - .10 * k, .55 - .35 * k + j, PI - .55 - .5 * k, z=0, look=(.2, .1), wide=.4 + .6 * k, brow=-.8 + .4 * k, tilt=.10 - .35 * k, arms=(1.55, 1.55), blink=9)
        a = np.clip((u - .5) * 2.4 - .5 * q[:, 0], 0, 1)
        D_.set(np.column_stack([.35 + 1.5 * (q[:, 1] - .5) * (.4 + a), .75 - .8 * a * q[:, 2], 1.25 + .5 * (q[:, 3] - .4) * (.5 + 2 * a) - .3 * a]), .012 * np.sin(PI * a) * (.3 + q[:, 2]))
        cam((lerp(2.25, 1.75, u), lerp(-.75, -.95, u), lerp(1.45, 1.30, u)), (.05, .85, 1.05), 20, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_file(S, T):
    """Wait a moment, Ziad. I know this report! He blows on an old file and holds a yellowed print next to the new one: two black pictures with the same nothing."""
    O.back(2.8, seed=162)
    b = O.burghi()
    P1, s1 = O.photo(None, .34, .27, star=False, seed=1)
    P2, s2 = O.photo(None, .34, .27, star=False, seed=2)
    rg = [K.prim("torus", "rg", mat("o_pe", (.80, .30, .03), .4, coat=.6), P_, loc=(.034, -.008, .027), rot=(PI / 2, 0, 0), major_radius=.034, minor_radius=.0035, major_segments=40) for P_ in (P1, P2)]
    K.prim("cube", "ol", mat("o_old", (.62, .44, .18), .9), P2, loc=(0, .004, 0), scale=(.185, .002, .150), size=2)

    def anim(t, lt, u):
        k = ease(seg(u, .25, .5))
        bu(T, t, lt, b, 0, .45, .04, z=0, look=(.7 * math.sin(3 * lt), .2), wide=1, brow=.4, tilt=.06 * math.sin(3 * lt), arms=(lerp(1.3, 2.15, k), lerp(1.3, 2.15, k)), blink=lt - .8)
        bpy.context.view_layer.update()
        for P_, s in ((P1, -1), (P2, 1)):
            P_.location, P_.rotation_euler = O.claw(s) + Vector((s * .05, -.05, .12)), (.05, .10 * s + .05 * math.sin(4 * lt + s), s * -.12)
        cam((lerp(-.35, .15, u), lerp(-1.60, -1.30, u), lerp(1.12, 1.20, u)), (0, .4, 1.18), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_twenty(S, T):
    """A star as heavy as twenty-five suns. A huge old see-saw on the parquet: on one end sit five rows of little suns, on the other end one great star; the board stands level and creaks."""
    O.back(4.2, seed=163, w=14, h=7, k=.9)
    BD = K.empty("ssw", (0, 1.7, .55))
    K.prim("cube", "ss_", O.WOOD(0), BD, scale=(1.95, .30, .035), size=2, bevel=.012)
    K.prim("cone", "ss_", O.EMER(), None, loc=(0, 1.7, .26), rot=(0, 0, PI / 4), radius1=.36, radius2=.05, depth=.54, vertices=4)
    SR = O.Star((-1.28, 0, .74), .70, es=.55, par=BD)
    SS = [O.Star((1.28 + .235 * (i % 5 - 2), .05 * ((i // 5) % 2), .035 + .115 + .22 * (i // 5)), .115, es=.55, flames=10, par=BD) for i in range(25)]
    b = O.burghi()

    def anim(t, lt, u):
        a = .10 * math.exp(-2.5 * lt) * math.cos(6 * lt) + .012 * math.sin(2 * lt)
        BD.rotation_euler.y = a
        SR.set(t, (.7, .2), .1, .05, lt - 1.2, 1, 1, brow=-.4)
        for i, s in enumerate(SS):
            s.set(t + i, (-.7, .1), .4, .15 + .1 * math.sin(6 * t + i), (lt * 1.0 + .37 * i) % 3.1 - .1, 1, 1)
        bu(T, t, lt, b, .02, 1.15, .05, z=.62 * 0, look=(.8 * math.sin(2.5 * lt), .4), wide=.7, brow=.3, tilt=.12 * math.sin(2.5 * lt), arms=(1.6, 1.6), blink=lt - 1.0)
        cam((lerp(-1.1, .55, ease(u)), lerp(-1.75, -1.55, u), lerp(1.35, 1.15, u)), (lerp(-.10, .10, u), 1.6, lerp(.95, 1.0, u)), 18, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_flare(S, T):
    """It flared up in the year two thousand and nine, then it was gone. In the black: it swells to a fierce gold, all its flames upright... and there is only a place with no star; its flames float on for a moment."""
    O.space()
    st = O.stars(1000, 164)
    SR = O.Star((0, 2.9, 0), .75, es=.75, flames=26)
    l = K.light("POINT", (0, 1.7, .3), 0, (1, .7, .3), .5)
    FL = [K.tube("ffl", [(0, 0, 0), (.02, 0, .10), (-.02, 0, .20), (.01, 0, .30)], .035, SR.fm, None, [1, 1, .6, .05]) for _ in range(26)]

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .05, .42))
        o_ = u > .55
        s = .75 * (1 + .45 * k) * (1 - .97 * ease(seg(u, .48, .55)))
        SR.E.scale = (s,) * 3
        SR.set(t * (1 + k), (0, .1), k, .2 + .8 * k, 9, 1 + 1.8 * k, 1 + .8 * k, brow=-.8 * k, tilt=.04 * math.sin(40 * lt) * k)
        for o in O.under(SR.E):
            o.hide_render = o_
        for i, o in enumerate(FL):
            a = 2 * PI * i / 26
            p = seg(u, .50, .98)
            r = 1.25 + 1.0 * p
            o.location, o.rotation_euler = (r * math.sin(a), 2.9, r * math.cos(a)), (0, a + .8 * p, 0)
            o.scale = ((1 - p) ** .7 if u > .50 else .001,) * 3
        cam((lerp(-.6, .3, u), lerp(-1.7, -1.3, u), lerp(.35, -.1, u)), (0, 2.9, 0), 21, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_ask(S, T):
    """And did you find it? He pops up out of the old cabinet's top drawer among yellow files, a paper on his head."""
    O.back(2.8, seed=165, w=11, h=6)
    r = rust()
    for z, h in ((.42, .42), ):
        K.prim("cube", "cb", r, None, loc=(0, .75, z), scale=(.62, .44, h), size=2, bevel=.025)
    for s in (-1, 1):
        K.prim("cube", "cb", r, None, loc=(s * .60, .75, .98), scale=(.02, .44, .16), size=2, bevel=.008)
        K.prim("cube", "cb", r, None, loc=(0, .75 + s * .42, .98), scale=(.62, .02, .16), size=2, bevel=.008)
    K.prim("cube", "cb", O.IVOR(), None, loc=(0, .30, 1.02), scale=(.16, .006, .05), size=2)
    K.tube("cb", [(-.16, .30, .90), (-.14, .22, .88), (.14, .22, .88), (.16, .30, .90)], .015, O.BRASS())
    q = random.Random(4)
    for i in range(26):
        x = q.uniform(-.54, .54)
        if abs(x) < .24:
            continue
        K.prim("cube", "fi", (mat("o_old", (.62, .44, .18), .9), O.IVOR(), O.EMER())[i % 3], None, loc=(x, q.uniform(.45, 1.05), 1.08 + q.uniform(-.03, .06)), rot=(q.uniform(-.2, .2), q.uniform(-.2, .2), 0), scale=(.12, .004, .12), size=2)
    b = O.burghi()
    HP = K.prim("cube", "fi", O.IVOR(), None, scale=(.17, .12, .003), size=2)

    def anim(t, lt, u):
        k = 1 - (1 - seg(lt, .05, .45)) ** 3
        z = lerp(-.55, .52, k) + .05 * math.exp(-4 * lt) * math.sin(18 * lt)
        bu(T, t, lt, b, 0, .75, .08, z=z, look=(.0, .1), wide=.9, brow=.5, tilt=.06 * math.sin(4 * lt), arms=(1.8, 1.8), blink=lt - 1.0)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        HP.location, HP.rotation_euler = H @ Vector((.03, .0, .50)), (.12, .16 + .05 * math.sin(5 * lt), .3)
        cam((lerp(.45, -.15, u), lerp(-1.65, -1.35, u), lerp(1.35, 1.50, u)), (0, .6, lerp(1.25, 1.45, u)), 20, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_hubble(S, T):
    """The Hubble telescope looked at its place. The silver tube floats over the green rim of the Earth, opens its lid and swings round to a black spot between the stars."""
    O.space()
    st = O.stars(1200, 166)
    import f2504_witness as f4
    EA = f4.globe((.8, 9.5, -8.8), 8.)
    HB = O.Hubble((0, 2.9, .15), .80)
    K.light("AREA", (-2.4, -1.0, 2.6), 170, (1, .86, .60), 1.4, (0, 2.9, .1))
    K.light("AREA", (2.6, 1.2, -1.0), 60, (.60, 1, .72), 1.0, (0, 2.9, .1))

    def anim(t, lt, u):
        st(t)
        EA.rotation_euler.z = .02 * t if hasattr(EA, "rotation_euler") else 0
        HB.E.rotation_euler = (lerp(.10, -.25, ease(u)), .10 * math.sin(.7 * lt), lerp(1.25, .35, ease(u)))
        HB.E.location.z = .15 + .05 * math.sin(1.1 * lt)
        cam((lerp(-1.3, .4, ease(u)), lerp(-.8, -.4, u), lerp(.9, .30, u)), (0, 2.9, .12), 19, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_eye(S, T):
    """...and found darkness. Through the eyepiece: a round window full of stars; in the middle, where the pencil ring is, nothing at all; and in the nothing two blinking robot eyes for a second."""
    O.space(.5)
    q = np.random.default_rng(7)
    n = 900
    P = np.column_stack([q.uniform(-2.6, 2.6, n), np.full(n, 5.0), q.uniform(-1.8, 1.8, n)])
    P = P[np.hypot(P[:, 0], P[:, 2]) > .46]
    m = len(P) // 2
    D1, D2 = W.Dots(m, (1, .60, .20), 3., "o_s1"), W.Dots(len(P) - m, (.80, 1, .70), 2.6, "o_s2")
    r_ = .006 + .030 * q.random(len(P)) ** 5
    n2 = 100
    v = []
    for i in range(n2):
        a = 2 * PI * i / n2
        v += [(.80 * math.cos(a), 1.6, .80 * math.sin(a)), (6 * math.cos(a), 1.6, 6 * math.sin(a))]
    K.mesh("msk", v, [(2 * i, 2 * i + 1, 2 * ((i + 1) % n2) + 1, 2 * ((i + 1) % n2)) for i in range(n2)], O.DARK(), None, smooth=False)
    K.prim("torus", "msk", O.BRASS(), None, loc=(0, 1.58, 0), rot=(PI / 2, 0, 0), major_radius=.83, minor_radius=.05, major_segments=120)
    RG = K.prim("torus", "rg", K.pbr("o_rg9", (.80, .30, .03), .5, emit=(1, .32, .01), es=.7), None, loc=(0, 4.9, 0), rot=(PI / 2, 0, 0), major_radius=.42, minor_radius=.012, major_segments=100)
    O.key(.8, (0, 1.6, 0))
    EY = [K.prim("uv_sphere", "ey", K.pbr("o_ey9", (.9, .86, .7), .4, emit=(1, .92, .70), es=.7), None, loc=(s * .12, 4.95, 0), scale=(.085, .02, .10), segments=30, ring_count=20) for s in (-1, 1)]
    EP = [K.prim("uv_sphere", "ey", O.DARK(), None, loc=(s * .12, 4.92, 0), scale=(.040, .02, .052), segments=24, ring_count=16) for s in (-1, 1)]

    def anim(t, lt, u):
        s = r_ * (1 + .25 * np.sin(2.4 * t + 9 * P[:, 0]))
        D1.set(P[:m], s[:m])
        D2.set(P[m:], s[m:])
        k = ease(seg(u, .58, .64)) - ease(seg(u, .90, .95))
        b_ = .06 if .76 < u < .79 else 1
        for i, (a, c) in enumerate(zip(EY, EP)):
            a.scale.z, c.scale.z = max(.001, .10 * k * b_), max(.001, .052 * k * b_)
            c.location.x = (-1, 1)[i] * .12 + .035 * math.sin(5 * lt)
            a.hide_render = c.hide_render = k <= .01
        cam((lerp(.10, -.04, u), lerp(-.7, -.25, u), lerp(.06, -.02, u)), (0, 3, 0), 20, roll=lerp(-.15, .10, u))
        return {}
    return anim


def s_wall(S, T):
    """One drawer slides open: empty. Then ten. Then a whole wall, wave after wave up to the ceiling, all empty."""
    A.air("office", .8, (0, 1.5, 1.5))
    O.parquet()
    K.prim("cube", "wl", O.WOOD(2), None, loc=(0, 3.4, 3.0), scale=(7, .05, 4), size=2)
    DR = []
    q = random.Random(2)
    for i in range(15):
        for j in range(9):
            D9 = O.Drawer((.62 * (i - 7), 2.6, .36 + .52 * j), .58, .48, .62, m=(i + j) % 3)
            DR.append((D9, math.hypot(i - 7, j - 2) + q.uniform(-.4, .4), (i, j) == (7, 2)))
    for x in (-1.6, 1.6):
        O.lamp((x, 1.2, 3.1), 1.1, 70)
    K.light("AREA", (0, -1.8, 3.6), 120, (1, .82, .54), 2, (0, 2.6, 1.6)).visible_glossy = False

    def anim(t, lt, u):
        for d, r, f in DR:
            t0 = .10 if f else .34 + .058 * r
            k = seg(u, t0, t0 + .10)
            d.set(ease(k) * (1 + .10 * math.sin(PI * k)) * .85, .6 * math.sin(60 * lt) * (0 < k < 1))
        cam((lerp(.0, -.9, ease(u)), lerp(.3, -2.4, ease(u)), lerp(1.55, 1.7, u)), (0, 2.6, lerp(1.35, 1.95, ease(u))), 20, roll=lerp(.03, -.07, u))
        return {}
    return anim


def s_bed(S, T):
    """All these drawers are empty! Who slept in them? One drawer from above: a tiny made bed, a pillow with the print of a round head, a night cap on the post; Burghi lifts the blanket and looks under it."""
    O.back(1.9, seed=168, k=.7, w=10, h=6)
    DR = O.Drawer((0, 1.86, .62), 1.10, .46, 1.05)
    DR.set(1)
    B_ = DR.B
    K.prim("cube", "bd", mat("o_mt2", (.80, .70, .46), .9, sss=.1), B_, loc=(0, .52, -.06), scale=(.48, .46, .07), size=2, bevel=.04)
    K.prim("uv_sphere", "bd", O.IVOR(), B_, loc=(0, .84, .06), scale=(.24, .12, .055), segments=50, ring_count=30)
    n, m = 26, 18
    f = [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)]
    BK = K.mesh("bk", [(0, 0, 0)] * (n * m), f, mat("o_bk9", (.60, .28, .04), .95, bump=1., bscale=60, sss=.08), B_)
    BK.modifiers.new("s", "SOLIDIFY").thickness = .02
    b = O.burghi()

    def anim(t, lt, u):
        k = ease(seg(u, .40, .65))
        V_ = []
        for i in range(n):
            for j in range(m):
                x, y = -.47 + .94 * i / (n - 1), .08 + .62 * j / (m - 1)
                q = max(0, 1 - (n - 1 - i) / 12) * (j / (m - 1))
                V_.append((x - .12 * k * q, y - .10 * k * q, .035 + .008 * math.sin(9 * x + 7 * y) + .30 * k * q ** 1.5))
        A.put(BK, np.array(V_))
        bu(T, t, lt, b, .82, .72, -.85, z=.05, look=(-.7, -.6), wide=.9, brow=-.2, tilt=-.14, nod=.28, arms=(1.45 + .25 * k, 1.0), blink=lt - .8)
        cam((lerp(-.85, -.35, u), lerp(-.95, -.65, u), lerp(1.65, 1.50, u)), (lerp(.05, .22, u), 1.05, lerp(.72, .82, u)), 20, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_leave(S, T):
    """Perhaps many stars go like this, without a sound, without goodbye. Stars with travel cases tip toe in single file over the crest of a dark hill; each puts out its own light like a lamp and steps off the edge."""
    K.world((.0020, .0026, .0020), 1.)
    st = O.stars(800, 169, up=True)
    K.terrain("hil", mat("o_hl2", (.030, .040, .018), .95, bump=1., bscale=8), (16, 10), 120, lambda x, y: -.9 + 1.0 * math.exp(-((y - 4) / 2.2) ** 2) * (1 - .035 * x * x) + .03 * math.sin(3 * x) * math.cos(2 * y))
    ZZ = lambda x: -.9 + 1.0 * (1 - .035 * x * x) + .03 * math.sin(3 * x) * math.cos(8)
    L_ = []
    for i in range(6):
        s = O.Star((0, 0, 0), .30, es=.75, flames=16)
        s2 = [K.tube("lg", [(0, 0, 0)] * 5, .020, mat("o_br", (.46, .12, .008), .7, bump=.8, bscale=30)) for _ in range(2)]
        sh = [K.prim("uv_sphere", "lg", O.WOOD(2), None, scale=(.06, .045, .03), segments=20, ring_count=14) for _ in range(2)]
        c = O.case(.55, ((.42, .22, .05), (.05, .22, .12), (.34, .10, .02))[i % 3])
        l = K.light("POINT", (0, 0, 0), 14, (1, .56, .16), .25)
        L_.append((s, s2, sh, c, l, i))
    K.light("AREA", (-4, -2, 5), 50, (.70, 1, .74), 2, (0, 4, 0)).visible_glossy = False

    def anim(t, lt, u):
        st(t)
        for s, lg, sh, c, l, i in L_:
            x = -3.3 + 1.05 * i + 1.9 * u
            on = 1 - ease(seg(x, 1.55, 1.95))
            ph = 9 * lt + 1.3 * i
            z = ZZ(x) + .52 + .03 * abs(math.sin(ph)) - 1.8 * max(0, x - 2.2) ** 2
            s.E.location = (x, 4, z)
            s.set(t + i, (.6, -.1), 0, .03, .5 * on + .09 if on < .9 else (lt + .4 * i) % 3, max(.015, on), max(.02, on), brow=-.3, yaw=.55, tilt=.08 * math.sin(ph))
            for j, (o, h) in enumerate(zip(lg, sh)):
                q = (-1) ** j
                F = Vector((x + q * .08 + .07 * math.cos(ph + j * PI), 3.98, z - .52 + .025 + .09 * max(0, math.sin(ph + j * PI))))
                P_ = Vector((x + q * .08, 4, z - .27))
                A.pts(o, [tuple(P_.lerp(F, r / 4)) for r in range(5)])
                h.location = F + Vector((.03, 0, 0))
            c.location, c.rotation_euler = (x + .30, 3.86, z - .36 + .015 * math.sin(2 * ph)), (0, .12 * math.sin(ph), 0)
            l.location, l.data.energy = (x, 3.3, z + .1), 14 * on
        cam((lerp(-1.1, .5, u), lerp(-.3, .3, u), lerp(.45, .75, u)), (lerp(-.35, .55, u), 4, .62), 22, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_popcorn(S, T):
    """And we only wait for the ones that explode! He sits alone in a row of a hundred empty theatre seats under the open sky, a bag of popcorn, and looks up."""
    O.space(.6)
    st = O.stars(1200, 170, up=True)
    se, sd = mat("o_se", (.32, .045, .012), .9, sss=.05), O.GOLD()
    K.prim("cube", "fl", O.WOOD(2), None, loc=(0, 4, -.08), scale=(8, 8, .05), size=2)
    for j in range(7):
        for i in range(-8, 9):
            x, y, z = .72 * i + .18 * (j % 2), .7 + .95 * j, .16 * j
            if j == 0 and i == 0:
                x0 = x
            K.prim("cube", "se", se, None, loc=(x, y + .20, z + .62), rot=(-.12, 0, 0), scale=(.27, .055, .36), size=2, bevel=.05)
            K.prim("cube", "se", se, None, loc=(x, y, z + .30), scale=(.26, .22, .05), size=2, bevel=.035)
            K.prim("cube", "se", sd, None, loc=(x + .36, y, z + .46), scale=(.03, .22, .025), size=2, bevel=.012)
        K.prim("cube", "fl", O.WOOD(1), None, loc=(0, .7 + .95 * j, .08 * j - .02), scale=(7, .48, .08 * j + .02), size=2)
    b = O.burghi()
    BG = K.empty("pop", (0, 0, 0))
    V.lathe("po_", [(.085, 0), (.115, .22), (.11, .22), (.08, .01), (0, .01)], O.EMER(), BG, n=40)
    q = random.Random(2)
    pc = mat("o_pc", (.92, .76, .44), .8, bump=1.5, bscale=40, sss=.3)
    for i in range(26):
        a, r = q.uniform(0, 6.28), .09 * q.random() ** .5
        K.prim("ico_sphere", "po_", pc, BG, loc=(r * math.cos(a), r * math.sin(a), .22 + .05 * q.random()), subdivisions=3, radius=.028)
    K.light("AREA", (-2.2, -1.8, 3.2), 100, (1, .80, .50), 1.2, (0, 1, .8)).visible_glossy = False
    K.light("AREA", (4, 7, 5), 160, (.62, 1, .72), 2, (0, 3, .6)).visible_glossy = False

    def anim(t, lt, u):
        st(t)
        bu(T, t, lt, b, 0, .58, .05, z=-.03, look=(.1, .85), wide=.3, brow=-.4, nod=-.18, tilt=.05 * math.sin(2 * lt), arms=(1.5, 1.35 + .5 * abs(math.sin(2.4 * lt))), blink=lt - .9)
        bpy.context.view_layer.update()
        BG.location = O.claw(-1) + Vector((.06, -.10, -.10))
        cam((lerp(.35, -.55, ease(u)), lerp(-1.25, -2.3, ease(u)), lerp(1.05, 1.75, ease(u))), (0, lerp(.6, 1.8, ease(u)), lerp(1.05, .95, u)), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_domes(S, T):
    """That is why scholars now count the stars, to know who is missing. Three observatory domes on a ridge, slits open; in front the three of them with long lists, pencils going up and down."""
    K.world((.0022, .0028, .0022), 1.)
    st = O.stars(1300, 171, up=True)
    K.terrain("hil", mat("o_hl2", (.030, .040, .018), .95, bump=1., bscale=8), (20, 14), 120, lambda x, y: -.05 + .9 * seg(y, 3, 7) + .05 * math.sin(2 * x + y))
    w_ = mat("o_dm", (.74, .66, .46), .4, coat=.5)
    TP = []
    for i, (x, y, s) in enumerate(((-3.6, 6.4, 1.25), (-1.0, 8.2, 1.5), (4.6, 7.2, 1.2))):
        E = K.empty("dom", (x, y, .62))
        E.scale = (s,) * 3
        K.prim("cylinder", "dm", w_, E, loc=(0, 0, .35), radius=.86, depth=.9, vertices=70)
        R_ = K.empty("dor", (0, 0, .82), E)
        n, m = 60, 16
        v = [(.90 * math.cos(PI / 2 * j / (m - 1)) * math.sin(2 * PI * h / n), -.90 * math.cos(PI / 2 * j / (m - 1)) * math.cos(2 * PI * h / n), .90 * math.sin(PI / 2 * j / (m - 1))) for j in range(m) for h in range(n)]
        F_ = [(j * n + h, j * n + (h + 1) % n, (j + 1) * n + (h + 1) % n, (j + 1) * n + h) for j in range(m - 1) for h in range(n) if min(h, n - h) > 3 + (j / m) ** 2 * 6 or j > m - 3]
        K.mesh("dm", v, F_, w_, R_).modifiers.new("s", "SOLIDIFY").thickness = .03
        K.tube("dm", [(0, .1, .1), (0, -.75, .75)], .14, O.BRASS(), R_)
        K.light("POINT", (0, 0, .3), 24, (1, .56, .18), .2, None, R_)
        K.prim("cube", "dm", O.AMB(1.2), E, loc=(0, -.86, .12), scale=(.10, .02, .20), size=2)
        TP.append((R_, i))
    F = [O.scholar(k, (x, y, 0), r, 1.) for k, x, y, r in ((1, .30, 1.0, .20), (2, 1.05, 1.35, 0), (3, 1.80, 1.0, -.35))]
    LS = [O.sheet((0, 0, 0), .26, .62, n=9, seed=i) for i in range(3)]
    K.light("AREA", (-2, -2, 3), 190, (1, .82, .54), 1.2, (.8, 1, 1)).visible_glossy = False
    K.light("AREA", (3, 4, 4), 130, (.62, 1, .72), 1.2, (0, 1, 1)).visible_glossy = False
    K.light("AREA", (-3, 1, 5), 420, (.80, 1, .74), 2.5, (-1.5, 7, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        st(t)
        for R_, i in TP:
            R_.rotation_euler.z = .5 * math.sin(.5 * lt + 2 * i)
        for i, (f, s) in enumerate(zip(F, LS)):
            up = math.sin(4 * lt + 2 * i) > 0
            f.pose(t + i, look=(.2 * math.sin(3 * lt + i), .8 if up else -.6), wide=.5, brow=.2, nod=-.22 if up else .12, talk=.4 * (.5 + .5 * math.sin(9 * lt + i)), a=(.16, -.36, 1.16 if up else .98), b=(-.16, -.34, .88))
            f.R.rotation_euler.z = (.20, 0, -.35)[i]
            bpy.context.view_layer.update()
            s.matrix_world = f.R.matrix_world @ Matrix.Translation((-.04, -.42, .88)) @ Matrix.Rotation(1.15, 4, "X")
        cam((lerp(-.7, .65, u), lerp(-2.1, -1.85, u), lerp(1.0, 1.15, u)), (.25, 2.0, lerp(1.35, 1.28, u)), 19, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_class(S, T):
    """A teacher... who calls the register in the sky! Little stars sit at school desks in the black, arms of flame up; one desk is empty; Burghi with a pointer before them looks at the empty place."""
    O.space(.7)
    st = O.stars(1000, 172)
    SS, k = [], 0
    for j in range(3):
        for i in range(5):
            x, y, z = -1.05 + .875 * i, 2.3 + 1.05 * j, -.05 + .42 * j
            K.prim("cube", "sd", O.WOOD(0), None, loc=(x, y - .12, z + .38), rot=(.16, 0, 0), scale=(.30, .19, .018), size=2, bevel=.006)
            for s in (-1, 1):
                K.tube("sd", [(x + s * .25, y - .20, z + .36), (x + s * .25, y - .05, z + .02), (x + s * .25, y + .30, z + .02), (x + s * .25, y + .26, z + .22)], .014, O.EMER())
            K.prim("cube", "sd", O.WOOD(0), None, loc=(x, y + .26, z + .23), scale=(.28, .12, .015), size=2, bevel=.006)
            K.prim("cube", "sd", O.IVOR(), None, loc=(x + .08, y - .13, z + .403), rot=(.16, 0, .2), scale=(.07, .09, .002), size=2)
            if (i, j) == (3, 0):
                continue
            SS.append((O.Star((x, y + .22, z + .52), .235, es=.62, flames=14), z + .52, i + 5 * j))
    b = O.burghi()
    PT = K.tube("ptr", [(0, 0, 0), (0, 0, .75)], .012, O.WOOD(2), None, [1.3, .6])
    K.prim("cube", "fl", O.WOOD(1), None, loc=(-1.25, .95, -.10), scale=(.75, .42, .04), size=2, bevel=.012)
    K.light("AREA", (-2.2, -1.4, 3.0), 90, (1, .82, .54), 1.2, (0, 1.6, .6)).visible_glossy = False
    K.light("SPOT", (1.575, 1.6, 3.6), 160, (1, .85, .55), .1, (1.575, 2.4, .2)).data.spot_size = .35

    def anim(t, lt, u):
        st(t)
        for s, z, i in SS:
            h = max(0, math.sin(3.3 * lt + 1.7 * i))
            s.E.location.z = z + .07 * h
            s.set(t + i, (.5 if u > .55 else .0, -.1), .3, .1 + .3 * h, (lt + .53 * i) % 3.3 - .1, 1, 1, brow=.4, tilt=.08 * math.sin(3 * lt + i))
        k = ease(seg(u, .50, .64))
        bu(T, t, lt, b, -1.30, .95, lerp(1.25, 1.75, k), z=-.04, look=(.5, .1), wide=.7 + .3 * k, brow=lerp(.6, -.7, k), tilt=.10 * k, arms=(1.1, lerp(2.1, 1.75, k)), blink=9)
        bpy.context.view_layer.update()
        PT.location = O.claw(1)
        d = (Vector((1.575, 2.35, .45)) - O.claw(1)).normalized()
        d0 = Vector((.25 * math.sin(4 * lt), .5, .7)).normalized()
        PT.rotation_euler = d0.lerp(d, k).normalized().to_track_quat("Z", "X").to_euler()
        cam((lerp(.55, .10, u), lerp(-1.75, -1.45, u), lerp(1.55, 1.30, u)), (lerp(.10, .30, u), 2.1, .72), 19, roll=lerp(-.06, .05, u))
        return {}
    return anim
