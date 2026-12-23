"""Film 8 kit: the aquarium at night, the guards' uniforms, the cuffs, and everything that grows under water."""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import octo as Q
    import space3 as S3
    import villa as V
    from mathutils import Matrix, Vector
    lerp, seg, ease = K.lerp, K.seg, K.ease
except ImportError:
    pass
PI = math.pi
YEL, NAVY, AQUA, PINK = (1, .60, .03), (.015, .06, .20), (.05, .55, .62), (1, .24, .06)


# ---------------------------------------------------------------- the two guards
def sou(par=None, s=1.):
    """A yellow rain hat with a long tail, against octopuses that spit."""
    E = K.empty("sou", (0, 0, 0), par)
    E.scale = (s,) * 3
    m = K.pbr("rny", YEL, .28, coat=.7, sss=.08)
    n, v = 72, []
    prof = ((0, .235), (.09, .228), (.17, .195), (.225, .125), (.245, .05), (.255, .0), (.31, -.030), (.37, -.052))
    for r, z in prof:
        for i in range(n):
            a = 2 * PI * i / n
            c, q = math.cos(a), math.sin(a)
            k = max(0, (r - .25) / .12)
            r1 = r + .15 * k * max(0, q) ** 1.5                                          # the long back brim
            v.append((r1 * c, r1 * q * 1.04, z - .09 * k * max(0, q) + .055 * k * max(0, -q) + .004 * math.sin(6 * a) * (r > .05)))
    o = K.mesh("c0", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(prof) - 1) for i in range(n)], m, E)
    o.modifiers.new("t", "SOLIDIFY").thickness = .016
    o.modifiers.new("s", "SUBSURF").render_levels = 1
    K.prim("torus", "c1", K.pbr("rnb", NAVY, .4, coat=.4), E, loc=(0, 0, .035), scale=(1, 1.04, 1.6), major_radius=.252, minor_radius=.013, major_segments=60)
    K.prim("cylinder", "c2", K.pbr("rng", (1, .75, .3), .2, 1.), E, loc=(0, -.262, .075), rot=(PI / 2 - .25, 0, 0), radius=.042, depth=.016, vertices=8, bevel=.004)
    return E


def cuff(par=None, r=.07):
    """One pair of handcuffs: two rings and a chain."""
    E = K.empty("cuf", (0, 0, 0), par)
    st = K.pbr("cfs", (.72, .76, .82), .16, 1.)
    for q in (-1, 1):
        K.prim("torus", "cf", st, E, loc=(q * r * 1.75, 0, 0), rot=(PI / 2, 0, 0), major_radius=r, minor_radius=r * .25, major_segments=40)
        K.prim("cube", "cf", st, E, loc=(q * r * .62, 0, 0), scale=(r * .22, r * .22, r * .34), size=2, bevel=r * .06)
    for i in range(3):
        K.prim("torus", "cf", st, E, loc=((i - 1) * r * .26, 0, 0), rot=(PI / 2 * (i % 2), 0, 0), scale=(1.5, 1, 1), major_radius=r * .13, minor_radius=r * .07, major_segments=20)
    return E


def burghi(hat=True, cuffs=True):
    """Burghi on duty: the hat, a whistle, and a belt with eight pairs of cuffs."""
    b = C.robot()
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    if hat:
        h = sou(H, .98)
        h.location, h.rotation_euler = (0, .03, .325), (-.13, .05, 0)
    if cuffs:                                                                            # a bunch on each hip
        for h in (-1, 1):
            J = K.empty("hip", (h * .37, -.10, .13), B)
            K.prim("torus", "cf", K.pbr("gol", (1, .66, .22), .22, 1.), J, rot=(PI / 2, 0, 0), major_radius=.045, minor_radius=.009, major_segments=36)
            for i in range(4):
                a = (i - 1.5) * .42 + h * .25
                c = cuff(J, .040)
                c.location, c.rotation_euler = (.125 * math.sin(a), -.012 * i, -.125 * math.cos(a)), (0, PI / 2 - a, 0)
    return b


