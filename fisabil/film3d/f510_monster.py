"""FILM 5, scene 10: the monster that nobody saw.

Lines: 0 B but ash falls down, so why did the fog stay | 1 Z because the monster was not ash, it was a gas | 2 B the monster... is a gas?! | 3 Z it climbed above the clouds, where no rain washes it | 4 B clever, it hid above the wipers |
5 Z and it became droplets, too small to be seen | 6 B and what did the droplets do | 7 Z a droplet is like a mirror, it sends the sunlight back to space | 8 B millions of mirrors, and nobody combs his hair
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
    from f408_play import earth
    from f409_hit import vapour
    from f507_cannons import ground
    from f508_tenth import headless, stars
    from f509_dark import ash, fall, greyland
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_rise", "s_wipers")
SOURCES = [(3, 3, "Robock 2000"), (5, 5, "Robock 2000"), (7, 7, "Robock 2000")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_down)), dict(t0=w(1) - .3, f=live(s_rise)), dict(t0=w(2) - .3, f=live(s_through)), dict(t0=w(3) - .3, f=live(s_ladder)), dict(t0=w(4) - .3, f=live(s_wipers)),
            dict(t0=w(5) - .3, f=live(s_shrink)), dict(t0=w(6) - .3, f=live(s_among)), dict(t0=w(7) - .3, f=live(s_mirror)), dict(t0=w(8) - .3, f=live(s_hair))]


def ghost(name, col=(.45, .85, 1), k=1., pw=2.0, base=.05):
    """Only an edge: clear in the middle, bright where you look along the skin."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    N, L = nt.nodes.new, nt.links.new
    out, mx, tr, em, lw, p, a = N("ShaderNodeOutputMaterial"), N("ShaderNodeMixShader"), N("ShaderNodeBsdfTransparent"), N("ShaderNodeEmission"), N("ShaderNodeLayerWeight"), N("ShaderNodeMath"), N("ShaderNodeMath")
    em.inputs[0].default_value, em.inputs[1].default_value = (*col, 1), k
    lw.inputs[0].default_value = .5
    p.operation, p.inputs[1].default_value = "POWER", pw
    a.operation, a.inputs[1].default_value = "ADD", base
    a.use_clamp = True
    L(lw.outputs[1], p.inputs[0])
    L(p.outputs[0], a.inputs[0])
    L(a.outputs[0], mx.inputs[0])
    L(tr.outputs[0], mx.inputs[1])
    L(em.outputs[0], mx.inputs[2])
    L(mx.outputs[0], out.inputs[0])
    return m


