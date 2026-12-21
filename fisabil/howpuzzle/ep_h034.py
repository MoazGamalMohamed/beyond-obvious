"""FS-H034 «كيف تعمل موانئ الحاويات» — the container port.

The largest container ships carry more than 20,000 standard boxes (24,000 TEU class) and are worked in a few
days. Every container has the same ISO width and height and standard lengths, with a steel corner casting at each
of its eight corners. The crane's spreader lands on the box, four twist-locks drop into the top castings and turn
a quarter turn, so the box is held firmly and lifted. On board, twist-locks between the boxes and lashing tie each
column into one block. A yard computer knows the slot of every box and stacks the one leaving first on top.

Quay along x at y = +6; the ship along x at y = 0; camera mostly on -y.
"""
import math

try:
    import kit3d as K
    import fbk as F
except ImportError:      # post.py imports this file outside Blender
    K = F = None

HIGHLIGHT = ["عشرين", "أيام", "السرعة", "واحدة", "ثقب", "إطار", "ربع", "بإحكام", "بالأقفال", "الواحد", "الحاسوب",
             "أولا", "أرخص", "الطوبة"]

SEA = {"bg": "grad:66c6ff:e8f8ff", "clouds": True, "sun": (0.4, -0.7, 0.6), "vignette": 0.15}
DUSK = {"bg": "grad:ffb37a:7a5cff", "clouds": True, "sun": (0.6, -0.5, 0.4), "vignette": 0.2}
SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
WARM = {"bg": "grad:fff0c8:ffd0e0", "clouds": False, "vignette": 0.25}


