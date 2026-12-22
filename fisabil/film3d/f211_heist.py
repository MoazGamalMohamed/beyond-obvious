"""FILM 2, scene 11: the chase. One masked drop goes into the rock clean, meets the fire, and comes out rich.

Lines: 0 Z come, we chase a drop | 1 Z it goes down the cracks, cold, innocent | 2 B like all thieves | 3 Z then it nears the fire, and its temper changes | 4 B what is it doing | 5 Z it steals iron and copper from the rock | 6 B and the rock does not scream |
7 Z the rock is silent, always | 8 B and this shiny thing | 9 Z and gold | 10 B gold! | 11 Z then it flees upward with all it stole | 12 B and where does it hide it | 13 Z it does not hide it, it hits the cold and the loot falls from its hands |
14 B so these towers | 15 Z all loot, this city was built by a thief | 16 B and my screws | 17 Z this water is sour, it eats iron, and you are iron | 18 B I was bathing in the thief's mouth | 19 Z look at the wall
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
    import f210_under as M9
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
FULL = ("s_flee",)
SOURCES = [(3, 3, "NOAA Ocean Exploration"), (5, 5, "NOAA Ocean Exploration"), (9, 9, "NOAA Ocean Exploration"), (13, 13, "NOAA Ocean Service"), (17, 17, "NOAA Ocean Exploration")]
COLD, FIRE, GOLD = (.06, .42, 1), (1, .26, .02), (1, .62, .10)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_chase)), dict(t0=w(1) - .3, f=live(s_down)), dict(t0=w(1, 4) - .3, f=live(s_halo)), dict(t0=w(2) - .3, f=live(s_detective)), dict(t0=w(3) - .3, f=live(s_fire)),
            dict(t0=w(3, 4) - .25, f=live(s_temper)), dict(t0=w(4) - .25, f=live(s_peep)), dict(t0=w(5) - .3, f=live(s_steal)), dict(t0=w(6) - .3, f=live(s_scream)), dict(t0=w(7) - .3, f=live(s_silent)),
            dict(t0=w(8) - .3, f=live(s_shiny)), dict(t0=w(9) - .25, f=live(s_gold)), dict(t0=w(10) - .15, f=live(s_gold2)), dict(t0=w(11) - .3, f=live(s_flee)), dict(t0=w(12) - .3, f=live(s_where)),
            dict(t0=w(13) - .3, f=live(s_cold)), dict(t0=w(13, 4) - .3, f=live(s_spill)), dict(t0=w(14) - .3, f=live(s_look)), dict(t0=w(15) - .3, f=live(s_grow)), dict(t0=w(15, 2) - .3, f=live(s_built)),
            dict(t0=w(16) - .3, f=live(s_mine)), dict(t0=w(17) - .25, f=live(s_acid)), dict(t0=w(17, 5) - .3, f=live(s_iron)), dict(t0=w(18) - .3, f=live(s_bath)), dict(t0=w(19) - .3, f=live(s_wall))]


def vein(seed=71, heat=0., k=1., tgt=(0, 0, .8), gold=.07, slope=0., hot=None):
    """Inside a crack of the rock: tight, high, metal specks everywhere. heat 0 = blue and cold, 1 = next to the magma."""
    a = Vector(COLD).lerp(Vector(FIRE), heat)
    K.world(tuple(.02 * c for c in a), 1)
    K.Fog(4, 17, tuple(.17 * c for c in a), .85)
    V.glow("v1", tuple(a), 1.05 * k, (0, 13.5, 1.2), (9, 1, 7))
    m = V.rock("vn", (5. * heat ** 2) if hot is None else hot, (.075, .050, .045), (.28, .14, .06), gold)
    N, L = 150, 14.
    fl = lambda x, y: .10 * K.fbm(x * .9, y * .9, seed) + .06 * abs(K.fbm(x * 3, y * 3, seed + 2)) + slope * x
    v = [(-L / 2 + L * i / (N - 1), -3 + 15 * j / (N - 1)) for j in range(N) for i in range(N)]
    f = [(j * N + i, j * N + i + 1, (j + 1) * N + i + 1, (j + 1) * N + i) for j in range(N - 1) for i in range(N - 1)]
    K.mesh("vf", [(x, y, fl(x, y)) for x, y in v], f, m, None)
    for s in (-1, 1):                                          # two leaning walls that wind away
        w = []
        for j in range(N):
            for i in range(N):
                y, z = -.6 + 13 * i / (N - 1), -.6 + 7 * j / (N - 1)
                x = s * (2.35 + .25 * z * (-1 if s > 0 else 1) * 0 - .22 * z) + .9 * math.sin(y * .55 + seed) * min(1, y / 4 if y > 0 else 0) + .55 * K.fbm(y * .8, z * .8, seed + 9 * s) + .20 * abs(K.fbm(y * 2.6, z * 2.6, seed + s))
                w.append((x, y, z + slope * x))
        K.mesh("vw", w, f if s < 0 else [q[::-1] for q in f], m, None)
    K.light("AREA", (-1.4, -3.6, 2.8), 150 * k, (1, .95, .88), 1.2, tgt)
    K.light("AREA", (1.7, 1.6, 2.6), 150 * k, tuple(a), 1.2, tgt)
    K.light("AREA", (-1.6, 2.2, .8), 90 * k, GOLD, 1.2, tgt)
    return fl, V.embers(60, ((-2.4, 2.4), (-1.6, 6), (0, 3.4)), 9, tuple(a.lerp(Vector((1, 1, 1)), .25)), (.004, .012), 5.)


def dust(E, t, v=.2):
    V.ember_move(E, t, ((-2.4, 2.4), (-1.6, 6), (0, 3.4)), v)


def sneak(D, t, fl, x, y, rz, s=1., step=5.):
    """Tiptoe: hop, stop, look."""
    h = abs(math.sin(t * step))
    D["root"].location = (x, y, fl(x, y) + .02 + .13 * s * h)
    D["root"].rotation_euler = (0, .10 * math.sin(t * step), rz)
    return h


def s_chase(S, T):
    """The masked drop bolts into a crack; the walking machine, shrunk to the size of a toy, gallops after it."""
    fl, E = vein(71, .0, 1.1)
    D = Z6.drop()
    D["root"].scale = (.8,) * 3
    W, z, b = M2.ride()
    V.stow(W)
    W["root"].scale = (.55,) * 3

    def anim(t, lt, u):
        dust(E, t)
        h = sneak(D, t, fl, lerp(-.75, -.95, u), lerp(-1.3, 1.9, u), PI + .3, .8, 9)
        Z6.drop_act(D, t, 0, 0, (0, 0), .4, 9, 0, (.8 * h, .8 - .8 * h), 1, .10 * (1 - h))
        y = lerp(-3.0, .6, ease(u))
        W["root"].location = (lerp(.25, .1, u), y, fl(.1, y) + .02)
        W["root"].rotation_euler = (0, 0, PI + .12 * math.sin(t * 4))
        V.walk(W, t * 1.6, 1.)
        hands(z, HANG)
        K.face(z, brows=.5, lids=.3)
        C.act(t, 0, look=(0, .2), wide=.3, brow=.6, arms=(1.2, 1.2))
        cam((lerp(-1.5, -.5, ease(u)), lerp(-4.6, -3.0, u), lerp(1.0, 2.0, u)), (.1, lerp(0, 1.6, u), .75), 27, roll=lerp(.12, -.08, u))
        return {}
    return anim


def s_down(S, T):
    """Down a steep crack it goes, hopping from ledge to ledge, humming."""
    fl, E = vein(72, .05, 1., slope=-.42)
    D = Z6.drop()

    def anim(t, lt, u):
        dust(E, t, -.3)
        x = lerp(-1.6, 1.3, u)
        h = sneak(D, t, fl, x, lerp(-.2, -.5, u), .55, 1., 5.5)
        Z6.drop_act(D, t, 0, 0, (.5, -.5), .1, (lt + .3) % 1.7, 0, (.9 * h, .3 + .6 * h), .6, .16 * (1 - h) - .05)
        cam((lerp(-1.9, .4, ease(u)), lerp(-3.7, -3.9, u), lerp(1.9, .8, u)), (lerp(-1.0, .9, u), 0, lerp(1.15, .25, u)), 28, roll=lerp(-.12, .10, u))
        return {}
    return anim


def s_halo(S, T):
    """Innocent: hands behind its back, eyes to heaven, a halo on a wire."""
    fl, E = vein(73, .05, .9)
    D = Z6.drop()
    D["root"].scale = (1.2,) * 3
    H = K.empty("halo", (.08, -.05, 1.62), D["body"])
    K.prim("torus", "hl", K.pbr("hl", (1, .85, .4), .2, 1., emit=(1, .75, .25), es=1.8), H, major_radius=.20, minor_radius=.022, major_segments=64)
    K.tube("hw", [(0, .20, 0), (.02, .34, -.4), (0, .30, -.95)], .006, K.pbr("hw", (.6, .6, .62), .3, 1.), H)
    p = T.w(2) - T.w(1, 4) - .1

    def anim(t, lt, u):
        dust(E, t, -.1)
        sneak(D, t, fl, 0, -.2, .12, 1.2, 0)
        D["root"].rotation_euler = (0, .07 * math.sin(t * 3), .12 + .12 * math.sin(t * 1.5))
        H.rotation_euler = (.20 + .08 * math.sin(t * 5), .10 * math.sin(t * 4), 0)
        s_ = seg(lt, p - .55, p - .35)                         # one quick glance sideways gives it away
        Z6.drop_act(D, t, 0, 0, (lerp(.1, .95, s_), lerp(.9, .0, s_)), .1, lt - .55, 0, (-.9, -.9), .3)
        cam((lerp(1.0, -.4, ease(u)), lerp(-3.0, -2.5, u), lerp(.6, 1.1, u)), (.02, -.1, lerp(1.02, 1.10, u)), 28, roll=lerp(.07, -.07, u))
        return {}
    return anim


def s_detective(S, T):
    """Burghi in a deerstalker behind a rock, one eye enormous in a magnifying glass."""
    fl, E = vein(74, .15, .9, (0, -.6, .9))
    b = M5.footless()
    b.location = (0, -.50, 0)
    HD = bpy.data.objects["b_head"]
    tw = K.pbr("tw", (.42, .26, .12), .9, bump=.6, bscale=30, col2=(.24, .30, .14), cscale=9)
    K.prim("uv_sphere", "ht", tw, HD, loc=(0, .01, .37), scale=(.335, .30, .20), segments=56, ring_count=36)
    for s in (-1, 1):
        K.prim("uv_sphere", "hb", tw, HD, loc=(0, s * -.25, .36), rot=(s * .30, 0, 0), scale=(.20, .16, .022), segments=40, ring_count=20)
        K.prim("uv_sphere", "hf", tw, HD, loc=(s * .30, 0, .36), scale=(.05, .13, .15), segments=32, ring_count=20)
    G = K.empty("mg", (0, 0, -.02), bpy.data.objects["b_hand.1"])
    brs = K.pbr("mb", (.95, .58, .17), .2, 1.)
    M = K.empty("mgl", (.15, -1.02, 1.22))
    K.prim("torus", "mr", brs, M, rot=(PI / 2, 0, 0), major_radius=.24, minor_radius=.025, major_segments=72)
    K.prim("cylinder", "mh", K.pbr("mw", (.35, .10, .03), .4, coat=.6), M, loc=(.14, .0, -.42), rot=(0, -.35, 0), radius=.028, depth=.38, vertices=28, bevel=.008)
    K.prim("cylinder", "ml", K.pbr("ml", (.80, .95, 1), .02, coat=1., alpha=.18), M, rot=(PI / 2, 0, 0), radius=.235, depth=.015, vertices=72)
    K.prim("uv_sphere", "mw", K.pbr("mew", (.95, .97, 1), .08, coat=1., emit=(.7, .95, 1), es=.25), M, loc=(0, .03, 0), scale=(.215, .03, .215), segments=56, ring_count=32)
    pu = K.prim("uv_sphere", "mp", K.pbr("mpu", (.002, .003, .006), .03, coat=1.), M, loc=(0, -.0, 0), scale=(.10, .012, .115), segments=40, ring_count=24)

    def anim(t, lt, u):
        dust(E, t)
        C.act(t, T.amp(t, "B"), look=(.7 * math.sin(t * 2.2), 0), wide=.1, brow=.9, yaw=.16 * math.sin(t * 2.2), tilt=-.08, arms=(.4, 1.75), blink=lt - .9)
        M.location = (.13 + .06 * math.sin(t * 2.2), -1.00, 1.23 + .02 * math.sin(t * 3))
        pu.location.x = .08 * math.sin(t * 2.2)
        cam((lerp(-1.1, .5, ease(u)), lerp(-3.4, -2.8, u), lerp(1.0, 1.25, u)), (.04, -.5, 1.08), 29, roll=lerp(-.09, .07, u))
        return {}
    return anim


def magma(x=1.6, y=1.0, r=1.3):
    o = K.prim("uv_sphere", "mag", K.pbr("mag", (1, .3, .03), .5, emit=(1, .22, .012), es=3.0, bump=.8, bscale=3), None, loc=(x, y, -.35), scale=(r, r * .8, .75), segments=72, ring_count=44)
    for v in o.data.vertices:
        v.co *= 1 + .16 * K.fbm(v.co.x * 2, v.co.y * 2, v.co.z * 2, 4)
    K.light("POINT", (x - .6, y - 1.2, .8), 90, FIRE, .5)
    return o


def s_fire(S, T):
    """The blue one tiptoes round a corner and the whole corridor ahead is orange."""
    fl, E = vein(75, .75, 1., hot=3.)
    magma(1.2, 2.6, 1.5)
    D = Z6.drop()

    def anim(t, lt, u):
        dust(E, t, 1.)
        x = lerp(-1.5, .05, ease(u))
        h = sneak(D, t, fl, x, lerp(-.6, .2, u), 1.0 + .3 * u, 1., 4.5)
        q = ease(seg(u, .45, 1))
        Z6.drop_act(D, t, .55 * q, 0, (.6, .1), .3 + .6 * q, lt - .8, 0, (.5 + .7 * q, .5 + .7 * q), 1 - q, .10 * (1 - h))
        cam((lerp(-2.0, -.5, ease(u)), lerp(-3.4, -4.0, u), lerp(.6, 1.4, u)), (lerp(-.8, .35, u), .4, lerp(.65, .85, u)), 27, roll=lerp(.10, -.07, u))
        return {}
    return anim


def s_temper(S, T):
    """Its temper changes: it swells, glows, its brows go down and steam comes out of its ears."""
    fl, E = vein(76, .95, .8, hot=3.)
    magma(1.9, 2.6, 1.4)
    D = Z6.drop()
    D["root"].scale = (1.2,) * 3
    br = []
    for s in (-1, 1):
        e = K.empty("bw", (s * .14, -.42, .69), D["body"])
        K.prim("cube", "bw", K.pbr("bwk", (.01, .006, .006), .6), e, scale=(.10, .022, .024), bevel=.018, size=2)
        br.append((e, s))
    P = [V.smoke(12, 21 + i, (.55, .45, .40), (1, .5, .2), .5) for i in range(2)]

    def anim(t, lt, u):
        dust(E, t, 1.6)
        k = ease(seg(lt, .05, .7))
        D["root"].location = (.02 * math.sin(t * 43) * k, -.2, fl(0, -.2) + .02)
        D["root"].rotation_euler = (0, 0, .15 + .05 * math.sin(t * 31) * k)
        Z6.drop_act(D, t, lerp(.45, 1, k), 0, (.0, -.1), .5 * k, 9, .8 * k * abs(math.sin(t * 15)), (1.0 * k, 1.0 * k), 0, -.12 * k + .05 * math.sin(t * 19) * k)
        for e, s in br:
            e.rotation_euler = (0, s * lerp(.2, -.55, k), 0)
            e.location.z = lerp(.72, .645, k)
        for i, (p, s) in enumerate(zip(P, (-1, 1))):
            V.smoke_move(p, (s * .48, -.15, 1.05), t, .10 * k + .001, 1.5, .8, 1.3, (s * .5, 0), i)
        cam((lerp(-.8, .4, ease(u)), lerp(-3.0, -2.3, u), lerp(.9, 1.0, u)), (0, -.1, .85), 28, roll=lerp(-.10, .09, u) + .01 * math.sin(t * 37))
        return {}
    return anim


def s_peep(S, T):
    """Two heads round a corner, one above the other."""
    fl, E = vein(77, .6, .8, (0, -.5, 1.3), hot=2.)
    rk = K.prim("cube", "crn", V.rock("crn", 2., (.10, .06, .04), (.32, .15, .05), .06), None, loc=(1.62, -.75, 1.3), scale=(1.15, .45, 2.2), size=2)
    md = rk.modifiers.new("s", "SUBSURF")
    md.subdivision_type, md.render_levels = "SIMPLE", 6
    tx = bpy.data.textures.new("n", "CLOUDS")
    tx.noise_scale = .5
    d = rk.modifiers.new("d", "DISPLACE")
    d.texture, d.strength = tx, .35
    b = M5.footless()
    b.location, b.rotation_euler = (.55, -.10, -.22), (0, 0, -.25)
    z = C.ziad((.62, .30, .10), -.35)
    K.light("AREA", (-1.0, -2.4, 2.9), 70, (1, .92, .82), .8, (.4, .2, 1.75))

    def anim(t, lt, u):
        dust(E, t, .8)
        q = ease(seg(lt, 0, .35))
        b.location.x, z.location.x = lerp(1.2, .30, q), lerp(1.4, .42, ease(seg(lt, .12, .5)))
        C.act(t, T.amp(t, "B"), look=(-.7, .0), wide=.7, brow=-.3, yaw=-.25, tilt=-.20, arms=(.6, .4), blink=lt - .8)
        hands(z, HANG)
        K.face(z, brows=.8, lids=.8, yaw=.35, lean=.10, blink=lt - 1.0)
        cam((lerp(-1.6, -.5, ease(u)), lerp(-3.3, -3.0, u), lerp(1.7, 1.3, u)), (.15, -.1, 1.27), 28, roll=lerp(.12, -.05, u))
        return {}
    return anim


def loot_wall(gold=.10, seed=81, heat=.9):
    """A wall with big lumps of metal sitting in it, ready to be picked."""
    fl, E = vein(seed, heat, .9, gold=gold, hot=2.)
    r = random.Random(seed)
    m = V.rock("lw", 1.5, (.10, .065, .05), (.30, .15, .07), gold)
    N = 130
    v = [(-3.2 + 6.4 * i / (N - 1), .75 + .30 * K.fbm(i * .045, j * .045, seed) + .14 * abs(K.fbm(i * .14, j * .14, seed)) - .15 * (j / N), -.3 + 4.2 * j / (N - 1)) for j in range(N) for i in range(N)]
    K.mesh("lwm", v, [(j * N + i, j * N + i + 1, (j + 1) * N + i + 1, (j + 1) * N + i) for j in range(N - 1) for i in range(N - 1)], m, None)
    return fl, E


def ore(m, loc, s, seed):
    o = K.prim("ico_sphere", "ore", m, None, loc=loc, subdivisions=2)
    r = random.Random(seed)
    for v in o.data.vertices:
        v.co *= r.uniform(.75, 1.15)
    o.scale = (s,) * 3
    o.data.polygons.foreach_set("use_smooth", [False] * len(o.data.polygons))
    return o


def s_steal(S, T):
    """Both hands at work: a grey lump, a red lump, a grey lump, over the shoulder and into the sack."""
    fl, E = loot_wall()
    D = Z6.drop()
    D["root"].scale = (1.15,) * 3
    fe, cu = K.pbr("fe", (.60, .62, .66), .2, 1., emit=(.5, .5, .55), es=.04), K.pbr("cu", (.95, .30, .10), .2, 1., emit=(.9, .25, .08), es=.05)
    r = random.Random(3)
    O = []
    for i in range(12):
        p = Vector((-1.5 + .27 * i + r.uniform(-.05, .05), .46, .55 + r.uniform(0, 1.0)))
        O.append((ore(fe if i % 2 == 0 else cu, p, r.uniform(.10, .15), i), p))
    p0, p1 = .15, T.w(6) - T.w(5) - .1
    n = len(O)

    def anim(t, lt, u):
        dust(E, t, 1.2)
        a = seg(lt, p0, p1)
        x = lerp(-1.55, 1.15, a)
        D["root"].location = (x, -.45, fl(x, -.45) + .02 + .05 * abs(math.sin(t * 8)))
        D["root"].rotation_euler = (0, 0, lerp(.9, .5, a) + .35 * math.sin(t * 8))
        Z6.drop_act(D, t, 1., .49 * a, (.8 * math.sin(t * 8), .2), .3, 9, 0, (1.1 * math.sin(t * 8), -1.1 * math.sin(t * 8)), 0, .05 * math.sin(t * 16))
        for i, (o, p) in enumerate(O):
            q = seg(lt, p0 + (p1 - p0) * (i + .4) / n - .05, p0 + (p1 - p0) * (i + .4) / n + .28)
            e = Vector((x - .10, -.10, 1.05))
            o.location = p.lerp(e, q) + Vector((0, -.35 * math.sin(PI * q), .75 * math.sin(PI * q)))
            o.rotation_euler = (q * 7, q * 5, 0)
            o.hide_render = q >= 1
        cam((lerp(-1.8, 1.4, ease(u)), lerp(-3.5, -3.8, u), lerp(1.5, 1.1, u)), (lerp(-.9, .6, u), 0, .92), 27, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_scream(S, T):
    """Burghi holds a microphone up to the robbed rock."""
    fl, E = vein(82, .5, .9, hot=1.)
    R = Z6.rockface(3)
    R["root"].location, R["root"].rotation_euler = (.72, .25, .0), (0, 0, -.45)
    b = M5.footless()
    b.location, b.rotation_euler = (-.75, -.45, 0), (0, 0, .95)
    M = K.empty("mic", (.02, 0, -.10), bpy.data.objects["b_hand.1"])
    M.rotation_euler = (-1.2, 0, 0)
    K.prim("cylinder", "m1", K.pbr("mk", (.02, .02, .025), .4, coat=.5), M, loc=(0, 0, -.10), radius=.028, depth=.24, vertices=28)
    K.prim("uv_sphere", "m2", K.pbr("ms", (.6, .62, .66), .35, 1., bump=1., bscale=60), M, loc=(0, 0, -.26), scale=(.062, .062, .07), segments=32, ring_count=20)

    def anim(t, lt, u):
        dust(E, t, .6)
        C.act(t, T.amp(t, "B"), look=(.8, .2), wide=.4, brow=-.6, yaw=.15, tilt=.10, arms=(.3, 1.55), blink=lt - .8)
        for l in R["lids"]:
            l.location.z = 1.02
        Z5.look(R["eyes"], -.6, -.2, .15, lt - .5, 0)
        cam((lerp(.9, -.5, ease(u)), lerp(-3.6, -3.2, u), lerp(1.3, 1.0, u)), (.02, -.1, .88), 27, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_silent(S, T):
    """The rock looks at us. It blinks once. It says nothing."""
    fl, E = vein(82, .5, .85, hot=1.)
    R = Z6.rockface(3, 1.25)
    R["root"].location = (0, .1, -.10)
    p = T.w(7, 2) - T.w(7) + .15
    tear = K.prim("uv_sphere", "tr", K.pbr("tr", (.3, .7, 1), .03, coat=1., alpha=.8, emit=(.2, .6, 1), es=.3), None, scale=(.035, .03, .05), segments=20, ring_count=14)

    def anim(t, lt, u):
        dust(E, t, .6)
        k = seg(lt, p - .1, p + .25)
        for l in R["lids"]:
            l.location.z = 1.02 - .14 * math.sin(PI * k)
        Z5.look(R["eyes"], .15 * math.sin(t * .8), 0, .15, lt - p, 0)
        q = seg(lt, p + .2, p + 1.2)
        tear.location = (.33 + .06 * q, -1.00 - .10 * math.sin(PI * q), 1.00 - .85 * q * q)
        tear.hide_render = q <= 0
        cam((lerp(-.8, .5, ease(u)), lerp(-3.9, -2.6, u), lerp(.9, 1.1, u)), (0, 0, lerp(.92, 1.02, u)), 28, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_shiny(S, T):
    """Something winks in the dark wall; Burghi's face comes in from the side, lit yellow from below."""
    fl, E = loot_wall(.05, 83, .55)
    g = K.pbr("gg", (1, .66, .14), .10, 1., emit=(1, .55, .08), es=.35)
    o = ore(g, (.42, .30, 1.10), .16, 5)
    L = K.light("POINT", (.30, -.15, 1.10), 8, GOLD, .08)
    rays = K.beam_mat("ry", (1, .80, .35), .5)
    R = K.empty("rays", (.42, .16, 1.10))
    for i in range(10):
        a = 2 * PI * i / 10
        K.prim("cone", "rr", rays, R, loc=(.30 * math.cos(a), 0, .30 * math.sin(a)), rot=(0, PI / 2 - a, 0), radius1=.028, radius2=.002, depth=.45, vertices=20, end_fill_type="NOTHING")
    b = M5.footless()
    b.rotation_euler = (0, 0, .85)

    def anim(t, lt, u):
        dust(E, t, .5)
        k = ease(seg(lt, .0, .6))
        b.location = (lerp(-1.6, -.42, k), -.55, 0)
        q = .6 + .4 * math.sin(t * 6)
        L.data.energy = 8 + 12 * q
        R.rotation_euler = (0, t * .5, 0)
        R.scale = (.8 + .35 * q,) * 3
        o.rotation_euler = (0, 0, t)
        C.act(t, T.amp(t, "B"), look=(.6, .2), wide=lerp(.1, .9, k), brow=.5, yaw=.20, arms=(.3, 1.6 * k), blink=lt - .45)
        cam((lerp(1.4, .1, ease(u)), lerp(-2.9, -2.4, u), lerp(.8, 1.2, u)), (lerp(.1, .0, u), -.1, 1.08), 29, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_gold(S, T):
    """The wall behind the wink: a vein of gold as tall as a house, lit all at once."""
    fl, E = vein(84, .6, .7, gold=.16, hot=.5)
    K.world((.10, .055, .012), 1)
    m = K.pbr("gv", (1, .64, .13), .30, 1., bump=.9, bscale=3.2, emit=(1, .50, .06), es=.02)
    N = 190
    v = []
    for j in range(N):
        for i in range(N):
            x, z = -4.2 + 8.4 * i / (N - 1), -.4 + 6 * j / (N - 1)
            d = abs(x - .7 * math.sin(z * 1.1) - .35 * math.sin(z * 2.7 + 1))
            v.append((x, 2.0 + .35 * K.fbm(x * .7, z * .7, 5) - .75 * max(0, 1 - d / 1.25) ** .5 - .22 * abs(K.fbm(x * 3, z * 3, 8)) * (d < 1.25) + .7 * max(0, d - 1.25) * 0, z))
    F = [(j * N + i, j * N + i + 1, (j + 1) * N + i + 1, (j + 1) * N + i) for j in range(N - 1) for i in range(N - 1)]
    o = K.mesh("gw", v, F, m, None)
    o.data.materials.append(V.rock("gwr", .5, (.10, .06, .04), (.30, .15, .06), .09))
    for p in o.data.polygons:
        c = p.center
        p.material_index = int(abs(c.x - .7 * math.sin(c.z * 1.1) - .35 * math.sin(c.z * 2.7 + 1)) + .12 * K.fbm(c.x * 3, c.z * 3, 2) > 1.18)
    r = random.Random(6)
    for i in range(70):
        ore(m, (r.uniform(-2, 2), r.uniform(.2, 1.4), r.uniform(0, .25)), r.uniform(.05, .20), i)
    A = K.light("AREA", (-1.8, -2.6, 3.0), 0, (1, .92, .70), 1.0, (0, 1.4, 1.4))
    B_ = K.light("AREA", (2.2, -1.6, .8), 0, (1, .70, .25), 1.0, (0, 1.4, 1.4))
    b = M5.footless()
    b.location, b.rotation_euler, b.scale = (.55, -.9, 0), (0, 0, PI - .3), (.8,) * 3

    def anim(t, lt, u):
        dust(E, t, .5)
        k = ease(seg(lt, .05, .30))
        A.data.energy, B_.data.energy = 170 * k, 100 * k
        C.act(t, 0, wide=1, arms=(1.4 * k, 1.4 * k), blink=9)
        cam((lerp(-1.3, .2, ease(u)), lerp(-3.4, -4.2, u), lerp(.6, 1.7, ease(u))), (0, 1, lerp(1.0, 1.75, u)), 24, roll=lerp(.12, -.05, u))
        return {}
    return anim


def s_gold2(S, T):
    """Two gold coins where his pupils were."""
    fl, E = vein(85, .55, .8, (0, -.4, 1.), gold=.14, hot=.5)
    b = M5.footless()
    b.location = (0, -.5, 0)
    g = K.pbr("gc", (1, .68, .15), .12, 1., emit=(1, .55, .08), es=.4)
    for s in (-1, 1):
        K.prim("cylinder", "gp", g, bpy.data.objects["b_pup.%d" % s], loc=(0, -.012, 0), rot=(PI / 2, 0, 0), radius=.062, depth=.03, vertices=40, bevel=.008)
    N = Z6.nuggets(60, 12, 1.)

    def anim(t, lt, u):
        dust(E, t, .5)
        for o, p, ph, v in N:
            q = (p.z + t * .8 * v) % 1
            o.location = (1.8 * p.x, -.4 + 1.2 * p.y, 3 - 3 * q)
            o.rotation_euler = (t * 4 + ph, t * 3, 0)
        C.act(t, max(.7, T.amp(t, "B")), look=(0, 0), wide=1, brow=1, nod=-.10, tilt=.08 * math.sin(t * 9), arms=(2.6 + .2 * math.sin(t * 12), 2.6 - .2 * math.sin(t * 12)), blink=9)
        cam((lerp(.7, -.2, u), lerp(-2.6, -1.9, ease(u)), lerp(.9, 1.2, u)), (0, -.5, 1.13), 29, roll=lerp(.14, -.10, u))
        return {}
    return anim


def s_flee(S, T):
    """The getaway: straight up the shaft, sack over the shoulder, and a hundred accomplices behind."""
    K.world((.02, .01, .006), 1)
    K.Fog(4, 22, (.18, .065, .012), .85)
    V.glow("fl", FIRE, 1.6, (0, 15, -5), (12, 1, 12))
    m = V.rock("sh", .6, gold=.12)
    N, M_ = 120, 220
    v = []
    for j in range(M_):
        for i in range(N):
            a, z, w = PI * .06 + PI * .88 * i / (N - 1), -9 + 18 * j / (M_ - 1), 2 * PI * j / (M_ - 1)
            r = 2.9 + .5 * K.fbm(math.cos(a) * 1.6, math.cos(w) * 2.2, math.sin(w) * 2.2 + 9, 5) + .28 * abs(K.fbm(a * 3, math.cos(w) * 6, math.sin(w) * 6 + 3, 4))
            v.append((r * math.cos(a), r * math.sin(a), z))
    f = [(j * N + i, j * N + i + 1, (j + 1) * N + i + 1, (j + 1) * N + i) for j in range(M_ - 1) for i in range(N - 1)]
    A = [K.mesh("shaft", v, f, m, None) for _ in range(2)]
    D = Z6.drop()
    D["root"].scale = (1.2,) * 3
    G = [Z6.drop("dr%d" % i, True) for i in range(5)]
    K.light("AREA", (-2.0, -4, 3), 260, (1, .92, .82), 1.4, (0, 0, .8))
    K.light("AREA", (1.6, -3.2, -1.0), 160, (.55, .75, 1), 1., (0, 0, .8))
    K.light("AREA", (1.6, -1, -3.2), 260, FIRE, 1.8, (0, 0, .4))
    Nn = Z6.nuggets(50, 14, .5)
    r = random.Random(3)
    pl = [(r.uniform(-1.8, 1.8), r.uniform(.4, 1.8), r.uniform(-2.0, .6), r.uniform(.45, .8), r.uniform(0, 7)) for _ in G]

    def anim(t, lt, u):
        s = (-t * 10) % 18
        A[0].location.z, A[1].location.z = s - 18, s
        D["root"].location = (.35 * math.sin(t * 3), -.2, .35 + .12 * math.sin(t * 7))
        D["root"].rotation_euler = (-.25, .20 * math.sin(t * 3), .35)
        Z6.drop_act(D, t, 1., .49, (.3, lerp(.9, -.7, seg(u, .5, .6))), .4, lt - .4, .3, (1.6, -.9), 0, -.16 + .04 * math.sin(t * 20))
        for g, (x, y, z, k, ph) in zip(G, pl):
            g["root"].location = (x + .15 * math.sin(t * 4 + ph), y, z + .3 * math.sin(t * 3 + ph) + .5 * u)
            g["root"].rotation_euler = (-.2, .2 * math.sin(t * 5 + ph), .3 * math.sin(ph))
            g["root"].scale = (k,) * 3
            Z6.drop_act(g, t + ph, 1., .49, (0, .8), .3, 9, 0, (1.5, 1.5), 0, -.15)
        for o, p, ph, vv in Nn:
            o.location = (1.8 * p.x, 1.0 * p.y, 3.6 - (p.z * 7 + t * 7 * vv) % 7)
            o.rotation_euler = (t * 6 + ph, t * 5, 0)
        cam((lerp(.9, -.5, u), lerp(-4.6, -4.0, u), lerp(-.8, .5, u)), (0, 0, lerp(.8, .95, u)), 25, roll=lerp(.25, -.20, u))
        return {}
    return anim


def s_where(S, T):
    """Burghi hangs out of the dome, neck stretched to the top of its spring, looking up the shaft."""
    fl, E = vein(86, .5, .9, (0, -.4, 1.2), hot=2.)
    b = M5.footless()
    b.location, b.rotation_euler = (0, -.4, 0), (0, 0, .2)
    stl = K.pbr("spr", (.5, .53, .56), .28, 1.)
    R = [K.prim("torus", "spr2", stl, bpy.data.objects["b_body"], major_radius=.055, minor_radius=.013, major_segments=32) for _ in range(16)]
    L = K.light("SPOT", (.2, .1, 5.0), 600, FIRE, .2, (0, -.4, 1), None, 30, .5)
    L.visible_camera = False

    def anim(t, lt, u):
        dust(E, t, 2.)
        k = ease(seg(lt, .1, .7)) * .55 + .02 * math.sin(t * 9)
        C.act(t, T.amp(t, "B"), look=(.2, .95), wide=.5, brow=.2, yaw=.25 * math.sin(t * 2), nod=-.35, arms=(.4, 1.9), blink=lt - .8)
        bpy.data.objects["b_head"].location.z += k
        for i, o in enumerate(R):
            o.location = (0, 0, .50 + (.10 + k) * i / 15)
        cam((lerp(1.3, -.4, ease(u)), lerp(-3.4, -3.6, u), lerp(.6, 1.1, u)), (0, -.3, lerp(1.0, 1.32, u)), 27, roll=lerp(-.09, .07, u))
        return {}
    return anim


def mouth_set(seed=87):
    """The top of a chimney in cold blue water."""
    M1.mood(6, 34, (.010, .035, .085), (.05, .35, 1), (.02, .5, .8), 1.2, (.004, .010, .022))
    B = M1.back_city(seed, 10, 6, 2.5, -3.2)
    m = V.rock("mt", 5.)
    N = 96
    v = []
    prof = [(.52, -.6), (.60, .0), (.66, .28), (.78, .40), (.92, .34), (1.05, .05), (1.0, -.5), (1.25, -1.2), (1.35, -2.0), (1.7, -3.4)]
    for j, (r, z) in enumerate(prof):
        for i in range(N):
            a = 2 * PI * i / N
            q = 1 + .16 * K.fbm(math.cos(a) * 1.7, math.sin(a) * 1.7, j * .5 + seed, 5)
            v.append((r * q * math.cos(a), r * q * math.sin(a), z + .18 * K.fbm(math.cos(a) * 3, math.sin(a) * 3, j)))
    o = K.mesh("mth", v, [(j * N + i, j * N + (i + 1) % N, (j + 1) * N + (i + 1) % N, (j + 1) * N + i) for j in range(len(prof) - 1) for i in range(N)], m, None)
    o.modifiers.new("s", "SUBSURF").render_levels = 2
    K.light("AREA", (-2.6, -4.0, 3.6), 290, (.80, .92, 1), 1.4, (0, 0, .7))
    K.light("AREA", (3.0, 1.8, 2.4), 200, (.10, .55, 1), 1.5, (0, 0, .7))
    K.light("POINT", (0, 0, .1), 60, FIRE, .3)
    return B, V.embers(90, ((-4, 4), (-2.5, 5), (-2, 4)), 7, (.55, .85, 1), (.006, .016), 3.)


def s_cold(S, T):
    """It pops out of the chimney like a cork, hits two-degree water, and every hair it does not have stands up."""
    B, E = mouth_set()
    D = Z6.drop()
    P = V.smoke(30, 41)
    ic = K.pbr("ic", (.80, .95, 1), .08, coat=1., emit=(.4, .8, 1), es=.35)
    I = []
    for i in range(11):
        a = -.5 + 4.2 * i / 10
        c = K.prim("cone", "icl", ic, D["body"], loc=(.40 * math.cos(a - .55), .40 * math.sin(a - .55) * .9, .26), rot=(PI, 0, 0), radius1=.035, radius2=.002, depth=.20, vertices=10)
        I.append(c)

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-4, 4), (-2.5, 5), (-2, 4)), -.2)
        V.smoke_move(P, (0, .25, .1), t, .24, 4, .35, 1.4)
        k = seg(lt, .05, .40)
        z = -1.2 + 1.85 * math.sin(PI / 2 * k) + .05 * math.sin(t * 2)
        c = ease(seg(lt, .45, .75))
        D["root"].location = (.04 * math.sin(t * 47) * c, -.35 * k, z)
        D["root"].rotation_euler = (0, .05 * math.sin(t * 39) * c, .1)
        Z6.drop_act(D, t, lerp(1, .0, c * .8), 1., (0, lerp(.8, 0, c)), c, 9, .8 * c, (1.4 - 1.9 * c, 1.4 - 1.9 * c), 0, lerp(-.2, .03, c))
        for x in I:
            x.scale = (1, 1, max(.01, c))
        cam((lerp(-1.6, .3, ease(u)), lerp(-4.2, -3.2, u), lerp(.2, 1.1, u)), (0, 0, lerp(.6, .95, ease(u))), 27, roll=lerp(.12, -.07, u))
        return {}
    return anim


