"""FILM 5, scene 9: noon, and nobody can see a hand. The quiet scene.

Lines: 0 B Ziad? where are you | 1 Z here. it is noon | 2 B I cannot see my hand | 3 Z the captain of the ship said it: you do not see your hand even if you hold it before your eye | 4 B and the people who grew the rice |
(a long silence; lanterns appear on the black sea) 5 Z about ninety thousand of them died | 6 Z most of them of hunger | 7 B I do not want to laugh now | 8 Z nor do I
"""
import math
import random

try:
    import bpy
    import cast as C
    import court as Q
    import kit as K
    import sea5 as Z5
    import tambora as TB
    import villa as V
    from f402_crowd import place
    from f507_cannons import Soldier, ship
    from f508_tenth import night_sky, stars
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_eyes",)
SOURCES = [(3, 3, "Scientific American"), (5, 5, "Smithsonian"), (6, 6, "Smithsonian")]


def shots(T):
    w = T.w
    g = T.we(4) + .5
    return [dict(t0=0, f=live(s_eyes)), dict(t0=w(1) - .3, f=live(s_match)), dict(t0=w(2) - .3, f=live(s_claw)), dict(t0=w(3) - .3, f=live(s_captain)), dict(t0=w(4) - .3, f=live(s_hat)),
            dict(t0=g, f=live(s_lanterns)), dict(t0=w(6) - .3, f=live(s_grain)), dict(t0=w(7) - .3, f=live(s_pier)), dict(t0=w(8) - .3, f=live(s_letgo))]


def spread(r, n, y0, w0, gap=.55):
    """Places on the sea, never two in the same place."""
    P = []
    while len(P) < n:
        y = y0 + 30 * r.random() ** 1.5
        x = r.uniform(-1, 1) * (w0 + .6 * y)
        if all(math.hypot(x - a, y - c) > gap for a, c in P):
            P.append((x, y))
    return sorted(P, key=lambda q: q[1])


def ash(n=200, seed=3, box=((-3, 3), (-1.5, 4), 3.4), col=(.42, .38, .37), size=(.008, .022)):
    r = random.Random(seed)
    m = K.pbr("asf", col, .95)
    return [(K.prim("ico_sphere", "fa", m, None, subdivisions=2, radius=r.uniform(*size)), r.uniform(*box[0]), r.uniform(*box[1]), r.random(), r.uniform(.06, .13), box[2]) for _ in range(n)]


def fall(F, t):
    for o, x, y, p, v, H in F:
        q = (t * v + p) % 1
        o.location = (x + .22 * math.sin(q * 9 + p * 20), y + .1 * math.cos(q * 7 + p * 9), H * (1 - q))


def greyland(seed=1, size=(24, 20), amp=.06):
    g = K.terrain("gl", K.pbr("ashg", (.115, .105, .10), .95, bump=.5, bscale=14, col2=(.075, .066, .064), cscale=2), size, 130, lambda x, y: amp * K.fbm(x * .8 + seed, y * .8, 2, 4))
    return g


