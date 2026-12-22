"""FS-H066 «كيف تعرف الإشارة أن سيارتك تنتظر» — the inductive loop detector (Apr 28).

Fact check (Dec 21 2026): many actuated traffic signals detect waiting vehicles with an inductive loop: a few
turns of insulated wire laid in saw-cut slots in the road surface (the sealed square or rectangular cuts you can
see in the asphalt), fed with an alternating current by a detector unit in the roadside cabinet. The loop is
part of a tuned circuit; a large metal object over it (a car's body and chassis) changes the loop's inductance
and so the oscillation frequency, which the detector reads as "vehicle present". Small, low-metal vehicles such as
bicycles can fail to trigger a loop that is not tuned for them (FHWA Traffic Detector Handbook, ch. 2;
Wikipedia "Induction loop"; NSW Government "Bicycle detection at traffic lights"; NACTO "Signal detection and
actuation").

Street along +y; stop line at y = 0; the loop sits just behind the stop line. 1 unit = 1 m.
"""
import math

try:
    import kit3d as K
except ImportError:      # post.py imports this file outside Blender
    K = None

HIGHLIGHT = ["الأخضر", "تنتظر", "عجلاتك", "النحاس", "الكهرباء", "المغناطيس", "يتغير", "معدنها", "حديد", "تردد",
             "التغير", "ينتظر", "شقوق", "المربعة", "الدراجة", "قليل", "الكؤوس"]

STREET = {"bg": "sky", "clouds": True, "sun": (0.5, -0.6, 0.6)}
XRAY = {"bg": "grad:12243c:5fa8d8", "clouds": False, "vignette": 0.35}
DARK = {"bg": "grad:0e1430:28306a", "clouds": False, "vignette": 0.4}
CAB = {"bg": "grad:244a3a:9fe0b8", "clouds": False, "vignette": 0.3}
TABLE = {"bg": "grad:ff8f6a:ffe6c4", "clouds": False, "vignette": 0.25}

LX, LY = 1.8, 2.0          # loop half-size: 3.6 m wide (lane), 4 m long
LYC = -2.6                 # loop centre y (behind the stop line)
NB = 14                    # current beads


def road(S, cut=False):
    """road surface; with cut=True the asphalt is shown as a thin slab lifted away over the loop."""
    K.box("base", (0, 0, -0.45), (60, 80, 0.8), "stone_d")
    if cut:
        K.box("asph_l", (-5.0, 0, -0.03), (6.4, 80, 0.06), "asphalt")
        K.box("asph_r", (5.0, 0, -0.03), (6.4, 80, 0.06), "asphalt")
        K.box("asph_f", (0, 20.6, -0.03), (3.6, 38.8, 0.06), "asphalt")
        K.box("asph_b", (0, -23.2, -0.03), (3.6, 33.6, 0.06), "asphalt")
    else:
        K.box("asph", (0, 0, -0.03), (60, 80, 0.06), "asphalt")
    K.box("stopline", (0, 0.3, 0.01), (3.6, 0.4, 0.02), "white")
    for k in range(8):
        K.box("dash%d" % k, (-1.9, -30 + 7 * k, 0.01), (0.15, 3.0, 0.02), "white")
    K.box("kerb", (3.9, 0, 0.1), (0.3, 80, 0.2), "concrete")
    K.box("pave", (6.0, 0, 0.08), (4.0, 80, 0.16), "stone")


def signal(S, x=3.4, y=1.2):
    K.cyl("pole", (x, y, 2.6), 0.13, 5.2, "dark", verts=10)
    K.box("head", (x, y, 5.6), (0.7, 0.55, 2.0), "dark")
    S.lamps = [K.sphere("lamp%d" % k, (x, y - 0.3, 6.25 - 0.65 * k), 0.22, "grey") for k in range(3)]
    S.anchors.update(light=(x, y, 7.0))


def set_light(S, c):
    for k, (lm, col) in enumerate(zip(S.lamps, ("red", "yellow", "green"))):
        lm.active_material = K.mat(col if col == c else "grey")


def car(S, y=-12.0, col="blue"):
    g = K.empty("car", (0.0, y, 0))
    K.box("car_b", (0, 0, 0.6), (1.8, 4.0, 0.8), col, parent=g, bevel=0.15)
    K.box("car_t", (0, -0.2, 1.25), (1.6, 2.0, 0.6), "glass", parent=g, bevel=0.1)
    for sx in (-1, 1):
        for sy in (-1, 1):
            K.cyl("wh%d%d" % (sx > 0, sy > 0), (0.95 * sx, 1.25 * sy, 0.35), 0.35, 0.25, "ink", parent=g,
                  rot=(0, math.pi / 2, 0), verts=14)
    S.car = g
    return g