def mask(par=None):
    """A diving mask."""
    E = K.empty("msk", (0, 0, 0), par)
    rb = K.pbr("mkr", PINK, .35, coat=.5)
    K.prim("torus", "mk", rb, E, rot=(PI / 2, 0, 0), scale=(1.42, .90, 1.), major_radius=.066, minor_radius=.018, major_segments=50)
    K.prim("uv_sphere", "mk", K.pbr("mkg", (.35, .85, 1), .03, coat=1., alpha=.45), E, scale=(.092, .012, .060), segments=40, ring_count=20)
    K.prim("torus", "mk", K.pbr("mks", (.03, .03, .05), .6), E, loc=(0, .125, 0), scale=(1.0, 1.15, 2.6), major_radius=.118, minor_radius=.007, major_segments=50)
    return E


def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad in a blue diving suit, the mask pushed up; S3.wear(z) after K.face()."""
    z = C.ziad(loc, rot)
    m, m2 = K.pbr("z_suit", (.02, .16, .46), .38, bump=.05, bscale=60, coat=.35), K.pbr("z_suit2", (.012, .03, .10), .42, coat=.3)
    for o in bpy.data.objects:
        if o.type == "MESH":
            nm = o.name.lower()
            if "shirt" in nm or "pants" in nm or "trouser" in nm or "jean" in nm:
                for sl in o.material_slots:
                    sl.material = m if "shirt" in nm else m2
    bpy.context.view_layer.update()
    S3.HATS[z.name] = (mask(None), z.pose.bones["FK-Head"].matrix.inverted() @ Matrix.Translation((0, -.055, 1.775)) @ Matrix.Rotation(-.55, 4, "X"))
    return z


# ---------------------------------------------------------------- the building
def lights(k=1., tgt=(0, 0, 1.)):
    K.light("AREA", (-2.6, -4.2, 3.4), 170 * k, (1, .84, .66), 1.7, tgt)
    K.light("AREA", (3.2, -2.2, 2.4), 90 * k, (.25, .85, 1), 1.6, tgt)
    K.light("AREA", (.6, 3.0, 3.6), 210 * k, (.15, .75, .95), 1.6, tgt)


def hall(k=1., y=4.2, floor=True, seed=1, windows=True):
    """The aquarium at night: a shiny floor, columns, and round windows into other people's bedrooms."""
    K.world((.004, .035, .060), 1)
    wl = K.pbr("hwl", (.02, .15, .22), .55, bump=.12, bscale=20, coat=.2)
    K.prim("cube", "hw", wl, None, loc=(0, y + .15, 3), scale=(11, .15, 3), size=2)
    if floor:
        fl = K.pbr("hfl", (.018, .10, .14), .10, coat=.8, bump=.02, bscale=3)
        K.prim("cube", "hf", fl, None, loc=(0, 0, -.05), scale=(11, 8, .05), size=2)
        ln = K.pbr("hln", (.10, .36, .40), .25, coat=.5)
        for i in range(-7, 8):
            K.prim("cube", "hf", ln, None, loc=(i * 1.2, 0, .001), scale=(.010, 8, .001), size=2)
        for j in range(-4, 5):
            K.prim("cube", "hf", ln, None, loc=(0, j * 1.2, .001), scale=(11, .010, .001), size=2)
    cp = K.pbr("hcp", (1, .50, .16), .25, 1.)
    if windows:
        q = random.Random(seed)
        for i, (x, z, r) in enumerate(((-4.6, 2.2, 1.0), (-1.9, 2.75, .62), (4.9, 2.3, 1.05), (2.2, 3.4, .5), (-7.2, 2.6, .8), (7.6, 2.8, .8))):
            col = ((.03, .55, .75), (.90, .50, .08), (.05, .60, .40), (.85, .30, .12), (.10, .25, .75), (.05, .55, .75))[i]
            K.prim("cylinder", "hp", K.pbr("hpw%d" % i, tuple(c * .5 for c in col), .3, emit=col, es=1.1 * k), None, loc=(x, y + .02, z), rot=(PI / 2, 0, 0), radius=r, depth=.06, vertices=64)
            K.prim("torus", "hp", cp, None, loc=(x, y - .02, z), rot=(PI / 2, 0, 0), major_radius=r, minor_radius=.07, major_segments=72)
            for j in range(4):                                                            # sleepy shadows of fish
                fx, fz, s = x + q.uniform(-.55, .55) * r, z + q.uniform(-.5, .5) * r, q.uniform(.10, .17)
                dk = K.pbr("hfs%d" % i, tuple(c * .12 for c in col), .6)
                K.prim("uv_sphere", "hs", dk, None, loc=(fx, y - .04, fz), scale=(s, .015, s * .5), segments=24, ring_count=12)
                K.prim("cone", "hs", dk, None, loc=(fx + s * 1.05, y - .04, fz), rot=(0, -PI / 2, 0), scale=(1, .15, 1), radius1=s * .45, radius2=0, depth=s * .7, vertices=20)
            K.light("AREA", (x, y - .25, z), 16 * k * r, col, r, (x * .6, 0, .4))
    for x in (-3.3, .2, 3.4):
        V.lathe("hc", [(.30, 0), (.30, .14), (.20, .20), (.18, 3.4), (.26, 3.6), (.30, 3.8)], wl, None, n=40).location = (x, y - .25, 0)
        K.prim("torus", "hc", cp, None, loc=(x, y - .25, .20), major_radius=.21, minor_radius=.025, major_segments=40)
    lights(k)


