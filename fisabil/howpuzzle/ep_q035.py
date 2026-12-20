"""FS-Q035 «لغز دقات الساعة» — six strikes take five seconds; how long for the twelve strikes of midnight?

Time runs only between strikes: 6 strikes leave 5 gaps, so each gap is 1 s; 12 strikes leave 11 gaps -> 11 s
(the usual answer is 10 s, from doubling). Same "fence-post" counting as posts and the spaces between them.

Wall clock above a time strip: each strike is a gold dot, each gap a bar between two dots.
"""
import math

try:
    import kit3d as K
    import fbk as F
    from ep_h022 import clock, set_hands
except ImportError:      # post.py imports this file outside Blender
    K = F = None

HIGHLIGHT = ["ست", "خمس", "منتصف", "عشر", "بين", "فجوات", "ثانيه", "إحدى", "الفجوات", "النخله"]

WARM = {"bg": "grad:fff0c8:ffd0e0", "clouds": False, "vignette": 0.25}
SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
NIGHT = {"bg": "grad:2a2f6e:0d1030", "clouds": False, "vignette": 0.35}
SEA = {"bg": "grad:66c6ff:e8f8ff", "clouds": True, "sun": (0.4, -0.7, 0.6), "vignette": 0.15}

SP = 0.84
ZS = -4.6       # strip height


