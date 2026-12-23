"""FILM 20, scene 12: heavy goods.

Lines: 0 B how does a lift stop with no button? | 1 Z because of the goods! The rain and the hail got heavier than it can carry | 2 B so everything fell! | 3 Z and pulled the cold air down with it | 4 B another lift! But it goes down! |
5 Z and when it gets to the ground it cuts the way of the warm air | (the motor groans, lamps out, silence) | 6 B Ziad... the lift has gone silent | 7 Z the shop switched itself off... with its own rain! | 8 B this is the most stupid boss I have known! | 9 Z hold on tight. We are going down!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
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
SOURCES = [(1, 1, "NOAA NSSL"), (3, 3, "NOAA NSSL"), (5, 5, "NOAA NSSL")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_button)), dict(t0=w(1) - .3, f=live(s_goods)), dict(t0=w(2) - .3, f=live(s_fell)), dict(t0=w(3) - .3, f=live(s_cold)), dict(t0=w(4) - .3, f=live(s_other)), dict(t0=w(5) - .3, f=live(s_cuts)), dict(t0=e(5) + .15, f=live(s_groan)),
            dict(t0=w(6) - .3, f=live(s_silent)), dict(t0=w(7) - .3, f=live(s_candle)), dict(t0=w(8) - .3, f=live(s_boss)), dict(t0=w(9) - .3, f=live(s_down))]


def store(seed=1, look="cell", k=1.2, kind="storm", flat=2.6):
    A.air(look, k)
    h = I.floor(kind, 140 + seed, flat=flat)
    I.bank([(-3.8, 5.0, 1.3, 2.0), (3.8, 5.2, 1.4, 2.1), (0, 6.6, 2.1, 2.4), (-5.6, 3.2, 1., 1.6), (5.6, 3.2, 1., 1.6)], "dark" if kind == "storm" else kind, seed)
    return h


def drop(loc=(0, 0, 0), r=.1, par=None):
    """A fat drop with a point on top."""
    o = V.lathe("dp", [(0, -r), (.55 * r, -.85 * r), (.95 * r, -.25 * r), (.90 * r, .30 * r), (.45 * r, 1.0 * r), (.12 * r, 1.65 * r), (0, 1.85 * r)], K.pbr("t_dr2", (.10, .50, .38), .04, coat=1., emit=(.10, .55, .38), es=.10), par, n=40)
    o.location = loc
    return o


def s_button(S, T):
    """How does a lift stop with no button? A brass wall with forty round buttons, each with an arrow up; Burghi presses them with both claws, with his forehead, quicker and quicker; every one goes ding and lights."""
    store(1)
    b = I.burghi()
    BR = K.empty("br", (.62, .95, 1.10))
    BR.rotation_euler.z = -.42
    K.prim("cube", "br", I.GOLD(), BR, scale=(.62, .05, .86), size=2, bevel=.04)
    BT = []
    for j in range(8):
        for i in range(5):
            m = K.pbr("bt%d" % (j * 5 + i), (.80, .62, .32), .4, emit=(1, .34, .03), es=.0)
            o = K.prim("cylinder", "bt", m, BR, loc=(-.42 + .21 * i, -.065, -.70 + .20 * j), rot=(PI / 2, 0, 0), radius=.074, depth=.05, vertices=40, bevel=.012)
            K.mesh("ar", [(-.030, -.028, -.018), (.030, -.028, -.018), (0, -.028, .034)], [(0, 1, 2)], I.RED(), o, smooth=False).rotation_euler = (-PI / 2, 0, 0)
            BT.append((o, m))
    q = random.Random(4)
    SQ = [q.randrange(40) for _ in range(60)]
    I.key(1.3, (.2, .7, 1.2))

    def anim(t, lt, u):
        g = 3 * lt + 1.2 * lt * lt
        n = int(g)
        for i, (o, m) in enumerate(BT):
            on = i in SQ[max(0, n - 5):n + 1]
            now = SQ[n % 60] == i
            o.location.y = -.065 + .030 * now
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.1 * on
        o = BT[SQ[n % 60]][0]
        h = seg(u, .60, .68)
        s = math.sin(g * PI)
        bu(T, t, lt, b, -.30 + .06 * h * abs(s), .36, .75, z=.03, look=(.7, o.location.z * .8), wide=.8, brow=-.7, nod=.14 * h * abs(s), tilt=.08 * s, arms=(1.4 + .5 * max(0, s), 1.4 + .5 * max(0, -s)), blink=lt - 1.1)
        cam((lerp(-1.3, -.2, ease(u)), lerp(-1.9, -1.55, u), lerp(1.45, 1.25, u)), (.16, .7, lerp(1.10, 1.16, u)), 23, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_goods(S, T):
    """The goods got heavier than it can carry. Long brass shelves, on them hail balls in rows and fat drops in jars; more and more come; the boards bend like bows; Ziad props the lowest up with both hands, his knees tremble."""
    store(2)
    z = I.ziad((0, .95, 0), .0)
    q = random.Random(5)
    for x in (-1.75, 1.75):
        K.prim("cylinder", "sh", I.GOLD(), None, loc=(x, 1.15, 1.6), radius=.045, depth=3.2, vertices=30)
    Z0 = (1.72, 2.12, 2.52)
    BD = [K.tube("sb", [(0, 0, 0)] * 7, .030, A.WOOD()) for _ in range(9)]
    G = []
    for j in range(3):
        for i in range(13):
            x = -1.55 + 3.1 * i / 12
            r = q.uniform(.085, .135)
            G.append((I.stone((0, 0, 0), r, i + j, None, I.FROST(), .18, 4) if (i + j) % 3 else drop((0, 0, 0), r), x, j, r, q.random()))
    CR = W.Dots(260, (.88, .92, .74), .3, "crm")
    qq = np.random.default_rng(3).random((260, 4))
    I.key(1.25, (0, .9, 1.5))

    def anim(t, lt, u):
        k = ease(u)
        sg = lambda x, j: -(.05 + .20 * k * (1 + .15 * j)) * max(0, 1 - (x / 1.75) ** 2) - .012 * k * math.sin(lt * 23 + j)
        for j in range(3):
            for d in range(3):
                A.pts(BD[3 * j + d], [(x, .98 + .14 * d, Z0[j] + sg(x, j)) for x in np.linspace(-1.75, 1.75, 7)])
        for o, x, j, r, p in G:
            f = seg(u, .7 * p, .7 * p + .12)
            zz = Z0[j] + sg(x, j) + .03 + r
            o.location = (x, 1.08, zz + 1.6 * (1 - f) ** 2 * (p > .25))
            o.scale = (1 if f > 0 or p <= .25 else 1e-4,) * 3
        g = (qq[:, 0] + lt * .8) % 1
        x = -1.7 + 3.4 * qq[:, 1]
        CR.set(np.column_stack([x, .95 + .2 * qq[:, 2], 1.7 - 1.7 * g * g]), .010 * qq[:, 3] * k + 1e-5)
        s = math.sin(lt * 15) * k
        zh = Z0[0] + sg(.3, 0) - .02
        zi(T, t, z, (.34, -.02, zh, -1.4, .1), (-.34, -.02, zh, -1.4, .1), ease(seg(u, .02, .12)), yaw=.14 * math.sin(lt * 1.4), pitch=-.10 + .12 * k, brows=lerp(.5, -.3, k), lids=.15 * k, blink=lt - 1.6, lean=.012 * s)
        cam((lerp(-1.1, .55, ease(u)), lerp(-2.7, -2.2, u), lerp(1.05, 1.35, u)), (0, .95, lerp(1.68, 1.58, u)), 21, roll=lerp(-.05, .05, u) + .004 * s)
        return {}
    return anim


def s_fell(S, T):
    """So everything fell! An avalanche of white balls and drops comes down the shaft; Burghi rides it on a brass tray like a surfer, claws out, hat in the wind."""
    A.air("cell", 1.2)
    SH = I.Shaft("storm", r=5.6, seed=143, front=-9, n=110, span=20, k2="dark")
    b = I.burghi()
    TR = V.lathe("tr", [(0, 0), (.48, 0), (.53, .04), (.52, .045), (.47, .012), (0, .012)], I.GOLD(), None, n=80)
    q = random.Random(4)
    B = []
    for i in range(150):
        r = q.uniform(.08, .24)
        B.append((I.stone((0, 0, 0), r, i, None, I.FROST(), .20, 3) if i % 3 else drop((0, 0, 0), r), q.uniform(-2.8, 2.8), q.uniform(-.8, 3.6), q.random(), q.uniform(.8, 1.3)))
    I.key(1.25, (0, .3, 1.2))

    def anim(t, lt, u):
        SH.set(-lt * 7)
        for o, x, y, p, v in B:
            g = (p + lt * .42 * v) % 1
            zz = 3.6 - 6.4 * g
            if abs(x) < .75 and -.5 < y < 1.2:
                y = 1.6 + y
            o.location = (x + .15 * math.sin(lt * 3 + p * 9), y, zz)
            o.rotation_euler = (lt * 4 * v, lt * 3, 0) if o.name.startswith("st") else (0, 0, 0)
        s = math.sin(lt * 4)
        a = .24 * s
        x = .45 * math.sin(lt * 2)
        zz = .25 + .14 * math.sin(lt * 5.3)
        bu(T, t, lt, b, x, .35, .5 + .3 * s, z=zz, look=(.5 * s, -.3), wide=1.1, brow=.8, tilt=-.8 * a, arms=(2.0 + .4 * s, 2.0 - .4 * s), blink=lt - 1.0)
        TR.location, TR.rotation_euler = (x, .35, zz - .02), (.05, a, 0)
        cam((lerp(1.4, -.7, ease(u)), lerp(-2.7, -2.3, u), lerp(2.3, 1.3, u)), (.1 * s, .35, lerp(1.0, 1.10, u)), 22, roll=lerp(.16, -.14, u))
        return {}
    return anim


def s_cold(S, T):
    """And pulled the cold air down with it. Every falling drop drags a long pale green veil behind; Ziad stands in the draught: his jacket flaps, his breath is white, he hugs himself; amber warm beads flee sideways."""
    store(4)
    z = I.ziad((0, .95, 0), .0)
    q = random.Random(4)
    vm = K.pbr("t_ve", (.24, .72, .52), .6, emit=(.14, .62, .42), es=.30, alpha=.34)
    D_ = []
    for i in range(44):
        a = q.uniform(0, 2 * PI)
        r = q.uniform(.75, 3.)
        x, y = r * math.cos(a), .95 + .8 * r * math.sin(a)
        if y < 0 and abs(x) < .6:
            x += 1.2
        o = drop((x, y, 0), .07 + .05 * q.random())
        v = K.tube("vl", [(0, 0, .12), (.02, 0, .5), (0, 0, 1.0), (-.02, 0, 1.7)], .055, vm, o, [1.2, 1., .6, .05])
        v.visible_shadow = False
        D_.append((o, q.random(), q.uniform(.9, 1.4)))
    n = 300
    qq = np.random.default_rng(3).random((n, 4))
    WM = W.Dots(n, (1, .17, .004), .75, "wm")
    BR = W.Dots(120, (.80, .92, .76), .2, "bre")
    qb = np.random.default_rng(4).random((120, 4))
    I.key(1.2, (0, .9, 1.4))

    def anim(t, lt, u):
        for o, p, v in D_:
            o.location.z = 3.8 - 5.2 * ((p + lt * .60 * v) % 1)
        g = (qq[:, 0] + lt * .5) % 1
        a = qq[:, 1] * 6.283
        r = .6 + 3.6 * g
        WM.set(np.column_stack([r * np.cos(a), 1.0 + .8 * r * np.sin(a), .10 + .5 * qq[:, 2] + .5 * g]), (.010 + .012 * qq[:, 3]) * (1 - g) + 1e-5)
        s = math.sin(lt * 13)
        k = ease(seg(u, .25, .42))
        zi(T, t, z, (lerp(.46, -.12, k), lerp(-.30, -.24, k), lerp(1.30, 1.20, k) + .006 * s * k, lerp(-1.2, -.2, k), .3), (lerp(-.46, .12, k), lerp(-.30, -.28, k), lerp(1.30, 1.12, k) + .006 * s * k, lerp(-1.2, -.2, k), .3), ease(seg(u, .02, .12)), yaw=.18 * math.sin(lt * 1.5), pitch=lerp(-.10, .06, k), brows=.2, blink=lt - 1.3, lean=.006 * s * k)
        m = z.matrix_world @ z.pose.bones["FK-Head"].matrix
        c = m.translation + Vector((0, -.12, .04))
        gb = (qb[:, 0] + lt * .7) % 1
        BR.set(np.column_stack([c.x + (qb[:, 1] - .5) * .22 * gb, c.y - .30 * gb, c.z - .10 * gb + (qb[:, 2] - .5) * .14 * gb]), .011 * gb * (1 - gb) * 2 * k + 1e-5)
        cam((lerp(1.0, -.45, ease(u)), lerp(-2.2, -1.7, u), lerp(1.55, 1.38, u)), (0, .9, lerp(1.30, 1.36, u)), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def snowman(par, loc=(0, 0, 0)):
    """The other lift boy: three hailstones, a pillbox hat, a moustache of icicles."""
    E = K.empty("sno", loc, par)
    I.stone((0, 0, .34), .34, 1, E, I.FROST(), .08, 5)
    I.stone((0, 0, .84), .25, 2, E, I.FROST(), .08, 5)
    H = K.empty("snh", (0, 0, 1.22), E)
    I.stone((0, 0, 0), .20, 3, H, I.FROST(), .06, 5)
    EY = Q.eyes(H, .048, .072, -.165, .045)
    for s in (-1, 1):
        for i in range(3):
            K.prim("cone", "ic", I.ICE(), H, loc=(s * (.025 + .034 * i), -.19, -.055 - .008 * i), rot=(PI - .2, s * .25 * i, 0), radius1=.018, depth=.10 - .02 * i, vertices=14)
        K.tube("ic", [(s * .22, 0, .92), (s * .36, -.08, .78), (s * .34, -.24, .92)], .028, I.ICE(), E, [1, 1, .6])
    p = I.pillbox(H, .62)
    p.location = (.03, 0, .165)
    for i in range(3):
        K.prim("uv_sphere", "ic", I.GOLD(), E, loc=(0, -.255 + .012 * abs(i - 1), .74 + .10 * i), radius=.022, segments=18, ring_count=12)
    return E, H, EY


def s_other(S, T):
    """Another lift! But it goes down! Beside our cage a second one, of ice, comes down out of the dark; in it a solemn snow lift boy with icicles for a moustache; he and Burghi look at each other, turn their heads as they pass; he lifts his hat."""
    A.air("volt", 1.4)
    SH = I.Shaft("storm", r=7., seed=145, front=-9, n=120, span=20, k2="ice")
    L1 = I.Lift(loc=(-1.05, .3, 0), lamp=70)
    b = I.burghi()
    # the ice cage
    E = K.empty("ice", (1.50, .6, 0))
    m = I.ICE()
    K.prim("cylinder", "ig", m, E, loc=(0, 0, -.04), radius=1.05, depth=.08, vertices=70)
    V.lathe("ig", [(1.06, 2.26), (1.10, 2.28), (1.10, 2.40), (1.03, 2.40)], m, E, n=70)
    for i in range(19):
        a = -PI / 2 + .95 + (2 * PI - 1.9) * i / 18
        K.tube("ig", [(1.05 * math.cos(a), 1.05 * math.sin(a), 0), (1.05 * math.cos(a), 1.05 * math.sin(a), 2.3)], .022, m, E)
        K.prim("cone", "ig", m, E, loc=(1.05 * math.cos(a), 1.05 * math.sin(a), -.22), rot=(PI, 0, 0), radius1=.05, depth=.30 + .12 * (i % 3), vertices=14)
    for i in range(8):
        a = PI / 4 * i
        K.tube("ig", [(1.05 * math.cos(a), 1.05 * math.sin(a), 2.38), (.7 * math.cos(a), .7 * math.sin(a), 2.72), (0, 0, 2.9)], .020, m, E)
    K.light("POINT", (0, -.3, 2.1), 46, (.55, 1, .80), .15, None, E)
    SM_, SH_, EY = snowman(E, (-.05, -.35, .0))
    I.key(1.2, (0, 0, 1.3))
    RN = I.snowdots(500, ((-3.4, 3.4), (-1, 3.4), (-1, 3.8)), 4, (.006, .016))

    def anim(t, lt, u):
        SH.set(lt * .5)
        RN(lt, -3.2, .1)
        zz = lerp(3.4, -2.8, u ** .9)
        E.location.z = zz
        d = max(-1, min(1, zz * .6))
        s = math.sin(lt * 5)
        L1.E.location.z = .03 * math.sin(lt * 2)
        bu(T, t, lt, b, -.72, -.32, .85, z=.03 * math.sin(lt * 2), look=(.8, .9 * d), wide=1., brow=.3, nod=-.22 * d, tilt=.06 * s, arms=(1.0, 1.9 + .3 * s), blink=lt - 1.2)
        SH_.rotation_euler = (.25 * d, 0, -.75)
        SH_.location.z = 1.22 + .05 * seg(u, .42, .47) * (1 - seg(u, .55, .6))
        for e_, p in EY:
            e_.scale.z = .1 if .5 < u < .53 else 1
        cam((lerp(-.6, .8, ease(u)), lerp(-3.7, -3.2, u), lerp(1.5, 1.2, u)), (.22, 0, lerp(1.45, 1.15, u)), 22, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_cuts(S, T):
    """And when it gets to the ground it cuts the way of the warm air. A model on the earth: a warm amber stream runs from all sides over the ground into the foot of the little tower; a cold green tongue comes down, spreads over the ground like spilt milk, pushes the amber out; the stream above thins and ends. Ziad follows with his hand."""
    A.air("cellar", 1.15)
    gm = mat("t_gn2", (.12, .15, .035), .95, bump=.8, bscale=9, col2=(.26, .17, .05), cscale=1.)
    h = A.ground((70, 60), 20, .10, 5, gm, 170)
    z = I.ziad((-1.02, 1.05, h(-1.02, 1.05)), .35)
    TW = [I.puff((.45 + .42 * math.cos(i * 2.4) * (1 - .3 * i / 26), 1.25 + .30 * math.sin(i * 2.4), 1.12 + .95 * i / 26), .20 + .03 * (i % 3), "dark" if i < 9 else "storm", None, i) for i in range(26)]
    I.bank([(-7, 22, 2.8, 1.8), (6, 24, 3.4, 2.2)], "steam", 3)
    n = 1500
    q = np.random.default_rng(3).random((n, 5))
    WM = W.Dots(n, (1, .17, .004), .75, "wm")
    CD = W.Dots(1500, (.18, .80, .55), .45, "cdd")
    qc = np.random.default_rng(4).random((1500, 5))
    I.key(1.3, (0, 1., 1.2))

    def anim(t, lt, u):
        c = ease(seg(u, .22, .85))
        g = (q[:, 0] + lt * .45) % 1
        a = q[:, 1] * 6.283
        inn = np.clip(g / .55, 0, 1)
        up = np.clip((g - .55) / .45, 0, 1)
        r = 2.4 * (1 - inn) ** 1.3 + .10 + .10 * q[:, 2]
        x, y = .45 + r * np.cos(a), 1.1 + .7 * r * np.sin(a)
        zz = .06 + .08 * q[:, 3] + 1.1 * up
        R_ = 2.7 * c
        near = np.hypot((x - .45), (y - 1.1) / .7)
        live_ = np.where(up > 0, 1 - seg(u, .40, .62), np.clip((near - R_) * 4, 0, 1))
        WM.set(np.column_stack([x, y, zz]), (.010 + .010 * q[:, 4]) * live_ * np.minimum(1, g * 6) + 1e-5)
        gc = (qc[:, 0] + lt * .5) % 1
        dn = np.clip(gc / .4, 0, 1)
        sp = np.clip((gc - .4) / .6, 0, 1)
        ac = qc[:, 1] * 6.283
        rc = .16 * qc[:, 2] + R_ * sp ** .7
        xc, yc = .45 + rc * np.cos(ac), 1.1 + .7 * rc * np.sin(ac)
        front = 1.15 - 1.15 * dn ** 1.4 + .05 + .16 * qc[:, 3] * (1 - sp) + .05 * qc[:, 3]
        CD.set(np.column_stack([xc, yc, front]), (.011 + .011 * qc[:, 4]) * min(1, c * 5) * (1 - .6 * sp) + 1e-5)
        for i, o in enumerate(TW):
            o.location.z = 1.12 + .95 * i / 26 + .012 * math.sin(lt * 2 + i)
        s = math.sin(lt * 2.2)
        k = ease(seg(u, .20, .40))
        zi(T, t, z, (lerp(.42, .52, k), -.32, lerp(1.45, .95, k) + .03 * s, lerp(-1.3, -.6, k), .3), (-.34, -.22, 1.05 - .02 * s, -1., .3), ease(seg(u, .02, .12)), yaw=.45 - .30 * seg(u, .8, .9), pitch=lerp(.0, .22, k) - .15 * seg(u, .8, .9), brows=.5, blink=lt - 1.5)
        cam((lerp(1.0, -.35, ease(u)), lerp(-2.1, -1.8, u), lerp(1.55, 1.30, u)), (-.12, 1.0, lerp(1.10, 1.00, u)), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_groan(S, T):
    """The motor groans, slower, slower; the lamps go out; silence. High in the shaft a huge brass wheel with a rope over it; it turns heavily, jerks, turns back a hand's breadth, stands; row by row the small lamps on the walls die."""
    A.air("volt", .8)
    I.Shaft("dark", r=5.2, seed=147, front=-9, n=100, span=16, k2="storm")
    E = K.empty("wh", (0, 1.4, 1.75))
    g = I.GOLD()
    K.prim("torus", "wl", g, E, rot=(PI / 2, 0, 0), major_radius=1.05, minor_radius=.10, major_segments=110)
    K.prim("torus", "wl", I.RED(), E, rot=(PI / 2, 0, 0), major_radius=.90, minor_radius=.03, major_segments=110)
    for i in range(6):
        a = i * PI / 3
        K.tube("wl", [(.12 * math.cos(a), 0, .12 * math.sin(a)), (.55 * math.cos(a + .12), 0, .55 * math.sin(a + .12)), (.98 * math.cos(a), 0, .98 * math.sin(a))], .050, g, E, [1.2, .8, 1.])
    K.prim("cylinder", "wl", I.RED(), E, rot=(PI / 2, 0, 0), radius=.20, depth=.24, vertices=60, bevel=.03)
    for s in (-1, 1):
        K.tube("rp", [(s * 1.13, 1.4, 1.75), (s * 1.13, 1.4, 0), (s * 1.13, 1.4, -3)], .030, A.LEATH(), None)
    LB = []
    for j in range(5):
        for s in (-1, 1):
            m = K.pbr("lb%d%d" % (j, s), (.9, .55, .22), .4, emit=(1, .42, .06), es=2.)
            p = (s * 1.95, 1.7, -.2 + .85 * j)
            K.prim("uv_sphere", "lb", m, None, loc=p, scale=(.085, .085, .11), segments=26, ring_count=16)
            K.prim("cylinder", "lb", g, None, loc=(p[0], p[1], p[2] - .13), radius=.05, depth=.07, vertices=24)
            LB.append((m, K.light("POINT", (p[0] * .92, p[1] - .2, p[2]), 0, (1, .62, .26), .1), j))
    DS = W.Dots(160, (.60, .52, .34), .15, "du")
    q = np.random.default_rng(3).random((160, 4))

    def anim(t, lt, u):
        a = 7.0 * (1 - (1 - min(1, u / .62)) ** 2.4) - .16 * ease(seg(u, .62, .72)) + .05 * math.exp(-max(0, u - .72) * 12) * math.sin(max(0, u - .72) * 50)
        E.rotation_euler.y = a + .02 * math.sin(lt * 27) * (u < .6) * u
        for m, l, j in LB:
            off = .30 + .12 * (4 - j)
            on = 1. if u < off - .05 else (.5 + .5 * math.sin(lt * 60)) if u < off else 0
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 2.0 * on + .03
            l.data.energy = 26 * on
        g_ = (q[:, 0] + lt * .15) % 1
        DS.set(np.column_stack([-1.8 + 3.6 * q[:, 1], .4 + 1.6 * q[:, 2], 3.4 - 3.4 * g_]), .004 + .005 * q[:, 3])
        cam((lerp(-1.3, .4, ease(u)), lerp(-3.4, -2.4, u), lerp(.6, 1.35, u)), (0, 1.4, lerp(1.45, 1.70, u)), 21, roll=lerp(-.12, .06, u))
        return {}
    return anim


