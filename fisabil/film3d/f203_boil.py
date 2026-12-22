"""FILM 2, scene 3: why it does not boil, the probe that melted in 1979, and the stolen half soldier.

Lines: 0 B so hot and does not boil | 1 Z it wants to, the sea sits on it | 2 B like you on the suitcase | 3 Z the pressure stops the bubbles | 4 B who came here before us | 5 Z Alvin, it put a thermometer in the smoke |
6 B how hot was it | 7 Z they never knew, the thermometer melted | 8 B horror | 9 Z wait, the windows were of the same material | 10 B what is OUR window made of | 11 Z do not ask, back up slowly |
12 B where is the colonel | 13 Z the soldier? melted | 14 B only the head; the rest was here | 15 Z who steals half a soldier | 16 B who steals the feet of robots | 17 Z we question everybody
"""
import math
import random

try:
    import bpy
    import cast as C
    import f201_melt as M1
    import f202_city as M2
    import kit as K
    import vents as V
    from mathutils import Vector
    from m001_knock import GLASS, GUARD, HANG, MOUTH, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(3, 3, "NOAA Ocean Service"), (5, 5, "WHOI (1979)"), (7, 7, "WHOI (1979)"), (9, 9, "WHOI (1979)")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_pot)), dict(t0=w(1) - .25, f=live(s_sit)), dict(t0=w(2) - .25, f=live(s_case)), dict(t0=w(3) - .25, f=live(s_bubble)), dict(t0=w(4) - .3, f=live(s_who)),
            dict(t0=w(5) - .3, f=live(s_alvin)), dict(t0=w(6) - .25, f=live(s_probe)), dict(t0=w(7) - .25, f=live(s_noodle)), dict(t0=w(8) - .2, f=live(s_horror)), dict(t0=w(9) - .25, f=live(s_port)),
            dict(t0=w(10) - .3, f=live(s_ours)), dict(t0=w(11) - .3, f=live(s_tiptoe)), dict(t0=w(12) - .3, f=live(s_missing)), dict(t0=w(13) - .25, f=live(s_melted)), dict(t0=w(14) - .3, f=live(s_track)),
            dict(t0=w(15) - .3, f=live(s_half)), dict(t0=w(16) - .3, f=live(s_feet)), dict(t0=w(17) - .3, f=live(s_go))]


def pot(R, glass=True):
    """A glass pot full of water on a glowing vent. Unit: radius 1, height 1.3."""
    g = K.pbr("pg", (.80, .95, 1), .03, coat=1., alpha=.16)
    wa = K.pbr("pw", (.02, .42, .55), .04, coat=1., alpha=.55, emit=(.0, .30, .40), es=.25)
    brs = K.pbr("pb", (.95, .58, .17), .2, 1.)
    K.prim("cylinder", "pt", g, R, loc=(0, 0, .65), radius=1., depth=1.3, vertices=96, bevel=.06)
    K.prim("cylinder", "pw", wa, R, loc=(0, 0, .55), radius=.95, depth=1.02, vertices=96, bevel=.05)
    K.prim("torus", "pr", brs, R, loc=(0, 0, 1.30), major_radius=1.0, minor_radius=.05, major_segments=96)
    K.prim("torus", "pr", brs, R, loc=(0, 0, .03), major_radius=1.0, minor_radius=.06, major_segments=96)
    for s in (-1, 1):
        K.tube("ph", [(s * 1.0, 0, 1.0), (s * 1.38, 0, .98), (s * 1.38, 0, .55), (s * 1.0, 0, .50)], .065, brs, R)


def sea_giant():
    """The sea as a person: a huge calm drop with a belly and heavy eyelids. Unit about 2 wide."""
    R = K.empty("giant")
    m = K.pbr("sg", (.0, .16, .42), .08, coat=1., emit=(.0, .16, .42), es=.35, alpha=.93)
    lid = K.pbr("sl", (.0, .10, .30), .15, coat=1.)
    wh, bk = K.pbr("sw", (1, 1, 1), .1, coat=1.), K.pbr("sk", (.01, .01, .02), .05, coat=1.)
    rings = []
    n = 96
    v = []
    prof = [(0, 0), (1.35, .02), (1.62, .35), (1.55, .85), (1.22, 1.35), (.98, 1.75), (.92, 2.15), (.70, 2.60), (.36, 2.90), (.10, 3.12), (0, 3.2)]
    for r, z in prof:
        for i in range(n):
            a = 2 * PI * i / n
            v.append((r * math.cos(a), r * .85 * math.sin(a), z))
    o = K.mesh("sg", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(prof) - 1) for i in range(n)], m, R)
    s = o.modifiers.new("s", "SUBSURF")
    s.render_levels = 2
    E = []
    for s in (-1, 1):
        e = K.empty("se", (s * .36, -.72, 2.18), R)
        K.prim("uv_sphere", "s1", wh, e, scale=(.25, .14, .25), segments=40, ring_count=28)
        K.prim("uv_sphere", "s2", bk, e, loc=(0, -.115, -.06), scale=(.10, .05, .11), segments=28, ring_count=20)
        l = K.prim("uv_sphere", "s3", lid, e, loc=(0, -.01, .03), scale=(.27, .16, .27), segments=40, ring_count=28)
        K.keep(l, lambda c: c.z > .05)
        E.append(l)
        A = K.prim("uv_sphere", "sa", m, R, loc=(s * 1.32, -.35, 1.15), rot=(.3, s * .5, 0), scale=(.26, .28, .70), segments=40, ring_count=28)
        K.prim("uv_sphere", "sf", m, R, loc=(s * .80, -1.05, .22), scale=(.40, .60, .32), segments=40, ring_count=28)
    K.tube("sm", [(-.20, -.90, 1.78), (0, -.95, 1.73), (.20, -.90, 1.78)], .030, bk, R)
    return R


