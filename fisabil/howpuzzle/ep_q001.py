"""FS-Q001 «لغز الجمال السبعة عشر» — the classic 17-camels inheritance puzzle.

Maths (checked): 1/2 + 1/3 + 1/9 = 9/18 + 6/18 + 2/18 = 17/18, so the will never hands out the whole herd.
With 18 camels the shares are 9, 6 and 2 (= 17) and the borrowed camel goes back.
Viewer challenge: 11 camels, 1/2 + 1/4 + 1/6 = 11/12 -> borrow one: 6 + 3 + 2 = 11, it works.
"""
import math
import random

try:
    import kit3d as K
except ImportError:      # post.py imports this file outside Blender
    K = None

HIGHLIGHT = ["سبعة", "عشر", "مستحيلة", "النصف", "الثلث", "التسع", "والتسع", "نصفها", "وثلثها", "وتسعها", "ثمانية", "ونصف", "ذبح", "بيع", "كسر", "دقيقة",
             "ضحك", "تسعة", "ستة", "اثنان", "والسر", "الناقص", "أحد", "التعليقات", "تابعنا", "الحل", "جوابك"]

P = lambda target, dist, yaw, pitch, lens=32: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
SONS = (("blue", 1.35), ("green", 1.15), ("orange", 0.95))      # eldest, middle, youngest
SHARE_COL = ("blue", "green", "red")
WHITE_CAMEL = (0.97, 0.93, 0.85)


def look(base=None, **kw):
    d = dict(base or {"bg": "desert", "sun": (0.45, -0.6, 0.55)})
    d.update(kw)
    return d


DAY = look()
SUNSET = look(bg="sunset", sun=(-0.7, 0.4, 0.12))
DUSK = look(bg="dusk", sun=(-0.7, 0.5, 0.08), sat=1.2)


# ============================ building blocks ============================
def desert(S, size=260, dunes=True, palms=True, seed=3):
    K.box("ground", (0, 0, -0.5), (size, size, 1), "sand")
    rnd = random.Random(seed)
    if dunes:
        for i in range(14):
            a = rnd.uniform(0, 2 * math.pi)
            r = rnd.uniform(45, 110)
            K.sphere("dune%d" % i, (r * math.cos(a), abs(r * math.sin(a)) + 20, -2), rnd.uniform(14, 26),
                     "sand_d" if i % 2 else "sand", scale=(1.6, 1.0, 0.28), seg=20, rings=10)
    if palms:
        for i, (x, y) in enumerate(((-16, 22), (-20, 27), (19, 30), (24, 24))):
            palm("palm%d" % i, (x, y, 0), h=rnd.uniform(6, 8))
    for i in range(10):
        K.rock("st%d" % i, (rnd.uniform(-30, 30), rnd.uniform(-10, 30), 0), rnd.uniform(0.3, 0.7), "stone_d", seed=i)


def palm(name, loc, h=7):
    root = K.empty(name, loc)
    for k in range(6):
        K.cyl(name + "_t%d" % k, (0.06 * k * k * 0.1, 0, h * (k + 0.5) / 6), 0.35 - 0.03 * k, h / 6 + 0.05, "wood",
              parent=root)
    for k in range(7):
        a = 2 * math.pi * k / 7
        K.sphere(name + "_l%d" % k, (1.6 * math.cos(a), 1.6 * math.sin(a), h - 0.2), 1.0, "weed", parent=root,
                 scale=(1.9, 0.55, 0.22), rot=(0, -0.35, a))
    return root


def tent(S, loc=(0, 14, 0), rot=0.0):
    root = K.empty("tent", loc, rot=(0, 0, rot))
    K.poly_prism("tent_body", [(-4.5, 0), (4.5, 0), (3.5, 3.2), (0, 4.6), (-3.5, 3.2)], 6, "tent", parent=root)
    for k, x in enumerate((-2.4, 0.0, 2.4)):
        K.box("tent_str%d" % k, (x, -3.02, 1.8), (0.7, 0.06, 3.0), "tent2", parent=root)
    K.box("tent_door", (0, -3.06, 1.2), (1.8, 0.05, 2.4), "wood_d", parent=root)
    K.cyl("tent_pole", (0, -3.3, 2.6), 0.08, 5.2, "wood_d", parent=root)
    K.box("tent_flag", (0.45, -3.3, 4.9), (0.9, 0.04, 0.5), "yellow", parent=root)
    return root


def son(k, loc, rot=0.0):
    body, h = SONS[k]
    return K.Bean("son%d" % k, loc, body=body, h=h, hat="keffiyeh", rot=rot, belt="gold")


def sheikh(name="sheikh", loc=(0, 0, 0), rot=0.0, parent=None):
    return K.Bean(name, loc, body="teal", h=1.2, hat="turban", beard=True, rot=rot, parent=parent, belt="gold")


def merchant(k, loc, rot=0.0):
    return K.Bean("mer%d" % k, loc, body=("purple", "red")[k], h=1.15, hat=("turban", "tophat")[k],
                  beard=(k == 0), rot=rot, belt="yellow")


def camel(name, loc, rot=0.0, white=False, s=0.9, blankets=False):
    c = K.Camel(name, loc, rot=rot, s=s, col=WHITE_CAMEL if white else "camel", saddle="red" if white else None)
    c.blk = []
    if blankets:
        for j, col in enumerate(SHARE_COL):
            o = K.box(name + "_blk%d" % j, (0, 0.05, 2.42), (1.25, 1.6, 0.16), col, parent=c.body, bevel=0.05)
            K.hide(o)
            c.blk.append(o)
    return c


def show_blanket(c, j):
    for i, o in enumerate(c.blk):
        K.hide(o, i != j)


def grid_pos(n, cols, dx=3.0, dy=4.2, origin=(0.0, 0.0)):
    rows = (n + cols - 1) // cols
    out = []
    for i in range(n):
        r, c = divmod(i, cols)
        out.append((origin[0] + (c - (cols - 1) / 2) * dx, origin[1] + (r - (rows - 1) / 2) * dy, 0.0))
    return out


