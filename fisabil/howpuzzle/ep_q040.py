"""FS-Q040 «لغز القطعتين النقديتين» — coin rotation paradox.

Roll a coin without slipping round a fixed coin of the same size and it turns twice, not once: rolling along an
arc as long as its own circumference gives one turn, and going once round a circle adds one more turn (as a
walker who circles a table while facing it turns once). The same counting makes the Earth spin one extra time
per year relative to the stars (sidereal vs solar days).

Front view, coins standing in the x-z plane, camera on -y.
"""
import math

try:
    import kit3d as K
    import props as PR
    from ep_h040 import coins, roll_coin
except ImportError:      # post.py imports this file outside Blender
    K = PR = coins = roll_coin = None

HIGHLIGHT = ["متساويتان", "تدحرج", "متلاصقتين", "دورات", "مره", "مرتين", "الدحرجه", "دائره", "طاوله",
             "دار", "الأرض", "بالنجوم", "البتراء"]

FELT = {"bg": "grad:1c5a3c:0c2a1c", "clouds": False, "vignette": 0.35}
SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
SPACE = {"bg": "grad:05060f:1a1040", "clouds": False, "vignette": 0.4}
DESERT = {"bg": "grad:ffd7a0:ff9e6e", "clouds": False, "vignette": 0.2}
RC = 1.3


def table_felt():
    K.box("felt", (0, 0.4, 0), (30, 0.2, 30), "green")


def turn_count(f2):
    """number of full turns done after f2 (rotation angle / 2pi)."""
    return int(f2 + 1e-6)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- the two coins: one trip round, the mark turns twice ----------------
    def b0(S):
        table_felt()
        coins(S, 0.0, 0.0, RC)
        S.trail = [K.sphere("tr%d" % k, (2 * RC * math.sin(2 * math.pi * k / 40), -0.2,
                                         2 * RC * math.cos(2 * math.pi * k / 40)), 0.06, "white", seg=8, rings=6)
                   for k in range(40)]
        S.anchors.update(pair=(0, 0, 3.6 * RC), mark=(0, 0, 3.0 * RC))

    def a0(S, u, lt, t):
        if t < T.l0(1):
            f = 0.0
        elif t < T.l1(3):
            f = K.ease(K.seg(t, T.l0(1), T.l1(3)))
        elif t < T.l0(6):
            f = 0.0
        else:
            f = K.ease(K.seg(t, T.l0(6), T.l1(6) + 0.2))
        roll_coin(S, f)
        for k, d in enumerate(S.trail):
            K.hide(d, not (t >= T.l0(1) and k / 40.0 <= f + 1e-6))
        K.cam_orbit((0, 0, 0.4), 21.0, -6 + 4 * u, 4, 28)
    add(0.0, b0, a0, "coins", FELT)

    # ---------------- unrolled: rolling along its own length gives one turn ----------------
    def b1(S):
        table_felt()
        L_ = 2 * math.pi * RC
        K.box("strip", (0, 0.0, -0.1), (L_, 0.4, 0.2), "orange")
        S.c = K.empty("roller", (0, 0, RC))
        K.cyl("rollerd", (0, 0, 0), RC, 0.22, "yellow", rot=(math.pi / 2, 0, 0), parent=S.c, verts=40)
        K.box("rollerm", (0, -0.13, 0.55 * RC), (0.18, 0.04, 0.7 * RC), "red", parent=S.c)
        S.L = L_
        S.anchors.update(strip=(0, 0, 3.2 * RC))

    def a1(S, u, lt, t):
        f = K.ease(K.seg(t, T.w(7, 1), T.l1(7)))
        S.c.location = (-S.L / 2 + S.L * f, 0, RC)
        S.c.rotation_euler = (0, 2 * math.pi * f, 0)
        K.cam_orbit((0, 0, 1.2), 24.0, -4, 4, 28)
    add(T.l0(7), b1, a1, "unroll", FELT)

    # ---------------- going round the circle adds a turn: slide without rolling ----------------
    def b2(S):
        table_felt()
        coins(S, 0.0, 0.0, RC)
        S.anchors.update(pair=(0, 0, 3.6 * RC))

    def a2(S, u, lt, t):
        f = K.ease(K.seg(t, T.w(8, 1), T.l1(8)))
        a = 2 * math.pi * f
        S.c1.location = (2 * RC * math.sin(a), 0, 2 * RC * math.cos(a))
        S.c1.rotation_euler = (0, a, 0)          # mark keeps pointing away from the centre: one turn
        K.cam_orbit((0, 0, 0.4), 21.0, 4 - 4 * u, 4, 28)
    add(T.l0(8), b2, a2, "slide", FELT)

    # ---------------- walking round a table, facing it ----------------
    def b3(S):
        K.box("floor", (0, 0, -0.1), (30, 30, 0.2), "wood_d")
        K.cyl("table", (0, 0, 0.85), 1.4, 0.12, "wood", verts=40)
        K.cyl("leg", (0, 0, 0.42), 0.15, 0.84, "wood_d", verts=12)
        S.bean = K.Bean("walker", (0, -2.6, 0), body="orange", h=1.2, rot=math.pi)
        S.dir = PR.arrow3d("face", (0, 0, 1.0), (0, 0.9, 1.0), "red", r=0.07, head=0.25)
        S.dir.parent = S.bean.root
        S.anchors.update(table=(0, 0, 2.6))

    def a3(S, u, lt, t):
        f = K.ease(K.seg(t, T.w(9, 1), T.l1(10)))
        a = 2 * math.pi * f
        S.bean.root.location = (2.6 * math.sin(a), -2.6 * math.cos(a), 0)
        S.bean.root.rotation_euler = (0, 0, math.pi + a)
        S.bean.pose(t, hop=0.12 if 0 < f < 1 else 0.0, arms=(0.3, 0.3))
        K.cam_orbit((0, 0, 0.6), 16.5, -10 + 10 * u, 68, 28)
    add(T.l0(9), b3, a3, "table", SOFT)

    # ---------------- the Earth: more turns than days, counted against the stars ----------------
    def b4(S):
        K.sphere("sun", (0, 0, 0), 1.4, "yellow", seg=24, rings=16)
        S.earth = K.empty("earth", (0, 0, 0))
        K.sphere("earthb", (0, 0, 0), 0.7, "blue", parent=S.earth, seg=20, rings=12)
        K.sphere("land", (0.3, -0.3, 0.3), 0.42, "green", parent=S.earth, seg=14, rings=8)
        PR.arrow3d("pin", (0, 0, 0), (1.25, 0, 0), "red", r=0.06, head=0.22).parent = S.earth
        orbit = [K.sphere("orb%d" % k, (5.0 * math.cos(2 * math.pi * k / 48), 5.0 * math.sin(2 * math.pi * k / 48), 0),
                          0.05, "white", seg=6, rings=4) for k in range(48)]
        K.join(orbit, "orbit")
        stars = [K.sphere("st%d" % k, (30.0 + 4 * math.sin(k), -6 + 1.3 * k, -4 + 3 * math.cos(2 * k)), 0.18,
                          "white", seg=6, rings=4) for k in range(10)]
        K.join(stars, "stars")
        S.anchors.update(earth=(5.0, 0, 1.6), sun=(0, 0, 2.2))

    def a4(S, u, lt, t):
        b = 2 * math.pi * 0.12 * (t - T.l0(11))
        S.earth.location = (5.0 * math.cos(b), 5.0 * math.sin(b), 0)
        S.earth.rotation_euler = (0, 0, 3.0 * (t - T.l0(11)))
        K.cam_orbit((0.0, 0, 0.0), 25.0, -20 + 10 * u, 50, 28)
    add(T.l0(11), b4, a4, "earth", SPACE)

    # ---------------- teaser: a facade cut in the cliff ----------------
    def bt(S):
        khazneh(S)

    def at(S, u, lt, t):
        K.cam_orbit((0, 0, 14.0), 52.0 - 4 * u, -14 + 8 * u, 6, 28)
    add(T.w(13, 4), bt, at, "teaser", DESERT)
    return L


