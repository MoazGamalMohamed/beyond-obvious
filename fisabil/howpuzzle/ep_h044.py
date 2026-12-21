"""FS-H044 «كيف ينقذون المطار الذي يغرق» — Kansai International Airport.

Kansai sits on a man-made island filled into Osaka Bay (rock and soil dumped on the sea floor). Beneath the fill lies
soft marine clay that keeps squeezing out water, so the island keeps settling (more than three storeys since 1994).
The danger is uneven settlement: a building whose columns sink by different amounts tilts and cracks. The terminal
stands on columns fitted with hydraulic jacks; gauges measure the sinking of each column, and when one sinks the
jacks lift it back and steel plates are slid under it. The seawalls round the island have been raised against waves.

Side views: x to the right, z up, camera on -y.
"""
import math

try:
    import kit3d as K
    import props as PR
    from ep_q043 import kansai
except ImportError:      # post.py imports this file outside Blender
    K = PR = kansai = None

HIGHLIGHT = ["جزيرة", "كانساي", "الصخور", "طين", "تهبط", "طوابق", "يميل", "ويتشقق", "الرافعات", "القياس",
             "رفعوه", "صفائح", "الحديد", "الأسوار", "الأمواج"]

SEA = {"bg": "grad:9ad8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
CUT = {"bg": "grad:bfe6ff:fff3d6", "clouds": False, "vignette": 0.2}
POOL = {"bg": "grad:d8f4ff:fff6e0", "clouds": False, "vignette": 0.2}

COLX = (-3.0, -1.0, 1.0, 3.0)      # terminal columns (wide shots)
SINKW = (0.25, 0.5, 0.85, 1.3)     # uneven settlement weights of the four columns


def terminal(S, fixed):
    """a terminal block on four columns standing on four ground footings; returns nothing, fills S."""
    K.box("bg_ground", (0, 1.5, -2.0), (40, 1.0, 4.0), "sand_d")
    S.foot, S.cols, S.stack = [], [], []
    for i, x in enumerate(COLX):
        S.foot.append(K.box("foot%d" % i, (x, 0, -0.5), (1.9, 2.0, 1.0), "sand"))
        S.cols.append(K.cyl("col%d" % i, (x, 0, 1.5), 0.28, 3.0, "concrete", verts=16))
        if fixed:
            S.stack.append(K.box("plates%d" % i, (x, 0, 0), (0.9, 0.9, 1.0), "conc_d"))
    S.bld = K.empty("bld", (COLX[0], 0, 3.0))
    K.box("bld_body", (3.0, 0, 1.2), (8.0, 2.4, 2.4), "white", parent=S.bld)
    K.box("bld_roof", (3.0, 0, 2.5), (8.4, 2.6, 0.25), "grey", parent=S.bld)
    win = [K.box("bw%d" % k, (0.6 + 0.8 * k, -1.21, 1.3), (0.5, 0.02, 0.9), "glass", parent=S.bld) for k in range(7)]
    K.join(win, "bld_windows")
    cr = []
    pts = [(5.2, 2.4), (5.6, 1.9), (5.1, 1.4), (5.7, 0.9), (5.3, 0.2)]
    for k in range(len(pts) - 1):
        a, b = pts[k], pts[k + 1]
        cr.append(K.cyl_between("crack%d" % k, (a[0], -1.25, a[1]), (b[0], -1.25, b[1]), 0.06, "ink", parent=S.bld))
    S.crack = K.join(cr, "crack")
    S.anchors.update(bld=(0, 0, 6.2))


def set_terminal(S, sink, fixed, crack):
    """sink: overall settlement (m of scene); fixed: columns kept level by jacks and plates."""
    tops = []
    for i, x in enumerate(COLX):
        d = sink * SINKW[i]
        S.foot[i].location = (x, 0, -0.5 - d)
        if fixed:
            S.stack[i].location = (x, 0, -d / 2)
            S.stack[i].scale = (1, 1, max(0.01, d))
            top = 3.0
        else:
            top = 3.0 - d
        S.cols[i].location = (x, 0, top - 1.5)
        tops.append(top)
    ang = math.atan2(tops[-1] - tops[0], COLX[-1] - COLX[0])
    S.bld.location = (COLX[0], 0, tops[0])
    S.bld.rotation_euler = (0, -ang, 0)
    if S.crack:
        K.hide(S.crack, not crack)


def pool_boat(S):
    """a garden pool with a small boat carrying a heavy stone (teaser of FS-Q044); water surface z = 0."""
    K.box("pool_floor", (0, 0, -3.1), (12, 7, 0.2), "white")
    walls = [K.box("pw0", (0, 3.6, -1.2), (12.4, 0.4, 4.0), "white"), K.box("pw1", (0, -3.6, -1.2), (12.4, 0.4, 4.0), "white"),
             K.box("pw2", (6.1, 0, -1.2), (0.4, 7.6, 4.0), "white"), K.box("pw3", (-6.1, 0, -1.2), (0.4, 7.6, 4.0), "white")]
    K.join(walls, "pool_walls")
    S.water = K.box("pool_water", (0, 0, -1.5), (11.8, 6.8, 3.0), "water")
    S.boat = K.empty("boat", (0, 0, 0))
    K.poly_prism("hull", [(-1.0, -0.45), (1.0, -0.45), (1.45, 0.3), (-1.45, 0.3)], 1.3, "wood", parent=S.boat)
    K.box("deck", (0, 0, 0.31), (2.5, 1.1, 0.04), "wood_d", parent=S.boat)
    S.stone = K.sphere("stone", (0, 0, 0.62), 0.38, "rockbed", parent=S.boat, scale=(1.15, 1.0, 0.85))
    S.anchors.update(pool=(0, 0, 2.2))


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- the island airport ----------------
    def b0(S):
        kansai(S)
        S.anchors.update(isl=(0, 0, 2.0))

    def a0(S, u, lt, t):
        K.cam_orbit((0, 0, 0.0), 44.0 - 3 * u, 80 - 8 * u, 32, 28)
    add(0.0, b0, a0, "island", SEA)

    # ---------------- cross-section: fill on soft clay ----------------
    def b1(S):
        K.box("sea_back", (0, 2.0, -4.0), (60, 1.0, 8.0), "water")
        K.box("bedrock", (0, 0, -15.0), (60, 4.0, 6.0), "rockbed")
        S.clay = K.box("clay", (0, 0, -9.5), (60, 3.0, 5.0), "clay")
        S.fill = K.empty("fill", (0, 0, 0))
        S.fill_body = K.poly_prism("fill_body", [(-5.5, -7.0), (5.5, -7.0), (3.8, 1.2), (-3.8, 1.2)], 2.4, "rock",
                                   loc=(0, 0, 0), parent=S.fill)
        S.fill_top = K.box("fill_top", (0, 0, 1.3), (7.4, 2.4, 0.2), "sand", parent=S.fill)
        # rock chunks falling from a barge while filling
        S.barge = K.box("barge", (0, -0.2, 0.3), (4.0, 2.0, 0.6), "dark")
        S.chunks = [K.sphere("chunk%d" % k, (0, 0, 0), 0.35, "rock", seg=8, rings=5) for k in range(6)]
        S.ref = K.box("old_level", (0, -1.4, 1.4), (9.0, 0.05, 0.08), "white")
        S.floors = [K.box("floor%d" % k, (5.6, -1.3, 0), (1.6, 0.3, 0.62), "white") for k in range(3)]
        S.anchors.update(top=(5.6, 0, 1.4), bot=(5.6, 0, 1.4), clayc=(0, 0, -6.4), cut=(0, 0, 4.5))

    def a1(S, u, lt, t):
        grow = K.ease(K.seg(t, T.l0(2), T.l1(2)))
        sink = 2.0 * K.ease(K.seg(t, T.l0(4), T.l1(5) - 0.4))
        S.fill.scale = (1, 1, 1)
        S.fill.location = (0, 0, -8.2 * (1 - grow) - sink)
        K.hide(S.fill_body, grow < 0.02)
        K.hide(S.fill_top, grow < 0.95)
        K.hide(S.barge, t > T.l1(2) + 0.2)
        for k, c in enumerate(S.chunks):
            ph = (t * 0.9 + k / 6.0) % 1.0
            c.location = (-1.2 + 0.5 * k, -0.2, 0.2 - 7.0 * ph * ph)
            K.hide(c, not (T.l0(2) <= t < T.l1(2)))
        # soft clay: squashed under the load while the island sinks
        wob = 0.03 * math.sin(7 * t) if T.l0(3) <= t < T.l1(3) else 0.0
        S.clay.scale = (1, 1, 1 + wob - 0.08 * sink / 2.0)
        S.clay.location = (0, 0, -9.5 - 0.2 * sink)
        top = 1.4 - sink
        S.anchors.update(bot=(5.6, 0, top))
        K.hide(S.ref, t < T.l0(4))
        for k, f in enumerate(S.floors):
            f.location = (5.6, -1.3, top + 0.33 + 0.66 * k)
            K.hide(f, t < T.w(5, 4) + 0.15 * k)
        K.cam_orbit((0, 0, -3.5), 30.0, -4 + 4 * u, 6, 28)
    add(T.l0(2), b1, a1, "fill", CUT)

    # ---------------- uneven sinking: the building tilts and cracks ----------------
    def b2(S):
        terminal(S, False)

    def a2(S, u, lt, t):
        sink = 1.2 * K.ease(K.seg(t, T.l0(6), T.l1(7)))
        set_terminal(S, sink, False, t >= T.w(7, 2))
        K.cam_orbit((0, 0, 1.6), 24.0, -10 + 6 * u, 8, 28)
    add(T.l0(6), b2, a2, "tilt", CUT)

    # ---------------- one column: gauge, jacks and steel plates ----------------
    def b3(S):
        K.box("ground_back", (0, 2.5, -3.0), (30, 1.0, 6.0), "sand_d")
        S.footing = K.box("footing", (0, 0, -1.0), (5.0, 2.4, 2.0), "sand")
        S.ped = K.box("pedestal", (0, 0, 0.5), (1.0, 1.0, 1.0), "conc_d")
        S.colm = K.empty("column", (0, 0, 1.0))
        K.box("cap", (0, 0, 0.2), (3.0, 1.4, 0.4), "concrete", parent=S.colm)
        K.cyl("shaft", (0, 0, 3.4), 0.55, 6.0, "concrete", parent=S.colm, verts=20)
        S.gauge = K.box("gauge", (0.75, -0.3, 2.2), (0.4, 0.3, 0.6), "navy", parent=S.colm)
        S.led_r = K.sphere("led_r", (0.75, -0.48, 2.35), 0.1, "red", parent=S.colm, seg=10, rings=6)
        S.led_g = K.sphere("led_g", (0.75, -0.48, 2.35), 0.1, "lime", parent=S.colm, seg=10, rings=6)
        S.jacks = []
        for sd in (-1, 1):
            body = K.cyl("jack%d" % sd, (1.05 * sd, 0, 0.25), 0.32, 0.5, "yellow", verts=16)
            pis = K.cyl("piston%d" % sd, (1.05 * sd, 0, 0.75), 0.17, 1.0, "grey", verts=12)
            S.jacks.append((body, pis, sd))
        S.plates = [K.box("plate%d" % k, (0, 0, 0), (1.0, 1.1, 0.17), "grey") for k in range(3)]
        S.level = K.box("level", (0, 1.0, 1.0), (6.5, 0.05, 0.06), "lime")
        S.anchors.update(gauge=(0.75, 0, 3.0), jack=(1.05, 0, 0.5), plates=(0, 0, 0.6), colm=(0, 0, 7.0))

    def a3(S, u, lt, t):
        d = 0.6 * K.ease(K.seg(t, T.w(10, 2), T.l1(10)))
        lift = K.ease(K.seg(t, T.w(11, 3), T.l1(11)))
        cap = 1.0 - d + d * lift
        S.footing.location = (0, 0, -1.0 - d)
        S.ped.location = (0, 0, 0.5 - d)
        S.colm.location = (0, 0, cap)
        jk = K.back_out(K.seg(t, T.w(9, 4) - 0.2, T.w(9, 4) + 0.4))
        for body, pis, sd in S.jacks:
            body.location = (1.05 * sd, 0, 0.25 - d)
            ln = max(0.05, cap - (0.5 - d))
            pis.location = (1.05 * sd, 0, 0.5 - d + ln / 2)
            pis.scale = (1, 1, ln)
            for o in (body, pis):
                o.scale = (jk, jk, pis.scale[2] if o is pis else jk)
                K.hide(o, jk < 0.02)
        # gauge: red while the column is below its level, green once it is back
        on = t >= T.l0(10)
        low = (1.0 - cap) > 0.08
        blink = math.sin(10 * t) > -0.3
        K.hide(S.gauge, not on)
        K.hide(S.led_r, not (on and low and blink))
        K.hide(S.led_g, not (on and not low))
        K.hide(S.level, t < T.l0(10))
        for k, p in enumerate(S.plates):
            f = K.ease(K.seg(t, T.l0(12) + 0.35 * k, T.l0(12) + 0.35 * k + 0.7))
            p.location = (5.0 * (1 - f), 0, 0.4 - d + 0.1 + 0.2 * k + 0.0)
            K.hide(p, f <= 0.0)
        K.cam_orbit((0, 0, 1.8), 14.5, -16 + 10 * u, 10, 28)
    add(T.l0(9), b3, a3, "column", CUT)

    # ---------------- all columns kept level ----------------
    def b4(S):
        terminal(S, True)

    def a4(S, u, lt, t):
        sink = 1.2 * K.ease(K.seg(t, T.l0(13), T.l1(13)))
        set_terminal(S, sink, True, False)
        K.cam_orbit((0, 0, 1.6), 24.0, -10 + 6 * u, 8, 28)
    add(T.l0(13), b4, a4, "level", CUT)

    # ---------------- raised seawalls ----------------
    def b5(S):
        kansai(S)
        S.walls = []
        for nm, loc, size in (("wN", (0, 5.25, 0), (30.8, 0.5, 1.0)), ("wS", (0, -5.25, 0), (30.8, 0.5, 1.0)),
                              ("wE", (15.25, 0, 0), (0.5, 11.0, 1.0)), ("wW", (-15.25, 0, 0), (0.5, 11.0, 1.0))):
            S.walls.append(K.box(nm, loc, size, "conc_d"))
        S.foam = [K.sphere("foam%d" % k, (-12 + 3 * k, -5.9, 0.1), 0.5, "white", seg=10, rings=6,
                           scale=(1.6, 0.6, 0.5)) for k in range(9)]
        S.anchors.update(wall=(0, -5.25, 2.8))

    def a5(S, u, lt, t):
        h = 0.5 + 1.4 * K.ease(K.seg(t, T.w(14, 1), T.w(14, 3)))
        for w in S.walls:
            w.scale = (1, 1, h)
            w.location = (w.location[0], w.location[1], -0.2 + 0.5 * h)
        for k, f in enumerate(S.foam):
            ph = (t * 0.8 + 0.37 * k) % 1.0
            s = math.sin(math.pi * ph)
            f.scale = (1.6 * s + 0.05, 0.6 * s + 0.05, 0.6 * s + 0.05)
            f.location = (-12 + 3 * k, -5.7 - 0.6 * (1 - ph), 0.1 + 0.4 * s)
        K.cam_orbit((0, 0, 0.0), 42.0, 62 - 6 * u, 30, 28)
    add(T.l0(14), b5, a5, "walls", SEA)

    # ---------------- teaser: a boat with a stone in a pool ----------------
    def bt(S):
        pool_boat(S)

    def at(S, u, lt, t):
        S.boat.location = (0, 0, 0.05 * math.sin(2 * t))
        K.cam_orbit((0, 0, -0.3), 13.0 - 1.0 * u, -14 + 6 * u, 58, 28)
    add(T.w(15, 4), bt, at, "teaser", POOL)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R_, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 3), text="الجزيرة تهبط", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="card", t0=T.w(0, 3), t1=T.l1(0) + 0.1, text="جزيرة صنعها الإنسان", x=0.5, y=0.12, size=90, bg=W_)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="مطار كانساي", x=0.5, y=0.12, size=110, bg=Y_)
    add(type="card", t0=T.w(1, 4), t1=T.l1(1) + 0.1, text="اليابان", x=0.5, y=0.21, size=95, bg=W_)
    add(type="card", t0=T.w(2, 4), t1=T.l1(2) + 0.1, text="الصخور والتراب", x=0.5, y=0.1, size=100, bg=W_)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="طين القاع", anchor="clayc", dy=0, size=110, bg=Y_)
    add(type="ruler", t0=T.w(5, 2), t1=T.l1(5) + 0.1, top="top", bot="bot", text="أكثر من ثلاثة طوابق", tdx=-330,
        size=82)
    add(type="card", t0=T.w(6, 5), t1=T.l1(6) + 0.1, text="أسرع", x=0.5, y=0.12, size=110, bg=R_)
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="يميل ويتشقق", x=0.5, y=0.12, size=105, bg=R_)
    add(type="card", t0=T.l0(8), t1=T.l1(8) + 0.1, text="فماذا فعلوا؟", x=0.5, y=0.12, size=110, bg=Y_)
    add(type="card", t0=T.w(9, 4), t1=T.l1(9) + 0.1, text="الرافعات", anchor="jack", dy=170, size=105, bg=Y_)
    add(type="card", t0=T.w(10, 1), t1=T.l1(10) + 0.1, text="أجهزة القياس", x=0.5, y=0.1, size=100, bg=W_)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="رفعوه", x=0.5, y=0.1, size=115, bg=G_)
    add(type="card", t0=T.w(12, 3), t1=T.l1(12) + 0.1, text="صفائح الحديد", x=0.5, y=0.1, size=105, bg=Y_)
    add(type="card", t0=T.w(13, 2), t1=T.l1(13) + 0.1, text="لا يميل المبنى", x=0.5, y=0.12, size=100, bg=G_)
    add(type="card", t0=T.w(14, 1), t1=T.l1(14) + 0.1, text="الأسوار", x=0.5, y=0.12, size=115, bg=W_)
    add(type="card", t0=T.l0(15), t1=T.w(15, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(15, 4), t1=T.l1(15) + 0.6, text="غدا: القارب والحجر", x=0.5, y=0.14, size=95, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -8), ("pop", T.w(1, 1)), ("splash", T.l0(2) + 0.3, -6), ("pour", T.l0(2) + 0.6, -10),
            ("groan", T.w(3, 2), -10), ("rumble", T.l0(4), -8), ("stamp", T.w(5, 4)), ("groan", T.l0(7), -8),
            ("clang", T.w(7, 2), -6), ("pop", T.l0(8)), ("clang", T.w(9, 4), -6), ("tick", T.l0(10)),
            ("tick", T.l0(10) + 0.5), ("pump", T.w(11, 3), -6), ("clang", T.l0(12) + 0.7, -8),
            ("clang", T.l0(12) + 1.4, -8), ("ding", T.w(13, 2)), ("splash", T.w(14, 4), -6), ("ding", T.l0(15)),
            ("whoosh", T.w(15, 4), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled while the building cracks, cut before 'what did they do', lift when it stays level."""
    return [("muffle", T.l0(6), T.l1(7)), ("cut", T.l1(7), T.l0(9)), ("lift", T.l0(13), T.l1(13))]
