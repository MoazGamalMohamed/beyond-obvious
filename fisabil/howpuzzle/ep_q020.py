"""FS-Q020 «لغز الأرز ورقعة الشطرنج» — one grain on the first square, doubled on every next square.

Square n holds 2^(n-1) grains: square 11 holds 1024, the first to pass a thousand. Square 32 (end of the fourth
row, the middle of the board) holds 2^31 ≈ 2.1 billion. Square 64 holds 2^63 ≈ 9.2e18 grains; at ~25 mg a grain
that is ~2.3e14 kg, against world rice output of ~5e11 kg a year (FAO, ~520 Mt paddy) → several hundred years.
Piles: drawn as cones whose volume is proportional to the count (same factor everywhere up to square 32).
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["الأرز", "ضاعف", "ألف", "الحادي", "تضاعف", "الألف", "منتصف", "ملياري", "الأخير", "مئات",
             "التضاعف", "بطيئا", "ينفجر", "الأمراض", "والديون", "المنار"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
ROOM = {"bg": "grad:ffe9b0:ffc2a0", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
SKY = {"bg": "grad:7fc8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
NIGHT = {"bg": "grad:0b1640:3a2a70", "clouds": False, "vignette": 0.35}

SQ = 1.0                      # square size (m)
V0 = 1.2e-4                   # pile volume per grain (m^3), the same for every pile
SLOPE = math.tan(math.radians(34))


def sq_xy(n):
    """centre of square n (1..64), row by row from the near-left corner."""
    c, r = (n - 1) % 8, (n - 1) // 8
    return (-3.5 + c) * SQ, (-3.5 + r) * SQ


def board(S, z=0.0):
    K.box("table", (0, 0, z - 0.55), (12.0, 12.0, 0.6), "wood")
    K.box("frame", (0, 0, z - 0.09), (8.5, 8.5, 0.18), "wood_d")
    light = [K.box("sq%d" % n, (*sq_xy(n), z), (SQ, SQ, 0.02), "cream") for n in range(1, 65)
             if ((n - 1) % 8 + (n - 1) // 8) % 2 == 0]
    dark = [K.box("sq%d" % n, (*sq_xy(n), z), (SQ, SQ, 0.02), "clay") for n in range(1, 65)
            if ((n - 1) % 8 + (n - 1) // 8) % 2 == 1]
    K.join(light, "light")
    K.join(dark, "dark")


def grains(S, n, count, z=0.02):
    """count separate grains on square n, spread on a small sunflower spiral."""
    x0, y0 = sq_xy(n)
    out = []
    for k in range(count):
        r = 0.075 * math.sqrt(k + 0.5)
        a = k * 2.39996
        out.append(K.sphere("gr%d_%d" % (n, k), (x0 + r * math.cos(a), y0 + r * math.sin(a), z + 0.04), 0.075,
                            "white", scale=(1.0, 0.45, 0.45), rot=(0, 0, a * 1.7), seg=10, rings=6))
    return out


def pile_dims(count):
    """cone with fixed slope; radius capped at the square, then it only grows up."""
    v = V0 * count
    h = (3 * v * SLOPE ** 2 / math.pi) ** (1 / 3)
    r = h / SLOPE
    if r > 0.46 * SQ:
        r = 0.46 * SQ
        h = 3 * v / (math.pi * r * r)
    return r, h


def pile(S, n, name=None):
    x, y = sq_xy(n)
    o = K.cyl(name or "pile%d" % n, (x, y, 0.5), 1.0, 1.0, "white", verts=28, r2=0.02)
    S.anchors["sq%d" % n] = (x, y, 0.4)
    return o


def set_pile(o, n, count, u=1.0):
    """scale a unit cone (r=1, h=1, base at z=0 after we shift) to the pile of `count` grains, grown by u."""
    r, h = pile_dims(count)
    u = max(u, 0.0)
    if u <= 1e-3:
        K.hide(o, True)
        return
    K.hide(o, False)
    s = u ** (1 / 3)
    o.scale = (r * s, r * s, h * s)
    x, y = sq_xy(n)
    o.location = (x, y, 0.02 + 0.5 * h * s)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- the first squares: 1, 2, 4, 8, 16 grains, one by one ----------------
    def b0(S):
        board(S)
        S.gs = {n: grains(S, n, 2 ** (n - 1)) for n in range(1, 6)}
        S.anchors.update(sq1=(*sq_xy(1), 0.3), sq5=(*sq_xy(5), 0.3), mid=(0, 0, 0.3))

    def a0(S, u, lt, t):
        t1 = T.w(0, 4)                                       # first grain lands on 'the grain'
        tn = [t1] + [T.w(1, 1) + 0.55 * k for k in range(4)]  # squares 2..5 on 'double'
        for i, n in enumerate(range(1, 6)):
            for k, g in enumerate(S.gs[n]):
                tk = tn[i] + 0.012 * k
                v = K.seg(t, tk, tk + 0.25)
                hover = (n == 1 and t < tk)
                K.hide(g, v <= 0.0 and not hover)
                x, y, _ = g.location
                if hover:
                    g.location = (x, y, 0.9 + 0.08 * math.sin(4 * t))
                elif v > 0:
                    g.location = (x, y, 0.06 + 0.84 * (1 - K.ease_out(v)))
        K.cam_path(K.seg(t, 0.0, T.l1(2)), P((-3.5, -3.5, 0.6), 2.0, -60, 22, 28), P((-1.6, -3.1, 0.0), 8.0, -90, 52, 28))
    add(0.0, b0, a0, "first", ROOM)

    def bp(S):
        board(S)
        for n in range(1, 6):
            grains(S, n, 2 ** (n - 1))

    def ap(S, u, lt, t):
        K.cam_orbit((0, 0, 0.0), 15.5, -30 + 60 * u, 58, 28)
    add(T.l0(3), bp, ap, "pause", DARK)

    # ---------------- squares 6..11: piles; 11 passes a thousand ----------------
    def b1(S):
        bp(S)
        S.p = {n: pile(S, n) for n in range(6, 12)}
        S.ring = K.torus("ring11", (*sq_xy(11), 0.06), 0.56, 0.06, "yellow", seg=4, rot=(0, 0, math.pi / 4))
        S.anchors.update(top11=(*sq_xy(11), 1.0))

    def fill_times(T):
        return [T.w(6, 1) + (T.w(7, 4) - T.w(6, 1)) * k / 5.0 for k in range(6)]   # squares 6..11

    def a1(S, u, lt, t):
        ft = fill_times(T)
        for i, n in enumerate(range(6, 12)):
            set_pile(S.p[n], n, 2 ** (n - 1), K.back_out(K.seg(t, ft[i], ft[i] + 0.35)))
        on = t >= T.w(5, 3)
        K.hide(S.ring, not on)
        if on:
            s = 1.0 + 0.08 * math.sin(6 * t)
            S.ring.scale = (s, s, 1.0)
        if t < T.l0(5):
            K.cam_orbit((-0.3, -2.9, 0.0), 12.0, -90 + 6 * K.seg(t, T.l0(4), T.l0(5)), 55, 28)
        else:
            K.cam_path(K.seg(t, T.l0(5), T.l1(7)), P((-0.3, -2.9, 0.2), 11.5, -86, 52, 28),
                       P((-0.3, -2.9, 0.3), 10.5, -76, 42, 28))
    add(T.l0(4), b1, a1, "eleven", ROOM)

    # ---------------- the middle of the board: square 32 becomes a mountain ----------------
    def field(S):
        K.box("ground", (0, 0, -0.5), (1200, 1200, 1.0), "weed")
        K.box("frame", (0, 0, -0.04), (8.5, 8.5, 0.12), "wood_d")
        light = [K.box("sq%d" % n, (*sq_xy(n), 0.03), (SQ, SQ, 0.02), "cream") for n in range(1, 65)
                 if ((n - 1) % 8 + (n - 1) // 8) % 2 == 0]
        dark = [K.box("sq%d" % n, (*sq_xy(n), 0.03), (SQ, SQ, 0.02), "clay") for n in range(1, 65)
                if ((n - 1) % 8 + (n - 1) // 8) % 2 == 1]
        K.join(light, "light")
        K.join(dark, "dark")
        S.mt = K.cyl("mt", (0, 0, 0.5), 1.0, 1.0, "cream", verts=48, r2=0.015)
        for k in range(14):                                   # trees and houses around, for scale
            a = 0.45 * k + 0.2
            rr = 95 + 25 * (k % 3)
            PR.tree("tr%d" % k, (rr * math.cos(a), rr * math.sin(a) - 40, 0), h=9.0, seed=k)
        for k, (x, y) in enumerate(((-60, -80), (-35, -95), (70, -70))):
            K.box("hs%d" % k, (x, y, 3.0), (8, 7, 6), "brick")
            K.poly_prism("rf%d" % k, [(-4.6, 0), (4.6, 0), (0, 3.6)], 7.6, "red", loc=(x, y, 6.0))
        S.kid = K.Bean("kid", (-5.6, 1.0, 0), body="teal", h=1.0, rot=math.pi / 2)
        S.ring = K.torus("ring", (0, 0, 0.1), 0.56, 0.07, "yellow", seg=4, rot=(0, 0, math.pi / 4))
        S.cl = [PR.cloud_puff("cl%d" % k, (90 * math.cos(1.1 * k + 0.4), 90 * math.sin(1.1 * k + 0.4), 75 + 10 * (k % 3)),
                              s=9.0) for k in range(7)]

    def mountain(S, h):
        if h <= 1e-3:
            K.hide(S.mt, True)
            return
        K.hide(S.mt, False)
        r = h / SLOPE
        x, y = sq_xy(32)
        S.mt.scale = (r, r, h)
        S.mt.location = (x, y, 0.04 + 0.5 * h)

    H32 = (3 * V0 * 2 ** 31 * SLOPE ** 2 / math.pi) ** (1 / 3)

    def a2(S, u, lt, t):
        ts, te = T.w(8, 0), T.w(8, 2)                      # the frame runs 12 -> 32
        k = 12 + int(20 * K.seg(t, ts, te) + 1e-6)
        x, y = sq_xy(min(k, 32))
        S.ring.location = (x, y, 0.1)
        K.hide(S.ring, t >= T.w(8, 3) + 0.3)
        g = K.ease(K.seg(t, T.w(8, 3), T.w(8, 6)))
        mountain(S, H32 * g)
        for c in S.cl:
            K.hide(c, True)
        S.kid.pose(t, arms=(0.4 + 0.6 * g, 0.4 + 0.6 * g), brow=0.9 * g, mouth=0.9 * g, look=(0.0, 0.5 * g))
        K.cam_orbit((0.5, -20.0 * g, 1.0 + 0.45 * H32 * g), 14.0 + 4.2 * H32 * g, -35 + 10 * u, 48 - 36 * g, 28)
    add(T.l0(8), field, a2, "middle", SKY)

    # ---------------- the last square: far above the clouds ----------------
    def a3(S, u, lt, t):
        g = K.ease(K.seg(t, T.w(9, 2), T.w(9, 9)))
        h = H32 + (260.0 - H32) * g
        mountain(S, h)
        S.mt.location = (0.0, 0.0, 0.04 + 0.5 * h)
        K.hide(S.ring, True)
        for c in S.cl:
            K.hide(c, False)
        S.kid.pose(t, arms=(1.0, 1.0), brow=1.0, mouth=1.0, look=(0.0, 0.6))
        K.cam_orbit((0.0, 0.0, 0.5 * h), 2.1 * h + 30.0, -25 + 30 * u, 10, 28)
    add(T.l0(9), field, a3, "last", SKY)

    # ---------------- doubling: slow, slow, then it explodes ----------------
    NB = 14

    def b4(S):
        K.box("floor", (0, 0, -0.3), (600, 600, 0.6), "white")
        S.bars = []
        for k in range(NB):
            o = K.box("bar%d" % k, (0, 0, 0), (0.7, 0.7, 1.0), "orange" if k < NB - 4 else "red")
            S.bars.append(o)
        S.anchors.update(tip=((NB - 1 - (NB - 1) / 2) * 0.78, 0, 17.0), low=(-3.5, 0, 1.0))

    def a4(S, u, lt, t):
        t0, t1 = T.w(10, 3), T.w(10, 6) + 0.4
        for k, o in enumerate(S.bars):
            tk = t0 + (t1 - t0) * k / (NB - 1)
            v = K.ease_out(K.seg(t, tk, tk + 0.3))
            h = max(0.08, 17.0 * 2.0 ** (k - (NB - 1))) * v
            K.hide(o, v <= 0)
            o.scale = (1, 1, max(h, 1e-3))
            o.location = ((k - (NB - 1) / 2) * 0.78, 0, 0.5 * h)
        K.cam_orbit((0.0, 0, 9.0), 30.0, -6 + 8 * u, 6, 28)
    add(T.l0(10), b4, a4, "curve", ROOM)

    # ---------------- teaser: a lighthouse throws its beam far ----------------
    def bt(S):
        K.box("sea", (0, 0, -0.5), (400, 400, 1.0), "navy")
        K.rock("isle", (0, 0, -0.5), 4.0, "rock", seed=3)
        for k in range(5):
            K.cyl("lh%d" % k, (0, 0, 1.6 + 1.6 * k), 1.25 - 0.1 * k, 1.6, "red" if k % 2 == 0 else "white",
                  r2=1.15 - 0.1 * k, verts=28)
        K.cyl("gal", (0, 0, 9.7), 1.2, 0.2, "dark", verts=28)
        K.cyl("lamp", (0, 0, 10.4), 0.65, 1.2, "yellow", verts=20)
        K.cyl("cap", (0, 0, 11.3), 0.9, 0.6, "red", verts=20, r2=0.05)
        S.beam = K.empty("beam", (0, 0, 10.4))
        K.cyl("bm", (20.0, 0, 0), 0.5, 40.0, "yellow", rot=(0, math.pi / 2, 0), parent=S.beam, r2=4.0, verts=20)
        S.anchors.update(lamp=(0, 0, 10.4))

    def at(S, u, lt, t):
        S.beam.rotation_euler = (0, 0, 1.6 * t)
        K.cam_orbit((0, 0, 7.0), 42.0, -30 + 12 * u, 14, 28)
    add(T.w(12, 4), bt, at, "teaser", NIGHT)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 4), text="حبة واحدة", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(0, 4), t1=T.l1(0) + 0.1, text="1", anchor="sq1", dy=-120, size=120, bg=W_)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="× 2", x=0.28, y=0.13, size=125, bg=Y_)
    add(type="card", t0=T.w(1, 1) + 1.65, t1=T.l1(1) + 0.1, text="16", anchor="sq5", dy=-120, size=110, bg=W_)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="1000؟", x=0.5, y=0.13, size=125, bg=W_)
    add(type="emoji", t0=T.l0(3), t1=T.l1(3) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="emoji", t0=T.w(4, 5), t1=T.l1(4) + 0.1, code="1f914", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="المربع 11", x=0.5, y=0.13, size=115, bg=G_)
    ft = [T.w(6, 1) + (T.w(7, 4) - T.w(6, 1)) * k / 5.0 for k in range(6)]
    for k, v in enumerate((32, 64, 128, 256, 512)):
        add(type="card", t0=ft[k], t1=ft[k + 1], text=str(v), x=0.5, y=0.13, size=125, bg=W_)
    add(type="card", t0=ft[5], t1=T.l1(7) + 0.1, text="1024", x=0.5, y=0.13, size=135, bg=G_)
    add(type="emoji", t0=ft[5] + 0.2, t1=T.l1(7) + 0.1, code="1f389", anchor="top11", dy=-60, size=120)
    add(type="card", t0=T.w(8, 1), t1=T.w(8, 6), text="المربع 32", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(8, 6), t1=T.l1(8) + 0.1, text="2,147,483,648", x=0.5, y=0.13, size=95, bg=Y_)
    add(type="card", t0=T.w(9, 1), t1=T.w(9, 6), text="المربع 64", x=0.5, y=0.13, size=110, bg=W_)
    add(type="emoji", t0=T.w(9, 7), t1=T.l1(9) + 0.1, code="1f30d", x=0.32, y=0.13, size=130)
    add(type="card", t0=T.w(9, 9), t1=T.l1(9) + 0.1, text="مئات السنين", x=0.62, y=0.13, size=100, bg=Y_)
    add(type="card", t0=T.w(10, 4), t1=T.w(10, 6), text="بطيئا", anchor="low", dy=-120, size=105, bg=W_)
    add(type="emoji", t0=T.w(10, 6), t1=T.l1(10) + 0.1, code="1f4a5", anchor="tip", dy=-40, size=150)
    add(type="emoji", t0=T.w(11, 4), t1=T.l1(11) + 0.1, code="1f9a0", x=0.33, y=0.13, size=140)
    add(type="emoji", t0=T.w(11, 5), t1=T.l1(11) + 0.1, code="1f4b8", x=0.67, y=0.13, size=140)
    add(type="card", t0=T.l0(12), t1=T.w(12, 4), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y_)
    add(type="emoji", t0=T.l0(12) + 0.1, t1=T.w(12, 4), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(12, 4), t1=T.l1(12) + 0.6, text="غدا: ضوء المنار", x=0.5, y=0.14, size=110, bg=W_)
    return O


def sfx(T):
    ft = [T.w(6, 1) + (T.w(7, 4) - T.w(6, 1)) * k / 5.0 for k in range(6)]
    out = [("whoosh", 0.1), ("pop", T.w(0, 4))]
    out += [("pop", T.w(1, 1) + 0.55 * k, -6) for k in range(4)]
    out += [("tick", T.w(2, 3)), ("sting", T.l0(3)), ("stamp", T.l0(4)), ("ding", T.w(5, 3))]
    out += [("pop", f, -8) for f in ft[:5]] + [("ding", ft[5])]
    out += [("riser", T.l0(8), -8), ("boom", T.w(8, 6), -6), ("rumble", T.w(9, 3), -8), ("ding", T.w(9, 9)),
            ("tick", T.w(10, 3), -8), ("boom", T.w(10, 6), -4), ("pop", T.w(11, 4)), ("pop", T.w(11, 5)),
            ("ding", T.l0(12)), ("whoosh", T.w(12, 4), -6)]
    return out


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a dead stop before 'but the answer is square 11'; lift at the explosion."""
    return [("muffle", T.l0(3), T.l1(3)), ("cut", T.l1(4), T.l0(5)), ("lift", T.w(10, 6), T.l1(10))]
