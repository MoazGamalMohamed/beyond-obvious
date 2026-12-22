"""FS-M001 «من على الباب؟», scene 2: the way up is the green button. Ziad pressed the red one.

Lines (position: speaker): 0 Z, 1 B, 2 Z, 3 B, 4 Z, 5 B | dive | 6 Z, 7 B, 8 Z, 9 B, 10 B | 11 Z, 12 B, 13 Z, 14 B | knock.
True to scale in s_everest: Mariana Trench 10.9 km deep, Everest 8.85 km high, so about 2 km of water stay above the summit (NOAA).
"""
import math
import os
import random

try:
    import bpy
    import cast as C
    import kit as K
    import m001_knock as A
    from mathutils import Vector, noise
    from m001_knock import GUARD, HANG, INK, UP, cam, hands, live, pair
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_dive",)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_console)), dict(t0=w(1) - .12, f=live(s_green)), dict(t0=w(2) - .12, f=live(s_red)), dict(t0=w(4) - .15, f=live(s_ask)),
            dict(t0=w(5) - .12, f=live(s_dive)), dict(t0=w(6) - .35, f=live(s_hand)), dict(t0=w(8) - .25, f=live(s_wall)), dict(t0=w(9) - .25, f=live(s_everest)),
            dict(t0=w(10) - .15, f=live(s_sink)), dict(t0=w(11) - .35, f=live(s_hungry)), dict(t0=w(12) - .12, f=live(s_deck)), dict(t0=w(13) - .35, f=live(s_vow)),
            dict(t0=w(14) - .25, f=live(s_list))]


def console(red=True, loc=(0, -.95, 0)):
    """A control desk of its own: sloping teal top, brass edge, one huge green dome, one huge red one (or the hole it left)."""
    E = K.empty("con", loc)
    pan = K.pbr("k_pan", (.012, .17, .20), .35, coat=.5, bump=.05, bscale=20)
    brass = K.pbr("k_br", (.9, .55, .16), .22, 1.)
    cream = K.pbr("k_cr", (.82, .66, .42), .4, coat=.3)
    K.prim("cube", "k_body", cream, E, loc=(0, .0, .36), scale=(.95, .24, .36), bevel=.05, size=2)
    top = K.empty("k_top", (0, 0, .88), E)
    top.rotation_euler = (.40, 0, 0)                        # slopes down towards the camera
    K.prim("cube", "k_t", pan, top, scale=(1.0, .33, .05), bevel=.025, size=2)
    for s in (-1, 1):
        K.tube("k_e", [(-1.0, s * .33, .055), (1.0, s * .33, .055)], .016, brass, top)
    green = K.pbr("k_green", (.0, .42, .07), .08, coat=1., emit=(.0, 1, .10), es=.10)
    redm = K.pbr("k_red", (.75, .0, .0), .08, coat=1., emit=(1, .0, .0), es=.10)
    for x, m in ((-.42, green), (.42, redm)):
        K.prim("cylinder", "k_ring", brass, top, loc=(x, 0, .06), radius=.185, depth=.05, vertices=72, bevel=.015)
        if m is green or red:
            K.prim("uv_sphere", "k_dome", m, top, loc=(x, 0, .085), scale=(.145, .145, .09), segments=64, ring_count=32)
        else:
            K.prim("cylinder", "k_hole", K.pbr("k_dk", (.004, .004, .006), .8), top, loc=(x, 0, .087), radius=.13, depth=.012, vertices=64)
            cu = [(x + .045 * math.cos(q * 1.3), .045 * math.sin(q * 1.3), .08 + q * .0125) for q in range(26)]
            K.tube("k_spring", cu, .008, K.pbr("k_sp", (.6, .63, .66), .2, 1.), top)
    leds = [K.pbr("k_l%d" % i, c, .3, emit=c, es=3.5) for i, c in enumerate(((1, .35, .05), (.1, .7, 1), (1, .85, .1), (.75, .2, 1)))]
    rnd = random.Random(8)
    for i in range(7):
        for j in range(5):
            x, y = -.14 + i * .047, -.20 + j * .095
            K.prim("cylinder", "k_b", rnd.choice(leds) if rnd.random() < .55 else brass, top, loc=(x, y, .06), radius=.016, depth=.03, vertices=16)
    for s in (-1, 1):
        for y in (-.2, 0, .2):
            h = K.empty("k_lv", (s * .82, y, .05), top)
            h.rotation_euler = (rnd.uniform(-.5, .5), 0, 0)
            K.prim("cylinder", "k_st", brass, h, loc=(0, 0, .07), radius=.010, depth=.14, vertices=16)
            K.prim("uv_sphere", "k_kn", rnd.choice(leds), h, loc=(0, 0, .15), scale=(.028,) * 3, segments=20, ring_count=12)
    return top


