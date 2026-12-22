"""FILM 2, scene 5: suspect one, the knight in iron armour. Indian Ocean: gold and deep turquoise.

Lines: 0 Z the Indian Ocean, let us look for one who loves iron | 1 B like this one? | 2 Z a snail... wearing armour | 3 B its armour is of iron! we caught it | 4 Z search him | 5 B hundreds of scales and no screw among them |
6 B and what does it eat | 7 Z nothing, the bacteria in its belly feed it | 8 B the kitchen is in his belly? I want one | 9 Z he makes his armour from the iron of this water | 10 B iron? in the water? | 11 Z yes, the water here holds... | 12 B the knight is gone, and the second screw with him
"""
import math
import random

try:
    import bpy
    import cast as C
    import f201_melt as M1
    import f202_city as M2
    import kit as K
    import sea5 as Z5
    import vents as V
    from mathutils import Vector
    from m001_knock import GLASS, GUARD, HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_land",)
SOURCES = [(3, 3, "Scientific American"), (5, 5, "Live Science"), (7, 7, "Live Science"), (9, 9, "Scientific American")]
GOLD, TEAL = (1, .52, .08), (.0, .42, .52)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_land)), dict(t0=w(0, 2) - .25, f=live(s_search)), dict(t0=w(1) - .25, f=live(s_knight)), dict(t0=w(2) - .25, f=live(s_awe)), dict(t0=w(3) - .25, f=live(s_caught)),
            dict(t0=w(4) - .25, f=live(s_order)), dict(t0=w(5) - .3, f=live(s_scales)), dict(t0=w(6) - .25, f=live(s_menu)), dict(t0=w(7) - .3, f=live(s_belly)), dict(t0=w(8) - .3, f=live(s_kitchen)),
            dict(t0=w(9) - .3, f=live(s_forge)), dict(t0=w(10) - .25, f=live(s_think)), dict(t0=w(11) - .25, f=live(s_quake)), dict(t0=w(12) - .3, f=live(s_gone))]


def place(seed=121, tgt=(0, 0, .8), amp=.45, k=1., n=6, y=10):
    """Gold smoke light on turquoise dark."""
    M1.mood(7, 36, (.012, .040, .050), TEAL, GOLD, 1.0, (.003, .012, .018))
    g, h = V.ground(14., (60, 60), 220, (.030, .045, .050), (.24, .15, .03), 0, amp, 2.8)
    B = M1.back_city(seed, y, n, 3.5)
    E = V.embers(100, ((-5, 5), (-3, 7), (0, 5)), 6, (1, .62, .12), (.007, .022))
    K.light("AREA", (-3.0, -4.0, 3.8), 230 * k, (1, .93, .82), 1.4, tgt)
    K.light("AREA", (3.2, 1.6, 1.2), 190 * k, (1, .56, .12), 1.5, tgt)
    K.light("AREA", (-3.6, 2.8, 2.6), 260 * k, (.05, .62, .80), 2., tgt)
    return h, B, E


def tick(B, E, t):
    M1.run_smoke(B, t)
    V.ember_move(E, t, ((-5, 5), (-3, 7), (0, 5)), .5)


def footless():
    b = C.robot()
    for o in [o for o in b.children if o.name.startswith(("wheel", "axle"))]:
        bpy.data.objects.remove(o)
    K.tube("peg", [(0, 0, .34), (0, 0, .02)], .035, K.pbr("peg", (.62, .30, .10), .5), b)        # a peg leg, like a pirate
    K.prim("cylinder", "pf", K.pbr("pf", (.95, .58, .17), .2, 1.), b, loc=(0, 0, .03), radius=.06, depth=.06, vertices=32, bevel=.01)
    return b


