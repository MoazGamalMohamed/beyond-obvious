"""FS-H023 «كيف يعمل السلم المتحرك» — the escalator.

The steps are links of one closed chain loop driven by a motor and sprocket under the upper landing: they ride up
on top and come back upside down underneath. Each step has front wheels on one track and rear wheels on a
second track. Where the two tracks run apart in height (the incline) the treads stand at different heights and
form stairs; at both landings the tracks come together, so the treads line up flat. A comb plate with teeth that
sit between the cleats of the tread meets the steps at each end, and the handrail is a rubber loop driven by the
same machine at the step speed.

Side view: x along the escalator (up toward +x), z up, camera on -y.
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["تختفي", "السلسلة", "محرك", "مقلوبة", "تستوي", "العجلات", "الأمامية", "الثانية", "ترتفع",
             "تتقارب", "المشط", "الحذاء", "الدرابزين", "يدك", "الخاطئة"]

SKY = {"bg": "grad:ffd9a8:b8e8ff", "clouds": False, "vignette": 0.2}
HALL = {"bg": "grad:f6e7ff:c9e6ff", "clouds": False, "vignette": 0.25}
SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}

TAN = math.tan(math.radians(30.0))
RISE = 3.0
HALF = RISE / TAN / 2.0          # half the incline run in x
LAND = 2.4                       # flat landing length
XA, XB = -HALF - LAND, HALF + LAND
BLEND = 0.55                     # curve radius-ish where the incline meets the landings
SP = 0.40                        # step pitch along the chain
W = 1.0                          # tread width (y)
C = 0.35                         # wheel axle depth below the tread top
R_TURN = 0.62                    # sprocket radius (top and bottom turn-arounds)
WR = 0.085                       # wheel radius
YF, YR = -(W / 2 + 0.30), -(W / 2 + 0.13)     # front wheels outside, rear wheels inside (two tracks)
SPEED = 0.42                     # chain speed in m/s


def ramp(u, b=BLEND):
    if u <= -b:
        return 0.0
    if u >= b:
        return u
    return (u + b) ** 2 / (4 * b)


def z_top(x):
    """height of the tread top whose front edge is at x (the step line)."""
    return TAN * (ramp(x + HALF) - ramp(x - HALF))


def loop_points(n=900):
    """closed path of the step origin (front top edge): up on top, round the top sprocket, back underneath."""
    pts = []
    for i in range(n + 1):
        x = XA + (XB - XA) * i / n
        pts.append((x, z_top(x), 0.0))                          # angle 0: tread up
    cz = RISE - R_TURN
    for i in range(1, 60):
        a = math.pi * i / 60
        pts.append((XB + R_TURN * math.sin(a), cz + R_TURN * math.cos(a), a))
    for i in range(n + 1):
        x = XB - (XB - XA) * i / n
        pts.append((x, z_top(x) - 2 * R_TURN, math.pi))         # upside down underneath
    cz = -R_TURN
    for i in range(1, 60):
        a = math.pi * i / 60
        pts.append((XA - R_TURN * math.sin(a), cz - R_TURN * math.cos(a), math.pi + a))
    acc = [0.0]
    for p, q in zip(pts, pts[1:]):
        acc.append(acc[-1] + math.hypot(q[0] - p[0], q[1] - p[1]))
    total = acc[-1] + math.hypot(pts[0][0] - pts[-1][0], pts[0][1] - pts[-1][1])
    return pts, acc, total


_LOOP = None


def loop():
    global _LOOP
    if _LOOP is None:
        _LOOP = loop_points()
    return _LOOP


def at_arc(s):
    pts, acc, total = loop()
    s %= total
    lo, hi = 0, len(acc) - 1
    if s >= acc[-1]:
        return pts[-1]
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if acc[mid] <= s:
            lo = mid
        else:
            hi = mid
    p, q = pts[lo], pts[hi]
    f = (s - acc[lo]) / max(acc[hi] - acc[lo], 1e-9)
    return (p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f, p[2] + (q[2] - p[2]) * f)


def top_arc(x):
    """arc length of the top run up to x (for placing a rider on a step)."""
    pts, acc, _ = loop()
    n = 900
    i = max(0, min(n, int(round((x - XA) / (XB - XA) * n))))
    return acc[i]


def make_step(name, col, cleats=False):
    g = K.empty(name)
    parts = [K.box(name + "_t", (-SP / 2, 0, -0.05), (SP - 0.025, W, 0.10), col, parent=g),
             K.box(name + "_r", (-0.02, 0, -0.17), (0.04, W, 0.24), col, parent=g),
             K.box(name + "_p", (-SP / 2 + 0.02, -W / 2 + 0.02, -C / 2 - 0.02), (SP - 0.06, 0.05, C), col, parent=g)]
    parts.append(K.cyl(name + "_ax", (0, (YF - W / 2) / 2, -C), 0.03, abs(YF + W / 2), "dark",
                       rot=(math.pi / 2, 0, 0), parent=g, verts=8))
    if cleats:
        for k in range(7):
            parts.append(K.box(name + "_c%d" % k, (-SP / 2, -0.42 + 0.14 * k, 0.012), (SP - 0.03, 0.05, 0.03), col,
                               parent=g))
    K.join(parts, name + "_body")
    K.cyl(name + "_wf", (0, YF, -C), WR, 0.07, "yellow", rot=(math.pi / 2, 0, 0), parent=g, verts=16)
    K.cyl(name + "_wr", (-SP + 0.06, YR, -C), WR, 0.07, "blue", rot=(math.pi / 2, 0, 0), parent=g, verts=16)
    return g


def place_step(g, s):
    x, z, a = at_arc(s)
    g.location = (x, 0, z)
    g.rotation_euler = (0, a, 0)


def escalator(S, steps=True, sides=True, tracks=False, sprockets=False, red=None):
    """steps on the chain loop; optional side panels (outside view), tracks and sprockets (cut-away view)."""
    _, _, total = loop()
    S.total = total
    S.steps = []
    if steps:
        n = int(total / SP)
        S.pitch = total / n
        for k in range(n):
            col = "red" if (red is not None and k == red) else ("grey" if k % 2 else "concrete")
            S.steps.append(make_step("st%d" % k, col))
    K.box("land_lo", (XA - 1.9, 0, -0.12), (3.0, 2.6, 0.24), "cream")
    K.box("land_hi", (XB + 1.9, 0, RISE - 0.12), (3.0, 2.6, 0.24), "cream")
    K.box("floor_lo", (XA - 2.0, 0, -1.9), (6.0, 6.0, 0.2), "stone")
    if sides:
        for sd in (-1, 1):
            pts = [(XA - 0.5, -0.55), (XA + 1.2, -0.55)]
            for i in range(41):
                x = XA + 1.2 + (XB - XA - 2.4) * i / 40
                pts.append((x, z_top(x) - 0.55))
            pts += [(XB + 0.5, RISE - 0.55), (XB + 0.5, RISE + 0.95), (XB - 1.2, RISE + 0.95)]
            for i in range(41):
                x = XB - 1.2 - (XB - XA - 2.4) * i / 40
                pts.append((x, z_top(x) + 0.95))
            pts += [(XA - 0.5, 0.95)]
            K.poly_prism("glass%d" % sd, pts, 0.06, "glass", loc=(0, sd * (W / 2 + 0.16), 0), rot=(math.pi / 2, 0, 0))
            under = [(XA - 0.6, -0.55), (XA - 0.6, -1.8)]
            for i in range(41):
                x = XA + 1.0 + (XB - XA - 2.0) * i / 40
                under.append((x, z_top(x) - 1.85))
            under += [(XB + 0.6, RISE - 1.8), (XB + 0.6, RISE - 0.55)]
            for i in range(41):
                x = XB - 1.2 - (XB - XA - 2.4) * i / 40
                under.append((x, z_top(x) - 0.55))
            K.poly_prism("truss%d" % sd, under, 0.12, "navy", loc=(0, sd * (W / 2 + 0.2), 0), rot=(math.pi / 2, 0, 0))
        S.rails = []
        for sd in (-1, 1):
            pr = []
            for i in range(61):
                x = XA - 0.3 + (XB - XA + 0.6) * i / 60
                pr.append((x, 0, z_top(x) + 1.0))
            for p, q in zip(pr, pr[1:]):
                S.rails.append(K.cyl_between("hr%d_%d" % (sd, len(S.rails)), (p[0], sd * (W / 2 + 0.16), p[2]),
                                             (q[0], sd * (W / 2 + 0.16), q[2]), 0.06, "black", verts=10))
        K.join(S.rails, "handrails")
    if tracks:
        track_lines(S)
    if sprockets:
        S.spro = []
        for nm, cx, cz in (("hi", XB, RISE - R_TURN - C), ("lo", XA, -R_TURN - C)):
            g = K.empty("spr_" + nm, (cx, YF - 0.12, cz))
            K.cyl("spr_" + nm + "_d", (0, 0, 0), R_TURN - 0.05, 0.08, "orange", rot=(math.pi / 2, 0, 0), parent=g,
                  verts=32)
            for k in range(12):
                a = 2 * math.pi * k / 12
                K.box("spr_%s_t%d" % (nm, k), (R_TURN * math.cos(a), 0, R_TURN * math.sin(a)), (0.12, 0.09, 0.12),
                      "orange", rot=(0, -a, 0), parent=g)
            K.sphere("spr_" + nm + "_hub", (0, -0.06, 0), 0.12, "dark", parent=g, seg=12, rings=8)
            S.spro.append(g)
    return S


def track_lines(S):
    """front-wheel track (yellow) and rear-wheel track (blue) along the top run."""
    fa, fb = [], []
    for i in range(81):
        x = XA - 0.2 + (XB - XA + 0.4) * i / 80
        fa.append((x, YF, z_top(x) - C - WR - 0.03))
        fb.append((x - SP + 0.06, YR, z_top(x) - C - WR - 0.03))
    a = [K.cyl_between("tra%d" % i, p, q, 0.035, "yellow", verts=8) for i, (p, q) in enumerate(zip(fa, fa[1:]))]
    b = [K.cyl_between("trb%d" % i, p, q, 0.035, "blue", verts=8) for i, (p, q) in enumerate(zip(fb, fb[1:]))]
    S.track_a = K.join(a, "track_a")
    S.track_b = K.join(b, "track_b")


def move(S, t, v=SPEED):
    for k, g in enumerate(S.steps):
        place_step(g, v * t + k * S.pitch)
    for g in (S.spro or []):
        g.rotation_euler = (0, v * t / R_TURN, 0)


def rider_on(S, t, k, v=SPEED):
    """origin of step k on the top run at time t (x, z) or None when it is not on top."""
    x, z, a = at_arc(v * t + k * S.pitch)
    return (x, z) if a < 0.01 else None


def fruit_crate(name, loc, kind, s=1.0):
    """wooden crate with apples / oranges / both (teaser of FS-Q023)."""
    g = K.empty(name, loc, scale=s)
    walls = [K.box(name + "_b", (0, 0, 0.08), (1.6, 1.1, 0.16), "wood", parent=g)]
    for sx, sy, w, d in ((-0.76, 0, 0.08, 1.1), (0.76, 0, 0.08, 1.1), (0, -0.51, 1.6, 0.08), (0, 0.51, 1.6, 0.08)):
        walls.append(K.box(name + "_w%d" % len(walls), (sx, sy, 0.45), (w, d, 0.74), "wood", parent=g))
    K.join(walls, name + "_crate")
    k = 0
    for ix in range(4):
        for iy in range(3):
            if kind == "mix":
                m = "red" if (ix + iy) % 2 else "orange"
            else:
                m = "red" if kind == "apple" else "orange"
            K.sphere("%s_f%d" % (name, k), (-0.54 + 0.36 * ix, -0.3 + 0.3 * iy, 0.86 + 0.03 * ((ix * 7 + iy) % 3)),
                     0.17, m, parent=g, seg=14, rings=10)
            k += 1
    return g


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: the moving staircase, a rider going up ----------------
    def b0(S):
        escalator(S)
        S.kid = K.Bean("kid", (0, 0, 0), body="orange", h=0.8, rot=math.radians(-90))
        S.anchors.update(steps=(XA + 1.0, 0, 0.6), top=(XB - 0.6, 0, RISE + 0.6))

    def a0(S, u, lt, t):
        move(S, t)
        x, z = rider_on(S, t, 6) or (0, 0)
        S.kid.root.location = (x - SP / 2, 0, z)
        S.kid.pose(t, arms=(0.5, 0.2))
        K.cam_orbit((-0.3 + 0.4 * u, 0, 1.3), 15.0 - 1.5 * u, -48 + 8 * u, 14, 28)
    add(0.0, b0, a0, "hook", HALL)

    # ---------------- cut-away: one chain loop, motor and sprocket at the top ----------------
    def b1(S):
        escalator(S, sides=False, sprockets=True, red=0)
        K.box("motor", (XB + 1.25, YF - 0.2, RISE - 1.0), (1.1, 0.7, 0.8), "red", bevel=0.05)
        K.cyl("motor_cap", (XB + 0.65, YF - 0.2, RISE - 1.0), 0.32, 0.12, "dark", rot=(0, math.pi / 2, 0))
        K.cyl_between("belt", (XB + 0.6, YF - 0.2, RISE - 1.0), (XB, YF - 0.15, RISE - R_TURN - C), 0.05, "ink")
        S.mark = K.sphere("mark", (0, 0, 0), 0.38, "pink", seg=16, rings=10)
        S.anchors.update(chain=(0.0, 0, 1.7), motor=(XB + 1.25, 0, RISE - 0.4))

    def a1(S, u, lt, t):
        move(S, t)
        t4 = T.l0(4)
        if t >= t4:
            f = K.seg(t, t4, T.l1(4))
            x, z, a = at_arc(S.total * (0.12 + 0.95 * f))
            S.mark.location = (x, YF - 0.3, z - C)
        K.hide(S.mark, t < t4)
        if t < T.l0(3):
            K.cam_orbit((0.0, 0, 0.9), 21.0, -44 + 6 * u, 12, 28)
        elif t < t4:
            f = K.ease(K.seg(t, T.l0(3), T.l0(3) + 1.2))
            K.cam_path(f, dict(target=(0.0, 0, 0.9), dist=21.0, yaw=-40, pitch=12, lens=28),
                       dict(target=(XB + 0.4, 0, RISE - 0.8), dist=10.5, yaw=-22, pitch=8, lens=28))
        else:
            f = K.ease(K.seg(t, t4, t4 + 1.0))
            K.cam_path(f, dict(target=(XB + 0.4, 0, RISE - 0.8), dist=10.5, yaw=-22, pitch=8, lens=28),
                       dict(target=(0.0, 0, 0.7), dist=21.0, yaw=-40, pitch=10, lens=28))
    add(T.l0(2), b1, a1, "loop", SOFT)

    # ---------------- the question: flat at the landing ----------------
    def b2(S):
        escalator(S, sides=False)
        S.anchors.update(flat=(XB - 1.2, 0, RISE + 0.3))

    def a2(S, u, lt, t):
        move(S, t, v=0.3)
        for g in S.steps:
            K.hide(g, abs(g.rotation_euler.y) > 0.01)
        K.cam_orbit((XB - 1.6, 0, RISE - 0.5), 8.0, -30 + 10 * u, 22, 28)
    add(T.l0(5), b2, a2, "flat", SOFT)

    # ---------------- the two tracks ----------------
    def b3(S):
        escalator(S, sides=False, tracks=True)
        S.anchors.update(front=(HALF - 0.4, 0, z_top(HALF - 0.4) + 0.3), rear=(-0.6, 0, z_top(-0.6) + 0.3),
                         mid=(0.0, 0, 0.9), end=(XB - 1.0, 0, RISE + 0.3))
        S.bracket = PR.arrow3d("gap", (0.4, YF - 0.3, z_top(0.4) - C - 0.75), (0.4, YF - 0.3, z_top(0.4) - C + 0.1),
                               "pink", r=0.04, head=0.16)

    def a3(S, u, lt, t):
        move(S, t, v=0.25)
        for g in S.steps:
            K.hide(g, abs(g.rotation_euler.y) > 0.01)
        for g in S.steps:
            pass
        w7, w8 = T.l0(7), T.l0(8)
        S.track_a.scale = (1, 1, 1)
        hi_a = w7 <= t < w8
        hi_b = w8 <= t < T.l0(9)
        S.track_a.hide_render = hi_b
        S.track_b.hide_render = hi_a
        K.hide(S.bracket, not (T.w(9, 1) <= t < T.l0(10)))
        if t < T.l0(9):
            K.cam_orbit((0.2, 0, 0.9), 6.8, -10 + 6 * u, 4, 28)
        elif t < T.l0(10):
            K.cam_orbit((0.4, 0, 1.0), 6.2, -8, 4, 28)
        else:
            f = K.ease(K.seg(t, T.l0(10), T.l0(10) + 1.2))
            K.cam_path(f, dict(target=(0.4, 0, 1.0), dist=6.2, yaw=-8, pitch=4, lens=28),
                       dict(target=(XB - 1.6, 0, RISE - 0.6), dist=6.8, yaw=-10, pitch=6, lens=28))
    add(T.l0(6), b3, a3, "tracks", SOFT)

    # ---------------- comb plate at the exit ----------------
    def b4(S):
        S.cst = [make_step("cs%d" % k, "grey" if k % 2 else "concrete", cleats=True) for k in range(6)]
        K.box("plate", (1.2, 0, -0.04), (1.6, W + 0.4, 0.08), "dark")
        teeth = [K.box("comb", (0.38, 0, -0.03), (0.12, W, 0.07), "yellow")]
        for k in range(7):
            teeth.append(K.box("tooth%d" % k, (0.24, -0.42 + 0.14 * k + 0.07, -0.005), (0.28, 0.06, 0.03), "yellow"))
        K.join(teeth, "comb_plate")
        S.shoe = K.empty("shoe", (0, 0, 0), scale=1.4)
        sh = [K.box("sole", (0, 0, 0.04), (0.42, 0.17, 0.07), "white", parent=S.shoe, bevel=0.02),
              K.sphere("upper", (-0.04, 0, 0.13), 0.13, "blue", parent=S.shoe, scale=(1.6, 0.65, 0.7), seg=16, rings=10)]
        K.join(sh, "shoe_body")
        S.anchors.update(comb=(0.3, 0, 0.3), shoe=(0.6, 0, 0.6))

    def a4(S, u, lt, t):
        for k, g in enumerate(S.cst):
            x = 0.30 - ((0.30 * t + k * SP) % (6 * SP))
            g.location = (x, 0, -0.02 * K.clamp(-x * 3))
        S.shoe.location = (-0.75 + 1.3 * K.ease(K.seg(t, T.l0(12) - 0.3, T.l1(12))), -0.12, 0.03)
        K.cam_orbit((0.15, 0, 0.0), 3.0, -20 + 8 * u, 50, 28)
    add(T.l0(11), b4, a4, "comb", SOFT)

    # ---------------- handrail: same speed as the steps ----------------
    def b5(S):
        escalator(S)
        S.kid = K.Bean("rider", (0, 0, 0), body="teal", h=0.8)
        S.marks = []
        for k in range(16):
            S.marks.append(K.box("hm%d" % k, (0, 0, 0), (0.16, 0.14, 0.14), "yellow"))
        S.anchors.update(rail=(0.0, 0, 1.8))

    def a5(S, u, lt, t):
        move(S, t)
        x, z = rider_on(S, t + 4.0, 20) or (0, 0)
        S.kid.root.location = (x - SP / 2, 0.08, z)
        S.kid.pose(t, arms=(0.25, 1.05))
        for k, m in enumerate(S.marks):
            xs = XA + ((SPEED * t + k * 0.9) % (XB - XA))
            m.location = (xs, -(W / 2 + 0.16), z_top(xs) + 1.0)
        K.cam_orbit((x - 0.3, 0, z + 0.6), 8.0, -30, 18, 28)
    add(T.l0(13), b5, a5, "rail", HALL)

    # ---------------- teaser: three fruit crates with wrong names ----------------
    def bt(S):
        S.cr = [fruit_crate("cr%d" % k, (-2.0 + 2.0 * k, 0, 0), kind) for k, kind in enumerate(("apple", "orange",
                                                                                                  "mix"))]
        K.box("table", (0, 0, -0.15), (7.0, 2.4, 0.3), "wood_d")
        S.anchors.update(crates=(0, 0, 1.6))

    def at(S, u, lt, t):
        for k, g in enumerate(S.cr):
            g.location.z = 0.04 * math.sin(4 * t + k)
        K.cam_orbit((0, 0, 0.5), 12.0, -10 + 10 * u, 18, 28)
    add(T.w(15, 4), bt, at, "teaser", SKY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="أين تذهب الدرجات؟", x=0.5, y=0.12, size=105, fill=Y_)
    add(type="card", t0=T.w(2, 2), t1=T.l1(2) + 0.1, text="تدور مع السلسلة", anchor="chain", dy=-80, size=95, bg=W_)
    add(type="card", t0=T.w(3, 1), t1=T.l1(3) + 0.1, text="المحرك", anchor="motor", dy=-60, size=100, bg=R)
    add(type="card", t0=T.w(4, 4), t1=T.l1(4) + 0.1, text="تعود مقلوبة", x=0.5, y=0.13, size=105, bg=Y_)
    add(type="card", t0=T.w(5, 2), t1=T.l1(6) + 0.1, text="كيف تستوي؟", anchor="flat", dy=-80, size=100, bg=W_)
    add(type="card", t0=T.w(7, 1), t1=T.l1(7) + 0.1, text="العجلات الأمامية", x=0.5, y=0.13, size=95, bg=Y_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="العجلات الخلفية", x=0.5, y=0.13, size=95, bg=B)
    add(type="card", t0=T.w(9, 2), t1=T.l1(9) + 0.1, text="ترتفع إحدى السكتين", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(10, 2), t1=T.l1(10) + 0.1, text="تتقارب السكتان", x=0.5, y=0.13, size=100, bg=G_)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="صفيحة المشط", anchor="comb", dy=-90, size=95, bg=Y_)
    add(type="card", t0=T.w(13, 1), t1=T.l1(13) + 0.1, text="بسرعة الدرجات", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.l0(15), t1=T.w(15, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(15, 4), t1=T.l1(15) + 0.6, text="غدا: الصناديق والأسماء الخاطئة", x=0.5, y=0.14,
        size=82, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -8), ("pop", T.l0(1)), ("clang", T.w(2, 2), -8), ("rumble", T.w(3, 1), -10),
            ("whoosh", T.w(4, 4), -8), ("pop", T.w(5, 2)), ("ding", T.l0(6)), ("pop", T.w(7, 1)), ("pop", T.w(8, 2)),
            ("riser", T.w(9, 2), -10), ("ding", T.w(10, 2)), ("clang", T.w(11, 3), -8), ("pop", T.l0(12)),
            ("pop", T.w(13, 1)), ("ding", T.l0(14)), ("ding", T.l0(15)), ("whoosh", T.w(15, 4), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: a cut before the answer (the wheels), a lift when the tracks come together."""
    return [("cut", T.l0(6) - 0.5, T.l0(6)), ("lift", T.l0(10), T.l1(10))]