def s_console(S, T):
    """Low, sliding along the desk; Ziad hurries to it out of the depth of the cabin."""
    c = C.cabin()
    top = console()
    z, b = pair(c, .55, -.72, zy=1.0, by=.55)
    K.light("AREA", (0, -1.9, 2.1), 34, (1, .85, .65), 1., (0, .2, 1.3))

    def anim(t, lt, u):
        C.knock(c, t, [])
        k = ease(seg(lt, .0, 1.4))
        z.location = (lerp(.75, .34, k), lerp(1.15, -.30, k), .035 * abs(math.sin(lt * 8)) * (1 - k))
        s = .5 + .5 * math.sin(t * 7)                       # searching: the hands wander over the buttons
        hands(z, HANG, ((.24 + .10 * s, -.42, 1.14, .1, 1.2), (-.18 - .12 * (1 - s), -.42, 1.14, .1, 1.2)), k)
        K.face(z, brows=.6, lids=.3, jaw=T.amp(t, "Z"), yaw=.35 * math.sin(t * 2.6), pitch=.30 * k, lean=.12 * k, blink=lt - 1.1)
        C.act(t, 0, look=(.6, 0), wide=.3, brow=-.7, yaw=.45, blink=lt - .8)
        cam((lerp(-.95, .25, ease(u)), -1.9, 1.50 + .10 * u), (.08, .0, 1.20), 23)
    return anim


def s_green(S, T):
    """The green dome fills the frame; behind it Burghi's claw comes down and points at it."""
    c = C.cabin()
    console(loc=(0, -.62, 0))
    b = C.robot()
    b.location, b.scale = (-.42, .12, .17), (.92,) * 3
    K.light("AREA", (-1.2, -1.6, 1.9), 26, (.7, 1, .8), .7, (-.4, -.2, 1.1))

    def anim(t, lt, u):
        C.knock(c, t, [])
        k = ease(seg(lt, .0, .30))
        C.act(t, T.amp(t, "B"), look=(.0, -.5), wide=.1, brow=.0, yaw=.04, nod=.16, arms=(.2, 1.1 * k + .05 * math.sin(t * 16)), blink=lt - .9)
        cam((-.80 + .30 * ease(u), -1.66 + .14 * u, 1.36), (-.42, -.30, 1.06), 30)
    return anim


def s_red(S, T):
    """The red one: a hole and a trembling spring. The camera climbs from the hole to a very guilty face, then to Burghi."""
    c = C.cabin()
    top = console(red=False)
    z, b = pair(c, .46, -.30, zy=.0, by=.12, zr=-.05)
    K.light("AREA", (.9, -1.7, 1.8), 30, (1, .55, .4), .8, (.4, -.2, 1.2))
    b0 = T.w(3) - T.w(2) + .12
    sp = bpy.data.objects["k_spring"]

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["alarm"].data.energy = 24 * ease(seg(lt, b0, b0 + .3)) * (.7 + .3 * math.sin(t * 9))
        sp.scale = (1, 1, 1 + .30 * math.exp(-1.1 * lt) * math.sin(lt * 26))
        k, q = ease(seg(lt, .25, 1.15)), ease(seg(lt, b0 - .25, b0 + .15))
        hands(z, HANG, ((.10, .16, 1.02, .9, .3), HANG[1]), 1)              # one hand behind the back
        K.face(z, brows=.9, lids=.35, jaw=max(T.amp(t, "Z"), .10), yaw=lerp(-.25, -.62, q), pitch=.08, blink=lt - 1.0)
        C.act(t, T.amp(t, "B"), look=(.7, .3), wide=.0, brow=-.2, yaw=.55 * q, tilt=.10 * q, blink=lt - b0 - .55)
        x = lerp(.42, .10, q)
        cam((x + .12 * u, -1.55 - .18 * q, lerp(1.50, 1.52, k)), (x - .02, lerp(-.95, -.05, k), lerp(.96, 1.45, k)), lerp(42, 30, k))
    return anim


