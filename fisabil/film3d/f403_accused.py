"""FILM 4, scene 3: bring in the accused. It is a mountain, and it is crying.

Lines: 0 Z bring in the accused | 1 B this is... a mountain | 2 Z a volcano. he came from India | 3 B he is crying | 4 Z this is lava | 5 B then he cries lava | 6 Z I am the prosecution. I'll prove he is the killer | 7 B and me |
8 Z you are his lawyer | 9 B but I don't know the law | 10 Z neither does the judge. let's begin | 11 B don't be afraid, my client. Burghi is with you | 12 B my hand!
"""
import math
import random

try:
    import bpy
    import numpy as np
    import cast as C
    import court as Q
    import kit as K
    import space3 as S3
    from f402_crowd import TALK, bench_set, place
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(2, 2, "Princeton")]
TALK_UP = ((.36, -.40, 1.36, -.5, .3), (-.30, -.16, .98, 1.3, 0.))
SKY = dict(top=(.03, .02, .13), mid=(.52, .04, .14), low=(1., .26, .03), sun=(-.6, 1., .05))


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_gate)), dict(t0=w(1) - .3, f=live(s_mountain)), dict(t0=w(2) - .3, f=live(s_raft)), dict(t0=T.we(2) + .15, f=live(s_shuffle)), dict(t0=w(3) - .3, f=live(s_cry)),
            dict(t0=w(4) - .3, f=live(s_drip)), dict(t0=w(5) - .3, f=live(s_tissue)), dict(t0=w(6) - .3, f=live(s_pros)), dict(t0=w(7) - .3, f=live(s_andme)), dict(t0=w(8) - .3, f=live(s_wigged)),
            dict(t0=w(9) - .3, f=live(s_law)), dict(t0=w(10) - .3, f=live(s_judge)), dict(t0=w(11) - .3, f=live(s_pat)), dict(t0=w(12) - .3, f=live(s_hand))]


class Smoke:
    """Soft grey balls that rise and grow from a point."""

    def __init__(self, n=26, seed=1, col=(.16, .10, .14), size=.16):
        r = random.Random(seed)
        m = K.pbr("smk", col, .95, bump=.6, bscale=5, col2=tuple(x * 1.8 for x in col), cscale=3)
        self.O = [(K.prim("ico_sphere", "sm", m, None, subdivisions=3, radius=1.), r.uniform(0, 1), r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(.7, 1.3)) for _ in range(n)]
        self.size = size

    def move(self, t, at, h=1.8, sp=.35, k=1.):
        for o, a, x, y, s in self.O:
            q = (t * sp + a) % 1
            o.location = (at[0] + (.12 + .55 * q) * x * self.size * 5 + .15 * h * q * q, at[1] + (.12 + .55 * q) * y * self.size * 4, at[2] + h * q)
            o.scale = (self.size * s * (.35 + 1.3 * q) * min(1, (1 - q) * 5) * k + 1e-4,) * 3


def s_gate(S, T):
    """Two leaves as tall as a house swing open. Behind them: red light, smoke, chains."""
    h, P = Q.jungle(21, n=30, r0=8., **SKY)
    gm = [K.pbr("gt%d" % i, c, .45, coat=.4, col2=d, cscale=2.) for i, (c, d) in enumerate((((.02, .24, .10), (.06, .42, .10)), ((.45, .04, .16), (.70, .12, .10))))]
    D = []
    for q in (-1, 1):
        E = K.empty("gate", (q * 2.0, 1.2, 0))
        v, f = Q.leaf("g", L=4.6, W=1.05, n=24, bend=.12, fold=.18)
        o = K.mesh("gl", v, f, gm[0], E, loc=(-q * .95, 0, 0))
        o.rotation_euler.x = -PI / 2
        for i in range(9):
            z = .5 + .42 * i
            K.tube("gv", [(-q * .95, -.03, z), (-q * (.95 - .45), .06, z + .28), (-q * (.95 - .85 * math.sin(PI * min(1, (z / 4.6) ** .75))), .16, z + .42)], .018, gm[1], E)
            K.tube("gv", [(-q * .95, -.03, z), (-q * (.95 + .45), .06, z + .28), (-q * (.95 + .85 * math.sin(PI * min(1, (z / 4.6) ** .75))), .16, z + .42)], .018, gm[1], E)
        K.tube("gs", [(-q * .95, -.02, 0), (-q * .95, .0, 2.2), (-q * .95, .1, 4.5)], .06, gm[1], E, taper=(1.4, 1, .3))
        D.append((E, q))
    V = Q.Volcano(1.05)
    V.R.location = (0, 4.2, 0)
    SM = Smoke(30, 3)
    G = K.light("AREA", (0, 5.8, 2.2), 900, (1, .16, .03), 3, (0, 0, 1.2))
    Q.lamps(.7, (0, 1, 1.5))
    A = Q.trike((-3.6, -.3, 0), 2.2, .8), Q.trike((3.6, -.2, 0), -2.2, .8)

    def anim(t, lt, u):
        Q.sway(P, t)
        k = ease(seg(u, .12, .62))
        for E, q in D:
            E.rotation_euler.z = q * -1.75 * k + .03 * math.sin(t * 2 + q)
        hop = abs(math.sin(lt * 6)) * .10 * seg(u, .4, .5)
        V.R.location.y = lerp(4.4, 2.9, ease(seg(u, .35, 1)))
        V.pose(t, cry=0, look=(0, -.4), hop=hop, sq=.05 * math.sin(lt * 12) * (hop > 0), blink=lt - 1.4, arms=(.5, .5))
        SM.move(t, (0, V.R.location.y, 2.3), 2.4)
        G.data.energy = 900 * (.7 + .3 * math.sin(t * 7) * math.sin(t * 3.1))
        cam((lerp(-1.1, .15, ease(u)), lerp(-5.6, -4.4, u), lerp(.7, 1.5, u)), (0, 1.2, lerp(2.2, 1.45, u)), 27, roll=lerp(-.08, .03, u))
        return {}
    return anim