class Gas:
    """The villain of 1816: a clear, swirling, very polite sort of ghost. About 2 tall, faces -y."""

    def __init__(self, loc=(0, 0, 0), s=1., col=(.50, .80, 1), k=1.):
        E = self.E = K.empty("gas", loc)
        E.scale = (s,) * 3
        m = ghost("ghs", col, .95 * k, 1.8, .06)
        self.n = 72
        self.P = [(.02, 0), (.10, .10), (.20, .25), (.33, .50), (.46, .85), (.55, 1.15), (.57, 1.42), (.50, 1.68), (.36, 1.86), (.18, 1.95), (0, 1.98)]
        v = [(0, 0, 0)] * (self.n * len(self.P))
        f = [(j * self.n + i, j * self.n + (i + 1) % self.n, (j + 1) * self.n + (i + 1) % self.n, (j + 1) * self.n + i) for j in range(len(self.P) - 1) for i in range(self.n)]
        self.B = K.mesh("gb", v, f, m, E)
        md = self.B.modifiers.new("s", "SUBSURF")
        md.levels = md.render_levels = 1
        self.B.visible_shadow = False
        self.F = K.empty("gf", (0, 0, 1.42), E)
        self.e = Z5.eyes(self.F, .115, .185, -.50, .08)
        bk = K.pbr("gsk", (.03, .05, .16), .5)
        self.M = K.tube("gm", [(-.24, .06, .07), (-.12, -.01, -.03), (0, -.03, -.06), (.12, -.01, -.03), (.24, .06, .07)], .020, bk, self.F)
        self.M.location = (0, -.55, -.20)
        self.O = K.prim("uv_sphere", "gmo", bk, self.F, loc=(0, -.55, -.24), scale=(.10, .03, .07), segments=30, ring_count=20)
        self.br = [K.tube("gbr", [(q * .09, -.50, .27), (q * .19, -.51, .31), (q * .29, -.46, .27)], .017, bk, self.F) for q in (-1, 1)]
        self.A = []
        for q in (-1, 1):
            a = K.empty("ga", (q * .50, -.05, 1.15), E)
            t = K.tube("gat", [(0, 0, 0), (q * .18, -.06, -.10), (q * .36, -.12, -.06), (q * .52, -.18, .02)], .085, m, a, taper=(1.2, 1, .9, 1.1))
            h = K.prim("ico_sphere", "gah", m, a, loc=(q * .56, -.20, .04), scale=(.125, .10, .12), subdivisions=4)
            t.visible_shadow = h.visible_shadow = False
            self.A.append((q, a))
        sw = ghost("ghi", (.75, .92, 1), .55 * k, 1.2, .10)
        self.S = []
        for i in range(7):                                      # slow curls inside
            pts = [(.30 * math.cos(a * .8 + i), .30 * math.sin(a * .8 + i), .55 + .16 * i + .04 * math.sin(a)) for a in range(6)]
            o = K.tube("gs", [(x * (.6 + .1 * (i % 4)), y * (.6 + .1 * (i % 4)), z) for x, y, z in pts], .022, sw, E, taper=(.1, 1, 1, .1))
            o.visible_shadow = False
            self.S.append((o, i))

    def pose(self, t, look=(0, 0), wide=0., mouth=0., smile=1., brow=0., arms=(0., 0.), yaw=0., roll=0., blink=9., lids=0.):
        n = self.n
        for j, (r, z) in enumerate(self.P):
            tw = .30 * (1 - z / 2) ** 2
            for i in range(n):
                a = 2 * PI * i / n
                w = 1 + .05 * math.sin(4 * a + 3 * z - 2.2 * t) + .035 * math.sin(7 * a - 5 * z + 3.1 * t)
                self.B.data.vertices[j * n + i].co = (r * w * math.cos(a) + tw * math.sin(1.9 * t + 2 * z), r * w * .92 * math.sin(a) + tw * .5 * math.cos(1.5 * t + 2 * z), z)
        self.B.data.update()
        self.F.rotation_euler = (0, roll, yaw)
        Z5.look(self.e, look[0], look[1], .115, blink, wide)
        for e, p in self.e:
            e.scale.z *= 1 - lids
        self.M.scale = (1, 1, smile)
        self.O.hide_render = mouth < .05
        self.O.scale = (.07 + .05 * mouth, .03, .02 + .09 * mouth)
        for o in self.br:
            o.location.z = .05 * brow
        for (q, a), v in zip(self.A, arms):
            a.rotation_euler = (0, -q * (v - .5), q * .15 * math.sin(2 * t))
        for o, i in self.S:
            o.rotation_euler.z = t * (.9 + .2 * i) * (1 if i % 2 else -1)


def haze(k=1.):
    return Q.dusk(top=(.10 * k, .06 * k, .16 * k), mid=(.50 * k, .16 * k, .20 * k), low=(1. * k, .46 * k, .18 * k), sun=None, k=.9)


