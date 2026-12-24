"""FILM 23, scene 7: the last beat.

Lines: 0 B Ziad... what is this sound? | 1 Z this is his heart. The last one to freeze | 2 B it is slowing down! | 3 Z yes. Its time has come | 4 B do something! | 5 Z nothing can be done. Count with me. One... (boom, boom, a long pause, boom) |
6 B two... come on, beat! (nothing) | 7 B Ziad? Where is the third beat? | 8 Z it will not come tonight | 9 B did he... die? | 10 Z no. He stopped... and waited. And that is the secret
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
SOURCES = [(1, 1, "National Park Service")]


def beats(T):
    """When the great heart beats (the sound uses the same list): slower and slower, the last one just before line 6."""
    w, e = T.w, T.we
    B, t, d = [], .25, 1.05
    while t < e(5) - .6:
        B.append(t)
        t += d
        d *= 1.075
    B = [b for b in B if b < w(5) - .1]
    return B + [w(5) + .55 * (e(5) - w(5)), e(5) + .25, w(6) - .55]


def shots(T):
    w, e = T.w, T.we
    m10 = w(10) + (e(10) - w(10)) * .52
    return [dict(t0=0, f=live(s_tremble)), dict(t0=w(0) - .3, f=live(s_sound)), dict(t0=w(1) - .3, f=live(s_heart)), dict(t0=w(2) - .3, f=live(s_slow)), dict(t0=w(3) - .3, f=live(s_time)), dict(t0=w(4) - .3, f=live(s_do)), dict(t0=w(5) - .3, f=live(s_count)), dict(t0=e(5) + .1, f=live(s_near)),
            dict(t0=w(6) - .25, f=live(s_two)), dict(t0=e(6) + .1, f=live(s_dark)), dict(t0=w(7) - .3, f=live(s_third)), dict(t0=w(8) - .3, f=live(s_night)), dict(t0=w(9) - .3, f=live(s_died)), dict(t0=w(10) - .3, f=live(s_stop)), dict(t0=m10, f=live(s_ember))]


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


def place(k=1., ground=True):
    """The great square before the heart: ice floor, low houses at the sides."""
    X.inside(k)
    if ground:
        K.prim("cube", "gp", K.pbr("gpi", (.26, .42, .30), .08, coat=1., bump=.3, bscale=1.6, col2=(.46, .60, .44), cscale=.6), None, loc=(0, 10, -.05), scale=(30, 14, .05), size=2)


def side(seed=1, n=(4, 6), out=3.0, y0=2.):
    """Round houses left and right of the square; set(t, k) turns their lamps."""
    q = random.Random(seed)
    sh = K.pbr("x_cel", (.60, .70, .40), .05, coat=1., alpha=.20, emit=(.6, .6, .2), es=.04)
    sy = K.pbr("x_syr", (.72, .27, .016), .10, coat=1., alpha=.45, emit=(1, .30, .012), es=.12)
    ring = K.pbr("x_crg", (.30, .52, .32), .3, coat=.8)
    H, ic = [], X.ICE()
    for sd in (-1, 1):
        for j in range(n[1]):
            for i in range(n[0]):
                r = q.uniform(.5, .72)
                p = (sd * (out + 1.6 * i + .5 * (j % 2) + q.uniform(-.2, .2)), y0 + 1.6 * j + q.uniform(-.2, .2), r * .8)
                o1 = K.prim("uv_sphere", "sd", sh, None, loc=p, scale=(r, r, r * .92), segments=36, ring_count=24)
                o2 = K.prim("uv_sphere", "sd", sy, None, loc=p, scale=(r * .94, r * .94, r * .86), segments=32, ring_count=20)
                X.thin(o1, o2)
                K.prim("torus", "sd", ring, None, loc=(p[0], p[1], .13), major_radius=r * .7, minor_radius=.06, major_segments=40)
                m = K.pbr("sdn%d" % len(H), (.45, .12, .016), .4, coat=.6, emit=(1, .27, .02), es=.6)
                K.prim("uv_sphere", "sd", m, None, loc=(p[0], p[1] - .05, p[2] + .04), radius=r * .30, segments=24, ring_count=16)
                H.append((m, q.random(), math.hypot(p[0], p[1])))
                for _ in range(3):
                    a, l = q.uniform(0, 6.28), q.uniform(.15, .5)
                    K.prim("cone", "sd", ic, None, loc=(p[0] + (r + .15) * math.cos(a), p[1] + (r + .15) * math.sin(a), l * .4), rot=(q.uniform(-.3, .3), q.uniform(-.3, .3), 0), radius1=.06, radius2=.003, depth=l, vertices=6)

    def set_(fn):
        for m, r, d in H:
            next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs["Emission Strength"].default_value = fn(r, d)
    return set_


def s_tremble(S, T):
    """Boom... The street of glass and gold. At every beat a ring of light runs through it; lamps flare; the needles of ice hum; a drop falls from a tap."""
    X.inside(.9)
    C_ = X.City(seed=21)
    BE = beats(T)

    def anim(t, lt, u):
        p = X.pump(t, BE)
        C_.set(t, 1.1, 1., 1., es=.85 + .55 * p)
        d = max([b for b in BE if b <= t] or [-9])
        for E, m, s, r, ph, ds in C_.C:
            w_ = math.exp(-((ds - 9 * (t - d)) / 1.1) ** 2)
            E.scale = (1 + .05 * w_,) * 3
            next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs["Emission Strength"].default_value = .55 + .9 * w_
        cam((lerp(-.5, .30, ease(u)), lerp(-1.5, -.2, u), lerp(.6, .85, u) + .012 * p), (0, 4.5, lerp(.75, .95, u)), 19, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_sound(S, T):
    """What is this sound? Burghi freezes on one spot, only his eyes go round; his bow tie hops at every beat; Ziad already looks up over the roofs."""
    X.inside(1.)
    C_ = X.City(seed=22)
    b = X.burghi()
    z = X.ziad((0, 0, 0), 0)
    A.key(1.05, (0, .5, 1.2))
    BE = beats(T)

    def anim(t, lt, u):
        p = X.pump(t, BE)
        C_.set(t, 1.1, 1., 1., es=.75 + .5 * p)
        bu(T, t, lt, b, .32, .42, -.10, z=.05 * p, look=(.75 * math.sin(lt * 3.2), .15), wide=lerp(.4, 1, u), brow=.9, tilt=.03, arms=(1.45, 1.45), blink=9)
        g = math.sin(lt * 1.8)
        z.location, z.rotation_euler = (-.62, .55, 0), (0, 0, lerp(.35, -.1, u))
        zi(T, t, z, (.26, -.26, 1.04 + .01 * g, .2, .3), (lerp(-.26, -.20, u), lerp(-.25, -.32, u), lerp(1.05, 1.24, u), .1, .5), 1, yaw=lerp(.35, -.2, u), pitch=lerp(.0, -.22, u), brows=.6, blink=lt - .7)
        cam((lerp(.7, -.25, ease(u)), lerp(-1.75, -1.5, u), lerp(1.05, 1.2, u)), (lerp(-.08, -.10, u), .5, lerp(1.15, 1.18, u)), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_heart(S, T):
    """This is his heart. The camera climbs behind the two over the roofs, and there it stands above the city like a cathedral: red-brown, wet, alive, from below already white; it squeezes, and the square goes gold."""
    place(1.0)
    st = side(1, out=2.6)
    H = X.Heart((0, 9.5, 3.7), 2.55)
    b = X.burghi()
    z = X.ziad((0, 0, 0), 0)
    K.light("SPOT", (-4, 2.5, 7), 2400, (.55, 1, .72), .8, (0, 9.5, 3.5)).data.spot_size = .9
    K.light("SPOT", (5, 3.5, 6), 2600, (1, .70, .36), .8, (0, 9.5, 3.8)).data.spot_size = .9
    A.key(.7, (0, .6, 1.2))
    BE = beats(T)

    def anim(t, lt, u):
        p = X.pump(t, BE)
        H.set(p, .22 + .08 * u)
        st(lambda r, d: .45 + .5 * p)
        g = math.sin(lt * 1.6)
        z.location, z.rotation_euler = (-.42, .9, 0), (0, 0, PI - .1)
        zi(T, t, z, (.30, -.28, 1.08 + .01 * g, .2, .3), (-.27, -.24, 1.04, .2, .3), 1, yaw=.05, pitch=-.15, brows=.6, blink=9)
        bu(T, t, lt, b, .42, .95, PI + .12, look=(0, .5), wide=1, brow=1, tilt=.03, arms=(1.0, 1.0), blink=9)
        cam((lerp(.75, -.15, ease(u)), lerp(-1.6, -3.0, ease(u)), lerp(.55, 1.35, ease(u)) + .015 * p), (0, 5., lerp(2.5, 2.55, u)), 19, roll=lerp(-.06, .03, u))
        return {}
    return anim


def s_slow(S, T):
    """It is slowing down! Burghi with a stop watch as large as his head; its hand waits, waits; behind him the wall of the heart squeezes, late."""
    place(1.)
    H = X.Heart((.9, 3.6, 1.6), 1.45, rot=.3)
    b = X.burghi()
    WT = K.empty("wt", (0, 0, 0))
    K.prim("cylinder", "wt", X.BRASS(), WT, rot=(PI / 2, 0, 0), radius=.235, depth=.07, vertices=80, bevel=.014)
    K.prim("cylinder", "wt", X.CREAM(), WT, loc=(0, -.037, 0), rot=(PI / 2, 0, 0), radius=.205, depth=.004, vertices=80)
    for i in range(12):
        a = i * PI / 6
        K.prim("cube", "wt", X.INK(), WT, loc=(.18 * math.sin(a), -.042, .18 * math.cos(a)), rot=(0, a, 0), scale=(.004, .001, .015), size=2)
    K.tube("wt", [(0, 0, .235), (0, 0, .28)], .022, X.BRASS(), WT)
    HD = K.empty("hd", (0, -.045, 0), WT)
    K.prim("cube", "wt", mat("x_red", (.46, .06, .012), .5), HD, loc=(0, 0, .07), scale=(.005, .002, .09), size=2)
    K.light("SPOT", (4.0, .2, 4.5), 900, (1, .70, .36), .5, (.9, 3.5, 1.7)).data.spot_size = .9
    A.key(1.05, (0, .4, 1.2))
    BE = beats(T)

    def anim(t, lt, u):
        p = X.pump(t, BE)
        H.set(p, .35)
        bu(T, t, lt, b, -.35, .55, .10, look=(lerp(-.4, .45, seg(u, .4, .5)), lerp(-.25, .1, seg(u, .4, .5))), wide=1, brow=1, tilt=.08 * math.sin(lt * 5), arms=(1.95, 1.3), blink=9)
        bpy.context.view_layer.update()
        WT.location = claw(-1) + Vector((.02, -.06, .16))
        WT.rotation_euler = (0, .08 * math.sin(lt * 4), .15)
        HD.rotation_euler.y = 1.0 * sum(ease(seg(t, x, x + .15)) for x in BE)
        cam((lerp(-1.05, .30, ease(u)), lerp(-1.6, -1.4, u), lerp(1.05, 1.3, u)), (lerp(-.30, .0, u), .7, lerp(1.22, 1.24, u)), 22, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_time(S, T):
    """Yes. Its time has come. Ziad's face, very calm, in the light of the heart: at the beat warm from the left, then the green cold wins; snow dust sinks past."""
    place(.7)
    z = X.ziad((0, 0, 0), 0)
    side(3, n=(3, 5), out=1.8, y0=2.4)(lambda r, d: .35)
    LH = K.light("AREA", (-1.7, -.6, 1.7), 0, (1, .48, .14), 1.2, (0, .1, 1.5))
    SN = X.Fall(160, ((-2, 2), (-.6, 2.4), 2.6), seed=3)
    A.key(.55, (0, .1, 1.5), cool=(.4, 1, .78))
    BE = beats(T)

    def anim(t, lt, u):
        p = X.pump(t, BE)
        SN(t, .8)
        LH.data.energy = 14 + 130 * p
        g = math.sin(lt * 1.6)
        z.location, z.rotation_euler = (0, .1, 0), (0, 0, -.45)
        zi(T, t, z, (.26, -.26, 1.04 + .01 * g, .2, .3), (-.26, -.25, 1.03, .2, .3), 1, yaw=lerp(-.25, .15, u), pitch=lerp(-.12, .04, u), brows=.35, blink=lt - .6)
        cam((lerp(-.55, .30, ease(u)), lerp(-1.25, -1.05, u), lerp(1.42, 1.52, u)), (.0, .05, lerp(1.48, 1.50, u)), 32, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_do(S, T):
    """Do something! Burghi pushes with both arms and his whole body against the giant warm wall, to help it squeeze; his wheel slips on the ice."""
    place(1.)
    H = X.Heart((1.75, 1.5, 1.65), 1.35, rot=.5)
    b = X.burghi()
    K.light("SPOT", (-3.0, -2.2, 4.2), 700, (1, .72, .40), .5, (1.4, 1.4, 1.5)).data.spot_size = .9
    A.key(1., (0, .4, 1.2))
    BE = beats(T)

    def anim(t, lt, u):
        s = abs(math.sin(lt * 5))
        H.set(max(X.pump(t, BE), .12 * s), .40)
        x = lerp(-.05, .12, s)
        bu(T, t, lt, b, x, .45, PI / 2 - .55, look=(.25, .2), wide=1, brow=lerp(-.6, 1, seg(u, .5, .7)), tilt=-.18 - .12 * s, arms=(1.75, 1.75), blink=lt - 1.3)
        b.rotation_euler.y = .16 + .10 * s
        cam((lerp(-1.2, -.2, ease(u)), lerp(-2.1, -1.8, u), lerp(1.4, 1.0, u)), (lerp(.35, .45, u), .6, lerp(1.10, 1.20, u)), 22, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_count(S, T):
    """Nothing can be done. Count with me. One... Ziad sits down on the step before the heart, makes room beside him; Burghi sits too; Ziad lifts one finger."""
    place(.9)
    side(5, n=(3, 5), out=3.0)(lambda r, d: .5)
    H = X.Heart((0, 5.2, 2.5), 1.9)
    for i in range(3):
        K.prim("cylinder", "sp", K.pbr("stp", (.40, .50, .34), .35, coat=.6, bump=.5, bscale=3), None, loc=(0, 5.2, .10 + .18 * i), radius=4.6 - .45 * i, depth=.20, vertices=120, bevel=.02)
    b = X.burghi()
    z = X.ziad((0, 0, 0), 0)
    K.light("SPOT", (4, 1, 6), 1700, (1, .70, .36), .8, (0, 5.2, 2.8)).data.spot_size = .9
    K.light("SPOT", (-4, 1, 6), 1300, (.55, 1, .72), .8, (0, 5.2, 2.8)).data.spot_size = .9
    A.key(.85, (0, .4, 1.1))
    BE = beats(T)

    def anim(t, lt, u):
        p = X.pump(t, BE)
        H.set(p, lerp(.42, .55, u))
        k = ease(seg(u, .60, .74))
        g = math.sin(lt * 1.6)
        z.location, z.rotation_euler = (-.42, .30, 0), (0, 0, .30)
        zi(T, t, z, (.26, -.27, 1.04, .2, .3), (lerp(-.26, -.26, k), lerp(-.25, -.36, k), lerp(1.04, 1.50 + .01 * g, k), .0, -.2), 1, yaw=lerp(.35, .10, k), pitch=.03, brows=.5, blink=lt - 1.1)
        bu(T, t, lt, b, .40, .35, -.25, look=(-.5, .1), wide=.8, brow=1, tilt=.06, arms=(1.1, 1.1), blink=lt - 1.6)
        cam((lerp(.8, .05, ease(u)), lerp(-2.3, -1.8, u), lerp(1.0, 1.25, u)), (0, .6, lerp(1.38, 1.40, u)), 21, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_near(S, T):
    """Boom... (long nothing) ... boom. So near that the picture is only wet red wall and white needles: it squeezes, sinks back; ferns of ice climb a finger further; a last time it gathers itself."""
    place(.7, False)
    H = X.Heart((0, 1.6, 1.4), 1.6, needles=420, pipes=False)
    K.light("SPOT", (2.6, -1.6, 3.6), 420, (1, .70, .36), .4, (0, 1.2, 1.3)).data.spot_size = .9
    K.light("SPOT", (-3.0, -1.0, 2.4), 300, (.50, 1, .74), .5, (0, 1.2, 1.3)).data.spot_size = .9
    SN = X.Fall(200, ((-2, 2), (-1.2, .6), 3.), seed=6)
    BE = beats(T)

    def anim(t, lt, u):
        SN(t, .7)
        p = X.pump(t, BE)
        H.set(p, lerp(.52, .80, u))
        cam((lerp(-1.0, .35, u), lerp(-1.5, -1.25, u), lerp(.65, 1.45, u)), (lerp(-.35, .10, u), 1.0, lerp(.85, 1.50, u)), 25, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_two(S, T):
    """Two... come on, beat! Burghi small before the white wall, two claws up for two, leans his forehead on it; nothing; he knocks: tock."""
    place(.85)
    H = X.Heart((.35, 2.6, 1.7), 1.5)
    b = X.burghi()
    K.light("SPOT", (3.2, -.6, 4.4), 600, (1, .72, .40), .5, (.3, 2.4, 1.6)).data.spot_size = .9
    A.key(.9, (0, .5, 1.2), cool=(.4, 1, .78))
    BE = beats(T)

    def anim(t, lt, u):
        H.set(X.pump(t, BE), .86)
        k = ease(seg(u, .40, .55))
        s = math.sin(lt * 6)
        bu(T, t, lt, b, -.20, lerp(.45, .85, k), lerp(-.05, 2.4, k), look=(lerp(.2, 0, k), .1), wide=1, brow=1, tilt=.05 * s, arms=(2.1, lerp(1.0, 2.1, k)), blink=lt - 1.)
        cam((lerp(-.9, .65, ease(u)), lerp(-1.5, -1.75, u), lerp(1.35, 1.05, u)), (lerp(-.15, .0, u), .9, lerp(1.25, 1.35, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_dark(S, T):
    """Nothing. From above: the ring where light used to run stays dark; round the square lamp after lamp goes out, from the outside to the middle; only wind."""
    place(.85)
    st = side(8, n=(5, 7), out=1.7, y0=.6)
    H = X.Heart((0, 6.8, 2.0), 1.5)
    SN = X.Fall(240, ((-5, 5), (-1, 9), 5.), seed=8)
    K.light("SPOT", (-3, 1, 8), 1500, (.50, 1, .74), .8, (0, 6, 1.6)).data.spot_size = 1.0

    def anim(t, lt, u):
        SN(t, .9)
        H.set(0, .95)
        st(lambda r, d: .02 + .75 * (1 - seg(u * 1.25, .95 - d / 14 - .12 * r, 1.0 - d / 14 - .12 * r + .10)))
        cam((lerp(-1.8, .8, ease(u)), lerp(-2.6, -3.6, u), lerp(3.2, 4.6, u)), (0, lerp(4.0, 3.6, u), lerp(1.2, .8, u)), 20, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_third(S, T):
    """Ziad? Where is the third beat? Burghi turns round, his claw still on the wall; no jokes in his face; behind him the heart is a white hill."""
    place(.75)
    H = X.Heart((.55, 2.5, 1.7), 1.5)
    b = X.burghi()
    SN = X.Fall(160, ((-2.4, 2.4), (-.8, 2.4), 3.), seed=9)
    A.key(.8, (0, .5, 1.2), cool=(.4, 1, .78))

    def anim(t, lt, u):
        SN(t, .9)
        H.set(0, 1.)
        k = ease(seg(u, .0, .35))
        bu(T, t, lt, b, -.05, .62, lerp(1.9, -.15, k), look=(-.25, .0), wide=.9, brow=1, tilt=lerp(0, .12, k), arms=(1.1, lerp(2.1, 1.7, k)), blink=lt - 1.6)
        cam((lerp(.65, -.30, ease(u)), lerp(-1.5, -1.05, u), lerp(1.15, 1.30, u)), (lerp(.05, -.02, u), .6, lerp(1.25, 1.32, u)), 25, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_night(S, T):
    """It will not come tonight. Ziad comes into the picture from the side, puts his arm round Burghi; both small, from behind, before the white heart."""
    place(.85)
    H = X.Heart((0, 5.0, 2.7), 2.0)
    b = X.burghi()
    z = X.ziad((0, 0, 0), 0)
    st = side(10, n=(3, 5), out=3.2, y0=1.6)
    SN = X.Fall(260, ((-4, 4), (-1, 6), 5.), seed=10)
    K.light("SPOT", (-4, 0, 6), 1300, (.50, 1, .74), .8, (0, 5, 2.6)).data.spot_size = .9
    K.light("SPOT", (4, 0, 5), 500, (1, .72, .40), .8, (0, 5, 2.6)).data.spot_size = .9
    A.key(.6, (0, .6, 1.2), cool=(.4, 1, .78))

    def anim(t, lt, u):
        SN(t, .9)
        H.set(0, 1.)
        st(lambda r, d: .03)
        k = ease(seg(u, .0, .45))
        w_ = math.sin(lt * 6) * (1 - k)
        z.location, z.rotation_euler = (lerp(-1.5, -.42, k), .62, .01 * abs(w_)), (0, 0, lerp(PI / 2 + .3, PI - .05, k))
        zi(T, t, z, (.26, -.26, 1.05, .2, .3), (lerp(-.26, -.58, k), lerp(-.25, -.02, k), lerp(1.05, 1.18, k), .0, .1), 1, yaw=-.12 * k, pitch=-.08, brows=.3, blink=9)
        bu(T, t, lt, b, .20, .60, PI, look=(0, .3), wide=.4, brow=1, tilt=-.10 * k, arms=(.8, .8), blink=9)
        cam((lerp(.7, -.10, ease(u)), lerp(-1.6, -2.1, u), lerp(1.0, 1.35, u)), (0, 1.6, lerp(1.55, 1.75, u)), 21, roll=lerp(-.04, .03, u))
        return {}
    return anim


def s_died(S, T):
    """Did he... die? Burghi's face, near; one oil tear hangs on the lower lid, freezes to a bead and rings on the ice."""
    place(.7)
    H = X.Heart((.8, 3.2, 1.6), 1.4)
    b = X.burghi()
    TR = K.prim("uv_sphere", "tr", K.pbr("tr", (.74, .86, .58), .04, coat=1., emit=(.5, .8, .4), es=.15), None, radius=.030, segments=30, ring_count=20)
    A.key(.85, (0, .4, 1.4), cool=(.4, 1, .78))

    def anim(t, lt, u):
        H.set(0, 1.)
        bu(T, t, lt, b, 0, .5, -.05, look=(-.30, .20), wide=.75, brow=1, tilt=.10, arms=(1.0, 1.0), blink=lt - 1.9)
        bpy.context.view_layer.update()
        hd = bpy.data.objects["b_head"].matrix_world
        p = hd @ Vector((.13, -.335, -.06))
        f = seg(u, .55, .95)
        TR.location = (p.x, p.y - .01, max(.03, p.z - 1.35 * f * f))
        TR.scale = (min(1, .2 + 1.6 * u),) * 2 + (min(1, .2 + 1.6 * u) * (1.25 if f == 0 else 1),)
        cam((lerp(-.40, .15, ease(u)), lerp(-1.05, -.85, u), lerp(1.35, 1.40, u)), (.0, .4, lerp(1.38, 1.36, u)), 28, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_stop(S, T):
    """No. He stopped... and waited. Ziad kneels before Burghi, wipes the rim of his eye, turns his head with one hand towards the heart; there, deep in the white, something still glows."""
    place(.75)
    H = X.Heart((.95, 3.4, 1.8), 1.5)
    EM = K.light("POINT", (.95, 2.35, 1.75), 0, (1, .42, .08), .10)
    em = K.pbr("em", (.3, .08, .01), .5, emit=(1, .40, .05), es=1.)
    EB = K.prim("uv_sphere", "em", em, None, loc=(.95, 2.27, 1.78), radius=.075, segments=26, ring_count=18)
    b = X.burghi()
    z = X.ziad((0, 0, 0), 0)
    A.key(.85, (0, .4, 1.2), cool=(.4, 1, .78))

    def anim(t, lt, u):
        H.set(0, 1., .0)
        g = .5 + .5 * math.sin(lt * 1.5)
        k = ease(seg(u, .45, .75))
        EM.data.energy = (4 + 3 * g) * k
        EB.scale = (max(.01, k),) * 3
        z.location, z.rotation_euler = (-.62, .30, 0), (0, 0, .75)
        zi(T, t, z, (.42, lerp(-.28, -.20, k), 1.30, .0, -.1), (-.26, -.26, 1.05, .2, .3), 1, yaw=lerp(.15, .45, k), pitch=.04, brows=.7, blink=lt - 1.2)
        bu(T, t, lt, b, .10, .42, lerp(-.55, .45, k), look=(lerp(-.4, .4, k), .12), wide=lerp(.5, .9, k), brow=1, tilt=lerp(.10, -.02, k), arms=(1., 1.), blink=lt - 2.)
        cam((lerp(-.75, .15, ease(u)), lerp(-1.75, -1.5, u), lerp(1.2, 1.3, u)), (lerp(-.20, .10, u), .6, lerp(1.25, 1.30, u)), 23, roll=lerp(-.05, .03, u))
        return {}
    return anim


def s_ember(S, T):
    """And that is the secret. Slow pull back: the dark frozen city, no lamp, and in the middle the white heart with one ember in it, small as the light of a window in a snow night."""
    place(.62)
    st = side(12, n=(6, 8), out=2.0, y0=.2)
    H = X.Heart((0, 7.2, 2.3), 1.7)
    em = K.pbr("em", (.3, .08, .01), .5, emit=(1, .40, .05), es=1.1)
    K.prim("uv_sphere", "em", em, None, loc=(0, 5.93, 2.25), radius=.10, segments=26, ring_count=18)
    EM = K.light("POINT", (0, 5.75, 2.25), 24, (1, .42, .08), .10)
    SN = X.Fall(420, ((-6, 6), (-3, 9), 6.), seed=12)
    K.light("SPOT", (-4, 0, 9), 900, (.50, 1, .74), .8, (0, 7, 2.2)).data.spot_size = .9

    def anim(t, lt, u):
        SN(t, 1.)
        H.set(0, 1., .0)
        st(lambda r, d: .012)
        EM.data.energy = 24 + 9 * math.sin(lt * 1.5)
        cam((lerp(.35, -.35, u), lerp(2.6, -3.4, ease(u)), lerp(2.25, 3.0, ease(u))), (0, 7, lerp(2.25, 1.85, u)), 23, roll=lerp(.03, -.02, u))
        return {}
    return anim
