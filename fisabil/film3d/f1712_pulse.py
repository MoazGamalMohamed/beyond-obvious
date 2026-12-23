"""FILM 17, scene 12: the pulse.

Lines: 0 B Ziad! the patient is moving! | 1 Z do not be afraid; just watch it; in 2018 the scientists watched it too | 2 B and what did they see? | 3 Z the surface of the ice sank a little, then it slowed its walk | 4 B did the patient fall asleep? | 5 Z and at the same time the camera filmed new red coming out! |
6 B so... somebody is pressing on it! | 7 Z it presses on itself; its weight squeezes the water until it escapes through the cracks | 8 B like ketchup under an elephant! | 9 Z exactly like it; it is quiet, then it pushes, then it is quiet | 10 B this is not a bleeding, Ziad; this is a pulse! | 11 Z and now you have become a doctor
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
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
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Antarctic Science"), (3, 3, "Antarctic Science"), (5, 5, "Antarctic Science"), (7, 7, "Antarctic Science")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_moves)), dict(t0=w(1) - .3, f=live(s_watch)), dict(t0=w(2) - .3, f=live(s_camera)), dict(t0=w(3) - .3, f=live(s_sink)), dict(t0=w(4) - .3, f=live(s_sleep)), dict(t0=w(5) - .3, f=live(s_film)), dict(t0=w(6) - .3, f=live(s_who)),
            dict(t0=w(7) - .3, f=live(s_squeeze)), dict(t0=w(8) - .3, f=live(s_ketchup)), dict(t0=w(9) - .3, f=live(s_beat)), dict(t0=w(10) - .3, f=live(s_pulse)), dict(t0=w(11) - .3, f=live(s_medal))]


class Patient:
    """The lump of the glacier in bed with night cap, eyes and a sheet. breathe(q): 0 out, 1 in."""

    def __init__(self, loc=(0, .5, .98), s=1.):
        E = self.E = K.empty("pt", loc)
        E.scale = (s,) * 3
        self.C = M.chunk(E, .46, 6, M.ICE(), .80)
        V.bobble(E, (-.06, .06, .26), .15, (.02, .20, .15), "np", .9, -.2)
        self.L = []
        for i in (-1, 1):
            K.prim("uv_sphere", "ey", M.CREAM(), E, loc=(i * .13, -.35, .12), scale=(.080, .055, .085), segments=30, ring_count=18)
            K.prim("uv_sphere", "ey", M.BLACK(), E, loc=(i * .12, -.400, .11), scale=(.032, .015, .037), segments=22, ring_count=14)
            self.L.append(K.prim("uv_sphere", "ey", M.ICE(), E, loc=(i * .13, -.352, .13), scale=(.088, .062, .092), segments=30, ring_count=18))
        n, m = 40, 24
        self.n, self.m = n, m
        self.S = K.mesh("sh", [(0, 0, 0)] * (n * m), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], M.LINEN(), E)

    def breathe(self, q, lids=0.):
        self.C.scale = (1 + .05 * q, 1 + .05 * q, 1 + .16 * q)
        for o in self.L:
            o.scale.z = .092 * (.0 + lids) + 1e-3
            o.location.z = .13 + .02 * (1 - lids)
        v = []
        for j in range(self.m):
            for i in range(self.n):
                a, b = i / (self.n - 1), -1 + 2 * j / (self.m - 1)
                h = (.18 + .16 * q) * math.exp(-((a - .22) / .45) ** 2) * math.sqrt(max(0, 1 - (b * .9) ** 2)) + .10 * math.exp(-((a - .9) / .1) ** 2) * (1 - b * b)
                v.append((.24 + .95 * a, .42 * b, -.17 + h + .012 * math.sin(a * 22 + b * 5) - .16 * max(0, abs(b) - .85) * 6 * .3))
        self.S.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        self.S.data.update()


def s_moves(S, T):
    """Ziad! The patient is moving! Night in the tent, one lamp; the bed rises and sinks, squeaks; the blanket swells; Burghi, asleep in a chair, starts up and hangs on Ziad's neck."""
    tk = M.tent(.62)
    M.bed()
    P = Patient()
    b = M.burghi()
    z = M.ziad((1.35, -.05, 0), -.85)
    K.light("AREA", (-1.6, -1.2, 1.8), 34, (1, .62, .28), .8, (0, .4, 1.)).visible_glossy = False

    def anim(t, lt, u):
        tk(t)
        q = .5 - .5 * math.cos(lt * 2.4)
        P.breathe(q, .9)
        P.E.location.z = .98 + .02 * q
        k = ease(seg(u, .12, .30))
        s = math.sin(lt * 19)
        bu(T, t, lt, b, lerp(-1.15, .62, k), -.28, lerp(.3, -.4, k), z=.42 * math.sin(PI * k) + .10 * k, look=(-.8, .2), wide=1.3, brow=-1., tilt=.04 * s, yaw=-.4 * k, arms=(1.9, 1.7), shake=.8, blink=9)
        zi(T, t, z, (.22, -.32, 1.12, -1.2, .5), (-.24, -.36, 1.20, -1.1, .5), 1., brows=.5, yaw=.25, lean=-.05 * k, blink=lt - 1.8)
        cam((lerp(-1.3, .6, ease(u)), lerp(-3.0, -2.5, u), lerp(1.7, 1.3, u)), (.10, .3, 1.02), 26, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_watch(S, T):
    """Do not be afraid. Just watch it. In 2018 the scientists watched it too. On the shore of the frozen lake, at the edge of the red tongue: two parkas with a tripod and a measuring pole with a dish; the sun runs over the sky, the shadows turn; an ice crystal night, another day."""
    K.world((.10, .12, .07), 1)
    H_.gradient((0, 90, -30), (340, 130), [(0, (.30, .42, .26)), (.42, (.72, .62, .30)), (.6, (.30, .42, .26)), (1, (.05, .20, .16))], 1.)
    G = M.Glacier()
    sn = K.light("SUN", (0, 0, 9), 2.4, (1, .82, .50), .04, (0, 6, 0))
    K.light("AREA", (3, 2, 5), 420, (.46, 1, .72), 4, (0, 8, 1)).visible_glossy = False
    P1, P2 = M.Parka((-1.7, 6.6, 0), 2.6, (.70, .40, .02)), M.Parka((1.9, 6.3, 0), -2.5, (.45, .07, .012), 1.06)
    TR = K.empty("tr", (-1.35, 7.0, 0))
    for i in range(3):
        a = 2 * PI * i / 3 + .3
        K.tube("tr", [(.30 * math.cos(a), .30 * math.sin(a), 0), (0, 0, 1.2)], .018, M.WOOD(), TR)
    K.prim("cube", "tr", M.REDB(), TR, loc=(0, 0, 1.30), scale=(.09, .13, .08), size=2, bevel=.02)
    K.prim("cylinder", "tr", M.BLACK(), TR, loc=(.05, .15, 1.31), rot=(PI / 2, 0, -.3), radius=.055, depth=.10, vertices=36)
    PO = K.empty("po", (2.3, 7.1, 0))
    for i in range(8):
        K.prim("cylinder", "po", (M.REDB(), M.CREAM())[i % 2], PO, loc=(0, 0, .15 + .28 * i), radius=.035, depth=.28, vertices=24)
    V.lathe("po", [(0, 2.28), (.16, 2.36), (.30, 2.50), (.29, 2.51), (.15, 2.38), (0, 2.30)], M.YEL(), PO, n=50)

    def anim(t, lt, u):
        G.flow(t)
        a = -1.2 + 2.4 * ((lt * .33) % 1)
        d = max(0, math.cos(a * 1.25))
        sn.location = (0, 0, 9)
        sn.rotation_euler = (.75, a * .95, 0)
        sn.data.energy = .35 + 3.0 * d
        P1.walk(0, 0)
        P2.walk(lt * 3, .3)
        P1.arm(1, (.16, -.42, 1.15))
        P1.arm(-1, (-.10, -.42, 1.12))
        P2.arm(-1, (-.30, -.40, 1.25 + .12 * math.sin(lt * 2)))
        for p in (P1, P2):
            p.H.rotation_euler = (.12, 0, .2 * math.sin(lt * 1.4 + p.E.location.x))
        cam((lerp(-3.2, 1.4, ease(u)), lerp(2.0, 1.2, u), lerp(1.0, 2.2, u)), (lerp(-.4, .15, u), 8.4, lerp(1.7, 1.75, u)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_camera(S, T):
    """And what did they see? Burghi's head right in front of the lens of the watching camera: his one eye fills it; he wipes the glass with his cap; behind him upside down in the lens, the red tongue."""
    M.air("day")
    G = M.Glacier()
    b = M.burghi()
    M.key(1.2, (0, 5.4, 1.2))
    SN = W.Dots(140, (.84, .92, .76), .3, "sn")
    A = np.random.default_rng(3).random((140, 4))
    fr = K.empty("fr", (0, 0, 0))
    K.prim("torus", "ln", M.BLACK(), fr, rot=(PI / 2, 0, 0), major_radius=.46, minor_radius=.14, major_segments=110)
    K.prim("torus", "ln", M.BRASS(), fr, loc=(0, .03, 0), rot=(PI / 2, 0, 0), major_radius=.335, minor_radius=.012, major_segments=110)

    def anim(t, lt, u):
        G.flow(t)
        k = ease(seg(u, .05, .35))
        s = math.sin(lt * 10)
        y = lerp(7.2, 5.05, k)
        bu(T, t, lt, b, .03 * s * k, y, .10 * math.sin(lt * 2), look=(.2 * math.sin(lt * 3), .1), wide=.8, brow=-.2, tilt=.10 * math.sin(lt * 1.7), arms=(1.7 + .25 * s * k, 1.1), blink=lt - 1.1)
        f = (lt * .35 + A[:, 0]) % 1
        SN.set(np.column_stack([-2 + 4 * A[:, 1] + .2 * np.sin(f * 8), 4.6 + 4 * A[:, 2], 2.6 * (1 - f)]), .010 + .012 * A[:, 3])
        c = Vector((lerp(.25, -.12, u), 3.55, lerp(1.15, 1.30, u)))
        cam(c, (0, 5.6, 1.30), 24, roll=lerp(-.06, .06, u))
        fr.location = c + (Vector((0, 5.6, 1.30)) - c).normalized() * .62
        return {}
    return anim


def s_sink(S, T):
    """The surface of the ice sank a little, then it slowed its walk. A long section of the glacier like a slow green animal with tiny feet walks to the left; a brass ruler stands on its back; the back sinks by two marks; the feet get slower and slower."""
    M.air("eve", 1.15)
    K.terrain("lk", M.SNOW(), (40, 30), 100, lambda x, y: .06 * K.fbm(x * .4, y * .4, 4, 4), None).location = (0, 8, -.02)
    M.key(1.4, (0, 3.6, 1.2))
    B = K.empty("bk", (0, 4, 0))
    n, m = 130, 44
    BD = K.mesh("bd", [(0, 0, 0)] * (n * m), [(j * m + i, j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m, (j + 1) * m + i) for j in range(n - 1) for i in range(m)], M.ICE(), B)
    ns = np.array([[K.fbm(j * .10, math.cos(2 * PI * i / m) * 1.4, math.sin(2 * PI * i / m) * 1.4, 4) for i in range(m)] for j in range(n)])
    FT = []
    for i in range(7):
        for s in (-1, 1):
            o = K.prim("uv_sphere", "ft", R.mat("slp", (.44, .05, .010), .95, bump=1., bscale=40), B, scale=(.22, .16, .10), segments=30, ring_count=18)
            FT.append((o, -2.3 + .78 * i, s, i))
    HD = K.empty("hd", (-3.05, -.55, .9), B)
    for s in (0, 1):
        K.prim("uv_sphere", "ey", M.CREAM(), HD, loc=(-.10 + .30 * s, -.12 * s, .1), scale=(.16, .11, .17), segments=36, ring_count=22)
        K.prim("uv_sphere", "ey", M.BLACK(), HD, loc=(-.14 + .30 * s, -.10 - .12 * s, .08), scale=(.06, .03, .07), segments=26, ring_count=16)
    LI = [K.prim("uv_sphere", "ey", M.ICE(), HD, loc=(-.10 + .30 * s, -.12 * s, .16), scale=(.172, .125, .12), segments=36, ring_count=22) for s in (0, 1)]
    RU = K.empty("ru", (.7, 3.15, 0))
    K.prim("cube", "ru", M.YEL(), RU, loc=(0, 0, 1.35), scale=(.10, .02, 1.35), size=2, bevel=.01)
    for i in range(27):
        K.prim("cube", "ru", M.BLACK(), RU, loc=(-.05 + .02 * (i % 5 == 0), -.023, .1 * i), scale=(.075 if i % 5 == 0 else .045, .004, .006), size=2)
    PN = K.prim("cone", "pn", M.REDB(), None, rot=(0, PI / 2, 0), radius1=.09, radius2=.004, depth=.26, vertices=24)
    x_ = np.linspace(0, 1, n)

    def anim(t, lt, u):
        k = ease(seg(u, .12, .45))
        sp = 1 - .86 * ease(seg(u, .55, .85))
        ph = 5.5 * (lt if u < .55 else lt * (.55 / u) + (lt - lt * .55 / u) * (1 - .43 * seg(u, .55, .85) * 2 * .8))
        P = []
        h = (1.02 - .17 * k) * np.sin(PI * np.clip(x_, .001, .999)) ** .35
        zc = .30 + h * .72
        for i in range(m):
            a = 2 * PI * i / m
            r = 1 + .28 * ns[:, i]
            P.append(np.column_stack([-3.2 + 6.4 * x_, .80 * np.sin(PI * np.clip(x_, .001, .999)) ** .5 * math.cos(a) * r, np.maximum(.10, zc + h * .85 * math.sin(a) * r + .03 * np.sin(x_ * 9 - ph))]))
        BD.data.vertices.foreach_set("co", np.stack(P, 1).astype(np.float32).ravel())
        BD.data.update()
        for o, x, s, i in FT:
            f = math.sin(ph + i * 1.1 + (s > 0) * PI)
            o.location = (x - .16 * f, s * .52, .09 + .12 * max(0, math.cos(ph + i * 1.1 + (s > 0) * PI)) * sp)
        for o in LI:
            o.location.z = .16 - .055 * ease(seg(u, .6, .9))
            o.scale.z = .12 + .055 * ease(seg(u, .6, .9))
        B.location.x = .6 - .6 * u
        PN.location = (1.02, 3.12, lerp(1.90, 1.60, k) + .02)
        PN.rotation_euler = (0, -PI / 2, 0)
        cam((lerp(2.4, -1.2, ease(u)), lerp(-1.9, -2.4, u), lerp(2.2, 1.4, u)), (lerp(.6, -.45, ease(u)), 3.8, 1.02), 24, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_sleep(S, T):
    """Did the patient fall asleep? Burghi leans over the bed on tip toe, a claw to his mouth; the patient's lids go down; from under the night cap comes a snowflake snore, the bobble rises and falls."""
    tk = M.tent(.75)
    M.bed()
    P = Patient()
    b = M.burghi()
    ZZ = [M.chunk(None, .05, i, M.ICE(), .5, 2) for i in range(6)]

    def anim(t, lt, u):
        tk(t)
        q = .5 - .5 * math.cos(lt * 1.8)
        P.breathe(q * .7, .35 + .65 * ease(seg(u, .05, .35)))
        s = math.sin(lt * 2)
        bu(T, t, lt, b, -.72, .10, 1.05, z=.12, look=(.6, -.6), wide=.5, brow=-.4, nod=.24, tilt=-.10 + .03 * s, arms=(1.2, 2.05), blink=lt - 1.0)
        for i, o in enumerate(ZZ):
            f = (lt * .45 + i / 6) % 1
            o.location = (.05 + .35 * f + .08 * math.sin(f * 9), .12, 1.12 + .95 * f)
            o.scale = ((.4 + 1.6 * f) * (f < .96) * (u > .2) + 1e-3,) * 3
            o.rotation_euler = (f * 3, f * 2, i)
        cam((lerp(.95, -.20, ease(u)), lerp(-1.9, -1.5, u), lerp(1.75, 1.45, u)), (-.12, .3, 1.12), 27, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_film(S, T):
    """And at the same time the camera filmed new red coming out! A strip of film runs through the dark, picture after picture: the white tongue, a first red line, half, full; the last picture jumps out of the strip and gushes red over the ice."""
    M.air("eve", 1.2)
    G = M.Glacier()
    ST = K.empty("st", (0, 0, 0))
    bl = M.BLACK()
    PC = []
    g = np.random.default_rng(2)
    for i in range(6):
        h, w = 120, 190
        X, Z = np.meshgrid(np.linspace(-1, 1, w), np.linspace(0, 1, h))
        n = .5 + .25 * np.sin(X * 7 + 3 * np.sin(Z * 5)) + .10 * np.sin(X * 23 + Z * 11)
        a = np.ones((h, w, 4))
        ice = Z > .22
        a[..., 0] = np.where(ice, .10 + .14 * n, .42)
        a[..., 1] = np.where(ice, .38 + .28 * n, .50)
        a[..., 2] = np.where(ice, .26 + .20 * n, .34)
        dn = .82 - .16 * i * 1.02
        wd = .05 + .10 * (1 - Z) * 1.4
        rd = (np.abs(X + .06 * np.sin(Z * 14)) < wd) & (Z < .82) & (Z > dn)
        pool = ((X / .55) ** 2 + ((Z - .13) / .09) ** 2 < 1) & (i >= 4)
        for c, v_ in enumerate((.50, .018, .006)):
            a[..., c] = np.where(rd | pool, v_, a[..., c])
        a[..., :3] *= (1 - .25 * X ** 2)[..., None]
        e = K.empty("fr", (0, 0, 0))
        K.prim("cube", "fr", bl, e, loc=(0, .012, 0), scale=(.66, .010, .50), size=2, bevel=.004)
        M.sheet("pi", 2, 2, lambda p, q: (-.56 + 1.12 * p, -.004, -.35 + .70 * q), M.picture("pf%d" % i, a, .85, False), e)
        for s in (-1, 1):
            for j in range(7):
                K.prim("cube", "ho", M.CREAM(), e, loc=(-.56 + .187 * j, -.004, s * .435), scale=(.042, .006, .030), size=2, bevel=.006)
        PC.append(e)
    M.key(.9, (0, 3, 1.4))

    def anim(t, lt, u):
        k = seg(u, .02, .62)
        o = ease(seg(u, .62, .80))
        G.flow(t, .12 + .88 * ease(seg(u, .60, .92)))
        for i, e in enumerate(PC):
            x = (i - 5.2 * ease(k)) * 1.36
            e.location = (x, 2.2 + .10 * x * x, 1.55 + .05 * math.sin(lt * 3 + i) + 2.6 * o * (1 if i % 2 else -1.4))
            e.rotation_euler = (0, .03 * math.sin(lt * 2 + i), .16 * x + 1.2 * o)
        cam((lerp(-.8, .45, ease(u)), lerp(-1.4, .6, o) + .3 * u, lerp(1.4, 2.0, u)), (0, 5, lerp(1.55, 2.35, o)), lerp(27, 22, o), roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_who(S, T):
    """So... somebody is pressing on it! Burghi with a lamp creeps round the glacier's foot and pulls away a curtain of snow: behind it nobody, only his own shadow, huge, with raised arms, on the ice; he jumps."""
    M.air("night", 1.0)
    G = M.Glacier(red=False)
    y0 = min(G.wall(x, 1.2) for x in (-1, 0, 1, 2)) - 1.7
    b = M.burghi()
    LP = K.empty("lp", (0, 0, 0))
    V.lathe("lp", [(0, 0), (.07, 0), (.08, .02), (.06, .04), (.065, .18), (.02, .23), (0, .24)], M.AMBER(5.), LP, n=30)
    l = K.light("SPOT", (0, y0 - 2.2, .15), 900, (1, .66, .28), .03, (.5, y0 + 2, 1.7), None, 62, .4)
    K.light("AREA", (-3, y0 - 2.5, 2.6), 120, (.42, 1, .68), 1.4, (0, y0, 1.)).visible_glossy = False
    K.light("AREA", (2.5, y0 - 2.2, 2.2), 90, (1, .72, .36), 1.2, (0, y0, 1.)).visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .0, .45))
        j = seg(u, .55, .66)
        s = math.sin(lt * 17) * (u > .55)
        x = lerp(-1.5, .05, k)
        bu(T, t, lt, b, x, y0 - .4, lerp(.9, 2.5, ease(seg(u, .4, .52))) if u < .72 else lerp(2.5, .2, ease(seg(u, .72, .80))), z=.35 * math.sin(PI * j), look=(.4, .4), wide=.7 + .6 * (u > .5), brow=-.8, tilt=.05 * s, arms=(1.5 + 1.1 * j, 1.0 + 1.6 * j), blink=lt - 1.1)
        bpy.context.view_layer.update()
        LP.location = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((0, 0, -.24))
        l.location = (x - .2, y0 - 2.3, .15)
        cam((lerp(-2.2, 1.7, ease(u)), y0 - lerp(3.6, 3.2, u), lerp(1.0, 1.7, u)), (.25, y0 + .6, lerp(1.3, 1.65, u)), 24, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_squeeze(S, T):
    """It presses on itself. Its weight squeezes the water until it escapes through the cracks. In section: the thick ice sits on a flat amber cushion of water like a fat man on a hot water bottle; it sinks, the cushion bulges, amber needles shoot up through cracks, one finds the way out at the front."""
    K.world((.030, .045, .030), 1)
    H_.gradient((0, 20, -6), (70, 28), [(0, (.01, .035, .02)), (.35, (.03, .14, .08)), (.60, (.40, .32, .10)), (1, (.08, .20, .12))], .9)
    n, m = 170, 60
    xs, qs = np.linspace(-5.5, 3.6, n), np.linspace(0, 1, m)
    IC = K.mesh("ice", [(0, 0, 0)] * (n * m), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], K.pbr("ic2", (.05, .34, .22), .15, coat=.8, bump=.4, bscale=2, col2=(.16, .54, .36), cscale=.6, sss=.2), None)
    ns = np.array([K.fbm(x * .5, 1, 2, 4) for x in xs])
    top = np.where(xs < 1.6, 3.2 + .3 * ns, 3.2 + .3 * ns - 2.2 * np.maximum(0, (xs - 1.6) / 2.0) ** 1.5)
    CU = K.mesh("cu", [(0, 0, 0)] * (n * 14), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(13) for i in range(n - 1)], K.pbr("cus", (.62, .20, .010), .06, coat=1., emit=(1, .26, .008), es=.25), None)
    K.prim("cube", "bed", R.mat("bed", (.15, .07, .028), .9, bump=1., bscale=4), None, loc=(0, 5.2, -1.0), scale=(12, .5, 1.02), size=2)
    EY = []
    for s in (-1, 1):
        e = K.empty("ey", (-1.7 + .42 * s, 4.86, 2.0))
        K.prim("uv_sphere", "ey", M.CREAM(), e, scale=(.27, .15, .29), segments=40, ring_count=24)
        K.prim("uv_sphere", "ey", M.BLACK(), e, loc=(0, -.125, -.05), scale=(.105, .04, .115), segments=30, ring_count=18)
        l_ = K.prim("uv_sphere", "ey", M.ICE(), e, loc=(0, -.01, .12), scale=(.29, .165, .21), segments=40, ring_count=24)
        EY.append((e, l_))
    MO = K.tube("mo", [(-2.0, 4.72, 1.35), (-1.7, 4.68, 1.40), (-1.4, 4.72, 1.35)], .035, M.BLACK())
    vm = K.pbr("vn2", (.55, .16, .008), .2, coat=1., emit=(1, .26, .008), es=.7)
    CR = []
    for i, (x, h, d) in enumerate(((-4.2, 1.2, -.3), (-3.0, .9, .2), (-.6, 1.6, .5), (.4, 1.1, -.3))):
        q = random.Random(i)
        p = [Vector((x + d * j / 9 + q.uniform(-.07, .07), 4.87, .35 + h * j / 9)) for j in range(10)]
        CR.append((K.tube("cr", p, .055, vm, None, [1.3, 1, .7, .3]), .30 + .07 * i))
    p = [Vector((.9 + 2.05 * j / 14, 4.86, .45 + 1.05 * math.sin(j / 14 * 1.9) + .05 * math.sin(j * 1.7))) for j in range(15)]
    CR.append((K.tube("cr", p, .085, vm, None, [1.2, 1, 1]), .48))
    for c, _ in CR:
        c.data.bevel_factor_mapping_end = "SPLINE"
    end = p[-1]
    RE = W.Dots(420, (.62, .035, .006), .2, "re")
    A = np.random.default_rng(3).random((420, 4))
    K.light("AREA", (-3, -1, 6), 620, (1, .80, .44), 3, (0, 5, 1.5)).visible_glossy = False
    K.light("AREA", (5, 0, 4), 360, (.46, 1, .68), 3, (0, 5, 1.5)).visible_glossy = False
    b = M.burghi()

    def anim(t, lt, u):
        k = ease(seg(u, .10, .50)) + .03 * math.sin(lt * 4) * (u > .5)
        base = .36 - .20 * k
        V_ = []
        tp = top - .34 * k
        bl = base + .05 * np.sin(xs * 2.2)
        for q in qs:
            V_.append(np.column_stack([xs + .10 * k * np.sin(q * PI) * np.sign(xs + 1), 5 + .12 * np.sin(xs * 1.7 + q * 7), bl + (tp - bl) * q]))
        IC.data.vertices.foreach_set("co", np.stack(V_).astype(np.float32).ravel())
        IC.data.update()
        C_ = []
        w = np.clip((xs + 5.5) / .5, 0, 1) * np.clip((2.0 + .5 * k - xs) / .4, 0, 1)
        for j in range(14):
            a = PI * j / 13
            C_.append(np.column_stack([xs, 4.95 - .28 * math.sin(a) * w * (1 + .35 * k), .02 + (bl + .03) * (.5 - .5 * math.cos(a)) * w]))
        CU.data.vertices.foreach_set("co", np.stack(C_).astype(np.float32).ravel())
        CU.data.update()
        for (e, l_), s in zip(EY, (-1, 1)):
            e.location.z = 2.0 - .22 * k
            l_.location.z = .12 - .06 * k
        for q_, z_ in zip(MO.data.splines[0].bezier_points, (1.35, 1.40 + .06 * k, 1.35)):
            q_.co.z = z_ - .2 * k
        for c, t0 in CR:
            c.data.bevel_factor_end = max(.001, ease(seg(u, t0, t0 + .20)))
        f = (lt * .8 + A[:, 0]) % 1
        RE.set(np.column_stack([end.x + .9 * f + .25 * (A[:, 1] - .5) * f, 4.7 + .35 * (A[:, 2] - .5), np.maximum(.06, end.z + .35 * f - 2.6 * f * f)]), .045 * A[:, 3] * (u > .66) + 1e-5)
        bu(T, t, lt, b, 4.1, 3.9, -.5, look=(-.7, .1), wide=.9, brow=-.5, tilt=.05 * math.sin(lt * 3), arms=(1.2, 1.6), blink=lt - 1.6)
        cam((lerp(-3.0, 1.9, ease(u)), lerp(-.6, -1.3, u), lerp(1.7, 1.5, u)), (lerp(-2.1, .75, ease(u)), 5, lerp(1.35, 1.25, u)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_ketchup(S, T):
    """Like ketchup under an elephant! An elephant in a tutu sits down on a ketchup bottle; the bottle bulges, its lid pops off, a red jet writes a loop in the air and lands on a plate of chips in front of Burghi."""
    K.world((.05, .045, .022), 1)
    H_.gradient((0, 9, -3), (34, 14), [(0, (.20, .10, .02)), (.45, (.55, .34, .06)), (.7, (.20, .34, .10)), (1, (.04, .20, .11))], .9)
    K.terrain("fl", R.mat("chq", (.05, .22, .12), .35, coat=.5), (14, 12), 20, lambda x, y: 0, None)
    K.light("AREA", (-3, -3.6, 4), 460, (1, .80, .46), 1.6, (0, 1.4, 1)).visible_glossy = False
    K.light("AREA", (3, -2.6, 2.6), 170, (.45, 1, .68), 1.6, (0, 1.4, 1)).visible_glossy = False
    K.light("AREA", (.5, 4, 4), 260, (1, .72, .36), 1.6, (0, 1.4, 1)).visible_glossy = False
    EL = K.empty("el", (-.75, 1.9, 0))
    em = R.mat("elm2", (.22, .23, .17), .85, bump=.8, bscale=8, col2=(.17, .18, .13), cscale=2)
    K.prim("uv_sphere", "el", em, EL, loc=(0, 0, 1.0), scale=(1.0, .88, .92), segments=70, ring_count=40)
    HD = K.empty("hd", (.10, -.55, 1.85), EL)
    K.prim("uv_sphere", "el", em, HD, scale=(.56, .50, .52), segments=60, ring_count=36)
    TK = K.tube("el", [(0, -.42, -.05), (.02, -.80, -.35), (.10, -.85, -.80), (.28, -.98, -.98)], .15, em, HD, [1.3, 1, .75, .6])
    EA = []
    for s in (-1, 1):
        e = K.empty("ea", (s * .46, .10, .10), HD)
        K.prim("uv_sphere", "el", em, e, loc=(s * .36, 0, -.02), scale=(.44, .06, .50), segments=44, ring_count=24)
        EA.append((e, s))
        K.prim("uv_sphere", "ey", M.CREAM(), HD, loc=(s * .20, -.44, .14), scale=(.095, .06, .105), segments=30, ring_count=18)
        K.prim("uv_sphere", "ey", M.BLACK(), HD, loc=(s * .19, -.495, .13), scale=(.042, .02, .048), segments=22, ring_count=14)
        K.tube("tu", [(s * .22, -.44, -.16), (s * .30, -.72, -.28), (s * .32, -.90, -.16)], .05, M.CREAM(), HD, [1.2, 1, .3])
        K.tube("lg", [(s * .52, -.45, .55), (s * .66, -.95, .35), (s * .70, -1.25, .24)], .24, em, EL, [1.1, 1, 1.05])
    n, k_ = 130, 8
    v = []
    for j in range(k_):
        q = j / (k_ - 1)
        for i in range(n):
            a = 2 * PI * i / n
            r = .98 + .52 * q
            v.append((r * math.cos(a), .9 * r * math.sin(a), 1.02 - .05 * q + .10 * q * math.sin(15 * a)))
    K.mesh("tt", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k_ - 1) for i in range(n)], R.mat("ttm", (.62, .34, .03), .7, sss=.2), EL).modifiers.new("t", "SOLIDIFY").thickness = .012
    BO = K.empty("bo", (.12, .95, .20))
    BO.rotation_euler = (0, PI / 2 - .12, -.18)
    V.lathe("bo", [(0, -.42), (.17, -.42), (.185, -.36), (.185, .12), (.12, .30), (.07, .36), (.07, .42), (0, .42)], M.REDB(), BO, n=60)
    K.prim("cylinder", "bo", M.CREAM(), BO, loc=(0, 0, -.12), radius=.188, depth=.30, vertices=60)
    LD = K.prim("cylinder", "ld", M.CREAM(), None, radius=.082, depth=.09, vertices=40, bevel=.012)
    JT = K.tube("jt", [(0, 0, 0)] * 26, .042, M.RED(), None)
    JT.data.bevel_factor_mapping_end = "SPLINE"
    V.lathe("pl", [(0, 0), (.22, 0), (.36, .05), (.37, .06), (.22, .02), (0, .02)], M.CREAM(), None, n=70).location = (1.95, .55, .02)
    q = random.Random(5)
    for i in range(34):
        o = K.prim("cube", "fr", R.mat("fri", (.72, .42, .06), .6), None, loc=(1.95 + q.uniform(-.17, .17), .55 + q.uniform(-.17, .17), .07 + .16 * q.random()), rot=(q.uniform(-.5, .5), q.uniform(-.5, .5), q.uniform(0, 3)), scale=(.15, .020, .020), size=2, bevel=.004)
    BL = K.prim("uv_sphere", "bl", M.RED(), None, loc=(1.95, .55, .27), radius=1, segments=36, ring_count=20)
    b = M.burghi()

    def anim(t, lt, u):
        d = seg(u, .06, .26) ** 2
        w = math.sin(lt * 19) * math.exp(-max(0, u - .26) * 12) * (u > .26)
        EL.location.z = lerp(1.1, .10, d) + .05 * w
        EL.scale = (1 + .04 * w, 1 + .04 * w, 1 - .05 * w)
        HD.rotation_euler = (0, .06 * math.sin(lt * 3), .25)
        for e, s in EA:
            e.rotation_euler = (0, s * .25 * math.sin(lt * 8), s * -.35)
        BO.scale = (1 - .42 * d, 1 + .45 * d, 1.)
        g = seg(u, .27, .34)
        m0 = BO.matrix_basis @ Vector((0, 0, .44))
        LD.location = m0 + Vector((2.0 * seg(u, .27, .6), -.4 * seg(u, .27, .6), 2.8 * seg(u, .27, .6) - 1.2 * seg(u, .27, .7) ** 2))
        LD.rotation_euler = (lt * 7 * (g > 0), PI / 2 + lt * 5 * (g > 0), 0)
        pl = Vector((1.95, .55, .22))
        for i, p in enumerate(JT.data.splines[0].bezier_points):
            f = i / 25
            a = 2 * PI * max(0, min(1, (f - .30) / .36))
            p.co = m0.lerp(pl, f) + Vector((-.30 * math.sin(a), 0, 1.35 * math.sin(PI * f) + .30 * (1 - math.cos(a)))) + Vector((0, .03 * math.sin(f * 20 - lt * 20), .02 * math.sin(f * 14 - lt * 17)))
        JT.data.bevel_factor_end = max(.001, seg(u, .28, .56))
        JT.data.bevel_factor_start = min(.99, seg(u, .80, .99))
        r = ease(seg(u, .55, .95))
        BL.scale = (.20 * r + 1e-3, .19 * r + 1e-3, .09 * r + 1e-3)
        bu(T, t, lt, b, 1.95, 1.45, -.10, look=(-.2, -.4 + .8 * (.3 < u < .55)), wide=.9, brow=.7, tilt=.06 * math.sin(lt * 5), arms=(1.6, 1.6), blink=lt - 1.0)
        cam((lerp(-1.0, 1.1, ease(u)), lerp(-3.2, -2.7, u), lerp(.8, 1.7, u)), (.62, 1.3, lerp(1.15, 1.05, u)), 24, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_beat(S, T):
    """Exactly like it. It is quiet, then it pushes, then it is quiet. The whole glacier front, seen from the air: the red runs in three great beats; in time with it the wall swells and sinks; rings run over the lake ice; Ziad on the shore beats time like a conductor."""
    M.air("eve", 1.15)
    G = M.Glacier()
    z = M.ziad((-2.6, 5.8, 0), 2.6)
    M.key(1.2, (-2.4, 5.8, 1.2))
    K.light("AREA", (1, 5, 5), 420, (1, .80, .46), 2, (0, 10, 2)).visible_glossy = False
    rg = K.pbr("rgr", (.56, .05, .010), .2, coat=1.)
    RG = [K.prim("torus", "rg", rg, None, loc=(.2, 7.0, .05), major_radius=1, minor_radius=.012, major_segments=100, minor_segments=8) for _ in range(5)]
    ic = [o for o in bpy.data.objects if o.name.startswith("ic")]

    def anim(t, lt, u):
        ph = (lt * .55) % 1
        k = math.exp(-((ph - .32) / .16) ** 2)
        G.flow(t, 1.)
        G.F.scale = (1 + .55 * k, 1 + .02 * k, 1 + .05 * k)
        for o in ic:
            o.scale = (1, 1 - .012 * k, 1 + .035 * k)
        for i, o in enumerate(RG):
            f = (lt * .55 + .25 - i * .09) % 1
            o.scale = ((.8 + 5.5 * f), (.6 + 3.4 * f), 1 + 1.5 * (1 - f)) if f < .8 else (1e-3,) * 3
        s = math.sin((ph - .32) * 2 * PI)
        zi(T, t, z, (.42, -.36, 1.45 + .32 * k, -1.0, .5), (-.42, -.36, 1.45 + .32 * k, -1.0, .5), 1., brows=.7, yaw=.2, pitch=-.08, blink=lt - 1.7)
        cam((lerp(-4.0, -1.2, ease(u)), lerp(1.2, 2.2, u), lerp(1.3, 3.0, ease(u))), (lerp(-1.1, -.5, u), 9, lerp(2.0, 1.95, u)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_pulse(S, T):
    """This is not a bleeding, Ziad. This is a pulse! Burghi, both claws round the cool wrist of the ice, his ears on the beat; the pulse runs as a green gold line across the dark behind him, a hill for every beat; he beams."""
    tk = M.tent(.8)
    M.bed()
    P = Patient()
    b = M.burghi()
    z = M.ziad((1.25, .15, 0), -.75)
    n = 200
    LN = K.mesh("ln", [(0, 0, 0)] * (2 * n), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], K.pbr("lnm", (.25, .8, .05), .4, emit=(.42, 1, .05), es=1.1), None)
    K.prim("cube", "sc", M.BRASS(), None, loc=(-.05, 1.52, 1.80), scale=(1.02, .05, .40), size=2, bevel=.05)
    K.prim("cube", "sc", K.pbr("scb", (.006, .03, .018), .15, coat=1.), None, loc=(-.05, 1.47, 1.80), scale=(.94, .02, .33), size=2, bevel=.03)

    def beat(x):
        x = x % 1
        return .85 * math.exp(-((x - .4) / .03) ** 2) - .35 * math.exp(-((x - .47) / .025) ** 2) + .18 * math.exp(-((x - .68) / .06) ** 2) + .10 * math.exp(-((x - .25) / .04) ** 2)

    def anim(t, lt, u):
        tk(t)
        w = 1.1 * lt
        q = max(0, beat(w))
        P.breathe(.25 + .8 * q, .30)
        v = []
        for i in range(n):
            x = i / (n - 1)
            zz = 1.76 + .24 * beat(x * 2.2 - 1.2 + w * 1.0)
            v += [(-.95 + 1.8 * x, 1.440, zz - .010), (-.95 + 1.8 * x, 1.440, zz + .010)]
        LN.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        LN.data.update()
        k = ease(seg(u, .40, .55))
        bu(T, t, lt, b, -.45, -.02, lerp(.85, .15, k), look=(lerp(.6, .3, k), lerp(-.2, .1, k)), wide=.5 + .5 * k, brow=lerp(-.2, .9, k), tilt=.10 * q, arms=(1.5 + .5 * k, 1.5 + .6 * k), blink=lt - 1.1)
        zi(T, t, z, (.20, -.28, 1.02, -1.2, .5), (-.22, -.30, 1.08, -1.1, .5), 1., brows=.6, yaw=.25, pitch=.06, blink=lt - 1.9)
        cam((lerp(-1.2, .5, ease(u)), lerp(-2.4, -2.0, u), lerp(1.3, 1.5, u)), (.10, .3, 1.28), 26, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_medal(S, T):
    """And now you have become a doctor. Ziad puts a proper stethoscope of gold round Burghi's neck; Burghi's eyes become wet; the patient claps with two lumps of ice; the plaster on the wall falls off by itself."""
    tk = M.tent()
    M.bed(loc=(0, 1.05, 0))
    P = Patient((-.55, 1.1, .98), .9)
    b = M.burghi(steth=False)
    z = M.ziad((.70, .05, 0), -1.0)
    gd = K.pbr("gld", (.95, .58, .12), .14, 1.)
    RB = K.tube("rb", [(0, 0, 0)] * 9, .018, gd)
    MD = K.prim("cylinder", "md", gd, None, radius=.075, depth=.025, vertices=50, bevel=.008)
    TR = [K.prim("uv_sphere", "tr", K.pbr("ter", (.60, 1, .82), .02, coat=1., alpha=.8), None, radius=.030, segments=20, ring_count=12) for _ in range(2)]
    PL = M.plaster(.55)
    HN = [M.chunk(None, .11, 3 + i, M.ICE(), .8, 3) for i in range(2)]
    SP = W.Dots(120, (1, .55, .08), 2., "sp")
    A = np.random.default_rng(3).random((120, 4))

    def anim(t, lt, u):
        tk(t)
        P.breathe(.3 + .2 * math.sin(lt * 2), .2)
        k = ease(seg(u, .12, .42))
        bu(T, t, lt, b, -.08, .05, .35, look=(.5 * (1 - k), .2), wide=.9, brow=lerp(-.3, .9, k), nod=-.05 + .10 * math.sin(PI * seg(u, .3, .5)), tilt=.05 * math.sin(lt * 2), arms=(1.0, 1.0), blink=lt - 2.2)
        bpy.context.view_layer.update()
        B = bpy.data.objects["b_body"].matrix_world
        up = 1 - k
        for i, p in enumerate(RB.data.splines[0].bezier_points):
            a = -PI / 2 + 2 * PI * (i + .5) / 9
            p.co = B @ Vector((.21 * math.cos(a) * (1 + .9 * up), .20 * math.sin(a) * (1 + .6 * up) - .06, .24 + .0 + .55 * up * 1.35 - .14 * max(0, -math.sin(a))))
        m = B @ Vector((0, -.29, .02 + .70 * up))
        MD.location, MD.rotation_euler = m, (PI / 2, 0, .35)
        g = ease(seg(u, .48, .62))
        q = z.matrix_world.inverted()
        h1, h2 = q @ (B @ Vector((.30, -.12, .30 + .74 * up))), q @ (B @ Vector((-.22, -.16, .30 + .74 * up)))
        zi(T, t, z, (lerp(max(.05, h2.x if h2.x > h1.x else h1.x), .24, g), lerp(max(-.62, min(h1.y, h2.y)), -.25, g), lerp(h1.z, 1.05, g), -1.0, .4), (lerp(min(-.05, h1.x if h2.x > h1.x else h2.x), -.24, g), lerp(max(-.62, min(h1.y, h2.y)), -.25, g), lerp(h1.z, 1.05, g), -1.0, .4), 1., brows=.6, yaw=.1, pitch=.14, blink=lt - 1.5)
        H = bpy.data.objects["b_head"].matrix_world
        for i, (o, s) in enumerate(zip(TR, (-1, 1))):
            f = (lt * .8 + .5 * i) % 1
            o.location = H @ Vector((s * .14, -.31, -.02 - .30 * f))
            o.scale = ((u > .55) * (1 - .3 * f) + 1e-3,) * 3
        c = abs(math.sin(lt * 7)) * (u > .5)
        for o, s in zip(HN, (-1, 1)):
            o.location = (-.55 + s * (.10 + .16 * c), .62, 1.02 + .20 * (u > .5))
        f = seg(u, .70, .95)
        PL.location, PL.rotation_euler = (1.15 - .25 * math.sin(f * 7), 1.75 - .4 * f, 1.85 - 1.7 * f), (.2 + f * .9, .5 * math.sin(f * 8), .2)
        f = (lt * .8 + A[:, 0]) % 1
        an = 2 * PI * A[:, 1]
        SP.set(np.column_stack([m.x + (.1 + .45 * f) * np.cos(an), m.y - .04 - .1 * f, m.z + (.1 + .45 * f) * np.sin(an)]), .008 * (1 - f) * (.40 < u < .72))
        cam((lerp(-1.1, .35, ease(u)), lerp(-2.3, -1.9, u), lerp(1.15, 1.4, u)), (.10, .1, 1.12), 27, roll=lerp(-.05, .05, u))
        return {}
    return anim