def tank(x=0., y=1., w=1.25, h=1.55, lid=.12, d=.58, fill=.88, seed=4, toys=True, sand=True, back=True):
    """A big tank with its lid not quite shut. Returns (move(t), lid empty, top z)."""
    q = random.Random(seed)
    st, cp = K.pbr("tks", (.05, .08, .11), .3, .85), K.pbr("hcp", (1, .50, .16), .25, 1.)
    K.prim("cube", "tk", K.pbr("tkd", (.03, .12, .20), .35, coat=.5), None, loc=(x, y, .24), scale=(w + .08, d + .06, .24), size=2, bevel=.03)
    K.prim("cube", "tk", cp, None, loc=(x, y - d - .065, .24), scale=(.34, .012, .10), size=2, bevel=.006)
    gl = K.pbr("tkg", (.55, .90, 1), .02, coat=1., alpha=.12)
    z0, zm = .50, .50 + h / 2
    K.prim("cube", "tk", gl, None, loc=(x, y - d, zm), scale=(w, .012, h / 2), size=2).visible_shadow = False
    for s in (-1, 1):
        K.prim("cube", "tk", gl, None, loc=(x + s * w, y, zm), scale=(.012, d, h / 2), size=2).visible_shadow = False
        K.prim("cube", "tk", st, None, loc=(x + s * w, y - d, zm), scale=(.03, .03, h / 2), size=2, bevel=.008)
    if back:
        K.prim("cube", "tk", K.pbr("tkb", (.02, .30, .42), .7, emit=(.01, .36, .50), es=.42), None, loc=(x, y + d, zm), scale=(w, .012, h / 2), size=2)
    for z in (z0, z0 + h):
        K.prim("cube", "tk", st, None, loc=(x, y - d - .01, z), scale=(w + .03, .035, .035), size=2, bevel=.01)
    LD = K.empty("ld", (x - w, y, z0 + h + .05))                                         # hinge on the left
    K.prim("cube", "tk", st, LD, loc=(w, 0, .02), scale=(w + .02, d + .02, .022), size=2, bevel=.01)
    K.prim("torus", "tk", cp, LD, loc=(w * 1.6, -d * .2, .06), rot=(PI / 2, 0, 0), major_radius=.07, minor_radius=.014, major_segments=30)
    LD.rotation_euler = (0, -lid, 0)
    n = 40
    wa = K.pbr("tkw", (.10, .62, .78), .03, coat=1., alpha=.55, emit=(.05, .5, .65), es=.25)
    WS = K.mesh("ws", [(lerp(x - w, x + w, i / n), y + (-d * .97 if j == 0 else d * .97), 0) for j in (0, 1) for i in range(n + 1)], [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], wa)
    WD = []
    if sand:
        K.prim("cube", "sa", K.pbr("tsa", (.92, .74, .44), .95, bump=.8, bscale=20), None, loc=(x, y, z0 + .05), scale=(w - .02, d - .03, .05), size=2)
        for i in range(6):
            xx = x + q.uniform(-w * .85, w * .85)
            K.prim("ico_sphere", "sa", K.pbr("trk", (.40, .22, .34), .9, bump=.8, bscale=8), None, loc=(xx, y + q.uniform(.0, .7) * d, z0 + .12), scale=(1.3, 1, .8), subdivisions=3, radius=q.uniform(.07, .14))
        for i in range(8):
            xx = x + q.uniform(-w * .88, w * .88)
            o = K.tube("sw", [(0, 0, 0), (.05, 0, .25), (-.04, 0, .50), (.05, 0, .72 + .3 * q.random())], .026, K.pbr("swd%d" % (i % 3), ((.10, .55, .25), (.80, .16, .05), (.95, .55, .10))[i % 3], .5, sss=.3), None, [1.2, 1.1, .9, .2])
            o.location = (xx, y + d * .6, z0 + .08)
            o.scale = (1, 1, h / 1.55)
            WD.append((o, i))
    BB = [(K.prim("ico_sphere", "bb", K.pbr("bbt", (.85, .98, 1), .03, coat=1., alpha=.5), None, subdivisions=3, radius=q.uniform(.010, .030)), [q.random() for _ in range(3)]) for _ in range(26)]
    K.light("AREA", (x, y - .1, z0 + h - .05), 20 * w, (.45, .90, 1), .8 * w, (x, y, .5))

    def move(t):
        for j in (0, 1):
            for i in range(n + 1):
                WS.data.vertices[j * (n + 1) + i].co.z = z0 + h * fill + .020 * math.sin(i * .45 + t * 3) + .010 * math.sin(i * .9 - t * 4)
        WS.data.update()
        for o, i in WD:
            o.rotation_euler.y = .14 * math.sin(t * 1.3 + i)
        for o, r in BB:
            k = (t * (.22 + .15 * r[0]) + r[1]) % 1
            o.location = (x + (r[2] - .5) * 1.7 * w + .03 * math.sin(k * 20), y - d * .3, z0 + .12 + h * (fill - .10) * k)
    return move, LD, z0 + h


