"""FS-Q044 «لغز القارب والحجر» — the boat and the stone in a pool.

A floating body displaces its own weight of water; a sunken body displaces only its own volume. The stone in the
boat therefore displaces water weighing as much as the stone (about 2.7 times its volume for granite); lying on the
bottom it displaces only its volume. Less water is displaced, so the level falls. (A famous puzzle that, as the
story goes, caught out Gamow, Oppenheimer and Bloch.)

Cross-section of a tank: x to the right, z up, camera on -y; the front half of the water is cut away (y > 0 only),
so the hull and the stone at y = 0 are seen in front of the water.
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["القارب", "الحجر", "الثقيل", "يرتفع", "ينخفض", "وزن", "ثقيل", "صغير", "أضعاف", "حجم", "السطح",
             "الفيزياء"]

POOLK = {"bg": "grad:d8f4ff:fff6e0", "clouds": False, "vignette": 0.2}
SUNNY = {"bg": "grad:7cc8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}

FLOOR = -4.5
DROP = 0.22          # level drop (exaggerated for the eye)
RISE = 0.35          # how much the empty boat rises
SIDE = 0.8           # stone edge; the comparison cubes use the same edge
RATIO = 2.7          # granite is about 2.7 times as dense as water


def tank(S):
    K.box("tank_floor", (0, 0.2, FLOOR - 0.2), (7.0, 3.6, 0.4), "grey")
    walls = [K.box("tank_back", (0, 1.8, FLOOR / 2 + 0.6), (7.0, 0.2, -FLOOR + 1.6), "white"),
             K.box("tank_l", (-3.4, 0.2, FLOOR / 2 + 0.6), (0.2, 3.6, -FLOOR + 1.6), "grey"),
             K.box("tank_r", (3.4, 0.2, FLOOR / 2 + 0.6), (0.2, 3.6, -FLOOR + 1.6), "grey")]
    K.join(walls, "tank_walls")
    S.water = K.box("water", (0, 0.85, FLOOR / 2), (6.6, 1.7, -FLOOR), "water")
    S.boat = K.empty("boat", (0, 0, 0))
    K.poly_prism("hull", [(-0.9, -0.5), (0.9, -0.5), (1.35, 0.3), (-1.35, 0.3)], 1.3, "wood", parent=S.boat)
    K.box("deck", (0, 0, 0.31), (2.3, 1.1, 0.04), "wood_d", parent=S.boat)
    S.stone = K.box("stone", (0, 0, 0), (SIDE, SIDE, SIDE), "rockbed", bevel=0.12)
    S.old = K.box("old_level", (0, -0.75, 0), (6.8, 0.04, 0.05), "ink")
    S.lvl_up = PR.arrow3d("lvl_up", (2.6, -0.8, 0.3), (2.6, -0.8, 1.5), "red", r=0.1, head=0.35)
    S.lvl_dn = PR.arrow3d("lvl_dn", (2.6, -0.8, -0.3), (2.6, -0.8, -1.5), "lime", r=0.1, head=0.35)
    S.anchors.update(tank=(0, 0, 3.2), boat=(0, 0, 1.6), level=(2.6, 0, 1.8))


def set_level(S, L):
    S.water.scale = (1, 1, (L - FLOOR) / -FLOOR)
    S.water.location = (0, 0.85, (FLOOR + L) / 2)


def stone_on_boat(S, boat_z):
    return (0.0, 0.0, boat_z + 0.33 + SIDE / 2)


def solar_panel(S, loc=(0, 0, 0), tilt=0.5, nx=6, nz=10):
    """a framed solar panel of nx x nz cells on a stand, tilted toward the sun (teaser of FS-H045)."""
    S.panel = K.empty("panel", loc, rot=(tilt, 0, 0))
    w, h = 0.62 * nx, 0.62 * nz
    K.box("p_frame", (0, 0.06, 0), (w + 0.3, 0.12, h + 0.3), "grey", parent=S.panel)
    cells = [K.box("cell%d_%d" % (i, j), (-w / 2 + 0.31 + 0.62 * i, -0.02, -h / 2 + 0.31 + 0.62 * j),
                   (0.56, 0.06, 0.56), "navy", parent=S.panel) for i in range(nx) for j in range(nz)]
    K.join(cells, "p_cells")
    lines = [K.box("bus%d" % i, (-w / 2 + 0.31 + 0.62 * i, -0.06, 0), (0.03, 0.02, h - 0.1), "white", parent=S.panel)
             for i in range(nx)]
    K.join(lines, "p_bus")
    legs = [K.cyl_between("leg%d" % k, (loc[0] + x, loc[1] + 0.8, loc[2] - h / 2 - 1.2), (loc[0] + x, loc[1] + 0.3,
                                                                                            loc[2]), 0.12, "conc_d")
            for k, x in enumerate((-w / 3, w / 3))]
    K.join(legs, "p_legs")
    S.anchors.update(panel=(loc[0], loc[1], loc[2] + h / 2 + 1.2))
    return S.panel


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- the puzzle ----------------
    def b0(S):
        tank(S)

    def a0(S, u, lt, t):
        throw = K.seg(t, T.w(2, 0), T.w(2, 4))           # stone flies out of the boat
        sink = K.seg(t, T.w(2, 4), T.l1(2))              # and sinks to the bottom
        boat_z = RISE * K.ease(K.seg(t, T.w(2, 1), T.w(2, 4))) + 0.04 * math.sin(2 * t)
        S.boat.location = (0, 0, boat_z)
        if throw <= 0:
            p = stone_on_boat(S, boat_z)
            s = 1.0 + 0.15 * math.sin(math.pi * K.seg(t, T.w(1, 2), T.w(1, 2) + 0.5))
            S.stone.scale = (s, s, s)
        elif sink <= 0:
            a = stone_on_boat(S, 0.0)
            p = (a[0] + 1.8 * throw, 0.0, a[2] + 1.6 * math.sin(math.pi * throw) - (a[2] + 0.1) * throw * throw)
        else:
            p = (1.8, 0.0, 0.0 - (0.0 - (FLOOR + SIDE / 2)) * K.ease(sink))
        S.stone.location = p
        L_ = -DROP * K.ease(K.seg(t, T.w(6, 1), T.l1(6)))
        set_level(S, L_)
        K.hide(S.old, t < T.l0(3))
        blink = math.sin(7 * t) > 0
        K.hide(S.lvl_up, not ((T.l0(3) <= t < T.l1(3) and blink) or (T.l0(5) <= t < T.l1(5))))
        K.hide(S.lvl_dn, not ((T.l0(3) <= t < T.l1(3) and not blink) or t >= T.l0(6)))
        K.cam_orbit((0, 0, -0.9), 18.5 - 1.0 * u, -6 + 6 * u, 10, 28)
    add(0.0, b0, a0, "pool", POOLK)

    # ---------------- why: weight in the boat, volume on the bottom ----------------
    def b1(S):
        tank(S)
        S.cubesL = [K.box("cl%d" % k, (0, 0, 0), (SIDE, SIDE, SIDE), "water_d") for k in range(3)]
        S.cubeR = K.box("cr", (0, 0, 0), (SIDE, SIDE, SIDE), "water_d")
        S.shelfL = K.box("shelfL", (-2.3, 0, 1.6), (1.3, 1.2, 0.12), "wood_d")
        S.shelfR = K.box("shelfR", (2.3, 0, 1.6), (1.3, 1.2, 0.12), "wood_d")
        S.anchors.update(cubesL=(-2.3, 0, 4.5), cubeR=(2.3, 0, 3.0), stone=(0, 0, 1.8), bottom=(1.8, 0, -2.2))

    def a1(S, u, lt, t):
        down = K.ease(K.seg(t, T.w(10, 1), T.w(10, 3)))
        boat_z = RISE * down + 0.04 * math.sin(2 * t)
        S.boat.location = (0, 0, boat_z)
        a = stone_on_boat(S, boat_z)
        b = (1.8, 0.0, FLOOR + SIDE / 2)
        S.stone.location = (a[0] + (b[0] - a[0]) * down, 0, a[2] + (b[2] - a[2]) * down + 1.2 * math.sin(math.pi * down))
        pul = 1.0 + 0.15 * math.sin(math.pi * K.seg(t, T.w(8, 0), T.w(8, 0) + 0.5))
        S.stone.scale = (pul, pul, pul)
        # stack of displaced water while the stone is in the boat: 2.7 stone volumes
        g = K.ease(K.seg(t, T.w(7, 4), T.w(7, 4) + 0.8))
        full = (1.0, 1.0, RATIO - 2.0)
        for k, c in enumerate(S.cubesL):
            f = K.clamp(g * 3 - k, 0, 1)
            hz = SIDE * full[k]
            c.scale = (1, 1, max(0.01, full[k] * f))
            c.location = (-2.3, 0, 1.66 + (SIDE + 0.05) * k + hz * f / 2)
            K.hide(c, f <= 0)
        r = K.ease(K.seg(t, T.w(10, 5), T.w(10, 5) + 0.6))
        S.cubeR.scale = (1, 1, max(0.01, r))
        S.cubeR.location = (2.3, 0, 1.66 + SIDE * r / 2)
        K.hide(S.cubeR, r <= 0)
        K.hide(S.shelfR, t < T.l0(10))
        set_level(S, -DROP * K.ease(K.seg(t, T.w(11, 2), T.l1(11))))
        K.hide(S.old, t < T.l0(11))
        K.hide(S.lvl_up, True)
        K.hide(S.lvl_dn, t < T.w(11, 3))
        K.cam_orbit((0, 0, 0.6), 19.0, -4 + 4 * u, 8, 28)
    add(T.l0(7), b1, a1, "why", POOLK)

    # ---------------- even great physicists ----------------
    def b2(S):
        tank(S)
        S.stone.location = (1.8, 0, FLOOR + SIDE / 2)
        S.boat.location = (0, 0, RISE)
        set_level(S, -DROP)
        K.hide(S.old, True)
        K.hide(S.lvl_up, True)
        K.hide(S.lvl_dn, True)
        S.prof = [K.Bean("prof%d" % k, (x, -4.0, FLOOR - 0.4), body=c, h=1.9, hat=None, rot=0.0)
                  for k, (x, c) in enumerate(((-2.1, "white"), (0.0, "navy"), (2.1, "purple")))]
        S.anchors.update(profs=(0, -4.0, 0.4))

    def a2(S, u, lt, t):
        for k, b in enumerate(S.prof):
            b.pose(t + 0.4 * k, brow=0.7, arms=(0.9, 0.25), look=(0.2 * (1 - k), 0.4), mouth=0.3)
        K.cam_orbit((0, -2.0, -1.6), 19.0 - 1.5 * u, -8 + 8 * u, 12, 28)
    add(T.l0(12), b2, a2, "profs", POOLK)

    # ---------------- teaser: a solar panel ----------------
    def bt(S):
        K.box("grass", (0, 0, -6.0), (80, 80, 0.4), "grass")
        solar_panel(S, (0, 0, -1.0))
        S.sunb = K.sphere("sunball", (4.5, 8.0, 6.5), 1.4, "yellow", seg=20, rings=12)

    def at(S, u, lt, t):
        K.cam_orbit((0, 0, -1.0), 19.0 - 1.5 * u, -24 + 8 * u, 16, 28)
    add(T.w(13, 4), bt, at, "teaser", SUNNY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R_, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(1, 2), text="يرتفع أم ينخفض؟", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="card", t0=T.w(1, 2), t1=T.l1(1) + 0.1, text="الحجر الكبير الوزن", x=0.5, y=0.12, size=105, bg=W_)
    add(type="card", t0=T.w(3, 1), t1=T.l1(3) + 0.1, text="يرتفع أم ينخفض؟", x=0.5, y=0.12, size=100, bg=Y_)
    add(type="emoji", t0=T.l0(4), t1=T.l1(4) + 0.1, code="23f8", x=0.5, y=0.13, size=150)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(5, 4), t1=T.l1(5) + 0.1, text="يرتفع؟", x=0.5, y=0.12, size=120, bg=W_)
    add(type="emoji", t0=T.l0(6), t1=T.w(6, 1), code="274c", x=0.5, y=0.24, size=130)
    add(type="card", t0=T.w(6, 1), t1=T.l1(6) + 0.1, text="ينخفض", x=0.5, y=0.12, size=125, bg=G_)
    add(type="emoji", t0=T.w(6, 1), t1=T.l1(6) + 0.1, code="2705", x=0.5, y=0.24, size=120)
    add(type="card", t0=T.w(7, 4), t1=T.l1(7) + 0.1, text="بقدر وزن الحجر", x=0.5, y=0.1, size=100, bg=W_)
    add(type="card", t0=T.w(8, 1), t1=T.l1(8) + 0.1, text="وزن كبير", anchor="stone", dy=-40, size=105, bg=R_)
    add(type="card", t0=T.w(8, 4), t1=T.l1(8) + 0.1, text="حجم صغير", x=0.5, y=0.1, size=105, bg=W_)
    add(type="card", t0=T.w(9, 4), t1=T.l1(9) + 0.1, text="أضعاف حجم الحجر", anchor="cubesL", dy=-30, size=85, bg=Y_)
    add(type="card", t0=T.w(10, 5), t1=T.l1(10) + 0.1, text="حجم الحجر", anchor="cubeR", dy=-30, size=90, bg=W_)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="وينخفض السطح", x=0.5, y=0.1, size=100, bg=G_)
    add(type="card", t0=T.w(12, 4), t1=T.l1(12) + 0.1, text="علماء الفيزياء", x=0.5, y=0.12, size=105, bg=Y_)
    add(type="card", t0=T.l0(13), t1=T.w(13, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(13, 4), t1=T.l1(13) + 0.6, text="غدا: الألواح الشمسية", x=0.5, y=0.14, size=95, bg=W_)
    return O


def sfx(T):
    return [("splash", 0.1, -12), ("thud", T.w(1, 2), -8), ("whoosh", T.w(2, 0), -8), ("splash", T.w(2, 4), -4),
            ("bubble", T.w(2, 5), -8), ("pop", T.w(3, 1)), ("sting", T.l0(4)), ("stamp", T.w(5, 4)),
            ("ding", T.w(6, 1)), ("pour", T.w(7, 4), -10), ("thud", T.w(8, 1), -6), ("pop", T.w(9, 4)),
            ("splash", T.w(10, 3), -6), ("pop", T.w(10, 5)), ("ding", T.w(11, 3)), ("laugh", T.w(12, 4), -10),
            ("ding", T.l0(13)), ("whoosh", T.w(13, 4), -6)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before 'but it falls'; lift on the answer."""
    return [("muffle", T.l0(4), T.l1(4)), ("cut", T.l1(5), T.l0(6)), ("lift", T.l0(6), T.l1(6))]
