"""FS-H013 «الكرة العملاقة التي تحمي ناطحة السحاب» — the tuned mass damper of Taipei 101.

Facts (Taipei 101 operator; Thornton Tomasetti; reports of Typhoon Soudelor 2015): the tower in Taiwan is 508 m tall;
Taiwan has typhoons and earthquakes; strong wind makes the top sway and people on high floors feel it; a steel sphere
of about 660 tonnes (about a hundred elephants at ~6 t each) hangs between floors 87 and 92 on steel cables, as a
pendulum; when the tower moves one way the ball lags and swings the other way, pulling the tower back and reducing
the sway; hydraulic dampers (pistons) under the ball turn the motion into heat; engineers call it a tuned mass damper;
in Typhoon Soudelor (2015) the ball moved about one metre, its largest recorded swing.

Exterior: the tower is a chain of segments (each a child of the one below) so a small tilt per segment bends it.
Interior: a cut-away of the top floors; the floors sway as one group, the ball swings on a pivot under the ceiling.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["الكرة", "الذهبية", "العملاقه", "خمسمئة", "الأعاصير", "والزلازل", "يمينا", "ويسارا", "بالدوار",
             "الفولاذيه", "مئة", "فيل", "البندول", "تأخرت", "ومالت", "عكس", "اهتزازه", "المكابس", "حراره",
             "مخمد", "الكتله", "متر", "ثابتا", "أمان", "المفقوده"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
DAY = {"bg": "grad:9fd8ff:ffe6b8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
STORM = {"bg": "grad:3a4a66:7a8aa0", "clouds": True, "vignette": 0.35}
FACT = {"bg": "grad:2a2440:6a4a7a", "clouds": False, "vignette": 0.25}

NSEG, SH = 8, 4.0         # tower segments and their height
OPEN = 6                  # the segment drawn as an open frame (the ball shows through)
BR, BZ, CZ = 2.75, 5.0, 11.5   # interior: ball radius, ball centre height, ceiling height (1 unit = 1 m)


def tower(S, open_top=True):
    K.box("podium", (0, 0, 1.5), (9, 9, 3.0), "concrete")
    S.segs = []
    par = K.empty("seg_base", (0, 0, 3.0))
    S.segs.append(par)
    for k in range(NSEG):
        h = K.empty("segh%d" % k, (0, 0, 0 if k == 0 else SH), parent=par)
        if k == OPEN and open_top:
            for sx in (-1, 1):
                for sy in (-1, 1):
                    K.box("col%d%d" % (sx > 0, sy > 0), (1.9 * sx, 1.9 * sy, SH / 2), (0.3, 0.3, SH), "teal", parent=h)
            K.box("slab_lo", (0, 0, 0.12), (4.4, 4.4, 0.24), "teal", parent=h)
            K.box("slab_hi", (0, 0, SH - 0.12), (4.4, 4.4, 0.24), "teal", parent=h)
            S.tball = K.sphere("tball", (0, 0, SH / 2 - 0.2), 1.25, "gold", parent=h, seg=24, rings=14)
        else:
            K.cyl("seg%d" % k, (0, 0, SH / 2), 2.4, SH, "glassb" if k % 2 else "teal", parent=h, verts=4,
                  r2=3.0, rot=(0, 0, math.pi / 4), smooth=False)
        S.segs.append(h)
        par = h
    top = K.empty("toph", (0, 0, SH), parent=par)
    K.box("crown", (0, 0, 1.5), (2.4, 2.4, 3.0), "glassb", parent=top)
    K.cyl("spire", (0, 0, 6.0), 0.18, 6.0, "grey", parent=top)
    S.anchors.update(top=(0, 0, 3 + SH * NSEG + 4), ball_out=(0, -2.2, 3 + SH * (OPEN + 0.5)),
                     mid=(0, 0, 3 + SH * 4))


def city(S):
    K.box("ground", (0, 0, -0.3), (200, 200, 0.6), "asphalt")
    for k in range(14):
        x = -26 + 4.0 * k
        if abs(x) < 6:
            continue
        hh = 4 + 3 * ((k * 7) % 4)
        K.box("cb%d" % k, (x, 6 + 3 * (k % 3), hh / 2), (3.2, 3.2, hh), ["concrete", "conc_d", "stone"][k % 3])
    S.arrows = []
    for k in range(4):
        h = K.empty("wind%d" % k, (-14, -3, 18 + 6 * k))
        PR.arrow3d("wa%d" % k, (0, 0, 0), (6, 0, 0), m="white", r=0.22, head=0.9).parent = h
        S.arrows.append(h)


def sway_out(S, T, t):
    a = 0.0
    if T.l0(3) <= t < T.l0(5):
        a = 0.012 * math.sin(2 * math.pi * 0.7 * t)
    for h in S.segs[1:]:
        h.rotation_euler = (0, a, 0)
    on = T.l0(2) <= t < T.l0(5)
    for k, h in enumerate(S.arrows):
        K.hide(h, not on)
        h.location = (-16 + ((t * 9 + 5 * k) % 12), -3, 18 + 6 * k)


def interior(S):
    K.box("ground", (0, 0, -0.3), (80, 80, 0.6), "dark")
    S.bld = K.empty("bld", (0, 0, 0))
    K.box("floor", (0, 0, -0.2), (16, 8, 0.4), "concrete", parent=S.bld)
    K.box("ceil", (0, 0, CZ + 0.2), (16, 8, 0.4), "concrete", parent=S.bld)
    K.box("back", (0, 3.9, CZ / 2), (16, 0.3, CZ), "conc_d", parent=S.bld)
    for x in (-7.6, 7.6):
        K.box("colx%d" % (x > 0), (x, 0, CZ / 2), (0.6, 0.6, CZ), "teal", parent=S.bld)
    # the ball on its pivot (cables go from the ceiling to the ball)
    S.piv = K.empty("piv", (0, 0, CZ), parent=S.bld)
    S.ball = K.sphere("ball", (0, 0, BZ - CZ), BR, "gold", parent=S.piv, seg=32, rings=18)
    for sx in (-1, 1):
        for sy in (-1, 1):
            K.cyl_between("cab%d%d" % (sx > 0, sy > 0), (1.4 * sx, 1.4 * sy, 0), (0.9 * sx, 0.9 * sy, BZ - CZ + BR * 0.8),
                          0.07, "grey", parent=S.piv)
    # the pistons: barrels fixed to the floor, rods riding with the ball
    S.rods = []
    for sx in (-1, 1):
        K.cyl_between("barrel%d" % (sx > 0), (4.0 * sx, 0, 0.0), (2.6 * sx, 0, 1.4), 0.28, "red", parent=S.bld)
        S.rods.append(K.cyl_between("rod%d" % (sx > 0), (3.0 * sx, 0, 1.0 - CZ), (1.5 * sx, 0, 2.5 - CZ),
                                    0.13, "grey", parent=S.piv))
    S.p1 = K.Bean("p1", (-5.8, -1.6, 0), body="red", h=1.0, parent=S.bld, rot=0.3)
    S.p2 = K.Bean("p2", (5.6, -1.8, 0), body="purple", h=0.95, hat="cap", parent=S.bld, rot=-0.3)
    S.anchors.update(ball=(0, -BR, BZ + BR + 0.8), pistons=(3.0, -0.5, 1.6), floor=(0, -3, 0.5), top=(0, 0, CZ + 1.0))


def sway_in(T, t):
    """(floors offset x, ball angle) — the ball swings against the floors."""
    w = 2 * math.pi * 0.45
    if t < T.l0(7):
        return 0.0, 0.0
    if t < T.l0(8):                       # the ball alone, like a pendulum
        return 0.0, 0.22 * math.sin(w * (t - T.l0(7)))
    if t < T.l0(9):                       # the tower leans right, the ball lags to the left
        return 0.9 * math.sin(w * (t - T.l0(8))), -0.16 * math.sin(w * (t - T.l0(8)))
    if t < T.l0(12):                      # the sway dies away
        d = math.exp(-0.45 * (t - T.l0(9)))
        return 0.9 * d * math.sin(w * (t - T.l0(8))), -0.16 * d * math.sin(w * (t - T.l0(8)))
    if t < T.l0(13):                      # the typhoon: the biggest swing, about a metre
        return 0.6 * math.sin(w * (t - T.l0(12))), -0.16 * math.sin(w * (t - T.l0(12)))
    return 0.0, 0.0


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def bo(S):
        city(S)
        tower(S)

    def a0(S, u, lt, t):
        zt = 3 + SH * (OPEN + 0.5)
        K.cam_path(u, P((0, 0, zt), 11, -25, 4, 28), P((0, 0, zt - 4), 24, -18, 2, 28))
        sway_out(S, T, t)
    add(0.0, bo, a0, "hook", DAY)

    def a1(S, u, lt, t):
        K.cam_path(u, P((0, 0, 24), 72, -14, 6, 28), P((0, 0, 22), 66, -4, 4, 28))
        sway_out(S, T, t)
    add(T.l0(1), bo, a1, "tower", DAY)

    def a2(S, u, lt, t):
        K.cam_path(u, P((0, 0, 26), 64, 10, 4, 28), P((0, 0, 30), 46, 0, 2, 28))
        sway_out(S, T, t)
    add(T.l0(2), bo, a2, "wind", STORM)

    def bi(S):
        interior(S)

    def ai(S, u, lt, t):
        x, ang = sway_in(T, t)
        S.bld.location = (x, 0, 0)
        S.piv.rotation_euler = (0, ang, 0)
        g = K.back_out(K.seg(t, T.w(5, 3), T.w(5, 3) + 0.5))
        S.ball.scale = [max(0.02, g)] * 3
        if t < T.l0(7):
            K.cam_path(K.seg(t, T.l0(5), T.l0(7)), P((0, 0, 5.5), 30, -16, 10, 28), P((0, 0, 5.5), 25, -6, 8, 28))
        elif t < T.l0(10):
            K.cam_path(K.seg(t, T.l0(7), T.l0(10)), P((0, 0, 5.5), 27, -4, 6, 28), P((0, 0, 5.5), 27, 4, 6, 28))
        elif t < T.l0(12):
            K.cam_path(K.seg(t, T.l0(10), T.l0(12)), P((2.0, 0, 2.0), 13, -24, 10, 28), P((1.0, 0, 3.5), 20, -10, 10, 28))
        else:
            K.cam_path(K.seg(t, T.l0(12), T.l0(13)), P((0, 0, 5.5), 28, 0, 8, 28), P((0, 0, 5.5), 26, 6, 8, 28))
        for k, b in enumerate((S.p1, S.p2)):
            b.pose(t + k, look=(0.5 * (1 - 2 * k), 0.4), brow=0.6 if t >= T.l0(12) else 0.2, mouth=0.4)
    add(T.l0(5), bi, ai, "inside", FACT)

    def a13(S, u, lt, t):
        K.cam_path(u, P((0, 0, 22), 66, -8, 6, 28), P((0, 0, 24), 72, 6, 8, 28))
        sway_out(S, T, t)
    add(T.l0(13), bo, a13, "calm", DAY)

    # 14 tomorrow: a hotel front desk and three friends
    def b14(S):
        K.box("floor", (0, 0, -0.3), (40, 40, 0.6), "wood_d")
        K.box("wall", (0, 3.0, 3.0), (14, 0.3, 6), "cream")
        K.box("desk", (0, 0.6, 0.6), (4.0, 1.2, 1.2), "wood", bevel=0.06)
        S.mgr = K.Bean("mgr", (0, 1.8, 0), body="navy", h=1.0, hat="cap")
        S.fr = [K.Bean("f%d" % k, (-1.6 + 1.6 * k, -1.6, 0), body=["red", "green", "orange"][k], h=0.95, rot=0.0)
                for k in range(3)]
        S.anchors.update(desk=(0, 0.6, 2.4))
    def a14(S, u, lt, t):
        K.cam_path(u, P((0, 0, 1.2), 11, -25, 14, 28), P((0, 0, 1.2), 9.5, -10, 10, 28))
        S.mgr.pose(t, talk=0.3)
        for k, b in enumerate(S.fr):
            b.pose(t + k, brow=0.5, look=(0, 0.2))
    add(T.w(14, 4), b14, a14, "teaser", DAY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 2), text="لماذا هذه الكرة؟", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="emoji", t0=T.w(0, 3), t1=T.l1(0) + 0.1, code="2728", anchor="ball_out", dx=150, size=130)
    add(type="card", t0=T.w(1, 3), t1=T.w(1, 5), text="تايوان", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(1, 5), t1=T.l1(1) + 0.1, text="أكثر من 500 متر", x=0.5, y=0.13, size=100, bg=Y_)
    add(type="emoji", t0=T.w(2, 2), t1=T.l1(2) + 0.1, code="1f32a_fe0f", x=0.32, y=0.13, size=140)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="الزلازل", x=0.66, y=0.13, size=100, bg=R)
    add(type="card", t0=T.w(3, 5), t1=T.l1(3) + 0.1, text="اليمين واليسار", x=0.5, y=0.13, size=100, bg=W_)
    add(type="emoji", t0=T.w(4, 4), t1=T.l1(4) + 0.1, code="1f635_200d_1f4ab", anchor="top", dy=-40, size=140)
    add(type="card", t0=T.w(5, 4), t1=T.l1(5) + 0.1, text="الكرة المعلقة", anchor="ball", dy=-50, size=95, bg=Y_)
    add(type="emoji", t0=T.w(6, 3), t1=T.l1(6) + 0.1, code="1f418", x=0.36, y=0.13, size=140)
    add(type="card", t0=T.w(6, 4), t1=T.l1(6) + 0.1, text="×100", x=0.64, y=0.13, size=120, bg=Y_)
    add(type="card", t0=T.w(7, 4), t1=T.l1(7) + 0.1, text="البندول", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(8, 4), t1=T.w(8, 7), text="البرج: اليمين", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.w(8, 7), t1=T.l1(8) + 0.1, text="الكرة: اليسار", x=0.5, y=0.13, size=105, bg=Y_)
    add(type="card", t0=T.w(9, 2), t1=T.l1(9) + 0.1, text="عكس حركته", x=0.5, y=0.13, size=105, bg=G_)
    add(type="card", t0=T.w(10, 1), t1=T.l1(10) + 0.1, text="المكابس", anchor="pistons", dy=-70, size=95, bg=W_)
    add(type="emoji", t0=T.w(10, 6), t1=T.l1(10) + 0.1, code="1f525", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.w(11, 4), t1=T.l1(11) + 0.1, text="مخمد الكتلة", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="emoji", t0=T.w(12, 2), t1=T.l1(12) + 0.1, code="1f32a_fe0f", x=0.3, y=0.13, size=130)
    add(type="card", t0=T.w(12, 5), t1=T.l1(12) + 0.1, text="قرابة متر", x=0.62, y=0.13, size=100, bg=Y_)
    add(type="emoji", t0=T.w(13, 2), t1=T.l1(13) + 0.1, code="2705", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.l0(14), t1=T.w(14, 4), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y_)
    add(type="emoji", t0=T.l0(14) + 0.1, t1=T.w(14, 4), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="لغز الغد", x=0.5, y=0.14, size=110, bg=W_)
    add(type="emoji", t0=T.w(14, 6), t1=T.l1(14) + 0.6, code="1f4b5", anchor="desk", dy=-60, size=120)
    return O


def sfx(T):
    return [("whoosh", 0.1), ("ding", T.w(0, 3)), ("whoosh", T.l0(1), -6), ("rumble", T.w(2, 2), -6),
            ("air", T.l0(3), -6), ("groan", T.w(4, 4), -8), ("pop", T.w(5, 3)), ("thud", T.w(6, 5)),
            ("tick", T.w(7, 4)), ("tick", T.w(7, 4) + 0.6), ("whoosh", T.w(8, 4), -6), ("whoosh", T.w(8, 7), -6),
            ("ding", T.w(9, 2)), ("pump", T.w(10, 1), -6), ("fizz", T.w(10, 6), -8), ("ding", T.w(11, 4)),
            ("rumble", T.w(12, 2), -6), ("ding", T.w(13, 2)), ("ding", T.l0(14)), ("coins", T.w(14, 6), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled under the storm; a stop before the ball appears; lifted when the tower stands still."""
    return [("muffle", T.l0(2), T.l1(4)), ("cut", T.l1(4), T.w(5, 3)), ("lift", T.l0(13), T.l1(13))]
