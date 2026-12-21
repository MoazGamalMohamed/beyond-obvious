"""FS-H035 «كيف تبرد الثلاجة طعامك» — the fridge is a heat pump.

A refrigerant boils at well below 0 °C at low pressure. In the evaporator inside the cabinet it evaporates and
takes heat from the food (like sweat cooling the skin). The compressor squeezes the vapour, which heats it; in the
condenser coils at the back it gives that heat to the room and condenses back to liquid. Through the narrow
expansion valve its pressure drops and it cools, and the cycle repeats. Net effect: heat pumped from the food into
the kitchen, which is why the back of a fridge is warm.

Schematic in the x-z plane (camera on -y): cabinet on the left, the room on the right, one closed pipe loop.
"""
import math

try:
    import kit3d as K
    import fbk as F
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = F = PR = None

HIGHLIGHT = ["تنقل", "دافئة", "طعامك", "التبريد", "يغلي", "يمتص", "العرق", "الضاغط", "فيسخن", "الغرفة", "السائلة",
             "الصمام", "ويبرد", "تتكرر", "تضخ", "الساعة"]

KITCHEN = {"bg": "grad:e8fff4:cde3ff", "clouds": False, "vignette": 0.25}
SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
WARM = {"bg": "grad:fff0c8:ffd0e0", "clouds": False, "vignette": 0.25}
SUN = {"bg": "grad:ffd27a:ff9a7a", "clouds": False, "vignette": 0.25}

# ---- the loop (x, z), travelled in this order ----
EVAP = []
for r, z in enumerate((5.3, 4.8, 4.3, 3.8)):
    xs = (-3.6, -1.0) if r % 2 == 0 else (-1.0, -3.6)
    EVAP += [(xs[0], z), (xs[1], z)]
SUCTION = [(-0.6, 3.8), (-0.6, 0.6), (0.6, 0.6)]
COMP = [(1.4, 0.6)]
COND = []
for r, z in enumerate((1.4, 2.0, 2.6, 3.2, 3.8, 4.4, 5.0, 5.6)):
    xs = (2.0, 4.0) if r % 2 == 0 else (4.0, 2.0)
    COND += [(xs[0], z), (xs[1], z)]
LIQ = [(2.0, 6.4), (0.2, 6.4)]
VALVE = [(-0.6, 6.4), (-3.6, 6.4), (-3.6, 5.6)]
SEGS = [("evap", EVAP), ("suction", SUCTION), ("comp", COMP), ("cond", COND), ("liq", LIQ), ("valve", VALVE)]


