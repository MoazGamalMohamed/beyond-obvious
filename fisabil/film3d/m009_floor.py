"""FS-M001 «من على الباب؟», scene 9: the bottom of the world, and a knight three fingers long.

Lines: 0 B we stopped | 1 Z the bottom of the world | 2 B no waves, no light, no one | 3 Z then it cannot hide | 4 B there! shining armour | 5 Z where | 6 B look down, further down |
7 Z my hand is bigger | 8 B aluminium | 9 Z made it from mud by itself | 10 B factories made me, he made his armour, I will cry oil | 11 Z did you knock | knock | 12 B it is on our door.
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
    import sea4 as Z4
    from mathutils import Matrix, Vector, noise
    from m001_knock import GLASS, GUARD, HANG, INK, MOUTH, UP, cam, hands, live, pair
    from m005_lights import dark, eyes_glow, specks, window_out
    from m006_press import grip
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_make",)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_touch)), dict(t0=w(1) - .35, f=live(s_canyon)), dict(t0=w(2) - .3, f=live(s_beach)), dict(t0=w(3) - .35, f=live(s_search)),
            dict(t0=w(3, 5) - .35, f=live(s_shadow)), dict(t0=w(4) - .3, f=live(s_knight)), dict(t0=w(5) - .25, f=live(s_where)), dict(t0=w(6) - .3, f=live(s_lower)),
            dict(t0=w(7) - .35, f=live(s_hand)), dict(t0=w(8) - .3, f=live(s_jewel)), dict(t0=w(9) - .25, f=live(s_make)), dict(t0=w(10) - .35, f=live(s_factory)),
            dict(t0=w(10, 3) - .2, f=live(s_cry)), dict(t0=w(11) - .4, f=live(s_ask)), dict(t0=T.k[0][0] - .3, f=live(s_all))]


def s_touch(S, T):
    """After eleven kilometres of falling: a soft landing."""
    K.world((.004, .010, .035), 1)
    K.Fog(12, 46, (.010, .022, .06), .6)
    Z4.ooze(flat=2.5)
    sub = K.submarine()
    K.head_beams(sub, 1700, .5, 10)
    P = Z4.puffs(95, 2)
    st = specks(110, ((-10, 10), (-6, 14), (0, 7)), 41, ((.9, .95, 1),), (.006, .018), 1.4)
    K.light("AREA", (-6, -7, 7), 620, (.62, .75, 1), 3, (0, 0, 1))
    K.light("AREA", (6, 6, 4), 700, (.25, .45, 1), 4, (0, 0, 1))
    h0 = .95

    def anim(t, lt, u):
        for o, p, ph, v in st:
            o.location = p + Vector((.1 * math.sin(t * v + ph), 0, .1 * math.cos(t * v + ph)))
        q = max(0, lt - h0)
        sub.location = (0, 0, 1.36 + 3.4 * (1 - ease(seg(lt, -.4, h0))) - .07 * math.exp(-3 * q) * math.sin(q * 11) * (q > 0))
        sub.rotation_euler = (.05 * math.exp(-2.5 * q) * math.cos(q * 8), .02 * math.sin(t), -.62)
        Z4.puff_move(P, (0, 0, -.12), q, 2.2, .22)
        a = lerp(-.95, -.35, ease(u))
        cam((8.0 * math.sin(a), -8.0 * math.cos(a), lerp(.85, 1.5, u)), (0, 0, lerp(1.5, 1.15, u)), 31, roll=.05 - .07 * u)
        return {"depth": 10935}
    return anim


def s_canyon(S, T):
    """How deep is that? The camera goes up and up, and the lamp of the submarine is a grain of light."""
    K.world((.008, .02, .08), 1)
    K.Fog(30, 150, (.012, .03, .12), .75)
    rock = K.pbr("rk", (.16, .15, .22), .9, bump=.8, bscale=3, col2=(.24, .19, .24), cscale=.6)

    def h(x, y):
        c = 2.2 * math.sin(y * .10) + 1.0 * math.sin(y * .23 + 1)
        d = abs(x - c)
        w = max(0, d - 1.6)
        return 26 * (1 - math.exp(-w / 7.5)) + (1.3 * K.ridge(x * .16, y * .16, 3.) + .35 * K.fbm(x * .6, y * .6, 1.)) * min(1, w / 3)
    K.terrain("cn", rock, (90, 130), 420, h)
    oz = K.pbr("oz", (.55, .46, .34), .95)
    sub = K.submarine()
    sub.scale = (.42,) * 3
    sub.location, sub.rotation_euler = (h and (2.2 * math.sin(0) + math.sin(1)), 0, .75), (0, 0, -.7)
    K.head_beams(sub, 1500, .7, 9)
    K.light("POINT", (.2, -1.2, 2.2), 900, (1, .80, .50), .4)
    K.light("SUN", (-6, -4, 9), 2.6, (.35, .55, 1), .2, (0, 0, 0))
    st = specks(150, ((-14, 14), (-24, 14), (2, 34)), 43, ((.8, .9, 1),), (.012, .035), 1.2)

    def anim(t, lt, u):
        for o, p, ph, v in st:
            o.location = p + Vector((.1 * math.sin(t * v + ph), 0, .1 * math.cos(t * v + ph)))
        e = ease(u)
        z = lerp(3.4, 27, e ** 1.5)
        cam((lerp(-2.5, 4.5, e), lerp(-7.5, -17, e), z), (.85, lerp(0, 4, e), lerp(1.0, 5, e)), 27, roll=lerp(-.10, .12, u))
        return {"depth": 10935}
    return anim


def s_beach(S, T):
    """Burghi came for a holiday."""
    K.world((.01, .03, .10), 1)
    K.Fog(9, 34, (.012, .035, .12), .6)
    Z4.ooze(flat=2.0, seed=7.)
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (.05, .12, .20), (-.52, 0, -.12), (.95,) * 3
    wd = K.pbr("wd", (.55, .28, .10), .5, bump=.2, bscale=9)
    c1, c2 = K.pbr("s1", (.95, .12, .08), .85), K.pbr("s2", (.97, .93, .84), .85)
    G = K.empty("chair", (.05, .35, 0))
    G.rotation_euler = (0, 0, -.12)
    for s in (-1, 1):
        K.tube("ch", [(s * .42, -.62, .06), (s * .42, .55, .95)], .025, wd, G)
        K.tube("ch", [(s * .42, .35, .02), (s * .42, -.25, .62)], .025, wd, G)
    for k in range(8):                                        # striped canvas
        x0, x1 = -.40 + .1 * k, -.30 + .1 * k
        v = []
        for i in range(17):
            q = i / 16
            y, z = lerp(-.58, .53, q), lerp(.12, .93, q) - .20 * math.sin(PI * q)
            v += [(x0, y, z), (x1, y, z)]
        K.mesh("cv", v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(16)], (c1, c2)[k % 2], G)
    U = K.empty("um", (.95, .45, 0))
    U.rotation_euler = (.0, -.16, 0)
    K.prim("cylinder", "u1", wd, U, loc=(0, 0, 1.05), radius=.028, depth=2.1, vertices=20)
    for k in range(12):
        a0, a1 = 2 * PI * k / 12, 2 * PI * (k + 1) / 12
        v, f = [], []
        for j in range(9):
            r = 1.15 * j / 8
            for i in range(5):
                a = lerp(a0, a1, i / 4)
                v.append((r * math.cos(a), r * math.sin(a), 2.15 - .42 * (j / 8) ** 1.7 - .05 * math.sin(PI * i / 4) * j / 8))
        f = [(j * 5 + i, j * 5 + i + 1, (j + 1) * 5 + i + 1, (j + 1) * 5 + i) for j in range(8) for i in range(4)]
        K.mesh("up", v, f, (K.pbr("p1", (1, .62, .04), .8), K.pbr("p2", (.05, .50, .58), .8))[k % 2], U)
    SB = K.empty("board", (-1.05, .62, .0))                   # a surfboard, for no waves at all
    SB.rotation_euler = (-.10, .14, .2)
    n = 40
    prof = [(.27 * math.sin(PI * min(1, .02 + .96 * j / n)) ** .62, 2.0 * j / n) for j in range(n + 1)]
    rr = [[(w * math.cos(2 * PI * i / 24), .035 * math.sin(2 * PI * i / 24), z) for i in range(24)] for w, z in prof]
    sea.loft("sb", rr, K.pbr("sb", (.98, .38, .30), .15, coat=1.), SB)
    K.prim("cube", "sc", c2, SB, loc=(0, -.036, 1.0), scale=(.03, .004, .92), size=2).modifiers.clear()
    ball = K.prim("uv_sphere", "bb", c2, None, loc=(-.55, -.75, .22), scale=(.22,) * 3, segments=48, ring_count=32)
    H = bpy.data.objects["b_head"]                            # sunglasses
    blk = K.pbr("gls", (.01, .01, .015), .05, coat=1.)
    SG = K.empty("sg", (0, -.30, .27), H)
    for s in (-1, 1):
        K.prim("cylinder", "g1", blk, SG, loc=(s * .125, 0, 0), rot=(PI / 2, 0, 0), radius=.118, depth=.03, vertices=40, bevel=.01)
    K.prim("cube", "g2", blk, SG, loc=(0, 0, .05), scale=(.05, .012, .016), size=2)
    mug = K.empty("mug")
    K.prim("cylinder", "m1", K.pbr("mg", (.2, .9, .55), .1, coat=1., alpha=.8), mug, radius=.055, depth=.15, vertices=32, bevel=.01)
    K.tube("m2", [(0, 0, .05), (.02, 0, .15), (.06, 0, .20)], .007, c1, mug)
    K.light("AREA", (-2.6, -3.8, 3.8), 190, (1, .93, .82), 1.2, (0, 0, .8))
    K.light("AREA", (4, 2.5, 3), 230, (.3, .55, 1), 2, (0, 0, .8))
    st = specks(90, ((-9, 9), (1, 14), (0, 6)), 47, ((.8, .9, 1),), (.006, .018), 1.2)
    b0 = T.w(2, 4) - T.w(2) + .3

    def anim(t, lt, u):
        for o, p, ph, v in st:
            o.location = p + Vector((.1 * math.sin(t * v + ph), 0, .1 * math.cos(t * v + ph)))
        up = ease(seg(lt, b0, b0 + .25))                      # he lifts the sunglasses: nobody
        C.act(t, T.amp(t, "B"), look=(.6 * math.sin(t * 2.6), .1), wide=.3 * up, brow=-.6 * up, yaw=.45 * math.sin(lt * 1.9), nod=.42, tilt=.06, arms=(.5, 1.5), blink=lt - b0 - .8)
        SG.location = (0, lerp(-.30, -.24, up), lerp(.27, .43, up))
        SG.rotation_euler = (lerp(0, -.6, up), 0, 0)
        mug.location = grip(.13) + Vector((0, 0, .04))
        ball.location.z = .22 + .5 * abs(math.sin(t * 2.4)) * math.exp(-.4 * lt)
        cam((lerp(-1.7, 1.1, ease(u)), lerp(-4.6, -3.9, u), lerp(.65, 1.15, u)), (0, .1, lerp(1.0, .90, u)), 28, roll=.05 - .08 * u)
        return {"depth": 10935}
    return anim


def s_search(S, T):
    """Two lamps sweep over an empty plain. There is nothing here to hide behind."""
    K.world((.003, .008, .03), 1)
    K.Fog(16, 60, (.006, .014, .045), .6)
    Z4.ooze(seed=11., n=260, size=(90, 90))
    sub = K.submarine()
    sub.scale = (.55,) * 3
    bm = K.head_beams(sub, 2600, .9, 12)
    K.light("AREA", (-9, -8, 10), 520, (.35, .5, 1), 5, (0, 0, 0))
    K.light("POINT", (0, 0, 2.6), 40, (1, .7, .4), .2, None, sub)
    st = specks(140, ((-14, 14), (-8, 18), (.2, 8)), 53, ((.8, .9, 1),), (.008, .024), 1.3)

    def anim(t, lt, u):
        for o, p, ph, v in st:
            o.location = p + Vector((.1 * math.sin(t * v + ph), 0, .1 * math.cos(t * v + ph)))
        sub.location = (0, 0, 1.15 + .05 * math.sin(t * 2))
        sub.rotation_euler = (.10, .03 * math.sin(t * 1.5), lerp(-1.9, 1.3, ease(u)) + .12 * math.sin(t * 5))
        a = lerp(.5, -.2, u)
        cam((9.5 * math.sin(a), -9.5 * math.cos(a), lerp(6.2, 3.4, ease(u))), (0, 0, .7), 27, roll=.06 * math.sin(lt * 1.1))
        return {"depth": 10935}
    return anim


def s_shadow(S, T):
    """Got it! And the lamp throws a shadow as tall as a house on the slope."""
    K.world((.003, .006, .02), 1)
    m = K.pbr("sl", (.70, .58, .40), .95, bump=.4, bscale=5, col2=(.60, .48, .32), cscale=.8)
    K.terrain("sl", m, (34, 24), 200, lambda x, y: .12 * K.fbm(x * .4, y * .4, 5.) + 9.5 * ease(seg(y, 1.4, 8.5)))
    M = Z4.knight()
    M["root"].scale = (.34,) * 3
    M["root"].rotation_euler = (0, 0, .5)
    M["root"].location = (.15, -2.6, .02)
    K.light("SPOT", (.30, -3.72, .06), 1500, (1, .88, .64), .03, (.13, -2.6, .42), None, 88, .5)
    K.light("AREA", (-5, -5, 7), 60, (.3, .5, 1), 3, (0, 0, 1))
    st = specks(70, ((-6, 6), (-3, 3), (.2, 6)), 59, ((1, .95, .85),), (.004, .012), 1.0)

    def anim(t, lt, u):
        for o, p, ph, v in st:
            o.location = p + Vector((.1 * math.sin(t * v + ph), 0, .1 * math.cos(t * v + ph)))
        Z4.knight_move(M, t, 0, ease(seg(lt, .1, .5)), (.0, .2), 0, .2)
        M["root"].rotation_euler = (0, 0, .35 + .25 * math.sin(t * 2.2))
        cam((lerp(-3.8, -1.8, ease(u)), lerp(-9.5, -8.2, u), lerp(1.0, 1.9, u)), (lerp(.2, .1, u), 0, lerp(1.6, 2.4, u)), 26, roll=-.07 + .09 * u)
        return {"depth": 10935}
    return anim


def s_knight(S, T):
    """The criminal, seen as Burghi sees him: a giant in shining armour. The camera kneels."""
    K.world((.02, .015, .06), 1)
    K.Fog(8, 34, (.07, .03, .09), .6)
    Z4.ooze((.60, .44, .34), (.46, .32, .28), seed=3.)
    peb = K.pbr("pb", (.10, .08, .10), .6, bump=.6, bscale=4)
    K.prim("ico_sphere", "pb", peb, None, loc=(0, .1, -.28), scale=(1.25, .85, .62), subdivisions=5)
    M = Z4.knight()
    P = Z4.puffs(34, 4, (.95, .62, .50))
    K.light("AREA", (-3.4, -3.6, 3.6), 260, (1, .93, .86), 1.0, (0, 0, .9))
    K.light("AREA", (3.6, 3.4, 2.8), 720, (1, .38, .30), 1.6, (0, 0, .9))
    K.light("AREA", (-4, 3.5, 2.2), 520, (.25, .45, 1), 1.6, (0, 0, .9))
    st = specks(120, ((-6, 6), (-2, 9), (0, 5)), 61, ((1, .8, .7), (.7, .85, 1)), (.006, .020), 1.8)
    g0 = T.w(4, 3) - T.w(4) + .3

    def anim(t, lt, u):
        for o, p, ph, v in st:
            o.location = p + Vector((.15 * math.sin(t * v + ph), 0, .15 * math.cos(t * v + ph) + .1 * lt))
        br = ease(seg(lt, .15, .7))
        Z4.knight_move(M, t, .2 * (1 - br), br, (.0, -.4), 0, 0, lt - 1.4)
        M["root"].location, M["root"].rotation_euler = (.10, 0, .30), (0, 0, lerp(.9, .35, br))
        Z4.puff_move(P, (.3, 4.4, 0), .4 + lt * .5, 2.6, .9)
        k = ease(seg(lt, g0 - .1, g0 + .4))
        cam((lerp(-2.6, -.6, ease(u)), lerp(-3.6, -4.1, u), lerp(.22, .55, u)), (lerp(-.35, -.05, u), 0, lerp(1.05, 1.0, u)), lerp(29, 33, k), roll=lerp(-.11, .05, u))
        return {"depth": 10935}
    return anim


def s_where(S, T):
    """Ziad with binoculars, looking far out, where nothing is."""
    c, b = window_out(-.46)
    b.scale = (.95,) * 3
    z = C.ziad((.40, -1.22, 0), .10)
    K.world((.003, .008, .03), 1)
    K.light("AREA", (-2.2, -4.6, 3.4), 60, (1, .92, .82), 1.4, (0, -2.4, 1.6))
    K.light("AREA", (2.5, -3.9, .8), 30, (.3, .65, 1), 1.4, (0, -2.4, 1.6))
    K.light("AREA", (.1, -1.9, 2.5), 9, (1, .8, .6), .5, (.1, -1.2, 1.5))
    blk, gl, br = K.pbr("bk", (.02, .025, .03), .35, coat=.5), K.pbr("bg", (.10, .30, .60), .03, coat=1.), K.pbr("bb", (.95, .60, .18), .2, 1.)
    B = K.empty("bin")
    for s in (-1, 1):
        K.prim("cylinder", "b1", blk, B, loc=(s * .050, 0, 0), rot=(PI / 2, 0, 0), radius=.040, depth=.13, vertices=40, bevel=.008)
        K.prim("cylinder", "b2", blk, B, loc=(s * .055, -.10, 0), rot=(PI / 2, 0, 0), radius=.055, depth=.08, vertices=40, bevel=.008)
        K.prim("torus", "b3", br, B, loc=(s * .055, -.14, 0), rot=(PI / 2, 0, 0), major_radius=.052, minor_radius=.006, major_segments=40)
        K.prim("cylinder", "b4", gl, B, loc=(s * .055, -.138, 0), rot=(PI / 2, 0, 0), radius=.048, depth=.006, vertices=40)
    K.prim("cylinder", "b5", br, B, loc=(0, -.02, .02), rot=(PI / 2, 0, 0), radius=.014, depth=.09, vertices=20)

    def anim(t, lt, u):
        c["key"].data.energy = 30
        yw = .55 * math.sin(lt * 2.2 - .6)
        hands(z, ((.13, -.30, 1.60, -.7, .9), (-.13, -.30, 1.60, -.7, .9)))
        K.face(z, brows=.5, lids=.2, jaw=T.amp(t, "Z"), yaw=yw, pitch=.0)
        B.location = (.40 + .20 * math.sin(yw + .10), -1.22 - .20 * math.cos(yw) - .02, 1.60)
        B.rotation_euler = (0, 0, yw + .10)
        C.act(t, 0, look=(.3, -.9), wide=.35, brow=-.5, yaw=.12, nod=.12, arms=(.4, 1.0 + .25 * math.sin(t * 9)), blink=lt - 1.0)
        cam((lerp(1.1, -.3, ease(u)), lerp(-4.9, -4.5, u), lerp(1.45, 1.75, u)), (.0, -2.0, 1.56), 33, roll=.05 - .08 * u)
        return {"depth": 10935}
    return anim


def s_lower(S, T):
    """Down. No, further down. The camera slides from the window past the steel to the ground."""
    c, b = window_out(-.40)
    b.scale = (.95,) * 3
    b.location.z = .30
    z = C.ziad((.42, -1.22, 0), .10)
    K.world((.003, .008, .03), 1)
    fl = K.pbr("ooz", (.62, .50, .34), .95, bump=.5, bscale=9, col2=(.50, .38, .26), cscale=1.5)
    G = -3.4
    K.terrain("fl", fl, (24, 16), 220, lambda x, y: G + .10 * K.fbm(x * .5, y * .5, 2.) + .02 * K.fbm(x * 3, y * 3, 2.)).location = (0, -5.5, 0)
    stl = K.pbr("sk", (.5, .52, .55), .25, 1.)
    for s in (-1, 1):
        K.prim("cylinder", "sk", stl, None, loc=(s * 1.55, -2.6, -3.15), rot=(PI / 2, 0, 0), radius=.16, depth=5, vertices=40, bevel=.06)
        K.prim("cylinder", "sg", stl, None, loc=(s * 1.5, -2.5, -2.1), radius=.08, depth=2.1, vertices=24)
    M = Z4.knight()
    M["root"].scale = (.13,) * 3
    M["root"].location, M["root"].rotation_euler = (.12, -3.55, G + .02), (0, 0, .7)
    K.light("AREA", (-2.2, -4.8, 3.4), 60, (1, .92, .82), 1.4, (0, -2.4, 1.6))
    K.light("AREA", (2.5, -4.1, .8), 34, (.3, .65, 1), 1.4, (0, -2.4, 1.0))
    K.light("SPOT", (-1.2, -5.2, -1.4), 170, (1, .90, .72), .06, (.12, -3.5, G), None, 40, .7)
    K.light("AREA", (.8, -2.9, -2.2), 16, (.4, .6, 1), .5, (.1, -3.5, G))
    a2 = T.w(6, 3) - T.w(6) + .3

    def anim(t, lt, u):
        c["key"].data.energy = 30
        k1 = ease(seg(lt, .7, 1.4))
        k2 = ease(seg(lt, a2, a2 + 1.0))
        hands(z, HANG, ((.24, -.36, 1.44, -1.2, .1), (-.24, -.36, 1.44, -1.2, .1)), k1)
        K.face(z, brows=.7, lids=.2 * k1, yaw=-.1, pitch=.12 + .32 * k1, lean=.14 * k1, blink=lt - .6)
        C.act(t, T.amp(t, "B"), look=(.4, -1), wide=.3, brow=-.4, yaw=.15, nod=.18, arms=(.4, 1.1 + .25 * math.sin(t * 10)), blink=lt - 1.9)
        Z4.knight_move(M, t, .0, 0, (.3, .9), 0, .4, lt - 3.2)
        M["ant"][0][0].rotation_euler = (.6 * math.sin(t * 9), .2, 0)
        tz = lerp(lerp(1.50, -1.0, k1), G + .12, k2)
        cz = lerp(lerp(1.60, -.60, k1), G + .32, k2)
        cy = lerp(lerp(-4.7, -5.2, k1), -4.75, k2)
        cam((lerp(.5, -.25, ease(u)), cy, cz), (.10, lerp(-2.0, -3.5, max(k1 * .5, k2)), tz), lerp(32, 40, k2), roll=.05 * math.sin(lt * 1.3))
        return {"depth": 10935}
    return anim


def s_hand(S, T):
    """Ziad's hand on the glass. On the other side, in the middle of his palm, the terror of the deep."""
    c, b = window_out(-.62)
    b.scale = (.85,) * 3
    z = C.ziad((.22, -1.30, 0), .05)
    K.world((.003, .008, .03), 1)
    M = Z4.knight()
    M["root"].scale = (.062,) * 3
    K.light("AREA", (-1.4, -3.9, 2.8), 26, (1, .94, .86), .8, (0, -2.4, 1.6))
    K.light("AREA", (1.6, -3.4, 1.0), 13, (.3, .65, 1), .7, (0, -2.4, 1.6))
    K.light("AREA", (.1, -1.8, 2.5), 8, (1, .8, .6), .5, (.1, -1.2, 1.5))

    def anim(t, lt, u):
        c["key"].data.energy = 34
        k = ease(seg(lt, .0, .35))
        hands(z, HANG, ((.30, -.16, .98, 1.3, 0.), (-.13, -.62, 1.50, -1.45, .05)), k)
        K.face(z, brows=.9, lids=.35, jaw=T.amp(t, "Z"), yaw=-.12, pitch=.05, lean=.10, blink=lt - 1.2)
        C.act(t, 0, look=(.9, .1), wide=.4, brow=-.6, yaw=.45, arms=(.4, .4), blink=lt - 1.8)
        M["root"].location = (.095 + .012 * math.sin(t * 2), -2.26, 1.575 + .006 * math.sin(t * 5))
        M["root"].rotation_euler = (.0, .25 + .08 * math.sin(t * 2.4), .35 + .2 * math.sin(t * 1.4))
        Z4.knight_move(M, t, .5, .5, (.0, .0), 0, .2, lt - 1.0)
        cam((lerp(.75, .05, ease(u)), lerp(-4.0, -3.35, ease(u)), lerp(1.45, 1.62, u)), (.10, -2.1, 1.60), 34, roll=.05 - .07 * u)
        return {"depth": 10935}
    return anim


