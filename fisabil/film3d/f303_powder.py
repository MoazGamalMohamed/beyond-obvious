"""FILM 3, scene 3: a perfect landing. Then the van goes on landing.

Lines: 0 B a perfect landing | 1 Z Burghi, where is the van | 2 B under us | 3 Z this is snow, but finer than flour | 4 B and where did it come from | 5 Z from the leak: the water comes out, freezes, then falls as snow |
6 B so the tap makes its own snow | 7 Z that is why it is the whitest thing that goes round the Sun | 8 B my goggles! my eyes are whistling | 9 Z and the temperature | 10 B two hundred below zero; my joke froze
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
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(3, 3, "Paul Schenk, LPI"), (5, 5, "NASA"), (7, 7, "NASA"), (10, 10, "NASA")]
TALK = (.42, -.34, 1.28, -.2, .4)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_land)), dict(t0=T.we(0) + .10, f=live(s_sink)), dict(t0=w(1) - .3, f=live(s_where)), dict(t0=w(2) - .3, f=live(s_under)), dict(t0=w(3) - .3, f=live(s_handful)),
            dict(t0=w(3, 2) - .2, f=live(s_sieve)), dict(t0=w(4) - .3, f=live(s_look)), dict(t0=w(5) - .3, f=live(s_out)), dict(t0=w(5, 4) - .2, f=live(s_freeze)), dict(t0=w(5, 6) - .2, f=live(s_fall)),
            dict(t0=w(6) - .3, f=live(s_globe)), dict(t0=w(7) - .3, f=live(s_white)), dict(t0=w(8) - .3, f=live(s_goggles)), dict(t0=w(9) - .3, f=live(s_therm)), dict(t0=w(10) - .3, f=live(s_cold)), dict(t0=w(10, 3) - .3, f=live(s_joke))]


def field(seed=3., amp=1., flat=3., blocks=14, sat=(-15, 50, 12), r=10., flakes=500):
    S3.sky(sat, r)
    g, h = S3.snow(seed, flat=flat, amp=amp)
    if blocks:
        S3.ice_blocks(blocks, ((-10, 10), (2, 18)), int(seed), h, avoid=3.5)
    return g, h, S3.Flakes(flakes, ((-5, 5), (-3.5, 7), (0, 5)), int(seed)) if flakes else None


def roof(h, x=0., y=0., yaw=0.):
    """What is left of the van: the roof rack, the ladder and a red light on a wire."""
    W = S3.van()
    W["root"].location, W["root"].rotation_euler = (x, y, h(x, y) - 1.90), (0, 0, yaw)
    return W


def pair(h, zx=.55, bx=-.55, zr=-.05, br=.05, y=0.):
    z, b = S3.ziad((zx, y, h(zx, y)), zr), S3.burghi()
    b.location, b.rotation_euler = (bx, y + .05, h(bx, y)), (0, 0, br)
    return z, b


def s_land(S, T):
    """Four wheels, one soft puff, a bow."""
    g, h, F = field(3.)
    W = S3.van()
    P = S3.puff(420, 2, .075)
    S3.lights(1.4, (0, 0, .8), (-4, -5, 4))
    hit = max(.45, T.w(0) - .15)

    def anim(t, lt, u):
        F.move(t)
        S3.van_move(W, t, thrust=.6 * (1 - seg(lt, hit, hit + .2)))
        k = seg(lt, 0, hit)
        b = .10 * math.exp(-4 * max(0, lt - hit)) * math.cos((lt - hit) * 16) * (lt > hit)
        W["root"].location = (0, 0, h(0, 0) + 3.6 * (1 - k) ** 1.5 + b)
        W["root"].rotation_euler = (.06 * (1 - k), .10 * (1 - k) * math.sin(lt * 6), .62)
        P((0, 0, h(0, 0)), seg(lt, hit, hit + 1.6), 3.2)
        cam((lerp(-3.4, 1.2, ease(u)), lerp(-6.4, -6.0, u), lerp(1.0, 1.9, u)), (0, 0, lerp(1.7, .95, ease(k))), 27, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_sink(S, T):
    """It sinks like a biscuit in tea. The lamps look worried."""
    g, h, F = field(3.)
    W = S3.van()
    S3.lights(1.4, (0, 0, .6), (-4, -5, 4))

    def anim(t, lt, u):
        F.move(t)
        S3.van_move(W, t, thrust=0.)
        k = u * u * (3 - 2 * u)
        W["root"].location = (0, 0, h(0, 0) - 1.90 * k)
        W["root"].rotation_euler = (.05 * math.sin(lt * 3) * (1 - k), .05 * math.sin(lt * 2.3), .62)
        cam((lerp(2.2, -1.0, ease(u)), lerp(-5.6, -4.6, u), lerp(1.5, 1.25, u)), (0, 0, lerp(.9, .45, u)), 28, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_where(S, T):
    """They stand on something. Ziad looks left. He looks right."""
    g, h, F = field(4.)
    z, b = pair(h)
    S3.lights(1., (0, 0, 1.1))

    def anim(t, lt, u):
        F.move(t)
        hands(z, HANG, ((.50, -.28, 1.15, .2, .3), (-.50, -.28, 1.15, .2, .3)), ease(seg(lt, .5, 1.)))
        K.face(z, brows=.5, lids=.4, jaw=T.amp(t, "Z"), yaw=.55 * math.sin(lt * 3.2), pitch=.05, blink=lt - 1.2)
        S3.wear(z)
        C.act(t, 0, look=(-.7, .7), wide=.2, brow=.6, yaw=-.35, tilt=.10, arms=(-.2, -.2), blink=lt - .7)
        cam((lerp(1.9, -.9, ease(u)), lerp(-4.2, -3.6, u), lerp(1.0, 1.5, u)), (0, 0, 1.05), 29, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_under(S, T):
    """Down past two pairs of feet: a roof rack, a ladder and a blinking red light."""
    g, h, F = field(4.)
    W = roof(h, 0, .3, .9)
    W["root"].location.z -= .02
    z, b = pair(h)
    for o in (z,):
        o.location.z += .12
    b.location.z += .12
    S3.lights(1., (0, 0, .6))

    def anim(t, lt, u):
        F.move(t)
        S3.van_move(W, t, thrust=0.)
        hands(z, HANG)
        K.face(z, brows=.9, lids=.8, pitch=.5, yaw=-.2)
        S3.wear(z)
        k = ease(seg(lt, .1, .6))
        C.act(t, T.amp(t, "B"), look=(.2, lerp(.3, -1, k)), wide=.3, brow=-.6, nod=.25 * k, arms=(lerp(.1, .75, k), .1), blink=lt - .8)
        cam((lerp(-2.3, .8, ease(u)), lerp(-3.2, -3.5, u), lerp(1.7, .85, ease(u))), (0, 0, lerp(1.1, .45, ease(u))), 28, roll=lerp(-.10, .08, u))
        return {}
    return anim


def grains(n, seed=2, size=.012):
    r = random.Random(seed)
    b = K.prim("ico_sphere", "gn", K.pbr("gnm", (.95, .98, 1), .4, emit=(.8, .93, 1), es=.35), None, subdivisions=1)
    return [(b if i == 0 else K.link(bpy.data.objects.new("gn", b.data)), r.random(), r.uniform(-1, 1), r.uniform(-1, 1), size * r.uniform(.5, 1.5)) for i in range(n)]


def s_handful(S, T):
    """A handful of the moon runs through his glove and forgets to fall."""
    g, h, F = field(5., sat=(14, 50, 13))
    z, b = pair(h, .25, -1.0, .1, .5)
    G = grains(260)
    S3.lights(1., (0, 0, 1.2))

    def anim(t, lt, u):
        F.move(t)
        hands(z, HANG, ((.24, -.50, 1.36, .1, 1.2), HANG[1]), ease(seg(lt, 0, .3)))
        K.face(z, brows=.7, lids=.3, jaw=T.amp(t, "Z"), yaw=.12, pitch=.10, blink=lt - .9)
        S3.wear(z)
        C.act(t, 0, look=(.8, .2), wide=.5, yaw=.3, arms=(.2, .2), blink=lt - .5)
        for o, ph, x, y, s in G:
            q = (ph + lt * .22) % 1
            o.location = (.25 + .22 + x * (.05 + .16 * q), -.52 + y * (.05 + .10 * q), h(.25, 0) + 1.34 - .75 * q + .02 * math.sin(t * 2 + ph * 20))
            o.scale = (s,) * 3
        cam((lerp(-.6, 1.0, ease(u)), lerp(-2.5, -2.1, u), lerp(1.2, 1.5, u)), (.30, -.1, 1.36), 31, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_sieve(S, T):
    """Kitchen test: flour on the left, the moon on the right; only one of them passes the finest sieve."""
    S3.sky((-14, 50, 12), 10)
    tb = K.pbr("tb", (.42, .18, .06), .5, coat=.5, bump=.2, bscale=6)
    K.prim("cylinder", "tt", tb, None, loc=(0, 0, .0), radius=1.9, depth=.12, vertices=96, bevel=.04)
    cr, br = K.pbr("sc", (.75, .78, .82), .15, 1.), K.pbr("sb", (.95, .60, .18), .2, 1.)
    fl, sn = K.pbr("fl", (.93, .84, .66), .9, bump=.6, bscale=30), K.pbr("sm", (.80, .92, 1), .6, bump=.1, bscale=60, sss=.3)
    for x, m, a in ((-.75, fl, .30), (.75, sn, .34)):
        K.prim("cylinder", "bw", K.pbr("bwm", (.02, .42, .44) if x < 0 else (.80, .05, .05), .25, coat=.8), None, loc=(x, 0, .16), radius=.52, depth=.22, vertices=96, bevel=.06)
        n = 90
        K.terrain("hp", m, (1.0, 1.0), n, lambda p, q, a=a, x=x: a * math.exp(-(p * p + q * q) * (9 if x < 0 else 6)) * (1 + (.25 if x < 0 else .02) * K.fbm(p * 9, q * 9, x, 4)) - (0 if p * p + q * q < .235 else 1.)).location = (x, 0, .27)
    SV = []
    for x in (-.75, .75):
        E = K.empty("sv", (x, 0, 1.25))
        K.prim("torus", "s0", cr, E, major_radius=.42, minor_radius=.03, major_segments=80)
        K.prim("cylinder", "s1", cr, E, loc=(0, .62, 0), rot=(PI / 2, 0, 0), radius=.024, depth=.42, vertices=24)
        for k in range(-9, 10):
            y = k * .043
            l = math.sqrt(max(0, .42 ** 2 - y * y))
            K.prim("cylinder", "s2", cr, E, loc=(0, y, -.04), rot=(0, PI / 2, 0), radius=.0035, depth=2 * l, vertices=6)
            K.prim("cylinder", "s3", cr, E, loc=(y, 0, -.04), rot=(PI / 2, 0, 0), radius=.0035, depth=2 * l, vertices=6)
        SV.append(E)
    lp = K.terrain("lump", fl, (.8, .8), 60, lambda p, q: .16 * math.exp(-(p * p + q * q) * 14) * (1 + .8 * K.fbm(p * 12, q * 12, 3, 4)) - (0 if p * p + q * q < .13 else .4), SV[0])
    lp.location = (0, 0, -.02)
    K.keep(lp, lambda c: c.x * c.x + c.y * c.y < .095)
    G = grains(700, 4, .010)
    S3.lights(1.2, (0, 0, .7), (-3, -3.6, 3))

    def anim(t, lt, u):
        for i, E in enumerate(SV):
            E.location.x = (-.75, .75)[i] + .035 * math.sin(t * 27 + i)
            E.rotation_euler = (0, .03 * math.sin(t * 27 + i), 0)
        for o, ph, x, y, s in G:
            q = (ph + t * .5) % 1
            o.location = (.75 + x * .30, y * .30, 1.20 - .72 * q)
            o.scale = (s * .8,) * 3
        cam((lerp(-1.8, 1.2, ease(u)), lerp(-3.3, -3.0, u), lerp(1.2, 1.9, u)), (lerp(-.3, .35, ease(u)), 0, .72), 29, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_look(S, T):
    """Burghi catches one flake on his tongue-less mouth and looks up for the cloud."""
    g, h, F = field(6., flakes=900)
    z, b = pair(h, .95, -.25, .3, 0)
    S3.lights(1., (0, 0, 1.1))

    def anim(t, lt, u):
        F.move(t)
        C.act(t, T.amp(t, "B"), look=(.2, 1.), wide=.5, brow=.4, nod=-.38, tilt=.12 * math.sin(lt * 2), arms=(1.0, 1.0), blink=lt - .7)
        hands(z, HANG)
        K.face(z, brows=.5, pitch=-.25, yaw=-.2, blink=lt - 1.)
        S3.wear(z)
        cam((lerp(-1.6, .5, ease(u)), lerp(-2.6, -2.3, u), lerp(2.3, 1.7, u)), (-.12, 0, 1.12), 29, roll=lerp(.12, -.08, u))
        return {}
    return anim


CR = lambda x: 5.2 + .6 * math.sin(x * .5)


def fountains(n=9000, h_=10., sat=(15, 52, 15)):
    S3.sky(sat, 11)
    g, h = S3.snow(flat=0, crack=CR, n=300, size=(40, 40), amp=.7)
    out = [(-10 + .7 * k + .3 * math.sin(k * 5), CR(-10 + .7 * k + .3 * math.sin(k * 5)), -3) for k in range(30)]
    return g, h, S3.Jets(n, out, h=h_, size=.022, r0=.12, r1=2.2, glow_=.10)


def s_out(S, T):
    """First the water comes out: a white curtain over the edge of the plain."""
    g, h, J = fountains()
    S3.lights(1.8, (0, 3, 1), (-5, -6, 6))

    def anim(t, lt, u):
        J.move(t)
        x = lerp(-5, 2.5, ease(u))
        cam((x, lerp(-4.6, -2.2, u), h(x, -3) + lerp(1.0, 2.4, u)), (lerp(-1, .6, u), 6, lerp(1.6, 4.4, u)), 23, roll=lerp(-.12, .06, u))
        return {}
    return anim


def s_freeze(S, T):
    """One round drop, close: a shiver, a click, and it is a jewel."""
    S3.sky((13, 40, 9), 9)
    d = K.prim("uv_sphere", "drop", K.pbr("dr", (.12, .55, .90), .03, coat=1., emit=(.04, .3, .7), es=.45), None, segments=96, ring_count=60)
    m = K.pbr("ic", (.70, .90, 1), .06, coat=1., sss=.4, emit=(.3, .7, 1), es=.25)
    I = K.empty("ice")
    o = K.prim("ico_sphere", "i0", m, I, subdivisions=1)
    o.data.polygons.foreach_set("use_smooth", [False] * len(o.data.polygons))
    r = random.Random(3)
    for k in range(14):
        a, b = r.uniform(0, 2 * PI), math.asin(r.uniform(-1, 1))
        v = Vector((math.cos(b) * math.cos(a), math.cos(b) * math.sin(a), math.sin(b)))
        c = K.prim("cone", "i1", m, I, loc=v * 1.0, radius1=.24, radius2=0, depth=r.uniform(.5, 1.0), vertices=6)
        c.rotation_euler = v.to_track_quat("Z", "Y").to_euler()
        c.data.polygons.foreach_set("use_smooth", [False] * len(c.data.polygons))
    G = grains(90, 5, .012)
    S3.lights(.9, (0, 0, 0), (-2.4, -3, 2.4))

    def anim(t, lt, u):
        k = ease(seg(u, .32, .50))
        w = .05 * (1 - k)
        d.scale = (.55 * (1 + w * math.sin(t * 13)) * (1 - k) + 1e-4, .55 * (1 + w * math.sin(t * 15 + 1)) * (1 - k) + 1e-4, .55 * (1 + w * math.sin(t * 17 + 2)) * (1 - k) + 1e-4)
        I.scale = (.46 * k * (1 + .25 * math.sin(PI * k)) + 1e-4,) * 3
        I.rotation_euler = (t * .5, .3, t * .8)
        for o_, ph, x, y, s in G:
            q = seg(u, .36, 1.)
            v = Vector((x, y, ph * 2 - 1)).normalized()
            o_.location = v * (.4 + 1.5 * q * (.4 + ph))
            o_.scale = (s * math.sin(PI * min(1, q + .001)) + 1e-4,) * 3
        cam((lerp(-1.6, 1.3, ease(u)), lerp(-3.3, -2.7, u), lerp(-.5, .7, u)), (0, 0, 0), 32, roll=lerp(-.14, .10, u))
        return {}
    return anim


def flake6(r, m, seed=1):
    f = S3.frost((0, 0, 0), r, seed)
    f(1)
    return f.root


def s_fall(S, T):
    """Then it comes down again, so slowly that Burghi walks round each flake."""
    g, h, F = field(7., flakes=700, sat=(-17, 50, 12))
    b = S3.burghi()
    b.location = (0, 0, h(0, 0))
    r = random.Random(2)
    A = [(flake6(r.uniform(.12, .24), None, i), r.uniform(-2.2, 2.2), r.uniform(-1.2, 2.4), r.uniform(0, 1), r.uniform(-1, 1)) for i in range(14)]
    S3.lights(1., (0, 0, 1.))

    def anim(t, lt, u):
        F.move(t, .16)
        for E, x, y, ph, w in A:
            q = (ph + lt * .09) % 1
            E.location = (x + .15 * math.sin(t * .8 + ph * 9), y, h(x, y) + 3.0 * (1 - q))
            E.rotation_euler = (.5 * w + t * .4 * w, t * .5 * w, t * .7)
        C.act(t, 0, look=(.6 * math.sin(lt * 1.6), .7), wide=.7, brow=.4, nod=-.15, yaw=.4 * math.sin(lt * 1.6), arms=(1.2, 1.2), blink=lt - .8)
        a = lerp(-.7, .6, ease(u))
        cam((3.4 * math.sin(a), -3.4 * math.cos(a), lerp(2.4, 1.3, u)), (0, 0, 1.1), 27, roll=lerp(.10, -.08, u))
        return {}
    return anim


def s_globe(S, T):
    """Burghi shakes a snow globe. Inside it: a small moon with a tap, snowing on itself."""
    g, h, F = field(8., flakes=0, blocks=8)
    b = S3.burghi()
    b.location = (-.15, .15, h(-.15, .15))
    E = K.empty("sg")
    gl = S3.bowl(.34)
    gl.parent = E
    K.prim("cylinder", "sb", K.pbr("sbm", (.55, .20, .05), .35, coat=.7), E, loc=(0, 0, -.34), radius=.25, depth=.16, vertices=64, bevel=.03)
    R = K.empty("en", (0, 0, -.03), E)
    M14.moon(R, .19)
    import f302_client as F2
    F2.tap(R, (0, -.19, .02), .22)
    G = grains(240, 3, .0065)
    S3.lights(1., (0, -.3, 1.1))

    def anim(t, lt, u):
        C.act(t, T.amp(t, "B"), look=(.0, -.45), wide=.7, brow=.8, nod=.14, arms=(1.45, 1.45), blink=lt - 1.)
        s = math.sin(lt * 13) * (1 - seg(lt, .5, .9))
        E.location = (-.15 + .04 * s, -.42, h(-.15, 0) + .88 + .02 * abs(s))
        E.rotation_euler = (.08 * s, .16 * s, .25 * math.sin(t))
        bpy.context.view_layer.update()
        for o, ph, x, y, k in G:
            q = (ph + t * .12) % 1
            v = Vector((x, y, 1 - 2 * q))
            if v.length > .95:
                v = v.normalized() * .95
            p = v * .31
            if p.length < .21:
                p = p.normalized() * .21
            o.location = E.matrix_world @ p
            o.scale = (k,) * 3
        cam((lerp(.85, -.55, ease(u)), lerp(-2.1, -1.75, u), h(0, 0) + lerp(1.35, 1.12, u)), (-.12, -.2, h(0, 0) + .98), 32, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_white(S, T):
    """Four balls in a row under the same lamp: coal-grey Moon, rust, sand, and one that hurts the eyes."""
    K.world((.010, .008, .034), 1)
    M14.stars(320, 13)
    V.glow("sv", S3.VIOLET, .30, (0, 56, 6), (60, 1, 22))
    D = [((.10, .10, .11), (.17, .17, .18), .62, -2.9), ((.42, .10, .03), (.60, .24, .08), .70, -1.45), ((.55, .40, .20), (.70, .54, .30), .66, 0.0)]
    O = []
    for i, (a, b, r, x) in enumerate(D):
        m = K.pbr("w%d" % i, a, .8, bump=.5, bscale=5, col2=b, cscale=2.4)
        O.append(K.prim("uv_sphere", "wb", m, None, loc=(x, 0, 0), scale=(r,) * 3, segments=96, ring_count=60))
    R = K.empty("en", (1.95, -.2, 0))
    M14.moon(R, .98)
    L = V.glow("halo", (.65, .88, 1), 0.001, (1.95, 1.4, 0), (3.6, 1, 3.6))
    nd = next(n for n in L.data.materials[0].node_tree.nodes if n.type == "MATH")
    K.light("SUN", (0, 0, 0), 4.2, (1, .97, .92), .02, (.45, 1., -.5))
    k0 = T.w(7, 2) - T.w(7)

    def anim(t, lt, u):
        for o in O:
            o.rotation_euler = (.2, 0, t * .3)
        R.rotation_euler = (.1, .1, t * .3)
        k = ease(seg(lt, k0, k0 + .5))
        nd.inputs[1].default_value = .75 * k * (1 + .08 * math.sin(t * 7))
        cam((lerp(-3.0, 1.5, ease(u)), lerp(-4.2, -5.0, u), lerp(.6, .3, u)), (lerp(-2.2, .75, ease(u)), 0, 0), 28, roll=lerp(-.08, .05, u))
        return {}
    return anim


def goggles(H):
    """Round brass welding goggles for a robot's large eyes."""
    E = K.empty("gog", (0, 0, 0), H)
    br, dk = K.pbr("ggb", (.95, .55, .14), .25, .8, coat=.4), K.pbr("ggd", (.02, .10, .06), .05, coat=1., emit=(.0, .25, .16), es=.25)
    for s in (-1, 1):
        K.prim("cylinder", "g0", dk, E, loc=(s * .135, -.325, .27), rot=(PI / 2, 0, 0), radius=.118, depth=.03, vertices=64)
        K.prim("torus", "g1", br, E, loc=(s * .135, -.330, .27), rot=(PI / 2, 0, 0), major_radius=.122, minor_radius=.022, major_segments=64)
    K.tube("g2", [(-.02, -.34, .27), (.02, -.34, .27)], .018, br, E)
    for s in (-1, 1):
        K.tube("g3", [(s * .25, -.31, .27), (s * .36, -.10, .25), (s * .33, .12, .25)], .02, K.pbr("ggs", (.30, .12, .04), .6), E)
    return E


