"""FILM 5, scene 14: two in the morning. The candle goes out, and a robot gets a shadow three metres tall.

Lines: 0 B Ziad... why do they run away from me? | 1 Z your head has a bolt in it, and the lightning is behind you | 2 B and is that a fault? | 3 Z don't move, she is writing! | 4 B what did she write? |
5 Z she wrote about a creature, made by a scientist, who then was afraid of it | 6 B and what is the name of the story? | 7 Z Frankenstein! | 8 B I am... the monster? |
9 Z this is our own joke, but the story was born here, in this rain | 10 B I thought that she liked me   (he sits down in the corner) | 11 Z do you know what the monster wanted? | 12 B what? | 13 Z a friend. only that. |
14 B then he is not like me: I have a friend | 15 Z yes, and your friend wants hot tea | 16 B no electricity and no tea: this is horror
"""
import math
import random

try:
    import bpy
    import cast as C
    import court as Q
    import kit as K
    import sea5 as Z5
    import villa as V
    from f402_crowd import place
    from f409_hit import vapour
    from f503_spots import bolt, lakehouse
    from f505_contest import warm
    from f508_tenth import stars
    from f512_horse import oak
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_shadow", "s_flee", "s_storm")
SOURCES = [(7, 7, "UCAR"), (9, 9, "NBC News")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_shadow)), dict(t0=w(0) - .2, f=live(s_flee)), dict(t0=w(1) - .3, f=live(s_bolt)), dict(t0=w(2) - .25, f=live(s_mirror)), dict(t0=w(3) - .3, f=live(s_statue)), dict(t0=w(4) - .25, f=live(s_page)),
            dict(t0=w(5) - .3, f=live(s_theatre)), dict(t0=w(6) - .3, f=live(s_tilt)), dict(t0=w(7) - .3, f=live(s_storm)), dict(t0=w(8) - .25, f=live(s_me)), dict(t0=w(9) - .3, f=live(s_inkrain)), dict(t0=w(10) - .3, f=live(s_corner)),
            dict(t0=w(11) - .3, f=live(s_side)), dict(t0=w(13) - .3, f=live(s_alone)), dict(t0=w(14) - .3, f=live(s_friend)), dict(t0=w(15) - .3, f=live(s_pot)), dict(t0=w(16) - .3, f=live(s_horror))]


def show(E, on):
    for o in E.children_recursive:
        o.hide_render = not on


def moon(k=1., tgt=(0, 0, 1.1)):
    return [K.light("AREA", (-2.4, -3.2, 3.0), 85 * k, (.50, .68, 1), 1.3, tgt), K.light("AREA", (2.6, -2.8, 1.6), 40 * k, (1, .66, .36), 1., tgt)]


