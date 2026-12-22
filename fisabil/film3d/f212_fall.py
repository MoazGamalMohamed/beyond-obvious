"""FILM 2, scene 12: he only took one screw. The tower comes down, the window goes soft, and the thief starts again.

Lines: 0 B I found them, I will take only this one | 1 Z no, do not touch anything | 2 B I touched it | 3 Z the tower is leaning, run | 4 B I have no foot | 5 Z then roll | 6 B that is what I have been doing since the start of the film |
7 Z right, left, no the other left | 8 B Ziad, the window, it is going soft | 9 Z up, up | 10 B are we dead | 11 Z no, look down | 12 B the tower fell, and the smoke still rises | 13 Z it will build another one, this thief never tires
"""
import math
import random

try:
    import bpy
    import cast as C
    import f201_melt as M1
    import f202_city as M2
    import f205_snail as M5
    import f208_roses as M8
    import f211_heist as M11
    import kit as K
    import sea5 as Z5
    import sea6 as Z6
    import vents as V
    from mathutils import Vector
    from m001_knock import GLASS, GUARD, HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_roll", "s_tumble", "s_dodge", "s_up")
SOURCES = []
RED, TEAL = (1, .10, .04), (.02, .55, .62)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_reach)), dict(t0=w(1) - .2, f=live(s_no)), dict(t0=w(2) - .35, f=live(s_plink)), dict(t0=w(3) - .2, f=live(s_lean)), dict(t0=w(3, 2) - .15, f=live(s_run)),
            dict(t0=w(4) - .25, f=live(s_hop)), dict(t0=w(5) - .2, f=live(s_order)), dict(t0=w(6) - .25, f=live(s_roll)), dict(t0=w(6, 3) - .2, f=live(s_tumble)), dict(t0=w(7) - .25, f=live(s_drive)),
            dict(t0=w(7, 2) - .2, f=live(s_dodge)), dict(t0=w(8) - .25, f=live(s_soft)), dict(t0=w(9) - .2, f=live(s_up)), dict(t0=w(10) - .3, f=live(s_dead)), dict(t0=w(11) - .25, f=live(s_look)),
            dict(t0=w(12) - .3, f=live(s_ruin)), dict(t0=w(13) - .3, f=live(s_again))]


def storm(seed=9., amp=.7, flat=3., k=1., tgt=(0, 0, 1), near=6, far=32):
    """The same city in a panic: dust in the water, red from the cracks, cold teal behind."""
    M1.mood(near, far, (.085, .030, .022), TEAL, RED, 1.2, (.012, .008, .010))
    g, h = V.ground(seed, (60, 60), 200, (.045, .030, .030), (.24, .07, .02), 2.5, amp, flat)
    K.light("AREA", (-2.8, -4.2, 4.2), 330 * k, (1, .93, .85), 1.4, tgt)
    K.light("AREA", (3.6, 2.4, 2.8), 260 * k, (.06, .70, .85), 1.6, tgt)
    K.light("AREA", (-3.4, 2.2, .8), 200 * k, RED, 1.6, tgt)
    return h, V.embers(110, ((-4.5, 4.5), (-2.5, 6), (0, 4.5)), 6, (1, .45, .12), (.006, .020))


def grit(E, t):
    V.ember_move(E, t, ((-4.5, 4.5), (-2.5, 6), (0, 4.5)), -1.1, .3)


def rubble(n, seed, m, s=(.08, .38)):
    r = random.Random(seed)
    out = []
    for i in range(n):
        o = K.prim("ico_sphere", "rb", m, None, subdivisions=3)
        for v in o.data.vertices:
            v.co *= 1 + .40 * K.fbm(v.co.x * 1.5 + i * 3, v.co.y * 1.5, v.co.z * 1.5 + seed, 3)
        o.data.polygons.foreach_set("use_smooth", [False] * len(o.data.polygons))
        o.scale = (r.uniform(*s),) * 3
        out.append((o, Vector((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(0, 1))), r.uniform(0, 7), r.uniform(.7, 1.3)))
    return out


def fall(R, t, box, h, floor, sp=1., fl=None):
    """Rocks keep coming down inside box = ((x0, x1), (y0, y1)), bounce once."""
    for o, p, ph, v in R:
        q = (p.z + t * .62 * v * sp) % 1
        x, y = lerp(*box[0], .5 + .5 * p.x), lerp(*box[1], .5 + .5 * p.y)
        z = h * (1 - (q / .72) ** 2) if q < .72 else .5 * math.sin(PI * (q - .72) / .28)
        o.location = (x + (.5 * p.x * max(0, q - .72)), y, floor + max(0, z) + o.scale.x * .6)
        o.rotation_euler = (ph + t * 3 * v, t * 2.4 * v, ph)


