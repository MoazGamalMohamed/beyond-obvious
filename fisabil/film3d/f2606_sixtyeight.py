"""FILM 26, scene 6: sixty-eight detectives from fifteen countries. One thread from every needle; all of them pull tight on one empty coast."""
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
    import neigh as G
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
SOURCES = [(1, 1, "UCL"), (3, 3, "Quanta Magazine"), (7, 7, "Science")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_two)), dict(t0=w(1) - .3, f=live(s_crowd)), dict(t0=w(2) - .3, f=live(s_cups)), dict(t0=w(3) - .3, f=live(s_chat)), dict(t0=w(4) - .3, f=live(s_cat)), dict(t0=w(5) - .3, f=live(s_needle)),
            dict(t0=g(5, .55), f=live(s_threads)), dict(t0=w(6) - .25, f=live(s_meet)), dict(t0=w(7) - .3, f=live(s_east)), dict(t0=w(8) - .3, f=live(s_who))]


def s_two(S, T):
    """There are only two of us, Ziad. A round table with seventy empty chairs; at the very end two small figures and a lamp. The camera glides over the empty chairs to them."""
    A.air("night26", 1., (0, 3, .8))
    O.parquet(-4, 9, 8)
    G.paper_((.105, .125, .042), 8.5, 24, 5.4, 1, 1)
    K.prim("cylinder", "tb", O.WOOD(1), None, loc=(0, 3.2, .72), radius=2.6, depth=.07, vertices=140, bevel=.02)
    K.prim("cylinder", "tb", O.EMER(), None, loc=(0, 3.2, .76), radius=2.25, depth=.012, vertices=140)
    CH = [G.SAFF(), G.RUST(), G.OLIV()]
    for r, n in ((3.05, 30), (3.75, 40)):
        for i in range(n):
            a = 2 * PI * i / n + (r > 3.5) * .08
            if r < 3.5 and abs(a - PI / 2) < .22:
                continue
            e = K.empty("chr", (r * math.sin(a), 3.2 + r * math.cos(a), .0 if r < 3.5 else .0))
            e.rotation_euler.z = -a
            K.prim("cube", "ch", CH[i % 3], e, loc=(0, 0, .44), scale=(.18, .17, .04), size=2, bevel=.02)
            K.prim("cube", "ch", CH[i % 3], e, loc=(0, .17, .78), scale=(.17, .025, .24), size=2, bevel=.02)
            for x in (-1, 1):
                for y in (-1, 1):
                    K.tube("ch", [(x * .15, y * .14, 0), (x * .15, y * .14, .42)], .014, O.WOOD(1), e)
    O.lamp((0, 4.6, 2.5), 1.3, 170)
    O.key(.9, (0, 3, .8))
    z, b = G.ziad(), G.burghi()

    def anim(t, lt, u):
        z.location, z.rotation_euler = (-.42, 6.25, .10), (0, 0, .1)
        zi(T, t, z, (.20, -.42, 1.05, -.1, .8), (-.20, -.42, 1.05, -.1, .8), 1, yaw=.35, pitch=.12, brows=.3, blink=lt - 1.6)
        bu(T, t, lt, b, .42, 6.15, -.1, z=.22, look=(.5 * math.sin(1.5 * lt), -.1), wide=.3, brow=-.7, yaw=.4 * math.sin(1.5 * lt), tilt=.05, arms=(1.3, 1.3 + .8 * seg(u, .6, .75)), blink=lt - 1.1)
        cam((lerp(-2.1, -.10, ease(u)), lerp(-1.3, 3.25, ease(u)), lerp(2.15, 1.50, u)), (lerp(.2, .0, u), 6.1, lerp(.75, 1.12, u)), 20, roll=lerp(-.08, .02, u))
        return {}
    return anim


