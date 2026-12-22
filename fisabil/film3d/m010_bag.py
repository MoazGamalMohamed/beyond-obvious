"""FS-M001 «من على الباب؟», scene 10: who is at the door. A bag. And the name on the bag.

Lines: 0 Z the arm | 1 B I touch something, soft, two handles | 2 B got it | 3 Z who, what | 4 B a plastic bag | 5 Z a bag? | 6 B it was caught on the door from the start | 7 B with a bottle that knocked |
8 Z why was it not crushed | 9 B you said it: water is not crushed | 10 Z who threw it, I will judge him | 11 B his name is on the bag | 12 Z I want to hear the name | 13 B this is the lunch of... Ziad |
14 B so you are the one who knocked | 15 Z we took it, case closed, the sea floor is clean | 16 B did you lose two lunches | 17 Z no, one | 18 B then whose is this.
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
    import sea4 as Z4
    from mathutils import Matrix, Vector, noise
    from m001_knock import GLASS, GUARD, HANG, INK, MOUTH, UP, cam, hands, live, pair
    from m005_lights import dark, eyes_glow, specks, window_out
    from m006_press import grip
    from m007_fish import bottle_mesh
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_tap",)
TAG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img", "tag_lunch.png")


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_arm)), dict(t0=w(1) - .35, f=live(s_touch)), dict(t0=w(1, 3) - .15, f=live(s_horns)), dict(t0=w(2) - .3, f=live(s_grab)), dict(t0=w(3) - .25, f=live(s_who)),
            dict(t0=w(4) - .45, f=live(s_bag)), dict(t0=w(5) - .35, f=live(s_flat)), dict(t0=w(6) - .3, f=live(s_replay)), dict(t0=w(7) - .3, f=live(s_tap)), dict(t0=w(8) - .7, f=live(s_why)),
            dict(t0=w(9) - .3, f=live(s_full)), dict(t0=w(10) - .4, f=live(s_rage)), dict(t0=w(10, 6) - .3, f=live(s_judge)), dict(t0=w(11) - .35, f=live(s_label)), dict(t0=w(12) - .25, f=live(s_want)),
            dict(t0=w(13) - .3, f=live(s_name)), dict(t0=w(14) - .3, f=live(s_you)), dict(t0=w(15) - .4, f=live(s_clean)), dict(t0=w(16) - .45, f=live(s_two)), dict(t0=w(17) - .3, f=live(s_one)), dict(t0=w(18) - .3, f=live(s_second))]


def swim(st, t, a=.1):
    for o, p, ph, v in st:
        o.location = p + Vector((a * math.sin(t * v + ph), 0, a * math.cos(t * v + ph)))


def hatch_out():
    """The door seen from the sea: a steel ring in an orange hull, a wheel, and a lever that catches things."""
    hull, stl, dk = K.pbr("hu", (1., .27, .004), .55, bump=.03, bscale=3), K.pbr("st", (.45, .48, .53), .22, 1.), K.pbr("dk", (.03, .035, .045), .4, coat=.4)
    n, m = 96, 28
    v = []
    for j in range(m + 1):
        r = 1.05 + 5.2 * j / m
        for i in range(n):
            a = 2 * PI * i / n
            v.append((r * math.cos(a), .09 * r * r * .55 - .05, r * math.sin(a)))
    K.mesh("hu", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m) for i in range(n)], hull)
    K.prim("torus", "rm", stl, None, loc=(0, -.02, 0), rot=(PI / 2, 0, 0), major_radius=1.06, minor_radius=.14, major_segments=96, minor_segments=28)
    K.prim("cylinder", "dr", K.pbr("dr", (.02, .28, .26), .3, coat=.6), None, loc=(0, .08, 0), rot=(PI / 2, 0, 0), radius=1.0, depth=.12, vertices=96, bevel=.03)
    for k in range(16):
        a = 2 * PI * k / 16
        K.prim("cylinder", "bt", dk, None, loc=(1.06 * math.cos(a), -.17, 1.06 * math.sin(a)), rot=(PI / 2, 0, 0), radius=.045, depth=.05, vertices=6)
    W = K.empty("wh", (-.12, -.16, .12))
    red = K.pbr("rd", (.85, .03, .02), .25, coat=.7)
    K.prim("torus", "w1", red, W, rot=(PI / 2, 0, 0), major_radius=.36, minor_radius=.04, major_segments=64)
    for k in range(3):
        a = PI * k / 3
        K.prim("cylinder", "w2", red, W, rot=(PI / 2 * 0, a, 0), radius=.026, depth=.70, vertices=20)
    K.tube("lv", [(.30, .0, .62), (.36, -.24, .62), (.60, -.27, .60), (.66, -.27, .72)], .034, stl)
    return W


def tag(R, loc=(-.02, -.215, -.02), s=.15):
    """The label, tied to the bag."""
    E = K.empty("tag", loc, R)
    Z4.tag_plane("tg", TAG, s, s * .583, E)
    K.prim("cube", "tb", K.pbr("tb", (.75, .60, .30), .8), E, loc=(0, .006, 0), scale=(s * 1.04, .004, s * .62), bevel=.004, size=2)
    return E


def head_off(z):
    """Where the middle of the head sits, seen from its bone (call before posing)."""
    bpy.context.view_layer.update()
    return z.pose.bones["FK-Head"].matrix.inverted() @ Matrix.Translation((0, .0, 1.70))


def on_head(z, E, off):
    bpy.context.view_layer.update()
    E.matrix_world = z.matrix_world @ z.pose.bones["FK-Head"].matrix @ off


def s_arm(S, T):
    """Out comes the arm, joint after joint, over our heads and round to the door."""
    K.world((.004, .012, .045), 1)
    K.Fog(10, 40, (.010, .028, .085), .6)
    Z4.ooze(seed=21.)
    sub = K.submarine()
    K.head_beams(sub, 1500, .5, 9)
    sub.location, sub.rotation_euler = (0, 0, 1.36), (0, 0, .95)
    M = Z4.arm("arm", 1.05)
    M["root"].location, M["root"].rotation_euler = (.62, -.62, 1.55), (0, 0, -.55)
    K.prim("cylinder", "ab", K.pbr("ab", (.35, .37, .4), .25, 1.), None, loc=(.60, -.58, 1.40), radius=.22, depth=.34, vertices=48, bevel=.04)
    K.light("AREA", (4, -5, 5), 560, (1, .93, .82), 2, (.8, 0, 1.4))
    K.light("AREA", (-5, 4, 4), 600, (.25, .5, 1), 3, (0, 0, 1))
    st = specks(100, ((-9, 9), (-5, 12), (0, 7)), 71, ((.9, .95, 1),), (.006, .018), 1.4)

    def anim(t, lt, u):
        swim(st, t)
        k = [ease(seg(lt, .25 + .32 * i, .95 + .36 * i)) for i in range(3)]
        Z4.arm_pose(M, (lerp(-1.45, -.62, k[0]) + .02 * math.sin(t * 6), lerp(2.7, .50, k[1]), lerp(-2.5, .55, k[2])), 2.2 * k[2], .1 + .9 * ease(seg(lt, 1.7, 2.1)))
        cam((lerp(5.6, 3.6, ease(u)), lerp(-4.6, -5.2, u), lerp(.6, 1.35, u)), (lerp(.6, 1.6, u), -.8, lerp(1.4, 1.65, u)), 28, roll=-.07 + .11 * u)
        return {"depth": 10935}
    return anim


def ghost(back=900, glow=(.30, .55, 1)):
    """The thing at the door against the light: only a shape with two horns."""
    K.world((.002, .006, .022), 1)
    K.Fog(5, 22, (.03, .07, .20), .8)
    R = C.lunch()
    R.scale = (2.1,) * 3
    for m in bpy.data.materials:
        if m.name.startswith("l_bag"):
            m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 1
    K.light("AREA", (.3, 3.4, 1.6), back, glow, 1.7, (0, 0, .1))
    K.prim("uv_sphere", "gl", K.beam_mat("gl", glow, .75, 3.2), None, loc=(0, 7.5, .3), scale=(4.6, 3.9, 3.9), segments=64, ring_count=40)
    K.light("AREA", (-3.2, -2.5, 2), 16, (.6, .8, 1), .8, (0, 0, 0))
    return R


def s_touch(S, T):
    """A finger of steel, and something that gives way."""
    R = ghost()
    M = Z4.arm("arm", .75)
    st = specks(90, ((-5, 5), (-1, 5), (-3, 3)), 73, ((.8, .9, 1),), (.004, .014), 1.6)
    p0 = [T.w(1, k) - T.w(1) + .35 for k in (0, 1, 2)]

    def anim(t, lt, u):
        swim(st, t)
        k = sum(math.sin(PI * seg(lt, p, p + .5)) for p in p0)
        M["root"].location, M["root"].rotation_euler = (-2.95 + .22 * k, -.42, .55), (0, 0, .13)
        Z4.arm_pose(M, (-.12 + .03 * math.sin(t * 5), .32, -.10), t * .6, .12)
        R.scale = (2.1 * (1 - .13 * k), 2.1 * (1 + .06 * k), 2.1 * (1 + .07 * k))
        R.location = (.35 + .10 * k, 0, -.05 + .05 * math.sin(t * 1.3))
        R.rotation_euler = (.0, .10 * k + .05 * math.sin(t * 1.7), .3 * math.sin(t * .9))
        cam((lerp(-1.5, .4, ease(u)), lerp(-3.9, -3.3, u), lerp(-.55, .25, u)), (lerp(-.35, .15, u), 0, .15), 30, roll=lerp(.09, -.05, u))
        return {"depth": 10935}
    return anim


def s_horns(S, T):
    """Two handles! Burghi shows how big. Ziad understands: horns."""
    c = C.cabin()
    dark(c, 46)
    z, b = pair(c, .44, -.30, zy=-.10, by=-.55, zr=-.25)
    K.light("AREA", (-.7, -1.9, .75), 20, (.3, 1, .75), .5, (-.2, -.4, 1.3))
    K.light("AREA", (1.1, -1.6, 2.1), 15, (1, .8, .6), .6, (.3, -.2, 1.3))
    a0 = T.w(1, 4) - T.w(1, 3) + .1

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 44
        k = ease(seg(lt, a0, a0 + .3))
        C.act(t, T.amp(t, "B"), look=(lerp(-.4, .8, k), .3), wide=.5 + .5 * k, brow=-1, yaw=lerp(0, .3, k), tilt=.08 * math.sin(t * 6) * k, arms=(lerp(1.2, 3.0, k), lerp(1.2, 3.0, k)), blink=lt - .7, shake=.5 * k)
        hands(z, HANG, ((.17, -.24, 1.52, -1.2, .5), (-.17, -.24, 1.52, -1.2, .5)), ease(seg(lt, a0 + .35, a0 + .6)))
        K.face(z, brows=1, lids=.3 + .7 * k, jaw=.5 * ease(seg(lt, a0 + .35, a0 + .6)), yaw=-.35, pitch=.06, blink=lt - .4)
        cam((lerp(-.45, .22, ease(u)), lerp(-1.95, -1.80, u), lerp(1.05, 1.25, u)), (.0, -.35, lerp(1.18, 1.30, u)), 25, roll=-.09 + .12 * u)
        return {"depth": 10935}
    return anim


def s_grab(S, T):
    """The claw shuts. The horned thing folds in the middle and blows bubbles."""
    R = ghost(1100, (1, .45, .20))
    M = Z4.arm("arm", .85)
    rnd = random.Random(5)
    bm = K.pbr("bu", (.8, .95, 1), .03, coat=1., alpha=.30)
    bu = [(K.prim("uv_sphere", "bu", bm, None, segments=20, ring_count=14), rnd.uniform(-1, 1), rnd.uniform(-1, .2), rnd.uniform(.7, 1.6), rnd.uniform(.015, .065), rnd.uniform(0, .5)) for _ in range(46)]
    st = specks(80, ((-5, 5), (-1, 5), (-3, 3)), 75, ((1, .85, .7),), (.004, .014), 1.6)
    h = .38

    def anim(t, lt, u):
        swim(st, t)
        k = ease(seg(lt, .0, h))
        q = max(0, lt - h)
        w = math.exp(-4 * q) * math.sin(q * 24) * (q > 0)
        pull = ease(seg(lt, h + .5, h + 1.1))
        M["root"].location, M["root"].rotation_euler = (lerp(-3.7, -2.62, k) - .25 * pull, -.10, .62 + .15 * pull), (0, 0, .0)
        Z4.arm_pose(M, (-.10, .34, -.10), 0, .95 if q <= 0 else .95 - .75 * ease(seg(lt, h - .05, h + .1)))
        s = 2.1
        R.scale = (s * (1 - .16 * (q > 0) + .10 * w), s * (1 + .10 * w), s * (1 + .05 * (q > 0) - .12 * w))
        R.location = (.12 - .25 * pull, 0, -.02 + .15 * pull)
        R.rotation_euler = (0, .25 * w, .15 * w)
        for o, x, y, v, r, d in bu:
            g = q - d * .5
            o.hide_render = g <= 0
            g = max(0, g)
            o.location = (x * (.4 + .5 * g) + .06 * math.sin(t * 9 + x * 9), y * .6, .2 + v * g * 1.6)
            o.scale = (r, r, r * .8)
        cam((lerp(1.6, .5, ease(u)), lerp(-3.7, -3.0, ease(u)), lerp(.55, -.1, u)), (-.05, 0, .12), 30, roll=-.10 + .14 * u + .02 * w)
        return {"depth": 10935}
    return anim


def s_who(S, T):
    """Ziad's face and nothing else: who is it, what is it?"""
    c = C.cabin()
    dark(c, 30)
    z, b = pair(c, .0, -.95, zy=-.30, by=.55)
    K.light("AREA", (-.9, -1.7, 1.2), 16, (.25, .6, 1), .5, (0, -.4, 1.55))
    K.light("AREA", (.9, -1.5, 2.0), 20, (1, .75, .45), .5, (0, -.4, 1.55))
    a0 = T.w(3, 2) - T.w(3) + .1

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 34
        k = ease(seg(lt, a0, a0 + .2))
        hands(z, HANG)
        K.face(z, brows=.6 + .4 * k, lids=.4 + .5 * k, jaw=T.amp(t, "Z"), yaw=lerp(-.35, .35, k), pitch=-.02, lean=.16, blink=lt - .7)
        C.act(t, 0, look=(.5, .2), wide=.7, brow=-1, yaw=.2, blink=lt - 1.1)
        cam((lerp(-.42, .34, ease(u)), lerp(-1.42, -1.02, u), lerp(1.46, 1.56, u)), (.0, -.35, 1.55), 30, roll=lerp(-.14, .10, u))
        return {"depth": 10935}
    return anim