def marks(P):
    """Round wet marks (x, y, r) on the floor. show(i, k) brings one in."""
    m, rm = K.pbr("wet", (.55, .85, .95), .02, coat=1., alpha=.55), K.pbr("wtr", (.85, .97, 1), .03, coat=1.)
    L = []
    for x, y, r in P:
        a = K.prim("uv_sphere", "wt", m, None, loc=(x, y, .004), scale=(r, r, .010), segments=40, ring_count=16)
        b = K.prim("torus", "wt", rm, None, loc=(x, y, .006), scale=(1, 1, .35), major_radius=r * .98, minor_radius=.011, major_segments=40)
        L.append((a, b, r))

    def show(i, k):
        a, b, r = L[i]
        a.hide_render = b.hide_render = k <= 0
        a.scale, b.scale = (r * k + .0001, r * k + .0001, .010), (k + .0001, k + .0001, .35)
    return show, len(L)


# ---------------------------------------------------------------- under water
def bubbles(n=60, box=((-3, 3), (-1, 3), (0, 3.4)), seed=1, r=(.012, .045), sp=.35):
    m = K.pbr("bbt", (.85, .98, 1), .03, coat=1., alpha=.5)
    q = random.Random(seed)
    B = [(K.prim("ico_sphere", "bb", m, None, subdivisions=3, radius=q.uniform(*r)), q.uniform(*box[0]), q.uniform(*box[1]), q.random(), q.uniform(.7, 1.3)) for _ in range(n)]

    def f(t):
        for o, x, y, p, v in B:
            k = (t * sp * v / (box[2][1] - box[2][0]) + p) % 1
            o.location = (x + .06 * math.sin(k * 25 + p * 9), y, lerp(box[2][0], box[2][1], k))
    return f


