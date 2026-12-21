"""FS-H037 «كيف يطير منطاد الهواء الساخن» — the burner heats the air inside the envelope; hot air is lighter per
unit volume, so the surrounding cold air pushes the balloon up (buoyancy, like wood on water). Inside air nears
100 C. More flame = climb; pulling the crown (parachute) vent line lets hot air out = descend. No steering:
the pilot climbs or sinks to a layer where the wind blows the right way.

Cut-away envelope (front gores removed) with air "molecules": blue = cold and slow, red = hot and fast.
"""
import math
import random

try:
    import kit3d as K
    import fbk as F
    import props as P
except ImportError:      # post.py imports this file outside Blender
    K = F = P = None

HIGHLIGHT = ["المنطاد", "شعلة", "تسخن", "أخف", "البارد", "يطفو", "مئة", "لهب", "القمة", "مقود", "تحت", "المناسبة",
             "الذهاب"]

SKY = {"bg": "grad:7fd3ff:fff4d6", "clouds": True, "sun": (0.5, -0.6, 0.7)}
SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
WARM = {"bg": "grad:fff0c8:ffd0e0", "clouds": False, "vignette": 0.25}


def fields(S, size=80, seed=2):
    rnd = random.Random(seed)
    K.box("ground", (0, 0, -0.25), (size * 2, size * 2, 0.5), "grass")
    for k in range(18):
        K.box("fld%d" % k, (rnd.uniform(-size, size) * 0.5, rnd.uniform(-10, size) * 0.6, 0.02),
              (rnd.uniform(4, 9), rnd.uniform(4, 9), 0.06), rnd.choice(("lime", "hay", "grass_d", "sand")))
    for k in range(14):
        x, y = rnd.uniform(-30, 30), rnd.uniform(-5, 40)
        K.cyl("trk%d" % k, (x, y, 0.5), 0.15, 1.0, "wood_d")
        K.sphere("tre%d" % k, (x, y, 1.5), 0.8, "weed", seg=10, rings=6)


def molecules(S, n_in=26, n_out=18, seed=5):
    """air inside the envelope (in) and around it (out); positions in the balloon's own frame."""
    rnd = random.Random(seed)
    S.mol_in = []
    while len(S.mol_in) < n_in:
        z = rnd.uniform(0.9, 5.0)
        r = max(b for a, b in F.BAL_PROF if a <= z + 0.4) * 0.72
        a = rnd.uniform(0, 2 * math.pi)
        rr = r * math.sqrt(rnd.random())
        p = (rr * math.cos(a), abs(rr * math.sin(a)) * 0.6, z)
        o = K.sphere("mi%d" % len(S.mol_in), (0, 0, 0), 0.14, "n2", parent=S.bal.g, seg=10, rings=6)
        S.mol_in.append((o, p, rnd.random() * 6.28, rnd.uniform(1.6, 2.6)))
    S.mol_out = []
    for k in range(n_out):
        x = rnd.choice((-1, 1)) * rnd.uniform(3.0, 4.6)
        p = (x, rnd.uniform(-0.5, 0.5), rnd.uniform(-2.0, 5.0))
        o = K.sphere("mo%d" % k, (0, 0, 0), 0.14, "n2", parent=S.bal.g, seg=10, rings=6)
        S.mol_out.append((o, p, rnd.random() * 6.28, rnd.uniform(1.6, 2.6)))


def jiggle(lst, t, amp_fn, col_fn=None):
    for k, (o, p, ph, w) in enumerate(lst):
        a = amp_fn(k, p)
        o.location = (p[0] + a * math.sin(w * t + ph), p[1] + 0.5 * a * math.cos(1.3 * w * t + ph),
                      p[2] + a * math.sin(1.7 * w * t + 2 * ph))
        if col_fn:
            o.data.materials[0] = K.mat(col_fn(k, p))


