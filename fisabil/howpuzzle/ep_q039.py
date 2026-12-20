"""FS-Q039 «لغز الخزائن المئة» — 100 closed lockers, 100 students; student k toggles every k-th locker.

Locker n is toggled once for every divisor of n. Divisors come in pairs (d, n/d), so the count is even and the
locker ends closed, except when n is a perfect square (d = n/d once): an odd count, so it ends open.
Squares up to 100: 1, 4, 9, ..., 100 -> 10 lockers stay open.

Front view of a wall of 10 x 10 lockers (numbered left to right, top to bottom), camera on -y.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["مغلقه", "الأول", "الثاني", "الثالث", "المفتوحه", "النصف", "عشر", "السادسه", "أربعه", "أزواجا",
             "التسعه", "ثلاثه", "مفتوحه", "عشره", "النفاث"]

HALL = {"bg": "grad:ffe9c4:c9e6ff", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:1a1030:3a2060", "clouds": False, "vignette": 0.4}
SKY = {"bg": "grad:9ad8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}

LW, LH = 0.9, 1.45          # locker cell width / height
COLS = ("blue", "teal", "purple", "n2", "orange")
OPEN_DEG = 105.0
FLIP = 0.28                 # seconds a door takes to swing


def cell(n):
    r, c = (n - 1) // 10, (n - 1) % 10
    return (-4.5 * LW + (c + 0.5) * LW, 0.0, 9.6 * LH - (r + 0.5) * LH)


def wall(S):
    K.box("back", (0, 0.35, 5 * LH - 0.4 * LH), (10 * LW + 0.4, 0.5, 10 * LH + 0.4), "navy")
    K.box("floor", (0, -3.0, -0.6), (30, 12, 0.4), "stone")
    frame = []
    for k in range(11):
        frame.append(K.box("fv%d" % k, (-4.5 * LW + k * LW, 0.0, 4.6 * LH), (0.06, 0.6, 10 * LH), "grey"))
        frame.append(K.box("fh%d" % k, (0, 0.0, 9.6 * LH - k * LH), (10 * LW, 0.6, 0.06), "grey"))
    K.join(frame, "frame")
    S.hinge, S.glow = {}, {}
    for n in range(1, 101):
        x, y, z = cell(n)
        h = K.empty("h%d" % n, (x - LW / 2 + 0.05, -0.32, z))
        col = COLS[(n * 7) % len(COLS)]
        door = [K.box("d%d" % n, (LW / 2 - 0.05, 0, 0), (LW - 0.12, 0.05, LH - 0.12), col, parent=h),
                K.box("dv%d" % n, (LW / 2 - 0.05, -0.03, 0.42 * LH), (0.5 * LW, 0.02, 0.05), "ink", parent=h),
                K.box("dk%d" % n, (LW - 0.22, -0.05, 0.0), (0.06, 0.06, 0.18), "gold", parent=h)]
        K.join(door, "door%d" % n)
        S.hinge[n] = h
        S.glow[n] = K.box("g%d" % n, (x, 0.05, z), (LW - 0.2, 0.1, LH - 0.2), "yellow")
    S.anchors.update(wall=(0, 0, 10.5 * LH), l6=cell(6), l9=cell(9))


def toggle_times(T):
    """time at which student k reaches locker n."""
    spans = {1: (T.w(2, 1), T.l1(2)), 2: (T.w(3, 1), T.l1(3)), 3: (T.w(4, 2), T.w(4, 6))}
    t4a, t4b = T.l0(5), T.l1(5)

    def tk(k, n):
        if k in spans:
            a, b = spans[k]
        else:
            a = t4a + (t4b - t4a) * (k - 4) / 97.0
            b = a + (t4b - t4a) / 97.0
        return a + (b - a) * (n - 1) / 100.0
    return {n: [tk(k, n) for k in range(1, n + 1) if n % k == 0] for n in range(1, 101)}


def door_open(times, t):
    """0 closed .. 1 open, swinging smoothly after each toggle."""
    done = [x for x in times if x <= t]
    cnt = len(done)
    if cnt == 0:
        return 0.0
    f = K.ease(K.clamp((t - done[-1]) / FLIP))
    now, before = cnt % 2, (cnt - 1) % 2
    return before + (now - before) * f


def set_doors(S, TT, t, final=False):
    for n, h in S.hinge.items():
        o = (1.0 if int(math.isqrt(n)) ** 2 == n else 0.0) if final else door_open(TT[n], t)
        h.rotation_euler = (0, 0, -math.radians(OPEN_DEG) * o)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))
    TT = toggle_times(T)
    FIN = T.l0(9)

    def bw(S):
        wall(S)
        S.kid = K.Bean("kid", (0, -2.2, -0.4), body="orange", h=1.3, rot=0.0)

    def aw(S, u, lt, t):
        set_doors(S, TT, t, final=t >= FIN)
        sq = t >= T.w(9, 1)
        for n, g in S.glow.items():
            K.hide(g, not (sq and int(math.isqrt(n)) ** 2 == n))
        # the walking student follows the wave of doors
        if T.l0(2) <= t < T.l1(5):
            for k, (a, b) in ((1, (T.w(2, 1), T.l1(2))), (2, (T.w(3, 1), T.l1(3))), (3, (T.w(4, 2), T.w(4, 6)))):
                if a <= t <= b + 0.3:
                    f = K.seg(t, a, b)
                    S.kid.root.location = (-4.5 * LW + 9 * LW * f, -2.2, -0.4)
            S.kid.pose(t, hop=0.15, arms=(0.6, 0.6))
        else:
            S.kid.root.location = (-3.2, -2.2, -0.4)
            S.kid.pose(t, arms=(0.3, 0.3), brow=0.6 if t > T.l0(6) else 0.0)
        if t < T.l0(1):
            K.cam_orbit((0, 0, 6.0), 28.0 - 1.0 * u, -8 + 4 * u, 6, 28)
        else:
            K.cam_orbit((0, 0, 6.0), 27.0, -4 + 6 * K.seg(t, T.l0(1), T.l1(8)), 5, 28)
    add(0.0, bw, aw, "wall", HALL)

    # ---------------- locker six: four students, locker nine: three ----------------
    def bz(S):
        wall(S)
        S.count = [K.sphere("cnt%d" % k, (0, 0, 0), 0.16, "lime", seg=12, rings=8) for k in range(4)]

    def az(S, u, lt, t):
        set_doors(S, TT, 0.0)
        for g in S.glow.values():
            K.hide(g, True)
        n = 6 if t < T.l0(13) else 9
        divs = [d for d in range(1, n + 1) if n % d == 0]
        t0, t1 = (T.w(10, 3), T.l1(10)) if n == 6 else (T.w(13, 1), T.l1(13))
        shown = sum(1 for k in range(len(divs)) if t >= t0 + (t1 - t0) * k / len(divs))
        x, y, z = cell(n)
        for k, s in enumerate(S.count):
            K.hide(s, k >= shown)
            s.location = (x - 0.3 + 0.2 * k, -0.6, z + 0.55)
        # the door swings once per student, so it ends closed for six and open for nine
        o = (shown % 2)
        S.hinge[n].rotation_euler = (0, 0, -math.radians(OPEN_DEG) * o)
        K.hide(S.glow[n], not (n == 9 and t >= T.l0(14)))
        K.cam_orbit((x, 0, z - 0.2), 6.5 - 0.6 * u, -14 + 6 * u, 6, 28)
    add(T.l0(10), bz, az, "six", HALL)

    # ---------------- the ten squares stay open ----------------
    def bq(S):
        wall(S)

    def aq(S, u, lt, t):
        set_doors(S, TT, 0.0, final=True)
        for n, g in S.glow.items():
            K.hide(g, not int(math.isqrt(n)) ** 2 == n)
        K.cam_orbit((0, 0, 6.0), 27.0 - 1.0 * u, 5 - 8 * u, 6, 28)
    add(T.l0(15), bq, aq, "squares", DARK)

    # ---------------- teaser: a jet engine ----------------
    def bt(S):
        S.eng = jet_teaser("eng", (0, 0, 0))

    def at(S, u, lt, t):
        S.eng["fan"].rotation_euler = (0, 9.0 * t, 0)
        K.cam_orbit((0, 0.8, 0.0), 13.0, -34 + 12 * u, 10, 28)
    add(T.w(16, 4), bt, at, "teaser", SKY)
    return L


def jet_teaser(name, loc):
    """engine nacelle facing -y with a spinning fan (teaser of FS-H040)."""
    g = K.empty(name, loc)
    K.shell(name + "_nac", 1.6, 1.35, 4.2, 0.18, "grey", rot=(math.pi / 2, 0, 0), loc=(0, 2.6, 0), parent=g, seg=40)
    fan = K.empty(name + "_fan", (0, -1.3, 0), parent=g)
    for k in range(14):
        a = 2 * math.pi * k / 14
        K.box(name + "_b%d" % k, (0.75 * math.cos(a), 0, 0.75 * math.sin(a)), (1.25, 0.06, 0.28), "dark",
              rot=(0.5, -a, 0), parent=fan)
    K.sphere(name + "_spin", (0, -1.5, 0), 0.38, "white", parent=g, scale=(1, 1.4, 1), seg=16, rings=10)
    K.cyl(name + "_noz", (0, 3.1, 0), 0.95, 0.8, "steel_d", rot=(math.pi / 2, 0, 0), parent=g, r2=0.7, verts=32)
    return {"root": g, "fan": fan}


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R_, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="مئة خزانة", x=0.5, y=0.1, size=120, fill=Y_)
    add(type="card", t0=T.w(2, 1), t1=T.l1(2) + 0.1, text="الأول: يفتح", x=0.5, y=0.08, size=100, bg=G_)
    add(type="card", t0=T.w(3, 1), t1=T.l1(3) + 0.1, text="الخزائن الزوجية", x=0.5, y=0.08, size=95, bg=W_)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="مضاعفات الثلاثة", x=0.5, y=0.08, size=95, bg=B)
    add(type="card", t0=T.l0(5), t1=T.l1(5) + 0.1, text="حتى الطالب الأخير", x=0.5, y=0.08, size=110, bg=W_)
    add(type="card", t0=T.l0(6), t1=T.l1(6) + 0.1, text="ما عدد المفتوحة؟", x=0.5, y=0.08, size=100, bg=Y_)
    add(type="emoji", t0=T.l0(7), t1=T.l1(7) + 0.1, code="23f8", x=0.5, y=0.1, size=150)
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="اكتب جوابك", x=0.5, y=0.22, size=95, bg=Y_)
    add(type="card", t0=T.w(8, 3), t1=T.l1(8) + 0.1, text="النصف؟ 50", x=0.5, y=0.08, size=105, bg=W_)
    add(type="emoji", t0=T.l0(9), t1=T.w(9, 2), code="274c", x=0.5, y=0.2, size=130)
    add(type="card", t0=T.w(9, 2), t1=T.l1(9) + 0.1, text="عشر خزائن", x=0.5, y=0.08, size=120, bg=G_)
    add(type="card", t0=T.w(10, 3), t1=T.l1(10) + 0.1, text="1، 2، 3، 6", anchor="l6", dy=-200, size=100, bg=W_)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="4 قواسم", x=0.5, y=0.08, size=110, bg=Y_)
    add(type="card", t0=T.w(12, 2), t1=T.l1(12) + 0.1, text="القواسم أزواج", x=0.5, y=0.08, size=110, bg=W_)
    add(type="card", t0=T.w(13, 1), t1=T.l1(13) + 0.1, text="1، 3، 9", anchor="l9", dy=-200, size=100, bg=W_)
    add(type="card", t0=T.l0(14), t1=T.l1(14) + 0.1, text="الثلاثة في نفسها", x=0.5, y=0.08, size=110, bg=G_)
    add(type="card", t0=T.l0(15), t1=T.l1(15) + 0.1, text="1، 4، 9، 16، 25", x=0.5, y=0.07, size=78, bg=Y_)
    add(type="card", t0=T.l0(15) + 0.4, t1=T.l1(15) + 0.1, text="36، 49، 64، 81، 100", x=0.5, y=0.14, size=78, bg=Y_)
    add(type="card", t0=T.l0(16), t1=T.w(16, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(16, 4), t1=T.l1(16) + 0.6, text="غدا: المحرك النفاث", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    out = [("clang", 0.1, -8), ("whoosh", T.l0(1), -8)]
    out += [("tick", T.w(2, 1) + (T.l1(2) - T.w(2, 1)) * k / 6.0, -10) for k in range(6)]
    out += [("tick", T.w(3, 1) + (T.l1(3) - T.w(3, 1)) * k / 5.0, -10) for k in range(5)]
    out += [("riser", T.l0(5), -10), ("sting", T.l0(7)), ("stamp", T.l0(8)), ("ding", T.w(9, 2)),
            ("pop", T.w(10, 3)), ("pop", T.w(11, 2)), ("pop", T.w(12, 2)), ("pop", T.w(13, 1)), ("ding", T.l0(14)),
            ("ding", T.l0(15)), ("ding", T.l0(16)), ("whoosh", T.w(16, 4), -6)]
    return out


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before 'only ten'; lift on the ten squares."""
    return [("muffle", T.l0(7), T.l1(7)), ("cut", T.l1(8), T.l0(9)), ("lift", T.l0(15), T.l1(15))]
