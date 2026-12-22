"""FS-M001 «من على الباب؟», scene 3: the first suspect, the carpenter (a sperm whale and its clicks).

Lines (position: speaker): 0 B, 1 Z | 2 B the carpenter has an eye | 3 Z | 4 B, 5 Z | 6 B | 7 Z loudest | 8 B | 9 Z the dark | 10 Z echo, 11 Z |
12 B | 13 Z sailors | 14 B, 15 Z it goes up | 16 B | 17 Z case closed | knock | 18 B.
"""
import math
import os
import random

try:
    import bpy
    import cast as C
    import kit as K
    import m001_knock as A
    import m002_button as B2
    import numpy as np
    import sea
    from mathutils import Euler, Matrix, Vector
    from m001_knock import GLASS, GUARD, HANG, INK, UP, cam, hands, live, pair
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_loud", "s_robosquid")


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_rattle)), dict(t0=w(2) - .3, f=live(s_eye)), dict(t0=w(3) - .3, f=live(s_blue)), dict(t0=w(4) - .25, f=live(s_peep)),
            dict(t0=w(6) - .15, f=live(s_robosquid)), dict(t0=w(7) - .2, f=live(s_loud)), dict(t0=w(8) - .3, f=live(s_why)), dict(t0=w(9) - .12, f=live(s_dark)),
            dict(t0=w(10) - .25, f=live(s_echo)), dict(t0=w(12) - .35, f=live(s_dinner_talk)), dict(t0=w(13) - .25, f=live(s_sonar)), dict(t0=w(14) - .4, f=live(s_rise)),
            dict(t0=w(16) - .25, f=live(s_wiser)), dict(t0=w(17) - .25, f=live(s_case)), dict(t0=w(18) - .45, f=live(s_strike))]


def click(t, rate=4.2):
    """The carpenter's hammer: a sharp hit `rate` times a second. Returns 1 at the hit, fading fast."""
    q = (t * rate) % 1
    return math.exp(-9 * q)


def s_rattle(S, T):
    """A shelf of small things jumps with every click: a tea glass, a jar of bolts, a rubber duck."""
    c = C.cabin()
    z, b = pair(c, .42, -.40, zy=.15, by=.05)
    K.light("AREA", (-.8, -1.6, 2.5), 15, (1, .85, .65), .8, (0, -.8, 1.3))
    wood = K.pbr("sh_w", (.45, .17, .05), .4, bump=.2, bscale=7, coat=.5)
    brass = K.pbr("sh_b", (.9, .55, .16), .22, 1.)
    K.prim("cube", "shelf", wood, None, loc=(0, -1.12, 1.12), scale=(1.3, .17, .025), bevel=.012, size=2)
    K.tube("sh_r", [(-1.3, -1.28, 1.17), (1.3, -1.28, 1.17)], .012, brass)
    G = K.empty("tea", (-.50, -1.12, 1.147))
    K.prim("cylinder", "t1", K.pbr("gl", (.95, .98, 1), .03, coat=1., alpha=.22), G, loc=(0, 0, .085), radius=.062, depth=.17, vertices=48, bevel=.006)
    K.prim("cylinder", "t2", K.pbr("tea", (.62, .10, .01), .05, coat=1.), G, loc=(0, 0, .068), radius=.055, depth=.115, vertices=48)
    K.tube("t3", [(.01, 0, .02), (.05, .0, .17), (.085, 0, .27)], .007, brass, G)
    K.prim("cylinder", "t4", K.pbr("sau", (.9, .9, .88), .2, coat=.8), G, loc=(0, 0, .0), radius=.105, depth=.012, vertices=48, bevel=.004)
    J = K.empty("jar", (.02, -1.12, 1.147))
    rnd = random.Random(4)
    K.prim("cylinder", "j1", K.pbr("gl2", (.8, .95, 1), .03, coat=1., alpha=.16), J, loc=(0, 0, .10), radius=.085, depth=.20, vertices=48, bevel=.02)
    K.prim("cylinder", "j2", K.pbr("lid", (.05, .45, .50), .3, coat=.7), J, loc=(0, 0, .21), radius=.09, depth=.035, vertices=48, bevel=.008)
    bolts = []
    for i in range(34):
        a, r = rnd.uniform(0, 6.3), .055 * math.sqrt(rnd.random())
        o = K.prim("cylinder", "bo", brass if i % 3 else K.pbr("stl", (.6, .62, .65), .25, 1.), J, loc=(r * math.cos(a), r * math.sin(a), .02 + .10 * rnd.random()), rot=(rnd.uniform(0, 3), rnd.uniform(0, 3), 0), radius=.013, depth=.05, vertices=6)
        bolts.append((o, o.location.copy(), rnd.uniform(.3, 1)))
    D = K.empty("duck", (.52, -1.12, 1.147))
    ye, og = K.pbr("dk", (1, .62, .0), .25, coat=.8, sss=.2), K.pbr("dko", (1, .16, .0), .3, coat=.6)
    K.prim("uv_sphere", "d1", ye, D, loc=(0, 0, .065), scale=(.10, .08, .068), segments=48, ring_count=32)
    K.prim("uv_sphere", "d2", ye, D, loc=(-.055, 0, .155), scale=(.062, .06, .06), segments=48, ring_count=32)
    K.prim("uv_sphere", "d3", og, D, loc=(-.118, 0, .147), scale=(.032, .034, .012), segments=32, ring_count=16)
    K.prim("cone", "d4", ye, D, loc=(.095, 0, .09), rot=(0, 1.0, 0), radius1=.035, radius2=.005, depth=.07, vertices=32)
    for s in (-1, 1):
        K.prim("uv_sphere", "d5", K.pbr("dke", (.005, .005, .01), .05, coat=1.), D, loc=(-.095, s * .038, .172), scale=(.010,) * 3, segments=16, ring_count=10)

    def anim(t, lt, u):
        C.knock(c, t, [])
        r = lerp(3.2, 5.0, u)
        k = [click(t + p, r) for p in (0, -.03, -.06)]
        for o, q, y in ((G, k[0], 1.3), (J, k[1], .9), (D, k[2], 1.8)):
            o.location.z = 1.147 + .030 * y * q * math.sin(min(1, ((t * r) % 1) * 3) * PI)
            o.rotation_euler = (.10 * q * math.sin(t * 40), .12 * q * math.sin(t * 33 + 1), o.rotation_euler.z)
        D.rotation_euler.z = .35 * lt - .3                  # the duck slowly turns to look at us
        for o, p, y in bolts:
            o.location.z = p.z + .05 * y * k[1]
        C.act(t, T.amp(t, "B"), look=(.5 * math.sin(t * 3), .5), wide=.6, brow=-.8, yaw=.3, arms=(.5, .5), shake=k[0], blink=lt - 1.6)
        hands(z, HANG, UP, .55 * ease(seg(lt, .2, .8)))
        K.face(z, brows=.8, lids=.5, jaw=T.amp(t, "Z"), yaw=-.35 + .3 * math.sin(t * 2), pitch=-.12, blink=lt - 2.3)
        e = ease(u)
        cam((lerp(-.95, .55, e), lerp(-1.75, -1.90, e), lerp(1.24, 1.34, e)), (lerp(-.42, .16, e), lerp(-1.1, -.4, e), lerp(1.24, 1.34, e)), lerp(34, 24, e))
    return anim


