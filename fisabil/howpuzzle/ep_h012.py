"""FS-H012 «لماذا لا يسقط المصعد إذا انقطع حبله» — Otis's safety brake (1850s).

Facts (Otis company history; Encyclopaedia Britannica "Elisha Graves Otis"; ASME landmark): hoisting platforms of the
time fell when the rope broke, so people feared them; Elisha Otis showed his "safety hoist" in New York in the 1850s
(Crystal Palace exhibition, 1854): he rode the raised platform above the crowd and had the rope cut; the platform
dropped a few centimetres and held. The rope held a wagon (leaf) spring bent at the top of the platform; the guide
rails on both sides carry ratchet teeth; when the rope breaks the spring snaps flat and pushes two iron pawls out into
the teeth, and the car stops. This brake made tall buildings practical; today's elevators keep the same idea (safety
gear on the guide rails).

The shaft is drawn as a cut-away: rails along z at x = +-RX, the open platform (a floor, four posts, a top beam with
the spring) inside, the rope going up from the middle of the spring.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["انقطع", "يخافون", "فجأه", "ويسقط", "إليشا", "أوتيس", "الجمهور", "رؤوسهم", "بقطع", "توقفت", "السر",
             "النابض", "فينحني", "أسنان", "المنشار", "انفرد", "ذراعين", "فعلقتا", "مكانه", "المكبح", "العالية",
             "نفسها", "خراف"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
HALL = {"bg": "grad:ffd9a0:f59a6a", "clouds": False, "vignette": 0.25}
OLD = {"bg": "grad:d9c7a0:9c7a5a", "clouds": False, "vignette": 0.35}
FACT = {"bg": "grad:2a2440:6a4a7a", "clouds": False, "vignette": 0.25}
DAY = {"bg": "grad:9fd8ff:ffe6b8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}

RX = 2.2                  # rail centre |x|
RH = 15.0                 # rail height
TP, TD = 0.5, 0.2         # tooth pitch / depth
TOPZ = 3.6                # spring seat above the platform floor
HIGH, CAUGHT = 8.0, 7.4   # raised platform height / where the pawls catch (pawl at a tooth top: 7.4 + 3.6 = 11.0)
G = 14.0                  # drawn fall acceleration


def rail_profile(sign, teeth):
    xo, xi = -RX - 0.22, -RX + 0.18       # left rail: outer / inner face
    pts = [(xo, 0.0), (xi, 0.0)]
    if teeth:
        k = 0
        while TP * (k + 1) <= RH:
            pts += [(xi + TD, TP * (k + 1)), (xi, TP * (k + 1))]
            k += 1
    pts += [(xi, RH), (xo, RH)]
    if sign > 0:
        pts = [(-x, z) for x, z in reversed(pts)]
    return pts


def fall(s, z0, z1):
    return max(z1, z0 - 0.5 * G * max(0.0, s) ** 2)


def world(S, crowd=True):
    K.box("floor", (0, 0, -0.3), (40, 40, 0.6), "wood_d")
    K.box("backw", (0, 2.2, 8), (14, 0.3, 16), "brick")
    S.rails_t = [K.poly_prism("railt%d" % (s > 0), rail_profile(s, True), 0.5, "grey", loc=(0, 0.4, 0)) for s in (-1, 1)]
    S.rails_p = [K.poly_prism("railp%d" % (s > 0), rail_profile(s, False), 0.5, "grey", loc=(0, 0.4, 0)) for s in (-1, 1)]
    K.cyl("pulley", (0, 0.4, RH + 0.4), 0.6, 0.3, "dark", rot=(math.pi / 2, 0, 0))
    K.box("beam_top", (0, 0.4, RH + 0.05), (5.4, 0.5, 0.3), "wood_d")
    # the platform: floor, four posts, top beam, spring and pawls
    S.cab = K.empty("cab", (0, 0, HIGH))
    K.box("deck", (0, 0, 0), (3.6, 2.6, 0.24), "wood", parent=S.cab)
    for sx in (-1.6, 1.6):
        for sy in (-1.1, 1.1):
            K.box("post%d%d" % (sx > 0, sy > 0), (sx, sy, 1.75), (0.16, 0.16, 3.5), "wood_d", parent=S.cab)
    K.box("tbeam", (0, 0.4, TOPZ - 0.08), (3.4, 0.4, 0.16), "wood_d", parent=S.cab)
    S.spring = K.empty("spring", (0, 0.4, TOPZ), parent=S.cab)
    band = [(x / 10.0 * 1.5, 0.8 * (1 - (x / 10.0) ** 2)) for x in range(-10, 11)]
    pts = [(x, z) for x, z in band] + [(x, z + 0.14) for x, z in reversed(band)]
    K.poly_prism("leaf", pts, 0.3, "orange", parent=S.spring)
    S.pawls = []
    for s in (-1, 1):
        h = K.empty("pawlh%d" % (s > 0), (s * 1.5, 0.4, TOPZ + 0.07), parent=S.cab)
        K.box("pawl%d" % (s > 0), (s * 0.16, 0, 0), (0.42, 0.26, 0.14), "dark", parent=h)
        S.pawls.append((s, h))
    S.ropeh = K.empty("ropeh", (0, 0.4, 0))
    S.rope_lo = K.cyl("rope_lo", (0, 0, 0.5), 0.07, 1.0, "rock", parent=S.ropeh, verts=10)
    S.rope_hi = K.cyl("rope_hi", (0, 0.4, 0.5), 0.07, 1.0, "rock", verts=10)
    S.otis = K.Bean("otis", (0.6, -0.5, 0.12), body="navy", h=1.1, hat="tophat", beard=True, parent=S.cab)
    S.rider = K.Bean("rider", (-0.4, -0.4, 0.12), body="green", h=1.0, hat="cap", parent=S.cab)
    S.crowd = []
    if crowd:
        cols = ["red", "green", "purple", "teal", "orange", "blue", "pink"]
        for k in range(7):
            x = -4.2 + 1.4 * k
            S.crowd.append(K.Bean("c%d" % k, (x, -4.4 - 0.6 * (k % 2), 0), body=cols[k], h=0.9 + 0.08 * (k % 3),
                                  hat=["bonnet", "tophat", None, "cap", "bonnet", None, "tophat"][k]))
    S.anchors.update(spring=S.spring, cab=S.cab, otis=S.otis.head, railL=(-RX + 0.1, 0.0, 6.0),
                     crowd=(0, -4.6, 2.4), top=(0, 0.4, RH + 1.4))


def cab_state(T, t):
    """(platform height, rope cut height or None, spring flat 0..1, brake fitted)."""
    if t < T.l0(1):                                    # hook: the rope snaps, the car starts to drop
        ts = T.w(0, 3)
        return fall(t - ts, HIGH, 0.12), (HIGH + TOPZ + 1.0 if t >= ts else None), 0.0, False
    if t < T.l0(2):
        return HIGH, None, 0.0, False
    if t < T.l0(3):                                    # the old fear: snap and fall to the bottom
        ts = T.w(2, 2)
        return fall(t - ts, HIGH, 0.12), (HIGH + TOPZ + 1.0 if t >= ts else None), 0.0, False
    if t < T.l0(4):
        return 0.12, None, 0.0, True
    if t < T.l0(6) - 0.1:                              # Otis rides up above the crowd
        u = K.ease(K.seg(t, T.w(4, 2), T.w(4, 7)))
        return 0.12 + (HIGH - 0.12) * u, None, 0.0, True
    if t < T.l0(8):                                    # the cut: a short drop, then the pawls hold
        tc = T.l0(6) - 0.1
        return fall(t - tc, HIGH, CAUGHT), HIGH + TOPZ + 1.0, K.seg(t, tc, tc + 0.12), True
    if t < T.w(10, 3):                                 # the secret: rope tight, spring bent
        return HIGH, None, 0.0, True
    tc = T.w(10, 3)
    return fall(t - tc - 0.5, HIGH, CAUGHT), HIGH + TOPZ + 1.0, K.seg(t, T.w(10, 4), T.w(10, 4) + 0.25), True


def apply(S, T, t):
    z, cut, flat, brake = cab_state(T, t)
    S.cab.location = (0, 0, z)
    for o in S.rails_t:
        K.hide(o, not brake)
    for o in S.rails_p:
        K.hide(o, brake)
    K.hide(S.spring, not brake)
    S.spring.scale = (1, 1, max(0.08, 1.0 - 0.92 * flat))
    for s, h in S.pawls:
        K.hide(h, not brake)
        h.location = (s * (1.5 + 0.42 * flat), 0.4, TOPZ + 0.07)
    top = z + TOPZ + 0.94 * (1.0 - 0.92 * flat) + 0.1
    if cut is None:
        S.ropeh.location = (0, 0.4, top)
        S.rope_lo.scale = (1, 1, max(0.02, RH - top))
        K.hide(S.rope_hi)
    else:
        S.ropeh.location = (0, 0.4, top)
        S.rope_lo.scale = (1, 1, max(0.02, min(0.7, cut - top)))
        S.rope_hi.location = (0, 0.4, cut + 0.3)
        S.rope_hi.scale = (1, 1, max(0.02, RH - cut - 0.3))
        K.hide(S.rope_hi, False)
    K.hide(S.otis.root, t < T.l0(3))
    K.hide(S.rider.root, t >= T.l0(3))
    S.rider.pose(t, brow=0.9 if t > T.w(0, 2) else -0.4, mouth=0.8 if t > T.w(0, 2) else 0.2, look=(0, 0.6))
    S.otis.pose(t, arms=(1.3, 0.25) if T.l0(5) <= t < T.l0(7) else (0.25, 0.25), talk=0.5 if T.l0(5) <= t < T.l1(5) else 0.0,
                mouth=0.3, brow=0.4 if t >= T.l0(6) else 0.0)
    for k, b in enumerate(S.crowd):
        scared = (T.w(2, 2) <= t < T.l0(3)) or (T.l0(6) - 0.1 <= t < T.w(6, 3))
        b.pose(t + 0.3 * k, look=(0, 0.6), brow=-0.8 if t < T.l0(3) else (0.9 if scared else 0.3),
               mouth=0.8 if scared else 0.2, arms=(1.4, 1.4) if (t >= T.w(6, 3) and t < T.l0(8)) else (0.25, 0.25),
               hop=0.25 if (t >= T.w(6, 3) and t < T.l0(8)) else 0.0)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b(S):
        world(S)

    def a0(S, u, lt, t):
        K.cam_path(u, P((0, 0, HIGH + 3.0), 9, -14, 6, 28), P((0, 0, HIGH + 1.5), 13, -6, 4, 28))
        apply(S, T, t)
    add(0.0, b, a0, "hook", OLD)

    def a1(S, u, lt, t):
        K.cam_path(u, P((0, -2.0, 5.5), 24, -22, 6, 28), P((0, -2.0, 5.5), 22, -10, 4, 28))
        apply(S, T, t)
    add(T.l0(1), b, a1, "fear", OLD)

    def a3(S, u, lt, t):
        if t < T.l0(5):
            K.cam_path(K.seg(t, T.l0(3), T.l0(5)), P((0.4, -0.5, 1.6), 8, -20, 6, 28), P((0, -2.0, 5.5), 24, -12, 4, 28))
        else:
            K.cam_path(K.seg(t, T.l0(5), T.l0(7)), P((0, -2.0, 6.8), 22, -12, 2, 28), P((0, -2.0, 6.4), 20, 6, 2, 28))
        apply(S, T, t)
    add(T.l0(3), b, a3, "otis", HALL)

    def a7(S, u, lt, t):
        z = cab_state(T, t)[0]
        if t < T.l0(10):
            K.cam_path(K.seg(t, T.l0(7), T.l0(10)), P((0, 0, z + 3.4), 12, -18, 6, 28), P((0, 0, z + 3.6), 10.5, -6, 4, 28))
        else:
            K.cam_path(K.seg(t, T.l0(10), T.l1(12)), P((0, 0, HIGH + 3.6), 10.5, -6, 4, 28), P((0, 0, HIGH + 3.2), 11, 8, 4, 28))
        apply(S, T, t)
    add(T.l0(7), lambda S: world(S, crowd=False), a7, "secret", FACT)

    # 13 tall buildings became possible
    def b13(S):
        K.box("ground", (0, 0, -0.3), (80, 80, 0.6), "asphalt")
        S.blds = []
        cols = ["glassb", "concrete", "blue", "conc_d", "glassb", "purple", "concrete", "teal", "glassb"]
        for k in range(9):
            x = -8 + 2.0 * k
            y = 2.0 * ((k * 7) % 3)
            h = K.empty("bh%d" % k, (x, y, 0))
            K.box("bld%d" % k, (0, 0, 0.5), (1.7, 1.7, 1.0), cols[k], parent=h)
            S.blds.append((h, 6 + 3 * ((k * 5) % 4) + (6 if k == 4 else 0)))
        S.anchors.update(city=(0, 0, 22))
    def a13(S, u, lt, t):
        K.cam_path(u, P((0, 2, 8), 34, -14, 12, 28), P((0, 2, 9), 31, 4, 10, 28))
        for k, (h, hh) in enumerate(S.blds):
            g = K.ease_out(K.seg(t, T.w(13, 4) + 0.08 * k, T.w(13, 4) + 0.08 * k + 0.7))
            h.scale = (1, 1, max(0.02, hh * g))
    add(T.l0(13), b13, a13, "city", DAY)

    # 14 today's lifts: a closed car on the same rails, the same brake on top
    def b14(S):
        world(S, crowd=False)
        K.box("car", (0, 0, 1.75), (3.2, 2.2, 3.3), "metal", parent=S.cab, bevel=0.1)
        K.box("cdoor", (0, -1.12, 1.6), (1.4, 0.04, 2.8), "glassb", parent=S.cab)
    def a14(S, u, lt, t):
        K.cam_path(u, P((0, 0, CAUGHT + 3.4), 14, -24, 16, 28), P((0, 0, CAUGHT + 3.4), 12, -10, 14, 28))
        apply(S, T, t)
    add(T.l0(14), b14, a14, "today", FACT)

    # 15 tomorrow: a shepherd and his sheep
    def b15(S):
        K.box("ground", (0, 0, -0.3), (60, 60, 0.6), "grass")
        S.sh = K.Bean("shep", (-2.2, -0.4, 0), body="brown" if "brown" in K.PAL else "wood", h=1.1, hat="keffiyeh",
                      beard=True)
        S.sheep = [PR.Quad("sp%d" % k, "sheep", loc=(0.2 + 1.3 * (k % 3), -1.0 + 1.4 * (k // 3), 0), rot=0.3 * k, s=0.8)
                   for k in range(6)]
        S.anchors.update(flock=(1.4, 0, 2.6))
    def a15(S, u, lt, t):
        K.cam_path(u, P((-0.4, 0, 1.0), 14, -18, 18, 28), P((-0.4, 0, 1.0), 12.5, -4, 14, 28))
        S.sh.pose(t, look=(0.5, 0), talk=0.0)
        for k, q in enumerate(S.sheep):
            q.walk(t + 0.4 * k, speed=0.0)
    add(T.w(15, 4), b15, a15, "teaser", DAY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 3), text="إذا انقطع الحبل؟", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="emoji", t0=T.w(0, 3), t1=T.l1(0) + 0.1, code="2702_fe0f", anchor="top", dy=60, size=130)
    add(type="emoji", t0=T.w(0, 3) + 0.2, t1=T.l1(0) + 0.1, code="1f631", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(1, 0), t1=T.l1(1) + 0.1, text="قديما", x=0.5, y=0.13, size=110, bg=W_)
    add(type="emoji", t0=T.w(1, 3), t1=T.l1(1) + 0.1, code="1f631", anchor="crowd", dy=-120, size=120)
    add(type="emoji", t0=T.w(2, 6), t1=T.l1(2) + 0.1, code="1f4a5", anchor="cab", dy=-30, size=170)
    add(type="card", t0=T.w(3, 3), t1=T.w(3, 7), text="القرن التاسع عشر", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(3, 7), t1=T.l1(3) + 0.1, text="إليشا أوتيس", anchor="otis", dy=-110, size=100, bg=Y_)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="الجمهور", anchor="crowd", dy=-140, size=95, bg=W_)
    add(type="emoji", t0=T.w(5, 2), t1=T.l1(5) + 0.2, code="2702_fe0f", anchor="top", dy=80, size=130)
    add(type="emoji", t0=T.w(6, 3), t1=T.l1(6) + 0.1, code="2705", anchor="cab", dx=180, dy=-60, size=130)
    add(type="card", t0=T.l0(7), t1=T.l1(7) + 0.1, text="ما السر؟", x=0.5, y=0.13, size=120, bg=Y_)
    add(type="emoji", t0=T.l0(7) + 0.2, t1=T.l1(7) + 0.1, code="1f9d0", x=0.8, y=0.13, size=120)
    add(type="card", t0=T.w(8, 5), t1=T.l1(8) + 0.1, text="النابض", anchor="spring", dy=-130, size=95, bg=Y_)
    add(type="card", t0=T.w(9, 5), t1=T.l1(9) + 0.1, text="أسنان المنشار", anchor="railL", dx=180, size=95, bg=W_)
    add(type="emoji", t0=T.w(10, 1), t1=T.w(10, 4), code="2702_fe0f", x=0.5, y=0.14, size=130)
    add(type="card", t0=T.w(10, 4), t1=T.l1(10) + 0.1, text="انفرد", anchor="spring", dy=-110, size=100, bg=R)
    add(type="card", t0=T.w(11, 1), t1=T.l1(11) + 0.1, text="ذراعين", x=0.5, y=0.13, size=105, bg=W_)
    add(type="emoji", t0=T.w(12, 1), t1=T.l1(12) + 0.1, code="1f6d1", x=0.5, y=0.13, size=140)
    add(type="emoji", t0=T.w(13, 4), t1=T.l1(13) + 0.1, code="1f3d9_fe0f", x=0.5, y=0.13, size=150)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.1, text="الفكرة نفسها", x=0.5, y=0.13, size=105, bg=Y_)
    add(type="card", t0=T.l0(15), t1=T.w(15, 4), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y_)
    add(type="emoji", t0=T.l0(15) + 0.1, t1=T.w(15, 4), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(15, 4), t1=T.l1(15) + 0.6, text="لغز الغد", x=0.5, y=0.14, size=110, bg=W_)
    add(type="emoji", t0=T.w(15, 7), t1=T.l1(15) + 0.6, code="1f411", anchor="flock", dy=-60, size=120)
    return O


def sfx(T):
    return [("whoosh", 0.1), ("clang", T.w(0, 3), -4), ("riser", T.w(0, 3) + 0.1, -10), ("groan", T.w(1, 3), -6),
            ("clang", T.w(2, 2), -4), ("boom", T.w(2, 6), -2), ("ding", T.w(3, 7)), ("pump", T.w(4, 2), -8),
            ("countdown", T.l0(5), -8), ("clang", T.l0(6) - 0.1, -2), ("thud", T.l0(6) + 0.3), ("laugh", T.w(6, 3), -10),
            ("sting", T.l0(7)), ("boing", T.w(8, 4)), ("tick", T.w(9, 5)), ("clang", T.w(10, 3), -4),
            ("boing", T.w(10, 4)), ("clang", T.w(11, 1)), ("thud", T.w(11, 1) + 0.25), ("ding", T.w(12, 1)),
            ("whoosh", T.w(13, 4), -6), ("ding", T.w(14, 4)), ("ding", T.l0(15))]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: a dead stop at the rope cut, the 'and it stopped' lift; muffled under the old fear."""
    return [("muffle", T.l0(1), T.l1(2)), ("cut", T.l0(6) - 0.15, T.w(6, 3)), ("lift", T.w(6, 3), T.l1(6))]
