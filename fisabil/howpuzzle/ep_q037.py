"""FS-Q037 «لغز السرعة المتوسطة» — to the city at 30, back home at 60: what is the average speed of the trip?

Not the middle value 45. Take the distance 60 km: going takes 2 h, coming back 1 h, so 120 km in 3 h -> 40.
The trip spends more of its time at the slow speed (time-weighted mean; the harmonic mean of 30 and 60).

Visual: the car on the road (speed above it), then a side-on plan with the hour blocks: two slow (blue) hours
going, one fast (orange) hour back.
"""
import math

try:
    import kit3d as K
    import fbk as F
    import props as P
except ImportError:      # post.py imports this file outside Blender
    K = F = P = None

HIGHLIGHT = ["ثلاثين", "ستين", "المتوسطه", "الوسط", "ساعتين", "ساعه", "ثلاث", "أربعين", "البطيئه", "الرومان"]

SKY = {"bg": "grad:7fd3ff:fff4d6", "clouds": True, "sun": (0.5, -0.6, 0.7)}
BOARD = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
WARM = {"bg": "grad:fff0c8:ffd0e0", "clouds": False, "vignette": 0.25}

FACE = (math.pi / 2, 0, 0)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- the trip: to the city at 30, back at 60 ----------------
    def b0(S):
        F.trip(S, y0=-4.0, y1=7.0)
        S.n30 = F.text3d("n30", "30", (0, 0, 0), 1.3, m="navy", rot=(math.pi / 2 - 0.5, 0, 0))
        S.n60 = F.text3d("n60", "60", (0, 0, 0), 1.3, m="red", rot=(math.pi / 2 - 0.5, 0, 0))
        S.anchors.update(car=(0, 0, 2.0))

    def a0(S, u, lt, t):
        go = K.ease(K.seg(t, 0.3, T.l1(0) - 0.1))
        back = K.ease(K.seg(t, T.l0(1), T.l1(1) - 0.6))
        F.drive(S, go, back)
        p = S.car.location
        for o, show in ((S.n30, t < T.l0(1)), (S.n60, T.l0(1) <= t < T.l0(2))):
            o.location = (p.x + 1.6, p.y, 1.9)
            K.hide(o, not show)
        if t >= T.l0(2):         # the question: both speeds side by side
            S.n30.location, S.n60.location = (-2.2, -2.0, 2.6), (2.4, -2.0, 2.6)
            K.hide(S.n30, False)
            K.hide(S.n60, False)
        K.cam_orbit((0, 1.8, 0.4), 23.0, -12 + 8 * u, 42, 28)
    add(0.0, b0, a0, "trip", SKY)

    # ---------------- the usual guess: the middle of the two numbers ----------------
    def b4(S):
        K.box("axis", (0, 0, 0), (6.8, 0.2, 0.2), "ink")
        for k in range(7):
            K.box("tk%d" % k, (-3.0 + 1.0 * k, 0, 0), (0.08, 0.22, 0.5 if k % 3 == 0 else 0.3), "ink")
        F.text3d("a30", "30", (-3.0, 0, -1.3), 0.9, m="navy")
        F.text3d("a60", "60", (3.0, 0, -1.3), 0.9, m="red")
        S.mark = K.cyl("mark", (0, -0.1, 0.9), 0.45, 0.6, "yellow", rot=(0, math.pi, 0), r2=0.0, verts=3)
        S.anchors.update(mark=(0, 0, 1.8))

    def a4(S, u, lt, t):
        e = K.ease(K.seg(t, T.w(4, 3), T.w(4, 5) + 0.3))
        S.mark.location.x = -3.0 + 3.0 * e
        S.mark.data.materials[0] = K.mat("red" if t >= T.w(5, 2) else "yellow")
        K.cam_orbit((0, 0, -1.2), 17.0, -6 + 6 * u, 4, 28)
    add(T.l0(4), b4, a4, "guess", WARM)

    # ---------------- the plan: 60 km, two hours going, one hour back ----------------
    ZR = 3.6       # road height in the plan
    XS = 3.3       # half length of the road

    def b6(S):
        K.box("prd", (0, 0, ZR), (2 * XS + 0.6, 0.4, 0.5), "asphalt")
        for k in range(8):
            K.box("prl%d" % k, (-XS + 0.4 + 0.85 * k, -0.22, ZR), (0.45, 0.04, 0.07), "white")
        F.house("phome", (-XS - 1.0, 0.8, ZR + 0.25), s=0.55)
        F.town("pcity", (0, 0, 0), n=3, parent=K.empty("pcs", (XS + 1.2, 0.9, ZR + 0.25), scale=0.55))
        S.car = F.car("pcar", (-XS, -0.3, ZR + 0.25), s=0.5)
        S.dim = [K.box("dim", (0, -0.2, ZR - 0.9), (2 * XS, 0.06, 0.08), "ink")]
        S.dim += [K.box("dimt%d" % sd, (sd * XS, -0.2, ZR - 0.9), (0.08, 0.06, 0.5), "ink") for sd in (-1, 1)]
        S.d60 = F.text3d("d60", "60", (0, -0.2, ZR - 1.9), 0.8, m="ink")
        S.blocks = []
        for k in range(3):
            o = K.box("hb%d" % k, (-XS + 1.1 + 2.2 * k, -0.2, 0.0), (2.05, 0.8, 1.4), "n2" if k < 2 else "orange",
                      bevel=0.08)
            S.blocks.append(o)
        S.b40 = [F.text3d("b40%d" % k, "40", (-XS + 1.1 + 2.2 * k, -0.7, -0.28), 0.95, m="ink") for k in range(3)]
        S.spd = [F.text3d("s30a", "30", (-XS + 1.1, -0.7, -1.6), 0.7, m="navy"),
                 F.text3d("s30b", "30", (-XS + 3.3, -0.7, -1.6), 0.7, m="navy"),
                 F.text3d("s60", "60", (-XS + 5.5, -0.7, -1.6), 0.7, m="red")]
        S.arr = [P.arrow3d("arrgo", (-XS, -0.3, ZR + 1.5), (XS, -0.3, ZR + 1.5), "navy", r=0.08, head=0.4),
                 P.arrow3d("arrbk", (XS, -0.3, ZR + 2.1), (-XS, -0.3, ZR + 2.1), "red", r=0.08, head=0.4)]
        S.anchors.update(road=(0, 0, ZR + 1.0), blocks=(0, 0, 1.0), dim=(0, 0, ZR - 1.4))

    def a6(S, u, lt, t):
        show = lambda o, t0: K.hide(o, t < t0)
        for o in S.dim + [S.d60]:
            show(o, T.w(6, 2))
        go = K.ease(K.seg(t, T.l0(7), T.l1(7)))
        back = K.ease(K.seg(t, T.l0(8), T.l0(8) + 1.4))
        S.car.location.x = -XS + 2 * XS * go - 2 * XS * back
        S.car.rotation_euler.z = math.pi if back > 0 else 0.0
        hb = [T.l0(7) + 0.5 * (T.l1(7) - T.l0(7)), T.l1(7), T.l0(8) + 1.4]
        for k, o in enumerate(S.blocks):
            e = K.back_out(K.seg(t, hb[k], hb[k] + 0.35))
            o.scale = (max(e, 0.01),) * 3
            K.hide(o, e < 0.02)
            o.location.z = 0.25 * math.sin(6 * t) * (k < 2 and t >= T.w(11, 2))
        for k, o in enumerate(S.arr):
            show(o, T.w(9, 1) + 0.4 * k)
        for o in S.b40:
            show(o, T.w(10, 4))
            K.hide(o, t < T.w(10, 4) or t >= T.l0(11))
        for o in S.spd:
            show(o, T.l0(11))
        K.cam_orbit((0, 0, 1.3), 23.5, -6 + 6 * u, 6, 28)
    add(T.l0(6), b6, a6, "plan", BOARD)

    # ---------------- teaser: the Roman aqueduct ----------------
    def bt(S):
        F.valley("val")
        F.aqueduct("aq", (0, 0, 0))
        S.anchors.update(aq=(0, 0, 18.0))

    def at_(S, u, lt, t):
        K.cam_orbit((0, 0, 8.0), 74.0 - 4 * u, -24 + 10 * u, 10, 28)
    add(T.w(12, 5), bt, at_, "teaser", SKY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="إلى المدينة", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="text", t0=T.l0(1), t1=T.l0(2), text="إلى البيت", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="card", t0=T.w(2, 1), t1=T.l1(2) + 0.1, text="سرعتك المتوسطة؟", x=0.5, y=0.13, size=105, bg=W_)
    add(type="emoji", t0=T.l0(3), t1=T.l1(3) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(3, 1), t1=T.l1(3) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(4, 3), t1=T.l1(4) + 0.1, text="الوسط بين الرقمين", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="ليس الوسط", x=0.5, y=0.13, size=115, bg=W_)
    add(type="emoji", t0=T.w(5, 2), t1=T.l1(5) + 0.1, code="274c", x=0.5, y=0.24, size=130)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="ستين كيلومترا", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="ساعتين", x=0.5, y=0.13, size=120, bg=B)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="ساعة", x=0.5, y=0.13, size=120, bg=(255, 180, 90))
    add(type="card", t0=T.w(9, 1), t1=T.l1(9) + 0.1, text="ضعف المسافة في ثلاث ساعات", x=0.5, y=0.13, size=85, bg=W_)
    add(type="card", t0=T.w(10, 4), t1=T.l1(10) + 0.1, text="أربعين", x=0.5, y=0.13, size=125, bg=G_)
    add(type="emoji", t0=T.w(10, 4), t1=T.l1(10) + 0.1, code="2705", x=0.5, y=0.24, size=130)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="أكثر الوقت بالسرعة البطيئة", x=0.5, y=0.13, size=88, bg=B)
    add(type="card", t0=T.l0(12), t1=T.w(12, 5), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(12, 5), t1=T.l1(12) + 0.6, text="غدا: الماء عبر الوديان", x=0.5, y=0.14, size=95, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.3, -8), ("pop", T.w(0, 4)), ("whoosh", T.l0(1), -6), ("pop", T.w(1, 4)),
            ("pop", T.w(2, 1)), ("sting", T.l0(3)), ("pop", T.w(4, 3)), ("groan", T.w(5, 2), -10),
            ("pop", T.w(6, 2)), ("tick", T.w(7, 2), -8), ("tick", T.w(8, 2), -8), ("pop", T.w(9, 1)),
            ("ding", T.w(10, 4)), ("boing", T.w(11, 2), -8), ("ding", T.l0(12)), ("whoosh", T.w(12, 5), -6)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before 'the answer is not the middle'; lift at forty."""
    return [("muffle", T.l0(3), T.l1(3)), ("cut", T.l0(5) - 0.5, T.l0(5)), ("lift", T.l0(10), T.l1(10))]