def stage(seed=61, amp=.5):
    M1.mood()
    g, h = V.ground(9., (60, 60), 220, amp=amp, flat=3.2)
    B = M1.back_city(seed, 10, 6)
    E = V.embers(90, ((-5, 5), (-3, 7), (0, 5)), 6, size=(.008, .024))
    return h, B, E


def tick(B, E, t):
    M1.run_smoke(B, t)
    V.ember_move(E, t, ((-5, 5), (-3, 7), (0, 5)), .6)


def lights(tgt, k=1.):
    K.light("AREA", (-3.0, -4.2, 4.2), 300 * k, (1, .92, .82), 1.5, tgt)
    K.light("AREA", (3.4, 1.6, 1.0), 170 * k, (1, .28, .04), 1.5, tgt)
    K.light("AREA", (-3.8, 3.0, 2.8), 260 * k, (.08, .70, .66), 2., tgt)


def s_pot(S, T):
    """A pot on a stove hotter than any kitchen. Not one bubble."""
    h, B, E = stage()
    _, mo = V.tower("st", .75, 1.05, 5, V.rock("stv", 11.), None, (0, 0, -.1), 2, 90, 60, .6)
    R = K.empty("pot", (0, 0, .72))
    pot(R)
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (-1.75, -.55, .05), (0, 0, .75), (1.05,) * 3
    lights((0, 0, 1.2))
    K.light("POINT", (0, 0, .80), 60, (1, .25, .02), .3)

    def anim(t, lt, u):
        tick(B, E, t)
        R.location.z = .72 + .004 * math.sin(t * 40)
        C.act(t, T.amp(t, "B"), look=(.8, .3), wide=.4, brow=.5, yaw=.35, tilt=.22 * math.sin(t * 1.6), nod=.05, arms=(.3, 1.2 + .1 * math.sin(t * 6)), blink=lt - 1.2)
        cam((lerp(1.9, -.2, ease(u)), lerp(-4.9, -4.3, u), lerp(2.7, 1.45, ease(u))), (lerp(0, -.65, u), 0, lerp(1.1, 1.2, u)), 29, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_sit(S, T):
    """The water heaves; the lid jumps; and the sea sits down on it, slowly, like an aunt on a sofa."""
    h, B, E = stage(67)
    V.tower("st", .75, 1.05, 5, V.rock("stv", 11.), None, (0, 0, -.1), 2, 90, 60, .6)
    R = K.empty("pot", (0, 0, .72))
    pot(R)
    lid = K.empty("lid", (0, 0, 1.36), R)
    brs = K.pbr("lb", (.95, .58, .17), .2, 1.)
    K.prim("uv_sphere", "ld", brs, lid, scale=(1.02, 1.02, .22), segments=72, ring_count=36)
    G = sea_giant()
    G.scale = (.95,) * 3
    lights((0, 0, 2), 1.3)
    p = T.w(1, 2) - T.w(1) + .15

    def anim(t, lt, u):
        tick(B, E, t)
        q = ease(seg(lt, p, p + .55))
        jig = (1 - q) * abs(math.sin(t * 15))
        lid.location.z = 1.36 + .22 * jig * seg(lt, 0, .3)
        lid.rotation_euler = (.12 * jig * math.sin(t * 9), .12 * jig, 0)
        sq = math.exp(-4 * max(0, lt - p - .5)) * math.sin(max(0, lt - p - .5) * 13) * (lt > p + .5)
        G.location = (0, .05, lerp(6.2, 2.20, q))
        G.scale = (.95 * (1 + .10 * sq), .95 * (1 + .10 * sq), .95 * (1 - .14 * sq))
        R.scale = (1 + .05 * q, 1 + .05 * q, 1 - .07 * q)
        G.rotation_euler = (0, .03 * math.sin(t * 1.4), .15 * math.sin(t * .8))
        cam((lerp(-2.6, 1.4, ease(u)), lerp(-6.6, -7.4, u), lerp(1.4, 2.6, u)), (0, 0, lerp(1.7, 2.7, ease(seg(u, .2, .9)))), 28, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_case(S, T):
    """Flash of home: Ziad fights a suitcase that has eaten the whole wardrobe."""
    K.world((.10, .06, .03), 1)
    wall, flo = K.pbr("wl", (.92, .52, .20), .8, bump=.05), K.pbr("fl", (.40, .17, .06), .35, coat=.4, bump=.08, bscale=3)
    K.prim("cube", "w", wall, None, loc=(0, 2.2, 2), scale=(6, .1, 3), size=2)
    K.prim("cube", "f", flo, None, loc=(0, 0, -.1), scale=(6, 6, .1), size=2)
    K.prim("cylinder", "rug", K.pbr("rg", (.02, .33, .36), .95, bump=.4, bscale=60), None, loc=(0, 0, .01), radius=1.9, depth=.03, vertices=96)
    red, dk, brs = K.pbr("sc", (.70, .04, .05), .4, coat=.4, bump=.1, bscale=30), K.pbr("sd", (.10, .03, .02), .5), K.pbr("sb", (.95, .58, .17), .2, 1.)
    lo = K.prim("cube", "lo", red, None, loc=(0, -.55, .24), scale=(.75, .48, .20), bevel=.06, size=2)
    U = K.empty("up", (0, -.10, .45))
    K.prim("cube", "u", red, U, loc=(0, -.47, .14), scale=(.75, .48, .14), bevel=.06, size=2)
    K.tube("hd", [(-.16, -.95, .10), (-.14, -1.05, .11), (.14, -1.05, .11), (.16, -.95, .10)], .028, dk, U)
    r = random.Random(4)
    cl = []
    for i in range(16):
        c = [(1, .70, .05), (.02, .55, .50), (.95, .30, .05), (.90, .88, .80), (.10, .20, .65)][i % 5]
        o = K.prim("uv_sphere", "cl", K.pbr("cl%d" % i, c, .85, bump=.3, bscale=9), None, loc=(-.66 + .088 * i, -.99 + .06 * math.sin(i * 2), .47), scale=(.085, .15 + .05 * r.random(), .07), segments=24, ring_count=16)
        cl.append(o)
    K.tube("sl", [(.70, -.7, .47), (.95, -.8, .42), (1.0, -.85, .2), (1.02, -.9, .05)], .055, K.pbr("slv", (.90, .88, .80), .85), None)
    z = C.ziad((0, .22, 0), 0)
    K.light("AREA", (-2.4, -3.2, 3.4), 170, (1, .92, .80), 1.4, (0, 0, .8))
    K.light("AREA", (2.6, -2.0, 1.6), 60, (.4, .7, 1), 1.2, (0, 0, .8))

    def anim(t, lt, u):
        j = abs(math.sin(lt * 8.5))
        U.rotation_euler = (-.20 - .22 * j, 0, .02 * math.sin(t * 17))
        for i, o in enumerate(cl):
            o.scale.z = .07 + .035 * j * (.5 + .5 * math.sin(i * 1.7))
        y = .92 + .16 * j
        hands(z, ((.26, -.50, y, -.1, 1.0), (-.26, -.50, y, -.1, 1.0)))
        z.location.z = .05 * j
        K.face(z, brows=-.5, lids=-.35, jaw=.35 + .3 * j, pitch=.18, lean=.30, yaw=.10 * math.sin(t * 5))
        cam((lerp(1.6, .2, ease(u)), lerp(-3.7, -3.1, u), lerp(.65, 1.15, u)), (.04, -.2, .95), 29, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_bubble(S, T):
    """Close in the hot water: a bubble puffs up its chest, and the sea squeezes it back to nothing."""
    K.world((.05, .012, .004), 1)
    K.Fog(5, 18, (.30, .06, .01), .8)
    V.glow("gg", (1, .30, .03), .9, (0, 12, -4), (16, 1, 9))
    V.glow("gb", (.02, .35, .75), .7, (0, 14, 8), (20, 1, 10))
    g = K.pbr("bg", (1, .95, .9), .02, coat=1., alpha=.22, emit=(1, .55, .2), es=.12)
    wh, bk = K.pbr("ew", (1, 1, 1), .1, coat=1.), K.pbr("eb", (.01, .01, .02), .05, coat=1.)
    BB = []
    r = random.Random(8)
    for i in range(7):
        e = K.empty("bb")
        K.prim("uv_sphere", "b", g, e, segments=64, ring_count=40)
        for s in (-1, 1):
            K.prim("uv_sphere", "w", wh, e, loc=(s * .30, -.88, .18), scale=(.21, .09, .26), segments=28, ring_count=20)
            K.prim("uv_sphere", "p", bk, e, loc=(s * .28, -.965, .16), scale=(.09, .04, .13), segments=20, ring_count=14)
        mo = K.prim("uv_sphere", "m", bk, e, loc=(0, -.93, -.26), scale=(.13, .05, .09), segments=20, ring_count=14)
        BB.append((e, mo, [(0, 0, 0), (-2.3, 1.8, .9), (2.2, 1.4, -.7), (-1.7, 1., -1.5), (1.6, 2.4, 1.6), (3.4, 3, .5), (-3.6, 3, -.6)][i], [.95, .6, .55, .4, .5, .6, .6][i], r.uniform(0, 2)))
    am = K.pbr("arr", (.01, .40, 1), .12, coat=1., emit=(.01, .40, 1), es=.9)
    Ar = []
    for k in range(12):
        e = K.empty("ar")
        K.prim("cone", "ah", am, e, loc=(.10, 0, 0), rot=(0, -PI / 2, 0), radius1=.10, radius2=.006, depth=.20, vertices=24)
        K.prim("cylinder", "as", am, e, loc=(.32, 0, 0), rot=(0, PI / 2, 0), radius=.038, depth=.26, vertices=20)
        Ar.append((e, 2 * PI * k / 12 + .2))
    K.light("AREA", (-2.5, -4, 3), 260, (1, .95, .88), 1.6, (0, 0, 0))
    K.light("AREA", (1, 1.5, -3.5), 420, (1, .32, .04), 2., (0, 0, 0))
    K.light("AREA", (3, -1, 3), 200, (.2, .55, 1), 1.6, (0, 0, 0))
    q0 = T.w(3, 1) - T.w(3) + .25

    def anim(t, lt, u):
        gr = ease(seg(lt, 0, q0))
        sq = ease(seg(lt, q0, q0 + .45))
        for e, mo, p, s, ph in BB:
            k = s * (lerp(.25, 1.0, gr) * (1 - sq) + .13 * sq) * (1 + .05 * math.sin(t * 14 + ph))
            wob = .10 * sq * (1 - seg(lt, q0 + .5, q0 + 1.2)) * math.sin(t * 40)
            e.scale = (k * (1 + wob), k, k * (1 - wob))
            e.location = (p[0] + .05 * math.sin(t * 2 + ph), p[1], p[2] + .06 * math.sin(t * 1.6 + ph))
            mo.scale = (.13 * (1 + .6 * sq), .05, .05 + .10 * sq)
        for e, a in Ar:
            rr = lerp(3.2, .42, sq) + .04 * math.sin(t * 22)
            e.location = (rr * math.cos(a), -.05, rr * math.sin(a))
            e.rotation_euler = (0, -a, 0)
            e.scale = (1.15,) * 3
        cam((lerp(.9, -.5, u), lerp(-5.8, -4.0, ease(u)), lerp(-.5, .35, u)), (0, 0, 0), 31, roll=lerp(-.12, .08, u))
        return {}
    return anim


def s_who(S, T):
    """The curious robot, chin on the dashboard."""
    B, W, z, b, E = M2.two_shot((-.2, 0, 2.0))

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-3, 3), (-2.2, 4), (.6, 4)), .6)
        V.walk(W, t, .8, .1)
        hands(z, ((.22, -.50, 1.18, .1, .9), (-.22, -.50, 1.18, .1, .9)))
        K.face(z, brows=.2, yaw=-.35 * ease(seg(lt, .2, .6)), blink=lt - .9)
        C.act(t, T.amp(t, "B"), look=(.6, .3), wide=.35, brow=.3, yaw=.5 * ease(seg(lt, .1, .5)), tilt=-.12, arms=(.9, .3), blink=lt - .5)
        cam((lerp(-1.6, -.9, u), lerp(-2.2, -2.5, u), lerp(2.3, 1.9, u)), (-.02, 0, 2.0), 32, roll=lerp(.10, -.02, u))
        return {}
    return anim