def s_bag(S, T):
    """Lights! The horror of the deep, live on stage: a plastic bag."""
    K.world((.006, .02, .07), 1)
    K.Fog(7, 30, (.016, .05, .15), .6)
    Z4.ooze(z=-1.5, seed=23.)
    R = C.lunch()
    R.scale = (2.5,) * 3
    M = Z4.arm("arm", .9)
    K.light("SPOT", (.5, -4.2, 4.4), 900, (1, .96, .88), .10, (0, 0, .1), None, 26, .4)
    K.light("AREA", (-3, 3.5, 2), 480, (.2, .55, 1), 1.8, (0, 0, 0))
    K.light("AREA", (3.4, 2.4, 0), 330, (1, .35, .55), 1.6, (0, 0, 0))
    K.light("AREA", (-2.4, -3.6, .6), 60, (.8, .9, 1), 1.4, (0, 0, 0))
    st = specks(110, ((-7, 7), (-1, 9), (-1.4, 5)), 77, ((.8, .9, 1), (1, .8, .7)), (.005, .018), 1.6)
    on = T.w(4, 1) - T.w(4) + .42

    def anim(t, lt, u):
        swim(st, t)
        k = ease(seg(lt, on - .06, on + .06))
        for o in bpy.data.objects:
            if o.type == "LIGHT":
                if "e0" not in o:
                    o["e0"] = o.data.energy
                o.data.energy = o["e0"] * lerp(.10, 1, k)
        R.location = (0, 0, .15 + .05 * math.sin(t * 1.6))
        R.rotation_euler = (.05 * math.sin(t * 1.1), .10 * math.sin(t * 1.4), .5 * lt - .7)
        M["root"].location, M["root"].rotation_euler = (-2.35, .0, 2.35), (0, 0, 0)
        Z4.arm_pose(M, (.12 + .02 * math.sin(t * 2), .45, .50), 1.2, .12)
        cam((lerp(-1.3, 1.2, ease(u)), lerp(-4.6, -3.6, ease(u)), lerp(-.75, .35, u)), (0, 0, lerp(.35, .25, u)), 29, roll=.07 - .10 * u)
        return {"depth": 10935}
    return anim