def s_ask(S, T):
    """From above, looking down into the cabin: two small figures, one hole in the desk."""
    c = C.cabin()
    console(red=False)
    z, b = pair(c, .40, -.42, zy=-.10, by=.0, zr=-.5, br=.6)
    K.light("AREA", (0, -1.2, 2.6), 46, (1, .8, .55), 1.2, (0, -.2, .8))

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["alarm"].data.energy = 20 * (.7 + .3 * math.sin(t * 9))
        hands(z, HANG, ((.34, -.36, 1.30, .3, .9), (-.34, -.36, 1.30, .3, .9)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.8, lids=.4, jaw=T.amp(t, "Z"), yaw=-.3, pitch=-.12, blink=lt - .5)
        C.act(t, 0, look=(.6, .7), wide=.4, brow=-.8, yaw=.5, nod=-.18)
        a = .5 + .55 * ease(u)
        cam((1.15 * math.sin(a), -1.25 * math.cos(a), 2.62 - .22 * ease(u)), (0, -.15, .95), 20, roll=.12 - .1 * u)
    return anim


def s_dive(S, T):
    """The floor of the sea calls: the sub drops nose-down past glowing animals, the water turns from blue to violet to black."""
    K.world((.006, .02, .09), 1)
    fog = K.Fog(8, 30, (.01, .05, .16), .4)
    sub = K.submarine()
    K.head_beams(sub, 1500, .45, 10)
    rig = K.empty("rig")                                     # the lights fall with the sub
    K.light("AREA", (-4, -5, 7), 2600, (.40, .72, 1), 4, (0, 0, 0), rig)
    K.light("AREA", (4, -6, -1), 900, (1, .75, .45), 3, (0, 0, 0), rig)
    K.light("AREA", (5, 4, -3), 1500, (1, .12, .6), 3, (0, 0, 0), rig)
    rnd = random.Random(5)
    js = []
    for i in range(7):
        q = rnd.uniform(0, 2 * PI)
        js.append((C.jelly("d%d" % i, A.COLS[i % 5], rnd.uniform(.6, 1.2), i), Vector((5.4 * math.cos(q), 3.2 + 3.5 * math.sin(q), -3 - i * 4.2)), rnd.uniform(0, 6)))
    air = K.pbr("bub", (.7, .9, 1), .02, coat=1., alpha=.35, emit=(.3, .7, 1), es=.35)
    bs = []
    for i in range(80):
        s = rnd.uniform(.02, .09)
        o = K.prim("uv_sphere", "bb", air, None, scale=(s, s, s * 1.5), segments=16, ring_count=10)
        bs.append((o, rnd.uniform(-1.6, 1.6), rnd.uniform(-1.4, 1.6), rnd.uniform(0, 9), rnd.uniform(7, 12)))

    def anim(t, lt, u):
        z = -1.2 * lt - 3.4 * lt * lt                        # it falls faster and faster
        k = ease(seg(lt, .0, .8))
        sub.location = (0, 0, z)
        rig.location.z = z
        sub.rotation_euler = (1.05 * k, .10 * math.sin(t * 7), .5 + .5 * lt)
        for s_ in "LR":
            bpy.data.objects["prop." + s_].rotation_euler = (0, t * 24, 0)
        for j, p, ph in js:
            C.pulse(j, t, ph)
            j[0].location = p
        for o, x, y, h, v in bs:
            o.location = (x + .1 * math.sin(t * 9 + h), y, z + 1.0 + (h + v * lt) % 9)
        q = seg(lt, .2, 2.4)
        fog.col((lerp(.01, .02, q), lerp(.05, .004, q), lerp(.16, .05, q)))
        a = -.55 + .9 * ease(u)
        sh = .03 * k
        cam((7.2 * math.sin(a) + sh * math.sin(t * 60), -7.2 * math.cos(a), z + 1.9 - 1.6 * u + sh * math.cos(t * 53)), (0, 0, z - .6 - .5 * k), 28, roll=.22 * math.sin(lt * 2.2))
        return {"depth": 1000 + 260 * lt + 900 * lt * lt}
    return anim


def s_hand(S, T):
    """The cabin hangs at an angle; Ziad pulls every lever. Then he opens his fist."""
    c = C.cabin()
    console(red=False, loc=(0, -.98, 0))
    z, b = pair(c, .34, -.50, zy=-.18, by=-.05)
    K.light("AREA", (.6, -1.8, 2.0), 32, (1, .7, .5), .8, (.2, -.2, 1.3))
    red = K.pbr("h_red", (.75, .0, .0), .08, coat=1., emit=(1, .0, .0), es=.10)
    btn = K.empty("btn", (0, 0, 0))
    K.prim("uv_sphere", "h_d", red, btn, scale=(.075, .075, .05), segments=48, ring_count=24)
    K.prim("cylinder", "h_r", K.pbr("h_br", (.9, .55, .16), .22, 1.), btn, loc=(0, 0, -.02), radius=.085, depth=.02, vertices=48, bevel=.006)
    b0 = T.w(7) - T.w(6) + .35
    now = T.w(7, 2) - T.w(6) + .35

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["alarm"].data.energy = 45 * (.6 + .4 * math.sin(t * 10))
        c["lamp"].rotation_euler = (.1, -.42 + .05 * math.sin(t * 5), 0)     # the lamp hangs true, the cabin does not
        k, op = ease(seg(lt, b0 - .1, b0 + .25)), ease(seg(lt, now - .15, now + .35))
        p = math.sin(t * 15) * (1 - k)
        pull = ((.24, -.44 + .07 * p, 1.20 + .05 * p, .2, 1.3), (-.22, -.44 - .07 * p, 1.20 - .05 * p, .2, 1.3))
        L = K.mixp(pull[0], HANG[0], k)
        R = K.mixp(K.mixp(pull[1], (-.16, -.30, 1.26, .3, 1.1), k), (-.29, -.40, 1.36, -1.25, .15), op)
        K.arms(z, L, R)
        o = z.matrix_world @ Vector((R[0] + .01, R[1] - .055, R[2] + .10))
        btn.location = o
        btn.rotation_euler = (PI / 2 - .1, 0, z.rotation_euler.z + .1)
        btn.scale = (.95 * op,) * 3 if op > .01 else (.001,) * 3
        K.face(z, brows=lerp(1, .5, k) + .5 * op, lids=lerp(1, .2, k) + .6 * op, jaw=max(T.amp(t, "Z"), .4 * ease(seg(lt, now + .5, now + .8))), yaw=lerp(.0, .12, k) - .42 * op, pitch=lerp(-.05, .10, op), lean=.05)
        C.act(t, T.amp(t, "B"), look=(.8, .2), wide=1 - k, brow=lerp(-1, .5, k), yaw=.62 * k, arms=(lerp(1.4, .1, k), lerp(1.4, 1.2 * op, k)), shake=1 - k, blink=lt - b0 - .4)
        cam((lerp(-.55, .02, ease(u)), lerp(-1.62, -1.30, ease(u)), lerp(1.45, 1.62, u)), (lerp(.0, .10, op), 0, lerp(1.36, 1.45, op)), lerp(22, 28, op), roll=.36 - .12 * u)
    return anim


def s_wall(S, T):
    """How far is the end? A tiny yellow light sinks along a black cliff that has no bottom."""
    K.world((.01, .02, .08), 1)
    K.Fog(18, 70, (.006, .010, .045), .5)
    rock = K.pbr("rock", (.30, .20, .34), .7, bump=.8, bscale=2.5, col2=(.10, .16, .30), cscale=.6)
    W = K.terrain("cliff", rock, (70, 60), 260, lambda x, y: 2.6 * K.ridge(x * .06, y * .05, 3.) + .9 * K.fbm(x * .4, y * .4, 1.))
    W.rotation_euler = (PI / 2 - .10, 0, .35)
    W.location = (4, 13, -14)
    sub = K.submarine()
    sub.scale = (.85,) * 3
    K.head_beams(sub, 5200, .5, 16)
    K.light("AREA", (-1.6, -3.2, 1.6), 420, (1, .85, .6), 1.6, (0, 0, 0), sub)
    K.light("AREA", (-16, -6, 14), 13000, (.10, .38, 1), 9, (4, 12, -6))
    K.light("AREA", (14, 0, -22), 8000, (1, .08, .5), 8, (4, 12, -10))
    rnd = random.Random(9)
    dots = []
    for i in range(46):
        col = rnd.choice(A.COLS)
        o = K.prim("uv_sphere", "gl", K.pbr("gl", col, .3, emit=col, es=9), None, loc=(rnd.uniform(-15, 17), rnd.uniform(-1, 8), rnd.uniform(-24, 7)), scale=(rnd.uniform(.03, .09),) * 3, segments=12, ring_count=8)
        dots.append((o, o.location.copy(), rnd.uniform(0, 6)))

    def anim(t, lt, u):
        sub.location = (-.6, 1.5, 2.2 - 1.7 * lt)
        sub.rotation_euler = (.75, .06 * math.sin(t * 2), 1.0 + .1 * lt)
        for o, p, ph in dots:
            o.location = p + Vector((.3 * math.sin(t + ph), 0, .2 * math.sin(t * 1.3 + ph)))
        cam((-4.5 + 1.6 * u, -12.5 - 5 * ease(u), 4.6 - 1.2 * u), (.4, 3, -2.6 - 5.5 * ease(u)), 24, roll=-.05)
        return {"depth": 3300 + 420 * lt}
    return anim


def tank():
    """The deepest place on Earth as a cut-out model, to scale: 1 unit = 2 km. The sea surface is z = 5.45, the bottom z = 0."""
    K.world((1, .86, .62), .55)
    K.Fog(60, 90, (0, 0, 0), .10)
    floor = K.pbr("t_f", (1., .56, .03), .6)
    K.prim("cube", "t_fl", floor, None, loc=(0, 0, -1.35), scale=(60, 60, .1), size=2)
    K.prim("cube", "t_bk", floor, None, loc=(0, 16, 8), scale=(60, .1, 40), size=2)
    rock = K.pbr("t_r", (.42, .16, .10), .8, bump=.6, bscale=3, col2=(.60, .28, .14), cscale=1.2)
    for s in (-1, 1):                                        # the two walls of the trench
        n, m = 60, 24
        v, f = [], []
        for j in range(m + 1):
            y = -1.55 + 3.1 * j / m
            for i in range(n + 1):
                q = i / n
                h = 2.9 + .0 * q if q > .62 else lerp(-.06, 2.9, ease(q / .62) ** 1.25)
                h += (.16 * noise.noise(Vector((q * 9, y * 1.7, s * 3))) + .07 * noise.noise(Vector((q * 30, y * 6, s)))) * min(1, q * 6)
                v.append((s * (2.35 + 2.6 * q - .0), y, h))
        for j in range(m):
            for i in range(n):
                a = j * (n + 1) + i
                f.append((a, a + 1, a + n + 2, a + n + 1))
        o = K.mesh("t_w", v, f, rock)
        base = len(o.data.vertices)
        for y0 in (-1.55, 1.55):                             # cut faces
            j = 0 if y0 < 0 else m
            top = [v[j * (n + 1) + i] for i in range(n + 1)]
            vv = top + [(p[0], p[1], -1.0) for p in top]
            K.mesh("t_c", vv, [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], rock, smooth=False)
        K.prim("cube", "t_s", rock, None, loc=(s * 4.95, 0, .95), scale=(.02, 1.55, 1.95), size=2)
    K.prim("cube", "t_b", rock, None, loc=(0, 0, -.55), scale=(2.6, 1.55, .5), size=2)
    wat = K.pbr("t_wat", (.0, .28, .85), .03, coat=1., alpha=.10)
    wat.node_tree.nodes["Principled BSDF"].inputs["IOR"].default_value = 1.05
    K.prim("cube", "t_sea", K.pbr("t_sea", (.0, .20, .62), .6, emit=(.0, .25, .9), es=.10), None, loc=(0, 1.50, 2.72), scale=(4.93, .02, 2.71), size=2)
    W = K.prim("cube", "t_water", wat, None, loc=(0, 0, 2.72), scale=(4.93, 1.53, 2.72), size=2)
    W.visible_shadow = False
    S_ = K.pbr("t_surf", (.05, .62, .95), .06, coat=1., alpha=.62)
    n = 90
    sv = [(-4.93 + 9.86 * i / n, -1.53 + 3.06 * j / 30, 5.45) for j in range(31) for i in range(n + 1)]
    sf = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(30) for i in range(n)]
    surf = K.mesh("t_sf", sv, sf, S_)
    surf.visible_shadow = False
    K.light("AREA", (-6, -9, 11), 1500, (1, .93, .82), 5, (0, 0, 2.6))
    K.light("AREA", (8, -6, 5), 420, (.35, .75, 1), 4, (0, 0, 2))
    K.light("AREA", (0, 7, 12), 700, (1, .6, .3), 5, (0, 0, 4))
    return surf