def alvin():
    """The research submarine Alvin: white hull, red sail, one round window in front, two thin arms."""
    R = K.empty("alvin")
    wh, rd, dk, stl, gl = (K.pbr("a_w", (.88, .89, .88), .35, coat=.4, bump=.02, bscale=5), K.pbr("a_r", (.80, .06, .02), .35, coat=.4), K.pbr("a_d", (.02, .025, .03), .4, coat=.4),
                           K.pbr("a_s", (.55, .58, .62), .22, 1.), K.pbr("a_g", (.02, .10, .14), .03, coat=1., emit=(1, .62, .22), es=.7))
    n, prof = 72, [(-1.55, .0, .0), (-1.52, .45, .42), (-1.2, .82, .78), (-.6, .98, .92), (.3, 1.0, .90), (1.3, .90, .80), (2.2, .66, .60), (3.0, .36, .36), (3.4, .16, .18), (3.42, 0, 0)]
    v = [(x_ * math.cos(2 * PI * i / n), y, z_ * math.sin(2 * PI * i / n)) for y, x_, z_ in prof for i in range(n)]
    h = K.mesh("ah", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(prof) - 1) for i in range(n)], wh, R)
    h.modifiers.new("s", "SUBSURF").render_levels = 2
    K.prim("cube", "sail", rd, R, loc=(0, .15, 1.20), scale=(.34, .72, .52), bevel=.16, size=2)
    K.prim("cube", "band", rd, R, loc=(0, 1.2, 0), scale=(.905, .10, .10), bevel=.05, size=2)
    for x in (-.52, 0, .52):
        q = 1 if x == 0 else .62
        y = -1.50 if x == 0 else -1.32
        K.prim("cylinder", "wr", stl, R, loc=(x, y, .10), rot=(PI / 2, 0, x * .8), radius=.25 * q, depth=.16, vertices=64, bevel=.02)
        K.prim("uv_sphere", "wg", gl, R, loc=(x * 1.02, y - .05, .10), scale=(.19 * q, .07, .19 * q), segments=48, ring_count=28)
    for s in (-1, 1):
        K.prim("cylinder", "li", dk, R, loc=(s * .55, -1.35, .92), rot=(PI / 2, 0, 0), radius=.13, depth=.2, vertices=40, bevel=.02)
        K.prim("uv_sphere", "le", K.pbr("a_l", (1, .95, .8), .1, emit=(1, .92, .7), es=2.5), R, loc=(s * .55, -1.45, .92), scale=(.105, .05, .105), segments=32, ring_count=20)
        K.tube("rk", [(s * .75, -1.0, -.72), (s * .72, -1.7, -.80), (s * .30, -2.0, -.80), (0, -2.0, -.80)], .045, stl, R)
    K.prim("torus", "pr", stl, R, loc=(0, 3.5, 0), rot=(PI / 2, 0, 0), major_radius=.55, minor_radius=.05, major_segments=64)
    P = K.empty("prop", (0, 3.45, 0), R)
    for k in range(3):
        K.prim("cube", "bl", stl, P, rot=(0, 2 * PI * k / 3, 0), loc=(.26 * math.sin(2 * PI * k / 3), 0, .26 * math.cos(2 * PI * k / 3)), scale=(.09, .02, .24), bevel=.02, size=2)
    return R, P


