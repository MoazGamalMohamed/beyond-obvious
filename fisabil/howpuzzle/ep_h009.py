"""FS-H009 «كيف تعبر السفن الجبل في قناة بنما» — the Panama Canal locks lift ships with water alone.

Facts (Panama Canal Authority): Gatun Lake lies about 26 m above sea level, about eight storeys; ships climb to it in
three lock steps and come down three steps on the other side; each chamber has a pair of gates at each end; the water
runs by gravity from the lake through large culverts under the chamber floors (no pumps); each transit of the
original locks sends about 200 million litres of fresh water to the sea; the heavy rainfall refills the lake.

The picture is a cut-away profile: the front of the lock walls is removed so the water and the ship are seen from
the side (camera yaw 0 looks along +y). x runs from the Atlantic (left) to the Pacific (right).
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["السفن", "الجبل", "بنما", "الهادئ", "الأطلسي", "غاتون", "ثمانية", "طوابق", "بالماء", "وحده",
             "أحواض", "بوابتان", "الأنابيب", "فيمتلئ", "وتطفو", "ثلاث", "درجات", "مضخة", "مئتي", "مليون",
             "الأمطار", "حبلان", "يحترقان"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
DAY = {"bg": "grad:8fd3ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
MAP = {"bg": "grad:7fd3ff:2f8fe8", "clouds": False}
RAIN = {"bg": "grad:7d8aa6:c9d3e6", "clouds": False}
NIGHT = {"bg": "grad:1a1030:3a2060", "clouds": False, "vignette": 0.35}

DH = 2.6                                   # one lock step (about 8.7 m); lake = 3 steps above the sea
CH = {"A0": -17.0, "A1": -11.0, "A2": -5.0, "P2": 11.0, "P1": 17.0, "P0": 23.0}
STEP = {"A0": 0, "A1": 1, "A2": 2, "P2": 2, "P1": 1, "P0": 0}
GATES = [-20.0, -14.0, -8.0, -2.0, 8.0, 14.0, 20.0, 26.0]
HL = 3.0                                   # half length of a chamber
LAKE = (-2.0, 8.0)
FRONT, BACK = -3.2, 3.6


def floor_z(name):
    return STEP[name] * DH - 1.6


# ============================ world ============================
def world(S):
    K.box("sea_A", (-51, 12, -0.25), (62, 80, 0.5), "water")
    K.box("sea_P", (57, 12, -0.25), (62, 80, 0.5), "water")
    K.box("seabed", (3, 12, -2.6), (200, 80, 0.4), "sand_d")
    # the ground under and around the locks: one profile under the floors (front part, cut at y = FRONT) ...
    pts = [(-20.0, -2.4)]
    for nm in ("A0", "A1", "A2"):
        x = CH[nm]
        pts += [(x - HL, floor_z(nm)), (x + HL, floor_z(nm))]
    pts += [(LAKE[0], 3 * DH - 2.2), (LAKE[1], 3 * DH - 2.2)]
    for nm in ("P2", "P1", "P0"):
        x = CH[nm]
        pts += [(x - HL, floor_z(nm)), (x + HL, floor_z(nm))]
    pts += [(26.0, -2.4)]
    poly = [(-20.0, -6.0)] + pts + [(26.0, -6.0)]
    K.poly_prism("ground_f", poly[::-1], BACK - FRONT, "clay", loc=(0, (FRONT + BACK) / 2, 0))
    # concrete back walls of the chambers (one solid), a green hill far behind
    walls = []
    for nm, x in CH.items():
        top = (STEP[nm] + (1 if nm.startswith("A") else 2) - (0 if nm.startswith("A") else 1)) * DH + 0.6
        walls.append(K.box("bw_" + nm, (x, BACK + 0.3, (floor_z(nm) + top) / 2), (2 * HL, 0.6, top - floor_z(nm)), "concrete"))
    walls.append(K.box("bw_L", ((LAKE[0] + LAKE[1]) / 2, BACK + 0.3, (3 * DH - 2.2 + 3 * DH + 0.6) / 2),
                       (LAKE[1] - LAKE[0], 0.6, 2.8), "concrete"))
    K.join(walls, "backwall")
    K.sphere("mount", (3, 34, -8), 1, "grass", scale=(40, 26, 18), seg=32, rings=16)
    K.sphere("mount2", (-30, 50, -10), 1, "grass_d", scale=(30, 22, 20), seg=24, rings=12)
    # water in every chamber + the lake strip in the cut
    S.water = {}
    for nm, x in CH.items():
        S.water[nm] = K.box("w_" + nm, (x, 0.2, 0.0), (2 * HL - 0.3, 6.4, 1.0), "water")
    S.water["L"] = K.box("w_L", ((LAKE[0] + LAKE[1]) / 2, 0.2, (3 * DH - 2.2 + 3 * DH) / 2),
                         (LAKE[1] - LAKE[0] - 0.3, 6.4, 2.2), "water")
    # gates: two leaves on hinges at the chamber sides; they swing open into the wall
    S.gates = []
    for k, gx in enumerate(GATES):
        lo = -2.4 if k in (0, 7) else min(floor_z(n) for n, x in CH.items() if abs(abs(x - gx) - HL) < 0.1)
        hi = (max(STEP[n] for n, x in CH.items() if abs(abs(x - gx) - HL) < 0.1) + 1) * DH + 0.4
        if k in (3, 4):
            hi = 3 * DH + 0.4
        leaves = []
        for sd, hy in ((-1, -3.0), (1, 3.4)):
            hg = K.empty("gh%d_%d" % (k, sd), (gx, hy, lo))
            K.box("gl%d_%d" % (k, sd), (0, -sd * 1.6, (hi - lo) / 2), (0.22, 3.2, hi - lo), "orange", parent=hg)
            leaves.append((hg, sd))
        S.gates.append(leaves)
    # the culvert: a pipe drawn on the cut face, from the lake bottom down under the steps to chamber A0
    path = [(1.5, 3 * DH - 1.6), (-1.0, 3 * DH - 1.6), (-1.0, -3.2), (-17.0, -3.2), (-17.0, -1.7)]
    S.pipe = K.join([K.cyl_between("pp%d" % i, (path[i][0], FRONT - 0.25, path[i][1]),
                                   (path[i + 1][0], FRONT - 0.25, path[i + 1][1]), 0.5, "navy") for i in range(4)], "pipe")
    S.pipe_w = K.join([K.cyl_between("pw%d" % i, (path[i][0], FRONT - 0.5, path[i][1]),
                                     (path[i + 1][0], FRONT - 0.62, path[i + 1][1]), 0.3, "n2") for i in range(4)], "pipe_w")
    K.hide(S.pipe_w)
    # the ship, facing +x
    S.ship = K.empty("ship", (-26, 0, 0), scale=0.85)
    K.box("hull", (0, 0, 0.45), (6.0, 2.4, 1.3), "red", parent=S.ship, bevel=0.25)
    K.box("deck", (0.0, 0, 1.2), (5.0, 2.0, 0.2), "white", parent=S.ship)
    for k, x in enumerate((-1.6, -0.4, 0.8)):
        K.box("box%d" % k, (x, 0, 1.75), (1.0, 1.7, 0.9), ("orange", "teal", "yellow")[k], parent=S.ship)
    K.box("bridge", (2.2, 0, 2.1), (1.0, 2.0, 1.6), "white", parent=S.ship)
    K.cyl("funnel", (2.2, 0, 3.2), 0.3, 0.8, "yellow", parent=S.ship)
    S.anchors.update(ship=S.ship, lake=(3, 0, 3 * DH + 1.5), pipe=(-9, FRONT - 0.5, -3.2), sea_P=(31, 0, 1.5),
                     top=(3, 0, 3 * DH + 6), A0=(CH["A0"], 0, DH + 1.5))


def set_water(S, nm, level):
    w = S.water[nm]
    fz = floor_z(nm)
    h = max(0.05, level - fz)
    w.location.z = fz + h / 2
    w.scale.z = h


def set_gate(S, k, u):
    for hg, sd in S.gates[k]:
        hg.rotation_euler = (0, 0, sd * 1.5 * K.ease(K.clamp(u)))


# ============================ the story's state machine ============================
def plan(T):
    """keyframes: ship x and the chambers' water levels; gate openings as (gate, t_open, t_close)."""
    l7, l9, l10, l12 = T.l0(7), T.l0(9), T.l0(10), T.l0(12)
    e10, e12 = T.l1(10), T.l1(12)
    d10 = (e10 - l10) / 6.0
    d12 = (e12 - T.w(12, 3)) / 7.0
    lv = {"A0": [(0, 0)], "A1": [(0, DH)], "A2": [(0, 2 * DH)], "P2": [(0, 3 * DH)], "P1": [(0, 2 * DH)], "P0": [(0, DH)]}
    xs = [(0, -26.0), (T.w(7, 0), -26.0), (T.w(7, 2), CH["A0"])]
    gates = [(0, T.w(7, 0) - 0.6, T.w(7, 2) + 0.4)]
    lv["A0"] += [(l9, 0), (T.l1(9), DH)]
    # line 10: two more steps, then into the lake
    t = l10
    for k, (a, b, nxt) in enumerate((("A0", "A1", CH["A1"]), ("A1", "A2", CH["A2"]), ("A2", "L", 3.0))):
        if k > 0:
            lv[a] += [(t, (k) * DH), (t + d10, (k + 1) * DH)]
            t += d10
        gates.append((k + 1, t, t + d10))
        xs += [(t, xs[-1][1]), (t + d10, nxt)]
        t += d10
    # line 12: down the Pacific side
    t = T.w(12, 3)
    for k, (nm, nxt, g) in enumerate((("P2", CH["P1"], 5), ("P1", CH["P0"], 6), ("P0", 31.0, 7))):
        if k == 0:
            gates.append((4, t - 0.4, t + d12 * 0.6))
            xs += [(t - 0.4, 3.0), (t + d12 * 0.6, CH["P2"])]
        lv[nm] += [(t + d12 * 0.6, (3 - k) * DH), (t + d12 * 1.4, (2 - k) * DH)]
        t += d12 * 1.4
        gates.append((g, t, t + d12))
        xs += [(t, CH[nm]), (t + d12, nxt)]
        t += d12 * 0.9
    return lv, xs, gates


