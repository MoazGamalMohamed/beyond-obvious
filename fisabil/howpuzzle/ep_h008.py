"""FS-H008 «كيف صنعوا حبال جسر البوابة الذهبية» — how the Golden Gate's two main cables were spun in the air.

Facts (Golden Gate Bridge, Highway and Transportation District; Roebling's cable spinning 1935-36):
- the deck hangs from two main cables, each about 0.92 m thick (36 3/8 in);
- the cables were spun in place: spinning wheels ran back and forth between the anchorages over the towers, each
  trip laying a pencil-thin wire (about 5 mm); spinning took about six months;
- each cable holds 27,572 wires; all the wire in both cables is about 129,000 km (80,000 miles), about three times
  round the Earth;
- at the end hydraulic compacting machines squeezed each cable round, then it was wrapped with wire.

Scale in the bridge shots: 1 unit = 10 m (main span 128, towers 22.7 above the water, deck 6.7).
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401  (registers grass, water, ... materials)
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["الحبل", "الجسر", "البوابة", "الذهبية", "حبلين", "الفولاذ", "متر", "رافعه", "الهواء", "العجلة",
             "الدوارة", "السلك", "الرفيع", "ستة", "أشهر", "عشرات", "الآلاف", "ثلاث", "مرات", "الرفيعة", "انقطع",
             "الباقي", "بالمكابس", "كالأسطوانة", "غلفوها", "حكماء", "قبعته"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
SEA = {"bg": "grad:8fd0ff:ffd6a8", "clouds": True, "sun": (0.5, -0.6, 0.5)}
DUSK = {"bg": "grad:ffb07a:6a5acd", "clouds": True, "sun": (0.4, -0.7, 0.35)}
STUDIO = {"bg": "grad:20305a:4a6aa8", "clouds": False, "vignette": 0.3}
SPACE = {"bg": "grad:05060f:1a1a40", "clouds": False, "vignette": 0.4}

HALF, SIDE, TOWER, DECK, SAG_Z = 64.0, 34.0, 22.7, 6.7, 7.6
CY = 1.6                                  # the two cables at y = ±CY


def cable_z(x):
    ax = abs(x)
    if ax <= HALF:
        return SAG_Z + (TOWER - SAG_Z) * (ax / HALF) ** 2
    f = (ax - HALF) / SIDE                # side span: down to the anchorage, with a slight sag
    return TOWER + (3.0 - TOWER) * f - 2.0 * math.sin(math.pi * f)


def cable_path(n=80):
    return [(-HALF - SIDE + (2 * (HALF + SIDE)) * i / n, cable_z(-HALF - SIDE + (2 * (HALF + SIDE)) * i / n)) for i in range(n + 1)]


def along(s):
    """point on the cable path at fraction s (0 = south anchorage, 1 = north anchorage)."""
    pts = cable_path(160)
    f = K.clamp(s) * (len(pts) - 1)
    i = min(int(f), len(pts) - 2)
    u = f - i
    return pts[i][0] + (pts[i + 1][0] - pts[i][0]) * u, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * u


# ============================ the bridge ============================
def tower(name, x):
    parts = []
    for yy in (-CY, CY):
        parts.append(K.box(name + "_l%d" % int(yy * 10), (x, yy, TOWER / 2), (1.1, 1.1, TOWER), "red"))
    for z in (9.5, 14.5, 19.0, TOWER - 0.4):
        parts.append(K.box(name + "_c%d" % int(z), (x, 0, z), (0.9, 2 * CY - 1.0, 0.9), "red"))
    K.join(parts, name)


def bridge(S, cables=True, hangers=True, cr=0.32):
    K.box("sea", (0, 0, -0.5), (900, 900, 1), "water")
    for sd in (-1, 1):
        K.sphere("hill%d" % sd, (sd * 150, 30, -10), 1, "grass", scale=(48, 70, 24), seg=28, rings=14)
        K.box("anch%d" % sd, (sd * (HALF + SIDE), 0, 1.5), (5, 6, 4), "concrete", bevel=0.3)
        tower("tw%d" % sd, sd * HALF)
    K.box("deck", (0, 0, DECK), (2 * (HALF + SIDE), 2 * CY + 0.6, 0.7), "red")
    S.cables = []
    if cables:
        pts = cable_path(80)
        for yy in (-CY, CY):
            segs = [K.cyl_between("cab%d_%d" % (int(yy * 10), i), (pts[i][0], yy, pts[i][1]),
                                  (pts[i + 1][0], yy, pts[i + 1][1]), cr, "red") for i in range(80)]
            S.cables.append(K.join(segs, "cable%d" % int(yy * 10)))
    if hangers:
        hs = []
        for yy in (-CY, CY):
            for k in range(1, 32):
                x = -HALF + 2 * HALF * k / 32
                hs.append(K.cyl("hg%d_%d" % (int(yy * 10), k), (x, yy, (DECK + cable_z(x)) / 2), 0.07,
                                cable_z(x) - DECK, "red"))
        S.hangers = K.join(hs, "hangers")
    S.anchors.update(span=(0, 0, TOWER + 4), tw=(HALF, 0, TOWER + 2), mid=(0, 0, SAG_Z + 2), sea=(0, -20, 0))


def catwalk(S):
    """the spinning set-up: thin catwalk ropes along the cable line and a moving wheel trailing a new wire."""
    pts = cable_path(80)
    segs = [K.cyl_between("cw_%d" % i, (pts[i][0], -CY, pts[i][1] - 0.5), (pts[i + 1][0], -CY, pts[i + 1][1] - 0.5),
                          0.06, "wood") for i in range(80)]
    K.join(segs, "catwalk")
    S.wheel = K.empty("wheel", (0, 0, 0))
    K.torus("wh_rim", (0, 0, 0), 0.9, 0.12, "yellow", parent=S.wheel, rot=(math.pi / 2, 0, 0))
    K.box("wh_sp1", (0, 0, 0), (1.7, 0.08, 0.1), "dark", parent=S.wheel)
    K.box("wh_sp2", (0, 0, 0), (0.1, 0.08, 1.7), "dark", parent=S.wheel)
    # the wire bundle under the wheel's path: four stand-ins of growing thickness, one shown at a time
    S.bundles = []
    for j, r in enumerate((0.06, 0.13, 0.21, 0.30)):
        segs = [K.cyl_between("bd%d_%d" % (j, i), (pts[i][0], -CY, pts[i][1]), (pts[i + 1][0], -CY, pts[i + 1][1]),
                              r, "grey") for i in range(80)]
        S.bundles.append(K.join(segs, "bundle%d" % j))
    # the new wire laid by the current trip: 80 short pieces shown up to the wheel
    S.wire = [K.cyl_between("nw_%d" % i, (pts[i][0], -CY, pts[i][1] + 0.18), (pts[i + 1][0], -CY, pts[i + 1][1] + 0.18),
                            0.08, "yellow") for i in range(80)]
    S.anchors["wheel"] = S.wheel


def spin(S, s, back=False, trips_done=0):
    """wheel at path fraction s; a new wire laid behind it (from the start side of this trip)."""
    x, z = along(s)
    S.wheel.location = (x, -CY, z + 1.0)
    S.wheel.rotation_euler = (0, s * 140 * (-1 if back else 1), 0)
    for i, w in enumerate(S.wire):
        f = (i + 0.5) / 80
        K.hide(w, not ((f <= s) if not back else (f >= s)))
    j = -1 if trips_done < 1 else min(3, (trips_done - 1) // 3)
    for k, o in enumerate(S.bundles):
        K.hide(o, k != j)


# ============================ close-ups ============================
def cable_close(S):
    """real scale (1 unit = 1 m): a cable 0.92 m thick rising past a worker on the catwalk."""
    K.box("cw_floor", (0, 0, -0.1), (30, 2.4, 0.2), "wood")
    for yy in (-1.25, 1.25):
        K.cyl_between("rail%d" % int(yy * 10), (-15, yy, 1.1), (15, yy, 1.1), 0.04, "dark")
    K.box("sea_far", (0, 0, -60), (900, 900, 1), "water")
    K.cyl_between("cab", (-15, 2.0, 0.2), (15, 2.0, 2.8), 0.46, "red", verts=40)
    for k in range(-4, 5):
        x = k * 3.0
        z = 0.2 + (x + 15) / 30 * 2.6
        K.cyl_between("band%d" % k, (x - 0.15, 2.0, z - 0.013), (x + 0.15, 2.0, z + 0.013), 0.5, "dark", verts=40)
    S.man = K.Bean("man", (-1.0, 0.3, 0), body="blue", h=0.88, hat="helmet", rot=math.pi * 0.8)
    x0 = 1.5
    z0 = 0.2 + (x0 + 15) / 30 * 2.6
    S.anchors.update(ctop=(x0, 1.5, z0 + 0.46), cbot=(x0, 1.5, z0 - 0.46), man=S.man.root)


def coil_crane(S):
    K.box("ground", (0, 0, -0.5), (300, 300, 1), "sand")
    S.coil = K.torus("coil", (0, 6, 2.6), 6.0, 2.6, "grey", rot=(0, 0, 0), seg=40, rseg=16)
    S.crane = K.empty("crane", (-14, 2, 0))
    for k in range(10):
        K.box("mast%d" % k, (0, 0, 2.0 + 4.0 * k), (1.6, 1.6, 3.8), "yellow", parent=S.crane)
    K.box("jib", (9, 0, 41.0), (24, 1.2, 1.2), "yellow", parent=S.crane)
    K.box("cw", (-4, 0, 40.0), (3, 2, 3), "concrete", parent=S.crane)
    S.hook = K.cyl("hookline", (20, 4, 20), 0.12, 1.0, "dark", parent=S.crane)
    S.hookb = K.box("hookb", (20, 4, 6), (0.8, 0.8, 0.6), "dark", parent=S.crane)
    S.anchors.update(coil=(0, 6, 8), crane=(-6, 2, 44))


def section(S, n=10, depth=2.4):
    """end view of a cable: a hexagonal pack of wires (3n(n+1)+1 of them) — positions get pressed round later."""
    K.box("bg_floor", (0, 0, -6), (200, 200, 1), "navy")
    S.wires, S.hexpos, S.ring = [], [], []
    d = 0.42
    for q in range(-n, n + 1):
        for r in range(max(-n, -q - n), min(n, -q + n) + 1):
            x = d * (q + r / 2.0)
            z = d * (r * math.sqrt(3) / 2)
            ring = max(abs(q), abs(r), abs(q + r))
            w = K.cyl("w_%d_%d" % (q, r), (x, 0, z), d * 0.47, depth, ("grey" if (q + r) % 3 else "conc_d"),
                      rot=(math.pi / 2, 0, 0), verts=12)
            S.wires.append(w); S.hexpos.append((x, z)); S.ring.append(ring)
    S.n = n
    S.sheath = K.cyl("sheath", (0, 0.2, 0), d * (n + 0.9), depth * 0.9, "red", rot=(math.pi / 2, 0, 0), verts=48)
    K.hide(S.sheath)
    S.jaws = [K.box("jaw%d" % sd, (sd * 9.0, 0, 0), (2.0, depth * 0.6, 9.0), "grey", bevel=0.2) for sd in (-1, 1)]
    S.anchors.update(top=(0, 0, d * n + 1.2), sec=(0, 0, 0))


def press(S, u):
    """u: 0 hexagon .. 1 pressed round (and slightly tighter)."""
    for w, (x, z), rg in zip(S.wires, S.hexpos, S.ring):
        r = math.hypot(x, z)
        if r < 1e-6:
            continue
        hexr = rg * 0.42
        tgt = hexr * 0.93 / r if rg else 1.0
        k = 1 + (tgt - 1) * u
        w.location = (x * k, 0, z * k)


def earth(S):
    S.globe = K.sphere("globe", (0, 0, 0), 6.0, "blue", seg=48, rings=24)
    for k, (a, b, s) in enumerate(((0.3, 0.6, 2.2), (2.2, -0.2, 2.8), (-1.2, 1.0, 1.8), (1.0, -1.1, 2.0), (3.6, 0.3, 2.4))):
        p = (6.0 * math.cos(b) * math.cos(a), 6.0 * math.cos(b) * math.sin(a), 6.0 * math.sin(b))
        K.sphere("land%d" % k, p, s, "green", scale=(1, 1, 0.55), rot=(0, math.pi / 2 - b, a))
    S.loops = [K.torus("loop%d" % k, (0, 0, 0), 6.5 + 0.35 * k, 0.09, "yellow", rot=(0.5 + 0.45 * k, 0.3 * k, 0), seg=64, rseg=8)
               for k in range(3)]
    for o in S.loops:
        K.hide(o)
    S.anchors["globe"] = (0, 0, 7.5)


def strands(S):
    """a hanging weight held by seven thin wires; one snaps and the rest still hold it."""
    K.box("floor", (0, 0, -0.5), (80, 80, 1), "navy")
    K.box("beam", (0, 0, 9.0), (8.0, 1.0, 0.6), "grey")
    S.wt = K.box("weight", (0, 0, 2.0), (4.2, 2.0, 2.0), "orange", bevel=0.15)
    S.sw = []
    for k in range(7):
        x = -1.8 + 0.6 * k
        S.sw.append(K.cyl("sw%d" % k, (x, 0, 5.85), 0.07, 5.7, "grey" if k != 3 else "red"))
    S.cut = [K.cyl("cut%d" % k, (-1.8 + 0.6 * 3, 0, 0), 0.07, 1.0, "red") for k in range(2)]
    for o in S.cut:
        K.hide(o)
    S.anchors.update(wt=(0, -1, 2.0), top=(0, 0, 10.4), mid=(0.0, -0.5, 6.0))


def snap(S, u, dip):
    """u: 0 whole .. 1 snapped (the middle wire splits into two hanging ends); dip: weight drop."""
    zw = 2.0 - dip
    S.wt.location.z = zw
    top_z, bot_z = 8.7, zw + 1.0
    for k, w in enumerate(S.sw):
        L = top_z - bot_z
        w.location.z = (top_z + bot_z) / 2
        w.scale.z = L / 5.7
        K.hide(w, k == 3 and u > 0)
    if u > 0:
        x = -1.8 + 0.6 * 3
        L = (top_z - bot_z) / 2 * (1 - 0.25 * u)
        S.cut[0].location = (x, 0, top_z - L / 2); S.cut[0].scale.z = L
        S.cut[1].location = (x + 0.2 * u, 0, bot_z + L / 2 * 0.6); S.cut[1].scale.z = L * 0.6
        S.cut[1].rotation_euler = (0, 0.5 * u, 0)
        for o in S.cut:
            K.hide(o, False)


# ============================ shots ============================
def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b0(S):
        bridge(S)

    def a0(S, u, lt, t):          # hook: down along the great cable, from the tower top toward the sea
        K.cam_path(u, P((HALF - 4, -CY, TOWER - 2), 12, -100, 18, 26), P((HALF - 22, -CY, cable_z(HALF - 22)), 20, -120, 10, 26))
    add(0.0, b0, a0, "hook", SEA)

    def a1(S, u, lt, t):          # the whole bridge, the classic oblique view
        K.cam_path(u, P((0, 0, 10), 175, -74, 12, 28), P((0, 0, 10), 160, -68, 10, 28))
    add(T.l0(1), b0, a1, "bridge", SEA)

    def b2(S):
        bridge(S)
        for o in S.cables:
            o.data.materials[0] = K.mat("yellow")

    def a2(S, u, lt, t):
        K.cam_path(u, P((HALF * 0.55, 0, 12), 60, -30, 6, 28), P((HALF * 0.45, 0, 12), 52, -20, 4, 28))
        flash = T.w(2, 4) <= t < T.w(2, 4) + 0.5 and int((t - T.w(2, 4)) * 8) % 2 == 0
        for o in S.cables:
            o.data.materials[0] = K.mat("red" if flash else "yellow")
    add(T.l0(2), b2, a2, "cables", SEA)

    def b3(S):
        cable_close(S)

    def a3(S, u, lt, t):
        K.cam_path(u, P((0.0, 1.0, 1.3), 10.0, -20, 8, 26), P((0.2, 1.0, 1.3), 9.0, -8, 6, 26))
        S.man.pose(t, look=(0.6, 0.6), arms=(0.25, 1.4 if t > T.w(3, 3) else 0.3), brow=0.6)
    add(T.l0(3), b3, a3, "thick", SEA)

    def b4(S):
        coil_crane(S)

    def a4(S, u, lt, t):
        K.cam_path(u, P((-2, 3, 20), 92, -25, 10, 28), P((-2, 3, 20), 84, -15, 8, 28))
        g = K.ease(K.seg(t, T.w(4, 6), T.w(4, 7) + 0.5))           # the crane tips over under the load
        S.crane.rotation_euler = (0, 0.32 * g + 0.03 * math.sin(t * 20) * (g > 0) * (1 - g), 0)
        hz = 40.0 - 34.6 * K.ease(K.seg(t, T.l0(4), T.w(4, 4)))       # the hook comes down onto the coil
        S.hook.location = (20, 4, (40.4 + hz) / 2)
        S.hook.scale.z = max(0.05, 40.4 - hz)
        S.hookb.location = (20, 4, hz)
    add(T.l0(4), b4, a4, "crane", SEA)

    def b5(S):
        bridge(S, cables=False, hangers=False)
        catwalk(S)

    def trips(t):
        """(s, back, trips_done) for the wheel through lines 5-8."""
        t_a, t_b = T.w(6, 0), T.l1(6)                    # first trip south -> north
        t_c, t_d = T.l0(7), T.l1(7)                      # back again
        if t < t_a:
            return 0.0, False, 0
        if t < t_b:
            return K.ease(K.seg(t, t_a, t_b)), False, 0
        if t < t_c:
            return 1.0, False, 1
        if t < t_d:
            return 1 - K.ease(K.seg(t, t_c, t_d)), True, 1
        # line 8: many fast trips
        per = 0.55
        k = int((t - T.l0(8)) / per)
        f = ((t - T.l0(8)) % per) / per
        return (f if k % 2 == 0 else 1 - f), k % 2 == 1, 2 + k

    def a5(S, u, lt, t):
        s, back, n = trips(t)
        spin(S, s, back, n)
        x, z = along(s)
        if t < T.l0(6):
            K.cam_path(K.seg(t, T.l0(5), T.l0(6)), P((-HALF - 10, -CY, 14), 80, -40, 14, 28), P((-HALF, -CY, 16), 60, -30, 10, 28))
        elif t < T.l0(8):
            K.cam_orbit((x, -CY, z + 1.0), 30, -15 + 10 * math.sin(t * 0.4), 8, 28)
        else:
            K.cam_path(K.seg(t, T.l0(8), T.l1(8)), P((0, 0, 10), 175, -76, 14, 28), P((0, 0, 10), 165, -70, 12, 28))
    add(T.l0(5), b5, a5, "spin", SEA)

    def b9(S):
        section(S, n=10)

    def a9(S, u, lt, t):
        K.cam_path(u, P((0, 0, 0), 26, -22, 16, 28), P((0, 0, 0), 22, -10, 10, 28))
        g = K.seg(t, T.w(9, 0), T.w(9, 6))
        for w, rg in zip(S.wires, S.ring):
            K.hide(w, rg > g * (S.n + 0.5))
        press(S, 0)
    add(T.l0(9), b9, a9, "wires", STUDIO)

    def b10(S):
        earth(S)

    def a10(S, u, lt, t):
        K.cam_path(u, P((0, 0, 0), 34, -20, 18, 28), P((0, 0, 0), 30, 20, 12, 28))
        S.globe.rotation_euler = (0, 0, t * 0.3)
        for k, o in enumerate(S.loops):
            K.hide(o, t < T.w(10, 9) + 0.3 * k)
    add(T.l0(10), b10, a10, "earth", SPACE)

    def b11(S):
        strands(S)

    def a11(S, u, lt, t):
        if t < T.l0(12):
            K.cam_path(K.seg(t, T.l0(11), T.l0(12)), P((0, 0, 6), 13, -15, 6, 28), P((0, 0, 6), 11, -5, 4, 28))
        else:
            K.cam_path(K.seg(t, T.l0(12), T.l1(12)), P((0, 0, 5.5), 18, -20, 6, 28), P((0, 0, 5.5), 16, 10, 6, 28))
        tc = T.w(12, 7)
        snap(S, K.seg(t, tc, tc + 0.25), 0.25 * K.bounce(K.seg(t, tc, tc + 0.8)) if t > tc else 0.0)
    add(T.l0(11), b11, a11, "strands", STUDIO)

    def b13(S):
        section(S, n=10)

    def a13(S, u, lt, t):
        K.cam_path(u, P((0, 0, 0), 30, -28, 14, 28), P((0, 0, 0), 27, -14, 10, 28))
        g = K.ease(K.seg(t, T.w(13, 3), T.w(13, 7)))
        press(S, g)
        for sd, j in zip((-1, 1), S.jaws):
            j.location.x = sd * (9.0 - 3.6 * g + 3.6 * K.ease(K.seg(t, T.w(13, 8), T.w(13, 9))))
        K.hide(S.sheath, t < T.w(13, 9))
        S.sheath.scale.z = max(0.02, K.ease(K.seg(t, T.w(13, 9), T.w(13, 9) + 0.6)))
    add(T.l0(13), b13, a13, "press", STUDIO)

    # 14 tomorrow: three wise men in a row, hats on, nobody sees his own
    def b14(S):
        K.box("floor", (0, 0, -0.5), (80, 80, 1), "stone")
        S.sages = []
        for k, x in enumerate((-2.6, 0.0, 2.6)):
            bn = K.Bean("sage%d" % k, (x, 0, 0), body=("teal", "purple", "orange")[k], h=1.1, beard=True, rot=math.pi * 0.85)
            K.cyl("hat%d" % k, (0, 0, 0.5 * 1.1), 0.36, 0.55, "grey", parent=bn.head)
            S.sages.append(bn)
        S.anchors["row"] = (0, 0, 3.4)
    def a14(S, u, lt, t):
        K.cam_path(u, P((0, 0, 1.6), 12, -40, 10, 28), P((0, 0, 1.6), 10.5, -25, 8, 28))
        for k, bn in enumerate(S.sages):
            bn.pose(t, look=(0.4, 0), brow=-0.3 if k == 2 else 0.2)
    add(T.w(14, 3), b14, a14, "teaser", STUDIO)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y, W_, G, R = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90)
    add(type="text", t0=0.0, t1=T.w(0, 5), text="حبل يحمل جسرا؟", x=0.5, y=0.12, size=120, fill=Y)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="جسر البوابة الذهبية", x=0.5, y=0.13, size=95, bg=Y)
    add(type="card", t0=T.w(1, 6), t1=T.l1(1) + 0.1, text="سان فرانسيسكو", x=0.5, y=0.22, size=90, bg=W_)
    add(type="card", t0=T.w(2, 4), t1=T.l1(2) + 0.1, text="حبلان", anchor="tw", dy=-60, size=105, bg=Y)
    add(type="ruler", t0=T.w(3, 3), t1=T.l1(3) + 0.1, top="ctop", bot="cbot", text="1 م", ticks=4, size=120, tdx=-100)
    add(type="card", t0=T.w(3, 3), t1=T.l1(3) + 0.1, text="قرابة متر", x=0.5, y=0.14, size=105, bg=Y)
    add(type="card", t0=T.w(4, 1), t1=T.w(4, 4), text="على الأرض", anchor="coil", dy=-60, size=95, bg=W_)
    add(type="emoji", t0=T.w(4, 7), t1=T.l1(4) + 0.1, code="274c", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(5, 0), t1=T.l1(5) + 0.1, text="في الهواء", x=0.5, y=0.14, size=110, bg=Y)
    add(type="card", t0=T.w(6, 1), t1=T.w(6, 6), text="العجلة الدوارة", anchor="wheel", dy=-170, size=90, bg=Y)
    add(type="card", t0=T.w(6, 9), t1=T.l1(6) + 0.1, text="السلك الرفيع", anchor="wheel", dy=-170, size=90, bg=W_)
    add(type="emoji", t0=T.w(7, 0), t1=T.l1(7) + 0.1, code="1f501", x=0.5, y=0.14, size=140)
    add(type="emoji", t0=T.w(8, 3), t1=T.l1(8) + 0.1, code="23f3", x=0.3, y=0.14, size=140)
    add(type="card", t0=T.w(8, 4), t1=T.l1(8) + 0.1, text="ستة أشهر", x=0.62, y=0.14, size=110, bg=Y)
    add(type="card", t0=T.w(9, 5), t1=T.l1(9) + 0.1, text="عشرات الآلاف", anchor="top", dy=-40, size=105, bg=Y)
    add(type="emoji", t0=T.w(10, 7), t1=T.l1(10) + 0.1, code="1f30d", x=0.2, y=0.13, size=130)
    add(type="card", t0=T.w(10, 9), t1=T.l1(10) + 0.1, text="3 مرات", x=0.55, y=0.13, size=120, bg=Y)
    add(type="card", t0=T.w(11, 0), t1=T.l1(11) + 0.1, text="لماذا الأسلاك الرفيعة؟", x=0.5, y=0.14, size=85, bg=W_)
    add(type="emoji", t0=T.w(11, 2), t1=T.l1(11) + 0.1, code="1f914", x=0.5, y=0.25, size=130)
    add(type="card", t0=T.w(12, 2), t1=T.w(12, 6), text="سهل الحمل والمد", x=0.5, y=0.14, size=95, bg=Y)
    add(type="emoji", t0=T.w(12, 7), t1=T.w(12, 9), code="2702_fe0f", anchor="mid", dy=-20, size=130)
    add(type="emoji", t0=T.w(12, 9), t1=T.l1(12) + 0.1, code="2705", x=0.5, y=0.14, size=140)
    add(type="card", t0=T.w(13, 4), t1=T.w(13, 8), text="المكابس", anchor="top", dy=-60, size=100, bg=W_)
    add(type="card", t0=T.w(13, 9), t1=T.l1(13) + 0.1, text="غلفوها", anchor="top", dy=-60, size=100, bg=Y)
    add(type="card", t0=T.l0(14), t1=T.w(14, 3), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y)
    add(type="emoji", t0=T.l0(14) + 0.1, t1=T.w(14, 3), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(14, 3), t1=T.l1(14) + 0.6, text="لغز الغد", x=0.5, y=0.14, size=110, bg=W_)
    add(type="emoji", t0=T.w(14, 8), t1=T.l1(14) + 0.6, code="2753", anchor="row", dy=-40, size=130)
    return O


def sfx(T):
    S = [("whoosh", 0.1), ("air", 0.3, -10), ("ding", T.w(1, 1)), ("ding", T.w(2, 4)), ("tick", T.w(3, 3)),
         ("thud", T.w(4, 7), -2), ("boing", T.w(4, 7) + 0.3), ("whoosh", T.w(5, 0), -4), ("ding", T.w(6, 1))]
    S += [("whoosh", T.w(6, 1) + 0.6 * k, -10) for k in range(5)]
    S += [("whoosh", T.l0(7), -6), ("tick", T.w(8, 3)), ("tick", T.w(8, 4)), ("pop", T.w(9, 1)), ("pop", T.w(9, 3)),
          ("ding", T.w(9, 5)), ("ding", T.w(10, 9)), ("ding", T.w(10, 9) + 0.3), ("ding", T.w(10, 9) + 0.6),
          ("boing", T.w(11, 2)), ("clang", T.w(12, 7)), ("thud", T.w(12, 7) + 0.3, -6), ("ding", T.w(12, 9)),
          ("pump", T.w(13, 3), -6), ("thud", T.w(13, 7), -4), ("whoosh", T.w(13, 9), -4), ("ding", T.l0(14))]
    return S


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled under the impossible crane; a stop before 'why thin wires?'; lifted at the round-the-Earth fact."""
    return [("muffle", T.l0(4), T.l1(4)), ("cut", T.l1(10), T.l0(11)), ("lift", T.l0(10), T.l1(10)),
            ("lift", T.l0(13), T.l1(13))]