def s_spill(S, T):
    """The sack bursts. Gold, copper, iron rain down on the rim and stick where they land."""
    B, E = mouth_set()
    D = Z6.drop()
    N = Z6.nuggets(150, 21, .35)
    r = random.Random(9)
    A = [r.uniform(0, 2 * PI) for _ in N]
    Rr = [r.uniform(.62, 1.25) for _ in N]

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-4, 4), (-2.5, 5), (-2, 4)), -.2)
        k = seg(lt, .1, 1.6)
        D["root"].location = (0, -.2, .75 + .5 * k + .05 * math.sin(t * 2))
        D["root"].rotation_euler = (0, .10 * math.sin(t * 6), .1 + .3 * math.sin(t * 3))
        Z6.drop_act(D, t, .15 * (1 - k), 1 - k, (.6 * math.sin(t * 5), -.9), .9, lt - .9, .5, (1.3 + .3 * math.sin(t * 14), 1.3 - .3 * math.sin(t * 14)), 0)
        for i, (o, p, ph, v) in enumerate(N):
            q = seg(lt, .05 + 1.7 * i / len(N), .75 + 1.7 * i / len(N))
            rr = lerp(.25, Rr[i], q)
            zz = .37 - 1.5 * max(0, Rr[i] - .92)
            o.location = (rr * math.cos(A[i]), -.1 * (1 - q) + rr * math.sin(A[i]), lerp(1.35 + .5 * k, zz, q * q) + .5 * math.sin(PI * q) * .5)
            o.rotation_euler = (ph + 6 * q, 5 * q, 0)
            o.hide_render = q <= 0
        cam((lerp(1.7, -.7, ease(u)), lerp(-3.4, -3.8, u), lerp(1.9, 1.2, u)), (0, 0, lerp(.95, .85, u)), 27, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_look(S, T):
    """Two faces under the dome tilt up, and up; the shine of metal runs over the glass."""
    B, W, z, b, E = M2.two_shot()
    g = K.light("SPOT", (0, -2.0, 6.0), 400, GOLD, .2, (0, 0, 2.1), None, 34, .5)
    g.visible_camera = False

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-3, 3), (-2.2, 4), (.6, 4)), .6)
        V.walk(W, t, 0)
        g.data.energy = 300 + 200 * math.sin(t * 3)
        k = ease(seg(lt, .1, .9))
        hands(z, HANG)
        K.face(z, brows=.9 * k, lids=.7 * k, pitch=-.30 * k, yaw=.15, blink=lt - .7)
        C.act(t, T.amp(t, "B"), look=(-.2, .9 * k), wide=.8 * k, brow=-.2, nod=-.30 * k, yaw=-.1, arms=(.4, .4), blink=lt - .5)
        cam((lerp(.9, -.4, ease(u)), lerp(-2.7, -2.9, u), lerp(2.5, 1.35, u)), (-.05, -.15, lerp(2.0, 2.1, u)), 31, roll=lerp(-.10, .07, u))
        return {}
    return anim


