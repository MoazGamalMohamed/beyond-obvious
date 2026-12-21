"""FS-Q046 «لغز مجموع الأعداد حتى المئة» — 1 + 2 + ... + 100 = 5050 (the young Gauss story).

Write the numbers 1..100 and under them 100..1: every column adds to 101, there are 100 columns, so twice the
sum is 10100 and the sum is 5050. The picture proof: a staircase of 1..N cubes and the same staircase turned
upside down fit together into an N x (N+1) rectangle; the staircase is half of it. Model uses N = 10 columns.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["مجموع", "حاسبة", "بالترتيب", "طويل", "جاوس", "دقيقة", "بالعكس", "المتقابلين", "عمود", "مئة",
             "مرتين", "النصف", "خمسين", "المظلة"]

ROOM = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
WARM = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}
SKY = {"bg": "grad:9ad8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
N = 10
CS = 0.9          # cube size
X0 = -(N - 1) / 2.0


def stairs(S):
    """S.a[k] = column k of the up staircase (k+1 cubes), S.b[k] = column k of the down staircase (N-k cubes)."""
    S.a, S.b = [], []
    for k in range(N):
        ca = [K.box("a%d_%d" % (k, j), (0, 0, CS / 2 + j), (CS, CS, CS), "yellow" if j % 2 == 0 else "orange")
              for j in range(k + 1)]
        g = K.empty("A%d" % k, (X0 + k, 0, 0))
        o = K.join(ca, "colA%d" % k)
        o.parent = g
        S.a.append(g)
        cb = [K.box("b%d_%d" % (k, j), (0, 0, CS / 2 + j), (CS, CS, CS), "blue" if j % 2 == 0 else "teal")
              for j in range(N - k)]
        g2 = K.empty("B%d" % k, (X0 + k, 0, 0))
        o2 = K.join(cb, "colB%d" % k)
        o2.parent = g2
        S.b.append(g2)
    K.box("table", (0, 0, -0.2), (16, 6, 0.4), "wood_d")
    S.ring = K.torus("ring", (0, -0.6, 0), 0.6, 0.06, "white", rot=(math.pi / 2, 0, 0), seg=24, rseg=6)


def place(S, grow_a=1.0, grow_b=0.0, b_on_top=0.0, b_side=1.0, ring=None):
    """grow_a/grow_b: 0..1 how many columns are shown (left to right); b_on_top: 0 = B stands beside A (to the
    right, upright, as written under it), 1 = B flipped and stacked on top of A (the rectangle)."""
    for k in range(N):
        sa = K.clamp(grow_a * N - k)
        S.a[k].scale = (1, 1, max(0.02, sa))
        K.hide(S.a[k], sa <= 0.0)
        sb = K.clamp(grow_b * N - k)
        f = K.ease(b_on_top)
        # beside: B column k in a second row behind (y = +1.6); on top: flipped on top of A column k
        top = (k + 1) * 1.0 + (N - k) * 1.0
        x = X0 + k
        y = 1.6 * (1 - f) * b_side
        z = top * f
        S.b[k].location = (x, y, z)
        S.b[k].rotation_euler = (math.pi * f, 0, 0)
        S.b[k].scale = (1, 1, max(0.02, sb))
        K.hide(S.b[k], sb <= 0.0)
    if ring is None:
        K.hide(S.ring, True)
    else:
        K.hide(S.ring, False)
        S.ring.location = (X0 + ring, -0.6, (N + 1) / 2.0)
        S.ring.scale = (0.9, 1, (N + 1) * 0.62)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def cam(u, d=19.0, z=5.2, yaw=-14, pitch=10):
        K.cam_orbit((0, 0.6, z), d, yaw + 8 * u, pitch, 28)

    # ---------------- question: the staircase 1, 2, 3 ... ----------------
    def b0(S):
        stairs(S)

    def a0(S, u, lt, t):
        place(S, grow_a=0.3 + 0.7 * K.seg(t, 0.0, T.l1(0)))
        cam(u, 24.0, 3.6)
    add(0.0, b0, a0, "ask", ROOM)

    def ap(S, u, lt, t):
        place(S)
        K.cam_orbit((0, 0.6, 3.6), 24.0, -30 + 60 * u, 12, 28)
    add(T.l0(2), b0, ap, "pause", DARK)

    # ---------------- adding in order: the long way ----------------
    def b1(S):
        stairs(S)
        S.kid = K.Bean("kid", (-7.2, -1.8, 0), body="orange", h=1.4, rot=math.radians(20))

    def a1(S, u, lt, t):
        g = K.seg(t, T.l0(3), T.l1(4))
        place(S, grow_a=0.05 + 0.45 * g)
        S.kid.pose(t, brow=-0.6 if t > T.l0(4) else 0.0, talk=0.6, arms=(0.4, 0.2))
        cam(u, 24.0, 3.4)
    add(T.l0(3), b1, a1, "slow", ROOM)

    # ---------------- young Gauss at the board ----------------
    def b2(S):
        K.box("board", (0, 0.6, 3.2), (9.0, 0.2, 4.4), "dark")
        K.box("frame", (0, 0.72, 3.2), (9.5, 0.1, 4.9), "wood")
        K.box("floor", (0, 0, -0.1), (20, 12, 0.2), "wood_d")
        S.gauss = K.Bean("gauss", (-2.6, -1.6, 0), body="navy", h=1.5, rot=math.radians(15))
        S.teacher = K.Bean("teacher", (3.0, -1.4, 0), body="purple", h=2.0, beard=True, rot=math.radians(-20))
        S.anchors.update(board=(0, 0, 5.8), gauss=(-2.6, -1.6, 2.4))

    def a2(S, u, lt, t):
        S.gauss.pose(t, hop=0.2 if t > T.w(5, 4) else 0.0, arms=(1.4, 0.3), brow=0.6)
        S.teacher.pose(t, brow=0.9 if t > T.w(5, 4) else 0.0, mouth=0.6 if t > T.w(5, 5) else 0.0)
        K.cam_orbit((0, 0, 2.8), 18.0, -10 + 8 * u, 8, 28)
    add(T.l0(5), b2, a2, "gauss", WARM)

    # ---------------- write it forwards and backwards; every pair makes one column ----------------
    def a3(S, u, lt, t):
        ga = K.seg(t, T.l0(6), T.l1(6))
        gb = K.seg(t, T.l0(7), T.l1(7))
        top = K.seg(t, T.l0(8), T.l1(8))
        ring = None
        if T.l0(9) <= t < T.l0(10):
            ring = min(N - 1, int((t - T.l0(9)) / max(0.1, (T.l1(9) - T.l0(9)) / N)))
        place(S, grow_a=ga, grow_b=gb, b_on_top=top, ring=ring)
        cam(u, 27.0, 5.6, -12, 8)
    add(T.l0(6), b0, a3, "pairs", ROOM)

    # ---------------- 100 columns of 101: twice the sum; take half ----------------
    def a4(S, u, lt, t):
        split = K.ease(K.seg(t, T.l0(12), T.l0(12) + 1.2))
        place(S, grow_a=1.0, grow_b=1.0, b_on_top=1.0)
        for k in range(N):
            S.b[k].location.x = X0 + k - 1.2 * split
            S.b[k].location.y = -1.0 * split
            S.b[k].location.z = ((k + 1) + (N - k)) * 1.0 + 2.8 * split
        cam(u, 30.0, 7.0, -24, 8)
    add(T.l0(10), b0, a4, "half", ROOM)

    # ---------------- teaser: a parachute over the clouds ----------------
    def bt(S):
        S.chute = K.empty("chute", (0, 0, 0))
        K.sphere("cap", (0, 0, 4.8), 3.0, "red", parent=S.chute, scale=(1, 1, 0.45), seg=24, rings=12)
        for k in range(8):
            a = 2 * math.pi * k / 8
            K.cyl_between("ln%d" % k, (2.9 * math.cos(a), 2.9 * math.sin(a), 4.6), (0, 0, 0.9), 0.025, "white",
                          parent=S.chute)
        K.Bean("jumper", (0, 0, -0.2), body="yellow", h=1.2, parent=S.chute)
        for k in range(6):
            PR.cloud_puff("cl%d" % k, (-8 + 3.2 * k, 6 + 2 * (k % 2), -4 - 2 * (k % 3)), s=1.6)

    def at(S, u, lt, t):
        S.chute.location = (0, 0, 2.0 - 1.5 * u)
        S.chute.rotation_euler = (0.06 * math.sin(2 * t), 0, 0.3 * t)
        K.cam_orbit((0, 0, 3.0), 19.0, -12 + 8 * u, 6, 28)
    add(T.w(14, 4), bt, at, "teaser", SKY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="مجموع الأعداد من 1 إلى 100", x=0.5, y=0.12, size=90, fill=Y_)
    add(type="card", t0=T.w(1, 2), t1=T.l1(1) + 0.1, text="ليس معك حاسبة", x=0.5, y=0.13, size=95, bg=W_)
    add(type="emoji", t0=T.l0(2), t1=T.l1(2) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(2, 2), t1=T.l1(2) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(3, 4), t1=T.l1(3) + 0.1, text="بالترتيب", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="طويل", x=0.5, y=0.13, size=120, bg=R)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="جاوس", anchor="gauss", dy=-60, size=105, bg=Y_)
    add(type="card", t0=T.w(5, 6), t1=T.l1(5) + 0.1, text="في دقيقة", anchor="board", dy=-40, size=100, bg=W_)
    add(type="card", t0=T.l0(6), t1=T.l1(6) + 0.1, text="من 1 إلى 100", x=0.5, y=0.13, size=100, bg=Y_)
    add(type="card", t0=T.l0(7), t1=T.l1(7) + 0.1, text="من 100 إلى 1", x=0.5, y=0.13, size=100, bg=B)
    add(type="card", t0=T.w(8, 1), t1=T.l1(8) + 0.1, text="العددان المتقابلان", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(9, 3), t1=T.l1(9) + 0.1, text="101", x=0.5, y=0.13, size=130, bg=G_)
    add(type="card", t0=T.w(10, 2), t1=T.l1(10) + 0.1, text="100 عمود", x=0.5, y=0.13, size=115, bg=W_)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="10100", x=0.5, y=0.13, size=125, bg=Y_)
    add(type="card", t0=T.w(12, 5), t1=T.l1(12) + 0.1, text="النصف", x=0.5, y=0.13, size=125, bg=W_)
    add(type="card", t0=T.w(13, 1), t1=T.l1(13) + 0.1, text="5050", x=0.5, y=0.13, size=140, bg=G_)
    add(type="emoji", t0=T.w(13, 2), t1=T.l1(13) + 0.1, code="2705", x=0.5, y=0.24, size=120)
    add(type="card", t0=T.l0(14), t1=T.w(14, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="كيف تبطئ المظلة السقوط؟", x=0.5, y=0.14,
        size=86, bg=W_)
    return O


def sfx(T):
    out = [("tick", 0.1), ("pop", T.w(1, 2)), ("sting", T.l0(2)), ("stamp", T.l0(3)), ("tick", T.w(3, 4)),
           ("groan", T.w(4, 2), -10), ("ding", T.w(5, 3)), ("pop", T.l0(6)), ("pop", T.l0(7)),
           ("whoosh", T.l0(8), -6), ("ding", T.w(9, 3)), ("pop", T.w(10, 2)), ("ding", T.w(11, 2)),
           ("whoosh", T.l0(12), -6), ("ding", T.w(13, 1)), ("ding", T.l0(14)), ("whoosh", T.w(14, 4), -6)]
    return out


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before the young Gauss; lift at 5050."""
    return [("muffle", T.l0(2), T.l1(2)), ("cut", T.l0(5) - 0.6, T.l0(5)), ("lift", T.l0(13), T.l1(13))]
