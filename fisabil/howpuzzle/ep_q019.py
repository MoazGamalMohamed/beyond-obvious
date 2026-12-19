"""FS-Q019 «لغز المصافحات في الحفلة» — ten people, every pair shakes hands once: 45 handshakes.

Ten times nine (90) counts every handshake twice, once from each side, so the answer is half: 45. In general
n(n-1)/2; with 100 people, 4950 (about five thousand).
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["عشرة", "يتصافحان", "المصافحات", "تسعه", "تسعين", "مضاعف", "تسعة", "الواحده", "مرتين", "اثنين",
             "نصف", "القاعده", "مئة", "آلاف", "النفق"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
ROOM = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}
ROOM2 = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
SEA = {"bg": "grad:7fc8ff:ffe6b8", "clouds": True, "sun": (0.5, -0.6, 0.6)}

N, RC, ZH = 10, 3.6, 1.0
COLS = ["orange", "teal", "pink", "purple", "lime", "red", "blue", "yellow", "green", "navy"]
PAIRS = [(i, j) for i in range(N) for j in range(i + 1, N)]


def seat(k, r=RC):
    a = -math.pi / 2 + 2 * math.pi * k / N
    return a, (r * math.cos(a), r * math.sin(a))


def room(S):
    K.box("floor", (0, 0, -0.3), (60, 60, 0.6), "wood")
    K.cyl("rug", (0, 0, 0.02), 5.4, 0.04, "cream", verts=48)


def guests(S):
    S.g = []
    for k in range(N):
        a, (x, y) = seat(k)
        S.g.append(K.Bean("g%d" % k, (x, y, 0), body=COLS[k], h=0.9, rot=a - math.pi / 2))
    S.anchors.update(g0=(seat(0)[1][0], seat(0)[1][1], 2.2), g1=(seat(1)[1][0], seat(1)[1][1], 2.2), mid=(0, 0, 1.2))


def pair_lines(S):
    """two thin lines per pair, side by side: A is counted by the first person, B by the second."""
    S.la, S.lb = {}, {}
    for i, j in PAIRS:
        pi_, pj = seat(i, RC - 0.55)[1], seat(j, RC - 0.55)[1]
        dx, dy = pj[0] - pi_[0], pj[1] - pi_[1]
        L = math.hypot(dx, dy)
        ox, oy = -dy / L * 0.06, dx / L * 0.06
        S.la[(i, j)] = K.cyl_between("la%d_%d" % (i, j), (pi_[0] + ox, pi_[1] + oy, ZH), (pj[0] + ox, pj[1] + oy, ZH), 0.045, "red")
        S.lb[(i, j)] = K.cyl_between("lb%d_%d" % (i, j), (pi_[0] - ox, pi_[1] - oy, ZH), (pj[0] - ox, pj[1] - oy, ZH), 0.045, "blue")


def owned(k):
    """the lines person k counts: A of pairs where k is first, B of pairs where k is second."""
    return [("a", p) for p in PAIRS if p[0] == k] + [("b", p) for p in PAIRS if p[1] == k]


def show_lines(S, vis):
    """vis(kind, pair) -> bool"""
    for p in PAIRS:
        K.hide(S.la[p], not vis("a", p))
        K.hide(S.lb[p], not vis("b", p))


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b0(S):
        room(S)
        guests(S)
        pair_lines(S)

    def pose_all(S, t, hop=None):
        for k, g in enumerate(S.g):
            g.pose(t + 0.37 * k, hop=(hop(k) if hop else 0.0), arms=(0.35, 0.3), brow=0.3, mouth=0.3)

    def a0(S, u, lt, t):
        th = T.w(1, 3)
        show_lines(S, lambda kind, p: kind == "a" and p == (0, 1) and t >= th)
        pose_all(S, t, lambda k: 0.25 * math.sin(math.pi * K.seg(t, th, th + 0.5)) if k in (0, 1) else 0.0)
        K.cam_orbit((0, 0, 0.6), 20.5 - 1.5 * u, -18 + 26 * u, 42, 28)
    add(0.0, b0, a0, "party", ROOM)

    def ap(S, u, lt, t):
        show_lines(S, lambda kind, p: False)
        pose_all(S, t)
        K.cam_orbit((0, 0, 0.6), 20.0, -40 + 80 * u, 50, 28)
    add(T.l0(3), b0, ap, "pause", DARK)

    def a1(S, u, lt, t):
        t4 = T.w(4, 2)
        turn = [t4 + 0.28 * k for k in range(N)]
        if t < T.l0(7):                                      # everyone counts their nine: ninety lines
            on = set()
            for k in range(N):
                if t >= turn[k]:
                    on.update(owned(k))
            show_lines(S, lambda kind, p: (kind, p) in on)
            active = max([k for k in range(N) if t >= turn[k]] or [-1])
            pose_all(S, t, lambda k: 0.25 * math.sin(math.pi * K.seg(t, turn[k], turn[k] + 0.4)))
        elif t < T.l0(8):                                    # one person: nine
            mine = set(owned(0))
            show_lines(S, lambda kind, p: (kind, p) in mine)
            pose_all(S, t, lambda k: 0.25 * abs(math.sin(5 * t)) if k == 0 else 0.0)
        elif t < T.l0(9):                                    # one handshake, two people
            show_lines(S, lambda kind, p: p == (0, 1))
            pose_all(S, t, lambda k: 0.25 * abs(math.sin(5 * t)) if k in (0, 1) else 0.0)
        else:                                                # all ninety, then half of them go
            tb = T.w(10, 0)
            show_lines(S, lambda kind, p: kind == "a" or t < tb + 0.012 * PAIRS.index(p))
            pose_all(S, t)
        if t < T.l0(7):
            K.cam_orbit((0, 1.2, 0.6), 20.0, -10 + 14 * K.seg(t, T.l0(4), T.l0(7)), 62, 28)
        elif t < T.l0(9):
            K.cam_path(K.seg(t, T.l0(7), T.l0(8)), P((0, -1.2, 0.8), 12.5, -6, 44, 28), P((0.8, -2.0, 1.0), 9.5, 0, 34, 28))
        else:
            K.cam_orbit((0, 1.2, 0.6), 20.0, 6 - 20 * K.seg(t, T.l0(9), T.l1(12)), 64, 28)
    add(T.l0(4), b0, a1, "count", ROOM)

    # a hundred people: about five thousand handshakes
    def b2(S):
        K.box("floor", (0, 0, -0.3), (80, 80, 0.6), "wood")
        n, r = 100, 5.0
        pts = []
        for k in range(n):
            a = 2 * math.pi * k / n
            x, y = r * math.cos(a), r * math.sin(a)
            K.sphere("h%d" % k, (x, y, 0.5), 0.2, COLS[k % len(COLS)], seg=10, rings=6)
            pts.append((0.94 * x, 0.94 * y, 0.5))
        S.web = [K.cyl_between("fan%d" % j, pts[75], pts[j], 0.05, "yellow") for j in range(n) if j != 75]

    def a2(S, u, lt, t):
        for q, w in enumerate(S.web):
            K.hide(w, t < T.w(13, 3) + 0.012 * q)
        K.cam_orbit((0, 1.2, 0.0), 27.0 - 2.0 * u, -6 + 12 * u, 72, 28)
    add(T.l0(13), b2, a2, "hundred", ROOM2)

    # teaser: a tunnel section floats out, pulled by tugs
    def bt(S):
        K.box("sea", (0, 0, -0.5), (300, 300, 1.0), "water")
        S.el = K.empty("el", (0, 0, 0))
        K.box("elb", (0, 0, 0.4), (14.0, 3.6, 2.2), "conc_d", parent=S.el)
        for x in (-7.05, 7.05):
            K.box("bk%d" % (x > 0), (x, 0, 0.4), (0.12, 3.4, 2.0), "red", parent=S.el)
        S.tugs = []
        for k, y in enumerate((-4.5, 4.5)):
            tg = K.empty("tug%d" % k, (12.0, y, 0))
            K.box("th%d" % k, (0, 0, 0.3), (3.0, 1.4, 0.9), "red", parent=tg)
            K.box("tc%d" % k, (-0.3, 0, 1.1), (1.2, 1.0, 0.8), "white", parent=tg)
            S.tugs.append(tg)
            K.cyl_between("rope%d" % k, (7.0, 0.6 * (1 if y > 0 else -1), 0.8), (10.5, y, 0.6), 0.04, "dark")

    def at(S, u, lt, t):
        S.el.location = (2.0 * u, 0, -0.9 * K.ease(K.seg(u, 0.4, 1.0)))
        for k, tg in enumerate(S.tugs):
            tg.location = (12.0 + 2.0 * u, tg.location[1], 0.05 * math.sin(3 * t + k))
        K.cam_orbit((1.0 + 2.0 * u, 0, 0.0), 36.0, -30 + 10 * u, 26, 28)
    add(T.w(14, 4), bt, at, "teaser", SEA)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 2), text="كم مصافحة؟", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(0, 2), t1=T.l1(0) + 0.1, text="10", x=0.5, y=0.13, size=130, bg=W_)
    add(type="emoji", t0=T.w(1, 3), t1=T.l1(1) + 0.1, code="1f91d", x=0.5, y=0.13, size=140)
    add(type="emoji", t0=T.w(2, 1), t1=T.l1(2) + 0.1, code="2753", x=0.5, y=0.13, size=140)
    add(type="emoji", t0=T.l0(3), t1=T.l1(3) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="10 × 9", x=0.5, y=0.13, size=120, bg=W_)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="90", x=0.5, y=0.13, size=130, bg=R)
    add(type="card", t0=T.w(6, 3), t1=T.l1(6) + 0.1, text="× 2", x=0.5, y=0.13, size=120, bg=Y_)
    add(type="card", t0=T.w(7, 3), t1=T.l1(7) + 0.1, text="9", x=0.5, y=0.13, size=130, bg=W_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="1", x=0.5, y=0.13, size=130, bg=Y_)
    add(type="card", t0=T.w(9, 7), t1=T.l1(9) + 0.1, text="× 2", x=0.5, y=0.13, size=120, bg=R)
    add(type="card", t0=T.w(10, 0), t1=T.l1(10) + 0.1, text="90 ÷ 2", x=0.5, y=0.13, size=120, bg=B)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="45", x=0.5, y=0.13, size=140, bg=G_)
    add(type="card", t0=T.w(12, 3), t1=T.l1(12) + 0.1, text="10 × 9 ÷ 2", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.w(13, 1), t1=T.l1(13) + 0.1, text="100", x=0.35, y=0.13, size=120, bg=W_)
    add(type="card", t0=T.w(13, 5), t1=T.l1(13) + 0.1, text="4950", x=0.66, y=0.13, size=120, bg=G_)
    add(type="card", t0=T.l0(14), t1=T.w(14, 4), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y_)
    add(type="emoji", t0=T.l0(14) + 0.1, t1=T.w(14, 4), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="غدا: النفق في قاع البحر", x=0.5, y=0.14, size=90, bg=W_)
    return O


def sfx(T):
    out = [("whoosh", 0.1), ("pop", T.w(0, 2)), ("ding", T.w(1, 3)), ("tick", T.w(2, 1)), ("sting", T.l0(3)),
           ("stamp", T.l0(4))]
    out += [("pop", T.w(4, 2) + 0.28 * k, -12) for k in range(10)]
    out += [("ding", T.w(5, 2)), ("boing", T.w(6, 3)), ("pop", T.w(7, 3)), ("pop", T.w(8, 2)), ("tick", T.w(9, 7)),
            ("whoosh", T.w(10, 0), -6), ("ding", T.w(11, 2)), ("pop", T.w(12, 3)), ("whoosh", T.w(13, 3), -8),
            ("ding", T.w(13, 5)), ("ding", T.l0(14)), ("splash", T.w(14, 4), -10)]
    return out


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled during the pause; a stop before 'but this answer is doubled'; lifted at 45."""
    return [("muffle", T.l0(3), T.l1(3)), ("cut", T.l1(5), T.l0(6)), ("lift", T.w(11, 2), T.l1(11))]