def sea(col=(.01, .20, .32), k=1., fog=.06, far=30, sand=(.86, .66, .40), flat=1.6, seed=2., tgt=(0, 0, .8), amp=1., floor=True):
    """Under water: a coloured depth, a sandy floor with ripples and shafts of light. Returns the height function."""
    K.world(col, 1)
    K.Fog(7, far, tuple(c * 1.1 for c in col), .92)

    def h(x, y):
        r = math.hypot(x, y)
        return amp * min(1, max(0, (r - flat) / 5)) * (.75 * K.fbm(x * .22 + seed, y * .22, 0, 4) + .10) + .018 * math.sin(3.0 * y + 7 * K.fbm(x * .3, y * .3, seed, 2))
    if floor:
        K.terrain("sd", K.pbr("snd", sand, .95, bump=.5, bscale=14, col2=tuple(c * .78 for c in sand), cscale=1.2), (44, 34), 170, lambda x, y: h(x, y + 6)).location = (0, 6, 0)
    K.light("SUN", (0, 0, 9), 2.3 * k, (1, .95, .80), .06, None).rotation_euler = (.35, .28, 0)
    K.light("AREA", (-2.8, -4.2, 3.6), 150 * k, (1, .86, .68), 1.8, tgt)
    K.light("AREA", (2.8, 2.8, 3.4), 190 * k, (.25, .85, 1), 1.8, tgt)
    return h


