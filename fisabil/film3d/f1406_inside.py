"""FILM 14, scene 6: inside the bottle.

Lines: 0 Z do you see one single bubble? | 1 B no, everything is quiet | 2 Z but this water is full of gas; the lid presses on it, so it stays asleep | 3 B but this lake has no lid! | 4 Z its lid is the water itself, more than two hundred metres |
5 B water that locks up water! | 6 Z and at the bottom each litre may carry about twenty litres of this gas | 7 B twenty in one?! How did all of them get in? | 8 Z they went in very slowly, in hundreds of years
"""
import math
import random

try:
    import bpy
    import cast as C
    import club as Q
    import grove as G
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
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
SOURCES = [(4, 4, "Smithsonian Magazine"), (6, 6, "IFLScience"), (8, 8, "Smithsonian Magazine")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_hall)), dict(t0=w(1) - .3, f=live(s_quiet)), dict(t0=w(2) - .3, f=live(s_asleep)), dict(t0=w(3) - .3, f=live(s_nolid)), dict(t0=w(4) - .3, f=live(s_deep)),
            dict(t0=w(5) - .3, f=live(s_heavy)), dict(t0=w(6) - .3, f=live(s_twenty)), dict(t0=w(7) - .3, f=live(s_stuff)), dict(t0=w(8) - .3, f=live(s_ages))]


def dive(loc, rot):
    """Ziad with a round glass helmet."""
    z = L.ziad(loc, rot)
    E = S3.HATS[z.name][0]
    o = K.prim("uv_sphere", "bwl", L.mat("bwg", (.75, 1, .85), .02, coat=1., alpha=.09), E, loc=(0, -.015, .155), radius=.245, segments=60, ring_count=40)
    o.visible_shadow = False
    K.prim("torus", "bwl", L.STEEL(), E, loc=(0, 0, -.03), major_radius=.165, minor_radius=.018, major_segments=60)
    return z


PROF = [(6.0, -.2), (6.3, .6), (6.35, 3), (5.9, 5.2), (6.35, 7.6), (6.35, 11.5), (5.6, 14.0), (3.9, 16.6), (2.6, 18.6), (2.15, 20.2), (2.1, 23.)]


