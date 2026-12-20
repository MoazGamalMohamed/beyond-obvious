"""FS-Q027 «لغز الآباء والأبناء والسمكات» — two fathers and two sons went fishing, each caught one fish, yet they
came back with three fish. Answer: there were only three people, a grandfather, his son and his grandson. The
man in the middle is counted twice: a father (of the grandson) and a son (of the grandfather).

Scenes: a lake, one boat, three Beans; the wrong count (four) as a ghost fourth seat.
"""
import math

try:
    import kit3d as K
    import props as PR
    from ep_h027 import fishing
except ImportError:      # post.py imports this file outside Blender
    K = PR = fishing = None

HIGHLIGHT = ["أبوان", "سمكه", "بثلاث", "أربعه", "ثلاثه", "الجد", "الأب", "الحفيد", "أبو", "ولد", "الجميع",
             "البندقيه"]

SKY = {"bg": "grad:9ad8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
SOFT = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}
DUSK = {"bg": "grad:ffb38a:8a7ad8", "clouds": False, "vignette": 0.3}

SEATS = (-1.6, 0.0, 1.5)


def venice_row(S, x0=-9.0, n=7):
    """teaser of FS-H028: a row of coloured houses standing straight out of a canal, a gondola in front."""
    K.box("canal", (0, -2, -0.3), (60, 30, 0.6), "water")
    cols = ("brick", "yellow", "pink", "cream", "orange", "teal", "red")
    for k in range(n):
        h = 4.5 + 1.2 * ((k * 5) % 3)
        x = x0 + 2.7 * k
        K.box("hs%d" % k, (x, 2.0, h / 2 - 0.3), (2.6, 3.0, h), cols[k % len(cols)])
        K.box("hr%d" % k, (x, 2.0, h - 0.2), (2.8, 3.2, 0.25), "wood_d")
        for j in range(int(h // 1.6)):
            K.box("hw%d_%d" % (k, j), (x, 0.47, 0.9 + 1.5 * j), (0.7, 0.06, 0.9), "glassb")
        K.box("hd%d" % k, (x + 0.6, 0.47, 0.2), (0.7, 0.06, 1.1), "wood_d")
    S.gond = K.empty("gond", (0, -2.2, 0.05))
    K.box("gond_b", (0, 0, 0.15), (5.0, 0.9, 0.35), "ink", parent=S.gond, bevel=0.15)
    K.cyl("gond_p", (1.9, 0, 1.2), 0.04, 2.4, "wood_d", parent=S.gond, rot=(0, 0.25, 0))
    S.anchors.update(venice=(0, 2.0, 6.5))


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b0(S):
        S.bt = fishing(S)
        S.bucket = K.cyl("bucket", (0.8, 0.6, 0.85), 0.42, 0.6, "metal", verts=24)
        S.anchors.update(boat=(0, 0, 2.6), bucket=(0.8, 0.6, 1.5))
        for k, x in enumerate(SEATS):
            S.anchors["p%d" % k] = (x, 0, 2.0)

    def a0(S, u, lt, t):
        for k, b in enumerate(S.fam):
            b.pose(t, arms=(0.9, 0.3), look=(0.4, 0.3), hop=0.15 if T.w(1, 2) + 0.3 * k <= t < T.l1(1) else 0.0)
        for k, f in enumerate(S.fish):
            caught = t >= T.w(1, 2) + 0.3 * k
            z = 1.8 + 0.08 * math.sin(6 * t + k) if caught else -0.8
            f.location.z = z
        S.bt.root.location.z = 0.04 * math.sin(1.7 * t)
        if t < T.l0(2):
            K.cam_orbit((0.0, 0, 1.4), 15.0 - 3.0 * u, -14 + 8 * u, 12, 28)
        else:
            K.cam_orbit((0.2, 0, 1.4), 10.5, -6 + 4 * u, 10, 28)
    add(0.0, b0, a0, "boat", SKY)

    def ap(S, u, lt, t):
        for b in S.fam:
            b.pose(t, arms=(0.3, 0.3))
        for k, f in enumerate(S.fish):
            f.location.z = 1.8
        K.cam_orbit((0.0, 0, 1.4), 12.0, -14 + 8 * u, 12, 28)
    add(T.l0(4), b0, ap, "pause", DARK)

    # ---------------- the usual guess: four people (a ghost fourth seat) ----------------
    def b1(S):
        K.box("lake", (0, 0, -0.3), (80, 80, 0.6), "water")
        gb = PR.boat("gboat", (0.6, 0, 0), rot=math.pi / 2, s=1.4)
        for c in gb.root.children:
            if c.name.endswith("_rim"):
                c.hide_render = True
        S.four = [K.Bean("g%d" % k, (-1.8 + 1.4 * k, 0, 0.55), body=("purple", "blue", "orange", "grey")[k],
                         h=(1.1, 1.0, 0.75, 1.0)[k], rot=0.0) for k in range(4)]
        S.anchors.update(ghost=(2.4, 0, 2.2))

    def a1(S, u, lt, t):
        for k, b in enumerate(S.four):
            b.pose(t, arms=(0.3, 0.3), brow=0.4 if k == 3 else 0.0)
        g = S.four[3]
        sc = 1.0 - 0.9 * K.ease(K.seg(t, T.l0(6), T.l0(6) + 0.6))
        g.root.scale = (sc, sc, sc)
        K.cam_orbit((0.4, 0, 1.2), 12.0, -10 + 6 * u, 10, 28)
    add(T.l0(5), b1, a1, "four", SOFT)

    # ---------------- who they are: grandfather, father, grandson ----------------
    def b2(S):
        b0(S)

    def a2(S, u, lt, t):
        for k, b in enumerate(S.fam):
            on = [(T.w(7, 0), T.w(7, 1)), (T.w(7, 1), T.w(7, 2)), (T.w(7, 2), T.l1(7))][k]
            b.pose(t, arms=(0.9, 0.3), hop=0.2 if on[0] <= t < on[1] + 0.3 else 0.0, look=(0.4, 0.3))
        for f in S.fish:
            f.location.z = 1.8 + 0.06 * math.sin(4 * t)
        if t < T.l0(8):
            K.cam_orbit((0.0, 0, 1.5), 11.0, -6 + 4 * u, 8, 28)
        else:
            K.cam_orbit((0.0, 0, 1.6), 10.5, -4, 6, 28)
    add(T.l0(6), b2, a2, "family", SKY)

    # ---------------- three fish are enough ----------------
    def b3(S):
        b0(S)

    def a3(S, u, lt, t):
        for k, b in enumerate(S.fam):
            b.pose(t, arms=(1.4, 1.4), hop=0.25, mouth=0.5)
        for k, f in enumerate(S.fish):
            f.location.z = 1.9 + 0.12 * math.sin(6 * t + k)
        K.cam_orbit((0.0, 0, 1.5), 11.0, -16 + 14 * u, 12, 28)
    add(T.l0(10), b3, a3, "joy", DUSK)

    def bt(S):
        venice_row(S)

    def at(S, u, lt, t):
        S.gond.location.x = -3.0 + 2.0 * u
        K.cam_orbit((0, 0, 3.0), 17.0, -14 + 8 * u, 8, 28)
    add(T.w(11, 4), bt, at, "teaser", SKY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="أبوان وولدان", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(1, 3), t1=T.l1(1) + 0.1, text="كل صياد: سمكة", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(2, 2), t1=T.l1(3) + 0.1, text="3 سمكات", anchor="bucket", dy=-60, size=110, bg=Y_)
    add(type="emoji", t0=T.l0(4), t1=T.l1(4) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(5, 1), t1=T.l1(5) + 0.1, text="أربعة؟", anchor="ghost", dy=-80, size=110, bg=R)
    add(type="emoji", t0=T.l0(6), t1=T.w(6, 1) + 0.3, code="274c", anchor="ghost", dy=0, size=130)
    add(type="card", t0=T.w(6, 1), t1=T.l1(6) + 0.1, text="ثلاثة", x=0.5, y=0.13, size=125, bg=G_)
    add(type="card", t0=T.w(7, 0), t1=T.l1(7) + 0.1, text="الجد", anchor="p0", dy=-110, size=95, bg=W_)
    add(type="card", t0=T.w(7, 1), t1=T.l1(7) + 0.1, text="الأب", anchor="p1", dy=-110, size=95, bg=B)
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="الحفيد", anchor="p2", dy=-110, size=95, bg=Y_)
    add(type="card", t0=T.w(8, 4), t1=T.l1(9) + 0.1, text="أبو الحفيد", x=0.5, y=0.13, size=105, bg=B)
    add(type="card", t0=T.w(9, 3), t1=T.l1(9) + 0.1, text="ولد الجد", x=0.5, y=0.24, size=105, bg=W_)
    add(type="emoji", t0=T.w(10, 2), t1=T.l1(10) + 0.1, code="2705", x=0.5, y=0.13, size=130)
    add(type="card", t0=T.l0(11), t1=T.w(11, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(11, 4), t1=T.l1(11) + 0.6, text="غدا: البندقية فوق الماء", x=0.5, y=0.14, size=95,
        bg=W_)
    return O


def sfx(T):
    return [("splash", 0.1, -8), ("splash", T.w(1, 2), -8), ("splash", T.w(1, 2) + 0.3, -8),
            ("splash", T.w(1, 2) + 0.6, -8), ("pop", T.w(2, 2)), ("tick", T.l0(3)), ("sting", T.l0(4)),
            ("stamp", T.l0(5)), ("groan", T.l0(6), -10), ("ding", T.w(6, 1)), ("pop", T.w(7, 0)), ("pop", T.w(7, 1)),
            ("pop", T.w(7, 2)), ("whoosh", T.w(8, 4), -8), ("pop", T.w(9, 3)), ("ding", T.w(10, 2)),
            ("ding", T.l0(11)), ("splash", T.w(11, 4), -10)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before 'they were three'; lift on the happy ending."""
    return [("muffle", T.l0(4), T.l1(4)), ("cut", T.l1(5), T.l0(6)), ("lift", T.l0(10), T.l1(10))]
