"""FS-Q042 «لغز سبيكة الذهب» — pay a worker 1/7 of a gold bar each day for 7 days with only two cuts.

Cut the bar into 1/7, 2/7 and 4/7. Day 1 give 1; day 2 give 2 and take back 1; day 3 give 1; day 4 give 4 and
take back 1 and 2; days 5-7 repeat with the small pieces. The pieces 1, 2, 4 add up to every amount from 1 to 7
(binary digits, as in the poisoned-bottle puzzle).

Table seen from the front and above, camera on -y; the worker stands behind the table (+y).
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["أسبوع", "سبيكة", "سبعها", "بقطعتين", "ست", "وتستردها", "سبع", "السبع", "السبعين", "الكبيره",
             "السابع", "الثنائيه", "الجناح"]

ROOM = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:1a1030:3a2060", "clouds": False, "vignette": 0.4}
SKY = {"bg": "grad:9ad8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
PIECES = {"A": [0], "B": [1, 2], "C": [3, 4, 5, 6]}
TRAY_Y = 2.6


def holdings(T, t):
    """which pieces the worker holds at time t, and the day's switch time."""
    seq = [(T.w(9, 3), "A"), (T.w(10, 3), "B"), (T.w(11, 3), "AB"), (T.w(12, 3), "C")]
    d = (T.l1(13) - T.l0(13)) / 3.0
    seq += [(T.l0(13), "CA"), (T.l0(13) + d, "CB"), (T.l0(13) + 2 * d, "CAB")]
    cur, t0, prev = "", -1.0, ""
    for ts, h in seq:
        if t >= ts:
            prev, cur, t0 = cur, h, ts
    return cur, prev, t0


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b0(S):
        K.box("table", (0, 1.0, -0.15), (11, 6.5, 0.3), "wood")
        K.box("floor", (0, 0, -3.0), (40, 40, 0.2), "wood_d")
        K.box("tray", (0, TRAY_Y, 0.02), (8.2, 1.8, 0.06), "red")
        S.units = [K.box("u%d" % k, (-3.0 + k, 0, 0.35), (0.98, 1.3, 0.7), "gold", bevel=0.05) for k in range(7)]
        S.grp = {}
        for nm, us in PIECES.items():
            S.grp[nm] = K.empty("piece" + nm, (0, 0, 0))
            for k in us:
                S.units[k].parent = S.grp[nm]
        S.cuts6 = [K.box("c6_%d" % k, (-2.5 + k, -0.05, 0.4), (0.06, 1.5, 0.9), "red") for k in range(6)]
        S.cuts2 = [K.box("c2_%d" % k, (x, -0.05, 0.4), (0.08, 1.6, 1.0), "red") for k, x in enumerate((-2.5, -0.5))]
        S.glow = K.box("glow", (-3.0, -0.02, 0.36), (1.06, 1.36, 0.76), "yellow")
        S.worker = K.Bean("worker", (0, 4.6, 0), body="blue", h=1.6, hat="cap", rot=math.pi)
        S.anchors.update(bar=(0, 0, 1.6), tray=(0, TRAY_Y, 1.6), worker=(0, 4.6, 3.4))

    def a0(S, u, lt, t):
        cut = t >= T.w(8, 1)
        gap = 0.35 * K.ease(K.seg(t, T.w(8, 1), T.w(8, 1) + 0.6)) if cut else 0.0
        cur, prev, ts = holdings(T, t)
        f = K.ease(K.seg(t, ts, ts + 0.7)) if ts > 0 else 1.0
        base = {"A": -gap, "B": 0.0, "C": gap}
        for nm, g in S.grp.items():
            now = 1.0 if nm in cur else 0.0
            was = 1.0 if nm in prev else 0.0
            w = was + (now - was) * f
            g.location = (base[nm], TRAY_Y * w, 0.6 * math.sin(math.pi * w))
        for c in S.cuts6:
            K.hide(c, not (T.w(6, 3) <= t < T.l0(8)))
        for c in S.cuts2:
            K.hide(c, not (T.w(3, 1) <= t < T.l1(4) or T.w(8, 1) - 0.4 <= t < T.w(8, 1)))
        K.hide(S.glow, not (T.w(2, 5) <= t < T.l1(2)))
        S.worker.pose(t, arms=(0.4, 0.4), hop=0.1 if (ts > 0 and t - ts < 0.8) else 0.0)
        keys = [(0.0, dict(target=(0, 1.2, 0.4), dist=19.0, yaw=-8, pitch=38, lens=28)),
                (T.l0(2), dict(target=(0, 1.6, 0.9), dist=12.5, yaw=-18, pitch=30, lens=28)),
                (T.l0(3), dict(target=(-1.5, 0.0, 0.4), dist=8.5, yaw=14, pitch=42, lens=28)),
                (T.l0(6), dict(target=(0, 1.6, 0.9), dist=13.0, yaw=-10, pitch=34, lens=28)),
                (T.l0(8), dict(target=(0, 0.0, 0.4), dist=9.5, yaw=0, pitch=52, lens=28)),
                (T.l0(9), dict(target=(0, 2.2, 0.8), dist=13.5, yaw=-24, pitch=28, lens=28)),
                (T.l0(11), dict(target=(0, 2.2, 0.8), dist=13.5, yaw=22, pitch=28, lens=28)),
                (T.l0(13), dict(target=(0, 1.2, 0.4), dist=19.0, yaw=-4, pitch=38, lens=28))]
        i = max(k for k, (tk, _) in enumerate(keys) if t >= tk - 1e-6)
        if i == 0:
            K.cam_path(0.0, keys[0][1], keys[0][1])
        else:
            K.cam_path(K.seg(t, keys[i][0], keys[i][0] + 0.7), keys[i - 1][1], keys[i][1])
    add(0.0, b0, a0, "table", ROOM)

    # ---------------- teaser: an airliner wing on the runway ----------------
    def bt(S):
        S.wing = wing_section("wing", (0, 0, 0))

    def at(S, u, lt, t):
        S.wing.rotation_euler = (0.05 * math.sin(2 * t), 0, 0)
        K.cam_orbit((0, 0, 0.0), 15.0, -22 + 12 * u, 10, 28)
    add(T.w(15, 4), bt, at, "teaser", SKY)
    return L