def herd(S, n, cols=6, origin=(0, 6), white_last=False, blankets=False, dx=3.0, dy=4.2, s=0.9, seed=1):
    rnd = random.Random(seed)
    S.camels = []
    for i, p in enumerate(grid_pos(n, cols, dx, dy, origin)):
        c = camel("cm%d" % i, (p[0] + rnd.uniform(-0.3, 0.3), p[1] + rnd.uniform(-0.3, 0.3), 0),
                  rot=rnd.uniform(-0.25, 0.25), white=(white_last and i == n - 1), blankets=blankets, s=s)
        c.ph = rnd.uniform(0, 3)
        S.camels.append(c)
    return S.camels


def idle(S, t, look_at=0.0):
    for c in S.camels:
        c.walk(t + c.ph, 0.0, head=0.08 * math.sin(t * 1.3 + c.ph) + look_at)


def scroll(S, loc=(0, 0, 0), u=1.0):
    """the will: a parchment between two wooden rollers; u = how far it is unrolled."""
    root = K.empty("will", loc)
    hgt = 4.6
    K.cyl("will_top", (0, 0, hgt), 0.22, 3.8, "wood_d", parent=root, rot=(0, math.pi / 2, 0))
    S.paper = K.box("will_paper", (0, 0, hgt), (3.4, 0.06, hgt), "tent2", parent=root)
    S.roll = K.cyl("will_bot", (0, 0, 0), 0.22, 3.8, "wood_d", parent=root, rot=(0, math.pi / 2, 0))
    S.seal = K.cyl("will_seal", (0, -0.08, 0.7), 0.42, 0.08, "red", parent=root, rot=(math.pi / 2, 0, 0))
    S.wlines = []                       # ink "writing" lines that appear as the paper unrolls
    for k in range(6):
        w = (2.6, 2.2, 2.5, 1.8, 2.4, 1.4)[k]
        S.wlines.append((K.box("will_ln%d" % k, (0.9 - w / 2 + 0.4, -0.05, hgt - 0.75 - 0.5 * k), (w, 0.02, 0.1), "wood_d",
                               parent=root), hgt - 0.75 - 0.5 * k))
    S.will = root
    set_scroll(S, u)
    return root


def set_scroll(S, u):
    hgt = 4.6
    u = max(0.02, u)
    S.paper.scale.z = u
    S.paper.location.z = hgt - hgt * u / 2
    S.roll.location.z = hgt - hgt * u
    S.seal.location.z = hgt - hgt * u + 0.7
    K.hide(S.seal, u < 0.6)
    for o, z in S.wlines:
        K.hide(o, z < hgt - hgt * u + 0.3)


def pop_in(obj_root, t, t0, s=1.0, d=0.3):
    g = K.back_out(K.seg(t, t0, t0 + d)) if t0 is not None else 1.0
    obj_root.scale = (max(0.02, s * g),) * 3


def wink(bean, t, t0, d=0.35):
    if t0 <= t < t0 + d:
        bean.eyes[1].scale.z = 0.12 * bean.base_eye_z[1]


