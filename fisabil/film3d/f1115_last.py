"""FILM 11, scene 15: the last form. One line, one name, three stamps. And far away a blue planet waits.

Lines: 0 B we write. Name: Pando. Age: a great deal. Number of inhabitants: one | 1 Z and the children? | 2 B one moment. I will ask this little one. What is your name? | (the leaves tremble) 3 B the same name! Ziad, it is he! | 4 Z it is always he |
5 B his application is accepted! With all three stamps! | 6 Z and you, if you lived for thousands of years, what would you do first? | 7 B tell us in the comments! And follow us before this little one grows up! | 8 Z and in the next film... a planet, blue and beautiful |
9 B blue and beautiful? Then let us go! | 10 Z but its sky rains glass!
"""
import math
import os
import random

try:
    import bpy
    import cast as C
    import grove as G
    import kit as K
    import nerves as W
    import numpy as np
    import sea5 as Z5
    import space3 as S3
    import tambora as TB
    import villa as V
    from f402_crowd import place
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    from sea4 import tag_plane
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(10, 10, "NASA")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_form)), dict(t0=w(1) - .3, f=live(s_and)), dict(t0=w(2) - .3, f=live(s_ask)), dict(t0=T.we(2) + .15, f=live(s_answer)), dict(t0=w(3) - .3, f=live(s_same)), dict(t0=w(4) - .3, f=live(s_always)),
            dict(t0=w(5) - .3, f=live(s_accept)), dict(t0=w(6) - .3, f=live(s_you)), dict(t0=w(7) - .3, f=live(s_follow)), dict(t0=w(8) - .3, f=live(s_next)), dict(t0=w(9) - .3, f=live(s_go)), dict(t0=w(10) - .3, f=live(s_glass))]


def morning(seed=1, xs=(-3.4, -2.3, 2.3, 3.4), y=2.0, sunx=1, far=130, n=0):
    G.light("gold", sunx)
    G.ground("spring")
    G.rows(seed, xs, y, far)
    if n:
        N = G.Nursery(G.field(n, (-3.4, 3.4), (.5, 3.2), (.4, 1.0), seed, .26, [(0, .3, .8)]), seed)
        G.tint()
        return N
    G.tint()


def quill(par=None):
    E = K.empty("ql", (0, 0, 0), par)
    K.tube("ql", [(0, 0, 0), (.03, 0, .20), (.10, 0, .44)], .008, K.pbr("cre", G.CREAM, .6), E, [.5, 1, .6])
    n = 14
    v = [p for i in range(n) for g in (i / (n - 1),) for p in ((.03 + .07 * g - .055 * math.sin(PI * g) ** .7, 0, .16 + .30 * g), (.03 + .07 * g + .05 * math.sin(PI * g) ** .7, 0, .18 + .30 * g))]
    K.mesh("ql", v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], K.pbr("qlf", (.02, .42, .30), .7, sss=.2), E).modifiers.new("t", "SOLIDIFY").thickness = .004
    return E


