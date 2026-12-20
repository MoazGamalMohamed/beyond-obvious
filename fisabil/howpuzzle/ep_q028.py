"""FS-Q028 «لغز العداء الثاني» — in a race you overtake the runner in second place. What is your place now?

Quick answer "first" is wrong: you took the place of the runner you passed, so you are second; the leader is
still ahead and the runner you passed drops to third. To be first you must pass the first.

Scene: a running track along +x, three runners (leader, second, you in yellow with a cap) plus the rest.
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["السباق", "الثاني", "سبقت", "مركزك", "الأول", "مكانه", "أمامك", "الثالث", "تسبق", "السهل", "سحاب"]

DAY = {"bg": "grad:9ad8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
SOFT = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}

LANES = (-1.5, 0.0, 1.5, 3.0)


def track(S):
    K.box("track", (20, 0, -0.1), (120, 9, 0.2), "brick")
    K.box("grass", (20, 12, -0.15), (120, 15, 0.2), "grass")
    K.box("grass2", (20, -12, -0.15), (120, 15, 0.2), "grass")
    for k in range(6):
        K.box("lane%d" % k, (20, -3.75 + 1.5 * k, 0.01), (120, 0.08, 0.02), "white")
    K.box("finish", (34, 0, 0.012), (0.6, 9, 0.02), "white")
    for k in range(10):
        K.box("chk%d" % k, (34, -4.05 + 0.9 * k, 0.02), (0.3, 0.45, 0.02), "ink")
    for sd in (-1, 1):
        K.cyl("fpost%d" % sd, (34, 4.7 * sd, 1.6), 0.1, 3.2, "white")
    K.box("fbanner", (34, 0, 3.1), (0.2, 9.6, 0.7), "red")
    for k in range(14):
        K.box("crowd%d" % k, (2.6 * k - 6, 9.0, 1.0), (2.2, 2.0, 2.0), ("blue", "yellow", "pink", "teal")[k % 4])


def runners(S):
    S.lead = K.Bean("lead", (0, LANES[0], 0), body="red", h=1.0, rot=math.radians(90))
    S.sec = K.Bean("sec", (0, LANES[1], 0), body="blue", h=1.0, rot=math.radians(90))
    S.you = K.Bean("you", (0, LANES[2], 0), body="yellow", h=1.0, hat="cap", rot=math.radians(90))
    S.back = K.Bean("back", (0, LANES[3], 0), body="purple", h=1.0, rot=math.radians(90))


def place(S, t, xs):
    for b, x in zip((S.lead, S.sec, S.you, S.back), xs):
        b.root.location.x = x
        b.pose(t, hop=0.35, lean=0.25, arms=(0.4, 0.4), arms_fwd=(0.6 * math.sin(9 * t), -0.6 * math.sin(9 * t)))
    S.anchors.update(lead=(xs[0], LANES[0], 2.0), sec=(xs[1], LANES[1], 2.0), you=(xs[2], LANES[2], 2.0))


def zipper(S, loc=(0, 0, 0), n=26, pitch=0.24):
    """teaser + FS-H029: two tapes of teeth; below the slider they interlock, above it they open in a V."""
    g = K.empty("zip", loc)
    S.zt = []
    for k in range(n):
        for sd in (-1, 1):
            z = k * pitch + (pitch / 2 if sd > 0 else 0.0)
            t_ = K.empty("zt%d_%d" % (k, sd), (0, 0, z), parent=g)
            K.box("ztb%d_%d" % (k, sd), (0.12 * sd, 0, 0), (0.34, 0.14, 0.13), "gold", parent=t_)
            K.box("ztp%d_%d" % (k, sd), (0.55 * sd, 0.03, 0), (0.6, 0.06, pitch + 0.01), "navy" if sd < 0 else
                  "teal", parent=t_)
            S.zt.append((t_, sd, z))
    S.slider = K.empty("slider", (0, -0.12, 0), parent=g)
    K.poly_prism("sl_body", [(-0.42, 0.25), (0.42, 0.25), (0.26, -0.45), (-0.26, -0.45)], 0.3, "metal",
                 parent=S.slider)
    K.box("sl_tab", (0, -0.2, -0.75), (0.22, 0.06, 0.7), "metal", parent=S.slider)
    S.zip = g
    return g


def set_zip(S, s, spread=0.35):
    """s = slider height; teeth above it open into a V."""
    S.slider.location.z = s
    for t_, sd, z in S.zt:
        d = max(0.0, z - s)
        t_.location.x = sd * spread * d
        t_.rotation_euler = (0, -sd * min(0.35, 0.25 * d), 0)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b0(S):
        track(S)
        runners(S)

    def a0(S, u, lt, t):
        v = 3.0
        base = v * t * 0.6 - 4.0
        ta, tb = T.l0(2) + 0.2, T.l1(2)
        f = K.ease(K.seg(t, ta, tb))
        you = base - 2.0 + 3.4 * f
        place(S, t, (base + 3.0, base, you, base - 4.0))
        cx = base + 0.4
        if t < T.l0(1):
            K.cam_orbit((cx + 0.6, 0.3, 0.9), 15.0, -24, 12, 28)
        else:
            K.cam_orbit((cx + 0.4, 0.6, 0.9), 12.5, -12, 14, 28)
    add(0.0, b0, a0, "race", DAY)

    def ap(S, u, lt, t):
        base = 6.0
        place(S, 0.0, (base + 4.2, base, base + 1.8, base - 4.0))
        K.cam_orbit((base + 0.6, 0.3, 0.9), 12.0, -20 + 6 * u, 10, 28)
    add(T.l0(4), b0, ap, "pause", DARK)

    # ---------------- the answer: you are second ----------------
    def b1(S):
        track(S)
        runners(S)

    def a1(S, u, lt, t):
        base = 6.0 + 1.0 * lt
        place(S, t, (base + 3.4, base - 0.8 * K.seg(t, T.l0(9), T.l1(9)), base + 1.5, base - 4.0))
        if t < T.l0(10):
            K.cam_orbit((base + 1.6, 0.2, 1.0), 18.0, -8, 14, 28)
        else:
            f = K.ease(K.seg(t, T.l0(10), T.l1(10)))
            K.cam_orbit((base + 1.6 + 0.4 * f, 0.2, 1.0), 18.0, -8 + 4 * f, 14, 28)
    add(T.l0(5), b1, a1, "places", SOFT)

    # ---------------- the shortcut in our heads ----------------
    def b2(S):
        K.box("floor", (0, 0, -0.1), (30, 30, 0.2), "cream")
        S.head = K.Bean("thinker", (0, 0, 0), body="teal", h=1.6, rot=0.0)
        S.sign = K.empty("sign", (1.9, 0.3, 0))
        K.cyl("sign_p", (0, 0, 1.2), 0.06, 2.4, "wood_d", parent=S.sign)
        K.box("sign_b", (0, 0, 2.5), (1.4, 0.12, 0.9), "red", parent=S.sign, bevel=0.05)
        S.anchors.update(head=(0, 0, 3.4))

    def a2(S, u, lt, t):
        S.head.pose(t, brow=0.8, mouth=0.4, look=(0.3, 0.6))
        S.sign.rotation_euler = (0, 0, 0.3 * math.sin(3 * t))
        K.cam_orbit((0, 0, 1.8), 8.5, -12 + 10 * u, 8, 28)
    add(T.l0(11), b2, a2, "brain", SOFT)

    # ---------------- teaser: the zipper ----------------
    def bt(S):
        zipper(S, (0, 0, -3.0))
        S.anchors.update(zip=(0, 0, 3.6))

    def at(S, u, lt, t):
        set_zip(S, 6.2 * K.ease(K.seg(lt, 0.2, 2.0)))
        K.cam_orbit((0, 0, 0.0), 9.0, -14 + 8 * u, 6, 28)
    add(T.w(12, 4), bt, at, "teaser", DAY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="السباق", x=0.5, y=0.12, size=130, fill=Y_)
    add(type="card", t0=0.4, t1=T.l1(0) + 0.1, text="أنت", anchor="you", dy=-60, size=100, bg=Y_)
    add(type="card", t0=T.w(1, 1), t1=T.l1(2) + 0.1, text="الثاني", anchor="sec", dy=-60, size=95, bg=W_)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="سبقت الثاني", x=0.5, y=0.13, size=105, bg=Y_)
    add(type="card", t0=T.w(3, 1), t1=T.l1(3) + 0.1, text="مركزك الآن؟", x=0.5, y=0.13, size=110, bg=W_)
    add(type="emoji", t0=T.l0(4), t1=T.l1(4) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="الأول؟", x=0.5, y=0.13, size=125, bg=R)
    add(type="emoji", t0=T.l0(6), t1=T.w(6, 1), code="274c", x=0.5, y=0.13, size=130)
    add(type="card", t0=T.w(6, 1), t1=T.l1(9) + 0.1, text="2", anchor="you", dy=-170, size=130, bg=G_)
    add(type="card", t0=T.w(8, 1), t1=T.l1(9) + 0.1, text="1", anchor="lead", dy=-70, size=130, bg=Y_)
    add(type="card", t0=T.w(9, 3), t1=T.l1(9) + 0.1, text="3", anchor="sec", dy=-70, size=130, bg=W_)
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="في مكان الثاني", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.w(10, 3), t1=T.l1(10) + 0.1, text="تسبق الأول", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="الجواب السهل", x=0.5, y=0.13, size=105, bg=R)
    add(type="card", t0=T.l0(12), t1=T.w(12, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(12, 4), t1=T.l1(12) + 0.6, text="غدا: سحاب الملابس", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -8), ("pop", T.w(0, 1)), ("pop", T.w(1, 1)), ("whoosh", T.l0(2) + 0.2, -6),
            ("pop", T.w(3, 1)), ("sting", T.l0(4)), ("stamp", T.l0(5)), ("groan", T.l0(6), -10), ("ding", T.w(6, 1)),
            ("pop", T.w(7, 2)), ("pop", T.w(8, 1)), ("pop", T.w(9, 3)), ("ding", T.w(10, 3)), ("boing", T.l0(11), -8),
            ("ding", T.l0(12)), ("whoosh", T.w(12, 4), -6)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before 'your place is second'; lift on the rule."""
    return [("muffle", T.l0(4), T.l1(4)), ("cut", T.l1(5), T.l0(6)), ("lift", T.l0(10), T.l1(10))]
