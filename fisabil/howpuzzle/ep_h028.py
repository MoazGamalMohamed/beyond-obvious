"""FS-H028 «كيف تقوم البندقية فوق الماء» — Venice stands on wooden piles.

Venice was built on mud islands in a lagoon. Soft mud cannot carry stone, so builders drove tree trunks (larch,
oak, alder) side by side into the mud down to a firmer clay layer; one church, Santa Maria della Salute, stands
on more than a million of them. On top: wooden planks, then stone. Wood rots when air reaches it (fungi and most
bacteria that decay wood need oxygen); buried in waterlogged mud the piles get almost no oxygen, and over the
centuries minerals from the water soak into them and they get harder.

Cut-away section: x across, z up, ground/water level z = 0, camera on -y.
"""
import math
import random

try:
    import kit3d as K
    import props as PR
    from ep_q027 import venice_row
except ImportError:      # post.py imports this file outside Blender
    K = PR = venice_row = None

HIGHLIGHT = ["غابه", "البندقية", "الطين", "الحجارة", "جذوع", "ملايين", "مليون", "ألواح", "يتعفن", "الهواء",
             "الأكسجين", "مدفونة", "أصلب", "قرون", "العداء"]

SKY = {"bg": "grad:9ad8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
SOFT = {"bg": "grad:c8f0ff:ffe6c0", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:0e3a5a:041a2e", "clouds": False, "vignette": 0.35}

MUD_Z, HARD_Z = -6.0, -7.6
PX = [-3.0 + 0.42 * k for k in range(15)]      # pile columns under the house


def section(S, piles=True, house=True, canal=True):
    """cut-away: canal on the left, house on the right on planks + stone over a carpet of piles in the mud."""
    K.box("mud", (0, 0.6, (0 + MUD_Z) / 2 - 0.2), (40, 1.2, -MUD_Z - 0.4), "clayrock")
    K.box("hard", (0, 0.6, (MUD_Z + HARD_Z) / 2 - 0.2), (40, 1.2, MUD_Z - HARD_Z), "rockbed")
    if canal:
        K.box("canal", (-10.5, 0.55, -1.0), (8.0, 1.3, 2.0), "water")
        K.box("canal_s", (-10.5, -2.0, -0.08), (8.0, 4.0, 0.12), "water")
    S.piles = []
    if piles:
        for k, x in enumerate(PX):
            S.piles.append(K.cyl("pile%d" % k, (x, -0.1, (-0.4 + MUD_Z - 0.6) / 2), 0.12, -MUD_Z + 0.2, "wood",
                                 verts=12))
    S.house = K.empty("house", (0, 0, 0))
    if house:
        K.box("planks", (0, -0.1, -0.22), (6.6, 1.4, 0.3), "wood_d", parent=S.house)
        K.box("stone", (0, -0.1, 0.45), (6.4, 1.4, 1.0), "limestone", parent=S.house)
        K.box("walls", (0, 0.2, 3.6), (6.0, 2.0, 5.4), "pink", parent=S.house)
        K.box("roof", (0, 0.2, 6.45), (6.4, 2.3, 0.35), "brick", parent=S.house)
        for j in range(2):
            for i in range(3):
                K.box("win%d%d" % (i, j), (-1.8 + 1.8 * i, -0.82, 2.6 + 2.0 * j), (0.8, 0.06, 1.2), "glassb",
                      parent=S.house)
        K.box("door", (0, -0.82, 1.6), (1.0, 0.06, 1.3), "wood_d", parent=S.house)
    return S


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: the city on an upside-down forest ----------------
    def b0(S):
        section(S)
        S.anchors.update(forest=(0, 0, -3.0), house=(0, 0, 6.8))

    def a0(S, u, lt, t):
        f = K.ease(K.seg(t, 0.4, T.l1(0)))
        K.cam_orbit((-0.8, 0, 1.2 - 2.6 * f), 21.0 - 2.0 * f, -14 + 6 * u, 4, 28)
    add(0.0, b0, a0, "hook", SKY)

    # ---------------- Venice, a city of canals ----------------
    def b1(S):
        venice_row(S)

    def a1(S, u, lt, t):
        S.gond.location.x = -3.0 + 3.0 * u
        K.cam_orbit((0, 0, 2.6), 17.0, -24 + 10 * u, 10, 28)
    add(T.l0(1), b1, a1, "city", SKY)

    # ---------------- mud islands in a lagoon; a stone block sinks in the mud ----------------
    def b2(S):
        section(S, piles=False, house=False)
        S.blk = K.box("blk", (0, -0.1, 3.0), (2.4, 1.2, 1.6), "limestone")
        for sd in (-1, 1):      # the lagoon around a low mud island (L2 «جزر الطين وسط البحيرة»)
            K.box("lag%d" % sd, (sd * 6.7, 0.25, -0.1), (10.0, 1.7, 0.8), "water")
        K.box("isle", (0, 0.25, -0.05), (3.4, 1.5, 0.9), "clayrock")
        S.anchors.update(mud=(0, 0, -2.0), blk=(0, 0, 4.4))

    def a2(S, u, lt, t):
        fd = K.ease_in(K.seg(t, T.l0(3) + 0.2, T.l0(3) + 0.7))
        fs = K.ease_out(K.seg(t, T.l0(3) + 0.7, T.l1(3)))
        S.blk.location.z = 3.0 - 2.2 * fd - 2.6 * fs
        K.cam_orbit((0, 0, 0.4), 17.0, -10 + 6 * u, 16, 28)
    add(T.l0(2), b2, a2, "mud", SOFT)

    # ---------------- driving the trunks, then planks and stone ----------------
    def b3(S):
        section(S)
        S.ram = K.box("ram", (0, -0.1, 6.0), (0.9, 0.9, 0.9), "dark")
        S.anchors.update(piles=(0, 0, -1.5), hard=(3.6, 0, HARD_Z + 0.4), top=(0, 0, 7.0))

    def a3(S, u, lt, t):
        t0, t1 = T.l0(4), T.l1(5)
        n = len(S.piles)
        for k, p in enumerate(S.piles):
            tk = t0 + (t1 - t0) * k / n
            d = K.ease(K.seg(t, tk, tk + (t1 - t0) / n))
            p.location.z = (-0.4 + MUD_Z - 0.6) / 2 + 6.2 * (1 - d)
            K.hide(p, t < tk - 0.05)
        kk = min(n - 1, max(0, int((t - t0) / max((t1 - t0) / n, 1e-3))))
        ph = ((t - t0) / max((t1 - t0) / n, 1e-3)) % 1.0
        S.ram.location = (PX[kk], -0.1, 6.6 - 0.5 * math.sin(math.pi * ph) if t < t1 else 9.0)
        K.hide(S.ram, not (t0 <= t < t1))
        fb = K.ease(K.seg(t, T.l0(7), T.l1(7)))
        for c in S.house.children:
            if c.name == "planks":
                c.hide_render = fb < 0.05
            elif c.name == "stone":
                c.hide_render = fb < 0.5
            else:
                c.hide_render = fb < 0.95
        if t < T.l0(6):
            K.cam_orbit((-0.2, 0, -0.6), 20.0, -12 + 6 * u, 6, 28)
        elif t < T.l0(7):
            K.cam_orbit((-0.2, 0, -2.0), 18.0, -8, 4, 28)
        else:
            K.cam_orbit((-0.2, 0, 0.4), 20.0, -10 + 6 * u, 6, 28)
    add(T.l0(4), b3, a3, "build", SOFT)

    # ---------------- rot needs air: a post standing in water ----------------
    def b4(S):
        K.box("w_back", (0, 1.2, -1.6), (12, 0.4, 3.2), "water")
        K.box("w_top", (0, -1.0, -0.05), (12, 4.0, 0.1), "water")
        S.post = K.cyl("post", (0, -0.3, 0.2), 0.5, 6.4, "wood", verts=24)
        rnd = random.Random(3)
        S.spots = []
        for k in range(14):
            a = rnd.uniform(-2.2, -0.9)
            z = rnd.uniform(0.6, 3.2)
            S.spots.append(K.sphere("rot%d" % k, (0.5 * math.sin(a), -0.3 - 0.5 * math.cos(a), z),
                                    rnd.uniform(0.08, 0.16), ("grass_d", "dark", "lime")[k % 3], seg=10, rings=6))
        S.bub = [K.sphere("o2_%d" % k, (rnd.uniform(-2.2, 2.2), -0.8, rnd.uniform(0.5, 3.4)), 0.16, "n2", seg=10,
                          rings=6) for k in range(10)]
        S.anchors.update(air=(0, 0, 3.8), under=(0, 0, -1.6))

    def a4(S, u, lt, t):
        g = K.seg(t, T.l0(9) + 0.3, T.l1(9))
        for k, s in enumerate(S.spots):
            sc = K.clamp(g * 14 - k)
            s.scale = (sc, sc, sc)
        for k, b in enumerate(S.bub):
            b.location.z = 0.5 + ((0.6 * t + 0.37 * k) % 3.2)
            K.hide(b, t < T.l0(10))
        K.cam_orbit((0, 0, 1.0), 10.0, -14 + 8 * u, 6, 28)
    add(T.l0(8), b4, a4, "rot", SKY)

    # ---------------- buried in mud: no air; minerals harden the wood over centuries ----------------
    def b5(S):
        section(S)
        S.anchors.update(piles=(0, 0, -1.0))

    def a5(S, u, lt, t):
        f = K.seg(t, T.l0(13), T.l1(13))
        m = K.mat("stone_d") if f > 0.5 else K.mat("wood")
        for k, p in enumerate(S.piles):
            if f > 0.2 + 0.04 * k:
                p.data.materials[0] = K.mat("stone_d")
        K.cam_orbit((-0.6, 0, -2.6), 15.0, -12 + 8 * u, 4, 28)
    add(T.l0(11), b5, a5, "buried", DARK)

    # ---------------- teaser: a race ----------------
    def bt(S):
        K.box("track", (0, 0, -0.1), (40, 8, 0.2), "brick")
        for k in range(5):
            K.box("lane%d" % k, (0, -3 + 1.5 * k, 0.01), (40, 0.08, 0.02), "white")
        S.run = [K.Bean("r%d" % k, (0, -2.2 + 1.5 * k, 0), body=("red", "blue", "lime")[k], h=1.0,
                        rot=math.radians(90)) for k in range(3)]
        S.anchors.update(race=(0, 0, 2.4))

    def at(S, u, lt, t):
        for k, b in enumerate(S.run):
            b.root.location.x = -3 + 1.4 * k + 1.7 * lt
            b.pose(t, hop=0.35, lean=0.2)
        K.cam_orbit((-1.6 + 1.7 * lt, -0.6, 0.8), 11.0, -62, 20, 28)
    add(T.w(15, 4), bt, at, "teaser", SKY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="غابة مقلوبة", x=0.5, y=0.12, size=125, fill=Y_)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="البندقية", x=0.5, y=0.13, size=125, bg=W_)
    add(type="card", t0=T.w(2, 2), t1=T.l1(2) + 0.1, text="جزر الطين", anchor="mud", dy=-40, size=105, bg=Y_)
    add(type="emoji", t0=T.w(3, 2), t1=T.l1(3) + 0.1, code="274c", x=0.5, y=0.13, size=130)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="الجذوع كالأوتاد", x=0.5, y=0.13, size=105, bg=Y_)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="الطبقة الصلبة", anchor="hard", dy=-50, size=95, bg=W_)
    add(type="card", t0=T.w(6, 3), t1=T.l1(6) + 0.1, text="أكثر من مليون وتد", x=0.5, y=0.13, size=92, bg=G_)
    add(type="card", t0=T.w(7, 3), t1=T.l1(7) + 0.1, text="ألواح الخشب", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.w(8, 3), t1=T.l1(8) + 0.1, text="يتعفن؟", x=0.5, y=0.13, size=120, bg=R)
    add(type="card", t0=T.w(9, 3), t1=T.l1(9) + 0.1, text="الهواء", anchor="air", dy=-40, size=110, bg=W_)
    add(type="card", t0=T.w(10, 5), t1=T.l1(10) + 0.1, text="الأكسجين", x=0.5, y=0.13, size=115, bg=B)
    add(type="card", t0=T.w(11, 1), t1=T.l1(12) + 0.1, text="مدفونة", x=0.5, y=0.13, size=120, bg=Y_)
    add(type="card", t0=T.w(13, 3), t1=T.l1(13) + 0.1, text="أصلب", x=0.5, y=0.13, size=130, bg=G_)
    add(type="card", t0=T.w(14, 3), t1=T.l1(14) + 0.1, text="منذ قرون", x=0.5, y=0.13, size=120, bg=W_)
    add(type="card", t0=T.l0(15), t1=T.w(15, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(15, 4), t1=T.l1(15) + 0.6, text="غدا: العداء الثاني", x=0.5, y=0.14, size=105, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -8), ("splash", T.l0(1), -10), ("pop", T.w(2, 2)), ("groan", T.l0(3) + 0.7, -8),
            ("clang", T.l0(4), -8), ("clang", T.l0(4) + 0.6, -10), ("clang", T.l0(4) + 1.2, -10),
            ("pop", T.w(5, 3)), ("ding", T.w(6, 3)), ("pop", T.w(7, 3)), ("tick", T.w(8, 3)), ("pop", T.w(9, 3)),
            ("bubble", T.l0(10), -10), ("rumble", T.l0(11), -12), ("ding", T.w(13, 3)), ("pop", T.w(14, 3)),
            ("ding", T.l0(15)), ("whoosh", T.w(15, 4), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: a cut before the rot question is answered; muffled down in the mud; lift on 'harder'."""
    return [("cut", T.l1(8), T.l0(9)), ("muffle", T.l0(11), T.l1(12)), ("lift", T.l0(13), T.l1(14))]