def s_flat(S, T):
    """Ziad's face, after eleven kilometres of fear. Burghi rises slowly behind him."""
    c = C.cabin()
    z, b = pair(c, .05, -.62, zy=-.45, by=.45)
    K.light("AREA", (.8, -1.9, 2.0), 24, (1, .86, .66), .8, (0, -.4, 1.4))
    k1 = max(1.0, (T.we(5) - T.w(5)) * .45 + .3)

    def anim(t, lt, u):
        C.knock(c, t, [])
        k = ease(seg(lt, k1, k1 + .3))
        hands(z, HANG, ((.34, -.24, 1.12, -.2, .9), (-.34, -.24, 1.12, -.2, .9)), k)
        K.face(z, brows=lerp(.0, .8, k), lids=lerp(-.38, .15, k), jaw=T.amp(t, "Z"), yaw=lerp(.0, -.22, k), pitch=.03, blink=lt - .6)
        C.act(t, 0, look=(.2, -.2), wide=.1, brow=-.5, yaw=.25, tilt=.10, nod=.05, arms=(.1, .5 + .5 * k), blink=lt - 1.2)
        cam((lerp(.42, -.18, ease(u)), lerp(-2.15, -1.50, u), lerp(1.34, 1.48, u)), (-.06, -.3, lerp(1.32, 1.46, u)), 29, roll=.05 - .08 * u)
        return {"depth": 10935}
    return anim


