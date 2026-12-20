"""FS-H039 «كيف تصعد العربات المعلقة الجبال» — a detachable gondola: one steel haul rope runs in a loop round two
big bullwheels (one at the bottom station, one at the top); a motor in a station turns one of them, so one side of
the loop goes up and the other comes down. Each cabin holds the rope with a steel grip; in the station the grip
opens, the cabin leaves the rope and rolls at walking pace so people board safely, while the rope never stops;
then the grip closes and the cabin leaves. A hanging counterweight keeps the rope taut; towers carry it over the
valleys.
"""
import math

try:
    import kit3d as K
    import fbk as F
    import props as P
except ImportError:      # post.py imports this file outside Blender
    K = F = P = None

HIGHLIGHT = ["الحديد", "يسحبها", "عجلتين", "قمته", "محرك", "فيصعد", "بملقط", "ينفتح", "ببطء", "توقف", "ينغلق",
             "ثقل", "الأبراج", "خزانه"]

SKY = {"bg": "grad:7fd3ff:fff4d6", "clouds": True, "sun": (0.5, -0.6, 0.7)}
SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
WARM = {"bg": "grad:fff0c8:ffd0e0", "clouds": False, "vignette": 0.25}

# ---------------- the line on the mountain ----------------
X0, X1, Z0, Z1 = -16.0, 16.0, -3.0, 10.0
TERRAIN = [(-60, -7), (-16, -7), (-10, -4), (-6, -2.5), (-3, -6), (1, -9), (4, -5), (9, 3), (13, 6), (16, 8),
           (60, 8)]


def zr(x):
    return Z0 + (Z1 - Z0) * (x - X0) / (X1 - X0)


def terrain_z(x):
    for (xa, za), (xb, zb) in zip(TERRAIN[:-1], TERRAIN[1:]):
        if xa <= x <= xb:
            return za + (zb - za) * (x - xa) / (xb - xa)
    return TERRAIN[-1][1]


def mountain(S, n_cab=4):
    pts = TERRAIN + [(60, -14), (-60, -14)]
    K.poly_prism("mtn", pts, 30.0, "grass")
    for x in (-6.0, 0.0, 8.0):
        F.pylon("py%d" % int(x), (x, 0, terrain_z(x)), zr(x) - terrain_z(x) - 0.5)
    for sd in (-1, 1):
        K.cyl_between("rope%d" % sd, (X0, sd * 2.0, Z0), (X1, sd * 2.0, Z1), 0.07, "ink")
    for nm, x, z in (("st0", X0 - 1.5, -4.7), ("st1", X1 + 1.5, 10.3)):
        K.box(nm, (x, 0, z), (5.0, 6.5, 4.6), "concrete", bevel=0.1)
        K.box(nm + "_roof", (x, 0, z + 2.5), (5.6, 7.2, 0.4), "red")
    S.cabs = []
    for sd in (-1, 1):
        for k in range(n_cab):
            c, _ = F.cabin("cab%d_%d" % (sd, k), (0, sd * 2.0, 0), m=("red", "yellow")[k % 2], s=0.6)
            S.cabs.append((c, sd, k / n_cab))


def move_cabs(S, t, speed=0.03, off=0.0):
    for c, sd, ph in S.cabs:
        p = (ph + off + speed * t) % 1.0
        if sd > 0:
            p = 1.0 - p           # this side comes down
        x = X0 + 1.5 + (X1 - X0 - 3.0) * p
        c.location = (x, sd * 2.0, zr(x))


# ---------------- the loop seen from above (along y: bottom wheel at -Y, top wheel at +Y) ----------------
YW, RW = 7.0, 2.0
LOOP = 4 * YW + 2 * math.pi * RW


