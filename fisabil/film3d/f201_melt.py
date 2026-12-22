"""FILM 2 «المدينة التي بناها لص», scene 1: the melting soldier.

Lines: 0 B the soldier is crying | 1 Z not crying, melting | 2 B this is lead, this is water | 3 Z yes, but it is 400 degrees | 4 B and lead? | 5 Z melts long before | 6 B he was my bravest | 7 Z take your hand out | 8 B which hand?
"""
import math

try:
    import bpy
    import cast as C
    import kit as K
    import vents as V
    from mathutils import Vector
    from m001_knock import GLASS, HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(3, 3, "NOAA Ocean Exploration")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_cry)), dict(t0=w(1) - .15, f=live(s_drip)), dict(t0=w(2) - .2, f=live(s_wide)), dict(t0=w(3) - .25, f=live(s_dial)), dict(t0=w(4) - .25, f=live(s_look)),
            dict(t0=w(5) - .25, f=live(s_puddle)), dict(t0=w(6) - .25, f=live(s_salute)), dict(t0=w(7) - .25, f=live(s_shout)), dict(t0=w(8) - .3, f=live(s_hand))]


def mood(near=6, far=34, col=(.075, .022, .012), g1=(.02, .55, .55), g2=(1, .20, .02), k=1., sky=(.006, .012, .014)):
    """Water lit by embers: warm dark red near the ground, petrol green far off. Every city of the film gets its own two glows."""
    K.world(sky, 1)
    K.Fog(near, far, col, .75)
    V.glow("far", g1, .30 * k, (-10, 26, 7), (26, 1, 20))
    V.glow("far2", g2, .42 * k, (9, 25, 1), (24, 1, 13))


def claw_hold(scale=1.):
    """Burghi's hand, very big, holding the soldier's foot."""
    R = K.empty("hold")
    cream, orange, stl = K.pbr("h_c", (.90, .74, .46), .35, coat=.4), K.pbr("h_o", (1., .22, .02), .3, coat=.6), K.pbr("h_s", (.5, .53, .56), .28, 1.)
    K.prim("uv_sphere", "pm", cream, R, loc=(.0, .0, -.28), scale=(.20,) * 3, segments=48, ring_count=32)
    K.tube("am", [(0, .02, -.40), (.25, .2, -.9), (.9, .6, -1.5)], .10, stl, R)
    for q in (-1, 1):
        K.tube("cl", [(q * .10, -.02, -.20), (q * .30, -.05, -.06), (q * .19, -.03, .07)], .060, orange, R, (1.1, 1, .7))
    K.prim("cylinder", "sc", K.pbr("h_b", (.95, .60, .18), .22, 1.), R, loc=(0, -.19, -.28), rot=(PI / 2, 0, 0), radius=.07, depth=.05, vertices=40, bevel=.012)
    K.prim("cube", "sl", K.pbr("h_k", (.01, .01, .01), .4), R, loc=(0, -.217, -.28), rot=(0, .5, 0), scale=(.055, .004, .010), size=2)
    return R


def back_city(seed=5, y=9, n=5, hot=5., z=-.2):
    """Towers behind, some with their own smoke."""
    import random
    r = random.Random(seed)
    m = V.rock("bk", hot)
    out = []
    for k in range(n):
        x = (k - (n - 1) / 2) * 3.4 + r.uniform(-.8, .8)
        h = r.uniform(3.5, 9)
        yy = y + r.uniform(-2, 5)
        _, mo = V.tower("bt%d" % k, h, r.uniform(.6, 1.1), seed + k, m, None, (x, yy, z), 3, 40, 64)
        P = V.smoke(16, seed + 40 + k)
        out.append((P, Vector((x, yy, z)) + mo[0][0], mo[0][1]))
    return out


def run_smoke(B, t):
    for k, (P, at, r) in enumerate(B):
        V.smoke_move(P, at, t + k * 3.1, r, 7., .13, 1.5, (.12, 0), k)


