"""FILM 13, scene 8: a body on the floor.

Lines: 0 B Ziad! The little one got in under the rope! | (she dances alone in the middle; the lobster steps back, the chair falls) 1 B oh my God! The chair has fallen on her! | 2 Z stop the music! | 3 B she is not swimming. And her arms are disappearing! |
4 Z my lens, quickly! She is shrinking | 5 B nothing is left of her but a dot! | 6 Z nobody leaves. And nobody touches the floor | 7 B who did it? You, lobster! I saw your scissors! | 8 Z there is no criminal here. It was an accident | 9 B I am the reason. I said to her: go back home
"""
import math

try:
    import bpy
    import cast as C
    import club as Q
    import f1215_ponds as Pd
    import hotel as H_
    import kit as K
    import nerves as W
    import numpy as np
    import rain as R
    import space3 as S3
    import tambora as TB
    import sea5 as Z5
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(4, 4, "Natural History Museum")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_slip)), dict(t0=T.we(0) + .3, f=live(s_dance)), dict(t0=w(1) - 1.0, f=live(s_fall)), dict(t0=w(2) - .3, f=live(s_stop)), dict(t0=w(3) - .3, f=live(s_arms)), dict(t0=w(4) - .3, f=live(s_lens)), dict(t0=w(5) - .3, f=live(s_dot)),
            dict(t0=w(6) - .3, f=live(s_nobody)), dict(t0=w(7) - .3, f=live(s_who)), dict(t0=w(8) - .3, f=live(s_accident)), dict(t0=w(9) - .3, f=live(s_cause))]


def drop(loc=(0, 0, 0), s=1., par=None):
    """What is left of her: a soft amber drop with the red heart still in it. Returns (empty, heart)."""
    E = K.empty("drp", loc, par)
    E.scale = (s,) * 3
    K.prim("uv_sphere", "dr", K.pbr("drm", (.95, .60, .22), .08, coat=1., alpha=.42, sss=.3, emit=(.9, .45, .10), es=.10), E, loc=(0, 0, .055), scale=(.10, .10, .062), segments=50, ring_count=30)
    H = K.prim("uv_sphere", "dr", K.pbr("jhe", (.55, .010, .001), .5, emit=(1, .008, .0), es=.2), E, loc=(0, 0, .055), scale=(.036, .036, .032), segments=30, ring_count=20)
    return E, H


def star(loc, k=360, ang=30, h=4.4, col=(1, .82, .52)):
    L = K.light("SPOT", (loc[0], loc[1] - .5, h), k, col, .12, loc, None, ang)
    L.visible_glossy = False
    return L