# ============================ shots ============================
def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # 1 hook: the herd, the tent, three sons and a will that "can't be done"
    def b(S):
        desert(S); tent(S, (0, 16, 0))
        herd(S, 17, cols=6, origin=(0, 2), dx=3.3, dy=4.0)
        S.sons = [son(k, (-4 + 4 * k, -9, 0), rot=0.25 * (k - 1)) for k in range(3)]
    def a(S, u, lt, t):
        K.cam_path(u, P((0, -2, 3), 34, -26, 14, 28), P((0, -4, 2.6), 27, -12, 10, 28))
        idle(S, t)
        for k, s in enumerate(S.sons):
            s.pose(t + k, brow=-0.5, look=(0.5 * math.sin(t * 2 + k), 0.3))
    add(0.0, b, a, "hook", SUNSET)

    # 2 count them: 17 camels pop in, top view
    def b(S):
        desert(S, palms=False)
        herd(S, 17, cols=6, origin=(0, 0), dx=3.2, dy=4.1)
        S.anchors["mid"] = (0, 0, 3)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 0), 40, 0, 62, 32), P((0, 0, 0), 35, 6, 58, 32))
        t0 = T.w(0, 4)
        for i, c in enumerate(S.camels):
            pop_in(c.root, t, t0 + 0.055 * i, s=0.9)
        idle(S, t)
    add(T.w(0, 4), b, a, "count17", DAY)

    # 3 the will unrolls
    def b(S):
        K.box("table", (0, 0, 0.6), (5, 3, 1.2), "wood")
        K.box("rug", (0, 0, 0.01), (12, 9, 0.02), "red")
        scroll(S, (0, -0.4, 1.25), 0.02)
        K.box("tent_in", (0, 6, 4), (16, 0.5, 9), "tent")
        for k, x in enumerate((-5.5, 5.5)):
            K.cyl("lamp%d" % k, (x, 1, 1.5), 0.35, 3, "gold")
            K.sphere("flame%d" % k, (x, 1, 3.3), 0.32, "yellow", scale=(0.8, 0.8, 1.3))
        S.anchors["paper"] = (0, -0.5, 3.6)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, -0.4, 3.6), 11, 6, 8, 30), P((0, -0.4, 3.4), 9, -4, 4, 30))
        set_scroll(S, K.ease_out(K.seg(lt, 0.0, 0.8)))
    add(T.w(0, 7), b, a, "will", look(bg="grad:5a2a1a:2a120a", clouds=False, vignette=0.35))

    # 4-6 the three shares, one son each
    def b(S):
        desert(S); tent(S, (0, 12, 0))
        S.sons = [son(k, (-3.2 + 3.2 * k, 0, 0)) for k in range(3)]
        for k in range(3):
            S.anchors["s%d" % k] = (-3.2 + 3.2 * k, 0, 2.15 * SONS[k][1] + 0.9)
    def make_son_shot(k):
        def a(S, u, lt, t):
            x = -3.2 + 3.2 * k
            K.cam_path(u, P((x, 0, 1.6 * SONS[k][1]), 9, -8 + 8 * k, 6, 32), P((x, 0, 1.5 * SONS[k][1]), 7.5, -4 + 8 * k, 4, 32))
            for j, s in enumerate(S.sons):
                if j == k:
                    s.pose(t, hop=0.12 * K.seg(lt, 0.1, 0.4), arms=(2.3, 0.3), brow=0.8, mouth=0.4)
                else:
                    s.pose(t + j, brow=0.0, look=(1.0 if j < k else -1.0, 0))
        return a
    add(T.l0(1), b, make_son_shot(0), "son_big", DAY)
    add(T.w(1, 3), b, make_son_shot(1), "son_mid", DAY)
    add(T.w(1, 6), b, make_son_shot(2), "son_small", DAY)

    # 7 half of 17 = 8.5: the herd splits, one poor camel in the middle
    def b(S):
        desert(S, palms=False)
        S.camels = []
        rnd = random.Random(4)
        for i in range(17):
            if i == 16:
                p = (0, 0, 0)
            else:
                side = -1 if i < 8 else 1
                j = i % 8
                p = (side * (4.5 + 3.0 * (j % 2)), -6 + 3.6 * (j // 2), 0)
            c = camel("cm%d" % i, p, rot=rnd.uniform(-0.2, 0.2))
            c.ph = rnd.uniform(0, 3)
            S.camels.append(c)
        S.cut = K.box("cutline", (0, 0, 2.0), (0.18, 9, 0.05), "red")
        S.anchors["mid"] = (0, 0, 3.6)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 1), 30, 0, 40, 30), P((0, 0, 1.5), 24, 0, 30, 30))
        idle(S, t)
        mid = S.camels[16]
        mid.root.rotation_euler.z = 0.08 * math.sin(t * 24) * K.seg(lt, 0.8, 1.0)
        for p in mid.pupils:
            p.location.x = (0.23 if p.location.x > 0 else -0.23) + 0.06 * math.sin(t * 5)
        S.cut.scale.y = K.ease(K.seg(lt, 0.5, 0.9))
    add(T.l0(2), b, a, "split", DAY)

    # 8 nobody wants half a camel (close-up, sweating)
    def b(S):
        desert(S, palms=False)
        S.c = camel("poor", (0, 0, 0))
        S.sons = [son(k, (-3.6 + 3.6 * k, -4.5, 0), rot=math.pi + 0.5 * (k - 1)) for k in range(3)]
        S.anchors["head"] = (0, -1.6, 3.9)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, -0.8, 2.6), 9, 28, 8, 30), P((0, -0.8, 2.8), 7.2, 18, 6, 30))
        S.c.walk(t, 0.0, head=0.12 * math.sin(t * 9))
        S.c.root.rotation_euler.z = 0.05 * math.sin(t * 30)
        for p in S.c.pupils:
            p.location.x = (0.23 if p.location.x > 0 else -0.23) + 0.07 * math.sin(t * 7)
        for k, s in enumerate(S.sons):
            s.pose(t + k, arms=(0.4, 0.4), arms_fwd=(1.5 * (k == 1), 0), brow=-0.8, mouth=0.1)
    add(T.w(2, 6), b, a, "half_camel", DAY)

    # 9 the rules board
    def b(S):
        desert(S)
        K.box("board", (0, 0, 4.2), (6.6, 0.3, 5.0), "wood", bevel=0.1)
        K.box("board_in", (0, -0.18, 4.2), (6.0, 0.06, 4.4), "tent2")
        for x in (-2.6, 2.6):
            K.cyl("post%.0f" % x, (x, 0.1, 1.5), 0.2, 3.2, "wood_d")
        S.sons = [son(k, (-5 + 1.2 * k, -2.5, 0), rot=-0.6) for k in range(3)]
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 4.0), 15, -6, 4, 30), P((0, 0, 4.0), 13, 4, 2, 30))
        for k, s in enumerate(S.sons):
            s.pose(t + k, brow=0.3, look=(-1, 0.4))
    add(T.l0(3), b, a, "rules", DAY)

    # 10 merchants try with sums
    def b(S):
        K.box("rug", (0, 0, 0.01), (14, 10, 0.02), "red")
        K.box("tent_in", (0, 6, 4), (18, 0.5, 9), "tent")
        K.box("low_table", (0, 0, 0.45), (4.5, 2.2, 0.9), "wood")
        for i in range(7):
            K.box("paper%d" % i, (-1.6 + 0.55 * i, -0.2 + 0.2 * (i % 3), 0.92), (0.7, 0.9, 0.02), "white",
                  rot=(0, 0, 0.3 * (i % 3 - 1)))
        ab = K.empty("abacus", (1.3, 0.3, 1.2))
        K.box("ab_frame", (0, 0, 0), (1.6, 0.1, 0.9), "wood_d", parent=ab)
        S.beads = []
        for r in range(3):
            for k in range(5):
                S.beads.append(K.sphere("bead%d_%d" % (r, k), (-0.5 + 0.18 * k, -0.06, -0.25 + 0.25 * r), 0.08,
                                        ("red", "yellow", "blue")[r], parent=ab))
        S.mers = [merchant(k, (-1.9 + 3.8 * k, -0.9, 0), rot=(0.9, -0.9)[k]) for k in range(2)]
    def a(S, u, lt, t):
        K.cam_path(u, P((0, -0.5, 1.8), 13, -10, 10, 26), P((0, -0.5, 1.8), 11, 8, 8, 26))
        for k, m in enumerate(S.mers):
            m.pose(t + k * 0.4, arms=(0.4, 0.3), arms_fwd=(1.0 + 0.5 * math.sin(t * 9 + k), 0.8), brow=-0.4,
                   talk=0.6, look=(0.6 * (1 - 2 * k), -0.6))
        for i, bd in enumerate(S.beads):
            bd.location.x = -0.5 + 0.18 * (i % 5) + (0.5 if math.sin(t * 6 + i) > 0.3 else 0)
    add(T.l0(4), b, a, "merchants", look(bg="grad:5a2a1a:2a120a", clouds=False, vignette=0.3))

    # 11 three days and nights (time-lapse)
    def b(S):
        desert(S); tent(S, (0, 8, 0))
        S.mers = [merchant(k, (-2.2 + 4.4 * k, 2.5, 0), rot=(0.6, -0.6)[k]) for k in range(2)]
        K.box("low_table", (0, 3.5, 0.45), (3.0, 1.6, 0.9), "wood")
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 4, 3), 22, -12, 10, 26), P((0, 4, 3), 19, 6, 8, 26))
        for k, m in enumerate(S.mers):
            m.pose(t * 3 + k, arms_fwd=(1.2 + 0.4 * math.sin(t * 14 + k), 0.6), brow=-0.6, talk=0.4)
        day = 0.5 - 0.5 * math.cos(2 * math.pi * 3 * u)       # 3 day/night cycles over the shot
        top = [int(a + (b - a) * day) for a, b in ((8, 58), (11, 140), (36, 224))]
        bot = [int(a + (b - a) * day) for a, b in ((44, 255), (58, 227), (115, 176))]
        hexs = lambda c: "%02x%02x%02x" % tuple(c)
        ang = math.pi * (lt / max(0.3, T.w(4, 6) - T.w(4, 4))) * 3
        return {"bg": "grad:%s:%s" % (hexs(top), hexs(bot)), "sun": (math.cos(ang), 0.5, max(0.02, math.sin(ang))),
                "tint": ("101840", 0.45 * (1 - day))}
    add(T.w(4, 4), b, a, "three_days", look(clouds=False))

    # 12 ... always a fraction left over
    def b(S):
        K.box("rug", (0, 0, 0.01), (14, 10, 0.02), "red")
        K.box("tent_in", (0, 6, 4), (18, 0.5, 9), "tent")
        S.m = merchant(0, (0, 0, 0))
        S.papers = [K.box("fly%d" % i, (0, 0, 0), (0.7, 0.02, 0.9), "white") for i in range(8)]
        S.anchors["head"] = (0, 0, 3.4)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 1.7), 7, -6, 6, 30), P((0, 0, 1.8), 5.8, 4, 4, 30))
        S.m.pose(t, arms=(2.7, 2.7), arms_fwd=(0.3, 0.3), brow=-1.0, mouth=0.7, sway=0.3, look=(0, 1))
        for i, o in enumerate(S.papers):
            ph = (lt * 0.8 + i / 8) % 1.0
            a2 = i * 0.8 + lt
            o.location = (2.2 * math.cos(a2) * (0.5 + ph), -1 + 0.5 * math.sin(a2), 0.6 + 3.5 * ph)
            o.rotation_euler = (lt * 3 + i, lt * 2, i)
    add(T.w(4, 6), b, a, "fraction_left", look(bg="grad:5a2a1a:2a120a", clouds=False, vignette=0.3))

    # 13 an old sheikh rides past at sunset
    def b(S):
        desert(S)
        S.c = camel("sh_c", (0, 0, 0), rot=-math.pi / 2, white=True, s=1.0)
        S.sh = sheikh(parent=S.c.body, loc=(0, 0.1, 2.55))
        S.anchors["sh"] = S.sh.head
    def a(S, u, lt, t):
        x = 9 - 12 * u
        S.c.root.location.x = x
        S.c.walk(t, 0.9)
        S.sh.pose(t, brow=0.3, look=(-0.6, 0))
        K.cam_path(u, P((7, 0, 3), 20, -18, 4, 30), P((-1, 0, 3), 17, -10, 2, 30))
    add(T.l0(5), b, a, "sheikh_rides", SUNSET)

    # 14 "I'll solve it in a minute"
    def b(S):
        desert(S)
        S.c = camel("sh_c", (0, 0, 0), rot=-0.4, white=True, s=1.0)
        S.sh = sheikh(parent=S.c.body, loc=(0, 0.1, 2.55))
        S.anchors["sh"] = (0, 0, 6.0)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 4.4), 7.5, -20, 4, 32), P((0, 0, 4.5), 6.2, -12, 2, 32))
        S.c.walk(t, 0.0, head=0.05 * math.sin(t))
        up = K.back_out(K.seg(lt, 0.4, 0.8))
        S.sh.pose(t, arms=(0.3, 0.3 + 2.4 * up), arms_fwd=(0, 0.4 * up), brow=0.7, talk=0.6 if lt > 0.5 else 0,
                  mouth=0.2)
    add(T.w(5, 6), b, a, "sheikh_says", SUNSET)

    # 15 everybody laughs
    def b(S):
        desert(S); tent(S, (0, 12, 0))
        S.ppl = [son(k, (-5 + 2.6 * k, 0, 0), rot=0.15 * (k - 1)) for k in range(3)]
        S.ppl += [merchant(k, (2.8 + 2.6 * k, 0.4, 0), rot=0.2) for k in range(2)]
        for i in range(5):
            S.anchors["p%d" % i] = ((-5 + 2.6 * i) if i < 3 else (2.8 + 2.6 * (i - 3)), 0, 3.6)
    def a(S, u, lt, t):
        K.cam_path(u, P((-0.5, 0, 1.6), 17, 0, 6, 28), P((-0.5, 0, 1.6), 14, 0, 4, 28))
        for i, p in enumerate(S.ppl):
            p.pose(t * 1.3 + i * 0.37, hop=0.25, lean=-0.25 + 0.15 * math.sin(t * 9 + i), arms=(0.9, 0.9),
                   arms_fwd=(0.8, 0.8), brow=0.6, mouth=0.4 + 0.4 * abs(math.sin(t * 11 + i)))
    add(T.l0(6), b, a, "laugh", DAY)

    # 16 a minute later: three sons lead their camels away
    def b(S):
        desert(S); tent(S, (0, 22, 0))
        S.groups = []
        rnd = random.Random(8)
        for g, n in enumerate((9, 6, 2)):
            ang = (-0.9, 0.0, 0.9)[g]
            S.groups.append((ang, [camel("g%d_%d" % (g, i), (0, 0, 0), s=0.8) for i in range(n)],
                             son(g, (0, 0, 0))))
        S.rnd = [rnd.uniform(-0.5, 0.5) for _ in range(40)]
    def a(S, u, lt, t):
        K.cam_path(u, P((0, -5, 0), 32, 0, 52, 28), P((0, -7, 0), 38, 0, 60, 28))
        k = 0
        for g, (ang, cs, sn) in enumerate(S.groups):
            d = 3 + 9 * K.ease(u)
            dx, dy = math.sin(ang), -math.cos(ang)
            sn.root.location = (dx * (d + 2), dy * (d + 2), 0)
            sn.root.rotation_euler.z = ang
            sn.pose(t + g, hop=0.15, arms=(0.3, 1.0), arms_fwd=(0, 0.9))
            for i, c in enumerate(cs):
                row, col = divmod(i, 3)
                ox, oy = (col - 1) * 2.4 + S.rnd[k], row * 3.4 + S.rnd[k + 1]
                k += 2
                c.root.location = (dx * (d - oy) + math.cos(ang) * ox, dy * (d - oy) + math.sin(ang) * ox, 0)
                c.root.rotation_euler.z = ang
                c.walk(t + i * 0.2, 1.0)
    add(T.w(6, 2), b, a, "lead_away", DAY)

    # 17 the sheikh rides off into the sunset
    def b(S):
        desert(S)
        S.c = camel("sh_c", (0, 0, 0), rot=math.pi * 0.85, white=True, s=1.0)
        S.sh = sheikh(parent=S.c.body, loc=(0, 0.1, 2.55))
    def a(S, u, lt, t):
        S.c.root.location = (-2 * u, 14 * u, 0)
        S.c.walk(t, 0.9)
        S.sh.pose(t, arms=(0.3, 2.6), arms_fwd=(0, 0.3 * math.sin(t * 8)), brow=0.4)
        K.cam_path(u, P((0, 3, 3), 16, 160, 6, 30), P((0, 8, 3), 20, 170, 8, 30))
    add(T.w(6, 10), b, a, "rides_off", DUSK)

    # 18 HOW did he do it?  (camels stare at you)
    def b(S):
        desert(S, palms=False)
        herd(S, 17, cols=6, origin=(0, 6), dx=3.2, dy=3.8)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 2, 2.5), 26, 0, 10, 26), P((0, 0, 2.6), 21, 0, 8, 26))
        for c in S.camels:
            c.walk(t + c.ph, 0.0, head=-0.15)
            c.root.rotation_euler.z = 0.0
            for p in c.pupils:
                p.location.z = 0.12
    add(T.l0(7), b, a, "how", DUSK)

    # 19 pause now and write your answer (3-2-1)
    def b(S):
        desert(S, palms=False)
        S.c = camel("think", (0, 0, 0), rot=0.0, white=True, s=1.0)
        S.sh = sheikh(parent=S.c.body, loc=(0, 0.1, 2.55))
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 4.2), 12, 8, 4, 30), P((0, 0, 4.4), 10.5, -6, 2, 30))
        S.c.walk(t, 0.0)
        S.sh.pose(t, arms=(0.3, 0.3), arms_fwd=(0, 1.6), brow=0.8, look=(0.4, 0.4))
    add(T.w(7, 2), b, a, "pause", look(DUSK, tint=("1a1030", 0.35)))

    # 20 follow for the next puzzle (the sheikh winks)
    def b(S):
        desert(S)
        S.sh = sheikh(loc=(0, 0, 0))
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 1.6), 5.2, -8, 4, 32), P((0, 0, 1.7), 4.4, 6, 2, 32))
        S.sh.pose(t, hop=0.05, arms=(0.3, 1.5), arms_fwd=(0, 1.1), brow=0.6, mouth=0.3)
        wink(S.sh, t, T.w(8, 4))
    add(T.l0(8), b, a, "follow", SUNSET)

    # 21 THE SOLUTION: back at the tent, the sheikh's camel joins the herd
    def b(S):
        desert(S); tent(S, (0, 16, 0))
        pos = grid_pos(18, 6, 3.3, 4.0, (0, 2))
        S.camels = [camel("cm%d" % i, pos[i], rot=0.1 * math.sin(i)) for i in range(17)]
        for c in S.camels:
            c.ph = c.root.location.x
        S.wc = camel("white", (0, 0, 0), white=True, rot=-math.pi / 2)
        S.slot = pos[17]
        S.anchors["slot"] = (pos[17][0], pos[17][1], 4.0)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 2, 1), 36, -20, 40, 28), P((2, 2, 1), 30, -8, 46, 28))
        idle(S, t)
        g = K.ease(K.seg(t, T.w(9, 1), T.w(9, 6)))
        sx, sy = S.slot[0], S.slot[1]
        S.wc.root.location = (sx + 16 * (1 - g), sy, 0)
        S.wc.root.rotation_euler.z = -math.pi / 2 if g < 0.98 else -math.pi / 2 + 1.57 * K.seg(t, T.w(9, 6), T.w(9, 6) + 0.4)
        S.wc.walk(t, 1.0 if g < 0.98 else 0.0)
    add(T.l0(9), b, a, "add_one", DAY)

    # 22-24 18 camels: 9 blue, 6 green, 2 red ... and one white left
    def b(S):
        desert(S, palms=False)
        pos = grid_pos(18, 6, 3.2, 4.1, (0, 0))
        S.camels = []
        for i in range(18):
            c = camel("cm%d" % i, pos[i], rot=0.08 * math.sin(i * 3), white=(i == 17), blankets=(i < 17))
            c.ph = i * 0.4
            S.camels.append(c)
        S.anchors["g9"] = (0, -4, 4)
    def make_share(k, cam_a, cam_b):
        def a(S, u, lt, t):
            K.cam_path(u, cam_a, cam_b)
            idle(S, t)
            ts = (T.w(10, 2), T.w(10, 5), T.w(10, 8))
            for i, c in enumerate(S.camels[:17]):
                grp = 0 if i < 9 else (1 if i < 15 else 2)
                c0 = ts[grp] + 0.05 * (i - (0, 9, 15)[grp])
                show_blanket(c, grp if t >= c0 else -1)
                if t >= c0:
                    c.body.location.z += 0.4 * max(0, 1 - (t - c0) / 0.25)
        return a
    add(T.l0(10), b, make_share(0, P((0, 0, 0), 36, 0, 58, 30), P((0, -2, 0), 32, 4, 60, 30)), "share9", DAY)
    add(T.w(10, 4), b, make_share(1, P((2, 2, 0), 30, 35, 38, 30), P((2, 2, 0), 27, 42, 36, 30)), "share6", DAY)
    add(T.w(10, 7), b, make_share(2, P((5, 4, 1), 20, -30, 24, 30), P((5, 4, 1), 17, -22, 20, 30)), "share2", DAY)

    # 25 9 + 6 + 2 = 17 ... one camel is left over
    def b(S):
        desert(S, palms=False)
        S.camels = []
        S.sons = []
        for g, n in enumerate((9, 6, 2)):
            gy = (12.0, 3.5, -3.5)[g]
            cols = (5, 3, 2)[g]
            for i, p in enumerate(grid_pos(n, cols, 2.6, 3.2, (0.8, gy))):
                c = camel("g%d_%d" % (g, i), p, s=0.8, blankets=True)
                show_blanket(c, g)
                c.ph = i * 0.3 + g
                S.camels.append(c)
            S.sons.append(son(g, (-6.2 + 0.6 * g, gy - 1.0, 0), rot=-0.4))
        S.wc = camel("white", (6.5, -5.5, 0), white=True, s=0.8, rot=-0.5)
        S.wc.ph = 0
        S.camels.append(S.wc)
        S.anchors["white"] = (6.5, -5.5, 4)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 3, 1), 36, 0, 36, 26), P((1, 2, 1), 31, 6, 32, 26))
        idle(S, t)
        for k, s in enumerate(S.sons):
            s.pose(t + k, hop=0.12, arms=(2.0, 2.0), brow=0.8, mouth=0.5)
    add(T.l0(11), b, a, "sum17", DAY)

    # 26 the white camel alone: the sheikh's camel goes home
    def b(S):
        desert(S)
        S.c = camel("white", (0, 0, 0), white=True, s=1.0)
        S.sh = sheikh(loc=(2.2, -1.0, 0), rot=-0.5)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 2.6), 13, -18, 6, 30), P((0.6, 0, 2.8), 9, -10, 4, 30))
        S.c.walk(t, 0.0, head=0.06 * math.sin(t * 2))
        wink_t = T.w(11, 9)
        if wink_t <= t < wink_t + 0.35:
            S.c.eyes[0].scale.z = 0.15
        S.sh.pose(t, arms=(0.3, 0.6), arms_fwd=(0, 1.0), brow=0.5, mouth=0.2)
    add(T.w(11, 6), b, a, "leftover", SUNSET)

    # 27 the secret is in the will: 1/2 + 1/3 + 1/9 = 17/18
    def b(S):
        K.box("tent_in", (0, 6, 4), (16, 0.5, 9), "tent")
        K.box("rug", (0, 0, 0.01), (12, 9, 0.02), "red")
        K.box("table", (0, 0, 0.6), (5, 3, 1.2), "wood")
        scroll(S, (0, -0.4, 1.25), 1.0)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, -0.4, 3.2), 12, 0, 6, 28), P((0, -0.4, 3.2), 10.5, 0, 4, 28))
    add(T.l0(12), b, a, "secret", look(bg="grad:5a2a1a:2a120a", clouds=False, vignette=0.35, sat=1.05))

    # 28 the father never handed out the whole herd: an empty slot that the extra camel fills
    def b(S):
        desert(S, palms=False)
        pos = grid_pos(18, 6, 3.2, 4.1, (0, 0))
        S.camels = [camel("cm%d" % i, pos[i], rot=0.06 * math.sin(i * 2)) for i in range(17)]
        for c in S.camels:
            c.ph = c.root.location.x
        S.wc = camel("white", pos[17], white=True)
        S.ring = K.torus("slot_ring", (pos[17][0], pos[17][1], 0.05), 1.6, 0.12, "red")
        S.anchors["slot"] = (pos[17][0], pos[17][1], 2.0)
        S.t_in = T.w(13, 6)
    def a(S, u, lt, t):
        K.cam_path(u, P((2, 2, 0), 30, -14, 50, 30), P((4, 3, 0), 25, -6, 46, 30))
        idle(S, t)
        pop_in(S.wc.root, t, S.t_in, s=0.9, d=0.35)
        K.hide(S.ring, t >= S.t_in)
        S.wc.walk(t, 0.0)
    add(T.l0(13), b, a, "missing", DAY)

    # 29 your turn: 11 camels, 1/2 + 1/4 + 1/6
    def b(S):
        desert(S)
        S.camels = [camel("cm%d" % i, p, s=0.85) for i, p in enumerate(grid_pos(11, 4, 3.2, 4.0, (0, 2)))]
        for c in S.camels:
            c.ph = c.root.location.x
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 1, 1), 30, 10, 34, 28), P((0, 1, 1), 26, -4, 30, 28))
        for i, c in enumerate(S.camels):
            pop_in(c.root, t, T.w(14, 2) + 0.06 * i, s=0.85)
        idle(S, t)
    add(T.l0(14), b, a, "try11", DAY)

    # 30 will the trick work?  (raised eyebrow + answer below)
    def b(S):
        desert(S)
        S.sh = sheikh(loc=(0, 0, 0))
        S.c = camel("white", (2.6, 2.5, 0), white=True, rot=-0.5)
    def a(S, u, lt, t):
        K.cam_path(u, P((0.5, 0, 1.7), 6.2, -12, 5, 32), P((0.5, 0, 1.8), 5.0, -4, 3, 32))
        S.sh.pose(t, arms=(0.3, 0.3), arms_fwd=(0, 1.4), brow=1.0, mouth=0.1, look=(0.3, 0.2))
        S.sh.brows[0].location.z += 0.08
        S.c.walk(t, 0.0)
    add(T.w(14, 8), b, a, "your_turn", SUNSET)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y, W_, G, R = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90)
    add(type="text", t0=0.0, t1=T.w(0, 4), text="كيف تقسم 17 جملاً؟", x=0.5, y=0.14, size=120, fill=Y)
    add(type="text", t0=T.w(0, 4), t1=T.w(0, 7), text="17", x=0.5, y=0.16, size=260, fill=Y, rot=-4)
    add(type="emoji", t0=T.w(0, 4) + 0.2, t1=T.w(0, 7), code="1f42a", x=0.8, y=0.13, size=150)
    add(type="card", t0=T.w(0, 7) + 0.4, t1=T.l1(0), text="الوصية", x=0.5, y=0.14, size=95, bg=(255, 214, 40), rot=-3)
    add(type="frac", t0=T.w(1, 2), t1=T.w(1, 3), num=1, den=2, anchor="s0", dy=-40, size=150, bg=(70, 130, 240))
    add(type="frac", t0=T.w(1, 4), t1=T.w(1, 5), num=1, den=3, anchor="s1", dy=-40, size=150, bg=(70, 190, 90))
    add(type="frac", t0=T.w(1, 6), t1=T.l1(1) + 0.15, num=1, den=9, anchor="s2", dy=-40, size=150, bg=(235, 70, 70))
    add(type="text", t0=T.w(2, 1), t1=T.w(2, 6), text="17 ÷ 2 = 8.5", x=0.5, y=0.15, size=135, fill=Y)
    add(type="emoji", t0=T.w(2, 6) + 0.1, t1=T.l1(2), code="1f630", anchor="head", dx=150, dy=-60, size=170)
    add(type="card", t0=T.w(2, 10), t1=T.l1(2), text="نصف جمل؟!", x=0.5, y=0.14, size=95, bg=R, rot=4)
    add(type="card", t0=T.w(3, 0), t1=T.l1(3), text="الشروط", x=0.5, y=0.1, size=90, bg=(255, 214, 40))
    add(type="card", t0=T.w(3, 2), t1=T.l1(3), text="لا ذبح", x=0.46, y=0.215, size=90, bg=W_)
    add(type="emoji", t0=T.w(3, 2) + 0.1, t1=T.l1(3), code="274c", x=0.76, y=0.215, size=110)
    add(type="card", t0=T.w(3, 4), t1=T.l1(3), text="لا بيع", x=0.46, y=0.305, size=90, bg=W_)
    add(type="emoji", t0=T.w(3, 4) + 0.1, t1=T.l1(3), code="274c", x=0.76, y=0.305, size=110)
    add(type="card", t0=T.w(3, 8), t1=T.l1(3), text="حقه كاملاً", x=0.46, y=0.395, size=90, bg=W_)
    add(type="emoji", t0=T.w(3, 8) + 0.1, t1=T.l1(3), code="2705", x=0.80, y=0.395, size=110)
    add(type="text", t0=T.w(4, 1), t1=T.w(4, 4), text="17 ÷ 3 = 5.67", x=0.33, y=0.13, size=95, fill=W_, rot=-6)
    add(type="text", t0=T.w(4, 1) + 0.4, t1=T.w(4, 4), text="17 ÷ 9 = 1.89", x=0.66, y=0.22, size=95, fill=Y, rot=5)
    for d in range(3):
        add(type="card", t0=T.w(4, 4) + d * (T.w(4, 6) - T.w(4, 4)) / 3, t1=T.w(4, 4) + (d + 1) * (T.w(4, 6) - T.w(4, 4)) / 3,
            text="اليوم %d" % (d + 1), x=0.5, y=0.14, size=95, bg=(255, 214, 40), pop=True)
    add(type="card", t0=T.w(4, 5), t1=T.l1(4), text="كسر!", x=0.5, y=0.13, size=110, bg=R, rot=-5)
    add(type="emoji", t0=T.w(4, 6) + 0.2, t1=T.l1(4), code="1f635", anchor="head", dx=170, dy=-40, size=150)
    add(type="card", t0=T.w(5, 2), t1=T.w(5, 6), text="شيخ عجوز", x=0.5, y=0.14, size=90, bg=W_)
    add(type="card", t0=T.w(5, 9), t1=T.l1(5), text="في دقيقة!", x=0.5, y=0.13, size=100, bg=(255, 214, 40), rot=-4)
    add(type="emoji", t0=T.w(5, 9) + 0.1, t1=T.l1(5), code="23f1", x=0.8, y=0.24, size=140)
    for i in range(5):
        add(type="emoji", t0=T.l0(6) + 0.12 * i, t1=T.w(6, 2), code="1f602", anchor="p%d" % i, dy=-30, size=120)
    add(type="emoji", t0=T.w(6, 2), t1=T.w(6, 10), code="23f1", x=0.82, y=0.14, size=150)
    add(type="card", t0=T.w(6, 6), t1=T.w(6, 10), text="كل ابن أخذ حقه", x=0.45, y=0.14, size=85, bg=G)
    add(type="text", t0=T.l0(7), t1=T.w(7, 2), text="كيف فعلها؟", x=0.5, y=0.15, size=170, fill=Y, rot=-3)
    add(type="emoji", t0=T.w(7, 2), t1=T.w(7, 5), code="23f8", x=0.3, y=0.15, size=180)
    cd = (T.w(7, 5) - T.w(7, 2)) / 3
    for i, n in enumerate("321"):
        add(type="text", t0=T.w(7, 2) + i * cd, t1=T.w(7, 2) + (i + 1) * cd, text=n, x=0.68, y=0.15, size=240, fill=W_)
    add(type="card", t0=T.w(7, 5), t1=T.l1(7) + 0.15, text="شاركنا جوابك", x=0.5, y=0.13, size=110, bg=(255, 214, 40))
    add(type="emoji", t0=T.w(7, 5) + 0.15, t1=T.l1(7) + 0.15, code="1f447", x=0.5, y=0.23, size=140)
    add(type="card", t0=T.w(8, 4), t1=T.l1(8) + 0.1, text="تابعنا", x=0.42, y=0.14, size=110, bg=(255, 214, 40))
    add(type="emoji", t0=T.w(8, 4) + 0.1, t1=T.l1(8) + 0.1, code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.l0(9), t1=T.w(9, 6), text="الحل", x=0.5, y=0.15, size=150, bg=R, rot=-8)
    add(type="text", t0=T.w(9, 7), t1=T.l1(9) + 0.15, text="17 + 1 = 18", x=0.5, y=0.15, size=150, fill=Y)
    add(type="text", t0=T.w(10, 2), t1=T.w(10, 4), text="18 ÷ 2 = 9", x=0.5, y=0.14, size=140, fill=(120, 180, 255))
    add(type="text", t0=T.w(10, 5), t1=T.w(10, 7), text="18 ÷ 3 = 6", x=0.5, y=0.14, size=140, fill=G)
    add(type="text", t0=T.w(10, 8), t1=T.l1(10) + 0.15, text="18 ÷ 9 = 2", x=0.5, y=0.14, size=140, fill=R)
    add(type="text", t0=T.w(11, 1), t1=T.w(11, 6), text="9 + 6 + 2 = 17", x=0.5, y=0.14, size=135, fill=Y)
    add(type="emoji", t0=T.w(11, 6) + 0.1, t1=T.l1(11), code="2728", x=0.75, y=0.2, size=150)
    add(type="card", t0=T.w(11, 9), t1=T.l1(11) + 0.15, text="جمل الشيخ", x=0.4, y=0.14, size=95, bg=W_)
    add(type="pie", t0=T.w(12, 2), t1=T.l1(12) + 0.15, x=0.5, y=0.3, r=250,
        parts=[(1 / 2, (70, 130, 240), T.w(12, 4)), (1 / 3, (70, 190, 90), T.w(12, 5)), (1 / 9, (235, 70, 70), T.w(12, 6))],
        gap_glow=T.w(12, 7), gap_col=(255, 214, 40))
    add(type="frac", t0=T.w(12, 8), t1=T.l1(12) + 0.15, num=17, den=18, x=0.82, y=0.47, size=130, bg=(255, 214, 40),
        fill=(25, 20, 30))
    add(type="frac", t0=T.w(13, 8), t1=T.l1(13) + 0.15, num=1, den=18, anchor="slot", dy=-120, size=120, bg=R)
    add(type="emoji", t0=T.w(13, 2), t1=T.w(13, 6), code="2753", anchor="slot", dy=-40, size=150, rot=8)
    add(type="text", t0=T.w(14, 2), t1=T.w(14, 5), text="11", x=0.5, y=0.15, size=260, fill=Y)
    add(type="frac", t0=T.w(14, 5), t1=T.w(14, 8), num=1, den=2, x=0.25, y=0.15, size=125, bg=(70, 130, 240))
    add(type="frac", t0=T.w(14, 6), t1=T.w(14, 8), num=1, den=4, x=0.5, y=0.15, size=125, bg=(70, 190, 90))
    add(type="frac", t0=T.w(14, 7), t1=T.w(14, 8), num=1, den=6, x=0.75, y=0.15, size=125, bg=(235, 70, 70))
    add(type="emoji", t0=T.w(14, 8), t1=T.l1(14) + 0.6, code="2753", x=0.78, y=0.16, size=190, rot=10)
    add(type="card", t0=T.w(14, 11), t1=T.l1(14) + 0.6, text="اكتب جوابك", x=0.42, y=0.15, size=105, bg=(255, 214, 40))
    add(type="emoji", t0=T.w(14, 11) + 0.15, t1=T.l1(14) + 0.6, code="1f447", x=0.42, y=0.25, size=130)
    return O


