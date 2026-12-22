"""FS-Q057 «لغز الرسائل والظروف» — four letters put into four addressed envelopes at random.

Facts (checked): of the 4! = 24 ways to put four letters into four envelopes, exactly 9 leave every letter in a
wrong envelope (derangements, !4 = 9), so the chance is 9/24 = 3/8, a little more than a third. As the number of
letters grows the chance tends to 1/e (about 0.368) and is already 0.368 for 100 letters: still a little above a
third. Each letter is less likely to land right (1/n), but there are more letters, and the two effects balance.
Source: Wikipedia "Derangement" (counting and the limit 1/e); MathWorld "Derangement".

Envelopes stand upright facing -y; the colour stripe on an envelope is its address, the letter poking out of the
top has its own colour. Same colour = the right envelope.
"""
import itertools
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["أربع", "ترتيب", "صاحبها", "مئة", "صغيرة", "تسع", "ثلث", "تتغير", "بقليل", "أصغر", "أكثر",
             "يتوازن", "البوابة", "النهر"]

DESK = {"bg": "grad:ffe9c2:ffb98a", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:1a1430:3c2a5c", "clouds": False, "vignette": 0.4}
BOARD = {"bg": "grad:d8f0ff:a8d4f0", "clouds": False, "vignette": 0.2}
RIVER = {"bg": "grad:6fb6ff:e8f4ff", "clouds": True, "sun": (0.4, -0.6, 0.5)}

COLS = ("red", "blue", "green", "yellow")
PERMS = list(itertools.permutations(range(4)))                    # all 24 ways
DER = [p for p in PERMS if all(p[i] != i for i in range(4))]      # the 9 where nothing lands right


def envelope(name, loc, addr, letter=None, s=1.0, parent=None, lift=0.0):
    """upright envelope facing -y; addr = colour of the address stripe; letter = colour of the letter inside."""
    g = K.empty(name, loc, parent=parent, scale=s)
    K.box(name + "_e", (0, 0, 0.32), (0.9, 0.08, 0.64), "white", parent=g, bevel=0.02)
    K.box(name + "_s", (0, -0.05, 0.2), (0.62, 0.02, 0.14), addr, parent=g)
    K.poly_prism(name + "_flap", [(-0.45, 0.64), (0.45, 0.64), (0.0, 0.42)], 0.02, "cream", loc=(0, -0.05, 0.0),
                 parent=g)
    lt = None
    if letter:
        lt = K.box(name + "_l", (0, 0.0, 0.55 + lift), (0.7, 0.04, 0.5), letter, parent=g)
    return g, lt


def tray(name, loc, perm, s=0.5):
    """one way of filling the four envelopes: envelope k (address COLS[k]) holds letter COLS[perm[k]]."""
    g = K.empty(name, loc, scale=s)
    base = K.box(name + "_b", (1.5, 0.15, -0.08), (4.3, 0.6, 0.16), "white", parent=g, bevel=0.04)
    for k in range(4):
        envelope(name + "_%d" % k, (k * 1.0, 0, 0), COLS[k], COLS[perm[k]], parent=g)
    return g, base


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- the clerk writes four letters and stuffs them at random ----------------
    def b0(S):
        K.box("floor", (0, 2.0, -0.05), (30, 20, 0.1), "wood")
        K.box("desk", (0, 0.4, 0.75), (6.2, 2.0, 0.12), "wood_d", bevel=0.03)
        for sx in (-1, 1):
            for sy in (-1, 1):
                K.box("leg%d%d" % (sx, sy), (sx * 2.9, 0.4 + 0.8 * sy, 0.35), (0.14, 0.14, 0.7), "wood_d")
        K.box("wall", (0, 4.0, 2.5), (30, 0.2, 5.0), "cream")
        S.clerk = K.Bean("clerk", (0, 1.9, 0.0), body="navy", h=1.1, hair="ink")
        S.env, S.let = [], []
        for k in range(4):
            g, _ = envelope("en%d" % k, (-2.1 + 1.4 * k, -0.1, 0.81), COLS[k])
            S.env.append(g)
            S.let.append(K.box("lt%d" % k, (-2.1 + 1.4 * k, 0.9, 0.84), (0.7, 0.5, 0.03), COLS[k]))
        S.anchors.update(desk=(0, 0, 2.3), clerk=(0, 2.0, 2.4), e0=(-2.1, -0.1, 1.7), e3=(2.1, -0.1, 1.7))

    def a0(S, u, lt, t):
        S.clerk.pose(t, arms=(0.9, 0.9), look=(0, -0.8))
        p = DER[4]                               # one random-looking filling where every letter misses
        for k in range(4):
            j = p.index(k)                       # letter k goes into envelope j
            f = K.ease(K.seg(t, T.w(1, 2) + 0.25 * k, T.w(1, 2) + 0.25 * k + 0.6))
            x0, x1 = -2.1 + 1.4 * k, -2.1 + 1.4 * j
            o = S.let[k]
            if f <= 0:
                o.location = (x0, 0.9, 0.84)
                o.rotation_euler = (0, 0, 0)
            else:
                o.location = (K.mix(x0, x1, f), K.mix(0.9, -0.1, f), 0.84 + 1.2 * math.sin(math.pi * f) + 0.62 * f)
                o.rotation_euler = (math.pi / 2 * f, 0, 0)
        K.cam_orbit((0, 0.6, 1.2), 17.0 - 1.0 * u, -8 + 10 * u, 22, 30)
    add(0.0, b0, a0, "stuff", DESK)

    # ---------------- the question: none in the right one? and with a hundred? ----------------
    def b1(S):
        K.box("floor", (0, 2.0, -0.05), (60, 40, 0.1), "wood")
        S.four = []
        p = DER[4]
        for k in range(4):
            g, _ = envelope("q%d" % k, (-1.8 + 1.2 * k, 0, 0), COLS[k], COLS[p[k]], s=1.0)
            S.four.append(g)
        S.many = []
        for i in range(10):
            for j in range(10):
                c = (i * 3 + j * 7) % 4
                g, _ = envelope("m%d_%d" % (i, j), (-6.3 + 1.4 * i, 3.0 + 1.6 * j, 0.05), COLS[c], COLS[(c + 1 + (i + j) % 3) % 4])
                g.rotation_euler.x = -math.pi / 2       # lying face up, so the hundred read from above
                S.many.append(g)
        S.anchors.update(four=(0, 0, 2.6), many=(0, 10.0, 3.5))

    def a1(S, u, lt, t):
        hund = t >= T.l0(3)
        for k, g in enumerate(S.many):
            K.hide(g, not hund or t < T.l0(3) + 0.01 * k)
        if not hund:
            K.cam_orbit((0, 0, 0.6), 12.0 - 1.0 * K.seg(t, T.l0(2), T.l1(2)), 0, 14, 30)
        else:
            f = K.ease(K.seg(t, T.l0(3), T.w(3, 3)))
            K.cam_orbit((0, K.mix(0, 10.2, f), K.mix(0.6, 0.0, f)), K.mix(11.0, 46.0, f), 0, K.mix(14, 60, f), 30)
    add(T.l0(2), b1, a1, "question", DESK)

    # ---------------- pause ----------------
    def ap(S, u, lt, t):
        for g in S.many:
            K.hide(g, False)
        K.cam_orbit((0, 10.2, 0.0), 46.0 - 2.0 * u, 0, 60, 30)
    add(T.l0(4), b1, ap, "pause", DARK)

    # ---------------- most people: tiny chance ----------------
    def b5(S):
        K.box("floor", (0, 2.0, -0.05), (40, 30, 0.1), "wood")
        S.ppl = [K.Bean("pp%d" % k, (-1.8 + 1.2 * k, 0.6 * (k % 2), 0), body=COLS[k], h=0.95) for k in range(4)]
        S.anchors.update(ppl=(0, 0, 2.6))

    def a5(S, u, lt, t):
        for k, b in enumerate(S.ppl):
            b.pose(t + 0.4 * k, arms=(1.1, 1.1), brow=0.4, mouth=0.2)
        K.cam_orbit((0, 0.3, 1.3), 12.0 - 1.0 * u, -6 + 12 * u, 10, 30)
    add(T.l0(5), b5, a5, "guess", DESK)

    # ---------------- all 24 fillings; the 9 where every letter misses light up ----------------
    def b6(S):
        K.box("board", (0, 1.0, 6.0), (9.6, 0.2, 14.4), "white")
        S.trays = []
        for n, p in enumerate(PERMS):
            col, row = n % 3, n // 3
            x0, z0 = -3.1 + 3.1 * col, 12.2 - 1.75 * row
            g, base = tray("tr%d" % n, (x0 - 0.82, 0.6, z0 - 0.25), p, s=0.55)
            S.trays.append((p, g, base))
            if p in DER:
                S.trays[-1] = (p, g, base, K.box("glow%d" % n, (x0, 0.85, z0), (2.75, 0.04, 1.4), "lime"))
        S.anchors.update(board=(0, 0.6, 13.0), top=(0, 0.6, 13.0))

    def a6(S, u, lt, t):
        for k, tr in enumerate(S.trays):
            p, g = tr[0], tr[1]
            g.scale = (0.55 * K.back_out(K.seg(t, T.l0(6) + 0.03 * k, T.l0(6) + 0.03 * k + 0.3)),) * 3
            if len(tr) == 4:
                K.hide(tr[3], t < T.w(7, 1) + 0.08 * DER.index(p))
        K.cam_orbit((0, 0.6, 3.6), 30.0 - 1.0 * u, 0, 2, 30)
    add(T.l0(6), b6, a6, "all24", BOARD)

    # ---------------- with a hundred letters: still a bit above a third ----------------
    def b9(S):
        K.box("floor", (0, 2.0, -0.05), (80, 60, 0.1), "wood")
        S.wall = []
        for i in range(5):                      # five columns of twenty: all hundred fit the tall frame
            for j in range(20):
                c = (i * 5 + j * 3) % 4
                g, _ = envelope("w%d_%d" % (i, j), (-2.8 + 1.4 * i, 0.0, 0.75 * j), COLS[c], COLS[(c + 1 + (i * j) % 3) % 4],
                                s=0.8)
                S.wall.append(g)
        S.anchors.update(wall=(0, 0, 15.5))

    def a9(S, u, lt, t):
        K.cam_orbit((0, 0, 7.4), 26.0 - 1.0 * u, -8 + 8 * u, 6, 30)
    add(T.l0(9), b9, a9, "hundred", BOARD)

    # ---------------- why: each letter less likely, but more letters: a balance ----------------
    def b11(S):
        K.box("floor", (0, 2.0, -0.05), (40, 30, 0.1), "wood")
        K.cyl("pivot", (0, 0, 0.9), 0.25, 1.8, "grey", verts=16)
        S.beam = K.empty("beam", (0, 0, 1.85))
        K.box("bar", (0, 0, 0), (5.4, 0.3, 0.2), "wood_d", parent=S.beam)
        S.lp = K.empty("lp", (-2.3, 0, 0.15), parent=S.beam)
        S.rp = K.empty("rp", (2.3, 0, 0.15), parent=S.beam)
        K.box("lpan", (0, 0, 0), (1.9, 1.4, 0.12), "grey", parent=S.lp)
        K.box("rpan", (0, 0, 0), (1.9, 1.4, 0.12), "grey", parent=S.rp)
        S.big, _ = envelope("bigenv", (0, 0, 0.06), "red", "blue", s=1.7, parent=S.lp)
        S.small = []
        for k in range(12):
            g, _ = envelope("se%d" % k, (-0.65 + 0.43 * (k % 4), -0.4 + 0.4 * (k // 4), 0.06), COLS[k % 4],
                            COLS[(k + 1) % 4], s=0.4, parent=S.rp)
            S.small.append(g)
        S.anchors.update(left=(-2.3, 0, 4.6), right=(2.3, 0, 3.6), mid=(0, 0, 4.6))

    def a11(S, u, lt, t):
        shrink = K.ease(K.seg(t, T.w(11, 1), T.w(11, 3)))
        S.big.scale = (K.mix(1.7, 0.7, shrink),) * 3
        many = K.seg(t, T.w(12, 1), T.w(12, 3))
        for k, g in enumerate(S.small):
            K.hide(g, k >= 4 + int(8 * many))
        tilt = 0.25 * shrink * (1 - K.ease(K.seg(t, T.w(12, 3), T.we(12)))) - 0.0
        S.beam.rotation_euler = (0, -tilt, 0)
        for p in (S.lp, S.rp):
            p.rotation_euler = (0, tilt, 0)
        K.cam_orbit((0, 0, 1.8), 18.0 - 1.0 * u, -10 + 8 * u, 12, 30)
    add(T.l0(11), b11, a11, "balance", DESK)

    # ---------------- teaser: the floating storm gate (built in FS-H058) ----------------
    def bt(S):
        import ep_h058 as G
        G.river(S, ships=False)
        G.set_dock(S, 1.0)
        S.gl, S.gr = G.gate("tgl", side=-1), G.gate("tgr", side=1)
        S.G = G

    def at(S, u, lt, t):
        f = K.ease(K.seg(t, T.w(13, 5), T.we(13)))
        for g, sd in ((S.gl, -1), (S.gr, 1)):
            S.G.set_gate(g, sd, 0.9 * f, -0.4)
        K.cam_orbit((0.0, -6.0, 0.0), 140.0 - 8.0 * u, -15 + 8 * u, 58, 28)
    add(T.w(13, 2), bt, at, "teaser", RIVER)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="أربع رسائل", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(1, 4), t1=T.l1(1) + 0.1, text="بلا ترتيب", x=0.5, y=0.13, size=110, bg=W_)
    add(type="text", t0=T.l0(2), t1=T.l1(2) + 0.1, text="إلى صاحبها الصحيح؟", x=0.5, y=0.12, size=100, fill=Y_)
    add(type="card", t0=T.w(3, 5), t1=T.l1(3) + 0.1, text="مئة", x=0.5, y=0.13, size=120, bg=Y_)
    add(type="emoji", t0=T.l0(4), t1=T.l1(4) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(5, 4), t1=T.l1(5) + 0.1, text="صغيرة", anchor="ppl", dy=-60, size=115, bg=W_)
    add(type="card", t0=T.w(6, 1), t1=T.l1(6) + 0.1, text="كل طرق الترتيب", x=0.5, y=0.1, size=95, bg=W_)
    add(type="card", t0=T.w(7, 1), t1=T.l1(7) + 0.1, text="تسع طرق", x=0.5, y=0.1, size=115, bg=G_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="أكثر من ثلث الطرق", x=0.5, y=0.1, size=95, bg=G_)
    add(type="card", t0=T.w(9, 3), t1=T.l1(9) + 0.1, text="لا تكاد تتغير", x=0.5, y=0.12, size=105, bg=W_)
    add(type="card", t0=T.w(10, 2), t1=T.l1(10) + 0.1, text="مئة رسالة", x=0.5, y=0.12, size=105, bg=Y_)
    add(type="card", t0=T.w(10, 5), t1=T.l1(10) + 0.1, text="فوق الثلث بقليل", x=0.5, y=0.21, size=100, bg=G_)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="أصغر", anchor="left", dy=-40, size=110, bg=R)
    add(type="card", t0=T.w(12, 2), t1=T.l1(12) + 0.1, text="أكثر", anchor="right", dy=-40, size=110, bg=Y_)
    add(type="card", t0=T.w(12, 3), t1=T.l1(12) + 0.1, text="يتوازن الأمران", x=0.5, y=0.12, size=105, bg=G_)
    add(type="card", t0=T.l0(13), t1=T.w(13, 2), text="تابعنا", x=0.5, y=0.14, size=115, bg=Y_)
    add(type="card", t0=T.w(13, 5), t1=T.l1(13) + 0.6, text="البوابة العملاقة", x=0.5, y=0.14, size=105, bg=W_)
    return O


def sfx(T):
    return [("tick", 0.1), ("whoosh", T.w(1, 2), -8), ("pop", T.w(1, 4)), ("pop", T.l0(2)), ("whoosh", T.l0(3), -8),
            ("pop", T.w(3, 5)), ("sting", T.l0(4)), ("groan", T.w(5, 4), -10), ("whoosh", T.l0(6), -8),
            ("ding", T.w(7, 1)), ("ding", T.w(8, 2)), ("pop", T.w(9, 3)), ("pop", T.w(10, 2)), ("ding", T.w(10, 5)),
            ("boing", T.w(11, 2), -6), ("pop", T.w(12, 2)), ("ding", T.w(12, 3)), ("ding", T.l0(13)),
            ("splash", T.w(13, 5), -8)]


def music_cues(T):
    return [(0.0, "Quirky_Dog.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before the board of all the ways; lift when the nine light up."""
    return [("muffle", T.l0(4), T.l1(4)), ("cut", T.l0(6) - 0.5, T.l0(6)), ("lift", T.w(7, 1), T.l1(8))]