class Creature:
    """The creature of the book, not of the cinema: eight feet tall, yellow skin, black hair, and the eyes of a child. Faces -y."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1.):
        E = self.E = K.empty("cre", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        B = self.B = K.empty("cb", (0, 0, 0), E)
        sk = K.pbr("csk", (.74, .56, .20), .5, sss=.3, coat=.1)
        cl = K.pbr("ccl", (.10, .13, .20), .85, bump=.4, bscale=50)
        ha = K.pbr("cha", (.010, .010, .016), .35, coat=.5)
        for q in (-1, 1):
            K.tube("l", [(q * .16, 0, .95), (q * .18, .0, .5), (q * .18, 0, .08)], .115, K.pbr("ctr", (.12, .08, .06), .85), B, taper=(1.2, 1, .9))
            K.prim("ico_sphere", "f", K.pbr("gsh", (.02, .012, .01), .15, coat=1.), B, loc=(q * .19, -.09, .07), scale=(.12, .22, .08), subdivisions=4)
        V.lathe("b", [(.36, .70), (.37, .80), (.33, 1.10), (.38, 1.45), (.42, 1.70), (.30, 1.86), (.12, 1.93)], cl, B, n=60, sy=.72, wave=.03, k=7)
        for x, z, a, c in ((-.18, 1.25, .1, (.34, .16, .05)), (.17, 1.02, -.15, (.20, .24, .10)), (.12, 1.52, .2, (.30, .06, .05))):       # patches
            K.prim("cube", "p", K.pbr("cp%.2f" % x, c, .9, bump=.5, bscale=60), B, loc=(x, -.262, z), rot=(.05, a, x * .9), scale=(.085, .012, .085), bevel=.01, size=2)
        H = self.H = K.empty("ch", (0, -.02, 1.92), B)
        o = K.prim("ico_sphere", "h", sk, H, loc=(0, 0, .26), scale=(.235, .22, .30), subdivisions=5)
        for w in o.data.vertices:
            w.co.x *= 1 + .10 * max(0, -w.co.z - .3)
        K.prim("ico_sphere", "n", sk, H, loc=(0, -.225, .22), scale=(.038, .05, .05), subdivisions=4)
        self.eyes = Z5.eyes(H, .068, .092, -.175, .31)
        self.lids = []
        for q in (-1, 1):
            u = K.prim("uv_sphere", "li", sk, H, loc=(q * .092, -.175, .31), scale=(.075, .056, .081), segments=32, ring_count=20)
            K.keep(u, lambda c: c.z > .01)
            u.rotation_euler = (-.45, q * .25, 0)
            self.lids.append(u)
            K.prim("ico_sphere", "e", sk, H, loc=(q * .235, .02, .25), scale=(.03, .05, .065), subdivisions=3)
        self.mo = K.tube("m", [(-.075, .010, -.012), (-.03, -.006, .004), (.03, -.006, .004), (.075, .010, -.012)], .010, K.pbr("gmk", (.35, .06, .05), .5), H)
        self.mo.location = (0, -.205, .10)
        st = K.pbr("cst", (.16, .05, .05), .7)
        K.tube("s", [(-.19, -.135, .43), (-.12, -.19, .44), (-.05, -.21, .47)], .006, st, H)
        for k in range(4):
            K.tube("s", [(-.17 + .035 * k, -.165 - .01 * k, .415 + .008 * k), (-.168 + .035 * k, -.18 - .01 * k, .437 + .008 * k), (-.166 + .035 * k, -.165 - .01 * k, .46 + .008 * k)], .005, st, H)
        K.prim("ico_sphere", "k", ha, H, loc=(0, .035, .36), scale=(.250, .225, .235), subdivisions=5)
        for i in range(17):
            a = lerp(-.5, PI + .5, i / 16)
            K.tube("k", [(.17 * math.cos(a), .02 + .14 * math.sin(a), .52), (.265 * math.cos(a), .03 + .225 * math.sin(a), .34), (.285 * math.cos(a), .05 + .235 * math.sin(a), .08), (.27 * math.cos(a), .05 + .22 * math.sin(a), -.05 - .03 * (i % 3))], .046, ha, H, taper=(.6, 1.1, 1, .3))
        self.arms = []
        for q in (-1, 1):
            A = K.empty("ca", (q * .38, 0, 1.68), B)
            K.tube("a", [(0, 0, .02), (q * .07, -.02, -.26), (q * .08, -.02, -.52)], .100, cl, A, taper=(1.2, 1, .95))
            N = K.empty("cn", (q * .08, -.02, -.52), A)
            K.tube("a", [(0, 0, 0), (0, -.02, -.20), (0, -.04, -.40)], .085, cl, N, taper=(1.1, 1, .9))
            K.prim("ico_sphere", "d", sk, N, loc=(0, -.05, -.50), scale=(.085, .075, .115), subdivisions=4)
            for k in range(4):
                K.tube("d", [(-.055 + .036 * k, -.05, -.56), (-.06 + .038 * k, -.07, -.66), (-.055 + .036 * k, -.10, -.72)], .021, sk, N, taper=(1, 1, .7))
            self.arms.append((q, A, N))

    def pose(self, t, look=(0, 0), wide=0., arms=((0, .1), (0, .1)), nod=0., yaw=0., tilt=0., smile=-1., blink=9., lean=0., lid=0.):
        """arms = (lift forward, bend) for right and left."""
        self.B.rotation_euler = (lean, .012 * math.sin(t * 1.3), 0)
        self.H.rotation_euler = (nod, tilt, yaw)
        Z5.look(self.eyes, look[0], look[1], .068, blink, wide)
        for u in self.lids:
            u.rotation_euler.x = -.55 + 1.3 * lid
        self.mo.scale.z = -2.2 * smile
        for (q, A, N), (a, b) in zip(self.arms, arms):
            A.rotation_euler, N.rotation_euler = (-a, 0, 0), (-b, 0, 0)


def s_shadow(S, T):
    """Out goes the candle. Then the sky takes a photograph."""
    H = V.Hall(31, fire=False)
    b = V.burghi(False)
    V.desk((-1.0, .20, 0), .15)
    cn = V.candle((-.80, .12, .725), .15)
    M = V.Guest("mary", (-1.30, .95, 0), .3)
    LS = K.light("SPOT", (.72, -1.55, .30), 0, (.72, .85, 1), .015, (-.6, 2.6, 2.0), angle=120)
    moon(.55)

    def anim(t, lt, u):
        out = .75
        k = max(V.zap(lt, (1.15,)), .8 * V.zap(lt, (1.75,)), .35 * (lt > 1.15) * ease(seg(lt, 1.15, 1.3)))
        H.move(t, (1.15, 1.75))
        LS.data.energy = 2600 * k
        V.flick(cn, t, 1. if lt < out - .25 else max(0., (out - lt) / .25), 1.5 * (lt > .3))
        place(b, .30, .10, 0, lerp(-.6, .05, ease(seg(lt, .8, 1.1))))
        C.act(t, 0, look=(lerp(-.7, 0, ease(seg(lt, .9, 1.2))), .1), wide=.3 + .4 * k, brow=-.4, arms=(lerp(.6, 2.3, ease(seg(lt, 1.0, 1.3))), lerp(.6, 2.3, ease(seg(lt, 1.0, 1.3)))), blink=lt - .55)
        s = ease(seg(lt, 1.2, 1.4))
        M.pose(t, look=(.8, lerp(-.2, .9, s)), wide=s, brow=.9 * s, mouth=.9 * s, smile=0, lean=-.10 * s, blink=lt - .4, hands=[(-.20, -.30, lerp(.95, 1.25, s)), (.20, -.30, lerp(.95, 1.25, s))])
        cam((lerp(-1.6, -.5, ease(u)), lerp(-3.2, -4.2, ease(u)), lerp(.9, 1.0, u)), (lerp(-.5, -.30, ease(u)), .4, lerp(1.0, 1.65, ease(u))), 25, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_flee(S, T):
    """Three writers run in a circle. He runs with them; it looks like a game."""
    H = V.Hall(32)
    tb = K.empty("tb")
    wd = K.pbr("hwd", (.16, .055, .025), .4, coat=.4, bump=.5, bscale=5, col2=(.09, .028, .014), cscale=2)
    K.prim("cylinder", "t0", wd, tb, loc=(0, 0, .70), radius=.62, depth=.05, vertices=70, bevel=.015)
    V.lathe("t1", [(.30, 0), (.26, .05), (.08, .14), (.06, .4), (.09, .60), (.05, .68)], wd, tb, n=40)
    cn = V.candle((0, 0, .725), .15)
    b = V.burghi(False)
    G = [(V.Guest(k, (0, 0, 0), 0, .9), i) for i, k in enumerate(("doctor", "poet", "mary"))]
    warm(.9)
    moon(.5)

    def anim(t, lt, u):
        H.move(t, (.5, 1.6))
        V.flick(cn, t, 1, 1.2)
        for g, i in G:
            a = -.9 - 2.6 * lt - .72 * i
            g.R.location = (1.32 * math.cos(a), .15 + 1.05 * math.sin(a), 0)
            g.R.rotation_euler.z = math.atan2(1.05 * -math.cos(a), 1.32 * math.sin(a)) + PI / 2          # they face the way they run
            s = math.sin(lt * 16 + i * 2)
            g.pose(t, look=(.2, .2), wide=.9, brow=.9, mouth=.8, smile=0, lean=.16, roll=.08 * s, hop=.07 * abs(s), blink=9, hands=[(-.30, -.28, 1.42 + .10 * s), (.30, -.28, 1.42 - .10 * s)])
        a = -.9 - 2.6 * lt - .72 * 3.15
        place(b, 1.32 * math.cos(a), .15 + 1.05 * math.sin(a), 0, math.atan2(1.05 * -math.cos(a), 1.32 * math.sin(a)) + PI / 2)
        C.act(t, T.amp(t, "B"), look=(0, .1), wide=.5, brow=-.6, tilt=.1 * math.sin(lt * 8), arms=(1.5, 1.5), blink=lt - .8)
        cam((lerp(-1.3, 1.0, ease(u)), lerp(-3.6, -4.0, u), lerp(2.3, 1.5, u)), (0, .15, lerp(.85, .95, u)), 26, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_bolt(S, T):
    """The evidence, seen from above."""
    H = V.Hall(33, fire=False)
    b = V.burghi(False)
    z, sc, A = V.ziad((.95, .10, 0), -.55)
    moon(1.)
    BK = K.light("AREA", (-.6, 1.8, 2.6), 0, (.75, .88, 1), .8, (-.3, 0, 1.5))
    SP = [(K.prim("ico_sphere", "sp", K.pbr("spk2", (.7, .9, 1), .4, emit=(.55, .8, 1), es=5.), None, subdivisions=2, radius=.010), i) for i in range(16)]

    def anim(t, lt, u):
        W = T.w(1, min(3, len(T.lines[1]["words"]) - 1)) - T.w(1) + .3
        k = H.move(t, (W + .25, W + .95))
        BK.data.energy = 120 + 1500 * k
        place(b, -.30, 0, 0, .25)
        C.act(t, 0, look=(.2, lerp(.2, 1., ease(seg(lt, .4, .7)))), wide=.4, brow=-.5, nod=-.05, tilt=.05, arms=(.6, .7), blink=lt - 1.1)
        hands(z, HANG, ((.30, -.24, 1.0, .1, .5), (-.60, -.36, 1.66, .5, .1)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.4, lids=0, jaw=T.amp(t, "Z"), yaw=-.25, pitch=.0, blink=lt - .8)
        sc.rotation_euler = (.05, .1 * math.sin(lt * 3), 0)
        for o, i in SP:                                          # small sparks round the bolt
            q = (lt * 2.2 + i / 16) % 1
            a = i * 2.4
            o.location = (-.30 + .20 * q * math.cos(a), .20 * q * math.sin(a), 1.92 + .20 * q * (1.6 - q) * (.5 + .5 * math.sin(i)))
            o.scale = (1 - q,) * 3
        cam((lerp(-1.6, .1, ease(u)), lerp(-2.3, -3.0, u), lerp(2.7, 1.7, ease(u))), (lerp(-.25, .12, u), 0, lerp(1.55, 1.38, u)), 28, roll=lerp(.12, -.05, u))
        return {}
    return anim


def s_mirror(S, T):
    """He asks the only person in the house who looks like him."""
    K.world((.01, .014, .03), 1)
    wl = K.pbr("hwl", (.035, .13, .115), .85, bump=.3, bscale=30, col2=(.05, .17, .14), cscale=5)
    K.prim("cube", "w", wl, None, loc=(0, 1.4, 1.6), scale=(4, .05, 2.4), size=2)
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    MR = K.empty("mr", (.10, 1.12, 1.50))
    MR.rotation_euler.z = -.30
    K.prim("cylinder", "m0", K.pbr("mir", (.92, .95, .97), .012, 1.), MR, rot=(PI / 2, 0, 0), scale=(.62, .80, 1), radius=1., depth=.02, vertices=100)
    K.prim("torus", "m1", go, MR, rot=(PI / 2, 0, 0), scale=(.66, .84, 1), major_radius=1., minor_radius=.07, major_segments=100)
    for k in range(18):
        a = 2 * PI * k / 18
        K.prim("ico_sphere", "m2", go, MR, loc=(.72 * math.cos(a), -.03, .91 * math.sin(a)), scale=(.065, .04, .065), subdivisions=3)
    b = V.burghi(False)
    CL = K.prim("ico_sphere", "cl", K.pbr("clt", (.85, .20, .16), .9, sss=.2, bump=.8, bscale=40), None, subdivisions=4, radius=.09)
    for x in (-1.15, 1.35):
        c = V.candle((x, 1.15, 1.35), .15)
    K.light("AREA", (-1.6, -.6, 2.6), 60, (1, .74, .46), .8, (0, .2, 1.4))
    K.light("AREA", (2.0, -1.4, 2.0), 50, (.5, .68, 1), .8, (0, .2, 1.4))
    ST = K.pbr("spk2", (.7, .9, 1), .4, emit=(.55, .8, 1), es=5.)
    SR = K.empty("sr")
    for a in range(4):
        K.prim("cube", "s", ST, SR, rot=(0, a * PI / 4, 0), scale=(.10 if a % 2 == 0 else .05, .002, .005), size=2)

    def anim(t, lt, u):
        s = math.sin(lt * 11)
        place(b, -.30, .10, 0, PI - .32)
        C.act(t, T.amp(t, "B"), look=(.1, .3), wide=.3, brow=-.6, tilt=.12 * math.sin(lt * 2.5), arms=(2.7 + .06 * s, .7), blink=lt - .9)
        CL.location = (-.18 + .05 * s, .10, 1.93)
        CL.scale = (1, .8, .7)
        SR.location, SR.scale = (-.33, -.05, 1.96), (max(.01, math.sin(lt * 5)) * 1.3,) * 3
        cam((lerp(-1.7, -1.25, ease(u)), lerp(-1.9, -1.5, u), lerp(1.75, 1.60, u)), (lerp(-.05, .05, u), .8, lerp(1.45, 1.48, u)), 27, roll=lerp(-.08, .06, u))
        return {}
    return anim


def quill(par=None):
    E = K.empty("ql", (0, 0, 0), par)
    wh = K.pbr("qlf", (.94, .92, .86), .8, sss=.3)
    K.tube("q0", [(0, 0, 0), (.02, .02, .16), (.05, .05, .36)], .006, K.pbr("dpp", (.93, .87, .72), .85), E, taper=(.5, 1, .7))
    n = 26
    v = []
    for i in range(n + 1):
        q = i / n
        c = Vector((lerp(.012, .06, q), lerp(.01, .06, q), lerp(.12, .44, q)))
        w = .042 * math.sin(PI * min(1, q * 1.02)) ** .6 * (1 + .10 * math.sin(i * 1.9))
        v += [c + Vector((-w, 0, .02)), c, c + Vector((w * .8, 0, .02))]
    K.mesh("q1", v, [(3 * i + j, 3 * i + j + 1, 3 * i + j + 4, 3 * i + j + 3) for i in range(n) for j in range(2)], wh, E).modifiers.new("t", "SOLIDIFY").thickness = .003
    return E


def s_statue(S, T):
    """Nobody moves. The model stands on one wheel; that is not easy."""
    H = V.Hall(34)
    M = V.Guest("mary", (-1.05, .30, .0), .75)
    D = V.desk((-.78, -.30, 0), .75)
    QL = quill()
    b = V.burghi(False)
    P = K.prim("cylinder", "pd", K.pbr("mrb", (.72, .70, .68), .25, coat=.5, bump=.1, bscale=6, col2=(.52, .50, .50), cscale=2), None, loc=(1.0, .15, .14), radius=.42, depth=.28, vertices=60, bevel=.03)
    z, sc, A = V.ziad((.05, .95, 0), .1)
    warm(.9)
    moon(.7)
    r = random.Random(4)
    PG = [(K.prim("cube", "pg", K.pbr("dpp", (.93, .87, .72), .85, sss=.2, bump=.15, bscale=30), None, scale=(.10, .13, .001), size=2), r.uniform(0, 6.3), r.uniform(.3, .8), i / 7) for i in range(7)]

    def anim(t, lt, u):
        H.move(t, (.3, 1.3))
        q = lt * 20
        tip = Vector((-.83 + .05 * math.sin(lt * 2.4), -.40, .745)) + Vector((.045 * math.sin(q), .015 * math.cos(q * .5), .008 * abs(math.sin(q))))
        QL.location, QL.rotation_euler = tip, (.2, .35 + .12 * math.sin(q), .3)
        M.pose(t, look=(.75 * (lt % .9 < .4), -.6 + .8 * (lt % .9 < .4)), wide=.5, brow=.7, smile=.5, lean=.14, yaw=.35 * (lt % .9 < .4), blink=lt - 1.3, hands=[(-.12, -.46, .84), (.14, -.42, .84)])
        w = math.sin(lt * 13) * (.02 + .03 * u)                    # the statue begins to shake
        place(b, 1.0, .15, .28, -.45)
        b.rotation_euler.y = w
        C.act(t, 0, look=(-.5, .1), wide=.7, brow=-.6, tilt=-w * 2, arms=(2.7, 1.3), blink=9)
        hands(z, HANG, ((.34, -.44, 1.15, .1, .9), (-.34, -.44, 1.15, .1, .9)), ease(seg(lt, .05, .35)))
        K.face(z, brows=.5, lids=0, jaw=T.amp(t, "Z"), yaw=lerp(.35, -.3, ease(seg(lt, .7, 1.1))), pitch=.0, blink=lt - .9)
        sc.rotation_euler = (.05, .1 * math.sin(lt * 3), 0)
        for o, a, d, p in PG:                                       # finished pages leave the table
            k = (lt * .8 + p) % 1
            o.location = (-1.0 - .9 * k * d - .2, -.35 + .5 * math.sin(a) * k, .75 + 1.0 * math.sin(PI * k) - .72 * k * k)
            o.rotation_euler = (5 * k + a, 3 * k, a)
        cam((lerp(1.5, -.4, ease(u)), lerp(-3.7, -4.0, u), lerp(.8, 1.45, u)), (0, .1, lerp(1.08, 1.12, u)), 26, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_page(S, T):
    """What a sheet of paper sees while somebody writes on it."""
    K.world((.02, .022, .05), 1)
    wd = K.pbr("hwd", (.16, .055, .025), .4, coat=.4, bump=.5, bscale=5, col2=(.09, .028, .014), cscale=2)
    for i in range(9):                                       # the ceiling
        K.prim("cube", "bm", wd, None, loc=(-3.2 + .8 * i, 1.5, 3.7), scale=(.10, 4, .12), bevel=.02, size=2)
    K.prim("cube", "ce", K.pbr("hcl", (.10, .16, .20), .9), None, loc=(0, 1.5, 3.95), scale=(6, 6, .05), size=2)
    M = V.Guest("mary", (.38, .78, -.10), .15)
    b = V.burghi(False)
    ink = K.pbr("inl", (.012, .02, .10), .3, coat=.6)
    QL = quill()
    QL.scale = (.9,) * 3
    L = []
    r = random.Random(9)
    for j in range(3):                                       # lines of handwriting, floating on a page that we look through
        pts = []
        for i in range(260):
            f = i / 2.9
            x = lerp(.44, -.44, i / 259)
            pts.append((x, -.02 - .065 * j + .013 * math.sin(f * 1.15) + .009 * math.sin(f * .47 + j), .60))
        L.append(pts)
    OB = [K.mesh("ln", [(0, 0, 0)] * (260 * 4), [(i * 4 + q, i * 4 + (q + 1) % 4, (i + 1) * 4 + (q + 1) % 4, (i + 1) * 4 + q) for i in range(259) for q in range(4)], ink) for _ in L]
    K.light("AREA", (-1.4, -.3, 1.0), 34, (1, .70, .40), .6, (.1, .4, 1.4))
    K.light("AREA", (1.6, -.5, 1.6), 30, (.5, .68, 1), .8, (0, .4, 1.4))
    K.light("AREA", (0, 2.0, 2.6), 60, (.6, .75, 1), .8, (0, .3, 1.4))

    def anim(t, lt, u):
        W = T.we(4) - T.w(4) + .7
        tot = min(1, .30 + .75 * lt / W) * 3
        tip = None
        for j, (o, pts) in enumerate(zip(OB, L)):
            k = max(0, min(1, tot - j))
            for i in range(260):
                x, y, z = pts[min(i, int(k * 259))] if k > 0 else (0, 0, -9)
                h = .0030 * (1 + .5 * math.sin(i * .4 + 1))
                for q, (a, c) in enumerate(((-h, -h), (h, -h), (h, h), (-h, h))):
                    o.data.vertices[i * 4 + q].co = (x + a, y + c, z)
            o.data.update()
            if 0 < k < 1 or (j == 2 and k >= 1):
                tip = pts[min(259, int(k * 259))]
        tip = Vector(tip or L[0][30])
        QL.location, QL.rotation_euler = tip, (.45, -.35, .4)
        M.pose(t, look=(-.2, -.8), wide=.2, brow=.4, smile=.3, lean=.42, pitch=.35, blink=lt - .5, hands=[(-.32, -.52, .98), (.10, -.44, .98)])
        k = ease(seg(lt, .1, .6))
        place(b, lerp(-1.15, -.46, k), .52, -.10 - .15, .25)
        b.rotation_euler.x = .22 * k
        C.act(t, T.amp(t, "B"), look=(.3, -.7), wide=.6, brow=-.4, nod=.25, tilt=.15, arms=(.5, .5), blink=lt - .9)
        cam((lerp(.12, -.10, u), lerp(-.42, -.34, u), lerp(.06, .10, u)), (lerp(.02, -.03, u), .16, 1.10), 19, roll=lerp(.14, -.08, u))
        return {}
    return anim


def s_theatre(S, T):
    """The book opens like a small theatre: a creature stands up, and its maker runs away."""
    K.world((.010, .008, .022), 1)
    pp, cv = K.pbr("dpp", (.93, .87, .72), .85, sss=.2, bump=.15, bscale=30), K.pbr("cvr", (.32, .02, .05), .55, coat=.3, bump=.3, bscale=30)
    K.prim("cube", "tb", K.pbr("hwd", (.16, .055, .025), .4, coat=.4, bump=.5, bscale=5, col2=(.09, .028, .014), cscale=2), None, loc=(0, 0, -.12), scale=(8, 6, .05), size=2)
    for q in (-1, 1):
        K.prim("cube", "b0", cv, None, loc=(q * 1.75, 0, -.045), scale=(1.78, 1.30, .025), bevel=.02, size=2)
        for k in range(5):
            K.prim("cube", "b1", pp, None, loc=(q * (1.68 - .015 * k), 0, -.012 + .012 * k), scale=(1.66 - .015 * k, 1.22, .006), size=2)
    ink = K.pbr("inl", (.012, .02, .10), .3, coat=.6)
    for q in (-1, 1):
        for j in range(5):
            K.tube("wr", [(q * 1.7 + lerp(-1.3, 1.3, i / 30), -.62 - .11 * j + .025 * math.sin(i * 1.7 + j), .052) for i in range(31)], .006, ink)
    PP = K.empty("pp")                                          # pop-up: mountains, a tower, a moon of card
    def card(nm, pts, col, y, th=.02):
        m = K.pbr("cd" + nm, col, .85, sss=.1, bump=.2, bscale=40)
        o = K.mesh(nm, [(x, 0, z) for x, z in pts], [tuple(range(len(pts)))], m, K.empty("cd", (0, y, .05), PP), smooth=False)
        o.modifiers.new("t", "SOLIDIFY").thickness = th
        return o.parent
    CD = [card("mt", [(-2.6, 0), (-2.1, .9), (-1.7, .6), (-1.1, 1.7), (-.6, 1.0), (.1, 1.9), (.7, 1.05), (1.3, 1.6), (1.9, .8), (2.6, 0)], (.10, .16, .34), 1.05),
          card("mu", [(-2.8, 0), (-2.0, .6), (-1.2, .3), (-.3, .95), (.5, .4), (1.2, .85), (2.1, .4), (2.8, 0)], (.16, .28, .46), .75),
          card("tw", [(1.25, 0), (1.25, 1.35), (1.15, 1.35), (1.15, 1.55), (1.25, 1.55), (1.25, 1.47), (1.35, 1.47), (1.35, 1.55), (1.47, 1.55), (1.47, 1.47), (1.58, 1.47), (1.58, 1.55), (1.68, 1.55), (1.68, 1.35), (1.60, 1.35), (1.60, 0)], (.34, .20, .30), .45)]
    lit = K.pbr("fwi", (1, .7, .3), .4, emit=(1, .42, .09), es=2.2)
    for z in (.5, 1.0):
        K.prim("cube", "wn", lit, CD[2], loc=(1.43, -.02, z), scale=(.07, .012, .11), size=2)
    MN = K.prim("cylinder", "mn", K.pbr("mnc", (1, .92, .66), .8, emit=(1, .82, .45), es=.6), PP, loc=(-1.5, 1.2, 2.15), rot=(PI / 2, 0, 0), radius=.34, depth=.02, vertices=60)
    CR = Creature((-.35, .15, .05), .15, .78)
    M = V.Guest("doctor", (.95, -.15, .05), .6, .86)
    K.prim("cube", "co", K.pbr("lbc", (.92, .92, .90), .8, sss=.1), M.B, loc=(0, .03, .62), scale=(.24, .19, .30), bevel=.08, size=2)   # a white coat
    LT = K.light("AREA", (0, -1.6, .35), 0, (1, .82, .55), .7, (0, .4, 1.4))
    K.light("AREA", (-3, -3.5, 3.6), 210, (1, .80, .56), 1.4, (0, 0, .8))
    K.light("AREA", (3, 1.5, 3.2), 230, (.45, .6, 1), 1.4, (0, 0, .8))
    BT = bolt((1.42, .42, 3.2), (1.42, .42, 1.62), 3, .02)

    def anim(t, lt, u):
        w = lambda i: T.w(5, min(i, len(T.lines[5]["words"]) - 1)) - T.w(5) + .3
        LT.data.energy = 60
        for i, c in enumerate(CD):
            k = seg(lt, .05 + .10 * i, .45 + .10 * i)
            c.rotation_euler.x = (1 - ease(k)) * PI / 2 * .98 - .10 * math.sin(min(1, max(0, (lt - .45 - .1 * i) / .5)) * PI)
        MN.location.z = lerp(.2, 2.15, ease(seg(lt, .2, .8)))
        up = ease(seg(lt, .25, w(2) + .2))                          # it stands up out of the page
        CR.E.scale = (.78, .78, .78 * max(.02, up))
        f = ease(seg(lt, w(5) - .1, w(5) + .4))                      # the maker is afraid
        g = ease(seg(lt, w(5) + .4, w(5) + 1.6))
        CR.pose(t, look=(.8, -.4), wide=.6 * (1 - f), arms=((.25, .3), (lerp(.2, 1.25, ease(seg(lt, w(3), w(4) + .3))), .15)), yaw=.55, nod=.05, tilt=.12 * f, smile=lerp(.6, -.9, f), blink=lt - 1.2, lid=.35 * f)
        M.R.location = (lerp(.95, 2.75, g), lerp(-.15, -.35, g), .05 + .08 * abs(math.sin(lt * 14)) * (0 < g < 1))
        M.R.rotation_euler.z = lerp(-.95, 1.35, ease(seg(lt, w(5) + .15, w(5) + .5)))
        M.pose(t, look=(0, lerp(.6, .1, g)), wide=f, brow=.9 * f, mouth=.8 * f, smile=.6 * (1 - f), lean=lerp(-.05, .16, g), blink=lt - .9, hands=[(-.26, -.26, lerp(1.0, 1.45, f)), (.26, -.26, lerp(1.0, 1.45, f))])
        show(BT, 0 < lt - w(1) < .12 or .2 < lt - w(1) < .30)
        cam((lerp(-1.8, 1.0, ease(u)), lerp(-4.6, -4.2, u), lerp(1.9, 1.25, u)), (lerp(.05, .30, u), .1, lerp(.80, .98, u)), 27, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_tilt(S, T):
    """He tries to read the title from every direction."""
    H = V.Hall(35)
    b = V.burghi(False)
    BK = K.empty("bk", (.36, -.30, 1.02))
    cv = K.pbr("cvr", (.32, .02, .05), .55, coat=.3, bump=.3, bscale=30)
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("cube", "b0", cv, BK, scale=(.27, .035, .36), bevel=.012, size=2)
    K.prim("cube", "b1", K.pbr("dpp", (.93, .87, .72), .85, sss=.2, bump=.15, bscale=30), BK, loc=(.012, .0, 0), scale=(.268, .026, .345), size=2)
    for a, c, x, z in ((.22, .006, 0, .30), (.22, .006, 0, -.30), (.006, .30, -.22, 0), (.006, .30, .22, 0)):
        K.prim("cube", "b2", go, BK, loc=(x, -.038, z), scale=(a, .004, c), size=2)
    K.tube("b3", [(.02, -.040, .20), (-.05, -.040, .06), (.04, -.040, .04), (-.02, -.040, -.14)], .014, go, BK)   # a gold lightning
    M = V.Guest("mary", (.42, .12, 0), -.1)
    warm(1.)
    moon(.6)

    def anim(t, lt, u):
        H.move(t, (.4,))
        BK.location, BK.rotation_euler = (.42 + .015 * math.sin(lt * 2), -.32, 1.00), (-.12, .05 * math.sin(lt * 2), -.05)
        M.pose(t, look=(-.7, .1), wide=.2, brow=.6, smile=.8, blink=lt - .8, hands=[(-.30, -.34, .98), (.30, -.34, .98)])
        a = math.sin(lt * 2.6)
        place(b, -.66, -.30, 0, .55)
        b.rotation_euler.y = .16 * a
        C.act(t, T.amp(t, "B"), look=(.6, -.35), wide=.6, brow=-.5, tilt=.45 * a, arms=(.7, .9), blink=lt - 1.)
        cam((lerp(.9, -.6, ease(u)), lerp(-2.6, -3.1, u), lerp(1.55, 1.2, u)), (lerp(.0, -.05, u), 0, lerp(1.12, 1.15, u)), 27, roll=lerp(-.12, .10, u))
        return {}
    return anim


def s_storm(S, T):
    """The name is said, and the whole lake answers."""
    from f503_spots import tempest
    mv = tempest(81, 7)
    H = lakehouse((0, 5.0, .1), 1.35)
    BS = [bolt((x, 9, 9), (x2, 8, 2.5), i + 4, .035) for i, (x, x2) in enumerate(((-3.6, -2.2), (3.0, 4.4), (.6, -.4)))]
    r = random.Random(6)
    BT = []
    bk = K.pbr("btb", (.02, .015, .03), .6)
    for i in range(16):                                      # bats leave the roof; they have heard the name too
        E = K.empty("bt")
        K.prim("ico_sphere", "a", bk, E, scale=(.05, .07, .05), subdivisions=3)
        w = [K.mesh("w", [(0, -.05, 0), (q * .16, -.09, .03), (q * .30, -.02, 0), (q * .22, .05, 0), (q * .12, .03, 0), (0, .06, 0)], [(0, 1, 2, 3, 4, 5)], bk, E, smooth=False) for q in (-1, 1)]
        BT.append((E, w, r.uniform(-1, 1), r.uniform(.6, 1.5), r.uniform(0, 1), r.uniform(2.5, 4.5)))

    def anim(t, lt, u):
        z = (.30, .62, 1.05)
        mv(t, lt, z)
        for o, s in zip(BS, z):
            show(o, 0 < lt - s < .10 or .15 < lt - s < .26)
        for E, w, a, b, p, v in BT:
            k = max(0, lt - .30 - .25 * p)
            E.location = (a * (1 + v * k), 4.6 - 3.2 * k * b, 3.6 + b * 1.2 * k + .15 * math.sin(lt * 7 + 9 * p))
            E.rotation_euler = (.3, .3 * a, a * .8)
            for q, o in zip((-1, 1), w):
                o.rotation_euler.y = -q * .8 * math.sin(lt * 26 + 6 * p)
        cam((lerp(-1.8, -.3, ease(u)), lerp(-6.5, -3.6, ease(u)), lerp(.7, 1.6, u)), (0, 4, lerp(2.0, 2.3, u)), 26, roll=lerp(.12, -.04, u) + .02 * math.sin(lt * 40) * math.exp(-3 * lt))
        return {}
    return anim


def s_me(S, T):
    """The longest second in the life of a robot."""
    H = V.Hall(36, fire=False)
    b = V.burghi(False)
    KY = K.light("AREA", (-1.2, -1.6, 2.4), 60, (.62, .78, 1), .5, (0, 0, 1.5))
    K.light("AREA", (1.6, -1.2, 1.2), 26, (1, .60, .30), .6, (0, 0, 1.5))
    K.light("AREA", (.6, 1.8, 2.4), 90, (.5, .7, 1), .6, (0, 0, 1.6))

    def anim(t, lt, u):
        k = H.move(t, (.15,))
        KY.data.energy = 60 + 420 * k
        W = T.w(8, min(1, len(T.lines[8]["words"]) - 1)) - T.w(8) + .25
        place(b, 0, 0, 0, .12)
        C.act(t, T.amp(t, "B"), look=(lerp(0, -.15, u), lerp(-.5, .25, ease(seg(lt, W - .2, W + .2)))), wide=.8, brow=-1., nod=lerp(.12, -.02, u), tilt=lerp(-.05, .10, u), arms=(1.5, .5), blink=lt - W + .15)
        cam((lerp(-.55, .18, ease(u)), lerp(-2.3, -1.45, ease(u)), lerp(1.35, 1.52, u)), (0, 0, lerp(1.50, 1.56, u)), 29, roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_inkrain(S, T):
    """It rains on the table too, one small cloud, and the drops are words."""
    H = V.Hall(37)
    V.desk((.10, -.10, 0), 0)
    z, sc, A = V.ziad((-.95, .10, 0), .55)
    M = V.Guest("mary", (.95, .25, 0), -.5)
    CL = K.empty("cl", (.08, -.18, 1.55))
    cm = K.pbr("icl", (.16, .19, .32), .95, sss=.3)
    for x, zz, r in ((-.19, -.02, .13), (0, .04, .18), (.19, -.02, .14), (-.08, -.07, .13), (.10, -.07, .13)):
        K.prim("ico_sphere", "c0", cm, CL, loc=(x, 0, zz), scale=(r, r * .8, r), subdivisions=4)
    e = Z5.eyes(CL, .035, .055, -.145, .03)
    ink = K.pbr("inl", (.012, .02, .10), .3, coat=.6)
    r = random.Random(5)
    DR = [(K.prim("ico_sphere", "d", ink, None, scale=(.007, .007, .024), subdivisions=2), r.uniform(-.20, .20), r.uniform(-.12, .10), r.random()) for _ in range(46)]
    LN = [K.mesh("ln", [(0, 0, 0)] * (50 * 4), [(i * 4 + q, i * 4 + (q + 1) % 4, (i + 1) * 4 + (q + 1) % 4, (i + 1) * 4 + q) for i in range(49) for q in range(4)], ink) for _ in range(6)]
    warm(1.)
    moon(.7)
    K.light("AREA", (.1, -1.6, .9), 18, (1, .82, .6), .4, (.1, -.1, 1.1))

    def anim(t, lt, u):
        W = T.we(9) - T.w(9) + .3
        H.move(t, (1.2, W - .5))
        CL.location = (.08 + .03 * math.sin(lt * 1.6), -.18, 1.52 + .02 * math.sin(lt * 2.3))
        Z5.look(e, .5 * math.sin(lt * 1.5), -.4, .035, lt - 1.8)
        for o, x, y, p in DR:
            q = (lt * 1.5 + p) % 1
            o.location = (.08 + x, -.18 + y, lerp(1.42, .745, q))
        for j, o in enumerate(LN):
            k = max(0, min(1, seg(lt, .3, W) * 6 - j))
            for i in range(50):
                f = min(i / 49, k)
                x, y = .08 + .10 - .20 * f, -.09 - .034 * j + .008 * math.sin(f * 70 + j)
                for q, (a, c) in enumerate(((-.002, -.002), (.002, -.002), (.002, .002), (-.002, .002))):
                    o.data.vertices[i * 4 + q].co = (x + a, y + c, .744 if k > 0 else -5)
            o.data.update()
        hands(z, HANG, ((.46, -.46, 1.22, .3, .8), (-.32, -.26, 1.0, .1, .5)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.3, lids=0, jaw=T.amp(t, "Z"), yaw=lerp(-.2, .3, ease(seg(lt, 1.1, 1.5))), pitch=.08, blink=lt - .9)
        sc.rotation_euler = (.05, .1 * math.sin(lt * 2), 0)
        M.pose(t, look=(-.4, -.4), wide=.3, brow=.6, smile=.8, blink=lt - 1.5, hands=[(-.10, -.26, 1.12), (.10, -.26, 1.12)])
        cam((lerp(1.6, -.5, ease(u)), lerp(-3.0, -3.3, u), lerp(1.75, 1.2, u)), (.02, 0, lerp(1.14, 1.18, u)), 27, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_corner(S, T):
    """The smallest corner of a very large room."""
    H = V.Hall(38)
    b = V.burghi(False)
    V.armchair((1.75, 1.55, 0), -.75, (.05, .10, .24), 1.0)
    LM = K.light("SPOT", (.9, -.6, 4.0), 0, (.62, .78, 1), .3, (1.68, 1.45, .7), angle=30)
    moon(.45, (1, 1, 1))
    cn = V.candle((.95, 1.2, .0), .16)
    r = random.Random(2)
    PT = [(K.prim("ico_sphere", "du", K.pbr("mote", (.8, .9, 1), .5, emit=(.6, .75, 1), es=.7), None, subdivisions=1, radius=.006), r.uniform(.8, 2.4), r.uniform(.4, 1.7), r.uniform(.3, 2.8), r.uniform(0, 6)) for _ in range(60)]

    def anim(t, lt, u):
        W = T.we(10) - T.w(10) + .3
        H.move(t, (), 1 - .45 * u)
        LM.data.energy = 420
        V.flick(cn, t, lerp(1, .35, u))
        k = ease(seg(lt, W - .1, W + .8))                            # he goes to the chair and sits
        x, y = lerp(.55, 1.70, k), lerp(.45, 1.48, k)
        s = ease(seg(lt, W + .7, W + 1.3))
        place(b, x, y, .10 * s, lerp(.05, -.75, k))
        b.rotation_euler.x = 0
        C.act(t, T.amp(t, "B"), look=(lerp(-.2, 0, k), lerp(-.3, -.9, s)), wide=.2, brow=-1, nod=lerp(.10, .42, s), tilt=.10 * s, arms=(lerp(.5, .25, s), lerp(.5, .25, s)), blink=(lt - W - 1.5) if lt > W + 1 else lt - .8)
        for o, a, c, d, p in PT:
            o.location = (a + .10 * math.sin(lt * .5 + p), c, (d - .10 * lt) % 2.8 + .1)
        cam((lerp(-.6, .30, ease(u)), lerp(-1.9, -3.0, ease(u)), lerp(1.25, 1.75, u)), (lerp(.50, 1.15, ease(seg(u, .3, 1))), .8, lerp(1.25, 1.0, u)), 28, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_side(S, T):
    """A friend comes with a blanket. Lines 11 and 12."""
    H = V.Hall(39)
    b = V.burghi(False)
    V.armchair((.30, .30, 0), .10, (.05, .10, .24), 1.0)
    z, sc, A = V.ziad((-.62, .62, 0), .35)
    n = 22
    BL = K.mesh("bl", [(0, 0, 0)] * ((n + 1) * (n + 1)), [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)], K.pbr("blk", (.75, .22, .06), .95, sss=.2, bump=.9, bscale=45, col2=(.90, .62, .16), cscale=8))
    BL.modifiers.new("t", "SOLIDIFY").thickness = .02
    warm(1., (0, .2, 1.1))
    moon(.7)

    def anim(t, lt, u):
        H.move(t, ())
        W = T.w(12) - T.w(11) + .3
        q = ease(seg(lt, W - .15, W + .10))
        place(b, .30, .16, .10, -.12)
        C.act(t, T.amp(t, "B"), look=(lerp(-.1, -.7, q), lerp(-.8, .45, q)), wide=.5 * q, brow=lerp(-1, -.4, q), nod=lerp(.38, -.05, q), tilt=lerp(.10, -.10, q), arms=(.3, .3), blink=lt - W - .3)
        k = ease(seg(lt, .1, .8))                                     # the blanket lands on his shoulders
        for j in range(n + 1):
            for i in range(n + 1):
                a = lerp(-2.0, 2.0, i / n)
                h = j / n
                r = .30 + .16 * h
                x, y, zz = .30 + r * 1.05 * math.sin(a), .20 + r * .85 * math.cos(a), 1.26 - .62 * h + .02 * math.sin(a * 9) * h
                p = Vector((-.45 + .5 * (i / n - .5), .40 - .3 * h, 1.60 - .7 * h + .05 * math.sin(i * .8 + lt * 9)))
                BL.data.vertices[j * (n + 1) + i].co = p.lerp(Vector((x, y, zz)), k)
        BL.data.update()
        hands(z, ((.42, -.34, 1.45, .2, .8), (-.10, -.44, 1.45, .2, .8)), ((.66, -.38, 1.15, .1, 1.), (-.30, -.24, 1.0, .1, .5)), k)
        K.face(z, brows=.25, lids=.1, jaw=T.amp(t, "Z"), yaw=.45, pitch=.16, blink=lt - .8)
        sc.rotation_euler = (.08, .1 * math.sin(lt * 2), 0)
        cam((lerp(-1.3, .7, ease(u)), lerp(-3.0, -2.6, u), lerp(1.55, 1.25, u)), (lerp(-.12, .05, u), .2, lerp(1.18, 1.16, u)), 28, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_alone(S, T):
    """The creature of the book, on a hill of its pages. A firefly is not afraid."""
    K.world((.004, .007, .024), 1)
    Q.dusk(top=(.010, .020, .09), mid=(.04, .08, .24), low=(.18, .16, .36), sun=None, k=.9)
    stars(150, 82)
    pp = K.pbr("dpp", (.93, .87, .72), .85, sss=.2, bump=.15, bscale=30)
    g = K.terrain("hl", K.pbr("ngr", (.05, .11, .16), .95, bump=.6, bscale=14), (26, 22), 130, lambda x, y: .95 * math.exp(-(x * x + (y - .3) ** 2) / 4.2) + .10 * K.fbm(x * .5, y * .5, 1, 3) - .2)
    MN = K.prim("uv_sphere", "mn", K.pbr("mnm3", (.92, .90, .78), .9, bump=.6, bscale=3, emit=(.95, .92, .75), es=.75), None, loc=(1.9, 19, 5.6), scale=(3.3,) * 3, segments=70, ring_count=50)
    CR = Creature((0, .3, .62), .0, .92)
    r = random.Random(8)
    fl = K.pbr("ffl", (.8, 1, .3), .3, emit=(.65, 1, .16), es=5.)
    FF = [(K.prim("ico_sphere", "ff", fl, None, subdivisions=2, radius=.014), r.uniform(-3, 3), r.uniform(-1, 4), r.uniform(.6, 2.2), r.uniform(0, 6)) for _ in range(26)]
    HE = K.prim("ico_sphere", "hf", fl, None, subdivisions=3, radius=.022)
    HL = K.light("POINT", (0, -.6, 2), 5, (.75, 1, .35), .06)
    for i in range(130):                                     # grass
        x, y = r.uniform(-3, 3), r.uniform(-1.6, 2)
        zz = .95 * math.exp(-(x * x + (y - .3) ** 2) / 4.2) - .2
        K.tube("gr", [(x, y, zz - .05), (x + .02, y, zz + .10), (x + r.uniform(-.08, .08), y, zz + r.uniform(.16, .28))], .007, K.pbr("ngs", (.06, .22, .20), .8), None, taper=(1, .8, .2))
    K.light("AREA", (2.2, 6, 5), 520, (.75, .85, 1), 1.6, (0, .3, 2))
    K.light("AREA", (-2.8, -4, 2.6), 130, (.42, .58, 1), 1.6, (0, 0, 1.8))
    K.light("AREA", (1.4, -3.4, 1.4), 34, (1, .75, .5), 1., (0, 0, 2.0))

    def anim(t, lt, u):
        k = ease(seg(lt, .1, .8))
        a = lerp(.3, .95, k)
        CR.pose(t, look=(-.30, lerp(.1, -.55, k)), wide=.35, arms=((a, lerp(.2, .30, k)), (.10, .2)), nod=lerp(-.05, .16, k), yaw=-.14, tilt=.10, smile=lerp(-.7, .8, ease(seg(lt, .9, 1.5))), blink=lt - .7, lid=.05)
        q, A, N = CR.arms[0]
        bpy.context.view_layer.update()
        h = N.matrix_world @ Vector((0, -.12, -.72))                    # the open hand
        f = ease(seg(lt, .3, 1.1))
        HE.location = Vector((-1.5, -.8, 2.9)).lerp(h + Vector((0, 0, .07)), f) + Vector((.10 * math.sin(lt * 9), 0, .07 * math.sin(lt * 13))) * (1 - .8 * f)
        HL.location = HE.location + Vector((0, -.10, .05))
        HL.data.energy = 4 + 1.5 * math.sin(lt * 8)
        for o, x, y, zz, p in FF:
            o.location = (x + .25 * math.sin(lt * .9 + p), y, zz + .15 * math.sin(lt * 1.3 + 2 * p))
            o.scale = (max(.05, math.sin(lt * 2.2 + p)),) * 3
        cam((lerp(-1.7, -.5, ease(u)), lerp(-3.9, -2.9, ease(u)), lerp(1.5, 2.0, u)), (lerp(0, -.10, u), .2, lerp(1.75, 2.05, u)), 27, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_friend(S, T):
    """The fire comes back, and nobody lit it."""
    H = V.Hall(40)
    b = V.burghi(False)
    z, sc, A = V.ziad((.40, .10, 0), -.25)
    LW = warm(1.2)
    moon(.4)
    r = random.Random(3)
    HT = []
    for i in range(10):                                       # small gold bolts instead of hearts
        E = K.empty("ht")
        K.prim("cylinder", "h0", K.pbr("gol", (1, .66, .22), .22, 1.), E, loc=(0, 0, .02), radius=.030, depth=.020, vertices=6, bevel=.004)
        K.prim("cylinder", "h1", K.pbr("gol", (1, .66, .22), .22, 1.), E, loc=(0, 0, -.02), radius=.013, depth=.07, vertices=20)
        HT.append((E, r.uniform(-.5, .5), r.uniform(-.2, .3), i / 10))

    def anim(t, lt, u):
        W = T.w(14, min(4, len(T.lines[14]["words"]) - 1)) - T.w(14) + .3
        H.move(t, (), lerp(.5, 1.25, ease(seg(lt, .2, W))))
        k = ease(seg(lt, W - .3, W + .2))
        for l, e in zip(LW, (130, 36)):
            l.data.energy = e * lerp(.6, 1.35, k)
        place(b, lerp(-.75, -.22, k), -.05, .05 * math.sin(lt * 9) * k * (lt < W + 1), lerp(-.1, .55, k))
        C.act(t, T.amp(t, "B"), look=(lerp(-.1, .7, k), .3), wide=.6, brow=lerp(-.5, -.2, k), nod=-.08, tilt=.22 * k, arms=(lerp(.6, 1.5, k), lerp(.8, 1.9, k)), blink=lt - W - .4)
        hands(z, HANG, ((.40, -.30, 1.0, .1, .5), (-.54, -.20, 1.32, .2, .7)), k)
        K.face(z, brows=.45, lids=.1, jaw=0, yaw=-.35, pitch=.10, blink=lt - .7)
        sc.rotation_euler = (.05, .1 * math.sin(lt * 2), 0)
        for E, x, y, p in HT:
            q = (seg(lt, W, W + 9) * 7 + p) % 1
            on = lt > W
            E.location = (x * .9, y - .2, 1.6 + .9 * q)
            E.rotation_euler = (3 * q, 2 * q + p * 6, 5 * q)
            E.scale = (math.sin(PI * q) * on + 1e-4,) * 3
        cam((lerp(1.2, -.4, ease(u)), lerp(-3.4, -2.9, u), lerp(1.0, 1.4, u)), (.03, 0, lerp(1.22, 1.32, u)), 28, roll=lerp(.07, -.04, u))
        return {}
    return anim


def teapot(par=None):
    E = K.empty("tp", (0, 0, 0), par)
    pc, bl = K.pbr("tpc", (.92, .94, .96), .15, coat=1.), K.pbr("tpb", (.05, .16, .52), .3, coat=.8)
    V.lathe("t0", [(.07, 0), (.12, .02), (.165, .09), (.16, .17), (.10, .235), (.075, .245)], pc, E, n=50)
    for z, rr in ((.05, .150), (.19, .148)):
        K.prim("torus", "t1", bl, E, loc=(0, 0, z), major_radius=rr, minor_radius=.007, major_segments=60)
    LD = K.empty("ld", (0, 0, .245), E)
    V.lathe("t2", [(.085, 0), (.07, .03), (.02, .05), (.018, .065), (.028, .085), (0, .10)], bl, LD, n=40)
    K.tube("t3", [(-.14, 0, .08), (-.22, 0, .12), (-.27, 0, .22)], .028, pc, E, taper=(1.3, .9, .7))
    K.tube("t4", [(.14, 0, .18), (.24, 0, .19), (.25, 0, .09), (.15, 0, .06)], .017, pc, E)
    return E, LD


def s_pot(S, T):
    """The teapot is held upside down. One moth comes out."""
    H = V.Hall(41)
    z, sc, A = V.ziad((-.30, .15, 0), .10)
    b = V.burghi(False)
    E, LD = teapot()
    CU = K.empty("cu")
    V.lathe("c0", [(.03, 0), (.055, .02), (.068, .09), (.062, .09), (.048, .025), (0, .02)], K.pbr("tpc", (.92, .94, .96), .15, coat=1.), CU, n=40)
    MT = K.empty("mt")
    mm = K.pbr("mth", (.80, .70, .50), .9, sss=.3)
    K.prim("ico_sphere", "m0", mm, MT, scale=(.012, .03, .012), subdivisions=3)
    MW = [K.mesh("m1", [(0, -.03, 0), (q * .07, -.05, 0), (q * .08, .0, 0), (q * .05, .04, 0), (0, .02, 0)], [(0, 1, 2, 3, 4)], mm, MT, smooth=False) for q in (-1, 1)]
    warm(1.1)
    moon(.6)

    def anim(t, lt, u):
        H.move(t, ())
        k = ease(seg(lt, .15, .6))
        s = math.sin(lt * 17) * (seg(lt, .8, 1.0) - seg(lt, 1.5, 1.7))
        hands(z, HANG, ((.42, -.44, 1.46, .4, .3), (-.24, -.46, 1.02, .2, .8)), k)
        K.face(z, brows=.4, lids=0, jaw=T.amp(t, "Z"), yaw=.1, pitch=lerp(.12, -.05, u), blink=lt - .9)
        sc.rotation_euler = (.05, .1 * math.sin(lt * 2), 0)
        E.location = Vector((-.02, -.34, 1.42 + .03 * s))
        E.rotation_euler = (0, lerp(0, -2.35, ease(seg(lt, .4, .8))), .1)
        E.scale = (k,) * 3
        LD.location.z = .245
        CU.location, CU.rotation_euler, CU.scale = (-.50, -.36, 1.02), (0, .06, 0), (k,) * 3
        q = max(0, lt - 1.1)
        MT.location = (-.28 + .16 * q + .12 * math.sin(lt * 5), -.40 - .20 * q, 1.32 + .22 * q + .06 * math.sin(lt * 7))
        MT.scale = (1.3 * min(1, q * 6) + 1e-4,) * 3
        for g, o in zip((-1, 1), MW):
            o.rotation_euler.y = -g * 1.1 * math.sin(lt * 34)
        place(b, .75, .05, 0, -.55)
        C.act(t, 0, look=(-.6, .1 + .3 * min(1, q)), wide=.3 + .5 * min(1, q * 2), brow=-.4, tilt=-.12, arms=(.7, .7), blink=lt - 1.)
        cam((lerp(-1.2, .5, ease(u)), lerp(-2.9, -3.3, u), lerp(1.0, 1.4, u)), (.10, 0, lerp(1.22, 1.25, u)), 28, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_horror(S, T):
    """At last a story that frightens everybody: no electricity, and no tea."""
    H = V.Hall(42)
    b = V.burghi(False)
    G = [V.Guest("doctor", (-1.45, .55, 0), .45), V.Guest("poet", (1.35, .60, 0), -.4), V.Guest("mary", (.68, .95, 0), -.2)]
    z, sc, A = V.ziad((-.72, .95, 0), .2)
    E, LD = teapot()
    UL = K.light("AREA", (0, -1.9, .15), 0, (.55, 1, .55), .5, (0, .2, 1.4))
    moon(.7)
    LS = K.light("SPOT", (.1, -2.6, .20), 0, (.72, .85, 1), .02, (0, 2.6, 1.8), angle=100)

    def anim(t, lt, u):
        W = T.we(16) - T.w(16) + .3
        s1 = T.w(16, len(T.lines[16]["words"]) - 1) - T.w(16) + .2
        k = H.move(t, (.25, s1, s1 + .7), .6)
        UL.data.energy = 55
        LS.data.energy = 900 * k
        a = math.sin(lt * 8)
        place(b, 0, -.30, 0, .10 * a)
        C.act(t, T.amp(t, "B"), look=(.1 * a, .4), wide=.9, brow=-1, nod=-.10, tilt=.06 * a, arms=(2.6 + .1 * a, 2.6 - .1 * a), blink=9)
        E.location, E.rotation_euler, E.scale = (.10 * math.sin(.06 * a), -.30, 1.70), (0, .16 * a, 0), (.95,) * 3
        f = ease(seg(lt, s1 - .05, s1 + .15))
        for i, g in enumerate(G):
            q = math.sin(lt * 15 + i * 2)
            g.pose(t, look=((.7, -.7, -.5)[i], .3), wide=.4 + .6 * f, brow=.9 * f, mouth=.95 * f, smile=-.3, roll=.03 * q * f, blink=lt - .4 - .1 * i, hands=[(lerp(-.25, -.17, f), -.24, lerp(.95, 1.30, f) + .01 * q), (lerp(.25, .17, f), -.24, lerp(.95, 1.30, f) - .01 * q)])
        hands(z, HANG, ((.17, -.24, 1.52, .3, .6), (-.17, -.24, 1.52, .3, .6)), f)
        K.face(z, brows=.8 * f, lids=0, jaw=.8 * f, yaw=.15, pitch=-.05, blink=lt - .6)
        sc.rotation_euler = (.05, .1 * math.sin(lt * 2), 0)
        cam((lerp(-1.2, .3, ease(u)), lerp(-4.2, -3.2, ease(u)), lerp(.8, .75, u)), (0, .2, lerp(1.22, 1.38, u)), 25, roll=lerp(.10, -.06, u))
        return {}
    return anim