def puff(P, at, k, r=1.):
    """A cloud of dust that swells with k."""
    for i, (o, ph, a, w, s) in enumerate(P):
        q = .25 + k
        o.location = (at[0] + r * 1.7 * q * math.cos(a) * (.4 + w), at[1] + r * .9 * q * math.sin(a) * (.4 + w), at[2] + .25 * r + .8 * r * w * q)
        o.scale = (r * (.30 + .34 * q) * (.7 + .4 * w),) * 3
        o.rotation_euler = (a + k, s * 2 + k * .5, a)


def s_reach(S, T):
    """The claw goes to the golden screw with enormous politeness."""
    fl, E = M11.loot_wall(.10, 95, .35)
    s1 = Z6.screw("gold", (1, .68, .10), 1.35, 22, 3)
    s1.location, s1.rotation_euler = (.42, .10, 1.10), (.42, .3, .2)
    b = M5.footless()
    b.location, b.rotation_euler = (-.50, -.45, 0), (0, 0, .75)
    K.light("AREA", (-1.6, -2.4, 2.6), 90, (1, .95, .88), 1.1, (0, 0, 1))
    g = K.light("POINT", (.38, -.35, 1.2), 5, (1, .65, .15), .08)
    p = T.w(0, 1) - T.w(0) + 1

    def anim(t, lt, u):
        M11.dust(E, t, .2)
        k = ease(seg(lt, p + .1, p + .9))
        w = .05 * math.sin(t * 17) * k
        g.data.energy = 5 * (1 + .4 * math.sin(t * 6))
        C.act(t, T.amp(t, "B"), look=(.7, .1), wide=lerp(.8, .4, k), brow=lerp(1, .6, k), yaw=.15, tilt=.06 * math.sin(t * 5), arms=(.4 + 1.4 * (1 - k) * abs(math.sin(t * 7)), lerp(1.2, 1.55, k) + w), blink=lt - .8)
        cam((lerp(-1.6, .5, ease(u)), lerp(-3.0, -2.3, u), lerp(1.4, 1.15, u)), (lerp(-.2, .08, u), -.1, 1.08), 29, roll=lerp(.08, -.07, u))
        return {}
    return anim


def s_no(S, T):
    """Ziad's palms hit the glass."""
    B, W, z, b, E = M2.two_shot()
    b.hide_render = True
    for o in b.children_recursive:
        o.hide_render = True
    z.location = (.0, .0, -.62)

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-3, 3), (-2.2, 4), (.6, 4)), .6)
        k = ease(seg(lt, .0, .16))
        V.walk(W, t, 0)
        hands(z, HANG, ((.34, -.52, 1.60, -1.4, 0), (-.34, -.52, 1.60, -1.4, 0)), k, .6)
        K.face(z, brows=1, lids=1, jaw=max(.3, T.amp(t, "Z")), pitch=.02, yaw=.05 * math.sin(t * 9), lean=.18 * k, blink=9)
        cam((lerp(.5, -.15, u), lerp(-2.5, -1.7, ease(seg(u, 0, .5))), lerp(1.9, 2.1, u)), (0, -.1, 2.10), 33, roll=lerp(.14, -.05, u))
        return {}
    return anim


def s_plink(S, T):
    """Plink. The screw is out. From the hole a thin black line starts to walk up the wall."""
    fl, E = M11.loot_wall(.10, 95, .35)
    s1 = Z6.screw("gold", (1, .68, .10), 1.35, 6, 3)
    hole = K.prim("uv_sphere", "hl", K.pbr("hk", (.003, .002, .002), 1.), None, loc=(.42, .20, 1.10), scale=(.10, .06, .10), segments=32, ring_count=20)
    b = M5.footless()
    b.location, b.rotation_euler = (-.42, -.55, 0), (0, 0, .45)
    pts, r, x, z = [], random.Random(5), .42, 1.14
    m = K.pbr("ck", (.004, .002, .002), 1., emit=(1, .15, .01), es=.25)
    for i in range(26):
        nx, nz = x + r.uniform(-.13, .11), z + r.uniform(.05, .12)
        pts.append(K.tube("ck", [(x, .06, z), (nx, .04, nz)], .020, m, None))
        x, z = nx, nz
    K.light("AREA", (-1.6, -2.4, 2.6), 90, (1, .95, .88), 1.1, (0, 0, 1))

    def anim(t, lt, u):
        M11.dust(E, t, .2)
        k = ease(seg(lt, .05, .3))
        s1.location = (lerp(.42, .02, k), lerp(.10, -.95, k), lerp(1.10, 1.08, k) + .12 * math.sin(PI * k))
        s1.rotation_euler = (.42, .3 + 5 * k, .2)
        for i, o in enumerate(pts):
            o.hide_render = lt < .45 + .035 * i
        e = ease(seg(lt, .6, .8))
        C.act(t, T.amp(t, "B"), look=(lerp(-.1, .8, e), lerp(-.4, .7, e)), wide=e, brow=lerp(.9, -1, e), yaw=lerp(-.2, .25, e), nod=lerp(.1, -.15, e), arms=(.3, 1.45), blink=lt - .35)
        cam((lerp(-.9, .6, ease(u)), lerp(-2.7, -2.9, u), lerp(1.1, 1.3, u)), (.08, -.2, lerp(1.08, 1.25, u)), 28, roll=lerp(-.06, .10, u) + .015 * e * math.sin(t * 41))
        return {}
    return anim


