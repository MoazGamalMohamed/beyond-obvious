"""FS-Q052 «لغز الراهب على الجبل» — the monk who climbs one day and walks down the next.

Classic puzzle (Karl Duncker's monk problem, 1945; also in Arthur Koestler's "The Act of Creation"). A monk walks up
a mountain path from sunrise to sunset, rests on top, and next day walks down the same path from sunrise, at any
speeds, with stops. Is there a spot he passes at the same time of day on both days? Yes, always: picture two monks
starting at sunrise on the same day, one at the bottom going up and one at the top coming down, on one path; they
must meet, and where they meet is that spot. (An intermediate-value argument; the place is not known in advance.)

Mountain = cone along z, path = spiral of about two turns on its surface. Camera on -y.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
    from ep_h053 import Crane, building
except ImportError:      # post.py imports this file outside Blender
    K = PR = Crane = building = None

HIGHLIGHT = ["شروق", "الجبل", "القمة", "الغروب", "ينزل", "نفسها", "ذاتها", "مكان", "الساعة", "السرعة", "نعم", "راهبين",
             "تحت", "فوق", "يلتقيا", "يلتقيان", "موجود", "الرافعة"]

DAWN = {"bg": "grad:ff9e6e:ffe6b8", "clouds": True, "sun": (0.6, -0.5, 0.15)}
DUSK = {"bg": "grad:6a4fa8:ffb38a", "clouds": True, "sun": (-0.6, -0.5, 0.1)}
MORN = {"bg": "grad:7cc8ff:fff4d6", "clouds": True, "sun": (0.4, -0.7, 0.6)}
NIGHT = {"bg": "grad:1c1a3a:3b3470", "clouds": False, "vignette": 0.4}

R0, R1, HM = 9.0, 1.4, 9.0      # mountain base radius, top radius, height
TURNS = 2.0


def surf(s, lift=0.12):
    """point on the path at fraction s (0 bottom .. 1 top)."""
    a = -math.pi / 2 + 2 * math.pi * TURNS * s
    z = HM * s
    r = R0 + (R1 - R0) * s + lift
    return (r * math.cos(a), r * math.sin(a), z + lift * 0.3)


def mountain(S):
    K.box("ground", (0, 0, -0.3), (300, 300, 0.6), "weed")
    K.cyl("mtn", (0, 0, HM / 2), R0, HM, "stone_d", r2=R1, verts=64)
    K.cyl("snow", (0, 0, HM + 0.05), R1 + 0.02, 0.1, "white", verts=48)
    pts = [surf(k / 160.0) for k in range(161)]
    seg = [K.cyl_between("p%d" % k, pts[k], pts[k + 1], 0.16, "sand", verts=6) for k in range(160)]
    S.path = K.join(seg, "path")
    K.box("temple", (0, 0, HM + 0.6), (1.4, 1.4, 1.0), "red")
    K.cyl("roof", (0, 0, HM + 1.45), 1.1, 0.7, "gold", r2=0.05, verts=4, rot=(0, 0, math.pi / 4))
    for k in range(10):
        a = 0.6 * k + 0.3
        K.cyl("tr%d" % k, ((R0 + 3 + k % 3) * math.cos(a), (R0 + 3 + k % 3) * math.sin(a), 1.0), 0.9, 2.4, "green",
              r2=0.05, verts=10)


def place(b, s, t, walking=True, up=True):
    x, y, z = surf(s, 0.2)
    b.root.location = (x, y, z)
    x2, y2, _ = surf(min(1, s + 0.01) if up else max(0, s - 0.01), 0.2)
    b.root.rotation_euler.z = math.atan2(y2 - y, x2 - x) + math.pi / 2
    b.pose(t, hop=0.08 if walking else 0.0, arms_fwd=(0.3 * math.sin(8 * t), -0.3 * math.sin(8 * t)) if walking
           else (0, 0))


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------- day 1: sunrise at the bottom, sunset at the top ----------
    def b0(S):
        mountain(S)
        S.m = K.Bean("monk", body="orange", h=0.55, dress=True)
        S.anchors.update(top=(0, 0, HM + 2.0), base=surf(0.0))

    def a0(S, u, lt, t):
        s = K.ease(K.seg(t, 0.3, T.l1(1)))
        place(S.m, s, t, walking=0.0 < s < 1.0)
        x, y, z = surf(s)
        f = 0.15 + 0.5 * u
        K.cam_orbit((x * f, y * f, 3.5 + (z - 3.5) * f), 38.0 - 14 * u, -10 + 40 * u, 12, 28)
        return {"bg": "grad:ff9e6e:ffe6b8" if t < T.l0(1) else "grad:8a5fb0:ffb38a"}
    add(0.0, b0, a0, "day1", DAWN)

    # ---------- day 2: down the same path, fast, slow, a rest ----------
    def b1(S):
        mountain(S)
        S.m = K.Bean("monk", body="orange", h=0.55, dress=True)
        S.bench = K.box("rest", surf(0.45, 0.6), (0.8, 0.4, 0.3), "wood")

    def a1(S, u, lt, t):
        # fast at first, slow, a stop on the bench, then on again
        k = K.seg(t, T.l0(2), T.l1(3))
        s = 1.0 - (0.55 * K.seg(k, 0.0, 0.35) / 1.0 + 0.0)
        if k > 0.35:
            s = 0.45 if k < 0.7 else 0.45 - 0.45 * K.seg(k, 0.7, 1.0)
        place(S.m, s, t, walking=not (0.35 < k < 0.7), up=False)
        x, y, z = surf(s)
        K.cam_orbit((x * 0.6, y * 0.6, z + 1.0), 16.0, 30 * u + math.degrees(math.atan2(y, x)) / 4, 14, 28)
    add(T.l0(2), b1, a1, "day2", MORN)

    # ---------- the question: one spot, the same hour, both days? ----------
    def b2(S):
        mountain(S)
        S.ring = K.torus("spot", surf(0.38, 0.1), 0.7, 0.08, "yellow", seg=24, rseg=6)
        S.anchors.update(spot=surf(0.38, 1.0))

    def a2(S, u, lt, t):
        S.ring.scale = [1 + 0.15 * math.sin(6 * t)] * 3
        x, y, z = surf(0.38)
        K.cam_orbit((x * 0.6, y * 0.6, z), 20.0, math.degrees(math.atan2(y, x)) + 80 - 10 * u, 18, 28)
        return {"bg": "grad:1c1a3a:3b3470"} if t >= T.l0(5) else {}
    add(T.l0(4), b2, a2, "spot", MORN)

    # ---------- most people: it depends on speed. The answer: yes, always ----------
    def b3(S):
        mountain(S)
        S.m = K.Bean("monk", body="orange", h=0.55, dress=True)
        S.anchors.update(monk=surf(0.6, 1.4))

    def a3(S, u, lt, t):
        s = 0.6 + 0.1 * math.sin(t)
        place(S.m, s, t)
        S.m.pose(t, brow=-0.6 if t < T.l0(7) else 0.8, mouth=0.4 if t >= T.l0(7) else 0.0, arms=(0.9, 0.9) if t >= T.l0(7) else (0.25, 0.25))
        x, y, z = surf(s)
        yaw = math.degrees(math.atan2(y, x)) + 90
        S.m.root.rotation_euler.z = math.radians(yaw)
        K.cam_orbit((x, y, z + 0.4), 5.0, yaw, 8, 30)
    add(T.l0(6), b3, a3, "guess", MORN)

    # ---------- two monks on the same morning: one up, one down; they must meet ----------
    MEET = 0.42

    def b4(S):
        mountain(S)
        S.a = K.Bean("up", body="orange", h=0.85, dress=True)
        S.b = K.Bean("down", body="purple", h=0.85, dress=True)
        S.flash = K.torus("meet", surf(MEET, 0.1), 1.1, 0.12, "yellow", seg=24, rseg=6)
        S.anchors.update(up=surf(0.05, 1.6), down=surf(0.95, 1.8), meet=surf(MEET, 1.6))

    def a4(S, u, lt, t):
        k = K.ease(K.seg(t, T.l0(9), T.l1(10)))
        sa = MEET * k
        sb = 1 - (1 - MEET) * k
        if k >= 1:
            sa, sb = MEET - 0.004, MEET + 0.004
        place(S.a, sa, t, walking=k < 1, up=True)
        place(S.b, sb, t, walking=k < 1, up=False)
        K.hide(S.flash, t < T.l1(10) - 0.3)
        S.flash.scale = [1 + 0.2 * math.sin(8 * t)] * 3
        K.cam_orbit((0, 0, 4.0), 34.0 - 4 * u, -30 + 20 * u, 22, 28)
    add(T.l0(8), b4, a4, "two", DAWN)

    # ---------- the meeting place: same spot, same hour; we know it exists ----------
    def b5(S):
        mountain(S)
        S.a = K.Bean("up", body="orange", h=0.55, dress=True)
        S.b = K.Bean("down", body="purple", h=0.55, dress=True)
        S.flash = K.torus("meet", surf(MEET, 0.1), 0.9, 0.1, "yellow", seg=24, rseg=6)
        S.anchors.update(meet=surf(MEET, 1.8))

    def a5(S, u, lt, t):
        place(S.a, MEET - 0.004, t, walking=False, up=True)
        place(S.b, MEET + 0.004, t, walking=False, up=False)
        S.a.pose(t, arms=(1.2, 0.3), mouth=0.3)
        S.b.pose(t, arms=(0.3, 1.2), mouth=0.3)
        x, y, z = surf(MEET)
        K.cam_orbit((x, y, z + 0.4), 7.0 + 8 * u, math.degrees(math.atan2(y, x)) + 90 + 20 * u, 10 + 10 * u, 30)
    add(T.l0(11), b5, a5, "meet", DAWN)

    # ---------- teaser: the crane that lifts itself ----------
    def b6(S):
        K.box("ground", (0, 0, -0.3), (400, 400, 0.6), "asphalt")
        building("bld", 14, loc=(-5.0, 0.5, 0))
        S.cr = Crane("cr", n=9, loc=(0.6, -3.6, 0))
        S.anchors.update(top=(0.6, -3.6, 21.0))

    def a6(S, u, lt, t):
        S.cr.set(SEC6 * K.ease(K.seg(t, T.l0(13) + 0.5, T.l1(13))), hook_x=6.0, hook_dz=-3.0)
        K.cam_orbit((0.0, -3.0, 16.0), 26.0, -24 + 14 * u, 4, 28)
    SEC6 = 2.0
    add(T.l0(13), b6, a6, "tease", MORN)
    return L


def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="عند شروق الشمس", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="card", t0=T.w(1, 7), t1=T.l1(1) + 0.1, text="مع الغروب", anchor="top", dy=-60, size=100, bg=W_)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="الصباح التالي", x=0.5, y=0.13, size=100, bg=Y_)
    add(type="card", t0=T.w(2, 6), t1=T.l1(2) + 0.1, text="الطريق نفسها", x=0.5, y=0.21, size=95, bg=W_)
    add(type="card", t0=T.w(3, 4), t1=T.l1(3) + 0.1, text="يتمهل", x=0.5, y=0.13, size=110, bg=B)
    add(type="card", t0=T.w(3, 6), t1=T.l1(3) + 0.1, text="يستريح", x=0.5, y=0.21, size=105, bg=G_)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="مكان", anchor="spot", dy=-60, size=105, bg=Y_)
    add(type="card", t0=T.w(4, 7), t1=T.l1(4) + 0.1, text="في الساعة ذاتها", x=0.5, y=0.21, size=95, bg=W_)
    add(type="card", t0=T.w(4, 5), t1=T.l1(4) + 0.1, text="في اليومين", x=0.5, y=0.13, size=95, bg=W_)
    add(type="emoji", t0=T.l0(5), t1=T.l1(5) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(6, 6), t1=T.l1(6) + 0.1, text="بالسرعة", anchor="monk", dy=-80, size=105, bg=R)
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="نعم", x=0.5, y=0.13, size=130, bg=G_)
    add(type="emoji", t0=T.w(7, 2), t1=T.l1(7) + 0.1, code="2705", x=0.5, y=0.22, size=110)
    add(type="card", t0=T.w(8, 1), t1=T.l1(8) + 0.1, text="راهبين", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(9, 0), t1=T.l1(10) + 0.1, text="الأول", anchor="up", dy=-50, size=90, bg=(255, 170, 80))
    add(type="card", t0=T.w(9, 4), t1=T.l1(10) + 0.1, text="الثاني", anchor="down", dy=-50, size=90, bg=(200, 160, 255))
    add(type="card", t0=T.w(10, 7), t1=T.l1(10) + 0.1, text="يلتقيا", anchor="meet", dy=-70, size=105, bg=G_)
    add(type="card", t0=T.w(11, 7), t1=T.l1(11) + 0.1, text="الساعة ذاتها", x=0.5, y=0.13, size=100, bg=Y_)
    add(type="card", t0=T.w(12, 9), t1=T.l1(12) + 0.1, text="موجود", x=0.5, y=0.13, size=115, bg=G_)
    add(type="card", t0=T.w(13, 4), t1=T.l1(13) + 0.6, text="ترفع نفسها", anchor="top", dy=-80, size=100, bg=Y_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -10), ("pop", T.w(1, 7)), ("whoosh", T.l0(2), -8), ("pop", T.w(3, 4)),
            ("pop", T.w(3, 6)), ("tick", T.l0(4)), ("pop", T.w(4, 2)), ("sting", T.l0(5)), ("groan", T.w(6, 6), -10),
            ("ding", T.w(7, 2)), ("pop", T.w(8, 1)), ("whoosh", T.l0(9), -8), ("ding", T.w(10, 7)),
            ("ding", T.w(11, 7)), ("ding", T.w(12, 9)), ("clang", T.w(13, 4), -6)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before 'yes'; lift when the two monks meet."""
    return [("muffle", T.l0(5), T.l1(5)), ("cut", T.l0(7) - 0.5, T.l0(7)), ("lift", T.l0(10), T.l1(11))]
