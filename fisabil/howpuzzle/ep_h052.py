"""FS-H052 «كيف يقف برج العرب على الرمل» — friction piles (last episode of the season, Mar 31).

The Burj Al Arab stands on an artificial island about 280 m off the Dubai shore. There is no bedrock within reach,
only deep sea sand, so the tower sits on about 230 concrete piles some 40 to 45 m long that never touch rock: they
hold by skin friction, the grip of the packed sand on their surfaces. The longer the pile, the larger the contact
area and the more load it carries; the piles share the tower's weight. A ring of large concrete armour units and
rocks around the island breaks the waves.

Scenes: outside views at 1 unit = 10 m; the cut-away under the island at 1 unit = 5 m (camera on -y, z up).
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["العملاق", "الرمل", "برج", "العرب", "صخور", "يغوص", "مئتي", "أربعين", "تصل", "يمسكها", "يحتك",
             "التلامس", "الثبات", "تتعاون", "الأمواج", "التعليقات"]

SEA = {"bg": "grad:7fd0ff:fff2d0", "clouds": True, "sun": (0.5, -0.6, 0.6)}
CUT = {"bg": "grad:bfe8ff:f4e6c8", "clouds": False, "vignette": 0.25}
GOLD = {"bg": "grad:ff9a5a:ffe0a0", "clouds": True, "sun": (-0.4, -0.7, 0.35)}

SAIL = [(0.0, 0.0), (11.5, 0.0), (10.9, 6.0), (9.4, 13.0), (7.0, 19.5), (4.0, 25.0), (1.4, 29.2), (0.0, 30.0)]
N_ROW = 10                 # piles in the cut-away row
PX = 0.95                  # their spacing
TIP = -8.0                 # pile tip (40 m below the cap at 1 u = 5 m)
ROCK = -12.0               # top of the rock, far below the tips


def burj(name, loc=(0, 0, 0), s=1.0, rot=0.0):
    """sail-shaped tower facing -y: white sail, glass core, steel legs and curved front frame, helipad, spire."""
    g = K.empty(name, loc, rot=(0, 0, rot), scale=s)
    K.poly_prism(name + "_sail", SAIL, 4.6, "white", loc=(0, 0, 0), parent=g)
    K.box(name + "_core", (-0.7, 0, 14.5), (1.6, 3.6, 29.0), "glassb", parent=g)
    legs, frame = [], []
    for sd in (-1, 1):
        legs.append(K.cyl_between(name + "_leg%d" % sd, (-1.6, sd * 2.6, 0), (-0.4, sd * 2.6, 31.0), 0.35, "white",
                                  parent=g, verts=12))
        for (x0, z0), (x1, z1) in zip(SAIL[1:-1], SAIL[2:]):
            frame.append(K.cyl_between(name + "_f%d_%d" % (sd, len(frame)), (x0 + 0.3, sd * 2.5, z0),
                                       (x1 + 0.3, sd * 2.5, z1), 0.28, "grey", parent=g, verts=10))
        for zb in (6.0, 13.0, 19.5):
            xf = [p for p in SAIL if abs(p[1] - zb) < 0.6][0][0]
            frame.append(K.cyl_between(name + "_b%d_%d" % (sd, len(frame)), (-1.2, sd * 2.6, zb),
                                       (xf + 0.3, sd * 2.5, zb), 0.16, "grey", parent=g, verts=8))
    K.join(legs, name + "_legs")
    K.join(frame, name + "_frame")
    K.cyl(name + "_pad", (-3.4, 0, 24.0), 2.2, 0.25, "gold", parent=g, verts=32)
    K.cyl_between(name + "_padarm", (-3.4, 0, 23.8), (-0.8, 0, 22.0), 0.25, "grey", parent=g, verts=8)
    K.cyl(name + "_spire", (-0.4, 0, 33.0), 0.18, 4.0, "white", parent=g, verts=10, r2=0.05)
    return g


def island(S, rocks=True):
    K.box("sea", (0, 0, -0.5), (500, 500, 1.0), "water")
    K.cyl("isl", (2.0, 0, 0.0), 8.0, 1.2, "sand", verts=48)
    S.isl_rocks = []
    if rocks:
        for k in range(30):
            a = 2 * math.pi * k / 30
            S.isl_rocks.append(K.rock("ar%d" % k, (2.0 + 8.3 * math.cos(a), 8.3 * math.sin(a), 0.3), 0.85,
                                      "stone" if k % 2 else "concrete", seed=k))
        K.join(S.isl_rocks, "armour")
    K.box("causeway", (-30.0, 0, 0.25), (44.0, 1.6, 0.5), "concrete")
    K.box("shore", (-60.0, 0, 0.2), (30.0, 120.0, 0.6), "sand_d")


def section(S, piles=True):
    """cut-away under the island: rock far down, deep sand, sea at the sides, pile cap and tower base above."""
    K.box("rockbed", (0, 2.0, ROCK - 2.0), (16.0, 4.0, 4.0), "rockbed")
    K.box("deep_sand", (0, 2.0, (ROCK - 1.4) / 2), (16.0, 4.0, -1.4 - ROCK), "sand_d")
    K.box("fill", (0, 2.0, -0.4), (10.6, 4.0, 2.0), "sand")
    for sd in (-1, 1):
        K.box("sea%d" % sd, (sd * 6.65, 2.0, -0.7), (2.7, 4.0, 1.4), "water")
    K.box("cap", (0, 1.5, 0.9), (10.0, 3.6, 0.6), "concrete")
    S.tower = burj("tw", (2.8, 1.8, 1.2), s=0.5)
    S.piles = []
    if piles:
        for k in range(N_ROW):
            x = (k - (N_ROW - 1) / 2) * PX
            S.piles.append(K.cyl("pile%d" % k, (x, 0.0, (0.6 + TIP) / 2), 0.17, 0.6 - TIP, "grey", verts=16))
    S.anchors.update(sand=(-3.5, 0, -6.0), rock=(0, 0, ROCK - 1.0), cap=(0, 0, 1.4), piles=(0, 0, -3.5),
                     tip=(0.5 * PX, 0, TIP), tower=(1.0, 0, 6.0))


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: the sail tower standing in the sea ----------------
    def b0(S):
        island(S)
        burj("burj", (2.6, 0, 0.6), s=1.0)
        S.anchors.update(tower=(4.0, 0, 33.0), isl=(2.0, -8.0, 1.0))

    def a0(S, u, lt, t):
        K.cam_orbit((3.0, 0, 15.0), 92.0 - 10.0 * u, -40 + 22 * u, 12, 28)
    add(0.0, b0, a0, "hook", SEA)

    # ---------------- under the island: sand, no rock; the heavy tower ----------------
    def b1(S):
        section(S, piles=False)
        S.load = PR.arrow3d("load", (2.0, -1.4, 8.5), (2.0, -1.4, 2.0), "red", r=0.28, head=0.9)

    def a1(S, u, lt, t):
        heavy = t >= T.w(3, 2)
        K.hide(S.load, not heavy)
        S.tower.location.z = 1.2 - (0.06 * abs(math.sin(9 * t)) if heavy else 0.0)
        K.cam_orbit((0.6, 0, -0.8), 26.0, -6 + 6 * u, 4, 28)
    add(T.l0(2), b1, a1, "under", CUT)

    # ---------------- more than two hundred piles driven into the island ----------------
    def b2(S):
        K.box("sea", (0, 0, -0.5), (300, 300, 1.0), "water")
        K.cyl("isl", (0, 0, 0.0), 8.0, 1.2, "sand", verts=48)
        S.grid = []
        for i in range(15):
            for j in range(15):
                x, y = (i - 7) * 0.8, (j - 7) * 0.8
                if x * x + y * y < 6.3 ** 2:
                    S.grid.append(K.cyl("gp%d_%d" % (i, j), (x, y, 1.6), 0.14, 2.0, "grey", verts=10))
        S.anchors.update(field=(0, 0, 3.4))

    def a2(S, u, lt, t):
        n = len(S.grid)
        for k, p in enumerate(S.grid):
            tk = T.l0(4) + (T.w(4, 4) - T.l0(4)) * k / n
            f = K.ease_out(K.seg(t, tk, tk + 0.35))
            p.location.z = 6.0 - 4.4 * f
            K.hide(p, t < tk)
        K.cam_orbit((0, 0, 0.8), 30.0 - 3.0 * u, -30 + 16 * u, 44, 28)
    add(T.l0(4), b2, a2, "field", SEA)

    # ---------------- the cut-away with piles: forty metres, not reaching the rock ----------------
    def b3(S):
        section(S)
        x = 0.5 * PX + 0.55
        S.len_arr = [PR.arrow3d("lenA", (x, -0.6, -3.7), (x, -0.6, 0.55), "yellow", r=0.13, head=0.45),
                     PR.arrow3d("lenB", (x, -0.6, -3.7), (x, -0.6, TIP + 0.05), "yellow", r=0.13, head=0.45)]
        S.gap_arr = [PR.arrow3d("gapA", (x, -0.6, (TIP + ROCK) / 2), (x, -0.6, TIP - 0.05), "pink", r=0.13, head=0.45),
                     PR.arrow3d("gapB", (x, -0.6, (TIP + ROCK) / 2), (x, -0.6, ROCK + 0.05), "pink", r=0.13,
                                head=0.45)]
        S.anchors.update(len=(x + 0.4, 0, -3.7), gap=(x + 0.4, 0, (TIP + ROCK) / 2))

    def a3(S, u, lt, t):
        for a in S.len_arr:
            K.hide(a, not (T.w(5, 2) <= t < T.l0(6)))
        for a in S.gap_arr:
            K.hide(a, t < T.w(6, 2))
        K.cam_orbit((0, 0, -5.2), 25.0, -6 + 6 * u, 3, 28)
    add(T.l0(5), b3, a3, "piles", CUT)

    # ---------------- close-up: sand grips the pile; longer pile, more contact ----------------
    def b4(S):
        K.box("sandback", (0, 1.4, -4.0), (7.0, 1.6, 10.0), "sand_d")
        S.pile = K.cyl("bigpile", (0, 0, 0), 0.6, 1.0, "grey", verts=32)
        S.grains = []
        k = 0
        for row in range(14):
            for sd in (-1, 1):
                for c in range(2):
                    x = sd * (0.85 + 0.42 * c + 0.08 * ((row * 3 + c) % 3))
                    z = 0.5 - 0.62 * row
                    S.grains.append(K.sphere("gr%d" % k, (x, -0.35 + 0.15 * ((row + c) % 2), z),
                                             0.19 + 0.04 * ((row + c) % 3), "sand", seg=10, rings=7))
                    k += 1
        K.join(S.grains, "grains")
        S.ups = []
        for row in range(10):
            for sd in (-1, 1):
                z = -0.2 - 0.8 * row
                S.ups.append((z, PR.arrow3d("up%d_%d" % (row, sd), (sd * 0.72, -0.75, z - 0.55),
                                            (sd * 0.72, -0.75, z + 0.1), "yellow", r=0.06, head=0.22)))
        S.down = PR.arrow3d("down", (0, -0.2, 3.4), (0, -0.2, 1.3), "red", r=0.16, head=0.5)
        K.box("capc", (0, 0, 0.95), (3.0, 2.0, 0.5), "concrete")
        S.anchors.update(pile=(0.9, 0, -1.2), contact=(0.9, 0, -5.2))

    def a4(S, u, lt, t):
        grow = K.ease(K.seg(t, T.w(9, 1), T.w(9, 4)))
        length = 4.2 + 3.8 * grow
        S.pile.scale = (1, 1, length)
        S.pile.location = (0, 0, 0.7 - length / 2)
        on = t >= T.w(8, 1)
        for z, a in S.ups:
            K.hide(a, not on or z < 0.7 - length + 0.3)
        tgt_z = -1.6 - 1.7 * grow
        K.cam_orbit((0.0, 0, tgt_z), 13.0 + 3.0 * grow, -18 + 8 * u, 6, 28)
    add(T.l0(8), b4, a4, "grip", CUT)

    # ---------------- all the piles share the weight ----------------
    def b5(S):
        section(S)
        S.load = PR.arrow3d("load", (2.0, -1.4, 8.5), (2.0, -1.4, 2.0), "red", r=0.28, head=0.9)
        S.ups = []
        for k, p in enumerate(S.piles):
            x = p.location.x
            for z in (-2.0, -4.6, -7.2):
                S.ups.append(PR.arrow3d("pu%d_%d" % (k, int(-z * 10)), (x + 0.3, -0.45, z - 0.8), (x + 0.3, -0.45, z),
                                        "yellow", r=0.05, head=0.2))

    def a5(S, u, lt, t):
        for k, a in enumerate(S.ups):
            K.hide(a, t < T.w(10, 1) + 0.03 * k)
        K.cam_orbit((0, 0, -3.2), 24.5, -10 + 8 * u, 6, 28)
    add(T.l0(10), b5, a5, "share", CUT)

    # ---------------- armour around the island breaks the waves ----------------
    def b6(S):
        island(S)
        burj("burj", (2.6, 0, 0.6), s=1.0)
        S.waves = [K.torus("wv%d" % k, (2.0, 0, 0.05), 14.0, 0.35, "white", seg=48, rseg=6) for k in range(3)]
        S.anchors.update(rocks=(2.0, -8.6, 1.2))

    def a6(S, u, lt, t):
        for k, w in enumerate(S.waves):
            ph = (t * 0.45 + k / 3.0) % 1.0
            r = 15.5 - 6.4 * ph
            w.scale = (r / 14.0, r / 14.0, 1.0)
            K.hide(w, ph > 0.97)
        K.cam_orbit((2.0, -2.0, 9.0), 64.0 - 4.0 * u, -24 + 10 * u, 26, 28)
    add(T.l0(11), b6, a6, "armour", SEA)

    # ---------------- wrap-up: the tower at golden hour ----------------
    def b7(S):
        island(S)
        burj("burj", (2.6, 0, 0.6), s=1.0)
        S.anchors.update(tower=(4.0, 0, 33.0))

    def a7(S, u, lt, t):
        K.cam_orbit((3.0, 0, 16.0), 86.0 - 8.0 * u, 20 + 30 * u, 8, 28)
    add(T.l0(12), b7, a7, "finale", GOLD)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="فوق الرمل!", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="برج العرب", x=0.5, y=0.13, size=115, bg=W_)
    add(type="card", t0=T.w(2, 2), t1=T.l1(2) + 0.1, text="رمال البحر", anchor="sand", dy=-40, size=100, bg=Y_)
    add(type="card", t0=T.w(2, 5), t1=T.l1(2) + 0.1, text="ولا صخور", x=0.5, y=0.13, size=110, bg=R)
    add(type="text", t0=T.l0(3), t1=T.l1(3) + 0.1, text="فكيف لا يغوص؟", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="card", t0=T.w(4, 3), t1=T.l1(4) + 0.1, text="أكثر من مئتي عمود", x=0.5, y=0.13, size=95, bg=W_)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="أربعين مترا", anchor="len", dy=-40, size=95, bg=Y_)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="لا تصل إلى الصخور", anchor="gap", dy=-40, size=85, bg=R)
    add(type="text", t0=T.l0(7), t1=T.l1(7) + 0.1, text="فما الذي يمسكها؟", x=0.5, y=0.12, size=105, fill=Y_)
    add(type="card", t0=T.w(8, 1), t1=T.l1(8) + 0.1, text="يحتك", x=0.5, y=0.13, size=120, bg=Y_)
    add(type="card", t0=T.w(9, 3), t1=T.w(9, 6), text="مساحة التلامس", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(9, 6), t1=T.l1(9) + 0.1, text="الثبات", x=0.5, y=0.13, size=115, bg=G_)
    add(type="card", t0=T.w(10, 1), t1=T.l1(10) + 0.1, text="تتعاون الأعمدة", x=0.5, y=0.13, size=105, bg=Y_)
    add(type="card", t0=T.w(11, 5), t1=T.l1(11) + 0.1, text="تكسر الأمواج", anchor="rocks", dy=60, size=100, bg=W_)
    add(type="card", t0=T.l0(12), t1=T.w(12, 1), text="تابعنا", x=0.5, y=0.14, size=115, bg=Y_)
    add(type="card", t0=T.w(12, 1), t1=T.l1(12) + 0.8, text="اكتب في التعليقات", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -10), ("splash", 0.4, -10), ("stamp", T.w(1, 1)), ("pop", T.w(2, 2)),
            ("groan", T.w(2, 5), -10), ("thud", T.w(3, 2), -4), ("rumble", T.l0(4), -10), ("pop", T.w(4, 3)),
            ("pop", T.w(5, 3)), ("pop", T.w(6, 2)), ("sting", T.l0(7)), ("whoosh", T.w(8, 1), -8),
            ("riser", T.w(9, 1), -10), ("ding", T.w(9, 6)), ("ding", T.w(10, 1)), ("splash", T.w(11, 5), -8),
            ("ding", T.l0(12)), ("ding", T.w(12, 1))]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: a cut before the answer (friction); lift for the season's last line."""
    return [("cut", T.l0(8) - 0.5, T.l0(8)), ("lift", T.l0(12), T.l1(12))]
