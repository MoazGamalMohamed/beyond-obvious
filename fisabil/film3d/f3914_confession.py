"""FILM 39, scene 14: the confession.

Lines: 0 B Sir inspector... I pulled the plug! | 1 Z Burghi! this is the plug of a sink! it fell from a boat! | 2 B what?! so I am innocent?! | 3 Z innocent! the investigators searched for months... | 4 B and who made the mistake? | 5 Z they never found out! did they drill in a wrong place? or was the map wrong? | 6 B all this... because of a map?! | 7 Z maybe! and the companies paid millions of dollars! | 8 B and I? who pays for my holiday?!"""
import math
import random

try:
    import aqua as AQ
    import bpy
    import bronze as Z
    import cola as CO
    import frost
    import godwit as P
    import grove as GR
    import kit as K
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import plug as Q
    import punch as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from plug import Plug, whirl
    from punch import key
    from rogue import GOLD, IRON, RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "Wikipedia"), (5, 5, "Wikipedia"), (7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_confess)), dict(t0=w(1) - .3, f=live(s_sink)), dict(t0=w(2) - .3, f=live(s_free)), dict(t0=w(3) - .3, f=live(s_months)),
            dict(t0=w(4) - .3, f=live(s_who)), dict(t0=w(5) - .3, f=live(s_map)), dict(t0=w(6) - .3, f=live(s_paper)), dict(t0=w(7) - .3, f=live(s_pay)),
            dict(t0=w(8) - .3, f=live(s_bill))]


def office(k=1., lamp=True):
    """An inspector's den: wood panels, a blind with evening light, filing cabinets, a lamp on a wire. Returns the lamp empty."""
    P.air("gol38", .55 * k)
    for i in range(16):
        box(O.WOOD(i % 2), None, (-4.1 + .55 * i, 4.2, -.02), (.53, 9, .05), bevel=.006)
    box(mat("g_udr", (.030, .014, .006), .9), None, (0, 2, -.10), (12, 14, .04), bevel=0)
    wl = mat("g_pnl", (.30, .135, .042), .55, bump=.4, bscale=14, col2=(.22, .095, .030), cscale=2.)
    for i in range(14):
        box(wl, None, (-4.2 + .65 * i, 7.2, 1.0), (.62, .10, 2.0), bevel=.03)
    box(mat("g_wup", (.145, .20, .070), .9, bump=.3, bscale=30), None, (0, 7.25, 3.2), (9.6, .08, 2.4), bevel=0)
    box(wl, None, (0, 7.12, 2.05), (9.4, .10, .12), bevel=.02)
    box(glow("g_wdg", (1, .60, .22), .75), None, (1.9, 7.18, 2.95), (1.7, .02, 1.35), bevel=0)
    for i in range(11):
        box(O.WOOD(1), None, (1.9, 7.08, 2.36 + .12 * i), (1.8, .11, .015), (.55, 0, 0), 0)
    for x in (1.0, 2.8):
        box(wl, None, (x, 7.1, 2.95), (.09, .12, 1.5), bevel=.02)
    cb = mat("g_cbn", (.30, .33, .115), .4, coat=.4)
    for j in range(2):
        for i in range(4):
            box(cb, None, (-3.1 + .75 * j, 6.75, .22 + .44 * i), (.70, .62, .42), bevel=.012)
            box(O.BRASS(), None, (-3.1 + .75 * j, 6.42, .26 + .44 * i), (.20, .03, .035), bevel=.008)
    for s in (-1, 1):
        for i in range(12):
            box(wl, None, (s * 4.75, 7.0 - .65 * i, 1.0), (.10, .62, 2.0), bevel=.03)
        box(mat("g_wup", (.145, .20, .070), .9, bump=.3, bscale=30), None, (s * 4.8, 3.2, 3.2), (.08, 8.4, 2.4), bevel=0)
    if not lamp:
        return None
    E = K.empty("dlp", (0, 3.0, 3.6))
    K.tube("dlp", [(0, 0, 0), (0, 0, -1.25)], .010, Q.RUBBER(), E)
    V.lathe("dlp", [(.05, -1.20), (.10, -1.26), (.34, -1.46), (.35, -1.48)], mat("g_dls", (.10, .24, .080), .35, coat=.8), E, n=70)
    ball(glow("g_lmp", (1, .78, .34), 4.), E, (0, 0, -1.44), .065)
    q = K.light("POINT", (0, 3.0, 2.02), 95, (1, .78, .42), .10)
    return E, q


def desk(y=2.45, w=2.6):
    for i in range(3):
        box(O.WOOD(i % 2), None, (0, y - .28 + .28 * i, .74), (w, .27, .05), bevel=.008)
    box(O.WOOD(1), None, (0, y - .36, .40), (w - .2, .05, .64), bevel=.01)
    for s in (-1, 1):
        box(O.WOOD(0), None, (s * (w / 2 - .12), y, .36), (.10, .74, .72), bevel=.01)


