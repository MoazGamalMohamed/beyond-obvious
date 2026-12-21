"""FS-H022 «كيف تغوص الغواصة ثم تطفو؟» — ballast tanks.

Main ballast tanks sit between the outer hull and the pressure hull. Empty (full of air) the boat floats like a
ship. To dive, vents at the top of the tanks open, air escapes and sea water floods in through the open grates at
the bottom: the boat gets heavier than the water it displaces and sinks. Banks of compressed-air bottles inside
blow the water back out to surface. Small trim tanks are adjusted to hold a depth (neutral buoyancy), as a fish
does with its swim bladder. Water pressure grows ~1 atmosphere per 10 m, so the pressure hull is thick steel and
round (a circle/cylinder spreads the load evenly as compression).

Cross-section scene: side view (camera on -y), x along the boat, z up, sea surface at z = 0.
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["تغوص", "تطفو", "خزانات", "فارغة", "الصمامات", "وزنها", "المضغوط", "خارج", "بدقة", "السمكة",
             "الهواء", "بقوة", "بالفولاذ", "مستديرا", "العقربان"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
SKY = {"bg": "grad:9ad8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
DEEP = {"bg": "grad:0e5a8a:04142e", "clouds": False, "vignette": 0.4}
SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}

LH, HH = 4.0, 1.55          # outer hull half-length (straight part ends) and half-height
IL, IH = 2.5, 1.0         # pressure hull
TX0, TX1 = 2.7, 4.9        # ballast tank x range (each end), inside the outer hull ends
FLOAT_Z, DEEP_Z = -0.9, -9.0


def capsule(hl, hh, n=14):
    """side outline of a capsule: straight part +-hl, round ends of radius hh."""
    pts = []
    for k in range(n + 1):
        a = -math.pi / 2 + math.pi * k / n
        pts.append((hl + hh * math.cos(a), hh * math.sin(a)))
    for k in range(n + 1):
        a = math.pi / 2 + math.pi * k / n
        pts.append((-hl + hh * math.cos(a), hh * math.sin(a)))
    return pts


def section(S):
    """the boat in cut-away, built round an empty S.boat so it can rise and sink."""
    S.boat = K.empty("boat", (0, 0, FLOAT_Z))
    K.poly_prism("outer", capsule(LH, HH), 0.5, "yellow", loc=(0, 0.9, 0), parent=S.boat)
    K.poly_prism("inner", capsule(IL, IH), 0.5, "grey", loc=(0, 0.5, 0), parent=S.boat)
    K.box("sail", (0.6, 0.9, HH + 0.6), (1.6, 0.5, 1.3), "yellow", parent=S.boat, bevel=0.15)
    K.cyl("scope", (1.0, 0.9, HH + 1.7), 0.08, 1.2, "dark", parent=S.boat)
    K.box("rudder", (-LH - 1.7, 0.9, 0.0), (0.7, 0.4, 2.2), "orange", parent=S.boat)
    S.tanks, S.vents, S.grates = [], [], []
    for sd in (-1, 1):
        xc = sd * (TX0 + TX1) / 2
        K.box("tw%d" % sd, (sd * TX0, 0.2, 0), (0.12, 0.3, 2 * HH - 0.4), "dark", parent=S.boat)
        w = K.box("tank%d" % sd, (xc, 0.15, 0), (TX1 - TX0 - 0.15, 0.3, 1.0), "blue", parent=S.boat)
        S.tanks.append(w)
        S.vents.append(K.box("vent%d" % sd, (xc, -0.1, HH - 0.25), (0.7, 0.2, 0.18), "red", parent=S.boat))
        S.grates.append(K.box("grate%d" % sd, (xc, -0.1, -HH + 0.25), (0.9, 0.2, 0.14), "dark", parent=S.boat))
    S.bottles = []
    for k in range(3):
        S.bottles.append(K.cyl("bot%d" % k, (-1.25 + 1.25 * k, 0.1, -0.4), 0.3, 1.1, "white", rot=(0, math.pi / 2, 0),
                               parent=S.boat, verts=16))
    S.pipe = K.join([K.cyl_between("pp%d" % k, a, b, 0.07, "orange", parent=S.boat)
                     for k, (a, b) in enumerate((((-1.8, 0.0, -0.1), (-1.8, 0.0, 0.7)), ((-1.8, 0.0, 0.7), (1.8, 0.0, 0.7)),
                                                 ((1.8, 0.0, 0.7), (1.8, 0.0, -0.1)), ((-1.8, 0.0, 0.7), (-TX0 - 0.6, 0.0, 0.7)),
                                                 ((1.8, 0.0, 0.7), (TX0 + 0.6, 0.0, 0.7))))], "pipe")
    S.bubbles = [K.sphere("bu%d" % k, (0, -0.3, 0), 0.34, "white", seg=14, rings=9) for k in range(6)]


def set_fill(S, f):
    """f = 0 (tanks full of air) .. 1 (full of sea water)."""
    h = 2 * HH - 0.5
    for w in S.tanks:
        K.hide(w, f < 0.02)
        w.scale = (1, 1, max(f * h, 0.02))
        w.location = (w.location[0], w.location[1], -HH + 0.25 + 0.5 * f * h)


def bubbles(S, t, ta, tb, top=True):
    """a short stream of bubbles from the vents (air out on diving) or the grates (water blown out)."""
    zb = S.boat.location[2]
    on = ta <= t < tb
    for k, b in enumerate(S.bubbles):
        K.hide(b, not on)
        if on:
            sd = 1 if k % 2 else -1
            ph = ((t - ta) * 1.1 + 0.34 * k) % 1.0
            x = sd * (TX0 + TX1) / 2 + 0.3 * math.sin(5 * ph + k)
            z0 = zb + (HH if top else -HH)
            b.location = (x, -0.3, z0 + (3.0 if top else 2.0) * ph * (1 if top else -1) + (0 if top else 4.0 * ph * ph))


def sea_backdrop(S):
    K.box("sea_back", (0, 3.0, -40.0), (200, 0.4, 80.0), "blue")
    K.box("sea_top", (0, 3.0, -0.1), (200, 0.5, 0.2), "n2")
    K.box("bed", (0, 0, -16.0), (200, 20, 1.0), "sand")


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: the boat at the surface, then it slips under ----------------
    def b0(S):
        K.box("sea", (0, 0, -0.5), (400, 400, 1.0), "water")
        S.sub = PR.submarine("sub", (0, 0, 0.3), s=1.0, rot=0.3)
        S.anchors.update(sub=(0, 0, 2.8))

    def a0(S, u, lt, t):
        d = K.ease_in(K.seg(t, T.w(0, 2), T.l1(0) + 0.4))
        S.sub.location = (1.5 * u, 0, 0.3 - 2.4 * d)
        S.sub.rotation_euler = (0, 0.12 * math.sin(math.pi * d), 0.3)
        K.cam_orbit((0.5, 0, 0.6), 17.0, -30 + 8 * u, 14, 28)
    add(0.0, b0, a0, "hook", SKY)

    # ---------------- the cut-away: tanks, vents, air bottles ----------------
    def b1(S):
        sea_backdrop(S)
        section(S)
        S.anchors.update(tanks=(TX0 + 1.4, 0, 2.6), bottles=(0.0, 0, 1.2), boat=(0, 0, 2.6))

    def a1(S, u, lt, t):
        t_open, t_fill = T.w(3, 2), T.w(3, 4)
        t_sink0, t_sink1 = T.l0(4), T.l1(4)
        t_blow0, t_blow1 = T.w(6, 3), T.l1(6)
        t_rise0, t_rise1 = T.l0(7), T.l1(7)
        t_trim = T.l0(8)
        if t < t_fill:
            f = 0.0
        elif t < t_blow0:
            f = K.ease(K.seg(t, t_fill, t_sink0 + 0.6))
        elif t < t_trim:
            f = 1.0 - K.ease(K.seg(t, t_blow0, t_blow1))
        else:
            f = 0.55 + 0.05 * math.sin(2.0 * (t - t_trim))
        set_fill(S, f)
        for v in S.vents:
            v.location = (v.location[0], v.location[1], HH - 0.25 + (0.25 if t_open <= t < t_sink1 else 0.0))
        z = FLOAT_Z
        if t >= t_sink0:
            z = FLOAT_Z + (DEEP_Z - FLOAT_Z) * K.ease(K.seg(t, t_sink0, t_sink1))
        if t >= t_rise0:
            z = DEEP_Z + (FLOAT_Z - DEEP_Z) * K.ease(K.seg(t, t_rise0, t_rise1))
        if t >= t_trim:
            z = -5.0 + 0.15 * math.sin(1.5 * t)
        S.boat.location = (0, 0, z)
        if t < t_sink1:
            bubbles(S, t, t_fill, t_sink1, top=True)
        else:
            bubbles(S, t, t_blow0, t_rise1, top=False)
        hot = T.l0(5) <= t < T.l1(6)
        for b in S.bottles:
            s = 1.0 + (0.08 * math.sin(8 * t) if hot else 0.0)
            b.scale = (s, s, 1.0)
        K.hide(S.pipe, not (t_blow0 - 0.3 <= t < t_rise1))
        cz = max(z * 0.75, -6.0) + 0.6
        K.cam_orbit((0.0, 0, cz), 27.0, 0, 2, 28)
    add(T.l0(1), b1, a1, "tanks", SOFT)

    # ---------------- the fish does the same with its swim bladder ----------------
    def b2(S):
        S.fish = K.empty("fish", (0, 0, 0))
        K.sphere("fb", (0, 0, 0), 1.6, "orange", parent=S.fish, scale=(1.0, 0.45, 0.62), seg=28, rings=16)
        K.poly_prism("ft", [(-1.4, 0), (-2.8, 0.9), (-2.8, -0.9)], 0.15, "red", parent=S.fish)
        K.poly_prism("fd", [(-0.6, 0.8), (0.5, 0.9), (-0.2, 1.5)], 0.1, "red", parent=S.fish)
        K.sphere("fe", (1.05, -0.6, 0.25), 0.16, "white", parent=S.fish, seg=12, rings=8)
        K.sphere("fp", (1.1, -0.72, 0.25), 0.08, "ink", parent=S.fish, seg=10, rings=6)
        S.bl = K.sphere("bladder", (-0.1, -0.73, 0.1), 0.42, "n2", parent=S.fish, scale=(1.6, 0.12, 0.7),
                        seg=20, rings=10)
        S.weeds = [K.cyl("wd%d" % k, (-6 + 2.2 * k, 2.0, -6.0 + 1.2 * (k % 2)), 0.15, 3.0 + (k % 3), "weed", r2=0.04)
                   for k in range(6)]
        K.box("bed2", (0, 0, -7.5), (60, 20, 1.0), "sand")
        S.anchors.update(bladder=(-0.1, 0, 1.4))

    def a2(S, u, lt, t):
        g = 0.5 + 0.5 * math.sin(2.2 * lt)
        S.bl.scale = (1.6 * (0.75 + 0.45 * g), 0.12, 0.7 * (0.75 + 0.45 * g))
        S.fish.location = (0.3 * math.sin(lt), 0, -0.8 + 1.4 * (g - 0.5))
        S.fish.rotation_euler = (0, 0, 0.05 * math.sin(4 * lt))
        K.cam_orbit((0.0, 0, -0.6), 13.0, -6 + 6 * u, 4, 28)
    add(T.l0(10), b2, a2, "fish", DEEP)

    # ---------------- the deep: water presses from every side ----------------
    def b3(S):
        S.sub = PR.submarine("sub", (0, 0, 0), s=1.0)
        S.arr = []
        for k in range(10):
            a = 2 * math.pi * k / 10
            x, z = 3.2 * math.cos(a) * 1.3, 2.6 * math.sin(a)
            p1 = (x * 0.62, -1.4, z * 0.62)
            S.arr.append(PR.arrow3d("pa%d" % k, (x, -1.4, z), p1, "red", r=0.12, head=0.45))
        S.anchors.update(sub=(0, 0, 3.0))

    def a3(S, u, lt, t):
        for k, a in enumerate(S.arr):
            K.hide(a, t < T.w(11, 3) + 0.06 * k)
            s = 1.0 + 0.08 * math.sin(6 * t + k)
            a.scale = (s, s, s)
        K.cam_orbit((0.0, 0, 0.3), 16.0, -8 + 8 * u, 6, 28)
    add(T.l0(11), b3, a3, "deep", DEEP)

    # ---------------- thick steel, made round ----------------
    def b4(S):
        S.ring = K.shell("ring", 2.2, 2.2, 1.2, 0.45, "grey", rot=(math.pi / 2, 0, 0), seg=48)
        K.shell("ringo", 2.6, 2.6, 1.0, 0.12, "yellow", rot=(math.pi / 2, 0, 0), seg=48, loc=(0, 0.25, 0))
        S.arr = []
        for k in range(12):
            a = 2 * math.pi * k / 12
            S.arr.append(PR.arrow3d("ra%d" % k, (4.4 * math.cos(a), -0.9, 4.4 * math.sin(a)),
                                    (2.85 * math.cos(a), -0.9, 2.85 * math.sin(a)), "red", r=0.1, head=0.4))
        S.anchors.update(ring=(0, 0, 2.9), wall=(2.0, 0, 0.0))

    def a4(S, u, lt, t):
        for k, a in enumerate(S.arr):
            K.hide(a, t < T.w(13, 1) + 0.05 * k)
        K.cam_orbit((0.0, 0, -0.6), 19.0 - 1.5 * u, -12 + 24 * u, 8, 28)
    add(T.l0(12), b4, a4, "ring", SOFT)

    # ---------------- teaser: a clock, both hands at twelve ----------------
    def bt(S):
        clock(S)

    def at(S, u, lt, t):
        set_hands(S, 12.0 + 0.6 * u)
        K.cam_orbit((0, 0, 0.0), 14.5, -10 + 10 * u, 6, 28)
    add(T.w(14, 4), bt, at, "teaser", SOFT)
    return L


def clock(S, r=3.0):
    """wall clock facing -y: face, rim, 12 hour marks, hour and minute hands on pivots (rotate about y)."""
    K.cyl("face", (0, 0.1, 0), r, 0.2, "cream", rot=(math.pi / 2, 0, 0), verts=48)
    K.torus("rim", (0, 0, 0), r, 0.22, "red", rot=(math.pi / 2, 0, 0), seg=48, rseg=10)
    for k in range(12):
        a = 2 * math.pi * k / 12
        big = k % 3 == 0
        K.box("tk%d" % k, (0.84 * r * math.sin(a), -0.05, 0.84 * r * math.cos(a)), (0.12 if not big else 0.2, 0.08,
              0.4 if not big else 0.6), "ink", rot=(0, a, 0))
    S.hour = K.empty("hour", (0, -0.15, 0))
    K.box("hh", (0, 0, 0.55 * r * 0.5), (0.22, 0.08, 0.55 * r), "navy", parent=S.hour)
    S.minute = K.empty("minute", (0, -0.25, 0))
    K.box("mh", (0, 0, 0.8 * r * 0.5), (0.13, 0.08, 0.8 * r), "red", parent=S.minute)
    K.sphere("pin", (0, -0.32, 0), 0.18, "gold", seg=12, rings=8)
    S.anchors.update(clock=(0, 0, r + 0.6))


def set_hands(S, hours):
    """hours since midnight; hands turn clockwise as seen from the front (-y)."""
    S.hour.rotation_euler = (0, math.radians(30.0 * (hours % 12)), 0)
    S.minute.rotation_euler = (0, math.radians(360.0 * (hours % 1.0)), 0)


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 2), text="كيف تغوص؟", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(1, 2), t1=T.l1(1) + 0.1, text="خزانات الماء", anchor="tanks", dy=-60, size=95, bg=B)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="فارغة", x=0.5, y=0.13, size=115, bg=W_)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="الصمامات", x=0.5, y=0.13, size=110, bg=R)
    add(type="card", t0=T.w(4, 1), t1=T.l1(4) + 0.1, text="يزيد وزنها", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="الهواء المضغوط", anchor="bottles", dy=-40, size=90, bg=W_)
    add(type="card", t0=T.w(6, 6), t1=T.l1(6) + 0.1, text="خارج الخزانات", x=0.5, y=0.13, size=100, bg=G_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(9) + 0.1, text="بدقة", x=0.5, y=0.13, size=115, bg=Y_)
    add(type="card", t0=T.w(10, 4), t1=T.l1(10) + 0.1, text="كيس الهواء", anchor="bladder", dy=-60, size=95, bg=W_)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="بقوة", x=0.5, y=0.13, size=120, bg=R)
    add(type="card", t0=T.w(12, 3), t1=T.l1(12) + 0.1, text="الفولاذ السميك", anchor="ring", dy=-40, size=95, bg=W_)
    add(type="card", t0=T.w(13, 1), t1=T.l1(13) + 0.1, text="مستديرا", x=0.5, y=0.13, size=115, bg=G_)
    add(type="card", t0=T.l0(14), t1=T.w(14, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="غدا: متى يلتقي العقربان؟", x=0.5, y=0.14, size=90, bg=W_)
    return O


def sfx(T):
    return [("splash", 0.1, -6), ("bubble", T.w(0, 2), -8), ("pop", T.w(1, 2)), ("pop", T.w(2, 3)),
            ("clang", T.w(3, 2), -6), ("pour", T.w(3, 4), -8), ("bubble", T.w(3, 4), -10), ("rumble", T.l0(4), -10),
            ("pop", T.w(5, 2)), ("air", T.w(6, 3), -6), ("bubble", T.w(6, 3), -10), ("riser", T.l0(7), -10),
            ("ding", T.w(8, 2)), ("pop", T.w(10, 4)), ("groan", T.w(11, 3), -8), ("clang", T.w(12, 3), -6),
            ("ding", T.w(13, 1)), ("ding", T.l0(14)), ("tick", T.w(14, 4)), ("tick", T.w(14, 4) + 0.5)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled while she is deep (sinks at line 4); lift as she rises; muffled again in the deep."""
    return [("muffle", T.l1(4), T.l1(6)), ("lift", T.l0(7), T.l1(7)), ("muffle", T.l0(11), T.l1(11))]
