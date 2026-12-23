"""FILM 17, scene 3: the first doctor.

Lines: 0 Z in the year 1911 a man called Griffith Taylor came here | 1 B and what did he do in this cold? | 2 Z he drew maps of a land nobody had seen before them | 3 B and suddenly... he saw the blood! | 4 Z imagine the scene: ice everywhere, and in the middle of it a red tongue! |
5 B if I had been in his place... I would have run away! | 6 Z they thought and said: these are red algae | 7 B algae? like those in the fish tank? | 8 Z yes; and this answer stayed in the file for long years | 9 B then bring me the algae! I want to ask them!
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
SOURCES = [(0, 0, "UAF 2017"), (6, 6, "Harvard 2009")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_hut)), dict(t0=w(0) + 2.4, f=live(s_desk)), dict(t0=w(1) - .3, f=live(s_ink)), dict(t0=w(2) - .3, f=live(s_map)), dict(t0=w(3) - .3, f=live(s_seen)), dict(t0=w(4) - .3, f=live(s_tongue)), dict(t0=w(5) - .3, f=live(s_run)), dict(t0=w(6) - .3, f=live(s_council)),
            dict(t0=w(7) - .3, f=live(s_tank)), dict(t0=w(8) - .3, f=live(s_stamp)), dict(t0=w(9) - .3, f=live(s_order))]


SEP = lambda: R.mat("sep", (.40, .25, .10), .9, bump=.3, bscale=14, col2=(.30, .17, .06), cscale=2)


class Explorer:
    """The explorer of 1911: a thick brown jumper, a balaclava, a beard full of ice, a pipe that has gone out. Origin at the floor, 1.75 tall; seated() is the same without legs. look(x, z), arm(side, target)."""

    def __init__(self, loc=(0, 0, 0), rot=0., legs=True, col=(.21, .10, .035)):
        E = self.E = K.empty("exp", loc)
        E.rotation_euler.z = rot
        wl = R.mat("exw%.2f" % col[1], col, .95, bump=1., bscale=34, col2=tuple(.7 * c for c in col), cscale=9)
        sk = R.mat("exs", (.46, .21, .10), .55, bump=.1, bscale=20, sss=.12)
        V.lathe("ex", [(0, .80), (.23, .80), (.27, .92), (.26, 1.15), (.21, 1.33), (.11, 1.42), (0, 1.43)], wl, E, n=60, sy=.78)
        if legs:
            for s in (-1, 1):
                K.tube("ex", [(s * .11, 0, .86), (s * .12, -.01, .48), (s * .12, 0, .10)], .085, R.mat("ext", (.055, .050, .030), .9, bump=.4, bscale=40), E)
                K.prim("uv_sphere", "ex", M.LEATH(), E, loc=(s * .12, -.06, .07), scale=(.09, .17, .08), segments=30, ring_count=18)
        H = self.H = K.empty("exh", (0, -.01, 1.42), E)
        K.prim("uv_sphere", "ex", wl, H, loc=(0, .01, .16), scale=(.165, .165, .20), segments=50, ring_count=30)
        K.prim("uv_sphere", "ex", sk, H, loc=(0, -.055, .165), scale=(.115, .115, .125), segments=50, ring_count=30)
        K.prim("uv_sphere", "ex", sk, H, loc=(0, -.185, .15), scale=(.026, .036, .030), segments=24, ring_count=14)
        bd = R.mat("exb", (.13, .055, .018), .95, bump=1., bscale=50)
        o = K.prim("ico_sphere", "ex", bd, H, loc=(0, -.10, .045), subdivisions=5, radius=.115)
        for v in o.data.vertices:
            c = v.co
            v.co = Vector((c.x * 1.02, c.y * .72, c.z * (1.0 if c.z > 0 else 1.25))) * (1 + .22 * K.fbm(c.x * 30, c.y * 30, c.z * 14, 3))
            if v.co.z > .05:
                v.co.z = .05 + (v.co.z - .05) * .25
        for i in range(9):
            V.lathe("ei", [(0, -.075 - .02 * (i % 3)), (.004, -.06), (.011, -.005), (.012, .01)], K.pbr("exi", (.62, .82, .62), .05, coat=1.), H, n=14).location = (-.08 + .02 * i, -.165 + .012 * abs(i - 4), -.02 + .008 * abs(i - 4))
        self.EY = []
        for s in (-1, 1):
            e = K.empty("exe", (s * .046, -.152, .195), H)
            K.prim("uv_sphere", "ex", M.CREAM(), e, scale=(.027, .018, .024), segments=24, ring_count=16)
            p = K.prim("uv_sphere", "ex", M.BLACK(), e, loc=(0, -.014, 0), scale=(.012, .008, .013), segments=18, ring_count=12)
            self.EY.append((e, p))
            K.tube("ex", [(s * .018, -.168, .238), (s * .048, -.172, .250), (s * .080, -.150, .238)], .011, bd, H)
        self.AR = []
        for s in (-1, 1):
            c = K.tube("ea", [(0, 0, 0)] * 4, .062, wl, E, [1.15, 1.05, .95, .85])
            h = K.prim("uv_sphere", "eh", R.mat("exg", (.36, .20, .07), .95, bump=.8, bscale=40), E, scale=(.062, .072, .055), segments=30, ring_count=18)
            self.AR.append((c, h, s))
            self.arm(s, (s * .30, -.10, .84))

    def arm(self, s, p):
        c, h, _ = self.AR[0 if s < 0 else 1]
        a, b = Vector((s * .20, 0, 1.28)), Vector(p)
        el = (a + b) / 2 + Vector((s * .10, .06, -.10))
        for q, v in zip(c.data.splines[0].bezier_points, (a, a.lerp(el, .7), el.lerp(b, .45), b)):
            q.co = v
        h.location = b

    def look(self, x=0., z=0., blink=1.):
        for e, p in self.EY:
            e.scale.z = blink
            p.location = (x * .012, -.014, z * .010)


def cabin():
    """Inside the hut of 1911: planks, a stove, a paraffin lamp, a window with a storm, maps, socks on a line. Returns tick(t)."""
    K.world((.030, .020, .010), 1)
    wd = M.WOOD()
    K.prim("cube", "cb", wd, None, loc=(0, .5, -.05), scale=(3.2, 3.2, .05), size=2)
    for i in range(12):
        K.prim("cube", "cb", wd, None, loc=(0, 2.4, .13 + .25 * i), scale=(3.2, .06, .120), size=2, bevel=.02)
        for x in (-2.9, 2.9):
            K.prim("cube", "cb", wd, None, loc=(x, .4, .13 + .25 * i), scale=(.06, 2.2, .120), size=2, bevel=.02)
    K.prim("cube", "wn", K.pbr("wnp", (.10, .30, .22), .1, emit=(.10, .34, .22), es=.55), None, loc=(1.35, 2.33, 1.65), scale=(.48, .02, .42), size=2)
    for a in ((0, .44), (0, -.44)):
        K.prim("cube", "wn", M.LEATH(), None, loc=(1.35, 2.30, 1.65 + a[1]), scale=(.55, .05, .045), size=2, bevel=.01)
    for x in (-.50, 0, .50):
        K.prim("cube", "wn", M.LEATH(), None, loc=(1.35 + x, 2.30, 1.65), scale=(.035, .045, .44), size=2, bevel=.01)
    ST = K.empty("sto", (-1.9, 1.7, 0))
    V.lathe("st", [(.30, .14), (.36, .20), (.34, .85), (.38, .90), (0, .92)], M.BLACK(), ST, n=50)
    K.tube("st", [(0, .1, .9), (0, .1, 2.2), (0, .3, 3.0)], .075, M.BLACK(), ST)
    fr = K.pbr("fir", (1, .35, .03), .5, emit=(1, .24, .02), es=3.)
    K.prim("cube", "st", fr, ST, loc=(.05, -.345, .42), scale=(.13, .02, .12), size=2, bevel=.02)
    for i in range(4):
        K.prim("cube", "st", M.BLACK(), ST, loc=(-.05 + .066 * i, -.37, .42), scale=(.010, .010, .13), size=2)
    K.tube("ln", [(-2.8, 1.5, 2.30), (-1.0, 1.4, 2.12), (.6, 1.5, 2.25)], .008, M.BLACK())
    for i in range(4):
        m = (M.REDB(), M.YEL(), M.CANV(), M.LINEN())[i]
        K.tube("so", [(-2.2 + .5 * i, 1.44, 2.14), (-2.2 + .5 * i, 1.44, 1.94), (-2.12 + .5 * i, 1.40, 1.86)], .045, m)
    f = K.light("POINT", (-1.8, 1.2, .5), 60, (1, .42, .10), .15)
    K.light("AREA", (-2.0, -2.8, 2.5), 90, (1, .68, .30), 1.4, (0, .5, 1.1)).visible_glossy = False
    K.light("AREA", (2.4, -1.6, 2.2), 40, (.42, 1, .66), 1.2, (0, .5, 1.1)).visible_glossy = False
    SN = W.Dots(160, (.8, 1, .78), 1.2, "sn")
    q = np.random.default_rng(6).random((160, 3))

    def tick(t):
        f.data.energy = 60 * (.8 + .2 * math.sin(t * 11) * math.sin(t * 7.3))
        k = (t * 1.6 + q[:, 0]) % 1
        SN.set(np.column_stack([.87 + .96 * k, np.full(160, 2.30), 1.24 + .82 * ((q[:, 1] + .35 * k) % 1)]), .005 + .008 * q[:, 2])
    return tick


def lamp_(loc, p=30):
    e = K.empty("pl", loc)
    V.lathe("pl", [(0, 0), (.09, 0), (.10, .03), (.045, .07), (.05, .10)], M.BRASS(), e, n=40)
    V.lathe("pl", [(.045, .10), (.068, .16), (.045, .25), (.04, .34)], K.pbr("plg", (1, .80, .45), .03, coat=1., alpha=.25), e, n=40)
    K.prim("uv_sphere", "pl", M.AMBER(8.), e, loc=(0, 0, .16), scale=(.018, .018, .042), segments=18, ring_count=12)
    K.light("POINT", (0, 0, .17), p, (1, .62, .24), .05, None, e)
    return e


def s_hut(S, T):
    """1911. Night and storm; a wooden hut up to its windows in snow under a black wall of ice, one warm window; the camera is thrown about by the wind and comes towards the light."""
    M.air("night")
    G = M.Glacier(red=False)
    wd = M.WOOD()
    E = K.empty("hu", (.6, 6.2, -.25))
    K.prim("cube", "hu", wd, E, loc=(0, 0, .75), scale=(1.5, 1.0, .75), size=2, bevel=.03)
    K.mesh("hu", [(-1.7, -1.2, 1.45), (1.7, -1.2, 1.45), (1.7, 1.2, 1.45), (-1.7, 1.2, 1.45), (-1.7, 0, 2.3), (1.7, 0, 2.3)], [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5)], R.mat("hsn", (.52, .62, .46), .8, bump=.4, bscale=8), E, smooth=False)
    for i in range(6):
        K.prim("cube", "hu", M.LEATH(), E, loc=(0, -1.005, .22 + .25 * i), scale=(1.5, .012, .010), size=2)
    K.prim("cube", "hu", M.AMBER(3.2), E, loc=(-.55, -1.02, .92), scale=(.27, .02, .22), size=2)
    for a, b in ((0, .04), (.0, .0)):
        K.prim("cube", "hu", wd, E, loc=(-.55, -1.05, .92), scale=(.28 if b else .02, .02, .02 if b else .23), size=2)
    K.tube("hu", [(.9, .2, 1.9), (.9, .2, 2.9)], .09, M.BLACK(), E)
    K.light("AREA", (.05, 4.9, .75), 60, (1, .60, .20), .5, (-.3, 0, 0))
    SN = W.Dots(1500, (.86, 1, .80), .7, "sn")
    q = np.random.default_rng(5).random((1500, 4))
    SK = W.Dots(260, (.55, .42, .28), .25, "sk")

    def anim(t, lt, u):
        f = (lt * (1.1 + .5 * q[:, 3]) + q[:, 0]) % 1
        SN.set(np.column_stack([-7 + 14 * f, -3 + 11 * q[:, 1], .1 + 5 * ((q[:, 2] + .12 * np.sin(f * 9 + 6 * q[:, 3])) % 1)]), .008 + .018 * q[:, 3])
        g = (lt * .5 + q[:260, 0]) % 1
        SK.set(np.column_stack([1.5 + 4 * g + .2 * np.sin(g * 9), 6.4 + .3 * q[:260, 1], 2.7 + .8 * g + .3 * q[:260, 2] * g]), .03 + .12 * g * (1 - g))
        s = .10 * math.sin(lt * 7.3) + .07 * math.sin(lt * 11.7)
        cam((lerp(-3.4, -.7, ease(u)) + s, lerp(-3.4, 2.6, ease(u)), lerp(2.5, 1.0, u) + .5 * s), (lerp(.8, .1, u), 6, lerp(1.4, .8, u)), 25, roll=.05 * math.sin(lt * 3.7) + lerp(-.05, .02, u))
        return {}
    return anim


def table(E=None):
    K.prim("cube", "tb", M.WOOD(), None, loc=(0, .10, .78), scale=(1.15, .42, .035), size=2, bevel=.012)
    for x in (-1.0, 1.0):
        for y in (-.22, .42):
            K.tube("tb", [(x, y, .76), (x, y, 0)], .035, M.WOOD())


def s_desk(S, T):
    """A man called Griffith Taylor. Inside: stove, socks on a line, a lamp; an explorer with a beard of ice writes; his breath is a cloud; Ziad's face looks at him out of the paper of the open file, as through a window."""
    tk = cabin()
    X = Explorer((0, .62, 0), 0., False)
    table()
    lamp_((-.62, .10, .815))
    PG = K.prim("cube", "pg", M.LINEN(), None, loc=(.05, -.04, .822), rot=(0, 0, .08), scale=(.24, .17, .005), size=2)
    PN = K.tube("pn", [(0, 0, 0), (.05, .03, .20)], .010, M.BLACK())
    BR = W.Dots(60, (.85, .95, .72), .25, "br")
    q = np.random.default_rng(3).random((60, 4))

    def anim(t, lt, u):
        tk(t)
        s, c = math.sin(lt * 7), math.sin(lt * 1.1)
        p = Vector((.05 + .13 * c + .012 * s, -.05 + .02 * math.cos(lt * 7), .87))
        X.arm(1, (p.x + .03, p.y - .60, .92))
        X.arm(-1, (-.24, -.62, .86))
        PN.location = p + Vector((0, 0, -.03))
        X.H.rotation_euler = (.38 - .30 * ease(seg(u, .6, .75)), .04 * math.sin(lt * 1.3), .10 * c)
        X.look(.4 * c, -.5 * (u < .65), .1 if (lt % 2.3) < .1 else 1)
        f = (lt * .55 + q[:, 0]) % 1
        m = X.H.matrix_world @ Vector((0, -.20, .08))
        BR.set(np.column_stack([m.x + .35 * f * (q[:, 1] - .5) + .06 * f, m.y - .55 * f, m.z + .30 * f * f + .2 * f * (q[:, 2] - .5)]), .003 + .014 * f * (1 - f) * q[:, 3] * 2)
        cam((lerp(1.35, -.35, ease(u)), lerp(-1.9, -1.45, u), lerp(1.65, 1.45, u)), (0, .4, 1.18), 28, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_ink(S, T):
    """And what did he do in this cold? Burghi pops up behind the stove of 1911 with chattering teeth; the explorer dips his pen: the ink well sticks to the pen, frozen; he knocks it on the table like a hammer."""
    tk = cabin()
    X = Explorer((.28, .62, 0), -.12, False)
    table()
    lamp_((.95, .20, .815))
    b = M.burghi()
    IW = K.empty("iw", (0, 0, 0))
    V.lathe("iw", [(0, -.06), (.07, -.06), (.075, .0), (.05, .03), (.03, .035), (.03, .05), (0, .05)], K.pbr("ing", (.02, .10, .06), .05, coat=1.), IW, n=40)
    K.tube("iw", [(0, 0, 0), (.02, .02, .24)], .010, M.BLACK(), IW)
    FL = W.Dots(24, (1, .8, .4), 1., "fl")

    def anim(t, lt, u):
        tk(t)
        h = abs(math.sin(lt * 5.2))
        X.arm(1, (.02, -.60, .98 + .20 * h))
        X.arm(-1, (-.30, -.52, .86))
        IW.location, IW.rotation_euler = X.E.matrix_world @ Vector((.0, -.62, .90 + .20 * h)), (.1, .2, 0)
        X.H.rotation_euler = (.34, 0, .12)
        X.look(-.2, -.6)
        FL.set([(.26 + .3 * math.cos(i * 1.9) * (1 - h), -.02 + .2 * math.sin(i * 2.7) * (1 - h), .83 + .12 * (1 - h) * (i % 3)) for i in range(24)], .005 * (h < .4))
        k = ease(seg(u, .05, .25))
        bu(T, t, lt, b, -.85, .95, .35, z=lerp(-.9, .10, k), look=(.6, -.2), wide=.4, brow=-.3, arms=(1.2, 1.2), shake=2.5, blink=lt - 1.4)
        cam((lerp(-1.2, .5, ease(u)), lerp(-1.9, -1.7, u), lerp(1.3, 1.55, u)), (-.15, .4, 1.14), 27, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_map(S, T):
    """He drew maps of a land nobody had seen before them. On the table a big empty sheet: his pencil draws a line, and behind the pencil the paper rises: mountains of folded paper, a paper glacier, a paper coast."""
    K.world((.030, .020, .010), 1)
    n = 130
    X_, Y_ = np.meshgrid(np.linspace(-2.2, 2.2, n), np.linspace(-1.3, 1.7, n), indexing="ij")
    Z = np.array([[max(0, K.ridge(x * .9 + 2, y * .9, 3, 5) * .62 - .30) * min(1, max(0, (y + .75 + .25 * math.sin(x * 2)) * 1.6)) for y in Y_[0]] for x in X_[:, 0]])
    Z = np.floor(Z * 26) / 26 * .55 + Z * .45
    PP = K.mesh("pp", [(0, 0, 0)] * (n * n), [(i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1)], R.mat("ppm", (.66, .52, .28), .9, bump=.25, bscale=20, col2=(.56, .42, .20), cscale=1.5), None, smooth=False)
    K.prim("cube", "tb", M.WOOD(), None, loc=(0, .2, -.08), scale=(4, 3, .06), size=2)
    e = K.empty("pc", (0, 0, 0))
    K.prim("cylinder", "pc", M.YEL(), e, loc=(0, 0, .62), radius=.055, depth=.95, vertices=6)
    K.prim("cone", "pc", M.WOOD(), e, loc=(0, 0, .09), rot=(PI, 0, 0), radius1=.055, radius2=.012, depth=.16, vertices=24)
    K.prim("cone", "pc", M.BLACK(), e, loc=(0, 0, .02), rot=(PI, 0, 0), radius1=.016, radius2=.001, depth=.05, vertices=16)
    LN = K.mesh("ln", [(0, 0, 0)] * 400, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(199)], M.BLACK(), None)
    lamp_((-1.9, 1.2, .0), 60).scale = (2.4,) * 3
    K.light("AREA", (-2.6, -1.8, 3.0), 150, (1, .70, .34), .9, (0, .2, 0)).visible_glossy = False
    K.light("AREA", (2.8, .6, 1.6), 60, (.42, 1, .64), .9, (0, .2, .2)).visible_glossy = False
    SM = [K.prim("cone", "fl", M.REDB(), None, radius1=.001, radius2=.001, depth=.01)]

    def anim(t, lt, u):
        hd = lerp(-2.0, 1.9, ease(seg(u, .04, .92)))
        k = np.clip((hd - X_) * 1.7, 0, 1)
        k = k * k * (3 - 2 * k)
        z = Z * k * (1 + .10 * np.sin(k * PI * 3) * (1 - k))
        PP.data.vertices.foreach_set("co", np.stack([X_, Y_, z], -1).astype(np.float32).ravel())
        PP.data.update()
        c = lambda x: -.78 - .25 * np.sin(x * 2) + .07 * np.sin(x * 9)
        x = np.linspace(-2.0, hd, 200)
        P = np.empty((400, 3))
        P[0::2] = np.column_stack([x, c(x) - .012, np.full(200, .008)])
        P[1::2] = np.column_stack([x, c(x) + .012, np.full(200, .008)])
        LN.data.vertices.foreach_set("co", P.astype(np.float32).ravel())
        LN.data.update()
        e.location, e.rotation_euler = (hd, float(c(hd)), .01), (.30 + .05 * math.sin(lt * 9), .45, 0)
        cam((lerp(-1.3, .9, ease(u)), lerp(-2.7, -2.3, u), lerp(1.2, 1.7, u)), (lerp(-.7, .4, ease(u)), .1, .16), 27, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_seen(S, T):
    """And suddenly... he saw the blood! The explorer rubs a hole into the frost of the window with his sleeve; his eye becomes huge; red light falls through the hole on his nose; Burghi squeezes his head in next to him."""
    K.world((.030, .024, .012), 1)
    X = Explorer((-.30, .30, .16), .0, False)
    for i in range(9):
        K.prim("cube", "bw", M.WOOD(), None, loc=(0, 2.2, .3 + .30 * i), scale=(2.6, .05, .145), size=2, bevel=.02)
    K.light("AREA", (0, 1.0, 2.6), 90, (1, .62, .24), 1.2, (0, 2.2, 1.4))
    b = M.burghi()
    wd = M.LEATH()
    for s in (-1, 1):
        K.prim("cube", "wf", wd, None, loc=(s * .98, -.20, 1.45), scale=(.08, .07, .74), size=2, bevel=.02)
        K.prim("cube", "wf", wd, None, loc=(0, -.20, 1.45 + s * .72), scale=(1.05, .07, .08), size=2, bevel=.02)
    fm = R.mat("fst", (.55, .74, .55), .7, bump=1., bscale=30, col2=(.30, .56, .40), cscale=4)
    n, m = 110, 16
    FR = K.mesh("fr", [(0, 0, 0)] * (n * m), [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], fm, None)
    l = K.light("AREA", (.1, -2.2, 1.0), 1, (1, .09, .02), 1.0, (0, .3, 1.5))
    l.visible_glossy = False
    K.light("AREA", (-1.8, -2.0, 2.4), 60, (1, .72, .36), 1.0, (0, .4, 1.4)).visible_glossy = False
    K.light("POINT", (.9, 1.6, 1.9), 50, (1, .50, .14), .2)

    def anim(t, lt, u):
        k = ease(seg(u, .02, .45))
        v = []
        for j in range(m):
            q = j / (m - 1)
            for i in range(n):
                a = 2 * PI * i / n
                r0 = k * (.62 + .05 * math.sin(3 * a) + .04 * math.sin(8 * a + 1))
                ex = min(.92 / max(1e-6, abs(math.cos(a))), .66 / max(1e-6, abs(math.sin(a))))
                r0 = min(r0 * (1.28 if abs(math.cos(a)) > .5 else 1.), ex * .97)
                r = lerp(r0, ex, q)
                v.append((r * math.cos(a), -.20 - .02 * math.sin(PI * q), 1.45 + r * math.sin(a)))
        FR.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        FR.data.update()
        a = lt * 9
        rub = 1 - seg(u, .40, .50)
        X.arm(1, (lerp(.30, .24 + .30 * math.cos(a) * k, rub), lerp(-.35, -.62, rub), lerp(1.0, 1.44 + .25 * math.sin(a) * k, rub)))
        X.arm(-1, (-.32, -.40, 1.05))
        X.H.rotation_euler, X.H.location = (.10, 0, .05), (0, -.01 - .22 * ease(seg(u, .45, .6)), 1.30)
        w = 1 + .7 * ease(seg(u, .5, .62))
        for e, p in X.EY:
            e.scale = (w, w, w)
        bu(T, t, lt, b, .46, lerp(1.3, .42, ease(seg(u, .45, .62))), -.1, z=.12, look=(-.1, .0), wide=1.2, brow=-.7, tilt=-.10, arms=(1.8, 1.8), blink=9)
        l.data.energy = 1 + 150 * k
        cam((lerp(-.6, .35, ease(u)), lerp(-1.9, -2.2, u), lerp(1.35, 1.5, u)), (.04, .1, 1.45), 30, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_tongue(S, T):
    """Imagine the scene: ice everywhere, and in the middle of it a red tongue! Pale, still, no colour at all; the explorer walks with a stick and a sledge, small; then the camera rises over a ridge and the red hits us."""
    M.air("day", .9)
    G = M.Glacier()
    X = Explorer((-.9, 1.8, 0), PI - .1)
    K.tube("sg", [(-1.45, -.9, .06), (-1.45, .4, .06), (-1.45, .6, .22)], .025, M.WOOD())
    K.tube("sg", [(-.95, -.9, .06), (-.95, .4, .06), (-.95, .6, .22)], .025, M.WOOD())
    for y in (-.7, -.3, .1):
        K.prim("cube", "sg", M.WOOD(), None, loc=(-1.2, y, .16), scale=(.32, .05, .015), size=2)
    K.prim("cube", "sg", M.CANV(), None, loc=(-1.2, -.35, .34), scale=(.26, .40, .17), size=2, bevel=.07)
    ST = K.tube("st", [(0, 0, 0), (0, 0, 1.3)], .018, M.WOOD())

    def h(x, y):
        return 1.15 * math.exp(-((y + 3.1) / .9) ** 2) * (1 + .25 * K.fbm(x * .6, 0, 2, 3)) - .1
    K.terrain("rd", M.SNOW(), (24, 7), 90, lambda x, y: h(x, y - 3.4), None).location = (0, -3.4, 0)
    M.key(.7, (-.9, 1.8, 1.2))

    def anim(t, lt, u):
        G.flow(lt)
        X.E.location.z = .02 * abs(math.sin(lt * 4))
        X.arm(1, (.30, -.32, 1.18))
        ST.location = X.E.matrix_world @ Vector((.30, -.32, 0))
        X.arm(-1, (-.12, -.26, 1.52))
        X.H.rotation_euler.y = .05 * math.sin(lt * 1.4)
        k = ease(seg(u, .05, .8))
        cam((lerp(1.5, .5, k), lerp(-6.4, -3.9, k), lerp(.55, 2.5, k)), (lerp(.2, -.1, k), 9, lerp(1.6, 2.1, k)), 25, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_run(S, T):
    """If I had been in his place... I would have run away! A picture in Burghi's head: he runs over the white plain so fast that his wheel burns a track; behind him the red tongue grows eyes and licks after him."""
    M.air("day")
    M.Glacier(red=False)
    b = M.burghi()
    rd = M.RED()
    n, m = 90, 22
    TG = K.mesh("tg", [(0, 0, 0)] * (n * m), [(j * m + i, j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m, (j + 1) * m + i) for j in range(n - 1) for i in range(m)], rd, None)
    EY = []
    for s in (-1, 1):
        e = K.empty("te", (0, 0, 0))
        K.prim("uv_sphere", "te", M.CREAM(), e, scale=(.19, .13, .22), segments=36, ring_count=22)
        p = K.prim("uv_sphere", "te", M.BLACK(), e, loc=(0, -.105, 0), scale=(.08, .04, .09), segments=26, ring_count=16)
        EY.append((e, p, s))
    q = np.random.default_rng(3).random((320, 4))
    PW = W.Dots(320, (1, .95, .76), .4, "pw")
    M.key(1.3, (0, 2.0, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 14)
        x = .55 * math.sin(lt * 3.1)
        bu(T, t, lt, b, x, 1.6, .25 * math.cos(lt * 3.1), z=.07 * abs(s), look=(.2, .2), wide=1.3, brow=-1., tilt=.12 * s, arms=(2.6 + .4 * s, 2.6 - .4 * s), blink=9)
        tip = 2.3 + .45 * math.sin(lt * 4.2)
        Q_ = np.linspace(0, 1, n)
        cx = 1.25 * Q_ ** 1.5 + .4 * x * Q_ ** 2 + .5 * np.sin(Q_ * 6 - lt * 5) * Q_ * (1 - Q_ * .5)
        cy = lerp(11., tip, Q_)
        cz = .55 + 1.65 * np.sin(Q_ * PI * .80) + .22 * np.sin(Q_ * 9 - lt * 7) * Q_
        w = (.75 + .35 * np.sin(Q_ * PI)) * np.sqrt(np.maximum(0, 1 - Q_ ** 9))
        P = np.empty((n, m, 3))
        for i in range(m):
            a = 2 * PI * i / m
            P[:, i] = np.column_stack([cx + w * math.cos(a), cy, cz + .30 * np.minimum(1, w * 2) * math.sin(a) - .12 * (abs(math.cos(a)) < .3) * (math.sin(a) > 0)])
        TG.data.vertices.foreach_set("co", P.astype(np.float32).ravel())
        TG.data.update()
        j = int(n * .86)
        for e, p, sd in EY:
            e.location = (cx[j] + sd * .30, cy[j] - .05, cz[j] + .42)
            p.location = (.05 * math.sin(lt * 3), -.105, -.05)
        f = (lt * 2 + q[:, 0]) % 1
        PW.set(np.column_stack([x + (q[:, 1] - .5) * 1.2 * f, 1.7 + 1.6 * f, .05 + 1.5 * f * (1 - f) * q[:, 2]]), (.02 + .05 * q[:, 3]) * (1 - f))
        cam((lerp(-1.3, 1.2, ease(u)), lerp(-1.9, -2.3, u), lerp(.8, 1.5, u)), (.45 + .1 * math.sin(lt * 3), 3, 1.45), 23, roll=.09 * math.sin(lt * 2.2))
        return {}
    return anim


def s_council(S, T):
    """They thought and said: these are red algae. Three explorers round a jar with the red on the table under the lamp: they scratch their beards, all with the same hand, look at each other, nod at the same time; the lamp swings."""
    tk = cabin()
    XS = [Explorer((x, y, 0), r, False, c) for x, y, r, c in ((-.88, .42, .55, (.05, .16, .075)), (0, .78, 0, (.21, .10, .035)), (.88, .42, -.55, (.36, .15, .012)))]
    table()
    V.lathe("jr", [(0, 0), (.13, 0), (.14, .02), (.14, .30), (.11, .34), (.11, .38)], K.pbr("jrg", (.80, .95, .72), .03, coat=1., alpha=.22), None, n=50).location = (0, .05, .815)
    V.lathe("jr", [(0, .012), (.128, .012), (.130, .20), (0, .20)], M.RED(), None, n=50).location = (0, .05, .815)
    LP = lamp_((0, .3, 0), 30)
    LP.location = (0, .25, 2.05)
    K.tube("lc", [(0, 0, .34), (0, 0, 1.4)], .008, M.BLACK(), LP)

    def anim(t, lt, u):
        tk(t)
        LP.rotation_euler = (0, .10 * math.sin(lt * 2), 0)
        n_ = ease(seg(u, .55, .62)) - ease(seg(u, .66, .73)) + ease(seg(u, .77, .84)) - ease(seg(u, .88, .95))
        for i, X in enumerate(XS):
            s = math.sin(lt * 8)
            f = 1 - ease(seg(u, .40, .5))
            X.arm(1, (lerp(.24, .10 + .02 * s, f), lerp(-.42, -.30, f), lerp(.90, 1.43 + .02 * s, f)))
            X.arm(-1, (-.26, -.42, .90))
            X.H.rotation_euler = (.22 + .28 * n_, 0, (-.55, 0, .55)[i] * .3 + .22 * math.sin(lt * 1.6 + i * 2.2) * f)
            X.look(.5 * math.sin(lt * 1.9 + i * 2), -.5 * f)
        cam((lerp(-1.2, .9, ease(u)), lerp(-2.2, -1.8, u), lerp(1.35, 1.75, u)), (0, .4, 1.20), 27, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_tank(S, T):
    """Algae? Like those in the fish tank? Burghi behind an aquarium that makes his head as wide as a bus; he rubs green algae off the glass with a sponge; a red one with a hat sits on the plastic castle; a goldfish looks from one to the other."""
    K.world((.040, .046, .024), 1)
    M.key(1.2, (0, .2, 1.1))
    K.prim("cube", "tb", M.WOOD(), None, loc=(0, 0, .66), scale=(1.5, .5, .06), size=2, bevel=.02)
    H_.gradient((0, 6, -2), (24, 9), [(0, (.10, .07, .02)), (.5, (.36, .22, .05)), (1, (.10, .13, .05))], .8)
    K.prim("cube", "tk", K.pbr("tkw", (.10, .46, .30), .03, coat=1., alpha=.16), None, loc=(0, 0, 1.18), scale=(1.02, .30, .44), size=2)
    for x in (-1.03, 1.03):
        for y in (-.31, .31):
            K.prim("cube", "tk", M.BRASS(), None, loc=(x, y, 1.18), scale=(.029, .029, .474), size=2, bevel=.005)
    for z in (.73, 1.64):
        for y in (-.31, .31):
            K.prim("cube", "tk", M.BRASS(), None, loc=(0, y, z), scale=(1.05, .025, .025), size=2, bevel=.005)
    q = random.Random(3)
    for i in range(150):
        K.prim("ico_sphere", "gv", (M.YEL(), M.WOOD(), M.CREAM())[i % 3], None, loc=(q.uniform(-.96, .96), q.uniform(-.25, .25), .755 + q.uniform(0, .03)), scale=(.03, .03, .02), subdivisions=2, radius=1)
    WD = []
    for i in range(9):
        x = q.choice((-1, 1)) * q.uniform(.55, .92)
        WD.append((K.tube("wd", [(x, q.uniform(-.1, .2), .76 + .10 * j) for j in range(6)], .022, R.mat("wdg", (.05, .34, .08), .5), None, [1.2, 1, .8, .6, .3]), i))
    F = D.Herring(.42)
    b = M.burghi()
    HD = bpy.data.objects["b_head"]
    SP = K.prim("cube", "spg", R.mat("spg", (.72, .36, .03), .95, bump=1., bscale=30), None, scale=(.10, .05, .07), size=2, bevel=.02)
    n = M.Neighbour(0, (.52, .02, .80), 0., .50)
    for o in n.B.children:
        if o.type == "MESH" and o.data.materials and o.data.materials[0].name.startswith("c_nb"):
            o.data.materials[0] = M.RED()

    def anim(t, lt, u):
        s = math.sin(lt * 5)
        bu(T, t, lt, b, .10 * math.sin(lt * 1.3), .85, 0, z=.12, look=(.5 * math.sin(lt * 1.8), .0), wide=.6, brow=.4, arms=(1.0, 2.0), blink=lt - 1.6)
        HD.scale = (1.75, 1., 1.05)
        SP.location, SP.rotation_euler = (-.45 + .30 * s, -.37, 1.30 + .13 * math.cos(lt * 5)), (0, .2 * s, 0)
        n.act(t, (-.6, .3), 0, .02 * abs(math.sin(lt * 4)))
        F.E.location, F.E.rotation_euler = (.15 + .25 * math.sin(lt * .9), .12, 1.38), (0, 0, .5 + .9 * math.sin(lt * .9 + 1))
        F.bend(lt * 9, .06)
        for c, i in WD:
            for j, p in enumerate(c.data.splines[0].bezier_points):
                p.co.x += .0012 * j * math.cos(lt * 2.2 + i)
        cam((lerp(-.9, .7, ease(u)), lerp(-2.3, -2.0, u), lerp(1.4, 1.2, u)), (0, .1, 1.18), 28, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_stamp(S, T):
    """Yes; and this answer stayed in the file for long years. The brown folder falls shut; dust falls on it, thicker and thicker; a spider moves in, spins, knits a little sock; a mouse sleeps on it; the lamp above changes from paraffin to a bulb."""
    K.world((.030, .024, .012), 1)
    K.prim("cube", "sf", M.WOOD(), None, loc=(0, .3, -.06), scale=(2.4, .9, .06), size=2, bevel=.01)
    K.prim("cube", "sf", M.WOOD(), None, loc=(0, 1.15, .9), scale=(2.4, .04, 1.), size=2)
    fm = R.mat("fob", (.36, .19, .06), .9, bump=.3, bscale=22, col2=(.27, .13, .04), cscale=3)
    CV = K.empty("cv", (-.62, 0, .10))
    K.prim("cube", "fo", M.CREAM(), None, loc=(0, 0, .045), scale=(.58, .40, .04), size=2, bevel=.006)
    K.prim("cube", "fo", fm, None, loc=(0, 0, .0), scale=(.62, .43, .006), size=2)
    K.prim("cube", "fo", fm, CV, loc=(.62, 0, 0), scale=(.62, .43, .008), size=2, bevel=.004)
    K.prim("cube", "fo", M.LINEN(), CV, loc=(.62, -.02, .012), scale=(.26, .12, .003), size=2)
    DU = K.terrain("du", R.mat("dus", (.42, .36, .22), 1., bump=1., bscale=60, col2=(.34, .28, .16), cscale=8), (1.22, .84), 60, lambda x, y: .05 + .03 * K.fbm(x * 5, y * 5, 1, 4) - .10 * max(0, max(abs(x) / .61, abs(y) / .42) - .82) * 3, None)
    sp = K.empty("spd", (0, 0, 0))
    K.prim("uv_sphere", "sd", M.BLACK(), sp, scale=(.055, .06, .055), segments=30, ring_count=18)
    LG = [(K.tube("sl", [(0, 0, 0)] * 3, .006, M.BLACK(), sp), i) for i in range(8)]
    for s in (-1, 1):
        K.prim("uv_sphere", "sd", M.CREAM(), sp, loc=(s * .022, -.050, .018), radius=.017, segments=18, ring_count=12)
        K.prim("uv_sphere", "sd", M.BLACK(), sp, loc=(s * .022, -.066, .018), radius=.007, segments=12, ring_count=8)
    TH = K.tube("thr", [(0, 0, 0), (0, 0, 1)], .003, M.CREAM())
    SK = K.tube("sck", [(0, 0, 0), (0, 0, -.07), (.045, -.01, -.10)], .024, M.REDB())
    l = K.light("AREA", (-1.0, -1.6, 2.2), 70, (1, .66, .28), .6, (0, 0, .1))
    l2 = K.light("AREA", (1.6, -1.4, 1.6), 30, (.45, 1, .66), .8, (0, 0, .1))
    l2.visible_glossy = False

    def anim(t, lt, u):
        CV.rotation_euler.y = -1.9 * (1 - ease(seg(u, .0, .12)))
        g = ease(seg(u, .16, .85))
        DU.location, DU.scale = (0, 0, .058 + .03 * g), (1, 1, max(.01, g * 1.4))
        DU.hide_render = u < .14
        z = lerp(1.6, .52, ease(seg(u, .22, .5))) + .02 * math.sin(lt * 6)
        sp.location, sp.rotation_euler = (.36, -.10, z), (0, .2 * math.sin(lt * 3), .3)
        TH.location, TH.scale = (.36, -.10, z), (1, 1, 2)
        for c, i in LG:
            a = (i % 4 - 1.5) * .5
            s = 1 if i < 4 else -1
            w = .02 * math.sin(lt * 15 + i)
            for p, v in zip(c.data.splines[0].bezier_points, ((0, 0, 0), (s * .10, .07 * a, .07 + w), (s * (.13 - .05 * (abs(a) > .6)), .13 * a - .05, -.05 + w))):
                p.co = v
        k = seg(u, .45, .9)
        SK.location, SK.scale = (.36, -.17, z - .02), (k * 1.2 + 1e-3,) * 3
        d = math.sin(lt * 5) if u > .14 else 0
        l.data.energy = 70 * (.72 + .28 * d)
        cam((lerp(-1.2, .55, ease(u)), lerp(-1.7, -1.35, u), lerp(1.2, .75, u)), (lerp(0, .15, u), 0, lerp(.1, .28, u)), 30, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_order(S, T):
    """Then bring me the algae! I want to ask them! Burghi claps the file shut in the tent (a cloud of dust), hits the table with a rubber hammer: his own knee jumps; he points into a drop of water on a glass."""
    tk = M.tent()
    b = M.burghi()
    E = M.bed(loc=(0, .15, 0), w=.95)
    K.prim("cube", "fo", R.mat("fob", (.36, .19, .06), .9, bump=.3, bscale=22), None, loc=(-.45, .05, .82), rot=(0, 0, .2), scale=(.26, .20, .025), size=2, bevel=.006)
    K.prim("cube", "gs", K.pbr("gls", (.70, .95, .72), .03, coat=1., alpha=.35), None, loc=(.42, -.08, .80), scale=(.24, .10, .008), size=2)
    K.prim("uv_sphere", "dp", K.pbr("drp", (.75, .10, .03), .02, coat=1., alpha=.55), None, loc=(.42, -.08, .812), scale=(.075, .075, .035), segments=40, ring_count=20)
    HM = K.empty("hm", (0, 0, 0))
    K.tube("hm", [(0, 0, 0), (0, 0, .30)], .014, M.STEEL(), HM)
    K.prim("cylinder", "hm", M.REDB(), HM, loc=(0, 0, .30), rot=(PI / 2, 0, 0), radius=.045, depth=.15, vertices=30, bevel=.02)
    DU = W.Dots(260, (.80, .68, .42), .2, "du")
    q = np.random.default_rng(3).random((260, 4))

    def anim(t, lt, u):
        tk(t)
        h = abs(math.sin(lt * 4.4)) * (u < .62)
        k = ease(seg(u, .60, .74))
        bu(T, t, lt, b, -.05, .80, .02, z=.14 + .05 * (1 - h) * (u < .62), look=(lerp(0, .5, k), lerp(.1, -.5, k)), wide=.6, brow=lerp(.2, .9, k), nod=.16 * k, tilt=.05 * math.sin(lt * 9), arms=(1.55 + .55 * h, lerp(1.4, 1.15, k)), blink=lt - 1.1)
        bpy.context.view_layer.update()
        HM.location = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((0, -.06, -.04))
        HM.rotation_euler = (1.5 - .9 * h, 0, 0)
        g = lt * 1.1
        an = 2 * PI * q[:, 0]
        DU.set(np.column_stack([-.45 + (.25 + g * q[:, 1]) * np.cos(an), .05 + (.18 + .6 * g * q[:, 1]) * np.sin(an), .84 + .5 * g * q[:, 2] * np.exp(-g * .4)]), .010 * q[:, 3] * max(0, 1 - lt / 2.6))
        cam((lerp(-1.1, .55, ease(u)), lerp(-2.2, -1.35, ease(u)), lerp(1.45, 1.35, u)), (lerp(-.05, .22, ease(u)), .3, lerp(1.25, 1.05, ease(u))), 28, roll=lerp(-.05, .06, u))
        return {}
    return anim