def s_confess(S, T):
    """The interrogation: a lamp swings over a desk, Burghi with the plug on a cushion, his own claws in toy handcuffs; opposite, with their back to us, sits the inspector: a hat and a coat... with a duck in it."""
    E, q = office(.9)
    K.light("AREA", (-2.4, .2, 2.2), 120, (.75, 1, .60), 2., (0, 3, 1)).visible_glossy = False
    K.light("AREA", (1.5, .4, 1.8), 70, (1, .80, .50), 1.5, (0, 3, 1)).visible_glossy = False
    desk(2.55)
    b = Q.burghi()
    V.lathe("cus", [(0, .76), (.20, .765), (.26, .80), (.22, .85), (0, .87)], mat("g_cus", (.58, .14, .030), .8, bump=.4, bscale=60), None, n=60).location = (0, 2.42, 0)
    p = Plug(.85)
    p.E.location = (0, 2.42, .87)
    HC = [ring(O.BRASS(), None, (0, 0, 0), .060, .013) for _ in range(2)]
    ch = K.tube("hch", [(0, 0, 0)] * 10, .012, O.BRASS(), None)
    co = K.empty("ins", (.72, 1.30, 0))
    cm = mat("g_coa", (.42, .29, .125), .9, bump=.5, bscale=50)
    V.lathe("ins", [(.36, 0), (.34, .5), (.30, .80), (.23, .98), (.11, 1.05), (.12, 1.12)], cm, co, n=60)
    V.lathe("ins", [(0, 1.50), (.10, 1.505), (.15, 1.47), (.17, 1.33), (.30, 1.30), (.30, 1.285), (.15, 1.30)], cm, co, n=60)
    V.lathe("ins", [(.172, 1.335), (.166, 1.385)], mat("g_ink", (.012, .040, .026), .5), co, n=60)
    dk = O.duck(1.35)
    dk.parent = co
    dk.location, dk.rotation_euler = (0, .02, 1.02), (0, 0, PI / 2 + .3)

    def anim(t, lt, u):
        s = .22 * math.sin(2.2 * t)
        E.rotation_euler = (0, s, 0)
        q.location = (-1.44 * math.sin(s), 3.0, 3.6 - 1.52 * math.cos(s))
        bu(T, t, lt, b, 0, 3.35, 0, z=.02, wide=.35, look=(.35, -.35 + .5 * seg(u, .4, .5)), brow=-1., nod=.22 - .15 * seg(u, .4, .5), tilt=.07, arms=(1.32, 1.32), shake=.35, blink=(lt - .8) % 1.4)
        a, c = Q.hand(b, -1, (0, -.02, .05)), Q.hand(b, 1, (0, -.02, .05))
        for o, h in zip(HC, (a, c)):
            o.location, o.rotation_euler = h, (.3, PI / 2, 0)
        A.pts(ch, [tuple(a.lerp(c, i / 9) - Vector((0, .02, .10 * math.sin(PI * i / 9)))) for i in range(10)])
        co.rotation_euler = (0, 0, .15 + .20 * math.sin(1.2 * t))
        dk.rotation_euler.z = PI / 2 + .3 - .9 * seg(u, .72, .86)
        dolly(u, (1.35, -1.0, 1.75), (.15, -.35, 1.45), (.10, 2.9, 1.0), (.05, 2.9, 1.02), 25, (-.05, .04))
        return {}
    return anim


def s_sink(S, T):
    """Ziad holds the big plug against a small washbasin: it fits, plop; the basin fills, a rubber duck floats; on the back of the plug the name of a boat; the lamp goes on over their heads."""
    office(1.3, False)
    L.key(1.1, (0, 2.8, 1.))
    E = K.empty("bas", (.55, 2.85, .62))
    po = mat("g_por", (.86, .80, .62), .15, coat=1.)
    V.lathe("bas", [(.08, 0), (.16, .02), (.36, .16), (.46, .30), (.52, .34), (.54, .33), (.44, .14), (.16, -.06), (.10, -.62), (.20, -.62)], po, E, n=100)
    wt = V.lathe("bas", [(0, .002), (1, 0)], Q.LAKE(), E, n=80)
    K.tube("tap", [(0, .46, .30), (0, .46, .66), (0, .40, .76), (0, .24, .76), (0, .18, .68)], .034, O.BRASS(), E)
    for s in (-1, 1):
        cyl(O.BRASS(), E, (s * .20, .44, .40), .045, .06, n=30, bevel=.008)
        box(O.BRASS(), E, (s * .20, .44, .44), (.16, .03, .025), bevel=.008)
    st = K.tube("stm", [(0, .18, .67), (0, .175, .4), (0, .17, .06)], .022, mat("g_jet", (.13, .34, .16), .10, coat=1.), E, [1, .9, 1.1])
    p = Plug(.62)
    dk = O.duck(.9)
    z = Q.ziad((-.50, 2.95, 0), .25)
    b = Q.burghi()

    def anim(t, lt, u):
        k = ease(seg(u, .30, .42))
        zi(T, t, z, (.44, -.34, lerp(1.32, 1.22, k), .8, .3), (-.30, -.19, .98, 1.05, .35), ease(seg(lt, .05, .35)), yaw=.40, pitch=.18, brows=.8 - .5 * k, blink=lt - 1.9)
        a = Vector((-.02, 2.60, 1.42))
        p.E.location = tuple(a.lerp(Vector((.55, 2.85, .635)), k) + Vector((0, 0, .22 * math.sin(PI * k))))
        p.E.rotation_euler = (lerp(.9, 0, k), 0, lt * .8)
        p.hang(p.top(), (.10, 2.52, 1.24), .04)
        f = seg(u, .44, .85)
        r = .10 + .30 * f ** .5
        wt.location.z, wt.scale = .04 + .25 * f, (r * (f > 0) + 1e-4, r * (f > 0) + 1e-4, 1)
        st.scale = (1, 1, 1) if u > .43 else (.001, .001, .001)
        dk.location = (.55 + .07 * math.sin(2 * t), 2.72, .62 + .05 + .25 * f + 1.6 * (1 - ease(seg(u, .56, .66))))
        dk.rotation_euler = (0, .1 * math.sin(4 * t), 2.6 + .5 * math.sin(1.5 * t))
        dk.scale = (.9 * seg(u, .54, .58) + 1e-4,) * 3
        bu(T, t, lt, b, 1.45, 3.15, -.35, z=.02, wide=.5 + .5 * k, look=(-.7, -.4), brow=-.6 + 1.2 * k, nod=.10, arms=(1.0 + .9 * k, 1.0 + .9 * k), blink=(lt - .9) % 1.8)
        dolly(u, (-.75, -.6, 1.55), (.75, -.35, 1.45), (.35, 2.9, 1.02), (.42, 2.9, .96), 26, (.04, -.05))
        return {}
    return anim