def s_grow(S, T):
    """A tower builds itself in two seconds: loot lands, sticks, and becomes wall."""
    M1.mood(8, 40, (.05, .025, .03), (.02, .5, .65), FIRE, 1.1)
    V.ground(9., (60, 60), 200, amp=.8, flat=3.)
    B = M1.back_city(91, 11, 6)
    m = V.rock("gt", 4., gold=.09)
    o, mo = V.tower("gt", 4.6, .85, 17, m, None, (0, .8, -.2), 5, 100, 180)
    P = V.smoke(30, 44)
    N = Z6.nuggets(170, 23, .45)
    r = random.Random(5)
    A = [(r.uniform(0, 2 * PI), r.uniform(.45, 1.0)) for _ in N]
    K.light("AREA", (-3.0, -4.6, 4.6), 420, (1, .93, .84), 1.6, (0, .6, 1.8))
    K.light("AREA", (3.4, 2.4, 3.0), 280, (.05, .6, .75), 1.6, (0, .6, 1.8))

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        g = max(.04, ease(seg(u, -.10, .92)))
        bpy.data.objects["gt"].scale = (.55 + .45 * g, .55 + .45 * g, g)
        top = -.2 + 4.55 * g
        V.smoke_move(P, (mo[0][0].x if hasattr(mo[0][0], "x") else mo[0][0][0], .8, top), t, .26, 3.6, .35, 1.4)
        for i, (n, p, ph, v) in enumerate(N):
            q = (p.z + t * 1.1 * v) % 1
            a, rr = A[i]
            n.location = (rr * (1.7 - .8 * q) * math.cos(a), .8 + rr * (1.7 - .8 * q) * math.sin(a), top + .1 + 1.5 * (1 - q * q))
            n.rotation_euler = (t * 5 + ph, t * 4, 0)
        cam((lerp(-2.0, .8, ease(u)), lerp(-4.4, -5.6, u), lerp(.5, 2.6, u)), (0, .6, lerp(.7, 2.7, ease(u))), 26, roll=lerp(-.12, .08, u))
        return {}
    return anim