def s_replay(S, T):
    """The whole film again in three seconds, from behind: the guest was on the door all along."""
    fog = K.Fog(6, 26, (0, .3, .5), .5)
    W = hatch_out()
    R = C.lunch()
    R.scale = (1.15,) * 3
    rnd = random.Random(8)
    st = [(K.prim("uv_sphere", "ln", K.pbr("ln", (.8, .95, 1), .1, emit=(.6, .85, 1), es=.6, alpha=.6), None, scale=(.010, .010, .20), segments=8, ring_count=8), rnd.uniform(-3.4, 3.4), rnd.uniform(-1.9, -.5), rnd.uniform(0, 7)) for _ in range(90)]
    key = K.light("AREA", (-2, -3.6, 4), 300, (1, 1, 1), 2, (0, 0, 0))
    rim = K.light("AREA", (3, -2.5, -2), 120, (.3, .8, 1), 2, (0, 0, 0))
    cols = [(.05, .55, .85), (.02, .30, .75), (.02, .10, .45), (.008, .02, .12)]

    def anim(t, lt, u):
        q = min(2.999, u * 3)
        i = int(q)
        col = [lerp(a, b, q - i) for a, b in zip(cols[i], cols[i + 1])]
        K.world(col, 1)
        fog.col(col)
        lit = lerp(1, .26, u)
        key.data.energy, rim.data.energy = 360 * lit, 160 * (1 - .4 * u)
        key.data.color = (lerp(1, .75, u), lerp(1, .85, u), 1)
        for o, x, y, z in st:                                 # we fall, so the sea flies up
            o.location = (x, y, (z + lt * 9) % 7 - 3.5)
        fl = .16 * math.sin(t * 13) + .10 * math.sin(t * 21)
        R.location = (.52 + .03 * math.sin(t * 9), -.42 + .02 * math.sin(t * 15), .42 + .06 * math.sin(t * 8))
        R.rotation_euler = (-.5 + fl, .35 * math.sin(t * 7), .25 * math.sin(t * 11))
        R.scale = (1.15 * (1 + .06 * math.sin(t * 17)), 1.15, 1.15 * (1 + .08 * math.sin(t * 13)))
        W.rotation_euler = (0, .10 * math.sin(t * 5), 0)
        cam((lerp(-1.9, 1.5, ease(u)) + .02 * math.sin(t * 31), lerp(-3.9, -2.9, u), lerp(-.7, .9, u) + .02 * math.sin(t * 27)), (lerp(.05, .35, u), 0, lerp(.05, .30, u)), 27, roll=lerp(.16, -.10, u))
        return {"depth": int(lerp(60, 10900, u) // 10 * 10)}
    return anim


def s_tap(S, T):
    """The culprit in the act: a glass bottle, a steel door, three blows."""
    K.world((.006, .02, .08), 1)
    K.Fog(5, 20, (.012, .04, .14), .7)
    hatch_out()
    R = C.lunch()
    bt = bpy.data.objects["l_bottle"]
    base = bt.location.copy()
    K.light("AREA", (-2.2, -3.0, 2.8), 150, (1, .94, .85), 1, (.4, 0, .3))
    K.light("AREA", (3, -1.6, -.6), 120, (.25, .6, 1), 1.2, (.4, 0, .3))
    st = specks(70, ((-3, 3), (-2.5, -.3), (-2, 2)), 79, ((.8, .9, 1),), (.003, .010), 1.4)
    wm = K.pbr("wv", (.7, .9, 1), .1, emit=(.55, .8, 1), es=1.2, alpha=.5)
    rings = [[K.prim("torus", "wv", wm, None, rot=(PI / 2, 0, 0), major_radius=1, minor_radius=.022, major_segments=96) for _ in (0, 1)] for _ in range(3)]
    d = T.w(7, 5) - T.w(7) + .3
    hit = [d + .05, d + .36, d + .67]

    def anim(t, lt, u):
        swim(st, t, .05)
        x = 0
        for h in hit:                                         # draw back, strike, ring
            x += -.55 * math.sin(PI * seg(lt, h - .26, h)) * (lt < h) + .10 * math.exp(-9 * max(0, lt - h)) * (lt >= h)
        R.scale = (1.5,) * 3
        R.location = (.50, -.60 + .22 * x, .22)
        R.rotation_euler = (.42 * x + .05 * math.sin(t * 2), .06 * math.sin(t * 1.5), .35)
        bt.location = base + Vector((-.02, .13 - .10 * x, .03))
        bt.rotation_euler = (-.75 + .9 * x, .20, 0)
        for (a, b), h in zip(rings, hit):
            for k, o in enumerate((a, b)):
                q = (lt - h - .08 * k) / .5
                o.hide_render = not 0 < q < 1
                q = min(1, max(0, q))
                o.scale = (lerp(.10, 1.3, ease(q)), lerp(.10, 1.3, ease(q)), 1 - q + .01)
                o.location = (.62, -.30, .62)
        jolt = sum(math.exp(-14 * (lt - h)) * (lt >= h) for h in hit)
        e = ease(u)
        cam((lerp(-1.4, 2.35, e), lerp(-3.0, -1.75, e), lerp(.9, .75, u) + .03 * jolt), (lerp(.35, .55, e), -.3, lerp(.25, .45, e)), 30, roll=lerp(-.07, .08, u) + .03 * jolt)
        return {"depth": 10935}
    return anim


def s_why(S, T):
    """Ziad's nose on the glass, and the accused hanging right before it."""
    c, b = window_out(-.75)
    b.scale = (.80,) * 3
    z = C.ziad((.10, -1.45, .0), .0)
    R = C.lunch()
    R.scale = (1.0,) * 3
    M = Z4.arm("arm", .55)
    K.light("AREA", (-1.8, -4.6, 2.9), 60, (1, .94, .86), 1.0, (.2, -2.6, 1.6))
    K.light("AREA", (1.9, -3.7, 1.0), 26, (.3, .65, 1), .9, (.2, -2.6, 1.6))
    K.light("AREA", (.1, -2.0, 2.4), 9, (1, .85, .65), .4, (.1, -1.6, 1.5))
    q0 = T.w(8, 1) - T.w(8) + .6

    def anim(t, lt, u):
        c["key"].data.energy = 32
        k = ease(seg(lt, q0 - .1, q0 + .2))
        hands(z, HANG, ((.26, -.52, 1.42, -1.35, .1), (-.26, -.52, 1.42, -1.35, .1)), 1)
        K.face(z, brows=lerp(.8, .3, k), lids=lerp(.5, .1, k), jaw=T.amp(t, "Z"), yaw=.16, pitch=.05, lean=.14, blink=lt - 1.5)
        C.act(t, 0, look=(.8, .0), wide=.2, brow=-.4, yaw=.4, arms=(.3, .3), blink=lt - .9)
        R.location = (.62 + .02 * math.sin(t * 1.8), -2.85, 1.42 + .02 * math.sin(t * 2.3))
        R.rotation_euler = (.05 * math.sin(t * 2), .10 * math.sin(t * 1.6), .35 * math.sin(t * .9))
        M["root"].location, M["root"].rotation_euler = (2.55, -2.85, 2.55), (0, 0, PI)
        Z4.arm_pose(M, (.16, .42, .30), 1.2, .15)
        cam((lerp(1.55, .30, ease(u)), lerp(-5.1, -4.5, ease(u)), lerp(1.35, 1.65, u)), (.24, -2.4, 1.56), 33, roll=-.05 + .08 * u)
        return {"depth": 10935}
    return anim


def s_full(S, T):
    """The bottle is full of water, and very proud of it: it shows its muscles."""
    K.world((.02, .10, .18), 1)
    K.Fog(6, 26, (.01, .16, .20), .55)
    sand = K.pbr("snd", (.52, .40, .26), .9, bump=.5, bscale=6)
    K.terrain("snd", sand, (40, 40), 180, lambda x, y: .14 * K.fbm(x * .5, y * .5, 6.) - 1.05 + .02 * max(0, y) ** 1.5)
    G = K.empty("bot", (0, 0, -1.0))
    G.scale = (2.0,) * 3
    gl = K.pbr("gg", (.03, .55, .22), .04, coat=1., alpha=.36)
    wat = K.pbr("wa", (.0, .28, .85), .05, coat=1., alpha=.85, emit=(.0, .30, .95), es=.25)
    bottle_mesh("gl", gl, G)
    inn, _ = bottle_mesh("in", wat, G)
    inn.scale = (.92, .92, .955)
    K.prim("cylinder", "cp", K.pbr("cap", (1, .12, .04), .3, coat=.6), G, loc=(0, 0, .985), radius=.075, depth=.075, vertices=40, bevel=.012)
    wh, bk = K.pbr("ew", (1, 1, 1), .1, coat=1.), K.pbr("eb", (.01, .01, .02), .05, coat=1.)
    E = []
    for s in (-1, 1):
        e = K.empty("ey", (s * .066, -.165, .56), G)
        K.prim("uv_sphere", "e1", wh, e, scale=(.056, .024, .062), segments=32, ring_count=20)
        K.prim("uv_sphere", "e2", bk, e, loc=(-s * .008, -.021, 0), scale=(.024, .010, .030), segments=20, ring_count=14)
        E.append(e)
    K.tube("mo", [(-.05, -.172, .455), (-.02, -.178, .438), (.02, -.178, .438), (.055, -.170, .465)], .008, bk, G)
    red = K.pbr("gv", (.95, .06, .03), .3, coat=.5)
    skin = K.pbr("bm", (.02, .55, .24), .15, coat=1., sss=.3)
    AR = []
    for s in (-1, 1):
        U = K.empty("ua", (s * .155, 0, .60), G)
        up = K.prim("uv_sphere", "u", skin, U, loc=(s * .12, 0, 0), scale=(.14, .035, .035), segments=32, ring_count=20)
        F = K.empty("fa", (s * .24, 0, 0), U)
        K.prim("uv_sphere", "f", skin, F, loc=(s * .09, 0, 0), scale=(.11, .030, .030), segments=32, ring_count=20)
        K.prim("uv_sphere", "gl", red, F, loc=(s * .21, 0, 0), scale=(.062, .055, .058), segments=32, ring_count=20)
        bi = K.prim("uv_sphere", "bi", skin, U, loc=(s * .125, 0, .02), scale=(.06, .036, .03), segments=32, ring_count=20)
        AR.append((U, F, bi, s))
    am = K.pbr("arr", (.01, .40, 1), .12, coat=1., emit=(.01, .40, 1), es=.9)
    Ar = []
    for k in range(10):
        e = K.empty("ar")
        K.prim("cone", "ah", am, e, loc=(.10, 0, 0), rot=(0, -PI / 2, 0), radius1=.09, radius2=.006, depth=.18, vertices=24)
        K.prim("cylinder", "as", am, e, loc=(.29, 0, 0), rot=(0, PI / 2, 0), radius=.036, depth=.22, vertices=20)
        Ar.append((e, 2 * PI * k / 10 + .3, (-.55, .55)[k % 2]))
    K.light("AREA", (-3.4, -5, 4.5), 520, (1, .95, .85), 2, (0, 0, 0))
    K.light("AREA", (3.6, 3.4, 3), 620, (.2, 1, .75), 2.4, (0, 0, 0))
    K.light("AREA", (3, -4, .2), 110, (1, .6, .4), 1.6, (0, 0, 0))
    st = specks(100, ((-7, 7), (1, 12), (-1, 6)), 81, ((.7, 1, .9),), (.006, .02), 1.5)
    m0 = T.w(9, 2) - T.w(9) + .3
    n0 = T.w(9, 4) - T.w(9) + .3

    def anim(t, lt, u):
        swim(st, t)
        f = ease(seg(lt, m0, m0 + .35))
        p = f * (.75 + .25 * math.sin(max(0, lt - m0) * 9))
        for U, F, bi, s in AR:
            U.rotation_euler = (0, -s * lerp(-.9, .12, f), 0)
            F.rotation_euler = (0, -s * lerp(.2, 2.0, f) - s * .15 * math.sin(t * 9) * f, 0)
            bi.scale = (.06, .036 + .02 * p, .030 + .055 * p)
        sq = ease(seg(lt, .5, .9))
        b = ease(seg(lt, n0, n0 + .18))
        for e, a, z in Ar:
            r = lerp(2.2, .42, sq) + .03 * math.sin(t * 24) * sq * (1 - b) + 3.2 * b
            e.location = (r * math.cos(a), r * math.sin(a), z + .15 + .5 * b)
            e.rotation_euler = (0, 5 * b, a)
        wink = math.sin(PI * seg(lt, n0 + .25, n0 + .75))
        E[0].scale = (1, 1, 1 - .92 * wink)
        E[1].scale = (1, 1, 1 if (lt % 1.7) > .1 else .1)
        G.rotation_euler = (0, .06 * math.sin(t * 4) * f, .22 * math.sin(t * 1.3))
        G.location = (0, 0, -1.0 + .10 * abs(math.sin(max(0, lt - n0) * 6)) * (lt > n0))
        cam((lerp(1.6, -1.2, ease(u)), lerp(-4.8, -4.2, u), lerp(-.25, .45, u)), (0, 0, lerp(.05, .15, u)), 31, roll=.06 - .10 * u)
        return {"depth": 10935}
    return anim


def s_rage(S, T):
    """Ziad looks for the man who throws his bags into the sea. The camera backs away from him."""
    c = C.cabin()
    z, b = pair(c, .10, -.72, zy=.40, by=.25)
    K.light("AREA", (.2, -1.9, .7), 34, (1, .45, .20), .7, (0, .1, 1.4))
    K.light("AREA", (-1.2, -1.4, 2.2), 20, (.5, .7, 1), .7, (0, .1, 1.4))
    p0 = T.w(10, 5) - T.w(10) + .4

    def anim(t, lt, u):
        C.knock(c, t, [])
        z.location.y = lerp(.45, -.55, ease(seg(lt, .2, 2.4)))
        z.location.z = .025 * abs(math.sin(lt * 7)) * (lt < 2.4)
        k = ease(seg(lt, p0 - .1, p0 + .1))
        sh = .05 * math.sin(t * 17)
        hands(z, ((.24, -.42, 1.40 + sh, -.9, 1.0), (-.24, -.42, 1.40 - sh, -.9, 1.0)), ((.20, -.62, 1.44, -.1, 1.45), (-.34, -.20, 1.05, .6, 1.0)), k)
        K.face(z, brows=-.6, lids=.25, jaw=T.amp(t, "Z"), yaw=.10 * math.sin(lt * 3), pitch=.02, lean=.16, blink=lt - 1.9)
        C.act(t, 0, look=(.7, .2), wide=.4, brow=-.7, yaw=.45, nod=-.05, arms=(.2, .2), blink=lt - 1.3)
        y = lerp(-1.25, -2.25, ease(seg(lt, .1, 2.6)))
        cam((lerp(-.38, .22, u), y, lerp(.85, 1.10, u)), (.02, y + 1.6, lerp(1.38, 1.36, u)), 26, roll=.09 * math.sin(lt * 1.6))
        return {"depth": 10935}
    return anim


def court():
    """A court of law, built out of dark wood and Ziad's imagination."""
    K.world((.05, .02, .02), 1)
    wd = K.pbr("wd", (.26, .075, .018), .35, coat=.6, bump=.15, bscale=6, col2=(.16, .04, .01), cscale=2)
    gd = K.pbr("gd", (1, .66, .20), .2, 1.)
    rd = K.pbr("cu", (.45, .01, .015), .85)
    n = 160
    v = []
    for i in range(n + 1):
        x = -7 + 14 * i / n
        y = 2.6 + .16 * math.sin(x * 7) + .05 * math.sin(x * 17)
        v += [(x, y, -1), (x, y, 7)]
    K.mesh("cu", v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)], rd)
    K.prim("cube", "fl", wd, None, loc=(0, 0, -.05), scale=(9, 6, .05), size=2)
    BN = K.empty("bench", (0, 0, 0))
    K.prim("cube", "b1", wd, BN, loc=(0, -.05, .85), scale=(1.45, .42, .85), bevel=.03, size=2)
    K.prim("cube", "b2", wd, BN, loc=(0, -.10, 1.74), scale=(1.58, .55, .05), bevel=.02, size=2)
    for x in (-.95, 0, .95):
        K.prim("cube", "b3", K.pbr("wd2", (.36, .11, .03), .3, coat=.7), BN, loc=(x, -.49, .88), scale=(.38, .02, .58), bevel=.02, size=2)
        for s in (-1, 1):
            K.prim("cube", "b4", gd, BN, loc=(x, -.51, .88 + s * .60), scale=(.40, .012, .012), size=2)
    # the scales of justice on the front
    J = K.empty("jus", (0, -.54, .92), BN)
    K.prim("cylinder", "j1", gd, J, radius=.018, depth=.62, vertices=20)
    K.prim("cylinder", "j2", gd, J, loc=(0, 0, .24), rot=(0, PI / 2, 0), radius=.014, depth=.50, vertices=20)
    for s in (-1, 1):
        K.prim("cone", "j3", gd, J, loc=(s * .24, 0, .12), radius1=.10, radius2=.004, depth=.22, vertices=6)
        K.prim("uv_sphere", "j4", gd, J, loc=(s * .24, 0, .0), scale=(.11, .03, .035), segments=24, ring_count=14)
    for s in (-1, 1):
        K.prim("cylinder", "cl", K.pbr("mb", (.75, .72, .68), .3, coat=.5, bump=.1, bscale=3), None, loc=(s * 2.7, 1.9, 2), radius=.30, depth=5, vertices=48)
    K.light("SPOT", (0, -3.5, 6.2), 900, (1, .90, .72), .12, (0, .2, 1.9), None, 40, .6)
    K.light("AREA", (-3.5, -3.5, 3), 140, (1, .75, .5), 1.8, (0, 0, 1.6))
    K.light("AREA", (3.5, 1.6, 3.4), 160, (.5, .6, 1), 1.8, (0, .3, 2))
    return BN