def s_free(S, T):
    """Burghi hops out of a barred frame, handcuffs fly, he dances with the coat of the inspector, the duck on his head; a leap, a turn, a bow; papers snow down."""
    office(1.35, False)
    L.key(1.2, (0, 3., 1.))
    b = Q.burghi()
    gt = K.empty("gat", (0, 0, 0))
    for i in range(8):
        cyl(IRON(), gt, (-.70 + .20 * i, 0, 1.0), .020, 2.0, n=20)
    for z_ in (.05, 1.0, 1.95):
        box(IRON(), gt, (0, 0, z_), (1.55, .05, .05), bevel=.006)
    HC = [ring(O.BRASS(), None, (0, 0, 0), .060, .013) for _ in range(2)]
    q = np.random.default_rng(3).random((40, 6))
    PP = [box(mat("g_cre", (.86, .78, .58), .7), None, (0, 0, -9), (.15, .20, .003), bevel=0) for _ in range(40)]
    dk = O.duck(1.0)

    def anim(t, lt, u):
        k = ease(seg(u, .14, .36))
        gt.location, gt.rotation_euler = (0, 2.55 - .2 * k, 0), (-1.52 * k ** 2, 0, 0)
        j = max(0, u - .30) * (1 / max(u, .01)) * lt
        hop = abs(math.sin(5.2 * j)) * .30 * (u > .30)
        sp = 2 * PI * ease(seg(u, .46, .68))
        bu(T, t, lt, b, .35 * math.sin(2.6 * j), 3.05, .25 * math.sin(5.2 * j) + sp, z=.02 + hop, wide=.9, look=(0, .2), brow=1., nod=-.10 + .45 * ease(seg(u, .84, .94)), tilt=.16 * math.sin(5.2 * j), arms=(2.4 + .4 * math.sin(10.4 * j), 2.4 - .4 * math.sin(10.4 * j)), blink=(lt - .5) % 1.5)
        for i, o in enumerate(HC):
            s = 2 * i - 1
            f = max(0, lt - .25)
            o.location = (s * (.35 + 1.1 * f), 2.7, 1.0 + 2.2 * f - 3.4 * f * f)
            o.rotation_euler = (9 * f, 5 * f, 0)
        for i, o in enumerate(PP):
            v = max(0, lt - .5 - .8 * q[i, 0])
            o.location = (-2.2 + 4.4 * q[i, 1] + .20 * math.sin(3 * t + 6 * q[i, 2]), 2.7 + 2.2 * q[i, 3], max(.02, 2.9 - (.8 + .5 * q[i, 4]) * v))
            o.rotation_euler = (1.2 + 1.0 * math.sin(3 * t + 9 * q[i, 5]), .9 * math.sin(2.4 * t + 5 * q[i, 0]), 6 * q[i, 1] + t) if o.location.z > .03 else (0, 0, 6 * q[i, 1])
            if v == 0:
                o.location.z = 5
        dk.location, dk.rotation_euler = (-1.25, 3.3, .02 + .16 * abs(math.sin(5.2 * j + 1))), (0, 0, -.9 + .5 * math.sin(5 * t))
        dolly(u, (-.9, -1.4, 1.0), (.65, -1.0, 1.35), (0, 3.0, 1.0), (.0, 3.0, .95), 25, (.06, -.06))
        return {}
    return anim