def everest():
    """Mount Everest, 8.85 km = 4.42 units, snow on top."""
    R = K.empty("ev")
    rock = K.pbr("e_r", (.13, .12, .16), .8, bump=.7, bscale=5)
    snow = K.pbr("e_s", (.93, .96, 1.), .45, sss=.2, bump=.2, bscale=6)

    def h(x, y):
        r = math.hypot(x * .92, y * 1.42)
        a = math.atan2(y, x)
        k = max(0., 1 - r / (2.05 + .16 * math.sin(3 * a + .6)))
        rg = K.ridge(x * .75, y * .75, 5.) - 1.0
        return max(.03, 4.42 * (k ** 1.32) + .62 * rg * math.sin(PI * min(1, k * 1.05)) * (k < .97)) if k > .004 else -1
    o = K.terrain("e_m", rock, (4.5, 2.9), 210, h, R)
    K.keep(o, lambda c: c.z > .0)
    o.data.materials.append(snow)
    for p in o.data.polygons:
        c = p.center
        if c.z + .55 * noise.noise(c * 1.6) + .9 * p.normal.z > 2.75:
            p.material_index = 1
    K.prim("cylinder", "e_b", rock, R, loc=(0, 0, .0), scale=(1.0, .66, 1), radius=2.0, depth=.06, vertices=64)     # closes it underneath
    K.prim("torus", "e_ring", K.pbr("e_st", (.8, .82, .85), .2, 1.), R, loc=(0, 0, 4.52), rot=(PI / 2, 0, 0), major_radius=.16, minor_radius=.035, major_segments=40)
    return R


