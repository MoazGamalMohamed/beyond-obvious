"""FILM 17, scene 7: inside the vein.

Lines: (whoosh: down a slide, round a bend, splash) 0 B I am swimming in my patient! this does not happen in a hospital! | 1 Z the length of this passage is about ninety metres | 2 B and why does the water not freeze here? | 3 Z it has two tricks; taste a drop and you will know the first | 4 B salty! very salty! like the tears of a whale! |
5 Z its salt is twice the salt of the sea or more; and salt delays freezing | 6 B and the second? | 7 Z when a part of the water freezes, it gives off heat! | 8 B wait: freezing... warms?! | 9 Z yes! it warms the ice around it, so the way stays open | 10 B snow that works as a heater! I will buy one! | 11 Z and this is the coldest glacier we know in which water always runs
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
SOURCES = [(1, 1, "UAF 2017"), (5, 5, "Science 2009"), (7, 7, "UAF 2017"), (9, 9, "UAF 2017"), (11, 11, "UAF 2017")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_slide)), dict(t0=w(0) - .3, f=live(s_swim)), dict(t0=w(1) - .3, f=live(s_tape)), dict(t0=w(2) - .3, f=live(s_cold)), dict(t0=w(3) - .3, f=live(s_drop)), dict(t0=w(4) - .3, f=live(s_salty)), dict(t0=w(5) - .3, f=live(s_salt)),
            dict(t0=w(6) - .3, f=live(s_two)), dict(t0=w(7) - .3, f=live(s_flower)), dict(t0=w(8) - .3, f=live(s_warm)), dict(t0=w(9) - .3, f=live(s_iris)), dict(t0=w(10) - .3, f=live(s_heater)), dict(t0=w(11) - .3, f=live(s_mountain))]


BRINE = lambda: K.pbr("brine", (.72, .26, .02), .04, coat=1., alpha=.90, bump=.12, bscale=4, emit=(1, .30, .02), es=.16)


class Vein:
    """A winding passage through glass ice, amber water at its floor. path(y) -> x, z of its middle; tick(t) moves the water; lamps glow behind the ice."""

    def __init__(self, r=1.45, y0=-4, y1=46, curl=1., water=.62, seed=2):
        self.c, self.r, self.wl, self.y0, self.y1 = curl, r, water, y0, y1
        n, m = 150, 64
        v = []
        for j in range(n):
            y = y0 + (y1 - y0) * j / (n - 1)
            cx, cz = self.path(y)
            for i in range(m):
                a = 2 * PI * i / m
                q = r * (1 + .26 * K.fbm(math.cos(a) * 1.4 + seed, math.sin(a) * 1.4, y * .45, 4) + .05 * math.sin(4 * a + y * 1.2))
                v.append((cx + q * math.cos(a), y, cz + q * math.sin(a)))
        im = K.pbr("tun", (.06, .42, .27), .07, coat=1., bump=.45, bscale=2.4, col2=(.20, .66, .42), cscale=.8, sss=.3)
        K.mesh("tun", v, [(j * m + i, (j + 1) * m + i, (j + 1) * m + (i + 1) % m, j * m + (i + 1) % m) for j in range(n - 1) for i in range(m)], im, None)
        self.N = 230
        self.W = K.mesh("wt", [(0, 0, 0)] * (self.N * 14), [(j * 14 + i, j * 14 + i + 1, (j + 1) * 14 + i + 1, (j + 1) * 14 + i) for j in range(self.N - 1) for i in range(13)], BRINE(), None)
        for k in range(6):
            y = y0 + 4 + 7 * k
            x, z = self.path(y)
            K.light("POINT", (x + .5 * (-1) ** k, y, z + .75), 95, ((1, .62, .22), (.45, 1, .62))[k % 2], .35).visible_glossy = False

    def path(self, y):
        k = self.c * min(1, max(0, (y - 1.5) / 6))
        return k * 1.6 * math.sin(y * .22), 1.3 + k * .8 * math.sin(y * .15 + .5) - k * .4

    def level(self, y):
        return self.path(y)[1] - self.r * self.wl

    def tick(self, t, v=5.):
        y = np.linspace(self.y0, self.y1, self.N)
        P = []
        c = np.array([self.path(q) for q in y])
        for i in range(14):
            a = -1 + 2 * i / 13
            P.append(np.column_stack([c[:, 0] + a * self.r * 1.02, y, c[:, 1] - self.r * self.wl + .035 * np.sin(y * 3.1 + t * v + a * 4) + .022 * np.sin(y * 6.3 + t * v * 1.4 - a * 9) + .03 * abs(a) ** 3]))
        self.W.data.vertices.foreach_set("co", np.stack(P, 1).astype(np.float32).ravel())
        self.W.data.update()


def dark():
    K.world((.030, .040, .022), 1)


def s_slide(S, T):
    """(no words) Whoosh: down the slide. We rush through a winding pipe of green ice behind Burghi, who holds both claws up; Ziad sits behind him; amber water spouts left and right; a bend, one more bend."""
    dark()
    vn = Vein(1.55, -6, 70, 1.5)
    b = M.burghi()
    z = M.ziad((0, 0, 0), PI)
    SP = W.Dots(240, (.95, .45, .06), .15, "sp")
    A = np.random.default_rng(3).random((240, 4))
    l = K.light("POINT", (0, 0, 0), 60, (1, .70, .34), .3)
    l.visible_glossy = False

    def anim(t, lt, u):
        y = 2 + 11.5 * lt
        vn.tick(t, 14)
        x, cz = vn.path(y)
        x2, _ = vn.path(y + 1)
        dx = x2 - x
        s = math.sin(lt * 13)
        bu(T, t, lt, b, x, y, PI - .75, z=vn.level(y) - .16 + .05 * abs(s), look=(-.4, .2), wide=1.1, brow=.6, tilt=.12 * s + .5 * dx, arms=(2.5 + .3 * s, 2.5 - .3 * s), blink=9)
        y2 = y - 1.15
        xz, _ = vn.path(y2)
        z.location, z.rotation_euler = (xz + .08, y2, vn.level(y2) - .42 + .04 * abs(s)), (-.30, -.5 * dx, PI + .6)
        zi(T, t, z, (.42, -.18, 1.55 + .06 * s, -.6, .8), (-.42, -.18, 1.55 - .06 * s, -.6, .8), 1., brows=.9, yaw=-.4, blink=9)
        f = (lt * 2.2 + A[:, 0]) % 1
        sd = np.sign(A[:, 1] - .5)
        SP.set(np.column_stack([x + sd * (.3 + 1.0 * f * A[:, 2]), y - .4 - 2.2 * f, vn.level(y) + .05 + 2.6 * f * (1 - f) * (.3 + A[:, 3])]), .012 + .026 * A[:, 2] * (1 - f))
        yc = y - 3.6
        xc, zc = vn.path(yc)
        l.location = (xc, yc + .8, zc + .5)
        cam((xc + .35 * math.sin(lt * 2), yc, zc + .42), (x, y + 1.2, vn.level(y) + .95), 19, roll=lerp(-.25, .25, .5 + .5 * math.sin(lt * 2.4)))
        return {}
    return anim


def s_swim(S, T):
    """I am swimming in my patient! Burghi floats on his back in a red and yellow rubber ring, spouts a little fountain, a rubber duck behind him; light runs over the ice ceiling."""
    dark()
    vn = Vein(1.7, -4, 34, .5)
    b = M.burghi(steth=False)
    RG = K.empty("rg", (0, 0, 0))
    for i in range(12):
        a0 = 2 * PI * i / 12
        K.tube("rg", [(.46 * math.cos(a0 + 2 * PI / 12 * q), .46 * math.sin(a0 + 2 * PI / 12 * q), 0) for q in (0, .33, .67, 1.)], .125, (M.REDB(), M.YEL())[i % 2], RG)
    DK = K.empty("dk", (0, 0, 0))
    K.prim("uv_sphere", "dk", M.YEL(), DK, scale=(.11, .15, .09), segments=30, ring_count=18)
    K.prim("uv_sphere", "dk", M.YEL(), DK, loc=(0, -.09, .12), radius=.075, segments=30, ring_count=18)
    K.prim("cone", "dk", M.REDB(), DK, loc=(0, -.18, .115), rot=(PI / 2, 0, 0), radius1=.034, radius2=.010, depth=.07, vertices=20)
    for s in (-1, 1):
        K.prim("uv_sphere", "dk", M.BLACK(), DK, loc=(s * .032, -.152, .145), radius=.012, segments=12, ring_count=8)
    FT = W.Dots(90, (.95, .50, .08), .2, "ft")
    A = np.random.default_rng(3).random((90, 3))
    M.key(.8, (0, 1.6, .8))

    def anim(t, lt, u):
        vn.tick(t, 4)
        y = 1.9 - .5 * u
        wl = vn.level(y)
        s = math.sin(lt * 2.4)
        RG.location, RG.rotation_euler = (.05 * s, y, wl + .06 + .03 * s), (.05 * s, .06 * math.cos(lt * 2), .4 + .25 * lt)
        bu(T, t, lt, b, .05 * s, y, .10, z=wl - .42 + .03 * s, look=(.2 * s, .1), wide=.5, brow=.9, tilt=.08 * s, arms=(1.4 + .3 * s, 1.4 - .3 * s), blink=lt - 1.7)
        b.rotation_euler.x = -.28
        DK.location, DK.rotation_euler = (.95 - .5 * u, y - .55, wl + .05 + .03 * math.sin(lt * 3)), (0, .1 * s, -.7)
        f = (lt * 1.2 + A[:, 0]) % 1
        an = 2 * PI * A[:, 1]
        FT.set(np.column_stack([.05 * s + .22 * f * np.cos(an), y + .05 + .22 * f * np.sin(an), wl + 1.25 + 1.9 * f * (.75 - f)]), .013 * (1 - .5 * f) * (u > .5))
        cam((lerp(-1.0, .7, ease(u)), lerp(-1.5, -.9, u), wl + lerp(.45, 1.35, u)), (.12, y, wl + .55), 23, roll=lerp(-.12, .08, u))
        return {}
    return anim


def s_tape(S, T):
    """The length of this passage is about ninety metres. Ziad lets go of a measuring tape: the yellow band shoots away along the bends of the passage, we ride on its brass end; 30, 60, 90 stand on it."""
    dark()
    vn = Vein(1.6, -5, 60, 1.3)
    z = M.ziad((-.75, .8, vn.level(1) - .35), -.35 + PI)
    TP = K.mesh("tp", [(0, 0, 0)] * 400, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(199)], M.YEL(), None)
    TP.modifiers.new("t", "SOLIDIFY").thickness = .012
    TK = K.mesh("tk", [(0, 0, 0)] * (4 * 160), [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(160)], M.BLACK(), None, smooth=False)
    HK = K.prim("cube", "hk", M.BRASS(), None, scale=(.13, .02, .09), size=2, bevel=.01)
    l = K.light("POINT", (0, 0, 0), 55, (1, .74, .40), .3)
    l.visible_glossy = False

    def pt(y, dx=0., dz=0.):
        x, _ = vn.path(y)
        k = min(1, max(0, (y - .9) / 3))
        return (lerp(-.35, x + .12 * math.sin(y * .7), k) + dx, y, lerp(vn.level(.9) + 1.0, vn.level(y) + .55 + .10 * math.sin(y * .9), k) + dz)

    def anim(t, lt, u):
        vn.tick(t, 5)
        k = ease(seg(u, .10, .95))
        y1 = lerp(1.6, 43, k)
        v, w = [], []
        for i in range(200):
            y = .9 + (y1 - .9) * i / 199
            v += [pt(y, 0, -.075), pt(y, 0, .075)]
        for i in range(160):
            y = 1.2 + .27 * i
            y = y if y < y1 else 1.0
            h = .075 if i % 5 == 0 else .03
            a, b_ = pt(y, -.012, .072), pt(y + .02, -.012, .072)
            a2, b2 = pt(y, .012, .072), pt(y + .02, .012, .072)
            w += [a, b_, (b_[0], b_[1], b_[2] - h), (a[0], a[1], a[2] - h)]
        TP.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        TP.data.update()
        TK.data.vertices.foreach_set("co", np.array(w, np.float32).ravel())
        TK.data.update()
        HK.location = pt(y1)
        zi(T, t, z, None, (-.42, -.40, 1.35, -1.5, .3), 1., brows=.5, yaw=-.2, blink=lt - .8)
        yc = lerp(-2.6, y1 - 3.2, ease(seg(u, .12, .35)))
        xc, zc = vn.path(yc)
        l.location = (xc, yc + 1.2, zc + .5)
        cam((xc + .45, yc, zc + .15), pt(lerp(1.2, y1 + .4, ease(seg(u, .05, .30))), 0, .08), 21, roll=.16 * math.sin(lt * 1.8))
        return {}
    return anim


def s_cold(S, T):
    """And why does the water not freeze here? Burghi stands in the amber stream, icicles on his nose, cap and claws, he taps with a hammer: his own arm rings like a bell, but the water at his wheel runs on, soft and quick."""
    dark()
    vn = Vein(1.7, -4, 34, .6)
    b = M.burghi()
    HD, BD = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    im = K.pbr("icl", (.70, 1, .80), .04, coat=1., alpha=.75)
    for i in range(13):
        q = random.Random(i)
        a = -1.35 + 2.7 * i / 12
        L_ = q.uniform(.10, .26)
        V.lathe("il", [(0, -L_), (.008, -L_ + .02), (.030, -.03), (.036, .02), (0, .05)], im, HD, n=16).location = (.355 * math.sin(a), -.29 * math.cos(a), .32)
    for i in range(7):
        a = -1. + 2. * i / 6
        V.lathe("il", [(0, -.14), (.007, -.12), (.024, -.02), (0, .04)], im, BD, n=16).location = (.27 * math.sin(a), -.235 * math.cos(a), .16)
    HM = K.empty("hm", (0, 0, 0))
    K.tube("hm", [(0, 0, -.12), (0, 0, .30)], .016, M.WOOD(), HM)
    K.prim("cylinder", "hm", M.REDB(), HM, loc=(0, 0, .32), rot=(0, PI / 2, 0), radius=.05, depth=.18, vertices=36, bevel=.01)
    FL = W.Dots(140, (.85, 1, .85), .4, "fl")
    A = np.random.default_rng(3).random((140, 4))
    M.key(.9, (0, 1.6, .9))

    def anim(t, lt, u):
        vn.tick(t, 7)
        y = 1.7
        wl = vn.level(y)
        s = math.sin(lt * 34) * .02
        h = max(0, math.sin(lt * 5.5))
        bu(T, t, lt, b, .02 + s, y, .30, z=wl - .20, look=(-.3, -.7), wide=.3, brow=-.7, nod=.12, tilt=.04 * math.sin(lt * 2), arms=(1.5, 1.0 + .7 * h), shake=.8, blink=lt - 1.0)
        bpy.context.view_layer.update()
        HM.location = bpy.data.objects["b_hand.-1"].matrix_world.translation
        HM.rotation_euler = (.3, .9 - 1.1 * h, 0)
        f = (lt * .16 + A[:, 0]) % 1
        FL.set(np.column_stack([-1.4 + 2.8 * A[:, 1] + .1 * np.sin(lt * 2 + A[:, 3] * 9), -.5 + 4 * A[:, 2], wl + 2.3 * (1 - f)]), .008 + .010 * A[:, 3])
        cam((lerp(.95, -.6, ease(u)), lerp(-1.1, -.7, u), wl + lerp(.35, 1.1, u)), (-.03, y, wl + .75), 25, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_drop(S, T):
    """It has two tricks. Taste a drop, and you will know the first. A single amber drop on the end of a long silver spoon, near and huge; in it, upside down, the passage and Burghi; Ziad behind it, one eyebrow up."""
    dark()
    vn = Vein(1.7, -4, 34, .6)
    wl = vn.level(1.4)
    z = M.ziad((-.15, 1.5, wl - .28), .10)
    b = M.burghi()
    SN = K.empty("sn", (0, 0, 0))
    K.tube("sn", [(0, .55, -.05), (0, .16, .02), (0, .06, 0)], .010, M.STEEL(), SN)
    K.prim("uv_sphere", "sn", M.STEEL(), SN, loc=(0, 0, -.018), scale=(.050, .075, .016), segments=40, ring_count=22)
    DR = K.prim("uv_sphere", "dr", K.pbr("drp", (1, .42, .05), .01, coat=1., alpha=.70, emit=(1, .36, .03), es=.35), SN, loc=(0, -.002, .030), scale=(.040, .045, .034), segments=50, ring_count=30)
    M.key(1., (0, 1.3, wl + 1.2))

    def anim(t, lt, u):
        vn.tick(t, 4)
        zi(T, t, z, (.16, -.52, 1.42, -1.6, .2), None, 1., brows=.8, yaw=.05, pitch=.05, tilt=.05, blink=lt - 2.3)
        p = z.matrix_world @ Vector((.05, -1.02, 1.42))
        w = 1 + .10 * math.sin(lt * 11) * math.exp(-((lt * 1.1) % 1) * 3)
        SN.location, SN.rotation_euler = p, (.03 * math.sin(lt * 2), 0, .12)
        DR.scale = (.040 * w, .045 * w, .034 / w)
        k = ease(seg(u, .5, .8))
        bu(T, t, lt, b, lerp(1.6, .72, k), .9, -.65, z=wl - .15, look=(-.6, .1), wide=.8, brow=-.3, tilt=-.10 * k, arms=(1.2, 1.2), blink=lt - 2.9)
        cam((p.x + lerp(-.45, .15, ease(u)), p.y - lerp(.75, 1.25, ease(u)), p.z + lerp(.02, .22, u)), (p.x + .10, 1.2, p.z + lerp(.03, .02, u)), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_salty(S, T):
    """Salty! Very salty! Like the tears of a whale! A round whale in a bow tie sits in an armchair of water and weeps two fountains into a tea cup; Burghi, in front, has licked the cup: his eyes spin, his ears whistle."""
    K.world((.022, .042, .030), 1)
    H_.gradient((0, 11, -3), (40, 18), [(0, (.015, .06, .05)), (.45, (.04, .26, .19)), (.7, (.30, .36, .14)), (1, (.05, .16, .10))], .9)
    K.terrain("fl", R.mat("rug", (.36, .075, .015), .95, bump=.6, bscale=26, col2=(.28, .055, .012), cscale=6), (14, 12), 30, lambda x, y: 0, None)
    WH = K.empty("wl", (.75, 2.2, 0))
    sk = R.mat("wsk", (.035, .19, .20), .22, bump=.10, bscale=7, coat=.8, sss=.1)
    bl = R.mat("wbl", (.62, .60, .38), .4, bump=.10, bscale=9, sss=.15)
    K.prim("uv_sphere", "wl", sk, WH, loc=(0, 0, 1.25), scale=(1.15, 1.0, 1.15), segments=70, ring_count=40)
    K.prim("uv_sphere", "wl", bl, WH, loc=(0, -.13, .98), scale=(1.0, .93, .92), segments=70, ring_count=40)
    for s in (-1, 1):
        K.prim("uv_sphere", "wl", sk, WH, loc=(s * 1.18, -.35, .85), rot=(.4, s * .7, 0), scale=(.16, .34, .55), segments=40, ring_count=24)
        K.tube("wl", [(0, .9, .5), (.05, 1.5, .9), (s * .55, 1.7, 1.55)], .16, sk, WH, [1.3, 1, .6])
    EY = []
    for s in (-1, 1):
        K.prim("uv_sphere", "wl", M.CREAM(), WH, loc=(s * .42, -.84, 1.62), scale=(.16, .10, .17), segments=36, ring_count=22)
        EY.append(K.prim("uv_sphere", "wl", M.BLACK(), WH, loc=(s * .40, -.935, 1.58), scale=(.075, .03, .085), segments=26, ring_count=16))
        K.tube("wl", [(s * .24, -.90, 1.90), (s * .42, -.88, 1.87), (s * .62, -.76, 1.74)], .035, sk, WH)
        K.mesh("wl", [(0, -1.07, .70), (s * .28, -1.10, .83), (s * .28, -1.10, .57)], [(0, 1, 2)], M.REDB(), WH, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .07
    K.tube("wl", [(-.30, -1.00, 1.05), (0, -1.03, 1.16), (.30, -1.00, 1.05)], .025, M.BLACK(), WH)
    TB = K.empty("tb", (.35, .62, 0))
    V.lathe("tb", [(0, 0), (.22, 0), (.05, .05), (.04, .50), (.34, .53), (.34, .56), (0, .56)], M.WOOD(), TB, n=50)
    V.lathe("cp", [(0, .57), (.07, .57), (.14, .66), (.17, .78), (.16, .78), (.13, .66), (0, .60)], M.CREAM(), TB, n=50)
    K.prim("cylinder", "cp", K.pbr("ter", (.62, 1, .82), .02, coat=1., alpha=.8), TB, loc=(0, 0, .75), radius=.152, depth=.008, vertices=50)
    n = 260
    TR = W.Dots(n, (.60, 1, .84), .15, "tr")
    A = np.random.default_rng(3).random((n, 4))
    b = M.burghi()
    HD = bpy.data.objects["b_head"]
    ST = W.Dots(80, (.80, .84, .66), .2, "st")
    M.key(1.2, (0, 1.3, 1.1))

    def anim(t, lt, u):
        s = math.sin(lt * 4)
        WH.scale = (1 + .02 * s, 1, 1 - .025 * s)
        WH.rotation_euler = (0, .04 * math.sin(lt * 2), -.18)
        bpy.context.view_layer.update()
        a = [WH.matrix_world @ Vector((sd * .42, -.95, 1.60)) for sd in (-1, 1)]
        c = Vector((.35, .62, .76))
        f = (lt * .95 + A[:, 0]) % 1
        i = (A[:, 1] > .5).astype(int)
        P0 = np.array([a[j] for j in i])
        P = P0 + (np.array(c) - P0) * f[:, None]
        P[:, 2] += 1.5 * f * (1 - f)
        P[:, 0] += (i * 2 - 1) * .9 * f * (1 - f)
        P += .035 * (A[:, 1:4] - .5)
        TR.set(P, .014 + .020 * A[:, 3])
        j = math.sin(lt * 26)
        bu(T, t, lt, b, -.85, .75, .35, look=(.85 * math.cos(lt * 11), .85 * math.sin(lt * 11)), wide=1.3, brow=-1., tilt=.05 * j, arms=(2.0 + .15 * j, 2.0 - .15 * j), shake=.7, blink=9)
        bpy.context.view_layer.update()
        H = HD.matrix_world.translation
        q = (lt * 1.8 + A[:80, 0]) % 1
        sd = np.sign(A[:80, 1] - .5)
        ST.set(np.column_stack([H.x + sd * (.36 + .65 * q), H.y + .2 * (A[:80, 2] - .5) * q, H.z + .02 + .30 * q * q + .2 * (A[:80, 3] - .5) * q]), .05 * q ** .6 * (1 - q) + 1e-4)
        cam((lerp(.6, -.7, ease(u)), lerp(-3.4, -2.8, u), lerp(1.0, 1.5, u)), (.05, 1.2, 1.12), 26, roll=lerp(.08, -.07, u))
        return {}
    return anim


def s_salt(S, T):
    """Its salt is twice the salt of the sea or more. And salt delays freezing. Small green water balls want to take hands in rows of six; orange salt balls roll in between like a bad neighbour and push the rows apart; on the left, without salt, a perfect lattice stands still."""
    K.world((.035, .040, .022), 1)
    H_.gradient((0, 9, -5), (34, 15), [(0, (.02, .07, .05)), (.4, (.05, .26, .16)), (.7, (.36, .30, .10)), (1, (.08, .14, .07))], .9)
    K.terrain("fl", R.mat("tbl", (.045, .15, .095), .12, coat=1., bump=.1, bscale=3), (16, 12), 40, lambda x, y: 0, None)
    K.light("AREA", (-3, -4, 5), 560, (1, .80, .48), 2, (0, .5, .3)).visible_glossy = False
    K.light("AREA", (4, -2, 3), 240, (.45, 1, .66), 2, (0, .5, .3)).visible_glossy = False
    wm, sm = R.mat("h2o", (.10, .52, .34), .12, coat=1., sss=.15), R.mat("nac", (.80, .30, .02), .25, coat=.8)
    BL = []
    q = random.Random(3)
    hexs = [(x * .40 + (.20 if y % 2 else 0), y * .345) for y in range(8) for x in range(5)]
    hexs = [(a, b_) for a, b_ in hexs if (round(a / .20) + (0 if True else 0)) >= 0]
    for side in (0, 1):
        for i, (hx, hy) in enumerate(hexs):
            E = K.empty("w", (0, 0, 0))
            K.prim("uv_sphere", "w", wm, E, loc=(0, 0, .13), radius=.13, segments=30, ring_count=18)
            for s in (-1, 1):
                K.prim("uv_sphere", "w", M.CREAM(), E, loc=(s * .095, -.045, .20), radius=.058, segments=20, ring_count=12)
                K.prim("uv_sphere", "w", M.BLACK(), E, loc=(s * .040, -.115, .165), radius=.016, segments=14, ring_count=10)
            BL.append((E, side, hx, hy - .3, q.uniform(0, 6), q.uniform(-1, 1), q.uniform(-1, 1)))
    SA = []
    for i in range(14):
        E = K.empty("na", (0, 0, 0))
        K.prim("uv_sphere", "na", sm, E, loc=(0, 0, .19), radius=.19, segments=40, ring_count=24)
        for s in (-1, 1):
            K.prim("uv_sphere", "na", M.CREAM(), E, loc=(s * .062, -.155, .24), radius=.050, segments=20, ring_count=12)
            K.prim("uv_sphere", "na", M.BLACK(), E, loc=(s * .055, -.200, .24), radius=.022, segments=16, ring_count=10)
            K.tube("na", [(s * .02, -.195, .315), (s * .10, -.17, .335)], .012, M.BLACK(), E)
        SA.append((E, i, q.uniform(0, 6)))
    wa = K.prim("cube", "wa", K.pbr("gwl", (.80, 1, .84), .02, coat=1., alpha=.25), None, loc=(0, .8, .35), scale=(.02, 1.7, .35), size=2, bevel=.01)

    def salt(i, ph, lt, u):
        k = ease(seg(u, .12 + .02 * i, .34 + .02 * i))
        hx, hy = hexs[(i * 11 + 3) % len(hexs)]
        x = lerp(3.6, .32 + hx + .22 * math.sin(lt * 1.3 + ph), k)
        return x, hy - .3 + .20 * math.cos(lt * 1.1 + ph), k

    def anim(t, lt, u):
        SP = [salt(i, ph, lt, u) for E, i, ph in SA]
        for (E, i, ph), (x, y, k) in zip(SA, SP):
            E.location, E.rotation_euler = (x, y, .02 * abs(math.sin(lt * 6 + ph))), (0, .12 * math.sin(lt * 5 + ph), .3 * math.sin(lt + ph))
        for E, side, hx, hy, ph, a, c in BL:
            if side == 0:
                g = ease(seg(u, .0, .22))
                x, y = -2.05 + hx + (1 - g) * .22 * a, hy + (1 - g) * .22 * c
                E.location, E.rotation_euler = (x, y, .003 * math.sin(lt * 20 + ph)), (0, 0, (1 - g) * a * 2)
            else:
                x, y = .22 + hx, hy
                for sx, sy, k in SP:
                    dx, dy = x - sx, y - sy
                    d = math.hypot(dx, dy) + 1e-3
                    if d < .36:
                        x, y = x + dx / d * (.36 - d), y + dy / d * (.36 - d)
                m_ = seg(u, .14, .4)
                E.location = (max(.16, x + .05 * m_ * math.sin(lt * 5 + ph)), y + .05 * m_ * math.cos(lt * 4.3 + ph), .05 * m_ * abs(math.sin(lt * 7 + ph)))
                E.rotation_euler = (0, .15 * m_ * math.sin(lt * 6 + ph), m_ * 1.2 * math.sin(lt * 1.5 + ph))
        k = ease(u)
        cam((lerp(-1.9, 1.3, k), lerp(-2.4, -2.7, u), lerp(1.7, 2.6, k)), (lerp(-1.0, .45, k), .75, .12), 25, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_two(S, T):
    """And the second? Burghi holds up two claws, then sees on the mirror of his cap that ice flowers are growing there; behind him the wall shines."""
    dark()
    vn = Vein(1.7, -4, 34, .6)
    b = M.burghi()
    M.key(1., (0, 1.4, .9))
    im = K.pbr("icl", (.70, 1, .80), .04, coat=1., alpha=.85)
    FL = []
    for i in range(3):
        E = K.empty("fw", (0, 0, 0))
        for j in range(6):
            a = j * PI / 3
            K.tube("fw", [(0, 0, 0), (.24 * math.cos(a), 0, .24 * math.sin(a))], .012, im, E, [1, .4])
            for q in (.10, .16):
                for s in (-1, 1):
                    K.tube("fw", [(q * math.cos(a), 0, q * math.sin(a)), (q * math.cos(a) + .07 * math.cos(a + s), 0, q * math.sin(a) + .07 * math.sin(a + s))], .008, im, E, [1, .4])
        FL.append((E, i))

    def anim(t, lt, u):
        vn.tick(t, 5)
        wl = vn.level(1.4)
        s = math.sin(lt * 3)
        bu(T, t, lt, b, .05, 1.4, .05, z=wl - .20, look=(.1, lerp(.1, .9, ease(seg(u, .6, .8)))), wide=.6, brow=-.2, tilt=.10 * s, arms=(2.3 + .1 * s, 1.0), blink=lt - .8)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        for E, i in FL:
            k = ease(seg(u, .10 + .18 * i, .55 + .18 * i))
            E.location = H @ Vector(((-.30, .30, .02)[i], (-.24, -.24, -.20)[i], (.30, .36, .55)[i]))
            E.rotation_euler, E.scale = (0, .4 * lt + i, .2 * (i - 1)), (k * (1.1, .85, 1.25)[i] + 1e-3,) * 3
        cam((lerp(-.7, .45, ease(u)), lerp(-.75, -.35, u), wl + lerp(1.0, 1.4, u)), (.05, 1.4, wl + .95), 26, roll=lerp(-.08, .08, u))
        return {}
    return anim


def s_flower(S, T):
    """When a part of the water freezes, it gives off heat! From near: over the dark amber water a star of ice grows, arm by arm like a fern; its growing tips glow like embers, sparks of warmth fly up from them."""
    dark()
    K.prim("cube", "wt", BRINE(), None, loc=(0, 2, -.1), scale=(8, 8, .1), size=2)
    H_.gradient((0, 12, -4), (40, 18), [(0, (.02, .06, .04)), (.5, (.05, .24, .15)), (.75, (.30, .22, .06)), (1, (.05, .12, .07))], .9)
    im = K.pbr("frn", (.50, .95, .68), .05, coat=1., alpha=.92, sss=.3)
    TB = []

    def arm(p, a, ln, w, t0, dt, d):
        q = Vector((math.cos(a), math.sin(a), 0))
        c = K.tube("fr", [p, p + q * ln * .5, p + q * ln], w, im, None, [1, .8, .35])
        c.data.bevel_factor_mapping_end = "SPLINE"
        TB.append((c, t0, dt, p, q, ln, d))
        if d < 2:
            m = 9 if d == 0 else 4
            for i in range(1, m):
                f = i / m
                for s in (-1, 1):
                    arm(p + q * ln * f, a + s * PI / 3, ln * (.42 if d == 0 else .34) * (1 - .55 * f), w * .62, t0 + dt * f, dt * .30, d + 1)
    for i in range(6):
        arm(Vector((0, .9, .02)), i * PI / 3 + .2, 1.75, .040, .04, .72, 0)
    TP = W.Dots(len(TB), (1, .22, .01), 1.8, "tp")
    SP = W.Dots(420, (1, .32, .02), 1.6, "sp")
    A = np.random.default_rng(3).random((420, 4))
    main = [x for x in TB if x[6] == 0] + [x for x in TB if x[6] == 1]
    L_ = K.light("POINT", (0, .9, .5), 30, (1, .42, .08), .6)
    K.light("AREA", (-3, -2, 4), 330, (.48, 1, .66), 2, (0, .9, 0)).visible_glossy = False
    K.light("AREA", (3, 4, 3), 380, (1, .74, .40), 1.5, (0, .9, 0)).visible_glossy = False

    def anim(t, lt, u):
        P = np.zeros((len(TB), 3))
        r = np.zeros(len(TB))
        for i, (c, t0, dt, p, q, ln, d) in enumerate(TB):
            g = seg(u, t0, t0 + dt)
            c.data.bevel_factor_end = max(.001, g)
            c.hide_render = g <= 0
            P[i] = p + q * ln * g + Vector((0, 0, .02))
            r[i] = (.040, .026, .015)[d] * (0 < g < 1)
        TP.set(P, r)
        L_.data.energy = 30 + 50 * math.sin(PI * min(1, u * 1.2))
        f = (lt * .7 + A[:, 0]) % 1
        k = (A[:, 1] * len(main)).astype(int)
        S_ = np.zeros((420, 3))
        ok = np.zeros(420)
        for i in range(420):
            c, t0, dt, p, q, ln, d = main[k[i]]
            g = seg(u - .10 * f[i], t0, t0 + dt)
            S_[i] = p + q * ln * g
            ok[i] = 0 < g < 1
        S_[:, 2] += .05 + .9 * f
        S_[:, 0] += .10 * np.sin(f * 7 + A[:, 2] * 9)
        SP.set(S_, .009 * (1 - f) * ok)
        cam((lerp(-1.3, .9, ease(u)), lerp(-1.3, -1.6, u), lerp(.8, 2.2, ease(u))), (0, .95, lerp(.10, .05, u)), 26, roll=lerp(-.14, .10, u))
        return {}
    return anim


def s_warm(S, T):
    """Wait: freezing... warms?! Burghi holds his claws over a bunch of ice flowers as over a camp fire; warm light on his face; the icicles on his cap drip; he looks at us."""
    dark()
    vn = Vein(1.7, -4, 34, .6)
    b = M.burghi()
    wl = vn.level(1.2)
    im = K.pbr("icf", (.55, .98, .70), .04, coat=1., alpha=.85, emit=(1, .36, .04), es=.25)
    FI = K.empty("fi", (0, .72, wl + .10))
    for i in range(16):
        q = random.Random(i)
        a, r = q.uniform(0, 6.3), q.uniform(0, .20)
        h = q.uniform(.20, .52) * (1.2 - r * 2)
        K.prim("cone", "ci", im, FI, loc=(r * math.cos(a), r * math.sin(a), h / 2), rot=(q.uniform(-.35, .35), q.uniform(-.35, .35), a), radius1=.06, radius2=.004, depth=h, vertices=6)
    M.chunk(FI, .34, 4, M.ICE(), .35).location = (0, 0, -.06)
    l = K.light("POINT", (0, .72, wl + .42), 26, (1, .46, .12), .16)
    SP = W.Dots(120, (1, .32, .02), 1.6, "sp")
    A = np.random.default_rng(3).random((120, 4))
    M.key(.45, (0, 1.4, .9))

    def anim(t, lt, u):
        vn.tick(t, 5)
        k = ease(seg(u, .45, .6))
        l.data.energy = 26 + 7 * math.sin(lt * 9) + 4 * math.sin(lt * 23)
        bu(T, t, lt, b, .03, 1.42, lerp(.15, .0, k), z=wl - .20, look=(0, lerp(-.8, .05, k)), wide=.4 + .8 * k, brow=lerp(.2, -.9, k), nod=.16 * (1 - k), tilt=.16 * k, arms=(1.55 + .08 * math.sin(lt * 5), 1.55 - .08 * math.sin(lt * 5)), blink=lt - (.63 * lt / max(.01, u)))
        for s in (-1, 1):
            bpy.data.objects["b_arm.%d" % s].rotation_euler.y = -s * .30
        f = (lt * .55 + A[:, 0]) % 1
        SP.set(np.column_stack([.20 * (A[:, 1] - .5) * (1 + f) + .06 * np.sin(f * 8 + A[:, 3] * 9), .72 + .2 * (A[:, 2] - .5), wl + .25 + 1.0 * f]), .010 * (1 - f))
        cam((lerp(.75, -.35, ease(u)), lerp(-1.0, -.7, u), wl + lerp(.45, .85, u)), (.02, 1.1, wl + .72), 26, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_iris(S, T):
    """Yes! It warms the ice around it, so the way stays open. The passage cut across: ice needles close in from the edge like the iris of an eye; their tips glow; the ice behind them turns gold and soft and draws back; the amber water runs on; again and again, a breathing ring."""
    dark()
    H_.gradient((0, 14, -4), (44, 20), [(0, (.02, .06, .04)), (.5, (.03, .16, .10)), (1, (.02, .08, .05))], .9)
    n, m = 200, 26
    at = bpy.data.materials.new("isl")
    at.use_nodes = True
    N, L_ = at.node_tree.nodes, at.node_tree.links.new
    bs = N["Principled BSDF"]
    a_, cr, em = N.new("ShaderNodeAttribute"), N.new("ShaderNodeValToRGB"), N.new("ShaderNodeMath")
    a_.attribute_name = "q"
    e = cr.color_ramp.elements
    e[0].color, e[1].color = (.05, .36, .23, 1), (1, .34, .03, 1)
    x = e.new(.35)
    x.color = (.35, .55, .16, 1)
    L_(a_.outputs["Fac"], cr.inputs[0])
    L_(cr.outputs[0], bs.inputs["Base Color"])
    L_(cr.outputs[0], bs.inputs["Emission Color"])
    em.operation = "MULTIPLY"
    em.inputs[1].default_value = .7
    L_(a_.outputs["Fac"], em.inputs[0])
    L_(em.outputs[0], bs.inputs["Emission Strength"])
    bs.inputs["Roughness"].default_value = .08
    bs.inputs["Coat Weight"].default_value = 1.
    f_ = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)]
    IC = K.mesh("isl", [(0, 0, 0)] * (n * m), f_, at, None)
    Q_ = IC.data.attributes.new("q", "FLOAT", "POINT")
    nt = np.array([[K.fbm(math.cos(2 * PI * i / n) * 2, math.sin(2 * PI * i / n) * 2, j * .12, 4) for i in range(n)] for j in range(m)])
    nd = np.abs(np.sin(np.arange(n) * 2 * PI / n * 17)) ** 3
    WT = K.mesh("wt", [(0, 0, 0)] * (60 * 40), [(j * 60 + i, j * 60 + i + 1, (j + 1) * 60 + i + 1, (j + 1) * 60 + i) for j in range(39) for i in range(59)], BRINE(), None)
    BB = W.Dots(260, (1, .40, .04), .4, "bb")
    A = np.random.default_rng(3).random((260, 4))
    K.light("AREA", (-3, -4, 4), 420, (.50, 1, .68), 2, (0, 0, 1)).visible_glossy = False
    K.light("AREA", (3, -4, 2), 330, (1, .72, .36), 1.6, (0, 0, 1)).visible_glossy = False
    K.light("POINT", (0, 5, 1), 160, (1, .50, .12), .8)

    def anim(t, lt, u):
        ph = lt * 1.25
        cl = .5 - .5 * math.cos(ph * 2)                                      # 0 open, 1 closing
        ho = max(0, math.sin(ph * 2 - .9))
        a = 2 * PI * np.arange(n) / n
        V_, H = [], []
        for j in range(m):
            q = j / (m - 1)
            r_in = 1.18 - (.10 + .52 * cl) * (.35 + .65 * nd) + .10 * nt[0]
            if q < .30:                                                       # the inner wall, going back into the passage
                f = 1 - q / .30
                r, y = r_in * (1 + .25 * f), 4.5 * f
            else:
                f = (q - .30) / .70
                r, y = r_in + (4.6 - r_in) * f, -.10 * np.sin(PI * f) + .22 * nt[j] * f
            V_.append(np.column_stack([r * np.cos(a), y * np.ones(n), 1 + r * np.sin(a)]))
            H.append(np.clip((np.exp(-(np.maximum(0, r - r_in) / (.10 + .55 * ho)) ** 2) * (.25 * cl * nd + .85 * ho)) if q >= .30 else .5 * ho * np.ones(n), 0, 1))
        IC.data.vertices.foreach_set("co", np.stack(V_).astype(np.float32).ravel())
        Q_.data.foreach_set("value", np.stack(H).astype(np.float32).ravel())
        IC.data.update()
        P = []
        for j in range(40):
            yy = -.02 + 6 * j / 39
            x = np.linspace(-1.35, 1.35, 60)
            P.append(np.column_stack([x, np.full(60, yy), .62 + .05 * np.sin(x * 5 + lt * 5 + yy * 2) + .03 * np.sin(x * 11 - lt * 7 + yy * 5)]))
        WT.data.vertices.foreach_set("co", np.stack(P).astype(np.float32).ravel())
        WT.data.update()
        f = (lt * .8 + A[:, 0]) % 1
        an, rr = 2 * PI * A[:, 1], .10 + .5 * np.sqrt(A[:, 2])
        BB.set(np.column_stack([rr * np.cos(an), 5 - 6.5 * f, .95 + rr * np.sin(an) * .6]), .010 + .018 * A[:, 3])
        cam((lerp(-1.4, 1.1, ease(u)), lerp(-4.2, -3.2, u), lerp(1.7, 1.2, u)), (0, .5, 1.), 24, roll=lerp(-.18, .14, u))
        return {}
    return anim


def s_heater(S, T):
    """Snow that works as a heater! I will buy one! Burghi's living room: he lies in an armchair in slippers, his feet towards a heater made of ice ribs with a brass tap, two socks and an egg dry on it, a price ticket hangs from it."""
    K.world((.036, .030, .016), 1)
    K.prim("cube", "wl", R.mat("wp", (.42, .24, .05), .9, bump=.2, bscale=4, col2=(.34, .18, .035), cscale=2.5), None, loc=(0, 2.4, 1.6), scale=(5, .05, 2.2), size=2)
    K.prim("cube", "fl", M.WOOD(), None, loc=(0, 0, -.05), scale=(5, 4, .05), size=2)
    V.lathe("rg", [(0, .012), (1.3, .012), (1.34, 0)], R.mat("rug", (.05, .24, .13), .95, bump=.8, bscale=24), None, n=70).location = (0, .6, 0)
    for i in range(3):
        x = -1.5 + 1.5 * i
        K.prim("cube", "pf", M.BRASS(), None, loc=(x, 2.32, 2.0), scale=(.36, .03, .28), size=2, bevel=.02)
        K.prim("cube", "pf", (M.DEEP(), M.REDB(), M.CREAM())[i], None, loc=(x, 2.29, 2.0), scale=(.31, .02, .23), size=2)
    im = K.pbr("rib", (.46, .92, .64), .04, coat=1., alpha=.92, sss=.3, bump=.2, bscale=5, emit=(1, .32, .03), es=.12)
    HT = K.empty("ht", (.95, 1.35, 0))
    for i in range(7):
        x = -.54 + .18 * i
        K.tube("ht", [(x, 0, .16), (x, 0, .50), (x, 0, .84)], .085, im, HT)
    for zz in (.22, .78):
        K.tube("ht", [(-.60, .02, zz), (.60, .02, zz)], .05, im, HT)
    K.prim("torus", "ht", M.BRASS(), HT, loc=(.74, 0, .24), rot=(0, PI / 2, 0), major_radius=.07, minor_radius=.014, major_segments=36)
    K.tube("ht", [(.58, 0, .24), (.74, 0, .24)], .018, M.BRASS(), HT)
    SK = []
    for x, c in ((-.30, M.REDB()), (.02, M.YEL())):
        e = K.empty("sk", (x, -.08, .92), HT)
        K.tube("sk", [(0, 0, .03), (0, -.03, -.16), (0, -.05, -.27), (0, -.17, -.32)], .055, c, e, [1, 1, 1.05, .8])
        SK.append(e)
    PT = K.empty("pt", (.36, -.10, .70), HT)
    K.prim("cube", "pt", M.CREAM(), PT, loc=(0, 0, -.12), scale=(.09, .006, .06), size=2, bevel=.004)
    K.tube("pt", [(0, 0, .02), (0, 0, -.06)], .004, M.LEATH(), PT)
    l = K.light("AREA", (.95, .95, .55), 55, (1, .45, .12), .8, (-.4, .4, .5))
    l.visible_glossy = False
    AR = K.empty("ar", (-.65, 1.0, 0))
    AR.rotation_euler.z = .75
    gm = R.mat("arm", (.40, .055, .012), .9, bump=.4, bscale=20)
    K.prim("cube", "ar", gm, AR, loc=(0, 0, .32), scale=(.44, .42, .15), size=2, bevel=.10)
    K.prim("cube", "ar", gm, AR, loc=(0, .42, .72), rot=(-.18, 0, 0), scale=(.46, .13, .52), size=2, bevel=.10)
    for s in (-1, 1):
        K.prim("cube", "ar", gm, AR, loc=(s * .50, 0, .46), scale=(.11, .42, .30), size=2, bevel=.09)
    b = M.burghi(steth=False)
    HZ = W.Dots(90, (1, .62, .22), 1.2, "hz")
    A = np.random.default_rng(3).random((90, 4))
    M.key(1., (0, .8, .9))

    def anim(t, lt, u):
        s = math.sin(lt * 2.2)
        bu(T, t, lt, b, -.65, .98, .70, z=.18, look=(.3, .1), wide=.3, brow=.9, tilt=.07 * s, arms=(1.2 + .25 * s, 1.2 - .25 * s), blink=lt - 1.1)
        b.rotation_euler.x = -.26
        for i, e in enumerate(SK):
            e.rotation_euler = (.06 * math.sin(lt * 2 + i), .08 * math.sin(lt * 2.6 + i * 2), 0)
        PT.rotation_euler.y = .3 * math.sin(lt * 3)
        l.data.energy = 55 + 8 * math.sin(lt * 5)
        f = (lt * .4 + A[:, 0]) % 1
        HZ.set(np.column_stack([.4 + 1.1 * A[:, 1] + .06 * np.sin(f * 9 + A[:, 3] * 7), 1.2 + .2 * A[:, 2], .9 + 1.2 * f]), .008 * np.sin(PI * f))
        cam((lerp(-1.3, .6, ease(u)), lerp(-2.6, -2.1, u), lerp(1.7, 1.25, u)), (.15, 1.1, .82), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_mountain(S, T):
    """And this is the coldest glacier we know in which water always runs. We fly up and out through the ice: the white mountain in the evening light, in its heart, seen through the green glass, the amber run with its bends; a frosted thermometer as tall as a tower leans on it."""
    M.air("eve", 1.1)
    M.key(1., (0, 4, 2))
    K.terrain("lk", M.SNOW(), (70, 46), 130, lambda a, b: .10 * K.fbm(a * .3, b * .3, 4, 4), None).location = (0, -2, -.1)
    G = M.Glacier(lake=False)
    vm = K.pbr("vn", (.5, .10, .005), .3, emit=(1, .22, .005), es=1.1)

    def on(x, z, d=.02):
        return Vector((x, G.wall(x, z) - d, z))
    pts = [on(-7.5 + 7.4 * q, 1.2 + 3.7 * q ** 1.4 + .55 * math.sin(q * 15) * (1 - q)) for q in np.linspace(0, 1, 60)]
    K.tube("vn", pts, .10, vm)
    for q, d, n in ((.18, 1, 9), (.36, -1, 8), (.52, 1, 9), (.70, 1, 7)):
        p = pts[int(q * 59)]
        K.tube("vn", [on(p.x + d * .10 * i + .18 * math.sin(i), p.z + .20 * i * (1 if d > 0 else -.55)) for i in range(n)], .05, vm, None, [1, .8, .5, .2])
    GO = W.Dots(60, (1, .50, .05), 2.2, "go")
    TM = K.empty("tm", (2.9, 8.2, 0))
    TM.rotation_euler = (0, .16, -.1)
    K.tube("tm", [(0, 0, .2), (0, 0, 3.9)], .19, K.pbr("tgl", (.90, 1, .88), .03, coat=1., alpha=.22), TM)
    K.prim("uv_sphere", "tm", M.REDB(), TM, loc=(0, 0, .25), radius=.30, segments=40, ring_count=24)
    CO = K.prim("cylinder", "tm", M.REDB(), TM, loc=(0, 0, .5), radius=.075, depth=1., vertices=30)
    for i in range(15):
        K.prim("cube", "tm", M.BLACK(), TM, loc=(.12, -.17, .7 + .2 * i), scale=(.05 if i % 5 else .09, .008, .009), size=2)
    for i in range(12):
        q = random.Random(i)
        a = q.uniform(PI, 2 * PI)
        L_ = q.uniform(.15, .5)
        V.lathe("ti", [(0, -L_), (.01, -L_ + .03), (.05, -.05), (0, .05)], M.DEEP(), TM, n=14).location = (.19 * math.cos(a), .19 * math.sin(a), q.uniform(1.6, 3.9))

    def anim(t, lt, u):
        q = (lt * .10 + np.arange(60) / 60) % 1
        P = np.array([pts[min(58, int(x * 59))].lerp(pts[min(59, int(x * 59) + 1)], x * 59 % 1) for x in q])
        G.flow(t)
        GO.set(P + np.array([0, -.10, 0]), .045)
        k = 1 - ease(seg(u, .2, .8))
        CO.scale.z = .35 + 1.9 * k
        CO.location.z = .25 + .5 * CO.scale.z
        g = ease(u)
        cam((lerp(-5.6, -.6, g), lerp(7.2, -1.6, g), lerp(2.2, 2.4, g)), (lerp(-4.6, -1.0, g), 11, lerp(2.0, 2.75, g)), 23, roll=lerp(-.16, .05, u))
        return {}
    return anim