def inside(k=1., label=True):
    """The bottle from inside, as big as a cathedral: ribs of light in the green glass, the orange lid far up in the neck."""
    K.world((.010, .055, .040), 1)
    n = 90
    g = K.pbr("cgl", (.03, .30, .20), .22, coat=.6, emit=(.03, .42, .26), es=.10, bump=.12, bscale=1.2)
    s_ = np.linspace(0, len(PROF) - 1, 70)
    r, z = np.interp(s_, range(len(PROF)), [p[0] for p in PROF]), np.interp(s_, range(len(PROF)), [p[1] for p in PROF])
    for _ in range(4):
        r[1:-1], z[1:-1] = (r[:-2] + 2 * r[1:-1] + r[2:]) / 4, (z[:-2] + 2 * z[1:-1] + z[2:]) / 4
    v = [(r[j] * (1 + .018 * math.cos(24 * 2 * PI * i / n)) * math.cos(2 * PI * i / n), 2.6 + r[j] * (1 + .018 * math.cos(24 * 2 * PI * i / n)) * math.sin(2 * PI * i / n), z[j]) for j in range(70) for i in range(n)]
    K.mesh("cgl", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(69) for i in range(n)], g)
    K.prim("cylinder", "cfl", K.pbr("cfl2", (.05, .34, .24), .25, coat=.7, bump=.3, bscale=2.4), None, loc=(0, 2.6, -.14), radius=6.3, depth=.28, vertices=90)
    for q in (1.6, 3.2, 4.8):                                                       # rings in the floor
        K.prim("torus", "cfl", g, None, loc=(0, 2.6, .0), major_radius=q, minor_radius=.035, major_segments=90)
    ld = K.pbr("cld", (.88, .24, .015), .5, emit=(1, .36, .03), es=.55)
    K.prim("cylinder", "cld", ld, None, loc=(0, 2.6, 22.4), radius=2.2, depth=.3, vertices=60)
    if label:                                                                       # the label seen from behind: a warm window
        lb = K.pbr("clb", (.62, .26, .02), .8, emit=(1, .40, .03), es=.34, bump=.3, bscale=3)
        for x_, z_, r_ in ((0, 7.9, .95), (1.55, 8.8, .5), (-1.4, 7.0, .62), (-1.25, 9.0, .36), (1.35, 6.9, .4)):
            a_ = x_ / 5.7
            K.prim("cylinder", "clb", L.mat("clb2", (.02, .16, .11), .6), None, loc=(5.72 * math.sin(a_), 2.6 + 5.62 * math.cos(a_), z_), rot=(PI / 2, 0, -a_), radius=r_, depth=.10, vertices=50)
        v = [((5.72 if h < 6 else 5.95) * math.sin(lerp(-.95, .95, i / 40)), 2.6 + (5.62 if h < 6 else 5.9) * math.cos(lerp(-.95, .95, i / 40)), h) for h in (5.0, 10.4) for i in range(41)]
        K.mesh("clb", v, [(i, i + 1, 42 + i, 41 + i) for i in range(40)], lb)
    K.light("SPOT", (0, 2.6, 21.5), 9000 * k, (1, .86, .58), 1.2, (0, 2.4, 0), None, 46, .8)
    K.light("AREA", (-3.4, -1.6, 3.6), 150 * k, (.45, 1, .76), 2., (0, .4, 1.))
    K.light("AREA", (3.0, -2.2, 1.6), 95 * k, (1, .74, .40), 1.4, (0, .2, 1.)).visible_glossy = False
    R_ = K.beam_mat("ray", (.80, 1, .60), .10 * k, 2.)
    for i in range(6):
        o = K.prim("cone", "ray", R_, None, loc=(-3.2 + 1.3 * i, 4.4 + (i % 3) * .8, 8.5), rot=(0, .22 - .085 * i, 0), radius1=.85, radius2=.16, depth=18, vertices=36)
        o.visible_shadow = False


class Sleeper:
    """Gas asleep in the water: a small round golden one with closed eyes and a nightcap. set(t, awake 0..1)."""
    M = None

    def __init__(self, loc, r=.12, seed=1):
        E = self.E = K.empty("slp", loc)
        self.p, self.r, self.s = Vector(loc), r, seed
        E.scale = (r,) * 3
        m = K.pbr("slm", (1, .60, .12), .35, coat=.6, emit=(1, .50, .06), es=.42, sss=.3)
        K.prim("uv_sphere", "slp", m, E, radius=1, segments=44, ring_count=30)
        b = Q.BLACK()
        for x in (-1, 1):
            K.tube("slp", [(x * .36 - .16, -.92, .14), (x * .36, -.975, .04), (x * .36 + .16, -.92, .14)], .035, b, E)
        self.m = K.prim("uv_sphere", "slp", L.mat("vmo", (.10, .012, .004), .6), E, loc=(0, -.97, -.24), scale=(.09, .05, .09), segments=20, ring_count=14)
        c = L.mat("slc", (.03, .30, .20), .8, bump=.4, bscale=20)
        K.tube("slp", [(0, .02, .72), (.10, .04, 1.10), (.42, .04, 1.32), (.74, .02, 1.02)], .60, c, E, [1., .62, .34, .12])
        K.prim("uv_sphere", "slp", L.CREAM(), E, loc=(.78, .02, .92), radius=.16, segments=20, ring_count=14)
        K.prim("torus", "slp", L.CREAM(), E, loc=(0, .02, .66), major_radius=.66, minor_radius=.12, major_segments=40)

    def set(self, t):
        s = self.s
        b = math.sin(t * 1.7 + s * 2.1)
        self.E.location = self.p + Vector((.05 * math.sin(t * .5 + s), 0, .05 * math.sin(t * .8 + s * 1.3)))
        self.E.scale = (self.r * (1 + .05 * b), self.r * (1 + .05 * b), self.r * (1 + .03 * b))
        self.E.rotation_euler = (0, .16 * math.sin(t * .6 + s), .25 * math.sin(s * 5))
        self.m.scale = (.07 + .05 * (b > 0) * b, .05, .06 + .08 * max(0, b))