def s_jewel(S, T):
    """A turning table, a sparkle on every plate: aluminium."""
    K.world((.03, .01, .05), 1)
    vel = K.pbr("vel", (.16, .01, .12), .85, sss=.2, bump=.1, bscale=40)
    TT = K.empty("tt")
    K.prim("cylinder", "t1", vel, TT, loc=(0, 0, -.10), radius=1.45, depth=.20, vertices=96, bevel=.05)
    K.prim("torus", "t2", K.pbr("gd", (1, .68, .22), .15, 1.), TT, loc=(0, 0, -.02), major_radius=1.46, minor_radius=.045, major_segments=96)
    M = Z4.knight()
    M["root"].parent = TT
    M["root"].location = (.05, 0, 0)
    for i in range(3):
        K.light("SPOT", ((-3.5, 0, 3.5)[i], (-3, -4.4, -2.4)[i], 5), (420, 300, 420)[i], ((1, .85, .7), (1, 1, 1), (.65, .8, 1))[i], .06, (0, 0, .7), None, 34, .6)
    K.light("AREA", (-2.5, -5, 3), 170, (1, .95, .90), 3.2, (0, 0, .6))
    K.light("AREA", (3.4, -3.6, 1.2), 90, (.7, .85, 1), 2.4, (0, 0, .6))
    K.light("AREA", (0, 4, 2.6), 420, (1, .30, .60), 2.2, (0, 0, .7))
    sp = K.pbr("spk", (1, 1, 1), .3, emit=(1, .97, .9), es=9)
    rnd = random.Random(3)
    ST = []
    for i in range(16):                                       # four-pointed glints
        E = K.empty("sp")
        for r in (0, PI / 2):
            K.prim("uv_sphere", "s", sp, E, rot=(0, r, 0), scale=(.012, .012, .13), segments=12, ring_count=10)
        ST.append((E, rnd.uniform(-.65, .75), rnd.uniform(.55, 1.05), rnd.uniform(0, 2.4), rnd.uniform(.6, 1.3)))
    cur = K.pbr("cur", (.22, .01, .10), .8)
    n = 200
    v = []
    for i in range(n + 1):
        x = -9 + 18 * i / n
        v += [(x, 4.6 + .28 * math.sin(x * 5) + .1 * math.sin(x * 11), -1), (x, 4.6 + .28 * math.sin(x * 5) + .1 * math.sin(x * 11), 7)]
    K.mesh("cur", v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)], cur)

    def anim(t, lt, u):
        TT.rotation_euler = (0, 0, .9 * lt - .4)
        Z4.knight_move(M, t, 0, .8, (0, .1), 0, 0, lt - 1.3)
        for E, x, z_, ph, s in ST:
            q = ((lt * 1.1 + ph) % 2.4) / .5
            k = math.sin(PI * q) if q < 1 else 0
            E.scale = (max(.001, s * k),) * 3
            E.location = (x, -.50, z_)
            E.rotation_euler = (0, .6 * q, 0)
        cam((lerp(-1.2, .9, ease(u)), lerp(-4.7, -3.7, u), lerp(1.7, 1.0, u)), (0, 0, lerp(.62, .72, u)), 32, roll=.05 - .09 * u)
    return anim