def s_built(S, T):
    """The whole city again, but now we know what it is made of: every tower glitters."""
    M1.mood(12, 70, (.055, .028, .02), (.02, .50, .60), (1, .32, .04), 1.2)
    V.ground(9., (110, 110), 240, amp=1.1, flat=5.)
    m = V.rock("bt", 3.5, gold=.11)
    r = random.Random(33)
    P = []
    for i in range(17):
        x, y = -13 + 1.65 * i + r.uniform(-.5, .5), r.uniform(5, 19)
        _, mo = V.tower("ct%d" % i, r.uniform(4, 10), r.uniform(.6, 1.2), 200 + i, m, None, (x, y, -.4), 4, 48, 90)
        if i % 2 == 0:
            P.append((V.smoke(16, 200 + i), Vector((x, y, -.4)) + mo[0][0], mo[0][1]))
    N = Z6.nuggets(120, 25, .6)
    D = Z6.drop()
    D["root"].scale = (1.35,) * 3
    K.light("AREA", (-8, -6, 11), 3600, (1, .93, .84), 4, (0, 9, 3))
    K.light("AREA", (10, 2, 5), 1500, GOLD, 3, (0, 10, 3))
    K.light("AREA", (-1.6, -3.4, 2.4), 60, (1, .95, .9), .8, (0, -.6, .7))

    def anim(t, lt, u):
        M1.run_smoke([(p, a, r_) for p, a, r_ in P], t)
        for o, p, ph, v in N:
            q = (p.z + t * .12 * v) % 1
            o.location = (9 * p.x, 5 + 5 * p.y, 9 * (1 - q))
            o.rotation_euler = (t * 2 + ph, t, 0)
        k = ease(seg(lt, .3, .9))
        D["root"].location = (lerp(3.6, 1.05, k), .5, .10 + .06 * abs(math.sin(t * 5)))      # the architect takes a bow
        D["root"].rotation_euler = (.35 * ease(seg(lt, 1.1, 1.5)) * (1 - ease(seg(lt, 1.9, 2.3))), 0, -.30)
        Z6.drop_act(D, t, .1, 0, (-.4, .1), .1, lt - 1.2, 0, (1.2 * k, .4), 0)
        cam((lerp(-.6, .4, u), lerp(-4.0, -5.4, ease(u)), lerp(.9, 2.3, ease(u))), (lerp(.2, .1, u), 4, lerp(1.7, 2.15, u)), 24, roll=lerp(.08, -.04, u))
        return {}
    return anim


