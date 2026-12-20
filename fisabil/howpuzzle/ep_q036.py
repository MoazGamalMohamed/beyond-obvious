"""FS-Q036 «لغز الحبل حول الأرض» — a rope hugs the Earth (about 40 000 km); lift it one metre all round:
how much rope must be added?

Circumference C = pi * D. Lifting by 1 m adds 1 m to the radius, 2 m to the diameter, so the rope grows by
pi * 2 m = 6.28 m ("six metres and a bit"), whatever the size of the ball: the same for a football.

Visual: a 3D globe with the rope, then a flat slice (disc) where the inner ring is drawn as three arcs, each as
long as the diameter, plus a small sliver; the yellow bars are the added metre(s).
"""
import math

try:
    import kit3d as K
    import fbk as F
except ImportError:      # post.py imports this file outside Blender
    K = F = None

HIGHLIGHT = ["الحبل", "أربعين", "متر", "ستة", "نصف", "بمترين", "ثلاثة", "يتغير", "القدم", "منطاد"]

SPACE = {"bg": "grad:0a1030:1d3a7a", "clouds": False, "vignette": 0.35}
BOARD = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
SKY = {"bg": "grad:7fd3ff:fff4d6", "clouds": True, "sun": (0.5, -0.6, 0.7)}

R0 = 4.1         # rope radius on the slice
G = 0.8          # the lift ("one metre", drawn large)
ARC = [math.pi / 2 + 2 * k for k in range(4)] + [math.pi / 2 + 2 * math.pi]   # 3 arcs of length D + sliver
ARC_COL = ["pink", "lime", "teal", "white"]


def globe(S, r=4.0):
    K.sphere("globe", (0, 0, 0), r, "blue", seg=48, rings=24)
    for k in range(6):
        d = (math.cos(k * 1.1), math.sin(k * 1.1), 0.5 * math.sin(k * 2.3))
        n = math.sqrt(sum(c * c for c in d))
        K.sphere("land%d" % k, tuple(0.8 * r * c / n for c in d), 1.0, "green", seg=12, rings=8)
    S.rope = K.torus("rope", (0, 0, 0), r + 0.1, 0.08, "orange", seg=96, rseg=8)


def ring_set(S, R, z0=0.0, tag="s"):
    """the rope on a slice: three arcs each one diameter long, then the small sliver."""
    S.arcs = [F.tube_arc("%s_arc%d" % (tag, k), R, 0.14, ARC[k], ARC[k + 1], "orange", loc=(0, 0, z0))
              for k in range(4)]
    S.outer = F.tube_arc(tag + "_out", R + G, 0.12, 0.0, 2 * math.pi, "orange", loc=(0, 0, z0))
    S.rad = K.box(tag + "_rad", (0, -0.2, z0 + R / 2), (0.14, 0.06, R), "white")
    S.radg = K.box(tag + "_radg", (0, -0.2, z0 + R + G / 2), (0.2, 0.06, G), "yellow")
    K.sphere(tag + "_c", (0, -0.2, z0), 0.16, "ink", seg=12, rings=8)


def lift(S, R, z0, e):
    s = (R + G * e) / (R + G)
    S.outer.scale = (s, 1, s)
    K.hide(S.outer, e < 0.02)
    S.radg.scale = (1, 1, max(e, 0.01))
    S.radg.location.z = z0 + R + G * e / 2
    K.hide(S.radg, e < 0.02)


def bars(name, z, n=3, piece=2 * G, sliver=True):
    """the added rope laid straight: n yellow pieces of 2 G each (+ the sliver pi*2G - 6G)."""
    out = []
    tot = n * piece + (2 * math.pi * G - 6 * G if sliver else 0) + 0.08 * n
    x = -tot / 2
    for k in range(n):
        out.append(K.box("%s%d" % (name, k), (x + piece / 2, -0.2, z), (piece, 0.3, 0.3), "yellow", bevel=0.03))
        x += piece + 0.08
    if sliver:
        w = 2 * math.pi * G - 6 * G
        out.append(K.box(name + "s", (x + w / 2, -0.2, z), (w, 0.3, 0.3), "red", bevel=0.02))
    return out