def s_goggles(S, T):
    """He fumbles them on. Behind the glass something still whistles."""
    g, h, F = field(9.)
    b = S3.burghi()
    b.location = (0, 0, h(0, 0))
    z = S3.ziad((1.0, .5, h(1, .5)), -.5)
    G = goggles(bpy.data.objects["b_head"])
    L = K.light("AREA", (0, -3.0, 1.4), 60, (1, 1, 1), 1.5, (0, 0, 1.2))
    S3.lights(1.2, (0, 0, 1.1))

    def anim(t, lt, u):
        F.move(t)
        k = ease(seg(lt, .30, .60))
        G.location = (0, -.10 * (1 - k), .40 * (1 - k))
        q = math.sin(lt * 26) * (1 - seg(lt, .6, .9))
        C.act(t, T.amp(t, "B"), look=(.2 * q, 0), wide=0, brow=-1., tilt=.10 * q, nod=-.05, arms=(2.35 + .2 * q, 2.35 - .2 * q) if lt < .75 else (1.2, 1.2), blink=.09 if lt < .5 else 9)
        hands(z, HANG)
        K.face(z, brows=.1, lids=-.45, yaw=-.4)
        S3.wear(z)
        L.data.energy = 60 + 200 * (1 - k)
        cam((lerp(-.9, .55, ease(u)), lerp(-2.5, -1.7, ease(u)), lerp(1.0, 1.35, u)), (.05, 0, 1.12), 31, roll=lerp(.12, -.08, u))
        return {}
    return anim


