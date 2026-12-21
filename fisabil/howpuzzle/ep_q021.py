"""FS-Q021 «لغز الحبل والحظيرة» — a 40 m rope: which shape fences the most grass?

Same perimeter (40 m): rectangle 15 x 5 = 75 m², 18 x 2 = 36 m² (longer = smaller), square 10 x 10 = 100 m²,
circle r = 40/2π ≈ 6.37 m → area 1600/4π ≈ 127 m², about a quarter more than the square (isoperimetric
inequality: of all closed curves of a given length the circle encloses the most area). Hence drops and bubbles
are round (surface tension minimises surface for a volume), and a cat curls up in the cold (less surface, less
heat lost).

The rope is one closed loop of N points at equal arc length from the same start point, so every shape morphs
into the next; the fenced grass is a fan mesh whose vertices follow the rope.
"""
import math

try:
    import bpy
    from mathutils import Vector
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    bpy = Vector = K = PR = None

HIGHLIGHT = ["حبل", "أربعين", "أكبر", "مستطيلا", "صغرت", "المربع", "مئة", "الدائرة", "الربع", "بأقصر",
             "قطرات", "والفقاعات", "القط", "مكورا", "الغواصة"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
DAY = {"bg": "grad:9ad8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
SOFT = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}
NIGHT = {"bg": "grad:0b2a4a:0a5a7a", "clouds": False, "vignette": 0.3}
SEA = {"bg": "grad:0e7aa0:0b3a6a", "clouds": False, "vignette": 0.35}

N = 80                       # rope points
LEN = 40.0
NPOST = 10
SPOTS = [(-1.6, -1.8), (1.5, -1.2), (-0.4, 0.4), (2.0, 1.6), (-2.2, 1.9), (0.6, 2.9)]


def rect_pts(w, h):
    """N points at equal arc length round a w x h rectangle (long side along y), from the bottom middle, CCW."""
    per = 2 * (w + h)
    out = []
    for k in range(N):
        s = per * k / N
        # walk: bottom middle -> bottom right -> top right -> top left -> bottom left -> bottom middle
        legs = [((0, -h / 2), (w / 2, -h / 2)), ((w / 2, -h / 2), (w / 2, h / 2)), ((w / 2, h / 2), (-w / 2, h / 2)),
                ((-w / 2, h / 2), (-w / 2, -h / 2)), ((-w / 2, -h / 2), (0, -h / 2))]
        for a, b in legs:
            L = math.dist(a, b)
            if s <= L + 1e-9:
                u = s / L if L > 0 else 0
                out.append((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u))
                break
            s -= L
        else:
            out.append((0, -h / 2))
    return out


def circ_pts():
    r = LEN / (2 * math.pi)
    return [(r * math.sin(2 * math.pi * k / N), -r * math.cos(2 * math.pi * k / N)) for k in range(N)]


SHAPES = {"line": rect_pts(0.15, 19.85), "r15": rect_pts(5.0, 15.0), "r18": rect_pts(2.0, 18.0),
          "sq": rect_pts(10.0, 10.0), "circ": circ_pts()}


def mix_pts(a, b, u):
    return [(p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u) for p, q in zip(SHAPES[a], SHAPES[b])]


def place_seg(o, p0, p1):
    p0, p1 = Vector(p0), Vector(p1)
    d = p1 - p0
    o.location = (p0 + p1) / 2
    o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    o.scale = (1, 1, max(d.length, 1e-3))


def pen(S):
    K.box("ground", (0, 0, -0.3), (300, 300, 0.6), "grass")
    for k in range(9):
        a = 0.7 * k + 0.3
        PR.tree("tr%d" % k, (26 * math.cos(a), 26 * math.sin(a) + 8, 0), h=4.0, seed=k)
    me = bpy.data.meshes.new("fill")
    me.from_pydata([(0, 0, 0.02)] + [(0, 0, 0.02)] * N, [], [(0, 1 + k, 1 + (k + 1) % N) for k in range(N)])
    me.validate()
    S.fill = K._obj("fill", me, "lime", (0, 0, 0), (0, 0, 0), None)
    S.segs = [K.cyl("rp%d" % k, (0, 0, 0), 0.07, 1.0, "wood", verts=8) for k in range(N)]
    S.posts = [K.cyl("po%d" % k, (0, 0, 0.45), 0.1, 0.9, "wood_d", verts=10) for k in range(NPOST)]
    S.sheep = [PR.Quad("sh%d" % k, "sheep", loc=(x, y, 0), rot=0.9 * k, s=0.5) for k, (x, y) in enumerate(SPOTS)]
    S.anchors.update(mid=(0, 0, 1.0), top=(0, 10.5, 1.0), right=(6.6, 0, 1.0))


def set_rope(S, pts, t):
    zr = 0.75
    for k in range(N):
        a, b = pts[k], pts[(k + 1) % N]
        place_seg(S.segs[k], (a[0], a[1], zr), (b[0], b[1], zr))
    for k in range(NPOST):
        x, y = pts[k * N // NPOST]
        S.posts[k].location = (x, y, 0.45)
    me = S.fill.data
    for k, (x, y) in enumerate(pts):
        me.vertices[1 + k].co = (x, y, 0.02)
    me.update()
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    hw, hh = (max(xs) - min(xs)) / 2, (max(ys) - min(ys)) / 2
    kx, ky = min(1.0, max(0.0, hw - 0.7) / 2.6), min(1.0, max(0.0, hh - 0.7) / 3.4)
    for k, (q, (x, y)) in enumerate(zip(S.sheep, SPOTS)):
        q.root.location = (x * kx, y * ky, 0)
        q.walk(t + 0.37 * k, speed=0.0, head=0.2)
        K.hide(q.root, hw < 0.5)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b0(S):
        pen(S)
        S.shep = K.Bean("shep", (1.6, -11.0, 0), body="teal", h=1.2, hat="keffiyeh", beard=True, rot=0.3)
        S.anchors.update(shep=(1.6, -11.0, 2.4))

    def a0(S, u, lt, t):
        g = K.ease(K.seg(t, T.w(1, 1), T.l1(1)))
        set_rope(S, mix_pts("line", "r15", g), t)
        S.shep.pose(t, arms=(0.6, 0.3), brow=0.4, mouth=0.3, talk=0.4 if t < T.l1(0) else 0.0)
        K.cam_path(K.seg(t, 0.0, T.l1(2)), P((0.0, -3.0, 0.0), 22.0, -18, 40, 28), P((0.0, 0.0, 0.0), 30.0, -8, 62, 28))
    add(0.0, b0, a0, "rope", DAY)

    def ap(S, u, lt, t):
        set_rope(S, SHAPES["r15"], t)
        S.shep.pose(t, brow=0.6, mouth=0.2)
        K.cam_orbit((0, 0, 0.0), 30.0, -30 + 60 * u, 62, 28)
    add(T.l0(3), b0, ap, "pause", DARK)

    def a1(S, u, lt, t):
        t5a, t5b = T.w(5, 1), T.w(5, 3) + 0.3
        t6a, t6b = T.w(6, 1), T.w(6, 3)
        t9a, t9b = T.l0(8), T.w(8, 4) + 0.4
        if t < t5a:
            pts = SHAPES["r15"]
        elif t < t6a:
            pts = mix_pts("r15", "r18", K.ease(K.seg(t, t5a, t5b)))
        elif t < t9a:
            pts = mix_pts("r18", "sq", K.ease(K.seg(t, t6a, t6b)))
        else:
            pts = mix_pts("sq", "circ", K.ease(K.seg(t, t9a, t9b)))
        set_rope(S, pts, t)
        S.shep.pose(t, arms=(0.3, 0.3), brow=0.3, mouth=0.2)
        K.cam_orbit((0, 0.4, 0.0), 31.0 - 2.0 * u, -10 + 20 * u, 64, 28)
    add(T.l0(4), b0, a1, "shapes", DAY)

    # the circle holds the most: rope tight, camera low round it
    def a2(S, u, lt, t):
        set_rope(S, SHAPES["circ"], t)
        K.hide(S.shep.root, True)
        K.cam_orbit((0, 0, 0.5), 22.0, 30 + 60 * u, 30, 28)
    add(T.l0(10), b0, a2, "circle", DAY)

    # round in nature: drops and bubbles
    def b3(S):
        K.box("leaf", (0, 0, -0.1), (30, 30, 0.2), "weed")
        S.drops = [K.sphere("dr%d" % k, (x, y, r * 0.8), r, "glass", scale=(1, 1, 0.8), seg=24, rings=14)
                   for k, (x, y, r) in enumerate(((-1.2, 0.0, 0.9), (1.0, 0.8, 0.6), (0.4, -1.4, 0.4), (-2.4, 1.6, 0.35)))]
        S.bub = [K.sphere("bb%d" % k, (2.6 * math.cos(1.7 * k), 3.0 + 0.8 * k, 2.0 + 1.1 * k), 0.4 + 0.15 * (k % 3),
                          "glass", seg=20, rings=12) for k in range(5)]
        S.anchors.update(drop=(-1.2, 0.0, 2.2), bub=(1.0, 3.5, 4.5))

    def a3(S, u, lt, t):
        for k, b in enumerate(S.bub):
            K.hide(b, t < T.w(11, 4) + 0.12 * k)
            x, y, z = b.location
            b.location = (x, y, 2.0 + 1.1 * k + 0.6 * math.sin(2 * t + k))
        for k, d in enumerate(S.drops):
            s = 1.0 + 0.05 * math.sin(7 * t + k)
            d.scale = (s, s, 0.8 / s)
        K.cam_orbit((0, 1.2, 1.8), 11.0, -20 + 30 * u, 9, 28)
    add(T.l0(11), b3, a3, "drops", SOFT)

    # a cat curled up in the cold
    def b4(S):
        K.box("floor", (0, 0, -0.2), (40, 40, 0.4), "wood")
        K.cyl("rug", (0, 0, 0.02), 2.6, 0.06, "red", verts=40)
        S.cat = K.empty("cat", (0, 0, 0))
        K.sphere("cb", (0, 0, 0.55), 1.05, "orange", parent=S.cat, scale=(1.0, 1.0, 0.55), seg=28, rings=16)
        K.torus("ctail", (0, 0, 0.32), 1.05, 0.2, "orange", parent=S.cat, seg=28, rseg=10)
        S.head = K.empty("chead", (0.55, -0.75, 0.75), S.cat)
        K.sphere("ch", (0, 0, 0), 0.5, "orange", parent=S.head, scale=(1.0, 0.9, 0.8), seg=20, rings=12)
        for sd in (-1, 1):
            K.cyl("cear%d" % sd, (0.25 * sd, 0.05, 0.42), 0.15, 0.3, "orange", parent=S.head, r2=0.01, verts=10)
            K.box("ceye%d" % sd, (0.2 * sd, -0.42, 0.06), (0.18, 0.04, 0.04), "ink", parent=S.head)
        S.snow = [K.sphere("sn%d" % k, ((k * 1.37) % 7 - 3.5, 3.0 - (k * 0.71) % 2, 0), 0.08, "white", seg=8, rings=5)
                  for k in range(30)]
        S.anchors.update(cat=(0, 0, 1.6))

    def a4(S, u, lt, t):
        S.cat.scale = (1.0, 1.0, 1.0 + 0.04 * math.sin(2.4 * t))
        for k, s in enumerate(S.snow):
            x, y, _ = s.location
            s.location = (x, y, 6.0 - ((t * 1.2 + 0.37 * k) % 6.0))
        K.cam_orbit((0.0, 0.0, 0.6), 7.0, -20 + 20 * u, 30, 28)
    add(T.l0(12), b4, a4, "cat", NIGHT)

    # teaser: a submarine dives
    def bt(S):
        K.box("bed", (0, 0, -32), (300, 300, 1.0), "sand")
        S.sub = PR.submarine("sub", (0, 0, -2.0), s=1.0)

    def at(S, u, lt, t):
        S.sub.location = (2.0 * u, 0, -2.0 - 4.0 * K.ease(u))
        S.sub.rotation_euler = (0, 0.12 * math.sin(math.pi * u), 0)
        K.cam_orbit((2.0 * u, 0, -3.0 - 3.0 * u), 18.0, -25 + 15 * u, 4, 28)
    add(T.w(13, 4), bt, at, "teaser", SEA)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    t5a, t6a, t6b = T.w(5, 1), T.w(6, 1), T.w(6, 3)
    add(type="text", t0=0.0, t1=T.w(0, 3), text="حبل 40 مترا", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(0, 3), t1=T.l1(0) + 0.1, text="40 مترا", anchor="top", dy=-60, size=105, bg=W_)
    add(type="card", t0=T.w(2, 4), t1=T.l1(2) + 0.1, text="أكبر مساحة؟", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="emoji", t0=T.l0(3), t1=T.l1(3) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(4, 3), t1=t5a, text="مستطيلا", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=t5a + 0.6, t1=t6a, text="صغرت مساحته", x=0.5, y=0.13, size=105, bg=R)
    add(type="card", t0=T.w(6, 3), t1=T.l1(7) + 0.1, text="10 × 10 = 100", x=0.5, y=0.13, size=105, bg=G_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(9) + 0.1, text="الدائرة هي الأوسع", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(9, 6), t1=T.l1(9) + 0.1, text="قرابة الربع", x=0.5, y=0.24, size=100, bg=W_)
    add(type="card", t0=T.w(10, 4), t1=T.l1(10) + 0.1, text="بأقصر حدود", x=0.5, y=0.13, size=105, bg=G_)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="قطرات الماء", anchor="drop", dy=-80, size=95, bg=W_)
    add(type="card", t0=T.w(11, 4), t1=T.l1(11) + 0.1, text="الفقاعات", anchor="bub", dy=-60, size=95, bg=B)
    add(type="card", t0=T.w(12, 5), t1=T.l1(12) + 0.1, text="مكورا", anchor="cat", dy=-80, size=105, bg=Y_)
    add(type="card", t0=T.l0(13), t1=T.w(13, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(13, 4), t1=T.l1(13) + 0.6, text="غدا: الغواصة", x=0.5, y=0.14, size=110, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1), ("pop", T.w(0, 3)), ("whoosh", T.w(1, 1), -8), ("tick", T.w(2, 4)), ("sting", T.l0(3)),
            ("stamp", T.l0(4)), ("pop", T.w(4, 3)), ("groan", T.w(5, 3), -10), ("ding", T.w(6, 3)),
            ("whoosh", T.l0(8), -6), ("ding", T.w(8, 2)), ("pop", T.w(9, 6)), ("pop", T.w(10, 4)),
            ("bubble", T.w(11, 4), -8), ("pop", T.w(12, 5)), ("ding", T.l0(13)), ("splash", T.w(13, 4), -8)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a stop before 'but the circle is bigger'; lift on the circle."""
    return [("muffle", T.l0(3), T.l1(3)), ("cut", T.l1(7), T.l0(8)), ("lift", T.w(8, 4), T.l1(9))]
