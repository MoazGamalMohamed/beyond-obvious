"""FS-Q006 «لغز الإبريقين» — a 3-litre jug, a 5-litre jug, a basin: measure exactly 4 litres.

Answer: fill 5 -> pour into 3 (5 keeps 2) -> empty 3 -> pour the 2 into 3 -> fill 5 -> top up 3 (takes 1) -> 5 keeps 4.
Both jugs have the same width, so the water height shows the litres (0.6 m per litre): what you see is the volume.
Cut-away jugs (back half of the wall) show the water as its own body; when a jug tilts the water surface stays\nlevel (convex hull of the inner cylinder clipped at the level that holds the litres). A falling arc shows each pour.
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
    if pose == "dip":                       # sunk in the pool, its top just under the surface
        return (BASIN[0] + 0.3, BASIN[1] - 0.8, 0.15), 0.0
    if pose == "tip":                       # held over the basin edge, tipped toward the pool
        return (BASIN[0] - 2.2, BASIN[1] - 1.6, 3.9), 1.75
    if pose == "over":                      # big held up to the right of small, spout over its mouth
        sx, sy, sz = HOME["small"]
        return (sx + 1.75, sy, 1.95), 1.25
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
R_IN = R_J - 0.08          # inner radius (the water column)
NSEG = 28


def jug(S, name, cap, col, spout_dir):
    """cut-away jug: back half wall + full base, spout and handle; the water is a separate hull, kept level."""
    h = cap * PER_L
    root = K.empty(name, (0, 0, 0))
    K.shell(name + "_wall", R_J, R_J, h + 0.1, 0.08, col, loc=(0, 0, 0.0), parent=root, a0=0.0, a1=math.pi,
            cap="bottom", seg=36)
    K.cyl(name + "_base", (0, 0, -0.04), R_J, 0.08, col, parent=root, verts=36)
    sx = spout_dir * (R_J + 0.12)
    K.cyl(name + "_spout", (sx, 0.05, h - 0.05), 0.14, 0.32, col, parent=root, r2=0.24,
          rot=(0, spout_dir * 0.5, 0))
    K.torus(name + "_handle", (-spout_dir * (R_J + 0.05), 0.25, h * 0.55), h * 0.22, 0.07, col, parent=root,
            rot=(math.pi / 2, 0, 0), seg=20, rseg=8)
    tip = K.empty(name + "_tip", (spout_dir * (R_J + 0.28), 0.0, h + 0.08), parent=root)
    me = K.bpy.data.meshes.new(name + "_wmesh")
    water = K._obj(name + "_water", me, "n2", (0, 0, 0), (0, 0, 0), None)
    return root, water, tip


def _hull(obj, pts):
    import bmesh
    bm = bmesh.new()
    for p in pts:
        bm.verts.new(p)
    if len(bm.verts) >= 4:
        res = bmesh.ops.convex_hull(bm, input=list(bm.verts))
        kill = list({g for g in res["geom_interior"] + res["geom_unused"] if isinstance(g, bmesh.types.BMVert)})
        if kill:
            bmesh.ops.delete(bm, geom=kill, context="VERTS")
    bm.to_mesh(obj.data)
    obj.data.update()
    bm.free()


def set_water(S, name, root, water, litres, cap):
    """water hull inside the jug: the jug may be tilted, the water surface stays level and holds `litres`."""
    if litres < 0.02:
        K.hide(water, True)
        return
    K.hide(water, False)
    K.bpy.context.view_layer.update()
    M = root.matrix_world
    H = cap * PER_L
    # back half only (angles 0..pi, the chord closes it): the cut-away shows the water in section, like the pool
    arc = [(R_IN * math.cos(math.pi * i / NSEG), max(0.0, R_IN * math.sin(math.pi * i / NSEG))) for i in range(NSEG + 1)]
    bot = [M @ K.Vector((x, y, 0.02)) for x, y in arc]
    top = [M @ K.Vector((x, y, H)) for x, y in arc]
    # level that holds the volume: quantile of world heights of points spread evenly through the inner cylinder
    import numpy as np
    key = (name, cap)
    if key not in S.samples:
        g = np.linspace(-R_IN, R_IN, 13)
        xs, ys = np.meshgrid(g, g)
        m = (xs ** 2 + ys ** 2 <= R_IN ** 2) & (ys >= 0)
        xy = np.stack([xs[m], ys[m]], 1)
        zz = np.linspace(0.02, H, 48)
        S.samples[key] = np.array([(x, y, z, 1.0) for z in zz for x, y in xy])
    A = np.array(M)
    wz = S.samples[key] @ A[2]
    wz.sort()
    frac = min(1.0, litres / cap)
    level = wz[max(0, min(len(wz) - 1, int(round(frac * len(wz))) - 1))]
    pts = []
    def cut(p, q):
        if (p.z - level) * (q.z - level) < 0:
            f = (level - p.z) / (q.z - p.z)
            pts.append(p + (q - p) * f)
    n = len(bot)
    for ring in (bot, top):
        for i in range(n):
            if ring[i].z <= level:
                pts.append(ring[i].copy())
            cut(ring[i], ring[(i + 1) % n])
    for i in range(n):
        cut(bot[i], top[i])
    try:
        _hull(water, pts)
    except Exception:          # degenerate (flat) hull at a near-empty jug
        K.hide(water, True)


def world(S, ticks=False):
    S.samples = {}
    K.box("floor", (0, 0, -0.5), (60, 60, 1), "stone")
    K.shell("basin", 2.7, 2.7, 3.6, 0.2, "stone_d", loc=(BASIN[0], BASIN[1], 0.0), a0=0.0, a1=math.pi, cap="bottom",
            seg=40)
    K.cyl("basin_floor", (BASIN[0], BASIN[1], 0.02), 2.7, 0.04, "stone_d", verts=40)
    S.pool = K.shell("pool", 2.5, 2.5, 3.3, 2.5, "blue", loc=(BASIN[0], BASIN[1], 0.04), a0=0.0, a1=math.pi,
                     cap="top", seg=40)
    S.big, S.bw, S.btip = jug(S, "big", 5, "purple", -1)
    S.small, S.sw, S.stip = jug(S, "small", 3, "orange", +1)
    S.stream = [K.cyl("stream%d" % k, (0, 0, 0), 0.075, 1.0, "n2", verts=10) for k in range(7)]
    for o in S.stream:
        K.hide(o)
    S.anchors.update(big=S.big, small=S.small, top=(0, 0, 4.8))


def _stream(S, a, b):
    """a falling arc of water from spout a to point b (parabola, a few cylinders)."""
    n = len(S.stream)
    pts = []
    for k in range(n + 1):
        f = k / n
        x = a.x + (b.x - a.x) * f
        y = a.y + (b.y - a.y) * f
        z = a.z + (b.z - a.z) * f * f + 0.25 * f * (1 - f)
        pts.append(K.Vector((x, y, z)))
    for o, p, q in zip(S.stream, pts, pts[1:]):
        d = q - p
        K.hide(o, False)
        o.location = (p + q) / 2
        o.scale = (1, 1, max(0.02, d.length))
        o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()


def place(S, T, t):
    for nm, root in (("big", S.big), ("small", S.small)):
        loc, tilt = jug_state(T, t, nm)
        root.location = loc
        root.rotation_euler = (0, -tilt if nm == "big" else tilt, 0)
    b, s, active = volumes(T, t)
    set_water(S, "big", S.big, S.bw, b, 5)
    set_water(S, "small", S.small, S.sw, s, 3)
    pouring = None
    vol, _ = plan(T)
    for (t0, b0, s0), (t1, b1, s1) in zip(vol, vol[1:]):
        if t0 <= t < t1 and (b0 != b1 or s0 != s1) and not (b1 > b0 and s1 == s0):
            pouring = "small_out" if (s1 < s0 and b1 == b0) else "big_to_small"
    if pouring:
        K.bpy.context.view_layer.update()
        if pouring == "big_to_small":
            a = S.btip.matrix_world.translation.copy()
            sm = S.small.location
            bpt = K.Vector((sm.x, sm.y, sm.z + max(0.05, s * PER_L)))
        else:
            a = S.stip.matrix_world.translation.copy()
            bpt = K.Vector((a.x + 0.7, BASIN[1] - 0.3, 3.36))
        _stream(S, a, bpt)
    else:
        for o in S.stream:
            K.hide(o, True)


# ============================ shots ============================
def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b(S):
        world(S)
    def bt(S):
        world(S, ticks=False)

    def a0(S, u, lt, t):
        K.cam_path(u, P((0, 2.0, 1.9), 17, -22, 14), P((0, 1.5, 1.8), 14, -8, 10))
        place(S, T, t)
    add(0.0, b, a0, "hook", ROOM)

    def a1(S, u, lt, t):
        K.cam_path(u, P((0, 0, 1.6), 12.5, -6, 6), P((0, 0, 1.6), 12, 6, 6))
        place(S, T, t)
    add(T.l0(1), b, a1, "jugs", ROOM)

    def a3(S, u, lt, t):
        K.cam_path(u, P((0, 0.5, 1.7), 12.5, -10, 8), P((0, 0.5, 1.7), 13, 8, 10))
        place(S, T, t)
    add(T.l0(3), b, a3, "goal", ROOM)

    def a4(S, u, lt, t):
        K.cam_orbit((0, 1.5, 1.8), 16 - 2 * u, -25 + 20 * u, 14)
        place(S, T, t)
    add(T.l0(4), b, a4, "pause", DARK)

    def a5(S, u, lt, t):
        if t < T.l0(6):
            K.cam_path(K.seg(t, T.l0(5), T.l0(6)), P((0.6, 2.2, 2.2), 15, -16, 14), P((0.6, 2.0, 2.2), 14, -8, 10))
        elif t < T.l0(7):
            K.cam_path(K.seg(t, T.l0(6), T.l0(7)), P((-0.6, 0, 1.9), 11.5, -8, 6), P((-0.6, 0, 1.8), 11, 0, 6))
        elif t < T.l0(8):                    # line 7: both jugs, the big one keeps 2 litres
            K.cam_path(K.seg(t, T.l0(7), T.l0(7) + 0.8), P((-0.6, 0, 1.8), 11, 0, 6), P((0, 0, 1.6), 13.5, -4, 8))
        elif t < T.l0(9):
            K.cam_path(K.seg(t, T.l0(8), T.l0(9)), P((-0.6, 1.8, 2.4), 16, -16, 12), P((-0.6, 1.5, 2.2), 15, -6, 10))
        elif t < T.l0(10):
            K.cam_path(K.seg(t, T.l0(9), T.l0(10)), P((0.6, 2.2, 2.2), 15, 14, 14), P((0.6, 2.0, 2.2), 14, 6, 10))
        else:
            K.cam_path(K.seg(t, T.l0(10), T.l1(11)), P((-0.6, 0, 1.9), 11.5, -8, 6), P((0.0, 0, 1.8), 12, 8, 6))
        place(S, T, t)
    add(T.l0(5), b, a5, "solve", ROOM)

    def a12(S, u, lt, t):
        K.cam_path(u, P((1.7, 0, 1.5), 7.5, -14, 8), P((1.7, 0, 1.5), 6.8, 4, 6))
        place(S, T, t)
    add(T.l0(12), b, a12, "four", ROOM)

    def a13(S, u, lt, t):
        K.cam_path(u, P((0, 0, 1.6), 12, -4, 8), P((0, 0, 1.6), 12.5, 4, 10))
        place(S, T, t)
    add(T.l0(13), bt, a13, "secret", DARK)

    # 14 tomorrow: the High Dam, a hill of rock across the Nile
    def b14(S):
        K.box("land", (0, 0, -0.5), (400, 400, 1), "sand")
        for sd in (-1, 1):                                       # the valley sides
            K.box("bank%d" % sd, (sd * 60, 20, 4.0), (80, 200, 8.0), "sand_d")
        K.box("river_dn", (0, -45, 0.05), (9, 90, 0.2), "water")
        S.lake = K.box("lake", (0, 60, 0.5), (40, 96, 1.0), "water")
        sec = [(-15, 0), (15, 0), (1.5, 9), (-1.5, 9)]          # rock-fill dam cross-section, base wide, crest narrow
        S.dam = K.poly_prism("dam", sec, 40.0, "rockbed", loc=(0, 10, 0), rot=(0, 0, math.pi / 2))
        S.core = K.poly_prism("core", [(-3, 0.02), (3, 0.02), (0.6, 8.8), (-0.6, 8.8)], 40.2, "clay",
                              loc=(0, 10, 0), rot=(0, 0, math.pi / 2))
        S.anchors["dam"] = (0, 10, 10)
    def a14(S, u, lt, t):
        g = max(0.02, K.ease(K.seg(t, T.w(14, 5), T.w(14, 7))))
        S.dam.scale.z = g
        S.core.scale.z = g
        S.lake.scale.z = max(0.1, 7.5 * g)
        S.lake.location.z = 0.5 * S.lake.scale.z
        K.cam_look((-34 + 8 * u, -52, 24 - 3 * u), (0, 8, 2), 28)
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
    add(type="emoji", t0=T.w(12, 3), t1=T.l1(12) + 0.1, code="2705", x=0.85, y=0.24, size=130)
    add(type="card", t0=T.w(13, 0), t1=T.l1(13) + 0.1, text="السر", x=0.5, y=0.13, size=125, bg=Y)
    add(type="card", t0=T.w(13, 7), t1=T.l1(13) + 0.1, text="ما يبقى", x=0.5, y=0.24, size=110, bg=W_)
    add(type="card", t0=T.l0(14), t1=T.w(14, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y)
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