def court(seed=22, robot_wig=False, n=34, chains=True):
    h, P = Q.jungle(seed, n=n, r0=6., **SKY)
    V = Q.Volcano(1., chains)
    Q.lamps(.95, (0, 0, 1.2))
    return h, P, V


def s_mountain(S, T):
    """Burghi looks up. And up. The mountain looks down, embarrassed."""
    h, P, V = court()
    V.R.location, V.R.scale = (.75, .9, 0), (1.35,) * 3
    V.R.rotation_euler.z = -.45
    b = Q.burghi(False)
    SM = Smoke(24, 5)

    def anim(t, lt, u):
        Q.sway(P, t)
        SM.move(t, (.75, .9, 3.0), 1.6)
        k = ease(seg(u, .05, .6))
        place(b, -1.0, -.75, 0, .75)
        C.act(t, T.amp(t, "B"), look=(.5, lerp(-.2, 1, k)), wide=lerp(.1, .8, k), brow=-.2, yaw=.35, nod=lerp(.1, -.34, k), arms=(.2, lerp(.2, 1.2, seg(u, .6, .75))), blink=lt - .6)
        V.pose(t, look=(-.6, -.8), smile=-.3, arms=(.35, .35), blink=lt - 1.0, sq=.01 * math.sin(lt * 3))
        cam((lerp(-2.4, -1.9, ease(u)), lerp(-3.6, -4.4, u), lerp(.55, 1.0, u)), (lerp(-.4, .05, u), .1, lerp(1.0, 1.55, k)), 27, roll=lerp(.10, -.05, u))
        return {}
    return anim


INDIA = [(-.10, 1.05), (.16, 1.0), (.34, .78), (.62, .62), (.95, .60), (.86, .42), (.55, .40), (.42, .12), (.22, -.22), (.10, -.62), (.0, -.98), (-.12, -.70), (-.26, -.28), (-.34, .08), (-.58, .16), (-.62, .34), (-.40, .52), (-.28, .82)]


