"""FS-H010 «كيف يصنعون زجاج النوافذ فوق القصدير» — float glass (Pilkington process, 1950s).

Facts (Pilkington; Encyclopaedia Britannica "float glass"): before float glass, plate glass was rolled and came out
uneven, so both faces were ground and polished; in the float process molten glass is poured onto a bath of molten tin;
tin is denser than glass, so the glass floats and spreads into a flat ribbon; the bottom face takes the flatness of the
liquid tin and the top face is fire-polished by heat; glass and tin do not mix; the ribbon cools on the tin until it
is firm, then rollers lift it out; the furnace runs non-stop for years; left alone the ribbon settles at about 6 mm,
and top rollers at the edges stretch it thinner; almost all window glass today is float glass.

Bath along x (glass flows toward +x), cut-away: the front wall is removed so the tin and the glass show from the side.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["سر", "النوافذ", "المستوي", "متموجا", "العجيبة", "القصدير", "أثقل", "فيطفو", "يستوي", "السفلي",
             "والعلوي", "يختلط", "يتماسك", "البكرات", "ليل", "نهار", "ستة", "مليمترات", "العجلات", "مفاتيح"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
DAY = {"bg": "grad:9fd8ff:ffe6b8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
FACT = {"bg": "grad:2a2440:6a4a7a", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}

BX0, BX1, BW = -12.0, 12.0, 6.0          # the tin bath
RW = 4.4                                 # ribbon width on the tin
TH = 0.16                                # ribbon thickness (drawn thicker than real)


# ============================ the float line ============================
def line(S):
    K.box("floor", (6, 0, -2.6), (120, 60, 0.4), "dark")
    # the bath: floor + back wall + two end walls (no front wall: cut-away)
    K.box("bath_fl", (0, 0, -1.6), (BX1 - BX0 + 1.0, BW + 1.0, 0.6), "brick")
    K.box("bath_bk", (0, BW / 2 + 0.25, -0.3), (BX1 - BX0 + 1.0, 0.5, 2.0), "brick")
    S.tin = K.box("tin", (0, 0, -0.65), (BX1 - BX0, BW, 1.3), "white")
    # the furnace and its spout
    K.box("furnace", (BX0 - 5.0, 0, 1.0), (8.0, 8.0, 6.0), "brick", bevel=0.2)
    K.box("spout", (BX0 - 0.6, 0, 0.9), (1.6, 1.6, 0.3), "brick")
    S.pour = K.cyl_between("pour", (BX0 - 0.2, 0, 0.8), (BX0 + 0.2, 0, 0.05), 0.28, "orange")
    # the hot ribbon on the tin (grows), the cold ribbon on the rollers outside
    S.hot = K.box("hot", (0, 0, 0.0), (1, 1, TH), "orange")
    S.cold = K.box("cold", (0, 0, 0.0), (1, RW, 0.1), "glassb")
    S.rollers = []
    for k in range(12):
        x = BX1 + 1.0 + 1.1 * k
        S.rollers.append(K.cyl("rl%d" % k, (x, 0, -0.25), 0.22, BW, "steel_d", rot=(math.pi / 2, 0, 0), verts=16))
    # top rollers (knurled wheels) that grip the ribbon edges
    S.wheels = []
    for sd in (-1, 1):
        for k in range(3):
            w = K.empty("tw%d%d" % (sd, k), (-2 + 3.5 * k, sd * (RW / 2 - 0.25), TH + 0.3))
            K.cyl("twd%d%d" % (sd, k), (0, 0, 0), 0.3, 0.2, "red", parent=w, rot=(math.pi / 2, 0, 0), verts=16)
            K.cyl_between("tws%d%d" % (sd, k), (0, 0, 0), (0, sd * 2.2, 0.4), 0.07, "dark", parent=w)
            S.wheels.append(w)
    for w in S.wheels:
        K.hide(w)
    S.anchors.update(tin=(0, -BW / 2, -0.8), glass=(0, -RW / 2, 0.5), top=(0, 0, 3.8), spout=(BX0, 0, 1.6),
                     out=(BX1 + 6, 0, 1.0), edge=(2, -RW / 2, 0.6))


def ribbon(S, front, width, cold_len):
    """hot ribbon from the spout to x = front, width given; cold ribbon of length cold_len after the bath."""
    L = max(0.05, front - BX0)
    S.hot.location = (BX0 + L / 2, 0, TH / 2 + 0.005)
    S.hot.scale = (L, max(0.3, width), 1)
    K.hide(S.hot, front <= BX0 + 0.05)
    K.hide(S.cold, cold_len < 0.05)
    S.cold.location = (BX1 + 0.6 + cold_len / 2, 0, 0.05)
    S.cold.scale = (max(0.05, cold_len), 1, 1)


def flow(S, T, t):
    """the ribbon's state over the episode (it is always running once it reaches the end)."""
    g = K.ease(K.seg(t, T.w(4, 0), T.l1(6)))
    front = BX0 + (BX1 - BX0) * g
    width = 1.0 + (RW - 1.0) * K.ease(K.seg(t, T.w(4, 2), T.l1(6)))
    cold = 13.0 * K.seg(t, T.w(10, 0), T.l1(10))
    if t > T.l1(10):
        cold = 13.0
    ribbon(S, front, width, cold)
    for k, r in enumerate(S.rollers):
        r.rotation_euler = (math.pi / 2, t * 4.0, 0)


