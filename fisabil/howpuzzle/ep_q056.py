"""FS-Q056 «لغز المنقذ والغريق» — the lifeguard problem (fastest path across sand and water).

The lifeguard runs on sand much faster than he swims. The straight line is shortest but has the most swimming;
running until opposite the swimmer adds a lot of distance. The fastest path runs further along the sand and turns
into the sea at a point that satisfies Snell's law (sin a1 / v1 = sin a2 / v2): exactly the way light bends when it
enters water (Fermat's principle of least time). Tim Pennings (Hope College) measured his corgi Elvis fetching a
ball thrown into Lake Michigan: the dog's entry points were close to the optimal ones (College Mathematics Journal,
2003; Science News "A Dog, a Ball, and Calculus").

Shore along x at y = 0: sand y < 0, sea y > 0. Run speed 3, swim speed 1 (scene units). Times computed below; the
race shot plays them at those ratios. beach() is reused by FS-H056's teaser.
"""
import math

try:
    import kit3d as K
    import props as PR
    from ep_h057 import pen
except ImportError:      # post.py imports this file outside Blender
    K = PR = pen = None

HIGHLIGHT = ["البحر", "يغرق", "المنقذ", "الرمال", "أسرع", "المستقيم", "يقابل", "أقصر", "سباحة", "كثيرا",
             "ينعطف", "الضوء", "ينكسر", "دائما", "كلبه", "القلم"]

SKY = {"bg": "grad:7cc8ff:fff4d6", "clouds": True, "sun": (0.4, -0.7, 0.6)}
NOON = {"bg": "grad:39a7ff:e4f6ff", "clouds": True, "sun": (0.1, -0.5, 0.9)}
DARK = {"bg": "grad:14213a:2f4c7a", "clouds": False, "vignette": 0.4}
LAB = {"bg": "grad:0f1426:2a3358", "clouds": False, "vignette": 0.35}
GOLD = {"bg": "grad:ff9a5a:ffe0a0", "clouds": True, "sun": (-0.4, -0.7, 0.35)}

G = (-10.0, -4.0)    # lifeguard
W = (4.0, 8.0)       # swimmer
VR, VS = 3.0, 1.0


def ttime(xc):
    return math.hypot(xc - G[0], G[1]) / VR + math.hypot(W[0] - xc, W[1]) / VS


def best_x():
    return min((G[0] + (W[0] - G[0]) * k / 2000.0 for k in range(2001)), key=ttime)


XS = G[0] + (W[0] - G[0]) * (-G[1]) / (W[1] - G[1])     # where the straight line meets the shore
XB = best_x()
PATHS = {"straight": XS, "opposite": W[0], "best": XB}
TIMES = {k: ttime(x) for k, x in PATHS.items()}


def beach(S):
    K.box("sand", (0, -30, -0.2), (120, 60, 0.4), "sand")
    S.sea = K.box("sea", (0, 30, -0.35), (120, 60, 0.4), "water")
    K.box("wet", (0, -0.6, -0.05), (120, 1.2, 0.2), "sand_d")
    for k in range(6):
        K.torus("wave%d" % k, (-30 + 12 * k, 3 + 2 * (k % 2), -0.12), 4.0, 0.12, "white", seg=20, rseg=5)
    S.guard = K.Bean("guard", (G[0], G[1], 0), body="red", h=1.0)
    S.swim = K.Bean("swim", (W[0], W[1], -0.9), body="blue", h=1.0)
    K.cyl("tower", (G[0] - 2.5, G[1] - 1.5, 1.2), 0.15, 2.4, "wood", verts=8)
    K.box("towtop", (G[0] - 2.5, G[1] - 1.5, 2.5), (1.4, 1.4, 0.2), "white")
    K.cyl("umb", (-12, -8, 1.6), 1.6, 0.5, "orange", r2=0.1, verts=16)
    K.cyl("umbp", (-12, -8, 0.8), 0.05, 1.6, "white", verts=6)


def path_pts(kind):
    xc = PATHS[kind]
    return [(G[0], G[1], 0.08), (xc, 0.0, 0.08), (W[0], W[1], 0.08)]


def draw(name, kind, m):
    p = path_pts(kind)
    return K.join([K.cyl_between(name + "a", p[0], p[1], 0.09, m, verts=8),
                   K.cyl_between(name + "b", p[1], p[2], 0.09, m, verts=8)], name)