def cut_scene(S):
    S.bal = F.Balloon("bal", (0, 0, 0), cut=True)
    for sd in (-1, 1):       # the cut edges of the fabric
        pr = F.BAL_PROF
        for k in range(len(pr) - 1):
            K.cyl_between("edge%d_%d" % (sd, k), (sd * pr[k][1], 0, pr[k][0]), (sd * pr[k + 1][1], 0, pr[k + 1][0]),
                          0.07, "wood_d", parent=S.bal.g)
    molecules(S)
    S.anchors.update(top=(0, 0, 6.0), burner=(0, 0, -0.6), env=(0, 0, 3.0))


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: a balloon rises over the fields ----------------
    def b0(S):
        fields(S)
        S.bal = F.Balloon("bal", (0, 6, 3.0))
        S.anchors.update(bal=(0, 6, 9.0))

    def a0(S, u, lt, t):
        S.bal.g.location.z = 3.0 + 2.2 * u
        S.bal.burn(1.0 if (lt % 1.4) < 0.8 else 0.0, t)
        K.cam_orbit((0, 6, 5.6 + 2.2 * u), 21.0, -14 + 10 * u, 2, 28)
    add(0.0, b0, a0, "hook", SKY)

    # ---------------- the burner, then the air inside heats up ----------------
    def heat_of(t):
        return K.ease(K.seg(t, T.w(2, 0), T.l1(2) + 0.4))

    def hot_col(t):
        h = heat_of(t)
        return lambda k, p: "red" if p[2] < 0.9 + 4.4 * h and h > 0.02 else "n2"

    def a1(S, u, lt, t):
        S.bal.burn(1.0 if t >= T.w(1, 3) else 0.0, t)
        h = heat_of(t)
        jiggle(S.mol_in, t, lambda k, p: 0.06 + 0.16 * (h if p[2] < 0.9 + 4.4 * h else 0), hot_col(t))
        jiggle(S.mol_out, t, lambda k, p: 0.06)
        z = K.ease(K.seg(t, T.l0(2) - 0.2, T.l0(2) + 1.2))
        K.cam_path(z, dict(target=(0, 0, -0.2), dist=10.5, yaw=-20, pitch=6),
                   dict(target=(0, 0, 1.7), dist=19.0, yaw=-8, pitch=4))
    add(T.l0(1), cut_scene, a1, "burner", SOFT)

    # ---------------- the same volume: hot air weighs less ----------------
    def cube(S, name, pan, n, m, seed):
        rnd = random.Random(seed)
        g = K.empty(name, (0, 0, 0.75), parent=pan)
        e = 0.62
        for i in range(4):
            sx, sy = (-1, 1)[i % 2], (-1, 1)[i // 2]
            K.box("%s_v%d" % (name, i), (sx * e, sy * e, 0), (0.06, 0.06, 2 * e), "ink", parent=g)
            K.box("%s_x%d" % (name, i), (0, sx * e, sy * e), (2 * e, 0.06, 0.06), "ink", parent=g)
            K.box("%s_y%d" % (name, i), (sx * e, 0, sy * e), (0.06, 2 * e, 0.06), "ink", parent=g)
        out = []
        for k in range(n):
            p = tuple(rnd.uniform(-0.45, 0.45) for _ in range(3))
            o = K.sphere("%s_m%d" % (name, k), p, 0.12, m, parent=g, seg=10, rings=6)
            out.append((o, p, rnd.random() * 6.28, rnd.uniform(1.6, 2.6)))
        return out

    def b3(S):
        _, S.beam, S.pans = F.balance("bal3", (0, 0, 0))
        S.hot = cube(S, "hotc", S.pans[0][1], 6, "red", 1)
        S.cold = cube(S, "coldc", S.pans[1][1], 16, "n2", 2)
        S.anchors.update(hot=(-2.2, 0, 4.4), cold=(2.2, 0, 4.4))

    def a3(S, u, lt, t):
        a = 0.2 * K.ease(K.seg(t, T.w(3, 1), T.w(3, 2) + 0.4))
        F.tilt(S.beam, S.pans, a)
        jiggle(S.hot, t, lambda k, p: 0.14)
        jiggle(S.cold, t, lambda k, p: 0.04)
        K.cam_orbit((0, 0, 2.0), 20.0, -6 + 6 * u, 4, 28)
    add(T.l0(3), b3, a3, "cubes", WARM)

    # ---------------- the cold air pushes the balloon up ----------------
    def b4(S):
        cut_scene(S)
        S.arrows = [P.arrow3d("up%d" % k, (x, -0.4, -3.4), (x, -0.4, -1.4), "yellow", r=0.14, head=0.5)
                    for k, x in enumerate((-2.4, 2.4))]

    def a4(S, u, lt, t):
        S.bal.burn(1.0, t)
        jiggle(S.mol_in, t, lambda k, p: 0.22, lambda k, p: "red")
        jiggle(S.mol_out, t, lambda k, p: 0.06)
        e = K.back_out(K.seg(t, T.w(4, 1), T.w(4, 1) + 0.4))
        for k, ar in enumerate(S.arrows):
            ar.scale = (max(e, 0.01),) * 3
            ar.location.z = 0.6 * math.sin(4 * t + k)
            K.hide(ar, e < 0.02)
        S.bal.g.location.z = 1.4 * K.ease(K.seg(t, T.w(4, 3), T.l1(4) + 0.5))
        K.cam_orbit((0, 0, 1.2), 20.0, -8 + 6 * u, 4, 28)
    add(T.l0(4), b4, a4, "push", SOFT)

    # ---------------- like wood floating on water ----------------
    def b5(S):
        K.box("tank", (0, 0, -1.4), (7.0, 3.0, 2.8), "water")
        K.box("tankbk", (0, 1.6, -0.5), (7.4, 0.2, 4.6), "water_d")
        S.wood = K.box("log", (0, -0.3, 0.1), (2.6, 1.2, 0.9), "wood", bevel=0.08)
        for k in range(3):
            K.box("ring%d" % k, (-0.8 + 0.8 * k, -0.91, 0.1), (0.06, 0.02, 0.8), "wood_d", parent=S.wood)
        S.wood.location = (0, -0.3, 0.1)
        S.arr = P.arrow3d("wup", (0, -1.7, -2.4), (0, -1.7, -0.6), "yellow", r=0.14, head=0.5)
        S.anchors.update(log=(0, 0, 1.0))

    def a5(S, u, lt, t):
        drop = 1.0 - K.bounce(K.seg(t, T.l0(5), T.l0(5) + 1.0))
        S.wood.location.z = 0.1 + 2.5 * drop + 0.05 * math.sin(2.5 * t)
        e = K.back_out(K.seg(t, T.w(5, 1), T.w(5, 1) + 0.4))
        S.arr.scale = (max(e, 0.01),) * 3
        K.hide(S.arr, e < 0.02)
        K.cam_orbit((0, 0, -0.4), 13.0, -8 + 6 * u, 10, 28)
    add(T.l0(5), b5, a5, "wood", SOFT)

    # ---------------- about a hundred degrees inside ----------------
    def b6(S):
        cut_scene(S)
        K.cyl("thg", (3.8, -0.3, 2.0), 0.26, 5.0, "white", verts=20)
        K.sphere("thb", (3.8, -0.3, -0.65), 0.5, "red", seg=16, rings=10)
        S.col = K.cyl("thc", (3.8, -0.5, -0.4), 0.14, 0.1, "red", verts=12)
        for k in range(6):
            K.box("tht%d" % k, (3.48, -0.5, 0.2 + 0.8 * k), (0.25, 0.04, 0.05), "ink")
        S.num = F.text3d("th100", "100", (3.8, -0.6, 5.2), 0.9, m="red")

    def a6(S, u, lt, t):
        S.bal.burn(1.0 if (lt % 1.5) < 1.0 else 0.0, t)
        jiggle(S.mol_in, t, lambda k, p: 0.22, lambda k, p: "red")
        jiggle(S.mol_out, t, lambda k, p: 0.06)
        h = K.ease(K.seg(t, T.l0(6), T.w(6, 4) + 0.3))
        top = 4.3 * h + 0.1
        S.col.scale = (1, 1, top / 0.1)
        S.col.location.z = -0.45 + top / 2
        K.hide(S.num, t < T.w(6, 4))
        K.cam_orbit((1.4, 0, 1.8), 21.0, -6 + 4 * u, 4, 28)
    add(T.l0(6), b6, a6, "temp", SOFT)

    # ---------------- climb: more flame ----------------
    def b7(S):
        fields(S)
        S.bal = F.Balloon("bal", (0, 6, 4.0))
        S.anchors.update(bal=(0, 6, 10.0))

    def a7(S, u, lt, t):
        f = K.ease(K.seg(t, T.w(7, 4), T.w(7, 5) + 0.3))
        S.bal.burn(0.6 + 0.9 * f, t)
        S.bal.g.location.z = 4.0 + 3.0 * K.ease(K.seg(t, T.w(7, 4), T.l1(7) + 0.5))
        K.cam_orbit((0, 6, S.bal.g.location.z + 1.6), 20.0, 10 - 8 * u, 2, 28)
    add(T.l0(7), b7, a7, "climb", SKY)

    # ---------------- descend: the crown vent opens ----------------
    def b8(S):
        cut_scene(S)
        S.line = K.cyl("ventline", (0.3, 0.1, 2.0), 0.03, 7.0, "red", verts=8)

    def a8(S, u, lt, t):
        S.bal.burn(0.0, t)
        o = K.ease(K.seg(t, T.w(8, 2), T.w(8, 3) + 0.4))
        S.bal.open_vent(o)
        S.line.scale = (1, 1, 1.0 + 0.13 * o)
        S.line.location.z = 2.0 + 0.45 * o
        out = K.ease(K.seg(t, T.w(8, 5), T.l1(8)))
        def esc(k, p):
            return 0.2
        jiggle(S.mol_in, t, esc, lambda k, p: "red")
        for k, (ob, p, ph, w) in enumerate(S.mol_in[:9]):
            ob.location.z = p[2] + (8.0 - p[2]) * K.ease(K.clamp(out * 1.6 - 0.07 * k))
            ob.location.x = p[0] * (1 - K.clamp(out * 2))
        jiggle(S.mol_out, t, lambda k, p: 0.06)
        S.bal.g.location.z = -1.2 * K.ease(K.seg(t, T.w(8, 5), T.l1(8) + 0.5))
        K.cam_orbit((0, 0, 2.4), 22.0, -8 + 6 * u, 20, 28)
    add(T.l0(8), b8, a8, "vent", SOFT)

    # ---------------- no steering wheel: only the burner and the vent line ----------------
    def b9(S):
        fields(S)
        S.bal = F.Balloon("bal", (0, 6, 6.0))
        S.anchors.update(bal=(0, 6, 12.0))

    def a9(S, u, lt, t):
        S.bal.burn(1.0 if (lt % 1.6) < 0.5 else 0.0, t)
        S.bal.g.location.x = -1.0 + 2.0 * u
        S.bal.g.rotation_euler.z = 0.6 * u
        z = K.ease(K.seg(t, T.l0(10) - 0.2, T.l0(10) + 0.8))
        K.cam_path(z, dict(target=(-1.0 + 2.0 * u, 6, 8.0), dist=22.0, yaw=-10, pitch=8),
                   dict(target=(-1.0 + 2.0 * u, 6, 4.6), dist=8.0, yaw=-24, pitch=14))
    add(T.l0(9), b9, a9, "steer", SKY)

    # ---------------- two wind layers: climb to the one that goes your way ----------------
    def b11(S):
        fields(S)
        S.low = [K.box("wl%d" % k, (0, 0, 0), (1.8, 0.08, 0.08), "white") for k in range(12)]
        S.high = [K.box("wh%d" % k, (0, 0, 0), (1.8, 0.08, 0.08), "n2") for k in range(12)]
        rnd = random.Random(9)
        S.lowp = [(rnd.random(), rnd.uniform(3.0, 7.0), rnd.uniform(-1, 3)) for _ in range(12)]
        S.highp = [(rnd.random(), rnd.uniform(12.0, 16.0), rnd.uniform(-1, 3)) for _ in range(12)]
        P.arrow3d("lowa", (-2.4, -3.0, 5.0), (2.4, -3.0, 5.0), "white", r=0.14, head=0.6)
        P.arrow3d("higha", (2.4, -3.0, 14.0), (-2.4, -3.0, 14.0), "n2", r=0.14, head=0.6)
        S.bal = F.Balloon("bal", (0, 1, 4.0), s=0.62)
        S.anchors.update(low=(0, 0, 8.0), high=(0, 0, 17.0))

    def a11(S, u, lt, t):
        span = 26.0
        for o, (ph, z, y) in zip(S.low, S.lowp):
            o.location = (-13 + ((t * 3.0 / span + ph) % 1.0) * span, y, z)
        for o, (ph, z, y) in zip(S.high, S.highp):
            o.location = (13 - ((t * 3.0 / span + ph) % 1.0) * span, y, z)
        up = K.ease(K.seg(t, T.l0(12), T.w(12, 4)))
        S.bal.burn(1.0 if 0 < up < 1 else 0.3, t)
        S.bal.g.location.z = 2.6 + 9.4 * up
        x0 = -2.0 + 0.9 * (min(t, T.l0(12)) - T.l0(11))
        S.bal.g.location.x = x0 - 0.9 * max(0.0, t - T.w(12, 4))
        K.cam_orbit((0, 1, 9.2), 38.0, -6 + 4 * u, 4, 28)
    add(T.l0(11), b11, a11, "winds", SKY)

    # ---------------- teaser: a car goes to the city and comes back ----------------
    def bt(S):
        F.trip(S, y0=-4.0, y1=7.0)
        S.anchors.update(car=(0, 0, 2.0))

    def at_(S, u, lt, t):
        F.drive(S, K.ease(K.seg(lt, 0.2, 2.6)), K.ease(K.seg(lt, 2.9, 4.0)))
        K.cam_orbit((0, 1.8, 0.0), 23.0, -12 + 6 * u, 42, 28)
    add(T.w(13, 5), bt, at_, "teaser", SKY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="الهواء الساخن", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="card", t0=T.w(1, 3), t1=T.l1(1) + 0.1, text="شعلة الغاز", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(2, 0), t1=T.l1(2) + 0.1, text="تسخن الهواء", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(3, 1), t1=T.w(3, 4), text="أخف وزنا", anchor="hot", dy=-110, size=100, bg=(255, 150, 120))
    add(type="card", t0=T.w(3, 4), t1=T.l1(3) + 0.1, text="الحجم الواحد", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.w(4, 1), t1=T.l1(4) + 0.1, text="الهواء البارد", x=0.5, y=0.13, size=105, bg=B)
    add(type="card", t0=T.w(5, 1), t1=T.l1(5) + 0.1, text="يطفو الخشب", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(6, 4), t1=T.l1(6) + 0.1, text="مئة درجة", x=0.5, y=0.13, size=115, bg=(255, 150, 120))
    add(type="card", t0=T.w(7, 4), t1=T.l1(7) + 0.1, text="يزيد لهب الشعلة", x=0.5, y=0.13, size=100, bg=Y_)
    add(type="card", t0=T.w(8, 3), t1=T.l1(8) + 0.1, text="حبل القمة", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(9, 2), t1=T.l1(9) + 0.1, text="كيف يوجه المنطاد؟", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.l0(10), t1=T.l1(10) + 0.1, text="ليس له مقود", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(11, 1), t1=T.l1(11) + 0.1, text="الريح فوق غير الريح تحت", x=0.5, y=0.13, size=88, bg=W_)
    add(type="card", t0=T.w(12, 5), t1=T.l1(12) + 0.1, text="الريح المناسبة", x=0.5, y=0.13, size=105, bg=G_)
    add(type="card", t0=T.l0(13), t1=T.w(13, 5), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(13, 5), t1=T.l1(13) + 0.6, text="غدا: الذهاب والإياب", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -8), ("air", T.w(1, 3), -6), ("riser", T.w(2, 0), -10), ("pop", T.w(3, 1)),
            ("stamp", T.w(3, 2), -8), ("whoosh", T.w(4, 1), -6), ("splash", T.l0(5), -6), ("ding", T.w(6, 4)),
            ("air", T.w(7, 5), -6), ("pop", T.w(8, 3)), ("whoosh", T.w(8, 5), -8), ("pop", T.w(9, 2)),
            ("pop", T.l0(10)), ("whoosh", T.w(11, 1), -8), ("riser", T.l0(12), -10), ("ding", T.w(12, 5)),
            ("ding", T.l0(13)), ("whoosh", T.w(13, 5), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: a short cut before 'hot air is lighter'; muffled while the vent lets the air out; lift when the
    balloon finds the right wind."""
    return [("cut", T.l0(3) - 0.4, T.l0(3)), ("muffle", T.w(8, 5), T.l1(8)), ("lift", T.l0(12), T.l1(12))]