def s_mine(S, T):
    """Four empty screw holes. He counts them with a claw."""
    fl, E = vein(88, .25, .9, (0, -.4, .9))
    b = M5.footless()
    b.location, b.rotation_euler = (0, -.45, 0), (0, 0, -.12)
    B = bpy.data.objects["b_body"]
    dk = K.pbr("hk", (.004, .004, .005), .9)
    br = K.pbr("hr", (.95, .58, .17), .25, 1.)
    for i, (x, z_) in enumerate(((-.15, .30), (.17, .32), (-.13, .08), (.15, .08))):
        y = -.235 * math.sqrt(max(.05, 1 - (x / .27) ** 2 - ((z_ - .20) / .27) ** 2)) - .008
        K.prim("cylinder", "ho", dk, B, loc=(x, y, z_), rot=(PI / 2, 0, x * 2.6), radius=.030, depth=.012, vertices=28)
        K.prim("torus", "hq", br, B, loc=(x, y - .004, z_), rot=(PI / 2, 0, x * 2.6), major_radius=.034, minor_radius=.008, major_segments=28)

    def anim(t, lt, u):
        dust(E, t, .3)
        C.act(t, T.amp(t, "B"), look=(.1, lerp(-.9, .3, ease(seg(lt, .55, .8)))), wide=.5, brow=-.9, nod=lerp(.22, -.02, ease(seg(lt, .55, .8))), tilt=.10, arms=(1.0 + .10 * math.sin(t * 12), 1.0), blink=lt - .6)
        cam((lerp(.8, -.3, ease(u)), lerp(-2.6, -2.1, u), lerp(.6, .95, u)), (0, -.4, .88), 29, roll=lerp(.09, -.08, u))
        return {}
    return anim


