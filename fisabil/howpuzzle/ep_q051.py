"""FS-Q051 «لغز فندق هيلبرت» — the hotel with infinitely many rooms, all full.

A new guest arrives. The manager asks every guest to move to the next room (n -> n+1): nobody is put out and room 1
becomes free. Even a bus with infinitely many passengers fits: every guest moves to double their room number
(n -> 2n), which frees all the odd-numbered rooms. Hilbert's puzzle shows that infinity does not behave like a
large number.

Rooms in a row along +x (room n centred at x = (n - 0.5) W), open toward -y; camera at the front-left looking down
the row. burj() (the teaser) is reused by FS-H052.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
    from mathutils import Vector  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = Vector = None

HIGHLIGHT = ["نهاية", "مشغوله", "الجديد", "يطرد", "ممتلئ", "التاليه", "الثانيه", "الثالثه", "أحد", "الأولى",
             "حافله", "ضعف", "الفرديه", "هيلبرت", "عجيبه", "العرب"]

HALL = {"bg": "grad:2a2040:6a5a90", "clouds": False, "vignette": 0.3}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
SEA = {"bg": "grad:8fd0ff:fff2d8", "clouds": True, "sun": (0.5, -0.6, 0.6)}

W = 2.4
ROOMS = 34
GUESTS = 30
COLS = ("red", "blue", "teal", "orange", "purple", "green", "pink", "yellow")


def rx(n):
    return (n - 0.5) * W


def rooms(S):
    K.box("hall_floor", (ROOMS * W / 2 - 10, -8.0, -0.05), (ROOMS * W + 40, 16.0, 0.1), "wood")
    K.box("room_floor", (ROOMS * W / 2, 1.0, -0.04), (ROOMS * W, 2.0, 0.1), "stone")
    K.box("back", (ROOMS * W / 2, 2.05, 1.4), (ROOMS * W, 0.1, 2.8), "cream")
    K.box("top", (ROOMS * W / 2, 1.0, 2.85), (ROOMS * W, 2.2, 0.12), "wood_d")
    for n in range(ROOMS + 1):
        K.box("part%d" % n, (n * W, 1.0, 1.4), (0.08, 2.0, 2.8), "wood_d")
    S.beds = [K.box("bed%d" % n, (rx(n) + 0.5, 1.4, 0.25), (1.0, 1.1, 0.5), "white", bevel=0.05)
              for n in range(1, ROOMS + 1)]
    S.odd = [K.box("odd%d" % n, (rx(n), 0.6, 0.02), (W - 0.2, 1.0, 0.04), "lime") for n in range(1, ROOMS + 1, 2)]
    K.box("desk", (0.4, -3.9, 0.55), (1.6, 0.8, 1.1), "wood")
    S.anchors.update({"r%d" % n: (rx(n), 0.3, 3.3) for n in range(1, 9)})


def guests(S):
    S.g = [K.Bean("gs%d" % k, (rx(k + 1), 0.4, 0.0), body=COLS[k % len(COLS)], h=0.85) for k in range(GUESTS)]
    S.new = K.Bean("newg", (-7.0, -1.6, 0.0), body="navy", h=0.9, rot=math.radians(90))
    S.bag = K.box("bag", (0.45, -0.1, 0.25), (0.25, 0.5, 0.4), "camel", parent=S.new.root)
    S.boss = K.Bean("boss", (0.4, -3.3, 0.0), body="ink", h=1.0, hat="tophat", rot=math.radians(-30))


def put(bean, x, y=0.4, z=0.0):
    bean.root.location = (x, y, z)


def cam_row(u, near=0.0):
    K.cam_look((-7.5 + near, -9.0 + 0.5 * u, 7.2), (2.4 + 1.5 * u, -0.8, 0.6), 26)


def burj(S, name="bj", loc=(0, 0, 0), s=1.0, island=True):
    """Burj Al Arab: a white sail-shaped tower on its own island; the twin legs of the frame in front, a helipad near
    the top; the island ringed by big breakwater stones and joined to the shore by a curved bridge."""
    x0, y0, z0 = loc
    g = K.empty(name, loc, scale=s)
    H = 14.0
    prof = [(-2.5, 0.0), (3.0, 0.0), (3.0, 3.0), (2.5, 7.0), (1.4, 11.0), (-0.6, 14.2), (-2.5, 15.0)]
    K.poly_prism(name + "_sail", prof, 2.6, "white", parent=g)
    K.box(name + "_band", (0.2, -1.32, 7.0), (4.8, 0.04, 0.12), "glass", parent=g)
    K.box(name + "_band2", (0.0, -1.32, 10.0), (3.6, 0.04, 0.12), "glass", parent=g)
    for sy in (-1, 1):
        K.cyl_between(name + "_leg%d" % (sy > 0), (-3.4, sy * 2.0, 0.0), (-2.8, 0.0, H + 1.0), 0.22, "white",
                      parent=g)
    K.cyl_between(name + "_mast", (-2.8, 0.0, H + 0.5), (-2.8, 0.0, H + 3.0), 0.14, "white", parent=g)
    K.cyl(name + "_heli", (1.2, -2.4, H * 0.8), 1.3, 0.18, "white", parent=g, verts=24)
    K.cyl(name + "_hpost", (0.9, -1.5, H * 0.8 - 0.4), 0.15, 0.8, "white", parent=g, verts=8)
    K.torus(name + "_hring", (1.2, -2.4, H * 0.8 + 0.1), 0.95, 0.05, "yellow", parent=g)
    if island:
        K.cyl(name + "_isle", (0, 0.4, -0.15), 5.0, 0.6, "sand", parent=g, verts=40)
        S.stones = []
        for k in range(26):
            a = 2 * math.pi * k / 26
            S.stones.append(K.rock(name + "_st%d" % k, (x0 + 5.3 * math.cos(a), y0 + 0.4 + 5.3 * math.sin(a),
                                                         z0 + 0.1), 0.65 * s, "rockbed", seed=k))
        K.box(name + "_bridge", (x0, y0 + 13.0, z0 + 0.15), (1.2, 16.0, 0.25), "concrete")
    return g


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b0(S):
        rooms(S)
        guests(S)
        S.anchors.update(new=(-3.6, -4.6, 2.2), boss=(0.4, -3.3, 2.6), hotel=(12.0, 0.5, 3.4))

    def idle(S, t, skip=()):
        for k, b in enumerate(S.g):
            if k not in skip:
                b.pose(t + 0.3 * k, look=(-0.4, 0.2))

    # ---------------- every room is taken; a new guest arrives ----------------
    def a0(S, u, lt, t):
        for k, b in enumerate(S.g):
            put(b, rx(k + 1))
        idle(S, t)
        for o in S.odd:
            K.hide(o, True)
        f = K.seg(t, T.w(2, 1), T.l1(2))
        put(S.new, -8.0 + 4.4 * f, -4.6)
        S.new.pose(t, hop=0.25 if 0 < f < 1 else 0.0, arms_fwd=(0.6, -0.6) if 0 < f < 1 else (0, 0),
                   brow=0.5 if t >= T.l0(3) else 0.0)
        S.boss.pose(t, brow=-0.5 if t >= T.l0(3) else 0.0, arms=(0.4, 0.4))
        cam_row(u)
    add(0.0, b0, a0, "full", HALL)

    def ap(S, u, lt, t):
        for k, b in enumerate(S.g):
            put(b, rx(k + 1))
        idle(S, t)
        for o in S.odd:
            K.hide(o, True)
        put(S.new, -3.6, -4.6)
        S.new.pose(t)
        S.boss.pose(t)
        cam_row(0.3 + 0.4 * u)
    add(T.l0(4), b0, ap, "pause", DARK)

    # ---------------- everyone moves to the next room: n -> n + 1; room 1 is free ----------------
    def a1(S, u, lt, t):
        p = K.ease(K.seg(t, T.w(7, 3), T.l1(8)))
        for k, b in enumerate(S.g):
            put(b, rx(k + 1 + p), 0.4, 0.7 * math.sin(math.pi * p))
            b.pose(t + 0.3 * k, hop=0.0, arms=(1.0, 1.0) if 0 < p < 1 else (0.25, 0.25), look=(-0.4, 0.2))
        for o in S.odd:
            K.hide(o, True)
        f = K.ease(K.seg(t, T.w(10, 0), T.w(10, 4)))
        if t < T.w(10, 0):
            put(S.new, -3.6, -4.6)
        else:
            put(S.new, -3.6 + (rx(1) + 3.6) * f, -4.6 + 5.0 * f)
        S.new.pose(t, hop=0.25 if 0 < f < 1 else 0.0, mouth=0.4 if t >= T.w(10, 4) else 0.0)
        S.boss.pose(t, talk=0.6 if T.l0(6) <= t < T.l1(6) else 0.0, arms=(1.2, 0.3) if t >= T.l0(6) else (0.3, 0.3))
        cam_row(u)
    add(T.l0(5), b0, a1, "shift", HALL)

    # ---------------- an endless bus: everyone moves to double the room number; the odd rooms are free ----------------
    def b2(S):
        b0(S)
        S.bus = K.empty("bus", (-8.0, -5.0, 0))
        K.box("bus_b", (0, 0, 1.0), (7.0, 2.2, 1.8), "yellow", parent=S.bus, bevel=0.15)
        for k in range(6):
            K.box("bus_w%d" % k, (-2.8 + 1.1 * k, -1.11, 1.3), (0.8, 0.04, 0.6), "glass", parent=S.bus)
        for k in range(2):
            for sx in (-1, 1):
                K.cyl("bus_wh%d%d" % (k, sx > 0), (sx * 2.4, -1.0 + 2.0 * k, 0.35), 0.4, 0.3, "ink",
                      parent=S.bus, rot=(math.pi / 2, 0, 0), verts=14)
        S.riders = [K.Bean("rd%d" % k, (-12.0 - 1.1 * k, -3.2, 0.0), body=COLS[(k + 3) % len(COLS)], h=0.8,
                           rot=math.radians(90)) for k in range(6)]
        S.anchors.update(bus=(-6.0, -5.0, 2.8))

    def a2(S, u, lt, t):
        room_now = [k + 2 for k in range(GUESTS)]   # after the first move: guest k sits in room k + 2
        p = K.ease(K.seg(t, T.w(11, 8), T.l1(11)))
        for k, b in enumerate(S.g):
            r0, r1 = room_now[k], 2 * room_now[k]
            x = rx(r0) + (rx(r1) - rx(r0)) * p
            put(b, x, 0.4, 1.2 * math.sin(math.pi * p))
            K.hide(b.root, x > rx(ROOMS))
            b.pose(t + 0.3 * k, arms=(1.0, 1.0) if 0 < p < 1 else (0.25, 0.25), look=(-0.4, 0.2))
        x = rx(1) + (rx(2) - rx(1)) * p
        put(S.new, x, 0.4, 1.2 * math.sin(math.pi * p))
        S.new.pose(t, arms=(1.0, 1.0) if 0 < p < 1 else (0.25, 0.25))
        for o in S.odd:
            K.hide(o, t < T.w(12, 2))
        S.bus.location.x = -16.0 + 8.0 * K.ease(K.seg(t, T.l0(11), T.w(11, 4)))
        for k, r in enumerate(S.riders):
            r.root.location.x = S.bus.location.x - 4.5 - 1.1 * k + 1.5 * K.seg(t, T.l0(12), T.l1(12))
            r.pose(t + k, hop=0.2 if t >= T.l0(12) else 0.0)
        S.boss.pose(t, talk=0.6 if T.w(11, 7) <= t < T.l1(11) else 0.0)
        K.cam_look((-13.0, -13.0, 9.0), (2.0, -1.0, 0.6), 26)
    add(T.l0(11), b2, a2, "bus", HALL)

    # ---------------- Hilbert ----------------
    def b3(S):
        b0(S)
        S.hil = K.Bean("hilbert", (-2.6, -3.2, 0.0), body="cream", h=1.4, hat="tophat", beard=True,
                       rot=math.radians(-35))
        S.anchors.update(hilbert=(-2.6, -3.2, 3.6))

    def a3(S, u, lt, t):
        for k, b in enumerate(S.g):
            put(b, rx(k + 1))
        idle(S, t)
        for o in S.odd:
            K.hide(o, True)
        put(S.new, -3.6, -4.6)
        S.new.pose(t)
        S.boss.pose(t)
        S.hil.pose(t, talk=0.5, arms=(1.4, 0.3), brow=0.5)
        K.cam_look((-9.0, -11.0 + 1.0 * u, 3.6), (1.5 + 2 * u, 0.0, 1.4), 26)
    add(T.l0(13), b3, a3, "hilbert", HALL)

    # ---------------- teaser: a sail-shaped tower on sand in the sea ----------------
    def bt(S):
        K.box("sea", (0, 0, -0.2), (200, 200, 0.2), "blue")
        burj(S, "bj", (0, 0, 0))

    def at(S, u, lt, t):
        K.cam_orbit((0, 0, 6.5), 34.0, -30 + 14 * u, 10, 28)
    add(T.w(14, 4), bt, at, "teaser", SEA)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="لا نهاية للغرف", x=0.5, y=0.12, size=115, fill=Y_)
    for n in range(1, 4):
        add(type="card", t0=T.w(0, 4) + 0.15 * n, t1=T.l1(3) + 0.1, text=str(n), anchor="r%d" % n, dy=-10, size=70,
            bg=W_)
    add(type="card", t0=T.w(1, 3), t1=T.l1(1) + 0.1, text="مشغولة", anchor="hotel", dy=-60, size=105, bg=R)
    add(type="card", t0=T.w(2, 2), t1=T.l1(2) + 0.1, text="الضيف الجديد", anchor="new", dy=-50, size=95, bg=Y_)
    add(type="text", t0=T.l0(3), t1=T.l1(3) + 0.1, text="دون أن يطرد أحدا؟", x=0.5, y=0.12, size=100, fill=Y_)
    add(type="emoji", t0=T.l0(4), t1=T.l1(4) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(5, 5), t1=T.l1(5) + 0.1, text="ممتلئ", anchor="hotel", dy=-60, size=115, bg=R)
    add(type="card", t0=T.w(6, 9), t1=T.l1(6) + 0.1, text="الغرفة التالية", x=0.5, y=0.12, size=100, bg=W_)
    for n in range(1, 4):
        add(type="card", t0=T.l0(7) + 0.1 * n, t1=T.l1(10) + 0.1, text=str(n), anchor="r%d" % n, dy=-10, size=70,
            bg=W_)
    add(type="card", t0=T.w(9, 1), t1=T.l1(9) + 0.1, text="فلا يطرد أحد", x=0.5, y=0.12, size=105, bg=G_)
    add(type="emoji", t0=T.w(9, 1), t1=T.l1(9) + 0.1, code="2705", x=0.5, y=0.21, size=110)
    add(type="card", t0=T.w(10, 1), t1=T.l1(10) + 0.1, text="الغرفة الأولى", anchor="r1", dy=-50, size=95, bg=G_)
    add(type="card", t0=T.w(11, 3), t1=T.w(11, 8), text="حافلة لا نهاية لركابها", anchor="bus", dy=-40, size=88,
        bg=Y_)
    add(type="card", t0=T.w(11, 8), t1=T.l1(11) + 0.1, text="ضعف رقم غرفته", x=0.5, y=0.12, size=100,
        bg=Y_)
    add(type="card", t0=T.w(12, 2), t1=T.l1(12) + 0.1, text="1 ، 3 ، 5 ، 7 ...", x=0.5, y=0.12, size=100, bg=G_)
    add(type="card", t0=T.w(12, 2) + 0.4, t1=T.l1(12) + 0.1, text="الغرف الفردية", x=0.5, y=0.21, size=95, bg=W_)
    add(type="card", t0=T.w(13, 3), t1=T.l1(13) + 0.1, text="هيلبرت", anchor="hilbert", dy=-50, size=110, bg=Y_)
    add(type="card", t0=T.w(13, 7), t1=T.l1(13) + 0.1, text="اللانهاية عجيبة", x=0.5, y=0.12, size=100, bg=W_)
    add(type="card", t0=T.l0(14), t1=T.w(14, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="برج العرب", x=0.5, y=0.14, size=110, bg=W_)
    return O


def sfx(T):
    return [("tick", 0.1), ("pop", T.w(0, 4)), ("pop", T.w(1, 3)), ("whoosh", T.w(2, 1), -8), ("pop", T.l0(3)),
            ("sting", T.l0(4)), ("groan", T.w(5, 5), -10), ("pop", T.w(6, 9)), ("whoosh", T.w(7, 3), -6),
            ("ding", T.w(9, 1)), ("ding", T.w(10, 4)), ("whoosh", T.l0(11), -8), ("whoosh", T.w(11, 8), -6),
            ("ding", T.w(12, 2)), ("stamp", T.w(13, 3)), ("ding", T.l0(14)), ("whoosh", T.w(14, 4), -6)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before 'but the manager asks'; lift as the odd rooms empty."""
    return [("muffle", T.l0(4), T.l1(4)), ("cut", T.l0(6) - 0.5, T.l0(6)), ("lift", T.l0(12), T.l1(12))]