def giant(seed=17, h=8.5, r=1.25, loc=(0, 3.4, -.3)):
    m = V.rock("gt", 4.5, gold=.05)
    o, mo = V.tower("gt", h, r, seed, m, None, loc, 6, 100, 200)
    return bpy.data.objects["gt"], Vector(mo[0][0]), mo[0][1]


def s_lean(S, T):
    """From the ground up: ten storeys of stolen metal begin to bow to us."""
    h, E = storm(9., 1., 3., 1.2, (0, 2, 2.5), 9, 46)
    B = M1.back_city(98, 14, 6)
    G, mo, mr = giant()
    R = rubble(46, 3, V.rock("rbm", 2.5), (.10, .42))
    P = V.smoke(36, 61)
    D = V.smoke(22, 62, (.10, .055, .035), (1, .4, .1), .5)
    b = M5.footless()
    b.location, b.rotation_euler = (.55, -.3, 0), (0, 0, PI + .4)

    def anim(t, lt, u):
        grit(E, t)
        M1.run_smoke(B, t)
        a = .02 + .34 * ease(seg(u, .05, 1.1)) + .008 * math.sin(t * 33)
        G.rotation_euler = (a, -.10 * u, 0)
        top = G.matrix_basis.to_3x3() if False else None
        z0, y0 = mo.z + .3, mo.y - 3.4
        at = (0 + mo.x, 3.4 - z0 * math.sin(a), -.3 + z0 * math.cos(a))
        V.smoke_move(P, at, t, mr, 4, .3, 1.4)
        fall(R, t, ((-2.8, 2.8), (.6, 3.6)), 8, 0, 1.)
        puff(D, (0, 2.6, 0), .3 + .5 * u, 1.3)
        C.act(t, 0, wide=1, arms=(2.4, 2.4), shake=1, nod=-.3, blink=9)
        cam((lerp(-1.6, -.4, u), lerp(-3.4, -4.4, u), lerp(.35, .7, u)), (0, 3, lerp(3.6, 4.0, u)), 20, roll=lerp(-.10, .14, u) + .012 * math.sin(t * 39))
        return {}
    return anim


def s_run(S, T):
    """The machine turns on six heels and gallops at the camera, the shadow of the tower growing behind it."""
    h, E = storm(9., .8, 3., 1.2, (0, -.5, 1.5))
    G, mo, mr = giant(19, 8.5, 1.2, (0, 6.5, -.3))
    W, z, b = M2.ride()
    V.stow(W)
    R = rubble(34, 5, V.rock("rbm", 2.5), (.10, .40))
    D = V.smoke(24, 62, (.10, .055, .035), (1, .4, .1), .5)

    def anim(t, lt, u):
        grit(E, t)
        G.rotation_euler = (.30 + .35 * u + .01 * math.sin(t * 31), .05, 0)
        y = lerp(3.2, -1.0, u)
        W["root"].location = (.35 * math.sin(t * 5), y, 0)
        W["root"].rotation_euler = (0, 0, .16 * math.sin(t * 5))
        V.walk(W, t * 2.2, 1., .15, .6)
        hands(z, GUARD, None, 1, 1)
        K.face(z, brows=1, lids=1, jaw=T.amp(t, "Z"), blink=9)
        C.act(t, 0, look=(0, .2), wide=1, brow=-1, arms=(2.6, 2.6), shake=1, blink=9)
        fall(R, t, ((-3.4, 3.4), (-.5, 5)), 7, 0, 1.2)
        puff(D, (0, y + 2.4, 0), .5, 1.2)
        cam((lerp(-1.8, .9, u), lerp(-5.4, -6.6, u), lerp(.5, 1.0, u)), (0, lerp(2, -.6, u), lerp(2.0, 1.7, u)), 24, roll=lerp(.12, -.12, u) + .012 * math.sin(t * 37))
        return {}
    return anim