def s_raft(S, T):
    """India was an island then, and it was moving. He is the captain."""
    Q.dusk(top=(.02, .10, .22), mid=(.05, .40, .42), low=(1., .52, .16), sun=(.5, 1, .08))
    sea = K.pbr("sea", (.0, .22, .30), .06, coat=1., bump=.9, bscale=1.6, col2=(.0, .34, .36), cscale=.8)
    W = K.terrain("sea", sea, (60, 60), 200, lambda x, y: .10 * math.sin(x * 1.1 + y * .5) + .07 * math.sin(y * 1.9 - x * .4) + .05 * K.fbm(x, y, 0, 3))
    R = K.empty("raft")
    lm, sd = K.pbr("il", (.05, .30, .06), .8, bump=.8, bscale=6, col2=(.22, .34, .05), cscale=2), K.pbr("is", (.85, .60, .28), .85, bump=.4, bscale=14)
    s = 2.1
    for m, g, z0, z1 in ((sd, 1.06, -.5, .10), (lm, .96, .0, .22)):
        n = len(INDIA)
        P2 = []
        for i in range(n):                                                           # smooth outline
            a, b, c, d = (Vector(INDIA[(i + j) % n]) for j in (-1, 0, 1, 2))
            for q in (0, .25, .5, .75):
                P2.append(.5 * ((2 * b) + (c - a) * q + (2 * a - 5 * b + 4 * c - d) * q * q + (3 * b - a - 3 * c + d) * q ** 3))
        m_ = len(P2)
        v = [(p.x * s * g, p.y * s * g, z1) for p in P2] + [(p.x * s * g * 1.03, p.y * s * g * 1.03, z0) for p in P2]
        K.mesh("isl", v, [tuple(range(m_ - 1, -1, -1))[::-1]] + [(i, i + m_, (i + 1) % m_ + m_, (i + 1) % m_) for i in range(m_)], m, R, smooth=False)
    V = Q.Volcano(.72, False)
    V.R.parent, V.R.location = R, (-.25, .55, .20)
    P = Q.plants([(1.35, 1.0, .2, .42, "t"), (.75, 1.25, .2, .38, "t"), (.45, -.35, .2, .36, "t"), (-.95, .65, .2, .36, "p"), (.05, -1.1, .2, .3, "f")], 6)
    for c, _ in P:
        c.parent.parent = R
    fl = K.pbr("sail", (.95, .42, .06), .6, col2=(.85, .10, .10), cscale=1.2)
    SM = Smoke(26, 8, (.30, .20, .24), .13)
    K.light("AREA", (-4, -6, 6), 900, (1, .82, .66), 3, (0, 0, .8))
    K.light("AREA", (5, 4, 5), 700, (1, .5, .25), 3, (0, 0, .8))

    def anim(t, lt, u):
        Q.sway(P, t, 2.5)
        x = lerp(-1.4, .8, u)
        R.location = (x, 0, .10 + .06 * math.sin(lt * 2.1))
        R.rotation_euler = (.05 * math.sin(lt * 2.1 + 1), .06 * math.sin(lt * 1.7), .25 + .10 * math.sin(lt * .8))
        W.location = (-lt * .8 % 5.7 - 2.8, 0, 0)
        V.pose(t, smile=.7, brow=.4, look=(.7, .1), arms=(.2, 2.2 + .15 * math.sin(lt * 5)), blink=lt - 1.0, cry=0)
        SM.move(t, (x - .25, .55, 1.95), 1.5)
        cam((lerp(2.6, -.6, ease(u)), lerp(-5.2, -5.6, u), lerp(5.6, 4.4, u)), (x * .8, .0, .45), 29, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_shuffle(S, T):
    """He takes his place, one shy hop at a time. The front row hops with him, not by choice."""
    h, P, V = court(23)
    A = [Q.baby((x, y, 0), a, s) for x, y, a, s in ((-1.6, -.9, 2.6, 1.0), (-.6, -1.25, 2.9, 1.15), (.5, -1.2, -2.9, 1.05), (1.5, -.85, -2.6, .95))]
    SM = Smoke(24, 9)

    def anim(t, lt, u):
        Q.sway(P, t)
        p = lt * 2.6
        hop = .16 * abs(math.sin(PI * p))
        V.R.location = (lerp(-2.6, .1, min(1, u * 1.05)), .9, 0)
        V.R.rotation_euler.z = .25
        V.pose(t, cry=.6, look=(.3, -.5), hop=hop, sq=.09 * math.cos(2 * PI * p) * -.6, arms=(.6, .6), blink=lt - .8)
        SM.move(t, (V.R.location.x, .9, 2.35 + hop), 1.5)
        for i, (R, e) in enumerate(A):
            R.location.z = .16 * max(0, math.sin(PI * (p % 1) - .3))
        cam((lerp(1.4, .5, u), lerp(-4.0, -4.4, u), .85), (lerp(-1.0, .1, ease(u)), .4, 1.0), 27, roll=.02 * math.sin(PI * 2 * p) * math.exp(-3 * (p % 1)))
        return {}
    return anim


def s_cry(S, T):
    """Two very big eyes."""
    h, P, V = court(24)
    b = Q.burghi(False)
    SM = Smoke(16, 10)

    def anim(t, lt, u):
        Q.sway(P, t)
        V.R.location = (.35, .35, 0)
        V.pose(t, cry=1., look=(-.5, lerp(-.6, .2, u)), smile=-1, arms=(.4, .4), sq=.015 * math.sin(lt * 16), blink=lt - .7)
        SM.move(t, (.35, .35, 2.3), 1.2)
        place(b, -.88, -.95, 0, 1.2)
        C.act(t, T.amp(t, "B"), look=(.6, .3), wide=.6, brow=-.7, yaw=-.35, arms=(.4, 1.3), blink=lt - .4)
        cam((lerp(.9, .1, ease(u)), lerp(-3.1, -2.7, u), lerp(1.45, 1.20, u)), (lerp(.15, -.02, u), 0, 1.16), 30, roll=lerp(.08, -.05, u))
        return {}
    return anim


def flame(par=None, s=1.):
    """A small cartoon flame: three tongues. Returns move(t, k)."""
    E = K.empty("flm", (0, 0, 0), par)
    M = [K.pbr("fl%d" % i, c, .4, emit=c, es=e) for i, (c, e) in enumerate((((1, .10, .0), 2.2), ((1, .34, .01), 3.), ((1, .70, .10), 4.)))]
    O = []
    for i, (x, r, hh) in enumerate(((-.05, .06, .20), (.05, .065, .25), (0, .05, .16))):
        o = K.prim("cone", "fc", M[i], E, loc=(x * s, -.012 * i, hh * .5 * s), radius1=r * s, radius2=.002, depth=hh * s, vertices=24, bevel=.02 * s)
        O.append((o, hh * s, i))
    L = K.light("POINT", (0, -.1, .15 * s), 0, (1, .45, .1), .06, parent=E)

    def move(t, k=1.):
        for o, hh, i in O:
            q = k * (1 + .28 * math.sin(t * 17 + i * 2) + .15 * math.sin(t * 29 + i))
            o.scale = (k + 1e-4, k + 1e-4, q + 1e-4)
            o.location.z = hh * .5 * q
            o.rotation_euler = (0, .20 * math.sin(t * 11 + i * 1.7), 0)
        L.data.energy = 14 * k * s * s
    return E, move


def s_drip(S, T):
    """One tear falls off, and through a leaf, and through the leaf below it."""
    Q.dusk(**SKY)
    Q.ground(5.)
    P = Q.plants([(-2.5, 3, 0, 1.5, "p"), (2.6, 3.4, 0, 1.5, "f"), (0, 6, 0, 1.6, "t"), (-3, 6, 0, 1.6, "t"), (3.6, 6.4, 0, 1.6, "t")], 5)
    lv = K.pbr("dl", (.05, .42, .10), .35, coat=.6, col2=(.16, .55, .08), cscale=3, sss=.15)
    LV = []
    for i, (x, y, z, r, a) in enumerate(((-.42, .05, 1.42, .55, .2), (.50, .0, .98, .55, PI - .2), (-.40, .05, .54, .50, .3))):
        n, m = 60, 10
        v = [(x, y, z)]
        E = K.empty("lf", (x, y, z))
        v = [(0, 0, 0)]
        for j in range(1, m + 1):
            for k in range(n):
                b = 2 * PI * k / n
                rr = r * j / m * (1 + .22 * math.cos(b))
                v.append((rr * math.cos(b), .8 * rr * math.sin(b), -.10 * (j / m) ** 2 + .012 * math.sin(b * 14) * j / m))
        f = [(0, 1 + k, 1 + (k + 1) % n) for k in range(n)] + [(1 + (j - 1) * n + k, 1 + j * n + k, 1 + j * n + (k + 1) % n, 1 + (j - 1) * n + (k + 1) % n) for j in range(1, m) for k in range(n)]
        K.mesh("lfm", v, f, lv, E)
        E.rotation_euler = (.12, 0, a)
        K.tube("lfs", [(-1.4, 0, -.3), (-.6, 0, -.03), (0, 0, .004), (r * 1.1, 0, -.09)], .018, lv, E, taper=(1.4, 1, .7, .2))
        hx = .02 - x                                                                    # the hole sits under the falling tear
        c = Vector((hx, -.12 - y, 0))
        c.rotate(E.rotation_euler.to_matrix().inverted().to_euler())
        H = K.prim("cylinder", "ho", K.pbr("hob", (.02, .01, .01), .9), E, loc=(c.x, c.y, .0), radius=.085, depth=.012, vertices=40)
        G = K.prim("torus", "hr", K.pbr("hor", (1, .25, .02), .5, emit=(1, .12, .0), es=1.6), E, loc=(c.x, c.y, .004), major_radius=.088, minor_radius=.013, major_segments=40)
        LV.append((E, H, G, z))
    d = K.prim("uv_sphere", "tr", K.pbr("trm", (.35, .02, .0), .3, emit=(1, .10, .0), es=1.3), None, segments=40, ring_count=28)
    dl = K.light("POINT", (0, 0, 0), 6, (1, .4, .1), .05)
    z = Q.ziad((.95, .85, 0), -.45)
    K.light("AREA", (-2, -2.6, 2.8), 130, (1, .8, .7), 1.4, (0, 0, 1))
    Q.lamps(.7)

    def anim(t, lt, u):
        Q.sway(P, t)
        k = seg(u, .10, .80)
        q = 2.15 - 2.1 * k ** 1.35
        d.location = (.02, -.12, q)
        dl.location = (.02, -.35, q)
        d.scale = (.062, .062, .085)
        for E, H, G, zz in LV:
            a = seg(zz - q, 0, .14)
            H.scale = G.scale = (a + 1e-4, a + 1e-4, 1)
            E.rotation_euler.y = .16 * math.exp(-5 * max(0, zz - q)) * (q < zz) * math.sin(lt * 20)
        hands(z, HANG, TALK_UP, ease(seg(u, .1, .3)))
        K.face(z, brows=.4, lids=-.1, jaw=T.amp(t, "Z"), yaw=-.35, pitch=lerp(-.05, .25, k), blink=lt - .5)
        cam((lerp(-.7, .2, ease(u)), lerp(-2.7, -2.5, u), lerp(1.75, .95, ease(u))), (.10, .1, lerp(1.55, .80, ease(u))), 28, roll=lerp(-.08, .05, u))
        return {}
    return anim




def s_tissue(S, T):
    """A handkerchief for the poor thing. It lasts one second."""
    h, P, V = court(25)
    b = Q.burghi(False)
    H = K.empty("hk")
    n = 16
    v = [(.17 * (i / n * 2 - 1), .025 * math.sin(i * .9 + j * .6), .17 * (j / n * 2 - 1)) for j in range(n + 1) for i in range(n + 1)]
    cl = K.mesh("hkc", v, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)], K.pbr("hkm", (.95, .92, .98), .8, col2=(.95, .45, .55), cscale=6), H)
    E, mv = flame(H, 1.3)
    ash = K.prim("ico_sphere", "ash", K.pbr("asm", (.03, .02, .03), .9, bump=1., bscale=20), H, subdivisions=3, radius=.04)
    SM = Smoke(14, 11, (.08, .06, .08), .06)
    f0 = .95

    def anim(t, lt, u):
        Q.sway(P, t)
        V.R.location, V.R.rotation_euler.z = (.62, .45, 0), -.35
        k = seg(lt, f0, f0 + .55)
        V.pose(t, cry=1., look=(-.8, -.1), smile=lerp(-.6, -1, k), arms=(.3, .3), blink=lt - f0 - .5)
        place(b, -.78, -.35, 0, .95)
        a = lerp(1.0, 1.75, ease(seg(lt, .1, .6)))
        C.act(t, T.amp(t, "B"), look=(.7, lerp(.4, -.1, k)), wide=lerp(.1, .8, k), brow=lerp(.8, -.6, k), yaw=.10, arms=(.2, a), blink=lt - .3)
        H.location = (-.18, -.78, 1.02)
        cl.scale = (max(.02, 1 - k),) * 3
        mv(t, math.sin(PI * min(1, seg(lt, f0 - .1, f0 + .8))) * .9 + 1e-3)
        ash.scale = (k + 1e-3,) * 3
        SM.move(t, (-.18, -.78, 1.05), .7, .8, seg(lt, f0 + .3, f0 + .8))
        cam((lerp(-1.2, -.2, ease(u)), lerp(-3.0, -2.5, u), lerp(1.2, 1.35, u)), (-.05, 0, 1.10), 29, roll=lerp(.09, -.05, u))
        return {}
    return anim