def along(kind, tau):
    """position along a path after time tau (run then swim)."""
    xc = PATHS[kind]
    run = math.hypot(xc - G[0], G[1])
    tr = run / VR
    if tau <= tr:
        f = tau / tr
        return (G[0] + (xc - G[0]) * f, G[1] * (1 - f), 0.0), False
    sw = math.hypot(W[0] - xc, W[1])
    f = min(1.0, (tau - tr) * VS / sw)
    return (xc + (W[0] - xc) * f, W[1] * f, -0.75), True


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def wave(S, t):
        S.swim.pose(t, arms=(2.6 + 0.4 * math.sin(7 * t), 2.6 - 0.4 * math.sin(7 * t)), mouth=0.6, brow=-0.6)

    # ---------- the swimmer, the lifeguard far away on the sand ----------
    def b0(S):
        beach(S)
        S.anchors.update(swim=(W[0], W[1], 1.4), guard=(G[0], G[1], 2.0))

    def a0(S, u, lt, t):
        wave(S, t)
        S.guard.root.rotation_euler.z = math.radians(-140)
        if t < T.l0(1):
            K.cam_orbit((W[0], W[1], 0.6), 7.0, -20, 8, 30)
        else:
            K.cam_orbit((-3.0, 2.0, 0.0), 25.0, -52 + 6 * u, 50, 28)
    add(0.0, b0, a0, "beach", SKY)

    # ---------- runs fast on sand, swims slowly; which path? ----------
    def b1(S):
        beach(S)
        S.p = {k: draw("p_" + k, k, m) for k, m in (("straight", "yellow"), ("opposite", "purple"))}
        S.anchors.update(straight=(-4.0, 2.0, 0.4), opposite=(4.6, -2.4, 0.4))

    def a1(S, u, lt, t):
        wave(S, t)
        run = T.l0(2) <= t < T.l1(2)
        S.guard.root.location = (G[0] + (0.0 if not run else 0.0), G[1], 0)
        S.guard.pose(t, hop=0.25 if run else 0.0, arms_fwd=(0.6 * math.sin(12 * t), -0.6 * math.sin(12 * t)) if run
                     else (0, 0))
        K.hide(S.p["straight"], t < T.l0(4))
        K.hide(S.p["opposite"], t < T.l0(5))
        K.cam_orbit((-3.0, 2.0, 0.0), 25.0, -52 + 6 * u, 58, 28)
        return {"bg": "grad:14213a:2f4c7a"} if t >= T.l0(6) else {}
    add(T.l0(2), b1, a1, "options", SKY)

    # ---------- the race: three lifeguards, three paths ----------
    def b2(S):
        beach(S)
        K.hide(S.guard.root, True)
        S.g = {}
        S.p = {}
        for k, m in (("straight", "yellow"), ("opposite", "purple"), ("best", "green")):
            S.p[k] = draw("p_" + k, k, m)
            S.g[k] = K.Bean("g_" + k, (G[0], G[1], 0), body={"straight": "yellow", "opposite": "purple",
                                                             "best": "green"}[k], h=0.9)
        S.anchors.update(straight=(-4.0, 2.0, 0.6), opposite=(4.6, -2.4, 0.6), best=(XB, 0.0, 0.6))

    def a2(S, u, lt, t):
        wave(S, t)
        K.hide(S.p["best"], t < T.l0(9))
        rate = TIMES["best"] / (0.8 * (T.l1(9) - T.l0(9)))     # the winner arrives near the end of line 9
        tau = min(TIMES["best"], max(0.0, (t - T.l0(9)) * rate)) if t >= T.l0(9) else 0.0
        for k, b in S.g.items():
            if k == "best":
                K.hide(b.root, t < T.l0(9))
            pos, wet = along(k, tau)
            b.root.location = pos
            b.pose(t, hop=0.0 if wet or tau <= 0 else 0.22, arms=(1.6, 1.6) if wet else (0.3, 0.3))
        K.cam_orbit((-3.0, 2.0, 0.0), 25.0 - 1.5 * u, -52 + 6 * u, 58, 28)
    add(T.l0(7), b2, a2, "race", NOON)

    # ---------- light bends the same way entering water ----------
    def b3(S):
        S.tank = K.box("tank", (0, 2.5, -1.6), (9.0, 1.2, 3.2), "n2")
        K.box("bench", (0, 2.5, -3.4), (10, 2, 0.4), "dark")
        K.cyl("lamp", (-3.6, 1.8, 3.2), 0.35, 0.9, "yellow", rot=(0, math.radians(35), 0), verts=16)
        S.b1 = K.cyl_between("beam1", (-3.4, 1.8, 2.9), (-0.6, 1.8, 0.02), 0.09, "yellow", verts=8)
        S.b2 = K.cyl_between("beam2", (-0.6, 1.8, 0.02), (0.6, 1.8, -2.9), 0.09, "yellow", verts=8)
        S.anchors.update(bend=(-0.6, 2.0, 0.6))

    def a3(S, u, lt, t):
        f = K.seg(t, T.l0(10), T.w(10, 3))
        K.hide(S.b2, f < 1)
        K.cam_orbit((-1.0, 2.0, 0.0), 13.0, -6 + 8 * u, 8, 30)
    add(T.l0(10), b3, a3, "light", LAB)

    # ---------- the dog fetching the ball does the same, nearly ----------
    def b4(S):
        beach(S)
        K.hide(S.swim.root, True)
        K.hide(S.guard.root, True)
        S.dog = PR.Quad("dog", "wolf", (G[0], G[1], 0), s=0.55)
        S.ball = K.sphere("ball", (W[0], W[1], 0.0), 0.3, "yellow", seg=14, rings=8)
        S.man = K.Bean("prof", (G[0] - 1.5, G[1] - 1.0, 0), body="teal", h=1.0, hair="ink")
        S.p = draw("p_best", "best", "green")
        S.anchors.update(dog=(G[0], G[1], 1.4))

    def a4(S, u, lt, t):
        tau = max(0.0, (t - T.l0(12) - 0.3) * 1.3)
        pos, wet = along("best", tau)
        S.dog.root.location = (pos[0], pos[1], -0.5 if wet else 0.0)
        dx, dy = (W[0] - PATHS["best"], W[1]) if wet else (PATHS["best"] - G[0], -G[1])
        S.dog.root.rotation_euler.z = math.atan2(dx, -dy)      # Quad faces -y at rot 0
        S.dog.walk(t, speed=2.0)
        S.man.pose(t, arms=(1.5, 0.3), mouth=0.3)
        K.cam_orbit((-3.0, 2.0, 0.0), 24.0, -52 + 6 * u, 55, 28)
    add(T.l0(12), b4, a4, "dog", GOLD)

    # ---------- teaser: the tiny ball in the pen ----------
    def b5(S):
        K.box("paper", (0, 0, -0.05), (12, 16, 0.1), "white")
        S.pen = pen("pn", (0, 0, 0))
        S.anchors.update(tip=(0, -0.7, 0.4))

    def a5(S, u, lt, t):
        K.cam_orbit((0, 0.6, 1.2), 8.5 - 1.5 * u, -40 + 20 * u, 20, 30)
    add(T.l0(13), b5, a5, "tease", GOLD)
    return L


