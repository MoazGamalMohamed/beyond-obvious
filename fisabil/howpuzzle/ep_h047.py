"""FS-H047 «كيف تبطئ المظلة السقوط» — drag and terminal speed.

Air drag grows with speed (about as v squared) and with the frontal area. A falling skydiver speeds up until drag
equals weight: terminal speed, roughly 200 km/h belly-down. Opening the canopy multiplies the area tens of times,
so drag equals weight at a much lower speed, about 5 m/s, the speed of a bicycle. A round canopy has a vent at its
top: air escapes steadily through it instead of spilling from the edges, so the canopy does not swing.

Sky scene: the diver stays near the origin; clouds stream past to show the fall. Camera on -y.
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["السحاب", "الأبد", "فوق", "قوة", "وزن", "مئتي", "قاتله", "المظله", "عشرات", "المساحه", "الدراجه",
             "فتحه", "تتأرجح", "بيضتين"]

SKY = {"bg": "grad:6ec3ff:e8f6ff", "clouds": False, "vignette": 0.15}
HIGH = {"bg": "grad:2b6fd6:bfe6ff", "clouds": False, "vignette": 0.2}
SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
WARM = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}


def diver(S, name="diver", body="yellow", belly=True):
    S.dv = K.Bean(name, (0, 0, 0), body=body, h=1.3, hat="cap")
    if belly:
        S.dv.root.rotation_euler = (math.radians(75), 0, math.radians(90))
    return S.dv


def clouds(S, n=14, spread=16.0, seed=3):
    S.cl = []
    for k in range(n):
        x = -spread / 2 + spread * ((k * 0.618 + seed * 0.13) % 1.0)
        y = 6 + 10 * ((k * 0.377) % 1.0)
        S.cl.append(PR.cloud_puff("cl%d" % k, (x, y, -20 + 3.0 * k), s=1.4 + 0.6 * (k % 3)))


def stream(S, t, v, span=42.0):
    """clouds rise past the diver at speed v (scene units/s) to show the fall."""
    for k, c in enumerate(S.cl):
        z = -20 + ((3.0 * k + v * t) % span)
        c.location.z = z


def canopy(name, loc=(0, 0, 0), r=3.0, col="red", vent=True, parent=None):
    g = K.empty(name, loc, parent)
    segs = 12
    for k in range(segs):
        a = 2 * math.pi * k / segs
        K.shell(name + "_g%d" % k, r, r * 0.35 if vent else 0.05, 1.5, 0.08, col if k % 2 else "white", parent=g,
                a0=a, a1=a + 2 * math.pi / segs, loc=(0, 0, 3.3), seg=4)
    for k in range(8):
        a = 2 * math.pi * k / 8
        K.cyl_between(name + "_l%d" % k, (r * math.cos(a), r * math.sin(a), 3.3), (0, 0, 0.7), 0.025, "white",
                      parent=g)
    return g


def tower(S, floors=20, h=0.6, w=3.0, loc=(0, 0, 0)):
    """a tall tower of numbered-looking floors (alternating colours, window strips)."""
    parts, wins = [], []
    for k in range(floors):
        parts.append(K.box("tw%d" % k, (loc[0], loc[1], loc[2] + h * (k + 0.5)), (w, w * 0.8, h * 0.96),
                           "concrete" if k % 2 else "cream"))
        wins.append(K.box("tww%d" % k, (loc[0], loc[1] - w * 0.4 - 0.01, loc[2] + h * (k + 0.5)), (w * 0.8, 0.04,
                                                                                                 h * 0.4), "glass"))
    S.tower = K.join(parts, "tower")
    S.towin = K.join(wins, "tower_windows")
    return loc[2] + h * floors


def egg(name, loc, s=1.0, parent=None):
    return K.sphere(name, loc, 0.32 * s, "white", parent=parent, scale=(0.8, 0.8, 1.05), seg=18, rings=12)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: jumped from above the clouds, faster and faster ----------------
    def b0(S):
        diver(S)
        clouds(S)
        S.anchors.update(diver=(0, 0, 1.4))

    def a0(S, u, lt, t):
        v = 4.0 + 9.0 * K.seg(t, 0.0, T.l1(1))
        stream(S, t * (0.5 + 0.5 * K.seg(t, 0, T.l1(1))), v)
        S.dv.pose(t, arms=(1.3, 1.3), sway=0.4, mouth=0.4, brow=0.7)
        K.cam_orbit((0.5, 0, -0.2), 9.5 + 2.0 * u, -24 + 14 * u, 22, 28)
    add(0.0, b0, a0, "fall", HIGH)

    # ---------------- the forces: weight down, air up, growing with speed ----------------
    def b1(S):
        diver(S)
        clouds(S, 10)
        S.w = PR.arrow3d("weight", (0, -0.6, -0.4), (0, -0.6, -3.4), "red", r=0.16, head=0.5)
        S.air = K.empty("airg", (0, -0.6, 0.8))
        PR.arrow3d("air", (0, 0, 0), (0, 0, 1.0), "n2", r=0.16, head=0.45).parent = S.air
        S.anchors.update(weight=(0.9, 0, -2.6), air=(0.9, 0, 2.6))

    def a1(S, u, lt, t):
        g = K.seg(t, T.l0(3), T.l1(4))
        f = 0.25 + 2.75 * K.ease(g) if t >= T.l0(3) else 0.25 + 0.3 * K.seg(t, T.l0(2), T.l1(2))
        S.air.scale = (1, 1, f)
        K.hide(S.w, t < T.w(4, 3))
        stream(S, t, 5.0 + 9.0 * K.ease(g))
        S.dv.pose(t, arms=(1.3, 1.3), sway=0.3, mouth=0.6 if t > T.l0(6) else 0.2, brow=-0.6 if t > T.l0(6) else 0.4)
        K.cam_orbit((0, 0, -0.2), 13.5, -18 + 8 * u, 6, 28)
    add(T.l0(2), b1, a1, "forces", SKY)

    # ---------------- open the canopy: area tens of times bigger; slow as a bicycle ----------------
    def b2(S):
        diver(S, belly=False)
        S.can = canopy("can", (0, 0, 0.0))
        clouds(S, 10)
        S.air = K.empty("airg2", (0, -0.8, 6.2))
        PR.arrow3d("air2", (0, 0, 0), (0, 0, 1.0), "n2", r=0.18, head=0.5).parent = S.air
        S.w = PR.arrow3d("weight2", (0, -0.8, -0.2), (0, -0.8, -3.0), "red", r=0.16, head=0.5)
        S.ring = K.torus("area", (0, 0, 3.4), 3.05, 0.08, "yellow", seg=40, rseg=6)
        S.anchors.update(canopy=(0, 0, 5.4), diver=(0, 0, 1.8))

    def a2(S, u, lt, t):
        op = K.back_out(K.seg(t, T.w(7, 0), T.w(7, 0) + 0.6))
        S.can.scale = (max(0.05, op), max(0.05, op), max(0.2, op))
        K.hide(S.ring, not (T.l0(8) <= t < T.l1(9)))
        a = K.ease(K.seg(t, T.l0(9), T.l1(9)))
        S.air.scale = (1, 1, 0.4 + 2.4 * a)
        K.hide(S.air, t < T.l0(9))
        K.hide(S.w, t < T.l0(10))
        v = 12.0 * (1 - K.ease(K.seg(t, T.w(7, 0), T.l1(8)))) + 1.2
        stream(S, t, v)
        S.dv.pose(t, arms=(2.4, 2.4), brow=0.6 if t > T.l0(10) else 0.0, mouth=0.3)
        K.cam_orbit((0, 0, 2.6), 15.5 + 2.0 * u, -16 + 10 * u, 10, 28)
    add(T.l0(7), b2, a2, "canopy", SKY)

    # ---------------- the vent at the top: air leaves steadily, no swinging ----------------
    def b3(S):
        S.can = canopy("can3", (0, 0, 0.0))
        K.Bean("d3", (0, 0, -0.2), body="yellow", h=1.3, hat="cap", parent=S.can)
        S.puffs = [K.sphere("pf%d" % k, (0, 0, 0), 0.18, "white", seg=10, rings=6) for k in range(10)]
        S.anchors.update(vent=(0, 0, 5.4))

    def a3(S, u, lt, t):
        for k, p in enumerate(S.puffs):
            ph = (t * 0.9 + k / 10.0) % 1.0
            a = 2.4 * k
            p.location = (0.4 * ph * math.cos(a), 0.4 * ph * math.sin(a), 4.4 + 2.6 * ph)
            s = 1.0 - 0.6 * ph
            p.scale = (s, s, s)
            K.hide(p, t < T.w(12, 1))
        S.can.rotation_euler = (0.03 * math.sin(1.7 * t), 0.03 * math.cos(1.3 * t), 0.2 * t)
        K.cam_orbit((0, 0, 3.6), 13.0, -12 + 10 * u, 34, 28)
    add(T.l0(11), b3, a3, "vent", HIGH)

    # ---------------- teaser: two eggs on top of a tall tower ----------------
    def bt(S):
        top = tower(S, 20)
        S.e1 = egg("egg1", (-0.5, 0, top + 0.34))
        S.e2 = egg("egg2", (0.5, 0, top + 0.34))
        K.box("ground", (0, 0, -0.1), (40, 40, 0.2), "green")
        S.anchors.update(eggs=(0, 0, top + 1.2))

    def at(S, u, lt, t):
        for k, e in enumerate((S.e1, S.e2)):
            e.rotation_euler = (0.15 * math.sin(3 * t + k), 0, 0)
        K.cam_orbit((0, 0, 9.0), 25.0 - 3 * u, -20 + 10 * u, 18, 28)
    add(T.w(13, 4), bt, at, "teaser", WARM)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 3), text="تزيد وتزيد!", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(2, 1), t1=T.l1(3) + 0.1, text="قوة الهواء", anchor="air", dy=-40, size=95, bg=B)
    add(type="card", t0=T.w(4, 3), t1=T.l1(4) + 0.1, text="وزن الجسم", anchor="weight", dy=40, size=95, bg=R)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="200 كيلومتر في الساعة", x=0.5, y=0.13, size=88, bg=W_)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="قاتلة", x=0.5, y=0.13, size=125, bg=R)
    add(type="card", t0=T.w(8, 5), t1=T.l1(8) + 0.1, text="عشرات المرات", x=0.5, y=0.13, size=105, bg=Y_)
    add(type="card", t0=T.w(9, 1), t1=T.l1(9) + 0.1, text="قوة الهواء", anchor="canopy", dy=-80, size=95, bg=B)
    add(type="card", t0=T.w(10, 4), t1=T.l1(10) + 0.1, text="بسرعة الدراجة", x=0.5, y=0.13, size=105, bg=G_)
    add(type="card", t0=T.w(11, 4), t1=T.l1(11) + 0.1, text="فتحة", anchor="vent", dy=-60, size=110, bg=W_)
    add(type="card", t0=T.w(12, 4), t1=T.l1(12) + 0.1, text="لا تتأرجح", x=0.5, y=0.13, size=110, bg=G_)
    add(type="card", t0=T.l0(13), t1=T.w(13, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(13, 4), t1=T.l1(13) + 0.6, text="غدا: بيضتان ومئة طابق", x=0.5, y=0.14, size=92, bg=W_)
    return O


def sfx(T):
    return [("air", 0.1, -6), ("whoosh", T.w(0, 3), -6), ("pop", T.w(2, 1)), ("riser", T.l0(3), -10),
            ("pop", T.w(4, 3)), ("ding", T.w(5, 3)), ("sting", T.w(6, 1), -6), ("boom", T.w(7, 0), -6),
            ("air", T.w(7, 0), -8), ("pop", T.w(8, 5)), ("pop", T.w(9, 1)), ("ding", T.w(10, 4)),
            ("pop", T.w(11, 4)), ("air", T.w(12, 1), -10), ("ding", T.l0(13)), ("whoosh", T.w(13, 4), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: a cut on 'deadly' before the canopy opens; lift when he floats down."""
    return [("cut", T.l1(6), T.l0(7)), ("lift", T.l0(10), T.l1(10))]
