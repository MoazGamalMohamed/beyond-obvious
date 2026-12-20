"""FS-H024 «كيف دفعوا جسرا فوق الوادي» — the Millau viaduct (France, opened 2004).

The steel deck was not lifted by cranes: it was assembled on the plateaus at both ends and pushed out over the
seven concrete piers (tallest ~245 m) and seven temporary steel towers set between them (incremental launching).
Hydraulic "translators" on every support lifted the deck a little, pushed it forward (about 600 mm per cycle,
less than a metre) and set it down again; GPS tracked the deck front. The two halves met above the Tarn valley
in 2004, then the temporary towers were removed and the masts and stay cables installed. In valley fog cars drive
above the clouds.

Model: 1 unit ~ 10 m. Valley along x, deck at z = ZD, camera on -y.
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["الرافعات", "دفعوه", "ميو", "مئتين", "هناك", "الجهتين", "مؤقته", "دفع", "الأمام", "متر",
             "شهور", "يتبعون", "تلاقى", "الصواري", "السحاب", "الدب"]

SKY = {"bg": "grad:8fd3ff:fff1cc", "clouds": True, "sun": (0.4, -0.6, 0.7)}
DUSK = {"bg": "grad:ffc48a:9ab8ff", "clouds": False, "vignette": 0.2}
SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
SNOW = {"bg": "grad:d8f0ff:ffffff", "clouds": False, "vignette": 0.2}

ZD = 24.0                                 # deck level
PIERS = [-22.5, -15.0, -7.5, 0.0, 7.5, 15.0, 22.5]
TOWERS = [-18.75, -11.25, -3.75, 3.75, 11.25, 18.75]
EDGE = 30.0                               # plateau edge
MEET = 3.75                               # where the two halves meet
BACK = 46.0                               # assembly yards on the plateaus


def ground(x):
    a = abs(x)
    if a <= 8.0:
        return 0.0
    if a >= EDGE:
        return 20.0
    return 20.0 * (a - 8.0) / (EDGE - 8.0)


def valley(S):
    ang = math.atan2(20.0, EDGE - 8.0)
    ln = math.hypot(20.0, EDGE - 8.0)
    parts = [K.box("vfloor", (0, 0, -0.5), (16.2, 160.0, 1.0), "grass")]
    for sd in (-1, 1):
        parts.append(K.box("plat%d" % (sd > 0), (sd * 75.0, 0, 9.5), (90.0, 160.0, 21.0), "grass"))
        parts.append(K.box("slope%d" % (sd > 0), (sd * (EDGE + 8.0) / 2, 0, 10.0 - 0.6), (ln + 0.6, 160.0, 1.2), "grass",
                           rot=(0, -sd * ang, 0)))
    K.join(parts, "valley")
    K.box("river", (0, 0, 0.05), (12.0, 160.0, 0.12), "water")
    for k, (x, y) in enumerate(((-38, -6), (-42, 5), (-35, 9), (39, -7), (44, 4), (36, 10), (-50, -2), (51, -3))):
        PR.tree("tr%d" % k, (x, y, 20.0), h=3.2, seed=k)


def pier(name, x):
    g0 = ground(x)
    h = ZD - 0.5 - g0
    low = K.box(name + "_lo", (x, 0, g0 + 0.66 * h / 2), (1.9, 2.2, 0.66 * h), "concrete")
    hi = [K.box(name + "_h%d" % sd, (x + 0.55 * sd, 0, g0 + 0.66 * h + 0.34 * h / 2), (0.7, 1.9, 0.34 * h),
                "concrete") for sd in (-1, 1)]
    K.join([low] + hi, name)
    K.box(name + "_jack", (x, 0, ZD - 0.42), (2.0, 2.0, 0.28), "yellow")


def tower(name, x):
    g0 = ground(x)
    h = ZD - 0.5 - g0
    parts = []
    for sx in (-0.6, 0.6):
        for sy in (-0.7, 0.7):
            parts.append(K.box(name + "_l%d%d" % (sx > 0, sy > 0), (x + sx, sy, g0 + h / 2), (0.16, 0.16, h), "steel"))
    n = max(2, int(h / 2.2))
    for k in range(n):
        z0, z1 = g0 + h * k / n, g0 + h * (k + 1) / n
        for sy in (-0.7, 0.7):
            parts.append(K.cyl_between(name + "_x%d%d" % (k, sy > 0), (x - 0.6, sy, z0), (x + 0.6, sy, z1), 0.06,
                                       "steel", verts=6))
    t = K.join(parts, name)
    K.box(name + "_jack", (x, 0, ZD - 0.42), (1.6, 1.8, 0.28), "yellow")
    return t


def mast(name, x):
    root = K.empty(name, (x, 0, ZD + 0.4))
    parts = [K.cyl(name + "_m", (0, 0, 4.4), 0.32, 8.8, "white", parent=root, r2=0.12, verts=10)]
    for sd in (-1, 1):
        for k in range(4):
            parts.append(K.cyl_between(name + "_s%d%d" % (sd > 0, k), (0, 0, 8.2 - 0.6 * k),
                                       (sd * (1.4 + 0.75 * k), 0, 0.1), 0.035, "yellow", verts=6))
    K.join(parts, name + "_body")
    return root


def bridge(S, masts=True, towers=True):
    valley(S)
    for k, x in enumerate(PIERS):
        pier("p%d" % k, x)
    S.towers = [tower("t%d" % k, x) for k, x in enumerate(TOWERS)] if towers else []
    S.deckL = K.box("deckL", (0, 0, 0), (1.0, 2.8, 0.8), "white")
    S.deckR = K.box("deckR", (0, 0, 0), (1.0, 2.8, 0.8), "white")
    S.masts = [mast("m%d" % k, x) for k, x in enumerate(PIERS)] if masts else []


def set_deck(S, p):
    """p = 0: both halves on their plateaus; p = 1: met at MEET."""
    xl = -EDGE - 2.0 + (MEET + EDGE + 2.0) * p
    xr = EDGE + 2.0 - (EDGE + 2.0 - MEET) * p
    S.deckL.scale = (xl + BACK, 1, 1)
    S.deckL.location = ((xl - BACK) / 2, 0, ZD)
    S.deckR.scale = (BACK - xr, 1, 1)
    S.deckR.location = ((xr + BACK) / 2, 0, ZD)
    return xl, xr


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: the deck front sliding over a pier ----------------
    def b0(S):
        bridge(S, masts=False)
        S.anchors.update(front=(-10.0, 0, ZD + 1.5))

    def a0(S, u, lt, t):
        xl, _ = set_deck(S, 0.55 + 0.06 * u)
        K.cam_orbit((xl - 3.0, 0, ZD - 4.0), 36.0 - 4 * u, -56 + 8 * u, 20, 28)
    add(0.0, b0, a0, "hook", SKY)

    # ---------------- the finished viaduct, the tallest pier ----------------
    def b1(S):
        bridge(S, towers=False)
        S.anchors.update(tall=(0.0, 0, ZD + 10.0), deck=(0, 0, ZD + 2))

    def a1(S, u, lt, t):
        set_deck(S, 1.0)
        K.cam_orbit((0, 0, 13.0), 80.0 - 6 * u, -60 + 8 * u, 24, 28)
    add(T.l0(1), b1, a1, "whole", SKY)

    # ---------------- both halves built on land, temporary towers ----------------
    def b2(S):
        bridge(S, masts=False)
        S.anchors.update(left=(-EDGE - 6, 0, ZD + 2), right=(EDGE + 6, 0, ZD + 2), tower=(-3.75, 0, ZD + 2))

    def a2(S, u, lt, t):
        set_deck(S, 0.0)
        for k, tw in enumerate(S.towers):
            f = K.back_out(K.seg(t, T.w(5, 1) + 0.12 * k, T.w(5, 1) + 0.12 * k + 0.5))
            tw.scale = (1, 1, max(0.02, f))
            K.hide(tw, f <= 0.0)
        K.cam_orbit((0, 0, 12.0), 82.0, -58 + 6 * u, 24, 28)
    add(T.l0(3), b2, a2, "land", DUSK)

    # ---------------- close-up: the pushing machine on a pier top ----------------
    def b3(S):
        K.box("ptop", (0, 0, ZD - 4.0), (1.9, 2.2, 7.0), "concrete")
        S.base = K.box("jbase", (0, 0, ZD - 0.42), (2.0, 2.0, 0.28), "yellow")
        S.lift = K.box("jlift", (0, 0, ZD - 0.2), (1.2, 1.6, 0.18), "orange")
        S.ram = K.cyl("ram", (0, 0, 0), 0.14, 1.4, "dark", rot=(0, math.pi / 2, 0))
        S.deck = K.box("cdeck", (0, 0, 0), (16.0, 2.8, 0.8), "white")
        for k in range(10):
            K.box("seam%d" % k, (-7.5 + 1.6 * k, -1.42, 0), (0.05, 0.03, 0.8), "grey", parent=S.deck)
        S.anchors.update(jack=(0.0, 0, ZD + 1.2))

    def a3(S, u, lt, t):
        cyc = 2.4
        ph = (t % cyc) / cyc
        n = int(t / cyc)
        up = K.ease(K.clamp(ph / 0.2)) * (1 - K.ease(K.clamp((ph - 0.7) / 0.2)))
        push = K.ease(K.clamp((ph - 0.2) / 0.5))
        dx = 0.6 * (n + push)
        S.lift.location = (0.3 * push - 0.15, 0, ZD - 0.2 + 0.12 * up)
        S.ram.location = (-1.3 + 0.15 * push, 0, ZD - 0.2 + 0.12 * up)
        S.deck.location = (dx - 8.0, 0, ZD + 0.4 + 0.12 * up)
        K.cam_orbit((0.0, 0, ZD - 0.5), 9.0, -28 + 8 * u, 10, 28)
    add(T.l0(6), b3, a3, "jack", SOFT)

    # ---------------- creeping over the valley, GPS, the meeting ----------------
    def b4(S):
        bridge(S, masts=False)
        S.sat = K.empty("sat", (-8.0, -4.0, 52.0))
        K.box("sat_b", (0, 0, 0), (1.6, 1.2, 1.2), "gold", parent=S.sat)
        for sd in (-1, 1):
            K.box("sat_p%d" % sd, (2.3 * sd, 0, 0), (2.6, 1.0, 0.08), "navy", parent=S.sat)
        S.beams = [K.cyl_between("beam%d" % k, (0, 0, 0), (0, 0, 1), 0.08, "pink", verts=8) for k in range(2)]
        S.flash = K.torus("flash", (MEET, -1.6, ZD), 1.0, 0.18, "yellow", rot=(math.pi / 2, 0, 0), seg=28, rseg=8)
        S.anchors.update(meet=(MEET, 0, ZD + 3), sat=(-8.0, 0, 55.0))

    def a4(S, u, lt, t):
        p = 0.15 + 0.85 * K.ease(K.seg(t, T.l0(9), T.l1(11) - 0.6))
        xl, xr = set_deck(S, p)
        on = T.l0(10) <= t < T.l1(10) + 0.2
        K.hide(S.sat, not on)
        for k, (b, x) in enumerate(zip(S.beams, (xl, xr))):
            K.hide(b, not on)
            if on:
                a, c = (-8.0, -4.0, 51.0), (x, 0, ZD + 0.6)
                d = [c[i] - a[i] for i in range(3)]
                ln = math.sqrt(sum(v * v for v in d))
                b.location = tuple((a[i] + c[i]) / 2 for i in range(3))
                b.scale = (1, 1, ln)
                b.rotation_euler = K.Vector(d).to_track_quat("Z", "Y").to_euler()
        f = K.seg(t, T.w(11, 2), T.w(11, 2) + 0.8)
        K.hide(S.flash, not (0 < f < 1))
        S.flash.scale = (0.4 + 2.2 * f,) * 3
        K.cam_orbit((0, 0, 20.0 if t < T.l0(10) else 28.0), 84.0, -56 + 6 * u, 22, 28)
    add(T.l0(9), b4, a4, "creep", DUSK)

    # ---------------- towers out, masts and cables in ----------------
    def b5(S):
        bridge(S)
        S.anchors.update(mast=(0.0, 0, ZD + 11), deck=(0, 0, ZD + 2))

    def a5(S, u, lt, t):
        set_deck(S, 1.0)
        for k, tw in enumerate(S.towers):
            f = K.ease(K.seg(t, T.w(12, 1) + 0.1 * k, T.w(12, 1) + 0.1 * k + 0.6))
            tw.scale = (1, 1, max(0.02, 1 - f))
            K.hide(tw, f >= 1.0)
        for k, m in enumerate(S.masts):
            f = K.back_out(K.seg(t, T.w(12, 4) + 0.1 * k, T.w(12, 4) + 0.1 * k + 0.6))
            m.scale = (1, 1, max(0.02, f))
            K.hide(m, f <= 0.0)
        K.cam_orbit((0, 0, 14.0), 80.0, -60 + 6 * u, 22, 28)
    add(T.l0(12), b5, a5, "masts", SKY)

    # ---------------- above the clouds ----------------
    def b6(S):
        bridge(S, towers=False)
        S.fog = []
        for k in range(18):
            x = -8 + 30 * k / 17.0
            S.fog.append(PR.cloud_puff("fog%d" % k, (x, -6.0 + 12.0 * ((k * 7) % 5) / 4.0, 16.5 + 1.5 * ((k * 3) % 4) / 3.0),
                                       s=1.6 + 0.4 * (k % 3)))
        S.cars = []
        for k, col in enumerate(("red", "blue", "yellow", "teal")):
            c = K.box("car%d" % k, (0, 0, 0), (1.3, 0.7, 0.55), col, bevel=0.12)
            S.cars.append(c)
        S.anchors.update(cars=(0, 0, ZD + 2))

    def a6(S, u, lt, t):
        set_deck(S, 1.0)
        for k, c in enumerate(S.cars):
            sd = 1 if k % 2 == 0 else -1
            x = ((t * 3.5 + 9.0 * k) % 60.0 - 30.0) * sd
            c.location = (x, -0.65 * sd, ZD + 0.7)
        K.cam_orbit((-4.0 + 4 * u, 0, ZD - 1.0), 34.0, -72 + 8 * u, 7, 28)
    add(T.l0(13), b6, a6, "fog", DUSK)

    # ---------------- teaser: the hunter's tent and the big bear ----------------
    def bt(S):
        from ep_q024 import bear, tent
        K.box("ice", (0, 0, -0.2), (60, 60, 0.4), "white")
        tent("tent", (-1.8, 0.6, 0))
        S.bear = bear("bear", (1.6, 0, 0), s=1.0, rot=-0.5)
        S.anchors.update(bear=(1.6, 0, 2.6))

    def at(S, u, lt, t):
        S.bear.rotation_euler.z = -0.5 + 0.1 * math.sin(2 * t)
        K.cam_orbit((0, 0, 1.0), 12.0, -10 + 10 * u, 10, 28)
    add(T.w(14, 4), bt, at, "teaser", SNOW)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 3), text="لم ترفعه الرافعات", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(1, 2), t1=T.l1(1) + 0.1, text="جسر ميو - فرنسا", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="≈ 250 م", anchor="tall", dy=-60, size=115, bg=Y_)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="على الأرض", anchor="left", dy=-60, size=95, bg=W_)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="أبراج مؤقتة", anchor="tower", dy=-60, size=95, bg=R)
    add(type="card", t0=T.w(6, 4), t1=T.l1(6) + 0.1, text="آلات الدفع", anchor="jack", dy=-80, size=105, bg=Y_)
    add(type="card", t0=T.w(7, 3), t1=T.l1(7) + 0.1, text="ترفع وتدفع", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.w(8, 3), t1=T.l1(8) + 0.1, text="أقل من متر", x=0.5, y=0.13, size=115, bg=G_)
    add(type="card", t0=T.w(9, 5), t1=T.l1(9) + 0.1, text="شهور", x=0.5, y=0.13, size=120, bg=W_)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="تلاقى الجزءان", anchor="meet", dy=-70, size=95, bg=G_)
    add(type="card", t0=T.w(12, 5), t1=T.l1(12) + 0.1, text="الصواري والحبال", anchor="mast", dy=-50, size=90, bg=W_)
    add(type="card", t0=T.w(13, 4), t1=T.l1(13) + 0.1, text="فوق السحاب", x=0.5, y=0.13, size=115, bg=B)
    add(type="card", t0=T.l0(14), t1=T.w(14, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="غدا: ما لون الدب؟", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -6), ("rumble", T.w(0, 3), -10), ("pop", T.w(1, 2)), ("riser", T.w(2, 3), -10),
            ("pop", T.l0(3)), ("pop", T.w(4, 2)), ("clang", T.w(5, 3), -8), ("clang", T.w(6, 4), -6),
            ("air", T.w(7, 3), -8), ("ding", T.w(8, 3)), ("rumble", T.l0(9), -12), ("tick", T.l0(10)),
            ("ding", T.w(11, 2)), ("clang", T.w(12, 1), -8), ("pop", T.w(12, 4)), ("whoosh", T.l0(13), -8),
            ("ding", T.l0(14)), ("whoosh", T.w(14, 4), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled at the slow push, a cut before the halves meet, lift above the clouds."""
    return [("muffle", T.l0(8), T.l1(8)), ("cut", T.l0(11) - 0.6, T.l0(11)), ("lift", T.l0(13), T.l1(13))]
