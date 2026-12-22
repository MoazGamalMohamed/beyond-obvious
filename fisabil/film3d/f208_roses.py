"""FILM 2, scene 8: the garden that smells of rotten eggs. Milky blue water, crimson plumes.

Lines: 0 B what is this smell | 1 Z rotten eggs, the poison gas | 2 B who lives in this | 3 Z look at this one | 4 B what lovely roses | 5 Z not roses, they are worms | 6 B this one is taller than you | 7 Z no mouth, no stomach |
8 B no mouth? then nobody here orders dinner | 9 Z when the scientists found this world there was no biologist with them | 10 B how did they keep the animals | 11 Z in vodka | 12 B the strangest pickles in history |
13 Z before that day we thought life needs the sun | 14 B and these never heard of it
"""
import math
import random

try:
    import bpy
    import cast as C
    import f201_melt as M1
    import f203_boil as M3
    import f205_snail as M5
    import kit as K
    import sea5 as Z5
    import vents as V
    from mathutils import Vector
    from m001_knock import GLASS, GUARD, HANG, MOUTH, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(1, 1, "WHOI"), (7, 7, "WHOI"), (9, 9, "WHOI"), (11, 11, "WHOI")]
MILK, GAS = (.16, .46, .60), (.55, .95, .10)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_sniff)), dict(t0=w(1) - .25, f=live(s_egg)), dict(t0=w(1, 3) - .25, f=live(s_gas)), dict(t0=w(2) - .25, f=live(s_who)), dict(t0=w(3) - .25, f=live(s_garden)),
            dict(t0=w(4) - .3, f=live(s_rose)), dict(t0=w(5) - .25, f=live(s_snap)), dict(t0=w(6) - .3, f=live(s_tall)), dict(t0=w(7) - .3, f=live(s_xray)), dict(t0=w(8) - .25, f=live(s_waiter)),
            dict(t0=w(9) - .3, f=live(s_1977)), dict(t0=w(9, 4) - .25, f=live(s_chairs)), dict(t0=w(10) - .3, f=live(s_bucket)), dict(t0=w(11) - .3, f=live(s_vodka)), dict(t0=w(12) - .25, f=live(s_pickle)),
            dict(t0=w(13) - .3, f=live(s_sun)), dict(t0=w(13, 5) - .3, f=live(s_deep)), dict(t0=w(14) - .3, f=live(s_never))]


def milk(near=5, far=26, seed=21., k=1., tgt=(0, 0, 1.2), amp=.5, flat=3.):
    """Warm, cloudy water: pale blue, everything soft at the back and sharp in front."""
    K.world((.035, .085, .11), 1)
    K.Fog(near, far, (.075, .24, .31), .85)
    V.glow("m1", (.30, .75, .90), .55 * k, (-6, 24, 9), (24, 1, 18))
    V.glow("m2", (.95, .30, .22), .22 * k, (10, 23, 1), (20, 1, 10))
    _, h = V.ground(seed, (60, 60), 200, (.055, .060, .065), (.24, .11, .05), 0, amp, flat)
    for i, (x, y, hh) in enumerate(((-9, 13, 7.5), (-3.5, 17, 10.5), (4.5, 14, 6.), (10, 16, 9.))):
        V.tower("mt%d" % i, hh, 1.2, 60 + i, V.rock("mtm", .8), None, (x, y, -.6), 4, 48, 80)
    K.light("AREA", (-2.8, -4.0, 4.4), 300 * k, (.95, .98, 1), 1.5, tgt)
    K.light("AREA", (3.6, 1.8, 2.6), 230 * k, (.35, .85, 1), 1.6, tgt)
    K.light("AREA", (-3.4, 2.6, 1.6), 130 * k, (1, .40, .25), 1.6, tgt)
    return h


BX = ((-5, 5), (-3, 6), (0, 5))


def fizz(n, seed=4, box=BX, col=GAS, size=(.012, .05)):
    """Bubbles of the bad gas."""
    m = K.pbr("fz", col, .08, coat=1., alpha=.62, emit=col, es=.45)
    b = K.prim("uv_sphere", "fz", m, None, segments=24, ring_count=16)
    r = random.Random(seed)
    out = []
    for i in range(n):
        o = b if i == 0 else K.link(bpy.data.objects.new("fz", b.data))
        o.scale = (r.uniform(*size),) * 3
        out.append((o, Vector([r.uniform(*q) for q in box]), r.uniform(0, 7), r.uniform(.5, 1.4)))
    return out


def machine(loc, rot=0., s=1.):
    """The walking machine with Ziad inside."""
    W = V.walker()
    V.stow(W)
    W["root"].location, W["root"].rotation_euler, W["root"].scale = loc, (0, 0, rot), (s,) * 3
    z = C.ziad((0, 0, 0), 0)
    z.parent = W["body"]
    z.location = (0, 0, -.62)
    return W, z


