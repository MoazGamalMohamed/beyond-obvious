"""FS-Q058 «لغز البطاقات الأربع» — the Wason selection task, with colours and shapes.

Each card has a colour on one face and a shape on the other. On the table: red, blue, circle, square. Rule: if a face
is red, its back is a circle. Which cards must be turned to test the rule? Answer: the red card (its back must be a
circle) and the square card (if its back were red, the rule would be false). The circle card cannot break the rule
(nothing forbids blue behind a circle), and the blue card is irrelevant. In Wason's experiments with university
students, fewer than one in ten chose the right pair.
Sources: Wikipedia "Wason selection task" (Wason 1966/1968; under 10% correct); Wolfram Demonstrations "Wason's
Selection Task".

Cards lie on a table (z up), face up; flip = turn 180 degrees about the card's long axis.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["لون", "شكل", "الأحمر", "الأزرق", "الدائرة", "المربع", "القاعدة", "تقلب", "صحيح", "تفيدك",
             "ينساها", "كاذبة", "الجواب", "أخطأ", "الشاشة"]

TABLE = {"bg": "grad:2b1f4a:5a3f8a", "clouds": False, "vignette": 0.3}
DARK = {"bg": "grad:120c22:2c1d48", "clouds": False, "vignette": 0.45}
HALL = {"bg": "grad:ffe6c4:ffb98a", "clouds": False, "vignette": 0.25}
SKY = {"bg": "grad:9ad7ff:f4fbff", "clouds": True, "sun": (0.4, -0.6, 0.5)}

XS = (1.1, -1.1, 1.1, -1.1)      # 2 x 2 on the table, read right to left: red, blue / circle, square
YS = (1.5, 1.5, -1.5, -1.5)
NAMES = ("red", "blue", "circle", "square")


def deco(name, kind, parent, z):
    """the drawing on one face: a colour fills the face, a shape is drawn in navy on white."""
    if kind in ("red", "blue"):
        return K.box(name, (0, 0, z), (1.55, 2.25, 0.02), kind, parent=parent)
    if kind == "circle":
        return K.cyl(name, (0, 0, z), 0.55, 0.02, "navy", parent=parent, verts=40)
    return K.box(name, (0, 0, z), (1.0, 1.0, 0.02), "navy", parent=parent)


def card(name, loc, face, back):
    g = K.empty(name, loc)
    K.box(name + "_b", (0, 0, 0), (1.7, 2.4, 0.06), "white", parent=g, bevel=0.03)
    deco(name + "_f", face, g, 0.041)
    deco(name + "_k", back, g, -0.041)
    return g


def table(S, backs=("circle", "square", "blue", "red")):
    K.box("tabletop", (0, 0.0, -0.15), (7.0, 8.0, 0.3), "wood", bevel=0.1)
    K.box("floor", (0, 0.5, -3.5), (60, 40, 0.1), "wood_d")
    S.cards = [card("cd%d" % k, (XS[k], YS[k], 0.06), NAMES[k], backs[k]) for k in range(4)]
    S.anchors.update({"c%d" % k: (XS[k], YS[k], 1.0) for k in range(4)})
    S.anchors.update(table=(0, 0, 2.0))


def flip(g, f, lift=1.4):
    g.rotation_euler.y = math.pi * K.ease(f)
    g.location.z = 0.06 + lift * math.sin(math.pi * K.clamp(f))


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- one card turning in the air: a colour on one face, a shape on the other ----------------
    def b0(S):
        S.c = card("spin", (0, 0, 2.0), "red", "circle")
        S.c.rotation_euler.x = math.radians(70)
        S.anchors.update(card=(0, 0, 3.8))

    def a0(S, u, lt, t):
        S.c.rotation_euler = (math.radians(70), math.pi * K.ease(K.seg(t, T.w(0, 5), T.w(0, 7))), 0.4 * math.sin(t))
        K.cam_orbit((0, 0, 2.0), 7.5 - 0.6 * u, 0, 8, 30)
    add(0.0, b0, a0, "spin", TABLE)

    # ---------------- the four cards on the table ----------------
    def b1(S):
        table(S)

    def a1(S, u, lt, t):
        for k, g in enumerate(S.cards):
            tk = (T.w(1, 2), T.w(1, 4), T.w(2, 1), T.w(2, 3))[k]
            g.location.z = 0.06 + 0.35 * math.sin(math.pi * K.seg(t, tk, tk + 0.4))
        K.cam_orbit((0, 0, 0.0), 12.5 - 1.0 * u, -12 + 12 * u, 48, 30)
    add(T.l0(1), b1, a1, "table", TABLE)

    # ---------------- the rule: red in front means a circle behind ----------------
    def b3(S):
        S.c = card("rule", (0, 0, 1.8), "red", "circle")
        S.c.rotation_euler.x = math.radians(75)
        S.anchors.update(card=(0, 0, 3.6))

    def a3(S, u, lt, t):
        f = K.ease(K.seg(t, T.w(3, 6), T.w(3, 8)))
        S.c.rotation_euler = (math.radians(75), math.pi * f, 0)
        K.cam_orbit((0, 0, 1.6), 7.0, -6 + 6 * u, 6, 30)
    add(T.l0(3), b3, a3, "rule", TABLE)

    def a4(S, u, lt, t):
        K.cam_orbit((0, 0, 0.0), 12.5 - 1.0 * u, 8 - 8 * u, 52, 30)
    add(T.l0(4), b1, a4, "ask", TABLE)
    add(T.l0(5), b1, lambda S, u, lt, t: K.cam_orbit((0, 0, 0.0), 12.0 - 0.5 * u, 0, 56, 30), "pause", DARK)

    # ---------------- most people: red and circle. Red is right, circle tells nothing ----------------
    def a6(S, u, lt, t):
        for k in (0, 2):
            S.cards[k].location.z = 0.06 + 0.3 * K.ease(K.seg(t, T.w(6, 2), T.w(6, 3)))
        flip(S.cards[0], K.seg(t, T.l0(7), T.w(7, 3)))
        flip(S.cards[2], K.seg(t, T.l0(8), T.w(8, 1)))
        if t >= T.l0(8):
            S.cards[0].location.z = 0.06
        K.cam_orbit((0, 0, 0.0), 12.5 - 1.0 * u, -6 + 6 * u, 52, 30)
    add(T.l0(6), b1, a6, "wrong", TABLE)

    # ---------------- the forgotten card: the square. Red behind it would break the rule ----------------
    def a10(S, u, lt, t):
        for k in (0, 2):
            S.cards[k].rotation_euler.y = math.pi
        S.cards[3].location.z = 0.06 + 0.4 * K.ease(K.seg(t, T.w(10, 4), T.we(10)))
        flip(S.cards[3], K.seg(t, T.l0(11), T.w(11, 2)), lift=1.6)
        f = K.ease(K.seg(t, T.l0(10), T.w(10, 3)))
        K.cam_orbit((K.mix(0, -1.1, f), K.mix(0, -1.5, f), 0.0), K.mix(12.0, 6.5, f), 0, K.mix(52, 46, f), 30)
    add(T.l0(10), b1, a10, "square", TABLE)

    # ---------------- the answer: red and square ----------------
    def b12(S):
        table(S)
        S.glow = [K.box("gl%d" % k, (XS[k], YS[k], -0.02), (2.1, 2.8, 0.06), "lime") for k in (0, 3)]

    def a12(S, u, lt, t):
        for k in (0, 3):
            S.cards[k].location.z = 0.06 + 0.4 * K.ease(K.seg(t, T.w(12, 1), T.w(12, 2)))
        K.cam_orbit((0, 0, 0.0), 12.5 - 0.8 * u, 0, 56, 30)
    add(T.l0(12), b12, a12, "answer", TABLE)

    # ---------------- at the universities: most students got it wrong ----------------
    def b13(S):
        K.box("floor", (0, 4.0, -0.05), (40, 30, 0.1), "wood")
        S.st = []
        for r in (1, 2):
            K.box("riser%d" % r, (0, 1.0 + 2.6 * r + 0.4, 0.25 * r - 0.05), (13.0, 2.6, 0.5 * r), "wood_d")
        for r in range(3):
            for c in range(5):
                k = r * 5 + c
                K.box("dk%d" % k, (-4.8 + 2.4 * c, 1.0 + 2.6 * r - 0.75, 0.55 + 0.5 * r), (1.9, 0.7, 0.12), "wood_d")
                S.st.append(K.Bean("s%d" % k, (-4.8 + 2.4 * c, 1.0 + 2.6 * r, 0.5 * r), h=0.9,
                                   body=("red", "blue", "teal", "orange", "purple", "green")[k % 6],
                                   hair="ink" if k % 2 else None))
        S.anchors.update(class_=(0, 4.0, 4.0))

    def a13(S, u, lt, t):
        for k, b in enumerate(S.st):
            right = k == 7
            b.pose(t + 0.3 * k, arms=(1.2, 1.2) if right and t >= T.w(13, 3) else (0.3, 0.3),
                   brow=-0.6 if not right else 0.6, hop=0.2 if right and t >= T.w(13, 3) else 0.0)
        K.cam_orbit((0, 3.0, 1.4), 15.0 - 1.5 * u, 14 - 10 * u, 18, 30)
    add(T.l0(13), b13, a13, "students", HALL)

    # ---------------- teaser: a finger on a phone screen (FS-H059) ----------------
    def bt(S):
        import ep_h059 as P
        P.phone_scene(S)

    def at(S, u, lt, t):
        S.finger.location.z = 3.2 - 1.0 * K.ease(K.seg(t, T.w(14, 4), T.w(14, 6)))
        K.cam_orbit((0, 0, 0.6), 9.0 - 1.0 * u, -20 + 10 * u, 40, 30)
    add(T.w(14, 2), bt, at, "teaser", SKY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90)
    add(type="card", t0=0.1, t1=T.w(0, 5), text="لون", x=0.5, y=0.13, size=120, bg=R)
    add(type="card", t0=T.w(0, 5), t1=T.l1(0) + 0.1, text="شكل", x=0.5, y=0.13, size=120, bg=W_)
    for k, (txt, li, wi) in enumerate((("الأحمر", 1, 2), ("الأزرق", 1, 4), ("الدائرة", 2, 1), ("المربع", 2, 3))):
        add(type="card", t0=T.w(li, wi), t1=T.l1(2) + 0.1, text=txt, anchor="c%d" % k, dy=-110 + 70 * (k % 2), size=70,
            bg=W_)
    add(type="card", t0=T.w(3, 0), t1=T.l1(3) + 0.1, text="القاعدة", x=0.5, y=0.1, size=110, bg=Y_)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="إذا كان الوجه أحمر", x=0.5, y=0.18, size=85, bg=W_)
    add(type="card", t0=T.w(3, 6), t1=T.l1(3) + 0.1, text="فعلى ظهره دائرة", x=0.5, y=0.25, size=85, bg=W_)
    add(type="text", t0=T.l0(4), t1=T.l1(4) + 0.1, text="أي البطاقات تقلب؟", x=0.5, y=0.12, size=105, fill=Y_)
    add(type="emoji", t0=T.l0(5), t1=T.l1(5) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="الأحمر والدائرة", x=0.5, y=0.12, size=100, bg=W_)
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="صحيح", anchor="c0", dy=-80, size=105, bg=G_)
    add(type="emoji", t0=T.w(7, 2), t1=T.l1(7) + 0.1, code="2705", x=0.5, y=0.14, size=120)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="لا تفيدك", anchor="c2", dy=-80, size=100, bg=R)
    add(type="card", t0=T.w(9, 5), t1=T.l1(9) + 0.1, text="الأزرق", anchor="c2", dy=-80, size=100, bg=W_)
    add(type="card", t0=T.w(10, 4), t1=T.l1(10) + 0.1, text="المربع", anchor="c3", dy=-90, size=110, bg=Y_)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="كاذبة", x=0.5, y=0.13, size=120, bg=R)
    add(type="emoji", t0=T.w(11, 3), t1=T.l1(11) + 0.1, code="274c", x=0.5, y=0.22, size=110)
    add(type="card", t0=T.w(12, 2), t1=T.l1(12) + 0.1, text="الأحمر", anchor="c0", dy=-80, size=100, bg=G_)
    add(type="card", t0=T.w(12, 4), t1=T.l1(12) + 0.1, text="المربع", anchor="c3", dy=-80, size=100, bg=G_)
    add(type="card", t0=T.w(12, 0), t1=T.l1(12) + 0.1, text="الجواب", x=0.5, y=0.12, size=115, bg=Y_)
    add(type="card", t0=T.w(13, 3), t1=T.l1(13) + 0.1, text="أخطأ أكثر الطلاب", x=0.5, y=0.12, size=100, bg=R)
    add(type="card", t0=T.l0(14), t1=T.w(14, 2), text="تابعنا", x=0.5, y=0.14, size=115, bg=Y_)
    add(type="card", t0=T.w(14, 2), t1=T.l1(14) + 0.6, text="الشاشة", x=0.5, y=0.14, size=115, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -10), ("pop", T.w(1, 2)), ("pop", T.w(1, 4)), ("pop", T.w(2, 1)), ("pop", T.w(2, 3)),
            ("stamp", T.l0(3)), ("whoosh", T.w(3, 6), -8), ("pop", T.l0(4)), ("sting", T.l0(5)),
            ("pop", T.w(6, 2)), ("whoosh", T.l0(7), -8), ("ding", T.w(7, 2)), ("whoosh", T.l0(8), -8),
            ("groan", T.w(8, 2), -10), ("sting", T.w(10, 4)), ("whoosh", T.l0(11), -6), ("buzz", T.w(11, 3)),
            ("ding", T.w(12, 1)), ("groan", T.w(13, 3), -8), ("ding", T.l0(14)), ("pop", T.w(14, 2))]


def music_cues(T):
    return [(0.0, "Sneaky_Snitch.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; dead stop before the forgotten card; lift on the answer."""
    return [("muffle", T.l0(5), T.l1(5)), ("cut", T.l0(10) - 0.5, T.l0(10)), ("lift", T.l0(12), T.l1(12))]
