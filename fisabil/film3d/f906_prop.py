"""FILM 9, scene 6: the propeller. 1952: water on the mud, a red aeroplane, full throttle; and a stone that has tea.

Lines: 0 Z then a stronger wind, much stronger | 1 B and where do we get one? | 2 Z 1952: the propeller of an aeroplane! | 3 B this is mad! where do I sit? | 4 Z they wet the mud, then started the engine | 5 B three, two, one | (storm) | 6 B how is the stone?! | 7 Z having tea! | 8 Z they had no clear answer | 9 Z then they calculated: a hurricane, and more! | 10 B who pushes what is heavier than the hurricane?
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import nerves as W
    import numpy as np
    import race as R
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from mathutils import Matrix, Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_blow",)
SOURCES = [(2, 2, "Smithsonian Magazine"), (4, 4, "Smithsonian Magazine"), (8, 8, "Smithsonian Magazine"), (9, 9, "PLOS ONE 2014")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_strong)), dict(t0=w(1) - .3, f=live(s_where)), dict(t0=w(2) - .3, f=live(s_plane)), dict(t0=w(3) - .3, f=live(s_seat)), dict(t0=w(4) - .3, f=live(s_wet)), dict(t0=w(5) - .3, f=live(s_count)),
            dict(t0=T.we(5) + .1, f=live(s_blow)), dict(t0=w(6) - .3, f=live(s_flag)), dict(t0=w(7) - .3, f=live(s_tea)), dict(t0=w(8) - .3, f=live(s_unclear)), dict(t0=w(9) - .3, f=live(s_dial)), dict(t0=w(10) - .3, f=live(s_who))]


def prop(par, r=.9, n=3, col=(.42, .17, .05)):
    """A propeller in the x-z plane, turns about y. Returns (root, blur disc)."""
    P = K.empty("pr", (0, 0, 0), par)
    wd, go = K.pbr("prw%.2f" % col[0], col, .3, coat=.8, bump=.1, bscale=9), K.pbr("gol", (1, .66, .22), .22, 1.)
    for i in range(n):
        B = K.empty("bl", (0, 0, 0), P)
        B.rotation_euler.y = 2 * PI * i / n
        v, m = [], 14
        for j in range(m):
            s = j / (m - 1)
            w, tw = r * (.075 + .075 * math.sin(PI * min(1, s * 1.05)) ** .8), .9 * (1 - s) + .15
            for q in (-1, 1):
                v.append((q * w * math.cos(tw), q * w * math.sin(tw), .06 + (r - .06) * s))
        o = K.mesh("bl", v, [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(m - 1)], wd, B)
        o.modifiers.new("t", "SOLIDIFY").thickness = .035 * r
        K.prim("cube", "bl", go, B, loc=(0, 0, r * .96), rot=(0, 0, .15), scale=(.085 * r, .026 * r, .045 * r), size=2, bevel=.006)
    K.prim("uv_sphere", "pr", go, P, loc=(0, -.04 * r, 0), scale=(.13 * r, .19 * r, .13 * r), segments=36, ring_count=24)
    D = K.prim("cylinder", "pd", K.pbr("pbd", (1, .74, .40), .5, alpha=.16), par, rot=(PI / 2, 0, 0), radius=r, depth=.01, vertices=80)
    D.visible_shadow = False
    return P, D


def spin(PD, a, blur):
    P, D = PD
    P.rotation_euler.y = a
    for o in P.children_recursive:
        if o.name.startswith("bl") and o.type == "MESH":
            o.hide_render = blur > .75
    D.hide_render = blur < .3


def plane(par=None, s=1.):
    """A red biplane, nose to -y, on two wheels. Origin on the ground under the wheels. Returns (root, propeller pair)."""
    E = K.empty("pln", (0, 0, 0), par)
    E.scale = (s,) * 3
    rd, cr, bk, st = K.pbr("pln", (.74, .035, .012), .28, coat=.9), K.pbr("plc", (1, .74, .36), .4, coat=.4), K.pbr("5k", (.012, .012, .02), .3, coat=.6), K.pbr("5s", (.75, .78, .80), .15, 1.)
    F = K.empty("fus", (0, 0, 1.05), E)
    F.rotation_euler.x = .10
    b = V.lathe("pl", [(0, -1.0), (.20, -.99), (.32, -.90), (.37, -.60), (.38, -.1), (.33, .6), (.22, 1.4), (.10, 2.1), (0, 2.2)], rd, F, n=60)
    b.rotation_euler.x = -PI / 2
    K.prim("torus", "pl", st, F, loc=(0, -.93, 0), rot=(PI / 2, 0, 0), major_radius=.27, minor_radius=.05, major_segments=50)
    for i in range(7):
        a = 2 * PI * i / 7
        K.prim("cylinder", "pl", st, F, loc=(.33 * math.cos(a), -.80, .33 * math.sin(a)), rot=(0, -a + PI / 2, 0), radius=.055, depth=.14, vertices=20)
    for z_, y in ((-.18, -.30), (.72, -.48)):                                            # two wings
        w = K.prim("cube", "pl", rd, F, loc=(0, y, z_), scale=(2.05, .34, .030), size=2, bevel=.028)
        for x in (-1.45, 1.45):
            K.prim("cylinder", "pl", cr, F, loc=(x, y, z_ + .033), radius=.24, depth=.004, vertices=50)
        for x in (-2.0, 2.0):
            K.prim("cube", "pl", cr, F, loc=(x * .985, y, z_), scale=(.10, .345, .032), size=2, bevel=.02)
    for x in (-1.55, -.95, .95, 1.55):
        for q in (-.18, .18):
            K.tube("pl", [(x, -.30 + q, -.16), (x, -.48 + q, .70)], .020, cr, F)
    for x in (-.24, .24):
        K.tube("pl", [(x, -.50, .28), (x * 1.3, -.50, .70)], .018, st, F)
    for x0, x1 in ((-1.55, -.95), (.95, 1.55)):
        K.tube("pl", [(x0, -.30, -.16), (x1, -.48, .70)], .006, st, F)
        K.tube("pl", [(x1, -.30, -.16), (x0, -.48, .70)], .006, st, F)
    K.prim("torus", "pl", bk, F, loc=(0, .30, .33), scale=(1, 1.25, 1), major_radius=.19, minor_radius=.035, major_segments=44)
    K.prim("cube", "pl", rd, F, loc=(0, 1.95, .02), scale=(.62, .20, .018), size=2, bevel=.015)
    K.prim("cube", "pl", rd, F, loc=(0, 2.0, .32), scale=(.018, .20, .30), size=2, bevel=.015)
    for x in (-.45, .45):
        K.tube("pl", [(x * .4, -.40, .75), (x, -.45, .25)], .028, st, E)
        K.prim("torus", "pl", bk, E, loc=(x * 1.12, -.45, .23), rot=(0, PI / 2, 0), major_radius=.165, minor_radius=.062, major_segments=40)
        K.prim("cylinder", "pl", cr, E, loc=(x * 1.12, -.45, .23), rot=(0, PI / 2, 0), radius=.10, depth=.09, vertices=30)
    N = K.empty("nose", (0, -1.08, 0), F)
    return E, prop(N, .92, 2)


def goggles(b, lift=0.):
    """Flying goggles for Burghi, and a long scarf. Returns the scarf mover."""
    H = bpy.data.objects["b_head"]
    lt = K.pbr("ggl", (.32, .12, .04), .5, coat=.3)
    G = K.empty("gg", (0, 0, lift), H)
    for s in (-1, 1):
        K.prim("torus", "gg", K.pbr("gol", (1, .66, .22), .22, 1.), G, loc=(s * .115, -.285, .27), rot=(PI / 2, 0, 0), scale=(1, 1.1, 1), major_radius=.112, minor_radius=.017, major_segments=44)
    K.tube("gg", [(.225, -.26, .27), (.32, -.05, .27), (.20, .24, .27), (-.20, .24, .27), (-.32, -.05, .27), (-.225, -.26, .27)], .022, lt, G)
    B = bpy.data.objects["b_body"]
    m = K.pbr("scf", (1, .56, .04), .8, bump=.4, bscale=60)
    K.prim("torus", "sc", m, B, loc=(0, 0, .505), scale=(1, 1, .8), major_radius=.105, minor_radius=.052, major_segments=40)
    n = 18
    o = K.mesh("scf", [(0, 0, 0)] * (2 * n), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], m, None)
    o.modifiers.new("t", "SOLIDIFY").thickness = .018

    def move(t, d=(0, 1, .1), k=1., L=1.1):
        bpy.context.view_layer.update()
        p = B.matrix_world @ Vector((.05, .08, .50))
        d = Vector(d).normalized()
        c = []
        for i in range(n):
            s = i / (n - 1)
            q = p + d * L * s * k + Vector((0, 0, -L * s * (1 - k)))
            w = .10 * s * math.sin(s * 9 - t * 17 * (.3 + .7 * k))
            q += Vector((.5 * w, 0, w))
            c += [q + Vector((0, 0, .065)), q - Vector((0, 0, .065))]
        o.data.vertices.foreach_set("co", np.array([x[:] for x in c], np.float32).ravel())
        o.data.update()
    return move


class Gust:
    """Long threads of wind and flying grains along +y or any direction."""

    def __init__(self, n=900, seed=1, side=False, box=((-3, 3), (-5, 6), (.02, 2.6)), col=(.80, .42, .12)):
        q, self.side = random.Random(seed), side
        self.A = np.array([(q.uniform(*box[0]), q.random(), q.uniform(*box[2]) ** 1.3 * .5, q.choice((.005, .008, .012, .018)), q.uniform(.7, 1.3), q.uniform(0, 6)) for _ in range(n)])
        self.D, self.y = W.Dots(n, col, .03, "gu"), box[1]
        m = K.pbr("gst0", (1, .86, .62), .6, alpha=.30, emit=(1, .75, .42), es=.2)
        self.L = [(K.tube("gs", [(0, .32 * j, 0) for j in range(8)], .008, m, None, [.1, 1, 1, .1]), q.uniform(-2.4, 2.4), q.uniform(.3, 2.4), q.random(), q.uniform(.7, 1.2)) for _ in range(16)]

    def move(self, t, k=1., d=1.):
        a = self.A
        s = (a[:, 1] + t * 1.1 * a[:, 4]) % 1
        y = self.y[0] + (self.y[1] - self.y[0]) * (s if d > 0 else 1 - s)
        z = a[:, 2] + .07 * np.sin(t * 9 + a[:, 5])
        x = a[:, 0] * (1 + .05 * (y + 3)) + .06 * np.sin(t * 7 + a[:, 5])
        near = x > 1.1 if self.side else y < -1.1                                    # nothing big in front of the lens
        self.D.set(np.stack([x, y, np.abs(z)], 1), np.where(near, .0001, a[:, 3] * k + .0001))
        for o, x, z_, p, v in self.L:
            s = (p + t * 1.4 * v) % 1
            y = self.y[0] + (self.y[1] - self.y[0]) * (s if d > 0 else 1 - s)
            o.location = (x, y, z_)
            for j, c in enumerate(o.data.splines[0].bezier_points):
                c.co.z = .05 * math.sin(j * .9 + t * 8 + p * 9)
            o.hide_render = k < .3 or y < -2.4


def s_strong(S, T):
    """Then a stronger wind. Much stronger. A paper fan, a desk fan, a kitchen hood; the head band of Lightning trembles by a millimetre."""
    R.lake("dusk", seed=60)
    ST = R.bolt(.30)
    ST.location, ST.rotation_euler.z = (.95, -.15, 0), -.2
    FN = K.empty("fn", (-.35, -.05, 0))                                                    # a table fan on a crate
    K.prim("cube", "fn", K.pbr("dwd", (.42, .17, .05), .45, coat=.4), FN, loc=(0, 0, .20), scale=(.24, .22, .20), size=2, bevel=.015)
    K.prim("cylinder", "fn", K.pbr("fng", (.02, .32, .26), .3, coat=.8), FN, loc=(0, 0, .43), radius=.15, depth=.05, vertices=50, bevel=.015)
    K.tube("fn", [(0, 0, .43), (0, .03, .62), (0, 0, .78)], .028, K.pbr("fng", (.02, .32, .26), .3, coat=.8), FN)
    HD = K.empty("fh", (0, 0, .80), FN)
    HD.rotation_euler.z = 1.25
    PR = prop(HD, .22, 4, (1, .56, .05))
    PR[0].location.y = PR[1].location.y = -.10
    st = K.pbr("5s", (.75, .78, .80), .15, 1.)
    for r in (.08, .16, .245):
        K.prim("torus", "fn", st, HD, loc=(0, -.17, 0), rot=(PI / 2, 0, 0), major_radius=r, minor_radius=.005, major_segments=60)
    for i in range(12):
        a = 2 * PI * i / 12
        K.tube("fn", [(0, -.18, 0), (.17 * math.cos(a), -.175, .17 * math.sin(a)), (.25 * math.cos(a), -.10, .25 * math.sin(a)), (.17 * math.cos(a), .01, .17 * math.sin(a))], .004, st, HD)
    z = R.ziad((-1.25, .55, 0), .55)
    b = R.burghi()
    PF = K.empty("pf", (0, 0, 0))                                                         # a paper fan
    for i in range(12):
        a = -1.1 + 2.2 * i / 12
        E = K.empty("pf", (0, 0, 0), PF)
        E.rotation_euler.y = a + .09
        K.mesh("pf", [(-.004, 0, .06), (.004, 0, .06), (.034, -.012 * (-1) ** i, .30), (-.034, .012 * (-1) ** i, .30)], [(0, 1, 2, 3)], K.pbr("pfn%d" % (i % 2), ((1, .62, .10), R.RED)[i % 2], .6), E, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .004

    def anim(t, lt, u):
        spin(PR, lt * 9 + 5 * lt * lt, seg(lt, 1.0, 1.4))
        place(b, 1.65, .40, 0, -.75)
        w = math.sin(lt * 14)
        C.act(t, 0, look=(-.7, -.4), wide=.3, brow=-.3, yaw=-.15, nod=.08, arms=(1.35 + .16 * w, .6), blink=lt - 1.3)
        bpy.context.view_layer.update()
        PF.location = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((0, -.03, -.02))
        PF.rotation_euler = (.3 * w - .5, -.7, -.6)
        hands(z, HANG, ((.44, -.44, 1.08, .1, .9), (-.30, -.36, 1.12, .1, .8)), ease(seg(lt, .2, .6)))
        K.face(z, brows=.5, lids=.2, jaw=T.amp(t, "Z"), yaw=lerp(.45, .30, u), blink=lt - 1.5)
        S3.wear(z)
        cam((lerp(1.6, -.1, ease(u)), lerp(-3.1, -3.9, u), lerp(.5, 1.15, u)), (lerp(.25, .15, u), .15, lerp(.75, .90, u)), 26, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_where(S, T):
    """And where do we get one? He lets go of a balloon. It goes round his head, round the stone, makes a rude noise and lies down."""
    R.lake("dusk", seed=61)
    ST = R.bolt(.30)
    ST.location, ST.rotation_euler.z = (.80, .0, 0), -.2
    b = R.burghi()
    BL = K.empty("bl", (0, 0, 0))
    m = K.pbr("blr", R.RED, .12, coat=1., sss=.3)
    B0 = K.prim("uv_sphere", "ba", m, BL, scale=(.20, .20, .25), segments=48, ring_count=32)
    K.prim("cone", "ba", m, BL, loc=(0, 0, -.27), radius1=.035, radius2=.012, depth=.05, vertices=20)

    def anim(t, lt, u):
        place(b, -.35, -.05, 0, .30)
        k = seg(lt, .75, 2.3)
        C.act(t, T.amp(t, "B"), look=(.7 * math.sin(lt * 5) * (k > 0) + .3 * (k <= 0), .4), wide=.6, brow=lerp(.6, -.6, k), yaw=.3 * math.sin(lt * 4) * (0 < k < 1), arms=(.6, 1.45), blink=lt - .5)
        bpy.context.view_layer.update()
        p0 = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((.02, -.06, .28))
        a = lt * 8.5
        p = Vector((.15 + 1.05 * math.cos(a) * (1 - .4 * k), .1 + .6 * math.sin(a), 1.45 + .35 * math.sin(lt * 6)))
        q = ease(seg(lt, .75, .95))
        BL.location = p0.lerp(p, q) if k < 1 else Vector((.35, -.55, .05))
        BL.rotation_euler = (1.5 * q, a * q, a * q) if k < 1 else (PI / 2, 0, 1)
        s = lerp(1, .35, k)
        BL.scale = (s, s, s * (1 + .15 * math.sin(lt * 40) * (0 < k < 1)))
        cam((lerp(-1.0, .5, ease(u)), lerp(-3.0, -3.4, u), lerp(.7, 1.05, u)), (lerp(.05, .15, u), .1, lerp(.98, 1.0, u)), 26, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_plane(S, T):
    """1952: the propeller of an aeroplane! Out of a cloud of dust rolls a red biplane with a grin of chrome, wings wider than the picture."""
    R.lake("noon", seed=62, sunx=-6)
    E, PR = plane()
    D = R.Dust(34, seed=9, size=.20)
    z = R.ziad((-1.95, -.55, 0), .75)
    tw = [R.Flag((x, 3.4, 0), 1.6, 1.1, R.RED, x) for x in (-3.3, 3.3)]

    def anim(t, lt, u):
        k = ease(seg(lt, .0, 2.2))
        E.location = (.35, lerp(7.5, 1.35, k), .02 * abs(math.sin(lt * 17)) * (1 - k))
        E.rotation_euler = (0, .02 * math.sin(lt * 13) * (1 - .6 * k), .12)
        spin(PR, lt * 41, 1)
        PR[1].rotation_euler.y = lt * 33
        D.move(t, (.35, E.location.y - .3), (.2, 1.6), 1, 1.2)
        for f in tw:
            f.move(t, 1.6)
        hands(z, HANG, ((.42, -.44, 1.26, .0, 1.), (-.40, -.38, 1.20, .0, .9)), ease(seg(lt, .8, 1.3)))
        K.face(z, brows=.8, lids=.05, jaw=T.amp(t, "Z"), yaw=lerp(.0, .5, seg(lt, 1.0, 1.7)), blink=lt - 2.4)
        S3.wear(z)
        cam((lerp(-1.4, .5, ease(u)), lerp(-3.2, -4.3, u), lerp(.40, .95, u)), (lerp(.0, -.10, u), 1., lerp(1.05, 1.15, u)), 24, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_seat(S, T):
    """This is mad! Where do I sit? He already sits. Goggles, scarf, thumbs up; on the upper wing."""
    R.lake("noon", seed=63, sunx=-6)
    E, PR = plane()
    E.location, E.rotation_euler.z = (0, .9, 0), .30
    b = R.burghi(cap=False)
    sc = goggles(b)

    def anim(t, lt, u):
        spin(PR, .4 + .1 * lt, 0)
        j = ease(seg(lt, 1.0, 1.35))
        h = .35 * math.sin(PI * seg(lt, 1.0, 1.35))
        place(b, lerp(-1.35, -.02, j), lerp(-.55, .52, j), lerp(0, 1.86, j) + h + .02 * abs(math.sin(lt * 9)), .1)
        C.act(t, T.amp(t, "B"), look=(.6 * math.sin(lt * 4), .5 * (1 - j)), wide=.8, brow=.8, yaw=.15, arms=(2.2 + .3 * math.sin(lt * 10), 1.9), blink=lt - .7)
        sc(t, (1, .5, .15), .85)
        cam((lerp(-1.8, .8, ease(u)), lerp(-3.4, -3.9, u), lerp(.7, 1.9, u)), (lerp(-.35, .05, ease(u)), .5, lerp(1.1, 1.85, ease(u))), 24, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_wet(S, T):
    """They wet the mud. Then they started the engine. Water from a hose lies round the stone like a mirror; behind it the propeller jerks, coughs, and is suddenly a disc."""
    R.lake("dusk", seed=64)
    n = 70
    PD = K.mesh("pd", [(0, 0, .008)] + [((1 + .12 * math.sin(3 * a) + .06 * math.sin(7 * a)) * math.cos(a), (1 + .12 * math.sin(3 * a) + .06 * math.sin(7 * a)) * .62 * math.sin(a), .008) for a in np.linspace(0, 2 * PI, n, endpoint=False)], [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)], K.pbr("wtp", (.18, .10, .05), .03, coat=1.), None, smooth=False)
    ST = R.bolt(.30)
    ST.location, ST.rotation_euler.z = (.25, -.55, 0), -.1
    PD.location = (.25, -.55, 0)
    E, PR = plane()
    E.location, E.rotation_euler.z = (1.05, 2.3, 0), -.30
    z = R.ziad((-1.05, .10, 0), .65)
    hs = K.pbr("hse", (.02, .30, .10), .4, coat=.5)
    HP = Vector((-.62, -.52, 1.02))
    K.tube("hs", [(-2.8, 1.8, .03), (-2.0, .2, .03), (-1.4, -.6, .06), (-.95, -.75, .55), HP], .026, hs)
    K.tube("hs", [HP - Vector((.10, -.02, .02)), HP + Vector((.10, 0, .02))], .034, K.pbr("gol", (1, .66, .22), .22, 1.))
    DR = W.Dots(300, (.55, .86, .90), .25, "wd")
    q = random.Random(4)
    A0 = np.array([(q.random(), q.gauss(0, .05), q.gauss(0, .05), q.uniform(.006, .018)) for _ in range(300)])
    d = T.w(5) - T.w(4)

    def anim(t, lt, u):
        k = ease(seg(lt, .1, 1.8))
        PD.scale = (.25 + .95 * k, .25 + .95 * k, 1)
        s = (A0[:, 0] + t * 1.5) % 1
        on = 1 - seg(lt, 1.7, 1.9)
        e = Vector((.15 + .4 * math.sin(lt * 3), -.60, .02))
        P = np.stack([HP.x + .1 + (e.x - HP.x) * s + A0[:, 1] * (1 + 3 * s), HP.y + (e.y - HP.y) * s + A0[:, 2] * (1 + 3 * s), HP.z + .9 * s - (HP.z + .9) * s * s], 1)
        DR.set(P, A0[:, 3] * on + .0001)
        a = d * .52
        v = max(0, lt - a)
        spin(PR, .5 * math.sin(v * 9) * (v < .5) + 40 * max(0, v - .5) ** 2, seg(v, .6, 1.1))
        hands(z, HANG, ((HP.x + 1.05 + .10, -.62, 1.02, .0, 1.2), (.02, -.50, .98, .0, 1.2)), ease(seg(lt, 0, .3)))
        K.face(z, brows=.4, lids=.18, jaw=T.amp(t, "Z"), yaw=lerp(.2, .62, seg(lt, a - .2, a + .3)), blink=lt - 1.3)
        S3.wear(z)
        cam((lerp(-1.2, .9, ease(u)), lerp(-3.4, -3.8, u), lerp(1.5, 1.0, u)), (lerp(-.15, .35, u), .3, lerp(.60, .95, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_count(S, T):
    """Three... two... one... An eye behind the goggles; the needle; the head band. Fingers in the air, one less every time."""
    R.lake("dusk", seed=65)
    b = R.burghi(cap=False)
    sc = goggles(b)
    ws = T.lines[5]["words"]
    N = [V.digits(R.ar(n), K.pbr("cnt", (1, .52, .02), .3, coat=.6, emit=(1, .35, .01), es=.4), 1.05, .10, .03, None, (0, 0, -9)) for n in (3, 2, 1)]
    ts = [w["t0"] - T.w(5) + .3 for w in ws[:3]]

    def anim(t, lt, u):
        place(b, -.30, 0, 0, .18)
        g = sum(lt > x for x in ts)
        C.act(t, T.amp(t, "B"), look=(.3, .1), wide=.4 + .2 * g, brow=.9 - .5 * g, yaw=.05 * math.sin(lt * 20), arms=(2.5 - .4 * g, .5), blink=lt - ts[0] - .3, shake=.25 * g)
        sc(t, (1, .6, .1), .35 + .25 * g, .9)
        for o, x, i in zip(N, ts, range(3)):
            v = lt - x
            e = ts[i + 1] if i < 2 else 99
            on = v > 0 and lt < e
            s = 1 + .9 * math.exp(-12 * max(0, v)) if on else .0001
            o.scale = (s,) * 3
            o.location = (.62, .15, 1.05) if on else (0, 0, -9)
            o.rotation_euler = (PI / 2, 0, .12 * math.sin(v * 5))
        cam((lerp(.8, .05, ease(u)), lerp(-2.9, -2.2, u), lerp(1.3, 1.15, u)), (lerp(.10, .08, u), 0, lerp(1.10, 1.16, u)), 27, roll=lerp(.05, -.09, u))
        return {}
    return anim


def s_blow(S, T):
    """Full throttle. The wind tears off cap, headset, eyebrows; the benches go, the lizards go, the flags go. Burghi flies flat like a flag from the pole. In the middle the stone waits, as one waits for a bus."""
    R.lake("noon", seed=66, sunx=-6)
    E, PR = plane(None, 1.0)
    E.location = (.15, 3.2, 0)
    G = Gust(1300, 3, box=((-3, 3), (-5, 5), (.02, 2.6)))
    ST = R.bolt(.34)
    ST.location = (.45, -.65, 0)
    PL = K.empty("po", (-1.05, .35, 0))
    K.tube("po", [(0, 0, 0), (0, 0, 1.0), (0, 0, 2.1)], .040, K.pbr("5s", (.75, .78, .80), .15, 1.), PL)
    b = R.burghi(cap=False)
    PV = K.empty("pv", (0, 0, 0))
    b.parent = PV
    q = random.Random(6)
    L = [(*R.lizard(R.Crowd.COL[i % 5], s=1.3), q.uniform(-1.8, 2.2), q.uniform(.6, 1.6), q.uniform(.5, 1.9), q.uniform(5, 9)) for i in range(5)]
    BN = K.prim("cube", "bn", K.pbr("bnc", (.30, .11, .03), .6, bump=.3, bscale=8), None, scale=(.8, .16, .03), size=2, bevel=.01)
    d = T.w(6) - .3 - T.we(5) - .1

    def anim(t, lt, u):
        spin(PR, lt * 47, 1)
        PR[1].rotation_euler.y = lt * 35
        E.rotation_euler.y = .012 * math.sin(lt * 47)
        k = seg(lt, .0, .35)
        G.move(t, k, -1)
        w = math.sin(lt * 15)
        PV.location = (-1.02, .22, 1.55 + .05 * w)
        PV.rotation_euler = (lerp(0, 1.40, k) + .08 * w, .10 * math.sin(lt * 11), .06 * w)
        place(b, .0, .0, -.95, .1)
        C.act(t, 0, look=(.2, .1), wide=1, brow=-1, yaw=.15 * w, arms=(2.95, 2.95), blink=9, shake=1)
        for o, H, AR, x, z_, t0, r in L:
            v = lt - t0
            o.location = (x, 2.6 - 5.2 * max(0, v), z_ + .4 * math.sin(max(0, v) * 4)) if v > 0 else (x, 2.6, -5)
            o.rotation_euler = (r * v, r * v * .5, 0)
        v = lt - 1.0
        BN.location, BN.rotation_euler = (1.6, 3 - 5.5 * max(0, v), 1.4 + .5 * max(0, v)) if v > 0 else (0, 0, -5), (6 * v, 2 * v, .4)
        s = .02 * math.sin(lt * 61)
        cam((lerp(1.6, .2, ease(u)) + s, lerp(-3.6, -4.2, u), lerp(.5, 1.0, u) + s), (lerp(.05, -.05, u), .2, lerp(.98, 1.08, u)), 24, roll=lerp(.10, -.06, u) + s)
        return {}
    return anim


def s_flag(S, T):
    """How is the stone?! he shouts, horizontally, with a scarf that is longer than he is."""
    R.lake("noon", seed=67, sunx=-6)
    G = Gust(1000, 5, True, ((-3.4, 3.4), (-5, 5), (.3, 3.0)))
    K.tube("po", [(1.05, .5, 0), (1.05, .5, 1.0), (1.05, .5, 2.4)], .045, K.pbr("5s", (.75, .78, .80), .15, 1.))
    b = R.burghi(cap=False)
    sc = goggles(b)
    PV = K.empty("pv", (0, 0, 0))
    b.parent = PV
    for o in [G.D.o] + [l[0] for l in G.L]:
        o.rotation_euler.z = -PI / 2

    def anim(t, lt, u):
        s = t * 1.0
        G.move(t, 1, -1)
        for o, x, z_, p, v in G.L:
            q = (p + t * 1.4 * v) % 1
            o.location = (3.5 - 7 * q, x * .8 + .6, z_)
            o.hide_render = False
        w = math.sin(lt * 15)
        PV.location = (.86, .40, 1.50 + .04 * w)
        PV.rotation_euler = (0, -1.30 + .10 * w, 0)
        place(b, 0, 0, -.92, .0)
        C.act(t, T.amp(t, "B"), look=(-.6, -.5), wide=1, brow=-.9, yaw=-.15, arms=(2.9, 2.9), blink=9, shake=1)
        for s_ in (-1, 1):
            bpy.data.objects["b_arm.%d" % s_].rotation_euler.y = s_ * -.25
        sc(t, (-1, 0, .05), 1., 1.7)
        cam((lerp(-1.1, .3, ease(u)), lerp(-3.1, -3.5, u), lerp(.8, 1.3, u)), (lerp(.1, .0, u), .4, lerp(1.40, 1.45, u)), 25, roll=lerp(-.10, .09, u) + .02 * math.sin(lt * 57))
        return {}
    return anim


def s_tea(S, T):
    """She is having tea. A tiny round table, a cup with steam that goes straight up, a slice of lemon. Outside the round parasol there is a storm."""
    R.lake("noon", seed=68, sunx=-6)
    G = Gust(900, 7, box=((-3.2, 3.2), (-5, 5), (.02, 2.4)))
    ST = R.bolt(.34)
    ST.location, ST.rotation_euler.z = (-.32, .0, 0), .15
    TB = K.empty("tb", (.42, -.08, 0))
    wd, cp, go = K.pbr("dwd", (.42, .17, .05), .45, coat=.4), K.pbr("cpc", (1, .82, .52), .2, coat=1.), K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("cylinder", "tb", wd, TB, loc=(0, 0, .30), radius=.24, depth=.022, vertices=60, bevel=.008)
    K.tube("tb", [(0, 0, 0), (0, 0, .3)], .018, wd, TB)
    K.prim("cylinder", "tb", wd, TB, loc=(0, 0, .01), radius=.13, depth=.02, vertices=40, bevel=.006)
    V.lathe("cp", [(0, .312), (.075, .314), (.098, .325), (.096, .330), (.07, .320), (0, .319)], cp, TB, n=50)
    V.lathe("cp", [(0, .322), (.030, .322), (.036, .334), (.058, .37), (.066, .405), (.061, .405), (.052, .37), (.03, .336), (0, .334)], cp, TB, n=50)
    K.prim("cylinder", "cp", K.pbr("tea", (.55, .14, .01), .05, coat=1.), TB, loc=(0, 0, .392), radius=.059, depth=.004, vertices=40)
    K.prim("torus", "cp", cp, TB, loc=(.078, 0, .37), rot=(PI / 2, 0, 0), major_radius=.021, minor_radius=.006, major_segments=24)
    K.prim("cylinder", "cp", K.pbr("lmn", (1, .72, .04), .4, coat=.4), TB, loc=(-.066, -.02, .405), rot=(PI / 2, .3, .3), radius=.032, depth=.007, vertices=30)
    K.prim("cube", "cp", K.pbr("bsk", (.72, .36, .10), .8, bump=.5, bscale=40), TB, loc=(.02, -.115, .335), rot=(0, 0, .4), scale=(.035, .020, .010), size=2, bevel=.004)
    STM = [K.prim("uv_sphere", "sm", K.pbr("stm", (1, .92, .80), 1., alpha=.22), None, segments=16, ring_count=10) for _ in range(8)]
    PS = K.empty("ps", (-.02, .42, 0))                                                     # the parasol
    K.tube("ps", [(0, 0, 0), (0, 0, .8), (0, 0, 1.62)], .018, wd, PS)
    n = 10
    prof = [(.0, 1.62), (.35, 1.55), (.66, 1.40), (.90, 1.18)]
    o = K.mesh("ps", [(r * math.cos(PI * i / n), r * math.sin(PI * i / n), z_) for r, z_ in prof for i in range(2 * n)], [(j * 2 * n + i, j * 2 * n + (i + 1) % (2 * n), (j + 1) * 2 * n + (i + 1) % (2 * n), (j + 1) * 2 * n + i) for j in range(3) for i in range(2 * n)], K.pbr("umr", R.RED, .5, coat=.3), PS)
    o.data.materials.append(K.pbr("umy", (1, .62, .10), .5, coat=.3))
    for p in o.data.polygons:
        p.material_index = (p.index % (2 * n)) // 2 % 2
    o.modifiers.new("t", "SOLIDIFY").thickness = .010
    z = R.ziad((-1.55, 1.0, 0), .75)

    def anim(t, lt, u):
        G.move(t, 1, -1)
        a = G.A
        for i, s in enumerate(STM):
            q = (lt * .5 + i / 8) % 1
            s.location = (.42 + .012 * math.sin(q * 9 + i), -.08, .42 + .34 * q)
            s.scale = (.026 * math.sin(PI * q) * (.6 + q) + .001,) * 3
        w = math.sin(lt * 13)
        hands(z, HANG, ((.24, -.34, 1.52 + .01 * w, -1.1, .8), (-.36, -.30, 1.12, .1, .8)), 1)
        z.rotation_euler.x = .16
        K.face(z, brows=.5, lids=.5, jaw=T.amp(t, "Z"), yaw=.40, blink=9)
        S3.wear(z)
        cam((lerp(1.5, .1, ease(u)), lerp(-2.2, -2.7, u), lerp(.32, .75, u)), (lerp(.12, -.05, u), .1, lerp(.42, .62, u)), 27, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_unclear(S, T):
    """And they went home without a clear answer. The propeller drips; the wing hangs; Burghi's cap comes down as the last thing. In the notebook stands one single sign."""
    R.lake("dusk", seed=69)
    E, PR = plane()
    E.location, E.rotation_euler = (1.45, 2.3, 0), (0, .06, -.35)
    ST = R.bolt(.30)
    ST.location, ST.rotation_euler.z = (.55, -.35, 0), -.1
    b = R.burghi(cap=False)
    NB = K.empty("nb", (0, 0, 0))
    K.prim("cube", "nb", K.pbr("nbk", (.62, .10, .03), .6), NB, scale=(.20, .012, .26), size=2, bevel=.006)
    K.prim("cube", "nb", K.pbr("ppr", (1, .88, .64), .7), NB, loc=(0, -.008, 0), scale=(.185, .010, .245), size=2)
    Q_ = V.digits("؟", K.pbr("bbn", (.70, .03, .01), .4), .55, .004, .006, NB, (0, -.024, -.17))
    z = R.ziad((-.75, .10, 0), .25)
    CP = K.empty("hat", (0, 0, 0))
    gr, cr = K.pbr("rcg", R.GRN, .55, coat=.2), K.pbr("rcc", (1, .74, .36), .5)
    K.keep(K.prim("uv_sphere", "c0", gr, CP, scale=(.262, .250, .185), segments=72, ring_count=36), lambda c: c.z > -.05)
    K.prim("cylinder", "c1", cr, CP, loc=(0, -.235, -.004), rot=(.16, 0, 0), radius=.17, depth=.016, vertices=64, bevel=.006)
    PF = [K.prim("uv_sphere", "pf", K.pbr("pff", (.30, .22, .18), 1., alpha=.35), None, segments=16, ring_count=10) for _ in range(9)]

    def anim(t, lt, u):
        spin(PR, .9 + .35 * math.exp(-lt) * math.sin(lt * 5), 0)
        for i, o in enumerate(PF):
            q = (lt * .4 + i / 9) % 1
            o.location = (1.10 + .1 * math.sin(i * 3 + lt), 1.4, 1.2 + 1.2 * q)
            o.scale = (.16 * math.sin(PI * q) * (.4 + q) + .001,) * 3
        place(b, .15, .55, 0, .1)
        b.rotation_euler.y = .16
        C.act(t, 0, look=(.5 * math.cos(lt * 5), .4 * math.sin(lt * 5)), wide=.2, brow=-.5, yaw=.1, tilt=.18, arms=(.3, .3), blink=lt - 1.4)
        v = ease(seg(lt, .4, 1.7))
        CP.location = (1.6 - .95 * v, -.2 - .15 * v, 2.6 * (1 - v) + (.62 if v >= .98 else .62) + .0)
        CP.rotation_euler = (.5 * math.sin(lt * 5) * (1 - v), .5 * math.cos(lt * 4) * (1 - v), 3 * (1 - v))
        hands(z, HANG, ((.24, -.44, 1.20, -.3, 1.2), (-.22, -.44, 1.18, -.3, 1.2)), ease(seg(lt, 0, .4)))
        bpy.context.view_layer.update()
        p = z.matrix_world @ Vector((.02, -.56, 1.26))
        NB.location, NB.rotation_euler = p, (-.18, .04 * math.sin(lt * 2), z.rotation_euler.z + .05)
        K.face(z, brows=lerp(.1, .6, u), lids=.28, jaw=T.amp(t, "Z"), yaw=lerp(-.1, .25, u), pitch=.10, blink=lt - 1.9)
        S3.wear(z)
        cam((lerp(.8, -.4, ease(u)), lerp(-3.0, -3.6, u), lerp(1.5, 1.2, u)), (lerp(-.15, .05, u), .2, lerp(1.08, 1.02, u)), 26, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_dial(S, T):
    """Then they calculated: she would need the wind of a hurricane, and more. A dial as big as a house: a bicycle, a car, a train, a hurricane; and the needle goes on, and breaks the glass."""
    R.lake("night", seed=70)
    E = K.empty("dl", (.55, .9, .15))
    go, bk, cr = K.pbr("gol", (1, .66, .22), .22, 1.), K.pbr("5k", (.012, .012, .02), .3, coat=.6), K.pbr("tmc", (1, .82, .50), .6)
    n = 80
    K.mesh("dl", [(0, 0, 0)] + [(1.62 * math.cos(PI * i / n), 0, 1.62 * math.sin(PI * i / n)) for i in range(n + 1)], [(0, 1 + i, 2 + i) for i in range(n)], cr, E, smooth=False)
    K.tube("dl", [(1.66 * math.cos(a), 0, 1.66 * math.sin(a)) for a in np.linspace(0, PI, 30)], .07, go, E)
    K.tube("dl", [(-1.7, 0, -.02), (0, 0, -.02), (1.7, 0, -.02)], .07, go, E)
    CO = ((.10, .40, .08), (.80, .62, .05), (1, .36, .02), (.80, .04, .01))
    for k in range(4):                                                                   # bands: green, yellow, orange, red
        a0, a1 = PI - PI * .235 * k, PI - PI * .235 * (k + 1)
        A_ = np.linspace(a0, a1, 16)
        K.mesh("dl", [(r * math.cos(a), -.012, r * math.sin(a)) for r in (1.30, 1.54) for a in A_], [(i, i + 1, 17 + i, 16 + i) for i in range(15)], K.pbr("bd%d" % k, CO[k], .5), E, smooth=False)
    ink = K.pbr("5k", (.012, .012, .02), .3, coat=.6)

    def ic(k):
        a = PI - PI * .235 * (k + .5)
        return K.empty("ic", (.98 * math.cos(a), -.03, .98 * math.sin(a)), E)
    I = ic(0)
    for x in (-.10, .10):
        K.prim("torus", "ic", ink, I, loc=(x, 0, -.02), rot=(PI / 2, 0, 0), major_radius=.065, minor_radius=.010, major_segments=30)
    K.tube("ic", [(-.10, 0, -.02), (-.03, 0, .08), (.07, 0, .08), (.0, 0, -.02), (-.10, 0, -.02)], .009, ink, I)
    I = ic(1)
    K.prim("cube", "ic", ink, I, loc=(0, 0, 0), scale=(.16, .012, .040), size=2, bevel=.01)
    K.prim("cube", "ic", ink, I, loc=(-.01, 0, .06), scale=(.085, .012, .035), size=2, bevel=.012)
    for x in (-.09, .09):
        K.prim("uv_sphere", "ic", ink, I, loc=(x, 0, -.045), scale=(.038, .014, .038), segments=20, ring_count=12)
    I = ic(2)
    K.prim("cube", "ic", ink, I, loc=(.03, 0, 0), scale=(.17, .012, .055), size=2, bevel=.012)
    K.prim("cone", "ic", ink, I, loc=(-.19, 0, -.01), rot=(0, -PI / 2, 0), radius1=.052, radius2=.012, depth=.10, vertices=20)
    for x in (-.08, .0, .08, .16):
        K.prim("uv_sphere", "ic", ink, I, loc=(x, 0, -.065), scale=(.022, .012, .022), segments=16, ring_count=10)
    I = ic(3)
    SPI = K.empty("sp", (0, 0, 0), I)
    for q in (0, PI):
        K.tube("ic", [((.03 + .15 * s) * math.cos(q + 4.2 * s), 0, (.03 + .15 * s) * math.sin(q + 4.2 * s)) for s in np.linspace(0, 1, 9)], .024, ink, SPI, [1.3, 1, .3])
    ND = K.empty("nd", (0, -.06, 0), E)
    K.mesh("nd", [(-.045, 0, 0), (.045, 0, 0), (0, 0, 1.45)], [(0, 1, 2)], K.pbr("ndl", R.RED, .4), ND, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .02
    K.prim("uv_sphere", "nd", go, ND, scale=(.13, .06, .13), segments=30, ring_count=18)
    X = [K.prim("ico_sphere", "sh", K.pbr("glx", (.85, 1, .92), .03, coat=1., alpha=.45), None, subdivisions=1, radius=.06) for _ in range(16)]
    q = random.Random(2)
    XV = [(q.uniform(.5, 2.4), q.uniform(-1.8, -.2), q.uniform(.6, 2.4), q.uniform(-9, 9)) for _ in X]
    z = R.ziad((-1.75, -.05, 0), .65)
    d = T.w(10) - T.w(9)
    a = d * .72

    def anim(t, lt, u):
        k = ease(seg(lt, .4, a)) * .90 + .16 * seg(lt, a, a + .12)
        ND.rotation_euler.y = -PI / 2 + PI * k + .03 * math.sin(lt * 31) * seg(lt, 1.0, a)
        SPI.rotation_euler.y = -lt * 5
        for o, (vx, vy, vz, w) in zip(X, XV):
            v = lt - a - .1
            o.location = (.55 + 1.6 + vx * max(0, v), .85 + vy * max(0, v), max(.03, .35 + vz * v - 4.9 * v * v)) if v > 0 else (0, 0, -9)
            o.rotation_euler = (w * v, w * v, 0)
        hands(z, HANG, ((.46, -.40, 1.26, .0, 1.), (-.28, -.36, 1.05, .1, .8)), ease(seg(lt, .2, .6)))
        K.face(z, brows=lerp(.3, 1, seg(lt, a - .1, a + .2)), lids=.12, jaw=T.amp(t, "Z"), yaw=lerp(.62, .35, u), blink=lt - 1.4)
        S3.wear(z)
        cam((lerp(-1.3, .4, ease(u)), lerp(-3.8, -4.6, u), lerp(.7, 1.2, u)), (lerp(-.25, .10, u), .4, lerp(.98, 1.02, u)), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_who(S, T):
    """Who pushes something that even a hurricane cannot? A lamp stands behind the stone, and on the rock face behind Burghi she has shoulders like a wrestler."""
    R.lake("night", seed=71, key=.45)
    wl = K.pbr("rkw", (.44, .22, .10), .9, bump=.7, bscale=3, col2=(.30, .13, .06), cscale=1.3)
    K.terrain("wl", wl, (11, 5), 120, lambda x, y: .22 * K.fbm(x * .5, y * .6, 3, 4))
    o = bpy.data.objects["wl"]
    o.rotation_euler.x, o.location = PI / 2, (0, 2.4, 2.3)
    sh = K.pbr("shd", (.030, .012, .008), 1.)                                             # her shadow
    P = [(-.62, 0), (-.70, .55), (-.55, .85), (-.95, .95), (-1.35, .80), (-1.52, 1.20), (-1.42, 1.72), (-1.12, 2.10), (-.92, 2.02), (-1.08, 1.66), (-1.10, 1.34), (-.80, 1.52), (-.45, 1.60), (-.30, 1.70), (-.34, 2.05), (-.10, 2.28), (.16, 2.26), (.34, 2.04), (.30, 1.70), (.45, 1.60), (.80, 1.52), (1.10, 1.34), (1.08, 1.66), (.92, 2.02), (1.12, 2.10), (1.42, 1.72), (1.52, 1.20), (1.35, .80), (.95, .95), (.55, .85), (.70, .55), (.62, 0)]
    c = K.mesh("sh", [(x, 0, z_) for x, z_ in P], [tuple(range(len(P)))], sh, None, smooth=False)
    c.location = (.35, 2.02, .05)
    ST = R.bolt(.30)
    ST.location = (.45, .55, 0)
    K.light("SPOT", (.45, -2.6, .25), 420, (1, .70, .32), .06, (.35, 2.4, 1.3), angle=70, blend=.6)
    b = R.burghi()

    def anim(t, lt, u):
        k = ease(seg(lt, .1, 1.3))
        c.scale = (lerp(.5, 1.0, k) * (1 + .03 * math.sin(lt * 4)), 1, lerp(.35, 1.0, k) * (1 + .03 * math.sin(lt * 4 + 1)))
        place(b, -.85, -.05, 0, lerp(.35, 1.0, seg(lt, .6, 1.2)))
        C.act(t, T.amp(t, "B"), look=(.7, lerp(-.2, .8, k)), wide=lerp(.2, 1, k), brow=lerp(.4, -1, k), yaw=.35, nod=-.18 * k, arms=(.6 + .8 * k, .5 + .8 * k), blink=lt - .6, shake=.4 * k)
        cam((lerp(-1.4, .1, ease(u)), lerp(-3.2, -3.9, u), lerp(.45, 1.0, u)), (lerp(-.1, .05, u), .8, lerp(.95, 1.18, u)), 25, roll=lerp(-.07, .05, u))
        return {}
    return anim
