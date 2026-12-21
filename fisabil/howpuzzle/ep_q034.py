"""FS-Q034 «لغز وزن الطوبة» — a brick weighs one kilogram and half a brick.

B = 1 + B/2. Put a whole brick on one pan and 1 kg + half a brick on the other: they balance. Take half a brick
off each pan: half a brick balances 1 kg, so the brick is 2 kg (the usual answer is 1.5 kg).

Balance on a table, camera on -y; left pan = the brick, right pan = the other side of the sentence.
"""
import math

try:
    import kit3d as K
    import fbk as F
except ImportError:      # post.py imports this file outside Blender
    K = F = None

HIGHLIGHT = ["الطوبة", "كيلوغرام", "نصف", "الميزان", "نزيل", "كيلوغرامان", "معادلة", "الثلاجة"]

WARM = {"bg": "grad:fff0c8:ffd0e0", "clouds": False, "vignette": 0.25}
SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
KITCHEN = {"bg": "grad:e8fff4:cde3ff", "clouds": False, "vignette": 0.25}

HB = 0.75     # half-brick length


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def scene(S):
        K.box("table", (0, 0, -0.15), (11, 4, 0.3), "wood_d")
        S.bal, S.beam, S.pans = F.balance("bal", (0, 0, 0), s=1.15)
        lp, rp = S.pans[0][1], S.pans[1][1]
        # left pan: the whole brick = two halves A + B; right pan: 1 kg + half brick C (+ extras for the guesses)
        S.A = F.brick("A", (-HB / 2, 0, 0.06), half=True, parent=lp)
        S.B = F.brick("B", (HB / 2 + 0.01, 0, 0.06), half=True, parent=lp)
        S.kg1 = F.weight("kg1", (-0.35, 0, 0.06), parent=rp, s=0.8)
        S.C = F.brick("C", (0.42, 0, 0.06), half=True, parent=rp)
        S.kg2 = F.weight("kg2", (0.45, 0, 0.06), parent=rp, s=0.8)
        S.kgh = F.weight("kgh", (0.42, 0, 0.06), parent=rp, s=0.55, label="", m="steel_d")
        S.cut = K.box("cutline", (0, -0.37, 0.3), (0.04, 0.02, 0.55), "yellow", parent=lp)
        S.anchors.update(left=(-2.55, 0, 3.4), right=(2.55, 0, 3.4), beam=(0, 0, 4.4))

    def setup(S, t, a=0.0, B=True, C=True, kg2=False, kgh=False, lift=0.0, cut=False):
        F.tilt(S.beam, S.pans, a)
        K.hide(S.B, not B)
        K.hide(S.C, not C)
        K.hide(S.kg2, not kg2)
        K.hide(S.kgh, not kgh)
        K.hide(S.cut, not cut)
        S.B.location.z = 0.06 + lift
        S.C.location.z = 0.06 + lift

    def a0(S, u, lt, t):
        setup(S, t, a=0.0, cut=t >= T.w(0, 3))
        K.cam_orbit((0, 0, 2.6), 15.5 - 2.5 * u, -14 + 10 * u, 10, 28)
    add(0.0, scene, a0, "hook", WARM)

    def ap(S, u, lt, t):
        setup(S, t)
        K.cam_orbit((0, 0, 2.6), 15.0, -30 + 60 * u, 14, 28)
    add(T.l0(2), scene, ap, "pause", DARK)

    # the guess: 1.5 kg against the brick -> the brick side goes down
    def a1(S, u, lt, t):
        g = K.ease(K.seg(t, T.w(3, 3), T.w(3, 3) + 0.8))
        setup(S, t, a=-0.16 * g, C=False, kgh=True)
        K.cam_orbit((0, 0, 2.6), 13.5 - 1.0 * u, -10 + 8 * u, 10, 28)
    add(T.l0(3), scene, a1, "guess", WARM)

    # the honest balance: brick against 1 kg + half a brick
    def a2(S, u, lt, t):
        tr = T.w(7, 2)
        lift = 1.2 * K.ease(K.seg(t, tr, tr + 0.8))
        gone = t >= tr + 0.8
        setup(S, t, a=0.0, B=not gone, C=not gone, lift=lift, cut=t >= T.l0(6))
        if t < T.l0(6):
            K.cam_orbit((0, 0, 2.6), 14.0, -6 + 4 * u, 10, 28)
        elif t < T.l0(8):
            f = K.ease(K.seg(t, T.l0(6), T.l0(6) + 0.8))
            K.cam_path(f, dict(target=(0, 0, 2.6), dist=14.0, yaw=-4, pitch=10, lens=28),
                       dict(target=(2.2, 0, 2.6), dist=8.5, yaw=10, pitch=14, lens=28))
        else:
            f = K.ease(K.seg(t, T.l0(8), T.l0(8) + 1.0))
            K.cam_path(f, dict(target=(2.2, 0, 2.6), dist=8.5, yaw=10, pitch=14, lens=28),
                       dict(target=(0, 0, 2.4), dist=14.0, yaw=-4, pitch=8, lens=28))
    add(T.l0(5), scene, a2, "balance", SOFT)

    # the whole brick = two kilograms
    def a3(S, u, lt, t):
        f = K.ease(K.seg(t, T.l0(10), T.w(10, 1)))
        setup(S, t, a=0.0, B=t >= T.l0(10), C=False, kg2=t >= T.l0(10), lift=0.8 * (1 - f))
        S.kg2.location.z = 0.06 + 0.8 * (1 - f)
        if t < T.l0(11):
            K.cam_orbit((0, 0, 2.5), 13.0 + 1.0 * u, -8 - 6 * u, 10, 28)
        else:
            K.cam_orbit((0, 0, 2.4), 14.5, -14 + 12 * K.seg(t, T.l0(11), T.l1(11)), 10, 28)
    add(T.l0(9), scene, a3, "answer", WARM)

    # ---------------- teaser: a fridge, warm at the back ----------------
    def bt(S):
        K.box("floor", (0, 0, -0.1), (30, 30, 0.2), "wood")
        K.box("wall", (0, 1.6, 3.0), (30, 0.2, 6.0), "cream")
        S.fr, S.door = F.fridge("fr", (0, 0, 0))
        S.anchors.update(fridge=(0, 0, 4.2))

    def at(S, u, lt, t):
        S.door.rotation_euler = (0, 0, -1.2 * K.ease(K.seg(t, T.w(12, 4) + 0.3, T.w(12, 4) + 1.3)))
        K.cam_orbit((0, 0, 1.9), 10.5, -20 + 10 * u, 8, 28)
    add(T.w(12, 4), bt, at, "teaser", KITCHEN)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="كيلوغرام ونصف طوبة", x=0.5, y=0.12, size=105, fill=Y_)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="ما وزن الطوبة؟", x=0.5, y=0.13, size=110, bg=W_)
    add(type="emoji", t0=T.l0(2), t1=T.l1(2) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(2, 2), t1=T.l1(2) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(3, 2), t1=T.l1(4) + 0.1, text="كيلوغرام ونصف", x=0.5, y=0.13, size=105, bg=W_)
    add(type="emoji", t0=T.w(4, 1), t1=T.l1(4) + 0.1, code="274c", x=0.5, y=0.24, size=130)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="كيلوغرام ونصف طوبة", x=0.66, y=0.27, size=74, bg=W_)
    add(type="card", t0=T.l0(5), t1=T.l1(6) + 0.1, text="الطوبة", x=0.25, y=0.34, size=90, bg=Y_)
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="نزيل نصف طوبة", x=0.5, y=0.13, size=100, bg=R)
    add(type="card", t0=T.w(9, 1), t1=T.l1(9) + 0.1, text="نصف الطوبة كيلوغرام", x=0.5, y=0.13, size=86, bg=Y_)
    add(type="card", t0=T.w(10, 2), t1=T.l1(10) + 0.1, text="كيلوغرامان", x=0.5, y=0.13, size=120, bg=G_)
    add(type="emoji", t0=T.w(10, 2), t1=T.l1(10) + 0.1, code="2705", x=0.5, y=0.24, size=130)
    add(type="card", t0=T.w(11, 7), t1=T.l1(11) + 0.1, text="معادلة", x=0.5, y=0.13, size=120, bg=B)
    add(type="card", t0=T.l0(12), t1=T.w(12, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(12, 4), t1=T.l1(12) + 0.6, text="غدا: الثلاجة والحرارة", x=0.5, y=0.14, size=92, bg=W_)
    return O


def sfx(T):
    return [("pop", 0.1), ("pop", T.w(1, 1)), ("sting", T.l0(2)), ("stamp", T.l0(3)), ("clang", T.w(3, 3) + 0.6, -8),
            ("groan", T.w(4, 1), -10), ("pop", T.l0(5)), ("pop", T.w(6, 2)), ("whoosh", T.w(7, 2), -6),
            ("ding", T.w(9, 1)), ("ding", T.w(10, 2)), ("pop", T.w(11, 7)), ("ding", T.l0(12)),
            ("whoosh", T.w(12, 4), -6)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before taking half a brick off each pan; lift at two kilograms."""
    return [("muffle", T.l0(2), T.l1(2)), ("cut", T.l0(7) - 0.5, T.l0(7)), ("lift", T.l0(10), T.l1(10))]