class Lantern:
    """A paper lantern on a little raft of leaf."""
    P = None

    def __init__(self, loc, s=1., light=False):
        E = self.E = K.empty("ltn", loc)
        E.scale = (s,) * 3
        if Lantern.P is None or Lantern.P[0].users == 0:
            pa = K.pbr("lpa", (1, .78, .45), .8, sss=.3, emit=(1, .36, .06), es=1.5)
            bs = K.pbr("lbs", (.05, .11, .03), .7)

            a = V.lathe("l0", [(.085, .03), (.10, .10), (.105, .17), (.095, .24), (.07, .26)], pa, E, n=6)
            b = K.prim("cylinder", "l1", bs, E, loc=(0, 0, .015), radius=.15, depth=.03, vertices=20)
            c = K.prim("torus", "l2", K.pbr("lrm", (.12, .05, .02), .8), E, loc=(0, 0, .262), major_radius=.072, minor_radius=.007, major_segments=24)
            Lantern.P = (a.data, b.data, c.data)
            self.O = [a, b, c]
        else:
            self.O = []
            for d, z in zip(Lantern.P, (0, .015, .262)):
                o = bpy.data.objects.new("li", d)
                bpy.context.scene.collection.objects.link(o)
                o.parent, o.location.z = E, z
                self.O.append(o)
        self.L = K.light("POINT", (0, -.02, .16), 0, (1, .46, .12), .06, parent=E) if light else None
        self.p = random.Random(int(loc[0] * 991 + loc[1] * 77)).uniform(0, 6)

    def move(self, t, k=1., power=8, drift=(0, 0)):
        s = k + 1e-4
        self.O[0].scale = self.O[2].scale = (s, s, s)
        for o in self.O:
            o.hide_render = k < .01
        self.E.rotation_euler = (.05 * math.sin(t * 1.3 + self.p), .05 * math.sin(t * 1.1 + self.p * 2), self.p)
        self.E.location.z = .015 * math.sin(t * 1.5 + self.p)
        if self.L:
            self.L.data.energy = power * k * (.85 + .3 * K.fbm(t * 4 + self.p, 1, 1, 3))