def s_sniff(S, T):
    """A green ribbon of stink winds round Burghi's head; he follows it with his whole face."""
    milk(tgt=(0, 0, .9))
    F = fizz(60, 3, ((-2.4, 2.4), (-1.2, 2.5), (0, 3)))
    b = M5.footless()
    gm = K.pbr("rb", GAS, .3, coat=.5, alpha=.55, emit=GAS, es=.55)
    B = [K.prim("uv_sphere", "rb", gm, None, segments=20, ring_count=14) for _ in range(46)]

    def anim(t, lt, u):
        V.ember_move(F, t, ((-2.4, 2.4), (-1.2, 2.5), (0, 3)), .5)
        for i, o in enumerate(B):
            q = (i / 46 + t * .16) % 1
            a = -2.2 + q * 7.5
            r = lerp(1.5, .50, min(1, q * 1.5))
            o.location = (r * math.cos(a), r * .8 * math.sin(a), lerp(.25, 1.75, q) + .06 * math.sin(q * 20 + t * 3))
            o.scale = (.045 * math.sin(PI * q) + .004,) * 3
        k = ease(seg(lt, .5, .9))
        C.act(t, T.amp(t, "B"), look=(math.sin(t * 2.4), .5), wide=.3 * (1 - k), brow=lerp(.2, -.9, k), yaw=.5 * math.sin(t * 2.4), nod=-.18 + .07 * math.sin(t * 11), tilt=.12 * math.cos(t * 2.4), arms=(.3, lerp(.3, 1.9, k)), blink=lt - .7)
        cam((lerp(1.3, -.5, ease(u)), lerp(-3.4, -2.6, u), lerp(.6, 1.15, u)), (0, 0, .98), 30, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_egg(S, T):
    """The culprit in a picture: an egg the size of a car, cracked, glowing green."""
    milk(tgt=(0, 0, 1.0), k=.8)
    r = random.Random(5)
    sh = K.pbr("sh", (.93, .86, .72), .45, coat=.3, bump=.08, bscale=30, sss=.2)
    N, M_ = 144, 80
    v = []
    rim = lambda a, up: 1.12 + .13 * abs(((a * 11 / (2 * PI)) % 1) * 2 - 1) + .05 * math.sin(a * 5)
    prof = lambda z: .92 * math.sqrt(max(0, 1 - ((z - .9) / (.9 if z < .9 else 1.25)) ** 2))
    for half in (0, 1):
        v = []
        for j in range(M_):
            for i in range(N):
                a = 2 * PI * i / N
                q = j / (M_ - 1)
                z = lerp(0, rim(a, 0), q) if half == 0 else lerp(rim(a, 1), 2.149, q)
                x = prof(z)
                v.append((x * math.cos(a), x * math.sin(a), z - (0 if half == 0 else 1.15)))
        o = K.mesh("egg%d" % half, v, [(j * N + i, j * N + (i + 1) % N, (j + 1) * N + (i + 1) % N, (j + 1) * N + i) for j in range(M_ - 1) for i in range(N)], sh, None)
        o.modifiers.new("s", "SOLIDIFY").thickness = .045
        if half:
            top = o
    K.prim("uv_sphere", "yk", K.pbr("yk", (.45, .75, .04), .12, coat=1., emit=(.45, .95, .04), es=.45, bump=.3, bscale=5), None, loc=(0, 0, .72), scale=(.80, .80, .50), segments=64, ring_count=40)
    L = K.light("POINT", (0, 0, 1.45), 26, GAS, .3)
    F = fizz(90, 6, ((-.6, .6), (-.6, .6), (.9, 3.6)), GAS, (.02, .09))
    R = Z5.tubeworms(24, ((-3.4, 3.4), (1.6, 3.6)), 4, (.7, 1.6), r=.07)

    def anim(t, lt, u):
        k = ease(seg(lt, .15, .7))
        top.location = (.55 * k, .10 * k, 1.15 + .34 * k + .02 * math.sin(t * 9))
        top.rotation_euler = (0, .75 * k, 0)
        L.data.energy = 26 * (.3 + .7 * k) * (1 + .15 * math.sin(t * 9))
        for o, p, ph, vv in F:
            q = ((p.z - .9) / 2.7 + t * .35 * vv) % 1
            o.location = (p.x * (.6 + 1.6 * q) - .25 * q, p.y * (.6 + 1.4 * q) - .3 * q, lerp(.8, 3.8, q))
            o.hide_render = k < .2
        Z5.worm_sway(R[1], t)
        cam((lerp(-2.6, -.9, ease(u)), lerp(-4.6, -4.9, u), lerp(.7, 2.0, u)), (.1, 0, lerp(1.05, 1.45, u)), 28, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_gas(S, T):
    """Inside the dome: the alarm lamp turns, he pulls his collar over his nose."""
    milk(tgt=(0, 0, 2.1), flat=2.6, k=.55)
    W, z = machine((0, 0, 0))
    F = fizz(80, 8, ((-3, 3), (-2.0, 4), (.8, 4)), GAS, (.02, .07))
    al = K.empty("al", (.34, -.10, 2.50))
    K.prim("cylinder", "ab", K.pbr("ab", (.04, .04, .05), .3, coat=.6), al, radius=.07, depth=.04, vertices=40, bevel=.01)
    K.prim("uv_sphere", "ar", K.pbr("ar", (1, .02, .01), .1, coat=1., emit=(1, .03, .01), es=1.2), al, loc=(0, 0, -.05), scale=(.055, .055, .07), segments=32, ring_count=20)
    sp = K.light("SPOT", (0, 0, -.06), 90, (1, .03, .01), .04, None, al, 70, .6)
    sp.visible_camera = False
    G = K.light("AREA", (1.6, -1.8, 1.0), 60, GAS, 1., (0, 0, 2.1))

    def anim(t, lt, u):
        V.ember_move(F, t, ((-3, 3), (-2.0, 4), (.8, 4)), .7)
        V.walk(W, t, 0)
        sp.rotation_euler = (1.25, 0, t * 8)
        G.data.energy = 60 * (1 + .3 * math.sin(t * 7))
        k = ease(seg(lt, .1, .45))
        hands(z, HANG, ((.055, -.27, 1.40, -.9, 1.2), (-.075, -.25, 1.36, -.9, 1.2)), k, 1)
        K.face(z, brows=1, lids=.9, jaw=T.amp(t, "Z"), yaw=.16 * math.sin(t * 3), pitch=.06, blink=lt - .9)
        cam((lerp(.8, -.35, ease(u)), lerp(-2.0, -1.65, u), lerp(1.95, 2.15, u)), (0, -.1, 2.13), 33, roll=lerp(.12, -.07, u))
        return {}
    return anim


def s_who(S, T):
    """From high above: one small robot turns on the spot in a field of green bubbles."""
    h = milk(8, 32, tgt=(0, 0, .5), amp=.8)
    F = fizz(170, 9, ((-6, 6), (-4, 6), (0, 5)), GAS, (.02, .11))
    b = M5.footless()
    T1, _ = V.tower("wt", 4.2, .7, 5, V.rock("wtm", 2.), None, (-2.6, 2.6, -.2), 4, 72, 100)

    def anim(t, lt, u):
        V.ember_move(F, t, ((-6, 6), (-4, 6), (0, 5)), .6)
        a = lt * 2.6
        b.rotation_euler = (0, 0, .5 * math.sin(a))
        C.act(t, T.amp(t, "B"), look=(.8 * math.sin(a), .5), wide=.6, brow=-.6, yaw=.5 * math.sin(a), nod=-.25, arms=(1.2 + .3 * math.sin(t * 5), 1.2 - .3 * math.sin(t * 5)), blink=lt - .7)
        q = ease(u)
        cam((lerp(1.6, 2.6, q), lerp(-2.6, -4.2, q), lerp(1.8, 4.2, q)), (0, 0, lerp(.95, .7, q)), 27, roll=lerp(-.10, .08, u))
        return {}
    return anim


def bed(n=70, seed=31, box=((-4.2, 4.2), (.6, 5.5)), h=(1.3, 2.7), r=.075):
    return Z5.tubeworms(n, box, seed, h, r=r)[1]


def s_garden(S, T):
    """The curtain opens: a garden of white stems and crimson plumes, as far as the lamp reaches."""
    milk(6, 30, tgt=(0, 2, 1.4), k=1.2)
    W = bed(84, 32, ((-5, 5), (.2, 7)), (1.0, 2.6), .085)
    F = fizz(50, 5, col=(.80, .95, 1), size=(.008, .024))
    near = Z5.tubeworms(6, ((-1.9, 1.9), (-2.7, -2.4)), 8, (.5, .8), r=.06)[1]

    def anim(t, lt, u):
        V.ember_move(F, t, BX, .3)
        q = lambda p, ph: ease(seg(lt, .1 + .10 * p.y + .02 * ph, .5 + .10 * p.y + .02 * ph))
        Z5.worm_sway(W, t, q)
        Z5.worm_sway(near, t)
        cam((lerp(-1.4, .5, ease(u)), lerp(-4.6, -3.2, u), lerp(.9, 2.5, ease(u))), (lerp(-.2, .2, u), 1.5, lerp(1.5, 1.6, u)), 25, roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_rose(S, T):
    """Burghi in love: both arms round the stems, eyes closed, sniffing the biggest rose."""
    milk(tgt=(0, 0, 1.1))
    b = M5.footless()
    b.rotation_euler = (0, 0, .15)
    b.location = (0, -.35, .05)
    W = bed(26, 33, ((-2.4, 2.4), (.45, 2.2)), (1.2, 1.9))
    N = Z5.tubeworms(4, ((-.95, -.60), (-.55, -.30)), 12, (.85, 1.15), r=.055)[1] + Z5.tubeworms(4, ((.60, .95), (-.55, -.30)), 14, (.75, 1.1), r=.055)[1]

    def anim(t, lt, u):
        Z5.worm_sway(W + N, t, None, .09)
        q = .5 + .5 * math.sin(t * 2.2)
        C.act(t, T.amp(t, "B"), look=(-.7, .1), wide=.1, brow=.8, yaw=-.30, tilt=-.14 + .06 * math.sin(t * 2.2), nod=.10 * q, arms=(1.2 + .2 * q, 1.2 - .2 * q), blink=(lt - .3) if lt < .9 else 9)
        cam((lerp(-1.3, .7, ease(u)), lerp(-3.0, -2.6, u), lerp(1.3, 1.0, u)), (0, -.2, 1.10), 29, roll=lerp(.07, -.08, u))
        return {}
    return anim


def s_snap(S, T):
    """Every rose vanishes into its stem in one blink; Burghi is left hugging pipes."""
    milk(tgt=(0, 0, 1.1))
    b = M5.footless()
    b.location = (.0, -.35, .05)
    W = bed(40, 34, ((-3.0, 3.0), (.35, 3.2)), (1.1, 2.1))
    N = Z5.tubeworms(3, ((-1.0, -.62), (-.6, -.3)), 12, (.9, 1.2), r=.06)[1] + Z5.tubeworms(3, ((.62, 1.0), (-.6, -.3)), 14, (.8, 1.15), r=.06)[1]
    p = T.w(5, 2) - T.w(5) + .20
    F = fizz(70, 5, ((-3, 3), (-.8, 3), (1.0, 2.6)), (.85, .97, 1), (.008, .03))

    def anim(t, lt, u):
        Z5.worm_sway(W + N, t, lambda q_, ph: 1 - ease(seg(lt, p + .012 * ph, p + .07 + .012 * ph)))
        for o, q_, ph, v in F:
            k = seg(lt, p, p + 1.2)
            o.location = (q_.x, q_.y, q_.z + 1.3 * k * v)
            o.hide_render = lt < p or k >= 1
        k = ease(seg(lt, p + .05, p + .2))
        C.act(t, 0, look=(.6 * math.sin(lt * 9) * k, .2), wide=k, brow=lerp(.7, -1, k), yaw=.4 * math.sin(lt * 5) * k, shake=k, arms=(1.1 + .7 * k, 1.1 + .7 * k), blink=lt - .4)
        b.location.z = .05 + .16 * math.sin(PI * seg(lt, p + .05, p + .4))
        cam((lerp(1.4, -.4, u), lerp(-3.8, -3.4, u) - .3 * k, lerp(1.1, 1.6, u)), (0, 0, 1.18), 28, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_tall(S, T):
    """Burghi with a tape measure; the camera rides up one worm, past the dome, and Ziad has to look up."""
    milk(6, 30, tgt=(0, 0, 1.8))
    W, z = machine((1.05, .5, -.95), -.35)
    G = Z5.tubeworms(1, ((-.45, -.44), (.1, .11)), 3, (2.55, 2.56), r=.13)[1]
    B = bed(30, 36, ((-5, 5), (1.8, 5)), (1.0, 2.0))
    b = M5.footless()
    b.location, b.rotation_euler = (-1.20, -.45, .05), (0, 0, .85)
    tp = K.prim("cube", "tp", K.pbr("tp", (1, .78, .05), .4, coat=.4), None, loc=(-.72, -.10, 1.25), scale=(.045, .004, 1.25), size=2)
    for i in range(24):
        K.prim("cube", "tk", K.pbr("tk", (.03, .02, .02), .5), None, loc=(-.75, -.108, .1 + .1 * i), scale=(.028 if i % 5 == 0 else .014, .002, .004), size=2)

    def anim(t, lt, u):
        Z5.worm_sway(G + B, t, None, .05)
        V.walk(W, t, 0, .3)
        C.act(t, T.amp(t, "B"), look=(.5, .9), wide=.4, brow=.6, yaw=.2, nod=-.25, arms=(.5, 2.0), blink=lt - .6)
        hands(z, HANG)
        K.face(z, brows=.8, lids=.5, pitch=-.24, yaw=-.55, blink=lt - .8)
        q = ease(u)
        cam((lerp(-1.9, .1, q), lerp(-3.6, -4.6, q), lerp(.7, 2.0, q)), (lerp(-.7, .0, q), 0, lerp(1.0, 1.75, q)), 27, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_xray(S, T):
    """A doctor's glass is swung in front of the worm: no mouth, no stomach, only a soft bag of tiny lights."""
    milk(tgt=(0, 0, 1.2), k=.9)
    G = Z5.tubeworms(1, ((0, .01), (.25, .26)), 5, (2.35, 2.36), r=.16)[1]
    B = bed(34, 37, ((-5, 5), (1.6, 5)), (1.0, 2.2))
    R = K.empty("xr", (0, -.25, 1.05))
    brs = K.pbr("xb", (.95, .58, .17), .2, 1.)
    K.prim("torus", "xt", brs, R, rot=(PI / 2, 0, 0), major_radius=.74, minor_radius=.055, major_segments=128)
    K.tube("xh", [(.74, 0, 0), (1.3, -.05, -.25), (2.4, -.1, -1.0)], .04, brs, R)
    K.prim("cylinder", "xd", K.pbr("xd", (.002, .02, .05), .25, coat=.6, emit=(.0, .06, .13), es=1.), R, rot=(PI / 2, 0, 0), radius=.73, depth=.03, vertices=128)
    gh = K.pbr("xg", (.25, .75, 1), .3, emit=(.20, .70, 1), es=.75, alpha=.55)
    K.tube("xw", [(-.02, -.03, -.70), (.03, -.03, -.3), (-.02, -.03, .2), (.0, -.03, .70)], .20, gh, R, (.8, 1.05, 1.05, 1)).scale = (1, .08, 1)
    r = random.Random(3)
    dm = K.pbr("xs", (1, .75, .2), .3, emit=(1, .60, .12), es=2.2)
    D = []
    for i in range(130):
        z = r.uniform(-.62, .62)
        D.append((K.prim("uv_sphere", "xq", dm, R, loc=(r.gauss(0, .06), -.065, z), scale=(r.uniform(.008, .017),) * 3, segments=12, ring_count=8), r.uniform(0, 7)))
    p = T.w(7, 3) - T.w(7) + .3

    def anim(t, lt, u):
        Z5.worm_sway(G + B, t, None, .05)
        q = ease(seg(lt, .05, .55))
        R.location = (lerp(2.6, .0, q), -.25, lerp(.6, 1.05, q) + .32 * (1 - ease(seg(lt, p - .15, p + .35))))
        R.rotation_euler = (0, lerp(.5, 0, q), .06 * math.sin(t * 2))
        for o, ph in D:
            o.location.x += .0012 * math.sin(t * 3 + ph)
        cam((lerp(-1.3, .5, ease(u)), lerp(-3.9, -3.2, u), lerp(1.6, 1.2, u)), (lerp(.2, .1, u), 0, 1.30), 28, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_waiter(S, T):
    """Restaurant on the sea floor: candle, white cloth, a waiter with a bow tie, and guests without mouths."""
    milk(6, 28, tgt=(0, 0, 1.0), k=.85)
    cl, gold, red = K.pbr("tc", (.93, .92, .88), .7, bump=.1, bscale=20), K.pbr("tg", (1, .70, .2), .2, 1.), K.pbr("tr", (.75, .01, .02), .4, coat=.4)
    N = 96
    v = []
    for j, (r, z) in enumerate(((0.001, .74), (.62, .74), (.66, .70), (.70, .45), (.78, .14))):
        for i in range(N):
            a = 2 * PI * i / N
            q = r * (1 + (.07 * math.sin(a * 11) * max(0, j - 1) / 3))
            v.append((q * math.cos(a), q * math.sin(a), z))
    K.mesh("cloth", v, [(j * N + i, j * N + (i + 1) % N, (j + 1) * N + (i + 1) % N, (j + 1) * N + i) for j in range(4) for i in range(N)], cl, None, loc=(.75, .1, 0))
    for x in (.45, 1.05):
        K.prim("cylinder", "pl", K.pbr("pl", (.95, .95, .97), .15, coat=1.), None, loc=(x, -.12, .755), radius=.17, depth=.02, vertices=64, bevel=.008)
    K.prim("cylinder", "cd", K.pbr("cd", (.95, .90, .75), .4, sss=.4), None, loc=(.75, .22, .88), radius=.028, depth=.26, vertices=32)
    fl = K.prim("uv_sphere", "cf", K.pbr("cf", (1, .6, .1), .3, emit=(1, .50, .08), es=6), None, loc=(.75, .22, 1.07), scale=(.022, .022, .055), segments=20, ring_count=14)
    K.light("POINT", (.75, .1, 1.15), 14, (1, .6, .2), .1)
    G = Z5.tubeworms(1, ((.10, .11), (.50, .51)), 3, (1.40, 1.41), r=.085)[1] + Z5.tubeworms(1, ((1.42, 1.43), (.45, .46)), 6, (1.55, 1.56), r=.085)[1]
    B = bed(34, 38, ((-5, 5), (2.0, 5.5)), (1.0, 2.2))
    b = M5.footless()
    b.location, b.rotation_euler = (-.70, -.45, .05), (0, 0, .75)
    O = bpy.data.objects
    tie = K.empty("tie", (0, -.215, .44), O["b_body"])
    for s in (-1, 1):
        K.prim("cone", "tw", red, tie, loc=(s * .055, 0, 0), rot=(0, -s * PI / 2, 0), radius1=.050, radius2=.012, depth=.09, vertices=24)
    K.prim("uv_sphere", "tn", red, tie, scale=(.02,) * 3, segments=16, ring_count=12)
    tray = K.empty("tray", (0, 0, -.13), O["b_hand.1"])
    K.prim("cylinder", "ty", gold, tray, radius=.23, depth=.02, vertices=72, bevel=.008)
    dm = K.prim("uv_sphere", "dm", gold, tray, loc=(0, 0, 0), scale=(.17, .17, .16), segments=48, ring_count=32)

    def anim(t, lt, u):
        Z5.worm_sway(G + B, t, None, .07)
        fl.scale.z = .055 * (1 + .25 * math.sin(t * 17))
        k = ease(seg(lt, .1, .6))
        a = lerp(.3, 1.5, k)
        C.act(t, T.amp(t, "B"), look=(.7 * math.sin(t * 2.3), .2), wide=.2, brow=lerp(.9, -.4, ease(seg(lt, 1.6, 2.1))), yaw=.35 * math.sin(t * 2.3), nod=.12 * k, arms=(.2, a), blink=lt - 1.2)
        tray.rotation_euler = (a, 0, 0)
        q = ease(u)
        cam((lerp(-2.0, 1.3, q), lerp(-3.9, -3.7, u), lerp(1.9, 1.25, q)), (lerp(.1, .25, u), 0, 1.0), 27, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_1977(S, T):
    """The white submarine drops in over the garden, its lamps sweeping the plumes."""
    milk(8, 40, tgt=(0, 2, 2.0), k=1.1)
    W = bed(74, 39, ((-6, 6), (-.6, 6)), (.9, 2.0))
    R, P = M3.alvin()
    R.scale = (.9,) * 3
    L = [K.light("SPOT", (s * .55, -1.55, .92), 900, (1, .92, .72), .06, None, R, 34, .4) for s in (-1, 1)]
    for l in L:
        l.visible_camera = False
    F = fizz(50, 5, ((-5, 5), (-3, 6), (0, 5)), (.85, .97, 1), (.008, .024))

    def anim(t, lt, u):
        V.ember_move(F, t, ((-5, 5), (-3, 6), (0, 5)), .3)
        Z5.worm_sway(W, t, None, .07)
        q = ease(seg(u, 0, .9))
        R.location = (lerp(2.8, .5, q), lerp(5.0, 2.2, q), lerp(5.4, 3.35, q))
        R.rotation_euler = (.10, .03 * math.sin(t * 1.4), lerp(.55, -.12, q))
        P.rotation_euler = (0, t * 9, 0)
        for i, l in enumerate(L):
            l.rotation_euler = (1.05 + .10 * math.sin(t * 1.1 + i), 0, .25 * math.sin(t * .9 + i * 2))
        cam((lerp(-3.4, -1.2, u), lerp(-4.4, -5.2, u), lerp(.9, 1.9, q)), (lerp(.5, .2, q), 1.6, lerp(2.7, 2.35, q)), 25, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_chairs(S, T):
    """Three seats inside the ship: two hold hammers and rocks, the third a butterfly net and nobody."""
    K.world((.05, .035, .025), 1)
    wall = K.pbr("cw", (.10, .30, .32), .85, bump=.08, bscale=4)
    fl_ = K.pbr("cf", (.10, .05, .03), .35, coat=.5, bump=.2, bscale=18)
    red, stl, brs = K.pbr("cr", (.72, .07, .03), .45, coat=.35), K.pbr("cs", (.60, .63, .66), .22, 1.), K.pbr("cb", (.95, .58, .17), .2, 1.)
    K.prim("cube", "w", wall, None, loc=(0, 1.9, 2), scale=(7, .1, 3), size=2)
    K.prim("cube", "f", fl_, None, loc=(0, 0, -.1), scale=(7, 5, .1), size=2)
    for x in (-1.6, 0, 1.6):                                   # portholes with the blue sea behind them
        K.prim("torus", "pr", brs, None, loc=(x, 1.78, 2.05), rot=(PI / 2, 0, 0), major_radius=.36, minor_radius=.06, major_segments=72)
        K.prim("cylinder", "pg", K.pbr("pg", (.05, .4, .5), .1, emit=(.15, .75, .95), es=.9), None, loc=(x, 1.81, 2.05), rot=(PI / 2, 0, 0), radius=.34, depth=.03, vertices=72)
    for x in (-1.6, 0, 1.6):
        K.prim("cylinder", "cl", stl, None, loc=(x, .5, .28), radius=.05, depth=.56, vertices=32)
        K.prim("cylinder", "cf", stl, None, loc=(x, .5, .03), radius=.30, depth=.05, vertices=56, bevel=.015)
        K.prim("cube", "ct", red, None, loc=(x, .5, .62), scale=(.40, .38, .08), bevel=.07, size=2)
        K.prim("cube", "cb", red, None, loc=(x, .92, 1.10), rot=(-.12, 0, 0), scale=(.38, .07, .44), bevel=.06, size=2)
    rk = [K.pbr("r%d" % i, c, .6, bump=.6, bscale=5) for i, c in enumerate(((.24, .10, .05), (.12, .14, .16), (.50, .36, .14)))]
    r = random.Random(4)
    for x in (-1.6, 0):                                         # geologists: rocks and a hammer each
        for i in range(6):
            o = K.prim("ico_sphere", "rk", rk[i % 3], None, loc=(x + r.uniform(-.2, .2), .42 + r.uniform(-.15, .15), .80 + .10 * (i // 3)), subdivisions=4)
            q = r.uniform(.09, .15)
            for v in o.data.vertices:
                v.co *= q * (1 + .45 * K.fbm(v.co.x * 1.4 + i, v.co.y * 1.4 + x, v.co.z * 1.4, 4))
        H = K.empty("hm", (x + .30, .20, .86))
        H.rotation_euler = (.35, .5, .4)
        K.prim("cylinder", "hh", K.pbr("wd", (.50, .24, .08), .5, coat=.3), H, loc=(0, 0, .12), radius=.026, depth=.62, vertices=24)
        K.prim("cube", "hd", stl, H, loc=(0, 0, .45), scale=(.15, .035, .045), bevel=.014, size=2)
        K.prim("uv_sphere", "ht", K.pbr("hy", (1, .62, .04), .3, coat=.7), None, loc=(x, .97, 1.58), scale=(.23, .27, .17), segments=48, ring_count=32)
    N = K.empty("net", (1.86, .55, .70))                        # the biologist's net leans on an empty seat
    K.prim("cylinder", "ns", K.pbr("wd2", (.60, .32, .12), .5, coat=.3), N, loc=(0, 0, .45), radius=.022, depth=1.5, vertices=20)
    K.prim("torus", "nr", stl, N, loc=(0, 0, 1.38), rot=(PI / 2, 0, 0), major_radius=.21, minor_radius=.016, major_segments=56)
    K.prim("cone", "nc", K.pbr("nn", (.95, .95, .9), .6, alpha=.45), N, loc=(0, .22, 1.38), rot=(-PI / 2, 0, 0), radius1=.21, radius2=.03, depth=.44, vertices=48, end_fill_type="NOTHING")
    sp = K.light("SPOT", (1.6, -1.2, 4.2), 0, (1, .92, .75), .1, (1.6, .5, .6), None, 30, .35)
    sp.visible_camera = False
    A = K.light("AREA", (-2.5, -3.5, 3.6), 170, (1, .90, .76), 1.6, (-.4, .5, .9))
    K.light("AREA", (3.5, -1.5, 2.6), 70, (.3, .85, 1), 1.4, (0, .5, .9))
    p = T.w(9, 7) - T.w(9, 4) + .1

    def anim(t, lt, u):
        k = ease(seg(lt, p - .15, p + .15))
        sp.data.energy = 900 * k
        A.data.energy = lerp(170, 95, k)
        N.rotation_euler = (.06 * math.sin(t * 1.3), .10 + .05 * math.sin(t * 1.6), 0)
        q = ease(seg(lt, 0, p + .5))
        cam((lerp(-2.3, 1.0, q), lerp(-3.0, -3.3, u), lerp(1.7, 1.45, u)), (lerp(-1.35, 1.35, q), .5, lerp(.95, 1.12, q)), 29, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_bucket(S, T):
    """Burghi with a wriggling catch in his arms and nowhere to put it."""
    milk(tgt=(0, 0, 1.0))
    B = bed(40, 41, ((-4, 4), (1.0, 5)), (1.0, 2.1))
    b = M5.footless()
    cr = Z5.yeti("bk", 7)
    cr["root"].scale = (.42,) * 3
    sn = Z5.snail("bs")
    sn["root"].scale = (.34,) * 3

    def anim(t, lt, u):
        Z5.worm_sway(B, t, None, .07)
        w = math.sin(t * 7)
        C.act(t, T.amp(t, "B"), look=(.8 * math.sin(t * 3.4), .1 - .4 * abs(w)), wide=.5, brow=-.7, yaw=.45 * math.sin(t * 3.4), tilt=.10 * w, arms=(1.35 + .12 * w, 1.35 - .12 * w), blink=lt - .7)
        b.location, b.rotation_euler = (.10 * w, 0, .05), (0, .07 * w, 0)
        cr["root"].location, cr["root"].rotation_euler = (.10 * w - .02, -.44, .74 + .03 * w), (0, .25 * w, .15)
        Z5.yeti_dance(cr, t, 5, 1.3, 0, (.3, .5), .6, lt - .5, up=.8)
        sn["root"].location, sn["root"].rotation_euler = (.06 * w, 0, 1.62 + .03 * abs(w)), (0, .12 * w, .4)
        Z5.snail_move(sn, t, .0, (math.sin(t * 2), .2), .6, 9)
        cam((lerp(1.0, -.8, ease(u)), lerp(-3.4, -3.0, u), lerp(1.0, 1.45, u)), (0, -.1, 1.08), 27, roll=lerp(.09, -.08, u))
        return {}
    return anim


def jar(x, y, z, r, h, seed, what, lid=(.95, .58, .17), liq=(.80, .92, .95), root=None):
    """A glass jar with something in it. Returns its empty."""
    R = K.empty("jar", (x, y, z), root)
    g = K.pbr("jg", (.92, .98, 1), .03, coat=1., alpha=.05)
    K.prim("cylinder", "jb", g, R, loc=(0, 0, h / 2), radius=r, depth=h, vertices=72, bevel=r * .16)
    K.prim("cylinder", "jw", K.pbr("jw%d" % seed, liq, .05, alpha=.07), R, loc=(0, 0, h * .44), radius=r * .93, depth=h * .84, vertices=72, bevel=r * .1)
    K.prim("cylinder", "jl", K.pbr("jl%d" % seed, lid, .25, .8, coat=.4), R, loc=(0, 0, h + .04), radius=r * .94, depth=.13, vertices=72, bevel=.02)
    K.prim("torus", "jr", K.pbr("jl%d" % seed, lid, .25, .8, coat=.4), R, loc=(0, 0, h - .02), major_radius=r * .93, minor_radius=.02, major_segments=72)
    K.prim("cube", "js", K.pbr("js", (1, 1, 1), .1, emit=(1, 1, 1), es=.6, alpha=.30), R, loc=(-r * .62, -r * .80, h * .52), rot=(0, 0, -.66), scale=(r * .035, .003, h * .30), bevel=.002, size=2)
    I = K.empty("in", (0, 0, h * .42), R)
    rnd = random.Random(seed)
    if what == "worm":
        w = K.pbr("iw", (.93, .86, .74), .4, coat=.4, sss=.2)
        d = K.pbr("ir", (.85, .01, .02), .3, coat=.6, emit=(.8, 0, .01), es=.2)
        for k in range(3):
            a = 2 * PI * k / 3
            q = r * .42
            K.tube("it", [(q * math.cos(a), q * math.sin(a), -h * .36), (q * .5 * math.cos(a + 1), q * .5 * math.sin(a + 1), 0), (q * math.cos(a + .5), q * math.sin(a + .5), h * .16)], r * .12, w, I)
            K.prim("uv_sphere", "ip", d, I, loc=(q * math.cos(a + .5), q * math.sin(a + .5), h * .28), scale=(r * .15, r * .15, h * .13), segments=32, ring_count=20)
    elif what == "crab":
        Y = Z5.yeti("jy%d" % seed, seed)
        Y["root"].parent = I
        Y["root"].location, Y["root"].scale = (0, 0, -h * .30), (r * .78,) * 3
        Z5.yeti_dance(Y, 1.3, 1, .4, 0, (0, .3), .7, 9, up=.9)
    elif what == "snail":
        Y = Z5.snail("jn%d" % seed)
        Y["root"].parent = I
        Y["root"].location, Y["root"].scale = (0, 0, -h * .34), (r * .72,) * 3
        Z5.snail_move(Y, 1., 0, (.2, .4), .8, 9)
    else:                                                       # ordinary cucumbers
        c = K.pbr("ic", (.12, .30, .03), .35, coat=.6, bump=.7, bscale=16, col2=(.30, .48, .08))
        for k in range(6):
            a = 2 * PI * k / 6
            K.prim("uv_sphere", "ik", c, I, loc=(r * .50 * math.cos(a), r * .50 * math.sin(a), rnd.uniform(-.06, .06) * h), rot=(rnd.uniform(-.2, .2), rnd.uniform(-.2, .2), 0), scale=(r * .22, r * .22, h * .34), segments=32, ring_count=24)
    return R


def shelf(col=(.42, .18, .06)):
    """A cupboard shelf in lamp light."""
    K.world((.05, .035, .03), 1)
    wd = K.pbr("sw", col, .45, coat=.4, bump=.25, bscale=3, col2=(col[0] * .5, col[1] * .45, col[2] * .4), cscale=2)
    K.prim("cube", "s1", wd, None, loc=(0, .1, -.06), scale=(5, .75, .06), bevel=.02, size=2)
    K.prim("cube", "s2", K.pbr("sb", (.03, .16, .18), .95), None, loc=(0, .86, 1.5), scale=(5, .05, 3), size=2)
    K.prim("cube", "s3", wd, None, loc=(0, .1, 2.35), scale=(5, .75, .06), bevel=.02, size=2)
    K.light("AREA", (-2.2, -3.4, 2.9), 190, (1, .90, .74), 1.3, (0, 0, .7))
    K.light("AREA", (2.9, -2.0, 1.2), 90, (.30, .80, 1), 1.2, (0, 0, .7))
    K.light("AREA", (0, .70, 1.9), 26, (1, .55, .2), 1.4, (0, .3, .4))


def s_vodka(S, T):
    """A square bottle tips; the clear stuff pours into a jar and the crab inside looks up, delighted."""
    shelf()
    J = jar(.15, -.05, 0, .52, 1.15, 5, "crab")
    jar(-1.35, .15, 0, .44, 1.0, 6, "worm")
    jar(1.55, .15, 0, .44, 1.0, 7, "snail")
    for o in list(J.children):
        if o.name.startswith(("jl", "jr")):
            o.hide_render = True
    B = K.empty("bt", (.95, -.05, 1.75))
    g = K.pbr("bg", (.75, .93, 1), .03, coat=1., alpha=.30)
    K.prim("cube", "b1", g, B, loc=(0, 0, .42), scale=(.19, .19, .40), bevel=.06, size=2)
    K.prim("cylinder", "b2", g, B, loc=(0, 0, -.10), radius=.065, depth=.36, vertices=48, bevel=.01)
    K.prim("cube", "b3", K.pbr("bl", (.80, .03, .03), .4, coat=.4), B, loc=(0, 0, .44), scale=(.195, .195, .20), bevel=.055, size=2)
    K.prim("ico_sphere", "b4", K.pbr("bs", (1, .85, .5), .2, .9), B, loc=(-.02, -.198, .44), scale=(.10, .012, .10), subdivisions=1)
    W = K.pbr("pw", (.75, .95, 1), .02, coat=1., alpha=.55, emit=(.6, .9, 1), es=.25)
    D = V.drops(26, W)

    def anim(t, lt, u):
        k = ease(seg(lt, .0, .30))
        B.rotation_euler = (0, lerp(PI, PI * .66 + PI * 0, 0) * 0 + lerp(.3, 1.15, k), 0)
        B.location = (lerp(1.5, .78, k), -.05, lerp(2.3, 1.62, k))
        m = B.matrix_basis @ Vector((0, 0, -.28))
        for i, o in enumerate(D[0] if isinstance(D, tuple) else D):
            o = o[0] if isinstance(o, (tuple, list)) else o
            q = (i / 26 + t * 1.7) % 1
            o.location = (m.x - .25 * q, m.y, m.z - (m.z - .85) * q * q)
            o.scale = (.035, .035, .06)
            o.hide_render = lt < .28
        cam((lerp(-1.1, .8, ease(u)), lerp(-3.3, -2.9, u), lerp(1.1, 1.6, u)), (.25, 0, lerp(.8, 1.0, u)), 28, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_pickle(S, T):
    """The larder: cucumbers, cucumbers, worm, crab, cucumbers. Burghi behind the jars, his eye huge in the glass."""
    shelf((.50, .20, .05))
    K.prim("cube", "ct", K.pbr("cc", (.90, .20, .06), .5), None, loc=(0, -.25, .004), scale=(2.9, .42, .006), size=2)
    x = -2.3
    for i, k in enumerate(("cuke", "worm", "gap", "crab", "cuke", "snail")):
        if k != "gap":
            jar(x, -.10, .01, .38, .92 + .10 * (i % 2), 20 + i, k, [(.85, .06, .03), (.95, .58, .17), (.05, .35, .20)][i % 3], (.75, .85, .45) if k == "cuke" else (.80, .92, .95))
        x += .92
    b = C.robot()
    b.location, b.rotation_euler = (-.46, .12, -.42), (0, 0, 0)

    def anim(t, lt, u):
        C.act(t, T.amp(t, "B"), look=(.9 * math.sin(lt * 2.6), -.1), wide=.6, brow=.4, yaw=.5 * math.sin(lt * 2.6), tilt=.10 * math.sin(t * 3), nod=.05, arms=(1.0, 1.0), blink=lt - 1.0)
        b.location.x = -.46 + .05 * math.sin(lt * 2.6)
        cam((lerp(-2.4, 1.0, ease(u)), lerp(-3.0, -3.3, u), lerp(.8, 1.15, u)), (lerp(-1.2, .3, ease(u)), 0, .66), 28, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_sun(S, T):
    """From the bright skin of the sea straight down, until the last blue is gone."""
    K.world((.01, .09, .16), 1)
    K.Fog(6, 46, (.012, .11, .19), .7)
    N, m = 150, K.pbr("wv", (.06, .42, .55), .06, coat=1., emit=(.10, .65, .80), es=.35, alpha=.9)
    v = [(-14 + 28 * i / (N - 1), -4 + 26 * j / (N - 1), .25 * K.fbm(i * .10, j * .10, 3) * max(.04, 1 - j / 60)) for j in range(N) for i in range(N)]
    K.mesh("skin", v, [(j * N + i, j * N + i + 1, (j + 1) * N + i + 1, (j + 1) * N + i) for j in range(N - 1) for i in range(N - 1)], m, None)
    V.glow("sn", (1, .90, .55), 3.2, (0, 15, 2.2), (5, 1, 5))
    V.glow("s2", (.35, .85, 1), .8, (0, 17, -1), (22, 1, 16))
    bm = K.beam_mat("sb", (.75, .95, 1), .16)
    for k in range(9):
        a = -.55 + 1.1 * k / 8
        o = K.prim("cone", "ry", bm, None, loc=(9 * math.tan(a), 10 + (k % 3), -8), rot=(0, -a, 0), radius1=1.1 + .3 * (k % 2), radius2=.10, depth=18, vertices=40, end_fill_type="NOTHING")
    r = random.Random(2)
    fm = [K.pbr("ff%d" % i, c, .3, .5, coat=.5) for i, c in enumerate(((1, .55, .08), (.95, .90, .75), (.10, .65, .85)))]
    Q = []
    for i in range(70):
        e = K.empty("fi", (r.uniform(-5, 5), r.uniform(3, 9), r.uniform(-9, -1.0)))
        K.prim("uv_sphere", "fb", fm[i % 3], e, scale=(.20, .045, .085), segments=24, ring_count=16)
        K.prim("cone", "ft", fm[i % 3], e, loc=(-.24, 0, 0), rot=(0, PI / 2, 0), scale=(1, .25, 1), radius1=.10, radius2=.01, depth=.14, vertices=16)
        Q.append((e, e.location.copy(), r.uniform(0, 7), r.uniform(.5, 1.1)))
    K.light("AREA", (0, -1, 5), 900, (1, .97, .85), 4, (0, 5, -4))
    K.light("AREA", (0, -5, -5), 700, (.8, .95, 1), 5, (0, 6, -5))

    def anim(t, lt, u):
        for e, p, ph, vv in Q:
            e.location = (((p.x + 5 + t * vv) % 10) - 5, p.y, p.z + .15 * math.sin(t * 2 + ph))
            e.rotation_euler = (0, 0, .25 * math.sin(t * 9 * vv + ph))
        q = u ** 1.6
        z = lerp(.9, -11, q)
        cam((lerp(-1.0, .6, u), -4.5, z), (lerp(0, .3, u), 6, z + lerp(.6, 1.2, u)), 24, roll=lerp(-.05, .10, u))
        return {}
    return anim


def s_deep(S, T):
    """Two thousand five hundred metres lower: no sun at all, and the garden is in full bloom."""
    milk(5, 24, tgt=(0, .5, 1.4), k=.55)
    W = bed(64, 43, ((-4, 4), (-.3, 5)), (1.0, 2.5), .08)
    F = fizz(60, 5, col=(.85, .97, 1), size=(.008, .022))
    Y = Z5.yeti("dy", 4)
    Y["root"].location, Y["root"].scale = (-.9, -1.1, .10), (.7,) * 3

    def anim(t, lt, u):
        V.ember_move(F, t, BX, -.25)
        Z5.worm_sway(W, t, lambda p, ph: .75 + .25 * math.sin(t * 1.6 + p.x), .08)
        Z5.yeti_dance(Y, t, 1.6, .7, 0, (.2, .5), .2, lt - .9, up=.3)
        cam((lerp(2.2, -.3, ease(u)), lerp(-4.6, -3.8, u), lerp(3.6, 1.2, ease(u))), (0, .4, lerp(1.0, 1.35, u)), 26, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_never(S, T):
    """Burghi whispers it so they do not hear; then his lamp gives up and the picture goes with it."""
    K.world((.004, .008, .012), 1)
    K.Fog(5, 20, (.010, .030, .042), .8)
    V.ground(21., (60, 60), 180, (.055, .060, .065), (.24, .11, .05), 0, .4, 3.)
    W = bed(38, 44, ((-3, 3), (.5, 3.4)), (1.2, 2.2))
    N = Z5.tubeworms(3, ((.45, 1.0), (-.6, -.2)), 12, (1.15, 1.5), r=.06)[1]
    b = M5.footless()
    b.location, b.rotation_euler = (-.35, -.45, .05), (0, 0, .35)
    A = [(K.light("AREA", (-2.0, -3.2, 3.0), 170, (1, .90, .72), .9, (0, 0, 1.1)), 170), (K.light("AREA", (2.8, 1.6, 2.4), 130, (.30, .80, 1), 1.4, (0, 0, 1.1)), 130)]
    p = T.dur - T.w(14) + .3

    def anim(t, lt, u):
        Z5.worm_sway(W + N, t, None, .06)
        k = 1.
        if lt > p - 1.15:
            q = lt - (p - 1.15)
            k = (.35 + .65 * (math.sin(q * 38) > -.2)) if q < .45 else max(0, 1 - (q - .45) / .15)
        for l, e in A:
            l.data.energy = e * k
        C.act(t, T.amp(t, "B"), look=(.8, .3) if lt < p - 1.1 else (0, .7), wide=.1 if lt < p - 1.1 else .8, brow=.5, yaw=.40, tilt=.12, nod=.05, arms=(.3, 2.0), blink=lt - .8)
        for s in (-1, 1):                                       # the eyes go last
            pass
        cam((lerp(-1.0, .3, ease(u)), lerp(-3.1, -2.6, u), lerp(1.0, 1.25, u)), (.05, -.2, 1.10), 29, roll=lerp(-.07, .06, u))
        return {}
    return anim