def s_eye(S, T):
    """From behind them: the round window is dark blue skin. Then the skin opens. It is an eye."""
    c = C.cabin()
    c["key"].data.energy = 40
    z, b = pair(c, .78, -.74, zr=PI, br=PI, zy=-.35, by=-.45)
    e = sea.big_eye(.92)
    e[0].location = (0, -3.05, 1.66)
    K.light("AREA", (.5, -2.45, 3.1), 85, (1, .85, .65), .5, (0, -3.3, 1.7))
    K.light("AREA", (-.6, -2.45, .3), 45, (.2, .7, 1), .5, (0, -3.3, 1.6))
    o0 = T.w(2, 3) - T.w(2) + .0

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 40
        q = ease(seg(lt, o0 - .5, o0 + .1))
        bl = lt - o0 - .55
        q *= 1 - (math.sin(bl / .34 * PI) if 0 < bl < .34 else 0)      # one slow wet blink
        sea.lids(e, .05 + .95 * q)
        g = ease(seg(lt, o0 + .3, o0 + .6))
        e[2].rotation_euler = (.10 * math.sin(t * 1.4) * g, 0, lerp(0, -.42, g) + .5 * ease(seg(lt, o0 + .90, o0 + 1.12)))      # looks at one, then at the other
        C.act(t, T.amp(t, "B"), wide=q, yaw=-.35, shake=q, nod=.05)
        hands(z, HANG, UP, q, q)
        K.face(z, brows=1, lids=1, yaw=.28)
        cam((.10 * math.sin(lt), lerp(1.55, .55, ease(u)), 1.72), (0, -2.4, 1.68), lerp(27, 33, ease(u)))
    return anim


def ocean(col=(.008, .07, .20), start=10, depth=60, seed=1, n=130):
    """Open deep water with drifting specks."""
    K.world(col, 1.)
    fog = K.Fog(start, depth, tuple(c * .9 for c in col), .3)
    rnd = random.Random(seed)
    m = K.pbr("speck", (.6, .9, 1), .5, emit=(.4, .85, 1), es=1.6)
    ps = []
    for i in range(n):
        o = K.prim("ico_sphere", "sp", m, None, loc=(rnd.uniform(-16, 16), rnd.uniform(-12, 14), rnd.uniform(-9, 9)), scale=(rnd.uniform(.012, .035),) * 3, subdivisions=1)
        ps.append((o, o.location.copy(), rnd.uniform(0, 6)))

    def drift(t):
        for o, p, ph in ps:
            o.location = p + Vector((.25 * math.sin(t * .6 + ph), .2 * math.cos(t * .5 + ph), .12 * t))
    return fog, drift


def s_blue(S, T):
    """How big is it? The sub is a seed next to its head."""
    fog, drift = ocean((.006, .075, .22), 14, 60)
    W = sea.whale()
    W["jaw"].rotation_euler = (.06, 0, 0)
    f = sea.bendable(W)
    sub = K.submarine()
    K.head_beams(sub, 1500, .4, 7)
    sub.rotation_euler = (0, 0, -.9)
    K.light("AREA", (-8, -9, 13), 5200, (.45, .82, 1), 8, (0, 0, 0))
    K.light("AREA", (-7, -10, -5), 1500, (1, .30, .55), 6, (0, -2, 0))
    K.light("AREA", (10, 9, 6), 2600, (.1, .9, .85), 7, (0, 0, 0))

    def anim(t, lt, u):
        drift(t)
        W["root"].location = (2.6, 4.0 - 2.2 * lt, .4)
        W["root"].rotation_euler = (0, .05 * math.sin(t), -.10)
        sea.swim_whale(f, t * 1.7, .5)
        sub.location = (-2.7, -2.4, -2.5 + .06 * math.sin(t * 2))
        e = ease(u)
        cam((lerp(-8.5, -17.5, e), lerp(-6.0, -9.0, e), lerp(-2.9, -2.2, e)), (lerp(-2.0, 1.8, e), lerp(-2.8, .4 - 2.2 * lt * .5, e), lerp(-1.5, .0, e)), 27, roll=.04)
        return {"depth": 1500}
    return anim


def s_peep(S, T):
    """They hide behind the control desk: only eyes, a bun and a brass cap come up over the edge."""
    c = C.cabin()
    c["key"].data.energy = 30
    B2.console(red=False)
    z, b = pair(c, .36, -.36, zy=-.38, by=-.42)
    K.light("AREA", (.4, -2.0, 1.9), 40, (.25, .75, 1), .9, (0, -.4, 1.1))
    b0 = T.w(5) - T.w(4) + .25

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 30
        q = ease(seg(lt, 0, .5))
        k = ease(seg(lt, b0 - .1, b0 + .3))
        b.location.z = lerp(-.55, .10, q)
        z.location.z = lerp(-1.0, -.52, ease(seg(lt, .25, .8))) - .05 * abs(math.sin(t * 3))
        C.act(t, T.amp(t, "B"), look=(.75 * (1 - k) + .2 * k, .2), wide=.7 - .5 * k, brow=lerp(-.9, -.2, k), yaw=.42, arms=(1.2, 1.2), blink=lt - 1.2, shake=.6 * (1 - k))
        hands(z, ((.26, -.34, 1.52, .1, 1.3), (-.20, -.34, 1.52, .1, 1.3)))
        K.face(z, brows=.8, lids=.5, jaw=T.amp(t, "Z"), yaw=lerp(-.1, -.45, k), pitch=-.10, blink=lt - 2.0)
        a = lerp(-.42, .30, ease(u))
        cam((1.75 * math.sin(a), -.35 - 1.55 * math.cos(a), 1.40), (.02, -.38, 1.12), 27)
    return anim