# ============================ the old way ============================
def old(S):
    K.box("floor", (0, 0, -0.5), (60, 60, 1), "dark")
    K.box("tablet", (0, 0, 0.4), (14, 6, 0.8), "conc_d")
    S.rolls = [K.cyl("roll%d" % k, (-2.0, 0, 1.25 + 1.3 * k), 0.6, 5.5, "steel_d", rot=(math.pi / 2, 0, 0), verts=24)
               for k in range(2)]
    S.blob = K.sphere("blob", (-4.5, 0, 1.2), 1, "orange", scale=(1.4, 2.0, 0.6), seg=20, rings=10)
    S.wavy = K.grid("wavy", 8.0, 4.4, 40, 12, "orange", loc=(2.5, 0, 0.9),
                    zf=lambda x, y: 0.18 * math.sin(x * 2.4) + 0.12 * math.sin(y * 3.1 + x))
    S.grind = K.empty("grind", (3.5, 0, 2.3))
    K.cyl("gdisk", (0, 0, 0), 1.2, 0.3, "grey", parent=S.grind, verts=32)
    K.cyl("gshaft", (0, 0, 1.2), 0.2, 2.2, "dark", parent=S.grind)
    K.hide(S.grind)
    S.anchors.update(wavy=(2.5, 0, 2.0))