def rope():
    """The mountain hangs from this, like a toy from a crane."""
    H = K.empty("hook")
    st = K.pbr("h_st", (.95, .30, .03), .3, coat=.6)
    K.tube("h_c", [(0, 0, .5), (0, 0, 14)], .035, K.pbr("h_c", (.10, .10, .12), .4, 1.), H)
    K.prim("cube", "h_b", st, H, loc=(0, 0, .48), scale=(.17, .12, .16), bevel=.04, size=2)
    K.tube("h_h", [(.17 * math.cos(q * .5), 0, .10 + .17 * math.sin(q * .5) * 1.15) for q in range(-6, 5)] + [(0, 0, .34)], .035, K.pbr("h_m", (.8, .82, .85), .2, 1.), H)
    return H


def waves(surf, t, hit=None):
    for v in surf.data.vertices:
        x, y = v.co.x, v.co.y
        z = 5.45 + .025 * math.sin(x * 3.1 + t * 3) + .02 * math.sin(y * 5 + t * 2.3)
        if hit is not None and hit > 0:
            r = math.hypot(x, y)
            z += .34 * math.exp(-1.6 * hit) * math.sin(r * 5 - hit * 11) * math.exp(-.35 * abs(r - hit * 2.2))
        v.co.z = z
    surf.data.update()


def giant(loc=(0, 3.0, 3.1), k=3.6):
    b = C.robot()
    b.location, b.scale = loc, (k,) * 3
    return b


def s_everest(S, T):
    """Burghi, as big as a city, holds Mount Everest over a slice of the ocean."""
    surf = tank()
    E = everest()
    b = giant()
    H = rope()
    drop = T.w(9, 3) - T.w(9) + .25

    def anim(t, lt, u):
        k = ease(seg(lt, .1, drop - .1))
        f = ease(seg(lt, drop, drop + 1.6))
        E.location = (0, 0, lerp(lerp(9.6, 6.1, k), 3.4, f))
        H.location = (0, 0, lerp(lerp(9.6, 6.1, k), 7.4, ease(seg(lt, drop, drop + .5))) + 4.46)
        E.rotation_euler = H.rotation_euler = (0, .05 * math.sin(t * 2.2) * (1 - f), .5 * (1 - k))
        a = lerp(2.6, 2.15, k) - .5 * f
        C.act(t, T.amp(t, "B"), look=(0, lerp(.9, -.4, k)), wide=.1, brow=.0, yaw=.12 * math.sin(t * 1.4), nod=lerp(-.12, .16, k), arms=(a, a), blink=lt - 1.2)
        waves(surf, t, lt - drop - .35)
        q = -.55 + .42 * ease(u)
        cam((14.2 * math.sin(q), -13.9 * math.cos(q), 6.4 + 1.0 * u), (0, 0, lerp(6.6, 5.2, f)), 27)
    return anim