def coral(kind, loc=(0, 0, 0), s=1., col=(1, .24, .20), seed=1, par=None):
    """branch, fan, tubes, brain, table, plume."""
    E = K.empty("crl", loc, par)
    E.scale = (s,) * 3
    q = random.Random(seed)
    m = K.pbr("cr%.2f%.2f%.2f" % col, col, .75, bump=.6, bscale=26, sss=.25)
    tp = K.pbr("ct%.2f%.2f%.2f" % col, tuple(min(1, c * .5 + .5) for c in col), .7, sss=.3)
    if kind == "branch":
        def grow(p, d, L, r, g):
            e = p + d * L
            K.tube("cb", [p, (p + e) / 2 + Vector((q.uniform(-.03, .03), q.uniform(-.03, .03), 0)), e], r, m, E, [1.1, 1, .85])
            if g == 0:
                K.prim("ico_sphere", "cb", tp, E, loc=e, subdivisions=3, radius=r * 1.02)
                return
            for _ in range(q.choice((2, 3))):
                n = (d + Vector((q.uniform(-.8, .8), q.uniform(-.6, .6), q.uniform(.0, .6)))).normalized()
                grow(e, n, L * q.uniform(.65, .85), r * .78, g - 1)
        for i in range(4):
            a = i * PI / 2 + q.uniform(-.4, .4)
            grow(Vector((.05 * math.cos(a), .05 * math.sin(a), -.03)), Vector((.6 * math.cos(a), .5 * math.sin(a), 1)).normalized(), .26, .052, 2)
    elif kind == "fan":
        for i in range(15):
            a = PI * (i + .5) / 15
            L = .75 + .25 * math.sin(a) + q.uniform(-.06, .06)
            K.tube("cf", [(0, 0, 0), (.45 * L * math.cos(a) + .04 * math.sin(i), 0, .45 * L * math.sin(a) + .05), (L * math.cos(a), 0, L * math.sin(a))], .016, m, E, [1.4, 1, .6])
        for r in (.35, .5, .64, .78):
            K.tube("cf", [(r * math.cos(a), .004, r * math.sin(a) + .02 * math.sin(a * 9)) for a in (PI * (j + .5) / 15 for j in range(15))], .008, m, E)
    elif kind == "tubes":
        for i in range(7):
            a, r = q.uniform(0, 2 * PI), q.uniform(.02, .22)
            L, w = q.uniform(.35, .8), q.uniform(.06, .095)
            o = V.lathe("ct", [(w * .8, 0), (w * .95, L * .5), (w * 1.1, L), (w * .85, L * 1.01), (w * .7, L * .8), (0, L * .78)], m, E, n=28)
            o.location, o.rotation_euler = (r * math.cos(a), r * math.sin(a), 0), (q.uniform(-.2, .2), q.uniform(-.2, .2), 0)
    elif kind == "brain":
        o = K.prim("ico_sphere", "cn", m, E, scale=(1.2, 1.1, .85), loc=(0, 0, .10), subdivisions=6, radius=.32)
        for v in o.data.vertices:
            v.co *= 1 + .05 * math.sin(26 * K.fbm(v.co.x * 5 + seed, v.co.y * 5, v.co.z * 5, 3))
    elif kind == "table":
        K.tube("cl", [(0, 0, -.05), (.03, 0, .3), (0, 0, .52)], .07, m, E, [1.6, .9, 1.5])
        V.lathe("cl", [(.0, .50), (.40, .52), (.62, .585), (.64, .60), (.60, .615), (.35, .565), (0, .55)], m, E, n=60, wave=.05, k=7)
    elif kind == "plume":
        for i in range(11):
            a = 2 * PI * i / 11
            K.tube("cp", [(0, 0, 0), (.06 * math.cos(a), .06 * math.sin(a), .35), (.24 * math.cos(a), .24 * math.sin(a), .62), (.32 * math.cos(a), .32 * math.sin(a), .52)], .022, m if i % 2 else tp, E, [1, 1, .9, .4])
    return E


CORALS = ((1, .20, .16), (1, .52, .06), (.58, .72, .08), (.36, .12, .50), (.10, .60, .42), (1, .76, .22), (.12, .35, .80))


def reef(n=26, h=None, seed=3, box=((-6, 6), (1.2, 9)), gap=1.0, s=(.7, 1.5)):
    """A garden of corals behind the heroes."""
    q = random.Random(seed)
    for i in range(n):
        x, y = q.uniform(*box[0]), q.uniform(*box[1])
        if abs(x) < gap and y < 3.0:
            x += math.copysign(gap, x)
        z = h(x, y) if h else 0
        k = q.choice(("branch", "fan", "tubes", "brain", "table", "plume", "branch", "tubes"))
        coral(k, (x, y, z - .02), q.uniform(*s) * (1 + .06 * y), CORALS[(i * 3 + seed) % 7], i + seed * 40).rotation_euler.z = q.uniform(-.6, .6)


