"""FS-Q032 «لغز العملات في الظلام» — 100 coins, 10 show the picture; in the dark, split them into two groups with
the same number of pictures. You may flip any coins.

Answer: take any 10 coins and flip all of them. If your 10 hold k pictures, the other 90 hold 10 - k. After the flip
your 10 hold 10 - k pictures. Equal, whatever k is.

Scene: a 10 x 10 grid of coins; the picture side carries a raised head. In the dark the heads are hidden (all coins
look the same); with the light back, green rings mark every picture facing up. The example uses k = 3, as the script.
"""
import math
import random

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

from ep_h032 import coin

HIGHLIGHT = ["مئة", "عشر", "مظلمه", "مجموعتين", "يتساوى", "تقلب", "مستحيل", "أي", "واقلب", "ثلاث", "سبع",
             "سبعا", "ينجح", "دائما", "مراوح"]

SOFT = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:0c0a1c:24183e", "clouds": False, "vignette": 0.45}
SKY = {"bg": "grad:9ad8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}

PITCH = 1.12
N = 10
TRAY_Y = -8.4


def grid_pos(i):
    r, c = divmod(i, N)
    return ((c - 4.5) * PITCH, (4.5 - r) * PITCH)


def tray_pos(j):
    r, c = divmod(j, 5)
    return ((c - 2) * 1.3, TRAY_Y - 1.3 * r)


# which coins show the picture, and which ten you take (3 of them pictures, as in the script)
_R = random.Random(11)
_ALL = list(range(N * N))
PICS = sorted(_R.sample(_ALL, 10))
TAKE = sorted(_R.sample(PICS, 3) + _R.sample([i for i in _ALL if i not in PICS], 7))


# ============================ wind turbine (teaser of FS-H033) ============================
def turbine(name, loc, h=7.0):
    g = K.empty(name, loc)
    K.cyl(name + "_tower", (0, 0, h / 2), 0.32, h, "white", parent=g, r2=0.18, verts=16)
    K.box(name + "_nac", (0, 0.25, h + 0.1), (0.55, 1.3, 0.5), "white", parent=g, bevel=0.08)
    rot = K.empty(name + "_rotor", (0, -0.5, h + 0.1), parent=g)
    K.sphere(name + "_hub", (0, 0, 0), 0.3, "grey", parent=rot)
    for k in range(3):
        arm = K.empty(name + "_arm%d" % k, (0, 0, 0), parent=rot, rot=(0, 2 * math.pi * k / 3, 0))
        K.poly_prism(name + "_bl%d" % k, [(-0.22, 0.2), (0.22, 0.2), (0.08, 3.6), (-0.04, 3.6)], 0.08, "white",
                     parent=arm)
        K.box(name + "_tip%d" % k, (0.02, 0, 3.4), (0.14, 0.09, 0.3), "red", parent=arm)
    return g, rot


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def scene(S):
        K.box("table", (0, -2.2, -0.15), (14, 22, 0.3), "wood")
        S.coins, S.heads, S.rings = [], [], []
        for i in range(N * N):
            x, y = grid_pos(i)
            c = coin("c%d" % i, (x, y, 0.06), pic_up=i in PICS)
            S.coins.append(c)
            S.heads.append([o for o in c.children if o.name.endswith(("_head", "_ring_b"))])
            S.rings.append(K.torus("rg%d" % i, (x, y, 0.15), 0.56, 0.06, "lime"))
        S.tray = K.box("tray", (0, TRAY_Y - 0.65, 0.01), (7.0, 3.1, 0.04), "wood_d")
        S.frame = K.box("gridmat", (0, 0, 0.005), (11.6, 11.6, 0.03), "wood_d")
        S.anchors.update(grid=(0, 5.6, 0.4), tray=(0, TRAY_Y + 1.0, 0.4), mid=(0, -6.2, 0.4))

    def state(S, t, dark, take_t=None, flip_t=None):
        """coin i: position (grid or tray), its turn (0..1) and whether its picture faces up now."""
        for i, c in enumerate(S.coins):
            x, y = grid_pos(i)
            z, fl = 0.06, 0.0
            if take_t is not None and i in TAKE:
                j = TAKE.index(i)
                u = K.ease(K.seg(t, take_t + 0.12 * j, take_t + 0.12 * j + 0.7))
                tx, ty = tray_pos(j)
                x, y = x + (tx - x) * u, y + (ty - y) * u
                z += 1.2 * math.sin(math.pi * u)
                if flip_t is not None:
                    fl = K.ease(K.seg(t, flip_t + 0.15 * j, flip_t + 0.15 * j + 0.5))
                    z += 0.9 * math.sin(math.pi * fl)
            c.location = (x, y, z)
            up0 = i in PICS
            c.rotation_euler = (math.pi * ((0 if up0 else 1) + fl), 0, 0)
            up = up0 != (fl >= 1.0)
            for o in S.heads[i]:
                K.hide(o, dark)
            r = S.rings[i]
            r.location = (x, y, z + 0.12)
            K.hide(r, dark or not up or (fl > 0 and fl < 1))

    # ---------------- the question ----------------
    def a0(S, u, lt, t):
        state(S, t, dark=t >= T.w(2, 1))
        for i in PICS:
            K.hide(S.rings[i], not (T.w(1, 1) <= t < T.w(2, 1)))
        for i in range(N * N):
            if i not in PICS:
                K.hide(S.rings[i], True)
        K.hide(S.tray, t < T.w(3, 4))
        K.cam_orbit((0, -2.0, 0), 25.0 - 2 * u, -6 + 6 * u, 62, 28)
    add(0.0, scene, a0, "question", SOFT)

    def a2(S, u, lt, t):
        state(S, t, dark=True)
        K.hide(S.tray, t < T.w(3, 4))
        K.cam_orbit((0, -2.0, 0), 23.0, 0 + 4 * u, 62, 28)
    add(T.l0(2), scene, a2, "dark", DARK)

    def ap(S, u, lt, t):
        state(S, t, dark=True)
        K.cam_orbit((0, -2.0, 0), 23.0, 4 - 4 * u, 62, 28)
    add(T.l0(6), scene, ap, "pause", DARK)

    # ---------------- the answer ----------------
    def a8(S, u, lt, t):
        dark = t < T.l0(9)
        state(S, t, dark=dark, take_t=T.w(8, 2), flip_t=T.w(11, 1))
        K.cam_orbit((0, -2.4, 0), 24.0, 2 * u, 62, 28)
    add(T.l0(8), scene, a8, "answer", DARK)

    def a9(S, u, lt, t):
        state(S, t, dark=False, take_t=T.w(8, 2), flip_t=T.w(11, 1))
        K.cam_orbit((0, -2.4, 0), 24.0, 2, 62, 28)
    add(T.l0(9), scene, a9, "light", SOFT)

    # ---------------- teaser: giant wind turbines ----------------
    def bt(S):
        K.box("ground", (0, 0, -0.1), (120, 120, 0.2), "grass")
        S.rotors = []
        for k, (x, y) in enumerate(((-4.0, 6.0), (1.5, 0.0), (7.0, 9.0))):
            _, r = turbine("wt%d" % k, (x, y, 0), h=7.0 + 0.6 * k)
            S.rotors.append(r)
        S.anchors.update(wt=(1.5, 0, 12.0))

    def at(S, u, lt, t):
        for k, r in enumerate(S.rotors):
            r.rotation_euler = (0, 1.4 * t + 0.7 * k, 0)
        K.cam_orbit((1.5, 0, 5.0), 24.0 - 2 * u, -18 + 8 * u, 8, 28)
    add(T.w(13, 7), bt, at, "teaser", SKY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 2), text="يتساوى عدد الصور؟", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="card", t0=T.w(0, 2), t1=T.l1(0) + 0.1, text="مئة قطعة نقود", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="عشر قطع صورتها من فوق", x=0.5, y=0.13, size=85, bg=G_)
    add(type="card", t0=T.w(2, 1), t1=T.l1(2) + 0.1, text="مظلم", x=0.5, y=0.13, size=120, bg=W_)
    add(type="card", t0=T.w(3, 4), t1=T.l1(3) + 0.1, text="مجموعتين", x=0.5, y=0.13, size=115, bg=Y_)
    add(type="card", t0=T.w(4, 2), t1=T.l1(5) + 0.1, text="يتساوى عدد الصور", x=0.5, y=0.13, size=100, bg=G_)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="تقلب ما تشاء", x=0.5, y=0.23, size=100, bg=W_)
    add(type="emoji", t0=T.l0(6), t1=T.l1(6) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="emoji", t0=T.w(7, 5), t1=T.l1(7) + 0.1, code="274c", x=0.5, y=0.12, size=120)
    add(type="card", t0=T.w(7, 5), t1=T.l1(7) + 0.1, text="مستحيل", x=0.5, y=0.22, size=120, bg=R)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="أي عشر قطع", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(8, 5), t1=T.l1(8) + 0.1, text="واقلب جميعها", anchor="mid", dy=0, size=100, bg=W_)
    add(type="card", t0=T.w(9, 3), t1=T.w(11, 7), text="3 صور", anchor="tray", dy=-30, size=105, bg=W_)
    add(type="card", t0=T.w(10, 4), t1=T.l1(11) + 0.1, text="7 صور", anchor="grid", dy=-30, size=105, bg=G_)
    add(type="card", t0=T.w(11, 7), t1=T.l1(11) + 0.1, text="7 صور", anchor="tray", dy=-30, size=105, bg=G_)
    add(type="emoji", t0=T.w(12, 1), t1=T.l1(12) + 0.1, code="2705", x=0.5, y=0.12, size=120)
    add(type="card", t0=T.w(12, 1), t1=T.l1(12) + 0.1, text="ينجح دائما", x=0.5, y=0.22, size=110, bg=G_)
    add(type="card", t0=T.l0(13), t1=T.w(13, 7), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(13, 7), t1=T.l1(13) + 0.6, text="مراوح الرياح العملاقة", anchor="wt", dy=-40, size=95,
        bg=W_)
    return O


def sfx(T):
    return [("riser", 0.1, -12), ("pop", T.w(0, 2)), ("ding", T.w(1, 1)), ("whoosh", T.w(2, 1), -10),
            ("pop", T.w(3, 4)), ("pop", T.w(4, 2)), ("pop", T.w(5, 2)), ("tick", T.l0(6)),
            ("buzz", T.w(7, 5), -8), ("whoosh", T.w(8, 2), -10), ("pop", T.w(8, 5)), ("ding", T.l0(9)),
            ("pop", T.w(9, 3)), ("pop", T.w(10, 4)), ("whoosh", T.w(11, 1), -10), ("ding", T.w(11, 7)),
            ("ding", T.w(12, 1)), ("ding", T.l0(13)), ("whoosh", T.w(13, 7) + 0.4, -10)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before the trick; lift when both sides show seven."""
    return [("muffle", T.l0(6), T.l1(6)), ("cut", T.l1(7), T.l0(8)), ("lift", T.w(11, 7), T.l1(12))]
