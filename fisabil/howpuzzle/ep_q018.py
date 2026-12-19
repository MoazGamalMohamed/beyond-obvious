"""FS-Q018 «لغز الكرات الثماني والميزان» — find the heavy ball among 8 in two weighings.

Weigh 3 against 3 and keep 2 aside. If a pan goes down, the heavy ball is one of its 3: weigh 1 against 1 from
them; a tilt shows it, balance means it is the third. If the first weighing balances, it is one of the 2 aside:
weigh them against each other. Four against four would need three weighings (4 -> 2 -> 1).

The main shot follows the case where the heavy ball is in a pan (ball 5); the 'case 2' shot (lines 13-14) is the
other branch, with the heavy ball among the two left out (ball 7).
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["ثماني", "أثقل", "ميزان", "بوزنتين", "أربع", "ثلاث", "تترك", "خارج", "اثنتين", "مالت", "تساوتا",
             "الثالثه", "فورا", "تساوت", "الثانيه", "تخبرك", "الصاروخ"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
ROOM = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}
ROOM2 = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
DAY = {"bg": "grad:8fd0ff:ffe2b0", "clouds": True, "sun": (0.5, -0.6, 0.6)}

PIV = (0.0, 0.0, 3.0)
ARM, DROP, RB = 2.0, 1.3, 0.3
TRI = [(-0.35, -0.2), (0.35, -0.2), (0.0, 0.3)]
QUAD = [(-0.3, -0.3), (0.3, -0.3), (-0.3, 0.3), (0.3, 0.3)]


def table_slot(k):
    return (-3.15 + 0.9 * k, -1.8, RB)


def aside_slot(j):
    return (-0.45 + 0.9 * j, -3.7, RB + 0.1)


def pan_center(side, th):
    """side -1 left, +1 right; th > 0 tips the right pan down."""
    return (PIV[0] + side * ARM * math.cos(th), 0.0, PIV[2] - side * ARM * math.sin(th) - DROP)


def phases(T, case):
    """list of (t, {ball: slot}, tilt); slot = ('T', k) | ('A', j) | ('L', j, n) | ('R', j, n)."""
    tab = {k: ("T", k) for k in range(8)}
    if case == 1:
        return [
            (0.0, tab, 0.0),
            (T.w(5, 3), {**{k: ("L", k, 4) for k in range(4)}, **{k: ("R", k - 4, 4) for k in range(4, 8)}}, 0.0),
            (T.w(5, 6) + 0.2, None, 0.22),
            (T.l0(7), tab, 0.0),
            (T.w(8, 1), {**{k: ("L", k, 3) for k in range(3)}, **{k: ("R", k - 3, 3) for k in range(3, 6)},
                          6: ("A", 0), 7: ("A", 1)}, 0.0),
            (T.w(9, 1), None, 0.22),
            (T.w(10, 0), {**tab, 3: ("L", 0, 1), 4: ("R", 0, 1), 5: ("A", 0)}, 0.0),
        ]
    return [
        (0.0, {**{k: ("L", k, 3) for k in range(3)}, **{k: ("R", k - 3, 3) for k in range(3, 6)},
               6: ("A", 0), 7: ("A", 1)}, 0.0),
        (T.l0(14), {**tab, 6: ("L", 0, 1), 7: ("R", 0, 1)}, 0.0),
        (T.w(14, 1), None, 0.22),
    ]


def slot_pos(slot, th, k):
    if slot[0] == "T":
        return table_slot(slot[1])
    if slot[0] == "A":
        return aside_slot(slot[1])
    side = -1 if slot[0] == "L" else 1
    c = pan_center(side, th)
    off = (TRI if slot[2] == 3 else QUAD if slot[2] == 4 else [(0.0, 0.0)])[slot[1]]
    return (c[0] + off[0], c[1] + off[1], c[2] + 0.1 + RB)


def state(T, t, case):
    """tilt and every ball's position at time t (smooth moves, 0.5 s, staggered)."""
    ph = phases(T, case)
    tilt_prev, tilt, t_tilt = 0.0, 0.0, 0.0
    asg_prev, asg, t_asg = ph[0][1], ph[0][1], 0.0
    for tp, a, th in ph:
        if t < tp:
            break
        if a is not None:
            asg_prev, asg, t_asg = asg, a, tp
        if th != tilt or a is not None:
            tilt_prev, tilt, t_tilt = tilt, th, tp
    th = tilt_prev + (tilt - tilt_prev) * K.ease(K.seg(t, t_tilt, t_tilt + 0.6))
    pos = []
    for k in range(8):
        u = K.ease(K.seg(t, t_asg + 0.05 * k, t_asg + 0.05 * k + 0.5))
        a = slot_pos(asg_prev[k], th, k)
        b = slot_pos(asg[k], th, k)
        hop = 0.9 * math.sin(math.pi * u) if asg_prev[k] != asg[k] else 0.0
        pos.append(tuple(a[i] + (b[i] - a[i]) * u + (hop if i == 2 else 0.0) for i in range(3)))
    return th, pos


