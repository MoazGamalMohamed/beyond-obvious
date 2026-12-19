"""FS-Q008 «لغز الحكماء الثلاثة» — three wise men in a row, five hats (3 white, 2 black), nobody sees his own.

The last sees the two in front, the middle sees only the first, the first sees nobody. The last says "I don't know",
the middle says "I don't know", and the first says "my hat is white".
Why: had the last seen two black hats he would know his is white, so the two in front are not both black. The middle
knows that too: had he seen black on the first he would know his own is white; he didn't, so the first is not black.

Layout: the three stand along y, all facing -y (the front): first at y=-2.4, middle at 0, last at +2.4.
The camera mostly looks from the side (from -x), so the row reads right-to-left: the first is on the right.
Our story's hats: first white, middle black, last white (the leftover two, one white and one black, are taken away).
In the solution the hats turn grey (unknown) and take the "what if" colours the narration names.
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["ثلاثة", "حكماء", "فالأخير", "والأوسط", "والأول", "خمس", "قبعات", "البيضاء", "والسوداء", "لا", "أعرف",
             "قبعتي", "بيضاء", "الحل", "سوداوين", "ليستا", "الأسود", "الأبيض", "أبيض", "الحكيمين", "عينيه",
             "السفن", "الجبل", "بنما"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
HALL = {"bg": "grad:ffe2a8:f08a5d", "clouds": False, "vignette": 0.2}
DARK = {"bg": "grad:1a1030:3a2060", "clouds": False, "vignette": 0.4}
SKY = {"bg": "grad:9fd8ff:ffe0b0", "clouds": True, "sun": (0.5, -0.6, 0.5)}

H = 1.1
SY = {0: -2.4, 1: 0.0, 2: 2.4}            # 0 first (front), 1 middle, 2 last (back)
HEAD_Z = 1.55 * H + 0.42 * H              # top of the head
TABLE_Y = [-9.0, -8.1, -7.2, -6.3, -5.4]  # five hats on the table
HAT_COL = ["white", "white", "white", "black", "black"]
WEARS = {0: 0, 1: 3, 2: 1}                # sage -> hat index (first white, middle black, last white)
LEFT = [2, 4]                             # the two taken away


def hat(name, m):
    a = K.cyl(name + "_c", (0, 0, 0.32), 0.33, 0.62, m, verts=28)
    b = K.cyl(name + "_b", (0, 0, 0.03), 0.52, 0.06, m, verts=28)
    o = K.join([a, b], name)
    return o


def set_col(o, m):
    o.data.materials[0] = K.mat(m)


def world(S):
    K.box("floor", (0, 0, -0.5), (80, 80, 1), "stone")
    K.cyl("rug", (0, -1.5, 0.01), 7.5, 0.02, "tent2", verts=48)
    K.box("tbl", (0, -7.2, 1.0), (1.6, 4.8, 0.14), "wood_d", bevel=0.04)
    for y in (-9.2, -5.2):
        K.box("tleg%d" % int(y), (0, y, 0.47), (1.2, 0.2, 0.94), "wood_d")
    S.sage = {}
    for k in (0, 1, 2):
        S.sage[k] = K.Bean("sage%d" % k, (0, SY[k], 0), body=("teal", "purple", "orange")[k], h=H, beard=True,
                           skin="skin2")
        S.anchors["s%d" % k] = (0, SY[k], HEAD_Z + 1.5)
        S.anchors["f%d" % k] = (0, SY[k], 1.2 * H)
    S.hats = [hat("hat%d" % i, HAT_COL[i]) for i in range(5)]
    S.anchors.update(table=(0, -7.2, 2.6), whites=(0, -8.1, 2.4), blacks=(0, -5.85, 2.4))


def hat_spot(i, t, T):
    """where hat i is at time t: on the table, flying to a head, or carried away."""
    tab = (0.0, TABLE_Y[i], 1.07)
    for k, hi in WEARS.items():
        if hi == i:
            t0 = T.w(3, 1) + 0.35 * k
            u = K.ease(K.seg(t, t0, t0 + 0.7))
            head = (0.0, SY[k], HEAD_Z - 0.12)
            z = tab[2] + (head[2] - tab[2]) * u + 1.6 * math.sin(math.pi * u)
            return (0.0, tab[1] + (head[1] - tab[1]) * u, z)
    u = K.ease(K.seg(t, T.w(3, 5), T.w(3, 5) + 0.8))
    return (6.0 * u, tab[1] - 2.0 * u, tab[2] + 0.5 * math.sin(math.pi * u))


def solution_cols(T, t):
    """hat colour per sage in the solution part (lines 8-13); None = keep the real colour."""
    g, b, w = "grey", "black", "white"
    if t < T.l0(8):
        return None
    if t < T.l0(9):                                   # what if the last saw two black hats?
        c = [g, g, g]
        if t >= T.w(8, 4):
            c[0] = c[1] = b
        if t >= T.w(8, 9):
            c[2] = w
        return c
    if t < T.l0(10):                                  # he said "I don't know": not two blacks
        c = [g, g, g]
        if T.w(9, 7) <= t:
            c[0] = c[1] = b
        return c
    if t < T.l0(11):
        return [g, g, g]
    if t < T.l0(12):                                  # what if the middle saw black on the first?
        c = [g, g, g]
        if t >= T.w(11, 4):
            c[0] = b
        if t >= T.w(11, 9):
            c[1] = w
        return c
    if t < T.l0(13):                                  # he said "I don't know": the first is not black
        c = [g, g, g]
        if t >= T.w(12, 7):
            c[0] = b
        return c
    c = [g, g, g]
    if t >= T.w(13, 1):
        c[0] = w
    return c


def place(S, T, t):
    for i, o in enumerate(S.hats):
        x, y, z = hat_spot(i, t, T)
        o.location = (x, y, z + 0.29)
        K.hide(o, t > T.w(3, 5) + 0.8 and i in LEFT)
        set_col(o, HAT_COL[i])
    sc = solution_cols(T, t)
    if sc:
        for k in (0, 1, 2):
            set_col(S.hats[WEARS[k]], sc[k])
    # the sages: the one who is speaking talks, the others listen
    talk = {2: (T.w(4, 5), T.l1(4)), 1: (T.w(5, 2), T.l1(5)), 0: (T.w(6, 4), T.l1(6))}
    for k, bn in S.sage.items():
        a, b_ = talk[k]
        sp = a <= t < b_
        bn.pose(t, talk=0.6 if sp else 0.0, brow=(0.8 if k == 0 and sp else (-0.4 if sp else 0.0)),
                arms=(0.25, 1.2 if (k == 0 and sp) else 0.25), look=(0.0, -0.3))


def sight(S):
    """yellow arrows: what the last and the middle can see."""
    e = 1.55 * H + 0.05
    S.arr = {
        "l0": PR.arrow3d("a_l0", (0.15, SY[2] - 0.5, e), (0.15, SY[0] + 0.5, HEAD_Z + 0.2), "yellow", r=0.07, head=0.35),
        "l1": PR.arrow3d("a_l1", (-0.15, SY[2] - 0.5, e + 0.1), (-0.15, SY[1] + 0.5, HEAD_Z + 0.4), "yellow", r=0.07, head=0.35),
        "m0": PR.arrow3d("a_m0", (0.0, SY[1] - 0.5, e), (0.0, SY[0] + 0.5, HEAD_Z + 0.3), "lime", r=0.07, head=0.35)}
    for o in S.arr.values():
        K.hide(o)


# ============================ shots ============================
def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b(S):
        world(S)
        sight(S)

    SIDE = lambda d, yaw=-90, z=1.8, y=0.0, pitch=10: P((0, y, z), d, yaw, pitch, 28)

    def a0(S, u, lt, t):
        K.cam_path(u, SIDE(15, -60, 1.6, -0.3, 14), SIDE(13, -82, 1.6, 0, 8))
        place(S, T, t)
    add(0.0, b, a0, "hook", HALL)

    def a1(S, u, lt, t):
        K.cam_path(u, SIDE(13.5, -95, 1.8, 0.0, 10), SIDE(13, -85, 1.8, 0.0, 8))
        place(S, T, t)
        K.hide(S.arr["l0"], not (T.w(1, 0) <= t < T.w(1, 4)))
        K.hide(S.arr["l1"], not (T.w(1, 0) <= t < T.w(1, 4)))
        K.hide(S.arr["m0"], not (T.w(1, 4) <= t < T.w(1, 8)))
    add(T.l0(1), b, a1, "sight", HALL)

    def a2(S, u, lt, t):
        K.cam_path(u, P((0, -7.2, 1.4), 9, -110, 20, 28), P((0, -7.2, 1.4), 8, -95, 16, 28))
        place(S, T, t)
    add(T.l0(2), b, a2, "hats", HALL)

    def a3(S, u, lt, t):
        K.cam_path(u, SIDE(17, -100, 1.6, -2.5, 12), SIDE(15.5, -88, 1.6, -1.8, 8))
        place(S, T, t)
    add(T.l0(3), b, a3, "hats_on", HALL)

    def a4(S, u, lt, t):
        if t < T.l0(5):
            K.cam_path(K.seg(t, T.l0(4), T.l0(5)), P((0, 1.6, 1.9), 10, -70, 8, 28), P((0, 1.6, 1.9), 9, -80, 6, 28))
        elif t < T.l0(6):
            K.cam_path(K.seg(t, T.l0(5), T.l0(6)), P((0, -0.6, 1.9), 9, -70, 8, 28), P((0, -0.6, 1.9), 8, -80, 6, 28))
        else:
            K.cam_path(K.seg(t, T.l0(6), T.l1(6)), P((0, -2.4, 1.9), 9, -40, 8, 28), P((0, -2.4, 1.9), 8, -25, 6, 28))
        place(S, T, t)
    add(T.l0(4), b, a4, "answers", HALL)

    def a7(S, u, lt, t):
        K.cam_orbit((0, 0, 1.6), 14 - 2 * u, -120 + 50 * u, 16, 28)
        place(S, T, t)
    add(T.l0(7), b, a7, "pause", DARK)

    def a8(S, u, lt, t):
        if t < T.l0(10):
            K.cam_path(K.seg(t, T.l0(8), T.l0(10)), SIDE(13.5, -100, 1.8, 0.2, 10), SIDE(13, -86, 1.8, 0.2, 8))
        elif t < T.l0(13):
            K.cam_path(K.seg(t, T.l0(10), T.l0(13)), SIDE(11.5, -80, 1.9, -1.2, 10), SIDE(11.0, -95, 1.9, -1.2, 10))
        else:
            K.cam_path(K.seg(t, T.l0(13), T.l1(13)), P((0, -2.4, 2.0), 9, -60, 8, 28), P((0, -2.4, 2.0), 7.5, -30, 6, 28))
        place(S, T, t)
        on = T.l0(8) <= t < T.l0(9)
        K.hide(S.arr["l0"], not on)
        K.hide(S.arr["l1"], not on)
        K.hide(S.arr["m0"], not (T.l0(11) <= t < T.l0(13)))
    add(T.l0(8), b, a8, "solution", HALL)

    # 14 tomorrow: the Panama Canal locks lift a ship over the hills
    def b14(S):
        K.box("land", (0, 0, -0.5), (400, 400, 1), "grass")
        K.box("sea_lo", (0, -40, -0.3), (60, 40, 1.0), "water")
        S.steps = []
        for k in range(3):
            z = 1.8 * k
            K.box("lockw%d" % k, (0, -14 + 9 * k, z / 2 - 0.2), (8.0, 9.0, z + 0.6), "concrete")
            S.steps.append(K.box("lockwater%d" % k, (0, -14 + 9 * k, z + 0.15), (6.0, 8.6, 0.3), "water"))
            K.box("gate%d" % k, (0, -18.6 + 9 * k, z + 1.0), (6.2, 0.5, 2.2), "dark")
        K.box("lake_hi", (0, 22, 3.9), (60, 30, 0.5), "water")
        K.box("hillL", (-22, 0, 3.0), (30, 60, 8.0), "grass")
        K.box("hillR", (22, 0, 3.0), (30, 60, 8.0), "grass")
        S.ship = K.empty("ship", (0, -14, 0.4))
        K.box("hull", (0, 0, 0.6), (3.2, 6.0, 1.2), "red", parent=S.ship, bevel=0.2)
        K.box("cabin", (0, 1.2, 1.7), (2.2, 2.0, 1.2), "white", parent=S.ship)
        K.cyl("funnel", (0, 1.2, 2.8), 0.4, 1.2, "yellow", parent=S.ship)
        S.anchors["ship"] = S.ship
    def a14(S, u, lt, t):
        K.cam_path(u, P((0, -6, 2.5), 42, -35, 24, 28), P((0, -4, 2.5), 36, -20, 20, 28))
        g = K.seg(t, T.w(14, 5), T.l1(14))
        k = min(2, int(g * 3))
        f = K.ease(g * 3 - k)
        S.ship.location = (0, -14 + 9 * k + 9 * f * (k < 2), 0.4 + 1.8 * k + 1.8 * K.ease(K.clamp(f * 1.6)) * (k < 2))
    add(T.w(14, 3), b14, a14, "teaser", SKY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y, W_, G, R, GR = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (60, 60, 70)
    add(type="text", t0=0.0, t1=T.w(0, 4), text="كيف عرف لون قبعته؟", x=0.5, y=0.12, size=105, fill=Y)
    add(type="card", t0=T.w(1, 0), t1=T.l1(1) + 0.1, text="الأخير", anchor="s2", size=85, bg=Y)
    add(type="card", t0=T.w(1, 4), t1=T.l1(1) + 0.1, text="الأوسط", anchor="s1", size=85, bg=G)
    add(type="card", t0=T.w(1, 8), t1=T.l1(1) + 0.1, text="الأول", anchor="s0", size=85, bg=W_)
    add(type="emoji", t0=T.w(1, 10), t1=T.l1(1) + 0.1, code="1f648", anchor="s0", dy=-110, size=110)
    add(type="card", t0=T.w(2, 1), t1=T.l1(2) + 0.1, text="5", anchor="table", dy=-60, size=110, bg=Y)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="3", anchor="whites", dy=60, size=100, bg=W_)
    add(type="card", t0=T.w(2, 6), t1=T.l1(2) + 0.1, text="2", anchor="blacks", dy=60, size=100, bg=GR, fill=W_)
    for k, (t0, t1) in ((2, (T.w(4, 6), T.l1(4) + 0.1)), (1, (T.w(5, 3), T.l1(5) + 0.1))):
        add(type="card", t0=t0, t1=t1, text="لا أعرف", anchor="s%d" % k, size=85, bg=W_)
    add(type="card", t0=T.w(6, 6), t1=T.l1(6) + 0.1, text="قبعتي بيضاء!", anchor="s0", size=90, bg=Y)
    add(type="emoji", t0=T.w(7, 0), t1=T.w(7, 3), code="1f914", x=0.5, y=0.14, size=150)
    add(type="emoji", t0=T.w(7, 3), t1=T.l1(7) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(7, 5), t1=T.l1(7) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y)
    add(type="card", t0=T.l0(8), t1=T.w(8, 3), text="الحل", x=0.5, y=0.13, size=125, bg=R)
    add(type="card", t0=T.w(8, 4), t1=T.l1(8) + 0.1, text="قبعتين سوداوين", x=0.5, y=0.13, size=90, bg=GR, fill=W_)
    add(type="emoji", t0=T.w(8, 9), t1=T.l1(8) + 0.1, code="1f4a1", anchor="s2", dy=-20, size=120)
    add(type="card", t0=T.w(9, 1), t1=T.w(9, 4), text="لا أعرف", anchor="s2", size=85, bg=W_)
    add(type="emoji", t0=T.w(9, 8), t1=T.l1(9) + 0.1, code="274c", anchor="f1", dy=-60, size=170)
    add(type="card", t0=T.w(9, 8), t1=T.l1(9) + 0.1, text="ليستا سوداوين", x=0.5, y=0.13, size=95, bg=Y)
    add(type="emoji", t0=T.w(10, 1), t1=T.l1(10) + 0.1, code="1f4a1", anchor="s1", dy=-20, size=120)
    add(type="emoji", t0=T.w(11, 9), t1=T.l1(11) + 0.1, code="1f4a1", anchor="s1", dy=-20, size=110)
    add(type="card", t0=T.w(12, 1), t1=T.w(12, 4), text="لا أعرف", anchor="s1", size=85, bg=W_)
    add(type="emoji", t0=T.w(12, 9), t1=T.l1(12) + 0.1, code="274c", anchor="f0", dy=-60, size=170)
    add(type="card", t0=T.w(12, 8), t1=T.l1(12) + 0.1, text="ليس الأسود", x=0.5, y=0.13, size=100, bg=Y)
    add(type="card", t0=T.w(13, 1), t1=T.w(13, 4), text="أبيض!", x=0.5, y=0.13, size=125, bg=W_)
    add(type="emoji", t0=T.w(13, 1), t1=T.w(13, 4), code="2705", x=0.82, y=0.13, size=120)
    add(type="card", t0=T.w(13, 5), t1=T.w(13, 8), text="جواب الحكيمين", x=0.5, y=0.13, size=95, bg=Y)
    add(type="emoji", t0=T.w(13, 8), t1=T.l1(13) + 0.1, code="1f648", anchor="s0", dy=-40, size=130)
    add(type="card", t0=T.l0(14), t1=T.w(14, 3), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y)
    add(type="emoji", t0=T.l0(14) + 0.1, t1=T.w(14, 3), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(14, 3), t1=T.l1(14) + 0.6, text="غدا: قناة بنما", x=0.5, y=0.14, size=100, bg=W_)
    add(type="emoji", t0=T.w(14, 6), t1=T.l1(14) + 0.6, code="1f6a2", anchor="ship", dy=-80, size=120)
    return O


def sfx(T):
    S = [("whoosh", 0.1), ("pop", T.w(1, 0)), ("pop", T.w(1, 4)), ("boing", T.w(1, 8)), ("ding", T.w(2, 1)),
         ("pop", T.w(2, 3)), ("pop", T.w(2, 6))]
    S += [("whoosh", T.w(3, 1) + 0.35 * k, -6) for k in range(3)] + [("whoosh", T.w(3, 5), -8)]
    S += [("boing", T.w(4, 6)), ("boing", T.w(5, 3)), ("ding", T.w(6, 6)), ("sting", T.w(7, 0)), ("stamp", T.l0(8)),
          ("pop", T.w(8, 4)), ("ding", T.w(8, 9)), ("pop", T.w(9, 7)), ("boing", T.w(9, 8)), ("ding", T.w(10, 1)),
          ("pop", T.w(11, 4)), ("ding", T.w(11, 9)), ("pop", T.w(12, 7)), ("boing", T.w(12, 9)), ("coins", T.w(13, 1), -4),
          ("ding", T.l0(14)), ("splash", T.w(14, 6), -8)]
    return S


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled during the thinking pause; a stop before the answer; lifted when the white hat is proved."""
    return [("muffle", T.l0(7), T.l1(7)), ("cut", T.l1(7), T.l0(8)), ("lift", T.l0(13), T.l1(13))]
