"""FILM 7, scene 3: inside the tree. Every ring is a year, and they walk through the years on foot.

Lines: 0 Z come. we are going in | 1 B where to? into... the tree?! | 2 Z every ring, a year | 3 B and why two colours? | 4 Z light, when it grows fast. and dark, at the end of summer | 5 B and in winter? | 6 Z it sleeps | 7 B I love this tree! |
8 Z a wide ring: a year of rain. a thin ring: a year of thirst | 9 B and these rings? they are thinner than a hair! | 10 Z a long thirst. but it did not give up | 11 B it is writing its memoirs! | 12 Z and it does not know how to lie
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import sea5 as Z5
    import space3 as S3
    import villa as V
    import wood as O
    from f402_crowd import place
    from f702_drill import alp
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_fall",)
SOURCES = [(2, 4, "UCAR"), (8, 10, "UCAR")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_door)), dict(t0=w(1) - .3, f=live(s_fall)), dict(t0=w(2) - .3, f=live(s_year)), dict(t0=w(3) - .3, f=live(s_two)), dict(t0=w(4) - .3, f=live(s_cells)), dict(t0=w(5) - .3, f=live(s_winter)),
            dict(t0=w(6) - .3, f=live(s_sleep)), dict(t0=w(7) - .3, f=live(s_love)), dict(t0=w(8) - .3, f=live(s_rain)), dict(t0=w(9) - .3, f=live(s_thin)), dict(t0=w(10) - .3, f=live(s_thirst)),
            dict(t0=w(11) - .3, f=live(s_memoir)), dict(t0=w(12) - .3, f=live(s_truth))]


PALE, DARK = (.90, .58, .26), (.30, .10, .030)


def canyon(seed=1., R0=7., n=17, wide=(.32, 1.0), step=.18, valley=(-1.1, 1.1), arc=(.12, .88), tall=2.2):
    """Year walls seen from inside: big curved terraces, pale and dark in turn, that rise away from the path at y = 0.
    The centre of the tree is behind the camera at y = -R0. Returns the list of (y in front, y at the back, height)."""
    q = random.Random(int(seed * 11))
    m = [K.pbr("cyp%d" % i, tuple(c * k for c in PALE), .7, bump=.45, bscale=9, sss=.12, col2=tuple(min(1, c * k * 1.15) for c in PALE), cscale=2.) for i, k in enumerate((1, .90, 1.08))]
    d = K.pbr("cyd", DARK, .75, bump=.6, bscale=11, col2=(.42, .16, .05), cscale=3.)
    N_, out, y, z = 90, [], valley[1], .05

    def band(r0, r1, z0, z1, mat):
        v = []
        for i in range(N_ + 1):
            a = lerp(arc[0] * PI, arc[1] * PI, i / N_)
            w = .10 * math.sin(a * 5 + seed) + .05 * math.sin(a * 13 + seed * 2)
            for r, zz in ((r0, z0 - .6), (r0, z1 - .04), (r0 + .05, z1), (r1 - .03, z1), (r1 + .02, z1 - .05)):
                v.append(((r + w) * math.cos(a), (r + w) * math.sin(a) - R0, zz))
        K.mesh("cy", v, [((i + 1) * 5 + j, i * 5 + j, i * 5 + j + 1, (i + 1) * 5 + j + 1) for i in range(N_) for j in range(4)], mat)
    for k in range(n):
        g = q.uniform(*wide)
        band(R0 + y, R0 + y + g, z - .3, z, m[k % 3])
        out.append((y, y + g, z))
        z2 = z + step * q.uniform(.7, 1.5)
        band(R0 + y + g, R0 + y + g + .16, z, z2, d)
        y, z = y + g + .16, min(tall * 2, z2 - .06 if k % 4 else z2 + .10)
    K.prim("cube", "gd", rings_floor(R0), None, loc=(0, 0, -.02), scale=(14, 6, .02), size=2)
    return out


def rings_floor(R0=7.):
    return O.rings("flw", 1.9, seed=2., wob=.03, off=(0, R0), light=(.80, .48, .19), dark=(.34, .12, .035), coat=.15, bump=.5)


def glow_in(tgt=(0, 0, 1), k=1.):
    """Inside the wood everything is lit as if by honey."""
    K.world((.42, .20, .07), .75 * k)
    K.light("AREA", (-3.4, -3.8, 3.8), 230 * k, (1, .78, .50), 1.3, tgt)
    K.light("AREA", (3.8, -2.4, 2.6), 95 * k, (.32, .75, .85), 1.5, tgt)
    K.light("AREA", (.5, 3.4, 5.2), 330 * k, (1, .56, .22), 1.8, (0, 2, .5))


def s_door(S, T):
    """There is a small door in the stump. Of course there is."""
    h = alp(1., 7.)
    E, m = O.stump((0, 1.75, 0), 2.1, 1.75, 5., 40.)
    dr = K.empty("dr", (-.42, -1.66, .02))
    wd, go = K.pbr("dor7", (.05, .30, .28), .5, coat=.4, bump=.3, bscale=8), K.pbr("gol", (1, .66, .22), .22, 1.)
    fr = K.pbr("dfr", (.62, .30, .10), .6, bump=.4, bscale=9)
    n = 24

    def arch(w, hh, y, mat, par, th=.05, x0=0.):
        P = [(-w, 0), (w, 0)] + [(w * math.cos(PI * i / n), hh - w + w * math.sin(PI * i / n)) for i in range(n + 1)]
        v = [(x + x0, y, z) for x, z in P] + [(x + x0, y - th, z) for x, z in P]
        c = len(P)
        return K.mesh("ar", v, [tuple(range(c)), tuple(range(2 * c - 1, c - 1, -1))] + [(i, (i + 1) % c, c + (i + 1) % c, c + i) for i in range(c)], mat, par, smooth=False)
    K.empty("x")
    F = K.empty("df", (0, -1.60, .0))
    arch(.60, 1.62, .55, fr, F, .75)
    arch(.47, 1.48, -.205, K.pbr("lgt", (1, .70, .30), .5, emit=(1, .46, .10), es=.95), F, .01)
    D = K.empty("dh", (-.47, -1.84, 0))
    arch(.46, 1.46, 0, wd, D, .05, .47)
    K.prim("uv_sphere", "k", go, D, loc=(.80, -.08, .72), scale=(.045, .045, .045))
    for z in (.35, 1.1):
        K.prim("cube", "k", go, D, loc=(.16, -.055, z), scale=(.16, .008, .025), size=2, bevel=.005)
    L = K.light("AREA", (0, -1.95, .8), 0, (1, .62, .24), .7, (0, -4, .6))
    z, b = O.ziad((-1.12, -2.0, 0), .5), O.burghi()

    def anim(t, lt, u):
        k = ease(seg(lt, .35, .85))
        D.rotation_euler.z = -1.9 * k
        L.data.energy = 130 * k
        hands(z, HANG, ((lerp(.30, .44, k), -.38, lerp(.95, 1.22, k), .1, .8), (-.32, -.28, 1.0, .2, .4)), ease(seg(lt, .05, .3)))
        K.face(z, brows=.8, lids=0, jaw=T.amp(t, "Z"), yaw=lerp(.45, -.1, ease(seg(lt, .9, 1.2))), blink=lt - 1.2)
        S3.wear(z)
        place(b, .98, -2.35, 0, lerp(-2.4, -1.2, ease(seg(lt, .8, 1.1))))
        C.act(t, 0, look=(-.7, .1), wide=.7, brow=-.4, tilt=.08, arms=(.8, .8), blink=lt - 1.0)
        cam((lerp(1.9, -.2, ease(u)), lerp(-5.8, -6.4, u), lerp(2.3, 1.35, u)), (lerp(.1, 0, u), -1.4, lerp(1.1, 1.0, u)), 27, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_fall(S, T):
    """Down through the years: hoops of wood fly past, summers and winters, and a hat that stays on out of politeness."""
    K.world((.30, .12, .04), 1.)
    m = [K.pbr("cyp%d" % i, tuple(c * k for c in PALE), .7, bump=.45, bscale=9, sss=.12) for i, k in enumerate((1, .85, 1.1))]
    d = K.pbr("cyd", DARK, .75, bump=.6, bscale=11)
    H = []
    for i in range(34):
        E = K.empty("hp", (0, 0, 0))
        r = 2.15 + .25 * math.sin(i * 1.7)
        K.prim("torus", "h", m[i % 3] if i % 2 else d, E, scale=(1, 1, 1.5 if i % 2 else .9), major_radius=r, minor_radius=.36, major_segments=70, minor_segments=18)
        H.append((E, i))
    K.light("POINT", (0, 0, -7), 900, (1, .62, .22), 1.)
    K.light("AREA", (-1.2, -1.6, 4), 170, (1, .82, .60), 1., (0, 0, 0))
    K.light("AREA", (1.6, 1.0, 3), 70, (.3, .8, .9), 1., (0, 0, 0))
    b = O.burghi()
    LV = O.Leaves(26, ((-1.6, 1.6), (-1.6, 1.6), (-5, 4)), 3, .07, -3.5)

    def anim(t, lt, u):
        for E, i in H:
            z = -14 + ((i * .62 + lt * 7.5) % 21.08)
            E.location = (.35 * math.sin(z * .5 + lt), .35 * math.cos(z * .4), z)
            E.rotation_euler = (.12 * math.sin(i), .12 * math.cos(i * 2), 0)
            E.hide_render = z > 2.7
            for o in E.children:
                o.hide_render = z > 2.7
        LV.move(t, 0)
        b.location = (.25 * math.sin(lt * 2), .15, -.2)
        b.rotation_euler = (-.75 + .25 * math.sin(lt * 2.4), .35 * math.sin(lt * 1.9), lt * 1.1)
        C.act(t, T.amp(t, "B"), look=(.6 * math.sin(lt * 4), .5), wide=1, brow=-.8, tilt=.2 * math.sin(lt * 5), nod=-.2, arms=(2.3 + .5 * math.sin(lt * 12), 2.3 - .5 * math.sin(lt * 12)), blink=9)
        cam((.5 * math.cos(lt * .8), -.95, 3.3), (0, 0, lerp(.6, .2, u)), 23, roll=lerp(-.5, .5, u))
        return {}
    return anim


def s_year(S, T):
    """A landscape made of years. He crosses one with every step, and it lights up under his shoe."""
    Y = canyon(1.)
    glow_in((0, .5, 1))
    z, b = O.ziad((-.1, .2, 0), .2), O.burghi()
    a, c = max(.5, T.w(2, 1) - T.w(2) + .3), max(1., T.we(2) - T.w(2) + .3)
    em = K.pbr("gln", (1, .75, .3), .5, emit=(1, .62, .18), es=1.8)
    gl = []
    for k in range(4):
        r0, r1, zz = Y[k][0] + 7., Y[k][1] + 7., Y[k][2]
        v = []
        for i in range(61):
            an = lerp(.2 * PI, .8 * PI, i / 60)
            w = .10 * math.sin(an * 5 + 1) + .05 * math.sin(an * 13 + 2)
            v += [((r1 + w - .07) * math.cos(an), (r1 + w - .07) * math.sin(an) - 7., zz + .02), ((r1 + w - .015) * math.cos(an), (r1 + w - .015) * math.sin(an) - 7., zz + .02)]
        o = K.mesh("gl", v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(60)], em)
        o.modifiers.new("t", "SOLIDIFY").thickness = .035
        gl.append(o)

    def anim(t, lt, u):
        for k, o in enumerate(gl):
            o.hide_render = lt < .35 + .32 * k
            o.scale = (1, 1, 1)
        k = ease(seg(lt, .1, .5))
        hands(z, HANG, ((lerp(.36, .62, k), -.20, lerp(1.1, 1.36, k), .1, .8), (lerp(-.36, -.62, k), -.20, lerp(1.1, 1.36, k), .1, .8)), k)
        K.face(z, brows=.7, lids=.03, jaw=T.amp(t, "Z"), yaw=.2 * math.sin(lt * 1.4), blink=lt - 1.1)
        S3.wear(z)
        place(b, 1.15, -.25, 0, lerp(-.2, -2.2, ease(u)))
        C.act(t, 0, look=(-.4, .5), wide=.9, brow=-.2, tilt=.08 * math.sin(lt * 3), nod=-.15, arms=(1.0, 1.0), blink=lt - .8)
        q = ease(u)
        cam((lerp(-2.4, .6, q), lerp(-3.6, -5.6, q), lerp(.7, 2.6, q)), (lerp(.0, .15, q), 1.2, lerp(1.15, 1.25, q)), 25, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_two(S, T):
    """Cream, caramel. Cream, caramel. He has questions, and a spoon."""
    glow_in((0, 0, 1), .9)
    pl, dk = K.pbr("cyp9", PALE, .6, bump=.45, bscale=6, sss=.2, col2=(1, .72, .40), cscale=1.5), K.pbr("cyd9", DARK, .6, bump=.6, bscale=8, col2=(.46, .17, .05), cscale=2)
    for i, x in enumerate((-2.9, -1.75, -.72, .55, 1.65, 2.8)):
        m = pl if i % 2 else dk
        o = K.prim("cube", "wa", m, None, loc=(x, 1.05, 1.3), scale=((.62, .50)[i % 2 == 0], .45, 1.9), bevel=.12, size=2)
        o.scale.x = .64 if i % 2 else .46
    K.prim("cube", "fl", rings_floor(6.), None, loc=(0, 0, -.02), scale=(12, 6, .02), size=2)
    b = O.burghi()
    sp = K.empty("spn", (0, 0, 0))
    st = K.pbr("rls", (.75, .76, .80), .18, 1.)
    K.tube("s", [(0, 0, -.16), (0, 0, .10)], .011, st, sp)
    K.prim("uv_sphere", "s", st, sp, loc=(0, 0, .15), scale=(.045, .018, .062))

    def anim(t, lt, u):
        s = 1 if int(lt / .42) % 2 else -1
        q = seg(lt % .42, 0, .12)
        x = lerp(-s, s, ease(q)) if lt > .42 else lerp(0, s, ease(q))
        place(b, .28 * x - .08, -.05, .05 * math.sin(PI * q), .85 * x)
        C.act(t, T.amp(t, "B"), look=(.8 * x, .2), wide=.6, brow=-.2, tilt=.12 * x, arms=(1.4, 1.75), blink=9)
        O.hold(sp, .06, .3 * x)
        cam((lerp(-.9, .8, ease(u)), lerp(-3.4, -2.7, ease(u)), lerp(.8, 1.25, u)), (0, .1, lerp(1.05, 1.12, u)), 26, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_cells(S, T):
    """The secret of the two colours: big airy rooms in spring, small thick-walled ones in the last days of summer."""
    K.world((.16, .07, .03), 1.)
    K.light("AREA", (-3.2, -4.0, 4.2), 270, (1, .84, .60), 1.4, (0, 0, 1.4))
    K.light("AREA", (3.8, -2.4, 2.6), 110, (.35, .80, .90), 1.5, (0, 0, 1.4))
    K.light("AREA", (0, 3.0, 3.8), 260, (1, .52, .20), 1.6, (0, 0, 1.4))
    pm = [K.pbr("clp%d" % i, c, .35, sss=.35, coat=.5) for i, c in enumerate(((1, .74, .40), (.98, .66, .32), (1, .80, .50)))]
    dm = [K.pbr("cld%d" % i, c, .45, sss=.1, coat=.4) for i, c in enumerate(((.36, .11, .03), (.28, .08, .025)))]
    CE, q = [], random.Random(4)

    def cell(x, z, r, wall, mat, order):
        E = K.empty("ce", (x, .35, z))
        n = 6
        P = [(math.cos(PI / 3 * i + PI / 6), math.sin(PI / 3 * i + PI / 6)) for i in range(6)]
        v = []
        for y in (-.30, .30):
            for k in (r * .97, r * (1 - wall)):
                v += [(k * a, y, k * b) for a, b in P]
        f = []
        for i in range(n):
            j = (i + 1) % n
            f += [(i, j, n + j, n + i), (2 * n + j, 2 * n + i, 3 * n + i, 3 * n + j), (i, 2 * n + i, 2 * n + j, j), (n + j, 3 * n + j, 3 * n + i, n + i)]
        o = K.mesh("c", v, f, mat, E, smooth=False)
        b = o.modifiers.new("b", "BEVEL")
        b.width, b.segments = r * .10, 3
        CE.append((E, order))
    x, k = -2.75, 0
    for c in range(7):                                                                   # spring: 7 columns of big rooms
        r = .29
        for j in range(7):
            cell(x + c * r * 1.76, .28 + j * r * 1.53 * 1.02 + 0, r, .17, pm[(c + j) % 3], c / 7 + .03 * j)
            CE[-1][0].location.x += (j % 2) * r * .87
        k += 1
    x = -2.75 + 7 * .29 * 1.76 + .10
    for c in range(8):                                                                   # the end of summer: small rooms, fat walls
        r = .155
        for j in range(13):
            cell(x + c * r * 1.76, .20 + j * r * 1.55, r, .52, dm[(c + j) % 2], c / 8 + .02 * j)
            CE[-1][0].location.x += (j % 2) * r * .87
            CE[-1] = (CE[-1][0], 10 + CE[-1][1])
    K.prim("cube", "fl", K.pbr("flc", (.20, .08, .03), .35, coat=.5), None, loc=(0, 0, -.05), scale=(12, 6, .05), size=2)
    z = O.ziad((2.05, -.55, 0), -.45)
    n = len(T.lines[4]["words"])
    m2 = next((i for i, w in enumerate(T.lines[4]["words"]) if i >= 3 and i >= n - 5), 3)
    a2 = T.w(4, min(n - 1, 4)) - T.w(4) + .1

    def anim(t, lt, u):
        for E, o in CE:
            s = (.25 + 1.0 * o) if o < 5 else (a2 + 1.1 * (o - 10))
            k = seg(lt, s, s + .30)
            E.scale = (max(1e-3, ease(k) * (1 + .25 * math.sin(PI * k))),) * 3
            E.rotation_euler.y = .8 * (1 - ease(k))
        k = ease(seg(lt, .2, .6))
        g = ease(seg(lt, a2, a2 + .3))
        hands(z, HANG, ((.36, -.32, 1.08, .2, .5), (lerp(-.40, -.62, k), -.34, lerp(1.05, 1.62, k) - .30 * g, .1, .8)), ease(seg(lt, .1, .4)))
        K.face(z, brows=.6, lids=.05, jaw=T.amp(t, "Z"), yaw=lerp(-.45, .05, .5 + .5 * math.sin(lt * 1.3)), blink=lt - 1.7)
        S3.wear(z)
        q = ease(u)
        cam((lerp(-2.6, .8, q), lerp(-3.6, -5.2, q), lerp(1.0, 1.7, q)), (lerp(-1.3, .0, q), .2, lerp(1.25, 1.30, q)), 26, roll=lerp(-.07, .05, u))
        return {}
    return anim


class Snow:
    def __init__(self, n, box, seed=2):
        q = random.Random(seed)
        m = K.pbr("snw7", (.95, .98, 1), .8, sss=.3, emit=(.8, .9, 1), es=.25)
        self.b, self.O = box, [(K.prim("ico_sphere", "sn", m, None, subdivisions=2, radius=q.uniform(.012, .030)), [q.random() for _ in range(3)]) for _ in range(n)]

    def move(self, t):
        (x0, x1), (y0, y1), (z0, z1) = self.b
        for o, q in self.O:
            k = (t * (.22 + .1 * q[0]) + q[2]) % 1
            o.location = (lerp(x0, x1, q[0]) + .2 * math.sin(t * 1.4 + q[1] * 9), lerp(y0, y1, q[1]), lerp(z1, z0, k))


def s_winter(S, T):
    """Winter arrives inside the tree, and he has already found the scarf."""
    canyon(3., 7., 12, (.4, .9))
    K.world((.16, .30, .46), .85)
    K.light("AREA", (-3.4, -3.8, 3.4), 130, (.72, .86, 1), 1.4, (0, 0, 1))
    K.light("AREA", (3.2, -2.4, 2.2), 110, (1, .62, .34), 1.2, (0, 0, 1))
    K.light("AREA", (.5, 3.4, 4.6), 260, (.50, .75, 1), 1.8, (0, 1, .5))
    b = O.burghi()
    s = V.scarf(bpy.data.objects["b_body"], .30, .10, (.95, .42, .02), "bs", 1.0)
    SN = Snow(120, ((-3, 3), (-1.8, 3), (0, 3.2)))
    sw = K.pbr("snc", (.92, .96, 1), .7, sss=.4)
    q = random.Random(2)
    for i in range(16):
        K.prim("ico_sphere", "sd", sw, None, loc=(q.uniform(-3, 3), q.uniform(.75, 1.3), .02), scale=(1.5, .8, .45), subdivisions=4, radius=q.uniform(.15, .32))

    def anim(t, lt, u):
        SN.move(t)
        place(b, .05, -.15, 0, .25 * math.sin(lt * 1.5))
        C.act(t, T.amp(t, "B"), look=(.3, .8), wide=.4, brow=-.8, tilt=.03 * math.sin(lt * 40), nod=-.05, arms=(1.55 + .05 * math.sin(lt * 40), 1.55 + .05 * math.sin(lt * 40)), blink=lt - .8, shake=.6)
        cam((lerp(1.2, -.5, ease(u)), lerp(-3.0, -2.6, u), lerp(.75, 1.2, u)), (0, 0, lerp(1.0, 1.08, u)), 27, roll=lerp(.08, -.06, u))
        return {}
    return anim


def sleeper(loc=(0, 0, 0), s=1.):
    """The tree in winter: a nightcap, a blanket of snow, two eyelids."""
    TR = O.bristle(loc, s, 2, .5)
    f = K.empty("fc", (loc[0] + .10 * s, loc[1] - .40 * s, 1.12 * s))
    f.scale = (s,) * 3
    brk = K.pbr("lid", (.40, .27, .13), .9, bump=.8, bscale=14)
    for q in (-1, 1):
        K.prim("uv_sphere", "e", brk, f, loc=(.13 * q, .05, 0), scale=(.115, .07, .070))
        K.tube("e", [(.13 * q - .11, -.02, .10 - .02 * q), (.13 * q, -.05, .135), (.13 * q + .11, -.02, .10 + .02 * q)], .022, brk, f, [.4, 1, .4])   # a heavy brow of bark
        K.tube("e", [(.13 * q - .09, -.030, -.03), (.13 * q, -.050, -.055), (.13 * q + .09, -.030, -.03)], .012, K.pbr("5k", (.01, .01, .02), .04, coat=1.), f)
    M = K.prim("uv_sphere", "e", K.pbr("mth", (.16, .03, .02), .6), f, loc=(0, -.01, -.24), scale=(.05, .04, .04))
    Cc = K.empty("nc", (loc[0] + .08 * s, loc[1], 2.02 * s))
    Cc.scale = (s,) * 3
    V.lathe("n", [(.36, -.05), (.38, .04), (.34, .10)], K.pbr("fur2", (.95, .94, .90), 1., bump=1., bscale=30), Cc, n=50)
    K.tube("n", [(0, 0, .04), (.05, 0, .28), (.24, -.02, .42), (.42, -.04, .28)], .30, K.pbr("ncp", (.10, .30, .62), .8, sss=.1), Cc, [1.1, .85, .5, .16])
    B = K.prim("ico_sphere", "n", K.pbr("fur2", (.95, .94, .90), 1.), Cc, loc=(.44, -.04, .22), subdivisions=4, radius=.09)
    return TR, M, B


def s_sleep(S, T):
    """Hush."""
    O.night(1.5)
    sw = K.pbr("snc", (.80, .90, 1), .7, sss=.4)
    K.terrain("sg", sw, (50, 50), 130, lambda x, y: .10 * K.fbm(x * .4, y * .4, 1, 4) + .5 * ease(seg(math.hypot(x, y), 4, 16)))
    O.peaks(3, 30, (.10, .18, .30), (.75, .88, 1))
    TR, M, B = sleeper((.55, .5, 0), 1.0)
    z = O.ziad((-.85, -.45, 0), .35)
    SN = Snow(110, ((-3, 3), (-2, 4), (0, 3.4)), 5)
    zz = K.pbr("zzz", (.55, .85, 1), .4, emit=(.35, .75, 1), es=1.2)
    ZZ = [K.tube("z", [(-.07, 0, .08), (.07, 0, .08), (-.07, 0, -.08), (.07, 0, -.08)], .013, zz) for _ in range(3)]
    for o in ZZ:
        for p in o.data.splines[0].bezier_points:
            p.handle_left_type = p.handle_right_type = "VECTOR"
    K.light("AREA", (-1.8, -3.0, 2.0), 62, (1, .66, .38), .9, (0, 0, 1.2))

    def anim(t, lt, u):
        SN.move(t)
        br = .5 + .5 * math.sin(lt * 3.2)
        M.scale = (.035 + .025 * br, .04, .025 + .035 * br)
        TR.scale = (1 + .015 * br, 1 + .015 * br, 1 + .008 * br)
        for i, o in enumerate(ZZ):
            k = (lt * .45 + i / 3) % 1
            o.location, o.scale = (.95 + .5 * k + .06 * math.sin(k * 9), -.1, 1.35 + 1.0 * k), (.5 + 1.0 * k,) * 3
            o.hide_render = k > .92
        k = ease(seg(lt, .1, .4))
        hands(z, HANG, ((.055, -.36, 1.545, .0, .2), (-.32, -.28, 1.0, .2, .4)), k)          # a finger on the lips
        K.face(z, brows=.3, lids=.25, jaw=.6 * T.amp(t, "Z"), yaw=.25, pitch=.03, blink=9)
        S3.wear(z)
        cam((lerp(-1.4, .3, ease(u)), lerp(-3.5, -4.0, u), lerp(1.0, 1.4, u)), (0, .1, lerp(1.35, 1.40, u)), 26, roll=lerp(-.05, .03, u))
        return {}
    return anim


def s_love(S, T):
    """He has the same nightcap. He always had the same nightcap."""
    O.night(1.5)
    sw = K.pbr("snc", (.80, .90, 1), .7, sss=.4)
    K.terrain("sg", sw, (50, 50), 130, lambda x, y: .10 * K.fbm(x * .4, y * .4, 1, 4) + .5 * ease(seg(math.hypot(x, y), 4, 16)))
    O.peaks(3, 30, (.10, .18, .30), (.75, .88, 1))
    TR, M, B = sleeper((.55, .55, 0), 1.15)
    b = O.burghi()
    for o in bpy.data.objects["stk"].children_recursive:
        o.hide_render = True
    H = bpy.data.objects["b_head"]
    N_ = K.empty("n2", (0, .03, .34), H)
    N_.scale = (.80,) * 3
    V.lathe("n", [(.33, -.05), (.35, .04), (.31, .10)], K.pbr("fur2", (.95, .94, .90), 1., bump=1., bscale=30), N_, n=50)
    K.tube("n", [(0, 0, .02), (-.04, 0, .26), (-.22, -.02, .40), (-.40, -.04, .26)], .28, K.pbr("ncp", (.10, .30, .62), .8, sss=.1), N_, [1.1, .85, .5, .16])
    K.prim("ico_sphere", "n", K.pbr("fur2", (.95, .94, .90), 1.), N_, loc=(-.42, -.04, .20), subdivisions=4, radius=.09)
    SN = Snow(90, ((-3, 3), (-2, 4), (0, 3.4)), 6)
    hm = K.pbr("hrt", (.95, .10, .12), .4, coat=.4, emit=(1, .1, .1), es=.4)
    HE = []
    for i in range(5):
        E = K.empty("he", (0, 0, 0))
        for q in (-1, 1):
            K.prim("uv_sphere", "h", hm, E, loc=(q * .028, 0, .02), scale=(.040, .024, .040), segments=20, ring_count=12)
        K.prim("cone", "h", hm, E, loc=(0, 0, -.030), rot=(PI, 0, 0), scale=(1, .45, 1), radius1=.060, radius2=0, depth=.085, vertices=24)
        HE.append(E)
    K.light("AREA", (-1.8, -3.0, 2.0), 66, (1, .66, .38), .9, (0, 0, 1.1))

    def anim(t, lt, u):
        SN.move(t)
        br = .5 + .5 * math.sin(lt * 3.2)
        M.scale = (.035 + .025 * br, .04, .025 + .035 * br)
        place(b, -.22, -.10, 0, .55)
        q = .10 * math.sin(lt * 2.4)
        C.act(t, T.amp(t, "B"), look=(.5, .4), wide=0, brow=.9, tilt=.24 + q * .4, arms=(1.35, 1.75), blink=lt - .6)
        for i, E in enumerate(HE):
            k = (lt * .55 + i / 5) % 1
            E.location, E.scale = (-.25 + .16 * math.sin(k * 6 + i * 2), -.3, 1.62 + .85 * k), (1.3 * math.sin(PI * min(1, k * 1.15)) + 1e-3,) * 3
        cam((lerp(.9, -.7, ease(u)), lerp(-3.2, -2.9, u), lerp(1.7, 1.2, u)), (.10, .1, lerp(1.30, 1.28, u)), 27, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_rain(S, T):
    """The fat year: warm rain, a road as wide as a river. The thin year: one step, cracks, dust."""
    K.world((.30, .30, .26), .8)
    K.light("AREA", (-5.0, -4.0, 4.0), 260, (.62, .88, 1), 1.6, (-2.4, 0, .8))
    K.light("AREA", (4.6, -3.6, 3.6), 330, (1, .56, .20), 1.4, (2.4, 0, .8))
    K.light("AREA", (0, 4, 5), 260, (1, .74, .44), 2., (0, 0, .5))
    pl, dk = K.pbr("cypr", (.86, .55, .26), .16, bump=.25, bscale=6, coat=.9), K.pbr("cyd", DARK, .75, bump=.6, bscale=11)
    dr = K.pbr("cypd", (.90, .55, .22), .95, bump=1., bscale=4, kind="voronoi")
    xs = [(-6.4, -5.9, dk), (-5.85, -.75, pl), (-.70, -.25, dk)] + [(-.20 + .42 * i, -.20 + .42 * i + .20, dr) if j == 0 else (-.20 + .42 * i + .21, -.20 + .42 * i + .40, dk) for i in range(14) for j in range(2)]
    for x0, x1, m in xs:
        h = .16 if m is dk else 0
        K.prim("cube", "st", m, None, loc=((x0 + x1) / 2, 0, -.30 + h / 2 + .30 * 0), scale=((x1 - x0) / 2, 7, .30), bevel=.03, size=2)
    RN = V.Rain(((-5.8, -.9), (-1.6, 4), (0, 4.2)), 220, 3, .20, (.60, .82, 1))
    # puddle rings
    rp = K.pbr("rpl", (.75, .92, 1), .05, coat=1., emit=(.4, .7, 1), es=.3)
    q = random.Random(4)
    RP = [(K.prim("torus", "rp", rp, None, loc=(q.uniform(-5.4, -1), q.uniform(-1.2, 2.2), .012), scale=(1, 1, .3), major_radius=.14, minor_radius=.006, major_segments=36), q.random()) for _ in range(22)]
    um = K.empty("um", (0, 0, 0))
    V.lathe("u", [(0, .30), (.20, .27), (.42, .14), (.52, -.02), (.50, -.02), (.40, .12), (.18, .25), (0, .28)], K.pbr("umb", (.85, .10, .05), .35, coat=.6), um, n=60)
    K.tube("u", [(0, 0, .28), (0, 0, -.62)], .012, K.pbr("gol", (1, .66, .22), .22, 1.), um)
    z = O.ziad((-2.6, -.4, 0), .3)
    ws = T.lines[8]["words"]
    p = T.w(8, min(4, len(ws) - 1)) - T.w(8) + .2

    def anim(t, lt, u):
        RN.move(t, 5., .3)
        for o, r in RP:
            k = (lt * 1.6 + r) % 1
            o.scale = (.2 + 1.3 * k, .2 + 1.3 * k, .3 * (1 - k) + .01)
        k = ease(seg(lt, p - .25, p + .55))
        x = lerp(-2.6, 1.05, k)
        z.location = (x, -.4, .10 * abs(math.sin(PI * 4 * k)) + .09 * (k > .55))
        z.rotation_euler.z = lerp(.3, -.15, k) + .9 * math.sin(PI * k)
        hands(z, HANG, ((.34, -.32, lerp(1.15, 1.05, k), .1, .7), (lerp(-.28, -.36, k), -.30, lerp(1.35, 1.12, k), .0, .4)), ease(seg(lt, .05, .3)))
        K.face(z, brows=lerp(.7, -.2, k), lids=lerp(.03, .3, k), jaw=T.amp(t, "Z"), yaw=lerp(-.1, .1, k), pitch=lerp(-.05, .12, k), blink=lt - 1.0)
        S3.wear(z)
        um.location = (x - .28, -.72, 2.0)
        um.scale = (1, 1, 1) if k < .3 else (lerp(1, .12, seg(k, .3, .6)),) * 2 + (lerp(1, 1.0, k),)
        um.rotation_euler = (.12, -.15 + 2.6 * seg(k, .5, 1), 0)
        um.location.z = lerp(2.0, 1.15, seg(k, .4, 1))
        for o in um.children:
            o.hide_render = k > .62
        cam((lerp(-4.4, 2.0, ease(seg(u, .0, .95))), lerp(-4.9, -4.3, u), lerp(1.0, 1.9, u)), (lerp(-2.9, 1.1, ease(seg(u, .1, .9))), .1, 1.05), 26, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_thin(S, T):
    """A tightrope walk along a year that is thinner than a hair."""
    K.world((.44, .19, .07), .8)
    glow_in((0, 0, 1.3), .7)
    pl, dk = K.pbr("cyp9", PALE, .7, bump=.45, bscale=6, sss=.2), K.pbr("cyd", DARK, .75, bump=.6, bscale=11)
    for i in range(23):
        x = -3.3 + .3 * i
        c = abs(i - 11)
        K.prim("cube", "th", pl if i % 2 else dk, None, loc=(0, x if False else -3.4 + .32 * i, .55 - .035 * c * c * .1 - (.0 if i == 11 else .42 + .06 * (i % 3))), scale=(9, .022 if i % 2 else .012, 1.0 if i != 11 else 1.02), size=2, bevel=.006)
    b = O.burghi()
    G = O.glass(None, .12)
    po = K.tube("po", [(-1.05, 0, 0), (0, 0, -.05), (1.05, 0, 0)], .016, K.pbr("pg", (.85, .16, .06), .5, coat=.4))
    for s in (-1, 1):
        K.prim("uv_sphere", "p", K.pbr("gol", (1, .66, .22), .22, 1.), po, loc=(1.05 * s, 0, 0), scale=(.045, .045, .045))

    def anim(t, lt, u):
        w = .16 * math.sin(lt * 4.2)
        place(b, lerp(.55, -.15, u), .12, 1.56, -.25)
        b.rotation_euler = (0, w, -.45)
        C.act(t, T.amp(t, "B"), look=(-.2, -.9), wide=.8, brow=-.9, nod=.22, tilt=-w * 1.4, arms=(1.5, 1.5), blink=lt - 1.3)
        bpy.context.view_layer.update()
        P = [bpy.data.objects["b_hand.%d" % s].matrix_world.translation for s in (1, -1)]
        po.location = (P[0] + P[1]) / 2 + Vector((0, -.05, 0))
        po.rotation_euler = (0, w * 1.6, -.45)
        G.location = (4, 4, -4)
        cam((lerp(-1.7, .9, ease(u)), lerp(-3.4, -3.0, u), lerp(1.75, 2.9, u)), (.10, .1, lerp(2.15, 2.25, u)), 27, roll=lerp(-.12, .08, u))
        return {}
    return anim


def s_thirst(S, T):
    """Cracked ground, a white sky, and one arm that still holds up its green."""
    K.world((.92, .62, .36), .85)
    K.light("SUN", (-4, -5, 7), 4.0, (1, .80, .52), .03, (0, 0, 0))
    K.light("AREA", (3.6, -3.4, 2.2), 70, (.55, .65, 1), 1.6, (0, 0, 1))
    m = K.pbr("crk", (.72, .38, .17), .95, bump=1., bscale=1.6, kind="voronoi")
    K.terrain("cg", m, (50, 50), 120, lambda x, y: .06 * K.fbm(x, y, 3, 3) + .8 * ease(seg(math.hypot(x, y), 6, 18)) * (.5 + K.fbm(x * .1, y * .1, 0, 3)))
    ck = K.pbr("ckd", (.16, .06, .03), 1.)
    q = random.Random(3)
    for i in range(26):
        a, r = q.uniform(0, 6.3), q.uniform(.9, 4.2)
        p = Vector((r * math.cos(a), r * math.sin(a) + .4, .03))
        P = [p]
        for _ in range(3):
            a += q.uniform(-.9, .9)
            P.append(P[-1] + Vector((.30 * math.cos(a), .30 * math.sin(a), 0)))
        K.tube("ck", P, .020, ck, None, [.5, 1, .8, .1]).scale.z = .3
    O.bristle((.55, .5, 0), 1.2, 4, 2.4, False)
    gn = K.pbr("brn1", (.09, .30, .11), .85, sss=.15)
    E = K.empty("lg", (-.05, -.02, 1.72))
    K.tube("lb", [(.45, .30, 1.35), (.15, .10, 1.50), (-.05, -.02, 1.66)], .06, O.oldbark(), None, [1, .7, .3])
    for i in range(6):
        o = K.prim("ico_sphere", "g", gn, E, loc=(.11 * math.cos(i * 1.1), .09 * math.sin(i * 1.1), .05 + .03 * (i % 3)), scale=(1, 1, .75), subdivisions=4, radius=.115)
        for v in o.data.vertices:
            v.co *= 1 + .34 * K.fbm(v.co.x * 13, v.co.y * 13, v.co.z * 13 + i, 3)
    z, b = O.ziad((-1.20, -.35, 0), .55), O.burghi()
    dr = K.prim("ico_sphere", "dp", K.pbr("ter", (.45, .85, 1), .05, coat=1., emit=(.3, .75, 1), es=.35), None, scale=(1, 1, 1.35), subdivisions=3, radius=.035)

    def anim(t, lt, u):
        E.rotation_euler = (.05 * math.sin(lt * 2), .06 * math.sin(lt * 1.6), 0)
        k = ease(seg(lt, 1.0, 1.5))
        E.scale = (1 + .22 * k,) * 3
        hands(z, HANG, ((lerp(.34, .46, k), -.34, lerp(1.0, 1.38, k), .0, .8), (-.32, -.28, 1.0, .2, .4)), ease(seg(lt, .1, .4)))
        K.face(z, brows=.4, lids=.12, jaw=T.amp(t, "Z"), yaw=.25, pitch=-.04, blink=lt - 1.2)
        S3.wear(z)
        place(b, 1.55, -.55, 0, -.55)
        C.act(t, 0, look=(-.5, .5), wide=.5, brow=-.7, tilt=.10, nod=-.05, arms=(1.35, 1.5), blink=lt - .8)
        s = (lt * .8) % 1
        dr.location = (1.35 - .30 * s, -.75, 1.35 + .6 * s - 1.6 * s * s)
        dr.hide_render = lt < 1.2
        q = ease(u)
        cam((lerp(1.6, -.4, q), lerp(-3.6, -4.6, q), lerp(.7, 1.6, q)), (lerp(.2, .1, u), .1, lerp(1.35, 1.38, u)), 26, roll=lerp(.08, -.04, u))
        return {}
    return anim


def s_memoir(S, T):
    """A gold needle, a disc of wood, and five thousand years on one side. It plays rain."""
    K.world((.05, .09, .10), 1.)
    K.light("AREA", (-3.0, -3.4, 3.4), 210, (1, .74, .44), 1.1, (0, 0, .7))
    K.light("AREA", (3.4, -1.8, 2.6), 100, (.30, .80, .90), 1.3, (0, 0, .7))
    K.light("AREA", (.4, 3.0, 3.0), 260, (1, .50, .18), 1.2, (0, 0, .7))
    K.prim("cube", "fl", K.pbr("flt", (.03, .10, .10), .25, coat=.5), None, loc=(0, 0, -.05), scale=(12, 8, .05), size=2)
    wb, go = K.pbr("gbx", (.30, .07, .03), .3, coat=.7, bump=.3, bscale=6), K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("cube", "gb", wb, None, loc=(0, .15, .30), scale=(1.02, .92, .28), bevel=.05, size=2)
    K.prim("cube", "gb", go, None, loc=(0, .15, .06), scale=(1.06, .96, .04), bevel=.02, size=2)
    E, m = O.slab(None, .80, .06, 30, 9., (0, .15, .60), (0, 0, 0), wob=.05, gear=.02)
    K.prim("cylinder", "gb", go, None, loc=(0, .15, .68), radius=.035, depth=.08, vertices=24, bevel=.01)
    AR = K.empty("arm", (.84, .72, .72))
    K.prim("cylinder", "a", go, AR, loc=(0, 0, -.06), radius=.07, depth=.16, vertices=30)
    K.tube("a", [(0, 0, .05), (-.15, -.32, .12), (-.36, -.62, .06)], .022, go, AR)
    qf = K.pbr("qfe", (.95, .92, .84), .7, sss=.3)                                       # the needle is a quill
    K.mesh("a", [(-.36, -.62, .02), (-.30, -.60, .20), (-.22, -.52, .44), (-.10, -.42, .62), (-.13, -.40, .44), (-.24, -.52, .20)], [(0, 1, 2, 3, 4, 5)], qf, AR, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .012
    HN = K.empty("hn", (.62, .95, .60))
    v, N_ = [], 60
    for j in range(16):
        u_ = j / 15
        c = Vector((-.25 * u_ + .10 * math.sin(u_ * 3), -.55 * u_ ** 2.2, 1.35 * u_ ** .8))
        r = .035 + .62 * u_ ** 3.2
        ax = Vector((-.25, -1.15 * u_, 1.15 - .85 * u_)).normalized()
        a1 = ax.cross(Vector((1, 0, 0))).normalized()
        a2 = ax.cross(a1)
        for i in range(N_):
            a = 2 * PI * i / N_
            v.append(c + (a1 * math.cos(a) + a2 * math.sin(a)) * r * (1 + .05 * u_ * math.cos(8 * a)))
    K.mesh("hn", v, [(j * N_ + i, j * N_ + (i + 1) % N_, (j + 1) * N_ + (i + 1) % N_, (j + 1) * N_ + i) for j in range(15) for i in range(N_)], K.pbr("hrn", (.95, .50, .14), .3, .7, coat=.4), HN).modifiers.new("t", "SOLIDIFY").thickness = .015
    b = O.burghi()
    dr = K.pbr("ter", (.45, .85, 1), .05, coat=1., emit=(.3, .75, 1), es=.35)
    lf = [K.pbr("fl%d" % i, c, .6, sss=.3) for i, c in enumerate(O.LEAF)]
    q = random.Random(5)
    PT = [(K.prim("ico_sphere", "pt", dr if i % 3 else lf[i % 5], None, scale=(1, .7, 1.3), subdivisions=2, radius=q.uniform(.022, .040)), [q.random() for _ in range(4)]) for i in range(46)]

    def anim(t, lt, u):
        E.rotation_euler.z = -lt * 1.6
        AR.rotation_euler.z = lerp(.10, -.16, u) + .01 * math.sin(lt * 20)
        HN.scale = (1 + .03 * abs(math.sin(lt * 6)),) * 3
        for o, r in PT:
            k = (lt * .55 + r[0]) % 1
            o.location = (.40 - 1.6 * k * (.4 + r[1]) + .3 * (r[3] - .5), .35 - 1.9 * k * (.5 + .5 * r[2]), 1.78 + 1.2 * k * r[3] - 1.7 * k * k)
            o.hide_render = lt < .2 + .3 * r[0] or o.location.z < .03
        place(b, -1.42, -.30, .06 * abs(math.sin(lt * 5.2)), .65 + .2 * math.sin(lt * 2.6))
        C.act(t, T.amp(t, "B"), look=(.6, .2), wide=.5, brow=.6, tilt=.16 * math.sin(lt * 5.2), arms=(1.9 + .5 * math.sin(lt * 5.2), 1.9 - .5 * math.sin(lt * 5.2)), blink=lt - 1.1)
        cam((lerp(1.9, -.4, ease(u)), lerp(-3.4, -4.3, u), lerp(2.3, 1.6, u)), (lerp(.1, -.25, u), 0, lerp(.95, 1.05, u)), 26, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_truth(S, T):
    """The disc stands behind them like a rising sun. One hand on the wood."""
    K.world((.10, .16, .17), 1.)
    O.lights(1.25, (0, 0, 1.2))
    K.prim("cube", "fl", K.pbr("flt2", (.05, .15, .15), .25, coat=.5), None, loc=(0, 0, -.05), scale=(12, 8, .05), size=2)
    E, m = O.slab(None, 1.75, .30, 26, 12., (0, 1.15, 1.55), (PI / 2, 0, 0), wob=.05, glow=(1.02, .035, (1, .62, .16)), es=0)
    z, b = O.ziad((.62, -.05, 0), -.25), O.burghi()
    LV = O.Leaves(24, ((-3, 3), (-1.6, .8), (0, 3.8)), 8, .05)

    def anim(t, lt, u):
        LV.move(t, .3)
        E.rotation_euler = (PI / 2, -.12 * lt, 0)
        O.ring_glow(m, 2.2 * ease(seg(lt, .4, .9)) * (.85 + .15 * math.sin(lt * 5)))
        k = ease(seg(lt, .1, .5))
        hands(z, HANG, ((.36, -.32, 1.05, .2, .5), (lerp(-.34, -.10, k), -.34, lerp(1.05, 1.22, k), .0, .3)), k)      # hand on the heart
        K.face(z, brows=.4, lids=.1, jaw=T.amp(t, "Z"), yaw=-.15, blink=lt - 1.0)
        S3.wear(z)
        place(b, -.62, -.10, 0, .30)
        C.act(t, 0, look=(.4, .4), wide=.3, brow=.4, tilt=.08, nod=-.04 + .08 * math.sin(lt * 4), arms=(.7, .7), blink=lt - .7)
        cam((lerp(-1.6, .4, ease(u)), lerp(-3.6, -4.9, u), lerp(.8, 1.5, u)), (0, .3, lerp(1.25, 1.38, u)), 26, roll=lerp(-.07, .03, u))
        return {}
    return anim