def s_hop(S, T):
    """Burghi on his one peg: hop, hop, hop, nowhere."""
    h, E = storm(12., .5)
    b = M5.footless()
    R = rubble(26, 7, V.rock("rbm", 2.5), (.08, .26))

    def anim(t, lt, u):
        grit(E, t)
        j = abs(math.sin(lt * 9))
        b.location = (.10 * math.sin(lt * 4.5), -.35, .02 + .20 * j)
        b.rotation_euler = (.05, .22 * math.sin(lt * 9 + .5), .25)
        C.act(t, T.amp(t, "B"), look=(0, -.8 + 1.0 * j), wide=1, brow=-1, nod=.1, arms=(1.4 + 1.1 * j, 1.4 + 1.1 * j), shake=.5, blink=9)
        fall(R, t, ((-3, 3), (.2, 3)), 5, 0, 1.2)
        cam((lerp(1.2, -.5, ease(u)), lerp(-3.2, -2.9, u), lerp(.5, .95, u)), (0, -.2, .92), 27, roll=lerp(-.14, .10, u))
        return {}
    return anim


def s_order(S, T):
    """Ziad, one finger, drawing a circle in the air."""
    B, W, z, b, E = M2.two_shot()
    for o in b.children_recursive:
        o.hide_render = True
    z.location = (.0, .0, -.62)
    al = K.light("AREA", (1.6, -2.4, 1.6), 90, RED, .8, (0, 0, 2.1))

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-3, 3), (-2.2, 4), (.6, 4)), -1.4)
        al.data.energy = 90 * (1 + .8 * math.sin(t * 13))
        V.walk(W, t * 1.8, .8)
        a = lt * 13
        hands(z, ((.28 + .10 * math.cos(a), -.42, 1.62 + .10 * math.sin(a), -1.2, .2), (-.30, -.30, 1.10, .6, 0)))
        K.face(z, brows=.9, lids=.9, jaw=T.amp(t, "Z"), yaw=.35, pitch=.12, blink=9)
        cam((lerp(-.7, .5, ease(u)), lerp(-2.4, -2.0, u), lerp(2.3, 2.0, u)), (0, -.1, 2.08), 32, roll=lerp(-.14, .10, u) + .015 * math.sin(t * 35))
        return {}
    return anim


def ball(b):
    """Tuck him in: a turning pivot in the middle of his body."""
    P = K.empty("pv", (0, 0, .75))
    b.parent = P
    b.location = (0, 0, -.72)
    return P


def s_roll(S, T):
    """He rolls: head, belly, head, belly, along the bottom of the picture with rocks bouncing past."""
    h, E = storm(13., .35, 4.)
    b = M5.footless()
    P = ball(b)
    R = rubble(30, 9, V.rock("rbm", 2.5), (.10, .34))
    B = M1.back_city(99, 9, 7)
    D = V.smoke(16, 63, (.10, .055, .035), (1, .4, .1), .5)

    def anim(t, lt, u):
        grit(E, t)
        x = lerp(-2.2, 1.6, u)
        P.location = (x, -.3, .74 + .10 * abs(math.sin(lt * 8)))
        P.rotation_euler = (0, 5.2 * lt + .3, .15)
        C.act(t, T.amp(t, "B"), look=(.6 * math.cos(t * 9), .6 * math.sin(t * 9)), wide=.8, brow=-.5, arms=(2.9, 2.9), blink=9)
        fall(R, t, ((-4, 4), (.4, 3.4)), 6, 0, 1.2)
        puff(D, (x - 1.1, -.1, 0), .25, .6)
        M1.run_smoke(B, t)
        cam((x * .75 - .2, lerp(-4.2, -3.7, u), lerp(.6, 1.0, u)), (x * .85 + .15, 0, .85), 27, roll=lerp(.12, -.10, u))
        return {}
    return anim


def s_tumble(S, T):
    """The world from the inside of the roll: his face stays still, the city goes round."""
    h, E = storm(13., .35, 4.)
    B = M1.back_city(100, 7, 7)
    b = M5.footless()
    b.location, b.rotation_euler = (0, 0, .5), (0, 0, 0)

    def anim(t, lt, u):
        grit(E, t)
        M1.run_smoke(B, t)
        a = 4.6 * lt
        C.act(t, T.amp(t, "B"), look=(.1, .1), wide=.1, brow=-.35, nod=.04, arms=(.8, .8), blink=(lt - .9))
        H = Vector((0, 0, 1.15))                                # camera and hero share one axis; only the background turns
        b.rotation_euler = (0, a, 0)
        o = Vector((math.sin(a) * -.95, 0, 1.15 - math.cos(a) * .95))
        b.location = (o.x * .72, 0, H.z - .95 * math.cos(a) * .72 + (1 - .72) * 0)
        head = Vector((b.location.x + 1.24 * math.sin(a), 0, b.location.z + 1.24 * math.cos(a)))
        cam((head.x + .25 * math.sin(lt * 2), lerp(-2.5, -2.1, u), head.z + .1), (head.x, 0, head.z - .0), 27, roll=-a)
        return {}
    return anim


