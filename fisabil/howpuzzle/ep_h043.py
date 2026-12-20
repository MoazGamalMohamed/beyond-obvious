"""FS-H043 «كيف يرفع الجناح الطائرة» — lift.

The wing meets the air at a small angle (nose up) and its upper surface is curved. The air flowing past is turned
downward behind the wing: the wing pushes air down, so the air pushes the wing up (Newton's third law). The same
flow gives lower pressure above the wing and higher pressure below; that pressure difference is the lift. Lift
grows with speed, which is why the plane races down the runway; for take-off and landing the flaps slide back and
down, making the wing larger so it can carry the plane at a lower speed.

Wing section: chord along x (air flows toward +x), camera on -y.
"""
import math

try:
    import kit3d as K
    import props as PR
    from ep_h040 import airliner
except ImportError:      # post.py imports this file outside Blender
    K = PR = airliner = None

HIGHLIGHT = ["تطير", "يحملها", "الجناح", "مائل", "مقوس", "الأسفل", "تحت", "فوق", "الضغط", "الرفع", "السرعه",
             "المدرج", "أطراف", "يكبر", "النملات"]

SKY = {"bg": "grad:9ad8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
TUNNEL = {"bg": "grad:0e2a4a:1e5a8a", "clouds": False, "vignette": 0.35}
SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
AOA = 0.14


def foil_pts(chord=4.0, th=0.55):
    """aerofoil outline (x, z), rounded nose at -chord/2, sharp tail at +chord/2, curved top, flat-ish bottom."""
    up, lo = [], []
    for i in range(31):
        s = i / 30.0
        x = -chord / 2 + chord * s
        yt = th * 2.2 * (math.sqrt(s) * (1 - s)) * 1.25
        up.append((x, yt))
        lo.append((x, -0.25 * yt))
    return up[::-1] + lo[1:-1]


def foil(name, loc, chord=4.0, span=3.0, m="white", parent=None):
    g = K.empty(name, loc, rot=(0, AOA, 0), parent=parent)
    K.poly_prism(name + "_p", foil_pts(chord)[::-1], span, m, parent=g)
    return g


def stream_z(h, x):
    """a streamline starting at height h: lifted over the wing, all turned down behind it (downwash)."""
    bump = 0.55 * math.exp(-((x + 0.2) / 1.6) ** 2) * math.exp(-abs(h - 0.4) / 1.2) if h > 0 else \
        -0.15 * math.exp(-((x + 0.2) / 1.6) ** 2) * math.exp(-abs(h) / 1.0)
    down = 1.1 * math.exp(-abs(h) / 1.6) * (0.5 + 0.5 * math.tanh((x - 1.6) / 1.2))
    return h + bump - down


def tunnel(S, n_rows=9, per=6):
    S.wing = foil("wing", (0, 0, 0), chord=4.0, span=3.4)
    S.dots = []
    for r in range(n_rows):
        h = -1.8 + 3.6 * r / (n_rows - 1)
        if abs(h) < 0.2:
            h = 0.25 if h >= 0 else -0.3
        xs = [-7 + 0.35 * j for j in range(41)]
        lines = [K.cyl_between("sl%d_%d" % (r, i), (x0, -1.85, stream_z(h, x0)), (x1, -1.85, stream_z(h, x1)), 0.025,
                               "n2", verts=6) for i, (x0, x1) in enumerate(zip(xs, xs[1:]))]
        K.join(lines, "line%d" % r)
        for k in range(per):
            S.dots.append(dict(o=K.sphere("dot%d_%d" % (r, k), (0, 0, 0), 0.12, "yellow" if h > 0 else "white",
                                          seg=8, rings=6), h=h, ph=(k / per + 0.137 * r) % 1.0))
    S.anchors.update(wing=(0, 0, 1.4), above=(0, 0, 1.6), below=(0.2, 0, -1.4), behind=(4.5, 0, -0.6))


def move_dots(S, t, speed=1.0):
    for d in S.dots:
        v = (1.3 if d["h"] > 0 else 1.0) * speed
        q = (d["ph"] + 0.09 * v * t) % 1.0
        x = -7 + 14 * q
        d["o"].location = (x, -1.9, stream_z(d["h"], x))


def tri_ants(S, side=6.0):
    """an equilateral triangle with an ant on each corner (teaser of FS-Q043); returns corner points."""
    r = side / math.sqrt(3)
    pts = [(r * math.sin(2 * math.pi * k / 3), r * math.cos(2 * math.pi * k / 3)) for k in range(3)]
    for k in range(3):
        a, b = pts[k], pts[(k + 1) % 3]
        K.cyl_between("edge%d" % k, (a[0], 0, a[1]), (b[0], 0, b[1]), 0.1, "brown" if False else "wood_d")
    S.ants = []
    for k, (x, z) in enumerate(pts):
        g = K.empty("ant%d" % k, (x, -0.25, z), scale=2.0)
        body = [K.sphere("ant%d_a" % k, (0, 0, -0.18), 0.17, "ink", parent=g, seg=10, rings=6),
                K.sphere("ant%d_b" % k, (0, 0, 0.05), 0.11, "ink", parent=g, seg=10, rings=6),
                K.sphere("ant%d_c" % k, (0, 0, 0.24), 0.13, "ink", parent=g, seg=10, rings=6)]
        K.join(body, "ant%d_body" % k)
        for sd in (-1, 1):
            for j in range(3):
                K.cyl_between("ant%d_l%d_%d" % (k, sd, j), (0, 0, 0.05 - 0.1 * j + 0.1),
                              (sd * 0.3, 0, -0.1 * j), 0.025, "ink", parent=g)
        S.ants.append(g)
    S.corners = pts
    return pts


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: hundreds of tonnes in the air ----------------
    def b0(S):
        S.plane = airliner("plane", (0, 0, 0))
        for k in range(7):
            PR.cloud_puff("cl%d" % k, (-20 + 7 * k, 14 + 4 * (k % 2), -6 + 4 * (k % 3)), s=1.8)
        S.anchors.update(plane=(0, 0, 3.0), wing=(0.3, -4.6, 0.6))

    def a0(S, u, lt, t):
        S.plane.location = (0, 0, 0.2 * math.sin(1.2 * t))
        S.plane.rotation_euler = (0.03 * math.sin(0.9 * t), -0.06, 0)
        if t < T.l0(2):
            K.cam_orbit((0.0, 0, 0.5), 30.0 - 2 * u, -60 + 10 * u, 14, 28)
        else:
            f = K.ease(K.seg(t, T.l0(2), T.l0(2) + 1.0))
            K.cam_path(f, dict(target=(0, 0, 0.5), dist=28, yaw=-50, pitch=14, lens=28),
                       dict(target=(0.3, -4.6, -0.3), dist=11, yaw=-12, pitch=18, lens=28))
    add(0.0, b0, a0, "hook", SKY)

    # ---------------- the wing section in moving air ----------------
    def b1(S):
        tunnel(S)
        S.arr_down = PR.arrow3d("adown", (4.6, -2.2, 0.0), (4.6, -2.2, -2.2), "n2", r=0.14, head=0.5)
        S.arr_up = PR.arrow3d("aup", (0, -2.2, 0.6), (0, -2.2, 3.2), "lime", r=0.18, head=0.6)
        S.low = K.sphere("low", (-0.2, -1.95, 1.1), 1.0, "n2", scale=(1.8, 0.05, 0.6), seg=20, rings=10)
        S.high = K.sphere("high", (0.2, -1.95, -0.9), 1.0, "pink", scale=(1.8, 0.05, 0.5), seg=20, rings=10)
        S.ang = K.box("aoa", (-1.0, -1.9, 0.0), (3.0, 0.02, 0.04), "red")

    def a1(S, u, lt, t):
        fast = 1.0 + (0.8 * K.ease(K.seg(t, T.l0(10), T.l0(10) + 1.0)) if t >= T.l0(10) else 0.0)
        move_dots(S, t, fast)
        K.hide(S.ang, not (T.l0(3) <= t < T.l1(3)))
        K.hide(S.arr_down, not (T.l0(6) <= t < T.l1(6) or t >= T.l0(9)))
        up_on = t >= T.l0(7)
        K.hide(S.arr_up, not up_on)
        s = 1.0 + (0.6 * K.ease(K.seg(t, T.l0(10), T.l0(10) + 1.0)) if t >= T.l0(10) else 0.0)
        S.arr_up.scale = (s, s, s)
        pr = T.l0(8) <= t < T.l1(9)
        K.hide(S.low, not pr)
        K.hide(S.high, not pr)
        K.cam_orbit((0.4, 0, 0.1), 15.5 - 1.0 * u, -6 + 4 * u, 4, 28)
    add(T.l0(3), b1, a1, "tunnel", TUNNEL)

    # ---------------- the runway ----------------
    def b2(S):
        K.box("runway", (20, 0, -0.1), (120, 9, 0.2), "dark")
        stripes = [K.box("rs%d" % k, (-30 + 6 * k, 0, 0.01), (3.0, 0.4, 0.02), "white") for k in range(20)]
        K.join(stripes, "stripes")
        K.box("grass", (20, 0, -0.25), (200, 120, 0.2), "green")
        S.plane = airliner("plane", (0, 0, 1.8), s=0.8)

    def a2(S, u, lt, t):
        f = K.seg(t, T.l0(11), T.l1(11) + 0.6)
        x = -10 + 40 * f * f
        lift = max(0.0, (f - 0.7) / 0.3)
        S.plane.location = (x, 0, 1.8 + 4.0 * lift * lift)
        S.plane.rotation_euler = (0, -0.18 * min(1.0, lift * 2), 0)
        K.cam_orbit((x + 2.0, 0, 2.0), 30.0, -38, 10, 28)
    add(T.l0(11), b2, a2, "runway", SKY)

    # ---------------- flaps: back and down, a bigger wing ----------------
    def b3(S):
        tunnel(S, n_rows=7, per=5)
        S.flap = K.empty("flap", (2.0, 0, -0.25), rot=(0, AOA, 0))
        K.poly_prism("flap_p", [(0.0, 0.08), (1.6, -0.02), (1.6, -0.1), (0.0, -0.12)], 3.4, "orange", parent=S.flap)
        S.arr_up = PR.arrow3d("aup", (0.4, -2.2, 0.6), (0.4, -2.2, 3.0), "lime", r=0.18, head=0.6)
        S.anchors.update(flap=(3.2, 0, 1.0))

    def a3(S, u, lt, t):
        move_dots(S, t, 0.6)
        f = K.ease(K.seg(t, T.w(12, 2), T.w(12, 2) + 1.2))
        S.flap.location = (2.0 - 0.6 + 1.2 * f, 0, -0.25 - 0.3 * f)
        S.flap.rotation_euler = (0, AOA + 0.45 * f, 0)
        s = 1.0 + 0.6 * K.ease(K.seg(t, T.l0(13), T.l0(13) + 1.0))
        S.arr_up.scale = (s, s, s)
        K.cam_orbit((0.8, 0, 0.1), 15.0, -8 + 4 * u, 4, 28)
    add(T.l0(12), b3, a3, "flaps", TUNNEL)

    # ---------------- teaser: three ants on a triangle ----------------
    def bt(S):
        K.box("paper", (0, 0.4, 0), (30, 0.2, 30), "cream")
        tri_ants(S)

    def at(S, u, lt, t):
        for k, a in enumerate(S.ants):
            a.rotation_euler = (0, 0.25 * math.sin(5 * t + k), 0)
        K.cam_orbit((0, 0, 0.3), 19.0, -6 + 6 * u, 4, 28)
    add(T.w(14, 4), bt, at, "teaser", SOFT)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="مئات الأطنان", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="card", t0=T.l0(1), t1=T.l1(1) + 0.1, text="ما الذي يحملها؟", x=0.5, y=0.12, size=100, bg=W_)
    add(type="card", t0=T.l0(2), t1=T.l1(2) + 0.1, text="الجناح", anchor="wing", dy=-90, size=120, bg=Y_)
    add(type="card", t0=T.w(3, 1), t1=T.l1(3) + 0.1, text="مائل", x=0.5, y=0.12, size=120, bg=W_)
    add(type="card", t0=T.w(4, 3), t1=T.l1(4) + 0.1, text="مقوس", x=0.5, y=0.12, size=120, bg=Y_)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="الهواء إلى تحت", anchor="behind", dy=110, size=90, bg=B)
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="الجناح إلى فوق", x=0.5, y=0.12, size=100, bg=G_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="يقل الضغط", anchor="above", dy=-130, size=90, bg=B)
    add(type="card", t0=T.w(8, 5), t1=T.l1(8) + 0.1, text="يزيد الضغط", anchor="below", dy=110, size=90, bg=R)
    add(type="card", t0=T.w(9, 4), t1=T.l1(9) + 0.1, text="قوة الرفع", x=0.5, y=0.12, size=115, bg=G_)
    add(type="card", t0=T.w(10, 2), t1=T.l1(10) + 0.1, text="زادت قوة الرفع", x=0.5, y=0.12, size=105, bg=Y_)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="المدرج", x=0.5, y=0.12, size=115, bg=W_)
    add(type="card", t0=T.w(12, 2), t1=T.l1(12) + 0.1, text="أطراف الجناح", anchor="flap", dy=-90, size=95, bg=Y_)
    add(type="card", t0=T.w(13, 1), t1=T.l1(13) + 0.1, text="يكبر الجناح", x=0.5, y=0.12, size=105, bg=G_)
    add(type="card", t0=T.l0(14), t1=T.w(14, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="غدا: لغز النملات", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -4), ("rumble", 0.4, -12), ("pop", T.l0(1)), ("ding", T.l0(2)), ("whoosh", T.l0(3), -10),
            ("pop", T.w(4, 3)), ("whoosh", T.w(6, 2), -8), ("boing", T.w(7, 2), -8), ("pop", T.w(8, 2)),
            ("pop", T.w(8, 5)), ("ding", T.w(9, 4)), ("riser", T.l0(10), -10), ("rumble", T.l0(11), -6),
            ("whoosh", T.l1(11) - 0.4, -4), ("clang", T.w(12, 2), -10), ("ding", T.w(13, 1)), ("ding", T.l0(14)),
            ("whoosh", T.w(14, 4), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: a cut before 'it is the wing'; lift on take-off."""
    return [("cut", T.l1(1), T.l0(2)), ("lift", T.l0(11), T.l1(11))]
