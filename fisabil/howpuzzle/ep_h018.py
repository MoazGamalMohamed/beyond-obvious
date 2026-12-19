"""FS-H018 «كيف يعبر الإنترنت المحيطات» — submarine fibre-optic cables.

Almost all intercontinental data runs through submarine cables, not satellites; some systems are longer than
20,000 km (e.g. 2Africa ~45,000 km). In the deep ocean the cable is about garden-hose thick (~2 cm); inside are
optical fibres, each about as thick as a human hair, carrying data as pulses of light. Repeaters along the cable
re-amplify the light every several tens of km. Cable ships lay it while sailing; near shore it is ploughed into
the seabed. Most faults are from ship anchors and fishing gear; shark bites are rare.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["الإنترنت", "الأقمار", "كابلات", "عشرين", "ألف", "خرطوم", "الزجاج", "شعرة", "الضوء", "يومض",
             "مكرر", "السفن", "الرمل", "مراسي", "الصيد", "القرش", "نادرا", "المحيط", "الثقيلة"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
SPACE = {"bg": "grad:05051a:1a1a4a", "clouds": False, "vignette": 0.3}
DEEP = {"bg": "grad:021a3a:0a5a8a", "clouds": False, "vignette": 0.35}
LAB = {"bg": "grad:1a1030:4a2a6a", "clouds": False, "vignette": 0.3}
SEA = {"bg": "grad:7fc8ff:ffe6b8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
ROOM = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}

R_E = 5.0
LAND = [(45, 10, 2.6), (50, 80, 3.4), (5, 20, 2.6), (-20, 25, 2.0), (40, -100, 3.0), (-15, -60, 2.4),
        (-25, 135, 2.1), (25, 78, 1.7), (60, 100, 2.6)]
LINKS = [((40, -74), (50, -5)), ((35, -120), (35, 139)), ((30, 32), (1, 104)), ((-34, 18), (50, -5)),
         ((1, 104), (-33, 151)), ((-23, -43), (40, -74)), ((25, 55), (19, 73))]


def ll(lat, lon, r=R_E):
    la, lo = math.radians(lat), math.radians(lon)
    return (r * math.cos(la) * math.cos(lo), r * math.cos(la) * math.sin(lo), r * math.sin(la))


def arc_pts(a, b, n=12, r=R_E + 0.08):
    pa, pb = [ll(*a, r=1.0), ll(*b, r=1.0)]
    out = []
    om = math.acos(max(-1.0, min(1.0, sum(x * y for x, y in zip(pa, pb)))))
    for i in range(n + 1):
        f = i / n
        s0 = math.sin((1 - f) * om) / math.sin(om)
        s1 = math.sin(f * om) / math.sin(om)
        v = [s0 * x + s1 * y for x, y in zip(pa, pb)]
        out.append(tuple(r * c for c in v))
    return out


def globe(S):
    K.PAL.update(fiber=(0.3, 0.9, 1.0), pulse=(1.0, 0.95, 0.4), jacket=(0.12, 0.12, 0.14), hose=(0.2, 0.75, 0.3),
                 cu=(0.95, 0.6, 0.3))
    S.earth = K.empty("earth", (0, 0, 0))
    K.sphere("ocean", (0, 0, 0), R_E, "water", parent=S.earth, seg=48, rings=28)
    for k, (la, lo, r) in enumerate(LAND):
        p = ll(la, lo, R_E - 0.85 * r)          # only a thin cap shows above the sea
        K.sphere("land%d" % k, p, r, ("grass", "grass_d", "sand")[k % 3], parent=S.earth, seg=24, rings=14)
    S.cables, S.cable_pts = [], []
    for k, (a, b) in enumerate(LINKS):
        pts = arc_pts(a, b)
        S.cable_pts.append(pts)
        S.cables.append([K.cyl_between("cb%d_%d" % (k, i), pts[i], pts[i + 1], 0.06, "pulse", parent=S.earth)
                         for i in range(len(pts) - 1)])
    S.pulses = [K.sphere("pl%d" % k, (0, 0, 0), 0.16, "white", parent=S.earth) for k in range(len(LINKS))]
    S.sat = K.empty("sat", (0, 0, 0))
    K.box("sat_b", (0, 0, 0), (0.5, 0.5, 0.5), "gold", parent=S.sat)
    for sd in (-1, 1):
        K.box("sat_p%d" % (sd > 0), (sd * 0.9, 0, 0), (1.0, 0.05, 0.4), "navy", parent=S.sat)
    S.anchors.update(earth=(0, 0, R_E + 1.0), sat=(2.5, -6.5, 5.6), cable=ll(45, -40, R_E + 0.3))


def globe_anim(S, T, t, show_from, pulse_on):
    S.earth.rotation_euler = (0.35, 0, 0.12 * t)
    for k, segs in enumerate(S.cables):
        for i, c in enumerate(segs):
            K.hide(c, t < show_from + 0.08 * k + 0.03 * i)
    for k, p in enumerate(S.pulses):
        f = ((t * 0.5 + k * 0.13) % 1.0)
        pts = S.cable_pts[k]
        i = min(len(pts) - 2, int(f * (len(pts) - 1)))
        g = f * (len(pts) - 1) - i
        p.location = tuple(pts[i][j] + (pts[i + 1][j] - pts[i][j]) * g for j in range(3))
        K.hide(p, not pulse_on)
    S.sat.location = (2.5 + 0.3 * math.sin(t), -6.5, 4.5 + 0.2 * math.cos(1.3 * t))
    S.sat.rotation_euler = (0, 0, 0.4 * t)


# ---------------- deep seabed: cable next to a garden hose ----------------
def seabed(S):
    K.PAL.update(jacket=(0.12, 0.12, 0.14), hose=(0.2, 0.75, 0.3))
    K.box("bed", (0, 0, -0.3), (80, 80, 0.6), "sand_d")
    S.cab = K.cyl_between("deepcab", (-30, 0.4, 0.2), (30, 0.4, 0.2), 0.2, "jacket")
    S.hose = K.cyl_between("hose", (-1.8, -0.6, 0.2), (2.4, -0.4, 0.2), 0.2, "hose")
    K.torus("hose_coil", (-2.6, -0.9, 0.2), 0.8, 0.2, "hose")
    for k in range(6):
        K.rock("rk%d" % k, (-7 + 2.8 * k, 2.6 + (k % 2), 0.2), 0.5 + 0.1 * (k % 3), seed=k)
    S.fish = [K.sphere("fish%d" % k, (0, 0, 0), 0.28, ("orange", "yellow", "pink")[k % 3], scale=(1.8, 0.6, 0.9))
              for k in range(4)]
    S.anchors.update(cab=(1.0, 0.4, 0.6), hose=(0.3, -0.5, 0.6))


def seabed_anim(S, T, t):
    for k, f in enumerate(S.fish):
        f.location = (-5 + 3.0 * k + (0.8 * t) % 4.0, 2.0 + 0.5 * math.sin(t + k), 2.0 + 0.6 * (k % 2))


# ---------------- inside the cable ----------------
def inside(S):
    K.PAL.update(fiber=(0.3, 0.9, 1.0), pulse=(1.0, 0.95, 0.4), jacket=(0.12, 0.12, 0.14), cu=(0.95, 0.6, 0.3),
                 hair=(0.45, 0.28, 0.15))
    K.box("floor", (0, 0, -2.0), (40, 60, 0.4), "dark")
    rot = (math.pi / 2, 0, 0)
    L1 = 30.0
    def tube(name, r, y0, m):          # a layer from y0 back to y = L1
        return K.cyl(name, (0, (y0 + L1) / 2, 0), r, L1 - y0, m, rot=rot, verts=36)
    tube("jacket", 1.0, 0.0, "jacket")
    for k in range(14):
        a = 2 * math.pi * k / 14
        K.cyl("steel%d" % k, (0.78 * math.cos(a), (-0.9 + L1) / 2, 0.78 * math.sin(a)), 0.12, L1 + 0.9, "metal",
              rot=rot, verts=10)
    tube("copper", 0.62, -1.8, "cu")
    tube("core", 0.42, -2.7, "white")
    S.fibers = []
    for k in range(8):
        a = 2 * math.pi * k / 8
        x, z = 0.22 * math.cos(a), 0.22 * math.sin(a)
        S.fibers.append((x, z))
        K.cyl("fib%d" % k, (x, (-6.0 + L1) / 2, z), 0.05, L1 + 6.0, "fiber", rot=rot, verts=8)
    S.hair = K.cyl("hair", (0.75, -5.2, 0.0), 0.05, 2.4, "hair", rot=rot, verts=8)
    S.pulses = [K.sphere("ip%d" % k, (0, 0, 0), 0.13, "pulse") for k in range(32)]
    S.rep = K.cyl("repeater", (0, 12.0, 0), 1.5, 3.0, "gold", rot=rot, verts=32)
    S.anchors.update(fib=(0.3, -5.5, 0.4), hair=(0.75, -6.0, 0.3), rep=(0, 12.0, 1.8), layers=(-1.0, -1.0, 1.0))


def inside_anim(S, T, t):
    on = t >= T.l0(7)
    K.hide(S.hair, not (T.l0(6) <= t < T.l0(7)))
    K.hide(S.rep, t < T.w(8, 4))
    for k, p in enumerate(S.pulses):
        x, z = S.fibers[k % 8]
        y = 24.0 - ((t * 9.0 + 3.1 * k) % 30.0)
        p.location = (x, y, z)
        weak = 0.5 if (t >= T.w(8, 1) and y < 12.0 and t < T.w(8, 4)) else 1.0
        boost = 1.3 if (t >= T.w(8, 4) and y < 12.0) else 1.0
        s = weak * boost
        p.scale = (s, s, s)
        K.hide(p, not on)


# ---------------- the cable ship and the beach ----------------
def ship(S):
    K.PAL.update(jacket=(0.12, 0.12, 0.14), seadeep=(0.10, 0.40, 0.75))
    K.box("bed", (0, 2, -0.3), (80, 6, 0.6), "sand_d")
    K.box("sea", (0, 3.0, 3.0), (80, 4.0, 6.0), "seadeep")
    S.ship = K.empty("ship", (0, 0.5, 6.0))
    K.poly_prism("hull", [(-3.0, 0.0), (3.4, 0.0), (4.2, 1.4), (-3.6, 1.4)], 2.0, "red", loc=(0, 1.0, -0.6),
                 parent=S.ship)
    K.box("deck", (-0.6, 0.0, 1.2), (3.0, 1.8, 1.4), "white", parent=S.ship)
    K.box("bridge", (-1.4, 0.0, 2.3), (1.2, 1.6, 0.8), "white", parent=S.ship)
    K.cyl("drum", (2.2, 0.0, 1.2), 0.7, 1.6, "jacket", rot=(math.pi / 2, 0, 0), parent=S.ship)
    S.lay = [K.cyl_between("lay%d" % k, (0, 0, 0), (0, 0, 1), 0.08, "jacket") for k in range(10)]
    S.anchors.update(ship=(0, 0.5, 9.4), bed=(-6, 0.9, 0.6))


def ship_anim(S, T, t):
    x = -6.0 + 8.0 * K.seg(t, T.l0(9), T.l1(9) + 1.0)
    S.ship.location = (x, 0.5, 6.0 + 0.08 * math.sin(2 * t))
    stern = (x - 3.2, 0.5, 5.6)
    pts = []
    for k in range(11):        # catenary-ish curve from the stern down to the seabed behind the ship
        f = k / 10
        pts.append((stern[0] - 7.0 * f, 0.5, stern[2] - 5.4 * (1 - (1 - f) ** 2)))
    for k, c in enumerate(S.lay):
        a, b = pts[k], pts[k + 1]
        dx, dz = b[0] - a[0], b[2] - a[2]
        L = math.hypot(dx, dz)
        c.location = a
        c.rotation_euler = (0, math.atan2(dx, dz), 0)
        c.scale = (1, 1, L)


def beach(S):
    K.PAL.update(jacket=(0.12, 0.12, 0.14))
    K.box("sea", (0, 8, -0.2), (60, 16, 0.4), "water")
    K.poly_prism("shore", [(-10.0, 0.0), (6.0, 0.0), (6.0, 1.2), (-10.0, 0.1)], 30, "sand", loc=(0, 0, 0),
                 rot=(0, 0, math.pi / 2))
    S.trench = K.box("trench", (0, -2, 0.55), (0.6, 14, 0.1), "sand_d")
    S.bcab = K.cyl_between("bcab", (0, 10, 0.1), (0, -9, 1.0), 0.14, "jacket")
    S.plow = K.empty("plow", (0, 0, 0))
    K.box("plow_b", (0, 0, 0.9), (1.6, 2.2, 1.0), "yellow", parent=S.plow, bevel=0.08)
    K.box("plow_k", (0, 1.2, 0.4), (0.3, 0.6, 0.8), "dark", parent=S.plow)
    S.anchors.update(plow=(0, 0, 2.2), beach=(0, -4, 1.6))


def beach_anim(S, T, t):
    u = K.ease(K.seg(t, T.l0(10), T.l1(10)))
    S.plow.location = (0, 6.0 - 12.0 * u, 0.3 + 0.06 * u * 12 * 0.0)
    S.bcab.scale = (1, 1, 1)
    K.hide(S.bcab, False)


# ---------------- the dangers ----------------
def danger(S):
    K.PAL.update(jacket=(0.12, 0.12, 0.14))
    K.box("bed", (0, 0, -0.3), (80, 80, 0.6), "sand_d")
    K.cyl_between("dcab", (-30, 0, 0.2), (30, 0, 0.2), 0.2, "jacket")
    S.anchor = K.empty("anchor", (-2.0, 0, 9.0))
    K.cyl("an_sh", (0, 0, 1.2), 0.12, 2.4, "metal", parent=S.anchor)
    K.torus("an_ring", (0, 0, 2.6), 0.3, 0.08, "metal", parent=S.anchor, rot=(math.pi / 2, 0, 0))
    for sd in (-1, 1):
        K.cyl_between("an_arm%d" % (sd > 0), (0, 0, 0.1), (0.9 * sd, 0, 0.7), 0.1, "metal", parent=S.anchor)
    S.net = K.empty("net", (3.0, 0, 0.0))
    for k in range(6):
        K.cyl_between("nv%d" % k, (-1.2 + 0.5 * k, 0, 0.1), (-1.2 + 0.5 * k, 0, 2.0), 0.03, "white", parent=S.net)
        K.cyl_between("nh%d" % k, (-1.3, 0, 0.1 + 0.38 * k), (1.3, 0, 0.1 + 0.38 * k), 0.03, "white", parent=S.net)
    S.shark = K.empty("shark", (0, 2.5, 3.0))
    K.sphere("sh_b", (0, 0, 0), 0.6, "grey", parent=S.shark, scale=(3.0, 0.9, 1.0))
    K.poly_prism("sh_f", [(-0.5, 0.0), (0.4, 0.0), (-0.3, 1.0)], 0.12, "grey", loc=(0, 0.06, 0.4), parent=S.shark)
    K.poly_prism("sh_t", [(0.0, -0.6), (0.8, 0.0), (0.0, 0.6)], 0.12, "grey", loc=(-2.3, 0.06, 0.0), parent=S.shark,
                 rot=(0, 0, math.pi))
    K.sphere("sh_e", (1.4, -0.45, 0.15), 0.08, "black", parent=S.shark)
    S.anchors.update(anchor=(-2.0, 0, 3.0), net=(3.0, 0, 2.4), shark=(0, 2.5, 4.0))


def danger_anim(S, T, t):
    u = K.ease_in(K.seg(t, T.w(11, 2), T.w(11, 3) + 0.3)) if hasattr(K, "ease_in") else K.seg(t, T.w(11, 2), T.w(11, 3))
    S.anchor.location = (-2.0, 0, 9.0 - 8.6 * u)
    S.net.location = (6.0 - 3.0 * K.ease(K.seg(t, T.w(11, 4), T.l1(11))), 0, 0)
    K.hide(S.shark, t < T.l0(12))
    S.shark.location = (6.0 - 6.0 * K.ease(K.seg(t, T.l0(12), T.l1(12))), 2.5, 3.0 + 0.2 * math.sin(3 * t))


def scale_teaser(S):
    K.box("table", (0, 0, -0.3), (40, 40, 0.6), "wood")
    K.cyl("base", (0, 0, 0.1), 1.0, 0.2, "gold")
    K.cyl("pole", (0, 0, 1.5), 0.12, 2.8, "gold")
    S.beam = K.empty("beam", (0, 0, 2.9))
    K.box("bm", (0, 0, 0), (4.4, 0.16, 0.16), "gold", parent=S.beam)
    for sd in (-1, 1):
        K.cyl("pan%d" % (sd > 0), (2.0 * sd, 0, -1.2), 0.9, 0.08, "gold", parent=S.beam)
        for j in range(3):
            K.cyl_between("str%d_%d" % (sd > 0, j), (2.0 * sd, 0, 0), (2.0 * sd + 0.8 * math.cos(2.1 * j), 0.8 * math.sin(2.1 * j), -1.2),
                          0.02, "dark", parent=S.beam)
    for k in range(8):
        K.sphere("ball%d" % k, (-3.2 + 0.9 * k, -1.6, 0.35), 0.35, "red" if k == 5 else "blue")
    S.anchors.update(beam=(0, 0, 3.6))


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def bg(S):
        globe(S)

    def ag(S, u, lt, t):
        if t < T.l0(1):
            K.cam_path(K.seg(t, 0, T.l0(1)), P((0, 0, 0.6), 33, -20, 14, 28), P((0, 0, 0.6), 31, -10, 14, 28))
        else:
            K.cam_path(K.seg(t, T.l0(1), T.l0(3)), P((0, 0, 0), 31, -6, 18, 28), P((0, 0, 0), 29, 4, 22, 28))
        globe_anim(S, T, t, T.w(1, 6), t >= T.w(2, 0))
        K.hide(S.sat, t >= T.w(1, 0))
    add(0.0, bg, ag, "globe", SPACE)

    def bs(S):
        seabed(S)

    def as_(S, u, lt, t):
        K.cam_path(u, P((0.3, 0, 0.4), 7.5, -24, 24, 28), P((0.3, 0, 0.4), 6.5, -10, 26, 28))
        seabed_anim(S, T, t)
    add(T.l0(3), bs, as_, "deep", DEEP)

    def bi(S):
        inside(S)

    def ai(S, u, lt, t):
        if t < T.l0(6):
            K.cam_path(K.seg(t, T.l0(4), T.l0(6)), P((0, -1.5, 0), 8.0, -40, 16, 28), P((0, -2.5, 0), 6.5, -30, 14, 28))
        elif t < T.l0(8):
            K.cam_path(K.seg(t, T.l0(6), T.l0(8)), P((0.4, -5.4, 0), 5.0, -62, 16, 28), P((0.3, -5.0, 0), 6.0, -50, 14, 28))
        else:
            K.cam_path(K.seg(t, T.l0(8), T.l0(9)), P((0, 8.0, 0), 16, -60, 20, 28), P((0, 10.0, 0), 15, -50, 20, 28))
        inside_anim(S, T, t)
    add(T.l0(4), bi, ai, "inside", LAB)

    def bsh(S):
        ship(S)

    def ash(S, u, lt, t):
        K.cam_path(u, P((-4, 0, 4.0), 20, -4, 8, 28), P((-2, 0, 4.0), 19, 4, 8, 28))
        ship_anim(S, T, t)
    add(T.l0(9), bsh, ash, "ship", SEA)

    def bb(S):
        beach(S)

    def ab(S, u, lt, t):
        K.cam_path(u, P((0, 0, 1.0), 16, -30, 24, 28), P((0, -2, 1.0), 14, -18, 26, 28))
        beach_anim(S, T, t)
    add(T.l0(10), bb, ab, "beach", SEA)

    def bd(S):
        danger(S)

    def ad(S, u, lt, t):
        K.cam_path(u, P((0.5, 0, 2.6), 15, -12, 10, 28), P((0.5, 0, 2.6), 13.5, 2, 10, 28))
        danger_anim(S, T, t)
    add(T.l0(11), bd, ad, "danger", DEEP)

    def ag2(S, u, lt, t):
        K.cam_path(u, P((0, 0, 0), 31, 10, 18, 28), P((0, 0, 0), 29, 20, 20, 28))
        globe_anim(S, T, t, -1.0, True)
        K.hide(S.sat, True)
    add(T.l0(13), bg, ag2, "you", SPACE)

    def bt(S):
        scale_teaser(S)

    def at(S, u, lt, t):
        K.cam_path(u, P((0, 0, 1.8), 11, -14, 14, 28), P((0, 0, 1.8), 9.5, -2, 14, 28))
        S.beam.rotation_euler = (0, 0.15 * math.sin(2.5 * t), 0)
    add(T.w(14, 4), bt, at, "teaser", ROOM)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 4), text="عبر الأقمار الصناعية؟", x=0.5, y=0.12, size=95, fill=Y_)
    add(type="emoji", t0=T.w(0, 5), t1=T.l1(0) + 0.1, code="1f6f0_fe0f", anchor="sat", size=130)
    add(type="emoji", t0=T.w(1, 0), t1=T.w(1, 4), code="274c", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.w(1, 6), t1=T.l1(1) + 0.1, text="كابلات قاع البحر", x=0.5, y=0.13, size=100, bg=Y_)
    add(type="card", t0=T.w(2, 4), t1=T.l1(2) + 0.1, text="20,000+ كيلومتر", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(3, 1), t1=T.l1(3) + 0.1, text="الكابل", anchor="cab", dy=-70, size=90, bg=W_)
    add(type="card", t0=T.w(3, 5), t1=T.l1(3) + 0.1, text="خرطوم الحديقة", anchor="hose", dy=90, size=85, bg=G_)
    add(type="emoji", t0=T.w(4, 0), t1=T.l1(4) + 0.1, code="1f914", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="خيوط الزجاج", anchor="fib", dy=-120, size=95, bg=B)
    add(type="card", t0=T.w(6, 4), t1=T.l1(6) + 0.1, text="شعرة", anchor="hair", dy=-60, size=90, bg=W_)
    add(type="emoji", t0=T.w(7, 0), t1=T.l1(7) + 0.1, code="26a1", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.w(8, 5), t1=T.l1(8) + 0.1, text="مكرر الإشارة", anchor="rep", dy=-80, size=90, bg=Y_)
    add(type="emoji", t0=T.w(9, 2), t1=T.l1(9) + 0.1, code="1f6a2", anchor="ship", dy=-40, size=130)
    add(type="card", t0=T.w(10, 2), t1=T.l1(10) + 0.1, text="تحت الرمل", anchor="plow", dy=-80, size=95, bg=W_)
    add(type="emoji", t0=T.w(11, 3), t1=T.l1(11) + 0.1, code="2693", anchor="anchor", dx=150, size=120)
    add(type="emoji", t0=T.w(11, 5), t1=T.l1(11) + 0.1, code="1f3a3", anchor="net", dy=-90, size=120)
    add(type="emoji", t0=T.w(12, 2), t1=T.l1(12) + 0.1, code="1f988", x=0.3, y=0.13, size=130)
    add(type="card", t0=T.w(12, 5), t1=T.l1(12) + 0.1, text="نادرا", x=0.62, y=0.13, size=105, bg=G_)
    add(type="emoji", t0=T.w(13, 2), t1=T.l1(13) + 0.1, code="1f4f1", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.l0(14), t1=T.w(14, 4), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y_)
    add(type="emoji", t0=T.l0(14) + 0.1, t1=T.w(14, 4), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="لغز الغد", x=0.5, y=0.14, size=110, bg=W_)
    add(type="emoji", t0=T.w(14, 6), t1=T.l1(14) + 0.6, code="2696_fe0f", anchor="beam", dy=-90, size=120)
    return O


def sfx(T):
    return [("whoosh", 0.1), ("pop", T.w(0, 5)), ("groan", T.w(1, 0), -8), ("riser", T.w(1, 6), -10),
            ("ding", T.w(2, 4)), ("splash", T.l0(3), -8), ("pop", T.w(3, 5)), ("tick", T.w(4, 0)),
            ("pop", T.w(5, 2)), ("pop", T.w(6, 4)), ("fizz", T.w(7, 0), -8), ("riser", T.w(8, 4), -10),
            ("splash", T.l0(9), -8), ("thud", T.w(10, 2), -6), ("clang", T.w(11, 3), -4), ("boing", T.w(12, 2)),
            ("ding", T.w(13, 5)), ("ding", T.l0(14)), ("whoosh", T.w(14, 4), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled under the question; a stop before the inside view; lifted at the end."""
    return [("muffle", T.l0(4), T.l1(4)), ("cut", T.l1(4), T.l0(5)), ("lift", T.l0(13), T.l1(13))]