def loop(S, z=0.03):
    """the buried copper loop (a rectangle of wire) and the cable to the roadside cabinet."""
    parts = []
    c = [(-LX, LYC - LY), (LX, LYC - LY), (LX, LYC + LY), (-LX, LYC + LY)]
    for k in range(4):
        (x0, y0), (x1, y1) = c[k], c[(k + 1) % 4]
        parts.append(K.cyl_between("lw%d" % k, (x0, y0, z), (x1, y1, z), 0.07, "orange", verts=8))
    K.join(parts, "loopwire")
    K.cyl_between("feed", (LX, LYC - LY, z), (5.6, LYC - LY, z), 0.06, "orange", verts=8)
    K.box("cab", (5.8, LYC - LY - 0.6, 0.9), (1.0, 0.8, 1.6), "grey", bevel=0.05)
    S.anchors.update(loop=(0, LYC, 0.8), cab=(5.8, LYC - LY - 0.6, 2.3))
    S.beads = [K.sphere("bd%d" % k, (0, 0, z), 0.11, "yellow", seg=8, rings=6) for k in range(NB)]


def loop_point(s):
    """point at arc length fraction s (0..1) around the loop rectangle."""
    per = 4 * (LX + LY)
    d = (s % 1.0) * per
    for (x0, y0), (x1, y1) in zip([(-LX, -LY), (LX, -LY), (LX, LY), (-LX, LY)],
                                  [(LX, -LY), (LX, LY), (-LX, LY), (-LX, -LY)]):
        L_ = math.hypot(x1 - x0, y1 - y0)
        if d <= L_:
            f = d / L_
            return x0 + (x1 - x0) * f, LYC + y0 + (y1 - y0) * f
        d -= L_
    return -LX, LYC - LY


def move_beads(S, t, speed, z=0.03):
    for k, b in enumerate(S.beads):
        x, y = loop_point(k / NB + speed * t)
        b.location = (x, y, z)


def field(S):
    """field loops: rings around the long sides of the loop, closing over the road."""
    S.rings = []
    for k in range(5):
        y = LYC - LY + 0.8 + (2 * LY - 1.6) * k / 4
        for sx in (-1, 1):
            S.rings.append(K.torus("fr%d%d" % (k, sx > 0), (sx * LX, y, 0.03), 1.0, 0.035, "n2",
                                   rot=(0, 0, 0), seg=40, rseg=5))
            S.rings[-1].rotation_euler = (math.pi / 2, 0, math.pi / 2)