def interp(keys, t):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t < t1:
            u = K.ease((t - t0) / max(1e-3, t1 - t0)) if t1 > t0 else 1.0
            return v0 + (v1 - v0) * u
    return keys[-1][1]


def level_at(lv, x, t):
    if x < -20.0 or x > 26.0:
        return 0.0
    if LAKE[0] <= x <= LAKE[1]:
        return 3 * DH
    nm = min(CH, key=lambda n: abs(CH[n] - x))
    return interp(sorted(lv[nm]), t)


def place(S, T, t, hook=False):
    lv, xs, gates = plan(T)
    if hook:                             # the hook: a ship already rising in chamber A0
        u = K.ease(K.seg(t, 0.3, T.l1(0)))
        for nm in CH:
            set_water(S, nm, (STEP[nm] + (1 if nm.startswith("P") else 0)) * DH)
        set_water(S, "A0", DH * u)
        S.ship.location = (CH["A0"], 0, DH * u)
        for k in range(len(GATES)):
            set_gate(S, k, 0)
        return
    for nm in CH:
        set_water(S, nm, interp(sorted(lv[nm]), t))
    x = interp(xs, t)
    S.ship.location = (x, 0, level_at(lv, x, t))
    for k in range(len(GATES)):
        u = 0.0
        for g, to, tc in gates:
            if g == k and to - 0.5 <= t:
                u = K.seg(t, to - 0.5, to) if t < tc else 1 - K.seg(t, tc, tc + 0.5)
        set_gate(S, k, u)
    flow = T.w(8, 1) <= t < T.l1(9)
    K.hide(S.pipe_w, not flow)