def s_hall(S, T):
    """Do you see one single bubble? Two small people on the floor of a green cathedral of glass; the camera climbs down the light from the orange lid high above to them."""
    inside()
    b, z = L.burghi(), dive((.46, .30, 0), -.35)
    q = np.random.default_rng(1)
    D = W.Dots(150, (1, .95, .62), .5, "dus")
    X = q.uniform((-4, 0, .3), (4, 7, 12), (150, 3))
    D.set(X, np.full(150, .012))

    def anim(t, lt, u):
        D.set(X + np.stack([.1 * np.sin(lt * .5 + X[:, 2]), 0 * X[:, 0], .1 * np.sin(lt * .4 + X[:, 0])], 1), np.full(150, .012))
        bu(T, t, lt, b, -.42, .15, lerp(.9, .3, u), z=0, look=(.3, .8), wide=.8, brow=.5, nod=-.18, arms=(1.0, 1.3), blink=9)
        L.visor(1)
        zi(T, t, z, (.44, -.34, 1.30, -1.2, .4), None, ease(seg(lt, .8, 1.3)), brows=.4, pitch=-.18, blink=9)
        e = ease(seg(u, -.05, .9))
        cam((lerp(1.4, .5, e), lerp(-2.9, -3.35, e), lerp(3.2, .55, e)), (lerp(0, .02, e), lerp(4.4, 1.0, e), lerp(9.5, 1.75, e)), 24, roll=lerp(.10, -.03, u))
        return {}
    return anim


