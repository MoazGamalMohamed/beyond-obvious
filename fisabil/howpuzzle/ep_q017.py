"""FS-Q017 «لغز الحلزون والجدار» — the snail on the wall.

A 10 m wall; the snail climbs 3 m each day and slides 2 m each night. The quick answer (10 days, at 1 m a day)
forgets the last day: after 7 full days it is at 7 m, and on the 8th day it climbs 3 m to the top before the night
comes, so it never slides again. Answer: 8 days.

The fast-forward (line 9) cuts between day and night shots, one per half-day, so the climb and the slide read.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["الحلزون", "عشرة", "أمتار", "ثلاثة", "مترين", "يوما", "مترا", "جيدا", "سبعة", "الثامن", "الأعلى",
             "الليل", "ثمانية", "الأخير", "انزلاق", "الإنترنت", "المحيطات"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
DAY = {"bg": "grad:8fd0ff:ffe6b8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
NIGHT = {"bg": "grad:0a0a2a:2a2a6a", "clouds": False, "vignette": 0.35}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
SEA = {"bg": "grad:0a3a6a:2a9ad0", "clouds": False, "vignette": 0.3}

WH = 10.0       # wall height (m = units)
SY = -0.2       # snail plane in front of the wall face (wall face at y = 0)


def snail(name, loc, s=1.0):
    e = K.empty(name, loc, scale=s)
    K.sphere(name + "_b", (0, 0, 0), 0.25, "skin2", parent=e, scale=(0.8, 0.5, 2.2))
    for sd in (-1, 1):
        K.cyl(name + "_h%d" % (sd > 0), (0.1 * sd, -0.05, 0.62), 0.03, 0.25, "skin2", parent=e, rot=(0, 0.3 * sd, 0))
        K.sphere(name + "_e%d" % (sd > 0), (0.14 * sd, -0.05, 0.76), 0.05, "black", parent=e)
    K.torus(name + "_s1", (0, -0.3, 0.05), 0.3, 0.15, "orange", parent=e, rot=(math.pi / 2, 0, 0))
    K.sphere(name + "_s2", (0, -0.4, 0.05), 0.22, "brick", parent=e, scale=(1, 0.6, 1))
    K.sphere(name + "_s3", (0, -0.5, 0.05), 0.09, "orange", parent=e)
    return e


def garden(S, night=False):
    K.box("ground", (0, 0, -0.3), (80, 80, 0.6), "weed" if night else "grass")
    K.box("wall", (0, 0.6, WH / 2), (3.2, 1.2, WH), "brick")
    K.box("cap", (0, 0.6, WH + 0.1), (3.5, 1.5, 0.2), "stone")
    for k in range(11):        # meter marks on the left of the face
        K.box("mark%d" % k, (-1.25, -0.01, k), (0.5 if k % 5 == 0 else 0.3, 0.02, 0.06), "white")
    for k, x in enumerate((-6.0, 5.5)):
        K.sphere("bush%d" % k, (x, 1.0, 0.7), 1.3, ("weed", "green")[k], scale=(1.3, 1, 0.9))
    S.sun = K.sphere("sunb", (3.6, 12.0, 11.0), 0.9, "yellow")
    S.moon = K.sphere("moonb", (-3.6, 12.0, 11.0), 0.8, "white")
    S.sn = snail("sn", (0.3, SY, 0.6), 1.6)
    S.trail = []
    S.anchors.update(top=(0, 0, WH + 0.6), sn=(0.3, SY, 1.6), base=(0, 0, 0.2))
    for k in range(11):
        S.anchors["m%d" % k] = (-1.25, 0, k)


def day_night(kind):
    """sun or moon per shot (the background look carries the sky)."""
    def f(S):
        garden(S, kind == "night")
        K.hide(S.sun, kind != "day")
        K.hide(S.moon, kind != "night")
    return f


def place(S, h, t):
    S.sn.location = (0.3 + 0.04 * math.sin(3 * t), SY, 0.6 + 0.94 * h)   # shell centre ~ at the mark


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))
    D, N = day_night("day"), day_night("night")

    def a0(S, u, lt, t):
        if t < T.l0(1):
            K.cam_path(K.seg(t, 0, T.l0(1)), P((0.3, 0, 1.6), 7, -20, 8, 28), P((0.3, 0, 2.2), 9, -12, 8, 28))
        else:
            K.cam_path(K.seg(t, T.l0(1), T.l0(2)), P((0, 0, 5.8), 19.5, -16, 6, 28), P((0, 0, 5.8), 18.5, -6, 6, 28))
        place(S, 0.0, t)
    add(0.0, D, a0, "intro", DAY)

    def a2(S, u, lt, t):
        K.cam_path(u, P((0, 0, 3.0), 12, -12, 6, 28), P((0, 0, 3.4), 12, -4, 6, 28))
        place(S, 3.0 * K.ease(K.seg(t, T.w(2, 2), T.l1(2))), t)
    add(T.l0(2), D, a2, "day1", DAY)

    def a3(S, u, lt, t):
        K.cam_path(u, P((0, 0, 3.0), 12, -4, 6, 28), P((0, 0, 2.6), 12, 6, 6, 28))
        place(S, 3.0 - 2.0 * K.ease(K.seg(t, T.w(3, 2), T.l1(3))), t)
    add(T.l0(3), N, a3, "night1", NIGHT)

    def a4(S, u, lt, t):
        K.cam_path(u, P((0, 0, 5.8), 19.5, -10, 6, 28), P((0, 0, 5.8), 18.5, 2, 6, 28))
        place(S, 1.0, t)
    add(T.l0(4), D, a4, "question", DAY)

    def ap(S, u, lt, t):
        K.cam_orbit((0, 0, 5.8), 20.5, -20 + 40 * u, 8, 28)
        place(S, 1.0, t)
    add(T.l0(5), D, ap, "pause", DARK)

    def a6(S, u, lt, t):
        K.cam_path(u, P((0, 0, 5.8), 19.5, -8, 6, 28), P((0, 0, 5.8), 18.5, 6, 6, 28))
        place(S, 0.0, t)
    add(T.l0(6), D, a6, "quick", DAY)

    # line 9: seven days and nights in fourteen cuts, then the 8th day (line 10) and the top (line 11)
    t9a, t9b = T.l0(9), T.l1(9)
    for k in range(14):
        ta = t9a + (t9b - t9a) * k / 14.0
        tb = t9a + (t9b - t9a) * (k + 1) / 14.0
        day, night = k % 2 == 0, k % 2 == 1
        d = k // 2

        def ak(S, u, lt, t, ta=ta, tb=tb, d=d, day=day):
            K.cam_path(K.seg(t, t9a, t9b), P((0, 0, 4.6), 17, -10, 6, 28), P((0, 0, 5.8), 18.5, 6, 6, 28))
            v = K.ease(K.seg(t, ta, tb))
            place(S, d + 3.0 * v if day else d + 3.0 - 2.0 * v, t)
        add(ta, D if day else N, ak, "fast%d" % k, DAY if day else NIGHT)

    def a10(S, u, lt, t):
        K.cam_path(K.seg(t, T.l0(10), T.l1(11)), P((0, 0, 6.2), 15, -8, 6, 28), P((0, 0, 7.0), 14, 6, 6, 28))
        place(S, 7.0 + 3.0 * K.ease(K.seg(t, T.w(10, 4), T.w(11, 2))), t)
        S.sn.rotation_euler = (0, 0, 0.3 * math.sin(10 * t) if t >= T.w(11, 2) else 0.0)
    add(T.l0(10), D, a10, "day8", DAY)

    def a12(S, u, lt, t):
        K.cam_path(u, P((0, 0, 5.8), 19.5, -12, 6, 28), P((0, 0, 5.8), 18.5, 4, 6, 28))
        place(S, 10.0, t)
    add(T.l0(12), D, a12, "answer", DAY)

    def bs(S):
        K.box("seabed", (0, 0, -0.3), (120, 120, 0.6), "sand")
        S.cable = K.cyl_between("cable", (-30, 4, 0.25), (30, -2, 0.25), 0.25, "black")
        for k in range(6):
            K.rock("rk%d" % k, (-8 + 3.5 * k, 2.0 + 1.5 * (k % 2), 0.3), 0.6, seed=k)
        S.fish = [K.sphere("fish%d" % k, (-4 + 2.5 * k, 0, 3 + 0.8 * (k % 2)), 0.3, ("orange", "yellow", "pink")[k % 3],
                           scale=(1.8, 0.6, 0.9)) for k in range(4)]
        S.anchors.update(cable=(0, 1.0, 1.0))

    def as_(S, u, lt, t):
        K.cam_path(u, P((0, 0, 1.0), 14, -20, 18, 28), P((0, 0, 1.0), 12, -6, 16, 28))
        for k, f in enumerate(S.fish):
            f.location = (-4 + 2.5 * k + 1.2 * t % 3, 0.5 * math.sin(t + k), 3 + 0.8 * (k % 2))
    add(T.w(15, 5), bs, as_, "teaser", SEA)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 4), text="متى يصل؟", x=0.5, y=0.12, size=125, fill=Y_)
    add(type="emoji", t0=T.w(0, 5), t1=T.l1(0) + 0.1, code="1f40c", x=0.5, y=0.22, size=140)
    add(type="card", t0=T.w(1, 3), t1=T.l1(1) + 0.1, text="10 أمتار", anchor="top", dy=-50, size=100, bg=Y_)
    add(type="card", t0=T.w(2, 4), t1=T.l1(2) + 0.1, text="3 أمتار", anchor="m3", dx=230, size=100, bg=G_)
    add(type="emoji", t0=T.l0(2), t1=T.l1(2) + 0.1, code="2600_fe0f", x=0.82, y=0.12, size=130)
    add(type="card", t0=T.w(3, 5), t1=T.l1(3) + 0.1, text="مترين", anchor="m1", dx=230, size=100, bg=R)
    add(type="emoji", t0=T.l0(3), t1=T.l1(3) + 0.1, code="1f319", x=0.82, y=0.12, size=130)
    add(type="emoji", t0=T.w(4, 3), t1=T.l1(4) + 0.1, code="2753", x=0.5, y=0.13, size=140)
    add(type="emoji", t0=T.l0(5), t1=T.l1(5) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="10 أيام", x=0.5, y=0.13, size=115, bg=W_)
    add(type="card", t0=T.w(7, 5), t1=T.l1(7) + 0.1, text="مترا كل يوم", x=0.5, y=0.13, size=105, bg=W_)
    add(type="emoji", t0=T.w(8, 1), t1=T.l1(8) + 0.1, code="1f440", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.l0(9), t1=T.w(9, 6), text="سبعة أيام", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.w(9, 6), t1=T.l1(9) + 0.1, text="7", anchor="m7", dx=230, size=110, bg=Y_)
    add(type="card", t0=T.w(10, 3), t1=T.l1(10) + 0.1, text="اليوم الثامن", x=0.5, y=0.13, size=100, bg=Y_)
    add(type="card", t0=T.w(10, 4), t1=T.w(11, 2), text="يصعد", anchor="m8", dx=230, size=100, bg=G_)
    add(type="emoji", t0=T.w(11, 2), t1=T.l1(11) + 0.1, code="1f389", anchor="top", dx=150, size=140)
    add(type="card", t0=T.w(12, 2), t1=T.l1(13) + 0.1, text="8 أيام", x=0.5, y=0.4, size=125, bg=G_)
    add(type="emoji", t0=T.w(12, 3), t1=T.l1(12) + 0.1, code="2705", x=0.8, y=0.4, size=120)
    add(type="card", t0=T.w(13, 4), t1=T.l1(13) + 0.1, text="لا انزلاق", anchor="top", dy=-60, size=100, bg=W_)
    add(type="emoji", t0=T.w(14, 0), t1=T.l1(14) + 0.1, code="1f440", x=0.5, y=0.24, size=130)
    add(type="card", t0=T.l0(15), t1=T.w(15, 5), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y_)
    add(type="emoji", t0=T.l0(15) + 0.1, t1=T.w(15, 5), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(15, 5), t1=T.l1(15) + 0.6, text="الإنترنت", x=0.5, y=0.14, size=110, bg=W_)
    add(type="emoji", t0=T.w(15, 7), t1=T.l1(15) + 0.6, code="1f310", anchor="cable", dy=-120, size=120)
    return O


def sfx(T):
    out = [("whoosh", 0.1), ("boing", T.w(0, 5)), ("riser", T.w(1, 3), -10), ("pop", T.w(2, 4)),
           ("whoosh", T.w(3, 2), -6), ("groan", T.w(3, 5), -10), ("tick", T.w(4, 3)), ("sting", T.l0(5)),
           ("stamp", T.l0(6)), ("pop", T.w(6, 2)), ("pop", T.w(7, 5)), ("boing", T.w(8, 1))]
    t9a, t9b = T.l0(9), T.l1(9)
    out += [("tick", t9a + (t9b - t9a) * k / 14.0, -8) for k in range(0, 14, 2)]
    out += [("ding", T.w(9, 6)), ("riser", T.w(10, 5), -8), ("ding", T.w(11, 2)), ("ding", T.w(12, 2)),
            ("pop", T.w(13, 4)), ("ding", T.l0(15)), ("splash", T.w(15, 5), -8)]
    return out


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled during the pause; a stop before 'watch it closely'; lifted at the top."""
    return [("muffle", T.l0(5), T.l1(5)), ("cut", T.l1(7), T.l0(8)), ("lift", T.w(11, 2), T.l1(12))]