def s_sink(S, T):
    """It goes under. All of it. The camera follows the summit down, then finds the water that is left above it."""
    surf = tank()
    E = everest()
    b = giant()
    drops = []
    rnd = random.Random(3)
    wm = K.pbr("dr", (.2, .75, 1), .03, coat=1., alpha=.7)
    for i in range(70):
        s = rnd.uniform(.02, .075)
        a = rnd.uniform(0, 2 * PI)
        drops.append((K.prim("uv_sphere", "dp", wm, None, scale=(s,) * 3, segments=14, ring_count=8), a, rnd.uniform(.8, 2.4), rnd.uniform(2.6, 5.4), rnd.uniform(0, .35)))
    boat = K.empty("boat", (2.9, -.9, 5.50))
    wh = K.pbr("bt", (.95, .95, .95), .3, coat=.5)
    K.prim("cube", "b1", K.pbr("bt2", (.9, .05, .03), .3, coat=.6), boat, scale=(.34, .11, .07), bevel=.04, size=2)
    K.prim("cube", "b2", wh, boat, loc=(-.08, 0, .12), scale=(.14, .075, .07), bevel=.015, size=2)
    K.prim("cylinder", "b3", wh, boat, loc=(-.10, 0, .25), radius=.03, depth=.12, vertices=20)
    fl = K.empty("fl", (0, 0, 0))
    ye = K.pbr("fl", (1, .82, .02), .4, emit=(1, .7, .0), es=.5)
    for z in (0, 1.0):                                       # a bracket for the two kilometres that are left
        K.prim("cube", "fb", ye, fl, loc=(-.0, 0, z), scale=(.24, .02, .018), size=2)
    K.prim("cube", "fc", ye, fl, loc=(0, 0, .5), scale=(.018, .02, .5), size=2)
    und = T.w(10, 3) - T.w(10) + .15
    gap = T.w(10, 5) - T.w(10) + .15

    def anim(t, lt, u):
        f = ease(seg(lt, .0, und + .1))
        E.location = (0, 0, lerp(3.4, .0, f))
        waves(surf, t, lt + .8)
        for o, a, v, h, d in drops:
            q = max(0, lt - d)
            zz = 5.5 + h * q - 5.2 * q * q
            o.location = ((1.3 + v * q) * math.cos(a), (.5 + v * q * .4) * math.sin(a), zz)
            o.hide_render = zz < 5.4 or q <= 0
        g = ease(seg(lt, gap - .3, gap + .25))
        fl.location, fl.scale = (0, -.05, 4.44), (1, 1, max(.001, g * 1.0))
        boat.rotation_euler = (.12 * math.sin(t * 2.4), .16 * math.sin(t * 1.9), .3)
        boat.location.z = 5.55 + .05 * math.sin(t * 2.1)
        C.act(t, T.amp(t, "B"), look=(0, -.6), wide=.1, brow=.0, yaw=-.15 + .2 * g, nod=.18, arms=(.1, lerp(1.6, 1.15, g)), blink=lt - 2.4)
        q = -.13 + .62 * ease(u)
        r = lerp(13.2, 8.2, ease(seg(u, .35, 1)))
        cam((r * math.sin(q), -r * math.cos(q), lerp(6.0, 5.3, u)), (0, 0, lerp(4.2, 4.55, u)), 28)
    return anim


def s_hungry(S, T):
    """Deep crisis, empty stomach. An arc around Ziad, belly first."""
    c = C.cabin()
    z, b = pair(c, .10, -.78, zy=-.1, by=.50, br=.4)
    K.light("AREA", (1.3, -1.6, 1.6), 34, (1, .75, .45), .8, (.1, -.1, 1.3))
    q0 = T.w(11, 5) - T.w(11) + .35

    def anim(t, lt, u):
        C.knock(c, t, [])
        k, q = ease(seg(lt, .1, .7)), ease(seg(lt, q0 - .2, q0 + .2))
        belly = ((.13, -.15, 1.13, .45, 2.5), (-.13, -.15, 1.05, .45, 2.5))
        look = ((.40, -.24, 1.36, -.9, .3), (-.40, -.24, 1.36, -.9, .3))
        hands(z, HANG, belly, k * (1 - q)) if q < .01 else hands(z, belly, look, q)
        K.face(z, brows=lerp(.1, .95, q), lids=lerp(-.25, .5, q), jaw=T.amp(t, "Z"), yaw=lerp(.0, .55 * math.sin(lt * 3), q), pitch=lerp(.22, -.02, q), blink=lt - 1.6)
        C.act(t, 0, look=(.7, .2), wide=.0, brow=.2, yaw=.4, tilt=.12, blink=lt - 2.2)
        a = .95 - 1.25 * ease(u)
        cam((.1 + 1.62 * math.sin(a), -.1 - 1.62 * math.cos(a), 1.0 + .50 * ease(u)), (.08, -.05, 1.12 + .36 * ease(u)), 28)
    return anim