def s_slip(S, T):
    """She got in under the rope! At floor height: the velvet rope hangs over us like a bridge; under it the little bell squeezes itself flat, pops up on the other side and swims off, over the feet of the guests."""
    bb = Q.hall(.9, 3.6, xs=(-3.6, -2.0, 2.0, 3.6))
    RP = Q.Rope((-1.2, -.3, 0), (1.2, -.3, 0))
    J = Pd.Jelly(.36)
    b = Q.burghi()

    def anim(t, lt, u):
        bb(t)
        RP.set(0, t)
        k = ease(seg(u, .05, .8))
        y = lerp(-1.6, 1.3, k)
        f = math.exp(-((y + .3) / .35) ** 2)
        J.E.location = (.15 + .12 * math.sin(lt * 2), y, .34 - .06 * f + .5 * seg(y, 0, 1.3))
        J.E.scale = (.36 * (1 + .25 * f), .36 * (1 + .25 * f), .36 * (1 - .45 * f))
        J.E.rotation_euler = (-.7 * (1 - seg(y, .3, 1.2)), .1 * math.sin(lt * 3), 0)
        J.set(t, None, 0)
        bu(T, t, lt, b, -1.05, .75, .35, look=(.9, -.8), wide=1., brow=.5, arms=(2.5, 2.2 + .4 * math.sin(lt * 9)), blink=lt - 1.4)
        cam((lerp(-.7, .6, u), lerp(-3.3, -2.9, u), lerp(.32, .75, u)), (lerp(.0, -.15, u), 0, lerp(.62, .85, u)), 30, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_dance(S, T):
    """She dances. All the lamps go down, one spot: a red heart in a bell of glass turns in the middle of the hall, her arms fly out like a skirt; round her the old guests stand quite still."""
    bb = Q.hall(.30, 3.8, window=True, xs=(-3.6, -2.2, 2.2, 3.6))
    J = Pd.Jelly(1.05)
    L = Q.Lobster((-1.75, .7, 0), .95, .5)
    Q.table((1.7, .8, 0), .45, .62)
    M = Q.Clam((1.7, .75, .80), .75, -.4)
    b = Q.burghi()
    star((0, 0, .8), 520, 34)

    def anim(t, lt, u):
        bb(t)
        a = lt * 1.6
        J.E.location = (.42 * math.sin(a), .25 * math.cos(a), 1.45 + .16 * math.sin(lt * 3.4))
        J.E.rotation_euler = (.16 * math.sin(a), .22 * math.cos(a), lt * 1.4)
        J.set(t, None, 0)
        L.set(t, (.4, .4), (.2, .2), tail=.2, look=.5)
        M.set(.7, (-.7, .7))
        bu(T, t, lt, b, .95, 1.3, -.5, look=(-.5, .6), wide=1., tilt=.12 * math.sin(lt * 1.7), arms=(1.3, 1.3))
        c = lerp(-.55, .45, ease(u))
        cam((3.9 * math.sin(c), -3.9 * math.cos(c), lerp(.75, 1.65, u)), (0, 0, 1.18), 29, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_fall(S, T):
    """The chair. The lobster steps back, his tail catches a leg; the shell chair tips, hangs in the air, and falls towards us; beneath it a small red light looks up."""
    bb = Q.hall(.55, 3.8, xs=(-3.6, 3.6))
    L = Q.Lobster((.9, 1.1, 0), 1., -.3)
    CH = Q.chair((0, 0, 0), 0, 1.35)
    P = K.empty("cp", (.10, .10, 0))
    CH.parent = P
    CH.location = (0, .30, 0)
    J = Pd.Jelly(.30)
    J.E.location = (.10, -.75, .34)
    star((.1, -.5, .3), 420, 40)
    D = W.Dots(140, (.95, .75, .45), .5, "dst")
    q = np.random.default_rng(3)
    X = q.normal(0, 1, (140, 3)) * (1, .7, .25)

    def anim(t, lt, u):
        bb(t)
        k = seg(u, .10, .42)
        a = -.10 * ease(seg(u, .02, .10)) - 1.42 * k ** 2.2
        h = seg(u, .42, .60)
        P.rotation_euler.x = -a - .09 * math.sin(h * PI)
        L.E.location = (.9 - .35 * ease(seg(u, 0, .12)), 1.1 - .15 * ease(seg(u, 0, .12)), 0)
        L.set(t, (1.2 * seg(u, .1, .3), 1.2 * seg(u, .1, .3)), (1, 1), tail=.8, look=-.4)
        J.set(t, None, .25 * k)
        J.E.scale = (.30, .30, .30 * (1 - .8 * seg(u, .38, .42)))
        J.E.location.z = lerp(.34, .10, seg(u, .38, .42))
        z_ = seg(u, .42, .9)
        D.set((.1, -.7, .1) + X * (.3 + 1.1 * z_ ** .5), (.018 * (1 - z_)) * (u > .42) + 1e-4)
        s = .05 * math.exp(-9 * h) * math.sin(h * 60) * (u > .42)
        cam((lerp(.8, -.2, u), lerp(-3.4, -3.9, u), lerp(.35, .75, u) + s), (.12, -.1, lerp(.72, .55, u)), 31, roll=lerp(.05, -.04, u) + s)
        return {}
    return anim


def s_stop(S, T):
    """Stop the music! Ziad jumps between the guests, one open hand big before the lens; behind him the curtain still swings and every lamp flickers."""
    bb = Q.hall(.9, 2.6, xs=(-2.6, 2.6))
    z = Q.ziad((0, 0, 0), 0)
    L = Q.Lobster((-1.45, .8, 0), .9, .5)
    Q.table((1.45, .9, 0), .42, .62)
    M = Q.Clam((1.45, .85, .80), .7, -.3)

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .02, .22))
        z.location = (lerp(-.5, 0, k), lerp(.4, 0, k), .10 * math.sin(PI * seg(u, 0, .22)))
        zi(T, t, z, (.30, -.62, 1.42, -1.5, .1), (-.42, -.30, 1.50, -1.3, .5), k, brows=-.4, blink=lt - 1.2)
        L.set(t, (1.1, 1.1), (1, 1), look=0)
        M.set(.05, (0, 0))
        cam((lerp(-.6, .4, u), lerp(-3.1, -2.4, ease(u)), lerp(1.2, 1.35, u)), (.04, 0, 1.36), 30, roll=lerp(.07, -.03, u))
        return {}
    return anim


