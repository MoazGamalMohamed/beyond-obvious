"""FILM 4 «محكمة الديناصورات», scene 1: the giant eye at the window of the van belongs to a king. He coos.

Lines: 0 B Ziad, we have a guest | 1 Z don't move | 2 B why does he look at me like that | 3 Z a T. rex, king of the dinosaurs | 4 B and what does the king eat | 5 Z everything | 6 B does he eat screws |
7 Z we'll know now. scream! | (both scream, he coos) 8 B what is this sound? where is the roar | 9 Z scientists say: maybe he cooed | 10 B like a pigeon | 11 Z a pigeon that weighs six tonnes | 12 B he gives us a paper |
13 Z a court paper | 14 B and the charge | 15 Z killing the dinosaurs. all of them | 16 B but the judge is a dinosaur | 17 Z he does not know yet. don't tell him
"""
import math
import random

try:
    import bpy
    import numpy as np
    import cast as C
    import court as Q
    import kit as K
    import space3 as S3
    from f301_drop import WHEEL, drive
    from f315_bill import big_eye
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_scream",)
SOURCES = [(9, 9, "UT Austin (2016)"), (11, 11, "AMNH")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_eye)), dict(t0=w(1) - .25, f=live(s_still)), dict(t0=w(2) - .3, f=live(s_stare)), dict(t0=w(3) - .3, f=live(s_king)), dict(t0=w(4) - .3, f=live(s_menu)),
            dict(t0=w(6) - .3, f=live(s_screw)), dict(t0=w(7) - .25, f=live(s_scream)), dict(t0=T.we(7) + .75, f=live(s_coo)), dict(t0=w(8) - .3, f=live(s_what)), dict(t0=w(9) - .3, f=live(s_dove)),
            dict(t0=w(11) - .3, f=live(s_six)), dict(t0=w(12) - .3, f=live(s_paper)), dict(t0=w(13) - .3, f=live(s_summons)), dict(t0=w(15) - .3, f=live(s_all)), dict(t0=w(16) - .3, f=live(s_wig)),
            dict(t0=w(17) - .3, f=live(s_whisper))]


def mix(a, b, u):
    return tuple(lerp(p, q, u) for p, q in zip(a, b))


def hide(*names, side=0):
    for o in bpy.data.objects:
        if o.name.split(".")[0] in names and (not side or o.location.x * side > 0):
            o.hide_render = True


def night_cab(zy=.1, by=-.2):
    K.world((.10, .02, .09), 1)
    c, z, b = drive(zy, by)
    K.light("AREA", (-1.45, .15, 1.5), 26, (1, .45, .62), .6, (.3, 0, 1.2))           # the evening comes in at the window
    return c, z, b


def teal():
    """The skin round the window takes the colours of the judge."""
    m = bpy.data.materials["rxw"]
    for n in m.node_tree.nodes:
        if n.type == "VALTORGB":
            n.color_ramp.elements[0].color, n.color_ramp.elements[1].color = (.02, .30, .24, 1), (.01, .13, .17, 1)


