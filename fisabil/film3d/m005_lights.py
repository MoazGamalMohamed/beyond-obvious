"""FS-M001 «من على الباب؟», scene 5: the second suspects, the ghosts. Lights off. The sea lights up. And something dances behind Burghi.

Lines: 0 Z lights off | 1 B | 2 B stars | 3 Z | 4 B they move | 5 Z animals | 6 Z three of four | 7 B shrimp! | 8 B it spat | 9 Z | 10 B tea | 11 Z do not turn |
12 B | 13 Z chicken | 14 B | 15 Z no head | 16 B it dances | 17 Z cucumber | 18 B ? | 19 Z sea cucumber | 20 B who wrote this | 21 Z sheds its skin | 22 B sums up | knock | 23 Z no hands.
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
    import sea
    import sea2 as Q
    from mathutils import Matrix, Vector, noise
    from m001_knock import GLASS, GUARD, HANG, INK, MOUTH, UP, cam, hands, live, pair
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_spat", "s_nohead", "s_shed")


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_off)), dict(t0=w(2) - .9, f=live(s_stars)), dict(t0=w(5) - .3, f=live(s_animals)), dict(t0=w(6) - .2, f=live(s_three)),
            dict(t0=w(7) - .3, f=live(s_shrimp)), dict(t0=w(8) - .45, f=live(s_spat)), dict(t0=w(9) - .2, f=live(s_blind)), dict(t0=w(10) - .2, f=live(s_tea)),
            dict(t0=w(11) - .4, f=live(s_dont)), dict(t0=w(13) - .2, f=live(s_glow)), dict(t0=w(15) - .3, f=live(s_nohead)), dict(t0=w(16) - .45, f=live(s_dance)),
            dict(t0=w(17) - .2, f=live(s_kitchen)), dict(t0=w(19) - .3, f=live(s_beauty)), dict(t0=w(20) - .15, f=live(s_book)), dict(t0=w(21) - .25, f=live(s_shed)),
            dict(t0=w(22) - .35, f=live(s_sum)), dict(t0=T.k[0][0] - .35, f=live(s_nohands))]


def dark(c, key=5):
    """The cabin with the lamps out: only the sea and the small button lights."""
    c["key"].data.energy = key
    c["amb"].data.energy = 1.5
    c["sea"].data.energy = 16
    for o in bpy.data.objects:
        if o.type == "LIGHT" and o.data.energy == 30 and o.data.type == "AREA":
            o.data.energy = 3
    for m in bpy.data.materials:
        if m.name.startswith("c_bu") or m.name.startswith("c_df"):
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .02


def eyes_glow(e=.5):
    """Burghi's eyes are lamps too: returns the brightness inputs."""
    q = [m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"] for m in bpy.data.materials if m.name.startswith("b_wh")]
    for i in q:
        i.default_value = e
    return q


def s_off(S, T):
    """Click, click, click: the lamps die one by one until two round eyes are left."""
    c = C.cabin()
    B2.console(red=False)
    z, b = pair(c, .46, -.36, zy=-.30, by=-.10, zr=-.1)
    f1 = K.light("AREA", (-.9, -1.8, 2.2), 30.5, (1, .85, .65), .8, (0, -.3, 1.3))
    t0 = T.we(0) - .35
    em = eyes_glow(.25)
    bulbs = [(m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"],) for m in bpy.data.materials if m.name.startswith(("c_bu", "c_df"))]
    e0 = [q[0].default_value for q in bulbs]
    big = [(o, o.data.energy) for o in bpy.data.objects if o.type == "LIGHT" and o is not c["key"] and o is not f1 and o is not c["alarm"]]

    def anim(t, lt, u):
        C.knock(c, t, [])
        n = [1 - ease(seg(lt, t0 + k * .28, t0 + k * .28 + .05)) for k in range(3)]
        c["key"].data.energy = 95 * n[1] + .8
        f1.data.energy = 30.5 * n[0]
        for o, e in big:
            o.data.energy = e * (.06 + .94 * n[2])
        for (q,), e in zip(bulbs, e0):
            q.default_value = e * n[1]
        for q in em:
            q.default_value = lerp(.7, .25, n[2])
        k = ease(seg(lt, .3, .9))
        hands(z, HANG, ((.24, -.46, 1.16, .1, 1.3), (-.20, -.46, 1.20 - .08 * (1 - n[0]), .1, 1.3)), k)
        K.face(z, brows=.5, lids=.2, jaw=T.amp(t, "Z"), yaw=-.25, pitch=.10, blink=lt - 1.1)
        g = ease(seg(lt, t0 + .7, t0 + 1.0))
        C.act(t, T.amp(t, "B"), look=(lerp(.7, .5 * math.sin(t * 5), g), .1), wide=.8 * g, brow=lerp(-.2, -1, g), yaw=lerp(.4, .15 * math.sin(t * 3), g), shake=.6 * g, blink=lt - 1.9 if lt < 3 else lt - t0 - 1.6)
        q = ease(seg(lt, t0 + .5, t0 + 2.6))
        cam((lerp(.75, -.25, q), lerp(-1.95, -1.55, q), lerp(1.52, 1.22, q)), (lerp(.05, -.34, q), -.15, lerp(1.25, 1.18, q)), lerp(24, 36, q), roll=.05)
    return anim


def specks(n, box, seed, cols=None, size=(.012, .05), es=7):
    rnd = random.Random(seed)
    cols = cols or A.COLS
    ms = [K.pbr("sp%d" % i, c, .3, emit=c, es=es) for i, c in enumerate(cols)]
    out = []
    for i in range(n):
        p = Vector((rnd.uniform(*box[0]), rnd.uniform(*box[1]), rnd.uniform(*box[2])))
        s = rnd.uniform(*size) * (.4 + abs(p.y) * .06)
        out.append((K.prim("ico_sphere", "sp", ms[i % len(ms)], None, scale=(s,) * 3, subdivisions=2), p, rnd.uniform(0, 6), rnd.uniform(.4, 1.3)))
    return out


def s_stars(S, T):
    """Two black silhouettes in front of the round window, and beyond the glass a night sky. Then the sky begins to swim."""
    c = C.cabin()
    dark(c, 1.0)
    K.world((.002, .004, .02), 1)
    z, b = pair(c, .52, -.50, zr=PI - .12, br=PI + .1, zy=-.80, by=-.90)
    st = specks(260, ((-10, 10), (-16, -4.5), (-4, 8)), 3)
    mv = T.w(4) - T.w(2) + .9
    halo = K.light("AREA", (0, -4.4, 2.4), 90, (.25, .55, 1), 2.5, (0, 0, 1.5))

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 1.
        g = seg(lt, mv - .4, mv + 1.5)
        for o, p, ph, v in st:
            tw = 1 + .35 * math.sin(t * 4 * v + ph)
            s = (.034 + .02 * math.sin(ph * 5)) * (.4 + abs(p.y) * .09) * tw
            o.scale = (s, s, s)
            a = g * v
            o.location = p + Vector((1.3 * a * math.sin(t * 1.6 + ph) + 1.1 * a * a * math.cos(ph), 0, .9 * a * math.cos(t * 1.9 + ph)))
        C.act(t, T.amp(t, "B"), wide=.4, yaw=-.35 * math.sin(t * .8), nod=-.10, arms=(.2, lerp(.2, 2.0, ease(seg(lt, mv - .1, mv + .2)))))
        hands(z, HANG, UP, .6 * ease(seg(lt, mv + .2, mv + .7)))
        K.face(z, yaw=.35 * ease(seg(lt, 1.0, 1.4)) - .35 * ease(seg(lt, mv - .5, mv)), pitch=-.10)
        cam((.35 * math.sin(lt * .4), lerp(1.75, .75, ease(u)), 1.55), (0, -2.4, 1.66), lerp(25, 27, u))
    return anim


def glow_world(seed=1, n=150, tint=(.05, .11, .60)):
    """Open water in the dark. Every place in the sea gets its own colour, so no two shots share a backdrop."""
    K.world(tuple(v * .07 for v in tint), 1)
    K.Fog(9, 44, tuple(v * .10 for v in tint), .5)
    st = specks(n, ((-14, 14), (2, 26), (-8, 8)), seed)

    def move(t):
        for o, p, ph, v in st:
            o.location = p + Vector((.5 * math.sin(t * v + ph), 0, .35 * math.cos(t * v * 1.2 + ph)))
    return move


def s_animals(S, T):
    """The camera flies into the stars: every one of them has eyes, or tentacles, or a rainbow running down its sides."""
    mv = glow_world(4, 170)
    cj = [Q.comb_jelly("c%d" % i, s, t_) for i, (s, t_) in enumerate(((1.0, (.35, .75, 1)), (.7, (1, .5, .8)), (1.3, (.5, 1, .8))))]
    cp = [Vector((-2.4, 1.0, .3)), Vector((3.0, 5.5, 1.3)), Vector((-3.4, 11.5, -.4))]
    S_ = Q.siphon("sf", 30, L=11.)
    S_[0].location = (6.2, 8.5, .8)
    hs = []
    for i in range(9):
        h, _ = Q.hatchet("h%d" % i, ((.25, .85, 1), (1, .45, .85), (.5, 1, .5))[i % 3])
        hs.append((h, Vector((1.6 + 1.7 * (i % 3), 1.2 + 2.6 * (i // 3), -2.2 + .75 * ((i * 7) % 4))), i * 1.3))
    js = [(C.jelly("gj%d" % i, A.COLS[(i + 1) % 5], (.8, .55)[i], i + 5), Vector(((1.4, -.6)[i], (13, 8)[i], (1.4, -2.0)[i])), i * 2.) for i in range(2)]
    K.light("AREA", (-3, -6, 4), 620, (.4, .7, 1), 4, (1, 4, -1))
    K.light("AREA", (5, 0, -4), 420, (1, .3, .7), 4, (0, 4, 0))

    def anim(t, lt, u):
        mv(t)
        for (r, cells), p, k in zip(cj, cp, range(3)):
            Q.rainbow(cells, t + k * .4)
            r.location = p + Vector((0, 0, .25 * math.sin(t * .9 + k)))
            r.rotation_euler = (.35 * math.sin(t * .5 + k), .3, t * .5 + k)
        Q.siphon_pose(S_, t)
        for h, p, ph in hs:
            h.location = p + Vector((-.35 * lt, 0, .12 * math.sin(t * 3 + ph)))
            h.rotation_euler = (0, .08 * math.sin(t * 3 + ph), .15 * math.sin(t * 5 + ph))
        for j, p, ph in js:
            C.pulse(j, t, ph)
            j[0].location = p
        e = ease(u)
        cam((lerp(-.3, .5, e), lerp(-7.5, 4.4, e), lerp(.1, .5, e)), (lerp(-.2, -.6, e), lerp(3, 13, e), .2), 27, roll=.10 * math.sin(lt * .8))
        return {"depth": 3100}
    return anim


def s_three(S, T):
    """Count them: one, two, three light up. The fourth is embarrassed."""
    mv = glow_world(8, 90, (.34, .06, .62))
    names = []
    cj = Q.comb_jelly("tc", .95)
    names.append(cj[0])
    j = C.jelly("tj", (1, .35, .65), .62, 4)
    names.append(j[0])
    S_, lamp = Q.hatchet("th", (.3, .9, 1))
    S_.scale = (2.3,) * 3
    names.append(S_)
    pl = K.small_fish("tp")                                    # an ordinary fish without a lamp
    pl.scale = (1.9,) * 3
    X = [-4.05, -1.35, 1.35, 4.05]
    t1 = [T.w(6, k) - T.w(6) + .2 for k in (0, 1, 2)]
    K.light("AREA", (0, -7, 6), 130, (.45, .7, 1), 5, (0, 0, 0))
    spots = [K.light("AREA", (x, -3.0, 3.4), 0, col, 1.2, (x, 0, 0)) for x, col in zip(X, ((.5, .8, 1), (1, .5, .8), (.5, 1, 1), (1, .85, .6)))]
    mats = []
    for m in bpy.data.materials:
        if m.name.startswith(("tj", "tc", "th", "cjr")) and m.use_nodes and "Principled BSDF" in m.node_tree.nodes:
            I = m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
            if I.default_value > 0:
                mats.append((I, I.default_value, 0 if m.name.startswith(("tc", "cjr")) else 1 if m.name.startswith("tj") else 2))
    sw = bpy.data.objects

    def anim(t, lt, u):
        mv(t)
        on = [ease(seg(lt, q, q + .12)) * (1 + .8 * math.exp(-5 * max(0, lt - q))) for q in t1]
        for I, e, k in mats:
            I.default_value = e * on[k] + .02
        for k in range(3):
            spots[k].data.energy = (40, 40, 190)[k] * min(1, on[k])
        g4 = ease(seg(lt, t1[2] + 1.1, t1[2] + 1.5))
        spots[3].data.energy = 260 * g4 + 14
        Q.rainbow(cj[1], t)
        C.pulse(j, t, 0)
        for k, o in enumerate(names):
            o.location = (X[k], 0, (.1, .75, .15)[k] + .14 * math.sin(t * 1.6 + k) + .22 * math.sin(PI * seg(lt, t1[k], t1[k] + .4)))
        cj[0].rotation_euler = (0, 0, t * .5)
        S_.rotation_euler = (0, 0, .35 + .1 * math.sin(t * 2))
        pl.location = (X[3], 0, .05 + .06 * math.sin(t * 2) - .15 * g4)
        pl.rotation_euler = (0, .28 * g4, lerp(-2.2, -1.95, g4) + .06 * math.sin(t * 9) * g4)
        e = ease(u)
        cam((lerp(-2.6, 1.7, e), lerp(-9.5, -11.0, e), lerp(-.5, .9, e)), (lerp(-1.2, .5, e), 0, .0), 34, roll=.04 - .06 * u)
        return {"depth": 3150}
    return anim


def window_out(bx=0., seed=2):
    """Outside, in front of the window: Burghi's face behind the glass."""
    c = C.cabin()
    dark(c, 26)
    K.world((.003, .006, .03), 1)
    c["sea"].data.energy = 0
    hull = K.pbr("hull", (1., .27, .004), .28, coat=.6)
    K.prim("torus", "hl", hull, None, loc=(0, -2.18, 1.66), rot=(PI / 2, 0, 0), major_radius=2.35, minor_radius=1.28, major_segments=128, minor_segments=48).scale = (1, 1, .12)
    b = C.robot()
    b.location, b.scale = (bx, -1.38, .42), (1.05,) * 3
    return c, b


def s_shrimp(S, T):
    """The cutest thing in the sea says hello through the glass."""
    c, b = window_out(-.15)
    s = Q.shrimp()
    s["root"].scale = (.62,) * 3
    K.light("AREA", (-2.2, -4.6, 3.4), 70, (1, .9, .8), 1.4, (0, -2.6, 1.6))
    K.light("AREA", (2.5, -3.6, .6), 34, (.25, .6, 1), 1.4, (0, -2.4, 1.6))

    def anim(t, lt, u):
        c["key"].data.energy = 30
        k = ease(seg(lt, .0, 1.2))
        s["root"].location = (lerp(2.6, .92, k) + .03 * math.sin(t * 2), -2.95, 1.62 + .08 * math.sin(t * 2.4))
        s["root"].rotation_euler = (0, .12 * math.sin(t * 1.8), .42)
        Q.shrimp_move(s, t, ease(seg(lt, 2.0, 2.5)))
        g = ease(seg(lt, 3.0, 3.4))
        C.act(t, T.amp(t, "B"), look=(.9, .0), wide=.45, brow=-.55, yaw=.35, tilt=.16 * math.sin(t * 2.4), arms=(.4, lerp(.4, 2.6 + .3 * math.sin(t * 11), g)), blink=lt - 2.2)
        e = ease(u)
        cam((lerp(1.5, .25, e), lerp(-5.3, -4.75, e), lerp(1.35, 1.72, e)), (lerp(.45, .28, e), -2.0, 1.62), 33, roll=.05 * (1 - e))
        return {"depth": 3200}
    return anim


def s_spat(S, T):
    """PFFFT. A cloud of blue light, straight in the face."""
    c, b = window_out(0)
    s = Q.shrimp()
    s["root"].scale = (.62,) * 3
    K.light("AREA", (-2.2, -4.6, 3.4), 50, (1, .9, .8), 1.4, (0, -2.6, 1.6))
    glow = K.light("POINT", (.2, -2.55, 1.6), 0, (.08, .55, 1), .35)
    rnd = random.Random(9)
    ms = [K.pbr("cl%d" % i, col, .4, emit=col, es=e, alpha=a) for i, (col, e, a) in enumerate((((.01, .22, 1), .8, .8), ((.02, .55, 1), 1.3, .85), ((.12, .10, 1), .7, .7)))]
    P = []
    for i in range(620):
        r = rnd.random() ** .62
        a = rnd.uniform(0, 2 * PI)
        P.append((K.prim("ico_sphere", "cl", ms[i % 3], None, subdivisions=2), 1.05 * r * math.cos(a), .95 * r * math.sin(a), rnd.choice((.006, .009, .013, .018, .028)), rnd.uniform(0, .25), rnd.uniform(.0, .22), rnd.uniform(0, 6)))
    h0 = .22

    def anim(t, lt, u):
        c["key"].data.energy = 26
        k = ease(seg(lt, h0, h0 + .10))
        q = max(0, lt - h0)
        s["root"].location = (.92 + 5.5 * q * q + .06 * (lt < h0) * math.sin(lt * 60), -2.95, 1.66 + .7 * q)
        s["root"].rotation_euler = (0, -.5 * k, .42 - 1.4 * k)
        Q.shrimp_move(s, t * 1.6, 1 - k)
        for o, x, z_, r, d, y, ph in P:
            g = 1 - math.exp(-6.5 * max(0, q - d * .4))
            o.hide_render = q <= d * .4
            dr = .10 * math.sin(t * 1.1 + ph)
            o.location = (lerp(.50, x + dr, g), lerp(-2.95, -2.34 - y, g), lerp(1.66, 1.62 + z_ + .08 * math.cos(t * .9 + ph) - .05 * q, g))
            o.scale = (r * (1 + .8 * g) * (1 - .72 * ease(seg(lt, .7, 2.2))),) * 3
        glow.data.energy = 34 * k * (.65 + .35 * math.exp(-1.2 * q))
        C.act(t, T.amp(t, "B"), look=(.2, .0) if lt < h0 else (.25 * math.sin(t * 9), .1), wide=lerp(.4, 1, k), brow=-1, tilt=.12 * math.sin(t * 13) * k * math.exp(-q), yaw=.1, arms=(2.6 * k, 2.6 * k), shake=k, blink=lt - h0)
        cam((lerp(.35, -.15, ease(u)), lerp(-4.55, -4.05, ease(u)) - .25 * k * math.exp(-4 * q), 1.64), (.02, -2.0, 1.60), 32, roll=.07 * k * math.exp(-3 * q) * math.sin(t * 40))
        return {"depth": 3200}
    return anim


def s_blind(S, T):
    """What the trick is for: the hunter bites a cloud, the shrimp is long gone."""
    mv = glow_world(12, 120, (.02, .36, .42))
    a = K.anglerfish()
    H = K.empty("hp")
    a["root"].parent = H
    a["light"].data.energy = 40
    s = Q.shrimp()
    s["root"].scale = (.55,) * 3
    K.light("AREA", (-4, -7, 5), 460, (.55, .8, 1), 3, (1, 0, 0))
    K.light("AREA", (5, -3, -3), 240, (1, .3, .55), 3, (1, 0, 0))
    rnd = random.Random(4)
    ms = [K.pbr("bl%d" % i, col, .4, emit=col, es=e) for i, (col, e) in enumerate((((.02, .45, 1), 3.), ((.05, .8, 1), 4.)))]
    P = [(K.prim("ico_sphere", "bl", ms[i % 2], None, subdivisions=2), Vector((rnd.gauss(0, .62), rnd.gauss(0, .5), rnd.gauss(0, .52))), rnd.uniform(.025, .085)) for i in range(230)]
    gl = K.light("POINT", (-1.2, -.6, .2), 0, (.1, .6, 1), .5)
    h0 = .55

    def anim(t, lt, u):
        mv(t)
        q = max(0, lt - h0)
        k = ease(seg(lt, h0, h0 + .15))
        H.location = (lerp(3.4, 1.05, ease(seg(lt, 0, h0 + .1))) + .5 * ease(seg(q, .5, 1.6)), 0, 0)
        H.rotation_euler = (.25 * math.sin(t * 5) * ease(seg(q, .3, .8)), .1 * math.sin(t * 3), 0)
        a["jaw"].rotation_euler = (0, -(.55 * (1 - ease(seg(q, .12, .25))) + .22 * abs(math.sin(t * 7)) * ease(seg(q, .4, .6))), 0)
        x = lerp(-1.4, -1.9, seg(lt, 0, h0))
        s["root"].location = (x - 5.5 * q * (.35 + q), -.1 - .8 * q, .15 + 1.3 * q)
        s["root"].rotation_euler = (0, .35 * k, .2)
        Q.shrimp_move(s, t * 1.8)
        for o, p, r in P:
            g = 1 - math.exp(-5 * q)
            o.hide_render = q <= 0
            o.location = Vector((-1.1, -.15, .1)) + p * (.15 + 1.25 * g) + Vector((.05 * math.sin(t * 2 + p.x * 9), 0, .06 * math.cos(t * 2 + p.z * 9)))
            o.scale = (r * (1 - .5 * seg(q, 1, 2.6)),) * 3
        gl.data.energy = 160 * k * math.exp(-.8 * q)
        cam((lerp(-1.6, -.4, ease(u)), lerp(-8.4, -7.4, u), lerp(.1, .7, u)), (lerp(-.5, -.2, u), 0, .15), 30, roll=.05 - .1 * u)
        return {"depth": 3200}
    return anim


def s_tea(S, T):
    """He really had put the kettle on."""
    c = C.cabin()
    dark(c, 40)
    z, b = pair(c, .60, -.16, zy=.35, by=-.45, zr=-.25)
    K.light("AREA", (.6, -1.8, 2.1), 16, (.55, .8, 1), .8, (-.1, -.4, 1.2))
    K.light("AREA", (-1.2, -1.2, .8), 12, (1, .6, .3), .6, (-.1, -.4, 1.2))
    G = K.empty("cup")
    ce = K.pbr("cp", (.95, .20, .10), .2, coat=.9)
    wt = K.pbr("cw", (.96, .95, .9), .25, coat=.8)
    K.prim("cylinder", "c1", ce, G, loc=(0, 0, .05), radius=.062, depth=.10, vertices=48, bevel=.012)
    K.prim("cylinder", "c2", K.pbr("ct", (.35, .06, .01), .05, coat=1.), G, loc=(0, 0, .099), radius=.053, depth=.006, vertices=48)
    K.prim("torus", "c3", ce, G, loc=(.075, 0, .05), rot=(PI / 2, 0, 0), major_radius=.030, minor_radius=.009, major_segments=32)
    K.prim("cylinder", "c4", wt, G, loc=(0, 0, -.004), radius=.11, depth=.012, vertices=64, bevel=.005)
    K.prim("cube", "c5", K.pbr("bis", (.75, .42, .14), .7, bump=.3, bscale=60), G, loc=(-.085, -.01, .012), rot=(0, 0, .4), scale=(.026, .018, .007), bevel=.004, size=2)
    st = [(K.prim("uv_sphere", "ste", K.pbr("ste", (1, 1, 1), 1., alpha=.035, emit=(1, 1, 1), es=.02), None, segments=20, ring_count=12), i / 9) for i in range(9)]
    gm = K.pbr("goo", (.02, .5, 1), .2, coat=1., emit=(.02, .35, 1), es=.7)
    hd = bpy.data.objects["b_head"]
    rnd = random.Random(4)
    dr = []
    for i in range(26):                                       # blue drips still running down his face
        a = rnd.uniform(-1.0, 1.0)
        r = rnd.uniform(.009, .017)
        o = K.prim("uv_sphere", "goo", gm, hd, scale=(r, r, r * rnd.uniform(1.3, 3.2)), segments=16, ring_count=10)
        dr.append((o, a, rnd.uniform(.30, 1.25), rnd.uniform(.05, .16)))

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 40
        k = ease(seg(lt, 1.2, 1.7))
        C.act(t, T.amp(t, "B"), look=(.3 * (1 - k), lerp(.2, -.5, k)), wide=.2, brow=-.9, yaw=.12 * math.sin(t * 1.3), tilt=lerp(-.06, .14, k), nod=.08 * k, arms=(.3, lerp(.4, 1.35, k)), blink=lt - 1.0 if lt < 2 else lt - 2.6)
        a = bpy.data.objects["b_arm.1"].matrix_world
        G.location = (b.location.x + .30, b.location.y - .50, lerp(.60, 1.02, k) + .006 * math.sin(t * 9))
        G.rotation_euler = (.04 * math.sin(t * 7), .05 * math.sin(t * 5), .5)
        for o, q in st:
            g = (lt * .7 + q) % 1
            o.location = (G.location.x + .03 * math.sin(g * 7 + q * 9), G.location.y, G.location.z + .10 + .26 * g)
            o.scale = (.010 + .022 * g, .010 + .022 * g, .03 + .05 * g)
        for o, a, p, v in dr:                                 # down over the round head, like syrup
            p = p + v * lt
            o.location = (.337 * math.sin(p) * math.sin(a), -.277 * math.sin(p) * math.cos(a), .22 + .255 * math.cos(p))
        hands(z, HANG, ((.30, -.16, .98, 1.3, 0.), (-.06, -.24, 1.46, -.8, 1.9)), 1)
        K.face(z, brows=.2, lids=-.1, yaw=-.35, pitch=.1, blink=lt - 1.6)
        cam((lerp(-.60, .20, ease(u)), lerp(-1.85, -1.70, u), lerp(1.05, 1.22, u)), (.0, -.42, 1.14), 27, roll=-.05 + .08 * u)
    return anim


def chicken_at(c, loc, s=1., col=(.95, .05, .14)):
    h = Q.chicken_c("ch", col)
    h["root"].location, h["root"].scale = loc, (s,) * 3
    return h


def s_dont(S, T):
    """Do not turn around. A ruby light grows on the wall of water behind his back."""
    c = C.cabin()
    dark(c, 8)
    K.world((.002, .004, .015), 1)
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (-.38, -.55, .05), (0, 0, PI - .22), (1.0,) * 3
    h = chicken_at(c, (.2, -7, 1.7), 1.)
    red = K.light("AREA", (.4, -2.5, 1.9), 0, (1, .08, .16), 1.2, (-.3, .3, 1.3))
    f = K.light("AREA", (.7, 1.6, 2.1), 13, (.6, .8, 1), .8, (-.3, -.5, 1.2))
    eyes_glow(.15)

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 8
        e = ease(u)
        h["root"].location = (lerp(2.8, .62, e), lerp(-8.5, -4.2, e), 1.62 + .1 * math.sin(t * 1.6))
        h["root"].rotation_euler = (.1, .22 * math.sin(t * 1.5), t * .4)
        Q.chicken_swim(h, t)
        red.data.energy = 55 * e * (1 + .2 * math.sin(t * 3))
        C.act(t, T.amp(t, "B"), look=(.55 * math.sin(t * 6), .1), wide=lerp(.2, .8, e), brow=-1, yaw=.06 * math.sin(t * 2), shake=.7 * e, arms=(.5, .5), blink=lt - 1.3)
        cam((lerp(.55, .25, e), 1.35 - .35 * e, lerp(1.20, 1.32, e)), (lerp(-.22, .02, e), -1.2, lerp(1.30, 1.42, e)), lerp(30, 27, e), roll=.05 * math.sin(lt * .8))
    return anim


def s_glow(S, T):
    """He still does not look. We do."""
    c = C.cabin()
    dark(c, 8)
    K.world((.002, .004, .015), 1)
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (.42, -.75, .05), (0, 0, PI + .35), (1.0,) * 3
    z = C.ziad((-.78, -.35, 0), PI - .6)
    h = chicken_at(c, (-.25, -3.7, 1.7), .95)
    red = K.light("AREA", (.2, -2.5, 1.9), 60, (1, .08, .16), 1.2, (.2, .3, 1.3))
    K.light("AREA", (.2, 1.7, 2.1), 11, (.6, .8, 1), .8, (.2, -.6, 1.2))
    d0 = T.w(14) - T.w(13) + .2

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 8
        h["root"].location = (-.18 + .10 * math.sin(t * .9), lerp(-3.9, -3.3, u), 1.60 + .08 * math.sin(t * 1.6))
        h["root"].rotation_euler = (.12 * math.sin(t), .15 * math.sin(t * 1.5), t * .35)
        Q.chicken_swim(h, t)
        k = ease(seg(lt, d0 + 1.2, d0 + 1.6))
        C.act(t, T.amp(t, "B"), look=(lerp(-.7, .1, k), .1), wide=.1, brow=lerp(-.5, .5, k), yaw=lerp(-.45, .1, k), tilt=.10 * k, arms=(.3, lerp(.3, 1.6, k)), blink=lt - .9 if lt < 2 else lt - 2.8)
        hands(z, HANG, ((.30, -.16, .98, 1.3, 0.), (-.26, -.44, 1.40, -.2, .9)), ease(seg(lt, 0, .3)))
        K.face(z, brows=.9, lids=.7, jaw=T.amp(t, "Z"), yaw=lerp(-.2, .55, ease(seg(lt, .9, 1.3))), blink=9)
        cam((lerp(-.10, .22, ease(u)), lerp(1.55, 1.10, ease(u)), 1.45), (-.02, -1.6, 1.42), 25, roll=-.04 + .05 * u)
    return anim


def s_nohead(S, T):
    """It turns to us. There is nobody on top."""
    mv = glow_world(15, 100, (.42, .04, .30))
    h = Q.chicken_c("ch")
    K.light("AREA", (-3.5, -5, 4), 260, (1, .75, .7), 2, (0, 0, 0))
    K.light("AREA", (4, -2, -3), 300, (.35, .35, 1), 3, (0, 0, 0))
    K.light("POINT", (0, 0, .1), 40, (1, .15, .2), .4)
    w0 = T.w(15, 1) - T.w(15) + .2

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, w0 - .15, w0 + .1))
        h["root"].rotation_euler = (lerp(-.2, .55, k), .12 * math.sin(t * 2), lerp(2.0, .3, ease(seg(lt, 0, w0))) + .2 * lt)
        h["root"].location = (0, 0, .05 * math.sin(t * 2))
        Q.chicken_swim(h, t, 3.4)
        r = lerp(6.6, 3.3, k) - .25 * lt
        cam((lerp(-1.2, .3, k), -r, lerp(.4, 2.1, k)), (0, 0, lerp(.1, .62, k)), 30, roll=lerp(-.12, .10, k))
        return {"depth": 3300}
    return anim


def s_dance(S, T):
    """Spotlight, music, and a headless chicken at the ball."""
    K.world((.020, .003, .06), 1)
    K.Fog(9, 40, (.02, .004, .07), .45)
    st = specks(150, ((-13, 13), (3, 22), (-7, 8)), 21, ((1, .3, .6), (1, .7, .2), (.4, .5, 1), (.2, .95, .9)))
    h = Q.chicken_c("ch")
    small = []
    for i in range(6):
        q = Q.hatchet("dh%d" % i, ((.25, .85, 1), (1, .45, .85), (1, .8, .3))[i % 3])[0]
        q.scale = (.55,) * 3
        small.append(q)
    beams = []
    for i, (x, col) in enumerate(((-3.2, (1, .35, .6)), (0, (1, .85, .5)), (3.2, (.35, .6, 1)))):
        P = K.empty("bm", (x, 2.5, 7.5))
        o = K.prim("cone", "bc", K.beam_mat("bmm%d" % i, col, .35, 1.4), P, loc=(0, 0, -6), radius1=1.9, radius2=.15, depth=12, vertices=48, end_fill_type="NOTHING")
        o.modifiers.clear()
        for a in ("visible_shadow", "visible_diffuse", "visible_glossy"):
            setattr(o, a, False)
        beams.append(P)
        K.light("SPOT", (x, -1.5, 7), 900, col, .3, (0, 0, 0), None, 34, .5)
    K.light("AREA", (-3, -6, 2), 200, (1, .8, .75), 2.5, (0, 0, 0))

    def anim(t, lt, u):
        for o, p, ph, v in st:
            o.location = p + Vector((.3 * math.sin(t * v + ph), 0, .5 * abs(math.sin(t * 3 + ph))))
        for i, P in enumerate(beams):
            P.rotation_euler = (.12, .30 * math.sin(t * 2.0 + i * 2), 0)
        b = t * 5.2
        h["root"].location = (1.15 * math.sin(b / 2), 0, .30 * abs(math.sin(b)) - .1)
        h["root"].rotation_euler = (.12, .34 * math.sin(b / 2 + .5), b * .55)
        Q.chicken_swim(h, t, 5.2)
        for i, q in enumerate(small):
            g = i * PI / 3 + t * .9
            q.location = (3.1 * math.cos(g), 1.2 + 1.5 * math.sin(g), -1.2 + .35 * abs(math.sin(b + i)))
            q.rotation_euler = (0, .3 * math.sin(b + i), g + PI / 2 + PI)
        a = -.45 + .9 * ease(u)
        cam((7.4 * math.sin(a), -7.4 * math.cos(a), lerp(-.6, .9, u)), (0, 0, .1), 28, roll=.10 * math.sin(b / 2))
        return {"depth": 3300}
    return anim


def s_kitchen(S, T):
    """In Burghi's head: a sunny table, a cucumber, and a silver dish that does not know what it is."""
    K.world((1, .74, .36), .32)
    K.Fog(40, 90, (0, 0, 0), .12)
    cl = K.pbr("clo", (.95, .95, .92), .8)
    cr = K.pbr("clr", (.90, .08, .10), .8)
    K.prim("cube", "tb", cl, None, loc=(0, 0, -.05), scale=(4, 3, .05), size=2)
    for i in range(9):                                        # checked tablecloth
        for j in range(7):
            if (i + j) % 2:
                K.prim("cube", "ck", cr, None, loc=(-2 + i * .5, -1.5 + j * .5, .001), scale=(.25, .25, .001), size=2).modifiers.clear()
    K.prim("cube", "wl", K.pbr("wl", (.03, .36, .42), .7), None, loc=(0, 5, 3), scale=(12, .1, 6), size=2)
    gk = K.pbr("cu", (.015, .14, .01), .3, coat=.7, col2=(.04, .27, .02), cscale=3, bump=.6, bscale=13)
    rr = []
    for j in range(81):
        q = j / 80
        r = .17 * math.sin(PI * min(1, .03 + .94 * q)) ** .32
        rr.append([(-.95 + 1.9 * q, r * math.cos(2 * PI * i / 40), r * math.sin(2 * PI * i / 40) + .16 * (2 * q - 1) ** 2) for i in range(40)])
    Cu = K.empty("Cu", (0, 0, .19))
    o = sea.loft("cu", rr, gk, Cu)
    rnd = random.Random(3)
    for i in range(70):
        a, x = rnd.uniform(0, 2 * PI), rnd.uniform(-.8, .8)
        rw = .17 * math.sin(PI * min(1, .03 + .94 * (x + .95) / 1.9)) ** .32 - .003
        K.prim("uv_sphere", "wt", gk, Cu, loc=(x, rw * math.cos(a), rw * math.sin(a) + .16 * (x / .95) ** 2), scale=(.014,) * 3, segments=12, ring_count=8)
    leg = K.pbr("lgy", (1, .55, .05), .35, coat=.5)
    red = K.pbr("cmb", (.95, .04, .04), .3, coat=.6)
    wh = K.pbr("fea", (.98, .96, .92), .8, sss=.3)
    L = []
    for s in (-1, 1):                                         # chicken legs
        E = K.empty("lg", (s * .28, 0, -.10), Cu)
        K.tube("lg", [(0, 0, 0), (0, .02, -.20), (0, -.02, -.40)], .022, leg, E)
        for a in (-.6, 0, .6):
            K.tube("to", [(0, -.02, -.40), (.10 * math.sin(a), -.10, -.41), (.17 * math.sin(a), -.17, -.42)], .016, leg, E, (1.1, 1, .4))
        L.append(E)
    W = []
    for s in (-1, 1):                                         # wings
        E = K.empty("wg", (0, s * .15, .06), Cu)
        for k in range(5):
            K.prim("uv_sphere", "fe", wh, E, loc=(.12 - k * .07, s * (.13 + .02 * k), .02), rot=(s * .5, 0, s * (.9 + .15 * k)), scale=(.16, .045, .018), segments=24, ring_count=12)
        W.append((E, s))
    T_ = K.empty("tl", (.95, 0, .16), Cu)
    for k in range(5):
        K.prim("uv_sphere", "tf", wh, T_, loc=(.08, (k - 2) * .03, .12), rot=(0, .5 + .12 * k, 0), scale=(.035, .02, .17), segments=24, ring_count=12)
    K.light("AREA", (-2.5, -3, 4), 120, (1, .92, .78), 1.6, (0, 0, .4))
    K.light("AREA", (3, -1, 2), 60, (.6, .85, 1), 1.5, (0, 0, .4))
    pop = T.w(18) - T.w(17) + .05
    c0 = T.w(17, 3) - T.w(17) + .2 if len(T.lines[17]["words"]) > 3 else 1.6

    def anim(t, lt, u):
        k = ease(seg(lt, pop, pop + .18))
        g = 1 + .35 * math.sin(PI * seg(lt, pop, pop + .30))
        for E in L + [E for E, _ in W] + [T_]:
            E.scale = (max(.001, k * g),) * 3
        run = max(0, lt - pop - .5)
        hop = abs(math.sin(run * 9)) * (run > 0)
        dr = 1 - ease(seg(lt, 0, .22))
        Cu.location = (-.2 + 1.5 * run * (run > 0), 0, .20 + .36 * k + 1.6 * dr + .10 * hop)
        Cu.rotation_euler = (0, .12 * math.sin(run * 18) * (run > 0), PI if run > 0 else .5 * math.sin(lt * .9))
        for i, E in enumerate(L):
            E.rotation_euler = (0, .7 * math.sin(run * 18 + i * PI), 0)
        for E, s in W:
            E.rotation_euler = (s * .7 * math.sin(t * 22) * k, 0, 0)
        cam((lerp(-1.6, 1.1, ease(u)), lerp(-3.0, -3.5, u), lerp(1.0, .75, u)), (.25 * u + .55 * run, 0, .36), 30, roll=.06 - .1 * u)
    return anim


def s_beauty(S, T):
    """No joke needed: the real animal, slow, see-through, over the plain."""
    K.world((.010, .012, .07), 1)
    K.Fog(9, 40, (.012, .012, .08), .3)
    mud = K.pbr("mud", (.30, .22, .22), .9, bump=.6, bscale=6, col2=(.20, .16, .24), cscale=1.4)
    K.terrain("mud", mud, (80, 80), 220, lambda x, y: .5 * K.fbm(x * .16, y * .16, 9.) - 2.9)
    h = Q.chicken_c("ch")
    st = specks(90, ((-12, 12), (-2, 20), (-2, 8)), 5, ((.7, .85, 1),), (.006, .02), 1.6)
    K.light("AREA", (-3.5, -4, 5), 420, (1, .88, .82), 2, (0, 0, 0))
    K.light("AREA", (3, 5, 2), 620, (.35, .5, 1), 3, (0, 0, 0))
    K.light("AREA", (4, -3, -1.5), 120, (1, .3, .5), 2, (0, 0, 0))
    n0 = T.w(19, 5) - T.w(19) + .3

    def anim(t, lt, u):
        for o, p, ph, v in st:
            o.location = p + Vector((.3 * math.sin(t * .6 + ph), 0, -.15 * lt))
        e = ease(u)
        h["root"].location = (lerp(-.9, .7, u), 0, .1 + .35 * math.sin(t * 1.0))
        h["root"].rotation_euler = (.25 + .1 * math.sin(t * 1.5), .28 * math.sin(t * .9), .3 * lt)
        Q.chicken_swim(h, t, 2.2)
        k = ease(seg(lt, n0 - .4, n0 + .6))
        a = -.9 + 1.5 * e
        r = lerp(4.2, 6.2, k)
        cam((r * math.sin(a), -r * math.cos(a), lerp(.9, -1.1, k)), (lerp(-.9, .7, u) * .8, 0, .15), 30, roll=.05 * math.sin(lt * .7))
        return {"depth": 3400}
    return anim


def s_book(S, T):
    """Burghi looks for the author."""
    c = C.cabin()
    dark(c, 55)
    z, b = pair(c, .66, -.10, zy=.40, by=-.35, zr=-.3)
    K.light("AREA", (-.9, -1.7, 2.1), 22, (1, .85, .65), .8, (0, -.4, 1.1))
    P = K.empty("bk")
    cv, pg = K.pbr("bkc", (.45, .04, .06), .4, coat=.4, bump=.2, bscale=30), K.pbr("bkp", (.95, .90, .76), .85)
    gd = K.pbr("bkg", (.95, .62, .16), .2, 1.)
    side = []
    for s in (-1, 1):
        E = K.empty("bs", (0, 0, 0), P)
        K.prim("cube", "b1", cv, E, loc=(s * .15, 0, 0), scale=(.155, .010, .20), bevel=.006, size=2)
        K.prim("cube", "b2", pg, E, loc=(s * .142, .022, 0), scale=(.138, .014, .186), bevel=.006, size=2)
        K.prim("torus", "b3", gd, E, loc=(s * .155, -.012, .02), rot=(PI / 2, 0, 0), major_radius=.055, minor_radius=.006, major_segments=40, minor_segments=8)
        side.append((E, s))
    leaf = [K.empty("lf", (0, .034, 0), P) for _ in range(5)]
    for E in leaf:
        K.prim("cube", "l", pg, E, loc=(.13, 0, 0), scale=(.13, .0012, .182), size=2).modifiers.clear()

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 55
        P.location = (b.location.x + .02, b.location.y - .46, .86 + .01 * math.sin(t * 12))
        P.rotation_euler = (.35, 0, .06 * math.sin(t * 2))
        for E, s in side:
            E.rotation_euler = (0, 0, s * .22)
        for i, E in enumerate(leaf):
            q = (lt * 2.6 + i / 5) % 1
            E.rotation_euler = (0, 0, .2 + (PI - .4) * ease(q))
        k = ease(seg(lt, 1.35, 1.6))
        C.act(t, T.amp(t, "B"), look=(.5 * math.sin(t * 9) * (1 - k), lerp(-.8, .2, k)), wide=.15 + .6 * k, brow=lerp(.7, -.6, k), nod=lerp(.20, -.08, k), yaw=.05 * math.sin(t * 3), arms=(1.25, 1.25), blink=lt - 1.3)
        hands(z, HANG)
        K.face(z, brows=.6, lids=.1, yaw=-.35, pitch=.12, blink=lt - .9)
        cam((lerp(.45, -.25, ease(u)), lerp(-1.80, -1.62, u), lerp(1.30, 1.18, u)), (-.05, -.4, 1.08), 26, roll=.05 - .08 * u)
    return anim


def s_shed(S, T):
    """Touch it, and all you hold is a glowing coat."""
    mv = glow_world(18, 110, (.04, .40, .22))
    h = Q.chicken_c("ch")
    pr = K.small_fish("pf")
    pr.scale = (1.25,) * 3
    fu = K.fuse(pr)
    K.light("AREA", (-4, -6, 5), 1000, (.85, .92, 1), 3, (0, 0, 0))
    K.light("AREA", (4, -3, -3), 260, (1, .3, .55), 3, (0, 0, 0))
    sk = K.pbr("skn", (.02, .42, 1), .2, coat=1., alpha=.6, emit=(.02, .40, 1), es=.7)
    n, J = 48, 30
    base = []
    for j in range(J + 1):
        q = j / J
        r = .80 * math.sin(PI * min(1, .13 + .84 * q ** .85)) ** .7
        base += [(r * math.cos(2 * PI * i / n), r * math.sin(2 * PI * i / n), 1.0 - 2.0 * q) for i in range(n)]
    skin = K.mesh("skin", base, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(J) for i in range(n)], sk)
    B0 = np.array(base, np.float32)
    seed = np.array([noise.noise(Vector(p) * 1.8) for p in base], np.float32)
    seed2 = np.array([noise.noise(Vector(p) * 3.1 + Vector((5, 1, 2))) for p in base], np.float32)
    spk = specks(110, ((-1, 1), (-1, 1), (-1, 1)), 33, ((.2, .8, 1), (.5, .95, 1)), (.02, .05), 5)
    gl = K.light("POINT", (0, -.5, 0), 0, (.2, .75, 1), .5)
    h0 = T.w(21, 1) - T.w(21) + .30
    o0 = T.w(21, 3) - T.w(21) + .25 if len(T.lines[21]["words"]) > 4 else h0 + .6

    def anim(t, lt, u):
        mv(t)
        q = max(0, lt - o0)
        k = ease(seg(lt, h0, h0 + .10))
        x = lerp(-4.6, -1.35, ease(seg(lt, 0, h0))) - .25 * k * math.exp(-4 * max(0, lt - h0)) + .55 * ease(seg(q, 0, .4))
        pr.location = (x, 0, .05 + .06 * math.sin(t * 3))
        pr.rotation_euler = (.25 * math.sin(t * 9) * ease(seg(q, .3, .7)), .10 * math.sin(t * 8) * ease(seg(q, .3, .7)), 0)
        K.swim(fu, -t * 12, .14)
        h["root"].location = (.45 + .10 * k + 2.0 * q * q + .5 * q, .3 * q, .05 * math.sin(t * 2) + .9 * q)
        h["root"].rotation_euler = (.1 - .5 * min(1, q), .15 * math.sin(t * 2) + .5 * min(1, q), .4 + 2.0 * q)
        Q.chicken_swim(h, t, 3 + 4 * (q > 0))
        # the coat: first tight on the body and glowing, then it slides off and hangs over the fish's head
        g = ease(seg(q, 0, .8))
        w = B0 * (1.04 + .10 * g)
        w = w * (1 - .55 * g * np.abs(B0[:, 2:3]) * .6)
        fl = (seed * .55 + .14 * np.sin(t * 4 + seed2 * 9)) * g
        w[:, 0] += fl
        w[:, 1] += (seed2 * .5) * g
        w[:, 2] += (seed * .3 - .35 * np.clip(-B0[:, 2], 0, 1)) * g
        pos = np.array([.45 + .10 * k, 0, 0]) * (1 - g) + np.array([x + 1.05, 0, .10]) * g
        skin.data.vertices.foreach_set("co", (w + pos).astype(np.float32).ravel())
        skin.data.update()
        skin.hide_render = k <= 0
        sk.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .75 * k * (.6 + .4 * math.sin(t * 9)) * (1 - .4 * g)
        gl.location = (pos[0], -.8, 0)
        gl.data.energy = 45 * k * (1 - .5 * g)
        for o, p, ph, v in spk:
            m = max(0, lt - h0)
            o.hide_render = m <= 0
            d = p.normalized()
            o.location = Vector((.45, 0, 0)) + d * (.75 + 1.6 * (1 - math.exp(-2.2 * m * v))) + Vector((0, 0, -.12 * m))
            o.scale = (.035 * v * max(0, 1 - m / 2.8),) * 3
        cam((lerp(-1.1, .5, ease(u)), lerp(-7.0, -7.6, u), lerp(-.3, .9, u)), (lerp(-.7, .6, ease(u)), 0, lerp(.1, .5, u)), 30, roll=.06 - .1 * u)
        return {"depth": 3400}
    return anim


def s_sum(S, T):
    """The case so far, on Burghi's own projector: hen, cucumber, coat, exit."""
    c = C.cabin()
    dark(c, 6)
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (-.62, -.10, .02), (0, 0, .35), (.95,) * 3
    z = C.ziad((.98, .1, 0), -.75)
    K.light("AREA", (-.4, -1.9, 1.9), 13, (.6, .85, 1), .8, (-.3, -.1, 1.2))
    pm = lambda n, col, e=.45: K.pbr(n, col, .3, emit=col, es=e, alpha=.75, coat=1.)
    g = []
    at = Vector((.20, -.45, 1.42))
    H = K.empty("i1")                                         # a hen made of light, no head
    y, r = pm("hy", (1, .75, .10)), pm("hr", (1, .15, .12))
    K.prim("uv_sphere", "a1", y, H, scale=(.17, .11, .13), segments=48, ring_count=32)
    K.prim("cone", "a2", y, H, loc=(.17, 0, .09), rot=(0, .8, 0), radius1=.075, radius2=.01, depth=.17, vertices=32)
    K.tube("a3", [(-.10, 0, .06), (-.16, 0, .15), (-.17, 0, .20)], .034, y, H, (1.4, 1.1, .9))
    K.prim("torus", "a4", r, H, loc=(-.17, 0, .205), major_radius=.03, minor_radius=.008, major_segments=24, minor_segments=8)
    for s in (-1, 1):
        K.tube("a5", [(0, s * .04, -.11), (0, s * .04, -.22), (-.05, s * .04, -.225)], .010, r, H)
    g.append(H)
    G = K.empty("i2")                                         # cucumber
    gr = pm("gg", (.15, 1, .30))
    rr = [[(-.21 + .42 * j / 40, .055 * math.sin(PI * min(1, .03 + .94 * j / 40)) ** .35 * math.cos(2 * PI * i / 24), .055 * math.sin(PI * min(1, .03 + .94 * j / 40)) ** .35 * math.sin(2 * PI * i / 24) + .05 * (2 * j / 40 - 1) ** 2) for i in range(24)] for j in range(41)]
    sea.loft("b1", rr, gr, G)
    g.append(G)
    J_ = K.empty("i3")                                        # a coat on a hanger
    bl = pm("bb", (.15, .70, 1))
    v = [(-.07, 0, .12), (.07, 0, .12), (.23, 0, -.02), (.17, 0, -.08), (.10, 0, -.02), (.12, 0, -.21), (-.12, 0, -.21), (-.10, 0, -.02), (-.17, 0, -.08), (-.23, 0, -.02)]
    K.mesh("d1", [(x, -.02, q) for x, _, q in v] + [(x, .02, q) for x, _, q in v], [tuple(range(10)), tuple(range(10, 20))[::-1]] + [(i, (i + 1) % 10, 10 + (i + 1) % 10, 10 + i) for i in range(10)], bl, J_, smooth=False)
    K.tube("d2", [(0, 0, .12), (0, 0, .17), (.035, 0, .20), (.02, 0, .235), (-.02, 0, .225)], .008, pm("dw", (1, 1, 1)), J_)
    g.append(J_)
    X = K.empty("i4")                                         # running feet: an arrow with motion lines
    og = pm("oo", (1, .40, .05))
    K.mesh("e1", [(x, y_, z_) for y_ in (-.02, .02) for x, z_ in ((-.14, .045), (.05, .045), (.05, .12), (.22, 0), (.05, -.12), (.05, -.045), (-.14, -.045))],
           [tuple(range(7)), tuple(range(7, 14))[::-1]] + [(i, (i + 1) % 7, 7 + (i + 1) % 7, 7 + i) for i in range(7)], og, X, smooth=False)
    for k in range(3):
        K.prim("cube", "e2", og, X, loc=(-.24 - .03 * (k == 1), 0, .07 - .07 * k), scale=(.05, .012, .010), size=2)
    g.append(X)
    bm = K.beam_mat("prj", (.45, .85, 1), .5, .8)
    P = K.prim("cone", "prj", bm, None, radius1=.42, radius2=.03, depth=1, vertices=48, end_fill_type="NOTHING")
    P.modifiers.clear()
    for a in ("visible_shadow", "visible_diffuse", "visible_glossy"):
        setattr(P, a, False)
    lt_ = K.light("POINT", tuple(at + Vector((0, -.2, 0))), 14, (1, .8, .3), .2)
    W = T.lines[22]["words"]
    n = len(W)
    ks = [W[min(i, n - 1)]["t0"] - T.w(22) + .30 for i in ((1, 3, 4, 6) if n >= 7 else (0, 1, 2, 3))]
    lc = ((1, .75, .2), (.2, 1, .35), (.2, .7, 1), (1, .4, .1))

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 6
        i = max([k for k in range(4) if lt >= ks[k]], default=-1)
        for k, E in enumerate(g):
            q = lt - ks[k]
            s = 0 if k != i else ease(seg(q, 0, .12)) * (1 + .30 * math.sin(PI * seg(q, 0, .3)))
            E.scale = (max(.001, 1.55 * s),) * 3
            out = 0 if k != 3 else 3.0 * max(0, q - .55) ** 2
            E.location = at + Vector((out, 0, .02 * math.sin(t * 3)))
            E.rotation_euler = (0, 0, .5 * math.sin(t * 1.6) if k != 3 else 0)
        lt_.data.color = lc[max(0, i)]
        lt_.data.energy = 16 if i >= 0 else 0
        C.act(t, T.amp(t, "B"), look=(.8, .3), wide=.0, brow=.5, yaw=.35, nod=-.05, arms=(.3, 1.9 + .15 * math.sin(t * 6)), blink=lt - 1.6 if lt < 3 else lt - 3.6)
        e = Vector((b.location.x + .12, b.location.y - .28, .98))
        d = at - e
        P.location, P.scale = e + d * .5, (1, 1, d.length)
        P.rotation_euler = (-d).to_track_quat("Z", "Y").to_euler()
        hands(z, HANG, ((.10, -.24, 1.24, .1, 2.0), (-.10, -.26, 1.20, .1, 2.0)), 1)
        K.face(z, brows=.7, lids=.2, yaw=-.30, pitch=.03, blink=lt - 2.4)
        cam((lerp(-.35, .30, ease(u)), lerp(-2.0, -1.85, u), 1.30), (.10, -.2, 1.26), 24, roll=-.03 + .05 * u)
    return anim


def s_nohands(S, T):
    """Knock, knock, knock. Both look at the door, then at their own hands."""
    c = C.cabin()
    dark(c, 20)
    z, b = pair(c, .40, -.50, zy=-.55, by=-.60, zr=.0)
    K.light("AREA", (.1, -1.9, 2.1), 17, (.7, .85, 1), .9, (0, -.4, 1.3))
    l0 = T.w(23) - T.k[0][0] + .35
    k0 = T.k[0][0]

    def anim(t, lt, u):
        d = C.knock(c, t, T.k[0])
        c["key"].data.energy = 26 * (1 - .5 * min(1, max(0, d)))
        hit = ease(seg(t, k0, k0 + .14))
        c["alarm"].data.energy = 34 * hit * (.7 + .3 * math.sin(t * 8))
        fr = ease(seg(lt, l0 - .2, l0 + .15))                 # Ziad comes back to the camera
        q = ease(seg(lt, l0 + .3, l0 + .7))
        hands(z, HANG, ((.17, -.36, 1.38, -1.1, .5), (-.17, -.36, 1.38, -1.1, .5)), q)
        K.face(z, brows=.6 + .4 * hit, lids=.3 + .5 * hit, jaw=T.amp(t, "Z"), yaw=lerp(.9 * hit, .0, fr) + .25 * math.sin(lt * 4) * q, pitch=.16 * q, blink=lt - l0 - 1.4)
        C.act(t, 0, look=(lerp(.1, -.9, hit) * (1 - fr) + .8 * fr, .1), wide=hit, brow=-.9, yaw=lerp(0, -.6, hit) * (1 - fr) + .5 * fr, arms=(.4 + 1.3 * q, .4 + 1.3 * q), shake=hit * (1 - fr), blink=lt - 1.9)
        cam((lerp(-.45, .18, ease(u)), lerp(-1.95, -1.80, u), lerp(1.30, 1.42, u)), (.0, -.4, 1.36), lerp(24, 27, ease(u)), roll=.05 * hit * math.exp(-lt) * math.sin(t * 30))
        return {"fade": ease(seg(t, T.dur - .12, T.dur))}
    return anim


TITLE = None
SOURCES = [(6, 6, "MBARI"), (9, 9, "NOAA Ocean Exploration"), (19, 19, "BBC Science Focus"), (21, 21, "BBC Science Focus")]


# ---------- sound ----------
def music_moves(T):
    return [("cut", T.we(0) - .2, T.w(2) - .5), ("lift", T.w(5), T.we(6)), ("cut", T.w(8) - .3, T.we(8)), ("cut", T.w(11) - .2, T.we(15) + .2), ("lift", T.w(16) - .2, T.we(16) + .2), ("lift", T.w(19), T.we(19)),
            ("cut", T.k[0][0] - .3, T.dur)]


def sfx(T):
    out = [("clang", T.we(0) - .35 + k * .28, -14) for k in range(3)]
    out += [("ding", T.w(6, k), -8) for k in range(3)] + [("ding", T.w(7), -9), ("bubble", T.w(8) - .25, 3), ("boing", T.w(8) - .2, -5), ("bubble", T.w(9) + .35, -2), ("riser", T.w(11), -8), ("boom", T.w(15, 1), 1),
            ("boing", T.w(17), -7), ("boing", T.w(18), -5), ("bubble", T.w(21, 1), 0), ("ding", T.w(22), -10)]
    for q in T.k[0]:
        out += [("thud", q, 7), ("clang", q, -9)]
    return out
