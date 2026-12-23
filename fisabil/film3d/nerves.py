"""A city of nerves, many small lights in one mesh, eight soft arms for a robot, and a dog (film 8, scenes 5, 6 and 13)."""
import math
import random

try:
    import aqua as A
    import bpy
    import kit as K
    import numpy as np
    import octo as Q
    import sea5 as Z5
    import villa as V
    from mathutils import Matrix, Vector
    lerp = K.lerp
except ImportError:
    pass
PI = math.pi
AMBER, LIME, TEAL, RED = (1, .50, .08), (.55, 1, .12), (.05, .85, .70), (1, .16, .04)


class Dots:
    """n little lights in one mesh. set(P, R) every frame."""

    def __init__(self, n, col, es=3., name="dt", par=None):
        self.n = n
        a, b = 10, 7
        V_ = [(math.sin(PI * j / b) * math.cos(2 * PI * i / a), math.sin(PI * j / b) * math.sin(2 * PI * i / a), math.cos(PI * j / b)) for j in range(b + 1) for i in range(a)]
        F = [(j * a + i, j * a + (i + 1) % a, (j + 1) * a + (i + 1) % a, (j + 1) * a + i) for j in range(b) for i in range(a)]
        self.V = np.array(V_)
        nv = len(V_)
        self.o = K.mesh(name, np.zeros((n * nv, 3)), [tuple(x + k * nv for x in f) for k in range(n) for f in F], K.pbr("dt%.2f%.2f%.1f" % (col[0], col[1], es), col, .4, emit=col, es=es), par)

    def set(self, P, R):
        P = np.asarray(P, float).reshape(-1, 3)
        R = np.broadcast_to(np.asarray(R, float), (self.n,))
        self.o.data.vertices.foreach_set("co", (P[:, None] + R[:, None, None] * self.V[None]).astype(np.float32).ravel())
        self.o.data.update()


def line(P, s):
    """Points at s (0..1) along a polyline P."""
    P = np.asarray(P, float)
    x = np.linspace(0, 1, len(P))
    return np.stack([np.interp(s, x, P[:, k]) for k in range(3)], 1)


def centre(arm):
    """The middle line of an arm, in the frame of its parent."""
    c = np.empty(len(arm.o.data.vertices) * 3, np.float32)
    arm.o.data.vertices.foreach_get("co", c)
    return c.reshape(Q.N, Q.M, 3).mean(1)