def s_quiet(S, T):
    """No. Everything is quiet. He lays the side of his helmet to the glass wall and knocks with one claw; rings of light run over the glass, nothing answers."""
    inside(1.1)
    b = L.burghi()
    RG = G.Rings(6, (.75, 1, .55), 1.1)

    def anim(t, lt, u):
        kn = max(0, math.sin(lt * 7)) ** 6 * (seg(u, .1, .14) - seg(u, .5, .54))
        bu(T, t, lt, b, -5.30, 2.0, -1.25, z=0, look=(-.4, .2), wide=.2, brow=.4, tilt=.16, arms=(.7, 2.25 + .3 * kn), blink=lt - 1.6)
        L.visor(1)
        A = []
        for i in range(6):
            a = lt - .55 - .25 * i
            if 0 < a < 1.5:
                A.append(((-5.95 + .03 * i, 2.0, 1.35), .15 + 1.2 * a, .030 * (1 - a / 1.5), 1.45))
        RG.set([(Vector(p), r, th, 0.) for p, r, th, _ in A])
        for o in RG.O:
            o.rotation_euler = (0, PI / 2, 0)
        cam((lerp(-2.6, -3.3, u), lerp(-1.4, -.8, u), lerp(.8, 1.35, u)), (-5.35, 2.1, lerp(1.30, 1.18, u)), 28, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_asleep(S, T):
    """But this water is full of gas; the lid presses on it, so it stays asleep. Through Ziad's round lens they appear: hundreds of small golden sleepers with night caps, up to the lid that weighs on them."""
    inside(.75)
    q = random.Random(3)
    SL = []
    for i in range(46):
        if i < 14:
            p, r = (q.uniform(-1.5, 1.6), q.uniform(-.3, 1.6), q.uniform(.45, 2.6)), q.uniform(.085, .14)
        else:
            a, d = q.uniform(0, 6.3), q.uniform(1, 4.6)
            p, r = (d * math.cos(a), 3.0 + d * .8 * math.sin(a), q.uniform(1.0, 13)), q.uniform(.14, .24)
        if abs(p[0] + .75) < .5 and p[1] < 1.2 and p[2] < 2.2:
            p = (p[0] + 1.3, p[1], p[2])
        SL.append((Sleeper(p, r, i), q.uniform(.0, 1)))
    z = dive((-.80, .30, 0), .45)
    LN = Q.lens(None, 1.7)

    def anim(t, lt, u):
        for i, (s, d) in enumerate(SL):
            s.set(t)
            k = ease(seg(u, .06 + .30 * d, .16 + .30 * d))
            s.E.scale = [max(1e-3, c * k) for c in s.E.scale]
        zi(T, t, z, (.40, -.50, 1.36, -1.1, .5), (-.30, -.34, 1.02, -.7, .3), ease(seg(lt, 0, .4)), brows=.5, yaw=.25, pitch=-.05, blink=lt - 1.3)
        LN.location, LN.rotation_euler = (-.25, -.10, 1.72 + .02 * math.sin(lt * 2)), (0, .08 * math.sin(lt * 1.6), .35)
        e = ease(seg(u, .45, 1.))
        cam((lerp(.9, .3, u), lerp(-3.2, -2.6, u), lerp(1.4, 1.0, e)), (lerp(-.05, .1, u), lerp(.5, 2.6, e), lerp(1.45, 5.6, e)), lerp(30, 25, e), roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_nolid(S, T):
    """But this lake has no lid! He runs along the shore with the lid of a cooking pot, holds it up against the lake, shuts one eye: far too small."""
    W_ = L.Country("day", c=(.4, 12), r=(9.5, 7), seed=9., grass=900, clear=((-3, 3), (-9, 3)), rise=1.2)
    h0 = W_.h(-.2, 0)
    b = L.burghi()
    PL = K.empty("ptl", (0, 0, 0))
    m = L.mat("ptl", (.62, .66, .56), .22, .9, bump=.05, bscale=20)
    V.lathe("pl", [(.46, 0), (.47, .02), (.44, .035), (.36, .07), (.18, .11), (0, .12)], m, PL, n=70)
    V.lathe("pl", [(.02, .11), (.025, .15), (.06, .165), (.055, .20), (0, .21)], L.mat("ptk", (.03, .03, .025), .5), PL, n=30)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        k = ease(seg(u, .10, .35))
        x = lerp(-.9, -.15, ease(seg(u, 0, .3)))
        bu(T, t, lt, b, x, 0, lerp(.9, .25, k), z=h0 + .03 * abs(math.sin(lt * 9)) * (1 - k), look=(.5, lerp(.1, .5, k)), wide=.9, brow=.8, arms=(1.0, lerp(1.4, 2.35, k)), tilt=.06 * math.sin(lt * 3), blink=lt - 1.9)
        L.visor(0)
        PL.location = (x + .62, -.10, h0 + lerp(.85, 1.42, k) + .02 * math.sin(lt * 5))
        PL.rotation_euler = (lerp(.3, 1.15, k), .10 * math.sin(lt * 2), .3)
        cam((lerp(-1.3, .4, u), lerp(-3.5, -3.1, u), h0 + lerp(1.2, 1.65, u)), (.10, 0, h0 + lerp(1.05, 1.18, u)), 29, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_deep(S, T):
    """Its lid is the water itself, more than two hundred metres. A cut through the lake: we sink past sheet after sheet of water, each one darker, until at the very bottom stand two tiny lights: that is us."""
    K.world((.004, .012, .010), 1)
    n = 13
    C_ = [(.10, .60, .42), (.004, .060, .060)]
    H = 26.
    SH = []
    for i in range(n):
        q = i / (n - 1)
        c = [lerp(a, b, q ** .7) for a, b in zip(*C_)]
        m = K.pbr("sh%d" % i, c, .18, coat=.5, alpha=.62, emit=c, es=1.0)
        z = H - i * 2.0
        nx = 60
        v = [(lerp(-9, 9, a / (nx - 1)), y, z + dz) for dz, y in ((0, -.4), (0, 9), (-1.86, -.4)) for a in range(nx)]
        f = [(a, a + 1, nx + a + 1, nx + a) for a in range(nx - 1)] + [(a, 2 * nx + a, 2 * nx + a + 1, a + 1) for a in range(nx - 1)]
        SH.append((K.mesh("sh", v, f, m), np.array(v), z, nx))
    er = K.pbr("ert", (.16, .085, .035), .95, bump=1., bscale=2.2, col2=(.07, .045, .02), cscale=.7)
    for s in (-1, 1):
        v, nz = [], 50
        for j in range(nz):
            z = lerp(-3, H + 3.5, j / (nz - 1))
            w = 1.9 + 1.7 * max(0, (z / H)) ** .7 + .35 * K.fbm(z * .5, s * 3, 1, 4)
            v += [(s * w, -.6, z), (s * 12, -.6, z), (s * (w - .3), 9, z)]
        K.mesh("ert", v, [(3 * j, 3 * j + 1, 3 * j + 4, 3 * j + 3) for j in range(nz - 1)] + [(3 * j, 3 * j + 2, 3 * j + 5, 3 * j + 3) for j in range(nz - 1)], er)
    K.mesh("ert", [(-12, -.6, .0), (12, -.6, .0), (12, 9, .0), (-12, 9, .0), (-12, -.6, -4), (12, -.6, -4)], [(0, 1, 2, 3), (0, 4, 5, 1)], er)
    K.light("SUN", (0, 0, 5), 1.6, (1, .90, .62), .1, (0, 1.2, 0)).visible_glossy = False
    K.light("AREA", (0, -6, 26), 700, (.7, 1, .8), 6, (0, 0, 22)).visible_glossy = False
    LP = K.light("POINT", (.0, -2.6, 1.7), 170, (1, .62, .24), .1)
    LP.visible_glossy = False
    H_.gradient((0, 40, H - 8), (160, 40), [(0, (.45, .70, .50)), (.4, (.16, .56, .52)), (1, (.02, .28, .38))], 1.)
    b, z_ = L.burghi(), dive((.42, -1.35, 0), -.2)
    q = np.random.default_rng(2)
    D = W.Dots(260, (.8, 1, .75), .45, "mot")
    X = q.uniform((-3, -.9, .2), (3, -.5, H - .5), (260, 3))
    D.set(X, np.full(260, .012))

    def anim(t, lt, u):
        e = ease(seg(u, .02, .90))
        for i, (o, v, z, nx) in enumerate(SH):
            P = v.copy()
            P[:, 2] += .05 * np.sin(v[:, 0] * 1.2 + t * 1.2 + i) * (1.2 - i / n)
            o.data.vertices.foreach_set("co", P.astype(np.float32).ravel())
            o.data.update()
        zc = lerp(H + 1.2, 1.35, e)
        bu(T, t, lt, b, -.42, -1.35, .2, z=0, look=(0, .9), wide=.9, brow=.8, nod=-.2, arms=(1.2, 1.2), blink=9)
        L.visor(1)
        zi(T, t, z_, (.30, -.34, 1.05, -.8, .4), None, 1, brows=.3, pitch=-.12, blink=9)
        cam((lerp(1.6, -.3, e), lerp(-11.5, -5.2, e), zc), (0, 0, lerp(H - 1.2, 1.15, e)), 29, roll=.05 * math.sin(PI * u * 2))
        return {}
    return anim


def s_heavy(S, T):
    """Water that locks up water! In his claws over his head a great cube of dark water; it gets heavier and heavier, his rolls are pressed flat; under him a small one that cannot get out."""
    inside(1.05)
    b = L.burghi()
    m = K.pbr("cub", (.01, .24, .20), .06, coat=1., alpha=.62, emit=(.01, .30, .24), es=.15)
    C1 = K.prim("cube", "cub", m, None, loc=(0, .2, 2.3), scale=(.80, .55, .42), size=2, bevel=.09)
    s = Sleeper((.02, -.62, .18), .17, 3)
    B = bpy.data.objects["b_body"]
    s0 = tuple(B.scale)

    def anim(t, lt, u):
        k = ease(seg(u, .20, .80))
        w = .015 * math.sin(lt * 31) * k
        bu(T, t, lt, b, 0 + w, .2, .06, z=0, look=(.1, .7 - 1.3 * seg(u, .6, .75)), wide=1., brow=.9, arms=(2.75, 2.75), shake=k, blink=lt - 1.2)
        L.visor(1)
        b.scale = (1 + .10 * k, 1 + .10 * k, 1 - .20 * k)
        C1.location = (w, .2, lerp(2.62, 2.10, k) + .4)
        C1.rotation_euler = (0, .05 * math.sin(lt * 2.4), .05)
        s.set(t)
        cam((lerp(-1.2, .8, u), lerp(-3.2, -2.9, u), lerp(1.0, 1.35, u)), (0, 0, lerp(1.72, 1.52, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def balloon_mat(i):
    c = ((.90, .30, .015), (.03, .42, .26), (.94, .58, .04), (.02, .30, .34), (.55, .10, .02))[i % 5]
    return L.mat("bln%d" % (i % 5), c, .22, coat=.8, sss=.25)


def s_twenty(S, T):
    """At the bottom each litre may carry about twenty litres of gas. On a stone a one-litre jug; Ziad opens it: out swells a balloon, and one more, and one more... twenty, the jug vanishes under them."""
    W_ = L.Country("day", c=(-1, 12), r=(11, 9), seed=10., grass=800, clear=((-3, 3), (-9, 2.6)))
    h0 = W_.h(0, 0)
    z = L.ziad((-.95, .10, W_.h(-.95, .1)), .50)
    ST = R.rock(None, .42, 12, (.17, .19, .13), sub=4)
    ST.location, ST.scale = (.35, -.10, h0 + .22), (1.1, .9, .85)
    FL = L.Flask((.35, -.12, h0 + .56), .80)
    FL.cap.location = (.34, -.10, .0)
    q = random.Random(4)
    BL = []
    P = []
    for i in range(20):
        a, ring = i * 2.4, (0 if i < 5 else 1 if i < 12 else 2)
        d = (.17, .34, .46)[ring] * q.uniform(.75, 1.05)
        P.append(Vector((.35 + d * math.cos(a) * 1.25, -.10 + d * .75 * math.sin(a), h0 + 1.02 + (.42 - .10 * ring) * q.uniform(.6, 1.6) + .16 * (i % 4))))
    for _ in range(80):                                                             # push them apart
        for i in range(20):
            for j in range(i):
                d = P[i] - P[j]
                g = d.length or 1e-3
                if g < .30:
                    P[i] += d / g * (.30 - g) * .5
                    P[j] -= d / g * (.30 - g) * .5
    for i in range(20):
        E = K.empty("bl", (0, 0, 0))
        K.prim("uv_sphere", "bl", balloon_mat(i), E, radius=.150, scale=(1, 1, 1.12), segments=44, ring_count=30)
        K.prim("cone", "bl", balloon_mat(i), E, loc=(0, 0, -.178), radius1=.028, radius2=.006, depth=.034, vertices=18)
        BL.append(E)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        FL.set(t, .8)
        m = Vector((.35, -.12, h0 + .86))
        for i, E in enumerate(BL):
            a = .12 + .040 * i
            k = seg(u, a, a + .085)
            e = 1 + 2.2 * (k - 1) ** 3 + 1.2 * (k - 1) ** 2
            p = m.lerp(P[i], e) + Vector((.012 * math.sin(t * 2 + i), 0, .015 * math.sin(t * 2.4 + i * 2)))
            E.location, E.scale = p, (max(1e-3, seg(k, 0, .7) * (1 + .10 * math.sin(k * 9) * (1 - k))),) * 3
            E.rotation_euler = (0, .3 * math.sin(i * 3.1), 0)
        lb = seg(u, .12, .9)
        zi(T, t, z, (.42, -.42, 1.02, -.6, .5), (-.32, -.36, lerp(1.0, 1.25, lb), -.9, .4), ease(seg(lt, 0, .35)), brows=.3 + .5 * lb, yaw=.20, pitch=lerp(.15, -.06, lb), lean=-.05 * lb, blink=lt - 1.6)
        cam((lerp(-.5, .8, u), lerp(-3.1, -3.6, u), h0 + lerp(1.15, 1.45, u)), (lerp(-.10, -.12, u), 0, h0 + lerp(1.05, 1.25, u)), 30, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_stuff(S, T):
    """Twenty in one?! How did they get in? He tries to push them back: sits on the pile, presses, one jumps out on the left, he stuffs it, two jump out on the right."""
    W_ = L.Country("day", c=(1, 12), r=(11, 9), seed=10., grass=800, clear=((-3, 3), (-9, 2.6)))
    h0 = W_.h(0, 0)
    b = L.burghi()
    BX = K.empty("jar", (0, -.05, h0))
    V.lathe("jr", [(0, .0), (.34, .0), (.37, .03), (.38, .40), (.36, .46), (.385, .47), (.385, .50)], L.mat("jrg", (.75, 1, .85), .02, coat=1., alpha=.16), BX, n=70).visible_shadow = False
    q = random.Random(6)
    BL = []
    for i in range(20):
        E = K.empty("bl", (0, 0, 0))
        K.prim("uv_sphere", "bl", balloon_mat(i), E, radius=.150, scale=(1, 1, 1.06), segments=44, ring_count=30)
        BL.append((E, i * 2.4, q.uniform(.2, 1), q.uniform(0, 6)))

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        a = math.sin(lt * 5.5)
        pr = max(0, a)
        for i, (E, g, d, p) in enumerate(BL):
            if i < 7:                                                               # in the jar
                c = Vector((.20 * math.cos(g), -.05 + .18 * math.sin(g), h0 + .17 + .10 * (i % 3) - .04 * pr))
                s = 1 - .10 * pr
            elif i < 15:                                                            # under him, squeezed
                c = Vector((.40 * math.cos(g), -.08 + .34 * math.sin(g), h0 + .56 + .10 * (i % 2) - .07 * pr))
                s = 1 + .06 * pr
            else:                                                                   # escape in turns
                sd = 1 if i % 2 else -1
                k = (lt * .62 + (i - 15) * .23) % 1
                c = Vector((sd * (.40 + 1.0 * k), -.18 - .15 * k, h0 + .62 + 1.35 * k - 1.5 * k * k + .05 * i % .1))
                s = min(1, k * 6 + .4)
            E.location, E.scale = c, (s, s, s * (1 - .22 * pr * (i < 15)))
            E.rotation_euler = (0, .4 * math.sin(p + t), 0)
        bu(T, t, lt, b, .02 * math.sin(lt * 11), .02, .10 * a, z=h0 + .62 - .09 * pr, look=(.8 * a, -.5), wide=1., brow=.9 * a, arms=(1.0 + .5 * pr, 1.5 - .5 * pr), tilt=.10 * a, blink=9)
        L.visor(0)
        cam((lerp(1.1, -.8, u), lerp(-3.9, -3.5, u), h0 + lerp(1.0, 1.45, u)), (0, 0, h0 + lerp(1.12, 1.18, u)), 28, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_ages(S, T):
    """Very slowly, in hundreds of years. Sun and moon go over the lake like a swing, trees grow, fall and grow again; and down in the cut a drop of gold rises, and one more, and the bottom begins to shine."""
    K.world((.05, .075, .06), 1)
    sk = H_.gradient((0, 40, -8), (150, 44), [(0, (.40, .62, .44)), (.4, (.14, .48, .44)), (1, (.02, .22, .30))], 1.)
    SU = K.light("SUN", (0, -2, 5), 2., (1, .84, .55), .05, (0, 0, 0))
    K.light("AREA", (0, -9, 3), 420, (.6, 1, .8), 5, (0, 0, 0)).visible_glossy = False
    SU.visible_glossy = False
    h = lambda x: .9 + 1.5 * seg(abs(x), 4.2, 6.5) + .5 * K.fbm(x * .4, 2, 1, 4)
    fl = lambda x: -4.4 + 4.6 * seg(abs(x), 1.6, 4.4) ** 1.7
    er = K.pbr("ert", (.17, .085, .035), .95, bump=1., bscale=2.2, col2=(.08, .045, .02), cscale=.7)
    gr = K.pbr("grc", (.06, .26, .04), .95, bump=.8, bscale=6, col2=(.16, .32, .04), cscale=.8)
    n = 160
    X = np.linspace(-13, 13, n)
    top = [h(x) if abs(x) > 4.4 else fl(x) for x in X]
    K.mesh("ert", [(x, 0, z) for x, z in zip(X, top)] + [(x, 0, -9) for x in X], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], er)
    K.mesh("grc", [(x, 0, max(z, -.2)) for x, z in zip(X, top)] + [(x, 14, 1.2 + 2.6 * (.5 + K.fbm(x * .15, 3, 2, 4)) + .3) for x in X], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], gr)
    wt = K.pbr("wtc", (.01, .22, .20), .12, coat=.4, alpha=.80, emit=(.01, .24, .20), es=.30)
    xs = np.linspace(-4.4, 4.4, 70)
    K.mesh("wtc", [(x, -.02, 0) for x in xs] + [(x, -.02, min(-.001, fl(x))) for x in xs] + [(x, 7, 0) for x in xs], [(i, i + 1, 70 + i + 1, 70 + i) for i in range(69)] + [(i, i + 1, 140 + i + 1, 140 + i) for i in range(69)], wt)
    sun = K.prim("uv_sphere", "suu", K.pbr("suu", (1, .7, .2), .5, emit=(1, .62, .14), es=4.), None, radius=1.2, segments=40, ring_count=26)
    moo = K.prim("uv_sphere", "mon", K.pbr("mon", (.9, .9, .7), .8, emit=(.9, .9, .62), es=1.6), None, radius=.9, segments=40, ring_count=26)
    TR = []
    q = random.Random(3)
    for i in range(12):
        x = (-1 if i % 2 else 1) * q.uniform(5.0, 10.5)
        TR.append((L.flattree((x, q.uniform(.7, 3.5), h(x) - .1), 1., i), q.uniform(0, 1), q.uniform(.7, 1.15)))
    D = W.Dots(420, (1, .60, .10), 2.4, "gld")
    r = np.random.default_rng(5)
    gx, gp, gz = r.normal(0, 1, 420) * .95, np.sort(r.uniform(0, 1, 420)), r.uniform(0, 1, 420)
    LI = K.light("POINT", (0, -1.0, -3.4), 0, (1, .55, .12), .4)
    LI.visible_glossy = False

    def anim(t, lt, u):
        c = lt * 1.15
        a = 2 * PI * c
        sun.location, moo.location = (12 * math.sin(a), 30, 13 * math.cos(a) + .5), (-12 * math.sin(a), 30, -13 * math.cos(a) + .5)
        dy = seg(math.cos(a), -.25, .35)
        SU.data.energy, SU.data.color = lerp(.45, 2.2, dy), (lerp(.55, 1, dy), lerp(.95, .84, dy), lerp(.80, .55, dy))
        for m in (sk.active_material,) if hasattr(sk, "active_material") else ():
            for nd in m.node_tree.nodes:
                if nd.type in ("EMISSION",):
                    nd.inputs["Strength"].default_value = lerp(.18, 1., dy)
        for E, p, s in TR:
            k = (p + lt * .30) % 1
            E.scale = (s * max(1e-3, seg(k, 0, .55)) * (1 - seg(k, .93, 1)),) * 3
            E.rotation_euler = (0, 1.45 * seg(k, .84, .93) ** 2, 0)
        k = np.clip((u * 1.12 - gp) / .10, 0, 1)
        x = gx * (.5 + .9 * gz)
        z = np.array([fl(v) for v in x]) + .06 + 1.5 * gz ** 1.4
        D.set(np.stack([x, np.full(420, -.12), lerp(-7.5, 0, k) * (1 - k) + z * k + (1 - k) * 0], 1), .038 * np.minimum(1, k * 5))
        LI.data.energy = 60 * u
        cam((lerp(-2.4, 1.4, u), lerp(-15.5, -13.5, u), lerp(2.4, 1.4, u)), (0, 0, lerp(.7, .1, u)), 28, roll=lerp(.04, -.04, u))
        return {}
    return anim