def s_drive(S, T):
    """The driver: levers left and right, sweat, alarm light."""
    B, W, z, b, E = M2.two_shot()
    for o in b.children_recursive:
        o.hide_render = True
    z.location = (0, 0, -.62)
    L = []
    for s in (-1, 1):
        e = K.empty("lev", (s * .26, -.52, 1.42))
        K.tube("lv", [(0, 0, 0), (0, 0, .34)], .022, K.pbr("ls", (.6, .63, .66), .2, 1.), e)
        K.prim("uv_sphere", "lk", K.pbr("lr", (.85, .04, .02), .2, coat=1.), e, loc=(0, 0, .37), scale=(.065,) * 3, segments=32, ring_count=20)
        L.append(e)
    al = K.light("AREA", (1.6, -2.4, 1.6), 90, RED, .8, (0, 0, 2.1))
    R = rubble(20, 11, V.rock("rbm", 2.5), (.08, .28))

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-3, 3), (-2.2, 4), (.6, 4)), -1.4)
        al.data.energy = 90 * (1 + .8 * math.sin(t * 13))
        q = math.sin(lt * 7)
        V.walk(W, t * 2, 1.)
        for e, s in zip(L, (-1, 1)):
            e.rotation_euler = (.35 * q * s, .25 * q, 0)
        hands(z, ((.26 + .08 * q, -.56 - .10 * q, 1.17, -1.0, .8), (-.26 + .08 * q, -.56 + .10 * q, 1.17, -1.0, .8)))
        K.face(z, brows=.9, lids=.9, jaw=T.amp(t, "Z"), yaw=.45 * q, pitch=.05, lean=.08, blink=9)
        fall(R, t, ((-3, 3), (1.6, 4)), 5, .5, 1.2)
        cam((lerp(.8, -.6, ease(u)), lerp(-2.6, -2.2, u), lerp(1.8, 2.1, u)), (.05 * q, -.1, 2.0), 32, roll=.16 * q)
        return {}
    return anim


def s_dodge(S, T):
    """From above: the machine zigzags between falling blocks, goes left, hits itself on the forehead, goes the other left."""
    h, E = storm(14., .45, 4., 1.3, (0, 0, .6), 9, 40)
    W, z, b = M2.ride()
    V.stow(W)
    W["root"].scale = (.62,) * 3
    R = rubble(44, 13, V.rock("rbm", 3.), (.16, .55))
    bb = M5.footless()
    P = ball(bb)
    P.scale = (.62,) * 3
    D = V.smoke(20, 64, (.10, .055, .035), (1, .4, .1), .5)

    def anim(t, lt, u):
        grit(E, t)
        x = 1.5 * math.sin(lt * 3.4)
        W["root"].location = (x, .4, 0)
        W["root"].rotation_euler = (0, .10 * math.cos(lt * 3.4), .55 * math.cos(lt * 3.4))
        V.walk(W, t * 2.4, 1., .1, .6)
        hands(z, GUARD)
        K.face(z, brows=1, lids=1)
        C.act(t, 0, wide=1, arms=(2.9, 2.9), blink=9)
        P.location = (1.5 * math.sin(lt * 3.4 - .9), -1.4, .47 + .1 * abs(math.sin(t * 9)))
        P.rotation_euler = (0, 7 * math.sin(lt * 3.4 - .9), 0)
        for i, (o, p, ph, v) in enumerate(R):                  # rocks fall on every side of the track, never on it
            q = (p.z + t * .55 * v) % 1
            xx = 4.2 * p.x
            yy = lerp(-3.0, 5.5, .5 + .5 * p.y)
            if abs(yy - .2) < 2.2 and abs(xx) < 2.9:
                xx = math.copysign(2.9 + abs(p.x), p.x)
            o.location = (xx, yy, max(.10, 6 * (1 - (q / .75) ** 2)) if q < .75 else .12)
            o.rotation_euler = (ph + t * 3 * min(1, (1 - q) * 6), ph, 0)
        puff(D, (x, 1.4, 0), .35, .8)
        cam((lerp(-1.2, 1.0, ease(u)), lerp(-4.6, -5.4, u), lerp(4.4, 3.2, u)), (0, .1, .55), 24, roll=lerp(-.14, .12, u) + .012 * math.sin(t * 33))
        return {}
    return anim