def s_arms(S, T):
    """She is not swimming, and her arms are disappearing. On the polished floor, as near as an ant sees it: the bell lies crooked, folds itself in, arm after arm draws back."""
    bb = Q.hall(.42, 3.8, xs=(-2.6, 2.6))
    J = Pd.Jelly(1.6)
    b = Q.burghi()
    b.scale = tuple(1.6 * q for q in b.scale)
    star((0, 0, .4), 260, 40)

    def anim(t, lt, u):
        bb(t)
        a = ease(seg(u, .05, 1.))
        J.set(t * .25, .4 + .3 * math.sin(lt * 5) * (1 - a), .15 + .75 * a)
        J.E.location = (.35, -.25, lerp(1.05, .52, a))
        J.E.rotation_euler = (.25, lerp(.35, .12, a), .3)
        bu(T, t, lt, b, -.95, 1.3, .45, z=-.25, look=(.7, -.9), wide=.8, brow=.7, nod=.2, arms=(1.8, 1.8), blink=lt - 1.5)
        cam((lerp(1.0, .1, u), lerp(-3.6, -3.1, u), lerp(1.2, .95, u)), (lerp(.05, .12, u), 0, lerp(.95, .85, u)), 30, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_lens(S, T):
    """My lens, quickly! She is shrinking. Through the golden ring: the bell becomes a cup, the cup a ball; on the floor beside it a coin keeps the measure."""
    K.world((.010, .030, .024), 1)
    fl = Q.floor((16, 14), 3.)
    Q.shaft(40, k=.5)
    J = Pd.Jelly(1.)
    DR, H = drop((0, 0, 0), 2.4)
    LN = Q.lens(None, 6.2)
    z = Q.ziad((.9, 1.5, -.55), -.35)
    z.scale = tuple(1.35 * q for q in z.scale)
    for o in LN.children:
        if o.type == "MESH" and o.active_material.name.startswith("c_gls"):
            o.hide_render = True
    star((0, 0, .3), 210, 44)
    K.light("AREA", (-2.2, -2.6, 2.4), 90, (1, .82, .52), 1., (.3, .5, .8)).visible_glossy = False
    K.light("AREA", (2.6, 2.6, 2.), 120, (.2, .92, .74), 1.2, (.3, .5, .8)).visible_glossy = False
    CN = K.prim("cylinder", "cn", Q.GOLD(), None, loc=(-.72, -.25, .02), radius=.20, depth=.035, vertices=60, bevel=.006)

    def anim(t, lt, u):
        a = ease(seg(u, .05, .65))
        k = ease(seg(u, .55, .78))
        J.set(t * .3, .4, .3 + .7 * a)
        g = lerp(1, .42, a) * (1 - k)
        J.E.scale = (max(1e-3, g),) * 3
        J.E.location = (0, 0, lerp(.62, .20, a) * (1 - .5 * k))
        J.E.rotation_euler = (.15, .1, .4)
        DR.scale = (max(1e-3, 2.4 * k * (1 + .05 * math.sin(lt * 5))),) * 3
        LN.location = (lerp(-.7, 0, ease(seg(u, 0, .3))), -.55, .62)
        zi(T, t, z, None, (-.18, -.44, 1.02, -.6, .3), 1, brows=.2, yaw=-.35, pitch=.30, blink=lt - 1.2)
        cam((lerp(-.7, .4, u), lerp(-4.0, -3.4, u), lerp(1.5, 1.1, u)), (lerp(.15, .10, u), 0, .72), 28, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_dot(S, T):
    """Nothing left of her but a dot. The hall as wide as a square, all lamps low; in the middle a chair on its side, one round spot of light, and in it something no bigger than a grain of rice; Burghi with his nose on the floor before it."""
    bb = Q.hall(.38, 3.8, window=True, xs=(-3.6, -2.2, 2.2, 3.6))
    DR, H = drop((.30, -.75, 0), .55)
    b = Q.burghi()
    C_ = Q.chair((1.35, .30, .26), .5, 1.2)
    C_.rotation_euler = (1.5, .1, .7)
    star((.2, -.55, 0), 330, 24)

    def anim(t, lt, u):
        bb(t)
        H.scale = tuple(q * (1 + .10 * max(0, math.sin(lt * 2.4))) for q in (.036, .036, .032))
        k = ease(seg(u, .05, .35))
        bu(T, t, lt, b, lerp(-.75, -.42, k), -.55, .95, look=(.4, -1), wide=1, brow=.8, nod=.42 * k, arms=(1.0, 1.5), blink=lt - 1.6)
        cam((lerp(.75, -.3, ease(u)), lerp(-2.0, -4.2, ease(u)), lerp(.35, 1.6, ease(u))), (lerp(.2, .1, u), lerp(-.6, 0, u), lerp(.35, .80, u)), 28, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_nobody(S, T):
    """Nobody leaves, and nobody touches the floor. From high above, like a chart of the crime: a chalk circle runs round the dot by itself, all the guests stand at its edge with one foot in the air, and their shadows run away from the light."""
    bb = Q.hall(.42, 4.6, xs=(-4.4, 4.4))
    DR, H = drop((0, 0, 0), .9)
    z, b = Q.ziad((0, 1.55, 0), 0), Q.burghi()
    L = Q.Lobster((-1.65, .5, 0), .95, .9)
    M = Q.Clam((1.75, .5, .26), .72, -.6)
    CR, _ = Q.coral((1.0, 1.9, 0), 2.0, 3)
    PT = K.light("POINT", (0, -.05, .55), 70, (1, .74, .40), .05)
    PT.visible_glossy = False
    n = 90
    CK = [K.prim("uv_sphere", "chk", Q.mat("chk", (.95, .85, .62), .9), None, loc=((1.0 + .012 * math.sin(i * 5)) * math.sin(2 * PI * i / n), -(1.0 + .012 * math.sin(i * 7)) * math.cos(2 * PI * i / n), .006), scale=(.034, .026, .006), segments=12, ring_count=8) for i in range(n)]
    for i, o in enumerate(CK):
        o.rotation_euler.z = 2 * PI * i / n

    def anim(t, lt, u):
        bb(t)
        k = seg(u, .05, .6) * n
        for i, o in enumerate(CK):
            o.hide_render = i > k
        zi(T, t, z, (.55, -.30, 1.25, -1.2, .2), (-.55, -.30, 1.25, -1.2, .2), ease(seg(u, .05, .3)), brows=-.3, pitch=.12, blink=lt - 1.6)
        L.set(t, (.8, .8), (1, 1), bow=.1, tail=.6, look=.6)
        M.set(.12, (-.8, -.4))
        bu(T, t, lt, b, -.95, 1.55, .5, look=(.5, -.9), wide=.8, brow=.6, arms=(2.7, 2.7), tilt=.10)
        cam((lerp(.9, -.7, ease(u)), lerp(-3.8, -4.4, u), lerp(4.6, 2.7, ease(u))), (0, .45, lerp(.2, .62, u)), 31, roll=lerp(.12, -.03, ease(u)))
        return {}
    return anim


def s_who(S, T):
    """Who did it? You, lobster, I saw your scissors! A tiny table, a lamp turned into the lobster's face, Burghi leans across; the lobster hides both claws behind his back and one of them snaps by itself."""
    bb = Q.hall(.36, 3.0, xs=(-3., 3.))
    L = Q.Lobster((.85, .25, 0), 1.05, -.55, False)
    Q.table((0, -.10, 0), .42, .70)
    b = Q.burghi()
    LP = K.empty("lp", (-.12, -.10, .70))
    K.tube("lp", [(0, 0, 0), (0, 0, .22), (.10, 0, .42), (.22, 0, .44)], .012, Q.GOLD(), LP)
    LH = K.empty("lh", (.24, 0, .44), LP)
    V.lathe("lh", [(.03, -.05), (.05, 0), (.14, .16), (.145, .17), (.13, .16), (.045, .0)], Q.MARB(), LH, n=50)
    LH.rotation_euler = (0, 1.45, 0)
    K.prim("uv_sphere", "lh", Q.LAMP(5), LH, loc=(0, 0, .10), radius=.055, segments=24, ring_count=16)
    SP = K.light("SPOT", (.30, -.12, 1.15), 45, (1, .78, .42), .05, (.95, .2, 1.15), None, 70)
    SP.visible_glossy = False

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .30, .48))
        L.set(t, (-.5 - .3 * math.sin(lt * 9) * .2, -.5), (.1, max(0, math.sin(lt * 9)) * (u > .6)), tail=.2, bow=-.12 * k, look=-.8 + 1.4 * (math.sin(lt * 5) > 0) * (u > .55), sway=1 + 2 * k)
        bu(T, t, lt, b, lerp(-.92, -.72, k), -.05, .95, look=(.8, .1), wide=.1, brow=-.9, nod=.05 + .10 * k, tilt=.10, arms=(.6, lerp(1.0, 1.85, k)), blink=lt - 1.7)
        SP.data.energy = 45 * (1 + .1 * math.sin(lt * 23))
        cam((lerp(-.5, .6, u), lerp(-3.3, -2.9, u), lerp(1.6, 1.2, u)), (.08, 0, 1.12), 28, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_accident(S, T):
    """There is no criminal. It was an accident. The fall again, as golden outlines in the air: seven pictures of the chair, from standing to lying; Ziad walks along them with his hand."""
    bb = Q.hall(.40, 3.8, xs=(-3.8, 3.8))
    g = K.pbr("gho", (1, .55, .14), .4, emit=(1, .42, .06), es=.7)
    GH = []
    for i in range(6):
        E = K.empty("gh", (-1.55 + .56 * i, .15, .0))
        R_ = K.empty("gr", (0, 0, 0), E)
        for k in range(9):                                                  # the shell back
            a = lerp(-1.15, 1.15, k / 8)
            K.tube("gh", [(0, 0, .56), (.30 * math.sin(a), 0, .56 + .62 * math.cos(a) * .85)], .007, g, R_)
        K.tube("gh", [(.36 * math.sin(lerp(-1.2, 1.2, k / 16)), 0, .56 + .62 * .85 * math.cos(lerp(-1.2, 1.2, k / 16)) + .02) for k in range(17)], .009, g, R_)
        K.prim("torus", "gh", g, R_, loc=(0, 0, .54), major_radius=.27, minor_radius=.008)
        for x in (-.2, .2):
            for y in (-.18, .18):
                K.tube("gh", [(x, y, .54), (x * 1.3, y * 1.3, 0)], .007, g, R_)
        R_.rotation_euler = (0, 1.45 * (i / 5) ** 1.8, 0)
        E.scale = (.95,) * 3
        GH.append(E)
    DR, H = drop((2.15, -.15, 0), .9)
    z = Q.ziad((-1.6, -.65, 0), .5)
    star((2.1, -.15, 0), 200, 18)

    def anim(t, lt, u):
        bb(t)
        k = lerp(-.4, 6.4, ease(seg(u, .03, .8)))
        for i, E in enumerate(GH):
            q = seg(k - i, 0, .8)
            E.hide_render = q <= 0
            for o in E.children_recursive:
                o.hide_render = q <= 0
        x = lerp(-1.9, .75, ease(u))
        z.location = (x, -.62 + .0, .012 * abs(math.sin(lt * 6)))
        zi(T, t, z, (.42, -.18, 1.12, -.6, .5), None, 1, brows=.1, yaw=.3, blink=lt - 1.3)
        cam((lerp(-1.2, .9, u), lerp(-4.6, -4.2, u), lerp(1.6, 1.3, u)), (lerp(-.4, .35, u), 0, .92), 29, roll=lerp(.04, -.05, u))
        return {}
    return anim


def s_cause(S, T):
    """I am the reason. I told her: go back home. He sits alone on the step by the velvet rope, hat beside him, her card in his claw; the lamps go out one by one behind him."""
    bb = Q.hall(.34, 3.8, window=True, xs=(-3.6, -2.2, 2.2, 3.6))
    RP = Q.Rope((-1.55, .55, 0), (1.55, .55, 0))
    Q.box((0, .25, .06), (1.1, .42, .06), Q.MARB(), bev=.01)
    b = Q.burghi()
    H = bpy.data.objects["dhat"]
    CD = Q.card(None, 1.05)
    KL = K.light("SPOT", (-.3, -1.4, 3.6), 210, (1, .78, .46), .3, (0, 0, .8), None, 32)
    KL.visible_glossy = False

    def anim(t, lt, u):
        bb(t)
        RP.set(0, t)
        s = 1.5 * math.sin(lt * .9)
        H.location, H.rotation_euler = (.62, -.05, -.88), (-.05, .15, .3)
        bu(T, t, lt, b, 0, 0, .12, z=.10, look=(-.45, -.8), wide=0, brow=1., nod=.20 + .03 * math.sin(lt * 1.6), tilt=-.10, arms=(lerp(.8, 1.15, ease(seg(u, .1, .4))), .3), blink=lt - 1.4)
        CD.location, CD.rotation_euler = (-.33, -.47, .74), (-.45, 0, .15)
        KL.data.energy = lerp(230, 120, u)
        cam((lerp(-.9, .3, u), lerp(-2.5, -3.7, ease(u)), lerp(1.0, 1.3, u)), (.02, 0, lerp(.98, .95, u)), 27, roll=lerp(-.03, .03, u))
        return {}
    return anim