def therm(H=2.1):
    """A giant glass thermometer. Returns a mover f(k): 1 = full, 0 = nothing left."""
    E = K.empty("therm")
    wd, wh, rd, dk = K.pbr("th0", (.02, .40, .42), .4, coat=.6), K.pbr("th1", (.93, .92, .86), .4), K.pbr("th2", (.90, .02, .02), .15, coat=1., emit=(.6, 0, 0), es=.5), K.pbr("th3", (.03, .03, .05), .5)
    K.prim("cube", "t0", wd, E, loc=(0, .05, H / 2), scale=(.28, .04, H / 2 + .12), bevel=.12, size=2)
    K.prim("cube", "t1", wh, E, loc=(0, .0, H / 2 + .1), scale=(.20, .02, H / 2 - .16), bevel=.05, size=2)
    K.prim("uv_sphere", "t2", rd, E, loc=(0, -.05, .14), scale=(.13,) * 3, segments=48, ring_count=30)
    c = K.prim("cylinder", "t3", rd, E, radius=.038, depth=1., vertices=32)
    for i in range(23):
        l = .075 if i % 5 == 0 else .042
        K.prim("cube", "t4", dk, E, loc=(.18 - l, -.022, .34 + i * (H - .5) / 22), scale=(l, .004, .006), size=2)

    def f(k):
        c.scale = (1, 1, (H - .35) * k + .02)
        c.location = (0, -.05, .14 + ((H - .35) * k + .02) / 2)
    f.root = E
    return f