def show_seq(objs, t, times):
    for o, tt in zip(objs, times):
        e = K.back_out(K.seg(t, tt, tt + 0.35))
        o.scale = (max(e, 0.01),) * 3
        K.hide(o, e < 0.02)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- the globe with its rope; the rope is lifted; the guess and the answer ----------------
    def b0(S):
        globe(S)
        S.extra = F.tube_arc("extra", 4.1 * 1.12, 0.17, math.pi / 2 - 0.16, math.pi / 2 + 0.16, "yellow",
                              rot=(math.pi / 2, 0, 0))
        S.anchors.update(globe=(0, 0, 4.6))

    def a0(S, u, lt, t):
        wrap = K.ease(K.seg(t, 0.2, T.w(0, 3) + 0.4))
        S.rope.scale = (max(wrap, 0.01),) * 2 + (1,)
        up = K.ease(K.seg(t, T.w(2, 1), T.w(2, 2) + 0.4))
        s = 1.0 + 0.12 * up
        S.rope.scale = (s * max(wrap, 0.01), s * max(wrap, 0.01), 1)
        guess = K.seg(t, T.l0(5), T.l1(5)) > 0 and t < T.l0(6)
        S.rope.data.materials[0] = K.mat("red" if guess else "orange")
        e = K.back_out(K.seg(t, T.w(6, 2), T.w(6, 2) + 0.4))
        S.extra.scale = (max(e, 0.01),) * 3
        K.hide(S.extra, e < 0.02)
        K.cam_orbit((0, 0, -0.3), 23.0 - 1.5 * u, -14 + 14 * u, 18, 28)
    add(0.0, b0, a0, "globe", SPACE)

    # ---------------- the slice: radius +1, diameter +2, circumference = three diameters and a bit ----------------
    def b1(S):
        K.cyl("disc", (0, 0.35, 0), 4.0, 0.3, "blue", rot=(math.pi / 2, 0, 0), verts=64)
        for k, (x, z, r) in enumerate(((-1.6, 1.8, 1.1), (1.5, -1.2, 1.3), (1.9, 2.2, 0.7))):
            K.cyl("lnd%d" % k, (x, 0.15, z), r, 0.1, "green", rot=(math.pi / 2, 0, 0), verts=24)
        ring_set(S, R0)
        S.dia = K.box("dia", (0, -0.25, 0), (2 * R0, 0.06, 0.14), "white")
        S.diag = [K.box("diag%d" % sd, (sd * (R0 + G / 2), -0.25, 0), (G, 0.06, 0.2), "yellow") for sd in (-1, 1)]
        S.bars = bars("bar", -7.2)
        S.anchors.update(top=(0, 0, R0 + G + 0.4), bars=(0, 0, -6.6))

    def a1(S, u, lt, t):
        e = K.ease(K.seg(t, T.w(7, 3), T.w(7, 6) + 0.3))
        lift(S, R0, 0.0, e)
        d = K.ease(K.seg(t, T.l0(8), T.w(8, 2)))
        S.dia.scale = (max(d, 0.01), 1, 1)
        K.hide(S.dia, d < 0.02)
        for o in S.diag:
            K.hide(o, t < T.w(8, 3))
        pts = [T.w(9, 1), T.w(9, 2), T.w(9, 3), T.w(9, 4)]
        for k, o in enumerate(S.arcs):
            o.data.materials[0] = K.mat(ARC_COL[k] if t >= pts[k] else "orange")
        show_seq(S.bars, t, [T.w(10, 1), T.w(10, 1) + 0.3, T.w(10, 1) + 0.6, T.w(10, 4)])
        K.cam_orbit((0, 0, -2.0), 33.5 - 1.0 * u, -4 + 4 * u, 3, 28)
    add(T.l0(7), b1, a1, "slice", BOARD)

    # ---------------- a football: the same lift, the same added length ----------------
    def b2(S):
        F.football("ball", (0, 0.6, 0), r=1.2)
        ring_set(S, 1.35, tag="b")
        S.bars = bars("bbar", -3.3)
        S.anchors.update(ball=(0, 0, 2.6), bars=(0, 0, -2.8))

    def a2(S, u, lt, t):
        e = K.ease(K.seg(t, T.w(11, 3), T.w(11, 5) + 0.3))
        lift(S, 1.35, 0.0, e)
        for o in S.arcs:
            o.data.materials[0] = K.mat("orange")
        show_seq(S.bars, t, [T.w(12, 4), T.w(12, 4) + 0.25, T.w(12, 4) + 0.5, T.w(12, 5)])
        K.cam_orbit((0, 0, -1.5), 15.5 - 1.0 * u, -10 + 10 * u, 6, 28)
    add(T.l0(11), b2, a2, "ball", BOARD)

    # ---------------- teaser: a hot-air balloon ----------------
    def bt(S):
        S.bal = F.Balloon("bal", (0, 0, -1.5))
        S.anchors.update(bal=(0, 0, 4.5))

    def at_(S, u, lt, t):
        S.bal.burn(1.0 if (lt % 1.6) < 0.9 else 0.0, t)
        S.bal.g.location.z = -1.5 + 1.2 * u
        S.bal.g.rotation_euler.z = 0.3 * u
        K.cam_orbit((0, 0, 1.6), 19.0, -8 + 8 * u, 6, 28)
    add(T.w(13, 4), bt, at_, "teaser", SKY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="الحبل حول الأرض", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="card", t0=T.w(1, 2), t1=T.l1(1) + 0.1, text="محيط الكرة الأرضية", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(2, 2), t1=T.l1(2) + 0.1, text="مترا", x=0.5, y=0.13, size=120, bg=Y_)
    add(type="card", t0=T.w(3, 1), t1=T.l1(3) + 0.1, text="الطول الذي نضيفه؟", x=0.5, y=0.13, size=100, bg=W_)
    add(type="emoji", t0=T.l0(4), t1=T.l1(4) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(4, 1), t1=T.l1(4) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="آلاف الكيلومترات", x=0.5, y=0.13, size=100, bg=W_)
    add(type="emoji", t0=T.w(5, 3), t1=T.l1(5) + 0.1, code="274c", x=0.5, y=0.24, size=130)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="ستة أمتار وقليل", x=0.5, y=0.13, size=105, bg=G_)
    add(type="emoji", t0=T.w(6, 2), t1=T.l1(6) + 0.1, code="2705", x=0.5, y=0.24, size=130)
    add(type="card", t0=T.w(7, 4), t1=T.l1(7) + 0.1, text="يزيد نصف القطر بمتر", x=0.5, y=0.12, size=95, bg=Y_)
    add(type="card", t0=T.w(8, 3), t1=T.l1(8) + 0.1, text="يزيد القطر بمترين", x=0.5, y=0.12, size=95, bg=Y_)
    add(type="card", t0=T.w(9, 1), t1=T.l1(9) + 0.1, text="ثلاثة أضعاف القطر وقليل", x=0.5, y=0.12, size=90,
        bg=W_)
    add(type="card", t0=T.w(10, 1), t1=T.l1(10) + 0.1, text="ثلاثة أضعاف المترين وقليل", x=0.5, y=0.12, size=85, bg=Y_)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="لا يتغير", x=0.5, y=0.13, size=115, bg=W_)
    add(type="card", t0=T.w(12, 1), t1=T.w(12, 4), text="كرة القدم", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(12, 4), t1=T.l1(12) + 0.1, text="لا يتغير الجواب", x=0.5, y=0.13, size=110, bg=G_)
    add(type="card", t0=T.l0(13), t1=T.w(13, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(13, 4), t1=T.l1(13) + 0.6, text="غدا: البالون والهواء الساخن", x=0.5, y=0.14, size=90,
        bg=W_)
    return O


def sfx(T):
    out = [("whoosh", 0.2, -8), ("pop", T.w(1, 2)), ("riser", T.w(2, 1), -10), ("pop", T.w(3, 1)),
           ("sting", T.l0(4)), ("groan", T.w(5, 3), -10), ("ding", T.w(6, 2)), ("pop", T.w(7, 4)),
           ("pop", T.w(8, 3))]
    out += [("tick", T.w(9, k), -8) for k in (1, 2, 3, 4)]
    out += [("pop", T.w(10, 1) + 0.3 * k, -8) for k in range(3)]
    out += [("pop", T.w(11, 3)), ("ding", T.w(12, 4)), ("ding", T.l0(13)), ("whoosh", T.w(13, 4), -6)]
    return out


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before the answer; lift when the football gives the same answer."""
    return [("muffle", T.l0(4), T.l1(4)), ("cut", T.l0(6) - 0.5, T.l0(6)), ("lift", T.l0(12), T.l1(12))]