def bench(S, case):
    K.box("floor", (0, 0, -0.3), (40, 40, 0.6), "wood_d")
    K.box("tabletop", (0, -1.2, -0.05), (9.5, 6.4, 0.1), "wood")
    K.box("mat", (0, -3.7, 0.04), (2.4, 1.1, 0.08), "grass")
    K.cyl("base", (0, 0, 0.1), 0.9, 0.2, "gold")
    K.cyl("pole", (0, 0, 1.55), 0.12, 2.9, "gold")
    K.cyl("knob", (0, 0, 3.3), 0.2, 0.3, "gold")
    S.beam = K.box("beam", PIV, (2 * ARM + 0.3, 0.16, 0.16), "gold")
    S.pans, S.strings = [], []
    for side in (-1, 1):
        pan = K.cyl("pan%d" % (side > 0), (0, 0, 0), 0.85, 0.08, "gold", verts=28)
        S.pans.append(pan)
        S.strings.append([K.cyl_between("str%d_%d" % (side > 0, j), (0, 0, 0), (0, 0, 1), 0.02, "dark")
                          for j in range(3)])
    S.balls, S.heavy = [], []
    hv = 5 if case == 1 else 7
    for k in range(8):
        S.balls.append(K.sphere("ball%d" % k, (0, 0, 0), RB, "blue", seg=20, rings=12))
        S.heavy.append(K.sphere("hb%d" % k, (0, 0, 0), RB * 1.04, "red", seg=20, rings=12) if k == hv else None)
    S.hv = hv
    S.anchors.update(beam=(0, 0, 3.8), left=pan_center(-1, 0.0), right=pan_center(1, 0.0), table=(0, -1.8, 1.0),
                     aside=(0, -3.7, 0.6), hv=table_slot(hv), hv_a=aside_slot(0))


