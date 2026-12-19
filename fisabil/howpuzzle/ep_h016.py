"""FS-H016 «كيف ثبتوا برج إيفل بالمسامير الحارة» — hot riveting.

The Eiffel Tower (Paris, 1887-1889): about 18,000 wrought-iron parts held by about 2.5 million rivets
(official site: 2,500,000). A rivet was heated red in a small forge, pushed through the matching holes of two
parts, and its plain tail end hammered into a second head while hot. As it cools the shank shrinks in length
and pulls the two parts hard together (the clamping force of a hot rivet). In summer heat the iron tower grows
by up to about 15 cm (official site).
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["إيفل", "حاره", "باريس", "ألف", "مليوني", "بارد", "الفرن", "أحمر", "رأسا", "يتمدد", "ينكمش",
             "بقوه", "بإحكام", "الصيف", "سنتيمترا", "الذبابة"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
DAY = {"bg": "grad:8fd0ff:ffe2b0", "clouds": True, "sun": (0.5, -0.6, 0.6)}
DUSK = {"bg": "grad:ff9a6a:5a3a8a", "clouds": True}
SHOP = {"bg": "grad:3a2a4a:8a4a3a", "clouds": False, "vignette": 0.35}
FACT = {"bg": "grad:1f2a48:4a5a8a", "clouds": False, "vignette": 0.25}
HOT = {"bg": "grad:ffd27a:ff8a5a", "clouds": False, "sun": (0.2, -0.5, 0.8)}

LV = [(0.0, 5.0), (6.0, 2.9), (14.0, 1.3), (26.0, 0.45)]   # tower levels: (height, half-width)


def tower(S, grow=False):
    K.PAL.update(iron=(0.55, 0.36, 0.26), coal=(0.16, 0.13, 0.12), hotr=(1.0, 0.32, 0.08))
    K.box("ground", (0, 0, -0.3), (160, 160, 0.6), "grass")
    K.box("path", (0, -14, 0.02), (6, 20, 0.04), "sand")
    S.tw = K.empty("tw", (0, 0, 0))
    for (z0, a0), (z1, a1) in zip(LV, LV[1:]):
        for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            K.cyl_between("leg_%d_%d_%d" % (z0, sx, sy), (sx * a0, sy * a0, z0), (sx * a1, sy * a1, z1), 0.28, "iron",
                          parent=S.tw)
        for sx in (1, -1):
            K.cyl_between("bx_%d_%d" % (z0, sx), (sx * a0, -a0, z0), (sx * a1, a1, z1), 0.08, "iron", parent=S.tw)
            K.cyl_between("by_%d_%d" % (z0, sx), (-a0, sx * a0, z0), (a1, sx * a1, z1), 0.08, "iron", parent=S.tw)
            K.cyl_between("cx_%d_%d" % (z0, sx), (sx * a0, a0, z0), (sx * a1, -a1, z1), 0.08, "iron", parent=S.tw)
            K.cyl_between("cy_%d_%d" % (z0, sx), (a0, sx * a0, z0), (-a1, sx * a1, z1), 0.08, "iron", parent=S.tw)
    for k, sx in enumerate((1, -1)):        # the big arches between the legs on the first level
        K.shell("arch%d" % k, 3.6, 3.6, 0.3, 0.25, "iron", loc=(0, sx * 3.6, 2.2), rot=(math.pi / 2, 0, 0),
                a0=0.0, a1=math.pi, parent=S.tw)
    for z, a in LV[1:3]:
        K.box("deck%d" % z, (0, 0, z), (2 * a + 1.0, 2 * a + 1.0, 0.35), "iron", parent=S.tw)
    K.cyl("spire", (0, 0, 27.5), 0.18, 3.0, "iron", parent=S.tw)
    S.rivets = []
    for c, (sx, sy) in enumerate(((1, -1), (-1, -1), (1, 1), (-1, 1))):   # red-hot rivets along every leg
        for j in range(6):
            u = 0.08 + 0.16 * j
            z, a = 6.0 + 8.0 * u, 2.9 + (1.3 - 2.9) * u
            S.rivets.append(K.sphere("rv%d_%d" % (c, j), (sx * (a + 0.28), sy * (a + 0.28), z), 0.2, "hotr"))
    S.anchors.update(top=(0, 0, 29.5), mid=(0, 0, 10.0), rivet=(2.2, -2.5, 9.0), base=(0, -5, 0.5),
                     deck=(2.9, -2.9, 6.3))


def tower_anim(S, T, t, t_riv):
    for j, r in enumerate(S.rivets):
        g = K.back_out(K.seg(t, t_riv + 0.05 * j, t_riv + 0.05 * j + 0.25))
        s = max(0.02, g) * (1.0 + 0.12 * math.sin(6.0 * t + j))
        r.scale = (s, s, s)


# ---------------- the riveting gang ----------------
PL = 0.25      # plate thickness
HOLE = (0.0, 0.0)


def forge(S):
    K.PAL.update(iron=(0.55, 0.36, 0.26), coal=(0.16, 0.13, 0.12), hotr=(1.0, 0.32, 0.08), ember=(1.0, 0.55, 0.1))
    K.box("floor", (0, 0, -0.3), (40, 40, 0.6), "wood_d")
    K.box("wall", (0, 4.0, 3.0), (18, 0.3, 6), "brick")
    # two overlapping iron parts on trestles; one hole through both at x = 1.2
    for k, x in enumerate((-0.8, 3.2)):
        K.box("trestle%d" % k, (x, 0.0, 0.55), (0.3, 1.6, 1.1), "wood")
    S.plate_lo = K.box("plate_lo", (0.2, 0.0, 1.10 + PL / 2), (3.0, 1.2, PL), "iron")
    S.plate_hi = K.box("plate_hi", (2.2, 0.0, 1.10 + PL * 1.5 + 0.01), (3.0, 1.2, PL), "iron")
    K.cyl("hole", (1.2, 0.0, 1.10 + 2 * PL + 0.02), 0.12, 0.02, "coal", verts=16)
    # the forge: a brick box with glowing coals
    K.box("forge", (-3.0, 0.6, 0.5), (1.4, 1.4, 1.0), "brick", bevel=0.04)
    S.coals = [K.sphere("coal%d" % k, (-3.3 + 0.3 * (k % 3), 0.35 + 0.25 * (k // 3), 1.05), 0.16,
                        "ember" if k % 2 else "hotr") for k in range(6)]
    # the rivet, head DOWN: it goes into the hole from below, its plain tail sticks out on top
    S.rv = K.empty("rv", (-3.0, 0.6, 1.25), rot=(math.pi, 0, 0))
    S.rv_cold = K.cyl("rv_sh", (0, 0, 0), 0.1, 0.8, "grey", parent=S.rv, verts=14)
    K.sphere("rv_hd", (0, 0, 0.42), 0.17, "grey", parent=S.rv_cold, scale=(1, 1, 0.6))
    S.rv_hot = K.cyl("rv_shh", (0, 0, 0), 0.1, 0.8, "hotr", parent=S.rv, verts=14)
    K.sphere("rv_hdh", (0, 0, 0.42), 0.17, "hotr", parent=S.rv_hot, scale=(1, 1, 0.6))
    S.head2 = K.sphere("head2", (1.2, 0.0, 1.10 + 2 * PL + 0.08), 0.17, "hotr", scale=(1, 1, 0.6))
    # the gang: heater at the forge, holder at the parts, striker behind with the hammer
    S.heater = K.Bean("heater", (-4.4, -0.2, 0), body="navy", h=1.0, hat="cap", rot=0.7)
    S.holder = K.Bean("holder", (3.0, -1.2, 0), body="teal", h=1.0, hat="cap", rot=0.5)
    S.striker = K.Bean("striker", (1.2, 1.9, 0), body="orange", h=1.0, hat="cap")
    S.hammer = K.empty("hammer", (1.2, 1.0, 1.68))
    K.cyl_between("hm_h", (0, 0, 0), (0, -0.9, 0.0), 0.05, "wood", parent=S.hammer)
    K.box("hm_k", (0, -0.9, 0.1), (0.2, 0.3, 0.3), "dark", parent=S.hammer)
    S.anchors.update(forge=(-3.0, 0.6, 1.9), hole=(1.2, 0.0, 1.8), heater=S.heater.head, holder=S.holder.head,
                     striker=S.striker.head, tail=(1.2, 0.0, 1.9))


def forge_anim(S, T, t):
    hot0, fly0, fly1 = T.w(5, 6), T.l0(6), T.l0(6) + 0.7
    zin = 1.10 - 0.08 + 0.42             # head just under the lower part
    if t < fly0:
        S.rv.location = (-3.0, 0.6, 1.25 + 0.04 * math.sin(6 * t))
    elif t < fly1:
        u = K.ease(K.seg(t, fly0, fly1))
        S.rv.location = (-3.0 + 4.2 * u, 0.6 - 0.6 * u, 1.25 - 0.65 * u + 0.9 * math.sin(math.pi * u))
    else:
        v = K.ease(K.seg(t, fly1, T.w(6, 3) + 0.2))
        S.rv.location = (1.2, 0.0, 0.6 + (zin - 0.6) * v)
    hot = t >= hot0
    K.hide(S.rv_cold, hot)
    K.hide(S.rv_hot, not hot)
    for k, c in enumerate(S.coals):
        s = 1.0 + 0.12 * math.sin(7 * t + k)
        c.scale = (s, s, s)
    # three blows at line 7: the tail spreads into a second head
    b0 = T.w(7, 2)
    sw = 0.0
    for tb in (b0, b0 + 0.45, b0 + 0.9):
        if abs(t - tb) < 0.22:
            sw = max(sw, 1.0 - abs(t - tb) / 0.22)
    raised = 0.0 if t < T.l0(7) else 1.0 - sw
    S.hammer.rotation_euler = (-0.9 * raised, 0, 0)
    g = K.ease(K.seg(t, b0, b0 + 1.1))
    S.head2.scale = (max(0.02, g), max(0.02, g), max(0.02, 0.6 * g))
    K.hide(S.head2, t < b0)
    S.heater.pose(t, arms=(0.25, 1.1) if t < fly1 else (0.25, 0.25), look=(0.3, 0), brow=0.4 if hot else 0.0)
    S.holder.pose(t, arms=(1.0, 1.0) if T.l0(6) <= t < T.l1(7) else (0.25, 0.25), look=(-0.4, 0))
    S.striker.pose(t, arms=(1.2 * raised + 0.3, 0.25) if t >= T.l0(7) else (0.25, 0.25), look=(0, -0.3),
                   mouth=0.6 if sw > 0.5 else 0.2)


# ---------------- the cut-away: hot rivet shrinks and clamps ----------------
def cut(S):
    K.PAL.update(iron=(0.55, 0.36, 0.26), hotr=(1.0, 0.32, 0.08))
    K.box("floor", (0, 0, -0.3), (40, 40, 0.6), "dark")
    S.top = K.box("ptop", (0, 0, 3.6), (6.0, 1.6, 1.0), "iron")
    S.bot = K.box("pbot", (0, 0, 2.2), (6.0, 1.6, 1.0), "iron")
    S.riv_hot = K.empty("riv_hot", (0, 0, 2.9))
    S.riv_cold = K.empty("riv_cold", (0, 0, 2.9))
    for nm, par, m in (("h", S.riv_hot, "hotr"), ("c", S.riv_cold, "grey")):
        K.cyl("sh_" + nm, (0, 0, 0), 0.42, 2.6, m, parent=par, verts=20)
        K.sphere("ht_" + nm, (0, 0, 1.3), 0.75, m, parent=par, scale=(1, 1, 0.55))
        K.sphere("hb_" + nm, (0, 0, -1.3), 0.75, m, parent=par, scale=(1, 1, 0.55))
    S.arr = [PR.arrow3d("aw_dn", (0, -1.2, 6.0), (0, -1.2, 4.5), m="yellow", r=0.16, head=0.5),
             PR.arrow3d("aw_up", (0, -1.2, 0.0), (0, -1.2, 1.5), m="yellow", r=0.16, head=0.5)]
    S.anchors.update(riv=(0, -0.8, 2.9), topp=(2.2, -0.8, 3.6), botp=(2.2, -0.8, 2.2), gap=(-2.4, -0.8, 2.9),
                     arrtop=(0, -1.2, 6.2))


def cut_state(S, T, t):
    """gap between the parts closes as the hot rivet cools and shortens."""
    cool = K.ease(K.seg(t, T.w(9, 4), T.w(10, 2)))
    gap = 0.28 * (1 - K.ease(K.seg(t, T.w(10, 0), T.w(11, 0))))
    S.top.location = (0, 0, 3.1 + 0.5 + gap / 2)
    S.bot.location = (0, 0, 2.7 - 0.5 - gap / 2)
    grow = 1.0 + 0.06 * K.ease(K.seg(t, T.w(9, 1), T.w(9, 3) + 0.3)) * (1 - cool)
    s = grow * (1.0 + gap * 0.0)
    for r in (S.riv_hot, S.riv_cold):
        r.scale = (s, s, (2.6 + 2 * 0.0 + gap) / 2.6 * s)
    hot = t < T.w(9, 5)
    K.hide(S.riv_hot, not hot)
    K.hide(S.riv_cold, hot)
    on = T.w(10, 4) <= t
    for a in S.arr:
        K.hide(a, not on)


# ---------------- summer: the whole tower grows ----------------
def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def bt(S):
        tower(S)

    def a0(S, u, lt, t):
        if t < T.l0(1):
            K.cam_path(K.seg(t, 0, T.l0(1)), P((1.6, -2.0, 9.5), 15, -24, 6, 28), P((1.2, -1.6, 9.5), 17, -14, 8, 28))
        elif t < T.l0(2):
            K.cam_path(K.seg(t, T.l0(1), T.l0(2)), P((0, 0, 13.0), 64, -26, 8, 28), P((0, 0, 13.0), 58, -14, 8, 28))
        else:
            K.cam_path(K.seg(t, T.l0(2), T.l0(4)), P((0, 0, 10.0), 34, -40, 22, 28), P((1.0, -1.0, 9.0), 22, -30, 18, 28))
        tower_anim(S, T, t, -1.0 if t < T.l0(1) else T.w(3, 4))
    add(0.0, bt, a0, "tower", DAY)

    def bf(S):
        forge(S)

    def af(S, u, lt, t):
        if t < T.l0(6):
            K.cam_path(K.seg(t, T.l0(4), T.l0(6)), P((-3.2, 0.3, 1.2), 8.5, -10, 20, 28), P((-3.2, 0.3, 1.2), 7.5, -4, 22, 28))
        elif t < T.l0(7):
            K.cam_path(K.seg(t, T.l0(6), T.l0(7)), P((-0.9, 0.2, 1.3), 10, -10, 24, 28), P((0.6, 0.1, 1.4), 8, -4, 26, 28))
        else:
            K.cam_path(K.seg(t, T.l0(7), T.l0(8)), P((1.2, 0.0, 1.6), 6.5, -20, 22, 28), P((1.2, 0.0, 1.6), 5.5, -12, 26, 28))
        forge_anim(S, T, t)
    add(T.l0(4), bf, af, "forge", SHOP)

    def bc(S):
        cut(S)

    def ac(S, u, lt, t):
        K.cam_path(K.seg(t, T.l0(8), T.l1(11)), P((0, 0, 3.0), 15, -10, 6, 28), P((0, 0, 3.0), 14, 6, 6, 28))
        cut_state(S, T, t)
    add(T.l0(8), bc, ac, "cut", FACT)

    def bs(S):
        tower(S)
        S.sun = K.sphere("sunb", (-18, 30, 40), 4.0, "yellow")

    def as_(S, u, lt, t):
        K.cam_path(u, P((0, 0, 13.0), 60, -16, 6, 28), P((0, 0, 14.0), 56, -6, 6, 28))
        g = 1.0 + 0.04 * K.ease(K.seg(t, T.w(12, 2), T.w(13, 2)))   # drawn ~70x the real 15 cm, to be seen
        S.tw.scale = (1, 1, g)
        tower_anim(S, T, t, -10)
    add(T.l0(12), bs, as_, "summer", HOT)

    def bq(S):
        K.box("ground", (0, 0, -0.3), (160, 160, 0.6), "grass")
        K.box("bed", (0, 0, 0.05), (60, 2.2, 0.1), "stone_d")
        for sx in (-1, 1):
            K.box("rail%d" % (sx > 0), (0, sx * 0.6, 0.18), (60, 0.12, 0.16), "grey")
        S.trains = []
        for k, (x, c) in enumerate(((-5.5, "red"), (5.5, "blue"))):
            e = K.empty("train%d" % k, (x, 0, 0))
            K.box("body%d" % k, (0, 0, 1.3), (4.0, 1.9, 2.0), c, parent=e, bevel=0.08)
            K.box("cab%d" % k, (-1.3 * (1 if k == 0 else -1), 0, 2.7), (1.2, 1.7, 0.9), c, parent=e, bevel=0.05)
            K.box("win%d" % k, (2.01 * (1 if k == 0 else -1), 0, 1.6), (0.05, 1.3, 0.6), "glass", parent=e)
            for wx in (-1.3, 0.0, 1.3):
                for sy in (-1, 1):
                    K.cyl("wh%d_%d_%d" % (k, int(wx * 10), sy), (wx, sy * 0.95, 0.45), 0.35, 0.15, "dark",
                          rot=(math.pi / 2, 0, 0), parent=e, verts=14)
            S.trains.append(e)
        S.anchors.update(fly=(-3.0, 0, 3.4), mid=(0, 0, 3.0))

    def aq(S, u, lt, t):
        K.cam_path(u, P((0, 0, 1.6), 23, -16, 16, 28), P((0, 0, 1.6), 21, -6, 14, 28))
        d = 1.6 * K.ease(u)
        S.trains[0].location = (-5.5 + d, 0, 0)
        S.trains[1].location = (5.5 - d, 0, 0)
    add(T.w(14, 4), bq, aq, "teaser", DAY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    HOT_ = (255, 140, 70)
    add(type="text", t0=0.0, t1=T.w(0, 4), text="مسامير حارة؟", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="emoji", t0=T.w(0, 4), t1=T.l1(0) + 0.1, code="1f525", anchor="rivet", dx=-150, size=130)
    add(type="card", t0=T.w(1, 3), t1=T.l1(1) + 0.1, text="باريس", anchor="top", dy=-60, size=105, bg=W_)
    add(type="card", t0=T.w(2, 2), t1=T.l1(2) + 0.1, text="18,000", x=0.5, y=0.13, size=125, bg=Y_)
    add(type="card", t0=T.w(2, 5), t1=T.l1(2) + 0.1, text="قطعة حديد", x=0.5, y=0.22, size=90, bg=W_)
    add(type="card", t0=T.w(3, 3), t1=T.l1(3) + 0.1, text="2,000,000+", x=0.5, y=0.13, size=120, bg=HOT_)
    add(type="card", t0=T.w(3, 5), t1=T.l1(3) + 0.1, text="مسمار", x=0.5, y=0.22, size=90, bg=W_)
    add(type="emoji", t0=T.w(4, 4), t1=T.l1(4) + 0.1, code="2744_fe0f", x=0.4, y=0.13, size=130)
    add(type="emoji", t0=T.w(4, 4) + 0.15, t1=T.l1(4) + 0.1, code="274c", x=0.6, y=0.13, size=120)
    add(type="card", t0=T.w(5, 5), t1=T.l1(5) + 0.1, text="الفرن", anchor="forge", dy=-90, size=95, bg=HOT_)
    add(type="emoji", t0=T.w(5, 8), t1=T.l1(5) + 0.1, code="1f525", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.w(6, 4), t1=T.l1(6) + 0.1, text="الثقب", anchor="hole", dy=-170, size=90, bg=W_)
    add(type="emoji", t0=T.w(7, 0), t1=T.l1(7) + 0.1, code="1f528", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.w(7, 6), t1=T.l1(7) + 0.1, text="رأس جديد", anchor="tail", dy=110, size=85, bg=Y_)
    add(type="emoji", t0=T.l0(8), t1=T.l1(8) + 0.1, code="1f914", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.w(9, 3), t1=T.w(9, 4), text="يتمدد", x=0.5, y=0.13, size=115, bg=HOT_)
    add(type="card", t0=T.w(9, 6), t1=T.l1(9) + 0.1, text="ينكمش", x=0.5, y=0.13, size=115, bg=B)
    add(type="card", t0=T.w(10, 4), t1=T.l1(11) + 0.1, text="يشد القطعتين", anchor="arrtop", dy=-60, size=85, bg=Y_)
    add(type="emoji", t0=T.w(11, 1), t1=T.l1(11) + 0.1, code="2705", anchor="gap", dx=60, size=120)
    add(type="emoji", t0=T.w(12, 1), t1=T.l1(13) + 0.1, code="2600_fe0f", x=0.84, y=0.24, size=150)
    add(type="card", t0=T.w(13, 2), t1=T.l1(13) + 0.1, text="15 سنتيمترا", anchor="top", dy=-60, size=100, bg=Y_)
    add(type="card", t0=T.l0(14), t1=T.w(14, 4), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y_)
    add(type="emoji", t0=T.l0(14) + 0.1, t1=T.w(14, 4), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="لغز الغد", x=0.5, y=0.14, size=110, bg=W_)
    add(type="emoji", t0=T.w(14, 7), t1=T.l1(14) + 0.6, code="1fab0", anchor="fly", size=110)
    return O


def sfx(T):
    b0 = T.w(7, 2)
    return [("whoosh", 0.1), ("fizz", T.w(0, 4), -8), ("riser", T.l0(1), -12), ("pop", T.w(2, 2)), ("pop", T.w(3, 3)),
            ("groan", T.w(4, 4), -10), ("fizz", T.w(5, 6), -6), ("whoosh", T.l0(6), -4), ("clang", T.w(6, 3), -6),
            ("clang", b0, -2), ("clang", b0 + 0.45, -3), ("clang", b0 + 0.9, -2), ("sting", T.l0(8)),
            ("fizz", T.w(9, 3), -8), ("tick", T.w(9, 6)), ("thud", T.w(10, 4), -4), ("ding", T.w(11, 1)),
            ("riser", T.w(12, 2), -10), ("ding", T.w(13, 2)), ("ding", T.l0(14)), ("whoosh", T.w(14, 4), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled under the question; a stop before the answer; lifted on the summer growth."""
    return [("muffle", T.l0(8), T.l1(8)), ("cut", T.l1(8), T.l0(9)), ("lift", T.l0(12), T.l1(13))]