def s_make(S, T):
    """The secret workshop: a mouthful of mud goes in, and metal comes out, plate by plate."""
    K.world((.04, .02, .02), 1)
    K.Fog(6, 26, (.10, .05, .03), .6)
    Z4.ooze((.52, .34, .20), (.38, .24, .15), seed=9.)
    M = Z4.knight()
    mud = K.pbr("mud", (.30, .17, .08), .7, bump=.5, bscale=12)
    base = []                                                 # soft pink body under the armour
    soft = K.pbr("soft", (1., .46, .36), .35, coat=.5, sss=.4)
    fly = []
    for j, (E, a) in enumerate(M["segs"]):
        for o in list(E.children):
            fly.append((o, j, o.scale.copy(), o.location.copy()))
        q = j / 10
        h = .34 * math.sin(PI * min(1, .30 + .62 * q)) ** .8 * (1 - .28 * q)
        K.prim("uv_sphere", "so", soft, E, scale=(.16, h * .66, h * .92), segments=32, ring_count=20)
    rnd = random.Random(6)
    cl = [(K.prim("ico_sphere", "cl", mud, None, subdivisions=2), rnd.uniform(0, 1), rnd.uniform(-.5, .5), rnd.uniform(.03, .10), rnd.uniform(-.4, .4)) for _ in range(60)]
    glow = K.light("POINT", (0, -.1, .75), 0, (1, .55, .2), .25)
    K.light("AREA", (-3.2, -3.8, 3.4), 210, (1, .88, .72), 1.2, (0, 0, .7))
    K.light("AREA", (3.4, 3.0, 2.4), 420, (1, .45, .20), 1.6, (0, 0, .7))
    K.light("AREA", (3, -3, 1), 90, (.5, .7, 1), 1.2, (0, 0, .7))
    t1 = .55
    dt = .075

    def anim(t, lt, u):
        Z4.knight_move(M, t, .25, 0, (.1, -.3), 0, .2, 9)
        M["root"].rotation_euler = (0, 0, .30)
        for o, ph, y, r, z_ in cl:                             # mud streams up into the mouth
            q = (lt * 1.5 + ph) % 1
            o.hide_render = lt > 1.35
            o.location = (lerp(-2.1, -.98, ease(q)), lerp(y * 1.3 - .3, -.27, q), lerp(.02, .62, q ** .7) + .35 * math.sin(PI * q) + .1 * z_ * (1 - q))
            o.scale = (r * (1 - .6 * q),) * 3
        for o, j, sc, loc in fly:                              # and the plates close from head to tail
            q = seg(lt, t1 + j * dt, t1 + j * dt + .22)
            k = ease(q)
            o.hide_render = q <= 0
            o.scale = tuple(v * lerp(1.75, 1., k) for v in sc)
            o.location = loc + Vector((0, 0, .25 * (1 - k)))
        x = seg(lt, t1, t1 + 11 * dt)
        glow.location = (lerp(-.6, .7, x), -.55, .8)
        glow.data.energy = 26 * math.sin(PI * x) if 0 < x < 1 else 0
        cam((lerp(-1.7, .5, ease(u)), lerp(-4.0, -4.3, u), lerp(.75, 1.25, u)), (lerp(-.55, 0, u), 0, .66), 31, roll=-.06 + .10 * u)
        return {"depth": 10935}
    return anim


