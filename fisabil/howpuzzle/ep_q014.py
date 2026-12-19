"""FS-Q014 «لغز يوم الميلاد المشترك» — the birthday paradox.

With n people and 365 equally likely birthdays, P(some pair shares) = 1 - prod_{k=0}^{n-1} (365-k)/365.
n = 23 gives 50.7 %, n = 30 gives 70.6 %, n = 70 gives 99.9 %. Thirty people make 30*29/2 = 435 pairs, and every pair
is a chance to match: that is why the probability grows so fast. The bars in the chart are computed from this formula.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["ثلاثون", "طالبا", "الميلاد", "ثلاثمئة", "صغير", "كبير", "سبعين", "بالمئه", "نقارنك", "وحدك", "اثنين",
             "أربعمئه", "التطابق", "بسرعه", "مفارقة", "مؤكد", "الرومانية", "بنفسها"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
ROOM = {"bg": "grad:ffe9b0:ffb98a", "clouds": False, "vignette": 0.2}
FACT = {"bg": "grad:2a2440:6a4a7a", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
DAY = {"bg": "grad:9fd8ff:ffe6b8", "clouds": True, "sun": (0.5, -0.6, 0.6)}

N = 30
RC = 4.6
POS = [(RC * math.cos(2 * math.pi * k / N + math.pi / 2), RC * math.sin(2 * math.pi * k / N + math.pi / 2)) for k in range(N)]
PAIR = (4, 19)            # the two who share a birthday
COLS = ["red", "blue", "green", "purple", "orange", "teal", "pink", "yellow"]


def p_share(n):
    q = 1.0
    for k in range(n):
        q *= (365 - k) / 365.0
    return 1.0 - q


def room(S):
    K.box("floor", (0, 0, -0.3), (60, 60, 0.6), "wood")
    K.cyl("rug", (0, 0, 0.02), RC + 1.2, 0.04, "cream", verts=48)
    S.kids = []
    for k, (x, y) in enumerate(POS):
        a = math.atan2(-y, -x)
        S.kids.append(K.Bean("k%d" % k, (x, y, 0), body=COLS[k % len(COLS)], h=0.62,
                             hat=[None, "cap", None, "bonnet"][k % 4], rot=a + math.pi / 2))
    S.lines = []
    for i in range(N):
        for j in range(i + 1, N):
            a, b = POS[i], POS[j]
            S.lines.append((i, j, K.cyl_between("l%d_%d" % (i, j), (a[0], a[1], 0.9), (b[0], b[1], 0.9), 0.018,
                                                "gold" if (i, j) == PAIR else "teal", verts=5)))
    S.anchors.update(center=(0, 0, 2.0), k4=S.kids[PAIR[0]].head, k19=S.kids[PAIR[1]].head, me=S.kids[0].head)


def room_state(S, T, t):
    for k, b in enumerate(S.kids):
        g = K.back_out(K.seg(t, 0.1 + 0.03 * k, 0.4 + 0.03 * k))
        b.root.scale = [max(0.02, g)] * 3
        match = k in PAIR and T.w(1, 4) <= t < T.l1(1) + 0.3
        me = k == 0 and T.l0(7) <= t < T.l0(8)
        b.pose(t + 0.21 * k, hop=0.3 if (match or me) else 0.0, mouth=0.6 if match else 0.2, look=(0, 0.2))
    # pairs: line 7 only the lines from one student; line 8 on all pairs appear; line 10 they flash
    n_all = len(S.lines)
    for n, (i, j, o) in enumerate(S.lines):
        if T.l0(7) <= t < T.l0(8):
            vis = i == 0 and t >= T.w(7, 3) + 0.04 * j
        elif T.l0(8) <= t < T.l0(11):
            vis = t >= T.w(8, 1) + 1.6 * n / n_all
        else:
            vis = False
        K.hide(o, not vis)
        if vis and T.l0(10) <= t < T.l0(11):
            fl = 0.5 + 0.5 * math.sin(t * 7 + n * 1.3)
            o.scale = (1 + 1.5 * fl, 1 + 1.5 * fl, 1)
        else:
            o.scale = (1, 1, 1)


def chart(S):
    K.box("floor", (0, 0, -0.3), (60, 60, 0.6), "dark")
    S.bars = []
    for n in range(1, 71):
        h = K.empty("bh%d" % n, (-7.0 + 0.2 * (n - 1), 0, 0))
        K.box("bar%d" % n, (0, 0, 0.5), (0.16, 0.4, 1.0), "gold" if n in (30, 70) else ("lime" if n < 30 else "teal"), parent=h)
        S.bars.append((n, h))
    K.box("half", (0, -0.25, 4.0), (14.4, 0.06, 0.05), "white")      # the 50 % line (height 8 = 100 %)
    S.anchors.update(b30=(-7.0 + 0.2 * 29, 0, 8 * p_share(30) + 1.0), b70=(-7.0 + 0.2 * 69, 0, 8 * p_share(70) + 1.0),
                     half=(6.6, -0.3, 4.4))


def chart_state(S, T, t):
    for n, h in S.bars:
        g = K.ease_out(K.seg(t, T.w(11, 0) + 0.02 * n, T.w(11, 0) + 0.02 * n + 0.3))
        h.scale = (1, 1, max(0.02, 8.0 * p_share(n) * g))


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b(S):
        room(S)

    def a0(S, u, lt, t):
        if t < T.l0(4):
            K.cam_path(K.seg(t, 0, T.l0(4)), P((0, 0, 0.4), 22, -10, 52, 28), P((0, 0, 0.4), 21, 8, 56, 28))
        else:
            K.cam_orbit((0, 0, 0.4), 22, -20 + 40 * K.seg(t, T.l0(4), T.l0(6)), 50, 28)
        room_state(S, T, t)
    add(0.0, b, a0, "class", ROOM)

    def a4(S, u, lt, t):
        K.cam_orbit((0, 0, 0.4), 23, 10 - 30 * u, 56, 28)
        room_state(S, T, t)
    add(T.l0(4), b, a4, "pause", DARK)

    def a5(S, u, lt, t):
        K.cam_path(u, P((0, 0, 0.4), 22, -6, 54, 28), P((0, 0, 0.4), 21, 6, 56, 28))
        room_state(S, T, t)
    add(T.l0(5), b, a5, "answer", ROOM)

    def a7(S, u, lt, t):
        K.cam_path(u, P((0, 0, 0.4), 21, -4, 64, 28), P((0, 0, 0.4), 22, 10, 74, 28))
        room_state(S, T, t)
    add(T.l0(7), b, a7, "pairs", FACT)

    def bc(S):
        chart(S)

    def ac(S, u, lt, t):
        K.cam_path(u, P((0, 0, 4.0), 34, -6, 6, 28), P((0, 0, 4.0), 33, 6, 8, 28))
        chart_state(S, T, t)
    add(T.l0(11), bc, ac, "chart", FACT)

    # 14 tomorrow: a Roman dome
    def b14(S):
        K.box("ground", (0, 0, -0.3), (80, 80, 0.6), "stone")
        K.cyl("drum", (0, 2, 3.5), 6.0, 7.0, "stone_d", verts=40)
        K.sphere("dome", (0, 2, 7.0), 6.0, "conc_d", seg=40, rings=20)
        K.cyl("oculus", (0, 2, 12.96), 0.9, 0.12, "dark", verts=24)
        K.box("portico", (0, -4.6, 4.2), (9.0, 3.6, 0.8), "stone")
        K.poly_prism("pediment", [(-4.6, 0), (4.6, 0), (0, 1.8)], 3.6, "stone", loc=(0, -4.6, 4.6))
        for k in range(6):
            K.cyl("col%d" % k, (-3.75 + 1.5 * k, -5.8, 1.9), 0.32, 3.8, "white")
        S.anchors.update(dome=(0, 2, 13.0))
    def a14(S, u, lt, t):
        K.cam_path(u, P((0, 0, 5.0), 30, -24, 12, 28), P((0, 0, 5.0), 26, -8, 10, 28))
    add(T.w(14, 4), b14, a14, "teaser", DAY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 2), text="هل يتشارك اثنان؟", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="card", t0=T.w(0, 2), t1=T.l1(0) + 0.1, text="30", anchor="center", dy=-30, size=150, bg=W_)
    add(type="emoji", t0=T.w(1, 4), t1=T.l1(1) + 0.3, code="1f382", anchor="k4", dy=-90, size=110)
    add(type="emoji", t0=T.w(1, 4), t1=T.l1(1) + 0.3, code="1f382", anchor="k19", dy=-90, size=110)
    add(type="card", t0=T.w(2, 2), t1=T.l1(2) + 0.1, text="أكثر من 300 يوم", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="صغير", x=0.3, y=0.13, size=105, bg=B)
    add(type="card", t0=T.w(3, 4), t1=T.l1(3) + 0.1, text="كبير", x=0.7, y=0.13, size=105, bg=R)
    add(type="emoji", t0=T.w(4, 0), t1=T.l1(4) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="صغير", x=0.5, y=0.13, size=110, bg=B)
    add(type="emoji", t0=T.w(5, 4), t1=T.l1(5) + 0.1, code="274c", x=0.75, y=0.13, size=120)
    add(type="pie", t0=T.w(6, 1), t1=T.l1(6) + 0.1, x=0.5, y=0.3, r=170,
        parts=[(0.706, (120, 230, 120), T.w(6, 3)), (0.294, (90, 90, 110), T.w(6, 3) + 0.3)])
    add(type="card", t0=T.w(6, 3), t1=T.l1(6) + 0.1, text="أكثر من 70%", x=0.5, y=0.1, size=100, bg=G_)
    add(type="card", t0=T.w(7, 3), t1=T.l1(7) + 0.1, text="أنت وحدك", anchor="me", dy=-80, size=90, bg=W_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="كل اثنين", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(9, 5), t1=T.l1(9) + 0.1, text="أكثر من 400 زوج", x=0.5, y=0.13, size=100, bg=Y_)
    add(type="emoji", t0=T.w(10, 3), t1=T.l1(10) + 0.1, code="1f382", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="بسرعة", x=0.5, y=0.13, size=110, bg=R)
    add(type="card", t0=T.w(11, 0), t1=T.l1(13) + 0.1, text="50%", anchor="half", dx=-40, dy=-30, size=70, bg=W_)
    add(type="card", t0=T.w(12, 3), t1=T.l1(12) + 0.1, text="مفارقة يوم الميلاد", x=0.5, y=0.13, size=95, bg=Y_)
    add(type="card", t0=T.w(11, 1), t1=T.l1(12) + 0.1, text="30", anchor="b30", dy=-40, size=80, bg=G_)
    add(type="card", t0=T.w(13, 1), t1=T.l1(13) + 0.1, text="70", anchor="b70", dy=-40, size=80, bg=Y_)
    add(type="card", t0=T.w(13, 5), t1=T.l1(13) + 0.1, text="شبه مؤكد", x=0.5, y=0.13, size=110, bg=G_)
    add(type="card", t0=T.l0(14), t1=T.w(14, 4), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y_)
    add(type="emoji", t0=T.l0(14) + 0.1, t1=T.w(14, 4), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="غدا: الخرسانة الرومانية", x=0.5, y=0.14, size=90, bg=W_)
    return O


def sfx(T):
    out = [("whoosh", 0.1)] + [("pop", 0.1 + 0.15 * k, -10) for k in range(0, 30, 5)]
    out += [("ding", T.w(1, 4)), ("tick", T.w(2, 4)), ("boing", T.w(3, 2)), ("boing", T.w(3, 4)), ("sting", T.l0(4)),
            ("stamp", T.l0(5)), ("groan", T.w(5, 4), -8), ("ding", T.w(6, 3)), ("pop", T.w(7, 3)),
            ("riser", T.w(8, 1), -8), ("ding", T.w(9, 5)), ("fizz", T.w(10, 3), -8), ("riser", T.w(11, 0), -6),
            ("ding", T.w(12, 3)), ("boom", T.w(13, 5), -6), ("ding", T.l0(14))]
    return out


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled during the pause; a stop before the answer; lifted as the chance shoots up."""
    return [("muffle", T.l0(4), T.l1(4)), ("cut", T.l1(4), T.l0(5)), ("lift", T.l0(11), T.l1(11))]