def wig(E, s=1.):
    """Rolls and rolls of white wool."""
    wo = K.pbr("wool", (.95, .94, .90), .9, bump=.5, bscale=30, sss=.2)
    for j in range(5):
        a = lerp(-.35, 1.95, j / 4)                            # rows from the forehead over to the neck
        for i in range(-3, 4):
            q = i / 3 * 1.35
            y, zz = -.135 * math.cos(a), .150 * math.sin(a) + .035
            K.prim("cylinder", "ro", wo, E, loc=(s * .150 * math.sin(q) * (1 if j else .96), s * (y * math.cos(q * .8) + .02), s * (zz * (1 - .22 * abs(q)) + .03)), rot=(0, PI / 2 - q * .5, 0), radius=.036 * s, depth=.066 * s, vertices=24, bevel=.012)
    for si in (-1, 1):
        for j in range(5):
            K.prim("cylinder", "ro", wo, E, loc=(si * s * (.165 + .012 * j), s * .02, s * (.02 - .062 * j)), rot=(PI / 2, 0, 0), radius=.036 * s, depth=.12 * s, vertices=24, bevel=.012)


def gavel():
    G = K.empty("gav")
    w = K.pbr("gw", (.40, .13, .03), .25, coat=.8)
    K.prim("cylinder", "g1", w, G, loc=(0, -.17, 0), rot=(PI / 2, 0, 0), radius=.014, depth=.34, vertices=20)
    K.prim("cylinder", "g2", w, G, loc=(0, -.34, 0), radius=.052, depth=.17, vertices=40, bevel=.014)
    for s in (-1, 1):
        K.prim("torus", "g3", K.pbr("gd", (1, .66, .20), .2, 1.), G, loc=(0, -.34, s * .05), major_radius=.053, minor_radius=.006, major_segments=40)
    return G