def s_factory(S, T):
    """Burghi's birth: a conveyor belt, six welding arms and forty brothers."""
    K.world((.30, .22, .30), .25)
    K.Fog(8, 30, (.22, .14, .16), .5)
    dk, yl = K.pbr("dk", (.03, .035, .045), .5), K.pbr("yl", (1, .60, .03), .35, coat=.5)
    K.prim("cube", "fl", K.pbr("fl", (.12, .13, .17), .35, coat=.4), None, loc=(0, 5, -.62), scale=(20, 14, .05), size=2)
    K.prim("cube", "bt", dk, None, loc=(0, 0, -.10), scale=(16, .62, .08), bevel=.03, size=2)
    for s in (-1, 1):
        K.prim("cube", "rl", yl, None, loc=(0, s * .66, -.06), scale=(16, .05, .12), bevel=.02, size=2)
    st = [K.prim("cube", "sp", K.pbr("sp", (.16, .17, .20), .6), None, scale=(.02, .60, .006), size=2) for _ in range(34)]
    b = C.robot()
    kids = [o for o in b.children_recursive if o.type in ("MESH", "CURVE")]
    C.act(0, 0, look=(0, .1), brow=-.2, arms=(.2, .2))
    bpy.context.view_layer.update()
    clones = []
    for i in range(1, 9):                                     # brothers share the meshes, so they cost nothing
        E = K.empty("cl%d" % i)
        for o in kids:
            c = o.copy()
            bpy.context.scene.collection.objects.link(c)
            c.parent = E
            c.matrix_parent_inverse = Matrix()
            c.matrix_basis = b.matrix_world.inverted() @ o.matrix_world
        clones.append(E)
    ar = []
    for i in range(4):
        M = Z4.arm("fa%d" % i, .85)
        M["root"].location = (-3.3 + 2.2 * i, 1.35, 2.7)
        M["root"].rotation_euler = (0, 0, -PI / 2)
        sp = K.light("POINT", (0, 0, 0), 0, (.6, .8, 1), .03)
        ar.append((M, sp))
        K.prim("cylinder", "po", dk, None, loc=(-3.3 + 2.2 * i, 1.5, 1.0), radius=.13, depth=3.4, vertices=32, bevel=.02)
    rnd = random.Random(2)
    sm = K.pbr("spk", (1, .8, .4), .3, emit=(1, .65, .2), es=12)
    sk = [(K.prim("ico_sphere", "sk", sm, None, scale=(.012,) * 3, subdivisions=1), i % 4, rnd.uniform(0, 1), rnd.uniform(-1, 1), rnd.uniform(-1, .3), rnd.uniform(.5, 1.6)) for i in range(72)]
    K.light("AREA", (-3, -4.5, 4.5), 420, (1, .88, .70), 2, (0, 0, .7))
    K.light("AREA", (5, 3.5, 4), 460, (.35, .55, 1), 3, (0, 0, .7))
    K.light("AREA", (-6, 4, 2), 260, (1, .35, .20), 2.5, (0, 0, .7))
    for i in range(9):
        K.prim("cylinder", "lp", K.pbr("lp", (1, .9, .7), .3, emit=(1, .75, .4), es=5), None, loc=(-8 + 2 * i, 6, 4.2), radius=.28, depth=.05, vertices=32)

    def anim(t, lt, u):
        x = 1.5 * lt
        for i, o in enumerate(st):
            o.location = ((i * .6 + x) % 20.4 - 10.2, 0, -.015)
        b.location, b.rotation_euler = (x - 1.6, 0, 0), (0, 0, .15)
        C.act(t, T.amp(t, "B"), look=(0, .2), wide=.2, brow=-.3, yaw=.1 * math.sin(t * 3), arms=(.3, .3 + 2.0 * ease(seg(lt, .4, .7))), blink=lt - .9)
        for i, E in enumerate(clones):
            E.location = (x - 1.6 + (i - 3.5 + (.5 if i >= 4 else -.5)) * 1.45, 0, 0)
            E.rotation_euler = (0, .02 * math.sin(t * 8 + i), 0)
        for i, (M, sp) in enumerate(ar):
            q = math.sin(t * 5 + i * 1.6)
            Z4.arm_pose(M, (.35 + .15 * q, 1.0 - .3 * q, .55 + .2 * q), t * 3 + i, .3 + .3 * q)
            p = Z4.tip(M)
            on = q > .1
            sp.location, sp.data.energy = p + Vector((0, -.1, 0)), 55 * on * (.5 + .5 * math.sin(t * 90 + i))
            for o, j, ph, vx, vz, v in sk:
                if j == i:
                    g = (t * 2.2 + ph) % 1
                    o.hide_render = not on
                    o.location = p + Vector((vx * v * g * .6, -.5 * g * v, vz * g * .5 - 1.3 * g * g))
        cam((lerp(-3.4, .6, ease(u)), lerp(-4.4, -3.6, u), lerp(1.9, 1.25, u)), (x - 1.6 + lerp(1.0, .1, u), 0, .85), 27, roll=.05 - .08 * u)
    return anim