def s_eyes(S, T):
    """Black. Two eyes. They turn left, they turn right."""
    K.world((0, 0, .001), 1)
    b = V.burghi(False)
    F = ash(70, 3, ((-.7, .7), (-1.2, .2), 2.6), size=(.006, .013))
    K.light("AREA", (0, -1.7, 1.45), 2.2, (.75, .85, 1), .9, (0, 0, 1.36))
    K.light("AREA", (1.4, 1.6, 1.8), 3.0, (.4, .5, 1), .6, (0, 0, 1.3))

    def anim(t, lt, u):
        fall(F, t)
        a = math.sin(lt * 2.6)
        place(b, 0, 0, 0, .30 * a)
        C.act(t, T.amp(t, "B"), look=(.9 * a, .05), wide=.9, brow=-1., tilt=.04 * a, arms=(1.5, 1.5), blink=lt - 1.2)
        cam((lerp(.25, -.10, ease(u)), lerp(-2.4, -1.8, u), 1.36), (0, 0, 1.32), 31, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_match(S, T):
    """A match. A face. Ash that comes down like snow with no light in it."""
    K.world((0, 0, .001), 1)
    greyland(2)
    z, sc, A = V.ziad((0, 0, 0), .0, False)
    MT = K.empty("mt")
    K.prim("cylinder", "m0", K.pbr("bxw", (.50, .26, .10), .65, bump=.5, bscale=7), MT, loc=(0, 0, .05), radius=.0045, depth=.12, vertices=8)
    fl = K.pbr("cfl", (1, .6, .2), .5, emit=(1, .42, .07), es=5.)
    FL = K.empty("mf", (0, 0, .11), MT)
    V.lathe("m1", [(0, 0), (.009, .008), (.0135, .024), (.010, .046), (.004, .066), (0, .078)], fl, FL, n=24)
    L = K.light("POINT", (0, -.03, .16), 0, (1, .52, .18), .03, parent=MT)
    GL = K.light("AREA", (.25, -1.0, 1.05), 0, (1, .52, .20), .25, (0, 0, 1.55))
    F = ash(160, 4, ((-1.6, 1.6), (-1.4, 1.5), 2.8))

    def anim(t, lt, u):
        fall(F, t)
        k = ease(seg(lt, .10, .35)) * (1 + .6 * math.exp(-8 * max(0, lt - .3)))
        n = .85 + .3 * K.fbm(t * 6, 1, 2, 3)
        FL.scale = (k * n + 1e-4,) * 3
        L.data.energy = 15 * k * n
        GL.data.energy = 9 * k * n
        hands(z, HANG, ((.13, -.44, 1.20, .1, .3), (-.13, -.42, 1.12, .1, .3)), 1)
        MT.location, MT.rotation_euler = (.235, -.50, 1.09), (.1, .12, 0)
        K.face(z, brows=.25, lids=.12, jaw=T.amp(t, "Z"), yaw=lerp(-.25, .1, u), pitch=.05, blink=lt - 1.1)
        cam((lerp(-.7, .2, ease(u)), lerp(-1.9, -1.5, u), lerp(1.45, 1.52, u)), (.02, 0, 1.44), 29, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_claw(S, T):
    """It is there. He counts the fingers by touch."""
    K.world((0, 0, .001), 1)
    b = V.burghi(False)
    F = ash(60, 5, ((-.8, .8), (-1.4, .2), 2.6), size=(.006, .013))
    K.light("AREA", (.9, -1.1, 1.0), 3.6, (1, .60, .28), .35, (0, 0, 1.3))
    K.light("AREA", (-1.4, 1.3, 1.9), 3.5, (.4, .5, 1), .6, (0, 0, 1.2))

    def anim(t, lt, u):
        fall(F, t)
        s = math.sin(lt * 5)
        place(b, 0, 0, 0, .08 * s)
        C.act(t, T.amp(t, "B"), look=(.55 + .25 * s, -.15), wide=.7, brow=-.8, tilt=.10, arms=(.7, 2.2 + .22 * s), blink=lt - 1.0)
        cam((lerp(-.55, .25, ease(u)), lerp(-2.2, -1.8, u), lerp(1.05, 1.22, u)), (.10, 0, 1.18), 29, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_captain(S, T):
    """A ship under a sky of soot. The captain holds a hand before his eye, and sees a story to tell."""
    night_sky(.5)
    TB.sea((.004, .008, .012), size=120)
    E = ship(2.6)
    E.location = (0, .2, 0)
    E.rotation_euler.z = .22
    gy = K.pbr("ashg", (.20, .185, .18), .95, bump=.5, bscale=14, col2=(.13, .118, .115), cscale=2)
    for x, y, s in ((-1.1, .1, .5), (-.3, -.12, .4), (.55, .1, .5), (1.0, -.05, .3), (-.75, -.2, .3)):
        K.prim("ico_sphere", "hp", gy, E, loc=(x, y, .245), scale=(s * .55, s * .30, .045), subdivisions=5)
    CP = Soldier((0, 0, 0), 0, 1.0, False)
    CP.E.parent, CP.E.location, CP.E.scale, CP.E.rotation_euler.z = E, (.40, -.17, .25), (.62,) * 3, -.22
    M2 = Soldier((0, 0, 0), 0, 1.0, False)
    M2.E.parent, M2.E.location, M2.E.scale, M2.E.rotation_euler.z = E, (-.42, -.05, .25), (.56,) * 3, .2
    LN = K.empty("ln", (.02, -.20, .72), E)
    K.prim("uv_sphere", "h8", K.pbr("lgw", (1, .8, .5), .2, emit=(1, .50, .13), es=2.2), LN, scale=(.035, .035, .05), segments=20, ring_count=12)
    L = K.light("POINT", (0, -.10, 0), 55, (1, .52, .18), .08, parent=LN)
    K.light("AREA", (-4, 5, 6), 260, (.38, .46, .70), 2, (0, 0, 1.5))
    F = ash(320, 6, ((-4, 4), (-2.4, 3.5), 5.2), size=(.012, .030))

    def anim(t, lt, u):
        fall(F, t)
        E.rotation_euler.x = .03 * math.sin(lt * 1.3)
        LN.rotation_euler.y = .25 * math.sin(lt * 1.6)
        L.data.energy = 55 * (.85 + .3 * K.fbm(t * 4, 1, 2, 3))
        k = ease(seg(lt, .8, 1.5))
        CP.pose(t, look=(.35 * k, .2 * k), wide=.6 * k, mouth=.15, arms=(.25, 2.45 * k), yaw=.10, nod=-.05, blink=lt - 2.2)
        M2.pose(t, look=(.5, -.1), wide=.3, arms=(.3, .3), nod=.12, yaw=.3, blink=lt - 1.4)
        cam((lerp(-1.3, 1.0, ease(u)), lerp(-4.6, -3.1, ease(u)), lerp(1.2, 1.75, u)), (lerp(.0, .75, ease(u)), 0, lerp(1.55, 1.22, u)), 28, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_hat(S, T):
    """The rice steps, grey. A straw hat, and nobody under it."""
    Q.dusk(top=(.02, .018, .022), mid=(.055, .048, .050), low=(.12, .095, .085), sun=None, k=.9)
    greyland(7)
    TB.rice(((-3, 3), (-1.0, 3.5), 0), 260, 7, .17)
    m = bpy.data.materials.get("ric")
    p = m.node_tree.nodes.get("Principled BSDF").inputs
    for l in list(p["Base Color"].links):
        m.node_tree.links.remove(l)
    p["Base Color"].default_value = (.14, .125, .115, 1)
    H = TB.hat(None, 1.15, (.15, -.05, .06))
    H.rotation_euler = (.12, .20, .3)
    K.prim("ico_sphere", "cp", K.pbr("ashg", (.20, .185, .18), .95), H, loc=(-.02, 0, .15), scale=(.20, .19, .125), subdivisions=5)
    TB.hut((-1.9, 4.4, 0), 1.3, .4)
    for x in (2.6, -3.6):
        E, Hd = TB.palm((x, 3.4, 0), 1.6, seed=int(x + 9))
        Hd.rotation_euler.x = .35
    for n in ("plf", "ptr", "hth", "hwb", "hwo"):
        q = bpy.data.materials.get(n)
        if q:
            pi = q.node_tree.nodes.get("Principled BSDF").inputs["Base Color"]
            for l in list(pi.links):
                q.node_tree.links.remove(l)
            pi.default_value = (.12, .11, .105, 1)
    F = ash(260, 8, ((-3, 3), (-1.6, 4), 3.2))
    K.light("AREA", (-3, -2.5, 3.5), 85, (1, .84, .70), 1.2, (0, 0, .2))
    K.light("AREA", (3, 4, 3), 110, (.5, .55, .75), 2, (0, 0, .4))

    def anim(t, lt, u):
        fall(F, t)
        H.rotation_euler.x = .12 + .015 * math.sin(lt * 1.6)
        cam((lerp(-.9, -.1, ease(u)), lerp(-1.9, -2.8, ease(u)), lerp(.45, .95, ease(u))), (.12, lerp(0, .5, u), lerp(.18, .50, u)), 29, roll=lerp(-.04, .02, u))
        return {}
    return anim


def s_lanterns(S, T):
    """One. Then another. Then the whole sea."""
    Lantern.P = None
    night_sky(.45)
    TB.sea((.002, .005, .010), size=160, rough=.08)
    r = random.Random(12)
    LS = [(Lantern((-.35, -.4, 0), 1.6, True), .25), (Lantern((.75, .5, 0), 1.6, True), .95)]
    P = []
    for i in range(480):
        y = .8 + 34 * r.random() ** 1.7
        x = r.uniform(-1, 1) * (1.8 + .62 * y)
        if all(math.hypot(x - a, y - c) > .52 for a, c in P + [(-.35, -.4), (.75, .5)]):
            P.append((x, y))
    P.sort(key=lambda q: q[1])
    for i, (x, y) in enumerate(P):
        LS.append((Lantern((x, y, 0), 1.5, i < 10), 1.5 + 2.6 * (i / len(P)) ** .8 + r.uniform(0, .35)))
    K.light("AREA", (0, 26, 10), 700, (1, .45, .16), 14, (0, 8, 0))
    ST = stars(60, 70, 13, (60, 40), .06)
    al = next(o for o in bpy.data.objects if o.type == "LIGHT" and o.data.energy == 700)

    def anim(t, lt, u):
        for L, a in LS:
            L.move(t, ease(seg(lt, a, a + .7)))
        al.data.energy = 700 * ease(seg(lt, 1.8, 4.6))
        for o in ST:
            o.hide_render = lt < 5.0
        k = ease(seg(lt, .3, 6.5))
        cam((lerp(-.3, .5, k), lerp(-2.4, -5.2, k), lerp(.32, 3.1, k)), (lerp(-.1, .2, k), lerp(1, 9, k), lerp(.25, .1, k)), 29, roll=lerp(.03, -.02, u))
        return {}
    return anim


def s_grain(S, T):
    """A table. A bowl. One grain."""
    Lantern.P = None
    K.world((.002, .002, .003), 1)
    wd = K.pbr("hwd", (.16, .055, .025), .4, coat=.1, bump=.6, bscale=5, col2=(.09, .028, .014), cscale=2)
    K.prim("cube", "tb", wd, None, loc=(0, 0, -.05), scale=(3, 2, .05), size=2)
    V.lathe("b0", [(0, 0), (.14, 0), (.17, .03), (.34, .15), (.42, .30), (.40, .30), (.32, .16), (.14, .06), (0, .05)], K.pbr("bwl", (.03, .16, .40), .15, coat=1.), None, n=80)
    K.prim("ico_sphere", "gr", K.pbr("grn", (.96, .92, .80), .45, sss=.4), None, loc=(.03, -.02, .062), rot=(0, 0, .6), scale=(.040, .016, .015), subdivisions=4)
    for i in (0, 1):
        K.prim("cylinder", "ch", K.pbr("chs", (.40, .03, .03), .4, coat=.5), None, loc=(.62 + .05 * i, 0, .015), rot=(PI / 2, 0, .12 + .05 * i), radius=.011, depth=.95, vertices=14)
    F = ash(40, 9, ((-1.3, 1.3), (.45, 1.1), 1.4), size=(.004, .009))
    K.light("AREA", (-1.2, .9, 1.6), 22, (1, .72, .42), .35, (0, 0, .1))
    K.light("AREA", (1.6, 1.4, 1.2), 9, (.45, .6, 1), .6, (0, 0, .1))
    fl = Lantern((-.95, .75, .0), 1.4, True)

    def anim(t, lt, u):
        fall(F, t)
        fl.move(t, 1, 5)
        fl.E.rotation_euler, fl.E.location.z = (0, 0, .4), 0
        cam((lerp(.60, .08, ease(u)), lerp(-1.05, -.45, ease(u)), lerp(.72, .92, u)), (.02, lerp(0, -.02, u), lerp(.12, .06, u)), 31, roll=lerp(-.05, .03, u))
        return {}
    return anim


def pier():
    wd = K.pbr("hwo", (.36, .17, .06), .75, bump=.6, bscale=8)
    r = random.Random(4)
    for i in range(14):
        K.prim("cube", "pl", wd, None, loc=(0, -2.2 + .34 * i, .40), rot=(0, r.uniform(-.015, .015), r.uniform(-.02, .02)), scale=(1.25, .155, .035), bevel=.012, size=2)
    for x in (-1.15, 1.15):
        for y in (-1.6, .4, 2.3):
            K.prim("cylinder", "ps", wd, None, loc=(x, y, .15), radius=.08, depth=1.3, vertices=20)


def s_pier(S, T):
    """The hat comes off. For once he has nothing to add."""
    Lantern.P = None
    night_sky(.7)
    TB.sea((.002, .006, .012), size=160, rough=.08)
    pier()
    b = V.burghi(False)
    z, sc, A = V.ziad((.55, .9, .435), PI - .25, False)
    H = TB.hat(None, 1.05)
    r = random.Random(14)
    LS = [Lantern((x, y, 0), 1.5, i < 5) for i, (x, y) in enumerate(spread(r, 150, 3.2, 2.5))]
    K.light("AREA", (0, 9, 2.5), 330, (1, .46, .16), 4, (0, 0, 1.4)).visible_glossy = False
    K.light("AREA", (-2.4, -3.2, 3), 55, (.45, .58, 1), 1.4, (0, .5, 1.4))
    K.light("AREA", (-.9, -1.4, 1.2), 9, (1, .55, .25), .5, (-.45, .5, 1.6))

    def anim(t, lt, u):
        for L in LS:
            L.move(t, 1)
        k = ease(seg(lt, .1, .9))
        place(b, -.50, .85, .435, lerp(PI - .15, PI - 1.35, ease(seg(lt, 0, .7))))
        C.act(t, .8 * T.amp(t, "B"), look=(.2, -.55), brow=-1., nod=.16, tilt=.03, arms=(.55, 1.15), blink=lt - 1.0)
        H.location, H.rotation_euler = (lerp(-.50, -.20, k), lerp(.85, 1.15, k), lerp(1.99, 1.25, k)), (lerp(.05, .6, k), 0, .3 * k)
        hands(z, HANG)
        K.face(z, brows=0, lids=.2, jaw=0, yaw=.25, pitch=.12, blink=9)
        cam((lerp(-1.5, -1.0, ease(u)), lerp(-2.7, -2.3, u), lerp(1.4, 1.65, u)), (-.05, 1, lerp(1.45, 1.42, u)), 29, roll=lerp(.03, -.02, u))
        return {}
    return anim


def s_letgo(S, T):
    """They add one of their own."""
    Lantern.P = None
    night_sky(.7)
    TB.sea((.002, .006, .012), size=160, rough=.06)
    r = random.Random(15)
    M = Lantern((0, 0, 0), 2.0, True)
    LS = [Lantern((x, y, 0), 1.5, i < 5) for i, (x, y) in enumerate(spread(r, 170, 2.4, 1.8))]
    stars(70, 70, 16, (60, 40), .06)
    pm = K.pbr("glv", (.92, .92, .95), .7, sss=.2, bump=.2, bscale=60)
    HN = []
    for q in (-1, 1):                                         # two gloved hands that open
        E = K.empty("hd", (0, 0, 0))
        K.prim("ico_sphere", "h0", pm, E, scale=(.085, .11, .04), subdivisions=5)
        for i in range(4):
            K.tube("h1", [(-.06 + .04 * i, .08, 0), (-.065 + .043 * i, .17, -.005), (-.062 + .041 * i, .24, -.03)], .021, pm, E, taper=(1.1, 1, .8))
        K.tube("h2", [(-q * .07, .0, .0), (-q * .13, .07, .02), (-q * .14, .13, .02)], .022, pm, E)
        K.tube("h3", [(0, -.08, 0), (0, -.35, .06), (0, -.8, .22)], .060, K.pbr("slv", (.95, .42, .06), .8, bump=.3, bscale=60), E, taper=(.9, 1.1, 1.3))
        HN.append((q, E))
    K.light("AREA", (0, 9, 3), 260, (1, .46, .16), 4, (0, 0, .2)).visible_glossy = False
    K.light("AREA", (-1.4, -1.6, 2), 16, (.5, .62, 1), .8, (0, 0, .1))

    def anim(t, lt, u):
        for L in LS:
            L.move(t, 1)
        k = ease(seg(lt, .35, 2.4))
        M.E.location.y = lerp(-.55, 1.35, k)
        M.move(t, 1, 14)
        for q, E in HN:
            o = ease(seg(lt, .25, .8))
            E.location = (q * lerp(.30, .46, o), lerp(-.72, -1.0, o), lerp(.10, .16, o))
            E.rotation_euler = (.10, q * lerp(.5, .1, o), q * lerp(.35, -.15, o))
        cam((lerp(-.25, .15, u), lerp(-2.6, -2.9, u), lerp(1.25, 1.6, u)), (0, lerp(.1, 2.4, ease(u)), lerp(.1, .15, u)), 29, roll=lerp(-.03, .02, u))
        return {}
    return anim
