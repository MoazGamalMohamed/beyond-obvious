"""FS-H031 «كيف أنقذوا برج بيزا المائل» — the tower leans because the soft soil sank under its south side.

Facts (checked): building began in 1173 and the lean started during construction; the soft clay and silt under the
south side compressed more. The lean grew to about 5.5 degrees and the tower was closed to visitors in 1990. In 1993
some 600 t of lead ingots were stacked on the north side as a counterweight. Then (1999-2001) the engineers did the
opposite of lifting the south: inclined drills under the north side pulled out small amounts of soil (about 38 m3
over many months); the north side settled and the top came back by about 45 cm (lean ~4 degrees). They kept the lean
on purpose. Engineers expect the tower to be stable for at least two centuries.

Scene: the tower (south = +x, leaning to the right), a cut-away of the soft ground below it, lead weights on the
north, inclined drills that pull soil out, and the tower turning back. South/north are labelled with narration words.
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

from ep_q030 import pisa_tower

HIGHLIGHT = ["يميل", "بيزا", "إيطاليا", "اللينه", "الجنوب", "يزداد", "أغلق", "الرصاص", "بالعكس", "الشمال",
             "المثاقب", "التربة", "نصف", "الميل", "شهرة", "لقرون", "القطار"]

SKY = {"bg": "grad:9ad8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
SOFT = {"bg": "grad:c8f0ff:ffe6c0", "clouds": False, "vignette": 0.25}

TILT0, TILT1 = 7.5, 5.0       # degrees, drawn ~1.4x the real 5.5 -> 4.0 so the change reads on a phone
TOPZ = 10.2                   # height of the tower model


# ============================ train and tunnel (teaser; reused by FS-Q031) ============================
def train(name, loc, ncars=4, carlen=2.3, gap=0.2, cols=("blue", "yellow", "teal", "pink")):
    """locomotive at +x (front), cars behind it along -x. Root at the very front of the train."""
    g = K.empty(name, loc)
    x = -carlen / 2
    for k in range(ncars):
        col = "red" if k == 0 else cols[(k - 1) % len(cols)]
        K.box(name + "_car%d" % k, (x, 0, 0.75), (carlen, 1.1, 1.0), col, parent=g, bevel=0.08)
        K.box(name + "_roof%d" % k, (x, 0, 1.3), (carlen - 0.1, 1.15, 0.1), "white", parent=g)
        for w in range(3):
            K.box(name + "_win%d_%d" % (k, w), (x - carlen * 0.3 + carlen * 0.3 * w, -0.56, 0.9), (0.4, 0.02, 0.35),
                  "glass", parent=g)
        for wx in (-carlen * 0.33, carlen * 0.33):
            K.cyl(name + "_wh%d_%.1f" % (k, wx), (x + wx, -0.56, 0.22), 0.2, 0.08, "dark", parent=g,
                  rot=(math.pi / 2, 0, 0))
        x -= carlen + gap
    K.box(name + "_nose", (0.05, 0, 0.6), (0.2, 1.0, 0.7), "yellow", parent=g)
    K.sphere(name + "_lamp", (0.16, 0, 1.0), 0.12, "white", parent=g)
    return g, ncars * carlen + (ncars - 1) * gap


def tunnel(name, x0, x1, cut=False):
    """a grassy hill with a stone portal at each end; cut=True drops the front wall so the inside shows."""
    L = x1 - x0
    xc = (x0 + x1) / 2
    K.box(name + "_back", (xc, 1.4, 1.0), (L, 1.2, 2.0), "rock")
    if cut:
        K.box(name + "_top", (xc, 1.2, 2.6), (L, 1.6, 1.2), "grass")
    else:
        K.box(name + "_top", (xc, 0, 2.6), (L, 4.0, 1.2), "grass")
    K.box(name + "_floor", (xc, 0, 0.02), (L, 2.4, 0.04), "dark")
    if not cut:
        K.box(name + "_front", (xc, -1.4, 1.0), (L, 1.2, 2.0), "rock")
    for xe in (x0, x1):
        for sy in (-1, 1):
            K.box(name + "_jamb%.0f%d" % (xe, sy), (xe, sy * 0.95, 1.1), (0.4, 0.3, 2.2), "stone")
        K.box(name + "_lint%.0f" % xe, (xe, 0, 2.15), (0.42, 2.2, 0.3), "stone")


def rails(name, x0, x1):
    K.box(name + "_bed", ((x0 + x1) / 2, 0, -0.02), (x1 - x0, 1.6, 0.06), "stone_d")
    for sy in (-0.45, 0.45):
        K.box(name + "_r%.1f" % sy, ((x0 + x1) / 2, sy, 0.05), (x1 - x0, 0.08, 0.08), "grey")


# ============================ the tower on its soft ground ============================
def site(S, cut=False):
    """piazza and ground; with cut, a cut-away of the soft soil under the tower (front face at y = -3)."""
    if cut:
        K.box("soil", (0, 3, -2.5), (22, 6, 5.0), "wet")
        K.box("soil2", (0, 3, -5.6), (22, 6, 1.2), "clay")
        K.box("lawn", (0, 3, 0.0), (22, 6, 0.08), "grass")
        K.box("bg_lawn", (0, 30, 0.0), (90, 54, 0.08), "grass")
    else:
        K.box("ground", (0, 0, -0.1), (90, 90, 0.2), "grass")
        K.box("piazza", (0, -3, 0.0), (16, 12, 0.06), "stone")
    S.tw, _ = pisa_tower("pisa", (0, 0, 0), TILT0)
    K.cyl("found", (0, 0, -0.5), 2.0, 1.0, "stone_d", parent=S.tw, verts=32)


def tilt(S, deg):
    S.tw.rotation_euler = (0, math.radians(deg), 0)
    S.tw.location.z = -abs(math.sin(math.radians(deg))) * 0.4


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: the tower, 800 years of leaning ----------------
    def b0(S):
        site(S)
        for k, (x, y) in enumerate(((-7, 4), (8, 6), (-9, -4), (10, -2))):
            PR.tree("tr%d" % k, (x, y, 0), h=3.0, seed=k)
        S.anchors.update(top=(1.0, 0, TOPZ + 0.8), base=(0, -2, 0.4))

    def a0(S, u, lt, t):
        tilt(S, TILT1)
        K.cam_orbit((0.4, 0, 5.2), 30.0 - 4 * u, -24 + 14 * u, 8, 28)
    add(0.0, b0, a0, "tower", SKY)

    # ---------------- soft soil, the south sinks, the lean grows ----------------
    def b1(S):
        site(S, cut=True)
        S.dn = PR.arrow3d("dn", (2.6, -1.0, 1.2), (2.6, -1.0, -1.4), "red", r=0.16, head=0.55)
        S.fence = []
        for k in range(9):
            S.fence.append(K.box("fen%d" % k, (-5.0 + 1.25 * k, -2.6, 0.6), (0.12, 0.12, 1.2), "red"))
        S.fence.append(K.box("fen_bar", (0, -2.6, 1.05), (10.2, 0.1, 0.16), "white"))
        S.anchors.update(soil=(0, -3, -2.6), south=(4.2, -3, 0.6), north=(-4.2, -3, 0.6))

    def a1(S, u, lt, t):
        g = K.ease(K.seg(t, T.l0(3), T.l1(4)))
        tilt(S, 0.6 + (TILT0 - 0.6) * g)
        K.hide(S.dn, not (T.l0(3) <= t < T.l1(4)))
        for o in S.fence:
            K.hide(o, t < T.l0(5))
        K.cam_orbit((0.2, 0, 2.6), 30.0, -4 + 4 * u, 8, 28)
    add(T.l0(2), b1, a1, "soil", SOFT)

    # ---------------- lead on the north, then the reverse idea ----------------
    def b2(S):
        site(S, cut=True)
        S.lead = []
        for k in range(12):
            a = math.pi * (0.62 + 0.76 * (k % 6) / 5)
            r = 2.4 + 0.0 * k
            S.lead.append(K.box("lead%d" % k, (r * math.cos(a), r * math.sin(a), 0.25 + 0.5 * (k // 6)),
                                (0.9, 0.6, 0.45), "dark", rot=(0, 0, a)))
        S.up = PR.arrow3d("up", (3.4, -1.0, -1.6), (3.4, -1.0, 1.0), "red", r=0.16, head=0.55)
        S.down = PR.arrow3d("down", (-3.4, -1.0, 1.0), (-3.4, -1.0, -1.6), "green", r=0.16, head=0.55)
        S.anchors.update(lead=(-2.6, -2, 1.6), south=(4.2, -3, 0.6), north=(-4.2, -3, 0.6), up=(3.4, -3.2, 1.6),
                         down=(-3.4, -3.2, 1.6))

    def a2(S, u, lt, t):
        tilt(S, TILT0)
        for k, o in enumerate(S.lead):
            K.hide(o, t < T.w(6, 4) + 0.12 * k)
        K.hide(S.up, t < T.l0(8))
        K.hide(S.down, t < T.w(8, 5))
        if t < T.l0(7):
            K.cam_orbit((-0.8, 0, 2.6), 24.0, -18 + 6 * u, 14, 28)
        else:
            f = K.ease(K.seg(t, T.l0(7), T.l0(7) + 0.8))
            K.cam_path(f, dict(target=(-0.8, 0, 2.6), dist=24.0, yaw=-12, pitch=14, lens=28),
                       dict(target=(0, 0, 2.6), dist=30.0, yaw=0, pitch=8, lens=28))
    add(T.l0(6), b2, a2, "lead", SOFT)

    # ---------------- inclined drills pull soil out from under the north side ----------------
    def b3(S):
        site(S, cut=True)
        S.drills, S.bits, S.holes = [], [], []
        for k, (zs, ze) in enumerate(((0.0, -2.2), (0.0, -3.0), (0.0, -3.8))):
            p0, p1 = (-9.0, -0.4, zs), (-1.2 + 0.25 * k, -0.4, ze)
            S.drills.append((K.cyl_between("dr%d" % k, p0, p1, 0.11, "steel"), p0, p1))
            for j in range(4):
                S.bits.append((K.box("bit%d_%d" % (k, j), (0, 0, 0), (0.28, 0.28, 0.28), "clay"), k, j))
            S.holes.append(K.sphere("hole%d" % k, (p1[0], -0.12, p1[2]), 0.32, "dark", scale=(1, 0.2, 1)))
        S.rig = K.box("rig", (-9.3, -1.1, 0.7), (1.2, 2.6, 1.4), "yellow", bevel=0.08)
        # where the top was: a red post on the old lean; the green post marks the new top
        a0, a1 = math.radians(TILT0), math.radians(TILT1)
        S.old = K.sphere("oldtop", (TOPZ * math.sin(a0), -2.0, TOPZ * math.cos(a0)), 0.28, "red")
        S.new = K.sphere("newtop", (TOPZ * math.sin(a1), -2.0, TOPZ * math.cos(a1)), 0.28, "green")
        S.anchors.update(drill=(-6.0, -3, 0.5), soil=(-3.0, -3, -2.4), top=(0.9, -2, TOPZ + 1.0),
                         north=(-4.2, -3, 0.6))

    def a3(S, u, lt, t):
        td, tx, tb = T.l0(9), T.l0(10), T.l0(11)
        for o, p0, p1 in S.drills:
            g = K.ease(K.seg(t, td + 0.3, td + 1.6))
            o.scale = (1, 1, max(g, 0.01))
            K.hide(o, g <= 0.0)
        for o, k, j in S.bits:      # small amounts of soil ride out along each drill, one after another
            _, p0, p1 = S.drills[k]
            ph = ((t - tx) * 0.55 + 0.25 * j + 0.1 * k) % 1.0
            on = tx <= t < tb + 0.6
            K.hide(o, not on)
            o.location = tuple(p1[i] + (p0[i] - p1[i]) * ph for i in range(3))
        for k, o in enumerate(S.holes):
            K.hide(o, not (tx + 0.4 * k <= t < tb + 1.0))
        g = K.ease(K.seg(t, tb, tb + 2.2))
        tilt(S, TILT0 + (TILT1 - TILT0) * g)
        K.hide(S.old, t < tb)
        K.hide(S.new, t < tb + 2.2)
        if t < tb:
            K.cam_orbit((-2.0, 0, 1.6), 30.0, -6 + 4 * K.seg(t, td, tb), 8, 28)
        else:
            f = K.ease(K.seg(t, tb, tb + 1.0))
            K.cam_path(f, dict(target=(-2.0, 0, 1.6), dist=30.0, yaw=-2, pitch=8, lens=28),
                       dict(target=(0, 0, 3.4), dist=30.0, yaw=0, pitch=6, lens=28))
    add(T.l0(9), b3, a3, "drill", SOFT)

    # ---------------- they kept the lean: it is the tower's fame ----------------
    def b4(S):
        site(S)
        S.fans = []
        for k, (x, y, c) in enumerate(((5.2, -7.0, "blue"), (-3.2, -8.2, "pink"), (1.4, -9.4, "yellow"))):
            b = K.Bean("fan%d" % k, (x, y, 0), body=c, h=0.9, hat="cap" if k == 0 else None,
                       hair=None if k == 0 else "wood_d")
            S.fans.append(b)
        for k, (x, y) in enumerate(((-7, 4), (8, 6), (-9, -4), (10, -2))):
            PR.tree("tr%d" % k, (x, y, 0), h=3.0, seed=k)
        S.anchors.update(top=(1.0, 0, TOPZ + 0.8))

    def a4(S, u, lt, t):
        tilt(S, TILT1)
        for k, b in enumerate(S.fans):        # the classic photo: hands up against the leaning tower
            b.pose(t, arms=(0.9, 0.9) if k == 0 else (0.25, 0.7), arms_fwd=(0.6, 0.6) if k == 0 else (0, 0),
                   mouth=0.3, hop=0.0 if k == 0 else 0.1)
        K.cam_orbit((0.6, -3, 4.6), 30.0 - 3 * u, -14 + 10 * u, 8, 28)
    add(T.l0(12), b4, a4, "fame", SKY)

    # ---------------- teaser: a train and a tunnel ----------------
    def bt(S):
        K.box("ground", (0, 0, -0.1), (90, 90, 0.2), "grass")
        rails("rl", -30, 30)
        tunnel("tn", 2.0, 14.0)
        S.tr, _ = train("tr", (0, 0, 0))
        S.anchors.update(tn=(8.0, 0, 4.2))

    def at(S, u, lt, t):
        S.tr.location.x = -2.0 + 3.0 * lt
        K.cam_orbit((3.0, 0, 1.4), 21.0, -34 + 8 * u, 12, 28)
    add(T.w(15, 5), bt, at, "teaser", SKY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="يميل منذ 800 عام", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="برج بيزا", x=0.5, y=0.13, size=120, bg=W_)
    add(type="card", t0=T.w(1, 4), t1=T.l1(1) + 0.1, text="إيطاليا", x=0.5, y=0.23, size=100, bg=G_)
    add(type="card", t0=T.w(2, 2), t1=T.l1(2) + 0.1, text="التربة اللينة", anchor="soil", dy=0, size=100, bg=Y_)
    add(type="card", t0=T.w(3, 2), t1=T.l1(4) + 0.1, text="قاعدته الجنوبية", anchor="south", dy=-40, size=95, bg=R)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="يزداد", x=0.5, y=0.13, size=110, bg=W_)
    add(type="emoji", t0=T.w(5, 1), t1=T.l1(5) + 0.1, code="274c", x=0.5, y=0.12, size=120)
    add(type="card", t0=T.w(5, 1), t1=T.l1(5) + 0.1, text="أغلق أمام الزوار", x=0.5, y=0.22, size=95, bg=R)
    add(type="card", t0=T.w(6, 3), t1=T.l1(6) + 0.1, text="الشمال", anchor="north", dy=-40, size=95, bg=B)
    add(type="card", t0=T.w(6, 4), t1=T.l1(6) + 0.1, text="أثقال الرصاص", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="بالعكس", x=0.5, y=0.13, size=120, bg=Y_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="يرفعوا الجهة المائلة", anchor="up", dy=-50, size=85, bg=R)
    add(type="card", t0=T.w(8, 5), t1=T.l1(8) + 0.1, text="أنزلوا جهة الشمال", anchor="down", dy=-50, size=85, bg=G_)
    add(type="card", t0=T.w(9, 1), t1=T.l1(9) + 0.1, text="المثاقب المائلة", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(10, 1), t1=T.l1(10) + 0.1, text="كميات التربة الصغيرة", x=0.5, y=0.13, size=100, bg=Y_)
    add(type="card", t0=T.w(10, 4), t1=T.l1(10) + 0.1, text="على مدى شهور", x=0.5, y=0.23, size=90, bg=W_)
    add(type="card", t0=T.w(11, 6), t1=T.l1(11) + 0.1, text="نحو نصف متر", anchor="top", dy=-100, size=100, bg=G_)
    add(type="card", t0=T.w(12, 1), t1=T.l1(12) + 0.1, text="تركوا الميل", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(13, 2), t1=T.l1(13) + 0.1, text="شهرة البرج", x=0.5, y=0.13, size=110, bg=G_)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.1, text="سيصمد لقرون", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.l0(15), t1=T.w(15, 5), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(15, 5), t1=T.l1(15) + 0.6, text="القطار والنفق", anchor="tn", dy=-50, size=105, bg=W_)
    return O


def sfx(T):
    return [("riser", 0.1, -12), ("pop", T.w(1, 1)), ("pop", T.w(1, 4)), ("pop", T.w(2, 2)),
            ("rumble", T.l0(3), -10), ("pop", T.w(4, 2)), ("buzz", T.w(5, 1), -8), ("clang", T.w(6, 4), -8),
            ("tick", T.l0(7)), ("pop", T.w(8, 2)), ("ding", T.w(8, 5)), ("rumble", T.w(9, 1), -12),
            ("pop", T.w(10, 1)), ("ding", T.w(11, 6)), ("pop", T.w(12, 1)), ("ding", T.w(13, 2)),
            ("ding", T.w(14, 4)), ("ding", T.l0(15)), ("whoosh", T.w(15, 5) + 0.3, -8)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: a cut before 'they thought in reverse'; lift when the top comes back."""
    return [("cut", T.l1(6), T.l0(7)), ("lift", T.l0(11), T.l1(11))]
