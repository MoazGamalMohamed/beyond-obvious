"""FS-Q015 «لغز المضرب والكرة» — the bat and the ball (Frederick, 2005, Cognitive Reflection Test, in dinars).

A bat and a ball cost 300 together; the bat costs 200 more than the ball. The quick answer 100 fails the check
(100 + 300 = 400); the right one is 50 (bat 250, difference 200, total 300).

The proof shot draws prices as columns of blocks, one block = 50: the ball, the bat, and their sum next to a gold
line at 300. Bat = ball + 200 is read off the bat column: its bottom block matches the ball, the 4 blocks above it
are the 200 difference.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["ثلاثمئة", "بمئتي", "أغلى", "مئة", "لنتأكد", "بمئه", "بثلاثمئه", "أربعمئه", "ثلاثمئه", "خمسون",
             "بمئتين", "وخمسين", "مئتان", "يخدع", "الجامعات", "يسرع", "يراجعه", "إيفل", "بالمسامير"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
SHOP = {"bg": "grad:ffe2a8:ff9e7a", "clouds": False, "vignette": 0.25}
FACT = {"bg": "grad:1f2a48:4a5a8a", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
HALLW = {"bg": "grad:bfe6ff:f2d6ff", "clouds": False, "vignette": 0.25}
DAY = {"bg": "grad:9fd8ff:ffe6b8", "clouds": True, "sun": (0.5, -0.6, 0.6)}

BLK = 0.70                    # one block = 50 dinars
W = 1.2                       # block width
XB, XT, XS = -2.0, 0.0, 2.0   # ball, bat, sum columns


def bat(name, loc, rot, s=1.0):
    return K.cyl(name, loc, 0.16 * s, 2.4 * s, "wood", rot=rot, r2=0.06 * s, verts=20)


def shop(S):
    K.box("floor", (0, 0, -0.3), (40, 40, 0.6), "wood_d")
    K.box("wall", (0, 3.0, 3.0), (16, 0.3, 6), "cream")
    for k, z in enumerate((2.6, 4.0)):
        K.box("shelf%d" % k, (0, 2.6, z), (9.0, 0.6, 0.12), "wood")
        for j in range(6):
            K.sphere("sb%d_%d" % (k, j), (-3.6 + 1.45 * j, 2.6, z + 0.31), 0.25, ["red", "blue", "yellow"][(j + k) % 3])
    for j in range(4):
        bat("rack%d" % j, (2.3 + 0.45 * j, 2.5, 1.1), (0.25, 0, 0), 0.8)
    K.box("counter", (0, 0.3, 0.45), (3.8, 1.2, 0.9), "teal", bevel=0.06)
    K.box("ctop", (0, 0.3, 0.94), (4.0, 1.4, 0.08), "white")
    S.bat = bat("bat", (-0.5, 0.1, 1.11), (0, math.pi / 2, 0.15), 0.8)
    S.ball = K.sphere("ball", (1.3, 0.1, 1.24), 0.26, "red")
    S.seller = K.Bean("seller", (0, 1.5, 0), body="navy", h=1.0, hat="cap")
    S.buyer = K.Bean("buyer", (-2.4, -1.5, 0), body="orange", h=0.95, rot=-0.5)
    S.anchors.update(counter=(0.3, -0.35, 0.45), bat=(-0.5, 0.1, 1.5), ball=(1.3, 0.1, 1.6), seller=S.seller.head,
                     buyer=S.buyer.head)


def shop_anim(S, T, t):
    S.seller.pose(t, talk=0.5 if t < T.l1(1) else 0.0, arms=(1.0, 0.25) if T.w(1, 0) <= t < T.l1(1) else (0.25, 0.25))
    S.buyer.pose(t, look=(0.6, 0), brow=0.8 if t >= T.l0(2) else 0.0, mouth=0.5 if t >= T.l0(2) else 0.2,
                 lean=0.1 if t >= T.l0(2) else 0.0)
    S.ball.location = (1.3, 0.1, 1.24 + 0.35 * abs(math.sin(5.0 * K.seg(t, T.w(2, 2), T.w(2, 2) + 1.2) * math.pi)))
    u = K.seg(t, T.w(1, 4), T.w(1, 4) + 0.5)
    S.bat.scale = (1, 1, 1.0 + 0.15 * math.sin(math.pi * u))


# ---------------- price columns ----------------
BALL = [(None, 0), ("w", 4, 2, 2), ("w", 8, 2, 1)]          # (time key, count)
BAT = [(None, 0), ("w", 6, 4, 6), ("w", 9, 1, 5)]
WRONG = [(None, 0), ("w", 7, 0, 8), ("w", 8, 0, 0)]
RIGHT = [(None, 0), ("w", 10, 3, 6)]


def sched(T, rows):
    return [(-1.0, rows[0][1])] + [(T.w(r[1], r[2]), r[3]) for r in rows[1:]]


def col_scale(T, rows, k, t, step=0.07):
    """scale of block k of a column whose block count changes at the scheduled word times."""
    s = sched(T, rows)
    n_prev, n_now, tc = 0, s[0][1], -1.0
    for tt, n in s:
        if t >= tt:
            n_prev, n_now, tc = n_now, n, tt
    if k < min(n_prev, n_now):
        return 1.0
    if k < n_now:                                  # grows in, bottom first
        d = tc + step * (k - n_prev)
        return K.back_out(K.seg(t, d, d + 0.25))
    if k < n_prev:                                 # shrinks away
        return 1.0 - K.ease(K.seg(t, tc, tc + 0.2))
    return 0.0


def columns(S):
    K.box("floor", (0, 0, -0.3), (40, 40, 0.6), "dark")
    K.box("plinth", (0, 0, -0.05), (6.0, 2.2, 0.1), "grey")
    S.cb = [K.box("cb%d" % k, (XB, 0, BLK * k + BLK / 2), (W, 1.4, BLK * 0.92), "red") for k in range(3)]
    S.ct = [K.box("ct%d" % k, (XT, 0, BLK * k + BLK / 2), (W, 1.4, BLK * 0.92), "wood") for k in range(7)]
    S.glow = [K.box("cg%d" % k, (XT, 0, BLK * k + BLK / 2), (W + 0.12, 1.52, BLK * 0.8), "lime") for k in range(1, 5)]
    S.cw = [K.box("cw%d" % k, (XS, 0, BLK * k + BLK / 2), (W, 1.4, BLK * 0.92), "red" if k < 2 else "wood")
            for k in range(8)]
    S.cr = [K.box("cr%d" % k, (XS, 0, BLK * k + BLK / 2), (W, 1.4, BLK * 0.92), "red" if k < 1 else "wood")
            for k in range(6)]
    S.line = K.box("goldline", (XS, 0, BLK * 6 + 0.02), (W + 0.5, 1.9, 0.07), "gold")
    K.sphere("miniball", (XB, -1.55, 0.3), 0.28, "red")
    bat("minibat", (XT, -1.55, 0.18), (0, math.pi / 2, 0.1), 0.6)
    K.sphere("miniball2", (XS - 0.45, -1.55, 0.3), 0.24, "red")
    bat("minibat2", (XS + 0.3, -1.55, 0.16), (0, math.pi / 2, 1.2), 0.45)
    S.anchors.update(b2=(XB, 0, BLK * 2 + 0.5), b1=(XB, 0, BLK * 1 + 0.5), t6=(XT, 0, BLK * 6 + 0.5),
                     t5=(XT, 0, BLK * 5 + 0.5), s8=(XS, 0, BLK * 8 + 0.5), s6=(XS, 0, BLK * 6 + 0.5),
                     diff=(XT, -0.8, BLK * 3), line=(XS, 0, BLK * 6), lb=(XB, -1.6, -0.9), lt=(XT, -1.6, -0.9),
                     ls=(XS, -1.6, -0.9))


def columns_state(S, T, t):
    for objs, rows in ((S.cb, BALL), (S.ct, BAT), (S.cw, WRONG), (S.cr, RIGHT)):
        for k, o in enumerate(objs):
            g = col_scale(T, rows, k, t)
            o.scale = (1, 1, max(0.02, g))
            K.hide(o, g <= 0.0)
    on = T.w(10, 2) <= t
    for o in S.glow:
        g = K.back_out(K.seg(t, T.w(10, 2), T.w(10, 2) + 0.3))
        o.scale = (1, 1, max(0.02, g))
        K.hide(o, not on)
    g = K.back_out(K.seg(t, T.w(7, 3), T.w(7, 3) + 0.3))
    S.line.scale = (max(0.02, g), 1, 1)
    K.hide(S.line, t < T.w(7, 3))


# ---------------- students ----------------
def hall(S):
    K.box("floor", (0, 0, -0.3), (40, 40, 0.6), "stone")
    K.box("wall", (0, 3.0, 3.0), (16, 0.3, 6), "cream")
    K.box("board", (0, 2.8, 3.4), (6.0, 0.1, 2.4), "teal")
    K.box("frame", (0, 2.86, 3.4), (6.3, 0.05, 2.7), "wood_d")
    S.st = []
    cols = ["purple", "blue", "orange", "green", "pink"]
    for k in range(5):
        x = -3.6 + 1.8 * k
        S.st.append(K.Bean("st%d" % k, (x, -0.6 - 0.3 * (k % 2), 0), body=cols[k], h=0.95,
                           hat="tophat" if k % 2 == 0 else "cap"))
        S.anchors["s%d" % k] = S.st[-1].head
    S.anchors.update(board=(0, 2.8, 4.6))


def hall_anim(S, T, t):
    for k, b in enumerate(S.st):
        quick = T.w(11, 2) + 0.12 * k <= t < T.l0(12) + 0.3
        b.pose(t + 0.3 * k, arms=(1.1, 0.25) if quick else (0.25, 0.25), hop=0.15 if quick else 0.0,
               mouth=0.6 if quick else 0.2, brow=-0.5 if t >= T.l0(12) + 0.3 else 0.3, look=(0, 0.3))


# ---------------- tomorrow: an iron lattice tower ----------------
def tower(S):
    K.PAL.update(iron=(0.55, 0.36, 0.26))
    K.box("ground", (0, 0, -0.3), (120, 120, 0.6), "grass")
    lv = [(0.0, 5.0), (6.0, 2.9), (14.0, 1.3), (26.0, 0.45)]
    for (z0, a0), (z1, a1) in zip(lv, lv[1:]):
        for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            K.cyl_between("leg_%d_%d_%d" % (z0, sx, sy), (sx * a0, sy * a0, z0), (sx * a1, sy * a1, z1), 0.28, "iron")
        for sx in (1, -1):        # cross braces on the four faces
            K.cyl_between("bx_%d_%d" % (z0, sx), (sx * a0, -a0, z0), (sx * a1, a1, z1), 0.08, "iron")
            K.cyl_between("by_%d_%d" % (z0, sx), (-a0, sx * a0, z0), (a1, sx * a1, z1), 0.08, "iron")
    for z, a in lv[1:3]:
        K.box("deck%d" % z, (0, 0, z), (2 * a + 1.0, 2 * a + 1.0, 0.35), "iron")
    K.cyl("spire", (0, 0, 27.5), 0.18, 3.0, "iron")
    S.rivets = []
    for j in range(7):
        u = 0.08 + 0.12 * j
        z, a = 6.0 + 8.0 * u, 2.9 + (1.3 - 2.9) * u
        S.rivets.append(K.sphere("rv%d" % j, (a + 0.05, -a - 0.3, z), 0.13, "orange"))
    S.anchors.update(top=(0, 0, 29.0), rivet=(2.4, -2.7, 8.0))


def tower_anim(S, T, t):
    for j, r in enumerate(S.rivets):
        g = K.back_out(K.seg(t, T.w(13, 9) + 0.12 * j, T.w(13, 9) + 0.12 * j + 0.25))
        s = max(0.02, g)
        r.scale = (s, s, s)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b0(S):
        shop(S)

    def a0(S, u, lt, t):
        if t < T.l0(1):
            K.cam_path(K.seg(t, 0, T.l0(1)), P((0.0, 0.2, 1.4), 15, -14, 16, 28), P((0.0, 0.2, 1.4), 13.5, -4, 18, 28))
        elif t < T.l0(2):
            K.cam_path(K.seg(t, T.l0(1), T.l0(2)), P((-0.3, 0.1, 1.2), 9.5, 8, 24, 28), P((-0.1, 0.1, 1.2), 9.0, 2, 24, 28))
        else:
            K.cam_path(K.seg(t, T.l0(2), T.l0(3)), P((0.4, 0.0, 1.3), 10, -6, 20, 28), P((0.9, 0.0, 1.3), 8.5, 4, 20, 28))
        shop_anim(S, T, t)
    add(0.0, b0, a0, "shop", SHOP)

    def ap(S, u, lt, t):
        K.cam_orbit((0, 0.2, 1.4), 14, -25 + 45 * u, 20, 28)
        shop_anim(S, T, t)
    add(T.l0(3), b0, ap, "pause", DARK)

    def bc(S):
        columns(S)

    def ac(S, u, lt, t):
        if t < T.l0(6):
            K.cam_path(K.seg(t, T.l0(4), T.l0(6)), P((0.0, 0, 2.4), 13.5, -5, 8, 28), P((0.0, 0, 2.6), 13.5, -1, 8, 28))
        elif t < T.l0(8):
            K.cam_path(K.seg(t, T.l0(6), T.l0(8)), P((0.0, 0, 2.9), 13.5, -6, 8, 28), P((0.0, 0, 3.0), 14, 3, 8, 28))
        else:
            K.cam_path(K.seg(t, T.l0(8), T.l0(11)), P((0.15, 0, 2.6), 13.5, 3, 8, 28), P((0.15, 0, 2.6), 13.8, -2, 8, 28))
        columns_state(S, T, t)
    add(T.l0(4), bc, ac, "columns", FACT)

    def bh(S):
        hall(S)

    def ah(S, u, lt, t):
        K.cam_path(u, P((0, 0, 1.8), 19.5, -10, 12, 28), P((0, 0, 1.8), 18.5, 6, 12, 28))
        hall_anim(S, T, t)
    add(T.l0(11), bh, ah, "students", HALLW)

    def bt(S):
        tower(S)

    def at(S, u, lt, t):
        K.cam_path(u, P((0, 0, 12.0), 62, -20, 12, 28), P((0, 0, 12.0), 56, -8, 10, 28))
        tower_anim(S, T, t)
    add(T.w(13, 4), bt, at, "teaser", DAY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    WOOD = (230, 170, 110)
    add(type="text", t0=0.0, t1=T.w(0, 4), text="كم ثمن الكرة؟", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(0, 4), t1=T.l1(2) + 0.1, text="300", anchor="counter", size=120, bg=Y_)
    add(type="card", t0=T.w(1, 4), t1=T.l1(2) + 0.1, text="+200", anchor="bat", dy=-90, size=105, bg=WOOD)
    add(type="emoji", t0=T.w(2, 2), t1=T.l1(2) + 0.1, code="2753", anchor="ball", dy=-110, size=130)
    add(type="emoji", t0=T.l0(3), t1=T.l1(3) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    # column labels (the 3D blocks carry the numbers)
    for a, txt, c in (("lb", "الكرة", R), ("lt", "المضرب", WOOD), ("ls", "المجموع", Y_)):
        add(type="card", t0=T.l0(4), t1=T.l1(10) + 0.1, text=txt, anchor=a, dy=200, size=54, bg=c)
    add(type="card", t0=T.w(4, 2), t1=T.w(8, 2), text="100", anchor="b2", dy=-60, size=95, bg=W_)
    add(type="emoji", t0=T.w(4, 2), t1=T.l1(4) + 0.1, code="1f914", x=0.5, y=0.13, size=140)
    add(type="emoji", t0=T.w(5, 1), t1=T.l1(5) + 0.1, code="1f50d", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.w(6, 5), t1=T.w(8, 0), text="300", anchor="t6", dy=-60, size=95, bg=WOOD)
    add(type="card", t0=T.w(7, 1), t1=T.w(8, 0), text="400", anchor="s8", dy=-60, size=105, bg=R)
    add(type="emoji", t0=T.w(7, 2), t1=T.l1(7) + 0.1, code="274c", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.w(7, 3), t1=T.l1(10) + 0.1, text="300", anchor="line", size=70, bg=Y_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(10) + 0.1, text="50", anchor="b1", dy=-60, size=100, bg=G_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="50", x=0.5, y=0.13, size=130, bg=G_)
    add(type="card", t0=T.w(9, 1), t1=T.l1(10) + 0.1, text="250", anchor="t5", dy=-60, size=95, bg=WOOD)
    add(type="card", t0=T.w(10, 2), t1=T.l1(10) + 0.1, text="200", anchor="diff", size=95, bg=(190, 240, 90))
    add(type="emoji", t0=T.w(10, 4), t1=T.l1(10) + 0.1, code="2705", x=0.5, y=0.13, size=140)
    add(type="emoji", t0=T.w(11, 6), t1=T.l1(11) + 0.1, code="1f393", x=0.5, y=0.13, size=140)
    for k in range(5):
        add(type="card", t0=T.w(11, 2) + 0.12 * k, t1=T.l0(12) + 0.3, text="100", anchor="s%d" % k, dy=-90 - 70 * (k % 2), size=60,
            bg=W_)
    add(type="emoji", t0=T.w(12, 1), t1=T.l1(12) + 0.1, code="1f9e0", x=0.38, y=0.13, size=130)
    add(type="emoji", t0=T.w(12, 2), t1=T.l1(12) + 0.1, code="1f3c3", x=0.62, y=0.13, size=130)
    add(type="card", t0=T.l0(13), t1=T.w(13, 4), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y_)
    add(type="emoji", t0=T.l0(13) + 0.1, t1=T.w(13, 4), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(13, 4), t1=T.l1(13) + 0.6, text="غدا: برج باريس", x=0.5, y=0.14, size=105, bg=W_)
    add(type="emoji", t0=T.w(13, 9), t1=T.l1(13) + 0.6, code="1f529", anchor="rivet", dx=150, size=110)
    return O


def sfx(T):
    return [("whoosh", 0.1), ("coins", T.w(0, 4), -6), ("ding", T.w(0, 4) + 0.1), ("pop", T.w(1, 4)),
            ("boing", T.w(2, 2)), ("sting", T.l0(3)), ("stamp", T.l0(4)), ("pop", T.w(4, 2)), ("tick", T.w(5, 1)),
            ("pop", T.w(6, 4)), ("pop", T.w(6, 5)), ("riser", T.w(7, 0), -10), ("groan", T.w(7, 2), -8),
            ("whoosh", T.l0(8), -4), ("ding", T.w(8, 2)), ("pop", T.w(9, 1)), ("fizz", T.w(10, 2), -8),
            ("ding", T.w(10, 4)), ("boing", T.w(11, 2)), ("pop", T.w(12, 1)), ("ding", T.l0(13)),
            ("clang", T.w(13, 9), -6)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled during the pause; a stop before the answer; lifted when the sum lands on 300."""
    return [("muffle", T.l0(3), T.l1(3)), ("cut", T.l1(3), T.l0(4)), ("lift", T.w(10, 4), T.l1(10))]
