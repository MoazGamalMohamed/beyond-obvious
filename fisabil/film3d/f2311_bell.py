"""FILM 23, scene 11: who rang the bell?

Lines: (drip... drip... drip) 0 B Ziad! A drop fell on my nose! | 1 Z it is spring. Come, let us go in again | 2 B a dark city... and not a sound | 3 Z wait. Here the thaw begins, before the skin and the legs | (ice creaks; water begins to run; silence; boom) 4 B what is that?! | (boom... boom... boom) 5 Z his heart! The heart beats first! |
6 B and who woke it? | 7 Z nobody knows | 8 B nobody?! Not even the scientists? | 9 Z not even the scientists. That is a question that waits for the one who answers it | (lamps light up, street after street; the city sings) 10 B light in all the houses! Good morning, city!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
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
try:
    from f1210_diamonds import qmark
    from f2307_heart import place, side
except ImportError:
    pass
SOURCES = [(1, 1, "National Park Service"), (3, 3, "National Park Service"), (5, 7, "National Park Service")]


def beats(T):
    """The times of the heart beats: one alone, three slow ones, then a quiet rhythm (the sound uses the same list)."""
    a, b = T.we(3) + 2.5, T.we(4) + .30
    L_ = [a, b, b + .85, b + 1.65]
    x = L_[-1] + .95
    while x < T.we(10) + 2.:
        L_.append(x)
        x += .92
    return L_


def shots(T):
    w, e = T.w, T.we
    m9 = w(9) + (e(9) - w(9)) * .42
    return [dict(t0=0, f=live(s_drip)), dict(t0=w(0) - .3, f=live(s_nose)), dict(t0=w(1) - .3, f=live(s_spring)), dict(t0=w(2) - .3, f=live(s_black)), dict(t0=w(3) - .3, f=live(s_wait)), dict(t0=e(3) + .15, f=live(s_melt)), dict(t0=w(4) - .3, f=live(s_what)), dict(t0=e(4) + .1, f=live(s_boom)),
            dict(t0=w(5) - .3, f=live(s_first)), dict(t0=w(6) - .3, f=live(s_who)), dict(t0=w(7) - .3, f=live(s_nobody)), dict(t0=w(8) - .3, f=live(s_scholars)), dict(t0=w(9) - .3, f=live(s_mark)), dict(t0=m9, f=live(s_waits)), dict(t0=e(9) + .1, f=live(s_lamps)), dict(t0=w(10) - .3, f=live(s_morning))]


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


def heap(c, h, seed=4, n=50):
    q = random.Random(seed)
    for i in range(n):
        a, r = q.uniform(0, 6.28), q.random() ** .6
        x, y = c[0] + .46 * r * math.cos(a), c[1] + .36 * r * math.sin(a)
        X.leaf(None, (x, y, h(x, y) + .03 + .20 * (1 - r * r)), q.uniform(.09, .13), (0, 1, 3, 4)[i % 4], rot=(-.6 * r * math.sin(a), .6 * r * math.cos(a), a), seed=i)


def s_drip(S, T):
    """Drip. A row of icicles on a birch twig, the morning sun in them; at the tip a drop grows, lets go, falls past the lens; one icicle breaks off."""
    h = X.wood("snow", "wmorn", 1., 41, trees=9, clear=2.4, near=5.)
    K.tube("tw", [(-1.6, .35, 1.62), (-.6, .25, 1.70), (.4, .2, 1.66), (1.5, .3, 1.76)], .035, X.WALN(), None, [1.3, 1.1, 1, .7])
    ic = K.pbr("icw", (.62, .84, .66), .03, coat=1., alpha=.72, emit=(.5, .8, .6), es=.05)
    q = random.Random(4)
    IC = []
    for i in range(17):
        x = -1.35 + .165 * i
        l = q.uniform(.10, .42)
        e = K.empty("ie", (x, .22 + .05 * math.sin(i), 1.66))
        K.prim("cone", "ic", ic, e, loc=(0, 0, -l / 2), rot=(PI, 0, 0), radius1=.026, radius2=.003, depth=l, vertices=14)
        IC.append((e, l, x, q.random()))
    dm = K.pbr("dpw", (.75, .88, .66), .02, coat=1., emit=(.8, .9, .6), es=.15)
    DP = [K.prim("uv_sphere", "dp", dm, None, segments=20, ring_count=14) for _ in IC]
    b = X.burghi(wool=True)
    A.key(1.05, (0, .2, 1.4))

    def anim(t, lt, u):
        for (e, l, x, p), d in zip(IC, DP):
            f = (lt * .55 + p) % 1
            z0 = 1.66 - l
            g = seg(f, 0, .55)
            fl = max(0, (f - .55) * 2.0)
            d.location = (x, e.location.y, z0 - 4.9 * fl * fl)
            r = .013 * ease(g) + 1e-4
            d.scale = (r, r, r * (1.25 + .5 * min(1, fl * 4)))
        k = seg(u, .62, 1.)
        IC[9][0].location.z = 1.66 - 5 * (k * 1.0) ** 2
        IC[9][0].rotation_euler.y = .3 * k
        bu(T, t, lt, b, .10, 1.7, .1, z=h(0, 1.7) - .05, look=(0, -.4), wide=.3, brow=-.2, tilt=.14 + .03 * math.sin(lt * 1.5), arms=(.7, .7), blink=.09)
        cam((lerp(-.75, .35, ease(u)), lerp(-.95, -.75, u), lerp(1.45, 1.36, u)), (lerp(-.35, .15, u), .3, lerp(1.48, 1.36, u)), 28, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_nose(S, T):
    """A drop fell on my nose! From above: Burghi looks up, a heavy drop with the whole sun in it falls at the lens' pace and bursts on his nose; the eyes snap open, snow slides off his cap."""
    h = X.wood("snow", "wmorn", 1., 42, trees=10, clear=2.4, near=5.)
    b = X.burghi(wool=True)
    dm = K.pbr("dpw", (.75, .88, .66), .02, coat=1., emit=(.8, .9, .6), es=.15)
    DP = K.prim("uv_sphere", "dp", dm, None, segments=30, ring_count=20)
    n = 70
    SPL = W.Dots(n, (.84, .92, .66), .5, "spl")
    r_ = np.random.default_rng(3).random((n, 4))
    SN = [X.patch(scale=(.16, .13, .06), segments=30, ring_count=18) for _ in range(3)]
    A.key(1.05, (0, .2, 1.4))
    HT = T.w(0) + .18

    def anim(t, lt, u):
        k = seg(t, HT, HT + .16)
        bu(T, t, lt, b, .0, .40, .0, z=h(0, .4), look=(0, lerp(.1, .5, k) * (1 - seg(u, .55, .7))), wide=lerp(.2, 1.1, k), brow=lerp(-.2, 1, k), tilt=lerp(.12, 0, k) + .05 * math.sin(26 * (t - HT)) * math.exp(-5 * max(0, t - HT)) * (t > HT), arms=(lerp(.8, 1.9, k), lerp(.8, 1.9, k)), blink=9 if t > HT else .09)
        bpy.context.view_layer.update()
        hd = bpy.data.objects["b_head"].matrix_world
        P = hd @ Vector((0, -.34, -.02))
        f = max(0, HT - t)
        DP.location = P + Vector((0, 0, 2.6 * f + .03))
        s = .026 if t < HT else 1e-4
        DP.scale = (s, s, s * 1.35)
        a, d_ = 6.28 * r_[:, 0], max(0, t - HT)
        SPL.set(np.column_stack([P.x + 1.1 * d_ * np.cos(a) * r_[:, 1], P.y - .05 + .9 * d_ * np.sin(a) * r_[:, 1], P.z + 1.4 * d_ * r_[:, 2] - 4 * d_ * d_]), (.004 + .009 * r_[:, 3]) * (0 < d_ < .7) + 1e-6)
        for i, o in enumerate(SN):
            g = max(0, t - HT - .10 - .12 * i)
            q = hd @ Vector((-.16 + .16 * i, .02, .43))
            o.location = q + Vector(((i - 1) * .9 * g, -.35 * g, -4 * g * g))
            o.rotation_euler = (3 * g, 2 * g, 0)
        cam((lerp(-.45, .30, ease(u)), lerp(-1.15, -1.35, u), lerp(2.05, 1.40, ease(seg(u, .05, .6)))), (0, .3, lerp(1.45, 1.28, u)), 26, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_spring(S, T):
    """It is spring. Ziad lifts the last leaf like a blanket: the groom, wet, the ice only a thin film; Ziad snaps his fingers... the camera falls at the frog's breast and into the dark."""
    h = X.wood("bare", "wmorn", 1., 43, trees=11, clear=2.2, near=4.6)
    q = random.Random(3)
    for i in range(16):
        a, r = q.uniform(0, 6.28), q.uniform(1.0, 2.6)
        X.patch(loc=(r * math.cos(a), .6 + r * math.sin(a), h(r * math.cos(a), .6 + r * math.sin(a))), scale=(q.uniform(.2, .5), q.uniform(.2, .4), .05), segments=34, ring_count=18)
    heap((0, .28), h, 5, 34)
    F = X.Frog((0, .0, h(0, 0) + .02), .15, .80)
    LF = X.leaf(None, (0, 0, 0), .26, 1, seed=3)
    z = X.ziad((-.62, .55, h(-.6, .5) - .40), .75, cap=False)
    b = X.burghi(wool=True)
    A.key(1.1, (0, .1, .6))

    def anim(t, lt, u):
        k = ease(seg(u, .08, .34))
        F.set(ice=.75, breathe=0)
        LF.location = (lerp(0, -.30, k), lerp(-.02, .05, k), h(0, 0) + lerp(.33, .62, k))
        LF.rotation_euler = (PI, lerp(.36, 1.2, k), PI / 2 + .3)
        zi(T, t, z, (lerp(.20, .30, k), lerp(-.42, -.26, k), lerp(.74, .98, k), .3, .3), (-.22, -.24, .92, .2, .4), 1, yaw=.0, pitch=.25, brows=.5, blink=lt - 1.3)
        bu(T, t, lt, b, .72, .62, -.5, z=h(.7, .6) - .45, look=(-.4, -.4), wide=.9, brow=.8, tilt=.05 * math.sin(lt * 3), arms=(1.5, 1.2), blink=9)
        g = ease(seg(u, .55, 1.)) ** 1.5
        cam((lerp(lerp(-.55, .40, ease(seg(u, 0, .6))), .03, g), lerp(-1.75, -.36, g), lerp(.95, h(0, 0) + .15, g)), (0, lerp(.25, .0, g), lerp(.55, h(0, 0) + .13, g)), 23, roll=lerp(-.05, .12, u))
        return {}
    return anim


def lampwalk():
    """The lantern in Burghi's hand: the only light."""
    CL, LL, fl = X.candlelamp((0, 0, 0), watt=70, s=1.1)
    return CL, LL


def s_black(S, T):
    """A dark city, and not a sound. The street of round houses, all lamps out, ice as high as the knee; far back a small lantern comes, two figures; their shadows run over the walls."""
    X.inside(.32)
    C_ = X.City((9, 8), seed=4, street=1.25)
    z = X.ziad((0, 0, 0), 0, cap=False)
    b = X.burghi()
    CL, LL = lampwalk()

    def anim(t, lt, u):
        C_.set(t, 0, 1., 1., es=0)
        y = lerp(6.0, 3.0, u)
        g = math.sin(lt * 5)
        z.location, z.rotation_euler = (-.38, y + .2, .03 + .015 * abs(g)), (0, 0, .1 * math.sin(lt * 1.6))
        zi(T, t, z, (.26, -.20, .98 + .04 * g, .2, .3), (-.26, -.20, .98 - .04 * g, .2, .3), 1, yaw=.4 * math.sin(lt * 1.5), pitch=.02, brows=.5, blink=9)
        bu(T, t, lt, b, .38, y, .15 * math.sin(lt * 1.3), z=0, look=(.6 * math.sin(lt * 2), .1), wide=.9, brow=.7, tilt=.05 * g, arms=(1.2, 1.75), blink=lt - 1.4)
        bpy.context.view_layer.update()
        CL.location = claw(1) + Vector((.04, -.05, -.39))
        CL.rotation_euler = (0, .10 * g, 0)
        LL.data.energy = 85
        cam((lerp(-.55, .30, ease(u)), lerp(-.9, -.4, u), lerp(.42, 1.0, ease(u))), (lerp(.05, .0, u), 4, lerp(.85, .95, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_wait(S, T):
    """Wait. Here the thaw begins. Ziad, finger up, listens; beside him one ice spear grows clear, drips, sinks into itself; a first thread of water runs down the street, shining, towards the great square."""
    X.inside(.55)
    C_ = X.City((9, 8), seed=5, street=1.4)
    z = X.ziad((0, 0, 0), 0, cap=False)
    ic = K.pbr("icw", (.62, .84, .66), .03, coat=1., alpha=.8, emit=(.5, .8, .6), es=.06)
    SP = [(K.prim("cone", "sp", ic, None, loc=(.55 + .16 * i, .05 + .14 * (i % 2), 0), rot=(.10 * (i - 1), .16 * (i - 1), 0), radius1=.10, radius2=.006, depth=1., vertices=8), .75 - .14 * abs(i - 1), i) for i in range(4)]
    wa = K.pbr("wat", (.60, .56, .24), .03, coat=1., emit=(1, .62, .18), es=.10)
    RV = K.tube("rv", [(.70 - .10 * i + .16 * math.sin(i * 1.7), .0 + .75 * i, .035) for i in range(14)], .060, wa, None)
    RV.scale.z = .5
    dm = K.pbr("dpw", (.75, .88, .66), .02, coat=1., emit=(.8, .9, .6), es=.15)
    DP = [K.prim("uv_sphere", "dp", dm, None, segments=18, ring_count=12) for _ in range(9)]
    LL = K.light("POINT", (.1, -.5, .55), 26, (1, .60, .24), .2)
    A.key(.6, (0, .3, 1.1))

    def anim(t, lt, u):
        C_.set(t, 0, 1. - .3 * u, 1., es=0)
        k = ease(seg(u, .25, 1.))
        for o, l, i in SP:
            h_ = l * (1 - .62 * k)
            o.scale = (1 + .5 * k, 1 + .5 * k, h_)
            o.location.z = h_ / 2 - .02
        RV.data.bevel_factor_end = max(.002, .95 * ease(seg(u, .35, 1.)))
        for j, d in enumerate(DP):
            f = (lt * 1.1 + j / 9) % 1
            i = j % 4
            h_ = SP[i][1] * (1 - .62 * k)
            d.location = (.55 + .16 * i + .05 * math.cos(j), -.03 + .14 * (i % 2), max(.02, h_ * (1 - f * f)))
            d.scale = (.014, .014, .019)
        g = math.sin(lt * 1.7)
        z.location, z.rotation_euler = (-.30, .35, 0), (0, 0, .25)
        zi(T, t, z, (.20, -.32, lerp(1.25, 1.50, ease(seg(u, .0, .2))), .1, .1), (-.24, -.26, 1.02 + .02 * g, .2, .4), 1, yaw=lerp(.0, .5, ease(seg(u, .3, .5))), pitch=lerp(.0, .15, seg(u, .3, .5)), brows=.8, blink=lt - 1.1)
        LL.location = (.35, -.55, .6)
        cam((lerp(-.6, .35, ease(u)), lerp(-1.65, -1.45, u), lerp(1.35, .95, ease(u))), (lerp(.0, .22, u), .5, lerp(1.22, .80, ease(u))), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_melt(S, T):
    """Ice creaks. The great heart, white, full of needles; the needles go one after the other and run down as water, the colour comes back from the top; silence... and then, boom: once."""
    place(.7)
    H = X.Heart((0, 3.2, 2.0), 1.35, needles=150)
    st = side(5, (3, 5), 2.9, 2.4)
    n = 150
    D_ = W.Dots(n, (.86, .90, .60), .5, "wd")
    r_ = np.random.default_rng(5).random((n, 5))
    wa = K.pbr("wat", (.30, .30, .13), .02, coat=1., bump=.2, bscale=5)
    PO = K.prim("cylinder", "po", wa, None, loc=(0, 2.9, .012), radius=1., depth=.02, vertices=90)
    B = beats(T)
    KEY = K.light("AREA", (-3, -2, 5.5), 260, (1, .72, .40), 2., (0, 3, 2))
    KEY.visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .0, .72))
        b = X.pump(t, B)
        H.set(b, 1 - k, .03 + .75 * b)
        st(lambda r, d: .03 + .25 * b)
        f = (lt * (.5 + .4 * r_[:, 4]) + r_[:, 0]) % 1
        a = 6.28 * r_[:, 1]
        z_ = lerp(3.0, .05, f ** 1.6)
        rr = 1.05 * np.sqrt(np.clip(1 - ((z_ - 2.2) / 2.1) ** 2, .02, 1))
        D_.set(np.column_stack([rr * np.cos(a), 3.2 + .9 * rr * np.sin(a), z_]), (.012 + .018 * r_[:, 3]) * math.sin(PI * min(1, .08 + u * 1.15)) + 1e-6)
        PO.scale = (.5 + 1.7 * k, .4 + 1.1 * k, 1)
        q = .05 * b
        cam((lerp(-1.6, .7, ease(u)), lerp(-1.9, -.7, ease(u)) - q, lerp(.8, 1.5, u)), (0, 3.2, lerp(1.7, 1.95, u)), 24, roll=lerp(-.05, .04, u) + .3 * q)
        return {}
    return anim


def s_what(S, T):
    """What is that?! In the puddle at Burghi's wheel a ring runs out; he jumps, hat in the air, lands in Ziad's arms... no: on Ziad's foot; both stare up."""
    place(.8)
    st = side(6, (4, 5), 2.2, 2.4)
    b = X.burghi()
    z = X.ziad((0, 0, 0), 0, cap=False)
    wa = K.pbr("wat", (.10, .15, .09), .02, coat=1.)
    K.prim("cylinder", "po", wa, None, loc=(.25, .0, .012), scale=(1.25, .7, 1), radius=1., depth=.02, vertices=90)
    RG = [K.prim("torus", "rg", K.pbr("rgm", (.5, .5, .24), .05, coat=1., emit=(1, .7, .3), es=.10), None, loc=(.25, .0, .024), major_radius=1., minor_radius=.012, major_segments=100, minor_segments=8) for _ in range(4)]
    LP = K.light("AREA", (0, -3.2, 3.2), 0, (1, .42, .12), 2.4, (0, .4, 1.))
    LP.visible_glossy = False
    A.key(.95, (0, .3, 1.1))
    t0 = beats(T)[0]

    def anim(t, lt, u):
        g = t - t0
        for i, o in enumerate(RG):
            f = (g * .8 + .25 * i) % 1.
            o.scale = (1.15 * f + .01, .64 * f + .01, 1)
            o.hide_render = False
        LP.data.energy = 160 * math.exp(-3.0 * max(0, g - .1))
        j = math.sin(PI * seg(u, .02, .32))
        st(lambda r, d: .05)
        bu(T, t, lt, b, .35, .30, -.1, z=.42 * j, look=(0, .5), wide=1.15, brow=1, tilt=.12 * math.sin(20 * u) * (1 - u), arms=(2.3, 2.3) if u < .4 else (1.7 + .2 * math.sin(lt * 25), 1.7), blink=9)
        z.location, z.rotation_euler = (-.42, .42, 0), (0, 0, .2)
        k = ease(seg(u, .1, .35))
        zi(T, t, z, (.30, -.24, lerp(1.0, 1.30, k), .1, .1), (-.30, -.24, lerp(1.0, 1.22, k), .1, .1), 1, yaw=.05, pitch=-.16 * k, brows=1, blink=lt - .9)
        cam((lerp(-.5, .55, ease(u)), lerp(-1.9, -1.75, u), lerp(.42, .75, ease(u))), (lerp(.05, .0, u), .3, lerp(.85, 1.0, u)), 21, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_boom(S, T):
    """Boom... boom... boom. Near: the front of the heart fills the frame, dark red like coals; with every beat it twists, glows from within, throws the last ice off as sparks; the camera is hit by each."""
    place(.6)
    H = X.Heart((0, 2.4, 1.6), 1.25, needles=60)
    st = side(7, (3, 5), 2.6, 2.4)
    n = 170
    D_ = W.Dots(n, (.88, .92, .62), 1.2, "sp")
    r_ = np.random.default_rng(6).random((n, 5))
    B = beats(T)
    KEY = K.light("AREA", (-2.6, -1.6, 4.), 170, (1, .72, .40), 1.6, (0, 2.4, 1.6))
    KEY.visible_glossy = False

    def anim(t, lt, u):
        b = X.pump(t, B)
        H.set(b, .22 * (1 - u), .04 + .8 * b)
        st(lambda r, d: .04 + .5 * b)
        l = max([x for x in B if x <= t] or [0])
        d_ = t - l
        a, q = 6.28 * r_[:, 0], r_[:, 1] * 2 - 1
        rr = 1.05 * np.sqrt(np.clip(1 - q * q, .05, 1))
        v = 1.2 + 1.8 * r_[:, 2]
        D_.set(np.column_stack([(rr + v * d_) * np.cos(a), 2.4 - np.abs((.9 * rr + v * d_) * np.sin(a)), 1.6 + 1.3 * q + .5 * d_ - 2.2 * d_ * d_]), (.006 + .016 * r_[:, 3]) * max(0, 1 - d_ / .8) + 1e-6)
        q_ = math.exp(-7 * d_) * (d_ > 0)
        cam((lerp(.9, -.7, ease(u)), lerp(-1.7, -1.2, u) - .10 * q_, lerp(1.05, 1.5, u)), (0, 2.4, 1.62), 24, roll=lerp(.05, -.05, u) + .03 * q_ * math.sin(40 * d_))
        return {}
    return anim


def s_first(S, T):
    """His heart! The heart beats first! Ziad with both arms up before it; warm light washes over the square in waves; Burghi dances the beat."""
    place(.95)
    H = X.Heart((0, 3.6, 2.1), 1.35, needles=0)
    st = side(8, (4, 6), 2.7, 2.6)
    z = X.ziad((0, 0, 0), 0, cap=False)
    b = X.burghi()
    B = beats(T)
    A.key(.95, (0, .3, 1.2))

    def anim(t, lt, u):
        p = X.pump(t, B)
        H.set(p, 0, .06 + .6 * p)
        st(lambda r, d: .05 + .5 * p * (d < 5))
        k = ease(seg(u, .0, .22))
        z.location, z.rotation_euler = (-.45, .45, .03 * p), (0, 0, .15 + .1 * math.sin(lt * 2))
        zi(T, t, z, (.40, -.22, lerp(1.05, 1.62, k), .0, .0), (-.46, -.20, lerp(1.05, 1.60, k), .0, .0), 1, yaw=.05, pitch=-.06, brows=1, blink=lt - 1.2)
        bu(T, t, lt, b, .48, .40, .3 * math.sin(lt * 3.4), z=.10 * p, look=(0, .1), wide=.9, brow=1, tilt=.12 * math.sin(lt * 6.8), arms=(1.9 + .6 * p, 2.5 - .6 * p), blink=9)
        cam((lerp(.8, -.6, ease(u)), lerp(-2.2, -2.5, u), lerp(.85, 1.25, u)), (0, 1.0, lerp(1.30, 1.42, u)), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_who(S, T):
    """And who woke it? Burghi, detective, finds at the side of the heart a bell on a long cord; the cord still swings; he looks along it, up, down: nobody holds it."""
    place(.95)
    H = X.Heart((1.35, 2.3, 1.75), 1.15, needles=0, rot=.25)
    st = side(9, (3, 5), 3.4, 3.2)
    b = X.burghi()
    BL = K.empty("bl", (-.05, 1.15, 2.35))
    V.lathe("bl", [(0, .16), (.05, .155), (.075, .11), (.09, .03), (.13, -.03), (.125, -.035), (.08, .02), (0, .10)], X.BRASS(), BL, n=60)
    K.prim("uv_sphere", "bl", X.INK(), BL, loc=(0, 0, -.03), radius=.028, segments=20, ring_count=14)
    K.tube("bl", [(-.05, 1.15, 2.5), (.1, 1.3, 2.9), (.6, 1.8, 3.3)], .02, X.WALN(), None)
    CD = K.tube("cd", [(0, 0, 0)] * 7, .012, mat("cdm", (.62, .30, .05), .9), None)
    TS = K.prim("cone", "cd", mat("cdm", (.62, .30, .05), .9), None, radius1=.045, radius2=.015, depth=.12, vertices=20)
    LN = K.empty("mg", (0, 0, 0))
    K.prim("torus", "mg", X.BRASS(), LN, rot=(PI / 2, 0, 0), major_radius=.12, minor_radius=.014, major_segments=50)
    X.thin(K.prim("cylinder", "mg", K.pbr("mgg", (.85, .95, .75), .02, coat=1., alpha=.12), LN, rot=(PI / 2, 0, 0), radius=.115, depth=.01, vertices=50))
    K.tube("mg", [(0, 0, -.12), (0, 0, -.30)], .016, X.WALN(), LN)
    B = beats(T)
    A.key(1., (0, .3, 1.2))

    def anim(t, lt, u):
        p = X.pump(t, B)
        H.set(p, 0, .06 + .55 * p)
        st(lambda r, d: .05 + .4 * p)
        sw = .42 * math.sin(lt * 4.2) * math.exp(-.35 * lt)
        BL.rotation_euler = (0, .7 * sw, 0)
        P = [(-.05 + 1.35 * sw * f ** 1.5, 1.15, 2.32 - 1.35 * f) for f in np.linspace(0, 1, 7)]
        A.pts(CD, P)
        TS.location, TS.rotation_euler = P[-1], (0, -.6 * sw, 0)
        k = ease(seg(u, .35, .55))
        bu(T, t, lt, b, -.62, .55, lerp(.9, .15, seg(u, .7, .85)), z=0, look=(.5, lerp(-.2, .6, k)), wide=.9, brow=lerp(.2, 1, k), tilt=lerp(.02, -.10, k), arms=(1.0, 2.0), blink=lt - 1.4)
        bpy.context.view_layer.update()
        LN.location = claw(1) + Vector((.02, -.06, .26))
        cam((lerp(.55, -.45, ease(u)), lerp(-1.8, -1.6, u), lerp(1.0, 1.2, u)), (lerp(-.08, .02, u), .9, lerp(1.25, 1.55, ease(u))), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_nobody(S, T):
    """Nobody knows. Ziad sits down on the lowest step, chin in hand, the beating light on his face; the heart stands on its head in the water before him."""
    place(.7)
    H = X.Heart((0, 3.4, 2.05), 1.3, needles=0)
    st = side(10, (4, 5), 2.8, 2.4)
    wa = K.pbr("wat", (.05, .08, .05), .01, coat=1.)
    K.prim("cylinder", "po", wa, None, loc=(0, .4, .012), scale=(3.0, 2.2, 1), radius=1., depth=.02, vertices=100)
    z = X.ziad((0, 0, 0), 0, cap=False)
    LP = K.light("AREA", (.3, 1.6, 2.2), 0, (1, .40, .10), 1., (0, .3, 1.2))
    B = beats(T)
    A.key(.9, (0, .3, 1.2))

    def anim(t, lt, u):
        p = X.pump(t, B)
        H.set(p, 0, .06 + .6 * p)
        LP.data.energy = 60 * p
        st(lambda r, d: .05 + .4 * p)
        g = math.sin(lt * 1.6)
        k = ease(seg(u, .15, .45)) * (1 - .4 * seg(u, .75, 1))
        z.location, z.rotation_euler = (-.08, .20, 0), (0, 0, .12 * g)
        zi(T, t, z, (.44, -.22, lerp(1.0, 1.26, k), .0, .6), (-.46, -.22, lerp(1.0, 1.26, k), .0, .6), 1, yaw=.12 * g, pitch=-.03, tilt=.12 * k, brows=1, blink=lt - .8)
        cam((lerp(-.7, .5, ease(u)), lerp(-1.95, -1.7, u), lerp(.45, .75, u)), (0, .8, lerp(1.10, 1.22, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_scholars(S, T):
    """Nobody?! Not even the scientists? Burghi spins round to a row of five small scholars with magnifying glasses, a ladder, a stethoscope as long as a hose on the heart; all five shrug at the same moment."""
    place(1.)
    H = X.Heart((0, 2.9, 1.95), 1.25, needles=0)
    st = side(11, (3, 5), 3.0, 2.6)
    G = []
    for i, (x, y, c) in enumerate(((-1.25, 1.35, .40), (-.62, 1.15, .62), (.02, 1.3, .46), (.66, 1.15, .52), (1.28, 1.35, .60))):
        m = A.Man((x, y, 0), .25 * -x, (.62, .56, .38), hat=("scarf" if i == 3 else None), beard=((.42, .40, .30), None, (.16, .08, .03), None, (.30, .13, .04))[i], glasses=i % 2 == 0, skin=(c, c * .55, c * .33), s=.80, pants=(.05, .16, .10))
        G.append(m)
    K.tube("hs", [(.02, 1.05, .95), (.35, .85, .35), (.5, 1.4, .2), (.3, 2.0, .9), (.1, 2.05, 1.6)], .02, X.INK(), None)
    b = X.burghi()
    B = beats(T)
    A.key(1.05, (0, .6, 1.1))

    def anim(t, lt, u):
        p = X.pump(t, B)
        H.set(p, 0, .06 + .55 * p)
        st(lambda r, d: .05 + .4 * p)
        k = ease(seg(u, .48, .62))
        for i, m in enumerate(G):
            s = math.sin(lt * 2.4 + i * 1.3)
            m.arm(-1, (lerp(-.22, -.46, k), -.30, lerp(1.0 + .05 * s, 1.22, k)))
            m.arm(1, (lerp(.20, .46, k), -.30, lerp(1.1 - .05 * s, 1.22, k)))
            m.E.location.z = .05 * k * math.sin(PI * seg(u, .48, .62))
            m.H.rotation_euler = (0, .16 * k * (1 if i % 2 else -1), lerp(.3 * s, 0, k))
            m.look(0, .2 * (1 - k), .1 if (lt + .6 * i) % 2.5 < .1 else 1, .5 * k)
        bu(T, t, lt, b, lerp(-1.55, -1.40, u), .25, lerp(-.1, PI - .9, ease(seg(u, .12, .36))), z=0, look=(0, .1), wide=1, brow=1, tilt=.05 * math.sin(lt * 5), arms=(1.8, 1.8), blink=9)
        cam((lerp(-.9, .9, ease(u)), lerp(-2.3, -2.0, u), lerp(1.55, 1.75, u)), (lerp(-.08, .05, u), 1.0, lerp(1.02, 1.05, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_mark(S, T):
    """Not even the scientists. The last drops of ice rise from the ground, amber in the light of the beats, gather in the air before the heart and form a question mark, Arabic, with a dot that falls into place."""
    place(.6)
    H = X.Heart((0, 5.2, 2.2), 1.3, needles=0)
    st = side(12, (4, 5), 3.0, 2.6)
    n = 300
    r_ = np.random.default_rng(8).random((n, 5))
    q_ = np.array(qmark(238)[:230]) * .72
    Q3 = np.zeros((n, 3))
    Q3[:230] = np.column_stack([q_[:, 0], 0 * q_[:, 0], q_[:, 1] - .28])
    d = np.random.default_rng(9).normal(size=(70, 3))
    Q3[230:] = d / np.linalg.norm(d, axis=1)[:, None] * .075 * np.cbrt(np.random.default_rng(2).random((70, 1))) + np.array([0, 0, -.68])
    Q3[:230] += .035 * (r_[:230, :3] - .5) * 2
    D_ = W.Dots(n, (.95, .34, .02), .5, "qm")
    B = beats(T)
    LQ = K.light("POINT", (0, .4, 1.4), 0, (1, .52, .16), .3)

    def anim(t, lt, u):
        p = X.pump(t, B)
        H.set(p, 0, .05 + .5 * p)
        st(lambda r, d: .04 + .3 * p)
        k = np.clip((u - .03 - .22 * r_[:, 0]) / .32, 0, 1)
        k = k * k * (3 - 2 * k)
        P0 = np.column_stack([5 * (r_[:, 1] - .5), 3.6 * r_[:, 2] - .6, .05 + .1 * r_[:, 3]])
        sw = .04 * np.sin(lt * 3 + 9 * r_[:, 4])
        P1 = np.column_stack([1.08 * Q3[:, 0], .8 + Q3[:, 1] + sw, 1.52 + 1.08 * Q3[:, 2]])
        an = 3 * (1 - k)
        P = P0 + (P1 - P0) * k[:, None] + np.column_stack([.5 * np.sin(PI * k) * np.cos(an + 6 * r_[:, 4]), .3 * np.sin(PI * k) * np.sin(an), .3 * np.sin(PI * k)])
        D_.set(P, (.016 + .017 * r_[:, 3]) * (1 + .25 * p))
        LQ.data.energy = 26 * u + 16 * p
        cam((lerp(.9, -.35, ease(u)), lerp(-2.0, -1.7, u), lerp(.65, 1.2, u)), (0, 1.2, lerp(1.10, 1.42, u)), 23, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_waits(S, T):
    """A question that waits for the one who answers it. A small empty stool of brass before the great beating heart, a pencil and an open notebook on it; Ziad's hand puts a lamp beside it; he looks into the lens."""
    place(.8)
    H = X.Heart((-.95, 3.8, 2.0), 1.3, needles=0)
    st = side(13, (4, 5), 3.2, 2.8)
    K.prim("cylinder", "sl", X.WALN(), None, loc=(.48, .10, .60), radius=.27, depth=.05, vertices=70, bevel=.015)
    for i in range(3):
        a = i * 2.09 + .4
        K.tube("sl", [(.48 + .15 * math.cos(a), .10 + .15 * math.sin(a), .59), (.48 + .24 * math.cos(a), .10 + .24 * math.sin(a), 0)], .022, X.BRASS(), None)
    NB = K.empty("nb", (.44, .06, .632))
    NB.rotation_euler.z = -.25
    for s in (-1, 1):
        K.prim("cube", "nb", X.CREAM(), NB, loc=(s * .082, 0, .010), rot=(0, -s * .10, 0), scale=(.080, .105, .008), size=2, bevel=.004)
    K.prim("cylinder", "nb", X.AMB(), NB, loc=(.06, -.02, .034), rot=(PI / 2, 0, .7), radius=.009, depth=.17, vertices=14)
    CL, LL, fl = X.candlelamp((0, 0, 0), watt=26, s=.75)
    z = X.ziad((0, 0, 0), 0, cap=False)
    B = beats(T)
    A.key(.95, (0, .2, 1.1))

    def anim(t, lt, u):
        p = X.pump(t, B)
        H.set(p, 0, .06 + .55 * p)
        st(lambda r, d: .05 + .4 * p)
        k = ease(seg(u, .10, .42))
        q = ease(seg(u, .50, .70))
        L_ = (lerp(lerp(.20, .52, k), .24, q), lerp(-.26, lerp(-.42, -.24, q), k), lerp(1.15, lerp(.98, 1.05, q), k))
        z.location, z.rotation_euler = (-.12, .42, 0), (0, 0, .12)
        zi(T, t, z, (*L_, .2, .3), (-.24, -.24, 1.02, .2, .4), 1, yaw=lerp(.35, -.05, q), pitch=lerp(.20, .0, q), brows=.7, blink=lt - 1.)
        c = Vector((.12 + .30 * k, .06, lerp(.80, .632, k)))
        CL.location = c + Vector((.22 * k + .02, .08, 0)) if k > 0 else c
        cam((lerp(.85, -.25, ease(u)), lerp(-1.75, -1.55, u), lerp(1.35, 1.15, u)), (lerp(.18, .10, u), .4, lerp(.98, 1.08, u)), 22, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_lamps(S, T):
    """Lamps light up, street after street. The camera flies up over the round houses; from the heart outwards ring after ring turns gold, to the edge of the world; the ice in the streets is gone, the water carries the light."""
    X.inside(.55)
    C_ = X.City((13, 12), seed=8, street=.9, y0=1.4)
    H = X.Heart((0, 1.0, 1.6), .95, needles=0)
    B = beats(T)

    def anim(t, lt, u):
        p = X.pump(t, B)
        H.set(p, 0, .08 + .6 * p)
        C_.set(t, ease(seg(u, .02, .85)), .25 * (1 - u), .8, es=1.5)
        cam((lerp(-.8, 1.8, ease(u)), lerp(-3.0, -5.5, ease(u)), lerp(1.6, 5.6, ease(u))), (0, lerp(2.5, 6.0, u), lerp(1.3, .3, u)), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_morning(S, T):
    """Light in all the houses! Good morning, city! Burghi raises his hat to the left, to the right; from the doors come small amber workers, stretch, throw caps; the street is a fair."""
    X.inside(1.)
    C_ = X.City((9, 8), seed=9, street=1.75, y0=1.8)
    b = X.burghi()
    DR = [X.Drop((x, y, 0), a, s) for x, y, a, s in ((-.95, .35, .4, .62), (.98, .30, -.4, .70), (-1.35, 1.35, .3, .66), (1.40, 1.45, -.4, .60), (-.62, 1.9, .1, .62), (.70, 2.2, -.1, .66))]
    n = 140
    D_ = W.Dots(n, (1, .56, .10), 1., "cf")
    r_ = np.random.default_rng(3).random((n, 5))
    A.key(1.2, (0, .3, 1.))

    def anim(t, lt, u):
        C_.set(t, 1., 0, .75, es=1.3)
        g = math.sin(lt * 6.5)
        bu(T, t, lt, b, .05, .42, .35 * math.sin(lt * 2.4), z=.05 * abs(g), look=(.3 * math.sin(lt * 2.4), .1), wide=.9, brow=1, tilt=.10 * g, arms=(2.5 + .25 * g, 2.5 - .25 * g), blink=lt - 1.2)
        for i, d in enumerate(DR):
            s = math.sin(lt * 7 + i)
            d.set(t + .2 * i, .5 + .5 * abs(s), (.3 * s, .3), (.34, -.05, .80 + .08 * s), (-.34, -.05, .80 - .08 * s), bob=1.6)
        f = (lt * .4 + r_[:, 0]) % 1
        D_.set(np.column_stack([4.4 * (r_[:, 1] - .5) + .1 * np.sin(4 * f + 9 * r_[:, 3]), 3.4 * r_[:, 2] - .3, .1 + 2.5 * f]), (.007 + .012 * r_[:, 3]) * np.sin(PI * f) + 1e-6)
        cam((lerp(-1.0, .6, ease(u)), lerp(-2.3, -2.6, u), lerp(.55, 1.35, ease(u))), (0, .7, lerp(.92, .95, u)), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim
