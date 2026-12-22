"""FS-Q004 «تسع قطع ذهبية» — find the heavier fake among 9 coins with 2 weighings of a balance.

Logic (checked): split 3/3/3; weigh A vs B: tilt -> fake in the heavier side, balance -> fake in C. Then weigh 1 vs 1
of those three: tilt -> the heavier coin, balance -> the third. A balance gives THREE outcomes (left, right, level),
so 2 weighings separate 3 x 3 = 9 cases. Comparing pairs needs up to 4 weighings (4 pairs + the leftover).
Shown case: the fake is coin 7 (group C), so the first weighing balances, then 7 vs 8 tilts to 7.
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["تسع", "الذهب", "مزيفة", "أثقل", "ميزان", "أوزان", "بوزنتين", "أربع", "مرات", "الحل", "ثلاثا", "وثلاثا",
             "وثلاث", "مال", "تعادل", "الثالثة", "ثلاث", "وزنتان", "خطأ", "والسر", "ثلاثة", "التعليقات", "تابعنا",
             "السويس"]

P = lambda target, dist, yaw, pitch, lens=32: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
ROOM = {"bg": "grad:2a1a4a:120a24", "clouds": False, "vignette": 0.3}
THINK = {"bg": "grad:1d3d7a:0b1a3a", "clouds": False, "vignette": 0.35}
FAKE = 7
GROUP_COL = ("blue", "green", "orange")


# ============================ props ============================
def table(S):
    K.box("table", (0, 0, -0.25), (40, 40, 0.5), "wood")


def coin(name, loc, col="coin", parent=None):
    root = K.empty(name, loc, parent)
    K.cyl(name + "_c", (0, 0, 0.1), 0.42, 0.2, col, parent=root, verts=28)
    K.cyl(name + "_f", (0, 0, 0.205), 0.3, 0.02, "coin_d", parent=root, verts=28)
    return root


def balance(S, loc=(0, 2.5, 0)):
    """two-pan balance: base, post, a beam that tilts, two pans hanging under its ends."""
    root = K.empty("bal", loc)
    K.cyl("bal_base", (0, 0, 0.15), 1.2, 0.3, "gold", parent=root, r2=0.9)
    K.cyl("bal_post", (0, 0, 2.3), 0.16, 4.0, "gold", parent=root)
    K.sphere("bal_top", (0, 0, 4.4), 0.3, "gold", parent=root)
    S.beam = K.empty("bal_beam", (0, 0, 4.2), root)
    K.box("bal_bar", (0, 0, 0), (4.8, 0.18, 0.18), "gold", parent=S.beam, bevel=0.05)
    S.pans = []
    for sd in (-1, 1):
        hook = K.empty("hook%d" % sd, (2.3 * sd, 0, 0), S.beam)
        pan = K.empty("pan%d" % sd, (0, 0, -2.2), hook)
        K.cyl("pan_d%d" % sd, (0, 0, 0), 1.0, 0.14, "gold", parent=pan, r2=0.8)
        for k in range(3):
            a = 2 * math.pi * k / 3
            K.cyl_between("chain%d_%d" % (sd, k), (0.8 * math.cos(a), 0.8 * math.sin(a), 0.1), (0, 0, 2.2), 0.03, "gold",
                          parent=pan)
        S.pans.append((hook, pan))
    S.bal = root
    return root


def tilt(S, ang):
    """ang > 0: right pan down."""
    S.beam.rotation_euler.y = ang
    for hook, pan in S.pans:
        hook.rotation_euler.y = -ang        # pans hang straight down


def pan_pos(S, side, k, n):
    """world position for coin k of n stacked in a pan (side 0 = left, 1 = right)."""
    hook, pan = S.pans[side]
    K.bpy.context.view_layer.update()
    m = pan.matrix_world
    ox, oy = ((-0.42, -0.25), (0.42, -0.25), (0.0, 0.42))[k % 3] if n > 1 else (0.0, 0.0)
    return (m.translation.x + ox, m.translation.y + oy, m.translation.z + 0.08)


def grid_xy(i, y=-2.0, grouped=False):
    """3 x 3: group g = row (A nearest the balance), coin k = column."""
    g, k = divmod(i, 3)
    return ((k - 1) * 1.15, y - g * (1.15 + (0.45 if grouped else 0.0)))


def coins_row(S, n=9, y=-2.0, cols=GROUP_COL, grouped=False):
    S.coins = []
    for i in range(n):
        x, yy = grid_xy(i, y, grouped)
        c = coin("coin%d" % i, (x, yy, 0), col="coin")
        S.coins.append(c)
        S.anchors["c%d" % i] = (x, yy, 0.6)
    return S.coins


def ring(name, loc, col):
    return K.torus(name, loc, 0.52, 0.06, col)


# ============================ shots ============================
def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # 1 hook: nine identical gold coins, one fake and heavier
    def b(S):
        table(S); coins_row(S)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, -3.2, 0), 11, -20, 48, 30), P((0, -3.2, 0), 9, 0, 40, 30))
        for i, c in enumerate(S.coins):
            c.location.z = 0.25 * abs(math.sin(t * 4 + i)) * (1 - K.seg(t, T.w(0, 6), T.w(0, 7)))
            c.scale = (max(0.02, K.back_out(K.seg(t, 0.1 * i, 0.1 * i + 0.3))),) * 3
        S.coins[FAKE].location.z = -0.05 * K.seg(t, T.w(0, 12), T.w(0, 12) + 0.3)
    add(0.0, b, a, "coins", ROOM)

    # 2 a two-pan balance, no weights
    def b(S):
        table(S); balance(S, (0, 1.0, 0))
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 1, 2.6), 13, -25, 10, 30), P((0, 1, 2.6), 11, -5, 8, 30))
        tilt(S, 0.08 * math.sin(t * 2.2) * (1 - u))
    add(T.l0(1), b, a, "balance", ROOM)

    # 3 only two weighings
    def b(S):
        table(S); balance(S, (0, 1.0, 0)); coins_row(S, y=-1.6)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, -1.0, 2.0), 15, 0, 22, 30), P((0, -1.0, 2.0), 13, 0, 20, 30))
        tilt(S, 0.0)
    add(T.l0(2), b, a, "two", ROOM)

    # 4 pair by pair could take four weighings
    def b(S):
        table(S); balance(S, (0, 1.0, 0)); coins_row(S, y=-1.6)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, -1.0, 2.0), 15, 10, 22, 30), P((0, -1.0, 2.0), 14, -10, 20, 30))
        tri = (T.l1(3) - T.w(3, 1)) / 4
        for p in range(4):
            t0 = T.w(3, 1) + tri * p
            g = K.seg(t, t0, t0 + tri)
            on = 0 < g < 1
            for side in (0, 1):
                i = 2 * p + side
                if on:
                    S.coins[i].location = pan_pos(S, side, 0, 1)
                elif t >= t0 + tri:
                    S.coins[i].location = grid_xy(i, -1.6) + (0.0,)
        tilt(S, 0.02 * math.sin(t * 8))
    add(T.l0(3), b, a, "pairs", ROOM)

    # 5 pause: how do you find it in two?
    def b(S):
        table(S); coins_row(S)
    def a(S, u, lt, t):
        K.cam_orbit((0, -3.2, 0), 11, -30 + 60 * u, 55, 30)
    add(T.l0(4), b, a, "pause", THINK)

    # 6 the solution: three groups of three
    def b(S):
        table(S); coins_row(S, grouped=True)
        S.rings = [ring("rg%d" % i, grid_xy(i, -2.0, True) + (0.03,), GROUP_COL[i // 3]) for i in range(9)]
    def a(S, u, lt, t):
        K.cam_path(u, P((0, -3.6, 0), 11, 0, 62, 30), P((0, -3.6, 0), 10, 0, 58, 30))
        for i, r in enumerate(S.rings):
            g = K.seg(t, T.w(5, 4 + i // 3), T.w(5, 4 + i // 3) + 0.3)
            r.scale = (max(0.02, K.back_out(g)),) * 3
    add(T.l0(5), b, a, "groups", ROOM)

    def weigh1(S):
        table(S); balance(S, (0, 1.0, 0)); coins_row(S, y=-1.6, grouped=True)
        S.anchors.update(gC=(0, -1.6 - 2 * 1.6, 0.8))

    def place_groups(S, t, t_on):
        g = K.ease(K.seg(t, t_on, t_on + 0.6))
        for i in range(6):
            side = i // 3
            p0 = grid_xy(i, -1.6, True) + (0.0,)
            p1 = pan_pos(S, side, i % 3, 3)
            S.coins[i].location = tuple(p0[j] + (p1[j] - p0[j]) * g for j in range(3))
            S.coins[i].location.z += 1.5 * math.sin(math.pi * g)

    # 7 group A on the left pan, group B on the right
    def b(S):
        weigh1(S)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, -0.5, 2.2), 15, -10, 14, 30), P((0, -0.5, 2.2), 13, 0, 12, 30))
        tilt(S, 0.0)
        place_groups(S, t, T.w(6, 1))
    add(T.l0(6), b, a, "weigh1", ROOM)

    # 8 if it tilts, the fake is in the heavier pan (what-if: shown tilting right, then back)
    def b(S):
        weigh1(S)
        S.ghost = True
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 1.0, 2.6), 12, -15, 10, 30), P((0, 1.0, 2.6), 10.5, -5, 8, 30))
        tilt(S, 0.22 * K.ease(K.seg(t, T.w(7, 1), T.w(7, 2))))
        place_groups(S, t, -10)
    add(T.l0(7), b, a, "ifTilt", dict(ROOM, sat=0.95))

    # 9 here it balances: the fake is in the third group
    def b(S):
        weigh1(S)
        S.rings = [ring("rg%d" % i, grid_xy(i, -1.6, True) + (0.03,), "orange") for i in range(6, 9)]
    def a(S, u, lt, t):
        K.cam_path(u, P((0, -1.0, 2.0), 14, 5, 22, 30), P((0, -2.5, 1.0), 11, 10, 34, 30))
        tilt(S, 0.04 * math.sin(t * 9) * (1 - K.seg(t, T.w(8, 1), T.w(8, 1) + 0.6)))
        place_groups(S, t, -10)
        for i, r in enumerate(S.rings):
            r.scale = (max(0.02, K.back_out(K.seg(t, T.w(8, 4) + 0.1 * i, T.w(8, 4) + 0.1 * i + 0.3))),) * 3
    add(T.l0(8), b, a, "level", ROOM)

    def weigh2(S):
        table(S); balance(S, (0, 1.0, 0))
        S.coins = [coin("coin%d" % i, (1.15 * (i - 7), -2.0, 0)) for i in range(6, 9)]
        S.anchors.update(c6=(-1.15, -2.0, 0.8), c7=(0, -2.0, 0.8), c8=(1.15, -2.0, 0.8))

    def place_two(S, t, t_on):
        g = K.ease(K.seg(t, t_on, t_on + 0.6))
        for j, side in ((0, 0), (1, 1)):
            p0 = (1.15 * (j - 1), -2.0, 0.0)
            p1 = pan_pos(S, side, 0, 1)
            S.coins[j].location = tuple(p0[k] + (p1[k] - p0[k]) * g for k in range(3))
            S.coins[j].location.z += 1.5 * math.sin(math.pi * g)

    # 10 now three are left: one on each pan
    def b(S):
        weigh2(S)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, -0.5, 2.2), 15, -10, 14, 30), P((0, -0.5, 2.2), 13, 0, 12, 30))
        tilt(S, 0.0)
        place_two(S, t, T.w(9, 4))
    add(T.l0(9), b, a, "weigh2", ROOM)

    # 11 it tilts: that's the fake (coin 7 = the right pan here); if level, it would be the third
    def b(S):
        weigh2(S)
        S.star = K.torus("star", (0, 0, 0), 0.6, 0.07, "red")
    def a(S, u, lt, t):
        K.cam_path(u, P((1.5, 1.0, 2.0), 11, 10, 10, 30), P((2.5, 1.0, 1.6), 9, 15, 8, 30))
        tilt(S, 0.24 * K.ease(K.seg(t, T.w(10, 1), T.w(10, 2))))
        place_two(S, t, -10)
        S.star.location = pan_pos(S, 1, 0, 1)
        S.star.location.z += 0.15
        S.star.scale = (max(0.02, K.back_out(K.seg(t, T.w(10, 3), T.w(10, 3) + 0.3))),) * 3
    add(T.l0(10), b, a, "found", ROOM)

    # 12 two weighings, no mistake
    def b(S):
        table(S)
        S.c = coin("fake", (0, 0, 0))
        S.c.scale = (2.2, 2.2, 2.2)
    def a(S, u, lt, t):
        K.cam_orbit((0, 0, 0.6), 9, 360 * u * 0.4, 35, 30)
        S.c.location.z = 0.4 + 0.3 * math.sin(t * 3)
        S.c.rotation_euler.x = 0.4 * math.sin(t * 2)
    add(T.l0(11), b, a, "win", ROOM)

    # 13 the secret: a balance has THREE answers (left, right, level)
    def b(S):
        S.bals = []
        for k, x in enumerate((-7.5, 0, 7.5)):
            K.box("table%d" % k, (x, 0, -0.25), (7, 8, 0.5), ("blue", "green", "orange")[k])
        # right of frame first (Arabic reads right to left): right pan down, then left pan down, then level
        for k, x in enumerate((7.5, 0, -7.5)):
            s2 = S.__class__(anchors={})
            balance(s2, (x, 0.5, 0))
            S.bals.append(s2)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0.5, 2.6), 42, 0, 10, 26), P((0, 0.5, 2.6), 39, 0, 8, 26))
        for k, s2 in enumerate(S.bals):
            ang = (0.22, -0.22, 0.0)[k] * K.ease(K.seg(t, T.w(12, 10 + 2 * k), T.w(12, 10 + 2 * k) + 0.4))
            tilt(s2, ang)
    add(T.l0(12), b, a, "three", THINK)

    # 14 tomorrow: how the Suez Canal was dug through the desert
    def b(S):
        K.box("sand", (0, 0, -0.5), (400, 400, 1), "sand")
        K.box("canal", (0, 40, -0.4), (14, 200, 1.0), "water")
        S.ship = K.empty("ship", (0, -20, 0.3))
        K.box("hull", (0, 0, 0.6), (4, 14, 1.6), "red", parent=S.ship, bevel=0.3)
        K.box("deck", (0, 1.5, 2.0), (3.2, 6, 1.4), "white", parent=S.ship)
        K.cyl("funnel", (0, 2.0, 3.6), 0.6, 2.0, "dark", parent=S.ship)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, -10, 2), 30, -30, 14, 26), P((0, 10, 2), 40, -15, 18, 26))
        S.ship.location.y = -20 + 10 * u
    add(T.w(13, 5), b, a, "teaser", {"bg": "desert", "sun": (0.45, -0.6, 0.55)})
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y, W_, G, R = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90)
    add(type="text", t0=0.0, t1=T.w(0, 8), text="9 قطع… واحدة مزيفة", x=0.5, y=0.14, size=120, fill=Y)
    add(type="emoji", t0=T.w(0, 10), t1=T.l1(0) + 0.1, code="2753", x=0.5, y=0.25, size=160, rot=8)
    add(type="card", t0=T.w(0, 11), t1=T.l1(0) + 0.1, text="أثقل!", x=0.5, y=0.14, size=130, bg=R, rot=-4)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="ميزان بلا أوزان", x=0.5, y=0.14, size=105, bg=(255, 214, 40))
    add(type="text", t0=T.w(2, 4), t1=T.l1(2) + 0.1, text="2", x=0.5, y=0.14, size=260, fill=Y)
    tri = (T.l1(3) - T.w(3, 1)) / 4
    for p in range(4):
        add(type="text", t0=T.w(3, 1) + tri * p, t1=T.w(3, 1) + tri * (p + 1), text=str(p + 1), x=0.5, y=0.14,
            size=220, fill=R if p > 1 else W_)
    add(type="card", t0=T.w(4, 0), t1=T.w(4, 4), text="بوزنتين فقط؟", x=0.5, y=0.14, size=115, bg=(255, 214, 40))
    add(type="emoji", t0=T.w(4, 4), t1=T.w(4, 6), code="23f8", x=0.5, y=0.15, size=200)
    add(type="card", t0=T.w(4, 6), t1=T.l1(4) + 0.1, text="اكتب جوابك", x=0.5, y=0.14, size=105, bg=W_)
    add(type="emoji", t0=T.w(4, 7), t1=T.l1(4) + 0.1, code="1f447", x=0.5, y=0.24, size=130)
    add(type="card", t0=T.l0(5), t1=T.w(5, 1), text="الحل", x=0.5, y=0.14, size=140, bg=R, rot=-6)
    add(type="text", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="ثلاثا وثلاثا وثلاثا", x=0.5, y=0.14, size=150, fill=Y)
    add(type="text", t0=T.w(6, 1), t1=T.l1(6) + 0.1, text="الوزنة 1", x=0.5, y=0.14, size=120, fill=W_)
    add(type="card", t0=T.w(7, 3), t1=T.l1(7) + 0.1, text="في الكفة الأثقل", x=0.5, y=0.14, size=100, bg=W_)
    add(type="card", t0=T.w(8, 1), t1=T.l1(8) + 0.1, text="تعادل!", x=0.5, y=0.14, size=130, bg=G)
    add(type="card", t0=T.w(8, 4), t1=T.l1(8) + 0.1, text="المجموعة الثالثة", anchor="gC", dy=-140, size=85, bg=(255, 170, 70))
    add(type="text", t0=T.w(9, 4), t1=T.l1(9) + 0.1, text="الوزنة 2", x=0.5, y=0.14, size=120, fill=W_)
    add(type="card", t0=T.w(10, 3), t1=T.w(10, 4), text="عرفتها!", x=0.5, y=0.14, size=125, bg=G)
    add(type="card", t0=T.w(10, 4), t1=T.l1(10) + 0.1, text="وإن لم يمل: الثالثة", x=0.5, y=0.14, size=90, bg=W_)
    add(type="text", t0=T.l0(11), t1=T.l1(11) + 0.1, text="2 فقط!", x=0.5, y=0.14, size=170, fill=Y)
    add(type="emoji", t0=T.w(11, 2), t1=T.l1(11) + 0.1, code="2728", x=0.8, y=0.24, size=150)
    add(type="text", t0=T.w(12, 5), t1=T.w(12, 8), text="2؟", x=0.5, y=0.14, size=200, fill=W_)
    add(type="text", t0=T.w(12, 8), t1=T.l1(12) + 0.1, text="3", x=0.5, y=0.14, size=260, fill=Y)
    add(type="card", t0=T.w(12, 10), t1=T.l1(12) + 0.1, text="يمينًا", x=0.82, y=0.3, size=80, bg=W_)
    add(type="card", t0=T.w(12, 12), t1=T.l1(12) + 0.1, text="يسارًا", x=0.5, y=0.3, size=80, bg=W_)
    add(type="card", t0=T.w(12, 14), t1=T.l1(12) + 0.1, text="تعادل", x=0.18, y=0.3, size=80, bg=W_)
    add(type="card", t0=T.l0(13), t1=T.w(13, 5), text="تابعنا", x=0.42, y=0.14, size=110, bg=(255, 214, 40))
    add(type="emoji", t0=T.l0(13) + 0.1, t1=T.w(13, 5), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(13, 5), t1=T.l1(13) + 0.6, text="قناة السويس", x=0.5, y=0.14, size=100, bg=W_)
    add(type="emoji", t0=T.w(13, 8), t1=T.l1(13) + 0.6, code="1f6a2", x=0.5, y=0.25, size=150)
    return O


def sfx(T):
    S = [("coins", 0.1), ("pop", T.w(0, 10)), ("boing", T.w(0, 12)), ("clang", T.w(1, 1)), ("ding", T.w(2, 4))]
    tri = (T.l1(3) - T.w(3, 1)) / 4
    S += [("tick", T.w(3, 1) + tri * p) for p in range(4)]
    S += [("boing", T.w(3, 8)), ("sting", T.w(4, 4)), ("countdown", T.w(4, 6)), ("countdown", T.w(4, 7)),
          ("stamp", T.l0(5)), ("pop", T.w(5, 4)), ("pop", T.w(5, 5)), ("pop", T.w(5, 6)), ("coins", T.w(6, 1)),
          ("clang", T.w(7, 1) + 0.3), ("ding", T.w(8, 1)), ("pop", T.w(8, 4)), ("coins", T.w(9, 4)),
          ("clang", T.w(10, 1) + 0.3), ("ding", T.w(10, 3)), ("ding", T.l0(11)), ("laugh", T.w(11, 2), -8),
          ("pop", T.w(12, 8)), ("clang", T.w(12, 9) + 0.3), ("clang", T.w(12, 11) + 0.3), ("ding", T.w(12, 13) + 0.3),
          ("ding", T.l0(13)), ("riser", T.w(13, 5), -4)]
    S += [("riser", T.l0(5) - 2.6, -4)]
    return S


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled while the slow pair-by-pair way drags and while you think; stop; full + lifted at «الحل»."""
    return [("muffle", T.l0(3), T.l0(5) - 0.7), ("cut", T.l0(5) - 0.7, T.l0(5)), ("lift", T.l0(5), T.l0(6)),
            ("lift", T.l0(11), T.l1(11))]
