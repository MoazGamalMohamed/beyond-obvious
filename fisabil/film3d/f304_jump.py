"""FILM 3, scene 4: a small hop, says Ziad.

Lines: 0 Z off to the leak, do a small hop | 1 B small? fine | 2 B Ziad! why am I not coming down | 3 Z gravity is weak here, your hop is higher than ten floors | 4 B I see our house from here | 5 Z that is a star | 6 B I see my mother |
7 Z you are a robot | 8 B I see the factory | 9 B and I see... lines, as if the tiger scratched the moon | 10 Z tiger stripes! so the scientists call them; the water comes out there | 11 B a tiger? the customer said nothing about a tiger
"""
import math
import random

try:
    import bpy
    import numpy as np
    import cast as C
    import f214_moon as M14
    import kit as K
    import space3 as S3
    import vents as V
    from f303_powder import field, pair
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(3, 3, "NASA"), (10, 10, "NASA")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_plan)), dict(t0=w(0, 3) - .2, f=live(s_small)), dict(t0=w(1) - .3, f=live(s_crouch)), dict(t0=T.we(1) + .02, f=live(s_up)), dict(t0=w(2) - .2, f=live(s_floaty)),
            dict(t0=w(3) - .3, f=live(s_below)), dict(t0=w(3, 3) - .2, f=live(s_floors)), dict(t0=w(4) - .3, f=live(s_spy)), dict(t0=w(5) - .3, f=live(s_star)), dict(t0=w(6) - .3, f=live(s_mum)),
            dict(t0=w(7) - .3, f=live(s_no)), dict(t0=w(8) - .3, f=live(s_factory)), dict(t0=w(9) - .3, f=live(s_lines)), dict(t0=w(9, 2) - .2, f=live(s_scratch)), dict(t0=w(10) - .3, f=live(s_name)),
            dict(t0=w(10, 6) - .3, f=live(s_there)), dict(t0=w(11) - .3, f=live(s_tiger)), dict(t0=w(11, 3) - .3, f=live(s_paw))]