def judge_ziad(at=(0, .60, 1.0)):
    z = C.ziad(at, 0)
    H = K.empty("wig")
    wig(H, 1.0)
    G = gavel()
    return z, H, G, head_off(z)


def bang(z, G, k, t):
    """k 0 up .. 1 on the wood."""
    R = (-.24, -.40, lerp(1.55, .93, k), lerp(-.5, .2, k), 1.35)
    K.arms(z, (.30, -.42, .92, .1, 1.2), R)
    G.location = z.matrix_world @ Vector((R[0] + .0, R[1] - .10, R[2] + .02))
    G.rotation_euler = (lerp(-.9, .06, k), 0, -.05)


def s_judge(S, T):
    """I will find him. I will judge him. Bang."""
    court()
    z, H, G, off = judge_ziad()
    b0 = T.w(10, 7) - T.w(10, 6) + .3
    hit = (.75, b0 + .25, b0 + .75)

    def anim(t, lt, u):
        k, j = 0, 0
        for h in hit:
            k = max(k, ease(seg(lt, h - .13, h)) * (1 - ease(seg(lt, h + .08, h + .35))))
            j += math.exp(-10 * (lt - h)) * (lt >= h)
        bang(z, G, k, t)
        K.face(z, brows=-.5 + .4 * j, lids=.25, jaw=T.amp(t, "Z"), yaw=.12 * math.sin(lt * 2), pitch=.10, lean=.12, blink=lt - 1.3)
        on_head(z, H, off)
        cam((lerp(-1.9, .7, ease(u)), lerp(-4.2, -3.2, ease(u)), lerp(.7, 1.35, u) + .03 * j), (0, .2, lerp(2.0, 2.30, u)), 28, roll=lerp(-.10, .06, u) + .02 * j)
    return anim


def s_label(S, T):
    """There is a label. One finger lies on it."""
    K.world((.006, .02, .07), 1)
    K.Fog(5, 22, (.014, .045, .14), .5)
    R, tg, M, st = label_set()

    def anim(t, lt, u):
        swim(st, t, .05)
        R.rotation_euler = (.03 * math.sin(t * 1.7), .04 * math.sin(t * 1.3), .12 * math.sin(t * .9))
        tg.rotation_euler = (0, 0, PI + .30 * math.sin(t * 1.5))   # blank side: the words look at the sea
        finger(M, 0, t)
        cam((lerp(1.5, .35, ease(u)), lerp(-3.3, -2.0, ease(u)), lerp(.9, .15, u)), (0, 0, lerp(.1, -.02, u)), 32, roll=.08 - .10 * u)
        return {"depth": 10935}
    return anim


def label_set():
    R = C.lunch()
    R.scale = (2.2,) * 3
    tg = tag(R, (0, -.36, -.03), .17)
    K.tube("str", [(0, -.03, .24), (0, -.24, .20), (0, -.36, .075)], .004, K.pbr("str", (.8, .1, .05), .7), R)
    M = Z4.arm("arm", 1.0)
    K.light("AREA", (-2.4, -3.4, 2.8), 210, (1, .95, .86), 1, (0, 0, 0))
    K.light("AREA", (2.6, 2.6, 1.4), 300, (.2, .55, 1), 1.4, (0, 0, 0))
    K.light("AREA", (2.6, -2.8, -.6), 60, (1, .55, .45), 1, (0, 0, 0))
    return R, tg, M, specks(70, ((-4, 4), (-1.5, 5), (-2.5, 2.5)), 83, ((.8, .9, 1),), (.003, .010), 1.4)


def finger(M, k, t):
    """The claw holds the edge of the label; k 0..1 takes it away."""
    M["root"].location, M["root"].rotation_euler = (3.42 + 1.6 * k, -.82, .26 + 1.1 * k), (0, 0, PI)
    Z4.arm_pose(M, (-.03 + .01 * math.sin(t * 3), .14, .02), PI / 2, .02 + .5 * k)


def s_want(S, T):
    """The judge leans out over his bench: the name!"""
    court()
    z, H, G, off = judge_ziad((0, .34, 1.0))
    h = T.w(12, 3) - T.w(12) + .15

    def anim(t, lt, u):
        k = max(ease(seg(lt, h - .13, h)) * (1 - ease(seg(lt, h + .08, h + .3))), ease(seg(lt, h + .42, h + .55)))
        j = sum(math.exp(-10 * (lt - q)) * (lt >= q) for q in (h, h + .55))
        bang(z, G, k, t)
        K.face(z, brows=.9, lids=.8, jaw=T.amp(t, "Z"), yaw=-.10, pitch=.20, lean=.30, blink=lt - .9)
        on_head(z, H, off)
        cam((lerp(.95, .25, ease(u)), lerp(-1.95, -1.25, ease(u)), lerp(2.0, 2.25, u) + .03 * j), (0, -.05, lerp(2.48, 2.50, u)), 25, roll=lerp(.16, -.05, u) + .02 * j)
    return anim


def s_name(S, T):
    """The finger moves away. Two words."""
    K.world((.006, .02, .07), 1)
    K.Fog(5, 22, (.014, .045, .14), .5)
    R, tg, M, st = label_set()
    a = T.w(13, 1) - T.w(13) + .5

    def anim(t, lt, u):
        swim(st, t, .05)
        R.rotation_euler = (.02 * math.sin(t * 1.7), .03 * math.sin(t * 1.3), .05 * math.sin(t * .9))
        q = lt - a - .1
        tg.rotation_euler = (0, 0, PI * (1 - ease(seg(q, 0, .8))) + (.35 * math.exp(-2.2 * (q - .8)) * math.sin((q - .8) * 6) if q > .8 else 0))
        finger(M, ease(seg(lt, a + .1, a + 1.0)), t)
        cam((lerp(-.75, .10, ease(u)), lerp(-2.7, -1.95, ease(u)), lerp(-.25, .02, u)), (0, 0, lerp(.0, -.05, u)), 34, roll=lerp(-.07, .03, u))
        return {"depth": 10935}
    return anim


