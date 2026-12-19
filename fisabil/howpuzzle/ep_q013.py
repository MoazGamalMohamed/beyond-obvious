"""FS-Q013 «لغز الدنانير العشرة المفقودة» — the missing money (classic "missing dollar" riddle).

Three friends pay 300 for a room (100 each); the manager remembers the price is 250 and gives 50 to the porter to
return; the porter keeps 20 and gives 10 back to each friend. Each friend has now paid 90, 270 in all; 270 + 20 = 290,
so where are the other 10? Nothing is missing: the 270 already contains the porter's 20 (250 hotel + 20 porter);
adding the 20 again is the error. 250 + 20 + the 30 returned = 300.

Money is drawn as banknotes of 10 (30 notes). The ledger shots draw each 10 as one block of a column.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["ثلاثمئة", "مئة", "مئتان", "وخمسون", "خمسين", "عشرين", "عشرة", "تسعين", "وسبعون", "وتسعين", "الباقيه",
             "مفقود", "فالخطأ", "العشرون", "نضيف", "للفندق", "للعامل", "الثلاثمئه", "السد"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
HALL = {"bg": "grad:ffd9a0:f59a6a", "clouds": False, "vignette": 0.25}
FACT = {"bg": "grad:2a2440:6a4a7a", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
DAY = {"bg": "grad:9fd8ff:ffe6b8", "clouds": True, "sun": (0.5, -0.6, 0.6)}

FX = [-1.8, 0.0, 1.8]                     # friends
PILE = {"F0": (-1.8, 0.25, 1.24), "F1": (0.0, 0.25, 1.24), "F2": (1.8, 0.25, 1.24), "D": (0.0, 0.9, 1.24),
        "W": (3.3, -1.0, 0.75), "K": (4.2, 0.4, 1.02)}
BH = 0.07                                  # banknote thickness (drawn)
FCOL = ["red", "purple", "teal"]
BLK = 0.32                                 # ledger block height


def lobby(S):
    K.box("floor", (0, 0, -0.3), (40, 40, 0.6), "wood_d")
    K.box("wall", (0, 3.2, 3.0), (16, 0.3, 6), "cream")
    K.box("sign", (0, 3.0, 4.6), (4.2, 0.1, 1.0), "gold")
    K.box("desk", (0, 0.6, 0.6), (5.2, 1.3, 1.2), "wood", bevel=0.06)
    K.box("side", (4.2, 0.4, 0.5), (1.0, 1.0, 1.0), "wood", bevel=0.05)
    S.mgr = K.Bean("mgr", (0, 1.9, 0), body="navy", h=1.05, hat="cap")
    S.fr = [K.Bean("f%d" % k, (FX[k], -1.5, 0), body=FCOL[k], h=0.95) for k in range(3)]
    S.wk = K.Bean("wk", (3.3, -0.4, 0), body="orange", h=0.9, hat="cap")
    S.notes = [K.box("n%d" % k, (0, 0, 0), (0.62, 0.32, BH), "green") for k in range(30)]
    S.anchors.update(desk=(0, 0.9, 2.2), wk=S.wk.head, mgr=S.mgr.head, f1=S.fr[1].head, keep=(4.2, 0.4, 1.8),
                     f0=S.fr[0].head, f2=S.fr[2].head)


def note_place(T, k, t):
    """(pile, slot) of banknote k at time t, and the previous one for the move."""
    seq = [(0.0, "F%d" % (k // 10), k % 10)]
    seq.append((T.w(1, 0) + 0.06 * k, "D", k))
    if k >= 25:
        seq.append((T.w(4, 0) + 0.1 * (k - 25), "W", k - 25))
    if k in (25, 26):
        seq.append((T.w(5, 3) + 0.15 * (k - 25), "K", k - 25))
    elif k >= 27:
        seq.append((T.w(5, 7) + 0.2 * (k - 27), "F%d" % (k - 27), 0))
    cur, prev, tk = seq[0], seq[0], 0.0
    for s in seq:
        if t >= s[0]:
            prev, cur, tk = cur, s, s[0]
    return prev, cur, tk


def money(S, T, t):
    for k, n in enumerate(S.notes):
        (_, p0, s0), (_, p1, s1), tk = note_place(T, k, t)
        a, b = PILE[p0], PILE[p1]
        za, zb = a[2] + BH * s0, b[2] + BH * s1
        u = K.ease(K.seg(t, tk, tk + 0.45))
        hop = 0.9 * math.sin(math.pi * u)
        n.location = (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, za + (zb - za) * u + hop)
        n.rotation_euler = (0, 0, 0.12 * ((k * 5) % 3 - 1))


def people(S, T, t):
    S.mgr.pose(t, talk=0.5 if T.l0(3) <= t < T.l1(3) else 0.0, brow=0.6 if t >= T.w(3, 1) else 0.0,
               arms=(1.0, 0.25) if T.l0(4) <= t < T.l1(4) else (0.25, 0.25))
    for k, b in enumerate(S.fr):
        b.pose(t + 0.4 * k, look=(0, 0.3), mouth=0.5 if t >= T.w(5, 7) else 0.2,
               hop=0.2 if T.w(5, 7) <= t < T.l1(5) else 0.0)
    S.wk.pose(t, look=(-0.4, 0), brow=-0.3 if T.w(5, 2) <= t < T.w(5, 4) else 0.2,
              arms=(0.25, 1.0) if T.w(4, 0) <= t < T.l1(5) else (0.25, 0.25))


def ledger(S):
    K.box("floor", (0, 0, -0.3), (40, 40, 0.6), "dark")
    S.colA, S.colB = [], []
    X = 1.5
    for k in range(30):
        z = BLK * k + BLK / 2
        a = K.box("a%d" % k, (-X, 0, z), (2.2, 1.4, BLK * 0.94), FCOL[k // 9] if k < 27 else "orange")
        b = K.box("b%d" % k, (X, 0, z), (2.2, 1.4, BLK * 0.94), "blue" if k < 25 else ("orange" if k < 27 else "lime"))
        S.colA.append(a)
        S.colB.append(b)
    S.anchors.update(a_top=(-1.5, 0, BLK * 29 + 0.8), b_top=(1.5, 0, BLK * 30 + 0.8), a27=(-1.5, -0.6, BLK * 27.5),
                     b25=(1.5, -0.6, BLK * 26), b12=(1.5, -0.6, BLK * 12), b28=(1.5, -0.6, BLK * 28.5),
                     gap=(-1.5, 0, BLK * 29.5))


def ledger_state(S, T, t):
    """column A = the wrong sum (90 x 3, then + 20); column B = where the money really is."""
    for k, o in enumerate(S.colA):
        if k < 27:
            g = K.back_out(K.seg(t, T.w(6, 5) + 0.03 * k, T.w(6, 5) + 0.03 * k + 0.25))
            vis = t >= T.w(6, 5) and t < T.w(11, 0)
        else:
            g = K.back_out(K.seg(t, T.w(7, 1) + 0.2 * (k - 27), T.w(7, 1) + 0.2 * (k - 27) + 0.3))
            vis = T.w(7, 1) <= t < T.w(12, 2) + 0.6 and k < 29
            if t >= T.w(12, 2):              # the extra 20 flies away
                o.location = (-1.5 - 4.0 * K.ease(K.seg(t, T.w(12, 2), T.w(12, 2) + 0.6)), 0, BLK * k + BLK / 2)
        o.scale = (1, 1, max(0.02, g))
        K.hide(o, not vis)
    for k, o in enumerate(S.colB):
        if k < 27:
            vis = t >= T.w(11, 0)
            g = K.back_out(K.seg(t, T.w(11, 0) + 0.03 * k, T.w(11, 0) + 0.03 * k + 0.25))
        else:
            vis = t >= T.w(14, 0)
            g = K.back_out(K.seg(t, T.w(14, 0) + 0.25 * (k - 27), T.w(14, 0) + 0.25 * (k - 27) + 0.3))
        o.scale = (1, 1, max(0.02, g))
        K.hide(o, not vis)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b(S):
        lobby(S)

    def a0(S, u, lt, t):
        if t < T.l0(3):
            K.cam_path(K.seg(t, 0, T.l0(3)), P((0.4, 0.0, 1.2), 12.5, -18, 30, 28), P((0.4, 0.0, 1.2), 11, -6, 34, 28))
        elif t < T.l0(5):
            K.cam_path(K.seg(t, T.l0(3), T.l0(5)), P((1.6, 0.2, 1.2), 10, 8, 28, 28), P((2.2, 0, 1.2), 9.5, 14, 30, 28))
        else:
            K.cam_path(K.seg(t, T.l0(5), T.l0(6)), P((1.8, -0.2, 1.2), 11, 10, 30, 28), P((0.8, -0.2, 1.2), 12, -4, 34, 28))
        money(S, T, t)
        people(S, T, t)
    add(0.0, b, a0, "lobby", HALL)

    def bl(S):
        ledger(S)

    def al(S, u, lt, t):
        if t < T.l0(9):
            K.cam_path(K.seg(t, T.l0(6), T.l0(9)), P((-0.8, 0, 5.0), 21, -14, 8, 28), P((-0.8, 0, 5.0), 20, -4, 6, 28))
        elif t < T.l0(10):
            K.cam_orbit((0, 0, 5.0), 19, -20 + 40 * K.seg(t, T.l0(9), T.l0(10)), 10, 28)
        else:
            K.cam_path(K.seg(t, T.l0(10), T.l1(14)), P((0, 0, 4.8), 19, -10, 8, 28), P((0, 0, 5.0), 19, 6, 8, 28))
        ledger_state(S, T, t)
    add(T.l0(6), bl, al, "ledger", FACT)

    def ap(S, u, lt, t):
        K.cam_orbit((0, 0, 5.0), 22, -30 + 50 * u, 12, 28)
        ledger_state(S, T, t)
    add(T.l0(9), bl, ap, "pause", DARK)

    def ar(S, u, lt, t):
        if t < T.l0(11):
            K.cam_path(K.seg(t, T.l0(10), T.l0(11)), P((0, 0, 5.0), 21, -8, 8, 28), P((0, 0, 5.0), 19, 4, 8, 28))
        else:
            K.cam_path(K.seg(t, T.l0(11), T.l1(14)), P((0, 0, 5.0), 19, -10, 8, 28), P((0, 0, 5.0), 19, 6, 8, 28))
        ledger_state(S, T, t)
    add(T.l0(10), bl, ar, "answer", FACT)

    # 15 tomorrow: a huge concrete dam in a canyon
    def b15(S):
        K.box("ground", (0, 0, -0.3), (120, 120, 0.6), "sand_d")
        for sx in (-1, 1):
            K.box("cliff%d" % (sx > 0), (sx * 14.1, 10, 10), (12, 24, 20), "clayrock")
        K.box("water", (0, 18, 7.5), (16.2, 20, 15), "water")
        S.dam = K.poly_prism("dam", [(-8.1, 0.0), (8.1, 0.0), (8.1, 18.0), (-8.1, 18.0)], 2.0, "concrete", loc=(0, 6.8, 0))
        K.box("damface", (0, 4.4, 8.0), (16.1, 3.6, 16.0), "concrete")
        K.box("river", (0, -16, 0.05), (6, 30, 0.1), "water")
        S.anchors.update(dam=(0, 4, 19))
    def a15(S, u, lt, t):
        K.cam_path(u, P((0, 4, 9), 60, -18, 14, 28), P((0, 4, 9), 54, -6, 12, 28))
    add(T.w(15, 4), b15, a15, "teaser", DAY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 3), text="أين ذهبت العشرة؟", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="emoji", t0=T.w(0, 3), t1=T.l1(0) + 0.1, code="1f3e8", x=0.5, y=0.22, size=140)
    add(type="card", t0=T.w(1, 3), t1=T.l1(1) + 0.1, text="300", anchor="desk", dy=-90, size=120, bg=Y_)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="100", anchor="f1", dy=-90, size=100, bg=W_)
    add(type="card", t0=T.w(3, 5), t1=T.l1(3) + 0.1, text="250", anchor="mgr", dy=-110, size=110, bg=G_)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="50", anchor="wk", dy=-110, size=110, bg=Y_)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="20", anchor="keep", dy=-80, size=100, bg=(255, 170, 90))
    for k in range(3):
        add(type="card", t0=T.w(5, 7) + 0.2 * k, t1=T.l1(5) + 0.1, text="10", anchor="f%d" % k, dy=-90, size=90, bg=W_)
    add(type="card", t0=T.w(6, 5), t1=T.w(6, 8), text="90 × 3", x=0.5, y=0.13, size=115, bg=W_)
    add(type="card", t0=T.w(6, 8), t1=T.l1(6) + 0.1, text="270", x=0.5, y=0.13, size=125, bg=W_)
    add(type="card", t0=T.w(7, 1), t1=T.w(7, 6), text="270 + 20", x=0.5, y=0.13, size=115, bg=Y_)
    add(type="card", t0=T.w(7, 6), t1=T.l1(8) + 0.1, text="290", x=0.5, y=0.13, size=125, bg=Y_)
    add(type="emoji", t0=T.w(8, 0), t1=T.l1(8) + 0.1, code="2753", anchor="gap", size=130)
    add(type="emoji", t0=T.w(9, 0), t1=T.l1(9) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(9, 2), t1=T.l1(9) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.l0(10), t1=T.w(10, 1), text="الحل", x=0.5, y=0.13, size=125, bg=R)
    add(type="card", t0=T.w(10, 1), t1=T.l1(10) + 0.1, text="لا شيء مفقود", x=0.5, y=0.13, size=105, bg=G_)
    add(type="card", t0=T.w(11, 0), t1=T.l1(11) + 0.1, text="270", x=0.5, y=0.13, size=125, bg=W_)
    add(type="card", t0=T.w(11, 3), t1=T.l1(13) + 0.1, text="20", anchor="b25", dx=-260, size=95, bg=(255, 170, 90))
    add(type="emoji", t0=T.w(12, 1), t1=T.l1(12) + 0.1, code="274c", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.w(13, 3), t1=T.l1(14) + 0.1, text="250", anchor="b12", dx=-260, size=95, bg=B)
    add(type="card", t0=T.w(13, 3), t1=T.w(14, 4), text="250 + 20", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(14, 0), t1=T.l1(14) + 0.1, text="30", anchor="b28", dx=-260, size=95, bg=G_)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.1, text="300", x=0.5, y=0.13, size=130, bg=G_)
    add(type="emoji", t0=T.w(14, 5), t1=T.l1(14) + 0.1, code="2705", x=0.78, y=0.13, size=120)
    add(type="card", t0=T.l0(15), t1=T.w(15, 4), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y_)
    add(type="emoji", t0=T.l0(15) + 0.1, t1=T.w(15, 4), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(15, 4), t1=T.l1(15) + 0.6, text="غدا: السد العملاق", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1), ("ding", T.w(0, 3)), ("coins", T.w(1, 0), -4), ("pop", T.w(2, 3)), ("boing", T.w(3, 1)),
            ("coins", T.w(4, 0), -6), ("groan", T.w(5, 3), -8), ("coins", T.w(5, 7), -6), ("tick", T.w(6, 5)),
            ("ding", T.w(6, 8)), ("pop", T.w(7, 1)), ("boing", T.w(8, 0)), ("sting", T.l0(9)), ("stamp", T.l0(10)),
            ("ding", T.w(10, 1)), ("pop", T.w(11, 3)), ("whoosh", T.w(12, 2), -4), ("pop", T.w(13, 3)),
            ("coins", T.w(14, 0), -6), ("ding", T.w(14, 4)), ("ding", T.l0(15)), ("splash", T.w(15, 8), -8)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled during the pause; a stop before the answer; lifted when the 300 is whole again."""
    return [("muffle", T.l0(9), T.l1(9)), ("cut", T.l1(9), T.l0(10)), ("lift", T.w(14, 4), T.l1(14))]