def probe_pts(k, t, L=1.6):
    """The probe as a rod (k=0) that turns into boiled spaghetti (k=1), along -y from the origin."""
    out = []
    for i in range(9):
        q = i / 8
        out.append((.05 * k * math.sin(q * 7 + t * 3) * q, -L * q * (1 - .35 * k * q), -.95 * k * q ** 2.2 + .03 * k * math.sin(q * 9 + t * 2)))
    return out


def probe(R):
    stl = K.pbr("prs", (.60, .63, .67), .2, 1.)
    wh = K.pbr("prw", (.92, .90, .82), .25, coat=.6)
    K.prim("cube", "grip", K.pbr("prg", (.03, .03, .035), .5), R, loc=(0, .12, 0), scale=(.07, .16, .07), bevel=.03, size=2)
    K.prim("cylinder", "gb", stl, R, loc=(0, -.05, 0), rot=(PI / 2, 0, 0), radius=.06, depth=.08, vertices=32)
    o = K.tube("rod", probe_pts(0, 0), .030, wh, R)
    tip = K.prim("uv_sphere", "tip", K.pbr("prt", (.90, .10, .03), .25, coat=.8), R, scale=(.055,) * 3, segments=28, ring_count=20)

    def pose(k, t):
        p = probe_pts(k, t)
        for b, c in zip(o.data.splines[0].bezier_points, p):
            b.co = c
        tip.location = p[-1]
        s = .055 * (1 + .5 * k)
        tip.scale = (s, s, s * (1 + .5 * k))
        return p[-1]
    return pose