def s_soft(S, T):
    """The dome sags like cheese on toast; a long drip comes down between their two noses."""
    B, W, z, b, E = M2.two_shot()
    W["dome"].hide_render = True
    g = K.pbr("wg", (.75, .95, 1.), .02, coat=1., alpha=.26, emit=(1, .4, .1), es=.02)
    N, M_ = 128, 72
    v0 = []
    for j in range(M_ + 1):
        a = PI / 2 * j / M_
        for i in range(N):
            q = 2 * PI * i / N
            v0.append((1.12 * math.cos(a) * math.cos(q), 1.0 * math.cos(a) * math.sin(q), 1.25 * math.sin(a)))
    o = K.mesh("sag", v0, [(j * N + i, j * N + (i + 1) % N, (j + 1) * N + (i + 1) % N, (j + 1) * N + i) for j in range(M_) for i in range(N)], g, W["body"], loc=(0, 0, .10))
    o.visible_shadow = False
    al = K.light("AREA", (1.6, -2.4, 1.6), 90, RED, .8, (0, 0, 2.1))
    sp = [(-.05, -.42, .10, .62), (.55, -.35, .12, .30), (-.62, -.30, .12, .34), (.25, .1, .16, .25), (-.35, .25, .15, .22)]

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-3, 3), (-2.2, 4), (.6, 4)), -.8)
        al.data.energy = 90 * (1 + .8 * math.sin(t * 13))
        V.walk(W, t * 1.5, .6)
        k = ease(seg(lt, .0, 1.7))
        for p, c in zip(o.data.vertices, v0):
            dz = 0
            if c[2] > .2:
                for x, y, w, d in sp:
                    dz += d * k * math.exp(-((c[0] - x) ** 2 + (c[1] - y) ** 2) / (w * w))
            p.co = (c[0] * (1 + .05 * k * math.sin(c[2] * 9 + t * 2)), c[1] * (1 + .05 * k * math.sin(c[2] * 8 + t * 2)), c[2] - dz - .06 * k * c[2])
        o.data.update()
        hands(z, ((.20, -.30, 1.74, -.4, .3), (-.24, -.30, 1.76, -.4, .3)))
        K.face(z, brows=1, lids=1, yaw=-.20, pitch=-.12, blink=lt - 1.1)
        C.act(t, T.amp(t, "B"), look=(.6, .8), wide=1, brow=-1, yaw=.25, nod=-.12, shake=.6, arms=(.4, 2.5), blink=9)
        cam((lerp(-.9, .5, ease(u)), lerp(-3.1, -2.6, u), lerp(1.7, 2.0, u)), (0, -.15, 2.08), 31, roll=lerp(.13, -.10, u) + .010 * math.sin(t * 35))
        return {}
    return anim


def s_up(S, T):
    """Ballast gone, legs streaming: the machine shoots straight up while the tower goes past it the other way."""
    h, E = storm(15., .8, 3., 1.3, (0, 0, 3), 9, 44)
    G, mo, mr = giant(17, 11, 1.4, (3.3, 5.0, -.3))
    W, z, b = M2.ride()
    V.stow(W)
    R = rubble(50, 15, V.rock("rbm", 3.), (.12, .5))
    F = M8.fizz(110, 5, ((-1.2, 1.2), (-1, 1), (-4, 0)), (.85, .97, 1), (.02, .10))
    K.light("AREA", (-2.4, -4.5, 6), 500, (1, .93, .85), 1.8, (0, 0, 5))
    D = V.smoke(30, 65, (.10, .055, .035), (1, .4, .1), .5)

    def anim(t, lt, u):
        grit(E, t)
        zz = .1 + 6.4 * ease(seg(u, -.15, 1.1))
        W["root"].location = (-.5 + .10 * math.sin(t * 9), 0, zz)
        W["root"].rotation_euler = (.05, .10 * math.sin(t * 6), .2)
        V.walk(W, 0, 0, -.9, 0)
        for i, (U, Fo, s, k) in enumerate(W["legs"]):
            U.rotation_euler = (0, s * (.95 + .10 * math.sin(t * 15 + i)), U.rotation_euler.z)
        hands(z, UP)
        K.face(z, brows=1, lids=.9, jaw=T.amp(t, "Z"), pitch=-.2, blink=9)
        C.act(t, 0, look=(0, .9), wide=1, brow=-.5, arms=(2.8, 2.8), blink=9)
        G.rotation_euler = (.42 + .30 * u * u, .30 * u, 0)
        for o, p, ph, v in F:
            q = (t * 2.2 * v + ph) % 1
            o.location = (-.5 + p.x * (.5 + q), p.y * (.5 + q), zz + .4 - 3.6 * q)
        fall(R, t, ((.8, 5), (-1, 4)), 9, 0, 1.3)
        puff(D, (.8, 2, 0), .2 + .5 * u, 1.3)
        cam((lerp(-2.6, -1.4, u), lerp(-7.0, -6.2, u), lerp(.9, zz * .75, ease(u))), (-.2, .3, zz + 1.15), 22, roll=lerp(-.12, .12, u) + .012 * math.sin(t * 37))
        return {}
    return anim