def s_land(S, T):
    """The machine drops out of the dark on six legs; the dust jumps."""
    h, B, E = place(121, (0, .5, 1.2), 1.0, 1.7)
    W, z, b = M2.ride()
    P = V.smoke(30, 77, (.10, .09, .06), (1, .6, .2), .5)
    D = T.w(0) + .1

    def anim(t, lt, u):
        tick(B, E, t)
        q = seg(lt, 0, D * .75)
        sq = math.sin(PI * seg(lt, D * .72, D * .72 + .5))
        V.walk(W, t, 0, .9 * sq - .4 * (q < 1))
        W["root"].location, W["root"].rotation_euler = (0, 1.0, .05 + 7.5 * (1 - q * q) - .35 * sq), (0, .05 * math.sin(t * 2), .25)
        hands(z, GUARD)
        K.face(z, brows=1, lids=.8, jaw=.5 * (q < 1))
        C.act(t, 0, look=(0, -.4), wide=1, brow=-1, arms=(2.8, 2.8))
        for i, (o, ph, a, w_, s) in enumerate(P):
            r = max(0, lt - D * .72)
            d = (1.3 + 2.6 * (1 - math.exp(-2 * r))) * (.6 + .5 * w_)
            o.hide_render = r <= 0
            o.location = (d * math.cos(a), 1 + d * math.sin(a), .12 + .6 * w_ * min(1, r))
            o.scale = (.42 * min(1, r * 2) + .001,) * 3
        cam((lerp(-3.2, -2.4, u), lerp(-5.4, -5.0, u), lerp(.5, 1.0, u) + .05 * sq * math.sin(t * 50)), (0, 1, lerp(3.0, 1.35, ease(seg(u, 0, .7)))), 26, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_search(S, T):
    """The lamps comb the ground like two torches."""
    h, B, E = place(122, (0, .5, 1.), 1.1, 1.2, 7)
    W, z, b = M2.ride()
    W["root"].location, W["root"].rotation_euler = (-.6, 2.4, .05), (0, 0, .15)
    for e, sp in W["lamps"]:
        sp.data.energy = 900

    def anim(t, lt, u):
        tick(B, E, t)
        V.walk(W, t, .7)
        W["root"].location.y = 2.4 - .7 * lt
        for k, (e, sp) in enumerate(W["lamps"]):
            e.rotation_euler = (.42 + .10 * math.sin(t * 1.7 + k), 0, .55 * math.sin(t * 2.0 + k * 2.2))
        hands(z, HANG)
        K.face(z, brows=.2, lids=.1, jaw=T.amp(t, "Z"), pitch=.18, yaw=.35 * math.sin(t * 2))
        C.act(t, 0, look=(.8 * math.sin(t * 2.4), -.6), wide=.3, yaw=.5 * math.sin(t * 2.4), nod=.15)
        cam((lerp(3.2, 1.4, ease(u)), lerp(-4.6, -5.0, u), lerp(1.9, .55, ease(u))), (lerp(-.6, -.2, u), lerp(1.6, .4, u), lerp(1.0, 1.4, u)), 27, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_knight(S, T):
    """A knight comes out from behind a stone, one foot, slow, magnificent."""
    h, B, E = place(123, (0, 0, .55), .25)
    N = Z5.snail()
    K.light("SPOT", (.6, -3.2, 3.2), 300, (1, .85, .6), .08, (0, 0, .5), None, 26, .4).visible_camera = False

    def anim(t, lt, u):
        tick(B, E, t)
        N["root"].location, N["root"].rotation_euler = (lerp(-.35, .1, u), lerp(.35, -.05, u), .02), (0, 0, lerp(.85, .45, u))
        Z5.snail_move(N, t, 1., (lerp(.7, 0, ease(u)), 0), .1, lt - .9, proud=ease(seg(lt, .3, 1.0)))
        cam((lerp(1.9, .5, ease(u)), lerp(-2.4, -2.9, u), lerp(.18, .62, u)), (0, -.05, lerp(.45, .60, u)), 30, roll=lerp(-.10, .06, u))
        return {}
    return anim


def dome(seed=124):
    """Ziad under the dome in this ocean's light."""
    M1.mood(7, 36, (.012, .040, .050), TEAL, GOLD, 1.0, (.003, .012, .018))
    V.ground(14., (60, 60), 200, (.030, .045, .050), (.24, .15, .03), 0, .7, 2.6)
    B = M1.back_city(seed, 7, 6, 3.5)
    W = V.walker()
    V.stow(W)
    z = C.ziad((0, 0, 0), 0)
    z.parent = W["body"]
    z.location = (0, 0, -.62)
    K.light("AREA", (-1.8, -3.0, 3.3), 95, (1, .93, .84), .9, (0, 0, 2.2))
    K.light("AREA", (2.2, .8, 1.6), 110, (1, .56, .12), 1., (0, 0, 2.2))
    K.light("AREA", (-2.4, 1.8, 3.0), 90, (.05, .62, .80), 1.2, (0, 0, 2.2))
    E = V.embers(70, ((-5, 5), (-3, 7), (0, 5)), 8, (1, .62, .12), (.006, .018))
    return B, W, z, E


def s_awe(S, T):
    """The word «snail» comes out of him in two halves."""
    B, W, z, E = dome()
    p = T.w(2, 1) - T.w(2) + .2

    def anim(t, lt, u):
        tick(B, E, t)
        V.walk(W, t, 0, .3)
        k = ease(seg(lt, p - .1, p + .2))
        hands(z, HANG, GLASS, k)
        K.face(z, brows=lerp(-.2, 1, k), lids=lerp(-.35, .8, k), jaw=T.amp(t, "Z"), pitch=.26, yaw=lerp(.2, -.05, k), lean=.12, blink=lt - .5)
        cam((lerp(-.8, .3, ease(u)), lerp(-2.5, -1.9, u), lerp(1.2, 1.6, u)), (0, -.3, 1.93), 31, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_caught(S, T):
    """Burghi leaps on the suspect with a bucket... of air."""
    h, B, E = place(126, (0, -.2, .7), .25)
    N = Z5.snail()
    N["root"].location, N["root"].rotation_euler, N["root"].scale = (.62, -.15, .02), (0, 0, -.45), (.85,) * 3
    b = footless()
    p = T.w(3, 3) - T.w(3) + .25

    def anim(t, lt, u):
        tick(B, E, t)
        j = seg(lt, p - .25, p + .15)
        x = lerp(-1.2, -.42, ease(j))
        b.location, b.rotation_euler = (x, -.25, .02 + .55 * math.sin(PI * j)), (.0, .22 * math.sin(PI * j), .75)
        C.act(t, T.amp(t, "B"), look=(.6, -.5), wide=.7, brow=.5, yaw=.25, nod=.12, arms=(lerp(.3, 1.5, ease(j)), lerp(2.6, 1.5, ease(j))), blink=lt - .5)
        Z5.snail_move(N, t, .2, (-.8, .5), .8 * ease(j), 9, tuck=.75 * ease(seg(lt, p, p + .2)))
        cam((lerp(-.9, .5, u), lerp(-3.5, -3.0, u), lerp(.5, .95, u)), (.05, -.1, .72), 28, roll=lerp(-.08, .09, u))
        return {}
    return anim


def s_order(S, T):
    """One word, one finger."""
    B, W, z, E = dome(127)

    def anim(t, lt, u):
        tick(B, E, t)
        V.walk(W, t, 0, .3)
        k = ease(seg(lt, .05, .25))
        hands(z, HANG, ((.30, -.16, .98, 1.3, 0), (-.16, -.66, 1.44, -.1, 1.5)), k)
        K.face(z, brows=-.8, lids=-.1, jaw=T.amp(t, "Z"), pitch=.12, yaw=-.05, lean=.10)
        cam((lerp(-.35, -.15, u), lerp(-2.2, -1.7, ease(u)), lerp(1.75, 1.95, u)), (-.04, -.3, 1.98), 31, roll=lerp(-.09, .02, u))
        return {}
    return anim


def s_scales(S, T):
    """Plate after plate is lifted and looked under."""
    h, B, E = place(128, (0, 0, .4), .2, .55)
    N = Z5.snail()
    N["root"].rotation_euler = (0, 0, 1.15)
    cl = M1.claw_hold()
    cl.scale = (.42,) * 3
    K.light("AREA", (.4, -2.0, 1.2), 26, (1, .9, .75), .5, (0, -.2, .3))
    pl = [p for p, row, a in N["plates"] if row == 2]
    base = [p.rotation_euler.y for p in pl]

    def anim(t, lt, u):
        tick(B, E, t)
        Z5.snail_move(N, t, .1, (-.6, .1), .6, lt - 1.1, tuck=.2)
        c = lerp(2.0, 9.0, u)
        for i, p in enumerate(pl):
            q = max(0, 1 - abs((i % 15) - c) / 1.6)
            p.rotation_euler.y = -.35 - 1.25 * q
        a = lerp(-2.5, -1.2, u)
        cl.location = (.85 * math.cos(a), .72 * math.sin(a) - .02, .52 + .04 * math.sin(t * 9))
        cl.rotation_euler = (PI, .2 * math.sin(t * 7), a)
        cam((1.7 * math.cos(a - .25), 1.7 * math.sin(a - .25), lerp(.55, .85, u)), (.30 * math.cos(a), .3 * math.sin(a), .30), 31, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_menu(S, T):
    """A robot waiter with a tablecloth on his arm asks for the order."""
    h, B, E = place(129, (0, -.2, .7), .25)
    N = Z5.snail()
    N["root"].location, N["root"].rotation_euler, N["root"].scale = (-.68, -.05, .02), (0, 0, .50), (.82,) * 3
    b = footless()
    b.location, b.rotation_euler = (.55, -.2, .02), (0, 0, -.55)
    hand = bpy.data.objects["b_hand.1"]
    cloth = K.pbr("clo", (.95, .94, .90), .8, bump=.1, bscale=40)
    n = 14
    v = [(.20 * (i / n - .5), -.05 + .012 * math.sin(i * 1.4 + j * .3), .02 - .30 * j / n) for j in range(n + 1) for i in range(n + 1)]
    K.mesh("clo", v, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)], cloth, hand)

    def anim(t, lt, u):
        tick(B, E, t)
        Z5.snail_move(N, t, .1, (.7, .2), .1, lt - .7, proud=.5, tuck=0)
        C.act(t, T.amp(t, "B"), look=(-.6, -.3), wide=.1, brow=.6, yaw=-.15, nod=.20 * math.sin(PI * seg(lt, .1, .9)), tilt=.06, arms=(.3, 1.4), blink=lt - .4)
        cam((lerp(.8, -.4, ease(u)), lerp(-3.1, -3.3, u), lerp(.55, .85, u)), (-.02, -.1, .70), 28, roll=lerp(.07, -.08, u))
        return {}
    return anim


def bugs(n, seed, mat_cols=((.10, .75, .35), (.95, .65, .08), (.90, .25, .45))):
    """Small round workers with a chef's hat: the bacteria."""
    r = random.Random(seed)
    out = []
    hat = K.pbr("hat", (.98, .97, .94), .6)
    for i in range(n):
        e = K.empty("bug")
        m = K.pbr("bg%d" % (i % 3), mat_cols[i % 3], .25, coat=.7, sss=.25)
        K.prim("uv_sphere", "bb", m, e, scale=(.15, .13, .19), segments=36, ring_count=24)
        K.prim("cylinder", "h1", hat, e, loc=(0, 0, .20), radius=.10, depth=.10, vertices=32, bevel=.02)
        for k in range(5):
            a = 2 * PI * k / 5
            K.prim("uv_sphere", "h2", hat, e, loc=(.06 * math.cos(a), .06 * math.sin(a), .28), scale=(.065,) * 3, segments=20, ring_count=14)
        Ey = Z5.eyes(e, .042, .05, -.115, .05)
        out.append((e, Ey, r.uniform(0, 7), r.uniform(.8, 1.3)))
    return out


def s_belly(S, T):
    """Inside the snail: a warm round kitchen, dozens of tiny cooks, a pot, and nobody at the table."""
    K.world((.05, .02, .01), 1)
    K.Fog(4, 14, (.20, .07, .02), .7)
    w = K.pbr("bw", (.85, .32, .22), .4, coat=.7, sss=.35, bump=.5, bscale=3, col2=(.95, .50, .25), cscale=1.2)
    o = K.prim("uv_sphere", "belly", w, None, scale=(4.2, 4.6, 3.2), segments=128, ring_count=80)
    for p in o.data.vertices:
        p.co *= 1 + .05 * math.sin(p.co.z * 30) + .06 * K.fbm(p.co.x * 2, p.co.y * 2, p.co.z * 2, 4)
    K.prim("cylinder", "tb", K.pbr("tb", (.45, .20, .06), .45, coat=.4, bump=.1, bscale=6), None, loc=(0, .4, -1.62), radius=1.9, depth=.12, vertices=96, bevel=.03)
    brs = K.pbr("cb", (.95, .58, .17), .18, 1.)
    K.prim("cylinder", "ct", brs, None, loc=(0, .5, -1.10), radius=.72, depth=.85, vertices=80, bevel=.06)
    K.prim("torus", "cr", brs, None, loc=(0, .5, -.68), major_radius=.72, minor_radius=.05, major_segments=80)
    soup = K.prim("cylinder", "so", K.pbr("so", (1, .55, .04), .1, coat=1., emit=(1, .45, .03), es=.9), None, loc=(0, .5, -.72), radius=.68, depth=.04, vertices=80)
    Bg = bugs(17, 4)
    st = [K.empty("sp", (0, 0, 0)) for _ in range(2)]
    for e in st:
        K.tube("sl", [(0, 0, 0), (0, 0, 1.1)], .025, K.pbr("sl", (.60, .35, .14), .5), e)
    K.light("AREA", (-2.0, -2.8, 1.8), 130, (1, .92, .80), 1.2, (0, .4, -.8))
    K.light("AREA", (2.4, 1.6, 1.4), 120, (1, .45, .12), 1.2, (0, .4, -.8))
    K.light("POINT", (0, .5, -.3), 26, (1, .5, .08), .4)
    P = V.smoke(12, 9, (.95, .85, .75), (1, .8, .5), .22)

    def anim(t, lt, u):
        V.smoke_move(P, (0, .5, -.7), t, .34, 2.4, .3, 1.)
        for i, (e, Ey, ph, s) in enumerate(Bg):
            if i < 2:
                a = t * 2.4 + PI * i
                e.location = (.50 * math.cos(a) * 1.7, .5 + .50 * math.sin(a) * 1.7, -.42 + .05 * math.sin(t * 9 + i))
                st[i].location = (.42 * math.cos(a), .5 + .42 * math.sin(a), -.95)
                st[i].rotation_euler = (-.45 * math.sin(a), .45 * math.cos(a), 0)
                e.rotation_euler = (0, 0, a)
            else:
                a = 2 * PI * i / 15 + .35 * t * (1 if i % 2 else -1)
                r = 1.25 + .45 * (i % 3) / 2
                e.location = (r * math.cos(a), .4 + r * math.sin(a) * .9, -1.37 + .10 * abs(math.sin(t * 7 + ph)))
                e.rotation_euler = (0, .15 * math.sin(t * 7 + ph), a * .3)
            e.scale = (s,) * 3
            Z5.look(Ey, .4 * math.sin(t + ph), -.1, .042, (t + ph) % 2.2)
        cam((lerp(1.6, -.9, ease(u)), lerp(-3.5, -2.9, u), lerp(.9, -.1, u)), (0, .4, -1.0), 27, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_kitchen(S, T):
    """He opens the little door of his own belly: a spider web."""
    h, B, E = place(131, (0, -.5, .8), .3)
    b = footless()
    b.location, b.rotation_euler = (0, -.55, .02), (0, 0, .06)
    O = bpy.data.objects
    dial = O["dial"]
    piv = K.empty("dp", (-.095, -.215, .27), O["b_body"])
    M = dial.matrix_basis.copy()
    dial.parent = piv
    dial.location = (.095, -.007, 0)
    O["needle"].hide_render = True
    K.prim("uv_sphere", "hole", K.pbr("hole", (.01, .008, .006), .8), O["b_body"], loc=(0, -.205, .27), rot=(-.3, 0, 0), scale=(.080, .035, .080), segments=32, ring_count=20)
    web = K.pbr("web", (.95, .95, .95), .5, emit=(1, 1, 1), es=.3)
    for k in range(8):
        a = 2 * PI * k / 8
        K.tube("wb", [(0, -.243, .278), (.074 * math.cos(a), -.240, .278 + .074 * math.sin(a))], .0016, web, O["b_body"])
    for r in (.025, .045, .064):
        K.prim("torus", "wr", web, O["b_body"], loc=(0, -.242, .278), rot=(PI / 2 - .3, 0, 0), major_radius=r, minor_radius=.0015, major_segments=8)
    p = T.w(8, 3) - T.w(8) + .1

    def anim(t, lt, u):
        tick(B, E, t)
        k = ease(seg(lt, .25, .65))
        piv.rotation_euler = (0, 0, 1.9 * k)
        d = ease(seg(lt, p, p + .3))
        C.act(t, T.amp(t, "B"), look=(0, lerp(-.8, .3, d)), wide=.3 + .4 * d, brow=lerp(.2, -.9, d), nod=lerp(.32, -.05, d), arms=(.9 * k, .9), blink=lt - .8)
        cam((lerp(.5, -.15, u), lerp(-2.0, -1.75, u), lerp(.75, 1.0, u)), (0, -.6, lerp(.80, 1.08, ease(u))), 28, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_forge(S, T):
    """Dark grains fly out of the smoke and click onto the armour, plate by plate."""
    h, B, E = place(132, (0, 0, .5), .2)
    N = Z5.snail()
    N["root"].rotation_euler = (0, 0, .75)
    _, mo = V.tower("ft", .8, .34, 41, V.rock("ftm", 6.), None, (1.55, .8, 0), 2, 60, 60, .5)
    at = Vector((1.55, .8, 0)) + mo[0][0]
    P = V.smoke(40, 3)
    r = random.Random(6)
    gm = [K.pbr("gr0", (.30, .32, .36), .12, 1.), K.pbr("gr1", (.95, .60, .18), .12, 1.)]
    G = []
    for i in range(150):
        o = K.prim("ico_sphere", "gr", gm[i % 2], None, subdivisions=1) if i < 2 else K.link(bpy.data.objects.new("gr", G[i % 2][0].data))
        o.scale = (r.uniform(.012, .028),) * 3
        a = r.uniform(0, 2 * PI)
        G.append((o, r.random(), Vector((.36 * math.cos(a), .72 * math.sin(a), r.uniform(.05, .35))), Vector([r.uniform(-.4, .4) for _ in range(3)])))
    gl = K.light("POINT", (.4, -.7, .5), 0, (1, .5, .1), .2)

    def anim(t, lt, u):
        tick(B, E, t)
        V.smoke_move(P, at, t, .17, 5, .36, 1.2, (-.10, -.05))
        Z5.snail_move(N, t, .1, (.2, .5), .3, lt - 1.2, proud=.8)
        M = N["root"].matrix_world
        k = 0
        for o, ph, d, w_ in G:
            q = (ph + t * .55) % 1
            e = q * q * (3 - 2 * q)
            a = at + Vector((0, 0, .5))
            b = M @ d
            o.location = a.lerp(b, e) + (w_ + Vector((0, 0, .35))) * math.sin(PI * e)
            o.rotation_euler = (t * 5 + ph * 9, t * 4, 0)
            o.hide_render = q > .985
        gl.data.energy = 3 * (1 + math.sin(t * 19))
        for p, row, a in N["plates"]:
            p.scale = (.028, .080, .060 * (1 + .25 * max(0, math.sin(t * 6 - a * 2 - row))))
        cam((lerp(-1.5, .6, ease(u)), lerp(-2.6, -2.9, u), lerp(.35, .9, u)), (lerp(.1, .35, u), 0, lerp(.45, .62, u)), 30, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_think(S, T):
    """The robot catches a drop on his claw and stares into it."""
    h, B, E = place(133, (0, -.5, 1.), .3)
    b = footless()
    b.location, b.rotation_euler = (0, -.55, .02), (0, 0, .15)
    d = K.empty("drop")
    K.prim("uv_sphere", "dw", K.pbr("dw", (.55, .85, .95), .02, coat=1., alpha=.35, emit=(.1, .5, .6), es=.25), d, scale=(.13,) * 3, segments=48, ring_count=32)
    r = random.Random(2)
    I = []
    for k in range(14):
        o = K.prim("ico_sphere", "di", K.pbr("di", (.9, .55, .16), .12, 1.) if k == 0 else bpy.data.materials["di"], d, subdivisions=1)
        o.scale = (r.uniform(.008, .018),) * 3
        I.append((o, r.uniform(0, 7), r.uniform(.03, .09)))

    def anim(t, lt, u):
        tick(B, E, t)
        k = ease(seg(lt, .0, .35))
        C.act(t, T.amp(t, "B"), look=(.55, .05), wide=.5, brow=.6, yaw=.30, tilt=.16 * ease(seg(lt, .5, .9)), arms=(.3, 1.75 * k), blink=lt - .55)
        bpy.context.view_layer.update()
        d.location = bpy.data.objects["b_hand.1"].matrix_world @ Vector((0, -.03, -.20)) + Vector((0, 0, .10 + .02 * math.sin(t * 5)))
        for o, ph, q in I:
            o.location = (q * math.cos(t * 2 + ph), q * math.sin(t * 1.7 + ph), q * math.sin(t * 2.3 + ph * 2))
        cam((lerp(1.0, .5, u), lerp(-2.4, -1.75, ease(u)), lerp(1.0, 1.2, u)), (lerp(.05, .16, u), -.6, 1.12), 33, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_quake(S, T):
    """The answer is on his lips when the whole city shakes."""
    B, W, z, E = dome(134)
    p = T.w(11, 3) - T.w(11) + .3

    def anim(t, lt, u):
        tick(B, E, t)
        k = seg(lt, p, p + .15)
        sh = k * math.sin(t * 43)
        V.walk(W, t, 0, .2 + .25 * k)
        W["body"].rotation_euler = (.06 * sh, .09 * k * math.sin(t * 29), 0)
        q = ease(seg(lt, .05, .35))
        hands(z, ((.17, -.42, 1.50, -1.3, .8), (-.30, -.16, .98, 1.3, 0)), UPG, k) if k else hands(z, HANG, ((.17, -.42, 1.50, -1.3, .8), (-.30, -.16, .98, 1.3, 0)), q)
        K.face(z, brows=lerp(.5, 1, k), lids=lerp(.1, .9, k), jaw=max(T.amp(t, "Z"), .5 * k), yaw=.08, pitch=-.03, blink=lt - .6)
        cam((lerp(.7, -.1, u) + .05 * sh, lerp(-2.6, -2.1, u), lerp(1.7, 2.0, u) + .04 * k * math.sin(t * 37)), (0, -.2, 2.0), 31, roll=lerp(.05, -.04, u) + .05 * k * math.sin(t * 21))
        return {}
    return anim


UPG = ((.46, -.40, 1.62, -1.2, 0), (-.46, -.40, 1.62, -1.2, 0))


def s_gone(S, T):
    """A slime track leaves the picture. Burghi's shoulder drops with a clink."""
    h, B, E = place(135, (0, -.4, .8), .3)
    b = footless()
    b.location, b.rotation_euler = (.35, -.45, .02), (0, 0, -.10)
    sl = K.pbr("sl", (.55, .85, .80), .05, coat=1., alpha=.6)
    pts = [(-.3 - .5 * k, -.5 + .35 * k + .12 * math.sin(k * 1.3), h(-.3 - .5 * k, -.5 + .35 * k) + .03) for k in range(9)]
    K.tube("trk", pts, .09, sl, None).scale = (1, 1, .35)
    N = Z5.snail()
    N["root"].scale = (.8,) * 3
    A = bpy.data.objects["b_arm.1"]
    p = T.w(12, 3) - T.w(12) + .2

    def anim(t, lt, u):
        tick(B, E, t)
        q = -2.6 - .9 * lt
        N["root"].location, N["root"].rotation_euler = (q, .95 + .3 * lt, h(q, .95) + .02), (0, 0, -1.2)
        Z5.snail_move(N, t, 1.6, (0, 0), .2)
        k = ease(seg(lt, p + .3, p + .5))
        C.act(t, T.amp(t, "B"), look=(lerp(-.9, .6, k), lerp(0, -.6, k)), wide=.5 + .4 * k, brow=-.8, yaw=lerp(-.55, .3, k), arms=(1.4 * (1 - k), .2), blink=lt - .7)
        A.location = (.27 + .05 * k, 0, .27 - .13 * k - .02 * k * math.sin(t * 9))
        A.rotation_euler = (.2 * k * math.sin(t * 5), -.35 * k, 0)
        cam((lerp(.9, 1.5, u), lerp(-3.4, -2.6, ease(u)), lerp(.55, .95, u)), (lerp(-.5, .28, ease(seg(u, .2, .8))), -.2, lerp(.65, .88, u)), 28, roll=lerp(-.08, .07, u))
        return {}
    return anim