def stand(loc=(0, 0, 0)):
    """The prosecutor's stand: a hollow stump with a leaf of notes."""
    E = K.empty("std", loc)
    wd = K.pbr("sdw", (.30, .12, .05), .7, bump=1., bscale=10, col2=(.46, .22, .09), cscale=5)
    o = K.prim("cylinder", "s0", wd, E, loc=(0, 0, .50), radius=.34, depth=1.0, vertices=64)
    K.prim("cylinder", "s1", K.pbr("sdt", (.72, .45, .20), .6, bump=.3, bscale=20), E, loc=(0, 0, 1.0), radius=.36, depth=.05, vertices=64, bevel=.015)
    for k in range(6):
        a = k * 1.05
        K.tube("s2", [(.32 * math.cos(a), .32 * math.sin(a), .35), (.42 * math.cos(a), .42 * math.sin(a), .10), (.62 * math.cos(a), .62 * math.sin(a), -.02)], .07, wd, E, taper=(1, .9, .4))
    v, f = Q.leaf("n", L=.36, W=.12, n=10, bend=.15, fold=.1)
    K.mesh("s3", v, f, K.pbr("sdl", (.10, .50, .12), .4, coat=.4), E, loc=(.08, .10, 1.04))
    return E


def s_pros(S, T):
    """Ziad has found his role. The camera agrees."""
    h, P, V = court(26)
    stand((0, 0, 0))
    z = Q.ziad((0, .52, 0), 0)
    V.R.location = (2.35, 2.2, 0)
    K.light("SPOT", (-1.6, -3.5, .35), 330, (1, .72, .5), .2, (0, .4, 1.6), angle=38)
    a1 = T.w(6, 2) - T.w(6) + .3

    def anim(t, lt, u):
        Q.sway(P, t)
        k = ease(seg(lt, a1 - .2, a1 + .2))
        hands(z, ((.28, -.42, 1.12, .1, .6), (-.28, -.42, 1.12, .1, .6)), ((.62, -.30, 1.52, -.05, .1), (-.28, -.42, 1.12, .1, .6)), k)
        K.face(z, brows=lerp(.1, .6, k), lids=lerp(-.25, .25, k), jaw=T.amp(t, "Z"), yaw=lerp(-.05, .30, k), pitch=-.05, blink=lt - .9)
        V.pose(t, cry=.5, look=(-.6, -.2), wide=.4 * k, smile=-.9, blink=lt - a1 - .3, sq=-.04 * k)
        cam((lerp(-1.3, -.45, ease(u)), lerp(-2.7, -2.2, u), lerp(.65, .85, u)), (lerp(.05, .28, k), .5, 1.42), 27, roll=lerp(-.14, .05, u))
        return {}
    return anim


