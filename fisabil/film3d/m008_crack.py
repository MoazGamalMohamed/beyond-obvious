"""FS-M001 «من على الباب؟», scene 8: the bang. And the story of 1960, told by a paper theatre.

Lines: 0 B we are dead | 1 B we are not | 2 Z depth, it happened here | 3 B what | 4 Z two men went down | 5 Z heard the same sound | 6 B what was it | 7 Z the window cracked |
8 B so they went up at once | 9 Z no, they went on | 10 B a robot lacks a screw, and people? | 11 Z bottom, handshake, home.
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import m001_knock as A
    import m002_button as B2
    import numpy as np
    import paper as Pp
    import sea
    from mathutils import Matrix, Vector, noise
    from m001_knock import GLASS, GUARD, HANG, INK, MOUTH, UP, cam, hands, live, pair
    from m005_lights import dark, eyes_glow, specks
    from m006_press import grip
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_bang", "s_shock")
BANG = .45                                                 # the time of the bang


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_bang)), dict(t0=w(0) - .15, f=live(s_heaven)), dict(t0=w(1) - .25, f=live(s_floor)), dict(t0=w(2) - .2, f=live(s_gauge)),
            dict(t0=w(3) - .25, f=live(s_torch)), dict(t0=w(4) - .35, f=live(s_theatre)), dict(t0=w(5) - .35, f=live(s_shock)), dict(t0=w(6) - .25, f=live(s_popcorn)),
            dict(t0=w(7) - .3, f=live(s_pane)), dict(t0=w(8) - .35, f=live(s_rocket)), dict(t0=w(9) - .35, f=live(s_down)), dict(t0=w(10) - .35, f=live(s_screw)),
            dict(t0=w(11) - .3, f=live(s_land)), dict(t0=w(11, 3) - .2, f=live(s_shake)), dict(t0=w(11, 4) - .3, f=live(s_home))]


def s_bang(S, T):
    """BANG. The ball jumps, a ring runs through the water, the lamps go out."""
    K.world((.008, .02, .10), 1)
    K.Fog(10, 44, (.010, .025, .12), .5)
    sub = K.submarine()
    bm = K.head_beams(sub, 1000, .5, 8)
    st = specks(170, ((-13, 13), (2, 22), (-8, 8)), 31, ((.7, .9, 1),), (.01, .03), 1.6)
    K.light("AREA", (-5, -8, 7), 800, (.7, .85, 1), 4, (0, 0, 0))
    K.light("AREA", (6, 4, 3), 900, (.2, .45, 1), 4, (0, 0, 0))
    red = K.light("POINT", (0, -.9, .3), 0, (1, .05, .02), .2, None, sub)
    fl = K.light("POINT", (.7, -1.9, .9), 0, (1, .85, .5), .3)
    rm = [K.pbr("rg%d" % i, (.8, .95, 1), .3, emit=(.6, .9, 1), es=1.2, alpha=.6) for i in range(3)]
    rg = [K.prim("torus", "rg", m, None, rot=(PI / 2, 0, 0), major_radius=1, minor_radius=.018, major_segments=128, minor_segments=8) for m in rm]
    lm = [m for m in bpy.data.materials if m.name.startswith("sub_l")][0].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]

    def anim(t, lt, u):
        q = max(0, lt - BANG)
        k = math.exp(-5 * q) * (lt > BANG)
        for o, p, ph, v in st:
            d = p.normalized()
            o.location = p + Vector((.1 * math.sin(t * v + ph), 0, 0)) + d * (1.2 * (1 - math.exp(-4 * q)))
        sub.location = (.22 * k * math.sin(q * 70), 0, -.35 * (1 - math.exp(-3 * q)) + .1 * k * math.cos(q * 55) + .05 * math.sin(t * 2))
        sub.rotation_euler = (.12 * k * math.sin(q * 40), -.38 * (1 - math.exp(-5 * q)) * (1 if q else 0) * math.exp(-.8 * q), .75 + .1 * k * math.sin(q * 60))
        off = 1 if q <= 0 else max(0, .8 * (math.sin(q * 55) > .2)) if q < .45 else 0
        K.beam_power(bm[0], off)
        lm.default_value = 5 * off
        for l in bm[1:]:
            l.data.energy = 1000 * off
        red.data.energy = 60 * (.55 + .45 * math.sin(q * 10)) * (q > .45)
        fl.data.energy = 700 * math.exp(-14 * q) * (lt > BANG)
        for i, (o, m) in enumerate(zip(rg, rm)):
            x = max(0, q - .06 * i)
            o.hide_render = x <= 0 or x > .8
            o.location = (.4, -1.0, .3)
            r = .6 + 11 * x
            o.scale = (r, r, r)
            m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = max(0, .55 * (1 - x / .8))
        cam((lerp(-1.6, -.9, ease(u)) + .10 * k * math.sin(q * 90), -7.4 + .5 * k, lerp(.1, .7, u) + .08 * k * math.sin(q * 77)), (.05, 0, 0), 32, roll=.05 * k * math.sin(q * 60) + .03)
        return {"depth": 9400}
    return anim


def s_heaven(S, T):
    """Burghi arrives in heaven. He expected as much."""
    K.world((.22, .48, .95), .42)
    K.Fog(14, 50, (.55, .70, 1.), .45)
    cl = K.pbr("cld", (1, .97, .95), 1., sss=.2, emit=(1, .85, .75), es=.0)
    rnd = random.Random(4)
    P = []
    for i in range(130):
        x, y = rnd.uniform(-9, 9), rnd.uniform(-2.2, 12)
        s = rnd.uniform(.5, 1.3)
        P.append((K.prim("uv_sphere", "cl", cl, None, scale=(s, s, s * .62), segments=28, ring_count=18), x, y, rnd.uniform(0, 6)))
    b = C.robot()
    b.scale = (1.,) * 3
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    gd = K.pbr("halo", (1, .72, .15), .2, 1., emit=(1, .62, .1), es=.8)
    hl = K.prim("torus", "halo", gd, H, loc=(0, 0, .74), major_radius=.21, minor_radius=.024, major_segments=64)
    fe = K.pbr("fea", (1, 1, 1), .7, sss=.3)
    W = []
    for s in (-1, 1):
        E = K.empty("wg", (s * .16, .16, .34), B)
        for k in range(7):
            a = .95 - .25 * k
            L = .52 - .045 * k
            K.prim("uv_sphere", "f", fe, E, loc=(s * L * .55 * math.cos(a), .03 + .012 * k, L * .55 * math.sin(a)), rot=(0, -s * a if s > 0 else a, 0), scale=(L * .52, .025, .075), segments=28, ring_count=14)
        W.append((E, s))
    hp = K.empty("harp", (0, 0, 0), B)                        # and a harp made of a spring
    K.tube("h1", [(0, 0, 0), (-.05, 0, .30), (.06, 0, .55), (.27, 0, .50), (.31, 0, .60)], .020, gd, hp)
    K.tube("h2", [(0, 0, 0), (.17, 0, .22), (.31, 0, .60)], .024, gd, hp)
    for k in range(6):
        q = k / 6
        K.tube("h3", [(.03 + .23 * q, 0, .06 + .30 * q), (.0 + .25 * q, 0, .43 + .10 * math.sin(PI * q))], .004, K.pbr("hs", (.95, .95, 1), .3, 1.), hp)
    hp.location, hp.rotation_euler = (.14, -.40, .02), (0, 0, .4)
    K.light("SUN", (-3, -5, 6), 1.7, (1, .82, .60), .05, (0, 0, 0))
    K.light("AREA", (0, 5, 5), 500, (1, .75, .45), 3, (0, 0, 1))
    rays = []
    for i in range(7):
        o = K.prim("cone", "ry", K.beam_mat("rym%d" % i, (1, .85, .55), .10, 1.6), None, loc=(0, 6, 5), rot=(0, (i - 3) * .32, 0), radius1=1.1, radius2=.1, depth=16, vertices=40, end_fill_type="NOTHING")
        o.modifiers.clear()
        o.visible_shadow = False
        rays.append(o)

    def anim(t, lt, u):
        for o, x, y, ph in P:
            o.location = (x + .15 * math.sin(t * .8 + ph), y, -.75 + .10 * math.sin(t * 1.1 + ph) + .05 * abs(x))
        b.location = (0, 0, .12 + .06 * math.sin(t * 3))
        b.rotation_euler = (0, .05 * math.sin(t * 2), 0)
        C.act(t, T.amp(t, "B"), look=(0, .7), wide=.35, brow=-.8, yaw=.10 * math.sin(t * 2), nod=-.12, arms=(.7, 1.1 + .3 * math.sin(t * 12)), blink=9)
        hl.location.z = .74 + .02 * math.sin(t * 5)
        hl.rotation_euler = (.15 * math.sin(t * 3), .12, 0)
        for E, s in W:
            E.rotation_euler = (0, s * .28 * math.sin(t * 13), s * .3)
        cam((lerp(-.7, .35, ease(u)), lerp(-3.5, -2.9, u), lerp(.55, .95, u)), (0, 0, .95), 28, roll=.05 - .08 * u)
    return anim


def s_floor(S, T):
    """The same robot on the cabin floor under a red lamp, a plate rolling round his head."""
    c = C.cabin()
    dark(c, 14)
    b = C.robot()
    b.scale = (.95,) * 3
    K.light("AREA", (-.8, -1.8, 2.1), 18, (.7, .82, 1), .8, (0, -.3, .4))
    z = C.ziad((.86, .10, 0), -.7)
    gd = K.pbr("pl", (.96, .72, .20), .22, 1.)
    pl = K.prim("torus", "plate", gd, None, major_radius=.17, minor_radius=.02, major_segments=64)
    l0 = .85

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 14
        c["alarm"].data.energy = 46 * (.65 + .35 * math.sin(t * 7))
        k = ease(seg(lt, l0 + .3, l0 + 1.0))                  # he lifts his head to look at himself
        b.rotation_euler = (0, -PI / 2 + .10 + .04 * math.sin(t * 3), .30)
        b.location = (.62, -.30, .27)
        C.act(t, T.amp(t, "B"), look=(.3 * math.sin(t * 5), lerp(.2, -.6, k)), wide=.25, brow=lerp(-.8, .2, k), nod=lerp(.0, .42, k), yaw=lerp(.0, .25, k), arms=(.3, lerp(.2, 1.3 + .2 * math.sin(t * 10), k)), blink=lt - .35 if lt < 1.5 else lt - 2.6)
        a = t * 5.5
        r = .52 * math.exp(-.25 * lt)
        pl.location = (-.42 + r * math.cos(a), -.72 + r * math.sin(a), .12 + .03 * math.sin(a * 2))
        pl.rotation_euler = (lerp(1.2, .5, u), 0, a + PI / 2)
        hands(z, HANG, ((.24, -.30, .92, .6, 1.2), (-.24, -.30, .92, .6, 1.2)), 1)
        K.face(z, brows=.9, lids=.4, yaw=-.35, pitch=.38, lean=.12, blink=lt - 1.6)
        cam((lerp(-1.05, -.72, ease(u)), lerp(-1.85, -1.60, u), lerp(1.20, .80, ease(u))), (-.10, -.42, .42), 25, roll=-.10 + .10 * u)
    return anim


def s_gauge(S, T):
    """The big depth dial: the needle leans on the last mark before the red field."""
    K.world((.03, .015, .01), 1)
    wall = K.pbr("wa", (.62, .15, .02), .5, coat=.3, bump=.03, bscale=6)
    K.prim("cube", "wl", wall, None, loc=(0, .22, 0), scale=(5, .1, 4), size=2)
    br, wh, ink = K.pbr("br", (.95, .60, .18), .2, 1.), K.pbr("wh", (.94, .90, .80), .45, coat=.6), K.pbr("ik", (.02, .03, .05), .4)
    rd, bl = K.pbr("rd", (.85, .04, .03), .4), K.pbr("bl", (.02, .30, .50), .4)
    K.prim("cylinder", "d1", br, None, loc=(0, .06, 0), rot=(PI / 2, 0, 0), radius=1.16, depth=.22, vertices=128, bevel=.05)
    K.prim("cylinder", "d2", wh, None, loc=(0, -.05, 0), rot=(PI / 2, 0, 0), radius=1.02, depth=.04, vertices=128)
    K.prim("torus", "d3", br, None, loc=(0, -.10, 0), rot=(PI / 2, 0, 0), major_radius=1.07, minor_radius=.065, major_segments=128, minor_segments=20)
    an = lambda q: PI * 1.25 - PI * 1.5 * q                  # q 0..1 along the scale (0 to 11 km)
    for m, a, b_, r in ((bl, 0, 6 / 11, .80), (K.pbr("yl", (1, .55, .03), .4), 6 / 11, 9.4 / 11, .80), (rd, 9.4 / 11, 1, .80)):
        n = 40
        v = []
        for i in range(n + 1):
            x = an(lerp(a, b_, i / n))
            v += [(r * math.cos(x), -.0745, r * math.sin(x)), ((r + .13) * math.cos(x), -.0745, (r + .13) * math.sin(x))]
        K.mesh("arc", v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)], m, smooth=False)
    for k in range(56):
        x, big = an(k / 55), k % 5 == 0
        r0 = .62 if big else .69
        K.prim("cube", "tk", ink, None, loc=((r0 + .76) / 2 * math.cos(x), -.078, (r0 + .76) / 2 * math.sin(x)), rot=(0, -x, 0), scale=((.76 - r0) / 2, .004, .013 if big else .006), size=2).modifiers.clear()
    N = K.empty("nd", (0, -.13, 0))
    K.prim("cone", "n1", rd, N, loc=(.33, 0, 0), rot=(0, PI / 2, 0), radius1=.040, radius2=.004, depth=.72, vertices=24).scale = (1, .3, 1)
    K.prim("cylinder", "n2", br, N, rot=(PI / 2, 0, 0), radius=.10, depth=.07, vertices=48, bevel=.015)
    K.prim("uv_sphere", "gl", K.pbr("gl", (.8, .95, 1), .01, coat=1., alpha=.10), None, loc=(0, -.10, 0), scale=(1.02, .22, 1.02), segments=96, ring_count=48)
    for k in range(8):
        a = k * PI / 4 + .2
        K.prim("cylinder", "bt", br, None, loc=(1.42 * math.cos(a), .10, 1.42 * math.sin(a)), rot=(PI / 2, 0, 0), radius=.07, depth=.07, vertices=6)
    b = C.robot()                                             # only his claw comes in from the right
    b.location, b.scale, b.rotation_euler = (1.95, -.75, -1.05), (1.05,) * 3, (0, 0, -1.15)
    K.light("AREA", (-2.6, -3.2, 2.6), 95, (1, .86, .62), .9, (0, 0, 0))
    K.light("AREA", (2.8, -2.4, -1.2), 34, (.3, .65, 1), .8, (0, 0, 0))
    red = K.light("AREA", (0, -3, 3.4), 0, (1, .06, .02), 1.4, (0, 0, 0))
    n0 = T.w(2, 3) - T.w(2) + .2
    h0 = T.w(2, 7) - T.w(2) + .2

    def anim(t, lt, u):
        k = ease(seg(lt, .3, n0 + .8))
        a = an(lerp(8.2, 9.4, k) / 11) + .012 * math.sin(t * 27) + .05 * math.exp(-3 * abs(lt - h0)) * math.sin(t * 40) * (lt > h0)
        N.rotation_euler = (0, -a, 0)
        red.data.energy = 60 * (.5 + .5 * math.sin(t * 7))
        C.act(t, 0, look=(-.9, .0), wide=.5, brow=-1, yaw=-.1, arms=(.4, .4), blink=lt - 2.2, shake=.4)
        e = ease(seg(lt, h0 - .8, h0 + .8))
        x = an(9.4 / 11)
        cam((lerp(-1.3, .15, ease(seg(lt, 0, h0))), lerp(-3.5, -1.75, e), lerp(.55, -.15, e)), (lerp(.12, .72 * math.cos(x) * .8, e), 0, lerp(0, .72 * math.sin(x) * .8, e)), 30, roll=lerp(-.10, .06, u))
        return {"depth": 9400}
    return anim


def s_torch(S, T):
    """Ghost-story light: a torch under the chin. Two faces, very close."""
    c = C.cabin()
    dark(c, 3)
    z, b = pair(c, .33, -.36, zy=-.42, by=-.55, zr=-.42, br=.42)
    K.light("SPOT", (.20, -1.02, .82), 60, (1, .80, .50), .05, (.24, -.50, 1.6), None, 60, .8)
    K.light("SPOT", (-.10, -1.10, .60), 34, (1, .80, .50), .05, (-.33, -.62, 1.25), None, 70, .8)
    K.light("AREA", (0, 1.2, 2.2), 12, (.3, .5, 1), .8, (0, -.4, 1.3))
    tm = K.pbr("tch", (.95, .15, .05), .3, coat=.7)
    TT = K.empty("torch")
    K.prim("cylinder", "t1", tm, TT, radius=.024, depth=.20, vertices=32, bevel=.006)
    K.prim("cone", "t2", tm, TT, loc=(0, 0, .13), radius1=.030, radius2=.050, depth=.06, vertices=32)
    K.prim("cylinder", "t3", K.pbr("tl", (1, 1, 1), .3, emit=(1, .85, .55), es=9), TT, loc=(0, 0, .162), radius=.044, depth=.006, vertices=32)

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 2
        C.act(t, T.amp(t, "B"), look=(.6, .3), wide=.75, brow=-1, yaw=.12, tilt=-.06, shake=.25, arms=(.4, .5), blink=lt - 1.2)
        hands(z, HANG, ((.30, -.16, .98, 1.3, 0.), (-.10, -.44, 1.13, .1, 1.2)), 1)
        TT.location, TT.rotation_euler = (.33 - .20, -.42 - .47, 1.15), (-.35, .1, 0)
        K.face(z, brows=.3, lids=-.2, yaw=-.12 + .06 * math.sin(t * 2), pitch=.02, blink=lt - .7)
        cam((lerp(.32, -.10, ease(u)), lerp(-2.10, -1.80, u), lerp(1.18, 1.32, u)), (.0, -.45, 1.33), 29, roll=-.05 + .08 * u)
    return anim


SEA = [(.36, .70, .72), (.16, .52, .62), (.08, .36, .52), (.06, .25, .42), (.05, .16, .32), (.04, .09, .22), (.05, .05, .14)]


def s_theatre(S, T):
    """The curtain opens on a paper sea. A string lets the Trieste down into the trench."""
    Pp.stage()
    Pp.sheet("sky", [(-9, 1.2), (9, 1.2), (9, 7), (-9, 7)], (.95, .74, .42), 3.4)
    Pp.sheet("sun", Pp.ell(2.6, 3.3, .85, .85, 60), (.93, .35, .14), 3.2)
    Pp.burst((.98, .86, .60), 1.05, 1.45, 18, 3.3).location = (2.6, 0, 3.3)
    cl = []
    for i, (x, z, s) in enumerate(((-3.2, 3.6, 1.), (-.4, 4.3, .7), (4.6, 4.2, .8))):
        cl.append((Pp.sheet("cl", Pp.ell(-.5 * s, 0, .55 * s, .30 * s, 30, 0, PI) + Pp.ell(-.95 * s, -.0, .35 * s, .2 * s, 20, PI / 2, PI) + [(.95 * s, -.0)] + Pp.ell(.45 * s, 0, .5 * s, .42 * s, 24, 0, PI)[::1], (.97, .94, .86), 2.7 - .1 * i), x, z))
    wv = []
    for i in range(4):                                        # rows of waves
        o = Pp.sheet("wv", Pp.waves(-9, 9, 1.35 - .20 * i, .20, .9 + .1 * i, 1.6), SEA[i], 2.3 - .42 * i, None, .03)
        wv.append((o, i))
    # the ship
    SH = K.empty("ship", (-2.0, 0, 1.55))
    Pp.sheet("s1", [(-1.1, .35), (1.3, .35), (1.0, -.3), (-.85, -.3)], (.16, .22, .30), 1.70, SH, .05)
    Pp.sheet("s2", [(-.6, .35), (-.6, .72), (.35, .72), (.35, .35)], (.94, .90, .80), 1.72, SH, .04)
    Pp.sheet("s3", [(-.25, .72), (-.20, 1.15), (.08, 1.15), (.12, .72)], (.82, .16, .10), 1.76, SH, .04)
    Pp.sheet("s4", [(.95, .35), (1.95, 1.35), (2.02, 1.30), (1.12, .35)], (.94, .60, .16), 1.66, SH, .04)
    # deep layers with a V-shaped trench
    for i in range(5):
        y = .9 + .55 * i
        g = 1.3 + .55 * i
        rnd = random.Random(i)
        L = [(-9, -1.0 - .25 * i)] + [(-9 + (9 - g) * k / 6, -1.0 - .25 * i + rnd.uniform(-.12, .12)) for k in range(1, 7)]
        q = [(-g + (g - .28) * k / 9 + rnd.uniform(-.07, .07), -1.0 - .25 * i - (6.5 - .25 * i) * (k / 9)) for k in range(1, 10)]
        for s in (1, -1):
            Pp.sheet("tr", [(s * x, z) for x, z in L + q + [(-9, -8)]], ((.40, .26, .18), (.32, .19, .15), (.25, .14, .14), (.18, .10, .13), (.12, .07, .12))[4 - i], .15 + y - .6, None, .04)
    Pp.sheet("bk", [(-9, -8), (9, -8), (9, 1.4), (-9, 1.4)], SEA[4], 3.9)
    TR, ball = Pp.trieste(.55, .62)
    st = K.tube("st", [(0, .55, 0), (0, .55, 1)], .012, Pp.stock((.95, .92, .85)))
    cu = []
    for s in (-1, 1):                                         # the curtain
        n = 60
        v = []
        for i in range(n + 1):
            x = i / n
            v += [(x, .16 * math.sin(x * 30), 6), (x, .16 * math.sin(x * 30 + .3), -8)]
        o = K.mesh("cu", v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)], K.pbr("cur", (.62, .03, .04), .9, bump=.2, bscale=20))
        cu.append((o, s))
    m0 = T.w(4, 4) - T.w(4) + .2                              # «two men went down»

    def anim(t, lt, u):
        for o, i in wv:
            o.location = (.28 * math.sin(t * 1.5 + i * 1.8), 0, .06 * math.sin(t * 2.1 + i))
        SH.location = (-2.0, 0, 1.55 + .07 * math.sin(t * 2))
        SH.rotation_euler = (0, .05 * math.sin(t * 1.7), 0)
        for o, x, z in cl:
            o.location = (x + .12 * lt, 0, z)
        op = ease(seg(lt, .0, .9))
        for o, s in cu:
            wdt = lerp(5.2, 1.3, op)
            x0 = lerp(0, 4.0, op)
            o.scale = (s * wdt, 1, 1)
            o.location = (s * x0, -1.6, 0)
        d = seg(lt, m0 - .3, T.dur) if False else seg(lt, m0 - .2, m0 + 2.2)
        z = lerp(.95, -4.2, ease(d))
        x = lerp(-.02, 0, d)
        TR.location = (x + .05 * math.sin(t * 2.2), 0, z)
        TR.rotation_euler = (0, .07 * math.sin(t * 2.2), 0)
        for p, q in zip(st.data.splines[0].bezier_points, ((TR.location.x, .55, z + .6), (-.05, .55, 9))):
            p.co = q
        e = ease(seg(lt, m0, m0 + 2.3))
        cam((lerp(-1.4, .7, u), lerp(-10.2, -7.2, ease(u)), lerp(1.4, -2.6, e)), (lerp(-.4, 0, u), 1, lerp(.9, -2.9, e)), 30, roll=.03 * math.sin(lt * 1.2))
    return anim


def s_shock(S, T):
    """Two paper men in a paper ball. Paper lightning."""
    Pp.stage(key=(-3, -6, 5), power=700)
    Pp.sheet("bk", [(-7, -5), (7, -5), (7, 5), (-7, 5)], (.08, .14, .26), 2.6)
    Pp.sheet("b1", Pp.ell(0, 0, 2.55, 2.55, 90), (.42, .45, .46), 2.0, None, .06)
    Pp.sheet("b2", Pp.ell(0, 0, 2.25, 2.25, 90), (.90, .74, .46), 1.6, None, .06)
    for x, z, r in ((-1.45, .9, .22), (-1.6, .25, .17), (1.5, .95, .24), (1.55, .30, .15), (-1.2, 1.5, .15), (1.1, 1.55, .14)):
        Pp.sheet("g", Pp.ell(x, z, r, r, 36), (.95, .92, .84), 1.45, None, .03)
        q = random.Random(int(x * 100)).uniform(0, 6)
        Pp.sheet("gn", [(x - .02, z), (x + .02, z), (x + r * .8 * math.cos(q), z + r * .8 * math.sin(q))], (.80, .12, .08), 1.40, None, .02)
    a, b = Pp.man(.55, 1.12, (.12, .22, .38), "cap"), Pp.man(.40, 1.12, (.30, .34, .20), "beanie")
    lp = K.empty("lp", (0, .9, 2.0))
    Pp.sheet("l1", [(-.02, 0), (.02, 0), (.02, -.5), (-.02, -.5)], (.1, .1, .1), 0, lp, .02)
    Pp.sheet("l2", [(-.10, -.5), (.10, -.5), (.24, -.72), (-.24, -.72)], (.80, .16, .10), 0, lp, .03)
    Pp.sheet("l3", Pp.ell(0, -.76, .10, .10, 24), (1, .88, .45), .02, lp, .03)
    ho = K.empty("front")                                    # the front of the ball: a card with a hole
    n = 80
    out, inn = [(6 * math.cos(2 * PI * i / n), 6 * math.sin(2 * PI * i / n)) for i in range(n + 1)], [(2.05 * math.cos(2 * PI * i / n), 2.05 * math.sin(2 * PI * i / n)) for i in range(n + 1)]
    for h in (0, 1):
        r = range(h * n // 2, h * n // 2 + n // 2 + 1)
        Pp.sheet("fr", [out[i] for i in r] + [inn[i] for i in r][::-1], (.12, .28, .40), -.25, ho, .06)
    bu = [K.empty("e%d" % i, (0, -.55 - .08 * i, .0)) for i in range(3)]
    for e, c, r0, r1, k in zip(bu, ((.98, .93, .80), (.98, .72, .12), (.86, .13, .08)), (2.0, 1.35, .80), (3.0, 2.0, 1.25), (15, 13, 11)):
        Pp.burst(c, r0, r1, k, 0, e, k)
    bo = K.empty("bo", (0, -.85, 0))
    Pp.bolt([(-.55, .9), (-.05, .28), (-.30, .05), (.50, -.95)], .20, (.08, .06, .10), 0, bo)
    h0 = T.w(5, 2) - T.w(5) + .30

    def anim(t, lt, u):
        q = max(0, lt - h0)
        k = math.exp(-6 * q) * (lt > h0)
        s = 1 if lt > h0 else 0
        jx = .10 * k * math.sin(q * 90)
        for M, x, sg in ((a, -.62, 1), (b, .62, -1)):
            M["root"].location = (x + jx + sg * .22 * ease(seg(q, 0, .15)), 0, -1.35 + .03 * math.sin(t * 2.4 + x) + .16 * k)
            M["root"].rotation_euler = (0, .03 * math.sin(t * 1.9 + x) + sg * .10 * s, 0)
            M["head"].rotation_euler = (0, .08 * math.sin(t * 2.2 + x) * (1 - s) - sg * .16 * s, 0)
            Pp.look(M, (sg * .8 * math.sin(t * 1.1)) * (1 - s) + sg * s, .2 * s, s, .15 + .85 * s, -1 * s, 1 if .5 < lt < .6 else 0)
            for i, (ar, fo) in enumerate(M["arms"]):
                g = (1, -1)[i]
                up = ease(seg(q, 0, .12))
                ar.rotation_euler = (0, -g * (.10 + 1.0 * up), 0)
                fo.rotation_euler = (0, -g * (.35 + 1.9 * up) + .05 * math.sin(t * 20) * s, 0)
        lp.rotation_euler = (0, .10 * math.sin(t * 2) + .7 * k * math.sin(q * 14), 0)
        for i, e in enumerate(bu):
            x = ease(seg(q, .02 * i, .02 * i + .09)) * (1 - ease(seg(q, .42 + .03 * i, .60 + .03 * i)))
            e.scale = (max(.001, x * (1 + .06 * math.sin(q * 40 + i))),) * 3
            e.rotation_euler = (0, .4 * q * (-1) ** i, 0)
        x = ease(seg(q, .04, .10)) * (1 - ease(seg(q, .40, .55)))
        bo.scale = (max(.001, 1.2 * x),) * 3
        cam((lerp(-.9, .5, ease(u)) + jx, lerp(-9.0, -7.4, u), lerp(.4, -.1, u)), (jx, 0, -.12), 44, roll=.03 * math.sin(lt * 1.3) + .06 * k * math.sin(q * 70))
    return anim


def s_popcorn(S, T):
    """Burghi has made himself comfortable."""
    c = C.cabin()
    dark(c, 30)
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (.0, -.35, .02), (0, 0, .15), (1.,) * 3
    K.light("AREA", (-.9, -1.9, 2.0), 26, (1, .80, .55), .8, (0, -.4, 1.1))
    K.light("AREA", (1.2, -1.3, 1.0), 14, (.35, .6, 1), .6, (0, -.4, 1.1))
    fl = K.light("AREA", (0, -2.0, 1.2), 9, (.9, .95, 1), .5, (0, -.3, 1.1))
    G = K.empty("tub")
    for k in range(24):                                       # striped tub
        a0, a1 = 2 * PI * k / 24, 2 * PI * (k + 1) / 24
        K.mesh("tb", [(.105 * math.cos(a0), .105 * math.sin(a0), -.13), (.105 * math.cos(a1), .105 * math.sin(a1), -.13), (.15 * math.cos(a1), .15 * math.sin(a1), .13), (.15 * math.cos(a0), .15 * math.sin(a0), .13)], [(0, 1, 2, 3)],
               K.pbr("tbm%d" % (k % 2), ((.88, .06, .05), (.96, .93, .86))[k // 2 % 2], .6), G, smooth=False)
    pm = K.pbr("pop", (1, .90, .62), .7, sss=.3, bump=.3, bscale=30)
    rnd = random.Random(2)

    def corn(par, loc, s):
        E = K.empty("pc", loc, par)
        for j in range(4):
            K.prim("uv_sphere", "pc", pm, E, loc=[rnd.uniform(-.6, .6) * s for _ in range(3)], scale=(s * rnd.uniform(.6, .85),) * 3, segments=14, ring_count=10)
        return E
    for i in range(46):
        a, r = rnd.uniform(0, 2 * PI), .135 * rnd.random() ** .5
        corn(G, (r * math.cos(a), r * math.sin(a), .13 + .045 * (1 - r / .14) + rnd.uniform(0, .02)), .020)
    fly = [(corn(None, (0, 0, 0), .020), i * .23 + .25, rnd.uniform(-.12, .12)) for i in range(9)]

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 30
        fl.data.energy = 9 + 4 * math.sin(t * 11) * math.sin(t * 7)
        C.act(t, T.amp(t, "B"), look=(-.1, .1), wide=.55, brow=-.7, yaw=.06 * math.sin(t * 2), nod=-.03, arms=(1.55, 2.0 + .45 * math.sin(t * 9)), blink=lt - 1.3)
        G.location, G.rotation_euler = (-.06, -.86, .74 + .008 * math.sin(t * 9)), (.12, .06 * math.sin(t * 4), 0)
        for E, d, x in fly:                                   # each one is thrown up and lands in the mouth
            q = ((lt - d) % 2.1) / .42
            E.scale = (1 if 0 < q < 1 and lt > d else .001,) * 3
            q = min(1, max(0, q))
            E.location = (lerp(.10 + x, 0, q), lerp(-.84, -.62, q), lerp(.95, 1.10, q) + .9 * q * (1 - q))
            E.rotation_euler = (q * 9, q * 7, 0)
        cam((lerp(.55, -.15, ease(u)), lerp(-2.15, -1.95, u), lerp(1.00, 1.18, u)), (0, -.42, 1.06), 26, roll=.05 - .08 * u)
    return anim


def s_pane(S, T):
    """Thick glass, very close. A white line starts in the middle and runs."""
    K.world((.006, .016, .05), 1)
    stl = K.pbr("sr", (.42, .46, .52), .22, 1., bump=.04, bscale=20)
    gls = K.pbr("gls", (.08, .30, .42), .03, coat=1., alpha=.45)
    K.prim("torus", "rm", stl, None, rot=(PI / 2, 0, 0), major_radius=1.62, minor_radius=.34, major_segments=128, minor_segments=32)
    hull = K.pbr("hu", (.80, .78, .70), .5, coat=.3, bump=.05, bscale=4)
    K.prim("torus", "hu", hull, None, loc=(0, .25, 0), rot=(PI / 2, 0, 0), major_radius=3.4, minor_radius=1.6, major_segments=128, minor_segments=32).scale = (1, 1, .16)
    for k in range(12):
        a = k * PI / 6
        K.prim("cylinder", "bt", stl, None, loc=(1.62 * math.cos(a), -.33, 1.62 * math.sin(a)), rot=(PI / 2, 0, 0), radius=.10, depth=.12, vertices=6, bevel=.01)
    K.prim("cylinder", "gl", gls, None, rot=(PI / 2, 0, 0), radius=1.36, depth=.20, vertices=128, bevel=.03)
    ck = K.pbr("ck", (.92, .98, 1), .25, coat=.8, emit=(.7, .93, 1), es=1.3)
    rnd = random.Random(12)
    cr = []

    def grow(p, a, L, w, t0, depth):
        """A crack: jagged pieces that appear one after the other, with branches."""
        for j in range(int(L / .13)):
            a2 = a + rnd.uniform(-.55, .55)
            q = (p[0] + .13 * math.cos(a2), p[1] + .13 * math.sin(a2))
            if math.hypot(*q) > 1.33:
                break
            d = Vector((q[0] - p[0], 0, q[1] - p[1]))
            o = K.mesh("ck", [(p[0] - w * math.sin(a2), -.115, p[1] + w * math.cos(a2)), (p[0] + w * math.sin(a2), -.115, p[1] - w * math.cos(a2)), (q[0] + w * .8 * math.sin(a2), -.115, q[1] - w * .8 * math.cos(a2)), (q[0] - w * .8 * math.sin(a2), -.115, q[1] + w * .8 * math.cos(a2)),
                              (p[0] + .04, .09, p[1] + .03), (q[0] + .04, .09, q[1] + .03)], [(0, 1, 2, 3), (0, 3, 5, 4)], ck, smooth=False)
            cr.append((o, t0 + j * .018))
            if depth and rnd.random() < .42:
                grow(q, a2 + rnd.choice((-1, 1)) * rnd.uniform(.6, 1.1), L * .45, w * .6, t0 + j * .018 + .03, depth - 1)
            p, w = q, w * .92
    i0 = T.w(7, 2) - T.w(7) + .30
    c0 = (-.18, .12)
    for k in range(3):
        grow(c0, 2.1 + k * 2.2, .55, .010, .55 + .05 * k, 1)
    for k in range(6):
        grow(c0, .4 + k * 1.05, 1.7, .018, i0 + .04 + .015 * k, 2)
    st = specks(80, ((-1.3, 1.3), (-1.6, -.6), (-1.2, 1.2)), 5, ((.7, .95, 1),), (.02, .05), 1.2)
    chips = [(K.prim("ico_sphere", "cp", ck, None, scale=(rnd.uniform(.008, .022),) * 3, subdivisions=1), rnd.uniform(0, 2 * PI), rnd.uniform(.3, 1.3), rnd.uniform(.4, 1.4)) for _ in range(60)]
    K.light("AREA", (-3, -4, 3.5), 210, (.9, .96, 1), 1.4, (0, 0, 0))
    K.light("AREA", (3, -3, -2), 90, (.2, .55, 1), 1.4, (0, 0, 0))
    bk = K.light("AREA", (0, 3, 0), 160, (1, .62, .28), 1.6, (0, 0, 0))

    def anim(t, lt, u):
        for o, p, ph, v in st:
            o.location = p + Vector((.08 * math.sin(t * v + ph), 0, .10 * lt * v))
        for o, a in cr:
            o.hide_render = lt < a
        q = max(0, lt - i0)
        k = math.exp(-7 * q) * (lt > i0)
        for o, a, v, y in chips:
            o.hide_render = q <= 0
            r = v * (1 - math.exp(-3.5 * q))
            o.location = (c0[0] + r * math.cos(a), -.2 - y * (1 - math.exp(-3 * q)), c0[1] + r * math.sin(a) - .10 * q)
        bk.data.energy = 160 + 500 * k
        cam((lerp(-1.1, .35, ease(u)) + .04 * k * math.sin(q * 90), lerp(-4.4, -2.7, ease(seg(lt, 0, i0 + .3))), lerp(.7, .1, u)), (lerp(-.1, 0, u), 0, lerp(.05, .02, u)), 32, roll=.07 - .10 * u + .02 * k * math.sin(q * 70))
        return {"depth": 9400}
    return anim


def paper_sea(z_top=1.2, seed=0, n=5):
    """Backdrop: bands of paper water from light to nearly black."""
    for i in range(n):
        Pp.sheet("bd", Pp.waves(-10, 10, z_top - 2.0 * i, .16, 1.0 + .15 * i, 2.6, i), SEA[i + 1], 3.0 - .22 * i, None, .03)


def s_rocket(S, T):
    """What Burghi would do: straight up, through the surface, and as far as the sun."""
    Pp.stage(power=950)
    Pp.sheet("sky", [(-12, .5), (12, .5), (12, 16), (-12, 16)], (.96, .72, .36), 4.0)
    SU = K.empty("sun", (2.7, 3.7, 7.2))
    rb = Pp.burst((.98, .88, .62), 1.3, 1.9, 20, .1, SU)
    Pp.sheet("sun", Pp.ell(0, 0, 1.1, 1.1, 60), (.92, .32, .12), 0, SU)
    cl = []
    for x, z, s, y in ((-3, 4.2, 1.1, 3.0), (3.4, 4.6, .9, 2.8), (-2.2, 7.6, .9, 2.9), (0.2, 6.0, .6, 3.2)):
        cl.append((Pp.sheet("cl", Pp.ell(-.5 * s, 0, .55 * s, .30 * s, 30, 0, PI) + [(-1.05 * s, -.02), (.95 * s, -.02)] + Pp.ell(.45 * s, 0, .5 * s, .42 * s, 24, 0, PI), (.98, .95, .88), y), x, z))
    wv = [(Pp.sheet("wv", Pp.waves(-12, 12, 1.2 - .45 * i, .26, 1.1, 5), SEA[i], 2.0 - .5 * i, None, .03), i) for i in range(4)]
    TR, ball = Pp.trieste(.9, .8)
    ms = []
    for i, (x, hat, col) in enumerate(((-.42, "cap", (.12, .22, .38)), (.42, "beanie", (.30, .34, .20)))):
        M = Pp.man(1.05 + .05 * i, .62, col, hat, TR)
        M["root"].location = (x, 0, .72)
        ms.append((M, i))
    fl = [K.empty("f%d" % i, (0, 0, -1.25), TR) for i in range(3)]
    for e, c, s in zip(fl, ((.86, .13, .08), (.98, .55, .08), (1, .90, .50)), (1, .7, .42)):
        Pp.sheet("fl", [(-.34 * s, 0), (-.42 * s, -.6 * s), (-.20 * s, -.45 * s), (-.12 * s, -1.25 * s), (.05 * s, -.55 * s), (.2 * s, -1.0 * s), (.24 * s, -.45 * s), (.42 * s, -.7 * s), (.34 * s, 0)], c, 1.0 - .06 * (1 - s) * 3, e, .03)
    rnd = random.Random(1)
    dr = [(Pp.sheet("dr", [(0, .12), (.07, -.02), (.05, -.09), (0, -.11), (-.05, -.09), (-.07, -.02)], SEA[rnd.randrange(3)], 0, None, .02), rnd.uniform(-1.4, 1.4), rnd.uniform(1.5, 4.8), rnd.uniform(.1, 1.2), rnd.uniform(.7, 1.6)) for _ in range(46)]
    h0 = .60

    def anim(t, lt, u):
        for o, i in wv:
            o.location = (.3 * math.sin(t * 1.6 + i * 1.7), 0, .06 * math.sin(t * 2.3 + i) - (.3 * math.exp(-3 * abs(lt - h0))))
        q = lt - h0
        z = -2.2 + 3.4 * ease(seg(lt, 0, h0)) if q < 0 else 1.2 + 5.2 * (1 - math.exp(-1.5 * q))
        TR.location = (.05 * math.sin(t * 9), 0, z)
        TR.rotation_euler = (0, .06 * math.sin(t * 6), 0)
        for i, e in enumerate(fl):
            e.scale = (1 + .10 * math.sin(t * 31 + i), 1, 1 + .28 * math.sin(t * 37 + i * 2))
        for M, i in ms:
            Pp.look(M, .3, .5, .4, .9, 0)
            M["head"].rotation_euler = (0, .15 * math.sin(t * 9 + i), 0)
            for j, (ar, fo) in enumerate(M["arms"]):
                g = (1, -1)[j]
                ar.rotation_euler = (0, -g * 2.5 + .25 * math.sin(t * 12 + i + j), 0)
                fo.rotation_euler = (0, -g * .3, 0)
        for o, vx, vz, y, s in dr:
            x = max(0, q)
            o.hide_render = q <= 0
            o.location = (vx * x * 1.3, y, 1.2 + vz * x - 2.8 * x * x)
            o.scale = (s,) * 3
        for o, x, zz in cl:
            o.location = (x - .1 * lt, 0, zz)
        SU.rotation_euler = (0, 0, 0)
        rb.rotation_euler = (0, .25 * t, 0)
        e = ease(seg(lt, .25, 2.2))
        cam((lerp(-1.5, .8, ease(u)), lerp(-8.2, -10.5, u), lerp(.6, 5.0, e)), (0, 1, lerp(.7, 5.6, e)), 37, roll=.06 - .10 * u)
    return anim


def s_down(S, T):
    """What they did: down."""
    Pp.stage(power=800)
    Pp.sheet("bk", [(-12, -30), (12, -30), (12, 6), (-12, 6)], (.03, .05, .13), 5.0)
    rnd = random.Random(7)
    ly = []
    for i in range(22):                                       # cliffs of the trench rush past, left and right
        s = (-1, 1)[i % 2]
        z = 3 - 1.25 * i
        y = rnd.uniform(-.6, 2.8)
        g = lerp(1.5, 3.2, (y + .6) / 3.4)
        k = i / 21
        col = tuple(lerp(a, b, k) for a, b in zip((.50, .30, .18), (.12, .07, .14)))
        pts = [(s * 12, z + 1.3)] + [(s * (g + 1.4 * abs(math.sin(q * 2.1 + i)) + rnd.uniform(-.15, .15)), z + 1.3 - 2.6 * q / 8) for q in range(9)] + [(s * 12, z - 1.3)]
        Pp.sheet("cf", pts, col, y, None, .05)
    for i in range(7):
        Pp.sheet("sq", Pp.waves(-12, 12, 4 - 4.2 * i, .2, 1.2, 4.4), SEA[min(6, i)], 3.6 + .1 * i, None, .03)
    TR, ball = Pp.trieste(.6, .85)
    ck = Pp.bolt([(-.02, .24), (-.12, .10), (-.03, .06), (-.14, -.12)], .035, (.98, .96, .92), .42, ball)
    bub = [(Pp.sheet("bb", Pp.ell(0, 0, r, r, 20), (.70, .86, .88), 0, None, .02), rnd.uniform(-1.6, 1.6), rnd.uniform(0, 6), rnd.uniform(-.2, 1.4)) for r in [rnd.uniform(.03, .10) for _ in range(40)]]

    def anim(t, lt, u):
        z = 1.5 - 17 * (u ** 1.35)
        TR.location = (.10 * math.sin(t * 2.6), 0, z)
        TR.rotation_euler = (0, .06 * math.sin(t * 2.6) + .05, 0)
        for o, x, ph, y in bub:
            q = (ph + 3.2 * lt) % 6
            o.location = (x, y, z + .4 + q)
        cam((lerp(1.7, -1.2, ease(u)), lerp(-7.0, -8.4, u), z + lerp(2.2, -.3, u)), (0, .6, z + lerp(-.3, .1, u)), 37, roll=-.08 + .14 * u)
        return {"depth": int(lerp(9400, 10900, u))}
    return anim


def s_screw(S, T):
    """He unscrews the screw from his own head and holds it out to us: who needs it more?"""
    c = C.cabin()
    dark(c, 62)
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (0, -.35, .0), (0, 0, 0), (1.,) * 3
    z = C.ziad((.82, .25, 0), -.75)
    K.light("AREA", (-.9, -1.9, 2.2), 32, (1, .88, .70), .8, (0, -.4, 1.2))
    K.light("AREA", (1.3, -1.3, 1.1), 13, (.3, .65, 1), .6, (0, -.4, 1.2))
    H = bpy.data.objects["b_head"]
    P = K.empty("sc", (0, 0, 0))
    for o in list(H.children):
        if o.name.startswith(("screw", "shaft", "slot")):
            o.parent = P
            o.location = (0, 0, o.location.z - .50)
    br = [m for m in bpy.data.materials if m.name.startswith("b_br")][0]
    th = []
    for i in range(60):
        a = i * PI / 6
        th.append((.040 * math.cos(a), .040 * math.sin(a), -.05 - .15 * i / 59))
    K.tube("thr", th, .009, br, P)
    K.prim("cone", "tip", br, P, loc=(0, 0, -.14), rot=(PI, 0, 0), radius1=.036, radius2=.016, depth=.18, vertices=32)
    K.prim("cylinder", "hole", K.pbr("hl", (.01, .01, .01), .8), H, loc=(0, 0, .462), radius=.045, depth=.02, vertices=32)
    u0 = T.w(10, 3) - T.w(10) + .1
    p0 = T.w(10, 5) - T.w(10) + .15

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 62
        k = ease(seg(lt, u0 - .3, u0 + .1))
        tw = seg(lt, u0, u0 + .75)
        o_ = ease(seg(lt, u0 + .75, p0 - .15))
        C.act(t, T.amp(t, "B"), look=(.0, lerp(lerp(.1, .9, k), .05, o_)), wide=.1 + .3 * o_, brow=lerp(.4, -.2, k) if lt < p0 else .5, yaw=.05 * math.sin(t * 2), tilt=.14 * ease(seg(lt, p0 + .2, p0 + .5)), arms=(.35, lerp(.35, 3.0, k) if o_ == 0 else lerp(3.0, 1.75, o_)), blink=lt - .8 if lt < 2 else lt - 3.6)
        bpy.context.view_layer.update()
        top = H.matrix_world @ Vector((0, 0, .50 + .19 * tw))
        g = grip(.12) + Vector((0, -.04, .10))
        P.location = top.lerp(g, o_)
        P.rotation_euler = (lerp(0, .55, o_), .25 * o_ * math.sin(t * 3), 22 * tw + 1.5 * o_)
        hands(z, HANG, ((.10, -.24, 1.24, .1, 2.0), (-.10, -.26, 1.20, .1, 2.0)), 1)
        K.face(z, brows=lerp(.1, .8, o_), lids=.1, yaw=-.20, pitch=.10, blink=lt - 2.7)
        e = ease(seg(lt, u0 + .5, p0 + .3))
        cam((lerp(-.50, .22, ease(u)), lerp(-2.05, -1.62, e), lerp(1.55, 1.12, e)), (lerp(.05, .10, e), -.45, lerp(1.32, 1.14, e)), lerp(26, 27, e), roll=.05 - .08 * u)
    return anim


def s_land(S, T):
    """Paper mud puffs up. The bottom of the world, 1960."""
    Pp.stage(power=750)
    Pp.sheet("bk", [(-9, -4), (9, -4), (9, 6), (-9, 6)], (.04, .07, .17), 4.5)
    for i in range(5):
        rnd = random.Random(i + 3)
        for s in (-1, 1):
            g = 2.0 + .55 * i
            Pp.sheet("wl", [(s * 9, 5), (s * (g + 1.8), 5)] + [(s * (g + 1.5 * (1 - q / 8) + rnd.uniform(-.14, .14)), 5 - 7 * q / 8) for q in range(9)] + [(s * 9, -2.5)], ((.36, .22, .20), (.28, .16, .18), (.20, .11, .16), (.14, .08, .15), (.09, .06, .14))[i], .8 + .65 * i, None, .04)
    for i in range(4):
        rnd = random.Random(i + 20)
        Pp.sheet("fl", [(-9 + 18 * k / 40, -1.45 - .22 * i + .10 * math.sin(k * .7 + i * 2) + rnd.uniform(-.02, .02)) for k in range(41)] + [(9, -4), (-9, -4)], ((.70, .55, .38), (.80, .64, .45), (.88, .73, .53), (.94, .82, .62))[i], 1.3 - .55 * i, None, .04)
    TR, ball = Pp.trieste(.85, .95)
    pf = []
    rnd = random.Random(2)
    for i in range(20):
        r = rnd.uniform(.16, .42)
        pf.append((Pp.sheet("pf", Pp.ell(0, 0, r, r * .8, 26), ((.88, .76, .56), (.94, .85, .68), (.80, .66, .47))[i % 3], 0, None, .03), rnd.uniform(-1, 1), rnd.uniform(.3, 1.), .15 + .05 * i))
    h0 = .95
    cone = Pp.sheet("lc", [(-.12, 0), (-1.8, -1.0), (-.5, -1.35)], (1., .86, .45), .74)

    def anim(t, lt, u):
        q = max(0, lt - h0)
        z = lerp(3.6, -.30, ease(seg(lt, 0, h0)) ** .9) + .12 * math.exp(-5 * q) * math.sin(q * 16)
        TR.location = (.05 * math.sin(t * 2), 0, z)
        TR.rotation_euler = (0, .05 * math.sin(t * 2.4) * math.exp(-q), 0)
        cone.location = (TR.location.x, 0, z - .80)
        for o, x, v, y in pf:
            k = 1 - math.exp(-3 * q)
            o.hide_render = q <= 0
            o.location = (x * (.3 + 2.4 * k), y * .5, -1.75 + 1.05 * v * k - .12 * q)
            s = .3 + 1.1 * k
            o.scale = (s, 1, s)
            o.rotation_euler = (0, x * q, 0)
        cam((lerp(-1.3, .5, ease(u)), lerp(-8.6, -7.0, u), lerp(1.0, -.3, u)), (0, 1, lerp(.5, -.4, ease(seg(lt, 0, h0)))), 30, roll=.05 - .07 * u)
        return {"depth": 10900}
    return anim


def s_shake(S, T):
    """The deepest handshake there is."""
    Pp.stage(key=(-3, -6, 5), power=720)
    Pp.sheet("bk", [(-7, -5), (7, -5), (7, 5), (-7, 5)], (.90, .72, .42), 2.4)
    B = K.empty("sb", (0, 2.2, .1))
    Pp.burst((.96, .84, .58), 1.6, 5.0, 16, 0, B, 5)
    Pp.burst((.93, .52, .16), 1.2, 1.75, 16, -.15, B, 6)
    A_ = []
    for s, col, hat in ((-1, (.12, .22, .38), "cap"), (1, (.30, .34, .20), "beanie")):
        M = Pp.man(.7 if s < 0 else .72, 1.35, col, hat)
        A_.append((M, s))
    ar = []
    for s, col in ((-1, (.12, .22, .38)), (1, (.30, .34, .20))):      # the big hands in front
        E = K.empty("ha", (0, 0, 0))
        skin = (.86, .60, .42) if s < 0 else (.80, .53, .36)
        y = -.55 if s < 0 else -.70
        Pp.sheet("sl", [(s * 3.6, -.10), (s * .92, .06), (s * .86, -.44), (s * 3.4, -.95)], col, y, E, .05)
        Pp.sheet("cu", [(s * 1.00, .10), (s * .82, .12), (s * .76, -.48), (s * .95, -.50)], (.95, .92, .84), y - .04, E, .04)
        Pp.sheet("pm", Pp.rrect(s * .46, -.17, .42, .25, .14), skin, y - .02, E, .04)
        if s > 0:                                             # fingers of the front hand close round the other one
            for k in range(4):
                Pp.sheet("fg", Pp.rrect(-.06 + .03 * k, .0 - .12 * k, .22, .055, .05), tuple(c * (1 - .04 * k) for c in skin), y - .06 - .012 * k, E, .03)
        else:
            Pp.sheet("th", Pp.rrect(-.10, .10, .26, .07, .06), skin, y - .28, E, .04)
        ar.append((E, s))

    def anim(t, lt, u):
        k = ease(seg(lt, .0, .30))
        sh = .12 * math.sin(max(0, lt - .3) * 13) * math.exp(-.9 * max(0, lt - .3)) * (lt > .3)
        for E, s in ar:
            E.location = (s * 2.2 * (1 - k), 0, -.55 + sh)
            E.rotation_euler = (0, .10 * s * sh * 4, 0)
        for M, s in A_:
            M["root"].location = (s * 1.35, 0, -.95 + .06 * sh + .02 * math.sin(t * 2 + s))
            M["root"].rotation_euler = (0, -s * .05, 0)
            M["head"].rotation_euler = (0, .06 * math.sin(t * 3 + s) - s * .06, 0)
            Pp.look(M, -s * 1., -.2, .1, .8, .0, 1 if .9 + .3 * s < lt < 1.0 + .3 * s else 0)
            for j, (a, f) in enumerate(M["arms"]):
                g = (1, -1)[j]
                a.rotation_euler = (0, -g * .12, 0)
                f.rotation_euler = (0, 0, 0)
        B.rotation_euler = (0, .18 * t, 0)
        cam((lerp(-.8, .6, ease(u)), lerp(-8.4, -7.0, u), lerp(-.3, .25, u)), (0, 0, lerp(-.25, -.05, u)), 37, roll=-.04 + .07 * u)
    return anim


def s_home(S, T):
    """The surface, evening sun, two caps in the air."""
    Pp.stage(key=(5, -6, 5), power=950)
    Pp.sheet("sky", [(-10, -1), (10, -1), (10, 9), (-10, 9)], (.92, .48, .30), 4.4)
    for i, (r, c) in enumerate(((3.4, (.95, .60, .32)), (2.6, (.97, .72, .38)), (1.8, (.99, .86, .52)))):
        Pp.sheet("hs", Pp.ell(-1.2, 1.0, r, r, 70), c, 4.2 - .12 * i, None, .03)
    gl = []
    for i in range(6):
        g = Pp.sheet("gu", [(-.34, .10), (-.16, .16), (0, .0), (.16, .16), (.34, .10), (.14, .06), (0, -.07), (-.14, .06)], (.98, .95, .90), 2.6 - .1 * i, None, .02)
        gl.append((g, -4 + 1.7 * i, 2.6 + .5 * math.sin(i * 2.3), i * 1.1))
    wv = [(Pp.sheet("wv", Pp.waves(-11, 11, .55 - .42 * i, .24, 1.0 + .1 * i, 4), ((.62, .30, .30), (.36, .24, .36), (.18, .22, .38), (.10, .17, .32))[i], 2.5 - .75 * i, None, .03), i) for i in range(4)]
    TR, ball = Pp.trieste(1.35, .95)
    ms = []
    caps = []
    for i, (x, hat, col) in enumerate(((-.42, "cap", (.12, .22, .38)), (.44, "beanie", (.30, .34, .20)))):
        M = Pp.man(1.55 + .05 * i, .78, col, hat, TR)
        M["root"].location = (x, 0, .74)
        ms.append((M, i))
        E = K.empty("fly%d" % i, (0, 0, 0), M["head"])       # the hats come off
        for o in list(M["head"].children):
            if o.name[:2] in ("c1", "c2", "c3", "c4", "c5", "c6"):
                o.parent = E
        caps.append((E, i))
    dk = (.10, .07, .06)
    for M, i in ms:
        Pp.sheet("hr", Pp.ell(0, .40, .215, .12, 30, 0, PI), dk, 1.45 + .05 * i, M["head"], .03)

    def anim(t, lt, u):
        for o, i in wv:
            o.location = (.25 * math.sin(t * 1.4 + i * 1.7), 0, .05 * math.sin(t * 2.0 + i))
        TR.location = (0, 0, .75 + .08 * math.sin(t * 2.0))
        TR.rotation_euler = (0, .045 * math.sin(t * 1.7), 0)
        for g, x, z, ph in gl:
            g.location = (x + .55 * lt, 0, z + .10 * math.sin(t * 2 + ph))
            g.scale = (1, 1, 1 + .7 * math.sin(t * 9 + ph))
        for M, i in ms:
            Pp.look(M, .2, .7, .2, 1., 0)
            M["head"].rotation_euler = (0, .10 * math.sin(t * 5 + i), 0)
            for j, (a, f) in enumerate(M["arms"]):
                g = (1, -1)[j]
                a.rotation_euler = (0, -g * 2.6 + .18 * math.sin(t * 10 + i + j), 0)
                f.rotation_euler = (0, -g * .25, 0)
        for E, i in caps:
            q = max(0, lt - .20 - .12 * i)
            E.location = ((-1, 1)[i] * .5 * q, 0, max(0, 3.2 * q - 1.6 * q * q) + .02)
            E.rotation_euler = (0, 5 * q * (-1) ** i, 0)
        cam((lerp(1.2, -.5, ease(u)), lerp(-7.2, -8.6, u), lerp(1.3, 2.0, u)), (0, 1, lerp(1.35, 1.75, u)), 39, roll=-.05 + .07 * u)
        return {"fade": ease(seg(t, T.dur - .12, T.dur))}
    return anim


TITLE = None
SOURCES = [(4, 5, "IEEE Spectrum"), (7, 7, "IEEE Spectrum"), (9, 9, "IEEE Spectrum"), (11, 11, "IEEE Spectrum")]


# ---------- sound ----------
def music_moves(T):
    return [("cut", 0, T.w(2)), ("cut", T.w(3) - .2, T.we(3) + .1), ("lift", T.w(4) - .3, T.we(4)), ("cut", T.w(5, 2), T.w(6)), ("cut", T.w(7, 2), T.w(8) - .3), ("lift", T.w(8), T.we(8)), ("cut", T.w(10) - .2, T.we(10) + .2), ("lift", T.w(11), T.dur)]


def sfx(T):
    out = [("boom", BANG, 6), ("clang", BANG, 0), ("thud", BANG + .03, 7), ("ding", T.w(0) - .1, -5), ("ding", T.w(0) + .25, -7), ("clang", T.w(1) - .2, -8), ("riser", T.w(2, 5), -10), ("whoosh", T.w(4) - .3, -6),
           ("boom", T.w(5, 2) - .05, 3), ("clang", T.w(5, 2) - .05, -2), ("clang", T.w(7) + .28, -16), ("clang", T.w(7, 2), -3), ("bubble", T.w(8) + .2, 2), ("whoosh", T.w(8) + .25, -3), ("whoosh", T.w(9) - .2, -4),
           ("boing", T.w(10, 5), -9), ("thud", T.w(11) + .65, 3), ("ding", T.w(11, 3) + .1, -8), ("ding", T.w(11, 5), -8)]
    return out