def city(n=13, box=((-7, 7), (2.2, 11), (-.5, 5)), seed=1, k=1., floor=True, base=(.006, .020, .050), clear=1.9):
    """Nerve cells as lit towers with roads between them; sparks run along the roads. Returns move(t)."""
    K.world(base, 1)
    K.Fog(6, 22, tuple(c * 1.6 for c in base), .85)
    q = random.Random(seed)
    if floor:
        K.prim("cube", "cf", K.pbr("ncf", (.008, .030, .055), .10, coat=1., bump=.03, bscale=2), None, loc=(0, 4, -.05), scale=(16, 14, .05), size=2)
    P, roads = [], []
    for i in range(n * 9):
        p = Vector((q.uniform(*box[0]), q.uniform(*box[1]), q.uniform(*box[2])))
        if len(P) < n and all((p - r).length > 1.9 for r in P) and (abs(p.x) > clear or p.z > 2.6 or p.y > 5):
            P.append(p)
    cols = (AMBER, TEAL, LIME, RED)
    for i, p in enumerate(P):
        c = cols[i % 4]
        m = K.pbr("nc%d" % (i % 4), tuple(.5 * x for x in c), .35, emit=c, es=.55 * k, coat=.6, sss=.2)
        r = q.uniform(.26, .42)
        o = K.prim("ico_sphere", "nc", m, None, loc=p, subdivisions=5, radius=r)
        for v in o.data.vertices:
            v.co *= 1 + .16 * math.sin(3 * v.co.x / r + i) * math.sin(2.6 * v.co.z / r)
        K.prim("uv_sphere", "nn", K.pbr("ncn", (1, .95, .8), .3, emit=(1, .86, .6), es=2.4 * k), None, loc=p + Vector((0, -r * .80, 0)), scale=(r * .34, r * .3, r * .34), segments=24, ring_count=16)
        near = sorted(range(len(P)), key=lambda j: (P[j] - p).length)[1:4]
        for j in near:
            if j > i or i not in sorted(range(len(P)), key=lambda e: (P[e] - P[j]).length)[1:4]:
                d = P[j] - p
                mid = p + d * .5 + Vector((q.uniform(-.5, .5), q.uniform(-.4, .4), q.uniform(-.6, .7)))
                L = [p, p + d * .22 + (mid - p - d * .5) * .7, mid, p + d * .78 + (mid - p - d * .5) * .7, P[j]]
                K.tube("nr", L, .045, m, None, [2.2, .9, .7, .9, 2.0])
                roads.append([p.lerp(L[1], .5) if 0 else tuple(x) for x in L])
        for _ in range(7):                                                                # short branches
            d = Vector((q.gauss(0, 1), q.gauss(0, .8), q.gauss(0, 1))).normalized()
            e = p + d * r * q.uniform(2.0, 3.4)
            a = p + d * r * 1.5 + Vector((q.uniform(-.1, .1), 0, q.uniform(-.1, .1)))
            K.tube("nb", [p + d * r * .6, a, e], .040, m, None, [1.6, .8, .25])
            for g in (-1, 1):
                K.tube("nb", [a, a.lerp(e, .6) + Vector((g * .10, 0, .12 * g)), a.lerp(e, .9) + Vector((g * .20, 0, .16 * g))], .022, m, None, [1.2, .8, .3])
    m_ = max(1, len(roads) * 5)
    D = Dots(m_, (1, .92, .60), 5. * k, "spk")
    ph = np.array([q.random() for _ in range(m_)])
    sp = np.array([q.uniform(.25, .55) for _ in range(m_)])
    K.light("AREA", (-2.6, -4.0, 3.4), 150 * k, (1, .84, .64), 1.7, (0, 0, 1))
    K.light("AREA", (3.2, -2.2, 2.4), 80 * k, (.35, 1, .85), 1.6, (0, 0, 1))
    K.light("AREA", (.4, 2.6, 3.8), 200 * k, (1, .66, .30), 1.8, (0, 0, .9))

    def move(t):
        s = (ph + t * sp) % 1
        pts = np.concatenate([line(L, s[i * 5:i * 5 + 5]) for i, L in enumerate(roads)]) if roads else np.zeros((m_, 3))
        D.set(pts, .050 * np.sin(PI * s) + .012)
    return move


class Eight:
    """Eight soft arms on a body. Everything in world space: E.pose(t, centre, yaw, {i: spec})."""

    def __init__(self, col=(.02, .42, .40), dots=(1, .55, .10), cup=(1, .86, .60), L=.95, r=.060, name="bx", b=None):
        self.m, self.skin = Q.skin(name + "s", col, dots, .7)
        c = K.pbr(name + "c", cup, .42, sss=.25, coat=.4)
        self.A, self.L = [Q.arm(None, self.m, c, r, L, i, name + "%d" % i) for i in range(8)], L
        if b:
            for s in (-1, 1):
                for o in bpy.data.objects["b_arm.%d" % s].children_recursive:
                    o.hide_render = True

    def pose(self, t, c, yaw=0., arms=None, floor=0., grow=1., rad=.20, k=1.):
        for i, a in enumerate(self.A):
            az = Q.Octo.AZ[i] + yaw
            d = np.array((math.cos(az), math.sin(az), 0))
            p0 = np.asarray(c, float) + d * rad
            s = (arms or {}).get(i, {})
            if "P" in s:
                a.set(s["P"], s["U"], grow=grow)
            elif "to" in s:
                a.set(*Q.reach(p0, s.get("out", d + (0, 0, .2)), s["to"], s.get("via"), s.get("hook", 0.), s.get("under", (0, 0, -1)), s.get("hside", 1.)), grow=grow)
            else:
                a.set(*Q.plane(p0, s.get("az", 0.) + az, self.L * s.get("len", 1.) * k, s.get("up", .1), s.get("curl", .15), s.get("wave", .5), t, i * 1.9, floor if s.get("floor", True) else None, s.get("side", .2 * math.sin(i * 1.7)), s.get("first", -.3), r=.06), grow=grow)

    def show(self, on=True):
        for a in self.A:
            a.show(on)