def s_silent(S, T):
    """Ziad... the lift has gone silent. Darkness; two big eyes open in it, look left, look right; a claw strikes a match: Burghi's face, very near, the matchlight trembles; behind him a second pair of eyes: Ziad."""
    A.air("volt", .22)
    I.floor("dark", 148, flat=2.6)
    I.bank([(-3, 4.2, 1.2, 1.7), (3, 4.4, 1.2, 1.7), (0, 5.4, 2., 2.)], "dark", 3)
    b = I.burghi()
    z = I.ziad((.62, 1.25, 0), -.28)
    MT = A.match(None, (0, 0, 0), .20)
    fl = K.prim("uv_sphere", "fl", K.pbr("t_mf", (1, .30, .02), .5, emit=(1, .30, .02), es=2.2), None, scale=(1, 1, 1), radius=1., segments=20, ring_count=14)
    l = K.light("POINT", (0, 0, 0), 0, (1, .56, .20), .05)
    R1 = K.light("AREA", (1.8, 2.2, 2.6), 26, (.35, 1, .75), 1., (0, .6, 1.2))
    R1.visible_glossy = False
    F1 = K.light("AREA", (-.6, -2.0, 2.0), 7, (.45, 1, .80), 1.4, (0, .5, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 2.2)
        on = ease(seg(u, .36, .42))
        bu(T, t, lt, b, -.18, .42, .12, z=.03, look=((-.8 if u < .14 else .8 if u < .28 else .0) , .0), wide=1.15, brow=-.7, tilt=.06 * s, arms=(1.0, 1.75), blink=lt - .25)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        MT.location = h + Vector((0, -.05, .0))
        MT.rotation_euler = (0, .2, 0)
        tp = MT.matrix_basis @ Vector((0, 0, .21))
        k = on * (1 + .12 * math.sin(lt * 17) + .08 * math.sin(lt * 29))
        fl.location, fl.scale = tp + Vector((0, 0, .02)), (.018 * k + 1e-5, .018 * k + 1e-5, .045 * k + 1e-5)
        l.location, l.data.energy = tp + Vector((-.02, -.06, .05)), 9.5 * k
        zi(T, t, z, (.34, -.26, 1.16 + .01 * s, -.8, .4), (-.30, -.26, 1.18 - .01 * s, -.8, .4), ease(seg(u, .3, .5)), yaw=-.25 + .5 * seg(u, .7, .8), pitch=-.05, brows=.7, blink=lt - 2.0)
        cam((lerp(.6, -.15, ease(u)), lerp(-1.5, -1.05, u), lerp(1.25, 1.30, u)), (.06, .5, lerp(1.20, 1.26, u)), 24, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_candle(S, T):
    """The shop switched itself off... with its own rain! Ziad holds a brass candlestick with a cloud over the candle, as small as a cake; it rains out of it; the first drop hits the wick: psst; smoke; the small cloud melts away too."""
    store(9, "volt", .9, "dark")
    z = I.ziad((-.10, 1.0, 0), .10)
    HL = K.empty("hl", (0, 0, 0))
    V.lathe("cs", [(0, 0), (.12, 0), (.13, .02), (.10, .03), (.03, .04), (.028, .07), (0, .07)], I.GOLD(), HL, n=50)
    K.prim("torus", "cs", I.GOLD(), HL, loc=(.15, 0, .035), rot=(PI / 2, 0, 0), major_radius=.035, minor_radius=.009, major_segments=30)
    cn = V.candle((0, 0, .06), .17, HL, 16)
    CL = K.empty("cl", (0, 0, 0))
    for i, (p, r) in enumerate((((0, 0, 0), .115), ((-.11, 0, -.02), .085), ((.11, 0, -.02), .09), ((-.04, .02, .06), .08), ((.05, .01, .055), .075))):
        I.puff(p, r, "storm", CL, i)
    DR = W.Dots(60, (.30, .90, .62), .6, "dr")
    q = np.random.default_rng(3).random((60, 4))
    SM = W.Dots(300, (.50, .56, .42), .2, "smk")
    qs = np.random.default_rng(4).random((300, 4))
    I.key(1.05, (0, .9, 1.4))
    l = K.light("AREA", (.8, -1.2, 2.2), 24, (1, .74, .40), .8, (.1, .8, 1.3))
    l.visible_glossy = False

    def anim(t, lt, u):
        s = math.sin(lt * 2.0)
        p = Vector((.16, .42, 1.02 + .01 * s))
        HL.location = p
        CL.location = p + Vector((0, 0, .50 + .012 * math.sin(lt * 3)))
        m = 1 - ease(seg(u, .72, .95))
        CL.scale = (m + 1e-4,) * 3
        out = u > .50
        V.flick(cn, t, 0. if out else 1. - .5 * seg(u, .40, .5) * (.5 + .5 * math.sin(lt * 33)))
        g = (q[:, 0] + lt * 1.5) % 1
        w = seg(u, .22, .45) * m
        DR.set(np.column_stack([p.x + (q[:, 1] - .5) * .26, p.y + (q[:, 2] - .5) * .16, p.z + .44 - .40 * g]), .0085 * (q[:, 3] < w) + 1e-5)
        gs = (qs[:, 0] + lt * .5) % 1
        SM.set(np.column_stack([p.x + .05 * np.sin(gs * 8 + lt * 2) * gs + (qs[:, 1] - .5) * .10 * gs, p.y + (qs[:, 2] - .5) * .10 * gs, p.z + .25 + .50 * gs]), .010 * gs * (1 - gs) * 2 * (seg(u, .50, .53) * (1 - seg(u, .85, .98))) + 1e-5)
        zi(T, t, z, A.grip(z, p + Vector((.10, .02, .02)), -.6, .9), A.grip(z, p + Vector((-.12, .02, .02)), -.6, .9), ease(seg(u, .0, .10)), yaw=.15 * (1 - seg(u, .55, .65)), pitch=lerp(.20, .02, seg(u, .55, .65)), brows=lerp(.2, .8, seg(u, .5, .55)), blink=lt - 1.1)
        cam((lerp(-.9, .30, ease(u)), lerp(-1.55, -1.2, u), lerp(1.55, 1.42, u)), (.04, .75, lerp(1.28, 1.34, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_boss(S, T):
    """This is the most stupid boss I have known! A great gold frame: the portrait of the boss: a proud cloud with top hat, moustache and monocle; Burghi pokes it in the nose, it sneezes a small rain on him."""
    store(10, "cellar", 1.1, "storm")
    b = I.burghi()
    F = K.empty("fr", (.55, 1.15, 1.32))
    F.rotation_euler.z = -.16
    K.prim("cube", "fr", mat("t_cv", (.16, .10, .035), .8, col2=(.05, .10, .06), cscale=2.), F, loc=(0, .05, 0), scale=(.68, .02, .78), size=2)
    for w in (-1, 1):
        K.prim("cube", "fr", I.GOLD(), F, loc=(w * .72, 0, 0), scale=(.07, .07, .88), size=2, bevel=.03)
        K.prim("cube", "fr", I.GOLD(), F, loc=(0, 0, w * .82), scale=(.78, .07, .07), size=2, bevel=.03)
        for v in (-1, 1):
            K.prim("uv_sphere", "fr", I.GOLD(), F, loc=(w * .72, -.05, v * .82), radius=.10, segments=30, ring_count=18)
    CL = K.empty("cl", (0, -.10, -.12), F)
    for i, (p, r) in enumerate((((0, 0, 0), .32), ((-.28, .05, -.14), .24), ((.28, .05, -.14), .25), ((-.18, .05, .16), .20), ((.18, .05, .16), .20), ((0, .06, -.32), .30))):
        I.puff(p, r, "storm", CL, i)
    EY = Q.eyes(CL, .068, .11, -.385, .09)
    K.prim("torus", "bo", I.GOLD(), CL, loc=(.11, -.445, .09), rot=(PI / 2, 0, 0), major_radius=.088, minor_radius=.010, major_segments=40)
    K.tube("bo", [(.195, -.44, .06), (.25, -.42, -.10), (.24, -.38, -.28)], .005, I.GOLD(), CL)
    MU = [K.tube("bo", [(0, -.43, -.05), (s * .10, -.45, -.09), (s * .21, -.42, -.05), (s * .26, -.40, .02)], .030, A.INK(), CL, [1.1, 1.2, .7, .15]) for s in (-1, 1)]
    NS = I.stone((0, -.43, .01), .055, 3, CL, I.cmat("ice"), .1, 4)
    V.lathe("bo", [(.0, .0), (.24, .0), (.245, .015), (.15, .025), (.14, .26), (.15, .27), (0, .28)], A.INK(), CL, n=50).location = (0, -.05, .30)
    V.lathe("bo", [(.147, .035), (.150, .04), (.146, .085), (.142, .085)], I.RED(), CL, n=50).location = (0, -.05, .30)
    RN = W.Dots(260, (.30, .86, .62), .4, "rn")
    q = np.random.default_rng(3).random((260, 4))
    I.key(1.3, (.1, .7, 1.3))

    def anim(t, lt, u):
        s = math.sin(lt * 7)
        pk = math.exp(-((u - .42) / .035) ** 2)
        sn = seg(u, .56, .60) * math.exp(-max(0, u - .60) * 6)
        bu(T, t, lt, b, -.52 + .10 * pk, .50, .55 - .5 * seg(u, .72, .8), z=.03, look=(lerp(.8, .1, seg(u, .72, .8)), .3), wide=.7 + .5 * sn, brow=-.9, nod=-.05, tilt=.08 * s * (u < .55), arms=(1.0, 1.75 + .15 * s * (u < .38) + .1 * pk), blink=lt - 1.0 if u < .5 else lt - .58 * lt / max(u, .01))
        CL.scale = (1 + .10 * sn - .04 * seg(u, .48, .56) * (u < .56), 1 + .35 * sn, 1 - .06 * sn)
        NS.scale = (1, 1 - .5 * pk, 1)
        for e_, p in EY:
            e_.scale.z = .15 if .50 < u < .63 else 1
            p.location.x = -.02
        for w, o in zip((-1, 1), MU):
            o.rotation_euler = (0, -w * .35 * sn, 0)
        g = seg(u, .565, .80)
        c = F.matrix_world @ Vector((0, -.5, -.12))
        RN.set(np.column_stack([c.x - 1.3 * g * q[:, 0], c.y - .7 * g * (.3 + q[:, 1]), c.z + .5 * g * (q[:, 2] - .3) - 1.6 * g * g]), .013 * q[:, 3] * (0 < g < 1) + 1e-5)
        cam((lerp(-1.0, .40, ease(u)), lerp(-2.0, -1.65, u), lerp(1.20, 1.38, u)), (.10, .8, lerp(1.22, 1.28, u)), 22, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_down(S, T):
    """Hold on tight. We are going down! The cage drops: carpet away from the feet, both float up to the roof, Ziad clings to a bar, Burghi's hat stays in the air; the camera falls with them; grey walls rush up, a green ground comes near."""
    A.air("cell", 1.25)
    SH = I.Shaft("storm", r=5.4, seed=151, front=-9, n=110, span=18, k2="dark")
    L_ = I.Lift(lamp=20)
    b = I.burghi()
    z = I.ziad((.42, .15, 0), -.15)
    RN = I.snowdots(700, ((-3, 3), (-2, 3.4), (-1, 3.8)), 4, (.006, .015), (.50, .86, .62))
    I.key(1.25, (0, 0, 1.4))

    def anim(t, lt, u):
        k = ease(seg(u, .30, .48))
        SH.set(-10 * k * max(0, lt - .8))
        RN(lt, lerp(-2.5, 5.0, k), .2)
        fl = k * (.42 + .06 * math.sin(lt * 5))
        s = math.sin(lt * 6)
        L_.dial(lerp(.95, .1, seg(u, .3, 1)) + .02 * s)
        L_.E.location = (.02 * s * k, 0, .02 * math.sin(lt * 31) * k)
        L_.E.rotation_euler.y = .05 * math.sin(lt * 4) * k
        z.location.z = fl
        z.rotation_euler = (-.25 * k, 0, -.15)
        zi(T, t, z, A.grip(z, (.98, -.42, 1.35), -1.4, .9), (lerp(-.36, -.52, k), -.22, lerp(1.12, 1.62, k) + .04 * s * k, -1.2, .3), ease(seg(u, .02, .12)), yaw=lerp(-.35, .05, seg(u, .3, .4)), pitch=.0, brows=.4 + .5 * k, blink=lt - .9)
        bu(T, t, lt, b, -.46, -.25, .25, z=.03 + 1.05 * fl, look=(.5 * s, lerp(.2, -.8, k)), wide=.6 + .6 * k, brow=-.5, tilt=.2 * math.sin(lt * 3) * k, arms=(lerp(1.0, 2.7, k), lerp(1.0, 2.6, k)), blink=lt - 1.6)
        bpy.data.objects["phat"].location.z = .405 + .28 * k + .04 * s * k
        cam((lerp(-1.5, .5, ease(u)), lerp(-3.8, -3.3, u), lerp(1.2, 2.2, k)), (.02 * s * k, 0, lerp(1.30, 1.42, u)), 22, roll=lerp(-.05, .16, k))
        return {}
    return anim