def fish(par=None, col=(1, .60, .05), col2=(.02, .10, .35), s=1., seed=0):
    """A round little fish, swims towards -x. move(t) wags it."""
    E = K.empty("fsh", (0, 0, 0), par)
    E.scale = (s,) * 3
    m, m2 = K.pbr("fb%.2f%.2f" % col[:2], col, .30, coat=.5, sss=.15), K.pbr("fc%.2f%.2f" % col2[:2], col2, .35, coat=.4)
    K.prim("uv_sphere", "f", m, E, scale=(.16, .065, .105), segments=36, ring_count=24)
    for x in (-.02, .065):
        K.prim("torus", "f", m2, E, loc=(x, 0, 0), rot=(0, PI / 2, 0), scale=(1, .62, 1), major_radius=.100 if x < 0 else .090, minor_radius=.012, major_segments=40)
    T = K.empty("ft", (.14, 0, 0), E)
    K.mesh("f", [(0, 0, 0), (.09, 0, .085), (.07, 0, 0), (.09, 0, -.085)], [(0, 1, 2), (0, 2, 3)], m, T, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .012
    K.mesh("f", [(-.06, 0, .09), (.0, 0, .165), (.09, 0, .12), (.10, 0, .06)], [(0, 1, 2, 3)], m, E, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .010
    for q in (-1, 1):
        K.prim("uv_sphere", "f", K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12), E, loc=(-.105, q * .045, .025), scale=(.028, .016, .030), segments=20, ring_count=14)
        K.prim("uv_sphere", "f", K.pbr("5k", (.01, .01, .02), .04, coat=1.), E, loc=(-.115, q * .058, .026), scale=(.015, .008, .018), segments=16, ring_count=10)

    def move(t, sp=1.):
        T.rotation_euler.z = .55 * math.sin(t * 9 * sp + seed)
    return E, move


def shoal(n=14, at=(0, 5, 2.2), size=(3, 1, .7), v=.5, seed=2, s=1., cols=(((1, .60, .05), (.02, .10, .35)), ((1, .25, .20), (1, .90, .7)))):
    """A school that crosses the background."""
    q = random.Random(seed)
    L = []
    for i in range(n):
        E, m = fish(None, *cols[i % len(cols)], s * q.uniform(.8, 1.3), i)
        L.append((E, m, q.uniform(-1, 1), q.uniform(-1, 1), q.uniform(-1, 1), q.uniform(.85, 1.15)))

    def f(t):
        for E, m, a, b, c, k in L:
            x = at[0] + size[0] * (((a - t * v * k / size[0] * .5 + 1) / 2 % 1) * 2 - 1)
            E.location = (x, at[1] + b * size[1], at[2] + c * size[2] + .06 * math.sin(t * 1.7 + a * 9))
            m(t)
    return f


def crab(par=None, col=(1, .14, .05), s=1.):
    """A crab: the currency of this film. move(t, up) dances it."""
    E = K.empty("crb", (0, 0, 0), par)
    E.scale = (s,) * 3
    m = K.pbr("crm%.2f" % col[1], col, .32, coat=.6, bump=.2, bscale=40, sss=.1)
    K.prim("uv_sphere", "k", m, E, loc=(0, 0, .09), scale=(.15, .11, .07), segments=40, ring_count=24)
    wh, bk = K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12), K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    A = []
    for q in (-1, 1):
        K.tube("k", [(q * .045, -.06, .13), (q * .05, -.075, .19)], .010, m, E)
        K.prim("uv_sphere", "k", wh, E, loc=(q * .05, -.078, .205), segments=20, ring_count=14, radius=.026)
        K.prim("uv_sphere", "k", bk, E, loc=(q * .05, -.099, .207), segments=16, ring_count=10, radius=.013)
        for i in range(3):
            a = (i - 1) * .45 + .25
            K.tube("k", [(q * .11, .02 + .05 * i - .03, .08), (q * .21, a * .16 + .02, .13), (q * .27, a * .24 + .02, .0)], .013, m, E, [1.2, 1, .4])
        J = K.empty("kj", (q * .12, -.06, .10), E)
        K.tube("k", [(0, 0, 0), (q * .08, -.05, .03), (q * .10, -.10, .10)], .018, m, J)
        for g in (-1, 1):
            K.tube("k", [(q * .10, -.10, .10), (q * (.10 + .035 * g + .01), -.12, .15), (q * (.10 + .012 * g), -.13, .20)], .024, m, J, [1.2, 1.1, .2])
        A.append((J, q))

    def move(t, up=0., sp=1.):
        for J, q in A:
            J.rotation_euler = (up * -.5, 0, q * .15 * math.sin(t * 6 * sp))
        E.rotation_euler.y = .06 * math.sin(t * 8 * sp)
    return E, move
