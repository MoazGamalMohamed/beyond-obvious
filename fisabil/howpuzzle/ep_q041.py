"""FS-Q041 «لغز الزجاجة المسمومة» — 1000 bottles, one poisoned, 10 test mice, one day.

Write each bottle's number in binary (10 digits, since 2^10 = 1024 > 1000). Mouse k drinks a drop from every
bottle whose k-th digit is 1. After a day, the sick mice spell the poisoned bottle's number in binary.
Example used on screen: bottle 715 = 1011001011.

Cellar seen from above; the board shot is a front view (camera on -y).
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["ألف", "مسمومه", "يوم", "فئران", "تكفي", "الثنائيه", "والصفر", "خانه", "قطره", "مرضت",
             "تكتب", "أكثر", "البندول"]

CELLAR = {"bg": "grad:2a1a10:4a2a50", "clouds": False, "vignette": 0.4}
LAB = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
WARM = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}
POISON = 715
EXAMPLE = 5


def bits(n):
    return [(n >> (9 - k)) & 1 for k in range(10)]


def mouse(name, loc, rot=0.0, s=1.0):
    g = K.empty(name, loc, rot=(0, 0, rot), scale=s)
    body = [K.sphere(name + "_b", (0, 0, 0.35), 0.38, "grey", parent=g, scale=(0.8, 1.25, 0.85), seg=16, rings=10),
            K.sphere(name + "_h", (0, -0.5, 0.48), 0.24, "grey", parent=g, scale=(0.9, 1.2, 0.9), seg=14, rings=8)]
    K.join(body, name + "_body")
    for sd in (-1, 1):
        K.sphere(name + "_e%d" % sd, (sd * 0.17, -0.5, 0.72), 0.13, "pink", parent=g, scale=(1, 0.4, 1), seg=10, rings=6)
        K.sphere(name + "_i%d" % sd, (sd * 0.09, -0.75, 0.55), 0.04, "ink", parent=g, seg=8, rings=6)
    K.sphere(name + "_n", (0, -0.8, 0.45), 0.05, "pink", parent=g, seg=8, rings=6)
    K.cyl_between(name + "_t", (0, 0.42, 0.25), (0.15, 0.95, 0.12), 0.035, "pink", parent=g)
    sick = K.sphere(name + "_sick", (0, 0, 0.35), 0.4, "lime", parent=g, scale=(0.82, 1.27, 0.87), seg=16, rings=10)
    return g, sick


def cellar(S, nx=25, ny=40):
    K.box("cfloor", (0, 0, -0.1), (nx + 4, ny + 4, 0.2), "wood_d")
    ps = []
    for i in range(nx):
        for j in range(ny):
            x, y = -nx / 2 + 0.5 + i, -ny / 2 + 0.5 + j
            ps.append(K.cyl("b%d_%d" % (i, j), (x, y, 0.45), 0.3, 0.9, "glass", verts=10))
    K.join(ps, "bottles")
    S.bad = K.empty("bad", (2.5, -10.5, 0))
    K.cyl("badb", (0, 0, 0.47), 0.33, 0.94, "purple", parent=S.bad, verts=14)
    S.anchors.update(cellar=(0, -8, 3.0), bad=(2.5, -10.5, 1.8))


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- the cellar: a thousand bottles, one poisoned, ten mice ----------------
    def b0(S):
        cellar(S)
        S.mice = []
        for k in range(10):
            g, sick = mouse("m%d" % k, (-7.2 + 1.6 * k, -22.5, 0.0), rot=0.0, s=1.4)
            K.hide(sick, True)
            S.mice.append(g)
        S.anchors.update(mice=(0, -22.5, 2.0))

    def a0(S, u, lt, t):
        show = T.w(1, 1) <= t < T.l1(1) + 0.6
        K.hide(S.bad, not show)
        s = 1.8 + 0.3 * math.sin(10 * t)
        S.bad.scale = (s, s, s)
        for k, m in enumerate(S.mice):
            up = K.back_out(K.seg(t, T.w(3, 1) + 0.08 * k, T.w(3, 1) + 0.08 * k + 0.5))
            m.location = (-7.2 + 1.6 * k, -22.5, -1.6 + 1.6 * up)
            m.rotation_euler = (0, 0, 0.2 * math.sin(3 * t + k))
        K.cam_orbit((0, -15.0, 0.0), 36.0 - 3 * u, -8 + 8 * u, 46, 28)
    add(0.0, b0, a0, "cellar", CELLAR)

    # ---------------- the board: binary digits, one mouse per digit ----------------
    def b1(S):
        K.box("table", (0, 0.8, -0.15), (16, 6, 0.3), "wood")
        K.box("board", (0, 2.6, 3.4), (14.4, 0.3, 4.6), "navy")
        S.tile_on, S.tile_off, S.mice, S.sick, S.drops = [], [], [], [], []
        for k in range(10):
            x = -5.85 + 1.3 * k
            S.tile_on.append(K.box("on%d" % k, (x, 2.35, 3.6), (1.0, 0.2, 1.3), "yellow", bevel=0.05))
            S.tile_off.append(K.box("off%d" % k, (x, 2.36, 3.6), (1.0, 0.2, 1.3), "dark", bevel=0.05))
            g, sick = mouse("bm%d" % k, (x, 0.2, 0.0), s=1.1)
            S.mice.append(g)
            S.sick.append(sick)
            S.drops.append(K.sphere("drop%d" % k, (0, 0, 0), 0.14, "purple", seg=10, rings=6))
        S.bottle = K.empty("bottle", (0, -2.4, 0))
        K.cyl("bottleb", (0, 0, 0.6), 0.42, 1.2, "glass", parent=S.bottle, verts=16)
        K.cyl("bottlen", (0, 0, 1.4), 0.15, 0.45, "glass", parent=S.bottle, verts=10)
        S.anchors.update(tiles=(0, 2.4, 6.4), bottle=(0, -2.4, 2.4), mice=(0, 0.2, 1.6))

    def a1(S, u, lt, t):
        poison = t >= T.l0(12)
        pattern = bits(POISON if poison else EXAMPLE)
        show_tiles = t >= T.w(9, 2)
        for k in range(10):
            on = show_tiles and pattern[k] == 1
            K.hide(S.tile_on[k], not on)
            K.hide(S.tile_off[k], on or not show_tiles)
            # drops fly from the bottle to every mouse whose digit is 1 (line 11)
            f = K.seg(t, T.w(11, 4) + 0.1 * k, T.w(11, 4) + 0.1 * k + 0.7)
            fly = (not poison) and pattern[k] == 1 and 0.0 < f < 1.0
            K.hide(S.drops[k], not fly)
            x = -5.85 + 1.3 * k
            S.drops[k].location = (x * f, -2.4 + 2.2 * f, 1.9 + 1.4 * math.sin(math.pi * f))
            sick = poison and pattern[k] == 1 and t >= T.w(12, 2)
            K.hide(S.sick[k], not sick)
            S.mice[k].rotation_euler = (0, 1.4 if sick else 0.0, 0.15 * math.sin(4 * t + k) if not sick else 0.0)
            S.mice[k].location = (x, 0.2, 0.25 if sick else 0.0)
        K.hide(S.bottle, poison)
        K.cam_orbit((0, 0.6, 2.4), 31.0 - 1.0 * u, -4 + 4 * u, 10, 28)
    add(T.l0(8), b1, a1, "board", LAB)

    # ---------------- teaser: a pendulum clock ----------------
    def bt(S):
        S.clk = pendulum_clock("gclock", (0, 0, 0))
        K.box("pwall", (0, 1.4, 4.0), (20, 0.4, 20), "teal")
        K.box("pfloor", (0, -4, -0.1), (20, 12, 0.2), "wood_d")

    def at(S, u, lt, t):
        S.clk["bob"].rotation_euler = (0, 0.3 * math.sin(2 * math.pi * t / 2.0), 0)
        K.cam_orbit((0, 0, 3.6), 16.0, -14 + 10 * u, 6, 28)
    add(T.w(15, 4), bt, at, "teaser", WARM)
    return L


def pendulum_clock(name, loc, s=1.0):
    """tall case clock facing -y; returns pivots (teaser of FS-H042)."""
    g = K.empty(name, loc, scale=s)
    case = [K.box(name + "_base", (0, 0, 0.6), (2.0, 1.2, 1.2), "wood_d", parent=g),
            K.box(name + "_trunk", (0, 0.1, 3.4), (1.6, 1.0, 4.6), "wood", parent=g),
            K.box(name + "_hood", (0, 0, 6.6), (2.1, 1.2, 1.9), "wood_d", parent=g)]
    K.join(case, name + "_case")
    K.box(name + "_win", (0, -0.42, 3.4), (1.1, 0.06, 4.0), "ink", parent=g)
    K.cyl(name + "_face", (0, -0.62, 6.6), 0.8, 0.06, "cream", rot=(math.pi / 2, 0, 0), parent=g, verts=32)
    hh = K.empty(name + "_hh", (0, -0.68, 6.6), parent=g)
    K.box(name + "_hhb", (0, 0, 0.22), (0.1, 0.04, 0.45), "ink", parent=hh)
    mh = K.empty(name + "_mh", (0, -0.7, 6.6), parent=g, rot=(0, 2.0, 0))
    K.box(name + "_mhb", (0, 0, 0.32), (0.06, 0.04, 0.65), "ink", parent=mh)
    bob = K.empty(name + "_bob", (0, -0.5, 5.4), parent=g)
    K.box(name + "_rod", (0, 0, -1.5), (0.06, 0.04, 3.0), "gold", parent=bob)
    K.cyl(name + "_disc", (0, 0, -3.0), 0.36, 0.1, "gold", rot=(math.pi / 2, 0, 0), parent=bob, verts=24)
    return {"root": g, "bob": bob, "hour": hh, "minute": mh}


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R_, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="ألف زجاجة", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="إحداها مسمومة", anchor="bad", dy=-70, size=95, bg=R_)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="بعد يوم", x=0.5, y=0.12, size=115, bg=W_)
    add(type="card", t0=T.w(3, 1), t1=T.l1(4) + 0.1, text="عشرة فئران", anchor="mice", dy=-60, size=100, bg=Y_)
    add(type="card", t0=T.l0(5), t1=T.l1(5) + 0.1, text="أي زجاجة؟", x=0.5, y=0.12, size=115, bg=W_)
    add(type="emoji", t0=T.l0(6), t1=T.l1(6) + 0.1, code="23f8", x=0.5, y=0.13, size=150)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(7, 3), t1=T.l1(7) + 0.1, text="لا تكفي؟", x=0.5, y=0.12, size=115, bg=W_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="الأرقام الثنائية", x=0.5, y=0.12, size=100, bg=G_)
    add(type="card", t0=T.w(9, 2), t1=T.l1(11) + 0.1, text="5  =  0000000101", x=0.5, y=0.12, size=88, bg=W_)
    add(type="card", t0=T.w(10, 1), t1=T.l1(10) + 0.1, text="بعدد الفئران", x=0.5, y=0.25, size=90, bg=Y_)
    add(type="card", t0=T.w(11, 4), t1=T.l1(11) + 0.1, text="قطرة", anchor="bottle", dy=-40, size=100, bg=B)
    add(type="card", t0=T.l0(12), t1=T.l1(12) + 0.1, text="بعد يوم", x=0.5, y=0.12, size=110, bg=W_)
    add(type="card", t0=T.l0(13), t1=T.l1(13) + 0.1, text="1011001011  =  715", x=0.5, y=0.12, size=88, bg=G_)
    add(type="card", t0=T.w(14, 2), t1=T.l1(14) + 0.1, text="10 خانات: 1024", x=0.5, y=0.12, size=100, bg=Y_)
    add(type="card", t0=T.l0(15), t1=T.w(15, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(15, 4), t1=T.l1(15) + 0.6, text="غدا: البندول", x=0.5, y=0.14, size=110, bg=W_)
    return O


def sfx(T):
    out = [("clang", 0.1, -10), ("sting", T.w(1, 1), -6), ("tick", T.w(2, 3)), ("pop", T.w(3, 1)),
           ("sting", T.l0(6)), ("stamp", T.w(7, 3)), ("ding", T.w(8, 2)), ("pop", T.w(9, 2)), ("pop", T.w(10, 1))]
    out += [("bubble", T.w(11, 4) + 0.1 * k, -12) for k in (7, 9)]
    out += [("groan", T.w(12, 2), -8), ("ding", T.l0(13)), ("ding", T.w(14, 2)), ("ding", T.l0(15)),
            ("tick", T.w(15, 4)), ("tick", T.w(15, 4) + 1.0)]
    return out


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before 'the solution is binary'; lift when the mice spell it."""
    return [("muffle", T.l0(6), T.l1(6)), ("cut", T.l1(7), T.l0(8)), ("lift", T.l0(13), T.l1(13))]