def s_therm(S, T):
    """The red line dives into its bulb and pulls the lid over its head."""
    g, h, F = field(10., sat=(16, 50, 12))
    f = therm()
    f.root.location, f.root.rotation_euler = (-.55, -.1, h(-.55, 0) - .05), (0, .05, .12)
    z = S3.ziad((.45, .05, h(.45, 0)), -.35)
    S3.lights(1., (0, 0, 1.1))

    def anim(t, lt, u):
        F.move(t)
        f(max(0, .85 * (1 - ease(seg(lt, .10, .75))) + .02 * math.sin(lt * 30) * (lt > .7)))
        hands(z, HANG, (HANG[0], (-.44, -.42, 1.50, -.4, .3)), ease(seg(lt, .1, .4)))
        K.face(z, brows=.8, lids=.7, jaw=T.amp(t, "Z"), yaw=-.45, blink=9)
        S3.wear(z)
        cam((lerp(-1.4, .5, ease(u)), lerp(-3.5, -3.0, u), lerp(.7, 1.4, u)), (-.05, 0, 1.12), 29, roll=lerp(-.10, .07, u))
        return {}
    return anim


def icicles(H):
    m = K.pbr("icc", (.70, .92, 1), .05, coat=1., sss=.3, emit=(.2, .6, 1), es=.15)
    r = random.Random(6)
    for i in range(15):
        a = -.9 + 1.8 * i / 14
        l = r.uniform(.05, .17)
        K.prim("cone", "ic", m, H, loc=(.30 * math.sin(a), -.24 * math.cos(a) - .01, .05 - l / 2 + .02 * abs(a)), rot=(PI, 0, 0), radius1=.017, radius2=.001, depth=l, vertices=10)


