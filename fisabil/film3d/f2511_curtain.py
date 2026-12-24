"""FILM 25, scene 11: behind the curtain. Second idea: it is not dead, it hides behind dust. The Webb telescope finds one weak ember."""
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
SOURCES = [(1, 1, "arXiv 2601.14497"), (3, 3, "arXiv 2601.14497"), (5, 5, "arXiv 2601.05774")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_lift)), dict(t0=w(1) - .3, f=live(s_halt)), dict(t0=g(1, .42), f=live(s_peep)), dict(t0=w(2) - .3, f=live(s_seek)), dict(t0=w(3) - .3, f=live(s_lantern)), dict(t0=g(3, .55), f=live(s_shade)),
            dict(t0=w(4) - .3, f=live(s_count)), dict(t0=w(5) - .3, f=live(s_webb)), dict(t0=g(5, .55), f=live(s_ember)), dict(t0=w(6) - .3, f=live(s_hello)), dict(t0=w(7) - .3, f=live(s_last))]


def desk():
    O.counter((0, .35, 0), 2.0, bell=False)
    O.sheet((0, .22, .845), .62, .60, .05)


def s_lift(S, T):
    """We have found it! I shall stamp the paper: found. He breathes on the big stamp, swings it up with both claws over his head."""
    O.back(2.8, seed=141, w=12, h=6)
    desk()
    ST = O.Stamp("s25_found.png", (0, 0, 0), .62)
    b = O.burghi()

    def anim(t, lt, u):
        k = ease(seg(u, .40, .70))
        bu(T, t, lt, b, 0, .92, .04, z=.10 + .05 * k, look=(0, lerp(-.3, -.5, k)), wide=.6, brow=.9, tilt=.05 * math.sin(4 * lt), arms=(lerp(1.75, 2.75, k), lerp(1.75, 2.75, k)), blink=lt - .8)
        bpy.context.view_layer.update()
        q = (O.claw(-1) + O.claw(1)) / 2
        ST.H.location = (0, 0, 0)
        ST.E.location = q + Vector((0, -.10, -.17))
        ST.E.rotation_euler = (.25 * k, .08 * math.sin(5 * lt), 0)
        cam((lerp(.50, -.15, u), lerp(-1.65, -1.40, u), lerp(1.40, 1.15, u)), (0, .5, lerp(1.15, 1.38, k)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_halt(S, T):
    """Do not stamp anything! The stamp comes down... and stands one finger above the paper: Ziad's hand is under Burghi's arm; dust jumps from the sheet."""
    O.back(2.8, seed=141, w=12, h=6)
    desk()
    ST = O.Stamp("s25_found.png", (0, .20, .85), .62)
    z, b = O.ziad(), O.burghi()
    D_ = W.Dots(90, (.80, .68, .42), .1, "o_ds")
    q = np.random.default_rng(3).random((90, 4))

    def anim(t, lt, u):
        k = seg(u, .0, .16) ** 2
        h = lerp(.55, .085, k) + .006 * math.sin(40 * lt) * (u > .16)
        ST.H.location.z = h
        bu(T, t, lt, b, .10, .98, .0, z=.06, look=(lerp(0, -.8, ease(seg(u, .25, .4))), -.2), wide=1, brow=-.4, nod=.10, arms=(1.35, 1.35), blink=lt - 1.1)
        z.location, z.rotation_euler = (-.78, .72, 0), (0, 0, .80)
        zi(T, t, z, (.20, -.50, 1.06, -.3, 1.2), None, 1, yaw=.0, pitch=.10, brows=-.3, lids=.3, blink=lt - .8)
        a = np.clip((lt - .22) * .8 - .1 * q[:, 0], 0, 1)
        an = 6.28 * q[:, 1]
        D_.set(np.column_stack([(.12 + .5 * a ** .5) * np.cos(an), .20 + (.10 + .35 * a ** .5) * np.sin(an), .86 + .22 * a * q[:, 2]]), .007 * np.sin(PI * a) * (.4 + q[:, 3]))
        cam((lerp(.75, .25, ease(u)), lerp(-1.05, -1.55, ease(u)), lerp(1.0, 1.25, u)), (lerp(.05, -.15, u), .4, lerp(.95, 1.12, ease(u))), 21, roll=lerp(.08, -.04, u))
        return {}
    return anim


def s_peep(S, T):
    """Some scholars say it never died. A wide dust-brown curtain hangs in the black; a flame tip shows at its edge, then an eye; it goes back quickly."""
    O.space()
    st = O.stars(900, 142)
    o, f = O.curtain(-3.0, .55, 3.0, 2.2, -2.4, (.20, .115, .045), folds=.34, name="ctn")
    K.tube("rl", [(-6, 3.0, 2.25), (6, 3.0, 2.25)], .03, O.BRASS())
    SR = O.Star((.3, 3.9, .1), .95, es=.62)
    K.light("AREA", (2.0, .2, 2.4), 130, (1, .80, .50), 1.2, (0, 3, .2)).visible_glossy = False

    def anim(t, lt, u):
        st(t)
        f(.0, 1.6 * t)
        k = ease(seg(u, .15, .40)) - ease(seg(u, .74, .82))
        SR.E.location.x = lerp(-.55, .72, k)
        SR.set(t, (-.6, -.1), .6 * k, .05, lt - 1.2, 1, 1, brow=.8, tilt=.16 * k)
        cam((lerp(1.2, .2, u), lerp(-1.1, -.6, u), lerp(.5, .15, u)), (lerp(.45, .55, u), 3.2, .1), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_seek(S, T):
    """It did not die? Then where is it? He looks under the lamp shade, in the globe, under the sheet, in his own pocket; head first in a case of lost umbrellas."""
    O.back(2.6, seed=143, w=11, h=6)
    TH = O.things(4, 14, ((-1.5, 1.5), (1.4, 2.0)), 0, 1.0)
    CS = [O.case(1.6)]
    CS[0].location = (.55, .70, 0)
    b = O.burghi()
    HT = K.empty("hat9", (0, 0, 0))
    V.lathe("ha", [(.24, .004), (.245, .012), (.15, .024), (.135, .05), (.128, .20), (.10, .225), (0, .215)], mat("o_h1", (.10, .055, .025), .8), HT, n=60)

    def anim(t, lt, u):
        p = seg(u, .0, .33), seg(u, .33, .66), seg(u, .66, 1)
        x = lerp(-.55, .10, ease(p[1])) + .18 * ease(p[2])
        d = math.sin(PI * p[0]) + math.sin(PI * p[1]) + math.sin(PI * p[2])
        bu(T, t, lt, b, x, .55, lerp(-.5, .5, ease(p[1])), z=-.10 * d, look=(lerp(-.6, .7, ease(p[1])), -.6), wide=.7, brow=-.2, tilt=.25 * math.sin(7 * lt), nod=.35 * d, arms=(1.3 + .7 * d, 1.3 + .7 * abs(math.sin(5 * lt))), blink=lt - 1.2)
        bpy.context.view_layer.update()
        HT.location, HT.rotation_euler = O.claw(-1) + Vector((0, -.05, .02)), (.6 * math.sin(6 * lt), .5, 0)
        CS[0].rotation_euler = (0, .10 * math.sin(16 * lt) * (u > .6), .2)
        cam((lerp(-.45, .35, u), lerp(-1.75, -1.60, u), lerp(1.20, 1.0, u)), (lerp(-.15, .12, u), .6, .92), 20, roll=lerp(-.07, .07, u))
        return {}
    return anim


def dustwall(n=9000, seed=1, y=3.0, d=1.2, w=(7, 4.4), hole=None):
    """A bank of brown dust. set(t, k): k = how thick it is."""
    q = np.random.default_rng(seed)
    P = np.column_stack([w[0] * (q.random(n) - .5), y + d * (q.random(n) - .5), w[1] * (q.random(n) - .5)])
    den = .5 + .5 * np.sin(1.7 * P[:, 0] + 2.1 * np.sin(1.3 * P[:, 2])) * np.cos(1.9 * P[:, 2] + .8 * P[:, 0])
    r = (.012 + .050 * q.random(n) ** 2) * (.45 + .75 * den)
    c = q.random(n) < .5
    D1, D2 = W.Dots(int(c.sum()), (.26, .150, .062), .0, "o_w1"), W.Dots(int((~c).sum()), (.16, .085, .030), .0, "o_w2")
    ph = q.uniform(0, 6.283, n)

    def f(t, k=1.):
        X_ = P + np.column_stack([.10 * np.sin(.5 * t + ph), 0 * ph, .08 * np.cos(.4 * t + ph)])
        D1.set(X_[c], r[c] * k)
        D2.set(X_[~c], r[~c] * k)
    return f


def s_lantern(S, T):
    """Perhaps it hides behind the dust. Real dust now: a bank of brown grains drifts before the star; its gold gets weaker, redder, and is out; the edges of the cloud still glow."""
    O.space()
    st = O.stars(900, 144)
    SR = O.Star((0, 5.0, 0), 1.05, es=.75)
    DW = dustwall(9000, 2, 3.2, 1.0, (8.4, 4.8))
    l = K.light("POINT", (0, 4.1, 0), 160, (1, .46, .10), .8)
    PV = K.empty("dpv", (0, 0, 0))
    for o in bpy.data.objects:
        if o.type == "MESH" and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith(("o_w1", "o_w2")):
            o.parent = PV
    K.light("AREA", (-3, -1, 3), 90, (.8, 1, .7), 1.5, (0, 3, 0)).visible_glossy = False

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .05, .95))
        PV.location.x = lerp(6.6, .3, k)
        DW(t, 1)
        SR.set(t, (.5 * (1 - k), .1), .4, .1, lt - 1.0, 1, 1, brow=.4)
        cam((lerp(-1.1, -.2, u), lerp(-1.6, -1.1, u), lerp(.5, .1, u)), (0, 3.6, 0), 20, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_shade(S, T):
    """...like a lamp behind a curtain. In the office: Ziad draws a heavy curtain before a burning lamp; only a soft glow in the folds; he lifts one finger: it is still there."""
    O.office(seed=145, wide=2.8, k=.60, lamps=2)
    o, f = O.curtain(-1.6, 1.15, 1.35, 3.1, 0, (.34, .20, .05), folds=.26, name="ctn")
    K.tube("rl", [(-1.7, 1.35, 3.12), (1.7, 1.35, 3.12)], .025, O.BRASS())
    LP = O.lamp((.15, 1.95, 1.75), 1.25, 0)
    l = K.light("POINT", (.15, 1.80, 1.45), 55, (1, .56, .16), .15)
    b_ = bpy.data.objects["ctn"].data.materials[0].node_tree.nodes["Principled BSDF"]
    b_.inputs["Transmission Weight"].default_value = 0
    GW = K.light("AREA", (.15, .95, 1.45), 14, (1, .48, .12), .25, (.15, 3, 1.45))
    GW.visible_glossy = False
    z = O.ziad()

    def anim(t, lt, u):
        k = 1 - ease(seg(u, .0, .48))
        f(.82 * k, t)
        GW.data.energy = 14 * (1 - k)
        x = lerp(1.15, -1.0, .84 * k)
        z.location, z.rotation_euler = (min(1.0, x + .30), .80, 0), (0, 0, lerp(-.9, -.35, ease(seg(u, .5, .7))))
        a = ease(seg(u, .52, .68))
        zi(T, t, z, None, (lerp(-.34, -.26, a), lerp(-.38, -.34, a), lerp(1.30, 1.42, a), lerp(-.4, .1, a), .6), 1, yaw=lerp(.3, .0, a), brows=.4 * a, blink=lt - .7)
        cam((lerp(-.9, -.2, u), lerp(-1.95, -1.70, u), lerp(1.20, 1.35, u)), (.15, 1.0, 1.38), 20, roll=lerp(-.05, .03, u))
        return {}
    return anim


def s_count(S, T):
    """A star that plays hide and seek! And who can see behind the curtain? Burghi leans on the wall of drawers with his eyes shut and counts on his claws; behind him a big gold star on tip toes slips behind a hat stand far too thin for it."""
    O.back(3.0, seed=146, w=12, h=6)
    b = O.burghi()
    SR = O.Star((0, 0, 0), .58, es=.55)
    K.tube("hs", [(1.0, 1.5, 0), (1.0, 1.5, 1.95)], .035, O.WOOD(1))
    V.lathe("hs", [(.26, 0), (.25, .03), (.06, .07), (.035, .12)], O.WOOD(1), K.empty("hse", (1.0, 1.5, 0)), n=50)
    for a in (0, 1.57, 3.14, 4.71):
        K.tube("hs", [(1.0, 1.5, 1.72), (1.0 + .14 * math.cos(a + .4), 1.5 + .14 * math.sin(a + .4), 1.74), (1.0 + .20 * math.cos(a + .4), 1.5 + .20 * math.sin(a + .4), 1.86)], .016, O.BRASS())
    LG = [K.tube("lg", [(0, 0, 0)] * 5, .035, mat("o_br", (.46, .12, .008), .7, bump=.8, bscale=30)) for _ in range(2)]
    SH = [K.prim("uv_sphere", "lg", O.WOOD(2), None, scale=(.07, .11, .05), segments=24, ring_count=16) for _ in range(2)]

    def anim(t, lt, u):
        pk = u > .62
        bu(T, t, lt, b, -.72, .75, lerp(-.75, .55, ease(seg(u, .56, .66))), z=0, look=(.6 if pk else -.2, .0), wide=.6 * pk, brow=.6, tilt=.05 * math.sin(6 * lt), arms=(2.0, lerp(2.0, 1.5, seg(u, .56, .7))), blink=9 if pk else .09)
        k = seg(u, .02, .55)
        x = lerp(-1.6, 1.0, k)
        ph = 13 * k
        z_ = 1.02 + .06 * abs(math.sin(ph)) * (k < 1)
        SR.E.location = (x, 1.95, z_)
        SR.set(t, (-.5 if k < 1 else .0, -.1), .4, .05, lt - .9 if not pk else 9, .9, 1, brow=.8, tilt=.12 * math.sin(ph) * (k < 1))
        for i, (o, s) in enumerate(zip(LG, SH)):
            q = (-1) ** i
            f_ = max(0, math.sin(ph + i * PI)) * (k < 1)
            F = Vector((x + q * .16 + .10 * math.cos(ph + i * PI) * (k < 1), 1.90, .05 + .22 * f_))
            A_ = Vector((x + q * .16, 1.95, z_ - .52))
            A.pts(o, [tuple(A_.lerp(F, h / 4) + Vector((.05 * math.sin(PI * h / 4), -.03, 0))) for h in range(5)])
            s.location, s.rotation_euler = F + Vector((0, -.04, 0)), (.6 * (k < 1), 0, .4)
        cam((lerp(-.55, .35, ease(u)), lerp(-1.95, -1.75, u), lerp(1.05, 1.20, u)), (lerp(-.25, .20, ease(u)), 1.1, 1.05), 19, roll=lerp(.04, -.05, u))
        return {}
    return anim


def s_webb(S, T):
    """The James Webb telescope. Eighteen gold mirrors turn into the light one after the other over the foil kite; in every one of them the same small spark."""
    O.space()
    st = O.stars(1100, 147)
    WB = O.Webb((.1, 3.0, .25), 1.05, 0)
    K.light("AREA", (-2.4, -1.6, 2.6), 190, (1, .84, .55), 1.6, (0, 3, .2))
    K.light("AREA", (2.8, .6, .8), 90, (.60, 1, .72), .9, (0, 3, .2))
    K.light("AREA", (0, -3.5, 0), 40, (1, .55, .2), .5, (0, 3, .3))

    def anim(t, lt, u):
        st(t)
        WB.E.rotation_euler = (.05 * math.sin(.8 * lt), .04 * math.sin(.6 * lt), lerp(-.95, .30, ease(u)))
        WB.E.location.z = .25 + .04 * math.sin(1.2 * lt)
        cam((lerp(-1.6, .4, ease(u)), lerp(-.9, -.4, u), lerp(1.1, .45, u)), (.1, 3.0, .02), 20, roll=lerp(-.12, .05, u))
        return {}
    return anim


def s_ember(S, T):
    """It looked, and found a weak red ember. We push through the dust, grain by grain; it opens like a door; in the last dark room sits one small ember that breathes."""
    O.space(.3)
    n = 1500
    q = np.random.default_rng(9)
    P = np.column_stack([5.2 * (q.random(n) - .5), 12 * q.random(n), 3.4 * (q.random(n) - .5)])
    rr = np.hypot(P[:, 0], P[:, 2] * 1.3)
    keep = rr > .18 + .55 * (P[:, 1] / 12)
    P = P[keep]
    r = (.02 + .10 * q.random(len(P)) ** 2)
    D1 = W.Dots(len(P) // 2, (.26, .150, .062), .0, "o_w1")
    D2 = W.Dots(len(P) - len(P) // 2, (.16, .085, .030), .0, "o_w2")
    D1.set(P[:len(P) // 2], r[:len(P) // 2])
    D2.set(P[len(P) // 2:], r[len(P) // 2:])
    em = K.pbr("o_em", (.05, .008, .001), .8, emit=(1, .20, .001), es=.62, bump=1.6, bscale=5)
    EM = K.prim("ico_sphere", "em", em, None, loc=(.0, 11.2, 0), subdivisions=5, radius=.34)
    l = K.light("POINT", (0, 10.6, 0), 120, (1, .30, .05), .3)
    l2 = K.light("POINT", (0, 0, .4), 10, (1, .76, .46), .3)

    def anim(t, lt, u):
        k = 1 + .30 * math.sin(2.6 * lt)
        em.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .62 * k
        l.data.energy = 130 * k
        EM.rotation_euler.z = .3 * t
        y = lerp(-1.2, 7.6, ease(u))
        l2.location = (.3, y + .2, .5)
        cam((.22 * math.sin(2.2 * u), y, .12 * math.cos(3 * u)), (0, 11.2, 0), 21, roll=lerp(-.30, .10, u))
        return {}
    return anim


def ember(par=None, r=.075):
    em = K.pbr("o_em", (.05, .008, .001), .8, emit=(1, .20, .001), es=.62, bump=1.6, bscale=16)
    E = K.empty("eme", (0, 0, 0), par)
    K.prim("ico_sphere", "em", em, E, subdivisions=5, radius=r)
    ey = [K.prim("uv_sphere", "emy", mat("o_ink", (.035, .025, .015), .1, coat=1.), E, loc=(s * r * .34, -r * .93, r * .12), scale=(r * .10, r * .06, r * .14), segments=18, ring_count=12) for s in (-1, 1)]
    l = K.light("POINT", (0, -.10, .06), 4, (1, .34, .06), .05, None, E)
    return E, em, l, ey


def s_hello(S, T):
    """This is him! Small, but alive! The ember in a lantern glass in Burghi's claws; he bends down to it, his whole face goes gold-red; it blinks."""
    O.back(2.8, seed=148, k=.55)
    b = O.burghi()
    E, em, l, ey = ember(None, .070)
    l.data.energy = 5
    GL = K.empty("lgl", (0, 0, 0))
    V.lathe("lg", [(0, -.115), (.105, -.115), (.110, -.10), (.105, -.085), (0, -.085)], O.BRASS(), GL, n=50)
    X.thin(V.lathe("lg", [(.092, -.085), (.105, .0), (.092, .10), (.060, .14)], K.pbr("o_gg", (.85, 1, .88), .03, coat=1., alpha=.16), GL, n=50))
    V.lathe("lg", [(.070, .14), (.074, .15), (.040, .19), (0, .20)], O.BRASS(), GL, n=50)
    K.tube("lg", [(-.07, 0, .15), (-.05, 0, .27), (.05, 0, .27), (.07, 0, .15)], .006, O.BRASS(), GL)

    def anim(t, lt, u):
        bu(T, t, lt, b, .0, .45, .10, z=0, look=(.0, -.75), wide=.8, brow=1., tilt=.10 * math.sin(3 * lt), nod=.24, arms=(1.85, 1.85), blink=lt - 1.)
        bpy.context.view_layer.update()
        q = (O.claw(-1) + O.claw(1)) / 2 + Vector((0, -.06, .02))
        GL.location, GL.rotation_euler = q, (0, .06 * math.sin(3 * lt), 0)
        E.location = q + Vector((0, 0, .01 + .01 * math.sin(4 * lt)))
        k = 1 + .25 * math.sin(2.6 * lt)
        em.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .62 * k
        l.data.energy = 5 * k
        for o in ey:
            o.scale.z = .070 * .14 * (.1 if abs(lt - 1.3) < .08 else 1)
        cam((lerp(-.35, .20, u), lerp(-1.35, -1.05, u), lerp(1.10, 1.0, u)), (0, .3, lerp(1.02, .98, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_last(S, T):
    """Or this is the last that is left of it. We do not know yet. Ziad holds the lantern at the height of his eyes in the dark; the ember gets weaker... and does not go out."""
    O.back(2.8, seed=149, k=.32)
    z = O.ziad()
    E, em, l, ey = ember(None, .070)
    GL = K.empty("lgl", (0, 0, 0))
    V.lathe("lg", [(0, -.115), (.105, -.115), (.110, -.10), (.105, -.085), (0, -.085)], O.BRASS(), GL, n=50)
    X.thin(V.lathe("lg", [(.092, -.085), (.105, .0), (.092, .10), (.060, .14)], K.pbr("o_gg", (.85, 1, .88), .03, coat=1., alpha=.16), GL, n=50))
    V.lathe("lg", [(.070, .14), (.074, .15), (.040, .19), (0, .20)], O.BRASS(), GL, n=50)
    K.tube("lg", [(-.07, 0, .15), (-.05, 0, .27), (.05, 0, .27), (.07, 0, .15)], .006, O.BRASS(), GL)
    K.light("AREA", (.9, -1.3, 1.7), 16, (1, .74, .42), .6, (0, .4, 1.5)).visible_glossy = False

    def anim(t, lt, u):
        z.location, z.rotation_euler = (.06, .50, 0), (0, 0, .18)
        G_ = Vector((-.20, .08, 1.36 + .012 * math.sin(1.4 * lt)))
        GL.location, GL.rotation_euler.y = G_, .05 * math.sin(1.7 * lt)
        E.location = G_
        zi(T, t, z, None, A.grip(z, G_ + Vector((0, 0, .27)), -.2, .8), 1, yaw=-.30, pitch=.10, brows=.1, blink=lt - .9)
        k = lerp(1.1, .35, ease(seg(u, .2, .8))) * (1 + .15 * math.sin(3 * lt)) + .35 * ease(seg(u, .86, 1))
        em.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .66 * k
        l.data.energy = 9 * k
        cam((lerp(-.65, -.15, u), lerp(-1.25, -.85, ease(u)), lerp(1.45, 1.42, u)), (-.05, .4, lerp(1.42, 1.44, u)), 23, roll=lerp(-.04, .03, u))
        return {}
    return anim
