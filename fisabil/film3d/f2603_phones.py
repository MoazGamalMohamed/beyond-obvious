"""FILM 26, scene 3: the telephones. From pole to pole every needle draws the same comb, and nobody has felt a thing. So: knock at the doors."""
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
    import neigh as G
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
SOURCES = [(1, 1, "UCL")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_ring)), dict(t0=w(0) - .3, f=live(s_call)), dict(t0=g(0, .46), f=live(s_ice)), dict(t0=w(1) - .3, f=live(s_north)), dict(t0=g(1, .50), f=live(s_south)), dict(t0=w(2) - .3, f=live(s_awake)),
            dict(t0=w(3) - .3, f=live(s_asleep)), dict(t0=w(4) - .3, f=live(s_finger)), dict(t0=w(5) - .3, f=live(s_stairs)), dict(t0=w(6) - .3, f=live(s_knock))]


def board(E):
    """A walnut switchboard with brass holes and cords."""
    K.prim("cube", "sb", O.WOOD(1), E, loc=(0, 0, 1.2), scale=(1.5, .06, .95), size=2, bevel=.02)
    q = random.Random(4)
    for i in range(18):
        for j in range(8):
            K.prim("torus", "sb", O.BRASS(), E, loc=(-1.32 + .155 * i, -.065, .55 + .17 * j), rot=(PI / 2, 0, 0), major_radius=.026, minor_radius=.008, major_segments=24)
    C_ = []
    for i in range(12):
        x0, x1 = q.uniform(-1.3, 1.3), q.uniform(-1.3, 1.3)
        z0, z1 = .55 + .17 * q.randrange(8), .55 + .17 * q.randrange(8)
        K.tube("sb", [(x0, -.07, z0), (x0, -.18, z0 - .03), ((x0 + x1) / 2, -.22, min(z0, z1) - .30), (x1, -.18, z1 - .03), (x1, -.07, z1)], .014, (G.RUST(), G.SAFF(), O.EMER())[i % 3], E)


def s_ring(S, T):
    """One telephone, five telephones, thirty telephones: they jump on their shelves and dance to the edge."""
    import f2102_norails as f2
    A.air("night26", 1., (0, 1, 1))
    G.paper_((.10, .125, .042), 2.4, 10, 5, 1, 2)
    O.parquet(-2, 3, 5)
    PH = []
    for j in range(3):
        K.prim("cube", "sh", O.WOOD(1), None, loc=(0, 1.6 + .0 * j, .62 + .62 * j), scale=(2.6, .26, .025), size=2, bevel=.008)
        for i in range(9):
            E, H = f2.phone((-2.2 + .55 * i, 1.52, .645 + .62 * j), 1.25)
            H.parent, H.location, H.rotation_euler, H.scale = E, (.045, -.03, .16), (.1, .5, 0), (1, 1, 1)
            PH.append((E, i + 9 * j, abs(i - 4) + 2.2 * abs(j - 1)))
    O.lamp((0, .6, 2.7), 1., 60)
    O.key(1., (0, 1.4, 1.2))
    R0 = [e.location.copy() for e, _, _ in PH]

    def anim(t, lt, u):
        for (E, i, d), p in zip(PH, R0):
            on = u > .06 + .10 * d
            s = on * (.6 + .4 * math.sin(6 * t + i))
            E.location = p + Vector((.012 * s * math.sin(43 * t + i), -.10 * on * u, .05 * s * abs(math.sin(19 * t + 1.3 * i))))
            E.rotation_euler = (0, .16 * s * math.sin(31 * t + i), .1 * s * math.sin(23 * t))
        cam((lerp(.10, -.9, ease(u)), lerp(-.35, -1.75, ease(u)), lerp(1.30, 1.55, u)), (0, 1.5, lerp(1.42, 1.32, u)), 21, roll=lerp(-.04, .06, u))
        return {}
    return anim