def s_robosquid(S, T):
    """What Burghi sees in his mind: himself as a squid. Then he throws the costume away."""
    K.world((.95, .10, .42), .55)
    K.Fog(60, 90, (0, 0, 0), .12)
    pk = K.pbr("rs_f", (.95, .07, .36), .5, coat=.2)
    K.prim("cube", "rs_fl", pk, None, loc=(0, 0, -.1), scale=(30, 30, .1), size=2)
    K.prim("cube", "rs_bk", pk, None, loc=(0, 7, 8), scale=(30, .1, 20), size=2)
    for i in range(18):                                     # sunrays on the wall, like a poster
        a = 2 * PI * i / 18
        o = K.prim("cone", "ray", K.pbr("rs_y%d" % i, (1, .62, .02), .5), None, loc=(5 * math.cos(a), 6.8, 1.3 + 5 * math.sin(a)), rot=(0, -a - PI / 2, 0), scale=(1, .02, 1), radius1=.72, radius2=.0, depth=10, vertices=32)
    b = C.robot()
    q = K.pbr("rs_s", (1., .22, .04), .25, coat=.9, col2=(1, .55, .15), cscale=2.5, sss=.2)
    H = K.empty("hat", (0, 0, 0))
    rr = []
    for j in range(41):
        u = j / 40
        r = .36 * math.sin(PI * min(1, .30 + .68 * (1 - u) ** .8) * .5) * (1 - u ** 5) + .004
        rr.append([(r * math.cos(2 * PI * i / 40), r * math.sin(2 * PI * i / 40), .95 * u) for i in range(40)])
    sea.loft("hat1", rr, q, H)
    for s in (-1, 1):
        rr = [[(s * (.05 + .42 * math.sin(PI * j / 24) * (.5 + .5 * math.cos(2 * PI * i / 16))), .022 * math.sin(2 * PI * i / 16), .48 + .46 * j / 24) for i in range(16)] for j in range(25)]
        sea.loft("hat2", rr, q, H)
    arms = []
    sk = K.pbr("rs_su", (1, .85, .75), .3, coat=.6)
    X = K.empty("skirt", (0, 0, 0))
    for k in range(8):
        a = 2 * PI * k / 8 + .2
        arms.append((K.tube("sa", [(0, 0, 0)] * 7, .075, q, X, (1.2, 1.1, 1, .85, .65, .4, .1)), a, k * 1.7))
    K.light("AREA", (-2.2, -3.4, 3.6), 260, (1, .95, .85), 1.6, (0, 0, .9))
    K.light("AREA", (2.6, -2.0, 1.2), 90, (.5, .8, 1), 1.2, (0, 0, .9))
    p0 = T.w(6, 3) - T.w(6) + .15

    def anim(t, lt, u):
        k = ease(seg(lt, p0 - .05, p0 + .10))
        fly = seg(lt, p0, p0 + 1.4) * 1.4
        b.location = (0, 0, .02 + .05 * abs(math.sin(lt * 7)))
        b.rotation_euler = (0, .10 * math.sin(lt * 7) * (1 - k), 0)
        C.act(t, T.amp(t, "B"), look=(.2 * math.sin(lt * 5), lerp(.4, 0, k)), wide=lerp(.6, .0, k), brow=lerp(-.8, .3, k), arms=(lerp(.3, 1.9, k), lerp(.3, 1.9, k)), blink=lt - 1.9)
        top = bpy.data.objects["b_head"].matrix_world @ Vector((0, 0, .25))
        H.location = (top.x + 1.0 * fly, top.y - .2 * fly, top.z + 3.6 * fly - 3.0 * fly * fly)
        H.rotation_euler = (0, .10 * math.sin(lt * 7 + .5) + 5 * fly, 0)
        for o, a, ph in arms:
            for q_, bp in enumerate(o.data.splines[0].bezier_points):
                r = .34 + .10 * q_ + .9 * fly * (q_ + 2) / 5
                bp.co = (r * math.cos(a) + .05 * q_ * math.sin(lt * 8 + ph - q_), r * math.sin(a) + .05 * q_ * math.cos(lt * 7 + ph - q_), .72 - .075 * q_ + .03 * q_ * math.sin(lt * 9 + ph) - 2.4 * fly * fly)
                bp.handle_left_type = bp.handle_right_type = "AUTO"
        a = -.5 + .75 * ease(u)
        r = lerp(4.6, 3.5, ease(u))
        cam((r * math.sin(a), -r * math.cos(a), lerp(.7, 1.15, u)), (.0, 0, lerp(1.25, 1.15, u)), 30, roll=.10 * math.sin(lt * 3.4))
    return anim


