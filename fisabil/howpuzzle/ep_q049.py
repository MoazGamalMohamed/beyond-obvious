"""FS-Q049 «لغز العداء والسلحفاة» — Zeno's Achilles: infinitely many steps, a finite time.

Tortoise 100 m ahead; the runner is 10 times faster (10 m/s vs 1 m/s). Each time he reaches where she was, she has
gone a tenth as far: 100, 10, 1, 0.1 ... m, taking 10, 1, 0.1, 0.01 ... s. The times add up to 11.11... s, a finite
sum: he draws level after 111.1 m, when the tortoise has walked only 11.1 m, then passes her.

Track along +x, 10 scene units = 100 m (1 unit = 10 m). Camera on -y.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
    from ep_h049 import tortoise
except ImportError:      # post.py imports this file outside Blender
    K = PR = tortoise = None

HIGHLIGHT = ["السلحفاة", "بمئة", "قليلا", "جديد", "أبدا", "زينون", "ألفي", "تصغر", "الأوقات", "محدود", "بعشر",
             "عشر", "يسبقها", "الثلج"]

TRACK = {"bg": "grad:9ad8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
WARM = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}
SNOW = {"bg": "grad:9fc8f0:eef6ff", "clouds": False, "vignette": 0.25}
X0 = -6.0           # runner start; the tortoise starts at X0 + 10


def track(S):
    K.box("track", (4, 0, -0.1), (60, 5, 0.2), "clay")
    K.box("grass", (4, 0, -0.25), (120, 60, 0.2), "green")
    lines = [K.box("ln%d" % sy, (4, sy, 0.01), (60, 0.07, 0.02), "white") for sy in (-1.4, 1.4)]
    K.join(lines, "lanes")
    ticks = [K.box("tk%d" % k, (X0 + k, -1.9, 0.02), (0.06, 0.6, 0.02), "white") for k in range(0, 25)]
    K.join(ticks, "ticks")


def racers(S):
    S.run = K.Bean("runner", (X0, 0.7, 0), body="red", h=1.3, rot=math.radians(90))
    S.tt = tortoise("tort", (X0 + 10, -0.7, 0), s=0.8, rot=math.radians(90))


def runner_at(S, x, t, moving):
    S.run.root.location = (x, 0.7, 0)
    S.run.pose(t, hop=0.3 if moving else 0.0, arms_fwd=(0.8, -0.8) if moving else (0, 0), lean=0.2 if moving else 0)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b0(S):
        track(S)
        racers(S)
        S.flag = K.box("ghost", (0, -0.7, 0.6), (0.08, 0.08, 1.2), "yellow")
        S.anchors.update(tort=(X0 + 10, 0, 1.4), runner=(X0, 0, 2.4))

    # ---------------- the race: each time he reaches her spot she has moved on ----------------
    def a0(S, u, lt, t):
        xr, xt = X0, X0 + 10.0
        mov = False
        if t >= T.l0(2):
            f = K.seg(t, T.w(2, 1), T.w(2, 4))
            xr = X0 + 10.0 * K.ease(f)
            xt = X0 + 10.0 + 1.0 * f
            mov = 0 < f < 1
        if t >= T.l0(3):
            g = K.seg(t, T.w(3, 1), T.w(3, 5))
            xr = X0 + 10.0 + 1.0 * K.ease(g)
            xt = X0 + 11.0 + 0.1 * g
            mov = 0 < g < 1
        runner_at(S, xr, t, mov)
        S.tt.location = (xt, -0.7, 0)
        S.flag.location = (X0 + 10.0 if t < T.l0(3) else X0 + 11.0, -0.7, 0.6)
        K.hide(S.flag, t < T.l0(2))
        cx = (xr + xt) / 2.0
        K.cam_orbit((cx + 0.6, -0.3, 0.6), 17.0, 60 - 6 * u, 20, 28)
    add(0.0, b0, a0, "race", TRACK)

    def ap(S, u, lt, t):
        runner_at(S, X0 + 11.0, t, False)
        S.tt.location = (X0 + 11.1, -0.7, 0)
        K.hide(S.flag, True)
        K.cam_orbit((X0 + 11.0, 0, 0.9), 11.5, 20 + 40 * u, 14, 28)
    add(T.l0(5), b0, ap, "pause", DARK)

    # ---------------- Zeno, more than two thousand years ago ----------------
    def b1(S):
        K.box("floorz", (0, 0, -0.1), (20, 14, 0.2), "stone")
        for k, x in enumerate((-3.6, 3.6)):
            K.cyl("col%d" % k, (x, 1.2, 2.4), 0.45, 4.8, "cream", verts=20)
            K.box("cap%d" % k, (x, 1.2, 4.9), (1.3, 1.3, 0.3), "cream")
        K.box("lintel", (0, 1.2, 5.2), (9.0, 1.4, 0.5), "cream")
        S.zeno = K.Bean("zeno", (0, 0, 0), body="white", h=1.6, beard=True)
        S.kids = [K.Bean("st%d" % k, (-2.4 + 4.8 * k, -2.2, 0), body=("orange", "teal")[k], h=1.0,
                         rot=math.radians(180)) for k in range(2)]
        S.anchors.update(zeno=(0, 0, 3.0))

    def a1(S, u, lt, t):
        S.zeno.pose(t, talk=0.6, arms=(0.8, 0.3), brow=0.5)
        for k, b in enumerate(S.kids):
            b.pose(t + k, brow=-0.8 if t >= T.l0(7) else 0.0, look=(0.0, 0.5))
        K.cam_orbit((0, 0, 2.2), 13.0, -10 + 8 * u, 10, 28)
    add(T.l0(6), b1, a1, "zeno", WARM)

    # ---------------- the steps shrink, and so do their times: the total is finite ----------------
    def b2(S):
        track(S)
        S.segs, S.tbars = [], []
        x = X0
        lengths = [10.0, 1.0, 0.1, 0.01]
        cols = ("yellow", "orange", "pink", "purple")
        for k, ln in enumerate(lengths):
            S.segs.append(K.box("sg%d" % k, (x + ln / 2, -0.9, 0.08), (max(ln - 0.02, 0.02), 1.0, 0.16), cols[k]))
            x += ln
        tx = X0
        for k, ln in enumerate(lengths):
            S.tbars.append(K.box("tb%d" % k, (tx + ln / 2, 0.9, 0.08), (max(ln - 0.02, 0.02), 1.0, 0.16), cols[k]))
            tx += ln
        S.limit = K.join([K.box("limln", (X0 + 11.111, 0, 0.1), (0.07, 3.4, 0.1), "red"),
                          K.box("limp0", (X0 + 11.111, -1.75, 0.6), (0.07, 0.07, 1.2), "red"),
                          K.box("limp1", (X0 + 11.111, 1.75, 0.6), (0.07, 0.07, 1.2), "red"),
                          K.box("limtop", (X0 + 11.111, 0, 1.2), (0.07, 3.5, 0.07), "red")], "limit")
        S.anchors.update(dist=(X0 + 9.0, -0.9, 0.4), time=(X0 + 9.0, 0.9, 0.4), limit=(X0 + 11.1, 0, 1.6))

    def a2(S, u, lt, t):
        for k, sg in enumerate(S.segs):
            K.hide(sg, t < T.l0(8) + 0.5 * k)
        for k, tb in enumerate(S.tbars):
            K.hide(tb, t < T.l0(9) + 0.4 * k)
        K.hide(S.limit, t < T.l0(10))
        if t < T.l0(10):
            K.cam_orbit((X0 + 6.0, 0, 0.3), 17.0, 62 - 4 * u, 24, 28)
        else:
            f = K.ease(K.seg(t, T.l0(10), T.l0(10) + 1.0))
            K.cam_path(f, dict(target=(X0 + 6.0, 0, 0.3), dist=17.0, yaw=58, pitch=24, lens=28),
                       dict(target=(X0 + 10.8, 0, 0.4), dist=7.0, yaw=40, pitch=22, lens=28))
    add(T.l0(8), b2, a2, "shrink", TRACK)

    # ---------------- ten times faster: level after the tortoise walks 11 m, then he passes ----------------
    def a3(S, u, lt, t):
        f = K.seg(t, T.w(11, 2), T.l1(12))
        el = 14.0 * f          # seconds of race time
        xr = X0 + 1.0 * el
        xt = X0 + 10.0 + 0.1 * el
        runner_at(S, xr, t, 0 < f < 1)
        S.tt.location = (xt, -0.7, 0)
        K.hide(S.flag, True)
        K.cam_orbit(((xr + xt) / 2.0 + 0.6, -0.3, 0.6), 17.0, 60 - 6 * u, 20, 28)
    add(T.l0(11), b0, a3, "catch", TRACK)

    # ---------------- teaser: an igloo in the snow ----------------
    def bt(S):
        K.box("snow", (0, 0, -0.1), (80, 80, 0.2), "white")
        igloo(S, "ig", (0, 0, 0))

    def at(S, u, lt, t):
        K.cam_orbit((0, 0, 1.2), 11.0, -26 + 12 * u, 14, 28)
    add(T.w(13, 4), bt, at, "teaser", SNOW)
    return L


def igloo(S, name, loc, r=2.2, rows=6, tunnel=True, upto=None, face=-math.pi / 2):
    """dome of snow blocks laid in rings (a spiral in reality) with a low entrance tunnel toward -y.
    upto: number of blocks to show (for building it up); returns the list of blocks in laying order."""
    blocks = []
    for row in range(rows):
        ph = (row + 0.5) / rows * (math.pi / 2) * 0.96
        rr = r * math.cos(ph)
        z = r * math.sin(ph)
        n = max(3, int(2 * math.pi * rr / 0.9))
        for k in range(n):
            a = 2 * math.pi * (k + 0.5 * (row % 2)) / n
            if tunnel and row == 0 and math.cos(a - face) > 0.95:
                continue
            b = K.box("%s_b%d_%d" % (name, row, k), (loc[0] + rr * math.cos(a), loc[1] + rr * math.sin(a),
                                                       loc[2] + z),
                      (0.45, 2 * math.pi * rr / n * 0.94, r * (math.pi / 2) / rows * 0.92), "white",
                      rot=(0, -ph, a), bevel=0.03)
            blocks.append(b)
    cap = K.sphere(name + "_cap", (loc[0], loc[1], loc[2] + r * 0.98), 0.5, "white", scale=(1, 1, 0.5), seg=14,
                   rings=8)
    blocks.append(cap)
    if tunnel:
        tn = K.shell(name + "_tun", 0.7, 0.7, 1.6, 0.2, "white",
                     loc=(loc[0] + (r + 0.4) * math.cos(face), loc[1] + (r + 0.4) * math.sin(face), loc[2]),
                     rot=(math.pi / 2, 0, face + math.pi / 2), a0=0, a1=math.pi, seg=12)
        S.tunnel = tn
    S.blocks = blocks
    return blocks


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="العداء والسلحفاة", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="card", t0=T.w(1, 3), t1=T.l1(1) + 0.1, text="100 متر", anchor="tort", dy=-40, size=110, bg=W_)
    add(type="card", t0=T.w(2, 7), t1=T.l1(2) + 0.1, text="+10", anchor="tort", dy=-40, size=110, bg=G_)
    add(type="card", t0=T.w(3, 8), t1=T.l1(3) + 0.1, text="+1", anchor="tort", dy=-40, size=110, bg=G_)
    add(type="text", t0=T.l0(4), t1=T.l1(4) + 0.1, text="هل يلحق بها أبدا؟", x=0.5, y=0.12, size=100, fill=Y_)
    add(type="emoji", t0=T.l0(5), t1=T.l1(5) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="لغز زينون", anchor="zeno", dy=-40, size=100, bg=W_)
    add(type="card", t0=T.w(6, 5), t1=T.l1(6) + 0.1, text="أكثر من ألفي سنة", x=0.5, y=0.13, size=95, bg=Y_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="100، 10، 1، 0.1 ...", anchor="dist", dy=-60, size=90,
        bg=W_)
    add(type="card", t0=T.w(9, 1), t1=T.l1(9) + 0.1, text="الأوقات", anchor="time", dy=-60, size=100, bg=Y_)
    add(type="card", t0=T.w(10, 7), t1=T.l1(10) + 0.1, text="محدود", anchor="limit", dy=-60, size=115, bg=G_)
    add(type="card", t0=T.w(11, 12), t1=T.l1(11) + 0.1, text="11 مترا", anchor="tort", dy=-40, size=115, bg=Y_)
    add(type="card", t0=T.l0(12), t1=T.l1(12) + 0.1, text="يسبقها!", x=0.5, y=0.13, size=120, bg=G_)
    add(type="emoji", t0=T.l0(12), t1=T.l1(12) + 0.1, code="2705", x=0.5, y=0.24, size=120)
    add(type="card", t0=T.l0(13), t1=T.w(13, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(13, 4), t1=T.l1(13) + 0.6, text="بيت الثلج", x=0.5, y=0.14, size=92, bg=W_)
    return O


def sfx(T):
    return [("tick", 0.1), ("pop", T.w(1, 3)), ("whoosh", T.w(2, 1), -8), ("pop", T.w(2, 7)),
            ("whoosh", T.w(3, 1), -8), ("pop", T.w(3, 8)), ("pop", T.l0(4)), ("sting", T.l0(5)),
            ("stamp", T.l0(6)), ("pop", T.w(6, 5)), ("groan", T.l0(7), -10), ("pop", T.w(8, 2)), ("pop", T.w(9, 1)),
            ("ding", T.w(10, 7)), ("whoosh", T.w(11, 2), -6), ("ding", T.w(11, 12)), ("ding", T.l0(12)),
            ("ding", T.l0(13)), ("whoosh", T.w(13, 4), -6)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before 'but the distances shrink'; lift as he passes her."""
    return [("muffle", T.l0(5), T.l1(5)), ("cut", T.l0(8) - 0.5, T.l0(8)), ("lift", T.l0(12), T.l1(12))]