def rain(S):
    S.drops = []
    for k in range(90):
        x = -4 + (k * 7.3) % 14
        y = 4 + (k * 3.1) % 30
        S.drops.append((K.cyl("rd%d" % k, (x, y, 20), 0.05, 1.4, "glassb"), 20 - (k * 2.9) % 14))
    for k, (x, y) in enumerate(((-2, 18), (6, 24), (2, 32), (8, 14))):
        PR.cloud_puff("cl%d" % k, (x, y, 21), s=3.2, m="grey")


# ============================ the map ============================
def isthmus(S):
    K.box("ocean", (0, 0, -0.3), (400, 400, 0.4), "water")
    pts = [(-60, 14), (-30, 18), (-10, 10), (5, 4), (22, 7), (60, 16), (60, -12), (25, -8), (8, -10), (-8, -2),
           (-28, -10), (-60, -6)]
    K.poly_prism("land", [(x, z) for x, z in pts], 1.0, "grass", loc=(0, 0, 0.2), rot=(-math.pi / 2, 0, 0))
    S.canal = K.cyl_between("canal", (-3.5, 9.0, 0.75), (9.0, -9.5, 0.75), 0.5, "yellow")
    S.gatun = K.sphere("gatun", (0.5, 3.5, 0.7), 1, "water", scale=(3.2, 2.2, 0.08), seg=24, rings=8)
    S.anchors.update(atl=(-20, 22, 1), pac=(20, -28, 1), canal=(3, 0, 2))