def khazneh(S, depth=1.0, carved=1.0):
    """rose-rock cliff with a two-storey temple facade carved into it (Al-Khazneh, Petra; ~40 m tall).
    carved = 0..1 reveals the facade from the top down (top-down carving)."""
    K.box("cliff", (0, 2.6, 12.0), (34, 4.0, 30), "clay")
    K.box("cliff_l", (-13, -1.2, 12.0), (8, 4.0, 30), "brick")
    K.box("cliff_r", (13, -1.2, 12.0), (8, 4.0, 30), "brick")
    K.box("ground", (0, -10, -0.2), (60, 30, 0.4), "sand")
    S.facade = []
    parts = []
    # lower storey: 6 columns, pediment; upper storey: tholos with two half-pediments, urn on top
    for k in range(6):
        x = -6.0 + 2.4 * k
        parts.append(K.cyl("col%d" % k, (x, -0.6, 6.0), 0.5, 12.0, "stone", verts=16))
    parts.append(K.box("lintel", (0, -0.6, 12.6), (15.0, 1.4, 1.2), "stone"))
    parts.append(K.poly_prism("ped", [(-7.5, 13.2), (7.5, 13.2), (0, 16.4)], 1.2, "stone", loc=(0, -0.0, 0),
                              rot=(math.pi / 2, 0, 0)))
    for k in range(5):
        x = -5.0 + 2.5 * k
        parts.append(K.cyl("ucol%d" % k, (x, -0.4, 22.0), 0.42, 9.0, "stone", verts=14))
    parts.append(K.cyl("tholos", (0, -0.2, 22.5), 2.2, 8.0, "stone", verts=24))
    parts.append(K.cyl("roof", (0, -0.2, 27.2), 2.6, 1.4, "stone", r2=0.8, verts=24))
    parts.append(K.sphere("urn", (0, -0.2, 28.6), 0.9, "stone", scale=(1, 1, 1.3), seg=14, rings=10))
    parts.append(K.box("door", (0, -0.2, 4.0), (3.0, 0.6, 7.5), "ink"))
    S.facade = parts
    S.anchors.update(facade=(0, 0, 30.5), top=(0, 0, 28.0), door=(0, 0, 4.0))
    return parts


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R_, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="كم دورة؟", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.l0(3), t1=T.l1(3) + 0.1, text="كم دورة؟", anchor="pair", dy=-60, size=110, bg=Y_)
    add(type="emoji", t0=T.l0(4), t1=T.l1(4) + 0.1, code="23f8", x=0.5, y=0.13, size=150)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="مرة؟", x=0.5, y=0.13, size=120, bg=W_)
    add(type="emoji", t0=T.l0(6), t1=T.w(6, 1), code="274c", x=0.5, y=0.24, size=130)
    for k, txt in ((1, "1"), (2, "2")):
        t0 = T.l0(6) + (T.l1(6) + 0.2 - T.l0(6)) * (k / 2.0) * 0.98
        add(type="card", t0=t0, t1=T.l1(6) + 0.5 if k == 2 else t0 + 0.8, text=txt, x=0.5, y=0.7,
            size=140, bg=G_ if k == 2 else W_, pop=True)
    add(type="card", t0=T.w(6, 1), t1=T.l1(6) + 0.1, text="مرتين", x=0.5, y=0.13, size=125, bg=G_)
    add(type="card", t0=T.w(7, 1), t1=T.l1(7) + 0.1, text="الدحرجة: دورة", anchor="strip", dy=-60, size=100, bg=W_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="الدائرة: دورة", anchor="pair", dy=-60, size=100, bg=B)
    add(type="card", t0=T.w(10, 3), t1=T.l1(10) + 0.1, text="دار دورة", anchor="table", dy=-60, size=110, bg=Y_)
    add(type="card", t0=T.w(11, 2), t1=T.l1(12) + 0.1, text="دورات الأرض > الأيام", x=0.5, y=0.13, size=90, bg=W_)
    add(type="card", t0=T.l0(13), t1=T.w(13, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(13, 4), t1=T.l1(13) + 0.6, text="غدا: البتراء", x=0.5, y=0.14, size=110, bg=W_)
    return O


def sfx(T):
    return [("coins", 0.1, -6), ("whoosh", T.l0(1), -10), ("tick", T.l1(3)), ("sting", T.l0(4)), ("stamp", T.w(5, 3)),
            ("ding", T.l0(6) + (T.l1(6) + 0.2 - T.l0(6)) * 0.49), ("ding", T.l1(6)), ("whoosh", T.w(7, 1), -8),
            ("whoosh", T.w(8, 1), -8), ("pop", T.w(9, 1)), ("ding", T.w(10, 3)), ("riser", T.l0(11), -10),
            ("ding", T.l0(13)), ("whoosh", T.w(13, 4), -6)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before 'twice!'; lift on the Earth."""
    return [("muffle", T.l0(4), T.l1(4)), ("cut", T.l1(5), T.l0(6)), ("lift", T.l0(11), T.l1(12))]
