"""FS-Q061 «لغز التاجر وأثقال الميزان» — Bachet's weights problem.

With a two-pan balance and weights placed on one pan only, weighing every whole kilogram from 1 to 40 needs the
doubling weights 1, 2, 4, 8, 16, 32: six weights. If weights may go on BOTH pans (a weight beside the goods
subtracts), four suffice: 1, 3, 9 and 27 kg (each three times the one before; 1 + 3 + 9 + 27 = 40). Example: 2 kg =
the 3 on one pan against the goods plus the 1 on the other. The problem appears in Fibonacci's Liber Abaci (1202) and
in Bachet's 1612 puzzle book, so it is several hundred years old.
Sources: Wikipedia "Balanced ternary" (Bachet's weights); MathWorld "Weighing" (Bachet de Meziriac 1612);
Fibonacci, Liber Abaci (1202).
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["البضاعة", "أربعين", "الكفتين", "أقل", "أوزانها", "ستة", "الحيلة", "أربعة", "الواحد", "الثلاثة",
             "التسعة", "والعشرون", "أضعاف", "الفرق", "الأربعين", "مئات", "الشوك", "الإغلاق"]

WARM = {"bg": "grad:ffe1c0:ff9f7a", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:221430:4a2a3c", "clouds": False, "vignette": 0.45}
MINT = {"bg": "grad:d6fff0:8fd8c0", "clouds": False, "vignette": 0.2}
OLD = {"bg": "grad:f2dfb4:c9a26a", "clouds": False, "vignette": 0.35}
SKY = {"bg": "grad:8fd0ff:fff2d8", "clouds": True, "sun": (0.5, -0.6, 0.6)}

PX = 1.8     # pan offset from the post
BX = 0.8     # balance position on the counter


def weight(name, kg, loc=(0, 0, 0), parent=None):
    """a brass weight whose volume grows with its mass (radius ~ cube root)."""
    r = 0.22 * kg ** (1 / 3)
    g = K.empty(name, loc, parent=parent)
    K.cyl(name + "_b", (0, 0, 0.6 * r), r, 1.2 * r, "gold", parent=g, verts=24)
    K.sphere(name + "_k", (0, 0, 1.35 * r), 0.3 * r, "coin_d", parent=g)
    return g


def sack(name, loc=(0, 0, 0), parent=None, s=1.0):
    g = K.empty(name, loc, parent=parent, scale=s)
    K.sphere(name + "_s", (0, 0, 0.35), 0.38, "camel", parent=g, scale=(1, 1, 1.0))
    K.torus(name + "_t", (0, 0, 0.62), 0.12, 0.04, "wood_d", parent=g)
    return g


def balance(S, loc=(0, 0, 0)):
    g = K.empty("bal", loc)
    K.cyl("bal_base", (0, 0, 0.1), 0.8, 0.2, "wood_d", parent=g, verts=24)
    K.cyl("bal_post", (0, 0, 1.4), 0.1, 2.6, "coin_d", parent=g, verts=12)
    S.beam = K.empty("beam", (0, 0, 2.7), parent=g)
    K.box("beam_b", (0, 0, 0), (2 * PX + 0.3, 0.12, 0.12), "coin_d", parent=S.beam)
    S.pans = []
    for sd in (-1, 1):
        hook = K.empty("hook%d" % sd, (sd * PX, 0, 0), parent=S.beam)
        pan = K.empty("pan%d" % sd, (0, 0, -1.6), parent=hook)
        for k in range(3):
            a = 2 * math.pi * k / 3
            K.cyl_between("str%d%d" % (sd > 0, k), (0, 0, 1.6), (0.6 * math.cos(a), 0.6 * math.sin(a), 0.05), 0.015,
                          "ink", parent=pan, verts=5)
        K.cyl("plate%d" % sd, (0, 0, 0), 0.75, 0.08, "gold", parent=pan, verts=32)
        S.pans.append((hook, pan))
    x0, y0, z0 = loc
    S.anchors.update(left=(x0 - PX, y0, z0 + 0.6), right=(x0 + PX, y0, z0 + 0.6), beam=(x0, y0, z0 + 2.6))
    return g


def tilt(S, a):
    """a > 0: the right pan goes down. Pans stay level (hooks counter-rotate)."""
    S.beam.rotation_euler.y = a
    for hook, pan in S.pans:
        hook.rotation_euler.y = -a


def shop(S):
    K.box("floor", (0, 0, -0.05), (40, 30, 0.1), "wood")
    K.box("counter", (0, 0.2, 0.5), (7.0, 1.6, 1.0), "wood_d", bevel=0.05)
    K.box("wall", (0, 4.0, 2.5), (40, 0.2, 5.0), "cream")
    balance(S, (BX, 0, 1.0))
    S.boss = K.Bean("trader", (-2.7, 1.0, 0.0), body="purple", h=1.2, beard=True, hat="turban", rot=0.4)
    S.goods = sack("goods", (0, 0, 0.05), parent=S.pans[0][1], s=0.9)
    S.anchors.update(trader=(-2.7, 1.0, 3.2))


def _q(*a):
    """run the calls of a one-line anim and return no dyn dict."""
    return None


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- the trader, the goods and the two-pan balance ----------------
    def a0(S, u, lt, t):
        tilt(S, -0.12 * (1 - K.ease(K.seg(t, T.l0(1), T.l1(1)))))
        S.boss.pose(t, talk=0.5 if t < T.l1(0) else 0.0, arms=(0.4, 1.0), look=(0, -0.3))
        K.cam_orbit((0.3, 0, 2.0), 22.0 - 1.0 * u, -8 + 8 * u, 8, 30)
    add(0.0, shop, a0, "shop", WARM)
    add(T.l0(4), shop, lambda S, u, lt, t: _q(tilt(S, 0.0), S.boss.pose(t, brow=0.5),
                                          K.cam_orbit((0.3, 0, 2.0), 21.0, 0, 8, 30)), "pause", DARK)

    # ---------------- most people double: one, two, four ... six weights ----------------
    def b5(S):
        K.box("floor", (0, 0, -0.05), (40, 30, 0.1), "wood_d")
        K.box("shelf0", (0, 0, 0.9), (5.4, 1.6, 0.12), "wood")
        K.box("shelf1", (0, 0, 3.3), (5.4, 1.6, 0.12), "wood")
        for sd in (-1, 1):
            K.box("leg%d" % sd, (sd * 2.6, 0, 2.0), (0.14, 1.4, 4.0), "wood")
        pos = [(-1.7 + 1.7 * (k % 3), 0, 0.96 + 2.4 * (k // 3)) for k in range(6)]
        S.ws = [weight("bw%d" % k, 2 ** k, pos[k]) for k in range(6)]
        S.anchors.update({"w%d" % k: (p[0], 0, p[2] + 1.3) for k, p in enumerate(pos)})

    def a5(S, u, lt, t):
        for k, w in enumerate(S.ws):
            tk = (T.w(5, 3), T.w(5, 4), T.w(5, 5))[k] if k < 3 else T.l0(6) + 0.2 * (k - 3)
            w.scale = (K.back_out(K.seg(t, tk, tk + 0.35)),) * 3
        K.cam_orbit((0, 0, 2.6), 16.0 - 1.0 * u, -6, 8, 30)
    add(T.l0(5), b5, a5, "double", MINT)

    # ---------------- the trick: weights on both pans; four weights: 1, 3, 9, 27 ----------------
    def b7(S):
        shop(S)
        S.mv = weight("mv", 1, (0, 0.2, 0.08), parent=S.pans[1][1])
        xs = (-2.3, -1.4, -0.2, 1.4)
        S.ws = [weight("tw%d" % k, 3 ** k, (xs[k], -0.6, 1.0)) for k in range(4)]
        S.anchors.update({"t%d" % k: (xs[k], -0.6, 1.9 + 0.35 * k) for k in range(4)})

    def a7(S, u, lt, t):
        f = K.ease(K.seg(t, T.w(7, 3), T.l1(7)))
        S.mv.parent = S.pans[1][1]
        S.mv.location = (K.mix(0.0, -2 * PX, f), 0.2, 0.08 + 1.0 * math.sin(math.pi * f))
        tilt(S, 0.08 * (1 - f))
        for k, w in enumerate(S.ws):
            tk = (T.w(9, 0), T.w(9, 1), T.w(9, 2), T.w(9, 3))[k]
            w.scale = (K.back_out(K.seg(t, tk, tk + 0.35)),) * 3
            K.hide(w, t < T.l0(8))
        S.boss.pose(t, arms=(1.2, 1.2) if t >= T.l0(8) else (0.3, 0.3), mouth=0.4 if t >= T.l0(8) else 0.0)
        g = K.ease(K.seg(t, T.l0(8), T.w(8, 1)))
        K.cam_orbit((K.mix(0.3, 0.0, g), K.mix(0, -0.6, g), K.mix(2.0, 1.8, g)), K.mix(21.0, 18.0, g), 0, K.mix(8, 14, g), 30)
    add(T.l0(7), b7, a7, "trick", WARM)

    # ---------------- each weight three times the one before ----------------
    def b10(S):
        K.box("floor", (0, 0, -0.05), (40, 30, 0.1), "wood_d")
        xs = (-2.1, -1.1, 0.3, 2.0)
        S.ws = [weight("gw%d" % k, 3 ** k, (xs[k], 0, 0)) for k in range(4)]
        S.stack = []
        for k in range(1, 4):
            for j in range(3):
                S.stack.append((k, weight("sk%d%d" % (k, j), 3 ** (k - 1),
                                                    (xs[k] + (j - 1) * 0.55 * (3 ** (k - 1)) ** (1 / 3), -1.5, 0))))

    def a10(S, u, lt, t):
        for k, w in S.stack:
            K.hide(w, t < T.w(10, 2) + 0.4 * (k - 1))
        K.cam_orbit((0, -0.6, 0.6), 17.0 - 1.0 * u, 0, 24, 30)
    add(T.l0(10), b10, a10, "triple", MINT)

    # ---------------- two kilograms: three on one pan, one beside the goods ----------------
    def b11(S):
        shop(S)
        S.three = weight("w3", 3, (0, 0, 0.08), parent=S.pans[1][1])
        S.one = weight("w1", 1, (0.35, 0.2, 0.08), parent=S.pans[0][1])
        S.goods.location.x = -0.25
        S.goods.scale = (0.8, 0.8, 0.8)

    def a11(S, u, lt, t):
        K.hide(S.three, t < T.w(11, 4))
        K.hide(S.one, t < T.w(11, 7))
        a = 0.0
        if t >= T.w(11, 4):
            a = 0.12
        if t >= T.w(11, 7):
            a = 0.12 * (1 - K.ease(K.seg(t, T.w(11, 7), T.w(11, 7) + 0.8)))
        tilt(S, a)
        S.boss.pose(t, arms=(0.4, 1.0))
        K.cam_orbit((0.3, -0.2, 2.0), 21.0 - 1.0 * u, -6 + 8 * u, 8, 30)
    add(T.l0(11), b11, a11, "two", WARM)

    # ---------------- all four together weigh forty; an old puzzle ----------------
    def b13(S):
        shop(S)
        S.goods.scale = (1.5, 1.5, 1.5)
        xs = ((-0.35, -0.3), (0.35, -0.3), (-0.3, 0.35), (0.3, 0.35))
        S.fw = [weight("fw%d" % k, 3 ** k, (xs[k][0], xs[k][1], 0.05), parent=S.pans[1][1]) for k in range(4)]

    def a13(S, u, lt, t):
        for k, w in enumerate(S.fw):
            tk = T.l0(13) + 0.25 * k
            w.scale = (K.back_out(K.seg(t, tk, tk + 0.3)),) * 3
        tilt(S, -0.12 * (1 - K.ease(K.seg(t, T.l0(13) + 0.6, T.w(13, 6)))))
        S.boss.pose(t, arms=(1.0, 1.0), mouth=0.4 if t > T.w(13, 6) else 0.0, brow=0.4)
        K.cam_orbit((0.3, 0, 2.0), 20.0 - 1.0 * u, -4, 8, 30)
    add(T.l0(13), b13, a13, "forty", WARM)

    def b14(S):
        K.box("desk", (0, 0, -0.05), (40, 30, 0.1), "wood_d")
        S.page = K.box("page", (0, 0, 0.03), (4.2, 5.6, 0.06), "cream")
        for k in range(7):
            K.box("ln%d" % k, (0, 1.9 - 0.45 * k, 0.07), (3.2 - 0.5 * (k % 2), 0.07, 0.02), "wood_d")
        K.box("bar", (0, -1.8, 0.09), (2.4, 0.06, 0.03), "wood_d")
        K.cyl("bpost", (0, -2.05, 0.09), 0.05, 0.03, "wood_d")
        for sd in (-1, 1):
            K.cyl("bpan%d" % sd, (sd * 1.1, -2.2, 0.09), 0.35, 0.03, "wood_d", r2=0.25)
        K.cyl("ink", (2.6, 1.5, 0.3), 0.3, 0.6, "ink", verts=16)
        K.cyl_between("quill", (2.6, 1.5, 0.5), (3.2, 2.4, 2.0), 0.05, "white")

    def a14(S, u, lt, t):
        K.cam_orbit((0, 0, 0), 9.5 - 1.0 * u, 0, 70, 30)
    add(T.l0(14), b14, a14, "old", OLD)

    # ---------------- teaser: burrs on a dog (FS-H062) ----------------
    def bt(S):
        import ep_h062 as V
        V.walk(S)

    def at(S, u, lt, t):
        S.dog.walk(t)
        K.cam_orbit((1.0, 0, 1.4), 13.0 - 1.0 * u, -20 + 10 * u, 8, 30)
    add(T.w(15, 3), bt, at, "teaser", SKY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90)
    add(type="card", t0=T.w(0, 7), t1=T.l1(0) + 0.1, text="أربعين كيلو", x=0.5, y=0.12, size=110, bg=Y_)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="ميزان الكفتين", x=0.5, y=0.12, size=105, bg=W_)
    add(type="text", t0=T.l0(2), t1=T.l1(3) + 0.1, text="ما أقل عدد الأثقال؟", x=0.5, y=0.12, size=100, fill=Y_)
    add(type="card", t0=T.l0(3), t1=T.l1(3) + 0.1, text="وما أوزانها؟", x=0.5, y=0.21, size=100, bg=W_)
    add(type="emoji", t0=T.l0(4), t1=T.l1(4) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    for k, (txt, wi) in enumerate((("واحد", 3), ("اثنين", 4), ("أربعة", 5))):
        add(type="card", t0=T.w(5, wi), t1=T.l1(5) + 0.1, text=txt, anchor="w%d" % k, dy=-40, size=80, bg=W_)
    add(type="card", t0=T.w(6, 1), t1=T.l1(6) + 0.1, text="ستة أثقال", x=0.5, y=0.12, size=110, bg=R)
    add(type="card", t0=T.w(7, 5), t1=T.l1(7) + 0.1, text="في الكفتين", x=0.5, y=0.12, size=110, bg=G_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="أربعة", x=0.5, y=0.12, size=120, bg=G_)
    for k, (txt, wi) in enumerate((("الواحد", 0), ("الثلاثة", 1), ("التسعة", 2), ("السبعة والعشرون", 3))):
        add(type="card", t0=T.w(9, wi), t1=T.l1(9) + 0.1, text=txt, anchor="t%d" % k, dy=-50 - 45 * (k % 2),
            size=70, bg=Y_)
    add(type="card", t0=T.w(10, 2), t1=T.l1(10) + 0.1, text="ثلاثة أضعاف", x=0.5, y=0.12, size=110, bg=W_)
    add(type="card", t0=T.w(11, 1), t1=T.l1(11) + 0.1, text="كيلوين", x=0.5, y=0.12, size=110, bg=Y_)
    add(type="card", t0=T.w(11, 4), t1=T.l1(11) + 0.1, text="الثلاثة", anchor="right", dy=70, size=85, bg=W_)
    add(type="card", t0=T.w(11, 7), t1=T.l1(11) + 0.1, text="الواحد", anchor="left", dy=70, size=85, bg=W_)
    add(type="card", t0=T.w(12, 0), t1=T.l1(12) + 0.1, text="الفرق", x=0.5, y=0.21, size=110, bg=G_)
    add(type="card", t0=T.w(13, 6), t1=T.l1(13) + 0.1, text="حتى الأربعين", x=0.5, y=0.12, size=110, bg=G_)
    add(type="card", t0=T.w(14, 3), t1=T.l1(14) + 0.1, text="مئات السنين", x=0.5, y=0.12, size=110, bg=W_)
    add(type="card", t0=T.l0(15), t1=T.w(15, 6), text="تابعنا", x=0.5, y=0.14, size=115, bg=Y_)
    add(type="card", t0=T.w(15, 6), t1=T.l1(15) + 0.6, text="شريط الإغلاق", x=0.5, y=0.14, size=110, bg=W_)
    return O


def sfx(T):
    return [("coins", 0.2, -10), ("pop", T.w(0, 7)), ("clang", T.w(1, 1), -8), ("pop", T.l0(2)),
            ("sting", T.l0(4)), ("pop", T.w(5, 3)), ("pop", T.w(5, 4)), ("pop", T.w(5, 5)), ("groan", T.w(6, 1), -10),
            ("whoosh", T.w(7, 3), -8), ("ding", T.w(8, 2)), ("pop", T.w(9, 0)), ("pop", T.w(9, 1)), ("pop", T.w(9, 2)),
            ("pop", T.w(9, 3)), ("pop", T.w(10, 2)), ("clang", T.w(11, 4), -8), ("clang", T.w(11, 7), -8),
            ("ding", T.w(12, 0)), ("ding", T.w(13, 6)), ("pop", T.w(14, 3)), ("ding", T.l0(15)), ("pop", T.w(15, 6))]


def music_cues(T):
    return [(0.0, "Fluffing_a_Duck.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before the trick; lift on the four weights."""
    return [("muffle", T.l0(4), T.l1(4)), ("cut", T.l0(7) - 0.5, T.l0(7)), ("lift", T.l0(8), T.l1(9))]
