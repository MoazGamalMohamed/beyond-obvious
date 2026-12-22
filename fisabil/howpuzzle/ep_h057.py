"""FS-H057 «كيف يكتب القلم الجاف» — the ballpoint pen.

Sources: Wikipedia "Ballpoint pen"; HowStuffWorks "How Ballpoint Pens Work" (home.howstuffworks.com/pen.htm);
New Atlas "Biro pen 80th anniversary". A metal ball, typically 0.7 to 1.0 mm across (smaller than a sesame seed),
sits in a socket at the end of the ink tube and turns freely. Thick, sticky (viscous) ink coats the back of the ball;
as the ball rolls on paper it lays the ink down, and when the pen is lifted the ball closes the opening, so the ink
neither leaks nor dries quickly (dip pens had to be dipped again and again and blotted). A small hole lets air into
the barrel as the ink is used up (pressure stays equal). Most ballpoints rely on gravity to feed the ink to the ball,
so they stop writing when held upside down for long (László Bíró's patent, 1938).

Units: the tip close-ups are hugely enlarged. pen() is reused by FS-Q056's teaser.
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["السمسم", "سر", "القلم", "الكرة", "الحبر", "يسيل", "ويلطخ", "الأنبوب", "وتدور", "اللزج", "تتدحرج",
             "بظهرها", "سدت", "الفتحة", "الثقب", "الهواء", "السقف", "رسالة", "ظرفها"]

DESK = {"bg": "grad:6fc3ff:e8f6ff", "clouds": False, "vignette": 0.2}
OLD = {"bg": "grad:8a5a2a:f2d8a8", "clouds": False, "vignette": 0.35}
MACRO = {"bg": "grad:1b2440:4d6aa8", "clouds": False, "vignette": 0.35}
PEACH = {"bg": "grad:ff9e7a:fff0e6", "clouds": False, "vignette": 0.2}

INK = "navy"


def pen(name, loc=(0, 0, 0), rot=(math.radians(-62), 0, 0)):
    """a clear-barrel ballpoint lying tilted on paper, tip toward -y."""
    g = K.empty(name, loc, rot=rot)
    K.cyl(name + "_barrel", (0, 0, 2.6), 0.32, 4.6, "glass", parent=g, verts=24)
    K.cyl(name + "_ink", (0, 0, 2.5), 0.1, 3.6, INK, parent=g, verts=12)
    K.cyl(name + "_cone", (0, 0, 0.0), 0.08, 0.9, "white", parent=g, r2=0.32, verts=24)
    K.cyl(name + "_tipm", (0, 0, -0.6), 0.035, 0.35, "grey", parent=g, r2=0.08, verts=16)
    K.cyl(name + "_cap", (0, 0, 5.05), 0.34, 0.4, "blue", parent=g, verts=24)
    K.box(name + "_clip", (0, -0.38, 4.3), (0.14, 0.06, 1.6), "blue", parent=g)
    g.location.z += 0.38
    return g


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------- hook: the ball at the tip next to a sesame seed ----------
    def b0(S):
        K.box("paper", (0, 0, -0.05), (12, 12, 0.1), "white")
        S.tip = K.cyl("tip", (0, 0, 2.3), 0.42, 3.0, "grey", r2=1.0, verts=40)
        S.ball = K.sphere("ball", (0, 0, 0.5), 0.5, "concrete", seg=32, rings=16)
        S.seed = K.sphere("seed", (2.3, 0.3, 0.35), 0.55, "cream", scale=(2.7, 1.2, 0.6), seg=24, rings=12)
        S.anchors.update(ball=(0, 0, 0.0), seed=(2.3, 0.3, 1.3))

    def a0(S, u, lt, t):
        S.ball.rotation_euler = (2 * t, 0, 0)
        K.cam_orbit((1.45, 0, 1.2), 15.0 - 0.8 * u, -3 + 6 * u, 12, 32)
    add(0.0, b0, a0, "hook", DESK)

    # ---------- old pens: dip, drip, blot ----------
    def b1(S):
        K.box("desk", (0, 0, -0.3), (20, 20, 0.6), "wood_d")
        K.box("paper", (0.5, 0, 0.02), (6, 8, 0.04), "cream")
        K.cyl("well", (-3.2, 1.0, 0.5), 0.8, 1.0, "glassb", verts=24)
        K.cyl("wellink", (-3.2, 1.0, 0.8), 0.7, 0.6, INK, verts=24)
        S.nib = K.empty("nib")
        K.cyl_between("holder", (0, 0, 0.5), (0, 0, 4.5), 0.12, "wood", parent=S.nib)
        K.cyl("nibm", (0, 0, 0.25), 0.12, 0.5, "gold", parent=S.nib, r2=0.01, verts=10)
        S.blots = [K.sphere("bl%d" % k, (-0.6 + 0.7 * k, -0.8 + 0.5 * (k % 2), 0.05), 0.22 + 0.08 * (k % 2), INK,
                            scale=(1, 1, 0.12), seg=14, rings=6) for k in range(5)]
        S.anchors.update(well=(-3.2, 1.0, 1.4), blot=(0.6, -0.8, 0.3))

    def a1(S, u, lt, t):
        ph = (t * 0.7) % 1.0
        if ph < 0.4:        # into the inkwell
            S.nib.location = (-3.2, 1.0, 1.4 - 0.8 * math.sin(math.pi * ph / 0.4))
        else:               # writing
            f = (ph - 0.4) / 0.6
            S.nib.location = (-0.6 + 2.8 * f, -0.8 + 0.3 * math.sin(12 * f), 0.1)
        S.nib.rotation_euler = (0.35, 0, 0)
        n = int(5 * K.seg(t, T.l0(3), T.l1(3)))
        for k, b in enumerate(S.blots):
            K.hide(b, k >= n)
        K.cam_orbit((-1.2, 0, 0.8), 9.0, -25 + 15 * u, 30, 30)
    add(T.l0(2), b1, a1, "dip", OLD)

    # ---------- the cut-away tip: ball in its socket, sticky ink behind it ----------
    def b2(S):
        S.paper = K.box("paper", (0, 0, -0.1), (40, 8, 0.2), "white")
        S.line = K.box("line", (0, 0, 0.01), (1.0, 0.5, 0.03), INK)
        # socket walls (cut-away halves) and the ink tube above
        for sd in (-1, 1):
            K.box("sock%d" % sd, (sd * 1.05, 0.0, 1.3), (0.35, 1.4, 1.6), "grey")
            K.box("tube%d" % sd, (sd * 0.75, 0.0, 3.6), (0.2, 1.4, 3.0), "glass")
        S.inkc = K.box("inkcol", (0, 0.0, 3.4), (1.3, 1.2, 3.4), INK)
        S.ball = K.sphere("ball", (0, 0, 1.0), 0.9, "concrete", seg=32, rings=16)
        S.dots = []
        for k in range(10):          # ink picked up on the ball's surface, carried round as it rolls
            a = 2 * math.pi * k / 10
            S.dots.append(K.sphere("dot%d" % k, (0.88 * math.sin(a), -0.25, 0.88 * math.cos(a)), 0.16, INK,
                                   parent=S.ball, scale=(1, 1, 1), seg=10, rings=6))
        S.anchors.update(ball=(1.4, 0, 1.0), ink=(0.9, 0, 3.6), hole=(0, 0, 0.3), paper=(-2.6, 0, 0.2))

    def a2(S, u, lt, t):
        writing = T.l0(7) <= t < T.l0(9)
        lifted = t >= T.l0(9)
        roll = (t - T.l0(7)) * 3.0 if t >= T.l0(7) else 0.0
        S.ball.rotation_euler = (0, roll, 0)
        for d in S.dots:
            K.hide(d, t < T.l0(6))
        shift = -max(0.0, min(t, T.l0(9)) - T.l0(7)) * 1.6
        S.paper.location.x = shift
        ln = max(0.01, -shift)
        S.line.scale = (ln, 1, 1)
        S.line.location.x = -ln / 2
        lift = 1.2 * K.ease(K.seg(t, T.l0(9), T.w(9, 3)))
        S.ball.location.z = 1.0 + lift
        K.hide(S.line, t < T.l0(7))
        K.cam_orbit((0, 0, 1.8 + 0.5 * lift), 7.5, -6 + 6 * u, 2, 30)
    add(T.l0(5), b2, a2, "tip", MACRO)

    # ---------- the little side hole lets air in as the ink goes down ----------
    def b3(S):
        K.box("paper", (0, 0, -0.05), (16, 16, 0.1), "white")
        S.pen = K.empty("pen", (0, 0, 0.7), rot=(0, math.radians(-90), 0))
        K.shell("barrel", 0.6, 0.6, 9.0, 0.08, "glass", parent=S.pen, a0=math.pi * 0.0, a1=math.pi * 1.0, seg=24,
                rot=(0, 0, math.pi / 2))      # keep the lower half (a trough): seen from above, the ink shows
        S.ink = K.cyl("ink", (0, 0, 2.5), 0.25, 5.0, INK, parent=S.pen, verts=16)
        K.cyl("cone", (0, 0, -0.5), 0.15, 1.0, "white", parent=S.pen, r2=0.6, verts=24)
        K.sphere("bb", (0, 0, -1.05), 0.12, "concrete", parent=S.pen, seg=12, rings=8)
        S.hole = K.sphere("hole", (-0.3, -0.53, 6.0), 0.14, "ink", parent=S.pen, seg=12, rings=8)
        S.air = [K.sphere("air%d" % k, (0, 0, 0), 0.12, "white", seg=10, rings=6) for k in range(5)]
        S.anchors.update(hole=(-6.0, -0.7, 0.8), ink=(-2.5, 0, 1.4))

    def a3(S, u, lt, t):
        used = 2.6 * K.seg(t, T.l0(11), T.l1(12))
        S.ink.scale = (1, 1, (5.0 - used) / 5.0)
        S.ink.location.z = (5.0 - used) / 2
        for k, a in enumerate(S.air):
            ph = (t * 0.9 + k / 5.0) % 1.0
            a.location = (-6.0 + 0.0 * ph, -1.6 + 1.0 * ph, 0.6)
            K.hide(a, t < T.w(11, 5))
        K.cam_orbit((-4.2, -0.3, 0.3), 13.0, 90 + 6 * u, 64, 30)
    add(T.l0(11), b3, a3, "air", PEACH)

    # ---------- writing on the ceiling: the ink falls back, the pen stops ----------
    def b4(S):
        K.box("ceil", (0, 0, 6.05), (16, 16, 0.1), "white")
        K.box("wall", (0, 8.0, 3.0), (16, 0.2, 6.0), "cream")
        S.pen = pen("pn", (0, -1.0, 0), rot=(math.radians(170), 0, 0))
        S.pen.location = (0, -1.0, 5.4)
        S.line = K.box("line", (0, -1.0, 5.98), (1.0, 0.06, 0.02), INK)
        S.anchors.update(pen=(0, -1.0, 4.4))

    def a4(S, u, lt, t):
        k = K.seg(t, T.l0(13), T.l1(13))
        S.pen.location.x = -2.0 + 4.0 * k
        drawn = min(k, 0.35)
        S.line.scale = (max(0.01, 4.0 * drawn), 1, 1)
        S.line.location.x = -2.0 + 2.0 * drawn
        K.cam_orbit((0, -1.0, 5.0), 8.0, -15 + 10 * u, -18, 30)
    add(T.l0(13), b4, a4, "ceiling", DESK)

    # ---------- teaser: four letters, four envelopes ----------
    def b5(S):
        K.box("desk", (0, 0, -0.3), (20, 20, 0.6), "wood")
        cols = ("red", "blue", "green", "yellow")
        S.env = []
        for k in range(4):              # 2 x 2 envelopes above, 2 x 2 letters below (portrait frame)
            x = -1.1 if k % 2 == 0 else 1.1
            ye = 2.6 if k < 2 else 1.0
            yl = -1.0 if k < 2 else -2.4
            e = K.box("env%d" % k, (x, ye, 0.06), (1.9, 1.3, 0.08), "cream")
            K.box("flap%d" % k, (x, ye + 0.5, 0.12), (1.9, 0.3, 0.04), cols[k])
            l = K.box("let%d" % k, (x, yl, 0.06), (1.5, 1.0, 0.06), "white")
            K.box("letc%d" % k, (x, yl, 0.11), (1.0, 0.12, 0.02), cols[k])
            S.env.append((e, l))
        S.anchors.update(env=(0, 3.4, 1.2))

    def a5(S, u, lt, t):
        K.cam_orbit((0, 0.1, 0), 13.0 - 1.0 * u, -6 + 8 * u, 58, 30)
    add(T.l0(14), b5, a5, "tease", dict(PEACH, subcut=0))     # four and four, fully in frame
    return L


def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="أصغر من حبة السمسم", x=0.5, y=0.12, size=100, fill=Y_)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="الكرة الصغيرة", anchor="ball", dx=0, dy=110, size=95,
        bg=W_)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="تغمس في الحبر", anchor="well", dy=-60, size=95, bg=W_)
    add(type="card", t0=T.w(3, 3), t1=T.l1(3) + 0.1, text="يلطخ الورقة", anchor="blot", dy=-80, size=95, bg=R)
    add(type="text", t0=T.l0(4), t1=T.l1(4) + 0.1, text="كيف لا يسيل الحبر؟", x=0.5, y=0.12, size=100, fill=Y_)
    add(type="card", t0=T.w(5, 5), t1=T.l1(5) + 0.1, text="تدور في مكانها", x=0.5, y=0.13, size=95, bg=W_)
    add(type="card", t0=T.w(6, 1), t1=T.l1(6) + 0.1, text="الحبر اللزج", anchor="ink", dx=170, dy=0, size=95, bg=B)
    add(type="card", t0=T.w(7, 4), t1=T.l1(7) + 0.1, text="تتدحرج", x=0.5, y=0.13, size=115, bg=Y_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="بظهرها", anchor="ball", dx=120, dy=-160, size=100, bg=W_)
    add(type="card", t0=T.w(9, 3), t1=T.l1(9) + 0.1, text="سدت الفتحة", x=0.5, y=0.13, size=105, bg=G_)
    add(type="card", t0=T.w(10, 1), t1=T.l1(10) + 0.1, text="لا يسيل ولا يجف", x=0.5, y=0.13, size=95, bg=G_)
    add(type="card", t0=T.w(11, 1), t1=T.l1(11) + 0.1, text="الثقب الصغير", anchor="hole", dy=-80, size=95, bg=Y_)
    add(type="card", t0=T.w(12, 4), t1=T.l1(12) + 0.1, text="حل الهواء مكانه", x=0.5, y=0.13, size=95, bg=W_)
    add(type="card", t0=T.w(13, 7), t1=T.l1(13) + 0.1, text="على السقف", x=0.5, y=0.13, size=110, bg=R)
    add(type="card", t0=T.w(14, 8), t1=T.l1(14) + 0.6, text="في غير ظرفها", anchor="env", dy=-60, size=100, bg=Y_)
    return O


def sfx(T):
    return [("pop", 0.2), ("pop", T.w(1, 1)), ("pour", T.l0(2), -10), ("leak", T.w(3, 2), -8), ("sting", T.l0(4)),
            ("whoosh", T.l0(5), -8), ("pop", T.w(6, 1)), ("tick", T.w(7, 4), -6), ("pop", T.w(8, 2)),
            ("clang", T.w(9, 3), -10), ("ding", T.w(10, 1)), ("air", T.w(11, 5), -10), ("ding", T.w(12, 4)),
            ("buzz", T.w(13, 7), -10), ("pop", T.w(14, 8))]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled on the question; a cut before the ball rolls; lift as the ball seals the tip."""
    return [("muffle", T.l0(4), T.l1(4)), ("cut", T.l0(7) - 0.4, T.l0(7)), ("lift", T.l0(9), T.l1(10))]