def s_you(S, T):
    """The same court. But the judge is now a robot, and Ziad stands in the dock."""
    court()
    b = C.robot()
    b.location, b.scale = (0, .52, 1.0), (.95,) * 3
    HD = bpy.data.objects["b_head"]
    H = K.empty("wig", (0, 0, .30), HD)
    wig(H, 1.65)
    G = gavel()
    z = C.ziad((.95, -1.75, 0), 2.55)
    gd, wd = bpy.data.materials["gd"], bpy.data.materials["wd"]
    D = K.empty("dock", (.95, -1.75, 0))
    for k in range(18):
        a = 2 * PI * k / 18
        K.prim("cylinder", "dk", gd, D, loc=(.55 * math.cos(a), .55 * math.sin(a), .52), radius=.016, depth=.95, vertices=16)
    K.prim("torus", "dt", wd, D, loc=(0, 0, 1.02), major_radius=.55, minor_radius=.045, major_segments=72)
    K.prim("cylinder", "db", wd, D, loc=(0, 0, .05), radius=.62, depth=.10, vertices=72, bevel=.02)
    sp = K.light("SPOT", (.95, -2.6, 5.5), 0, (1, .97, .9), .05, (.95, -1.75, 1.2), None, 17, .25)
    K.light("AREA", (2.8, -3.6, 2.2), 70, (1, .85, .7), 1, (.95, -1.75, 1.3))
    a0 = T.w(14, 1) - T.w(14) + .3
    a1 = T.w(14, 2) - T.w(14) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, a0 - .1, a0 + .12))
        h = ease(seg(lt, a1, a1 + .12)) * (1 - ease(seg(lt, a1 + .2, a1 + .45)))
        C.act(t, T.amp(t, "B"), look=(.5, -.5), wide=.1, brow=-.5, yaw=.28, nod=.16, arms=(lerp(1.0, .6, h) if h else 1.6, lerp(.6, 1.9, k)), blink=lt - 1.0)
        G.location = grip(.13, 1)
        G.rotation_euler = (lerp(-.7, .1, h), 0, -.1)
        sp.data.energy = 1500 * k
        # Ziad turns to us, caught
        z.rotation_euler = (0, 0, lerp(2.55, .15, ease(seg(lt, a0, a0 + .55))))
        hands(z, HANG, ((.22, -.24, 1.42, -1.2, .2), (-.22, -.24, 1.42, -1.2, .2)), ease(seg(lt, a0 + .1, a0 + .6)))
        K.face(z, brows=1, lids=.9, jaw=.35 * ease(seg(lt, a1, a1 + .3)), yaw=.0, pitch=.0, blink=lt - a1 - .5)
        cam((lerp(2.6, 1.25, ease(u)), lerp(-4.7, -4.05, ease(u)), lerp(2.0, 1.45, u)), (lerp(.35, .70, u), -.9, lerp(1.75, 1.50, u)), 27, roll=lerp(.08, -.05, u))
    return anim