def s_cry(S, T):
    """And then he weeps, in oil."""
    c = C.cabin()
    dark(c, 55)
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (0, -.35, .02), (0, 0, .10), (1.,) * 3
    z = C.ziad((.80, .05, 0), -.65)
    K.light("AREA", (-.9, -1.9, 2.2), 30, (1, .86, .66), .8, (0, -.4, 1.2))
    K.light("AREA", (1.2, -1.4, 1.0), 14, (.35, .6, 1), .6, (0, -.4, 1.2))
    H = bpy.data.objects["b_head"]
    oil = K.pbr("oil", (.012, .008, .004), .04, coat=1.)
    dr = []
    for s in (-1, 1):
        for k in range(5):
            dr.append((K.prim("uv_sphere", "oi", oil, H, segments=20, ring_count=14), s, k))
    st = [K.tube("os", [(0, 0, 0)] * 4, .012, oil, H, (1.5, 1, 1, .5)) for _ in (0, 1)]
    hk = K.prim("uv_sphere", "hk", K.pbr("hk", (.95, .92, .85), .9, bump=.4, bscale=14), None, scale=(.10, .05, .09), segments=32, ring_count=20)
    c0 = T.w(10, 8) - T.w(10, 3) - .1

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 55
        k = ease(seg(lt, c0 - 1.6, c0))
        w = ease(seg(lt, c0 + .5, c0 + .9))
        C.act(t, T.amp(t, "B"), look=(0, lerp(.1, .5, k)), wide=.6 * k, brow=-1, tilt=.10 * math.sin(t * 2.2), nod=-.06 * k, shake=.35 * w, arms=(.4, lerp(.4, 2.5, w)), blink=lt - 1.0)
        for (o, s, j) in dr:
            q = (lt - c0 + .6 - j * .42) / 1.1
            o.hide_render = not 0 < q
            q = max(0, q) % 1.6
            zz = .17 - .45 * q * q - .06 * q
            y = -.27 * math.sqrt(max(.05, 1 - ((zz - .22) / .27) ** 2)) - .015
            o.location = (s * (.13 + .02 * q), y, zz)
            r = .020 * min(1, q * 5 + .2)
            o.scale = (r, r, r * 1.5)
        for q_, s in zip(st, (-1, 1)):
            q_.hide_render = k < .2
            L = .17 * k
            for p, i in zip(q_.data.splines[0].bezier_points, range(4)):
                zz = .175 - L * i / 3
                p.co = (s * (.13 + .012 * i / 3), -.27 * math.sqrt(max(.05, 1 - ((zz - .22) / .27) ** 2)) - .012, zz)
        hk.location = grip(.13)
        hk.hide_render = w <= 0
        hands(z, HANG, ((.24, -.52, 1.16, .2, .8), (-.30, -.16, .98, 1.3, 0.)), w)
        K.face(z, brows=.6, lids=.0, yaw=-.30, pitch=.16, blink=lt - 2.0)
        cam((lerp(-.65, .20, ease(u)), lerp(-2.05, -1.55, ease(u)), lerp(1.30, 1.22, u)), (.02, -.45, lerp(1.18, 1.20, u)), 28, roll=.05 - .08 * u)
    return anim


