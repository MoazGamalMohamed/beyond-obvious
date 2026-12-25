"""FILM 21, scene 1: a map without a brain.

Lines: 0 Z this creature has no brain | 1 B poor thing. And what does it do here? | 2 Z it draws the map of the trains round the city of Tokyo! | 3 B draws it?! And where is its hand? | 4 Z it has no hand, no eye, no mouth | 5 B and how many years did it study engineering? |
6 Z not one hour! And still its drawing looks like the drawing of the engineers | 7 B Ziad... it is moving towards me! | 8 Z don't be afraid, it does not eat iron (slurp: a hat is gone) | 9 B but it ate my hat!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import slime as Y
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
SOURCES = [(2, 2, "Science 2010"), (6, 6, "Science 2010")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_creep)), dict(t0=w(0) - .3, f=live(s_nobrain)), dict(t0=w(1) - .3, f=live(s_poor)), dict(t0=w(2) - .3, f=live(s_map)), dict(t0=w(3) - .3, f=live(s_hand)), dict(t0=w(4) - .3, f=live(s_none)),
            dict(t0=w(5) - .3, f=live(s_years)), dict(t0=w(6) - .3, f=live(s_alike)), dict(t0=w(7) - .3, f=live(s_moving)), dict(t0=w(8) - .3, f=live(s_iron)), dict(t0=e(8) + .1, f=live(s_slurp)), dict(t0=w(9) - .3, f=live(s_hat))]


def s_creep(S, T):
    """Black ground at night; from the dark a yellow front creeps towards us, fans and fingers, and where it reaches a pale hill, a town lights its lamps."""
    A.air("plain", 1.)
    D_ = Y.Tokyo(Y.spot((.45, -.30), 9.), 9., sea=True, film=230)
    LP = Y.Lamps(D_)
    A.key(.9, (0, 1, 0))
    K.light("AREA", (3, 9, 3.0), 900, (1, .74, .34), 3, (0, 0, 0)).visible_glossy = False

    h0 = Y.hour((.45, -.30))

    def anim(t, lt, u):
        h = lerp(h0 - 1.6, h0 + .9, u)
        D_.set(h, t)
        LP.on(h, t)
        cam((lerp(-.9, .9, u), lerp(-2.5, -1.5, u), lerp(.55, .95, u)), (lerp(-.5, -.9, u), 1.7, lerp(.15, .05, u)), 24, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_nobrain(S, T):
    """Ziad crouches out of the dark behind an oat flake as big as a rock; the yellow fingers stream past to the left and right; he whispers."""
    A.air("plain", 1.)
    D_ = Y.Tokyo(Y.spot((-.02, .30), 11.), 11.)
    LP = Y.Lamps(D_)
    z = Y.ziad((0, 0, 0), 0)
    A.key(1.25, (0, .5, 1.2))
    K.light("POINT", (.9, -.2, .35), 26, (1, .60, .14), .3)

    def anim(t, lt, u):
        h = Y.hour((-.02, .30)) + lerp(-.9, .5, u)
        D_.set(h, t)
        LP.on(h, t)
        z.location = (-.25, .75, 0)
        s = math.sin(lt * 2.2)
        k = ease(seg(u, .05, .2))
        zi(T, t, z, (.34, -.36, 1.02 + .02 * s, -.3, .6), (-.10, -.34, 1.40 + .02 * s, -1.4, .9), k, yaw=.35 * math.sin(u * 4), pitch=.10, brows=.7, blink=lt - 1.2)
        cam((lerp(1.1, -.5, ease(u)), lerp(-2.3, -1.7, u), lerp(.65, 1.25, u)), (-.12, .8, lerp(1.0, 1.15, u)), 24, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_poor(S, T):
    """Poor thing. Burghi kneels to a yellow finger and pats it with one claw; the finger lifts its tip like a cat; he takes the claw back: a thread of slime."""
    A.air("plain", 1.)
    D_ = Y.Tokyo(Y.spot((.10, .42), 11.), 11.)
    b = Y.burghi()
    B = Y.Blob((.62, .10, 0), None, False, 4, 1)
    TH = K.tube("th", [(0, 0, 0)] * 4, .010, Y.SLIME())
    A.key(1.3, (0, .4, .9))

    def anim(t, lt, u):
        D_.set(lerp(6.4, 7.6, u), t)
        p = seg(u, .1, .55)
        s = math.sin(lt * 6) * (0 < p < 1)
        bu(T, t, lt, b, -.12, .35, .75, z=.02, look=(.5, -.6 + .6 * seg(u, .6, .7)), wide=.4, brow=-.4, nod=.22 - .2 * seg(u, .6, .75), tilt=.10, arms=(.4, 1.0 + .16 * s + .5 * seg(u, .6, .8)), blink=lt - 1.4)
        bpy.context.view_layer.update()
        hd = bpy.data.objects["b_hand.1"].matrix_world.translation
        tip = Vector((.40, .02, .46 + .04 * s))
        B.set(t, .30, .20, (0, 0), [tuple(tip - Vector((.62, .10, 0)))], lob=.2)
        g = seg(u, .6, .85)
        TH.hide_render = g <= 0
        A.pts(TH, [tip, tip.lerp(hd, .33) - Vector((0, 0, .10 * g)), tip.lerp(hd, .66) - Vector((0, 0, .12 * g)), hd - Vector((0, 0, .10))])
        cam((lerp(-1.0, .5, ease(u)), lerp(-1.9, -1.7, u), lerp(1.15, .80, u)), (.18, .3, lerp(.70, .78, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_map(S, T):
    """The camera rushes straight up: the hills and the yellow lines become a map with a coast that shines, one bay, thirty six towns with lamps."""
    A.air("plain", 1.)
    D_ = Y.Tokyo((0, 0, 0), 9.)
    LP = Y.Lamps(D_, r=.005)
    A.key(1., (0, 0, 0))
    K.light("AREA", (-9, 6, 9), 2600, (1, .80, .46), 6, (0, 0, 0)).visible_glossy = False

    def anim(t, lt, u):
        h = lerp(12.6, 25.5, ease(seg(u, .10, .95)))
        D_.set(h, t)
        LP.on(26, t)
        k = ease(seg(u, .0, .62))
        cam((lerp(.6, 0, k), lerp(-3.6, -7.0, k), lerp(1.2, 23., k)), (lerp(.4, .4, k), lerp(-1.2, -.3, k), 0), 26, roll=lerp(-.25, .05, ease(u)))
        return {}
    return anim


def s_hand(S, T):
    """Draws it?! Where is its hand? Burghi lies on his belly at the edge of a vein with a magnifying glass; his eye behind it is as big as a plate."""
    A.air("plain", 1.)
    D_ = Y.Tokyo(Y.spot((.20, .10), 11.), 11.)
    b = Y.burghi()
    G = Q.lens(None, 1.5)
    A.key(1.35, (0, .3, .8))
    K.light("POINT", (-.8, -.5, .5), 16, (1, .7, .3), .3)

    def anim(t, lt, u):
        D_.set(20., t)
        s = math.sin(lt * 3)
        b.location, b.rotation_euler = (.08 + .25 * s * .3, .55, .16), (.75, 0, .12 * s)
        C.act(t, T.amp(t, "B"), look=(.3 * s, -.5), wide=.9, brow=1., nod=-.45, tilt=.12 * s, arms=(1.5, 2.0), blink=lt - 1.7)
        G.location, G.rotation_euler = (.12 + .08 * s, -.72, .98), (.25, .12 * s, 0)
        cam((lerp(.8, -.5, ease(u)), lerp(-2.9, -2.6, u), lerp(.62, .90, u)), (.05, .1, lerp(.72, .80, u)), 23, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_none(S, T):
    """No hand, no eye, no mouth. Ziad holds a paper with a list; the creature rises beside him as a smooth yellow column that shows itself from every side."""
    A.air("plain", 1.)
    D_ = Y.Tokyo(Y.spot((.28, .20), 11.), 11.)
    z = Y.ziad((0, 0, 0), 0)
    B = Y.Blob((.58, .75, 0), None, False, 2, 0)
    A.key(1.3, (0, .5, 1.2))
    K.light("POINT", (.4, 1.6, 1.0), 40, (1, .66, .2), .3)

    def anim(t, lt, u):
        D_.set(21., t)
        k = ease(seg(u, .0, .25))
        B.set(t, .34 - .06 * k, lerp(.2, 1.25, k), (.10 * math.sin(lt * 1.7), .06 * math.cos(lt * 1.7)), None, .16, pw=lerp(2.4, 3.4, k), neck=.5 * k)
        B.E.rotation_euler.z = lt * .8
        z.location, z.rotation_euler = (-.42, .75, 0), (0, 0, .35)
        n = T.lines[4]["words"]
        a = sum(t > x["t0"] for x in n)
        s = math.sin(lt * 2.4)
        zi(T, t, z, (.42, -.30, 1.24 + .05 * (a % 2) + .02 * s, -.5, .4), (-.34, -.20, 1.05, -.4, .4), k, yaw=.45, pitch=.02, brows=.5, blink=lt - .9)
        cam((lerp(-.9, .7, ease(u)), lerp(-2.5, -2.2, u), lerp(1.3, 1.0, u)), (.10, .75, lerp(.95, 1.02, u)), 24, roll=lerp(-.04, .05, u))
        return {}
    return anim


def s_years(S, T):
    """How many years did it study? Burghi puts a black graduate's cap on the yellow drop; the tassel swings; the cap sinks slowly into the slime."""
    A.air("plain", 1.)
    D_ = Y.Tokyo(Y.spot((.20, .55), 11.), 11.)
    b = Y.burghi()
    B = Y.Blob((.42, .42, 0), None, True, 5, 2)
    H = K.empty("gc", (0, 0, 0))
    K.prim("cube", "gc", A.BLACK(), H, loc=(0, 0, .055), scale=(.17, .17, .010), size=2, bevel=.004)
    K.prim("cylinder", "gc", A.BLACK(), H, loc=(0, 0, .02), radius=.095, depth=.07, vertices=50)
    TS = K.empty("ts", (0, 0, .068), H)
    K.tube("gc", [(0, 0, 0), (.10, -.10, .004), (.165, -.165, 0)], .006, Y.GOLD(), TS)
    TT = K.empty("tt", (.168, -.168, 0), TS)
    K.tube("gc", [(0, 0, 0), (0, 0, -.06), (0, 0, -.13)], .010, Y.GOLD(), TT, [.6, 1, 1.8])
    A.key(1.35, (0, .4, .9))

    def anim(t, lt, u):
        D_.set(14.5, t)
        k = ease(seg(u, .22, .36))
        sk = seg(u, .55, 1.)
        s = math.sin(lt * 5)
        B.set(t, .30, .58, (.03 * math.sin(lt * 2), 0), ((-.40, -.12, .52 + .03 * s), (.40, -.10, .48 - .03 * s)), .12, pw=3.)
        bpy.context.view_layer.update()
        top = B.at()
        bu(T, t, lt, b, -.45, .40, .55, z=.03, look=(.7, .1), wide=.4, brow=1., tilt=-.08, nod=.04 * s, arms=(1.3 + .1 * s, lerp(1.9, 1.35, k)), blink=lt - 1.3)
        bpy.context.view_layer.update()
        hd = bpy.data.objects["b_hand.1"].matrix_world.translation
        H.location = (hd + Vector((.10, -.02, .02))).lerp(top + Vector((0, 0, -.02 - .10 * sk)), k)
        H.rotation_euler = (.06 * s * (1 - sk), .10 * math.sin(lt * 3), .3)
        TT.rotation_euler = (.5 * math.sin(lt * 5), .3 * math.sin(lt * 4), 0)
        cam((lerp(.9, -.45, ease(u)), lerp(-2.1, -1.9, u), lerp(1.2, .95, u)), (.02, .4, lerp(.80, .84, u)), 24, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_alike(S, T):
    """Not one hour! And still: the green plan of the engineers sinks from the night sky onto the yellow map, and fits; Ziad stands at the edge, small, his hands guide it down."""
    A.air("plain", 1.)
    D_ = Y.Tokyo((0, 6.2, 0), 6.)
    z = Y.ziad((0, 0, 0), 0)
    LP = Y.Lamps(D_, r=.004)
    A.key(1.2, (0, .5, 1.2))
    K.light("AREA", (-7, 12, 9), 1600, (1, .80, .46), 5, (0, 6, 0)).visible_glossy = False

    def anim(t, lt, u):
        D_.set(26., t)
        LP.on(26, t)
        k = ease(seg(u, .25, .88))
        D_.rail(max(.02, k))
        z.location, z.rotation_euler = (-1.0, -1.6, 0), (0, 0, .9 - .9 * seg(u, .2, .35))
        h = lerp(1.62, 1.10, k)
        zi(T, t, z, (.46, -.26, h, -1.0 + .9 * k, .2), (-.46, -.26, h, -1.0 + .9 * k, .2), ease(seg(u, .08, .22)), yaw=.3 * math.sin(u * 5), pitch=-.12 + .2 * k, brows=.9, blink=lt - .7)
        cam((lerp(.3, 1.0, u), lerp(-4.4, -5.4, ease(u)), lerp(1.5, 4.4, ease(u))), (lerp(-.6, .1, ease(u)), lerp(0, 3.6, ease(u)), lerp(1.2, .5, u)), 23, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_moving(S, T):
    """It is moving towards me! Burghi walks backwards on his wheel, one eye on the ground: the front follows him, step by step, three fingers after his heel."""
    A.air("plain", 1.)
    D_ = Y.Tokyo(Y.spot((.30, .46), 11.), 11.)
    b = Y.burghi()
    BL = [Y.Blob((0, 0, 0), None, False, 7 + i, 1) for i in range(3)]
    A.key(1.3, (0, .4, 1.))

    def anim(t, lt, u):
        D_.set(lerp(7.4, 8.6, u), t)
        x = lerp(.35, -.55, ease(u))
        j = abs(math.sin(lt * 7))
        bu(T, t, lt, b, x, .30, .9 + .05 * math.sin(lt * 7), z=.03 + .03 * j, look=(.6, -.7), wide=1.1, brow=-1, nod=.10, tilt=.08 * math.sin(lt * 7), arms=(1.6 + .3 * j, 1.9 - .3 * j), shake=.6, blink=9)
        for i, q in enumerate(BL):
            d = .62 + .16 * abs(i - 1)
            y = (-.10, .32, .72)[i]
            q.E.location = (x + d + .10, y, 0)
            q.set(t, .20, .13, (-.10, 0), [(-.34 - .05 * math.sin(lt * 5 + i), .0, .16 + .05 * math.sin(lt * 4 + i * 2))], .25)
        cam((lerp(.9, .1, ease(u)), lerp(-2.4, -2.1, u), lerp(.50, .95, u)), (lerp(.25, -.05, ease(u)), .4, lerp(.60, .78, u)), 24, roll=lerp(-.07, .07, u))
        return {}
    return anim


def s_iron(S, T):
    """Don't be afraid, it does not eat iron. Ziad sits on an oat flake with crossed legs, eats an apple... and behind Burghi's back a yellow arm grows up higher than the hat."""
    A.air("plain", 1.)
    D_ = Y.Tokyo(Y.spot((-.18, .12), 11.), 11.)
    z = Y.ziad((0, 0, 0), 0)
    b = Y.burghi()
    B = Y.Blob((.62, 1.25, 0), None, False, 9, 1)
    A.key(1.3, (0, .5, 1.1))

    def anim(t, lt, u):
        D_.set(9.5, t)
        z.location, z.rotation_euler = (-.62, .75, 0), (0, 0, .40)
        s = math.sin(lt * 2.4)
        zi(T, t, z, (.40, -.30, 1.26 + .03 * s, -.6, .4), (-.30, -.19, .98, 1.05, .35), ease(seg(u, .04, .16)), yaw=.40, brows=.5, blink=lt - 1.6)
        bu(T, t, lt, b, .55, .55, -.45, z=.03, look=(-.7, .3), wide=.4, brow=-.4, tilt=.05 * s, arms=(.5, .5), blink=lt - .8)
        k = ease(seg(u, .30, .95))
        B.set(t, .32, .30, (0, 0), [(lerp(.0, -.04, k), lerp(-.2, -.50, k), lerp(.35, 1.72, k) + .03 * math.sin(lt * 5))], .15)
        cam((lerp(.2, .55, u), lerp(-2.7, -2.3, u), lerp(1.45, 1.10, u)), (lerp(-.15, .12, ease(u)), .7, lerp(1.05, 1.15, u)), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_slurp(S, T):
    """Close: the yellow arm bends down over the green cap, feels its gold wheel, closes round it, plop, and the cap travels as a bulge down the arm; Burghi feels his bare screw."""
    A.air("plain", 1.)
    D_ = Y.Tokyo(Y.spot((-.18, .12), 11.), 11.)
    b = Y.burghi(hat=False)
    H = Y.kepi()
    B = Y.Blob((.30, 1.25, 0), None, False, 9, 1)
    BU = K.prim("uv_sphere", "bul", Y.SLIME(), None, segments=40, ring_count=24)
    A.key(1.35, (0, .6, 1.3))

    def anim(t, lt, u):
        D_.set(9.6, t)
        k = ease(seg(u, .0, .28))
        g = ease(seg(u, .42, .92))
        up = seg(u, .55, .75)
        bu(T, t, lt, b, 0, .55, .05, z=.03, look=(0, .2 + .8 * seg(u, .3, .4)), wide=.4 + .7 * seg(u, .35, .45), brow=-.5, arms=(.4 + 2.2 * up, .4), blink=lt - .25)
        bpy.context.view_layer.update()
        HM = bpy.data.objects["b_head"].matrix_world
        rim = HM @ Vector((.03, 0, .40))
        top = rim + Vector((0, 0, .17))
        base = Vector((.30, 1.12, .28))
        tip = Vector((.10, .75, 2.05)).lerp(top, k)
        tip = tip.lerp(Vector((.22, .95, 1.7)), ease(seg(u, .40, .55))).lerp(base + Vector((0, 0, .15)), ease(seg(u, .6, 1.)) * .7)
        B.set(t, .34, .32, (0, 0), [tuple(tip - Vector((.30, 1.25, 0)))], .15)
        H.location, H.rotation_euler = rim, (-.05, .12, 0)
        H.hide_render = False
        c = top.lerp(tip, seg(u, .36, .46)).lerp(base, g)
        H.location = rim if u < .36 else c - Vector((0, 0, .08))
        for o in H.children:
            o.hide_render = u > .46
        r = .26 * seg(u, .28, .38) * (1 - .35 * g)
        BU.location, BU.scale = c, (r * (1 + .06 * math.sin(lt * 18)), r, r * .82)
        BU.hide_render = r < .01
        cam((lerp(.95, -.35, ease(u)), lerp(-1.6, -1.8, u), lerp(1.75, 1.45, u)), (.06, .6, lerp(1.42, 1.18, u)), 25, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_hat(S, T):
    """But it ate my hat! The yellow drop sits there with a hat shaped lump on top and burps one bubble; Burghi throws both arms up."""
    A.air("plain", 1.)
    D_ = Y.Tokyo(Y.spot((-.18, .12), 11.), 11.)
    b = Y.burghi(hat=False)
    B = Y.Blob((.55, .55, 0), None, False, 9, 2)
    HL = V.lathe("hl", [(.21, -.05), (.235, .0), (.215, .05), (.235, .12), (.262, .175), (.235, .205), (.12, .218), (0, .22)], Y.SLIME(), None, n=70)
    F = Y.Fizz(3, 2)
    A.key(1.35, (0, .5, 1.))

    def anim(t, lt, u):
        D_.set(9.7, t)
        s = math.sin(lt * 9)
        bu(T, t, lt, b, -.42, .50, .45, z=.03 + .05 * abs(s) * seg(u, .2, .3), look=(.7, .0), wide=1.1, brow=1., nod=-.05, tilt=.06 * s, arms=(2.5 + .25 * s, 2.4 - .25 * s), shake=.4, blink=lt - 1.1)
        B.set(t, .34, .52 + .03 * math.sin(lt * 4), (0, 0), ((-.30, -.20, .30), (.36, -.16, .26)), .10, pw=3.)
        bpy.context.view_layer.update()
        p = B.at()
        HL.location, HL.rotation_euler = p + Vector((0, 0, -.05)), (.05 * math.sin(lt * 3), .07 * math.sin(lt * 2.3), 0)
        F.set(t, T.we(9) - .25, p + Vector((.02, -.1, .18)), .09)
        cam((lerp(-1.0, .5, ease(u)), lerp(-2.2, -1.9, u), lerp(1.0, 1.15, u)), (.06, .5, lerp(.80, .88, u)), 24, roll=lerp(-.06, .06, u))
        return {}
    return anim
