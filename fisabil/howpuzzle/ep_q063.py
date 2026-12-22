"""FS-Q063 «لغز مكعبي التقويم» — two cubes that show every day of the month (Apr 23).

Puzzle check (classic "calendar cubes", e.g. Martin Gardner; Wikipedia "Calendar cubes"): two cubes with one digit
per face must show every date 01 .. 31. 11 needs 1 on both cubes and 22 needs 2 on both; 01 .. 09 need 0 next to
every digit 1 .. 9, so 0 must be on both cubes too. That uses 6 of the 12 faces, leaving 6 faces for the 7 digits
3, 4, 5, 6, 7, 8, 9. The trick: a 6 turned upside down reads as 9, so 9 needs no face. One solution:
cube A = 0 1 2 3 4 5, cube B = 0 1 2 6 7 8.

Digits are built in 3D as seven-segment numerals (a 6 rotated half a turn IS a 9 in this style, so the reveal is a
real rotation, not a swap). Cubes stand on a wooden desk; cube edge = 2 units.
"""
import math

try:
    import kit3d as K
except ImportError:      # post.py imports this file outside Blender
    K = None

HIGHLIGHT = ["مكعبان", "رقما", "الثلاثين", "المكعبين", "مرتين", "الصفر", "ستة", "سبعة", "الحيلة", "تسعة",
             "الرقمين", "الشهر", "الأبراج", "عشر", "والعشرون"]

DESK = {"bg": "grad:5a3b8c:c7a6ff", "clouds": False, "vignette": 0.3}
DARK = {"bg": "grad:0e1430:28306a", "clouds": False, "vignette": 0.4}
MINT = {"bg": "grad:1f7a6a:b9f2dc", "clouds": False, "vignette": 0.25}
SKY = {"bg": "sky", "clouds": True, "sun": (0.5, -0.6, 0.6)}

E = 2.0                                     # cube edge
SEG = {0: "abcdef", 1: "bc", 2: "abged", 3: "abgcd", 4: "fgbc", 5: "afgcd", 6: "afgedc", 7: "abc",
       8: "abcdefg", 9: "abcdfg"}
CUBE_A = (0, 1, 2, 3, 4, 5)
CUBE_B = (0, 1, 2, 6, 7, 8)


def digit(name, d, parent, s=1.0, col="ink", plane="front"):
    """seven-segment numeral centred on its empty; plane 'front' = drawn in xz facing -y, 'up' = in xy facing +z.
    Returns the empty (rotate it about its normal to turn the digit)."""
    g = K.empty(name, (0, 0, 0), parent=parent, rot=(-math.pi / 2, 0, 0) if plane == "up" else (0, 0, 0))
    w, h, th = 0.42 * s, 0.42 * s, 0.11 * s
    seg = {"a": ((0, h), (w, th)), "g": ((0, 0), (w, th)), "d": ((0, -h), (w, th)),
           "f": ((-w / 2, h / 2), (th, h)), "b": ((w / 2, h / 2), (th, h)),
           "e": ((-w / 2, -h / 2), (th, h)), "c": ((w / 2, -h / 2), (th, h))}
    parts = []
    for k in SEG[d]:
        (x, z), (sx, sz) = seg[k]
        parts.append(K.box(name + "_" + k, (x, -0.03, z), (sx, 0.05, sz), col, parent=g))
    K.join(parts, name + "_num")
    return g


def cube(name, loc, col):
    g = K.empty(name, loc)
    K.box(name + "_b", (0, 0, 0), (E, E, E), col, parent=g, bevel=0.12)
    return g


def front_digit(S, cube_g, key, d):
    """a digit standing on the cube's front face (y = -E/2)."""
    holder = K.empty(key + "_h", (0, -E / 2 - 0.005, 0), parent=cube_g)
    digit(key, d, holder, s=1.9)
    return holder


