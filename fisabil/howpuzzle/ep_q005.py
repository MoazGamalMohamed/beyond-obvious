"""FS-Q005 «لغز الجسر والمصباح» — four friends, one lamp, a bridge for two, 17 minutes.

Times 1, 2, 5, 10 min. The usual plan (fastest escorts everyone) = 10 + 1 + 5 + 1 + 2 = 19 min.
The answer: 1+2 cross (2), 1 back (1), 5+10 cross (10), 2 back (2), 1+2 cross (2) = 17 min.
The four are named by order in the script: الأول (1), الثاني (2), الثالث (5), الرابع (10).
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401  (registers water, sand_d, ... materials)
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["ظلام", "أربعة", "مصباحهم", "الوحيد", "شخصين", "المصباح", "دقيقة", "دقيقتين", "خمس", "عشر", "سبع",
             "عشرة", "البطارية", "تسع", "والسر", "معا", "فتختفي", "داخل", "المجموع", "بالضبط", "رمسيس", "الغرق"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
NIGHT = {"bg": "night", "clouds": False, "vignette": 0.35}
DARK = {"bg": "grad:05060f:101633", "clouds": False, "vignette": 0.5}
COLS = ("red", "blue", "green", "purple")      # الأول 1, الثاني 2, الثالث 5, الرابع 10
MINS = (1, 2, 5, 10)
BX = 8.0                                        # bridge ends at x = -BX .. +BX


# ============================ world ============================
def world(S, moon=True):
    K.box("chasm", (0, 0, -30), (300, 300, 1), "navy")
    for sd in (-1, 1):
        K.box("cliff%d" % sd, (sd * (BX + 20), 0, -10), (40, 60, 20), "grass_d")
    deck = [K.box("plank%d" % k, (-BX + 0.4 + 0.8 * k, 0, -0.05), (0.7, 2.4, 0.16), "wood") for k in range(20)]
    K.join(deck, "deck")
    rails = []
    for sd in (-1, 1):
        for k in range(11):
            x = -BX + 1.6 * k
            rails.append(K.cyl("post%d_%d" % (sd, k), (x, sd * 1.25, 0.55), 0.06, 1.1, "wood_d"))
        rails.append(K.cyl_between("rope%d" % sd, (-BX, sd * 1.25, 1.05), (BX, sd * 1.25, 1.05), 0.04, "wood_d"))
    K.join(rails, "rails")
    if moon:
        K.sphere("moon", (-30, 160, 70), 9, "cream")
    S.people = [K.Bean("p%d" % k, (-BX - 1.5 - 1.3 * k, 0, 0), body=COLS[k], h=0.95, rot=-1.57) for k in range(4)]
    S.lamp = K.empty("lamp", (-BX - 1.0, -0.9, 0))
    K.cyl("lamp_b", (0, 0, 0.25), 0.16, 0.5, "dark", parent=S.lamp)
    S.bulb = K.sphere("lamp_g", (0, 0, 0.66), 0.3, "yellow", parent=S.lamp)
    for k, p in enumerate(S.people):
        S.anchors["p%d" % k] = p.root
    S.anchors.update(lamp=S.lamp, mid=(0, 0, 2.5), left=(-BX - 3, 0, 2.5), right=(BX + 3, 0, 2.5))


def spot(k, side):
    return side * (BX + 1.5 + 1.3 * k)


def state(t, trips):
    """trips: [(t0, t1, who, dir)] dir +1 = left->right. Returns x of each person, who is walking, lamp (x, side)."""
    side = [-1] * 4
    x = [spot(k, -1) for k in range(4)]
    walking = [False] * 4
    lamp_side, lamp_x, carrier = -1, None, None
    for t0, t1, who, d in trips:
        if t < t0:
            break
        u = min(1.0, (t - t0) / max(1e-3, t1 - t0))
        for j, k in enumerate(who):
            if u < 1.0:
                a = spot(k, -d) if True else 0
                # walk from own spot to the bridge, across, and to the far spot
                xs = [spot(k, -d), -d * BX, d * BX, spot(k, d)]
                seg_u = u * 3
                i = min(2, int(seg_u))
                f = seg_u - i
                x[k] = xs[i] + (xs[i + 1] - xs[i]) * f
                walking[k] = True
            else:
                x[k], side[k] = spot(k, d), d
        lamp_side = d if u >= 1.0 else lamp_side
        carrier = who[0] if u < 1.0 else None
    if carrier is not None:
        lamp_x = x[carrier]
    return x, walking, carrier, lamp_side, lamp_x


def place(S, t, trips, look=True):
    x, walking, carrier, lside, lx = state(t, trips)
    pairs = {}
    for t0, t1, who, d in trips:
        if t0 <= t < t1:
            for j, k in enumerate(who):
                pairs[k] = (j - 0.5 * (len(who) - 1)) * 0.8
    for k, p in enumerate(S.people):
        p.root.location = (x[k], pairs.get(k, 0.0), 0)
        if walking[k]:
            d = [tr[3] for tr in trips if tr[0] <= t < tr[1] and k in tr[2]][0]
            p.root.rotation_euler.z = -1.57 * d
            p.pose(t + k, hop=0.18, arms=(0.3, 0.3), arms_fwd=(0.4 * math.sin(t * 9), -0.4 * math.sin(t * 9)))
        else:
            p.root.rotation_euler.z = 1.57 if x[k] > 0 else -1.57
            p.pose(t + k * 0.7, brow=0.2, look=(0, 0))
    if carrier is not None:
        S.lamp.location = (lx + 0.45, pairs.get(carrier, 0) - 0.55, 0.55)
    else:
        S.lamp.location = (lside * (BX + 0.9), -0.9, 0)


def light(S, on):
    K.hide(S.bulb, not on)


# trip schedules (times filled per shot)
def usual(a, b):
    """fastest escorts everyone: 1+4 (10), 1 back (1), 1+3 (5), 1 back (1), 1+2 (2) = 19, squeezed into [a, b]."""
    plan = [((0, 3), 1, 10), ((0,), -1, 1), ((0, 2), 1, 5), ((0,), -1, 1), ((0, 1), 1, 2)]
    tot, out, t = 19.0, [], a
    for who, d, m in plan:
        dt = (b - a) * m / tot
        out.append((t, t + dt, who, d))
        t += dt
    return out


# ============================ shots ============================
def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # 0 hook: night, four friends at the old bridge, one lamp
    def b(S):
        world(S)
    def a(S, u, lt, t):
        K.cam_path(u, P((-4, 0, 1), 30, -30, 14), P((-8, 0, 1), 15, -50, 10))
        place(S, t, [])
        light(S, True)
    add(0.0, b, a, "hook", NIGHT)

    # 1 the bridge holds only two at a time: two step on, a third makes it sag
    def b(S):
        world(S)
        S.deck = None
    def a(S, u, lt, t):
        K.cam_path(u, P((-5, 0, 0.5), 20, -15, 8), P((-5, 0, 0.5), 17, -10, 8))
        tr = [(T.w(1, 2), T.w(1, 2) + 3.0, (0, 1), 1)]
        place(S, t, tr)
        light(S, True)
    add(T.l0(1), b, a, "two", NIGHT)

    # 2 nobody crosses without the lamp
    def b(S):
        world(S)
    def a(S, u, lt, t):
        K.cam_path(u, P((-BX - 1.5, 0, 0.8), 8, -40, 12), P((-BX - 1.5, 0, 0.8), 6.5, -25, 10))
        place(S, t, [])
        light(S, True)
        S.lamp.location.z = 0.35 * K.back_out(K.seg(t, T.w(2, 4), T.w(2, 5)))
    add(T.l0(2), b, a, "lamp", NIGHT)

    # 3 the four times
    def b(S):
        world(S)
    def a(S, u, lt, t):
        K.cam_path(u, P((-BX - 3.5, 0, 0.9), 10, -12, 6), P((-BX - 3.5, 0, 0.9), 9, -2, 6))
        place(S, t, [])
        for k, p in enumerate(S.people):
            w = (3, 6, 10, 13)[k]
            p.pose(t + k, hop=0.4 * (K.seg(t, T.w(3, w) - 0.2, T.w(3, w) + 0.4) not in (0, 1)), brow=0.5)
            p.root.rotation_euler.z = 0.0
        light(S, True)
    add(T.l0(3), b, a, "times", NIGHT)

    # 4 two together walk at the slower one's pace
    def b(S):
        world(S)
    def a(S, u, lt, t):
        K.cam_path(u, P((-2, 0, 0.8), 14, -35, 14), P((2, 0, 0.8), 14, -20, 12))
        place(S, t, [(T.w(4, 1), T.l1(4) + 0.3, (0, 3), 1)])
        light(S, True)
    add(T.l0(4), b, a, "pace", NIGHT)

    # 5 17 minutes, then the battery dies
    def b(S):
        world(S)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 1), 34, 0, 10), P((0, 0, 1), 30, 0, 10))
        place(S, t, [])
        light(S, t < T.w(5, 5) or (t < T.w(5, 6) and int(t * 12) % 2 == 0))
    add(T.l0(5), b, a, "timer", NIGHT)

    # 6 pause: how do they all cross in time?
    def b(S):
        world(S)
    def a(S, u, lt, t):
        K.cam_orbit((-BX - 3.5, 0, 1), 12 - 2 * u, -30 + 25 * u, 12)
        place(S, t, [])
        for k, p in enumerate(S.people):
            p.pose(t + k, brow=-0.5, look=(0, 0))
        light(S, True)
    add(T.l0(6), b, a, "pause", DARK)

    # 7-8 the usual plan: fastest escorts each one... 19 minutes, the lamp dies
    def b(S):
        world(S)
    def a(S, u, lt, t):
        place(S, t, usual(T.w(7, 3), T.w(8, 5)))
        K.cam_orbit((max(-9.0, min(9.0, S.lamp.location.x)), 0, 1), 17, -22, 14, 30)
        light(S, t < T.w(8, 6))
    add(T.l0(7), b, a, "usual", NIGHT)

    # 9 the secret: the slow two cross together
    def b(S):
        world(S)
    def a(S, u, lt, t):
        K.cam_path(u, P((-BX - 4.5, 0, 0.9), 9, -40, 10), P((-BX - 4.5, 0, 0.9), 7, -20, 8))
        place(S, t, [])
        for k in (2, 3):
            S.people[k].pose(t + k, hop=0.3 * K.seg(t, T.w(9, 4), T.w(9, 6)), brow=0.7)
        light(S, True)
    add(T.l0(9), b, a, "secret", NIGHT)

    # 10-12 the answer, trip by trip (timer card counts 2, 3, 13, 15, 17)
    def sol(T):
        return [(T.w(10, 0), T.w(10, 5) + 0.4, (0, 1), 1), (T.w(10, 6), T.l1(10) + 0.2, (0,), -1),
                (T.w(11, 1), T.w(11, 7) + 0.3, (2, 3), 1), (T.w(11, 8), T.l1(11) + 0.2, (1,), -1),
                (T.w(12, 2), T.l1(12) + 0.3, (0, 1), 1)]
    def b(S):
        world(S)
    def a(S, u, lt, t):
        if t < T.l0(11):
            K.cam_path(K.seg(t, T.l0(10), T.l0(11)), P((-2, 0, 1), 24, -30, 18), P((2, 0, 1), 24, -20, 16))
        elif t < T.l0(12):
            K.cam_path(K.seg(t, T.l0(11), T.l0(12)), P((0, 0, 1), 18, -55, 14), P((2, 0, 1), 16, -35, 12))
        else:
            K.cam_path(K.seg(t, T.l0(12), T.l1(12)), P((4, 0, 1), 22, -20, 16), P((8, 0, 1), 20, -10, 12))
        place(S, t, sol(T))
        light(S, True)
    add(T.l0(10), b, a, "solve", NIGHT)

    # 13 the sum: 17 exactly — all four on the far side, celebrating
    def b(S):
        world(S)
    def a(S, u, lt, t):
        K.cam_path(u, P((BX + 3.5, 0, 1), 12, 20, 10), P((BX + 3.5, 0, 1), 10, 5, 8))
        trips = [(-9, -8, (0, 1, 2, 3), 1)]
        place(S, t, trips)
        for k, p in enumerate(S.people):
            p.root.rotation_euler.z = 0.0
            p.pose(t + k * 0.2, hop=0.5 * K.seg(t, T.w(13, 9), T.w(13, 10)), arms=(2.4, 2.4) if t > T.w(13, 12) else (0.3, 0.3),
                   brow=1.0, mouth=0.4)
        light(S, True)
    add(T.l0(13), b, a, "sum", NIGHT)

    # 14 tomorrow: Ramses' temple and the rising water
    def b(S):
        K.box("sand", (0, 0, -0.5), (300, 300, 1), "sand")
        K.box("cliff", (0, 6, 6), (26, 8, 14), "clay")
        for k, x in enumerate((-7.5, -2.5, 2.5, 7.5)):
            K.Bean("king%d" % k, (x, 1.6, 0), body="sand_d", h=5.5)
        K.box("door", (0, 1.95, 2.2), (2.2, 0.2, 4.4), "dark")
        S.water = K.box("water", (0, -20, -0.6), (300, 40, 1.0), "water")
        S.anchors["top"] = (0, 2, 13)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 5), 34, 0, 8), P((0, 0, 5), 30, 0, 6))
        S.water.location.z = -0.6 + 3.5 * K.ease(K.seg(t, T.w(14, 8), T.w(14, 11)))
    add(T.l0(14), b, a, "teaser", {"bg": "sunset", "sun": (0.3, -0.8, 0.3)})
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y, W_, G, R = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90)
    add(type="text", t0=0.0, t1=T.w(0, 9), text="هل يعبرون في الوقت؟", x=0.5, y=0.12, size=105, fill=Y)
    add(type="emoji", t0=T.w(0, 12), t1=T.l1(0) + 0.1, code="1f4a1", anchor="lamp", dy=-70, size=120)
    add(type="card", t0=T.w(1, 4), t1=T.l1(1) + 0.1, text="شخصان فقط", x=0.5, y=0.14, size=110, bg=W_)
    add(type="card", t0=T.w(2, 5), t1=T.l1(2) + 0.1, text="المصباح معه دائما", x=0.5, y=0.14, size=95, bg=Y)
    for k, w in enumerate((3, 6, 10, 13)):
        add(type="card", t0=T.w(3, w), t1=T.l1(5) if False else T.l1(3) + 0.1, text=str(MINS[k]), anchor="p%d" % k, dy=-150,
            size=110, bg=(255, 160, 160) if k == 0 else (W_ if k < 3 else Y))
    add(type="emoji", t0=T.w(3, 0), t1=T.l1(3) + 0.1, code="23f1", x=0.5, y=0.13, size=150)
    add(type="card", t0=T.w(4, 4), t1=T.l1(4) + 0.1, text="على مهل صاحبه", x=0.5, y=0.14, size=105, bg=W_)
    add(type="text", t0=T.w(5, 1), t1=T.l1(5) + 0.1, text="17", x=0.5, y=0.15, size=230, fill=Y)
    add(type="emoji", t0=T.w(5, 5), t1=T.l1(5) + 0.1, code="1f50b", x=0.78, y=0.16, size=130, rot=-15)
    add(type="emoji", t0=T.w(6, 5), t1=T.l1(6) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(6, 7), t1=T.l1(6) + 0.1, text="اكتب جوابك", x=0.5, y=0.24, size=95, bg=Y)
    add(type="card", t0=T.w(7, 0), t1=T.w(8, 2), text="الأسرع يرافق الجميع", x=0.5, y=0.14, size=90, bg=W_)
    add(type="text", t0=T.w(8, 3), t1=T.l1(8) + 0.1, text="19", x=0.5, y=0.15, size=230, fill=R)
    add(type="emoji", t0=T.w(8, 3), t1=T.l1(8) + 0.1, code="274c", x=0.78, y=0.15, size=130)
    add(type="card", t0=T.w(9, 0), t1=T.l1(9) + 0.1, text="السر", x=0.5, y=0.13, size=120, bg=G)
    add(type="card", t0=T.w(9, 4), t1=T.l1(9) + 0.1, text="الثالث والرابع معا", x=0.5, y=0.23, size=105, bg=Y)
    for k, (w, txt) in enumerate((((10, 5), "2"), ((10, 8), "3"), ((11, 7), "13"), ((11, 10), "15"), ((12, 6), "17"))):
        t0 = T.w(*w)
        t1 = (T.w(10, 8), T.w(11, 7), T.w(11, 10), T.w(12, 6), T.l1(12) + 0.1)[k]
        add(type="card", t0=t0, t1=t1, text=txt, x=0.5, y=0.14, size=150, bg=G if txt == "17" else W_)
    add(type="emoji", t0=T.w(10, 0), t1=T.l1(12) + 0.1, code="23f1", x=0.2, y=0.14, size=120)
    for k, (w, txt) in enumerate(((0, "2"), (2, "1"), (4, "10"), (6, "2"), (8, "2"))):
        add(type="card", t0=T.w(13, w), t1=T.w(13, 9), text=txt, x=0.82 - 0.16 * k, y=0.14, size=100, bg=W_)
    add(type="text", t0=T.w(13, 9), t1=T.l1(13) + 0.1, text="17", x=0.5, y=0.15, size=240, fill=G)
    add(type="emoji", t0=T.w(13, 12), t1=T.l1(13) + 0.1, code="2705", x=0.8, y=0.16, size=140)
    add(type="card", t0=T.l0(14), t1=T.w(14, 2), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y)
    add(type="emoji", t0=T.l0(14) + 0.1, t1=T.w(14, 2), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(14, 2), t1=T.l1(14) + 0.6, text="غدا: معبد رمسيس الثاني", x=0.5, y=0.14, size=90, bg=W_)
    return O


def sfx(T):
    S = [("whoosh", 0.1), ("pop", T.w(0, 12)), ("groan", T.w(1, 4) + 0.3, -8), ("ding", T.w(2, 5))]
    S += [("pop", T.w(3, w)) for w in (3, 6, 10, 13)]
    S += [("tick", T.w(4, 4)), ("tick", T.w(4, 6)), ("ding", T.w(5, 1)), ("air", T.w(5, 5), -6), ("sting", T.w(6, 0)),
          ("whoosh", T.w(7, 3)), ("boing", T.w(8, 3)), ("thud", T.w(8, 6), -4), ("riser", T.l0(9) - 1.6, -4),
          ("ding", T.w(9, 4)), ("tick", T.w(10, 5)), ("tick", T.w(10, 8)), ("tick", T.w(11, 7)), ("tick", T.w(11, 10)),
          ("ding", T.w(12, 6)), ("coins", T.w(13, 9), -4), ("laugh", T.w(13, 12), -8), ("ding", T.l0(14)),
          ("rumble", T.w(14, 8), -6)]
    return S


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled while you think (the pause) and under the failed plan's 19; a dead stop before the secret;
    full and lifted for the answer and the sum."""
    return [("muffle", T.l0(6), T.l1(6)), ("muffle", T.w(8, 3), T.l1(8)), ("cut", T.l1(8), T.l0(9)),
            ("lift", T.l0(10), T.l1(13))]