def lens():
    """An eye as big as the picture: threads of gold round a slit. Returns move(open 0..1, slit, x, z)."""
    m = K.pbr("lnl", (.02, .26, .22), .45, coat=.35, bump=.6, bscale=34, kind="voronoi", col2=(.0, .12, .14), cscale=5)
    K.prim("uv_sphere", "gl", K.pbr("lnw", (.95, .50, .06), .06, coat=1., col2=(.60, .14, .02), cscale=5., emit=(1, .25, .0), es=.15), None, segments=96, ring_count=64)
    ir = K.empty("iris")
    r = random.Random(2)
    K.prim("uv_sphere", "i0", K.pbr("lni", (1, .42, .02), .10, coat=1., emit=(1, .30, .0), es=.5), ir, loc=(0, -.62, 0), scale=(.50, .42, .50), segments=80, ring_count=50)
    gm = [K.pbr("lng%d" % i, c, .2, .2, emit=c, es=.5) for i, c in enumerate(((1, .75, .15), (.85, .16, .02), (1, .55, .05)))]
    for k in range(110):
        a = 2 * PI * k / 110 + r.uniform(-.02, .02)
        p = [(q * math.cos(a + .06 * math.sin(k)), -.62 - .42 * math.sqrt(max(0, 1 - (q / .50) ** 2)) - .004, q * math.sin(a)) for q in (.13, .26, .40, .47)]
        K.tube("i1", p, .0075, gm[k % 3], ir, taper=(1.3, .8, 1., .3))
    pu = K.prim("uv_sphere", "pu", K.pbr("lnk", (.004, .004, .006), .02, coat=1.), ir, loc=(0, -.66, 0), scale=(.16, .42, .30), segments=60, ring_count=40)
    L = []
    for s in (1, -1):
        E = K.empty("ll")
        o = K.prim("uv_sphere", "l0", m, E, scale=(1.13, 1.17, 1.13), segments=96, ring_count=64)
        K.keep(o, lambda c, s=s: c.z * s > .0)
        L.append((E, s))

    def move(op, slit=1., x=0., z=0.):
        ir.rotation_euler = (z * .35, 0, x * .35)
        ir.scale = (1.25, 1.03, 1.25)
        pu.scale.x = .16 * slit
        for E, s in L:
            E.rotation_euler = (-s * .98 * op + (.10 if s > 0 else -.02), 0, 0)
    return move


def s_eye(S, T):
    """Blackness with scales. It opens: gold. On the gold, a small yellow van."""
    K.world((.10, .015, .06), .8)
    M = lens()
    K.light("AREA", (-2.5, -3.5, 3), 260, (1, .62, .40), 1.2, (0, -.6, 0))
    K.light("AREA", (3.5, -2.0, 1), 160, (.75, .25, 1.), 1.5, (0, -.6, 0))
    K.light("AREA", (0, -4, -2.5), 60, (.2, .9, .8), 2, (0, -.6, 0))
    v = S3.van()
    for o in v["lamps"]:
        o.data.energy = 0

    def anim(t, lt, u):
        q = ease(seg(lt, .12, .55))
        b = 1 - math.exp(-((lt - T.we(0) - .15) / .075) ** 2)
        M(q * b, lerp(1.5, .62, ease(seg(lt, .5, 1.1))), .5 * ease(seg(u, .35, .5)) - .7 * ease(seg(u, .62, .75)), .05 * math.sin(lt * 2))
        v["root"].location = (.27, -1.095, .16)
        v["root"].rotation_euler = (-.2, 0, .5 + .2 * math.sin(lt * 1.5))
        v["root"].scale = (.045 * q * b + 1e-4,) * 3
        S3.van_move(v, t, thrust=.2)
        cam((lerp(.75, -.35, ease(u)), lerp(-2.35, -2.75, u), lerp(-.10, .12, u)), (0, -.5, 0), 34, roll=lerp(.16, -.05, u))
        return {}
    return anim


def s_still(S, T):
    """Two people who are furniture now. Only the eyes move."""
    c, z, b = night_cab(.25, -.35)
    WE = big_eye(-1)
    teal()

    def anim(t, lt, u):
        hands(z, WHEEL)
        K.face(z, brows=.9, lids=.7, jaw=.35 * T.amp(t, "Z"), yaw=-.35 + .04 * math.sin(lt * 9), pitch=-.02, blink=9)
        S3.wear(z)
        C.act(t, 0, look=(-1, .1), wide=.9, brow=-.8, yaw=.15, arms=(.5, .5), shake=.7, blink=9)
        WE(lt, 0, lt - .65)
        cam((lerp(.1, .30, ease(u)), lerp(-2.6, -2.15, u), lerp(1.30, 1.40, u)), (-.18, .1, 1.32), 26, roll=lerp(-.08, .02, u))
        return {}
    return anim