def s_acid(S, T):
    """A screw drops into the drop. Fizz. The drop licks its lips, and there is less screw."""
    fl, E = vein(89, .6, .9, hot=2.)
    D = Z6.drop(bag=False)
    D["root"].scale = (1.45,) * 3
    s1 = Z6.screw(s=1.05)
    F = M8.fizz(70, 5, ((-.35, .35), (-.2, .2), (.2, 1.4)), (.90, 1, .40), (.008, .035))
    p = T.w(17, 3) - T.w(17)

    def anim(t, lt, u):
        dust(E, t, .8)
        D["root"].location, D["root"].rotation_euler = (0, -.1, fl(0, -.1) + .02), (0, 0, .10 * math.sin(t * 2))
        k = ease(seg(lt, .05, .5))
        e = seg(lt, p - .1, p + 1.0)
        Z6.drop_act(D, t, .35, 0, (0, lerp(.9, -.6, k)), .4, 9, abs(math.sin(t * 13)) if e > 0 else .3, (-.5, -.5), 0, .05 * math.sin(t * 16) * (e > 0))
        s1.location = (.02, lerp(-.75, -.66, k), lerp(2.6, .92, k))
        s1.rotation_euler = (.5, t * 2, t * 3)
        s1.scale = (1.05 * (1 - .75 * e),) * 3
        for o, q_, ph, v in F:
            q = (q_.z + t * 1.3 * v) % 1.2
            o.location = (q_.x * (.5 + q), -.62 + q_.y * .5, .85 + q)
            o.hide_render = k < 1
        cam((lerp(-1.0, .5, ease(u)), lerp(-3.4, -2.7, u), lerp(1.4, 1.1, u)), (0, -.2, 1.0), 28, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_iron(S, T):
    """"And you are iron": the drop puts an arm round Burghi's shoulder."""
    fl, E = vein(89, .6, .9, (0, -.3, 1.), hot=2.)
    D = Z6.drop(bag=False)
    D["root"].scale = (1.35,) * 3
    b = M5.footless()

    def anim(t, lt, u):
        dust(E, t, .8)
        k = ease(seg(lt, .0, .45))
        b.location, b.rotation_euler = (-.36, -.40, 0), (0, -.08 * k, .20)
        D["root"].location = (lerp(1.5, .42, k), -.25, fl(0, 0) + .02)
        D["root"].rotation_euler = (0, .10 * k, -.45)
        Z6.drop_act(D, t, .35, 0, (-.9, .1), 0, 9, .2 + .3 * abs(math.sin(t * 9)), (1.2, .2), 0)
        C.act(t, 0, look=(lerp(0, .95, k), .1), wide=lerp(.2, 1, k), brow=-1, yaw=.15 * k, shake=k, arms=(.5, .3), blink=lt - .15)
        cam((lerp(1.0, -.2, ease(u)), lerp(-3.3, -2.5, u), lerp(1.2, 1.1, u)), (0, -.3, 1.0), 29, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_bath(S, T):
    """The memory, corrected: his lovely hot tub in scene one had lips, teeth and a mask."""
    M1.mood(6, 30, (.06, .025, .05), (.35, .10, .55), (1, .3, .05), 1.)
    V.ground(9., (60, 60), 200, amp=.6, flat=2.6)
    M1B = M1.back_city(93, 9, 6)
    m = V.rock("tb", 3.)
    R = K.empty("tub", (0, 0, 0))
    o = K.prim("torus", "tb", m, R, loc=(0, 0, .62), major_radius=.80, minor_radius=.30, major_segments=120, minor_segments=48)
    o.scale.z = 1.5
    for v in o.data.vertices:
        v.co *= 1 + .10 * K.fbm(v.co.x * 2, v.co.y * 2, v.co.z * 2, 5)
    lip = K.pbr("lp", (.80, .05, .06), .25, coat=.9, sss=.3)
    K.tube("l1", [(.98 * math.cos(a), -.18 - .98 * math.sin(a) * .98 + .0, .86) for a in [PI * i / 14 for i in range(15)]], .105, lip, R)
    th = K.pbr("te", (.95, .93, .86), .2, coat=1.)
    for i in range(11):
        a = PI * (i + .5) / 11
        K.prim("cube", "te", th, R, loc=(.84 * math.cos(a), -.16 - .84 * math.sin(a), 1.00), rot=(0, 0, -a + PI / 2), scale=(.085, .035, .10), bevel=.03, size=2)
    mk = K.pbr("mk", (.012, .010, .018), .5, coat=.4)
    for s in (-1, 1):
        K.prim("uv_sphere", "mm", mk, R, loc=(s * .34, .95, 1.62), scale=(.34, .12, .24), segments=48, ring_count=28)
    ey = Z5.eyes(R, .19, .34, .84, 1.62)
    wat = K.prim("cylinder", "wt", K.pbr("wt", (.55, .75, .10), .04, coat=1., emit=(.45, .75, .05), es=.5, alpha=.9), R, loc=(0, 0, .80), radius=.78, depth=.05, vertices=72)
    b = M5.footless()
    b.location = (0, 0, .30)
    F = M8.fizz(60, 5, ((-.7, .7), (-.6, .6), (.8, 2.4)), (.90, 1, .55), (.015, .07))
    d = K.pbr("dk", (1, .75, .05), .3, coat=.8)
    DK = K.empty("duck", (.42, -.42, .92))
    K.prim("uv_sphere", "d1", d, DK, scale=(.12, .15, .09), segments=32, ring_count=20)
    K.prim("uv_sphere", "d2", d, DK, loc=(0, -.10, .13), scale=(.075,) * 3, segments=28, ring_count=18)
    K.prim("cone", "d3", K.pbr("db", (1, .25, .02), .4), DK, loc=(0, -.19, .125), rot=(PI / 2, 0, 0), scale=(1.4, 1, .5), radius1=.035, radius2=.01, depth=.07, vertices=20)
    K.light("AREA", (-2.4, -3.8, 3.6), 300, (1, .93, .86), 1.4, (0, 0, 1.))
    K.light("AREA", (3, 1.8, 2.2), 230, (1, .35, .08), 1.5, (0, 0, 1.))
    p = T.w(18, 3) - T.w(18)

    def anim(t, lt, u):
        M1.run_smoke(M1B, t)
        for o_, q_, ph, v in F:
            o_.location = (q_.x, q_.y, .8 + (q_.z + t * .5 * v) % 1.6)
        k = ease(seg(lt, p - .3, p + .1))
        C.act(t, T.amp(t, "B"), look=(.8 * math.sin(t * 6) * k, -.7 * k), wide=k, brow=lerp(.8, -1, k), shake=k, nod=.10 * k, arms=(lerp(1.6 + .4 * math.sin(t * 7), 2.6, k), lerp(1.6 - .4 * math.sin(t * 7), 2.6, k)), blink=lt - .5)
        Z5.look(ey, 0, -.7, .19, lt - 1.0, .2 * k)
        DK.location.z = .92 + .02 * math.sin(t * 4)
        DK.rotation_euler = (0, .1 * math.sin(t * 3), .5)
        cam((lerp(-1.3, .5, ease(u)), lerp(-3.2, -4.0, u), lerp(1.2, 1.7, u)), (0, 0, lerp(1.0, 1.12, u)), 27, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_wall(S, T):
    """The tower wall, close: four of his screws, grown over with crystal. One of them is gold."""
    fl, E = loot_wall(.10, 95, .35)
    r = random.Random(4)
    L = []
    for i, (x, z_, c) in enumerate(((-1.0, 1.15, (.95, .60, .18)), (-.32, .78, (.72, .74, .78)), (.35, 1.28, (.85, .32, .12)), (1.02, .92, (1, .68, .10)))):
        s = Z6.screw("wsc%d" % i, c, 1.25 if i < 3 else 1.5, 46 if i < 3 else 26, i)
        s.location, s.rotation_euler = (x, .16, z_), (.42 + r.uniform(-.12, .12), r.uniform(-.45, .45), r.uniform(-.4, .4))
        L.append(s)
        for k in range(16):
            a = r.uniform(0, 2 * PI)
            q = r.uniform(.12, .34)
            c_ = K.prim("cone", "cw", K.pbr("cw%d" % (k % 3), [(1, .70, .20), (.35, .90, .80), (.95, .40, .18)][k % 3], .06, .35, coat=1., emit=[(1, .70, .20), (.35, .90, .80), (.95, .40, .18)][k % 3], es=.08), None,
                        loc=(x + q * math.cos(a), .36, z_ + q * math.sin(a)), rot=(PI / 2 + r.uniform(-.5, .5), r.uniform(-.5, .5), 0), radius1=.035, radius2=.006, depth=r.uniform(.15, .34), vertices=6)
            c_.data.polygons.foreach_set("use_smooth", [False] * len(c_.data.polygons))
    K.light("AREA", (-2.0, -2.2, 2.6), 130, (1, .95, .88), 1.2, (0, .3, 1))
    K.light("AREA", (2.4, -2.0, .4), 60, (.35, .85, 1), 1.2, (0, .3, 1))
    G = K.light("SPOT", (0, -2.4, 1.6), 200, (1, .95, .85), .06, (0, .3, 1), None, 26, .4)
    G.visible_camera = False
    gl = K.light("POINT", (1.02, -.15, 1.0), 0, GOLD, .1)
    p = T.we(19) - T.w(19) + .2

    def anim(t, lt, u):
        dust(E, t, .2)
        q = ease(seg(u, .05, .85))
        x = lerp(-1.1, .95, q)
        G.rotation_euler = (Vector((x, .3, 1.0)) - G.location).to_track_quat("-Z", "Y").to_euler()
        gl.data.energy = 4 * ease(seg(u, .6, .85)) * (1 + .25 * math.sin(t * 8))
        cam((lerp(-1.6, 1.0, q), lerp(-2.0, -1.55, u), lerp(1.35, 1.05, u)), (lerp(-.85, .95, q), .3, lerp(1.02, .95, u)), 30, roll=lerp(-.10, .07, u))
        return {}
    return anim