def s_andme(S, T):
    """And me?"""
    h, P, V = court(27, n=26)
    b = Q.burghi(False)
    z = Q.ziad((1.25, .9, 0), -.7)
    V.R.location = (-1.75, 1.6, 0)

    def anim(t, lt, u):
        Q.sway(P, t)
        k = ease(seg(u, .2, .5))
        place(b, 0, -.15, 0, 0)
        C.act(t, T.amp(t, "B"), look=(lerp(-.7, .8, k), .3), wide=.25, brow=.6, yaw=lerp(-.4, .45, k), tilt=.14 * k, arms=(lerp(.2, 1.5, k), .2), blink=lt - .3)
        V.pose(t, cry=.4, look=(.8, -.2), blink=lt - .7)
        hands(z, HANG, ((.20, -.38, 1.25, .1, 1.1), (-.24, -.40, 1.20, .1, 1.1)))
        K.face(z, brows=.7, lids=.1, jaw=0, yaw=-.15, blink=lt - .6)
        cam((lerp(.5, -.15, ease(u)), lerp(-2.5, -2.2, u), lerp(1.15, 1.28, u)), (.05, 0, 1.16), 28, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_wigged(S, T):
    """A very small wig arrives by air."""
    h, P, V = court(28, n=26)
    b = Q.burghi(True)
    W = bpy.data.objects["bwig"]
    z0 = W.location.copy()
    V.R.location = (1.7, 1.5, 0)
    B = Q.Bugs(16, ((-2, 2), (-.5, 2), (.8, 2.6)), 6)
    f = T.w(8, 1) - T.w(8) + .3

    def anim(t, lt, u):
        Q.sway(P, t)
        B.move(t)
        k = seg(lt, f - .5, f)
        a, hit = max(0, lt - f), lt > f
        W.location = (z0.x + .25 * (1 - k), z0.y, z0.z + 1.2 * (1 - k * k))
        W.rotation_euler = (0, 2.5 * (1 - k) + .15 * math.exp(-5 * a) * math.sin(a * 20) * hit, 0)
        d = math.exp(-6 * a) * math.cos(a * 18) * hit
        place(b, -.10, 0, 0, .05)
        C.act(t, 0, look=(0, lerp(1, .0, seg(lt, f + .15, f + .4))), wide=.5, brow=lerp(-.4, 1, seg(lt, f + .3, f + .6)), nod=.14 * d, tilt=.06 * d, arms=(.3, .3), blink=lt - f)
        V.pose(t, cry=.2, look=(-.8, -.1), smile=lerp(-.8, .5, seg(lt, f + .3, f + .7)), brow=-.3, blink=lt - .4)
        cam((lerp(-.8, .15, ease(u)), lerp(-1.9, -2.2, u), lerp(1.4, 1.2, u)), (.05, 0, lerp(1.28, 1.18, u)), 30, roll=lerp(-.10, .05, u))
        return {}
    return anim


def book(s=1.):
    """The law, an old heavy book with a golden scale on it. Returns (root, open(0..1))."""
    R = K.empty("bk")
    R.scale = (s,) * 3
    cv, pg, gd = K.pbr("bkc", (.40, .02, .06), .45, coat=.5, bump=.3, bscale=30), K.pbr("bkp", (.92, .84, .66), .8, bump=.3, bscale=60), K.pbr("bkg", (1, .62, .18), .2, 1.)
    H = []
    for q in (-1, 1):
        E = K.empty("bh", (0, 0, 0), R)
        K.prim("cube", "b0", cv, E, loc=(q * .20, .035, 0), scale=(.20, .012, .27), bevel=.01, size=2)
        K.prim("cube", "b1", pg, E, loc=(q * .185, .0, 0), scale=(.18, .028, .25), bevel=.012, size=2)
        for z in (-.22, .22):
            K.prim("cube", "b2", gd, E, loc=(q * .36, .037, z), scale=(.045, .015, .05), bevel=.006, size=2)
        for j in range(8):
            K.prim("cube", "b3", K.pbr("bki", (.10, .04, .03), .8), E, loc=(q * .19, -.029, .19 - .054 * j), scale=(.13 - .02 * (j % 3), .001, .006), size=2)
        H.append((E, q))
    # the golden scale on the cover
    c = K.empty("bs", (.20, .052, 0), H[1][0])
    K.tube("b4", [(0, 0, -.12), (0, 0, .12)], .010, gd, c)
    K.tube("b4", [(-.10, 0, .09), (0, 0, .11), (.10, 0, .09)], .008, gd, c)
    for x in (-.10, .10):
        K.prim("uv_sphere", "b5", gd, c, loc=(x, 0, .02), scale=(.045, .01, .018), segments=24, ring_count=14)

    def op(k):
        for E, q in H:
            E.rotation_euler.z = q * lerp(PI / 2, .25, k)
    return R, op


def s_law(S, T):
    """The book is upside down. It would not help the right way up."""
    h, P, V = court(29, n=26)
    b = Q.burghi(True)
    B, op = book(1.25)
    V.R.location = (1.55, 1.7, 0)
    K.light("AREA", (-.4, -2.4, 1.4), 26, (1, .88, .7), .6, (0, -.4, 1.1))

    def anim(t, lt, u):
        Q.sway(P, t)
        place(b, 0, 0, 0, 0)
        k = ease(seg(lt, .05, .4))
        r = ease(seg(u, .45, .75))
        op(k)
        B.location = (0, -.58, .80 + .02 * math.sin(lt * 4))
        B.rotation_euler = (-.55, PI * r, PI)
        C.act(t, T.amp(t, "B"), look=(.6 * math.sin(lt * 5), lerp(-.9, .3, seg(u, .75, .85))), wide=lerp(.1, .6, r), brow=-.6, tilt=.20 * math.sin(PI * r), nod=lerp(.20, 0, seg(u, .75, .85)), arms=(1.35, 1.35), blink=lt - .5)
        V.pose(t, cry=.3, look=(-.8, -.2), wide=.4 * r, smile=-.7, blink=lt - .8)
        cam((lerp(.7, -.2, ease(u)), lerp(-1.9, -2.3, u), lerp(1.55, 1.30, u)), (.05, -.1, 1.08), 29, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_judge(S, T):
    """Neither does the judge. He has the other copy. He finds it a little dry."""
    h, P = Q.jungle(30, n=40, **SKY)
    Q.bench()
    J = Q.Rex()
    J.R.location = (0, 1.02, 2.80)
    B, op = book(1.1)
    B.parent = J.head
    B.location, B.rotation_euler = (0, -1.05, -.06), (PI / 2 + .1, 0, .15)
    op(.96)
    pm = K.pbr("ppm", (.93, .86, .68), .8)
    r = random.Random(2)
    PG = [(K.prim("cube", "pp", pm, None, scale=(.07, .002, .09), size=2), r.uniform(0, 1), r.uniform(-.6, .6), r.uniform(-3, 3)) for _ in range(14)]
    Q.lamps(1.05, (0, .4, 2.4))
    k2 = T.w(10, 2) - T.w(10) + .25

    def anim(t, lt, u):
        Q.sway(P, t)
        q = .5 + .5 * math.sin(lt * 9)
        J.pose(t, jaw=.16 + .22 * q, look=(.3 * math.sin(lt * 2), .3), lids=.40, pitch=.10 + .05 * q, roll=.10 * math.sin(lt * 4.5), blink=lt - 1.0, arms=(.6, .6), coo=.25 * seg(lt, k2 + .2, k2 + .6))
        for o, a, x, s in PG:
            p = (lt * .55 + a) % 1
            o.location = (x * (.3 + p) + .06 * math.sin(lt * 5 + s), .10 - .5 * p, 2.72 - 1.05 * p)
            o.rotation_euler = (s + lt * 2, s * lt * .6, lt * s * .5)
        cam((lerp(1.5, -.3, ease(u)), lerp(-2.9, -3.3, u), lerp(2.3, 2.7, u)), (0, .1, lerp(2.72, 2.5, u)), 30, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_pat(S, T):
    """A lawyer must be warm to his client. The client is warmer."""
    h, P, V = court(31, n=28)
    b = Q.burghi(True)
    SM = Smoke(18, 12)
    w2 = T.w(11, len(T.lines[11]["words"]) - 2) - T.w(11) + .2

    def anim(t, lt, u):
        Q.sway(P, t)
        V.R.location, V.R.rotation_euler.z = (.65, .35, 0), -.30
        k = ease(seg(lt, w2 - .5, w2))
        p = .10 * abs(math.sin((lt - w2) * 7)) * (lt > w2)
        SM.move(t, (.65, .35, 2.3), 1.2)
        V.pose(t, cry=lerp(.8, .1, k), look=(-.8, -.1), smile=lerp(-.8, .55, k), brow=lerp(-1, -.2, k), arms=(.3, .3), blink=lt - w2 - .2)
        place(b, lerp(-1.05, -.55, ease(seg(lt, .0, .9))), -.62, 0, lerp(1.0, .75, k))
        C.act(t, T.amp(t, "B"), look=(.6, .35), wide=.15, brow=.5, yaw=.15, tilt=-.08 * k, arms=(.2, lerp(.3, 2.1, k) + p), blink=lt - .8)
        cam((lerp(-1.5, -.35, ease(u)), lerp(-3.2, -2.7, u), lerp(1.05, 1.25, u)), (.02, 0, 1.12), 28, roll=lerp(.08, -.04, u))
        return {}
    return anim


def s_hand(S, T):
    """The hand glows. The hand bends. The hand becomes a spoon."""
    h, P, V = court(32, n=28)
    b = Q.burghi(True)
    V.R.location, V.R.rotation_euler.z = (1.25, .9, 0), -.35
    hot = K.pbr("hot", (.35, .02, .0), .3, emit=(1, .09, .0), es=1.3)
    HN = bpy.data.objects["b_hand.1"]
    for o in HN.children:
        o.data.materials.clear()
        o.data.materials.append(hot)
    SM = Smoke(16, 13, (.35, .30, .32), .05)
    D = [K.prim("uv_sphere", "dp", hot, None, segments=24, ring_count=16) for _ in range(4)]

    def anim(t, lt, u):
        Q.sway(P, t)
        k = ease(seg(u, .1, .7))
        place(b, -.10, 0, 0, .05)
        C.act(t, max(T.amp(t, "B"), .5 * (u > .5)), look=(.8, .1), wide=1., brow=-1, yaw=.30, arms=(1.2, 2.55), shake=1.4, blink=9)
        HN.scale = (1 + .10 * math.sin(lt * 9), 1, 1 + 1.3 * k)
        HN.rotation_euler = (0, .9 * k + .1 * math.sin(lt * 13), 0)
        bpy.context.view_layer.update()
        p = HN.matrix_world.translation
        SM.move(t, (p.x, p.y, p.z + .05), .8, .7)
        for i, o in enumerate(D):
            q = (lt * 1.3 + i / 4) % 1
            o.location = (p.x + .10, p.y - .02, max(.03, p.z - .10 - 1.4 * q * q))
            o.scale = (.018, .018, .028)
        V.pose(t, cry=.9, look=(-.8, .1), smile=-1, wide=.7, blink=lt - .5)
        cam((lerp(.35, -.1, ease(u)), lerp(-1.6, -2.3, u), lerp(1.5, 1.25, u)), (lerp(.25, .15, u), 0, lerp(1.25, 1.15, u)), 29, roll=lerp(.12, -.06, u) + .01 * math.sin(lt * 40))
        return {}
    return anim
