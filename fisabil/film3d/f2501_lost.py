"""FILM 25, scene 1: a bell at night in the lost property office. Somebody has lost a star."""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import lost as O
    import island as N
    import store as I
    import taiga as A
    import club as Q
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import radio as D
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Quaternion, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
    mat = R.mat
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(4, 4, "Simons Foundation")]
claw = None if "O" not in globals() else O.claw


def shots(T):
    w, e = T.w, T.we
    m = w(1, 4) - .10
    return [dict(t0=0, f=live(s_aisle)), dict(t0=max(.9, w(0) - 1.15), f=live(s_ring)), dict(t0=w(0) - .05, f=live(s_ask)), dict(t0=w(1) - .3, f=live(s_clerk)), dict(t0=m, f=live(s_items)), dict(t0=w(2) - .3, f=live(s_bigger)), dict(t0=w(3) - .3, f=live(s_camel)),
            dict(t0=w(4) - .3, f=live(s_star)), dict(t0=e(4) + .15, f=live(s_stop)), dict(t0=w(5) - .3, f=live(s_what)), dict(t0=w(6) - .3, f=live(s_gone)), dict(t0=w(7) - .3, f=live(s_pocket)), dict(t0=w(8) - .3, f=live(s_nosun))]


def desk(y=.35, seed=1, wide=2.7, **kw):
    """The office with the counter: Burghi stands behind it."""
    L_ = O.office(seed=seed, wide=wide, **kw)
    E, b = O.counter((0, y, 0), 1.9)
    P = K.empty("sgn", (0, y + 2.9, 2.62))
    D.picture("s25o", "s25_office.png", 1.75, .385, P, 0, (0, -.03, 0))
    K.prim("cube", "sg", O.BRASS(), P, scale=(.91, .02, .225), size=2, bevel=.01)
    for s in (-1, 1):
        K.tube("sg", [(s * .7, 0, .2), (s * .7, 0, 3)], .008, O.BRASS(), P)
    return L_, E, b


def s_aisle(S, T):
    """Night. We fall from the ceiling between two cliffs of drawers, along the row of green lamps, down to a tiny counter with a bell. One lamp flickers."""
    L_, E, bl = desk(7.2, 3, lamps=6, deep=30)
    b = O.burghi()
    O.things(4, 16, ((-2.3, -1.6), (1, 9)))
    O.things(9, 16, ((1.6, 2.3), (1, 9)))
    A_ = O.ladder((-2.25, 4.0, 0), 4.2, .0, PI / 2)

    def anim(t, lt, u):
        bu(T, t, lt, b, .15, 7.65, .0, z=.12, look=(0, -.4), tilt=.5, nod=.35, arms=(.9, .9), blink=.09)
        for o in L_[1].children:
            if o.type == "LIGHT":
                o.data.energy = 60 * (.35 + .65 * (math.sin(31 * lt) * math.sin(13 * lt) > -.2))
        k = ease(u)
        cam((lerp(.9, .1, k), lerp(-3.2, 4.6, k), lerp(6.4, 1.35, k)), (0, lerp(9, 7.6, k), lerp(1.6, 1.0, k)), lerp(17, 24, k), roll=lerp(.14, 0, k))
        return {}
    return anim


def s_ring(S, T):
    """A hand comes down on the brass bell: ding. Behind it, out of focus of nobody, the clerk's head lies on the counter; one eye opens."""
    L_, E, bl = desk(.35, 3)
    b = O.burghi()
    z = O.ziad()
    h0 = Vector((-.665, .23, .82))

    def anim(t, lt, u):
        d = T.w(0) - .05 - (T.w(0) - 1.15)
        hit = .42
        z.location, z.rotation_euler = (-1.05, -.42, 0), (0, 0, PI - .55)
        k = seg(lt, .0, hit) if lt < hit else 1 - .6 * seg(lt, hit + .05, hit + .4)
        zi(T, t, z, None, A.grip(z, h0 + Vector((0, -.02, .20 - .055 * k)), -1.2, .55), 1, yaw=0, pitch=.2)
        bl.set(lt, (hit,))
        bu(T, t, lt, b, .28, .86, .0, z=.20, look=(-.7, -.1), wide=1.1 * (lt > hit + .15), tilt=.42 * (1 - seg(lt, hit + .1, hit + .3)), nod=.30 * (1 - seg(lt, hit + .1, hit + .3)), arms=(1.0, 1.0), blink=.09 if lt < hit + .12 else 9)
        cam((lerp(-.25, -.12, u), lerp(-1.02, -.86, u), lerp(1.12, 1.06, u)), (-.32, .42, .99), 26, roll=-.05)
        return {}
    return anim


