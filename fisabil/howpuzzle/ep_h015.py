"""FS-H015 «الخرسانة الرومانية التي تصلح نفسها» — self-healing Roman concrete.

Facts (Seymour, Masic et al., Science Advances 2023, "Hot mixing: mechanistic insights into the durability of ancient
Roman concrete"; Encyclopaedia Britannica "Pantheon"): the Pantheon dome in Rome (about AD 125, so nearly two thousand
years old) is still the largest unreinforced concrete dome; Roman concrete mixed lime, volcanic ash (pozzolana) and
stone; mixing with quicklime ("hot mixing") gets very hot when it meets water and leaves small white lime clasts in the
mix; these were long thought to be a sign of poor mixing; the 2023 study showed that when a crack lets water in, the
water dissolves calcium from the clasts, and the calcium-rich solution hardens (as calcium carbonate) inside the crack
and seals it before it grows; engineers are now testing the idea in modern concrete.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["ألفي", "قائمة", "البانثيون", "روما", "حديد", "الجير", "والرماد", "البركاني", "يسخن", "الحبيبات",
             "البيضاء", "عيوب", "الباحثون", "الشق", "الماء", "فيذيب", "يتصلب", "ويسده", "نفسها", "الحديثة", "المضرب"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
DAY = {"bg": "grad:9fd8ff:ffe6b8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
WARM = {"bg": "grad:ffd9a0:f59a6a", "clouds": False, "vignette": 0.25}
FACT = {"bg": "grad:2a2440:6a4a7a", "clouds": False, "vignette": 0.25}

CLASTS = [(-2.8, 3.6, 0.42), (-1.2, 1.4, 0.36), (0.5, 3.0, 0.5), (2.4, 1.0, 0.38), (3.0, 3.9, 0.3), (-3.2, 0.9, 0.3),
          (1.5, 4.3, 0.28), (-0.4, 0.6, 0.3)]
NEAR = 2                  # the clast next to the crack
CRACK = [(0.15, 5.0), (0.55, 4.2), (0.05, 3.4), (0.45, 2.6), (0.1, 1.9)]


def pantheon(S):
    K.box("ground", (0, 0, -0.3), (90, 90, 0.6), "stone")
    K.cyl("drum", (0, 2, 3.5), 6.0, 7.0, "stone_d", verts=40)
    K.sphere("dome", (0, 2, 7.0), 6.0, "conc_d", seg=40, rings=20)
    K.cyl("oculus", (0, 2, 12.96), 0.9, 0.12, "dark", verts=24)
    K.box("portico", (0, -4.6, 4.2), (9.0, 3.6, 0.8), "stone")
    K.poly_prism("pediment", [(-4.6, 0), (4.6, 0), (0, 1.8)], 3.6, "stone", loc=(0, -4.6, 4.6))
    for k in range(6):
        K.cyl("col%d" % k, (-3.75 + 1.5 * k, -5.8, 1.9), 0.32, 3.8, "white")
    for k in range(5):
        PR.tree("tr%d" % k, (-14 + 7.0 * k, 16, 0), h=3.0, seed=k)
    S.anchors.update(dome=(0, 2, 14.2), front=(0, -6, 6.5))


def slab(S):
    K.box("floor", (0, 0, -0.3), (40, 40, 0.6), "dark")
    S.mat = K.box("matrix", (0, 0, 2.5), (8.0, 2.0, 5.0), "conc_d")
    S.cl = [K.sphere("cl%d" % k, (x, -1.0, z), r, "white", seg=16, rings=10) for k, (x, z, r) in enumerate(CLASTS)]
    for k in range(10):
        K.rock("stone%d" % k, (-3.4 + 0.75 * k, -1.0, 0.4 + 4.2 * ((k * 3) % 5) / 5.0), 0.3, "stone_d", seed=40 + k)
    left = [(x - 0.12, z) for x, z in CRACK]
    right = [(x + 0.12, z) for x, z in CRACK]
    poly = right[::-1] + left              # (x, z) outline of the crack, wedge from the top
    S.crackh = K.empty("crackh", (0, 0, 5.02))
    S.crack = K.poly_prism("crack", [(x, z - 5.02) for x, z in poly][::-1], 2.06, "ink", parent=S.crackh)
    S.fillh = K.empty("fillh", (0, 0, 1.9))
    S.fill = K.poly_prism("fill", [(x, z - 1.9) for x, z in poly][::-1], 2.1, "white", parent=S.fillh)
    S.drops = [K.sphere("dr%d" % k, (0.3, -1.1, 6.0), 0.16, "water", seg=10, rings=6) for k in range(6)]
    S.anchors.update(clast=(CLASTS[NEAR][0], -1.2, CLASTS[NEAR][1] + 0.9), crack=(0.3, -1.2, 5.6), slab=(0, -1.2, 5.6))


def slab_state(S, T, t):
    for k, o in enumerate(S.cl):
        g = K.back_out(K.seg(t, T.w(6, 3) + 0.08 * k, T.w(6, 3) + 0.08 * k + 0.3)) if t < T.l0(9) else 1.0
        if k == NEAR:
            g *= 1.0 - 0.45 * K.ease(K.seg(t, T.w(10, 0), T.l1(10)))
        o.scale = [max(0.02, g)] * 3
        K.hide(o, t < T.w(6, 3) and t < T.l0(9))
    c = K.ease(K.seg(t, T.w(9, 1), T.w(9, 2) + 0.2))
    S.crackh.scale = (1, 1, max(0.02, c))
    K.hide(S.crackh, c <= 0)
    f = K.ease(K.seg(t, T.w(11, 1), T.l1(11)))
    S.fillh.scale = (1, 1, max(0.02, f))
    K.hide(S.fillh, f <= 0)
    on = T.w(9, 5) <= t < T.l1(10)
    for k, d in enumerate(S.drops):
        K.hide(d, not on)
        ph = ((t - T.w(9, 5)) * 1.3 + k / 6.0) % 1.0
        d.location = (0.3 + 0.15 * math.sin(k * 2.1), -1.1, 6.2 - 3.8 * ph)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def bp(S):
        pantheon(S)

    def a0(S, u, lt, t):
        K.cam_path(u, P((0, 0, 6.0), 22, -40, 14, 28), P((0, 0, 6.0), 32, -18, 10, 28))
    add(0.0, bp, a0, "hook", DAY)

    def a2(S, u, lt, t):          # inside, under the dome, looking up to the oculus
        K.cam_path(u, P((0, 2, 9.0), 26, 30, 36, 28), P((0, 2, 9.0), 22, 60, 44, 28))
    add(T.l0(2), bp, a2, "inside", WARM)

    # 4-5 the Roman mix: lime, volcanic ash, stones, and the heat of quicklime with water
    def b4(S):
        K.box("floor", (0, 0, -0.3), (40, 40, 0.6), "sand")
        K.shell("trough", 2.6, 3.0, 1.2, 0.15, "wood", cap="bottom")
        S.lime = K.sphere("lime", (-1.0, 0.5, 0.75), 0.9, "white", scale=(1, 1, 0.5))
        S.ash = K.sphere("ash", (0.9, 0.6, 0.75), 0.9, "grey", scale=(1, 1, 0.5))
        S.stones = [K.rock("st%d" % k, (-0.4 + 0.5 * k, -0.9, 0.9), 0.3, "stone_d", seed=k) for k in range(4)]
        S.rom = K.Bean("rom", (3.6, -0.4, 0), body="red", h=1.1, hat="helmet", rot=-0.8)
        S.steam = [PR.cloud_puff("sm%d" % k, (-1.0 + 0.6 * k, 0.2, 2.0), s=0.6) for k in range(4)]
        S.anchors.update(lime=(-1.0, 0.5, 2.0), ash=(0.9, 0.6, 2.0), stones=(0.4, -1.0, 2.0), heat=(0, 0, 4.0))
    def a4(S, u, lt, t):
        K.cam_path(u, P((0.4, 0, 0.8), 12, -18, 34, 28), P((0.4, 0, 0.8), 10.5, -4, 30, 28))
        S.rom.pose(t, arms=(0.25, 1.0), arms_fwd=(0, 0.6), talk=0.0)
        for k, o in enumerate([S.lime, S.ash] + S.stones):
            o.scale = [max(0.02, K.back_out(K.seg(t, T.w(4, 2) + 0.2 * k, T.w(4, 2) + 0.2 * k + 0.35)))] * 3 \
                if k < 2 else [max(0.02, K.back_out(K.seg(t, T.w(4, 6), T.w(4, 6) + 0.35)))] * 3
        for k, sm in enumerate(S.steam):
            on = t >= T.w(5, 2)
            K.hide(sm, not on)
            ph = ((t - T.w(5, 2)) * 0.6 + k / 4.0) % 1.0
            sm.location = (-1.0 + 0.6 * k, 0.2, 1.6 + 2.4 * ph)
            sm.scale = [0.5 + 0.6 * ph] * 3
    add(T.l0(4), b4, a4, "mix", WARM)

    def bs(S):
        slab(S)

    def as_(S, u, lt, t):
        if t < T.l0(9):
            K.cam_path(K.seg(t, T.l0(6), T.l0(9)), P((0, 0, 2.5), 13, -10, 8, 28), P((0, 0, 2.5), 12, 6, 6, 28))
        elif t < T.l0(12):
            K.cam_path(K.seg(t, T.l0(9), T.l0(12)), P((0.6, 0, 3.6), 8, -6, 10, 28), P((0.4, 0, 3.4), 7, 4, 8, 28))
        else:
            K.cam_path(K.seg(t, T.l0(12), T.l0(13)), P((0, 0, 2.5), 11, -4, 8, 28), P((0, 0, 2.5), 13, 8, 8, 28))
        slab_state(S, T, t)
    add(T.l0(6), bs, as_, "clasts", FACT)

    # 13 modern concrete: test cubes in a lab
    def b13(S):
        K.box("floor", (0, 0, -0.3), (40, 40, 0.6), "white")
        K.box("bench", (0, 0.6, 0.9), (7.0, 2.0, 1.8), "grey")
        S.cubes = [K.box("cube%d" % k, (-2.4 + 1.6 * k, 0.4, 2.2), (0.9, 0.9, 0.9), "conc_d") for k in range(4)]
        S.eng = K.Bean("eng", (3.6, -1.0, 0), body="white", h=1.0, hat="helmet", rot=-0.6)
        S.anchors.update(lab=(0, 0.4, 3.6))
    def a13(S, u, lt, t):
        K.cam_path(u, P((0.4, 0, 1.8), 11, -20, 16, 28), P((0.4, 0, 1.8), 9.5, -6, 14, 28))
        S.eng.pose(t, look=(-0.6, 0), talk=0.0, brow=0.4)
    add(T.l0(13), b13, a13, "today", DAY)

    # 14 tomorrow: a bat and a ball
    def b14(S):
        K.box("grass", (0, 0, -0.3), (40, 40, 0.6), "grass")
        S.bat = K.empty("bat", (0, 0, 0.5), rot=(0, 0, 0.5))
        K.cyl("batb", (0, 0, 0), 0.32, 3.2, "wood", parent=S.bat, rot=(0, math.pi / 2, 0), r2=0.12)
        S.ball = K.sphere("ball", (1.0, -1.4, 0.4), 0.4, "red", seg=20, rings=12)
        S.anchors.update(ball=(1.0, -1.4, 1.4), bat=(-0.6, 0, 1.4))
    def a14(S, u, lt, t):
        K.cam_path(u, P((0.3, -0.4, 0.4), 7, -20, 40, 28), P((0.3, -0.4, 0.4), 6, -6, 36, 28))
        S.ball.location = (1.0, -1.4, 0.4 + 0.3 * abs(math.sin(t * 3)))
    add(T.w(14, 3), b14, a14, "teaser", DAY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 3), text="قرابة 2000 سنة!", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="emoji", t0=T.w(0, 6), t1=T.l1(0) + 0.1, code="1f3db_fe0f", x=0.5, y=0.13, size=150)
    add(type="card", t0=T.w(1, 2), t1=T.l1(1) + 0.1, text="البانتيون", anchor="dome", dy=-40, size=110, bg=Y_)
    add(type="card", t0=T.w(1, 4), t1=T.l1(1) + 0.1, text="روما", x=0.5, y=0.25, size=100, bg=W_)
    add(type="card", t0=T.w(2, 5), t1=T.l1(2) + 0.1, text="لا حديد فيها", x=0.5, y=0.13, size=105, bg=R)
    add(type="card", t0=T.w(3, 1), t1=T.l1(3) + 0.1, text="ما السر؟", x=0.5, y=0.13, size=120, bg=Y_)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="الجير", anchor="lime", dy=-60, size=90, bg=W_)
    add(type="card", t0=T.w(4, 4), t1=T.l1(4) + 0.1, text="رماد البراكين", anchor="ash", dy=-130, size=85, bg=(200, 200, 210))
    add(type="emoji", t0=T.w(4, 5), t1=T.l1(4) + 0.1, code="1f30b", x=0.82, y=0.13, size=120)
    add(type="card", t0=T.w(4, 6), t1=T.l1(4) + 0.1, text="الحجارة", anchor="stones", dy=40, size=85, bg=W_)
    add(type="emoji", t0=T.w(5, 2), t1=T.l1(5) + 0.1, code="1f525", anchor="heat", size=140)
    add(type="emoji", t0=T.w(5, 6), t1=T.l1(5) + 0.1, code="1f4a7", x=0.3, y=0.13, size=120)
    add(type="card", t0=T.w(6, 3), t1=T.l1(8) + 0.1, text="قطع الجير", anchor="clast", dy=-60, size=85, bg=W_)
    add(type="card", t0=T.w(7, 3), t1=T.l1(7) + 0.1, text="من عيوب الصناعة؟", x=0.5, y=0.13, size=100, bg=R)
    add(type="emoji", t0=T.w(8, 2), t1=T.l1(8) + 0.1, code="1f52c", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.w(9, 2), t1=T.l1(9) + 0.1, text="الشق", anchor="crack", dy=-50, size=100, bg=R)
    add(type="emoji", t0=T.w(9, 5), t1=T.l1(10) + 0.1, code="1f4a7", x=0.5, y=0.13, size=130)
    add(type="card", t0=T.w(10, 0), t1=T.l1(10) + 0.1, text="فيذيب", anchor="clast", dy=-60, size=95, bg=B)
    add(type="card", t0=T.w(11, 5), t1=T.l1(11) + 0.1, text="ويسده", x=0.5, y=0.13, size=110, bg=G_)
    add(type="emoji", t0=T.w(12, 1), t1=T.l1(12) + 0.1, code="2705", x=0.5, y=0.13, size=140)
    add(type="emoji", t0=T.w(13, 2), t1=T.l1(13) + 0.1, code="1f3d7", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.l0(14), t1=T.w(14, 3), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y_)
    add(type="emoji", t0=T.l0(14) + 0.1, t1=T.w(14, 3), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(14, 3), t1=T.l1(14) + 0.6, text="غدا: ما ثمن الكرة؟", x=0.5, y=0.14, size=110, bg=W_)
    add(type="emoji", t0=T.w(14, 6), t1=T.l1(14) + 0.6, code="2753", anchor="ball", dy=-50, size=110)
    return O


def sfx(T):
    return [("whoosh", 0.1), ("ding", T.w(0, 6)), ("pop", T.w(1, 2)), ("whoosh", T.l0(2), -6), ("boing", T.w(2, 5)),
            ("sting", T.l0(3)), ("pop", T.w(4, 2)), ("pop", T.w(4, 4)), ("pop", T.w(4, 6)), ("fizz", T.w(5, 2), -6),
            ("pop", T.w(6, 3)), ("groan", T.w(7, 3), -8), ("ding", T.w(8, 2)), ("thud", T.w(9, 2)),
            ("bubble", T.w(9, 5), -8), ("fizz", T.w(10, 0), -10), ("ding", T.w(11, 5)), ("ding", T.w(12, 1)),
            ("clang", T.w(13, 2), -8), ("ding", T.l0(14)), ("boing", T.w(14, 6))]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: a stop on the question; muffled when the crack opens; lifted when it seals itself."""
    return [("cut", T.l1(2), T.w(3, 1)), ("muffle", T.w(9, 1), T.l1(10)), ("lift", T.w(11, 5), T.l1(12))]