def s_cold(S, T):
    """Blue frost climbs over him. His teeth would chatter if he had any."""
    g, h, F = field(11.)
    b = S3.burghi()
    b.location = (0, 0, h(0, 0))
    icicles(bpy.data.objects["b_head"])
    goggles(bpy.data.objects["b_head"]).location = (0, .06, .20)
    fr = S3.frost((.10, -.245, .66), .13, 4)
    S3.lights(1., (0, 0, 1.1))
    K.light("AREA", (2, -2, .4), 60, (.1, .5, 1), 1., (0, 0, 1))
    M14.matte()

    def anim(t, lt, u):
        F.move(t)
        s = math.sin(t * 73)
        b.location.x = .012 * s
        C.act(t, T.amp(t, "B"), look=(.1 * s, 0), wide=.5, brow=-.9, shake=1.4, tilt=.03 * s, arms=(1.05 + .05 * s, 1.05 - .05 * s), blink=lt - 1.1)
        fr.root.parent = None
        fr.root.location = (b.location.x + .10, -.25, h(0, 0) + .66)
        fr(seg(lt, .2, 1.2))
        cam((lerp(.9, -.7, ease(u)), lerp(-2.6, -1.8, u), lerp(1.4, 1.1, u)), (0, 0, h(0, 0) + 1.02), 31, roll=lerp(-.07, .09, u))
        return {}
    return anim