def sfx(T):
    S = [("camel", 0.5), ("riser", T.w(0, 4) - 1.0, -4)]
    S += [("tick", T.w(0, 4) + 0.055 * i, -6) for i in range(17)]
    S += [("ding", T.w(0, 6)), ("pop", T.w(1, 2)), ("pop", T.w(1, 4)), ("pop", T.w(1, 5)),
          ("boing", T.w(2, 4)), ("camel", T.w(2, 7)), ("stamp", T.w(3, 2)), ("stamp", T.w(3, 4)), ("ding", T.w(3, 8)),
          ("coins", T.w(4, 1)), ("whoosh", T.w(4, 4) + 0.4, 2), ("whoosh", T.w(4, 4) + 1.2, 2), ("boing", T.w(4, 5)),
          ("camel", T.w(5, 1)), ("ding", T.w(5, 9)), ("laugh", T.l0(6)), ("laugh", T.l0(6) + 0.8, -3),
          ("tick", T.w(6, 2)), ("tick", T.w(6, 3)), ("sting", T.l0(7)), ("countdown", T.w(7, 2)),
          ("countdown", T.w(7, 2) + (T.w(7, 5) - T.w(7, 2)) / 3), ("countdown", T.w(7, 2) + 2 * (T.w(7, 5) - T.w(7, 2)) / 3),
          ("pop", T.w(7, 5)), ("ding", T.w(8, 4)), ("stamp", T.l0(9)), ("camel", T.w(9, 2)), ("ding", T.w(9, 8)),
          ("pop", T.w(10, 2)), ("pop", T.w(10, 5)), ("pop", T.w(10, 8)), ("ding", T.w(11, 4)), ("boing", T.w(11, 9)),
          ("pop", T.w(12, 4)), ("pop", T.w(12, 5)), ("pop", T.w(12, 6)), ("ding", T.w(12, 8)), ("pop", T.w(13, 6)),
          ("ding", T.w(13, 6) + 0.1)]
    S += [("tick", T.w(14, 2) + 0.06 * i, -6) for i in range(11)]
    S += [("pop", T.w(14, 5)), ("pop", T.w(14, 6)), ("pop", T.w(14, 7)), ("riser", T.w(14, 8)), ("ding", T.w(14, 11))]
    S += [("riser", T.l0(9) - 2.6, -4)]   # into the music return
    return S


def music_cues(T):
    """one playful track for the whole episode (time, track, start, dB)."""
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track, shaped: muffled while the traders fail, back full when the sheikh arrives; muffled thinking
    time at «أوقف المقطع»; dead stop, then full + lifted on «الحل»."""
    return [("muffle", T.l0(4), T.l0(5) - 0.1), ("muffle", T.l0(7), T.l0(9) - 0.7),
            ("cut", T.l0(9) - 0.7, T.l0(9)), ("lift", T.l0(9), T.l0(10))]