def s_loud(S, T):
    """The loudest animal: rings of sound burst out of its forehead, straight at us."""
    fog, drift = ocean((.05, .01, .16), 12, 45, 3)
    W = sea.whale()
    W["jaw"].rotation_euler = (.30, 0, 0)
    f = sea.bendable(W)
    K.light("AREA", (-7, -13, 9), 5200, (.35, .75, 1), 6, (0, -6, 0))
    K.light("AREA", (8, -13, -5), 3600, (1, .20, .55), 6, (0, -6, 0))
    K.light("AREA", (0, 6, 9), 2600, (1, .65, .2), 6, (0, -3, 1))
    rings = []
    for i in range(9):
        col = ((.1, .9, 1), (1, .35, .7), (1, .8, .15))[i % 3]
        m = K.pbr("rg%d" % i, col, .5, emit=col, es=2.2)
        rings.append(K.prim("torus", "rg", m, None, rot=(PI / 2, 0, 0), major_radius=1, minor_radius=.013, major_segments=128, minor_segments=10))
    p0 = T.w(7, 1) - T.w(7) + .2

    def anim(t, lt, u):
        drift(t)
        h = click(lt - p0, 3.4) if lt > p0 else 0
        W["root"].location = (0, .12 * h, 0)
        W["root"].rotation_euler = (.10, .08 * math.sin(t * 1.3), .22)
        sea.swim_whale(f, t * 2, .4)
        for i, o in enumerate(rings):
            q = (lt - p0) * 3.4 / 9 - i / 9
            on = q > 0
            q = q % 1
            o.hide_render = not on
            o.location = (1.75 + 1.1 * q * 2, -8.2 - 8.5 * q, .45 + .2 * q)
            s = .35 + 4.6 * q
            o.scale = (s, s, 1)
        sh = .09 * h
        cam((lerp(5.6, 3.6, ease(u)) + sh * math.sin(t * 90), -14.2 + 1.2 * u, lerp(-2.6, -1.0, u) + sh * math.cos(t * 77)), (.9, -7, lerp(.0, .3, u)), 24, roll=.10 - .16 * u)
        return {"depth": 1500}
    return anim


def s_why(S, T):
    """Burghi puts the question, claws over his ears, the lamp swinging above him."""
    c = C.cabin()
    z, b = pair(c, .72, -.02, zy=.55, by=-.35, zr=-.3, br=-.15)
    K.light("AREA", (-1.0, -1.6, 1.0), 30, (1, .75, .5), .8, (0, -.3, 1.1))

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["lamp"].rotation_euler = (.30 * math.sin(t * 3.1), .2 * math.sin(t * 2.6), 0)
        h = click(t, 4.4)
        C.act(t, T.amp(t, "B"), look=(.2, .6), wide=.5, brow=-.9, yaw=.15 * math.sin(t * 1.7), tilt=.14 * math.sin(t * 2.2), nod=-.10, arms=(2.5, 2.5), shake=h, blink=lt - 1.0)
        hands(z, HANG, ((.36, -.28, 1.12, .2, .6), HANG[1]), ease(seg(lt, .4, .9)))
        K.face(z, brows=.1, lids=0, yaw=-.45, pitch=.1, blink=lt - 1.5)
        cam((lerp(.95, .35, ease(u)), -1.72, lerp(.55, .78, u)), (.06, -.30, 1.22), 24, roll=-.12 + .16 * u)
    return anim


def s_dark(S, T):
    """Straight down: the whale hangs over a black hole and knocks on it."""
    fog, drift = ocean((.004, .03, .12), 16, 46, 5)
    W = sea.whale()
    f = sea.bendable(W)
    W["root"].rotation_euler = (PI / 2, 0, .4)                # nose down
    K.light("AREA", (-9, -7, 15), 5200, (.30, .78, 1), 8, (0, 0, 2))
    K.light("AREA", (9, -3, 2), 1800, (.7, .25, 1), 5, (0, 0, 0))
    sub = K.submarine()
    sub.scale = (.8,) * 3
    K.head_beams(sub, 900, .35, 6)
    rings = []
    for i in range(8):
        m = K.pbr("dg%d" % i, (.1, .8, 1), .5, emit=(.12, .8, 1), es=4)
        rings.append((K.prim("torus", "dg", m, None, major_radius=1, minor_radius=.02, major_segments=128, minor_segments=8), m))
    p0 = .35

    def anim(t, lt, u):
        drift(t)
        W["root"].location = (0, 0, 1.0 - .55 * lt)
        sea.swim_whale(f, t * 1.8, .5)
        sub.location = (4.6, -1.5, 3.4 - .2 * lt)
        sub.rotation_euler = (.35, 0, -1.2)
        for i, (o, m) in enumerate(rings):
            q = (lt - p0) * 2.6 / 8 - i / 8
            o.hide_render = q <= 0
            q = q % 1
            o.location = (0, 0, -7.6 - .55 * lt - 15 * q)
            o.scale = (.4 + 4.4 * q,) * 2 + (1,)
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 5 * (1 - q) ** 1.5
        a = -.7 + .5 * ease(u)
        z = lerp(5.5, 11.5, ease(u))
        cam((13 * math.sin(a), -13 * math.cos(a), z), (.8, -.4, lerp(-1.5, -5.0, ease(u))), 21, roll=.15 * u)
        return {"depth": 1500}
    return anim