def s_deck(S, T):
    """This morning: sun, blue sea, a gust of wind... and there goes lunch."""
    K.world((.02, .20, .95), 1.1)
    K.Fog(150, 900, (.25, .60, 1.), .10)
    sea = K.pbr("d_sea", (.0, .20, .36), .12, coat=.8, bump=.5, bscale=1.2)
    W = K.terrain("d_w", sea, (260, 260), 260, lambda x, y: .5 * K.fbm(x * .11, y * .16, 2., 5))
    W.location = (0, 0, -3.4)
    wood = K.pbr("d_wood", (.55, .28, .10), .5, bump=.25, bscale=9, coat=.25)
    gapm = K.pbr("d_gap", (.05, .03, .02), .9)
    white = K.pbr("d_white", (.94, .95, .96), .3, coat=.5)
    red = K.pbr("d_red", (.95, .05, .03), .3, coat=.6)
    K.prim("cube", "d_b", gapm, None, loc=(0, 1, -.14), scale=(3.4, 7, .1), size=2)
    for i in range(22):
        K.prim("cube", "d_p", wood, None, loc=(-3.2 + i * .305, 1, -.02), scale=(.145, 7, .02), bevel=.01, size=2)
    K.prim("cube", "d_h", white, None, loc=(0, 1, -1.6), scale=(3.55, 7.2, 1.45), bevel=.2, size=2)
    for s in (-1, 1):
        for z in (.55, 1.0):
            K.tube("d_r", [(s * 3.35, -6, z), (s * 3.35, 8, z)], .03, white)
        for y in range(-6, 9, 2):
            K.prim("cylinder", "d_s", white, None, loc=(s * 3.35, y, .5), radius=.035, depth=1.05, vertices=20)
    K.prim("cube", "d_c", white, None, loc=(0, 6.2, 1.5), scale=(2.1, 1.3, 1.5), bevel=.08, size=2)
    for x in (-1.2, 0, 1.2):
        K.prim("cylinder", "d_win", K.pbr("d_gl", (.02, .10, .16), .05, coat=1.), None, loc=(x, 4.88, 1.9), rot=(PI / 2, 0, 0), radius=.32, depth=.06, vertices=48)
        K.prim("torus", "d_wr", K.pbr("d_br", (.9, .55, .16), .25, 1.), None, loc=(x, 4.86, 1.9), rot=(PI / 2, 0, 0), major_radius=.34, minor_radius=.04, major_segments=48)
    bu = K.prim("torus", "d_buoy", red, None, loc=(3.3, 1.4, .72), rot=(0, PI / 2, 0), major_radius=.34, minor_radius=.09, major_segments=64)
    K.light("SUN", (0, 0, 10), 6.0, (1, .90, .72), .02, None).rotation_euler = (.75, .35, .5)
    z = C.ziad((-.35, .9, 0), .55)
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (-1.6, 1.7, 0), (0, 0, .5), (.88,) * 3
    L = C.lunch()
    L.scale = (1.5,) * 3
    clouds = K.pbr("d_cl", (1, 1, 1), 1., emit=(1, 1, 1), es=.55)
    rnd = random.Random(2)
    for i in range(7):
        x, y = rnd.uniform(-90, 90), rnd.uniform(95, 125)
        for j in range(7):
            K.prim("uv_sphere", "cl", clouds, None, loc=(x + rnd.uniform(-9, 9), y, rnd.uniform(16, 38) * .2 + 14 + i * 2.2), scale=(rnd.uniform(4, 8), 4, rnd.uniform(2, 3.6)), segments=24, ring_count=14)

    def anim(t, lt, u):
        k = ease(seg(lt, .0, .35))
        q = seg(lt, .15, 3.3)
        L.location = (lerp(.15, 2.6, q) + .25 * math.sin(lt * 4), lerp(.0, -2.35, q), 1.62 + 1.2 * q - .55 * q * q + .18 * math.sin(lt * 5))
        L.rotation_euler = (lt * 1.5, lt * 1.1, lt * 2.1)
        h = 1 - ease(seg(lt, 2.3, 2.9))
        hands(z, HANG, ((.34, -.52, 1.72 + .05 * math.sin(t * 13), -.6, 1.1), (-.10, -.55, 1.66 - .05 * math.sin(t * 13), -.6, 1.1)), k * h)
        z.location = (-.35 + .45 * ease(seg(lt, .1, 1.4)), .9 - .35 * ease(seg(lt, .1, 1.4)), .03 * abs(math.sin(lt * 9)) * (lt < 1.4))
        K.face(z, brows=.9, lids=.8, jaw=.55 * h + .12, yaw=.15, pitch=-.12, lean=.05)
        C.act(t, 0, look=(.8, .4), wide=.5, brow=-.6, yaw=.35, arms=(.5 * k, 1.9 * k + .15 * math.sin(t * 14)), blink=lt - 1.8)
        cam((1.7 - 1.0 * ease(u), -3.5 + .3 * u, .80 + .35 * u), (lerp(.0, .75, ease(u)), .5, 1.52), 25, roll=.05 * math.sin(lt * 1.7))
        return {"depth": 0}
    return anim


def s_vow(S, T):
    """The hero shot he thinks he deserves: from the floor, red light, one finger in the air."""
    c = C.cabin()
    z, b = pair(c, .0, -.92, zy=.15, by=.70, br=.5)
    c["key"].data.energy = 40
    K.light("AREA", (-1.2, -1.2, .4), 26, (1, .25, .12), .6, (0, .1, 1.5))
    K.light("AREA", (.5, -1.9, 1.7), 30, (1, .86, .7), .8, (0, .1, 1.6))
    K.light("AREA", (1.4, .9, 2.2), 60, (.2, .7, 1), .6, (0, .1, 1.6))
    p0 = T.w(13, 1) - T.w(13) + .35

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 40
        k = ease(seg(lt, p0 - .2, p0 + .15))
        hands(z, ((.20, -.30, 1.28, .2, 1.2), HANG[1]), ((.30, -.14, 1.06, .7, .9), (-.36, -.26, 1.92, -1.4, .2)), k)
        K.face(z, brows=lerp(.3, -.25, k), lids=lerp(.1, .25, k), jaw=T.amp(t, "Z"), yaw=lerp(-.35, .12, k), pitch=-.12, blink=lt - .6)
        C.act(t, 0, look=(.8, .5), wide=.2, brow=-.3, yaw=.5, blink=lt - 1.9)
        cam((.42 - .72 * ease(u), -1.30, .42 + .16 * u), (0, .1, 1.46), 24, roll=-.10 + .16 * u)
    return anim