def xs(n, k):
    return (k - (n - 1) / 2) * SP


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def scene(S):
        clock(S, r=2.6)
        K.box("strip", (0, 0.25, ZS), (12 * SP + 0.6, 0.2, 0.5), "navy", bevel=0.05)
        S.dots = [K.sphere("dot%d" % k, (0, -0.1, ZS), 0.26, "gold", seg=16, rings=10) for k in range(12)]
        S.gaps = [K.box("gap%d" % k, (0, -0.05, ZS), (SP - 0.5, 0.12, 0.24), "pink") for k in range(11)]
        S.rings = [K.torus("ring%d" % k, (0, 0.3, 0), 2.9, 0.06, "yellow", rot=(math.pi / 2, 0, 0), seg=48, rseg=6)
                   for k in range(2)]
        S.anchors.update(strip=(0, 0, ZS + 0.6), clock=(0, 0, 3.4))

    def strip(S, n, lit_dots, lit_gaps, t=0.0, blink=False):
        for k, d in enumerate(S.dots):
            K.hide(d, k >= n or k >= lit_dots)
            d.location = (xs(n, k), -0.1, ZS)
        for k, g in enumerate(S.gaps):
            on = k < n - 1 and k < lit_gaps
            K.hide(g, not on)
            g.location = (xs(n, k) + SP / 2, -0.05, ZS)
            s = 1.0 + (0.25 * max(0.0, math.sin(8 * t - k)) if blink else 0.0)
            g.scale = (1, 1, s)

    def chime(S, t, times):
        """rings pulse out of the clock at each strike time."""
        last = max([x for x in times if x <= t], default=None)
        for k, r in enumerate(S.rings):
            if last is None:
                K.hide(r, True)
                continue
            ph = (t - last) / 0.9 + 0.35 * k
            K.hide(r, ph > 1.0)
            s = 1.0 + 0.5 * ph
            r.scale = (s, s, s)

    def a0(S, u, lt, t):
        set_hands(S, 6.0)
        t0, t1 = 0.15, T.l1(0) - 0.2
        times = [t0 + (t1 - t0) * k / 5 for k in range(6)]
        n = sum(1 for x in times if x <= t)
        chime(S, t, times)
        strip(S, 6, n, 0)
        if t >= T.l0(1):
            set_hands(S, 12.0 * K.ease(K.seg(t, T.l0(1), T.w(1, 4))) + 6.0 * (1 - K.ease(K.seg(t, T.l0(1), T.w(1, 4)))))
        K.cam_orbit((0, 0, -0.6), 22.0 - 1.0 * u, -10 + 8 * u, 4, 28)
    add(0.0, scene, a0, "six", WARM)

    def ap(S, u, lt, t):
        set_hands(S, 12.0)
        chime(S, t, [])
        strip(S, 6, 6, 0)
        K.cam_orbit((0, 0, -0.6), 22.0, -28 + 56 * u, 10, 28)
    add(T.l0(2), scene, ap, "pause", DARK)

    def a1(S, u, lt, t):
        set_hands(S, 6.0)
        chime(S, t, [])
        g = 5 if t >= T.l0(5) else 0
        if t >= T.w(5, 3):
            g = min(5, int((t - T.w(5, 3)) / 0.25) + 1)
        strip(S, 6, 6, g, t, blink=t >= T.l0(6))
        K.cam_orbit((0, 0, -1.4), 19.5, -6 + 6 * u, 4, 28)
    add(T.l0(3), scene, a1, "gaps6", SOFT)

    def a2(S, u, lt, t):
        set_hands(S, 12.0)
        t0 = T.l0(7)
        times = [t0 + 0.28 * k for k in range(12)]
        n = sum(1 for x in times if x <= t)
        chime(S, t, times)
        g = 0 if t < T.w(7, 4) else min(11, int((t - T.w(7, 4)) / 0.12) + 1)
        strip(S, 12, n, g, t, blink=t >= T.l0(9))
        K.cam_orbit((0, 0, -0.8), 25.0 - 1.0 * u, -6 + 6 * u, 4, 28)
    add(T.l0(7), scene, a2, "twelve", NIGHT)

    # ---------------- teaser: the Palm island ----------------
    def bt(S):
        K.box("sea", (0, 0, -0.3), (400, 400, 0.1), "water")
        S.isl = F.palm_island("palm", s=1.0)
        S.anchors.update(isl=(0, 0, 2.0))

    def at_(S, u, lt, t):
        K.cam_orbit((0, 0.5, 0), 50.0 - 3 * u, -10 + 14 * u, 58, 28)
    add(T.w(10, 4), bt, at_, "teaser", SEA)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="ست دقات في خمس ثوان", x=0.5, y=0.12, size=100, fill=Y_)
    add(type="card", t0=T.w(1, 3), t1=T.l1(1) + 0.1, text="منتصف الليل؟", x=0.5, y=0.13, size=110, bg=W_)
    add(type="emoji", t0=T.l0(2), t1=T.l1(2) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(2, 2), t1=T.l1(2) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(3, 3), t1=T.l1(4) + 0.1, text="عشر ثوان", x=0.5, y=0.13, size=115, bg=W_)
    add(type="emoji", t0=T.l0(4), t1=T.l1(4) + 0.1, code="274c", x=0.5, y=0.24, size=130)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="خمس فجوات", anchor="strip", dy=-140, size=105, bg=(255, 150, 200))
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="كل فجوة ثانية", anchor="strip", dy=-140, size=100, bg=Y_)
    add(type="card", t0=T.w(7, 4), t1=T.l1(7) + 0.1, text="إحدى عشرة فجوة", x=0.5, y=0.13, size=95, bg=(255, 150, 200))
    add(type="card", t0=T.w(8, 1), t1=T.l1(8) + 0.1, text="إحدى عشرة ثانية", x=0.5, y=0.13, size=95, bg=G_)
    add(type="emoji", t0=T.w(8, 1), t1=T.l1(8) + 0.1, code="2705", x=0.5, y=0.24, size=130)
    add(type="card", t0=T.w(9, 2), t1=T.l1(9) + 0.1, text="انتبه إلى الفجوات", x=0.5, y=0.13, size=95, bg=W_)
    add(type="card", t0=T.l0(10), t1=T.w(10, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(10, 4), t1=T.l1(10) + 0.6, text="غدا: جزيرة النخلة", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    t0, t1 = 0.15, T.l1(0) - 0.2
    out = [("ding", t0 + (t1 - t0) * k / 5, -6) for k in range(6)]
    out += [("pop", T.w(1, 3)), ("sting", T.l0(2)), ("stamp", T.l0(3)), ("groan", T.l0(4), -10)]
    out += [("tick", T.w(5, 3) + 0.25 * k, -8) for k in range(5)]
    out += [("ding", T.l0(7) + 0.28 * k, -10) for k in range(12)]
    out += [("ding", T.w(8, 1)), ("pop", T.w(9, 2)), ("ding", T.l0(10)), ("whoosh", T.w(10, 4), -6)]
    return out


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before 'time passes between the strikes'; quiet under the twelve
    chimes; lift at the answer."""
    return [("muffle", T.l0(2), T.l1(2)), ("cut", T.l0(4) - 0.5, T.l0(4)), ("muffle", T.l0(7), T.l1(7)),
            ("lift", T.l0(8), T.l1(8))]