def s_months(S, T):
    """Three investigators with magnifying glasses go round and round the crater... around a table with a model of the lake; the calendar on the wall loses its leaves, their beards grow with every round, one ends as nothing but a beard with a glass."""
    office(1.2, False)
    L.key(1.1, (0, 3.3, .9))
    cyl(O.WOOD(1), None, (0, 3.7, .60), .95, .06, n=100, bevel=.01)
    cyl(O.WOOD(0), None, (0, 3.7, .30), .14, .6, n=40, bevel=.01)
    K.terrain("mdl", mat("g_bnk", (.150, .165, .050), .95, bump=.7, bscale=8, col2=(.27, .20, .080), cscale=1.2), (1.2, 1.2), 80, lambda x, y: .69 + .05 * K.fbm(3 * x, 3 * y, 2, 4) - .16 * math.exp(-(x * x + y * y) / .10)).location = (0, 3.7, 0)
    for i in range(7):
        a = .9 * i
        Q.tree((.50 * math.cos(a), 3.7 + .50 * math.sin(a), .72), .26, i, None, False)
    FF, GL, BD = [], [], []
    bm = [mat("g_brd%d" % i, c_, .9, bump=1., bscale=26) for i, c_ in enumerate(((.33, .14, .040), (.60, .54, .36), (.16, .085, .035)))]
    M.people()
    for i in range(3):
        FF.append(folk(("clerk2", "captain", "clerk1")[i], (0, 0, 0), 0))
        g = K.empty("mgl", (0, 0, 0))
        ring(O.BRASS(), g, (0, 0, .20), .115, .014, (PI / 2, 0, 0))
        ball(K.pbr("g_ln2", (.60, .72, .40), .03, coat=1., alpha=.25), g, (0, 0, .20), (.105, .02, .105))
        cyl(O.WOOD(1), g, (0, 0, .02), .017, .16, n=20)
        GL.append(g)
        BD.append([ball(bm[i], None, (0, 0, -9), .05) for _ in range(9)])
    cl = K.empty("cal", (-1.55, 7.02, 2.75))
    box(mat("g_cre", (.86, .78, .58), .7), cl, (0, 0, 0), (.80, .04, 1.0), bevel=.005)
    box(mat("g_drm", (.72, .20, .035), .5, coat=.5), cl, (0, -.01, .42), (.80, .05, .18), bevel=.005)
    for i in range(20):
        box(mat("g_ink", (.012, .040, .026), .5), cl, (-.28 + .14 * (i % 5), -.024, .20 - .15 * (i // 5)), (.07, .006, .07), bevel=0)
    LV = [K.empty("clf", (0, 0, 0)) for _ in range(6)]
    for e in LV:
        box(mat("g_cre", (.86, .78, .58), .7), e, (0, 0, 0), (.80, .01, .84), bevel=0)
        for i in range(20):
            box(mat("g_ink", (.012, .040, .026), .5), e, (-.28 + .14 * (i % 5), -.010, .26 - .15 * (i // 5)), (.07, .006, .07), bevel=0)

    def anim(t, lt, u):
        for i, f in enumerate(FF):
            a = -PI / 2 + 2 * PI * i / 3 - 1.5 * lt
            x, y = 1.42 * math.cos(a), 3.7 + 1.42 * math.sin(a)
            yaw = math.atan2(-(0 - x), (3.7 - y)) + PI + .9
            f.R.location = (x, y, .05 * abs(math.sin(7 * t + i)))
            f.R.rotation_euler.z = yaw
            f.pose(t, look=(.4, -.5), wide=.4, brow=-.4, nod=.18, blink=(lt - .5 * i) % 2.1, a=(.18, -.38, 1.0), b=(-.10, -.34, .80))
            bpy.context.view_layer.update()
            M_ = f.R.matrix_world
            GL[i].location = M_ @ Vector((.18, -.42, .96))
            GL[i].rotation_euler = (.2, 0, yaw)
            g = .15 + 1.0 * ease(seg(u, .10, .95)) * (1, .75, .9)[i]
            for j, o in enumerate(BD[i]):
                r_, c_ = j // 3, j % 3 - 1
                o.location = M_ @ Vector((.085 * c_ * (1 - .22 * r_), -.235 - .02 * r_, .90 - .30 * g * r_ * .75))
                o.scale = (.070 * (1 - .12 * r_), .055, .060 + .13 * g * (.5 + .25 * r_))
                o.rotation_euler.z = yaw
        for i, e in enumerate(LV):
            v = max(0, lt * 1.0 - .30 * i - .25)
            e.location = (-1.55 + .35 * math.sin(4 * v + i), 6.98 - .9 * min(1, v), 2.67 - 1.3 * v * v if v > 0 else 2.67)
            e.location.z = max(-1, e.location.z)
            e.rotation_euler = (-1.0 * min(1.3, v), .5 * math.sin(5 * v), 0)
        dolly(u, (-1.0, -1.5, 2.1), (.9, -1.2, 1.9), (-.10, 3.8, .95), (0, 3.8, .95), 26, (.05, -.05))
        return {}
    return anim


def s_who(S, T):
    """Burghi with a deerstalker look and a magnifying glass before his eye, the eye is giant; he inspects the row of suspects: a chair, a lamp, the duck, himself in the mirror; the finger wanders."""
    office(1.2, False)
    L.key(1.15, (0, 2.8, .9))
    b = Q.burghi()
    g = K.empty("mgl", (0, 0, 0))
    ring(O.BRASS(), g, (0, 0, .22), .20, .020, (PI / 2, 0, 0))
    cyl(O.WOOD(1), g, (0, 0, -.06), .022, .20, n=20)
    ew = ball(mat("g_eyw", (.90, .86, .72), .15, coat=1., es=.15), g, (0, .02, .22), (.185, .03, .185))
    ek = ball(mat("g_ink", (.012, .040, .026), .5), g, (0, -.012, .22), (.085, .02, .085))
    bx = []
    for i, x in enumerate((-1.75, -1.05, 1.0, 1.75)):
        box(mat("g_pod", (.62, .20, .035), .5, coat=.4), None, (x, 4.3, .22), (.56, .5, .44), bevel=.02)
        U.number(str(i + 1), .20, GOLD(), None, (x, 4.04, .22))
    dk = O.duck(2.2)
    dk.location = (-1.05, 4.3, .46)
    ct = K.empty("cct", (-1.75, 4.3, .44))
    V.lathe("cct", [(0, 0), (.18, 0), (.20, .18), (.19, .20), (.17, .06), (0, .05)], mat("g_pt", (.52, .20, .060), .8), ct, n=50)
    for i in range(6):
        a = 1.05 * i
        K.tube("cct", [(0, 0, .12), (.10 * math.cos(a), .10 * math.sin(a), .42), (.24 * math.cos(a), .24 * math.sin(a), .50)], .03, mat("g_stm", (.12, .24, .040), .8), ct, [1, 1.2, .1])
    m_ = Q.map_(None, (1.0, 4.35, .84), .74, .62, (PI / 2 - .15, 0, 0))
    lp = K.empty("slp", (1.75, 4.3, .44))
    cyl(O.BRASS(), lp, (0, 0, .02), .15, .04, n=40)
    cyl(O.BRASS(), lp, (0, 0, .28), .018, .5, n=20)
    V.lathe("slp", [(.20, .46), (.10, .72)], glow("g_lsh", (1, .74, .30), 1.1), lp, n=40)

    def anim(t, lt, u):
        s = math.sin(2.0 * lt - .6)
        x = lerp(-.55, .45, ease(u))
        bu(T, t, lt, b, x, 3.05, .30 * s, z=.02, wide=.3, look=(.8 * s, 0), brow=-.9, nod=.10, tilt=.12 * s, arms=(1.0, 2.05), blink=(lt - .8) % 1.9)
        bpy.context.view_layer.update()
        h = Q.hand(b, 1, (0, -.10, .02))
        e = bpy.data.objects["b_head"].matrix_world @ Vector((.115, -.42, .02))
        g.location = (e[0], e[1], e[2] - .22)
        g.rotation_euler = (0, .1 * math.sin(3 * t), 0)
        ek.location.x = .070 * s
        q_ = .03 if (lt - .8) % 1.9 < .12 else 1
        ew.scale.z, ek.scale.z = .185 * max(q_, .1), .085 * max(q_, .1)
        dk.rotation_euler.z = -PI / 2 + .6 * s
        dolly(u, (.8, -.9, 1.35), (-.55, -.7, 1.10), (-.05, 3.1, .92), (.05, 3.1, .92), 25, (.05, -.05))
        return {}
    return anim


def s_map(S, T):
    """The map fills the table: two rings of brass, Ziad pushes a small tower from one to the other: from here to there the width of a hand; above the one lies the lake, below the other the mine; at last the paper itself gives a tear."""
    office(1.0, False)
    key(1.15, (0, 2.6, .9))
    for i in range(5):
        box(O.WOOD(i % 2), None, (0, 1.85 + .36 * i, .72), (3.4, .35, .06), bevel=.008)
    m_ = Q.map_(None, (0, 2.50, .778), 2.5, 1.45, (0, 0, .04))
    R1 = [ring(GOLD(), None, (x, y, .812), .135, .013) for x, y in ((-.62, 2.42), (.30, 2.52))]
    tw = Q.Tower((0, 0, 0), .11, 5.)
    ln = [box(mat("g_arw", (.72, .20, .035), .6), None, (-.46 + .085 * i, 2.435 + .009 * i, .800), (.050, .016, .006), (0, 0, .1), 0) for i in range(8)]
    z = Q.ziad((-.15, 3.95, 0), 0.)
    b = Q.burghi()
    cd = K.empty("cnd", (1.45, 2.95, .75))
    cyl(O.BRASS(), cd, (0, 0, .02), .12, .04, n=40)
    cyl(mat("g_cre", (.86, .78, .58), .5, coat=.5), cd, (0, 0, .16), .035, .26, n=30)
    fl = ball(glow("g_flm", (1, .58, .14), 4.), cd, (0, 0, .34), (.018, .018, .040))

    def anim(t, lt, u):
        k = ease(seg(u, .34, .46)) - ease(seg(u, .72, .84))
        x, y = lerp(-.62, .30, k), lerp(2.42, 2.52, k)
        tw.E.location = (x, y, .798 + .10 * (math.sin(PI * seg(u, .34, .46)) + math.sin(PI * seg(u, .72, .84))))
        tw.set(t, 0, 1)
        for i, o in enumerate(R1):
            q_ = .5 + .5 * math.sin(6 * t + PI * i)
            o.scale = (1 + .10 * q_, 1 + .10 * q_, 1 + .3 * q_)
        for i, o in enumerate(ln):
            o.scale.z = .003 * (1 if seg(u, .30, .46) * 8 > i else .01)
            o.location.z = .800 if seg(u, .30, .46) * 8 > i else .6
        fl.scale.z = .040 * (1 + .25 * math.sin(17 * t))
        zi(T, t, z, (.46, -.72, 1.06 + .05 * math.sin(3 * t), .5, .3), (min(-.05, x + .15) - .05, -1.02, .98, .4, -.1), ease(seg(lt, .1, .4)), yaw=.25 * k - .12, pitch=.26, lean=.16, brows=-.2 + .5 * k, blink=lt - 2.3)
        bu(T, t, lt, b, 1.20, 3.75, -.35, z=.12, wide=.7, look=(-.7 + .4 * k, -.7), brow=-.4, nod=.24, arms=(1.2, 1.2), blink=(lt - 1.1) % 2.)
        dolly(u, (-1.0, .1, 2.25), (.8, .25, 2.05), (.05, 2.85, .95), (.10, 2.85, .97), 26, (-.05, .05))
        return {}
    return anim


def s_paper(S, T):
    """Burghi holds the map up against the light of the window; the paper is as thin as a leaf, his eyes shine through two holes in it; he folds it into a boat... a paper hat, puts it on and it falls over his eyes."""
    office(1.25, False)
    L.key(1.15, (0, 2.8, .95))
    b = Q.burghi(True, "none")
    n, m = 40, 24
    pm = mat("g_map", (.80, .68, .44), .85, bump=.3, bscale=20, col2=(.70, .56, .33), cscale=1.5)
    sh = K.mesh("shp", [(0, 0, 0)] * (n * m), OK.grid(n, m), pm, None)
    U_, V_ = np.meshgrid(np.linspace(-.5, .5, n), np.linspace(-.5, .5, m))
    lk = K.tube("shl", [(0, 0, 0)] * 40, .010, mat("g_mlk", (.10, .26, .13), .8), None)
    ht = K.empty("pht", (0, 0, 0))
    K.mesh("pht", [(-.42, 0, 0), (.42, 0, 0), (0, 0, .46), (-.42, -.26, -.02), (.42, -.26, -.02), (-.42, .26, -.02), (.42, .26, -.02)], [(3, 4, 2), (6, 5, 2), (5, 3, 2), (4, 6, 2)], pm, ht, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .012
    K.mesh("pht", [(-.44, -.28, -.05), (.44, -.28, -.05), (.36, -.245, .10), (-.36, -.245, .10)], [(0, 1, 2, 3)], pm, ht, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .012
    K.tube("pht", [(.16 * math.cos(a), -.20 + .07 * math.sin(a), .20 + .075 * math.sin(a)) for a in np.linspace(0, 2 * PI, 30)], .010, mat("g_mlk", (.10, .26, .13), .8), ht)

    def anim(t, lt, u):
        fo = ease(seg(u, .46, .58))
        on = ease(seg(u, .60, .70))
        dr = ease(seg(u, .78, .84))
        bu(T, t, lt, b, 0, 3.0, .10 * math.sin(1.5 * t), z=.02, wide=.8, look=(.3 * math.sin(3 * t), .1), brow=-.5 + .9 * on, nod=-.05 + .10 * dr, tilt=.08 * math.sin(2 * t), arms=(lerp(1.85, 2.6, on) - .9 * dr, lerp(1.85, 2.6, on) - .9 * dr), blink=(lt - .7) % 1.5)
        bpy.context.view_layer.update()
        c = Vector((.0, 2.42, 1.02))
        w = 1.35 * (1 - .75 * fo) * (fo < .98) + 1e-4
        hh = .84 * (1 - .75 * fo) * (fo < .98) + 1e-4
        if fo >= .98:
            c = Vector((0, 0, -5))
        up = lerp(-.30, .0, ease(seg(u, .0, .12)))
        x = c.x + w * U_
        zz = c.z + up + hh * V_
        y = c.y - .06 * np.cos(3 * U_) - .02 * np.sin(8 * U_ + 5 * t) * (V_ < 0)
        A.put(sh, np.stack([x, y, zz], -1).reshape(-1, 3))
        A.pts(lk, [(c.x + w * .30 * math.cos(a), c.y - .085, c.z + up + hh * .32 * math.sin(a) * (1 + .1 * math.sin(3 * a))) for a in np.linspace(0, 2 * PI, 40)])
        M_ = bpy.data.objects["b_head"].matrix_world
        p1 = M_ @ Vector((0, .02, .27 - .20 * dr))
        ht.location = tuple(Vector((0, 2.45, 1.05)).lerp(p1, on))
        s = fo * (1 + .1 * math.sin(PI * seg(u, .84, .92))) + 1e-4
        ht.scale = (s, s, s)
        ht.rotation_euler = (0, .12 * math.sin(3 * t) * on, .2 * (1 - on))
        dolly(u, (-.85, -.75, 1.1), (.55, -.6, 1.30), (0, 2.9, .95), (0, 2.9, 1.0), 23, (-.05, .05))
        return {}
    return anim


def s_pay(S, T):
    """A till as big as a wardrobe, its drawer springs out; coins pour like a waterfall into a barge, the barge sinks to the rail; Ziad stands on the heap and shovels; number wheels rattle."""
    Q.lawn("gol38", 1.15)
    key(1.2, (.2, 3.4, 1.))
    E = K.empty("til", (1.25, 4.6, 0))
    br = O.BRASS()
    bd = mat("g_til", (.42, .11, .032), .35, coat=.8, bump=.2, bscale=20)
    box(bd, E, (0, 0, .42), (1.75, 1.0, .84), bevel=.04)
    box(bd, E, (0, .16, 1.18), (1.55, .70, .72), bevel=.12)
    box(br, E, (0, .20, 1.86), (1.30, .30, .62), bevel=.05)
    DG = []
    for i in range(6):
        c = K.empty("whl", (-.475 + .19 * i, .06, 1.86), E)
        cyl(mat("g_cre", (.86, .78, .58), .5), c, (0, 0, 0), .22, .17, (0, PI / 2, 0), 60, .01)
        for j in range(8):
            a = 2 * PI * j / 8
            e = K.empty("wnm", (0, -.225 * math.cos(a), .225 * math.sin(a)), c)
            e.rotation_euler.x = -a
            U.number(str((j + 3 * i) % 10), .16, mat("g_ink", (.012, .040, .026), .5), e, (0, 0, 0))
        DG.append(c)
    for i in range(12):
        cyl(mat("g_cre", (.86, .78, .58), .4, coat=.7), E, (-.55 + .22 * (i % 6), -.26 - .10 * (i // 6), 1.24 - .22 * (i // 6)), .062, .07, (PI / 2 - .5, 0, 0), 40, .008)
    dw = K.empty("dwr", (0, -.50, .36), E)
    box(bd, dw, (0, 0, 0), (1.50, .10, .42), bevel=.02)
    box(br, dw, (0, -.07, 0), (.40, .05, .05), bevel=.01)
    box(bd, dw, (0, .40, -.17), (1.40, .80, .04), bevel=0)
    g = Q.Barge(0, 1.15, (-.45, 3.2, .26), .12, False)
    N = 330
    q = np.random.default_rng(6).random((N, 7))
    CN = [cyl(GOLD(), None, (0, 0, -9), .075, .018, n=24, bevel=.003) for _ in range(N)]
    z = Q.ziad((-1.05, 3.25, .55), .45)
    sv = K.empty("shv", (0, 0, 0))
    cyl(O.WOOD(1), sv, (0, 0, .25), .018, .9, n=20)
    box(IRON(), sv, (0, 0, -.32), (.24, .03, .30), bevel=.02)

    def anim(t, lt, u):
        op = ease(seg(u, .06, .14))
        dw.location.y = -.50 - .62 * op - .02 * math.sin(30 * t) * op
        for i, c in enumerate(DG):
            c.rotation_euler.x = 9 * lt * (1 + .35 * i)
        dn = .16 * seg(u, .15, 1)
        g.E.location.z = .26 - dn
        g.E.rotation_euler.y = .03 * math.sin(3 * t)
        for i, o in enumerate(CN):
            f = (lt - .10 * lt / max(u, .01)) * 1.0 - 2.6 * q[i, 0] * .9
            tx, ty = -.45 + 2.5 * (q[i, 1] - .5), 3.2 + .80 * (q[i, 2] - .5)
            hz = .56 - dn + .55 * (1 - abs(q[i, 1] - .5) * 1.6) * q[i, 0] * (1 - .8 * abs(q[i, 2] - .5))
            if f <= 0:
                o.location = (0, 0, -9)
                continue
            k = min(1, f / .75)
            x0, y0, z0 = 1.25 + 1.2 * (q[i, 3] - .5), 3.75, .62
            o.location = (lerp(x0, tx, k), lerp(y0, ty, k), lerp(z0, hz, k) + 1.5 * 4 * k * (1 - k) * (.45 + .4 * q[i, 4]))
            o.rotation_euler = ((14 * f + 6 * q[i, 5], 9 * f, 0) if k < 1 else (.5 * (q[i, 5] - .5), .5 * (q[i, 6] - .5), 0))
        s = .5 + .5 * math.sin(4.5 * lt)
        z.location.z = .62 - dn + .22 * seg(u, .2, 1)
        zi(T, t, z, (.42, -.42, .95 + .25 * s, .6, .2), (.12, -.44, .85 + .20 * s, .5, -.1), 1, yaw=.35, pitch=.10, lean=.08, brows=.9, blink=lt - 1.5)
        sv.location = (-.75, 2.80, 1.52 - dn + .25 * s)
        sv.rotation_euler = (.35, -.65 + .4 * s, 0)
        dolly(u, (-1.4, -1.7, 1.25), (.9, -1.5, 1.70), (.10, 3.8, 1.05), (.15, 3.8, 1.08), 27, (.05, -.05))
        return {}
    return anim


def s_bill(S, T):
    """Burghi in the empty lake bed, deck chair, ring round his middle, sun umbrella; he unrolls his own bill: it runs across the mud; he holds out his palm; a single coin falls into it... and rolls away; the duck takes it."""
    Q.shore("gol38", 1.15, y=17., house=True)
    L.key(1.2, (0, 2.9, .9))
    K.terrain("mdf", mat("g_mdf", (.235, .150, .062), .42, coat=.5, bump=.8, bscale=5, col2=(.145, .095, .040), cscale=1.4), (30, 26), 130, lambda x, y: .10 * K.fbm(x * .8, y * .8, 7, 5)).location = (0, 10, 0)
    b = Q.burghi()
    P_ = K.empty("umb", (.85, 3.6, 0))
    P_.rotation_euler = (.05, -.16, 0)
    cyl(O.WOOD(0), P_, (0, 0, 1.0), .025, 2.0, n=20)
    n, m = 64, 14
    for h in range(8):
        v, f = [], []
        for j in range(m):
            for i in range(9):
                a, r = 2 * PI * (h + i / 8) / 8, 1.05 * j / (m - 1)
                v.append((r * math.cos(a), r * math.sin(a), 2.05 + .40 * (1 - (r / 1.05) ** 2) - .05 * abs(math.sin(4 * a)) * (r / 1.05) ** 2))
        K.mesh("umb", v, OK.grid(9, m), mat("g_um%d" % (h % 2), ((.78, .34, .030), (.86, .76, .50))[h % 2], .7), P_).modifiers.new("s", "SOLIDIFY").thickness = .01
    bl = K.mesh("bll", [(0, 0, 0)] * (12 * 80), OK.grid(12, 80), mat("g_cre", (.86, .78, .58), .7), None)
    LN = [box(mat("g_ink", (.012, .040, .026), .5), None, (0, 0, -9), (.20 + .10 * (i % 3), .012, .004), bevel=0) for i in range(26)]
    cn = cyl(GOLD(), None, (0, 0, -9), .075, .018, n=40, bevel=.003)
    dk = O.duck(1.4)

    def path(s, k):
        """The strip: from the hand down to the ground, then over the mud towards us."""
        if s < .75:
            return (-.42 - .05 * s, 2.52 - .10 * s, .95 - 1.15 * s)
        d = s - .75
        return (-.46 - .22 * d + .16 * math.sin(2.2 * d), 2.44 - .62 * d, .10 + .03 * math.sin(7 * d))

    def anim(t, lt, u):
        k = ease(seg(u, .03, .45))
        ln = .3 + 2.6 * k
        v = []
        for j in range(80):
            p = path(ln * j / 79, k)
            for i in range(12):
                v.append((p[0] + .36 * (i / 11 - .5), p[1], p[2]))
        A.put(bl, np.array(v))
        for i, o in enumerate(LN):
            s = .10 + .105 * i
            if s < ln - .05:
                p = path(s, k)
                o.location = (p[0] - .03 * (i % 3), p[1] - .010 * (s < .75), p[2] + .010)
                o.rotation_euler.x = PI / 2 if s < .75 else 0
            else:
                o.location = (0, 0, -9)
        g = ease(seg(u, .48, .58))
        bu(T, t, lt, b, 0, 3.0, -.10, z=.05, wide=.5 + .5 * seg(u, .74, .8), look=(lerp(-.5, .5, g), lerp(-.5, .2, g) - .8 * seg(u, .74, .80)), brow=-1. + .6 * g, nod=.10 + .10 * seg(u, .74, .8), tilt=.08, arms=(1.55, lerp(.9, 1.55, g)), blink=(lt - .9) % 1.7)
        h = Q.hand(b, 1, (.04, -.06, .05))
        f = seg(u, .60, .70)
        if f <= 0:
            cn.location = (0, 0, -9)
        elif f < 1:
            cn.location, cn.rotation_euler = (h[0], h[1], lerp(2.6, h[2], f * f)), (12 * f, 0, 0)
        else:
            r_ = max(0, lt - .72 * lt / u)
            e = seg(u, .76, .96)
            cn.location = (h[0] + .75 * e, h[1] - .25 * e, max(.14, h[2] - 4.9 * r_ * r_ * (u > .74)))
            cn.rotation_euler = (PI / 2 * (u > .76), 6 * e, 0) if u > .76 else (0, 0, 0)
        dk.location, dk.rotation_euler = (lerp(2.6, h[0] + .95, ease(seg(u, .70, .95))), 2.45, .10 + .04 * abs(math.sin(9 * t))), (.10 * math.sin(9 * t), 0, PI)
        dolly(u, (-1.1, -1.0, 1.15), (.65, -.8, 1.25), (.10, 3.0, .92), (.15, 3.0, .90), 25, (.05, -.05))
        return {}
    return anim
