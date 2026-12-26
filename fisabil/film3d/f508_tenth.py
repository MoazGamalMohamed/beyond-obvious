"""FILM 5, scene 8: the night of the tenth of April 1815.

Lines: 0 Z then came the tenth night of April | (silence; three columns of fire, and they become one) 1 B Ziad... the sky is going up | 2 Z a column forty kilometres high | 3 B aeroplanes fly under it |
4 Z history has not recorded a bigger explosion | 5 B and where is the head of the mountain | 6 Z it flew away, more than a kilometre of it | 7 B I cry when I lose one screw, and the mountain has lost its head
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
    from f409_hit import inst, lumps, vapour
    from f415_snow import birds, fly
    from f503_spots import bolt
    from f506_asleep import boat, puffs
    from f507_cannons import boom, ground
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_three", "s_rise", "s_flew")
SOURCES = [(0, 0, "Scientific American"), (2, 2, "Smithsonian"), (4, 4, "UCAR"), (6, 6, "Smithsonian")]


def shots(T):
    w = T.w
    g = T.we(0) + .25
    return [dict(t0=0, f=live(s_quiet)), dict(t0=g, f=live(s_three)), dict(t0=w(1) - .3, f=live(s_rise)), dict(t0=w(2) - .3, f=live(s_column)), dict(t0=w(3) - .3, f=live(s_plane)), dict(t0=w(4) - .3, f=live(s_book)),
            dict(t0=w(5) - .3, f=live(s_head)), dict(t0=w(6) - .3, f=live(s_flew)), dict(t0=w(7) - .3, f=live(s_cry))]


def stars(n=140, y=42, seed=8, box=(30, 26), r0=.05):
    r = random.Random(seed)
    st = K.pbr("sta", (1, 1, 1), .5, emit=(.9, .95, 1), es=3.)
    return [K.prim("ico_sphere", "st", st, None, loc=(r.uniform(-box[0], box[0]), y, r.uniform(1, box[1])), subdivisions=1, radius=r.uniform(r0, r0 * 2.6)) for _ in range(n)]


def ashes(name="ash", hot=.0):
    """Materials of an eruption cloud: from burning at the bottom to grey rose at the top."""
    return [K.pbr(name + "0", (.30, .06, .02), .95, emit=(1, .028, .0), es=.80 + .25 * hot, bump=.9, bscale=3), K.pbr(name + "1", (.13, .055, .045), .95, emit=(1, .02, .0), es=.22 + .12 * hot, bump=.9, bscale=3),
            K.pbr(name + "2", (.10, .075, .085), .95, bump=.9, bscale=3), K.pbr(name + "3", (.26, .20, .22), .95, bump=.9, bscale=3)]


class Plume:
    """An eruption column made of rolling lumps: narrow and fast at the foot, an umbrella at the top."""

    def __init__(self, n=130, H=6., r0=.35, cap=2.6, seed=1, hot=0.):
        r = random.Random(seed)
        D = lumps(ashes("ash%d" % seed, hot), 4)
        self.H, self.r0, self.cap, self.O = H, r0, cap, []
        for i in range(n):
            p = (i + .5) / n
            o = [inst(D[4 * k + i % 4]) for k in range(4)]
            self.O.append((o, p, r.uniform(0, 6.28), r.uniform(0, 1) ** .5, r.uniform(.75, 1.25), r.uniform(0, 6)))

    def move(self, t, at, k=1., v=.22, lean=0.):
        """k 0..1 = how high it has grown."""
        for os, p, a, d, s, w in self.O:
            q = (p + t * v) % 1
            h = q ** .85
            ok = h <= k * 1.02
            c = ease(seg(h, .72, 1.)) ** 1.4
            R = self.r0 * (1 + 1.1 * h) + self.cap * c * d
            z = self.H * (h if h < .86 else .86 + (h - .86) * .55) - .25 * c * d * self.cap
            aa = a + 1.6 * h + .25 * t
            g = self.r0 * s * (.75 + 1.25 * h + 1.6 * c) * min(1, 14 * (1 - q)) * min(1, q * 30 + .3)
            j = 0 if h < .10 else 1 if h < .30 else 2 if h < .66 else 3
            for i, o in enumerate(os):
                o.hide_render = not ok or i != j
            o = os[j]
            o.location = Vector(at) + Vector((R * .72 * d * math.cos(aa) + lean * h * h, R * .72 * d * math.sin(aa), z))
            o.scale = (g + 1e-4,) * 3
            o.rotation_euler = (w + t * .8, w * 2 + t * .5, w)


def night_sky(k=1.):
    return Q.dusk(top=(.004 * k, .008 * k, .035 * k), mid=(.015 * k, .03 * k, .10 * k), low=(.06 * k, .07 * k, .16 * k), sun=None, k=1.)


def s_quiet(S, T):
    """Warm windows, crickets, a moon in the rice. The last quiet minute."""
    night_sky(1.5)
    stars()
    ground(31, amp=.05)
    o, h = TB.island(4.0, 3.8, 9.0, (26, 26), 200, 1., .35)
    o.location = (.4, 13, -.2)
    for (x, y, s, r) in ((-2.1, 2.4, 1.5, .5), (2.2, 3.4, 1.4, -.5), (-.6, 5.2, 1.2, .1)):
        E = TB.hut((x, y, 0), s, r)
        K.prim("cube", "lw", K.pbr("fwi", (1, .7, .3), .4, emit=(1, .42, .09), es=2.2), E, loc=(.24, -.31, .68), scale=(.07, .008, .07), size=2)
        K.light("POINT", (x + .3, y - 1.0, .7), 10, (1, .5, .16), .15)
    for i, (x, y) in enumerate(((-3.6, 1.6), (3.6, 1.9), (1.0, 4.4), (-3.2, 4.6))):
        TB.palm((x, y, 0), 1.7, seed=i + 31)
    W = K.prim("cylinder", "pd", K.pbr("pdw", (.005, .02, .05), .02, coat=1.), None, loc=(.3, .3, .055), scale=(1.5, .7, 1), radius=1.1, depth=.02, vertices=80)
    MN = K.prim("uv_sphere", "mn", K.pbr("mnm", (.9, .92, .85), .8, emit=(.85, .92, 1), es=1.6), None, loc=(-7, 40, 13), scale=(1.5,) * 3, segments=50, ring_count=30)
    F = TB.Farmer((.95, .9, 0), -.5, (.62, .10, .05), 1.15)
    CH = TB.Farmer((1.55, 1.1, 0), -.6, (.05, .30, .45), .8, straw=False)
    LN = K.empty("lt", (0, 0, 0))
    K.prim("uv_sphere", "l", K.pbr("lgw", (1, .8, .5), .2, emit=(1, .50, .13), es=2.2), LN, scale=(.08, .08, .10), segments=24, ring_count=16)
    K.light("POINT", (0, -.12, 0), 12, (1, .5, .16), .1, parent=LN)
    K.light("AREA", (-4, 6, 8), 420, (.45, .62, 1), 2, (0, 0, 0))
    K.light("AREA", (-3, -4, 4), 60, (.35, .5, 1), 2, (0, 0, .6))
    r = random.Random(4)
    FF = [(K.prim("ico_sphere", "ff", K.pbr("ffm", (.8, 1, .3), .5, emit=(.65, 1, .15), es=5.), None, subdivisions=2, radius=.014), r.uniform(-3, 3), r.uniform(-1, 3), r.uniform(.3, 1.6), r.uniform(0, 6)) for _ in range(30)]

    def anim(t, lt, u):
        for q, x, y, z, p in FF:
            q.location = (x + .25 * math.sin(lt * .9 + p), y, z + .15 * math.sin(lt * 1.4 + p * 2))
            q.scale = (.2 + .8 * max(0, math.sin(lt * 2.3 + p)),) * 3
        F.pose(t, look=(-.5, .5), arms=(.3, .9), yaw=.2, blink=lt - 1.1)
        CH.pose(t, look=(-.5, .7), arms=(.3, 2.6), yaw=.2, wide=.3, mouth=.2, blink=lt - .7)
        LN.location = (.98, .48, .56 + .02 * math.sin(lt * 2))
        cam((lerp(-1.8, .1, ease(u)), lerp(-3.4, -3.9, u), lerp(.45, 1.1, u)), (.15, 3, lerp(1.25, 1.55, u)), 27, roll=lerp(-.07, .03, u))
        return {}
    return anim


def s_three(S, T):
    """One. Two. Three. And they lean together, and they are one."""
    dm = night_sky(1.2)
    TB.sea((.005, .03, .07), size=120)
    o, h = TB.island(3.4, 3.3, 5.8, (17, 17), 220, 2.)
    D = lumps(ashes("asq", 1.2), 3)
    r = random.Random(11)
    FC = []
    for c in range(3):
        for i in range(34):
            FC.append((inst(D[(0 if i % 3 else 3) + i % 3]), c, (i + .5) / 34, r.uniform(0, 6.28), r.uniform(.6, 1.2)))
    hot = K.pbr("htt", (1, .3, .05), .5, emit=(1, .13, .004), es=2.2)
    SP = [(K.prim("ico_sphere", "sp", hot, None, subdivisions=1, radius=r.uniform(.015, .05)), r.randrange(3), r.uniform(0, 6.28), r.uniform(.4, 1.6), r.uniform(1.5, 4.2), r.random()) for _ in range(150)]
    L = K.light("POINT", (0, -.6, 3.4), 0, (1, .20, .02), .6)
    L2 = K.light("AREA", (0, -4.5, 6.5), 0, (1, .24, .04), 2., (0, 0, 1))
    K.light("AREA", (-5, -5, 7), 160, (.35, .5, 1), 2, (0, 0, 1))
    tm = (.25, .62, .98)
    em = next(n for n in dm.data.materials[0].node_tree.nodes if n.type == "EMISSION")
    e0 = em.inputs[1].default_value

    def anim(t, lt, u):
        j = ease(seg(lt, 1.45, 2.2))
        b = boom(lt, tm + (1.75,), 4)
        em.inputs[1].default_value = e0 * (1 + 2.5 * b)
        L.data.energy, L2.data.energy = 1600 * min(1, lt * 2) * (.6 + b), 1500 * min(1, lt * 2) * (.35 + b)
        for o_, c, p, a, s in FC:
            q = (p + lt * .8) % 1
            g = seg(lt, tm[c], tm[c] + .5)
            ok = lt > tm[c] and q <= g * 1.02
            bx, by = .62 * math.cos(2.1 * c + .5), .35 * math.sin(2.1 * c + .5)
            z = 2.35 + q * (2.6 + 1.6 * j)
            m = 1 - max(j, 0) * min(1, q * 2.2)
            o_.hide_render = not ok
            o_.location = (bx * m + .15 * math.cos(a + 5 * q) * (1 + j), by * m + .15 * math.sin(a + 5 * q), z)
            k = (.11 + .30 * q * (1 + .8 * j)) * s * min(1, 8 * (1 - q)) + 1e-4
            o_.scale, o_.rotation_euler = (k,) * 3, (a + lt * 2, a, lt)
        for o_, c, a, vx, vz, p in SP:
            q = lt - tm[c] - .8 * p
            q = q % 1.6 if q > 0 else -1
            o_.hide_render = q < 0
            o_.location = (.62 * math.cos(2.1 * c + .5) * (1 - j) + vx * math.cos(a) * q, vx * math.sin(a) * q, 2.4 + vz * q - 2.6 * q * q)
        sk = .03 * b
        cam((lerp(-2.4, .6, ease(u)) + sk * math.sin(lt * 71), lerp(-11.0, -8.8, u), lerp(1.0, 1.6, u) + sk * math.sin(lt * 87)), (0, 0, lerp(1.9, 3.1, ease(u))), 27, roll=lerp(-.09, .06, u) + sk * math.sin(lt * 55))
        return {}
    return anim


def s_rise(S, T):
    """From the boat: the head goes back, and back, and back."""
    night_sky(1.6)
    TB.sea((.005, .03, .07), size=140)
    o, h = TB.island(3.4, 3.3, 5.8, (17, 17), 180, 2.)
    o.location = (1.6, 13, 0)
    P = Plume(130, 11.5, .55, 5.0, 2, .8)
    BT = boat(1.35)
    BT.rotation_euler.z = .25
    for o_ in BT.children:                                   # they have taken the sail down
        o_.hide_render = o_.name.startswith(("o3", "o4"))
    b = V.burghi(False)
    z, sc, A = V.ziad((.45, .1, .05), PI - .55)
    L = K.light("AREA", (1.6, 9.5, 5.5), 1500, (1, .26, .05), 2.5, (0, 0, 1))
    K.light("AREA", (-3, -3.5, 3), 190, (.50, .64, 1), 1.5, (0, 0, 1))
    K.light("AREA", (-7, 4, 11), 2600, (.55, .65, 1), 3, (1.6, 13, 9))
    K.light("AREA", (2.2, 2.6, 2.6), 160, (1, .34, .10), 1.2, (0, 0, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 2.2)
        P.move(t, (1.6, 13, 2.6), lerp(.35, 1., ease(seg(lt, 0, 1.6))), .16)
        L.data.energy = 1500 * (.8 + .4 * K.fbm(lt * 5, 1, 1, 3))
        BT.location, BT.rotation_euler.x = (0, 0, .10 + .05 * s), .05 * s
        k = ease(seg(lt, 0, 1.3))
        place(b, -.55, -.02, .10 + .05 * s, PI + .55)
        C.act(t, T.amp(t, "B"), look=(.3, .9), wide=.9, brow=-.9, nod=-.42 * k, tilt=.04, arms=(.9, .9), blink=9)
        z.location.z = A.location.z = .10 + .05 * s
        hands(z, HANG)
        K.face(z, brows=.5, lids=0, jaw=.2, yaw=.0, pitch=-.32 * k, blink=9)
        sc.rotation_euler = (.6 + .1 * math.sin(lt * 7), .3, 0)
        cam((lerp(-1.3, -.2, ease(u)), lerp(-3.3, -4.2, u), lerp(1.1, .55, ease(u))), (lerp(.1, .6, u), 5, lerp(2.0, 4.4, ease(u))), 24, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_column(S, T):
    """The edge of the world, seen from the side: sea, clouds, blue air, black. The column needs all of it."""
    K.world((.002, .004, .012), 1)
    stars(160, 60, 9, (44, 34), .06)
    m = bpy.data.materials.new("air")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    N, Lk = nt.nodes.new, nt.links.new
    out, em, tc, sp, rp, tr, mx = N("ShaderNodeOutputMaterial"), N("ShaderNodeEmission"), N("ShaderNodeTexCoord"), N("ShaderNodeSeparateXYZ"), N("ShaderNodeValToRGB"), N("ShaderNodeBsdfTransparent"), N("ShaderNodeMixShader")
    e = rp.color_ramp.elements
    e[0].position, e[0].color = .0, (1, .42, .16, 1)
    e[1].position, e[1].color = 1., (0, 0, .01, 0)
    for p, c in ((.14, (.55, .42, .50, .95)), (.32, (.05, .24, .66, .85)), (.62, (.01, .05, .25, .5))):
        q = e.new(p)
        q.color = c
    Lk(tc.outputs["Generated"], sp.inputs[0])
    Lk(sp.outputs[1], rp.inputs[0])
    Lk(rp.outputs[0], em.inputs[0])
    Lk(rp.outputs[1], mx.inputs[0])
    Lk(tr.outputs[0], mx.inputs[1])
    Lk(em.outputs[0], mx.inputs[2])
    Lk(mx.outputs[0], out.inputs[0])
    K.prim("plane", "ai", m, None, loc=(0, 30, 5.5), rot=(PI / 2, 0, 0), size=1).scale = (90, 16, 1)
    # a curved sea
    g = K.terrain("cs", K.pbr("tse", (.0, .10, .20), .2, coat=.5, bump=.4, bscale=2, col2=(.0, .04, .10), cscale=.25), (80, 60), 120, lambda x, y: -.010 * (x * x + y * y))
    o, h = TB.island(1.1, 1.6, 2.6, (8, 8), 150, 2.)
    P = Plume(190, 9.2, .30, 5.2, 3, .6)
    r = random.Random(3)
    CL = [(K.prim("ico_sphere", "cl", vapour("cl8", (.95, .85, .88), .60), None, subdivisions=4, radius=1.), r.uniform(-10, 10), r.uniform(-4, 9), r.uniform(.4, 1.0)) for _ in range(26)]
    K.light("AREA", (-9, -7, 8), 2600, (1, .80, .62), 3, (0, 0, 4))
    K.light("AREA", (8, 5, 9), 1500, (.35, .55, 1), 3, (0, 0, 5))
    K.light("POINT", (0, -.9, 1.3), 260, (1, .22, .02), .3)
    # a ruler of light: four ten-kilometre steps
    tk = K.pbr("dot", (1, 1, 1), .5, emit=(1, .92, .7), es=1.6)
    TK = []
    for i in range(5):
        TK.append((K.prim("cylinder", "tk", tk, None, loc=(-2.6, -1, .3 + 2.05 * i), rot=(0, PI / 2, 0), radius=.030, depth=.55 if i in (0, 4) else .32, vertices=12), i))
    RL = K.prim("cylinder", "rl", tk, None, radius=.022, depth=1., vertices=12)

    def anim(t, lt, u):
        P.move(t, (0, 0, .85), 1, .13)
        for q, x, y, s in CL:
            q.location, q.scale = (x + .15 * lt, y, 1.15 + .35 * s - .010 * (x * x + y * y)), (1.4 * s, .9 * s, .22 * s)
        k = ease(seg(lt, .3, 1.7))
        H = 8.2 * k + 1e-3
        RL.location, RL.scale = (-2.6, -1, .3 + H / 2), (1, 1, H)
        for q, i in TK:
            q.hide_render = 2.05 * i > H + .02
        cam((lerp(3.6, -1.2, ease(u)), lerp(-10.5, -17.5, ease(u)), lerp(1.4, 5.2, ease(u))), (0, 0, lerp(1.6, 4.7, ease(u))), 28, roll=lerp(.10, -.04, u))
        return {}
    return anim


def plane():
    """A cheerful airliner, about 5 long, nose to -x."""
    E = K.empty("pln")
    wh, bl, dk = K.pbr("plw", (.94, .94, .92), .3, coat=.6), K.pbr("plb", (.02, .28, .62), .3, coat=.6), K.pbr("pld", (.02, .03, .05), .1, coat=1.)
    o = V.lathe("p0", [(0, -2.6), (.14, -2.54), (.34, -2.28), (.48, -1.8), (.52, -1.2), (.52, 1.0), (.42, 1.8), (.24, 2.4), (.08, 2.7), (0, 2.72)], wh, E, n=60)
    o.rotation_euler.y = PI / 2
    K.prim("cube", "p1", bl, E, loc=(-.2, -.506, -.10), scale=(1.7, .02, .035), size=2)
    for q in (-1, 1):
        w = K.mesh("p2", [(-.55, 0, 0), (.45, 0, 0), (1.25, q * 2.6, .25), (.80, q * 2.6, .25)], [(0, 1, 2, 3) if q > 0 else (3, 2, 1, 0)], wh, E, smooth=False)
        w.modifiers.new("s", "SOLIDIFY").thickness = .08
        w.location = (0, q * .42, -.20)
        o = V.lathe("p3", [(.13, -.32), (.17, -.28), (.17, .20), (.09, .36), (0, .36)], bl, E, n=36)
        o.rotation_euler.y, o.location = PI / 2, (.05, q * 1.25, -.34)
        t = K.mesh("p4", [(2.0, 0, 0), (2.55, 0, 0), (2.85, q * .95, .08), (2.6, q * .95, .08)], [(0, 1, 2, 3) if q > 0 else (3, 2, 1, 0)], wh, E, smooth=False)
        t.modifiers.new("s", "SOLIDIFY").thickness = .05
        t.location.z = .15
    f = K.mesh("p5", [(1.75, 0, .35), (2.60, 0, .30), (2.95, 0, 1.30), (2.55, 0, 1.30)], [(0, 1, 2, 3)], bl, E, smooth=False)
    f.modifiers.new("s", "SOLIDIFY").thickness = .07
    for i in range(13):
        if i in (5, 6, 7):
            continue
        K.prim("uv_sphere", "p6", dk, E, loc=(-1.55 + .24 * i, -.505, .10), scale=(.055, .02, .075), segments=18, ring_count=12)
    return E


def s_plane(S, T):
    """Two hundred years later, at the height of holidays: a small aeroplane goes past a thing that has no top."""
    Q.dusk(top=(.02, .10, .34), mid=(.20, .30, .55), low=(1., .58, .36), sun=None, k=.9)
    P = Plume(150, 14, 1.0, 5.5, 4, .2)
    E = plane()
    b = V.burghi(False)
    r = random.Random(5)
    CL = [(K.prim("ico_sphere", "cl", vapour("cl8", (1, .90, .88), .65), None, subdivisions=4, radius=1.), r.uniform(-9, 9), r.uniform(2, 12), r.uniform(.8, 1.9)) for _ in range(22)]
    K.prim("torus", "wn", K.pbr("plb", (.02, .28, .62), .3, coat=.6), E, loc=(-.11, -.50, .20), rot=(PI / 2, 0, 0), scale=(1.15, 1, 1), major_radius=.40, minor_radius=.035, major_segments=60)
    K.prim("cylinder", "wd", K.pbr("wdd", (.9, .62, .32), .6, emit=(1, .55, .2), es=.35), E, loc=(-.11, -.49, .20), rot=(PI / 2, 0, 0), scale=(1.15, 1, 1), radius=.39, depth=.03, vertices=60)
    TB.day((-5, -6, 6), 1.6, (0, 0, .5))
    K.light("AREA", (-6, 4, 9), 1600, (1, .75, .55), 3, (3, 12, 4))

    def anim(t, lt, u):
        P.move(t, (3.0, 13, -6.0), 1, .12)
        x = lerp(1.2, -.7, u)
        s = math.sin(lt * 2.4)
        E.location, E.rotation_euler = (x, 0, .05 * s), (.05 * s, .04 + .02 * s, 0)
        place(b, x - .11, -.56, -.50 + .05 * s, .10)
        b.scale = (.55,) * 3
        C.act(t, T.amp(t, "B"), look=(.4, .7), wide=.8, brow=-.7, tilt=.06 * s, arms=(.5, .5), blink=lt - .9)
        for o, cx, y, s_ in CL:
            o.location, o.scale = (cx + .8 * lt, y, -2.3 + .3 * s_), (1.7 * s_, 1.0 * s_, .45 * s_)
        cam((lerp(-1.4, .2, ease(u)), lerp(-5.2, -7.0, u), lerp(-.7, .4, u)), (lerp(.0, .45, u), 0, lerp(.35, .8, u)), 28, roll=lerp(.12, -.06, u))
        return {}
    return anim


def s_book(S, T):
    """The big book of explosions opens. Page by page the volcanoes stand up; the last one goes through the ceiling."""
    K.world((.02, .012, .010), 1)
    wd = K.pbr("hwd", (.16, .055, .025), .4, coat=.4, bump=.5, bscale=5, col2=(.09, .028, .014), cscale=2)
    K.prim("cube", "tb", wd, None, loc=(0, 0, -.18), scale=(7, 5, .05), size=2)
    pp = K.pbr("dpp", (.93, .87, .72), .85, sss=.2, bump=.15, bscale=30)
    cv = K.pbr("bkc", (.40, .03, .03), .6, coat=.2)
    for q in (-1, 1):
        K.prim("cube", "c", cv, None, loc=(q * 1.62, 0, -.10), scale=(1.62, 1.25, .025), bevel=.02, size=2)
        v, n = [], 24
        for i in range(n + 1):
            x = i / n
            zz = .05 + .12 * math.sin(min(1, x * 2.2) * PI * .5) * (1 - .55 * x)
            v += [(q * 1.55 * x, -1.18, zz), (q * 1.55 * x, 1.18, zz)]
        K.mesh("pg", v, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) if q > 0 else (2 * i + 1, 2 * i + 3, 2 * i + 2, 2 * i) for i in range(n)], pp).modifiers.new("s", "SOLIDIFY").thickness = .10
    ik = K.pbr("dik", (.01, .015, .05), .3)
    for q in (-1, 1):
        for i in range(5):
            K.prim("cube", "ln", ik, None, loc=(q * .82, -.52 - .13 * i, .150), scale=(.52 - .1 * (i == 4), .010, .002), size=2)
    cols = ((.10, .42, .45), (.75, .42, .06), (.26, .13, .06), (.70, .06, .03))
    VO = []
    for k, (x, s) in enumerate(((-1.15, .36), (-.55, .52), (1.12, .44), (.33, 1.0))):
        E = K.empty("vo", (x, .35, .13))
        m, d = K.pbr("pv%d" % k, cols[k], .9, bump=.2, bscale=40), K.pbr("pw%d" % k, tuple(c * .45 for c in cols[k]), .9, bump=.2, bscale=40)
        K.mesh("m0", [(-.62 * s, 0, 0), (.62 * s, 0, 0), (.16 * s, 0, .85 * s), (.05 * s, 0, .78 * s), (-.05 * s, 0, .86 * s), (-.16 * s, 0, .82 * s)], [(0, 1, 2, 3, 4, 5)], m, E, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .02
        K.mesh("m1", [(.10 * s, -.03, 0), (.62 * s, -.03, 0), (.16 * s, -.03, .85 * s), (.05 * s, -.03, .45 * s)], [(0, 1, 2, 3)], d, E, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .012
        PL = K.empty("pl", (0, .01, .80 * s), E)
        h = (.42, .66, .54, 3.6)[k]
        fm, sm = K.pbr("pf1", (1, .30, .02), .8, emit=(1, .16, .01), es=.5), K.pbr("ps1", (.24, .17, .20), .9, bump=.2, bscale=40)
        n = 26
        pts = []
        for i in range(n):
            a = i / (n - 1)
            w = s * (.09 + .10 * a + (.42 if k == 3 else .20) * ease(seg(a, .6, .9)))
            pts.append((w * (1 + .18 * math.sin(i * 2.1)), h * a))
        v = [(-w, 0, z) for w, z in pts] + [(w * (1 + .1 * math.sin(i * 1.3)), 0, z) for i, (w, z) in enumerate(pts)]
        K.mesh("p0", v, [(i, n + i, n + i + 1, i + 1) for i in range(n - 1)], sm, PL, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .02
        K.mesh("p1", [(-w * .5, -.03, z * .62) for w, z in pts[:17]] + [(w * .5, -.03, z * .62) for w, z in pts[:17]], [(i, 17 + i, 18 + i, i + 1) for i in range(16)], fm, PL, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .012
        VO.append((E, PL, k))
    r = random.Random(3)
    BT = [(K.prim("cube", "bt", K.pbr("pv%d" % (i % 4), cols[i % 4], .9), None, scale=(.04, .003, .03), size=2), r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(1.5, 3.)) for i in range(40)]
    K.light("AREA", (-3, -3.5, 4.5), 260, (1, .80, .58), 1.2, (0, 0, .8))
    K.light("AREA", (3.5, 1.5, 3.5), 170, (.40, .60, 1), 1.5, (0, 0, .8))
    K.light("AREA", (.4, -1.2, .5), 22, (1, .3, .06), .5, (.4, .4, 1.4))

    def anim(t, lt, u):
        for E, PL, k in VO:
            a = ease(seg(lt, .05 + .22 * k, .35 + .22 * k))
            ov = 1 + .10 * math.exp(-5 * max(0, lt - .35 - .22 * k)) * math.sin(16 * max(0, lt - .35 - .22 * k))
            E.rotation_euler.x = PI / 2 * (1 - a) * -1
            g = ease(seg(lt, .30 + .25 * k, (.7 + .25 * k) if k < 3 else 2.4))
            PL.scale = (1, 1, g * ov + 1e-3)
        for o, x, y, v_ in BT:
            q = max(0, lt - 1.4)
            o.location = (.33 + x * 1.3 * q, .3 + y * q, 1.0 + v_ * q - 1.4 * q * q)
            o.rotation_euler = (q * 7 * x, q * 6, q * 5 * y)
            o.hide_render = q <= 0
        cam((lerp(1.8, -.7, ease(u)), lerp(-3.9, -5.4, ease(u)), lerp(1.1, 2.0, ease(u))), (lerp(-.3, .20, u), .2, lerp(.55, 1.75, ease(u))), 28, roll=lerp(-.10, .05, u))
        return {}
    return anim


def headless(at=(0, 0, 0), H=3.4):
    """The mountain on the morning after: a wide smoking bowl. Grey."""
    def h(x, y):
        d, a = math.hypot(x, y), math.atan2(y, x)
        lim = 1.42 + .10 * math.sin(a * 5) + .05 * math.sin(a * 11)
        c = TB.mount(x, y, H, 3.3, .42)
        c = lim - .95 * ease(seg(1.05 - d, 0, .45)) if d < 1.05 else min(c, lim + .02)
        e = 5.6 * (1 + .12 * math.sin(3 * a) + .06 * math.sin(7 * a))
        return -.3 + ease(seg(e - d, -.6, .8)) * (.42 + c) + .03 * K.fbm(x * 3, y * 3, 1, 4)
    g = K.terrain("hl", TB.painted("hlm", .95, .5, 9), (16, 16), 230, h)
    TB.paint(g, lambda c, n: TB.mix(TB.mix((.16, .13, .13), (.30, .26, .25), .5 + K.fbm(c.x * 2, c.y * 2, 0, 4)), (.12, .05, .035), seg(1 - n.z, .25, .6)))
    g.location = at
    return g


def s_head(S, T):
    """The smoke opens for one moment. He puts his hat where the summit should be, to see how much is missing."""
    Q.dusk(top=(.05, .035, .06), mid=(.20, .11, .11), low=(.62, .24, .10), sun=None, k=.9)
    ground(33, (0, 0, 0), amp=.06)
    gd = bpy.data.objects.get("gd")
    va = gd.data.color_attributes["c"]
    for i, w in enumerate(gd.data.vertices):
        q = .20 + .08 * K.fbm(w.co.x * 2, w.co.y * 2, 1, 3)
        va.data[i].color = (q, q * .92, q * .90, 0)
    headless((.9, 9.5, -.25))
    K.light("POINT", (.9, 9.5, 1.5), 700, (1, .20, .02), .5)
    P = puffs(26, "smd", (.30, .25, .26), .95)
    b = V.burghi(False)
    H = TB.hat(None, 1.05)
    r = random.Random(7)
    pr = [(r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(.6, 1.3)) for _ in P]
    FA = [(K.prim("ico_sphere", "fa", K.pbr("asf", (.55, .50, .48), .95), None, subdivisions=2, radius=r.uniform(.008, .02)), r.uniform(-3, 3), r.uniform(-1.5, 4), r.random(), r.uniform(.10, .2)) for _ in range(150)]
    K.light("AREA", (-3, -4, 4), 230, (1, .78, .60), 1.4, (0, 0, 1))
    K.light("AREA", (3.5, 4, 3.5), 360, (1, .32, .12), 2, (0, 0, 1))

    def anim(t, lt, u):
        k = ease(seg(lt, .15, 1.2))
        for (o, p), (a, c, s) in zip(P, pr):
            q = (lt * .10 + p) % 1
            o.location = (.9 + (a * 2.0) * (1 + .9 * k) + (.9 if a > 0 else -.9) * k, 8.2 + c, 1.2 + 2.6 * q)
            o.scale = (.95 * s * (1 - .25 * k) * min(1, 8 * (1 - q)) + 1e-4,) * 3
        for o, x, y, p, v in FA:
            q = (lt * v + p) % 1
            o.location = (x + .2 * math.sin(q * 9 + p * 20), y, 3.4 * (1 - q))
        place(b, -1.0, .0, 0, .45)
        C.act(t, T.amp(t, "B"), look=(.6, .5), wide=.7, brow=-.8, nod=-.08, tilt=.05, arms=(2.4, .7), blink=lt - 1.1)
        w = ease(seg(lt, .5, .9))
        H.location, H.rotation_euler = (lerp(-1.0, -1.42, w), lerp(0, -.30, w), lerp(1.56, 1.22, w)), (.1, -.35 * w, 0)
        cam((lerp(-1.8, .3, ease(u)), lerp(-3.5, -4.1, u), lerp(.8, 1.4, u)), (lerp(-.35, -.10, u), 1, lerp(1.35, 1.52, u)), 28, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_flew(S, T):
    """The missing piece, on its way. There is still a palm on it. And a buffalo, chewing."""
    from f506_asleep import buffalo
    K.world((.003, .005, .014), 1)
    stars(170, 40, 10, (30, 26), .04)
    for o in bpy.data.objects:
        if o.name.startswith("st"):
            o.location.z -= 13
    G = earth(9.)
    G.location = (0, 7, -10.6)
    HD = K.empty("hd")
    rk = K.pbr("hdr", (.17, .08, .055), .95, bump=1., bscale=4, col2=(.09, .045, .035), cscale=1.5)
    v, n, m = [], 90, 26
    for j in range(m + 1):
        for i in range(n):
            a, q = 2 * PI * i / n, j / m
            r_ = lerp(1.25, .26, q ** .75) * (1 + .10 * math.sin(a * 9 + 2 * math.sin(a * 2)) * (1 - q))
            v.append((r_ * math.cos(a), r_ * math.sin(a), 1.25 * q - .3))
    k = len(v)
    for j in range(1, 9):                                    # a torn underside
        for i in range(n):
            a, q = 2 * PI * i / n, j / 8
            r_ = 1.25 * (1 - q) ** .6
            d = Vector((math.cos(a), math.sin(a), 0))
            v.append((r_ * d.x, r_ * d.y, -.3 - .75 * q ** .8 + .30 * K.fbm(r_ * d.x * 2.4, r_ * d.y * 2.4, 3, 4)))
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m) for i in range(n)]
    f += [(0 * n + (i + 1) % n, i, k + i, k + (i + 1) % n) for i in range(n)]
    f += [(k + j * n + (i + 1) % n, k + j * n + i, k + (j + 1) * n + i, k + (j + 1) * n + (i + 1) % n) for j in range(7) for i in range(n)]
    o = K.mesh("h0", v, f, TB.painted("hdm", .95, 1., 5), HD)
    TB.paint(o, lambda c, nn: TB.mix((.16, .075, .05), TB.mix(TB.GREEN, TB.LIME, .4), 0 if c.z < -.25 else seg(.75 - c.z, 0, .5)) if c.z > -.25 else TB.mix((.20, .06, .03), (.09, .035, .025), .5 + K.fbm(c.x * 3, c.y * 3, 1, 3)))
    TB.palm((-.80, -.42, .02), .55, HD, .15, 5)
    B, Hh, J, e = buffalo((.55, -.72, .10), .9, .42)
    B.parent = HD
    hot = K.pbr("htt", (1, .3, .05), .5, emit=(1, .13, .004), es=2.2)
    TR = [(K.prim("ico_sphere", "sm", vapour("trl", (.55, .42, .40), .55), None, subdivisions=4, radius=1.), i / 22) for i in range(22)]
    r = random.Random(3)
    RK = []
    for i in range(46):
        q = K.prim("ico_sphere", "rk", hot if i % 4 == 0 else rk, None, subdivisions=3, radius=r.uniform(.03, .16))
        for w in q.data.vertices:
            w.co *= 1 + .4 * K.fbm(w.co.x * 9, w.co.y * 9, w.co.z * 9 + i, 3)
        RK.append((q, Vector((r.uniform(-3.4, 3.4), r.uniform(-1.5, 3), r.uniform(-2.2, 2.2))), r.uniform(-3, 3)))
    K.light("AREA", (-4, -5, 4), 620, (1, .86, .66), 1.5, (0, 0, 0))
    K.light("AREA", (4, 3, -1), 340, (.25, .50, 1), 2, (0, 0, 0))
    K.light("POINT", (.4, -.4, -1.5), 60, (1, .22, .02), .3)

    def anim(t, lt, u):
        a = lt * .55
        p = Vector((lerp(1.0, -.35, ease(u)), 0, lerp(-1.0, .15, ease(u))))
        HD.location, HD.rotation_euler = p, (.18 + .10 * math.sin(lt), .25 * math.sin(lt * .9) - .1, a - .7)
        J.location.x = .03 * math.sin(lt * 8)
        Z5.look(e, .1, -.1, .052, 0 if .9 < lt < 1.05 else 9)
        for o_, q in TR:
            w = (q + lt * .5) % 1
            o_.location = p + Vector((1.9 * w, .5 * w, -.6 - 2.6 * w)) + Vector((.3 * math.sin(q * 40) * w, 0, .2 * math.cos(q * 33) * w))
            o_.scale = ((.25 + .75 * w) * min(1, 5 * (1 - w)) + 1e-4,) * 3
        for o_, c, w in RK:
            o_.location = p + c * (1 + .25 * lt)
            o_.rotation_euler = (w * lt, w * lt * .7, w)
        G.rotation_euler.z = .02 * lt
        cam((lerp(-1.6, .5, ease(u)), lerp(-4.4, -5.6, u), lerp(-.5, 1.2, u)), (lerp(.5, -.05, u), 0, lerp(-.3, .10, u)), 28, roll=lerp(-.20, .12, u))
        return {}
    return anim


def s_cry(S, T):
    """One small screw on the ground, one very large bowl behind it. He knows how it feels."""
    Q.dusk(top=(.05, .035, .06), mid=(.20, .11, .11), low=(.62, .24, .10), sun=None, k=.9)
    ground(34, amp=.05)
    gd = bpy.data.objects.get("gd")
    va = gd.data.color_attributes["c"]
    for i, w in enumerate(gd.data.vertices):
        q = .20 + .08 * K.fbm(w.co.x * 2, w.co.y * 2, 1, 3)
        va.data[i].color = (q, q * .92, q * .90, 0)
    g = headless((1.35, 6.2, -.25))
    E = K.empty("fm", (1.35, 6.2, -.25))
    ey = Z5.eyes(E, .30, .31, -2.12, 1.02)                   # wide open, with brows and a mouth: a face at first sight
    lm = K.pbr("fml2", (.055, .05, .06), .95, bump=1., bscale=5)
    for q in (-1, 1):
        K.prim("cube", "l", lm, E, loc=(q * .36, -2.40, 1.42), rot=(0, q * .42, 0), scale=(.27, .07, .055), bevel=.04, size=2)
    K.tube("mo", [(.30 * math.sin(a), -2.62 - .06 * math.cos(a), .24 + .17 * math.cos(a)) for a in [(-1 + i / 8) * 1.25 for i in range(17)]], .045, lm, E)
    BA = K.empty("ba", (1.35, 6.2, 1.36))                    # a bandage, as if that helped
    wh = K.pbr("swh", (.92, .90, .84), .7)
    for q in (-1, 1):
        o = K.prim("cube", "b", wh, BA, loc=(0, -1.22, -.06), rot=(-.75, q * .7, 0), scale=(.34, .02, .08), bevel=.02, size=2)
    b = V.burghi(False)
    SC = K.empty("sc")
    me = K.pbr("bhm", (.62, .65, .70), .25, 1., bump=.1, bscale=10)
    V.lathe("h0", [(0, .0), (.02, .03), (.035, .06), (.035, .20), (.085, .25), (.085, .28), (0, .285)], me, SC, n=30)
    K.tube("h1", [(.042 * math.cos(a), .042 * math.sin(a), .05 + .010 * a) for a in [i * PI / 6 for i in range(28)]], .007, me, SC)
    tr = K.pbr("drp", (.7, .85, 1), .02, coat=1., alpha=.75, emit=(.5, .7, 1), es=.15)
    tb = K.pbr("drb", (.10, .42, .95), .05, coat=1., emit=(.1, .4, 1), es=.35)
    TE = [(K.prim("uv_sphere", "te", tr, None, scale=(.028, .028, .040), segments=20, ring_count=12), i / 5, 1 if i % 2 else -1) for i in range(10)]
    TM = [(K.prim("uv_sphere", "tm", tb, None, scale=(.055, .055, .09), segments=20, ring_count=12), i / 3, 1 if i % 2 else -1) for i in range(6)]
    P = puffs(16, "smd", (.30, .25, .26), .8)
    K.light("AREA", (-3, -4, 4), 230, (1, .78, .60), 1.4, (0, 0, 1))
    K.light("AREA", (3.5, 3, 3.5), 330, (1, .32, .12), 2, (0, 0, 1))
    K.light("AREA", (0, 1.5, 3.0), 190, (.62, .80, 1), 1.2, (1.35, 4.6, .9))

    def anim(t, lt, u):
        s = math.sin(lt * 13)
        k = ease(seg(lt, T.w(7, 4) - T.w(7) + .2, T.w(7, 4) - T.w(7) + .6)) if len(T.lines[7]["words"]) > 4 else ease(seg(lt, 1.6, 2.))
        place(b, -.70, 0, .012 * abs(s), lerp(.10, .45, k))
        C.act(t, T.amp(t, "B"), look=(lerp(.3, .8, k), lerp(-.7, .1, k)), wide=.3, brow=-1., nod=lerp(.18, 0, k), tilt=.10 + .02 * s, arms=(.5, 1.6), blink=lt - .7)
        SC.location, SC.rotation_euler = (-.24, -.42, .95 + .012 * abs(s)), (.2, .15 + .1 * math.sin(lt * 3), .4)
        for o, p, q in TE:
            w = (lt * .9 + p) % 1
            o.location = (-.70 + q * (.20 + .26 * w), -.40 - .1 * w, 1.36 + .25 * w - 1.35 * w * w)
        for o, p, q in TM:
            w = (lt * .45 + p) % 1
            o.location = (1.35 + q * (.56 + .10 * w), 3.80 - .55 * w, .92 - 1.0 * w)
        Z5.look(ey, -.5 * k, -.35, .30, 0 if 1.0 < lt < 1.15 else 9)
        for o, p in P:
            q = (lt * .3 + p) % 1
            o.location = (1.35 + .5 * q + .5 * math.sin(p * 40) * q, 6.4, 1.2 + 2.0 * q)
            o.scale = ((.18 + .55 * q) * (1 - q) ** .5 + 1e-4,) * 3
        cam((lerp(.8, -.4, ease(u)), lerp(-3.0, -3.8, u), lerp(1.0, 1.3, u)), (lerp(-.35, .22, ease(u)), 0, lerp(1.10, 1.22, u)), 28, roll=lerp(-.07, .05, u))
        return {}
    return anim