def port_base(S):
    K.box("sea", (0, -10, -0.6), (400, 40, 0.1), "water")
    K.box("quay", (0, 30, -0.4), (400, 52, 1.6), "concrete")
    K.box("edge", (0, 4.0, 0.42), (400, 0.3, 0.05), "yellow")


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: the giant ship at the quay, cranes working ----------------
    def b0(S):
        port_base(S)
        S.ship, S.boxes = F.container_ship("ship", (0, 0, 0), s=1.0, rows=7, tiers=4, seed=4)
        S.cr = [F.Crane("cr%d" % k, x, qy=6.5, zb=13.0) for k, x in enumerate((-4.0, 4.5))]
        S.carry = [F.container("carry%d" % k, (0, 0, 0), m) for k, m in enumerate(("orange", "blue"))]
        S.anchors.update(ship=(0, 0, 4.5), crane=(4.5, 6, 14))

    def cycle(cr, box, t, ph, x):
        """pick from the ship top (y=0, z=3.6) and set down on the quay (y=6.5, z=0.4) in a 6 s loop."""
        c = ((t + ph) % 6.0) / 6.0
        if c < 0.2:
            yt, h = 0.0, 3.6 + 6.0 * (1 - K.ease(c / 0.2))
        elif c < 0.35:
            yt, h = 0.0, 3.6 + 6.0 * K.ease((c - 0.2) / 0.15)
        elif c < 0.6:
            yt, h = 6.5 * K.ease((c - 0.35) / 0.25), 9.6
        elif c < 0.75:
            yt, h = 6.5, 9.6 - 9.2 * K.ease((c - 0.6) / 0.15)
        else:
            yt, h = 6.5 * (1 - K.ease((c - 0.75) / 0.25)), 0.4 + 9.2 * K.ease((c - 0.75) / 0.25)
        cr.move(yt, h + 0.86, 1.0 if 0.2 <= c < 0.75 else 0.0)
        box.location = (x, yt, h) if 0.2 <= c < 0.75 else (x, 0.0 if c < 0.2 else 6.5, 3.6 if c < 0.2 else 0.4)
        K.hide(box, c >= 0.75)

    def a0(S, u, lt, t):
        cycle(S.cr[0], S.carry[0], t, 1.2, -4.0)
        cycle(S.cr[1], S.carry[1], t, 4.0, 4.5)
        if t < T.l0(1):
            K.cam_orbit((0, 2, 4.0), 46.0 - 3 * u, -40 + 8 * u, 14, 28)
        else:
            K.cam_orbit((0, 2, 5.0), 40.0, -28 + 6 * u, 18, 28)
    add(0.0, b0, a0, "port", SEA)

    # ---------------- the same box everywhere ----------------
    def b1(S):
        K.box("floor", (0, 0, -0.1), (60, 60, 0.2), "asphalt")
        S.bx = [F.container("sz%d" % k, (0, 0, 0), m, corners=True) for k, m in enumerate(("red", "blue", "green"))]
        P = __import__("props")
        S.dim = [P.arrow3d("dw", (-1.6, -0.6, 2.85), (1.6, -0.6, 2.85), "pink", r=0.04, head=0.18),
                 P.arrow3d("dw2", (1.6, -0.6, 2.85), (-1.6, -0.6, 2.85), "pink", r=0.04, head=0.18)]
        S.anchors.update(boxes=(0, 0, 3.4), corner=(1.2, -0.4, 0.9))

    def a1(S, u, lt, t):
        for k, b in enumerate(S.bx):
            f = K.back_out(K.seg(t, T.l0(3) + 0.25 * k, T.l0(3) + 0.25 * k + 0.6))
            b.location = (0, 0, 0.88 * k + 3.0 * (1 - f))
        for d in S.dim:
            K.hide(d, t < T.w(3, 2) or t >= T.l0(4))
        if t < T.l0(4):
            K.cam_orbit((0, 0, 1.5), 9.5, -20 + 8 * u, 12, 28)
        else:
            f = K.ease(K.seg(t, T.l0(4), T.l0(4) + 1.0))
            K.cam_path(f, dict(target=(0, 0, 1.5), dist=9.5, yaw=-14, pitch=12, lens=28),
                       dict(target=(1.14, -0.34, 2.45), dist=3.6, yaw=-36, pitch=22, lens=28))
    add(T.l0(3), b1, a1, "standard", WARM)

    # ---------------- the spreader lands, locks turn a quarter, lift ----------------
    def b2(S):
        K.box("deck", (0, 0, -0.1), (40, 40, 0.2), "navy")
        F.container("under", (0, 0, 0), "grey")
        S.box = F.container("pick", (0, 0, 0.88), "orange", corners=True)
        S.cr = F.Crane("crx", 0.0, qy=14.0, zb=9.0)
        S.anchors.update(spr=(0, 0, 3.2), locks=(1.1, 0, 2.2))

    def a2(S, u, lt, t):
        t_land = T.w(5, 3)
        t_turn = T.w(6, 6)
        t_lift = T.w(7, 3)
        down = K.ease(K.seg(t, T.l0(5), t_land + 0.4))
        h = 1.76 + 3.5 * (1 - down)
        lift = K.ease(K.seg(t, t_lift, T.l1(7) + 0.3))
        h += 3.0 * lift
        turn = K.ease(K.seg(t, t_turn, t_turn + 0.5))
        S.cr.move(0.0, h - 0.06, turn)
        S.box.location = (0, 0, 0.88 + 3.0 * lift)
        if t < T.l0(6):
            K.cam_orbit((0, 0, 2.4), 9.0, -24 + 6 * u, 16, 28)
        elif t < T.l0(7):
            K.cam_orbit((1.0, -0.2, 2.1), 3.8, -30, 30, 28)
        else:
            K.cam_orbit((0, 0, 3.2), 10.0, -22, 12, 28)
    add(T.l0(5), b2, a2, "spreader", SOFT)

    # ---------------- on board: twist-locks tie the columns into one block ----------------
    def b3(S):
        K.box("deck", (0, 0, -0.1), (40, 40, 0.2), "navy")
        S.col = []
        for c in range(4):
            for h in range(5):
                S.col.append(F.container("st%d_%d" % (c, h), (0, -1.35 + 0.9 * c, 0.88 * h + (0.14 if h >= 2 else 0)),
                                         F.CONT_COLS[(c * 3 + h) % len(F.CONT_COLS)], corners=(c == 0)))
        S.tl = K.empty("tlock", (1.14, -1.35 - 0.34, 0.88 * 2 + 0.07))
        K.box("tl_b", (0, 0, 0), (0.24, 0.16, 0.06), "yellow", parent=S.tl)
        K.box("tl_h", (0, -0.16, 0), (0.06, 0.2, 0.04), "yellow", parent=S.tl)
        K.cyl("tl_up", (0, 0, 0.08), 0.07, 0.12, "yellow", parent=S.tl, r2=0.03, verts=8)
        K.cyl("tl_dn", (0, 0, -0.08), 0.03, 0.12, "yellow", parent=S.tl, r2=0.07, verts=8)
        S.anchors.update(lock=(1.14, -1.7, 2.3), stack=(0, 0, 5.0))

    def a3(S, u, lt, t):
        S.tl.rotation_euler = (0, 0, (math.pi / 2) * K.ease(K.seg(t, T.w(8, 5), T.w(8, 5) + 0.6)))
        if t < T.l0(9):
            K.cam_orbit((1.0, -1.7, 1.85), 4.6, -40, 12, 28)
        else:
            f = K.ease(K.seg(t, T.l0(9), T.l0(9) + 1.2))
            K.cam_path(f, dict(target=(1.0, -1.7, 1.85), dist=4.6, yaw=-40, pitch=12, lens=28),
                       dict(target=(0, 0, 2.2), dist=12.0, yaw=-30, pitch=12, lens=28))
    add(T.l0(8), b3, a3, "lock", WARM)

    # ---------------- the yard: the box that leaves first goes on top ----------------
    def b4(S):
        K.box("yard", (0, 0, -0.1), (80, 80, 0.2), "asphalt")
        for k in range(9):
            K.box("line%d" % k, (0, -8 + 2 * k, 0.01), (30, 0.06, 0.02), "white")
        S.go = None
        for r in range(6):
            for c in range(8):
                nh = 1 + (r * 5 + c * 3) % 3
                for h in range(nh):
                    F.container("y%d_%d_%d" % (r, c, h), (-8.5 + 2.6 * c, -6.5 + 1.0 * r * 2, 0.88 * h),
                                F.CONT_COLS[(r + c + h) % len(F.CONT_COLS)])
        S.go = F.container("leaving", (0, 0, 0), "yellow", corners=True)
        S.ring = K.torus("halo", (0, 0, 0), 1.7, 0.06, "yellow", seg=40, rseg=8)
        S.anchors.update(go=(-0.7, -0.5, 4.2))

    def a4(S, u, lt, t):
        x0, y0 = -0.7, -0.5
        f = K.ease(K.seg(t, T.w(11, 1), T.w(11, 5)))
        S.go.location = (x0, y0, 0.88 * 2 + 4.5 * (1 - f))
        S.ring.location = (S.go.location.x, y0, S.go.location.z + 1.3)
        S.ring.scale = (1 + 0.1 * math.sin(6 * t),) * 3
        K.cam_orbit((-0.7, -0.5, 1.5), 24.0, -30 + 10 * u, 44, 28)
    add(T.l0(10), b4, a4, "yard", DUSK)

    # ---------------- cheaper: the ship sails ----------------
    def b5(S):
        K.box("sea", (0, 0, -0.6), (400, 400, 0.1), "water")
        S.ship, _ = F.container_ship("ship2", (0, 0, 0), s=1.0, rows=7, tiers=4, seed=9)
        S.anchors.update(ship=(0, 0, 4.0))

    def a5(S, u, lt, t):
        S.ship.location = (-3 + 6 * u, 0, 0.05 * math.sin(1.3 * t))
        K.cam_orbit((0, 0, 1.0), 44.0, -40 + 10 * u, 14, 28)
    add(T.l0(12), b5, a5, "sail", DUSK)

    # ---------------- teaser: a brick on a balance ----------------
    def bt(S):
        K.box("table", (0, 0, -0.15), (9, 4, 0.3), "wood_d")
        S.bal, S.beam, S.pans = F.balance("bal", (0, 0, 0))
        F.brick("br", (0, 0, 0.06), parent=S.pans[0][1])
        S.anchors.update(bal=(0, 0, 4.0))

    def at(S, u, lt, t):
        F.tilt(S.beam, S.pans, -0.18 + 0.05 * math.sin(2.5 * t))
        K.cam_orbit((0, 0, 1.8), 15.5, -10 + 8 * u, 10, 28)
    add(T.w(13, 4), bt, at, "teaser", WARM)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="أكثر من عشرين ألف حاوية", x=0.5, y=0.12, size=92, fill=Y_)
    add(type="card", t0=T.w(1, 2), t1=T.l1(1) + 0.1, text="بضعة أيام", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="مقاسات واحدة", anchor="boxes", dy=-80, size=95, bg=Y_)
    add(type="card", t0=T.w(4, 3), t1=T.l1(4) + 0.1, text="قطعة حديد فيها ثقب", x=0.5, y=0.13, size=90, bg=W_)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="إطار الرفع", anchor="spr", dy=-70, size=100, bg=Y_)
    add(type="card", t0=T.w(6, 6), t1=T.l1(6) + 0.1, text="ربع دورة", x=0.5, y=0.13, size=115, bg=R)
    add(type="card", t0=T.w(7, 1), t1=T.l1(7) + 0.1, text="بإحكام", x=0.5, y=0.13, size=115, bg=G_)
    add(type="card", t0=T.w(8, 5), t1=T.l1(8) + 0.1, text="الأقفال الدوارة", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(9, 2), t1=T.l1(9) + 0.1, text="كالبناء الواحد", x=0.5, y=0.13, size=100, bg=Y_)
    add(type="card", t0=T.w(10, 3), t1=T.l1(10) + 0.1, text="الحاسوب", x=0.5, y=0.13, size=115, bg=B)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="أولا", anchor="go", dy=-60, size=115, bg=Y_)
    add(type="card", t0=T.w(12, 5), t1=T.l1(12) + 0.1, text="أرخص بكثير", x=0.5, y=0.13, size=110, bg=G_)
    add(type="card", t0=T.l0(13), t1=T.w(13, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(13, 4), t1=T.l1(13) + 0.6, text="غدا: وزن الطوبة", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -8), ("rumble", T.l0(1), -12), ("pop", T.w(1, 2)), ("pop", T.w(3, 2)),
            ("clang", T.w(4, 3), -8), ("whoosh", T.w(5, 3), -8), ("clang", T.w(6, 6), -6), ("riser", T.w(7, 3), -10),
            ("clang", T.w(8, 5), -6), ("ding", T.w(9, 2)), ("pop", T.w(10, 3)), ("whoosh", T.w(11, 1), -8),
            ("ding", T.w(12, 5)), ("ding", T.l0(13)), ("whoosh", T.w(13, 4), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: a cut before the quarter turn of the locks; lift when the ship sails."""
    return [("cut", T.w(6, 6) - 0.5, T.w(6, 6)), ("lift", T.l0(12), T.l1(12))]