def s_call(S, T):
    """Yes, Mr Penguin... Burghi in front of the switchboard, wound in cords, one receiver at each ear."""
    import f2102_norails as f2
    A.air("night26", 1., (0, 1, 1))
    G.paper_((.10, .125, .042), 2.6, 10, 5, 1, 2)
    O.parquet(-2, 3, 5)
    E = K.empty("brd", (0, 1.9, 0))
    board(E)
    b = G.burghi()
    HS = []
    for s in (-1, 1):
        e, h = f2.phone((3 * s, 9, -5))
        for o in O.under(e):
            o.hide_render = True
        h.scale = (1.5,) * 3
        HS.append((h, s))
    q = random.Random(1)
    B = bpy.data.objects["b_body"]
    for j in range(3):
        K.tube("co", [((.30 + .02 * math.sin(3 * a)) * math.cos(a), .275 * math.sin(a), .10 + .10 * j + .05 * math.sin(2 * a + j)) for a in np.linspace(0, 2 * PI, 60)], .016, (G.RUST(), G.SAFF(), O.EMER())[j], B)
    O.lamp((-1.1, .9, 2.4), 1., 60)
    O.key(1., (0, .7, 1.1))

    def anim(t, lt, u):
        s = math.sin(4 * lt)
        bu(T, t, lt, b, 0, .75, .10 * math.sin(1.5 * lt), z=.05, look=(.7 if s > 0 else -.7, .1), wide=.5, brow=.4, tilt=.14 * s, arms=(2.45, 2.45), blink=lt - .8)
        bpy.context.view_layer.update()
        for h, q_ in HS:
            h.location = O.claw(q_) + Vector((-.02 * q_, -.02, .03))
            h.rotation_euler = (0, q_ * .25, 0)
        cam((lerp(.55, -.10, u), lerp(-1.35, -1.05, u), lerp(1.10, 1.25, u)), (0, .8, 1.16), 21, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_ice(S, T):
    """At the other end of the line: a penguin on an ice floe with a receiver as large as itself, the night green above, behind it a whole colony with telephones."""
    import f2102_norails as f2
    import f513_ice as f5
    A.air("cold26", .9, (0, 2, .6))
    m = G.SNOW()
    K.terrain("ice", m, (40, 40), 90, lambda x, y: .10 * K.fbm(x * .5, y * .5, 3, 4) + 1.2 * max(0, (y - 7) / 6) ** 1.5 * (1 + .4 * K.fbm(x * .3, y * .3, 8, 3)), None).location = (0, 8, 0)
    q = random.Random(5)
    PE = []
    for i in range(12):
        x, y = q.uniform(-4, 4), 3.0 + .5 * i
        p = f5.Penguin((x, y, .02), q.uniform(-.6, .6), q.uniform(.85, 1.05))
        PE.append((p, i))
    P = f5.Penguin((.0, .6, .02), .25, 1.15)
    e, h = f2.phone((-.62, .75, .02), 1.7)
    h.scale = (2.0,) * 3
    CO = K.tube("co", [(-.62, .75, .12), (-.35, .45, .05), (.05, .30, .20), (.26, .34, .55)], .014, G.RUST(), None)
    K.light("AREA", (-2, -2, 3), 130, (1, .84, .55), 1.4, (0, .6, .7)).visible_glossy = False
    K.light("AREA", (3, 3, 4), 200, (.55, 1, .70), 2, (0, 2, .6)).visible_glossy = False

    def anim(t, lt, u):
        for p, i in PE:
            p.pose(t, (.4 * math.sin(t + i), .1), .1, (.25 + .2 * math.sin(3 * t + i),) * 2, .06 * math.sin(2.2 * t + i), .3 * math.sin(.9 * t + 2 * i), 0, 0, lt - .5 - .2 * (i % 5))
        P.pose(t, (.2, .15), .5, (.3 + .3 * abs(math.sin(6 * lt)), 1.6), .06 * math.sin(3 * t), .15 * math.sin(2 * t), .12 * math.sin(7 * lt), 0, lt - .6)
        bpy.context.view_layer.update()
        h.location = P.H.matrix_world @ Vector((.20, -.02, -.02))
        h.rotation_euler = (.1, .15, 0)
        cam((lerp(-.85, -.15, u), lerp(-1.85, -1.45, u), lerp(.62, .85, u)), (.02, .9, lerp(.70, .74, u)), 22, roll=lerp(-.06, .05, u))
        return {}
    return anim


def pole(S, T, south):
    """A needle at one end of the planet: a drum stands on a bent horizon of ice, over it the stars; the same comb."""
    O.space()
    st = O.stars(900, 263 + south)
    import f2504_witness as f4
    Ea = f4.globe((0, 3.0, -2.2), 2.6)
    n = 60
    V_ = [(0, 3.0, .42)]
    K.prim("uv_sphere", "ic", G.ICE() if south else G.SNOW(), None, loc=(0, 3.0, -2.2), scale=(2.63, 2.63, 2.63), segments=120, ring_count=70)
    o = bpy.context.scene.objects[-1] if False else None
    d = G.Drum((0, 1.75, .02), "comb", s=1.5)
    q = random.Random(6)
    for i in range(16):
        a = 2 * PI * i / 16
        K.prim("ico_sphere", "ib", G.ICE(), None, loc=(1.5 * math.cos(a), 3.0 + 1.3 * math.sin(a), .10 + (.0 if south else -.05)), scale=(q.uniform(.15, .35), q.uniform(.15, .35), q.uniform(.2, .6)), subdivisions=2)
    O.key(1.2, (0, 2, .5))
    return st, d


def s_north(S, T):
    """At the north pole: a drum on the ice, a needle, the comb; a lantern swings in the wind."""
    st, d = pole(S, T, 0)
    LN = K.empty("ltn", (.95, 1.9, 1.55))
    K.tube("ln", [(.95, 1.9, -.1), (.95, 1.9, 1.62), (.86, 1.85, 1.66)], .016, G.COP(), None)
    K.prim("uv_sphere", "ln", O.AMB(3.), LN, loc=(-.08, -.05, -.16), radius=.055, segments=26, ring_count=16)
    K.tube("ln", [(-.08, -.05, .08), (-.08, -.05, -.10)], .006, O.BRASS(), LN)
    K.light("POINT", (-.08, -.12, -.18), 16, (1, .64, .28), .05, None, LN)

    def anim(t, lt, u):
        st(t)
        d.set(1.0 * t)
        LN.rotation_euler.y = .3 * math.sin(2.3 * t)
        cam((lerp(-1.3, -.35, u), lerp(-.75, -.35, u), lerp(1.45, 1.05, u)), (lerp(.1, .05, u), 1.8, lerp(.70, .72, u)), 23, roll=lerp(-.12, .02, u))
        return {}
    return anim


def s_south(S, T):
    """And at the south pole: the picture hangs upside down first and then turns: another drum, the very same comb, a penguin reads it."""
    import f513_ice as f5
    st, d = pole(S, T, 1)
    P = f5.Penguin((-.80, 1.55, .20), .9, 1.0)

    def anim(t, lt, u):
        st(t)
        d.set(1.0 * t)
        P.pose(t, (.6, -.1), .4, (.4 + .2 * math.sin(3 * t),) * 2, .06 * math.sin(3 * t), .1, .1 * math.sin(4 * t), 0, lt - .8)
        cam((lerp(1.0, .25, u), lerp(-.75, -.45, u), lerp(1.30, 1.08, u)), (-.10, 1.75, .70), 22, roll=lerp(PI * .80, .0, ease(seg(u, .0, .45))))
        return {}
    return anim


def s_awake(S, T):
    """So nobody has slept in the whole planet! From every window of a house wall a head pops out... no, only Burghi, from one window after the other."""
    A.air("night26", 1., (0, 2, 2))
    st = O.stars(300, 264, up=True)
    K.prim("cube", "hw", mat("n_tw1", (.19, .17, .065), .9, bump=.9, bscale=8), None, loc=(0, 2.4, 1.6), scale=(4, .2, 3.2), size=2)
    WI = []
    for j in range(2):
        for i in range(4):
            c = (-1.65 + 1.1 * i, .70 + 1.25 * j)
            K.prim("cube", "wi", O.DARK(), None, loc=(c[0], 2.19, c[1]), scale=(.34, .02, .46), size=2)
            for a, b_, x, z_ in ((.38, .035, 0, .48), (.44, .04, 0, -.48), (.035, .48, -.37, 0), (.035, .48, .37, 0)):
                K.prim("cube", "wi", G.IVOR(), None, loc=(c[0] + x, 2.15, c[1] + z_), scale=(a, .06, b_), size=2, bevel=.008)
            for s in (-1, 1):
                K.prim("cube", "wi", (O.EMER, G.RUST)[(i + j) % 2](), None, loc=(c[0] + s * .56, 2.12, c[1]), rot=(0, 0, s * .5), scale=(.17, .015, .46), size=2, bevel=.008)
            m = K.pbr("n_wl%d%d" % (i, j), (1, .6, .2), .4, emit=(1, .52, .14), es=.0)
            K.prim("cube", "wi", m, None, loc=(c[0], 2.17, c[1]), scale=(.33, .005, .45), size=2)
            WI.append((c, m.node_tree.nodes["Principled BSDF"]))
    b = G.burghi()
    O.key(1., (0, 2, 1.3))
    OR = [5, 0, 7, 2, 1]

    def anim(t, lt, u):
        st(t)
        f = u * len(OR) * .999
        i, g = int(f), f % 1
        c = WI[OR[i]][0]
        for k, (_, nd) in enumerate(WI):
            nd.inputs["Emission Strength"].default_value = 1.1 if k in OR[: i + 1] else .02
        p = math.sin(PI * min(1, g * 1.05)) ** .5
        bu(T, t, lt, b, c[0], 2.35 - .42 * p, 0, z=c[1] - 1.02 - .10 * (1 - p), look=(0, -.1), wide=.8, brow=.3, tilt=.10 * math.sin(9 * lt), arms=(1.2, 1.2), blink=9)
        cam((lerp(-1.0, .55, u), lerp(-1.9, -1.55, u), lerp(1.0, 1.55, u)), (lerp(-.15, .1, u), 2.2, 1.40), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_asleep(S, T):
    """On the contrary, all of them slept. Not one human being felt it. A line of brass beds under the stars, patchwork after patchwork, going up and down with the breath."""
    O.space()
    st = O.stars(900, 265)
    BL = []
    for i in range(10):
        s = (-1, 1)[i % 2]
        E, f = G.bed((s * 1.15, 1.2 + 1.25 * i, 0), s * -.12, 1.)
        BL.append((f, i, E))
        q = (.30, .13, .045), (.06, .03, .015), (.55, .33, .11)
        H = K.empty("slp", (0, .70, .72), E)
        K.prim("ico_sphere", "sl", mat("n_skn%d" % (i % 3), ((.42, .20, .10), (.20, .095, .045), (.62, .36, .20))[i % 3], .6, sss=.2), H, scale=(.145, .155, .135), subdivisions=5)
        K.prim("ico_sphere", "sl", mat("n_hr%d" % (i % 3), q[i % 3], .8, bump=1., bscale=30), H, loc=(0, .05, .02), scale=(.165, .145, .145), subdivisions=5)
        for x in (-1, 1):
            K.tube("sl", [(x * .025, -.135, .045), (x * .055, -.140, .034), (x * .085, -.125, .045)], .007, G.INK(), H)
        K.prim("uv_sphere", "sl", mat("n_skn%d" % (i % 3), ((.42, .20, .10), (.20, .095, .045), (.62, .36, .20))[i % 3], .6, sss=.2), H, loc=(0, -.155, .0), radius=.024, segments=20, ring_count=12)
    O.parquet(-2, 16, 3.2)
    for y in (2, 6, 10):
        K.light("AREA", (0, y, 3.4), 60, (1, .76, .42), 1., (0, y, 0)).visible_glossy = False
    O.key(1., (0, 1.5, .6))

    def anim(t, lt, u):
        st(t)
        for f, i, E in BL:
            f(1.5 * t + 1.7 * i, 1., .15 + .06 * math.sin(1.9 * t + i))
        cam((lerp(.35, -.10, u), lerp(-2.2, .6, ease(u)), lerp(1.75, 1.45, u)), (0, lerp(3.0, 6.0, u), .45), 20, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_finger(S, T):
    """Who can shake the whole Earth... with such good manners? The globe rocks on a velvet cushion, and one feather tickles it."""
    A.air("night26", 1., (0, 1, 1))
    G.paper_((.10, .125, .042), 2.8, 10, 5, 1, 1)
    O.parquet(-2, 3, 5)
    import f2504_witness as f4
    b = G.burghi()
    K.prim("cube", "cu", G.RUST(), None, loc=(.45, .85, .62), scale=(.46, .42, .12), size=2, bevel=.11)
    K.prim("cylinder", "cu", O.WOOD(1), None, loc=(.45, .85, .26), radius=.40, depth=.48, vertices=50, bevel=.02)
    E_ = K.empty("rk", (.45, .85, .72))
    g_ = f4.globe((0, 0, .46), .46)
    g_ = getattr(g_, "E", g_)
    g_.parent = E_
    FE = K.empty("fea", (0, 0, 0))
    K.tube("fe", [(0, 0, 0), (.02, 0, .30), (.09, 0, .62)], .007, G.IVOR(), FE)
    for i in range(26):
        f = i / 25
        for s in (-1, 1):
            K.tube("fe", [(.02 + .07 * f * f, 0, .22 + .38 * f), (.02 + .07 * f * f + s * .085 * math.sin(PI * (.15 + .8 * f)), .01, .30 + .38 * f)], .0075, G.SAFF() if i % 6 < 4 else G.IVOR(), FE, [1, .4])
    O.lamp((-1.0, .9, 2.4), 1., 55)
    O.key(1., (0, .8, 1.))

    def anim(t, lt, u):
        s = math.sin(2.6 * lt)
        E_.rotation_euler = (0, .12 * s, 0)
        bu(T, t, lt, b, -.55, .75, .55, z=.04, look=(.6, .0), wide=.4, brow=-.2, tilt=.10 + .03 * s, arms=(1.2, 1.85 + .10 * math.sin(7 * lt)), blink=lt - .9)
        bpy.context.view_layer.update()
        FE.location, FE.rotation_euler = O.claw(1) + Vector((.0, -.02, .02)), (0, 1.05 + .12 * math.sin(7 * lt), 0)
        cam((lerp(.75, .10, u), lerp(-1.45, -1.20, u), lerp(1.20, 1.32, u)), (.02, .8, 1.10), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


def stairs(n=26, r=1.7, dz=.19):
    """A spiral stair of walnut round a copper pipe, a door at every quarter; the centre at (0, 3)."""
    K.tube("ss", [(0, 3, -4), (0, 3, 9)], .12, G.COP(), None)
    for i in range(-10, n):
        a = i * .33
        K.prim("cube", "ss", O.WOOD(i % 3), None, loc=(.95 * math.cos(a), 3 + .95 * math.sin(a), i * dz), rot=(0, 0, a), scale=(.85, .26, .035), size=2, bevel=.012)
        K.tube("ss", [(1.72 * math.cos(a), 3 + 1.72 * math.sin(a), i * dz), (1.72 * math.cos(a), 3 + 1.72 * math.sin(a), i * dz + .75)], .012, O.BRASS(), None)
    K.tube("ss", [(1.72 * math.cos(i * .33), 3 + 1.72 * math.sin(i * .33), i * dz + .76) for i in range(-10, n)], .024, O.BRASS(), None)


def s_stairs(S, T):
    """That is the question. Come, let us knock at the doors. A spiral stair, from above; Ziad with the lamp and Burghi go down round the great pipe; doors in all colours."""
    A.air("night26", 1., (0, 3, 1))
    stairs()
    CO_ = ((.30, .070, .018), (.012, .165, .085), (.62, .33, .045), (.07, .16, .10))
    for i in range(8):
        a = .8 + i * 1.3
        zz = -1.2 + .72 * i
        G.Door((2.75 * math.cos(a), 3 + 2.75 * math.sin(a), zz), CO_[i % 4], 1., a - PI / 2)
    K.prim("cylinder", "wl", mat("n_wpr", (.16, .115, .045), .92, bump=.4, bscale=18), None, loc=(0, 3, 2), radius=2.95, depth=14, vertices=120).data.flip_normals()
    z, b = G.ziad(), G.burghi()
    LA = K.light("POINT", (0, 0, 0), 60, (1, .66, .30), .08)
    K.light("POINT", (0, 1.6, 4.6), 120, (1, .76, .42), .3)
    K.light("POINT", (.6, 4.2, 1.6), 60, (.62, 1, .70), .3)

    def anim(t, lt, u):
        i = lerp(9.5, 5.0, u)
        a = i * .33
        s = abs(math.sin(5 * lt))
        z.location = (1.1 * math.cos(a), 3 + 1.1 * math.sin(a), i * .19 + .05 + .03 * s)
        z.rotation_euler = (0, 0, a - .15)
        zi(T, t, z, (.30, -.36, 1.15, -.4, .9), None, 1, yaw=.2 * math.sin(2 * lt), pitch=.12, brows=.4, blink=lt - .8)
        LA.location = z.location + Vector((.1, -.3, 1.45))
        j = i + 2.6
        a2 = j * .33
        bu(T, t, lt, b, 1.1 * math.cos(a2), 3 + 1.1 * math.sin(a2), a2 - .15, z=j * .19 + .05 + .06 * abs(math.sin(6 * lt)), look=(.3, -.2), wide=.3, brow=-.3, arms=(1.4, 1.4), blink=lt - 1.1)
        cam((lerp(-.9, -.35, u), lerp(1.55, 1.35, u), lerp(4.6, 3.6, u)), (lerp(.35, .35, u), 3.05, lerp(1.9, 1.6, u)), 15, roll=lerp(-.25, .10, u))
        return {}
    return anim


def s_knock(S, T):
    """I knock and you apologise! Burghi before a corridor of doors, the claw already up; a sign list and a pencil in the other."""
    f = G.flat((.105, .125, .042), 2, 2.6, 12, 1., 12, pipe=3, lamps=((-1.6, 1.1, 2.6), (1.6, 1.1, 2.6)))
    DS = [G.Door((x, 2.5, 0), c, 1.) for x, c in ((-2.5, (.012, .165, .085)), (-.95, (.62, .33, .045)), (.62, (.30, .070, .018)), (2.2, (.07, .16, .10)))]
    for d, k in zip(DS, ("ice", "volcano", "quake", "peak")):
        G.sign(d.S, k)
    b, z = G.burghi(), G.ziad()

    def anim(t, lt, u):
        f(t, .7)
        bu(T, t, lt, b, .30, .95, -.15 + .3 * math.sin(2 * lt), z=.06 * abs(math.sin(5 * lt)), look=(-.4, .15), wide=.3, brow=-.8, tilt=.08, arms=(1.4, 2.5 + .18 * math.sin(14 * lt)), blink=lt - .7)
        z.location, z.rotation_euler = (-.62, 1.15, 0), (0, 0, .30)
        zi(T, t, z, None, None, 1, yaw=.35, pitch=.06, brows=.5, lids=.25, tilt=-.08, blink=lt - 1.0)
        cam((lerp(-.65, .15, u), lerp(-1.75, -1.45, u), lerp(1.10, 1.30, u)), (-.08, 1.1, 1.20), 20, roll=lerp(-.06, .04, u))
        return {}
    return anim
