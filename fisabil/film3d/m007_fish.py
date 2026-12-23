"""FS-M001 «من على الباب؟», scene 7: the last suspect smiles.

Lines: 0 B ghost, smiling | 1 Z a fish, below 8000 m | 2 Z deepest ever filmed | 3 B jelly / steel | 4 B why not crushed | 5 Z does not resist, no air | 6 Z remember: air gives way, water does not |
7 B drink all the water | 8 Z are you knocking? | 9 B a confession | 10 Z with its cheek? | 11 B struck off, list over | 12 Z below this, no fish | 13 B and the sound goes on | knock.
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
    import sea3 as D
    from mathutils import Matrix, Vector, noise
    from m001_knock import GLASS, GUARD, HANG, INK, MOUTH, UP, cam, hands, live, pair
    from m005_lights import dark, eyes_glow, specks, window_out
    from m006_press import grip
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_stamp",)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_ghost)), dict(t0=w(1) - .25, f=live(s_fish)), dict(t0=w(2) - .3, f=live(s_star)), dict(t0=w(3) - .25, f=live(s_sweets)),
            dict(t0=w(4) - .3, f=live(s_walls)), dict(t0=w(6) - .35, f=live(s_bottles)), dict(t0=w(7) - .25, f=live(s_drink)), dict(t0=w(8) - .4, f=live(s_ask)),
            dict(t0=w(9) - .25, f=live(s_lens)), dict(t0=w(10) - .25, f=live(s_cheek)), dict(t0=w(11) - .4, f=live(s_stamp)), dict(t0=w(12) - .35, f=live(s_bye)),
            dict(t0=w(13) - .5, f=live(s_alone))]


def s_ghost(S, T):
    """Two black dots and a smile come out of the dark. Two heads in front of the window duck."""
    c = C.cabin()
    dark(c, 5)
    K.world((.002, .006, .02), 1)
    z, b = pair(c, .60, -.62, zr=PI - .25, br=PI + .25, zy=-.95, by=-1.0)
    R, fu = D.snailfish()
    face_l = K.light("AREA", (-.2, -2.7, 2.6), 0, (1, .88, .86), .7, (0, -4, 1.6))
    st = specks(60, ((-4, 4), (-9, -3), (-1, 5)), 3, ((.6, .8, 1),), (.02, .05), 1.)
    K.light("AREA", (.1, 1.3, 2.3), 8, (.5, .7, 1), 1., (0, -1, 1.2))
    g0 = T.w(0) - .1

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 5
        for o, p, ph, v in st:
            o.location = p + Vector((.1 * math.sin(t + ph), 0, .1 * math.cos(t * v + ph)))
        k = ease(seg(lt, .05, 1.0))
        y = lerp(-7.5, -3.35, k) + .5 * ease(seg(lt, 1.6, 3.6))
        R.location = (.02 + .06 * math.sin(t * 1.3), y - .5, 1.62 + .05 * math.sin(t * 1.9))
        R.rotation_euler = (0, .05 * math.sin(t * 1.6), -PI / 2 + .14 * math.sin(t * .9))
        D.snail_move(fu, t, 5)
        face_l.data.energy = 26 * k
        C.act(t, T.amp(t, "B"), wide=.8, brow=-1, yaw=.15 * math.sin(t * 9) * math.exp(-max(0, lt - g0)), shake=1 * math.exp(-1.2 * max(0, lt - g0)), arms=(2.6 * ease(seg(lt, g0, g0 + .15)), 2.6 * ease(seg(lt, g0, g0 + .15))))
        hands(z, HANG, ((.30, -.30, 1.55, -1.2, .2), (-.30, -.30, 1.55, -1.2, .2)), ease(seg(lt, g0, g0 + .2)) * (1 - .6 * ease(seg(lt, 1.6, 2.4))))
        K.face(z, yaw=0, pitch=.06)
        z.location.z = -.10 * ease(seg(lt, g0, g0 + .15))
        cam((lerp(.18, -.10, u), lerp(1.25, .10, ease(u)), 1.58), (.0, -2.4, 1.64), lerp(25, 27, u), roll=.04 * math.sin(lt * 2))
    return anim


def deep(tint, n=120, seed=2, box=((-13, 13), (2, 22), (-8, 8))):
    K.world(tuple(v * .08 for v in tint), 1)
    K.Fog(9, 42, tuple(v * .13 for v in tint), .5)
    st = specks(n, box, seed, ((.7, .9, 1), (1, .9, .8)), (.008, .025), 1.4)

    def move(t, drift=(0, 0, .15)):
        for o, p, ph, v in st:
            o.location = p + Vector((.25 * math.sin(t * v + ph) + drift[0] * t % 1, 0, .2 * math.cos(t * v + ph)))
    return move


def s_fish(S, T):
    """Pink, soft, unbothered. It glides along the grey plain past our tiny submarine."""
    mv = deep((.10, .30, .75), 130, 5)
    mud = K.pbr("mud", (.36, .27, .20), .9, bump=.5, bscale=5, col2=(.22, .17, .16), cscale=1.2)
    K.terrain("mud", mud, (70, 70), 240, lambda x, y: .55 * K.fbm(x * .2, y * .2, 4.) - 1.75 + .02 * max(0, y) ** 1.35)
    R, fu = D.snailfish()
    R.scale = (1.15,) * 3
    sub = K.submarine()
    sub.scale = (.55,) * 3
    K.head_beams(sub, 700, .45, 8)
    K.light("AREA", (-3, -5, 4), 520, (1, .93, .88), 2, (0, 0, 0))
    K.light("AREA", (4, 4, 2.5), 900, (.45, .65, 1), 3, (0, 0, 0))
    d0 = T.w(1, 3) - T.w(1)

    def anim(t, lt, u):
        mv(t)
        R.location = (lerp(1.1, -.9, u), 0, .02 + .10 * math.sin(t * 1.6))
        R.rotation_euler = (.06 * math.sin(t * 1.1), .07 * math.sin(t * 1.6 + 1), .30 + .20 * math.sin(t * .8))
        D.snail_move(fu, t, 6)
        sub.location, sub.rotation_euler = (4.4 - .3 * lt, 5.8, .9 + .1 * math.sin(t)), (0, .03 * math.sin(t), -.75)
        a = lerp(-.75, .25, ease(u))
        cam((4.6 * math.sin(a) + lerp(.5, -.5, u), -4.6 * math.cos(a), lerp(-.7, .7, u)), (lerp(.35, -.35, u), 0, .02), 29, roll=.06 - .10 * u)
        return {"depth": 8336}
    return anim


def s_star(S, T):
    """A film star at last: spotlight, clapper board, its best side to the camera on its three legs."""
    mv = deep((.45, .12, .35), 110, 8)
    R, fu = D.snailfish()
    sand = K.pbr("snd", (.34, .20, .22), .9, bump=.5, bscale=5, col2=(.24, .13, .20), cscale=1.2)
    K.terrain("snd", sand, (60, 60), 200, lambda x, y: .22 * K.fbm(x * .3, y * .3, 7.) - 1.35 + .03 * max(0, y - 1) ** 1.4)
    stl, blk = K.pbr("ls", (.75, .78, .82), .2, 1.), K.pbr("lb", (.02, .02, .025), .35, coat=.5)
    yel, rd = K.pbr("ly", (1, .55, .02), .35, coat=.6), K.pbr("lr", (1, .02, .02), .3, emit=(1, .02, .02), es=5)
    G = K.empty("rig", (2.35, -.75, -1.3))                    # the camera lander: tripod, housing, lamps
    for k in range(3):
        a = k * 2 * PI / 3 + .4
        K.tube("lg", [(.18 * math.cos(a), .18 * math.sin(a), 1.25), (.75 * math.cos(a), .75 * math.sin(a), 0)], .035, stl, G)
        K.prim("cylinder", "ft", yel, G, loc=(.75 * math.cos(a), .75 * math.sin(a), .02), radius=.14, depth=.06, vertices=32, bevel=.015)
    K.prim("torus", "tr", stl, G, loc=(0, 0, .75), major_radius=.40, minor_radius=.022, major_segments=64)
    H = K.empty("cam", (0, 0, 1.45), G)
    K.prim("cylinder", "cb", yel, H, rot=(0, PI / 2, 0), radius=.25, depth=.75, vertices=48, bevel=.04)
    K.prim("cylinder", "cl", blk, H, loc=(-.42, 0, 0), rot=(0, PI / 2, 0), radius=.19, depth=.12, vertices=48, bevel=.02)
    K.prim("uv_sphere", "cg", K.pbr("lens", (.02, .05, .16), .02, coat=1.), H, loc=(-.44, 0, 0), scale=(.09, .15, .15), segments=48, ring_count=24)
    rec = K.prim("uv_sphere", "rec", rd, H, loc=(-.18, -.10, .25), scale=(.045,) * 3, segments=20, ring_count=12)
    for s in (-1, 1):
        K.prim("cylinder", "lp", blk, H, loc=(-.10, s * .48, .28), rot=(0, PI / 2, 0), radius=.12, depth=.22, vertices=32, bevel=.02)
        K.prim("cylinder", "lq", K.pbr("lq", (1, 1, 1), .3, emit=(1, .93, .8), es=6), H, loc=(-.215, s * .48, .28), rot=(0, PI / 2, 0), radius=.095, depth=.02, vertices=32)
        K.tube("lt", [(.0, s * .20, .1), (.02, s * .42, .20)], .02, stl, H)
    for s in (-1, 1):
        K.light("SPOT", (2.1, -.75 + s * .5, .5), 420, (1, .92, .78), .1, (-.6, 0, .1), None, 50, .7)
    CB = K.empty("clap", (-1.30, -1.35, -.35))
    wt = K.pbr("cw", (.95, .95, .92), .5)
    K.prim("cube", "c1", blk, CB, scale=(.34, .015, .25), bevel=.012, size=2)
    arm = K.empty("arm", (-.34, 0, .27), CB)
    for M, z_, sgn in ((CB, .285, 1), (arm, .045, -1)):
        x0 = 0 if M is CB else .34
        K.prim("cube", "c2", wt, M, loc=(x0, 0, z_), scale=(.34, .018, .035), bevel=.004, size=2)
        for k in range(4):
            K.mesh("c3", [(x0 - .30 + k * .17 + dx, -.0195, z_ + dz) for dx, dz in ((0, -.034), (.08, -.034), (.08 + .05 * sgn, .034), (.05 * sgn, .034))], [(0, 1, 2, 3)], blk, M, smooth=False)
    for k in range(3):
        K.prim("cube", "c4", wt, CB, loc=(0, -.0165, .10 - .13 * k), scale=(.29, .002, .006), size=2)
    K.light("AREA", (-4, -5, 4), 300, (.8, .8, 1), 3, (0, 0, 0))
    K.light("AREA", (-2, 5, 3), 520, (1, .35, .6), 3, (0, 0, 0))

    def anim(t, lt, u):
        mv(t)
        R.location = (-.35 + .08 * math.sin(t), .10, .12 + .08 * math.sin(t * 1.7))
        R.rotation_euler = (0, .10 * math.sin(t * 1.4) - .05, PI + .55 + .55 * math.sin(lt * 1.6))
        D.snail_move(fu, t, 5)
        H.rotation_euler = (0, .10 + .03 * math.sin(t * 3), .22 + .10 * math.sin(t * 1.2))
        rec.scale = ((.045 if (t * 2) % 1 < .6 else .02),) * 3
        k = seg(lt, .30, .42)
        arm.rotation_euler = (0, -.75 * (1 - ease(k)), 0)
        CB.location = (-1.30 - 2.2 * ease(seg(lt, .75, 1.3)), -1.35, -.30 + .02 * math.sin(lt * 40) * (k >= 1) * math.exp(-9 * max(0, lt - .42)))
        CB.rotation_euler = (0, .05, .12)
        cam((lerp(-1.9, 1.0, ease(u)), lerp(-4.3, -5.4, ease(u)), lerp(-.2, .75, u)), (lerp(-.5, .75, ease(u)), 0, lerp(-.10, -.05, u)), 29, roll=-.05 + .08 * u)
        return {"depth": 8336}
    return anim


def s_sweets(S, T):
    """A steel ball on a sweet trolley, between a shivering jelly fish and a cream puff."""
    K.world((1, .50, .58), .22)
    K.Fog(40, 90, (0, 0, 0), .1)
    K.prim("cube", "wl", K.pbr("wl", (.92, .32, .42), .7), None, loc=(0, 5, 3), scale=(14, .1, 7), size=2)
    for i in range(-8, 9):
        K.prim("cube", "ws", K.pbr("ws", (.95, .82, .72), .7), None, loc=(i * 1.5, 4.88, 3), scale=(.38, .02, 7), size=2)
    K.prim("cylinder", "tb", K.pbr("tb", (.12, .55, .55), .35, coat=.6), None, loc=(0, 0, -.08), radius=3.0, depth=.16, vertices=96, bevel=.04)
    pl = K.pbr("pl", (.96, .95, .92), .15, coat=.9)
    gd = K.pbr("gd", (1, .70, .25), .2, 1.)

    def plate(x, y, r):
        K.prim("cylinder", "p", pl, None, loc=(x, y, .035), radius=r, depth=.05, vertices=96, bevel=.02)
        K.prim("torus", "pr", gd, None, loc=(x, y, .062), major_radius=r * .95, minor_radius=.012, major_segments=96, minor_segments=8)
    plate(-.85, 0, .98)
    plate(1.35, .15, .82)
    R, fu = D.snailfish()
    for m in bpy.data.materials:                              # it is a dessert now
        if m.name.startswith("sn_skin"):
            I = m.node_tree.nodes["Principled BSDF"].inputs
            I["Alpha"].default_value, I["Roughness"].default_value = .72, .06
    R.scale = (.68,) * 3
    cr = K.pbr("crm", (1, .96, .88), .5, sss=.3)
    for k in range(9):                                        # cream roses round the plate
        a = k * 2 * PI / 9 + .2
        x, y = -.85 + .84 * math.cos(a), .84 * math.sin(a)
        for j in range(3):
            K.prim("uv_sphere", "cr", cr, None, loc=(x, y, .09 + .055 * j), scale=(.085 - .024 * j, .085 - .024 * j, .045), segments=24, ring_count=14)
    ch = K.pbr("chr", (.80, .01, .04), .08, coat=1.)
    CH = K.empty("ch")
    K.prim("uv_sphere", "ch", ch, CH, scale=(.085,) * 3, segments=40, ring_count=24)
    K.tube("cs", [(0, 0, .07), (.03, 0, .17), (.09, 0, .24)], .007, K.pbr("cst", (.15, .30, .05), .6), CH)
    st = K.pbr("stl", (.55, .58, .62), .16, 1., bump=.02, bscale=40)
    BL = K.empty("bl", (1.35, .15, .06))
    K.prim("uv_sphere", "ball", st, BL, loc=(0, 0, .56), scale=(.56,) * 3, segments=96, ring_count=64)
    K.prim("torus", "bs", K.pbr("bo", (1., .27, .004), .28, coat=.6), BL, loc=(0, 0, .56), major_radius=.56, minor_radius=.03, major_segments=96)
    for k in range(20):
        a = k * PI / 10
        K.prim("cylinder", "bb", gd, BL, loc=(.59 * math.cos(a), .59 * math.sin(a), .56), rot=(0, PI / 2, a), radius=.022, depth=.03, vertices=6)
    HM = K.empty("hm")                                        # a wooden hammer tests both
    K.prim("cylinder", "h1", K.pbr("wd", (.55, .28, .10), .5, bump=.2, bscale=12), HM, loc=(0, 0, 0), rot=(0, PI / 2, 0), radius=.13, depth=.42, vertices=40, bevel=.02)
    K.prim("cylinder", "h2", K.pbr("wd2", (.75, .48, .22), .5), HM, loc=(0, -.55, .0), rot=(PI / 2, 0, 0), radius=.028, depth=1.0, vertices=20)
    K.light("AREA", (-3, -4, 5), 230, (1, .90, .78), 2, (0, 0, .4))
    K.light("AREA", (4, -2, 2), 110, (.5, .85, 1), 1.5, (0, 0, .4))
    s0 = T.w(3, 2) - T.w(3) + .25
    f0 = T.w(3, 3) - T.w(3) + .30

    def anim(t, lt, u):
        kick = [max(0, lt - q) * (lt > q) for q in (.45, 1.1)]
        w = sum(math.exp(-1.8 * q) * math.sin(q * 26) for q in kick if q > 0) + .12 * math.sin(t * 9)
        R.location, R.rotation_euler = (-.80, 0, .32 + .02 * w), (.10 * w, 0, .55 + .06 * w)
        D.snail_move(fu, t, 9, .05)
        o, r = fu
        co = np.empty(len(r) * 3, np.float32)
        o.data.vertices.foreach_get("co", co)
        co = co.reshape(-1, 3)
        co[:, 0] += .16 * w * (r[:, 2] + .35)
        co[:, 2] *= 1 - .06 * w
        co[:, 2] = np.maximum(co[:, 2], -.33 + 0 * co[:, 2])
        o.data.vertices.foreach_set("co", co.ravel())
        o.data.update()
        CH.location = (-.80 - .20 + .12 * w, -.10, .60 + .03 * abs(w))
        CH.rotation_euler = (0, .4 * w, 0)
        a = ease(seg(lt, s0, f0 - .02))
        q = max(0, lt - f0)
        hit = math.exp(-7 * q) * (lt > f0)
        HM.location = (1.35, -.05, lerp(2.6, 1.32, a ** 2) + (.75 * (1 - math.exp(-5 * q))))
        HM.rotation_euler = (lerp(.9, .0, a) + .35 * (1 - math.exp(-6 * q)) + .1 * hit * math.sin(t * 70), PI / 2, 0)
        HM.hide_render = False
        BL.location.x = 1.35 + .012 * hit * math.sin(t * 90)
        e = ease(u)
        cam((lerp(-1.7, 1.5, e), lerp(-3.7, -4.1, u), lerp(1.0, 1.35, u)), (lerp(-.75, .75, e), 0, lerp(.35, .58, e)), 30, roll=-.05 + .09 * u)
    return anim


def s_walls(S, T):
    """The same two walls of water: a balloon bursts, the fish just goes thin and keeps smiling."""
    mv = deep((.02, .38, .55), 60, 11)
    wm = K.pbr("wtr", (.005, .22, .60), .05, coat=1., alpha=.88, bump=.5, bscale=1.2, emit=(.01, .30, .85), es=.18)
    W = [K.terrain("wt%d" % s, wm, (10, 10), 100, lambda x, y: .30 * K.fbm(x * .6, y * .6, 5. + s) + .10 * math.sin(x * 2)) for s in (0, 1)]
    R, fu = D.snailfish()
    R.scale = (1.0,) * 3
    bm = K.pbr("bal", (1, .72, .02), .12, coat=1., alpha=.92, sss=.1)
    BA = K.empty("ba")
    K.prim("uv_sphere", "b", bm, BA, scale=(.62, .62, .74), segments=64, ring_count=40)
    K.prim("cone", "bk", bm, BA, loc=(0, 0, -.78), radius1=.10, radius2=.02, depth=.12, vertices=24)
    st = K.tube("bs", [(0, 0, -.82), (.08, 0, -1.2), (-.06, 0, -1.6), (.04, 0, -2.0)], .010, K.pbr("bst", (.95, .95, .9), .7), BA)
    rnd = random.Random(8)
    sh = []
    for i in range(26):                                       # rubber scraps
        a, b = rnd.uniform(0, 2 * PI), rnd.uniform(-1.2, 1.2)
        d = Vector((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b)))
        n = 7
        o = K.mesh("sc", [(rnd.uniform(.05, .20) * math.cos(k * 2 * PI / n), .03 * math.sin(k * 2.1), rnd.uniform(.05, .20) * math.sin(k * 2 * PI / n)) for k in range(n)], [tuple(range(n))], bm)
        sh.append((o, d, rnd.uniform(.7, 1.5), rnd.uniform(0, 6)))
    bub = K.pbr("bub", (.85, .97, 1), .03, coat=1., alpha=.35, emit=(.7, .95, 1), es=.15)
    BB = [(K.prim("uv_sphere", "bb", bub, None, segments=20, ring_count=14), rnd.gauss(0, .3), rnd.gauss(0, .3), rnd.gauss(0, .35), rnd.uniform(.03, .13)) for _ in range(46)]
    K.light("AREA", (-4, -7, 5), 900, (1, .95, .88), 3, (0, 0, 0))
    K.light("AREA", (4, -5, -3), 420, (.35, .6, 1), 3, (0, 0, 0))
    K.light("AREA", (0, -4.6, 1.2), 210, (1, .92, .86), 1.2, (0, 0, .1))
    p0 = T.w(4, 2) - T.w(4) + .55
    f0 = T.w(5) - T.w(4) + .1
    n0 = T.w(5, 2) - T.w(4) + .3

    def anim(t, lt, u):
        mv(t)
        ph2 = lt > f0
        k = ease(seg(lt, .25, p0)) if not ph2 else ease(seg(lt, f0 + .45, n0 + .15)) * (1 + .05 * math.sin(t * 5))
        q = max(0, lt - p0)
        x = lerp(3.6, .62, k) if not ph2 else lerp(2.9, .82, k)
        if not ph2 and q > 0:
            x = lerp(.62, 2.9, ease(seg(q, .35, f0 - p0)))
        W[0].location, W[0].rotation_euler = (-x - .12, 0, 0), (0, PI / 2, 0)
        W[1].location, W[1].rotation_euler = (x + .12, 0, 0), (0, -PI / 2, 0)
        pop = q > 0
        for o in BA.children_recursive:
            o.hide_render = pop
        s = min(1, x / .72)
        BA.location = (0, .0, .15 + .05 * math.sin(t * 2))
        BA.scale = (s, 1 + .30 * (1 - s), 1 + .35 * (1 - s))
        for o, d, v, ph in sh:
            o.hide_render = not pop or q > 2.6
            o.location = Vector((0, -.2, .15)) + d * v * (1 - math.exp(-5 * q)) + Vector((0, -.5 * q, -.35 * q * q))
            o.rotation_euler = (ph + 6 * q, ph * 2 + 5 * q, ph)
        for o, a, b_, c_, r in BB:
            o.hide_render = not pop
            o.location = (a * (1 + 2 * q), -.3 + b_, c_ + 2.4 * q + 1.0 * q * q)
            o.scale = (r * (1 + .3 * math.sin(q * 20)), r, r)
        g = ease(seg(lt, f0 - .75, f0 + .25))
        R.location = (0, lerp(7, 0, g), .05 + .06 * math.sin(t * 2))
        sq = k if ph2 else 0
        R.rotation_euler = (0, .04 * math.sin(t * 2), PI / 2 + .10 * math.sin(t * 1.3))
        D.snail_move(fu, t, 5, .14, min(1, sq) * .85)
        cam((lerp(-1.0, .9, ease(u)), lerp(-5.6, -4.3, u), lerp(-.3, .55, u)), (0, 0, .08), 30, roll=.06 * math.sin(lt * .8))
        return {"depth": 8336}
    return anim


def bottle_mesh(name, mat, parent, dent=0.):
    """Plastic bottle, 1 tall; dent moves with bottle_dent()."""
    prof = [(0, .02), (.13, 0), (.165, .02), (.17, .05), (.165, .10), (.17, .14), (.165, .20), (.17, .24), (.17, .36), (.158, .40), (.17, .44), (.17, .62), (.15, .72), (.10, .80), (.062, .85), (.058, .90), (.072, .905), (.072, .92), (.058, .925), (.058, .98)]
    fine = []
    for (r0, z0), (r1, z1) in zip(prof, prof[1:]):
        m = max(2, int((abs(z1 - z0) + abs(r1 - r0)) / .015))
        fine += [(lerp(r0, r1, k / m), lerp(z0, z1, k / m)) for k in range(m)]
    fine.append(prof[-1])
    n = 80
    v = [(max(r, .001) * math.cos(2 * PI * i / n), max(r, .001) * math.sin(2 * PI * i / n), z) for r, z in fine for i in range(n)]
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(fine) - 1) for i in range(n)]
    o = K.mesh(name, v, f, mat, parent)
    return o, np.array(v, np.float32)


def bottle_dent(b, k):
    """k 0..1: the bottle folds in on itself."""
    o, r = b
    a = np.arctan2(r[:, 1], r[:, 0])
    mid = np.clip(1 - np.abs(r[:, 2] - .40) / .46, 0, 1) ** .5
    fold = .5 + .5 * np.cos(3 * a + 5 * r[:, 2]) + .25 * np.sin(5 * a - 17 * r[:, 2])
    s = 1 - k * mid * (.45 + .42 * fold)
    w = r.copy()
    w[:, 0] *= s
    w[:, 1] *= s
    w[:, 2] *= 1 - .20 * k
    w[:, 0] += .06 * k * np.sin(r[:, 2] * 7) * mid
    o.data.vertices.foreach_set("co", w.astype(np.float32).ravel())
    o.data.update()


def s_bottles(S, T):
    """Remember this one: the bottle of air folds up, the bottle of water does not even blink."""
    K.world((.02, .10, .30), 1)
    K.Fog(9, 40, (.02, .10, .32), .4)
    st = specks(120, ((-9, 9), (1, 16), (-6, 7)), 15, ((.7, .9, 1),), (.008, .025), 1.4)
    sand = K.pbr("snd", (.52, .40, .26), .9, bump=.5, bscale=6)
    K.terrain("snd", sand, (50, 50), 200, lambda x, y: .16 * K.fbm(x * .4, y * .4, 2.) - 1.12 + .02 * max(0, y) ** 1.5)
    gl = K.pbr("pet", (.75, .95, 1), .04, coat=1., alpha=.30)
    capm = K.pbr("cap", (1, .12, .04), .3, coat=.6)
    wat = K.pbr("wa", (.0, .28, .85), .05, coat=1., alpha=.85, emit=(.0, .30, .95), es=.22)
    air = K.pbr("ai", (1, .42, .01), .3, alpha=.60, emit=(1, .34, .01), es=.16)
    G = [K.empty("g%d" % i, (x, 0, -1.0)) for i, x in enumerate((-.95, .95))]
    P = []
    for g, m in zip(G, (air, wat)):
        g.scale = (2.15,) * 3
        P.append((bottle_mesh("pet", gl, g), bottle_mesh("in", m, g)))
        P[-1][1][0].scale = (.93, .93, .955)
        K.prim("cylinder", "cp", capm, g, loc=(0, 0, .985), radius=.075, depth=.075, vertices=40, bevel=.012)
    caps = [o for o in bpy.data.objects if o.name.startswith("cp")]
    wh, bk = K.pbr("ew", (1, 1, 1), .1, coat=1.), K.pbr("eb", (.01, .01, .02), .05, coat=1.)
    E = []
    for g in G:                                               # both have eyes, of course
        e = K.empty("ey", (0, -.165, .54), g)
        for s in (-1, 1):
            q = K.prim("uv_sphere", "e1", wh, e, loc=(s * .062, 0, 0), scale=(.052, .022, .058), segments=32, ring_count=20)
            K.prim("uv_sphere", "e2", bk, e, loc=(s * .062, -.020, 0), scale=(.022, .010, .028), segments=20, ring_count=14)
        E.append(e)
    rnd = random.Random(1)
    am = K.pbr("arr", (.01, .40, 1), .12, coat=1., emit=(.01, .40, 1), es=.9)
    Ar = []
    for g in (0, 1):
        for k in range(9):
            a = k * 2 * PI / 9 + .35
            if abs(math.sin(a) + 1) < .15:
                continue
            for z_ in (.28, .62):
                e = K.empty("ar", (0, 0, 0), G[g])
                K.prim("cone", "ah", am, e, loc=(.06, 0, 0), rot=(0, -PI / 2, 0), radius1=.045, radius2=.004, depth=.09, vertices=24)
                K.prim("cylinder", "as", am, e, loc=(.15, 0, 0), rot=(0, PI / 2, 0), radius=.018, depth=.11, vertices=20)
                e.rotation_euler = (0, 0, a)
                Ar.append((e, a, z_, g))
    K.light("AREA", (-4, -6, 5), 700, (1, .95, .85), 2.5, (0, 0, 0))
    K.light("AREA", (4, 4, 3), 700, (.3, .7, 1), 3, (0, 0, 0))
    K.light("AREA", (0, -5, -.3), 90, (1, .7, .5), 2, (0, 0, 0))
    a0 = T.w(6, 3) - T.w(6) + .45
    w0 = T.w(6, 5) - T.w(6) + .40

    def anim(t, lt, u):
        for o, p, ph, v in st:
            o.location = p + Vector((.2 * math.sin(t * v + ph), 0, .2 * math.cos(t * v + ph)))
        k = ease(seg(lt, a0, a0 + .55))
        kk = [k * (1 + .05 * math.sin(max(0, lt - a0) * 22) * math.exp(-3 * max(0, lt - a0))), 0]
        h2 = ease(seg(lt, w0, w0 + .2)) * (1 - ease(seg(lt, w0 + .5, w0 + .8)))
        for i in (0, 1):
            bottle_dent(P[i][0], kk[i])
            bottle_dent(P[i][1], kk[i] * 1.05)
            caps[i].location.z = .985 - .20 * .985 * kk[i]
        E[0].location = (.03 * k, -.165 + .085 * k, .54 - .11 * k)
        E[0].scale = (1 - .25 * k, 1, 1 + .35 * k)
        E[1].scale = (1, 1, 1 if (lt % 2.1) > .1 else .1)
        G[0].rotation_euler = (0, .13 * k + .02 * math.sin(t * 3), .15 * math.sin(t))
        G[1].rotation_euler = (0, .02 * math.sin(t * 2), -.12 * math.sin(t) + .0)
        G[1].location.x = .95 + .012 * h2 * math.sin(t * 60)
        for e, a, z_, g in Ar:
            q = k if g == 0 else ease(seg(lt, w0 - .1, w0 + .15))
            r = lerp(.62, .175 if g else .11, q) + (.10 * (1 - ease(seg(lt, w0 + .15, w0 + .5))) - .10 + .22 * ease(seg(lt, w0 + .15, w0 + .5)) if g and lt > w0 + .15 else 0)
            e.location = (r * math.cos(a), r * math.sin(a), z_ * (1 - .2 * (k if g == 0 else 0)))
        e = ease(seg(lt, a0 + .4, w0 + .1))
        cam((lerp(-1.5, 1.3, e), lerp(-4.1, -4.5, u), lerp(.0, .45, u)), (lerp(-.60, .35, e), 0, .0), 30, roll=-.05 + .09 * u)
        return {"depth": 8336}
    return anim


def s_drink(S, T):
    """Burghi follows the advice to the letter."""
    c = C.cabin()
    dark(c, 65)
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (0, -.30, .02), (0, 0, 0), (.95,) * 3
    K.light("AREA", (-.9, -1.9, 2.2), 32, (1, .88, .70), .8, (0, -.4, 1.1))
    K.light("AREA", (1.3, -1.2, 1.0), 14, (.3, .7, 1), .6, (0, -.4, 1.1))
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    gl = K.pbr("jg", (.80, .95, 1), .04, coat=1., alpha=.28)
    wat = K.pbr("wa", (.0, .30, .85), .05, coat=1., alpha=.80, emit=(.0, .30, .9), es=.15)
    J = K.empty("jug")
    K.prim("cylinder", "j1", gl, J, loc=(0, 0, 0), radius=.20, depth=.42, vertices=64, bevel=.04)
    K.prim("cone", "j2", gl, J, loc=(0, 0, .27), radius1=.17, radius2=.05, depth=.14, vertices=48)
    K.prim("cylinder", "j3", gl, J, loc=(0, 0, .37), radius=.05, depth=.10, vertices=32)
    wl = K.prim("cylinder", "j4", wat, J, loc=(0, 0, -.02), radius=.185, depth=.36, vertices=64, bevel=.03)
    stm = K.tube("str", [(0, 0, 0)] * 4, .030, wat)
    ears = []
    rnd = random.Random(3)
    drop = [(K.prim("uv_sphere", "dr", wat, None, segments=16, ring_count=10), rnd.choice((-1, 1)), rnd.uniform(.0, 1), rnd.uniform(.6, 1.2), rnd.uniform(-.25, .25), rnd.uniform(.010, .026)) for _ in range(70)]
    belly = [o for o in B.children if o.name.startswith("belly") or o.name.startswith("belt")]
    s0 = [o.scale.copy() for o in belly]

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 65
        k = ease(seg(lt, .15, .7))
        f = seg(lt, .7, 3.2)
        C.act(t, T.amp(t, "B") * (1 - k) + .9 * k, look=(0, .7), wide=.3 + .4 * f, brow=lerp(-.6, .1, k), nod=-.34 * k, yaw=.05 * math.sin(t * 9) * f, arms=(2.55 * k + .3, 2.55 * k + .3), blink=lt - 1.7)
        for o, s in zip(belly, s0):
            g = 1 + .42 * f + .02 * math.sin(t * 16) * f
            o.scale = (s[0] * g, s[1] * g, s[2] * (1 + .10 * f))
        J.location = (0, -.70 + .02 * math.sin(t * 5), lerp(1.10, 1.70, k))
        J.rotation_euler = (lerp(0, -2.0, k) * -1, 0, 0)
        wl.scale = (1, 1, max(.05, 1 - .85 * f))
        wl.location.z = -.02 + .15 * .85 * f
        bpy.context.view_layer.update()
        m = J.matrix_world @ Vector((0, 0, .40))
        e = H.matrix_world @ Vector((0, -.29, .13))
        on = lt > .62
        stm.hide_render = not on
        for q, p in zip(stm.data.splines[0].bezier_points, (m, m.lerp(e, .33) + Vector((0, 0, .02)), m.lerp(e, .7), e)):
            q.co = p + Vector((.006 * math.sin(t * 31 + p.z * 20), 0, 0))
        for o, s, d, v, y, r in drop:                          # and out it comes, at both ears
            q = (lt - 1.6 - d * .9)
            o.hide_render = q < 0
            q = max(0, q) % .9
            p = H.matrix_world @ Vector((s * .37, 0, .22))
            o.location = p + Vector((s * v * q, y * q, 1.1 * q - 3.6 * q * q))
            o.scale = (r, r, r * (1 + q))
        x, y = lerp(-.75, .55, ease(u)), lerp(-2.15, -1.95, u)
        g = min(1, 2.12 / math.hypot(x, y))                                               # never behind the cabin wall
        cam((x * g, y * g, lerp(1.05, 1.30, u)), (0, -.38, 1.18), 25, roll=.06 - .11 * u)
    return anim


def s_ask(S, T):
    """An interrogation through glass: two noses, thirteen centimetres of window between them."""
    K.world((.004, .012, .05), 1)
    K.Fog(9, 40, (.006, .02, .08), .4)
    mv = specks(90, ((.6, 8), (1, 12), (-5, 5)), 9, ((.6, .85, 1),), (.008, .025), 1.4)
    z = C.ziad((-1.02, 0, -1.42), PI / 2)
    hull = K.pbr("hull", (1., .27, .004), .28, coat=.6)
    inn = K.pbr("inn", (.72, .16, .02), .5)
    stl = K.pbr("ws", (.55, .58, .62), .2, 1.)
    gls = K.pbr("gls", (.55, .85, 1), .02, coat=1., alpha=.10)
    for s in (1, -1):                                         # the wall, cut open: above and below the window
        K.prim("cube", "wl", hull, None, loc=(.06, .85, s * 2.02), scale=(.13, 1.35, 1.25), bevel=.03, size=2)
        K.prim("cube", "wi", inn, None, loc=(-.10, .85, s * 2.02), scale=(.05, 1.35, 1.24), bevel=.02, size=2)
        K.prim("cube", "wr", stl, None, loc=(.0, .85, s * .80), scale=(.24, 1.37, .06), bevel=.03, size=2)
        for k in range(7):
            K.prim("cylinder", "bt", stl, None, loc=(.20, -.35 + k * .4, s * .98), rot=(0, PI / 2, 0), radius=.05, depth=.06, vertices=6)
    K.prim("cube", "gl", gls, None, loc=(.02, .85, 0), scale=(.10, 1.30, .76), bevel=.02, size=2)
    R, fu = D.snailfish()
    R.scale = (.80,) * 3
    K.light("AREA", (-2.4, -2.2, 1.6), 46, (1, .78, .50), 1., (-.9, 0, .1))
    K.light("AREA", (2.5, -2.5, 2.2), 90, (.75, .88, 1), 1.4, (1, 0, 0))
    K.light("AREA", (2.2, 3.5, -1), 120, (.2, .45, 1), 2, (1, 0, 0))
    K.world((.004, .012, .05), 1)
    back = K.prim("cube", "bk", K.pbr("bk", (.60, .13, .02), .6), None, loc=(-3.1, 2.2, 0), scale=(3.0, .06, 3.5), size=2)

    def anim(t, lt, u):
        for o, p, ph, v in mv:
            o.location = p + Vector((.1 * math.sin(t * v + ph), 0, .15 * math.cos(t * v + ph)))
        k = ease(seg(lt, .0, .7))
        R.location = (lerp(1.7, .72, k), 0, .02 + .04 * math.sin(t * 1.9))
        R.rotation_euler = (.05 * math.sin(t * 1.3), .14 * math.sin(t * 1.2), -.10 + .08 * math.sin(t))
        D.snail_move(fu, t, 5)
        hands(z, HANG, ((.24, -.62, 1.50, -1.2, .1), (-.24, -.62, 1.36, -1.2, .1)), ease(seg(lt, .1, .5)))
        K.face(z, brows=lerp(.1, .8, ease(seg(lt, 1.3, 1.6))), lids=-.25, jaw=T.amp(t, "Z"), yaw=.0, pitch=.10 + .04 * math.sin(lt * 2), lean=.10 * k, blink=lt - 1.9)
        cam((lerp(-.55, -.05, ease(u)), lerp(-3.7, -3.0, ease(u)), lerp(.25, .05, u)), (lerp(-.15, .02, u), 0, .06), 33, roll=.04 - .07 * u)
        return {"depth": 8336}
    return anim


def s_lens(S, T):
    """Detective Burghi and his magnifying glass."""
    c, b = window_out(-.10)
    b.scale = (1.25,) * 3
    b.location = (-.12, -1.42, .36)
    K.world((.004, .012, .045), 1)
    R, fu = D.snailfish()
    R.scale = (.42,) * 3
    K.light("AREA", (-2.0, -4.4, 3.0), 56, (1, .93, .85), 1.2, (0, -2.6, 1.6))
    K.light("AREA", (2.2, -3.7, .8), 26, (.25, .7, 1), 1.0, (0, -2.6, 1.6))
    gd, wd = K.pbr("mg", (.95, .62, .16), .2, 1.), K.pbr("mw", (.30, .08, .03), .4, coat=.6)
    M = K.empty("mag")
    K.prim("torus", "m1", gd, M, rot=(PI / 2, 0, 0), major_radius=.215, minor_radius=.020, major_segments=72)
    K.prim("cylinder", "m2", wd, M, loc=(.21, 0, -.27), rot=(0, -.66, 0), radius=.025, depth=.28, vertices=24, bevel=.008)
    K.prim("cylinder", "m3", K.pbr("mgl", (.75, .92, 1), .02, coat=1., alpha=.14), M, rot=(PI / 2, 0, 0), radius=.205, depth=.012, vertices=64)
    # what the lens shows: one robot eye, enormous
    wh, bk = K.pbr("we", (.95, .97, 1.), .08, coat=1., emit=(.7, .95, 1), es=.12), K.pbr("wp", (.002, .003, .006), .03, coat=1.)
    big = K.prim("uv_sphere", "be", wh, M, loc=(0, .05, 0), scale=(.195, .035, .195), segments=64, ring_count=40)
    pu = K.prim("uv_sphere", "bp", bk, M, loc=(0, .012, 0), scale=(.085, .012, .095), segments=48, ring_count=24)
    gt = K.prim("uv_sphere", "bg", wh, M, loc=(.03, -.004, .04), scale=(.022, .005, .022), segments=20, ring_count=12)

    def anim(t, lt, u):
        c["key"].data.energy = 34
        k = ease(seg(lt, .0, .45))
        C.act(t, T.amp(t, "B"), look=(.6, -.1), wide=.3, brow=.0, yaw=.22, tilt=.12 * math.sin(t * 1.6), arms=(.4, 2.0), blink=9)
        e = bpy.data.objects["b_eye.1"]
        bpy.context.view_layer.update()
        p = e.matrix_world.translation
        M.location = p + Vector((.05 + .03 * math.sin(t * 1.4), -.22, lerp(-.8, .0, k) + .02 * math.sin(t * 2.3)))
        M.rotation_euler = (0, .10 * math.sin(t * 1.1), .10)
        s = .085 + .015 * T.amp(t, "B")
        x, zz = .055 + .02 * math.sin(t * 5), -.05
        pu.location, pu.scale = (x, .012, zz), (s, .012, s * 1.1)
        gt.location = (x + .035, -.002, zz + .045)
        R.location = (lerp(1.5, .72, k), -2.95, 1.42 + .03 * math.sin(t * 1.8))
        R.rotation_euler = (.0, .08 * math.sin(t * 1.5), .42 + .12 * math.sin(t))
        D.snail_move(fu, t, 5)
        cam((lerp(.95, .30, ease(u)), lerp(-4.75, -4.15, ease(u)), lerp(1.35, 1.66, u)), (.24, -2.3, 1.60), 34, roll=.05 - .08 * u)
        return {"depth": 8336}
    return anim


def s_cheek(S, T):
    """The experiment: a fish cheek against glass. Bof."""
    c = C.cabin()
    dark(c, 12)
    K.world((.002, .006, .02), 1)
    R, fu = D.snailfish()
    R.scale = (.74,) * 3
    K.light("AREA", (.3, -2.55, 2.9), 26, (1, .90, .86), .7, (0, -3.2, 1.6))
    K.light("AREA", (.9, -.9, 1.2), 10, (1, .8, .7), .6, (0, -2.6, 1.6))
    z = C.ziad((.86, -.95, 0), PI - .75)
    hits = [T.w(10) - T.w(10) + .75, T.w(10, 1) - T.w(10) + .95, T.w(10, 2) - T.w(10) + .85]

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 14
        q = max([0] + [math.exp(-2.6 * (lt - h)) for h in hits if lt > h])
        n = min([1] + [1 - ease(seg(lt, h - .28, h)) for h in hits if h - .28 < lt <= h] + [0 if lt > h and lt < h + .35 else 1 for h in hits])
        slide = sum(.10 * (1 - math.exp(-3 * (lt - h))) for h in hits if lt > h)
        R.location = (-.05 + .04 * math.sin(t), lerp(-2.44, -3.0, n), 1.74 - slide + .2 * n * .3)
        R.rotation_euler = (.0, .10 * math.sin(t * 2), PI + .55 * n + .12)
        D.snail_move(fu, t, 5, .10)
        o, r = fu
        co = np.empty(len(r) * 3, np.float32)
        o.data.vertices.foreach_get("co", co)
        co = co.reshape(-1, 3)
        lim = -.235 + .10 * (1 - q) + .02 * math.sin(q * 20) * q      # the cheek goes flat on the window
        a = np.clip(lim - co[:, 1], 0, 1)
        co[:, 1] += a * .92 * (1 - n)
        co[:, 2] += np.sign(co[:, 2]) * a * .7 * (1 - n)
        o.data.vertices.foreach_set("co", co.ravel())
        o.data.update()
        hands(z, HANG, ((.22, -.40, 1.46, -1.2, .2), (-.20, -.34, 1.18, .2, 1.8)), .9)
        K.face(z, brows=.8, lids=.2, yaw=-.1, pitch=.05)
        cam((lerp(.05, -.30, ease(u)), lerp(-.60, -1.05, ease(u)), lerp(1.55, 1.68, u)), (.05, -2.5, lerp(1.66, 1.58, u)), 24, roll=-.03 + .06 * u)
    return anim


def s_stamp(S, T):
    """A stamp the size of a suitcase. The list is finished."""
    c = C.cabin()
    dark(c, 65)
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (-.02, .05, .02), (0, 0, 0), (.95,) * 3
    K.light("AREA", (-1.0, -1.9, 2.2), 34, (1, .86, .66), .8, (0, -.6, 1.0))
    K.light("AREA", (1.3, -1.3, 1.2), 14, (.3, .7, 1), .6, (0, -.6, 1.0))
    wd = K.pbr("dw", (.42, .17, .06), .45, bump=.2, bscale=6, coat=.4)
    K.prim("cube", "dk", wd, None, loc=(0, -.80, .72), scale=(.95, .38, .04), bevel=.015, size=2)
    K.prim("cube", "dl", wd, None, loc=(0, -.80, .35), scale=(.80, .30, .35), bevel=.015, size=2)
    pp = K.pbr("pp", (.95, .86, .64), .85, bump=.1, bscale=14)
    ink, rd = K.pbr("ik", (.03, .03, .07), .5), K.pbr("rx", (.85, .02, .04), .5)
    P = K.empty("pap", (.02, -.83, .765))
    P.rotation_euler = (0, 0, .06)
    K.prim("cube", "p", pp, P, scale=(.34, .27, .003), size=2)
    # the five suspects as little drawings in a row: bubble, whale, shrimp, hen, fish. Four are crossed out already.
    X = [-.265, -.1325, 0, .1325, .265]
    dz = .006
    K.tube("s0", [(X[0] + .035 * math.cos(a), .10 + .035 * math.sin(a), dz) for a in [k * PI / 6 for k in range(13)]], .004, ink, P)
    K.tube("s1", [(X[1] - .05, .10, dz), (X[1] - .02, .125, dz), (X[1] + .025, .11, dz), (X[1] + .05, .125, dz), (X[1] + .04, .095, dz), (X[1], .078, dz), (X[1] - .05, .10, dz)], .004, ink, P)
    K.tube("s2", [(X[2] - .035, .115, dz), (X[2] - .01, .13, dz), (X[2] + .025, .115, dz), (X[2] + .03, .085, dz), (X[2] + .005, .070, dz)], .005, ink, P)
    K.tube("s3", [(X[3] - .035, .13, dz), (X[3] - .025, .09, dz), (X[3], .078, dz), (X[3] + .03, .09, dz), (X[3] + .042, .125, dz)], .005, ink, P)
    K.tube("s4", [(X[4] + .05, .10, dz), (X[4], .125, dz), (X[4] - .045, .10, dz), (X[4], .078, dz), (X[4] + .05, .10, dz), (X[4] + .06, .12, dz)], .004, ink, P)
    cr = []
    for i, x in enumerate(X):
        cr.append([K.tube("x", [(x - .045 * s, .145, dz + .004), (x, .10, dz + .004), (x + .045 * s, .055, dz + .004)], .006, rd, P) for s in (-1, 1)])
    mk = K.empty("mk", (.0, -.10, dz), P)                     # the stamp mark: a big empty circle
    K.prim("torus", "m1", rd, mk, major_radius=.105, minor_radius=.006, major_segments=64, minor_segments=8)
    K.prim("torus", "m2", rd, mk, major_radius=.088, minor_radius=.003, major_segments=64, minor_segments=8)
    for s in (-1, 1):
        K.tube("m3", [(-.05, .05 * s, 0), (.05, -.05 * s, 0)], .009, rd, mk)
    ST = K.empty("stamp")
    K.prim("cylinder", "t1", K.pbr("st1", (.75, .05, .05), .3, coat=.7), ST, loc=(0, 0, .04), radius=.13, depth=.08, vertices=64, bevel=.012)
    K.prim("cylinder", "t2", wd, ST, loc=(0, 0, .17), radius=.035, depth=.20, vertices=32, bevel=.01)
    K.prim("uv_sphere", "t3", wd, ST, loc=(0, 0, .30), scale=(.07,) * 3, segments=32, ring_count=20)
    x0 = .30
    h0 = T.w(11, 3) - T.w(11) + .42

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 65
        for i, x in enumerate(cr):
            for j, o in enumerate(x):
                o.hide_render = i == 4 and lt < x0 + .35 + .18 * j
        k = ease(seg(lt, h0 - .55, h0 - .15))
        d = seg(lt, h0 - .08, h0)
        q = max(0, lt - h0)
        up = ease(seg(q, .15, .6))
        hit = math.exp(-9 * q) * (lt > h0)
        zst = lerp(.78, 1.35, k) if d <= 0 else (lerp(1.35, .775, d * d) if q <= .15 else lerp(.775, 1.32, up))
        m = P.matrix_world @ Vector((.0, -.10, 0))
        ST.location = (lerp(.55, m.x, k) + .30 * up, lerp(-.86, m.y, k), zst)
        ST.rotation_euler = (.25 * k * (1 - d) + .3 * up, 0, 0)
        mk.scale = ((1 if q > 0 else .001),) * 3
        P.location.z = .765 + .03 * hit
        C.act(t, T.amp(t, "B"), look=(.1, -.7 + .8 * up), wide=.1 + .3 * hit, brow=lerp(.9, -.1, up), nod=.16 * (1 - up) + .12 * hit, arms=(.9, lerp(1.0, 2.6, k) if d <= 0 else lerp(1.15, 2.3, up)), blink=lt - h0)
        b.location.z = .02 + .06 * k * (1 - d) - .02 * hit
        e = ease(seg(lt, .2, h0))
        cam((lerp(.45, -.35, e) + .012 * hit * math.sin(t * 80), lerp(-1.62, -2.05, e), lerp(1.75, 1.50, e)), (.0, lerp(-.80, -.45, e), lerp(.80, 1.02, e)), 25, roll=-.05 + .08 * u + .02 * hit)
    return anim


def s_bye(S, T):
    """The fish stop at an invisible line. We go on down, alone."""
    K.world((.01, .02, .09), 1)
    K.Fog(12, 50, (.01, .02, .10), .5)
    F = []
    for i in range(3):
        R, fu = D.snailfish("sn%d" % i)
        R.scale = ((1.15, .85, .95)[i],) * 3
        F.append((R, fu, ((-1.7, .2, 2.0), (.55, 1.5, 2.6), (2.3, .4, 1.75))[i], (.5, .2, PI - .4)[i], i * 1.7))
    sub = K.submarine()
    sub.scale = (.72,) * 3
    K.head_beams(sub, 900, .40, 8)
    st = specks(170, ((-13, 13), (2, 22), (-10, 9)), 23, ((.7, .9, 1),), (.008, .026), 1.6)
    K.light("AREA", (-3, -6, 6), 720, (1, .90, .88), 2.5, (0, 0, 2))
    K.light("AREA", (4, 5, 5), 900, (.4, .6, 1), 3, (0, 0, 2))
    K.light("AREA", (0, -5, -6), 160, (.45, .2, 1), 3, (0, 0, -1))

    def anim(t, lt, u):
        for o, p, ph, v in st:
            o.location = (p.x, p.y, -10 + (p.z + 10 + .9 * lt) % 19)
        for R, fu, p, a, ph in F:
            R.location = Vector(p) + Vector((.10 * math.sin(t + ph), 0, .08 * math.sin(t * 1.7 + ph) + .25 * lt))
            R.rotation_euler = (0, .35 + .10 * math.sin(t * 1.3 + ph) if a < 2 else -.35, a + .15 * math.sin(t * .9 + ph))
            D.snail_move(fu, t + ph, 5)
        z_ = lerp(.6, -3.4, ease(u) ** 1.2)
        sub.location = (.1, -.2, z_)
        sub.rotation_euler = (.16, .05 * math.sin(t * 1.6), .25 + .3 * u)
        cam((lerp(2.6, -1.2, ease(u)), lerp(-6.8, -9.4, u), lerp(2.6, .6, u)), (.1, 0, lerp(1.3, -1.9, ease(u))), 29, roll=.05 - .09 * u)
        return {"depth": int(lerp(8336, 8900, u))}
    return anim


def s_alone(S, T):
    """No fish. Nobody. Then: tok, tok, tok."""
    c = C.cabin()
    dark(c, 16)
    z, b = pair(c, .30, -.34, zy=-.42, by=-.50, zr=.55, br=-.55)
    K.light("AREA", (0, -1.95, 2.2), 15, (.60, .78, 1), .9, (0, -.4, 1.3))
    k0 = T.k[0][0] - T.w(13) + .5

    def anim(t, lt, u):
        d = C.knock(c, t, T.k[0])
        c["key"].data.energy = 20 * (1 - .6 * min(1, max(0, d)))
        h = ease(seg(lt, k0, k0 + .12))
        c["alarm"].data.energy = 40 * h * (.7 + .3 * math.sin(t * 8))
        C.act(t, T.amp(t, "B"), look=(.5 * math.sin(t * 2.3) * (1 - h), .5 * h), wide=.25 + .7 * h, brow=-1, yaw=.25 * math.sin(t * 1.4) * (1 - h) + .3 * h, shake=.3 + .7 * h, arms=(.5 + 2.0 * h, .5 + 2.0 * h), blink=lt - 1.6)
        b.location.x = lerp(-.34, -.16, h)
        hands(z, HANG, GUARD, .35 + .65 * h)
        K.face(z, brows=.6 + .4 * h, lids=.3 + .5 * h, yaw=.30 * math.sin(t * 1.1) * (1 - h) - .4 * h, pitch=-.05, blink=lt - 2.4)
        a = lt * .20 - .60
        cam((1.75 * math.sin(a), -.35 - 1.55 * math.cos(a), lerp(1.75, 1.35, u)), (0, -.42, 1.26), 25, roll=.05 * math.sin(lt) + .02 * h * math.sin(t * 40) * math.exp(-2 * max(0, lt - k0)))
        return {"depth": 9100, "fade": ease(seg(t, T.dur - .12, T.dur))}
    return anim


TITLE = None
SOURCES = [(1, 2, "BBC News"), (4, 5, "MBARI")]


# ---------- sound ----------
def music_moves(T):
    return [("cut", 0, T.w(0) + .2), ("lift", T.w(1), T.we(2)), ("cut", T.w(4) + .5, T.w(5) - .1), ("lift", T.w(7), T.we(7)), ("cut", T.w(8) - .2, T.we(8)), ("cut", T.w(10) - .1, T.we(10)), ("cut", T.w(12) - .2, T.dur)]


def sfx(T):
    out = [("riser", .1, -10), ("boom", T.w(0) - .1, -2), ("ding", T.w(1), -10), ("thud", T.w(2) + .10, 2), ("boing", T.w(3) + .15, -8), ("boing", T.w(3) + .8, -9), ("clang", T.w(3, 3) + .05, -5),
           ("boom", T.w(4, 2) + .25, -2), ("bubble", T.w(4, 2) + .3, 3), ("clang", T.w(6, 3) + .15, -14), ("bubble", T.w(6, 3) + .2, 1), ("ding", T.w(6, 5) + .1, -8), ("bubble", T.w(7) + .5, 2), ("bubble", T.w(7) + 1.6, 2),
           ("ding", T.w(9), -9), ("thud", T.w(11, 3) + .02, 6)]
    out += [("boing", T.w(10, k) + q, -10) for k, q in ((0, .5), (1, .7), (2, .6))]
    for q in T.k[0]:
        out += [("thud", q, 7), ("clang", q, -9)]
    return out