def net(S, name, origin, col, digits=None, show=0):
    """a cube unfolded flat on the desk (a cross of six squares); digits[i] drawn on square i if i < show."""
    x0, y0 = origin
    cells = [(0, 1), (-1, 0), (0, 0), (1, 0), (2, 0), (0, -1)]
    S.cells[name] = []
    for i, (cx, cy) in enumerate(cells):
        x, y = x0 + 1.05 * cx, y0 + 1.05 * cy
        K.box("%s_sq%d" % (name, i), (x, y, 0.03), (1.0, 1.0, 0.06), col)
        S.cells[name].append((x, y))
    return cells


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b0(S):
        K.box("desk", (0, 0, -0.15), (30, 20, 0.3), "wood")
        K.box("stand", (0, 0.4, 0.08), (5.4, 2.8, 0.16), "wood_d")
        S.ca = cube("ca", (-1.15, 0, 0.16 + E / 2), "white")
        S.cb = cube("cb", (1.15, 0, 0.16 + E / 2), "cream")
        S.dg = {}
        for side, cg in (("a", S.ca), ("b", S.cb)):
            for d in range(10):
                h = front_digit(S, cg, "d%s%d" % (side, d), d)
                K.hide(h, True)
                S.dg[(side, d)] = h
        S.anchors.update(cubes=(0, 0, 2.9), ca=(-1.15, -1.0, 2.6), cb=(1.15, -1.0, 2.6))

    def show_pair(S, da, db, t=None, spin=0.0):
        for (side, d), h in S.dg.items():
            K.hide(h, d != (da if side == "a" else db))
        S.ca.rotation_euler.z = spin
        S.cb.rotation_euler.z = -spin

    def a0(S, u, lt, t):
        if t < T.l0(2):
            show_pair(S, 3, 1)
        else:   # the days roll by: 01 .. 31 (the cubes flick through dates)
            day = 1 + int(30 * K.seg(t, T.l0(2), T.l1(3)))
            show_pair(S, day // 10, day % 10)
        spin = 0.0
        if T.l0(1) <= t < T.l1(1):
            spin = 2 * math.pi * K.ease(K.seg(t, T.l0(1), T.l1(1)))
        S.ca.rotation_euler.z, S.cb.rotation_euler.z = spin, -spin
        K.cam_orbit((0, 0, 1.3), 15.0 - 1.5 * u, -18 + 22 * u, 12, 32)
    add(0.0, b0, a0, "cubes", DESK)

    # ---------------- unfold: twelve blank faces ----------------
    def b1(S):
        K.box("desk", (0, 0, -0.15), (30, 20, 0.3), "wood")
        S.cells = {}
        net(S, "A", (-2.6, 0.2), "white")
        net(S, "B", (2.0, 0.2), "cream")
        S.nums = {}
        S.anchors.update(nets=(0, 0.2, 1.5), A=(-2.6, 1.6, 0.6), B=(2.0, 1.6, 0.6))

    def put_digits(S, name, ds, t_in):
        """digits appear (pop down) on the first len(ds) squares of the net."""
        for i, d in enumerate(ds):
            key = "%s%d" % (name, i)
            if key not in S.nums:
                x, y = S.cells[name][i]
                g = K.empty(key + "_e", (x, y, 0.07))
                digit(key, d, g, s=0.95, plane="up", col="ink")
                S.nums[key] = g
            p = K.ease(K.seg(S.T_now, t_in[i], t_in[i] + 0.25))
            S.nums[key].location.z = 0.07 + 1.5 * (1 - p)
            K.hide(S.nums[key], p <= 0.0)

    def a1(S, u, lt, t):
        K.cam_look((0.2, -4.5 - 0.6 * u, 17.0), (0.2, 0.0, 0.0), 24)
    add(T.l0(4), b1, a1, "nets", MINT)
    add(T.l0(5), b1, a1, "pause", DARK)

    # ---------------- 11 and 22 need a digit twice ----------------
    def a2(S, u, lt, t):
        if t < T.l0(7):
            show_pair(S, 1, 1)
        elif t < T.l0(8):
            show_pair(S, 2, 2)
        else:   # zero before the small numbers: 01 .. 09
            show_pair(S, 0, 1 + int(8.99 * K.seg(t, T.w(8, 2), T.l1(8))))
        K.cam_orbit((0, 0, 1.3), 13.0, -8 + 16 * u, 10, 32)
    add(T.l0(6), b0, a2, "twice", DESK)

    # ---------------- 0 1 2 on both nets; six faces left for seven digits ----------------
    def b3(S):
        b1(S)
        S.left = {}
        for k, d in enumerate((3, 4, 5, 6, 7, 8, 9)):
            g = K.empty("fl%d" % d, (-3.0 + 1.0 * k, -3.0, 0.07))
            digit("fd%d" % d, d, g, s=0.95, plane="up", col="purple")
            S.left[d] = g
        S.anchors.update(left=(0.0, -3.0, 0.8))

    def a3(S, u, lt, t):
        S.T_now = t
        tA = [T.w(9, 1), T.w(9, 2), T.w(9, 3)]
        put_digits(S, "A", (0, 1, 2), tA)
        put_digits(S, "B", (0, 1, 2), [x + 0.15 for x in tA])
        show_left = t >= T.l0(10)
        for d, g in S.left.items():
            K.hide(g, not show_left)
            g.location.z = 0.07 + (0.5 * abs(math.sin(t * 6)) if d == 9 and t >= T.w(10, 5) else 0.0)
        K.cam_look((0.2, -5.5, 16.5), (0.2, -1.2, 0.0), 24)
    add(T.l0(9), b3, a3, "zero12", MINT)

    # ---------------- the trick: a 6 turned upside down is a 9 ----------------
    def b4(S):
        K.box("desk", (0, 0, -0.15), (30, 20, 0.3), "wood")
        S.big = K.empty("big", (0, 0, 2.2))
        K.box("card", (0, 0.06, 0), (3.2, 0.1, 4.0), "white", parent=S.big, bevel=0.1)
        digit("six", 6, S.big, s=3.4, col="red")
        S.anchors.update(big=(0, 0, 4.8))

    def a4(S, u, lt, t):
        r = math.pi * K.ease(K.seg(t, T.w(12, 2), T.w(12, 4)))
        S.big.rotation_euler.y = r
        K.cam_look((0, -15.0 + 2.0 * u, 2.6), (0, 0, 2.2), 30)
    add(T.l0(11), b4, a4, "flip", DESK)

    # ---------------- the finished nets; the cubes show 31 ----------------
    def b5(S):
        b1(S)

    def a5(S, u, lt, t):
        S.T_now = t
        put_digits(S, "A", CUBE_A, [T.l0(13) - 1.0] * 6)
        put_digits(S, "B", CUBE_B, [T.l0(13) - 1.0] * 3 + [T.l0(13) + 0.15 * k for k in range(3)])
        K.cam_look((0.2, -4.5, 17.0), (0.2, 0.0, 0.0), 24)
    add(T.l0(13), b5, a5, "done", MINT)

    # ---------------- teaser: a water tower above the roofs ----------------
    def b6(S):
        K.box("ground", (0, 0, -0.05), (200, 200, 0.1), "green")
        for k in range(8):
            K.box("house%d" % k, (-14 + 4 * k, -6 + 2 * (k % 2), 1.2), (3.0, 3.0, 2.4), ("brick", "cream")[k % 2])
        for k in range(4):
            a = math.pi / 2 * k + math.pi / 4
            K.cyl_between("twl%d" % k, (2.4 * math.cos(a), 2.4 * math.sin(a) + 4, 0),
                          (1.4 * math.cos(a), 1.4 * math.sin(a) + 4, 14), 0.25, "grey")
        K.cyl("tank", (0, 4, 15.5), 3.2, 3.2, "teal", verts=32)
        K.cyl("tank_top", (0, 4, 17.5), 3.2, 0.8, "teal", r2=0.3, verts=32)

    def a6(S, u, lt, t):
        K.cam_orbit((0, 4, 9.0), 42.0, -30 + 20 * u, 8, 30)
    add(T.w(14, 5), b6, a6, "teaser", SKY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="مكعبان يعرضان التاريخ", x=0.5, y=0.12, size=100, fill=Y_)
    add(type="card", t0=T.w(2, 2), t1=T.l1(3) + 0.1, text="أيام الشهر", x=0.5, y=0.13, size=110, bg=W_)
    add(type="text", t0=T.l0(4), t1=T.l1(4) + 0.1, text="كيف تضع الأرقام؟", x=0.5, y=0.12, size=105, fill=Y_)
    add(type="emoji", t0=T.l0(5), t1=T.l1(5) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(6, 5), t1=T.l1(6) + 0.1, text="مرتين", x=0.5, y=0.13, size=120, bg=Y_)
    add(type="card", t0=T.l0(8), t1=T.l1(8) + 0.1, text="الصفر", x=0.5, y=0.13, size=120, bg=W_)
    add(type="card", t0=T.w(9, 3), t1=T.l1(9) + 0.1, text="على المكعبين معا", x=0.5, y=0.13, size=95, bg=W_)
    add(type="card", t0=T.w(10, 2), t1=T.l1(10) + 0.1, text="الأوجه الباقية ستة", anchor="nets", dy=-40,
        size=88, bg=W_)
    add(type="card", t0=T.w(10, 3), t1=T.l1(10) + 0.1, text="الأرقام الباقية سبعة", anchor="left", dy=60,
        size=88, bg=R)
    add(type="text", t0=T.l0(11), t1=T.l1(11) + 0.1, text="الحيلة", x=0.5, y=0.12, size=140, fill=Y_)
    add(type="card", t0=T.w(12, 4), t1=T.l1(12) + 0.1, text="تسعة!", x=0.5, y=0.13, size=140, bg=G_)
    add(type="card", t0=T.w(13, 3), t1=T.l1(13) + 0.1, text="يكتمل الشهر", x=0.5, y=0.13, size=110, bg=G_)
    add(type="emoji", t0=T.w(13, 3), t1=T.l1(13) + 0.1, code="2705", x=0.5, y=0.22, size=120)
    add(type="card", t0=T.l0(14), t1=T.w(14, 5), text="تابعنا", x=0.5, y=0.14, size=115, bg=Y_)
    add(type="card", t0=T.w(14, 5), t1=T.l1(14) + 0.6, text="فوق الأبراج", x=0.5, y=0.14, size=110, bg=W_)
    return O


def sfx(T):
    return [("pop", 0.2), ("whoosh", T.l0(1), -8), ("tick", T.l0(2), -6), ("tick", T.l0(3), -6),
            ("whoosh", T.l0(4), -8), ("sting", T.l0(5)), ("pop", T.l0(6)), ("pop", T.l0(7)), ("pop", T.l0(8)),
            ("pop", T.w(9, 1)), ("pop", T.w(9, 2)), ("pop", T.w(9, 3)), ("boing", T.w(10, 5), -6),
            ("riser", T.l0(11), -10), ("whoosh", T.w(12, 2), -6), ("ding", T.w(12, 4)), ("ding", T.w(13, 3)),
            ("ding", T.l0(14)), ("whoosh", T.w(14, 5), -6)]


def music_cues(T):
    return [(0.0, "Quirky_Dog.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled while you think; dead stop before «here is the trick»; lift as the month completes."""
    return [("muffle", T.l0(5), T.l1(5)), ("cut", T.l0(11) - 0.5, T.l0(11)), ("lift", T.l0(12), T.l1(13))]