def s_stare(S, T):
    """Nose to eye with Burghi."""
    c, z, b = night_cab(.3, -.2)
    WE = big_eye(-1)
    teal()

    def anim(t, lt, u):
        hands(z, WHEEL)
        S3.wear(z)
        k = ease(seg(u, .25, .6))
        b.location = (-.55 - .10 * k, .22, -.02 + .03 * k)
        b.rotation_euler = (0, 0, lerp(.1, -.9, k))
        C.act(t, T.amp(t, "B"), look=(lerp(-.2, -.7, k), .15), wide=lerp(.4, 1, k), brow=-1, yaw=lerp(0, -.35, k), arms=(.9, .9), shake=.4, blink=lt - 1.1)
        WE(lt, 0, lt - 1.0)
        cam((lerp(.45, .10, ease(u)), lerp(-.95, -.80, u), lerp(1.36, 1.28, u)), (lerp(-.75, -1.0, u), .12, 1.22), 28, roll=lerp(.10, -.07, u))
        return {}
    return anim


def outside(seed=4, s=1., robe=False, wig=False, n=40):
    """The van in the clearing and the king bowed to its window. He stands on the -x side and looks along +x."""
    h, P = Q.jungle(seed, n=n, r0=7.)
    W = S3.van()
    W["root"].location = (0, 0, h(0, 0))
    for l in W["lamps"]:
        l.data.energy = 90
    J = Q.Rex(wig=wig, robe=robe, s=s)
    J.R.rotation_euler.z = PI / 2
    J.R.location = (-2.55, .05, 2.62)
    Q.lamps(1.1, (-.6, 0, 1.6))
    return h, P, W, J


