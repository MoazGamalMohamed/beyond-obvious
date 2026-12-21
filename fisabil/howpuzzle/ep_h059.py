"""FS-H059 «كيف تشعر الشاشة بإصبعك» — the projected-capacitive touchscreen.

Facts (checked): under the cover glass of a phone lies a grid of transparent electrodes (indium tin oxide), one set
of lines running along the length and one across. At each crossing the two lines hold an electric field (a small
capacitor). A finger conducts electricity, so near a crossing it draws away part of that field and the stored charge
there drops; the controller scans every row and column many tens of times a second (typically 60-240 Hz), finds the
crossings that changed, and so knows the finger's position along both directions; several crossings at once means
several fingers (pinch to zoom). Ordinary wool gloves are insulators and change nothing; touchscreen gloves sew
conductive (metal-coated) thread into the fingertips.
Sources: Wikipedia "Touchscreen" (projected capacitance, mutual capacitance, scanning); Apple patent US 7,663,607
"Multipoint touchscreen" (grid of ITO rows and columns); Explain that Stuff "Touchscreens".

Phone lies flat (z up), long side along y. 1 unit = 2 cm.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["فورا", "الصوف", "إصبعك", "الأسلاك", "بالطول", "بالعرض", "الشحنة", "يوصل", "بعض", "التغير",
             "عشرات", "معا", "ساكنة", "المعدن", "العنكبوت"]

SKY = {"bg": "grad:9ad7ff:f4fbff", "clouds": True, "sun": (0.4, -0.6, 0.5)}
LAB = {"bg": "grad:10233f:2f5a8a", "clouds": False, "vignette": 0.35}
WARM = {"bg": "grad:ffe1c0:ff9f7a", "clouds": False, "vignette": 0.25}

NC, NR = 6, 12            # columns (across) and rows (along the length)
PW, PL = 3.6, 7.2         # screen size


def col_x(i):
    return -PW / 2 + PW * (i + 0.5) / NC


def row_y(j):
    return -PL / 2 + PL * (j + 0.5) / NR


def phone(S, name="ph", glass=True):
    K.box(name + "_body", (0, 0, -0.25), (PW + 0.5, PL + 0.9, 0.5), "ink", bevel=0.2)
    S.screen = K.box(name + "_scr", (0, 0, 0.02), (PW, PL, 0.04), "navy")
    S.tiles = []
    for i in range(3):
        for j in range(4):
            S.tiles.append(K.box(name + "_t%d%d" % (i, j), (-1.1 + 1.1 * i, 2.2 - 1.2 * j, 0.06), (0.8, 0.8, 0.04),
                                 ("teal", "orange", "pink", "lime")[(i + j) % 4], bevel=0.05))
    if glass:
        S.glass = K.box(name + "_gl", (0, 0, 0.12), (PW + 0.2, PL + 0.2, 0.06), "glass")


def finger(name, loc, glove=None):
    g = K.empty(name, loc)
    m = glove or "skin"
    K.cyl(name + "_f", (0, 0, 1.0), 0.3, 2.0, m, parent=g, verts=20)
    K.sphere(name + "_tip", (0, 0, 0.0), 0.3, m, parent=g, seg=16, rings=10)
    K.sphere(name + "_fist", (0.2, 0.4, 2.3), 0.85, m, parent=g, scale=(1.0, 1.2, 0.8))
    if glove:
        for k in range(4):
            K.torus(name + "_rib%d" % k, (0, 0, 0.7 + 0.35 * k), 0.31, 0.04, "navy",
                    parent=g, seg=20, rseg=6)
    return g


def phone_scene(S):
    """the hook / teaser picture: a phone on a desk and a finger above it (also used by FS-Q058's teaser)."""
    K.box("desk", (0, 0, -0.6), (30, 30, 0.2), "wood")
    phone(S, glass=False)
    S.finger = finger("fing", (0.0, 0.0, 3.2))
    S.anchors.update(phone=(0, 0, 2.0))


def grid(S, z=0.0):
    """rows (blue) along x at each row_y, columns (orange) along y at each col_x, dots at the crossings."""
    S.rows = [K.box("row%d" % j, (0, row_y(j), z), (PW, 0.08, 0.03), "blue") for j in range(NR)]
    S.cols = [K.box("col%d" % i, (col_x(i), 0, z + 0.05), (0.08, PL, 0.03), "orange") for i in range(NC)]
    S.dots = {}
    for i in range(NC):
        for j in range(NR):
            S.dots[(i, j)] = K.sphere("dot%d_%d" % (i, j), (col_x(i), row_y(j), z + 0.1), 0.11, "yellow", seg=10,
                                      rings=6)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- a finger taps: the screen answers; a wool glove: nothing ----------------
    def b0(S):
        phone_scene(S)
        S.ring = K.torus("ring", (-1.1, 2.2, 0.12), 0.5, 0.05, "white", seg=32, rseg=6)
        S.glove = finger("glove", (0.0, 0.0, 3.2), glove="purple")
        S.anchors.update(finger=(0, 0, 4.5))

    def a0(S, u, lt, t):
        bare = t < T.l0(1)
        K.hide(S.finger, not bare)
        K.hide(S.glove, bare)
        tap0 = T.w(0, 2) if bare else T.w(1, 4)
        f = K.seg(t, tap0, tap0 + 0.35)
        z = 3.2 - 3.0 * math.sin(math.pi * min(f, 1.0) / 2) if f < 1 else 0.2
        hand = S.finger if bare else S.glove
        hand.location = (-1.1, 2.2, max(0.25, z))
        hit = bare and t >= tap0 + 0.3
        r = K.seg(t, tap0 + 0.3, tap0 + 1.0)
        K.hide(S.ring, not hit or r >= 1)
        S.ring.scale = (1 + 2.5 * r,) * 3
        for k, tl in enumerate(S.tiles):
            tl.scale = (1.0, 1.0, 1.0) if not hit else (1.15,) * 3 if k == 0 else (1.0,) * 3
        K.cam_orbit((0, 0.6, 0.6), 14.0 - 2.0 * u, -24 + 10 * u, 46, 28)
    add(0.0, b0, a0, "tap", SKY)

    # ---------------- under the glass: a grid of see-through wires, along and across ----------------
    def b3(S):
        K.box("desk", (0, 0, -0.6), (30, 30, 0.2), "wood_d")
        K.box("base", (0, 0, -0.25), (PW + 0.5, PL + 0.9, 0.5), "ink", bevel=0.2)
        K.box("scr", (0, 0, 0.02), (PW, PL, 0.04), "navy")
        grid(S, z=0.12)
        S.glass = K.box("glass3", (0, 0, 0.5), (PW + 0.2, PL + 0.2, 0.06), "glass")
        S.anchors.update(grid=(0, 0, 1.5), glass=(0, 0, 3.0))

    def a3(S, u, lt, t):
        S.glass.location.z = 0.5 + 3.0 * K.ease(K.seg(t, T.l0(3), T.w(3, 2)))
        for j, r in enumerate(S.rows):
            K.hide(r, t < T.w(4, 1) + 0.04 * j)
        for i, c in enumerate(S.cols):
            K.hide(c, t < T.w(4, 3) + 0.06 * i)
        for k, d in enumerate(S.dots.values()):
            K.hide(d, t < T.w(5, 1) + 0.01 * k)
        K.cam_orbit((0, 0, 0.3), 15.0 - 3.0 * u, -30 + 20 * u, 52, 28)
    add(T.l0(3), b3, a3, "grid", LAB)

    # ---------------- the finger takes some charge: the crossings under it dim; the phone reads row and column ---
    I0, J0 = 3, 7

    def b6(S):
        b3(S)
        K.hide(S.glass, True)
        S.finger = finger("fing6", (col_x(I0), row_y(J0), 3.0))
        S.anchors.update(spot=(col_x(I0), row_y(J0), 1.2))

    def a6(S, u, lt, t):
        near = K.ease(K.seg(t, T.l0(7), T.w(7, 2)))
        S.finger.location = (col_x(I0), row_y(J0), 3.0 - 2.4 * near)
        take = K.ease(K.seg(t, T.w(7, 2), T.l1(7)))
        for (i, j), d in S.dots.items():
            dd = math.hypot(i - I0, (j - J0) * 0.9)
            s = 1.0 - 0.75 * take * max(0.0, 1.0 - dd / 1.6)
            d.scale = (s,) * 3
        read = t >= T.w(8, 4)
        for j, r in enumerate(S.rows):
            r.scale = (1.0, 3.0, 2.0) if read and j == J0 else (1.0, 1.0, 1.0)
        for i, c in enumerate(S.cols):
            c.scale = (3.0, 1.0, 2.0) if read and i == I0 else (1.0, 1.0, 1.0)
        f = K.ease(K.seg(t, T.l0(6), T.l1(6)))
        K.cam_orbit((col_x(I0) * f * 0.5, row_y(J0) * f * 0.5, 0.4), 13.0 - 2.5 * f, -20 + 8 * u, 50, 28)
    add(T.l0(6), b6, a6, "charge", LAB)

    # ---------------- the phone scans every line, tens of times a second ----------------
    def b9(S):
        b3(S)
        K.hide(S.glass, True)
        S.scan = K.box("scan", (0, 0, 0.3), (PW + 0.4, 0.35, 0.05), "white")

    def a9(S, u, lt, t):
        ph = (t * 3.0) % 1.0
        S.scan.location.y = -PL / 2 + PL * ph
        K.cam_orbit((0, 0, 0.3), 12.0 - 1.0 * u, 10 - 20 * u, 56, 28)
    add(T.l0(9), b9, a9, "scan", LAB)

    # ---------------- two fingers at once: pinch to zoom a picture ----------------
    def b10(S):
        K.box("desk", (0, 0, -0.6), (30, 30, 0.2), "wood")
        phone(S, glass=False)
        for tl in S.tiles:
            K.hide(tl, True)
        S.pic = K.empty("pic", (0, 0, 0.06))
        K.box("pic_sky", (0, 0.4, 0), (2.4, 2.2, 0.03), "n2", parent=S.pic)
        K.box("pic_land", (0, -1.0, 0), (2.4, 0.8, 0.03), "grass", parent=S.pic)
        K.sphere("pic_sun", (0.6, 0.9, 0.02), 0.35, "yellow", parent=S.pic, scale=(1, 1, 0.1))
        S.f1 = finger("f1", (0, 0, 0.3))
        S.f2 = finger("f2", (0, 0, 0.3))
        S.anchors.update(phone=(0, 0, 2.6))

    def a10(S, u, lt, t):
        sp = K.ease(K.seg(t, T.w(10, 3), T.l1(10)))
        S.f1.location = (-0.3 - 0.9 * sp, -0.3 - 1.4 * sp, 0.28)
        S.f2.location = (0.3 + 0.9 * sp, 0.3 + 1.4 * sp, 0.28)
        S.f2.rotation_euler.z = math.pi
        s = 1.0 + 0.45 * sp
        S.pic.scale = (s, s, 1.0)
        K.cam_orbit((0, 0, 0.6), 13.5, -18 + 8 * u, 48, 28)
    add(T.l0(10), b10, a10, "pinch", SKY)

    # ---------------- wool: the charge stays, the screen stays still; then a glove with metal threads ----------
    def b11(S):
        b3(S)
        K.hide(S.glass, True)
        S.glove = finger("glove11", (col_x(I0), row_y(J0), 0.6), glove="purple")
        S.metal = K.sphere("mtip", (col_x(I0), row_y(J0), 0.6), 0.33, "metal", seg=16, rings=10)

    def a11(S, u, lt, t):
        g = t >= T.l0(13)
        K.hide(S.metal, not g)
        for (i, j), d in S.dots.items():
            dd = math.hypot(i - I0, (j - J0) * 0.9)
            d.scale = ((1.0 - 0.75 * max(0.0, 1.0 - dd / 1.6)) if g and t >= T.w(13, 4) else 1.0,) * 3
        f = K.ease(K.seg(t, T.l0(13), T.w(13, 3)))
        K.cam_orbit((col_x(I0) * 0.5, row_y(J0) * 0.5, 0.4), K.mix(11.0, 8.0, f), -20 + 10 * u, 48, 28)
    add(T.l0(11), b11, a11, "wool", LAB)

    # ---------------- teaser: a spider on the wall of a long hall (FS-Q059) ----------------
    def bt(S):
        import ep_q059 as Q
        Q.hall(S)

    def at(S, u, lt, t):
        import ep_q059 as Q
        Q.show(S.red + S.yel, False)
        Q.camr((15.0, -54.0 + 4.0 * u, 26.0), Q.HALLCAM[1], 30, Q.R90)
    add(T.w(14, 2), bt, at, "teaser", WARM)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="card", t0=T.w(0, 3), t1=T.l1(0) + 0.1, text="فورا", x=0.5, y=0.13, size=120, bg=G_)
    add(type="emoji", t0=T.w(0, 3), t1=T.l1(0) + 0.1, code="2705", x=0.5, y=0.22, size=110)
    add(type="card", t0=T.w(1, 3), t1=T.l1(1) + 0.1, text="قفاز الصوف", x=0.5, y=0.13, size=110, bg=W_)
    add(type="emoji", t0=T.w(1, 7), t1=T.l1(1) + 0.1, code="274c", x=0.5, y=0.22, size=110)
    add(type="text", t0=T.l0(2), t1=T.l1(2) + 0.1, text="فكيف تعرف الشاشة إصبعك؟", x=0.5, y=0.12, size=90, fill=Y_)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="الأسلاك الشفافة", x=0.5, y=0.12, size=100, bg=W_)
    add(type="card", t0=T.w(4, 1), t1=T.l1(4) + 0.1, text="بالطول", x=0.33, y=0.2, size=100, bg=B)
    add(type="card", t0=T.w(4, 3), t1=T.l1(4) + 0.1, text="بالعرض", x=0.67, y=0.2, size=100, bg=(255, 170, 90))
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="الشحنة الكهربائية", x=0.5, y=0.12, size=95, bg=Y_)
    add(type="card", t0=T.w(6, 1), t1=T.l1(6) + 0.1, text="يوصل الكهرباء", x=0.5, y=0.12, size=100, bg=W_)
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="بعض الشحنة", anchor="spot", dy=-90, size=100, bg=Y_)
    add(type="card", t0=T.w(8, 4), t1=T.l1(8) + 0.1, text="بالطول والعرض", x=0.5, y=0.12, size=100, bg=G_)
    add(type="card", t0=T.w(9, 3), t1=T.l1(9) + 0.1, text="عشرات المرات في كل ثانية", x=0.5, y=0.12, size=85,
        bg=W_)
    add(type="card", t0=T.w(10, 2), t1=T.l1(10) + 0.1, text="إصبعيك معا", x=0.5, y=0.12, size=105, bg=Y_)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="لا يوصل الكهرباء", x=0.5, y=0.12, size=95, bg=R)
    add(type="card", t0=T.w(12, 3), t1=T.l1(12) + 0.1, text="ساكنة", x=0.5, y=0.12, size=115, bg=W_)
    add(type="card", t0=T.w(13, 4), t1=T.l1(13) + 0.1, text="خيوط المعدن", x=0.5, y=0.12, size=110, bg=G_)
    add(type="card", t0=T.l0(14), t1=T.w(14, 2), text="تابعنا", x=0.5, y=0.14, size=115, bg=Y_)
    add(type="card", t0=T.w(14, 2), t1=T.l1(14) + 0.6, text="العنكبوت", x=0.5, y=0.14, size=115, bg=W_)
    return O


def sfx(T):
    return [("tick", 0.1), ("pop", T.w(0, 2) + 0.3), ("ding", T.w(0, 3)), ("thud", T.w(1, 4) + 0.3, -8),
            ("buzz", T.w(1, 7)), ("pop", T.l0(2)), ("whoosh", T.l0(3), -8), ("pop", T.w(4, 1)), ("pop", T.w(4, 3)),
            ("fizz", T.w(5, 1), -10), ("whoosh", T.l0(7), -8), ("fizz", T.w(7, 2), -6), ("ding", T.w(8, 4)),
            ("tick", T.l0(9)), ("tick", T.l0(9) + 0.33), ("tick", T.l0(9) + 0.66), ("pop", T.w(10, 3)),
            ("groan", T.w(11, 3), -10), ("ding", T.w(13, 4)), ("ding", T.l0(14)), ("pop", T.w(14, 2))]


def music_cues(T):
    return [(0.0, "Carefree.mp3", None, 0.0)]


def music_moves(T):
    """one track: a cut before the answer under the glass; lift when the phone finds the finger."""
    return [("cut", T.l0(3) - 0.5, T.l0(3)), ("lift", T.w(8, 4), T.l1(8))]