# ============================ shots ============================
def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b(S):
        world(S)

    def a0(S, u, lt, t):
        K.cam_path(u, P((CH["A0"], 0, 1.5), 17, -30, 12, 28), P((CH["A0"], 0, 2.5), 13, -15, 8, 28))
        place(S, T, t, hook=True)
    add(0.0, b, a0, "hook", DAY)

    def b1(S):
        isthmus(S)

    def a1(S, u, lt, t):
        K.cam_path(u, P((0, 0, 0), 95, 0, 80, 28), P((2, 0, 0), 70, 0, 75, 28))
        S.canal.scale = (1, 1, max(0.02, K.ease(K.seg(t, T.w(1, 1), T.w(1, 2) + 0.5))))
    add(T.l0(1), b1, a1, "map", MAP)

    def a2(S, u, lt, t):
        if t < T.l0(3):
            K.cam_path(K.seg(t, T.l0(2), T.l0(3)), P((-6, 0, 1.0), 50, -14, 10, 28), P((-6, 0, 1.0), 44, -6, 7, 28))
        else:
            K.cam_path(K.seg(t, T.l0(3), T.l0(5)), P((-14, 0, 0.5), 32, -10, 7, 28), P((-12, 0, 0.5), 29, -2, 6, 28))
        place(S, T, t)
    add(T.l0(2), b, a2, "profile", DAY)

    def a5(S, u, lt, t):
        if t < T.l0(6):
            K.cam_path(K.seg(t, T.l0(5), T.l0(6)), P((-8, 0, 1.0), 42, -16, 9, 28), P((-8, 0, 1.0), 38, -6, 7, 28))
        else:
            K.cam_path(K.seg(t, T.l0(6), T.l0(7)), P((-14, 0, 2.5), 15, -40, 25, 28), P((-14, 0, 2.5), 13, -30, 20, 28))
        place(S, T, t)
        if t >= T.l0(6):                      # show the two leaves of one gate opening and closing
            set_gate(S, 1, math.sin(math.pi * K.seg(t, T.l0(6), T.l1(6))))
    add(T.l0(5), b, a5, "steps", DAY)

    def a7(S, u, lt, t):
        if t < T.l0(8):
            K.cam_path(K.seg(t, T.l0(7), T.l0(8)), P((-21, 0, 1.5), 22, -18, 10, 28), P((-18, 0, 1.5), 19, -8, 8, 28))
        elif t < T.l0(10):
            K.cam_path(K.seg(t, T.l0(8), T.l0(10)), P((-11, 0, 0.0), 34, -4, 6, 28), P((-11, 0, 0.5), 32, 0, 6, 28))
        else:
            x = S.ship.location.x
            K.cam_orbit((x, 0, S.ship.location.z + 1), 24, -15, 12, 28)
        place(S, T, t)
    add(T.l0(7), b, a7, "climb", DAY)

    def a11(S, u, lt, t):
        K.cam_path(u, P((-8, 0, 0.5), 40, 0, 6, 28), P((-8, 0, 0.5), 37, -6, 6, 28))
        place(S, T, t)
        K.hide(S.pipe_w, False)
    add(T.l0(11), b, a11, "gravity", DAY)

    def a12(S, u, lt, t):
        x = S.ship.location.x
        K.cam_orbit((max(8, min(26, x)), 0, 1.5), 26, 12, 8, 28)
        place(S, T, t)
    add(T.l0(12), b, a12, "down", DAY)

    def a13(S, u, lt, t):
        K.cam_path(u, P((26, 0, 1), 24, 28, 14, 28), P((27, 0, 1), 20, 15, 10, 28))
        place(S, T, t)
    add(T.l0(13), b, a13, "spent", DAY)

    def b14(S):
        world(S)
        rain(S)

    def a14(S, u, lt, t):
        K.cam_path(u, P((3, 10, 8), 46, -25, 18, 28), P((3, 10, 8), 40, -12, 14, 28))
        place(S, T, t)
        for o, z0 in S.drops:
            o.location.z = 4 + ((z0 - t * 22) % 18)
    add(T.l0(14), b14, a14, "rain", RAIN)

    # 15 tomorrow: two ropes, both burning
    def b15(S):
        K.box("table", (0, 0, -0.3), (40, 40, 0.6), "wood_d")
        S.ropes = [K.cyl_between("rope%d" % k, (-3, 0, 0.4 + 1.6 * k), (3, 0, 0.4 + 1.6 * k), 0.22, "cream") for k in range(2)]
        S.flames = [K.sphere("fl%d" % k, (-3.1, 0, 0.7 + 1.6 * k), 0.4, "orange", scale=(1, 1, 1.6)) for k in range(2)]
        S.anchors.update(r0=(-3.1, 0, 1.4), r1=(-3.1, 0, 3.0))
    def a15(S, u, lt, t):
        K.cam_path(u, P((0, 0, 1.2), 17, -15, 20, 28), P((0, 0, 1.2), 15, -5, 14, 28))
        for k, f in enumerate(S.flames):
            f.scale = (1 + 0.15 * math.sin(t * 17 + k), 1, 1.6 + 0.3 * math.sin(t * 13 + k))
    add(T.w(15, 3), b15, a15, "teaser", NIGHT)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y, W_, G, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 3), text="سفينة فوق الجبل؟", x=0.5, y=0.12, size=120, fill=Y)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="قناة بنما", anchor="canal", dy=-90, size=110, bg=Y)
    add(type="card", t0=T.w(1, 4), t1=T.l1(1) + 0.1, text="المحيط الهادئ", anchor="pac", size=85, bg=B)
    add(type="card", t0=T.w(1, 6), t1=T.l1(1) + 0.1, text="المحيط الأطلسي", anchor="atl", size=85, bg=B)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="بحيرة غاتون", anchor="lake", dy=-40, size=95, bg=Y)
    add(type="emoji", t0=T.w(2, 10), t1=T.l1(2) + 0.1, code="1f3e2", x=0.3, y=0.15, size=130)
    add(type="card", t0=T.w(2, 10), t1=T.l1(2) + 0.1, text="8 طوابق", x=0.62, y=0.15, size=105, bg=W_)
    add(type="emoji", t0=T.w(3, 1), t1=T.l1(3) + 0.1, code="2753", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.l0(4), t1=T.l1(4) + 0.1, text="بالماء وحده", x=0.5, y=0.14, size=120, bg=Y)
    add(type="emoji", t0=T.w(4, 1), t1=T.l1(4) + 0.1, code="1f4a7", x=0.5, y=0.25, size=130)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="أحواض الماء", x=0.5, y=0.14, size=105, bg=W_)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="بوابتان", x=0.5, y=0.14, size=110, bg=Y)
    add(type="card", t0=T.w(8, 6), t1=T.l1(8) + 0.1, text="الأنابيب", anchor="pipe", dy=60, size=95, bg=B)
    for k in range(3):
        t0 = T.l0(10) + (T.l1(10) - T.l0(10)) * k / 3.0
        add(type="card", t0=t0, t1=T.l1(10) + 0.1, text=str(k + 1), x=0.25 + 0.25 * k, y=0.14, size=105, bg=Y)
    add(type="card", t0=T.w(11, 0), t1=T.l1(11) + 0.1, text="لا مضخة", x=0.5, y=0.14, size=110, bg=R)
    add(type="emoji", t0=T.w(11, 4), t1=T.l1(11) + 0.1, code="2b07", anchor="pipe", dy=-90, size=110)
    add(type="card", t0=T.w(13, 6), t1=T.l1(13) + 0.1, text="200 مليون لتر", x=0.5, y=0.14, size=100, bg=B)
    add(type="emoji", t0=T.w(13, 3), t1=T.l1(13) + 0.1, code="1f30a", anchor="sea_P", dy=-60, size=130)
    add(type="emoji", t0=T.w(14, 0), t1=T.l1(14) + 0.1, code="1f327_fe0f", x=0.5, y=0.13, size=150)
    add(type="card", t0=T.l0(15), t1=T.w(15, 3), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y)
    add(type="emoji", t0=T.l0(15) + 0.1, t1=T.w(15, 3), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(15, 3), t1=T.l1(15) + 0.6, text="لغز الغد", x=0.5, y=0.14, size=110, bg=W_)
    add(type="emoji", t0=T.w(15, 5), t1=T.l1(15) + 0.6, code="1f525", anchor="r1", dy=-60, size=120)
    return O