def loop_pts():
    pts, tags = [], []
    for tag, p in SEGS:
        for q in p:
            pts.append(q)
            tags.append(tag)
    pts.append(pts[0])
    tags.append(tags[0])
    acc = [0.0]
    for a, b in zip(pts, pts[1:]):
        acc.append(acc[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    return pts, tags, acc


PTS, TAGS, ACC = loop_pts() if K else ([], [], [0.0])


def at(s):
    s %= ACC[-1]
    for i in range(len(ACC) - 1):
        if ACC[i] <= s <= ACC[i + 1]:
            f = (s - ACC[i]) / max(ACC[i + 1] - ACC[i], 1e-9)
            a, b = PTS[i], PTS[i + 1]
            return (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f), TAGS[i + 1] if f > 0.5 else TAGS[i], f, i
    return PTS[0], TAGS[0], 0.0, 0


def state_col(tag, i):
    """liquid cold blue in the evaporator, cold vapour white after it, hot vapour red after the compressor,
    warm liquid orange in the last half of the condenser, cold blue again after the valve."""
    if tag == "evap":
        return "n2"
    if tag == "suction":
        return "white"
    if tag in ("comp",):
        return "red"
    if tag == "cond":
        k = i - len(EVAP) - len(SUCTION) - len(COMP)
        return "red" if k < len(COND) // 2 else "orange"
    if tag == "liq":
        return "orange"
    return "n2"


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: the fridge; heat leaves from its back ----------------
    def b0(S):
        K.box("floor", (0, 0, -0.1), (30, 30, 0.2), "wood")
        K.box("wall", (0, 2.4, 3.0), (30, 0.2, 6.0), "cream")
        S.fr, S.door = F.fridge("fr", (0, 0, 0))
        for k in range(14):
            x = -0.65 + 0.1 * k
            K.box("coil%d" % k, (x, 0.82, 2.1), (0.04, 0.04, 3.2), "dark")
        S.waves = []
        for k in range(10):
            S.waves.append(K.box("wave%d" % k, (0, 0, 0), (0.08, 0.08, 0.5), "orange"))
        S.mist = [K.sphere("mist%d" % k, (0, 0, 0), 0.16, "white", seg=10, rings=6) for k in range(10)]
        S.anchors.update(fridge=(0, 0, 4.2), back=(0.0, 1.2, 3.8))

    def a0(S, u, lt, t):
        op = K.ease(K.seg(t, 0.2, 1.2)) * (1 - K.ease(K.seg(t, T.l0(1) - 0.6, T.l0(1))))
        S.door.rotation_euler = (0, 0, -1.3 * op)
        for k, m in enumerate(S.mist):
            ph = (t * 0.5 + k / len(S.mist)) % 1.0
            m.location = (-0.5 + 0.12 * k, -0.8 - 1.2 * ph, 2.6 - 1.8 * ph)
            K.hide(m, op < 0.3)
        for k, w in enumerate(S.waves):
            ph = (t * 0.6 + k / len(S.waves)) % 1.0
            w.location = (-0.7 + 0.15 * k, 1.1 + 0.2 * math.sin(6 * ph + k), 3.6 + 2.2 * ph)
            w.rotation_euler = (0.4 * math.sin(8 * ph + k), 0, 0)
        if t < T.l0(1):
            K.cam_orbit((0, 0, 2.0), 11.0, -26 + 8 * u, 8, 28)
        else:
            f = K.ease(K.seg(t, T.l0(1), T.l0(1) + 1.2))
            K.cam_path(f, dict(target=(0, 0, 2.0), dist=11.0, yaw=-18, pitch=8, lens=28),
                       dict(target=(0, 0.6, 2.8), dist=9.5, yaw=-72, pitch=14, lens=28))
    add(0.0, b0, a0, "hook", KITCHEN)

    # ---------------- the heat comes from the food ----------------
    def b1(S):
        K.box("shelf", (0, 0, -0.1), (8, 5, 0.2), "white")
        K.box("back", (0, 1.5, 2.0), (8, 0.2, 4.4), "n2")
        S.food = [K.sphere("apple", (-1.4, 0, 0.55), 0.55, "red", seg=20, rings=12),
                  K.cyl("pot", (0.4, 0, 0.5), 0.7, 1.0, "orange", verts=28),
                  K.box("cheese", (2.0, 0, 0.35), (1.0, 0.8, 0.7), "yellow", bevel=0.05)]
        K.cyl("stem", (-1.4, 0, 1.15), 0.05, 0.3, "wood_d", verts=8)
        S.dots = [K.sphere("hd%d" % k, (0, 0, 0), 0.09, "red", seg=8, rings=6) for k in range(24)]
        S.anchors.update(food=(0.3, 0, 1.6))

    def a1(S, u, lt, t):
        for k, d in enumerate(S.dots):
            src = S.food[k % 3].location
            ph = (t * 0.45 + k / len(S.dots)) % 1.0
            a = 2.4 * k
            d.location = (src.x + 1.2 * ph * math.cos(a), -0.2, src.z + 0.4 + 2.2 * ph)
            K.hide(d, t < T.w(3, 1))
        K.cam_orbit((0.3, 0, 1.6), 11.0, -8 + 8 * u, 12, 28)
    add(T.l0(2), b1, a1, "food", WARM)

    # ---------------- the loop: refrigerant boils inside, gives heat away behind ----------------
    def b2(S):
        K.box("roomwall", (2.0, 1.2, 3.2), (16, 0.2, 9), "cream")
        cab = [K.box("cab_l", (-4.2, 0.4, 3.2), (0.2, 0.8, 6.6), "white"),
               K.box("cab_r", (-0.25, 0.4, 3.2), (0.2, 0.8, 6.6), "white"),
               K.box("cab_t", (-2.22, 0.4, 6.6), (4.15, 0.8, 0.2), "white"),
               K.box("cab_b", (-2.22, 0.4, -0.1), (4.15, 0.8, 0.2), "white")]
        K.join(cab, "cabinet")
        K.box("cab_in", (-2.22, 0.85, 3.2), (3.8, 0.1, 6.4), "n2")
        S.food = [K.sphere("apple", (-3.1, 0.3, 1.0), 0.5, "red", seg=18, rings=10),
                  K.cyl("pot", (-1.5, 0.3, 0.9), 0.6, 0.9, "orange", verts=24)]
        pipes = []
        for i in range(len(PTS) - 1):
            a, b = PTS[i], PTS[i + 1]
            if a == b:
                continue
            col = "grey" if TAGS[i] in ("evap",) else "dark"
            pipes.append(K.cyl_between("pipe%d" % i, (a[0], 0.2, a[1]), (b[0], 0.2, b[1]), 0.09, col, verts=10))
        K.join(pipes, "pipes")
        S.comp = K.empty("comp", (1.0, 0.25, 0.6))
        K.cyl("comp_d", (0, 0, 0), 0.75, 1.0, "ink", parent=S.comp, verts=28)
        K.sphere("comp_top", (0, 0, 0.5), 0.75, "ink", parent=S.comp, scale=(1, 1, 0.5), seg=20, rings=10)
        K.torus("valve", (-1.1, 0.2, 6.4), 0.16, 0.07, "yellow", rot=(0, math.pi / 2, 0), seg=16, rseg=8)
        S.parts = [K.sphere("rf%d" % k, (0, 0, 0), 0.16, "n2", seg=10, rings=6) for k in range(46)]
        S.hin = [PR.arrow3d("hin%d" % k, (0, 0, 0), (0, 0, 0.9), "orange", r=0.07, head=0.25) for k in range(3)]
        S.hout = [PR.arrow3d("hout%d" % k, (0, 0, 0), (1.1, 0, 0), "red", r=0.08, head=0.28) for k in range(4)]
        S.anchors.update(evap=(-2.3, 0, 5.9), comp=(1.0, 0, 1.6), cond=(3.0, 0, 6.2), valve=(-1.1, 0, 6.9),
                         food=(-2.3, 0, 1.9), loop=(0.2, 0, 7.0))

    def a2(S, u, lt, t):
        v = 1.6
        for k, p in enumerate(S.parts):
            (x, z), tag, f, i = at(v * t + k * ACC[-1] / len(S.parts))
            p.location = (x, 0.1, z)
            col = state_col(tag, i)
            p.data.materials[0] = K.mat(col)
            s = 1.0 if col in ("n2", "orange") else 1.35
            p.scale = (s, s, s)
            K.hide(p, t < T.l0(4) + 0.2 * (k % 5))
        S.comp.scale = (1 + 0.03 * math.sin(30 * t),) * 3
        show_in = T.l0(6) <= t < T.l0(8)
        for k, a in enumerate(S.hin):
            ph = (t * 0.8 + k / 3) % 1.0
            a.location = (-3.2 + 1.1 * k, -0.1, 1.6 + 1.6 * ph)
            K.hide(a, not (show_in or t >= T.l0(13)))
        show_out = T.l0(9) <= t < T.l0(10) or t >= T.l0(13)
        for k, a in enumerate(S.hout):
            ph = (t * 0.8 + k / 4) % 1.0
            a.location = (4.3 + 0.8 * ph, -0.1, 2.0 + 1.1 * k)
            K.hide(a, not show_out)
        cams = {4: ((-2.0, 0, 4.4), 10.5), 8: ((1.0, 0, 1.6), 8.0), 9: ((3.0, 0, 3.6), 11.0),
                11: ((-0.8, 0, 6.0), 6.5), 12: ((0.0, 0, 3.4), 19.5)}
        keys = sorted(cams)
        cur = keys[0]
        for k in keys:
            if t >= T.l0(k):
                cur = k
        prev = keys[max(0, keys.index(cur) - 1)]
        f = K.ease(K.seg(t, T.l0(cur), T.l0(cur) + 1.0)) if cur != keys[0] else 1.0
        (ta, da), (tb, db) = cams[prev], cams[cur]
        K.cam_path(f, dict(target=ta, dist=da, yaw=-6, pitch=4, lens=28), dict(target=tb, dist=db, yaw=-6, pitch=4,
                                                                                    lens=28))
    add(T.l0(4), b2, a2, "loop", SOFT)

    # ---------------- like sweat on the skin ----------------
    def b3(S):
        K.box("ground", (0, 0, -0.1), (40, 40, 0.2), "sand")
        S.kid = K.Bean("runner", (0, 0, 0), body="teal", h=1.6, rot=0.0)
        S.drops = [K.sphere("sw%d" % k, (0, 0, 0), 0.07, "n2", seg=8, rings=6) for k in range(12)]
        S.anchors.update(face=(0, 0, 2.6))

    def a3(S, u, lt, t):
        S.kid.pose(t, hop=0.15, arms=(0.4, 0.4), mouth=0.3)
        for k, d in enumerate(S.drops):
            ph = (t * 0.7 + k / 12) % 1.0
            a = -1.2 + 2.4 * (k % 6) / 5
            r0 = 0.62 * 1.6 * 0.5
            d.location = (r0 * math.sin(a) * (1 + 0.6 * ph), -r0 * math.cos(a) * (1 + 0.6 * ph), 2.0 + 0.2 * (k // 6) + 1.0 * ph)
            s = 1.0 - 0.8 * ph
            d.scale = (s, s, s)
        K.cam_orbit((0, 0, 1.7), 7.0, -12 + 10 * u, 8, 28)
    add(T.l0(7), b3, a3, "sweat", SUN)

    # back to the loop for the compressor .. the end
    add(T.l0(8), b2, a2, "loop2", SOFT)

    # ---------------- teaser: the clock strikes ----------------
    def bt(S):
        from ep_h022 import clock
        clock(S)
        S.rings = [K.torus("ring%d" % k, (0, 0.3, 0), 3.2, 0.05, "yellow", rot=(math.pi / 2, 0, 0), seg=48, rseg=6)
                   for k in range(3)]

    def at_(S, u, lt, t):
        from ep_h022 import set_hands
        set_hands(S, 12.0)
        for k, r in enumerate(S.rings):
            ph = (t * 0.9 + k / 3) % 1.0
            s = 1.0 + 0.6 * ph
            r.scale = (s, s, s)
        K.cam_orbit((0, 0, 0.0), 15.5, -8 + 8 * u, 4, 28)
    add(T.w(14, 4), bt, at_, "teaser", WARM)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="تنقل الحرارة", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(1, 3), t1=T.l1(1) + 0.1, text="دافئة", anchor="back", dy=-60, size=115, bg=R)
    add(type="card", t0=T.w(3, 1), t1=T.l1(3) + 0.1, text="حرارة طعامك", anchor="food", dy=-120, size=100, bg=Y_)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="سائل التبريد", x=0.5, y=0.13, size=100, bg=B)
    add(type="card", t0=T.w(5, 4), t1=T.l1(5) + 0.1, text="يغلي تحت الصفر", x=0.5, y=0.13, size=95, bg=W_)
    add(type="card", t0=T.w(6, 3), t1=T.l1(6) + 0.1, text="يمتص حرارة الطعام", x=0.5, y=0.13, size=92, bg=Y_)
    add(type="card", t0=T.w(7, 1), t1=T.l1(7) + 0.1, text="مثل العرق", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="الضاغط", anchor="comp", dy=-80, size=105, bg=R)
    add(type="card", t0=T.w(9, 5), t1=T.l1(9) + 0.1, text="في الغرفة", x=0.5, y=0.13, size=110, bg=(255, 170, 80))
    add(type="card", t0=T.w(10, 2), t1=T.l1(10) + 0.1, text="سائل", x=0.5, y=0.13, size=115, bg=W_)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="الصمام الضيق", anchor="valve", dy=-70, size=95, bg=Y_)
    add(type="card", t0=T.w(12, 1), t1=T.l1(12) + 0.1, text="تتكرر الدورة", x=0.5, y=0.13, size=105, bg=G_)
    add(type="card", t0=T.w(13, 1), t1=T.l1(13) + 0.1, text="تضخ الحرارة", x=0.5, y=0.13, size=110, bg=R)
    add(type="card", t0=T.l0(14), t1=T.w(14, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="غدا: دقات الساعة", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -8), ("pop", T.w(1, 3)), ("pop", T.w(3, 1)), ("bubble", T.l0(4), -10),
            ("bubble", T.w(5, 4), -8), ("pop", T.w(6, 3)), ("pop", T.w(7, 1)), ("rumble", T.w(8, 2), -8),
            ("whoosh", T.w(9, 5), -8), ("pop", T.w(10, 2)), ("air", T.w(11, 3), -8), ("ding", T.w(12, 1)),
            ("ding", T.w(13, 1)), ("ding", T.l0(14)), ("tick", T.w(14, 4)), ("tick", T.w(14, 4) + 0.5)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: a cut before 'it is the heat of your food'; muffled through the narrow valve; lift at the end."""
    return [("cut", T.l0(3) - 0.5, T.l0(3)), ("muffle", T.l0(11), T.l1(11)), ("lift", T.l0(13), T.l1(13))]
