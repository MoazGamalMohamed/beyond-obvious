"""FS-Q006 «لغز الإبريقين» — a 3-litre jug, a 5-litre jug, a basin: measure exactly 4 litres.

Answer: fill 5 -> pour into 3 (5 keeps 2) -> empty 3 -> pour the 2 into 3 -> fill 5 -> top up 3 (takes 1) -> 5 keeps 4.
Both jugs have the same width, so the water height shows the litres (0.6 m per litre): what you see is the volume.
The water is drawn as a slightly wider blue band on the jug ("x-ray" view), never as a separate floating object.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401  (registers water, ... materials)
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["حوض", "وإبريقان", "لثلاثة", "لخمسة", "علامات", "أربعة", "الحل", "اغمس", "الكبير", "الصغير", "لتران",
             "اللترين", "لترا", "بالضبط", "والسر", "يبقى", "السد", "الصخر", "والطين"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
ROOM = {"bg": "grad:ffe9b8:ffb46b", "clouds": False}
DARK = {"bg": "grad:1a1030:3a2060", "clouds": False, "vignette": 0.4}
R_J, PER_L = 0.9, 0.6                 # jug radius; water height per litre
CAP = {"big": 5, "small": 3}
HOME = {"big": (1.7, 0.0, 0.0), "small": (-1.7, 0.0, 0.0)}
BASIN = (0.0, 4.0, 0.0)


def plan(T):
    """volumes (big, small) at key times, and each jug's moves: (t0, t1, jug, pose) with pose in home/dip/over."""
    vol = [(0.0, 0, 0),
           (T.w(5, 1) + 0.3, 0, 0), (T.w(5, 7), 5, 0),                      # fill big in the basin
           (T.w(6, 1) + 0.4, 5, 0), (T.w(6, 9), 2, 3),                      # big -> small until full
           (T.w(8, 1) + 0.4, 2, 3), (T.w(8, 5), 2, 0),                      # small back into the basin
           (T.w(8, 6) + 0.3, 2, 0), (T.w(8, 8) + 0.5, 0, 2),               # the 2 litres into small
           (T.w(9, 1) + 0.3, 0, 2), (T.w(9, 6), 5, 2),                      # fill big again
           (T.w(10, 0) + 0.4, 5, 2), (T.w(10, 7), 4, 3)]                    # top up small: it takes 1
    moves = [(T.w(5, 1), T.w(5, 1) + 0.3, "big", "dip"), (T.w(5, 7), T.w(5, 7) + 0.3, "big", "home"),
             (T.w(6, 0), T.w(6, 1) + 0.4, "big", "over"), (T.w(6, 9), T.w(6, 9) + 0.4, "big", "home"),
             (T.w(8, 0), T.w(8, 1) + 0.4, "small", "tip"), (T.w(8, 5), T.w(8, 5) + 0.3, "small", "home"),
             (T.w(8, 6) - 0.1, T.w(8, 6) + 0.3, "big", "over"), (T.w(8, 8) + 0.5, T.w(8, 8) + 0.8, "big", "home"),
             (T.w(9, 1) - 0.1, T.w(9, 1) + 0.3, "big", "dip"), (T.w(9, 6), T.w(9, 6) + 0.3, "big", "home"),
             (T.w(10, 0) - 0.1, T.w(10, 0) + 0.4, "big", "over"), (T.w(10, 7), T.w(10, 7) + 0.4, "big", "home")]
    return vol, moves


def volumes(T, t):
    vol, _ = plan(T)
    for (t0, b0, s0), (t1, b1, s1) in zip(vol, vol[1:]):
        if t < t1:
            f = 0.0 if t < t0 else (t - t0) / max(1e-3, t1 - t0)
            return b0 + (b1 - b0) * f, s0 + (s1 - s0) * f, t0 <= t
    return vol[-1][1], vol[-1][2], False


def pose_of(name, pose):
    hx, hy, hz = HOME[name]
    if pose == "home":
        return (hx, hy, hz), 0.0
    if pose == "dip":
        return (BASIN[0], BASIN[1], -1.6), 0.0
    if pose == "tip":
        return (BASIN[0] - 1.2, BASIN[1] - 2.0, 1.0), 1.9
    if pose == "over":                      # big held above-right of small, tilted toward it
        sx, sy, sz = HOME["small"]
        return (sx + 1.6, sy, 2.4), 1.5
    return (hx, hy, hz), 0.0