def bench_state(S, T, t, case, reveal_t):
    th, pos = state(T, t, case)
    S.beam.rotation_euler = (0, th, 0)
    for i, side in enumerate((-1, 1)):
        c = pan_center(side, th)
        S.pans[i].location = c
        top = (PIV[0] + side * ARM * math.cos(th), 0.0, PIV[2] - side * ARM * math.sin(th))
        for j, sg in enumerate(S.strings[i]):
            a = 2 * math.pi * j / 3
            p = (c[0] + 0.75 * math.cos(a), 0.75 * math.sin(a), c[2] + 0.04)
            dx, dy, dz = top[0] - p[0], top[1] - p[1], top[2] - p[2]
            L = math.sqrt(dx * dx + dy * dy + dz * dz)
            sg.location = p
            sg.rotation_euler = (-math.atan2(dy, math.hypot(dx, dz)), math.atan2(dx, dz), 0)
            sg.scale = (1, 1, L)
    for k, b in enumerate(S.balls):
        b.location = pos[k]
        h = S.heavy[k]
        if h is not None:
            h.location = pos[k]
            K.hide(h, t < reveal_t)
            K.hide(b, t >= reveal_t)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b1(S):
        bench(S, 1)

    def a1(S, u, lt, t):
        if t < T.l0(4):
            K.cam_path(K.seg(t, 0, T.l0(4)), P((0, -2.4, 1.2), 15.5, -18, 36, 28), P((0, -2.4, 1.2), 17.5, -6, 36, 28))
        elif t < T.l0(5):
            K.cam_orbit((0, -2.4, 1.2), 18, -20 + 40 * K.seg(t, T.l0(4), T.l0(5)), 32, 28)
        elif t < T.l0(8):
            K.cam_path(K.seg(t, T.l0(5), T.l0(8)), P((0, -2.4, 1.2), 17.5, -8, 36, 28), P((0, -2.4, 1.2), 17, 6, 36, 28))
        else:
            K.cam_path(K.seg(t, T.l0(8), T.l0(13)), P((0, -2.4, 1.2), 17.5, 6, 36, 28), P((0, -2.4, 1.2), 17, -8, 36, 28))
        bench_state(S, T, t, 1, T.w(11, 4))
    add(0.0, b1, a1, "bench", ROOM)
    add(T.l0(4), b1, a1, "pause", DARK)
    add(T.l0(5), b1, a1, "naive", ROOM)
    add(T.l0(8), b1, a1, "trick", ROOM)

    def b2(S):
        bench(S, 2)

    def a2(S, u, lt, t):
        K.cam_path(K.seg(t, T.l0(13), T.l1(15)), P((0, -2.4, 1.2), 17.5, 0, 36, 28), P((0, -2.4, 1.2), 17, 6, 36, 28))
        bench_state(S, T, t, 2, T.w(14, 2))
    add(T.l0(13), b2, a2, "case2", ROOM2)

    def bt(S):
        K.box("ground", (0, 0, -0.3), (120, 120, 0.6), "sand")
        K.box("pad", (0, 0, 0.05), (8, 8, 0.1), "conc_d")
        K.cyl("ring", (0, 0, 0.11), 2.6, 0.02, "yellow", verts=32)
        S.rk = K.empty("rk", (0, 0, 9.0))
        K.cyl("rk_b", (0, 0, 0), 0.6, 8.0, "white", parent=S.rk)
        K.cyl("rk_e", (0, 0, -4.3), 0.5, 0.6, "dark", parent=S.rk, r2=0.6)
        for j in range(4):
            a = math.pi / 4 + j * math.pi / 2
            K.cyl_between("leg%d" % j, (0.5 * math.cos(a), 0.5 * math.sin(a), -3.4),
                          (1.6 * math.cos(a), 1.6 * math.sin(a), -4.6), 0.1, "dark", parent=S.rk)
        S.flame = K.cyl("flame", (0, 0, -5.2), 0.45, 1.4, "orange", parent=S.rk, r2=0.05)
        S.anchors.update(rk=(0, 0, 14.0))

    def at(S, u, lt, t):
        K.cam_path(u, P((0, 0, 5.0), 24, -16, 10, 28), P((0, 0, 4.5), 22, -4, 8, 28))
        S.rk.location = (0, 0, 9.0 - 4.6 * K.ease_out(u))
        S.flame.scale = (1, 1, 0.8 + 0.3 * math.sin(30 * t))
    add(T.w(16, 4), bt, at, "teaser", DAY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 1), text="أيها الأثقل؟", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(0, 1), t1=T.l1(0) + 0.1, text="8", anchor="table", dy=-70, size=120, bg=W_)
    add(type="emoji", t0=T.w(1, 3), t1=T.l1(1) + 0.1, code="2753", anchor="table", dy=-80, size=120)
    add(type="emoji", t0=T.w(2, 1), t1=T.l1(2) + 0.1, code="2696_fe0f", anchor="beam", dy=-80, size=130)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="وزنتان فقط", x=0.5, y=0.13, size=105, bg=Y_)
    add(type="emoji", t0=T.l0(4), t1=T.l1(4) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(5, 6), t1=T.l1(5) + 0.1, text="4 / 4", anchor="beam", dy=-90, size=100, bg=W_)
    for j in range(3):
        add(type="card", t0=T.w(6, 3) + 0.25 * j, t1=T.l1(6) + 0.1, text=str(j + 1), x=0.32 + 0.18 * j, y=0.13,
            size=110, bg=R)
    add(type="card", t0=T.w(7, 6), t1=T.l1(9) + 0.1, text="خارج الميزان", x=0.5, y=0.86, size=85, bg=G_)
    add(type="card", t0=T.w(8, 4), t1=T.l1(8) + 0.1, text="3 / 3", anchor="beam", dy=-90, size=100, bg=W_)
    add(type="card", t0=T.w(9, 1), t1=T.l1(9) + 0.1, text="1", x=0.5, y=0.13, size=120, bg=Y_)
    add(type="card", t0=T.w(10, 2), t1=T.l1(10) + 0.1, text="1 / 1", anchor="beam", dy=-90, size=100, bg=W_)
    add(type="card", t0=T.w(11, 1), t1=T.l1(12) + 0.1, text="2", x=0.5, y=0.13, size=120, bg=Y_)
    add(type="emoji", t0=T.w(11, 4), t1=T.l1(11) + 0.1, code="2705", anchor="hv_a", dy=-80, size=110)
    add(type="card", t0=T.w(12, 3), t1=T.l1(12) + 0.1, text="فورا", x=0.5, y=0.86, size=100, bg=G_)
    add(type="card", t0=T.l0(13), t1=T.l1(13) + 0.1, text="3 = 3", anchor="beam", dy=-90, size=100, bg=W_)
    add(type="card", t0=T.w(13, 7), t1=T.l1(13) + 0.1, text="خارج الميزان", x=0.5, y=0.86, size=85, bg=G_)
    add(type="card", t0=T.w(14, 2), t1=T.l1(14) + 0.1, text="2", x=0.5, y=0.13, size=120, bg=Y_)
    add(type="emoji", t0=T.w(15, 4), t1=T.l1(15) + 0.1, code="1f4a1", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.l0(16), t1=T.w(16, 4), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y_)
    add(type="emoji", t0=T.l0(16) + 0.1, t1=T.w(16, 4), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(16, 4), t1=T.l1(16) + 0.6, text="غدا: الصاروخ يعود", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1), ("pop", T.w(0, 1)), ("tick", T.w(1, 3)), ("ding", T.w(2, 1)), ("pop", T.w(3, 2)),
            ("sting", T.l0(4)), ("stamp", T.l0(5)), ("whoosh", T.w(5, 3), -8), ("clang", T.w(5, 6) + 0.2, -6),
            ("tick", T.w(6, 3)), ("tick", T.w(6, 3) + 0.25), ("groan", T.w(6, 3) + 0.5, -8), ("whoosh", T.l0(7), -8),
            ("whoosh", T.w(8, 1), -8), ("clang", T.w(9, 1), -6), ("whoosh", T.w(10, 0), -8), ("ding", T.w(11, 1)),
            ("ding", T.w(11, 4)), ("whoosh", T.l0(13), -6), ("whoosh", T.l0(14), -8), ("clang", T.w(14, 1), -6),
            ("ding", T.w(14, 2)), ("ding", T.l0(16)), ("whoosh", T.w(16, 4), -6)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled during the pause; a stop before the trick; lifted when the heavy ball is found."""
    return [("muffle", T.l0(4), T.l1(4)), ("cut", T.l1(6), T.l0(7)), ("lift", T.w(11, 4), T.l1(11))]