def loop_pt(s):
    s %= LOOP
    a = 2 * YW
    if s < a:                                   # up side (x = -R), going +y
        return (-RW, -YW + s, 0.0)
    s -= a
    if s < math.pi * RW:                        # round the top wheel
        th = math.pi - s / RW
        return (RW * math.cos(th), YW + RW * math.sin(th), 0.0)
    s -= math.pi * RW
    if s < a:                                   # down side (x = +R), going -y
        return (RW, YW - s, 0.0)
    s -= a
    th = -s / RW                                # round the bottom wheel
    return (RW * math.cos(th), -YW + RW * math.sin(th), 0.0)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: cabins on a steel rope up the mountain; who pulls them? ----------------
    def a0(S, u, lt, t):
        move_cabs(S, t, off=0.12)
        c = S.cabs[1][0]
        z = K.ease(K.seg(t, T.l0(1) - 0.2, T.l0(1) + 1.4))
        p = c.location
        K.cam_path(z, dict(target=(p.x, p.y, p.z - 1.6), dist=11.0, yaw=-28, pitch=6),
                   dict(target=(0.0, 0, 1.0), dist=64.0, yaw=-14, pitch=8))
    add(0.0, mountain, a0, "hook", SKY)

    # ---------------- the loop round two wheels; the motor; one side up, one side down ----------------
    def b2(S):
        S.wheels = [F.bullwheel("bw%d" % k, (0, sd * YW, 0), R=RW) for k, sd in enumerate((-1, 1))]
        N = 90
        S.rope = F.rope_obj("lp", N, r=0.08, m="ink")
        F.place_rope(S.rope, [loop_pt(LOOP * k / N) for k in range(N + 1)])
        S.marks = [K.box("mk%d" % k, (0, 0, 0), (0.3, 0.3, 0.2), "yellow") for k in range(18)]
        S.cabs = []
        for k in range(6):
            c, _ = F.cabin("lc%d" % k, (0, 0, 0), m=("red", "yellow")[k % 2], s=0.38)
            S.cabs.append(c)
        S.motor = K.empty("motor", (0, YW, 0))
        K.box("mbody", (0, 2.6, -0.2), (1.4, 1.6, 1.2), "red", parent=S.motor, bevel=0.08)
        K.cyl_between("mshaft", (0, 0, 0), (0, 2.0, 0), 0.14, "dark", parent=S.motor)
        S.arrows = [P.arrow3d("aup", (-3.6, -4.0, 0.3), (-3.6, 4.0, 0.3), "green", r=0.18, head=0.8),
                    P.arrow3d("adn", (3.6, 4.0, 0.3), (3.6, -4.0, 0.3), "red", r=0.18, head=0.8)]
        S.anchors.update(top=(0, YW + 2.5, 0.5), bottom=(0, -YW - 2.5, 0.5), motor=(0, YW + 2.6, 1.0),
                         up=(-3.6, 0, 1.0), down=(3.6, 0, 1.0))

    def a2(S, u, lt, t):
        run = t >= T.w(4, 2)
        sp = 2.2 if run else 0.0
        s0 = sp * max(0.0, t - T.w(4, 2))
        for k, o in enumerate(S.marks):
            o.location = loop_pt(s0 + LOOP * k / len(S.marks))
        for k, c in enumerate(S.cabs):
            c.location = loop_pt(s0 + LOOP * (k + 0.5) / len(S.cabs) + 0.2)
        for w in S.wheels:
            w.rotation_euler.z = -s0 / RW
        K.hide(S.motor, t < T.l0(4))
        for k, ar in enumerate(S.arrows):
            e = K.back_out(K.seg(t, T.w(5, 0) if k == 0 else T.w(5, 3), (T.w(5, 0) if k == 0 else T.w(5, 3)) + 0.4))
            ar.scale = (max(e, 0.01),) * 3
            K.hide(ar, e < 0.02)
        K.cam_orbit((0, 0.4, -0.8), 30.0 - 1.5 * u, -4 + 4 * u, 62, 28)
    add(T.l0(2), b2, a2, "loop", SOFT)

    # ---------------- the grip; in the station it opens; walking pace; the rope never stops ----------------
    V, VS = 4.0, 0.5

    def speed(t):
        to, tc = T.w(7, 2) + 0.2, T.w(10, 1) + 0.2
        if t < to:
            return V
        if t < tc:
            return V + (VS - V) * K.ease(K.clamp((t - to) / 1.2))
        return VS + (V - VS) * K.ease(K.clamp((t - tc) / 1.2))

    def cab_x(t):
        t0, x, dt = T.l0(6), -8.0, 0.02
        tt = t0
        while tt < t:
            x += speed(tt) * dt
            tt += dt
        return x

    def b6(S):
        K.cyl("hrope", (40, 0, 0), 0.09, 140.0, "ink", rot=(0, math.pi / 2, 0), verts=10)
        S.marks = [K.box("hm%d" % k, (0, 0, 0), (0.3, 0.22, 0.22), "yellow") for k in range(16)]
        S.cab, S.jaw = F.cabin("gc", (0, 0, 0), m="red")
        S.door = K.box("gdoor", (0.2, -0.78, -3.15), (0.75, 0.05, 1.5), "white", parent=S.cab)
        xs = cab_x(T.w(7, 2) + 0.2) - 2.0
        S.xs = xs
        K.box("rail", (xs + 30, 0, 0.75), (60, 0.35, 0.22), "steel_d")
        for k in range(30):
            K.cyl("tyre%d" % k, (xs + 1.0 + 2.0 * k, 0, 0.98), 0.22, 0.2, "ink", rot=(math.pi / 2, 0, 0), verts=12)
        K.box("platform", (xs + 30, 0, -4.6), (60, 6.0, 0.6), "concrete")
        K.box("stwall", (xs + 30, 3.2, -1.6), (60, 0.3, 6.6), "cream")
        K.box("stedge", (xs + 0.15, 0, -4.6), (0.3, 6.2, 0.7), "yellow")
        S.anchors.update(grip=(0, 0, 0.8), cab=(0, 0, -3.0))

    def a6(S, u, lt, t):
        x = cab_x(t)
        to, tc = T.w(7, 2), T.w(10, 1)
        op = K.ease(K.seg(t, to, to + 0.4)) * (1 - K.ease(K.seg(t, tc, tc + 0.4)))
        S.cab.location = (x, 0, 0.35 * op)
        S.jaw.rotation_euler.x = -1.1 * op
        pulse = 1.0 + 0.25 * max(0.0, math.sin(10 * (t - T.w(6, 3)))) * (T.w(6, 3) <= t < T.l1(6))
        S.jaw.scale = (pulse,) * 3
        dr = K.ease(K.seg(t, T.l0(8), T.l0(8) + 0.6)) * (1 - K.ease(K.seg(t, T.l0(10) - 0.4, T.l0(10))))
        S.door.location.x = 0.2 + 0.75 * dr
        span, rope_s = 24.0, V * t
        for k, o in enumerate(S.marks):
            o.location = (x - span / 2 + ((rope_s + 1.5 * k) % span), 0, 0)
        zm = max(K.ease(K.seg(t, T.w(6, 2), T.w(6, 3))) * (1 - K.ease(K.seg(t, T.l1(6) - 0.2, T.l1(6) + 0.4))),
                 K.ease(K.seg(t, T.w(7, 1), T.w(7, 2))) * (1 - K.ease(K.seg(t, T.l0(8) - 0.3, T.l0(8) + 0.4))),
                 K.ease(K.seg(t, T.w(10, 0), T.w(10, 1))) * (1 - K.ease(K.seg(t, T.w(10, 5) - 0.3, T.w(10, 5) + 0.3))))
        K.cam_path(zm, dict(target=(x + 0.6, 0, -1.8), dist=12.5, yaw=-16 + 8 * u, pitch=6),
                   dict(target=(x, 0, 0.3), dist=4.2, yaw=-24, pitch=10))
    add(T.l0(6), b6, a6, "grip", WARM)

    # ---------------- the counterweight keeps the rope taut ----------------
    def b11(S):
        K.box("gnd11", (4, 0, -2.6), (40, 14, 0.4), "concrete")
        for sd in (-1, 1):
            K.box("rail%d" % sd, (0, sd * 1.2, -2.3), (6.0, 0.25, 0.2), "dark")
        S.car = K.empty("carriage", (0, 0, 0))
        K.box("cbox", (0, 0, -1.6), (3.0, 3.0, 1.2), "steel_d", parent=S.car, bevel=0.06)
        K.cyl("cpost", (0, 0, -0.6), 0.25, 1.0, "dark", parent=S.car)
        F.bullwheel("bw", (0, 0, 0), R=2.0, parent=S.car)
        S.ropes = [F.rope_obj("sg%d" % sd, 16, r=0.08) for sd in (-1, 1)]
        K.cyl("pulley", (-3.6, 0, 2.0), 0.6, 0.3, "grey", rot=(math.pi / 2, 0, 0))
        K.box("pstand", (-3.6, 0.3, -0.2), (0.3, 0.2, 4.4), "dark")
        S.tcab = F.rope_obj("tc", 2, r=0.06, m="ink")
        S.wt = K.box("weight", (-4.2, 0, -3.0), (1.4, 1.4, 1.8), "grey", bevel=0.08)
        F.pylon("tw", (7.5, 0, -2.4), 5.6)
        S.anchors.update(weight=(-4.2, 0, 2.2), rope=(4, 0, 2.5))

    def a11(S, u, lt, t):
        hang = K.ease(K.seg(t, T.w(11, 3), T.w(11, 4) + 0.6))
        c = -0.9 * hang
        S.car.location.x = c
        sag = 2.4 * (1 - hang) + 0.25
        for sd, objs in zip((-1, 1), S.ropes):
            a, b = (c, sd * 2.0, 0.0), (7.5, sd * 2.0, 3.7)
            pts = []
            for k in range(17):
                s = k / 16
                pts.append((a[0] + (b[0] - a[0]) * s, sd * 2.0, a[2] + (b[2] - a[2]) * s - sag * 4 * s * (1 - s)))
            F.place_rope(objs, pts)
        zw = 0.6 - 1.6 * hang
        S.wt.location.z = zw
        K.hide(S.wt, t < T.w(11, 3))
        F.place_rope(S.tcab, [(c - 1.5, 0, -0.9), (-3.6, 0, 2.6), (-4.2, 0, zw + 0.9)])
        K.cam_orbit((1.2, 0, 0.0), 30.0, -6 + 6 * u, 24, 28)
    add(T.l0(11), b11, a11, "weight", SOFT)

    # ---------------- the towers carry the rope over the valleys ----------------
    def a12(S, u, lt, t):
        move_cabs(S, t)
        K.cam_orbit((1.0, 0, 0.0), 60.0 - 4 * u, -24 + 14 * u, 10, 28)
    add(T.l0(12), mountain, a12, "towers", SKY)

    # ---------------- teaser: a hundred lockers ----------------
    def bt(S):
        K.box("floor", (0, -3, -3.6), (30, 12, 0.3), "wood")
        F.lockers("lk", 6, 2, (0, 0, -1.6), open_set={(1, 0), (3, 1), (4, 0)})
        S.anchors.update(lk=(0, 0, 0.5))

    def at_(S, u, lt, t):
        K.cam_orbit((0, 0, -1.6), 16.5 - 1.0 * u, -16 + 10 * u, 8, 28)
    add(T.w(13, 4), bt, at_, "teaser", WARM)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 3), text="العربات", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(0, 3), t1=T.l1(0) + 0.1, text="حبل الحديد", x=0.5, y=0.13, size=115, bg=W_)
    add(type="card", t0=T.l0(1), t1=T.l1(1) + 0.1, text="ما الذي يرفعها؟", x=0.5, y=0.13, size=115, bg=Y_)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="عجلتين كبيرتين", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.w(3, 1), t1=T.l1(3) + 0.1, text="أسفل الجبل", anchor="bottom", dy=60, size=90, bg=W_)
    add(type="card", t0=T.w(3, 5), t1=T.l1(3) + 0.1, text="قمته", anchor="top", dy=-60, size=95, bg=Y_)
    add(type="card", t0=T.l0(4), t1=T.l1(4) + 0.1, text="محرك المحطة", anchor="motor", dy=-70, size=95, bg=R)
    add(type="card", t0=T.w(5, 0), t1=T.l1(5) + 0.1, text="يصعد", anchor="up", dy=0, size=95, bg=G_)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="ينزل", anchor="down", dy=0, size=95, bg=R)
    add(type="card", t0=T.w(6, 3), t1=T.l1(6) + 0.1, text="ملقط حديد", anchor="grip", dy=-90, size=100, bg=Y_)
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="ينفتح الملقط", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.w(8, 1), t1=T.l1(8) + 0.1, text="ببطء الماشي", x=0.5, y=0.13, size=110, bg=G_)
    add(type="card", t0=T.w(9, 2), t1=T.l1(9) + 0.1, text="بلا توقف", x=0.5, y=0.13, size=115, bg=Y_)
    add(type="card", t0=T.w(10, 1), t1=T.l1(10) + 0.1, text="ينغلق الملقط", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.w(11, 3), t1=T.w(11, 5), text="ثقل الحديد", anchor="weight", dy=-70, size=100, bg=W_)
    add(type="card", t0=T.w(11, 5), t1=T.l1(11) + 0.1, text="فلا يرتخي الحبل", x=0.5, y=0.13, size=100, bg=G_)
    add(type="card", t0=T.w(12, 0), t1=T.l1(12) + 0.1, text="الأبراج", x=0.5, y=0.13, size=120, bg=W_)
    add(type="card", t0=T.l0(13), t1=T.w(13, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(13, 4), t1=T.l1(13) + 0.6, text="غدا: مئة خزانة ومئة طالب", x=0.5, y=0.14, size=90,
        bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.2, -8), ("clang", T.w(0, 3), -10), ("pop", T.l0(1)), ("pop", T.w(2, 3)), ("pop", T.w(3, 1)),
            ("pop", T.w(3, 5)), ("rumble", T.w(4, 2), -10), ("whoosh", T.w(5, 0), -8), ("whoosh", T.w(5, 3), -8),
            ("clang", T.w(6, 3), -8), ("clang", T.w(7, 2), -8), ("ding", T.w(8, 1)), ("tick", T.w(9, 1), -8),
            ("clang", T.w(10, 1), -8), ("whoosh", T.w(10, 5), -6), ("thud", T.w(11, 4)), ("pop", T.w(11, 5)),
            ("pop", T.w(12, 0)), ("ding", T.l0(13)), ("whoosh", T.w(13, 4), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: a cut before 'who pulls them up?'; muffled while the cabin creeps through the station;
    lift when the grip closes and the cabin leaves."""
    return [("cut", T.l0(1) - 0.4, T.l0(1)), ("muffle", T.l0(8), T.l1(9)), ("lift", T.l0(10), T.l1(10))]