def jug_state(T, t, name):
    _, moves = plan(T)
    cur = ("home", "home", 1.0)
    for t0, t1, jn, ps in moves:
        if jn != name or t < t0:
            continue
        f = K.ease(min(1.0, (t - t0) / max(1e-3, t1 - t0)))
        cur = (cur[1], ps, f)
    (p0, a0), (p1, a1) = pose_of(name, cur[0]), pose_of(name, cur[1])
    f = cur[2]
    return tuple(p0[i] + (p1[i] - p0[i]) * f for i in range(3)), a0 + (a1 - a0) * f


# ============================ world ============================
def jug(name, cap, col):
    h = cap * PER_L
    root = K.empty(name, (0, 0, 0))
    K.cyl(name + "_body", (0, 0, h / 2), R_J, h, col, parent=root, verts=32)
    K.cyl(name + "_rim", (0, 0, h + 0.03), R_J + 0.06, 0.06, "dark", parent=root, verts=32)
    K.cyl(name + "_lip", (R_J * 0.9, 0, h - 0.05), 0.18, 0.25, col, parent=root, r2=0.28)
    water = K.cyl(name + "_w", (0, 0, 0.5), R_J + 0.025, 1.0, "water", parent=root, verts=32)
    ticks = []
    for k in range(1, cap):
        ticks.append(K.cyl(name + "_t%d" % k, (0, 0, k * PER_L), R_J + 0.035, 0.03, "white", parent=root, verts=32))
    K.join(ticks, name + "_ticks") if ticks else None
    return root, water


def set_water(w, litres):
    h = max(0.001, litres * PER_L)
    w.scale.z = h
    w.location.z = h / 2
    K.hide(w, litres < 0.02)


def world(S, ticks=False):
    K.box("floor", (0, 0, -0.5), (60, 60, 1), "stone")
    K.cyl("basin", (BASIN[0], BASIN[1], 0.0), 2.6, 2.4, "stone_d", verts=40)
    S.pool = K.cyl("pool", (BASIN[0], BASIN[1], 1.21), 2.35, 0.02, "water", verts=40)
    S.big, S.bw = jug("big", 5, "purple")
    S.small, S.sw = jug("small", 3, "orange")
    for nm in ("big", "small"):
        tk = [o for o in K.bpy.data.objects if o.name.startswith(nm + "_ticks")]
        for o in tk:
            K.hide(o, not ticks)
    S.stream = K.cyl("stream", (0, 0, 0), 0.09, 1.0, "water", verts=10)
    K.hide(S.stream)
    S.anchors.update(big=S.big, small=S.small, top=(0, 0, 4.8))


def place(S, T, t):
    for nm, root in (("big", S.big), ("small", S.small)):
        loc, tilt = jug_state(T, t, nm)
        root.location = loc
        root.rotation_euler = (0, -tilt if nm == "big" else tilt, 0)
    b, s, active = volumes(T, t)
    set_water(S.bw, b)
    set_water(S.sw, s)
    # a stream while the big jug pours into the small one (or the small one into the basin)
    pouring = None
    _, moves = plan(T)
    vol, _ = plan(T)
    for (t0, b0, s0), (t1, b1, s1) in zip(vol, vol[1:]):
        if t0 <= t < t1 and (b0 != b1 or s0 != s1) and not (b1 > b0 and s1 == s0):
            pouring = "small_out" if (s1 < s0 and b1 == b0) else "big_to_small"
    if pouring:
        K.hide(S.stream, False)
        if pouring == "big_to_small":
            a = (HOME["small"][0] + 0.5, 0, 2.3)
            z1 = s * PER_L + 0.05
            bpt = (HOME["small"][0] + 0.15, 0, z1)
        else:
            a = (BASIN[0] - 0.4, BASIN[1] - 1.4, 1.4)
            bpt = (BASIN[0] - 0.2, BASIN[1] - 0.6, 1.25)
        mid = tuple((a[i] + bpt[i]) / 2 for i in range(3))
        d = [bpt[i] - a[i] for i in range(3)]
        ln = math.sqrt(sum(x * x for x in d))
        S.stream.location = mid
        S.stream.scale = (1, 1, ln)
        S.stream.rotation_euler = K.Vector(d).to_track_quat("Z", "Y").to_euler()
    else:
        K.hide(S.stream, True)


