"""FS-Q048 «لغز ملعقة العصير وكوب الماء» — the juice/water spoon swap: the two amounts are equal.

Each cup ends with its starting volume, so whatever juice is missing from the juice cup has been replaced by the
same volume of water, and the missing juice is in the water cup. Drawn with countable drops: 20 juice drops
(orange) and 20 water drops (blue); a spoon carries 5 juice drops over, the water cup is stirred, a spoon of 5
mixed drops (1 juice + 4 water) comes back: 4 water drops in the juice cup, 4 juice drops in the water cup.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["عصير", "متساويان", "ملعقة", "الخليط", "أكثر", "كلها", "خليط", "النهاية", "عادا", "الماء",
             "الناقص", "متساويتان", "خلطت", "المريخ"]

ROOM = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
WARM = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}
MARS = {"bg": "grad:f0a070:ffe0c0", "clouds": False, "vignette": 0.25}
CX = (-2.3, 2.3)
BR = 0.24
JUICE = list(range(20))
WATER = list(range(20, 40))
GO1 = [15, 16, 17, 18, 19]
BACK = [19, 20, 21, 22, 23]


def slot(c, i):
    lay, j = divmod(i, 4)
    dx = (-0.27, 0.27, -0.27, 0.27)[j]
    dy = (-0.27, -0.27, 0.27, 0.27)[j]
    return (CX[c] + dx, dy, 0.32 + 0.5 * lay)


def layouts():
    a0, b0 = JUICE[:], WATER[:]
    a1 = [i for i in a0 if i not in GO1]
    b1 = b0 + GO1
    b2 = [b1[k] for k in (3, 20, 9, 14, 21, 0, 17, 5, 22, 11, 1, 23, 7, 16, 24, 2, 13, 4, 19, 8, 15, 10, 6, 18, 12)]
    b3 = [i for i in b2 if i not in BACK]
    a3 = a1 + BACK
    b4 = [b3[k] for k in (5, 0, 12, 7, 18, 2, 9, 14, 1, 11, 16, 3, 19, 6, 13, 8, 4, 15, 10, 17)]
    return (a0, b0), (a1, b1), (a1, b2), (a3, b3), (a3, b4)


def pos_in(lay, i):
    a, b = lay
    if i in a:
        return slot(0, a.index(i))
    return slot(1, b.index(i))


def place(S, t, steps):
    """steps = [(t0, t1, layout_index)]; drops move on an arc from the previous layout to the next."""
    L = layouts()
    cur = 0
    for t0, t1, li in steps:
        if t >= t1:
            cur = li
    for i, d in enumerate(S.drops):
        p = pos_in(L[cur], i)
        for t0, t1, li in steps:
            if t0 <= t < t1:
                q0, q1 = pos_in(L[li - 1], i), pos_in(L[li], i)
                f = K.ease(K.seg(t, t0, t1))
                moved = abs(q0[0] - q1[0]) > 1.0
                lift = (2.6 if moved else 0.6) * math.sin(math.pi * f)
                p = (q0[0] + (q1[0] - q0[0]) * f, q0[1] + (q1[1] - q0[1]) * f, q0[2] + (q1[2] - q0[2]) * f + lift)
        d.location = p


def build(S):
    S.drops = [K.sphere("d%d" % i, (0, 0, 0), BR, "orange" if i < 20 else "n2", seg=14, rings=8) for i in range(40)]
    for c, x in enumerate(CX):
        K.cyl("base%d" % c, (x, 0, 0.03), 0.95, 0.06, "glass", verts=32)
        K.torus("rim%d" % c, (x, 0, 3.7), 0.95, 0.05, "glass", seg=32, rseg=6)
        for k in range(6):
            a = 2 * math.pi * k / 6 + 0.26
            K.cyl_between("rod%d_%d" % (c, k), (x + 0.95 * math.cos(a), 0.95 * math.sin(a), 0.05),
                          (x + 0.95 * math.cos(a), 0.95 * math.sin(a), 3.7), 0.03, "glass", verts=6)
    K.box("table", (0, 0, -0.15), (9, 4, 0.3), "wood")
    S.hl = [K.torus("hl%d" % k, (0, 0, 0), 0.34, 0.05, "yellow", rot=(math.pi / 2, 0, 0), seg=20, rseg=6)
            for k in range(8)]
    S.anchors.update(juice=(CX[0], 0, 4.4), water=(CX[1], 0, 4.4), mid=(0, 0, 4.8))


def highlight(S, ids):
    for k, h in enumerate(S.hl):
        if k < len(ids):
            K.hide(h, False)
            p = S.drops[ids[k]].location
            h.location = (p[0], p[1] - 0.3, p[2])
        else:
            K.hide(h, True)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def steps():
        return [(T.w(2, 0), T.w(2, 4), 1), (T.w(2, 6), T.l1(2), 2), (T.w(3, 1), T.l1(3), 3)]

    def cam(u, yaw=-12, d=17.5):
        K.cam_orbit((0, 0, 2.0), d, yaw + 8 * u, 12, 28)

    def a0(S, u, lt, t):
        place(S, t, steps())
        highlight(S, [])
        cam(u)
    add(0.0, build, a0, "swap", ROOM)

    def ap(S, u, lt, t):
        place(S, 1e9, steps())
        highlight(S, [])
        K.cam_orbit((0, 0, 2.0), 18.0, -30 + 60 * u, 14, 28)
    add(T.l0(5), build, ap, "pause", DARK)

    # replay: the first spoon all juice, the second a mix
    def a1(S, u, lt, t):
        r = [(T.w(7, 1), T.l1(7), 1), (T.l1(7), T.l1(7) + 0.01, 2), (T.w(8, 1), T.l1(8), 3)]
        tt = t if t >= T.l0(7) else -1.0
        place(S, tt, r)
        if T.l0(7) <= t < T.l1(7):
            highlight(S, GO1)
        elif T.l0(8) <= t < T.l1(8):
            highlight(S, BACK)
        else:
            highlight(S, [])
        cam(u, -16)
    add(T.l0(6), build, a1, "replay", WARM)

    # the end: same amounts; 4 water drops in the juice cup, 4 juice drops in the water cup
    def a2(S, u, lt, t):
        place(S, 1e9, steps())
        if T.l0(11) <= t < T.l0(12):
            highlight(S, [20, 21, 22, 23])
        elif T.l0(12) <= t < T.l0(13):
            highlight(S, [15, 16, 17, 18])
        elif T.l0(13) <= t < T.l0(14):
            highlight(S, [20, 21, 22, 23, 15, 16, 17, 18])
        else:
            highlight(S, [])
        if t >= T.l0(14):
            rr = [(T.l0(14), T.l1(14), 4)]
            place(S, t, [(0, 0.001, 1), (0, 0.002, 2), (0, 0.003, 3)] + rr)
        cam(u, -8)
    add(T.l0(9), build, a2, "end", ROOM)

    # teaser: the sky crane lowers a rover over Mars
    def bt(S):
        K.box("mars", (0, 0, -0.1), (60, 60, 0.2), "clay")
        for k in range(7):
            K.rock("rk%d" % k, (-8 + 2.6 * k, 4 + (k % 3), 0.2), 0.4 + 0.2 * (k % 2), "rockbed", seed=k)
        S.crane = K.empty("crane", (0, 0, 7.0))
        K.box("cr_body", (0, 0, 0), (2.6, 1.8, 0.7), "gold", parent=S.crane)
        for sx in (-1.4, 1.4):
            for sy in (-1.0, 1.0):
                K.cyl("cr_n%d%d" % (sx > 0, sy > 0), (sx, sy, -0.2), 0.22, 0.5, "dark", parent=S.crane, verts=12)
        S.rover = K.empty("rover", (0, 0, 2.0))
        K.box("rv_body", (0, 0, 0.6), (2.0, 1.4, 0.6), "white", parent=S.rover)
        K.cyl("rv_mast", (0.6, 0, 1.4), 0.08, 1.0, "grey", parent=S.rover, verts=8)
        K.box("rv_head", (0.6, 0, 1.95), (0.4, 0.3, 0.25), "grey", parent=S.rover)
        for k in range(6):
            K.cyl("rv_w%d" % k, (-0.8 + 0.8 * (k % 3), (-0.85 if k < 3 else 0.85), 0.25), 0.25, 0.22, "dark",
                  rot=(math.pi / 2, 0, 0), parent=S.rover, verts=14)
        S.cables = [K.cyl_between("cb%d" % k, (0, 0, 0), (0, 0, 1), 0.025, "white") for k in range(3)]

    def at(S, u, lt, t):
        f = K.ease(K.seg(t, T.w(15, 5), T.l1(15)))
        rz = 4.0 - 3.6 * f
        S.rover.location = (0, 0, rz)
        cz = 7.0 - 0.6 * f
        S.crane.location = (0, 0, cz)
        for k, c in enumerate(S.cables):
            a = 2 * math.pi * k / 3
            p0 = (0.7 * math.cos(a), 0.5 * math.sin(a), cz - 0.35)
            p1 = (0.5 * math.cos(a), 0.4 * math.sin(a), rz + 0.9)
            mid = [(p0[i] + p1[i]) / 2 for i in range(3)]
            c.location = mid
            from mathutils import Vector
            d = Vector(p1) - Vector(p0)
            c.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
            c.scale = (1, 1, d.length)
        K.cam_orbit((0, 0, 4.4), 17.0, -20 + 10 * u, 10, 28)
    add(T.w(15, 5), bt, at, "teaser", MARS)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="card", t0=0.0, t1=T.w(0, 3), text="كوب عصير", anchor="juice", dy=-30, size=90, bg=Y_)
    add(type="card", t0=T.w(0, 3), t1=T.l1(0) + 0.1, text="كوب ماء", anchor="water", dy=-30, size=90, bg=B)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="متساويان", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(2, 1), t1=T.l1(2) + 0.1, text="ملعقة عصير", x=0.5, y=0.13, size=105, bg=Y_)
    add(type="card", t0=T.w(3, 1), t1=T.l1(3) + 0.1, text="ملعقة من هذا الخليط", x=0.5, y=0.13, size=92, bg=W_)
    add(type="text", t0=T.l0(4), t1=T.l1(4) + 0.1, text="أكثر؟", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="emoji", t0=T.l0(5), t1=T.l1(5) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(6, 3), t1=T.l1(6) + 0.1, text="العصير أكثر", x=0.5, y=0.13, size=110, bg=R)
    add(type="emoji", t0=T.w(6, 3), t1=T.l1(6) + 0.1, code="274c", x=0.5, y=0.24, size=120)
    add(type="card", t0=T.w(7, 1), t1=T.l1(7) + 0.1, text="كلها عصير", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(8, 1), t1=T.l1(8) + 0.1, text="خليط", x=0.5, y=0.13, size=115, bg=W_)
    add(type="card", t0=T.w(10, 1), t1=T.l1(10) + 0.1, text="عادا كما كانا", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(11, 6), t1=T.l1(11) + 0.1, text="حل مكانه الماء", anchor="juice", dy=-30, size=88, bg=B)
    add(type="card", t0=T.w(12, 1), t1=T.l1(12) + 0.1, text="العصير الناقص", anchor="water", dy=-30, size=88, bg=Y_)
    add(type="card", t0=T.w(13, 1), t1=T.l1(13) + 0.1, text="متساويتان", x=0.5, y=0.13, size=135, bg=G_)
    add(type="emoji", t0=T.w(13, 1), t1=T.l1(13) + 0.1, code="2705", x=0.5, y=0.24, size=120)
    add(type="card", t0=T.l0(15), t1=T.w(15, 5), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(15, 5), t1=T.l1(15) + 0.6, text="كيف هبطت المركبة على المريخ؟", x=0.5, y=0.14,
        size=80, bg=W_)
    return O


def sfx(T):
    return [("pour", 0.1, -12), ("pop", T.w(1, 1)), ("whoosh", T.w(2, 0), -8), ("bubble", T.w(2, 6), -8),
            ("whoosh", T.w(3, 1), -8), ("pop", T.l0(4)), ("sting", T.l0(5)), ("stamp", T.l0(6)),
            ("whoosh", T.w(7, 1), -8), ("whoosh", T.w(8, 1), -8), ("ding", T.w(10, 1)), ("pop", T.w(11, 6)),
            ("pop", T.w(12, 1)), ("ding", T.w(13, 1)), ("bubble", T.l0(14), -10), ("ding", T.l0(15)),
            ("whoosh", T.w(15, 5), -6)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before 'look at the end'; lift at the equal amounts."""
    return [("muffle", T.l0(5), T.l1(5)), ("cut", T.l0(9) - 0.5, T.l0(9)), ("lift", T.l0(13), T.l1(13))]