def alvin_set(seed, arm_z=.0):
    h, B, E = stage(seed, .5)
    R, P = alvin()
    R.location = (0, .9, 1.75)
    J = K.empty("pr", (.55, -.95, 1.15))
    K.tube("ma", [(.72, -.35, 1.05), (.95, -.60, 1.35), (.62, -.85, 1.18), (.55, -.90, 1.15)], .055, K.pbr("mas", (.60, .63, .67), .2, 1.), None)
    pose = probe(J)
    _, mo = V.tower("vt", .95, .45, 33, V.rock("vtm", 8.), None, (.55, -2.55, 0), 3, 72, 70, .5)
    P2 = V.smoke(50, 4)
    at = Vector((.55, -2.55, 0)) + mo[0][0]
    return h, B, E, R, P, J, pose, P2, at


def s_alvin(S, T):
    """1979: a white submarine glides in and holds out a long thermometer, politely."""
    h, B, E, R, P, J, pose, P2, at = alvin_set(71)
    lights((0, 0, 1.5), 1.25)
    rest = [(o, o.location.copy()) for o in (R, J, bpy.data.objects["ma"])]
    p = T.w(5, 2) - T.w(5) + .2

    def anim(t, lt, u):
        tick(B, E, t)
        V.smoke_move(P2, at, t, .20, 5.5, .36, 1.2, (.05, 0))
        q = 1 - ease(seg(lt, -.4, p + .9))
        d = Vector((0, 2.6 * q, .5 * q + .03 * math.sin(t * 1.5)))
        for o, r in rest:
            o.location = r + d
        P.rotation_euler = (0, t * 9, 0)
        pose(0, t)
        cam((lerp(-5.4, -3.4, ease(u)), lerp(-4.6, -5.0, u), lerp(.9, 1.7, u)), (lerp(.2, .3, u), lerp(.6, -.9, u), 1.55), 28, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_probe(S, T):
    """The red tip goes into the black."""
    h, B, E, R, P, J, pose, P2, at = alvin_set(73)
    lights((.5, -2, 1.3))
    o1, r1 = J, J.location.copy()

    def anim(t, lt, u):
        tick(B, E, t)
        V.smoke_move(P2, at, t, .20, 5.5, .36, 1.2, (.05, 0))
        J.location = r1 + Vector((0, .35 * (1 - ease(u)), .12))
        pose(.10 * seg(u, .7, 1), t)
        cam((lerp(2.3, 1.5, ease(u)), lerp(-3.6, -3.5, u), lerp(1.9, 1.45, u)), (.5, lerp(-1.6, -2.3, u), 1.28), 33, roll=lerp(-.10, .04, u))
        return {}
    return anim


def s_noodle(S, T):
    """Out it comes: cooked."""
    h, B, E, R, P, J, pose, P2, at = alvin_set(79)
    lights((.4, -1.5, 1.2))
    r1 = J.location.copy()
    p = T.w(7, 2) - T.w(7) + .2
    D = V.drops(4, bpy.data.materials["prw"])

    def anim(t, lt, u):
        tick(B, E, t)
        V.smoke_move(P2, at, t, .20, 5.5, .36, 1.2, (.05, 0))
        J.location = r1 + Vector((-.25 * ease(seg(lt, .1, 1.1)), .55 * ease(seg(lt, .0, 1.0)), .32))
        k = ease(seg(lt, .3, p + .5))
        e = pose(k, t)
        a = J.location + Vector(e)
        V.drop_move(D, (a.x, a.y, a.z - .04), .06, lt, .9, .04, p)
        cam((lerp(-1.9, -.7, ease(u)), lerp(-3.7, -3.2, u), lerp(1.05, 1.5, u)), (.28, lerp(-1.5, -1.3, u), 1.18), 31, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_horror(S, T):
    """The robot covers his eyes. Then looks through his fingers."""
    B, W, z, b, E = M2.two_shot((-.3, 0, 2.0))

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-3, 3), (-2.2, 4), (.6, 4)), .6)
        V.walk(W, t, 0)
        hands(z, HANG)
        K.face(z, brows=.5, yaw=-.4)
        k = ease(seg(lt, .05, .3))
        C.act(t, T.amp(t, "B") * 1.3, look=(.1, .2), wide=1, brow=-1, yaw=.10 * math.sin(lt * 14) * (1 - u), nod=-.10, arms=(2.75 * k, 2.75 * k), shake=2.)
        cam((lerp(.1, -.55, u), lerp(-2.6, -1.55, ease(u)), lerp(1.7, 2.0, u)), (-.40, -.1, 1.96), 30, roll=lerp(-.12, .10, u))
        return {}
    return anim


