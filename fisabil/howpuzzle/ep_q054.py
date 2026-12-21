"""FS-Q054 «لغز الشاحنة العالقة تحت الجسر» — the lorry jammed under a low bridge.

Classic lateral-thinking puzzle (often told as a boy's idea while engineers argue about cutting the bridge or digging
the road). Letting some air out of the tyres lowers the whole lorry by a few centimetres, enough to free its roof;
it rolls out slowly and the tyres are pumped up again after the bridge. Used in real low-bridge strikes when the
roof is only just jammed.

Units: 1 = 1 m. Road along y, lorry facing +y, bridge deck over the road at y = 0, camera on -x / -y.
truck() and bridge() are reused by FS-H054's teaser.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
    from ep_h055 import can
except ImportError:      # post.py imports this file outside Blender
    K = PR = can = None

HIGHLIGHT = ["الشاحنة", "الجسر", "قليلا", "التقدم", "الرجوع", "يخدش", "أدوات", "يحفروا", "أبسط", "هواء",
             "الإطارات", "فتنخفض", "سقفها", "سالمة", "نفخ", "غير", "علبة"]

SKY = {"bg": "grad:7cc8ff:fff4d6", "clouds": True, "sun": (0.4, -0.7, 0.6)}
NOON = {"bg": "grad:4fb0ff:dff2ff", "clouds": True, "sun": (0.2, -0.5, 0.9)}
DARK = {"bg": "grad:161a2e:303a62", "clouds": False, "vignette": 0.4}
GOLD = {"bg": "grad:ff9a5a:ffe0a0", "clouds": True, "sun": (-0.4, -0.7, 0.35)}

CLEAR = 4.0         # underside of the bridge deck
BOX_TOP = 4.04      # top of the lorry box when the tyres are full (just above the clearance: jammed)
WR = 0.55           # tyre radius


def truck(name, loc=(0, 0, 0), col="red"):
    """lorry facing +y: cab + long box, six wheels. Returns parts; .body (empty) carries everything above the
    axles so it can drop when the tyres go soft; .tyres can be squashed."""
    root = K.empty(name, loc)
    body = K.empty(name + "_body", (0, 0, 0), root)
    box_h = BOX_TOP - (WR * 2 + 0.25)
    K.box(name + "_chassis", (0, -1.0, WR * 2 + 0.05), (2.3, 9.0, 0.3), "dark", parent=body)
    K.box(name + "_box", (0, -2.0, WR * 2 + 0.2 + box_h / 2), (2.5, 7.0, box_h - 0.02), "white", parent=body, bevel=0.04)
    K.box(name + "_stripe", (-1.26, -2.0, WR * 2 + 0.2 + box_h * 0.35), (0.02, 6.6, 0.35), col, parent=body)
    K.box(name + "_cab", (0, 2.6, WR * 2 + 1.25), (2.4, 2.0, 2.1), col, parent=body, bevel=0.08)
    K.box(name + "_wind", (0, 3.61, WR * 2 + 1.75), (2.0, 0.04, 0.9), "glass", parent=body)
    K.box(name + "_sidewin", (-1.21, 2.9, WR * 2 + 1.75), (0.04, 1.0, 0.8), "glass", parent=body)
    tyres = []
    for y in (2.5, -3.2, -4.6):
        for sd in (-1, 1):
            t = K.cyl(name + "_t%d%d" % (int(y * 10), sd), (sd * 1.1, y, WR), WR, 0.45, "ink", rot=(0, math.pi / 2, 0),
                      parent=root, verts=24)
            K.cyl(name + "_h%d%d" % (int(y * 10), sd), (sd * 1.34, y, WR), 0.25, 0.04, "grey", rot=(0, math.pi / 2, 0),
                  parent=root, verts=16)
            tyres.append(t)
    return {"root": root, "body": body, "tyres": tyres}


def soft(tr, f):
    """f = 0 full tyres .. 1 soft: tyres flatten at the bottom and the body drops by about 12 cm."""
    for t in tr["tyres"]:
        t.scale = (1.0 - 0.22 * f, 1.0 + 0.06 * f, 1.0)       # rotated cylinder: local x = world z
        t.location.z = WR * (1.0 - 0.22 * f)
    tr["body"].location.z = -0.12 * f


def bridge(name, loc=(0, 0, 0)):
    x, y, z = loc
    K.box(name + "_deck", (x, y, CLEAR + 0.7), (14.0, 3.0, 1.4), "stone")
    K.box(name + "_rail", (x, y, CLEAR + 1.6), (14.0, 3.0, 0.4), "stone_d")
    for sd in (-1, 1):
        K.box(name + "_pier%d" % sd, (x + sd * 4.6, y, CLEAR / 2), (2.0, 3.0, CLEAR), "stone_d")
    K.box(name + "_sign", (x, y - 1.55, CLEAR + 0.75), (1.6, 0.06, 0.7), "yellow")


def scene(S):
    K.box("ground", (0, 0, -0.3), (300, 300, 0.6), "weed")
    K.box("road", (0, 0, 0.02), (6.0, 300, 0.06), "asphalt")
    for k in range(-20, 20):
        K.box("dash%d" % k, (0, 4.0 * k, 0.06), (0.15, 1.6, 0.02), "white")
    bridge("br", (0, 0, 0))
    for k in range(8):
        K.cyl("tree%d" % k, (8 + 2 * (k % 3), -12 + 5 * k, 1.8), 1.1, 3.6, "green", r2=0.1, verts=10)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))
    STUCK_Y = -2.9          # lorry root y when the front of the box has jammed under the deck edge

    # ---------- the lorry drives in and jams ----------
    def b0(S):
        scene(S)
        S.tr = truck("tr", (0, -14.0, 0))
        S.anchors.update(jam=(0, -1.6, CLEAR + 0.2))

    def a0(S, u, lt, t):
        k = K.ease_out(K.seg(t, 0.0, T.w(0, 2)))
        S.tr["root"].location.y = K.mix(-14.0, STUCK_Y, k)
        if k >= 1:
            S.tr["root"].location.y = STUCK_Y + 0.05 * math.sin(30 * t) * max(0, 1 - (t - T.w(0, 2)) * 2)
        K.cam_orbit((0, -3.0, 2.6), 17.0, -55 + 10 * u, 10, 28)
    add(0.0, b0, a0, "jam", SKY)

    # ---------- close up: the roof is a little taller than the bridge ----------
    def b1(S):
        scene(S)
        S.tr = truck("tr", (0, STUCK_Y, 0))
        S.anchors.update(jam=(1.2, -1.5, CLEAR), clear=(-2.0, -1.5, CLEAR - 0.3))

    def a1(S, u, lt, t):
        K.cam_orbit((1.0, -1.5, CLEAR - 0.1), 4.0, -88, 2, 32)
    add(T.l0(1), b1, a1, "roof", NOON)

    # ---------- can't go on, can't go back; the driver doesn't want to scratch anything ----------
    def b2(S):
        scene(S)
        S.tr = truck("tr", (0, STUCK_Y, 0))
        S.drv = K.Bean("drv", (-2.2, 1.0, 0), body="blue", h=0.9, hat="cap")
        S.anchors.update(drv=(-2.2, 1.0, 2.3))

    def a2(S, u, lt, t):
        jig = 0.05 * math.sin(20 * t) if t < T.l0(3) else 0.0
        S.tr["root"].location.y = STUCK_Y + jig
        S.drv.root.rotation_euler.z = math.radians(-60)
        S.drv.pose(t, brow=-0.8, arms=(1.4 if t > T.l0(3) else 0.4, 0.3), mouth=0.2)
        K.cam_orbit((-1.2, 0.0, 2.0), 11.0, -60 + 12 * u, 8, 28)
    add(T.l0(2), b2, a2, "stuck", SKY)

    # ---------- the question + the pause ----------
    def b3(S):
        scene(S)
        S.tr = truck("tr", (0, STUCK_Y, 0))

    def a3(S, u, lt, t):
        K.cam_orbit((0, -2.0, 2.4), 20.0 - 4 * u, 35 - 10 * u, 14, 28)
        return {"bg": "grad:161a2e:303a62"} if t >= T.l0(5) else {}
    add(T.l0(4), b3, a3, "ask", NOON)

    # ---------- dig the road? no: something much simpler ----------
    def b4(S):
        scene(S)
        S.tr = truck("tr", (0, STUCK_Y, 0))
        S.pit = K.box("pit", (0, -2.0, -0.05), (5.0, 10.0, 0.06), "clay")
        S.sh = K.cyl_between("shovel", (2.6, -6.0, 0.2), (3.4, -6.6, 1.8), 0.06, "wood_d", verts=8)
        S.blade = K.box("blade", (2.55, -5.95, 0.15), (0.5, 0.1, 0.6), "grey")

    def a4(S, u, lt, t):
        K.hide(S.pit, t >= T.l0(7))
        K.cam_orbit((0, -3.0, 1.6), 15.0, -30 + 8 * u, 16, 28)
    add(T.l0(6), b4, a4, "dig", SKY)

    # ---------- let air out: the tyres sag, the lorry sinks, the roof comes free ----------
    def b5(S):
        scene(S)
        S.tr = truck("tr", (0, STUCK_Y, 0))
        S.hiss = [K.sphere("hs%d" % k, (1.5, STUCK_Y - 3.2, 0.5), 0.08, "white", seg=8, rings=6) for k in range(6)]
        S.anchors.update(tyre=(1.6, STUCK_Y - 3.2, 1.3), gap=(1.2, -1.5, CLEAR - 0.05))

    def a5(S, u, lt, t):
        f = K.ease(K.seg(t, T.w(8, 1), T.w(9, 1)))
        soft(S.tr, f)
        for k, h in enumerate(S.hiss):
            ph = (t * 2.2 + k / 6.0) % 1.0
            h.location = (1.45 + 0.9 * ph, STUCK_Y - 3.2 + 0.25 * (k % 3 - 1), 0.35 + 0.35 * ph)
            K.hide(h, not (T.l0(8) <= t < T.w(9, 1)))
        if t < T.l0(9):
            K.cam_orbit((1.3, STUCK_Y - 3.4, 0.7), 5.0, 105, 8, 30)
        else:
            K.cam_orbit((1.0, -1.5, CLEAR - 0.1), 4.0, -88, 2, 32)
    add(T.l0(8), b5, a5, "deflate", NOON)

    # ---------- out slowly, safe; pump up after the bridge ----------
    def b6(S):
        scene(S)
        S.tr = truck("tr", (0, STUCK_Y, 0))
        S.drv = K.Bean("drv", (2.5, 6.9, 0), body="blue", h=0.9, hat="cap")
        S.pump = K.cyl("pump", (2.0, 6.3, 0.5), 0.18, 1.0, "red", verts=12)
        S.anchors.update(truck=(0, 6.0, 4.8))

    def a6(S, u, lt, t):
        go = K.ease(K.seg(t, T.l0(10), T.l1(10)))
        S.tr["root"].location.y = K.mix(STUCK_Y, 9.0, go)
        pump = K.ease(K.seg(t, T.w(11, 2), T.l1(11)))
        soft(S.tr, 1.0 - pump)
        on = t >= T.l0(11)
        K.hide(S.drv.root, not on)
        for o in (S.pump,):
            K.hide(o, not on)
        S.drv.pose(t, arms=(0.3, 1.2 * abs(math.sin(6 * t)) if on else 0.3))
        S.drv.root.rotation_euler.z = math.radians(-120)
        if t < T.l0(11):
            K.cam_orbit((0, 0, 2.6), 18.0, -40 + 25 * u, 10, 28)
        else:
            K.cam_orbit((1.5, 6.5, 1.4), 11.0, 70, 10, 28)
    add(T.l0(10), b6, a6, "out", SKY)

    # ---------- the lesson ----------
    def b7(S):
        scene(S)
        S.tr = truck("tr", (0, 12.0, 0))
        S.anchors.update(br=(0, 0, CLEAR + 2.2), truck=(0, 12.0, 5.0))

    def a7(S, u, lt, t):
        S.tr["root"].location.y = 12.0 + 3 * u
        K.cam_orbit((0, 4.0, 3.0), 26.0, -150 + 20 * u, 14, 28)
    add(T.l0(12), b7, a7, "lesson", GOLD)

    # ---------- teaser: the drink can ----------
    def b8(S):
        K.box("table", (0, 0, -0.1), (30, 30, 0.2), "wood")
        S.c = can("cn", (0, 0, 0))
        S.anchors.update(can=(0, 0, 2.6))

    def a8(S, u, lt, t):
        S.c.rotation_euler.z = 0.8 * t
        K.cam_orbit((0, 0, 1.0), 6.0, -20 + 20 * u, 16, 30)
    add(T.l0(13), b8, a8, "tease", GOLD)
    return L


def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="علقت تحت الجسر!", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="يزيد قليلا", anchor="jam", dx=-120, dy=-140, size=100, bg=R)
    add(type="card", t0=T.w(2, 2), t1=T.l1(2) + 0.1, text="لا التقدم ولا الرجوع", x=0.5, y=0.13, size=88, bg=W_)
    add(type="card", t0=T.w(3, 4), t1=T.l1(3) + 0.1, text="لا يريد أن يخدش", anchor="drv", dy=-90, size=88, bg=Y_)
    add(type="text", t0=T.l0(4), t1=T.l1(4) + 0.1, text="دون أدوات؟", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="emoji", t0=T.l0(5), t1=T.l1(5) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(6, 4), t1=T.l1(6) + 0.1, text="يحفروا الطريق", x=0.5, y=0.13, size=100, bg=R)
    add(type="emoji", t0=T.l0(7), t1=T.l1(7) + 0.1, code="274c", x=0.5, y=0.22, size=110)
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="أبسط بكثير", x=0.5, y=0.13, size=105, bg=G_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="هواء الإطارات", anchor="tyre", dy=-120, size=95, bg=B)
    add(type="card", t0=T.w(9, 2), t1=T.l1(9) + 0.1, text="يتحرر سقفها", x=0.5, y=0.13, size=105, bg=G_)
    add(type="card", t0=T.w(10, 4), t1=T.l1(10) + 0.1, text="سالمة", x=0.5, y=0.13, size=115, bg=G_)
    add(type="emoji", t0=T.w(10, 4), t1=T.l1(10) + 0.1, code="2705", x=0.5, y=0.22, size=110)
    add(type="card", t0=T.w(11, 4), t1=T.l1(11) + 0.1, text="نفخ الإطارات", x=0.5, y=0.13, size=100, bg=B)
    add(type="card", t0=T.w(12, 4), t1=T.l1(12) + 0.1, text="غير الشاحنة", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(13, 5), t1=T.l1(13) + 0.6, text="علبة المشروب", anchor="can", dy=-80, size=100, bg=Y_)
    return O


def sfx(T):
    return [("rumble", 0.0, -10), ("thud", T.w(0, 2), -2), ("groan", T.w(1, 1), -10), ("rumble", T.l0(2), -12),
            ("tick", T.l0(4)), ("sting", T.l0(5)), ("dig", T.w(6, 4), -6), ("buzz", T.l0(7), -8),
            ("air", T.w(8, 1), -4), ("ding", T.w(9, 2)), ("rumble", T.l0(10), -12), ("ding", T.w(10, 4)),
            ("pump", T.w(11, 2), -6), ("ding", T.w(12, 4)), ("fizz", T.w(13, 5), -8)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before the simple answer; lift as the lorry rolls out."""
    return [("muffle", T.l0(5), T.l1(5)), ("cut", T.l0(7) - 0.5, T.l0(7)), ("lift", T.l0(10), T.l1(10))]