def s_echo(S, T):
    """The dark, painted by ear: the ring goes out, touches a squid, and the squid appears in points of light."""
    K.world((.001, .003, .012), 1)
    K.Fog(40, 90, (.001, .003, .012), .5)
    P = np.array(sea.squid_pts(3400), np.float32) * 1.15
    rnd = np.random.default_rng(4)
    v0 = np.array([(1, 1, 1), (-1, -1, 1), (-1, 1, -1), (1, -1, -1)], np.float32) * .62
    sz = rnd.uniform(.022, .045, len(P)).astype(np.float32)
    fc = np.array([(0, 1, 2), (0, 3, 1), (0, 2, 3), (1, 3, 2)])
    cols = [((.05, .95, 1), 0), ((.35, .45, 1), 1), ((1, .30, .75), 2)]
    band = np.clip(((P[:, 0] + 5) / 9 * 3 + rnd.uniform(-.4, .4, len(P))).astype(int), 0, 2)
    clouds = []
    for col, k in cols:
        ix = np.where(band == k)[0]
        me = K.mesh("pc%d" % k, (v0[None] + P[ix][:, None]).reshape(-1, 3), (fc[None] + 4 * np.arange(len(ix))[:, None, None]).reshape(-1, 3), K.pbr("pm%d" % k, col, .5, emit=col, es=1.7), None, smooth=False)
        clouds.append((me, ix))
    W = sea.whale()
    W["jaw"].rotation_euler = (.12, 0, 0)
    f = sea.bendable(W)
    W["root"].rotation_euler = (0, 0, PI / 2)                 # nose to +x
    K.light("AREA", (-9, 6, 8), 1500, (.1, .65, 1), 5, (-8, 0, 0))
    K.light("AREA", (-6, 5, -5), 500, (.8, .15, 1), 4, (-8, 0, 0))
    ro = K.prim("torus", "out", K.pbr("ro", (.2, .9, 1), .5, emit=(.2, .9, 1), es=7), None, rot=(0, PI / 2, 0), major_radius=1, minor_radius=.02, major_segments=128, minor_segments=8)
    rb = K.prim("torus", "bak", K.pbr("rb", (1, .5, .8), .5, emit=(1, .4, .75), es=6), None, rot=(0, PI / 2, 0), major_radius=1, minor_radius=.016, major_segments=128, minor_segments=8)
    t1, t2, t3 = T.w(10) - T.w(10) + .45, T.w(10, 3) - T.w(10) + .2, T.w(11) - T.w(10) + .1
    X0, X1 = -5.4, 4.6                                        # the whale's forehead, the squid

    def anim(t, lt, u):
        e = ease(u)
        W["root"].location = (-13.4 + .8 * u, 0, -.2)
        sea.swim_whale(f, t * 1.6, .35)
        q = seg(lt, t1, t2)
        x = lerp(X0, X1 + 5.5, q)                             # ring going out
        ro.location, ro.scale = (x, 0, 0), (.5 + 3.2 * q,) * 2 + (1,)
        ro.hide_render = not 0 < q < 1
        r = seg(lt, t2 - .2, t2 + 1.0)
        rb.location, rb.scale = (lerp(X1 - 4, X0, r), 0, 0), (3.0 - 2.4 * r,) * 2 + (1,)
        rb.hide_render = not 0 < r < 1
        esc = max(0, lt - t3 - 1.25)                          # at the end it has had enough and shoots off
        wob = P.copy()
        k = np.clip(-(wob[:, 0]) / 5.5, 0, 1)
        wob[:, 1] += .35 * k * np.sin(t * 3 - wob[:, 0] * 1.3)
        wob[:, 2] += .30 * k * np.cos(t * 2.6 - wob[:, 0] * 1.1)
        X = wob[:, 0] + X1
        on = np.clip((x - X) * 1.4, 0, 1)
        flash = 1 + 1.3 * np.exp(-np.maximum(0, x - X) * .8) * (on > 0)
        pulse = 1 + .35 * math.exp(-3 * ((lt - t3) % .5)) * (lt > t3)
        for me, ix in clouds:
            c = wob[ix].copy()
            c[:, 0] += X1 + 9 * esc * esc
            c[:, 2] += 1.2 * esc
            me.data.vertices.foreach_set("co", (v0[None] * (sz[ix] * on[ix] * flash[ix] * pulse)[:, None, None] + c[:, None]).astype(np.float32).ravel())
            me.data.update()
        a = -.35 + .8 * e
        cam((lerp(-2.0, 1.6, e) + 13.5 * math.sin(a), -13.5 * math.cos(a), lerp(1.2, 2.6, e)), (lerp(-2.4, 1.4, e), 0, .1), 25, roll=.05 * math.sin(lt))
        return {"depth": 1500}
    return anim


def s_dinner_talk(S, T):
    """Very near: Burghi looks straight at us. Behind him Ziad's stomach has just answered."""
    c = C.cabin()
    z, b = pair(c, .62, -.12, zy=.42, by=-.95, zr=-.25)
    K.light("AREA", (.9, -2.0, 1.9), 32, (1, .85, .7), .8, (-.1, -.9, 1.1))

    def anim(t, lt, u):
        C.knock(c, t, [])
        k = ease(seg(lt, 2.2, 2.8))
        C.act(t, T.amp(t, "B"), look=(lerp(0, .9, k), .1), wide=.25, brow=-.35, yaw=lerp(-.05, .5, k), tilt=lerp(.10, -.05, u), arms=(1.0, 1.0), blink=lt - .8 if lt < 1.6 else lt - 2.9)
        hands(z, HANG, ((.13, -.15, 1.13, .45, 2.5), (-.13, -.15, 1.05, .45, 2.5)), 1)
        K.face(z, brows=.5, lids=.1, yaw=-.25, pitch=.32 * (1 - k), blink=lt - 2.0)
        cam((lerp(-.42, .10, ease(u)), lerp(-1.95, -1.82, u), lerp(1.02, 1.20, ease(u))), (.10, -.80, 1.16), 23, roll=.06 - .10 * u)
    return anim