def s_dead(S, T):
    """White silence. Two eyes open in a cloud of pearl dust; a small bubble rises like a soul."""
    K.world((.10, .14, .16), 1)
    K.Fog(3.4, 12, (.42, .52, .56), .95)
    b = M5.footless()
    b.rotation_euler = (-PI / 2 + .35, 0, .25)
    b.location = (0, .45, .42)
    P = V.smoke(40, 66, (.75, .78, .80), (1, 1, 1), .35)
    K.light("AREA", (-1.8, -2.6, 3.4), 170, (.92, .98, 1), 2.4, (0, 0, .6))
    K.light("AREA", (2.4, 1.8, 2.0), 120, (1, .80, .60), 1.8, (0, 0, .6))
    so = K.empty("soul", (0, 0, 0))
    sm = K.pbr("so", (.85, .97, 1), .03, coat=1., alpha=.40, emit=(.7, .95, 1), es=.25)
    K.prim("uv_sphere", "s0", sm, so, scale=(.20, .20, .22), segments=48, ring_count=32)
    K.prim("torus", "s1", K.pbr("sg", (1, .85, .4), .2, 1., emit=(1, .75, .25), es=1.2), so, loc=(0, 0, .34), major_radius=.12, minor_radius=.014, major_segments=48)
    ey = Z5.eyes(so, .045, .065, -.17, .04)
    p = T.w(10) - T.w(10) + .3

    def anim(t, lt, u):
        for i, (o, ph, a, w, s) in enumerate(P):
            o.location = (2.6 * math.cos(a + t * .06) * (.5 + w), .6 + 1.9 * math.sin(a) * w, -.52 + .42 * w + .06 * math.sin(t + ph * 6))
            o.scale = (.62 * (.6 + .5 * w),) * 3
        op = seg(lt, p - .15, p + .15)
        C.act(t, T.amp(t, "B"), look=(.25, lerp(0, .9, op)), wide=.3 * op, brow=-.4, arms=(.15, .15), blink=.09 if op < .5 else (lt - p - .6))
        so.location = (.38 + .06 * math.sin(t * 1.7), -.55, lerp(.75, 1.75, u))
        Z5.look(ey, -.3, -.6, .045, lt - .9)
        cam((lerp(.9, -.2, ease(u)), lerp(-2.7, -3.0, u), lerp(1.7, 1.4, u)), (.06, -.1, lerp(.72, .95, u)), 28, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_look(S, T):
    """High in clear blue water: the machine hangs in a beam of its own bubbles, both of them lean over the edge."""
    M1.mood(9, 40, (.02, .06, .09), (.04, .55, .80), (1, .35, .06), 1., (.004, .014, .022))
    W, z, b = M2.ride()
    V.stow(W)
    F = M8.fizz(70, 6, ((-2.6, 2.6), (-2, 2.5), (-2, 4)), (.85, .97, 1), (.01, .06))
    K.light("AREA", (-2.4, -3.6, 4.2), 260, (1, .95, .88), 1.4, (0, 0, 1.9))
    K.light("AREA", (2.6, -1.4, -.8), 150, (1, .40, .08), 1.6, (0, 0, 1.6))
    K.light("AREA", (2.8, 2.2, 3.4), 170, (.10, .60, .90), 1.5, (0, 0, 1.9))

    def anim(t, lt, u):
        V.ember_move(F, t, ((-2.6, 2.6), (-2, 2.5), (-2, 4)), .6)
        W["root"].location = (0, 0, .08 * math.sin(t * 1.4))
        W["root"].rotation_euler = (.10, .04 * math.sin(t * 1.1), 0)
        V.walk(W, 0, 0, -.3, 0)
        k = ease(seg(lt, .05, .5))
        hands(z, HANG, GLASS, k)
        K.face(z, brows=.5, lids=.5, jaw=T.amp(t, "Z"), pitch=.34 * k, yaw=.05, lean=.12 * k, blink=lt - .6)
        C.act(t, 0, look=(.1, -.9 * k), wide=.6, brow=-.3, nod=.30 * k, arms=(1.2 * k, 1.2 * k), blink=lt - .9)
        cam((lerp(1.6, -.6, ease(u)), lerp(-4.2, -3.6, u), lerp(1.0, 2.0, u)), (0, -.1, lerp(1.75, 1.95, u)), 28, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_ruin(S, T):
    """The view: the great tower lies in pieces like a felled tree, and from its stump the smoke goes on, unbothered."""
    M1.mood(11, 50, (.05, .028, .028), (.03, .50, .65), (1, .28, .04), 1.1)
    V.ground(16., (70, 70), 220, (.045, .032, .030), (.24, .08, .02), 2., .7, 4.)
    m = V.rock("rt", 3.5, gold=.07)
    _, mo = V.tower("st", 1.1, 1.15, 31, m, None, (-2.0, 1.2, -.2), 3, 90, 80, .55)
    x = -.35
    for i, (ln, r, dy, rz) in enumerate(((1.9, 1.0, 0, .10), (1.6, .82, .25, -.06), (1.5, .62, .10, .16), (1.0, .42, .45, .3))):
        o = K.prim("cylinder", "pc", m, None, loc=(x + ln / 2, 1.0 + dy, r * .55), rot=(0, PI / 2, rz), radius=r * .8, depth=ln, vertices=64)
        o.modifiers.new("s", "SUBSURF").render_levels = 0
        md = o.modifiers.new("m", "REMESH")
        md.mode, md.voxel_size = "VOXEL", .045
        tx = bpy.data.textures.new("n%d" % i, "CLOUDS")
        tx.noise_scale = .32
        d = o.modifiers.new("d", "DISPLACE")
        d.texture, d.strength = tx, .55
        x += ln + .28
    R = rubble(80, 17, m, (.05, .30))
    for o, p, ph, v in R:
        o.location = (1.4 + 3.4 * p.x, .8 + 1.7 * p.y, .08)
        o.rotation_euler = (ph, ph * 2, 0)
    B = M1.back_city(101, 11, 7)
    P = V.smoke(54, 67)
    at = Vector((-2.0, 1.2, -.2)) + Vector(mo[0][0])
    D = V.smoke(20, 68, (.10, .06, .04), (1, .5, .2), .35)
    K.light("AREA", (-3.5, -5, 5.5), 620, (1, .93, .84), 2, (0, 1, .8))
    K.light("AREA", (4.5, 3.5, 3.0), 380, (.06, .60, .80), 2, (0, 1, .8))
    E = V.embers(70, ((-4.5, 4.5), (-2, 5), (0, 4)), 6, (1, .5, .15), (.006, .018))

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-4.5, 4.5), (-2, 5), (0, 4)), -.15)
        V.smoke_move(P, at, t, .40, 6.5, .20, 1.3, (.05, 0))
        puff(D, (2.6, 3.4, -.3), .8 + .2 * u, 1.0)
        q = ease(seg(u, .25, .95))
        cam((lerp(3.0, -1.2, q), lerp(-5.6, -6.2, u), lerp(3.6, 2.2, u)), (lerp(1.5, -1.0, q), 1.0, lerp(.6, 2.1, q)), 26, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_again(S, T):
    """On the stump: the masked drop rolls up sleeves it does not have and sets the first golden stone."""
    B, E = M11.mouth_set(102)
    D = Z6.drop()
    P = V.smoke(30, 69)
    G2 = [Z6.drop("d%d" % i) for i in range(3)]
    N = Z6.nuggets(64, 31, .5)
    r = random.Random(8)
    pl = []                                                     # a little ring wall that grows stone by stone
    for i in range(64):
        a, lv = 2 * PI * (i % 16) / 16 + (i // 16) * .2, i // 16
        pl.append(Vector((.80 * math.cos(a), .80 * math.sin(a), .42 + .115 * lv)))
    for o, *_ in N:
        o.scale = (r.uniform(.09, .125),) * 3
    n = len(N)
    dur = T.w(13) and (T.dur - T.w(13))

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-4, 4), (-2.5, 5), (-2, 4)), -.2)
        V.smoke_move(P, (0, .3, .2), t, .26, 4, .30, 1.4)
        a = lt * .55 - 2.5
        h = abs(math.sin(t * 7))
        D["root"].location = (1.05 * math.cos(a), 1.0 * math.sin(a), .40 + .10 * h)
        D["root"].rotation_euler = (0, .08 * math.sin(t * 7), a + PI / 2 + PI / 2)
        D["root"].scale = (.62,) * 3
        Z6.drop_act(D, t, .1, .45, (.3, -.4), .1, (lt + .2) % 1.6, 0, (.6 + .8 * h, 1.4 - .8 * h), 0, .10 * (1 - h))
        for i, g in enumerate(G2):
            q = (t * .45 + i / 3) % 1
            g["root"].location = (.15 * math.sin(i * 2.4 + t), .12, .2 + 2.6 * q)
            g["root"].scale = (.40 * min(1, (1 - q) * 5),) * 3
            Z6.drop_act(g, t + i, 1 - q, .45, (0, .3), .2, 9, 0, (1.2, 1.2), 0, -.08)
        for i, ((o, p, ph, v), q_) in enumerate(zip(N, pl)):
            t0 = .1 + (dur - .9) * i / n
            k = seg(lt, t0, t0 + .30)
            o.location = q_ + Vector((0, 0, 1.6 * (1 - k * k)))
            o.rotation_euler = (ph + 4 * (1 - k), ph, 0)
            o.hide_render = k <= 0
        cam((lerp(-1.7, .9, ease(u)), lerp(-3.4, -3.9, u), lerp(1.5, 1.9, u)), (0, 0, lerp(.75, .95, u)), 27, roll=lerp(.09, -.05, u))
        return {}
    return anim
