"""FS-Q024 «لغز الصياد ولون الدب» — 1 km south, 1 km east, 1 km north, back at the tent: what colour is the bear?

On a flat map the walk ends 1 km east of the start. On the globe, start at the North Pole: every way out is south,
walking east follows a circle of latitude round the pole, and walking north brings you back to the pole. Only
polar bears live there, so the bear is white. (Near the South Pole there are other starting circles that work
too, where east-walking wraps a whole number of times round the pole, but no bears live in Antarctica.)
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["الجنوب", "الشرق", "الشمال", "خيمته", "الدب", "ناقص", "البدايه", "مستحيل", "كره", "القطب",
             "القطبيه", "أبيض", "دببه", "الدواره"]

SNOW = {"bg": "grad:d8f0ff:ffffff", "clouds": False, "vignette": 0.2}
NIGHT = {"bg": "grad:0e1a40:2a3f80", "clouds": False, "vignette": 0.35}
PAPER = {"bg": "grad:fff6dc:ffe8c0", "clouds": False, "vignette": 0.2}
RG = 5.0


def bear(name, loc=(0, 0, 0), s=1.0, rot=0.0, col="white", dark="grey"):
    """cartoon bear on all fours facing -y."""
    root = K.empty(name, loc, rot=(0, 0, rot), scale=s)
    body = [K.sphere(name + "_body", (0, 0.3, 1.05), 0.85, col, parent=root, scale=(1.0, 1.5, 0.85), seg=24, rings=14),
            K.sphere(name + "_head", (0, -1.05, 1.35), 0.52, col, parent=root, seg=20, rings=12),
            K.sphere(name + "_snout", (0, -1.48, 1.22), 0.26, col, parent=root, scale=(1, 1.2, 0.85), seg=14, rings=8)]
    for sd in (-1, 1):
        body.append(K.sphere(name + "_ear%d" % sd, (0.33 * sd, -0.98, 1.78), 0.15, col, parent=root, seg=12, rings=8))
        for fy in (-0.45, 1.0):
            body.append(K.cyl(name + "_leg%d%d" % (sd, fy > 0), (0.45 * sd, fy, 0.38), 0.24, 0.76, col, parent=root,
                              verts=14))
    K.join(body, name + "_fur")
    K.sphere(name + "_nose", (0, -1.75, 1.3), 0.08, "ink", parent=root, seg=10, rings=6)
    for sd in (-1, 1):
        K.sphere(name + "_eye%d" % sd, (0.2 * sd, -1.45, 1.52), 0.06, "ink", parent=root, seg=10, rings=6)
    return root


def tent(name, loc, col="tent"):
    root = K.empty(name, loc)
    K.cyl(name + "_c", (0, 0, 0.9), 1.3, 1.8, col, parent=root, r2=0.02, verts=4, smooth=False)
    K.box(name + "_door", (0, -0.75, 0.42), (0.55, 0.05, 0.8), "ink", parent=root, rot=(0.48, 0, 0))
    return root


def globe_pt(th, ph, r=RG):
    return (r * math.sin(th) * math.cos(ph), r * math.sin(th) * math.sin(ph), r * math.cos(th))


def path_pts(pole=1, th1=0.55, ph0=-math.pi / 2, dph=2.0, n=24, r=RG + 0.06):
    """south, east, north on the globe from the pole (pole=1 north)."""
    out = []
    for i in range(n + 1):
        out.append(globe_pt(th1 * i / n, ph0, r))
    for i in range(1, 2 * n + 1):
        out.append(globe_pt(th1, ph0 + dph * i / (2 * n), r))
    for i in range(1, n + 1):
        out.append(globe_pt(th1 * (1 - i / n), ph0 + dph, r))
    if pole < 0:
        out = [(x, y, -z) for x, y, z in out]
    return out


def tube(name, pts, m, r=0.09):
    return [K.cyl_between("%s%d" % (name, i), p, q, r, m, verts=8) for i, (p, q) in enumerate(zip(pts, pts[1:]))]


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- the walk (as told), back at the tent, a dark bear ----------------
    def b0(S):
        K.box("snow", (0, 0, -0.2), (200, 200, 0.4), "white")
        for k in range(14):
            K.rock("rk%d" % k, (-22 + 3.4 * k, 9 + 3 * math.sin(k), 0.0), 0.5 + 0.2 * (k % 3), "rockbed", seed=k)
        tent("tent", (0, 0, 0))
        S.h = K.Bean("hunter", (0, -1.8, 0), body="red", h=1.1, hat="cap")
        S.shadow = bear("shadow", (2.4, -0.6, 0), s=0.9, rot=-0.6, col="ink")
        S.steps = [K.box("fp%d" % k, (0, 0, 0.01), (0.22, 0.32, 0.03), "grey") for k in range(60)]
        S.anchors.update(hunter=(0, -1.8, 1.9), bear=(2.4, -0.6, 2.4), tent=(0, 0, 2.3))

    def a0(S, u, lt, t):
        legs = [(T.l0(0), T.l1(0), (0, -1.8), (0, -9.0), 0.0), (T.l0(1), T.l1(1), (0, -9.0), (7.0, -9.0), -1.57),
                (T.l0(2), T.l1(2), (7.0, -9.0), (0.8, -1.8), 2.4)]
        x, y, turn, walking = 0, -1.8, 0.0, False
        for a, b, p, q, tn in legs:
            if t >= a:
                f = K.ease(K.seg(t, a, b))
                x, y, turn, walking = p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f, tn, f < 1
        S.h.root.location = (x, y, 0)
        pts = []
        for a, b, p, q, tn in legs:
            for k in range(20):
                ts = a + (b - a) * (k + 0.5) / 20
                f = K.ease(K.seg(ts, a, b))
                pts.append((ts, p[0] + (q[0] - p[0]) * f + 0.18 * (-1) ** k * (q[1] != p[1]),
                            p[1] + (q[1] - p[1]) * f + 0.18 * (-1) ** k * (q[0] != p[0])))
        for st, (ts, px, py) in zip(S.steps, pts):
            st.location = (px, py, 0.01)
            K.hide(st, t < ts + 0.2 or t > T.l0(3))
        S.h.pose(t, hop=0.15 if walking else 0.0, turn=turn, brow=0.8 if t > T.l0(4) else 0.0,
                 mouth=0.6 if t > T.w(4, 2) else 0.0)
        K.hide(S.shadow, t < T.w(4, 2))
        if t < T.l0(3):
            K.cam_orbit((x, y + 1.0, 1.0), 10.0, -20 + 10 * u, 18, 28)
        else:
            K.cam_orbit((1.0, -0.8, 1.2), 9.5, -14 + 6 * u, 12, 28)
    add(0.0, b0, a0, "walk", SNOW)

    # ---------------- on a flat map it fails ----------------
    def b1(S):
        K.grid("map", 24, 24, 12, 12, "cream", loc=(0, 0, 0))
        K.box("paper", (0, 0, -0.06), (26, 26, 0.1), "tent2")
        tent("tentA", (-3.0, 3.0, 0), col="tent")
        S.seg = [tube("ps", [(-3.0, 1.6, 0.2), (-3.0, -5.0, 0.2)], "red", 0.16),
                 tube("pe", [(-3.0, -5.0, 0.2), (3.0, -5.0, 0.2)], "red", 0.16),
                 tube("pn", [(3.0, -5.0, 0.2), (3.0, 3.0, 0.2)], "red", 0.16)]
        S.miss = K.torus("miss", (3.0, 3.0, 0.25), 0.9, 0.14, "red", seg=24, rseg=8)
        S.anchors.update(miss=(3.0, 3.0, 1.0), tent=(-3.0, 3.0, 2.2))

    def a1(S, u, lt, t):
        t0 = T.l0(8)
        for k, segs in enumerate(S.seg):
            for o in segs:
                K.hide(o, t < t0 + 0.6 * k)
        K.hide(S.miss, t < T.w(9, 3))
        K.cam_orbit((0, -1.0, 0.0), 17.0, -6 + 6 * u, 62, 28)
    add(T.l0(7), b1, a1, "map", PAPER)

    # ---------------- the globe: start at the North Pole ----------------
    def b2(S):
        S.g = K.sphere("globe", (0, 0, 0), RG, "water", seg=48, rings=32)
        K.sphere("cap", (0, 0, RG * 0.88), 2.3, "white", seg=40, rings=20, scale=(1, 1, 0.32))
        for k in range(8):
            a = 2 * math.pi * k / 8
            for th in (0.95, 1.25, 1.55):
                K.sphere("land%d_%d" % (k, int(th * 10)), globe_pt(th, a + 0.3 * th), 0.9, "grass", seg=12, rings=8,
                         scale=(1.3, 1.0, 0.4))
        pts = path_pts()
        S.path = tube("gp", pts, "red", 0.11)
        S.tent = tent("gtent", (0, 0, RG - 0.02))
        S.tent.scale = (0.45,) * 3
        S.dot = K.sphere("walker", (0, 0, 0), 0.28, "yellow", seg=14, rings=8)
        S.pts = pts
        S.anchors.update(pole=(0, 0, RG + 1.2))

    def a2(S, u, lt, t):
        t0, t1 = T.l0(12), T.l1(12)
        f = K.seg(t, t0, t1)
        n = len(S.path)
        for i, o in enumerate(S.path):
            K.hide(o, t < T.l0(12) or i > f * n)
        i = min(int(f * (len(S.pts) - 1)), len(S.pts) - 1)
        S.dot.location = S.pts[i]
        K.hide(S.dot, t < t0)
        S.g.rotation_euler = (0, 0, 0.15 * u)
        if t < T.l0(11):
            K.cam_orbit((0, 0, 0), 27.0, -20 + 10 * u, 18, 28)
        else:
            f2 = K.ease(K.seg(t, T.l0(11), T.l0(11) + 1.2))
            K.cam_path(f2, dict(target=(0, 0, 0), dist=27.0, yaw=-14, pitch=18, lens=28),
                       dict(target=(0, -0.6, 3.6), dist=12.5, yaw=-10, pitch=48, lens=28))
    add(T.l0(10), b2, a2, "globe", NIGHT)

    # ---------------- polar bear: white ----------------
    def b3(S):
        K.box("snow", (0, 0, -0.2), (200, 200, 0.4), "white")
        for k in range(10):
            K.box("ice%d" % k, (-14 + 3.2 * k, 12 + 2 * math.sin(k * 1.7), 0.5), (2.6, 2.0, 1.0 + 0.6 * (k % 3)), "n2")
        tent("tent", (-1.6, 0.8, 0))
        S.b = bear("polar", (1.8, -0.4, 0), s=1.0, rot=-0.6)
        S.h = K.Bean("hunter", (-0.4, -1.6, 0), body="red", h=1.1, hat="cap")
        S.anchors.update(bear=(1.8, -0.4, 2.6))

    def a3(S, u, lt, t):
        S.b.location.z = 0.05 * abs(math.sin(2.2 * t))
        S.h.pose(t, brow=1.0, mouth=0.5, arms=(0.9, 0.9))
        K.cam_orbit((0.4, -0.4, 1.2), 9.5, -12 + 8 * u, 12, 28)
    add(T.l0(13), b3, a3, "white", SNOW)

    # ---------------- the South Pole circles: no bears there ----------------
    def b4(S):
        K.sphere("globe", (0, 0, 0), RG, "water", seg=48, rings=32)
        K.sphere("ant", (0, 0, -RG * 0.88), 2.6, "white", seg=40, rings=20, scale=(1, 1, 0.32))
        circ = [globe_pt(math.pi - 0.2, 2 * math.pi * i / 40, RG + 0.45) for i in range(41)]
        tube("loop", circ, "yellow", 0.08)
        S.pengs = []
        for k in range(3):
            p = K.empty("peng%d" % k, globe_pt(math.pi - 0.62, -1.9 + 0.38 * k, RG - 0.1), rot=(math.pi - 0.62, 0, 0), scale=0.9)
            K.sphere("pb%d" % k, (0, 0, 0.7), 0.5, "ink", parent=p, scale=(0.8, 0.7, 1.3), seg=16, rings=10)
            K.sphere("pw%d" % k, (0, -0.2, 0.65), 0.38, "white", parent=p, scale=(0.75, 0.6, 1.2), seg=16, rings=10)
            K.sphere("pk%d" % k, (0, -0.45, 1.15), 0.1, "orange", parent=p, seg=10, rings=6)
            S.pengs.append(p)
        S.anchors.update(south=(0, 0, -RG - 1.0))

    def a4(S, u, lt, t):
        K.cam_orbit((0, -1.0, -2.5), 20.0, -6 + 8 * u, -38, 28)
    add(T.l0(15), b4, a4, "south", NIGHT)

    # ---------------- teaser: the boat-lifting wheel ----------------
    def bt(S):
        from ep_h025 import wheel_scene
        wheel_scene(S)

    def at(S, u, lt, t):
        S.wheel.rotation_euler = (0, 0.25 * u, 0)
        K.cam_orbit((0, 0, 11.0), 46.0, -26 + 10 * u, 8, 28)
    add(T.w(16, 4), bt, at, "teaser", {"bg": "grad:8fd3ff:fff1cc", "clouds": True, "sun": (0.4, -0.6, 0.7)})
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="card", t0=0.0, t1=T.l1(0) + 0.1, text="1 كم جنوبا", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.l0(1), t1=T.l1(1) + 0.1, text="1 كم شرقا", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.l0(2), t1=T.l1(2) + 0.1, text="1 كم شمالا", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="عند خيمته!", anchor="tent", dy=-70, size=100, bg=Y_)
    add(type="card", t0=T.w(5, 1), t1=T.l1(5) + 0.1, text="ما لونه؟", anchor="bear", dy=-60, size=110, bg=Y_)
    add(type="emoji", t0=T.l0(6), t1=T.l1(6) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(7, 3), t1=T.l1(7) + 0.1, text="ناقص؟", x=0.5, y=0.13, size=120, bg=W_)
    add(type="card", t0=T.w(9, 3), t1=T.l1(9) + 0.1, text="مستحيل", anchor="miss", dy=-70, size=110, bg=R)
    add(type="emoji", t0=T.w(9, 3), t1=T.l1(9) + 0.1, code="274c", x=0.5, y=0.13, size=130)
    add(type="card", t0=T.w(10, 2), t1=T.l1(10) + 0.1, text="الأرض كرة", x=0.5, y=0.13, size=115, bg=B)
    add(type="card", t0=T.w(11, 4), t1=T.l1(12) + 0.1, text="القطب الشمالي", anchor="pole", dy=-60, size=95, bg=W_)
    add(type="card", t0=T.w(13, 3), t1=T.l1(13) + 0.1, text="الدببة القطبية", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.w(14, 1), t1=T.l1(14) + 0.1, text="أبيض!", anchor="bear", dy=-60, size=130, bg=G_)
    add(type="emoji", t0=T.w(14, 1), t1=T.l1(14) + 0.1, code="2705", x=0.5, y=0.13, size=130)
    add(type="card", t0=T.w(15, 3), t1=T.l1(15) + 0.1, text="القطب الجنوبي: لا دببة", x=0.5, y=0.13, size=90, bg=W_)
    add(type="card", t0=T.l0(16), t1=T.w(16, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(16, 4), t1=T.l1(16) + 0.6, text="غدا: العجلة الدوارة", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -8), ("pop", T.l0(1)), ("pop", T.l0(2)), ("ding", T.w(3, 2)), ("groan", T.w(4, 2), -8),
            ("sting", T.w(5, 1)), ("stamp", T.l0(6)), ("pop", T.w(7, 3)), ("pop", T.l0(8)), ("groan", T.w(9, 3), -10),
            ("whoosh", T.l0(10), -6), ("ding", T.w(11, 4)), ("tick", T.l0(12)), ("ding", T.w(14, 1)),
            ("pop", T.w(15, 3)), ("ding", T.l0(16)), ("whoosh", T.w(16, 4), -6)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before 'but the Earth is a ball'; lift at the white bear."""
    return [("muffle", T.l0(6), T.l1(6)), ("cut", T.l0(10) - 0.6, T.l0(10)), ("lift", T.l0(14), T.l1(14))]