def s_port(S, T):
    """Alvin's own window: the same plastic, a few steps from the same smoke. The glow crawls over it."""
    h, B, E, R, P, J, pose, P2, at = alvin_set(83)
    lights((0, -.6, 1.8), .55)
    g = K.light("AREA", (.5, -2.4, 1.3), 34, (1, .25, .02), .6, (0, -.6, 1.85))
    p = T.w(9, 2) - T.w(9) + .2

    def anim(t, lt, u):
        tick(B, E, t)
        V.smoke_move(P2, at, t, .20, 5.5, .36, 1.2, (-.10, .10))
        pose(1, t)
        g.data.energy = 34 * (1 + 1.4 * ease(seg(lt, p, p + .6)) * (1 + .3 * math.sin(t * 13)))
        cam((lerp(-2.7, -.85, ease(u)), lerp(-3.0, -2.3, ease(u)), lerp(2.5, 1.95, u)), (lerp(.2, .03, u), -.6, 1.83), 34, roll=lerp(.12, -.06, u))
        return {}
    return anim


def s_ours(S, T):
    """He turns his head very slowly to the dome around him and taps it."""
    B, W, z, b, E = M2.two_shot((-.3, 0, 2.0))

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-3, 3), (-2.2, 4), (.6, 4)), .6)
        V.walk(W, t, 0)
        hands(z, HANG)
        K.face(z, brows=.8, lids=.4, yaw=-.5, blink=lt - 1.1)
        k = ease(seg(lt, .5, 1.3))
        tap = abs(math.sin(max(0, lt - 1.3) * 8)) * (1.3 < lt < 2.2)
        C.act(t, T.amp(t, "B"), look=(-.7 * k, .5 * k), wide=.25 + .6 * k, brow=-.7, yaw=-.55 * k, tilt=-.08 * k, arms=((1.9 + .22 * tap) * k, .2), blink=lt - .3)
        cam((lerp(-.1, -1.1, ease(u)), lerp(-2.45, -2.2, u), lerp(1.75, 2.05, u)), (-.42, -.1, 1.97), 32, roll=lerp(.05, -.10, u))
        return {}
    return anim


