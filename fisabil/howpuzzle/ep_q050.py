"""FS-Q050 «لغز جسور كونيجسبرج السبعة» — Euler and the seven bridges (1736).

Königsberg: two islands in the river Pregel (Kneiphof, Lomse) and the two banks, joined by seven bridges. Can one
walk crossing every bridge exactly once? Euler replaced each land by a point and each bridge by a line. Passing
through a point you come in on one bridge and leave on another, so the bridges at every point you pass through come
in pairs; only the start and the end may have an odd number. In Königsberg all four points have an odd number of
bridges (5, 3, 3, 3), so the walk is impossible. This was the start of graph theory, the mathematics behind route
finding in today's maps.

Map along +x, camera mostly from +x looking down (portrait). tower_bridge() (the teaser) is reused by FS-H051.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
    from ep_h050 import konigsberg
    from mathutils import Vector
except ImportError:      # post.py imports this file outside Blender
    K = PR = konigsberg = Vector = None

HIGHLIGHT = ["كونيجسبرج", "جزيرتان", "وسبعة", "تكرر", "سنين", "عالم", "نقاط", "خطوط", "تدخل", "وتخرج",
             "أزواجا", "البداية", "النهايه", "فرديه", "مستحيل", "الشبكات", "الخرائط", "لندن"]

MAPL = {"bg": "grad:9ad8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
PAPER = {"bg": "grad:fff4dc:f2e2c0", "clouds": False, "vignette": 0.2}
NET = {"bg": "grad:0d1630:24345e", "clouds": False, "vignette": 0.35}
CITY = {"bg": "grad:bfe6ff:f6fbff", "clouds": False, "vignette": 0.2}
LONDON = {"bg": "grad:a8c8e8:f0e8d8", "clouds": True, "sun": (0.5, -0.6, 0.6)}

# the attempted walk: north -> 0 -> island -> 2 -> south -> 3 -> island -> 4 -> east -> 5 -> north -> 1 -> island;
# bridge 6 (south-east) is never reached.
WALK = [("north", None), ("island", 0), ("south", 2), ("island", 3), ("east", 4), ("north", 5), ("island", 1)]
DEG = dict(island=5, north=3, south=3, east=3)


def walk_points(S):
    pts = [Vector(S.nodes["north"])]
    for land, br in WALK[1:]:
        pts.append(Vector(S.bridge_mid[br]))
        pts.append(Vector(S.nodes[land]))
    return pts


def along(pts, f):
    """point at fraction f of a polyline, and the index of the leg it is on."""
    lens = [(pts[i + 1] - pts[i]).length for i in range(len(pts) - 1)]
    tot = sum(lens)
    d = max(0.0, min(1.0, f)) * tot
    for i, ln in enumerate(lens):
        if d <= ln or i == len(lens) - 1:
            return pts[i].lerp(pts[i + 1], min(1.0, d / max(ln, 1e-6))), i
        d -= ln
    return pts[-1], len(lens) - 1


def marks(S):
    """a yellow strip over each bridge (lit when crossed) and a red one for the bridge left over."""
    S.lit = [K.box("lit%d" % k, (b.location.x, b.location.y, 0.43), (b.dimensions.x * 0.8, b.dimensions.y * 0.8,
                                                                       0.05), "yellow") for k, b in enumerate(S.br)]
    S.left = K.box("left6", (S.br[6].location.x, S.br[6].location.y, 0.45),
                   (S.br[6].dimensions.x * 0.9, S.br[6].dimensions.y * 0.9, 0.06), "red")


def graph(S, z=0.6, col="ink"):
    """Euler's drawing: a point for each land and a line for each bridge (through the bridge's middle)."""
    S.gnodes = {k: K.sphere("nd_" + k, (v[0], v[1], z), 0.6, "orange", seg=16, rings=10)
                for k, v in S.nodes.items()}
    S.edges = []
    for k, (a, b) in enumerate(S.bridge_ends):
        m = S.bridge_mid[k]
        pa, pb = S.nodes[a], S.nodes[b]
        e1 = K.cyl_between("eg%da" % k, (pa[0], pa[1], z), (m[0], m[1], z), 0.14, col)
        e2 = K.cyl_between("eg%db" % k, (m[0], m[1], z), (pb[0], pb[1], z), 0.14, col)
        S.edges.append(K.join([e1, e2], "edge%d" % k))


def tower(name, loc, h=6.0, w=2.2):
    g = K.empty(name, loc)
    K.box(name + "_body", (0, 0, h / 2), (w, w, h), "cream", parent=g)
    K.box(name + "_band", (0, 0, h * 0.62), (w + 0.1, w + 0.1, 0.18), "stone_d", parent=g)
    for sx in (-1, 1):
        for sy in (-1, 1):
            K.cyl(name + "_t%d%d" % (sx > 0, sy > 0), (sx * w * 0.42, sy * w * 0.42, h + 0.5), 0.22, 1.0, "stone",
                  parent=g, verts=8)
            K.cyl(name + "_s%d%d" % (sx > 0, sy > 0), (sx * w * 0.42, sy * w * 0.42, h + 1.3), 0.26, 0.7, "navy",
                  parent=g, verts=8, r2=0.0)
    K.cyl(name + "_roof", (0, 0, h + 0.8), w * 0.55, 1.6, "navy", parent=g, verts=4, r2=0.0, rot=(0, 0, math.pi / 4))
    for k in range(3):
        K.box(name + "_win%d" % k, (0, -w / 2 - 0.01, h * (0.3 + 0.2 * k)), (0.35, 0.04, 0.6), "ink", parent=g)
    return g


def tower_bridge(S, name="tb", loc=(0, 0, 0), span=6.0, deck=1.6, cw=True):
    """London's Tower Bridge: two towers on piers, the high walkways, the side spans and the two bascules. Each
    bascule hangs on a pivot at its tower; behind the pivot, inside the tower, its counterweight (cw=True).
    S.piv = [left pivot, right pivot]; raise with set_bascules(S, angle)."""
    x0, y0, z0 = loc
    a = span / 2
    K.box(name + "_river", (x0, y0, z0 - 0.1), (60, 60, 0.2), "blue")
    for sx in (-1, 1):
        K.box(name + "_pier%d" % (sx > 0), (x0 + sx * (a + 1.2), y0, z0 + deck / 2 - 0.4), (2.8, 2.8, deck + 0.8),
              "stone_d")
        tower(name + "_tw%d" % (sx > 0), (x0 + sx * (a + 1.2), y0, z0 + deck - 0.1))
        K.box(name + "_bank%d" % (sx > 0), (x0 + sx * (a + 13.0), y0, z0 + deck / 2), (14.0, 30, deck), "stone")
        K.box(name + "_side%d" % (sx > 0), (x0 + sx * (a + 5.0), y0, z0 + deck), (5.8, 1.6, 0.25), "asphalt")
        for sy in (-0.7, 0.7):
            K.cyl_between(name + "_ch%d%d" % (sx > 0, sy > 0), (x0 + sx * (a + 2.3), y0 + sy, z0 + deck + 4.2),
                          (x0 + sx * (a + 8.0), y0 + sy, z0 + deck + 0.3), 0.08, "blue")
    for k, zz in enumerate((deck + 6.0, deck + 6.7)):
        K.box(name + "_walk%d" % k, (x0, y0 + (-0.5 if k == 0 else 0.5), z0 + zz), (span + 2.0, 0.7, 0.4), "blue")
    S.piv, S.cw = [], []
    for sx in (-1, 1):
        p = K.empty(name + "_piv%d" % (sx > 0), (x0 + sx * a, y0, z0 + deck))
        K.box(name + "_leaf%d" % (sx > 0), (-sx * a / 2, 0, 0), (a - 0.04, 1.6, 0.25), "asphalt", parent=p)
        K.box(name + "_rail%d" % (sx > 0), (-sx * a / 2, -0.75, 0.25), (a - 0.1, 0.06, 0.3), "red", parent=p)
        if cw:
            S.cw.append(K.box(name + "_cw%d" % (sx > 0), (sx * 1.0, 0, -0.2), (1.4, 1.4, 1.0), "steel_d", parent=p))
        S.piv.append(p)
    S.anchors.update(tb=(x0, y0, z0 + deck + 7.5), pivot=(x0 - a, y0, z0 + deck + 0.5))


def set_bascules(S, ang):
    """open both leaves by ang radians (0 = closed road)."""
    S.piv[0].rotation_euler = (0, -ang, 0)
    S.piv[1].rotation_euler = (0, ang, 0)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    w1 = (T.w(2, 3), T.l1(2))
    w2 = (T.l0(4), T.l1(4) - 0.3)
    d1, d2 = w1[1] - w1[0], w2[1] - w2[0]

    def walk_f(t):
        if t < w1[0]:
            return 0.0
        if t < w1[1]:
            return (t - w1[0]) / (d1 + d2)
        if t < w2[0]:
            return d1 / (d1 + d2)
        return min(1.0, (d1 + min(t, w2[1]) - w2[0]) / (d1 + d2))

    def b0(S):
        S.land, S.br = konigsberg(S)
        marks(S)
        S.pts = walk_points(S)
        S.wk = K.Bean("walker", tuple(S.pts[0]), body="red", h=1.3)
        S.anchors.update(walker=(1.0, 4.2, 2.4), city=(2.8, 0, 1.0))

    def place_walker(S, t):
        f = walk_f(t)
        p, leg = along(S.pts, f)
        S.wk.root.location = (p.x, p.y, 0.3)
        q, _ = along(S.pts, min(1.0, f + 0.01))
        d = q - p
        if d.length > 1e-4:
            S.wk.root.rotation_euler.z = math.atan2(d.y, d.x) + math.pi / 2
        moving = 0.0 < f < 1.0 and (w1[0] <= t < w1[1] or w2[0] <= t < w2[1])
        S.wk.pose(t, hop=0.3 if moving else 0.0, arms_fwd=(0.7, -0.7) if moving else (0, 0),
                  brow=-0.8 if f >= 1.0 else 0.0)
        crossed = (leg + 1) // 2      # bridges fully passed
        for k, (land, br) in enumerate(WALK[1:]):
            K.hide(S.lit[br], k >= crossed)
        K.hide(S.left, f < 1.0)
        K.hide(S.lit[6], True)

    # ---------------- Königsberg: two islands, seven bridges; cross each bridge once? ----------------
    def a0(S, u, lt, t):
        place_walker(S, t)
        for k, b in enumerate(S.br):
            g = K.back_out(K.seg(t, T.w(1, 3) + 0.15 * k, T.w(1, 3) + 0.15 * k + 0.4))
            b.scale = (1.0, 1.0, 1.0 + 1.2 * math.sin(math.pi * min(1.0, g)) * (t < T.l1(1)))
        K.cam_orbit((2.8, 0, 0), 28.0, 90 - 10 * u, 62, 28)
    add(0.0, b0, a0, "map", MAPL)

    def ap(S, u, lt, t):
        place_walker(S, t)
        K.cam_orbit((2.8, 0, 0), 28.0, 80 - 12 * u, 62, 28)
    add(T.l0(3), b0, ap, "pause", DARK)

    def a1(S, u, lt, t):
        place_walker(S, t)
        K.cam_orbit((2.8, 0, 0), 28.0, 90 - 6 * u, 64, 28)
    add(T.l0(4), b0, a1, "try", MAPL)

    # ---------------- Euler turns the city into a drawing: land = points, bridges = lines ----------------
    def b2(S):
        K.box("paper", (3, 0, -0.5), (60, 60, 0.2), "cream")
        S.land, S.br = konigsberg(S, houses=True)
        graph(S)
        K.box("dock", (12.0, 0, 0.1), (2.6, 2.6, 0.4), "stone", bevel=0.05)
        S.euler = K.Bean("euler", (12.0, 0, 0.3), body="purple", h=1.8, hair="white", rot=math.radians(90))
        S.anchors.update(euler=(12.0, 0, 4.4))

    def a2(S, u, lt, t):
        S.euler.pose(t, talk=0.5 if t < T.l1(5) else 0.0, arms=(1.0, 0.3), brow=0.4)
        for k, n in enumerate(S.gnodes.values()):
            g = K.back_out(K.seg(t, T.w(6, 1) + 0.12 * k, T.w(6, 1) + 0.12 * k + 0.4))
            n.scale = (g, g, g)
            K.hide(n, g <= 0.01)
        for k, e in enumerate(S.edges):
            K.hide(e, t < T.w(6, 3) + 0.1 * k)
        gone = t >= T.l1(6)
        for o in list(S.land.values()) + S.br + S.houses:
            K.hide(o, gone)
        K.hide(bpy_obj(S, "water"), gone)
        f = K.ease(K.seg(t, T.l0(6), T.l0(6) + 1.4))
        K.cam_path(f, dict(target=(9.0, 0, 1.8), dist=13.0, yaw=84, pitch=16, lens=28),
                   dict(target=(3.8, 0, 0.3), dist=28.0, yaw=88, pitch=62, lens=28))
    add(T.l0(5), b2, a2, "euler", PAPER)

    # ---------------- in through a bridge, out through a bridge: pairs; except the start and the end ----------------
    def b3(S):
        K.box("paper", (3, 0, -0.5), (60, 60, 0.2), "cream")
        S.nodes = dict(north=(1.0, 4.2, 0.3), south=(1.0, -4.2, 0.3), island=(-1.0, 0, 0.3), east=(6.6, 0, 0.3))
        S.bridge_ends = [("island", "north"), ("island", "north"), ("island", "south"), ("island", "south"),
                         ("island", "east"), ("north", "east"), ("south", "east")]
        S.bridge_mid = [(-2.2, 1.8, 0.4), (0.2, 1.8, 0.4), (-2.2, -1.8, 0.4), (0.2, -1.8, 0.4), (2.45, 0, 0.4),
                        (6.6, 3.5, 0.4), (6.6, -3.5, 0.4)]
        graph(S)
        S.hl = {}
        for k in (1, 4, 0, 2):
            m, (a, b) = S.bridge_mid[k], S.bridge_ends[k]
            e = [K.cyl_between("h%da" % k, (S.nodes[a][0], S.nodes[a][1], 0.62), (m[0], m[1], 0.62), 0.15, "yellow"),
                 K.cyl_between("h%db" % k, (m[0], m[1], 0.62), (S.nodes[b][0], S.nodes[b][1], 0.62), 0.15, "yellow")]
            S.hl[k] = K.join(e, "hl%d" % k)
        S.dot = K.sphere("dot", (0, 0, 0.9), 0.3, "red", seg=12, rings=8)
        S.flag_s = K.join([K.cyl("fs_p", (1.0, 5.0, 1.0), 0.05, 2.0, "ink"),
                           K.box("fs_f", (1.0, 5.4, 1.7), (0.05, 0.8, 0.5), "green")], "flag_start")
        S.flag_e = K.join([K.cyl("fe_p", (6.6, 0.8, 1.0), 0.05, 2.0, "ink"),
                           K.box("fe_f", (6.6, 1.2, 1.7), (0.05, 0.8, 0.5), "red")], "flag_end")
        S.anchors.update({"d_" + k: (v[0], v[1], 1.4) for k, v in S.nodes.items()})
        S.anchors.update(node=(-1.0, 0, 1.6))

    def a3(S, u, lt, t):
        # a traveller passes through the island: in on bridge 1, out on bridge 4; then in on 0, out on 2
        p_in = Vector((1.0, 4.2, 0.9))
        legs = [((1.0, 4.2), S.bridge_mid[1], (-1.0, 0)), ((-1.0, 0), S.bridge_mid[4], (6.6, 0))]
        f = K.seg(t, T.w(7, 1), T.l1(7))
        if f < 0.5:
            a, m, b = legs[0]
            g = f * 2
        else:
            a, m, b = legs[1]
            g = (f - 0.5) * 2
        pa, pm, pb = Vector((a[0], a[1], 0.9)), Vector((m[0], m[1], 0.9)), Vector((b[0], b[1], 0.9))
        p = pa.lerp(pm, g * 2) if g < 0.5 else pm.lerp(pb, (g - 0.5) * 2)
        S.dot.location = p if t >= T.w(7, 1) else p_in
        K.hide(S.dot, t >= T.l0(8))
        K.hide(S.hl[1], not (T.w(7, 4) <= t < T.l1(8)))
        K.hide(S.hl[4], not (T.w(7, 6) <= t < T.l1(8)))
        K.hide(S.hl[0], not (T.w(8, 4) <= t < T.l1(8)))
        K.hide(S.hl[2], not (T.w(8, 4) <= t < T.l1(8)))
        K.hide(S.flag_s, not (T.w(9, 1) <= t < T.l0(10)))
        K.hide(S.flag_e, not (T.w(9, 3) <= t < T.l0(10)))
        K.cam_orbit((2.8, 0, 0.3), 25.0, 90 - 6 * u, 66, 28)
    add(T.l0(7), b3, a3, "pairs", PAPER)

    # ---------------- network science and today's maps ----------------
    def b4(S):
        S.nn, S.ne = [], []
        pts = []
        for k in range(46):
            r = 0.6 + 6.5 * math.sqrt((k + 0.5) / 46)
            a = k * 2.39996
            pts.append((r * math.cos(a), r * math.sin(a), 0.6 * math.sin(k * 1.3)))
        for k, p in enumerate(pts):
            S.nn.append((K.sphere("nn%d" % k, p, 0.22 + 0.1 * (k % 3 == 0), ("orange", "yellow", "pink")[k % 3],
                                  seg=10, rings=6), math.sqrt(p[0] ** 2 + p[1] ** 2)))
        for i in range(len(pts)):
            ds = sorted(range(len(pts)), key=lambda j: (Vector(pts[i]) - Vector(pts[j])).length)
            for j in ds[1:3]:
                if i < j:
                    S.ne.append((K.cyl_between("ne%d_%d" % (i, j), pts[i], pts[j], 0.04, "white"),
                                 max(math.hypot(*pts[i][:2]), math.hypot(*pts[j][:2]))))
        S.anchors.update(net=(0, 0, 2.5))

    def a4(S, u, lt, t):
        R = 1.0 + 7.0 * K.ease(K.seg(t, T.l0(12), T.l1(12)))
        for o, r in S.nn:
            K.hide(o, r > R)
        for o, r in S.ne:
            K.hide(o, r > R)
        K.cam_orbit((0, 0, 0), 22.0, 20 * u, 50 - 10 * u, 28)
    add(T.l0(12), b4, a4, "network", NET)

    def b5(S):
        K.box("ground", (0, 0, -0.1), (60, 60, 0.2), "grey")
        S.route = []
        for k in range(-4, 5):
            K.box("rx%d" % k, (0, k * 2.4, 0.02), (24, 0.6, 0.04), "asphalt")
            K.box("ry%d" % k, (k * 2.4, 0, 0.02), (0.6, 24, 0.04), "asphalt")
        for i in range(-4, 4):
            for j in range(-4, 4):
                h = 0.5 + ((i * 7 + j * 3) % 5) * 0.35
                K.box("bk%d_%d" % (i, j), (i * 2.4 + 1.2, j * 2.4 + 1.2, h / 2), (1.5, 1.5, h),
                      ("cream", "stone", "brick", "white")[(i + j) % 4])
        path = [(-7.2, -7.2), (-7.2, -2.4), (-2.4, -2.4), (-2.4, 2.4), (4.8, 2.4), (4.8, 7.2)]
        for k in range(len(path) - 1):
            (xa, ya), (xb, yb) = path[k], path[k + 1]
            S.route.append(K.box("rt%d" % k, ((xa + xb) / 2, (ya + yb) / 2, 0.08),
                                 (abs(xb - xa) + 0.45, abs(yb - ya) + 0.45, 0.06), "yellow"))
        S.pin = K.join([K.cyl("pin_c", (4.8, 7.2, 0.6), 0.35, 1.2, "red", r2=0.0, rot=(math.pi, 0, 0)),
                        K.sphere("pin_s", (4.8, 7.2, 1.45), 0.45, "red")], "pin")
        K.sphere("me", (-7.2, -7.2, 0.3), 0.35, "blue")
        S.anchors.update(pin=(4.8, 7.2, 2.4), route=(0, 0, 1.5))

    def a5(S, u, lt, t):
        n = len(S.route)
        f = K.seg(t, T.w(13, 2), T.l1(13))
        for k, r in enumerate(S.route):
            K.hide(r, f * n < k + 0.2)
        g = K.back_out(K.seg(t, T.w(13, 5), T.w(13, 5) + 0.5))
        S.pin.scale = (g, g, g)
        K.hide(S.pin, g <= 0.01)
        K.cam_orbit((-0.6, 0, 0.5), 33.0, -20 + 10 * u, 66, 28)
    add(T.l0(13), b5, a5, "maps", CITY)

    # ---------------- teaser: Tower Bridge opens ----------------
    def bt(S):
        tower_bridge(S, cw=False)

    def at(S, u, lt, t):
        set_bascules(S, math.radians(80) * K.ease(K.seg(t, T.w(14, 5), T.w(14, 5) + 1.8)))
        K.cam_orbit((0, 0, 3.6), 34.0, -12 + 8 * u, 12, 28)
    add(T.w(14, 4), bt, at, "teaser", LONDON)
    return L


def bpy_obj(S, name):
    import bpy
    return bpy.data.objects.get(name)


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="كونيجسبرج", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(0, 4), t1=T.l1(0) + 0.1, text="جزيرتان", anchor="island", dy=-50, size=105, bg=G_)
    add(type="card", t0=T.w(1, 3), t1=T.l1(1) + 0.1, text="سبعة جسور", x=0.5, y=0.2, size=110, bg=W_)
    add(type="text", t0=T.l0(2), t1=T.l1(2) + 0.1, text="دون أن تكرر جسرا؟", x=0.5, y=0.12, size=100, fill=Y_)
    add(type="emoji", t0=T.l0(3), t1=T.l1(3) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(4, 3), t1=T.l1(4) + 0.1, text="سنين طويلة", x=0.5, y=0.12, size=100, bg=W_)
    add(type="emoji", t0=T.l1(4) - 0.3, t1=T.l1(4) + 0.1, code="274c", x=0.5, y=0.22, size=120)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="عالم الرياضيات", anchor="euler", dy=-50, size=115, bg=Y_)
    add(type="card", t0=T.w(6, 1), t1=T.l1(6) + 0.1, text="اليابسة نقاط", x=0.5, y=0.11, size=95,
        bg=(255, 170, 90))
    add(type="card", t0=T.w(6, 3), t1=T.l1(6) + 0.1, text="والجسور خطوط", x=0.5, y=0.19, size=95, bg=W_)
    add(type="card", t0=T.w(7, 4), t1=T.l1(7) + 0.1, text="تدخل بجسر", x=0.5, y=0.11, size=100, bg=Y_)
    add(type="card", t0=T.w(7, 6), t1=T.l1(7) + 0.1, text="وتخرج بجسر", x=0.5, y=0.19, size=100, bg=Y_)
    add(type="card", t0=T.w(8, 4), t1=T.l1(8) + 0.1, text="أزواجا", anchor="node", dy=-50, size=115, bg=G_)
    add(type="card", t0=T.w(9, 1), t1=T.l1(9) + 0.1, text="البداية", anchor="d_north", dy=-60, size=95, bg=G_)
    add(type="card", t0=T.w(9, 3), t1=T.l1(9) + 0.1, text="النهاية", anchor="d_east", dy=-80, size=95, bg=R)
    for k, (nd, n) in enumerate((("island", 5), ("north", 3), ("south", 3), ("east", 3))):
        add(type="card", t0=T.w(10, 2) + 0.2 * k, t1=T.l1(10) + 0.1, text=str(n), anchor="d_" + nd, dy=-40,
            size=120, bg=R)
    add(type="card", t0=T.w(10, 5), t1=T.l1(10) + 0.1, text="فردية", x=0.5, y=0.12, size=115, bg=W_)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="مستحيل", x=0.5, y=0.12, size=125, bg=R)
    add(type="emoji", t0=T.w(11, 2), t1=T.l1(11) + 0.1, code="274c", x=0.5, y=0.22, size=120)
    add(type="card", t0=T.w(12, 4), t1=T.l1(12) + 0.1, text="علم الشبكات", x=0.5, y=0.12, size=110, bg=Y_)
    add(type="card", t0=T.w(13, 2), t1=T.l1(13) + 0.1, text="الخرائط", x=0.5, y=0.12, size=115, bg=W_)
    add(type="card", t0=T.w(13, 5), t1=T.l1(13) + 0.1, text="الطريق", anchor="pin", dy=-50, size=105, bg=G_)
    add(type="card", t0=T.l0(14), t1=T.w(14, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="جسر البرج في لندن", x=0.5, y=0.14, size=95, bg=W_)
    return O


def sfx(T):
    return [("tick", 0.1), ("pop", T.w(0, 4)), ("pop", T.w(1, 3)), ("whoosh", T.w(2, 3), -8), ("sting", T.l0(3)),
            ("groan", T.l1(4) - 0.3, -8), ("stamp", T.w(5, 2)), ("pop", T.w(6, 1)), ("pop", T.w(6, 3)),
            ("whoosh", T.w(7, 1), -8), ("ding", T.w(8, 4)), ("pop", T.w(9, 1)), ("pop", T.w(9, 3)),
            ("pop", T.w(10, 2)), ("ding", T.w(10, 5)), ("stamp", T.w(11, 2)), ("riser", T.l0(12), -10),
            ("ding", T.w(13, 5)), ("ding", T.l0(14)), ("whoosh", T.w(14, 4), -6)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before Euler's idea; lift as the network grows."""
    return [("muffle", T.l0(3), T.l1(3)), ("cut", T.l0(5) - 0.5, T.l0(5)), ("lift", T.l0(12), T.l1(12))]