def sfx(T):
    S = [("whoosh", 0.1), ("pour", 0.4, -8), ("ding", T.w(1, 1)), ("pop", T.w(1, 4)), ("pop", T.w(1, 6)),
         ("ding", T.w(2, 3)), ("pop", T.w(2, 10)), ("boing", T.w(3, 1)), ("stamp", T.l0(4)), ("bubble", T.w(4, 1), -6),
         ("thud", T.w(5, 3), -6), ("clang", T.w(6, 2), -4), ("whoosh", T.w(7, 0), -6), ("clang", T.w(7, 3), -4),
         ("leak", T.w(8, 1), -6), ("pour", T.l0(9), -4), ("ding", T.w(9, 5))]
    S += [("tick", T.l0(10) + (T.l1(10) - T.l0(10)) * k / 3.0) for k in range(3)]
    S += [("boing", T.w(11, 1)), ("pour", T.w(12, 3), -6), ("ding", T.w(12, 12)), ("splash", T.w(13, 3), -4),
          ("rumble", T.l0(14), -10), ("ding", T.l0(15)), ("fizz", T.w(15, 5), -8)]
    return S


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled under the question (how does it climb?); a stop before 'with water alone'; lifted when the ship
    reaches the lake."""
    return [("muffle", T.l0(3), T.l1(3)), ("cut", T.l1(3), T.l0(4)), ("lift", T.l0(10), T.l1(10))]