def wing_section(name, loc, s=1.0, aoa=0.12):
    """an extruded aerofoil (rounded nose, thin tail), chord along x, span along y (teaser of FS-H043)."""
    g = K.empty(name, loc, scale=s, rot=(0, -aoa, 0))
    pts = []
    for i in range(25):
        a = math.pi * i / 24
        x = 2.0 * math.cos(a)
        top = 0.38 * math.sin(a) * (1 - 0.35 * (x + 2.0) / 4.0) * (1 + 0.6 * (x < 0))
        pts.append((x, top))
    for i in range(1, 24):
        a = math.pi * (1 - i / 24)
        x = 2.0 * math.cos(a)
        pts.append((x, -0.07 * math.sin(a)))
    pts = [(-p[0], p[1]) for p in pts]          # rounded nose toward -x (into the wind)
    K.poly_prism(name + "_foil", pts, 7.0, "white", parent=g)
    K.box(name + "_stripe", (0.9, 0, 0.05), (0.5, 7.02, 0.12), "blue", parent=g)
    return g


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R_, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="أسبوع عمل", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(1, 2), t1=T.l1(1) + 0.1, text="سبيكة ذهب", anchor="bar", dy=-80, size=105, bg=Y_)
    add(type="card", t0=T.w(2, 5), t1=T.l1(2) + 0.1, text="جزءا من سبعة أقسام", x=0.5, y=0.12, size=105, bg=W_)
    add(type="card", t0=T.w(3, 1), t1=T.l1(4) + 0.1, text="قطعتين فقط", x=0.5, y=0.12, size=110, bg=R_)
    add(type="emoji", t0=T.l0(5), t1=T.l1(5) + 0.1, code="23f8", x=0.5, y=0.13, size=150)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(6, 3), t1=T.l1(6) + 0.1, text="ست قطعات؟", x=0.5, y=0.12, size=110, bg=W_)
    add(type="emoji", t0=T.l0(7), t1=T.w(7, 2), code="274c", x=0.5, y=0.24, size=130)
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="تعطي وتسترد", x=0.5, y=0.12, size=110, bg=G_)
    add(type="card", t0=T.w(8, 5), t1=T.l1(8) + 0.1, text="أربعة أسباع", anchor="bar", dy=-80, size=100, bg=Y_)
    days = [(T.w(9, 1), "اليوم الأول"), (T.w(10, 1), "الثاني"), (T.w(11, 1), "الثالث"), (T.w(12, 1), "الرابع")]
    d = (T.l1(13) - T.l0(13)) / 3.0
    days += [(T.l0(13), "يوميا"), (T.l0(13) + 2 * d, "اليوم السابع")]
    for k, (t0, txt) in enumerate(days):
        t1 = days[k + 1][0] if k + 1 < len(days) else T.l1(13) + 0.3
        add(type="card", t0=t0, t1=t1, text=txt, anchor="worker", dy=-70, size=105,
            bg=G_ if txt == "اليوم السابع" else W_,
            pop=True)
    add(type="card", t0=T.w(14, 1), t1=T.l1(14) + 0.1, text="الأرقام الثنائية", x=0.5, y=0.12, size=100, bg=B)
    add(type="card", t0=T.l0(15), t1=T.w(15, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(15, 4), t1=T.l1(15) + 0.6, text="غدا: الجناح", x=0.5, y=0.14, size=110, bg=W_)
    return O


def sfx(T):
    out = [("coins", 0.1, -8), ("pop", T.w(1, 2)), ("ding", T.w(2, 5)), ("clang", T.w(3, 1), -8),
           ("sting", T.l0(5)), ("stamp", T.w(6, 3)), ("ding", T.w(7, 2)), ("clang", T.w(8, 1), -6),
           ("clang", T.w(8, 1) + 0.3, -6)]
    d = (T.l1(13) - T.l0(13)) / 3.0
    out += [("coins", x, -8) for x in (T.w(9, 3), T.w(10, 3), T.w(11, 3), T.w(12, 3), T.l0(13), T.l0(13) + d,
                                       T.l0(13) + 2 * d)]
    out += [("ding", T.w(14, 1)), ("ding", T.l0(15)), ("whoosh", T.w(15, 4), -6)]
    return out


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before 'but you may give and take back'; lift on day seven."""
    return [("muffle", T.l0(5), T.l1(5)), ("cut", T.l1(6), T.l0(7)), ("lift", T.l0(13), T.l1(13))]