def s_list(S, T):
    """Burghi's belly prints the list of suspects. Then the door again."""
    c = C.cabin()
    b = C.robot()
    b.location, b.scale = (0, -.10, .02), (1.02,) * 3
    z = C.ziad((.78, .75, 0), -.55)
    K.light("AREA", (-.9, -1.7, 1.7), 36, (1, .85, .65), .9, (0, -.2, .9))
    m = K.pbr("paper", (.96, .93, .84), .85)
    nt = m.node_tree
    im = nt.nodes.new("ShaderNodeTexImage")
    im.image = bpy.data.images.load(os.path.join(K.HERE, "assets", "suspects.png"))
    uv = nt.nodes.new("ShaderNodeUVMap")
    nt.links.new(uv.outputs[0], im.inputs[0])
    nt.links.new(im.outputs[0], nt.nodes["Principled BSDF"].inputs["Base Color"])
    N = 60
    pv = [(x, 0, 0) for _ in range(N + 1) for x in (-.10, .10)]
    P = K.mesh("strip", pv, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(N)], m)
    ul = P.data.uv_layers.new(name="u")
    for p in P.data.polygons:
        for li, vi in zip(p.loop_indices, p.vertices):
            ul.data[li].uv = (vi % 2, (vi // 2) / N)
    K.prim("cube", "slot", K.pbr("sl", (.01, .01, .012), .5), bpy.data.objects["b_body"], loc=(0, -.246, .165), rot=(.05, 0, 0), scale=(.115, .012, .014), bevel=.004, size=2)
    k0 = T.k[0][0]

    def anim(t, lt, u):
        C.knock(c, t, T.k[0])
        hit = ease(seg(t, k0, k0 + .15))
        L = .10 + .72 * ease(seg(lt, .25, 2.1)) + .012 * math.sin(lt * 40) * (lt < 2.1)      # how much paper is out
        b.location.z = .02 + .008 * math.sin(lt * 44) * (lt < 2.1)
        o = bpy.data.objects["b_body"].matrix_world @ Vector((0, -.262, .160))
        for i in range(N + 1):                              # the end of the picture comes out first: v=0 at the free end
            s = L * (1 - i / N)
            y = -.42 * (1 - math.exp(-2.2 * s)) - .03 * math.sin(s * 9 + t * 3) * s
            zz = -.80 * s * s / (s + .28) + .02 * math.sin(s * 11 - t * 4) * s
            for j, x in enumerate((-.10, .10)):
                P.data.vertices[2 * i + j].co = (o.x + x, o.y + y, max(.03, o.z + zz))
        for p in P.data.polygons:                           # show only the part that is out, at a fixed scale
            for li, vi in zip(p.loop_indices, p.vertices):
                P.data.uv_layers[0].data[li].uv = (vi % 2, (1 - (vi // 2) / N) * 0 + (vi // 2) / N * L / .82)
        P.data.update()
        C.act(t, T.amp(t, "B"), look=(lerp(0, .9, hit), lerp(-.7, .4, hit)), wide=.15 + .85 * hit, brow=lerp(.0, -1, hit), yaw=lerp(.0, .55, hit), nod=.12 * (1 - hit), arms=(.35, .35 + .9 * hit), blink=lt - 1.7, shake=hit)
        hands(z, HANG, GUARD, hit, hit)
        K.face(z, brows=.5 + .5 * hit, lids=.2 + .8 * hit, jaw=.18 * hit, yaw=lerp(-.35, .9, hit), pitch=.12 * (1 - hit), blink=lt - .9)
        q = ease(seg(t, k0 - .45, k0 + .1))
        cam((lerp(-.75, .05, ease(seg(lt, 0, 3.6))), lerp(-1.95, -1.88, u), lerp(1.05, 1.25, q)), (lerp(.0, .10, q), -.20, lerp(.72, 1.05, q)), 24)
        return {"fade": ease(seg(t, T.dur - .12, T.dur))}
    return anim


TITLE = None
SOURCES = [(9, 10, "NOAA Ocean Exploration")]


# ---------- sound ----------
def music_moves(T):
    return [("cut", T.w(2) + .2, T.we(3) + .3), ("lift", T.w(5), T.w(6)), ("cut", T.w(6) - .3, T.we(7) + .4), ("lift", T.w(9), T.we(10)), ("cut", T.k[0][0] - .5, T.dur)]


def sfx(T):
    out = [("ding", T.w(1) + .1, -8), ("boing", T.w(2) + .1, -8), ("rumble", T.w(5) - .1, 2), ("bubble", T.w(5), 0), ("groan", T.w(6) - .3, -4), ("ding", T.w(7, 2) + .2, -6),
           ("rumble", T.w(8), -4), ("boom", T.w(9, 3) + .75, 0), ("bubble", T.w(10), -2), ("ding", T.w(10, 5), -7), ("groan", T.w(11) + .3, -8), ("riser", T.w(13) - .1, -9), ("ding", T.w(14) + .1, -9)]
    for q in T.k[0]:
        out += [("thud", q, 7), ("clang", q, -9)]
    return out