def s_ask(S, T):
    """The interrogation. The witness shakes his head."""
    K.world((.005, .010, .04), 1)
    K.Fog(7, 28, (.012, .02, .07), .6)
    Z4.ooze(seed=13.)
    M = Z4.knight()
    M["root"].location, M["root"].rotation_euler = (0, 0, 0), (0, 0, 1.15)
    # Ziad's face fills the round window behind him
    z = C.ziad((.62, 3.42, -.62), .12)
    z.scale = (1.55,) * 3
    stl, hull = K.pbr("rm", (.45, .48, .53), .2, 1.), K.pbr("hu", (1., .27, .004), .28, coat=.6)
    K.prim("torus", "rm", stl, None, loc=(.55, 2.75, 1.75), rot=(PI / 2, 0, 0), major_radius=1.0, minor_radius=.17, major_segments=96, minor_segments=28)
    n = 96
    v = []
    for i in range(n):
        a = 2 * PI * i / n
        v += [(.55 + 1.02 * math.cos(a), 2.80, 1.75 + 1.02 * math.sin(a)), (.55 + 4.6 * math.cos(a), 3.9, 1.75 + 4.6 * math.sin(a))]
    K.mesh("hu", v, [(2 * i, 2 * i + 1, (2 * i + 3) % (2 * n), (2 * i + 2) % (2 * n)) for i in range(n)], hull)
    K.prim("cube", "wb", K.pbr("wb", (.55, .13, .02), .6), None, loc=(.55, 5.2, 1.75), scale=(2.2, .05, 2.2), size=2)
    K.light("AREA", (-.1, 2.55, 2.5), 95, (1, .82, .58), .4, (.55, 3.6, 1.7))
    K.light("AREA", (1.4, 2.55, 1.2), 30, (.4, .7, 1), .4, (.55, 3.6, 1.7))
    K.light("SPOT", (-2.6, -4.0, 4.2), 620, (1, .94, .82), .08, (0, 0, .6), None, 30, .5)
    K.light("AREA", (4, -1, 3), 150, (.35, .55, 1), 1.6, (0, 0, .7))
    a0 = T.we(11) - T.w(11) + .4 + .15

    def anim(t, lt, u):
        k = ease(seg(lt, a0, a0 + .15))
        Z4.knight_move(M, t, 0, .55, (.0, .3 * (1 - k)), k, .5 * k, lt - 1.1)
        M["root"].rotation_euler = (0, 0, 1.15 + .06 * math.sin(t * 1.4))
        hands(z, HANG, ((.24, -.46, 1.50, -1.2, .1), (-.30, -.16, .98, 1.3, 0.)), 1)
        K.face(z, brows=.5 + .3 * k, lids=.15, jaw=T.amp(t, "Z"), yaw=-.06, pitch=.20, lean=.08, blink=lt - 1.7)
        cam((lerp(-2.3, -.5, ease(u)), lerp(-4.3, -3.9, u), lerp(.95, 1.20, u)), (.22, 0, lerp(1.0, 1.05, u)), 29, roll=-.05 + .07 * u)
        return {"depth": 10935}
    return anim