def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    PU = (200, 160, 255)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="يغرق رجل!", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(1, 0), t1=T.l1(1) + 0.1, text="المنقذ", anchor="guard", dy=-60, size=100, bg=R)
    add(type="card", t0=T.w(2, 4), t1=T.l1(2) + 0.1, text="أسرع من سباحته", x=0.5, y=0.13, size=95, bg=W_)
    add(type="text", t0=T.l0(3), t1=T.l1(3) + 0.1, text="أي الطرق أسرع؟", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="card", t0=T.w(4, 2), t1=T.l1(7) + 0.1, text="الخط المستقيم", anchor="straight", dy=-50, size=85, bg=Y_)
    add(type="card", t0=T.w(5, 5), t1=T.l1(8) + 0.1, text="حتى يقابل الغريق", anchor="opposite", dy=60, size=80, bg=PU)
    add(type="emoji", t0=T.l0(6), t1=T.l1(6) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(7, 4), t1=T.l1(7) + 0.1, text="أكثره سباحة", x=0.5, y=0.13, size=100, bg=R)
    add(type="card", t0=T.w(8, 3), t1=T.l1(8) + 0.1, text="يطيل الطريق", x=0.5, y=0.13, size=100, bg=R)
    add(type="card", t0=T.w(9, 7), t1=T.l1(9) + 0.3, text="ينعطف إلى البحر", anchor="best", dy=-70, size=88, bg=G_)
    add(type="card", t0=T.w(10, 2), t1=T.l1(10) + 0.1, text="ينكسر الضوء", anchor="bend", dx=200, dy=-60, size=95,
        bg=Y_)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="أسرع الطرق دائما", x=0.5, y=0.13, size=95, bg=G_)
    add(type="card", t0=T.w(12, 5), t1=T.l1(12) + 0.1, text="كلبه", anchor="dog", dy=-60, size=110, bg=Y_)
    add(type="card", t0=T.w(13, 3), t1=T.l1(13) + 0.6, text="سر الكرة في رأس القلم", x=0.5, y=0.14, size=85, bg=Y_)
    return O


def sfx(T):
    return [("splash", 0.1, -6), ("pop", T.w(1, 0)), ("whoosh", T.l0(2), -8), ("tick", T.l0(3)), ("pop", T.w(4, 2)),
            ("pop", T.w(5, 5)), ("sting", T.l0(6)), ("groan", T.w(7, 4), -10), ("groan", T.w(8, 3), -10),
            ("riser", T.l0(9), -12), ("ding", T.w(9, 7)), ("ding", T.w(10, 2)), ("ding", T.w(11, 2)),
            ("laugh", T.w(12, 5), -10), ("pop", T.w(13, 3))]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before the race result; lift on 'light does the same'."""
    return [("muffle", T.l0(6), T.l1(6)), ("cut", T.l0(9) - 0.5, T.l0(9)), ("lift", T.l0(10), T.l1(11))]