def s_joke(S, T):
    """The laugh leaves his mouth as warm rings, turns to ice in mid-air, drops, and breaks."""
    g, h, F = field(11., flakes=300)
    b = S3.burghi()
    b.location, b.rotation_euler = (-.75, 0, h(-.75, 0)), (0, 0, .75)
    icicles(bpy.data.objects["b_head"])
    m = K.pbr("jk", (.55, .86, 1), .05, coat=1., sss=.3, emit=(.15, .55, 1), es=.35)
    A = []
    for i in range(3):
        E = K.empty("jo")
        q = K.prim("torus", "j0", m, E, major_radius=.13 + .03 * i, minor_radius=.034, major_segments=6, minor_segments=6)
        q.rotation_euler = (0, PI / 2, 0)
        q.data.polygons.foreach_set("use_smooth", [False] * len(q.data.polygons))
        A.append(E)
    r = random.Random(5)
    b0 = K.prim("ico_sphere", "sh", m, None, subdivisions=1)
    b0.data.polygons.foreach_set("use_smooth", [False] * 20)
    X = [(b0 if i == 0 else K.link(bpy.data.objects.new("sh", b0.data)), i % 3, r.uniform(0, 2 * PI), r.uniform(.2, 1), r.uniform(.015, .05)) for i in range(66)]
    S3.lights(1., (0, 0, .9))
    gz = h(.4, 0)

    def anim(t, lt, u):
        F.move(t)
        C.act(t, T.amp(t, "B"), look=(.5, lerp(.2, -.9, seg(lt, .7, 1.3))), wide=.3, brow=-.8, shake=.8, nod=.18 * seg(lt, .8, 1.3), arms=(.3, .3), blink=lt - 1.5)
        for i, E in enumerate(A):
            q = seg(lt, .12 * i, .12 * i + .55)
            d = seg(lt, .62 + .14 * i, 1.15 + .14 * i)
            x = -.45 + (.35 + .38 * i) * ease(q)
            E.location = (x, -.36, gz + 1.18 + .10 * i - (1.10 + .10 * i) * d * d)
            E.rotation_euler = (d * 2, 0, .4 + d)
            E.scale = (max(1e-4, ease(q)) if d < 1 else 1e-4,) * 3
        for o, i, a, d, s in X:
            q = seg(lt, 1.15 + .14 * i, 1.9 + .14 * i)
            x = -.45 + .35 + .38 * i
            o.location = (x + math.cos(a) * d * .5 * q, -.36 + math.sin(a) * d * .35 * q, gz + .06 + .5 * d * math.sin(PI * min(1, q)))
            o.rotation_euler = (a + q * 5, a, 0)
            o.scale = (s if q > 0 else 1e-4,) * 3
        cam((lerp(1.3, -.1, ease(u)), lerp(-3.0, -2.7, u), gz + lerp(1.4, .95, u)), (-.12, -.1, gz + lerp(.98, .72, u)), 29, roll=lerp(.09, -.06, u))
        return {}
    return anim