# ============================ shots ============================
def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b0(S):                 # a window with a sparkle
        K.box("wall", (0, 0.4, 3.0), (14, 0.6, 9.0), "cream")
        K.box("frame", (0, 0.05, 3.2), (4.6, 0.2, 5.6), "wood")
        S.pane = K.box("pane", (0, -0.1, 3.2), (4.0, 0.08, 5.0), "glassb")
        K.box("bar_v", (0, -0.18, 3.2), (0.18, 0.08, 5.0), "wood")
        K.box("bar_h", (0, -0.2, 3.2), (4.0, 0.08, 0.18), "wood")
        S.anchors["pane"] = (0, -0.2, 6.2)
    def a0(S, u, lt, t):
        K.cam_path(u, P((0, 0, 3.2), 14, -25, 6, 28), P((0, 0, 3.2), 11, -8, 4, 28))
    add(0.0, b0, a0, "hook", DAY)

    def b1(S):
        old(S)
    def a1(S, u, lt, t):
        K.cam_path(u, P((0, 0, 1.2), 17, -30, 28, 28), P((1, 0, 1.2), 15, -15, 24, 28))
        g = K.seg(t, T.w(1, 3), T.l1(1))
        S.blob.location.x = -4.5 + 2.0 * g
        S.blob.scale = (1.4 * (1 - 0.6 * g), 2.0, 0.6 * (1 - 0.6 * g) + 0.05)
        for k, r in enumerate(S.rolls):
            r.rotation_euler = (math.pi / 2, (1 if k else -1) * t * 3, 0)
        S.wavy.scale.x = max(0.02, K.ease(K.seg(t, T.w(1, 3), T.w(2, 1))))
        S.wavy.location.x = -1.5 + 4.0 * S.wavy.scale.x
        K.hide(S.grind, t < T.w(2, 2))
        S.grind.location = (2.5 + 2.0 * math.sin(t * 3), 0.8 * math.sin(t * 2.1), 2.3)
        S.grind.rotation_euler = (0, 0, t * 12)
    add(T.l0(1), b1, a1, "old", FACT)

    def b3(S):
        line(S)

    def a3(S, u, lt, t):
        if t < T.l0(5):
            K.cam_path(K.seg(t, T.l0(3), T.l0(5)), P((-5, 0, 0.0), 24, -35, 40, 28), P((-3, 0, 0.0), 21, -25, 36, 28))
        elif t < T.l0(7):         # cut-away side view: tin below, glass floating on it
            K.cam_path(K.seg(t, T.l0(5), T.l0(7)), P((-2, 0, -0.3), 13, -6, 4, 28), P((0, 0, -0.3), 12, 4, 4, 28))
        elif t < T.l0(9):         # the two faces
            K.cam_path(K.seg(t, T.l0(7), T.l0(9)), P((2, 0, 0.0), 9, -12, 10, 28), P((3, 0, 0.0), 8.5, 0, 8, 28))
        else:
            K.cam_path(K.seg(t, T.l0(9), T.l0(10)), P((4, 0, 0.5), 20, -30, 30, 28), P((6, 0, 0.5), 18, -20, 26, 28))
        flow(S, T, t)
    add(T.l0(3), b3, a3, "float", FACT)

    def a10(S, u, lt, t):
        K.cam_path(u, P((BX1 + 4, 0, 0.5), 22, -40, 22, 28), P((BX1 + 7, 0, 0.5), 20, -25, 18, 28))
        flow(S, T, t)
    add(T.l0(10), b3, a10, "out", FACT)

    def b11(S):
        line(S)
        S.anchors.update(rt=(2, -RW / 2 - 0.05, TH), rb=(2, -RW / 2 - 0.05, 0.0))
    def a11(S, u, lt, t):
        K.cam_path(u, P((2, -RW / 2, 0.1), 2.6, -20, 8, 28), P((2, -RW / 2, 0.1), 2.2, -6, 6, 28))
        flow(S, T, T.l1(10) + 0.1)
    add(T.l0(11), b11, a11, "thick", FACT)

    def a12(S, u, lt, t):
        K.cam_path(u, P((1, 0, 0.3), 16, -30, 40, 28), P((1, 0, 0.3), 14, -15, 36, 28))
        flow(S, T, T.l1(10) + 0.1)
        for k, w in enumerate(S.wheels):
            K.hide(w, t < T.w(12, 3) + 0.08 * k)
            w.children[0].rotation_euler = (math.pi / 2, 0, 0)
        S.hot.scale.y = RW * (1 - 0.15 * K.ease(K.seg(t, T.w(12, 3), T.l1(12))))
    add(T.l0(12), b3, a12, "thin", FACT)

    def b13(S):                # a city of glass
        K.box("ground", (0, 0, -0.5), (200, 200, 1), "asphalt")
        k = 0
        for i in range(-2, 3):
            for j in range(0, 4):
                h = 8 + ((i * 7 + j * 5) % 9) * 2.0
                K.box("tw%d" % k, (i * 7.0, j * 8.0, h / 2), (5.0, 5.0, h), "glassb" if (i + j) % 2 else "glass")
                k += 1
        S.anchors["city"] = (0, 6, 24)
    def a13(S, u, lt, t):
        K.cam_path(u, P((0, 10, 6), 50, -25, 14, 28), P((0, 10, 8), 42, -10, 20, 28))
    add(T.l0(13), b13, a13, "city", DAY)

    # 14 tomorrow: three switches outside a closed door
    def b14(S):
        K.box("wall", (0, 0.3, 3.0), (16, 0.6, 7.0), "cream")
        K.box("door", (3.0, 0.0, 2.2), (2.4, 0.1, 4.4), "wood")
        K.box("plate", (-2.0, -0.02, 2.6), (2.6, 0.06, 1.2), "white")
        S.sw = [K.box("sw%d" % k, (-2.8 + 0.8 * k, -0.08, 2.6), (0.35, 0.12, 0.6), "dark") for k in range(3)]
        S.anchors.update(plate=(-2.0, -0.2, 3.6), door=(3.0, -0.2, 5.0))
    def a14(S, u, lt, t):
        K.cam_path(u, P((0.3, 0, 2.8), 15, -20, 6, 28), P((0.3, 0, 2.8), 13, -8, 4, 28))
        for k, o in enumerate(S.sw):
            o.rotation_euler = (0.35 * math.sin(t * 3 + k * 2), 0, 0)
    add(T.w(14, 4), b14, a14, "teaser", DAY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y, W_, G, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 3), text="ما سر زجاج النوافذ؟", x=0.5, y=0.12,
        size=115, fill=Y)
    add(type="emoji", t0=T.w(0, 4), t1=T.l1(0) + 0.1, code="2728", anchor="pane", size=140)
    add(type="card", t0=T.l0(1), t1=T.w(1, 3), text="في الماضي", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.w(2, 1), t1=T.l1(2) + 0.1, text="متموج", anchor="wavy", dy=-60, size=100, bg=R)
    add(type="emoji", t0=T.w(3, 2), t1=T.l1(3) + 0.1, code="1f4a1", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(4, 4), t1=T.l1(4) + 0.1, text="القصدير المذاب", x=0.5, y=0.14, size=100, bg=W_)
    add(type="card", t0=T.w(5, 0), t1=T.l1(5) + 0.1, text="القصدير", anchor="tin", dy=60, size=95, bg=(200, 205, 215))
    add(type="card", t0=T.w(5, 5), t1=T.l1(5) + 0.1, text="الزجاج", anchor="glass", dy=-70, size=95, bg=(255, 170, 90))
    add(type="card", t0=T.w(5, 2), t1=T.w(5, 5), text="أثقل", x=0.5, y=0.14, size=110, bg=Y)
    add(type="card", t0=T.w(6, 3), t1=T.l1(6) + 0.1, text="يستوي وحده", x=0.5, y=0.14, size=105, bg=Y)
    add(type="card", t0=T.w(7, 1), t1=T.l1(7) + 0.1, text="السفلي", anchor="edge", dy=70, size=90, bg=W_)
    add(type="card", t0=T.w(7, 5), t1=T.l1(7) + 0.1, text="العلوي", anchor="edge", dy=-90, size=90, bg=Y)
    add(type="emoji", t0=T.w(8, 2), t1=T.l1(8) + 0.1, code="274c", x=0.5, y=0.14, size=140)
    add(type="card", t0=T.w(10, 1), t1=T.w(10, 4), text="البكرات", anchor="out", dy=-60, size=95, bg=W_)
    add(type="emoji", t0=T.w(10, 7), t1=T.l1(10) + 0.1, code="1f319", x=0.3, y=0.14, size=130)
    add(type="card", t0=T.w(10, 7), t1=T.l1(10) + 0.1, text="ليل نهار", x=0.62, y=0.14, size=100, bg=Y)
    add(type="ruler", t0=T.w(11, 6), t1=T.l1(11) + 0.1, top="rt", bot="rb", text="6 مم", ticks=2, size=110, tdx=-120)
    add(type="card", t0=T.w(12, 4), t1=T.l1(12) + 0.1, text="العجلات", x=0.5, y=0.14, size=105, bg=Y)
    add(type="emoji", t0=T.w(13, 3), t1=T.l1(13) + 0.1, code="1f3d9_fe0f", x=0.5, y=0.14, size=140)
    add(type="card", t0=T.l0(14), t1=T.w(14, 4), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y)
    add(type="emoji", t0=T.l0(14) + 0.1, t1=T.w(14, 4), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="اللغز القادم", x=0.5, y=0.14, size=110, bg=W_)
    add(type="emoji", t0=T.w(14, 7), t1=T.l1(14) + 0.6, code="1f4a1", anchor="door", dy=-40, size=120)
    return O


def sfx(T):
    return [("whoosh", 0.1), ("ding", T.w(0, 4)), ("rumble", T.w(1, 3), -10), ("boing", T.w(2, 1)), ("dig", T.w(2, 2), -6),
            ("ding", T.w(3, 2)), ("pour", T.l0(4), -4), ("bubble", T.w(5, 5), -8), ("ding", T.w(6, 3)),
            ("pop", T.w(7, 1)), ("pop", T.w(7, 5)), ("boing", T.w(8, 2)), ("air", T.l0(9), -10),
            ("clang", T.w(10, 1), -8), ("tick", T.w(11, 6)), ("pop", T.w(12, 4)), ("ding", T.w(13, 3)),
            ("ding", T.l0(14)), ("tick", T.w(14, 5)), ("tick", T.w(14, 5) + 0.3)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled under the old tiring way; a stop before the 'amazing idea'; lifted when the glass floats."""
    return [("muffle", T.l0(1), T.l1(2)), ("cut", T.l1(2), T.w(3, 0)), ("lift", T.l0(5), T.l1(6))]