def s_clean(S, T):
    """Case closed. The arm sweeps the last corner of the ocean, and the knight salutes."""
    K.world((.02, .10, .22), 1)
    K.Fog(8, 34, (.03, .14, .28), .6)
    Z4.ooze(seed=25., n=140)
    sub = K.submarine()
    sub.scale, sub.location, sub.rotation_euler = (.75,) * 3, (.9, 1.6, 1.0), (0, 0, -.35)
    M = Z4.arm("arm", .80)
    M["root"].location, M["root"].rotation_euler = (.35, .7, 1.45), (0, 0, PI + .55)
    hd, br = K.pbr("hd", (.95, .55, .10), .4, coat=.4), K.pbr("br", (.80, .62, .18), .9, bump=.6, bscale=30)
    B = K.empty("broom")
    K.prim("cylinder", "h", hd, B, loc=(0, 0, .10), radius=.022, depth=1.25, vertices=20)
    K.prim("cube", "c", K.pbr("cc", (.85, .05, .04), .35, coat=.5), B, loc=(0, 0, -.52), scale=(.20, .045, .05), bevel=.015, size=2)
    rnd = random.Random(9)
    for i in range(70):
        x = -.18 + .36 * (i % 14) / 13
        K.tube("b", [(x, (i // 14 - 2) * .015, -.55), (x * 1.2 + rnd.uniform(-.01, .01), (i // 14 - 2) * .02, -.72), (x * 1.45 + rnd.uniform(-.02, .02), (i // 14 - 2) * .03, -.86)], .007, br, B)
    N = Z4.knight()
    N["root"].scale, N["root"].location, N["root"].rotation_euler = (.26,) * 3, (-1.15, -2.35, -.10), (0, 0, 1.0)
    R = C.lunch(sub)
    R.location, R.scale = (0, .3, 1.75), (1.3,) * 3
    P = Z4.puffs(40, 6)
    sm = K.pbr("spk", (1, 1, 1), .3, emit=(1, .97, .8), es=7)
    ST = []
    for i in range(12):
        E = K.empty("sp")
        for r in (0, PI / 2):
            K.prim("uv_sphere", "s", sm, E, rot=(0, r, 0), scale=(.010, .010, .12), segments=12, ring_count=10)
        ST.append((E, rnd.uniform(-2.2, 1.6), rnd.uniform(-2.2, -.6), rnd.uniform(0, 2)))
    K.light("AREA", (-4, -5, 5), 560, (1, .94, .82), 2.4, (0, 0, .8))
    K.light("AREA", (5, 4, 4), 620, (.2, .75, 1), 3, (0, 0, .8))
    st = specks(90, ((-8, 8), (0, 12), (0, 6)), 85, ((.8, .95, 1),), (.006, .018), 1.3)

    def anim(t, lt, u):
        swim(st, t)
        s = math.sin(t * 4.2)
        Z4.arm_pose(M, (.18 + .05 * s, .38, .45), 0, .10)
        M["root"].rotation_euler = (0, 0, PI + .55 + .16 * s)
        B.location = Z4.tip(M, .40) + Vector((0, 0, -.02))
        B.location.z = .84 + .03 * abs(s)
        B.rotation_euler = (.0, .22 * math.cos(t * 4.2), .3)
        Z4.puff_move(P, (B.location.x, B.location.y, -.05), (t * 1.34) % 1.0, .7, .25)
        R.rotation_euler = (0, .06 * math.sin(t * 2), .2 * math.sin(t))
        Z4.knight_move(N, t, .6, .5 + .4 * math.sin(t * 5), (0, .3), 0, .3, lt - 2.2)
        N["root"].location.x = -1.45 + .10 * lt
        for E, x, y, ph in ST:
            q = ((lt * .9 + ph) % 2) / .5
            k = math.sin(PI * q) if q < 1 else 0
            E.scale, E.location = (max(.001, k),) * 3, (x, y, .16 + .1 * q)
        cam((lerp(-3.0, .4, ease(u)), lerp(-5.2, -5.6, u), lerp(.55, 1.9, ease(u))), (lerp(-.7, .05, u), -.3, lerp(.75, 1.05, u)), 28, roll=-.06 + .09 * u)
        return {"depth": 10935}
    return anim


def s_two(S, T):
    """Burghi at the window, and his voice is suddenly small."""
    c = C.cabin()
    dark(c, 20)
    z, b = pair(c, .75, -.12, zy=.35, by=-.80)
    b.scale = (.95,) * 3
    K.light("AREA", (.1, -2.1, 1.6), 22, (.35, .65, 1), .9, (-.1, -.6, 1.2))
    K.light("AREA", (.9, .2, 2.3), 16, (1, .75, .45), .6, (.4, .1, 1.3))
    k0 = T.w(16, 1) - T.w(16) + .4

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 24
        k = ease(seg(lt, k0 - .3, k0 + .1))
        b.rotation_euler = (0, 0, lerp(.0, .0, k))
        C.act(t, T.amp(t, "B"), look=(lerp(-.2, .9, k), lerp(.0, .1, k)), wide=.5, brow=-1, yaw=lerp(-.05, 1.1, k), nod=.04, arms=(.2, lerp(.4, 1.5, k)), blink=lt - .8)
        hands(z, HANG, HANG)
        K.face(z, brows=.3, lids=.1, yaw=-.45, pitch=.05, blink=lt - 1.8)
        a = lerp(-.70, .10, ease(u))
        cam((-.05 + 1.35 * math.sin(a), -.75 - 1.30 * math.cos(a), lerp(1.45, 1.18, u)), (.02, -.72, lerp(1.17, 1.20, u)), 24, roll=-.07 + .10 * u)
        return {"depth": 10935}
    return anim


def s_one(S, T):
    """One lunch, says Ziad, with the wet bag in his arms. Then he hears what he said."""
    c = C.cabin()
    z, b = pair(c, .0, -.98, zy=-.25, by=.55)
    R = C.lunch()
    R.scale = (.78,) * 3
    tag(R, (0, -.215, -.02), .13)
    key = K.light("AREA", (1.0, -1.8, 1.9), 30, (1, .82, .55), .8, (0, -.3, 1.4))
    K.light("AREA", (-1.2, -1.2, 1.2), 9, (.3, .6, 1), .6, (0, -.3, 1.4))
    dr = [(K.prim("uv_sphere", "dr", K.pbr("wtr", (.6, .85, 1), .03, coat=1., alpha=.6), None, segments=14, ring_count=10), i / 7, random.Random(i).uniform(-.16, .16)) for i in range(7)]
    k0 = T.we(17) - T.w(17) + .15

    def anim(t, lt, u):
        C.knock(c, t, [])
        k = ease(seg(lt, k0 - .25, k0 + .2))
        c["key"].data.energy = lerp(60, 22, k)
        key.data.energy = lerp(30, 14, k)
        up = ease(seg(lt, T.w(17, 1) - T.w(17) + .1, T.w(17, 1) - T.w(17) + .4))
        hands(z, ((.20, -.30, .92, .1, 1.7), (-.24, -.28, .98, .1, 1.2)), ((.20, -.30, .92, .1, 1.7), (-.27, -.32, 1.50, -1.4, .1)), up * (1 - .4 * k))
        R.location = (.06, -.50, .98 + .01 * math.sin(t * 3))
        R.rotation_euler = (0, .05 * math.sin(t * 2.4), .05)
        for o, ph, x in dr:
            q = (t * 1.1 + ph) % 1
            o.location, o.scale = (x, -.50, .78 - .8 * q * q), (.010, .010, .016)
        K.face(z, brows=lerp(.55, 1, k), lids=lerp(-.10, .9, k), jaw=T.amp(t, "Z"), yaw=lerp(-.22, .0, k), pitch=.03, blink=lt - .8)
        C.act(t, 0, look=(.5, .1), wide=.5 * k, brow=-.5 - .5 * k, yaw=.3, blink=lt - 1.2)
        cam((lerp(-.75, .05, ease(u)), lerp(-2.45, -1.72, ease(u)), lerp(1.22, 1.42, u)), (.0, -.3, lerp(1.26, 1.40, u)), 28, roll=.05 - .06 * u)
        return {"depth": 10935}
    return anim


def s_second(S, T):
    """Out there, half in the mud, an old one. The lamp of the submarine finds it, and the camera leaves."""
    K.world((.002, .006, .022), 1)
    K.Fog(6, 30, (.006, .016, .055), .6)
    Z4.ooze((.40, .36, .30), (.30, .27, .24), seed=27., n=160)
    R = C.lunch()
    for n in ("l_bottle", "l_sand"):                          # empty, brown and very old
        for o in bpy.data.objects[n].children_recursive:
            o.hide_render = True
    m = bpy.data.materials["l_bag"].node_tree.nodes["Principled BSDF"].inputs
    m["Base Color"].default_value = (.72, .70, .58, 1)
    m["Roughness"].default_value = .6
    m["Alpha"].default_value = 1
    R.scale, R.rotation_euler, R.location = (1.5, 1.6, 1.15), (.30, -.18, .35), (0, 0, .20)
    mud = K.pbr("md", (.34, .30, .25), .95, bump=.5, bscale=9)
    for x, y, r in ((-.25, .1, .34), (.30, .14, .26), (.02, -.24, .20)):
        K.prim("ico_sphere", "md", mud, None, loc=(x, y, -.04), scale=(r, r * .9, r * .42), subdivisions=5)
    sub = K.submarine()
    sub.scale, sub.location, sub.rotation_euler = (.9,) * 3, (4.6, 9.0, 1.3), (0, 0, -.47)
    K.head_beams(sub, 1700, .7, 11)
    sp = K.light("SPOT", (3.6, 6.4, 2.6), 1500, (1, .9, .7), .12, (0, 0, .1), None, 22, .6)
    K.light("AREA", (-3, -3, 3), 60, (.35, .55, 1), 1.6, (0, 0, .2))
    st = specks(120, ((-6, 8), (-3, 12), (0, 5)), 87, ((.8, .9, 1),), (.005, .016), 1.4)
    f0 = T.dur - T.w(18) + .3

    def anim(t, lt, u):
        swim(st, t)
        sp.data.energy = lerp(300, 1900, ease(seg(lt, .1, .9)))
        tp = [v for v in ()]
        e = ease(u)
        cam((lerp(-.55, -2.4, e), lerp(-1.7, -6.6, e), lerp(.35, 2.1, e)), (lerp(.0, .8, e), lerp(0, 1.5, e), lerp(.22, .7, e)), 30, roll=lerp(.07, -.04, u))
        return {"depth": 10935, "fade": ease(seg(lt, f0 - .75, f0 - .1))}
    return anim


TITLE = None
SOURCES = []


# ---------- sound ----------
def music_moves(T):
    return [("cut", T.w(1, 3), T.w(2) - .1), ("lift", T.w(2), T.we(3)), ("cut", T.we(3) + .1, T.w(4, 1)), ("lift", T.w(4, 1), T.we(4)), ("cut", T.w(5) - .2, T.we(5) + .2), ("lift", T.w(6) - .2, T.we(6)), ("cut", T.w(7, 4), T.we(7) + .5),
            ("lift", T.w(9), T.we(12)), ("cut", T.w(13, 1), T.w(14) - .2), ("lift", T.w(14), T.we(15)), ("cut", T.w(16) - .4, T.dur)]


def sfx(T):
    d = T.w(7, 5)
    out = [("whoosh", .4, -8), ("clang", 1.0, -12), ("clang", 1.5, -12), ("boing", T.w(1), -10), ("boing", T.w(1, 1), -10), ("boing", T.w(1, 2), -9), ("clang", T.w(2) + .08, -5), ("bubble", T.w(2) + .1, 2), ("ding", T.w(4, 1), -5),
           ("whoosh", T.w(6) - .3, -4), ("boing", T.w(9, 2), -8), ("boom", T.w(9, 4), -4), ("thud", T.w(10, 6) + .45, 3), ("thud", T.w(10, 7) + .25, 5), ("thud", T.w(10, 7) + .75, 5),
           ("thud", T.w(12, 3) - .10, 4), ("thud", T.w(12, 3) + .45, 4), ("boom", T.w(13, 2) - .05, 0), ("boing", T.w(13, 2) + .5, -6), ("thud", T.w(14, 2) + .12, 5), ("ding", T.w(15, 5), -6), ("rumble", T.w(18) - .3, -2)]
    for q in (d + .05, d + .36, d + .67):
        out += [("thud", q, 7), ("clang", q, -8)]
    return out
