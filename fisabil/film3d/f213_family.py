"""FILM 2, scene 13: the verdict. You cannot arrest your own grandfather.

Lines: 0 B the thief builds, feeds and warms, shall we arrest him | 1 Z perhaps we cannot, he may be our grandfather | 2 B your grandfather, mine is a wrench | 3 Z some scientists think life began in a place like this |
4 B here, between rotten eggs and melted lead | 5 Z here there is energy, and minerals, and water, and no need for the sun | 6 B and the others | 7 Z they say it began on land, and the case is open | 8 B so, water and rock and fire, is this your family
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
    import f212_fall as M12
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
FULL = ()
SOURCES = [(3, 3, "NASA JPL"), (7, 7, "Scientific American")]
WARM, SEA = (1, .55, .16), (.04, .60, .55)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_feeds)), dict(t0=w(0, 4) - .25, f=live(s_cuffs)), dict(t0=w(1) - .3, f=live(s_hold)), dict(t0=w(1, 3) - .3, f=live(s_portrait)), dict(t0=w(2) - .3, f=live(s_yours)),
            dict(t0=w(2, 3) - .3, f=live(s_wrench)), dict(t0=w(3) - .3, f=live(s_ancient)), dict(t0=w(3, 6) - .3, f=live(s_cell)), dict(t0=w(4) - .3, f=live(s_here)), dict(t0=w(5) - .3, f=live(s_three)),
            dict(t0=w(5, 4) - .3, f=live(s_nosun)), dict(t0=w(6) - .25, f=live(s_pond)), dict(t0=w(7, 3) - .3, f=live(s_scale)), dict(t0=w(8) - .3, f=live(s_pose)), dict(t0=w(8, 4) - .3, f=live(s_family))]


def reef(seed=111, tgt=(0, 0, .8), k=1., amp=.35):
    """The city in a good mood: honey light on teal water."""
    M1.mood(7, 34, (.030, .050, .040), SEA, WARM, 1.1, (.006, .016, .018))
    _, h = V.ground(18., (60, 60), 200, (.050, .042, .036), (.28, .15, .05), 0, amp, 2.8)
    B = M1.back_city(seed, 9, 6, 2.5)
    E = V.embers(80, ((-4.5, 4.5), (-2.5, 6), (0, 4.5)), 6, (1, .72, .30), (.005, .016))
    K.light("AREA", (-2.8, -4.0, 4.0), 260 * k, (1, .93, .84), 1.4, tgt)
    K.light("AREA", (3.4, 2.2, 2.4), 230 * k, WARM, 1.6, tgt)
    K.light("AREA", (-3.4, 2.4, 1.6), 170 * k, SEA, 1.6, tgt)
    return h, B, E


def tick(B, E, t):
    M1.run_smoke(B, t)
    V.ember_move(E, t, ((-4.5, 4.5), (-2.5, 6), (0, 4.5)), .25)


def cuffs(parent=None, s=1.):
    m = K.pbr("cf", (.70, .73, .78), .15, 1.)
    R = K.empty("cuffs", (0, 0, 0), parent)
    for q in (-1, 1):
        K.prim("torus", "c1", m, R, loc=(q * .17 * s, 0, 0), rot=(PI / 2, 0, 0), major_radius=.095 * s, minor_radius=.018 * s, major_segments=48)
    for i in range(3):
        K.prim("torus", "c2", m, R, loc=((i - 1) * .04 * s, 0, 0), rot=(0 if i % 2 else PI / 2, 0, 0), scale=(1.5, 1, 1), major_radius=.018 * s, minor_radius=.006 * s, major_segments=20)
    return R


def s_feeds(S, T):
    """The thief at home: apron on, ladling hot soup to a snail, a crab and three shrimps."""
    h, B, E = reef()
    D = Z6.drop(bag=False)
    D["root"].location, D["root"].scale = (0, .30, .30), (1.25,) * 3
    ap = K.pbr("ap", (.95, .93, .88), .8, bump=.2, bscale=20)
    K.prim("uv_sphere", "ap", ap, D["body"], loc=(0, -.17, .25), scale=(.27, .235, .20), segments=48, ring_count=30)
    st = K.pbr("po", (.75, .16, .05), .25, coat=.8)
    P = K.empty("pot", (0, -.75, -.10))
    P.scale = (.85,) * 3
    K.prim("cylinder", "p1", st, P, loc=(0, 0, .32), radius=.38, depth=.40, vertices=72, bevel=.05)
    K.prim("torus", "p2", st, P, loc=(0, 0, .53), major_radius=.375, minor_radius=.03, major_segments=72)
    K.prim("cylinder", "p3", K.pbr("so", (1, .45, .06), .1, coat=1., emit=(1, .38, .04), es=.5), P, loc=(0, 0, .51), radius=.36, depth=.02, vertices=64)
    LA = K.empty("ladle", (0, 0, 0))
    K.prim("uv_sphere", "l1", K.pbr("ls", (.7, .72, .76), .2, 1.), LA, scale=(.09, .09, .06), segments=32, ring_count=20)
    K.tube("l2", [(.06, 0, .02), (.12, .1, .25), (.16, .24, .55)], .016, K.pbr("ls2", (.7, .72, .76), .2, 1.), LA)
    N = Z5.snail()
    N["root"].location, N["root"].rotation_euler, N["root"].scale = (-1.35, -.15, 0), (0, 0, 1.0), (.62,) * 3
    Y = Z5.yeti()
    Y["root"].location, Y["root"].rotation_euler, Y["root"].scale = (1.35, -.2, 0), (0, 0, -.8), (.62,) * 3
    Q = [Z5.shrimp("q%d" % i) for i in range(3)]
    sm = V.smoke(7, 71, (.5, .42, .34), (1, .7, .4), .10)
    K.light("POINT", (0, -.5, .9), 12, WARM, .3)

    def anim(t, lt, u):
        tick(B, E, t)
        V.smoke_move(sm, (.34, -.75, .40), t, .06, 1.1, .4, .8, (.2, 0))
        a = lt * 3.2
        LA.location = (.16 * math.cos(a), -.75 + .12 * math.sin(a), .44 + .10 * math.sin(a * .5) ** 2)
        Z6.drop_act(D, t, .12, 0, (.7 * math.sin(lt * 2.2), -.3), .1, (lt + .4) % 1.5, .3 * abs(math.sin(t * 4)), (.5, .7 + .3 * math.sin(a)), .4)
        Z5.snail_move(N, t, 0, (.3, .4), .5, lt - .6, talk=abs(math.sin(t * 6)))
        Z5.yeti_dance(Y, t, 2.6, .7, 0, (-.4, .3), .4, lt - .9, up=.5)
        for i, q in enumerate(Q):
            b = t * .8 + i * 2.1
            q["root"].location, q["root"].rotation_euler, q["root"].scale = (1.0 * math.cos(b), .55 + .5 * math.sin(b), 1.45 + .12 * math.sin(t * 2 + i)), (.1, 0, b + PI), (.34,) * 3
            Z5.shrimp_move(q, t, i, 1.)
        cam((lerp(-1.9, .8, ease(u)), lerp(-3.9, -4.2, u), lerp(1.7, 1.25, u)), (0, 0, .78), 27, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_cuffs(S, T):
    """Burghi snaps the handcuffs shut on two wet wrists. They fall straight through."""
    h, B, E = reef(112, (0, -.2, .8))
    D = Z6.drop(bag=False)
    D["root"].scale = (1.15,) * 3
    b = M5.footless()
    b.location, b.rotation_euler = (-.78, -.35, 0), (0, 0, .95)
    H = cuffs()
    p = T.w(0, 6) - T.w(0, 4) + .15
    dr = [K.prim("uv_sphere", "dr", K.pbr("dr", (.05, .4, .95), .03, coat=1., alpha=.85), None, segments=16, ring_count=12) for _ in range(14)]
    r = random.Random(3)
    dv = [(r.uniform(-1, 1), r.uniform(-1, .2), r.uniform(.4, 1.3)) for _ in dr]

    def anim(t, lt, u):
        tick(B, E, t)
        D["root"].location, D["root"].rotation_euler = (.55, -.25, .04), (0, 0, -.35)
        q = seg(lt, p, p + .45)
        k = ease(seg(lt, p - .5, p - .05))
        Z6.drop_act(D, t, .05, 0, (lerp(-.7, -.1, q), lerp(-.1, -.9, q)), .3 + .4 * q, lt - .5, 0, (-.35, -.35), 0)
        H.location = (lerp(-.10, .46, k), -.85, lerp(.80, .36, k) - .30 * q * q)
        H.rotation_euler = (.5 * k + 1.0 * q, .25 * math.sin(t * 7) * (1 - k), 0)
        for o, v in zip(dr, dv):
            g = seg(lt, p, p + .7)
            o.location = (.50 + .45 * v[0] * g, -.80 + .3 * v[1] * g, .36 + v[2] * g - 1.3 * g * g)
            o.scale = (.028 * (1 - g) + .004,) * 3
            o.hide_render = g <= 0 or g >= 1
        C.act(t, T.amp(t, "B"), look=(.8, lerp(-.1, -.8, q)), wide=lerp(.1, .8, q), brow=lerp(.9, -.6, q), yaw=.1, arms=(.4, lerp(1.6, 1.1, k)), blink=lt - .4)
        cam((lerp(1.2, -.3, ease(u)), lerp(-3.4, -2.9, u), lerp(1.2, 1.0, u)), (0, -.3, .82), 28, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_hold(S, T):
    """Ziad puts a palm up: wait."""
    B, W, z, b, E = M2.two_shot()
    for _, sp in W["lamps"]:
        sp.data.energy = 12

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-3, 3), (-2.2, 4), (.6, 4)), .5)
        V.walk(W, t, 0)
        k = ease(seg(lt, .1, .45))
        hands(z, HANG, ((.26, -.46, 1.50, -1.4, .2), HANG[1]), k)
        K.face(z, brows=.5, lids=.35, jaw=T.amp(t, "Z"), yaw=lerp(-.4, -.05, k), pitch=.05, lean=.06 * k, blink=lt - .8)
        C.act(t, 0, look=(.8, .3), wide=.3, brow=.2, yaw=.4, arms=(.3, .4), blink=lt - .4)
        cam((lerp(-1.2, .4, ease(u)), lerp(-2.7, -2.3, u), lerp(1.8, 2.1, u)), (.08, -.1, 2.05), 31, roll=lerp(-.09, .06, u))
        return {}
    return anim


def frame(x, z, w, h, y=.0, gold=True, back=(.16, .06, .05)):
    """A carved gilt frame on a wall; returns its empty (y = 0 is the canvas)."""
    R = K.empty("frame", (x, y, z))
    g = K.pbr("fg", (.95, .60, .16) if gold else (.45, .17, .05), .25, 1. if gold else 0, bump=.5, bscale=14, coat=.4)
    K.prim("cube", "cv", K.pbr("cv", back, .8, bump=.3, bscale=30), R, loc=(0, .05, 0), scale=(w, .02, h), size=2)
    for s in (-1, 1):
        K.prim("cube", "f1", g, R, loc=(s * (w + .05), 0, 0), scale=(.075, .085, h + .12), bevel=.045, size=2)
        K.prim("cube", "f2", g, R, loc=(0, 0, s * (h + .05)), scale=(w + .12, .085, .075), bevel=.045, size=2)
        for q in (-1, 1):
            K.prim("uv_sphere", "f3", g, R, loc=(s * (w + .05), -.05, q * (h + .05)), scale=(.12, .09, .12), segments=28, ring_count=18)
    return R


def salon(tgt=(0, 0, 1.4), col=(.30, .035, .05)):
    """A corridor for ancestors: red damask, a brass lamp over each picture."""
    K.world((.04, .02, .015), 1)
    wl = K.pbr("sw", col, .75, bump=.25, bscale=10, col2=tuple(c * .55 for c in col), cscale=5)
    K.prim("cube", "w", wl, None, loc=(0, .20, 1.8), scale=(7, .1, 3), size=2)
    wd = K.pbr("sd", (.24, .09, .035), .35, coat=.6, bump=.2, bscale=6)
    K.prim("cube", "dd", wd, None, loc=(0, .08, .22), scale=(7, .04, .34), bevel=.02, size=2)
    K.prim("cube", "dr", wd, None, loc=(0, .05, .58), scale=(7, .07, .035), bevel=.02, size=2)
    K.prim("cube", "fl", K.pbr("sf", (.12, .05, .03), .3, coat=.7), None, loc=(0, -3, -.15), scale=(7, 4, .05), size=2)
    K.light("AREA", (-2.0, -3.6, 3.4), 130, (1, .90, .76), 1.2, tgt)
    K.light("AREA", (2.8, -2.4, 1.2), 50, SEA, 1.2, tgt)


def picture_lamp(x, z):
    b = K.pbr("pl", (.95, .60, .18), .2, 1.)
    K.tube("p1", [(x, .1, z + .10), (x, -.25, z + .22), (x, -.42, z + .12)], .016, b)
    K.prim("cylinder", "p2", b, None, loc=(x, -.44, z + .10), rot=(0, PI / 2, 0), radius=.045, depth=.42, vertices=32, bevel=.01)
    l = K.light("AREA", (x, -.44, z + .04), 14, (1, .80, .50), .35, (x, .05, z - .7))
    l.visible_camera = False
    return l


def grandpa(R, s=1.):
    """The drop as an ancestor: white moustache, monocle, bow tie."""
    D = Z6.drop(bag=False, mask=False)
    D["root"].parent = R
    D["root"].scale = (s,) * 3
    w, g = K.pbr("gm", (.94, .93, .90), .8, bump=.7, bscale=24), K.pbr("gg", (1, .68, .2), .15, 1.)
    for q in (-1, 1):
        K.tube("mo", [(0, -.41, .40), (q * .09, -.42, .375), (q * .19, -.36, .39), (q * .25, -.30, .46)], .036, w, D["body"], (1, 1.1, .7, .3))
        K.tube("eb", [(q * .06, -.40, .66), (q * .14, -.385, .69), (q * .22, -.32, .66)], .022, w, D["body"], (.8, 1, .6))
        K.prim("cone", "bt", K.pbr("gb", (.55, .02, .04), .5), D["body"], loc=(q * .065, -.40, .12), rot=(0, -q * PI / 2, 0), radius1=.065, radius2=.014, depth=.11, vertices=24)
    K.prim("torus", "mc", g, D["body"], loc=(.128, -.425, .525), rot=(PI / 2, 0, .30), major_radius=.105, minor_radius=.010, major_segments=48)
    K.tube("mh", [(.23, -.38, .50), (.30, -.30, .35), (.24, -.33, .18)], .005, g, D["body"])
    return D


def s_portrait(S, T):
    """The gilt frame at the end of the family corridor: a drop with a moustache, a monocle, and a look of recognition."""
    salon()
    R = frame(0, 1.55, .82, .92, back=(.05, .10, .09))
    D = grandpa(R, 1.12)
    D["root"].location = (0, .02, -.72)
    picture_lamp(0, 2.55)
    F2 = [frame(x, 1.5, .42, .52, back=(.12, .07, .04)) for x in (-1.9, 1.9)]
    N = Z5.snail("pn")
    N["root"].parent, N["root"].location, N["root"].scale = F2[0], (0, .0, -.42), (.42,) * 3
    Y = Z5.yeti("py")
    Y["root"].parent, Y["root"].location, Y["root"].scale = F2[1], (0, .0, -.30), (.40,) * 3

    def anim(t, lt, u):
        k = seg(lt, .9, 1.0)
        Z6.drop_act(D, t, 0, 0, (.25 * math.sin(t * .9), .0), 0, lt - 1.0, 0, (-1.1, -1.1), 0)
        Z5.snail_move(N, t, 0, (.6, .2), .2, 9)
        Z5.yeti_dance(Y, t, 1.5, .3, 0, (-.6, .2), .2, 9)
        cam((lerp(-1.7, .25, ease(u)), lerp(-4.6, -2.9, u), lerp(1.2, 1.55, u)), (lerp(-.5, 0, ease(u)), 0, 1.52), 29, roll=lerp(.08, -.04, u))
        return {}
    return anim


def s_yours(S, T):
    """Burghi, very offended, a claw on Ziad's chest."""
    salon((0, -1.2, 1.2))
    z = C.ziad((.42, -1.1, -.10), -.55)
    b = C.robot()
    b.location, b.rotation_euler = (-.42, -1.35, -.10), (0, 0, 1.0)
    R = frame(-.1, 1.95, .55, .55, back=(.05, .10, .09))
    D = grandpa(R, .62)
    D["root"].location = (0, .02, -.42)

    def anim(t, lt, u):
        Z6.drop_act(D, t, 0, 0, (0, -.7), .2, lt - .6, 0, (-1.1, -1.1), 0)
        q = abs(math.sin(lt * 7)) * (lt < 1.2)
        C.act(t, T.amp(t, "B"), look=(.6, .8), wide=.3, brow=.9, yaw=.15, nod=-.15, arms=(.5, 1.7 + .25 * q), blink=lt - .9)
        hands(z, ((.34, -.18, 1.20, .4, .3), (-.34, -.18, 1.20, .4, .3)))
        K.face(z, brows=.7, lids=.3, yaw=-.35, pitch=.22, blink=lt - .7)
        cam((lerp(1.3, -.2, ease(u)), lerp(-4.0, -3.6, u), lerp(1.1, 1.35, u)), (0, -1.0, 1.15), 28, roll=lerp(-.08, .07, u))
        return {}
    return anim