def s_plan(S, T):
    """Ziad unfolds a map as big as a tablecloth."""
    g, h, F = field(12., sat=(16, 50, 12))
    z, b = pair(h, .45, -.65, .05, .25)
    M = K.empty("map")
    n = 40
    K.terrain("mp", K.pbr("mpm", (.92, .84, .62), .8, col2=(.84, .74, .50), cscale=4), (1.05, .70), n, lambda x, y: .018 * math.sin(x * 12) + .012 * math.sin(y * 17), M)
    R = K.empty("mr", (.10, 0, .02), M)
    for i, L in enumerate(M14.STR):
        K.tube("ml", [(x * .5, y * .7 + .05, .035) for x, y in L], .010, K.pbr("mk", (.02, .45, .70), .5), R)
    K.tube("mx", [(-.36, -.22, .035), (-.20, -.05, .035), (-.24, .10, .035), (-.02, .16, .035)], .006, K.pbr("mxr", (.85, .04, .03), .5), M)
    S3.lights(1., (0, 0, 1.1))

    def anim(t, lt, u):
        F.move(t)
        hands(z, ((.50, -.42, 1.10, .3, .9), (-.50, -.42, 1.10, .3, .9)))
        M.location = (.45, -.48, h(.45, 0) + 1.12 + .01 * math.sin(t * 3))
        M.rotation_euler = (.75, .03 * math.sin(t * 2), .05)
        K.face(z, brows=.6, lids=.1, jaw=T.amp(t, "Z"), yaw=-.10, pitch=.22 * (1 - seg(lt, .5, .9)), blink=lt - .9)
        S3.wear(z)
        C.act(t, 0, look=(.8, -.2), wide=.4, brow=.3, yaw=.4, nod=.08, arms=(.2, .9), blink=lt - .5)
        cam((lerp(-1.6, .9, ease(u)), lerp(-3.4, -3.0, u), lerp(2.2, 1.7, u)), (.05, -.1, 1.15), 29, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_small(S, T):
    """He shows how small: this much, between two fingers of a white glove."""
    g, h, F = field(12., sat=(-14, 50, 12))
    z, b = pair(h, .35, -.9, -.1, .5)
    S3.lights(1., (0, 0, 1.3))

    def anim(t, lt, u):
        F.move(t)
        q = .05 * abs(math.sin(lt * 8))
        hands(z, ((.10 + q, -.48, 1.36, .5, 1.0), (-.10 - q, -.48, 1.36, .5, 1.0)))
        K.face(z, brows=.8, lids=-.2, jaw=T.amp(t, "Z"), yaw=-.35, pitch=.02, blink=lt - .6)
        S3.wear(z)
        C.act(t, 0, look=(.9, .3), wide=.3, brow=.7, yaw=.5, arms=(.2, .2), blink=lt - .4)
        cam((lerp(.9, -.1, ease(u)), lerp(-2.4, -1.9, u), lerp(1.3, 1.55, u)), (.15, 0, 1.42), 31, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_crouch(S, T):
    """He rolls up sleeves he does not have, and squeezes his spring."""
    g, h, F = field(12., sat=(-16, 50, 12))
    b = S3.burghi()
    b.location = (0, 0, h(0, 0))
    P = S3.puff(240, 5, .05)
    S3.lights(1., (0, 0, .9))

    def anim(t, lt, u):
        F.move(t)
        k = ease(seg(u, .45, .85))
        b.scale = (1 + .16 * k, 1 + .16 * k, 1 - .34 * k)
        C.act(t, T.amp(t, "B"), look=(0, lerp(.1, .9, k)), wide=.3, brow=.9, nod=-.12 * k, shake=.8 * k, arms=(lerp(1.2, -.7, k), lerp(1.2, -.7, k)), blink=lt - .3)
        P((0, 0, h(0, 0)), seg(u, .7, 1.) * .3, 1.)
        cam((lerp(-1.4, .5, ease(u)), lerp(-2.8, -2.3, u), lerp(.5, .8, u)), (0, 0, lerp(.95, .78, k)), 29, roll=lerp(-.10, .09, u))
        return {}
    return anim


def s_up(S, T):
    """Gone. Only a ring of powder, and Ziad's head goes back, and back."""
    g, h, F = field(12., sat=(17, 50, 14))
    z = S3.ziad((.95, .1, h(.95, .1)), -.45)
    b = S3.burghi()
    P = S3.puff(420, 5, .06)
    S3.lights(1.1, (0, 0, 1.2))

    def anim(t, lt, u):
        F.move(t)
        z0 = h(0, 0)
        b.location = (-.35, 0, z0 + 9.5 * u ** .9)
        b.rotation_euler = (0, 0, lt * 3)
        s = 1 + .4 * (1 - seg(lt, 0, .3))
        b.scale = (1 / s ** .5, 1 / s ** .5, s)
        C.act(t, 0, look=(0, -.6), wide=1., brow=-.8, arms=(-.9, -.9), blink=9)
        P((-.35, 0, z0), seg(lt, 0, 1.5), 2.6)
        hands(z, HANG, ((.45, -.30, 1.30, -.4, .3), (-.45, -.30, 1.30, -.4, .3)), seg(lt, .1, .4))
        K.face(z, brows=1., lids=.9, jaw=.3, pitch=lerp(0, -.62, ease(seg(lt, 0, .7))), yaw=-.15)
        S3.wear(z)
        cam((lerp(-1.4, -.5, u), lerp(-4.6, -5.0, u), .45), (lerp(0, .2, u), 0, lerp(1.0, 3.2, ease(u))), lerp(26, 22, u), roll=lerp(.05, -.12, u))
        return {}
    return anim


def aloft(sat=(14, 44, 6), r=11, hh=26, seed=3.):
    """High over the ground: the plain is a white bowl far below."""
    S3.sky(sat, r)
    g, h = S3.snow(seed, flat=0, amp=1.6, size=(150, 150), n=260)
    g.location.z = -hh
    b = S3.burghi()
    return g, h, b


def s_floaty(S, T):
    """He swims. It does not help."""
    g, h, b = aloft()
    S3.lights(1., (0, 0, .8))

    def anim(t, lt, u):
        b.location = (.1 * math.sin(t), 0, .25 * math.sin(t * .9))
        b.rotation_euler = (.35 * math.sin(t * 1.3), .5 * math.sin(t * .9), .4 * math.sin(t * .7))
        q = math.sin(lt * 9)
        C.act(t, T.amp(t, "B"), look=(0, -.9 + .3 * q), wide=1., brow=-.9, arms=(1.6 + 1.1 * q, 1.6 - 1.1 * q), tilt=.15 * q, blink=lt - 1.1)
        cam((lerp(-1.8, 1.3, ease(u)), lerp(-3.4, -2.8, u), lerp(2.3, 1.7, u)), (0, 0, .75), 25, roll=lerp(-.25, .15, u))
        return {}
    return anim


def s_below(S, T):
    """Ziad with a megaphone the size of a bucket."""
    g, h, F = field(13., sat=(-15, 50, 14))
    z = S3.ziad((0, 0, h(0, 0)), .1)
    E = K.empty("mega")
    rd, wh = K.pbr("mg0", (.85, .04, .03), .3, coat=.8), K.pbr("mg1", (.95, .93, .86), .4, coat=.4)
    c = K.prim("cone", "m0", rd, E, rot=(PI / 2, 0, 0), radius1=.24, radius2=.05, depth=.5, vertices=64)
    K.prim("torus", "m1", wh, E, loc=(0, -.25, 0), rot=(PI / 2, 0, 0), major_radius=.24, minor_radius=.022, major_segments=64)
    K.tube("m2", [(0, .05, -.06), (0, .06, -.20), (0, .12, -.22)], .022, wh, E)
    S3.lights(1., (0, 0, 1.3))

    def anim(t, lt, u):
        F.move(t)
        hands(z, ((.44, -.30, 1.30, -.4, .4), (-.34, -.46, 1.42, -.6, .8)))
        K.face(z, brows=.6, lids=.2, jaw=T.amp(t, "Z"), pitch=-.32, yaw=-.05, blink=lt - .8)
        S3.wear(z)
        E.location = (-.30, -.58, h(0, 0) + 1.52)
        E.rotation_euler = (-.55, 0, .1 + .03 * math.sin(t * 30) * T.amp(t, "Z"))
        cam((lerp(1.9, .7, ease(u)), lerp(-2.2, -2.7, u), lerp(2.9, 2.6, u)), (-.08, -.15, 1.45), 29, roll=lerp(.14, -.08, u))
        return {}
    return anim


def s_floors(S, T):
    """Beside him somebody has built a ten-floor house, one floor per syllable. He passes the roof."""
    S3.sky((-19, 60, 16), 13)
    g, h = S3.snow(5., flat=6, amp=.8, size=(80, 80), n=200)
    wl = [K.pbr("fw%d" % i, c, .55, coat=.3) for i, c in enumerate(((1, .38, .02), (.95, .88, .70), (.02, .42, .44)))]
    wn = K.pbr("wn", (1, .75, .35), .2, emit=(1, .62, .22), es=2.6)
    dk = K.pbr("wd", (.03, .05, .12), .1, coat=1.)
    FL = []
    r = random.Random(3)
    for k in range(10):
        E = K.empty("fl", (0, 0, k * 1.0))
        K.prim("cube", "f0", wl[k % 3], E, loc=(0, 0, .5), scale=(1.5, 1.1, .47), bevel=.05, size=2)
        K.prim("cube", "f1", K.pbr("fb", (.95, .93, .86), .5), E, loc=(0, 0, 1.0), scale=(1.6, 1.2, .04), bevel=.02, size=2)
        for x in (-1.0, -.33, .33, 1.0):
            K.prim("cube", "f2", wn if r.random() < .6 else dk, E, loc=(x, -1.10, .5), scale=(.20, .03, .24), bevel=.04, size=2)
        FL.append(E)
    b = S3.burghi()
    S3.lights(2.2, (0, 0, 5), (-6, -9, 9))
    K.light("AREA", (-7, -10, 6), 900, (1, .95, .88), 4, (0, 0, 5))
    M14.matte()
    n = max(.8, T.we(3) - T.w(3, 3) + .2)

    def anim(t, lt, u):
        for k, E in enumerate(FL):
            q = seg(lt, n * k / 10, n * k / 10 + .16)
            E.scale = (1, 1, max(1e-3, ease(q) + .25 * math.sin(PI * q)))
        p = lerp(.6, 11.4, ease(seg(lt, 0, n + .35)))
        b.location = (2.6, -1.0, p)
        b.rotation_euler = (0, .2 * math.sin(t * 2), -.3)
        C.act(t, 0, look=(-.8, -.3), wide=.9, brow=-.5, arms=(1.5 + math.sin(lt * 9), 1.5 - math.sin(lt * 9)), blink=9)
        cam((lerp(-3.5, 5.0, ease(u)), lerp(-9.5, -13.5, u), lerp(1.0, 9.0, ease(u))), (.9, 0, lerp(2.2, 7.4, ease(u))), 25, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_spy(S, T):
    """A brass spyglass, one huge eye."""
    g, h, b = aloft((-15, 44, 8), 10, 24, 4.)
    P = K.empty("tel")
    brs, dk = K.pbr("tb", (.95, .58, .16), .22, .9), K.pbr("tk", (.45, .03, .04), .4, coat=.6)
    for i, (r_, y, d, m) in enumerate(((.06, -.08, .18, brs), (.08, -.26, .20, dk), (.10, -.45, .20, brs))):
        K.prim("cylinder", "t%d" % i, m, P, loc=(0, y, 0), rot=(PI / 2, 0, 0), radius=r_, depth=d, vertices=64, bevel=.01)
    e = K.prim("uv_sphere", "eyb", K.pbr("eyw", (1, 1, 1), .06, coat=1.), P, loc=(0, -.55, 0), scale=(.094, .03, .094), segments=48, ring_count=30)
    K.prim("uv_sphere", "eyp", K.pbr("eyk", (.01, .01, .02), .04, coat=1.), P, loc=(0, -.575, 0), scale=(.05, .014, .05), segments=40, ring_count=24)
    S3.lights(1., (0, 0, .9))

    def anim(t, lt, u):
        b.location.z = .1 * math.sin(t)
        b.rotation_euler = (0, .08 * math.sin(t * 1.2), .1)
        C.act(t, T.amp(t, "B"), look=(0, .1), wide=.5, brow=.7, arms=(1.75, 1.75), blink=9)
        bpy.context.view_layer.update()
        P.location = b.matrix_world @ Vector((.115, -.30, 1.29 + .012 * math.sin(t * 2.6)))
        P.rotation_euler = (0, .08 * math.sin(t * 1.2), .1 + .10 * math.sin(lt * 3))
        cam((lerp(1.3, -.6, ease(u)), lerp(-2.3, -1.9, u), lerp(.9, 1.4, u)), (.02, 0, 1.12), 30, roll=lerp(.14, -.10, u))
        return {}
    return anim


def s_star(S, T):
    """Ziad, far below, does not even look up from the map."""
    g, h, F = field(13., sat=(16, 50, 12))
    z = S3.ziad((0, 0, h(0, 0)), -.15)
    M = K.terrain("mp", K.pbr("mpm", (.92, .84, .62), .8, col2=(.84, .74, .50), cscale=4), (.95, .62), 40, lambda x, y: .018 * math.sin(x * 12) + .012 * math.sin(y * 17))
    st = K.prim("ico_sphere", "sx", K.pbr("sxm", (1, 1, 1), .3, emit=(1, .92, .7), es=9), None, loc=(-2.3, 6, 5.2), scale=(.05,) * 3, subdivisions=2)
    S3.lights(1., (0, 0, 1.2))

    def anim(t, lt, u):
        F.move(t)
        hands(z, ((.44, -.42, 1.12, .3, .9), (-.44, -.42, 1.12, .3, .9)))
        M.location, M.rotation_euler = (0, -.48, h(0, 0) + 1.13), (.75, 0, -.1)
        K.face(z, brows=.1, lids=-.35, jaw=T.amp(t, "Z"), pitch=.24, yaw=.08 * math.sin(lt * 2), blink=lt - .5)
        S3.wear(z)
        st.scale = (.05 + .02 * math.sin(t * 11),) * 3
        cam((lerp(-1.3, .4, ease(u)), lerp(-2.9, -2.4, u), lerp(.95, 1.3, u)), (-.12, 0, 1.42), 30, roll=lerp(-.09, .05, u))
        return {}
    return anim


def screw(parent=None, s=1.):
    """A motherly brass screw in a flowered headscarf."""
    E = K.empty("mum", (0, 0, 0), parent)
    br = K.pbr("mb", (.95, .58, .16), .25, .85, coat=.4)
    K.prim("cylinder", "m0", br, E, loc=(0, 0, 1.30), radius=.36, depth=.26, vertices=64, bevel=.06)
    K.prim("cube", "m1", K.pbr("md", (.02, .02, .03), .4), E, loc=(0, 0, 1.44), rot=(0, 0, .5), scale=(.30, .04, .02), size=2)
    K.prim("cylinder", "m2", br, E, loc=(0, 0, .62), radius=.19, depth=1.2, vertices=48)
    pts = [(.20 * math.cos(k * .7), .20 * math.sin(k * .7), .08 + k * .0145) for k in range(74)]
    K.tube("m3", pts, .035, br, E)
    K.prim("cone", "m4", br, E, loc=(0, 0, -.05), rot=(PI, 0, 0), radius1=.19, radius2=.02, depth=.2, vertices=48)
    sc = K.pbr("ms", (.80, .05, .25), .7)
    o = K.prim("uv_sphere", "m5", sc, E, loc=(0, .05, 1.34), scale=(.46, .40, .40), segments=72, ring_count=48)
    K.keep(o, lambda c: c.y * .40 + .05 > -.19 or c.z > .62)
    r = random.Random(3)
    for i in range(26):
        a, q = r.uniform(-.4, PI + .4), r.uniform(.05, 1.2)
        d = Vector((math.cos(q) * math.cos(a), math.cos(q) * math.sin(a), math.sin(q)))
        K.prim("uv_sphere", "m6", K.pbr("mf", (1, .85, .3), .6), E, loc=(d.x * .455, .05 + d.y * .395, 1.34 + d.z * .395), scale=(.035,) * 3, segments=16, ring_count=10)
    import sea5 as Z5
    e = Z5.eyes(E, .10, .13, -.36, 1.32)
    K.tube("m7", [(-.08, -.375, 1.21), (0, -.385, 1.185), (.08, -.375, 1.21)], .012, K.pbr("mm", (.45, .03, .03), .4), E)
    E.scale = (s,) * 3
    return E, e


def s_mum(S, T):
    """In the round picture of the spyglass: a big brass screw in a headscarf waves a rolling pin."""
    K.world((.30, .10, .03), 1)
    V.glow("wm", (1, .55, .20), .55, (0, 6, 1), (6, 1, 5))
    E, e = screw(None, 1.35)
    E.location = (0, 0, -1.12)
    P = K.empty("pin", (.66, -.35, .45))
    wd = K.pbr("pw", (.75, .45, .20), .5, coat=.4)
    K.prim("cylinder", "p0", wd, P, radius=.07, depth=.5, vertices=40, bevel=.02)
    for s in (-1, 1):
        K.prim("cylinder", "p1", K.pbr("pr", (.75, .04, .03), .4, coat=.5), P, loc=(0, 0, s * .32), radius=.028, depth=.16, vertices=24, bevel=.01)
    H = K.empty("ht", (0, 0, 0))
    hm = K.pbr("hm", (1, .10, .22), .3, coat=.6, emit=(1, .03, .10), es=.6)
    HS = []
    r = random.Random(2)
    for i in range(12):
        q = K.empty("h", (0, 0, 0))
        for s in (-1, 1):
            K.prim("uv_sphere", "h0", hm, q, loc=(s * .032, 0, .02), rot=(0, s * .7, 0), scale=(.045, .03, .070), segments=24, ring_count=16)
        HS.append((q, r.uniform(-1.0, 1.0), r.uniform(0, 1), r.uniform(.6, 1.3)))
    n = 96
    v = [(q * math.cos(2 * PI * i / n), 0, q * math.sin(2 * PI * i / n)) for q in (.98, 9.) for i in range(n)]
    K.mesh("mask", v, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], K.pbr("mk", (.004, .004, .008), .9), None).location = (0, -1.6, .35)
    K.prim("torus", "mr", K.pbr("mb2", (.95, .55, .16), .2, 1.), None, loc=(0, -1.62, .35), rot=(PI / 2, 0, 0), major_radius=1.0, minor_radius=.035, major_segments=120)
    K.light("AREA", (-.9, -4.2, 1.2), 330, (1, .95, .88), 1.6, (0, 0, .5))
    K.light("AREA", (2.2, 1.5, 2), 120, (1, .5, .2), 1., (0, 0, .5))
    import sea5 as Z5

    def anim(t, lt, u):
        E.rotation_euler = (0, .10 * math.sin(lt * 5), .18 * math.sin(lt * 2.5))
        Z5.look(e, .2 * math.sin(lt * 3), .1, .10, lt - .5, .3)
        P.rotation_euler = (0, .4 + .6 * math.sin(lt * 9), 0)
        for q, x, ph, k in HS:
            c = (ph + t * .35 * k) % 1
            q.location = (x + .1 * math.sin(t * 2 + ph * 9), -.6, -.7 + 2.2 * c)
            q.scale = (k * math.sin(PI * c) + 1e-4,) * 3
        cam((lerp(.18, -.15, u), lerp(-5.6, -4.9, ease(u)), lerp(.25, .42, u)), (0, 0, .35), 36, roll=lerp(.10, -.08, u))
        return {}
    return anim


def s_no(S, T):
    """The driest line of the film."""
    g, h, F = field(13., sat=(-16, 50, 12))
    z = S3.ziad((0, 0, h(0, 0)), .1)
    S3.lights(1., (0, 0, 1.4))

    def anim(t, lt, u):
        F.move(t)
        hands(z, ((.30, -.24, 1.02, .8, .8), (-.30, -.24, 1.02, .8, .8)))
        K.face(z, brows=lerp(0, .5, u), lids=-.35, jaw=T.amp(t, "Z"), pitch=-.12, yaw=.05, blink=lt - .7)
        S3.wear(z)
        cam((lerp(.55, -.25, u), lerp(-2.1, -1.35, ease(u)), lerp(1.5, 1.62, u)), (0, 0, h(0, 0) + 1.60), 33, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_factory(S, T):
    """He points so hard that he starts to spin."""
    g, h, b = aloft((13, 44, 7), 11, 30, 6.)
    S3.lights(1., (0, 0, .8))
    r = random.Random(4)
    N = [(K.empty("nut"), r.uniform(-1.8, 1.8), r.uniform(-1, 1.6), r.uniform(-.2, 2.), r.uniform(-2, 2)) for _ in range(9)]
    for i, (E, *_q) in enumerate(N):
        q = K.prim("torus", "nt", K.pbr("ntm", ((.95, .58, .16), (.6, .63, .67))[i % 2], .22, 1.), E, major_radius=.07, minor_radius=.032, major_segments=6, minor_segments=12)
        q.data.polygons.foreach_set("use_smooth", [False] * len(q.data.polygons))

    def anim(t, lt, u):
        b.rotation_euler = (.3 * math.sin(lt * 2), lerp(-.5, 2 * PI - .5, ease(u)), .2)
        b.location = Vector((0, 0, .85 + .1 * math.sin(t))) - b.rotation_euler.to_matrix() @ Vector((0, 0, .85))
        C.act(t, T.amp(t, "B"), look=(.6, .2), wide=.9, brow=.6, arms=(.6, 1.7), blink=9)
        for E, x, y, z, w in N:
            E.location = (x, y, z + .1 * math.sin(t + w))
            E.rotation_euler = (t * w, t * .7, w)
        cam((lerp(-1.5, 1.2, ease(u)), lerp(-3.9, -3.5, u), lerp(1.8, .4, u)), (0, 0, .75), 28, roll=lerp(.20, -.12, u))
        return {}
    return anim


def stripes(b=None, size=(110, 110), hh=22, wide=1.5, glow_=1.):
    """Four long turquoise cuts in the white plain, seen from the air."""
    ye = [-13, -4.4, 4.4, 13]
    L = [lambda x, y0=y, i=i: y0 + 1.5 * math.sin(x * .09 + i) + .5 * math.sin(x * .31 + 2 * i) for i, y in enumerate(ye)]
    m = K.pbr("sn", S3.SNOW, .55, bump=.2, bscale=6, sss=.15)
    n = 330

    def hz(x, y):
        z = 1.2 * K.fbm(x * .06, y * .06, 5) + .25 * K.fbm(x * .3, y * .3, 8, 4)
        for i, f in enumerate(L):
            e = max(0, 1 - (abs(x) / (26 + 3 * i)) ** 4)
            w = wide * e * (1 + .35 * K.fbm(x * .35, i * 3., 2, 3))
            d = abs(y - f(x))
            if w > .05:
                q = d / w
                z += .9 * math.exp(-((q - 1.5) ** 2) * 3) * e - 3.6 * max(0, 1 - q) ** .8 * e
        return z
    g = K.terrain("str", m, size, n, hz)
    g.location.z = -hh
    gl = K.pbr("sgl", (.05, .70, .95), .3, emit=(.03, .62, 1), es=2.4 * glow_)
    for i, f in enumerate(L):
        X = 24 + 3 * i
        K.tube("sg", [(x, f(x), -hh - 1.7) for x in np.linspace(-X, X, 26)], .62 * wide, gl, None, tuple(max(.05, 1 - (abs(x) / X) ** 3) for x in np.linspace(-X, X, 26)))
    return g, L


def s_lines(S, T):
    """The joke dies in his face. He has seen something."""
    g, h, b = aloft((-16, 44, 7), 10, 26, 7.)
    S3.lights(1., (0, 0, .9))
    K.light("AREA", (0, -1.6, -1.4), 40, (.05, .7, 1), 1.2, (0, 0, 1))
    M14.matte()

    def anim(t, lt, u):
        k = ease(seg(lt, .1, .6))
        b.location.z = .08 * math.sin(t)
        b.rotation_euler = (.25 * k, 0, lerp(-.5, .05, k))
        C.act(t, T.amp(t, "B"), look=(0, lerp(.4, -1., k)), wide=lerp(.2, 1., k), brow=lerp(.6, -.7, k), nod=.18 * k, arms=(1.2, 1.2), blink=lt - .4)
        cam((lerp(1.0, -.5, ease(u)), lerp(-2.7, -1.7, ease(u)), lerp(1.7, 1.0, u)), (0, 0, 1.02), 30, roll=lerp(-.14, .06, u))
        return {}
    return anim


def s_scratch(S, T):
    """Straight down past his wheel: four glowing scratches from edge to edge, as if by one paw."""
    K.world((.010, .008, .034), 1)
    b = S3.burghi()
    g, L = stripes(hh=34)
    K.light("SUN", (0, 0, 0), 3.4, (1, .95, .86), .02, (.75, .55, -.55))
    K.light("AREA", (-2, -2, 3), 90, (1, .95, .9), 1., (0, 0, .8))
    M14.matte()

    def anim(t, lt, u):
        b.location = (lerp(-1.2, -.8, u), 1.0, lerp(1.2, .7, u))
        b.rotation_euler = (-1.0, .2 * math.sin(t), .6 + .3 * lt)
        C.act(t, T.amp(t, "B"), look=(0, -.8), wide=1., brow=-.6, arms=(1.6, 1.6), blink=9)
        g.rotation_euler.z = 0
        cam((lerp(-3, 2.0, ease(u)), lerp(-4.0, -1.5, u), lerp(8.5, 5.5, u)), (lerp(-1, 1.5, u), lerp(5, 2.5, u), -20), 21, roll=lerp(-.30, .16, u))
        return {}
    return anim


def s_name(S, T):
    """Ziad draws them in the air with one finger, proudly."""
    g, h, F = field(14., sat=(17, 50, 13))
    z = S3.ziad((.15, 0, h(.15, 0)), .05)
    gl = K.pbr("agl", (.05, .70, .95), .3, emit=(.03, .62, 1), es=3.)
    A = [K.tube("al", [(-.95 + .04 * i, 0, 1.92 - .17 * i), (-.70, 0, 1.97 - .17 * i), (-.42 - .03 * i, 0, 1.90 - .17 * i)], .020, gl, None, (.3, 1., .3)) for i in range(4)]
    for a in A:
        a.location = (-.10, -.55, h(0, 0) - .15)
    S3.lights(1., (0, 0, 1.3))

    def anim(t, lt, u):
        F.move(t)
        k = seg(lt, .15, 1.1)
        q = min(3, int(k * 4))
        f = k * 4 - q
        hands(z, (HANG[0], (lerp(-.68, -.40, f), -.52, 1.60 - .10 * q, -.2, .4)))
        for i, a in enumerate(A):
            a.data.bevel_factor_end = max(.001, min(1, k * 4 - i))
        K.face(z, brows=.7, lids=.2, jaw=T.amp(t, "Z"), yaw=-.25, pitch=-.05, blink=lt - .8)
        S3.wear(z)
        cam((lerp(1.0, -.7, ease(u)), lerp(-3.0, -2.5, u), lerp(1.2, 1.55, u)), (-.18, 0, h(0, 0) + 1.48), 30, roll=lerp(.08, -.07, u))
        return {}
    return anim


def s_there(S, T):
    """Low over the four cuts: out of every one a row of white fountains."""
    S3.sky((20, 90, 24), 19)
    g, L = stripes(hh=0, size=(100, 100))
    O = []
    for i, f in enumerate(L):
        O += [(x, f(x), -2.) for x in np.linspace(-20, 20, 13)]
    J = S3.Jets(9000, O, h=13, size=.11, r0=.12, r1=1.3, glow_=.5)
    K.light("AREA", (-10, -30, 20), 5000, (1, .95, .88), 8, (0, 0, 2))
    M14.matte()

    def anim(t, lt, u):
        J.move(t, speed=.4)
        cam((lerp(-16, 2, ease(u)), lerp(-40, -27, u), lerp(15, 8, ease(u))), (lerp(-2, 2, u), 0, lerp(2, 5.5, u)), 23, roll=lerp(-.18, .08, u))
        return {}
    return anim


def s_tiger(S, T):
    """Burghi, still aloft, clutches his wrench and looks behind him."""
    g, h, b = aloft((15, 44, 7), 10, 26, 8.)
    W = S3.wrench(None, (0, 0, 0), (0, 0, 0), 1.)
    S3.lights(1., (0, 0, .9))

    def anim(t, lt, u):
        s = math.sin(lt * 5.5)
        b.location.z = .07 * math.sin(t * 1.2)
        b.rotation_euler = (0, .06 * s, .2)
        C.act(t, T.amp(t, "B"), look=(s, .1), wide=1., brow=-1., yaw=.6 * s, shake=.7, arms=(1.35, 1.35), blink=9)
        W.location, W.rotation_euler = (-.38, -.44, .42), (.1, .95 + .04 * math.sin(t * 50), 0)
        cam((lerp(-.9, .7, ease(u)), lerp(-2.7, -2.0, u), lerp(.8, 1.3, u)), (0, 0, 1.0), 30, roll=lerp(.12, -.10, u))
        return {}
    return anim


def s_paw(S, T):
    """What he imagines: an orange paw as big as a hill comes over the horizon, and tests its claws on the ice."""
    S3.sky((-22, 70, 20), 13)
    g, h = S3.snow(6., flat=0, amp=.8, size=(60, 60), n=200)
    P = K.empty("paw")
    fu, bl, wh, pk = K.pbr("pf", (.95, .21, .012), .85, bump=.7, bscale=18), K.pbr("pb", (.03, .02, .02), .85, bump=.5, bscale=18), K.pbr("pw", (.50, .40, .26), .25, coat=.8), K.pbr("pw2", (.97, .92, .84), .85, bump=.5, bscale=18)
    K.prim("uv_sphere", "p0", fu, P, loc=(0, 3.4, 1.6), rot=(.35, 0, 0), scale=(1.7, 3.6, 1.35), segments=96, ring_count=60)
    for i in range(4):
        x = (i - 1.5) * .92
        y = -.45 - .32 * (1 - abs(i - 1.5) / 1.5)
        K.prim("uv_sphere", "p1", fu, P, loc=(x, y, .62), scale=(.56, .86, .60), segments=64, ring_count=40)
        K.prim("uv_sphere", "p1w", pk, P, loc=(x, y - .34, .50), scale=(.47, .56, .48), segments=48, ring_count=30)
        K.tube("p2", [(x, y - .60, .62), (x, y - 1.05, .66), (x, y - 1.42, .30), (x, y - 1.50, -.10)], .15, wh, P, (1.2, 1., .6, .08))
    Q = K.empty("fa", (0, 3.4, 1.6), P)
    Q.rotation_euler = (.35, 0, 0)
    for k in range(5):
        c = -.88 + k * .30
        q = 1.02 * math.sqrt(1 - c * c)
        for s in (-1, 1):
            K.tube("p3", [(s * 1.7 * q * math.sin(a), 3.6 * (c + .05 * math.sin(a * 3)), 1.35 * q * math.cos(a)) for a in np.linspace(.12, 1.75, 12)], .16, bl, Q, tuple(np.linspace(1.1, .15, 12)))
    b = S3.burghi()
    P.scale = (1.7,) * 3
    b.location, b.rotation_euler, b.scale = (-1.5, -5.0, h(-1.5, -5.0)), (0, 0, .35), (.62,) * 3
    F = S3.puff(300, 3, .14)
    S3.lights(1.9, (0, -2, 1.2), (-6, -9, 7))

    def anim(t, lt, u):
        k = ease(seg(lt, .0, .45))
        P.location = (.6, lerp(7, 0, k) - .5 * seg(lt, .6, 1.2), h(.6, 0) + 3.4 * math.sin(PI * min(1, k * 1.0)) * (1 - k * .999) * 2 - .12)
        P.rotation_euler = (-.25 * (1 - k), 0, -.12)
        F((.6, -1.6, h(.6, -1.6)), seg(lt, .40, 1.5), 3.6)
        C.act(t, T.amp(t, "B"), look=(.2, .3), wide=1., brow=-1., shake=1.3, arms=(2.3, 2.3), blink=9)
        j = .05 * math.exp(-6 * max(0, lt - .42)) * math.sin(lt * 70) * (lt > .42)
        cam((lerp(-3.4, -.6, ease(u)), lerp(-9.4, -8.8, u), lerp(.55, 1.0, u) + j), (.3, -2, 2.0), 25, roll=lerp(-.10, .07, u))
        return {}
    return anim
