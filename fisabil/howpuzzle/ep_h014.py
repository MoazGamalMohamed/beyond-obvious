"""FS-H014 «كيف بردوا خرسانة سد هوفر» — cooling the concrete of Hoover Dam.

Facts (US Bureau of Reclamation, "Hoover Dam: Concrete"; ASCE landmark): concrete releases heat as it sets (heat of
hydration); poured as one mass the dam was estimated to need over a century (about 125 years) to cool, and uneven
cooling would shrink and crack it; the dam was built in 1931-1936 in Black Canyon as many columns and blocks poured in
lifts; about 582 miles (over 900 km) of 1-inch steel pipe were laid in the concrete; river water ran through first,
then chilled water from a refrigeration plant; the dam cooled in under two years; afterwards the pipes were filled with
grout, and the joints between the columns were grouted so the dam acts as one piece; it has held the Colorado River
for nearly a century.

Dam drawn in a canyon: upstream face at y = UP (water side, +y), downstream face sloping toward -y.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["مئة", "سنه", "هوفر", "أمريكا", "الثلاثينيات", "الحراره", "انكمش", "وتشقق", "الأعمدة", "والكتل",
             "طبقات", "الأنابيب", "تسعمئة", "كيلومتر", "المثلج", "التبريد", "سنتين", "بالإسمنت", "فتماسك", "قرن",
             "الميلاد"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
DAY = {"bg": "grad:9fd8ff:ffe6b8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
HOT = {"bg": "grad:ffb37a:c0503a", "clouds": False, "vignette": 0.3}
FACT = {"bg": "grad:2a2440:6a4a7a", "clouds": False, "vignette": 0.25}

GW, DH, UP = 16.0, 18.0, 2.0          # canyon gap, dam height, upstream face y
NX, NZ = 6, 6                          # columns and lifts
BW, BHT = GW / NX, DH / NZ


def thick(z):
    return 10.0 - 7.0 * z / DH


def canyon(S, water=True):
    K.box("ground", (0, 0, -0.3), (200, 200, 0.6), "sand_d")
    for sx in (-1, 1):
        K.box("cliff%d" % (sx > 0), (sx * (GW / 2 + 7), 4, 11), (14, 44, 22), "clayrock")
        K.box("ledge%d" % (sx > 0), (sx * (GW / 2 + 16), 4, 7), (8, 44, 14), "rock")
    if water:
        K.box("lake", (0, UP + 12, 7.5), (GW + 0.1, 24, 15), "water")
        K.box("river", (0, -22, 0.05), (5, 34, 0.1), "water")


def blocks(S):
    S.blk, S.hot = [], []
    for k in range(NZ):
        z0 = k * BHT
        th = thick(z0 + BHT / 2)
        for i in range(NX):
            x = -GW / 2 + BW * (i + 0.5)
            loc = (x, UP - th / 2, z0 + BHT / 2)
            size = (BW - 0.16, th, BHT - 0.12)
            S.blk.append((k, i, K.box("b%d_%d" % (k, i), loc, size, "concrete")))
            S.hot.append(K.box("h%d_%d" % (k, i), loc, (size[0] + 0.02, size[1] + 0.02, size[2] + 0.02), "orange"))
    prof = [(UP - 10.0, 0.0), (UP, 0.0), (UP, DH), (UP - 3.0, DH)]       # (y, z), extruded along x
    S.mono = K.poly_prism("mono", prof, GW, "concrete", rot=(0, 0, math.pi / 2))
    S.mono_hot = K.poly_prism("monoh", [(y - 0.02, z) for y, z in prof], GW + 0.04, "orange", rot=(0, 0, math.pi / 2))
    S.anchors.update(dam=(0, -2, DH + 2.5), mid=(0, -3, DH / 2), base=(0, -6, 2.0))


def dam_state(S, T, t):
    """pour lift by lift (lines 5-6), hot until the cooling (line 10), joints closed at line 12."""
    p0, p1 = T.w(5, 0), T.l1(6)
    c0, c1 = T.w(10, 0), T.w(10, 6)
    mono = t < T.l0(5) or t >= T.w(12, 4)
    K.hide(S.mono, not mono)
    K.hide(S.mono_hot, not (t < T.l0(5)))
    for n, (k, i, o) in enumerate(S.blk):
        order = k * NX + (i * 3) % NX
        ta = p0 + (p1 - p0) * order / (NX * NZ)
        on = (not mono) and t >= ta
        g = K.ease_out(K.seg(t, ta, ta + 0.3))
        o.scale = (1, 1, max(0.02, g))
        K.hide(o, not on)
        hot = on and t < c0 + (c1 - c0) * n / len(S.blk)
        K.hide(S.hot[n], not hot)
        S.hot[n].scale = (1, 1, max(0.02, g))


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def bd(S):
        canyon(S, water=True)
        blocks(S)

    def a0(S, u, lt, t):
        K.cam_path(u, P((0, 0, 8), 40, -4, 30, 28), P((0, 2, 8), 52, 4, 34, 28))
        dam_state(S, T, t)
    add(0.0, bd, a0, "hook", HOT)

    def a1(S, u, lt, t):
        K.cam_path(u, P((0, 4, 6), 66, 2, 36, 28), P((0, 2, 7), 56, -4, 30, 28))
        dam_state(S, T, t)
        K.hide(S.mono_hot)
    add(T.l0(1), bd, a1, "dam", DAY)

    # 3-4 why: one hot mass cools from the outside and cracks
    def b3(S):
        K.box("floor", (0, 0, -0.3), (40, 40, 0.6), "dark")
        S.core = K.box("core", (0, 0, 3.0), (5.6, 5.6, 5.6), "orange")
        S.skin = K.shell("skin", 3.25, 3.25, 6.2, 0.35, "n2", loc=(0, 0, -0.1), seg=4, rot=(0, 0, math.pi / 4))
        S.cracks = []
        for k in range(5):
            a = -0.6 + 0.3 * k
            S.cracks.append(K.box("cr%d" % k, (-2.6 + 1.3 * k, -3.3, 3.0 + 1.2 * math.sin(k * 1.7)), (0.08, 0.1, 2.4),
                                  "ink", rot=(0, a, 0)))
        S.anchors.update(block=(0, -3, 6.8), skin=(2.5, -3, 4.5))
    def a3(S, u, lt, t):
        K.cam_path(u, P((0, 0, 3.0), 17, -30, 18, 28), P((0, 0, 3.0), 15, -18, 14, 28))
        sk = K.seg(t, T.w(4, 2), T.w(4, 2) + 0.5)
        K.hide(S.skin, sk <= 0)
        shrink = K.seg(t, T.w(4, 5), T.w(4, 5) + 0.4)
        S.skin.scale = (1 - 0.04 * shrink, 1 - 0.04 * shrink, 1)
        for k, c in enumerate(S.cracks):
            g = K.seg(t, T.w(4, 6) + 0.08 * k, T.w(4, 6) + 0.08 * k + 0.25)
            K.hide(c, g <= 0)
            c.scale = (1, 1, max(0.02, g))
    add(T.l0(3), b3, a3, "heat", HOT)

    def a5(S, u, lt, t):
        K.cam_path(u, P((0, -1, 8), 46, -6, 30, 28), P((0, -1, 8), 42, 4, 26, 28))
        dam_state(S, T, t)
    add(T.l0(5), lambda S: (canyon(S, water=False), blocks(S)), a5, "pour", DAY)

    # 7-11 the pipes laid on top of a fresh lift
    def b7(S):
        K.box("floor", (0, 0, -0.3), (60, 60, 0.6), "dark")
        S.lift = K.box("lift", (0, 0, 1.0), (10, 6, 2.0), "concrete")
        S.lift_hot = K.box("lifth", (0, 0, 1.0), (10.04, 6.04, 2.04), "orange")
        path = []
        for r in range(5):
            y = -2.4 + 1.2 * r
            xs = (-4.4, 4.4) if r % 2 == 0 else (4.4, -4.4)
            path += [(xs[0], y), (xs[1], y)]
        S.path = [(x, y, 2.12) for x, y in path]
        S.pipe, S.pipe_g = [], []
        for k in range(len(S.path) - 1):
            S.pipe.append(K.cyl_between("p%d" % k, S.path[k], S.path[k + 1], 0.12, "grey"))
            S.pipe_g.append(K.cyl_between("pg%d" % k, S.path[k], S.path[k + 1], 0.13, "conc_d"))
        S.plant = K.box("plant", (-7.6, -2.4, 1.6), (2.6, 2.2, 3.2), "white", bevel=0.08)
        K.cyl_between("feed", (-6.3, -2.4, 2.12), S.path[0], 0.12, "grey")
        S.dots = [K.sphere("d%d" % k, (0, 0, 0), 0.2, "water", seg=10, rings=6) for k in range(14)]
        S.anchors.update(pipes=(0, -2.4, 3.0), plant=(-7.6, -2.4, 3.8), lift=(0, -3, 2.4))
    def a7(S, u, lt, t):
        if t < T.l0(9):
            K.cam_path(K.seg(t, T.l0(7), T.l0(9)), P((0, 0, 1.6), 16, -20, 40, 28), P((0.6, 0, 1.6), 15, -6, 46, 28))
        else:
            K.cam_path(K.seg(t, T.l0(9), T.l1(11)), P((1.4, 0.4, 1.6), 17, -24, 42, 28), P((1.0, 0.2, 1.6), 15, -8, 46, 28))
        lay = [K.seg(t, T.w(7, 3) + 0.08 * k, T.w(7, 3) + 0.08 * k + 0.25) for k in range(len(S.pipe))]
        grout = t >= T.w(11, 1)
        for k, (p, pg) in enumerate(zip(S.pipe, S.pipe_g)):
            K.hide(p, lay[k] <= 0 or grout)
            K.hide(pg, not grout)
        K.hide(S.lift_hot, t >= T.w(10, 5))
        flow = T.w(9, 0) <= t < T.w(11, 1)
        cold = t >= T.w(9, 6)
        segs = len(S.path) - 1
        for k, d in enumerate(S.dots):
            K.hide(d, not flow)
            s = ((t * 1.6 + k * segs / len(S.dots)) % segs)
            j = int(s)
            f = s - j
            a, b = S.path[j], S.path[j + 1]
            d.location = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, 2.12 + 0.05)
            d.scale = (0.8, 0.8, 0.8) if not cold else (1.1, 1.1, 1.1)
        K.hide(S.plant, t < T.w(9, 9))
    add(T.l0(7), b7, a7, "pipes", FACT)

    def a12(S, u, lt, t):
        K.cam_path(u, P((0, 0, 8), 44, -4, 28, 28), P((0, 6, 6), 74, 4, 38, 28))
        dam_state(S, T, t)
    add(T.l0(12), bd, a12, "whole", DAY)

    # 14 tomorrow: a class and a birthday cake
    def b14(S):
        K.box("floor", (0, 0, -0.3), (40, 40, 0.6), "wood")
        K.box("board", (0, 4.0, 3.0), (8, 0.2, 3.2), "green")
        S.kids = [K.Bean("k%d" % k, (-3.0 + 1.5 * (k % 5), -0.5 + 1.4 * (k // 5), 0), h=0.7,
                         body=["red", "blue", "green", "purple", "orange", "teal"][k % 6]) for k in range(15)]
        S.anchors.update(class_=(0, 0, 2.6))
    def a14(S, u, lt, t):
        K.cam_path(u, P((0, 0.5, 0.8), 12, -14, 20, 28), P((0, 0.5, 0.8), 10.5, 0, 18, 28))
        for k, b in enumerate(S.kids):
            b.pose(t + 0.3 * k, hop=0.15 if (k % 4 == 0 and t > T.w(14, 9)) else 0.0, mouth=0.3)
    add(T.w(14, 4), b14, a14, "teaser", DAY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 6), text="سد يغلي من الداخل؟", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="emoji", t0=T.w(0, 6), t1=T.l1(0) + 0.1, code="23f3", x=0.3, y=0.13, size=130)
    add(type="card", t0=T.w(0, 8), t1=T.l1(0) + 0.1, text="أكثر من 100 سنة", x=0.62, y=0.13, size=95, bg=R)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="سد هوفر", anchor="dam", dy=-40, size=110, bg=Y_)
    add(type="card", t0=T.w(2, 2), t1=T.l1(2) + 0.1, text="الثلاثينيات", x=0.5, y=0.13, size=105, bg=W_)
    add(type="emoji", t0=T.w(3, 3), t1=T.l1(3) + 0.1, code="1f321", anchor="block", size=140)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="السطح", anchor="skin", dx=60, size=95, bg=B)
    add(type="card", t0=T.w(4, 6), t1=T.l1(4) + 0.1, text="وتشقق", x=0.5, y=0.13, size=110, bg=R)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="الأعمدة والكتل", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(6, 3), t1=T.l1(6) + 0.1, text="طبقات", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(7, 4), t1=T.l1(7) + 0.1, text="الأنابيب", anchor="pipes", dy=-60, size=100, bg=W_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="أكثر من 900 كيلومتر", x=0.5, y=0.13, size=92, bg=Y_)
    add(type="emoji", t0=T.w(9, 3), t1=T.w(9, 6), code="1f30a", x=0.5, y=0.13, size=140)
    add(type="emoji", t0=T.w(9, 6), t1=T.l1(9) + 0.1, code="1f9ca", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.w(9, 9), t1=T.l1(9) + 0.1, text="مصنع التبريد", anchor="plant", dy=-60, size=90, bg=B)
    add(type="card", t0=T.w(10, 8), t1=T.l1(10) + 0.1, text="أقل من سنتين", x=0.5, y=0.13, size=100, bg=G_)
    add(type="card", t0=T.w(11, 4), t1=T.l1(11) + 0.1, text="الإسمنت", anchor="pipes", dy=-60, size=100, bg=W_)
    add(type="emoji", t0=T.w(12, 4), t1=T.l1(12) + 0.1, code="2705", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.w(13, 5), t1=T.l1(13) + 0.1, text="قرابة قرن", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.l0(14), t1=T.w(14, 4), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y_)
    add(type="emoji", t0=T.l0(14) + 0.1, t1=T.w(14, 4), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="غدا: يوم الميلاد", x=0.5, y=0.14, size=100, bg=W_)
    add(type="emoji", t0=T.w(14, 9), t1=T.l1(14) + 0.6, code="1f382", anchor="class_", dy=-60, size=130)
    return O


def sfx(T):
    return [("whoosh", 0.1), ("fizz", T.w(0, 6), -8), ("boing", T.w(0, 8)), ("whoosh", T.l0(1), -6),
            ("splash", T.w(1, 2), -10), ("ding", T.w(2, 2)), ("fizz", T.w(3, 3), -6), ("groan", T.w(4, 5), -8),
            ("thud", T.w(4, 6)), ("pour", T.w(5, 0), -6), ("pop", T.w(6, 3)), ("clang", T.w(7, 3), -8),
            ("ding", T.w(8, 2)), ("pour", T.w(9, 0), -8), ("bubble", T.w(9, 6), -8), ("air", T.w(10, 0), -10),
            ("ding", T.w(10, 8)), ("pour", T.w(11, 1), -8), ("thud", T.w(12, 4)), ("ding", T.w(13, 5)),
            ("ding", T.l0(14)), ("pop", T.w(14, 9))]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled while the concrete cracks; a stop before the pipes idea; lifted when the dam is whole."""
    return [("muffle", T.l0(3), T.l1(4)), ("cut", T.l1(6), T.l0(7)), ("lift", T.w(12, 4), T.l1(13))]