def s_cry(S, T):
    """Straight in: a proud lead soldier in black smoke, and his face begins to run."""
    mood()
    so = V.soldier(1.)
    claw_hold()
    so[0].location = (0, -.02, .05)
    fl, _ = V.ground(5., (50, 50), 200, amp=.6)
    fl.location.z = -1.5
    P = V.smoke(46, 2)
    E = V.embers(70, ((-2, 2), (-1.5, 3), (-1.2, 2.2)), 3)
    lead = bpy.data.materials["lead"]
    D = V.drops(3, lead)
    B = back_city(5, 8, z=-1.6)
    K.light("AREA", (-1.6, -2.4, 1.9), 60, (1, .92, .82), .9, (0, 0, .6))
    K.light("AREA", (1.8, 1.2, .2), 90, (1, .30, .05), 1., (0, 0, .6))
    K.light("AREA", (-1.9, 1.5, 1.4), 45, (.10, .75, .70), 1., (0, 0, .6))

    def anim(t, lt, u):
        V.smoke_move(P, (.05, .62, -1.3), t, .30, 4.2, .42, .9)
        run_smoke(B, t)
        V.ember_move(E, t, ((-2, 2), (-1.5, 3), (-1.2, 2.2)), .8)
        k = .46 * ease(seg(lt, -.35, T.w(1) + .1))
        V.melt(so, k, t, side=.55)
        V.drop_move(D, (.16 + .1 * k, -.12, .60 - .2 * k), -1.0, lt, .9, .030, .45)
        cam((lerp(.55, -.18, ease(u)), lerp(-1.55, -1.95, u), lerp(1.02, .74, u)), (lerp(.02, .06, u), 0, lerp(.80, .60, u)), 38, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_drip(S, T):
    """Beads of lead fall to the cold floor and set there like silver peas."""
    mood()
    g, h = V.ground(7., (30, 30), 220, amp=.35, flat=2.)
    so = V.soldier(1.)
    H = claw_hold()
    H.location, so[0].location = (0, 0, 1.02), (0, -.02, 1.07)
    lead = bpy.data.materials["lead"]
    D = V.drops(5, lead)
    Q = [(K.prim("uv_sphere", "pea", lead, None, segments=24, ring_count=16), .3 * k) for k in range(12)]
    P = V.smoke(40, 2)
    E = V.embers(60, ((-3, 3), (-1.5, 4), (0, 3)), 4)
    B = back_city(8, 8)
    K.light("AREA", (-1.9, -2.6, 2.6), 80, (1, .92, .82), .9, (0, 0, .7))
    K.light("AREA", (1.8, 1.2, .5), 100, (1, .30, .05), 1., (0, 0, .8))
    K.light("AREA", (-1.9, 1.5, 1.4), 40, (.10, .75, .70), 1., (0, 0, .6))
    f = h(.2, -.15)

    def anim(t, lt, u):
        V.smoke_move(P, (.0, .75, .0), t, .30, 4.6, .42, .9)
        run_smoke(B, t)
        V.ember_move(E, t, ((-3, 3), (-1.5, 4), (0, 3)), .8)
        k = lerp(.48, .74, ease(u))
        V.melt(so, k, t, side=.55)
        V.drop_move(D, (.22, -.15, 1.30 - .15 * u), f + .03, lt, .75, .040, -.6)
        for i, (o, d) in enumerate(Q):
            q = ease(seg(lt, d, d + .12))
            a = i * 2.4
            r = .10 * math.sqrt(i + .4) * (1 + .4 * math.exp(-3 * max(0, lt - d)))
            x, y = .2 + r * math.cos(a), -.18 + r * math.sin(a)
            o.scale = (.045 * q, .045 * q, .034 * q + .0001)
            o.location = (x, y, h(x, y) + .028)
        cam((lerp(-.9, .85, ease(u)), lerp(-1.9, -2.2, u), lerp(1.55, .30, ease(u))), (.12, 0, lerp(1.45, .80, ease(u))), 24, roll=lerp(.08, -.06, u))
        return {}
    return anim


def set_out(seed=11, jet=(.62, .35)):
    """The place itself: a low chimney with its black jet, the walking machine behind, Burghi in front."""
    mood()
    g, h = V.ground(9., (60, 60), 240, amp=.7, flat=2.6)
    m = V.rock("jr", 7.)
    _, mo = V.tower("jt", 1.05, .42, 21, m, None, (*jet, h(*jet)), 3, 72, 80, .5)
    at = Vector((*jet, h(*jet))) + mo[0][0]
    P = V.smoke(54, 2)
    B = back_city(seed, 10, 6)
    K.light("AREA", (-3.2, -4.2, 4.4), 330, (1, .90, .78), 1.6, (0, 0, .9))
    K.light("AREA", (3.4, 1.8, 1.0), 130, (1, .28, .04), 1.6, (.2, 0, .8))
    K.light("AREA", (-4, 3.5, 2.6), 420, (.08, .70, .66), 2., (0, 0, 1))
    E = V.embers(110, ((-5, 5), (-3, 7), (0, 5)), 6, size=(.008, .024))
    return h, at, P, B, E


def run(ctx, t, jr=.20):
    h, at, P, B, E = ctx
    V.smoke_move(P, at, t, jr, 5.5, .36, 1.3, (.05, .05))
    run_smoke(B, t)
    V.ember_move(E, t, ((-5, 5), (-3, 7), (0, 5)), .6)


def s_wide(S, T):
    """Where are we? A red-hot black city, a walking machine, a robot fishing with a soldier in a jet of smoke."""
    ctx = set_out()
    W = V.walker()
    W["root"].location, W["root"].rotation_euler = (-2.7, 2.6, ctx[0](-2.7, 2.6) + .05), (0, 0, .55)
    z = C.ziad((0, 0, 0), 0)
    z.parent = W["body"]
    z.location, z.scale = (0, .05, -.62), (1,) * 3
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (.02, -.42, ctx[0](0, -.4)), (0, 0, .55), (.92,) * 3
    so = V.soldier(.30)

    def anim(t, lt, u):
        run(ctx, t)
        V.walk(W, t, 0, .12)
        V.melt(so, .8, t, side=.6)
        pt = seg(lt, .1, .5)
        C.act(t, T.amp(t, "B"), look=(.5 * math.sin(lt * 4), -.2), wide=.6, brow=-.6, yaw=.25 * math.sin(lt * 2.5), arms=(.6 * ease(pt), 1.75 + .05 * math.sin(t * 9)), blink=lt - 1.)
        bpy.context.view_layer.update()
        q = bpy.data.objects["b_hand.1"].matrix_world
        so[0].location = q @ Vector((0, -.02, -.12))
        so[0].rotation_euler = (0, .15 * math.sin(t * 2), .3)
        hands(z, GLASS, GLASS, 1)
        K.face(z, brows=.9, lids=.6, jaw=.35, pitch=.12, yaw=-.1, blink=lt - .7)
        cam((lerp(3.6, 1.7, ease(u)), lerp(-5.4, -4.3, ease(u)), lerp(.45, 1.55, u)), (lerp(-.7, -.35, u), .3, lerp(1.5, 1.05, u)), 26, roll=lerp(-.08, .03, u))
        return {}
    return anim


def in_dome(zy=.0):
    """Close on Ziad behind the glass of the machine, the black city outside."""
    mood()
    g, h = V.ground(9., (60, 60), 200, amp=.7, flat=2.6)
    B = back_city(31, 7, 6)
    W = V.walker()
    V.stow(W)
    z = C.ziad((0, 0, 0), 0)
    z.parent = W["body"]
    z.location = (0, zy, -.62)
    K.light("AREA", (-1.8, -3.0, 3.3), 95, (1, .92, .82), .9, (0, 0, 2.2))
    K.light("AREA", (2.2, .8, 1.6), 120, (1, .30, .05), 1., (0, 0, 2.2))
    K.light("AREA", (-2.4, 1.8, 3.0), 80, (.10, .75, .70), 1.2, (0, 0, 2.2))
    K.light("AREA", (0, -.75, 1.45), 5, (1, .6, .25), .5, (0, 0, 2.2))
    E = V.embers(70, ((-3, 3), (-2.2, 4), (.6, 4)), 8, size=(.006, .018))
    return B, W, z, E


def s_dial(S, T):
    """The heat dial on the dashboard climbs to its red end while he reads it."""
    B, W, z, E = in_dome()
    D = K.empty("dial", (.0, -1.02, 1.50))
    D.rotation_euler = (-.35, 0, 0)
    K.prim("cylinder", "df", K.pbr("d_f", (.95, .88, .70), .35, coat=.6), D, rot=(PI / 2, 0, 0), radius=.30, depth=.05, vertices=96, bevel=.01)
    K.prim("torus", "dr", K.pbr("d_r", (.95, .58, .17), .2, 1.), D, loc=(0, -.02, 0), rot=(PI / 2, 0, 0), major_radius=.31, minor_radius=.035, major_segments=96)
    for i in range(13):
        a = lerp(PI * 1.18, -PI * .18, i / 12)
        col = (.02, .45, .45) if i < 5 else (1, .45, .02) if i < 9 else (.95, .02, .01)
        K.prim("cube", "tk", K.pbr("tk%d" % i, col, .4, emit=col, es=.6 if i > 8 else .1), D, loc=(.235 * math.cos(a), -.03, .235 * math.sin(a)), rot=(0, -a, 0), scale=(.030, .004, .013), size=2)
    N = K.empty("nd", (0, -.045, 0), D)
    K.prim("cone", "np", K.pbr("n_r", (.9, .03, .02), .3, coat=.5), N, loc=(.10, 0, 0), rot=(0, PI / 2, 0), radius1=.022, radius2=.003, depth=.22, vertices=24)
    K.prim("cylinder", "nc", K.pbr("n_b", (.95, .58, .17), .2, 1.), N, rot=(PI / 2, 0, 0), radius=.035, depth=.03, vertices=32)

    def anim(t, lt, u):
        run_smoke(B, t)
        V.ember_move(E, t, ((-3, 3), (-2.2, 4), (.6, 4)), .6)
        V.walk(W, t, 0)
        a = lerp(PI * 1.1, -PI * .16, ease(seg(lt, .1, 1.3)))
        N.rotation_euler = (0, -a + .05 * math.sin(t * 40) * seg(lt, 1.2, 1.4), 0)
        k = ease(seg(lt, .9, 1.3))
        hands(z, HANG, GLASS, k)
        K.face(z, brows=lerp(.2, 1, k), lids=lerp(0, .9, k), jaw=T.amp(t, "Z"), pitch=lerp(.30, .02, k), yaw=.06 * math.sin(t * 2), blink=lt - .7)
        e = ease(seg(u, .25, .95))
        cam((lerp(-.5, .55, u), lerp(-2.1, -3.1, e), lerp(1.65, 1.95, e)), (0, lerp(-1.0, -.4, e), lerp(1.52, 2.0, e)), 34, roll=lerp(-.10, .04, u))
        return {}
    return anim


def s_look(S, T):
    """Burghi looks at the thing in his claw, then at us."""
    ctx = set_out(17)
    b = C.robot()
    b.location, b.rotation_euler = (-.10, -.55, ctx[0](0, -.5)), (0, 0, .12)
    so = V.soldier(.34)

    def anim(t, lt, u):
        run(ctx, t)
        V.melt(so, .92, t, side=.6)
        k = ease(seg(lt, .35, .6))
        C.act(t, T.amp(t, "B"), look=(lerp(.9, .0, k), lerp(.3, 0, k)), wide=.3 + .5 * k, brow=-.8, yaw=lerp(.4, 0, k), tilt=.12 * math.sin(t * 2), arms=(.2, 1.95), blink=lt - .25)
        bpy.context.view_layer.update()
        q = bpy.data.objects["b_hand.1"].matrix_world
        so[0].location = q @ Vector((0, -.02, -.12))
        cam((lerp(.75, .30, ease(u)), lerp(-2.5, -2.05, u), lerp(1.0, 1.3, u)), (.10, -.5, 1.13), 34, roll=.08 - .1 * u)
        return {}
    return anim


def s_puddle(S, T):
    """Nothing is left on the toy's foot but a pool of metal with a hat on it."""
    mood()
    so = V.soldier(1.)
    claw_hold()
    so[0].location = (0, -.02, .05)
    fl, _ = V.ground(5., (50, 50), 200, amp=.6)
    fl.location.z = -1.5
    P = V.smoke(46, 2)
    E = V.embers(70, ((-2, 2), (-1.5, 3), (-1.2, 2.2)), 9)
    D = V.drops(6, bpy.data.materials["lead"])
    B = back_city(25, 8, z=-1.6)
    K.light("AREA", (1.6, -2.2, 1.7), 60, (1, .92, .82), .9, (0, 0, .4))
    K.light("AREA", (-1.8, 1.0, .1), 100, (1, .30, .05), 1., (0, 0, .4))
    K.light("AREA", (1.9, 1.5, 1.4), 45, (.10, .75, .70), 1., (0, 0, .5))

    def anim(t, lt, u):
        V.smoke_move(P, (-.05, .62, -1.3), t, .30, 4.2, .42, .9)
        run_smoke(B, t)
        V.ember_move(E, t, ((-2, 2), (-1.5, 3), (-1.2, 2.2)), .8)
        V.melt(so, lerp(.72, 1.05, ease(u)), t, side=.35)
        V.drop_move(D, (.24, -.10, .10), -1.2, lt, .8, .036, -1.)
        cam((lerp(-.8, .45, ease(u)), lerp(-1.75, -1.35, u), lerp(.35, 1.05, u)), (.05, 0, lerp(.42, .22, u)), 35, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_salute(S, T):
    """A last salute."""
    ctx = set_out(29, (.95, .55))
    b = C.robot()
    b.location, b.rotation_euler = (0, -.55, ctx[0](0, -.5)), (0, 0, .15)
    so = V.soldier(.34)

    def anim(t, lt, u):
        run(ctx, t)
        V.melt(so, 1.05, t, side=.3)
        k = ease(seg(lt, .25, .5))
        C.act(t, T.amp(t, "B"), look=(.5, -.5), wide=.1, brow=-1, yaw=.12, nod=.10 * math.sin(PI * seg(lt, .9, 1.5)), tilt=-.05, arms=(2.75 * k, 1.5), blink=lt - .8)
        bpy.context.view_layer.update()
        q = bpy.data.objects["b_hand.1"].matrix_world
        so[0].location = q @ Vector((0, -.02, -.12))
        cam((lerp(-1.0, -.35, ease(u)), lerp(-2.7, -2.3, u), lerp(.65, .85, u)), (.08, -.5, lerp(.95, 1.10, u)), 33, roll=-.06 + .08 * u)
        return {}
    return anim


def s_shout(S, T):
    """Ziad shouts from behind the glass; it carries nothing out but his face."""
    B, W, z, E = in_dome()

    def anim(t, lt, u):
        run_smoke(B, t)
        V.ember_move(E, t, ((-3, 3), (-2.2, 4), (.6, 4)), .6)
        V.walk(W, t, 0)
        k = abs(math.sin(lt * 9)) * (lt < 1.4)
        hands(z, GLASS, ((.42, -.44, 1.66, -1.3, 0), (-.42, -.44, 1.66, -1.3, 0)), k)
        K.face(z, brows=.9, lids=.8, jaw=T.amp(t, "Z") * 1.25, pitch=.05 + .04 * k, yaw=-.12, lean=.12, blink=lt - 1.1)
        cam((lerp(.75, .1, ease(u)), lerp(-2.6, -1.85, ease(u)), lerp(1.75, 2.0, u)), (.0, -.3, lerp(2.0, 2.06, u)), 30, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_hand(S, T):
    """«Which hand?» Two claws hang from a wire; a screw is missing, and something small swims off into the dark."""
    ctx = set_out(37, (1.2, .7))
    b = C.robot()
    b.location, b.rotation_euler = (0, -.55, ctx[0](0, -.5)), (0, 0, .05)
    O = bpy.data.objects
    hand = O["b_hand.1"]
    cl = [o for o in hand.children if o.type == "CURVE"]
    piv = []
    for i, o in enumerate(cl):
        e = K.empty("pv%d" % i, (0, 0, -.045), hand)
        o.parent = e
        o.location = (0, 0, .045)
        piv.append(e)
    K.tube("wire", [(0, 0, -.02), (.02, 0, -.05), (-.02, 0, -.08), (0, 0, -.11)], .007, K.pbr("wr", (.9, .5, .1), .3, 1.), hand)
    hole = K.prim("cylinder", "hole", K.pbr("ho", (.004, .004, .005), .8), hand, loc=(0, -.043, 0), rot=(PI / 2, 0, 0), radius=.018, depth=.01, vertices=32)
    K.prim("torus", "hr", K.pbr("hr", (.95, .58, .17), .2, 1.), hand, loc=(0, -.046, 0), rot=(PI / 2, 0, 0), major_radius=.022, minor_radius=.005, major_segments=40)
    a0 = T.w(8) - T.w(8) + .3

    def anim(t, lt, u):
        run(ctx, t)
        k = ease(seg(lt, .0, .45))
        dr = ease(seg(lt, .55, .8))
        for i, e in enumerate(piv):
            e.rotation_euler = (.5 * dr * math.sin(t * 5 + i), (1 if i else -1) * dr * (.9 + .35 * math.sin(t * 6.3 + 2 * i)), 0)
            e.location = (0, 0, -.045 - .075 * dr)
        j = ease(seg(lt, 1.0, 1.3))
        C.act(t, T.amp(t, "B"), look=(lerp(.1, .95, k), lerp(0, .45, k)), wide=lerp(.2, 1, j), brow=lerp(0, -.9, j), yaw=.30 * k, arms=(.15, 2.45 * k), blink=lt - .55)
        cam((lerp(-.25, .30, ease(u)), lerp(-2.6, -1.75, ease(u)), lerp(1.05, 1.30, u)), (lerp(.05, .20, u), -.55, lerp(1.10, 1.22, u)), 34, roll=-.07 + .11 * u)
        return {}
    return anim