def s_tiptoe(S, T):
    """Six legs on tiptoe, backwards."""
    ctx = M1.set_out(91, (.9, -1.4))
    W, z, b = M2.ride()

    def anim(t, lt, u):
        M1.run(ctx, t)
        q = lt * .30
        V.walk(W, -t, .55, .35, .75)
        W["root"].location, W["root"].rotation_euler = (-.7, .8 + q, .10), (0, 0, .28)
        hands(z, ((.20, -.50, 1.20, .1, .9), (-.20, -.50, 1.20, .1, .9)))
        K.face(z, brows=.9, lids=.7, jaw=T.amp(t, "Z") * .7, yaw=.25 * math.sin(lt * 1.8), pitch=.05)
        C.act(t, 0, look=(.5 * math.sin(lt * 3), 0), wide=.9, brow=-1, arms=(2.7, 2.7), shake=1.)
        cam((lerp(3.3, 2.3, u), lerp(-4.7, -5.4, u), lerp(.35, .9, u)), (lerp(-.5, -.4, u), lerp(.5, 1.0, u), lerp(1.1, 1.35, u)), 27, roll=lerp(-.10, .04, u))
        return {}
    return anim


def melted_foot():
    so = V.soldier(.42)
    V.melt(so, .8, 0, True, .2)
    return so