def s_all(S, T):
    """Three knocks. The boy, the robot and the shrimp all look the same way."""
    c = C.cabin()
    dark(c, 24)
    z, b = pair(c, .44, -.46, zy=-.42, by=-.55, zr=.05)
    K.light("AREA", (.1, -1.9, 2.1), 18, (.7, .85, 1), .9, (0, -.4, 1.3))
    k0 = T.k[0][0]
    l0 = T.w(12) - T.k[0][0] + .3
    d0 = T.w(12, 3) - T.k[0][0] + .3

    def anim(t, lt, u):
        d = C.knock(c, t, T.k[0])
        c["key"].data.energy = 28 * (1 - .5 * min(1, max(0, d)))
        hit = ease(seg(t, k0, k0 + .14))
        c["alarm"].data.energy = 36 * hit * (.7 + .3 * math.sin(t * 8))
        tn = ease(seg(lt, l0 - .1, l0 + .15))                 # Burghi: to Ziad, then points at the door
        pt = ease(seg(lt, d0, d0 + .25))
        C.act(t, T.amp(t, "B"), look=(.9 * tn * (1 - pt) - .3 * pt, .1), wide=.4 + .6 * hit, brow=-1, yaw=lerp(-.7 * hit, .55, tn) * (1 - pt) + .2 * pt, shake=.8, arms=(.5, lerp(.5, 2.6, pt)), blink=lt - 2.1)
        hands(z, HANG, GUARD, hit)
        K.face(z, brows=1, lids=.5, yaw=lerp(.85, -.35, ease(seg(lt, l0 + .1, l0 + .4))) * (1 - pt) + .9 * pt, pitch=.04, blink=lt - 1.6)
        e = ease(u)
        a = lerp(-.55, .60, e)
        cam((1.95 * math.sin(a), -.30 - 1.62 * math.cos(a), lerp(1.15, 1.45, e)), (0, -.25, 1.30), lerp(23, 25, e), roll=.05 * math.sin(lt * 1.2))
        return {"depth": 10935, "fade": ease(seg(t, T.dur - .12, T.dur))}
    return anim


