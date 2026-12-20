"""FS-Q030 «لغز الساعتين الرمليتين» — two hourglasses, 7 and 4 minutes. Measure exactly 9 minutes.

Answer: turn both at once (m = 0). At m = 4 the small one ends: turn it again. At m = 7 the big one ends and the
small one still holds one minute of sand: turn the big one now. At m = 8 the small one ends, and exactly one minute
of sand has fallen in the big one: turn the big one again, that sand runs back in one minute, m = 9.

Scene: two hourglasses on a table, glass shown as a back half-shell so the sand is always visible; the sand level
is computed from the story clock m(t) and the list of turns of each glass, so every frame is physically exact.
A 3D time bar in front of the table grows with m (7 sand-coloured minutes, then two orange minutes).
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["ساعتان", "سبع", "أربع", "تسع", "بالضبط", "نتيجه", "بقلب", "الصغيره", "تقلبها", "الكبيره", "دقيقه",
             "تقلب", "واحده", "بيزا"]

SOFT = {"bg": "grad:ffe9b8:f6c2a0", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
SKY = {"bg": "grad:9ad8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}

HB, RB = 1.0, 0.7          # height and wide radius of one glass bulb
NECK = 0.07                # half gap at the neck
NLEV = 24                  # sand levels for the sand that rests on the wide end
XB, XS = -1.2, 1.2       # big (7) and small (4) glass positions
ZC = 1.35                  # neck height above the table top


# ============================ hourglass ============================
def hourglass(name, loc, sand_m):
    """root empty at the neck; bulb A above (local +z), bulb B below. Returns a dict of the moving parts."""
    g = K.empty(name, loc)
    zc = HB + NECK + 0.12
    for sd in (1, -1):
        K.cyl(name + "_cap%d" % sd, (0, 0, sd * zc), RB + 0.2, 0.2, "wood_d", parent=g, verts=28)
        K.torus(name + "_rim%d" % sd, (0, 0, sd * (HB + NECK)), RB, 0.035, "white", parent=g)
    for k in range(3):
        a = math.pi * (0.25 + 0.5 * k) + (0.0 if k < 2 else 0.5 * math.pi)
        K.cyl(name + "_rod%d" % k, (0.82 * math.cos(a), 0.82 * math.sin(a), 0), 0.055, 2 * zc, "wood_d", parent=g)
    # glass: back half only (the camera looks along +y), so the sand is never hidden
    K.shell(name + "_ga", NECK + 0.02, RB, HB, 0.04, "glass", loc=(0, 0, NECK), parent=g, a0=0.0, a1=math.pi)
    K.shell(name + "_gb", RB, NECK + 0.02, HB, 0.04, "glass", loc=(0, 0, -NECK - HB), parent=g, a0=0.0, a1=math.pi)
    P = dict(root=g)
    for side, sd in (("a", 1), ("b", -1)):
        # sand resting on the neck (this bulb on top): a cone with its tip at the neck, scaled uniformly
        nk = K.cyl(name + "_n" + side, (0, 0, 0), 0.03, HB, sand_m, parent=g, r2=RB * 0.94, verts=24)
        nk.data.transform(_shift(HB / 2))
        nk.location = (0, 0, sd * NECK)
        if sd < 0:
            nk.rotation_euler = (math.pi, 0, 0)
        P["n" + side] = nk
        # sand resting on the wide end (this bulb at the bottom): NLEV frustums
        lv = []
        for k in range(1, NLEV + 1):
            f = k / NLEV
            d = HB * (1 - (1 - f) ** (1.0 / 3.0))
            o = K.cyl(name + "_w%s%d" % (side, k), (0, 0, 0), RB * 0.94, d, sand_m, parent=g,
                      r2=RB * 0.94 * (1 - d / HB) + 0.03, verts=24)
            o.data.transform(_shift(d / 2))
            o.location = (0, 0, sd * (HB + NECK))
            o.rotation_euler = (math.pi, 0, 0) if sd > 0 else (0, 0, 0)
            lv.append(o)
        P["w" + side] = lv
    P["stream"] = K.cyl(name + "_str", (0, 0, 0), 0.03, HB * 0.9, sand_m, parent=g, verts=10)
    return P


def _shift(dz):
    from mathutils import Matrix
    return Matrix.Translation((0, 0, dz))


def glass_state(m, cap, turns):
    """sand on the physical top (minutes) and number of turns done at story time m.
    Starts with all sand in the bottom bulb; each turn swaps top and bottom; the top drains at 1 per minute."""
    top, n, tp = 0.0, 0, 0.0
    for tm in turns:
        top = max(0.0, top - (tm - tp))
        top, n, tp = cap - top, n + 1, tm
    return max(0.0, top - (m - tp)), n


def set_glass(P, cap, top, n, flip_u=0.0, show_stream=True):
    """place the sand: bulb A is on top when n is even. flip_u in 0..1 animates the half turn of the last turn."""
    a_top = (n % 2 == 0)
    amt = {"a": top if a_top else cap - top, "b": cap - top if a_top else top}
    for side in "ab":
        on_top = (side == "a") == a_top
        f = amt[side] / cap
        nk, lv = P["n" + side], P["w" + side]
        if on_top:
            s = f ** (1.0 / 3.0)
            nk.scale = (s, s, s)
            K.hide(nk, f < 0.01)
            for o in lv:
                K.hide(o, True)
        else:
            K.hide(nk, True)
            k = int(round(f * NLEV))
            for i, o in enumerate(lv):
                K.hide(o, i != k - 1)
    st = P["stream"]
    run = show_stream and top > 0.01 and flip_u >= 1.0
    K.hide(st, not run)
    st.location = (0, 0, -NECK - HB * 0.45) if a_top else (0, 0, NECK + HB * 0.45)
    ang = math.pi * (n - 1 + K.ease(flip_u)) if n > 0 else 0.0
    P["root"].rotation_euler = (0, ang, 0)


# ============================ Pisa tower (teaser; reused by FS-H031) ============================
def pisa_tower(name, loc, tilt_deg, parent=None):
    """the leaning tower: base drum, six arcaded floors, the belfry; root at the base centre, tilts about y."""
    g = K.empty(name, loc, parent=parent)
    R0, hf = 1.6, 1.15
    K.cyl(name + "_base", (0, 0, 0.9), R0, 1.8, "white", parent=g, verts=32)
    for k in range(8):
        a = 2 * math.pi * k / 8
        K.box(name + "_bl%d" % k, (R0 * math.cos(a), R0 * math.sin(a), 0.9), (0.18, 0.18, 1.7), "cream",
              parent=g, rot=(0, 0, a))
    z = 1.8
    for f in range(6):
        K.cyl(name + "_core%d" % f, (0, 0, z + hf / 2), R0 - 0.3, hf, "cream", parent=g, verts=28)
        K.cyl(name + "_fl%d" % f, (0, 0, z + 0.06), R0 + 0.12, 0.12, "white", parent=g, verts=32)
        for k in range(14):
            a = 2 * math.pi * (k + 0.5 * (f % 2)) / 14
            K.cyl(name + "_c%d_%d" % (f, k), (R0 * math.cos(a), R0 * math.sin(a), z + hf / 2), 0.07, hf - 0.1,
                  "white", parent=g, verts=8)
        z += hf
    K.cyl(name + "_top", (0, 0, z + 0.06), R0 + 0.12, 0.12, "white", parent=g, verts=32)
    K.cyl(name + "_bell", (0, 0, z + 0.65), R0 - 0.55, 1.1, "white", parent=g, verts=28)
    K.cyl(name + "_bcap", (0, 0, z + 1.25), R0 - 0.45, 0.12, "cream", parent=g, verts=28)
    g.rotation_euler = (0, math.radians(tilt_deg), 0)
    return g, z + 1.3


# ============================ the story clock ============================
def story(T):
    """m(t): story minutes against show time, keyed to the narration (holds while a line explains)."""
    k = [(T.l0(6), 0.0), (T.w(6, 3) - 0.1, 4.0), (T.l0(7) + 0.3, 4.0), (T.w(7, 2) + 0.2, 7.0),
         (T.l0(10), 7.0), (T.w(10, 2), 8.0), (T.w(12, 4), 8.0), (T.l1(12), 9.0)]
    return k


def m_at(K_, t):
    if t <= K_[0][0]:
        return 0.0
    for (t0, m0), (t1, m1) in zip(K_, K_[1:]):
        if t <= t1:
            return m0 + (m1 - m0) * (0 if t1 <= t0 else (t - t0) / (t1 - t0))
    return K_[-1][1]


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))
    KS = story(T)
    # turn times in story minutes, and the show times at which each turn is animated
    TB = [(0.0, T.w(5, 2)), (7.0, T.w(9, 3)), (8.0, T.w(12, 1) + 0.2)]
    TSm = [(0.0, T.w(5, 2)), (4.0, T.w(6, 3))]

    def scene(S):
        K.box("table", (0, 0.4, -0.15), (9, 4.5, 0.3), "wood")
        K.box("table_l", (0, 0.4, -1.6), (8.4, 4.0, 2.6), "wood_d")
        S.big = hourglass("big", (XB, 0, ZC), "sand")
        S.sml = hourglass("sml", (XS, 0, ZC), "orange")
        # time bar on the table edge: one tick per minute up to nine
        S.bar0 = K.box("bar0", (0, 0, 0), (1, 0.3, 0.3), "sand")
        S.bar1 = K.box("bar1", (0, 0, 0), (1, 0.3, 0.3), "orange")
        S.bar2 = K.box("bar2", (0, 0, 0), (1, 0.3, 0.3), "red")
        K.box("bar_bg", (0, -2.05, 0.0), (8.2, 0.34, 0.12), "dark")
        S.anchors.update(big=(XB, 0, ZC + HB + 0.9), sml=(XS, 0, ZC + HB + 0.9), smt=(XS, 0, ZC + 0.6),
                         bgb=(XB, 0, ZC - 0.6), bar=(0, -2.05, 0.6))

    MU = 0.9  # bar length per minute

    def bars(S, m):
        x0 = -4.05
        segs = ((S.bar0, 0.0, min(m, 7.0)), (S.bar1, 7.0, min(max(m, 7.0), 8.0)), (S.bar2, 8.0, min(max(m, 8.0), 9.0)))
        for o, a, b in segs:
            L_ = max(b - a, 0.0) * MU
            K.hide(o, L_ < 0.01)
            o.scale = (max(L_, 0.01), 1, 1)
            o.location = (x0 + a * MU + L_ / 2, -2.05, 0.1)

    def drive(S, t, upright_full=False):
        m = m_at(KS, t)
        for P, cap, turns in ((S.big, 7.0, TB), (S.sml, 4.0, TSm)):
            tm = [a for a, ts in turns if t >= ts]
            top, n = glass_state(m, cap, tm)
            fu = 1.0
            if n > 0:
                ts = turns[n - 1][1]
                fu = K.seg(t, ts, ts + 0.6)
            if upright_full:
                top, n, fu = 0.0, 0, 1.0
            set_glass(P, cap, top, n, fu)
            P["root"].location.z = ZC + 0.5 * math.sin(math.pi * fu) if n > 0 else ZC
        bars(S, m if not upright_full else 0.0)
        return m

    # ---------------- the question ----------------
    def a0(S, u, lt, t):
        drive(S, t, True)
        K.cam_orbit((0, 0, 1.2), 12.5 - 1.0 * u, -18 + 10 * u, 10, 28)
    add(0.0, scene, a0, "question", SOFT)

    def ap(S, u, lt, t):
        drive(S, t, True)
        K.cam_orbit((0, 0, 1.2), 12.0, -6 + 4 * u, 10, 28)
    add(T.l0(3), scene, ap, "pause", DARK)

    def a4(S, u, lt, t):
        drive(S, t, True)
        K.cam_orbit((0, 0, 1.2), 12.0, -2 + 4 * u, 10, 28)
    add(T.l0(4), scene, a4, "guess", SOFT)

    # ---------------- the answer, minute by minute ----------------
    def a5(S, u, lt, t):
        drive(S, t)
        if t < T.l0(8):
            K.cam_orbit((0, 0, 1.0), 12.0, -6 + 6 * u, 12, 28)
        elif t < T.l0(9):              # close on the small glass: one minute left on top
            f = K.ease(K.seg(t, T.l0(8), T.l0(8) + 0.8))
            K.cam_path(f, dict(target=(0, 0, 1.0), dist=12.0, yaw=-2, pitch=12, lens=28),
                       dict(target=(XS, 0, ZC + 0.5), dist=6.0, yaw=-2, pitch=8, lens=28))
        elif t < T.l0(11):
            f = K.ease(K.seg(t, T.l0(9), T.l0(9) + 0.8))
            K.cam_path(f, dict(target=(XS, 0, ZC + 0.5), dist=6.0, yaw=-2, pitch=8, lens=28),
                       dict(target=(0, 0, 1.0), dist=12.0, yaw=2, pitch=12, lens=28))
        elif t < T.l0(12):             # close on the big glass: one minute has fallen
            f = K.ease(K.seg(t, T.l0(11), T.l0(11) + 0.8))
            K.cam_path(f, dict(target=(0, 0, 1.0), dist=12.0, yaw=2, pitch=12, lens=28),
                       dict(target=(XB, 0, ZC - 0.3), dist=6.0, yaw=2, pitch=8, lens=28))
        else:
            f = K.ease(K.seg(t, T.l0(12), T.l0(12) + 0.8))
            K.cam_path(f, dict(target=(XB, 0, ZC - 0.3), dist=6.0, yaw=2, pitch=8, lens=28),
                       dict(target=(0, -0.6, 0.8), dist=11.0, yaw=0, pitch=16, lens=28))
    add(T.l0(5), scene, a5, "solve", SOFT)

    # ---------------- teaser: the leaning tower of Pisa ----------------
    def bt(S):
        K.box("ground", (0, 0, -0.1), (80, 80, 0.2), "grass")
        K.box("piazza", (0, 0, 0.0), (14, 10, 0.06), "stone")
        S.tw, top = pisa_tower("pisa", (0, 0, 0), 4.0)
        S.anchors.update(pisa=(0.6, 0, top + 0.6))

    def at(S, u, lt, t):
        K.cam_orbit((0.3, 0, 4.6), 21.0 - 2.0 * u, -14 + 8 * u, 8, 28)
    add(T.w(14, 6), bt, at, "teaser", SKY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="ساعتان رمليتان", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="card", t0=T.w(1, 2), t1=T.l1(2) + 0.1, text="7 دقائق", anchor="big", dy=-40, size=100, bg=Y_)
    add(type="card", t0=T.w(1, 5), t1=T.l1(2) + 0.1, text="4 دقائق", anchor="sml", dy=-40, size=100, bg=W_)
    add(type="card", t0=T.w(2, 2), t1=T.l1(2) + 0.1, text="9 دقائق بالضبط", x=0.5, y=0.13, size=100, bg=G_)
    add(type="emoji", t0=T.l0(3), t1=T.l1(3) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="emoji", t0=T.w(4, 4), t1=T.l1(4) + 0.1, code="274c", x=0.5, y=0.12, size=120)
    add(type="card", t0=T.w(4, 4), t1=T.l1(4) + 0.1, text="بلا نتيجة", x=0.5, y=0.22, size=105, bg=R)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="تقلب الساعتين", x=0.5, y=0.13, size=105, bg=Y_)
    add(type="card", t0=T.w(6, 3), t1=T.l1(6) + 0.1, text="تقلب الصغيرة من جديد", anchor="sml", dy=-40, size=95,
        bg=W_)
    add(type="card", t0=T.w(7, 5), t1=T.l1(7) + 0.1, text="مرت 7 دقائق", anchor="bar", dy=-70, size=100, bg=Y_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="رمل دقيقة", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(9, 3), t1=T.l1(9) + 0.1, text="تقلب الكبيرة", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.w(10, 2), t1=T.l1(10) + 0.1, text="تنتهي الصغيرة", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="رمل دقيقة", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(12, 0), t1=T.l1(12) + 0.1, text="الكبيرة من جديد", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.l0(13), t1=T.l1(13) + 0.1, text="7 ثم 1 ثم 1", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="emoji", t0=T.w(13, 6), t1=T.l1(13) + 0.1, code="2705", x=0.5, y=0.23, size=120)
    add(type="card", t0=T.w(13, 6), t1=T.l1(13) + 0.1, text="9", anchor="bar", dy=-70, size=130, bg=G_)
    add(type="card", t0=T.l0(14), t1=T.w(14, 6), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(14, 6), t1=T.l1(14) + 0.6, text="برج بيزا المائل", anchor="pisa", dy=-40, size=100,
        bg=W_)
    return O


def sfx(T):
    return [("riser", 0.1, -12), ("pop", T.w(1, 2)), ("pop", T.w(1, 5)), ("pop", T.w(2, 2)), ("tick", T.l0(3)),
            ("buzz", T.w(4, 4), -8), ("whoosh", T.w(5, 2), -8), ("whoosh", T.w(6, 3), -8), ("ding", T.w(7, 5)),
            ("pop", T.w(8, 2)), ("whoosh", T.w(9, 3), -8), ("ding", T.w(10, 2)), ("pop", T.w(11, 3)),
            ("whoosh", T.w(12, 0), -8), ("ding", T.l1(12) - 0.2), ("ding", T.w(13, 6)), ("ding", T.l0(14)),
            ("tick", T.w(14, 6) + 0.6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before the answer; lift on 'nine'."""
    return [("muffle", T.l0(3), T.l1(3)), ("cut", T.l1(4), T.l0(5)), ("lift", T.l0(13), T.l1(13))]