def s_form(S, T):
    """Name: Pando. Age: a great deal. Number of inhabitants: one. The last form stands on the stump like a picture on an easel, taller than he: the brass name, a row of tally strokes that does not end and runs over the edge, a single great One; he writes with a green quill."""
    N = morning(3, (-3.4, -2.4, 2.5, 3.5), 2.2, 1, 130, 40)
    G.stump((.30, .25, 0), .74, .42, 3)
    E = K.empty("frm", (.30, .20, .42))
    K.prim("cube", "fm", G.PAPER(), E, loc=(0, 0, .72), scale=(.56, .010, .70), size=2, bevel=.008)
    for s in (-1, 1):
        K.tube("fm", [(s * .40, .05, 1.30), (s * .52, .35, 0)], .022, G.WOOD(), E)
    G1 = K.pbr("frb", (.10, .30, .26), .8)
    for zz, h in ((1.17, .155), (.80, .135), (.33, .24)):
        K.prim("cube", "fm", G1, E, loc=(0, -.012, zz), scale=(.485, .004, h), size=2)
        K.prim("cube", "fm", G.PAPER(), E, loc=(0, -.015, zz), scale=(.470, .004, h - .015), size=2)
    NM = tag_plane("nmp", os.path.join(G.IMG, "s11_pando.png"), .33, .126, E)
    NM.location = (0, -.024, 1.17)
    TA = []
    for i in range(24):
        x, zz = .43 - .038 * i, .80
        c = i % 5 == 4
        TA.append(K.tube("ta", [(x + (.17 if c else 0), -.024, zz - .07), (x + (-.02 if c else .005), -.024, zz + .07)], .008, G.INK(), E))
    ON = K.empty("on", (0, -.03, .33), E)
    K.prim("cube", "on", K.pbr("prt", G.RED, .5), ON, scale=(.032, .008, .165), size=2, bevel=.008)
    K.prim("cube", "on", K.pbr("prt", G.RED, .5), ON, loc=(-.045, 0, .115), rot=(0, .75, 0), scale=(.062, .008, .024), size=2, bevel=.008)
    b = G.burghi()
    Q = quill()
    d = T.we(0) - T.w(0) + .3
    a1, a2, a3 = d * .30, d * .60, d * .92

    def anim(t, lt, u):
        s = T.amp(t, "B")
        N.set(t, .5)
        n = ease(seg(lt, a1 - .35, a1))
        NM.scale = (max(.0001, n), 1, max(.0001, n))
        for i, o in enumerate(TA):
            o.hide_render = lt < lerp(a1 + .35, a2 + .15, i / 24)
        k = ease(seg(lt, a3 - .22, a3))
        ON.scale = (1, 1, 1) if k >= 1 else (lerp(2.2, 1, k),) * 3 if k > 0 else (.0001,) * 3
        zz = 1.60 if lt < a1 else lerp(1.60, 1.22, ease(seg(lt, a1, a1 + .3))) if lt < a2 + .2 else lerp(1.22, .80, ease(seg(lt, a2 + .2, a2 + .5)))
        x = .30 + (.25 * math.sin(lt * 9) if lt < a1 else lerp(.43, -.45, seg(lt, a1 + .3, a2 + .15)) if lt < a2 + .2 else .05)
        place(b, lerp(-.72, -.62, u), -.35, .02 * abs(math.sin(lt * 7)), lerp(1.2, .75, ease(seg(lt, a3 - .1, a3 + .3))))
        C.act(t, s, look=(.5, (zz - 1.25)), wide=.4, brow=.6, tilt=.08 * math.sin(lt * 4), arms=(lerp(1.4, 2.6, (zz - .7) / .9), 1.2), blink=lt - 2.2)
        Q.location, Q.rotation_euler = (x - .10, -.06, zz), (.4, .5 + .15 * math.sin(lt * 18), 0)
        cam((lerp(-1.4, .7, ease(u)), lerp(-3.1, -2.9, u), lerp(1.6, 1.25, u)), (lerp(-.05, .05, u), 0, lerp(1.18, 1.10, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_and(S, T):
    """And the children? Ziad leans at a trunk, arms loose, and looks down beside him."""
    N = morning(9, (-3.4, -2.4, 2.4, 3.4), 2.2, -1, 130, 46)
    G.aspens([(-.55, .50, 0, 9)], False, 3, 1.)
    z = G.ziad((-.12, .02, 0), .25)
    E, L = G.shoot((.42, -.25, 0), .60, 4)

    def anim(t, lt, u):
        N.set(t, .5)
        G.shiver([(E, L)], t, .3)
        k = ease(seg(lt, .25, .6))
        hands(z, HANG, ((.42, -.28, .98, .5, .4), (-.36, .02, 1.28, .3, .3)), ease(seg(lt, 0, .35)))
        K.face(z, brows=.6, jaw=T.amp(t, "Z"), yaw=lerp(-.1, .32, k), pitch=.16 * k, blink=lt - .7)
        S3.wear(z)
        cam((lerp(-.6, .5, ease(u)), lerp(-2.6, -2.3, u), lerp(1.5, 1.25, u)), (lerp(.0, .10, u), 0, lerp(1.22, 1.14, u)), 22, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_ask(S, T):
    """One moment. I will ask this little one. What is your name? Burghi bends as low as he can to a shoot no higher than his wheel, the form under his arm, the quill ready, quite soft."""
    N = morning(15, (-3.4, -2.4, 2.4, 3.4), 2.4, 1, 130, 46)
    E, L = G.shoot((.40, -.35, 0), .50, 4)
    b = G.burghi()
    Q = quill()
    SH = G.sheet(.26, .36, None)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        N.set(t, .4)
        G.shiver([(E, L)], t, .12)
        k = ease(seg(lt, .4, 1.1))
        place(b, lerp(-.55, -.36, k), -.20, lerp(0, -.16, k), 1.0)
        b.rotation_euler.x = .30 * k
        C.act(t, s, look=(.4, lerp(.2, -.9, k)), wide=.5, brow=.9 * k, nod=.22 * k, tilt=.10 * k, arms=(1.5, 1.2), blink=lt - 1.3)
        G.hold(b, Q, 1, (.0, -.04, .0), (.2, .3, 0))
        G.hold(b, SH, -1, (0, -.06, .06), (.2, -.2, .3))
        cam((lerp(1.1, .75, ease(u)), lerp(-2.7, -1.9, u), lerp(1.4, .72, u)), (lerp(-.2, .06, u), -.1, lerp(1.0, .70, u)), 22, roll=lerp(-.07, .04, u))
        return {}
    return anim


def s_answer(S, T):
    """No word. Only the little tree, quite close against the sun, and all its leaves tremble. In a dew drop on one of them he stands upside down, tiny, and waits."""
    N = morning(21, (-3.4, -2.4, 2.4, 3.4), 3.0, -1, 130, 60)
    E, L = G.shoot((0, -.60, 0), .62, 4)
    dw = K.pbr("dew", (.86, .98, .92), .02, coat=1., alpha=.45)
    for A, p in L[:5]:
        K.prim("ico_sphere", "dw", dw, A, loc=(.13, 0, -.012), scale=(.012, .012, .015), subdivisions=4)
    b = G.burghi()
    MT = W.Dots(50, (1, .90, .50), 2., "mot")
    q = random.Random(4)
    J = [(q.uniform(-1, 1), q.uniform(-1.2, .8), q.uniform(.1, 1.2), q.random() * 6) for _ in range(50)]

    def anim(t, lt, u):
        N.set(t, .5)
        G.shiver([(E, L)], t, 1.5 * math.sin(PI * min(1, .12 + u)) ** .5)
        place(b, -.72, 2.0, -.12, .35)
        C.act(t, 0, look=(.5, -.6), wide=.9, brow=.7, nod=.15, tilt=.12, arms=(1.4, 1.4), blink=lt - .9)
        MT.set([(x + .1 * math.sin(lt + a), y, z + .1 * math.sin(lt * .8 + a)) for x, y, z, a in J], .005)
        cam((lerp(.30, -.18, ease(u)), lerp(-1.95, -1.72, u), lerp(.42, .62, u)), (lerp(-.06, .0, u), -.6, lerp(.42, .48, u)), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_same(S, T):
    """The same name! Ziad, it is he! Straight up like a cork, form and quill fly; all the young trees around tremble along."""
    N = morning(27, (-3.4, -2.4, 2.4, 3.4), 2.2, 1, 130, 60)
    E, L = G.shoot((.50, -.35, 0), .55, 4)
    b = G.burghi()
    PG = [G.sheet(.21, .30, None) for _ in range(9)]
    q = random.Random(3)
    J = [(q.uniform(-1.3, 1.3), q.uniform(-.9, .3), q.uniform(2.6, 4.0), q.uniform(-6, 6)) for _ in PG]

    def anim(t, lt, u):
        s = T.amp(t, "B")
        N.set(t, 1.2)
        G.shiver([(E, L)], t, 1.2)
        g = (lt / .75) % 1
        place(b, -.15, -.15, .42 * math.sin(PI * g) * (lt < 1.5) + .08 * abs(math.sin(lt * 9)), .3 * math.sin(lt * 5))
        C.act(t, s, look=(.4 * math.sin(lt * 3), -.1), wide=1., brow=1., arms=(2.7 + .2 * math.sin(lt * 14), 2.7 - .2 * math.sin(lt * 14)), blink=lt - 1.1)
        for o, (vx, vy, vz, w) in zip(PG, J):
            o.location = (-.15 + vx * lt, -.2 + vy * lt, max(.02, 1.0 + vz * lt - 2.0 * lt * lt + .05 * math.sin(lt * 8 + w)))
            o.rotation_euler = (w * lt, w * .6 * lt, w)
        cam((lerp(1.0, -.7, ease(u)), lerp(-2.7, -3.2, u), lerp(.85, 1.3, u)), (0, 0, lerp(1.28, 1.18, u)), 21, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_always(S, T):
    """It is always he. The camera sinks beside the little shoot into the earth: its thread of root hangs on the same great root as all the giants; a light goes from the giants to it, and it glows."""
    G.light("gold", 1)
    q = random.Random(7)
    P = [(x + q.uniform(-.2, .2), .8 + .5 * (i % 3), 0, q.uniform(4.6, 6.4)) for i, x in enumerate(np.linspace(-6.5, 6.5, 13)) if abs(x) > .9]
    ZR = G.cut(.15, 5.4, P, .32, -1.35, None, "spring", 130)
    G.tint()
    K.light("AREA", (0, -3.4, -.6), 70, (1, .74, .40), 1.4, (0, .1, -1.0)).visible_glossy = False
    E, L = G.shoot((.02, .30, 0), .66, 4)
    PT = [(.02, .12, .02), (.06, .03, -.45), (-.05, .02, -.9), (.0, .03, ZR(0))]
    G.roots([PT], .035, None, 5, 3)
    PU = W.Dots(160, (1, .84, .40), 5., "dpu")
    J = [(q.random(), q.uniform(-.07, .07), 1 if i % 2 else -1) for i in range(160)]
    z = G.ziad((.85, .10, 0), -.35)
    d = T.we(4) - T.w(4) + .5

    def anim(t, lt, u):
        G.shiver([(E, L)], t, .7)
        ps, rs = [], []
        for a, b_, sd in J:
            g = (a + lt * .55) % 1
            if g < .7:
                x = sd * lerp(5.5, 0, g / .7)
                ps.append((x, -.08, ZR(x) + b_))
                rs.append(.022)
            else:
                f = (1 - (g - .7) / .3) * 3
                i = min(2, int(f))
                p = Vector(PT[i]).lerp(Vector(PT[i + 1]), f - i)
                ps.append((p.x + b_ * .3, p.y - .05, p.z))
                rs.append(.016)
        PU.set(ps, rs)
        hands(z, HANG, UP, 0)
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=-.35, pitch=.18, blink=lt - .8)
        S3.wear(z)
        cam((lerp(-.7, .35, ease(u)), lerp(-2.9, -4.1, ease(u)), lerp(1.0, .3, u)), (lerp(.35, .25, u), 0, lerp(.75, -.05, ease(u))), 21, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_accept(S, T):
    """His application is accepted! With all three stamps! On the great form the stamp falls three times, each time bigger; at the last the ground jumps, leaves burst out of the crowns like confetti."""
    N = morning(33, (-3.4, -2.4, 2.5, 3.5), 2.2, -1, 130, 40)
    G.stump((0, .30, 0), .80, .42, 3)
    E = K.empty("frm", (0, .28, .42))
    K.prim("cube", "fm", G.PAPER(), E, loc=(0, 0, .72), scale=(.95, .010, .70), size=2, bevel=.008)
    for s in (-1, 1):
        K.tube("fm", [(s * .70, .05, 1.30), (s * .85, .35, 0)], .022, G.WOOD(), E)
    ST = [tag_plane("ys%d" % i, os.path.join(G.IMG, "s11_yes.png"), w, w * 420 / 900, E) for i, w in enumerate((.26, .32, .50))]
    POS = [(-.55, 1.14, .16), (.48, 1.10, -.14), (0, .48, .06)]
    for o, (x, zz, r) in zip(ST, POS):
        P_ = K.empty("yp", (x, -.024, zz), E)
        o.parent = P_
        P_.rotation_euler.y = r
    b = G.burghi()
    SM = K.empty("st", (0, 0, 0))
    V.lathe("st", [(0, 0), (.20, 0), (.20, .07), (.065, .12), (.05, .30), (.095, .37), (.065, .46), (0, .47)], G.WOOD(), SM, n=40)
    PO = K.prim("cylinder", "po", G.WOOD(), None, radius=.016, depth=1, vertices=16)              # the stamp sits on a pole: he has to reach the whole form
    PO.data.transform(G.Matrix.Translation((0, 0, .5)))
    F = G.Flutter([(0, 0, 0)] * 150, .06, 5, (.90, .56, .05), (.98, .76, .14), .15)
    q = random.Random(5)
    J = [(q.uniform(-2.8, 2.8), q.uniform(-1.2, 1.6), q.uniform(0, 1.6), q.uniform(.7, 1.3)) for _ in range(150)]
    d = T.we(5) - T.w(5) + .3
    H = [d * .34, d * .62, d * .90]
    G.tint()

    def anim(t, lt, u):
        s = T.amp(t, "B")
        N.set(t, .8)
        n = sum(lt >= h for h in H)
        j = 0.
        for i, o in enumerate(ST):
            a = lt - H[i]
            o.scale = ((1 + .25 * math.exp(-a * 9) * (a >= 0)),) * 3 if a >= 0 else (.0001,) * 3
            j += math.exp(-max(0, a) * 7) * math.sin(max(0, a) * 34) * (a >= 0) * (.015 + .02 * i)
        E.rotation_euler.x = -j
        i = min(n, 2)
        g = min(abs(lt - h) for h in H)
        k = 1 - ease(seg(g, 0, .20))
        q_ = POS[max(0, n - 1)] if n else (-1.1, 1.0, 0)
        r = POS[i]
        f = ease(seg(lt, (H[n - 1] if n else 0) + .06, H[i] - .05)) if n < 3 else 1
        x, zz = lerp(q_[0], r[0], f), lerp(q_[1], r[1], f)
        SM.location = (x, lerp(-.62, -.06, k) + .28, .42 + zz)
        SM.rotation_euler = (PI / 2, 0, 0)
        place(b, -1.45, -.30, .08 * abs(math.sin(lt * 9)), .75)
        C.act(t, s, look=(.6, .1), wide=.7, brow=.9, tilt=.10 * math.sin(lt * 9), arms=(1.7 + .5 * (zz > .9), 1.6), blink=lt - 1.0)
        bpy.context.view_layer.update()
        h_ = bpy.data.objects["b_hand.1"].matrix_world.translation
        tip = SM.location + Vector((0, -.42, 0))
        PO.location, PO.rotation_mode = h_, "QUATERNION"
        PO.rotation_quaternion = (tip - h_).to_track_quat("Z", "Y")
        PO.scale = (1, 1, (tip - h_).length)
        a = max(0, lt - H[2])
        F.P = np.array([(x0 + .2 * math.sin(lt * 3 + z0 * 9), y, 3.4 + z0 - 2.3 * a * w if lt > H[2] else 9) for x0, y, z0, w in J])
        F.set(t, 1.2)
        cam((lerp(-1.0, .6, ease(u)) + j * .5, lerp(-3.0, -3.5, u), lerp(1.2, 1.5, u) + j), (lerp(-.35, -.2, u), 0, lerp(1.16, 1.12, u)), 21, roll=lerp(-.07, .05, u) + j)
        return {}
    return anim


def s_you(S, T):
    """And you, if you lived for thousands of years, what would you do first? Ziad sits on the stump beside the little tree, bends toward us; behind him the light wanders fast over the wood, as if days went by: shadow, gold, shadow, gold."""
    N = morning(39, (-3.4, -2.4, -1.4, 1.5, 2.5, 3.5), 2.0, 1, 130, 50)
    E, L = G.shoot((.52, -.28, 0), .62, 4)
    z = G.ziad((-.05, -.02, 0), .05)
    SU = [o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "SUN"][0]
    e0, r0 = SU.data.energy, SU.rotation_euler.copy()
    d = T.we(6) - T.w(6) + .3

    def anim(t, lt, u):
        N.set(t, .6)
        G.shiver([(E, L)], t, .5)
        a = lt * 2.6
        SU.rotation_euler = (r0.x, 1.15 * math.cos(a), 0)
        SU.data.energy = e0 * (.35 + .65 * abs(math.sin(a)) ** .8)
        k = ease(seg(lt, d * .30, d * .42))
        q = ease(seg(lt, d * .66, d * .76))
        hands(z, HANG, ((lerp(lerp(.40, .46, k), .22, q), lerp(-.26, -.46, q), lerp(lerp(1.05, 1.30, k), 1.36, q), .5, .4), (lerp(-.32, -.46, k), -.24, lerp(1.0, 1.28, k), .5, .5)), ease(seg(lt, 0, .4)))
        K.face(z, brows=lerp(.3, .9, q), jaw=T.amp(t, "Z"), yaw=.10 * math.sin(lt * 1.1), lean=.05, blink=lt - 1.5)
        S3.wear(z)
        cam((lerp(-.8, .35, ease(u)), lerp(-2.9, -2.0, u), lerp(1.35, 1.48, u)), (lerp(.05, .0, u), 0, lerp(1.25, 1.42, u)), 22, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_follow(S, T):
    """Tell us in the comments! And follow us before this little one grows up! Beside a yardstick stands the little tree; while he speaks to us it grows, past his belly, past his chin, over his cap; he notices, looks up, hangs on to the tip and rides up out of the picture."""
    N = morning(45, (-3.4, -2.4, 2.4, 3.4), 2.4, -1, 130, 46)
    b = G.burghi()
    B = K.empty("bd", (.98, .20, 0))
    K.prim("cube", "bd", K.pbr("bdw", (.90, .74, .44), .6, bump=.3, bscale=8), B, loc=(0, .02, 1.32), scale=(.115, .014, 1.30), size=2, bevel=.012)
    for i in range(26):
        K.prim("cube", "bd", G.INK(), B, loc=(-.115 + (.035 if i % 5 else .055), .004, .06 + .1 * i), scale=(.035 if i % 5 else .055, .004, .004), size=2)
    M = G.Nursery([(.52, -.10, 3.2)], 9, .062)
    d = T.we(7) - T.w(7) + .3

    def anim(t, lt, u):
        s = T.amp(t, "B")
        N.set(t, .5)
        g = lerp(.13, 1., seg(lt, d * .08, d * .98) ** 1.5)
        M.set(t, .7, g)
        k = ease(seg(lt, d * .62, d * .70))
        r = ease(seg(lt, d * .76, d * .86))
        zt = max(0, 3.2 * g - 1.95) * r
        place(b, lerp(-.28, -.06, r), -.18, .04 * abs(math.sin(lt * 7)) * (1 - r) + zt, lerp(.12 * math.sin(lt * 3), .65, k))
        C.act(t, s, look=(lerp(0, .7, k), lerp(0, .9, k)), wide=lerp(.4, 1., k), brow=lerp(.9, .5, k), nod=-.12 * k, tilt=.08 * math.sin(lt * 5), arms=(lerp(2.0 + .4 * math.sin(lt * 8), 2.95, r), lerp(1.4, 2.95, r)), blink=lt - 1.4)
        cam((lerp(-1.0, .5, ease(u)), lerp(-2.9, -3.5, u), lerp(1.4, 1.1, u)), (lerp(.15, .25, u), 0, lerp(1.12, 1.42, ease(seg(u, .5, 1)))), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def planet(loc, r, rot=.35):
    """A deep blue world with bands and white glass haze (HD 189733 b)."""
    E = K.empty("pln", loc)
    E.rotation_euler = (.15, rot, 0)
    o = K.prim("uv_sphere", "pl", TB.painted("plm", .55, .0, 9., 1.1), E, radius=r, segments=160, ring_count=90)

    def col(c, nn):
        la, lo = math.asin(max(-1, min(1, c.z / r))), math.atan2(c.y, c.x)
        f = K.fbm(math.cos(lo) * 2.2, math.sin(lo) * 2.2 + la * 2, 4, 4)
        b_ = .5 + .5 * math.sin(la * 11 + 1.6 * f)
        c_ = TB.mix((.006, .10, .44), (.03, .36, .80), b_)
        w = seg(K.fbm(math.cos(lo) * .9 + 5, math.sin(lo) * .9 + la * 12 + .8 * f, 7, 4), .05, .45)
        lit = .22 + .78 * seg(nn.x * .55 - nn.y * .75 + nn.z * .35, -.15, .75)                     # its own day side
        return (*TB.mix(c_, (.55, .86, .90), .75 * w), lit)
    TB.paint(o, col)
    return E


def s_next(S, T):
    """And in the next film... a planet, blue and beautiful. Night has come over the wood; between the crowns rises, slow and enormous, a deep blue world with white veils; its light runs over Ziad's face."""
    G.light("night", 1, 60)
    G.ground("dusk")
    G.aspens([(x, y, 0, h) for x, y, h in ((-3.7, 2.4, 6), (-2.7, 2.9, 6.5), (3.0, 2.6, 6.2), (3.9, 2.2, 6))], True, 4, 1.3)
    G.wood(12, 70, 18, 6, 24, (4.2, 5.6), lambda a, b: abs(a - .6) < .30 * b + 1.2, .8)
    G.tint((.10, .26, .08), (.20, .40, .14), .05)
    PL = planet((1.2, 40, -4), 9.5)
    ST = W.Dots(200, (1, .95, .8), 6., "str")
    q = random.Random(4)
    ST.set([(q.uniform(-40, 40), 52, q.uniform(2, 34)) for _ in range(200)], [q.uniform(.03, .10) for _ in range(200)])
    z = G.ziad((-.62, .0, 0), .55)
    BL = K.light("AREA", (1.8, -2.2, 3.0), 0, (.45, .85, 1.), 1.6, (-.6, 0, 1.3))
    BL.visible_glossy = False
    K.light("AREA", (-2.2, -2.6, 2.0), 45, (1, .80, .52), 1.2, (-.6, 0, 1.2)).visible_glossy = False
    d = T.we(8) - T.w(8) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, .1, d * .85))
        PL.location.z = lerp(-7.5, 10.5, k)
        PL.rotation_euler.z = lt * .10
        BL.data.energy = 120 * k
        hands(z, HANG, ((.46, -.12, lerp(1.0, 1.52, k), .6, .4), (-.32, -.12, 1.0, .1, .6)), 1)
        K.face(z, brows=lerp(.2, .8, k), jaw=T.amp(t, "Z"), yaw=lerp(-.1, .40, seg(lt, d * .45, d * .6)), pitch=-.05 * k, blink=lt - 1.4)
        S3.wear(z)
        cam((lerp(-.9, .2, ease(u)), lerp(-3.0, -3.5, u), lerp(1.2, .9, u)), (lerp(-.1, .1, u), 2, lerp(1.45, 2.0, u)), 21, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_go(S, T):
    """Blue and beautiful? Then let us go! Burghi already has everything on: glass bowl over the cap, a swimming ring, a suitcase, sun glasses; he waves and rolls off towards the planet."""
    G.light("night", -1, 60)
    G.ground("dusk")
    G.aspens([(x, y, 0, h) for x, y, h in ((-3.6, 2.4, 6), (-2.8, 3.1, 6.5), (2.7, 2.7, 6.2), (3.7, 2.2, 6))], True, 6, 1.3)
    G.wood(14, 60, 18, 6, 24, (4.2, 5.6), lambda a, b: abs(a) < .30 * b + 1.4, .8)
    G.tint((.10, .26, .08), (.20, .40, .14), .05)
    PL = planet((-1.0, 40, 11.5), 9.5, -.3)
    b = G.burghi()
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    BO = S3.bowl(.56)
    BO.parent, BO.location = H, (0, 0, .22)
    R = K.prim("torus", "sr", K.pbr("rgk", (.94, .46, .03), .4, coat=.4), B, loc=(0, 0, -.02), major_radius=.43, minor_radius=.115, major_segments=60, minor_segments=24)
    for i in range(6):
        a = i * PI / 3
        K.prim("torus", "sr", K.pbr("cre", G.CREAM, .4), B, loc=(.43 * math.cos(a), .43 * math.sin(a), -.02), rot=(PI / 2, 0, a), major_radius=.118, minor_radius=.020, major_segments=36).scale = (1, 1, 1.8)
    SU = K.empty("su", (0, 0, 0))
    K.prim("cube", "su", K.pbr("rle", (.34, .13, .035), .6, bump=.6, bscale=26, coat=.3), SU, loc=(0, 0, -.22), scale=(.21, .08, .15), size=2, bevel=.03)
    K.tube("su", [(-.06, 0, -.07), (-.05, 0, .0), (.05, 0, .0), (.06, 0, -.07)], .014, G.GOLD(), SU)
    K.light("AREA", (.8, -3.0, 2.4), 105, (.80, .96, 1.), 1.4, (0, 0, 1.2)).visible_glossy = False
    d = T.we(9) - T.w(9) + .4

    def anim(t, lt, u):
        s = T.amp(t, "B")
        PL.rotation_euler.z = lt * .10
        g = ease(seg(lt, d * .62, d * 1.0))
        place(b, -.05 - .25 * g, lerp(-.25, 3.6, g), .05 * abs(math.sin(lt * 8)), lerp(.15 * math.sin(lt * 4), PI - .2, ease(seg(lt, d * .55, d * .68))))
        C.act(t, s, look=(0, .1), wide=.7, brow=.9, tilt=.10 * math.sin(lt * 7), arms=(2.5 + .3 * math.sin(lt * 12), 1.0), blink=lt - .8)
        G.hold(b, SU, -1, (0, -.02, -.02), (0, .1 * math.sin(lt * 7), .3))
        cam((lerp(1.0, -.5, ease(u)), lerp(-3.0, -3.4, u), lerp(1.2, 1.0, u)), (0, 1, lerp(1.35, 1.7, u)), 21, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_glass(S, T):
    """But its sky rains glass! There: indigo clouds, and out of them, sideways, a storm of glittering splinters; his umbrella is a sieve at once; he looks at us through a hole."""
    K.world((.015, .07, .13), 1)
    G.H_.gradient((0, 40, -14), (240, 90), [(0, (.01, .10, .20)), (.30, (.03, .30, .46)), (.42, (.02, .16, .32)), (1, (.004, .03, .09))], 1.)
    K.light("SUN", (0, 0, 9), 2.6, (.75, .95, 1.), .03, None).rotation_euler = (-.6, -.7, 0)
    K.light("AREA", (-1.4, -3.2, 2.4), 130, (1, .86, .64), 1.4, (0, 0, 1.2)).visible_glossy = False
    cl = TB.painted("clg", .9, .0, 9., .25)
    for i, (y, z0, a) in enumerate(((10, -1.6, .7), (16, -1.2, 1.1), (24, -.8, 1.7), (6, -1.9, .5))):
        o = K.terrain("cl", cl, (70, 5), 90, lambda x, yy, i=i, a=a: a * (K.fbm(x * .16 + i * 7, yy * .3 + i, 5, 4) + .4 * math.sin(x * .3 + i)))
        o.location = (0, y, z0)
        TB.paint(o, lambda c, nn: TB.mix((.01, .10, .22), (.30, .60, .70), seg(c.z, -.3, 1.2)))
    b = G.burghi()
    H = bpy.data.objects["b_head"]
    BO = S3.bowl(.56)
    BO.parent, BO.location = H, (0, 0, .22)
    CL = K.prim("ico_sphere", "cd", K.pbr("cdm", (.20, .46, .58), .95, bump=.8, bscale=3), None, loc=(0, .1, -.42), scale=(1.5, .9, .42), subdivisions=5)
    U = K.empty("um", (0, 0, 0))
    K.tube("um", [(0, 0, -.25), (0, 0, .78)], .013, G.GOLD(), U)
    n, m = 48, 9
    v, f = [], []
    for j in range(m):
        for i in range(n):
            a, r = 2 * PI * i / n, .80 * j / (m - 1)
            v.append((r * math.cos(a), r * math.sin(a), .78 - .42 * (r / .8) ** 2 + .03 * abs(math.sin(4 * a)) * r))
    q = random.Random(6)
    HO = [(q.uniform(.15, .7), q.uniform(0, 6.28), q.uniform(.06, .13)) for _ in range(16)]
    for j in range(m - 1):
        for i in range(n):
            a, r = 2 * PI * (i + .5) / n, .80 * (j + .5) / (m - 1)
            if all(math.hypot(r * math.cos(a) - h * math.cos(e), r * math.sin(a) - h * math.sin(e)) > w for h, e, w in HO):
                f.append((j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i))
    K.mesh("um", v, f, K.pbr("umr", (.92, .42, .03), .6, sss=.2), U).modifiers.new("t", "SOLIDIFY").thickness = .008
    N_ = 420
    J = [(q.random(), q.uniform(-1.6, 7), q.uniform(-.6, 3.8), q.uniform(.7, 1.5), q.uniform(.03, .09)) for _ in range(N_)]
    gm = K.pbr("gls", (.78, .96, .98), .04, coat=1., emit=(.5, .9, 1.), es=.7)
    SH = K.mesh("gls", np.zeros((N_ * 4, 3)), [t_ for i in range(N_) for k in (4 * i,) for t_ in ((k, k + 1, k + 2), (k, k + 2, k + 3), (k, k + 3, k + 1), (k + 1, k + 3, k + 2))], gm, None, smooth=False)
    SH.visible_shadow = False

    def anim(t, lt, u):
        s = T.amp(t, "B")
        P = np.array([(((a - lt * 1.7 * w) % 1) * 11 - 5.5, y, z - .55 * (((a - lt * 1.7 * w) % 1) - .5) * -2) for a, y, z, w, _ in J])
        L = np.array([j[4] for j in J])
        tw = t * 9 + np.arange(N_)
        X = np.zeros((N_, 4, 3))
        X[:, 0] = P + np.stack([-2.6 * L, 0 * L, -.55 * L], 1)
        X[:, 1] = P + np.stack([.6 * L, .35 * L * np.cos(tw), .35 * L * np.sin(tw)], 1)
        X[:, 2] = P + np.stack([.9 * L, .35 * L * np.cos(tw + 2.1), .35 * L * np.sin(tw + 2.1)], 1)
        X[:, 3] = P + np.stack([.5 * L, .35 * L * np.cos(tw + 4.2), .35 * L * np.sin(tw + 4.2)], 1)
        SH.data.vertices.foreach_set("co", X.astype(np.float32).ravel())
        SH.data.update()
        place(b, -.04 + .02 * math.sin(lt * 23), -.05, 0, .25)
        C.act(t, s, look=(lerp(.3, 0, seg(lt, .6, .8)), lerp(.7, 0, seg(lt, .6, .8))), wide=1., brow=-1., tilt=.04 * math.sin(lt * 27), arms=(2.35, 1.0), blink=lt - 1.0, shake=1.)
        G.hold(b, U, 1, (0, -.02, .10), (.05, .55 + .06 * math.sin(lt * 21), 0))
        cam((lerp(-.9, .3, ease(u)), lerp(-3.0, -2.6, u), lerp(1.0, 1.3, u)), (.06, 0, lerp(1.30, 1.36, u)), 21, roll=lerp(-.10, .08, u) + .008 * math.sin(lt * 33))
        return {}
    return anim
