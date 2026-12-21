"""FS-Q062 «لغز الألوان الأربعة» — the four colour theorem (Apr 21).

Fact check (Dec 21 2026): the four colour problem was posed by Francis Guthrie in 1852 (map makers' observation);
it stayed unproved until Kenneth Appel and Wolfgang Haken proved it in 1976 with a large computer check of
configurations, the first major theorem proved with a computer (MacTutor "The four colour theorem";
Wikipedia "Four color theorem"; Scientific American, "How a Doodler's Problem Sparked a Controversy in Math").
Four colours can be necessary: a region surrounded by three regions that also touch each other (four regions,
each touching the other three) needs four. Neighbours = regions sharing a border, not a single point.

The map is a round board: a centre disc, a ring of three regions, an outer ring of five regions, so the four
mutually touching regions (centre + first ring) are easy to see. Board in the xy plane at z = 0, camera above
on -y. One unit = one hand span on the table.
"""
import math

try:
    import kit3d as K
except ImportError:      # post.py imports this file outside Blender
    K = None

HIGHLIGHT = ["أربعة", "متجاورين", "الأربعة", "الخامس", "قرنين", "تقريبا", "برهان", "الحاسوب", "عشرات", "المدرسة",
             "الكبرى"]

ROOM = {"bg": "grad:2d6cdf:9fd2ff", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:0e1430:28306a", "clouds": False, "vignette": 0.4}
PAPER = {"bg": "grad:c98a4a:f6dcae", "clouds": False, "vignette": 0.3}
LAB = {"bg": "grad:1d3b3a:5fb3a8", "clouds": False, "vignette": 0.3}
SUN = {"bg": "sky", "clouds": True, "sun": (0.5, -0.6, 0.6)}

FOUR = ("red", "yellow", "blue", "green")
GAP = 0.035
R0, R1, R2 = 1.25, 2.7, 4.1
RING1 = [(90, 210), (210, 330), (330, 450)]                     # degrees
RING2 = [(60, 130), (130, 200), (200, 270), (270, 345), (345, 420)]


def overlap(a, b):
    """two arcs (degrees) share a stretch of border (not just a point)."""
    for s in (-360, 0, 360):
        if min(a[1], b[1] + s) - max(a[0], b[0] + s) > 1.0:
            return True
    return False


def colouring():
    """regions: 0 centre, 1-3 first ring, 4-8 outer ring; returns a proper colouring with the four colours."""
    reg = [None] + RING1 + RING2
    adj = {i: set() for i in range(9)}
    for i in (1, 2, 3):
        adj[0].add(i); adj[i].add(0)
    for i in (1, 2, 3):
        for j in (1, 2, 3):
            if i != j:
                adj[i].add(j)
    for i in range(4, 9):
        j = 4 + (i - 4 + 1) % 5
        adj[i].add(j); adj[j].add(i)
        for k in (1, 2, 3):
            if overlap(reg[i], reg[k]):
                adj[i].add(k); adj[k].add(i)
    col = {}

    def go(i):
        if i == 9:
            return True
        for c in range(4):
            if all(col.get(j) != c for j in adj[i]):
                col[i] = c
                if go(i + 1):
                    return True
                del col[i]
        return False
    assert go(0)
    return [FOUR[col[i]] for i in range(9)], adj


COL, ADJ = colouring() if K else (None, None)


def board(S, z=0.0):
    K.cyl("table", (0, 0.8, -0.35), 8.0, 0.4, "wood", verts=48)
    K.cyl("rim", (0, 0, -0.12), R2 + 0.35, 0.16, "wood_d", verts=64)
    S.reg = [K.cyl("c0", (0, 0, z), R0 - GAP, 0.16, "white", verts=40)]
    for k, (a, b) in enumerate(RING1 + RING2):
        ro, ri = (R1, R0) if k < 3 else (R2, R1)
        S.reg.append(K.shell("c%d" % (k + 1), ro - GAP, ro - GAP, 0.16, ro - ri - 2 * GAP, "white",
                             loc=(0, 0, z), a0=math.radians(a) + GAP / ro * 1.5, a1=math.radians(b) - GAP / ro * 1.5,
                             cap=None, seg=24))
    S.anchors.update(centre=(0, 0, 0.6), r1=(0, 2.0, 0.6), r2=(1.9, -2.6, 0.6), top=(0, 3.0, 2.5))


def paint(o, c):
    o.active_material = K.mat(c)


def pots(S, n, x0=-5.8, y0=-1.6, cols=None):
    """paint pots in a row at the side of the board."""
    cols = cols or ("red", "yellow", "blue", "green", "purple", "orange", "pink", "teal", "lime", "navy", "brown",
                    "grey")
    S.pots = []
    for k in range(n):
        row, col = divmod(k, 6)
        x, y = -(min(n, 6) - 1) * 0.5 + 1.0 * col, 5.2 + 1.0 * row
        g = K.empty("pot%d" % k, (x, y, 0.0))
        K.shell("pot%d_w" % k, 0.38, 0.38, 0.6, 0.06, "white", parent=g, cap="bottom", seg=20)
        c = cols[k % len(cols)] if cols[k % len(cols)] in K.PAL else "dark"
        K.cyl("pot%d_p" % k, (0, 0, 0.52), 0.33, 0.02, c, parent=g, verts=20)
        S.pots.append(g)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- a blank map and a box of colours ----------------
    def b0(S):
        board(S)
        pots(S, 6)

    def a0(S, u, lt, t):
        for k, o in enumerate(S.reg):
            paint(o, "white")
        # two neighbours painted the same colour: forbidden (line 1)
        if t >= T.w(1, 5):
            paint(S.reg[1], "red")
            paint(S.reg[2], "red")
        K.cam_orbit((-0.8, 0, 0), 21.0 - 2.0 * u, -10 + 14 * u, 55, 28)
    add(0.0, b0, a0, "blank", ROOM)

    def ap(S, u, lt, t):
        for o in S.reg:
            paint(o, "white")
        K.cam_orbit((0, 0, 0), 19.0 - 1.0 * u, 20 * u, 78, 28)
    add(T.l0(2), b0, ap, "ask", ROOM)
    add(T.l0(3), b0, ap, "pause", DARK)

    # ---------------- people think: dozens of colours ----------------
    def b1(S):
        board(S)
        pots(S, 12)

    def a1(S, u, lt, t):
        for k, o in enumerate(S.reg):
            paint(o, ("purple", "orange", "pink", "teal", "lime", "navy", "grey", "red", "yellow")[k])
        for k, p in enumerate(S.pots):
            p.location.z = 0.4 * max(0.0, math.sin(min(1.0, K.seg(t, T.l0(4) + 0.08 * k, T.l0(4) + 0.08 * k + 0.4))
                                                   * math.pi))
        K.cam_orbit((-2.0, 0, 0), 22.0, -20 + 8 * u, 52, 28)
    add(T.l0(4), b1, a1, "dozens", ROOM)

    # ---------------- the answer: four. The map fills with four colours ----------------
    def b2(S):
        board(S)
        pots(S, 4, cols=FOUR)

    def a2(S, u, lt, t):
        for k, o in enumerate(S.reg):
            tk = T.w(5, 2) + 0.12 * k
            paint(o, COL[k] if t >= tk else "white")
            o.location.z = 0.35 * max(0.0, math.sin(K.seg(t, tk, tk + 0.3) * math.pi))
        K.cam_orbit((-1.0, 0, 0), 20.0, -6 + 10 * u, 60, 28)
    add(T.l0(5), b2, a2, "four", SUN)

    # ---------------- four regions that all touch: they rise ----------------
    def a3(S, u, lt, t):
        up = K.ease(K.seg(t, T.w(6, 3), T.w(6, 6)))
        for k, o in enumerate(S.reg):
            paint(o, COL[k] if k < 4 else "grey")
            o.location.z = 0.6 * up if k < 4 else 0.0
        K.cam_orbit((0, 0, 0.3), 15.5 - 1.5 * u, 15 + 15 * u, 40, 28)
    add(T.l0(6), b2, a3, "touch", SUN)

    # ---------------- a fifth colour is never needed ----------------
    def b4(S):
        b2(S)
        g = K.empty("pot5", (2.4, 5.4, 0.0))
        K.shell("pot5_w", 0.5, 0.5, 0.8, 0.07, "white", parent=g, cap="bottom", seg=20)
        K.cyl("pot5_p", (0, 0, 0.7), 0.44, 0.02, "purple", parent=g, verts=20)
        S.p5 = g
        S.anchors.update(p5=(2.4, 5.4, 1.6))

    def a4(S, u, lt, t):
        for k, o in enumerate(S.reg):
            paint(o, COL[k])
            o.location.z = 0.0
        out = K.ease(K.seg(t, T.w(7, 4), T.w(7, 4) + 0.8))
        S.p5.location = (2.4 + 9.0 * out, 5.4, 0.0)
        S.p5.rotation_euler = (0, -0.4 * out, 0.15 * math.sin(t * 20) * (1 - out) if t > T.w(7, 2) else 0.0)
        K.cam_orbit((1.8, 0, 0), 21.0, 25 - 10 * u, 45, 28)
    add(T.l0(7), b4, a4, "fifth", SUN)

    # ---------------- two centuries: an old map maker at a desk ----------------
    def b5(S):
        K.box("desk", (0, 0, 0.9), (6.0, 3.0, 0.2), "wood_d")
        for sx in (-1, 1):
            for sy in (-1, 1):
                K.box("leg%d%d" % (sx > 0, sy > 0), (2.7 * sx, 1.2 * sy, 0.4), (0.2, 0.2, 0.8), "wood_d")
        K.box("floor", (0, 0, -0.05), (40, 40, 0.1), "stone")
        S.sheet = K.box("sheet", (0.3, -0.1, 1.02), (3.2, 2.2, 0.03), "cream")
        S.small = []
        for k, (a, b) in enumerate([(0, 120), (120, 240), (240, 360)]):
            S.small.append(K.shell("sm%d" % k, 0.9, 0.9, 0.04, 0.5, COL[k + 1], loc=(0.3, -0.1, 1.04),
                                   a0=math.radians(a) + 0.05, a1=math.radians(b) - 0.05))
        K.cyl("smc", (0.3, -0.1, 1.04), 0.36, 0.04, COL[0], verts=24)
        S.man = K.Bean("maker", (-1.5, -1.9, 0.0), body="navy", h=1.3, hat="tophat", beard=True,
                       rot=math.radians(-35))
        K.cyl_between("quill", (-0.6, -1.0, 1.1), (-0.9, -1.4, 1.9), 0.04, "white")
        S.anchors.update(man=(-1.5, -1.9, 3.3), sheet=(0.3, -0.1, 1.6))

    def a5(S, u, lt, t):
        S.man.pose(t, talk=0.5 if t < T.l1(8) else 0.0, brow=-0.6 if t >= T.l0(9) else 0.3,
                   arms_fwd=(0.8, 0.0))
        K.cam_look((-1.0 + 1.5 * u, -12.0, 4.0), (-0.3, 0.0, 1.6), 26)
    add(T.l0(8), b5, a5, "maker", PAPER)

    # ---------------- 1976: two mathematicians and a computer ----------------
    def b6(S):
        K.box("floor", (0, 0, -0.05), (40, 40, 0.1), "conc_d")
        for k in range(3):
            K.box("cab%d" % k, (-2.6 + 2.0 * k, 1.5, 1.6), (1.7, 1.2, 3.2), "grey", bevel=0.05)
            for j in range(2):
                K.cyl("reel%d%d" % (k, j), (-3.0 + 2.0 * k + 0.8 * j, 0.88, 2.3), 0.33, 0.06, "dark",
                      rot=(math.pi / 2, 0, 0), verts=20)
            for j in range(5):
                K.box("led%d%d" % (k, j), (-3.2 + 2.0 * k + 0.25 * j, 0.88, 1.0), (0.12, 0.04, 0.12),
                      ("red", "yellow", "green", "lime", "orange")[j])
        S.tape = K.box("tape", (2.8, 0.2, 0.0), (0.9, 0.04, 0.01), "white")
        S.a = K.Bean("app", (-2.0, -2.2, 0.0), body="blue", h=1.15, hair="dark", rot=math.radians(-20))
        S.b = K.Bean("hak", (1.0, -2.4, 0.0), body="green", h=1.15, hair="wood_d", beard=True,
                     rot=math.radians(20))
        S.anchors.update(pc=(0.0, 1.5, 3.8))

    def a6(S, u, lt, t):
        S.a.pose(t, hop=0.3 if t >= T.l0(11) else 0.0, arms=(1.2, 1.2) if t >= T.l0(11) else (0.3, 0.3),
                 mouth=0.5 if t >= T.l0(11) else 0.0)
        S.b.pose(t + 0.4, hop=0.3 if t >= T.l0(11) else 0.0, arms=(1.2, 1.2) if t >= T.l0(11) else (0.3, 0.3),
                 talk=0.5 if t < T.l0(11) else 0.0)
        h = 0.2 + 1.6 * K.seg(t, T.l0(10), T.l1(11))
        S.tape.dimensions = (0.9, 0.04, h)
        S.tape.location = (2.8, 0.2, 2.4 - h / 2)
        K.cam_look((-0.5 + 1.0 * u, -13.5 + 1.5 * u, 3.0), (-0.3, 0.5, 1.8), 26)
    add(T.l0(10), b6, a6, "computer", LAB)

    # ---------------- teaser: a school building stands on little legs ----------------
    def b7(S):
        K.box("ground", (0, 0, -0.05), (80, 80, 0.1), "green")
        g = K.empty("school", (0, 0, 0.9))
        K.box("sc_body", (0, 0, 2.0), (8.0, 4.0, 4.0), "cream", parent=g)
        K.box("sc_roof", (0, 0, 4.15), (8.4, 4.4, 0.3), "brick", parent=g)
        for i in range(5):
            for j in range(2):
                K.box("sc_w%d%d" % (i, j), (-3.0 + 1.5 * i, -2.02, 1.2 + 1.5 * j), (0.8, 0.05, 0.8), "glass",
                      parent=g)
        S.legs = [K.cyl("leg%d" % i, (-3.5 + 1.75 * i, sy * 1.4, 0.45), 0.18, 0.9, "yellow", verts=10)
                  for i in range(5) for sy in (-1, 1)]
        S.school = g

    def a7(S, u, lt, t):
        S.school.location.x = 0.6 * u
        for k, l in enumerate(S.legs):
            l.location.x = -3.5 + 1.75 * (k // 2) + 0.6 * u
            l.location.z = 0.45 + (0.12 * abs(math.sin(t * 5)) if k % 2 else 0.12 * abs(math.cos(t * 5)))
        K.cam_orbit((0, 0, 2.5), 24.0, -25 + 12 * u, 12, 28)
    add(T.w(12, 3), b7, a7, "teaser", SUN)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="خريطة العالم", x=0.5, y=0.12, size=125, fill=Y_)
    add(type="card", t0=T.w(1, 5), t1=T.l1(1) + 0.1, text="بلدين متجاورين", x=0.5, y=0.13, size=100, bg=W_)
    add(type="emoji", t0=T.w(1, 6), t1=T.l1(1) + 0.1, code="274c", anchor="top", dy=-20, size=150)
    add(type="text", t0=T.l0(2), t1=T.l1(2) + 0.1, text="لكل خريطة؟", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="emoji", t0=T.l0(3), t1=T.l1(3) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(4, 6), t1=T.l1(4) + 0.1, text="عشرات الألوان", x=0.5, y=0.13, size=105, bg=R)
    add(type="text", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="أربعة!", x=0.5, y=0.13, size=170, fill=Y_)
    add(type="card", t0=T.w(6, 3), t1=T.l1(6) + 0.1, text="حين تلمس كل دولة", x=0.5, y=0.13, size=88,
        bg=W_)
    add(type="card", t0=T.w(7, 1), t1=T.l1(7) + 0.1, text="اللون الخامس", anchor="p5", dy=-40, size=95, bg=R)
    add(type="emoji", t0=T.w(7, 4), t1=T.l1(7) + 0.1, code="274c", x=0.5, y=0.22, size=130)
    add(type="card", t0=T.w(8, 3), t1=T.l1(8) + 0.1, text="قبل قرنين تقريبا", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(9, 1), t1=T.l1(9) + 0.1, text="بلا برهان", x=0.5, y=0.13, size=110, bg=R)
    add(type="card", t0=T.w(9, 3), t1=T.l1(9) + 0.1, text="أكثر من مئة عام", x=0.5, y=0.22, size=90, bg=W_)
    add(type="card", t0=T.w(10, 4), t1=T.l1(10) + 0.1, text="الحاسوب", anchor="pc", dy=-30, size=115, bg=Y_)
    add(type="card", t0=T.w(11, 1), t1=T.l1(11) + 0.1, text="أول النظريات الكبرى", x=0.5, y=0.13, size=95, bg=G_)
    add(type="card", t0=T.l0(12), t1=T.w(12, 3), text="تابعنا", x=0.5, y=0.14, size=115, bg=Y_)
    add(type="card", t0=T.w(12, 3), t1=T.l1(12) + 0.6, text="مبنى المدرسة", x=0.5, y=0.14, size=110, bg=W_)
    return O


def sfx(T):
    return [("pop", 0.2), ("pop", T.w(1, 5)), ("buzz", T.w(1, 6), -6), ("tick", T.l0(2)), ("sting", T.l0(3)),
            ("pop", T.l0(4)), ("groan", T.w(4, 6), -10), ("ding", T.w(5, 2)), ("pop", T.w(5, 2) + 0.4, -6),
            ("whoosh", T.w(6, 2), -8), ("boing", T.w(7, 2), -6), ("whoosh", T.w(7, 4), -8), ("stamp", T.w(8, 3)),
            ("groan", T.w(9, 1), -10), ("countdown", T.l0(10), -8), ("ding", T.w(11, 1)), ("ding", T.l0(12)),
            ("whoosh", T.w(12, 3), -6)]


def music_cues(T):
    return [(0.0, "Monkeys_Spinning_Monkeys.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled while you think; dead stop before «four»; lift as the map fills."""
    return [("muffle", T.l0(3), T.l1(4)), ("cut", T.l0(5) - 0.5, T.l0(5)), ("lift", T.l0(5), T.l1(6))]