TITLE = None
SOURCES = [(1, 1, "NOAA Ocean Exploration"), (8, 9, "PLOS ONE")]


# ---------- sound ----------
def music_moves(T):
    return [("cut", 0, T.w(1) - .3), ("lift", T.w(1) - .2, T.we(1) + .3), ("cut", T.w(2, 4), T.w(3) - .4), ("lift", T.w(3, 5) - .3, T.we(4)), ("cut", T.w(5) - .1, T.we(6) + .9), ("lift", T.w(8), T.we(9)), ("cut", T.w(10, 8) - .1, T.we(10) + .3), ("cut", T.we(11), T.dur)]


def sfx(T):
    out = [("thud", .95, 5), ("rumble", .95, 1), ("bubble", 1.0, 1), ("riser", T.w(3) + .3, -9), ("boom", T.w(3, 5) - .3, 0), ("boom", T.w(4) - .2, 2), ("boing", T.w(7) + .1, -7), ("ding", T.w(8, 3), -7), ("ding", T.w(8, 3) + .5, -9),
           ("clang", T.w(9) + .45, -10), ("clang", T.w(9) + .85, -9), ("clang", T.w(9) + 1.2, -7), ("clang", T.w(10) + .2, -9), ("clang", T.w(10) + .9, -9), ("boing", T.we(11) + .5, -8)]
    for q in T.k[0]:
        out += [("thud", q, 7), ("clang", q, -9)]
    return out
