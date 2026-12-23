"""FILM 6, scene 4: the telegraph office of the city. Everything in it is charged, and somebody touches something.

Lines: 0 B this is a telegraph office? it looks like a party! | 1 Z don't touch anything!   (he touches something) | 2 B I touched... something | 3 Z a clerk, in Washington, touched the wire with his forehead | 4 B and what happened? |
5 Z the spark jumped from his head! | 6 B and did he die? | 7 Z no. he lived. and he told the story | 8 B and I lit up the room. for free! | 9 Z and in another office, flame came out of the machine! | 10 B a barbecue... that sends messages!
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import space3 as S3
    import villa as V
    import wire as W
    from f402_crowd import place
    from f601_key import ash, desk, flame, key, office, reel, sparks, tap
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(3, 3, "History.com"), (5, 5, "History.com"), (7, 7, "National Academies"), (9, 9, "National Academies")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_party)), dict(t0=w(1) - .3, f=live(s_dont)), dict(t0=T.we(1) + .25, f=live(s_touch)), dict(t0=w(2) - .25, f=live(s_something)), dict(t0=w(3) - .3, f=live(s_clerk)), dict(t0=w(4) - .3, f=live(s_ask)),
            dict(t0=w(5) - .3, f=live(s_jump)), dict(t0=w(6) - .3, f=live(s_dead)), dict(t0=w(7) - .3, f=live(s_told)), dict(t0=w(8) - .3, f=live(s_lamp)), dict(t0=w(9) - .3, f=live(s_flame)), dict(t0=w(10) - .3, f=live(s_grill))]


BLUE = (.30, .55, 1)


def counter(n=4, w=2.1, y=.55):
    """A long counter with a row of machines on it. Returns (desk, [lever joints], [spark points])."""
    D = desk((0, y, .82), w, .40)
    J, P = [], []
    for i in range(n):
        x = (i - (n - 1) / 2) * 2 * (w - .3) / max(1, n - 1)
        E, KA = key(D)
        E.location, E.rotation_euler.z = (x, -.05, 0), .15 * math.sin(i * 3)
        J.append(KA)
        P.append(Vector((x, y - .20, .95)))
    return D, J, P


def s_party(S, T):
    """The door opens: levers dance, sparks jump from machine to machine, three clerks run in circles after paper."""
    A = office(1., 1.2)
    D, J, P = counter(5)
    fl = K.pbr("flw", (.20, .08, .04), .5, coat=.3, bump=.5, bscale=6)
    K.prim("cube", "fl", fl, None, loc=(0, 0, -.03), scale=(5, 4, .03), size=2)
    bo = W.bolts(5, BLUE, 6.)
    f = sparks(30, .008)
    F1, F2 = W.Folk("clerk1", (-.95, -.25, 0), .5), W.Folk("clerk2", (1.15, -.15, 0), -.5)
    r = random.Random(3)
    pp = K.pbr("oph", (.90, .82, .62), .85, sss=.2)
    SH = [(K.prim("cube", "pg", pp, None, scale=(.09, .002, .12), size=2), r.uniform(-1.9, 1.9), r.uniform(-.7, 1.2), r.random()) for _ in range(26)]
    L = K.light("POINT", (0, .1, 1.3), 0, BLUE, .1)
    b = W.burghi()

    def anim(t, lt, u):
        A.move(t)
        for i, k in enumerate(J):
            k.rotation_euler.x = .085 * (math.sin(lt * 24 + i * 2) > 0)
        q = int(lt * 5)
        for k in range(5):
            i = (q + k * 2) % 4
            bo(k, P[i], P[i + 1] + Vector((0, 0, .02)), t, (int(lt * 12) + k) % 3 != 0, .22)
        f(lt, P[q % 5], True, .30)
        L.data.energy = 10 + 8 * math.sin(lt * 41)
        for o, x, y, p in SH:
            g = (lt * .35 + p) % 1
            o.location = (x + .2 * math.sin(lt * 2 + p * 9), y, 2.6 - 2.5 * g)
            o.rotation_euler = (lt * 2 + p * 9, lt * 3 * (p - .5), p * 7)
        s = math.sin(lt * 10)
        F1.R.location = (-1.05 + .25 * math.sin(lt * 2.2), -.35, .05 * abs(s))
        F1.pose(t, look=(.5, .9), wide=.9, brow=-.7, a=(.38, -.25, 1.35 + .10 * s), b=(-.38, -.25, 1.35 - .10 * s), nod=-.15, blink=9)
        F2.R.location = (1.15 + .20 * math.sin(lt * 2.7 + 1), -.25, .05 * abs(math.cos(lt * 10)))
        F2.pose(t, look=(-.6, .8), wide=.9, brow=-.7, a=(.38, -.25, 1.30 - .10 * s), b=(-.38, -.25, 1.30 + .10 * s), nod=-.15, blink=9)
        place(b, lerp(-.3, .05, ease(seg(lt, 0, .8))), lerp(-1.7, -.85, ease(seg(lt, 0, .8))), .02 * abs(math.sin(lt * 8)), PI + .55 - .75 * ease(seg(lt, .8, 1.3)) * 4.1 / 1.0 * .95)
        C.act(t, T.amp(t, "B"), look=(.2, .2), wide=.8, brow=.8, tilt=.10 * math.sin(lt * 5), arms=(2.3 + .3 * math.sin(lt * 9), 2.3 - .3 * math.sin(lt * 9)), blink=lt - 1.6)
        cam((lerp(-1.8, .5, ease(u)), lerp(-3.9, -3.3, u), lerp(1.9, 1.35, u)), (0, 0, lerp(1.0, 1.12, u)), 25, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_dont(S, T):
    """Ziad holds the robot back with one arm. All around them the brass hums."""
    A = office(1.1, 1.)
    D, J, P = counter(4, 1.9, .95)
    bo = W.bolts(3, BLUE, 6.)
    L = K.light("POINT", (0, .5, 1.3), 0, BLUE, .1)
    z, b = W.ziad((.35, .05, 0), -.30), W.burghi()

    def anim(t, lt, u):
        A.move(t)
        for i, k in enumerate(J):
            k.rotation_euler.x = .085 * (math.sin(lt * 24 + i * 2) > 0)
        for k in range(3):
            bo(k, P[k], P[k + 1], t, (int(lt * 12) + k) % 3 != 0, .22)
        L.data.energy = 8 + 6 * math.sin(lt * 41)
        hands(z, HANG, ((.38, -.42, 1.34, -.6, .9), (-.44, -.42, 1.22, .5, 1.)), ease(seg(lt, .05, .3)))
        K.face(z, brows=.9, lids=-.0, jaw=T.amp(t, "Z"), yaw=-.35, pitch=.10, lean=.05, blink=lt - .9)
        S3.wear(z)
        place(b, -.58, -.25, 0, .35)
        C.act(t, 0, look=(lerp(.6, -.9, ease(seg(lt, .5, .7))), .1), wide=.5, brow=.2, arms=(.5, .6 + 1.0 * ease(seg(lt, .8, 1.3))), blink=lt - .4)
        cam((lerp(1.2, -.3, ease(u)), lerp(-2.1, -2.6, u), lerp(1.5, 1.28, u)), (-.08, 0, lerp(1.25, 1.18, u)), 27, roll=lerp(.09, -.05, u))
        return {}
    return anim


def screws(n=26, par=None):
    """The screws of his head. f(t, k): k = 0 sleeping, 1 standing straight up."""
    st = K.pbr("scw", (.70, .73, .78), .2, 1.)
    r = random.Random(7)
    O = []
    for i in range(n):
        a, e = 2 * PI * i * .618, .35 + 1.0 * (i / n)
        d = Vector((math.cos(a) * math.cos(e), .8 * math.sin(a) * math.cos(e), math.sin(e)))
        E = K.empty("sc", (0, 0, 0), par)
        K.prim("cylinder", "s0", st, E, loc=(0, 0, .055), radius=.009, depth=.11, vertices=14)
        for k in range(5):
            K.prim("torus", "s1", st, E, loc=(0, 0, .02 + .016 * k), rot=(.12, 0, 0), major_radius=.010, minor_radius=.003, major_segments=16, minor_segments=6)
        K.prim("cylinder", "s2", st, E, loc=(0, 0, .115), radius=.024, depth=.014, vertices=24)
        K.prim("cube", "s3", K.pbr("5k", (.01, .01, .02), .04, coat=1.), E, loc=(0, 0, .123), rot=(0, 0, r.uniform(0, 3)), scale=(.019, .003, .002), size=2)
        O.append((E, d, r.random()))

    def f(t, k):
        for E, d, p in O:
            u_ = d.lerp(Vector((0, 0, 1)), .35 * k).normalized()
            E.location = d * (.24 + .13 * k) + Vector((0, 0, .12 + .06 * k))
            E.rotation_euler = u_.to_track_quat("Z", "X").to_euler()
            E.rotation_euler.x += .10 * k * math.sin(t * 50 + p * 9)
            E.scale = (max(.001, k),) * 3
    return f


def s_touch(S, T):
    """One orange claw, one brass knob, one centimetre. Then no centimetre."""
    K.world((.012, .010, .028), 1)
    A = office(.6, .8, (0, 0, .95))
    D = desk((.42, .15, .82), .72, .5)
    E, KA = key(D)
    E.scale, E.location = (1.7,) * 3, (-.30, 0, 0)
    b = W.burghi()
    bo = W.bolts(7, BLUE, 8., .006)
    f = sparks(30, .008, BLUE)
    L = K.light("POINT", (0, -.3, 1.2), 0, BLUE, .06)
    SC = screws(24, bpy.data.objects["b_head"])
    hit = .85

    def anim(t, lt, u):
        A.move(t)
        on = lt > hit
        k = ease(seg(lt, .0, hit))
        s = math.sin(lt * 60) * on
        place(b, lerp(-.86, -.70, k) + .012 * s, -.05, .26, .55)
        C.act(t, 0, look=(.85, -.75) if not on else (.4 * s, .3), wide=.4 if not on else 1, brow=.2 if not on else -1, nod=.16 if not on else -.1, arms=(lerp(.7, 1.45, k),) * 2, shake=on * 1., blink=9)
        bpy.context.view_layer.update()
        c = min((bpy.data.objects[n].matrix_world.translation for n in ("b_hand.1", "b_hand.-1") if n in bpy.data.objects), key=lambda v: (v - Vector((.1, -.1, 1.0))).length)
        kn = Vector((.12, -.12, 1.02))
        for i in range(7):
            bo(i, kn, c + Vector((0, 0, .02)) if i < 4 else c + Vector((.25 * math.cos(i * 2 + int(lt * 12)), -.1, .25 * math.sin(i * 2 + int(lt * 12)))), t, on or (lt > hit - .35 and i == 0 and int(lt * 24) % 3 == 0), .30)
        f(lt, c, on, .45)
        SC(t, ease(seg(lt, hit, hit + .15)))
        L.location, L.data.energy = c + Vector((0, -.2, .05)), (40 + 30 * math.sin(lt * 70)) * on + .5
        KA.rotation_euler.x = .085 * (s > 0)
        j = .02 * s
        cam((lerp(.95, .35, ease(u)) + j, lerp(-1.35, -2.2, ease(seg(lt, hit, hit + .5))), lerp(1.15, 1.35, u) + j), (lerp(-.05, -.25, ease(u)), 0, lerp(1.02, 1.15, ease(u))), 28, roll=lerp(.06, -.10, u) + j)
        return {}
    return anim


def s_something(S, T):
    """He tells it very slowly. He is a hedgehog of screws, and they hum."""
    A = office(1.1, 1.)
    b = W.burghi()
    place(b, 0, .1, 0, 0)
    SC = screws(26, bpy.data.objects["b_head"])
    bo = W.bolts(4, BLUE, 6., .005)
    L = K.light("POINT", (0, -.4, 1.9), 5, BLUE, .1)

    def anim(t, lt, u):
        A.move(t)
        SC(t, 1)
        C.act(t, T.amp(t, "B"), look=(0, 0) if lt < 1.0 else (.8, .1), wide=.9, brow=-.3, tilt=.03 * math.sin(lt * 2), arms=(.45, .45), blink=lt - .4)
        for k in range(4):
            a = k * 1.7 + int(lt * 7) * 2.1
            bo(k, (.22 * math.cos(a), -.05, 1.78 + .12 * math.sin(a)), (.30 * math.cos(a + .9), -.05, 1.80 + .14 * math.sin(a + .9)), t, int(lt * 12 + k) % 4 == 0, .3)
        L.data.energy = 3 + 3 * math.sin(lt * 37)
        cam((lerp(-.6, .4, ease(u)), lerp(-1.55, -2.0, u), lerp(1.25, 1.42, u)), (0, 0, lerp(1.42, 1.40, u)), 28, roll=lerp(-.06, .08, u))
        return {}
    return anim


def wirebar(x0=-2.4, x1=2.4, y=.0, z=1.32):
    """A copper wire that crosses the room on two glass bells."""
    cu, gl = K.pbr("cwr3", (.95, .38, .12), .25, 1.), K.pbr("jgb", (.05, .55, .45), .1, coat=1., emit=(.02, .5, .4), es=.15)
    K.tube("wb", [(lerp(x0, x1, i / 12), y, z - .06 * (1 - (2 * i / 12 - 1) ** 2)) for i in range(13)], .011, cu)
    for x in (x0 * .55, x1 * .55):
        V.lathe("wg", [(.0, .10), (.04, .09), (.055, .04), (.05, -.01), (.07, -.04), (0, -.05)], gl, None, n=36).location = (x, y, z - .045)


def s_clerk(S, T):
    """Washington. The clerk is tired; he leans over the desk, and his forehead comes nearer to the wire."""
    A = office(1., .8)
    D = desk((0, .15, .78), 1.4, .40)
    E, KA = key(D)
    E.location.x = -.45
    wirebar(y=-.02, z=1.24)
    F = W.Folk("clerk1", (.0, .62, 0), 0, 1.05)
    rl = reel(D, (.62, .05, .16))
    cp = V.lathe("cu", [(0, 0), (.055, 0), (.065, .09), (.055, .09), (.045, .01)], K.pbr("tin", (.55, .75, .85), .25, .6, coat=.5), D, n=36)
    cp.location = (.32, -.18, 0)
    p = max(.8, T.we(3) - T.w(3) - .35)

    def anim(t, lt, u):
        A.move(t)
        KA.rotation_euler.x = .085 * tap(lt)
        rl.rotation_euler.x = -lt * 3
        k = ease(seg(lt, .4, p))
        nd = .03 * math.sin(lt * 5) * (1 - k)
        F.pose(t, look=(-.3, -.8), wide=lerp(.1, 0, k), brow=.1, nod=.05 + .20 * k + nd, lean=.05 + .24 * k, tilt=.06 * math.sin(lt * 2), a=(.34, -.42, .86), b=(-.36, -.46, .92 + .03 * tap(lt)), blink=.06 if .5 < lt < .8 or lt > p - .5 else 9)
        cam((lerp(1.5, .55, ease(u)), lerp(-2.1, -1.5, ease(u)), lerp(1.65, 1.38, u)), (lerp(.1, .03, u), .25, lerp(1.10, 1.22, u)), 28, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_ask(S, T):
    """Burghi chews popcorn made of screws."""
    A = office(1.1, 1.)
    b = W.burghi()
    place(b, 0, .1, 0, 0)
    SC = screws(14, bpy.data.objects["b_head"])
    BX = K.empty("bx")
    rd, wh, st = K.pbr("trr", (.70, .03, .03), .35, coat=.6), K.pbr("whs", (.95, .92, .85), .4), K.pbr("scw", (.70, .73, .78), .2, 1.)
    for i in range(12):
        a = 2 * PI * i / 12
        K.prim("cube", "x0", rd if i % 2 else wh, BX, loc=(.105 * math.cos(a), .105 * math.sin(a), 0), rot=(0, .10, a), scale=(.006, .031, .13), size=2)
    r = random.Random(2)
    for i in range(30):
        K.prim("cylinder", "x1", st, BX, loc=(r.uniform(-.08, .08), r.uniform(-.08, .08), .12 + r.uniform(0, .05)), rot=(r.uniform(-1.4, 1.4), r.uniform(-1.4, 1.4), 0), radius=.020, depth=.014, vertices=6)
    FL = [K.prim("cylinder", "x2", st, None, radius=.020, depth=.014, vertices=6) for _ in range(4)]

    def anim(t, lt, u):
        A.move(t)
        SC(t, 1 - .8 * ease(u))
        C.act(t, T.amp(t, "B"), look=(.5, .1), wide=.8, brow=.5, nod=.03, tilt=.08, arms=(1.1, 1.1), blink=lt - .8)
        BX.location, BX.rotation_euler = (.05, -.52, 1.02), (.1, .1 * math.sin(lt * 4), 0)
        for i, o in enumerate(FL):
            q = (lt * 1.6 + i / 4) % 1
            o.location = (.05 - .05 * q + .03 * math.sin(i * 3), lerp(-.52, -.32, q), 1.15 + .22 * q + .30 * math.sin(PI * q))
            o.rotation_euler = (q * 9, q * 7 + i, 0)
        cam((lerp(.8, -.35, ease(u)), lerp(-1.7, -2.1, u), lerp(1.2, 1.36, u)), (0, 0, lerp(1.28, 1.30, u)), 27, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_jump(S, T):
    """The arc. From the wire to the forehead, and out of the hair. His eyeshade flies to the ceiling."""
    A = office(.7, .8)
    D = desk((0, .15, .78), 1.4, .40)
    wirebar(y=-.02, z=1.24)
    F = W.Folk("clerk1", (0, .60, 0), 0, 1.05)
    ha = K.pbr("fhclerk1", (.55, .20, .05), .6)
    HS = K.empty("hs", (0, .03, .34), F.H)
    for i in range(34):                                                                # every hair for itself
        a, e = i * 2.4, .25 + 1.25 * i / 34
        d = Vector((math.cos(a) * math.cos(e), .8 * math.sin(a) * math.cos(e), math.sin(e)))
        K.tube("hh", [d * .15, d * .27 + Vector((0, 0, .02)), d * .40 + Vector((0, 0, .05))], .018, ha, HS, taper=(1, .7, .1))
    VS = [o for o in F.H.children if o.name.startswith("vs")]
    v0 = [o.location.copy() for o in VS]
    bo = W.bolts(9, BLUE, 9., .009)
    f = sparks(44, .010, BLUE)
    L = K.light("POINT", (0, -.35, 1.5), 0, BLUE, .08)
    p = .55

    def anim(t, lt, u):
        A.move(t)
        on = p < lt < p + 1.5
        s = math.sin(lt * 66) * on
        k = ease(seg(lt, p, p + .12))
        F.R.location.x = .012 * s
        F.pose(t, look=(0, 0) if on else (.5 * math.sin(lt * 7), .1), wide=1, brow=-1, nod=lerp(.28, -.10, k), lean=lerp(.28, -.04, k), a=(.46, -.15, 1.12 + .03 * s), b=(-.46, -.15, 1.12 - .03 * s), talk=k, blink=9)
        HS.scale = (max(.001, k),) * 3
        for o, q in zip(VS, v0):
            o.location = q + Vector((0, 0, 1.4 * seg(lt, p, p + .4)))
            o.rotation_euler.y = 9 * max(0, lt - p)
        bpy.context.view_layer.update()
        fo, tp = F.H.matrix_world @ Vector((0, -.22, .40)), F.H.matrix_world @ Vector((0, 0, .50))
        for i in range(9):
            if i < 4:
                bo(i, (-.33 + .22 * i, -.02, 1.18), fo, t, on or (lt > p - .25 and i == 0), .25)
            else:
                a = i * 1.3 + int(lt * 12) * .9
                bo(i, tp, tp + Vector((.65 * math.cos(a), -.05, .25 + .35 * abs(math.sin(a)))), t, on, .22)
        f(lt, tp, on, .75)
        L.data.energy = (60 + 40 * s) * on + .5
        j = .018 * s
        cam((lerp(-.9, .3, ease(u)) + j, lerp(-1.7, -2.3, ease(u)), lerp(1.15, 1.35, u) + j), (0, .2, lerp(1.25, 1.42, u)), 28, roll=lerp(-.10, .09, u) + j)
        return {}
    return anim


def s_dead(S, T):
    """A pair of shoes stands up from behind the counter. Burghi takes off his cap."""
    A = office(1.1, .9)
    D = desk((.45, .15, .78), 1.0, .40)
    F = W.Folk("clerk1", (.50, .72, .72), 0, 1.)
    for o in F.H.children_recursive:                                                     # only the shoes are left of him
        o.hide_render = True
    b = W.burghi()
    f = ash(26, 4)
    CP = W.cap(None)
    CP.scale = (.8,) * 3
    for o in list(bpy.data.objects["b_head"].children_recursive):
        if o.name.split(".")[0] in ("c0", "c1", "c2", "c3") and o.type == "MESH":
            o.hide_render = True

    def anim(t, lt, u):
        A.move(t)
        f(t)
        F.R.location = (.42, .85, 1.42)
        F.R.rotation_euler = (PI + .10 + .02 * math.sin(lt * 20) * (lt < .4), 0, 0)
        F.pose(t, look=(0, 0), blink=.06, a=None, b=None)
        place(b, -.70, -.05, 0, .55)
        C.act(t, T.amp(t, "B"), look=(.7, -.2), wide=.5, brow=-.9, nod=.10, tilt=-.10, arms=(.9, .9), blink=lt - .8)
        CP.location, CP.rotation_euler = (-.42, -.42, .98), (.25, .1, .4)
        cam((lerp(-1.3, .15, ease(u)), lerp(-2.1, -2.6, u), lerp(1.0, 1.35, u)), (-.10, .1, lerp(1.0, 1.08, u)), 27, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_told(S, T):
    """The same evening: he sits in the middle, hair on end, and tells it for the ninth time, with hands."""
    A = office(1.4, .9)
    fl = K.pbr("flw", (.20, .08, .04), .5, coat=.3, bump=.5, bscale=6)
    K.prim("cube", "fl", fl, None, loc=(0, 0, -.03), scale=(5, 4, .03), size=2)
    F = W.Folk("clerk1", (0, .75, .30), 0, 1.)
    K.prim("cube", "bx", K.pbr("bxw", (.45, .24, .10), .7, bump=.5, bscale=7), None, loc=(0, .80, .14), scale=(.55, .38, .15), bevel=.02, size=2)
    ha = K.pbr("fhclerk1", (.55, .20, .05), .6)
    for i in range(34):
        a, e = i * 2.4, .25 + 1.25 * i / 34
        d = Vector((math.cos(a) * math.cos(e), .8 * math.sin(a) * math.cos(e), math.sin(e)))
        K.tube("hh", [d * .15 + Vector((0, .03, .34)), d * .27 + Vector((0, .03, .36)), d * .38 + Vector((0, .03, .37))], .018, ha, F.H, taper=(1, .7, .1))
    P = [(W.Folk(k, (x, y, 0), PI - x * .35), i) for i, (k, x, y) in enumerate((("miner", -1.25, -.10), ("lady", -.62, -.55), ("miner2", .70, -.55), ("clerk2", 1.35, -.05)))]
    bo = W.bolts(2, BLUE, 6., .006)

    def anim(t, lt, u):
        A.move(t)
        s = math.sin(lt * 7)
        big = ease(seg(math.sin(lt * 3.5), .0, .7))
        ha_, hb = (.30 + .22 * big, -.30, 1.02 + .20 * big), (-.30 - .22 * big, -.30, 1.02 + .20 * big)
        F.pose(t, look=(.6 * math.sin(lt * 2), 0), wide=.5 + .5 * big, brow=.6, tilt=.08 * s, a=ha_, b=hb, talk=.5 + .5 * math.sin(lt * 15), blink=lt - .9)
        M = F.B.matrix_world
        for k in range(2):
            bo(k, M @ Vector(ha_), M @ Vector(hb), t, big > .8 and (int(lt * 12) + k) % 2 == 0, .16)
        for f, i in P:
            j = abs(math.sin(lt * 7 + i)) * big
            f.R.location.z = .05 * j
            f.pose(t, look=(0, .5), wide=.8, brow=-.4, nod=-.12, a=(.24, -.36, 1.0 + .25 * big), b=(-.24, -.36, 1.0 + .25 * big), blink=lt - .7 - .2 * i)
        cam((lerp(-2.2, 1.5, ease(u)), lerp(-3.1, -3.3, u), lerp(2.0, 1.6, u)), (0, .3, lerp(1.0, 1.10, u)), 26, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_lamp(S, T):
    """The room goes dark. In each claw a lamp, on his cap a lamp, and the inventor's smile twenty years too early."""
    A = office(.12, .5)
    b = W.burghi()
    place(b, 0, .1, 0, 0)
    SC = screws(18, bpy.data.objects["b_head"])
    gl, go = K.pbr("blb", (1, .85, .5), .1, emit=(1, .62, .20), es=5.), K.pbr("gol", (1, .66, .22), .22, 1.)
    B = []
    for i in range(3):
        E = K.empty("lb")
        V.lathe("l0", [(.04, .0), (.05, .03), (.095, .11), (.10, .16), (.07, .23), (0, .25)], gl, E, n=40)
        for k in range(4):
            K.prim("torus", "l1", go, E, loc=(0, 0, -.012 - .016 * k), major_radius=.036, minor_radius=.009, major_segments=30)
        B.append((E, K.light("POINT", (0, 0, 0), 0, (1, .68, .32), .1)))
    K.light("AREA", (-1.8, -2.2, 2.0), 22, (.4, .55, 1), 1.2, (0, 0, 1.2))
    on = .55

    def anim(t, lt, u):
        A.move(t)
        SC(t, .6)
        k = seg(lt, on, on + .06) * (1 if lt > on + .3 else (math.sin(lt * 70) > 0))
        gl.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .05 + 3.2 * k
        C.act(t, T.amp(t, "B"), look=(0, .1), wide=.5, brow=.9 * k, tilt=.08 * math.sin(lt * 3), arms=(2.0, 2.0), blink=lt - 1.3)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_head"].matrix_world
        ps = [bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((0, -.02, .10)), bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((0, -.02, .10)), h @ Vector((0, 0, .62))]
        for (E, l), p in zip(B, ps):
            E.location = p
            l.location, l.data.energy = p + Vector((0, -.16, .12)), 16 * k
        cam((lerp(-.9, .5, ease(u)), lerp(-1.8, -2.6, ease(u)), lerp(1.1, 1.35, u)), (0, 0, lerp(1.32, 1.38, u)), 28, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_flame(S, T):
    """A clerk presses the lever and the machine answers like a dragon. He looks for his eyebrows."""
    A = office(.8, 1.2)
    D = desk((0, .0, .80), 1.3, .42)
    E, KA = key(D)
    E.scale, E.location = (1.5,) * 3, (-.25, 0, 0)
    F = W.Folk("clerk2", (.10, .68, 0), -.1, 1.06)
    FL = [flame(None) for _ in range(9)]
    for q, c in ((0, .9), (1, 1.3)):
        bpy.data.materials['flm%d' % q].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = c
    f = sparks(40, .010)
    L = K.light("POINT", (-.25, -.2, 1.4), 0, (1, .42, .10), .10)
    g = ash(30, 6)
    p = T.w(9, 1) - T.w(9) + .35

    def anim(t, lt, u):
        A.move(t)
        g(t)
        k = ease(seg(lt, p, p + .15))
        KA.rotation_euler.x = .085 * (1 if lt > p else tap(lt))
        for i, o in enumerate(FL):
            q = (lt * 2.1 + i / 9) % 1
            o.location = (-.25 + .16 * q * math.sin(i * 2.4 + lt * 3), -.12 + .05 * math.cos(i * 2.4), .92 + .62 * q)
            s = k * (1.7 * (1 - q) ** .6 + .3)
            o.scale = (max(.001, s) * (1 + .15 * math.sin(lt * 31 + i)),) * 2 + (max(.001, 1.3 * s),)
        f(lt, (-.25, -.1, 1.2), k > .5, .6)
        L.data.energy = 60 * k * (.85 + .15 * math.sin(lt * 43)) + .3
        F.pose(t, look=(-.6, -.3), wide=lerp(.1, 1, k), brow=lerp(.1, -1, k), lean=lerp(.10, -.22, k), nod=lerp(.12, -.12, k), a=(.42, -.30, lerp(.95, 1.20, k)), b=(lerp(-.30, -.46, k), lerp(-.42, -.20, k), lerp(.95, 1.25, k)), talk=k, blink=lt - .4)
        cam((lerp(1.2, -.5, ease(u)), lerp(-1.9, -2.7, ease(u)), lerp(1.0, 1.35, u)), (0, .1, lerp(1.10, 1.25, u)), 27, roll=lerp(.10, -.08, u))
        return {}
    return anim


def s_grill(S, T):
    """Apron, tongs, sausages over the telegraph. Each lands with a dot or a dash."""
    A = office(1., 1.1)
    D = desk((.15, -.15, .80), .9, .38)
    E, KA = key(D)
    E.scale = (1.35,) * 3
    FL = [flame(D) for _ in range(6)]
    for i, o in enumerate(FL):
        o.location = (-.45 + .18 * i, -.02 + .08 * (i % 2), 0)
    st = K.pbr("rls", (.55, .56, .60), .25, 1.)
    for i in range(13):
        K.prim("cylinder", "gr", st, D, loc=(-.48 + .08 * i, 0, .30), rot=(PI / 2, 0, 0), radius=.007, depth=.52, vertices=12)
    for q in (-1, 1):
        K.prim("cylinder", "gr", st, D, loc=(0, q * .26, .30), rot=(0, PI / 2, 0), radius=.010, depth=1.02, vertices=12)
        for x in (-.5, .5):
            K.prim("cylinder", "gr", st, D, loc=(x, q * .26, .15), radius=.010, depth=.30, vertices=12)
    sm = K.pbr("ssg", (.48, .10, .035), .3, coat=.8, bump=.3, bscale=16)
    SS = []
    for i in range(5):                                                                 # dash, dot, dash, dot, dot
        l = .10 if i % 2 == 0 else .035
        o = K.tube("ss", [(0, -l, 0), (.012, 0, .008), (0, l, 0)], .036, sm, None, taper=(.8, 1, .8))
        SS.append((o, -.23 + .19 * i, i))
    b = W.burghi()
    ap = K.pbr("apr2", (.92, .90, .84), .8, sss=.2)
    H = K.empty("ht", (0, .0, .50), bpy.data.objects["b_head"])
    V.lathe("h0", [(.19, 0), (.19, .14), (.27, .22), (.28, .32), (.16, .38), (0, .39)], ap, H, n=60, wave=.05)
    L = K.light("POINT", (.15, -.4, 1.15), 12, (1, .42, .10), .1)

    def anim(t, lt, u):
        A.move(t)
        KA.rotation_euler.x = .085 * tap(lt)
        for i, o in enumerate(FL):
            o.scale = (1.0 + .2 * math.sin(lt * 31 + i),) * 2 + (.85 + .25 * math.sin(lt * 37 + 2 * i),)
        L.data.energy = 10 + 3 * math.sin(lt * 43)
        for o, x, i in SS:
            q = (lt * 1.1 - .17 * i) % 1.6
            h = math.sin(PI * min(1, q / .6)) if q < .6 else 0
            o.location = (.15 + x, -.15, 1.13 + .42 * h)
            o.rotation_euler = (2 * PI * min(1, q / .6), .2, .15)
        place(b, .10, .52, .06, 0)
        C.act(t, T.amp(t, "B"), look=(.3 * math.sin(lt * 4), -.3 + .5 * math.sin(lt * 7)), wide=.5, brow=.9, tilt=.08 * math.sin(lt * 5), arms=(1.5, 1.2 + .5 * math.sin(lt * 7)), blink=lt - 1.0)
        cam((lerp(-1.3, .5, ease(u)), lerp(-2.2, -2.6, u), lerp(1.75, 1.45, u)), (.10, .1, lerp(1.20, 1.36, u)), 28, roll=lerp(-.10, .07, u))
        return {}
    return anim