def wrench(R, s=1.):
    """Grandfather wrench, with the eyebrows of an admiral."""
    m = K.pbr("wr", (.62, .65, .70), .22, 1., bump=.1, bscale=12)
    P = K.empty("wrench", (0, 0, 0), R)
    K.prim("cube", "w1", m, P, loc=(0, 0, .42), scale=(.085, .045, .46), bevel=.035, size=2)
    n = 40
    out = [(.27 * math.sin(PI * .16 + (2 * PI - PI * .32) * i / n), .27 * math.cos(PI * .16 + (2 * PI - PI * .32) * i / n)) for i in range(n + 1)]
    v = [(x, y, z + 1.02) for y in (-.055, .055) for x, z in out + [(-.095, .12), (-.095, -.03), (0, -.09), (.095, -.03), (.095, .12)]]
    k = len(v) // 2
    K.mesh("w2", v, [tuple(range(k))[::-1], tuple(range(k, 2 * k))] + [(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)], m, P, smooth=False)
    K.prim("torus", "w3", m, P, loc=(0, 0, -.06), rot=(PI / 2, 0, 0), major_radius=.11, minor_radius=.045, major_segments=48)
    e = Z5.eyes(P, .075, .10, -.085, .70)
    w = K.pbr("wm", (.94, .93, .90), .8, bump=.7, bscale=24)
    for q in (-1, 1):
        K.tube("wb", [(q * .03, -.13, .82), (q * .12, -.12, .86), (q * .22, -.10, .82)], .026, w, P, (.9, 1, .5))
        K.tube("wo", [(0, -.10, .56), (q * .08, -.12, .53), (q * .18, -.09, .545), (q * .25, -.05, .62)], .036, w, P, (1, 1.1, .7, .3))
    P.scale = (s,) * 3
    return P, e