def s_down(S, T):
    """The last of the ash lands on his umbrella. And the sky is as red as before."""
    haze()
    greyland(11)
    b = V.burghi(False)
    U = K.empty("umb")
    n, v, m = 8, [], 10
    for j in range(m + 1):
        for i in range(n * 6):
            a, q = 2 * PI * i / (n * 6), j / m
            sc = 1 - .07 * abs(math.sin(a * n / 2)) ** .5 * q
            v.append((.82 * q * sc * math.cos(a), .82 * q * sc * math.sin(a), .36 * (1 - q * q) + .03 * (1 - abs(math.sin(a * n / 2))) * q))
    N = n * 6
    o = K.mesh("u0", v, [(j * N + i, (j + 1) * N + i, (j + 1) * N + (i + 1) % N, j * N + (i + 1) % N) for j in range(m) for i in range(N)], K.pbr("umr", (.02, .30, .62), .55, sss=.15, coat=.3), U)
    K.prim("cylinder", "u1", K.pbr("bxw", (.50, .26, .10), .65, bump=.5, bscale=7), U, loc=(0, 0, -.35), radius=.018, depth=1.5, vertices=14)
    F = ash(240, 21, ((-3, 3), (-1.4, 4), 3.4))
    PL = [K.prim("ico_sphere", "hp", K.pbr("ashg", (.20, .185, .18), .95), U, loc=(.35 * math.cos(a), .35 * math.sin(a), .33), scale=(.14, .12, .04), subdivisions=4) for a in (0, 1.4, 2.5, 4.0, 5.1)]
    headless((1.6, 11, -.2))
    K.light("AREA", (-3, -4, 4), 270, (1, .80, .62), 1.4, (0, 0, 1))
    K.light("AREA", (3.5, 4, 3.5), 420, (1, .34, .14), 2, (0, 0, 1))

    def anim(t, lt, u):
        fall(F, t)
        s = math.sin(lt * 2.6)
        place(b, -.10, 0, 0, .10 * s)
        C.act(t, T.amp(t, "B"), look=(.2 * s, lerp(-.3, .8, ease(seg(lt, .8, 1.3)))), wide=.4, brow=-.5, nod=-.10 * seg(lt, .8, 1.3), tilt=.05 * s, arms=(.6, 2.0), blink=lt - .7)
        U.location, U.rotation_euler = (.27, -.26, 1.88), (.10, .10 + .04 * s, lt * .5)
        for i, o in enumerate(PL):
            q = max(0, lt - 1.2 - .1 * i)
            o.location.z = .33 - 1.2 * q * q
        cam((lerp(-1.3, .2, ease(u)), lerp(-3.4, -3.9, u), lerp(.7, 1.3, u)), (.10, 0, lerp(1.28, 1.45, u)), 28, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_rise(S, T):
    """Something leaves the crater, and it takes off its hat. You can see the stars through it."""
    Q.dusk(top=(.01, .015, .06), mid=(.10, .05, .18), low=(.62, .16, .16), sun=None, k=.9)
    stars(110, 42)
    headless((0, 3.2, -.9), 3.4)
    K.light("POINT", (0, 3.0, 1.3), 420, (1, .22, .03), .5)
    G = Gas((0, 1.0, 0), 1.25)
    HT = K.empty("tph", (0, 0, .50), G.F)
    bk = ghost("ght", (.60, .70, 1), 1., 1.4, .22)
    K.prim("cylinder", "o2", bk, HT, radius=.42, depth=.03, vertices=60)
    K.prim("cylinder", "o3", bk, HT, loc=(0, 0, .22), radius=.28, depth=.42, vertices=60, bevel=.02)
    K.light("AREA", (-3, -4, 4), 260, (1, .72, .55), 1.4, (0, 2, 1))
    K.light("AREA", (3, 4, 5), 330, (.45, .55, 1), 2, (0, 2, 1))
    F = ash(120, 22, ((-3, 3), (-1.4, 3), 4.2))

    def anim(t, lt, u):
        fall(F, t)
        k = ease(seg(lt, .2, 1.9))
        G.E.location = (.12 * math.sin(lt * 1.2), lerp(2.7, .6, k), lerp(-1.4, .55, k))
        G.E.scale = (lerp(.5, 1.1, k),) * 3
        q = ease(seg(lt, 2.0, 2.5))
        G.pose(t, look=(.35 * math.sin(lt * 1.4), -.2), wide=.2, brow=1.0 * q, smile=1.2, mouth=0, arms=(lerp(.2, .8, k), lerp(.2, 1.9, q)), roll=.10 * math.sin(lt * 1.3), blink=lt - 1.7)
        HT.location, HT.rotation_euler = (.30 * q, 0, .50 + .45 * q), (0, .5 * q, 0)
        cam((lerp(-1.8, .5, ease(u)), lerp(-5.2, -4.6, u), lerp(.6, 1.6, u)), (0, 0, lerp(1.1, 1.85, ease(u))), 28, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_through(S, T):
    """He puts his hand in. It comes out on the other side."""
    haze(.75)
    greyland(12)
    G = Gas((.62, .25, .05), .92)
    b = V.burghi(False)
    K.light("AREA", (-3, -4, 4), 220, (1, .80, .62), 1.4, (0, 0, 1))
    K.light("AREA", (3.5, 4, 3.5), 380, (1, .34, .14), 2, (0, 0, 1))
    PF = [(K.prim("ico_sphere", "pf", vapour("ghp", (.75, .90, 1), .35), None, subdivisions=4, radius=1.), i / 8) for i in range(8)]

    def anim(t, lt, u):
        s = math.sin(lt * 6)
        G.pose(t, look=(-.6, -.2), wide=.4, brow=.8, mouth=.35 + .3 * s, smile=1, arms=(1.4, 1.5 + .2 * s), yaw=-.35, roll=.06 * s, blink=lt - 1.1)                 # it is ticklish
        place(b, -.62 + .04 * s, -.05, 0, .75)
        C.act(t, T.amp(t, "B"), look=(.7, .2), wide=.9, brow=-.9, tilt=-.10, arms=(.5, 1.65 + .1 * s), blink=lt - .8)
        for o, p in PF:
            q = (lt * .8 + p) % 1
            o.location = (.12 + .25 * math.sin(p * 40) * q, -.30 - .2 * q, 1.0 + .55 * q * math.cos(p * 23))
            o.scale = ((.04 + .13 * q) * (1 - q) ** .6 + 1e-4,) * 3
        cam((lerp(.8, -.5, ease(u)), lerp(-3.2, -3.5, u), lerp(.9, 1.3, u)), (.08, 0, lerp(1.12, 1.20, u)), 29, roll=lerp(.09, -.06, u))
        return {}
    return anim


def cloudfloor(n=46, seed=3, z=0., box=(6, 5), name="clf", col=(.86, .88, .96), s0=(.5, 1.2)):
    from f409_hit import inst, lumps
    r = random.Random(seed)
    D = lumps([K.pbr(name, col, .95, sss=.25)], 6)
    O = []
    for i in range(n):
        o = inst(D[i % 6])
        s = r.uniform(*s0)
        o.location, o.scale, o.rotation_euler = (r.uniform(-box[0], box[0]), r.uniform(-1.2, box[1]), z + r.uniform(-.12, .10)), (1.1 * s, .85 * s, .42 * s), (0, 0, r.uniform(0, 6))
        O.append(o)
    return O


def s_ladder(S, T):
    """Below: rain. Above: a deck chair."""
    Q.dusk(top=(.02, .06, .30), mid=(.12, .30, .62), low=(.70, .62, .70), sun=None, k=.95)
    cloudfloor(60, 4, .0, (6.5, 5.0))
    G = Gas((.15, .1, .25), .95, (.55, .80, 1))
    R = V.Rain(((-3.5, 3.5), (-.9, 1.5), (-3.2, -.25)), 200, 4, .26, (.62, .78, 1))
    wd = K.pbr("bxw", (.50, .26, .10), .65, bump=.5, bscale=7)
    LD = K.empty("ld", (-1.45, -.75, 0))
    LD.rotation_euler = (-.10, .12, .1)
    for x in (-.17, .17):
        K.prim("cylinder", "l0", wd, LD, loc=(x, 0, -1.2), radius=.024, depth=4.0, vertices=14)
    for i in range(14):
        K.prim("cylinder", "l1", wd, LD, loc=(0, 0, -3.0 + .28 * i), rot=(0, PI / 2, 0), radius=.017, depth=.34, vertices=12)
    CH = K.empty("ch", (.15, .40, .30))                       # a striped deck chair
    st = [K.pbr("dc0", (.95, .20, .12), .8, sss=.2), K.pbr("dc1", (.97, .93, .84), .8, sss=.2)]
    for i in range(8):
        x = -.42 + .12 * i
        K.mesh("c0", [(x, -.55, .30), (x + .12, -.55, .30), (x + .12, .05, .22), (x, .05, .22), (x + .12, .50, 1.15), (x, .50, 1.15)], [(0, 1, 2, 3), (3, 2, 4, 5)], st[i % 2], CH).modifiers.new("s", "SOLIDIFY").thickness = .015
    for q in (-.46, .56):
        K.tube("c1", [(q, -.60, .30), (q, .0, .28), (q, .55, 1.2)], .024, wd, CH)
        K.tube("c1", [(q, -.45, -.1), (q, .1, .45), (q, .25, .62)], .022, wd, CH)
    SG = K.empty("sg", (0, -.53, .08), G.F)                    # sunglasses, of course
    dk = K.pbr("shd", (.01, .01, .02), .05, coat=1.)
    for q in (-1, 1):
        K.prim("uv_sphere", "s0", dk, SG, loc=(q * .19, -.05, 0), scale=(.155, .05, .125), segments=40, ring_count=24)
    K.tube("s1", [(-.06, -.07, .02), (0, -.09, .04), (.06, -.07, .02)], .014, dk, SG)
    SU = K.prim("uv_sphere", "su", K.pbr("sun7", (1, .8, .4), .6, emit=(1, .72, .28), es=4.), None, loc=(5.5, 26, 9.5), scale=(1.5,) * 3, segments=50, ring_count=30)
    K.light("AREA", (4, -3.5, 6), 620, (1, .88, .68), 1.2, (0, 0, .5))
    K.light("AREA", (-4, -3, 1.5), 130, (.5, .65, 1), 2, (0, 0, -.5))

    def anim(t, lt, u):
        R.move(t, 7., .8)
        k = ease(seg(lt, .7, 1.7))
        s = math.sin(lt * 1.8)
        G.E.location = (lerp(-1.45, .12, k), lerp(-.55, .05, k), lerp(-1.6, .32, ease(seg(lt, .0, 1.1))) + .5 * math.sin(PI * k))
        SG.location.z = lerp(.75, .08, ease(seg(lt, 1.7, 2.0)))
        SG.scale = (seg(lt, 1.6, 1.75) + 1e-3,) * 3
        G.pose(t, look=(.3, .3), brow=.3, smile=1.3, arms=(lerp(1.4 + .4 * math.sin(lt * 9), 1.7, k), lerp(1.4 - .4 * math.sin(lt * 9), 1.75, k)), roll=.06 * s, blink=lt - .9)
        cam((lerp(-1.8, .5, ease(u)), lerp(-5.0, -5.4, u), lerp(-1.0, 1.8, ease(min(1, u * 1.5)))), (lerp(-.7, .05, ease(u)), 0, lerp(-.7, 1.18, ease(min(1, u * 1.5)))), 26, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_wipers(S, T):
    """The largest wipers in the world work and work, one floor too low."""
    Q.dusk(top=(.02, .06, .30), mid=(.12, .30, .62), low=(.70, .62, .70), sun=None, k=.95)
    CL = cloudfloor(34, 5, .85, (5.5, 1.6), s0=(.5, .95))
    for o in CL:
        o.location.y += 1.4
    G = Gas((.55, 1.6, 1.10), .74)
    gl = K.prim("cube", "gls", K.pbr("gll2", (.55, .75, .95), .05, coat=1., alpha=.16), None, loc=(0, .35, -.75), scale=(3.4, .01, 1.35), size=2)
    fr = K.pbr("sbk", (.018, .018, .025), .6, bump=.4, bscale=60)
    r = random.Random(7)
    dr = K.pbr("drp", (.7, .85, 1), .02, coat=1., alpha=.75, emit=(.5, .7, 1), es=.15)
    DR = [(K.prim("uv_sphere", "dr", dr, None, scale=(s, s * .5, s * 1.4), segments=14, ring_count=10), r.uniform(-3.2, 3.2), r.random(), r.uniform(.5, 1.2)) for s in [r.uniform(.018, .042) for _ in range(110)]]
    WP = []
    for x in (-1.6, 1.0):
        E = K.empty("wp", (x, .25, -2.0))
        K.prim("cylinder", "w0", fr, E, rot=(PI / 2, 0, 0), radius=.09, depth=.10, vertices=30)
        K.prim("cube", "w1", fr, E, loc=(0, 0, .75), scale=(.055, .02, .75), bevel=.01, size=2)
        K.prim("cube", "w2", fr, E, loc=(0, .03, 1.35), scale=(.050, .03, .95), bevel=.008, size=2)
        WP.append((E, x))
    b = V.burghi(False)
    K.light("AREA", (-3, -4.5, 4), 330, (1, .88, .72), 1.5, (0, 0, .5))
    K.light("AREA", (3.5, 4.5, 4), 380, (.6, .75, 1), 2, (0, 1, 1))
    K.light("AREA", (.3, -2, 1.5), 40, (.8, .9, 1), 1, (0, 0, -.2))

    def anim(t, lt, u):
        a = 1.05 * math.sin(lt * 4.2)
        for E, x in WP:
            E.rotation_euler.y = a
        for o, x, p, v in DR:
            q = (lt * v + p) % 1
            z = lerp(.6, -2.1, q)
            ok = True
            for E, wx in WP:                                   # wiped clean, for a moment
                an = math.atan2(x - wx, z + 2.0)
                if math.hypot(x - wx, z + 2.0) < 2.2 and abs(an) < 1.05 and ((an > a) == (math.cos(lt * 4.2) < 0)):
                    ok = q % .3 > .16
            o.hide_render = not ok
            o.location = (x, .32, z)
        G.pose(t, look=(-.4, -.7), brow=.5, mouth=.4 + .3 * math.sin(lt * 11), smile=1.3, arms=(1.0, 2.2 + .2 * math.sin(lt * 8)), roll=.08 * math.sin(lt * 5), blink=lt - 1.2)
        place(b, -.55, -.9, -1.95, .35)
        C.act(t, T.amp(t, "B"), look=(.4, .8), wide=.4, brow=-.3, nod=-.12, tilt=.08, arms=(.6, 2.4), blink=lt - .6)
        cam((lerp(1.6, -.5, ease(u)), lerp(-5.0, -5.6, u), lerp(-.9, .1, u)), (0, 0, lerp(.05, .42, u)), 25, roll=lerp(.10, -.05, u))
        return {}
    return anim


def bead(name="bdm", tint=(.85, .95, 1), es=0.):
    """A droplet as a small perfect mirror."""
    return K.pbr(name, tint, .03, 1., coat=1., emit=tint, es=es)


def s_shrink(S, T):
    """A magnifying glass, and another one behind it, and another one behind that. Finally: a droplet."""
    Q.dusk(top=(.05, .10, .36), mid=(.30, .32, .66), low=(.95, .62, .62), sun=None, k=.9)
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    GL = K.pbr("lns", (.85, .95, 1), .02, coat=0., alpha=.03)
    LS = []
    for i, (x, y, z, r_) in enumerate(((0, -1.4, 0, .62), (.0, -.3, .0, .60), (.0, .9, 0, .62))):
        E = K.empty("ln", (x, y, z))
        K.prim("torus", "l0", go, E, rot=(PI / 2, 0, 0), major_radius=r_, minor_radius=.05, major_segments=90)
        K.prim("uv_sphere", "l1", GL, E, scale=(r_, .05, r_), segments=60, ring_count=30)
        a = (-.8, .75, -.7)[i]
        K.prim("cylinder", "l2", K.pbr("bxw", (.50, .26, .10), .65, bump=.5, bscale=7), E, loc=((r_ + .38) * math.sin(a), 0, -(r_ + .38) * math.cos(a)), rot=(0, PI - a, 0), radius=.05, depth=.70, vertices=30, bevel=.02)
        LS.append((E, i))
    m = bead()
    r = random.Random(5)
    BD = []
    for i in range(90):
        x, y, z = r.uniform(-3, 3), r.uniform(1.4, 6), r.uniform(-1.8, 1.8)
        BD.append((K.prim("uv_sphere", "bd", m, None, scale=(1,) * 3, segments=36, ring_count=24), Vector((x, y, z)), r.uniform(.02, .055), r.uniform(0, 6)))
    HB = K.prim("uv_sphere", "hb", m, None, loc=(0, 1.9, 0), scale=(.27,) * 3, segments=80, ring_count=50)
    he = Z5.eyes(K.empty("he", (0, 1.9, 0)), .062, .10, -.245, .05)
    K.light("AREA", (-3, -4, 3), 330, (1, .85, .68), 1.4, (0, 1, 0))
    K.light("AREA", (3, 5, 3), 380, (.55, .62, 1), 2, (0, 1, 0))

    def anim(t, lt, u):
        k = ease(u)
        for E, i in LS:
            E.location.x = lerp((.9, -1.1, 1.0)[i], 0, ease(seg(lt, .15 * i, .7 + .25 * i))) + .02 * math.sin(lt * 2 + i)
            E.rotation_euler = (0, .10 * math.sin(lt * 1.6 + i), .12 * math.sin(lt * 1.2 + i))
        for o, c, s, p in BD:
            o.location = c + Vector((.10 * math.sin(lt * .9 + p), 0, .10 * math.cos(lt * 1.1 + p)))
            o.scale = (s,) * 3
        Z5.look(he, .3 * math.sin(lt * 2), 0, .062, lt - 2.2)
        cam((lerp(.5, 0, k), lerp(-4.6, .35, k), lerp(.30, .02, k)), (0, 2, 0), lerp(29, 33, k), roll=lerp(-.12, .06, u))
        return {}
    return anim


def s_among(S, T):
    """Burghi, very small, between golden beads."""
    Q.dusk(top=(.16, .10, .36), mid=(.62, .30, .42), low=(1., .66, .36), sun=None, k=.95)
    m = bead("bdg", (1, .86, .62))
    r = random.Random(9)
    BD = []
    for i in range(80):
        while True:
            c = Vector((r.uniform(-3.4, 3.4), r.uniform(-1.6, 6), r.uniform(-1.0, 3.4)))
            if c.y > .9 or abs(c.x) > 1.1:
                break
        s = r.uniform(.06, .30)
        BD.append((K.prim("uv_sphere", "bd", m, None, scale=(s,) * 3, segments=48, ring_count=32), c, r.uniform(0, 6), r.uniform(.5, 1.2)))
    b = V.burghi(False)
    K.light("AREA", (-3, -4, 4), 330, (1, .85, .62), 1.4, (0, 0, 1))
    K.light("AREA", (3, 4, 3), 380, (1, .45, .45), 2, (0, 0, 1))

    def anim(t, lt, u):
        for o, c, p, v in BD:
            o.location = c + Vector((.12 * math.sin(lt * v + p), .1 * math.sin(lt * .7 + p), .14 * math.cos(lt * v + p)))
        s = math.sin(lt * 1.6)
        place(b, .1 * s, 0, .12 + .08 * math.sin(lt * 1.3), .35 * s)
        b.rotation_euler.y = .12 * s
        C.act(t, T.amp(t, "B"), look=(.6 * s, .3), wide=.5, brow=-.4, tilt=.10 * s, arms=(1.5 + .2 * s, 1.7 - .2 * s), blink=lt - .8)
        cam((lerp(-1.0, .6, ease(u)), lerp(-3.7, -3.4, u), lerp(1.8, 1.2, u)), (0, 0, 1.25), 28, roll=lerp(.14, -.10, u))
        return {}
    return anim


def s_mirror(S, T):
    """Light comes to Earth in golden balls. The droplets play tennis with them."""
    K.world((.003, .005, .018), 1)
    stars(70, 44, 9, (34, 24), .03)
    for o in bpy.data.objects:
        if o.name.startswith("st"):
            o.location.z -= 8
    G = earth(5.2)
    G.location = (1.6, 2.6, -5.2)
    SU = K.prim("uv_sphere", "su", K.pbr("sun7", (1, .8, .4), .6, emit=(1, .42, .05), es=1.7), None, loc=(-9.5, 12, 7.0), scale=(2.6,) * 3, segments=60, ring_count=40)
    m = bead("bdk", (.55, .85, 1), .22)
    r = random.Random(6)
    BD = []
    for i in range(46):
        a = r.uniform(-.75, .55)
        d = 5.95 + r.uniform(-.08, .30)
        c = Vector((1.6 + d * math.sin(a), r.uniform(-1.6, 3.4) + .4, -5.2 + d * math.cos(a) * .985))
        BD.append((K.prim("uv_sphere", "bd", m, None, scale=(1,) * 3, segments=36, ring_count=24), c, r.uniform(.05, .13), r.uniform(0, 6)))
    front = sorted(BD, key=lambda q: abs(q[1].y - .2))[:9]
    ph = K.pbr("pho", (1, .8, .2), .4, emit=(1, .30, .01), es=2.4)
    PH = []
    for i in range(26):
        E = K.empty("ph")
        K.prim("uv_sphere", "p", ph, E, scale=(.055,) * 3, segments=20, ring_count=12)
        K.prim("cone", "p", ph, E, loc=(0, 0, .16), scale=(1, 1, 1), radius1=.040, radius2=0, depth=.30, vertices=16)
        PH.append((E, i % 9, (i * .377) % 1, i % 4 == 3, r.uniform(-.3, .3)))
    K.light("AREA", (-6, -4, 6), 1250, (1, .88, .66), 2, (0, 0, 0))
    K.light("AREA", (5, 3, 1), 260, (.3, .5, 1), 2, (0, 0, 0))

    def anim(t, lt, u):
        G.rotation_euler.z = .05 * lt
        for o, c, s, p in BD:
            o.location, o.scale = c + Vector((0, 0, .04 * math.sin(lt * 1.6 + p))), (s,) * 3
        d = Vector((-7.2, 2.6, 5.4)).normalized()
        for E, j, p, thru, o in PH:
            c = front[j][1]
            q = (lt * .62 + p) % 1
            if q < .5 or thru:
                x = c + d * (5.0 * (1 - 2 * q))
                v = d
            else:
                v = Vector((-.45 + o, -.35, 1)).normalized()
                x = c + v * (5.5 * (2 * q - 1))
                v = -v
            E.location = x
            E.rotation_euler = v.to_track_quat("Z", "Y").to_euler()
            E.hide_render = False
            for ch in E.children:
                ch.hide_render = thru and q > .62
        cam((lerp(2.2, -.9, ease(u)), lerp(-6.2, -7.4, u), lerp(1.0, 2.2, u)), (lerp(.6, -.2, u), 0, lerp(.8, 1.1, u)), 28, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_hair(S, T):
    """Every mirror holds a small Burghi with a comb."""
    Q.dusk(top=(.06, .16, .34), mid=(.22, .50, .60), low=(1., .72, .52), sun=None, k=1.)
    m = bead("bdc", (.92, .97, 1))
    b = V.burghi(False)
    BD = []
    for i in range(58):                                       # a wall of mirrors round him
        a = i * 2.39996
        d = .95 + .27 * math.sqrt(i)
        x, z = d * math.cos(a) * 1.25, 1.35 + d * math.sin(a) * .85
        s = .16 + .10 * ((i * 7) % 5) / 4
        BD.append((K.prim("uv_sphere", "bd", m, None, scale=(s,) * 3, segments=60, ring_count=40), Vector((x, .75 - .10 * d + (.0 if d > 1.3 else .5), z)), i))
    CM = K.empty("cm")
    pk = K.pbr("cmb", (.95, .10, .35), .3, coat=.6)
    K.prim("cube", "c0", pk, CM, scale=(.16, .012, .022), bevel=.008, size=2)
    for i in range(14):
        K.prim("cube", "c1", pk, CM, loc=(-.145 + .0223 * i, 0, -.055), scale=(.0055, .008, .042), size=2)
    K.prim("cylinder", "c2", pk, CM, loc=(-.27, 0, 0), rot=(0, PI / 2, 0), radius=.016, depth=.24, vertices=16, bevel=.004)
    HR = []
    hm = K.pbr("hrr", (.45, .12, .02), .5, coat=.3)
    H = K.empty("hh")
    for q in (-.05, 0, .05):                                    # three hairs. he had them all along?
        HR.append(K.tube("h", [(q, 0, 0), (q * 1.8, -.02, .09), (q * 2.6 + .03, -.04, .13)], .007, hm, H))
    K.light("AREA", (-2.5, -4, 4), 330, (1, .88, .70), 1.4, (0, 0, 1.2))
    K.light("AREA", (3, -2.5, 2), 90, (.6, .8, 1), 1.2, (0, 0, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 4.5)
        place(b, 0, -.10, 0, .12 * math.sin(lt * 1.5))
        C.act(t, T.amp(t, "B"), look=(.5 * math.sin(lt * 1.7), .2), wide=.2, brow=-.3, tilt=.10 + .05 * s, arms=(.7, 2.75), blink=lt - 1.2)
        CM.location, CM.rotation_euler = (.40, -.24, 1.45 + .09 * s), (0, -PI / 2 + .25, 0)
        H.location, H.rotation_euler = (.02, -.10, 1.575), (0, .4 * s, 0)
        for o, c, i in BD:
            o.location = c + Vector((.02 * math.sin(lt * 1.4 + i), 0, .03 * math.sin(lt * 1.8 + i * 2)))
        cam((lerp(.9, -.35, ease(u)), lerp(-3.0, -3.6, u), lerp(1.2, 1.45, u)), (.02, 0, 1.40), 29, roll=lerp(-.09, .06, u))
        return {}
    return anim
