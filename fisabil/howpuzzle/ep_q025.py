"""FS-Q025 «لغز الجوارب في الظلام» — red and blue socks in the dark: how many to be sure of a matching pair?

Three. With only two colours, the first two socks may differ, but the third must repeat one of them: the pigeonhole
principle (more pigeons than holes means some hole holds two). Same idea: a head has fewer than a million hairs
(typically 100,000-150,000), a city of millions must contain people with exactly the same number of hairs.
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["حمراء", "زرقاء", "مظلم", "متشابهين", "كبير", "ثلاثة", "الأول", "الثاني", "الثالث", "لونان",
             "الحمام", "يتشارك", "مليون", "ملايين", "يتساوى", "العملاق"]

ROOM = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:0c0a18:241c40", "clouds": False, "vignette": 0.55}
SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
CITY = {"bg": "grad:ffb070:6a4fb0", "clouds": False, "vignette": 0.3}


def sock(name, loc, col, rot=0.0, parent=None, s=1.0):
    """a sock lying flat: leg tube along +x, foot turned toward -y; one object + white toe/heel stripes."""
    g = K.empty(name, loc, parent, rot=(0, 0, rot), scale=s)
    parts = [K.cyl(name + "_leg", (0.0, 0, 0.16), 0.17, 0.9, col, rot=(0, math.pi / 2, 0), parent=g, verts=16),
             K.sphere(name + "_heel", (-0.45, 0, 0.16), 0.19, col, parent=g, seg=14, rings=8),
             K.cyl(name + "_foot", (-0.5, -0.32, 0.15), 0.16, 0.6, col, rot=(math.pi / 2, 0, 0), parent=g, verts=16),
             K.sphere(name + "_toe", (-0.5, -0.62, 0.15), 0.16, col, parent=g, seg=14, rings=8)]
    K.join(parts, name + "_body")
    K.torus(name + "_cuff", (0.45, 0, 0.16), 0.17, 0.04, "white", rot=(0, math.pi / 2, 0), parent=g, seg=16, rseg=6)
    return g


def drawer(S, dark=False):
    """a chest of drawers with the top drawer pulled out, full of red and blue socks."""
    K.box("floor", (0, 0, -1.6), (30, 30, 0.2), "wood_d")
    K.box("wall", (0, 3.5, 2.0), (30, 0.3, 12), "purple" if not dark else "navy")
    K.box("chest", (0, 1.3, -0.55), (3.6, 2.4, 2.0), "wood")
    for k in range(2):
        K.box("front%d" % k, (0, 0.08, -0.95 + 0.85 * k * 0 - 0.85 * k), (3.3, 0.06, 0.7), "wood_d")
    walls = [K.box("dr_b", (0, -0.4, 0.42), (3.2, 2.2, 0.1), "wood_d")]
    for sx, sy, w, d in ((-1.55, -0.4, 0.1, 2.2), (1.55, -0.4, 0.1, 2.2), (0, -1.45, 3.2, 0.1), (0, 0.65, 3.2, 0.1)):
        walls.append(K.box("dr_w%d" % len(walls), (sx, sy, 0.68), (w, d, 0.5), "wood_d"))
    K.join(walls, "drawer")
    K.sphere("knob", (0, -1.55, 0.66), 0.09, "gold", seg=10, rings=6)
    S.socks = []
    for k in range(14):
        col = ("red", "blue")[(k * 5 + k // 3) % 2]
        if dark:
            col = "dark"
        x = -1.15 + 0.6 * (k % 5)
        y = -1.0 + 0.55 * (k // 5)
        S.socks.append(sock("sk%d" % k, (x, y, 0.47 + 0.07 * (k % 3)), col, rot=0.7 * k))
    S.anchors.update(drawer=(0, -0.4, 1.6))


def pigeon(name, loc, col="grey", s=1.0):
    g = K.empty(name, loc, scale=s)
    parts = [K.sphere(name + "_b", (0, 0, 0), 0.38, col, parent=g, scale=(1.0, 1.4, 0.9), seg=16, rings=10),
             K.sphere(name + "_h", (0, -0.5, 0.3), 0.2, col, parent=g, seg=14, rings=8)]
    K.join(parts, name + "_body")
    K.cyl(name + "_beak", (0, -0.73, 0.27), 0.06, 0.16, "orange", rot=(math.pi / 2, 0, 0), parent=g, r2=0.01, verts=8)
    for sd in (-1, 1):
        K.sphere(name + "_e%d" % sd, (0.11 * sd, -0.63, 0.38), 0.04, "ink", parent=g, seg=8, rings=6)
    S_w = []
    for sd in (-1, 1):
        w = K.empty(name + "_wp%d" % sd, (0.3 * sd, 0, 0.1), g)
        K.box(name + "_w%d" % sd, (0.35 * sd, 0.05, 0), (0.6, 0.55, 0.06), col, parent=w)
        S_w.append(w)
    return g, S_w


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: the sock drawer ----------------
    def b0(S):
        drawer(S)

    def a0(S, u, lt, t):
        K.cam_orbit((0, -0.3, 0.4), 6.2 - 0.6 * u, -14 + 8 * u, 40, 28)
    add(0.0, b0, a0, "drawer", ROOM)

    # ---------------- in the dark: no colours ----------------
    def b1(S):
        drawer(S, dark=True)
        S.kid = K.Bean("kid", (1.7, -2.2, -1.5), body="teal", h=1.4, rot=0.5)
        S.anchors.update(kid=(1.7, -2.2, 1.2))

    def a1(S, u, lt, t):
        S.kid.pose(t, arms=(1.2, 0.3), arms_fwd=(0.6, 0.0), brow=-0.5, look=(-1.0, -0.5))
        K.cam_orbit((0.6, -0.9, 0.3), 9.0, -18 + 6 * u, 30, 28)
    add(T.l0(1), b1, a1, "dark", DARK)

    # ---------------- one, two, three socks on the table ----------------
    def b2(S):
        K.box("table", (0, 0, -0.15), (9, 7.5, 0.3), "wood")
        S.s = [sock("pick%d" % k, (0, 0, 0), col, rot=-0.3) for k, col in enumerate(("red", "blue", "red"))]
        S.alt = sock("alt", (0, 0, 0), "blue", rot=-0.3)
        S.link = K.torus("link", (0, 0, 0.25), 1.0, 0.06, "lime", seg=32, rseg=6)
        S.anchors.update(s1=(-1.4, 2.3, 0.4), s2=(-1.4, 0.0, 0.4), s3=(-1.4, -2.3, 0.4))
        # 'most people think the number is large': a tall heap of socks, which vanishes at 'three'
        S.heap = []
        for k in range(22):
            col = ("red", "blue")[(k * 7 + k // 4) % 2]
            ang = 2.39996 * k
            r = 0.35 + 0.22 * math.sqrt(k)
            home = (r * math.cos(ang), r * math.sin(ang), 0.05 + 0.3 * (k // 5))
            S.heap.append((sock("heap%d" % k, home, col, rot=1.3 * k), home))

    def a2(S, u, lt, t):
        times = (T.l0(6), T.l0(7), T.l0(8))
        for k, (s, t0) in enumerate(zip(S.s, times)):
            f = K.back_out(K.seg(t, t0, t0 + 0.5))
            K.hide(s, t < t0)
            s.location = (0.3, 2.3 - 2.3 * k, 2.5 * (1 - f))
        f3 = K.seg(t, T.w(8, 4), T.w(8, 4) + 0.6)
        K.hide(S.link, f3 <= 0)
        S.link.location = (0.0, 0.0, 0.3)
        S.link.scale = (1.1, 3.0 * K.ease(f3), 1.0)
        K.hide(S.alt, True)
        t_in0, t_in1, t_out = T.l0(4) + 0.2, T.w(4, 5), T.w(5, 2)
        for k, (h, home) in enumerate(S.heap):
            t0 = t_in0 + (t_in1 - t_in0) * k / len(S.heap)
            f = K.back_out(K.seg(t, t0, t0 + 0.4))
            g = 1.0 - K.ease(K.seg(t, t_out, t_out + 0.45))
            K.hide(h, t < t0 or g <= 0.01)
            h.location = (home[0], home[1], home[2] + 3.0 * (1 - f))
            h.scale = (g, g, g)
        if t < T.l0(6):
            K.cam_orbit((0, 0, 0.4), 10.0, -8 + 6 * u, 60, 28)
        else:
            K.cam_orbit((0, 0, 0.4), 10.0, -6 + 4 * u, 62, 28)
    add(T.l0(4), b2, a2, "three", SOFT)

    # ---------------- pigeons and nests ----------------
    def b3(S):
        K.box("ground", (0, 0, -0.1), (40, 40, 0.2), "grass")
        S.nests = []
        for k, col in enumerate(("red", "blue")):
            x = -2.0 + 4.0 * k
            K.box("post%d" % k, (x, 0.6, 1.0), (0.3, 0.3, 2.0), "wood_d")
            nest = [K.box("nb%d" % k, (x, 0, 2.05), (2.4, 1.8, 0.12), col)]
            for sx, sy, w, d in ((-1.15, 0, 0.12, 1.8), (1.15, 0, 0.12, 1.8), (0, 0.85, 2.4, 0.12)):
                nest.append(K.box("nw%d_%d" % (k, len(nest)), (x + sx, sy, 2.6), (w, d, 1.1), col))
            nest.append(K.box("nr%d" % k, (x, 0, 3.2), (2.6, 2.0, 0.14), "wood"))
            K.join(nest, "nest%d" % k)
        S.birds = []
        for k in range(3):
            S.birds.append(pigeon("pg%d" % k, (0, 0, 0), ("grey", "white", "lime")[k], s=1.25))
        S.anchors.update(nests=(0, 0, 3.8))

    def a3(S, u, lt, t):
        dest = [(-2.0, 0.0), (2.0, 0.0), (-1.9 + 0.75, 0.05)]
        start = [(-7.0, -3.0, 6.0), (7.0, -3.0, 6.0), (0.0, -4.0, 7.0)]
        t0s = (T.l0(10) + 0.2, T.l0(10) + 1.0, T.w(11, 4))
        for k, ((g, wings), t0, (x0, y0, z0), (x1, y1)) in enumerate(zip(S.birds, t0s, start, dest)):
            f = K.ease(K.seg(t, t0, t0 + 1.0))
            g.location = (x0 + (x1 - 0.35 * (k == 0) - x0) * f, y0 + (y1 - y0) * f, z0 + (2.55 - z0) * f)
            flap = 0.7 * math.sin(t * 20) * (1 if f < 1 else 0.05)
            for sd, w in zip((-1, 1), wings):
                w.rotation_euler = (0, sd * flap, 0)
        K.cam_orbit((0, 0, 2.6), 11.5, -10 + 6 * u, 12, 28)
    add(T.l0(10), b3, a3, "pigeons", SOFT)

    # ---------------- hairs: a head, a big city, two equal heads ----------------
    def b4(S):
        S.city = K.empty("city", (0, 0, 0))
        for k in range(40):
            x = -14 + 0.7 * k
            h = 2.0 + 4.0 * abs(math.sin(k * 1.9)) + 1.5 * (k % 4)
            K.box("bld%d" % k, (x, 6.0 + 2.0 * (k % 3), h / 2), (0.65, 1.2, h), ("purple", "navy", "teal", "pink")[k % 4],
                  parent=S.city)
        S.a = K.Bean("p1", (-1.2, 0, 0), body="orange", h=1.5)
        S.b = K.Bean("p2", (1.2, 0, 0), body="blue", h=1.5)
        for nm, who in (("ha", S.a), ("hb", S.b)):
            hair, h = [], 1.5
            for k in range(90):
                th = 0.95 * math.sqrt((k + 0.5) / 90)
                ph = k * 2.39996
                d = (math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph) + 0.25 * math.sin(th), math.cos(th))
                p0 = tuple(0.40 * h * c for c in d)
                p1 = tuple(0.56 * h * c for c in d)
                hair.append(K.cyl_between("%s%d" % (nm, k), p0, p1, 0.022, "ink", parent=who.head, verts=5))
            K.join(hair, nm)
        K.box("street", (0, 0, -0.1), (40, 30, 0.2), "asphalt")
        S.anchors.update(heads=(0, 0, 3.6), city=(0, 6, 9))

    def a4(S, u, lt, t):
        city = T.l0(13) <= t < T.l0(14)
        K.hide(S.a.root, city)
        K.hide(S.b.root, city)
        S.a.pose(t, brow=0.6 if t > T.l0(14) else 0.0)
        S.b.pose(t, brow=0.6 if t > T.l0(14) else 0.0)
        if t < T.l0(13):
            K.cam_orbit((-1.2, 0, 2.3), 3.4, -10 + 6 * u, 18, 28)
        elif t < T.l0(14):
            K.cam_orbit((0, 7.0, 4.0), 15.0, -8 + 6 * u, 14, 28)
        else:
            K.cam_orbit((0, 0, 1.9), 6.8, -6 + 6 * u, 10, 28)
    add(T.l0(12), b4, a4, "hairs", CITY)

    # ---------------- teaser: the giant telescope unfolding ----------------
    def bt(S):
        from ep_h026 import webb
        webb(S)

    def at(S, u, lt, t):
        from ep_h026 import set_wings
        set_wings(S, 0.4 + 0.6 * K.ease(u))
        K.cam_orbit((0, 0, 3.0), 17.0, -20 + 10 * u, 18, 28)
    add(T.w(15, 3), bt, at, "teaser", {"bg": "grad:05030f:1a1040", "clouds": False, "vignette": 0.4})
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l1(0), text="أحمر وأزرق", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="card", t0=T.w(1, 2), t1=T.l1(1) + 0.1, text="المكان مظلم", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(2, 4), t1=T.l1(2) + 0.1, text="أقل عدد؟", x=0.5, y=0.13, size=115, bg=Y_)
    add(type="emoji", t0=T.l0(3), t1=T.l1(3) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="3 جوارب", x=0.5, y=0.13, size=125, bg=G_)
    add(type="card", t0=T.l0(6), t1=T.l1(6) + 0.1, text="1", anchor="s1", dy=-40, size=120, bg=W_)
    add(type="card", t0=T.l0(7), t1=T.l1(7) + 0.1, text="2", anchor="s2", dy=-40, size=120, bg=W_)
    add(type="card", t0=T.l0(8), t1=T.l1(9) + 0.1, text="3", anchor="s3", dy=-40, size=120, bg=G_)
    add(type="card", t0=T.w(9, 3), t1=T.l1(9) + 0.1, text="إلا لونان", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(10, 3), t1=T.l1(10) + 0.1, text="مبدأ أعشاش الحمام", x=0.5, y=0.13, size=90, bg=Y_)
    add(type="card", t0=T.w(11, 4), t1=T.l1(11) + 0.1, text="الحمام أكثر من الأعشاش", anchor="nests", dy=-60, size=90, bg=W_)
    add(type="card", t0=T.w(12, 4), t1=T.l1(12) + 0.1, text="أقل من مليون", x=0.5, y=0.13, size=90, bg=W_)
    add(type="card", t0=T.w(13, 2), t1=T.l1(13) + 0.1, text="ملايين الناس", x=0.5, y=0.13, size=110, bg=B)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.1, text="يتساوى بعض الناس!", anchor="heads", dy=-50, size=110, bg=G_)
    add(type="card", t0=T.l0(15), t1=T.w(15, 3), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(15, 3), t1=T.l1(15) + 0.6, text="غدا: منظار الفضاء", x=0.5, y=0.14, size=95, bg=W_)
    return O


def sfx(T):
    return [("pop", 0.1), ("whoosh", T.l0(1), -8), ("pop", T.w(2, 4)), ("stamp", T.l0(3)), ("pop", T.w(4, 3)),
            ("ding", T.w(5, 2)), ("pop", T.l0(6)), ("pop", T.l0(7)), ("ding", T.l0(8)), ("ding", T.w(9, 3)),
            ("whoosh", T.l0(10), -8), ("pop", T.w(11, 4)), ("pop", T.w(12, 4)), ("whoosh", T.l0(13), -8),
            ("ding", T.w(14, 4)), ("ding", T.l0(15)), ("whoosh", T.w(15, 3), -6)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the dark and the pause, a cut before 'three socks', lift at the pigeons."""
    return [("muffle", T.l0(1), T.l1(3)), ("cut", T.l0(5) - 0.5, T.l0(5)), ("lift", T.l0(10), T.l1(11))]