# ============================ shots ============================
def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b(S):
        world(S)
    def bt(S):
        world(S, ticks=False)

    def a0(S, u, lt, t):
        K.cam_path(u, P((0, 1.5, 1.5), 15, -25, 22), P((0, 1.0, 1.5), 11, -8, 14))
        place(S, T, t)
    add(0.0, b, a0, "hook", ROOM)

    def a1(S, u, lt, t):
        K.cam_path(u, P((0, 0, 1.5), 9, 0, 8), P((0, 0, 1.5), 8, 8, 8))
        place(S, T, t)
    add(T.l0(1), b, a1, "jugs", ROOM)

    def a3(S, u, lt, t):
        K.cam_path(u, P((0, 0, 1.6), 9, -10, 10), P((0, 0, 1.6), 10, 10, 12))
        place(S, T, t)
    add(T.l0(3), b, a3, "goal", ROOM)

    def a4(S, u, lt, t):
        K.cam_orbit((0, 1.5, 1.5), 13 - 2 * u, -40 + 30 * u, 18)
        place(S, T, t)
    add(T.l0(4), b, a4, "pause", DARK)

    def a5(S, u, lt, t):
        if t < T.l0(6):
            K.cam_path(K.seg(t, T.l0(5), T.l0(6)), P((0.8, 2.5, 1.0), 11, -20, 22), P((0.8, 2.0, 1.2), 10, -10, 16))
        elif t < T.l0(8):
            K.cam_path(K.seg(t, T.l0(6), T.l0(8)), P((-0.5, 0, 1.8), 11, -5, 8), P((-0.5, 0, 1.6), 10.5, 5, 8))
        elif t < T.l0(9):
            K.cam_path(K.seg(t, T.l0(8), T.l0(9)), P((-0.3, 1.5, 1.4), 13, -25, 16), P((-0.3, 1.0, 1.5), 12, -5, 10))
        elif t < T.l0(10):
            K.cam_path(K.seg(t, T.l0(9), T.l0(10)), P((0.8, 2.5, 1.0), 11, 20, 20), P((0.8, 2.0, 1.2), 10, 10, 14))
        else:
            K.cam_path(K.seg(t, T.l0(10), T.l1(11)), P((-0.4, 0, 1.8), 11, -5, 8), P((0.2, 0, 1.6), 10.5, 10, 8))
        place(S, T, t)
    add(T.l0(5), b, a5, "solve", ROOM)

    def a12(S, u, lt, t):
        K.cam_path(u, P((1.7, 0, 1.6), 6, -15, 8), P((1.7, 0, 1.6), 5, 5, 6))
        place(S, T, t)
    add(T.l0(12), b, a12, "four", ROOM)

    def a13(S, u, lt, t):
        K.cam_path(u, P((0, 0, 1.6), 9, 0, 8), P((0, 0, 1.6), 10, 0, 10))
        place(S, T, t)
    add(T.l0(13), bt, a13, "secret", DARK)

    # 14 tomorrow: the High Dam, a hill of rock across the Nile
    def b14(S):
        K.box("land", (0, 0, -0.5), (400, 400, 1), "sand")
        K.box("river_dn", (0, -40, -0.45), (10, 70, 1.0), "water")
        K.box("lake", (0, 60, -0.3), (120, 100, 1.0), "water")
        S.dam = K.sphere("dam", (0, 6, 0), 1, "clay", scale=(30, 5, 4.5), seg=32, rings=12)
        S.anchors["dam"] = (0, 6, 6)
    def a14(S, u, lt, t):
        K.cam_path(u, P((0, 0, 2), 60, -30, 22), P((0, 4, 2), 48, -10, 18))
        S.dam.scale.z = max(0.02, K.ease(K.seg(t, T.w(14, 5), T.w(14, 7))))
    add(T.w(14, 4), b14, a14, "teaser", {"bg": "desert", "sun": (0.5, -0.6, 0.5)})
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y, W_, G, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(1, 0), text="4 لترات بالضبط؟", x=0.5, y=0.12, size=120, fill=Y)
    add(type="card", t0=T.w(1, 2), t1=T.l1(4) + 0.1, text="3", anchor="small", dy=60, size=110, bg=(255, 190, 120))
    add(type="card", t0=T.w(1, 5), t1=T.l1(4) + 0.1, text="5", anchor="big", dy=60, size=110, bg=(205, 170, 255))
    add(type="emoji", t0=T.w(2, 2), t1=T.l1(2) + 0.1, code="274c", x=0.5, y=0.15, size=150)
    add(type="text", t0=T.w(3, 3), t1=T.l1(3) + 0.1, text="4", x=0.5, y=0.14, size=240, fill=Y)
    add(type="emoji", t0=T.w(4, 2), t1=T.l1(4) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(4, 4), t1=T.l1(4) + 0.1, text="اكتب جوابك", x=0.5, y=0.24, size=95, bg=Y)
    add(type="card", t0=T.l0(5), t1=T.w(5, 3), text="الحل", x=0.5, y=0.13, size=125, bg=R)
    # live readouts of both jugs from the moment the solution starts
    steps = [(T.w(5, 7), "5", "0"), (T.w(6, 9), "2", "3"), (T.w(8, 5), "2", "0"), (T.w(8, 8) + 0.5, "0", "2"),
             (T.w(9, 6), "5", "2"), (T.w(10, 7), "4", "3")]
    for k, (t0, bv, sv) in enumerate(steps):
        t1 = steps[k + 1][0] if k + 1 < len(steps) else T.l1(12) + 0.1
        add(type="card", t0=t0, t1=t1, text=bv, x=0.68, y=0.14, size=130, bg=(205, 170, 255) if bv != "4" else G)
        add(type="card", t0=t0, t1=t1, text=sv, x=0.32, y=0.14, size=130, bg=(255, 190, 120))
    add(type="emoji", t0=T.w(11, 8), t1=T.l1(11) + 0.1, code="1f4a7", x=0.5, y=0.26, size=120)
    add(type="emoji", t0=T.w(12, 3), t1=T.l1(12) + 0.1, code="2705", x=0.85, y=0.24, size=130)
    add(type="card", t0=T.w(13, 0), t1=T.l1(13) + 0.1, text="السر", x=0.5, y=0.13, size=125, bg=Y)
    add(type="card", t0=T.w(13, 7), t1=T.l1(13) + 0.1, text="ما يبقى", x=0.5, y=0.24, size=110, bg=W_)
    add(type="card", t0=T.l0(14), t1=T.w(14, 4), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y)
    add(type="emoji", t0=T.l0(14) + 0.1, t1=T.w(14, 4), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="غدا: السد العالي", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    vol, moves = plan(T)
    S = [("whoosh", 0.1), ("bubble", 0.4, -6), ("pop", T.w(1, 2)), ("pop", T.w(1, 5)), ("boing", T.w(2, 2)),
         ("ding", T.w(3, 3)), ("sting", T.w(4, 0)), ("stamp", T.l0(5))]
    S += [("splash", T.w(5, 1) + 0.3, -4), ("pour", T.w(6, 1) + 0.4, -4), ("ding", T.w(7, 3)), ("pour", T.w(8, 1) + 0.4, -6),
          ("pour", T.w(8, 6) + 0.3, -6), ("splash", T.w(9, 1) + 0.3, -4), ("pour", T.w(10, 0) + 0.4, -4),
          ("ding", T.w(11, 8)), ("coins", T.w(12, 3), -4), ("ding", T.w(13, 7)), ("ding", T.l0(14)), ("rumble", T.w(14, 5), -6)]
    return S


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled during the thinking pause; a stop before the answer; lifted when the 4 litres appear."""
    return [("muffle", T.l0(4), T.l1(4)), ("cut", T.l1(4), T.l0(5)), ("lift", T.l0(12), T.l1(13))]