def s_missing(S, T):
    """A clean ring in the dust where half a soldier stood."""
    ctx = M1.set_out(97, (-1.5, 1.2))
    h = ctx[0]
    b = C.robot()
    b.location, b.rotation_euler = (.62, .10, h(.6, .1) - .12), (0, 0, -.5)
    for o in [o for o in b.children if o.name.startswith(("wheel", "axle"))]:
        bpy.data.objects.remove(o)
    K.prim("torus", "rg", K.pbr("rg", (.50, .52, .57), .3, 1.), None, loc=(-.10, -.95, h(-.1, -.95) + .02), major_radius=.13, minor_radius=.012, major_segments=64)
    K.prim("cylinder", "cl", K.pbr("cl", (.012, .010, .010), .9), None, loc=(-.10, -.95, h(-.1, -.95) + .012), radius=.125, depth=.012, vertices=64)

    def anim(t, lt, u):
        M1.run(ctx, t)
        k = ease(seg(lt, .5, .9))
        C.act(t, T.amp(t, "B"), look=(-.7, -.9), wide=.5 * k, brow=-.7, yaw=-.15, nod=.38, arms=(.9 * k, .9 * k), blink=lt - .3)
        cam((lerp(-1.4, -.65, ease(u)), lerp(-2.5, -2.65, u), lerp(.25, .75, u)), (lerp(.0, .25, u), -.4, lerp(.25, .62, u)), 29, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_melted(S, T):
    """Ziad shrugs, sure of himself."""
    B, W, z, E = M1.in_dome()

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-3, 3), (-2.2, 4), (.6, 4)), .6)
        V.walk(W, t, 0)
        k = math.sin(PI * seg(lt, .3, 1.4))
        hands(z, HANG, ((.52, -.30, 1.30, .1, .6), (-.52, -.30, 1.30, .1, .6)), k)
        K.face(z, brows=.6 * k, jaw=T.amp(t, "Z"), yaw=.12, pitch=.02, lean=.04, blink=lt - .4)
        cam((lerp(-.7, .2, u), lerp(-2.7, -2.4, u), lerp(2.35, 2.05, u)), (0, -.2, 2.0), 31, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_track(S, T):
    """The memory of what stood here: the body whole, only the head a silver blob."""
    ctx = M1.set_out(101, (.9, .8))
    h = ctx[0]
    so = V.soldier(.62)
    so[0].location = (0, -1.0, h(0, -1.0) + .01)
    D = V.drops(2, bpy.data.materials["lead"])
    ghost = K.pbr("gh", (.2, .9, .85), .2, emit=(.1, .9, .85), es=.8, alpha=.25)
    p = T.w(14, 5) - T.w(14) + .1

    def anim(t, lt, u):
        M1.run(ctx, t)
        V.melt(so, .62, t, True, .25)
        q = ease(seg(lt, p + .2, p + .7))
        so[0].scale = (.62 * (1 - q) + .0001,) * 3
        so[0].location.z = h(0, -1.0) + .01 + .5 * q
        so[0].rotation_euler = (0, 0, lt * .5 + 9 * q)
        V.drop_move(D, (.08, -1.05, h(0, -1) + .36), h(0, -1) + .03, lt, 1.1, .02, .1)
        for o, _ in D:
            o.hide_render = o.hide_render or q > .05
        a = lerp(-2.1, -1.2, u)
        cam((1.75 * math.cos(a), -1.0 + 1.75 * math.sin(a), lerp(.35, .75, u)), (0, -1.0, lerp(.40, .32, u)), 33, roll=lerp(-.07, .07, u))
        return {}
    return anim


def s_half(S, T):
    """Ziad thinks with his whole face."""
    B, W, z, E = M1.in_dome()

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-3, 3), (-2.2, 4), (.6, 4)), .6)
        V.walk(W, t, 0)
        hands(z, ((.17, -.36, 1.33, -1.0, .9), (-.20, -.36, 1.12, -.1, 1.4)), HANG, 0)
        K.face(z, brows=lerp(.1, .9, ease(seg(lt, .3, .7))), lids=-.25, jaw=T.amp(t, "Z"), yaw=lerp(-.35, .25, ease(u)), pitch=-.10, blink=lt - 1.)
        cam((lerp(.9, .35, ease(u)), lerp(-1.9, -1.55, u), lerp(1.85, 2.1, u)), (0, -.2, 2.08), 33, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_feet(S, T):
    """The answer hops in on a bare fork."""
    ctx = M1.set_out(103, (1.6, 1.3))
    h = ctx[0]
    b = C.robot()
    for o in [o for o in b.children if o.name.startswith(("wheel", "axle"))]:
        bpy.data.objects.remove(o)

    def anim(t, lt, u):
        M1.run(ctx, t)
        j = (lt * 2.6) % 1
        x = lerp(-1.4, .15, ease(seg(lt, 0, 1.5)))
        hop = math.sin(PI * j) * (lt < 1.5)
        b.location = (x, -.7, h(x, -.7) - .10 + .22 * hop)
        b.scale = (1, 1, 1 + .06 * hop)
        b.rotation_euler = (0, .12 * math.sin(lt * 8) * (lt < 1.5), .1)
        k = ease(seg(lt, 1.0, 1.4))
        C.act(t, T.amp(t, "B"), look=(.1, -.2 + .2 * k), wide=.4, brow=-.9 + 1.2 * k, yaw=.1, arms=(1.2 * k, 1.2 * k), tilt=.08 * math.sin(t * 3), blink=lt - .7)
        cam((lerp(-.6, .6, u), lerp(-3.6, -2.7, ease(u)), lerp(.5, .95, u)), (lerp(-.7, .15, ease(seg(lt, 0, 1.5))), -.7, .82), 29, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_go(S, T):
    """The lamps go on like police lights, and the machine marches into the city."""
    M1.mood(10, 60)
    V.ground(9., (110, 110), 240, amp=1., flat=4.)
    B = M2.city(12, 12, 9, 40, 16)
    W, z, b = M2.ride()
    K.light("AREA", (-6, -6, 8), 1200, (1, .90, .78), 3, (0, 2, 1))
    K.light("AREA", (8, 8, 2), 1000, (1, .28, .04), 4, (0, 6, 2))
    K.light("AREA", (-9, 14, 8), 1800, (.06, .65, .65), 5, (0, 10, 3))
    E = V.embers(130, ((-10, 10), (-4, 20), (0, 10)), 15, size=(.012, .036))
    c = [K.light("POINT", (s * .9, -1.6, 2.5), 0, col, .1, None, W["body"]) for s, col in ((-1, (1, .03, .02)), (1, (.03, .25, 1)))]

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-10, 10), (-4, 20), (0, 10)), .6)
        V.walk(W, t, 1.5, 0, .55)
        W["root"].location, W["root"].rotation_euler = (lerp(-.5, .8, u), lerp(4.5, -.6, u), .05), (0, 0, .20)
        for k, l in enumerate(c):
            l.data.energy = 260 * (math.sin(t * 13 + PI * k) > 0) * (lt > .3)
        hands(z, GUARD)
        K.face(z, brows=-.4, lids=.1, jaw=T.amp(t, "Z"))
        C.act(t, 0, look=(0, .1), brow=-.4, arms=(2.6, .6))
        cam((lerp(-2.6, -1.4, u), lerp(-5.6, -6.2, u), lerp(.5, .8, u)), (lerp(-.4, .5, u), lerp(3, -.5, u), lerp(1.9, 1.7, u)), 25, roll=lerp(.09, -.07, u))
        return {}
    return anim
