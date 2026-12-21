"""FS-Q059 «لغز العنكبوت والذبابة» — Dudeney's spider and fly (1903).

A hall 30 m long, 12 m wide and 12 m high. The spider is on one end wall, in the middle, 1 m below the ceiling; the fly
is on the opposite end wall, in the middle, 1 m above the floor. The spider must walk. The obvious route (up 1 m,
30 m along the ceiling, down 11 m) is 42 m. Unfolding the room flat shows a straight route of 40 m that crosses five
of the six faces: end wall, ceiling, side wall, floor, end wall (a 32-by-24 right triangle in the net, so 40).
Sources: Wikipedia "The spider and the fly problem"; MathWorld "Spider and Fly Problem" (H. E. Dudeney, 1903).

Units: 1 = 1 m. Hall x 0..30, y 0..12, z 0..12; the near wall (y = 0) is left out so we see inside.
Unfolding (net in the plane of the far wall y = 12): the ceiling turns up about its far edge, the floor turns down,
each end wall turns out about its edge with the ceiling / floor. Path crossings (folded):
S (0,6,11) -> A (0,6.75,12) -> B (7,12,12) -> C (23,12,0) -> D (30,6.75,0) -> F (30,6,1); lengths 1.25+8.75+20+8.75+1.25.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["العنكبوت", "بمتر", "الذبابة", "ثلاثون", "عشر", "يطير", "أقصر", "السقف", "مترا", "ثلاثين",
             "العلبة", "المستقيم", "خمسة", "أربعون", "بمترين", "البالونات"]

WARM = {"bg": "grad:ffe1c0:ff9f7a", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:1a1028:43264f", "clouds": False, "vignette": 0.45}
NET = {"bg": "grad:20334f:4f77a8", "clouds": False, "vignette": 0.3}
SKY = {"bg": "grad:8fd0ff:fff2d8", "clouds": True, "sun": (0.5, -0.6, 0.6)}

LX, LY, LZ = 30.0, 12.0, 12.0
EPS = 0.09


def spider(name, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), s=1.0):
    g = K.empty(name, loc, parent=parent, rot=rot, scale=s)
    K.sphere(name + "_b", (0, 0, 0), 0.32, "ink", parent=g, scale=(1, 1, 0.45))
    K.sphere(name + "_h", (0, 0.32, 0), 0.17, "ink", parent=g, scale=(1, 1, 0.6))
    legs = []
    for sd in (-1, 1):
        for k in range(4):
            a = math.radians(-50 + 33 * k)
            p0 = (0.15 * sd, 0.15 * math.sin(a) * 1.5, 0)
            p1 = (0.75 * sd * math.cos(a), 0.75 * math.sin(a), 0.12)
            legs.append(K.cyl_between(name + "_l%d%d" % (sd > 0, k), p0, p1, 0.04, "ink", parent=g, verts=6))
    K.join(legs, name + "_legs")
    for sd in (-1, 1):
        K.sphere(name + "_e%d" % sd, (0.07 * sd, 0.45, 0.06), 0.05, "red", parent=g)
    return g


def fly(name, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), s=1.0):
    g = K.empty(name, loc, parent=parent, rot=rot, scale=s)
    K.sphere(name + "_b", (0, 0, 0), 0.22, "dark", parent=g, scale=(0.8, 1.3, 0.6))
    for sd in (-1, 1):
        K.sphere(name + "_w%d" % sd, (0.25 * sd, -0.05, 0.12), 0.22, "glassb", parent=g, scale=(1.2, 0.6, 0.12))
        K.sphere(name + "_e%d" % sd, (0.09 * sd, 0.26, 0.05), 0.07, "red", parent=g)
    return g


def strip(name, p0, p1, m, parent=None, r=0.28):
    return K.cyl_between(name, p0, p1, r, m, parent=parent, verts=8)


def hall(S, net=False):
    """the hall with hinged faces. S.hc / S.hf (ceiling / floor hinges, turn about x), S.he / S.he2 (end walls,
    turn about their local y). Red = the short route, yellow = the obvious route."""
    S.side = K.box("side", (LX / 2, LY + 0.05, LZ / 2), (LX, 0.1, LZ), "cream")
    S.hc = K.empty("hc", (LX / 2, LY, LZ))
    K.box("ceil", (0, -LY / 2, 0.05), (LX, LY, 0.1), "white", parent=S.hc)
    S.hf = K.empty("hf", (LX / 2, LY, 0.0))
    K.box("flr", (0, -LY / 2, -0.05), (LX, LY, 0.1), "wood", parent=S.hf)
    S.he = K.empty("he", (-LX / 2, -LY / 2, 0.0), parent=S.hc)
    K.box("endA", (-0.05, 0, -LZ / 2), (0.1, LY, LZ), "pink", parent=S.he)
    S.he2 = K.empty("he2", (LX / 2, -LY / 2, 0.0), parent=S.hf)
    K.box("endB", (0.05, 0, LZ / 2), (0.1, LY, LZ), "teal", parent=S.he2)
    # the spider (1 m under the ceiling) and the fly (1 m over the floor), in their walls' frames
    S.sp = spider("spider", parent=S.he, loc=(EPS + 0.1, 0, -1.0), rot=(0, math.pi / 2, 0), s=2.0)
    S.fl = fly("fly", parent=S.he2, loc=(-EPS - 0.1, 0, 1.0), rot=(0, -math.pi / 2, 0), s=2.4)
    # the short route, one strip per face
    S.red = [strip("r0", (EPS, 0, -1.0), (EPS, 0.75, 0), "red", parent=S.he),
             strip("r1", (-15, -5.25, -EPS), (-8, 0, -EPS), "red", parent=S.hc),
             strip("r2", (7, LY - EPS, LZ), (23, LY - EPS, 0), "red"),
             strip("r3", (8, 0, EPS), (15, -5.25, EPS), "red", parent=S.hf),
             strip("r4", (-EPS, 0.75, 0), (-EPS, 0, 1.0), "red", parent=S.he2)]
    # the obvious route (world, folded only): up 1, along the ceiling 30, down 11
    S.yel = [strip("y0", (EPS, 6, 11), (EPS, 6, LZ - EPS), "yellow"),
             strip("y1", (0.2, 6, LZ - EPS), (LX - 0.2, 6, LZ - EPS), "yellow"),
             strip("y2", (LX - EPS, 6, LZ - EPS), (LX - EPS, 6, 1.0), "yellow")]
    S.anchors.update(spider=(0.3, 6.0, 13.4), fly=(29.7, 6.0, 3.0), len=(15.0, 6.0, -1.5), wid=(31.5, 6.0, 6.0),
                     mid=(15.0, 12.0, 6.0))


def unfold(S, f):
    """0 = the room, 1 = flat net in the plane y = 12."""
    a = K.ease(K.clamp(f * 1.6))
    b = K.ease(K.clamp(f * 1.6 - 0.6))
    S.hc.rotation_euler.x = -math.pi / 2 * a
    S.hf.rotation_euler.x = math.pi / 2 * a
    S.he.rotation_euler.y = math.pi / 2 * b
    S.he2.rotation_euler.y = math.pi / 2 * b


def show(objs, on):
    for o in objs:
        K.hide(o, not on)


def camr(loc, tgt, lens=30.0, roll=0.0):
    """camera at loc looking at tgt, turned by roll about the view axis (the long hall then runs top to bottom)."""
    import bpy
    from mathutils import Quaternion, Vector
    cam = bpy.context.scene.camera
    cam.location = Vector(loc)
    q = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y") @ Quaternion((0.0, 0.0, 1.0), roll)
    cam.rotation_mode = "XYZ"
    cam.rotation_euler = q.to_euler()
    cam.data.lens = lens


HALLCAM = ((15.0, -50.0, 26.0), (15.0, 6.0, 6.0))
NETCAM = ((15.0, -86.0, 6.0), (15.0, 12.0, 6.0))
R90 = math.pi / 2


def _q(*a):
    """run the calls of a one-line anim and return no dyn dict."""
    return None


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b0(S):
        hall(S)

    # ---------------- the spider under the ceiling, the fly above the floor ----------------
    def a0(S, u, lt, t):
        show(S.red + S.yel, False)
        if t < T.l0(2):
            K.cam_look((7.0, -4.0, 8.0), (0.0, 6.0, 10.5), 30)
        else:
            f = K.ease(K.seg(t, T.l0(2), T.w(2, 4)))
            K.cam_look((K.mix(7.0, 23.0, f), -4.0, K.mix(8.0, 4.0, f)), (K.mix(0.0, 30.0, f), 6.0, K.mix(10.5, 1.5, f)),
                       30)
    add(0.0, b0, a0, "meet", WARM)

    # ---------------- the whole hall: thirty long, twelve wide and high ----------------
    def a3(S, u, lt, t):
        show(S.red + S.yel, False)
        camr((15.0, -50.0 + 4.0 * u, 26.0 - 2.0 * u), HALLCAM[1], 30, R90)
    add(T.l0(3), b0, a3, "hall", WARM)
    add(T.l0(6), b0, lambda S, u, lt, t: _q(show(S.red + S.yel, False), camr(HALLCAM[0], HALLCAM[1], 30, R90)),
        "pause", DARK)

    # ---------------- the obvious route: up one, thirty along the ceiling, down eleven ----------------
    def a7(S, u, lt, t):
        show(S.red, False)
        for k, (o, tk) in enumerate(zip(S.yel, (T.w(8, 0), T.w(8, 2), T.w(8, 4)))):
            K.hide(o, t < tk)
        camr((15.0, -48.0 + 3.0 * u, 25.0), HALLCAM[1], 30, R90)
    add(T.l0(7), b0, a7, "obvious", WARM)

    # ---------------- unfold the room like a box: the shortest route is a straight line ----------------
    def a10(S, u, lt, t):
        f = K.seg(t, T.l0(10), T.l1(10))
        unfold(S, f)
        show(S.yel, False)
        on = t >= T.w(11, 1)
        for k, o in enumerate(S.red):
            K.hide(o, not on or t < T.w(11, 1) + 0.15 * k)
        g = K.ease(K.seg(t, T.l0(10), T.l1(10)))
        camr(tuple(K.mix(a, b, g) for a, b in zip(HALLCAM[0], NETCAM[0])),
             tuple(K.mix(a, b, g) for a, b in zip(HALLCAM[1], NETCAM[1])), 30, R90)
    add(T.l0(10), b0, a10, "unfold", NET)

    # ---------------- five faces of six; forty metres, two less ----------------
    def a12(S, u, lt, t):
        unfold(S, 1.0)
        show(S.yel, False)
        show(S.red, True)
        faces = [S.he, S.hc, S.side, S.hf, S.he2]
        for k, o in enumerate(faces):
            tk = T.w(12, 3) + 0.18 * k
            p = math.sin(math.pi * K.seg(t, tk, tk + 0.35))
            if o is S.side:
                o.scale = (1.0, 1.0 + 6 * p, 1.0)
        camr((15.0, -86.0 + 3.0 * u, 6.0), NETCAM[1], 30, R90)
    add(T.l0(12), b0, a12, "net", NET)

    # ---------------- teaser: a ship on rubber balloons (FS-H060) ----------------
    def bt(S):
        import ep_h060 as H
        H.yard(S)

    def at(S, u, lt, t):
        K.cam_orbit((0.0, 0.0, 2.0), 46.0 - 4.0 * u, -40 + 10 * u, 14, 28)
    add(T.w(15, 2), bt, at, "teaser", SKY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90)
    add(type="card", t0=T.w(0, 3), t1=T.l1(1) + 0.1, text="العنكبوت", x=0.5, y=0.12, size=115, bg=W_)
    add(type="card", t0=T.w(1, 2), t1=T.l1(1) + 0.1, text="تحت السقف بمتر", x=0.5, y=0.21, size=95, bg=Y_)
    add(type="card", t0=T.w(2, 4), t1=T.l1(2) + 0.1, text="الذبابة", x=0.5, y=0.12, size=115, bg=W_)
    add(type="card", t0=T.w(2, 5), t1=T.l1(2) + 0.1, text="فوق الأرض بمتر", x=0.5, y=0.21, size=95, bg=Y_)
    add(type="card", t0=T.w(3, 2), t1=T.l1(4) + 0.1, text="ثلاثون مترا", anchor="len", dy=30, size=95, bg=Y_)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="اثنا عشر مترا", x=0.5, y=0.12, size=95, bg=W_)
    add(type="text", t0=T.l0(5), t1=T.l1(5) + 0.1, text="ما أقصر الطرق؟", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="emoji", t0=T.l0(6), t1=T.l1(6) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(8, 1), t1=T.l1(8) + 0.1, text="مترا", x=0.2, y=0.12, size=95, bg=Y_)
    add(type="card", t0=T.w(8, 3), t1=T.l1(8) + 0.1, text="ثلاثين", x=0.5, y=0.12, size=95, bg=Y_)
    add(type="card", t0=T.w(8, 5), t1=T.l1(8) + 0.1, text="أحد عشر", x=0.8, y=0.12, size=95, bg=Y_)
    add(type="text", t0=T.l0(9), t1=T.l1(9) + 0.1, text="فهل يوجد أقصر منه؟", x=0.5, y=0.12, size=100, fill=Y_)
    add(type="card", t0=T.w(10, 2), t1=T.l1(10) + 0.1, text="مثل العلبة", x=0.5, y=0.12, size=110, bg=W_)
    add(type="card", t0=T.w(11, 4), t1=T.l1(11) + 0.1, text="الخط المستقيم", x=0.5, y=0.12, size=105, bg=R)
    add(type="card", t0=T.w(12, 3), t1=T.l1(12) + 0.1, text="خمسة أوجه", x=0.5, y=0.12, size=110, bg=Y_)
    add(type="card", t0=T.w(13, 1), t1=T.l1(13) + 0.1, text="أربعون مترا", x=0.5, y=0.12, size=110, bg=G_)
    add(type="card", t0=T.w(14, 1), t1=T.l1(14) + 0.1, text="أقصر بمترين", x=0.5, y=0.12, size=110, bg=G_)
    add(type="card", t0=T.l0(15), t1=T.w(15, 2), text="تابعنا", x=0.5, y=0.14, size=115, bg=Y_)
    add(type="card", t0=T.w(15, 2), t1=T.l1(15) + 0.6, text="البالونات", x=0.5, y=0.14, size=115, bg=W_)
    return O


def sfx(T):
    return [("tick", 0.1), ("pop", T.w(0, 3)), ("pop", T.w(1, 2)), ("whoosh", T.l0(2), -8), ("pop", T.w(2, 3)),
            ("pop", T.w(3, 2)), ("pop", T.w(4, 3)), ("pop", T.l0(5)), ("sting", T.l0(6)), ("pop", T.w(8, 1)),
            ("pop", T.w(8, 3)), ("pop", T.w(8, 5)), ("pop", T.l0(9)), ("whoosh", T.l0(10), -6),
            ("whoosh", T.w(10, 3), -6), ("ding", T.w(11, 3)), ("ding", T.w(12, 2)), ("stamp", T.w(13, 1)),
            ("ding", T.w(14, 2)), ("ding", T.l0(15)), ("pop", T.w(15, 2))]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a dead stop before the box opens; lift on the forty metres."""
    return [("muffle", T.l0(6), T.l1(6)), ("cut", T.l0(10) - 0.5, T.l0(10)), ("lift", T.l0(13), T.l1(14))]