def s_wrench(S, T):
    """The next frame along: his own line of descent, polished daily."""
    salon((0, 0, 1.5), (.03, .16, .17))
    R = frame(0, 1.55, .80, .98, back=(.20, .10, .04))
    P, e = wrench(R, 1.15)
    P.location = (0, .0, -.62)
    picture_lamp(0, 2.62)
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (-1.15, -.75, -.10), (0, 0, 2.2), (.9,) * 3

    def anim(t, lt, u):
        P.rotation_euler = (0, .10 * math.sin(t * 1.8), 0)
        Z5.look(e, -.6, -.3, .075, lt - 1.1, 0)
        C.act(t, T.amp(t, "B"), look=(.2, .5), wide=.2, brow=.6, yaw=-.4, nod=-.1, arms=(.3, 2.5), blink=lt - .8)
        cam((lerp(1.6, -.1, ease(u)), lerp(-4.4, -3.3, u), lerp(1.3, 1.5, u)), (lerp(-.2, -.2, u), 0, 1.45), 28, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_ancient(S, T):
    """Four billion years of darkness: a young sea, pale chimneys like candle wax, and meteors falling through the surface."""
    K.world((.010, .022, .018), 1)
    K.Fog(8, 40, (.05, .12, .085), .85)
    V.glow("a1", (.25, .95, .55), .45, (-7, 25, 5), (22, 1, 16))
    V.glow("a2", (1, .45, .10), .40, (9, 24, 1), (18, 1, 10))
    V.ground(24., (70, 70), 220, (.07, .08, .06), (.22, .20, .10), 0, .9, 4.)
    m = K.pbr("wx", (.72, .78, .66), .45, coat=.5, sss=.3, bump=.6, bscale=5, col2=(.34, .44, .34), cscale=1.6)
    P = []
    for i, (x, y, hh, r) in enumerate(((-.4, 4.2, 5.6, .95), (-4.2, 7, 6.8, 1.0), (3.6, 6.2, 4.4, .8), (1.9, 2.8, 1.7, .42), (-2.2, 2.6, 1.3, .38), (7, 11, 8, 1.2), (-8, 13, 9, 1.3))):
        _, mo = V.tower("wt%d" % i, hh, r, 140 + i, m, None, (x, y, -.4), 5, 72, 130, .3, .7)
        P.append((V.smoke(14, 140 + i, (.55, .75, .60), (.8, 1, .8), .28), Vector((x, y, -.4)) + mo[0][0], mo[0][1]))
    K.light("AREA", (-4, -4, 6), 700, (.85, 1, .90), 2.4, (0, 4, 2))
    K.light("AREA", (5, 3, 1.5), 420, (1, .50, .14), 2., (0, 4, 2))
    F = M8.fizz(120, 9, ((-5, 5), (-1, 8), (0, 7)), (.80, 1, .85), (.01, .05))
    tr = K.beam_mat("tr", (1, .70, .30), 1.2)
    A = []
    r = random.Random(4)
    for i in range(5):
        e = K.empty("met", (0, 0, 0))
        K.prim("ico_sphere", "m1", K.pbr("m1", (1, .5, .1), .5, emit=(1, .45, .08), es=5), e, scale=(.13,) * 3, subdivisions=3)
        K.prim("cone", "m2", tr, e, loc=(0, 0, 1.6), radius1=.12, radius2=.01, depth=3.2, vertices=24, end_fill_type="NOTHING")
        e.rotation_euler = (0, .35, 0)
        A.append((e, r.uniform(-6, 6), r.uniform(9, 15), r.uniform(0, 1)))

    def anim(t, lt, u):
        for i, (p, at, rr) in enumerate(P):
            V.smoke_move(p, at, t + i * 2, rr, 4.5, .15, 1.4, (.08, 0), i)
        V.ember_move(F, t, ((-5, 5), (-1, 8), (0, 7)), .5)
        for e, x, y, ph in A:
            q = (t * .33 + ph) % 1
            e.location = (x - 3.6 * q, y, 11 - 10 * q)
        cam((lerp(-2.6, 1.0, ease(u)), lerp(-4.6, -3.2, u), lerp(.8, 2.4, ease(u))), (0, 4, lerp(2.6, 2.9, u)), 23, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_cell(S, T):
    """Inside one pore of the chimney wall: soft bubbles jostle, one pinches in two, and both halves open their eyes."""
    K.world((.02, .03, .02), 1)
    K.Fog(3, 14, (.16, .20, .09), .8)
    V.glow("pg", (1, .75, .25), .9, (0, 9, .5), (7, 1, 6))
    m = K.pbr("po", (.60, .62, .44), .5, coat=.4, sss=.3, bump=.8, bscale=4, col2=(.30, .28, .16), cscale=1.5)
    N, M_ = 128, 64
    v = []
    for j in range(M_):
        for i in range(N):
            a = 2 * PI * i / N
            r = 1.75 + .30 * K.fbm(math.cos(a) * 1.5, math.sin(a) * 1.5, j * .06, 5) + .10 * abs(K.fbm(math.cos(a) * 5, math.sin(a) * 5, j * .2, 4))
            v.append((r * math.cos(a) * 1.35, -2.0 + 9 * j / (M_ - 1), r * math.sin(a) + .2))
    K.mesh("pore", v, [(j * N + i, (j + 1) * N + i, (j + 1) * N + (i + 1) % N, j * N + (i + 1) % N) for j in range(M_ - 1) for i in range(N)], m, None)
    g = K.pbr("ce", (.55, .95, .62), .05, coat=1., alpha=.34, emit=(.3, .9, .4), es=.12)
    nu = [K.pbr("cn%d" % i, c, .3, coat=.6, emit=c, es=.35) for i, c in enumerate(((1, .45, .10), (.95, .20, .45), (.20, .75, 1)))]
    r = random.Random(7)
    SM = []
    for i in range(16):
        e = K.empty("sc", (r.uniform(-1.8, 1.8), r.uniform(.6, 3.6), r.uniform(-1.0, 1.4)))
        s = r.uniform(.12, .30)
        K.prim("uv_sphere", "s0", g, e, scale=(s,) * 3, segments=36, ring_count=24)
        K.prim("uv_sphere", "s1", nu[i % 3], e, scale=(s * .32,) * 3, segments=20, ring_count=14)
        SM.append((e, e.location.copy(), r.uniform(0, 7)))
    H = []
    for s in (-1, 1):
        e = K.empty("big", (0, 0, .2))
        K.prim("uv_sphere", "b0", g, e, scale=(.52,) * 3, segments=72, ring_count=48)
        K.tube("b1", [(.12 * math.cos(a * 1.9), .16 + .08 * math.sin(a * 2.7), -.16 + .32 * a / 6 + .05 * math.sin(a * 3)) for a in range(7)], .036, nu[0 if s < 0 else 1], e)
        ey = Z5.eyes(e, .072, .10, -.50, .05)
        K.prim("uv_sphere", "b2", K.pbr("bh", (1, 1, 1), .05, emit=(1, 1, 1), es=.6, alpha=.5), e, loc=(-.22, -.42, .25), rot=(.5, 0, .5), scale=(.05, .015, .09), segments=20, ring_count=14)
        H.append((e, ey, s))
    K.light("AREA", (-1.4, -2.8, 1.8), 60, (.95, 1, .90), 1., (0, 0, .2))
    K.light("AREA", (1.6, 1.4, -.6), 60, (1, .55, .15), 1., (0, 0, .2))
    p = T.w(4) - T.w(3, 6)

    def anim(t, lt, u):
        for e, q_, ph in SM:
            e.location = q_ + Vector((.12 * math.sin(t * .9 + ph), 0, .14 * math.sin(t * 1.1 + ph * 2)))
        k = ease(seg(lt, .15, p * .75))
        op = seg(lt, p * .75, p * .75 + .15)
        for e, ey, s in H:
            e.location = (s * lerp(.03, .60, k) + .02 * math.sin(t * 3), -.1, .2 + .04 * math.sin(t * 2 + s))
            q = math.sin(PI * k)
            e.scale = (lerp(1, .92, k) + .16 * q, lerp(1, .92, k) - .05 * q, lerp(1, .92, k) - .14 * q)
            Z5.look(ey, -s * .75 * op, .1, .072, .09 if op < .5 else (lt - p * .75 - .6), .6)
        cam((lerp(-.8, .4, ease(u)), lerp(-2.9, -2.4, u), lerp(.5, .2, u)), (0, 0, .2), 27, roll=lerp(.14, -.10, u))
        return {}
    return anim


def s_here(S, T):
    """Burghi between the exhibits: the green egg on one side, the melted soldier on the other, a claw to each."""
    h, B, E = reef(113, (0, -.2, .9))
    b = M5.footless()
    b.location = (0, -.45, 0)
    eg = K.pbr("eg", (.93, .86, .72), .45, coat=.3, sss=.2)
    EG = K.empty("egg", (-1.05, -.10, .02))
    for q in range(1):
        o = K.prim("uv_sphere", "e1", eg, EG, loc=(0, 0, .42), scale=(.34, .34, .44), segments=72, ring_count=48)
        K.keep(o, lambda c: c.z < .25 + .10 * abs(((math.atan2(c.y, c.x) * 9 / (2 * PI)) % 1) * 2 - 1))
        o.modifiers.new("s", "SOLIDIFY").thickness = .03
    K.prim("uv_sphere", "e2", K.pbr("yk", (.45, .75, .04), .12, coat=1., emit=(.45, .95, .04), es=.6), EG, loc=(0, 0, .40), scale=(.29, .29, .20), segments=48, ring_count=30)
    F = M8.fizz(26, 8, ((-1.3, -.8), (-.3, .1), (.5, 2.0)), M8.GAS, (.015, .05))
    SO, o, r = V.soldier(.95)
    SO.location = (1.05, -.15, .02)
    p = T.w(4, 4) - T.w(4)

    def anim(t, lt, u):
        tick(B, E, t)
        V.ember_move(F, t, ((-1.3, -.8), (-.3, .1), (.5, 2.0)), .5)
        V.melt((SO, o, r), .30 + .55 * seg(lt, .4, 3.0), t)
        k = ease(seg(lt, p - .25, p + .15))
        C.act(t, T.amp(t, "B"), look=(lerp(-.9, .9, k), -.4), wide=.5, brow=-.3, yaw=lerp(-.55, .55, k), nod=.08, arms=(lerp(1.5, .5, k), lerp(.5, 1.5, k)), blink=lt - p)
        cam((lerp(-1.6, 1.3, ease(u)), lerp(-3.5, -3.3, u), lerp(1.0, 1.3, u)), (lerp(-.30, .30, ease(u)), -.2, .82), 27, roll=lerp(-.09, .08, u))
        return {}
    return anim


def spark():
    """Energy as a small sun of lightning with a cheerful face."""
    R = K.empty("spark")
    m = K.pbr("sp", (1, .55, .06), .3, emit=(1, .42, .03), es=.8, coat=.6)
    K.prim("uv_sphere", "s0", m, R, scale=(.30,) * 3, segments=56, ring_count=36)
    H = K.empty("spin", (0, .03, 0), R)
    for i in range(10):
        a = 2 * PI * i / 10
        K.prim("cone", "s1", m, H, loc=(.40 * math.cos(a), 0, .40 * math.sin(a)), rot=(0, PI / 2 - a, 0), radius1=.075, radius2=.004, depth=.24, vertices=16)
    e = Z5.eyes(R, .075, .10, -.27, .06)
    K.tube("s2", [(-.09, -.29, -.09), (0, -.295, -.125), (.09, -.29, -.09)], .014, K.pbr("sk", (.10, .01, .01), .5), R)
    return R, H, e


def s_three(S, T):
    """Three candidates step out of the smoke one by one: a spark, a stone with metal in it, a drop."""
    h, B, E = reef(114, (0, -.2, .8), .9)
    R, H, e = spark()
    RK = Z6.rockface(5, .62)
    D = Z6.drop(bag=False, mask=False)
    D["root"].scale = (.95,) * 3
    L = K.light("POINT", (-1.15, -.6, 1.0), 0, (1, .5, .08), .2)
    ts = [T.w(5, i) - T.w(5) + .2 for i in (1, 2, 3)]

    def anim(t, lt, u):
        tick(B, E, t)
        a, b_, c = (ease(seg(lt, x - .25, x + .15)) for x in ts)
        R.location = (-1.15, -.15, lerp(3.2, .78, a) + .06 * math.sin(t * 6))
        H.rotation_euler = (0, t * 2.5, 0)
        L.data.energy = 9 * a * (1 + .3 * math.sin(t * 17))
        Z5.look(e, .3, 0, .075, lt - 1.4, .3)
        RK["root"].location = (0, -.05, lerp(2.8, .0, b_) if b_ > 0 else 9)
        for l in RK["lids"]:
            l.location.z = 1.02
        Z5.look(RK["eyes"], .2 * math.sin(t), -.1, .15, lt - 1.8, 0)
        D["root"].location = (1.10, -.20, lerp(3.0, .04, c))
        D["root"].rotation_euler = (0, 0, -.25)
        sq = .16 * math.sin(PI * seg(lt, ts[2] + .1, ts[2] + .5))
        Z6.drop_act(D, t, 0, 0, (-.4, .1), .2, lt - ts[2] - .7, .4, (.9 * c, .9 * c), 0, sq)
        cam((lerp(-1.7, 1.0, ease(u)), lerp(-3.7, -4.0, u), lerp(1.0, 1.25, u)), (lerp(-.35, .05, ease(u)), 0, .78), 27, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_nosun(S, T):
    """Far above, the sun with a suitcase and sunglasses: nobody called."""
    K.world((.03, .10, .17), 1)
    V.glow("sk", (1, .62, .22), .55, (0, 12, 1.5), (13, 1, 8))
    m = K.pbr("su", (1, .62, .06), .4, emit=(1, .46, .04), es=.75, coat=.5)
    R = K.empty("sun", (0, 0, 1.25))
    K.prim("uv_sphere", "s0", m, R, scale=(.72,) * 3, segments=80, ring_count=52)
    H = K.empty("rays", (0, .1, 0), R)
    for i in range(14):
        a = 2 * PI * i / 14
        K.prim("cone", "s1", m, H, loc=(.98 * math.cos(a), 0, .98 * math.sin(a)), rot=(0, PI / 2 - a, 0), radius1=.13, radius2=.01, depth=.34 if i % 2 else .50, vertices=20)
    e = Z5.eyes(R, .15, .22, -.62, .10)
    mo = K.tube("s2", [(-.16, -.70, -.26), (0, -.715, -.21), (.16, -.70, -.26)], .026, K.pbr("sk", (.25, .04, .01), .5), R)
    N, w = 170, K.pbr("wv", (.01, .10, .20), .08, coat=1.)
    W = K.mesh("sea", [(-9 + 18 * i / (N - 1), -3 + 14 * j / (N - 1), 0) for j in range(N) for i in range(N)], [(j * N + i, j * N + i + 1, (j + 1) * N + i + 1, (j + 1) * N + i) for j in range(N - 1) for i in range(N - 1)], w, None)
    import numpy as np
    co = np.array([v.co[:] for v in W.data.vertices], np.float32)
    sc = K.empty("case", (1.05, -.45, .25))
    lt_ = K.pbr("le", (.45, .15, .05), .5, coat=.4)
    K.prim("cube", "c0", lt_, sc, scale=(.32, .12, .23), bevel=.05, size=2)
    K.tube("c1", [(-.10, 0, .23), (-.09, 0, .32), (.09, 0, .32), (.10, 0, .23)], .02, lt_, sc)
    for q in (-1, 1):
        K.prim("cube", "c2", K.pbr("cb", (.95, .60, .18), .2, 1.), sc, loc=(q * .19, -.125, .06), scale=(.03, .012, .05), bevel=.008, size=2)
    K.light("AREA", (-2.4, -4, 3.6), 160, (1, .95, .88), 1.4, (0, 0, 1))
    K.light("POINT", (0, -1.2, .8), 26, (1, .6, .15), .5)

    def anim(t, lt, u):
        H.rotation_euler = (0, t * .35, 0)
        z = .11 * np.sin(co[:, 0] * 1.6 + t * 1.8) + .08 * np.sin(co[:, 0] * .7 + co[:, 1] * 2.1 - t * 1.4) + .04 * np.sin(co[:, 0] * 4.1 - co[:, 1] * 3 + t * 2.6)
        v = co.copy()
        v[:, 2] = z
        W.data.vertices.foreach_set("co", v.ravel())
        W.data.update()
        R.location.z = 1.20 + .05 * math.sin(t * 1.5) - .10 * u
        R.rotation_euler = (0, .05 * math.sin(t * 1.2), 0)
        Z5.look(e, .5 * math.sin(lt * 1.8), -.8, .15, lt - .9, 0)
        sc.location.z, sc.rotation_euler = .22 + .08 * math.sin(t * 1.8 + 1), (0, .12 * math.sin(t * 1.6), .2)
        cam((lerp(-1.2, .7, ease(u)), lerp(-4.6, -4.2, u), lerp(.55, 1.2, u)), (.15, 0, lerp(1.05, 1.0, u)), 27, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_pond(S, T):
    """The other story: a steaming pool on black rock, a volcano behind, lightning; something round floats in it."""
    K.world((.05, .025, .05), 1)
    K.Fog(9, 40, (.17, .07, .09), .8)
    V.glow("d1", (1, .32, .12), .8, (3, 26, 4), (22, 1, 14))
    V.glow("d2", (.40, .22, .90), .4, (-10, 27, 10), (22, 1, 14))
    g, h = V.ground(27., (70, 70), 230, (.07, .05, .05), (.30, .13, .07), 0, 1., 3.)
    m = V.rock("vo", 4., (.05, .035, .035), (.24, .09, .04))
    n = 128
    v = []
    for j in range(60):
        for i in range(n):
            a, q = 2 * PI * i / n, j / 59
            r = lerp(5.2, .75, q ** .55) * (1 + .12 * K.fbm(math.cos(a) * 2, math.sin(a) * 2, q * 3, 5))
            v.append((2.6 + r * math.cos(a), 13 + r * math.sin(a), -.5 + 5.4 * q + .25 * K.fbm(math.cos(a) * 4, math.sin(a) * 4, q * 6)))
    K.mesh("volc", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(59) for i in range(n)], m, None)
    sm = V.smoke(34, 81, (.05, .035, .04), (1, .35, .1), .9)
    st = V.smoke(8, 82, (.65, .58, .58), (1, .85, .8), .06)
    po = K.prim("cylinder", "pond", K.pbr("pw", (.02, .42, .40), .03, coat=1., emit=(.05, .65, .50), es=.30), None, loc=(0, .4, .10), radius=1.5, depth=.04, vertices=96)
    po.scale = (1.35, .85, 1)
    rk = V.rock("pr", 0., (.10, .07, .06), (.40, .22, .10))
    r = random.Random(6)
    for i in range(40):
        a = 2 * PI * i / 40
        o = K.prim("ico_sphere", "ps", rk, None, loc=(2.05 * math.cos(a), .4 + 1.30 * math.sin(a), .10), subdivisions=3)
        for q in o.data.vertices:
            q.co *= 1 + .35 * K.fbm(q.co.x * 1.4 + i, q.co.y * 1.4, q.co.z * 1.4, 3)
        s = r.uniform(.14, .28)
        o.scale = (s, s, s * .8)
    ce = K.empty("cell", (0, -.1, .22))
    K.prim("uv_sphere", "c0", K.pbr("ce", (.55, .95, .62), .05, coat=1., alpha=.40, emit=(.3, .9, .4), es=.15), ce, scale=(.24,) * 3, segments=56, ring_count=36)
    K.prim("uv_sphere", "c1", K.pbr("cn", (1, .45, .1), .3, emit=(1, .4, .08), es=.4), ce, loc=(0, .06, -.04), scale=(.08,) * 3, segments=24, ring_count=16)
    ey = Z5.eyes(ce, .042, .055, -.225, .05)
    bl = K.pbr("bl", (.9, .85, 1), .3, emit=(.8, .75, 1), es=7)
    pts, x, z = [], -3.6, 9.
    while z > 1.6:
        pts.append((x, 13, z))
        x, z = x + r.uniform(-.5, .55), z - r.uniform(.5, .9)
    LB = K.tube("bolt", pts, .055, bl, None)
    F = K.light("AREA", (-5, 4, 7), 0, (.75, .72, 1), 3, (0, .5, .5))
    K.light("AREA", (-2.8, -4, 4), 260, (1, .90, .84), 1.5, (0, .3, .3))
    K.light("AREA", (4, 4, 3), 380, (1, .32, .10), 2., (0, .3, .3))

    def anim(t, lt, u):
        V.smoke_move(sm, (2.6, 13, 5.0), t, .75, 6, .14, 1.5, (-.15, 0))
        V.smoke_move(st, (-.9, .9, .1), t, .22, 1.7, .22, .9)
        f = 1 if (.75 < lt % 2.2 < .82 or .90 < lt % 2.2 < 1.0) else 0
        LB.hide_render = not f
        F.data.energy = 1500 * f
        ce.location = (.25 * math.sin(t * .6), -.1, .22 + .025 * math.sin(t * 2.2))
        ce.rotation_euler = (0, .10 * math.sin(t * 1.7), 0)
        Z5.look(ey, .6 * math.sin(t * 1.3), .4, .042, lt - 1.2, .5)
        cam((lerp(-1.9, .7, ease(u)), lerp(-4.2, -3.0, u), lerp(1.7, .85, ease(u))), (lerp(.3, .1, u), .8, lerp(1.0, .72, u)), 25, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_scale(S, T):
    """The case, on a pair of scales: a chimney in one pan, a puddle in the other. The needle will not make up its mind."""
    salon((0, -.6, 1.2), (.05, .13, .12))
    brs = K.pbr("sb", (.95, .60, .18), .18, 1.)
    K.prim("cylinder", "b0", K.pbr("sw", (.30, .11, .04), .35, coat=.7), None, loc=(0, -.8, .02), radius=.42, depth=.14, vertices=72, bevel=.03)
    K.prim("cylinder", "b1", brs, None, loc=(0, -.8, .95), radius=.035, depth=1.8, vertices=40)
    K.prim("uv_sphere", "b2", brs, None, loc=(0, -.8, 1.92), scale=(.075,) * 3, segments=32, ring_count=20)
    A = K.empty("beam", (0, -.8, 1.80))
    K.tube("b3", [(-1.05, 0, 0), (-.5, 0, .07), (0, 0, .03), (.5, 0, .07), (1.05, 0, 0)], .030, brs, A)
    K.prim("cone", "b4", K.pbr("nd", (.85, .05, .02), .3, coat=.6), A, loc=(0, -.05, -.22), rot=(PI, 0, 0), radius1=.022, radius2=.003, depth=.40, vertices=20)
    PN = []
    for s in (-1, 1):
        p = K.empty("pan", (0, 0, 0))
        n = 72
        v = [(r * math.cos(2 * PI * i / n), r * math.sin(2 * PI * i / n), z) for r, z in ((.001, 0), (.25, .01), (.42, .07), (.46, .12)) for i in range(n)]
        o = K.mesh("pn", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(3) for i in range(n)], brs, p)
        o.modifiers.new("s", "SOLIDIFY").thickness = .02
        for i in range(3):
            a = 2 * PI * i / 3 + .5
            K.tube("ch", [(.45 * math.cos(a), .45 * math.sin(a), .12), (0, 0, .98)], .006, brs, p)
        PN.append((p, s))
    _, mo = V.tower("mv", .55, .16, 5, V.rock("mvm", 4.), PN[0][0], (0, 0, .05), 3, 56, 80)
    for o in [o for o in bpy.data.objects if o.name.startswith("mv") and o.type == "MESH"]:
        K.keep(o, lambda c: c.z > -.03)
    sm = V.smoke(12, 91)
    K.prim("uv_sphere", "is", V.rock("ism", 0., (.10, .07, .06), (.40, .22, .10)), PN[1][0], loc=(0, 0, .05), scale=(.36, .36, .12), segments=48, ring_count=28)
    K.prim("cylinder", "pd", K.pbr("pdw", (.02, .45, .42), .03, coat=1., emit=(.05, .65, .5), es=.4), PN[1][0], loc=(0, -.03, .165), radius=.23, depth=.02, vertices=56)
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (0, -.15, .02), (0, 0, 0), (.95,) * 3

    def anim(t, lt, u):
        a = .16 * math.sin(lt * 2.1 + .5)
        A.rotation_euler = (0, a, 0)
        for p, s in PN:
            p.location = (s * 1.05 * math.cos(a), -.8, 1.80 - s * 1.05 * math.sin(a) - .98)
            p.rotation_euler = (.03 * math.sin(t * 2 + s), .05 * math.sin(t * 1.7), 0)
        V.smoke_move(sm, PN[0][0].location + Vector((0, 0, .72)), t, .045, .8, .4, 1.2)
        C.act(t, 0, look=(-.9 * math.sin(lt * 2.1 + .5), .2), wide=.4, brow=-.2, yaw=-.35 * math.sin(lt * 2.1 + .5), arms=(.3, .3), blink=lt - 1.)
        cam((lerp(1.4, -.6, ease(u)), lerp(-4.7, -4.2, u), lerp(1.7, 1.25, u)), (0, -.6, 1.12), 28, roll=lerp(.06, -.06, u))
        return {}
    return anim


def studio():
    """A photographer's backdrop, painted sea."""
    K.world((.05, .04, .035), 1)
    n = 60
    m = K.pbr("bd", (.05, .34, .36), .9, bump=.15, bscale=4, col2=(.10, .52, .46), cscale=.8)
    v = []
    for j in range(40):
        q = j / 39
        y, z = (-1.8 + 5.2 * min(1, q * 2), 0) if q < .42 else ((1.6 + .8 * math.sin((q - .42) / .16 * PI / 2), .8 - .8 * math.cos((q - .42) / .16 * PI / 2)) if q < .58 else (2.4, .8 + 4.2 * (q - .58) / .42))
        y = min(y, 1.6) if q < .42 else y
        for i in range(n):
            v.append((-8 + 16 * i / (n - 1), y, z))
    K.mesh("bd", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(39) for i in range(n - 1)], m, None)
    K.light("AREA", (-2.6, -4.0, 3.8), 230, (1, .94, .86), 1.4, (0, 0, 1))
    K.light("AREA", (3.0, -3.0, 2.0), 110, (1, .72, .46), 1.4, (0, 0, 1))
    K.light("AREA", (0, 1.8, 3.6), 130, (.4, .9, 1), 1.4, (0, 0, 1))


def s_pose(S, T):
    """Burghi under the black cloth of an old plate camera, waving them closer together."""
    studio()
    b = M5.footless()
    b.location, b.rotation_euler = (-.35, -.6, 0), (0, 0, 1.1)
    wd, brs = K.pbr("cw", (.34, .12, .04), .35, coat=.7), K.pbr("cb", (.95, .60, .18), .2, 1.)
    P = K.empty("cam", (.75, -.85, 1.05))
    P.rotation_euler = (0, 0, 1.1)
    K.prim("cube", "k1", wd, P, scale=(.24, .13, .24), bevel=.02, size=2)
    for i in range(6):
        K.prim("cube", "k2", K.pbr("kb", (.03, .015, .015), .7), P, loc=(0, -.15 - .045 * i, 0), scale=(.20 - .012 * (i % 2) - .006 * i, .016, .20 - .012 * (i % 2) - .006 * i), bevel=.008, size=2)
    K.prim("cylinder", "k3", brs, P, loc=(0, -.47, 0), rot=(PI / 2, 0, 0), radius=.10, depth=.14, vertices=48, bevel=.015)
    K.prim("uv_sphere", "k4", K.pbr("kg", (.01, .03, .06), .02, coat=1.), P, loc=(0, -.53, 0), scale=(.08, .03, .08), segments=32, ring_count=20)
    for s in (-1, 0, 1):
        K.tube("k5", [(0, 0, -.22), (s * .40, .30 if s else -.35, -1.03)], .022, wd, P)
    fl = K.empty("flash", (.02, -.85, 1.90))
    K.prim("cube", "f1", brs, fl, scale=(.20, .05, .02), bevel=.01, size=2)
    K.tube("f2", [(0, 0, 0), (0, 0, -1.0)], .016, brs, fl)

    def anim(t, lt, u):
        q = math.sin(t * 9)
        C.act(t, T.amp(t, "B"), look=(.6, .2), wide=.2, brow=.6, yaw=.20, tilt=.10 * math.sin(t * 3), arms=(1.9 + .4 * q, 1.4 + .3 * q), blink=lt - .7)
        fl.rotation_euler = (0, .06 * math.sin(t * 4), .3)
        cam((lerp(-1.5, .6, ease(u)), lerp(-3.9, -3.6, u), lerp(1.5, 1.25, u)), (.12, -.6, 1.05), 28, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_family(S, T):
    """The family portrait: grandfather Water, great-aunt Rock, cousin Fire, and Ziad in the middle, squeezed. Flash."""
    studio()
    z = C.ziad((0, .25, 0), 0)
    D = Z6.drop(bag=False, mask=False)
    D["root"].scale = (1.35,) * 3
    RK = Z6.rockface(7, .72)
    K.prim("cylinder", "ht", K.pbr("ht", (.45, .04, .16), .7), RK["root"], loc=(.05, 0, 1.56), radius=.55, depth=.05, vertices=56, bevel=.02)
    K.prim("uv_sphere", "h2", K.pbr("ht", (.45, .04, .16), .7), RK["root"], loc=(.05, 0, 1.60), scale=(.34, .34, .24), segments=40, ring_count=28)
    for i in range(5):
        a = 2 * PI * i / 5
        K.prim("uv_sphere", "h3", K.pbr("hf", (1, .78, .15), .5), RK["root"], loc=(.38 + .07 * math.cos(a), -.42, 1.66 + .07 * math.sin(a)), scale=(.05, .03, .05), segments=16, ring_count=12)
    R, H, e = spark()
    R.scale = (.85,) * 3
    fl = K.light("AREA", (0, -4.2, 2.4), 0, (1, 1, 1), 1.2, (0, 0, 1.))
    p = (T.dur - T.w(8, 4)) * .62

    def anim(t, lt, u):
        f = max(0, 1 - abs(lt - p) / .07)
        fl.data.energy = 900 * f
        sq = ease(seg(lt, .1, .6))
        D["root"].location, D["root"].rotation_euler = (lerp(-1.3, -.72, sq), -.10, .02), (0, .08 * sq, .15)
        Z6.drop_act(D, t, 0, 0, (.2, .1), .1, lt - p - .06, .35, (1.0, .9), 0)
        RK["root"].location, RK["root"].rotation_euler = (lerp(1.5, .98, sq), .05, 0), (0, -.05 * sq, -.12)
        for l in RK["lids"]:
            l.location.z = 1.02
        Z5.look(RK["eyes"], -.1, 0, .15, lt - p - .06, 0)
        R.location = (.52, -.55, 1.72 + .05 * math.sin(t * 5))
        H.rotation_euler = (0, t * 2, 0)
        Z5.look(e, -.1, -.2, .075, lt - p - .06, .3)
        hands(z, ((.30, -.24, 1.10, .5, .3), (-.30, -.24, 1.10, .5, .3)))
        K.face(z, brows=.8, lids=.6 if lt < p + .3 else .1, jaw=.12, yaw=.08 * math.sin(t * 3), blink=lt - p - .06)
        cam((lerp(.8, -.15, ease(u)), lerp(-4.6, -3.9, u), lerp(1.5, 1.2, u)), (.08, 0, 1.0), 28, roll=lerp(-.06, .03, u))
        return {}
    return anim