def dog(par=None, s=1.):
    """A scruffy dog who sits and thinks (about a ball). Faces -y, about .9 tall. Returns (E, act(t, look, nod, talk))."""
    E = K.empty("dog", (0, 0, 0), par)
    E.scale = (s,) * 3
    fu, wh, dk = K.pbr("dgf", (.52, .24, .07), .85, bump=.9, bscale=34, sss=.1), K.pbr("dgw", (.95, .84, .64), .85, bump=.9, bscale=34, sss=.15), K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    K.prim("uv_sphere", "d", fu, E, loc=(0, .10, .27), scale=(.21, .23, .29), segments=48, ring_count=32)
    K.prim("uv_sphere", "d", wh, E, loc=(0, -.03, .33), scale=(.135, .13, .20), segments=40, ring_count=26)
    for q in (-1, 1):
        K.tube("d", [(q * .10, -.05, .36), (q * .11, -.13, .18), (q * .11, -.13, .04)], .052, fu, E, [1.2, 1, .9])
        K.prim("uv_sphere", "d", wh, E, loc=(q * .11, -.165, .035), scale=(.062, .085, .042), segments=28, ring_count=18)
        K.prim("uv_sphere", "d", fu, E, loc=(q * .19, .08, .12), scale=(.10, .17, .12), segments=36, ring_count=22)
        K.prim("uv_sphere", "d", wh, E, loc=(q * .22, -.08, .035), scale=(.06, .10, .042), segments=28, ring_count=18)
    T = K.empty("dgt", (0, .30, .14), E)
    K.tube("d", [(0, 0, 0), (0, .16, .08), (0, .22, .26)], .042, fu, T, [1.1, 1, .5])
    H = K.empty("dgh", (0, -.02, .62), E)
    K.prim("uv_sphere", "d", fu, H, loc=(0, 0, .06), scale=(.185, .175, .175), segments=48, ring_count=32)
    K.prim("uv_sphere", "d", wh, H, loc=(0, -.16, .0), scale=(.105, .125, .080), segments=36, ring_count=24)
    K.prim("uv_sphere", "d", dk, H, loc=(0, -.285, .045), scale=(.046, .034, .034), segments=28, ring_count=18)
    J = K.empty("dgj", (0, -.12, -.055), H)
    K.prim("uv_sphere", "d", K.pbr("dgm", (.20, .02, .02), .4), J, loc=(0, -.05, -.005), scale=(.065, .085, .026), segments=28, ring_count=16)
    K.prim("uv_sphere", "d", K.pbr("dgq", (.90, .20, .14), .35, coat=.5, sss=.2), J, loc=(0, -.10, -.03), scale=(.038, .075, .014), segments=28, ring_count=16)
    R_ = []
    for q in (-1, 1):
        e = K.empty("dge", (q * .15, .02, .16), H)
        K.prim("uv_sphere", "d", fu, e, loc=(q * .045, 0, -.11), scale=(.050, .075, .145), rot=(0, -q * .35, 0), segments=32, ring_count=22)
        R_.append((e, q))
    K.prim("torus", "d", K.pbr("dgc", (.05, .50, .42), .4, coat=.5), E, loc=(0, -.01, .52), major_radius=.135, minor_radius=.022, major_segments=44)
    K.prim("cylinder", "d", K.pbr("gol", (1, .66, .22), .22, 1.), E, loc=(0, -.155, .47), rot=(PI / 2, 0, 0), radius=.035, depth=.012, vertices=30)
    ey = Z5.eyes(H, .050, .070, -.135, .115)

    def act(t, look=(0, 0), yaw=0., nod=0., tilt=0., talk=0., wide=.2, blink=9.):
        T.rotation_euler.z = .6 * math.sin(t * 13)
        H.rotation_euler = (nod, tilt, yaw)
        J.rotation_euler.x = .15 + .4 * talk
        for e, q in R_:
            e.rotation_euler = (0, q * (.10 + .06 * math.sin(t * 4 + q)), 0)
        Z5.look(ey, look[0], look[1], .050, blink, wide)
    return E, act