def s_sonar(S, T):
    """Years ago, in a navy submarine: green light, headphones, and something that hammers."""
    K.world((.004, .02, .012), 1)
    K.Fog(40, 60, (0, 0, 0), .35)
    met = K.pbr("so_m", (.05, .12, .09), .45, .3, bump=.1, bscale=14)
    dk = K.pbr("so_d", (.008, .014, .012), .4, coat=.4)
    K.prim("cube", "so_w", met, None, loc=(0, 1.6, 1.6), scale=(3.4, .1, 1.8), size=2)
    K.prim("cube", "so_c", dk, None, loc=(0, .95, .50), scale=(2.2, .5, .52), bevel=.06, size=2)
    rnd = random.Random(6)
    for i in range(9):
        K.tube("so_p", [(-3.2 + i * .8, 1.42, 0), (-3.2 + i * .8, 1.42, 3.4)], rnd.choice((.04, .07, .1)), met)
    leds = [K.pbr("so_l%d" % i, c, .3, emit=c, es=4) for i, c in enumerate(((.1, 1, .4), (1, .5, .05), (1, .08, .04)))]
    for i in range(40):
        K.prim("cylinder", "so_b", rnd.choice(leds), None, loc=(rnd.choice((-1, 1)) * rnd.uniform(1.0, 2.1), .46, rnd.uniform(.25, .92)), rot=(PI / 2, 0, 0), radius=.028, depth=.03, vertices=16)
    m = K.pbr("crt", (0, 0, 0), .15, coat=1.)
    nt = m.node_tree
    im = nt.nodes.new("ShaderNodeTexImage")
    im.image = bpy.data.images.load(os.path.join(K.HERE, "assets", "sonar.png"))
    uv = nt.nodes.new("ShaderNodeUVMap")
    nt.links.new(uv.outputs[0], im.inputs[0])
    b = nt.nodes["Principled BSDF"]
    nt.links.new(im.outputs[0], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = 2.4
    n = 96
    vs = [(0, 0, 0)] + [(.78 * math.cos(2 * PI * i / n), 0, .78 * math.sin(2 * PI * i / n)) for i in range(n)]
    scr = K.mesh("crt", vs, [(0, i + 1, (i + 1) % n + 1) for i in range(n)], m, loc=(0, 1.36, 1.85))
    ul = scr.data.uv_layers.new(name="u")
    for p in scr.data.polygons:
        for li, vi in zip(p.loop_indices, p.vertices):
            co = scr.data.vertices[vi].co
            ul.data[li].uv = (.5 + co.x / 1.56, .5 + co.z / 1.56)
    K.prim("torus", "crt_r", K.pbr("so_br", (.35, .32, .22), .3, 1.), None, loc=(0, 1.36, 1.85), rot=(PI / 2, 0, 0), major_radius=.84, minor_radius=.075, major_segments=96)
    sw = K.empty("sweep", (0, 1.33, 1.85))
    K.mesh("sweep", [(0, 0, 0)] + [(.77 * math.cos(-q * .06), 0, .77 * math.sin(-q * .06)) for q in range(12)], [(0, q + 1, q + 2) for q in range(11)], K.pbr("swm", (.2, 1, .5), .5, emit=(.2, 1, .45), es=1.1, alpha=.30), sw, smooth=False).visible_shadow = False
    z = C.ziad((-.62, .15, -.10), PI - .75)
    H = K.empty("phones")
    bk = K.pbr("ph", (.02, .02, .025), .35, coat=.5)
    K.tube("ph_b", [(.115 * math.cos(a), 0, .13 * math.sin(a)) for a in (-.1, .5, 1.1, PI / 2, PI - 1.1, PI - .5, PI + .1)], .014, bk, H)
    for s in (-1, 1):
        K.prim("cylinder", "ph_c", bk, H, loc=(s * .112, 0, -.02), rot=(0, PI / 2, 0), radius=.052, depth=.045, vertices=40, bevel=.012)
        K.prim("cylinder", "ph_o", K.pbr("ph_o", (1, .35, .02), .3, coat=.5), H, loc=(s * .138, 0, -.02), rot=(0, PI / 2, 0), radius=.03, depth=.01, vertices=32)
    K.light("AREA", (0, 1.0, 1.9), 90, (.15, 1, .45), 1.4, (-.5, -.4, 1.5))
    K.light("AREA", (1.6, -1.4, 2.6), 75, (1, .55, .25), .6, (-.5, .1, 1.5))
    alarm = K.light("POINT", (-1.9, .6, 2.6), 12, (1, .1, .04), .1)
    n0 = T.w(13, 4) - T.w(13) + .25
    bpy.context.view_layer.update()

    def anim(t, lt, u):
        h = click(t, 3.6)
        sw.rotation_euler = (0, t * 2.6, 0)
        b.inputs["Emission Strength"].default_value = 2.0 + 1.6 * h
        alarm.data.energy = 14 * (.5 + .5 * math.sin(t * 5))
        k = ease(seg(lt, n0 - .3, n0 + .2))
        hands(z, ((.17, -.02, 1.66, -1.2, 1.6), (-.17, -.02, 1.66, -1.2, 1.6)), ((.17, -.02, 1.66, -1.2, 1.6), (-.30, -.46, 1.50, -.2, 1.0)), k)
        K.face(z, brows=.9, lids=.5, jaw=T.amp(t, "Z"), yaw=lerp(.35, .10, k), pitch=.02 + .03 * h, blink=lt - 1.7)
        bpy.context.view_layer.update()
        M = z.matrix_world @ z.pose.bones["FK-Head"].matrix
        H.matrix_world = M @ OFF
        e = ease(u)
        cam((lerp(1.55, .55, e), lerp(-1.75, -1.55, e), lerp(1.35, 1.72, e)), (lerp(-.45, -.10, e), .5, lerp(1.55, 1.74, e)), lerp(27, 30, e), roll=.05 - .08 * u)
    HD = z.pose.bones["FK-Head"]
    OFF = (z.matrix_world @ HD.matrix).inverted() @ z.matrix_world @ Matrix.Translation(HEAD)
    return anim


HEAD = Vector((0, -.005, 1.70)) if "Vector" in globals() else None      # middle of Ziad's head, between the ears, in his own space


def s_rise(S, T):
    """Up, up, up: from ink to turquoise to light. The whale goes home to breathe."""
    K.world((.003, .085, .22), 1.)
    fog = K.Fog(16, 62, (.004, .14, .34), .45)
    W = sea.whale()
    f = sea.bendable(W)
    W["root"].rotation_euler = (-PI / 2 + .12, 0, .5)
    s_ = K.pbr("sf", (.55, .95, 1), .08, coat=1., emit=(.35, .85, 1), es=.09, bump=.8, bscale=.4)
    top = K.terrain("sf", s_, (700, 700), 320, lambda x, y: .9 * K.fbm(x * .12, y * .12, 7.))
    top.location = (0, 0, 40)
    top.visible_shadow = False
    for r, e_ in ((14, .04), (12, .04), (10, .05), (8, .06), (6, .09), (4.5, .16), (3.2, .30)):                      # the sun, seen through the water
        o = K.prim("uv_sphere", "sun", K.beam_mat("sn%d" % r, (.6, .97, 1), e_, .001), None, loc=(.5, 3, 25), scale=(r, r, r), segments=64, ring_count=32)
        for a in ("visible_shadow", "visible_diffuse", "visible_glossy"):
            setattr(o, a, False)
    K.light("SUN", (0, 0, 20), 3.2, (.75, .97, 1), .1, None).rotation_euler = (.25, .15, 0)
    K.light("AREA", (-9, -10, -8), 2600, (.1, .45, 1), 8, (0, 0, 0))
    K.light("AREA", (8, -8, 2), 1500, (1, .75, .45), 5, (0, 0, 0))
    bm = K.beam_mat("sb", (.6, 1, 1), .07, 1.2)
    rnd = random.Random(12)
    rays = []
    for i in range(13):
        o = K.prim("cone", "ray", bm, None, loc=(rnd.uniform(-16, 16), rnd.uniform(2, 20), 14), rot=(rnd.uniform(-.12, .12), rnd.uniform(.05, .30), 0), radius1=rnd.uniform(1.2, 2.6), radius2=.5, depth=56, vertices=40, end_fill_type="NOTHING")
        o.modifiers.clear()
        for a in ("visible_shadow", "visible_diffuse", "visible_glossy"):
            setattr(o, a, False)
        rays.append((o, o.location.x, rnd.uniform(0, 6)))
    fm = K.pbr("fsh", (.75, .85, .9), .2, .6)
    fish = []
    for i in range(70):
        o = K.prim("uv_sphere", "fs", fm, None, scale=(.05, .24, .09), segments=16, ring_count=10)
        fish.append((o, rnd.uniform(0, 6.28), rnd.uniform(5, 8.5), rnd.uniform(-3, 5), rnd.uniform(.5, .8)))
    air = K.pbr("bub", (.8, .97, 1), .02, coat=1., alpha=.35, emit=(.7, 1, 1), es=.4)
    bs = [(K.prim("uv_sphere", "bb", air, None, scale=(q, q, q), segments=14, ring_count=8), rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(0, 14)) for q in [rnd.uniform(.03, .11) for _ in range(60)]]

    def anim(t, lt, u):
        z = -6 + 2.6 * lt
        W["root"].location = (1.2 * math.sin(lt * .5), 0, z)
        W["root"].rotation_euler = (-PI / 2 + .12, 0, .5 + .22 * lt)
        sea.swim_whale(f, t * 2.4, .62)
        for o, x, ph in rays:
            o.location.x = x + .8 * math.sin(t * .5 + ph)
        for o, a, r, h, v in fish:                            # a silver ring of fish opens for it
            q = a + t * v
            o.location = (r * math.cos(q), r * math.sin(q) + 2, h + z * .35 + 4 + .4 * math.sin(q * 3))
            o.rotation_euler = (0, 0, q + PI)
        for o, x, y, h in bs:
            o.location = (x + .2 * math.sin(t * 3 + h), y, z + 8 + (h + 3 * lt) % 14)
        a = -.8 + .55 * ease(u)
        cam((10.5 * math.sin(a), -10.5 * math.cos(a), lerp(-13, -9.5, ease(u))), (0, 0, z + lerp(1.5, 5.0, ease(u))), 21, roll=.12 * math.sin(lt * .8))
        return {"depth": max(0, 1200 - 170 * lt)}
    return anim


def s_wiser(S, T):
    """They watch it leave: two faces turned up, turquoise light sliding over them."""
    c = C.cabin()
    c["key"].data.energy = 22
    z, b = pair(c, .30, -.42, zy=-.55, by=-.62, zr=-.15, br=.2)
    sk = K.light("AREA", (0, -1.7, 2.6), 45, (.55, .88, 1), .9, (0, -.5, 1.4))
    b0 = 1.4

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 22
        sk.data.energy = 48 * (1 - .55 * u) * (1 + .12 * math.sin(t * 5))
        k = ease(seg(lt, b0 - .2, b0 + .1))
        C.act(t, T.amp(t, "B"), look=(.95 * k, lerp(.95, .2, k)), wide=.3, brow=lerp(-.5, .5, k), yaw=.55 * k, nod=lerp(-.42, -.05, k), blink=lt - 1.9)
        hands(z, HANG)
        K.face(z, brows=.7, lids=.4, yaw=lerp(.05, -.40, ease(seg(lt, b0 + .25, b0 + .5))), pitch=lerp(-.38, .06, ease(seg(lt, b0 + .25, b0 + .5))), blink=lt - 1.2)
        cam((lerp(-.80, -.25, ease(u)), -1.88, lerp(.98, 1.12, u)), (-.02, -.55, 1.38), 27, roll=.07 - .05 * u)
    return anim


def s_case(S, T):
    """The detective has solved it. The door does not agree."""
    c = C.cabin()
    z, b = pair(c, .05, -.88, zy=-.15, by=.35, br=.45)
    K.light("AREA", (1.1, -1.7, 1.9), 40, (1, .82, .58), .8, (.1, -.1, 1.4))
    p0, k0 = T.w(17, 3) - T.w(17) + .25, T.k[0][0]

    def anim(t, lt, u):
        d = C.knock(c, t, T.k[0])
        hit = ease(seg(t, k0 + .04, k0 + .22))
        c["alarm"].data.energy = 40 * hit
        k = ease(seg(lt, p0 - .15, p0 + .12))
        rub = .05 * math.sin(t * 9) * (1 - k)
        A1 = ((.09, -.34 + rub, 1.24, .1, 1.7), (-.09, -.34 - rub, 1.24, .1, 1.7))                    # dusts off his hands
        A2 = ((.34, -.08, 1.02, .8, 1.9), (-.30, -.44, 1.52, -1.2, .3))                                # one finger up: solved
        hands(z, tuple(K.mixp(x, y, k) for x, y in zip(A1, A2)), GUARD, hit, hit)
        K.face(z, brows=lerp(.5, 1, hit), lids=lerp(-.15, 1, hit), jaw=max(T.amp(t, "Z"), .22 * hit), yaw=lerp(.22 - .3 * k, .0, hit), pitch=lerp(-.10, .06, hit), blink=lt - 1.7)
        C.act(t, 0, look=(.8, .3) if t < k0 else (.2, .5), wide=hit, brow=lerp(.4, -1, hit), yaw=lerp(.45, -.5, hit), shake=hit, blink=lt - 2.5)
        e = ease(u)
        s = .03 * abs(d)
        cam((lerp(.85, .02, e), lerp(-1.85, -1.42, e), 1.40 + s), (.02, .1, 1.50 + s), lerp(24, 31, e), roll=.05 * (1 - e))
    return anim


def s_strike(S, T):
    """The list, very near. A claw with a red pencil: carpenter, crossed out. The door is still the door."""
    c = C.cabin()
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (-.52, -.25, .02), (0, 0, .35), (.9,) * 3
    z = C.ziad((.72, .35, 0), -.45)
    K.light("AREA", (.6, -1.5, 2.6), 15, (1, .87, .7), .8, (.1, -.9, 1.3))
    m = K.pbr("paper", (.96, .93, .84), .85)
    nt = m.node_tree
    im = nt.nodes.new("ShaderNodeTexImage")
    im.image = bpy.data.images.load(os.path.join(K.HERE, "assets", "suspects.png"))
    uv = nt.nodes.new("ShaderNodeUVMap")
    nt.links.new(uv.outputs[0], im.inputs[0])
    nt.links.new(im.outputs[0], nt.nodes["Principled BSDF"].inputs["Base Color"])
    N, WD, HT = 40, .22, .90
    P = K.mesh("strip", [(x, 0, 0) for _ in range(N + 1) for x in (-WD, WD)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(N)], m)
    ul = P.data.uv_layers.new(name="u")
    for p in P.data.polygons:
        for li, vi in zip(p.loop_indices, p.vertices):
            ul.data[li].uv = (vi % 2, 1 - (vi // 2) / N)
    red = K.pbr("rp", (.85, .0, .0), .5, coat=.4)
    ln = [K.tube("x%d" % i, [(0, 0, 0), (0, 0, 0), (0, 0, 0)], .010, red) for i in range(2)]
    pen = K.empty("pen")
    K.prim("cylinder", "p1", red, pen, loc=(0, 0, .16), radius=.017, depth=.24, vertices=6)
    K.prim("cone", "p2", K.pbr("pw", (.85, .6, .35), .6), pen, loc=(0, 0, .02), rot=(PI, 0, 0), radius1=.017, radius2=.003, depth=.04, vertices=24)
    K.prim("cylinder", "p3", K.pbr("pb", (.9, .55, .16), .25, 1.), pen, loc=(0, 0, .29), radius=.018, depth=.03, vertices=24)
    x0 = T.w(18, 1) - T.w(18) + .45
    at = Vector((.16, -1.02, 1.62))                           # top middle of the sheet

    def sheet(s, x, t):                                       # s = way down the paper, x = -1..1
        return Vector((at.x + x * WD, at.y - .05 * math.sin(s * 5 + t * 1.6) * s - .10 * s, at.z - s))

    def anim(t, lt, u):
        C.knock(c, t, [])
        for i in range(N + 1):
            for j, x in enumerate((-1, 1)):
                P.data.vertices[2 * i + j].co = sheet(HT * i / N, x, t)
        P.data.update()
        q = [seg(lt, x0, x0 + .22), seg(lt, x0 + .34, x0 + .56)]
        ends = (((.03, -.75), (.20, .75)), ((.03, .75), (.20, -.75)))
        tip = sheet(.10, .9, t) + Vector((.10, -.10, .05))
        for i, o in enumerate(ln):
            (s0, a0), (s1, a1) = ends[i]
            o.hide_render = q[i] <= 0
            for n, bp in enumerate(o.data.splines[0].bezier_points):
                h = q[i] * n / 2
                bp.co = sheet(lerp(s0, s1, h), lerp(a0, a1, h), t) + Vector((0, -.008, 0))
                bp.handle_left_type = bp.handle_right_type = "AUTO"
            if 0 < q[i] < 1 or (i == 0 and 0 < q[0] and q[1] <= 0):
                tip = sheet(lerp(s0, s1, q[i]), lerp(a0, a1, q[i]), t) + Vector((0, -.012, 0))
        pen.location = tip
        pen.rotation_euler = (.75, .55 + .1 * math.sin(t * 5), 0)
        g = ease(seg(lt, T.w(18, 2) - T.w(18) + .3, T.w(18, 2) - T.w(18) + .7))
        C.act(t, T.amp(t, "B"), look=(lerp(.9, .1, g), .1), wide=.3 * g, brow=-.4, yaw=lerp(.5, -.05, g), arms=(.3, 1.7), blink=lt - .9 if lt < 2 else lt - 3.2)
        hands(z, HANG)
        K.face(z, brows=.8, lids=.5, yaw=lerp(-.4, .75, g), pitch=.05, blink=lt - 2.2)
        e = ease(seg(u, .25, .95))
        cam((lerp(.42, -.10, e), lerp(-1.62, -2.02, e), lerp(1.50, 1.40, e)), (lerp(.17, .06, e), lerp(-1.0, -.4, e), lerp(1.50, 1.28, e)), lerp(33, 23, e))
        return {"fade": ease(seg(t, T.dur - .12, T.dur))}
    return anim


TITLE = None
SOURCES = [(5, 5, "NOAA Fisheries"), (7, 7, "Guinness World Records"), (13, 13, "Au & Hastings 2008"), (15, 15, "NOAA Fisheries")]


# ---------- sound ----------
def music_moves(T):
    return [("lift", T.w(3), T.w(4)), ("lift", T.w(6), T.we(6)), ("cut", T.w(7) - .1, T.we(7) + .3), ("lift", T.w(10), T.we(11)), ("lift", T.w(14), T.we(15)), ("cut", T.k[0][0] - .3, T.dur)]


def sfx(T):
    out = [("groan", T.w(2, 3) - .2, -4), ("rumble", T.w(3) - .3, 0), ("boing", T.w(6) - .1, -6), ("boing", T.w(6, 3), -6), ("boom", T.w(7, 1), 0), ("riser", T.w(10) - .1, -8), ("ding", T.w(10, 3) + .1, -7),
           ("bubble", T.w(14) - .2, -2), ("ding", T.w(17, 3), -8), ("boing", T.w(18, 1), -10)]
    for a, b, r in ((0, T.w(2, 3), 4.2), (T.w(7, 1), T.we(7) + .4, 3.4), (T.w(8) - .2, T.we(8), 4.4), (T.w(9, 3), T.w(10) - .3, 2.6), (T.w(13) - .2, T.we(13), 3.6)):
        t = a
        while t < b:
            out.append(("click", t, -4))
            t += 1 / r
    for q in T.k[0]:
        out += [("thud", q, 7), ("clang", q, -9)]
    return out