def set_field(S, s):
    for r in S.rings:
        r.scale = (s, s, s)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- a car stops at red; soon the light turns green ----------------
    def b0(S):
        road(S)
        signal(S)
        car(S)
        S.anchors.update(carp=(0, -3, 2.4))

    def a0(S, u, lt, t):
        S.car.location.y = -16.0 + 13.0 * K.ease_out(K.seg(t, 0.0, T.w(0, 2)))
        set_light(S, "green" if t >= T.w(0, 5) else "red")
        K.cam_look((-2.5, -15.0, 3.0), (1.0, 0.0, 2.2), 26)
    add(0.0, b0, a0, "stop", STREET)

    def a1(S, u, lt, t):
        S.car.location.y = -3.0
        set_light(S, "red")
        K.cam_look((6.0 - 2 * u, -10.0, 2.0), (2.0, -1.0, 3.0), 26)
    add(T.l0(1), b0, a1, "ask", DARK)

    # ---------------- under your wheels: a copper loop in the road ----------------
    def b2(S):
        road(S, cut=True)
        signal(S)
        loop(S)
        car(S, y=LYC + 0.4)
        S.car_parts = [S.car] + list(S.car.children_recursive)

    def a2(S, u, lt, t):
        lift = K.ease(K.seg(t, T.l0(2), T.w(2, 2)))
        S.car.location.z = 3.5 * lift
        move_beads(S, t, 0.0)
        for b in S.beads:
            K.hide(b, True)
        K.cam_look((-6.0 + 2 * u, -12.0, 5.5), (0.5, LYC, 0.0), 26)
    add(T.l0(2), b2, a2, "under", XRAY)

    # ---------------- current flows round the loop; a magnetic field forms above it ----------------
    def b3(S):
        road(S, cut=True)
        signal(S)
        loop(S)
        field(S)

    def a3(S, u, lt, t):
        move_beads(S, t, 0.35)
        on = K.ease(K.seg(t, T.l0(5), T.w(5, 3)))
        set_field(S, max(0.01, on))
        for r in S.rings:
            K.hide(r, on < 0.02)
        K.cam_look((-6.5 + 1.5 * u, -11.0, 4.2), (0.3, LYC, 0.2), 26)
    add(T.l0(4), b3, a3, "field", XRAY)

    # ---------------- the car rolls on top: its metal changes the field ----------------
    def b4(S):
        b3(S)
        car(S, y=-14.0)

    def a4(S, u, lt, t):
        p = K.ease(K.seg(t, T.l0(6), T.w(6, 3)))
        S.car.location.y = -14.0 + (14.0 + LYC + 0.4) * p
        over = K.ease(K.seg(t, T.w(6, 3), T.w(6, 4) + 0.3))
        set_field(S, 1.0 - 0.35 * over + 0.05 * math.sin(t * 10) * over)
        move_beads(S, t, 0.35 + 0.35 * over)
        K.cam_look((-7.0, -12.0 + 1.5 * u, 4.0), (0.3, LYC, 0.4), 26)
    add(T.l0(6), b4, a4, "car", XRAY)

    # ---------------- the detector in the cabinet watches the frequency ----------------
    def b5(S):
        K.box("floor", (0, 0, -0.05), (30, 30, 0.1), "conc_d")
        K.box("cab", (0, 1.0, 1.6), (3.0, 1.0, 3.2), "grey", bevel=0.06)
        K.box("scr", (0, 0.48, 2.2), (2.2, 0.04, 1.3), "dark")
        S.wave = [K.sphere("wv%d" % k, (0, 0.44, 2.2), 0.045, "lime", seg=6, rings=4) for k in range(140)]
        S.led = K.sphere("led", (0.9, 0.46, 1.1), 0.12, "grey")
        S.anchors.update(scr=(0, 0.4, 3.1))

    def a5(S, u, lt, t):
        f = 1.5 + 1.5 * K.ease(K.seg(t, T.l0(8), T.w(8, 4)))
        for k, w in enumerate(S.wave):
            x = -1.0 + 2.0 * k / 139
            w.location = (x, 0.44, 2.2 + 0.4 * math.sin(2 * math.pi * f * (x + 1) / 2 - 4 * t))
        S.led.active_material = K.mat("green" if t >= T.l0(9) else "grey")
        K.cam_look((0.4, -8.5, 2.6), (0, 0.5, 2.0), 30)
    add(T.l0(8), b5, a5, "detector", CAB)

    # ---------------- green: off you go ----------------
    def a6(S, u, lt, t):
        S.car.location.y = -3.0 + 22.0 * K.ease_in(K.seg(t, T.w(9, 5), T.l1(9) + 0.4))
        set_light(S, "green")
        K.cam_look((-2.5, -15.0, 3.0), (1.0, 0.0, 2.2), 26)
    add(T.w(9, 5), b0, a6, "go", STREET)

    # ---------------- the square saw cuts you can see in the road (top view) ----------------
    def b7(S):
        road(S)
        for lane in (0.0, -3.8):
            parts = []
            c = [(-LX + lane, LYC - LY), (LX + lane, LYC - LY), (LX + lane, LYC + LY), (-LX + lane, LYC + LY)]
            for k in range(4):
                (x0, y0), (x1, y1) = c[k], c[(k + 1) % 4]
                parts.append(K.box("cut%d%d" % (int(lane), k), ((x0 + x1) / 2, (y0 + y1) / 2, 0.012),
                                   (abs(x1 - x0) + 0.08, abs(y1 - y0) + 0.08, 0.02), "black"))
            K.join(parts, "cuts%d" % int(-lane))
        S.anchors.update(cuts=(0, LYC, 0.5))

    def a7(S, u, lt, t):
        K.cam_look((-1.9, LYC - 5.0, 15.0 - 2.0 * u), (-1.9, LYC, 0.0), 20)
    add(T.l0(10), b7, a7, "cuts", STREET)

    # ---------------- a small bicycle: little metal, the loop may not notice ----------------
    def b8(S):
        road(S, cut=True)
        signal(S)
        loop(S)
        field(S)
        g = K.empty("bike", (0.0, LYC, 0))
        for sy in (-1, 1):
            K.torus("bw%d" % (sy > 0), (0, 0.55 * sy, 0.35), 0.33, 0.04, "ink", parent=g, rot=(0, math.pi / 2, 0))
        K.cyl_between("bf", (0, -0.55, 0.35), (0, 0.55, 0.75), 0.03, "red", parent=g, verts=6)
        K.cyl_between("bs", (0, -0.2, 0.75), (0, 0.55, 0.75), 0.03, "red", parent=g, verts=6)
        S.rider = K.Bean("rider", (0.0, LYC - 0.1, 0.55), body="green", h=0.7, hat="helmet", rot=math.radians(180))

    def a8(S, u, lt, t):
        move_beads(S, t, 0.35)
        set_field(S, 1.0 + 0.02 * math.sin(t * 8))
        set_light(S, "red")
        S.rider.pose(t, brow=-0.6, look=(0.6, 0.4))
        K.cam_look((-6.0, LYC - 7.0, 3.5), (1.0, LYC + 1.0, 1.2), 26)
    add(T.l0(11), b8, a8, "bike", XRAY)

    # ---------------- teaser: six glasses in a row ----------------
    def b9(S):
        K.box("table", (0, 0, -0.1), (12, 6, 0.2), "wood")
        for k in range(6):
            x = -2.5 + 1.0 * k
            K.shell("gl%d" % k, 0.36, 0.42, 1.2, 0.04, "glass", loc=(x, 0, 0.0), a0=0.0, a1=math.pi, seg=16)
            K.torus("gr%d" % k, (x, 0, 1.2), 0.40, 0.03, "glass", seg=32, rseg=6)
            K.cyl("gb%d" % k, (x, 0, 0.03), 0.37, 0.06, "glass", verts=24)
            if k >= 3:      # glasses counted from the right: the first three (right) are full
                K.cyl("wt%d" % k, (x, 0, 0.54), 0.33, 1.0, "n2", verts=24)

    def a9(S, u, lt, t):
        K.cam_look((0.4 - 0.8 * u, -12.0, 3.4), (0, 0, 0.6), 28)
    add(T.w(13, 5), b9, a9, "teaser", TABLE)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=T.w(0, 5), t1=T.l1(0) + 0.1, text="اللون الأخضر", x=0.5, y=0.12, size=120, fill=G_)
    add(type="text", t0=T.l0(1), t1=T.l1(1) + 0.1, text="كيف عرفت الإشارة؟", x=0.5, y=0.12, size=105, fill=Y_)
    add(type="card", t0=T.w(2, 1), t1=T.l1(2) + 0.1, text="تحت عجلاتك", x=0.5, y=0.13, size=115, bg=Y_)
    add(type="card", t0=T.w(3, 3), t1=T.l1(3) + 0.1, text="حلقة سلك النحاس", anchor="loop", dy=-60, size=95,
        bg=(255, 170, 60))
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="الكهرباء", x=0.5, y=0.13, size=115, bg=Y_)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="حقل المغناطيس", x=0.5, y=0.13, size=105, bg=B)
    add(type="card", t0=T.w(6, 4), t1=T.l1(6) + 0.1, text="يتغير الحقل", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(7, 3), t1=T.l1(7) + 0.1, text="تردد التيار", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(8, 1), t1=T.l1(8) + 0.1, text="جهاز الإشارة", anchor="scr", dy=-40, size=105, bg=W_)
    add(type="card", t0=T.w(9, 5), t1=T.l1(9) + 0.1, text="الضوء الأخضر", x=0.5, y=0.13, size=110, bg=G_)
    add(type="card", t0=T.w(10, 4), t1=T.l1(10) + 0.1, text="شقوق الحلقات المربعة", x=0.5, y=0.13, size=88,
        bg=W_)
    add(type="card", t0=T.w(11, 1), t1=T.l1(11) + 0.1, text="الدراجة", x=0.5, y=0.13, size=115, bg=Y_)
    add(type="card", t0=T.w(12, 1), t1=T.l1(12) + 0.1, text="معدنها قليل", x=0.5, y=0.22, size=105, bg=R)
    add(type="card", t0=T.l0(13), t1=T.w(13, 5), text="تابعنا", x=0.5, y=0.14, size=115, bg=Y_)
    add(type="card", t0=T.w(13, 5), t1=T.l1(13) + 0.6, text="لغز الكؤوس", x=0.5, y=0.14, size=115, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -10), ("thud", T.w(0, 2), -10), ("ding", T.w(0, 5)), ("sting", T.l0(1)),
            ("whoosh", T.w(2, 1), -8), ("pop", T.w(3, 3)), ("fizz", T.l0(4), -8), ("riser", T.l0(5), -10),
            ("thud", T.w(6, 3), -10), ("pop", T.w(6, 4)), ("pop", T.w(7, 3)), ("tick", T.l0(8)), ("ding", T.l0(9)),
            ("whoosh", T.w(9, 5), -6), ("pop", T.w(10, 4)), ("groan", T.w(11, 5), -10), ("buzz", T.l0(12), -8),
            ("ding", T.l0(13)), ("whoosh", T.w(13, 5), -6)]


def music_cues(T):
    return [(0.0, "Blip_Stream.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled at the question; dead stop before «the secret is under your wheels»; lift on green."""
    return [("muffle", T.l0(1), T.l1(1)), ("cut", T.l0(2) - 0.5, T.l0(2)), ("lift", T.l0(9), T.l1(9))]