def s_crowd(S, T):
    """It has arrived! The door bursts open and a flood of scholars runs in, with suitcases, needles, globes under the arm; more and more."""
    f = G.flat((.105, .125, .042), 1, 4.6, 24, 1.15, 3, pipe=6, lamps=((-1.8, 1.9, 2.9), (1.6, 1.4, 2.9)), tgt=(0, 1.6, 1.))
    D = G.Door((.2, 4.4, 0), (.012, .165, .085), 1.25)
    D.set(1., 0, 0, 0)
    q = random.Random(3)
    F_ = []
    for i in range(16):
        F_.append((G.folk(i, s=q.uniform(.88, 1.06)), i, q.uniform(-1, 1), q.uniform(0, 6)))
    CS = []
    for i in range(6):
        c = O.case(.30, G.CLOTH[i])
        CS.append(c)
    b = G.burghi()

    def anim(t, lt, u):
        f(t, 1.5)
        for F, i, p, h in F_:
            k = (i * .30 - 1.6 + 3.1 * u * 1.15)
            y = 4.3 - 1.25 * k
            s = (-1) ** i
            x = .2 + s * (.55 + .18 * (i % 5)) * max(0, k) ** .8 * 1.05
            F.R.location = (x, max(-.9, y), .06 * abs(math.sin(8 * t + h)))
            F.R.rotation_euler.z = s * .20
            o = O.under(F.R)
            F.pose(t, (.4 * math.sin(t + h), .1), .4, .4, .3 * math.sin(1.2 * t + h), 0, .08 * math.sin(8 * t + h), .06, .5 + .5 * math.sin(9 * t + h), lt - .4 - .1 * i, (.30, -.32, .95 + .1 * math.sin(8 * t + h)) if i % 2 else None, (-.28, -.30, .80 + .1 * math.sin(8 * t)) if i % 3 == 0 else None)
        bpy.context.view_layer.update()
        for c, (F, i, p, h) in zip(CS, F_[1::2]):
            c.location = F.R.matrix_world @ Vector((.34, -.34, .62))
            c.rotation_euler = (0, .2 * math.sin(8 * t + h), F.R.rotation_euler.z)
        bu(T, t, lt, b, lerp(-1.35, -1.75, u), .35, -1.9, z=.05 + .08 * abs(math.sin(7 * lt)), look=(.2, .2), wide=1., brow=-.3, tilt=.1 * math.sin(7 * lt), arms=(2.5, 2.5), blink=9)
        cam((lerp(-.9, .3, u), lerp(-2.6, -2.2, u), lerp(1.35, 2.05, u)), (lerp(.05, .0, u), 1.9, lerp(1.05, .85, u)), 18, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_cups(S, T):
    """All of these? I do not have enough cups! He carries a tower of cups that sways to the left, to the right, higher than the picture."""
    f = G.flat((.105, .125, .042), 1, 2.6, 24, 1., 3, pipe=6, lamps=((-1.4, .9, 2.8), (1.5, .9, 2.8)))
    b = G.burghi()
    CU = []
    for i in range(17):
        e = K.empty("cup", (0, 0, 0))
        V.lathe("cu", [(0, 0), (.05, 0), (.055, .012), (.050, .02), (.085, .10), (.080, .10), (.045, .025), (0, .02)], (O.EMER, G.RUST, G.SAFF, G.IVOR)[i % 4](), e, n=46)
        K.tube("cu", [(.075, 0, .085), (.12, 0, .075), (.11, 0, .045), (.062, 0, .040)], .008, (O.EMER, G.RUST, G.SAFF, G.IVOR)[i % 4](), e)
        CU.append(e)
    K.prim("cylinder", "tr", O.BRASS(), K.empty("try", (0, 0, 0)), radius=.24, depth=.014, vertices=70, bevel=.004)
    TR = bpy.data.objects["try"]

    def anim(t, lt, u):
        f(t, .5)
        s = math.sin(2.3 * lt)
        x = .22 * s
        bu(T, t, lt, b, x, .85, .08 * s, z=.05, look=(.2 * s, .95), wide=.7, brow=-.9, nod=-.12, tilt=-.10 * s, arms=(1.55, 1.75), blink=lt - 1.0)
        bpy.context.view_layer.update()
        m = (O.claw(-1) + O.claw(1)) / 2 + Vector((.20, -.12, .05))
        TR.location, TR.rotation_euler = m, (0, .10 * s, 0)
        p, a = Vector(m) + Vector((0, 0, .008)), .10 * s
        for i, e in enumerate(CU):
            a = .10 * s + .030 * i * math.sin(2.3 * lt - .16 * i) * .55
            e.location, e.rotation_euler = p, (0, a, 1.3 * i)
            p = p + Vector((math.sin(a), 0, math.cos(a))) * .068
        cam((lerp(.75, -.35, u), lerp(-1.35, -1.65, u), lerp(.62, .85, u)), (lerp(.05, .02, u), .7, lerp(1.20, 1.50, u)), 19, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_chat(S, T):
    """They talked day and night in one single chat room. A house wall of round windows, a head in each; the light goes from evening gold to night to morning, and speech bubbles with drawings fly from window to window."""
    A.air("night26", 1., (0, 2, 1.6))
    K.prim("cube", "hw", mat("n_tw1", (.19, .17, .065), .9, bump=.9, bscale=8), None, loc=(0, 2.4, 1.6), scale=(9, .1, 5), size=2)
    F_ = []
    for j in range(3):
        for i in range(5):
            x, z_ = -2.2 + 1.1 * i, .55 + 1.05 * j
            K.prim("cylinder", "wi", K.pbr("n_wn%d" % ((i + j) % 3), ((.55, .27, .05), (.10, .17, .055), (.50, .21, .02))[(i + j) % 3], .6, emit=((1, .50, .10), (.30, .46, .12), (1, .42, .02))[(i + j) % 3], es=.16), None, loc=(x, 2.28, z_), rot=(PI / 2, 0, 0), radius=.42, depth=.05, vertices=70)
            K.prim("torus", "wi", (O.WOOD(1), O.BRASS())[(i + j) % 2], None, loc=(x, 2.24, z_), rot=(PI / 2, 0, 0), major_radius=.44, minor_radius=.045, major_segments=70)
            F = G.folk(i + 5 * j, (x, 2.12, z_ - 1.05), .12 * (2 - i), .82)
            F_.append((F, i + 5 * j))
            for o in O.under(F.R):
                if o.type == "MESH" and o.material_slots and o.material_slots[0].material.name[:3] in ("fpa", "fkl"):
                    o.hide_render = True
            K.prim("cube", "wi", (G.RUST(), O.EMER())[(i + j) % 2], None, loc=(x, 2.02, z_ - .47), scale=(.42, .16, .10), size=2, bevel=.012)
            for k in range(12):
                K.tube("wi", [(x - .36 + .065 * k, 1.98, z_ - .38), (x - .37 + .068 * k, 1.90, z_ - .26 - .05 * (k % 2))], .014, G.OLIV(), None, [1, .3])
                if k % 3 == 1:
                    K.prim("ico_sphere", "wi", G.SAFF(), None, loc=(x - .37 + .068 * k, 1.90, z_ - .27), radius=.028, subdivisions=3)
    BB = []
    for k in range(9):
        e = K.empty("bbl", (0, 0, 0))
        m = (G.IVOR(), G.SAFF())[k % 2]
        K.prim("cylinder", "bb", m, e, rot=(PI / 2, 0, 0), scale=(1.25, .9, 1), radius=.15, depth=.03, vertices=60, bevel=.008)
        K.prim("cone", "bb", m, e, loc=(-.08, 0, -.15), rot=(0, -2.6, 0), scale=(1, .2, 1), radius1=.05, radius2=.004, depth=.12, vertices=20)
        s_ = G.sign(e, ("quake", "volcano", "ice", "peak")[k % 4])
        s_.location, s_.scale = (0, -.022, 0), (.75,) * 3
        BB.append((e, k))
    LA = K.light("AREA", (-3, -2.5, 3), 200, (1, .74, .4), 1.6, (0, 2, 1.5))
    LA.visible_glossy = False
    q = random.Random(2)
    PT = [(q.randrange(15), q.randrange(15)) for _ in range(40)]

    def at(i):
        return Vector((-2.2 + 1.1 * (i % 5), 1.72, .75 + 1.05 * (i // 5)))

    def anim(t, lt, u):
        d = .5 + .5 * math.cos(2 * PI * 2 * u)                           # two days pass
        LA.data.energy = 40 + 260 * d
        LA.location.x = -3.5 + 7 * ((2 * u) % 1)
        for F, i in F_:
            F.pose(t, (.6 * math.sin(1.1 * t + i), .3 * math.sin(1.7 * t + 2 * i)), .2, .3 * math.sin(t + i), .35 * math.sin(.9 * t + 2 * i), 0, .06 * math.sin(2 * t + i), 0, max(0, math.sin(7 * t + 2 * i)) * (math.sin(1.3 * t + i) > 0), (t * .4 + i * .37) % 2.5)
        for e, k in BB:
            f = 1.1 * lt + k * .37
            a, c = PT[(int(f) * 3 + k) % 40]
            g_ = f % 1
            if a == c:
                c = (c + 7) % 15
            p = at(a).lerp(at(c), ease(g_))
            e.location = p + Vector((0, -.45 * math.sin(PI * g_), .28 * math.sin(PI * g_)))
            e.scale = (max(.001, math.sin(PI * g_) ** .4),) * 3
            e.rotation_euler.y = .12 * math.sin(5 * t + k)
        cam((lerp(-1.3, .9, u), lerp(-1.6, -1.1, u), lerp(1.1, 2.0, u)), (lerp(-.35, .3, u), 2.2, 1.62), 20, roll=lerp(-.09, .06, u))
        return {}
    return anim


def cat(par=None, s=1.):
    """A stout saffron cat with a soup bowl for a hat. Returns (E, head, tail f(t))."""
    E = K.empty("cat", (0, 0, 0), par)
    E.scale = (s,) * 3
    m, d = K.pbr("n_cat", (.80, .36, .055), .85, bump=.8, bscale=50, sss=.08), mat("n_cat2", (.42, .14, .022), .85, bump=.8, bscale=50)
    K.prim("ico_sphere", "ca", m, E, loc=(0, 0, .26), scale=(.24, .20, .27), subdivisions=5)
    K.prim("ico_sphere", "ca", G.IVOR(), E, loc=(0, -.11, .22), scale=(.15, .11, .19), subdivisions=4)
    H = K.empty("cah", (0, -.05, .58), E)
    K.prim("ico_sphere", "ca", m, H, scale=(.20, .165, .155), subdivisions=5)
    for x in (-1, 1):
        K.prim("cone", "ca", m, H, loc=(x * .125, .0, .15), rot=(0, x * .35, 0), radius1=.065, radius2=.004, depth=.14, vertices=20)
        K.prim("ico_sphere", "ca", G.IVOR(), H, loc=(x * .035, -.150, -.045), scale=(.050, .035, .036), subdivisions=4)
        K.prim("ico_sphere", "ca", m, E, loc=(x * .10, -.17, .045), scale=(.06, .09, .045), subdivisions=4)
        for k in (-1, 0, 1):
            K.tube("ca", [(x * .06, -.17, -.045 + .012 * k), (x * .24, -.19, -.035 + .035 * k)], .0028, G.INK(), H)
        for z in (.10, .18, .26):
            K.tube("ca", [(x * .235, -.02, z + .05), (x * .20, -.10, z + .03)], .014, d, E, [.4, 1])
    K.prim("uv_sphere", "ca", G.RUST(), H, loc=(0, -.182, -.022), scale=(.020, .014, .014), segments=16, ring_count=10)
    for x in (-.05, 0, .05):
        K.tube("ca", [(x, -.115, .115), (x, -.06, .150)], .011, d, H, [.4, 1])
    ey = G.Z5.eyes(H, .042, .070, -.130, .035)
    TL = K.empty("cat_t", (.14, .12, .10), E)
    K.tube("ca", [(0, 0, 0), (.18, .02, .02), (.26, .0, .16), (.20, -.02, .30)], .035, m, TL, [1.1, 1, 1, .8])
    return E, H, TL, ey


def s_cat(S, T):
    """And who sent the picture of the cat? In the lit window hangs a photo as big as a door: a stout cat with a soup bowl on its head; it blinks. Burghi hides his camera."""
    f = G.flat((.105, .125, .042), 1, 2.6, 24, 1., 3, pipe=6, lamps=((-1.7, .9, 2.7),))
    P_ = K.empty("pho", (.42, 1.55, 1.18))
    P_.rotation_euler = (.0, .05, -.16)
    K.prim("cube", "ph", G.IVOR(), P_, scale=(.62, .02, .72), size=2, bevel=.01)
    K.prim("cube", "ph", K.pbr("n_phb", (.030, .20, .135), .6, coat=.3), P_, loc=(0, -.022, .08), scale=(.54, .004, .56), size=2)
    E, H, TL, ey = cat(P_, 1.05)
    E.location, E.scale = (0, -.08, -.44), (1.0, .45, 1.0)
    Bw, _ = G.bowl((0, .02, .235), .52, H)
    Bw.rotation_euler = (PI + .1, .12, 0)
    b = G.burghi()
    CM = K.empty("cam26", (0, 0, 0))
    K.prim("cube", "cm", G.INK(), CM, scale=(.10, .05, .065), size=2, bevel=.012)
    K.prim("cylinder", "cm", O.BRASS(), CM, loc=(0, -.065, 0), rot=(PI / 2, 0, 0), radius=.045, depth=.05, vertices=40, bevel=.006)

    def anim(t, lt, u):
        f(t, .5)
        P_.rotation_euler.y = .05 + .03 * math.sin(2.4 * lt)
        TL.rotation_euler.y = .25 * math.sin(3 * t)
        H.rotation_euler = (0, .06 * math.sin(2 * t), 0)
        G.Z5.look(ey, -.6, -.1, .042, (lt * .8) % 1.6, .1)
        k = ease(seg(u, .62, .85))
        bu(T, t, lt, b, -.58, .95, .25, z=.05, look=(lerp(.85, -.2, k), lerp(.2, .9, k)), wide=.3, brow=lerp(.3, 1, k), yaw=lerp(.35, -.15, k), tilt=.05, arms=(1.4, lerp(1.9, .3, k)), blink=lt - .8)
        bpy.context.view_layer.update()
        CM.location = O.claw(1) + Vector((-.02, lerp(-.06, .16, k), .02))
        cam((lerp(.75, -.10, u), lerp(-1.55, -1.25, u), lerp(1.0, 1.18, u)), (lerp(.12, -.03, u), 1.2, 1.12), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


STA = [(25, 60), (-105, 40), (-65, -20), (140, 37), (18, -33), (135, -25), (-150, 63), (80, 30), (0, -89), (12, 78.5), (-8, 40), (105, 52), (-22, 64), (-100, 65), (38, 5), (170, -43), (-43, -10), (45, 25), (-80, 78), (30, 68)]
SRC_ = (-27, 72.8)


def arc(a, b, f0=0., f1=1., n=40, up=.10, r=1.):
    """Great circle from a to b that rises over the ground."""
    P, Q_ = G.unit(*a), G.unit(*b)
    w_ = P.angle(Q_)
    o = []
    for i in range(n):
        f = lerp(f0, f1, i / (n - 1))
        d = (P * math.sin((1 - f) * w_) + Q_ * math.sin(f * w_)) / math.sin(w_)
        o.append(tuple(d.normalized() * r * (1.006 + up * w_ * math.sin(PI * f))))
    return o


def globe_(loc, r, n=420):
    E = G.earth(loc, r, n)
    DR = []
    for i, p in enumerate(STA):
        d = G.unit(*p)
        e = K.empty("sta", d, E)
        e.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        K.prim("cylinder", "st", O.BRASS(), e, loc=(0, 0, .008), radius=.022, depth=.016, vertices=30, bevel=.003)
        n = K.empty("stn", (0, 0, .012), e)
        K.prim("cone", "st", G.RUST(), n, loc=(0, 0, .045), radius1=.008, radius2=.001, depth=.09, vertices=12)
        K.prim("uv_sphere", "st", G.SAFF(), n, loc=(0, 0, .092), radius=.012, segments=16, ring_count=10)
        DR.append((n, i))
    return E, DR


class Threads:
    """Saffron and rust threads from every needle to the one place: set(k): k 0..1 how far each is drawn (list or number)."""

    def __init__(self, E, up=.10, th=.0042):
        self.up, self.n = up, 44
        self.O = []
        for i, p in enumerate(STA):
            o = K.tube("thr", arc(p, SRC_, 0, 1, self.n, up), th, mat(("n_th0", "n_th1")[i % 2], ((.95, .55, .04), (.80, .16, .012))[i % 2], .5, coat=.3), E)
            self.O.append((o, i))
        self.P = [np.array(arc(p, SRC_, 0, 1, self.n, up)) for p in STA]

    def set(self, k, t=0., slack=0.):
        for (o, i), P in zip(self.O, self.P):
            f = k(i) if callable(k) else k
            o.hide_render = f < .02
            if o.hide_render:
                continue
            q = np.linspace(0, max(.02, min(1, f)), self.n) * (self.n - 1)
            j = np.minimum(q.astype(int), self.n - 2)
            C_ = P[j] + (P[j + 1] - P[j]) * (q - j)[:, None]
            if slack:
                r = np.linalg.norm(C_, axis=1, keepdims=True)
                C_ = C_ / r * np.maximum(1.006, r + slack * .02 * np.sin(np.linspace(0, 3 * PI, self.n) + 9 * t + i)[:, None])
            sp = o.data.splines[0]
            if sp.type == "BEZIER":
                sp.bezier_points.foreach_set("co", C_.ravel())
                for h in sp.bezier_points:
                    h.handle_left_type = h.handle_right_type = "AUTO"
            else:
                sp.points.foreach_set("co", np.column_stack([C_, np.ones(self.n)]).ravel())
            o.data.update_tag()


def s_needle(S, T):
    """Every needle points to the place of the sound. Very near: a needle on the globe trembles, turns, and stands like a hunting dog; Ziad ties a saffron thread to it."""
    O.space()
    st = O.stars(500, 61)
    E, DR = globe_((0, 1.6, .2), 1.5, 900)
    TH = Threads(E)
    O.key(1.5, (0, .4, .6))
    G.aim(E, 25, 56, (-.15, -1, .12))

    def anim(t, lt, u):
        st(t)
        for n, i in DR:
            k = ease(seg(u, .25, .55))
            n.rotation_euler = (.5 * (1 - k) * math.sin(9 * t + i) + .85 * k, .5 * (1 - k) * math.cos(11 * t + 2 * i), 0)
        TH.set(lambda i: ease(seg(u, .50, 1.)) * .8 if i in (0, 19) else 0, t, 1.)
        cam((lerp(.75, .10, u), lerp(-.75, -.60, u), lerp(.15, .85, u)), (lerp(.05, -.10, u), .3, lerp(.55, .80, u)), 26, roll=lerp(.16, -.06, u))
        return {}
    return anim


def s_threads(S, T):
    """We stretch a thread here... and a thread there... The globe turns, thread after thread whirrs over seas and lands; Burghi runs along with the ball of wool."""
    O.space()
    st = O.stars(700, 62)
    E, DR = globe_((0, 2.6, .55), 1.75)
    TH = Threads(E)
    O.key(1.6, (0, 1, .8))
    b = G.burghi()
    b.scale = (.62,) * 3
    WB = K.prim("uv_sphere", "wb", mat("n_th0", (.95, .55, .04), .5, coat=.3), None, radius=.13, segments=40, ring_count=24)

    def anim(t, lt, u):
        st(t)
        G.aim(E, lerp(-75, 10, ease(u)), lerp(28, 52, u), (0, -1, .15))
        for n, i in DR:
            n.rotation_euler = (.85, 0, .1 * math.sin(20 * t + i))
        TH.set(lambda i: ease(seg(u, .035 * i, .035 * i + .28)), t, 1 - u)
        a = lerp(-.55, .60, u)
        R_ = 1.79
        bu(T, t, lt, b, R_ * math.sin(a), 2.35, .8 * (1 if u < 2 else 0), z=.55 + R_ * math.cos(a) - .02, look=(.5, -.3), wide=.5, brow=.4, tilt=.06 * math.sin(9 * lt), arms=(1.5, 1.9), blink=lt - 1.1)
        b.rotation_euler = (0, a, .7)
        bpy.context.view_layer.update()
        WB.location, WB.rotation_euler = O.claw(1) + Vector((.05, -.03, .06)), (6 * t, 0, 3 * t)
        cam((lerp(-1.2, .8, u), lerp(-1.9, -1.5, u), lerp(1.6, 2.25, u)), (lerp(-.15, .15, u), 2.4, lerp(1.62, 1.80, u)), 21, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_meet(S, T):
    """All the threads meet at one single point! They pull tight like the strings of a harp; the knot lights up."""
    O.space()
    st = O.stars(700, 63)
    E, DR = globe_((0, 2.0, -.55), 1.9)
    TH = Threads(E, .10, .0055)
    KN = K.prim("uv_sphere", "kn", K.pbr("n_kn", (1, .55, .06), .4, emit=(1, .48, .05), es=1.), E, loc=G.unit(*SRC_) * 1.012, radius=.020, segments=30, ring_count=18)
    LP = K.light("POINT", tuple(G.unit(*SRC_) * 1.10), 0, (1, .62, .20), .03, None, E)
    O.key(1.4, (0, .6, 1.))
    b = G.burghi()
    b.scale = (.50,) * 3
    G.aim(E, SRC_[0] - 4, 66, (-.10, -1, 1.1))

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .02, .30))
        for n, i in DR:
            n.rotation_euler = (.85, 0, 0)
        TH.set(lerp(.90, 1, k), t, 1.6 * math.exp(-4 * lt) + .15 * abs(math.sin(5 * t)))
        KN.scale = (k * (1 + .25 * math.sin(6 * t)) + .01,) * 3
        LP.data.energy = 3.5 * k
        bpy.context.view_layer.update()
        p = E.matrix_world @ (G.unit(-62, 70) * 1.0)
        bu(T, t, lt, b, p.x, p.y, .55, z=p.z - .02, look=(.6, -.6), wide=.8, brow=.3, tilt=.05 * math.sin(6 * lt), arms=(2.4 + .2 * math.sin(9 * lt), 1.9), blink=lt - .8)
        cam((lerp(1.15, .30, u), lerp(-.75, -.35, u), lerp(2.35, 1.95, u)), (lerp(.05, -.08, u), 1.05, 1.05), 23, roll=lerp(.12, -.05, u))
        return {}
    return anim


def s_east(S, T):
    """East Greenland. A place where nobody lives. The camera falls towards the white island: its true coast, ice, ragged edge; at the knot not one light, not one roof."""
    O.space()
    st = O.stars(700, 64)
    E = G.earth((0, 0, 0), 3.0, 700)
    RG = [K.prim("torus", "rg", K.pbr("n_kn", (1, .55, .06), .4, emit=(1, .48, .05), es=2.), E, major_radius=.05, minor_radius=.0035, major_segments=80) for _ in range(3)]
    d = G.unit(*SRC_)
    for o in RG:
        o.location, o.rotation_euler = d * 1.004, d.to_track_quat("Z", "Y").to_euler()
    G.aim(E, -36, 71, (0, -1, 0))
    O.key(2.0, (0, -3, 0))
    K.light("SUN", (-6, -8, 7), 1.6, (1, .84, .58), .02, (0, 0, 0))

    def anim(t, lt, u):
        st(t)
        for i, o in enumerate(RG):
            f = (.55 * t + i / 3) % 1
            o.scale = (.10 + 1.5 * f, .10 + 1.5 * f, 1 - .8 * f)
        k = ease(u)
        cam((lerp(-2.2, .20, k), lerp(-9.0, -4.25, k), lerp(-1.6, .25, k)), (lerp(0, .10, k), -2.6 * k, lerp(0, .12, k)), 26, roll=lerp(-.30, .03, k))
        return {}
    return anim


def s_who(S, T):
    """Nobody? Then... who hums there? Burghi with his ear on the knot of threads; under it a tiny door in the ice, light through the keyhole, and the threads tremble like strings."""
    A.air("cold26", .55, (0, .8, .6))
    st = O.stars(300, 65, up=True)
    K.terrain("ice", G.SNOW(), (30, 30), 120, lambda x, y: .14 * K.fbm(x * .5, y * .5, 3, 4) + 1.5 * max(0, (y - 5) / 6) ** 1.4 * (1 + .5 * K.fbm(x * .3, y * .3, 8, 3)) - .10 * math.exp(-(x * x + (y - .6) ** 2) * 2), None).location = (0, 0, 0)
    D = G.Door((.52, .95, -.06), (.07, .30, .225), .40, -.25)
    KH = K.light("POINT", (.66, .66, .34), 4, (1, .55, .16), .02)
    K.prim("uv_sphere", "kh", K.pbr("n_kn", (1, .55, .06), .4, emit=(1, .48, .05), es=2.), None, loc=(.69, .90, .30), scale=(.012, .008, .020), segments=16, ring_count=10)
    TH = []
    q = random.Random(9)
    m = [mat("n_th0", (.95, .55, .04), .5, coat=.3), mat("n_th1", (.80, .16, .012), .5, coat=.3)]
    for i in range(14):
        a = lerp(-1.25, 1.25, i / 13)
        P1 = Vector((.52 + 9 * math.sin(a), .9 + 9 * math.cos(a), 5.5 + q.uniform(-1.5, 1.5)))
        TH.append((K.tube("th", [tuple(Vector((.52, .95, .90)).lerp(P1, j / 29)) for j in range(30)], .006, m[i % 2], None), i))
    b = G.burghi()
    K.light("AREA", (-2, -1.6, 2.4), 80, (1, .72, .38), 1., (0, .7, .7)).visible_glossy = False

    def anim(t, lt, u):
        st(t)
        D.set(0, 0, .5, t)
        KH.data.energy = 3 + 2 * math.sin(5 * t)
        for o, i in TH:
            o.location = (.010 * math.sin(38 * t + i), 0, .012 * math.sin(41 * t + 2 * i))
        k = ease(seg(u, .55, .75))
        bu(T, t, lt, b, -.18, .70, lerp(.6, .1, k), z=.0, look=(lerp(.7, 0, k), lerp(-.5, .0, k)), wide=lerp(.2, .9, k), brow=-.8, tilt=lerp(.42, .05, k), arms=(1.2, 1.9), blink=lt - .8)
        cam((lerp(-.65, .20, u), lerp(-1.35, -1.0, u), lerp(.75, .95, u)), (lerp(.18, .05, u), .75, lerp(.70, .90, u)), 21, roll=lerp(-.08, .05, u))
        return {}
    return anim