def s_king(S, T):
    """The van. The nose. The neck. More neck. The tail that ends somewhere in the evening."""
    h, P, W, J = outside()
    B = Q.Bugs(30, ((-5, 4), (-4, 4), (.4, 3.2)), 3)

    def anim(t, lt, u):
        Q.sway(P, t)
        B.move(t)
        S3.van_move(W, t, thrust=.15)
        J.pose(t, look=(.2, -.5), lids=.12, yaw=.10 * math.sin(lt * 1.2), pitch=.10, lean=.34, blink=lt - 1.2, arms=(.3 + .2 * math.sin(lt * 4), .3), wide=.2)
        k = ease(seg(u, .12, .95))
        cam((lerp(1.9, 1.2, k), lerp(-3.6, -8.4, k), lerp(1.2, 2.2, k)), (lerp(-.4, -2.1, k), 0, lerp(1.7, 1.75, k)), lerp(34, 30, k), roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_menu(S, T):
    """What does he eat? Behind them, where the back wall was, the teeth come down like a curtain."""
    c, z, b = night_cab(0, .1)
    J = Q.Rex(wig=False, robe=False)
    K.prim("uv_sphere", "dm", K.pbr("dmm", (.4, .05, .2), .9, emit=(.75, .08, .30), es=.55), None, scale=(20,) * 3, segments=40, ring_count=24)
    hide("k0", "w0", "w1", "w2", "w3", "w4", "kp", "pl0", "pl1")
    J.R.scale = (1.5,) * 3
    K.light("AREA", (0, 1.6, 2.6), 60, (1, .6, .45), 1.4, (0, 3.6, 1.6))

    def anim(t, lt, u):
        two = seg(t, T.w(5) - .15, T.w(5) + .1)
        hands(z, HANG, (HANG[0], (-.30, -.48, 1.42, -.9, .2)), ease(two))
        K.face(z, brows=.5, lids=.2, jaw=T.amp(t, "Z"), yaw=lerp(-.35, .05, two), pitch=0, blink=lt - .9)
        S3.wear(z)
        C.act(t, T.amp(t, "B"), look=(lerp(.7, 0, two), lerp(.2, .9, two)), wide=lerp(.2, .9, two), brow=lerp(.6, -1, two), yaw=lerp(.45, .1, two), arms=(1.3 - two, .4), blink=lt - .5)
        k = ease(seg(u, .2, .8))
        J.R.location = (.0, lerp(5.2, 3.75, k), lerp(2.7, 1.62, k))
        J.pose(t, jaw=.12 + .75 * ease(seg(t, T.w(5) - .1, T.w(5) + .5)), look=(0, -.5), lids=.10, pitch=.05, yaw=.07 * math.sin(lt * 1.3))
        cam((lerp(-.5, .2, ease(u)), lerp(-2.9, -2.35, u), lerp(1.55, 1.28, u)), (0, .2, 1.42), 27, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_screw(S, T):
    """Does he eat screws? The question is personal: Burghi takes hold of the one on his head."""
    b = C.robot()
    Q.dusk()
    Q.ground(3)
    P = Q.plants([(-2.2, 2.6, 0, 1.4, "p"), (2.0, 2.2, 0, 1.2, "f"), (.4, 4.4, 0, 1.5, "t"), (-1.0, 5.2, 0, 1.6, "t"), (3.2, 4.8, 0, 1.4, "t")], 3)
    J = Q.Rex(wig=False, robe=False)
    J.R.scale = (1.25,) * 3
    J.R.location = (1.55, 2.0, 1.95)
    J.R.rotation_euler.z = -.42
    Q.lamps(.8, (0, 0, 1.1))

    def anim(t, lt, u):
        k = ease(seg(u, .15, .5))
        Q.sway(P, t)
        b.location = (-.25, 0, 0)
        C.act(t, T.amp(t, "B"), look=(.8, .7), wide=.8, brow=-1, yaw=.25, tilt=.10, arms=(lerp(.4, 2.85, k), lerp(.4, 2.85, k)), shake=.8, nod=.10)
        bpy.data.objects["screw"].rotation_euler.z = 1.2 * math.sin(lt * 3)
        J.pose(t, jaw=.10 + .08 * math.sin(lt * 5), look=(-.6, -.8), lids=.30, frown=.2, pitch=.28, yaw=-.1, roll=.12 * math.sin(lt * 1.8), blink=lt - .8)
        cam((lerp(-.9, -.35, ease(u)), lerp(-2.7, -2.2, u), lerp(1.7, 1.35, u)), (lerp(.05, .15, u), .2, 1.28), 30, roll=lerp(-.09, .06, u))
        return {}
    return anim


HUG = ((.18, -.42, 1.30, .3, 1.1), (-.42, -.34, 1.30, .3, .9))


def s_scream(S, T):
    """Scream! They hug. The van jumps on its own springs."""
    c, z, b = night_cab(0, 0)
    e = T.we(7) - T.w(7) + .25

    def anim(t, lt, u):
        k = seg(lt, e, e + .10)
        w = math.sin(lt * 52) * .012 * k
        z.location = (.55 - .17 * k + w, .25, -.22 + abs(w))
        z.rotation_euler.z = -.45 * k
        hands(z, WHEEL, HUG, k, wob=2 * k)
        K.face(z, brows=lerp(.4, 1.2, k), lids=lerp(0, .9, k), jaw=lerp(T.amp(t, "Z"), 1.15, k), yaw=lerp(-.25, .05, k), pitch=-.10 * k, blink=9)
        S3.wear(z)
        b.location = (-.55 + .22 * k - w, .20, -.02 + .10 * k + abs(w))
        b.rotation_euler = (0, 0, .35 * k)
        C.act(t, lerp(0, 1.3, k), look=(0, .1), wide=lerp(.6, 1.1, k), brow=-1, yaw=0, arms=(lerp(.6, 2.7, k),) * 2, shake=3 * k)
        cam((.02 + w, lerp(-2.7, -1.75, ease(k)), 1.36 + w), (0, .1, 1.36), 27, roll=.05 * math.sin(lt * 30) * k)
        return {}
    return anim


def s_coo(S, T):
    """The mouth opens. All of it. Out comes... a coo. The van's windows hum."""
    h, P, W, J = outside(5, n=34)
    J.R.location = (-2.5, -.2, 2.7)

    def anim(t, lt, u):
        Q.sway(P, t, 1 + 2 * seg(u, .4, .6))
        q = ease(seg(u, .02, .30))
        o = ease(seg(u, .40, .52)) * (1 - ease(seg(u, .92, 1)))
        c = o * (.80 + .20 * math.sin(max(0, lt) * 9))
        J.pose(t, jaw=lerp(.95 * q, .04, ease(seg(u, .30, .40))), coo=c, look=(.4, .3), lids=lerp(.02, .72, o), pitch=lerp(-.42, .08, ease(seg(u, .30, .42))), lean=lerp(.05, .18, o), yaw=-.35, arms=(.9 * o, .9 * o))
        s = .012 * o * math.sin(lt * 70)
        W["body"].location = (s, 0, abs(s))
        S3.van_move(W, t, thrust=.1)
        k = ease(u)
        cam((lerp(.1, -.3, k), lerp(-3.8, -3.1, k), lerp(1.4, 2.2, k)), (lerp(-1.8, -1.35, k), -.3, lerp(2.95, 2.45, k)), 30, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_what(S, T):
    """They are still hugging. Slowly they notice that they are alive."""
    c, z, b = night_cab(-.25, .3)

    def anim(t, lt, u):
        k = ease(seg(u, .15, .5))
        z.location = (.42 + .06 * k, .25, -.22)
        hands(z, HUG, ((.23, -.50, 1.30, .2, 1.0), (-.34, -.36, 1.10, .6, .6)), k)
        K.face(z, brows=.8, lids=.35, jaw=.15 * (1 - k), yaw=lerp(-.35, -.2, k), pitch=0, blink=lt - .7)
        S3.wear(z)
        b.location = (lerp(-.32, -.45, k), .20, lerp(.06, -.02, k))
        C.act(t, T.amp(t, "B"), look=(lerp(.6, -.9, k), .3), wide=.55, brow=lerp(-.8, .7, k), yaw=lerp(.3, -.4, k), tilt=.18 * k, arms=(lerp(1.6, 1.0, k), lerp(1.8, .4, k)), blink=lt - .35)
        cam((lerp(-.8, .15, ease(u)), lerp(-1.9, -2.2, u), lerp(1.2, 1.38, u)), (0, .1, 1.32), 29, roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_dove(S, T):
    """On the van's mirror a pigeon puffs up. Behind it something else puffs up in exactly the same way."""
    Q.dusk()
    Q.ground(8.)[0].location.z = -1.6
    P = Q.plants([(-4, 7, -1.5, 1.7, "t"), (-1.2, 9, -1.5, 1.8, "t"), (3.4, 8, -1.5, 1.7, "t"), (5.4, 6.4, -1.5, 1.5, "t"), (-5.5, 5, -1.5, 1.6, "p")], 8)
    cr, ye = K.pbr("mrc", (.75, .78, .82), .08, 1.), K.pbr("mry", (1., .38, .0), .3, coat=.8)
    K.prim("cube", "m0", ye, None, loc=(-.95, .02, -.02), scale=(.55, .06, .16), bevel=.05, size=2)
    K.tube("m1", [(-.5, 0, -.10), (-.2, -.02, -.07), (.05, -.02, -.035)], .022, cr)
    K.prim("cube", "m2", ye, None, loc=(.12, .0, -.055), scale=(.24, .09, .05), bevel=.04, size=2)
    R, G, e = Q.dove((.10, 0, 0), .35)
    J = Q.Rex(wig=False, robe=False)
    J.R.location = (1.10, 2.35, .34)
    J.R.rotation_euler.z = -.05
    K.light("AREA", (-1.2, -1.8, 1.4), 38, (1, .84, .66), .6, (.1, 0, .2))
    K.light("AREA", (-3, -1, 4), 420, (1, .66, .42), 2, (.9, 2.6, .3))
    K.light("AREA", (4, 3, 2), 240, (.6, .3, 1), 2, (.9, 2.6, .3))

    def anim(t, lt, u):
        Q.sway(P, t)
        a = max(0, math.sin(max(0, lt - .5) * 3.3)) ** .7
        a2 = max(0, math.sin(max(0, lt - .95) * 3.3)) ** .7
        G.scale = (.066 * a + .001, .060 * a + .001, .066 * a + .001)
        G.location = (0, -.115 - .035 * a, .245)
        R.rotation_euler = (.12 * a, 0, .35 + .10 * math.sin(lt * 2))
        for x, p in e:
            p.location.x = .006 * math.sin(lt * 4)
        J.pose(t, coo=a2, look=(-.5, -.4), lids=.25 + .45 * a2, pitch=.10, yaw=-.12, blink=lt - .3)
        cam((lerp(-.30, .12, ease(u)), lerp(-.92, -1.08, u), lerp(.18, .30, u)), (lerp(.22, .36, u), .4, .25), 28, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_six(S, T):
    """Six tonnes: one step, and the van stands on two wheels."""
    h, P = Q.jungle(9, n=30, r0=6.5)
    W = S3.van()
    J = Q.Rex(wig=False, robe=False, s=1.15)
    J.R.rotation_euler.z = PI / 2
    D = S3.puff(160, 4, .035)
    Q.lamps(1., (-.8, 0, 1.0))
    st = T.w(11, 1) - T.w(11) + .3

    def anim(t, lt, u):
        a = max(0, lt - st)
        hit = lt > st
        Q.sway(P, t, 1 + 3 * math.exp(-3 * a) * hit)
        k = seg(lt, st - .35, st)
        J.R.location = (-3.0 + .25 * ease(k), .0, 3.72 + .28 * math.sin(PI * k))
        J.pose(t, look=(.3, -.7), lids=.2, pitch=.35, lean=.04, blink=lt - .4)
        r = .30 * math.exp(-2.6 * a) * abs(math.cos(a * 5.5)) * hit
        W["root"].rotation_euler = (0, r, 0)
        W["root"].location = (.9, 0, .77 * math.sin(r))
        S3.van_move(W, t, thrust=.1)
        D((-1.9, 0, .05), seg(lt, st, st + 1.2), 3.)
        cam((lerp(1.6, .9, ease(u)), lerp(-5.3, -4.9, u), lerp(.35, .55, u)), (lerp(-1.1, -.9, u), 0, lerp(1.5, 1.7, u)), 27, roll=lerp(-.07, .07, u) + .02 * math.sin(a * 40) * math.exp(-5 * a) * hit)
        return {}
    return anim


def scroll(w=.34, l=.62):
    """A scroll of bark paper: rows of claw scratches and a red seal with a golden footprint. Returns (root, unroll(0..1))."""
    R = K.empty("scr")
    pm, rd = K.pbr("scp", (.86, .70, .42), .8, bump=.3, bscale=20, col2=(.72, .52, .26), cscale=4), K.pbr("scr", (.70, .02, .04), .3, coat=.8)
    ink, gd = K.pbr("sck", (.10, .03, .02), .8), K.pbr("scg", (1, .60, .15), .25, 1.)
    sh = K.prim("cube", "s0", pm, R, scale=(w, .004, l), size=2)
    a, b = (K.prim("cylinder", "s1", pm, R, rot=(0, PI / 2, 0), radius=.045, depth=2 * w + .02, vertices=40) for _ in range(2))
    I = K.empty("ink", (0, -.007, 0), R)
    r = random.Random(3)
    IK = []
    for j in range(5):
        x, z = -w * .72, l * (.48 - .19 * j)
        while x < w * .70:
            o = K.tube("s3", [(x, 0, z + r.uniform(-.02, .02)), (x + .02, 0, z - .03), (x + r.uniform(.0, .035), 0, z - .055)], .0062, ink, I, taper=(.4, 1.2, .3))
            IK.append((o, z))
            x += r.uniform(.045, .085)
    SE = K.empty("seal", (0, -.012, -l * .74), R)
    K.prim("cylinder", "s4", rd, SE, rot=(PI / 2, 0, 0), radius=.10, depth=.018, vertices=48, bevel=.006)
    K.prim("uv_sphere", "s5", gd, SE, loc=(0, -.012, -.025), scale=(.032, .008, .036), segments=24, ring_count=16)
    for q in (-.6, 0, .6):
        K.tube("s6", [(.02 * math.sin(q), -.012, 0), (.07 * math.sin(q), -.012, .065 * math.cos(q))], .013, gd, SE, taper=(1, .2))

    def un(k):
        k = max(.02, k)
        sh.scale.z, sh.location.z = l * k, l * (1 - k)
        a.location, b.location = (0, -.02, l), (0, -.02, l - 2 * l * k)
        q = 1 + .5 * (1 - k)
        b.scale = (q, q, 1)
        for o, z in IK:
            o.hide_render = z < l - 2 * l * k + .05
        for o in SE.children:
            o.hide_render = k < .95
    return R, un


def s_paper(S, T):
    """The smallest arm in the forest offers a paper. It does not quite reach."""
    c, z, b = night_cab(.3, -.3)
    hide("k1w", "k1f", "k1", side=-1)
    Q.dusk(sun=(-1, .1, .12))
    P = Q.plants([(-9, 1.5, -.5, 1.7, "t"), (-11, -2, -.5, 1.7, "t"), (-8, 4, -.5, 1.6, "t"), (-6.5, -3, -.4, 1.5, "p")], 2)
    J = Q.Rex(wig=False, robe=False)
    J.R.rotation_euler.z = PI / 2
    A, un = scroll(.16, .24)
    un(.10)

    def anim(t, lt, u):
        Q.sway(P, t)
        k = ease(seg(u, .05, .5))
        x = lerp(-2.95, -2.55, k) + .03 * math.sin(lt * 11) * seg(u, .5, .6)
        J.R.location = (x, .15, 2.62)
        J.pose(t, look=(.4, -.9), lids=.15, pitch=.38, arms=(1.05 * k, 1.35 * k), blink=lt - .9)
        A.location = (x + 1.02, -.36, 1.63 + .02 * math.sin(lt * 11))
        A.rotation_euler = (.2, 0, PI / 2)
        hands(z, WHEEL)
        K.face(z, brows=.7, lids=.2, jaw=0, yaw=-.5, pitch=0, blink=lt - .6)
        S3.wear(z)
        b.rotation_euler = (0, 0, -.75)
        C.act(t, T.amp(t, "B"), look=(-.3, .2), wide=.4, brow=.4, yaw=-.25, arms=(lerp(.3, 1.9, k), .3), blink=lt - .4)
        cam((lerp(.95, .55, ease(u)), lerp(-1.75, -2.05, u), lerp(1.45, 1.62, u)), (lerp(-1.1, -1.35, u), .2, 1.55), 25, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_summons(S, T):
    """The scroll drops open, all the way to the dashboard."""
    c, z, b = night_cab(.15, -.2)
    A, un = scroll(.30, .40)

    def anim(t, lt, u):
        un(ease(seg(lt, .1, .55)))
        A.location = (.36, -.42, .93 + .02 * math.sin(lt * 3))
        A.rotation_euler = (-.12, .04 * math.sin(lt * 2), .12)
        two = seg(t, T.w(14) - .2, T.w(14) + .1)
        hands(z, ((.10, -.50, 1.50, -.3, .8), (-.42, -.50, 1.50, -.3, .8)))
        K.face(z, brows=.9, lids=.4, jaw=T.amp(t, "Z"), yaw=lerp(-.05, -.35, two), pitch=lerp(.12, 0, two), blink=lt - 1.0)
        S3.wear(z)
        b.location = (-.52, .10, -.02)
        C.act(t, T.amp(t, "B"), look=(.8, lerp(-.3, .3, two)), wide=.3, brow=lerp(.2, -.5, two), yaw=.6, tilt=-.10, arms=(.3, lerp(.4, 1.4, two)), blink=lt - .4)
        cam((lerp(-.55, .10, ease(u)), lerp(-2.25, -2.0, u), lerp(1.45, 1.36, u)), (lerp(.12, .05, u), .0, 1.26), 28, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_all(S, T):
    """All of them: seven rows of footprints walk away from us, and stop."""
    f = lambda x, y: .06 * K.fbm(x * .7, y * .7, 2, 4)
    K.terrain("sd", K.pbr("sdm", (.62, .30, .16), .9, bump=.6, bscale=14, col2=(.48, .18, .12), cscale=1.5), (40, 60), 200, f)
    Q.dusk(k=1.1, sun=(.05, 1, .06))
    dk = K.pbr("fpm", (.10, .02, .03), .9)
    F = []
    for j in range(7):
        x0 = (j - 3) * 1.15
        for i in range(15):
            x, y = x0 + (.24 if i % 2 else -.24), -1.6 + i * .95
            s = (.28, .20, .34, .16, .30, .22, .26)[j]
            E = K.empty("fp", (x, y, f(x, y) + .03))
            K.prim("uv_sphere", "f0", dk, E, scale=(s * .42, s * .5, .02), segments=20, ring_count=10)
            for a in (-.6, 0, .6):
                K.tube("f1", [(0, 0, 0), (s * 1.3 * math.sin(a), s * 1.3 * math.cos(a), 0)], s * .17, dk, E, taper=(1, .25)).scale.z = .15
            F.append((E, y, j))
    stop = [8.6 + .5 * math.sin(j * 2.1) for j in range(7)]
    K.light("AREA", (-5, -3, 5), 700, (1, .75, .5), 3, (0, 3, 0))
    t2 = T.w(15, 2) - T.w(15) + .3

    def anim(t, lt, u):
        y0 = lerp(0, 9.5, ease(seg(lt, .0, t2 + .1)))
        for E, y, j in F:
            E.scale = (1, 1, 1) if y < stop[j] and y < y0 + 2.4 else (1e-3,) * 3
        cam((lerp(.8, 0, ease(u)), lerp(-4.4, 1.6, ease(seg(lt, 0, t2 + .4))), lerp(1.2, 3.3, ease(u))), (0, lerp(1.5, 9., ease(u)), 0), 27, roll=lerp(.12, -.04, u))
        return {}
    return anim


def s_wig(S, T):
    """But the judge is a dinosaur! A wig falls out of the evening onto the right head."""
    h, P = Q.jungle(6, n=34, r0=7.)
    J = Q.Rex()
    J.R.location = (0, .6, 2.75)
    Q.lamps(1.1, (0, 0, 2.6))
    B = Q.Bugs(24, ((-3, 3), (-2, 3), (1.4, 4)), 5)
    G = J.W
    z0 = G.location.copy()
    f = .55

    def anim(t, lt, u):
        Q.sway(P, t)
        B.move(t)
        k = seg(lt, f - .4, f)
        a, hit = max(0, lt - f), lt > f
        G.location = (z0.x, z0.y, z0.z + 1.9 * (1 - k * k))
        G.rotation_euler = (0, .5 * (1 - k) + .12 * math.exp(-4 * a) * math.sin(a * 18) * hit, 0)
        d = .10 * math.exp(-5 * a) * math.cos(a * 16) * hit
        J.pose(t, look=(0, lerp(.9, -.1, seg(lt, f + .1, f + .4))), lids=lerp(.0, .42, seg(lt, f, f + .5)), frown=.6 * seg(lt, f + .3, f + .7), pitch=d + .05, coo=.35 * seg(lt, f + .9, f + 1.3), yaw=.06 * math.sin(lt), blink=lt - f, arms=(.5, .5))
        cam((lerp(-1.3, .5, ease(u)), lerp(-3.7, -3.3, u), lerp(2.0, 2.75, u)), (0, 0, lerp(2.95, 2.80, u)), 30, roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_whisper(S, T):
    """Ziad pulls Burghi down behind the dashboard. Behind them the eye is reading lips."""
    c, z, b = night_cab(.3, .1)
    WE = big_eye(-1)
    teal()
    sh = T.w(17, len(T.lines[17]["words"]) - 2) - T.w(17) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, .05, .5))
        q = ease(seg(lt, sh - .1, sh + .25))
        z.location = (.50 - .10 * k, .22, -.22 - .13 * k)
        hands(z, HANG, ((.34, -.32, 1.10, .4, .5), mix((-.44, -.30, 1.40, -.6, .5), (-.10, -.50, 1.42, -1.2, .7), q)), k)
        K.face(z, brows=.7, lids=lerp(-.2, .3, q), jaw=.7 * T.amp(t, "Z"), yaw=lerp(-.55, -.42, q), pitch=.05, lean=.03, blink=lt - 1.5)
        S3.wear(z)
        b.location = (-.42, .18, -.02 - .12 * k)
        b.rotation_euler = (0, 0, .15)
        C.act(t, 0, look=(lerp(.8, -.9, seg(u, .72, .8)), .2), wide=.4 + .5 * q, brow=-.4 - .5 * q, yaw=lerp(.35, -.2, seg(u, .70, .85)), nod=.05, arms=(.3, .3), blink=lt - .8)
        WE(lt, 0, lt - sh - .5)
        cam((lerp(.55, .05, ease(u)), lerp(-1.75, -2.15, u), lerp(1.18, 1.30, u)), (lerp(.02, -.25, u), .1, 1.20), 28, roll=lerp(.08, -.06, u))
        return {}
    return anim