def s_ask(S, T):
    """Please... I should like to report a lost thing. Ziad, small, before the counter, the office like a cathedral behind the clerk."""
    L_, E, bl = desk(.35, 3, open_=.10)
    b = O.burghi()
    z = O.ziad()

    def anim(t, lt, u):
        z.location, z.rotation_euler = (-.72, -.42, 0), (0, 0, PI - .95)
        zi(T, t, z, (.22, -.30, 1.10, -.3, .6), (-.20, -.32, 1.04, -.3, .6), ease(seg(u, 0, .3)), yaw=.10, brows=.4, lids=.1, blink=lt - 1.1)
        bl.set(9)
        bu(T, t, lt, b, .35, .88, -.25, z=.12, look=(-.8, .15), wide=.7, brow=.3, tilt=-.10, arms=(1.2, 1.2), blink=lt - .8)
        cam((lerp(.95, .35, ease(u)), lerp(-1.75, -2.05, u), lerp(1.55, 1.35, u)), (-.12, .4, 1.16), 21, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_clerk(S, T):
    """Welcome to the lost property office! He shoots up behind the counter with both arms out, papers fly, and hits the lamp with his head."""
    L_, E, bl = desk(.35, 5)
    b = O.burghi()
    LP = O.lamp((.05, .55, 2.02), .9, 40)
    q = np.random.default_rng(4)
    PP = [K.prim("cube", "pp", O.PAPER(), None, scale=(.075, .10, .0015), size=2) for _ in range(22)]
    q0 = q.uniform(-1, 1, (22, 4))

    def anim(t, lt, u):
        k = ease(seg(lt, .05, .35))
        bu(T, t, lt, b, .05, .84, .06 * math.sin(5 * lt), z=lerp(-.45, .22, k) + .05 * math.sin(9 * lt) * math.exp(-3 * lt), look=(0, .0), wide=.9, brow=1, tilt=.06 * math.sin(6 * lt), arms=(lerp(1, 2.5, k), lerp(1, 2.5, k)), blink=lt - 1.0)
        LP.rotation_euler = (.0, .30 * math.exp(-1.2 * lt) * math.sin(7 * (lt - .3)) * (lt > .3), 0)
        for i, o in enumerate(PP):
            x, y, v, r = q0[i]
            s = max(0, lt - .15)
            o.location = (.05 + 1.3 * x * min(1, 1.6 * s) + .06 * math.sin(4 * s + 5 * r), .55 + .5 * y, max(.84, .9 + (2.4 + .6 * v) * s - 2.1 * s * s))
            o.rotation_euler = (2.5 * s * v, 3 * s * r, 4 * s * x)
        cam((lerp(-.35, .20, u), lerp(-1.55, -1.30, u), lerp(1.02, 1.12, u)), (.03, .5, lerp(1.20, 1.28, u)), 22, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_items(S, T):
    """A key? An umbrella? A tooth? Out of three drawers beside his head: a key swings, an umbrella snaps open, a giant tooth on a cushion."""
    w = [T.w(1, 4), T.w(1, 5), T.w(1, 6)]
    t0 = w[0] - .1
    O.back(2.3, gone=(), seed=8, lamps=((0, 1.0, 3.0),))
    b = O.burghi()
    KE = O.keyr(None, 1.9)
    UM = R.Um(1, .60, .80, None, (0, 0, 0), o=.02)
    TT = O.tooth(None, 1.7)
    CU = K.prim("uv_sphere", "cu", mat("o_cu", (.03, .24, .13), .8, sss=.1), None, scale=(.21, .16, .06), segments=50, ring_count=26)

    def anim(t, lt, u):
        j = sum(t >= q - .05 for q in w) - 1
        rl = [t - q for q in w]
        bu(T, t, lt, b, 0, .55, [0.45, 0, -.45][j] * .5, z=.10, look=([-.8, 0, .8][j], .1), wide=.8, brow=1, tilt=[-.12, .0, .12][j], arms=(2.05 if j != 1 else 1.2, 2.05 if j != 1 else 1.2), blink=9)
        bpy.context.view_layer.update()
        KE.location = O.claw(-1) + Vector((-.04, -.10, .02))
        KE.rotation_euler = (0, .5 * math.sin(7 * lt), 0)
        k = ease(seg(rl[1], -.1, .18))
        UM.E.location, UM.E.rotation_euler = (.0, .75, lerp(.4, 1.05, k)), (-.45 - .0, .10 * math.sin(5 * lt), 0)
        UM.set(lerp(.02, 1.05, ease(seg(rl[1], .05, .22))))
        p = O.claw(1) + Vector((.10, -.12, .10))
        q_ = ease(seg(rl[2], -.1, .15))
        TT.location = p + Vector((0, 0, lerp(-1.2, .10, q_)))
        TT.rotation_euler = (0, .1 * math.sin(6 * lt), .5 * lt)
        CU.location = p + Vector((0, 0, lerp(-1.3, -.03, q_)))
        cam((lerp(-.30, .30, u), lerp(-1.40, -1.55, u), 1.08), (lerp(-.08, .10, u), .5, 1.10), 21, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_bigger(S, T):
    """A little bigger. Ziad shows it with two fingers, then with two hands, then the arms are not long enough."""
    O.back(3.4, seed=11)
    z = O.ziad()

    def anim(t, lt, u):
        z.location, z.rotation_euler = (0, .4, 0), (0, 0, .10)
        k = ease(seg(u, .15, .95))
        x = lerp(.06, .62, k)
        zi(T, t, z, (x, -.42, 1.25 + .06 * k, -.2, .9), (-x, -.42, 1.25 + .06 * k, -.2, .9), 1, yaw=.05 * math.sin(3 * lt), pitch=-.05, brows=.7, lids=.2, tilt=.06, blink=lt - .7)
        cam((lerp(-.25, .1, u), lerp(-1.15, -1.85, ease(u)), 1.42), (0, .3, 1.38), 25, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_camel(S, T):
    """A camel! We have a camel! A big door in the drawer wall flies open: a camel with sun glasses and a label on its nose, chewing."""
    O.back(2.6, seed=14, w=10, lamps=((-2.2, 1.7, 2.9), (2.2, 1.7, 2.9)))
    K.prim("cube", "ho", O.DARK(), None, loc=(.55, 2.565, 1.05), scale=(.62, .02, 1.05), size=2)
    C_ = H_.Camel((.55, 2.1, .0), PI * 0 + .12, 1.0, ring=False)
    LB = O.label(None, s=1.7)
    b = O.burghi()
    DR = K.empty("doo", (1.17, 2.52, 1.05))
    K.prim("cube", "do", O.WOOD(1), DR, loc=(-.62, 0, 0), scale=(.62, .03, 1.05), size=2, bevel=.012)

    def anim(t, lt, u):
        k = ease(seg(lt, .0, .28))
        DR.rotation_euler.z = 1.9 * k + .1 * math.sin(14 * lt) * math.exp(-4 * lt)
        C_.E.location.y = lerp(3.4, 1.75, ease(seg(lt, .1, .5)))
        bpy.context.view_layer.update()
        LB.location = C_.H.matrix_world @ Vector((.0, -.42, -.05))
        LB.rotation_euler = (0, .25 * math.sin(5 * lt), 0)
        bu(T, t, lt, b, -.85, .75, .35, z=.05 + .06 * abs(math.sin(8 * lt)), look=(.5, .2), wide=.9, brow=1, tilt=.08 * math.sin(7 * lt), arms=(1.5, 2.6), blink=lt - .9)
        cam((lerp(-.35, .05, u), lerp(-1.75, -1.50, u), lerp(1.2, 1.35, u)), (-.02, 1.0, 1.22), 21, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_star(S, T):
    """No: a star. He lifts his eyes to the glass roof; above the brass bars the sky; one place in it is dark."""
    O.space()
    st = O.stars(800, 5, up=True)
    for i in range(-5, 6):
        K.tube("rf", [(i * .9, -3, 4.3 - .10 * abs(i)), (i * .9, 9, 4.3 - .10 * abs(i))], .035, O.BRASS())
    for j in range(8):
        K.tube("rf", [(-5, -2 + 1.5 * j, 3.8), (0, -2 + 1.5 * j, 4.3), (5, -2 + 1.5 * j, 3.8)], .030, O.BRASS())
    for s in (-1, 1):
        E = O.drawers(None, 14, 4.2, .56, .36, 6 + s)
        E.rotation_euler.z, E.location = -s * PI / 2, (s * 2.7, 3, 0)
    z = O.ziad()
    O.key(.8, (0, 0, 1.4))

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .05, .45))
        z.location, z.rotation_euler = (0, .5, 0), (0, 0, -.25)
        zi(T, t, z, (.20, -.35, lerp(1.0, 2.02, k), -.5, .4), None, 1, yaw=.05, pitch=lerp(0, -.42, k), brows=.5, lids=.2, blink=9)
        cam((lerp(.85, .55, u), lerp(-1.05, -.85, u), lerp(1.05, .62, ease(u))), (lerp(.05, .02, u), .75, lerp(1.45, 1.95, ease(u))), 18, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_stop(S, T):
    """The pen falls. Along the whole aisle every open drawer stops, then slams shut, one after another, towards us."""
    O.office(seed=21, wide=1.9, open_=0, lamps=5)
    DR = []
    q = random.Random(5)
    for i in range(26):
        s = -1 if i % 2 else 1
        d = O.Drawer((s * 1.86, 10.5 - .40 * i, .55 + .36 * q.randrange(0, 6)), .54, .35, .62, None, i % 2)
        d.E.rotation_euler.z = -s * PI / 2
        DR.append((d, i / 26))
    PN = K.prim("cylinder", "pn", mat("o_pe", (.80, .30, .03), .4, coat=.6), None, radius=.020, depth=.30, vertices=6)

    def anim(t, lt, u):
        for d, f in DR:
            k = seg(u, .30 + .55 * f, .36 + .55 * f)
            d.set(.85 * (1 - k * k), 2 * math.sin(60 * lt) * (0 < k < 1))
        s = min(lt, .55)
        PN.location = (.10 + .1 * lt, .1, max(.03, 1.9 - 3.4 * s * s * 1.6 + .25 * max(0, math.sin(9 * (lt - .55))) * math.exp(-5 * max(0, lt - .55)) * (lt > .55)))
        PN.rotation_euler = (1.57, 5 * lt * (lt < 1.0) + 5 * (lt >= 1.0), .6)
        cam((lerp(-.2, .1, u), lerp(-1.9, -1.4, u), lerp(1.0, .85, u)), (.02, 3, lerp(.95, 1.1, u)), 19, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_what(S, T):
    """A star?! And how does anybody lose a star?! The clerk's face fills the picture; his glasses fall onto his eyes and make them twice as big."""
    O.office(seed=24, lamps=4)
    b = O.burghi()
    G_ = bpy.data.objects["bspec"]
    for q in (-1, 1):
        o = K.prim("uv_sphere", "gl", K.pbr("o_ln", (.9, 1, .92), .03, coat=1., alpha=.10), G_, loc=(q * .078, 0, 0), scale=(.060, .012, .060), segments=30, ring_count=18)
        X.thin(o)
    p0, r0 = G_.location.copy(), G_.rotation_euler.copy()

    def anim(t, lt, u):
        k = seg(lt, .25, .42)
        G_.location = p0.lerp(Vector((0, -.345, .26)), k * k)
        G_.rotation_euler.x = lerp(r0.x, 0, k)
        G_.scale = (lerp(1, 1.5, k),) * 3
        bu(T, t, lt, b, 0, .35, .10 * math.sin(3 * lt), z=0, look=(.0, .05), wide=lerp(.5, 1.5, k), brow=lerp(.3, -1, k), tilt=.07 * math.sin(9 * lt), nod=.05, arms=(2.3 + .3 * math.sin(11 * lt), 2.3 - .3 * math.sin(11 * lt)), blink=9)
        cam((lerp(-.10, .14, u), lerp(-1.25, -.78, ease(u)), lerp(1.12, 1.05, u)), (0, .3, 1.08), 24, roll=lerp(.10, -.08, u))
        return {}
    return anim


def s_gone(S, T):
    """It was in its place. Then we looked once more... and did not find it. A gold star with a calm face among small stars; the picture blinks like an eye; the place is empty, two small stars look at each other."""
    O.space()
    st = O.stars(900, 8)
    SR = O.Star((0, 3.2, .1), .95, es=1.0)
    N_ = [O.Star((x, 3.4, z), s, flames=12, es=.9) for x, z, s in ((-2.35, .75, .26), (2.30, -.55, .22))]
    L1, L2 = (K.prim("cube", "lid", O.DARK(), None, scale=(6, .01, 3), size=2) for _ in range(2))
    O.key(.5, (0, 3, 0))

    def anim(t, lt, u):
        st(t)
        m = T.w(6, 3) - .25
        a = t - m
        c = 1 - abs(a - .16) / .16 if 0 < a < .32 else 0
        gone = a > .16
        SR.set(t, (.2 * math.sin(t), 0), .1, .15, lt - .8, 1, 1)
        for o in SR.E.children_recursive:
            o.hide_render = gone
        for i, n in enumerate(N_):
            n.set(t + 3 * i, ((.9 if i == 0 else -.9), (-.3, .3)[i]), 1. * gone, .1 + .6 * gone, 9 if not gone else t - m - 1.1 - .3 * i, 1, 1)
        L1.location, L2.location = (0, -1., lerp(3.9, 3.0, c)), (0, -1., lerp(-3.9, -3.0, c))
        cam((lerp(-.5, .4, u), -2.3, lerp(.15, -.05, u)), (0, 3, .05), lerp(25, 28, u), roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_pocket(S, T):
    """Have you looked in your pocket? Burghi hangs head down over the counter and looks into Ziad's satchel with a magnifying glass."""
    L_, E, bl = desk(.75, 3)
    b = O.burghi()
    z = O.ziad()
    BG = K.empty("bag", (0, 0, 0))
    lm = mat("o_bg", (.30, .125, .035), .6, bump=.5, bscale=20, coat=.3)
    K.prim("cube", "bg", lm, BG, scale=(.17, .07, .13), size=2, bevel=.03)
    K.prim("cube", "bg", O.WOOD(2), BG, loc=(0, -.068, .02), scale=(.175, .012, .10), size=2, bevel=.012)
    K.prim("cylinder", "bg", O.BRASS(), BG, loc=(0, -.085, -.05), rot=(PI / 2, 0, 0), radius=.022, depth=.012, vertices=30, bevel=.003)
    K.tube("bg", [(-.17, 0, .08), (-.10, .02, .45), (.06, .05, .78)], .012, lm, BG)
    M_ = N.magnifier(None, 1.3)

    def anim(t, lt, u):
        z.location, z.rotation_euler = (-.62, .10, 0), (0, 0, .55)
        zi(T, t, z, None, None, 1, yaw=.55, pitch=.30, lean=.05, brows=-.2, lids=-.1, blink=lt - .6)
        BG.location, BG.rotation_euler = (-.36, -.14, .86), (.05, 0, .35)
        bu(T, t, lt, b, .52, .30, -.75, z=.10, look=(-.7, -.7), wide=.9, brow=.4, tilt=-.18, nod=.36, arms=(1.75, 1.2), blink=lt - 1.0)
        bpy.context.view_layer.update()
        M_.location = O.claw(-1) + Vector((-.05, -.05, .05))
        M_.rotation_euler = (.2, .3 * math.sin(4 * lt), .2)
        cam((lerp(.35, -.10, ease(u)), lerp(-1.65, -1.45, u), lerp(1.25, 1.12, u)), (-.02, .2, 1.05), 22, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_nosun(S, T):
    """My pocket has no room for a sun. Behind him a real star comes up between the walls of drawers and gets stuck; every brass knob shines like gold; Burghi climbs onto the counter to see it."""
    O.office(seed=31, wide=2.7, lamps=0, k=.55)
    SR = O.Star((0, 7.2, -2.2), 2.55, es=.75)
    l = K.light("POINT", (0, 4.2, 1.9), 420, (1, .55, .16), .8)
    z, b = O.ziad(), O.burghi()

    def anim(t, lt, u):
        k = ease(seg(u, .0, .70))
        SR.E.location.z = lerp(-3.4, 1.75, k) + .03 * math.sin(5 * lt)
        SR.set(t, (-.1, -.5), .3, .2, lt - 1.2, 1, 1, tilt=.03 * math.sin(20 * lt) * (u > .7))
        l.location.z, l.data.energy = lerp(-1, 2.0, k), 480 * k
        z.location, z.rotation_euler = (-.42, .45, 0), (0, 0, .12)
        zi(T, t, z, (.42, -.30, 1.05, -.6, .2), (-.42, -.30, 1.05, -.6, .2), ease(seg(u, .1, .4)), yaw=.10, brows=.5, tilt=.07, blink=lt - .8)
        bu(T, t, lt, b, .55, .95, PI * .9, z=0, look=(0, .6), wide=1, tilt=.1, arms=(2.6, 2.6), nod=-.1)
        cam((lerp(.25, -.05, u), lerp(-1.75, -2.05, u), lerp(1.45, 1.25, u)), (0, .8, lerp(1.25, 1.45, u)), 20, roll=lerp(.05, -.03, u))
        return {}
    return anim
