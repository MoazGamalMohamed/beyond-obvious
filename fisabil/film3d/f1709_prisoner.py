"""FILM 17, scene 9: the prisoner.

Lines: 0 Z under this ice there is trapped water; above it four hundred metres of ice! | 1 B and who trapped it? | 2 Z the sea used to reach here; then it sank, and left some of its water here | 3 B you mean... the sea forgot a part of itself?! | 4 Z yes; then the ice crept over it and shut the door |
5 B and when did this happen? | 6 Z a million and a half years ago, at least | 7 B before any human like us was born! | 8 Z since that time there is no sun here, and no air | 9 B poor thing; it spent a million years in the dark... alone | 10 Z who told you that it is alone? | (far away in the black a window lights up; then another one; seventeen)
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
SOURCES = [(0, 0, "Harvard 2009"), (2, 2, "Harvard 2009"), (4, 4, "Harvard 2009"), (6, 6, "Harvard 2009"), (8, 8, "Harvard 2009")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_sea)), dict(t0=w(0) + .46 * (e(0) - w(0)), f=live(s_shaft)), dict(t0=w(1) - .3, f=live(s_cell)), dict(t0=w(2) - .3, f=live(s_fjord)), dict(t0=w(3) - .3, f=live(s_forgot)), dict(t0=w(4) - .3, f=live(s_door)), dict(t0=w(5) - .3, f=live(s_pages)),
            dict(t0=w(6) - .3, f=live(s_glass)), dict(t0=w(7) - .3, f=live(s_cradle)), dict(t0=w(8) - .3, f=live(s_noair)), dict(t0=w(9) - .3, f=live(s_hug)), dict(t0=w(10) - .3, f=live(s_windows))]


def black_sea(k=1.):
    """The hidden sea: black still water, a low roof of dark ice with hanging cones. Returns roof(x, y)."""
    K.world((.022, .038, .028), 1)
    for i in range(4):                                                         # a faint green glow in the ice of the roof
        l = K.light("AREA", ((-1) ** i * 3.2, 5 + 7 * i, .5), 190 * k, (.30, 1, .58), 3, ((-1) ** i * 2.2, 6 + 7 * i, 3))
        l.visible_glossy = False
    K.prim("cube", "bk", K.pbr("bkd", (.003, .010, .007), 1.), None, loc=(0, 60, 2), scale=(70, .1, 5), size=2)
    rf = lambda x, y: 2.5 + .7 * K.fbm(x * .25, y * .25, 3, 5) + .25 * K.fbm(x * 1.1, y * 1.1, 4, 4) + .012 * y
    K.terrain("rf", K.pbr("rfm", (.05, .28, .19), .10, coat=1., bump=.5, bscale=1.4, col2=(.12, .42, .28), cscale=.6, sss=.3), (60, 90), 260, lambda x, y: rf(x, y + 36), None).location = (0, 36, 0)
    K.prim("cube", "wt", K.pbr("bw", (.006, .010, .007), .04, coat=1., bump=.10, bscale=1.6), None, loc=(0, 36, -.1), scale=(40, 50, .1), size=2)
    for i in range(60):
        q = random.Random(i)
        x, y = q.uniform(-9, 9), q.uniform(2, 34)
        L_ = q.uniform(.3, 1.1)
        V.lathe("ti", [(0, -L_), (.02, -L_ + .05), (.10, -.2), (.22, .15), (0, .3)], M.DEEP(), None, n=16).location = (x, y, rf(x, y))
    return rf


class Boat:
    """A rubber dinghy, yellow, with a lantern on a stick; Burghi and Ziad fit in."""

    def __init__(self, on=True):
        E = self.E = K.empty("bo", (0, 0, 0))
        p = [(.62 * math.cos(a) * (1 - .12 * math.sin(a)), 1.15 * math.sin(a), .10 + .10 * max(0, -math.sin(a)) ** 3) for a in np.linspace(0, 2 * PI, 40)]
        K.tube("bo", p, .15, M.YEL(), E)
        K.prim("uv_sphere", "bo", M.LEATH(), E, loc=(0, 0, .03), scale=(.58, 1.08, .05), segments=50, ring_count=20)
        K.tube("bo", [(0, -1.10, .2), (0, -1.22, .9), (0, -1.40, 1.05)], .016, M.WOOD(), E)
        LN = self.LN = K.empty("ln", (0, -1.42, .80), E)
        self.g = K.pbr("lng", (1, .70, .25), .3, emit=(1, .50, .10), es=5.)
        V.lathe("ln", [(0, 0), (.07, 0), (.08, .02), (.06, .04), (.065, .18), (.02, .23), (0, .24)], self.g, LN, n=30)
        self.l = K.light("POINT", (0, 0, .12), 120, (1, .66, .28), .08, None, LN)

    def tick(self, t, k=1.):
        self.E.rotation_euler.z = getattr(self, "rz", .75)
        self.E.rotation_euler.x, self.E.rotation_euler.y = .02 * math.sin(t * 1.3), .03 * math.sin(t * 1.7)
        self.LN.rotation_euler.y = .12 * math.sin(t * 1.9)
        self.g.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 5 * k
        self.l.data.energy = 120 * k


def crew(T, t, lt, b, z, y, zz=.10, **q):
    s = math.sin(lt * 1.7)
    bu(T, t, lt, b, -.27, y - .22, q.get("rb", .35), z=zz - .10 + .02 * s, look=q.get("lb", (.3, .2)), wide=q.get("wb", .6), brow=q.get("bb", -.4), tilt=.06 * s, arms=q.get("ab", (1.1, 1.1)), blink=lt - 1.3)
    z.location = (.34, y + .30, zz - .02 + .02 * s)


def s_sea(S, T):
    """Under this ice there is trapped water. The lantern of a yellow dinghy glides out of the dark: black mirror water, a roof of green ice cones that goes on without end; Burghi and Ziad look up."""
    rf = black_sea()
    B = Boat()
    b = M.burghi()
    z = M.ziad((0, 0, 0), .2)
    K.light("AREA", (-3.4, 1, 1.8), 60, (.35, 1, .62), 2, (0, 5, .8)).visible_glossy = False

    def anim(t, lt, u):
        y = lerp(7.8, 5.4, u)
        B.E.location = (.15, y, .06)
        B.tick(lt)
        crew(T, t, lt, b, z, y, .10, lb=(.4, .8))
        zi(T, t, z, (.24, -.30, 1.30, -1., .4), None, 1., brows=.4, yaw=.3 * math.sin(lt * .9), pitch=-.22, blink=lt - 2.2)
        cam((lerp(2.4, -.6, ease(u)), lerp(1.2, 1.7, u), lerp(.35, .95, u)), (lerp(.4, .15, u), y, 1.10), 23, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_shaft(S, T):
    """Above it four hundred metres of ice! We fall up through the shaft of the needle: layer after layer of green ice rushes by, brass marks with 100, 200, 300, 400; at the very top a coin of daylight."""
    K.world((.02, .04, .028), 1)
    n, m = 70, 260
    v = []
    for j in range(m):
        zz = -2 + 44 * j / (m - 1)
        for i in range(n):
            a = 2 * PI * i / n
            r = 1.5 * (1 + .16 * K.fbm(math.cos(a) * 1.5, math.sin(a) * 1.5, zz * .5, 4) + .025 * math.sin(zz * 6))
            v.append((r * math.cos(a), r * math.sin(a), zz))
    K.mesh("sh", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(m - 1) for i in range(n)], K.pbr("shm", (.05, .36, .24), .08, coat=1., bump=.4, bscale=2, col2=(.18, .60, .40), cscale=.7, sss=.3), None)
    K.prim("uv_sphere", "sk", K.pbr("sky", (.8, .9, .6), 1., emit=(.75, .90, .50), es=2.4), None, loc=(0, 0, 44), scale=(2.2, 2.2, .1), segments=50, ring_count=16)
    for i in range(1, 5):
        z0 = 9.4 * i - 1
        K.prim("torus", "mk", M.BRASS(), None, loc=(0, 0, z0), major_radius=1.36, minor_radius=.055, major_segments=80)
        K.prim("cube", "pl", M.YEL(), None, loc=(0, 1.22, z0 + .02), rot=(-.30, 0, 0), scale=(.52, .03, .24), size=2, bevel=.05)
        cu = bpy.data.curves.new("nm", "FONT")
        cu.body, cu.size, cu.extrude, cu.align_x, cu.align_y = "%d" % (100 * i), .36, .01, "CENTER", "CENTER"
        n_ = bpy.data.objects.new("nm", cu)
        K.link(n_)
        cu.materials.append(M.BLACK())
        n_.location, n_.rotation_euler = (0, 1.17, z0 + .01), (PI / 2 - .30 + .0, 0, 0)
        K.light("POINT", (.8 * (-1) ** i, -.6, z0 + 1.6), 70, ((1, .72, .32), (.45, 1, .62))[i % 2], .3).visible_glossy = False
    K.tube("rp", [(.55, .3, -2), (.52, .32, 20), (.55, .3, 44)], .035, M.LEATH())
    SN = W.Dots(260, (.80, 1, .84), .3, "sn")
    A = np.random.default_rng(3).random((260, 4))

    def anim(t, lt, u):
        z0 = lerp(0, 35.5, ease(u) * .6 + .4 * u)
        an = 2 * PI * A[:, 1]
        SN.set(np.column_stack([1.1 * A[:, 2] * np.cos(an), 1.1 * A[:, 2] * np.sin(an), z0 + 9 * ((A[:, 0] - lt * .5) % 1)]), .008 + .012 * A[:, 3])
        a = lerp(-.5, .5, u)
        cam((.35 * math.sin(a), -.75, z0), (0, .62, z0 + 4.2), 17, roll=lerp(-.30, .30, ease(u)))
        return {}
    return anim


def drop(name="wd", col=(.10, .46, .34), a=.95):
    """A water person: a soft drop with eyes; origin at the bottom, .8 tall."""
    m = K.pbr(name + "m", col, .06, coat=1., alpha=a, sss=.2)
    E = K.empty(name, (0, 0, 0))
    V.lathe(name, [(0, 0), (.20, .01), (.27, .16), (.22, .38), (.11, .58), (.035, .74), (0, .80)], m, E, n=60)
    P = []
    for s in (-1, 1):
        K.prim("uv_sphere", name, M.CREAM(), E, loc=(s * .080, -.205, .34), scale=(.062, .040, .072), segments=30, ring_count=18)
        P.append((K.prim("uv_sphere", name, M.BLACK(), E, loc=(s * .080, -.242, .33), scale=(.028, .014, .034), segments=22, ring_count=14), s))
    MO = K.prim("uv_sphere", name, M.BLACK(), E, loc=(0, -.258, .215), scale=(.030, .010, .012), segments=20, ring_count=12)

    def look(x=0, y=0, mouth=0.):
        for o, s in P:
            o.location = (s * .080 + .022 * x, -.242, .335 + .024 * y)
        MO.scale = (.030, .010, .010 + .03 * mouth)
    return E, look


def s_cell(S, T):
    """And who trapped it? A prison cell of ice: behind thick bars a sad drop of water in striped socks with a tin mug; it runs the mug along the bars; Burghi, detective, outside, notes with a very long pencil."""
    K.world((.022, .034, .022), 1)
    ic = K.pbr("cel", (.06, .34, .22), .10, coat=1., bump=.5, bscale=1.6, col2=(.16, .52, .34), cscale=.7, sss=.3)
    for l_, s, r in (((0, 2.2, 1.3), (2.6, .1, 1.7), 0), ((-1.9, .8, 1.3), (.1, 1.7, 1.7), 0), ((1.9, .8, 1.3), (.1, 1.7, 1.7), 0)):
        o = K.prim("cube", "ce", ic, None, loc=l_, scale=s, size=2)
    K.terrain("fl", ic, (9, 9), 60, lambda x, y: .05 * K.fbm(x, y, 2, 4), None)
    for i in range(9):
        x = -.62 + .28 * i
        K.prim("cylinder", "ba", M.STEEL(), None, loc=(x, .15, 1.2), radius=.038, depth=2.6, vertices=24)
    for zz in (.25, 1.95):
        K.prim("cube", "ba", M.STEEL(), None, loc=(.5, .15, zz), scale=(1.25, .055, .045), size=2, bevel=.01)
    K.prim("cube", "lk", M.BRASS(), None, loc=(-.48, .06, 1.05), scale=(.12, .05, .15), size=2, bevel=.03)
    WD, lk = drop()
    WD.scale = (1.35,) * 3
    MG = K.empty("mg", (0, 0, 0))
    V.lathe("mg", [(0, 0), (.07, 0), (.07, .13), (.062, .13), (.060, .01), (0, .01)], M.STEEL(), MG, n=36)
    AM = [K.tube("am", [(0, 0, 0)] * 3, .035, bpy.data.materials["wdm"]) for _ in range(2)]
    b = M.burghi()
    PC = K.empty("pc", (0, 0, 0))
    K.prim("cylinder", "pc", M.YEL(), PC, loc=(0, 0, .30), radius=.022, depth=.60, vertices=6)
    K.prim("cone", "pc", M.WOOD(), PC, loc=(0, 0, -.03), rot=(PI, 0, 0), radius1=.022, radius2=.003, depth=.07, vertices=12)
    PA = K.prim("cube", "pa", M.CREAM(), None, scale=(.13, .008, .17), size=2, bevel=.004)
    K.light("SPOT", (.5, -.6, 3.4), 420, (1, .84, .52), .1, (.55, .8, .3), None, 44, .5)
    M.key(.8, (0, .2, 1.))

    def anim(t, lt, u):
        s = math.sin(lt * 4)
        x = .55 + .10 * math.sin(lt * 1.2)
        WD.location, WD.rotation_euler = (x, .72, .02), (0, .05 * s, -.15)
        lk(-.7, .2, .5)
        mx = .50 + .42 * math.sin(lt * 3.4)
        MG.location, MG.rotation_euler = (mx, .02, .86), (0, .5 * math.cos(lt * 3.4), 0)
        for c, h in zip(AM, (Vector((mx, .10, .90)), Vector((x + .55, .12, .75)))):
            a = Vector((x + (.20 if h.x > x + .3 else -.10), .55, .62))
            for p, v in zip(c.data.splines[0].bezier_points, (a, (a + h) / 2 + Vector((0, 0, -.08)), h)):
                p.co = v
        bu(T, t, lt, b, -.95, -.35, .75, look=(.7, .1), wide=.4, brow=.7, tilt=.06 * s, arms=(1.75 + .10 * math.sin(lt * 13), 1.6), blink=lt - 1.4)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        PC.location, PC.rotation_euler = h + Vector((.02, -.03, -.02)), (.4 + .1 * math.sin(lt * 13), .5, 0)
        h = bpy.data.objects["b_hand.-1"].matrix_world.translation
        PA.location, PA.rotation_euler = h + Vector((.05, -.05, .08)), (-.5, 0, .5)
        cam((lerp(1.5, -.5, ease(u)), lerp(-2.9, -2.4, u), lerp(1.0, 1.35, u)), (.02, .3, .98), 26, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_fjord(S, T):
    """The sea used to reach here. Then it sank, and left some of its water here. A model valley between brown mountains is full of blue-green sea with a little sailing ship; the water sinks and runs out through the gate, in a hollow a shining pool stays behind."""
    M.air("eve", 1.2)

    def h(x, y):
        v = 1.9 * min(1, (abs(x + .5 * math.sin(y * .5)) / 2.2) ** 2) * (1 + .5 * K.ridge(x * .5, y * .5, 3, 6))
        pool = -.62 * math.exp(-((x + .2) ** 2 + (y - 2.6) ** 2 * .7) / .8)
        bar = .22 * math.exp(-((y - .6) / .5) ** 2)
        return v + pool + bar + .10 * K.fbm(x * 1.4, y * 1.4, 1, 5) + .03 * max(0, y - 3)
    K.terrain("va", R.mat("vam", (.17, .085, .030), .9, bump=1., bscale=4, col2=(.07, .20, .05), cscale=.7), (11, 13), 260, lambda x, y: h(x, y + 3), None).location = (0, 3, 0)
    wm = K.pbr("sea", (.015, .30, .24), .04, coat=1., alpha=.90, bump=.15, bscale=3)
    WT = K.terrain("sea", wm, (11, 13), 80, lambda x, y: .012 * math.sin(x * 5) * math.sin(y * 4), None)
    PO = K.prim("cylinder", "po", K.pbr("poo", (.02, .42, .32), .03, coat=1., alpha=.92, emit=(.03, .7, .45), es=.08), None, loc=(-.2, 2.6, -.20), scale=(1, 1.2, 1), radius=.72, depth=.02, vertices=90)
    SH = K.empty("sh", (0, 0, 0))
    V.lathe("sh", [(0, -.05), (.05, -.04), (.09, .04), (.08, .04), (0, 0)], M.WOOD(), SH, n=40).scale = (1, 2.4, 1)
    K.tube("sh", [(0, 0, 0), (0, 0, .42)], .010, M.WOOD(), SH)
    for z0, w in ((.10, .13), (.25, .09)):
        K.mesh("sa", [(-w, -.02, z0), (w, -.02, z0), (w * .85, -.05, z0 + .13), (-w * .85, -.05, z0 + .13)], [(0, 1, 2, 3)], M.CREAM(), SH, smooth=False)
    K.light("AREA", (-3, -2, 5), 420, (1, .78, .42), 1.4, (0, 2.4, 0)).visible_glossy = False
    K.light("AREA", (4, 0, 4), 230, (.42, 1, .68), 1.6, (0, 2.4, 0)).visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .34, .86))
        z0 = lerp(.72, -.95, k)
        WT.location = (0, 3, z0 + .012 * math.sin(lt * 2))
        PO.scale = (1, 1.2, 1) if z0 < -.18 else (1e-3,) * 3
        q = lerp(3.4, -1.9, ease(seg(u, .05, .80)))
        SH.location, SH.rotation_euler = (-.35 * math.sin(q * .5) + .25, q, max(z0, h(.25, q) + .06) + .03), (.05 * math.sin(lt * 2.2), .10 * math.sin(lt * 1.7) + (.5 if z0 < -.5 else 0), .1)
        g = ease(u)
        cam((lerp(2.6, -1.4, g), lerp(-4.6, -2.6, g), lerp(3.4, 3.9, g)), (lerp(.1, -.15, g), lerp(2.2, 2.4, g), lerp(.35, -.05, g)), 21, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_forgot(S, T):
    """You mean... the sea forgot a part of itself?! Mother sea, a big round wave with a sun hat, sun glasses and a suitcase, goes off along the sand; a small drop with a bucket runs after her two steps, stops and waves a hand."""
    M.air("eve", 1.2)
    K.terrain("sa", R.mat("snd", (.46, .28, .09), .95, bump=.6, bscale=24, col2=(.38, .22, .07), cscale=2), (40, 30), 160, lambda x, y: .10 * K.fbm(x * .5, y * .5, 2, 4) + .02 * math.sin(y * 6 + x), None).location = (0, 6, 0)
    K.prim("cube", "se", K.pbr("sea", (.015, .30, .24), .05, coat=1., bump=.3, bscale=1.2), None, loc=(0, 40, -.02), scale=(60, 24, .06), size=2)
    MS, lk = drop("ms", (.02, .30, .24))
    MS.scale = (2.5, 2.3, 2.3)
    V.lathe("ha", [(.40, .0), (.41, .012), (.17, .045), (.16, .16), (0, .19)], M.YEL(), MS, n=60).location.z = .50
    for s in (-1, 1):
        K.prim("uv_sphere", "gl", M.BLACK(), MS, loc=(s * .085, -.235, .36), scale=(.080, .03, .062), segments=30, ring_count=18)
        K.tube("lp", [(s * .05, -.262, .205), (0, -.27, .190)], .014, M.REDB(), MS)
    SC = K.empty("sc", (0, 0, 0))
    K.prim("cube", "sc", M.REDB(), SC, scale=(.36, .13, .25), size=2, bevel=.05)
    K.tube("sc", [(-.10, 0, .25), (-.09, 0, .34), (.09, 0, .34), (.10, 0, .25)], .022, M.BRASS(), SC)
    for x in (-.2, .2):
        K.prim("cube", "sc", M.BRASS(), SC, loc=(x, 0, 0), scale=(.025, .134, .254), size=2, bevel=.01)
    AR = K.tube("am", [(0, 0, 0)] * 3, .085, bpy.data.materials["msm"])
    WD, lw = drop("wd", (.03, .46, .34))
    WD.scale = (.95,) * 3
    A2 = K.tube("am", [(0, 0, 0)] * 3, .035, bpy.data.materials["wdm"])
    BK = K.empty("bk", (0, 0, 0))
    V.lathe("bk", [(0, 0), (.10, 0), (.13, .20), (.12, .20), (.09, .01), (0, .01)], M.YEL(), BK, n=40)
    K.tube("bk", [(-.125, 0, .20), (0, 0, .33), (.125, 0, .20)], .008, M.STEEL(), BK)
    PD = [K.prim("cylinder", "pd", K.pbr("pud", (.03, .30, .22), .02, coat=1.), None, radius=.2, depth=.012, vertices=40) for _ in range(9)]
    b = M.burghi()
    M.key(1.2, (-.2, 1.5, .9))

    def anim(t, lt, u):
        k = seg(u, .05, 1)
        x = lerp(.2, 2.6, k)
        y = lerp(2.6, 5.4, k)
        s = math.sin(lt * 7)
        MS.location, MS.rotation_euler = (x, y, .06 * abs(s)), (0, .09 * s, 1.0 + .3)
        MS.scale = (2.5 * (1 + .03 * s), 2.3, 2.3 * (1 - .03 * s))
        SC.location, SC.rotation_euler = (x + .95, y - .55, .42 + .06 * s), (0, .12 * s, .5)
        for p, v in zip(AR.data.splines[0].bezier_points, (Vector((x + .40, y - .30, 1.0)), Vector((x + .85, y - .50, 1.05)), SC.location + Vector((0, 0, .34)))):
            p.co = v
        g = ease(seg(u, .15, .45))
        wx, wy = lerp(-.9, -.15, g), lerp(1.7, 2.1, g)
        run = 0 < g < 1
        WD.location, WD.rotation_euler = (wx, wy, .10 * abs(math.sin(lt * 9)) * run), (0, .10 * math.sin(lt * 9) * run, lerp(1.2, .55, seg(u, .5, .7)))
        lw(.6, .5, .8)
        w = math.sin(lt * 8) * (u > .45)
        a = WD.location + Vector((.17, -.06, .40))
        for p, v in zip(A2.data.splines[0].bezier_points, (a, a + Vector((.14, -.02, .16)), a + Vector((.18 + .13 * w, -.02, .42)))):
            p.co = v
        BK.location = WD.location + Vector((-.33, -.05, .04))
        for i, o in enumerate(PD):
            q = i / 9
            o.location = (lerp(.2, 2.6, q) + .1 * (-1) ** i, lerp(2.6, 5.4, q), .06)
            o.scale = ((.7 + .3 * math.sin(i * 3)) * (k > q + .05) + 1e-3,) * 2 + (1,)
        bu(T, t, lt, b, -1.35, 2.5, .95, look=(.7, -.1), wide=1., brow=-.9, tilt=.12, arms=(1.4, 1.4), blink=lt - 1.0)
        cam((lerp(-1.4, .1, ease(u)), lerp(-1.4, -1.0, u), lerp(.6, 1.25, u)), (lerp(-.35, .40, ease(u)), 2.6, .95), 24, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_door(S, T):
    """Yes. Then the ice crept over it and shut the door. The glacier as a slow giant slab with two sleepy eyes pushes itself, crunching, from the right over the little pool; the drop looks up as the light becomes a slit; clack: a brass bolt slides across."""
    M.air("eve", 1.)
    K.terrain("va", R.mat("vam", (.17, .085, .030), .9, bump=1., bscale=4, col2=(.30, .19, .07), cscale=1.1), (16, 12), 160, lambda x, y: .10 * K.fbm(x, y, 1, 5) - .80 * math.exp(-((x + .3) ** 2 * .9 + (y + 2 - 2.0) ** 2 * 1.2) / .9) + .02, None).location = (0, 2, 0)
    K.prim("cylinder", "po", K.pbr("poo", (.02, .34, .26), .03, coat=1., alpha=.92), None, loc=(-.3, 2.0, -.30), radius=1.05, depth=.02, vertices=90)
    WD, lw = drop("wd", (.03, .46, .34))
    WD.scale = (.8,) * 3
    SL = K.empty("sl", (0, 0, 0))
    M.chunk(SL, 1.5, 5, M.ICE(), .75, 5).scale = (1.9, 1.25, .62)
    EY = []
    for s in (-1, 1):
        e = K.empty("ey", (-1.75 + .55 * (s + 1) / 2 * 1.4, -1.38 - .10 * s, .38), SL)
        K.prim("uv_sphere", "ey", M.CREAM(), e, scale=(.21, .14, .22), segments=36, ring_count=22)
        K.prim("uv_sphere", "ey", M.BLACK(), e, loc=(-.05, -.115, -.05), scale=(.085, .045, .095), segments=26, ring_count=16)
        K.prim("uv_sphere", "ey", M.ICE(), e, loc=(0, -.012, .085), scale=(.228, .155, .165), segments=36, ring_count=22)
    BT = K.empty("bt", (-1.0, .62, .30))
    K.prim("cube", "bt", M.BRASS(), BT, loc=(0, 0, 0), scale=(.26, .09, .22), size=2, bevel=.05)
    K.prim("cylinder", "bt", M.BLACK(), BT, loc=(0, -.095, .03), rot=(PI / 2, 0, 0), radius=.05, depth=.01, vertices=30)
    K.prim("cube", "bt", M.BLACK(), BT, loc=(0, -.095, -.05), scale=(.018, .005, .07), size=2)
    HP = K.empty("hp", (0, 0, 0), BT)
    K.tube("bt", [(-.16, 0, .15), (-.16, 0, .38), (0, 0, .52), (.16, 0, .38), (.16, 0, .15)], .045, M.STEEL(), HP)
    CH = [(M.chunk(None, random.Random(i).uniform(.03, .12), i, M.DEEP(), .8, 1), random.Random(i + 9)) for i in range(40)]
    CP = [(o, q.random(), q.uniform(-1.2, .8), q.uniform(.3, 1)) for o, q in CH]
    M.key(1.1, (0, 1.6, .7))

    def anim(t, lt, u):
        k = seg(u, .06, .74)
        st = k + .012 * math.sin(lt * 17) * (0 < k < 1)
        x = lerp(4.9, 1.05, st)
        SL.location, SL.rotation_euler = (x, 2.1, .62 + .02 * abs(math.sin(lt * 9)) * (k < 1)), (0, .02 * math.sin(lt * 4), 0)
        WD.location, WD.rotation_euler = (-.55, 1.75, -.28 - .30 * ease(seg(u, .5, .72))), (0, .05 * math.sin(lt * 5), .35)
        lw(.8, .7, .9 * (u > .4))
        g = ease(seg(u, .80, .88))
        BT.location = (-.75, .55, lerp(3.2, .30, g ** 2) + .10 * math.sin(PI * seg(u, .88, .93)))
        HP.location.z = .13 * (1 - seg(u, .90, .92))
        BT.scale = (1.25,) * 3
        for o, p, y, v in CP:
            f = (lt * 1.3 + p) % 1
            o.location = (x - 2.5 - .6 * f * v, 1.8 + y, .10 + 1.2 * v * f * (1 - f))
            o.scale = (float(0 < k < 1) * (1 - f) + 1e-4,) * 3
        cam((lerp(-2.4, -.6, ease(u)), lerp(-2.7, -2.3, u), lerp(1.7, 1.2, u)), (lerp(.2, -.1, u), 1.7, lerp(.45, .55, u)), 25, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_pages(S, T):
    """And when did this happen? Burghi pulls the leaves off a wall calendar, faster and faster, until he stands up to his neck in paper; a whirl of leaves with days on them."""
    tk = M.tent()
    b = M.burghi()
    K.prim("cube", "ca", M.REDB(), None, loc=(.72, 1.0, 1.95), scale=(.36, .06, .10), size=2, bevel=.03)
    K.prim("cube", "ca", M.CREAM(), None, loc=(.72, 1.02, 1.50), scale=(.33, .05, .40), size=2, bevel=.01)
    K.prim("cube", "ca", M.REDB(), None, loc=(.72, .965, 1.55), scale=(.15, .006, .15), size=2, bevel=.02)
    pm = M.CREAM()
    base = M.sheet("pg", 6, 6, lambda a, c: ((a - .5) * .36, (c - .5) * .42, .04 * math.sin(a * 5)), pm)
    mk = K.prim("cube", "pk", M.REDB(), None, scale=(.07, .07, .003), size=2)
    base.location = mk.location = (0, -60, 0)
    LF, HP = [], []
    for i in range(26):
        q = random.Random(i)
        e = K.empty("lf", (0, 0, 0))
        for o_ in (base, mk):
            o = bpy.data.objects.new("lf", o_.data)
            K.link(o, e)
            o.location = (0, 0, 0 if o_ is base else .045)
            o.scale = o_.scale
        LF.append((e, q.random(), q.uniform(-1, 1), q.uniform(-1, 1), q.uniform(-7, 7)))
    for i in range(210):
        q = random.Random(i + 100)
        e = K.empty("hp", (0, 0, 0))
        for o_ in (base, mk):
            o = bpy.data.objects.new("hp", o_.data)
            K.link(o, e)
            o.location = (0, 0, 0 if o_ is base else .045)
            o.scale = o_.scale
        a, r = q.uniform(0, 6.3), 1.15 * math.sqrt(q.random())
        HP.append((e, r * math.cos(a) - .1, .35 + .8 * r * math.sin(a), i / 210 * 1.0 * (1 - .5 * r / 1.15) * .72, q.uniform(-.5, .5), q.uniform(-.5, .5), q.uniform(0, 6), i / 210))

    def anim(t, lt, u):
        tk(t)
        s = math.sin(lt * (9 + 8 * u))
        bu(T, t, lt, b, -.05, .42, .55, look=(.5, .3), wide=.5 + .6 * u, brow=-.3, tilt=.10 * s, arms=(2.2 + .4 * s, 1.8 - .4 * s), blink=lt - 1.0)
        for e, p, dx, dy, r in LF:
            f = (lt * .9 + p) % 1
            e.location = (.72 - 1.9 * f + .5 * dx * f, .86 + .25 * dy * f, 1.55 + 1.0 * f * (1 - f) * 2.2 - 1.2 * f * f)
            e.rotation_euler = (PI / 2 + r * f, r * .6 * f, r * .3 * f)
            e.scale = (float(u > p * .35),) * 3 if u > p * .35 else (1e-4,) * 3
        for e, x, y, z0, a, c, r, p in HP:
            g = seg(u, .1 + .75 * p, .15 + .75 * p)
            e.location, e.rotation_euler = (x, y, z0 + .02 + (1 - g) * .8), (a, c, r + (1 - g) * 3)
            e.scale = (1. if g > 0 else 1e-4,) * 3
        cam((lerp(-1.1, .5, ease(u)), lerp(-2.7, -2.2, u), lerp(1.1, 1.65, u)), (.15, .5, 1.12), 26, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_glass(S, T):
    """A million and a half years ago, at least. An hour glass as high as a house in the night desert: the sand in it is of tiny stars; below, in the sand, layers with a shell, a tusk, a bone; Ziad at the foot, small, looks up."""
    M.air("night", 1.3)
    K.terrain("sa", R.mat("snd", (.30, .19, .07), .95, bump=.6, bscale=20, col2=(.22, .13, .05), cscale=1), (50, 40), 180, lambda x, y: .5 * K.fbm(x * .18, y * .18, 2, 4) * min(1, max(0, math.hypot(x, y) - 2) / 4), None).location = (0, 5, 0)
    y = 6.
    gl = K.pbr("hgl", (.82, 1, .82), .02, coat=1., alpha=.13)
    pr = [(1.15 * math.sqrt(max(0, 1 - ((q - .5) / .5) ** 6)) * abs(math.cos(PI * q)) ** .75 + .075, .35 + 4.4 * q) for q in np.linspace(0, 1, 70)]
    V.lathe("hg", pr, gl, None, n=90).location = (0, y, 0)
    for zz in (.20, 4.90):
        V.lathe("hg", [(0, -.14), (1.30, -.14), (1.38, 0), (1.30, .14), (0, .14)], M.WOOD(), None, n=80).location = (0, y, zz)
    for i in range(3):
        a = 2 * PI * i / 3 + .55
        V.lathe("hg", [(.07, .3), (.11, .7), (.06, 1.6), (.13, 2.55), (.06, 3.5), (.11, 4.4), (.07, 4.8)], M.BRASS(), None, n=30).location = (1.24 * math.cos(a), y + 1.24 * math.sin(a), 0)
    gm = K.pbr("gsa", (.85, .42, .05), .6, bump=1., bscale=60, emit=(1, .36, .02), es=.18)
    UP = V.lathe("us", [(0, 2.62), (.10, 2.62), (.55, 3.1), (.92, 3.7), (0, 3.62)], gm, None, n=70)
    LO = V.lathe("ls", [(1.02, .40), (1.05, .9), (.45, 1.35), (0, 1.62)], gm, None, n=70)
    UP.location = LO.location = (0, y, 0)
    ST = W.Dots(260, (1, .55, .10), 1.5, "st")
    A = np.random.default_rng(3).random((260, 4))
    K.light("POINT", (0, y - .3, 3.1), 60, (1, .60, .18), .3).visible_glossy = False
    z = M.ziad((-1.75, y - 1.5, 0), .75)
    K.light("AREA", (-4, 0, 4), 520, (1, .76, .40), 2, (-.6, y, 1.8)).visible_glossy = False
    K.light("AREA", (4, 1, 4), 260, (.40, 1, .66), 2, (0, y, 2)).visible_glossy = False
    b = M.burghi()

    def anim(t, lt, u):
        f = (lt * .9 + A[:, 0]) % 1
        an = 2 * PI * A[:, 1]
        r = .035 + .05 * f * A[:, 2]
        ST.set(np.column_stack([r * np.cos(an), y + r * np.sin(an), 2.62 - 1.1 * f ** 1.5]), .012 + .012 * A[:, 3])
        LO.scale.z = 1 + .03 * u
        zi(T, t, z, (.26, -.42, 1.25, -1.4, .3), None, 1., brows=.4, yaw=.25, pitch=-.24, blink=lt - 2.)
        bu(T, t, lt, b, 1.75, y - 1.4, -.55, look=(-.5, .9), wide=1., brow=-.6, nod=-.18, arms=(1., 1.2), blink=lt - 1.5)
        g = ease(u)
        cam((lerp(-2.8, 1.8, g), lerp(-1.4, -1.9, u), lerp(.6, 2.1, g)), (0, y, lerp(3.1, 2.15, g)), 24, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_cradle(S, T):
    """Before any human like us was born! A warm plain under a big sun; an empty hammock between two flat trees sways, on it a wooden sign with a question mark; Burghi looks in, lifts the blanket: nobody; a small elephant with long tusks passes behind."""
    M.air("eve", 1.35)
    K.terrain("gr", R.mat("gra", (.46, .29, .05), .95, bump=1., bscale=30, col2=(.30, .24, .05), cscale=2.5), (60, 50), 160, lambda x, y: .25 * K.fbm(x * .2, y * .2, 5, 4), None).location = (0, 12, -.05)
    K.prim("uv_sphere", "su", K.pbr("sun", (1, .5, .08), 1., emit=(1, .40, .04), es=1.5), None, loc=(5, 60, 8), radius=6.5, segments=60, ring_count=36)
    lf = R.mat("aca", (.06, .20, .04), .95, bump=1.2, bscale=14, col2=(.12, .28, .05), cscale=3)
    for x, y0, s in ((-1.55, 2.6, 1.), (1.55, 2.7, 1.1), (-7, 16, 1.6), (8, 20, 1.9), (3.4, 24, 1.8)):
        K.tube("tr", [(x, y0, -.1), (x + .10 * s, y0, 1.1 * s), (x - .05 * s, y0, 2.2 * s)], .10 * s, M.WOOD(), None, [1.4, 1, .8])
        for i in range(5):
            q = random.Random(i + int(x * 10))
            a = q.uniform(0, 6.3)
            K.tube("tr", [(x, y0, 1.9 * s), (x + .7 * s * math.cos(a), y0 + .7 * s * math.sin(a), 2.55 * s)], .04 * s, M.WOOD())
            o = M.chunk(None, .75 * s, i + int(x * 10) % 9, lf, .5, 4)
            o.location, o.scale = (x + .6 * s * math.cos(a), y0 + .6 * s * math.sin(a), 2.65 * s), (1.1, 1.1, .32)
    n, m = 40, 12
    HK = K.mesh("hk", [(0, 0, 0)] * (n * m), [(j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i) for j in range(n - 1) for i in range(m - 1)], R.mat("hmk", (.50, .10, .015), .95, bump=.8, bscale=30, col2=(.62, .34, .06), cscale=2.2), None)
    HK.modifiers.new("t", "SOLIDIFY").thickness = .02
    BL = K.mesh("bl", [(0, 0, 0)] * 144, [(j * 12 + i, j * 12 + i + 1, (j + 1) * 12 + i + 1, (j + 1) * 12 + i) for j in range(11) for i in range(11)], R.mat("blk", (.04, .28, .16), .95, bump=.8, bscale=30), None)
    BL.modifiers.new("t", "SOLIDIFY").thickness = .02
    b = M.burghi()
    EL = K.empty("el", (0, 0, 0))
    em = R.mat("elm", (.20, .13, .075), .9, bump=1., bscale=9, col2=(.14, .09, .05), cscale=2)
    K.prim("ico_sphere", "el", em, EL, loc=(0, 0, 1.25), scale=(.95, .62, .72), subdivisions=5)
    K.prim("ico_sphere", "el", em, EL, loc=(-.95, 0, 1.65), scale=(.46, .42, .50), subdivisions=5)
    TK = K.tube("el", [(-1.28, 0, 1.55), (-1.55, 0, 1.0), (-1.58, 0, .45), (-1.75, 0, .22)], .13, em, EL, [1.3, 1, .7, .55])
    LE = []
    for x in (-.55, .55):
        for yy in (-.30, .30):
            e = K.empty("le", (x, yy, 1.0), EL)
            K.tube("el", [(0, 0, .1), (0, 0, -.5), (0, 0, -.98)], .19, em, e, [1.2, .95, 1.05])
            LE.append((e, (x > 0) ^ (yy > 0)))
    for s in (-1, 1):
        K.tube("tu", [(-1.18, s * .20, 1.40), (-1.65, s * .30, 1.05), (-2.15, s * .28, 1.12), (-2.45, s * .20, 1.45)], .055, M.CREAM(), EL, [1.3, 1.1, .8, .2])
        o = K.prim("uv_sphere", "el", em, EL, loc=(-.72, s * .42, 1.72), rot=(0, 0, s * .4), scale=(.34, .05, .42), segments=36, ring_count=20)
        K.prim("uv_sphere", "ey", M.CREAM(), EL, loc=(-1.24, s * .27, 1.80), radius=.065, segments=22, ring_count=14)
        K.prim("uv_sphere", "ey", M.BLACK(), EL, loc=(-1.285, s * .295, 1.80), radius=.032, segments=18, ring_count=12)
    M.key(1.2, (0, 2.0, 1.1))

    def anim(t, lt, u):
        sw = .22 * math.sin(lt * 1.9)
        v = []
        for j in range(n):
            q = j / (n - 1)
            w = .42 * math.sin(PI * q) ** .6 + .02
            c = 1.45 - .75 * math.sin(PI * q) ** 1.2
            for i in range(m):
                a = -1 + 2 * i / (m - 1)
                v.append((-1.5 + 3.0 * q, 2.62 + w * a + sw * math.sin(PI * q), c + .30 * a * a * math.sin(PI * q) + .02 * math.sin(a * 9)))
        HK.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        HK.data.update()
        k = ease(seg(u, .30, .48))
        v = []
        for j in range(12):
            for i in range(12):
                p, q = i / 11, j / 11
                v.append((-.05 + .55 * p - .35 * k * (1 - q), 2.62 + sw - .32 + .64 * q * (1 - .6 * k), .86 + .10 * math.sin(p * 7) * .3 + .30 * abs(q - .5) ** 2 * 4 * .25 + k * (.75 * (1 - q) + .06 * math.sin(p * 9 + lt * 6))))
        BL.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        BL.data.update()
        bu(T, t, lt, b, -.55, 1.75, 2.35 - 2.1 * ease(seg(u, .62, .78)), look=(.2, -.5 + .5 * (u > .7)), wide=.9, brow=-.6, nod=.20 * (u < .6), arms=(1.4 + .6 * k, 1.1), blink=lt - 1.2)
        EL.location, EL.rotation_euler = (lerp(6.5, -3.6, u), 8.5, .04 * abs(math.sin(lt * 3))), (0, .03 * math.sin(lt * 3), 0)
        for e, d in LE:
            e.rotation_euler.y = .32 * math.sin(lt * 3.2 + d * PI)
        cam((lerp(1.6, -.2, ease(u)), lerp(-1.9, -1.4, u), lerp(1.8, 1.35, u)), (.0, 2.6, 1.22), 24, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_noair(S, T):
    """Since that time there is no sun here, and no air. In the dark sea: Ziad's hand turns the lantern down; the light shrinks over the black water, the ice cones go out one by one until only two pairs of eyes and a red glow are left."""
    black_sea()
    B = Boat()
    b = M.burghi()
    z = M.ziad((0, 0, 0), .25)
    f1 = K.light("AREA", (-2.4, .5, 1.8), 60, (.35, 1, .62), 1.5, (0, 4, .9))
    f1.visible_glossy = False
    f2 = K.light("AREA", (2.2, 1.0, 1.6), 26, (1, .60, .25), 1., (0, 4, 1.1))
    f2.visible_glossy = False

    def anim(t, lt, u):
        y = 4.2
        B.E.location = (0, y, .06)
        k = 1 - .93 * ease(seg(u, .10, .80))
        B.tick(lt, k * (1 + .06 * math.sin(lt * 17)))
        f1.data.energy = 60 * (.12 + .88 * k)
        crew(T, t, lt, b, z, y, .10, lb=(.7 * math.sin(lt * 1.6), .3), wb=.6 + .6 * (1 - k), bb=-.9)
        zi(T, t, z, (.12, -.46, 1.02, -1.4, .3), None, 1., brows=.1, yaw=.1, pitch=.05, blink=lt - 2.4)
        cam((lerp(-1.6, .7, ease(u)), lerp(.1, .7, u), lerp(1.25, .95, u)), (0, y - .3, lerp(1.05, 1.10, u)), 24, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_hug(S, T):
    """Poor thing. It spent a million years in the dark... alone. The drop from the cell sits on the edge of the dinghy; Burghi takes it in his arm and gives it his cap; one small lamp."""
    black_sea()
    B = Boat()
    b = M.burghi(cap=False)
    WD, lw = drop("wd", (.03, .46, .34))
    WD.scale = (.82,) * 3
    CP = V.lathe("cp", [(.20, .0), (.21, .03), (.20, .10), (.23, .13), (.20, .21), (0, .235)], M.CREAM(), WD, n=50)
    CP.location = (0, .0, .52)
    CP.scale = (1., 1., 1.)
    K.light("AREA", (-2.0, 1.4, 2.0), 46, (.35, 1, .62), 1.5, (.1, 4, .9)).visible_glossy = False
    K.light("AREA", (1.8, 1.4, 1.7), 60, (1, .66, .30), 1., (.1, 4, .9)).visible_glossy = False

    def anim(t, lt, u):
        y = 4.2
        s = math.sin(lt * 1.7)
        B.E.location = (0, y, .06)
        B.rz = -.9
        B.tick(lt, .5)
        k = ease(seg(u, .15, .40))
        bu(T, t, lt, b, -.24, y, .20, z=.04 + .02 * s, look=(.8, -.4), wide=.4, brow=-1., tilt=.16 * k, yaw=.2 * k, arms=(1.45, .9), blink=lt - 1.8)
        o = bpy.data.objects["b_arm.1"]
        o.rotation_euler.y = -.25 + .5 * k
        WD.location, WD.rotation_euler = (lerp(.52, .34, k), y - .12, .26 + .02 * s), (0, -.16 * k + .03 * s, -.25)
        lw(-.5 * k, -.4 + .9 * k, 0)
        cam((lerp(.9, -.3, ease(u)), lerp(1.4, 2.0, u), lerp(1.3, .95, u)), (.06, y, .92), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_windows(S, T):
    """Who told you that it is alone? Black; Ziad turns away from us; far behind on the black water one warm window lights up; then a second; seventeen little lights and their long mirror images; the camera glides over the two and out to them."""
    black_sea()
    B = Boat()
    b = M.burghi()
    z = M.ziad((0, 0, 0), .2)
    te = T.we(10)
    WM = []
    HS = []
    for i in range(17):
        q = random.Random(i + 3)
        x, y = -7.5 + 15 * ((i * 7) % 17) / 16 + q.uniform(-.3, .3), 16 + 7 * q.random() + 2 * math.sin(i)
        h = q.uniform(.7, 1.3)
        V.lathe("ho", [(.62, 0), (.66, h * .5), (.52, h), (0, h * 1.35)], M.DEEP(), None, n=12).location = (x, y, 0)
        m = K.pbr("wn%d" % i, (.35, .16, .03), .5, emit=(1, .42, .06), es=0.)
        K.prim("cube", "wi", m, None, loc=(x, y - .64, h * .5), scale=(.17, .03, .20), size=2, bevel=.02)
        K.prim("cube", "wi", M.WOOD(), None, loc=(x, y - .675, h * .5), scale=(.015, .01, .20), size=2)
        l = K.light("POINT", (x, y - 1.1, h * .5), 0, (1, .56, .16), .2)
        l.visible_glossy = False
        HS.append((m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], l))
    f1 = K.light("AREA", (-2.4, .5, 1.8), 16, (.35, 1, .62), 1.5, (0, 4, .9))
    f1.visible_glossy = False
    R_ = K.light("AREA", (0, 9, 2.), 0, (1, .60, .22), 3, (0, 4, 1.))
    R_.visible_glossy = False

    def anim(t, lt, u):
        y = 4.2
        B.E.location = (0, y, .06)
        B.tick(lt, .10)
        n = 0
        for i, (e, l) in enumerate(HS):
            t1 = te + (.15 if i == 0 else .75 + .13 * i)
            g = seg(t, t1, t1 + .12) * (1 - .6 * (t1 + .10 < t < t1 + .18))
            e.default_value, l.data.energy = 2.6 * g, 45 * g
            n += g
        R_.data.energy = 9 * n
        crew(T, t, lt, b, z, y, .10, rb=lerp(.3, 2.6, ease(seg(t, te + .3, te + .8))), lb=(.4, .3), wb=1.2)
        z.rotation_euler.z = lerp(.2, 2.7, ease(seg(t, te - .5, te + .4)))
        zi(T, t, z, None, (-.25, -.40, lerp(1.0, 1.35, seg(t, te, te + .6)), -1.4, .3), 1., brows=.6, yaw=.1, blink=lt - 1.0)
        k = ease(seg(t, te + .3, te + 3.4))
        cam((lerp(-1.1, 1.15, k), lerp(.9, 2.0, k), lerp(1.2, 1.75, k)), (lerp(0, .5, k), lerp(4.2, 14, k), lerp(1.05, .95, k)), lerp(24, 25, k), roll=lerp(.05, -.03, k))
        return {}
    return anim
